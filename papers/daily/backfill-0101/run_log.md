# 运行日志 · backfill-0101（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2027-01-01_all.jsonl`（2026-12-31 公告 RSS 全量 674 条，其中 `replace` 类 261 条）；`scripts/triage_0101.py` 对未入馆 replace 旧稿做 XR 摘要筛选，`old_replace_0101.json` 命中 **29 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-31，非当日新提交**；RSS `published` 全为 2026-12-31（replacement 公告日），真实首发月按 arXiv id 前缀推定（2025-05, 2025-06, 2025-08, 2025-09, 2025-11, 2026-05, 2026-08, 2026-09, 2026-12）；本批单独编号 `backfill-0101`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_0101.py` 串行抓取：backfill 10 篇证据 FULL 10 / PARTIAL 0；字符范围 43,879–288,582 字符；manifest 2,586 → 2,653 条断言通过。

## 3. 评分
- 分组首评 + 主会话按标准权重与 `grade_caliber` 重算：**S 0 / A 5 / B 5 / C 0**，均值 3.524、最高 **4.07**（2605.15141）。
- 达 4.20 线 0 篇（无），按口径记 A 并带 `grade_note`；主会话对本批 OVERRIDE 明细见 `data/calib_0101.json`。
- L1 分布：化身与人体 4 / 生成与世界模型 3 / 三维表征与渲染 2 / 评测与数据 1。本批 backfill-0101 的 10 篇旧稿全部达 B 及以上（A5/B5/C0，无 C 级），首发月份横跨 2025-05 至 2026-12；最高分 Causal Forcing++ 为 4.07（未达 S_MIN，全批 grade_note 0 条），InternW0 经 EXP 5→4 校准后 3.85

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.15 vs 均分 4.572，margin -0.422、blockbuster=false）。
- 与主批 57 篇无 id 重叠（交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-0101.md`）、独立 MOC（`papers/MOC/MOC-backfill-0101.md`）。
- 门①：单独 `scan_gate1` 最大 Jaccard **0.364** < 0.62 PASS（watch 0 对）。

## 5. 产物
- daily `papers/daily/backfill-0101/7dim-table.md`；原子笔记 10 篇（C 级 0 篇仅入馆不出笔记）；registry 追加 10 条（date=2027-01-01、batch=backfill-0101）；总索引批次表单列 backfill-0101 行，`BACKFILL_RUN_DATE` 登记 `2027-01-01`。
