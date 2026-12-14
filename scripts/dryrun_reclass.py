# -*- coding: utf-8 -*-
"""dryrun_reclass.py —— 用当前 migrate_tracks 规则重算全库 l1/l2，与 registry 比对出差集

只读：不写 registry。用于规则修改后的影响评估（先看 diff 再决定是否 --apply）。

用法：
    python scripts/dryrun_reclass.py                 # 打印统计 + 前 N 条
    python scripts/dryrun_reclass.py --out data/x.md # 写明细
"""
import argparse
import collections
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import migrate_tracks as mt

os.chdir(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--limit", type=int, default=30)
    args = ap.parse_args()

    rows = [json.loads(l) for l in open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
    notes = mt.load_note_text()
    diff, same = [], 0
    for r in rows:
        # manual / fixed 是迁移时人工裁决过的，规则重算不得覆盖——只评估规则派生行
        if r.get("l2_conf") in ("manual", "fixed"):
            continue
        bid = r["id"].replace("arXiv:", "")
        c = mt.classify(r, notes.get(bid, ("", "")))
        new_l2, old_l2 = c["l2"], r.get("l2")
        if new_l2 == old_l2:
            same += 1
        else:
            diff.append({"id": r["id"], "title": (r.get("title_zh") or r.get("title") or "")[:52],
                         "old": old_l2, "new": new_l2, "conf": c["conf"], "hits": c["hits"]})

    total = len([r for r in rows if r.get("l2_conf") not in ("manual", "fixed")])
    print("规则派生行 %d 条（另有 %d 条为人工裁决，跳过）：不变 %d，变化 %d（%.2f%%）"
          % (total, len(rows) - total, same, len(diff), 100.0 * len(diff) / max(1, total)))
    print("变动方向（old → new）：")
    for (o, n), k in collections.Counter((d["old"], d["new"]) for d in diff).most_common(10):
        print("  %-22s → %-22s %d" % (o, n, k))
    print("\n前 %d 条明细：" % min(args.limit, len(diff)))
    for d in diff[:args.limit]:
        print("  %s | %s | %s → %s | %s" % (d["id"], d["title"], d["old"], d["new"], d["conf"]))

    if args.out:
        lines = ["# 重分类 dry-run 差集（规则修改后）", "",
                 "> 由 `scripts/dryrun_reclass.py` 生成，**未写 registry**。",
                 "> 全库 %d 条，变化 %d 条。" % (len(rows), len(diff)), "",
                 "| id | 标题 | 旧 L2 | 新 L2 | 新置信度 | 命中词 |", "|---|---|---|---|---|---|"]
        for d in diff:
            lines.append("| %s | %s | %s | %s | %s | %s |"
                         % (d["id"], d["title"].replace("|", "/"), d["old"], d["new"], d["conf"], d["hits"]))
        io.open(args.out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        print("\n明细 -> %s" % args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
