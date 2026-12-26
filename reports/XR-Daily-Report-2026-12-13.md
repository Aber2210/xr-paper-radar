# XR 每日论文雷达 · 运行报告 · 2026-12-13（周日 02:30）

> **运行性质：状态日（0 新稿）· 周末 `skipDays` 且早于公告时刻**。
> listing 7 分类实测最新公告日**全部为 2026-12-11（周五）**：12-12（周六）/ 12-13（周日）为 arXiv `skipDays` 周末节律；周日公告组按 00:00 UTC = 08:00 北京时间释放，**晚于本次 02:30 运行时刻约 5.5 小时**。
> 上一批（12-12 运行）已完整处理 12-11 公告组（52 篇）。
> **本报告不含任何「当日新论文」、新评分或新 Top10**；第四节为文献库最新前沿参考表（52 篇，逐行与 registry 一致）。

## 一、执行摘要

| 项 | 结果 |
|---|---|
| 新稿 | **0**（12-12 周六 / 12-13 周日 `skipDays`；周日公告时刻 08:00 晚于 02:30 运行） |
| 漏网 | **0**（12-11 组未入馆 433 篇，摘要覆盖 1.0000，KW 命中 35 篇全部已在 12-12 处置集合） |
| backfill | **无** |
| registry | **2,040 条**（S33 / A1086 / B713 / C208），无变更 |
| 笔记 / daily | **1,598 / 104**（新增本日状态目录 1 个） |
| 门③ 现算参考 | **4.537**（窗口 [2026-11-13, 2026-12-13)、**1133 条入窗**、无本批追加批次） |
| S 级 | **0**（状态日不评新稿，不授 S） |
| 残差复核 | **不适用**（无 `nonxr_1213` 集合，按口径不补造 `residual_1213.json`） |

**一句话结论**：连续第 5 个真实批次（12-08~12-12）之后的首个状态日。12-11 公告组 485 篇唯一稿已由 12-12 批消化 52 篇，其余 **433 篇逐篇复核 0 漏网**；八路互证确认本日无任何可处理公告组。**下一可处理窗口 = 2026-12-15（周二）02:30**（周一组 08:00 释放，晚于 12-14 的 02:30 调度）。

## 二、漏网对账（第 1 步）

### 2.1 公告日头核验（目标窗口 ≥ 2026-12-12）

- 脚本 `scripts/audit_listing_1213.py`（7 分类 × `show=500` 单页，`declared≠got` 自动补页），**7/7 分类成功，exit 0**；守卫口径：分类不全即 `exit 2` 且不写 missed 文件（本次未触发）。
- 逐分类最新公告日 **2026-12-11**，槽位合计 **601**：cs.CV 208/208；cs.GR 11/11；cs.HC 18/18；cs.MM 3/3；cs.RO 94/94；cs.AI 260/260；eess.IV 7/7。
- `NEW_DAYS = [2026-12-12, 2026-12-13]` 两日 **`declared=None`、`got=0`**（7/7 分类一致）→ 无公告日段（`data/newday_1213.json` 为空，0 条）。
- 页面日组分布（槽位）：12-11 **601** · 12-10 652 · 12-09 225 · 12-08 325 · 12-07 41。

### 2.2 12-11 公告组完整性复核（验证上批处理完整性）

- 复采逐分类 **`declared=got`**（**601 槽位**；唯一论文 **485 篇**，与 12-12 运行逐项一致）。
- 已入馆 **52 篇**（= 12-12 主批，本组无库内 cross 混入）→ 未入馆 **433 = 485 − 52**。
- `scripts/check_prev1211_1213.py` 三条判据全部成立：
  - 433 篇 **全部出现在 `newday_1212`（485 唯一）**，`not_seen = 0`；
  - 433 篇 **全部落在处置集合**（`xr_pool_1212` 84 ∪ `nonxr_1212` 401 ∪ `old_replace_1212` 22），`not_disposed = 0`；
  - `missed & registry = 0`（无重复入馆口径错位）。
- 摘要级复核：摘要覆盖 **433/433 = 1.0000**（摘要取自 `data/raw/2026-12-12.jsonl` 741 条），摘要/标题级 KW 命中 **35 篇**，**全部已在 12-12 处置集合内** → **0 漏网**，`data/missed_xr_1213.json` 为空，**无需 backfill**。

## 三、数据源探测与多源互证（第 2 步）

| 源 | 结果 |
|---|---|
| `export.arxiv.org/api/query` | **200**（0.3 s） |
| `arxiv.org/api/query` | **200**（0.9 s，双主机均 200） |
| `cat:cs.CV` 降序前沿 `published` | **2026-12-10**（top-5 一致；即 12-11 公告组的提交日，已全部入馆） |
| `submittedDate` 空窗核验 | 12-12 **0** / 12-13 **0**（cs.CV、cs.AI 各两查，total 全 0） |
| listing（7 分类） | 最新日组 **2026-12-11**，两日 **无日组** |
| 缓存穿透 `recent?cb=1213a` | cs.CV **2026-12-11**（208 槽位） |
| `pastweek`（7 分类） | **7/7 = 2026-12-11** |
| 跨学科（math.AP / cs.CL / physics.optics） | **3/3 = 2026-12-11** |
| RSS（`fetch_rss.py`） | `OK_CATS=7/7`、`WROTE=13`；6 分类 0 条目，cs.AI 403 条 **`cur_only=0` → 陈旧 feed** |
| 站点可读性抽检 | `arxiv.org/abs/2612.16144` **200 且含 Abstract 正文** |

**判定**：listing 日期头 / 缓存穿透 / `pastweek` / 跨学科 / API 双主机前沿 / API `submittedDate` 逐日 / RSS / abs 抽检**八路互证**一致 → **无可处理公告组，非本机或代理故障**。

### 3.1 RSS 陈旧 feed 的具体判据（本批唯一需要注意的假信号）

- `fetch_rss.py` 报 `WROTE=13`，若只看条目数会误判「有新公告」。实际：cs.AI 403 条 `pubDate` **全部**为 `Sat, 12 Dec 2026 00:00:00 -0500`（= 12-12 05:00 UTC），`lastBuildDate` 同为 12-12 05:00 UTC；
- 与上一批 `data/raw/2026-12-12.jsonl`（741 条）做 `base_id` 集合比较：**`cur_only = 0`** → 403 条全部 ⊂ 上批集合，判**陈旧 feed**；
- 其余 6 分类 `0` 条目属正常 `skipDays` 空源。**结论：今日 RSS 无任何新公告信息量**。

### 3.2 时序说明

- arXiv `skipDays` 含周六、周日 → 周末不产生公告日组；周五（12-11）组已由 12-12 运行处理完毕。
- 周日（12-13）若上游仍有公告，其释放时刻为 00:00 UTC = 08:00 北京时间，晚于本次 02:30。
- 因此「12-12 / 12-13 周末提交 + 12-14 周一提交」预计在 **周一 08:00 释放**，而 12-14 的 02:30 调度仍早于该时刻 → **实际可处理窗口为 2026-12-15（周二）02:30**。

## 四、文献库最新前沿参考（12-11 公告批次 · 52 篇 · 非当日新拉取）

> 12-12 批次：S0 / A33 / B15 / C4，均值 3.711；全文 **48 × L0/FULL + 4 × L1/PARTIAL**；门③ **4.42 vs 4.537**（margin −0.117、`blockbuster=false`）→ 非重磅日、0 篇 S，4 篇 ≥4.20 记 **A†**。完整 7 维见 [`papers/daily/2026-12-13/7dim-table.md`](../papers/daily/2026-12-13/7dim-table.md)。

| # | 论文 | L1 | 分值 | 档 | 证据 |
|---:|---|---|---:|---|---|
| 1 | [2612.16139](https://arxiv.org/abs/2612.16139) MirR3R：让前馈 3D 重建理解镜面反射 | 空间感知与建图定位 | 4.42 | A† | FULL |
| 2 | [2612.17342](https://arxiv.org/abs/2612.17342) MAGE：用偶然标尺解锁度量几何估计 | 空间感知与建图定位 | 4.35 | A† | FULL |
| 3 | [2612.17162](https://arxiv.org/abs/2612.17162) DONK：具生成式世界状态的多玩家世界模型 | 生成与世界模型 | 4.27 | A† | FULL |
| 4 | [2612.15683](https://arxiv.org/abs/2612.15683) FORM-HOI：大规模 4D 人-物交互数据集与无标记管线 | 评测与数据 | 4.22 | A† | FULL |
| 5 | [2612.15958](https://arxiv.org/abs/2612.15958) AnchorPoser：以噪声可穿戴信号实时生成室内化身视频 | 化身与人体 | 4.15 | A | FULL |
| 6 | [2612.16972](https://arxiv.org/abs/2612.16972) 像奇异博士那样思考：在潜世界-动作模型中对想象未来做边缘化 | 生成与世界模型 | 4.15 | A | FULL |
| 7 | [2612.17239](https://arxiv.org/abs/2612.17239) UpMimic：异构运动与多样体型的统一物理接地 | 化身与人体 | 4.15 | A | FULL |
| 8 | [2612.17232](https://arxiv.org/abs/2612.17232) EfficientStream：移动端实时流式视频理解 | 器件触觉与系统 | 4.08 | A | FULL |
| 9 | [2612.15965](https://arxiv.org/abs/2612.15965) 潜注意力模型：几何基础模型的自监督表征学习 | 三维表征与渲染 | 4.07 | A | FULL |
| 10 | [2612.16380](https://arxiv.org/abs/2612.16380) VPT：面向 6D 位姿估计的歧义感知体素对应 | 空间感知与建图定位 | 4.07 | A | FULL |
| 11 | [2612.17158](https://arxiv.org/abs/2612.17158) Dwell3R：带持久时空记忆的流式 4D 人-场景重建 | 空间感知与建图定位 | 4.07 | A | FULL |
| 12 | [2612.17335](https://arxiv.org/abs/2612.17335) ReMemSplat：带 token 记忆检索的前馈长序列流式 3D 高斯泼溅 | 三维表征与渲染 | 4.07 | A | FULL |
| 13 | [2612.16161](https://arxiv.org/abs/2612.16161) SCALE3D：超越房间尺度的室内真实场景数据集与基准 | 评测与数据 | 4.02 | A | FULL |
| 14 | [2612.16551](https://arxiv.org/abs/2612.16551) RayCal：从野外视频标定任意中心相机的一般光线模型 | 空间感知与建图定位 | 4.00 | A | FULL |
| 15 | [2612.16897](https://arxiv.org/abs/2612.16897) WarpVox：回环闭合后以观测引导可变形体素图高效修正 TSDF | 空间感知与建图定位 | 4.00 | A | FULL |
| 16 | [2612.16033](https://arxiv.org/abs/2612.16033) 答案在内部：从世界模型自身的雅可比推断隐藏物理 | 生成与世界模型 | 3.97 | A | FULL |
| 17 | [2612.16199](https://arxiv.org/abs/2612.16199) FreeMotion：零参数代数编码的运动表征是否真正捕捉到运动 | 化身与人体 | 3.97 | A | FULL |
| 18 | [2612.16863](https://arxiv.org/abs/2612.16863) VideoSRC：视频扩散模型自渲染条件预测自身相机运动所需深度 | 生成与世界模型 | 3.92 | A | FULL |
| 19 | [2612.16990](https://arxiv.org/abs/2612.16990) PersistentMem：长时视频世界模型的持续 3D 记忆 | 生成与世界模型 | 3.92 | A | FULL |
| 20 | [2612.17011](https://arxiv.org/abs/2612.17011) KeepSign：遮挡与模糊下保留手语中的手动与非手动线索 | 化身与人体 | 3.92 | A | FULL |

> 仅列前 20 名（全 52 行见 7 维表）。本表**非当日新论文排行**，是 12-12 批已评分内容的静态参考，不得作为本日「Top10」引用。

## 五、覆盖度校验（第 6 步）

| 关 | 本日 | 上一批（12-12）留痕 |
|---|---|---|
| 门① 同质去重 | **不适用**（0 候选） | symmetric 口径 **0.385**（legacy 0.294），watch **0 对**，阈值 0.62 → PASS |
| 门② 方向覆盖 | **不适用**（0 候选） | **6 个 L1**，任一 ≤4 篇，未回补 → PASS |
| 门③ 价值天花板 | **现算 baseline = 4.537**；`today_max=null`、`margin=null`、`blockbuster=false`、`s_awarded=false` | 12-12：4.42 vs 4.537，margin −0.117、`blockbuster=false` → 0 S |

**门③ 口径说明**：窗口为半开区间 [2026-11-13, 2026-12-13)，**不含今日**，并按 batch 剔除本次运行追加的批次（本日状态日无追加批次，`this_run_batches_excluded` 仅含占位的 `2026-12-13`）。**本次与上批同值 4.537 属巧合**：窗口自 12-12 滑至 12-13 时，出窗（11-12）与入窗（12-12 批 52 条）均未改变 Top10 集合，故均分不变 —— 不是「未现算」。本日不授 S。

## 六、残差复核（第 3.5 步）

- **不适用**：状态日不产生 `data/nonxr_1213.json`，按口径**不补造** `residual_1213.json`（不构造无源清单）。
- 今日 RSS 的 13 条 KW 命中全部来自 cs.AI 陈旧 feed（12-11 组），已在 12-12 批处置，**未计入今日候选**。
- 残差率近六批：5.09% → 4.80% → 7.36% → 4.16% → 2.73% → **4.0%**，连续 5 批低位；「不再新增召回通道、转优化精度」的判断继续成立（未触发「连续 3 日 rate > 12%」上报条件）。

## 七、附录

### 7.1 产物清单

- `papers/daily/2026-12-13/7dim-table.md`（上一批 52 篇前沿参考）、`run_log.md`
- `reports/XR-Daily-Report-2026-12-13.md`（本文件）
- `data/`：`probe_1213.json`、`audit_1213_days.json`、`audit_1213_alldays.json`、`newday_1213.json`（空）、`missed_prev_1213.json`（433）、`missed_new_1213.json`（空）、`check_prev1211_1213.json`、`verify_1213.json`、`gates_1213.json`
- registry **2,040 条未变更**；`papers/notes` **1,598** 未新增；总索引五处维护
- **当日后续（非流水线会话）**：`data/fulltext/_manifest.json` 归一后 **1,806 条**（`source`→`url` 1,387 条、78 条残缺补全、97 条补 `fetched`）；
  新增 `scripts/normalize_manifest.py`；修正 `scripts/backfill_manifest.py`（头部映射 + 派生文件跳过 + 原子写）；
  `scripts/check_release.py` 新增 **G6** 硬门；`STATUS.md` 更正 C-25 归因并新增 O-19；自动化 prompt 新增条款 13
- **冷备产物**：新增 `scripts/backup_fulltext.py` → `backups/fulltext-20261213-1721.zip`（48.5 MB）+ 同名 `.json` 元数据
  （`backups/` 已加 `.gitignore`，不进版本库）；已上传 GitHub Release `backup-fulltext-20261213`

### 7.2 失败 / 降级

- 无抓取失败、无限流、无全文降级（本日未抓全文）。
- `scripts/verify_1213.py` 首跑 `KeyError: 'id'`（RSS jsonl 用 `base_id`/`arxiv_id`），修正字段解析后重跑通过；该缺陷不影响任何结论（仅影响陈旧 feed 判定脚本的一次性执行）。

### 7.3 持续缺口

- **硬件显示侧（波导 / 可变焦 / Maxwellian / 光场 / 全息器件）连续 40+ 批无器件级破冰**，维持周巡检，不在状态日重复登记。
- 渠道①（WorkBuddy 站点托管）工具仍不在工具集，站点 URL 每次运行现测；本日按降级口径走渠道③。

### 7.4 发布记录

**构建**：`scripts/build_frontend.py` → `verified: {'papers': 2040, 'notes': 1598, 'batches': 104}`，与磁盘三计数一致；
产出 `web/xr-paper-hub.html` 13,699.1 KB（本地 14,027,898 bytes）。两块内联 `<script>` 抽出后 `node --check` → `SYNTAX_OK`。

**冒烟**：`scripts/smoke_hub.mjs`（未指定端口 → 9400–9999 自选空闲口 + 独立 `--user-data-dir`）→ `SMOKE: PASS`；
`DISK` 与 `DATA` 均为 **2040 / 1598 / 104**，104 张每日卡、`lastThree` 含 `2026-12-13`、
7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`。

**渠道②（GitHub Pages，本日实际推送 6 次）**：均为 `push_to_github.py --incremental`（走 Git Data API 重建 commit，
故**远端 sha ≠ 本地 sha 属正常**）。核验用 `gh api repos/Aber2210/xr-paper-radar/commits`，**不可用 `git log origin/main..HEAD`**
（github.com 主机被沙箱拦截、本地无 `origin/main` ref，该命令返回空是假象）：

| # | 远端 sha | UTC | 北京 | 本地 commit | 内容 |
|---|---|---|---|---|---|
| 1 | `61291d45` | 12-12 18:42:37Z | 12-13 02:42 | `fb24a86` | 周日状态日（0 新稿）· 12-11 组复采 0 漏网 · 门③ 现算 4.537 |
| 2 | `d5c0cd8e` | 12-12 18:48:35Z | 12-13 02:48 | `64fbb67` | STATUS/报告发布记录回填 |
| 3 | `b0edd362` | 12-12 18:50:41Z | 12-13 02:50 | `21288dd` | 补 `append_memory_1213.py` |
| 4 | `10b06043` | 12-13 08:21:49Z | 12-13 16:21 | `2972036` | **全文清单回填（360 → 1,806），关闭 O-15** |
| 5 | `23537de4` | 12-13 09:22:54Z | 12-13 17:22 | `2bc2e63`+`46488bf` | 清单字段归一 + G6 硬门 + 报告回填 + 冷备脚本与快照 + 三个小瑕疵 |
| 6 | `5293ba33` | 12-13 09:50:56Z | 12-13 17:50 | `6d7b3ac` | O-19 闭环（冷备上传 Release）+ 线上字节级核验 |

第 1 次推送变更/新增 **25**、删除 0、未变 4,018 → push 事件自动触发 `deploy-pages.yml` run **`49011628208` success**。
第 2–6 次只改 `data/`、`scripts/`、`STATUS.md`/`reports/`，**不触碰 `web/xr-paper-hub.html`**，故线上产物不变。
push 事件仍逐次触发部署（`10b06043` → run `49086647378`；`23537de4` → run `49092304306` 与 `49092366332`；
`5293ba33` → run `49094917732`），**全部 completed/success**。

**线上产物字节级核验（当日晚间复核）**：Range 分段下载 **14,027,160 bytes**、md5(LF 归一)
`f4d8212a7c1820b366284d75c762c910`、含 `const DATA` 与 `2026-12-13` —— 与第 1 次推送后的核验结果**逐字一致**。
另用 `git hash-object` 与 `gh api .../contents/web/xr-paper-hub.html` 比对 blob sha（`79b762e0…8362`），
本地与远端一致 → 推送前后前端文件未变动。

**渠道③（资料库 Page，降级路径，已发布）**：复用既有 node `0eBD76vDhz62bdyUlDMgqj`（**未新建节点**，分享链接恒定）→
`import_html.py --node-block-id` 覆盖 → `publish_page.py` →
发布态 `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**（跟随 301 → `www.workbuddy.link`）；
产物 `https://workbuddy-space-static.codebuddy.work/page/0eBD76vDhz62bdyUlDMgqj/s7L9xAYHpX2h/xr-paper-hub.html`
带 `Referer` 下载 **200 / 14,029,815 bytes**、`DATA` 段长度 **2,285,514**（与本地一致）、`DATA` 三计数 **2,040 / 1,598 / 104**、含 `2026-12-13`。
（整文件比本地多 1,917 字符，经比对为平台注入的 `data-page-node-id` 编辑属性，非内容差异。）
编辑态：`https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`。

**渠道①（WorkBuddy 站点托管）**：`workbuddy_sites_deploy` 仍不在工具集中；域名 `https://xr-paper-hub.app.workbuddy.host/`
本批**复测仍 403 / 3,174 bytes** → 如实记「**渠道①不可用（累计第 54 批挂账）**」，**未声称已发布**；
WorkBuddy 侧发布由渠道③ 承担。

### 7.5 全文清单修复（O-15 → C-25，本日关闭）

**现象**：`data/fulltext/_manifest.json` 只剩 **360 条**，而 `data/fulltext/` 下有 **1,812 份 .txt**。

**根因（已精确归因，修正 12-12 的结论）**：**2026-12-05 那次运行用了仓库外的脚本变体**，
把清单从 1,384 条整体覆盖成 19 条（净丢 1,365 条）。三条独立证据：
① 当日两个抓取日志（`fulltext_1205.log` / `fulltext_1205b.log`）的格式是 `=== {id} ===` / `L0 成功: N 字符`，
与仓库 `fetch_fulltext.py` 的 `[1/N] {id} 抓取中...` 完全不同，且全库**只有这两个**日志是该格式；
② 残留条目的字段集是 `chars/evidence/level/source/title`（无 `fetched`，用 `source` 而非 `url`），
与仓库脚本写的 `chars/evidence/fetched/level/url` 不同；
③ 仓库脚本自初始提交 `e335470` 起就是「读入 → update → 写回」的合并写入，逻辑无误。

12-05 之后各批增量（19 → 78 → 181 → 248 → 308 → 360）与各批入馆篇数（59/103/67/60/52）逐一吻合，
说明合并写入此后一直正常。**12-12 报告记「累计 360，O-15 未复发」是把事故指纹当成了正常值** ——
360 正是 12-05 之后从 19 重新累积的结果，只要当时比对一下清单条数与 .txt 份数即可发现。

**修复**：
- `scripts/backfill_manifest.py` 递归扫描 .txt 头部回填（顶层 1,761 + 子目录 51），**已存在条目不覆盖** → **1,806 条**；
  6 个派生文件（4 × `.joined`、`_top10_condensed`、`_top10_wrapped`）不是 arXiv id，不入清单。
- 交叉验证：300 份笔记的 `evidence` 等级 **298 一致 / 1 缺**（ABSTRACT_ONLY，本无全文）/ **1 例笔记保守**（PARTIAL vs FULL）；
  chars 差异 >2% 的冲突 **0**。
- **本日后续加固**：新增 `scripts/normalize_manifest.py` 统一字段口径（`source` → `url` 1,387 条、
  78 条缺 `chars`/`url` 的残缺条目由 .txt 头部与正文长度补全、97 条缺 `fetched` 的由 mtime 补并标 `fetched_src`）；
  修正 `backfill_manifest.py` 的头部映射（`URL`/`SOURCE` → `url`，此前误映射为 `source`，会让下游
  `MAN[id].get('url', '—')` 静默输出 `—`）并改原子写；`check_release.py` 新增 **G6 全文清单完整性硬门**
  （清单与 .txt 一一对应 / 必填字段齐 / 条目数不低于上次提交 / `source` 残留记 WARN）。
  故障注入实测：删一条、清空 `chars`、加 `source` 三类故障全部捕获，VERDICT 由 N/A 转 FAIL、退出码 1。

**全文冷备（当日已闭环）**：141.9 MB 的全文 `.txt` 被 `.gitignore` 排除（`data/fulltext/*` + `!_manifest.json`），
**不在 git、也不在渠道②/③** —— 两渠道发布的都是 `web/xr-paper-hub.html`（14 MB），其 `DATA.papers`
只带 `evidence` / `level` 标记字段、**不含全文正文**（远端 `data/fulltext` 仅有 `_manifest.json` 435 KB；
仓库 HEAD 143.05 MB 中 `data/fulltext` 占 0.41 MB）。清单丢失可由 .txt 重建，反向则不可。
`scripts/backup_fulltext.py` → `backups/fulltext-20261213-1721.zip`（**48.5 MB** / 1,812 项，压缩率 34.2%），
自检三项全过，并已上传 **GitHub Release `backup-fulltext-20261213`**；远端 asset digest 与本地 sha256
**逐字一致**（`0847c9a995562b890fd4c7b8e4f6e1d90d1803af329f906c75987d816cb740a6`）。

**仍存在的两点局限**：① 该 Release 与渠道②同属 GitHub，**跨平台冗余未达成**（账号或服务级故障会同时影响两者）；
② 快照只覆盖到 12-13，**后续新增 .txt 仍只有本地一份** —— 按 STATUS O-19 的周期重跑并上传新 release。


