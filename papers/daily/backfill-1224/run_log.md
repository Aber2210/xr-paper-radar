# 运行日志 · backfill-1224（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-24_all.jsonl`（2026-12-23 公告 RSS 全量 909 条，其中 `replace` 类 361 条）；`scripts/triage_1224.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1224.json` 命中 **40 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-23，非当日新提交**；RSS `published` 全为 2026-12-23T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定（2606.01247 2026-06、2509.25191 2025-09、2605.29891 2026-05、2603.09703 2026-03、2603.23487 2026-03、2604.11038 2026-04、2612.25288 2026-12、2610.01148 2026-10）；本批单独编号 `backfill-1224`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1224.py` 串行抓取（主池 54 + backfill 8 = 62 篇）：backfill 8 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 53,100–209,364。

## 3. 评分
- 4 组分组评分（g00–g03，16/16/15/15 篇）按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A 7 / B 1 / C 0**，均值 3.965、最高 **4.40**（2606.01247，按口径记 A）。
- 达 4.20 线 2 篇：2606.01247 4.40、2509.25191 4.35（按口径最高记 A、带 grade_note）；未达线 6 篇（最低 3.35 2610.01148）。
- L1 分布：空间感知与建图定位 3 / 三维表征与渲染 2 / 生成与世界模型 2 / 感知与认知 1；主会话未对本批做额外 OVERRIDE（8 篇均在组内配额内，均分 3.965）。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.20 vs 均分 4.586，margin -0.386、heavy_day_raw=false、blockbuster=false → 主批 0 篇 S）；本批最高 4.40 高于主批最高 4.20，但按 backfill 口径不参与重磅日判定、最高记 A。
- 与主批 54 篇无 id 重叠（`cand_1224.json` 与 `backfill_pool_1224.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1224.md`）、独立 MOC（`papers/MOC/MOC-backfill-1224.md`）。
- 门①：本批 watch 关注对均落在主批（PB-HOI ↔ HOI-GPT 等 4 对），backfill 8 篇无 watch 对；逐篇核验均未入库（`old_replace_1224.json` 全部 `in_registry=False`）。

## 5. 产物
- daily `papers/daily/backfill-1224/7dim-table.md`；原子笔记 8 篇（batch=`backfill-1224`、announce_type=`replace`、date=`2026-12-24`；无 C 级）；registry 追加 8 条（date=2026-12-24、batch=backfill-1224）；总索引批次表单列 backfill-1224 行。
