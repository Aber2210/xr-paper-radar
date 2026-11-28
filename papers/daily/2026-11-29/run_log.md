# 运行日志 · 2026-11-29（周日 · 状态日 · 11-27 周五公告组连续第 2 日未释放）

- 02:30 起跑；跑前查磁盘：C: **10.51 GB** / D: **196.32 GB**（未触发磁盘保护）。文本产物全部写 D 盘，临时文件 `D:\Agent\.tmp`。
- 第 1 步 对账：`scripts/audit_listing_1129.py`（PREV_DAY=2026-11-26 / NEW_DAYS=2026-11-27,2026-11-28,2026-11-29，7 分类 × show=500 单页 + `declared≠got` 自动补页）→ **7/7 分类成功、exit 0**；最新公告日**均为 2026-11-26（周四）**，槽位 **695**（CV 288 / GR 10 / HC 20 / MM 7 / RO 109 / AI 248 / IV 13，逐分类 declared=got）；`NEW_DAYS` 三日 **declared=None、got=0** → **11-27（周五）公告组连续第 2 日未释放**。
- 第 1 步 交叉复核（`scripts/probe_1129.py`）：`recent?cb=1129a`（cs.CV / cs.AI / cs.RO）、`pastweek`（7/7 分类）、跨学科 `math.AP` / `cs.CL` / `physics.optics` `pastweek` → **均为 `Thu, 26 Nov 2026`**，排除分类级与本机故障。
- 第 1 步 上一组复采：11-26 组逐分类 **declared=got（695 槽位）**，未入馆 **513 篇**，与 11-28 运行 `missed_prev_1128.json` **513/513 逐篇 id 一致（only_1128=0 / only_1129=0）**；唯一论文 **569 篇**（569 − 56 已入馆 = 513，与 11-27/11-28 记录一致）。
- 第 1 步 漏网复核：`scripts/filter_missed_1129.py`（摘要取自 `data/raw/2026-11-27.jsonl` 849 条 + `2026-11-28_all.jsonl` 398 条；**今日 11-29 RSS 为 0 字节空文件，不可用作摘要源**）→ 摘要覆盖 **513/513 = 1.0000**；摘要/标题级 XR 命中 **47 篇**，全部落在 11-27 处置集合（nonxr_1127 ∪ xr_pool_1127 ∪ xr_final_1127 ∪ backfill_pool_1127 ∪ scored_1127 ∪ old_replace_1127 ∪ registry）→ **0 漏网**，`data/missed_xr_1129.json` 为空，**无 backfill**。
- 第 2 步 数据源：`export.arxiv.org/api/query` **200**（`cat:cs.CV` 降序前沿 `published` = **2026-11-25**）；`arxiv.org/api/query`（第二主机）**超时**（`WinError 10060`）——单主机不可用，未影响结论；`cat:cs.CV AND submittedDate:[20261127 / 20261128 / 20261129]` 逐日 **total=0**。
- 第 2 步 RSS：`fetch_rss.py --out data/raw/2026-11-29.jsonl` → **`WROTE=0 OK_CATS=7/7`**，七分类**全部 0 条目**（源可用但当日无条目；本次无陈旧 feed 干扰，与 11-28 的 cs.AI 398 条陈旧重戳情形不同）。
- 第 3 步 甄别：无新稿 → 候选池为空，无 triage。
- 第 3.5 步 残差复核：无 `data/nonxr_1129.json`（状态日无新候选）→ **不适用、未执行**，不生成 `data/residual_1129.json`（不为消 WARN 补造）。
- 第 4-7 步：无候选 → 无全文抓取、无新评分、无 Top10。前沿参考沿用 11-27 批（63 篇：主批 55 + backfill 8），`scripts/build_status_table_1129.py` 复算档位并与 registry 逐行 assert 一致（主批 0S/37A/13B/5C，backfill 0S/7A/1B/0C）。
- 第 6 步 门③ 现算：`scripts/gates_1129.py` → 窗口 **[2026-10-30, 2026-11-29)**、**639 条入窗**、Top10 均分 **4.465**；`today_max/margin=null`、`heavy_day_raw/heavy_day/blockbuster/s_awarded` 全 false；`window_excludes_today=true`、`window_excludes_this_run_batches=true`、`this_run_batches_excluded=[]`（状态日无追加批）。**与 11-28 同值但窗口已滑动**：下界 10-29→10-30 剔除 20 条（10-29 批）均未进 Top10，Top10 集合与均分不变。
- 第 8 步 产物：状态报告 1（12,327 字符）+ 前沿参考 7 维表（63 篇）+ run_log + 对账 JSON 6 份 + `gates_1129.json` + MOC 总索引维护；registry **无变更**（1332：S21/A671/B496/C144），无需备份；notes 954、daily 84 → **85**、MOC 70。
- 第 9 步 发布：`check_release.py` → **N/A（状态日）**（G1 1332/954/85 ｜ G2 状态日分支验窗口字段 PASS ｜ G3 无新稿、泄漏 0 PASS ｜ R「不适用」，未补造 residual）；前端重建 → 双内联脚本 `node --check` PASS → CDP 冒烟见下 → 本地 commit → `push_to_github.py --incremental` → 远端 main 与 deploy run 见发布节。**渠道① `workbuddy_sites_deploy` 本会话不可用（ToolSearch 无结果），URL 根与子路径均 403 / 3,174 bytes → 累计第 40 批挂账，未声称已发布。**
- 收尾：STATUS.md（O-1 40 批 / §4 记 N/A / §5 新增 11-29 段）、自动化 memory、`send_automation_result` 与 `present_files` 交付。
