# 运行日志 · backfill-1231（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-31_all.jsonl`（2026-12-30 公告 RSS 全量 686 条，其中 `replace` 类 284 条）；`scripts/triage_1231.py` 对未入馆 replace 旧稿做 XR 摘要筛选，`old_replace_1231.json` 命中 **42 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-30，非当日新提交**；RSS `published` 全为 2026-12-30（replacement 公告日），真实首发月按 arXiv id 前缀推定（2024-12, 2026-04, 2026-05, 2026-06, 2026-08, 2026-09, 2026-11）；本批单独编号 `backfill-1231`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1231.py` 串行抓取：backfill 12 篇证据 FULL 12 / PARTIAL 0；字符范围 51,260–147,625 字符；manifest 2,531 → 2,586 条断言通过。

## 3. 评分
- 分组首评 + 主会话按标准权重与 `grade_caliber` 重算：**S 0 / A 9 / B 2 / C 1**，均值 3.674、最高 **4.45**（2611.22385）。
- 达 4.20 线 1 篇（2611.22385 4.45），按口径记 A 并带 `grade_note`；主会话对本批 OVERRIDE 明细见 `data/calib_1231.json`。
- L1 分布：空间感知与建图定位 2 / 生成与世界模型 2 / 感知与认知 2 / 器件触觉与系统 2 / 化身与人体 1 / 评测与数据 1 / 三维表征与渲染 1 / 人机交互与界面 1。DGV-DLIVO（2611.22385，4.45）达 S 分数线，按 backfill 口径最高记 A 并带 grade_note；C 级 1 篇（2412.16321 XR for All 2.97）仅入馆不出笔记。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.20 vs 均分 4.579，margin -0.379、blockbuster=false）。
- 与主批 43 篇无 id 重叠（交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1231.md`）、独立 MOC（`papers/MOC/MOC-backfill-1231.md`）。
- 门①：单独 `scan_gate1` 最大 Jaccard **0.357** < 0.62 PASS（watch 0 对）。

## 5. 产物
- daily `papers/daily/backfill-1231/7dim-table.md`；原子笔记 11 篇（C 级 1 篇仅入馆不出笔记）；registry 追加 12 条（date=2026-12-31、batch=backfill-1231）；总索引批次表单列 backfill-1231 行，`BACKFILL_RUN_DATE` 登记 `2026-12-31`。
