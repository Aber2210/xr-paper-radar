# 运行日志 · backfill-0102（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2027-01-02_all.jsonl`（2027-01-01 公告 RSS 全量 650 条，其中 `replace` 类 278 条）；`scripts/triage_0102.py` 对未入馆 replace 旧稿做 XR 摘要筛选，`old_replace_0102.json` 命中 **31 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2027-01-01，非当日新提交**；RSS `published` 全为 2027-01-01（replacement 公告日），真实首发月按 arXiv id 前缀推定（2023-01, 2025-12, 2026-04, 2026-07, 2026-09, 2026-12）；本批单独编号 `backfill-0102`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_0102.py` 串行抓取：backfill 6 篇证据 FULL 6 / PARTIAL 0；字符范围 46,267–89,096 字符；manifest 2,653 → 2,700 条断言通过。

## 3. 评分
- 分组首评 + 主会话按标准权重与 `grade_caliber` 重算：**S 0 / A 1 / B 5 / C 0**，均值 3.412、最高 **3.77**（2609.23797）。
- 达 4.20 线 0 篇（无），按口径记 A 并带 `grade_note`；主会话对本批 OVERRIDE 明细见 `data/calib_0102.json`。
- L1 分布：三维表征与渲染 3 / 化身与人体 2 / 器件触觉与系统 1。本批 backfill-0102 的 6 篇旧稿全部达 B 及以上（A1/B5/C0，无 C 级），首发月份按 id 前缀横跨 2023-01 至 2026-12；最高 MoSAT 为 3.77（未达 S_MIN，全批 grade_note 0 条），6 篇全部 L0/FULL 全文证据

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.15 vs 均分 4.572，margin -0.422、blockbuster=false）。
- 与主批 41 篇无 id 重叠（交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-0102.md`）、独立 MOC（`papers/MOC/MOC-backfill-0102.md`）。
- 门①：单独 `scan_gate1` 最大 Jaccard **0.300** < 0.62 PASS（watch 0 对）。

## 5. 产物
- daily `papers/daily/backfill-0102/7dim-table.md`；原子笔记 6 篇（C 级 0 篇仅入馆不出笔记）；registry 追加 6 条（date=2027-01-02、batch=backfill-0102）；总索引批次表单列 backfill-0102 行，`BACKFILL_RUN_DATE` 登记 `2027-01-02`。
