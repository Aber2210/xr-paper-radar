# -*- coding: utf-8 -*-
"""backfill_manifest.py —— 从 data/fulltext/*.txt 的文件头重建 _manifest.json 条目

背景（STATUS O-15）：老版 fetch_fulltext.py 每批**覆盖**写 _manifest.json，导致历史条目丢失。
修复后改为合并写入，但已被覆盖的 1,401 条不会自己回来。全文 .txt 文件头保存了
LEVEL/EVIDENCE/CHARS/URL/FETCHED，足以重建——本脚本据此回填。

规则：
  * 已存在的条目**不覆盖**（现网条目可能带更准的 title/source）；
  * 只补 manifest 缺失的 id；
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

HDR = {"LEVEL": "level", "EVIDENCE": "evidence", "CHARS": "chars", "URL": "source", "FETCHED": "fetched"}


def parse_one(path):
    """返回 (id, entry) 或 (id, None)。"""
    pid = os.path.splitext(os.path.basename(path))[0]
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
    added, skipped, bad, conflict = [], [], [], []
    for p in files:
        pid, ent = parse_one(p)
        if ent is None:
            bad.append(pid)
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
    print("  头部不可解析：%d %s" % (len(bad), bad[:5]))
    print("  chars 与现网差异 >2%%：%d %s" % (len(conflict), conflict[:3]))
    print("回填后 manifest 条目：%d（原 %d）" % (len(man), len(skipped)))

    if not args.write:
        print("\n[dry-run] 未写入；加 --write 落盘")
        return 0
    if not added:
        print("无需写入")
        return 0
    json.dump(man, io.open(MANIFEST, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("已写入 %s（%d 条）" % (MANIFEST, len(man)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
