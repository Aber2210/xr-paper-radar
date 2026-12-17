# -*- coding: utf-8 -*-
"""生成 reports/XR-Daily-Report-2026-12-18.md（主批 54 篇；backfill 单列，不混入本报告章节）。"""
import collections, io, json, os, re
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-18", "2026-12-17"
ROWS = json.load(io.open("data/scored_1218.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1218.json", encoding="utf-8"))
G1, G2, G3, RES, BC = G["gate1"], G["gate2"], G["gate3"], G["residual"], G["batch_counts"]
BCM, BCB = G["batch_counts_main"], G["batch_counts_backfill"]
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1218"]
assert len(MAIN) == 54 and len(BF) == 6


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
ge_s = sorted([r for r in MAIN if r["value"] >= S_MIN], key=lambda r: -r["value"])
s_rows = [r for r in MAIN if r["grade"] == "S"]
assert len(s_rows) == 8 and len(ge_s) == 8
drop = json.load(io.open("data/xr_pool_1218_drop.json", encoding="utf-8"))
drop_reasons = collections.Counter(v.get("reason", "?") for v in drop.values())
res_full = json.load(io.open("data/residual_1218.json", encoding="utf-8"))
old = json.load(io.open("data/old_replace_1218.json", encoding="utf-8"))
cand = json.load(io.open("data/cand_1218.json", encoding="utf-8"))
bfpool = json.load(io.open("data/backfill_pool_1218.json", encoding="utf-8"))
assert set(cand) == {r["id"] for r in MAIN}
assert set(bfpool) == {r["id"] for r in BF}
assert sum(r["chars"] > 0 for r in ROWS) == 60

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
A("# XR 每日论文解读报告 · 2026-12-18")
A("")
A("> 批次：**2026-12-17（周四）单日公告组**（公告日 2026-12-17 08:00 北京时间释放；拉取日 2026-12-18 02:30，**公告日 ≠ 拉取日**）。")
A("> 数据源：arXiv listing 对账 7/7 分类 + RSS 7/7 分类（`--no-filter` **753 条**）+ **60 篇全文**（主批 54 + backfill-1218 6；**L0/FULL 57 + PARTIAL 3**，PARTIAL 为 2612.25203 / 2612.25393 / 2612.25479）。")
A("> 全部结论以全文证据为准；**12-18 组 02:30 尚未释放**（早于 08:00 北京时间公告时刻）——本报告解读的是 12-17 公告组，不是「12-18 当日新论文」。")
A("> **主批 54 篇**；**backfill-1218 的 6 篇旧稿 replace 再公告单列**，不混入本报告章节，见 `reports/XR-Backfill-Report-1218.md`。")
A("> **评分口径披露**：本批四组子代理在 IMP/NOV/TEC/EXP/PER 五维给 5 分率 24.5%（1216/1217 两批 9.9%），存在整体上浮一档的严重度漂移；主会话按统一锚点逐篇以全文证据复核，对 26 篇（主批 24 + backfill 2）做 `OVERRIDE` 校准（逐条依据见 `scripts/build_scored_1218.py`），校准后主批均值 3.86。")
A("")
A("## 一、执行摘要")
A("")
A(f"- **入馆主批 54 篇**（S {BCM['S']} / A {BCM['A']} / B {BCM['B']} / C {BCM['C']}，均值 {mean_v:.3f}），Top10 实数 10 篇、门槛 {TOP[-1]['value']:.2f}。来源：KW {rec['KW']} / 残差采纳 {rec['RESIDUAL_ADOPT']} / 标题扩展 {rec['TITLE_EXTRA']} / COOCC {rec['KW_COOCC']}。**重磅日，授予 S {len(s_rows)} 篇**（{'、'.join('%s %.2f' % (r['id'], r['value']) for r in s_rows)}）。")
A(f"- **三关**：门① 最大 Jaccard **{G1['max_jaccard']:.3f}**（symmetric 口径，{G1['pair'][0]} vs 库内 {G1['pair'][1]}）PASS（watch {G1.get('watch_n', 0)} 对，审读摘要判读非同质重复、仅提示人工复核；legacy 对照 {G1['legacy_asymmetric']['max_jaccard']:.3f}）；门② Top10 覆盖 **{G2['n_l1']} 个 L1**（{' / '.join('%s %d' % (k, v) for k, v in G2['top10_l1'].items())}）PASS、纯值即达、**未触发 cap 回补**；门③ today_max **{G3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{G3['base']:.3f}**（[{G3['window_lo']}, {G3['window_hi']})、{G3['window_n']:,} 条入窗、**剔除本批 {G3['this_run_batches_excluded']}**）→ margin **{G3['margin']:+.3f}**（≥0.05），`heavy_day_raw={str(G3['heavy_day_raw']).lower()}`、`blockbuster={str(G3['blockbuster']).lower()}`、`s_awarded={str(G3['s_awarded']).lower()}` ⇒ **重磅日，S 授予 {len(s_rows)} 篇**。")
A("- **必须保留的敏感性口径**：今日最高分 2612.26114（4.70，Narcissus）单篇支撑重磅日判定（高于均分 0.134）；若其任一 0.20 权重维度（IMP/NOV）由 5 降为 4 → **4.50**，或任一 0.15 维度（TEC/PER）由 5 降为 4 → **4.55**，均 < 4.566 → margin 转负、`blockbuster=false`、`s_awarded=false` → **全批 0 篇 S**（次高 4.42 不能独立触发）。4.70 比库内窗口最高 2612.12068（4.65，12-10）高 0.05，属新窗口最高。详见 §5.5。")
A("")
A("**三个值得记住的判断：**")
A("")
A("1. **实到虚（real-to-sim）的价值不在「渲染逼真」，而在能否让策略零样本落到真机并形成进化闭环。** Narcissus（4.70，S 第一篇）在盲测真人/渲染判别 53%（51/96、近随机）的前提下，以统一刚体/软体/线缆/薄片摩擦求解器 + 真实反馈校准，在真机 YAM 上完成拼图 35/35 并扩展到 5 个未见布局 99/99（合计 **134/134**），而零样本/单样本基线均 0/3；同一循环中策略不改权重即可在仿真内进化（120 块拼图 51→120/120）。对 XR/具身团队，这给出了「普通机器人视频 → 可训练数字孪生」的低门槛路径（开源代码与项目页）。")
A("2. **几何基础模型的效率曲线更多被「预训练目标与校准」改写，而非继续堆 3D 标注。** OpenVGL（4.34，S）以密集对应预测为唯一目标在百万级视频片段上自监督预训练，仅用 **50K** 公开 3D 标注适配即匹配或超过百万级标注训练的 SOTA，并给出全开放配方；Coop3rSLAM（4.35，S）用前馈 3D 重建先验把跨智能体对齐解耦为轻量直接对应问题，ATE **5.80 cm**、全局地图精度 +32.3%–65.7%、传输量低 2.7×–43.2×；CAB（4.42，S）用 Learn-then-Test 按难度分组校准对应点预算，2,623 对盲测保持全预算召回、CPU 提速 1.68×–2.71×、72 条件风险 ≤0.62%。")
A("3. **3D 大模型的「测量 vs 记忆」是空间智能评测的分水岭。** ARMA（4.34，S）证明五个开放 3D-LLM 在场景缩放时答案几乎不动（平均斜率 −0.12–0.35，而测量应为 1），根因之一是从 2D 掩码提升的标注仅 29% 正确；Caliper 自动修复到 **90%/91%** 并发布 Caliper-3D，Mask Readout + 缩放训练使斜率升至 0.80/0.77、重缩放 ScanNet++ 领先 **15.5/16.6 个百分点**。与之呼应，cuVSLAM（4.30，S）把轮式编码器紧耦合进工业级视觉惯性求解器，ADI-AMR 立体平均 APE 0.242→**0.097 m**、nuScenes mini 单目 1.964→**0.523 m**（3.8×）、单帧 <2 ms，说明可观测/可校准的几何先验在落地系统中同样关键。")
A("")
A(f"结构特征：主批 8 个 L1 分布为 {' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}。Top10 由空间感知与建图定位（4 篇）与生成与世界模型（3 篇）主导，感知与认知 2 篇、化身与人体 1 篇；**硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇**，`器件触觉与系统` 仅 1 篇（2612.26967 图化触觉编码，4.00 A）。证据 PARTIAL 3 篇均按摘要级保守评分并披露（2612.25203 C、2612.25393 C、2612.25479 B）。残差率 4.0%（16/401）较上批 3.07% 上升。")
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
A("- listing 7/7 分类 `show=500`（`declared≠got` 自动补页）：最新公告日全部 **2026-12-17**；12-17 组 **614 槽位 / 501 篇唯一**（CV 204 / GR 19 / HC 32 / MM 11 / RO 100 / AI 227 / IV 21），逐分类 `declared=got`。12-18 组 02:30 尚未释放（`declared=None / got=0`）。")
A("- 上一公告组（12-16）复核：未入馆 **537 = 588 − 51** 全部落入 12-17 批处置集合、摘要覆盖 1.0000、KW 命中 42 篇全已处置 → **0 漏网**（无 listing 漏网型 backfill）。")
A("")
A("### 5.2 采集与甄别")
A("- RSS `--no-filter` **753 条**（new 328 / replace 252 / cross 173，`published` 全 2026-12-17T00:00:00Z）；listing 501 篇覆盖率 **1.0000** → 免 id_list；KW 过滤输出 85 条。")
A("- 摘要级 KW 命中 **58** + 标题扩展 **28** + COOCC **14** = 候选池 **100**；`coocc_dropped` 10 / `nonxr` 401 / `old_replace` 27 / `inreg` 0。池 100 + 残差采纳 16 = 116 篇待定 → **keep 54 / drop 62**（剔除：机器人操作/具身策略/遥操作/机器人世界模型 23 / LLM·安全·系统·理论·其他 15 / 泛 CV·视频理解与生成·2D 其他 13 / 遥感测绘·无人机·自驾·工业建筑 7 / 医学·生物医学·健康传感 4）；主批 **54 篇 = 主池 38 + 残差采纳 16**。")
A("- 召回来源（主批）：KW 29 / 残差采纳 16 / 标题扩展 7 / COOCC 2；公告类型 `new` 48 / `cross` 6。")
A("")
A("### 5.3 残差复核（只报警，不改库）")
A(f"- `residual_scan.py dump/ingest 1218`：扫描 **{RES['scanned']}** 条 nonxr（verdicts {RES.get('verdicts', RES['scanned'])}），疑似漏检 **{RES['flagged']} 条（{RES['rate'] * 100:.1f}%）**，采纳 **{RES['adopted']} 条**并入候选池（生成与世界模型 7 / 三维表征与渲染 3 / 空间感知与建图定位 3 / 化身与人体 2 / 评测与数据 1）。**残差复核：扫描 401 条，疑似漏检 16 条（4.0%），采纳 16 条。**")
A("- 被采纳条目（id · 赛道 · 理由）：" + "；".join(f"{f['id']}（{f['track']}，{f['why']}）" for f in res_full["flagged"]) + "。")
A("- 口径：残差只进入人工挑选池，不自动入馆、不写 registry；采纳者仍走「全文抓取 → 评分 → 产物」全流程，并在召回字段留痕 `RESIDUAL_ADOPT`。")
A("")
A("### 5.4 三关")
A(f"- 门①（`gate1.py::scan_gate1`，{G1.get('caliber', 'symmetric_title')} `title+title_zh`）：最大 Jaccard **{G1['max_jaccard']:.3f}**（{G1['pair'][0]} vs {G1['pair'][1]}）< 0.62 → **{'PASS' if G1['pass'] else 'FAIL'}**；watch 关注对 **{G1.get('watch_n', 0)} 对**（{'；'.join('%s↔%s %.3f' % (p['id'], p['vs'], p['j']) for p in G1.get('watch_pairs', []))}），审读摘要判读**非同质重复、仅提示人工复核**，不自动剔除；legacy 非对称对照 **{G1['legacy_asymmetric']['max_jaccard']:.3f}**（仅对账）。")
A("  - Top5 相似对：" + "；".join(f"{p['id']}↔{p['vs']} {p['j']:.3f}" for p in G1["top5"]) + "。")
A(f"- 门②：纯值 Top10 覆盖 {G2['n_l1']} 个 L1（{' / '.join('%s %d' % (k, v) for k, v in G2['pure_l1'].items())}），任一 L1 ≤{G2['cap']} 篇（4/3/2/1）→ **{'PASS' if G2['pass'] else 'FAIL'}**，**未触发 cap 回补**（`rescreen_ops=[]`）；全批 8 个 L1。")
A(f"- 门③：today_max **{G3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{G3['base']:.3f}**（窗口 [{G3['window_lo']}, {G3['window_hi']})、**{G3['window_n']:,} 条入窗**、按 batch 剔除本批 {G3.get('this_run_batches_excluded')}）→ margin **{G3['margin']:+.3f}**，`heavy_day_raw={str(G3['heavy_day_raw']).lower()}`、`blockbuster={str(G3['blockbuster']).lower()}`、`s_awarded={str(G3['s_awarded']).lower()}` → **重磅日，授予 S {len(s_rows)} 篇**（{'、'.join('%s %.2f' % (r['id'], r['value']) for r in s_rows)}）。")
A("  - 库内 Top10（进窗）：" + " / ".join(f"{a.replace('arXiv:', '')} {b:.2f}（{c}）" for a, b, c in G3["top10_lib"]) + "。")
A("  - **口径注记**：门③ 窗口不含本次运行追加的批次（当日主批 `2026-12-18` + `backfill-1218`）；backfill 不参与当日重磅日判定，且按口径永不授 S。")
A("")
A("### 5.5 敏感性分析与校准披露（必读）")
A(f"- 本批最高分 **{G3['today_max']:.2f}**（2612.26114 Narcissus）高于均分 {G3['base']:.3f} 的幅度为 **{G3['margin']:+.3f}**（超 0.05 门槛 0.084）；该分数超过库内窗口最高 2612.12068（4.65，12-10）0.05，属**新窗口最高**。均分 4.566 已含 12-17 批 CROSS 2（4.65）入窗。")
A("- **单维敏感性**：2612.26114 = 0.20×5(IMP) + 0.20×5(NOV) + 0.15×5(TEC) + 0.15×4(EXP) + 0.15×5(PER) + 0.08×4(TRL) + 0.07×4(REP) = 4.70。若任一 0.20 维（IMP/NOV）5→4 → **4.50 < 4.566**；若任一 0.15 维（TEC/PER）5→4 → **4.55 < 4.566** → margin 转负 → `blockbuster=false`、`s_awarded=false`、**全批 0 篇 S**（次高 PMM/CAB 4.42 < 4.566，不能独立触发）。反向：若后续批次使窗口 Top10 均分上行 >0.134，同日同分亦不再构成重磅日。**8 篇 S 的授予全部依赖 2612.26114 单篇守住重磅日判定，属高风险边界。**")
A("- **定分依据（防凑线说明）**：2612.26114 的 IMP/NOV/TEC/PER 5 来自全文证据（任意视频/机器人实到虚框架、24 类平台覆盖、统一刚体/软体/线缆/薄片摩擦求解器、真机 134/134 对比零样本 0/3、开源与项目页）；EXP 记 4 因真机定量仅 YAM 单平台、其余 24 平台为定性零样本评估；TRL 4（开源框架/非产品）、REP 4（开源+项目页、未见顶会）。其余 7 篇 S（4.42–4.22）均在 4.20–4.42 区间，由多项全文证据支撑，且无一高于均分 4.566，不参与加重判定。**全部 26 篇 OVERRIDE 及逐条事实依据见 `scripts/build_scored_1218.py` 注释；本批未做任何为凑线的无依据抬分。**")
A("- **严重度校准披露**：本批四组子代理在 IMP/NOV/TEC/EXP/PER 五维的 5 分率为 24.5%（1216/1217 两批 9.9%），均值 3.99、≥4.20 达 22 篇；主会话按统一锚点（5=顶会级/显著提升/完整验证；4=合格；REP 最高 4）逐篇复核 26 篇（主批 24 + backfill 2），校准后主批均值 3.86、S 8 篇、≥4.20 共 8 篇。校准为非任意配额式：保留 5 分者均列出全文事实，降 5→4 者均给出证据不足或范围受限的具体理由。")
A("")
A("### 5.6 候选 → scored 差集校验")
A(f"- 主批：候选池 `cand_1218.json` **{len(cand)}** 篇 = scored 主批 **{len(MAIN)}** 篇，**差集 0 丢失**；backfill：`backfill_pool_1218.json` **{len(bfpool)}** 篇 = scored backfill **{len(BF)}** 篇，**差集 0 丢失**。")
A("")
A("## 六、附录")
A("")
A("### 6.1 抓取与证据等级")
A("- 60 篇全文（主批 54 + backfill 6）：**L0/FULL 57 + PARTIAL 3**；manifest **1,990 → 2,050**（+60），覆盖 60/60，无 MISSING、无 429、无 O-15 告警；字符范围 2,456–331,537。")
A("- **PARTIAL 3 篇（如实披露）**：2612.25203（L1/ar5iv，4,484 字符，C 2.40）、2612.25393（L1/ar5iv，5,007 字符，C 2.52）、2612.25479（L0/html，2,456 字符，B 3.10）；抓取链仅取得 arXiv/ar5iv 落地页 chrome，实质为摘要级证据，故评分保守、报告结论以摘要为限。")
A("")
A("### 6.2 证据分布与档位")
A(f"- 主批证据：FULL {ev['FULL']} / PARTIAL {ev['PARTIAL']}；档位：S {gd['S']} / A {gd['A']} / B {gd['B']} / C {gd['C']}（均值 {mean_v:.3f}、中位 3.92）。C 级 {gd['C']} 篇仅入馆不出笔记：{'、'.join(r['id'] for r in MAIN if r['grade'] == 'C')}。")
A(f"- 全批（含 backfill-1218 6 篇）：S {BC['S']} / A {BC['A']} / B {BC['B']} / C {BC['C']}；backfill 单独为 A {BCB.get('A', 0)} / B {BCB.get('B', 0)}（最高 4.30，2607.22123 DB-VIO 按口径记 A 并带 grade_note）。")
A("")
A("### 6.3 剔除原因统计（主池 drop 62 篇）")
for k, v in drop_reasons.most_common():
    A(f"- {k}：{v} 篇")
A("- 归因由 `scripts/keep_1218.py` 人工定稿时打标（`data/xr_pool_1218_drop.json` 的 `reason` 字段），供趋势观察。")
A("")
A("### 6.4 backfill-1218 概况（旧稿 replace 再公告，单列）")
A("- **6 篇**（A 3 / B 3，最高 4.30）：均为 2026-12-17 公告 RSS 中 `replace` 类旧稿再公告（`old_replace_1218.json` XR 命中 27 篇中筛出 6 篇），**RSS 公告日 2026-12-17、非当日新提交**；首发月 2025-07～2026-07；不参与当日重磅日判定、永不记 S、最高记 A（2607.22123 4.30 记 A 并带 grade_note）。详见 `reports/XR-Backfill-Report-1218.md`、`papers/MOC/MOC-backfill-1218.md`、`papers/daily/backfill-1218/7dim-table.md`。")
A("")
A("### 6.5 持续缺口（跨批观察）")
A("- 硬件显示侧（波导/可变焦/近眼光学/Maxwellian/光场器件）连续多批 0 篇器件级工作；本批 `器件触觉与系统` 仅 1 篇（2612.26967 图化触觉编码，4.00 A），非显示器件。")
A(f"- 本批主题集中：{' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}；空间感知与建图定位 12 篇与三维表征与渲染 12 篇并列第一，生成与世界模型 11 篇；三者合计 35 篇占主批 64.8%。")
A("")
A("## 七、发布记录")
A("")
A("（发布后回填）")
A("")

out = "reports/XR-Daily-Report-%s.md" % DAY
txt = "\n".join(L)
io.open(out, "w", encoding="utf-8", newline="\n").write(txt)
print("WROTE", out, "lines", len(L), "chars", len(txt), "doublepct", txt.count("%%"))
