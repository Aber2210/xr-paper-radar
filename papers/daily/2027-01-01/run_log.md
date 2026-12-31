# 运行日志 · 2027-01-01（2026-12-31 周四元旦前提前释放公告批次，公告日≠拉取日）

## 1. 对账（先于拉取）
- `scripts/audit_listing_0101.py`（`PREV_DAY=2026-12-30`、`NEW_DAYS=[2026-12-31, 2027-01-01]`，7 分类 `show=500` + `declared≠got` 补页守卫）：**7/7 分类 exit 0**（间隔 ≥8s），最新公告日**全部为 2026-12-31**；`2027-01-01`（元旦）组尚未释放（`declared=None / got=0`）。
- 2026-12-31（周四）公告组（元旦假期前提前释放）共 **479 槽位 / 413 篇唯一**：cs.CV 164 / cs.GR 8 / cs.HC 24 / cs.MM 3 / cs.RO 88 / cs.AI 188 / eess.IV 4，逐分类 `declared=got`（单页采齐，未触发补页）。释放窗口实测介于上批 2026-12-31 02:30（当时 `declared=None`）与本批 2027-01-01 02:35 之间；RSS `published` 全为 `2026-12-31T00:00:00Z`。复采上一组 12-30 为 479 槽位 / 479 条次（`prev['seen_prev_batch']` 唯一 402 篇）。
- 上一公告组（12-30 周四公告组）复核：`scripts/check_prev1230_0101.py`：未入馆 **359** 篇全部落入上批处置集合（`xr_pool_1231` ∪ `nonxr_1231` ∪ `old_replace_1231`）、摘要覆盖 **1.0000**（上批 `data/raw/2026-12-31_all.jsonl`）、KW 命中 38 篇全在处置集合、`missed ∩ registry = ∅` → **0 漏网、无 listing 漏网型 backfill**。

## 2. 数据源与采集
- `scripts/fetch_rss.py --no-filter --out data/rss_0101.json`（并同步 `data/raw/2027-01-01_all.jsonl`）：**674** 条（`WROTE=674 OK_CATS=7/7` exit 0），`published` 全为 **2026-12-31**（new 295 / replace 261 / cross 118；分类 cs.CV 264 / cs.GR 10 / cs.HC 34 / cs.MM 2 / cs.RO 99 / cs.AI 262 / eess.IV 3）。
- listing 413 篇在 RSS 集合中覆盖率 **1.0000（413/413，缺收 0）** → 直接使用 RSS 全摘要，免 API `id_list`。拉取时刻 2027-01-01 02:30（元旦），公告日 2026-12-31 ≠ 拉取日 2027-01-01，不伪装成当日新提交。

## 3. 甄别与残差复核
- `scripts/triage_0101.py`：listing 2026-12-31 组 413 篇唯一；有 RSS 摘要 413/413 覆盖率 1.0000；库内既有 **0** 篇。
- 摘要级 KW 命中 **44** + 标题级扩展词补扫新增 **18** + COOCC 共现规则新增 **14** = XR 池 **76**（`xr_pool_0101.json`）；COOCC 负向/无锚点挡下 **10** 篇；`old_replace_0101.json` **29** 篇（261 条 replace 中未入馆 XR 命中，供 backfill 筛选）；`nonxr_0101.json` **337** 篇（残差复核池；76+337=413）。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 0101`，全量通读 nonxr 全部 337 条并逐条写 `data/residual_0101/verdicts.jsonl`（verdicts None），疑似漏检 **16 条（4.75%）**、采纳 **16 条**（内容生成 3 / 神经渲染 1 / 世界模型与仿真 4 / 重建与SLAM 5 / 感知与认知 1 / 化身与人体 1 / 评估与数据集 1），只进候选池不自动入馆；残差率远低于 12% 上报线（近批序列见日报 §5.2），无连续 3 日 >12%。
- 人工定稿（`scripts/curate_0101.py`）：主池 76 篇筛出主池入选 41 篇 / drop 35 篇（drop 归因：机器人操作/人形运动控制/软体或特种机器人（非 XR 感知交互主线） 13；泛 CV / 2D 图像视频生成编辑与噪声分析 / 非三维共现词误命中 7；LLM/agent/RL 策略与规划语境或语言文化应用 6；医学影像/高光谱遥感/水下声呐/隐私脱敏或安防生物识别 6；自动驾驶/UGV/UAV 路径规划、越野可通行性与低空协同感知 3，闭合 41+35=76），叠加残差采纳 16 篇 → 主批候选 **57 篇**（`data/cand_0101.json`）；门①同质剔除 0 篇后 **入馆主批 57 篇 = 主池 41 + 残差采纳 16**。
- 召回来源（入馆主批）：KW 30 / RESIDUAL_ADOPT 16 / TITLE_EXTRA 7 / KW_COOCC 4；公告类型 new 45 / cross 12（backfill 的 10 篇 replace 单列）。`l2_conf` 本批全部 `manual`，low/none 新增 0 条。
- backfill-0101 筛选：从 29 篇 replace 旧稿 XR 命中中筛出 **10** 篇（`backfill_pool_0101.json`，首发月 2025-05、2025-06、2025-08、2025-09、2025-11、2026-05、2026-08、2026-09、2026-12）。

## 4. 全文抓取与 G6
- `scripts/fetch_0101.py` → `scripts/fetch_fulltext.py` 串行 ≥3s/篇（主批候选 57 + backfill 10 = 67 篇，`--abstracts data/raw/2027-01-01_all.jsonl`）：manifest **2,586 → 2,653 条**，断言通过（无 O-15 守卫报错，未绕过、未手补 manifest）。
- 本批 67 篇覆盖 **67/67**：FULL 65 + PARTIAL 2（非 FULL：2612.47891（L1/PARTIAL，4617 字符，2.60 C）、2612.47836（L1/PARTIAL，5366 字符，2.23 C））；`缺 url 字段=0`；G6 精确核验（递归排除 `.joined` 与 `_` 派生文件）manifest 与非派生 `.txt` **2,653 : 2,653** 一一对应。
- `data/fulltext/*.txt` 未删改移，未跑 `backup_fulltext.py`。
- 摘录器 `scripts/make_excerpt_0101.py 5` 产出 `data/excerpt_0101/g00..g04.txt`（共 67 篇）。

## 5. 评分与三关
- 分组首评 + 主会话按标准权重重算并校准：入馆主批 57 篇 **S 0 / A 30 / B 21 / C 6**（均值 **3.552**、中位 3.65）；backfill-0101 10 篇 **A 5 / B 5 / C 0**（均值 3.524、最高 4.07）；入馆全批 67 篇 S 0 / A 35 / B 26 / C 6。
- 主会话校准：5 组子代理首评主批五维 5 分率 **5.61%（16/285）**（含 backfill 全批 5.37% = 18/335，均低于历史约 7–10% 区间）；主会话逐篇复核 16 篇含 5 分或 ≥4.00 论文后施加 **7 篇 7 维全部 5→4 下调 OVERRIDE**（KITTI 审计 TEC、IC 交互对比 TEC、RigSDF TEC、InternW0 EXP[backfill]、EventRGB-VPR PER、ShaderArt PER、ByteHand PER），定稿主批五维 5 分率 **3.51%（10/285）**、全批 3.28%（11/335）；总分一律按标准权重主会话重算，首评与定稿 5 分均集中在 TEC/EXP/PER（IMP/NOV 全程 0 个 5 分）。
- 门①（`scan_gate1`，symmetric `title+title_zh`）：max **0.500**（2612.48124 vs arXiv:2610.01210）< 0.62 → **PASS**；首轮 max 0.500 < 0.62 直接通过，未触发同质闭环剔除（gate1_excluded 为空）；watch 3 对均判读为非同质相关稿 watch 3 对：3 对 watch 经逐对核对标题/摘要判读均非同质重复：① PHOIR（2612.48124，0.500 vs EgoFound3R 2610.01210）两者同涉世界系自中心手部重建，但 PHOIR 额外做拓扑一致物体补全点云并闭式解 6-DoF 物体位姿（零样本 ARCTIC/HO-Cap），EgoFound3R 聚焦手部点级交互属性端到端重建，任务边界不同；② RigSDF（2612.48117，0.417 vs RT-Sculpt 2612.25433）前者为蒙皮骨骼绑定角色的碰撞/接触实时 SDF，后者为用户驱动的 SDF 实时雕刻框架，应用目标不同；③ Lightning-GS（2612.48734，0.400 vs GeoForward 2610.23895）前者为 LiDAR-相机逐场景优化 3DGS（NDT 硬边界约束与自标定），后者为前馈跨视图对齐 3DGS，技术范式不同，均保留入馆；legacy 对照 0.389。backfill 单独门① max 0.364 PASS。
- 门② Top10 覆盖：纯值 三维表征与渲染 2 / 生成与世界模型 2 / 空间感知与建图定位 3 / 化身与人体 1 / 感知与认知 1 / 器件触觉与系统 1 → cap 回补 0 次（无需回补）→ **6 个 L1**（三维表征与渲染 2 / 生成与世界模型 2 / 空间感知与建图定位 3 / 化身与人体 1 / 感知与认知 1 / 器件触觉与系统 1）PASS。主批 Top10 实数 10 篇、门槛 3.92，榜首 4.15 两篇并列（HighVisc-GS 与 Dual-Sim，同分按 IMP/NOV 后依 id 字典序排列），两篇均低于 S 分数线 4.20，主批无任何达 S 线篇目（grade_note 0 条）。Top10 覆盖 6 个 L1（纯值即达、cap 回补 0 次），空间感知与建图定位 3 席，三维表征与渲染与生成与世界模型各 2 席，化身与人体、感知与认知、器件触觉与系统各 1 席；Top10 全部 L0/FULL 全文证据，其中 2 席（Spacetimer、MotionFuse）由残差复核采纳贡献。高光谱/夜间融合与里程计容错审计等偏感知测量工作入围 Top10，反映本组在三维生成爆发之外的「感知鲁棒性与物理测量精度」侧面。
- 门③ today_max **4.15** vs 库内近 30 天 Top10 均分 **4.572**（窗口 2026-12-02 至 2027-01-01（半开）、1,420 条入窗、剔本批 ['2027-01-01', 'backfill-0101']）→ margin **-0.422**，`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日，0 篇 S**。`heavy_day` 传 `grade_caliber.assign_grade` 的值严格为 `gate3.blockbuster`（非 `heavy_day_raw`）。
- 库内 Top10（进窗）：2612.26114 4.70 / 2612.12068 4.65 / 2612.23926 4.65 / 2612.14607 4.58 / 2612.10865 4.57 / 2612.22573 4.57 / 2507.12462 4.50 / 2511.10647 4.50 / 2605.13794 4.50 / 2612.05911 4.50。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2027-01-01.md`、`reports/XR-Backfill-Report-0101.md`；原子笔记写入 **61** 篇（主批 51 + backfill 10；C 级 6 篇仅入馆不出笔记）。
- `papers/MOC/MOC-2027-01-01.md` + `MOC-backfill-0101.md` + 总索引五处维护（备份 `MOC-总索引.md.bak-20270101`，`## 二、等级总表` 未动，`statusNote` 窗口写「窗口 A 至 B（半开）」）；`papers/daily/backfill-0101/` 两件套；`BACKFILL_RUN_DATE` 与 `BATCH_LABELS` 登记本批。
- registry **2,819 → 2,886**（+67，备份 `registry.jsonl.bak-20270101`，按 base_id 幂等）；daily 目录 **134 → 136**；notes **2,295 → 2,356**；MOC 当期 **64 → 65**。
- 失败/降级与口径留痕：2 篇 L1/PARTIAL 全文证据（2612.47836 SpatialStream 5,366 字符、2612.47891 免校准全织物动捕服 4,617 字符）经保守评分均落 C 档（2.23 / 2.60）仅入馆不出笔记，故 61 篇原子笔记与 Top10 深读 100% 基于 L0/FULL 证据；多篇高分方法（HighVisc-GS 约 263s/300 帧、Spacetimer 单卡 B200 213s/81 帧、MotionFuse 100 步采样、Dual-Sim 依赖 Isaac Sim rollout）均未达 XR 实时帧率，已在 TRL（均 3）与局限中显式扣分；未发生版本覆盖冲突，未改既有批次文件与历史门③ 数值。

## 7. 发布记录与下一窗口
- 发布核验记录见日报 `reports/XR-Daily-Report-2027-01-01.md` §七（两段提交回填）。
- **第一段提交与私有仓**：本地 commit `0a4867816c71bbc55f20008aa1fbdfa1ce665a56`（tree `3da4b20888943744b52fd37d36922050e48b320e`）；`push_to_github.py --repo xr-paper-radar-private --incremental`（140 变更/新增、0 删除）→ 远端 main `896f27f2f78a212854626c5c5d15861061643a9d`，远端 tree `3da4b20888943744b52fd37d36922050e48b320e` = 本地 `HEAD^{tree}`。
- **公开仓与 Deploy Pages**：`push_pages_subset.py` → 远端 main `c63f71553f0bb43fbe3a3e22a6862076585fa175`（tree `1b5e932cb4cae20f3ca8c1108d8f00cfcfaf61c6`），远端递归 blob **2,888** = 本地 `pages_subset.select(ptg.ls_tree('HEAD'))` **2,888**（路径集合判等 True）；Deploy Pages run **53023139681**（headSha `c63f7155…`）completed / **success**。
- **渠道② 站点核验**：`https://aber2210.github.io/xr-paper-radar/` HTTP **200**，实测 **14,213,025 bytes**（与本地等长）、含 `id="hub-data"`、DATA 三计数 **2886/2356/136**；剔除 `meta.generated` 后归一化 DATA JSON md5 线上/本地均为 `ea09aa6390e8e165ec23334c3caddb49`（判等 True），整页归一化 HTML md5 `394c9dae36311df08a2e2859e45f5601` 相等。
- **渠道③ 发布与核验**（node `0eBD76vDhz62bdyUlDMgqj` 未新建）：`import_html.py`（`KS_IMPORT_OK`）→ `publish_page.py`（`code:0` / `KS_PAGE_PUBLISH`）→ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` HTTP **200** → `download_page_artifacts.py --source publish`（`KS_ARTIFACTS_OK`）取回产物 **14,215,192 B**（本地 +2,167 B 注入），DATA 段原文相等 True、JSON 判等 True（md5 `c4ddcf68e7a3245f2d388a4e6e616522`）、三计数 **2886/2356/136**；编辑态 `https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`（工作区编辑/预览）与发布态公开固化链接分离。
- **回填段口径**：本节与日报 §七回填后做第二段提交 `2027-01-01：回填发布核验` 并增量重推私有+公开；HTML 未变（不重跑 `build_frontend.py`），不重发渠道③，第二段后核远端 tree、Deploy success 与站点 DATA 三计数不变。
- **元旦假期周界（下次必读）**：2027-01-01（周五）为 arXiv 元旦假期无公告日（`2027-01-01` 日期头 `declared=None`）；按 arXiv 官方 2026-11-25 假期公告（https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/），2026-12-31 14:00 ET 至 2027-01-04 14:00 ET 接收并接受的稿件将于 **2027-01-04 20:00 ET（= 2027-01-05 01:00 UTC = 北京时间 2027-01-05 09:00）** 统一公告。`2026-12-31` 公告组已由本批完整处理（479 槽位 / 413 唯一）。预计 2027-01-02（周六）、01-03（周日，`skipDays` 周末）、01-04（周一 02:30）、01-05（周二 02:30，早于 09:00 释放点）运行均无未处理新公告组（2B 状态日，以当日 7 分类 listing 日期头实测为准）；**2027-01-06（周三）02:30** 预计可见并处理元旦假期合并公告组（公告日头以实测为准，门③ 窗口按运行日现算 `[运行日-30, 运行日)`）。
