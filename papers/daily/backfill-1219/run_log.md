# 运行日志 · backfill-1219（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-19_all.jsonl`（2026-12-18 公告 RSS 全量 868 条，其中 `replace` 类 264 条）；`scripts/triage_1219.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1219.json` 命中 **22 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-18，非当日新提交**；RSS `published` 全为 2026-12-18T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定（2608.15651 2026-08、2609.04860 2026-09、2309.05658 2023-09）；本批单独编号 `backfill-1219`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1219.py` 串行抓取（主池 53 + backfill 3 = 56 篇）：backfill 3 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 118,013–157,510。

## 3. 评分
- 4 组分组评分（g00–g03，各 14 篇）按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A 2 / B 0 / C 1**，均值 3.633、最高 **4.35**（2608.15651，≥4.20 按口径记 A 并带 grade_note）；2309.05658 综述 2.47 C（按综述口径 EXP/PER 低分）。
- L1 分布：评测与数据 2 / 三维表征与渲染 1。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.40 vs 均分 4.586，margin -0.186、heavy_day_raw=false、blockbuster=false → 主批 0 篇 S）；本批最高 4.35 亦低于主批最高。
- 与主批 53 篇无 id 重叠（`cand_1219.json` 与 `backfill_pool_1219.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1219.md`）、独立 MOC（`papers/MOC/MOC-backfill-1219.md`）。

## 5. 产物
- daily `papers/daily/backfill-1219/7dim-table.md`；原子笔记 2 篇（batch=`backfill-1219`、announce_type=`replace`、date=`2026-12-19`；C 级 2309.05658 仅入馆不出笔记）；registry 追加 3 条（date=2026-12-19、batch=backfill-1219）；总索引批次表单列 backfill-1219 行。
