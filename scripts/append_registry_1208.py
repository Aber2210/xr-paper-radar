# -*- coding: utf-8 -*-
"""2026-12-08 批次入馆：按 base_id 幂等追加 58 篇到 papers/library/registry.jsonl。

口径：date = 拉取日 2026-12-08（公告日 2026-12-07，公告日≠拉取日，见报告与 MOC 状态注记）。
入馆前备份 registry.jsonl.bak-20261208。
"""
import json
import os
import shutil

REG = "papers/library/registry.jsonl"
BAK = REG + ".bak-20261208"
rows = json.load(open("data/scored_1208.json", encoding="utf-8"))

if not os.path.exists(BAK):
    shutil.copyfile(REG, BAK)
    print("backup ->", BAK)

exist = set()
for l in open(REG, encoding="utf-8"):
    if l.strip():
        exist.add(json.loads(l)["id"].split(":")[-1].split("v")[0])

add, skip = 0, 0
with open(REG, "a", encoding="utf-8") as f:
    for r in rows:
        bid = r["id"]
        if bid in exist:
            skip += 1
            continue
        rec = {
            "id": "arXiv:" + bid,
            "title": r["title"],
            "title_zh": r["title_zh"],
            "track": r["track"],
            "date": "2026-12-08",
            "value": r["value"],
            "grade": r["grade"],
            "scores": r["scores"],
            "status": "CURRENT",
            "evidence": r["evidence"],
            "fetch_level": r["level"],
            "fulltext_chars": r["chars"],
            "in_top10": bool(r["in_top10"]),
            "batch": "2026-12-08",
            "announce_day": "2026-12-07",
        }
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        add += 1
print("added", add, "skipped", skip)

n = sum(1 for l in open(REG, encoding="utf-8") if l.strip())
import collections
c = collections.Counter(json.loads(l)["grade"] for l in open(REG, encoding="utf-8") if l.strip())
legacy = 0
for l in open(REG, encoding="utf-8"):
    if l.strip():
        d = json.loads(l)
        if "grade" not in d:
            legacy += 1
print("registry lines", n, "grades", dict(c), "legacy(no grade)", legacy)
