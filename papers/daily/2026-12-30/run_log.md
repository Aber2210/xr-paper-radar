# 运行日志 · 2026-12-30（2026-12-29 圣诞假期合并公告批次）

## 1. 对账（先于拉取）
- `scripts/audit_listing_1230.py`（`PREV_DAY=2026-12-25`、`NEW_DAYS=[12-26, 12-27, 12-28, 12-29, 12-30]`，7 分类 `show=500` + `declared≠got` 补页）：7/7 分类 exit 0，最新公告日**全部为 2026-12-29**；12-26 / 12-27 / 12-28 / 12-30 组尚未释放（`declared=None / got=0`）。
- 2026-12-29（周二）圣诞假期合并公告组（12-24 14:00 ET–12-28 14:00 ET 接受稿件于 20:00 ET 12-28 = 01:00 UTC 12-29 = 09:00 北京时间 12-29 释放）共 **1,138 槽位 / 952 篇唯一**：cs.CV 403 / cs.GR 17 / cs.HC 51 / cs.MM 9 / cs.RO 183 / cs.AI 450 / eess.IV 25，逐分类 `declared=got`（CV 403、AI 450 触发 `skip=500` 补页采齐，其余单页采齐）。
- 上一公告组（12-25）复核：复采 535 槽位 / 451 篇唯一；`scripts/check_prev1225_1230.py`：未入馆 **408** 篇全部落入上批处置集合、摘要覆盖 **1.0000**、KW 命中 30 篇全在处置集合、`missed ∩ registry = ∅` → **0 漏网、无 listing 漏网型 backfill**。

## 2. 数据源与采集
- `scripts/fetch_rss.py --no-filter`（写 `data/rss_1230.json` 并同步 `data/raw/2026-12-30_all.jsonl`）：**1,739** 条（`WROTE=1739 OK_CATS=7/7`），`published` 全为 **2026-12-29**（new 646 / replace 787 / cross 306；分类 cs.CV 692 / cs.AI 684 / cs.RO 235 / cs.HC 76 / cs.GR 30 / eess.IV 13 / cs.MM 9）。
- listing 952 篇在 RSS 集合中覆盖率 **1.0000（952/952，缺收 0）** → 甄别直接使用 RSS 全摘要，免 API `id_list`（不另跑 KW 过滤版）。拉取时刻 2026-12-30 02:30 早于 12-30 组释放点，故本批公告日 2026-12-29 ≠ 拉取日 2026-12-30。

## 3. 甄别与残差复核
- `scripts/triage_1230.py`：listing 2026-12-29 组 952 篇唯一；有 RSS 摘要 952/952 覆盖率 1.0000；库内既有 **0** 篇。
- 摘要级 KW 命中 **91** + 标题级扩展词补扫新增 **65** + COOCC 共现规则新增 **22** = XR 池 **178**（`xr_pool_1230.json`）；COOCC 负向/无锚点挡下 **26** 篇（`coocc_dropped_1230.json`）；`old_replace_1230.json` **98** 篇（787 条未入馆 replace 中的 XR 命中，供 backfill 筛选）；`nonxr_1230.json` **774** 篇（残差复核池；178+774=952）。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1230`，全量通读 5 个批次文件，扫描 **774** 条（verdicts None），疑似漏检 **15 条（1.94%）**、采纳 **15 条**（渲染与显示 1 / 世界模型与仿真 2 / 化身与人体 2 / 神经渲染 3 / 内容生成 2 / 重建与SLAM 5），只进候选池不自动入馆；残差率连续未超 12%（近 7 真实批 2.35→3.41→2.79→1.58→3.01→2.17→1.94%）。
- 人工定稿：主池 178 篇筛出主池入选 62 篇 / drop 116 篇（drop 归因：LLM/agent/VLM/OCR/生物识别/医学等其他非视觉或非三维 45 / 泛 CV / 2D 视频图像 / 纯理论或世界模型 RL 规划（非空间三维）： 26 / 机器人操作/具身策略/导航/控制与硬件 19 / 遥感/自驾/雷达/无人机/低空感知 15 / 泛 CV / 其他非 XR 核心（人工甄别） 11，62 + 116 = 178 闭合），叠加残差采纳 15 篇 → 主批候选 **77 篇**（`xr_pool_1230_keep.json` 为合并后的 77 篇清单）；门① 剔除同系列 V2 稿 2612.44141 后 **入馆主批 76 篇 = 主池 61 + 残差采纳 15**。
- 召回来源（入馆主批）：KW 44 / RESIDUAL_ADOPT 15 / TITLE_EXTRA 10 / KW_COOCC 7；公告类型 new 62 / cross 14（backfill 的 13 篇 replace 单列）。
- backfill-1230 筛选：从 98 篇 replace 旧稿 XR 命中中筛出 **13** 篇（`backfill_pool_1230.json`，首发月 2024-06、2024-07、2024-10、2025-02、2025-07、2025-08、2025-09、2026-03、2026-05、2026-09、2026-10）。

## 4. 全文抓取与 G6
- `scripts/fetch_1230.py` → `scripts/fetch_fulltext.py --ids <90> --abstracts data/raw/2026-12-30_all.jsonl` 串行 ≥3s/篇（主池候选 77 + backfill 13 = 90 篇）：manifest **2,441 → 2531 条**，日志末行「完成：90 篇 → data/fulltext/｜manifest 2441 → 2531 条，断言通过」，RC 0，**无 O-15 告警**（未绕过、未手补 manifest）。
- 90 篇覆盖 **90/90**：**L0/FULL 86 + PARTIAL 4**（L1/PARTIAL 3：2612.41578 DrivENVS 4,588、2612.44148 EgoTUI 5,207、2612.44945 Virtual Human Gaze 5,114 字符；L0/PARTIAL 1：2612.42361 FILVEN 2,454 字符）；`MISSING=[]`、`缺 url 字段=[]`、`非 FULL/PARTIAL=[]`；4 篇 PARTIAL 评分后均落 C 档（2.63–2.78），仅入馆不出笔记。
- 门①剔除稿 2612.44141 的 `.txt` 与 manifest 条目按规则原样保留（禁删改移 `data/fulltext/`），不删除；G6 官方校验（`check_release.check_manifest()`）2,531 ↔ 2,531（派生文件已排除）一一对应、必填字段齐、单调不减 → **PASS**。
- 摘录器 `scripts/make_excerpt_1230.py 5` 产出 `data/excerpt_1230/g00..g04.txt`（5 组各 18 篇共 90 篇，`[numbers]` 段无过短项）。

## 5. 评分与三关
- 5 组分组首评（g00–g04，各 18 篇）× 主会话按标准权重重算并施加 5 处下调 OVERRIDE：入馆主批 76 篇 **S 0 / A 35 / B 25 / C 16**（均值 **3.442**、中位 3.56）；backfill-1230 13 篇 **A 5 / B 6 / C 2**（均值 3.432、最高 4.20）；入馆全批 89 篇 A 40 / B 31 / C 18（S 0）。
- 主会话校准：五组子代理（g00–g04，各 18 篇，共 90 篇首评）在 IMP/NOV/TEC/EXP/PER 五维给 5 分合计首评 **33/450 = 7.33%**（IMP 3 / NOV 8 / TEC 4 / EXP 0 / PER 18；TRL/REP 无 5），主会话逐篇复核全部 5 分论文后 **5 处下调 OVERRIDE**（2612.42818 PhyStory IMP 5→4、2612.41628 Khronos-2 NOV 5→4、2612.44617 Seg-Voxel NOV 5→4、2612.43189 Splataverse IMP 5→4、2612.43391 Radon 剖分 NOV 5→4），定稿五维 5 分 **28/450 = 6.22%**（IMP 1 / NOV 5 / TEC 4 / EXP 0 / PER 18），均落在历史约 7–10% 或以下的从严区间。
- 门①（统一 `scripts/gate1.py::scan_gate1`，symmetric_title `title+title_zh` 口径）：首轮检出 2612.44141 LFPV2 vs 库内 arXiv:2609.31198 LFP max **0.667 ≥ 0.62** → 剔除 2612.44141（不重复入馆）；剔除后最大 Jaccard **0.455**（2612.43557 vs 库内 arXiv:2612.13043）< 0.62 → **PASS**；watch 关注对 2 对（审读 2 对 watch（symmetric 口径 title+title_zh）均判为**相关但不同工作、非同质重复、仅提示人工复核**：2612.43557 VILM↔库内 arXiv:2612.13043 RayMem（体素索引稀疏潜空间记忆 vs 光线索引免深度记忆，索引机制不同）；2612.41651 GaussTrace↔库内 arXiv:2607.01202 World from Motion（持久三维轨迹驱动动态高斯重建 vs 生成式动态高斯重建，技术路线不同））；legacy 对照 0.385。backfill 单独门① max 0.500 PASS（watch 1 对 HelixWorld vs Astronex-World 判非同质）。
- 门② Top10 覆盖：纯值 Top10 L1 分布 生成与世界模型 5 / 空间感知与建图定位 3 / 化身与人体 1 / 三维表征与渲染 1（生成与世界模型 5 篇超 cap 4）→ **触发 cap 回补 1 次**：剔除 2612.42000 ProxyAnything（3.93，生成与世界模型），回补冷门 L1（评测与数据）最高分 2612.43189 Splataverse（3.77）→ 定稿覆盖 **5 个 L1**（生成与世界模型 4 / 空间感知与建图定位 3 / 化身与人体 1 / 三维表征与渲染 1 / 评测与数据 1，≥4）、任一 L1 ≤4 → **PASS**；全批 8 个 L1。注：3.93 同分 TACER/Crumble/VAMANA4D 因所在 L1 已达 3–4 篇或未满足冷门 L1 优先口径未补入。
- 门③ today_max **4.22** vs 库内近 30 天 Top10 均分 **4.579**（窗口 2026-11-30 至 2026-12-30（半开）、1,343 条入窗、**窗口不含本次运行追加的批** ['2026-12-30', 'backfill-1230']）→ margin **-0.359**（<0.05），`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日，0 篇 S**；达 4.20 线 1 篇（2612.43772 接力强迫 4.22）记 A 并带 grade_note。
- 库内 Top10（进窗）：2612.26114 4.70 / 2612.12068 4.65 / 2612.23926 4.65 / 2612.14607 4.58 / 2611.36099 4.57 / 2612.10865 4.57 / 2612.22573 4.57 / 2507.12462 4.50 / 2511.10647 4.50 / 2605.13794 4.50。
- 判读：Top10 由生成与世界模型 4 篇（接力强迫 4.22、3DProgramWorld 4.13、PhyStory 4.07、TACER 3.93）、空间感知与建图定位 3 篇（CRISP-SLAM 4.16、GOLD 4.15、FlashSfM 3.95）、三维表征与渲染 1 篇（LaRenderer 4.05）、化身与人体 1 篇（视频扩散评论家手部重建 4.13）、评测与数据 1 篇（Splataverse 3.77，cap 回补）构成。纯值第 9 位 ProxyAnything 3.93 因触发门② cap 回补被替换（未授 S 线争议）。Top1 接力强迫凭 1.58 NFE 27.3 FPS（较 SolarWM-5B 吞吐 +113%）与开源训练管线居首，但未达 4.579 窗口基线。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2026-12-30.md`、`reports/XR-Backfill-Report-1230.md`；原子笔记 **71 篇**（主批 60 + backfill 11；C 级 18 篇仅入馆不出笔记）。
- `papers/MOC/MOC-2026-12-30.md` + `MOC-backfill-1230.md` + 总索引五处刷新（备份 `MOC-总索引.md.bak-20261230`）；`papers/daily/backfill-1230/` 两件套；`BACKFILL_RUN_DATE` 与 `BATCH_LABELS` 登记本批。
- registry **2,675 → 2764**（+89，备份 `registry.jsonl.bak-20261230`）；daily 目录 **130 → 132**；notes **2,174 → 2245**；MOC 当期 **62 → 63**。
- 失败/降级清单：全文 4 篇 PARTIAL（2612.41578 / 2612.42361 / 2612.44148 / 2612.44945，均 C 档仅入馆）；无 MISSING、无 429 阻断、无 O-15；门① 首轮剔除 1 篇同质 V2（2612.44141）；评分 5 处下调 OVERRIDE；2502.09960 RSS 摘要与 v2 正文版本差异已披露。

## 7. 已知问题与下批注意
- **非重磅日**：门③ today_max 4.22 vs 4.579（窗口 2026-11-30 至 2026-12-30（半开），1,343 条入窗、剔除本批）margin **-0.359**、`heavy_day_raw=false`、`blockbuster=false` → 0 篇 S；要判重磅日需 today_max ≥ base+0.05 = 4.629，本批距该线 0.409。
- **门① 同系列 V2 风险**：假期积压合并组中同组/跨版本迭代稿易与近期 backfill 原稿标题高度重合（LFPV2 vs LFP 0.667）；每批真实批均须先跑 `scan_gate1` 并处置 ≥0.62 命中再入馆，不能只看 Top10。
- **下一公告组与假期周界**：12-30（周三）正常工作日公告组预计于 2026-12-31 00:00 UTC = 08:00 北京时间释放，下一运行 2026-12-31 02:30 可见 → 预计为 2A 真实批；门③ 基线须按当日窗口 [2026-12-01, 2026-12-31) 现算（12-26 backfill 的 3 篇 4.50 等随窗口滑动仍在/出窗以现算为准）。2027-01-01（周五）元旦无公告；按 arXiv 假期安排，12-31 14:00 ET 至 2027-01-04 14:00 ET 接受稿件将于 2027-01-04 20:00 ET（= 2027-01-05 09:00 北京时间）统一公告。

## 8. 发布核验记录（2026-12-30 回填）
- 第一段提交：`14efd7e2645c681408036e5d05375e65866b3867`（tree `e753f84087b4ca23055f306b85df54a400e4a75a`）。
- 渠道② 私有仓 `xr-paper-radar-private` main `4ab7c57eb017a63fe8368c87b3bacee10a2e4ffd`，tree `e753f840…` = 本地 `HEAD^{tree}`（增量 152 blob）。
- 渠道② 公开仓 `xr-paper-radar` Pages 子集 main `b7ea132540a6e10c9e1ba0b8f3fcbf867ae9cc20`（2,761 文件 / 20.16 MB，增量 85 blob，远端 tree blob 数 2,761）；Deploy Pages run `52597211183` **success**；站点 `https://aber2210.github.io/xr-paper-radar/` **200**、**13,501,211 bytes**、DATA 2764/2245/132、归一化 md5 `64264e77ed74078cb21e04bb22aa51ab` 与本地一致。
- 渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布：编辑态 `https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`，发布态 `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`（301→www 200，外壳 6,275 B）；发布产物 13,503,378 bytes（+2,167 注入），`hub-data` JSON 与本地判等 True、三计数 2764/2245/132。
- 第二段提交：仅回填日报 §七、run_log、STATUS 与实例 memory（未重跑 `build_frontend.py`，HTML 未变，渠道③ 不重发）；再推双仓后核验结果记于 STATUS 与实例 memory。
