# -*- coding: utf-8 -*-
"""2026-12-08：把证据卡压成「速览卡」（约 1.2k 字符/篇），用于 7 维初评；Top 候选再回读全文。"""
import json
import os
import re

ids_pool = json.load(open("data/xr_pool_1208_keep.json", encoding="utf-8"))
ids_res = [f["id"] for f in json.load(open("data/residual_1208.json", encoding="utf-8"))["flagged"]]
ids = sorted(set(ids_pool) | set(ids_res))

out = []
for pid in ids:
    p = f"data/cards_1208/{pid}.txt"
    if not os.path.exists(p):
        continue
    t = open(p, encoding="utf-8").read()
    head = t.split("\n")[0]
    title = ids_pool.get(pid, {}).get("title", "")
    absm = re.search(r"摘要: (.+)", t)
    ab = absm.group(1) if absm else ""
    resl = re.findall(r"^  - (.+)$", t, re.M)[:5]
    conm = re.search(r"结论/局限: (.+)", t)
    con = conm.group(1) if conm else ""
    out.append(f"{head}\nT: {title}\nA: {ab[:640]}\nR: " + " || ".join(r[:180] for r in resl) +
               ("\nC: " + con[:300] if con else ""))

blob = "\n\n".join(out)
open("data/cards_1208/_brief.txt", "w", encoding="utf-8").write(blob)
print("brief chars", len(blob), "papers", len(out))
half = len(out) // 2
open("data/cards_1208/_brief_a.txt", "w", encoding="utf-8").write("\n\n".join(out[:half]))
open("data/cards_1208/_brief_b.txt", "w", encoding="utf-8").write("\n\n".join(out[half:]))
print("a:", half, "b:", len(out) - half)
