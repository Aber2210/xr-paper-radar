# 运行日志 · 2026-12-17（2026-12-16 周三公告批次）

## 1. 对账（先于拉取）
- `scripts/audit_listing_1217.py`（`PREV_DAY=2026-12-15`、`NEW_DAYS=[12-16, 12-17]`，7 分类 `show=500` + `declared≠got` 自动补页）：7/7 分类 exit 0，最新公告日**全部为 2026-12-16**。
- 12-16 单日公告组 **710 槽位 / 588 篇唯一**：cs.CV 234 / cs.GR 10 / cs.HC 35 / cs.MM 11 / cs.RO 110 / cs.AI 298 / eess.IV 12，逐分类 `declared=got`（12-15 组复采补页：cs.CV 419/419、cs.AI 453/453；12-17 组 `declared=None / got=0` 尚未释放）。
- 上一公告组（12-15）复核：`scripts/check_prev1216_1217.py`，未入馆 **920 = 1,001 − 81** 全部落入上批处置集合、摘要覆盖 **1.0000**、KW 命中 86 篇全在处置集合 → **0 漏网、无 backfill**。

## 2. 数据源与采集
- `scripts/probe_1217.py`：export.arxiv.org / arxiv.org API 双主机 **200 / 200**；RSS cs.CV **200**（333 items，lastBuild Wed, 16 Dec 2026 05:32:12 +0000，skipDays 含周六/周日）；API 提交前沿 `2026-12-15T18:59:39Z`；abs 抽检 **200** 含 Abstract。
- `scripts/fetch_rss.py --out data/raw/2026-12-17_all.jsonl --no-filter`：**859** 条（cs.AI 356 / cs.CV 318 / cs.RO 109 / cs.HC 49 / cs.GR 14 / cs.MM 10 / eess.IV 3），`published` 全为 **2026-12-16T00:00:00Z**（new 412 / replace 271 / cross 176）。
- listing 588 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 甄别直接使用 RSS 摘要，免 API `id_list`。

## 3. 甄别
- `scripts/triage_1217.py`：listing 2026-12-16 组 588 篇唯一；有 RSS 摘要 588/588 覆盖率 1.0000；库内既有 cross 再公告 **1** 篇（2612.22282 CamTrace）。
- 摘要级 KW 命中 **59** + 标题级扩展词补扫新增 **27** + COOCC 共现规则新增 **13** = 候选池 **99**（`xr_pool_1217.json`）；COOCC 负向/无锚点挡下 **12** 篇（`coocc_dropped_1217.json`）；`old_replace_1217.json` **22** 篇（replace 旧稿 XR 命中，供 backfill 筛选）；`nonxr_1217.json` **488** 篇（残差复核池）。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1217`，扫描 **488** 条（verdicts 488），疑似漏检 **15 条（3.07%）**、采纳 **15 条**（化身与人体 4 / 三维表征与渲染 2 / 感知与认知 2 / 空间感知与建图定位 3 / 生成与世界模型 4），只报警不入库。
- 人工定稿 `scripts/keep_1217.py`：池 99 + 残差采纳 15 = 114 篇待定 → **keep 50 / drop 64**；剔除分组：机器人操作/具身策略/遥操作/人形 25 / 遥感测绘/无人机/自驾/工业 12 / 泛 CV / 图像处理 / 2D 其他 11 / LLM/安全/网络/系统/其他 10 / 医学/生物医学 6，未归组 0。主批 **50** 篇 = 主池 35 + 残差采纳 15。
- 召回来源（主批）：KW 26 / RESIDUAL_ADOPT 15 / TITLE_EXTRA 6 / KW_COOCC 3；公告类型 new 46 / cross 4（backfill 的 5 篇 replace 单列）。
- backfill-1217 筛选：从 22 篇 replace 旧稿 XR 命中中筛出 **5** 篇（`backfill_pool_1217.json`，首发月 2025-08、2025-12、2026-04、2026-09、2026-11）。

## 4. 全文抓取
- `scripts/fetch_1217.py` → `fetch_fulltext.py --ids <55>` 串行（主池 50 + backfill 5）：manifest **1935 → 1990** 条（+55），全部 L0/FULL。
- 首跑在 33 篇后遇 `PermissionError: _manifest.json` 文件锁（另一进程占用），改前台重跑完成 55/55；**最终 manifest 覆盖 55/55、无缺失**。
- 主批 50 + backfill 5 = **55 篇全部 L0/FULL**（无 PARTIAL、无失败、无限流/429）；字符范围 31,088–603,383；抓后断言 `MISSING == []`、`非 FULL/PARTIAL: []`、`SHORT(<8000): []` 通过。
- 摘录器 `scripts/make_excerpt_1217.py` 产出 `data/excerpt_1217/g00..g03.txt`（4 组 14/14/14/13 篇）；`[numbers]` 段过短 0 篇。

## 5. 评分与三关
- 4 组分组评分（g00–g03）× 主会话按标准权重重算：主批 50 篇 **S 2 / A 33 / B 9 / C 6**（均值 **3.624**、中位 3.77）；backfill 5 篇 **A 5 / B 0**（均值 3.722）；全批 55 篇 S 2 / A 38 / B 9 / C 6。
- 门①（统一 `scripts/gate1.py::scan_gate1`，symmetric_title `title+title_zh` 口径）：最大 Jaccard **0.545**（2612.23577 vs 库内 arXiv:2611.35287）< 0.62 → **PASS**；watch 关注对 4 对（2612.23577↔arXiv:2611.35287 0.545、2612.23870↔arXiv:2606.18588 0.533、2612.23668↔arXiv:2605.30215 0.400、2609.40222↔arXiv:2610.22311 0.400），逐对审阅摘要判读均非同质重复、仅提示人工复核；legacy 对照 0.571。
- 门② Top10 覆盖：纯值 Top10 L1 分布 空间感知与建图定位 1 / 三维表征与渲染 3 / 生成与世界模型 3 / 化身与人体 3 → 覆盖 **4 个 L1**（≥4）、任一 L1 ≤4 → **PASS**；**未触发 cap 回补**（`rescreen_ops=[]`）；全批 8 个 L1。
- 门③ today_max **4.65** vs 库内近 30 天 Top10 均分 **4.551**（窗口 [2026-11-17, 2026-12-17)、1,234 条入窗、按 batch 剔除本批 ['2026-12-17', 'backfill-1217']）→ margin **+0.099**（≥0.05），`heavy_day_raw=true`、`blockbuster=true`、`s_awarded=true` → **重磅日，授予 S 2 篇**（2612.23926 4.65 / 2612.24861 4.27）；无「达 4.20 未授 S」条目。
- 库内 Top10（进窗）：2612.12068 4.65 / 2612.14607 4.58 / 2611.32198 4.57 / 2611.36099 4.57 / 2612.10865 4.57 / 2612.22573 4.57 / 2610.27690 4.50 / 2612.05911 4.50 / 2612.14392 4.50 / 2612.22760 4.50。
- 判读：本批 S 2 篇（4.65、4.27）、A 占 70.0%（35/50），均值 3.624；硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇，器件触觉 2 篇均为 B/C 级。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2026-12-17.md`、`reports/XR-Backfill-Report-1217.md`；原子笔记 **49 篇**（主批 44 + backfill 5；C 级 6 篇仅入馆）。
- `papers/MOC/MOC-2026-12-17.md` + `MOC-backfill-1217.md` + 总索引刷新（备份 `MOC-总索引.md.bak-20261217`）；`papers/daily/backfill-1217/` 两件套。
- registry **2,169 → 2,224**（+55，备份 `registry.jsonl.bak-20261217`）；daily 目录 108 → 110；notes 1,708 → 1,757。
- 失败/降级清单：**无**抓取失败（首跑 manifest 文件锁已由重跑闭环）、无限流、无 429、无 PARTIAL。

## 7. 已知问题与下批注意
- **重磅日**：门③ today_max 4.65 vs 4.551（margin +0.099 ≥ 0.05）、`heavy_day_raw=true` → `blockbuster=true`、`s_awarded=true` → 授 S 2 篇（2612.23926 CROSS 2 4.65、2612.24861 JODY 4.27）。4.65 与库内窗口最高（2612.12068，12-10）并列，非「纪录」，但 Top10 均分被 4.65/4.27 两篇拉升至 4.551 基准之上。
- 残差率 3.07%（15/488），高于 12-16 批 2.75%（23/837）；采纳 15 篇占主批 30.0%（其中 2612.23863 HMR-GPT 4.07 进入 Top10）。
- 12-17 组 02:30 尚未释放（早于 08:00 北京时间），下批处理 12-17 组；本组 12-16 复采 710 槽位 / 588 唯一，主批取走 50 篇、余 538 篇待下批对账复核（12-15 组对账已判 0 漏网）。
- **发布与前端核验（主会话回填）**：`build_frontend.py` verified **2224/1757/110** + `BATCH_LABELS` 补 `2026-12-17` / `backfill-1217`；内联 JS 块 `node --check` PASS；`smoke_hub.mjs` **PASS**（DATA=DISK、lastThree 含 12-17、40 卡、排序/隐藏/弹层全 true、`PAGE_ERRORS: none`）；`check_release.py` **PASS**（G1 2224/1757/110、G2/G3/G5/G6 PASS，记账 29 批）；unittest 38 例 OK；`check_rules` / `health` PASS。
- **渠道②**：commit `c205261` → 增量 124 blob（未变 4,366、删除 0）→ main **`d483714c`** → Deploy Pages run `49881300122` success、CI `49881299784` success → 线上 **206 / 11,105,225 bytes**、DATA 2224/1757/110、12-17 卡 50 篇（avg 3.624 / max 4.65）与 backfill-1217 卡 5 篇（avg 3.722 / max 3.95）、归一化 md5 `48a83e34…` 判等。
- **文档回填推送**：commit `4b1569b`（STATUS/报告/run_log 回填）→ 增量 10 blob → main **`dc20f9f9`** → CI `49882520932` success、Deploy Pages `49882520923` success（`web/xr-paper-hub.html` 未入库，页面内容不变，`DATA` 仍 2224/1757/110）。
- **渠道③**：node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 200、产物 11,107,229 bytes（+2,004 注入）、DATA 段 6,761,307 相同且 JSON 判等 True、三计数一致。
