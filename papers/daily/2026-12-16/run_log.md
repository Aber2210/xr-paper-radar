# 运行日志 · 2026-12-16（2026-12-15 周二公告批次）

## 1. 对账（先于拉取）
- `scripts/audit_listing_1216.py`（`PREV_DAY=2026-12-14`、`NEW_DAYS=[12-15, 12-16]`，7 分类 `show=500` + `declared≠got` 自动补页）：7/7 分类 exit 0，最新公告日**全部为 2026-12-15**。
- 12-15 单日公告组 **1,168 槽位 / 1,001 篇唯一**：cs.CV 419 / cs.GR 18 / cs.HC 50 / cs.MM 17 / cs.RO 190 / cs.AI 453 / eess.IV 21，逐分类 `declared=got`（12-14 组复采补页：cs.CV 167/167、cs.AI 268/268；12-16 组 `declared=None / got=0` 尚未释放）。
- 上一公告组（12-14）复核：`scripts/check_prev1215_1216.py`，复采 593 槽位 / 490 唯一，未入馆 **451 = 490 − 39** 全部落入上批处置集合、摘要覆盖 **1.0000**、KW 命中 24 篇全在处置集合 → **0 漏网、无 backfill**。

## 2. 数据源与采集
- `scripts/probe_1216.py`：export.arxiv.org / arxiv.org API 双主机 **200 / 200**；RSS cs.CV **200**（610 items，lastBuild Tue, 15 Dec 2026 09:11:03 +0000，skipDays 含周六/周日）；API 提交前沿 `2026-12-14T18:59:05Z`；abs 抽检 **200** 含 Abstract。
- `scripts/fetch_rss.py --out data/raw/2026-12-16.jsonl --no-filter`：**1,522** 条（cs.AI 599 / cs.CV 597 / cs.RO 212 / cs.HC 71 / cs.GR 23 / eess.IV 11 / cs.MM 9），`published` 全为 **2026-12-15**（new 732 / replace 521 / cross 269）。
- listing 1001 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 甄别直接使用 RSS 摘要，免 API `id_list`。

## 3. 甄别
- `scripts/triage_1216.py`：listing 2026-12-15 组 1001 篇唯一；有 RSS 摘要 1001/1001 覆盖率 1.0000；库内既有 cross 再公告 **0** 篇。
- 摘要级 KW 命中 **93** + 标题级扩展词补扫新增 **42** + COOCC 共现规则新增 **29** = 候选池 **164**（`xr_pool_1216.json`）；COOCC 负向/无锚点挡下 **30** 篇（`coocc_dropped_1216.json`）；`old_replace_1216.json` **50** 篇（replace 旧稿 XR 命中，供 backfill 筛选）；`nonxr_1216.json` **837** 篇（残差复核池）。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1216`，扫描 **837** 条（verdicts 837），疑似漏检 **23 条（2.75%）**、采纳 **23 条**（化身与人体 5 / 空间感知与建图定位 4 / 评测与数据 3 / 生成与世界模型 6 / 三维表征与渲染 5），只报警不入库。
- 人工定稿 `scripts/keep_1216.py`：池 164 → **keep 58 / drop 106**；剔除分组：机器人操作/具身策略/遥操作/人形 45 / 泛 CV / 图像处理 / 2D 其他 23 / 遥感测绘/无人机/自驾/工业检测 19 / LLM/安全/网络/系统/其他 12 / 医学/生物医学 7，未归组 0。58 + 残差采纳 23 = 主批 **81** 篇。
- 召回来源（主批）：KW 40 / RESIDUAL_ADOPT 23 / TITLE_EXTRA 10 / KW_COOCC 8；公告类型 new 71 / cross 10（backfill 的 9 篇 replace 单列）。
- backfill-1216 筛选：从 50 篇 replace 旧稿 XR 命中中筛出 **9** 篇（`backfill_pool_1216.json`，首发月 2024-10、2025-12、2026-03、2026-06、2026-07、2026-08、2026-10）。

## 4. 全文抓取
- `scripts/fetch_1216.py` → `fetch_fulltext.py --ids <67>` 串行（主池 58 + backfill 9）：manifest **1845 → 1912** 条（+67），全部 L0/FULL。
- `scripts/fetch_residual_1216.py` 补抓残差采纳 23 篇：manifest **1912 → 1935** 条（+23），全部 L0/FULL。
- 主批 81 + backfill 9 = **90 篇全部 L0/FULL**（无 PARTIAL、无失败、无限流/429）；抓后断言 `MISSING == []`、`非 FULL/PARTIAL: []`、`SHORT(<8000): []` 通过，**O-15 守卫断言通过、未复发**。
- 摘录器 `scripts/make_excerpt_1216.py` 产出 `data/excerpt_1216/g00..g05.txt`（6 组 15/15/15/15/15/15 篇）；`[numbers]` 段过短 0 篇。

## 5. 评分与三关
- 6 组分组评分（g00–g05）× 主会话按标准权重重算：主批 81 篇 **S 0 / A 51 / B 16 / C 14**（均值 **3.617**、中位 3.80）；backfill 9 篇 **A 8 / B 1**（均值 3.850）；全批 90 篇 S 0 / A 59 / B 17 / C 14。
- 门①（统一 `scripts/gate1.py::scan_gate1`，symmetric_title `title+title_zh` 口径）：最大 Jaccard **0.545**（2612.20864 vs 库内 arXiv:2612.07365）< 0.62 → **PASS**；watch 关注对 2 对（2612.20864↔arXiv:2612.07365 0.545、2612.21014↔arXiv:2607.05376 0.462），逐对判读均非同质重复、仅提示人工复核；legacy 对照 0.462。
- 门② Top10 覆盖：纯值 Top10 L1 分布 三维表征与渲染 3 / 空间感知与建图定位 5 / 生成与世界模型 1 / 化身与人体 1 → 空间感知与建图定位 5 篇超 cap 4 → 触发一次 cap 回补（drop 2612.19983 AnyGSLoc 4.15 / add 2612.20218 EgoShift 4.07）；定稿覆盖 **5 个 L1**（三维表征与渲染 3 / 空间感知与建图定位 4 / 生成与世界模型 1 / 化身与人体 1 / 感知与认知 1），任一 L1 ≤4 → **PASS**；全批 8 个 L1。
- 门③ today_max **4.57** vs 库内近 30 天 Top10 均分 **4.530**（窗口 [2026-11-16, 2026-12-16)、1,144 条入窗、按 batch 剔除本批 ['2026-12-16', 'backfill-1216']）→ margin **+0.040**，`heavy_day_raw=true`、`blockbuster=false`、`s_awarded=false` → **非重磅日，全批无 S**；7 篇 ≥4.20（2612.22573 4.57 / 2612.22760 4.50 / 2612.20963 4.35 / 2612.20355 4.30 / 2612.19402 4.23 / 2612.22925 4.23 / 2612.20533 4.20）按 `grade_caliber` 记 A 并写入 `grade_note`。
- 库内 Top10（进窗）：2612.12068 4.65 / 2612.14607 4.58 / 2611.32198 4.57 / 2611.36099 4.57 / 2612.10865 4.57 / 2610.27690 4.50 / 2612.05911 4.50 / 2612.14392 4.50 / 2611.21143 4.43 / 2611.26625 4.43。
- 判读：本批 A 占 63.0%（51/81），最高 4.57 仅高于均分 0.040，属「险过」非重磅日；硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2026-12-16.md`、`reports/XR-Backfill-Report-1216.md`；原子笔记 **76 篇**（主批 67 + backfill 9；C 级 14 篇仅入馆）。
- `papers/MOC/MOC-2026-12-16.md` + `MOC-backfill-1216.md` + 总索引刷新（备份 `MOC-总索引.md.bak-20261216`）；`papers/daily/backfill-1216/` 两件套。
- registry **2,079 → 2,169**（+90，备份 `registry.jsonl.bak-20261216`）；daily 目录 106 → 108；notes 1,632 → 1,708。
- 失败/降级清单：**无**抓取失败、无限流、无 429、无 PARTIAL。

## 7. 已知问题与下批注意
- **门③ 险过**：`today_max=4.57` 高于均分 4.530，`heavy_day_raw=true`，但 `margin=+0.040 < 0.05` → `blockbuster=false`、`s_awarded=false`；7 篇达 4.20 线仅记 A†，**不得称 S**。
- 残差率 2.75%（23/837），高于 12-15 批 2.2%（9/417），仍在 12% 阈值内；残差采纳 23 篇占主批 28.4%，提示词表覆盖仍有缺口。
- 12-16 组 02:30 尚未释放（早于 08:00 北京时间），下批处理 12-16 组；上一公告组 12-14 复采 451 篇未入馆全部已处置 → 0 漏网。
- **发布核验（主会话回填）**：`build_frontend.py` verified 2169/1708/108 + `BATCH_LABELS` 补 2026-12-16 / backfill-1216；内联 script `node --check` OK；`smoke_hub.mjs` 端口 9621 **PASS**（DATA=DISK、lastThree 含 12-16、零页面异常）；`check_release.py` **PASS**（28 批）。
- 渠道②（GitHub Pages）：commit `ff9b23d` → 增量 162 blob（未变 4,203、删除 0）→ main `02088d6a` → deploy run `49623064170` success → 线上 206 / 10,893,592 bytes / DATA 2169-1708-108 / 12-16 卡 81；CI 构建改写 `meta.generated`，归一化后 md5 `32969f59…` 与本地判等。
- 渠道③（资料库 Page）：复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 200、产物 10,895,596 bytes（平台注入 +2,004）、DATA 段 6,629,033 相同且 JSON 判等 True。
- 后续文档推送（`c66ac03` → `6d759f40` run `49623854289`、`502e7193` run `49624189170`）均 success，页面内容不变。
