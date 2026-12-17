# 运行日志 · backfill-1218（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-18_all.jsonl`（2026-12-17 公告 RSS 全量 753 条，其中 `replace` 类 252 条）；`scripts/triage_1218.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1218.json` 命中 **27 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-17，非当日新提交**；RSS `published` 全为 2026-12-17T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定；本批单独编号 `backfill-1218`，**不参与当日重磅日判定、永不记 S、最高记 A**。
- 候选（`data/backfill_pool_1218.json`）**6 篇**，首发月：2607.22123→2026-07、2508.05899→2025-08、2507.11797→2025-07、2509.18662→2025-09、2606.19985→2026-06、2604.05156→2026-04。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1218.py` 串行抓取（主池 54 + backfill 6 = 60 篇）：backfill 6 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 49,473–142,207。

## 3. 评分
- 4 组分组评分（g00–g03，各 15 篇）中 backfill 6 篇按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算，并对 2607.22123、2508.05899 两篇做同口径严重度校准：**S 0 / A 3 / B 3 / C 0**，均值 3.608、最高 **4.30**（2607.22123）；达 4.20 线 1 篇（按口径记 A 并带 grade_note）。
- L1 分布：空间感知与建图定位 2 / 生成与世界模型 1 / 人机交互与界面 1 / 器件触觉与系统 1 / 三维表征与渲染 1。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.70 vs 均分 4.566，margin +0.134，blockbuster=true、授 S 8 篇）；本批最高 4.30 亦低于主批最高。
- 与主批 54 篇无 id 重叠（`cand_1218.json` 与 `backfill_pool_1218.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1218.md`）、独立 MOC（`papers/MOC/MOC-backfill-1218.md`）。

## 5. 产物
- daily `papers/daily/backfill-1218/7dim-table.md`；原子笔记 6 篇（batch=`backfill-1218`、announce_type=`replace`、date=`2026-12-18`）；registry 追加 6 条（date=2026-12-18、batch=backfill-1218）；总索引批次表单列 backfill-1218 行。
