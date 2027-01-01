# 运行日志 · 2027-01-02（2027-01-01 周五公告组，官方假期公告与 listing 实测差异留痕，公告日≠拉取日）

## 1. 对账（先于拉取）
- `scripts/audit_listing_0102.py`（`PREV_DAY=2026-12-31`、`NEW_DAYS=[2027-01-01, 2027-01-02]`，7 分类 `show=500` + `declared≠got` 补页守卫）：**7/7 分类 exit 0**（间隔 ≥8s，`check_audit_guard.py` PASS），最新公告日**全部为 2027-01-01**；`2027-01-02`（周六 `skipDays`）组未释放（`declared=None / got=0`）。
- 2027-01-01（周五）公告组共 **443 槽位 / 372 篇唯一**：cs.CV 141 / cs.GR 10 / cs.HC 23 / cs.MM 1 / cs.RO 100 / cs.AI 160 / eess.IV 8，逐分类 `declared=got`（单页采齐，未触发补页）。释放窗口介于上批 2027-01-01 02:30（当时最新日期头为 2026-12-31、`2027-01-01` 组 `declared=None`）与本批 2027-01-02 02:30 之间；**官方 2026-11-25 假期公告原称 2027-01-01 无公告，但实测 listing 出现该日期头组**，按 prompt「listing 日期头为权威」判 2A 真实批。RSS `published` 全为 `2027-01-01T00:00:00Z`。复采上一组 2026-12-31 为 479 槽位 / 479 条次（`prev['seen_prev_batch']` 唯一 413 篇）。
- 上一公告组（2026-12-31 日期头公告组）复核：`scripts/check_prev1231_0102.py`（`data/check_prev1231_0102.json`）：未入馆 **356** 篇全部落入上批处置集合（`xr_pool_0101` ∪ `nonxr_0101`），摘要覆盖 **1.0000**（上批 `data/raw/2027-01-01_all.jsonl`）、KW 命中 37 篇全已处置、`missed ∩ registry = ∅` → **0 漏网、无 listing 漏网型 backfill**。

## 2. 数据源与采集
- `scripts/fetch_rss.py --no-filter --out data/rss_0102.json`（并同步 `data/raw/2027-01-02_all.jsonl`）：**650** 条（`WROTE=650 OK_CATS=7/7` exit 0），`published` 全为 **2027-01-01**（new 270 / replace 278 / cross 102；分类 cs.CV 218 / cs.GR 17 / cs.HC 34 / cs.MM 1 / cs.RO 109 / cs.AI 267 / eess.IV 4）。
- listing 372 篇在 RSS 集合中覆盖率 **1.0000（372/372，缺收 0）** → 直接使用 RSS 全摘要，免 API `id_list`。拉取时刻 2027-01-02 02:30（周六），公告日 2027-01-01 ≠ 拉取日 2027-01-02，不伪装成当日新提交。

## 3. 甄别与残差复核
- `scripts/triage_0102.py`：listing 2027-01-01 组 372 篇唯一；有 RSS 摘要 372/372 覆盖率 1.0000；库内既有 **0** 篇。
- 摘要级 KW 命中 **41** + 标题级扩展词补扫新增 **9** + COOCC 共现规则新增 **11** = XR 池 **61**（`xr_pool_0102.json`）；COOCC 负向/无锚点挡下 **5** 篇；`old_replace_0102.json` **31** 篇（278 条 replace 中未入馆 XR 命中，供 backfill 筛选）；`nonxr_0102.json` **311** 篇（残差复核池；61+311=372）。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 0102`，全量通读 nonxr 全部 311 条并逐条写 `data/residual_0102/verdicts.jsonl`（verdicts None），疑似漏检 **13 条（4.18%）**、采纳 **13 条**（渲染与显示 1 / 世界模型与仿真 2 / 评估与数据集 2 / 神经渲染 1 / 重建与SLAM 3 / 内容生成 3 / 感知与认知 1），只进候选池不自动入馆；残差率远低于 12% 上报线（近批序列见日报 §5.2），无连续 3 日 >12%。
- 人工定稿（`scripts/curate_0102.py`）：主池 61 篇筛出主池入选 28 篇 / drop 33 篇（drop 归因：机器人操作/灵巧抓取/运动控制与多体机构学（非 XR 感知交互主线） 11；LLM/多模态大模型解码、GUI 坐标或对话叙事语境 6；自动驾驶/无人机/电力巡检与机载 LiDAR 测绘感知 6；医学影像分割、PET 光谱、放射阅片或胚胎手术显微分割 5；交通时空预测、光伏云图或地球化学时间序列质控等非 XR 应用 3；泛 2D 图像生成与编辑 / 非空间角色视角生成 2，闭合 28+33=61），叠加残差采纳 13 篇 → 主批候选 **41 篇**（`data/cand_0102.json`）；门①同质剔除 0 篇后 **入馆主批 41 篇 = 主池 28 + 残差采纳 13**。
- 召回来源（入馆主批）：KW 21 / RESIDUAL_ADOPT 13 / KW_COOCC 5 / TITLE_EXTRA 2；公告类型 new 32 / cross 9（backfill 的 6 篇 replace 单列）。`l2_conf` 本批全部 `manual`，low/none 新增 0 条。
- backfill-0102 筛选：从 31 篇 replace 旧稿 XR 命中中筛出 **6** 篇（`backfill_pool_0102.json`，首发月 2023-01、2025-12、2026-04、2026-07、2026-09、2026-12）。

## 4. 全文抓取与 G6
- `scripts/fetch_0102.py` → `scripts/fetch_fulltext.py` 串行 ≥3s/篇（主批候选 41 + backfill 6 = 47 篇，`--abstracts data/raw/2027-01-02_all.jsonl`）：manifest **2,653 → 2,700 条**，断言通过（无 O-15 守卫报错，未绕过、未手补 manifest）。
- 本批 47 篇覆盖 **47/47**：FULL 46 + PARTIAL 1（非 FULL：2612.50084（L1/PARTIAL，4942 字符，2.75 C））；`缺 url 字段=0`；G6 精确核验（递归排除 `.joined` 与 `_` 派生文件）manifest 与非派生 `.txt` **2,700 : 2,700** 一一对应。
- `data/fulltext/*.txt` 未删改移，未跑 `backup_fulltext.py`。
- 摘录器 `scripts/make_excerpt_0102.py 5` 产出 `data/excerpt_0102/g00..g04.txt`（共 47 篇）。

## 5. 评分与三关
- 分组首评 + 主会话按标准权重重算并校准：入馆主批 41 篇 **S 0 / A 21 / B 14 / C 6**（均值 **3.557**、中位 3.62）；backfill-0102 6 篇 **A 1 / B 5 / C 0**（均值 3.412、最高 3.77）；入馆全批 47 篇 S 0 / A 22 / B 19 / C 6。
- 主会话校准：5 组子代理首评主批五维 5 分率 **9.27%（19/205）**（含 backfill 全批 8.09% = 19/235，接近历史约 10% 基准）；主会话逐篇复核全部 16 篇含 5 分论文后施加 **6 篇 6 维全部 5→4 下调 OVERRIDE**（CATCH NOV：解析剔除包络改进非全新范式；反向动作效应 TEC、PrefixSplat TEC、ScoutNVS TEC：系统/实证完整但无理论证明；OGAM-VO PER：EuRoC 仍逊 DVI-SLAM/DROID-SLAM 未全面领先；TwinRecon PER：主几何指标 CD 降幅 16.7%–28.5% 未达 30%），定稿主批五维 5 分率 **6.34%（13/205）**、全批 5.53%（13/235）；总分一律按标准权重主会话重算，定稿保留 1 个 IMP 5（WorldRW 长程世界生成一致性）与 1 个 NOV 5（智能体集群演化模拟器源码），TRL/REP 全程 0 个 5 分。
- 门①（`scan_gate1`，symmetric `title+title_zh`）：max **0.500**（2612.49221 vs arXiv:2609.34817）< 0.62 → **PASS**；首轮 max 0.500 < 0.62 直接通过，未触发同质闭环剔除（gate1_excluded 为空）；watch 1 对（SHaRe vs ESTHER）判读为同领域近缘但技术路线不同的独立工作，保留入馆 watch 1 对：唯一 1 对 watch（0.400–0.62 区间，不触发剔除）为 SHaRe（2612.49221，0.500 vs ESTHER arXiv:2609.34817）——两者确属同一细分方向（野外自中心度量 3D 手部重建，且都强调单目下的度量尺度保持），标题词汇重合度高，如实披露任务高度近缘；但技术路线非同一工作：ESTHER 走端到端立体网络+标定伪标签管线并发布 ESTHER3D 动捕基准，SHaRe 走显式度量深度图接口（跨 StereoViT/FFS/S2M2 免重训互换后端）+双眼表面精修+稀疏双目/单目统一权重与因果时序精修器，非重复版本或换皮稿，保留入馆并在笔记「与文献库的关系」中交叉参照；legacy 对照 0.545。backfill 单独门① max 0.300 PASS。
- 门② Top10 覆盖：纯值 化身与人体 1 / 生成与世界模型 4 / 空间感知与建图定位 2 / 三维表征与渲染 2 / 评测与数据 1 → cap 回补 0 次（无需回补）→ **5 个 L1**（化身与人体 1 / 生成与世界模型 4 / 空间感知与建图定位 2 / 三维表征与渲染 2 / 评测与数据 1）PASS。主批 Top10 实数 10 篇、门槛 3.90，榜首 SHaRe 4.15，Top2 WorldRW 4.12；两篇虽接近但未达 S 分数线 4.20，主批达 S 线篇目 0 篇（grade_note 0 条）。Top10 覆盖 5 个 L1（纯值即达、cap 回补 0 次），生成与世界模型 4 席（恰达 cap 上限），三维表征与渲染、空间感知与建图定位各 2 席，化身与人体、评测与数据各 1 席；Top10 全部 L0/FULL 全文证据，其中 3 席（MatDuet、VPR 测试批次泄漏审计、演化物理模拟器）由残差复核采纳贡献。硬件显示光学器件本批 0 篇入馆（器件触觉与系统仅 backfill 1 篇空气涡环触觉告警），作为方向观察项如实记录、不强凑。
- 门③ today_max **4.15** vs 库内近 30 天 Top10 均分 **4.572**（窗口 2026-12-03 至 2027-01-02（半开）、1,403 条入窗、剔本批 ['2027-01-02', 'backfill-0102']）→ margin **-0.422**，`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日，0 篇 S**。`heavy_day` 传 `grade_caliber.assign_grade` 的值严格为 `gate3.blockbuster`（非 `heavy_day_raw`）。
- 库内 Top10（进窗）：2612.26114 4.70 / 2612.12068 4.65 / 2612.23926 4.65 / 2612.14607 4.58 / 2612.10865 4.57 / 2612.22573 4.57 / 2507.12462 4.50 / 2511.10647 4.50 / 2605.13794 4.50 / 2612.05911 4.50。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2027-01-02.md`、`reports/XR-Backfill-Report-0102.md`；原子笔记写入 **41** 篇（主批 35 + backfill 6；C 级 6 篇仅入馆不出笔记）。
- `papers/MOC/MOC-2027-01-02.md` + `MOC-backfill-0102.md` + 总索引五处维护（备份 `MOC-总索引.md.bak-20270102`，`## 二、等级总表` 未动，`statusNote` 窗口写「窗口 A 至 B（半开）」）；`papers/daily/backfill-0102/` 两件套；`BACKFILL_RUN_DATE` 与 `BATCH_LABELS` 登记本批。
- registry **2,886 → 2,933**（+47，备份 `registry.jsonl.bak-20270102`，按 base_id 幂等）；daily 目录 **136 → 138**；notes **2,356 → 2,397**；MOC 当期 **65 → 66**。
- 失败/降级与口径留痕：1 篇 L1/PARTIAL 全文证据（2612.50084 异构多机器人空地协同 SLAM，4,942 字符）经保守评分落 C 档（2.75）仅入馆不出笔记，故 41 篇原子笔记与 Top10 深读 100% 基于 L0/FULL 证据；多篇高分方法实时性或硬件门槛仍有限（WorldRW 4 步蒸馏单 H100 约 7 FPS、TTT-Scene 14B 需 8×L20X 达约 18 FPS、SHaRe 密集双目版约 38 FPS、CATCH 在 RTX 5070 Ti 上比优化 UT 慢 2.85%–4.74%），已如实反映在 TRL/局限中；官方 2026-11-25 假期公告原称 2027-01-01 元旦无公告，但 7 分类 listing 实测最新日期头为 2027-01-01 且该组完整可见，已按「listing 日期头为权威」处理并全程标注公告日≠拉取日；未发生版本覆盖冲突，未改既有批次文件与历史门③ 数值。

## 7. 发布记录与下一窗口
- 发布核验记录见日报 `reports/XR-Daily-Report-2027-01-02.md` §七（两段提交回填）。
- **元旦假期与周末窗口（下次必读）**：`2027-01-01`（周五）公告组已由本批完整处理（443 槽位 / 372 唯一）。**重要差异留痕**：官方 2026-11-25 假期公告（https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/）原称 2027-01-01 无公告，并规定 2026-12-31 14:00 ET 至 2027-01-04 14:00 ET 接收稿件于 **2027-01-04 20:00 ET（= 2027-01-05 01:00 UTC = 北京时间 2027-01-05 09:00）** 合并公告，但实测 01-01 已提前释放一组。故 01-03（周日 `skipDays`）、01-04（周一 02:30）、01-05（周二 02:30，早于官方 09:00 释放点）**均须先实测 7 分类 listing 日期头**：若无新日期头判 2B 状态日，若再出现非预期释放组则按 listing 权威判真实批；预计 **2027-01-06（周三）02:30** 可见 01-04 20:00 ET 释放的官方合并公告组（公告日头以实测为准，门③ 窗口按运行日现算 [运行日-30, 运行日)）。
- 第一段发布实测核验（已回填日报 §七）：本地 commit `8f5b4657`（tree `e767f9f4`）→ 私有远端 `be5eee39`（远端 tree 与本地完全一致）/ 公开远端 `3b6f6141`（2,937 blob 路径集与 sha 全部相等，`truncated=false`）→ Deploy Pages run `53184441213` **completed/success** → 站点 `https://aber2210.github.io/xr-paper-radar/` HTTP **200**、**14,569,681 B**、DATA **2933/2397/138**、去 `meta.generated` 后 JSON 判等 True、归一化 md5 `1dddd6a4a41b385d2422eacf87e5e8e1`。
- 渠道③ 固定 node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入并发布（`KS_IMPORT_OK`、`code:0` + `KS_PAGE_PUBLISH`，stdout 均无 `"error"`）：短链 `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` 跳转后 **200**；`--source publish` 下载产物 **14,571,848 B**（本地 +2,167 B 注入），DATA JSON 判等 True、三计数 **2933/2397/138** 一致。编辑态 `https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj` 为工作区编辑版本入口，发布态短链为公开固化快照。
