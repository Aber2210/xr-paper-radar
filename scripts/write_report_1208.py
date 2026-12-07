# -*- coding: utf-8 -*-
"""2026-12-08 最终解读报告：reports/XR-Daily-Report-2026-12-08.md"""
import collections
import importlib.util
import json
import sys

sys.path.insert(0, "scripts")


def load(mod):
    spec = importlib.util.spec_from_file_location(mod, f"scripts/{mod}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.T


T = {}
for m in ("notes_1208_top10", "notes_1208_a", "notes_1208_b"):
    T.update(load(m))

rows = json.load(open("data/scored_1208.json", encoding="utf-8"))
G = json.load(open("data/gates_1208.json", encoding="utf-8"))
res = json.load(open("data/residual_1208.json", encoding="utf-8"))
drop = json.load(open("data/xr_drop_1208.json", encoding="utf-8"))
aud = json.load(open("data/audit_1208_days.json", encoding="utf-8"))
top = rows[:10]
gd = collections.Counter(r["grade"] for r in rows)
tr = collections.Counter(r["track"] for r in rows)
ev = collections.Counter(r["evidence"] for r in rows)
g3 = G["gate3"]

# 每章一句定位（主会话判断，写在章首）
FRAME = {
    "2612.07380": "排第 1：本批唯一从「为什么不可扩展」出发、把测量/生成/渲染三段都给出原语的工作，问题重要性 5 分、创新 5 分、技术完整度 5 分。",
    "2612.06653": "排第 2：把「注视」这条免费信号正式接入自我中心世界动作模型，并配套决策级评测；拥挤场景增益最大，直指智能眼镜的主动服务。",
    "2612.07976": "排第 3：一个训练无关的闭环控制器，却顺带暴露了整条相机可控世界模型评测协议的遮蔽效应（75%–95% 误差被抹掉），工程可用性与方法论警示兼具。",
    "2612.06631": "排第 4：用「带几何锚的三维点记忆」让世界模型真正可被重访，并给出长程真值基准 Journey；这是持久世界的表示层答案。",
    "2612.07222": "排第 5：把立体几何与佩戴者手身份一起解决，并用真机策略成功率（60.0% vs 22.5%）证明度量精度对下游的真实价值。",
    "2612.06393": "排第 6：把静态 rigged 图生 3D 先验迁到视频条件骨架动画，绕开 4D 动画数据稀缺；运动越大优势越明显（6% → 26%）。",
    "2612.07147": "排第 7：首次把哈希冲突的信息损失写进编码器设计目标；11.43% 参数达前 SOTA、+12.43 dB，属表示层的「免费午餐」型改进。",
    "2612.07365": "排第 8：视觉+双手触觉+动捕时间对齐、逐帧接触真值、含失败样本——接触监督长期缺数据，这份基准补的是地基。",
    "2612.07843": "排第 9：把拼接从 2D 形变推进到 3D 场景推断，用两视图不一致作自监督误差信号；+3.73 dB / +4.01 dB 且单模型通吃图像与视频。",
    "2612.07009": "排第 10：几何先行的世界模型范式，脚手架寻址的记忆同时带来「可重访」与「可被程序改写」；817 m 校园步行重访 22.5 dB 是硬证据。",
}

L = []
A = L.append
A("# XR 每日论文解读报告 · 2026-12-08")
A("")
A("> **诚实口径**：本批处理的是 arXiv **2026-12-07（周一）公告组**，拉取日为 **2026-12-08 02:30（北京时间）**。"
  "公告日 ≠ 拉取日；12-05、12-06 为周末 `skipDays` 无公告组，故 12-07 组承接了周末积压（561 槽位 / 470 篇唯一）。"
  "12-08 组在本次运行时刻（早于 08:00 公告）尚未释放，未纳入本批。")
A("")
A(f"> **档位口径**：门③ today_max **{g3['today_max']}** < 库内近 30 天 Top10 均分 **{g3['base']}**（margin {g3['margin']}，重窗口 "
  f"[{g3['window_lo']}, {g3['window_hi']}) 入窗 {g3['in_window']} 条，已按 batch 剔除本次运行追加批）→ **非重磅日，本批 0 篇 S 级**。"
  "5 篇达 4.20 线（4.39/4.32/4.30/4.27/4.22）按校准口径记 **A** 并在表中注明「达线」。")
A("")
A("---")
A("")
A("## 一、执行摘要")
A("")
A(f"- **规模**：12-07 公告组 470 篇唯一 → 关键词/扩展词命中 73 → 人工剔 33（非 XR）→ 40；残差复核采纳 19 → 全文 59 → 定稿 **{len(rows)} 篇**。")
A(f"- **档位**：A {gd['A']} / B {gd['B']} / C {gd['C']} / **S 0**；证据 FULL {ev['FULL']} / PARTIAL {ev['PARTIAL']}。")
A(f"- **赛道**：{', '.join(f'{k} {v}' for k, v in tr.most_common())}。")
A(f"- **三关**：门① {G['gate1']['max_jaccard']}（<0.62）／门② {G['gate2']['n_tracks']} 赛道（≥5，无回补）／门③ {g3['today_max']} vs {g3['base']}（非重磅）。")
A(f"- **残差**：扫描 {res['n_scanned']} 条，疑似漏检 {res['n_flagged']} 条（{res['rate']*100:.1f}%），采纳 {len([r for r in rows if r['recall']=='RESIDUAL_ADOPT'])} 条。")
A("")
A("**本批三条主线**")
A("")
A("1. **世界模型开始补「记忆」这一课**：Ithaca、Onto、Re-Aim、PokéWorld、MemCWM、MaskWM 六篇在同一周从不同角度处理「回到原地还能不能看到同一面墙」。"
  "代表路线有二：**几何锚定的三维记忆**（Ithaca、Onto）与**闭环纠偏**（Re-Aim）。这是 XR 沉浸内容最缺的一环——没有持久世界，就没有可漫游的场景。")
A("2. **第一视角的「意图信号」被正式启用**：GazeWAM 证明注视能把拥挤场景的正确抓取从 53.9% 抬到 61.9%；EgoNavFlow 同批用眼动做多模态寻路预测。"
  "两篇互证：眼动不只是「输入设备」，更是**预测用户下一步的标签**。")
A("3. **触觉侧出现「可扩展性」的系统性回答**：XR 触觉的瓶颈不在单个执行器，而在测量-创作-渲染三段都不可扩展；本批的 2612.07380 把三段各给一套原语，MT-HOI 补上接触监督的数据地基。")
A("")
A("---")
A("")
A("## 二、Top10 排行榜")
A("")
A("| 排名 | 论文 | 赛道 | 总分 | 档位 | 一句话 |")
A("|---:|---|---|---:|:--:|---|")
for i, r in enumerate(top, 1):
    note = "（达 4.20 线，按校准记 A）" if r["value"] >= 4.20 else ""
    A(f"| {i} | [{r['id']}](https://arxiv.org/abs/{r['id']}) {r['title_zh']} | {r['track']} | **{r['value']:.2f}** | {r['grade']}{note} | {r['gist'][:60]}… |")
A("")
A("Top10 赛道覆盖 **6 个**：触觉与多模态 ×2、世界模型与仿真 ×3、化身与人体 ×2、交互与输入 ×1、神经渲染 ×1、重建与SLAM ×1。")
A("")
A("---")
A("")
A("## 三、逐篇深度解读（按重要性降序）")
A("")
for i, r in enumerate(top, 1):
    c = T[r["id"]]
    A(f"### 第 {i} 章　{r['title_zh']}")
    A("")
    A(f"> `arXiv:{r['id']}` ｜ 赛道：{r['track']} ｜ 总分 **{r['value']:.2f}（{r['grade']}）** ｜ 证据：{r['evidence']}（{r['level']}，{r['chars']:,} 字符）"
      f" ｜ 公告 {r['announce_day']} ｜ 召回：{r['recall']}")
    A("")
    A(f"**排序说明**：{FRAME[r['id']]}")
    A("")
    A("**一句话结论**　" + r["gist"])
    A("")
    A("**要解决的问题**　" + c["problem"])
    A("")
    A("**方法详解**　" + c["method"])
    A("")
    A("**实验与结果**")
    A("")
    for x in c["numbers"]:
        A(f"- {x}")
    A("")
    A("**创新点与贡献**　" + c["novelty"])
    A("")
    A("**局限与风险**　" + c["limits"])
    A("")
    A("**可复现性**　" + (c.get("code") or "未提供"))
    A("")
    A("**行动建议**　" + ("精读；优先复现其评测协议（尤其决策级/长程重访类指标），这类指标往往比模型本身更有迁移价值。" if r["track"] in
      ("世界模型与仿真", "触觉与多模态") else "精读；注意其与库内同赛道工作的差异点，方法可作为后续基线。"))
    A("")
    A("---")
    A("")
A("## 四、当日全量 7 维度对比表")
A("")
A("| # | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档位 |")
A("|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:--:|")
for i, r in enumerate(rows, 1):
    s = r["scores"]
    A(f"| {i} | [{r['id']}](https://arxiv.org/abs/{r['id']}) {r['title'][:56]} | {r['track']} | {s['IMP']} | {s['NOV']} | {s['TEC']} | "
      f"{s['EXP']} | {s['PER']} | {s['TRL']} | {s['REP']} | **{r['value']:.2f}** | {r['grade']} |")
A("")
A("（完整 7 维表含证据等级与全标题：`papers/daily/2026-12-08/7dim-table.md`）")
A("")
A("---")
A("")
A("## 五、覆盖率校验与筛选过程")
A("")
A("### 5.1 三关结果")
A("")
A("| 关 | 判据 | 数值 | 结论 |")
A("|---|---|---|---|")
A(f"| 门① 同质 | 最大 Jaccard < 0.62 | {G['gate1']['max_jaccard']}（{G['gate1']['pair'][0]} vs {G['gate1']['pair'][1]}） | PASS |")
A(f"| 门② 赛道 | Top10 ≥5 赛道 | {G['gate2']['n_tracks']} 赛道 | PASS（未回补） |")
A(f"| 门③ 天花板 | today_max ≥ 库内近 30 天 Top10 均分 | {g3['today_max']} vs {g3['base']}（margin {g3['margin']}） | 非重磅，无 S |")
A("")
A("### 5.2 为什么本批「厚腰」")
A("")
A("58 篇里 39 篇落在 A 档（3.60–4.20），3.77 这一个分值上聚了 10 篇。原因有二：其一，世界模型/高斯/触觉三条线的工程成熟度在 2026 年底整体抬高，"
  "「作出可运行系统 + 若干基准领先」已成常态，PER/EXP 普遍 4 分；其二，真正范式级突破（NOV 5）本批仅 6 篇。按 skill §8.6.3，**不得为凑排名拔高评分**，"
  "故 4.39 即为当日最高，且明确不宣称重磅。")
A("")
A("### 5.3 残差复核")
A("")
A(f"- 扫描 `data/nonxr_1208.json` **{res['n_scanned']} 条**，疑似漏检 **{res['n_flagged']} 条（{res['rate']*100:.1f}%）**，采纳 **{len([r for r in rows if r['recall']=='RESIDUAL_ADOPT'])} 条**。")
A(f"- 分赛道：{', '.join(f'{k} {v}' for k, v in res['by_track'].items())}。")
A("- 被采纳条目（均经全文抓取+评分，未直接入馆）：")
for f in res["flagged"]:
    A(f"  - `{f['id']}` ｜{f['track']}｜{f['title'][:64]}")
A("")
A("**判读**：本批残差集中在「世界模型 / 持久场景 / 3D 记忆」表述——这类论文标题常不含 XR 关键词（如 `revisiting generated worlds`、`code world model`），"
  "正是关键词层的盲区。与 11-27 批「几何记忆 / 世界模型状态 / 社会具身」的判断一致，**世界模型类表述连续两批成为最大漏检源**；若下批再现，应优先评估把 "
  "`world model` + `memory` 组合提为摘要级必备词，而不是再加语义簇。")
A("")
A("---")
A("")
A("## 六、附录")
A("")
A("### 6.1 数据源与采集")
A("")
for c, v in aud.items():
    A(f"- {c}: 最新 {v['newest_day']}；上一组 12-04 {v['prev']['got']}/{v['prev']['declared']}；"
      f"12-07 组 {v['new']['2026-12-07']['got']}/{v['new']['2026-12-07']['declared']}；12-05/06/08 declared=None")
A("")
A("- RSS：`WROTE=66 OK_CATS=7/7`；全量 689 条（new 333 / cross 137 / replace 219），published 全为 2026-12-07。")
A("- listing 470 篇 ⊂ RSS 全量，覆盖率 **1.0000**（缺收 0），故未走 API id_list。")
A("")
A("### 6.2 剔除与降级清单")
A("")
A(f"- 人工剔除非 XR **{len(drop)-1} 篇**（另 1 篇为已抓全文的 `2612.06910`）：")
for k, v in list(drop.items()):
    A(f"  - `{k}`：{v['drop_reason']}")
A("")
A("### 6.3 证据等级与抓取失败")
A("")
A(f"- 抓取 59 篇：FULL {ev['FULL']}、PARTIAL {ev['PARTIAL']}（`2612.07166`，ar5iv 仅得 5,589 字符）、ABSTRACT_ONLY 0。")
A("- 全程串行 3s/篇，无 429/406 阻塞；`_manifest.json` 78 条（上批 19 + 本批 59），未复现 O-15 覆盖缺陷。")
A("")
A("### 6.4 与上批次的衔接")
A("")
A("- 上一批 2026-12-05 处理 12-04 公告组（主批 68 + backfill 6），registry 1,700 / notes 1,287 / daily 97。")
A("- 本批后：registry **1,758**（+58）、notes **1,342**（+55，C 级 3 篇不解读）、daily **99**。")
A("- 12-05/12-06 无公告组，非漏跑；对 12-04 组复采 762 槽位 / 608 唯一、未入馆 540 篇摘要全覆盖，命中 42 篇全在 12-05 处置集合 → **0 漏网**。")
A("")
A("### 6.5 遗留与下批注意")
A("")
A("- 渠道①（WorkBuddy 托管）本会话仍无 `workbuddy_sites_deploy`，**累计第 49 批挂账**，不得声称已发布。")
A("- 硬件显示侧本批有两篇正向破冰：`2612.06718`（相位感知风险约束渲染，裸眼立体显示）、`2612.06758`（SSIM 常数即显示对比阈值）。"
  "这是继 CVQPG/HoOPOE 之后显示器件侧最实质的一次补位，建议后续关注「显示端指标口径」这一子方向。")
A("- 世界模型类表述连续两批成为残差最大来源，下批若再现应评估关键词表调整（而非继续容忍 4–5% 漏检）。")

open("reports/XR-Daily-Report-2026-12-08.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print("report chars", len("\n".join(L)))
