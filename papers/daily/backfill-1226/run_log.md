# 运行日志 · backfill-1226（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-26_all.jsonl`（2026-12-25 公告 RSS 全量 773 条，其中 `replace` 类 322 条）；`scripts/triage_1226.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1226.json` 命中 **42 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-25，非当日新提交**；RSS `published` 全为 2026-12-25T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定（2511.10647 2025-11、2605.13794 2026-05、2507.12462 2025-07、2412.09608 2024-12、2112.01517 2021-12、2609.01899 2026-09、2508.07372 2025-08、2602.05132 2026-02、2611.03033 2026-11）；本批单独编号 `backfill-1226`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1226.py` 串行抓取（主池 43 + backfill 9 = 52 篇）：backfill 9 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 56,244–221,128。

## 3. 评分
- 4 组分组评分（g00–g03，各 13 篇）按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A 9 / B 0 / C 0**，均值 4.143、最高 **4.50**（2511.10647，按口径记 A）。
- 达 4.20 线 4 篇（2507.12462 4.50、2511.10647 4.50、2605.13794 4.50、2412.09608 4.47），按口径全部记 A 并带 `grade_note`；未达线 5 篇（最低 3.70 2611.03033）。
- L1 分布：三维表征与渲染 5 / 空间感知与建图定位 2 / 评测与数据 1 / 人机交互与界面 1；主会话未对本批做额外 OVERRIDE（9 篇首评与复核一致，均分 4.143）。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.28 vs 均分 4.586，margin -0.306、heavy_day_raw=false、blockbuster=false → 主批 0 篇 S）；本批最高 4.50 高于主批最高 4.28，但按 backfill 口径不参与重磅日判定、最高记 A。
- 与主批 43 篇无 id 重叠（`cand_1226.json` 与 `backfill_pool_1226.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1226.md`）、独立 MOC（`papers/MOC/MOC-backfill-1226.md`）。
- 门①：本批 9 篇无 watch 对（6 对 watch 全部落在主批）；逐篇核验均未入库（`old_replace_1226.json` 全部 `in_registry=False`）。

## 5. 产物
- daily `papers/daily/backfill-1226/7dim-table.md`；原子笔记 9 篇（batch=`backfill-1226`、announce_type=`replace`、date=`2026-12-26`；本批无 C 级）；registry 追加 9 条（date=2026-12-26、batch=backfill-1226）；总索引批次表单列 backfill-1226 行。
