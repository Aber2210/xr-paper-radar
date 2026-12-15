# -*- coding: utf-8 -*-
"""2026-12-16 补抓：残差采纳 23 篇中尚未抓取的 id（manifest 已有则跳过）。"""
import json, io, os, subprocess, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PY = sys.executable

keep = json.load(io.open("data/xr_pool_1216_keep.json", encoding="utf-8"))
man = json.load(io.open("data/fulltext/_manifest.json", encoding="utf-8"))
ids = [p for p in sorted(keep) if p not in man or man[p].get("evidence") not in ("FULL", "PARTIAL")]
print("to fetch", len(ids), ids)
if ids:
    cmd = [PY, "scripts/fetch_fulltext.py", "--ids", ",".join(ids),
           "--out", "data/fulltext/", "--abstracts", "data/raw/2026-12-16.jsonl"]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout[-2000:])
    print("RC", r.returncode)
man = json.load(io.open("data/fulltext/_manifest.json", encoding="utf-8"))
bf = json.load(io.open("data/backfill_pool_1216.json", encoding="utf-8"))
allids = sorted(keep) + sorted(bf)
have = [p for p in allids if p in man]
print("manifest total", len(man), "| 覆盖 %d/%d" % (len(have), len(allids)))
print("MISSING", [p for p in allids if p not in man])
print("bad", [(p, man[p].get("level"), man[p].get("evidence")) for p in have if man[p].get("evidence") not in ("FULL", "PARTIAL")])
print("SHORT", [(p, man[p].get("chars")) for p in have if man[p].get("chars", 0) < 8000])
