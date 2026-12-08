# -*- coding: utf-8 -*-
"""生成 2026-12-09 报告的表格与附录碎片（表 / 剔除清单）。"""
import io
import json
import os

OUT = r"D:/Agent/.tmp/rpt1209"
if not os.path.isdir(OUT):
    os.makedirs(OUT)

S = json.load(io.open("data/scored_1209.json", encoding="utf-8"))
S.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))

rows = [
    "| # | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档位 |",
    "|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:--:|",
]
for i, r in enumerate(S, 1):
    s = r["scores"]
    title = r["title"].replace("|", " ")[:60]
    rows.append(
        "| %d | [%s](https://arxiv.org/abs/%s) %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s |"
        % (i, r["id"], r["id"], title, r["track"],
           s["IMP"], s["NOV"], s["TEC"], s["EXP"], s["PER"], s["TRL"], s["REP"],
           r["value"], r["grade"]))
io.open(OUT + "/table.md", "w", encoding="utf-8", newline="\n").write("\n".join(rows) + "\n")

D = json.load(io.open("data/xr_drop_1209.json", encoding="utf-8"))
lines = []
for k in sorted(D):
    v = D[k]
    t = v["title"].replace("|", " ").strip()
    if len(t) > 62:
        t = t[:62] + "…"
    lines.append("- `%s`：%s ｜%s" % (k, t, v.get("drop_reason", "")))
io.open(OUT + "/drops.md", "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

print("table rows", len(rows) - 2, "drops", len(lines))
