import json

S = json.load(open("data/scored_1204.json", encoding="utf-8"))
MAIN = [x for x in S if x["batch"] == "2026-12-04"]
BF = [x for x in S if x["batch"] == "backfill-1204"]
KEY = (-1)
MAIN.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
BF.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))

L = []
L.append("## 四、当日全量 7 维度对比表\n\n")
L.append("> 权重 IMP0.20 · NOV0.20 · TEC0.15 · EXP0.15 · PER0.15 · TRL0.08 · REP0.07；\n")
L.append("> 档位：S ≥4.20 且 `blockbuster=true`（margin ≥ 0.05）/ A 3.60–4.20 / B 3.00–3.60 / C < 3.00。\n")
L.append("> 括号内为并列序号；总分相同的按 IMP、NOV、arXiv 号排序。\n\n")

def table(rows, with_rank=True):
    head = "| 排名 | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 证据 |\n"
    sep = "|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|\n"
    out = [head, sep]
    for i, p in enumerate(rows, 1):
        sc = p["scores"]
        cells = [
            str(i),
            p["id"],
            p["title_zh"].replace("|", "/"),
            p["track"],
            str(sc["IMP"]), str(sc["NOV"]), str(sc["TEC"]), str(sc["EXP"]),
            str(sc["PER"]), str(sc["TRL"]), str(sc["REP"]),
            "**" + format(p["value"], ".2f") + "**",
            p["grade"],
            p["evidence"],
        ]
        out.append("| " + " | ".join(cells) + " |\n")
    return "".join(out)

L.append("### 4.1 主批（" + str(len(MAIN)) + " 篇 = 46 新 + 10 残差采纳，按加权降序）\n\n")
L.append(table(MAIN))
L.append("\n")
L.append("### 4.2 backfill-1204（" + str(len(BF)) + " 篇 replace 旧稿，不参与重磅日判定）\n\n")
L.append(table(BF))
L.append("\n")

L.append("### 4.3 档位分布\n\n")
L.append("| 批次 | 篇数 | S | A | B | C | 最高分 | 最低分 | 中位 |\n")
L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|\n")

def row(name, rows):
    c = {"S": 0, "A": 0, "B": 0, "C": 0}
    for p in rows:
        c[p["grade"]] = c.get(p["grade"], 0) + 1
    vals = sorted(p["value"] for p in rows)
    med = vals[len(vals) // 2] if len(vals) % 2 == 1 else (vals[len(vals) // 2 - 1] + vals[len(vals) // 2]) / 2.0
    return ("| " + name + " | " + str(len(rows)) + " | " + str(c["S"]) + " | " + str(c["A"]) + " | "
            + str(c["B"]) + " | " + str(c["C"]) + " | " + format(max(vals), ".2f") + " | "
            + format(min(vals), ".2f") + " | " + format(med, ".2f") + " |\n")

L.append(row("2026-12-04（主批）", MAIN))
L.append(row("backfill-1204", BF))
L.append(row("合计", S))
L.append("\n")
L.append("> 主批 56 篇中 **17 篇 ≥4.00**、**2 篇 ≥4.20**、42 篇 A（75.0%）、4 篇 C（7.1%）；Top10 均分 **"
         + format(sum(sorted((p["value"] for p in MAIN), reverse=True)[:10]) / 10.0, ".3f") + "**，比 12-03 批的 4.214 低 0.075。\n")
L.append("> C 级 4 篇仅入馆、不解读：" + "、".join(p["id"] for p in S if p["grade"] == "C") + "。\n")

open(".tmp_1204_p4.md", "w", encoding="utf-8").write("".join(L))
print("ok", len(MAIN), len(BF))
