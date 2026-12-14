# -*- coding: utf-8 -*-
"""生成 reports/XR-Daily-Report-2026-12-15.md（§七 发布记录先占位，发布后回填）。"""
import collections, io, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-15", "2026-12-14"
rows = json.load(io.open("data/scored_1215.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1215.json", encoding="utf-8"))
G1, G2, G3, RES, BC = G["gate1"], G["gate2"], G["gate3"], G["residual"], G["batch_counts"]
rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
TOP = [r for r in rows if r.get("in_top10")]
DIG = json.load(io.open("data/notes_digest_1215.json", encoding="utf-8"))
gd = collections.Counter(r["grade"] for r in rows)
l1c = collections.Counter(r["l1"] for r in rows)
rec = collections.Counter(r["recall"].split(":")[0] for r in rows)
ev = collections.Counter(r["evidence"] for r in rows)
mean_v = round(sum(r["value"] for r in rows) / len(rows), 3)
ge420 = [r for r in rows if r["value"] >= 4.20]


def dg(r):
    return "A†" if r["grade"] == "A" and r["value"] >= 4.20 else r["grade"]


L = []
A = L.append
A("# XR 每日论文解读报告 · 2026-12-15")
A("")
A("> 批次：**2026-12-14（周一）合并公告组**（周末 12-12/12-13 `skipDays` 积压 + 周一提交合并释放；公告日 ≠ 拉取日，本报告生成于 2026-12-15 02:30 运行）。")
A("> 数据源：arXiv listing 对账 7/7 分类 + RSS 7/7 分类（`--no-filter` 712 条）+ 39 篇全文（**39 × L0/FULL**，无 PARTIAL）。")
A("> 全部结论以全文证据为准。**12-15 组 02:30 尚未释放**（早于 08:00 北京时间公告时刻）——本报告解读的是 12-14 公告组，不是「12-15 当日新论文」。")
A("")
A("## 一、执行摘要")
A("")
A("- **入馆 39 篇**（S 0 / A 23 / B 11 / C 5，均值 %.3f），Top10 实数 10 篇、门槛 3.85。来源：KW 21 / 残差采纳 9 / 标题扩展 6 / COOCC 3。" % mean_v)
A("- **三关**：门① 最大 Jaccard **%.3f**（symmetric 口径，%s vs 库内 %s）PASS（watch %d 对，逐对判读非同质重复；legacy 对照 %.3f）；门② Top10 覆盖 **%d 个 L1**（%s）PASS、纯值即达未回补；门③ today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（[%s, %s)、%d 条入窗、剔除本批）→ margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` ⇒ **非重磅日，全批无 S**。"
  % (G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G1.get("watch_n", 0), G1["legacy_asymmetric"]["max_jaccard"],
     G2["n_l1"], " / ".join("%s %d" % (k, v) for k, v in G2["top10_l1"].items()),
     G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"], G3["margin"],
     str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), str(G3["s_awarded"]).lower()))
A("- **必须说明的口径**：本批有 **%d 篇 ≥4.20**（%s），但门③ 未判重磅日，按 `grade_caliber` 统一记 **A** 并在 `grade_note` 留痕（表中标 A†）。不得把「3 篇超 4.20」表述为「3 篇 S」。"
  % (len(ge420), "、".join("%s %.2f" % (r["id"], r["value"]) for r in ge420)))
A("")
A("**三个值得记住的判断：**")
A("")
A("1. **3DGS 光栅化性能不是一个数字，而是负载态势的函数。** PolySplat（4.37）在自建 76 目标分层基准（72 场景 / 1,518 相机 / 0.1M–56.5M 高斯）上指出 canonical benchmark 会掩盖 regime 差异：相对 FlashGS/gsplat/Flash3DGS/3DGS 几何平均加速 1.42×/2.47×/5.18×/7.87×，且 60 Hz 的 9,216×6,912 场景（3.19M 高斯）每帧 ≤11.58 ms、零 vsync 违背（gsplat 漏 99.72% 截止期）。对 XR 头显的实时预算评估，应按自身场景的高斯规模与 tile 密度选 rasterizer，而非引用单一倍率。")
A("2. **世界模型的记忆应当用「回忆」而非「检索」来监督。** WorldMemory（4.35）在 World DiT 内建原生 memory token，同一组 token 同时做历史片段重建（historical recall）与未来预测；RMBench 86.67%、RoboMemArena 82.46%，四个真实任务平均 70.83%、超最强基线 30 个百分点；而「memory bank + retrieval」变体只有 58.67%。说明显式检索式外部记忆在长程世界建模里弱于端到端训练进生成器的内部记忆。")
A("3. **冻结 3D 基础模型的位姿精度可被轻量边缘对齐修复到特征 SfM 水平。** EPO（4.22）证明把相机/深度参数显式化并做边缘亚像素对齐与 LM 后，VGGT-Ω 在 ETH3D 的 AUC@1 从 23.1 升至 86.4（约 16× 快于 COLMAP+LoMa），重定位 5 cm/5° 召回在 LaMAR 由 55.6→78.8。前馈重建管线可直接加挂，无需重训骨干。")
A("")
A("结构特征：全批 8 个 L1 分布为 %s。**硬件显示侧（波导/可变焦/近眼光学）继续 0 篇**（§6.4）。"
  % " / ".join("%s %d" % (k, v) for k, v in l1c.most_common()))
A("")
A("## 二、Top10 排行榜")
A("")
A("| # | 论文 | L1 | 分值 | 档 | 一句话结论 | 证据 |")
A("|---|---|---|---|---|---|---|")
for n, r in enumerate(TOP, 1):
    one = DIG[r["id"]]["one"].replace("|", "／")
    A("| %d | **%s**（%s） | %s | %.2f | %s | %s | %s |"
      % (n, r["title_zh"], r["id"], r["l1"], r["value"], dg(r), one, r["evidence"]))
A("")
A("## 三、逐篇深度解读（按重要性降序）")
A("")
for n, r in enumerate(TOP, 1):
    d = DIG[r["id"]]
    s = r["scores"]
    A("### 第 %d 名 · %s（%s，%.2f，%s）" % (n, r["title_zh"], r["l1"], r["value"], dg(r)))
    A("")
    A("`arXiv:%s` · 公告 %s · `%s` · 证据 %s（%s）· 7 维 IMP%d/NOV%d/TEC%d/EXP%d/PER%d/TRL%d/REP%d · 召回 `%s`"
      % (r["id"], r["announce"], r["cat"], r["evidence"], r["level"],
         s["IMP"], s["NOV"], s["TEC"], s["EXP"], s["PER"], s["TRL"], s["REP"], r["recall"]))
    A("")
    A("**一句话结论。** " + d["one"])
    A("")
    A("**要解决的问题。** " + d["problem"])
    A("")
    A("**方法详解。** " + d["method"])
    A("")
    A("**实验与结果。**")
    A("")
    for x in d["results"]:
        A("- " + str(x))
    A("")
    A("**创新点与贡献。**")
    A("")
    for x in d["contrib"]:
        A("- " + str(x))
    A("")
    A("**局限与风险。** " + d["limits"])
    A("")
    A("**与文献库的关系。** " + d["relation"])
    A("")
    A("**可复现性。** " + d["repro"])
    A("")
    A("**行动建议。** " + d["action"])
    A("")

A("## 四、当日全量对比（39 篇，完整 7 维见 `papers/daily/2026-12-15/7dim-table.md`）")
A("")
A("| # | arXiv | 论文 | L1 | 赛道（旧） | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, r in enumerate(rows, 1):
    s = r["scores"]
    A("| %d | %s | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | %.2f | %s | %s | %s |"
      % (n, r["id"], r["title_zh"], r["l1"], r["track"], s["IMP"], s["NOV"], s["TEC"], s["EXP"], s["PER"], s["TRL"], s["REP"],
         r["value"], dg(r), r["announce"], r["evidence"]))
A("")
A("## 五、覆盖率校验与筛选过程")
A("")
A("### 5.1 对账（先于拉取）")
A("- listing 7/7 分类 `show=500`（`declared≠got` 自动补页）：最新公告日全部 **2026-12-14**；12-14 组 **593 槽位 / 490 篇唯一**（CV 167 / GR 5 / HC 41 / MM 4 / RO 90 / AI 268 / IV 18），逐分类 `declared=got`。12-12/12-13 周末 `skipDays`、12-15 组 02:30 未释放。")
A("- 上一公告组（12-11）复采 601 槽位 / 485 唯一：未入馆 433 篇全部落入 12-12 批处置集合、摘要覆盖 1.0000、KW 命中 35 篇全已处置 → **0 漏网、无 backfill**。")
A("")
A("### 5.2 采集与甄别")
A("- RSS `--no-filter` 712 条（new 338 / replace 222 / cross 152，published 全 2026-12-14）；listing 490 篇覆盖率 **1.0000** → 免 id_list。")
A("- KW 43 + 标题扩展 19 + COOCC 11 = 73 候选；`nonxr` 417 / `old_replace` 23 / `coocc_dropped` 3 / `inreg` 0。人工判读池 82（73 + 残差 9）→ keep 39 / drop 43（机器人 16 / 泛 CV 13 / 遥感无人机自驾 7 / LLM·agent·安全 7 / 未归组 0）。")
A("")
A("### 5.3 残差复核（只报警，不改库）")
A("- `residual_scan.py dump/ingest 1215`：扫描 **%d** 条 nonxr，疑似漏检 **%d** 条（**%.1f%%**），采纳 **%d** 条并入候选池（三维表征与渲染 2 / 化身与人体 2 / 生成与世界模型 2 / 感知与认知 2 / 评测与数据 1）。"
  % (RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"]))
A("- 被采纳条目：%s。" % "；".join("%s（%s，%s）" % (f["id"], f["track"], f["why"][:40]) for f in json.load(io.open("data/residual_1215.json", encoding="utf-8"))["flagged"]))
A("- 口径：残差只进入人工挑选池，不自动入馆、不写 registry；采纳者仍走「全文抓取 → 评分 → 产物」全流程。")
A("")
A("### 5.4 三关")
A("- 门①（`gate1.py::scan_gate1`，symmetric `title+title_zh`）：最大 Jaccard **%.3f**（%s vs %s）< 0.62 → **PASS**；watch 关注对 %d 对（0.400–0.500），逐对判读任务不同、非同质重复，不自动剔除；legacy 对照 **%.3f**（仅对账）。"
  % (G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G1.get("watch_n", 0), G1["legacy_asymmetric"]["max_jaccard"]))
A("  - watch 对：%s。" % "；".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in G1.get("watch_pairs", [])))
A("- 门②：Top10 覆盖 **%d 个 L1**（%s），任一 L1 ≤%d 篇 → **PASS**；纯值即达，未触发回补（rescreen 空）。"
  % (G2["n_l1"], " / ".join("%s %d" % (k, v) for k, v in G2["top10_l1"].items()), G2["cap"]))
A("- 门③：today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)、**%d 条入窗**、按 batch 剔除本批 %s）→ margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **非重磅日、0 篇 S**。"
  % (G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"],
     G3.get("this_run_batches_excluded"), G3["margin"], str(G3["heavy_day_raw"]).lower(),
     str(G3["blockbuster"]).lower(), str(G3["s_awarded"]).lower()))
A("  - 库内 Top10（进窗）：%s。" % " / ".join("%s %.2f（%s）" % (a.replace("arXiv:", ""), b, c) for a, b, c in G3["top10_lib"]))
A("  - **口径注记**：门③ 窗口不含本次运行追加的批次（当日主批 + 任何 backfill-1215）。")
A("")
A("### 5.5 敏感性分析（必读）")
A("- 本批最高分 4.37 距均分 4.53 差 0.160，需 today_max 再高 **%.3f** 才触及 blockbuster 门槛（margin ≥ 0.05）。把 PolySplat 的任一维度上调一档（+0.07~0.08）仍不足；三篇达线者（4.37/4.35/4.22）全部记 A 的结论对单维评分不敏感。"
  % (0.05 + abs(G3["margin"])))
A("")
A("## 六、附录")
A("")
A("### 6.1 抓取与证据等级")
A("- 39 篇全文 **全部 L0/FULL**，无 PARTIAL、无 L1–L5 降级、无 429/失败；manifest 1,806 → **1,845** 条，覆盖 39/39，O-15 未复发；G6 全文清单 1,845/1,845。")
A("")
A("### 6.2 证据分布与档位")
A("- 证据：FULL %d / PARTIAL %d；档位：S %d / A %d / B %d / C %d（均值 %.3f）。C 级 %d 篇仅入馆不出笔记：%s。"
  % (ev["FULL"], ev["PARTIAL"], gd["S"], gd["A"], gd["B"], gd["C"], mean_v, gd["C"],
     "、".join(r["id"] for r in rows if r["grade"] == "C")))
A("")
A("### 6.3 未入馆但值得留意的旧稿（backfill 候选，本批未处理）")
old = json.load(io.open("data/old_replace_1215.json", encoding="utf-8"))
A("- replace 类旧稿 XR 命中 **%d 篇**（`data/old_replace_1215.json`），本批未入馆；按规则不混入「当日新论文」，如需收录另开 backfill 批次。" % len(old))
A("- 代表：%s。" % "；".join("%s %s" % (k, v["title"][:46]) for k, v in sorted(old.items())[:6]))
A("")
A("### 6.4 持续缺口（跨批观察）")
A("- 硬件显示侧（波导/可变焦/近眼光学/Maxwellian/光场器件）连续多批 0 篇器件级工作；本批 `器件触觉与系统` 仅 1 篇 VGTT（6G 传输侧），非器件。")
A("- 本批主题集中：三维表征与渲染 9 / 生成与世界模型 9 / 化身与人体 6 / 空间感知与建图定位 5 / 感知与认知 5 / 评测与数据 2 / 人机交互与界面 2 / 器件触觉与系统 1。")
A("")
A("## 七、发布记录")
A("")
A("（发布后回填）")
A("")

io.open("reports/XR-Daily-Report-%s.md" % DAY, "w", encoding="utf-8").write("\n".join(L))
print("WROTE report", len("\n".join(L)), "chars")
