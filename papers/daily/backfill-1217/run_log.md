# 运行日志 · backfill-1217（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-17_all.jsonl`（2026-12-16 公告 RSS 全量 859 条，其中 `replace` 类 271 条）；`scripts/triage_1217.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1217.json` 命中 **22 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-16，非当日新提交**；RSS `published` 全为 2026-12-16T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定；本批单独编号 `backfill-1217`，**不参与当日重磅日判定、永不记 S、最高记 A**。
- 候选（`data/backfill_pool_1217.json`）**5 篇**，首发月：2508.04078→2025-08、2604.03730→2026-04、2512.09617→2025-12、2609.40222→2026-09、2611.20518→2026-11。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1217.py` 串行抓取（主池 50 + backfill 5 = 55 篇）：backfill 5 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 48,527–212,663。

## 3. 评分
- 4 组分组评分（g00–g03）中 backfill 5 篇按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A 5 / B 0 / C 0**，均值 3.722、最高 **3.95**（2508.04078）；无 ≥4.20 篇。
- L1 分布：三维表征与渲染 2 / 人机交互与界面 1 / 生成与世界模型 1 / 评测与数据 1。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.65 vs 均分 4.551，margin +0.099，blockbuster=true、授 S 2 篇）；本批最高 3.95 亦低于主批最高。
- 与主批 50 篇无 id 重叠（`cand_1217.json` 与 `backfill_pool_1217.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1217.md`）、独立 MOC（`papers/MOC/MOC-backfill-1217.md`）。

## 5. 产物
- daily `papers/daily/backfill-1217/7dim-table.md`；原子笔记 5 篇（batch=`backfill-1217`、announce_type=`replace`、date=`2026-12-17`）；registry 追加 5 条（date=2026-12-17、batch=backfill-1217）；总索引批次表单列 backfill-1217 行。
