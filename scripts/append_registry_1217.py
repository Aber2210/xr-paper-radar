# -*- coding: utf-8 -*-
"""2026-12-17 幂等入馆：55 篇（主批 50 + backfill-1217 5）追加到 papers/library/registry.jsonl。

红线：先备份 registry.jsonl.bak-20261217；按 arXiv id 幂等，重跑不重复追加。
backfill 行 date=2026-12-17、batch=backfill-1217、announce_type=replace。
"""
import collections, io, json, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY = "2026-12-17"
BF = "backfill-1217"

rows = json.load(io.open("data/scored_1217.json", encoding="utf-8"))
assert len(rows) == 55, len(rows)
assert sum(1 for r in rows if r["batch"] == DAY) == 50
assert sum(1 for r in rows if r["batch"] == BF) == 5

P = "papers/library/registry.jsonl"
BU = P + ".bak-20261217"
if not os.path.exists(BU):
    shutil.copy2(P, BU)
    print("backup ->", BU)

have = set()
for l in io.open(P, encoding="utf-8"):
    if l.strip():
        have.add(json.loads(l)["id"])

add = []
for r in rows:
    rid = "arXiv:" + r["id"]
    if rid in have:
        continue
    rec = {
        "id": rid,
        "title": r["title"],
        "title_zh": r["title_zh"],
        "track": r["track"],
        "l1": r["l1"],
        "l2": r["l2"],
        "l2_conf": r["l2_conf"],
        "date": DAY,
        "value": r["value"],
        "grade": r["grade"],
    }
    if r.get("grade_note"):
        rec["grade_note"] = r["grade_note"]
    rec.update({
        "scores": r["scores"],
        "status": "CURRENT",
        "evidence": r["evidence"],
        "fetch_level": r["level"],
        "level": r["level"],
        "fulltext_chars": r["chars"],
        "chars": r["chars"],
        "in_top10": bool(r["in_top10"]),
        "batch": r["batch"],
        "announce_day": r["announce_day"],
        "announce_type": r["announce"],
        "published": r["published"],
        "recall": r["recall"],
        "gist": r["gist"],
    })
    add.append(rec)

with io.open(P, "a", encoding="utf-8", newline="") as f:
    for rec in add:
        f.write(json.dumps(rec, ensure_ascii=False) + "\r\n")

all_rows = [json.loads(l) for l in io.open(P, encoding="utf-8") if l.strip()]
n = len(all_rows)
ids = [r["id"] for r in all_rows]
today = [r for r in all_rows if r.get("batch") in (DAY, BF)]
main_today = [r for r in today if r.get("batch") == DAY]
bf_today = [r for r in today if r.get("batch") == BF]
assert n == 2224, n
assert len(today) == 55 and len(main_today) == 50 and len(bf_today) == 5, (len(today), len(main_today), len(bf_today))
assert len(ids) == len(set(ids)), "存在重复 id"
assert sum(1 for r in main_today if r.get("in_top10")) == 10
assert all(not r.get("in_top10") for r in bf_today)
assert all(r.get("batch") == DAY and r.get("date") == DAY for r in main_today)
assert all(r.get("batch") == BF and r.get("date") == DAY and r.get("announce_type") == "replace" for r in bf_today)
assert sum(1 for r in today if r.get("grade_note")) == 0
assert all(("level" in r and "chars" in r and "recall" in r and "gist" in r and "published" in r) for r in today)
gc = collections.Counter(r["grade"] for r in all_rows)
assert gc["S"] == 35 and gc["A"] == 1206 and gc["B"] == 750 and gc["C"] == 233, dict(gc)
print("appended", len(add), "| registry rows now", n, "| today main", len(main_today), "bf", len(bf_today))
print("grades", dict(gc), "| unique ids", len(set(ids)), "| grade_note today", sum(1 for r in today if r.get("grade_note")))
