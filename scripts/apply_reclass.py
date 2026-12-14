# -*- coding: utf-8 -*-
"""apply_reclass.py —— 把当前规则/override 的差集写入 registry + 笔记 frontmatter

安全约束：
  * 只改「规则派生行」（l2_conf 不是 manual/fixed），manual/fixed 一律不动；
  * 写前备份 registry（registry.jsonl.bak-<YYYYMMDD>，当天只备一次）；
  * 默认 dry-run，`--apply` 才写；写完提示重建前端。

用法：
    python scripts/apply_reclass.py            # 预演（列出将改条目）
    python scripts/apply_reclass.py --apply
"""
import argparse
import glob
import io
import json
import os
import re
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
sys.path.insert(0, "scripts")
import migrate_tracks as mt

REG = "papers/library/registry.jsonl"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    rows = [json.loads(l) for l in io.open(REG, encoding="utf-8") if l.strip()]
    notes = mt.load_note_text()
    changed = []
    for r in rows:
        if r.get("l2_conf") in ("manual", "fixed"):
            continue
        c = mt.classify(r, notes.get(r["id"].replace("arXiv:", ""), ("", "")))
        if (c["l1"], c["l2"], c["conf"]) != (r.get("l1"), r.get("l2"), r.get("l2_conf")):
            changed.append((r, c))

    print("将改 %d 条：" % len(changed))
    for r, c in changed:
        print("  %s  %s → %s  (%s)" % (r["id"], r.get("l2"), c["l2"], c["conf"]))
    if not changed:
        return 0
    if not args.apply:
        print("[dry-run] 加 --apply 落盘")
        return 0

    bak = "%s.bak-%s" % (REG, __import__("datetime").date.today().strftime("%Y%m%d"))
    if not os.path.exists(bak):
        shutil.copy2(REG, bak)
        print("备份 ->", bak)
    for r, c in changed:
        r["l1"], r["l2"], r["l2_conf"] = c["l1"], c["l2"], c["conf"]
    with io.open(REG, "w", encoding="utf-8", newline="") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    patched = 0
    for r, c in changed:
        bid = r["id"].replace("arXiv:", "")
        hits = glob.glob("papers/notes/%s__*.md" % bid) or glob.glob("papers/notes/*%s*.md" % bid)
        if not hits:
            print("  WARN 无笔记:", bid)
            continue
        p = hits[0]
        s = io.open(p, encoding="utf-8").read()
        head, sep, tail = s.partition("---\n\n")
        if not sep:
            print("  WARN frontmatter 解析失败:", p)
            continue
        h2 = re.sub(r"^l1:.*$", "l1: " + c["l1"], head, count=1, flags=re.M)
        h2 = re.sub(r"^l2:.*$", "l2: " + c["l2"], h2, count=1, flags=re.M)
        if "l2_conf:" in h2:
            h2 = re.sub(r"^l2_conf:.*$", "l2_conf: " + c["conf"], h2, count=1, flags=re.M)
        else:
            h2 = h2.rstrip("\n") + "\nl2_conf: " + c["conf"] + "\n"
        if h2 != head:
            io.open(p, "w", encoding="utf-8", newline="").write(h2 + sep + tail)
            patched += 1
    print("registry 已写；笔记已改 %d 篇。下一步：重建前端 + 冒烟。" % patched)
    return 0


if __name__ == "__main__":
    sys.exit(main())
