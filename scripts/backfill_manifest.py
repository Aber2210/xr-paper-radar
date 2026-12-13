# -*- coding: utf-8 -*-
"""backfill_manifest.py —— 从 data/fulltext/*.txt 的文件头重建 _manifest.json 条目

背景（STATUS O-15 / C-25）：2026-12-05 那次运行用了**仓库外的脚本变体**，把
_manifest.json 从 1,384 条整体覆盖成 19 条（净丢 1,365 条）；12-05 之后各批均走
fetch_fulltext.py 的合并写入，增量正常。全文 .txt 文件头保存了
LEVEL/EVIDENCE/CHARS/URL/FETCHED，足以重建——本脚本据此回填。

字段口径（2026-12-13 修正）：头部 `URL` 与变体格式的 `SOURCE` 一律映射到 **`url`**，
与 fetch_fulltext.py 写入口径一致。此前映射成 `source`，导致清单里出现两套字段名，
下游 `write_reports_*.py` 的 `MAN[id].get('url', '—')` 对回填条目静默输出 `—`。

规则：
  * 已存在的条目**不覆盖**（现网条目可能带更准的 title）；
  * 只补 manifest 缺失的 id；
  * 派生文件（`.joined` / `_top10_*`）不是 arXiv id，显式跳过；
  * 落盘走「临时文件 + os.replace」原子替换；
  * 默认 dry-run，加 --write 才落盘。

用法：
    python scripts/backfill_manifest.py            # 预演
    python scripts/backfill_manifest.py --write    # 写入
"""
import argparse
import glob
import io
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
FULLTEXT_DIR = "data/fulltext"
MANIFEST = os.path.join(FULLTEXT_DIR, "_manifest.json")

HDR = {"LEVEL": "level", "EVIDENCE": "evidence", "CHARS": "chars",
       "URL": "url", "SOURCE": "url", "FETCHED": "fetched"}

# 派生文件：文件名不是 arXiv base_id，不该进清单
DERIVED = re.compile(r"(\.joined$|^_)")


def parse_one(path):
    """返回 (id, entry) 或 (id, None)。"""
    pid = os.path.splitext(os.path.basename(path))[0]
    if DERIVED.search(pid):
        return pid, None                 # 派生文件，不入清单
    ent, title, in_hdr = {}, None, True
    with io.open(path, encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f):
            s = line.rstrip("\n")
            if in_hdr:
                m = re.match(r"^#\s*([A-Z]+):\s*(.*)$", s)
                if m:
                    key = HDR.get(m.group(1))
                    if key:
                        ent[key] = m.group(2).strip()
                    continue
                if s.strip() == "":
                    in_hdr = False       # 头部结束
                    continue
                in_hdr = False           # 没有空行也视作结束
            if title is None and s.strip():
                title = s.strip()
            if i > 60:
                break
    if "level" not in ent and "chars" not in ent:
        return pid, None                 # 不是带头的旧文件，跳过
    if "chars" in ent:
        try:
            ent["chars"] = int(ent["chars"])
        except ValueError:
            pass
    if title:
        ent["title"] = title[:160]
    return pid, ent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    man = {}
    if os.path.exists(MANIFEST):
        try:
            man = json.load(io.open(MANIFEST, encoding="utf-8"))
        except Exception as e:
            print("FATAL: 现有 _manifest.json 解析失败，拒绝继续（会覆盖历史）：%s" % e)
            return 2

    # 必须递归：旧批次把 .txt 放在 data/fulltext/<日期>/ 或 data/fulltext/backfill_*/ 子目录里
    # （2026-12-13 实测：顶层 1761 + 子目录 51，漏扫会少 51 条）。
    files = []
    for dirpath, _dirs, names in os.walk(FULLTEXT_DIR):
        files += [os.path.join(dirpath, n) for n in names if n.endswith(".txt")]
    added, skipped, bad, derived, conflict = [], [], [], [], []
    for p in files:
        pid, ent = parse_one(p)
        if ent is None:
            (derived if DERIVED.search(pid) else bad).append(pid)
            continue
        if pid in man:
            skipped.append(pid)
            # 同 id 但 chars 差异较大 → 记冲突，供人工看（不自动改）
            old, new = man[pid].get("chars"), ent.get("chars")
            if isinstance(old, int) and isinstance(new, int) and abs(old - new) > max(50, 0.02 * old):
                conflict.append((pid, old, new))
            continue
        man[pid] = ent
        added.append(pid)

    print("全文 .txt：%d 个" % len(files))
    print("  已在 manifest：%d（不覆盖）" % len(skipped))
    print("  可回填：%d" % len(added))
    print("  派生文件跳过：%d %s" % (len(derived), derived[:5]))
    print("  头部不可解析：%d %s" % (len(bad), bad[:5]))
    print("  chars 与现网差异 >2%%：%d %s" % (len(conflict), conflict[:3]))
    print("回填后 manifest 条目：%d（原 %d）" % (len(man), len(skipped)))

    if not args.write:
        print("\n[dry-run] 未写入；加 --write 落盘")
        return 0
    if not added:
        print("无需写入")
        return 0
    before_n = len(man) - len(added)
    tmp = MANIFEST + ".tmp"
    # indent=1 与 normalize_manifest.py 保持一致，避免两种缩进交替产生 diff 噪音
    with io.open(tmp, "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
    os.replace(tmp, MANIFEST)
    print("已写入 %s（%d 条；回填 %d 条，原有 %d 条未动）"
          % (MANIFEST, len(man), len(added), before_n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
