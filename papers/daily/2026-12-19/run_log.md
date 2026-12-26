# 运行日志 · 2026-12-19（2026-12-18 周五公告批次）

## 1. 对账（先于拉取）
- `scripts/audit_listing_1219.py`（`PREV_DAY=2026-12-17`、`NEW_DAYS=[12-18, 12-19]`，7 分类 `show=500` + `declared≠got` 自动补页）：7/7 分类 exit 0，最新公告日**全部为 2026-12-18**。
- 12-18 单日公告组 **727 槽位 / 604 篇唯一**：cs.CV 222 / cs.GR 14 / cs.HC 33 / cs.MM 10 / cs.RO 107 / cs.AI 326 / eess.IV 15，逐分类 `declared=got`（cs.AI 326 含 skip=500 补页合并；12-19 组 `declared=None / got=0` 尚未释放）。
- 上一公告组（12-17）复核：`scripts/check_prev1218_1219.py`，未入馆 **447** 篇全部落入上批处置集合、摘要覆盖 **1.0000**、KW 命中 40 篇全在处置集合 → **0 漏网、无 backfill 漏网**。

## 2. 数据源与采集
- `scripts/probe_1218.py` 同口径探针 `probe_1219.py`：export.arxiv.org / arxiv.org API 双主机 **200 / 200**；RSS cs.CV **200**（321 items，lastBuild Fri, 18 Dec 2026 05:50:10 +0000，skipDays 含周六/周日）；API 提交前沿 `2026-12-17T18:59:59Z`；abs 抽检 **200** 含 Abstract。
- `scripts/fetch_rss.py --out data/raw/2026-12-19_all.jsonl --no-filter`：**868** 条（cs.AI 366 / cs.CV 310 / cs.RO 119 / cs.HC 40 / cs.GR 16 / eess.IV 12 / cs.MM 5），`published` 全为 **2026-12-18T00:00:00Z**（new 392 / replace 264 / cross 212），去重后 868 条。
- listing 604 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 甄别直接使用 RSS 摘要，免 API `id_list`。

## 3. 甄别
- `scripts/triage_1219.py`：listing 2026-12-18 组 604 篇唯一；有 RSS 摘要 604/604 覆盖率 1.0000；库内既有 cross 再公告 **0** 篇。
- 摘要级 KW 命中 **51** + 标题级扩展词补扫新增 **21** + COOCC 共现规则新增 **22** = XR 池 **94**（`xr_pool_1219.json`）；COOCC 负向/无锚点挡下 **20** 篇（`coocc_dropped_1219.json`）；`old_replace_1219.json` **22** 篇（replace 旧稿 XR 命中，供 backfill 筛选）；`nonxr_1219.json` **510** 篇（残差复核池）。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1219`，扫描 **510** 条（verdicts 510），疑似漏检 **12 条（2.4%）**、采纳 **12 条**（三维表征与渲染 3 / 生成与世界模型 5 / 空间感知与建图定位 1 / 评测与数据 1 / 化身与人体 2），只报警不入库。
- 人工定稿 `scripts/keep_1219.py`：池 94 + 残差采纳 12 = 106 篇待定 → **keep 53 / drop 53**；剔除分组：机器人操作/具身策略/导航/世界模型(机器人) 18 / 遥感测绘/无人机/自驾/工业建筑 13 / LLM/安全/系统/理论/其他 9 / 医学/生物医学/健康传感 8 / 泛 CV / 视频理解与生成 / 2D 其他 5，未归组 0。主批 **53** 篇 = 主池 41 + 残差采纳 12。
- 召回来源（主批）：KW 28 / RESIDUAL_ADOPT 12 / KW_COOCC 7 / TITLE_EXTRA 6；公告类型 new 44 / cross 9（backfill 的 3 篇 replace 单列）。
- backfill-1219 筛选：从 22 篇 replace 旧稿 XR 命中中筛出 **3** 篇（`backfill_pool_1219.json`，首发月 2023-09、2026-08、2026-09）。

## 4. 全文抓取
- `scripts/fetch_1219.py` → `fetch_fulltext.py --ids <56>` 串行（主池 53 + backfill 3）：manifest **2050 → 2106** 条（+56）。
- 主批 53 + backfill 3 = **56 篇**：**L0/FULL 54 + L1/PARTIAL 2**；PARTIAL 2 篇为 2612.27394（L1/ar5iv，4,729 字符）、2612.27926（L1/ar5iv，4,401），抓取链仅取得 ar5iv 落地页 chrome，实为摘要级，`SHORT(<8000)` 即同两篇；其余 54 篇 L0/FULL（含 backfill 3 篇）。字符范围 4,401–279,990；断言 `MISSING == []`、`非 FULL/PARTIAL: []` 通过，末行 `manifest 2050 → 2106 条，断言通过`；无 O-15 告警。
- 摘录器 `scripts/make_excerpt_1219.py` 产出 `data/excerpt_1219/g00..g03.txt`（4 组 14/14/14/14 篇）；`[numbers]` 段无过短条目。

## 5. 评分与三关
- 4 组分组评分（g00–g03，各 14 篇）× 主会话按标准权重重算：主批 53 篇 **S 0 / A 35 / B 12 / C 6**（均值 **3.684**、中位 3.85）；backfill 3 篇 **A 2 / C 1**（均值 3.633）；全批 56 篇 A 37 / B 12 / C 7（S 0）。
- 主会话校准：四组子代理 5 分率 40/392 = 10.2%（与 1216/1217 的 9.9% 一致，无系统性漂移）→ 仅 1 篇 `OVERRIDE`（2612.29009 EXP/PER/TRL 2→3，依据见 `scripts/build_scored_1219.py` 注释）；PARTIAL 2 篇按摘要级保守评分。
- 门①（统一 `scripts/gate1.py::scan_gate1`，symmetric_title `title+title_zh` 口径）：最大 Jaccard **0.545**（2612.28413 vs 库内 arXiv:2610.29936）< 0.62 → **PASS**；watch 关注对 2 对（2612.28413↔arXiv:2610.29936 0.545、2612.27421↔arXiv:2612.23454 0.545），判读非同质重复、仅提示人工复核；legacy 对照 0.462。
- 门② Top10 覆盖：纯值 Top10 L1 分布 生成与世界模型 4 / 空间感知与建图定位 3 / 化身与人体 2 / 感知与认知 1 → 覆盖 **4 个 L1**（≥4）、任一 L1 ≤4 → **PASS**；**未触发 cap 回补**（`rescreen_ops=[]`）；全批 8 个 L1。
- 门③ today_max **4.40** vs 库内近 30 天 Top10 均分 **4.586**（窗口 [2026-11-19, 2026-12-19)、1,294 条入窗、**窗口不含本次运行追加的批** ['2026-12-19', 'backfill-1219']）→ margin **-0.186**（<0.05），`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日，0 篇 S**；达 4.20 线 4 篇全部记 A 并带 grade_note。
- 库内 Top10（进窗）：2612.26114 4.70 / 2612.12068 4.65 / 2612.23926 4.65 / 2612.14607 4.58 / 2611.32198 4.57 / 2611.36099 4.57 / 2612.10865 4.57 / 2612.22573 4.57 / 2610.27690 4.50 / 2612.05911 4.50。
- 判读：Top10 由生成与世界模型（4 篇）、空间感知与建图定位（3 篇）、化身与人体（2 篇）、感知与认知（1 篇）构成；Top1 为 LeShell 4.40（潜在世界模型规划 +49.3× 提速、成功率 +14.6–38.3pp）。全批 L1 以生成与世界模型 16 / 三维表征与渲染 11 / 空间感知与建图定位 9 / 评测与数据 6 为主；硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇，器件触觉与系统 2 篇（2612.28516 神经全息 3.93 A、2612.27892 心率触觉 2.85 C）。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2026-12-19.md`、`reports/XR-Backfill-Report-1219.md`；原子笔记 **49 篇**（主批 47 + backfill 2；C 级 7 篇仅入馆不出笔记：2612.27421/2612.29009/2612.27892/2612.28582/2612.27926/2612.28180 主批 + 2309.05658 backfill）。
- `papers/MOC/MOC-2026-12-19.md` + `MOC-backfill-1219.md` + 总索引刷新（备份 `MOC-总索引.md.bak-20261219`）；`papers/daily/backfill-1219/` 两件套。
- registry **2,284 → 2,340**（+56，备份 `registry.jsonl.bak-20261219`）；daily 目录 112 → 114；notes 1,815 → 1,864；MOC 当期 57。
- 失败/降级清单：全文 2 篇 PARTIAL（2612.27394、2612.27926：仅 ar5iv 落地页 chrome，按摘要级解读并披露，均记 C；无 MISSING、无 429、无 O-15）。

## 7. 已知问题与下批注意
- **非重磅日**：门③ today_max 4.40 vs 4.586（[2026-11-19, 2026-12-19)、1,294 条入窗、剔除本批）margin **−0.186**、`heavy_day_raw=false`、`blockbuster=false` → 0 篇 S；4 篇 ≥4.20（2612.27309 4.40 / 2612.28101 4.35 / 2612.28413 4.35 / 2612.28641 4.23）按口径记 A 并带 grade_note。库内窗口均分因 12-18 批 Narcissus 4.70 入窗升至 4.586。
- **评分校准**：四组子代理 5 分率 10.2%（与 1216/1217 的 9.9% 一致），仅 1 篇 OVERRIDE（2612.29009，摘录缺表格数值而全文有实验）；提示词已要求「5 分稀缺、~10% 配额」，下批继续沿用。
- **证据 PARTIAL 2 篇**（2612.27394 ar5iv 4,729、2612.27926 ar5iv 4,401）：仅落地页 chrome，按摘要级保守评分（均 C）；评分摘录的 [numbers] 对这两篇为空属预期。
- 残差率 2.4%（12/510），低于上批 4.0%（16/401）；未连续 3 日 >12%；采纳 12 篇占主批 22.6%。
- 12-19 组（周六）`skipDays` 不发布、且 02:30 早于 08:00 公告时刻；下批（12-20 周日 02:30）若 12-19 组仍未释放则走状态日，12-18 组 604 篇唯一已全部处置（池 94 + nonxr 510）。
- **发布与前端核验（主会话回填）**：`build_frontend.py` verified **2340/1864/114** + `BATCH_LABELS` 补 `2026-12-19` / `backfill-1219`；内联 JS 块 `node --check` PASS；`smoke_hub.mjs` **PASS**（DATA=DISK、lastThree 含 12-19、隐藏/弹层/排序全 true、`PAGE_ERRORS: none`）；`check_release.py` **PASS**（G1 2340/1864/114、G2/G3/G5/G6 PASS，记账 31 批）；unittest 45 例 OK；`check_rules` / `health` PASS。
- **渠道②**：commit `4a4b927` → 增量 146 blob（未变 4,675、删除 0）→ main **`478b38c5`** → Deploy Pages run `50368085846` success、CI `50368085765` success → 线上 **206 / 11,630,066 bytes**、DATA 2340/1864/114、12-19 卡 53 篇（avg 3.684 / max 4.40）、backfill-1219 卡 3 篇（avg 3.633 / max 4.35）、归一化 md5 `5de524be…` 判等。
- **渠道③**：node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 200（301→www）、产物 11,632,233 bytes（+2,167 注入）、DATA 段 7,095,075 相同且 JSON 判等 True、三计数一致。
