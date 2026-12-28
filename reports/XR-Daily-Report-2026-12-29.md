# XR 每日论文雷达 · 运行报告 · 2026-12-29（周二 02:30）

> **运行性质：状态日（0 新稿）· arXiv 圣诞假期公告顺延 + 公告时刻未到**。
> 12-25（周五）为 arXiv 圣诞假期无公告日；按 arXiv 官方博客 2026-11-25 公告（[Attention Authors: Temporary changes to announcement schedule due to end-of-year holidays](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)），**2026-12-24 14:00 ET 至 12-28 14:00 ET 间接收并接受的稿件，统一于 20:00 ET 12-28（周一）= 01:00 UTC 12-29（周二）= 09:00 北京时间 12-29 公告**。
> 本次运行时刻为北京时间 2026-12-29 02:30（= 18:30 UTC 12-28 = 13:30 ET 12-28），**早于该公告时刻约 6.5 小时**；listing 7 分类最新公告日**全部为 2026-12-25**，缓存穿透、`pastweek`、跨学科、API 逐日提交窗口、RSS、abs 抽检与官方公告全部互洽。
> 上一真实批（12-26 运行）已完整处理 12-25 公告组（主批 43 篇 + backfill-1226 9 篇），并同日补录 `backfill-1226-gap` 3 篇（外部周报 Top10 缺口，非公告组）。
> **本报告不含任何「当日新论文」、新评分或新 Top10**；第四节为文献库最新前沿参考表（12-26 主批 43 篇，逐行与 registry 一致）。

## 一、执行摘要

| 项 | 结果 |
|---|---|
| 新稿 | **0**（12-25 圣诞无公告；12-26/12-27 周末 `skipDays`；假期积压组 2026-12-29 09:00 北京时间才公告，晚于本次 02:30 运行） |
| 漏网 | **0**（12-25 组未入馆 408 篇，摘要覆盖 1.0000，KW 命中 30 篇全部已在 12-26 处置集合） |
| backfill | **无**（`backfill-1226-gap` 3 篇已于 12-26 补录完毕；本日无新增缺口） |
| registry | **2,675 条**（S43 / A1473 / B892 / C267），无变更 |
| 笔记 / daily | **2,174 / 130**（新增本日状态目录 1 个；状态日不新增当日 MOC，MOC 期次维持 62） |
| 门③ 现算参考 | **4.579**（窗口 [2026-11-29, 2026-12-29)、**1343 条入窗**、无本批追加批次） |
| S 级 | **0**（状态日不评新稿，不授 S） |
| 残差复核 | **不适用**（无 `nonxr_1229` 集合，按口径不补造 `residual_1229.json`） |

**一句话结论**：arXiv 圣诞假期公告顺延——12-24 14:00 ET 至 12-28 14:00 ET 的稿件要到 2026-12-29 09:00 北京时间才公告，本次 02:30 运行早约 6.5 小时，故仍为状态日。12-25 公告组 451 篇唯一稿已由 12-26 批消化 43 篇（另 `backfill-1226` 9 篇旧稿 + `backfill-1226-gap` 3 篇缺口补录），其余 **408 篇逐篇复核 0 漏网**；八路互证 + 官方假期公告确认本日无任何可处理公告组。**下一可处理窗口 = 2026-12-30（周三）02:30**（将首次看到 12-29 09:00 释放的假期积压合并组）。

## 二、漏网对账（第 1 步）

### 2.1 公告日头核验（目标窗口 ≥ 2026-12-26）

- 脚本 `scripts/audit_listing_1229.py`（7 分类 × `show=500` 单页，`declared≠got` 自动补页），**7/7 分类成功，exit 0**；守卫口径：分类不全即 `exit 2` 且不写 missed 文件（本次未触发）。
- 逐分类最新公告日 **2026-12-25**，槽位合计 **535**：cs.CV 153/153；cs.GR 8/8；cs.HC 28/28；cs.MM 5/5；cs.RO 89/89；cs.AI 240/240；eess.IV 12/12。
- `NEW_DAYS = [2026-12-26, 2026-12-27, 2026-12-28, 2026-12-29]` 四日 **`declared=None`、`got=0`**（7/7 分类一致）→ 无公告日段（`data/newday_1229.json` 为空，0 条）。
- 页面日组分布（槽位）：12-25 **535** · 12-24 561 · 12-23 359 · 12-22 320 · 12-21 58。

### 2.2 12-25 公告组完整性复核（验证上批处理完整性）

- 复采逐分类 **`declared=got`**（**535 槽位**；唯一论文 **451 篇**，与 12-26 运行逐项一致）。
- 已入馆 **43 篇**（= 12-26 主批）→ 未入馆 **408 = 451 − 43**。
- `scripts/check_prev1225_1229.py` 三条判据全部成立：
  - 408 篇 **全部出现在 `newday_1226`（451 唯一）**，`not_seen = 0`；
  - 408 篇 **全部落在处置集合**（`xr_pool_1226` 83 ∪ `nonxr_1226` 368 ∪ `old_replace_1226` 42 = 493），`not_disposed = 0`；
  - `missed & registry = 0`（无重复入馆口径错位）。
- 摘要级复核：摘要覆盖 **408/408 = 1.0000**（摘要取自 `data/raw/2026-12-26_all.jsonl` 773 条），摘要/标题级 KW 命中 **30 篇**，**全部已在 12-26 处置集合内** → **0 漏网**，`data/missed_xr_1229.json` 为空，**无需 backfill**。

## 三、数据源探测与多源互证（第 2 步）

| 源 | 结果 |
|---|---|
| `export.arxiv.org/api/query` | **200**（0.5 s / 2938 B） |
| `arxiv.org/api/query` | **200**（0.8 s / 2938 B，双主机均 200） |
| `cat:cs.CV` 降序前沿 `published` | **2026-12-24**（top-5 一致，最新 2026-12-24T18:59:57Z；即 12-25 公告组来源，已全部入馆或上批处置） |
| `submittedDate` 空窗核验 | 12-26 **0** / 12-27 **0** / 12-28 **0** / 12-29 **0**（cs.CV、cs.AI 共 8 查询，total 全 0） |
| listing（7 分类） | 最新日组 **2026-12-25**，四日 **无日组** |
| 缓存穿透 `recent?cb=1229a` | cs.CV **2026-12-25**（153 槽位） |
| `pastweek`（7 分类） | **7/7 = 2026-12-25**（CV 153 / GR 8 / HC 28 / MM 5 / RO 89 / AI 240 / IV 12） |
| 跨学科（math.AP / cs.CL / physics.optics） | **3/3 = 2026-12-25**（52 / 130 / 21 槽位） |
| RSS（`fetch_rss.py --no-filter`） | **`WROTE=0`、`OK_CATS=7/7`**（exit 0）：七分类全空源（cs.CV / cs.AI `lastBuildDate` Mon, 28 Dec 2026 05:00:00 +0000，skipDays 含 Sat/Sun），**无陈旧 feed** |
| 站点可读性抽检 | `arxiv.org/abs/2612.39901` **200 且含 Abstract 正文**（40,446 B） |
| arXiv 官方节假日公告 | 2026-11-25 博客：12-25 无公告；12-24 14:00 ET–12-28 14:00 ET 稿件于 20:00 ET 12-28（01:00 UTC 12-29）公告 |

**判定**：listing 日期头 / 缓存穿透 / `pastweek` / 跨学科 / API 双主机前沿 / API `submittedDate` 逐日 / RSS / abs 抽检**八路互证**一致，且与 arXiv 官方假期公告互洽 → **无可处理公告组，非本机或代理故障**。

### 3.1 RSS 状态说明

- 本日 RSS 七分类全部 **0 条目**（`fetch_rss.py` `WROTE=0`、`OK_CATS=7/7`；probe cs.CV `items=0`，cs.AI `empty_source=true`，`lastBuildDate` 停在 Mon, 28 Dec 2026 05:00 UTC）。
- 即：RSS 本日**不含任何信息量**（既无新公告，也无旧 feed 重戳），不产生候选，也**不存在**把旧稿误计新稿的风险。
- 因此本日结论完全依赖 listing + API + abs + 官方公告，均已独立成立，非单一数据源推断。

### 3.2 时序与假期排期说明

- arXiv 官方博客（2026-11-25）明确：**2026-12-25（周五）无公告**；**2026-12-24 14:00 ET 至 2026-12-28 14:00 ET 间接收并接受的稿件，于 20:00 ET 2026-12-28（周一）公告**——换算为 **01:00 UTC 2026-12-29 = 09:00 北京时间 2026-12-29**。
- 本次运行 2026-12-29 02:30 北京时间 = 2026-12-28 18:30 UTC = 2026-12-28 13:30 ET，**早于公告时刻约 6.5 小时**；12-26/12-27 为周末 `skipDays`，12-28 无独立公告（圣诞顺延），故 listing 所有分类仍停在 12-25。
- **下一可处理窗口 = 2026-12-30（周三）02:30**：届时 12-29 09:00 北京时间释放的假期积压合并组已可见；该组覆盖 12-24 14:00 ET 至 12-28 14:00 ET 间接受的稿件，规模可能显著大于单日组，抓取时须按 `declared≠got` 自动补页。
- 另：**2027-01-01（周五）为新年假期无公告**，2026-12-31 14:00 ET 至 2027-01-04 14:00 ET 间稿件于 2027-01-04 20:00 ET 公告，跨年排期已记录，届时按同一口径顺延。

## 四、文献库最新前沿参考（12-25 公告批次 · 主批 43 篇 · 非当日新拉取）

> 12-26 批次：S0 / A25 / B15 / C3，均值 3.610（中位 3.65）；全文 **41 × L0/FULL + 2 × L1/PARTIAL**（主批 43 篇）；门③ **4.28 vs 4.586**（margin −0.306、`blockbuster=false`）→ 非重磅日、0 篇 S，1 篇 ≥4.20 记 **A†**（2612.41148 I,ERICA 4.28）；另 `backfill-1226` 9 篇（A9，最高 4.50 三篇并列 2507.12462 / 2511.10647 / 2605.13794，4 篇达 S 线按口径记 A）、`backfill-1226-gap` 3 篇（2611.36051 3.85 A / 2612.22218 3.85 A / 2612.20092 3.12 B）。完整 7 维见 [`papers/daily/2026-12-29/7dim-table.md`](../papers/daily/2026-12-29/7dim-table.md)。

| # | 论文 | L1 | 分值 | 档 | 证据 |
|---:|---|---|---:|---|---|
| 1 | [2612.41148](https://arxiv.org/abs/2612.41148) I,ERICA：全双工VR具身对话数字人 | 人机交互与界面 | 4.28 | A† | FULL |
| 2 | [2612.39901](https://arxiv.org/abs/2612.39901) LiZARD：概率隐式LiDAR建图 | 空间感知与建图定位 | 4.15 | A | FULL |
| 3 | [2612.39800](https://arxiv.org/abs/2612.39800) Parts2Sim：自回归仿真就绪资产 | 生成与世界模型 | 4.05 | A | FULL |
| 4 | [2612.40376](https://arxiv.org/abs/2612.40376) PercepTune：感知引导图形代码搜索 | 三维表征与渲染 | 4.05 | A | FULL |
| 5 | [2612.41456](https://arxiv.org/abs/2612.41456) Uspace：原生MLLM流式空间推理重建 | 感知与认知 | 4.05 | A | FULL |
| 6 | [2612.40687](https://arxiv.org/abs/2612.40687) 前馈4DGS：KV缓存+误差引导紧凑化 | 三维表征与渲染 | 4.00 | A | FULL |
| 7 | [2612.40834](https://arxiv.org/abs/2612.40834) WorldPACE：物理对齐的世界模型后训练 | 生成与世界模型 | 4.00 | A | FULL |
| 8 | [2612.40950](https://arxiv.org/abs/2612.40950) SIFT-4D：真实视频选择性迁移4D重建 | 三维表征与渲染 | 4.00 | A | FULL |
| 9 | [2612.39900](https://arxiv.org/abs/2612.39900) SpecGS：单卡高效城市级3DGS重建 | 三维表征与渲染 | 3.85 | A | FULL |
| 10 | [2612.40637](https://arxiv.org/abs/2612.40637) IPS：分段刚体运动平均的时序一致深度 | 空间感知与建图定位 | 3.85 | A | FULL |
| 11 | [2612.41122](https://arxiv.org/abs/2612.41122) HyViGS：混合GS-SLAM高效建图 | 空间感知与建图定位 | 3.85 | A | FULL |
| 12 | [2612.41130](https://arxiv.org/abs/2612.41130) FORA：跨帧高斯预算分配驾驶重建 | 三维表征与渲染 | 3.85 | A | FULL |
| 13 | [2612.41293](https://arxiv.org/abs/2612.41293) WorldGPT：几何锚定可重访视频合成 | 生成与世界模型 | 3.85 | A | FULL |
| 14 | [2612.41443](https://arxiv.org/abs/2612.41443) PixRenderer：无VAE流式渲染 | 三维表征与渲染 | 3.85 | A | FULL |
| 15 | [2612.39975](https://arxiv.org/abs/2612.39975) PhysFauna：跨物种四足世界系动作 | 化身与人体 | 3.80 | A | FULL |
| 16 | [2612.40339](https://arxiv.org/abs/2612.40339) MoDo：多普勒校正动态高斯驾驶场景运动 | 三维表征与渲染 | 3.77 | A | FULL |
| 17 | [2612.39846](https://arxiv.org/abs/2612.39846) SCExam：VLM原生度量空间编码基准 | 评测与数据 | 3.70 | A | FULL |
| 18 | [2612.40170](https://arxiv.org/abs/2612.40170) EpiFine：极线引导度量相对位姿回归 | 空间感知与建图定位 | 3.70 | A | FULL |
| 19 | [2612.41351](https://arxiv.org/abs/2612.41351) Allo3DLM：无视频环境感知动作描述 | 感知与认知 | 3.70 | A | FULL |
| 20 | [2612.41441](https://arxiv.org/abs/2612.41441) RetakeBench：极端视角动态重拍评测 | 三维表征与渲染 | 3.70 | A | FULL |

> 仅列前 20 名（全 43 行见 7 维表；`backfill-1226` 9 篇与 `backfill-1226-gap` 3 篇单列不入表）。本表**非当日新论文排行**，是 12-26 批已评分内容的静态参考，不得作为本日「Top10」引用。

## 五、覆盖度校验（第 6 步）

| 关 | 本日 | 最近真实批（12-26）留痕 |
|---|---|---|
| 门① 同质去重 | **不适用**（0 候选） | symmetric 口径 **0.500**（legacy 0.368），watch **6 对**判读非同质，阈值 0.62 → PASS |
| 门② 方向覆盖 | **不适用**（0 候选） | **5 个 L1**（三维表征与渲染 4 / 空间感知与建图定位 2 / 生成与世界模型 2 / 人机交互与界面 1 / 感知与认知 1），纯值即达、未回补 → PASS |
| 门③ 价值天花板 | **现算 baseline = 4.579**；`today_max=null`、`margin=null`、`blockbuster=false`、`s_awarded=false` | 12-26：4.28 vs 4.586，margin −0.306、`blockbuster=false` → 0 S |

**门③ 口径说明**：窗口为半开区间 [2026-11-29, 2026-12-29)，**不含今日**，并按 batch 剔除本次运行追加的批次（本日状态日无追加批次，`this_run_batches_excluded` 仅含占位的 `2026-12-29`）。**本次 4.579 与上批（12-28）4.579 持平**：窗口下界 11-28 → 11-29，但 11-28 为周六、registry 无 date=2026-11-28 条目出窗（0 条）；同时 12-28 与 12-29 日期均无入馆条目（0 条）→ 1343 − 0 + 0 = 1343 条入窗，Top10 集合与均分不变。本日不授 S。

## 六、残差复核（第 3.5 步）

- **不适用**：状态日不产生 `data/nonxr_1229.json`，按口径**不补造** `residual_1229.json`（不构造无源清单）。
- 本日 RSS 七分类全空源，无任何 KW 命中需复核。
- 残差率近六真实批：2.35%（12-19，12/510）→ 3.41%（12-22，14/410）→ 2.79%（12-23，26/932）→ 1.58%（12-24，7/443）→ 3.01%（12-25，12/399）→ **2.17%**（12-26，8/368），连续低位（状态日 12-20 / 12-21 / 12-27 / 12-28 / 12-29 无值）；「不再新增召回通道、转优化精度」的判断继续成立（未触发「连续 3 日 rate > 12%」上报条件）。

## 七、附录

### 7.1 产物清单

- `papers/daily/2026-12-29/7dim-table.md`（上一批主批 43 篇前沿参考）、`run_log.md`
- `reports/XR-Daily-Report-2026-12-29.md`（本文件）
- `data/`：`probe_1229.json`、`verify_1229.json`、`rss_1229.json`、`gates_1229.json`、`audit_1229_days.json`、`audit_1229_alldays.json`、`newday_1229.json`（空）、`missed_prev_1229.json`（408）、`missed_new_1229.json`（空）、`check_prev1225_1229.json`
- registry **2,675 条未变更**；`papers/notes` **2,174** 未新增；总索引五处维护

### 7.2 失败 / 降级

- 无抓取失败、无限流、无全文降级（本日未抓全文）。

### 7.3 持续缺口

- **硬件显示侧（波导 / 可变焦 / Maxwellian / 光场 / 全息器件）连续多批无器件级发现**，维持周巡检，不在状态日重复登记。
- 发布形态（2026-12-15 起）：**渠道②（GitHub Pages）+ 渠道③（资料库 Page，node `0eBD76vDhz62bdyUlDMgqj`）双端同推**；本日发布结果见文末「发布状态」段。

## 八、发布状态（本批实测）

### 8.1 前端构建与自检

- `scripts/build_frontend.py` → `verified: {'papers': 2675, 'notes': 2174, 'batches': 130}`，与磁盘三计数一致；`BATCH_LABELS` 已补 `2026-12-29` 中文标签；输出 `web/xr-paper-hub.html` **13,104,434 bytes**（weekly 16 周同步：W38–W53；W53 周报随状态日刷新为「主批运行日 2 / 0 新稿 2」，`XR-Weekly-Index.md` 同步）。
- 内联脚本抽块：block0（8,023,513 字符，JSON 数据块）`json.loads` 通过；block1/block2 `node --check` → **OK**。
- `scripts/smoke_hub.mjs`（自选空闲端口 9663、独立 `--user-data-dir`）→ **PASS**：`DATA` = `DISK` = 2675/2174/130、weeks 16，`lastThree` = 2026-12-29 / 12-28 / 12-27，7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`。
- `scripts/tools/check_rules.py` → **PASS**（R1 73/73、R2 57/57、R3 缺失 0、R4 渠道口径一致、R5 无临时脚本残留）。
- `scripts/tools/health.py` → **无劣化**（hub_html_bytes 13,104,434、py_files 848）。
- `python -m unittest discover -s tests` → **50 例 OK**；`scripts/build_weekly.py --check` → **PASS**（16 周 W38–W53）；`scripts/check_audit_guard.py` → **PASS**（62 份审计脚本 / 违规 0）。
- `scripts/check_release.py` → **exit 0 / N/A**（状态日）：G1 2675/2174/130 PASS；G2 `gates_1229.json` 状态日（0 新稿）门③ 不适用、窗口字段齐 PASS；G3 授 S=False / backfill 记 S=0 / 泄漏 0 PASS；R 不适用（未补造 `residual_1229.json`）；G5 批次表行 + 最后更新行 OK；**G6 全文清单 2,441 条 / .txt 2,441 一一对应** OK；自动记账 → `data/verdicts.jsonl` 共 **41 批**（本批 verdict N/A、status_day=true）。

### 8.2 渠道②（GitHub Pages）—— 已发布并核验

| 项 | 值 |
|---|---|
| 私有仓（全量备份） | `push_to_github.py --repo xr-paper-radar-private --incremental`：变更/新增 **27**、删除 0、未变 5,589（远端 blob **5,616**，`gh api git/trees?recursive=1` 复核）→ 远端 main **`a21bf57f`** |
| 公开仓（Pages 子集） | `push_pages_subset.py`：2,682 文件 / 19.57 MB；变更/新增 **7**、删除 0、未变 2,675（远端 blob **2,682**，`gh api git/trees?recursive=1` 复核）→ 远端 main **`324818b1`** |
| 工作流 | Deploy Pages run `52360505045` **success**（37 s，head `324818b1`；公开仓无 CI） |
| 线上核验 | **HTTP 206**（Range 分块 13 段重组）、**13,104,434 bytes**（与本地 `equal_raw True`）、含 `id="hub-data"` 与 `const DATA` |
| md5 | 归一化 `meta.generated` 后线上 `bcc6f219a874799d3b918ad4687a6c94` = 本地同值（**EQ**） |
| 批次卡 | 共 130 卡；含 `2026-12-29`（状态日卡：`count=0 / avg=None / max=None / refPapers=43`）、`2026-12-28`（状态日卡：`count=0 / refPapers=43`）与 `2026-12-27`（状态日卡：`count=0 / refPapers=43`） |

### 8.3 渠道③（资料库 Page，复用 node）—— 已发布并核验

| 项 | 值 |
|---|---|
| 覆盖导入 | `import_html.py web/xr-paper-hub.html --node-block-id 0eBD76vDhz62bdyUlDMgqj` → `KS_IMPORT_OK`（**未新建节点**，链接恒定） |
| 发布 | `publish_page.py --node-id 0eBD76vDhz62bdyUlDMgqj` → `KS_PAGE_PUBLISH https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` |
| 链接核验 | `curl -L` → 裸链 **301** → `https://www.workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` 最终 **200**（GET 6,201 bytes 外壳） |
| 产物核验 | 产物 **13,106,601 bytes** = 本地 13,104,434 + 平台注入 **2,167**；`DATA` 段 **8,023,513** 字符与本地逐字节相同且 JSON 判等 True；`DATA` 三计数 2675/2174/130 一致；含 `2026-12-29`（count=0 / refPapers=43）与 `2026-12-28` 卡 |

- 编辑态链接：`https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`；发布态链接：`https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`（跨端统一用后者）。双端（渠道② + 渠道③）均已核验通过。
