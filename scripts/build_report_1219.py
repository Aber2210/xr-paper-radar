# -*- coding: utf-8 -*-
"""生成 reports/XR-Daily-Report-2026-12-19.md（主批 53 篇；backfill 单列，不混入本报告章节）。"""
import collections, io, json, os, re, statistics
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-19", "2026-12-18"
ROWS = json.load(io.open("data/scored_1219.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1219.json", encoding="utf-8"))
G1, G2, G3, RES, BC = G["gate1"], G["gate2"], G["gate3"], G["residual"], G["batch_counts"]
BCM, BCB = G["batch_counts_main"], G["batch_counts_backfill"]
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1219"]
assert len(MAIN) == 53 and len(BF) == 3


def sk(r):
    return (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"])


MAIN.sort(key=sk)
BF.sort(key=sk)
TOP = [r for r in MAIN if r["in_top10"]]
assert [r["id"] for r in TOP] == G["top10"]

gd = collections.Counter(r["grade"] for r in MAIN)
l1c = collections.Counter(r["l1"] for r in MAIN)
rec = collections.Counter(r["recall"].split(":")[0] for r in MAIN)
ev = collections.Counter(r["evidence"] for r in MAIN)
mean_v = round(sum(r["value"] for r in MAIN) / len(MAIN), 3)
median_v = statistics.median(r["value"] for r in MAIN)
ge_s = sorted([r for r in MAIN if r["value"] >= S_MIN], key=lambda r: -r["value"])
s_rows = [r for r in MAIN if r["grade"] == "S"]
assert len(s_rows) == 0 and len(ge_s) == 4
assert not G3["blockbuster"] and not G3["s_awarded"]
drop = json.load(io.open("data/xr_pool_1219_drop.json", encoding="utf-8"))
drop_reasons = collections.Counter(v.get("reason", "?") for v in drop.values())
res_full = json.load(io.open("data/residual_1219.json", encoding="utf-8"))
old = json.load(io.open("data/old_replace_1219.json", encoding="utf-8"))
cand = json.load(io.open("data/cand_1219.json", encoding="utf-8"))
bfpool = json.load(io.open("data/backfill_pool_1219.json", encoding="utf-8"))
assert set(cand) == {r["id"] for r in MAIN}
assert set(bfpool) == {r["id"] for r in BF}
assert sum(r["chars"] > 0 for r in ROWS) == 56
assert len(old) == 22
assert len(drop) == 53

notes_index = {}
for f in os.listdir("papers/notes"):
    m = re.match(r"^(\d{4}\.\d{4,5})__(.+)\.md$", f)
    if m:
        notes_index[m.group(1)] = f


def read_note(pid):
    f = notes_index.get(pid)
    assert f, pid
    txt = io.open(os.path.join("papers/notes", f), encoding="utf-8").read()
    secs = {}
    for m in re.finditer(r"^## (.+?)\n(.*?)(?=\n## |\Z)", txt, re.S | re.M):
        val = m.group(2).strip().split("\n- 全文证据：")[0].strip()
        secs[m.group(1).strip()] = val
    return secs


def one_line(pid):
    return read_note(pid).get("一句话结论", "").replace("\n", " ").strip()


def dg(r):
    return r["grade"]


L = []
A = L.append
A("# XR 每日论文解读报告 · 2026-12-19")
A("")
A("> 批次：**2026-12-18（周五）单日公告组**（公告日 2026-12-18 08:00 北京时间释放；拉取日 2026-12-19 02:30，**公告日 ≠ 拉取日**）。")
A("> 数据源：arXiv listing 对账 7/7 分类 + RSS 7/7 分类（`--no-filter` **868 条**）+ **56 篇全文**（主批 53 + backfill-1219 3；**L0/FULL 54 + L1/PARTIAL 2**，PARTIAL 为 2612.27394 / 2612.27926）。")
A("> 全部结论以全文证据为准；**12-19 组 02:30 尚未释放**（早于 08:00 北京时间公告时刻）——本报告解读的是 12-18 公告组，不是「12-19 当日新论文」。")
A("> **主批 53 篇**；**backfill-1219 的 3 篇旧稿 replace 再公告单列**，不混入本报告章节，见 `reports/XR-Backfill-Report-1219.md`。")
A("> **评分口径披露**：本批四组子代理在 IMP/NOV/TEC/EXP/PER 五维给 5 分率 10.2%（40/392），符合历史 ~10% 锚点；主会话仅对 1 篇做 `OVERRIDE`（2612.29009 的 EXP/PER/TRL 2→3，纠正子代理摘录未抽到表格数值的误降，全文有 PARIS-synth / ArtGS-Multi / PARIS-real 三组定量与模型体积降近 3×；总分 2.55→2.93，档位仍 C），校准后主批均值 3.684。")
A("")
A("## 一、执行摘要")
A("")
A(f"- **入馆主批 53 篇**（S {gd.get('S', 0)} / A {gd['A']} / B {gd['B']} / C {gd['C']}，均值 {mean_v:.3f}、中位 {median_v:.2f}），Top10 实数 10 篇、门槛 {TOP[-1]['value']:.2f}。来源：KW {rec['KW']} / 残差采纳 {rec['RESIDUAL_ADOPT']} / KW+COOCC {rec['KW_COOCC']} / 标题扩展 {rec['TITLE_EXTRA']}。**非重磅日，授予 S {len(s_rows)} 篇**；{len(ge_s)} 篇达 S 线（{'、'.join('%s %.2f' % (r['id'], r['value']) for r in ge_s)}）按校准口径记 A 并带 `grade_note`。")
A(f"- **三关**：门① 最大 Jaccard **{G1['max_jaccard']:.3f}**（symmetric 口径，{G1['pair'][0]} vs 库内 {G1['pair'][1]}）PASS（watch {G1.get('watch_n', 0)} 对，审读摘要判读非同质重复、仅提示人工复核；legacy 对照 {G1['legacy_asymmetric']['max_jaccard']:.3f}）；门② Top10 覆盖 **{G2['n_l1']} 个 L1**（{' / '.join('%s %d' % (k, v) for k, v in G2['top10_l1'].items())}）PASS、纯值即达、**未触发 cap 回补**；门③ today_max **{G3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{G3['base']:.3f}**（[{G3['window_lo']}, {G3['window_hi']})、{G3['window_n']:,} 条入窗、**剔除本批 {G3['this_run_batches_excluded']}**）→ margin **{G3['margin']:+.3f}**（<0.05），`heavy_day_raw={str(G3['heavy_day_raw']).lower()}`、`blockbuster={str(G3['blockbuster']).lower()}`、`s_awarded={str(G3['s_awarded']).lower()}` ⇒ **非重磅日，S 授予 0 篇**。")
A(f"- **口径说明（非重磅日边界）**：本批 today_max {G3['today_max']:.2f} 低于窗口基线 {G3['base']:.3f} 达 {-G3['margin']:.3f}，未过 0.05 门槛，**不得授予 S**；4 篇达线论文（≥ S 线 {S_MIN:.2f}）按 `grade_caliber.assign_grade` 记 A 并带 `grade_note`，不构成 S 授予、不影响档案完整性。窗口基线最高为 2612.26114（4.70，12-18），次高 2612.12068 与 2612.23926（均 4.65）；本批无 S，故不存在「单篇支撑重磅日」型敏感性边界。详见 §5.5。")
A("")
A("**三个值得记住的判断：**")
A("")
A("1. **世界模型的价值落点正从「更大更强」转向「冻结/现成模型的测试时可用性」。** LeShell（4.40，Top1）证明 LeWorldModel 高斯壳层平台区仍保留可恢复的时间进度信息，在冻结模型上做无重训练离线规划，四基准闭环成功率较 LeWM+CEM 提升 14.6–38.3 个百分点、规划提速 49.3 倍至 7.0 ms；DARC（4.15）以训练无关的缺陷自适应重锚在 4 个世界模型家族、7 个基准上取得 2.4–3.0 倍端到端加速、边缘 Jetson AGX Thor 能耗降 59–70%；AMoMo（4.12）把预训练视频 DiT 的一次前向读成「未来对观测的注意力」，解码接触热图与深度后再提升为 3D 轨迹（ADE 13.8 cm vs 最强基线 24.7 cm，单次 0.35 s）。")
A("2. **空间感知的「误差源定位」比继续堆模块更高杠杆。** The Bend Is in the Data（4.35）在 6 个公开 LiDAR 数据集中发现光束俯仰角存在 0.075–0.24° 常量偏差并致轨迹随重力弯曲，提出的无真值校正估计在 118 组方法-序列中使 116 组减小弯曲、垂直误差减半；MetHoR（4.35）针对第一视角手部出画截断提出 TwinBox 双裁剪框与 CaliFlow 世界空间细化，H2O 上 W-MPJPE 由 HaWoR 的 37.4 mm 降至 15.7 mm（−58%）；mmSpaceRig（4.23）以 6×1T3R + 1×3T4R 分布式毫米波雷达与 5 相机建成 619K 帧 mmSpace，6×1T3R 在未见位置/朝向下 MPJPE 较最佳 3T4R 降 87.6%/47.7%。")
A("3. **数据、评测与隐私/安全边界构成空间智能落地的可信度底座。** 评测与数据 6 篇集中暴露能力缺口：LotusTea-Bench（交互诱导状态记忆，15 个 VWM 设置最高记忆分不足 55）、ARC-AGI-3D（最佳智能体 45.8% vs 人类 88.1%）、WorldAtlas（44 个模型/变体、113 次榜单，30 个模型上质量与一致性负相关 ρ=−0.43）、Flint（283 个 3D 物理谜题，成功率 25.6%→98.1%、人类 92.9%）、MOTIF（7,620 段语言标注手指运动动捕数据，旋转修复使关节跳变 7.65→2.71 次/10 万步）。同时 2612.28099（4.18）首次系统揭示几何基础模型逐图像 Token 可被反演重建源外观（反演重建 PSNR 21.28→15.04 dB，Pi3/DL3DV 姿态 AUC@20 保留 96.6%），把「Token 级隐私」推入几何基础模型的评测清单。")
A("")
A(f"结构特征：主批 8 个 L1 分布为 {' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}。Top10 由生成与世界模型（4 篇）、空间感知与建图定位（3 篇）、化身与人体（2 篇）、感知与认知（1 篇）构成；三维表征与渲染 11 篇无一进入 Top10（最高 2612.27679 4.05）。**硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇**，`器件触觉与系统` 仅 2 篇（2612.28516 Holo-former 无光栅神经全息 3.93 A；2612.27892 心率同步触觉干预 2.85 C，预注册 N=29 两周干预对心理健康无显著主效应）。证据 PARTIAL 2 篇均按摘要级保守评分并披露（2612.27394 B、2612.27926 C）。残差率 2.35%（12/510），较上批 4.0% 下降。")
A("")
A("## 二、Top10 排行榜")
A("")
A("| # | 论文 | L1 | 分值 | 档 | 一句话结论 | 证据 |")
A("|---|---|---|---|---|---|---|")
for n, r in enumerate(TOP, 1):
    one = one_line(r["id"]).replace("|", "／")
    A(f"| {n} | **{r['title_zh']}**（{r['id']}） | {r['l1']} | {r['value']:.2f} | {dg(r)} | {one} | {r['evidence']} |")
A("")
A("## 三、逐篇深度解读（按重要性降序，素材取自 `papers/notes/` 原子笔记）")
A("")
for n, r in enumerate(TOP, 1):
    s = r["scores"]
    sec = read_note(r["id"])
    A(f"### 第 {n} 名 · {r['title_zh']}（{r['l1']}，{r['value']:.2f}，{dg(r)}）")
    A("")
    A(f"`arXiv:{r['id']}` · 公告 {r['announce']} · `{r['cat']}` · 证据 {r['evidence']}（{r['level']}，{r['chars']:,} 字符）· 7 维 IMP{s['IMP']}/NOV{s['NOV']}/TEC{s['TEC']}/EXP{s['EXP']}/PER{s['PER']}/TRL{s['TRL']}/REP{s['REP']} · 召回 `{r['recall']}` · 赛道（旧）`{r['track']}` / L2 `{r['l2']}`")
    A("")
    A("**一句话结论。** " + sec["一句话结论"].replace("\n", " "))
    A("")
    A("**要解决的问题。** " + sec["要解决的问题"].replace("\n", " "))
    A("")
    A("**方法详解。** " + sec["方法详解"].replace("\n", " "))
    A("")
    A("**实验与结果。**")
    A("")
    A(sec["实验与结果"])
    A("")
    A("**创新点与贡献。**")
    A("")
    A(sec["创新点与贡献"])
    A("")
    A("**局限与风险。** " + sec["局限与风险"].replace("\n", " "))
    A("")
    A("**与文献库的关系。** " + sec["与文献库的关系"].replace("\n", " "))
    A("")
    A("**可复现性。** " + sec["可复现性（代码/数据/硬件）"].replace("\n", " "))
    A("")
    A("**行动建议。** " + sec["行动建议"].replace("\n", " "))
    A("")

A(f"## 四、当日全量 7 维度对比表（主批 {len(MAIN)} 篇，完整 7 维见 `papers/daily/{DAY}/7dim-table.md`）")
A("")
A("| # | arXiv | 论文 | L1 | 赛道（旧） | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, r in enumerate(MAIN, 1):
    s = r["scores"]
    A(f"| {n} | {r['id']} | {r['title_zh']} | {r['l1']} | {r['track']} | {s['IMP']} | {s['NOV']} | {s['TEC']} | {s['EXP']} | {s['PER']} | {s['TRL']} | {s['REP']} | {r['value']:.2f} | {dg(r)} | {r['announce']} | {r['evidence']} |")
A("")
A("## 五、覆盖率校验与筛选过程")
A("")
A("### 5.1 对账（先于拉取）")
A("- listing 7/7 分类 `show=500`（`declared≠got` 自动补页）：最新公告日全部 **2026-12-18**；12-18 组 **727 槽位 / 604 篇唯一**（CV 222 / GR 14 / HC 33 / MM 10 / RO 107 / AI 326 / IV 15），逐分类 `declared=got`、无需补页。12-19 组 02:30 尚未释放（`declared=None / got=0`）。")
A("- 上一公告组（12-17）复核：未入馆 **447 = 501 − 54** 全部落入 12-18 批处置集合、摘要覆盖 1.0、KW 命中 40 篇全已处置 → **0 漏网**（无 listing 漏网型 backfill）。")
A("")
A("### 5.2 采集与甄别")
A("- RSS `--no-filter` **868 条**（new 392 / replace 264 / cross 212，`published` 全 2026-12-18T00:00:00Z；cs.AI 366 / cs.CV 310 / cs.RO 119 / cs.HC 40 / cs.GR 16 / eess.IV 12 / cs.MM 5）；listing 604 篇覆盖率 **1.0** → 免 id_list。")
A("- 摘要级 KW 命中 **51** + 标题扩展 **21** + COOCC **22** = 候选池 **94**；`coocc_dropped` 20 / `nonxr` 510 / `old_replace` 22 / `inreg` 0。池 94 + 残差采纳 12 = 106 篇待定 → **keep 53 / drop 53**（剔除：机器人操作/具身策略/导航/世界模型(机器人) 18 / 遥感测绘·无人机·自驾·工业建筑 13 / LLM·安全·系统·理论·其他 9 / 医学·生物医学·健康传感 8 / 泛 CV·视频理解与生成·2D 其他 5）；主批 **53 篇 = 主池 41 + 残差采纳 12**。")
A("- 召回来源（主批）：KW 28 / 残差采纳 12 / KW+COOCC 7 / 标题扩展 6；公告类型 `new` 44 / `cross` 9。")
A("")
A("### 5.3 残差复核（只报警，不改库）")
A(f"- `residual_scan.py dump/ingest 1219`：扫描 **{RES['scanned']}** 条 nonxr（verdicts {RES.get('verdicts', RES['scanned'])}），疑似漏检 **{RES['flagged']} 条（{RES['rate'] * 100:.1f}%）**，采纳 **{RES['adopted']} 条**并入候选池（生成与世界模型 5 / 三维表征与渲染 3 / 化身与人体 2 / 空间感知与建图定位 1 / 评测与数据 1）。**残差复核：扫描 510 条，疑似漏检 12 条（2.4%），采纳 12 条。**")
A("- 被采纳条目（id · 赛道 · 理由）：" + "；".join(f"{f['id']}（{f['track']}，{f['why']}）" for f in res_full["flagged"]) + "。")
A("- 口径：残差只进入人工挑选池，不自动入馆、不写 registry；采纳者仍走「全文抓取 → 评分 → 产物」全流程，并在召回字段留痕 `RESIDUAL_ADOPT`。")
A("")
A("### 5.4 三关")
A(f"- 门①（`gate1.py::scan_gate1`，{G1.get('caliber', 'symmetric_title')} `title+title_zh`）：最大 Jaccard **{G1['max_jaccard']:.3f}**（{G1['pair'][0]} vs {G1['pair'][1]}）< 0.62 → **{'PASS' if G1['pass'] else 'FAIL'}**；watch 关注对 **{G1.get('watch_n', 0)} 对**（{'；'.join('%s↔%s %.3f' % (p['id'], p['vs'], p['j']) for p in G1.get('watch_pairs', []))}），审读摘要判读**非同质重复、仅提示人工复核**，不自动剔除；legacy 非对称对照 **{G1['legacy_asymmetric']['max_jaccard']:.3f}**（仅对账）。")
A("  - Top5 相似对：" + "；".join(f"{p['id']}↔{p['vs']} {p['j']:.3f}" for p in G1["top5"]) + "。")
A(f"- 门②：纯值 Top10 覆盖 {G2['n_l1']} 个 L1（{' / '.join('%s %d' % (k, v) for k, v in G2['pure_l1'].items())}），任一 L1 ≤{G2['cap']} 篇（4/3/2/1）→ **{'PASS' if G2['pass'] else 'FAIL'}**，**未触发 cap 回补**（`rescreen_ops=[]`）；全批 8 个 L1。")
A(f"- 门③：today_max **{G3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{G3['base']:.3f}**（窗口 [{G3['window_lo']}, {G3['window_hi']})、**{G3['window_n']:,} 条入窗**、按 batch 剔除本批 {G3.get('this_run_batches_excluded')}）→ margin **{G3['margin']:+.3f}**，`heavy_day_raw={str(G3['heavy_day_raw']).lower()}`、`blockbuster={str(G3['blockbuster']).lower()}`、`s_awarded={str(G3['s_awarded']).lower()}` → **非重磅日，S 授予 0 篇**；4 篇达线（{'、'.join('%s %.2f' % (r['id'], r['value']) for r in ge_s)}）按校准口径记 A 并带 `grade_note`。")
A("  - 库内 Top10（进窗）：" + " / ".join(f"{a.replace('arXiv:', '')} {b:.2f}（{c}）" for a, b, c in G3["top10_lib"]) + "。")
A("  - **口径注记**：门③ 窗口不含本次运行追加的批次（当日主批 `2026-12-19` + `backfill-1219`）；backfill 不参与当日重磅日判定，且按口径永不授 S。")
A("")
A("### 5.5 敏感性分析与校准披露（必读）")
A(f"- **本批不授予 S，非重磅日**：today_max **{G3['today_max']:.2f}** 低于库内近 30 天 Top10 均分 **{G3['base']:.3f}**（margin **{G3['margin']:+.3f}**，距 0.05 门槛差 {0.05 - G3['margin']:.3f}），`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → 0 篇 S。4 篇达 S 线（≥ {S_MIN:.2f}）按 `grade_caliber.assign_grade` 记 A 并带 `grade_note`（2612.27309 4.40 / 2612.28101 4.35 / 2612.28413 4.35 / 2612.28641 4.23），下批若窗口基线回落、同分论文须按当日门③ 重新现算。")
A("- **窗口参照**：进窗口 [2026-11-19, 2026-12-19) 的库内 Top10 均分 4.586 中，最高 4.70（2612.26114，12-18 上批重磅日）、次高 4.65（2612.12068 12-10、2612.23926 12-17），第 10 位 4.50（2612.05911）。均分处于历史高位，本批 4.40 无法触及——**这不代表 4.40 批次质量差，而是基线窗口被上批重磅日抬高**；报告与前端须如实呈现 margin −0.186。")
A("- **定分依据（防凑线说明）**：4 篇达线论文的分数均由全文证据给出——2612.27309（IMP5/NOV5/TEC4/EXP4/PER5/TRL3/REP3=4.40）来自冻结 LeWM 上 4 基准 14.6–38.3 pt 提升、49.3× 加速与理论分析，但 REP 3（未见开源仓库承诺/顶会）与 TRL 3 限制其上限；2612.28101（IMP5/NOV4/TEC4/EXP5/PER4/TRL4/REP4=4.35）有 6 数据集 118 组对照的强外部效度，NOV 记 4 因属「误差源发现+校正」而非新架构；2612.28413（IMP5/NOV4/TEC4/EXP5/PER5/TRL3/REP3=4.35）五基准最低误差、H2O −58%，TRL/REP 受限；2612.28641（IMP4/NOV4/TEC4/EXP5/PER5/TRL4/REP3=4.23）以 619K 帧数据集与 87.6%/47.7% 泛化增益入线。**本批未做任何为凑线的抬分**；仅 1 篇 OVERRIDE（2612.29009 EXP/PER/TRL 2→3，纠正摘录未抽到数值的误降，总分 2.55→2.93，档位仍为 C；依据见 `scripts/build_scored_1219.py`）。")
A("- **严重度校准披露**：四组子代理 5 分率 10.2%（40/392），与 1216/1217（9.9%）及历史 ~10% 锚点一致，无需整体降档；主会话仍对全部达线论文逐篇核对全文事实，未发现子代理高分虚抬；均值 3.684、≥4.20 共 4 篇（均为 A）。")
A("")
A("### 5.6 候选 → scored 差集校验")
A(f"- 主批：候选池 `cand_1219.json` **{len(cand)}** 篇 = scored 主批 **{len(MAIN)}** 篇，**差集 0 丢失**；backfill：`backfill_pool_1219.json` **{len(bfpool)}** 篇 = scored backfill **{len(BF)}** 篇，**差集 0 丢失**。")
A("")
A("## 六、附录")
A("")
A("### 6.1 抓取与证据等级")
A("- 56 篇全文（主批 53 + backfill 3）：**L0/FULL 54 + L1/PARTIAL 2**；manifest **2,050 → 2,106**（+56），覆盖 56/56，无 MISSING、无 429、无 O-15 告警；字符范围 4,401–279,990。")
A("- **PARTIAL 2 篇（如实披露）**：2612.27394（L1/ar5iv，4,729 字符，B 3.48）、2612.27926（L1/ar5iv，4,401 字符，C 2.55）；抓取链仅取得 arXiv/ar5iv 落地页 chrome，实质为摘要级证据，故评分保守、报告结论以摘要为限。")
A("")
A("### 6.2 证据分布与档位")
A(f"- 主批证据：FULL {ev['FULL']} / PARTIAL {ev['PARTIAL']}；档位：S {gd.get('S', 0)} / A {gd['A']} / B {gd['B']} / C {gd['C']}（均值 {mean_v:.3f}、中位 {median_v:.2f}）。C 级 {gd['C']} 篇仅入馆不出笔记：{'、'.join(r['id'] for r in MAIN if r['grade'] == 'C')}。")
A(f"- 全批（含 backfill-1219 3 篇）：S {BC.get('S', 0)} / A {BC['A']} / B {BC['B']} / C {BC['C']}；backfill 单独为 A {BCB.get('A', 0)} / C {BCB.get('C', 0)}（最高 4.35，2608.15651 Gaussian-JEPA 按口径记 A 并带 `grade_note`）。")
A("")
A("### 6.3 剔除原因统计（主池 drop 53 篇）")
for k, v in drop_reasons.most_common():
    A(f"- {k}：{v} 篇")
A("- 归因由 `scripts/keep_1219.py` 人工定稿时打标（`data/xr_pool_1219_drop.json` 的 `reason` 字段），供趋势观察。")
A("")
A("### 6.4 backfill-1219 概况（旧稿 replace 再公告，单列）")
A("- **3 篇**（A 2 / C 1，最高 4.35）：均为 2026-12-18 公告 RSS 中 `replace` 类旧稿再公告（`old_replace_1219.json` XR 命中 22 篇中筛出 3 篇），**RSS 公告日 2026-12-18、非当日新提交**；首发月 2023-09～2026-09；不参与当日重磅日判定、永不记 S、最高记 A（2608.15651 4.35 记 A 并带 `grade_note`）。详见 `reports/XR-Backfill-Report-1219.md`、`papers/MOC/MOC-backfill-1219.md`、`papers/daily/backfill-1219/7dim-table.md`。")
A("")
A("### 6.5 持续缺口（跨批观察）")
A("- 硬件显示侧（波导/可变焦/近眼光学/Maxwellian/光场器件）连续多批 0 篇器件级工作；本批 `器件触觉与系统` 仅 2 篇（2612.28516 Holo-former 神经全息 3.93 A、2612.27892 心率同步触觉 2.85 C），均非显示器件。")
A(f"- 本批主题集中：{' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}；生成与世界模型 16 篇、三维表征与渲染 11 篇、空间感知与建图定位 9 篇居前，三者合计 36 篇占主批 67.9%。")
A("")
A("## 七、发布记录")
A("")
A("（发布后回填）")
A("")

out = "reports/XR-Daily-Report-%s.md" % DAY
txt = "\n".join(L)
io.open(out, "w", encoding="utf-8", newline="\n").write(txt)
print("WROTE", out, "lines", len(L), "chars", len(txt), "doublepct", txt.count("%%"))
