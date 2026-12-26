# 运行日志 · backfill-1226-gap（外部周报 Top10 缺口补录，非当日公告组）

## 1. 来源与口径
- **触发**：用户要求「不破坏当前结构的情况下补」，并评估是否把外部周报来源纳入管线。本批只补**近三期外部周报 Top10 中未入库且带 arXiv ID** 的缺口 3 篇；DOI-only 期刊条目（如 LPR `10.1002/lpor.72335`）不在本批（需另订 id 口径）。
- **对照来源**：`D:\Code\XR\XR周报_2026-12-02_第15期.md`（2611.36051 GazeSplat，Top10 #3）、`XR周报_2026-12-09_第16期.md`（Top10 与库内 0 缺口）、`XR周报_2026-12-16_第17期.md`（2612.22218 GLIMPSE Top10 #2、2612.20092 M2Gaze Top10 #10）。
- **批次键**：`backfill-1226-gap`（沿用 backfill 目录/报告/MOC 结构，未改任何既有批次文件）；`scripts/lib/weekly.py::BACKFILL_RUN_DATE` 登记运行日 `2026-12-26`（周报按 W52 归属）；`scripts/build_frontend.py::BATCH_LABELS` 新增标签。
- **口径**：`date=2026-12-26`、`batch=backfill-1226-gap`、`announce_type=gap`、`recall=GAP_BACKFILL`、`in_top10=false`；backfill 最高记 A、永不记 S、不参与当日门②/门③与重磅日判定；`today_max` 仍为主批 4.28（非重磅日 0 S 结论不变）。

## 2. 缺口归因（为什么此前没进库）
- **2611.36051 GazeSplat**（cs.RO，首发 2026-11-26，v2 11-30）：2026-12-02 公告批以旧稿 `replace` 出现，进入 `data/old_replace_1202.json`，但未进当日 `data/backfill_pool_1202.json`（旧稿二筛未选入）→ 漏收。
- **2612.20092 M2Gaze**（cs.CV，首发 2026-12-12）：进入 2026-12-16 批候选池，在 `data/xr_pool_1216_drop.json` 被归为「遥感测绘/无人机/自驾/工业检测」剔除 → 关键词边界误伤（驾驶舱多乘员 HCI 被当作自驾）。
- **2612.22218 GLIMPSE**（**q-bio.NC**，首发 2026-12-14）：主分类不在本项目 7 个 arXiv 分类（cs.CV/GR/HC/MM/RO/AI/eess.IV）内，listing/RSS 均不覆盖，从未进入 raw/候选池 → 分类覆盖盲区（需外部周报或扩分类/主题检索才能发现）。

## 3. 全文抓取
- `scripts/fetch_fulltext.py --ids 2611.36051,2612.22218,2612.20092 --out data/fulltext --abstracts data/gap_abstracts_1226.jsonl --sleep 3`：manifest **2,438 → 2,441**（断言通过，O-15 未复发）。
- 结果：**L0/FULL 2**（2611.36051 46,921 字符；2612.22218 180,077 字符）+ **L1/PARTIAL 1**（2612.20092 4,868 字符，ar5iv 仅摘要页，按摘要级评估并在笔记/报告显式声明）。
- 元数据：`data/gap_meta_1226.json`（arXiv API 标题/摘要/首发日/分类）；摘要落盘 `data/gap_abstracts_1226.jsonl`。

## 4. 评分与档位（7 维权重：IMP.20 NOV.20 TEC.15 EXP.15 PER.15 TRL.08 REP.07）
| id | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 证据 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2611.36051 GazeSplat | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A | FULL |
| 2612.22218 GLIMPSE | 4 | 4 | 4 | 5 | 4 | 2 | 2 | **3.85** | A | FULL |
| 2612.20092 M2Gaze | 4 | 3 | 3 | 3 | 3 | 2 | 3 | **3.12** | B | PARTIAL |

- 计算：`grade_caliber.assign_grade(value, 'backfill-1226-gap', False)` → A/A/B；三篇均 < 4.20（S 线），无 grade_note 依赖。均值 3.607、最高 3.85。
- PARTIAL 约束：2612.20092 按摘要级评分，TEC/EXP/PER/NOV 未授 5；评分依据仅取摘要可核数字（MVGT 0.162 vs 0.180 等）。

## 5. 门① 与关系
- 门①（`scripts/gate1.py::scan_gate1`，symmetric title+title_zh，全库对比、剔本批 `backfill-1226-gap`）：**max 0.200**（2612.20092 vs 2612.04780）、`pass=true`、watch 0 对、legacy 0.158（`data/gate1_backfill_gap_1226.json`）。
- 与本批 2026-12-26 主批 43 篇、backfill-1226 9 篇均无 id 重叠（`in_registry=false` 逐篇核验，见 `data/gap_meta_1226.json` 与 registry 新增 3 行）；不改既有 7dim 表/报告/门③数值。
- registry **2,672 → 2,675**（先备份 `papers/library/registry.jsonl.bak-20261226-gap`）；notes **2,171 → 2,174**（新增 3 篇）；daily **126 → 127**（新增 `backfill-1226-gap` 目录）；周报 W52 由 `build_frontend.py` 自动刷新（backfill 单列、永不记 S）。

## 6. 产物
- `papers/daily/backfill-1226-gap/{7dim-table.md,run_log.md}`；原子笔记 3 篇（`papers/notes/2611.36051__gazesplat-persistent-instance-binding.md`、`2612.22218__glimpse-gaze-pupil-encoder.md`、`2612.20092__m2gaze-multi-occupant-gaze.md`）；
- `papers/MOC/MOC-backfill-1226-gap.md`、`reports/XR-Backfill-Report-1226-gap.md`；`papers/MOC/MOC-总索引.md` 追加批次行与明细段；
- `data/scored_gap_1226.json`、`data/gate1_backfill_gap_1226.json`、`data/gap_meta_1226.json`、`data/gap_abstracts_1226.jsonl`。
