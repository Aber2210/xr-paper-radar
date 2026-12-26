# 运行日志 · backfill-1223（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-23_all.jsonl`（2026-12-22 公告 RSS 全量 1706 条，其中 `replace` 类 586 条）；`scripts/triage_1223.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1223.json` 命中 **62 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-22，非当日新提交**；RSS `published` 全为 2026-12-22T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定（2509.19297 2025-09、2610.10855 2026-10、2606.20545 2026-06、2604.05621 2026-04、2609.36454 2026-09、2511.09827 2025-11、2603.20391 2026-03、2609.31198 2026-09）；本批单独编号 `backfill-1223`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1223.py` 串行抓取（主池 95 + backfill 8 = 103 篇）：backfill 8 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 58,039–107,915。

## 3. 评分
- 5 组分组评分（g00–g04，21/21/21/20/20 篇）按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A 7 / B 1 / C 0**，均值 3.861、最高 **4.20**（2509.19297，按口径记 A）。
- 达 4.20 线 1 篇：2509.19297 4.20（按口径最高记 A、带 grade_note）；未达线 7 篇（最低 3.57 2609.31198）。
- L1 分布：化身与人体 4 / 三维表征与渲染 2 / 生成与世界模型 1 / 空间感知与建图定位 1；主会话未对本批做额外 OVERRIDE（8 篇均在组内配额内，均分 3.861）。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.35 vs 均分 4.586，margin -0.236、heavy_day_raw=false、blockbuster=false → 主批 0 篇 S）；本批最高 4.20 亦低于主批最高 4.35。
- 与主批 95 篇无 id 重叠（`cand_1223.json` 与 `backfill_pool_1223.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1223.md`）、独立 MOC（`papers/MOC/MOC-backfill-1223.md`）。
- 门① watch 提示 2509.19297 VolSplat ↔ 库内 2609.21498 VoxelTTO（Jaccard 0.50）：审读摘要判读为不同工作（VolSplat 为 2025-09 原始体素对齐前馈 3DGS，VoxelTTO 为 2026-09 加测试时优化的后续路线），非同质重复，按旧稿补录保留。

## 5. 产物
- daily `papers/daily/backfill-1223/7dim-table.md`；原子笔记 8 篇（batch=`backfill-1223`、announce_type=`replace`、date=`2026-12-23`；无 C 级）；registry 追加 8 条（date=2026-12-23、batch=backfill-1223）；总索引批次表单列 backfill-1223 行。
