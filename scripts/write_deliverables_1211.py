# -*- coding: utf-8 -*-
"""2026-12-11 交付物：daily 三件套（7dim-table / scored / run_log）+ registry 幂等追加。"""
import collections, io, json, os, shutil, statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY, ANN, MMDD = "2026-12-11", "2026-12-10", "1211"

rows = json.load(io.open("data/scored_1211.json", encoding="utf-8"))
gates = json.load(io.open("data/gates_1211.json", encoding="utf-8"))
auth = json.load(io.open("data/audit_1211_days.json", encoding="utf-8"))
res = json.load(io.open("data/residual_1211.json", encoding="utf-8"))
chk = json.load(io.open("data/check_prev1209_1211.json", encoding="utf-8"))
cand = json.load(io.open("data/cand_1211.json", encoding="utf-8"))
drop = json.load(io.open("data/xr_pool_1211_drop.json", encoding="utf-8"))
newday = json.load(io.open("data/newday_1211.json", encoding="utf-8"))
coocc_drop = json.load(io.open("data/coocc_dropped_1211.json", encoding="utf-8"))

rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
G1, G2, G3 = gates["gate1"], gates["gate2"], gates["gate3"]
BC = gates["batch_counts"]
top = [r for r in rows if r["in_top10"]]
os.makedirs("papers/daily/%s" % DAY, exist_ok=True)

SRC = collections.Counter(v.get("source") for v in cand.values())
PARTIAL = [r["id"] for r in rows if r["evidence"] != "FULL"]
slots = sum((v["new"][ANN]["declared"] or 0) for v in auth.values())
uniq = len({k for k, v in newday.items() if v[2] == ANN})
mean_val = round(statistics.mean(r["value"] for r in rows), 3)
# COOCC 精确率：KW_COOCC 命中里最终保留的比例
coocc_hit_ids = [i for i, v in cand.items() if v.get("recall", "").startswith("KW_COOCC")]
coocc_kept = [i for i in coocc_hit_ids if i in {r["id"] for r in rows}]
kw_ids = [i for i, v in cand.items() if v.get("recall") == "KW"]
te_ids = [i for i, v in cand.items() if v.get("recall", "").startswith("TITLE_EXTRA")]
kept = {r["id"] for r in rows}


def disp(r):
    return "A†" if (r["grade"] == "A" and r["value"] >= 4.20) else r["grade"]


# ---------- 1. 7dim-table.md ----------
t = ["# 7 维对比表 · %s（12-10 公告批次，入馆 %d 篇 = 关键词/扩展命中 %d + 残差采纳 %d）"
     % (DAY, len(rows), len(rows) - SRC["RESIDUAL"], SRC["RESIDUAL"]), ""]
t.append("权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 S≥4.20 且 blockbuster=true / A3.60–4.20 / B3.00–3.60 / C<3.00。")
t.append("公告日 **2026-12-10（周四）≠ 拉取日 2026-12-11（周五 02:30）**；12-10 单日组 **%d 槽位 / %d 篇唯一**；12-11 组 02:30 尚未释放（时刻未到）。" % (slots, uniq))
t.append("门③ 判为重磅日（today_max %.2f ≥ 均分 %.3f，margin **%+.3f**、blockbuster=true，属**临界通过**），故 ≥4.20 者记 S；敏感性见 scored.md 与报告 §5.5。"
         % (G3["today_max"], G3["base"], G3["margin"]))
t.append("")
t.append("## 主批（公告日 2026-12-10，%d 篇）" % len(rows))
t.append("")
t.append("| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |")
t.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(rows, 1):
    s = r["scores"]
    t.append("| %d | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s | %s | %s |"
             % (i, r["id"], r["title_zh"], r["track"], s["IMP"], s["NOV"], s["TEC"], s["EXP"],
                s["PER"], s["TRL"], s["REP"], r["value"], disp(r), r["announce"],
                "FULL" if r["evidence"] == "FULL" else "PARTIAL"))
t.append("")
t.append("> 说明：全部 %d 篇为本批新入馆（`new` %d / `cross` %d）；C 级 %d 篇仅入馆不解读；PARTIAL %d 篇（%s：arXiv HTML 404 + ar5iv 仅返回摘要落地页）按摘要级评估，已显式声明。"
         % (len(rows), sum(1 for r in rows if r["announce"] == "new"),
            sum(1 for r in rows if r["announce"] == "cross"), BC["C"], len(PARTIAL), " / ".join(PARTIAL)))
io.open("papers/daily/%s/7dim-table.md" % DAY, "w", encoding="utf-8").write("\n".join(t) + "\n")

# ---------- 2. scored.md ----------
s2 = ["# 评分明细与覆盖度校验 · %s" % DAY, ""]
s2.append("## 一、评分口径")
s2.append("- 权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位由 `scripts/grade_caliber.py::assign_grade` 单点实现。")
s2.append("- 评分依据：全文证据摘录（`data/excerpt_1211/g0*.txt`，折行合一后按数字密度取句窗）+ 6 组交叉评分，主会话按标准权重重算总分（不采信子组自算总分）。")
s2.append("- 二轮复核：3 篇 COOCC 捞回条目首轮因 `[abstract]` 为空被系统低判，主会话按全文实测数值上调（`scripts/patch_scores_1211.py`，留痕于 why）。")
s2.append("- 档位分布：S %d / A %d / B %d / C %d（均值 %.3f、中位 %.2f）。"
         % (BC.get("S", 0), BC["A"], BC["B"], BC["C"], mean_val,
            statistics.median(r["value"] for r in rows)))
s2.append("")
s2.append("## 二、覆盖度三关")
s2.append("- 门① 同质去重：最大 Jaccard **%.3f**（%s vs 库内 %s），阈值 0.62 → **PASS**。"
         % (G1["max_jaccard"], G1["pair"][0], G1["pair"][1]))
s2.append("  - Top5 相似对：" + "；".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in G1["top5"]))
s2.append("- 门② 赛道覆盖：定稿 Top10 覆盖 **%d 赛道**（%s），纯值即达、未触发回补 → **PASS**；全批 %d 赛道。"
         % (G2["n_tracks"], " / ".join("%s %d" % (k, v) for k, v in G2["top10_tracks"].items()),
            len(G2["all_batch_tracks"])))
s2.append("- 门③ 价值天花板：today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)、%d 条入窗、按 batch 剔除本批）"
         " → margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **重磅日，%d 篇 S**。"
         % (G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"], G3["margin"],
            str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), str(G3["s_awarded"]).lower(),
            BC.get("S", 0)))
s2.append("  - **临界说明**：margin 仅高出阈值 0.001（+0.051 vs 0.05），属临界通过。若 2612.14607 SpatialRT 的 PER 由 5 改记 4，其值 4.58→4.43、margin → −0.099，S 全部撤回。故本批只称「单批强批次」，不称「整体突破」。")
s2.append("")
s2.append("## 三、定稿 Top10")
s2.append("| # | arXiv | 论文 | 赛道 | 总分 | 档 |")
s2.append("|---|---|---|---|---|---|")
for i, r in enumerate(top, 1):
    s2.append("| %d | %s | %s | %s | %.2f | %s |" % (i, r["id"], r["title_zh"], r["track"], r["value"], disp(r)))
s2.append("")
s2.append("## 四、召回与剔除")
s2.append("- 摘要级 KW 命中 **%d**（保留 %d，精确率 %.1f%%）+ 标题级扩展补扫 **%d**（保留 %d）+ COOCC 共现 **%d**（保留 %d）= 候选 %d；"
         "人工判读剔除 **%d** 篇非 XR → 主池 **%d**。"
         % (len(kw_ids), sum(1 for i in kw_ids if i in kept), 100.0 * sum(1 for i in kw_ids if i in kept) / max(1, len(kw_ids)),
            len(te_ids), sum(1 for i in te_ids if i in kept), len(coocc_hit_ids), len(coocc_kept),
            len(kw_ids) + len(te_ids) + len(coocc_hit_ids), len(drop), len(rows) - SRC["RESIDUAL"]))
s2.append("- COOCC 负向共现（本批新规则，12-10 记忆要求）：broad 词（world model / 4d scene / articulated / revisit / 3d memory / scene graph）必须同时命中视觉-3D 锚点，"
         "且不得出现 LLM/RL 语境词。共挡下 **%d** 条（%s），其中人工判定 **3** 条为误伤并捞回（2612.15307 WorldScape 3.0 / 2612.15486 CROSSBOW / 2612.14580 AtlasFunGraph）→ 规则误挡率 3/13 = 23.1%%，精确率较 12-10 的 7/30 提升。"
         % (len(coocc_drop), "、".join(list(coocc_drop)[:4]) + " 等"))
s2.append("- 残差复核：扫描 **%d** 条非 XR、疑似漏检 **%d**（%.2f%%）、采纳 **%d** → 合计 **%d** 篇。"
         % (res["n_scanned"], res["n_flagged"], res["rate"] * 100, SRC["RESIDUAL"], len(rows)))
s2.append("- 剔除原因分布：" + "；".join("%s %d" % (k, v) for k, v in
                                    collections.Counter(v["reason"] for v in drop.values()).most_common()))
s2.append("- 旧稿（replace 且未入馆）XR 命中 **34** 篇，单列 `data/old_replace_1211.json` 作 backfill 候选，**未混入当日新论文，本批未启 backfill**。")
s2.append("")
s2.append("## 五、OUTDATED / SUPERSEDED")
s2.append("- 本批 **0** 条：未发现被本批新作取代的库内论文，亦未发现本批论文依赖已被淘汰技术栈的证据。")
io.open("papers/daily/%s/scored.md" % DAY, "w", encoding="utf-8").write("\n".join(s2) + "\n")

# ---------- 3. run_log.md ----------
rl = ["# 运行日志 · %s（12-10 公告批次）" % DAY, ""]
rl.append("## 1. 对账（先于拉取）")
rl.append("- `scripts/audit_listing_1211.py`：7 分类 `show=500`；最新公告日全部 **2026-12-10**；12-10 组 **%d 槽位 / %d 篇唯一**"
          "（cs.CV 243 / cs.GR 15 / cs.HC 29 / cs.MM 9 / cs.RO 107 / cs.AI 255 / eess.IV 9）；12-11 组 `declared=None`（02:30 未释放，属「时刻未到」）。" % (slots, uniq))
rl.append("- 上一公告组（12-09，712 槽位 / 597 唯一）复核：`scripts/check_prev1209_1211.py` —— 未入馆 **%d** 篇全部落入 12-10 批处置集合"
          "（xr_pool 116 / nonxr 481 / old_replace 34 / inreg 0 / residual 20），`unhandled=0` → **0 漏网、无 backfill**。" % chk["prev_group_unregistered"])
rl.append("- 说明：12-09 组 cs.AI 首页仅列 245 条 → 自动补采 1 页（merged 70），逐分类 `declared=got`。")
rl.append("")
rl.append("## 2. 数据源与采集")
rl.append("- `export.arxiv.org` 经 listing 页正常（对账 7/7 成功）；RSS **7/7 分类成功**，`--no-filter` 去重 **828 条**（new 373 / cross 169 / replace 286），"
          "`published` 全为 2026-12-10；与上一批 `2026-12-10_all`（873 条）比对 `cur_only=798` → 非陈旧 feed。")
rl.append("- listing %d 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 摘要级过滤直接使用 RSS 全量，免 API `id_list`（降低 429 风险）。" % uniq)
rl.append("")
rl.append("## 3. 甄别")
rl.append("- 库内既有 cross 再公告 **0** 篇；KW 62 + 标题扩展 31 + COOCC 9 = **102** 候选 + 锚点负向规则误伤捞回 3 篇 = 105；人工判读剔除 **%d** → 主池 **48**。" % len(drop))
rl.append("- 残差复核：`residual_scan.py dump/ingest 1211`，%d 条切片 3 批（190/190/60）逐条通读，疑似 **%d**（%.2f%%）、采纳 **%d** → 合计 **%d** 篇。"
          % (res["n_scanned"], res["n_flagged"], res["rate"] * 100, SRC["RESIDUAL"], len(rows)))
rl.append("- COOCC 精确率较 12-10 提升（本批 3/9 保留 + 3 篇误伤捞回），负向共现规则有效但仍有 3 例误挡，全部为「agentic/reasoning」字样触发。")
rl.append("")
rl.append("## 4. 全文抓取")
rl.append("- 60 篇串行 3s/篇；**59 × L0/FULL + 1 × L1/PARTIAL**（%s：arXiv HTML 404、ar5iv 仅返回摘要落地页，正文不可得 → 按摘要级评估并在表中标 PARTIAL）。" % " / ".join(PARTIAL))
rl.append("- manifest 覆盖 **60/60**（累计 308 条；抓后断言 `len(_manifest.json) == 本篇数` 通过，未复现 O-15）。")
rl.append("- 字符数 5,419–130,000+；PARTIAL 篇仅 5,419 字符，已按诚实口径降 TEC/EXP。")
rl.append("")
rl.append("## 5. 评分与三关")
rl.append("- 6 组交叉评分（每组 9–10 篇）× 主会话按标准权重重算；S %d / A %d / B %d / C %d，均值 %.3f。"
          % (BC.get("S", 0), BC["A"], BC["B"], BC["C"], mean_val))
rl.append("- 门① %.3f PASS；门② %d 赛道 PASS（纯值即达，未回补）；门③ %.2f vs %.3f（[%s, %s)、%d 条入窗、剔除本批）margin %+.3f、`heavy_day_raw=%s`、`blockbuster=%s` → 重磅日 %d 篇 S。"
          % (G1["max_jaccard"], G2["n_tracks"], G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"],
             G3["window_n"], G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), BC.get("S", 0)))
rl.append("- 临界留痕：margin 0.051 仅高于阈值 0.001；敏感性检验（2612.14607 PER 5→4）会使 margin 转负、S 全撤。已在报告 §5.5 与 MOC 标注「临界通过，不作重磅宣称」。")
rl.append("- 库内 Top10（进窗）：2612.12068 4.65 / 2611.11169 4.57 / 2611.32198 4.57 / 2611.36099 4.57 / 2612.10865 4.57 / 2603.01178 4.50 / 2610.27690 4.50 / 2612.05911 4.50 / 2611.21143 4.43 / 2611.26625 4.43。")
rl.append("")
rl.append("## 6. 产物")
rl.append("- 报告 `reports/XR-Daily-Report-2026-12-11.md`；原子笔记 %d 篇（C 级 %d 篇仅入馆）；当日 MOC；总索引五处刷新；registry 1,928 → %d。"
          % (len(rows) - BC["C"], BC["C"], 1928 + len(rows)))
rl.append("- 失败/降级清单：1 篇 PARTIAL（见 §4）；无抓取失败、无限流、无 429。")
rl.append("")
rl.append("## 7. 已知问题与下批注意")
rl.append("- COOCC 负向词 `agentic` / `reasoning` 会误挡「智能体式世界模型 / 4D 重建」类真值（本批 3 例），下批应把这些负向词限定在「与 LLM/文本语境共现」时才生效，或改为加权而非硬挡。")
rl.append("- 首轮摘录若 `[abstract]` 为空（本次 3 篇捞回条目记录源自 coocc 兜底文件，无 abstract 字段），子代理会系统性给 EXP/PER=2 → 评分前必须先断言 `abstract` 非空，否则回填 RSS 摘要。")
rl.append("- 本批「厚腰薄顶」：≥4.20 仅 5 篇、3.60–4.20 却有 37 篇，门③ 靠单篇 4.58 撑过；若下批同构，建议连同 margin 0.05 阈值一起复审。")
io.open("papers/daily/%s/run_log.md" % DAY, "w", encoding="utf-8").write("\n".join(rl) + "\n")
print("WROTE daily 3 files")

# ---------- 4. registry ----------
REG = "papers/library/registry.jsonl"
BAK = REG + ".bak-20261211"
if not os.path.exists(BAK):
    shutil.copyfile(REG, BAK)
    print("BACKUP", BAK)
exist = set()
for l in io.open(REG, encoding="utf-8"):
    if l.strip():
        exist.add(json.loads(l)["id"].split(":")[-1].split("v")[0])
add = skip = 0
with io.open(REG, "a", encoding="utf-8") as f:
    for r in rows:
        if r["id"] in exist:
            skip += 1
            continue
        f.write(json.dumps({
            "id": "arXiv:" + r["id"], "title": r["title"], "title_zh": r["title_zh"],
            "track": r["track"], "date": DAY, "value": r["value"], "grade": r["grade"],
            "scores": r["scores"], "status": "CURRENT", "evidence": r["evidence"],
            "fetch_level": r["level"], "fulltext_chars": r["chars"],
            "in_top10": bool(r["in_top10"]), "batch": DAY, "announce_day": ANN,
        }, ensure_ascii=False) + "\n")
        add += 1
print("registry added", add, "skipped", skip)
gc = collections.Counter()
for l in io.open(REG, encoding="utf-8"):
    if l.strip():
        gc[json.loads(l)["grade"]] += 1
print("registry total", sum(gc.values()), dict(sorted(gc.items())))
