# -*- coding: utf-8 -*-
"""生成 reports/XR-Daily-Report-2026-12-17.md（主批 50 篇；backfill 单列，不混入本报告章节）。"""
import collections, io, json, os, re
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-17", "2026-12-16"
ROWS = json.load(io.open("data/scored_1217.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1217.json", encoding="utf-8"))
G1, G2, G3, RES, BC = G["gate1"], G["gate2"], G["gate3"], G["residual"], G["batch_counts"]
BCM, BCB = G["batch_counts_main"], G["batch_counts_backfill"]
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1217"]
assert len(MAIN) == 50 and len(BF) == 5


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
ge420 = sorted([r for r in MAIN if r["value"] >= S_MIN], key=lambda r: -r["value"])
s_rows = [r for r in MAIN if r["grade"] == "S"]
assert len(s_rows) == 2 and len(ge420) == 2
drop = json.load(io.open("data/xr_pool_1217_drop.json", encoding="utf-8"))
drop_reasons = collections.Counter(v.get("reason", "?") for v in drop.values())
res_full = json.load(io.open("data/residual_1217.json", encoding="utf-8"))
old = json.load(io.open("data/old_replace_1217.json", encoding="utf-8"))
cand = json.load(io.open("data/cand_1217.json", encoding="utf-8"))
bfpool = json.load(io.open("data/backfill_pool_1217.json", encoding="utf-8"))
assert set(cand) == {r["id"] for r in MAIN}
assert set(bfpool) == {r["id"] for r in BF}
assert sum(r["chars"] > 0 for r in ROWS) == 55


def dg(r):
    return r["grade"]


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


L = []
A = L.append
A("# XR 每日论文解读报告 · 2026-12-17")
A("")
A("> 批次：**2026-12-16（周三）单日公告组**（公告日 2026-12-16 08:00 北京时间释放；拉取日 2026-12-17 02:30，**公告日 ≠ 拉取日**）。")
A("> 数据源：arXiv listing 对账 7/7 分类 + RSS 7/7 分类（`--no-filter` **859 条**）+ **55 篇全文**（主批 50 + backfill-1217 5；**55 × L0/FULL**，无 PARTIAL）。")
A("> 全部结论以全文证据为准。**12-17 组 02:30 尚未释放**（早于 08:00 北京时间公告时刻）——本报告解读的是 12-16 公告组，不是「12-17 当日新论文」。")
A("> **主批 50 篇**；**backfill-1217 的 5 篇旧稿 replace 再公告单列**，不混入本报告章节，见 `reports/XR-Backfill-Report-1217.md`。")
A("")
A("## 一、执行摘要")
A("")
A(f"- **入馆主批 50 篇**（S {BCM['S']} / A {BCM['A']} / B {BCM['B']} / C {BCM['C']}，均值 {mean_v:.3f}），Top10 实数 10 篇、门槛 3.99。来源：KW {rec['KW']} / 残差采纳 {rec['RESIDUAL_ADOPT']} / 标题扩展 {rec['TITLE_EXTRA']} / COOCC {rec['KW_COOCC']}。**重磅日，授予 S {len(s_rows)} 篇**（{'、'.join('%s %.2f' % (r['id'], r['value']) for r in s_rows)}）。")
A(f"- **三关**：门① 最大 Jaccard **{G1['max_jaccard']:.3f}**（symmetric 口径，{G1['pair'][0]} vs 库内 {G1['pair'][1]}）PASS（watch {G1.get('watch_n', 0)} 对，逐对审读均非同质重复、仅提示人工复核；legacy 对照 {G1['legacy_asymmetric']['max_jaccard']:.3f}）；门② Top10 覆盖 **{G2['n_l1']} 个 L1**（{' / '.join('%s %d' % (k, v) for k, v in G2['top10_l1'].items())}）PASS、纯值即达、**未触发 cap 回补**；门③ today_max **{G3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{G3['base']:.3f}**（[{G3['window_lo']}, {G3['window_hi']})、{G3['window_n']:,} 条入窗、剔除本批）→ margin **{G3['margin']:+.3f}**（≥0.05），`heavy_day_raw={str(G3['heavy_day_raw']).lower()}`、`blockbuster={str(G3['blockbuster']).lower()}`、`s_awarded={str(G3['s_awarded']).lower()}` ⇒ **重磅日，S 授予 {len(s_rows)} 篇**。")
A("- **必须保留的敏感性口径**：S 授予由 CROSS 2 单篇 4.65 支撑（高于基线 0.099）；若其任一 0.15 权重维度（TEC/EXP/PER）由 5 降为 4，总分降至 4.50 < 4.551，margin 转负、blockbuster=false，全批将 0 篇 S（JODY 4.27 不足以独立触发）。详见 §5.5。")
A("")
A("**三个值得记住的判断：**")
A("")
A("1. **多会话空间记忆的重定位应把「变化鲁棒」做进配准器与时序校验，而不是只换更强的描述子。** CROSS 2（4.65，本批 S 第一篇）在 CROSS 的 SE(3) 拓扑记忆上微调 VGGT-X 做跨会话配准、用机载测量恢复尺度，再加统计与时序验证；ROVER 跨 14 个月与夜间重定位率 **95–96%**（特征匹配基线 76%、原 CROSS 53%），四足真机 1.5 公里 207 次试验 **96–99.5%**。对 XR 头显的持久空间锚点，这是「长期同一空间、跨日/跨季节可用」的直接证据。")
A("2. **动态场景里的「人」不是噪声：把演员图作为潜假设与场景联合优化。** JODY（4.27，S）将 3D 轨迹视为潜在演员假设，联合优化演员图与动态高斯场景；相对 OmniRe 动态 PSNR 最高 **+6.56 dB**、IDF1 **+51.3 点**、恢复 **42.6%** 缺失观测。对多人 VR 捕获与多人重建，它把「先分人再重建」的误差链合并为一个可联合求解的问题。")
A("3. **世界模型可以采用「代码负责持久仿真、视频模型只负责实时渲染」的分工。** CSVR（4.18，A）以代码维持持久 3D 仿真并训练因果视频渲染器，单卡 H800 达 **24.01 FPS**，WorldDraft 48 个场景中 40 个时序排序第一，闭环控制 8 种设置中 7 种正确。它避开「长时漂移」的纯视频生成路线，是混合式世界模型的可行工程折中。")
A("")
A(f"结构特征：主批 8 个 L1 分布为 {' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}。**硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇**；`器件触觉与系统` 2 篇（2612.23763 触觉数据集 B、2612.24003 触觉皮肤 C）非显示器件；残差率 3.07% 较上批 2.75% 略升。")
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
A("- listing 7/7 分类 `show=500`（`declared≠got` 自动补页）：最新公告日全部 **2026-12-16**；12-16 组 **710 槽位 / 588 篇唯一**（CV 234 / GR 10 / HC 35 / MM 11 / RO 110 / AI 298 / IV 12），逐分类 `declared=got`。12-17 组 02:30 尚未释放（`declared=None / got=0`）。")
A("- 上一公告组（12-15）复核：复采 1,168 槽位 / 1,001 唯一，未入馆 **920 = 1,001 − 81** 全部落入 12-16 批处置集合、摘要覆盖 1.0000、KW 命中 86 篇全已处置 → **0 漏网**（无 listing 漏网型 backfill）。")
A("")
A("### 5.2 采集与甄别")
A("- RSS `--no-filter` **859 条**（new 412 / replace 271 / cross 176，`published` 全 2026-12-16T00:00:00Z）；listing 588 篇覆盖率 **1.0000** → 免 id_list。")
A("- 摘要级 KW 命中 **59** + 标题扩展 **27** + COOCC **13** = 候选池 **99**；`coocc_dropped` 12 / `nonxr` 488 / `old_replace` 22 / `inreg` 1（2612.22282 CamTrace）。池 99 + 残差采纳 15 = 114 篇待定 → **keep 50 / drop 64**（剔除：机器人操作/具身策略/遥操作/人形 25 / 遥感测绘·无人机·自驾·工业 12 / 泛 CV·图像处理·2D 其他 11 / LLM·安全·网络·系统·其他 10 / 医学·生物医学 6）；主批 **50 篇 = 主池 35 + 残差采纳 15**。")
A("- 召回来源（主批）：KW 26 / 残差采纳 15 / 标题扩展 6 / COOCC 3；公告类型 `new` 46 / `cross` 4。")
A("")
A("### 5.3 残差复核（只报警，不改库）")
A(f"- `residual_scan.py dump/ingest 1217`：扫描 **{RES['scanned']}** 条 nonxr（verdicts {RES.get('verdicts', RES['scanned'])}），疑似漏检 **{RES['flagged']} 条（{RES['rate'] * 100:.2f}%）**，采纳 **{RES['adopted']} 条**并入候选池（化身与人体 4 / 生成与世界模型 4 / 空间感知与建图定位 3 / 三维表征与渲染 2 / 感知与认知 2）。**残差复核：扫描 488 条，疑似漏检 15 条（3.07%），采纳 15 条。**")
A("- 被采纳条目（id · 赛道 · 理由）：" + "；".join(f"{f['id']}（{f['track']}，{f['why']}）" for f in res_full["flagged"]) + "。")
A("- 口径：残差只进入人工挑选池，不自动入馆、不写 registry；采纳者仍走「全文抓取 → 评分 → 产物」全流程，并在召回字段留痕 `RESIDUAL_ADOPT`。")
A("")
A("### 5.4 三关")
A(f"- 门①（`gate1.py::scan_gate1`，{G1.get('caliber', 'symmetric_title')} `title+title_zh`）：最大 Jaccard **{G1['max_jaccard']:.3f}**（{G1['pair'][0]} vs {G1['pair'][1]}）< 0.62 → **{'PASS' if G1['pass'] else 'FAIL'}**；watch 关注对 **{G1.get('watch_n', 0)} 对**（{'；'.join('%s↔%s %.3f' % (p['id'], p['vs'], p['j']) for p in G1.get('watch_pairs', []))}），逐对审读摘要**均非同质重复、仅提示人工复核**，不自动剔除；legacy 非对称对照 **{G1['legacy_asymmetric']['max_jaccard']:.3f}**（仅对账）。")
A("  - Top5 相似对：" + "；".join(f"{p['id']}↔{p['vs']} {p['j']:.3f}" for p in G1["top5"]) + "。")
A(f"- 门②：纯值 Top10 覆盖 {G2['n_l1']} 个 L1（{' / '.join('%s %d' % (k, v) for k, v in G2['pure_l1'].items())}），任一 L1 ≤{G2['cap']} 篇（3/3/3/1）→ **{'PASS' if G2['pass'] else 'FAIL'}**，**未触发 cap 回补**（`rescreen_ops=[]`）；全批 8 个 L1。")
A(f"- 门③：today_max **{G3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{G3['base']:.3f}**（窗口 [{G3['window_lo']}, {G3['window_hi']})、**{G3['window_n']:,} 条入窗**、按 batch 剔除本批 {G3.get('this_run_batches_excluded')}）→ margin **{G3['margin']:+.3f}**，`heavy_day_raw={str(G3['heavy_day_raw']).lower()}`、`blockbuster={str(G3['blockbuster']).lower()}`、`s_awarded={str(G3['s_awarded']).lower()}` → **重磅日，授予 S {len(s_rows)} 篇**（{'、'.join('%s %.2f' % (r['id'], r['value']) for r in s_rows)}）。")
A("  - 库内 Top10（进窗）：" + " / ".join(f"{a.replace('arXiv:', '')} {b:.2f}（{c}）" for a, b, c in G3["top10_lib"]) + "。")
A("  - **口径注记**：门③ 窗口不含本次运行追加的批次（当日主批 `2026-12-17` + `backfill-1217`）；backfill 不参与当日重磅日判定，且按口径永不授 S。")
A("")
A("### 5.5 敏感性分析（必读）")
A(f"- 本批最高分 **{G3['today_max']:.2f}**（CROSS 2）高于均分 {G3['base']:.3f} 的幅度为 **{G3['margin']:+.3f}**，刚过 0.05 门槛（超出门槛 0.049），且仅与库内窗口最高分（2612.12068，4.65，12-10）并列、非新纪录；Top10 均分之所以被顶破，是因为 4.65 与 4.27（JODY）两篇同时入窗 Top10。")
A(f"- **单维敏感性**：CROSS 2 总分 4.65 = 0.20×5 + 0.20×4 + 0.15×5 + 0.15×5 + 0.15×5 + 0.08×4 + 0.07×4。若任一 0.15 权重维度（TEC / EXP / PER）由 5 降为 4，总分降 0.15 至 **4.50 < 4.551**，margin 转负 → `blockbuster=false`、`s_awarded=false`、全批 0 篇 S（JODY 4.27 不足以独立触发）；若仅 JODY 下调（甚至低于 4.20），CROSS 2 仍 4.65、今日最高不变，门③ 仍判重磅日 → S 由 2 篇变 1 篇，结论方向不变。**S 授予实质由 CROSS 2 单篇支撑，属高风险边界判定。**")
A("- **定分依据（防凑线说明）**：CROSS 2 的 IMP/TEC/EXP/PER 均 5 来自全文证据——系统级跨会话重定位方案、四足 1.5 km / 207 次真机试验、跨 14 个月与夜间场景；JODY 的 4.27 = IMP5·NOV4·TEC5·EXP4·PER4·TRL4·REP3，以动态场景多人大幅增益（动态 PSNR +6.56 dB / IDF1 +51.3 点 / 恢复 42.6% 缺失观测）支撑 S 线。两篇均未做任何为凑 4.20 / margin 的调整，`OVERRIDE={}`。")
A("- **窗口滑动风险**：门③ 基线由窗口内库内 Top10 均分决定；若后续批次入窗的 Top10 均分上行 >0.099，同日同样分数将不再触发 blockbuster。跨批比较须以各批现算值为准。")
A("")
A("### 5.6 候选 → scored 差集校验")
A(f"- 主批：候选池 `cand_1217.json` **{len(cand)}** 篇 = scored 主批 **{len(MAIN)}** 篇，**差集 0 丢失**；backfill：`backfill_pool_1217.json` **{len(bfpool)}** 篇 = scored backfill **{len(BF)}** 篇，**差集 0 丢失**。")
A("")
A("## 六、附录")
A("")
A("### 6.1 抓取与证据等级")
A("- 55 篇全文（主批 50 + backfill 5）**全部 L0/FULL**，无 PARTIAL、无 L1–L5 降级、无 429/失败；manifest **1,935 → 1,990**（+55），覆盖 55/55；首跑在 33 篇后遇 `_manifest.json` 文件锁（另一进程占用）已由重跑闭环；O-15 守卫断言通过、未复发；G6 全文清单 1,990/1,990。")
A("")
A("### 6.2 证据分布与档位")
A(f"- 主批证据：FULL {ev['FULL']} / PARTIAL {ev['PARTIAL']}；档位：S {gd['S']} / A {gd['A']} / B {gd['B']} / C {gd['C']}（均值 {mean_v:.3f}、中位 3.77）。C 级 {gd['C']} 篇仅入馆不出笔记：{'、'.join(r['id'] for r in MAIN if r['grade'] == 'C')}。")
A(f"- 全批（含 backfill-1217 5 篇）：S {BC['S']} / A {BC['A']} / B {BC['B']} / C {BC['C']}；backfill 单独为 A {BCB.get('A', 0)} / B {BCB.get('B', 0)}（最高 3.95）。")
A("")
A("### 6.3 剔除原因统计（主池 drop 64 篇）")
for k, v in drop_reasons.most_common():
    A(f"- {k}：{v} 篇")
A("- 归因由 `scripts/keep_1217.py` 人工定稿时打标（`data/xr_pool_1217_drop.json` 的 `reason` 字段），供趋势观察。")
A("")
A("### 6.4 backfill-1217 概况（旧稿 replace 再公告，单列）")
A(f"- **5 篇**（A {BCB.get('A', 0)} / B {BCB.get('B', 0)}，最高 3.95）：均为 2026-12-16 公告 RSS 中 `replace` 类旧稿再公告（`old_replace_1217.json` XR 命中 {len(old)} 篇中筛出 5 篇），**RSS 公告日 2026-12-16、非当日新提交**；首发月 2025-08 / 2025-12 / 2026-04 / 2026-09 / 2026-11；不参与当日重磅日判定、最高记 A。详见 `reports/XR-Backfill-Report-1217.md`、`papers/MOC/MOC-backfill-1217.md`、`papers/daily/backfill-1217/7dim-table.md`。")
A("")
A("### 6.5 持续缺口（跨批观察）")
A("- 硬件显示侧（波导/可变焦/近眼光学/Maxwellian/光场器件）连续多批 0 篇器件级工作；本批 `器件触觉与系统` 2 篇为触觉数据集（2612.23763，B 3.07）与触觉皮肤（2612.24003，C 2.70），非显示器件。")
A(f"- 本批主题集中：{' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}；三维表征与渲染 12 篇为第一大 L1；三维表征与渲染 / 空间感知与建图定位合计 23 篇占主批 46%。")
A("")
A("## 七、发布记录")
A("")
A("（发布后回填）")
A("")

out = "reports/XR-Daily-Report-%s.md" % DAY
txt = "\n".join(L)
io.open(out, "w", encoding="utf-8", newline="\n").write(txt)
print("WROTE", out, "lines", len(L), "chars", len(txt), "doublepct", txt.count("%%"))
