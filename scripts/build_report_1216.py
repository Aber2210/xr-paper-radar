# -*- coding: utf-8 -*-
"""生成 reports/XR-Daily-Report-2026-12-16.md（主批 81 篇；backfill 单列，不混入本报告章节）。"""
import collections, io, json, os, re
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-16", "2026-12-15"
ROWS = json.load(io.open("data/scored_1216.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1216.json", encoding="utf-8"))
G1, G2, G3, RES, BC = G["gate1"], G["gate2"], G["gate3"], G["residual"], G["batch_counts"]
BCM, BCB = G["batch_counts_main"], G["batch_counts_backfill"]
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1216"]
assert len(MAIN) == 81 and len(BF) == 9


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
drop = json.load(io.open("data/xr_pool_1216_drop.json", encoding="utf-8"))
drop_reasons = collections.Counter(v.get("reason", "?") for v in drop.values())
res_full = json.load(io.open("data/residual_1216.json", encoding="utf-8"))
old = json.load(io.open("data/old_replace_1216.json", encoding="utf-8"))
cand = json.load(io.open("data/cand_1216.json", encoding="utf-8"))
bfpool = json.load(io.open("data/backfill_pool_1216.json", encoding="utf-8"))
assert set(cand) == {r["id"] for r in MAIN}
assert set(bfpool) == {r["id"] for r in BF}
assert sum(r["chars"] > 0 for r in ROWS) == 90


def dg(r):
    return "A†" if r["grade"] == "A" and r["value"] >= S_MIN else r["grade"]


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
A("# XR 每日论文解读报告 · 2026-12-16")
A("")
A("> 批次：**2026-12-15（周二）单日公告组**（公告日 2026-12-15 08:00 北京时间释放；拉取日 2026-12-16 02:30，**公告日 ≠ 拉取日**）。")
A("> 数据源：arXiv listing 对账 7/7 分类 + RSS 7/7 分类（`--no-filter` **1,522 条**）+ **90 篇全文**（主批 81 + backfill-1216 9；**90 × L0/FULL**，无 PARTIAL）。")
A("> 全部结论以全文证据为准。**12-16 组 02:30 尚未释放**（早于 08:00 北京时间公告时刻）——本报告解读的是 12-15 公告组，不是「12-16 当日新论文」。")
A("> **主批 81 篇**（连续 3 批 12-11 60 / 12-12 52 / 12-15 39 以来最大单批）。**backfill-1216 的 9 篇旧稿 replace 再公告单列**，不混入本报告章节，见 `reports/XR-Backfill-Report-1216.md`。")
A("")
A("## 一、执行摘要")
A("")
A(f"- **入馆主批 81 篇**（S 0 / A {BCM['A']} / B {BCM['B']} / C {BCM['C']}，均值 {mean_v:.3f}），Top10 实数 10 篇、门槛 4.07。来源：KW {rec['KW']} / 残差采纳 {rec['RESIDUAL_ADOPT']} / 标题扩展 {rec['TITLE_EXTRA']} / COOCC {rec['KW_COOCC']}。")
A(f"- **三关**：门① 最大 Jaccard **{G1['max_jaccard']:.3f}**（symmetric 口径，{G1['pair'][0]} vs 库内 {G1['pair'][1]}）PASS（watch {G1.get('watch_n', 0)} 对，逐对判读非同质重复、仅提示人工复核；legacy 对照 {G1['legacy_asymmetric']['max_jaccard']:.3f}）；门② Top10 覆盖 **{G2['n_l1']} 个 L1**（{' / '.join('%s %d' % (k, v) for k, v in G2['top10_l1'].items())}）PASS、纯值 4 个 L1 触发一次 cap 回补；门③ today_max **{G3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{G3['base']:.3f}**（[{G3['window_lo']}, {G3['window_hi']})、{G3['window_n']:,} 条入窗、剔除本批）→ margin **{G3['margin']:+.3f}**，`heavy_day_raw={str(G3['heavy_day_raw']).lower()}`、`blockbuster={str(G3['blockbuster']).lower()}`、`s_awarded={str(G3['s_awarded']).lower()}` ⇒ **非重磅日，全批无 S**。")
A(f"- **必须说明的口径**：本批有 **{len(ge420)} 篇 ≥4.20**（{'、'.join('%s %.2f' % (r['id'], r['value']) for r in ge420)}），但门③ 未判重磅日（`heavy_day_raw=true` 但 margin +0.040 < 0.05，属险过条款），按 `grade_caliber` 统一记 **A** 并在 `grade_note` 留痕（表中标 A†）。不得把「{len(ge420)} 篇超 4.20」表述为「{len(ge420)} 篇 S」。")
A("")
A("**三个值得记住的判断：**")
A("")
A("1. **全景/VR 视觉骨干不必重训：用物理光线对齐的潜预测就能把 2D 编码器迁到 360°。** 360°-JEPA（4.57）沿对齐物理光线做潜变量预测，单次遍历 85k 全景仅 1.5 GPU 时、部署推理成本不变；旋转分割在 15/16 种骨干上提升，极区语义保持翻倍、DINOv3-L 深度精度提升超 10 点，并发布 360RepBench（14 赛道）与 PanoEnhance-10K。对 XR 头显的全景感知，这是「不换骨干也能拿到球形几何」的低成本路线。")
A("2. **3D 空间记忆应当是可查询、可演化的关系数据库，而不是一行特征向量。** RelScan（4.50）把 3D 扫描一次摄入为开词汇物体关系数据库：谓词经背景词表竞争校准，OVQL 组合空间/布尔算子，缺失物体由带准入控制的语义开裂生成；Replica 严格实例 AP **24.7 vs 8.5**，单查询 **0.8 ms vs 重处理 8.8 s**。它把「空间记忆」从余弦检索推进到毫秒级关系查询，直接对应 XR 助手的「哪把椅子在白板附近」。")
A("3. **小模型写 3D 资产的门槛在数据与建模语言，不在参数规模。** Dust（4.35）提出 Sand3D 建模语言与 11 万+资产语料，2B–9B 开放模型单次生成程序，经有效性/连通性/绝对尺度奖励的 RL 后，9B 在 3DCodeBench 执行率 **99.5%**、刚性 F1 **0.475**，领先所有评测开放模型（含 2.8T MoE），形状与两个前沿模型统计不可区分。对 XR 内容管线，这意味着端侧/私有资产生成存在可落地的开放权重选项。")
A("")
A(f"结构特征：主批 8 个 L1 分布为 {' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}。**硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇**；`器件触觉与系统` 3 篇为触觉/力反馈与透明物体深度诊断，非显示器件。")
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
A("- listing 7/7 分类 `show=500`（`declared≠got` 自动补页）：最新公告日全部 **2026-12-15**；12-15 组 **1,168 槽位 / 1,001 篇唯一**（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21），逐分类 `declared=got`。12-16 组 02:30 尚未释放（`declared=None / got=0`）。")
A("- 上一公告组（12-14）复采 593 槽位 / 490 唯一：未入馆 **451 = 490 − 39** 全部落入 12-15 批处置集合、摘要覆盖 1.0000、KW 命中 24 篇全已处置 → **0 漏网**（无 listing 漏网型 backfill）。")
A("")
A("### 5.2 采集与甄别")
A("- RSS `--no-filter` **1,522 条**（new 732 / replace 521 / cross 269，`published` 全 2026-12-15）；listing 1,001 篇覆盖率 **1.0000** → 免 id_list。")
A("- 摘要级 KW 命中 **93** + 标题扩展 **42** + COOCC **29** = 候选池 **164**；`coocc_dropped` 30 / `nonxr` 837 / `old_replace` 50 / `inreg` 0。人工判读池 164 → **keep 58 / drop 106**（剔除：机器人操作/具身策略/遥操作/人形 45 / 泛 CV·图像处理·2D 其他 23 / 遥感测绘·无人机·自驾·工业检测 19 / LLM·安全·网络·系统·其他 12 / 医学·生物医学 7）；58 + 残差采纳 23 = 主批 **81 篇**。")
A("- 召回来源（主批）：KW 40 / 残差采纳 23 / 标题扩展 10 / COOCC 8；公告类型 `new` 71 / `cross` 10。")
A("")
A("### 5.3 残差复核（只报警，不改库）")
A(f"- `residual_scan.py dump/ingest 1216`：扫描 **{RES['scanned']}** 条 nonxr（verdicts {RES.get('verdicts', RES['scanned'])}），疑似漏检 **{RES['flagged']} 条（{RES['rate'] * 100:.2f}%）**，采纳 **{RES['adopted']} 条**并入候选池（三维表征与渲染 5 / 生成与世界模型 6 / 化身与人体 5 / 空间感知与建图定位 4 / 评测与数据 3）。**残差复核：扫描 837 条，疑似漏检 23 条（2.75%），采纳 23 条。**")
A("- 被采纳条目（id · 赛道 · 理由）：" + "；".join(f"{f['id']}（{f['track']}，{f['why']}）" for f in res_full["flagged"]) + "。")
A("- 口径：残差只进入人工挑选池，不自动入馆、不写 registry；采纳者仍走「全文抓取 → 评分 → 产物」全流程，并在召回字段留痕 `RESIDUAL_ADOPT`。")
A("")
A("### 5.4 三关")
A(f"- 门①（`gate1.py::scan_gate1`，{G1.get('caliber', 'symmetric_title')} `title+title_zh`）：最大 Jaccard **{G1['max_jaccard']:.3f}**（{G1['pair'][0]} vs {G1['pair'][1]}）< 0.62 → **{'PASS' if G1['pass'] else 'FAIL'}**；watch 关注对 **{G1.get('watch_n', 0)} 对**（{'；'.join('%s↔%s %.3f' % (p['id'], p['vs'], p['j']) for p in G1.get('watch_pairs', []))}），逐对判读**均非同质重复、仅提示人工复核**，不自动剔除；legacy 非对称对照 **{G1['legacy_asymmetric']['max_jaccard']:.3f}**（仅对账）。")
A("  - Top5 相似对：" + "；".join(f"{p['id']}↔{p['vs']} {p['j']:.3f}" for p in G1["top5"]) + "。")
A(f"- 门②：纯值 Top10 覆盖 4 个 L1（{' / '.join('%s %d' % (k, v) for k, v in G2['pure_l1'].items())}），空间感知与建图定位 5 篇超 cap {G2['cap']} → 触发 **cap 回补 1 次**（drop **{G2['rescreen_ops'][0]['drop']} AnyGSLoc 4.15**、add **{G2['rescreen_ops'][0]['add']} EgoShift 4.07**）；定稿 Top10 覆盖 **{G2['n_l1']} 个 L1**（{' / '.join('%s %d' % (k, v) for k, v in G2['top10_l1'].items())}），任一 L1 ≤{G2['cap']} 篇 → **{'PASS' if G2['pass'] else 'FAIL'}**；全批 8 个 L1。")
A(f"- 门③：today_max **{G3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{G3['base']:.3f}**（窗口 [{G3['window_lo']}, {G3['window_hi']})、**{G3['window_n']:,} 条入窗**、按 batch 剔除本批 {G3.get('this_run_batches_excluded')}）→ margin **{G3['margin']:+.3f}**，`heavy_day_raw={str(G3['heavy_day_raw']).lower()}`、`blockbuster={str(G3['blockbuster']).lower()}`、`s_awarded={str(G3['s_awarded']).lower()}` → **非重磅日、0 篇 S**。")
A("  - 库内 Top10（进窗）：" + " / ".join(f"{a.replace('arXiv:', '')} {b:.2f}（{c}）" for a, b, c in G3["top10_lib"]) + "。")
A("  - **口径注记**：门③ 窗口不含本次运行追加的批次（当日主批 `2026-12-16` + `backfill-1216`）；backfill 不参与当日重磅日判定。")
A("")
A("### 5.5 敏感性分析（必读）")
A(f"- 本批最高分 **{G3['today_max']:.2f}** 高于均分 {G3['base']:.3f} 仅 **{G3['margin']:+.3f}**，需 today_max 再高 **{0.05 - G3['margin']:.3f}** 才触及 blockbuster 门槛（margin ≥ 0.05）。本批属**险过条款**（`heavy_day_raw=true` 但 `blockbuster=false`）：7 篇达线者（4.57/4.50/4.35/4.30/4.23/4.23/4.20）全部记 A 的结论对单维评分敏感，但按校准口径不得授 S。")
A("")
A("### 5.6 候选 → scored 差集校验")
A(f"- 主批：候选池 `cand_1216.json` **{len(cand)}** 篇 = scored 主批 **{len(MAIN)}** 篇，**差集 0 丢失**；backfill：`backfill_pool_1216.json` **{len(bfpool)}** 篇 = scored backfill **{len(BF)}** 篇，**差集 0 丢失**。")
A("")
A("## 六、附录")
A("")
A("### 6.1 抓取与证据等级")
A("- 90 篇全文（主批 81 + backfill 9）**全部 L0/FULL**，无 PARTIAL、无 L1–L5 降级、无 429/失败；manifest **1,845 → 1,912**（主池 58 + backfill 9）→ **1,935**（残差采纳 23）条，覆盖 90/90，O-15 守卫断言通过、未复发；G6 全文清单 1,935/1,935。")
A("")
A("### 6.2 证据分布与档位")
A(f"- 主批证据：FULL {ev['FULL']} / PARTIAL {ev['PARTIAL']}；档位：S 0 / A {gd['A']} / B {gd['B']} / C {gd['C']}（均值 {mean_v:.3f}）。C 级 {gd['C']} 篇仅入馆不出笔记：{'、'.join(r['id'] for r in MAIN if r['grade'] == 'C')}。")
A(f"- 全批（含 backfill-1216 9 篇）：S 0 / A {BC['A']} / B {BC['B']} / C {BC['C']}；backfill 单独为 A {BCB['A']} / B {BCB['B']}。")
A("")
A("### 6.3 剔除原因统计（主池 drop 106 篇）")
for k, v in drop_reasons.most_common():
    A(f"- {k}：{v} 篇")
A("- 归因由 `scripts/keep_1216.py` 人工定稿时打标（`data/xr_pool_1216_drop.json` 的 `reason` 字段），供趋势观察。")
A("")
A("### 6.4 backfill-1216 概况（旧稿 replace 再公告，单列）")
A(f"- **9 篇**（A {BCB['A']} / B {BCB['B']}，最高 4.00）：均为 2026-12-15 公告 RSS 中 `replace` 类旧稿再公告（`old_replace_1216.json` XR 命中 {len(old)} 篇中筛出 9 篇），**RSS 公告日 2026-12-15、非当日新提交**；首发月 2024-10 / 2025-12 / 2026-03 / 2026-06 / 2026-07 / 2026-08 / 2026-10；不参与当日重磅日判定、最高记 A。详见 `reports/XR-Backfill-Report-1216.md`、`papers/MOC/MOC-backfill-1216.md`、`papers/daily/backfill-1216/7dim-table.md`。")
A("")
A("### 6.5 持续缺口（跨批观察）")
A("- 硬件显示侧（波导/可变焦/近眼光学/Maxwellian/光场器件）连续多批 0 篇器件级工作；本批 `器件触觉与系统` 3 篇为触觉/力反馈与透明物体深度诊断（AlignTac / PHABS / 透明物体深度失败诊断），非显示器件。")
A(f"- 本批主题集中：{' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}；空间感知与建图定位 19 篇为第一大 L1。")
A("")
A("## 七、发布记录")
A("")
A("（发布后回填）")
A("")

out = "reports/XR-Daily-Report-%s.md" % DAY
txt = "\n".join(L)
io.open(out, "w", encoding="utf-8", newline="\n").write(txt)
print("WROTE", out, "lines", len(L), "chars", len(txt), "doublepct", txt.count("%%"))
