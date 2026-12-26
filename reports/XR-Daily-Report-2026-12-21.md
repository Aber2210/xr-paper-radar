# XR 每日论文雷达 · 运行报告 · 2026-12-21（周一 02:30）

> **运行性质：状态日（0 新稿）· 周末 arXiv `skipDays` + 周一公告时刻未到**。
> listing 7 分类实测最新公告日**全部为 2026-12-18（周五）**：12-19（周六）/ 12-20（周日）为 arXiv `skipDays`（RSS 频道内嵌 `<skipDays><day>Saturday</day><day>Sunday</day></skipDays>`），不产生新公告日组；12-21（周一）公告组于 00:00 UTC = 08:00 北京时间释放，晚于本次运行 02:30（时刻未到）。
> 上一真实批（12-19 运行）已完整处理 12-18 公告组（主批 53 篇 + backfill-1219 3 篇，入馆 56 篇）。
> **本报告不含任何「当日新论文」、新评分或新 Top10**；第四节为文献库最新前沿参考表（12-19 主批 53 篇，逐行与 registry 一致）。

## 一、执行摘要

| 项 | 结果 |
|---|---|
| 新稿 | **0**（12-19 周六 / 12-20 周日 `skipDays`；12-21 周一公告组 08:00 北京时间尚未释放） |
| 漏网 | **0**（12-18 组未入馆 551 篇，摘要覆盖 1.0000，KW 命中 51 篇全部已在 12-19 处置集合） |
| backfill | **无** |
| registry | **2,340 条**（S43 / A1284 / B771 / C242），无变更 |
| 笔记 / daily | **1,864 / 116**（新增本日状态目录 1 个；状态日不新增当日 MOC，MOC 期次维持 57） |
| 门③ 现算参考 | **4.586**（窗口 [2026-11-21, 2026-12-21)、**1297 条入窗**、无本批追加批次） |
| S 级 | **0**（状态日不评新稿，不授 S） |
| 残差复核 | **不适用**（无 `nonxr_1221` 集合，按口径不补造 `residual_1221.json`） |

**一句话结论**：周日为 `skipDays` 且周一公告组在 08:00 北京时间才释放（晚于 02:30 运行），故本日为状态日。12-18 公告组 604 篇唯一稿已由 12-19 批消化 53 篇（另 `backfill-1219` 3 篇旧稿），其余 **551 篇逐篇复核 0 漏网**；八路互证确认本日无任何可处理公告组。**下一可处理窗口 = 2026-12-22（周二）02:30**（周末提交积压 + 周一公告组于周一 00:00 UTC = 08:00 北京时间释放，12-21 02:30 调度早于该时刻）。

## 二、漏网对账（第 1 步）

### 2.1 公告日头核验（目标窗口 ≥ 2026-12-19）

- 脚本 `scripts/audit_listing_1221.py`（7 分类 × `show=500` 单页，`declared≠got` 自动补页），**7/7 分类成功，exit 0**；守卫口径：分类不全即 `exit 2` 且不写 missed 文件（本次未触发）。
- 逐分类最新公告日 **2026-12-18**，槽位合计 **727**：cs.CV 222/222；cs.GR 14/14；cs.HC 33/33；cs.MM 10/10；cs.RO 107/107；cs.AI 326/326；eess.IV 15/15。
- `NEW_DAYS = [2026-12-19, 2026-12-20, 2026-12-21]` 三日 **`declared=None`、`got=0`**（7/7 分类一致）→ 无公告日段（`data/newday_1221.json` 为空，0 条）。
- 页面日组分布（槽位）：12-18 **727** · 12-17 561 · 12-16 252 · 12-15 289 · 12-14 68。

### 2.2 12-18 公告组完整性复核（验证上批处理完整性）

- 复采逐分类 **`declared=got`**（**727 槽位**；唯一论文 **604 篇**，与 12-19 运行逐项一致）。
- 已入馆 **53 篇**（= 12-19 主批）→ 未入馆 **551 = 604 − 53**。
- `scripts/check_prev1218_1221.py` 三条判据全部成立：
  - 551 篇 **全部出现在 `newday_1219`（604 唯一）**，`not_seen = 0`；
  - 551 篇 **全部落在处置集合**（`xr_pool_1219` 94 ∪ `nonxr_1219` 510 ∪ `old_replace_1219` 22），`not_disposed = 0`；
  - `missed & registry = 0`（无重复入馆口径错位）。
- 摘要级复核：摘要覆盖 **551/551 = 1.0000**（摘要取自 `data/raw/2026-12-19_all.jsonl` 868 条），摘要/标题级 KW 命中 **51 篇**，**全部已在 12-19 处置集合内** → **0 漏网**，`data/missed_xr_1221.json` 为空，**无需 backfill**。

## 三、数据源探测与多源互证（第 2 步）

| 源 | 结果 |
|---|---|
| `export.arxiv.org/api/query` | **200**（0.3 s / 2938 B） |
| `arxiv.org/api/query` | **200**（0.9 s / 2938 B，双主机均 200） |
| `cat:cs.CV` 降序前沿 `published` | **2026-12-17**（top-5 一致，最新 2026-12-17T18:59:59Z；即 12-18 公告组来源，已全部入馆） |
| `submittedDate` 空窗核验 | 12-19 **0** / 12-20 **0** / 12-21 **0**（cs.CV、cs.AI 共 6 查询，total 全 0） |
| listing（7 分类） | 最新日组 **2026-12-18**，三日 **无日组** |
| 缓存穿透 `recent?cb=1221a` | cs.CV **2026-12-18**（222 槽位） |
| `pastweek`（7 分类） | **7/7 = 2026-12-18**（CV 222 / GR 14 / HC 33 / MM 10 / RO 107 / AI 326 / IV 15） |
| 跨学科（math.AP / cs.CL / physics.optics） | **3/3 = 2026-12-18**（90 / 142 / 32 槽位） |
| RSS（`fetch_rss.py`） | **`WROTE=0`、`OK_CATS=7/7`**：七分类全空源（cs.CV `lastBuildDate` Sun, 20 Dec 2026 05:00:00 +0000，skipDays 含 Sat/Sun），**无陈旧 feed** |
| 站点可读性抽检 | `arxiv.org/abs/2612.27309` **200 且含 Abstract 正文**（41,721 B） |

**判定**：listing 日期头 / 缓存穿透 / `pastweek` / 跨学科 / API 双主机前沿 / API `submittedDate` 逐日 / RSS / abs 抽检**八路互证**一致 → **无可处理公告组，非本机或代理故障**。

### 3.1 RSS 状态说明

- 本日 RSS 七分类全部 **0 条目**（`items=0`、cs.AI `empty_source=true`，`lastBuildDate` 停在 Sun, 20 Dec 05:00 UTC）。
- 即：RSS 本日**不含任何信息量**（既无新公告，也无旧 feed 重戳），不产生候选，也**不存在**把旧稿误计新稿的风险；与 12-13 的 cs.AI 403 条陈旧 feed 情形不同。
- 因此本日结论完全依赖 listing + API + abs 三系，均已独立成立，非单一数据源推断。

### 3.2 时序说明

- arXiv `skipDays` 含周六、周日 → 周末不产生公告日组；周五（12-18）组已由 12-19 运行处理完毕。
- 周末提交（12-19/12-20）与周一（12-21）提交将于**周一 00:00 UTC = 08:00 北京时间**随周一公告组释放；12-21 02:30 调度早于该时刻，故下一可处理窗口为 **2026-12-22（周二）02:30**。
- 本日为周一凌晨 02:30 调度点，晚于周日 skipDays、早于周一公告时刻，结论与 10-26/11-02/11-09/11-16/11-23/11-30/12-07/12-14 同型。

## 四、文献库最新前沿参考（12-18 公告批次 · 主批 53 篇 · 非当日新拉取）

> 12-19 批次：S0 / A35 / B12 / C6，均值 3.684（中位 3.85）；全文 **54 × L0/FULL + 2 × L1/PARTIAL**（56 篇 = 主批 53 + backfill-1219 3）；门③ **4.40 vs 4.586**（margin −0.186、`blockbuster=false`）→ 非重磅日、0 篇 S，4 篇 ≥4.20 记 **A†**；另 `backfill-1219` 3 篇（A2 / C1，最高 2608.15651 4.35 A，按口径最高记 A）。完整 7 维见 [`papers/daily/2026-12-21/7dim-table.md`](../papers/daily/2026-12-21/7dim-table.md)。

| # | 论文 | L1 | 分值 | 档 | 证据 |
|---:|---|---|---:|---|---|
| 1 | [2612.27309](https://arxiv.org/abs/2612.27309) LeShell：LeWorldModel高斯壳层上的离线潜在规划器 | 生成与世界模型 | 4.40 | A† | FULL |
| 2 | [2612.28101](https://arxiv.org/abs/2612.28101) The Bend Is in the Data：LiDAR光束俯仰角误差 | 空间感知与建图定位 | 4.35 | A† | FULL |
| 3 | [2612.28413](https://arxiv.org/abs/2612.28413) MetHoR：从第一视角视频重建度量手部运动 | 化身与人体 | 4.35 | A† | FULL |
| 4 | [2612.28641](https://arxiv.org/abs/2612.28641) mmSpaceRig：分布式精简毫米波雷达的空间泛化3D人体姿态估计 | 化身与人体 | 4.23 | A† | FULL |
| 5 | [2612.28099](https://arxiv.org/abs/2612.28099) 面向几何基础模型的隐私保护Token适配 | 空间感知与建图定位 | 4.18 | A | FULL |
| 6 | [2612.28176](https://arxiv.org/abs/2612.28176) GeoSVS：几何锚点引导视频扩散的免训练立体视频合成 | 生成与世界模型 | 4.15 | A | FULL |
| 7 | [2612.29444](https://arxiv.org/abs/2612.29444) DARC：面向边缘端视频世界模型的缺陷自适应重锚 | 生成与世界模型 | 4.15 | A | FULL |
| 8 | [2612.27727](https://arxiv.org/abs/2612.27727) RigiTree：运动相机阵列下的无位姿动态城市场景4D重建 | 空间感知与建图定位 | 4.12 | A | FULL |
| 9 | [2612.27517](https://arxiv.org/abs/2612.27517) SpatialXAI：VLM空间推理的机制解析与头部级KV压缩 | 感知与认知 | 4.12 | A | FULL |
| 10 | [2612.29449](https://arxiv.org/abs/2612.29449) AMoMo：以未来为查询的世界运动模型 | 生成与世界模型 | 4.12 | A | FULL |
| 11 | [2612.27560](https://arxiv.org/abs/2612.27560) TORVIC：RGB与事件相机被动6-DoF快速运动物体跟踪 | 空间感知与建图定位 | 4.07 | A | FULL |
| 12 | [2612.27679](https://arxiv.org/abs/2612.27679) Pantin：从连续表征预测3D关节运动结构 | 三维表征与渲染 | 4.05 | A | FULL |
| 13 | [2612.28722](https://arxiv.org/abs/2612.28722) ShapeFlow：持久拓扑与稠密对应的动态3D重建 | 三维表征与渲染 | 4.00 | A | FULL |
| 14 | [2612.28724](https://arxiv.org/abs/2612.28724) PAGE：锚点引导对应关系的场景生成与重建桥接 | 生成与世界模型 | 4.00 | A | FULL |
| 15 | [2612.29015](https://arxiv.org/abs/2612.29015) FORMA：3D人脸距离应保留形态还是形状 | 三维表征与渲染 | 4.00 | A | FULL |
| 16 | [2612.28516](https://arxiv.org/abs/2612.28516) Holo-former：无载波光栅的边缘端通用神经全息 | 器件触觉与系统 | 3.93 | A | FULL |
| 17 | [2612.28885](https://arxiv.org/abs/2612.28885) MoM：以2D街景地图为度量先验的大规模建图与定位 | 空间感知与建图定位 | 3.93 | A | FULL |
| 18 | [2612.28751](https://arxiv.org/abs/2612.28751) AnySole：视觉失效下的视触觉人体运动重建 | 化身与人体 | 3.92 | A | FULL |
| 19 | [2612.28941](https://arxiv.org/abs/2612.28941) LotusTea-Bench：视频世界模型交互诱导状态记忆基准 | 评测与数据 | 3.92 | A | FULL |
| 20 | [2612.27759](https://arxiv.org/abs/2612.27759) EgoDIA：长时第一人称视频诊断式拒答基准 | 感知与认知 | 3.90 | A | FULL |

> 仅列前 20 名（全 53 行见 7 维表；backfill-1219 3 篇单列不入表）。本表**非当日新论文排行**，是 12-19 批已评分内容的静态参考，不得作为本日「Top10」引用。

## 五、覆盖度校验（第 6 步）

| 关 | 本日 | 上一批（12-19）留痕 |
|---|---|---|
| 门① 同质去重 | **不适用**（0 候选） | symmetric 口径 **0.545**（legacy 0.462），watch **2 对**判读非同质，阈值 0.62 → PASS |
| 门② 方向覆盖 | **不适用**（0 候选） | **4 个 L1**（生成与世界模型 4 / 空间感知与建图定位 3 / 化身与人体 2 / 感知与认知 1），纯值即达、未回补 → PASS |
| 门③ 价值天花板 | **现算 baseline = 4.586**；`today_max=null`、`margin=null`、`blockbuster=false`、`s_awarded=false` | 12-19：4.40 vs 4.586，margin −0.186、`blockbuster=false` → 0 S |

**门③ 口径说明**：窗口为半开区间 [2026-11-21, 2026-12-21)，**不含今日**，并按 batch 剔除本次运行追加的批次（本日状态日无追加批次，`this_run_batches_excluded` 仅含占位的 `2026-12-21`）。**本次与上批同值 4.586**：Top10 集合未变 —— 窗口下界 11-20 → 11-21 滑出一日，11-20 批次 28 条（主批 25 + backfill-1120 3，最高 4.33 < 第 10 名 4.50）出窗，12-20 无新增条目，入窗数 1,325 → 1,297，均分不变；不是「未现算」。本日不授 S。

## 六、残差复核（第 3.5 步）

- **不适用**：状态日不产生 `data/nonxr_1221.json`，按口径**不补造** `residual_1221.json`（不构造无源清单）。
- 本日 RSS 七分类全空源，无任何 KW 命中需复核。
- 残差率近六真实批：3.99%（12-12）→ 2.16%（12-15）→ 2.75%（12-16）→ 3.07%（12-17）→ 4.0%（12-18）→ **2.35%**（12-19，12/510），连续 6 批低位（状态日 12-13 / 12-14 / 12-20 无值）；「不再新增召回通道、转优化精度」的判断继续成立（未触发「连续 3 日 rate > 12%」上报条件）。

## 七、附录

### 7.1 产物清单

- `papers/daily/2026-12-21/7dim-table.md`（上一批主批 53 篇前沿参考）、`run_log.md`
- `reports/XR-Daily-Report-2026-12-21.md`（本文件）
- `data/`：`probe_1221.json`、`audit_1221_days.json`、`audit_1221_alldays.json`、`newday_1221.json`（空）、`missed_prev_1221.json`（551）、`missed_new_1221.json`（空）、`check_prev1218_1221.json`、`verify_1221.json`、`gates_1221.json`
- registry **2,340 条未变更**；`papers/notes` **1,864** 未新增；总索引五处维护

### 7.2 失败 / 降级

- 无抓取失败、无限流、无全文降级（本日未抓全文）。

### 7.3 持续缺口

- **硬件显示侧（波导 / 可变焦 / Maxwellian / 光场 / 全息器件）连续多批无器件级发现**，维持周巡检，不在状态日重复登记。
- 发布形态（2026-12-15 起）：**渠道②（GitHub Pages）+ 渠道③（资料库 Page，node `0eBD76vDhz62bdyUlDMgqj`）双端同推**；本日发布结果见文末「发布状态」段。

## 八、发布状态（本批实测）

### 8.1 前端构建与自检

- `scripts/build_frontend.py` → `verified: {'papers': 2340, 'notes': 1864, 'batches': 116}`，与磁盘三计数一致；`BATCH_LABELS` 已补 `2026-12-21` 中文标签；输出 `web/xr-paper-hub.html` **11,673,471 bytes**（weekly 15 周同步，W38~W52）。
- 内联脚本抽块：block0（7,130,980 字符，JSON 数据块）`json.loads` 通过；block1/block2 `node --check` → **OK**。
- `scripts/smoke_hub.mjs`（自选空闲端口、独立 `--user-data-dir`）→ **PASS**：`DATA` = `DISK` = 2340/1864/116、weeks 15，`lastThree` = 2026-12-21 / 12-20 / 12-19，7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`。
- `scripts/tools/check_rules.py` → **PASS**（R1 73/73、R2 57/57、R3 缺失 0、R4 渠道口径一致、R5 无临时脚本残留）。
- `scripts/tools/health.py` → **无劣化**（新增核验脚本后各指标在基线内）。
- `python -m unittest discover -s tests` → **46 例 OK**（含新增 `test_default_today_is_data_driven` 回归例）。
- `scripts/check_release.py` → **exit 0 / N/A**（状态日）：G1 2340/1864/116 PASS；G2 `gates_1221.json` 状态日（0 新稿）门③ 不适用、窗口字段齐 PASS；G3 授 S=False / backfill 记 S=0 / 泄漏 0 PASS；R 不适用（未补造 `residual_1221.json`）；G5 批次表行 + 最后更新行 OK；**G6 全文清单 2,106 条 / .txt 2,106 一一对应** OK；自动记账 → `data/verdicts.jsonl` 共 **33 批**。

### 8.2 渠道②（GitHub Pages）—— 已发布并核验

| 项 | 值 |
|---|---|
| 首次推送 | commit `6e8428b`（2026-12-21：周一凌晨状态日 0 新稿（12-18 公告组复核 0 漏网免 backfill）+ 总索引维护 + 前端标签 + W52 周报）→ 增量 **28**、删除 0、未变 4,848 → 远端 main `eb043a77`；Deploy Pages run `50664715604` **success**；CI run `50664715546` **failure**（见下行） |
| CI 失败原因与修复 | 周报 `in_progress` 判定默认取**系统日期**：GitHub Actions 运行于 UTC 2026-12-20 18:42（= 北京时间 12-21 02:42），导致 W51 误判「进行中」、W52 误判「已结束」，与本地（UTC+8 12-21）生成的周报/dev 构建不一致 → `test_weekly.test_real_weeks` 报 W51/W52/Index 与数据不一致。**修复**：`scripts/lib/weekly.py::aggregate_weeks` 默认 `today` 改为**数据最新运行日**（`max(run_date)`，本批 = 2026-12-21），与机器时区无关；新增回归测试 `test_default_today_is_data_driven`。修复 commit `bf32aa0` |
| 修复后推送 | `push_to_github.py --incremental`：变更/新增 **5**、删除 **0**、未变 4,873 → 远端 main → **`0508140c`** |
| 工作流 | CI run `50665450001` **success**；Deploy Pages run `50665449850` **success** |
| 线上核验 | **HTTP 206**（Range 分块 12 段重组）、**11,673,471 bytes**（与本地 `equal_raw True`）、含 `id="hub-data"` 与 `const DATA` |
| md5 | 归一化 `meta.generated` 后线上 `65b6cc24…` = 本地 `65b6cc24…`（**EQ**） |
| 批次卡 | 共 116 卡；含 `2026-12-21`（状态日卡：`count=0 / avg=None / max=None / refPapers=53`）与 `2026-12-20`（`count=0 / refPapers=53`） |

### 8.3 渠道③（资料库 Page，复用 node）—— 已发布并核验

| 项 | 值 |
|---|---|
| 覆盖导入 | `import_html.py web/xr-paper-hub.html --node-block-id 0eBD76vDhz62bdyUlDMgqj` → `KS_IMPORT_OK`（**未新建节点**，链接恒定） |
| 发布 | `publish_page.py --node-id 0eBD76vDhz62bdyUlDMgqj` → `KS_PAGE_PUBLISH https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`（产物 version 23） |
| 链接核验 | `curl -L` → 裸链 **301** → `https://www.workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` 最终 **200**（6,331 bytes 外壳） |
| 产物核验 | 产物 **11,675,638 bytes** = 本地 11,673,471 + 平台注入 **2,167**；`DATA` 段 **7,130,980** 与本地逐字节相同且 JSON 判等 True；`DATA` 三计数 2340/1864/116 一致；含 `2026-12-21` 与 `2026-12-20` 卡 |

- 编辑态链接：`https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`；发布态链接：`https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`（跨端统一用后者）。双端（渠道② + 渠道③）均已核验通过。
