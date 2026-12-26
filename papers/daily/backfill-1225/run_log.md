# 运行日志 · backfill-1225（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-25_all.jsonl`（2026-12-24 公告 RSS 全量 840 条，其中 `replace` 类 349 条）；`scripts/triage_1225.py` 对 replace 旧稿做 XR 摘要筛选，`old_replace_1225.json` 命中 **39 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-24，非当日新提交**；RSS `published` 全为 2026-12-24T00:00:00Z（replacement 公告日），真实首发月按 arXiv id 前缀推定（2412.03517 2024-12、2601.00051 2026-01、2310.08585 2023-10、2608.23984 2026-08、2606.11129 2026-06、2504.07955 2025-04、2602.12508 2026-02、2611.03520 2026-11、2507.22810 2025-07）；本批单独编号 `backfill-1225`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1225.py` 串行抓取（主池 50 + backfill 9 = 59 篇）：backfill 9 篇全部 **L0/FULL**，无 PARTIAL、无失败；字符范围 50,261–123,539。

## 3. 评分
- 4 组分组评分（g00–g03，15/15/15/14 篇）按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A 4 / B 4 / C 1**，均值 3.494、最高 **3.92**（2412.03517，按口径记 A）。
- 达 4.20 线 0 篇：本批无达线论文；未达线 9 篇（最低 2.73 2507.22810）。
- L1 分布：生成与世界模型 2 / 评测与数据 2 / 器件触觉与系统 2 / 三维表征与渲染 1 / 空间感知与建图定位 1 / 人机交互与界面 1；主会话未对本批做额外 OVERRIDE（9 篇均在组内配额内，均分 3.494）。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.47 vs 均分 4.586，margin -0.116、heavy_day_raw=false、blockbuster=false → 主批 0 篇 S）；本批最高 3.92 低于主批最高 4.47，按 backfill 口径不参与重磅日判定、最高记 A。
- 与主批 50 篇无 id 重叠（`cand_1225.json` 与 `backfill_pool_1225.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1225.md`）、独立 MOC（`papers/MOC/MOC-backfill-1225.md`）。
- 门①：本批 9 篇无 watch 对（唯一 watch 对落在主批 2612.38762 ↔ 库内 arXiv:2612.28172）；逐篇核验均未入库（`old_replace_1225.json` 全部 `in_registry=False`）。

## 5. 产物
- daily `papers/daily/backfill-1225/7dim-table.md`；原子笔记 8 篇（batch=`backfill-1225`、announce_type=`replace`、date=`2026-12-25`；C 级 1 篇 2507.22810 仅入馆不出笔记）；registry 追加 9 条（date=2026-12-25、batch=backfill-1225）；总索引批次表单列 backfill-1225 行。
