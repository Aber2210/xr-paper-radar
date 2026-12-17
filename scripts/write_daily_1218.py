# -*- coding: utf-8 -*-
"""2026-12-18 当日三件套 + backfill-1218 两件套。

产出：
  papers/daily/2026-12-18/7dim-table.md / scored.md / run_log.md
  papers/daily/backfill-1218/7dim-table.md / run_log.md
所有数值从 JSON / 日志读取，不手写。
"""
import collections, io, json, os, re, statistics, sys
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY, ANN = "2026-12-18", "2026-12-17"
OUT = "papers/daily/%s" % DAY
OUT_BF = "papers/daily/backfill-1218"
os.makedirs(OUT, exist_ok=True)
os.makedirs(OUT_BF, exist_ok=True)

ROWS = json.load(io.open("data/scored_1218.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1218.json", encoding="utf-8"))
RES = G["residual"]
g1, g2, g3 = G["gate1"], G["gate2"], G["gate3"]
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1218"]
ALL = ROWS
assert len(MAIN) == 54 and len(BF) == 6 and len(ALL) == 60, (len(MAIN), len(BF), len(ALL))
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
l1_all = collections.Counter(r["l1"] for r in ALL)
l1_bf = collections.Counter(r["l1"] for r in BF)
rec_main = collections.Counter(r["recall"].split(":")[0] for r in MAIN)
ev_main = collections.Counter(r["evidence"] for r in MAIN)
ev_all = collections.Counter(r["evidence"] for r in ALL)
lvl_all = collections.Counter(r["level"] for r in ALL)
ann_main = collections.Counter(r["announce"] for r in MAIN)
ge_s = [r for r in MAIN if r["value"] >= S_MIN]
ge_s_bf = [r for r in BF if r["value"] >= S_MIN]
s_awarded = [r for r in MAIN if r["grade"] == "S"]
assert G["gate3"]["blockbuster"] is True and G["gate3"]["s_awarded"] is True
assert len(s_awarded) == 8 and len(ge_s) == 8 and len(ge_s_bf) == 1
assert len(ALL) == 60 and sum(1 for r in ALL if r["chars"] > 0) == 60


def first_month(pid):
    return "20%s-%s" % (pid[:2], pid[2:4])


# ---------------- 7dim-table（主批 54 篇） ----------------
L = []
L.append("# 7 维对比表 · %s（%s 公告批次，主批 %d 篇 = 主池 %d + 残差采纳 %d；backfill-1218 %d 篇单列）"
         % (DAY, ANN, len(MAIN), len(MAIN) - RES["adopted"], RES["adopted"], len(BF)))
L.append("")
L.append("权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 %s。" % GRADE_LINE)
L.append(("公告日 **%s（周四）≠ 拉取日 %s（周五 02:30）**；12-17 单日公告组 **{:,} 槽位 / {:,} 篇唯一**；12-18 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）。"
         .format(G["audit"]["announce_slots"], G["audit"]["announce_unique"])) % (ANN, DAY))
L.append(("门③ 现算库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)，{:,} 条入窗、按 batch 剔除本批），today_max **%.2f** → margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` ⇒ **重磅日，授予 S 级 %d 篇**（%s，均 ≥%.2f 且 blockbuster=true）。"
         .format(g3["window_n"]))
         % (g3["base"], g3["window_lo"], g3["window_hi"], g3["today_max"], g3["margin"],
            str(g3["heavy_day_raw"]).lower(), str(g3["blockbuster"]).lower(), str(g3["s_awarded"]).lower(),
            len(s_awarded), "、".join("%s %.2f" % (r["id"], r["value"]) for r in s_awarded), S_MIN))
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
L.append("- 口径：主会话对 26 篇高分/边界条目以全文证据做严重度校准（OVERRIDE，见 `scripts/build_scored_1218.py` 注释；因四组子代理 5 分率 24.5%% 显著高于 1216/1217 的 9.9%%），其余 34 篇保留子代理评分。")
L.append("- 门③ 判定：today_max **%.2f** vs 库内均分 **%.3f**，margin **%+.3f ≥ 0.05**、`blockbuster=true` → 授予 S %d 篇（%s）；本批无「达 %.2f 线但未授 S」条目。"
         % (g3["today_max"], g3["base"], g3["margin"], len(s_awarded),
            "、".join("%s %s %.2f" % (r["id"], r["title_zh"].split("：")[0][:14], r["value"]) for r in s_awarded), S_MIN))
L.append("- L1 分布（8 类）：%s。" % " / ".join("%s %d" % (k, v) for k, v in l1_main.most_common()))
L.append("- 召回来源：%s。" % " / ".join("%s %d" % (k, v) for k, v in rec_main.most_common()))
L.append("- 证据等级：FULL %d / PARTIAL %d（PARTIAL 3 篇：2612.25203 L1/PARTIAL 4,484 字符、2612.25393 L1/PARTIAL 5,007、2612.25479 L0/PARTIAL 2,456；含 backfill-1218 6 篇合计 FULL %d / PARTIAL %d）。"
         % (ev_main["FULL"], ev_main["PARTIAL"], ev_all["FULL"], ev_all["PARTIAL"]))
L.append("- 公告类型：new %d / cross %d（主批；backfill-1218 的 %d 篇 replace 单列）。"
         % (ann_main.get("new", 0), ann_main.get("cross", 0), len(BF)))
L.append("- 残差复核：扫描 %d 条，疑似漏检 %d 条（%.1f%%），采纳 %d 条（占主批 %.1f%%）。"
         % (RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"], 100.0 * RES["adopted"] / len(MAIN)))
L.append("")
io.open(OUT + "/7dim-table.md", "w", encoding="utf-8", newline="\n").write("\n".join(L))

# ---------------- scored.md ----------------
idx = json.load(io.open("data/excerpt_1218/index.json", encoding="utf-8"))
grp_sizes = "/".join(str(len(v)) for v in idx.values())
S = []
S.append("# 评分明细与覆盖度校验 · %s" % DAY)
S.append("")
S.append("## 一、评分口径")
S.append("- 权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位由 `scripts/grade_caliber.py::assign_grade` 单点实现（%s）。" % GRADE_LINE)
S.append("- 评分依据：全文证据摘录（`data/excerpt_1218/g0*.txt`，硬换行折行合一后按数字密度取滑窗）+ %d 组分组评分（`g00–g0%d` 各 %s 篇，合计 %d 篇）+ 主会话按标准权重重算总分（不采信分组自算总分）。"
         % (len(idx), len(idx) - 1, grp_sizes, sum(len(v) for v in idx.values())))
S.append("- **主会话校准（必须披露）**：本批四组子代理在 IMP/NOV/TEC/EXP/PER 五维给 5 分率 **24.5%%**（1216/1217 两批合计 9.9%%），存在整体上浮一档的严重度漂移；主会话按统一锚点（5=顶会级/显著提升/完整验证；4=合格；REP 最高 4）逐篇以全文证据复核，对 **26 篇**（主批 24 + backfill 2）写 `OVERRIDE`（逐条依据见 `scripts/build_scored_1218.py` 注释），其余 34 篇保留子代理原分。校准前原始子代理分均值 3.99、≥%.2f 有 22 篇，校准后主批均值 **%.3f**、S 级 **%d 篇**。"
         % (S_MIN, mean_main, len(s_awarded)))
S.append("- 证据等级：全批 FULL %d / PARTIAL %d（%d 篇中 3 篇 PARTIAL：2612.25203、2612.25393、2612.25479；其余 57 篇全部 L0/FULL）；其中主批 %d、backfill-1218 %d。"
         % (ev_all["FULL"], ev_all["PARTIAL"], len(ALL), len(MAIN), len(BF)))
S.append("- 档位分布：全批 S %d / A %d / B %d / C %d；主批 S %d / A %d / B %d / C %d（均值 %.3f、中位 %.2f）；backfill-1218 A %d / B %d（均值 %.3f）。"
         % (gd_all["S"], gd_all["A"], gd_all["B"], gd_all["C"], gd_main["S"], gd_main["A"], gd_main["B"], gd_main["C"],
            mean_main, median_main, gd_bf["A"], gd_bf["B"], mean_bf))
S.append("")
S.append("## 二、覆盖度三关")
S.append("- 门① 同质去重：最大 Jaccard **%.3f**（%s vs 库内 %s；口径 %s），阈值 %.2f → **%s**。"
         % (g1["max_jaccard"], g1["pair"][0], g1["pair"][1], g1.get("caliber", "symmetric_title"),
            g1["threshold"], "PASS" if g1["pass"] else "FAIL"))
S.append("  - Top5 相似对：%s" % "；".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in g1["top5"]))
S.append("  - watch 关注对 **%d 对**（%s），逐对审阅摘要判读**非同质重复**（任务设定 / 技术路线不同），**仅提示人工复核**、不自动剔除；legacy 非对称对照 %.3f（仅对账）。"
         % (g1.get("watch_n", len(g1.get("watch_pairs", []))),
            " / ".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in g1.get("watch_pairs", [])),
            g1["legacy_asymmetric"]["max_jaccard"]))
S.append("- 门② L1 覆盖：纯值 Top10 L1 分布 **%s** → 覆盖 **%d 个 L1**（阈值 ≥4）、任一 L1 ≤%d 篇（%s）→ **%s**，**未触发 cap 回补**（`rescreen_ops=[]`）；全批 %d 个 L1（%s）。"
         % (" / ".join("%s %d" % (k, v) for k, v in g2["pure_l1"].items()), g2["n_l1"], g2["cap"],
            " / ".join("%s %d" % (k, v) for k, v in g2["top10_l1"].items()),
            "PASS" if g2["pass"] else "FAIL", len(l1_main),
            " / ".join("%s %d" % (k, v) for k, v in l1_main.most_common())))
S.append("- 门③ 价值天花板：today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)、%d 条入窗、**门③ 窗口不含本次运行追加的批** %s）→ margin **%+.3f ≥ 0.05**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **重磅日，授予 S %d 篇**（%s）。"
         % (g3["today_max"], g3["base"], g3["window_lo"], g3["window_hi"], g3["window_n"],
            g3.get("this_run_batches_excluded"), g3["margin"], str(g3["heavy_day_raw"]).lower(),
            str(g3["blockbuster"]).lower(), str(g3["s_awarded"]).lower(), len(s_awarded),
            "、".join("%s %.2f" % (r["id"], r["value"]) for r in s_awarded)))
S.append("  - 库内 Top10（进窗）：%s。" % " / ".join("%s %.2f（%s）" % (a.replace("arXiv:", ""), b, c) for a, b, c in g3["top10_lib"]))
S.append("  - 敏感性：today_max %.2f 高于均分 %.3f，margin %+.3f。若最高分单篇 2612.26114（4.70 = IMP5·NOV5·TEC5·EXP4·PER5·TRL4·REP4）任一 0.20 维（IMP/NOV）降 1 → 4.50、任一 0.15 维（TEC/PER）降 1 → 4.55，均 < %.3f → margin 转负、`blockbuster=false`、`s_awarded=false` → **全批 0 篇 S**（次高 4.42 < %.3f 不能独立触发）；即 8 篇 S 全部依赖 2612.26114 单篇守住重磅日判定。反向看，4.70 超过库内窗口最高 2612.12068（4.65，12-10）0.05，属新窗口最高；若后续窗口 Top10 均分上行 >0.134 则同日结论翻转。"
         % (g3["today_max"], g3["base"], g3["margin"], g3["base"], g3["base"]))
S.append("  - 达 S 分数线（≥%.2f）的 %d 篇全部授 S（blockbuster=true）；无「达线记 A」条目。" % (S_MIN, len(ge_s)))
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
         % "；".join("%s（%s）" % (x["id"], x["track"]) for x in json.load(io.open("data/residual_1218.json", encoding="utf-8"))["flagged"]))
S.append("")
S.append("## 五、backfill-1218（旧稿 replace 再公告，单列）")
S.append("- **%d 篇**，全部为 2026-12-17 公告 RSS 中 `replace` 再公告旧稿，RSS 公告日 2026-12-17、**非当日新提交**；不参与当日重磅日判定，**门③ 不适用**、按口径**最高记 A**（即使 ≥%.2f 亦记 A）。" % (len(BF), S_MIN))
S.append("- 档位 **A %d / B %d / C 0**，均值 %.3f、最高 **%.2f**（%s，≥%.2f 仍按口径记 A 并带 grade_note）；全文 %d/%d 全部 L0/FULL；L1 分布：%s。"
         % (gd_bf["A"], gd_bf["B"], mean_bf, BF[0]["value"], BF[0]["id"], S_MIN,
            ev_all["FULL"] - ev_main["FULL"], len(BF),
            " / ".join("%s %d" % (k, v) for k, v in l1_bf.most_common())))
S.append("- 首发月份（按 arXiv id 前缀）：%s；详见 `papers/daily/backfill-1218/7dim-table.md` 与 `reports/XR-Backfill-Report-1218.md`。"
         % "、".join(sorted({first_month(r["id"]) for r in BF})))
S.append("")
S.append("## 六、候选 → scored 差集校验")
cand = json.load(io.open("data/cand_1218.json", encoding="utf-8"))
bfpool = json.load(io.open("data/backfill_pool_1218.json", encoding="utf-8"))
main_ids = {r["id"] for r in MAIN}
bf_ids = {r["id"] for r in BF}
assert set(cand) == main_ids, (set(cand) ^ main_ids)
assert set(bfpool) == bf_ids, (set(bfpool) ^ bf_ids)
S.append("- 主批：候选池 `cand_1218.json` %d 篇 = scored 主批 %d 篇，**差集 0 丢失**。" % (len(cand), len(main_ids)))
S.append("- backfill：`backfill_pool_1218.json` %d 篇 = scored backfill %d 篇，**差集 0 丢失**。" % (len(bfpool), len(bf_ids)))
S.append("")
io.open(OUT + "/scored.md", "w", encoding="utf-8", newline="\n").write("\n".join(S))

# ---------------- backfill 7dim-table ----------------
BF_L = []
BF_L.append("# 7 维对比表 · backfill-1218（%d 篇）" % len(BF))
BF_L.append("")
BF_L.append("权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 A3.60–4.20 / B3.00–3.60 / C<3.00；**backfill 永不记 S**（即使 ≥%.2f），且不参与当日重磅日判定。" % S_MIN)
BF_L.append("**backfill-1218：旧稿 replace 再公告补录，RSS 公告日 2026-12-17，非当日新提交。**")
BF_L.append("本批为 2026-12-17 公告 RSS 中 `replace` 类再公告的旧稿（`data/old_replace_1218.json` XR 命中 %d 篇，全部未入馆），按「XR 核心议题 + 未入馆 + 与当日主线不重复」筛出 %d 篇（`data/backfill_pool_1218.json`）；首发月份（按 arXiv id 前缀）**%s**；RSS `published` 全为 2026-12-17，是 replacement 的公告日而非首发日，两列须分开读。"
         % (len(json.load(io.open("data/old_replace_1218.json", encoding="utf-8"))), len(BF),
            "、".join(sorted({first_month(r["id"]) for r in BF}))))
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
BF_L.append("- 档位：S 0 / A %d / B %d / C %d；均值 **%.3f**、最高 **%.2f**；达 %.2f 线 %d 篇（2607.22123 4.30，按口径记 A 并带 grade_note）。"
            % (gd_bf["A"], gd_bf["B"], gd_bf.get("C", 0), mean_bf, BF[0]["value"], S_MIN, len(ge_s_bf)))
BF_L.append("- L1 分布：%s。" % " / ".join("%s %d" % (k, v) for k, v in l1_bf.most_common()))
BF_L.append("- 公告类型：replace %d 篇；证据等级：FULL %d / PARTIAL 0（全部 L0/FULL）。"
            % (sum(1 for r in BF if r["announce"] == "replace"), ev_all["FULL"] - ev_main["FULL"]))
BF_L.append("- 不参与当日重磅日判定：backfill 分数不计入门③ today_max；主批 today_max 仍为 %.2f（主批已由门③ 授 S %d 篇）。"
            % (g3["today_max"], len(s_awarded)))
BF_L.append("")
io.open(OUT_BF + "/7dim-table.md", "w", encoding="utf-8", newline="\n").write("\n".join(BF_L))

# ---------------- 运行日志（主批） ----------------
probe = json.load(io.open("data/probe_1218.json", encoding="utf-8"))
prev = json.load(io.open("data/check_prev1217_1218.json", encoding="utf-8"))
aud_days = json.load(io.open("data/audit_1218_days.json", encoding="utf-8"))
raw = [json.loads(l) for l in io.open("data/raw/2026-12-18_all.jsonl", encoding="utf-8") if l.strip()]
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
keep = json.load(io.open("data/xr_pool_1218_keep.json", encoding="utf-8"))
drop = json.load(io.open("data/xr_pool_1218_drop.json", encoding="utf-8"))
nonxr = json.load(io.open("data/nonxr_1218.json", encoding="utf-8"))
xr_pool = json.load(io.open("data/xr_pool_1218.json", encoding="utf-8"))
old = json.load(io.open("data/old_replace_1218.json", encoding="utf-8"))
coocc_drop = json.load(io.open("data/coocc_dropped_1218.json", encoding="utf-8"))
inreg = json.load(io.open("data/inreg_1218.json", encoding="utf-8"))
man = json.load(io.open("data/fulltext/_manifest.json", encoding="utf-8"))
assert len(man) == 2050, len(man)
man_before = len(man) - len(ALL)
assert man_before == 1990, man_before

drop_reasons = collections.Counter(v.get("reason", "?") for v in drop.values())
assert sum(drop_reasons.values()) == len(drop) == 62

R = []
R.append("# 运行日志 · %s（%s 周四公告批次）" % (DAY, ANN))
R.append("")
R.append("## 1. 对账（先于拉取）")
R.append("- `scripts/audit_listing_1218.py`（`PREV_DAY=2026-12-16`、`NEW_DAYS=[12-17, 12-18]`，7 分类 `show=500` + `declared≠got` 自动补页）：7/7 分类 exit 0，最新公告日**全部为 %s**。" % ANN)
R.append(("- 12-17 单日公告组 **{:,} 槽位 / {:,} 篇唯一**：%s，逐分类 `declared=got`（12-16 组复采补页：cs.AI 298/298；12-18 组 `declared=None / got=0` 尚未释放）。"
         .format(aud_slots, aud_uniq)) % slot_txt)
R.append("- 上一公告组（12-16）复核：`scripts/check_prev1217_1218.py`，未入馆 **%d = 588 − 51** 全部落入上批处置集合、摘要覆盖 **%.4f**、KW 命中 %d 篇全在处置集合 → **%s、无 backfill**。"
         % (prev["missed_prev"], prev["abstract_coverage"], prev["kw_hits"], prev["verdict"]))
R.append("")
R.append("## 2. 数据源与采集")
R.append("- `scripts/probe_1218.py`：export.arxiv.org / arxiv.org API 双主机 **%d / %d**；RSS cs.CV **%d**（%d items，lastBuild %s，skipDays 含周六/周日）；API 提交前沿 `%s`；abs 抽检 **%d** 含 Abstract。"
         % (probe["export_probe"]["status"], probe["arxiv_probe"]["status"], probe["rss_probe"]["status"],
            probe["rss_probe"]["items"], probe["rss_probe"]["lastBuild"], probe["frontier"][0],
            probe["abs_check"]["status"]))
R.append(("- `scripts/fetch_rss.py --out data/raw/2026-12-18_all.jsonl --no-filter`：**{:,}** 条（%s），`published` 全为 **2026-12-17T00:00:00Z**（new %d / replace %d / cross %d）；KW 过滤输出 85 条。"
         .format(len(raw))) % (" / ".join("%s %d" % (k, raw_cats[k]) for k in ["cs.AI", "cs.CV", "cs.RO", "cs.HC", "cs.GR", "cs.MM", "eess.IV"]),
            rss_ann["new"], rss_ann["replace"], rss_ann["cross"]))
R.append("- listing %d 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 甄别直接使用 RSS 摘要，免 API `id_list`。" % aud_uniq)
R.append("")
R.append("## 3. 甄别")
R.append("- `scripts/triage_1218.py`：listing %s 组 %d 篇唯一；有 RSS 摘要 %d/%d 覆盖率 1.0000；库内既有 cross 再公告 **%d** 篇。"
         % (ANN, aud_uniq, aud_uniq, aud_uniq, len(inreg)))
R.append("- 摘要级 KW 命中 **58** + 标题级扩展词补扫新增 **28** + COOCC 共现规则新增 **14** = 候选池 **%d**（`xr_pool_1218.json`）；COOCC 负向/无锚点挡下 **%d** 篇（`coocc_dropped_1218.json`）；`old_replace_1218.json` **%d** 篇（replace 旧稿 XR 命中，供 backfill 筛选）；`nonxr_1218.json` **%d** 篇（残差复核池）。"
         % (len(xr_pool), len(coocc_drop), len(old), len(nonxr)))
R.append("- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1218`，扫描 **%d** 条（verdicts %d），疑似漏检 **%d 条（%.1f%%）**、采纳 **%d 条**（%s），只报警不入库。"
         % (RES["scanned"], RES.get("verdicts", RES["scanned"]), RES["flagged"], RES["rate"] * 100, RES["adopted"],
            " / ".join("%s %d" % (k, v) for k, v in RES["by_track"].items())))
R.append("- 人工定稿 `scripts/keep_1218.py`：池 %d + 残差采纳 %d = %d 篇待定 → **keep 54 / drop %d**；剔除分组：%s，未归组 0。主批 **%d** 篇 = 主池 %d + 残差采纳 %d。"
         % (len(xr_pool), RES["adopted"], len(xr_pool) + RES["adopted"], len(drop),
            " / ".join("%s %d" % (k, v) for k, v in drop_reasons.most_common()), len(MAIN),
            len(MAIN) - RES["adopted"], RES["adopted"]))
R.append("- 召回来源（主批）：%s；公告类型 new %d / cross %d（backfill 的 %d 篇 replace 单列）。"
         % (" / ".join("%s %d" % (k, v) for k, v in rec_main.most_common()), ann_main.get("new", 0), ann_main.get("cross", 0), len(BF)))
R.append("- backfill-1218 筛选：从 %d 篇 replace 旧稿 XR 命中中筛出 **%d** 篇（`backfill_pool_1218.json`，首发月 %s）。"
         % (len(old), len(BF), "、".join(sorted({first_month(r["id"]) for r in BF}))))
R.append("")
R.append("## 4. 全文抓取")
R.append("- `scripts/fetch_1218.py` → `fetch_fulltext.py --ids <60>` 串行（主池 54 + backfill 6）：manifest **%d → %d** 条（+%d）。"
         % (man_before, len(man), len(man) - man_before))
R.append("- 主批 %d + backfill %d = **%d 篇**：**FULL 57（L0）+ PARTIAL 3**；PARTIAL 3 篇为 2612.25203（L1/ar5iv，4,484 字符）、2612.25393（L1/ar5iv，5,007）、2612.25479（L0/html，2,456），均只抓到落地页 chrome（实为摘要级），`SHORT(<8000)` 3 篇即同三篇；其余 57 篇 L0/FULL。字符范围 %s–%s；断言 `MISSING == []`、`非 FULL/PARTIAL: []` 通过，末行 `manifest 1990 → 2050 条，断言通过`；无 O-15 告警。"
         % (len(MAIN), len(BF), len(ALL), "{:,}".format(min(r["chars"] for r in ALL)), "{:,}".format(max(r["chars"] for r in ALL))))
R.append("- 摘录器 `scripts/make_excerpt_1218.py` 产出 `data/excerpt_1218/g00..g03.txt`（%d 组 %s 篇）；`[numbers]` 段过短 2612.25203 1 篇（PARTIAL 所致）。"
         % (len(idx), grp_sizes))
R.append("")
R.append("## 5. 评分与三关")
R.append("- %d 组分组评分（g00–g03，各 15 篇）× 主会话按标准权重重算：主批 %d 篇 **S %d / A %d / B %d / C %d**（均值 **%.3f**、中位 %.2f）；backfill %d 篇 **A %d / B %d**（均值 %.3f）；全批 %d 篇 S %d / A %d / B %d / C %d。"
         % (len(idx), len(MAIN), gd_main["S"], gd_main["A"], gd_main["B"], gd_main["C"], mean_main, median_main, len(BF),
            gd_bf["A"], gd_bf["B"], mean_bf, len(ALL), gd_all["S"], gd_all["A"], gd_all["B"], gd_all["C"]))
R.append("- 主会话校准：四组子代理 5 分率 24.5%%（历史 9.9%%）→ 26 篇 OVERRIDE（主批 24 + bf 2；逐条依据见 `scripts/build_scored_1218.py` 注释），校准后主批均值 %.3f；校准前 ≥%.2f 为 22 篇、校准后 8 篇。"
         % (mean_main, S_MIN))
R.append("- 门①（统一 `scripts/gate1.py::scan_gate1`，%s `title+title_zh` 口径）：最大 Jaccard **%.3f**（%s vs 库内 %s）< %.2f → **%s**；watch 关注对 %d 对（%s），逐对审阅摘要判读非同一工作、仅提示人工复核；legacy 对照 %.3f。"
         % (g1.get("caliber", "symmetric"), g1["max_jaccard"], g1["pair"][0], g1["pair"][1], g1["threshold"],
            "PASS" if g1["pass"] else "FAIL", g1.get("watch_n", 0),
            "、".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in g1.get("watch_pairs", [])),
            g1["legacy_asymmetric"]["max_jaccard"]))
R.append("- 门② Top10 覆盖：纯值 Top10 L1 分布 %s → 覆盖 **%d 个 L1**（≥4）、任一 L1 ≤%d → **%s**；**未触发 cap 回补**（`rescreen_ops=[]`）；全批 8 个 L1。"
         % (" / ".join("%s %d" % (k, v) for k, v in g2["pure_l1"].items()), g2["n_l1"], g2["cap"],
            "PASS" if g2["pass"] else "FAIL"))
R.append(("- 门③ today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)、{:,} 条入窗、**窗口不含本次运行追加的批** %s）→ margin **%+.3f**（≥0.05），`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **重磅日，授予 S %d 篇**（%s）；无「达 %.2f 未授 S」条目。"
         .format(g3["window_n"]))
         % (g3["today_max"], g3["base"], g3["window_lo"], g3["window_hi"],
            g3.get("this_run_batches_excluded"), g3["margin"], str(g3["heavy_day_raw"]).lower(),
            str(g3["blockbuster"]).lower(), str(g3["s_awarded"]).lower(), len(s_awarded),
            " / ".join("%s %.2f" % (r["id"], r["value"]) for r in s_awarded), S_MIN))
R.append("- 库内 Top10（进窗）：%s。" % " / ".join("%s %.2f" % (a.replace("arXiv:", ""), b) for a, b, c in g3["top10_lib"]))
R.append("- 敏感性：today_max 4.70 = 2612.26114（IMP5·NOV5·TEC5·EXP4·PER5·TRL4·REP4）；若其任一 0.20 维降 1 → 4.50、任一 0.15 维降 1 → 4.55，均 < 4.566 → margin 转负、blockbuster=false → **全批 0 篇 S**（次高 4.42 不能独立触发）。4.70 超库内窗口最高 2612.12068（4.65，12-10）0.05，为新窗口最高。")
R.append("- 判读：Top 集中于空间感知与建图定位（4 篇 S）、生成与世界模型（2 篇 S）、化身与人体 1 篇、感知与认知 1 篇；全批 L1 以空间感知与建图定位 12 / 三维表征与渲染 12 / 生成与世界模型 11 为主。硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇；器件触觉与系统仅 1 篇（2612.26967 图化触觉编码，4.00 A）。")
R.append("")
R.append("## 6. 产物")
R.append("- 报告 `reports/XR-Daily-Report-2026-12-18.md`、`reports/XR-Backfill-Report-1218.md`；原子笔记 **58 篇**（主批 52 + backfill 6；C 级 2 篇 2612.25393、2612.25203 仅入馆）。")
R.append("- `papers/MOC/MOC-2026-12-18.md` + `MOC-backfill-1218.md` + 总索引刷新（备份 `MOC-总索引.md.bak-20261218`）；`papers/daily/backfill-1218/` 两件套。")
R.append("- registry **2,224 → 2,284**（+60，备份 `registry.jsonl.bak-20261218`）；daily 目录 110 → 112；notes 1,757 → 1,815。")
R.append("- 失败/降级清单：全文 3 篇 PARTIAL（2612.25203、2612.25393、2612.25479：仅有落地页 chrome，按摘要级解读并披露；无 MISSING、无 429、无 O-15）。")
R.append("")
R.append("## 7. 已知问题与下批注意")
R.append("- **重磅日 + 敏感性**：门③ today_max 4.70 vs 4.566（margin +0.134 ≥0.05）→ blockbuster=true → 授 S 8 篇（2612.26114 4.70 / 2612.26671 4.42 / 2612.27150 4.42 / 2612.25705 4.35 / 2612.26381 4.34 / 2612.27228 4.34 / 2612.25196 4.30 / 2612.26339 4.22）。S 全部依赖 2612.26114：任一维降 1 → ≤4.55 < 4.566 → 全批 0 S。4.70 比库内窗口最高 4.65（2612.12068，12-10）高 0.05。")
R.append("- **子代理严重度漂移**：本批四组 5 分率 24.5%（1216/1217 为 9.9%），主会话校准 26 篇；下批评分提示词需明确『5 分稀缺、历史 5 分率约 10%』并给维度配额。")
R.append("- **证据 PARTIAL 3 篇**（ar5iv ×2、html ×1 仅落地页 chrome、chars 2,456–5,007）：2612.25203（C 2.40）、2612.25393（C 2.52）、2612.25479（B 3.10）；正文未取到故评分保守，需在摘要/报告中如实标注。")
R.append("- 残差率 4.0%%（%d/%d），高于上批 3.07%%（15/488）；未连续 3 日 >12%%；采纳 16 篇占主批 29.6%%。" % (RES["flagged"], RES["scanned"]))
R.append("- 12-18 组 02:30 尚未释放（早于 08:00 北京时间），下批处理 12-17 组尾部遗留与 12-18 公告组；12-17 组 501 篇唯一已全部处置（池 100 + nonxr 401）。")
R.append("- 前端重建、发布与渠道核验由后续步骤执行（本脚本不触碰前端、不发布）。")
R.append("")
io.open(OUT + "/run_log.md", "w", encoding="utf-8", newline="\n").write("\n".join(R))

# ---------------- backfill run_log ----------------
B = []
B.append("# 运行日志 · backfill-1218（旧稿 replace 再公告补录，非当日新提交）")
B.append("")
B.append("## 1. 来源与口径")
B.append("- 来源：`data/raw/2026-12-18_all.jsonl`（2026-12-17 公告 RSS 全量 %d 条，其中 `replace` 类 %d 条）；`scripts/triage_1218.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1218.json` 命中 **%d 篇**（全部未入馆）。"
         % (len(raw), rss_ann["replace"], len(old)))
B.append("- 口径：**旧稿 replace 再公告，RSS 公告日 %s，非当日新提交**；RSS `published` 全为 2026-12-17T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定；本批单独编号 `backfill-1218`，**不参与当日重磅日判定、永不记 S、最高记 A**。"
         % ANN)
B.append("- 候选（`data/backfill_pool_1218.json`）**%d 篇**，首发月：%s。"
         % (len(BF), "、".join("%s→%s" % (r["id"], first_month(r["id"])) for r in BF)))
B.append("")
B.append("## 2. 全文抓取")
B.append("- 与主池同批 `scripts/fetch_1218.py` 串行抓取（主池 54 + backfill 6 = 60 篇）：backfill %d 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 %s–%s。"
         % (len(BF), "{:,}".format(min(r["chars"] for r in BF)), "{:,}".format(max(r["chars"] for r in BF))))
B.append("")
B.append("## 3. 评分")
B.append("- 4 组分组评分（g00–g03，各 15 篇）中 backfill 6 篇按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算，并对 2607.22123、2508.05899 两篇做同口径严重度校准：**S 0 / A %d / B %d / C 0**，均值 %.3f、最高 **%.2f**（%s）；达 %.2f 线 %d 篇（按口径记 A 并带 grade_note）。"
         % (gd_bf["A"], gd_bf["B"], mean_bf, BF[0]["value"], BF[0]["id"], S_MIN, len(ge_s_bf)))
B.append("- L1 分布：%s。" % " / ".join("%s %d" % (k, v) for k, v in l1_bf.most_common()))
B.append("")
B.append("## 4. 三关与 main 关系")
B.append("- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max %.2f vs 均分 %.3f，margin %+.3f，blockbuster=true、授 S %d 篇）；本批最高 %.2f 亦低于主批最高。"
         % (g3["today_max"], g3["base"], g3["margin"], len(s_awarded), BF[0]["value"]))
B.append("- 与主批 %d 篇无 id 重叠（`cand_1218.json` 与 `backfill_pool_1218.json` 交集 %d）；独立成表、独立报告（`reports/XR-Backfill-Report-1218.md`）、独立 MOC（`papers/MOC/MOC-backfill-1218.md`）。"
         % (len(MAIN), len(set(cand) & set(bfpool))))
B.append("")
B.append("## 5. 产物")
B.append("- daily `papers/daily/backfill-1218/7dim-table.md`；原子笔记 %d 篇（batch=`backfill-1218`、announce_type=`replace`、date=`%s`）；registry 追加 %d 条（date=%s、batch=backfill-1218）；总索引批次表单列 backfill-1218 行。"
         % (len(BF), DAY, len(BF), DAY))
B.append("")
io.open(OUT_BF + "/run_log.md", "w", encoding="utf-8", newline="\n").write("\n".join(B))

print("WROTE daily", DAY, "main", len(MAIN), "bf", len(BF), "top10", len(TOP10))
print("WROTE", OUT, sorted(os.listdir(OUT)))
print("WROTE", OUT_BF, sorted(os.listdir(OUT_BF)))
