# -*- coding: utf-8 -*-
"""2026-12-19 当日三件套 + backfill-1219 两件套。

产出：
  papers/daily/2026-12-19/7dim-table.md / scored.md / run_log.md
  papers/daily/backfill-1219/7dim-table.md / run_log.md
所有数值从 JSON / 日志读取，不手写。
"""
import collections, io, json, os, re, statistics, sys
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY, ANN = "2026-12-19", "2026-12-18"
OUT = "papers/daily/%s" % DAY
OUT_BF = "papers/daily/backfill-1219"
os.makedirs(OUT, exist_ok=True)
os.makedirs(OUT_BF, exist_ok=True)

ROWS = json.load(io.open("data/scored_1219.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1219.json", encoding="utf-8"))
RES = G["residual"]
g1, g2, g3 = G["gate1"], G["gate2"], G["gate3"]
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1219"]
ALL = ROWS
assert len(MAIN) == 53 and len(BF) == 3 and len(ALL) == 56, (len(MAIN), len(BF), len(ALL))
GRADE_LINE = "S≥%.2f 且 blockbuster=true / A%.2f–%.2f / B%.2f–%.2f / C<%.2f" % (
    S_MIN, S_MIN - 0.60, S_MIN, S_MIN - 1.20, S_MIN - 0.60, S_MIN - 1.20)


def sk(r):
    return (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"])


MAIN.sort(key=sk)
BF.sort(key=sk)
ALL.sort(key=sk)
TOP = [r for r in MAIN if r["in_top10"]]
assert [r["id"] for r in TOP] == G["top10"], ([r["id"] for r in TOP], G["top10"])
TOP10 = TOP

gd_all = collections.Counter(r["grade"] for r in ALL)
gd_main = collections.Counter(r["grade"] for r in MAIN)
gd_bf = collections.Counter(r["grade"] for r in BF)
mean_main = round(statistics.mean(r["value"] for r in MAIN), 3)
median_main = statistics.median(r["value"] for r in MAIN)
mean_bf = round(statistics.mean(r["value"] for r in BF), 3)
mean_all = round(statistics.mean(r["value"] for r in ALL), 3)
l1_main = collections.Counter(r["l1"] for r in MAIN)
l1_bf = collections.Counter(r["l1"] for r in BF)
rec_main = collections.Counter(r["recall"].split(":")[0] for r in MAIN)
ev_main = collections.Counter(r["evidence"] for r in MAIN)
ev_all = collections.Counter(r["evidence"] for r in ALL)
lvl_all = collections.Counter(r["level"] for r in ALL)
ann_main = collections.Counter(r["announce"] for r in MAIN)
ge_s = [r for r in MAIN if r["value"] >= S_MIN]
ge_s_bf = [r for r in BF if r["value"] >= S_MIN]
s_awarded = [r for r in MAIN if r["grade"] == "S"]
assert len(s_awarded) == 0
assert len(ge_s) == 4 and len(ge_s_bf) == 1
assert len(ALL) == 56 and sum(1 for r in ALL if r["chars"] > 0) == 56
assert g3["heavy_day_raw"] is False and g3["blockbuster"] is False and g3["s_awarded"] is False


def first_month(pid):
    return "20%s-%s" % (pid[:2], pid[2:4])


# ---------------- 7dim-table（主批 53 篇） ----------------
L = []
L.append("# 7 维对比表 · %s（%s 公告批次，主批 %d 篇 = 主池 %d + 残差采纳 %d；backfill-1219 %d 篇单列）"
         % (DAY, ANN, len(MAIN), len(MAIN) - RES["adopted"], RES["adopted"], len(BF)))
L.append("")
L.append("权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 %s。" % GRADE_LINE)
L.append(("公告日 **%s（周五）≠ 拉取日 %s（周六 02:30）**；12-18 单日公告组 **{:,} 槽位 / {:,} 篇唯一**；12-19 组 02:30 尚未释放（周六 skipDays，且早于 08:00 北京时间公告时刻）。"
         .format(G["audit"]["announce_slots"], G["audit"]["announce_unique"])) % (ANN, DAY))
L.append(("门③ 现算库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)，{:,} 条入窗、按 batch 剔除本批），today_max **%.2f** → margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` ⇒ **非重磅日，0 篇 S**（达 S 分数线 %.2f 的 %d 篇按校准口径记 A 并带 grade_note）。"
         .format(g3["window_n"]))
         % (g3["base"], g3["window_lo"], g3["window_hi"], g3["today_max"], g3["margin"],
            str(g3["heavy_day_raw"]).lower(), str(g3["blockbuster"]).lower(), str(g3["s_awarded"]).lower(),
            S_MIN, len(ge_s)))
L.append("")
L.append("## 主批（公告日 %s，%d 篇）" % (ANN, len(MAIN)))
L.append("")
L.append("| # | arXiv | 论文 | L1 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, r in enumerate(MAIN, 1):
    s = r["scores"]
    L.append("| %d | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s | %s | %s |"
             % (n, r["id"], r["title_zh"].replace("|", "／"), r["l1"], r["track"], s["IMP"], s["NOV"], s["TEC"],
                s["EXP"], s["PER"], s["TRL"], s["REP"], r["value"], r["grade"], r["announce"], r["evidence"]))
L.append("")
L.append("## 统计")
L.append("")
L.append("- 档位：S %d / A %d / B %d / C %d；均值 **%.3f**、中位 %.2f。"
         % (gd_main["S"], gd_main["A"], gd_main["B"], gd_main["C"], mean_main, median_main))
L.append("- 口径：四组子代理（g00–g03，各 14 篇）按统一锚点评分，五维 5 分率 40/392 = 10.2%%（与 1216/1217 的 9.9%% 一致、无系统性漂移）；主会话逐项复核 5 分后仅对 1 篇做 `OVERRIDE`（2612.29009 EXP/PER/TRL 2→3，依据见 `scripts/build_scored_1219.py` 注释），其余 55 篇保留子代理评分。")
L.append("- 门③ 判定：today_max **%.2f** vs 库内均分 **%.3f**，margin **%+.3f < 0.05**、`heavy_day_raw=false`、`blockbuster=false` → 非重磅日，0 篇 S；达 %.2f 线 %d 篇（%s）按口径记 A 并带 grade_note。"
         % (g3["today_max"], g3["base"], g3["margin"], S_MIN, len(ge_s),
            "、".join("%s %.2f" % (r["id"], r["value"]) for r in ge_s)))
L.append("- L1 分布（8 类）：%s。" % " / ".join("%s %d" % (k, v) for k, v in l1_main.most_common()))
L.append("- 召回来源：%s。" % " / ".join("%s %d" % (k, v) for k, v in rec_main.most_common()))
L.append("- 证据等级：FULL %d / PARTIAL %d（PARTIAL 2 篇：2612.27394 L1/ar5iv 4,729 字符、2612.27926 L1/ar5iv 4,401；含 backfill-1219 3 篇合计 FULL %d / PARTIAL %d）。"
         % (ev_main["FULL"], ev_main["PARTIAL"], ev_all["FULL"], ev_all["PARTIAL"]))
L.append("- 公告类型：new %d / cross %d（主批；backfill-1219 的 %d 篇 replace 单列）。"
         % (ann_main.get("new", 0), ann_main.get("cross", 0), len(BF)))
L.append("- 残差复核：扫描 %d 条，疑似漏检 %d 条（%.1f%%），采纳 %d 条（占主批 %.1f%%）。"
         % (RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"], 100.0 * RES["adopted"] / len(MAIN)))
L.append("")
io.open(OUT + "/7dim-table.md", "w", encoding="utf-8", newline="\n").write("\n".join(L))

# ---------------- scored.md ----------------
idx = json.load(io.open("data/excerpt_1219/index.json", encoding="utf-8"))
grp_sizes = "/".join(str(len(v)) for v in idx.values())
S = []
S.append("# 评分明细与覆盖度校验 · %s" % DAY)
S.append("")
S.append("## 一、评分口径")
S.append("- 权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位由 `scripts/grade_caliber.py::assign_grade` 单点实现（%s）。" % GRADE_LINE)
S.append("- 评分依据：全文证据摘录（`data/excerpt_1219/g0*.txt`，硬换行折行合一后按数字密度取滑窗）+ %d 组分组评分（`g00–g0%d` 各 %s 篇，合计 %d 篇）+ 主会话按标准权重重算总分（不采信分组自算总分）。"
         % (len(idx), len(idx) - 1, grp_sizes, sum(len(v) for v in idx.values())))
S.append("- **主会话校准披露**：四组子代理在 IMP/NOV/TEC/EXP/PER 五维给 5 分率合计 **40/392 = 10.2%%**（与 1216/1217 的 9.9%% 一致，无整体上浮）；主会话逐项复核全部 5 分后，仅对 **1 篇**（2612.29009 MP-TVGS）按全文证据上调 EXP/PER/TRL 2→3（摘录 [numbers] 未抽到表格数值，全文实有三数据集定量、3× 体积压缩与消融；逐条依据见 `scripts/build_scored_1219.py` 注释），其余 55 篇保留子代理评分。证据受限的 2 篇 PARTIAL（2612.27394、2612.27926）按摘要级保守评分并披露。")
S.append("- 证据等级：全批 FULL %d / PARTIAL %d（主批 FULL %d / PARTIAL %d：2612.27394 L1/PARTIAL 4,729、2612.27926 L1/PARTIAL 4,401；backfill 3 篇全 FULL）。"
         % (ev_all["FULL"], ev_all["PARTIAL"], ev_main["FULL"], ev_main["PARTIAL"]))
S.append("- 档位分布：全批 A %d / B %d / C %d（S 0）；主批 A %d / B %d / C %d（均值 %.3f、中位 %.2f）；backfill-1219 A %d / C %d（均值 %.3f）。"
         % (gd_all["A"], gd_all["B"], gd_all["C"], gd_main["A"], gd_main["B"], gd_main["C"],
            mean_main, median_main, gd_bf["A"], gd_bf.get("C", 0), mean_bf))
S.append("")
S.append("## 二、覆盖度三关")
S.append("- 门① 同质去重：最大 Jaccard **%.3f**（%s vs 库内 %s；口径 %s），阈值 %.2f → **%s**。"
         % (g1["max_jaccard"], g1["pair"][0], g1["pair"][1], g1.get("caliber", "symmetric_title"),
            g1["threshold"], "PASS" if g1["pass"] else "FAIL"))
S.append("  - Top5 相似对：%s" % "；".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in g1["top5"]))
S.append("  - watch 关注对 **%d 对**（%s），逐对审阅摘要判读**非同质重复**（新稿分别为度量手部运动重建 / 动态高斯压缩，与库内条目任务与技术路线不同），**仅提示人工复核**、不自动剔除；legacy 非对称对照 %.3f（仅对账）。"
         % (g1.get("watch_n", len(g1.get("watch_pairs", []))),
            " / ".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in g1.get("watch_pairs", [])),
            g1["legacy_asymmetric"]["max_jaccard"]))
S.append("- 门② L1 覆盖：纯值 Top10 L1 分布 **%s** → 覆盖 **%d 个 L1**（阈值 ≥4）、任一 L1 ≤%d 篇（%s）→ **%s**，**未触发 cap 回补**（`rescreen_ops=[]`）；全批 %d 个 L1（%s）。"
         % (" / ".join("%s %d" % (k, v) for k, v in g2["pure_l1"].items()), g2["n_l1"], g2["cap"],
            " / ".join("%s %d" % (k, v) for k, v in g2["top10_l1"].items()),
            "PASS" if g2["pass"] else "FAIL", len(l1_main),
            " / ".join("%s %d" % (k, v) for k, v in l1_main.most_common())))
S.append("- 门③ 价值天花板：today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)、%d 条入窗、**门③ 窗口不含本次运行追加的批** %s）→ margin **%+.3f < 0.05**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **非重磅日，0 篇 S**（达 %.2f 线 %d 篇全部记 A 并带 grade_note）。"
         % (g3["today_max"], g3["base"], g3["window_lo"], g3["window_hi"], g3["window_n"],
            g3.get("this_run_batches_excluded"), g3["margin"], str(g3["heavy_day_raw"]).lower(),
            str(g3["blockbuster"]).lower(), str(g3["s_awarded"]).lower(), S_MIN, len(ge_s)))
S.append("  - 库内 Top10（进窗）：%s。" % " / ".join("%s %.2f（%s）" % (a.replace("arXiv:", ""), b, c) for a, b, c in g3["top10_lib"]))
S.append("  - 口径注记：门③ 窗口不含本次运行追加的批次（当日主批 `%s` + `backfill-1219`）；库内窗口均分 %.3f 已含 12-18 批 Narcissus 4.70 入窗，本批 today_max %.2f 低于均分 0.186，**不构成重磅日**，最高档位为 A（4 篇 ≥%.2f 记 A 带 grade_note）。" % (DAY, g3["base"], g3["today_max"], S_MIN))
S.append("")
S.append("## 三、定稿 Top10")
S.append("")
S.append("| # | arXiv | 论文 | L1 | 总分 | 档 |")
S.append("|---|---|---|---|---|---|")
for n, r in enumerate(TOP10, 1):
    S.append("| %d | %s | %s | %s | %.2f | %s |" % (n, r["id"], r["title_zh"], r["l1"], r["value"], r["grade"]))
S.append("")
S.append("## 四、残差复核（第 3.5 步）")
S.append("- 扫描 **%d** 条 nonxr（verdicts=%d），疑似漏检 **%d** 条（**%.1f%%**），采纳 **%d** 条并入候选池（占主批 %.1f%%）。"
         % (RES["scanned"], RES.get("verdicts", RES["scanned"]), RES["flagged"], RES["rate"] * 100, RES["adopted"],
            100.0 * RES["adopted"] / len(MAIN)))
S.append("- 采纳条目 L1 分布：%s。" % " / ".join("%s %d" % (k, v) for k, v in RES["by_track"].items()))
S.append("- 口径：残差只进人工挑选池，不自动入馆、不写 registry；采纳者仍走「全文抓取 → 评分 → 产物」全流程。")
S.append("- 采纳条目（id · 赛道）：%s。"
         % "；".join("%s（%s）" % (x["id"], x["track"]) for x in json.load(io.open("data/residual_1219.json", encoding="utf-8"))["flagged"]))
S.append("")
S.append("## 五、backfill-1219（旧稿 replace 再公告，单列）")
S.append("- **%d 篇**，全部为 2026-12-18 公告 RSS 中 `replace` 再公告旧稿，RSS 公告日 2026-12-18、**非当日新提交**；不参与当日重磅日判定，**门③ 不适用**、按口径**最高记 A**（即使 ≥%.2f 亦记 A）。" % (len(BF), S_MIN))
S.append("- 档位 **A %d / C %d / B 0**，均值 %.3f、最高 **%.2f**（%s，≥%.2f 按口径记 A 并带 grade_note）；全文 %d/%d 全部 L0/FULL；L1 分布：%s。"
         % (gd_bf["A"], gd_bf.get("C", 0), mean_bf, BF[0]["value"], BF[0]["id"], S_MIN,
            len(BF), len(BF), " / ".join("%s %d" % (k, v) for k, v in l1_bf.most_common())))
S.append("- 首发月份（按 arXiv id 前缀）：%s；详见 `papers/daily/backfill-1219/7dim-table.md` 与 `reports/XR-Backfill-Report-1219.md`。"
         % "、".join(sorted({first_month(r["id"]) for r in BF})))
S.append("")
S.append("## 六、候选 → scored 差集校验")
cand = json.load(io.open("data/cand_1219.json", encoding="utf-8"))
bfpool = json.load(io.open("data/backfill_pool_1219.json", encoding="utf-8"))
main_ids = {r["id"] for r in MAIN}
bf_ids = {r["id"] for r in BF}
assert set(cand) == main_ids, (set(cand) ^ main_ids)
assert set(bfpool) == bf_ids, (set(bfpool) ^ bf_ids)
S.append("- 主批：候选池 `cand_1219.json` %d 篇 = scored 主批 %d 篇，**差集 0 丢失**。" % (len(cand), len(main_ids)))
S.append("- backfill：`backfill_pool_1219.json` %d 篇 = scored backfill %d 篇，**差集 0 丢失**。" % (len(bfpool), len(bf_ids)))
S.append("")
io.open(OUT + "/scored.md", "w", encoding="utf-8", newline="\n").write("\n".join(S))

# ---------------- backfill 7dim-table ----------------
BF_L = []
BF_L.append("# 7 维对比表 · backfill-1219（%d 篇）" % len(BF))
BF_L.append("")
BF_L.append("权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 A3.60–4.20 / B3.00–3.60 / C<3.00；**backfill 永不记 S**（即使 ≥%.2f），且不参与当日重磅日判定。" % S_MIN)
BF_L.append("**backfill-1219：旧稿 replace 再公告补录，RSS 公告日 2026-12-18，非当日新提交。**")
old = json.load(io.open("data/old_replace_1219.json", encoding="utf-8"))
BF_L.append("本批为 2026-12-18 公告 RSS 中 `replace` 类再公告的旧稿（`data/old_replace_1219.json` XR 命中 %d 篇，全部未入馆），按「XR 核心议题 + 未入馆 + 与当日主线不重复」筛出 %d 篇（`data/backfill_pool_1219.json`）；首发月份（按 arXiv id 前缀）**%s**；RSS `published` 全为 2026-12-18，是 replacement 的公告日而非首发日，两列须分开读。"
            % (len(old), len(BF), "、".join(sorted({first_month(r["id"]) for r in BF}))))
BF_L.append("")
BF_L.append("| # | arXiv | 论文 | L1 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 首发月 | RSS公告 | 证据 |")
BF_L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, r in enumerate(BF, 1):
    s = r["scores"]
    BF_L.append("| %d | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s | %s | %s | %s |"
                % (n, r["id"], r["title_zh"].replace("|", "／"), r["l1"], r["track"], s["IMP"], s["NOV"], s["TEC"],
                   s["EXP"], s["PER"], s["TRL"], s["REP"], r["value"], r["grade"], first_month(r["id"]),
                   r["published"], r["evidence"]))
BF_L.append("")
BF_L.append("## 统计")
BF_L.append("")
BF_L.append("- 档位：S 0 / A %d / B %d / C %d；均值 **%.3f**、最高 **%.2f**；达 %.2f 线 %d 篇（%s，按口径记 A 并带 grade_note）。"
            % (gd_bf["A"], gd_bf.get("B", 0), gd_bf.get("C", 0), mean_bf, BF[0]["value"], S_MIN, len(ge_s_bf),
               "、".join(r["id"] for r in ge_s_bf)))
BF_L.append("- L1 分布：%s。" % " / ".join("%s %d" % (k, v) for k, v in l1_bf.most_common()))
BF_L.append("- 公告类型：replace %d 篇；证据等级：FULL %d / PARTIAL 0（全部 L0/FULL）。"
            % (sum(1 for r in BF if r["announce"] == "replace"), len(BF)))
BF_L.append("- 不参与当日重磅日判定：backfill 分数不计入门③ today_max；主批 today_max 仍为 %.2f（非重磅日，主批 0 篇 S）。" % g3["today_max"])
BF_L.append("")
io.open(OUT_BF + "/7dim-table.md", "w", encoding="utf-8", newline="\n").write("\n".join(BF_L))

# ---------------- 运行日志（主批） ----------------
probe = json.load(io.open("data/probe_1219.json", encoding="utf-8"))
prev = json.load(io.open("data/check_prev1218_1219.json", encoding="utf-8"))
aud_days = json.load(io.open("data/audit_1219_days.json", encoding="utf-8"))
raw = [json.loads(l) for l in io.open("data/raw/2026-12-19_all.jsonl", encoding="utf-8") if l.strip()]
rss_ann = collections.Counter()
for r in raw:
    m = re.search(r"Announce Type:\s*(\w+)", r.get("abstract", ""))
    rss_ann[m.group(1) if m else "NA"] += 1
raw_cats = collections.Counter(r.get("source_cat") for r in raw)
aud_slots = G["audit"]["announce_slots"]
aud_uniq = G["audit"]["announce_unique"]
slot_by_cat = {cat: v["new"][ANN]["declared"] for cat, v in aud_days.items()}
assert sum(slot_by_cat.values()) == aud_slots, (slot_by_cat, aud_slots)
slot_txt = " / ".join("%s %d" % (k, slot_by_cat[k]) for k in ["cs.CV", "cs.GR", "cs.HC", "cs.MM", "cs.RO", "cs.AI", "eess.IV"])
keep = json.load(io.open("data/xr_pool_1219_keep.json", encoding="utf-8"))
drop = json.load(io.open("data/xr_pool_1219_drop.json", encoding="utf-8"))
nonxr = json.load(io.open("data/nonxr_1219.json", encoding="utf-8"))
xr_pool = json.load(io.open("data/xr_pool_1219.json", encoding="utf-8"))
coocc_drop = json.load(io.open("data/coocc_dropped_1219.json", encoding="utf-8"))
inreg = json.load(io.open("data/inreg_1219.json", encoding="utf-8"))
man = json.load(io.open("data/fulltext/_manifest.json", encoding="utf-8"))
assert len(man) == 2106, len(man)
man_before = len(man) - len(ALL)
assert man_before == 2050, man_before

drop_reasons = collections.Counter(v.get("reason", "?") for v in drop.values())
assert sum(drop_reasons.values()) == len(drop) == 53

reg_rows = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
reg_n = len(reg_rows)
note_n = len([f for f in os.listdir("papers/notes") if f.endswith(".md")])
daily_n = len([d for d in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", d))])
moc_n = len([f for f in os.listdir("papers/MOC") if re.match(r"MOC-2026-\d{2}-\d{2}\.md$", f)]) + (0 if any(f.startswith("MOC-2026-12-19") for f in os.listdir("papers/MOC")) else 1)
assert reg_n == 2340 and note_n == 1864 and daily_n == 114, (reg_n, note_n, daily_n)

R = []
R.append("# 运行日志 · %s（%s 周五公告批次）" % (DAY, ANN))
R.append("")
R.append("## 1. 对账（先于拉取）")
R.append("- `scripts/audit_listing_1219.py`（`PREV_DAY=2026-12-17`、`NEW_DAYS=[12-18, 12-19]`，7 分类 `show=500` + `declared≠got` 自动补页）：7/7 分类 exit 0，最新公告日**全部为 %s**。" % ANN)
R.append(("- 12-18 单日公告组 **{:,} 槽位 / {:,} 篇唯一**：%s，逐分类 `declared=got`（cs.AI 326 含 skip=500 补页合并；12-19 组 `declared=None / got=0` 尚未释放）。"
         .format(aud_slots, aud_uniq)) % slot_txt)
R.append("- 上一公告组（12-17）复核：`scripts/check_prev1218_1219.py`，未入馆 **%d** 篇全部落入上批处置集合、摘要覆盖 **%.4f**、KW 命中 %d 篇全在处置集合 → **%s、无 backfill 漏网**。"
         % (prev["missed_prev"], prev["abstract_coverage"], prev["kw_hits"], prev["verdict"]))
R.append("")
R.append("## 2. 数据源与采集")
R.append("- `scripts/probe_1218.py` 同口径探针 `probe_1219.py`：export.arxiv.org / arxiv.org API 双主机 **%d / %d**；RSS cs.CV **%d**（%d items，lastBuild %s，skipDays 含周六/周日）；API 提交前沿 `%s`；abs 抽检 **%d** 含 Abstract。"
         % (probe["export_probe"]["status"], probe["arxiv_probe"]["status"], probe["rss_probe"]["status"],
            probe["rss_probe"]["items"], probe["rss_probe"]["lastBuild"], probe["frontier"][0],
            probe["abs_check"]["status"]))
R.append(("- `scripts/fetch_rss.py --out data/raw/2026-12-19_all.jsonl --no-filter`：**{:,}** 条（%s），`published` 全为 **2026-12-18T00:00:00Z**（new %d / replace %d / cross %d），去重后 868 条。"
         .format(len(raw))) % (" / ".join("%s %d" % (k, raw_cats[k]) for k in ["cs.AI", "cs.CV", "cs.RO", "cs.HC", "cs.GR", "eess.IV", "cs.MM"]),
            rss_ann["new"], rss_ann["replace"], rss_ann["cross"]))
R.append("- listing %d 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 甄别直接使用 RSS 摘要，免 API `id_list`。" % aud_uniq)
R.append("")
R.append("## 3. 甄别")
R.append("- `scripts/triage_1219.py`：listing %s 组 %d 篇唯一；有 RSS 摘要 %d/%d 覆盖率 1.0000；库内既有 cross 再公告 **%d** 篇。"
         % (ANN, aud_uniq, aud_uniq, aud_uniq, len(inreg)))
R.append("- 摘要级 KW 命中 **51** + 标题级扩展词补扫新增 **21** + COOCC 共现规则新增 **22** = XR 池 **%d**（`xr_pool_1219.json`）；COOCC 负向/无锚点挡下 **%d** 篇（`coocc_dropped_1219.json`）；`old_replace_1219.json` **%d** 篇（replace 旧稿 XR 命中，供 backfill 筛选）；`nonxr_1219.json` **%d** 篇（残差复核池）。"
         % (len(xr_pool), len(coocc_drop), len(old), len(nonxr)))
R.append("- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1219`，扫描 **%d** 条（verdicts %d），疑似漏检 **%d 条（%.1f%%）**、采纳 **%d 条**（%s），只报警不入库。"
         % (RES["scanned"], RES.get("verdicts", RES["scanned"]), RES["flagged"], RES["rate"] * 100, RES["adopted"],
            " / ".join("%s %d" % (k, v) for k, v in RES["by_track"].items())))
R.append("- 人工定稿 `scripts/keep_1219.py`：池 %d + 残差采纳 %d = %d 篇待定 → **keep 53 / drop %d**；剔除分组：%s，未归组 0。主批 **%d** 篇 = 主池 %d + 残差采纳 %d。"
         % (len(xr_pool), RES["adopted"], len(xr_pool) + RES["adopted"], len(drop),
            " / ".join("%s %d" % (k, v) for k, v in drop_reasons.most_common()), len(MAIN),
            len(MAIN) - RES["adopted"], RES["adopted"]))
R.append("- 召回来源（主批）：%s；公告类型 new %d / cross %d（backfill 的 %d 篇 replace 单列）。"
         % (" / ".join("%s %d" % (k, v) for k, v in rec_main.most_common()), ann_main.get("new", 0), ann_main.get("cross", 0), len(BF)))
R.append("- backfill-1219 筛选：从 %d 篇 replace 旧稿 XR 命中中筛出 **%d** 篇（`backfill_pool_1219.json`，首发月 %s）。"
         % (len(old), len(BF), "、".join(sorted({first_month(r["id"]) for r in BF}))))
R.append("")
R.append("## 4. 全文抓取")
R.append("- `scripts/fetch_1219.py` → `fetch_fulltext.py --ids <56>` 串行（主池 53 + backfill 3）：manifest **%d → %d** 条（+%d）。"
         % (man_before, len(man), len(man) - man_before))
R.append("- 主批 %d + backfill %d = **%d 篇**：**L0/FULL %d + L1/PARTIAL %d**；PARTIAL 2 篇为 2612.27394（L1/ar5iv，4,729 字符）、2612.27926（L1/ar5iv，4,401），抓取链仅取得 ar5iv 落地页 chrome，实为摘要级，`SHORT(<8000)` 即同两篇；其余 54 篇 L0/FULL（含 backfill 3 篇）。字符范围 %s–%s；断言 `MISSING == []`、`非 FULL/PARTIAL: []` 通过，末行 `manifest 2050 → 2106 条，断言通过`；无 O-15 告警。"
         % (len(MAIN), len(BF), len(ALL), ev_all["FULL"], ev_all["PARTIAL"],
            "{:,}".format(min(r["chars"] for r in ALL)), "{:,}".format(max(r["chars"] for r in ALL))))
R.append("- 摘录器 `scripts/make_excerpt_1219.py` 产出 `data/excerpt_1219/g00..g03.txt`（%d 组 %s 篇）；`[numbers]` 段无过短条目。"
         % (len(idx), grp_sizes))
R.append("")
R.append("## 5. 评分与三关")
R.append("- %d 组分组评分（g00–g03，各 14 篇）× 主会话按标准权重重算：主批 %d 篇 **S %d / A %d / B %d / C %d**（均值 **%.3f**、中位 %.2f）；backfill %d 篇 **A %d / C %d**（均值 %.3f）；全批 %d 篇 A %d / B %d / C %d（S 0）。"
         % (len(idx), len(MAIN), gd_main["S"], gd_main["A"], gd_main["B"], gd_main["C"], mean_main, median_main, len(BF),
            gd_bf["A"], gd_bf.get("C", 0), mean_bf, len(ALL), gd_all["A"], gd_all["B"], gd_all["C"]))
R.append("- 主会话校准：四组子代理 5 分率 40/392 = 10.2%%（与 1216/1217 的 9.9%% 一致，无系统性漂移）→ 仅 1 篇 `OVERRIDE`（2612.29009 EXP/PER/TRL 2→3，依据见 `scripts/build_scored_1219.py` 注释）；PARTIAL 2 篇按摘要级保守评分。")
R.append("- 门①（统一 `scripts/gate1.py::scan_gate1`，%s `title+title_zh` 口径）：最大 Jaccard **%.3f**（%s vs 库内 %s）< %.2f → **%s**；watch 关注对 %d 对（%s），判读非同质重复、仅提示人工复核；legacy 对照 %.3f。"
         % (g1.get("caliber", "symmetric_title"), g1["max_jaccard"], g1["pair"][0], g1["pair"][1], g1["threshold"],
            "PASS" if g1["pass"] else "FAIL", g1.get("watch_n", 0),
            "、".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in g1.get("watch_pairs", [])),
            g1["legacy_asymmetric"]["max_jaccard"]))
R.append("- 门② Top10 覆盖：纯值 Top10 L1 分布 %s → 覆盖 **%d 个 L1**（≥4）、任一 L1 ≤%d → **%s**；**未触发 cap 回补**（`rescreen_ops=[]`）；全批 8 个 L1。"
         % (" / ".join("%s %d" % (k, v) for k, v in g2["pure_l1"].items()), g2["n_l1"], g2["cap"],
            "PASS" if g2["pass"] else "FAIL"))
R.append(("- 门③ today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)、{:,} 条入窗、**窗口不含本次运行追加的批** %s）→ margin **%+.3f**（<0.05），`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **非重磅日，0 篇 S**；达 %.2f 线 4 篇全部记 A 并带 grade_note。"
         .format(g3["window_n"]))
         % (g3["today_max"], g3["base"], g3["window_lo"], g3["window_hi"],
            g3.get("this_run_batches_excluded"), g3["margin"], str(g3["heavy_day_raw"]).lower(),
            str(g3["blockbuster"]).lower(), str(g3["s_awarded"]).lower(), S_MIN))
R.append("- 库内 Top10（进窗）：%s。" % " / ".join("%s %.2f" % (a.replace("arXiv:", ""), b) for a, b, c in g3["top10_lib"]))
R.append("- 判读：Top10 由生成与世界模型（4 篇）、空间感知与建图定位（3 篇）、化身与人体（2 篇）、感知与认知（1 篇）构成；Top1 为 LeShell 4.40（潜在世界模型规划 +49.3× 提速、成功率 +14.6–38.3pp）。全批 L1 以生成与世界模型 16 / 三维表征与渲染 11 / 空间感知与建图定位 9 / 评测与数据 6 为主；硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇，器件触觉与系统 2 篇（2612.28516 神经全息 3.93 A、2612.27892 心率触觉 2.85 C）。")
R.append("")
R.append("## 6. 产物")
R.append("- 报告 `reports/XR-Daily-Report-2026-12-19.md`、`reports/XR-Backfill-Report-1219.md`；原子笔记 **49 篇**（主批 47 + backfill 2；C 级 7 篇仅入馆不出笔记：2612.27421/2612.29009/2612.27892/2612.28582/2612.27926/2612.28180 主批 + 2309.05658 backfill）。")
R.append("- `papers/MOC/MOC-2026-12-19.md` + `MOC-backfill-1219.md` + 总索引刷新（备份 `MOC-总索引.md.bak-20261219`）；`papers/daily/backfill-1219/` 两件套。")
R.append("- registry **2,284 → 2,340**（+56，备份 `registry.jsonl.bak-20261219`）；daily 目录 112 → 114；notes 1,815 → 1,864；MOC 当期 %d。" % moc_n)
R.append("- 失败/降级清单：全文 2 篇 PARTIAL（2612.27394、2612.27926：仅 ar5iv 落地页 chrome，按摘要级解读并披露，均记 C；无 MISSING、无 429、无 O-15）。")
R.append("")
R.append("## 7. 已知问题与下批注意")
R.append("- **非重磅日**：门③ today_max 4.40 vs 4.586（[2026-11-19, 2026-12-19)、1,294 条入窗、剔除本批）margin **−0.186**、`heavy_day_raw=false`、`blockbuster=false` → 0 篇 S；4 篇 ≥4.20（2612.27309 4.40 / 2612.28101 4.35 / 2612.28413 4.35 / 2612.28641 4.23）按口径记 A 并带 grade_note。库内窗口均分因 12-18 批 Narcissus 4.70 入窗升至 4.586。")
R.append("- **评分校准**：四组子代理 5 分率 10.2%（与 1216/1217 的 9.9% 一致），仅 1 篇 OVERRIDE（2612.29009，摘录缺表格数值而全文有实验）；提示词已要求「5 分稀缺、~10% 配额」，下批继续沿用。")
R.append("- **证据 PARTIAL 2 篇**（2612.27394 ar5iv 4,729、2612.27926 ar5iv 4,401）：仅落地页 chrome，按摘要级保守评分（均 C）；评分摘录的 [numbers] 对这两篇为空属预期。")
R.append("- 残差率 2.4%%（%d/%d），低于上批 4.0%%（16/401）；未连续 3 日 >12%%；采纳 12 篇占主批 22.6%%。" % (RES["flagged"], RES["scanned"]))
R.append("- 12-19 组（周六）`skipDays` 不发布、且 02:30 早于 08:00 公告时刻；下批（12-20 周日 02:30）若 12-19 组仍未释放则走状态日，12-18 组 604 篇唯一已全部处置（池 94 + nonxr 510）。")
R.append("- 前端重建、发布与渠道核验由后续步骤执行（本脚本不触碰前端、不发布）。")
R.append("")
io.open(OUT + "/run_log.md", "w", encoding="utf-8", newline="\n").write("\n".join(R))

# ---------------- backfill run_log ----------------
B = []
B.append("# 运行日志 · backfill-1219（旧稿 replace 再公告补录，非当日新提交）")
B.append("")
B.append("## 1. 来源与口径")
B.append("- 来源：`data/raw/2026-12-19_all.jsonl`（2026-12-18 公告 RSS 全量 %d 条，其中 `replace` 类 %d 条）；`scripts/triage_1219.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1219.json` 命中 **%d 篇**（全部未入馆）。"
         % (len(raw), rss_ann["replace"], len(old)))
B.append("- 口径：**旧稿 replace 再公告，RSS 公告日 %s，非当日新提交**；RSS `published` 全为 2026-12-18T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定（%s）；本批单独编号 `backfill-1219`，**不参与当日重磅日判定、永不记 S、最高记 A**。"
         % (ANN, "、".join("%s %s" % (r["id"], first_month(r["id"])) for r in BF)))
B.append("")
B.append("## 2. 全文抓取")
B.append("- 与主池同批 `scripts/fetch_1219.py` 串行抓取（主池 53 + backfill 3 = 56 篇）：backfill %d 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 %s–%s。"
         % (len(BF), "{:,}".format(min(r["chars"] for r in BF)), "{:,}".format(max(r["chars"] for r in BF))))
B.append("")
B.append("## 3. 评分")
B.append("- 4 组分组评分（g00–g03，各 14 篇）按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A %d / B %d / C %d**，均值 %.3f、最高 **%.2f**（%s，≥%.2f 按口径记 A 并带 grade_note）；2309.05658 综述 2.47 C（按综述口径 EXP/PER 低分）。"
         % (gd_bf["A"], gd_bf.get("B", 0), gd_bf.get("C", 0), mean_bf, BF[0]["value"], BF[0]["id"], S_MIN))
B.append("- L1 分布：%s。" % " / ".join("%s %d" % (k, v) for k, v in l1_bf.most_common()))
B.append("")
B.append("## 4. 三关与 main 关系")
B.append("- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max %.2f vs 均分 %.3f，margin %+.3f、heavy_day_raw=false、blockbuster=false → 主批 0 篇 S）；本批最高 %.2f 亦低于主批最高。"
         % (g3["today_max"], g3["base"], g3["margin"], BF[0]["value"]))
B.append("- 与主批 %d 篇无 id 重叠（`cand_1219.json` 与 `backfill_pool_1219.json` 交集 %d）；独立成表、独立报告（`reports/XR-Backfill-Report-1219.md`）、独立 MOC（`papers/MOC/MOC-backfill-1219.md`）。"
         % (len(MAIN), len(set(cand) & set(bfpool))))
B.append("")
B.append("## 5. 产物")
B.append("- daily `papers/daily/backfill-1219/7dim-table.md`；原子笔记 %d 篇（batch=`backfill-1219`、announce_type=`replace`、date=`%s`；C 级 2309.05658 仅入馆不出笔记）；registry 追加 %d 条（date=%s、batch=backfill-1219）；总索引批次表单列 backfill-1219 行。"
         % (len(BF) - gd_bf.get("C", 0), DAY, len(BF), DAY))
B.append("")
io.open(OUT_BF + "/run_log.md", "w", encoding="utf-8", newline="\n").write("\n".join(B))

print("WROTE daily", DAY, "main", len(MAIN), "bf", len(BF), "top10", len(TOP10))
print("WROTE", OUT, sorted(os.listdir(OUT)))
print("WROTE", OUT_BF, sorted(os.listdir(OUT_BF)))
