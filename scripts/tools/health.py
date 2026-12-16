# -*- coding: utf-8 -*-
"""health.py —— 技术债基线度量（B0）。纯 stdlib、无网络、约 2 秒。

用途：把「重复/坏味道/资源泄漏」变成可 diff 的数字，防止整治后债又长回来。
所有指标都是**计数**（越小越好），基线存 data/health_baseline.json。

用法：
    python scripts/tools/health.py            # 打印当前值 + 与基线对比；劣化即 exit 1
    python scripts/tools/health.py --update    # 用当前值覆盖基线（提交前请确认是有意为之）
    python scripts/tools/health.py --json      # 只输出 JSON（供 CI 或其它脚本消费）

判定规则：任一指标比基线高出 >10% 且绝对增量 ≥1 → 判定劣化。
基线口径：每日运行会新增约 20 个脚本（常规增长，非劣化），运行后按需 --update 刷新基线；
门禁只拦单次跳变 >10%，不拦渐进增长——渐进增长靠 §11 的 review 判据约束。
「劣化」不阻断部署，只用于每周体检时提醒；接入 CI 时建议先只报警。
"""
import argparse
import ast
import io
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCRIPTS = os.path.join(ROOT, "scripts")
BASELINE = os.path.join(ROOT, "data", "health_baseline.json")
HUB = os.path.join(ROOT, "web", "xr-paper-hub.html")

GRADE_LITERAL = re.compile(r"(?<![\d.])4\.20(?![\d])|(?<![\d.])3\.60(?![\d])")
REL_OPEN = re.compile(r'open\(\s*["\'](data|papers|reports)/')
GRADE_MODULE = os.path.join(SCRIPTS, "grade_caliber.py")


def py_files():
    """递归扫描 scripts/**/*.py（含 lib/ 与 tools/）。

    只扫顶层会让「把代码搬进 lib/」表现为债务下降——那是搬家，不是还债。
    """
    out = []
    for dirpath, dirnames, filenames in os.walk(SCRIPTS):
        dirnames[:] = [d for d in dirnames if d != "__pycache__"]
        for fn in filenames:
            if fn.endswith(".py"):
                out.append(os.path.relpath(os.path.join(dirpath, fn), SCRIPTS).replace(os.sep, "/"))
    return sorted(out)


def count_metrics():
    m = dict(
        py_files=0, loc=0,
        open_text_no_encoding=0, subprocess_no_timeout=0, grade_literals=0,
        registry_read_sites=0, inline_open_handle=0, sys_path_insert=0,
        relative_open=0, no_main_guard=0, bare_except=0, unused_import_files=0,
    )
    for name in py_files():
        path = os.path.join(SCRIPTS, name)
        try:
            src = io.open(path, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        m["py_files"] += 1
        m["loc"] += src.count("\n") + 1
        if name.startswith("tools/"):
            # 度量工具自身不计入被度量对象：health.py 里的指标名与正则字面量会自我命中
            continue
        m["registry_read_sites"] += src.count("registry.jsonl")
        m["sys_path_insert"] += src.count("sys.path.insert")
        m["relative_open"] += len(REL_OPEN.findall(src))
        if "/" not in name and ("__name__" not in src or "__main__" not in src):
            m["no_main_guard"] += 1
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue
        # 档位字面量：与 check_rules R1 同口径——只数代码里的数值常量 4.2/3.6（字符串/报告文字不算）
        if path != GRADE_MODULE:
            for node in ast.walk(tree):
                if (isinstance(node, ast.Constant) and isinstance(node.value, float)
                        and round(node.value, 2) in (4.2, 3.6)):
                    m["grade_literals"] += 1
        # 未使用导入（ruff 不可用时的本地替代：只数「有未用导入的文件数」）
        imported = {}
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    imported[(a.asname or a.name).split(".")[0]] = 1
            elif isinstance(node, ast.ImportFrom):
                for a in node.names:
                    if a.name != "*":
                        imported[a.asname or a.name] = 1
        if imported:
            used = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Name):
                    used.add(node.id)
                elif isinstance(node, ast.Attribute):
                    base = node
                    while isinstance(base, ast.Attribute):
                        base = base.value
                    if isinstance(base, ast.Name):
                        used.add(base.id)
            unused = [n for n in imported if n not in used and src.count(n) <= 1]
            if unused:
                m["unused_import_files"] += 1

        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler) and node.type is None:
                m["bare_except"] += 1
            if not isinstance(node, ast.Call):
                continue
            fn = node.func
            # open(...) 文本模式缺 encoding（二进制模式不需要）
            if isinstance(fn, ast.Name) and fn.id == "open":
                mode = "r"
                if len(node.args) >= 2 and isinstance(node.args[1], ast.Constant):
                    mode = str(node.args[1].value)
                for kw in node.keywords:
                    if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
                        mode = str(kw.value.value)
                if "b" not in mode and not any(k.arg == "encoding" for k in node.keywords):
                    m["open_text_no_encoding"] += 1
            # subprocess.run(...) 缺 timeout
            if (isinstance(fn, ast.Attribute) and fn.attr == "run"
                    and isinstance(fn.value, ast.Name) and fn.value.id == "subprocess"):
                if not any(k.arg == "timeout" for k in node.keywords):
                    m["subprocess_no_timeout"] += 1
            # json.dump/load(open(...)) 内联句柄（依赖 GC 关闭）
            if (isinstance(fn, ast.Attribute) and fn.attr in ("dump", "load")
                    and isinstance(fn.value, ast.Name) and fn.value.id == "json"
                    and node.args and isinstance(node.args[0], ast.Call)
                    and isinstance(node.args[0].func, ast.Name)
                    and node.args[0].func.id == "open"):
                m["inline_open_handle"] += 1
    m["hub_html_bytes"] = os.path.getsize(HUB) if os.path.exists(HUB) else 0
    return m


def load_baseline():
    if not os.path.exists(BASELINE):
        return None
    try:
        return json.load(io.open(BASELINE, encoding="utf-8"))
    except ValueError:
        return None


def main():
    ap = argparse.ArgumentParser(description="技术债基线度量")
    ap.add_argument("--update", action="store_true", help="把当前值写为基线")
    ap.add_argument("--json", action="store_true", help="只输出 JSON")
    args = ap.parse_args()

    cur = count_metrics()
    base = load_baseline()

    if args.update:
        os.makedirs(os.path.dirname(BASELINE), exist_ok=True)
        with io.open(BASELINE, "w", encoding="utf-8", newline="\n") as f:
            json.dump(cur, f, ensure_ascii=False, indent=1, sort_keys=True)
            f.write("\n")
        print("baseline ->", os.path.relpath(BASELINE, ROOT), cur)
        return 0

    if args.json:
        print(json.dumps(cur, ensure_ascii=False, indent=1, sort_keys=True))
        return 0

    worse = []
    print("%-26s %10s %10s  %s" % ("metric", "current", "baseline", "delta"))
    for k in sorted(cur):
        b = None if base is None else base.get(k)
        if isinstance(cur[k], int) and cur[k] > 1024:  # 体量类指标单列
            print("%-26s %10d %10s" % (k, cur[k], "-" if b is None else "%d" % b))
            continue
        d = "-" if b is None else ("%+d" % (cur[k] - b))
        print("%-26s %10d %10s  %s" % (k, cur[k], "-" if b is None else b, d))
        if b is not None and cur[k] > b * 1.10 and cur[k] - b >= 1:
            worse.append((k, b, cur[k]))

    if base is None:
        print("\n无基线：先跑 --update 建立基线（本次不判劣化）")
        return 0
    if worse:
        print("\n劣化 %d 项：" % len(worse))
        for k, b, c in worse:
            print("  %s: %d -> %d (%+.0f%%)" % (k, b, c, (c - b) / max(b, 1) * 100))
        return 1
    print("\n无劣化")
    return 0


if __name__ == "__main__":
    sys.exit(main())
