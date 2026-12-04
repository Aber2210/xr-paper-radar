# -*- coding: utf-8 -*-
"""生成 2026-12-05 报告第四节（全量 7 维表 + 档位分布）到 data/_rep_p4.md。"""
import collections
import io
import json

S = json.load(open("data/scored_1205.json", encoding="utf-8"))
MAIN = [x for x in S if x["batch"] == "2026-12-05"]
BF = [x for x in S if x["batch"] == "backfill-1205"]
MAIN.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
BF.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))

L = []
L.append("### 4.1 主批（68 篇 = 55 新 + 13 残差采纳，按加权降序）\n\n")
L.append("> 68 篇里含 5 篇 C 级（仅入馆、不解读）：2612.04844、2612.05985、2612.06274、2612.04994、2612.04761。\n\n")


def table(rows):
    head = ("| 排名 | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 证据 |\n"
            "|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|\n")
    out = [head]
    for i, p in enumerate(rows, 1):
        sc = p["scores"]
        gr = p["grade"] + ("†" if p["value"] >= 4.20 and p["grade"] == "A" else "")
        cells = [str(i), p["id"], p["title_zh"].replace("|", "/"), p["track"],
                 str(sc["IMP"]), str(sc["NOV"]), str(sc["TEC"]), str(sc["EXP"]),
                 str(sc["PER"]), str(sc["TRL"]), str(sc["REP"]),
                 "**" + format(p["value"], ".2f") + "**", gr, p["evidence"]]
        out.append("| " + " | ".join(cells) + " |\n")
    return "".join(out)


L.append(table(MAIN))
L.append("\n### 4.2 backfill-1205（6 篇 replace 旧稿，不参与重磅日判定）\n\n")
L.append("> 首发月份按 arXiv id 前缀推定；RSS `published` 全为 2026-12-04，是 replacement 公告日而非首发日。\n\n")


def table_bf(rows):
    head = ("| 排名 | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 首发月 | 证据 |\n"
            "|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|\n")
    out = [head]
    for i, p in enumerate(rows, 1):
        sc = p["scores"]
        fm = "20%s-%s" % (p["id"][:2], p["id"][2:4])
        cells = [str(i), p["id"], p["title_zh"].replace("|", "/"), p["track"],
                 str(sc["IMP"]), str(sc["NOV"]), str(sc["TEC"]), str(sc["EXP"]),
                 str(sc["PER"]), str(sc["TRL"]), str(sc["REP"]),
                 "**" + format(p["value"], ".2f") + "**", p["grade"], fm, p["evidence"]]
        out.append("| " + " | ".join(cells) + " |\n")
    return "".join(out)


L.append(table_bf(BF))
L.append("\n### 4.3 档位分布\n\n")
L.append("| 批次 | 篇数 | S | A | B | C | 最高分 | 最低分 | 中位 |\n")
L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|\n")


def row(name, rows):
    c = collections.Counter(p["grade"] for p in rows)
    vals = sorted(p["value"] for p in rows)
    med = (vals[len(vals) // 2] if len(vals) % 2 == 1
           else (vals[len(vals) // 2 - 1] + vals[len(vals) // 2]) / 2.0)
    return ("| " + name + " | " + str(len(rows)) + " | " + str(c["S"]) + " | " + str(c["A"]) + " | "
            + str(c["B"]) + " | " + str(c["C"]) + " | " + format(max(vals), ".2f") + " | "
            + format(min(vals), ".2f") + " | " + format(med, ".2f") + " |\n")


L.append(row("2026-12-05（主批）", MAIN))
L.append(row("backfill-1205", BF))
L.append(row("合计", S))
L.append("\n")

# 赛道 × 档位 交叉表
L.append("### 4.4 赛道 × 档位交叉表（全批 74 篇）\n\n")
L.append("| 赛道 | 篇数 | S | A | B | C | 均分 |\n|---|---:|---:|---:|---:|---:|---:|\n")
by_track = collections.defaultdict(list)
for p in S:
    by_track[p["track"]].append(p)
for t, rows in sorted(by_track.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    c = collections.Counter(p["grade"] for p in rows)
    L.append("| " + t + " | " + str(len(rows)) + " | " + str(c["S"]) + " | " + str(c["A"]) + " | "
             + str(c["B"]) + " | " + str(c["C"]) + " | "
             + format(sum(p["value"] for p in rows) / len(rows), ".2f") + " |\n")
L.append("\n")

io.open("data/_rep_p4.md", "w", encoding="utf-8").writelines(L)
print("part4 ok", len(MAIN), len(BF), len(S))
