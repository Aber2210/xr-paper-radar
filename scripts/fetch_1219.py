# -*- coding: utf-8 -*-
"""2026-12-19 全文抓取驱动：主批 keep（53）+ backfill 池（3）串行抓取，抓完断言 manifest 覆盖（O-15 防复发）。

用法：python scripts/fetch_1219.py
"""
import json, io, os, subprocess, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PY = sys.executable

keep = json.load(io.open("data/xr_pool_1219_keep.json", encoding="utf-8"))
bf = json.load(io.open("data/backfill_pool_1219.json", encoding="utf-8"))
ids = sorted(keep) + sorted(bf)
print("ids", len(ids), "main", len(keep), "bf", len(bf))
cmd = [PY, "scripts/fetch_fulltext.py", "--ids", ",".join(ids),
       "--out", "data/fulltext/", "--abstracts", "data/raw/2026-12-19_all.jsonl"]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print(r.stdout[-3000:])
print("STDERR", r.stderr[-1500:])
print("RC", r.returncode)
man = json.load(io.open("data/fulltext/_manifest.json", encoding="utf-8"))
have = [p for p in ids if p in man]
print("manifest total", len(man), "| 本批覆盖 %d/%d" % (len(have), len(ids)))
missing = [p for p in ids if p not in man]
print("MISSING", missing)
bad = [(p, man[p].get("level"), man[p].get("evidence")) for p in have
       if man[p].get("evidence") not in ("FULL", "PARTIAL")]
print("非 FULL/PARTIAL:", bad)
short = [(p, man[p].get("chars")) for p in have if man[p].get("chars", 0) < 8000]
print("SHORT(<8000):", short)
