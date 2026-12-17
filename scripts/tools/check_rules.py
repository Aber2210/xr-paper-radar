# -*- coding: utf-8 -*-
"""check_rules.py —— 结构与口径的规则门（B3），基线只减不增。

三条规则，针对的都是「会悄悄造成跨批结论不一致」的复制（见报告 §11）：

  R1 档位阈值字面量：除 `grade_caliber.py` 外，任何脚本的**代码**不得出现数值字面量 4.2 / 3.6
     （按 AST 数值常量判定，报告/说明文字里的「4.20」不算违规——2026-12-16 起改为 AST 口径）；
     历史脚本按 `data/rules_baseline.json` 白名单豁免（只减不增）。
  R2 语义复制：任何脚本不得再定义 `def get(` / `def parse_page(`
     （应为 `from lib.arxiv_io import get`、`from lib.parse import ...`）。
  R3 判档说明完备：`data/scored_*.json` 里带 grade_note 的论文，registry 必须同样带；
     否则读者无法从台账/页面得知「为什么 4.37 记 A 而 4.50 记 S」。
  R4 渠道口径一致：最新日报 / 最新 run_log 不得出现已停用渠道①的挂账措辞
     （「渠道①不可用」「渠道①挂账」「批挂账」）——2026-12-15 起渠道①停用，文档必须一致。
  R5 无临时脚本残留：`scripts/` 下不得存在 `_*.py`（一次性 meta/验证脚本在收尾前删除；
     2026-12-17 清理了 1212–1216 遗留的 5 个，此后由本规则拦截）。

用法：
    python scripts/tools/check_rules.py            # 校验；违规 exit 1
    python scripts/tools/check_rules.py --update   # 收敛基线（只允许缩小；扩大需 --allow-grow）
"""
import argparse
import ast
import glob
import io
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCRIPTS = os.path.join(ROOT, "scripts")
BASELINE = os.path.join(ROOT, "data", "rules_baseline.json")
REGISTRY = os.path.join(ROOT, "papers", "library", "registry.jsonl")
GRADE_LITERAL = re.compile(r"(?<![\d.])4\.20(?![\d])|(?<![\d.])3\.60(?![\d])")
SEMANTIC_DEF = re.compile(r"^def (get|parse_page)\(", re.M)


def _has_grade_literal(src):
    """代码里是否出现 4.2 / 3.6 的数值常量（字符串文本不算）。"""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return False
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, float) and round(n.value, 2) in (4.2, 3.6):
            return True
    return False


def scan():
    grade, semantic = set(), set()
    for dirpath, dirnames, filenames in os.walk(SCRIPTS):
        dirnames[:] = [d for d in dirnames if d != "__pycache__"]
        rel = os.path.relpath(dirpath, ROOT).replace(os.sep, "/")
        if rel.endswith("tools") or rel.endswith("lib"):
            continue  # 工具与库本身不参与被检查
        for fn in filenames:
            if not fn.endswith(".py"):
                continue
            name = rel + "/" + fn
            if fn == "grade_caliber.py":
                continue
            src = io.open(os.path.join(dirpath, fn), encoding="utf-8", errors="replace").read()
            if _has_grade_literal(src):
                grade.add(name)
            if SEMANTIC_DEF.search(src):
                semantic.add(name)
    return grade, semantic


def grade_note_missing():
    """scored 里有 grade_note、registry 里没有的论文 id。"""
    notes = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "data", "scored*.json"))):
        try:
            d = json.load(io.open(p, encoding="utf-8"))
        except (ValueError, OSError):
            continue
        rows = d if isinstance(d, list) else (d.get("pool") or d.get("papers") or [])
        if not isinstance(rows, list):
            continue
        for r in rows:
            if isinstance(r, dict) and r.get("grade_note") and r.get("id"):
                notes.setdefault(r["id"].split(":")[-1].split("v")[0], r["grade_note"])
    in_reg = {}
    with io.open(REGISTRY, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rec = json.loads(line)
                in_reg[rec["id"].split(":")[-1].split("v")[0]] = rec
    return sorted(k for k in notes if k in in_reg and not in_reg[k].get("grade_note"))


def channel1_legacy_mentions():
    """最新日报 / 最新 run_log 中是否出现已停用渠道①的挂账措辞（R4）。"""
    cands = []
    reps = sorted(glob.glob(os.path.join(ROOT, "reports", "XR-Daily-Report-*.md")))
    if reps:
        cands.append(reps[-1])
    daily = os.path.join(ROOT, "papers", "daily")
    if os.path.isdir(daily):
        dated = sorted(d for d in os.listdir(daily) if re.match(r"^\d{4}-\d{2}-\d{2}$", d))
        if dated:
            rl = os.path.join(daily, dated[-1], "run_log.md")
            if os.path.exists(rl):
                cands.append(rl)
    hits = []
    for p in cands:
        txt = io.open(p, encoding="utf-8", errors="replace").read()
        for bad in ("渠道①不可用", "渠道①挂账", "批挂账"):
            if bad in txt:
                hits.append((os.path.relpath(p, ROOT).replace(os.sep, "/"), bad))
    return hits


def temp_scripts():
    """scripts/ 下遗留的 `_*.py` 临时脚本（R5）。"""
    out = []
    for dp, dn, fn in os.walk(SCRIPTS):
        dn[:] = [d for d in dn if d != "__pycache__"]
        rel = os.path.relpath(dp, SCRIPTS).replace(os.sep, "/")
        for f in fn:
            if f.endswith(".py") and f.startswith("_") and f != "__init__.py":
                out.append(("/" + rel + "/" + f) if rel != "." else "/" + f)
    return sorted(out)


def load_baseline():
    if not os.path.exists(BASELINE):
        return None
    return json.load(io.open(BASELINE, encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser(description="结构/口径规则门")
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--allow-grow", action="store_true")
    args = ap.parse_args()

    grade, semantic = scan()
    base = load_baseline()

    if args.update:
        old = base or {"grade_literals": [], "semantic_copy": []}
        grew = (sorted(grade - set(old.get("grade_literals", []))),
                sorted(semantic - set(old.get("semantic_copy", []))))
        if base is not None and (grew[0] or grew[1]) and not args.allow_grow:
            print("拒绝扩大基线（新增违规 %d/%d）；如确属有意，请加 --allow-grow 并说明"
                  % (len(grew[0]), len(grew[1])))
            return 1
        out = {"_note": "规则门白名单：只减不增。清偿后运行 --update 使其收敛。",
               "grade_literals": sorted(grade), "semantic_copy": sorted(semantic)}
        with io.open(BASELINE, "w", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("baseline: grade_literals %d / semantic_copy %d" % (len(grade), len(semantic)))
        return 0

    if base is None:
        print("缺少基线 data/rules_baseline.json：先跑 --update（应只在首次建立时使用）")
        return 1

    fails = []
    for label, cur, known in (("R1 档位阈值字面量", grade, set(base.get("grade_literals", []))),
                              ("R2 语义复制（def get/parse_page）", semantic, set(base.get("semantic_copy", [])))):
        new = sorted(cur - known)
        fixed = sorted(known - cur)
        print("%s: 当前 %d / 白名单 %d / 新增违规 %d / 已清偿 %d"
              % (label, len(cur), len(known), len(new), len(fixed)))
        for n in new[:10]:
            print("   + 违规:", n)
        if fixed:
            print("   - 可收敛:", ", ".join(os.path.basename(x) for x in fixed[:6]),
                  "（运行 --update 缩小白名单）")
        if new:
            fails.append(label)

    missing = grade_note_missing()
    print("R3 判档说明完备: 缺失 %d 条%s" % (len(missing), ("  " + ", ".join(missing[:5])) if missing else ""))
    if missing:
        fails.append("R3")

    temps = temp_scripts()
    print("R5 无临时脚本残留: %s" % ("ok" if not temps else "残留 %d 个 %s" % (len(temps), temps[:6])))
    if temps:
        fails.append("R5")

    legacy = channel1_legacy_mentions()
    print("R4 渠道口径一致: %s" % ("ok" if not legacy else "违规 %d 处 %s" % (len(legacy), legacy[:3])))
    if legacy:
        fails.append("R4")

    if fails:
        print("\nFAIL:", "、".join(fails))
        return 1
    print("\nPASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
