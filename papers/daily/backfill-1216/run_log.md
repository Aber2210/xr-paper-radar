# 运行日志 · backfill-1216（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-16.jsonl`（2026-12-15 公告 RSS 全量 1522 条，其中 `replace` 类 521 条）；`scripts/triage_1216.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1216.json` 命中 **50 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-15，非当日新提交**；RSS `published` 全为 2026-12-15（replacement 公告日），真实首发月按 arXiv id 前缀推定；本批单独编号 `backfill-1216`，**不参与当日重磅日判定、永不记 S、最高记 A**。
- 候选（`data/backfill_pool_1216.json`）**9 篇**，首发月：2410.05044→2024-10、2512.22819→2025-12、2606.00307→2026-06、2603.14686→2026-03、2607.11500→2026-07、2608.01492→2026-08、2610.32381→2026-10、2610.38405→2026-10、2607.29106→2026-07。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1216.py` 串行抓取（主池 58 + backfill 9 = 67 篇）：backfill 9 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 46,098–94,324。

## 3. 评分
- 6 组分组评分（g00–g05）中 backfill 9 篇按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A 8 / B 1 / C 0**，均值 3.850、最高 **4.00**（2410.05044）；无 ≥4.20 篇。
- L1 分布：空间感知与建图定位 3 / 化身与人体 2 / 三维表征与渲染 2 / 生成与世界模型 1 / 评测与数据 1。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批仍为 4.57 vs 均分 4.530，margin +0.040，blockbuster=false）；即使计入，本批最高 4.00 也低于主批最高，结论不变。
- 与主批 81 篇无 id 重叠（`cand_1216.json` 与 `backfill_pool_1216.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1216.md`）、独立 MOC（`papers/MOC/MOC-backfill-1216.md`）。

## 5. 产物
- daily `papers/daily/backfill-1216/7dim-table.md`；原子笔记 9 篇（batch=`backfill-1216`、announce_type=`replace`、date=`2026-12-16`）；registry 追加 9 条（date=2026-12-16、batch=backfill-1216）；总索引批次表单列 backfill-1216 行。
