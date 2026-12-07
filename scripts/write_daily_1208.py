# -*- coding: utf-8 -*-
"""2026-12-08 当日三件套：7dim-table.md / scored.md / run_log.md"""
import collections
import json
import os

rows = json.load(open("data/scored_1208.json", encoding="utf-8"))
G = json.load(open("data/gates_1208.json", encoding="utf-8"))
res = json.load(open("data/residual_1208.json", encoding="utf-8"))
aud = json.load(open("data/audit_1208_days.json", encoding="utf-8"))
man = json.load(open("data/fulltext/_manifest.json", encoding="utf-8"))
D = "papers/daily/2026-12-08"
os.makedirs(D, exist_ok=True)

hdr = ("| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |\n"
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")
lines = []
for i, r in enumerate(rows, 1):
    t = r["title_zh"].replace("|", "/")
    s = r["scores"]
    g = "A†" if (r["grade"] == "A" and r["value"] >= 4.20) else r["grade"]
    lines.append(f"| {i} | {r['id']} | {t} | {r['track']} | "
                 f"{s['IMP']} | {s['NOV']} | {s['TEC']} | {s['EXP']} | {s['PER']} | {s['TRL']} | {s['REP']} | "
                 f"**{r['value']:.2f}** | {g} | {r['announce']} | {r['evidence']} |")
open(f"{D}/7dim-table.md", "w", encoding="utf-8").write(
    "# 7 维对比表 · 2026-12-08（主批 58 篇 = 39 新 + 19 残差采纳）\n"
    "权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；"
    "档位 S≥4.20 且 blockbuster / A3.60–4.20 / B3.00–3.60 / C<3.00。\n"
    "公告日 2026-12-07（周一）≠ 拉取日 2026-12-08（周二 02:30）；"
    "12-05/12-06 为周末 `skipDays`，积压合并组 561 槽位 / 470 篇唯一；12-08 组 02:30 未释放。\n"
    "† = 总分 ≥4.20 但门③ `blockbuster=false`，按校准关记 A（「达 S 线」而非重磅日，不得对外称重磅工作）。\n"
    "## 主批（公告日 2026-12-07，58 篇）\n"
    + hdr + "\n".join(lines) + "\n")

gd = collections.Counter(r["grade"] for r in rows)
ev = collections.Counter(r["evidence"] for r in rows)
tr = collections.Counter(r["track"] for r in rows)
g3 = G["gate3"]
scored = f"""# 2026-12-08 评分明细与覆盖率校验

## 1. 批次构成

- 公告日 **2026-12-07**（周一）≠ 拉取日 2026-12-08；12-05/12-06 为周末 skipDays 无公告组。
- listing 12-07 公告组：**561 槽位 / 470 篇唯一**（7 分类 `declared == got`，单页 show=500 补页 2 次）。
- 候选构成：摘要级关键词命中 47 篇 + 标题级扩展词补扫 26 篇 = 73 篇 → 人工剔除非 XR 33 篇 → **40 篇**；
  残差复核采纳 **{len([r for r in rows if r['recall']=='RESIDUAL_ADOPT'])} 篇** → 全文抓取 59 篇 → 定稿 **{len(rows)} 篇**（另剔 1 篇车辆轨迹规划，见 run_log）。
- 库内 cross/v2 再公告：**0 篇**（12-07 组 470 篇与 registry 交集为空）。

## 2. 档位与证据

- 档位分布：{dict(gd)}；证据等级：{dict(ev)}。
- ≥4.20 共 5 篇（4.39 / 4.32 / 4.30 / 4.27 / 4.22），但门③ 未判重磅日（today_max 4.39 < 库内近 30 天 Top10 均分 {g3['base']}，margin {g3['margin']}），
  按 2026-11-17 整改口径**记 A 并注明达线**，本批 **0 篇 S 级**。

## 3. 覆盖度三关

| 关 | 判据 | 本批数值 | 结论 |
|---|---|---|---|
| 门① 同质 | 最大 Jaccard < 0.62（仅对比非本批文献） | **{G['gate1']['max_jaccard']}**（{G['gate1']['pair'][0]} vs {G['gate1']['pair'][1]}） | PASS |
| 门② 赛道 | Top10 覆盖 ≥5 赛道 | **{G['gate2']['n_tracks']} 赛道**：{G['gate2']['top10_tracks']} | PASS，未触发回补 |
| 门③ 天花板 | today_max vs 库内近 30 天 Top10 均分 | {g3['today_max']} vs {g3['base']}（margin {g3['margin']}，heavy_day_raw={g3['heavy_day_raw']}，blockbuster={g3['blockbuster']}） | 非重磅日，无 S |

- 门③ 窗口 = [2026-11-08, 2026-12-08) 半开，入窗 {g3['in_window']} 条，**已按 batch 剔除本次运行追加的 `2026-12-08` 批**。
- 门② 纯值排序即为 6 赛道，未发生「重建与SLAM 独大」型回补（Top10 中该赛道仅 1 席）。
- 全批赛道分布：{dict(tr)}。

## 4. 残差复核（只报警，不入馆）

- 扫描 `data/nonxr_1208.json` **{res['n_scanned']} 条** → 疑似漏检 **{res['n_flagged']} 条（{res['rate']*100:.1f}%）** → 采纳 **{len([r for r in rows if r['recall']=='RESIDUAL_ADOPT'])} 条**。
- 分赛道：{res['by_track']}。
- 采纳路径：残差清单 → 全文抓取（19 篇，全 L0/FULL）→ 7 维评分 → 产物；清单本身未直接写入 registry。
- 近 3 日 rate：12-05 5.09% → 12-06 状态日（不适用）→ 12-08 **{res['rate']*100:.1f}%**，未触发「连续 3 日 >12% 上报」。

## 5. 排序与 Top10 产生

按加权分降序，同分按 IMP/NOV 降序、再按赛道多样性、再 id 升序：
{chr(10).join(f"{i}. {r['id']} {r['value']:.2f} {r['track']}" for i, r in enumerate(rows[:10], 1))}

- 4.07 处 4 篇同分（Ani4D / RIM-Hash / MT-HOI / GeoStitch），赛道互不相同，全部保留；第 10 席由 4.05 的 Onto 取得。
- 未为凑满 10 篇保留低覆盖论文，亦未因量少而放宽门槛（本批 4.05 即入榜）。
"""
open(f"{D}/scored.md", "w", encoding="utf-8").write(scored)

runlog = f"""# 2026-12-08 run_log

## 时间线（北京时间）

| 时刻 | 动作 | 结果 |
|---|---|---|
| 02:30 | 读取 automation memory（5c3e1e0a / 728fcb37）与 skill | 确认上一批为 12-04 公告组（主批 68 + backfill 6），12-05/12-06/12-07 为待处理窗口 |
| 02:31 | API 双主机探针（`export` / `arxiv.org`） | 均 200（entries=1），但按规矩仍以 RSS+listing 为主 |
| 02:32 | `scripts/audit_listing_1208.py`（7 分类 show=500，补页） | 全 7/7 `declared==got`；**最新公告日 2026-12-07**；12-05/12-06 `declared=None`（周末 skipDays）；12-07 组 561 槽位 / 470 唯一 |
| 02:33 | `scripts/fetch_rss.py --out data/raw/2026-12-08.jsonl` | `WROTE=66 OK_CATS=7/7`；全量 689 条，published 全为 2026-12-07 |
| 02:33 | `fetch_rss.py --no-filter` 取全量 | 689 条（new 333 / cross 137 / replace 219） |
| 02:33 | listing 470 篇 vs RSS 全量比对 | 覆盖 **1.0000**（缺收 0）→ 免 API id_list |
| 02:34 | `scripts/triage_1208.py` | KW 命中 47 + 标题扩展 26 = 73；库内既有 0 |
| 02:35 | `scripts/prune_1208.py` | 人工剔除 33 篇非 XR → 40 篇候选 |
| 02:35 | `fetch_fulltext.py` 40 篇（串行 3s） | 39 L0/FULL + 1 L1/PARTIAL（`2612.07166` 综述，仅 5,589 字符） |
| 02:36 | `residual_scan.py dump 1208` | nonxr 397 条 → 3 批 |
| 02:37 | 逐批通读 397 条（标题 + 摘要前两句） | 判 19 条应收录（世界模型 8 / 化身 3 / 重建 3 / 内容 2 / 渲染 2 / 神经渲染 1） |
| 02:37 | `residual_scan.py ingest` | 修正分母 bug 后 **19/397 = 4.8%** |
| 02:37 | `fetch_fulltext.py` 残差 19 篇 | 全 L0/FULL |
| 02:38 | manifest 断言 | 78 条 = 上批 19 + 本批 59，**未复现 O-15 覆盖** |
| 02:40 | 证据卡 + 逐篇核对关键数字 | `data/cards_1208/`（59 篇） |
| 02:48 | `build_scored_1208.py` | 58 篇定稿（剔 1 篇车辆轨迹规划）；门① 0.357 / 门② 6 赛道 / 门③ 4.39 vs 4.493 |
| 02:52 | `append_registry_1208.py`（先备份 `.bak-20261208`） | 1700 → **1758** |
| 02:55 | `generate_notes_1208.py` | 55 篇笔记（C 级 3 篇不解读） |

## 剔除与降级记录

1. **人工剔除 33 篇非 XR**（`data/xr_drop_1208.json`，逐条带理由）：数学 PDE 3 篇（Walk on Gaussian Level Sets）、病理/转录组/CT/EEG 4 篇、
   自动驾驶与 LiDAR 驾驶 5 篇、机器人操作与标定 5 篇、VLA token 路由与失败检测 2 篇、其他（特征上采样、线性注意力、AIGC 水印类、免责声明用户研究等）。
2. **额外剔除 1 篇已抓全文**：`2612.06910`（车辆操控极限下的轨迹规划）——标题级扩展词 `hand` 命中，实为车辆动力学控制，非 XR；
   全文已抓（属沉没成本），未入馆、未评分，记入 `data/xr_drop_1208.json`。
3. **PARTIAL 1 篇**：`2612.07166`（3DGS 在建筑施工的综述）L0 缺失 → L1 ar5iv 仅得 5,589 字符，按 PARTIAL 记，评分按摘要+可得正文，报告中显式标注。
4. **C 级不解读 3 篇**：`2612.07126`（2.98，城市 3DGS 自然语言接口）、`2612.07166`（2.40，综述）、`2612.07108`（2.30，2000 年代经典路线再公告）——仅入馆。

## 异常与修复

1. **`residual_scan.py ingest` 分母 bug**：旧版把「判定行数」当扫描总数，只写 `verdict=1` 的行会把 rate 抬到 100%（本批首跑即报 `19/19 100.0%`）。
   已改为以 `len(nonxr)` 作分母、另存 `n_verdicts`，重跑得 19/397 = 4.8%。**下游若沿用「只写正例」的判定习惯，必须用修正后版本。**
2. **`build_scored_1208.py` 幂等守卫过严**：入馆后重跑会因「库内已有」直接退出。已改为只对 `batch != 2026-12-08` 的库内条目判重，便于重跑。
3. **RSS 陈旧 feed 检查**：与 `2026-12-07.jsonl`（0 字节）、`2026-12-05_all.jsonl` 做 base_id 差集，`cur_only=62–66`，确认非陈旧 feed。
4. **`_manifest.json`**：本批未复现 O-15 覆盖（抓前 19 条 → 抓后 78 条，59 篇全在），断言通过。

## 未做/受限

- 未用 `arxiv.org/api/query` 做 id_list 补采（listing 覆盖率已 1.0000，无需）。
- `2612.06509`（OmniSVIn）正文未给统一 ATE 汇总，笔记只写可核对的事实，不补造数字。
"""
open(f"{D}/run_log.md", "w", encoding="utf-8").write(runlog)
print("daily artifacts written:", os.listdir(D))
