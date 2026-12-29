# 运行日志 · backfill-1230（旧稿 replace 再公告补录，非当日新提交）

## 1. 来源与口径
- 来源：`data/raw/2026-12-30_all.jsonl`（2026-12-29 公告 RSS 全量 1,739 条，其中 `replace` 类 787 条）；`scripts/triage_1230.py` 对未入馆 replace 旧稿做 XR 摘要筛选，`old_replace_1230.json` 命中 **98 篇**（全部未入馆）。
- 口径：**旧稿 replace 再公告，RSS 公告日 2026-12-29，非当日新提交**；RSS `published` 全为 2026-12-29（replacement 公告日），真实首发月按 arXiv id 前缀推定（2609.38123 2026-09、2605.23889 2026-05、2610.39585 2026-10、2407.13337 2024-07、2610.34415 2026-10、2508.20080 2025-08、2406.00434 2024-06、2507.11971 2025-07、2509.09546 2025-09、2603.20857 2026-03、2502.09960 2025-02、2509.19073 2025-09、2410.06475 2024-10）；本批单独编号 `backfill-1230`，**不参与当日重磅日判定、永不记 S、最高记 A**。

## 2. 全文抓取
- 与主池同批 `scripts/fetch_1230.py` 串行抓取（主池候选 77 + backfill 13 = 90 篇）：backfill 13 篇全部 **L0/FULL**（FULL 13/13），无 PARTIAL、无失败；字符范围 26,691–160,598 字符；manifest 2,441 → 2,531 条断言通过。

## 3. 评分
- 5 组分组首评按同一权重（IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07）与 `grade_caliber` 重算：**S 0 / A 5 / B 6 / C 2**，均值 3.432、最高 **4.20**（2609.38123 HelixWorld，按口径记 A）。
- 达 4.20 线 1 篇（2609.38123 4.20），按口径记 A 并带 `grade_note`；主会话对本批无额外 OVERRIDE（2609.38123 NOV 5 / PER 5 有联合空间声学 50.25/54.77 vs EchoWM 18.00/39.40 与盲测 212/190 份支撑，复核维持）。
- L1 分布：三维表征与渲染 5 / 空间感知与建图定位 2 / 器件触觉与系统 2 / 生成与世界模型 1 / 化身与人体 1 / 人机交互与界面 1 / 评测与数据 1；2502.09960 版本差异说明：RSS `replace` 摘要（AlloTele）与抓取 HTML v2 正文（全局-局部遥操作接口）标题/主题不一致，评分与笔记按证据完整的 v2 正文给出并已声明。

## 4. 三关与 main 关系
- 门③ **不适用**：backfill 分数不计入当日 `today_max`（主批 today_max 4.22 vs 均分 4.579，margin -0.359、heavy_day_raw=false、blockbuster=false → 主批 0 篇 S）；本批最高 4.20 与主批最高 4.22 接近，但按 backfill 口径不参与重磅日判定、最高记 A。即便违规把 4.20 计入 today_max，4.20 < base+0.05=4.629，blockbuster 仍为 false。
- 与主批 76 篇无 id 重叠（`cand_1230.json` 与 `backfill_pool_1230.json` 交集 0）；独立成表、独立报告（`reports/XR-Backfill-Report-1230.md`）、独立 MOC（`papers/MOC/MOC-backfill-1230.md`）。
- 门①：单独跑 `scan_gate1` 最大 Jaccard **0.500**（2609.38123 HelixWorld ↔ 库内 arXiv:2609.20034 Astronex-World 1.0，watch 1 对：音视联合世界模型 vs 视觉世界模型基础，非同质重复）< 0.62 → PASS；逐篇核验均未入库（`old_replace_1230.json` 全部 `in_registry=False`）。

## 5. 产物
- daily `papers/daily/backfill-1230/7dim-table.md`；原子笔记 11 篇（batch=`backfill-1230`、announce_type=`replace`、date=`2026-12-30`；C 级 2 篇 2509.19073 / 2410.06475 仅入馆不出笔记）；registry 追加 13 条（date=2026-12-30、batch=backfill-1230）；总索引批次表单列 backfill-1230 行。
