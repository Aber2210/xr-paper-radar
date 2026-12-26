# 运行日志 · 2026-12-23（2026-12-22 周二公告批次）

## 1. 对账（先于拉取）
- `scripts/audit_listing_1223.py`（`PREV_DAY=2026-12-21`、`NEW_DAYS=[12-22, 12-23]`，7 分类 `show=500` + `declared≠got` 自动补页）：7/7 分类 exit 0，最新公告日**全部为 2026-12-22**；12-23 组尚未释放（`declared=None / got=0`）。
- 12-22（周二）单日公告组 **1,358 槽位 / 1,120 篇唯一**：cs.CV 477 / cs.GR 16 / cs.HC 76 / cs.MM 5 / cs.RO 196 / cs.AI 561 / eess.IV 27，逐分类 `declared=got`。cs.AI 12-22 大组 561 条占满首页，上一组 12-21（268 条）整体落至 `skip=500` 页；`scripts/audit_csai_p2_1223.py` 补采 skip=500 页（页头 `Tue, 22 Dec 2026 (continued, showing last 61 of 561 entries)` + `Mon, 21 Dec 2026 (showing 268 of 268 entries)`）合并 268/268 并回写 `audit_1223_days.json`。
- 上一公告组（12-21）复核：`scripts/check_prev1221_1223.py`，未入馆 **455** 篇全部落入上批处置集合、摘要覆盖 **1.0000**、KW 命中 37 篇全在处置集合 → **0 漏网、无 backfill 漏网**。

## 2. 数据源与采集
- `scripts/probe_1223.py`：export.arxiv.org / arxiv.org API 双主机 **200 / 200**；RSS cs.CV **200**（689 items，lastBuild Tue, 22 Dec 2026 10:26:17 +0000，skipDays Sunday/Saturday）；API 提交前沿 `2026-12-21T18:59:59Z`；abs 抽检 **200** 含 Abstract。
- `scripts/fetch_rss.py --out data/raw/2026-12-23_all.jsonl --no-filter`：**1,706** 条（cs.AI 677 / cs.CV 672 / cs.RO 222 / cs.HC 96 / cs.GR 21 / eess.IV 14 / cs.MM 4），`published` 全为 **2026-12-22T00:00:00Z**（new 814 / replace 586 / cross 306）。
- listing 1120 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 甄别直接使用 RSS 摘要，免 API `id_list`；`fetch_rss.py --out data/raw/2026-12-23.jsonl`（KW 过滤）另存 154 条供对账。

## 3. 甄别
- `scripts/triage_1223.py`：listing 2026-12-22 组 1120 篇唯一；有 RSS 摘要 1120/1120 覆盖率 1.0000；库内既有 **0** 篇。
- 摘要级 KW 命中 **109** + 标题级扩展词补扫新增 **54** + COOCC 共现规则新增 **25** = XR 池 **188**（`xr_pool_1223.json`）；COOCC 负向/无锚点挡下 **30** 篇（`coocc_dropped_1223.json`）；`old_replace_1223.json` **62** 篇（replace 旧稿 XR 命中，供 backfill 筛选）；`nonxr_1223.json` **932** 篇（残差复核池）。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1223`，扫描 **932** 条（verdicts 932），疑似漏检 **26 条（2.79%）**、采纳 **26 条**（生成与世界模型 8 / 三维表征与渲染 2 / 化身与人体 5 / 空间感知与建图定位 5 / 感知与认知 2 / 评测与数据 3 / 器件触觉与系统 1），只报警不入库。
- 人工定稿 `scripts/keep_1223.py`：池 188 + 残差采纳 26 = 214 篇待定 → **keep 95 / drop 119**；剔除分组：机器人操作/具身策略/导航/控制与硬件 56 / LLM/agent/VLM 分析/时间序列/经济学等其他非视觉 20 / 泛 CV / 2D 视觉 / 视频生成 / 工业检测 / 其他 19 / 遥感/自驾/雷达/无人机/低空感知 12 / 医学/生物/显微/流体/材料/物理等专业领域 12，未归组 0。主批 **95** 篇 = 主池 69 + 残差采纳 26。
- 召回来源（主批）：KW 53 / RESIDUAL_ADOPT 26 / TITLE_EXTRA 10 / KW_COOCC 6；公告类型 new 87 / cross 8（backfill 的 8 篇 replace 单列）。
- backfill-1223 筛选：从 62 篇 replace 旧稿 XR 命中中筛出 **8** 篇（`backfill_pool_1223.json`，首发月 2025-09、2025-11、2026-03、2026-04、2026-06、2026-09、2026-10）。

## 4. 全文抓取
- `scripts/fetch_1223.py` → `fetch_fulltext.py --ids <103>` 串行（主池 95 + backfill 8）：manifest **2162 → 2265** 条（+103）。
- 主批 95 + backfill 8 = **103 篇**：**L0/FULL 101 + L1/PARTIAL 2**（PARTIAL 为 2612.31930 GaussianTryOn 4,677 字符、2612.35197 View4D 4,651 字符，ar5iv 仅摘要级）；字符范围 4,651–346,991；断言 `MISSING == []`、`非 FULL/PARTIAL: []`、`SHORT(<8000)` 列出上述 2 篇通过，末行 `manifest 2162 → 2265 条，断言通过`；无 O-15 告警。
- 摘录器 `scripts/make_excerpt_1223.py` 产出 `data/excerpt_1223/g00..g04.txt`（5 组 21/21/21/20/20 篇）；`[numbers]` 段无过短条目。

## 5. 评分与三关
- 5 组分组评分（g00–g04，各 21/21/21/20/20 篇）× 主会话按标准权重重算：主批 95 篇 **S 0 / A 46 / B 37 / C 12**（均值 **3.505**、中位 3.55）；backfill 8 篇 **A 7 / B 1 / C 0**（均值 3.861）；全批 103 篇 A 53 / B 38 / C 12（S 0）。
- 主会话校准：五组子代理五维 5 分率 39/515 = 7.6%（历史约 7–10%，无向上漂移）；TRL 仅 2612.35215 BullsEye 5（开源仓库 github.com/bigspinai/bullseye + 开放权重 + 100% 浏览器部署）、REP 无 5 → 复核全部 40 个 5 分与 Top 笔记后 **1 篇 OVERRIDE**：2612.35454 Martel IMP/NOV 5→4（全文无量化基线对比表、仅定性展示、Atlas 扩展、未开源），4.03→3.63（B 档）。
- 门①（统一 `scripts/gate1.py::scan_gate1`，symmetric_title `title+title_zh` 口径）：最大 Jaccard **0.571**（2612.32778 vs 库内 arXiv:2611.31023）< 0.62 → **PASS**；watch 关注对 9 对（0.40–0.62），审读 9 对摘要/标题判读均为相关但不同方法（前馈 4DGS vs WildAnySplat、Prog4DGS vs Flash4DGS、VolSplat 旧稿 vs 库内 VoxelTTO、WorldState vs SceneMemBench、FunRec vs StepGauss、CodecSplat vs TV-GS、MTS-Bench vs LotusTea-Bench、HyperSense-GS vs RASplat、DF3-3DGS vs CrossPressor），**非同质重复、仅提示人工复核**；legacy 对照 0.444。
- 门② Top10 覆盖：纯值 Top10 L1 分布 空间感知与建图定位 2 / 生成与世界模型 4 / 人机交互与界面 2 / 三维表征与渲染 1 / 评测与数据 1 → 覆盖 **5 个 L1**（≥4）、任一 L1 ≤4 → **PASS**；**未触发 cap 回补**（`rescreen_ops=[]`）；全批 8 个 L1。
- 门③ today_max **4.35** vs 库内近 30 天 Top10 均分 **4.586**（窗口 [2026-11-23, 2026-12-23)、1,314 条入窗、**窗口不含本次运行追加的批** ['2026-12-23', 'backfill-1223']）→ margin **-0.236**（<0.05），`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日，0 篇 S**；达 4.20 线 5 篇全部记 A 并带 grade_note。
- 库内 Top10（进窗）：2612.26114 4.70 / 2612.12068 4.65 / 2612.23926 4.65 / 2612.14607 4.58 / 2611.32198 4.57 / 2611.36099 4.57 / 2612.10865 4.57 / 2612.22573 4.57 / 2610.27690 4.50 / 2612.05911 4.50。
- 判读：Top10 由生成与世界模型（4 篇：Experience Prompting、Atlas、BVHMesh、Caladan）、空间感知与建图定位（2 篇：DMap、GaugeLift）、人机交互与界面（2 篇：BullsEye、GazeField）、三维表征与渲染（1 篇：ORDO-GS）、评测与数据（1 篇：EgoChem）构成；最高 DMap 4.35（冻结多视主干 latent 稠密对应 + 2D 像素网格稠密 BA，ETH3D 相对位姿 AUC@1° 88.6%）与 GaugeLift 4.35（免训练 3D 定位修正两种相消误差，nuScenes mAP +0.05~0.10、DVGT-2 0.139→0.241），其次 Experience Prompting 4.25（视频世界模型对象物理上下文适应 96.7% vs 80.0%）、BullsEye 4.23（浏览器眼动 5.19M 参数、100% 部署）、Atlas 4.20（地图锚定持久空间记忆世界生成，Minecraft 重返 77% 恢复生物身份）。全批 L1：生成与世界模型 24 / 三维表征与渲染 21 / 空间感知与建图定位 17 / 化身与人体 15 / 人机交互与界面 10 / 评测与数据 9 / 感知与认知 4 / 器件触觉与系统 3。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2026-12-23.md`、`reports/XR-Backfill-Report-1223.md`；原子笔记 **91 篇**（主批 83 + backfill 8；C 级 12 篇仅入馆不出笔记：2612.31699、2612.35200、2612.33815、2612.34292、2612.31982、2612.33932、2612.35197、2612.32675、2612.33991、2612.34538、2612.32594、2612.33539）。
- `papers/MOC/MOC-2026-12-23.md` + `MOC-backfill-1223.md` + 总索引刷新（备份 `MOC-总索引.md.bak-20261223`）；`papers/daily/backfill-1223/` 两件套。
- registry **2,396 → 2,499**（+103，备份 `registry.jsonl.bak-20261223`）；daily 目录 118 → 120；notes 1,918 → 2,009；MOC 当期 59。
- 失败/降级清单：全文 2 篇 PARTIAL（2612.31930、2612.35197，ar5iv 仅摘要级）；无 MISSING、无 429、无 O-15；评分 1 篇 OVERRIDE（2612.35454 Martel）。

## 7. 已知问题与下批注意
- **非重磅日**：门③ today_max 4.35 vs 4.586（[2026-11-23, 2026-12-23)、1,314 条入窗、剔除本批）margin **−0.236**、`heavy_day_raw=false`、`blockbuster=false` → 0 篇 S；5 篇 ≥4.20（2612.35478 DMap 4.35 / 2612.32052 GaugeLift 4.35 / 2612.34022 Experience Prompting 4.25 / 2612.35215 BullsEye 4.23 / 2612.35528 Atlas 4.20）按口径记 A 并带 grade_note。库内窗口均分 4.586 与上批同值（Top10 集合未变），仍受 12-18 批 4.70（2612.26114）等高位影响；要判重磅日需 today_max ≥ base+0.05 = 4.636，本批距该线 0.286。
- **评分校准**：五组子代理五维 5 分率 7.6%（39/515，历史 7–10%），无系统性上浮；TRL 仅 BullsEye 5、REP 无 5；复核 40 个 5 分与 Top 笔记后 1 OVERRIDE（Martel 4.03→3.63 B 档）。下批继续沿用「5 分稀缺、≤10 个/组」配额提示词。
- **长批与耗时**：本批 103 篇（95+8）为近期最大批，全文抓取串行约 6 分 46 秒完成；C 级 12 篇（12.6%）偏多为定位/设计原则/短摘录文献（CalmAR 1.63、化身匿名分享 1.92 等），非筛选失误。
- 残差率 2.79%（26/932），低于上批 3.4%（14/410）且远低于 12% 阈值；未连续 3 日 >12%。
- 12-22 组（1,120 篇唯一）已全部处置（池 188 + nonxr 932 + replace 旧稿 62，其中重叠见 triage 日志）；12-23（周三）组于 12-23 08:00 北京时间释放、晚于本次 02:30 运行，下批（12-24 周四 02:30）处理 12-23 组，先复核本次 12-22 组 0 漏网。
- 硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇；本批 `器件触觉与系统` 3 篇为 2612.32577 触觉地图（3.00 B）、2612.35134 VAIC IMU 标定（3.85 A）、2612.35145 PTQ4SAM3D 量化（3.53 B），均非显示器件。
- 前端重建、发布与渠道核验由后续步骤执行（本脚本不触碰前端、不发布）。
