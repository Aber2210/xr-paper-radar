# 运行日志 · 2026-12-31（2026-12-30 周三正常公告批次，公告日≠拉取日）

## 1. 对账（先于拉取）
- `scripts/audit_listing_1231.py`（`PREV_DAY=2026-12-29`、`NEW_DAYS=[2026-12-30, 2026-12-31]`，7 分类 `show=500` + `declared≠got` 补页守卫）：**7/7 分类 exit 0**（间隔 ≥8s），最新公告日**全部为 2026-12-30**；12-31 组尚未释放（`declared=None / got=0`，早于 12-31 09:00 北京时间释放点）。
- 2026-12-30（周三）正常公告组共 **479 槽位 / 402 篇唯一**：cs.CV 158 / cs.GR 9 / cs.HC 20 / cs.MM 2 / cs.RO 78 / cs.AI 204 / eess.IV 8，逐分类 `declared=got`（单页采齐，未触发补页）。复采上一组 12-29 为 1,138 槽位 / 952 唯一（CV/AI 在复采时补页核齐）。
- 上一公告组（12-29 假期合并组）复核：`scripts/check_prev1229_1231.py`：未入馆 **876** 篇全部落入上批处置集合（`xr_pool_1230` ∪ `nonxr_1230` ∪ `old_replace_1230`）、摘要覆盖 **1.0000**（上批 `data/raw/2026-12-30_all.jsonl`）、KW 命中 73 篇全在处置集合、`missed ∩ registry = ∅` → **0 漏网、无 listing 漏网型 backfill**。

## 2. 数据源与采集
- `scripts/fetch_rss.py --no-filter --out data/rss_1231.json`（并同步 `data/raw/2026-12-31_all.jsonl`）：**686** 条（`WROTE=686 OK_CATS=7/7` exit 0），`published` 全为 **2026-12-30**（new 291 / replace 284 / cross 111；分类 cs.CV 266 / cs.AI 272 / cs.RO 93 / cs.HC 35 / cs.GR 13 / eess.IV 5 / cs.MM 2）。
- listing 402 篇在 RSS 集合中覆盖率 **1.0000（402/402，缺收 0）** → 直接使用 RSS 全摘要，免 API `id_list`。拉取时刻 2026-12-31 02:30，公告日 2026-12-30 ≠ 拉取日 2026-12-31，不伪装成当日新提交。

## 3. 甄别与残差复核
- `scripts/triage_1231.py`：listing 2026-12-30 组 402 篇唯一；有 RSS 摘要 402/402 覆盖率 1.0000；库内既有 **0** 篇。
- 摘要级 KW 命中 **48** + 标题级扩展词补扫新增 **19** + COOCC 共现规则新增 **12** = XR 池 **79**（`xr_pool_1231.json`）；COOCC 负向/无锚点挡下 **14** 篇；`old_replace_1231.json` **42** 篇（284 条 replace 中未入馆 XR 命中，供 backfill 筛选）；`nonxr_1231.json` **323** 篇（残差复核池；79+323=402）。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1231`，全量通读 2 个批次文件（`data/residual_1231/batch_00.txt` / `batch_01.txt`），扫描 **323** 条（verdicts None），疑似漏检 **12 条（3.72%）**、采纳 **12 条**（重建与SLAM 3 / 世界模型与仿真 4 / 化身与人体 3 / 内容生成 2），只进候选池不自动入馆；残差率连续未超 12%（近 8 真实批 3.41→2.79→1.58→3.01→2.17→1.94→3.72%，无连续 3 日 >12%）。
- 人工定稿（`scripts/curate_1231.py`）：主池 79 篇筛出主池入选 31 篇 / drop 48 篇（drop 归因：机器人操作/人形运动控制/外骨骼（非 XR 感知交互主线） 20 / 泛 CV / 2D 视频图像 / 纯理论或世界模型 RL 规划（非空间三维） 18 / LLM/agent/VLM/OCR/生物识别/医学等其他非视觉或非三维 9 / 遥感/自驾/雷达/无人机/低空感知 1，闭合 31+48=79），叠加残差采纳 12 篇 → 主批候选 **43 篇**（`data/cand_1231.json`）；门①同质剔除 0 篇后 **入馆主批 43 篇 = 主池 31 + 残差采纳 12**。
- 召回来源（入馆主批）：KW 23 / RESIDUAL_ADOPT 12 / KW_COOCC 4 / TITLE_EXTRA 4；公告类型 new 37 / cross 6（backfill 的 12 篇 replace 单列）。`l2_conf` 本批全部 `manual`，low/none 新增 0 条。
- backfill-1231 筛选：从 42 篇 replace 旧稿 XR 命中中筛出 **12** 篇（`backfill_pool_1231.json`，首发月 2024-12、2026-04、2026-05、2026-06、2026-08、2026-09、2026-11）。

## 4. 全文抓取与 G6
- `scripts/fetch_1231.py` → `scripts/fetch_fulltext.py --ids <55> --out data/fulltext/ --abstracts data/raw/2026-12-31_all.jsonl` 串行 ≥3s/篇（主批候选 43 + backfill 12 = 55 篇）：manifest **2,531 → 2,586 条**，断言通过（无 O-15 守卫报错，未绕过、未手补 manifest）。
- 本批 55 篇覆盖 **55/55**：FULL 55 + PARTIAL 0（）；`缺 url 字段=[]`；G6 口径 manifest keys 与非派生 `.txt` 一一对应。
- `data/fulltext/*.txt` 未删改移，未跑 `backup_fulltext.py`。
- 摘录器 `scripts/make_excerpt_1231.py 5` 产出 `data/excerpt_1231/g00..g04.txt`（共 55 篇）。

## 5. 评分与三关
- 分组首评 + 主会话按标准权重重算并校准：入馆主批 43 篇 **S 0 / A 30 / B 9 / C 4**（均值 **3.674**、中位 3.80）；backfill-1231 12 篇 **A 9 / B 2 / C 1**（均值 3.674、最高 4.45）；入馆全批 55 篇 S 0 / A 39 / B 11 / C 5。
- 主会话校准：5 组子代理首评（g00–g04 各 11 篇共 55 篇，含 backfill 12 篇）五维（IMP/NOV/TEC/EXP/PER）5 分 35/275 = 12.73%（IMP 3 / NOV 4 / TEC 9 / EXP 2 / PER 17；七维分母口径 35/385 = 9.09%），略高于历史约 7–10% 中枢；主会话逐篇复核全部 25 篇含 5 分或总分 ≥4.00 论文的全文摘录与笔记数值后，对 9 篇做 11 处下调 OVERRIDE（2612.47147 PixelWorld IMP 5→4；2612.46116 Odo3R IMP 5→4、TEC 5→4；2612.45408 GWM-Elysium-v1 NOV 5→4、TEC 5→4；2612.46525 OmniNWM-fast TEC 5→4；2606.06891 Stream3D-VLM IMP 5→4；2612.47186 WorldBind PER 5→4；2612.45812 PROFIT PER 5→4；2612.47022 SnapBack PER 5→4；2612.45434 FAR TEC 5→4），定稿五维 5 分降至 24/275 = 8.73%（IMP 0 / NOV 3 / TEC 5 / EXP 2 / PER 14；七维 24/385 = 6.23%），回到合理区间；另有 TRL/REP 全程 0 个 5 分（未开源证据不给高 TRL/REP）。所有总分均由主会话按标准权重重算，不采信子代理自算总分；另清洗了 11 篇中文标题末尾冗余的重复括号副标题。。
- 门①（`scan_gate1`，symmetric `title+title_zh`）：max **0.429**（2612.45443 vs arXiv:2611.30597）< 0.62 → **PASS**；主批首轮 symmetric（title+title_zh）扫描即 PASS（max 0.429 < 0.62），无 ≥0.62 同质命中、门①剔除 0 篇，候选池 43 篇全部入馆（gate1_excluded 为空）；backfill 单独门① max 0.357（watch 0 对）PASS。 watch 1 对：唯一 watch 对 2612.45443 HandCrafter ↔ 库内 arXiv:2611.30597 ViDiHand2（Jaccard 0.429）：两篇都利用视频扩散先验做三维手部运动重建，属同技术路线高相关工作；但 HandCrafter 主打合成多视角视频扩散补全遮挡再跨视角解码 MANO，ViDiHand2 主打统一视频扩散先验与手部几何做野外单目手部重建，框架与训练数据管线不同，非同一论文重复或简单换壳，按 watch 机制只提示复核、保留入馆；legacy 对照 0.353。backfill 单独门① max 0.357 PASS。
- 门② Top10 覆盖：纯值 生成与世界模型 3 / 评测与数据 1 / 化身与人体 3 / 三维表征与渲染 1 / 空间感知与建图定位 2 → cap 回补 0 次（无需回补）→ **5 个 L1**（生成与世界模型 3 / 评测与数据 1 / 化身与人体 3 / 三维表征与渲染 1 / 空间感知与建图定位 2）PASS。纯值 Top10 即覆盖 5 个 L1，未触发 cap 回补；4.00 分同分带共 6 篇（IMP 与 NOV 亦均为 4），按 (-value, -IMP, -NOV, id) 字典序决胜，前 5 篇入 Top10（第 6–10 名），2612.46997 PwP 4.00 排第 11 位成为门槛外首备。
- 门③ today_max **4.20** vs 库内近 30 天 Top10 均分 **4.579**（窗口 2026-12-01 至 2026-12-31（半开）、1,432 条入窗、剔本批 ['2026-12-31', 'backfill-1231']）→ margin **-0.379**，`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日，0 篇 S**。`heavy_day` 传 `grade_caliber.assign_grade` 的值严格为 `gate3.blockbuster`（非 `heavy_day_raw`）。
- 库内 Top10（进窗）：2612.26114 4.70 / 2612.12068 4.65 / 2612.23926 4.65 / 2612.14607 4.58 / 2611.36099 4.57 / 2612.10865 4.57 / 2612.22573 4.57 / 2507.12462 4.50 / 2511.10647 4.50 / 2605.13794 4.50。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2026-12-31.md`、`reports/XR-Backfill-Report-1231.md`；原子笔记写入 **50** 篇（主批 39 + backfill 11；C 级 5 篇仅入馆不出笔记）。
- `papers/MOC/MOC-2026-12-31.md` + `MOC-backfill-1231.md` + 总索引五处维护（备份 `MOC-总索引.md.bak-20261231`，`## 二、等级总表` 未动，`statusNote` 窗口写「窗口 A 至 B（半开）」）；`papers/daily/backfill-1231/` 两件套；`BACKFILL_RUN_DATE` 与 `BATCH_LABELS` 登记本批。
- registry **2,764 → 2819**（+55，备份 `registry.jsonl.bak-20261231`，按 base_id 幂等）；daily 目录 **132 → 134**；notes **2,245 → 2295**；MOC 当期 **63 → 64**。
- 失败/降级与口径留痕：无抓取失败与降级；复现与版本风险已在笔记 limits/repro 如实披露：Odo3R 正文仅写「will release」承诺放出代码与基准（当前链接为基座 π³ 仓库），TRL 3 / REP 3 已反映；PixelWorld 依赖闭源商业 LLM API 且未给出本方法代码仓库 URL，TRL 3 / REP 3；Baram 模型权重/代码未见公开下载链接（仅动画数据集开源），TRL 3；GWM-Elysium-v1 实时画质配置依赖两台 H200 节点且客户端中位延迟约 927 ms。backfill 候选 2606.03499 属 3DGS 投毒可检测性分阶段基准，l1/l2 归入评测与数据 · 数据集与采集基准；本批 l2_conf 全部 manual，low/none 新增 0。

## 7. 发布记录与下一窗口
- 发布核验（2027-01-01 批前补核回填，详见日报 `reports/XR-Daily-Report-2026-12-31.md` §七）：本地 commit `5ff774e`（tree `a72969cc…`）→ 私有远端 `b3456b63`（tree `a72969cc…` 与本地完全一致）/ 公开远端 `64c207b2`（远端 2,819 blob = `pages_subset.select` 2,819，差集 0）→ 同 headSha 上 Deploy Pages `52822352278`（workflow_dispatch）与 `52882918888`（schedule）均 success → 线上站点 HTTP 200 / 13,838,380 B 等长 / DATA 2819-2295-134 / 归一化 DATA JSON md5 `37fa07f5…` 判等；渠道③ 发布产物 13,840,547 B（+2,167 B），DATA JSON 判等 True、DATA md5 `65628597…` 相同，三计数 2819/2295/134；第二段回填提交并入 2027-01-01 批第二段提交推送。
- **元旦假期周界（下次必读）**：2027-01-01（周五）为 arXiv 元旦假期无公告日；12-31 14:00 ET 至 2027-01-04 14:00 ET 接受稿件将于 **2027-01-04 20:00 ET（= 2027-01-05 01:00 UTC = 北京时间 2027-01-05 09:00）** 统一公告。因此 2027-01-01（周五）02:30、01-02（周六）02:30、01-03（周日）02:30、01-04（周一）02:30 预计均无未处理新公告组（2B 状态日，以当日 listing 实测为准）；12-31（周四）公告组本身预计在北京 **2027-01-05 09:00** 随假期合并组一起释放（以官方排期与 listing 实测为准）。
