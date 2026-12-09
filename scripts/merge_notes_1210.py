# -*- coding: utf-8 -*-
"""合并 6 组笔记素材 → data/notes_digest_1210.json，并核对 id 覆盖与键齐全。"""
import glob, io, json

D = {}
for p in sorted(glob.glob("data/notes_1210/g*.json")):
    d = json.load(io.open(p, encoding="utf-8"))
    D.update(d)
    print(p, len(d))
rows = json.load(io.open("data/scored_1210.json", encoding="utf-8"))
nonc = [r for r in rows if r["grade"] != "C"]
print("digest", len(D), "non-C", len(nonc))
print("missing", [r["id"] for r in nonc if r["id"] not in D])
print("extra", [i for i in D if i not in {r["id"] for r in nonc}])
KEYS = ["zh", "one", "problem", "method", "results", "contrib", "limits", "relation",
        "repro", "action", "tags", "slug"]
bad = {i: [k for k in KEYS if not (v.get(k) if k != "tags" else v.get("tags"))] for i, v in D.items()}
bad = {k: v for k, v in bad.items() if v}
print("bad keys", bad)
json.dump(D, io.open("data/notes_digest_1210.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
lens = {i: len(v["method"]) for i, v in D.items()}
print("method len min/max", min(lens.values()), max(lens.values()))
print("relation len max", max(len(v["relation"]) for v in D.values()))
