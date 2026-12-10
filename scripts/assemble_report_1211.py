# -*- coding: utf-8 -*-
"""组装 reports/XR-Daily-Report-2026-12-11.md（12-10 公告批次）。"""
import collections, io, json, os, statistics

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DAY, ANN = "2026-12-11", "2026-12-10"

rows = json.load(io.open("data/scored_1211.json", encoding="utf-8"))
gates = json.load(io.open("data/gates_1211.json", encoding="utf-8"))
dig = json.load(io.open("data/notes_digest_1211.json", encoding="utf-8"))
res = json.load(io.open("data/residual_1211.json", encoding="utf-8"))
if "adopted" not in res:
    res["adopted"] = len(json.load(io.open("data/residual_adopt_1211.json", encoding="utf-8")))
cand = json.load(io.open("data/cand_1211.json", encoding="utf-8"))
drop = json.load(io.open("data/xr_pool_1211_drop.json", encoding="utf-8"))
coocc_drop = json.load(io.open("data/coocc_dropped_1211.json", encoding="utf-8"))
chk = json.load(io.open("data/check_prev1209_1211.json", encoding="utf-8"))
auth = json.load(io.open("data/audit_1211_days.json", encoding="utf-8"))
newday = json.load(io.open("data/newday_1211.json", encoding="utf-8"))
rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
G1, G2, G3, BC = gates["gate1"], gates["gate2"], gates["gate3"], gates["batch_counts"]
top = [r for r in rows if r["in_top10"]]
slots = sum((v["new"][ANN]["declared"] or 0) for v in auth.values())
uniq = len({k for k, v in newday.items() if v[2] == ANN})
PARTIAL = [r for r in rows if r["evidence"] != "FULL"]
SRC = collections.Counter(v.get("source") for v in cand.values())
mean_val = statistics.mean(r["value"] for r in rows)


def disp(r):
    return "A†" if (r["grade"] == "A" and r["value"] >= 4.20) else r["grade"]


def bullets(txt):
    if isinstance(txt, list):
        return "\n".join("- " + str(x).lstrip("- ").strip() for x in txt)
    t = str(txt).strip()
    if "\n- " in t or t.startswith("- "):
        return t
    return t


L = []
L.append("# XR 每日论文解读报告 · %s" % DAY)
L.append("")
L.append("> 批次：**2026-12-10（周四）公告组**（公告日 ≠ 拉取日；本报告生成于 2026-12-11 02:30 运行）。")
L.append("> 数据源：arXiv listing 对账 7/7 分类 + RSS 7/7 分类（`--no-filter` 828 条）+ 60 篇全文（59 L0/FULL、1 L1/PARTIAL）。")
L.append("> 全部结论以全文证据为准；PARTIAL 篇已在章节与表中显式标注。")
L.append("")
L.append("## 一、执行摘要")
L.append("")
L.append("- **入馆 %d 篇**（S %d / A %d / B %d / C %d，均值 %.3f），Top10 实数 %d 篇、门槛 %.2f。来源：KW %d / 残差采纳 %d / 标题扩展 %d / COOCC %d / 负向规则捞回 %d。"
         % (len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], mean_val, len(top), top[-1]["value"],
            SRC["KW"], SRC["RESIDUAL"], SRC["TITLE_EXTRA"], SRC["KW_COOCC"], SRC["COOCC_RECOVERED"]))
L.append("- **三关**：门① 最大 Jaccard %.3f（%s vs 库内 %s）PASS；门② Top10 覆盖 %d 赛道（%s）PASS、纯值即达未回补；门③ %.2f vs %.3f（[%s, %s)、%d 条入窗、剔除本批）margin **%+.3f** → `heavy_day_raw=%s`、`blockbuster=%s`，机械口径判重磅日、授 %d 篇 S。"
         % (G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G2["n_tracks"],
            " / ".join("%s %d" % (k, v) for k, v in G2["top10_tracks"].items()),
            G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"],
            G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), BC.get("S", 0)))
L.append("- **必须同时说明的两条限定**：① margin 仅高出 0.05 阈值 **0.001**，属**临界通过**——若 2612.14607 的 PER 由 5 改记 4（其 2,466× 为极端配置下的峰值），值 4.58→4.43、margin 转 −0.099、S 全部撤回；② 本批最高分 4.58 **低于**库内 30 天最高分 4.65（2612.12068 One-VIO），故不得称「史上最强」「整体突破」。")
L.append("")
L.append("**三个值得记住的判断：**")
L.append("")
L.append("1. **仿真的瓶颈是「视觉并发」，不是物理。** SpatialRT（4.58）把渲染从物理引擎里拆出来做成 4 个 CUDA kernel、场景缓存共享，单卡撑到 65,535 个世界 / 1.01M FPS，集群端到端训练提速 41.3×–140.9×。它说明具身/世界模型的规模化卡点正从「算力」转向「观测合成」——这与库内世界模型族（DuoWM、Skytopia 等）恰好互补：那些做预测，这篇做「看得见的闭环」。")
L.append("2. **SLAM 的误差可以「先修尺度、再定拓扑」。** SCALE（4.50）利用「假环路位姿错但尺度错得少」的不对称性，对全部候选做闭式尺度校正后再门控 pose graph，在 77 条序列上把 ATE 从 11.6 m 压到 5.38 m，是唯一跑完全部序列的方法。对 XR 头显的意义是：几何基础模型的漂移不必靠更强的后端，靠对误差结构的先验拆分即可。")
L.append("3. **XR 空间输入的精度已进入「亚厘米」区间，但只在受控条件下。** Atosek（4.42）用头显相机跟踪匿名 LED 星座，中位 4.3 mm / 1.05°、93% 召回、15.9 ms/帧，P95 从 849.8 mm 降到 11.3 mm。它把「对应关系未知」这个 XR 跟踪的核心难点显式建模，但依赖主动 LED 基础设施，属工程可落地而非普适方案。")
L.append("")
L.append("其余结构特征：全批 17 篇落在「重建与SLAM」、9 篇「化身与人体」、7 篇「世界模型与仿真」、7 篇「内容生成」；**硬件显示侧（波导/可变焦/近眼光学）继续 0 篇**——这是连续第 40+ 批的空白，已在 §6 记录。")
L.append("")
L.append("## 二、Top10 排行榜")
L.append("")
L.append("| # | 论文 | 赛道 | 分值 | 档 | 一句话结论 | 证据 |")
L.append("|---|---|---|---|---|---|---|")
for i, r in enumerate(top, 1):
    g = (dig.get(r["id"], {}).get("one") or r["gist"]).replace("|", "/")
    L.append("| %d | **%s**（%s） | %s | %.2f | %s | %s | %s |"
             % (i, r["title_zh"], r["id"], r["track"], r["value"], disp(r), g, r["evidence"]))
L.append("")
L.append("## 三、逐篇深度解读（按重要性降序）")
L.append("")
for i, r in enumerate(top, 1):
    d = dig.get(r["id"], {})
    s = r["scores"]
    L.append("### 第 %d 名 · %s（%s，%.2f，%s）" % (i, r["title_zh"], r["track"], r["value"], disp(r)))
    L.append("")
    L.append("`arXiv:%s` · 公告 %s · `%s` · 证据 %s（%s，%s 字符）· 7 维 IMP%d/NOV%d/TEC%d/EXP%d/PER%d/TRL%d/REP%d"
             % (r["id"], r["announce"], r["cat"], r["evidence"], r["level"], f"{r['chars']:,}",
                s["IMP"], s["NOV"], s["TEC"], s["EXP"], s["PER"], s["TRL"], s["REP"]))
    L.append("")
    L.append("**一句话结论**：" + (d.get("one") or r["gist"]))
    L.append("")
    L.append("#### 要解决的问题")
    L.append("")
    L.append(bullets(d.get("problem", "文中未给出")))
    L.append("")
    L.append("#### 方法要点")
    L.append("")
    L.append(bullets(d.get("method", "文中未给出")))
    L.append("")
    L.append("#### 关键数字")
    L.append("")
    L.append(bullets(d.get("results", "文中未给出")))
    L.append("")
    L.append("#### 对 XR 的意义与适用边界")
    L.append("")
    L.append(bullets(d.get("action", "见笔记")) + "（标签：" + ", ".join(d.get("tags", [])) + "）")
    L.append("")
    L.append("#### 局限")
    L.append("")
    L.append(bullets(d.get("limits", "文中未给出")))
    L.append("")
    L.append("#### 与库内关系 / 可复现性")
    L.append("")
    L.append("- 关系：" + str(d.get("relation", "新增，库内未见同题")))
    L.append("- 可复现：" + str(d.get("repro", "未声明")))
    L.append("")

L.append("## 四、当日全量 7 维对比表（%d 篇）" % len(rows))
L.append("")
L.append("完整表见 `papers/daily/%s/7dim-table.md`（含档位、公告类型、证据等级）。此处给加权降序摘要：" % DAY)
L.append("")
L.append("| # | arXiv | 论文 | 赛道 | 分 | 档 | # | arXiv | 论文 | 赛道 | 分 | 档 |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
half = (len(rows) + 1) // 2
for k in range(half):
    a = rows[k]
    left = "| %d | %s | %s | %s | %.2f | %s |" % (k + 1, a["id"], a["title_zh"][:26], a["track"], a["value"], disp(a))
    if k + half < len(rows):
        b = rows[k + half]
        right = " %d | %s | %s | %s | %.2f | %s |" % (k + half + 1, b["id"], b["title_zh"][:26], b["track"], b["value"], disp(b))
    else:
        right = " | | | | | |"
    L.append(left + right)
L.append("")
L.append("## 五、覆盖率校验与筛选过程")
L.append("")
L.append("### 5.1 对账（先于拉取）")
L.append("- `scripts/audit_listing_1211.py`：7/7 分类 `declared=got`；最新公告日全部 **2026-12-10**；12-10 组 **%d 槽位 / %d 篇唯一**（cs.CV 243 / cs.GR 15 / cs.HC 29 / cs.MM 9 / cs.RO 107 / cs.AI 255 / eess.IV 9）；12-11 组 `declared=None`（02:30 未释放，「时刻未到」）。" % (slots, uniq))
L.append("- 上一公告组（12-09，597 唯一）复核：未入馆 **%d** 篇**全部**落在 12-10 批处置集合（xr_pool 116 / nonxr 481 / old_replace 34 / residual 20），`unhandled=0` → **0 漏网、无 backfill**。" % chk["prev_group_unregistered"])
L.append("- 旧稿（replace 未入馆）XR 命中 **34** 篇单列 `data/old_replace_1211.json` 作 backfill 候选，**未混入当日新论文，本批未启 backfill**。")
L.append("")
L.append("### 5.2 召回三层 + 负向共现")
L.append("- 摘要级 KW 全池命中 **62 条 → 保留 34**；标题级扩展补扫 **31 条 → 保留 8**；COOCC 共现去负向后 **9 条 → 保留 3**（另 3 条由负向误挡清单捞回，见下条）。"
         % ())
L.append("- **COOCC 负向共现（本批新增，回应 12-10 记忆要求）**：broad 词（world model / 4d scene / articulated / revisit / 3d memory / scene graph / digital twin）必须同时命中视觉-3D 锚点，且不得出现 LLM/RL 语境词（language model / llm / tokens / reasoning / policy optimization / agentic 等）。共挡下 **" + str(len(coocc_drop)) + "** 条；人工复核发现 **3** 条属误挡并捞回（2612.15307 WorldScape 3.0、2612.15486 CROSSBOW、2612.14580 AtlasFunGraph），误挡率 **3/13 = 23.1%**，COOCC 保留率由 12-10 的 23.3% 升至 **33.3%**。")
L.append("- 逐条人工判读剔除 **%d** 篇非 XR，原因分布：%s。逐条原因见 `data/xr_pool_1211_drop.json`。"
         % (len(drop), "；".join("%s %d" % (k, v) for k, v in collections.Counter(v["reason"] for v in drop.values()).most_common())))
L.append("")
L.append("### 5.3 残差复核（只报警，不改库）")
L.append("- 扫描 **%d** 条非 XR（3 个 batch，190/190/60），疑似漏检 **%d 条（%.2f%%）**，采纳 **%d 条**——全部经「全文抓取 → 评分 → 产物」正常流程入馆，未直接写 registry。"
         % (res["n_scanned"], res["n_flagged"], res["rate"] * 100, res["adopted"]))
L.append("- 采纳赛道分布：" + "；".join("%s %d" % (k, v) for k, v in res["by_track"].items()) + "。")
L.append("- 被采纳条目：" + "；".join("%s（%s）" % (f["id"], f["track"]) for f in res["flagged"]))
L.append("- 2.73% 为近五批最低，说明 KW + 标题扩展 + COOCC 三层已基本覆盖当日语料；但仍未低于「连续 3 日 >12% 上报」的阈值。")
L.append("")
L.append("### 5.4 三关")
L.append("- 门① 同质去重：最大 Jaccard **%.3f**（%s vs 库内 %s），阈值 0.62 → PASS；Top5：" % (G1["max_jaccard"], G1["pair"][0], G1["pair"][1]))
for p in G1["top5"]:
    L.append("  - %s ↔ %s：%.3f" % (p["id"], p["vs"], p["j"]))
L.append("- 门② 赛道覆盖：Top10 **%d 赛道**（%s），未触发回补 → PASS；全批 %d 赛道。"
         % (G2["n_tracks"], " / ".join("%s %d" % (k, v) for k, v in G2["top10_tracks"].items()), len(G2["all_batch_tracks"])))
L.append("- 门③ 天花板：**%.2f vs %.3f**（窗口 [%s, %s)、%d 条入窗、按 batch 剔除本批主批）→ margin **%+.3f**、`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s`。"
         % (G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"], G3["margin"],
            str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), str(G3["s_awarded"]).lower()))
L.append("")
L.append("### 5.5 敏感性分析（必读）")
L.append("")
L.append("本批 blockbuster 判定**只比阈值高 0.001**，必须给出替代读数：")
L.append("")
L.append("| 假设 | today_max | margin | blockbuster | S 数 |")
L.append("|---|---|---|---|---|")
L.append("| 本批定稿（SpatialRT PER=5） | %.2f | %+.3f | true | %d |" % (G3["today_max"], G3["margin"], BC.get("S", 0)))
L.append("| SpatialRT PER 记 4（2,466× 视为极端配置） | 4.43 | −0.099 | false | 0 |")
L.append("| SpatialRT NOV 记 3（渲染-物理解耦属工程而非新范式） | 4.38 | −0.149 | false | 0 |")
L.append("")
L.append("结论：本批的「重磅日」是**机械口径下的临界通过**，不是稳健结论。对外表述只应说「单批强批次、出现 1–2 篇能力级工作」，不应说「XR 领域出现整体突破」。")
L.append("")
L.append("## 六、附录")
L.append("")
L.append("### 6.1 抓取与证据等级")
L.append("- 60 篇全部走 L0（`arxiv.org/html/<id>v1`）成功 **59** 篇，1 篇降级 L1/ar5iv 且仅得摘要页：")
for r in PARTIAL:
    L.append("  - **%s**（%s）：%s 字符，`ar5iv ... /abs/` 落地页，无 Intro/Method/Results 正文节 → 按摘要级评估，TEC/EXP 已下压并在表中标 PARTIAL。" % (r["id"], r["title_zh"], f"{r['chars']:,}"))
L.append("- 无 429/406/超时；无抓取失败；manifest 覆盖 60/60（累计 308 条）。")
L.append("")
L.append("### 6.2 证据分布与档位")
L.append("- 证据：FULL %d / PARTIAL %d；级别 L0 %d / L1 %d。"
         % (sum(1 for r in rows if r["evidence"] == "FULL"), len(PARTIAL),
            sum(1 for r in rows if r["level"] == "L0"), sum(1 for r in rows if r["level"] == "L1")))
L.append("- 档位：S %d / A %d / B %d / C %d；C 级 3 篇仅入馆不解读：%s。"
         % (BC.get("S", 0), BC["A"], BC["B"], BC["C"],
            "；".join("%s（%s，%.2f）" % (r["title_zh"], r["id"], r["value"]) for r in rows if r["grade"] == "C")))
L.append("- 赛道分布：" + "；".join("%s %d" % (k, v) for k, v in collections.Counter(r["track"] for r in rows).most_common()) + "。")
L.append("")
L.append("### 6.3 未入馆但值得留意的旧稿（backfill 候选，本批未处理）")
L.append("- `data/old_replace_1211.json` 共 34 条（replace 公告且未入馆），主题集中在 3DGS 生成/人体网格/稀疏视角重建；如需补录，应另开 backfill 批次并标注首发月，**不得混入当日新论文**。")
L.append("")
L.append("### 6.4 持续缺口（跨批观察）")
L.append("- **硬件显示侧**（波导、可变焦、Maxwellian 视图、光场显示、pancake 光学）本批 **0 篇器件级工作**，为连续第 40+ 批空白：关键词层已含 `waveguide` / `varifocal` / `maxwellian` / `light field display`，但当日语料中此类投稿极少，属供给侧问题而非筛选问题。")
L.append("- **触觉**仅 1 篇（综述），连续多批偏薄；「触觉与多模态」赛道近 10 批平均不足 1.5 篇/批。")
L.append("")
L.append("## 七、发布记录")
L.append("")
L.append("见本节末尾（推送完成后回填）。")
L.append("")

open("reports/XR-Daily-Report-%s.md" % DAY, "w", encoding="utf-8").write("\n".join(L))
print("report chars", sum(len(x) for x in L), "lines", len(L))
