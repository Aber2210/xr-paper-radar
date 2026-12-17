# -*- coding: utf-8 -*-
"""2026-12-18 幂等入馆：60 篇（主批 54 + backfill-1218 6）追加到 papers/library/registry.jsonl。

红线：先备份 registry.jsonl.bak-20261218；按 arXiv id 幂等，重跑不重复追加。
backfill 行 date=2026-12-18、batch=backfill-1218、announce_type=replace。
"""
import collections, io, json, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY = "2026-12-18"
BF = "backfill-1218"

rows = json.load(io.open("data/scored_1218.json", encoding="utf-8"))
assert len(rows) == 60, len(rows)
assert sum(1 for r in rows if r["batch"] == DAY) == 54
assert sum(1 for r in rows if r["batch"] == BF) == 6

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
assert n == 2284, n
assert len(today) == 60 and len(main_today) == 54 and len(bf_today) == 6, (len(today), len(main_today), len(bf_today))
assert len(ids) == len(set(ids)), "存在重复 id"
assert sum(1 for r in main_today if r.get("in_top10")) == 10
assert all(not r.get("in_top10") for r in bf_today)
assert all(r.get("batch") == DAY and r.get("date") == DAY for r in main_today)
assert all(r.get("batch") == BF and r.get("date") == DAY and r.get("announce_type") == "replace" for r in bf_today)
assert sum(1 for r in today if r.get("grade_note")) == 1
assert all(("level" in r and "chars" in r and "recall" in r and "gist" in r and "published" in r) for r in today)
gc = collections.Counter(r["grade"] for r in all_rows)
assert gc["S"] == 43 and gc["A"] == 1247 and gc["B"] == 759 and gc["C"] == 235, dict(gc)
print("appended", len(add), "| registry rows now", n, "| today main", len(main_today), "bf", len(bf_today))
print("grades", dict(gc), "| unique ids", len(set(ids)), "| grade_note today", sum(1 for r in today if r.get("grade_note")))
