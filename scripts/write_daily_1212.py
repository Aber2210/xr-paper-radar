# -*- coding: utf-8 -*-
"""2026-12-12 当日三件套：7dim-table.md / scored.md / run_log.md"""
import collections, io, json, os, statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY = "2026-12-12"
ANN = "2026-12-11"
OUT = "papers/daily/%s" % DAY
os.makedirs(OUT, exist_ok=True)

rows = json.load(io.open("data/scored_1212.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1212.json", encoding="utf-8"))
g1, g2, g3, res = G["gate1"], G["gate2"], G["gate3"], G["residual"]
gd = collections.Counter(r["grade"] for r in rows)
mean_v = round(statistics.mean(r["value"] for r in rows), 3)
median_v = statistics.median(r["value"] for r in rows)
l1c = collections.Counter(r["l1"] for r in rows)
rec = collections.Counter(r["recall"].split(":")[0] for r in rows)
ev = collections.Counter(r["evidence"] for r in rows)
ge420 = [r for r in rows if r["value"] >= 4.20]
top = [r for r in rows if r["in_top10"]]
top.sort(key=lambda r: -r["value"])

# ---------------- 7dim-table ----------------
L = []
L.append("# 7 维对比表 · %s（%s 公告批次，入馆 %d 篇 = 关键词/扩展/共现命中 %d + 残差采纳 %d）"
         % (DAY, ANN, len(rows), len(rows) - res["adopted"], res["adopted"]))
L.append("")
L.append("权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 S≥4.20 且 blockbuster=true / A3.60–4.20 / B3.00–3.60 / C<3.00。")
L.append("公告日 **%s（周五）≠ 拉取日 %s（周六 02:30）**；12-11 单日组 **601 槽位 / 485 篇唯一**；12-12 组为周六 skipDays **无公告组**（listing 各分类 `declared=None`、`got=0`）。" % (ANN, DAY))
L.append("门③ 现算库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)，%d 条入窗、按 batch 剔除本批），today_max **%.2f** → margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` ⇒ **非重磅日，全批无 S**；4 篇达 4.20 分数线者按校准口径记 A（见 scored.md）。"
         % (g3["base"], g3["window_lo"], g3["window_hi"], g3["window_n"], g3["today_max"], g3["margin"],
            str(g3["heavy_day_raw"]).lower(), str(g3["blockbuster"]).lower(), str(g3["s_awarded"]).lower()))
L.append("")
L.append("## 主批（公告日 %s，%d 篇）" % (ANN, len(rows)))
L.append("")
L.append("| # | arXiv | 论文 | L1 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, r in enumerate(rows, 1):
    s = r["scores"]
    L.append("| %d | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s | %s | %s |"
             % (n, r["id"], r["title_zh"], r["l1"], r["track"], s["IMP"], s["NOV"], s["TEC"], s["EXP"],
                s["PER"], s["TRL"], s["REP"], r["value"], r["grade"], r["announce"], r["evidence"]))
L.append("")
L.append("## 统计")
L.append("")
L.append("- 档位：S 0 / A %d / B %d / C %d；均值 **%.3f**、中位 %.2f。" % (gd["A"], gd["B"], gd["C"], mean_v, median_v))
L.append("- L1 分布（8 类）：%s。" % " / ".join("%s %d" % (k, v) for k, v in l1c.most_common()))
L.append("- 召回来源：%s。" % " / ".join("%s %d" % (k, v) for k, v in rec.most_common()))
L.append("- 证据等级：FULL %d / PARTIAL %d（PARTIAL 均已在笔记与评分中显式标注按摘要级评估）。" % (ev["FULL"], ev["PARTIAL"]))
L.append("- 公告类型：new %d / cross %d。" % (sum(1 for r in rows if r["announce"] == "new"), sum(1 for r in rows if r["announce"] == "cross")))
L.append("- 达 4.20 分数线但未授 S：%s（门③ 未判重磅日）。" % "、".join("%s（%.2f）" % (r["id"], r["value"]) for r in sorted(ge420, key=lambda r: -r["value"])))
L.append("")
io.open(OUT + "/7dim-table.md", "w", encoding="utf-8").write("\n".join(L))

# ---------------- scored.md ----------------
S = []
S.append("# 评分明细与覆盖度校验 · %s" % DAY)
S.append("")
S.append("## 一、评分口径")
S.append("- 权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位由 `scripts/grade_caliber.py::assign_grade` 单点实现。")
S.append("- 评分依据：全文证据摘录（`data/excerpt_1212/g0*.txt`，硬换行折行合一后按数字密度取 Top4 滑窗）+ 4 组分组评分（g00–g03 各 13 篇）+ 主会话按标准权重重算总分（不采信分组自算总分）。")
S.append("- 证据等级：FULL %d / PARTIAL %d；PARTIAL 篇（%s）只在 note 中给摘要级结论，TEC/EXP 已相应压低。"
         % (ev["FULL"], ev["PARTIAL"], "、".join(r["id"] for r in rows if r["evidence"] == "PARTIAL")))
S.append("- 档位分布：S 0 / A %d / B %d / C %d（均值 %.3f、中位 %.2f）。S 为 0 是门③ 判定结果，不是评分缺失。" % (gd["A"], gd["B"], gd["C"], mean_v, median_v))
S.append("")
S.append("## 二、覆盖度三关")
S.append("- 门① 同质去重：最大 Jaccard **%.3f**（%s vs 库内 %s），阈值 0.62 → **%s**。"
         % (g1["max_jaccard"], g1["pair"][0], g1["pair"][1], "PASS" if g1["pass"] else "FAIL"))
S.append("  - Top5 相似对：%s" % "；".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in g1["top5"]))
S.append("- 门② L1 覆盖：定稿 Top10 覆盖 **%d 个 L1**（%s），任一 L1 ≤%d 篇 → **%s**；纯值 Top10 已满足，未触发回补（rescreen 空）。全批 %d 个 L1。"
         % (g2["n_l1"], " / ".join("%s %d" % (k, v) for k, v in g2["top10_l1"].items()),
            g2["cap"], "PASS" if g2["pass"] else "FAIL", len(l1c)))
S.append("- 门③ 价值天花板：today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)、%d 条入窗、剔除本批 batch）→ margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **非重磅日，S 不授予**。"
         % (g3["today_max"], g3["base"], g3["window_lo"], g3["window_hi"], g3["window_n"], g3["margin"],
            str(g3["heavy_day_raw"]).lower(), str(g3["blockbuster"]).lower(), str(g3["s_awarded"]).lower()))
S.append("  - 库内 Top10（进窗）：%s。" % " / ".join("%s %.2f（%s）" % (a.replace("arXiv:", ""), b, c) for a, b, c in g3["top10_lib"]))
S.append("  - 敏感性：本批最高分距均分差 %.3f，需 today_max 再高 %.3f 才触及 blockbuster 门槛（margin ≥ 0.05）；即便 2612.16139 MirR3R 的 NOV 由 5 上调至 5 亦不变（已在上限），若其 EXP 5→4 则 today_max 降至 %.2f、margin 进一步恶化 → 结论方向不变。"
         % (abs(g3["margin"]), 0.05 + abs(g3["margin"]), g3["today_max"] - 0.15))
S.append("")
S.append("## 三、定稿 Top10")
S.append("")
S.append("| # | arXiv | 论文 | L1 | 总分 | 档 |")
S.append("|---|---|---|---|---|---|")
for n, r in enumerate(top, 1):
    S.append("| %d | %s | %s | %s | %.2f | %s |" % (n, r["id"], r["title_zh"], r["l1"], r["value"], r["grade"]))
S.append("")
S.append("## 四、残差复核（第 3.5 步）")
S.append("- 扫描 **%d** 条 nonxr（分母为 `len(nonxr)`，另记 verdicts=%d），疑似漏检 **%d** 条（%.1f%%），采纳 **%d** 条并入候选池（占本批 %.1f%%）。"
         % (res["scanned"], res["verdicts"], res["flagged"], 100 * res["rate"], res["adopted"], 100.0 * res["adopted"] / len(rows)))
S.append("- 采纳条目 L1 分布：%s。" % " / ".join("%s %d" % (k, v) for k, v in res["by_track"].items()))
S.append("- 口径：残差只进人工挑选池，不自动入馆、不写 registry；采纳者仍走「全文抓取 → 评分 → 产物」全流程。")
S.append("")
io.open(OUT + "/scored.md", "w", encoding="utf-8").write("\n".join(S))

print("written", OUT)
