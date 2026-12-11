# -*- coding: utf-8 -*-
"""2026-12-12 幂等入馆：52 篇追加到 papers/library/registry.jsonl。

红线：先备份 registry.jsonl.bak-20261212；按 (batch,id) 幂等，重跑不重复追加。
"""
import io, json, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY = "2026-12-12"

rows = json.load(io.open("data/scored_1212.json", encoding="utf-8"))
assert len(rows) == 52, len(rows)

P = "papers/library/registry.jsonl"
BU = P + ".bak-20261212"
if not os.path.exists(BU):
    shutil.copy2(P, BU)
    print("backup ->", BU)

have = set()
for l in io.open(P, encoding="utf-8"):
    if l.strip():
        d = json.loads(l)
        have.add((d.get("batch"), d["id"]))

add = []
for r in rows:
    if (DAY, "arXiv:" + r["id"]) in have:
        continue
    add.append({
        "id": "arXiv:" + r["id"],
        "title": r["title"],
        "title_zh": r["title_zh"],
        "track": r["track"],
        "l1": r["l1"],
        "l2": r["l2"],
        "l2_conf": r["l2_conf"],
        "date": DAY,
        "value": r["value"],
        "grade": r["grade"],
        "scores": r["scores"],
        "status": "CURRENT",
        "evidence": r["evidence"],
        "fetch_level": r["level"],
        "fulltext_chars": r["chars"],
        "in_top10": bool(r["in_top10"]),
        "batch": DAY,
        "announce_day": r["announce_day"],
    })

with io.open(P, "a", encoding="utf-8") as f:
    for d in add:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")

n = sum(1 for l in io.open(P, encoding="utf-8") if l.strip())
print("appended", len(add), "registry rows now", n)
