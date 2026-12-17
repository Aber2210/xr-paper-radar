# STATUS.md — 运行状态与未完成事项

> **每轮更新规则（写死，勿删）**
> 1. 每次每日运行或整改批次结束后更新本文件：顶部时间、§1 增删、§4 判决状态、§5 自检结果。
> 2. 只在**事实变化**时改动；不要为了"看起来在维护"而刷新时间戳。
> 3. 每条必须四要素：现象 / 影响 / 当前处置 / 触发条件或责任。
> 4. 关闭的事项从 §1 移入 §2，保留编号，不删除（可追溯）。

- **最后更新**：2026-12-17（**真实运行 · 处理 2026-12-16 周三公告批次 · 重磅日授 S 2 篇 · 主批入馆 50 篇 + backfill-1217 5 篇**：listing `audit_listing_1217.py` 7/7 分类 `declared=got`、最新公告日全部 **2026-12-16**，12-16 组 **710 槽位 / 588 篇唯一**（CV 234 / GR 10 / HC 35 / MM 11 / RO 110 / AI 298 / IV 12），12-17 组 02:30 `declared=None`（早于 08:00 公告时刻）；12-15 组复采 1,168 槽位 / 1,001 唯一，未入馆 **920** 篇全落上批处置集合（`check_prev1216_1217.py` 摘要覆盖 1.0000、KW 命中 86 全已处置）→ **0 漏网**；RSS `--no-filter` **859 条**（new 412 / replace 271 / cross 176）、listing 覆盖率 **1.0000**；甄别 KW 59 + 标题扩展 27 + COOCC 13 = 99（COOCC 挡 12）→ 池 99 + 残差采纳 15 = 114 → 人工 **keep 50 / drop 64**（未归组 0）；残差复核扫描 **488 条判 15（3.07%）采纳 15**；主批 **50 篇 = 主池 35 + 残差 15**；全文 **55/55 L0/FULL**（无 PARTIAL）、manifest 1,935→**1,990**（O-15 未复发）；**S2 / A33 / B9 / C6**、均值 3.624；三关 **门① symmetric 0.545 PASS**（2612.23577 vs arXiv:2611.35287；watch 4 对均非同质、legacy 0.571）、**门② 4 个 L1 纯值即达 PASS**（未回补，rescreen_ops=[]）、**门③ 4.65 vs 4.551**（[2026-11-17, 2026-12-17)、1,234 条入窗、剔本批两批）margin **+0.099**、`heavy_day_raw=true`、`blockbuster=true`、`s_awarded=true` → **重磅日授 S 2 篇**（CROSS 2 4.65 / JODY 4.27）；**敏感性口径**：S 由 CROSS 2 单篇 4.65 支撑，其任一 0.15 维度（TEC/EXP/PER）5→4 即 4.50 < 4.551、margin 转负 → 全批 0 S（JODY 4.27 不足以独立触发）；`backfill-1217` 5 篇（RSS `replace` 旧稿再公告，A5，最高 3.95）单列不混入主批；`check_release` **PASS**（G1 2224/1757/110、G2/G3/G5 PASS、R 3.1% OK、G6 1,990/1,990、记账 **29 批**）；unittest 38 例 OK、`check_rules`/`health` PASS；冒烟 **PASS**；渠道② main **`d483714c`**（commit `c205261` → 增量 124 blob → deploy `49881300122` success、CI `49881299784` success）→ 线上 **206 / 11,105,225 bytes**、`DATA` 2224/1757/110、12-17 卡 50 篇 avg 3.624 max 4.65、backfill-1217 卡 5 篇、归一化 md5 `48a83e34…` 判等；渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布 → 200、产物 11,107,229 bytes、DATA 段 6,761,307 相同且 JSON 判等 True。详见 `reports/XR-Daily-Report-2026-12-17.md` 与 `papers/daily/2026-12-17/run_log.md`；文档回填推送 commit `4b1569b` → 远端 main `dc20f9f9`（增量 10 blob、CI `49882520932` success、Deploy Pages `49882520923` success，页面未变）；**12-17 清理**：删除 5 个遗留 `_*.py` 临时脚本（`_mk_*`×4、`_verify_1216`），`check_rules` 新增 **R5 无临时脚本残留**（`scripts/_*.py` 即 FAIL，`__init__.py` 除外；注入验证 exit 1），health 基线随之刷新）
- **上一轮记录（2026-12-16 流水线批）**：2026-12-16（**真实运行 · 处理 2026-12-15 周二公告批次 · 主批入馆 81 篇 + backfill-1216 9 篇 · 非重磅日 0 S**：listing `audit_listing_1216.py` 7/7 分类 `declared=got`、最新公告日全部 **2026-12-15**，12-15 组 **1,168 槽位 / 1,001 篇唯一**（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21），12-16 组 02:30 `declared=None`（早于 08:00 公告时刻）；12-14 组复采 593 槽位 / 490 唯一，未入馆 **451** 篇全落上批处置集合（`check_prev1215_1216.py` 三判据成立、摘要覆盖 1.0000、KW 命中 24 全已处置）→ **0 漏网**；RSS `--no-filter` **1,522 条**（replace 521）、listing 覆盖率 **1.0000**；甄别 KW 93 + 标题扩展 42 + COOCC 29 = 164 → 人工 keep 58 / drop 106（未归组 0）；残差复核 **837 条判 23（2.75%）采纳 23**；主批 58 + 残差 23 = **81 篇**；全文 **67 + 23 = 90/90 L0/FULL**（无 PARTIAL）、manifest 1,845→**1,935**（O-15 未复发）；**S0 / A51 / B16 / C14**、均值 3.617；三关 **门① symmetric 0.545 PASS**（watch 2 对非同质、legacy 0.462）、**门② 纯值 4 个 L1 → cap 回补一次**（去 2612.19983 4.15、补 2612.20218 4.07）→ **5 个 L1 PASS**、**门③ 4.57 vs 4.530**（[2026-11-16, 2026-12-16)、1,144 条入窗、剔本批两批）margin **+0.040**、`heavy_day_raw=true`、`blockbuster=false` → **0 S**（7 篇 ≥4.20 记 A†：360°-JEPA 4.57 / RelScan 4.50 / Dust 4.35 / SKEL-X 4.30 / VIREO 4.23 / GenMap 4.23 / VoxWeave 4.20）；`backfill-1216` 9 篇（RSS `replace` 旧稿再公告，A8/B1，最高 4.00）单列不混入主批；`check_release` **PASS**（G1 2169/1708/108、G2/G3/G5 PASS、R 2.75% OK、G6 1,935/1,935、记账 **28 批**）；冒烟 **PASS**；渠道② main **`02088d6a`**（commit `ff9b23d` → 增量 162 blob → deploy `49623064170` success）→ 线上 **206 / 10,893,592 bytes**、`DATA` 2169/1708/108、归一化 `meta.generated` 后 md5 判等；渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布 → 200、产物 DATA JSON 判等 True。详见 `reports/XR-Daily-Report-2026-12-16.md` 与 `papers/daily/2026-12-16/run_log.md`）
- **上一轮记录（2026-12-15 流水线批）**：2026-12-15（**真实运行 · 处理 2026-12-14 周一合并公告批次（周末 12-12/12-13 `skipDays` 积压）· 入馆 39 篇 · 非重磅日 0 S**：listing `audit_listing_1215.py` 7/7 exit 0、最新公告日全部 **2026-12-14**，12-14 组 **593 槽位 / 490 唯一**（CV 167 / GR 5 / HC 41 / MM 4 / RO 90 / AI 268 / IV 18，逐分类 `declared=got`）；12-12/12-13/12-15 组 `declared=None`/`got=0`；上一组 12-11 复采 601/485，未入馆 433 篇全部落上批处置集合（`check_prev1211_1215.py` 三判据成立、摘要覆盖 1.0000、KW 命中 35 全已处置）→ **0 漏网无 backfill**；RSS `--no-filter` **712 条**（new 338 / replace 222 / cross 152，`published` 全 2026-12-14）、listing 覆盖率 **1.0000**（490/490）；KW 43 + 标题扩展 19 + COOCC 11 = 73 → 人工定稿 39（drop 43，未归组 0）；残差复核 **417 条判 9（2.2%）采纳 9**；全文 **39/39 L0/FULL**、manifest 1,806→**1,845**（O-15 未复发）；**S0 / A23 / B11 / C5**、均值 3.602；三关 **门① 0.500 PASS**（watch 2 对非同质）、**门② 7 个 L1 PASS**、**门③ 4.37 vs 4.530**（[2026-11-15, 2026-12-15)、1,105 条入窗、剔本批）margin −0.160、blockbuster=false → **0 S**（3 篇 ≥4.20 记 A†：PolySplat 4.37 / WorldMemory 4.35 / EPO 4.22）；`check_release` **PASS**（G1 2079/1632/106、G2/G3/G5 PASS、R 2.2% OK、G6 1,845/1,845、记账 **27 批**）；冒烟 **PASS**；渠道② main **`40319489`** → deploy `49368354111` success → 线上 **200 / 10,551,367 bytes / md5 `def6c1b8…` = 本地 LF 归一化**；渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布 → 200、产物 DATA 三计数一致；渠道① 403/3,174 bytes 第 **56** 批挂账。详见 `reports/XR-Daily-Report-2026-12-15.md` 与 `papers/daily/2026-12-15/run_log.md`；**渠道策略调整（12-15 16:30，用户决定）**：**渠道① 停用**（不再调用/检测/挂账，止于 56 批）；发布=**渠道② + 渠道③ 双端**，**推远端即两端同推**；同日渠道③ 已同步至最新产物（`workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`，产物 10,560,715 = 本地 10,558,711 + 平台注入 2,004，DATA 与本地全等）；**12-16 批后规则门修正**：CI 在规则门首次跑红（R1 正则误伤报告文字 4 个文件、R2 新增 audit_listing_1216 模板族）；R1 改 AST 只认数值字面量（白名单重算 108→73）、5 个 1216 脚本 `>= 4.20` 改 `from grade_caliber import S_MIN`、health `grade_literals` 同口径；新增 **R4 渠道口径一致**（最新日报/run_log 出现「渠道①不可用/批挂账」即 FAIL，注入实测 exit 1）；修复后 CI/Deploy 双绿（远端 75ac47fd）；**automation prompt 于 12-16 11:45 整段改写**：9b 渠道① 标停用、9c 改 CI 现场构建并注明推远端=两端同推、9d 改为与②并列、整改条款 2 换成「发布渠道口径（渠道②+③ 双端）」、条款 9 补 check_rules/unittest/health 与 CI 双绿要求；改写后回读校验：结构 9 步/红线 11 条/整改 13 条均在，2 处 JSON 示例遗留反斜杠（`\"当日新论文\"`、`{\"n\": …}`，仅观感）；memory 注记同步为「同步改写，保留为校验清单」）
- **上一轮记录（2026-12-14 20:00 代码质量整改批，非流水线）**：2026-12-14 20:00（**代码质量整改批（非流水线会话）**：前端产物 13.40→9.90MB（−26%）、库页/七维切换 2.96s→0.37s（−87%）、笔记搜索焦点缺陷修复；`grade_note` 回填 10 条并在页面可见；`check_release` 兼容新数据块格式并通过（G1/G2/G3/G5/G6）；`.git` 110→52MB（回收 33.84MB 中断 repack 垃圾包）；20:30 追加**八维复核**（报告 §8/§9）并清理前端死字段 `state.lib.shown`；21:20 **B0 落地**（零行为变更）：新建 `scripts/tools/health.py`（12 项债务指标 + 基线 `data/health_baseline.json`，任一项劣化 >10% 即 exit 1）与 `scripts/tools/trim_backups.py`（dry-run 默认），备份 **42 个/22.6MB → 13 个/13MB**（29 个移入 `D:/Agent/archive/registry/`）；`check_release.py` smoke 补 `timeout=180`（O-17 曾挂 11 分钟）、`git show` 补 60s、`push_to_github` cat-file 补 300s（`subprocess_no_timeout` 34→31）；新增 `.gitattributes`（`* text=auto eol=lf`，不追溯历史）；B0 后 `check_release` 全门 PASS、`health` 无劣化；21:55 **B1 落地**：新建 `scripts/lib/{paths,config,parse}.py`（解析层从 `build_frontend.py` 按 AST 精确抽出，526→371 行），重建产物 **DATA 与 HEAD 全等**（除 `meta.generated`）；`tests/` 15 例全绿（含真实 105 张 7 维表 / 1,598 篇笔记的不变量）；**反向验证**：`grade_caliber` 的 4.20 改 4.25 → 测试变红、还原后变绿；新增 `.github/workflows/ci.yml`（unittest + health，零第三方依赖）与 `requirements.txt`（声明 stdlib-only）；`health.py` 改递归扫描（否则「代码搬进 lib/」会表现为债务下降）+ 新增 `unused_import_files`；21:40 **政策评估**（报告 §11）：量化**否决**「用运行记录替代每日脚本」——近两周 160 个脚本中仅 16 个含通用函数、`gates_*`/`triage_*` 为 0，说明重复是「当日工作流形状」而非「可下沉代码」；结论改为「允许复制工作流，禁止复制语义」（HTTP 重试/状态码、id 归一、读表读笔记、写盘、档位判定必须 `import lib`）；`run_daily.py` 参数化入口**取消**；运行记录降级为增量证据（`data/runs/<date>.json`，不改既有动作）；**12-15 运行验证**：B1 在生产路径首次执行通过（构建 2079/1632/106、`check_release` **PASS** 27 批、测试 15/15）；**grade_note 再次丢失 3 条**（`scored_1215.json` 有、registry 无 → 证实 §7.4 预测），新增 `scripts/tools/sync_grade_notes.py` 补回 3 条（台账 13 条带 note）、重建页面；health 基线随本批刷新；**B2-lite 落地**（约 35 分钟）：新建 `lib/io_utils.py`（原子写/逐行容错/行尾探测）、`lib/registry.py`（缓存/索引/追加去重）、`lib/arxiv_io.py`（4xx 不重试、5xx 退避）；测试 15→**34 例**全绿（`-W error::ResourceWarning` 下亦绿）；新增 `scripts/tools/sync_grade_notes.py` 已入库；**B3 落地**（约 40 分钟）：新建 `scripts/tools/check_rules.py`（R1 阈值字面量 108 / R2 语义复制 56 走白名单 `data/rules_baseline.json`，只减不增；R3 判档说明完备 0 缺失）并入 CI；删除 `build_scored_{1121,1124,1201,1202,1203}` 的 5 处死导入（导入 `assign_grade` 从未调用）；**UI 改版（12-15）**：① 批次趋势可缩放（默认近 30 天按日；滚轮/＋－ 缩放，≤45 天按日、≤180 天按周、其余按月；左轴改为篇数刻度、右轴均分 0–5；实测 30d→20 日柱、缩放 4 次→87d 按周 14 柱）；② 每日解读卡片重设计：标题改为「一句结论 + · 日期（11.5px）」，运行说明/补充说明收进按钮＋浮层（悬停/点击），links 收进补充说明；③ 标签切换加渲染缓存（二次进入 0 重建）；④ 每日卡片改渐进加载（首屏 40 张，675→253ms）、笔记列表 200 条（375→89ms）；⑤ 新增 `split_label` + 4 例测试（共 38 例）；冒烟 PASS（nCards=40）、UI 回归全 true。**B5 完成**（12-15 12:40）：`5661eb84` 部署改 CI 现场构建（去掉 403 托管拉取兜底）、`fa4c16` `git rm --cached` 产物 + `.gitignore`；两次部署均 success、线上 DATA 与本地构建逐字段全等（仅 `meta.generated` 不同）；仓库不再每日多 10MB blob；**可选优化实测**（12-15 12:30）：迷你条改单元素渐变（行渲染 162→121ms，−25%，节点 4985→3385）；批次列/批次下拉改用短标签（原显示 1,188 字符整段说明，行高≈200px；论文库 386→321ms、节点 19976→14348）；`table-layout:fixed` 实测仅 −6% 故不做；余项（笔记外置等）维持触发线；**空日折叠 + 去非XR界面层**（12-15 追加）：21/106 个无新稿日默认折叠（点「展开」看前沿参考，`state.daily.expanded` 会话级）；非 XR 判定为无用——63 条留存全在 2026-09-21~10-02、之后 11 周零产生、Top10 从未出现——删两个「含非 XR」勾选、`facets.tracks` 去掉该值（赛道 9→8）、KPI 副标题改「/ 共记录 N 条」，registry 63 行保留（G1 口径）；冒烟 PASS、daily 253→211ms；评估见报告 §12：每日解读**不分页**、采用渐进加载；万级瓶颈在载荷（notes 占 69%），触发线 = 笔记 >3,000 时外置笔记正文（报告 §12.3.3）。**B4 落地**（约 30 分钟）：属性位转义 + `safeGrade` 白名单 + 构建期契约断言（注入 `grade="X"` 实测 `SystemExit`）、F-2/F-3 修复、`caption`/`aria-live`/chip 字号 11px；页面回归 14 项全 true、冒烟 0 异常；CSP 未采纳（§10.3-④）；R 与 §1 状态不变）
- **上一轮记录（2026-12-14 16:40）**：（**O-20 收口**：270 条逐条核完、55 条改判入册；§1 清空、§0 仅两支外部风险；否决规则表实测 25% 不采纳）
- **上一轮记录（2026-12-13）**：2026-12-13（**状态日 · 0 新稿 · 无新评分 / 无新 Top10 / 不授 S**：12-12（周六）/ 12-13（周日）均为 arXiv `skipDays`，且周日公告组按 00:00 UTC = 08:00 北京时间释放，**晚于本次 02:30 运行约 5.5 小时** → 属「周末 skipDays + 时刻未到」双重原因，**非抓取失败、非工作日跳空**；listing（`audit_listing_1213.py`）**7/7 分类 exit 0**、最新公告日**全部 2026-12-11**，12-11 组复采 **601 槽位 / 485 唯一**（CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7，逐分类 `declared=got`），`NEW_DAYS=[12-12,12-13]` 两日 `declared=None`/`got=0`；**上一公告组复核 0 漏网**：未入馆 **433 = 485 − 52**，`check_prev1211_1213.py` 三判据全成立（433 ⊂ `newday_1212`；433 ⊂ `xr_pool_1212`∪`nonxr_1212`∪`old_replace_1212`；`missed ∩ registry = ∅`），摘要覆盖 **433/433 = 1.0000**、摘要级 KW 命中 **35 篇全部已在上批处置集合**；**八路互证**：缓存穿透 `recent?cb=1213a`（12-11）/ `pastweek` 7/7（12-11）/ 跨学科 math.AP·cs.CL·physics.optics 3/3（12-11）/ API `export` 与 `arxiv.org` **双主机 200**、`published` 前沿 **2026-12-10**、`submittedDate` 12-12 与 12-13（cs.CV、cs.AI）**total 全 0** / RSS `OK_CATS=7/7`、`WROTE=13` 但 cs.AI 403 条与上批 741 条比对 **`cur_only=0` → 陈旧 feed**（`pubDate` 全为 `Sat, 12 Dec 2026 00:00:00 -0500`）/ `arxiv.org/abs/2612.16144` 抽检 200 含 Abstract；`check_release` **N/A**（G1 **2040/1598/104** 三计数 = DATA；G2 `gates_1213.json` 状态日分支 + 窗口字段齐；G3 授 S=False、泄漏 0；R 不适用（无 `nonxr_1213`，**未补造** `residual_1213.json`）；G5 状态日行与最后更新行齐 → OK，自动记账 → **25 批**）；冒烟 **PASS**（独立端口，`DISK`=`DATA` **2040/1598/104**、`lastThree` 含 12-13、`PAGE_ERRORS: none`）；**门③ 现算 4.537**（窗口 [2026-11-13, 2026-12-13)、**1,133 条入窗**、无本批追加批）—— `today_max/margin=null`、四布尔全 false，**与上批同值属巧合**（出窗 11-12 与入窗 12-12 批 52 条均未改变 Top10 集合），不是「未现算」；详细口径见 `papers/daily/2026-12-13/run_log.md` 与 `reports/XR-Daily-Report-2026-12-13.md`）
- **上一轮记录（2026-12-12）**：（**真实运行 · 处理 2026-12-11 周五公告批次 · 入馆 52 篇 · 非重磅日 0 S**：12-11 为**单日组 601 槽位 / 485 篇唯一**（7/7 分类 `declared=got`，cs.CV / cs.AI / cs.RO / cs.HC / cs.GR / cs.MM / eess.IV 七分类）；**12-12 为周六 `skipDays`，arXiv 无新公告组**（各分类 `declared=None` / `got=0`，属正常态，非抓取失败）→ 本批只含 12-11 组；RSS `--no-filter` **741 条**（`new` 351 / `cross` 134 / `replace` 256）、全 `published=2026-12-11`，listing 485 篇**覆盖率 1.0000** → 免 `id_list`；**`NEG_LLM` 已移出 `agentic` / `reasoning`**（兑现 12-11 记忆）：KW 45 + 标题扩展 27 + COOCC 12 = **84** → 手工判读 **keep 36 / drop 48**（泛 CV 21 / 机器人操作 18 / 遥感医疗 5 / 其他 4 / 未归组 0）→ **COOCC 本批零误挡**（上批 3 例误挡）；残差复核扫描 **401 条** → 疑似 **16 篇（4.0%，连续第 5 批低位）** → 采纳 **16** → **入馆 52 篇（S0 / A33 / B15 / C4，`new` 47 / `cross` 5）**，均值 **3.711**；全文 **48 × L0/FULL + 4 × L1/PARTIAL**（`2612.15574` / `2612.16144` / `2612.16687` / `2612.17345`，均 ar5iv 仅摘要页 → PARTIAL 比例 7.7%，高于上批 1.7%），manifest **52/52（累计 360，O-15 未复发）**；三关 **门① 0.294**（`2612.16687` vs `arXiv:2612.12538`）/ **门② 6 个 L1**（空间感知 3 / 生成与世界模型 2 / 化身 2 / 评测 1 / 器件 1 / 三维表征 1，纯值即达、未回补）/ **门③ 4.42 vs 4.537**（[2026-11-12, 2026-12-12)、**1,100 条入窗**、按 batch 剔除本批）→ margin **−0.117**、`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **不授 S**；**4 篇达 4.20 线按 `grade_caliber` 统一记 A**（MirR3R 4.42 / MAGE 4.35 / DONK 4.27 / FORM-HOI 4.22）并写 `grade_note`；**替代读数已留痕**：MirR3R EXP 5→4 → 4.27、MAGE PER 5→4 → 4.20，margin 仍为负（−0.267 / −0.337）→ 结论稳健，本批只可称**稳态高产日**（A 占 63.5%）；`check_release` **PASS**（G1 2040/1598/103 三计数一致；G2 四字段齐 + 窗口三项；G3 授予 S=False、泄漏 0；R 4.0% OK，自动记账 → **24 批**）；冒烟 **PASS**（DATA 2040/1598/103 = 磁盘，`lastThree` 含 12-12，`PAGE_ERRORS: none`）；上一公告组（12-10）复采 7/7 `declared=got`（cs.AI 补 15）→ **0 漏网无 backfill**，旧稿 22 篇单列 `old_replace_1212.json` 未混入)
- **上一轮记录（2026-12-11）**：**真实运行 · 处理 2026-12-10 周四公告批次 · 入馆 60 篇 · 重磅日 5 S（临界）**：12-10 为**单日组 667 槽位 / 542 篇唯一**（7/7 分类 `declared=got`，cs.CV 243 / cs.AI 255 / cs.RO 107 / cs.HC 29 / cs.GR 15 / cs.MM 9 / eess.IV 9）；12-11 组 02:30 `declared=None`（公告 08:00 北京时间，时刻未到）；RSS `--no-filter` **828 条**（`new` 373 / `cross` 169 / `replace` 286）、全 `published=2026-12-10`、`cur_only=798` 非陈旧，listing 542 篇**覆盖率 1.0000** → 免 `id_list`；**COOCC 通道补负向共现 NEG_LLM**（broad 词须同时命中视觉-3D 锚点、且不含 language model/llm/tokens/reasoning/policy optimization/agentic 等语境词）：KW 62 + 标题级补扫 31 + COOCC 9 = **102** → 人工剔非 XR **57** → 主池 **48**（含负向误挡捞回 **3**：`2612.15307` WorldScape 3.0 / `2612.15486` CROSSBOW / `2612.14580` AtlasFunGraph），COOCC 保留率 **23.3%→33.3%**；残差复核扫描 **440 条** → 疑似 **12 篇（2.73%，近五批最低）** → 采纳 **12** → **入馆 60 篇（S5 / A37 / B15 / C3，`new` 54 / `cross` 6）**，均值 **3.710**；全文 **59 × L0/FULL + 1 × L1/PARTIAL**（`2612.15059`，arXiv HTML 404 + ar5iv 仅摘要页），manifest **60/60（累计 308，未复现 O-15）**；三关 **门① 0.333**（`2612.15125` vs `arXiv:2610.25988`）/ **门② 6 赛道**（纯值即达、未回补）/ **门③ 4.58 vs 4.529**（[2026-11-11, 2026-12-11)、**1,079 条入窗**、剔除本批）→ margin **+0.051**、`heavy_day_raw=true`、`blockbuster=true`、`s_awarded=true` → **授 5 个 S**（SpatialRT 4.58 / SCALE 4.50 / Atosek 4.42 / BEEP 4.22 / Aion 4.20）；**替代读数已留痕**：SpatialRT 若 PER 记 4 → today_max 4.43、margin −0.099、S 全撤；NOV 记 3 → 4.38 / −0.149 → 报告只表述为**单批强批次、单篇能力级突破**，且 4.58 仍**低于**窗口最高 4.65；`check_release` **PASS**（G1/G2/G3 + R 2.73%，自动记账 → **23 批**）；冒烟 **PASS**；上一公告组（12-09，597 唯一）复核 **530 篇未入馆全部落在 12-10 批处置集合、`unhandled=0` → 0 漏网无 backfill**，旧稿 34 篇单列 `old_replace_1211.json` 未混入）
- **上一轮记录（2026-12-10）**：**真实运行 · 处理 2026-12-09 周三公告批次 · 入馆 67 篇 · 重磅日 2 S**：12-09 为**单日组 712 槽位 / 597 篇唯一**（7/7 分类 `declared=got`，首页 `show=500` 截断 → cs.CV 补采 261、cs.AI 补采 366）；12-10 组 02:30 未释放（公告 08:00 北京时间，时刻未到）；RSS `--no-filter` **873 条**（`new` 403 / `cross` 194 / `replace` 276）全 `published=2026-12-09`、`cur_only=832` 非陈旧，listing 597 篇 **覆盖率 1.0000** → 免 `id_list`；**本批首次上线 COOCC 共现召回通道**（12 宽词 × 20 锚点词）：KW 55 + 标题级补扫 31 + COOCC 30 = **116** → 人工剔非 XR **69** → 主池 **47**；残差复核扫描 **481 条** → 疑似 **20 篇（4.16%，近四批最低）** → 采纳 **20** → **入馆 67 篇（S2 / A35 / B24 / C6，`new` 60 / `cross` 7）**，均值 **3.566**；全文 **64 × L0/FULL + 3 × L1/PARTIAL**（`2612.12671` / `2612.12910` / `2612.13255`，arXiv HTML 404 + ar5iv 仅摘要页），串行 3s/篇，manifest **67/67（累计 248，未复现 O-15）**；三关 **门① 0.312**（`2612.13049` vs `arXiv:2609.38615`）/ **门② 6 赛道**（纯值即达、未回补）/ **门③ 4.65 vs 4.507**（[2026-11-10, 2026-12-10)、**1,030 条入窗**、剔除本批 `2026-12-10`）→ margin **+0.143**、`heavy_day_raw=true`、`blockbuster=true`、`s_awarded=true` → **重磅日授 2 个 S**（One-VIO 4.65 / Atlas 4.20）；**替代读数已留痕**：One-VIO 若 PER 记 4 则 today_max 4.55、margin +0.043 < 0.05 → 退为非重磅日、S 撤回；Atlas 恰在 S 线上（NOV 若判 4 则 4.00 记 A）→ 报告只表述为**单篇能力级突破**；`check_release` **PASS**（G1/G2/G3 + R 4.2%，自动记账 → **22 批**）；上一公告组（12-08，1,223 唯一）复核 **1,120 篇未入馆全部已处置、`unhandled=0` → 0 漏网无 backfill**）
- **前一轮记录（2026-12-09）**：**真实运行 · 处理 2026-12-08 周二公告批次 · 入馆 103 篇 · 重磅日 2 S**：12-08 为近期最大单日组 **1,494 槽位 / 1,223 唯一**（cs.CV 补 40、cs.AI 补 51）；RSS 1,825 条、listing 覆盖率 1.0000；KW 145 + 标题补扫 59 = 204 → 剔 121 → 主池 83 + 残差采纳 20 = **103 篇（S2/A48/B40/C13）**；全文 99 FULL + 4 PARTIAL；门① 0.364 / 门② 5 赛道 / 门③ **4.57 vs 4.493**（927 条入窗）margin **+0.077**、`blockbuster=true` → 2 篇 S（LoopMap 4.57 / 视差盲 4.30，后者为主池来源）；残差 1,019 条判 75（7.36%）采纳 20（13 篇落 A 档及以上、含当日第 1 名）；「下次必读」要求本批**直接改词表**——已兑现为 COOCC 通道。
- **当前库况**：registry **2,224** / notes **1,757** / daily **110** / MOC 期次 **55**（`MOC-2026-*.md` 55 份）｜ 最新真实批次 **2026-12-17**（处理 12-16 周三公告组：主批 50 篇 = 主池 35 + 残差采纳 15，S2/A33/B9/C6，均值 3.624；另 `backfill-1217` 5 篇 A5；门③ 4.65 vs 4.551、margin +0.099、blockbuster=true → 重磅日授 S 2 篇：CROSS 2 4.65 / JODY 4.27）｜ 门③ 现算基线 **4.551**（窗口 [2026-11-17, 2026-12-17)、**1,234 条**入窗）｜ **待处理窗口 = 2026-12-18（周五）02:30**（12-17 周四公告组预计 12-17 08:00 北京时间释放，晚于本次 02:30 运行）｜ 渠道② 线上 main **`d483714c`**（本批 commit `c205261` → 增量 **124 blob**（未变 4,366、删除 0）→ deploy run `49881300122` **success**）｜ 线上 **206（Range 11 段）/ 11,105,225 bytes**、含 `id="hub-data"` 与 `const DATA`、`DATA` **2224/1757/110**、12-17 卡 count=50 / avg=3.624 / max=4.65｜ md5：归一化 `"generated":"…"` 后双方 `48a83e34…` 判等、字节数相等 ｜ **同步状态核验禁用 git ref 比较**（Git Data API 重建 commit，远端 sha ≠ 本地 sha 属正常）｜ 渠道③ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**、产物 11,107,229 bytes（比本地多 2,004 为平台注入属性与 `inject.js`）、`DATA` 段 6,761,307 与本地相同（JSON 判等 True）、`DATA` **2,224/1,757/110**、含 12-17
- **回滚点**：`v1.0-20261118`（本地 + 远端）

## 0. 外部风险（已接受，不计为待办）

> 以下两项**不由本仓库决定**，已通过替代方案或明确取舍消化；列在此处只为不遗忘。

| ID | 现象 | 影响 | 当前处置 | 触发条件 |
|---|---|---|---|---|
| E-1 | 渠道① `xr-paper-hub.app.workbuddy.host` 返回 403（3174 bytes）；工具 `workbuddy_sites_deploy` 自 2026-10-21 起从未出现在工具集 | 站点托管渠道长期不可用 | **2026-12-15 起停用（用户决定）**：不再调用、不再现测 403、不再在报告/run_log 逐批挂账，「渠道①不可用（第 N 批挂账）」字样不再出现（仅保留本行留档）；发布口径改为 **渠道②（GitHub Pages）+ 渠道③（资料库 Page）双端**，**推远端时两端都推**，两端均核验通过才算发布完成 | 已终止：挂账止于 **56 批**（2026-10-21 ~ 12-15，含状态日）；若工具日后恢复并由用户重新启用，再另立条目 |
| E-2 | Jev API 返回 **451**（法律原因不可用）；AnyJev 需本地 LLM，本机无 GPU | 决策模型路线受阻 | 搁置；已用现有模型做盲评基线（7/7 精确） | 若区域放开或有 GPU 再评估 |

## 1. 未完成事项（Open）

**（无）**——2026-12-14 收口；§0 两支外部风险不计为待办。

## 2. 已关闭（保留编号，不删）

| ID | 项 | 关闭依据 | 日期 |
|---|---|---|---|
| C-37 | **前端产物冗余与渲染缺陷（页面卡顿主因）**：① 库页为 2,040 篇**每篇预渲染一条隐藏详情行**（含 7 轴雷达 SVG + 7 条评分条）→ 220,540 个 DOM 节点、单次布局 1.6–1.8s；② 库页/七维页无行数上限、每次筛选全量重建；③ 笔记页搜索框在 `input` 回调里被整段 `innerHTML` 重建，**每输入 1 个字符即丢焦点**；④ 产物内 `paperIndex` 是 `papers` 的逐字段副本（1.58M 字符）、`batchLabel` 重复 2,040 次（571K 字符） | 详情行改**点击时构建**；两张表**增量渲染**（首屏 200 + 每次 +400）；笔记页拆「壳 + `renderNoteList()`」、搜索不再重建输入框；删 `paperIndex`、`batchLabel` 改 `batchLabels` 查表；筛选加 140ms 去抖。实测：产物 13.40→9.90MB、库页 2,956–3,080→372ms、七维 2,339–2,374→292ms、标签全展开节点 285,730→45,982；`DATA` 逐条比对等价（papers/notes 除 `batchLabel` 外全等、`batchLabels` 精确复现、`batches/trend/noteIndex` 全等）；交互冒烟 6 项通过、运行时异常 0 | 12-14 |
| C-38 | **产物数据块格式变更打断发布门**：为把 8.9MB 数据从 JS 对象字面量改为 JSON 解析（实测首屏 HTML 扫描内联块 ~1.3s），数据承载改为 `<script id="hub-data" type="application/json">` + `JSON.parse`；`check_release.py::load_data_counts()` 仍按 `html.index("const DATA = ")` 取字面量，会解析到 `(function(){` 直接抛错——**格式变更与门禁之间没有契约**；`deploy-pages.yml` 的产物判据 `const DATA *= *{` 同理失效 | `load_data_counts()` 改为**同时支持**新数据块与旧字面量（旧产物/回滚场景可读），`deploy-pages.yml` 判据改 `id="hub-data"`；`check_release` 复跑 **G1/G2/G3/G5/G6 全 PASS**。遗留：该解析应下沉 `scripts/lib/hub_data.py` 单一实现，否则下次换格式仍会重演 | 12-14 |
| C-39 | **判档理由不进台账 + 1 条档位越界**：① `build_scored_1208/1209/…` 产出 `grade_note`（如「达 S 线但门③未判重磅，记 A」），但 `write_deliverables_*` 的 rec 字典**不含该字段** → registry 携带 `grade_note` 的记录数为 **0**，读者无法从页面/台账得知 4.42 与 4.50 的档位差异来源；② `arXiv:2610.34223` value 2.98 记 B（`value<3.00` 的 209 条中仅此一条越界），根因为 `scored_data_1028.py:80` **手写字典**档位、`grade_note` 留空，值与档位从未互相校验 | ① 从 `data/scored_1208.json`/`scored_1212.json` 回填 **9 条** `grade_note` + 为越界条加偏差注记（共 10 条），仅改 10 行、数值与档位未动、保持 CRLF；② `build_frontend` 增 `gradeNote`，页面「论文库」详情与「笔记精读」详情各渲染「档位说明」横幅（实测 10 条可见、其余不渲染）；③ 越界条**不改值**——直接改 C 会与 `7dim-table.md`/`scored.md`/当日报告/笔记 frontmatter 四处已发布产物矛盾，依「历史批不回算」只标注。根治仍需台账写入层统一带 `grade_note` | 12-14 |
| C-21 | O-18 渠道③ 未进自动化 | **2026-12-12 首次运行验证通过**：复用 node `0eBD76vDhz62bdyUlDMgqj` + `import_html.py --node-block-id` 覆盖 + `publish_page.py`，发布页 **HTTP 200**、产物 14,008,847 bytes、`DATA` 2,040/1,598/103 与本地一致、含 `2026-12-12` 批次键；未新建节点（分享链接保持恒定） | 12-12 |
| C-22 | **门① 同质去重口径缺陷**：① 方案 §七 原记「门①仍在 L1 粒度，未下沉到 L2」**表述错误**——门① 从不引用 `l1`/`l2`/`track`，是全库无差别比较，且全库 max ≥ 同 L2 子池 max，「按 L2 分层免漏检」数学上不成立；② 真实缺陷是**两侧字段不对等**（新稿 `title+gist` vs 库侧只有 `title+title_zh`，registry 2040 条无 `gist`/`abstract`）→ Jaccard 被系统性压低、门① 偏松；③ 连带 **watch 关注对（0.40–0.62）机制形同虚设**，四批实测全为 0；④ SKILL.md §5.1 与 SOP Step5 均写「近 90 天、标题+摘要」，与实现三处不符 | 新建 `scripts/gate1.py`：`symmetric`（两侧均 `title+title_zh`）为主判定，`legacy_asymmetric` 仅作对账、不参与判定，阈值 0.62 不变。**四批实测** legacy 0.364/0.312/0.333/0.294 → symmetric 0.545/0.417/0.417/0.385（+0.084~+0.181），**判定零翻转**；watch 恢复出 8 对，**逐对人工判读无一同质重复**（最高 0.545 为 SplatStamp 水印 vs 特征编码，任务不同），其中 3 对属高度相关工作。留痕 `data/gate1_caliber_check_1212.json`；SKILL.md §5.1、SOP Step5、方案 §七 已同步更正；历史不回算 | 12-12 |
| C-23 | **O-17：冒烟复用不干净的调试端口**——profile 目录名只带端口号，同端口重跑命中上一批残留 Edge 实例：12-11 进程挂起 **11 分钟**且页面 `DATA` 仍是上一版（1928/1493/101），若侥幸 PASS 等于用陈旧读数放行；profile 删不掉持续累积（本次清点 9 个目录约 **1.8 GB**，12-11 遗留的 `9341`/`9342` 各约 840 MB） | **已内建守卫并实测**：① profile 名加唯一后缀 `<port>-<ts>-<rand>`，绝不复用；② 启动前探测端口占用，被占即 FAIL、**不静默复用**；③ 未指定端口时在 9400–9999 随机选并跳过被占端口；④ 探测口径修正为「**任何 HTTP 响应即视为占用**」——初版只认 2xx，把返回 404 的占用者误判为空闲（实测复现，表现为等待 10 s 后报 `no devtools page target`）；⑤ 收尾改 `taskkill /T /F` 连带结束进程树解决 `WARN: 未能删除 profile`（12-11/12-12 均出现），并加 `proc.exitCode === null` 防 PID 复用误杀、`timeout: 5000` 防阻塞；⑥ `check_release --smoke` 改为不传端口。实测：端口被占 → 立即 FAIL、退出码 1；释放后同端口 → `SMOKE: PASS`（DATA 2040/1598/103 = DISK、`PAGE_ERRORS: none`、12 项 CHECKS 全 true）、**无 WARN**、profile 已清理 | 12-12 |
| C-24 | **O-16：总索引「五处」维护无自动校验**——12-05 批漏写批次表行、且「最后更新」行自 11-30 起连续 5 批未改，无人报错（12-06 发现并补齐，见 C-18） | **已加 `check_release` G5（WARN 级，不阻塞发布）**：自动校验最新批次是否同时有「批次表行 / 明细段 / 最后更新行」，状态日只验前两项（本无明细段）。O-16 升级为硬门的触发条件「下一批再出现批次表行缺失或最后更新滞后 >1 批」自 12-06 修复后**至今未满足**（12-07~12-12 连续正常），故保持 WARN，仅把人工核对步骤自动化。实测：正常态 G5 → OK、VERDICT 仍 **PASS**（未因新增 G5 改变判定）；注入故障（把最后更新改为 12-11）→ G5 记 WARN、VERDICT 变 **WARN**，文件已还原（209,514 字节校验一致）。**若再复发则按 O-16 原条件升级为 G5 硬门** | 12-12 |
| C-25 | O-15：`data/fulltext/_manifest.json` 被**整体覆盖**写，历史条目丢失（清单只剩 360 条，而全文 .txt 有 1,812 份）。**根因（12-13 精确归因，修正 12-12 结论）：2026-12-05 那次运行用了仓库外的脚本变体**，把清单从 1,384 条覆盖成 19 条（净丢 1,365 条）——日志格式（`=== {id} ===`）与条目字段集（`source`/无 `fetched`）均与仓库脚本不同；仓库 `fetch_fulltext.py` 自初始提交 `e335470` 起就是合并写入，逻辑无误。12-05 后 7 批增量与入馆篇数逐一吻合 | 新增 `scripts/backfill_manifest.py`，从每个 .txt 的头部重建条目并发掘**子目录**（顶层 1761 + 子目录 51）→ 回填后 **1,806 条**（6 个 `.joined`/`_top10_condensed`/`_top10_wrapped` 为派生物，不入清单）；300 份笔记 `evidence` 交叉验证：298 一致、1 缺（ABSTRACT_ONLY）、1 例保守（PARTIAL vs FULL）、chars 冲突 0。**12-13 后续加固**：新增 `scripts/normalize_manifest.py`（`source`→`url` 1,387 条、78 条残缺条目补 `chars`/`url`、97 条补 `fetched` 并标 `fetched_src`）；修正 backfill 的头部映射（此前误映射为 `source`，会让下游 `.get('url')` 静默返回 `—`）并改原子写；`check_release.py` 新增 **G6 硬门**（清单与 .txt 一一对应 / 必填字段齐 / 条目数不低于上次提交 / `source` 残留 WARN），故障注入实测退出码 1。**遗留**：141.9 MB 全文 .txt 被 `.gitignore` 排除，仅本地一份、无备份 | 12-13 |
| C-26 | **12-11 迁移的 §3.3 裁决表未被实现**：`目标跟踪与运动估计` 的关键词表（`migrate_tracks.py:150`）含 `track/匹配/matching/运动恢复`，且优先级在「三维重建与几何」「SLAM与里程计」之前，导致该桶 44 条里 **11 条违反方案明文规则**（典型：TFD-SfM「无轨迹」——英文 Trackless 含 track，反向命中） | 新增 `SUPPRESS_TRACK` 正则：标题已明确为 SLAM/里程计/几何重建/无轨迹时，该规则不得认领（仅此一处改动，未调全局优先级）；新增 `scripts/dryrun_reclass.py`（只读差集，跳过 340 条人工裁决）。**dry-run 结果：1700 条规则派生行中变化 9 条（0.53%），全部在「目标跟踪与运动估计」内部**（7 → SLAM与里程计 / 2 → 三维重建与几何），**跨 L1 变动 0 条，门② 与 L1 统计不受影响**；明细 `data/reclass_dryrun_1214.md`。**尚未 --apply**，等人工确认 diff 后入册 | 12-14  **2026-12-14 15:05 已入册**：9 条 `l2`/`l2_conf` 写入 registry（备份 `registry.jsonl.bak-20261214`）+ 9 篇笔记 frontmatter，前端重建并冒烟 PASS、G6 清单 1806/1806；入册后 `dryrun_reclass.py` 差集归零（0 条）。 |
| C-1 | TPIR round-01 的 F-01~F-12、N-01~N-08 全部缺陷 | b02 确认席 14/14；b03 base 1/6 → fixed 6/6 | 11-17~11-18 |
| C-2 | R-02 github 可达性未实测 | 实测 `blob/main/` 文档链接 **HTTP 200** | 11-18 |
| C-3 | R-03 对账脚本抽公共库 | 改口径为「写盘守卫 + 基线只减不增」+ CI 步骤 | 11-18 |
| C-4 | R-05 `truncated` 未检查 / R-06 RSS 解析未兜异常 | 注入测试：truncated→RuntimeError；截断 XML→exit 2 | 11-18 |
| C-5 | 11-19 批 `s_awarded` 为 null | 补字段并重算，12 字段不变；发布门 G2 由此 PASS | 11-19 |
| C-6 | 召回缺口的量化（此前"0 漏网"结论无独立证据） | 100 条盲评：7/7 确认为真，漏检率 7.0%（CI 3.4–13.7%） | 11-19 |
| C-7 | `check_release.py` 只认 `gates_YYYY-MM-DD.json`，而实际文件名是 `gates_MMDD.json` → 批次日期解析成 "1119"，G3 的「本批泄漏 S」**一直在空跑** | 改为读 `gate3.window_hi`；注入一条 11-19 的 S 后 G3 正确变红（VERDICT FAIL / rc=1） | 11-19 |
| C-8 | 前端冒烟未覆盖排序/隐藏/弹层（原 O-3） | 新增 3 组交互断言：7 档排序（date-asc 单调、date-desc 日期降序且同日次键升序、count/avg/max 升降单调）+ 隐藏开关（localStorage 落盘、卡片 hidden、复原）+ 信息弹层（开/关）；注入排序反转与弹层移除各使其变红 | 11-19 |
| C-9 | 前端 2026-11-20 批次卡 `表内=0`、backfill-1120 卡不出现 | ① `7dim-table.md` 表头缺 `arXiv` 列，`_parse_rows` 取不到 ID 锚点 → 整行跳过；② `papers/daily/backfill-1120/` 目录根本不存在（batches 以目录枚举）。修：`scripts/fix_tables_1120.py` 重写两张表（带 `#`+`arXiv` 占位），补 backfill 目录（7dim/scored/run_log）+ `reports/XR-Backfill-Report-1120.md`；`build_scored_1120.py` 表头同步修正。复算 表内=25（18A/4B/3C，max 4.33）/ 3（2A/1B，max 4.05） | 11-20 |
| C-10 | `check_release.py` G2 FAIL：`gates_2026-11-20.json` 口径字段写在顶层、文件名偏离 `gates_MMDD.json` 约定 | 该文件名在 `sorted(glob)` 中**永远排最后**，会遮蔽后续所有 `gates_MMDD.json`，使 G2/G3 静默空跑。修：字段收进 `gate3`（含 `window_lo/hi`、`in_window`、`top10_mean`、`top10_lib`），改名 `data/gates_1120.json`，`build_scored_1120.py` 落盘路径同步改 `gates_{MMDD}` → G2/G3 PASS | 11-20 |
| C-11 | 残差复核（第 3.5 步，原 O-6）从未真跑 | 11-20 批首次执行：`residual_scan.py dump 1120` 扫描 434 条、判 12 条（2.8%）、逐条写 `verdicts_1120.py` 后 ingest，采纳 3 篇（2611.23417/23534/24193）；`data/residual_1120.json` + `data/verdicts.jsonl` 的 `residual_rate=0.0276` 双留痕，6 处产物均带「残差复核」行 | 11-20 |
| C-12 | `latest_gates()` 按文件名排序取最后一个，遇到 `gates_YYYY-MM-DD.json` 会永久遮蔽后续 `gates_MMDD.json`（C-10 的根因之一） | 改为遍历全部 `gates_*.json`、按内容 `gate3.window_hi` 取最大；构造 `gates_2099-01-01.json`（window_hi=2099-01-01）验证会正确选中它，删除后回到 1120 | 11-20 |
| C-14 | 状态日（0 新稿）的 gates 无 `today_max`/`margin`，`check_release` 会误判 G2 FAIL；运行方因此**两天没敢记账**，台账缺 11-22/11-23 | 新增状态日分支（`run_type=status_day` 或 `today_max is None`）：G2 只验窗口字段、G3 标注「本批无新稿」、R 记不适用，判决记 **N/A**（不是 PASS，避免把「没检查」写成「检查过」）；新增 `--batch YYYY-MM-DD` 补记，台账现 7 条完整 | 11-25 |
| C-16 | 11-28 状态日跑了 `check_release`（run_log 有 N/A），但**没加 `--record`**，台账又断一天——把「记账」交给调用方记性，注定会漏 | 改为**默认记账**（`--record` 默认 True），需要只看不写时用 `--no-record`；补记 11-28，台账现 10 条（11-19~11-28 连续） | 11-28 |
| C-17 | `gates_1202.json` 静默换名：`top10_mean→base`、`in_window→window_n`、`top10_lib→lib_top10`，并去掉 `heavy_day`。判决虽仍 PASS，但台账写出 `top10_mean: null`——字段改名无人报警 | `check_release` 增加别名读取 + **漂移 WARN**（能读 ≠ 没问题）；`gates_1202.py` 改为同时输出规范名；给 `gates_1202.json` 补回规范别名（数值逐项未变）；§3 红线补「字段名用规范名」 | 12-02 |
| C-15 | **O-12**：`fetch_fulltext.py` 缺 landing-page 守卫，ar5iv 摘要落地页（4–5k 字符、含 References）会被判 `FULL`，证据等级系统性虚高 | 已改 `grade_evidence()`：新增 `LANDING_RE`（一级章节标题：Introduction/Method/Results/…），规则改为 `n>=4000 且 has_core 且 not (n<8000 且 not has_body)` → FULL，否则 PARTIAL/ABSTRACT_ONLY；`py_compile` 通过；本批 63 篇最小 24,073 字符、守卫未触发即生效，**63/63 FULL** | 11-26 |
| C-13 | `MOC-总索引.md` 11-20 明细段缺失（批次表有行、正文无 `### 2026-11-20 新增` 段）→ 总索引无法按批次查到该批 Top10 | 11-21 运行补齐该段（10 行 Top10 表 + 门③ 留痕 + 一行「本节为 11-20 运行遗漏、于 11-21 补齐」标注）；后续批次收尾增加「总索引明细段数 = 批次表行数」自检；已修，若再出现同类缺段按此段标注补写 | 11-21 |
| C-18 | **12-05 批总索引两处缺漏**：① 批次表缺 2026-12-05 行（明细段 `### 2026-12-05 新增` 与状态注记都写了）；② 「最后更新」行自 **11-30** 起连续 5 批（12-01~12-05）未更新，仍指向 11-30 状态日 → ① 使「批次表行数 == 明细段数」自检不通过、按批次回溯缺行；② 页脚口径永远停在 5 天前 | **12-06 批一并补齐**：补写 12-05 行（标注「本行为 12-06 批次补记」）、更新「最后更新」为 12-06，并保留 `.bak-20261206` 备份；台账现「批次表 61 行 / 明细段 47 段 / 状态日占位 19 行」，差额 4 段为 09-21/09-23/10-07/10-09 早期无表行批次（历史常态，不回补）。该缺陷的自动校验见 C-24（G5） | 12-06 |
| C-19 | **`push_to_github.py` 大批量变更建树 422 失败**：12-11 分类重构一次性变更 1,565 个文件，blob 全部上传成功后，单次 `POST /git/trees` 返回 **422**「your input was too large to process. Consider building the tree incrementally」，远端未产生任何提交 → 渠道② 静默失败：本地 3 个 commit 已就绪但线上仍是旧 12 赛道口径；**且首次运行把输出接给 `tail -40`，退出码取自 tail（0），把失败伪装成成功** | 新增 `create_tree()` 按 `TREE_CHUNK=200` 分块链式建树（首块用 base_tree，后续每块以返回的 tree sha 为 base_tree），增量与全量两条路径均改用；重跑后 `tree 200→1566` 共 8 块建树成功，远端 main → **`7b43f49f`**。日常约 130 个变更不会触发，故此前未暴露；后续单次变更超 200 文件时自动走分块路径，无需人工干预 | 12-11 |
| C-20 | **O-2：registry 内赛道非规范值**（原记「65 行 = 63 行「—（非 XR）」+ `具身交互` 1 + `空间计算` 1」，**实为 4 条体系外值**：`具身交互` 3 + `空间计算` 1；63 行非 XR 属设计内留存标记，不计入赛道）→ 体系外取值在前端回退灰色 `#8a93a8`，呈现为「未知赛道」；统计口径轻微失真 | **12-11 分类重构已消除**：4 条全部获得 `l1`/`l2`（`2610.29768` 生成与世界模型·仿真数字孪生与Real2Sim / `2611.27290` 化身与人体·人体与手部重建 / `2611.27047` 感知与认知·自我中心视频理解 / `2611.04494` 感知与认知·空间推理与记忆），不再依赖灰色兜底；`TRACK_COLORS` 已换为 8 个 L1 配色 | 12-11 |

| C-27 | O-4：`audit_gap_listing.py` 未并入「目标组 >500 条补页」逻辑 | **已决**：每日实例模板已含补采，守卫会拦 declared≠got；不再通用化 | 12-14 |
| C-28 | O-5：`send_automation_result` 在部分会话不可见 | **已决**：备用路径（present_files + 报告正文）已常态化使用，不再跟踪 | 12-14 |
| C-29 | O-7：11-18 / 11-19 两批未做残差复核（脚本 11-19 才上线） | **已决**：历史不回补，11-20 起 rate 连续记录 | 12-14 |
| C-30 | O-8：golden 仅 25/100 kw-missed + 20/20 accepted 有人工标签 | **已决**：决策模型路线已搁置（见 E-2），标注不再阻塞任何决策；CI 已随文记录 | 12-14 |
| C-31 | O-9：历史 `data/gates_*.json`（≤1117）缺 `window_excludes_*` 留痕字段 | **已决**：grandfather 不回算，新批必须齐字段（G2 硬门） | 12-14 |
| C-32 | O-10：`update_moc_<MMDD>.py` 等一次性锚点脚本，重跑即 `ANCHOR NOT FOUND` | **已决**：一次性锚点脚本按需用 git 还原，不改造 | 12-14 |
| C-33 | O-13：`deploy-pages.yml` 的 **artifact 可见性竞态**：`Upload artifact` 已  | **已处置**：CI 加 sleep 10；schedule 触发若复发，由 C-34 的兜底一并覆盖 | 12-14 |
| C-34 | O-14：**Git Data API 推送后 push 事件未生成 workflow run**：12-03 批 `push_t | **已自动化（12-14）**：`push_to_github.py` 推送后查 `actions/runs?head_sha`，无 run 即自动 `gh workflow run`；已用远端 sha 实测「已有 1 个 run」路径 | 12-14 |
| C-35 | O-19：**全文 `.txt` 共 141.9 MB（1,812 份）被 `.gitignore` 排除**（`data/ful | **已闭环（12-14）**：重跑 `backup_fulltext.py` → `backups/fulltext-20261214-1526.zip`，sha256 与 12-13 快照**完全相同**（0847c9a9…740a6），证明期间无新增全文；上传过的 Release 已覆盖当前全量 | 12-14 |
| C-36 | **O-20 迁移遗留归类复核**：清单 459 条（176 已人工裁决 + 283 规则判定，其中已修 13 条） | **12-14 逐条核完 270 条（标题级）→ 55 条改判（20.4%）入册，215 条保留**；今日累计入册 **77 条** l2；尝试验证「否决规则表」能否自动化：7 条规则由错例归纳，实测仅回收 **14/56 = 25%**、并对既有 manual 行有 6 条副作用 → **不采纳自动否决**（会制造新错）；结论：判错高度异质，逐条标题级核对仍是唯一可靠路径，成本 270 条/轮 | 12-14 |
## 3. 关键红线（违反即视为回归）

1. **档位**：S 需 `value ≥ 4.20` **且** `gate3.blockbuster=true`（blockbuster = 机械重磅 且 margin ≥ 0.05）。禁止用 `heavy_day_raw`。
2. **档位实现**：五处（7 维表 / 笔记 / registry / 报告 / MOC）一律调 `grade_caliber.assign_grade`，不得内联阈值。
3. **门③ 留痕**：`data/gates_<日期>.json` 必须含 `heavy_day_raw` / `margin` / `blockbuster` / `s_awarded` + `window_excludes_*`；字段名用规范名 `today_max` / `top10_mean` / `in_window` / `top10_lib`（`base` / `window_n` / `lib_top10` 仅作过渡别名，不得只剩别名）。
4. **对账守卫**：新 `audit_listing_*.py` 必须带 `if ok_cats < len(CATS): … sys.exit(2)`，且在任何 `json.dump(...missed...)` 之前；基线只减不增。
5. **残差复核只报警**：`data/residual_*.json` 不得并入候选池或 registry。
6. **发布前自检**：`python scripts/check_release.py` 必须全 PASS 才可发布。
7. **诚实口径**：公告日≠拉取日；非重磅日不得有 S；不虚构 Top10。
8. **临时文件**：只写 `D:\Agent\.tmp`，不落 C 盘。

## 4. 判决（DoD）状态

- **当前**：`CONDITIONAL_PASS`（TPIR round-01，确认席 2026-11-17 出具）。
- **未升格原因**：协议规定 `context=isolated` 上限即 CONDITIONAL_PASS；b03 的整改仍由修复方自评，未再起独立确认席。
- **处理方式（已定为常态）**：**不追求一次性"结项 PASS"**，改为**按批判决**——每批以四项为放行门：
  1. `check_release.py` 三关（计数 / 留痕 / 档位自洽）；
  2. 门① Jaccard / 门② 赛道数 / 门③ margin 三项数值；
  3. 残差复核 rate（连续 3 日 >12% 上报）；
  4. 前端冒烟 + 线上 md5 核对。
  历史判决归档，不再重开；若确需 `PASS`，另起独立确认席（约 30 分钟，仅对当批断言复跑）。
- **最近一批**：`2026-12-17`（真实批 · 12-16 周三公告组，主批 50 篇 + backfill-1217 5 篇）判 **PASS**（G1 **2224/1757/110** 三计数一致、DATA 同值；G2 `gates_1217.json` 无缺、四字段齐（`heavy_day_raw=true` / `margin=+0.099` / `blockbuster=true` / `s_awarded=true`）+ 窗口三项留痕（`this_run_batches_excluded=['2026-12-17','backfill-1217']`）；G3 本批授予 S=True、backfill 记 S=0、泄漏 0；R 残差 **3.1%（15/488）** OK；G5 批次表行 + 最后更新行 + 明细段齐；**G6 清单 1,990/1,990 一一对应 + 单调性 1,935→1,990** OK）。记账已写入 `data/verdicts.jsonl`（共 **29 批**）。**读数提示**：门③ today_max **4.65** vs 基线 **4.551**（[2026-11-17, 2026-12-17)、**1,234 条入窗**、剔本批两批）→ margin **+0.099 ≥ 0.05**、blockbuster=true → **重磅日授 S 2 篇**（CROSS 2 4.65 / JODY 4.27）；**4.65 与库内窗口最高（2612.12068，12-10）并列、非新纪录**，被突破的是 Top10 均分（4.551）。**敏感性**：CROSS 2 任一 0.15 权重维度（TEC/EXP/PER）5→4 → 4.50 < 4.551、margin 转负 → 全批 0 S；JODY 下调不影响 CROSS 2 仍授 S（仅少 1 篇）。门① symmetric **0.545**（2612.23577 PivotSplat vs arXiv:2611.35287；watch 4 对判读非同质、legacy 0.571 仅对照）；门② **4 个 L1 纯值即达 PASS**（未回补）。上一组 12-15 复采 1,168/1,001、未入馆 **920 篇全已处置** → 0 漏网；`backfill-1217` 为 RSS `replace` 旧稿再公告 5 篇（首发月 2025-08~2026-11，A5，最高 3.95），单列、永不记 S、不参与重磅判定。渠道②/③ 均已发布并核验。
- **上一批**：`2026-12-16`（真实批 · 12-15 周二公告组，主批 81 篇 + backfill-1216 9 篇）判 **PASS**（G1 **2169/1708/108** 三计数一致、DATA 同值；G2 `gates_1216.json` 无缺、四字段齐（`heavy_day_raw=true` / `margin=+0.040` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项留痕（`this_run_batches_excluded=['2026-12-16','backfill-1216']`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 **2.75%（23/837）** OK；G5 批次表行 + 最后更新行 + 明细段齐；**G6 清单 1,935/1,935 一一对应 + 单调性 1,845→1,935** OK）。记账已写入 `data/verdicts.jsonl`（共 **28 批**）。**读数提示**：门③ today_max **4.57** vs 基线 **4.530**（[2026-11-16, 2026-12-16)、**1,144 条入窗**、剔本批两批）→ margin **+0.040 < 0.05** → `heavy_day_raw=true` 而 `blockbuster=false` → **非重磅日 0 篇 S**；**7 篇 ≥4.20** 按 `grade_caliber` 统一记 **A**（A† 标注，`grade_note` 留痕）。门① symmetric **0.545**（2612.20864 vs arXiv:2612.07365；watch 2 对判读非同质、legacy 0.462 仅对照）；门② 纯值 Top10 仅 4 个 L1 → **cap 回补一次**（去 2612.19983 4.15、补 2612.20218 4.07）→ 5 个 L1 PASS。上一组 12-14 复采 593/490、未入馆 **451 篇全已处置** → 0 漏网；`backfill-1216` 为 RSS `replace` 旧稿再公告 9 篇（首发月 2024-10~2026-10，A8/B1，最高 4.00），单列、永不记 S、不参与重磅判定。渠道②/③ 均已发布并核验。
- **上一批**：`2026-12-15`（真实批 · 12-14 周一合并公告组）判 **PASS**（G1 **2079/1632/106** 三计数一致、DATA 同值；G2 `gates_1215.json` 无缺、四字段齐（`heavy_day_raw=false` / `margin=−0.160` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项留痕（`this_run_batches_excluded=['2026-12-15']`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 **2.2%（9/417）** OK；G4 冒烟 **PASS**（106 卡、`lastThree` 含 12-15、三计数=磁盘）；G5 批次表行 + 最后更新行齐；**G6 清单 1,845/1,845 一一对应 + 必填字段齐**）。记账已写入 `data/verdicts.jsonl`（共 **27 批**）。**读数提示**：门③ today_max **4.37** vs 基线 **4.530**（[2026-11-15, 2026-12-15)、**1,105 条入窗**、剔本批）→ margin **−0.160**，非重磅日；3 篇 ≥4.20 按 `grade_caliber` 统一记 A（A† 标注），不授 S。上一组 12-11 复核 0 漏网（433 篇全已处置），本批无 backfill。渠道②/③ 均已发布并核验，渠道① 403 记第 56 批挂账。
- **上一批**：`2026-12-14`（周一状态日 · 周末 `skipDays` + 公告时刻未到）判 **N/A**（G1 **2040/1598/105** 三计数一致、DATA 同值；G2 `gates_1214.json` 走状态日分支（`today_max=null`）、`window_excludes_*` 三项齐、`this_run_batches_excluded=['2026-12-14']`；G3 授予 S=False、backfill 记 S=0、泄漏 0（本批无新稿）；R 残差「不适用」（状态日无 `nonxr` 池，**未补造** `residual_1214.json`）；G4 冒烟 **PASS**（105 卡、`lastThree` 含 12-14）；G5 批次表行 + 最后更新行齐；**G6 清单 1,806/1,806 一一对应 + 必填字段齐**）。记账已写入 `data/verdicts.jsonl`（共 **26 批**）。**读数提示**：门③ 现算 **4.537**（[2026-11-14, 2026-12-14)、**1,133 条入窗**、无追加批），**与上批同值**——出窗日 11-13 与入窗日 12-13 在 registry 中**各 0 条**，窗口内条目数与 Top10 集合均未变，故均分不变；**同值属巧合，已现算**。`today_max/margin=null`、四布尔全 false，**不构成任何重磅判断**。**性质说明**：本次是「周末 `skipDays`（12-12/12-13）+ 周一时刻未到（12-14 组 08:00 释放）」；12-11 组 485 唯一稿已由 12-12 批消化 52 篇，其余 **433 篇逐篇复核 0 漏网**；RSS 七分类**全空源**（`WROTE=0`），既无新公告也无陈旧 feed 重戳，**不存在把旧稿误计新稿的风险**。**0 处 OVERRIDE / 0 篇新评分 / 0 条 registry 变更**。
- **上一批**：`2026-12-13`（周日状态日 · 周末 `skipDays` 且早于公告时刻）判 **N/A**（G1 **2040/1598/104** 三计数一致、DATA 同值；G2 `gates_1213.json` 走状态日分支（`today_max=null`）、`window_excludes_*` 三项齐、`this_run_batches_excluded=['2026-12-13']`；G3 授予 S=False、backfill 记 S=0、泄漏 0（本批无新稿）；R 残差「不适用」（状态日无 `nonxr` 池，**未补造** `residual_1213.json`）；G4 冒烟 **PASS**（104 卡、`lastThree` 含 12-13）；G5 批次表行 + 最后更新行齐）。记账已写入 `data/verdicts.jsonl`（共 **25 批**）。**读数提示**：门③ 现算 **4.537**（[2026-11-13, 2026-12-13)、**1,133 条入窗**、无追加批），较上批 **同值**——出窗 11-12（无条目进 Top10）与入窗 12-12 批 52 条（最高 4.42 < 4.537）**均未改变 Top10 集合**，故均分不变；**同值属巧合，已现算**。`today_max/margin=null`、四布尔全 false，**不构成任何重磅判断**。**性质说明**：本次是「周末 `skipDays` + 时刻未到」**双重原因**；12-11 组 485 唯一稿已由 12-12 批消化 52 篇，其余 **433 篇逐篇复核 0 漏网**；RSS `WROTE=13` 为 cs.AI 陈旧 feed（`cur_only=0`），**未计入候选**。**0 处 OVERRIDE / 0 篇新评分 / 0 条 registry 变更**。
- **上一批**：`2026-12-12` 判 **PASS**（G1 **2040/1598/103** 三计数一致、DATA 同值；G2 `gates_1212.json` 无缺、四字段齐（`heavy_day_raw=false` / `margin=−0.117` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-12]`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 **4.0%（16/401）** OK；G4 冒烟 `SMOKE: PASS`（三计数等于磁盘、**103 卡**、`lastThree` 含 12-12、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`））。记账已写入 `data/verdicts.jsonl`（共 **24 批**）。**首判即 PASS，0 处 OVERRIDE**（七维打分全采信，总分由脚本重算）。**口径要点**：① 门③ **4.42 vs 4.537**、margin **−0.117** → `heavy_day_raw=false`、`blockbuster=false` → **0 篇 S**，是 12-05（+0.000）、12-08（−0.103）之后**又一次「高腰无顶」**；② **4 篇 ≥4.20 全部记 A**（16139 4.42 / 17342 4.35 / 17162 4.27 / 15683 4.22），脚本同时写 `grade_note`「达 S 分数线但门③ 未判重磅日」→ **不得表述为「4 篇 S」**；③ 敏感性：MirR3R EXP 5→4 → 4.27、MAGE PER 5→4 → 4.20，margin 仍为 −0.267 / −0.337，**触不到门槛（需 today_max ≥ 4.587）** → 结论方向稳健，区别于 12-11 的「临界通过」；④ **结构**：A 33/52 = **63.5%**、B 15、C 4，均值 3.711、中位 3.77——A 占比为近十批最高，但天花板低于库内 30 天均值，属**稳态高产日**而**非突破日**；⑤ **`agentic`/`reasoning` 移出 NEG_LLM 生效**：本批 COOCC 12 条零误挡（上批误挡 3 条）；⑥ **残差 4.0% 为连续第 5 批低位**（5.09 → 4.8 → 7.36 → 4.16 → 2.73 → 4.0%），**不再新增召回通道**，转优化 keep/drop 一致性与 L2 置信度（本批 `l2_conf` 全 `manual`，无 low/none，无需进 `reclass_review.md`）；⑦ **PARTIAL 比例升到 7.7%**（4/52，上批 1.7%）：ar5iv 对 12-11 组部分条目只返回落地页 → 下批抓取阶段对 <6,000 字符结果自动换源重试（`arxiv.org/abs` → HTML → ar5iv）。
- **上一批**：`2026-12-11` 判 **PASS**（G1 **1988/1550/102** 三计数一致，DATA 同值；G2 `gates_1211.json` 无缺、险过四字段齐（`heavy_day_raw=true` / `margin=+0.051` / `blockbuster=true` / `s_awarded=true`）+ 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-11]`）；G3 本批授予 S=True、backfill 记 S=0、泄漏 0；R 残差 **2.73%（12/440）** OK；G4 冒烟 `SMOKE: PASS`（三计数等于磁盘、**102 卡**、`lastThree` 含 12-11、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`））。记账已写入 `data/verdicts.jsonl`（共 **23 批**）。**首判即 PASS，无 OVERRIDE**（七维打分全采信，总分由脚本重算）。**口径要点**：① 门③ **4.58 vs 4.529**、margin **+0.051**，为 blockbuster 口径下**第 5 次**触发（11-26 +0.138 / 12-01 +0.105 / 12-09 +0.077 / 12-10 +0.143 / 本批 +0.051），但**只高出阈值 0.001**——属**机械口径的临界通过，不是稳健结论**（SpatialRT 的 PER 若记 4 → today_max 4.43 / margin −0.099 / S 全撤；NOV 若记 3 → 4.38 / −0.149），已在报告 §5.5、当期 MOC 注记、前端批次卡三处留痕；② 4.58 **低于**窗口最高分 **4.65**（`2612.12068` One-VIO），故**不得**称「整体突破」「史上最强」，只可称**单批强批次、单篇能力级突破**；③ 授 5 篇 S 是因 blockbuster 成立且 ≥4.20 恰好 5 篇（4.58 / 4.50 / 4.42 / 4.22 / 4.20），4.12 起的 5 篇按档位仍记 **A**，**未为凑数上调**；④ **COOCC 负向共现首跑验证（回应 12-10 记忆要求）**：挡下 **13** 条、误挡 **3** 条（`2612.15307` WorldScape 3.0 / `2612.15486` CROSSBOW / `2612.14580` AtlasFunGraph，均捞回并标 `recall=COOCC_RECOVERED`），保留率 **23.3%→33.3%**，但**误挡率 3/13=23.1% 不可忽略**，根因是 `agentic` / `reasoning` 两词在 XR 世界模型论文中同样常见 → **下批建议把这两词从 NEG_LLM 移出**；⑤ 残差 **2.73% 为近五批最低**（12-05 5.09% → 12-08 4.8% → 12-09 7.36% → 12-10 4.16% → 12-11 2.73%），说明 KW + 标题扩展 + COOCC 三层已基本覆盖，**暂不新增召回通道**，改为优化现有三层的精度；⑥ **结构**：60 篇中 ≥4.00 共 **11 篇**、A **37/60=61.7%**、B 15、C 3，均值 3.710、中位 3.77——顶部厚度为 12-05 以来最好（5 篇 ≥4.20），但 margin 仍**由 1 篇 4.58 单独拉动**，与 12-10 的「靠 1 篇 4.65」同型。
- **上一批**：`2026-12-10` 判 **PASS**（G1 **1928/1493/101** 三计数一致，DATA 同值；G2 `gates_1210.json` 无缺、险过四字段齐（`heavy_day_raw=true` / `margin=+0.143` / `blockbuster=true` / `s_awarded=true`）+ 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-10]`）；G3 本批授予 S=True、backfill 记 S=0、泄漏 0；R 残差 **4.2%（20/481）** OK；G4 冒烟 `SMOKE: PASS`（三计数等于磁盘、**101 卡**、`lastThree` 含 12-10、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`））。记账已写入 `data/verdicts.jsonl`（共 **22 批**）。**首次判决即 PASS，无 OVERRIDE**（七维打分全采信，总分由脚本重算）。**口径要点**：① 门③ **4.65 vs 4.507**、margin **+0.143**，为 blockbuster 口径（11-17 引入）下**第 4 次**触发——11-26（4.57 vs 4.432、+0.138）、12-01（4.57 vs 4.465、+0.105）、12-09（4.57 vs 4.493、+0.077）、本批（4.65 vs 4.507、+0.143）；**本批是四次中唯一「today_max 真正超过窗口最高分 4.57」的一次**（窗口内 4.57 四篇并列，本批 4.65 高出 0.08），但**不得据此称「整体突破」**；② **敏感性已留痕**：4.65 依赖 One-VIO 的 PER=5，若 PER 记 4 → 4.55、margin +0.043 < 0.05 → 退为非重磅日、S 撤回；且 Atlas 4.20 恰在 S 线上，NOV 若判 4 则 4.00 记 A → 报告 §5.5 与 MOC 均写明「只可称单篇能力级突破」；③ 授 2 篇 S 而非更多，因除 4.65/4.20 外最高仅 4.15（LISMO / TouchCompass 并列），**未为凑数上调**。**结构**：67 篇中 ≥4.00 仅 **10 篇**（即全部 Top10）、A 35/67=52.2%、B 24、C 6——「腰宽、顶薄」延续 12-05 起的形态，本批顶部厚度只靠 2 篇支撑。**COOCC 通道首跑结论**：命中 30 条、精确率 **7/30 = 23.3%**（KW 56.4%、标题扩展 29.0%），采纳 7 篇**全部落在世界模型族**（世界模型与仿真 6 / 评估与数据集 1）、分值 3.27–3.85、**无一进 Top10**；代价是新增 30 条人工判读。判定为「召回有效、精确率不足」→ 下批加**负向共现**（排除 LLM / RL 语境中的 `world model`）。**残差 4.16% 为近四批最低**（12-05 5.09% → 12-08 4.8% → 12-09 7.36% → 12-10 4.16%），与词表补齐同步，是「补词表优于继续兜底」的第一个正向读数（单点证据，尚不足以下结论）。
- **上一批**：`2026-12-09` 判 **PASS**（G1 **1861/1432/100** 三计数一致，DATA 同值；G2 `gates_1209.json` 无缺、险过四字段齐（`heavy_day_raw=true` / `margin=+0.077` / `blockbuster=true` / `s_awarded=true`）+ 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-09]`）；G3 本批授予 S=True、backfill 记 S=0、泄漏 0；R 残差 **7.4%（75/1019）** OK；G4 冒烟 `SMOKE: PASS`（三计数等于磁盘、100 卡、`lastThree` 含 12-09、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`））。记账已写入 `data/verdicts.jsonl`（共 **21 批**）。**首次判决即 PASS，无 OVERRIDE**（七维打分全采信，总分由脚本重算）。**口径要点**：① 这是 blockbuster 口径（11-17 引入）下**第 3 次**触发——11-26（4.57 vs 4.432、+0.138、3 篇 S）、12-01（4.57 vs 4.465、+0.105、3 篇 S），本批 **4.57 vs 4.493、+0.077、2 篇 S**；② **必须明说 4.57 只是追平窗口内最高分**（2611.11169 / 2611.32198 / 2611.36099 三篇并列 4.57），真正被突破的是 Top10 **均分**（4.493），不得表述为「史上最强论文」；③ 授 2 篇 S 而非 3，因只有 2 篇 ≥4.20（4.15 三篇按档位仍记 A），**未为凑数上调**。**残差价值创新高**：1,019 条里捞回的 20 篇中 **13 篇落 A 档及以上（S1/A12/B5/C2）**，且**当日第 1 名（LoopMap 4.57）出自残差桶**——这是该机制上线以来最强的一次证据；但代价是 7.36% 的 rate 明显高于近三批（12-05 5.09% / 12-08 4.8%），漏检结构连续第三批指向「世界模型 / 4D 场景生成 / 铰接资产」，**下批应改关键词表而非继续兜底**。**结构**：103 篇中 3.70 上 12 篇、3.85 上 9 篇、4.00 上 8 篇（**32 篇 = 31% 聚在三个刻度**），NOV=5 仅 1 篇（`2612.10476`）→ 典型的「工程成熟、范式平静」形态。
- **上一批**：`2026-12-08` 判 **PASS**（G1 **1758/1342/99** 三计数一致（DATA 同值）；G2 `gates_1208.json` 无缺、险过四字段齐（`heavy_day_raw=false` / `margin=−0.103` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-08]`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 **4.8%（19/397）** OK；G4 冒烟 `SMOKE: PASS`（三计数等于磁盘、99 卡、`lastThree` 含 12-08、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`））。记账已写入 `data/verdicts.jsonl`（共 **20 批**）。**口径修正（本批新增）**：`gates_1208.json` 首版把库内 Top10 明细写成 `lib_top10`，与 `check_release` 期望的 `top10_lib` 不一致 → 首判 **WARN**；按别名统一回 `top10_lib` 后重判 **PASS**（下游无消费方受影响的核查已完成，`build_scored_1208.py` 同步改字段名）。**读数提示**：`today_max=4.39` 低于基线 **4.493**（margin **−0.103**）→ `blockbuster=false` → **不授 S**；**5 篇达 4.20 线**（4.39 触觉 / 4.32 注视意图 / 4.30 相机漂移 / 4.27 3D 记忆 / 4.22 4D 手部）全部记 **A†**——是 11-27 之后「达线篇数最多、margin 仍为负」的一批，结构上「腰更宽、顶更薄」（A 39/58 = 67.2%、B 16、C 3，≥4.00 仅 10 篇）。**险过计时**：门③ 已三次险过（11-18 +0.027 / 11-21 +0.007 / 12-05 +0.000）吃掉 3 个潜在 S，本批直接 −0.103；规则复审触发条件仍是「事后被判定为重磅却记 A」，**本批无此实例**，故不改 margin 阈值。**残差复核价值（本批最强证据）**：Top10 中 **5 席**（#3 Re-Aim 4.30 / #4 Ithaca 4.27 / #7 RIM-Hash 4.07 / #9 GeoStitch 4.07 / #10 Onto 4.05）由残差清单捞回；连续第 2 批「world model / 3D memory / revisiting」措辞构成关键词盲区 → **建议把这三条补进关键词表**，否则每日仍需人工通读约 400 条兜底。**0 处 OVERRIDE**（七维打分全采信，总分由脚本重算）。
- **上一批**：`2026-12-07`（周一凌晨状态日 · 12-07 组尚未释放）判 **N/A**（G1 **1700/1287/98** 三计数一致（DATA 同值）；G2 `gates_1207.json` 走状态日分支、`window_excludes_*` 三项齐；G3 授予 S=False、backfill 记 S=0、泄漏 0（本批无新稿）；R 残差「不适用」（状态日无 `nonxr` 池，**未补造** `residual_1207.json`）；G4 冒烟 **PASS**）。记账已写入 `data/verdicts.jsonl`（共 **19 批**）。**读数提示**：门③ 现算 **4.493**（[2026-11-07, 2026-12-07)、**892 条入窗**、无追加批），较上批 4.507 **降 0.014**——出窗 `2611.06817`（4.57，11-11 批）、入窗 `2612.00969`（4.43，12-03 批）。`today_max/margin=null`、四布尔全 false，**不构成任何重磅判断**。**性质说明**：12-05 / 12-06 为周末 `skipDays`（无日组），12-07 组按公告时刻（08:00 北京时间）**尚未释放**——本次是**时刻未到**，不是「跳空」也不是「停摆」；六路 listing + API + RSS + abs 抽检一致，站点可读。**0 处 OVERRIDE / 0 篇新评分 / 0 条 registry 变更**。
- **上一批**：`2026-12-06`（周日状态日 · 周末 `skipDays`）判 **N/A**（G1 **1700/1287/97** 三计数一致（DATA 同值）；G2 `gates_1206.json` 走状态日分支、`window_excludes_*` 三项齐；G3 授予 S=False、backfill 记 S=0、泄漏 0（本批无新稿）；R 残差「不适用」（状态日无 `nonxr` 池，**未补造** `residual_1206.json`）；G4 冒烟 **PASS**）。记账已写入 `data/verdicts.jsonl`（共 **18 批**）。**读数提示**：门③ 现算 **4.507**（[2026-11-06, 2026-12-06)、**904 条**入窗、无追加批），较上批 4.500 **升 0.007**——出窗 `2612.00969`（4.43，12-03 批）、入窗 `2612.05911`（4.50，12-05 批），差值 +0.07/10。`today_max/margin=null`、四布尔全 false，**不构成任何重磅判断**。**性质说明**：本次不是「工作日跳空」（同 10-29 / 11-12 / 11-27 三例），而是**周末 `skipDays` 的正常节律**——12-04（周五）组已由 12-05 批完整处理，周末提交将于周一 08:00 北京时间并入下一组。**0 处 OVERRIDE / 0 篇新评分 / 0 条 registry 变更**。- **上一批**：`2026-12-05` 判 **PASS**（G1 **1700/1287/96** 三计数一致（DATA 同值）；G2 `gates_1205.json` 无缺、四字段齐 + 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-05, backfill-1205]`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 **5.09%** OK；G4 冒烟 PASS）。记账已写入 `data/verdicts.jsonl`（共 17 批）。**读数提示**：`today_max=4.50` 回到 4.50 档，但与基线 `4.500` **恰好持平**（`margin=+0.000 < 0.05`）→ `heavy_day_raw=true` 而 `blockbuster=false` → **不授 S**，4.50 SLAM3R-V2 记 **A†**；这是 11-18（+0.027）、11-21（+0.007）之后**第 3 次「险过」**，同一条款已连续吃掉 3 个潜在 S，建议下次复审时讨论「margin 阈值 0.05 是否过严」。**门② 6 赛道**，脱离 12-03 / 12-04 连续两批「恰好 =5」贴线状态，那条「连续 5 日 =5 赛道」的复审计时**归零重计**。**结构**：A 36/68（52.9%）、**仅 7 篇 ≥4.00**（12-04 为 17 篇）、其中 **2 篇 ≥4.20**（4.50、4.20），Top10 均分 **4.083**（12-04 为 4.139）——「厚腰薄顶」比上批更极端：**腰更宽（B 27 篇）、顶更薄（≥4.00 由 17 降到 7）**，这正是 margin 只能顶到 0.000 的直接原因。重建与SLAM 全批 13 篇（17.6%）、Top10 占 3 席，未达需拆分细分的阈值。本批 **0 处 OVERRIDE**（子代理七维分值全采信，总分由主会话重算）。
- **上一批（2026-12-04）**：`2026-12-04` 判 **PASS**（G1 **1626/1218/94** 三计数一致（DATA 同值）；G2 `gates_1204.json` 无缺、四字段齐 + 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-04, backfill-1204]`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 4.03% OK；G4 冒烟 PASS）。记账已写入 `data/verdicts.jsonl`（共 16 批）。**读数提示**：`today_max=4.30` 比上批 4.43 低 0.13，margin 由 −0.067 扩大到 **−0.200**，为**连续第 2 日无 S**；本批结构是「厚腰薄顶」——A 级 42/56（**75%**）、**17 篇 ≥4.00**，但仅 **2 篇 ≥4.20**，Top10 均分 **4.139**（12-03 为 4.214），说明缺的是顶部而非中位。**门② 恰好 =5 赛道，连续第 2 批贴线**（12-03、12-04），距 §4 规则复审触发条件「门② 连续 5 日恰好 =5 赛道」还剩 3 天，需持续记账；同时本批「交互与输入」「空间计算与UI」两赛道 0 篇（12-03 这两条各占 Top10 两席），可能是关键词表覆盖问题而非领域冷清。
- **2026-12-03 批（再上一批）**：`2026-12-03` 判 **PASS**（G1 **1564/1160/92** 三计数一致（DATA 同值）；G2 `gates_1203.json` 四字段齐 + 窗口三项留痕；G3 授予 S=False、backfill 记 S=0、泄漏 0；R 残差 3.06% OK；G4 冒烟 PASS；门③ 4.43 vs 4.497、margin **−0.067** 为整改以来最接近线的一次未达）。**留档差异**：该批**未同步** `MOC-总索引.md` 的批次表行 / 速查入口 / 文献库计数 / 状态注记，已在 12-04 批补齐（状态注记标注「于 2026-12-04 批次补记」）——**这是流程缺口而非内容错误**，后续批次须把总索引同步列入收尾清单逐条打勾。
- **2026-11-22（周日状态日）**：`check_release.py` → **WARN**（G1 1082/718/**74** PASS、G2 `gates_1122.json` 字段齐 PASS、G3 无泄漏 PASS；R 项因状态日未生成 `residual_1122.json` 报「未执行」）。**WARN 不阻塞发布**，如实登记而非补造残差文件；未 `--record`（状态日无批次，沿用 11-13/11-16 状态日不记账惯例）。
- **2026-11-23（周一凌晨状态日）**：`check_release.py` → **WARN**（G1 1082/718/**75** PASS、G2 `gates_1123.json` 字段齐 PASS、G3 无泄漏 PASS；R 项「未执行」= 状态日无 `nonxr_1123`，**未补造**）。四源一致：listing 7/7 最新公告日 11-20、缓存穿透与跨学科复验一致、API 前沿 11-19 + 三日区间各 0 篇、RSS `WROTE=0 OK_CATS=7/7`。**下一批（11-24 周二 02:30）才处理周末 11-21/11-22 提交积压**。

- **读数修正（2026-11-21）**：残差漏检率 **1.6%（7/431，95% CI 约 0.7%–3.3%）**，与 11-20 的 2.8%（12/434）同处低位，连续两批远低于 12% 上报阈值。三批实测（2.8% / 1.6%）均显著低于早期 100 条抽样给出的 7.0%，**抽样值只作上界**。

- **读数修正（2026-11-20）**：残差漏检率首跑实测 **2.8%（12/434，95% CI 约 1.6%–4.8%）**，
  是此前 100 条抽样的 7.0%（折算 25–102 篇/批）的 1/2.5。**全量扫描优于抽样，后续引用以实测为准**，
  7% 仅作上界参考。按 2.8% 折算：约 **12 篇/批**被判应收录，本批采纳 3 篇入馆。
- **门③ 口径反事实测算（2026-11-27，仅测算未改规则）**：把 S 稿从窗口 top10 剔除后重算均值，逐日对比：

  | 批次 | today_max | 均值(现) | 均值(剔S) | margin(现) | margin(剔S) | 是否翻转 |
  |---|---:|---:|---:|---:|---:|---|
  | 11-18 | 4.43 | 4.403 | 4.347 | +0.027 | +0.083 | **会翻成 S** |
  | 11-21 | 4.43 | 4.423 | 4.372 | +0.007 | +0.058 | **会翻成 S** |
  | 11-26 | 4.57 | 4.432 | 4.385 | +0.138 | +0.185 | 不变（已授 S） |
  | 11-27 | 4.35 | 4.459 | 4.385 | −0.109 | −0.035 | 不变 |

  结论：现行口径确实更严，但只影响 11-18 / 11-21 两篇 4.43。**暂不改**——预设触发条件
  （S 连续 15 天为 0）未命中：11-26 恰是第 15 天，授出 3 篇 S（4.57/4.40/4.38，margin +0.138）。
  且两种口径都自洽，「打败近 30 天最强阵容」更符合「不虚构 S」的立场。改口径前须重跑本表并写明理由。

- **判决记账**：`python scripts/check_release.py --record` 会把本批判决写入 `data/verdicts.jsonl`
  （按批次日幂等：`{batch, verdict, counts, gate3, residual_rate, reasons, at}`）。
  三档语义：`PASS` 全绿；`WARN` 有诊断性问题但不阻塞（如残差复核未执行、漏检率 >12%）；
  `FAIL` 硬门不过（计数不一致 / 留痕缺失 / 档位泄漏），**不得发布**。

- **规则复审触发条件（预先定义，避免凭感觉改规则）**：
  1. **S 连续 15 天为 0**（当前 11-16~11-21 已 6 天；历史最长空档 10-20→11-06 共 17 天，故 6 天不算异常）；
  2. 残差 rate **连续 3 日 >12%**（已在 §3 红线）或 **连续 10 日 <0.5%**（说明扫描无收益，考虑降频）；
  3. 门② 连续 5 日恰好 =5 赛道（贴线）→ 复核赛道覆盖口径是否过松；
  4. 出现「事后被判定为重磅、当时却记 A」的实例 → 复核 margin 阈值（0.05）。
  以上任一触发才动规则；未触发时**代码与任务说明保持不动**。
- **有效性边界（截至 11-21）**：已证明「防通胀有效」（S 不再按分数自动发，两次险过被挡）
  与「可观测有效」（召回缺口从不可见变为每日一个数）；**尚未证明**阈值最优与召回充分
  （残差仅 2 个样本点：2.8% / 1.6%）。

## 5. 每轮自检清单（收尾前逐条打勾）

**2026-12-17（真实运行 · 12-16 周三公告组 · 主批 50 篇 + backfill-1217 5 篇 · 重磅日 2 S）**

- [x] 漏网对账先行：`audit_listing_1217.py` 7/7 分类 exit 0，最新公告日全 2026-12-16；12-16 组 710 槽位 / 588 唯一（CV 234 / GR 10 / HC 35 / MM 11 / RO 110 / AI 298 / IV 12），12-17 组 `declared=None`；12-15 组复采 1,168/1,001、未入馆 920 篇全部入处置集合（摘要覆盖 1.0000、KW 命中 86 全已处置）→ 0 漏网
- [x] 数据源探测：API（export + arxiv.org）200/200；RSS 200，items 333、`lastBuildDate` Wed 16 Dec 2026 05:32:12 UTC（skipDays 含周六/日）；abs 抽检 200 含 Abstract
- [x] RSS `--no-filter` **859 条**（new 412 / replace 271 / cross 176），listing 覆盖率 588/588 = **1.0000** → 免 id_list
- [x] 甄别：KW 59 + 标题扩展 27 + COOCC 13 = 99（COOCC 负向/无锚点挡 12）→ `nonxr` 488 / `old_replace` 22 / `inreg` 1（2612.22282 CamTrace）；池 99 + 残差 15 = 114 → 人工 keep 50 / drop 64（机器人 25 / 遥感 12 / 泛 CV 11 / LLM 10 / 医学 6 / 未归组 0）
- [x] 残差复核：`residual_scan.py dump/ingest 1217` 扫描 **488 条**、疑似 **15 条（3.07%）**、采纳 15（化身与人体 4 / 生成与世界模型 4 / 空间感知与建图定位 3 / 三维表征与渲染 2 / 感知与认知 2）；只报警不入库，采纳者走全流程
- [x] 全文：`fetch_1217.py`（55 篇 = 主池 50 + backfill 5）→ **55/55 L0/FULL**，无 PARTIAL/失败/429；manifest 1,935→**1,990**（O-15 未复发）；G6 1,990/1,990；首跑 33 篇后 `_manifest.json` 文件锁 `PermissionError`，前台重跑 55/55 闭环
- [x] 评分：4 组子代理（g00–g03：14/14/14/13）产出 `scores_g0X_1217.json` / `notes_digest_g0X_1217.json` 合并；主批 **S2 / A33 / B9 / C6**、均值 3.624；backfill **A5**；`OVERRIDE={}` 未做校准调整；无 grade_note（两篇 ≥4.20 均授 S）
- [x] 三关：门① **0.545** PASS（watch 4 对：0.545/0.533/0.400/0.400 均非同质、legacy 0.571 仅对照）；门② **4 个 L1 纯值即达 PASS**（空间感知 1 / 三维表征 3 / 生成与世界 3 / 化身与人体 3，未回补）；门③ **4.65 vs 4.551**（[2026-11-17, 2026-12-17)、1,234 条入窗、剔本批两批）margin **+0.099**、heavy_day_raw=true、blockbuster=true、s_awarded=true → **重磅日授 S 2 篇（2612.23926 4.65 / 2612.24861 4.27）**
- [x] 产物：registry **2,169→2,224**（备份 `registry.jsonl.bak-20261217`）/ notes **1,757**（+49）/ daily **110**（+2）/ MOC 期次 **55**；`MOC-2026-12-17.md` + `MOC-backfill-1217.md` + 总索引（备份 `.bak-20261217`）；报告 `XR-Daily-Report-2026-12-17.md`、`XR-Backfill-Report-1217.md`（§七发布记录已回填；`%%` 残留 0）
- [x] 前端：`BATCH_LABELS` 补 `2026-12-17` + `backfill-1217`；`build_frontend.py` verified **2224/1757/110**；内联 JS 块 `node --check` PASS；`smoke_hub.mjs` **PASS**（自选端口 + 独立 profile；DATA=DISK、lastThree 含 12-17、40 卡、隐藏/弹层/排序全 true、`PAGE_ERRORS: none`）
- [x] `check_release.py` **PASS**（G1 2224/1757/110、G2 四字段+窗口、G3 授予 S=True/backfill S=0/泄漏 0、R 3.1% OK、G5 PASS、G6 1,990/1,990；自动记账 29 批）；`check_audit_guard.py` PASS（50 份、违规 0）；`check_rules.py` PASS；unittest 38 例 OK；`health.py` 无劣化（审计中 1217 新增脚本已清除 R1/R2 违规）
- [x] 渠道② 实际推送并核验：commit `c205261` → 增量 124 blob（未变 4,366、删除 0）→ main **`d483714c`** → deploy run `49881300122` success（CI `49881299784` success）→ 线上 206 / 11,105,225 bytes / DATA 2224-1757-110 / 12-17 卡 50 篇 avg 3.624 max 4.65 / backfill-1217 卡 5 篇；归一化 `meta.generated` 后 md5 `48a83e34…` 判等
- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 200、产物 11,107,229 bytes（平台注入 +2,004）、DATA 段 6,761,307 相同且 JSON 判等 True、三计数一致（未新建节点）
- [x] 文档回填推送：commit `4b1569b`（STATUS/报告/run_log 回填 + 发布核验脚本）→ `push_to_github.py --incremental` 增量 10 blob → main `dc20f9f9` → CI run `49882520932` success、Deploy Pages run `49882520923` success；`web/xr-paper-hub.html` 未入库（`.gitignore`），线上 DATA 仍 2224/1757/110



**2026-12-16（真实运行 · 12-15 周二公告组 · 主批 81 篇 + backfill-1216 9 篇 · 0 S）**

- [x] 漏网对账先行：`audit_listing_1216.py` 7/7 分类 exit 0，最新公告日全 2026-12-15；12-15 组 1,168 槽位 / 1,001 唯一（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21），12-16 组 `declared=None`；12-14 组复采 593/490、未入馆 451 篇全部入处置集合（摘要覆盖 1.0000、KW 命中 24 全已处置）→ 0 漏网
- [x] 数据源探测：API（export + arxiv.org）200；RSS 200，items 610、`lastBuildDate` Tue 15 Dec（工程早于公告释放）；abs 抽检 200 含 Abstract
- [x] RSS `--no-filter` **1,522 条**（replace 521），listing 覆盖率 1,001/1,001 = **1.0000**
- [x] 甄别：KW 93 + 标题扩展 42 + COOCC 29 = 164（COOCC 挡 30）→ `nonxr` 837 / `old_replace` 50 / `inreg` 0；人工 keep 58 / drop 106（机器人 45 / 泛 CV 23 / 遥感 19 / LLM 12 / 医学 7 / 未归组 0）
- [x] 残差复核：`residual_scan.py` 扫描 **837 条**、疑似 **23 条（2.75%）**、采纳 23（生成与世界模型 6 / 化身与人体 5 / 三维表征 5 / 空间感知 4 / 评测与数据 3）；只报警不入库，采纳者走全流程
- [x] 全文：`fetch_1216.py`（67 篇）+ `fetch_residual_1216.py`（23 篇）→ **90/90 L0/FULL**，无 PARTIAL/失败/429；manifest 1,845→1,912→**1,935**（O-15 未复发）；G6 1,935/1,935
- [x] 评分：6 组子代理产出 `scores_g0X_1216.json` / `notes_digest_g0X_1216.json` 合并；主批 **S0 / A51 / B16 / C14**、均值 3.617；backfill **A8 / B1**；7 篇 ≥4.20 记 A†；`OVERRIDE={}` 未做校准调整
- [x] 三关：门① **0.545** PASS（watch 2 对非同质，legacy 0.462 仅对照）；门② **纯值 4 L1 → cap 回补一次**（去 2612.19983 4.15、补 2612.20218 4.07）→ **5 L1** PASS；门③ **4.57 vs 4.530**（[2026-11-16, 2026-12-16)、1,144 条入窗、剔本批两批）margin +0.040、heavy_day_raw=true、blockbuster=false → 0 S
- [x] 产物：registry **2,079→2,169**（备份 `registry.jsonl.bak-20261216`）/ notes **1,708**（+76）/ daily **108**（+2）/ MOC 期次 **54**；`MOC-2026-12-16.md` + `MOC-backfill-1216.md` + 总索引（备份 `.bak-20261216`）；报告 `XR-Daily-Report-2026-12-16.md`、`XR-Backfill-Report-1216.md`（§七发布记录已回填；`%%` 残留 0）
- [x] 前端：`BATCH_LABELS` 补 `2026-12-16` + `backfill-1216`；`build_frontend.py` verified **2169/1708/108**；内联 script `node --check` OK；`smoke_hub.mjs` **PASS**（端口 9621 + 独立 profile；DATA=DISK、lastThree 含 12-16、隐藏/弹层/排序全 true、`PAGE_ERRORS: none`）
- [x] `check_release.py` **PASS**（G1 2169/1708/108、G2 四字段+窗口、G3 授予 S=False/backfill S=0/泄漏 0、R 2.75% OK、G5 PASS、G6 1,935/1,935；自动记账 28 批）；`check_audit_guard.py` PASS（49 份、违规 0）
- [x] 渠道② 实际推送并核验：commit `ff9b23d` → 增量 162 blob（未变 4,203、删除 0）→ main **`02088d6a`** → deploy run `49623064170` success → 线上 206 / 10,893,592 bytes / DATA 2169-1708-108 / 12-16 卡 81；md5 差异仅在 `meta.generated`（归一化后 `32969f59…` 判等）
- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 200、产物 10,895,596 bytes（平台注入 +2,004）、DATA 段 6,629,033 相同且 JSON 判等 True、三计数一致（未新建节点）



**2026-12-15（真实运行 · 12-14 周一合并公告组 · 39 篇 · 0 S）**

- [x] 漏网对账先行：`audit_listing_1215.py` 7/7 分类 exit 0，最新公告日全 2026-12-14；12-14 组 593 槽位 / 490 唯一、逐分类 `declared=got`；12-12/12-13/12-15 组 `declared=None`；上一组 12-11 未入馆 433 篇全部已处置 → 0 漏网无 backfill
- [x] 数据源探测：API 双主机 200、前沿 12-11；RSS cs.CV 200（261 items、`lastBuildDate` Mon 14 Dec 05:03 UTC）；abs `2612.16144` 抽检 200 含 Abstract
- [x] RSS `--no-filter` **712 条**（new 338 / replace 222 / cross 152，`published` 全 2026-12-14），listing 覆盖率 490/490 = **1.0000**
- [x] 甄别：KW 43 + 标题扩展 19 + COOCC 11 = 73 → `nonxr` 417 / `old_replace` 23 / `coocc_dropped` 3 / `inreg` 0；人工定稿池 82（73 + 残差 9）→ keep 39 / drop 43（未归组 0）
- [x] 残差复核：`residual_scan.py dump/ingest 1215` 扫描 **417 条**、疑似 **9 条（2.2%，近 6 批低位）**、采纳 9；只报警不入库，采纳者走全流程
- [x] 全文：`fetch_1215.py` → **39/39 L0/FULL**，无 PARTIAL/失败/429；manifest 1,806→**1,845**（39/39，O-15 未复发）；G6 1,845/1,845
- [x] 评分：4 组（10/10/10/9）× 主会话按标准权重重算 → **S0 / A23 / B11 / C5**，均值 3.602、中位 3.77；3 篇 ≥4.20（PolySplat 4.37 / WorldMemory 4.35 / EPO 4.22）记 A†
- [x] 三关：门① **0.500** PASS（watch 2 对非同质，legacy 0.429 仅对照）；门② **7 个 L1** PASS（纯值即达、未回补）；门③ **4.37 vs 4.530**（[2026-11-15, 2026-12-15)、1,105 条入窗、剔本批）margin −0.160、blockbuster=false → 0 S
- [x] 产物：registry **2,040→2,079**（备份 `.bak-20261215`）/ notes **1,632** / daily **106** / MOC 期次 **53**；`MOC-2026-12-15.md` + 总索引五处（备份 `MOC-总索引.md.bak-20261215`）；报告 31,858 字符（§七已回填）
- [x] 前端：`build_frontend.py` verified **2079/1632/106** + `BATCH_LABELS` 补 12-15；内联 script `node --check` OK；`smoke_hub.mjs` **PASS**（自选端口 + 独立 profile，DATA=DISK、lastThree 含 12-15、零页面异常）
- [x] `check_release.py` **PASS**（G1 2079/1632/106、G2 四字段+窗口、G3 授予 S=False/泄漏 0、R 2.2% OK、G5 PASS、G6 1,845/1,845；自动记账 27 批）
- [x] 渠道① 现测不可用（工具集无 `workbuddy_sites_deploy`、站点 403/3,174 bytes）→ 第 **56** 批挂账，未声称已发布
- [x] 渠道② 实际推送并核验：commit `c2fed61` → 增量 122 blob → main **`40319489`** → deploy run `49368354111` success → 线上 200 / 10,551,367 bytes / md5 `def6c1b8…` = 本地 LF 归一化 / DATA 2079-1632-106 / 12-15 卡 39
- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 200、产物 10,553,371 bytes（平台注入 +2,004）、DATA 段 6,416,906 相同且 JSON 判等 True、三计数一致（未新建节点）


**2026-12-14（状态日 · 每日流水线）**

- [x] 漏网对账先行：`audit_listing_1214.py` 7/7 分类 exit 0，最新公告日全 12-11；三日组 `declared=None`；未入馆 433 篇摘要覆盖 1.0000、KW 命中 35 篇全在上批处置集合 → 0 漏网
- [x] 数据源探测：API 双主机 200、前沿 12-10；`submittedDate` 12-12/12-13/12-14 六查询 total 全 0；RSS `WROTE=0 OK_CATS=7/7` 全空源（无陈旧 feed）；abs 抽检 200
- [x] 残差复核：状态日不适用（无 `nonxr_1214`），**未补造** `residual_1214.json`；rate 跟踪连续 5 批低位（4.0%）
- [x] 门③ 现算：4.537（[2026-11-14, 2026-12-14)、1,133 条入窗、无追加批）；`gates_1214.json` 保留 `heavy_day_raw`/`margin`/`blockbuster`/`s_awarded` 四字段
- [x] 产物：`papers/daily/2026-12-14/{7dim-table.md,run_log.md}`、`reports/XR-Daily-Report-2026-12-14.md`、总索引五处（顶部叙述 / 状态注记 / 速查入口 / 最后更新 / 批次表行，备份 `.bak-20261214`）
- [x] 前端：`build_frontend.py` verified **2040/1598/105**；内联两块 script `node --check` OK；`smoke_hub.mjs` **PASS**（DATA=DISK、lastThree 含 12-14、零页面异常）
- [x] `check_release.py` **N/A**（G1/G2/G3/G5 PASS、G6 1,806/1,806 OK，自动记账 26 批）；无 `--record` 手填
- [x] 渠道① 现测不可用（工具集无 `workbuddy_sites_deploy`、站点 403/3,174 bytes）→ 第 **55** 批挂账，未声称已发布
- [x] 渠道② 实际推送并核验：commit `67c0a34` → 增量 26 blob → main **`151cbe1f`** → deploy `49148139285` success → 线上 200 / 14,048,527 bytes / md5 `ede86627…` = 本地 LF 归一化版
- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 200、产物 14,051,182 bytes、DATA 三计数一致（未新建节点，链接恒定）


**2026-12-13（非流水线会话 · O-15 精确归因 + 清单字段归一 + G6 硬门 + 报告回填）**

- [x] **O-15 精确归因（更正 12-12 结论）**：真正成因是 **2026-12-05 那次运行用了仓库外的脚本变体**，把清单从 1,384 条整体覆盖成 19 条（净丢 1,365 条）。三条证据：① 当日两个日志格式 `=== {id} ===` / `L0 成功: N 字符` 与仓库脚本 `[1/N] {id} 抓取中...` 完全不同，且全库只有这两个是该格式；② 残留条目字段集 `chars/evidence/level/source/title`（无 `fetched`、用 `source` 而非 `url`）与仓库脚本不同；③ `git show e335470:scripts/fetch_fulltext.py` 第 281–308 行确认仓库脚本自初始提交起就是「读入 → update → 写回」。12-05 后 7 批增量（19→78→181→248→308→360）与各批入馆篇数（59/103/67/60/52）逐一吻合 → 合并写入此后一直正常
- [x] **我的漏检留痕**：12-12 报告写「累计 360，O-15 未复发」是**把事故指纹当正常值** —— 360 正是 12-05 后从 19 重新累积的结果，当时磁盘顶层已有 1,761 份 .txt。验证只做了故障注入（防未来），**没做存量完整性核对（查历史）**；12-08 记录里「抓前 19」这个数字本就可疑，连续 7 批无人追问
- [x] **清单字段归一**：新建 `scripts/normalize_manifest.py`（幂等，默认 dry-run）→ `source`→`url` **1,387 条**、78 条缺 `chars`/`url` 的残缺条目由 .txt 头部与正文长度补全、97 条缺 `fetched` 的由 mtime 补并标 `fetched_src`（mtime 可信度已核：12-05 的 74 条落在 02:38:10–02:40:11，与日志吻合）。**chars 推算算法已验证：1,677 条既有 chars 的条目与「正文长度」100% 吻合、0 条不等**。归一后 1,806 条必填字段齐全、0 条残留 `source`
- [x] **修正 `backfill_manifest.py`**：头部映射此前把 `URL` 误写成 `source`（会让下游 `MAN[id].get('url', '—')` 静默输出 `—`），改为 `URL`/`SOURCE` → `url`；加派生文件显式跳过（4 × `.joined`、`_top10_condensed`、`_top10_wrapped`）；落盘改「临时文件 + `os.replace`」原子写。复跑验证幂等：0 可回填、0 冲突、0 不可解析
- [x] **新增 G6 全文清单完整性硬门**（`check_release.py`）：清单与 .txt 一一对应 / 必填字段 `level`+`evidence`+`chars`+`url`+`fetched` 齐 / 条目数不低于上次提交 / `source` 残留记 WARN；状态日同样执行。**故障注入实测**：删一条 + 清空 `chars` + 加 `source` 三类故障全部捕获，VERDICT 由 N/A 转 FAIL、退出码 1；正常态退出码 0
- [x] **12-13 报告回填**：修 §7.4 重复标题（原有两行 `### 7.4 发布记录`）；渠道② 补全当日 **4 次**推送（`61291d45` / `d5c0cd8e` / `b0edd362` / `10b06043`，含 UTC 与北京时间对照、说明后 3 次不触碰 `web/xr-paper-hub.html` 故线上产物不变）；新增 §7.5 全文清单修复（现象 / 根因 / 修复 / 遗留风险）
- [x] **自动化 prompt 更新**：第 4 步加「严禁使用仓库外的 fetch_fulltext 变体脚本」；条款 9 补 G6；新增**条款 13 全文清单完整性**（每批必做条数比对 / G6 口径 / 字段统一为 `url` / 不得删除或移动 `data/fulltext/` 下的 .txt）
- [x] **新开放项 O-19**：全文 `.txt` 共 **141.9 MB**（1,812 份）被 `.gitignore` 排除，只有本地一份、**无任何备份**。清单丢了可由 .txt 重建（本次已验证可行），反向不可 —— 1,598 份笔记的 `chars`/`evidence` 断言依赖它（**当日已闭环，见下两条**）
- [x] **O-19 处置**：新建 `scripts/backup_fulltext.py`（zipfile 逐文件 `write(arcname=相对路径)`，**保留目录结构**，勿用 `Compress-Archive`）→ `backups/fulltext-20261213-1721.zip` **48.5 MB**（压缩率 34.2%）、1,812 项、sha256 `0847c9a9…740a6`；自检三项全过（全部条目可读 / CRC 通过 / 条目数一致）。`backups/` 已加 `.gitignore`。**如实记录局限**：同盘备份只能防误删、误改、脚本覆盖，**不能防磁盘故障**；真冷备需用户复制到另一块物理盘或远端
- [x] **三个小瑕疵已修**：① `verdicts.jsonl` 的 `at` 改为**保留首次记账时间**、重跑时刻记入 `rechecked_at`（12-13 记录的 `at` 已从被覆盖的 16:55 恢复为原始 02:41，复检 17:20）；② `backfill_manifest.py` 的 `indent=0` → `indent=1`，与 `normalize_manifest.py` 一致，消除两种缩进交替的 diff 噪音；③ G6 单调性在取不到 HEAD 版本清单时（非 git 环境 / 清单未提交）**不再静默跳过**，改记 WARN
- [x] **线上产物字节级核验完成**（分段 Range 下载 14,027,160 bytes，360 s）：md5(LF 归一) `f4d8212a7c1820b366284d75c762c910`，与 12-13 报告记录**逐字一致**，含 `const DATA` 与 `2026-12-13`。另用 `git hash-object` 与 `gh api .../contents/web/xr-paper-hub.html` 比对 blob sha（`79b762e0…8362`）本地远端一致 → 推送前后前端文件未变
- [x] **O-19 闭环（异地冷备）**：本机仅两块物理盘（Disk 0 = 80 GB / Disk 1 = 500 GB），第二块盘即 C:，与「不允许建在 C 盘」规则冲突 → 改走**远端**。上传至 GitHub Release `backup-fulltext-20261213`（zip 50,844,970 bytes + 元数据 json，state=uploaded）；**远端 asset digest 与本地 sha256 逐字一致**（`0847c9a995562b890fd4c7b8e4f6e1d90d1803af329f906c75987d816cb740a6`），无需下载即可确认完整。仓库为 PUBLIC，备份内容为 arXiv 公开全文

**2026-12-13（状态日 · 0 新稿 · 12-11 组复采 0 漏网）**

- [x] 对账先于拉取：`audit_listing_1213.py` **7/7 exit 0**，最新公告日**全部 2026-12-11**，12-11 组 **601 槽位 / 485 唯一**；`NEW_DAYS=[12-12,12-13]` 两日 `declared=None`/`got=0`（周六/周日 `skipDays`）
- [x] 上一公告组（12-11）复采逐分类 `declared=got`（208/11/18/3/94/260/7）→ 未入馆 **433**，`check_prev1211_1213.py` 三判据全成立 + 摘要覆盖 **1.0000** + KW 命中 35 篇全在处置集合 → **`unhandled=0`、0 漏网无 backfill**
- [x] 八路互证：listing / 缓存穿透 `cb=1213a` / `pastweek` 7/7 / 跨学科 3/3 / API 双主机 200 + 前沿 12-10 / API `submittedDate` 12-12·12-13 total 0 / RSS 7 分类（cs.AI `cur_only=0` 陈旧 feed）/ `abs` 抽检 200 → 一致
- [x] 残差复核：**不适用**（无 `nonxr_1213`），**未补造** `residual_1213.json`；今日 RSS 13 条 KW 命中全属陈旧 feed，未计入
- [x] 门③ **现算 4.537**（[2026-11-13, 2026-12-13)、**1,133 条入窗**、无追加批）；`today_max=null`、`margin=null`、四布尔全 false → **不授 S**；与上批同值已注明属巧合
- [x] 产物：`papers/daily/2026-12-13/{7dim-table,run_log}.md`（7dim 为上一批 52 篇前沿参考）、`reports/XR-Daily-Report-2026-12-13.md`；registry **未变更**（2040）、notes **未新增**（1598）
- [x] 总索引五处：顶部文献库/批次叙述行 + 状态注记段 + 速查入口（最新运行状态 / 上一期）+ 批次表「—」占位行 + `最后更新` 行（备份 `MOC-总索引.md.bak-20261213`）
- [x] 前端：`BATCH_LABELS` 补 12-13 标签 → `build_frontend.py` `verified {'papers':2040,'notes':1598,'batches':104}`；两块内联脚本 `node --check` SYNTAX_OK
- [x] 发布门 `check_release.py` **N/A**（G1/G2/G3/G5 全 PASS；R 不适用；记账 **25 批**）；`check_audit_guard.py` PASS（46 份 / 守卫 28 / 违规 0）
- [x] 冒烟 `smoke_hub.mjs`（未指定端口 → 自动选空闲口）**PASS**（`DISK`=`DATA` 2040/1598/104、104 卡、`lastThree` 含 12-13、排序/隐藏/弹层全通过、`PAGE_ERRORS: none`）
- [x] **渠道②**：commit `fb24a86` → `push_to_github.py --incremental` 变更 **25** → 远端 main **`61291d45`** → run **`49011628208` success** → 线上 **200 / 14,027,160 bytes**、含 `const DATA` 与 `2026-12-13`、LF md5 `f4d8212a…` 与本地 **byte-equal**
- [x] **渠道③**：复用 node `0eBD76vDhz62bdyUlDMgqj`（未新建）→ `import_html.py --node-block-id` 覆盖 → `publish_page.py` → **HTTP 200**（跟随 301 → www）、产物 14,029,815 bytes、`DATA` 段与本地同长（2,285,514）、`DATA` **2,040/1,598/104**、含 12-13
- [x] **渠道①**：`workbuddy_sites_deploy` 仍不在工具集；旧域名复测 **403 / 3,174 bytes** → 记**不可用挂账（累计第 54 批）**，未声称已发布

**2026-12-12（真实运行 · 12-11 公告批次 · 52 篇 · 非重磅日 0 S）**

- [x] 对账先于拉取：`audit_listing_1212.py` 7/7 `declared=got`，最新公告日 12-11，单日组 **601/485**；**12-12 组 `declared=None`/`got=0`（周六 skipDays）**
- [x] 上一公告组（12-10）复采 **243/15/29/9/107/255/9 全 `declared=got`**（cs.AI 补 1 页 merged 15）→ `unhandled=0`、**0 漏网无 backfill**
- [x] RSS `--no-filter` **741 条**、`OK_CATS=7/7`、`published` 全为 12-11；listing 485 篇覆盖 **1.0000**
- [x] 甄别：KW 45 + 标题扩展 27 + COOCC 12 = 84 → keep 36 / drop 48（剔除分组 21/18/5/4、未归组 0）→ + 残差采纳 16 = **52**
- [x] 残差复核：`residual_scan.py dump/ingest 1212`，扫描 **401 条**（verdicts 401）、疑似 16（**4.0%**）、采纳 16；**只进人工挑选池，未直接写 registry**
- [x] 全文：`fetch_1212.py` → **48 L0/FULL + 4 L1/PARTIAL**；manifest **52/52**，抓后断言 `MISSING == []`（O-15 未复发）
- [x] 评分：4 组（g00–g03 各 13 篇）+ 主会话按标准权重重算 → **S0/A33/B15/C4**，均值 3.711（`build_scored_1212.py` 单点算分与分档）
- [x] 三关：门① **0.294** PASS / 门② **6 个 L1**（任一 ≤4）PASS、未回补 / 门③ **4.42 vs 4.537**（1,100 条入窗、剔除本批）margin **−0.117**、`blockbuster=false`、**0 S**
- [x] 档位留痕：4 篇 ≥4.20 全部记 A + `grade_note`；敏感性（MirR3R EXP 5→4 / MAGE PER 5→4）写入报告 §5.5、`scored.md`、MOC 注记
- [x] 产物：报告 `reports/XR-Daily-Report-2026-12-12.md`、笔记 **48** 篇、`papers/daily/2026-12-12/{7dim-table,scored,run_log}.md`、`MOC-2026-12-12.md`、总索引五处刷新、registry **1988→2040**（先备份 `registry.jsonl.bak-20261212`）
- [x] 发布门 `check_release.py` **PASS**（G1 2040/1598/103 = DATA；G2 四字段 + 窗口三项；G3 泄漏 0；R 4.0% OK；记账 24 批）
- [x] 冒烟 `smoke_hub.mjs 9477` **PASS**（独立端口，`DISK` 与 `DATA` 三项计数一致 2040/1598/103、`lastThree` 含 12-12、`PAGE_ERRORS: none`）；无 O-17 复用端口问题
- [x] **渠道②**：commit `02691b2` → `push_to_github.py --incremental` 变更 **109** → 远端 main **`cdc6e965`** → run **`48853183530` success**（50 s）→ 线上 **200 / 14,006,192 bytes**、`DATA` 2,040/1,598/103、含 `2026-12-12`、LF md5 `85818a120bffd182cc9344f1038f00fe` 与本地 **byte-equal**
- [x] **渠道③**：复用 node `0eBD76vDhz62bdyUlDMgqj`（未新建）→ `import_html.py --node-block-id` 覆盖 → `publish_page.py` → `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**、产物 14,008,847 bytes、`DATA` 2,040/1,598/103、含 12-12
- [x] **渠道①**：`workbuddy_sites_deploy` 仍不在工具集 → 记为**不可用挂账（累计第 53 批）**，未声称已发布；渠道③ 已承担 WorkBuddy 侧发布（**O-18 关闭 → C-21**）

**2026-12-12（非流水线会话 · 门① 口径改造 + O-15 根因修复 + 12-12 报告发布记录回填）**

- [x] 门① 口径复核：确认方案 §七「门①仍在 L1 粒度」**表述错误**（门① 从不引用 l1/l2/track；全库 max ≥ 同 L2 子池 max，分层只会更松）；定位真实缺陷为**两侧字段不对等**（registry 无 `gist`/`abstract`）
- [x] 新建 `scripts/gate1.py`：`symmetric`（两侧 `title+title_zh`）为主判定，`legacy_asymmetric` 仅作对账；含 watch 关注对与 `__main__` 自检
- [x] 模块自检：12-12 批 `legacy_asymmetric` 复现 **0.294 / `2612.16687` vs `arXiv:2612.12538`**，与已发布报告逐字一致 → 模块可信
- [x] 四批双口径对账留痕 `data/gate1_caliber_check_1212.json`：legacy 0.364/0.312/0.333/0.294 → symmetric 0.545/0.417/0.417/0.385，**判定零翻转**；watch 恢复出 8 对，逐对人工判读**无一同质重复**
- [x] 文档同步：SKILL.md §5.1（并更正「近 90 天 / 标题+摘要」与实现不符）、SOP Step5、方案 §七
- [x] O-15 根因定位（**12-13 已更正，见 C-25**）：「脚本仍未改」有误，合并写入自初始提交即存在 → 改三处（读入失败即中止 / 原子写 / 抓后断言条目不减少），`ast.parse` 通过。**但当时把成因归为「读入失败被静默降级」是错的**：真正触发点是 12-05 运行了**仓库外的脚本变体**（日志格式与条目字段集均不同），该变体直接覆盖写。仓库脚本的 `except: manifest = {}` 是真实风险但不是本次成因。**当时的漏检**：12-12 报告记「累计 360，O-15 未复发」，把事故指纹当正常值 —— 360 正是 12-05 后从 19 重新累积的结果，只要比对清单条数与 .txt 份数即可发现；验证只做了故障注入（防未来），没做存量完整性核对（查历史）
- [x] 同步状态核实：远端 4 次推送与本地 `310bf5f` / `e6e8057` / `92423aa` 逐一对应 → **无未推送内容**（Git Data API 重建 commit，远端 sha ≠ 本地 sha 属正常）。**踩坑留痕**：本地无 `origin/main` ref，`git log origin/main..HEAD` 返回空是假象，误判为「有 3 个未推送 commit」已更正；核对同步须用 `gh api /repos/.../commits`
- [x] **O-17 修复**：`smoke_hub.mjs` profile 名加唯一后缀 + 启动前端口占用探测（任何 HTTP 响应即视为占用）+ 未指定端口时 9400–9999 自选 + `taskkill /T /F` 收尾（加 PID 复用与 timeout 防护）；`check_release --smoke` 改为不传端口。实测：端口被占 → 立即 FAIL 退出码 1；释放后 → `SMOKE: PASS`、无 WARN、profile 已清理
- [x] **O-16 加 G5（WARN 级）**：`check_release.py` 自动校验最新批次的「批次表行 / 明细段 / 最后更新行」，状态日只验前两项。实测正常态 OK、VERDICT 仍 PASS；注入故障（最后更新改 12-11）→ WARN、VERDICT 变 WARN，文件已还原（209,514 字节一致）。升级为硬门的触发条件至今未满足，故保持 WARN
- [x] **STATUS 表格结构统一**：新增 C-22/23/24 时误按 §1 的 5 列结构写入 §2（4 列），已重写为 4 列；并修正 C-13/C-18/C-19/C-20 四条历史行的列数不一致及内容中破坏表格的管道符。终态 §1 全部 13 行 5 列、§2 全部 26 行 4 列
- [x] **修复上一轮编辑失误**：替换 C-21 行时未保留 C-21，导致其内容丢失（仅剩 §5 引用），已按原文恢复
- [x] **渠道② 推送完成**：`push_to_github.py --incremental` → 变更/新增 **9**、未变 4,009 → 远端 main **`ba54cdde`**；push 事件自动触发 Deploy Pages run `48954755709` **success**（38 s，**未复现 O-14**）；线上 HEAD `Content-Length 14,006,192`、`Last-Modified 2026-12-12 16:54 CST`，与本地 LF 归一化 md5 `85818a12…` byte-equal（`web/` 未改动，页面内容不变）
- [x] **残留 profile 清理完成**：8 个 `edge-smoke-*` 目录全删（8/8），释放 **929.4 MB / 5,231 个文件**，残留 0。注：早前估计的「约 1.8 GB」含本会话已先删的 `9341`（848 MB），实际待清理量为 929.4 MB
- [x] **skill 备份/同步机制落地**（用户 2026-12-12 授权并指定形式）：`~/.workbuddy/skills/xr-paper-daily-brief/` 不在本仓库内，改动无法版本控制。新增工作区副本 `skills/xr-paper-daily-brief/`（SKILL.md + scripts/，md5 与 skills 目录逐文件一致）+ `scripts/sync_skill.py`（默认部署 工作区→skills，`--backup` 反向，`--dry-run` 只报告；部署前自动把目标备份为 `.bak-<时间戳>`，同步后逐文件比对 md5）。**`scripts/` 默认不同步**——两处不同源（skill 自带副本 fetch_fulltext.py 9,577 字节 vs 项目版 13,155 字节含 O-12/O-15 守卫），盲目覆盖会破坏 skill 独立性，需 `--with-scripts` 显式指定
- [x] 同步脚本实测：三模式 dry-run 正常；真实写入测试（工作区副本加标记 → 部署 → 目标自动备份 `SKILL.md.bak-20261212-183513` → md5 校验一致）通过，测试改动已还原（md5 回到 `07ddfbe059e0`、两处一致、.bak 已删）
- [x] **执行规范改为项目内文件（方案 C，用户 2026-12-12 决定）**：`xr-paper-daily-brief` 内容（arXiv 7 分类、7 维评分、8 L1/32 L2 体系、原子笔记模板）只对本项目有意义，装在 `~/.workbuddy/skills/` 会出现在所有项目的 skill 列表里。已从用户级**移出**（非删除，移至 `D://Agent//.tmp//skills-removed-20261212//`，可逆；移出前逐文件 md5 校验与工作区副本一致，移出后复核 3 文件字节数与 md5 完整）；`skills/xr-paper-daily-brief/SKILL.md` 成为唯一源（纳入 git）。SKILL.md 中的 `scripts/*.py` 本就指项目根 `scripts/`，与 skill 安装位置无关，无需改动
- [x] **自动化 prompt 同步**：首段「用户级 skill」改为 `D://Agent//WorkBuddy//Research//skills//xr-paper-daily-brief//SKILL.md` 绝对路径并说明变更原因；新增条款 12（执行规范位置）；条款 7「按 skill §8.6.3」改为「按 SKILL.md §8.6.3」；条款 8 补充端口自选说明；条款 9 补充 G5
- [x] **`scripts/sync_skill.py` 重写**：部署方向已无意义，改为副本校验（关键章节 6/6 + 引用脚本 3/3 存在性）、`--compare DIR` 比对 md5、`--restore-from DIR` 恢复。实测：默认校验通过；与移出备份逐文件一致
- [x] **需求梳理文档门① 口径同步**（此前遗漏）：§5.1 由「近 90 天、标题+摘要」改为全库 + symmetric + `gate1.py` + watch 关注对；§5.2 判定由 `sim>0.62` 改为 `sim ≥ 0.62`。三份文档（SKILL.md / SOP / 需求梳理）口径现已一致，「近 90 天」旧表述全部清除
- [x] 12-12 报告 §7 发布记录回填：当日渠道② 实为 **4 次**推送（`cdc6e965` → `227f8de6` → `7e191d86` → `d38dfd73`），并补门① 双口径说明

**2026-12-11（非流水线会话 · 赛道分类重构 + 175 条低置信复核 + 渠道③ 首次发布）**

- [x] 分类重构落库：12 赛道 → **8 L1 + 32 L2**（`scripts/migrate_tracks.py`），registry 1988 条新增 `l1`/`l2`/`l2_conf`，保留 `track` 作历史口径；commit `48d636a`，回滚点 `git tag pre-track-migration-20261211`
- [x] 字段级比对（vs 迁移前）：**id 集合零增减；除新增三字段外，任何既有字段值零改动**
- [x] 笔记 1550 篇：每篇 numstat 恰为 `+3 −0`、与 registry **0 冲突**、`\r\r\n` 文件数 **0**（首版曾产生 `\r\r\n`，已 `git checkout HEAD --` 全量回滚后重跑修复）
- [x] 175 条低置信（`low` 98 + `none` 77）逐条人工复核并落库（`scripts/fix_lowconf.py`，含 id 断言；首跑即捕获 `2609.19782` 笔误并中止）：**L1 改 47 / L2 改 96 / 维持 79**，全部置 `manual`；commit `136eb8e`
- [x] `l2_conf` 终态：high 1416 / medium 284 / **manual 225** / fixed 63 —— **low / none 清零**
- [x] 门② 新口径（≥4 个 L1 且单一 L1 ≤4 篇）按最终数据复算：**45/54 通过**，未过 9 批（10-03 / 10-29 / 10-31 / 11-11 / 11-14 / 11-21 / 11-26 / 12-03 / 12-04），**与复核前完全一致**
- [x] 前端重建并核验：papers 1988 / notes 1550、`facets.tracks` 8 个 L1、`facets.l2` 32 项
- [x] **渠道③（资料库 Page 发布）首次跑通**：页面节点 `0eBD76vDhz62bdyUlDMgqj` → 发布 `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`；**实测 HTTP 200**，拉回产物 13,519,359 bytes，`DATA` 为 1988/1550、8 L1、32 L2、`l2Conf` 无 low/none，与本地一致；方案文档同步入库（节点 `SCSYV3cTMJCyVWuMKdC6yH`）
- [x] 渠道① 复测仍不可用：ToolSearch 复查**仍无** `workbuddy_sites_deploy`（`sites` 技能文档引用该工具，但工具未暴露）；旧域名根与 `/index.html` 均 **403 / 3,174 bytes** → 本次**未声称渠道①已发布**，挂账计数不变（52 批）
- [x] **O-2 已关闭（C-20）**：4 条体系外 track 值（`具身交互` 3 + `空间计算` 1，原条目记为「1 + 1」有误）全部获得 `l1`/`l2`；63 条非 XR 保持 `l1 = —（非 XR）` 属设计内留存标记；registry 的 `l1`/`l2` 零缺失
- [x] **自动化 prompt 已改写**（用户确认）：新增 **9d 渠道③降级路径**（强制复用 node `0eBD76vDhz62bdyUlDMgqj` + `publish_page.py` + 200 与产物三计数核验）；9b 改为「渠道①挂账仍须执行渠道③，不得因挂账跳过 WorkBuddy 侧发布」；403 由静态断言改为每次现测；同步补入门②新口径与 8 L1 + 32 L2 分类口径 → **待 12-12 首次运行验证**（O-18）
- [x] **渠道②（GitHub Pages）本次实推并核验**：首次推送**失败**（1,565 变更 → 建树 422，见 C-19）→ 修复 `create_tree()` 分块建树后重跑成功；远端 main → **`7b43f49f`**（`pushedAt=2026-12-11T04:34:58Z`）；push 事件自动触发 `deploy-pages.yml` run **`48714317560`** → **success**（40 s）；线上 `https://aber2210.github.io/xr-paper-radar/` **HTTP 200 / 13,516,704 bytes**，完整拉回核验：`const DATA` 为 papers **1988** / notes **1550**、`facets.tracks` 为 8 个 L1（362/275/220/176/154/128/124/486/63）、`facets.l2` **32** 项、`l2Conf` 为 high 1416 / medium 284 / **manual 225** / fixed 63（无 low/none）、页面含「32 个 L2」——**与本地完全一致**
- [x] 本地现领先远端 **2 个 commit**（`fcb9eaa` 渠道②核验记录 + 本条 O-2 关闭），由下一次流水线运行统一推送

**2026-12-11（真实运行 · 12-10 周四公告批次 · 入馆 60 篇 · 重磅日 5 S 但 margin 临界 · COOCC 加负向共现）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1988/1550/102** 一致 ｜ G2 `gates_1211.json` 无缺、四字段齐 + 窗口三项 ｜ G3 授予S=True、backfill 记S=0、泄漏 0 ｜ R 残差 **2.73%（12/440）** OK）；自动记账 → `data/verdicts.jsonl` **23 批**；**首判即 PASS，无 WARN 返工**
- [x] `python scripts/check_audit_guard.py` → **PASS**（对账脚本 44 份：守卫 26 / 基线豁免 18 / 违规 0；基线未过期）
- [x] 冒烟 `node scripts/smoke_hub.mjs 9342` → **SMOKE: PASS**（`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true、**102 卡**、`lastThree=[2026-12-11, 2026-12-10, 2026-12-09]`、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`、bodyLen 25,551,827）；两个 `<script>` 块 `node --check` **SYNTAX_OK**（8,221,297 / 33,328 字节）
  - **新坑（记入 O-17）**：首次沿用 `port 9341` 的旧 Edge 实例 → 进程挂起 **11 分钟**且页面内 `DATA` 为上一版 **1928/1493/101**；换端口 + 独立 `--user-data-dir` 后 45 s 通过。**冒烟必须核对 DATA 计数，不能只看 PASS/FAIL**。
- [x] 对账（先于拉取）`audit_listing_1211.py` **7/7 分类 exit 0**：最新公告日均 **2026-12-10**；12-10 组逐分类 `declared=got` = **667 槽位 / 542 唯一**（cs.CV 243 / cs.GR 15 / cs.HC 29 / cs.MM 9 / cs.RO 107 / cs.AI 255 / eess.IV 9；cs.AI 首页截断补采 1 页 merged **70**）；12-09 组复采 221/12/23/9/124/315/8 全 `declared=got`；`check_prev1209_1211.py`：未入馆 **530 篇全部**落 12-10 批处置集合（xr_pool 116 / nonxr 481 / old_replace 34 / inreg 0 / residual 20 / registry 1928）、`unhandled=0` → **0 漏网、无 backfill**；12-11 组 `declared=None`（时刻未到）
- [x] 采集与甄别：RSS `--no-filter` **828 条**（`new` 373 / `cross` 169 / `replace` 286）全 `published=2026-12-10`、`cur_only=798` 非陈旧、**7/7 分类 OK**；listing 542 篇**覆盖 1.0000** → 免 `id_list`；**三层召回**：KW 62 + 标题级补扫 31 + COOCC 9 = **102** → 剔非 XR **57**（泛 CV 24 / 机器人操作与具身策略 22 / 遥感测绘与工业监测 5 / 医疗影像 3 / 其他 3，逐条理由见 `xr_pool_1211_drop.json`）→ 主池 **48**；库内既有 **0**；旧稿 replace 未入馆 **34** 篇单列 `old_replace_1211.json` 作 backfill 候选，**未混入**
- [x] COOCC 负向共现（本批新增）：`VIS_ANCHOR` 3D/视觉锚点 + `NEG_LLM` 负向词 → 挡下 **13** 条；人工复核 **3** 条误挡（`2612.15307` / `2612.15486` / `2612.14580`）已捞回并标 `recall=COOCC_RECOVERED`；保留率 **23.3%→33.3%**、**误挡率 23.1%**（根因 `agentic` / `reasoning`）→ 下批调整词表
- [x] 残差复核（只报警不改库）：`residual_scan.py dump 1211` → `nonxr_1211` **440 条**分 **3 批（190/190/60）**逐条通读 → 判 **12 条（2.73%）** → `verdicts.jsonl` 12 行 → `ingest` → 采纳 **12**（内容生成 3 / 化身与人体 3 / 重建与SLAM 3 / 渲染与显示 1 / 交互与输入 1 / 世界模型与仿真 1）；近 5 批 rate 5.09% → 4.8% → 7.36% → 4.16% → **2.73%**，**未触发 12% 升级线**
- [x] 全文抓取：主池 48 + 残差 12 = 60，串行 3s/篇（3m58s）→ **59 × L0/FULL + 1 × L1/PARTIAL**（`2612.15059` 5,419 字符，arXiv HTML 404 + ar5iv 仅摘要落地页）、0 失败；manifest **60/60（累计 308）**，抓后断言通过、**未复现 O-15**
- [x] 评分与三关：4 组并行评分 + 主会话按标准权重重算（另修 `patch_scores_1211.py`：3 篇 COOCC 捞回条目 `abstract` 为空 → 回填 RSS 摘要 + 按全文实测上调 2 篇）→ **S5/A37/B15/C3**、均值 **3.710**；门① **0.333**（`2612.15125` vs `arXiv:2610.25988`）、门② **6 赛道**（纯值即达、未回补）、门③ **4.58 vs 4.529**（[2026-11-11, 2026-12-11)、**1,079 条入窗**、剔除本批）margin **+0.051**、`blockbuster=true` → **5 篇 S**（SpatialRT 4.58 / SCALE 4.50 / Atosek 4.42 / BEEP 4.22 / Aion 4.20）；**敏感性留痕**：PER 记 4 → 4.43 / −0.099、NOV 记 3 → 4.38 / −0.149，均 S 全撤；`gates_1211.json` 四字段 + 窗口三项齐
- [x] 知识库产物：报告 `reports/XR-Daily-Report-2026-12-11.md`（36,901 字符：Top10 逐篇六小节 + 60 行双栏 7 维表 + 5.1–5.5 校验与敏感性表 + 6.1–6.4 附录 + §七 发布记录）；笔记 **57 篇**（C 级 3 篇仅入馆）；`MOC-2026-12-11`（60 行 + 60 条要点）；`MOC-总索引` 刷新（1641 → 1660 行，备份 `.bak-20261211`）；registry **1,928 → 1,988（added 60 / skipped 0）**
- [x] 前端与双渠道：`build_frontend.py` → `verified: {'papers': 1988, 'notes': 1550, 'batches': 102}`，`BATCH_LABELS` 补 12-11 标签；**渠道②** commit `9f7393a` → 增量推送 **131 blob**（未变 3,773、删除 0、总 3,904 条目 / 136.68 MB）→ main **`e7b057d0`** → run `48626912777` **success**（约 50 s）→ 线上 **HTTP 200 / 13,050,686 bytes / 含 `const DATA` 与 `"2026-12-11"`**，LF 归一化 md5 `f8cae59e…` 与本地 **byte-equal**（本地多 730 CR）；线上 DATA **1988/1550/102**、12-11 卡 count=60 / avg 3.710 / max 4.58 / Top10 标记 10 / S5·A37·B15·C3；**渠道①不可用（累计第 52 批挂账）**，未发布、不声称已发布
- [x] 交付前抽查：`_ids_1211_clean.txt` 60 个 ID 全部通过正则 `\d{4}\.\d{4,5}`；`scores_1211` 60/60 覆盖、无 missing/extra、7 维全 1–5 整数；`notes_digest_1211` 57 键齐全（g03/g05 子代理返回 list 已归一化）

**2026-12-10（真实运行 · 12-09 周三公告批次 · 入馆 67 篇 · 重磅日 2 S · COOCC 通道首跑）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1928/1493/101** 一致 ｜ G2 `gates_1210.json` 无缺、四字段齐 + 窗口三项 ｜ G3 授予S=True、backfill 记S=0、泄漏 0 ｜ R 残差 **4.2%（20/481）** OK）；自动记账 → `data/verdicts.jsonl` **22 批**；**首判即 PASS，无 WARN 返工**
- [x] `python scripts/check_audit_guard.py` → **PASS**（对账脚本 43 份：守卫 25 / 基线豁免 18 / 违规 0；基线未过期）
- [x] 冒烟 `node scripts/smoke_hub.mjs 9341` → **SMOKE: PASS**（`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true、**101 卡**、`lastThree=[2026-12-10, 2026-12-09, 2026-12-08]`、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`、bodyLen 24,465,795）；两个 `<script>` 块 `node --check` **SYNTAX_OK**
- [x] 对账（先于拉取）`audit_listing_1210.py` **7/7 分类 exit 0**：最新公告日均 **2026-12-09**；12-09 组逐分类 `declared=got` = **712 槽位 / 597 唯一**（cs.CV 221 / cs.GR 12 / cs.HC 23 / cs.MM 9 / cs.RO 124 / cs.AI 315 / eess.IV 8；首页 `show=500` 截断 → cs.CV 补采 merged **261**、cs.AI 补采 merged **366**）；`check_prev1208_1210.py`：权威 1,223、未入馆 **1,120 全部**落上批处置集合、`unhandled=[]` → **0 漏网、无 backfill**；12-10 组 `declared=None`（时刻未到）
- [x] 采集与甄别：RSS `--no-filter` **873 条**（`new` 403 / `cross` 194 / `replace` 276）全 `published=2026-12-09`、`cur_only=832` 非陈旧；listing 597 篇**覆盖 1.0000** → 免 `id_list`；**三层召回**：KW 55 + 标题级补扫 31 + **COOCC 30（本批新增）** = **116** → 剔非 XR **69**（`xr_drop_1210.json` 逐条带理由）→ 主池 **47**；库内既有 0
- [x] COOCC 通道评估：宽词 12（`world model` / `4D scene` / `articulated` / `revisit` / `3D memory` / `digital twin` 等）× 锚点词 20 → 命中 30、精确率 **7/30 = 23.3%**；采纳 7 篇全为世界模型族（3.27–3.85，无一进 Top10）；结论「召回有效、精确率不足」→ 下批加负向共现
- [x] 残差复核（只报警不改库）：`residual_scan.py dump 1210` → `nonxr_1210` **481 条**分 **3 批**逐条通读 → 判 **20 条（4.16%）** → `verdicts.jsonl` 20 行 → `ingest` → 采纳 **20**（化身与人体 6 / 重建与SLAM 5 / 内容生成 4 / 神经渲染 1 / 渲染与显示 1 / 系统与平台 1 / 触觉与多模态 1 / 世界模型与仿真 1）；近 4 日 rate 5.09% → 4.8% → 7.36% → **4.16%**，未触发 12% 升级线
- [x] 全文抓取：主池 47 + 残差 20 = 67，串行 3s/篇（4m24s）→ **64 × L0/FULL + 3 × L1/PARTIAL**（`2612.12671` 4,876 / `2612.12910` 5,176 / `2612.13255` 5,744 字符；三者 arXiv HTML 404、ar5iv 仅摘要落地页）、0 失败；manifest **67/67（累计 248）**，抓后断言通过、**未复现 O-15**
- [x] 评分与三关：6 组并行评分 + 主会话按标准权重重算 → **S2/A35/B24/C6**、均值 **3.566**；门① **0.312**、门② **6 赛道**（纯值即达、未回补）、门③ **4.65 vs 4.507**（1,030 条入窗、剔除本批）margin **+0.143**、`blockbuster=true` → **重磅日 2 S（One-VIO 4.65 / Atlas 4.20）**；**敏感性留痕**：PER 记 4 → 4.55 / +0.043 < 0.05 → S 撤回；`gates_1210.json` 四字段 + 窗口三项齐
- [x] 知识库产物：报告 `reports/XR-Daily-Report-2026-12-10.md`（81,673 字符：10 章精读 + 67 行 7 维表 + 69 条剔除明细 + 6.6 发布核验）；笔记 **61 篇**（C 级 6 篇仅入馆）；`MOC-2026-12-10`（67 行 + 67 条要点）；`MOC-总索引` **六处**刷新（备份 `.bak-20261210`）；registry **1,861 → 1,928（added 67 / skipped 0）**
- [x] 前端与双渠道：`build_frontend.py` → `verified: {'papers': 1928, 'notes': 1493, 'batches': 101}`，`BATCH_LABELS` 补 12-10 标签；**渠道②** commit `684b6fe` → 增量推送 **152 blob**（未变 3,627、删除 0）→ main **`cbfb2f83`** → run `48385873375` **success**（1m0s）→ 线上 **HTTP 200 / 12,357,229 bytes / 含 `const DATA`**，md5 `5914a268…` 与 **git blob byte-equal**（工作区差 730 字节全为 `core.autocrlf` 的 CRLF，非内容差异）；线上 DATA 解析 **1928/1493/101**、12-10 卡 count=67 / avg 3.566 / max 4.65 / Top10 标记 10 / S2·A35·B24·C6；**渠道①不可用（累计第 51 批挂账）**，未发布、不声称已发布
- [x] 交付前抽查：`_ids_1210_clean.txt` 67 个 ID 全部通过正则 `\d{4}\.\d{4,5}`；`scores_1210` 67/67 覆盖、无 missing/extra、分值全 1–5 整数；`notes_digest_1210` 61 条 12 键齐全、method 285–499 字
- [x] 文档回填推送：报告 §6.6 + 本文件收尾 commit `6c1847d` → 增量 **2 blob** → main **`022a9a05`** → run `48386766871` success；线上 12,357,229 bytes / md5 `5914a268…` **未变**（页面不含报告与 STATUS，属预期）

**2026-12-09（真实运行 · 12-08 周二公告批次 · 入馆 103 篇 · 重磅日 2 S）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1861/1432/100** 一致 ｜ G2 `gates_1209.json` 无缺、四字段齐 + 窗口三项 ｜ G3 授予S=True、backfill 记S=0、泄漏 0 ｜ R 残差 **7.4%（75/1019）** OK）；自动记账 → `data/verdicts.jsonl` **21 批**；**首判即 PASS，无 WARN 返工**
- [x] 冒烟 `node scripts/smoke_hub.mjs` → **SMOKE: PASS**（`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true、**100 卡**、`lastThree=[2026-12-09, 2026-12-08, 2026-12-07]`、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`、bodyLen 23,341,565）
- [x] 对账（先于拉取）`audit_listing_1209.py` **7/7 分类 exit 0**：最新公告日均 **2026-12-08**；12-08 组逐分类 `declared=got` = **1,494 槽位 / 1,223 唯一**（cs.CV 540 含补页 40、cs.AI 551 含补页 51）；12-07 组已被挤出首页（cs.CV/cs.AI `declared=None`）→ `audit_prev1207_paged_1209.py` 分页补采 **227/227 + 219/219** → `check_prev1207_1209.py`：权威 470、复采 465、未入馆 412 **全部**落上批处置集合、`unhandled=[]` → **0 漏网、无 backfill**；12-09 组 `declared=None`（时刻未到）
- [x] 采集与甄别：RSS `--no-filter` **1,825 条**（`new` 867 / `cross` 356 / `replace` 602）全 `published=2026-12-08`、`cur_only=1807` 非陈旧；listing 1,223 篇**覆盖 1.0000** → 免 `id_list`；KW 145 + 标题级补扫 59 = **204** → 剔非 XR **121**（`xr_drop_1209.json` 逐条带理由）→ 主池 **83**；库内既有 cross 再公告 **0**、旧稿 replace **66** 全部不采纳
- [x] 残差复核（只报警不改库）：`residual_scan.py dump 1209` → `nonxr_1209` **1,019 条**分 **6 批 / 3 组并行逐条通读** → 判 **75 条（7.36%）** → `verdicts.jsonl` 75 行（编号 1–1019 无缺无重）→ `ingest` → 采纳 **20** 篇（重建 6 / 内容 5 / 世界模型 3 / 化身 3 / 感知 1 / 交互 1 / 渲染 1；**13 篇落 A 档及以上，含当日第 1 名**）；近 3 日 rate 12-05 5.09% → 12-08 4.8% → **12-09 7.36%**，未触发「连续 3 日 >12%」升级线，但结构连续第三批指向同一盲区
- [x] 全文抓取：主池 83 + 残差 20，串行 3s/篇 → **99 × L0/FULL + 4 × L1/PARTIAL**（`2612.08881` / `2612.08793` / `2612.10725` / `2612.10668`）、0 抓取失败、0 限流；manifest **103/103（累计 161）**，抓后断言通过、**未复现 O-15**
- [x] 评分与三关：6 组并行评分 + 主会话按标准权重重算 → **S2/A48/B40/C13**、均值 3.529；门① **0.364**、门② **5 赛道**（纯值即达、未回补）、门③ **4.57 vs 4.493**（927 条入窗、剔除本批）margin **+0.077**、`blockbuster=true` → **重磅日 2 S（4.57 LoopMap / 4.30 视差盲）**；`gates_1209.json` 四字段 + 窗口三项齐
- [x] 知识库产物：报告 `reports/XR-Daily-Report-2026-12-09.md`（10 章精读 + 103 行 7 维表 + 121 条剔除明细 + 6.6 发布核验）；笔记 **90 篇**（C 级 13 篇仅入馆）；`MOC-2026-12-09`；`MOC-总索引` 五处刷新（备份 `.bak-20261209`）；registry **1,758 → 1,861（added 103 / skipped 0）**
- [x] 前端与双渠道：`build_frontend.py` → `verified: {'papers': 1861, 'notes': 1432, 'batches': 100}`，`BATCH_LABELS` 补 12-09 标签；**渠道②** commit `0db8ac8` → 增量推送 167 blob（未变 3,463、删除 0）→ main **`b77c2fd2`** → run `48146546491` **success** → 线上 **HTTP 200 / 11,692,080 bytes / 含 `const DATA` / md5 byte-equal**（12-09 卡 count=103、avg=3.529、max=4.57、Top10 标记 10）；**渠道①不可用（累计第 50 批挂账）**，未发布、不声称已发布
- [x] 口径一致性修补：`7dim-table.md` / `MOC-2026-12-09` / `MOC-总索引` 的槽位表述由误写的「1,403」统一为 **1,494**（与 `audit_1209_days.json`、`gates_1209.json` 一致）；`2612.10095` 笔记「本批唯一 S」改为「两篇之一」

**2026-12-08（真实运行 · 12-07 周一公告批次 · 入馆 58 篇 · 0 S）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1758/1342/99** 一致 ｜ G2 `gates_1208.json` 无缺、四字段齐 + 窗口三项 ｜ G3 授予S=False、backfill 记S=0、泄漏 0 ｜ R 残差 **4.8%（19/397）** OK）；自动记账 → `data/verdicts.jsonl` **20 批**；**首判为 WARN**（`lib_top10` 字段口径漂移）→ 统一回 `top10_lib` 后重判 PASS，`build_scored_1208.py` 同步改
- [x] 冒烟 `node scripts/smoke_hub.mjs` → **SMOKE: PASS**（`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true、**99 卡**、`lastThree=[2026-12-08, 2026-12-07, 2026-12-06]`、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`、bodyLen 21,777,723）
- [x] 对账 `audit_listing_1208.py` **7/7 分类 exit 0**：最新公告日**均为 2026-12-07**；`NEW_DAYS=[12-05,12-06,12-07,12-08]` 中 12-05/12-06/12-08 三日 `declared=None / got=0`（周末 `skipDays` + 当日时刻未到）；12-07 组逐分类 `declared=got` = **561 槽位 / 470 唯一**；12-04 组复采 292/15/23/5/127/285/15 全 `declared=got` → **0 漏网、免 backfill**
- [x] 采集与甄别：RSS `WROTE=66 OK_CATS=7/7`（筛选版）；`--no-filter` 全量 **689 条**（`new` 333 / `cross` 137 / `replace` 219）全 `published=2026-12-07`；listing 470 篇**覆盖 1.0000**（缺收 0）→ 免 `id_list`；陈旧 feed 检查 `cur_only=62~66`；KW 47 + 标题级补扫 26 = **73** → 剔非 XR **33**（`xr_drop_1208.json` 逐条带理由）→ 池 **40** → 全文后剔 1（`2612.06910` 车辆轨迹，`hand` 误命中，沉没成本舍弃）→ **39**
- [x] 残差复核（只报警不改库）：`residual_scan.py dump 1208` → `nonxr_1208` **397 条**分 3 批**逐条通读** → 判 **19 条（4.8%）** → `verdicts.jsonl` 19 行 → `ingest` → 采纳 **19** 篇（世界模型 8 / 化身 3 / 重建 3 / 内容 2 / 渲染 2 / 神经渲染 1）；**修正分母 bug 后**才得 4.8%（旧版把判定行数当分母，首跑误报 100%）；近 3 日 rate：12-05 5.09% → 12-06 状态日 N/A → **12-08 4.8%**，未触发「连续 3 日 >12%」升级
- [x] 全文抓取：主批 40 → **39 × L0/FULL + 1 × L1/PARTIAL**（`2612.07166` 综述仅 5,589 字符）；残差 19 篇全 L0/FULL；串行 3s、0 限流、0 OUTDATED；manifest **78 条**（抓前 19 → 抓后 78，59 篇全在）→ **本批未复现 O-15 覆盖**
- [x] 三关：**门① 0.357**（`2612.07225` vs `arXiv:2609.33330`）PASS ｜ **门② 6 赛道**（触觉 2 / 交互 1 / 世界模型 3 / 化身 2 / 神经渲染 1 / 重建 1）PASS、未回补 ｜ **门③ 4.39 vs 4.493**（[2026-11-08, 2026-12-08)、**869 条**入窗、剔除本批）margin **−0.103**、`heavy_day_raw=false`、`blockbuster=false` → 非重磅日无 S，5 篇达线记 **A†**
- [x] 知识库产物：registry **1700 → 1758**（备份 `.bak-20261208`，幂等追加，含 `announce_day: 2026-12-07`）｜ 笔记 **1287 → 1342**（+55，C 级 3 篇不解读）｜ daily **98 → 99**（`7dim-table.md` / `scored.md` / `run_log.md`）｜ 报告 `reports/XR-Daily-Report-2026-12-08.md`（29,402 字符）｜ `MOC-2026-12-08.md`（58 行 + 58 条批次要点）
- [x] 总索引 **五处**齐：文献库行（1,700→1,758 + 本批段落）/ 状态注记（2026-12-08）/ 速查入口（最新一期、上一期、笔记 1342、最新运行状态）/ 「最后更新」改 12-08 / 批次表新增本批行；明细段追加 `### 2026-12-08 新增`（Top10 表）；备份 `MOC-总索引.md.bak-20261208`；**本轮踩坑**：`daily/7dim-table.md` 首版无独立 `arXiv` 列且无 `## ` 分节 → `build_frontend.py` 解析出 **表内=0**（卡片空白），已按 12-05 口径重写表头（`| # | arXiv | 论文 | … | 档 | 公告 | 证据 |` + `## 主批` 分节）后表内=58
- [x] 渠道② GitHub Pages：**✅ 实推并核验**：commit `27ea44b` → 增量推送 **167 blob**（未变 3,301 / 删除 0）→ main **`3ad9f2c7`**；push 事件自动生成 run **`47896337588`** → **success**（未复现 O-14）；线上 **HTTP 200 / 10,822,277 bytes**、含 `const DATA`、LF 归一化 md5 与本地 **byte-equal**；线上 DATA **1758/1342/99**、12-08 卡 `count=58` / Top10 标记 **10** / `avg=3.706` / `max=4.39`
- [x] 渠道① 仍不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy` → 报告与 run_log 写「渠道①不可用（累计第 **49** 批挂账）」，**未声称已发布**
- [x] 本文件 §1（O-1 → 49 批）/ §4（最近一批改记 12-08 PASS，12-07 降为上一批）/ §5（本节）已按事实更新；备份 `STATUS.md.bak-20261208`

**2026-12-07（周一凌晨状态日 · 12-07 组尚未释放 · 0 新稿 · 无 backfill）**

- [x] `python scripts/check_release.py` → **N/A（状态日）**（G1 **1700/1287/98** 一致 ｜ G2 `gates_1207.json` 状态日分支、窗口三项齐 ｜ G3 授予S=False、backfill 记S=0、泄漏 0 ｜ R 不适用，未补造）；自动记账 → `data/verdicts.jsonl` **19 批**；`check_audit_guard.py` → **PASS**（对账脚本 40 份：带守卫 22 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1207.py` 带 `ok_cats<7 → exit 2` 且在写 missed 之前）
- [x] 冒烟 `node scripts/smoke_hub.mjs 9489` → **SMOKE: PASS**（`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true、98 卡、`lastThree=[2026-12-07, 2026-12-06, 2026-12-05]`、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`、bodyLen 20,964,867）
- [x] 对账 `audit_listing_1207.py` **7/7 分类 exit 0**：最新公告日**均为 2026-12-04**；`NEW_DAYS=[12-05, 12-06, 12-07]` 三日 `declared=None / got=0`；12-04 组逐分类 `declared=got`（CV 292 / AI 285 / RO 127 / HC 23 / GR 15 / IV 15 / MM 5 = **762 槽位**，跨列表重复 154 → **608 唯一**）
- [x] 上一组复采 **0 漏网**：未入馆 **540 = 608 − 68**（68 = 12-05 主批，本组无库内 cross 混入，减法可用）；摘要覆盖 **540/540 = 1.0000**（摘要取自 `2026-12-04_all` 859 条 + `2026-12-05_all` 842 条，**今日 RSS 为空源不可用**）；摘要/标题级命中 **42 篇全部落在 12-05 处置集合** → `data/missed_xr_1207.json` **空**
- [x] 多源互证 **八路**：① listing 7/7 最新日 12-04；② 缓存穿透 `recent?cb=1207a`（CV/RO/AI）；③ `pastweek` 7/7；④ 跨学科 math.AP / cs.CL / physics.optics；⑤ API **双主机均 200**、前沿 `published` **2026-12-03**；⑥ `submittedDate` 12-05/06/07 逐日 **0 篇**；⑦ RSS `WROTE=0 OK_CATS=7/7` 七分类全空源（**无 11-28 型陈旧 feed**）；⑧ `arxiv.org/abs` 抽检 **3/3 200 且含 Abstract**（2612.05911 / 2612.04777 / 2608.00931）
- [x] 残差复核：**不适用**（0 候选、无 `nonxr_1207`），未生成 `data/residual_1207.json`；上一真实批 12-05 rate **5.09%（26/511）**，近四批 3.06% → 4.03% → 5.09%，距 12% 阈值远，不扩词表
- [x] 门①/门②：**不适用**（0 候选；上一批 12-05 定稿 **6 赛道**、未回补）；门③ **仅现算**：**4.493**（[11-07, 12-07)、892 条、无追加批；出窗 2611.06817 4.57 / 入窗 2612.00969 4.43）
- [x] 前端重建 `verified: {'papers':1700,'notes':1287,'batches':98}` 与磁盘三计数一致；12-07 卡 `count=0` + `refPapers=74`；`BATCH_LABELS` 补 12-07 中文标签；两内联脚本 `node --check` 通过
- [x] 总索引 **五处**齐：状态注记（2026-12-07）/ 速查入口「最新运行状态」/ 批次表新增 12-07 状态行 / 「最后更新」改 12-07 / 顶部文献库行追加 12-07 说明；备份 `MOC-总索引.md.bak-20261207`；计数自检 批次表 62 行 / 明细段 47 段 / 状态日占位 20 行（新增 1 行属状态日、无明细段，符合惯例）
- [x] 渠道② GitHub Pages：**✅ 已实推并核验（单次推送）**：commit `220fbe5` → 增量推送 **27 blob**（未变 3,276 / 删除 0 / 远端 3,281 文件）→ main **`f4c51924`**；push 事件自动生成 run **`47686641640`** → **success**（首发即成功，未复现 O-14）；线上 **200 / 10,442,201 bytes**、含 `const DATA`、LF 归一化 md5 **`bf37e877…`** 与本地 **byte-equal**；线上 DATA **1700/1287/98**、12-07 卡 `count=0` + `refPapers=74`；**文档回填二次推送** commit `d73dc61` → main `5e3abc8a` → deploy `47686816730` success，页面字节与 md5 **不变**（`web/` 未改）
- [x] 渠道① 仍不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy`，站点根与 `/index.html` 均 **403 / 3,174 bytes** → 报告与 run_log 写「渠道①不可用（累计第 **48** 批挂账）」，**未声称已发布**
- [x] 本文件 §1（O-1 → 48 批）/ §4（最近一批改记 12-07 N/A，12-06 降为上一批）/ §5（本节）已按事实更新；备份 `STATUS.md.bak-20261207`

**2026-12-06（周日状态日 · 周末 skipDays · 0 新稿 · 无 backfill）**

- [x] `python scripts/check_release.py` → **N/A（状态日）**（G1 **1700/1287/97** 一致 ｜ G2 `gates_1206.json` 状态日分支、窗口三项齐 ｜ G3 授予S=False、backfill 记S=0、泄漏 0 ｜ R 不适用，未补造）；自动记账 → `data/verdicts.jsonl` **18 批**；`check_audit_guard.py` → **PASS**（对账脚本 39 份：带守卫 21 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1206.py` 带 `ok_cats<7 → exit 2` 且在写 missed 之前）
- [x] 冒烟 `node scripts/smoke_hub.mjs 9487` → **SMOKE: PASS**（`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true、97 卡、`lastThree=[2026-12-06, 2026-12-05, 2026-12-04]`、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`、bodyLen 20,908,722）
- [x] 对账 `audit_listing_1206.py` **7/7 分类 exit 0**：最新公告日**均为 2026-12-04**；`NEW_DAYS=[12-05, 12-06]` 两日 `declared=None / got=0`；12-04 组逐分类 `declared=got`（CV 292 / AI 285 / RO 127 / HC 23 / GR 15 / IV 15 / MM 5 = **762 槽位**，跨列表重复 154 → **608 唯一**）
- [x] 上一组复采 **0 漏网**：未入馆 **540 = 608 − 68**（68 = 12-05 主批，**不能用「unique − 主批」直接推**，已按 registry 全集交集核）；摘要覆盖 **540/540 = 1.0000**（摘要取自 `2026-12-04_all` 859 条 + `2026-12-05_all` 842 条，**今日 RSS 为空源不可用**）；摘要/标题级命中 **42 篇全部落在 12-05 处置集合**（`nonxr_1205 ∪ xr_pool_1205 ∪ xr_final_1205 ∪ backfill_pool_1205 ∪ scored_1205 ∪ old_replace_1205 ∪ rejected_1205 ∪ registry`）→ `data/missed_xr_1206.json` **空**
- [x] 多源互证 **六路**：① listing 7/7 最新日 12-04；② 缓存穿透 `recent?cb=1206a`（CV/RO/AI）；③ `pastweek` 7/7；④ 跨学科 math.AP / cs.CL / physics.optics；⑤ API **双主机均 200**、前沿 `published` **2026-12-03**、`submittedDate` 12-05/12-06 逐日 **0 篇**；⑥ RSS `WROTE=0 OK_CATS=7/7` 七分类全空源（**无 11-28 型陈旧 feed**）；另 `arxiv.org/abs` 抽检 **3/3 200 且含 Abstract**（2612.05911 / 2612.04777 / 2608.00931）→ 站点可读，缺的是公告批次
- [x] 残差复核：**不适用**（0 候选、无 `nonxr_1206`），未生成 `data/residual_1206.json`；上一真实批 12-05 rate **5.09%（26/511）**，近三批 3.06% → 4.03% → 5.09%，距 12% 阈值远，不扩词表
- [x] 门①/门②：**不适用**（0 候选；上一批 12-05 定稿 **6 赛道**、未回补）；门③ **仅现算**：**4.507**（[11-06, 12-06)、904 条、无追加批）
- [x] 前端重建 `verified: {'papers':1700,'notes':1287,'batches':97}` 与磁盘三计数一致；12-06 卡 `count=0` + `refPapers=74`；`BATCH_LABELS` 补 12-06 中文标签（首轮为裸日期）；`node --check` 抽 2 个 script 块通过
- [x] 总索引 **五处**齐 + **补两处存量缺漏**：状态注记（2026-12-06）/ 速查入口「最新运行状态」/ 批次表补 **12-05 行**（标注「12-06 批补记」）+ 新增 **12-06 状态行** / 「最后更新」由 11-30 改为 **12-06** / 顶部文献库行追加 12-06 说明；备份 `MOC-总索引.md.bak-20261206`
- [x] 渠道② GitHub Pages：见下方发布节（commit → 增量推送 → deploy run → 线上 md5 逐字节核验）
- [x] 渠道① 仍不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy`，站点根与 `/index.html` 均 **403 / 3,174 bytes** → 报告与 run_log 写「渠道①不可用（累计第 **47** 批挂账）」，**未声称已发布**
- [x] 本文件 §1（O-1 → 47 批、新增 O-16）/ §2（新增 C-18）/ §4（最近一批改记 12-06 N/A）/ §5（本节）已按事实更新；备份 `STATUS.md.bak-20261206`

**2026-12-05（12-04 周五公告批次 · 12-05 组 02:30 未释放 → 单日组 · 主批 68 + backfill 6）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1700/1287/96** ｜ G2 `gates_1205.json` 无缺、四字段齐 ｜ G3 授予S=False、backfill 记S=0、泄漏 0 ｜ R 残差 5.1% OK）；冒烟 `smoke_hub.mjs` → **PASS**（lastThree 12-05/12-04/12-03、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`、bodyLen 20,852,937）
- [x] `python scripts/check_audit_guard.py` → **PASS**（对账脚本 38 份：带守卫 20 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1205.py` 带 `ok_cats<7 → exit 2`）
- [x] 对账 `audit_listing_1205.py` **7/7 分类 exit 0**：最新公告日**均为 2026-12-04**；12-05 组 `declared=None / got=0`（未释放）；12-04 组逐分类 `declared=got`（CV 292 / AI 285 / RO 127 / HC 23 / GR 15 / IV 15 / MM 5 = **762 槽位 / 608 唯一**，跨列表重复 154）
- [x] 无 `[CHECK]` 告警：PREV_DAY=12-03 各分类 `declared=got`（291/243/112/19/6/12/4 = **687 槽位 / 551 唯一**），`ok_cats=7/7`，audit exit **0**（非 2）；cs.CV `skip=500` 补 83 条、cs.AI 补 28 条
- [x] 上一组复采（12-03）**0 漏网**：未入馆 494 篇，摘要覆盖 **494/494 = 1.0000**（摘要取自 12-03 / 12-04 / 12-05 三份 RSS 全量，非仅今日文件），摘要/标题级命中 **57 篇全部落在上批处置集合**（`xr_pool_1204 ∪ nonxr_1204 ∪ rejected_1204 ∪ old_replace_1204 ∪ scored_1204`）→ `data/missed_xr_1205.json` 的 `leak` 为空
- [x] RSS：`WROTE=865`、`OK_CATS=7/7` exit 0，公告类型 new 448 / replace 257 / cross 160；条目 `published` **全为 2026-12-04**；与上批 859 条做 base_id 比对 `cur_only=842`（非陈旧 feed）；listing 608 篇 **100% 覆盖（缺收 0）**、摘要覆盖 **608/608 = 1.0000** → 免 API `id_list`；API 双主机仅 200 探针，无 406/429
- [x] 召回与甄别 `triage_1205.py`：KW **68** + 标题扩展词 **29** = **97** → 逐篇核摘要剔 **42**（7 类归因：机器人操作·人形运动 15 / 视觉基础任务 8 / 医学影像 5 / 自动驾驶·遥感 5 / 通用大模型·Agent 4 / 其他非沉浸式 4 / 内容创作2D 1）→ **55**（KW 48 + 扩展词 7）；库内既有 cross 再公告 **0 篇**
- [x] 残差复核：`residual_scan.py dump` **511 条** → 3 批逐条通读 → `verdicts.jsonl` **511 行全覆盖**（26 判 1 / 485 判 0）→ 判 **26 条（5.09%）**、采纳 **13**（12-02 3.35% → 12-03 3.06% → 12-04 4.03% → 本批 5.09%，仍未触发连续 3 日 >12% 上报；采纳率 50.0%）；**Top10 中 2 篇由该步捞回**（第 8 手部偏置、第 9 PhotonJEPA）
- [x] 全文抓取：主批 55 + 残差 13 + backfill 6 = **74 篇**，严格串行 3 s/篇 → **72 FULL（66 L0+FULL 主批 + 5 L0+FULL backfill + 1 L1+FULL）+ 2 PARTIAL**（2612.04761 5,251 / 2612.04994 5,763 字符，`arxiv.org/html/…v1` curl 复核 **404**、ar5iv 仅返摘要落地页 → TEC/EXP 各 2、总分 2.47 / 2.62 → C）；重试失败 0、无 429/406/502
- [x] **数据修补①**：`data/fulltext/_manifest.json` 在「残差 + backfill 分批补抓」时被整体覆盖（只剩 19 条），导致主批 55 篇 `evidence/level/chars` 为空 → 7 维表「证据」列空白、笔记写「，0 字符」；已用 `scripts/fix_evidence_1205.py` 从各篇 `.txt` 的 `# LEVEL / # EVIDENCE` 头回填，字符数按「去 `# ` 头注释后正文 strip 长度」计算（已在 4 篇上与旧批 `# CHARS` 逐一对齐），同步修正 `scored_1205.json` 55 行 + `registry.jsonl` 55 行、删除并重生 69 篇笔记。**不改变任何分数**
- [x] **数据修补②**：backfill 的「首发日」原按 RSS `published` 取（全为 12-04），实为 **replacement 公告日**；已改为按 arXiv id 前缀推首发月份（2026-04 ~ 2026-11），表内单列「首发月」与「RSS公告」两列
- [x] 评分：**9 组**子代理 digest（g1–g7 主批 55 / g8 残差 13 / bf backfill 6）+ 主会话按标准权重重算（子代理回传 `value` 有整数误差，**总分一律以主会话重算为准**，`data/_dig_all_1205.json`）；**本批 0 处 OVERRIDE**；铁律性 TRL 口径已执行（2612.04759 / 2612.04777 / 2612.04715 仅「将开源」→ TRL 3；Nostos 仅有链接标签无可核验 URL 亦记 3）
- [x] 三关：门① **0.273**（2612.05662 vs 库内 arXiv:2610.09853，Top5 全 ≤0.273）；门② **6 赛道、未回补**（`rescreen_ops` 空；重建与SLAM 3 / 世界模型与仿真 2 / 感知与认知 2 / 内容生成 1 / 空间计算与UI 1 / 神经渲染 1）；门③ **4.50 vs 4.500、margin +0.000** → `heavy_day_raw=true`、`blockbuster=false` → **不授 S**（4.50 记 A†）
- [x] backfill：**257 条 replace** 中 XR 命中 28 篇，二筛取 **6 篇**（Stipple 4.15 A / Mesh BDF 3.85 A / SplatFlux 3.85 A / Any3DAvatar 3.65 A / BAT-WAM 3.45 B / SpatialProbe 3.35 B），单列 `backfill-1205`，不参与重磅日判定；最高 4.15 不改变当日结论
- [x] 前端重建 `verified: {papers:1700, notes:1287, batches:96}`；12-05 卡 `count=68`（A36/B27/C5，max 4.50）/ backfill-1205 卡 `count=6`；`BATCH_LABELS` 补 2 条中文标签（首轮构建缺标签显示裸日期，补后重建）
- [x] 总索引刷新：文献库计数 1,626 → **1,700**、跨度 → 2026-12-05、批次表尾追加 1 行、新增状态注记（2026-12-05）+ 速查入口 3 处 + 明细段 ×2；行数 1,545 → **1,578**
- [x] 渠道② 已实推并核验（**两次推送**）：批次 commit **`6602bb2`** → 增量推送 **129 blob**（未变 3,131 / 删除 0 / 远端 3,137 文件）→ 远端 main **`bce4c85a`**；`deploy-pages.yml` run **`47406123935`** 全步骤 **success**（headSha = bce4c85a）；线上 **200 / 10,389,341 bytes**、含 `const DATA`、按换行归一（本地 CRLF 730 行 / 线上 LF）后 `byte-equal=True`（md5 `12391245b73af6a6be51b475ba75cdd8`）。**文档回填二次推送**：增量 6 blob → main **`67448a32`** → deploy **`47407018179`** success；`web/` 未变，线上字节与 md5 **完全相同**（二次推送不改页面字节属正常）
- [x] 渠道① 不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 根与 `/index.html` 均 **403 / 3,174 bytes** → 报告与 run_log 均写「渠道①不可用（累计第 **46** 批挂账）」，**未声称已发布**
- [x] 踩坑留痕：向 run_log 追加含反引号的段落时，用 `python -c "…"` 双引号内联导致 shell 执行反引号内容（曾在仓库根误建 7 个 0 字节文件 `主批/全文证据/公告日/批次/拉取日/旧稿/档位`，已删除并用 `scripts/append_runlog_1205.py` 重写）。**结论：含反引号的文本一律写成脚本文件再执行，不要走 shell 内联**

**2026-12-04（12-03 周四公告批次 · 12-04 组 02:30 未释放 → 单日组 · 主批 56 + backfill 6）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1626/1218/94** ｜ G2 `gates_1204.json` 无缺、四字段齐 ｜ G3 授予S=False、backfill 记S=0、泄漏 0 ｜ R 残差 4.0% OK）；冒烟 `smoke_hub.mjs` → **PASS**（lastThree 12-04/12-03/12-02、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`）
- [x] `python scripts/check_audit_guard.py` → **PASS**（对账脚本 37 份：带守卫 19 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1204.py` 带 `ok_cats<7 → exit 2`）
- [x] 对账 `audit_listing_1204.py` **7/7 分类 exit 0**：最新公告日**均为 2026-12-03**；12-04 组 `declared=None / got=0`（未释放）；12-03 组逐分类 `declared=got`（CV 291 / GR 6 / HC 19 / MM 4 / RO 112 / AI 243 / IV 12 = **687 槽位 / 551 唯一**，跨列表重复 136）
- [x] 无 `[CHECK]` 告警：PREV_DAY=12-02 的各分类 `declared=got`（332/7/29/4/150/355/18）全部对上，`ok_cats=7/7`，audit exit **0**（非 2）；cs.CV `skip=500` 补 123 条、cs.AI 补 98 条
- [x] 上一组复采：12-02 单日组 **749 篇唯一**、未入馆 **674 篇**，`674/674 ⊂ data/newday_1203.json`、与 `scored_1203.json` 交集 **0** → **0 漏网**（`data/missed_xr_1204.json` 为空数组）；唯一例外 2612.01342 以 v2 `replace-cross` 进 backfill（版本更新，非漏检）
- [x] RSS：`WROTE=859`、`OK_CATS=7/7` exit 0，公告类型 new 398 / replace 308 / cross 153；条目 `published` 全为 2026-12-03（公告时间戳，**不可当提交日**）；listing 551 篇 **100% 覆盖（缺收 0）**、摘要覆盖 **551/551 = 1.0000** → 免 API `id_list`；API 双主机仅 200 探针，无 406/429
- [x] 召回与甄别 `triage_1204.py`：KW **76** + 标题扩展词 **27** = **103** → 逐篇核摘要剔 **57**（7 条归因：机器人操作·人形运动 23 / 通用大模型·Agent 12 / 自动驾驶·遥感 9 / 医学影像 5 / 无线信道建模 4 / 其他非沉浸式3D 2 / 二维视觉·文档 2）→ **46**（KW 36 + 扩展词 10）；库内既有 cross 再公告 1 篇（2611.38361）已剔
- [x] 残差复核：`residual_scan.py dump` **447 条** → 3 批逐条通读 → `verdicts.jsonl` **447 行全覆盖**（18 判 1 / 429 判 0）→ 判 **18 条（4.03%）**、采纳 **10**（12-02 3.35% → 12-03 3.06% → 本批 4.03%，未触发连续 3 日 >12% 上报；采纳率 55.6%）；疑似漏检 9/18 集中在「世界模型与仿真」，提示该赛道关键词表偏薄
- [x] 全文抓取：主批 46 + 残差 10 + backfill 6 = **62 篇**，严格串行 3 s/篇 → **61 L0/FULL + 1 L1/PARTIAL**（2612.02982：`arxiv.org/html/…v1` curl 复核 **404**、ar5iv 仅 4,637 字符摘要页 → TEC/EXP 各 2、总分 2.07 C）；最长 454,751 字符（2612.03965）、最短 FULL 28,373 字符（2612.03792）；重试失败 0
- [x] 评分：**8 组**子代理 digest（g1–g7 覆盖主批 + g8 手工补 2612.03734，bf 覆盖 backfill 6）+ 主会话按标准权重复核；**3 处校准**：2612.03965 IMP 5→4、2612.04156 TRL 4→3、2612.04142 TRL 4→3（均已在报告 §5.5 留痕）；**1 处初筛翻案**：2612.03734 Splagent 补抓全文后入池（主批 45→46）
- [x] 三关：门① **0.238**（2612.04098 vs 库内 arXiv:2610.23039，Top5 全 ≤0.238）；门② **5 赛道、恰好贴线、未回补**（`rescreen_ops` 空）；门③ **4.30 vs 4.500、margin −0.200** → `heavy_day_raw=false`、`blockbuster=false` → **不授 S**
- [x] backfill：308 条 replace 中 XR 且未入馆 **6 篇**（GARD-GS 4.00 A / GSWAM 4.00 A / TransmissiveGS 3.85 A / EgoExo-WM 3.85 A / Velox 3.70 A / 野外隐式表面 3.30 B），单列 `backfill-1204`，不参与重磅日判定；最高 4.00 不改变当日结论
- [x] 前端重建 `verified: {papers:1626, notes:1218, batches:94}`；12-04 卡 `count=56`（A42/B10/C4，max 4.30）/ backfill-1204 卡 `count=6`；`BATCH_LABELS` 补 2 条中文标签；`node --check` 抽 2 块均通过
- [x] 总索引刷新：**补齐 12-03 批次遗漏项**（批次表行 ×2、速查入口、文献库计数 1,564→1,626、状态注记）+ 本批新增（状态注记 / 批次表行 ×2 / 明细段 ×2）；行数 1,507 → **1,545**；校验：89 行批次表中 24 行为状态日（无明细段）、本批 2 行 2 段一一对应、MOC 链接 0 缺失
- [x] 渠道② 已实推并核验：本地 commit **`85c4998`** → 增量推送 **112 blob**（未变 3,025 / 删除 0）→ 远端 main **`d011d388`**；push 事件**正常生成** run **`47180963692`**（未复现 O-14）→ 全步骤 success；线上 md5(LF) **997758f2…** 与本地一致、`byte-equal(LF)=True`、`live DATA 1626/1218/94`
- [x] 渠道① 不可用：ToolSearch **无** `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 根与 `/index.html` 均 **403 / 3,174 bytes** → run_log 与报告写「渠道①不可用（累计第 **45** 批挂账）」，**未声称已发布**
- [x] 本文件 §1/§4/§5 已按事实更新（O-1 → 45 批；§4 最近一批改记 12-04 PASS 并留档 12-03 索引缺口；§5 新增本节）

**2026-12-03（12-02 周二公告批次 · 12-03 组 02:30 未释放 → 单日组 · 主批 75 + backfill 6）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1564/1160/92** ｜ G2 `gates_1203.json` 无缺、险过四字段齐 ｜ G3 授予S=False、backfill 记S=0、泄漏 0 ｜ R 残差 3.1% OK）；冒烟另跑 `node scripts/smoke_hub.mjs` → **SMOKE: PASS**（`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true，`lastThree=[2026-12-03, 2026-12-02, 2026-12-01]`，`PAGE_ERRORS: none`）；判决已自动记账（`data/verdicts.jsonl` 共 15 批）
- [x] `python scripts/check_audit_guard.py` → **PASS**（对账脚本 36 份：带守卫 18 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1203.py` 自带 `ok_cats<7 → exit 2` 且在写 missed 之前）
- [x] 对账 `audit_listing_1203.py` **7/7 分类 exit 0**：最新公告日**均为 2026-12-02**；12-03 组 `declared=None / got=0`（尚未释放）；12-02 组逐分类 declared=got（CV 332 / GR 7 / HC 29 / MM 4 / RO 150 / AI 355 / IV 18 = **895 槽位 / 749 唯一**，跨列表重复 146）；cs.CV / cs.AI 的 **12-01 组**单页不足，各 `skip=500` 补页（`merged=408 total=576/576` / `merged=455`），12-01 组复采 679 槽位 `declared=got`
- [x] 无 `[CHECK]` 告警：PREV_DAY=12-01 的各分类 `declared=got`（576/19/51/6/274/…）全部对上，`ok_cats=7/7`，audit exit **0**（非 2，结论有效）
- [x] 上一组复采：12-01 单日组 **1,241 篇唯一**、registry 已含 79、未入馆 **1,162 篇**，摘要取自**上一批** RSS（`2026-12-02_all.jsonl` + `2026-12-01_all.jsonl`，不取今日文件）覆盖率 **1.0000**；XR 命中 **134 篇全部落在上批处置集合**（`data/missed_xr_1203.json` 内容为 `{}` 即 `leak=0`）→ **0 漏网**。复跑 `missed_xr_1203.py` 复现同值（1162 / 1.0000 / 134 / 0）
- [x] RSS：`WROTE=1148`、`OK_CATS=7/7` exit 0（唯一可采信口径），公告类型 new 555 / replace 399 / cross 194；条目 `published` 全为 2026-12-02（公告时间戳，**不可当提交日**）；listing 749 篇 **100% 覆盖（缺收 0）**、摘要覆盖 **749/749 = 1.0000** → 免 API `id_list`
- [x] 召回与甄别 `triage_1203.py`：KW **90** + 标题扩展词 **38** = **128** → 逐篇核摘要剔 **72**（7 条归因：其他 18 / 通用大模型·Agent 18 / 机器人操作·人形运动 16 / 自动驾驶·遥感 7 / 医学影像 7 / 二维视觉 5 / 语音音乐 1）→ **56**（KW 44 + 扩展词 12）；库内既有 0
- [x] 残差复核：`residual_scan.py dump` **621 条** → 4 批（190/190/190/51）逐批通读 → `verdicts.jsonl` **621 行全覆盖** → 判 **19 条（3.06%）**、采纳 **19**（12-01 批 1.72% → 12-02 批 3.35% → 本批 3.06%，未触发连续 3 日 >12% 上报）；清单**未并入 registry**，19 篇另跑全文与评分 → **捞回当日 Top1（2612.00969 WorldLifter）与 Top5（2612.01686 One 4RROW）**
- [x] 全文抓取：主批 56 + 残差 19 + backfill 6 = **81 篇**，严格串行 3 s/篇（三批执行）→ **77 L0/FULL + 4 L1/PARTIAL**（2612.01283 4,497 / 2612.01304 4,832 / 2612.01380 5,224 / 2612.00818 4,672；四篇 `arxiv.org/html/<id>v1` 经 curl 复核全 **404**、ar5iv 仅摘要落地页）；FULL 字符 **18,922–363,893**；`title == id` / `len(title)<12` 抽查 0 命中
- [x] 评分：**10 组**子代理 digest（g1–g3 各 9 篇、g4–g9 各 8 篇 = 75，bf 覆盖 backfill 6）+ 主会话按标准权重复核；**1 处 OVERRIDE**：2612.00730 IMP 5→4（value 4.50→4.30，消除「margin +0.003 达线但 <0.05 不授 S」的争议篇目）；修正 2 处 digest 标题转写（`4RROVV`→`4RROW`、`Hand–Object`→`Hand--Object`，`TITLE_FIX` 固化在 `build_scored_1203.py`）
- [x] 三关：门① **0.167**（2612.02452 vs 库内 arXiv:2609.19315，Top5 全 ≤0.167）；门② **5 赛道、未回补**；门③ **4.43 vs 4.497、margin −0.067** → `heavy_day_raw=false`、`blockbuster=false` → **不授 S**（本次为近一月最接近线的一次未达）
- [x] backfill：399 条 replace 中 XR 命中 **47** 篇，按「XR 核心议题 + 未入馆 + 与当日主线不重复」筛 **6 篇**（HoloMotion-1.5 4.30 A / 既视迭代 4.20 A / FAST-LIVO-RS 3.93 A / 几何高斯 3.65 A / G-Skin 3.57 B / 触觉潜空间 3.27 B），单列 `backfill-1203`，不参与重磅日判定、最高只记 A
- [x] 前端重建 `verified: {papers:1564, notes:1160, batches:92}`；12-03 卡 `count=75`（A53/B17/C5，max 4.43）/ backfill-1203 卡 `count=6`；`BATCH_LABELS` 补 2 条中文标签
- [x] 总索引刷新：状态注记追加 12-03（单日组口径 / 三关 / 证据等级 / 剔除归因 / 残差捞回 Top1 / cross 9 篇 / 校准披露）、批次表加 2 节、头部累计 **1,564** 与跨度到 **12-03**；行数 1,477 → **1,507**
- [x] 渠道② 已实推并核验：本地 commit **`a6398cf`** → 增量推送 **148 blob**（未变 2,883 / 删除 0）→ 远端 main **`0b74947b`**；push 事件未自动生成 run（见 §1 O-14）→ `gh workflow run deploy-pages.yml --ref main` run **`46946658793`** success → 线上 **HTTP 200 / 9,428,627 bytes**，LF 归一化 md5 **`a70d4d6f…`** 与本地 `web/xr-paper-hub.html` **逐字节相等**（CRLF↔LF 差 730 字节即 730 行换行符）
- [x] 渠道① 不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 根与 `/index.html` 均 **403 / 3,174 bytes** → 报告 §6.3 写「渠道①不可用（累计第 **44** 批挂账）」，**未声称已发布**
- [x] 本文件 §1/§4/§5 已按事实更新（O-1 → 44 批；O-14 新增；§4 最近一批改记 12-03 PASS 并保留 12-02 读数提示留档）

**2026-12-02（12-01 周二公告批次 · 12-02 组 02:30 未释放 → 单日组 · 主批 79 + backfill 5）**

- [x] `python scripts/check_release.py --smoke` → **PASS**（G1 **1483/1084/90** ｜ G2 `gates_1202.json` 无缺、险过四字段齐 ｜ G3 授予S=False、backfill 记S=0、泄漏 0 ｜ G4 冒烟 PASS ｜ R 残差 3.4% OK）；判决已自动记账（`data/verdicts.jsonl` 共 14 批）
- [x] `python scripts/check_audit_guard.py` → **PASS**（35 份脚本：守卫 17 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1202.py` 自带 `ok_cats<7 → exit 2` 且在写 missed 之前）
- [x] 对账 `audit_listing_1202.py` **7/7 分类 exit 0**：最新公告日**均为 2026-12-01**；12-02 组 `declared=None / got=0`（尚未释放）；12-01 组逐分类 declared=got（CV 576 / GR 19 / HC 51 / MM 6 / RO 274 / AI 600 / IV 16 = **1,542 槽位 / 1,241 唯一**；cs.CV `skip=500 merged=76 total=576/576`、cs.AI `merged=100 total=600/600`）
- [x] `[CHECK]` 告警已解释：cs.CV / cs.AI 的 `prev dec=None got=0`（PREV_DAY=11-30）属**窗口错位**——11-30 是周一合并释放日，槽位记在 12-01 组；该组已由 11-30 批 896 篇唯一与 `newday_1201.json` 的 896 条 `day=2026-11-30` 交叉证实；非抓取缺陷，audit exit 0
- [x] 上一组复采：11-30 合并组 **896 篇唯一**、registry 已含 62、未入馆 **834 篇**，三份 RSS（11-30/12-01/12-02）补摘要覆盖率 **1.0000**；XR 命中 **92 篇全部落在上批处置集合**（`data/missed_xr_1202.json` → `leak: []`）→ **0 漏网**
- [x] RSS：`WROTE=1738`、`OK_CATS=7/7`，公告类型 new 896 / replace 497 / cross 345；条目 `published` 全为 2026-12-01（公告时间戳，**不可当提交日**）；listing 1,241 篇 **100% 覆盖（缺收 0）**、摘要覆盖率 1.0000 → 免 API `id_list`；API 探针 200，cs.CV [11-29, 12-03) 374 条、最新 `<published>` 2026-11-30T18:59Z
- [x] 召回与甄别 `triage_1202.py`（首次落盘时因 `| tee | head` 提前关管道失败，改重定向后 rc=0）：KW **136** + 标题扩展词 **59** = **195** → 逐篇核摘要剔 **134**（9 条归因：机器人/人形/操作 37、LLM/VLM 空间推理 23、其他非沉浸式 3D 22、2D 视觉/文档 18、自驾 9、医学 8、LiDAR/惯导 8、通信/光学 5、遥感 4）→ **61**（KW 56 + 扩展词 5）
- [x] 残差复核：`residual_scan.py dump` **1,046 条** → 逐批通读 → `verdicts.jsonl` 1,046 行 → 判 **35 条（3.35%）**、采纳 **18**（11-27 批 5.71% → 12-01 批 1.72% → 本批 3.35%，未触发连续 3 日 >12% 上报）；清单**未并入 registry**，18 篇另跑全文与评分（含 Top10 第 10 名 2611.41314）
- [x] 全文抓取：主批 79 篇严格串行 3 s/篇（5m17s）→ **78 L0/FULL + 1 L1/PARTIAL**（2611.39152 tele-ultrasound mobile AR，4,521 字符）；backfill 5 篇全 L0/FULL（67,177–87,090）；全批字符 **4,521–261,178**；`title == id` / `len(title)<12` 抽查 0 命中
- [x] 评分：**9 组**子代理 digest（g1–g8 覆盖 79 篇 = 10+10+10+10+10+10+10+9，g9 覆盖 backfill 5）+ 主会话按标准权重复核；**5 处 OVERRIDE** 校准（TRL≥4 但无公开代码/无部署证据 → 回落 3）：SHrank 4.23→3.92（**改变 Top1 归属**）、FLINCH 3.93→3.85、Persistence Floors 3.90→3.82、Adversarial Procedural 3.88→3.80、GauBlend 3.60→3.52
- [x] 三关：门① **0.250**（2611.41827 vs 库内 arXiv:2609.24868）；门② **6 赛道、未回补**；门③ **4.08 vs 4.497、margin −0.417** → `heavy_day_raw=false`、`blockbuster=false` → **不授 S**（4.08 亦 < 4.20 分数下限，双重不成立）
- [x] backfill：59 条 replace XR 候选中筛 **5 篇**（Scene-and-Human 3.70 A / SplatScout 3.70 A / MV-Forcing 3.55 B / FujinSplat 3.50 B / MiXR 3.28 B），单列 `backfill-1202`，不参与重磅日判定
- [x] 前端重建 `verified: {papers:1483, notes:1084, batches:90}`；12-02 卡 `count=79` / backfill-1202 卡 `count=5`；`BATCH_LABELS` 补 2 条中文标签
- [x] 前端冒烟 **PASS**（`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true，`PAGE_ERRORS: none`；由 `check_release.py --smoke` 的 G4 调用）
- [x] 总索引刷新 `refresh_moc_index_1202.py`：状态注记追加 12-02（单日组口径 / 三关 / 证据等级 / 剔除归因 / 残差 / cross 15 篇 / **TRL 校准 5 篇显式披露**）、批次表加 2 行、速查入口换 12-02、头部累计 **1,483** 与跨度到 12-02；行数 1,445 → **1,478**
- [x] 渠道② 已实推并核验：本地 commit **`c1b0cdc`** → 增量推送 **136 blob**（未变 2,753 / 删除 0）→ 远端 main **`8b8c4929`** → deploy run **`46726382015`** success → 线上 **HTTP 200 / 8,718,039 bytes**，LF 归一化 md5 **`83407107…`** 与本地 `web/xr-paper-hub.html` **逐字节相等**（CRLF↔LF 差 730 字节即 730 行换行符，非内容差异）
- [x] 渠道① 不可用：无 `workbuddy_sites_deploy` 工具，`xr-paper-hub.app.workbuddy.host` 仍 403 → 报告 §6.3 写「渠道①不可用（累计第 **43** 批挂账）」，**未声称已发布**
- [x] 本文件 §1/§4/§5 已按事实更新（O-1 → 43 批；§4 最近一批改记 12-02 PASS 并注明「单日组与合并组不可直接横比」）


**2026-11-30（上一批，留档：状态日 · 11-27 周五公告组连续第 3 日未释放 · 0 新稿）**
**2026-12-01（11-30 周一公告批次 · 合并 11-27 周五积压组 · 主批 62 + backfill 5）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1399/1012/88** ｜ G2 `gates_1201.json` 无缺、险过四字段齐 ｜ G3 授予S=True、backfill 记S=0、泄漏 0 ｜ R 残差 1.72% OK）；判决已自动记账（`data/verdicts.jsonl` 共 13 批）
- [x] `python scripts/check_audit_guard.py` → **PASS**（34 份脚本：守卫 16 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1201.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前）
- [x] 对账 `audit_listing_1201.py` **7/7 分类 exit 0**：最新公告日**均为 2026-11-30**；`NEW_DAYS=11-27~12-01` 中 11-27/28/29 与 12-01 四日 `declared=None / got=0`；11-30 组逐分类 declared=got（CV 410 / GR 17 / HC 31 / MM 8 / RO 177 / AI 410 / IV 27 = **1,080 槽位 / 896 唯一**）
- [x] 上一组复采：11-26 组逐分类 **declared=got（695 槽位）**，未入馆 **513 篇**与 11-27 批记录 ID 集合逐篇一致；本批 KW/扩展词命中与其**交集 0** → **0 漏网**
- [x] RSS：`WROTE=1348`、`OK_CATS=7/7`，`lastBuildDate` Mon 30 Nov 07:42 UTC、条目 `pubDate` 全为 11-30（公告时间戳）；listing 896 篇 **100% 覆盖（缺收 0）**、摘要覆盖率 1.0000 → 免 API `id_list`；API 仅用于 54 篇提交日核验
- [x] 召回与甄别 `triage_1201.py`：KW **108** + 标题扩展词 **33** = **141** → 逐篇核摘要剔 **92**（8 条正则归因，机器人操作 25 / 其他 21 / 自驾 14 / 医学 11 / LLM 10 / 2D 视觉 6 / 遥感 4 / 无线 1）→ **49**（KW 41 + 扩展词 8）
- [x] 残差复核：`residual_scan.py dump/ingest` → 扫描 **755**、判 **13（1.72%）**、采纳 **13**（低于 11-27 的 5.71%，但采纳绝对数为近批最高，占主批 21%）；清单**未并入 registry**，13 篇另跑全文与评分
- [x] 全文抓取：67 篇严格串行 3 s/篇（49 篇 3m14s + 18 篇）→ **67 L0 / FULL、零降级**（24,453–192,440 字符）；抽检 2611.36099 关键数字与全文一致，`title == id` / `len(title)<12` 抽查 0 命中
- [x] 评分：7 组子代理 digest（10+10+10+10+9+9+9）+ 主会话按标准权重复核；6 处 `OVERRIDE` 校准（4 篇综述/艺术原型下调至 C，2 篇纯基准只修 PER）
- [x] 三关：门① **0.222**（2611.37560 vs 库内 2611.26493）；门② **6 赛道、未回补**；门③ **4.57 vs 4.465、margin +0.105 → blockbuster=true**，授 3 个 S（4.57 / 4.35 / 4.30）
- [x] 前端重建 `verified: {papers:1399, notes:1012, batches:88}`；12-01 卡 `count=62` / backfill-1201 卡 `count=5`；`BATCH_LABELS` 补 2 条中文标签；两个内联脚本 `node --check` 通过
- [x] 前端冒烟 **PASS**：`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true；5 标签渲染 4/2/2/3/1；排序 8 项单调性 + 隐藏开关 + 弹层三组交互；`nCards=88`；lastThree 首卡 2026-12-01；`PAGE_ERRORS: none`
- [x] 总索引刷新：状态注记追加 12-01（含积压窗口 / 三关 / 证据等级 / 剔除归因 / 残差 / cross 说明）、批次表加 2 行、速查入口换 12-01、头部累计 1,399 与跨度到 12-01；明细段 61 段、白名单外 0 缺行
- [x] 渠道② 已实推并核验：本地 commit **`5e05386`** → 增量推送 **121 blob**（未变 2,636 / 删除 0）→ 远端 main **`dde36241`**；push 触发的 deploy run `46491265308` **failure**（`Found 0 artifact(s)`）→ `gh run rerun --failed` 后报 `Multiple artifacts ... count is 2`（rerun 会双上传）→ `gh workflow run` 起新 run `46491596516` **success**；随后两个收尾提交 `55ce3c0`（STATUS）与 workflow 修复（远端 `b95530c0`）各自触发 run `46492100269` failure / `46492480989` **success**（加 `sleep 10` 后不再空跑）；线上 **HTTP 200 / 8,131,690 bytes**，LF 归一化 md5 **`4cd37e50…`** 与本地 `web/xr-paper-hub.html` **逐字节相等**（含 `const DATA` / `2026-12-01` / `1399`）
- [x] 渠道① 不可用：无 `workbuddy_sites_deploy` 工具，`xr-paper-hub.app.workbuddy.host` 根与子路径均 **403 / 3,174 bytes** → 报告写「渠道①不可用（累计第 **42** 批挂账）」，**未声称已发布**
- [x] 本文件 §1/§4/§5 已按事实更新（O-1 → 42 批；O-13 补「rerun 会产生双产物、须用 workflow_dispatch 起新 run」；§4 最近一批改记 12-01 PASS）


- [x] `python scripts/check_release.py` → **N/A（状态日）**（G1 **1332/954/86** ｜ G2 `gates_1130.json` 状态日分支验窗口字段 → PASS ｜ G3 本批无新稿、泄漏 0 → PASS ｜ R 残差「不适用」，**未补造 residual 文件**）；C-16 后记账默认开启，已自动写入 `data/verdicts.jsonl`（共 **12** 批）
- [x] `python scripts/check_audit_guard.py` 无违规（**33 份**脚本：守卫 15 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1130.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前）
- [x] 对账 `audit_listing_1130.py` **7/7 分类 exit 0**：最新公告日**均为 2026-11-26**（CV 288/GR 10/HC 20/MM 7/RO 109/AI 248/IV 13 = **695 槽位**，逐分类 declared=got）；`NEW_DAYS = [11-27, 11-28, 11-29, 11-30]` 四日 `declared=None / got=0` → **11-27 周五组连续第 3 日未释放**
- [x] 交叉复核（`scripts/probe_1130.py`）：`recent?cb=1130a`、`pastweek`（7/7 分类）、跨学科 `math.AP` / `cs.CL` / `physics.optics` `pastweek` → **均为 `Thu, 26 Nov 2026`**，排除分类级与本机故障
- [x] 上一组复采：11-26 组逐分类 **declared=got（695 槽位）**，未入馆 **513 篇**，与 11-28 / 11-29 运行 `missed_prev_*.json` **513/513 逐篇 id 一致（双向差集 0）**；唯一论文 **569 篇**（569 − 56 已入馆 = 513）
- [x] 漏网复核：`scripts/filter_missed_1130.py`（摘要取自 11-27（上一批，849 条）+ 11-28（398 条）；**今日 RSS 为 0 条目空源不可用**）→ 摘要覆盖 **513/513 = 1.0000**，摘要/标题级命中 **47 篇全部**落在 11-27 处置集合 → **0 漏网**（`data/missed_xr_1130.json` 为空）
- [x] RSS 判读：`OK_CATS=7/7`、**`WROTE=0`**，七分类**全部 0 条目**（`lastBuildDate` Sun 29 Nov 05:00 UTC）——无陈旧 feed 陷阱，仍按 listing 日期头复核后判状态日
- [x] 系统可用性加证（连续第 3 个状态日专项）：`arxiv.org/abs/<id>` 抽检 **3/3 返回 200 且含 Abstract 正文**（2611.34932 / 2611.33313 / 2611.31822）；arXiv 首页**无维护/延迟公告** → **站点可读，缺的是公告批次未发布**
- [x] `data/gates_1130.json` 四字段齐全且布尔自洽（`today_max=null`、`margin=null`、`heavy_day_raw/heavy_day/blockbuster/s_awarded` 全 false、`verdict=no_candidate_status_day`）+ `window_excludes_today=true`、`window_excludes_this_run_batches=true`、`this_run_batches_excluded=[]` + `window_lo/hi = 2026-10-31 / 2026-11-30`、`in_window=633`、`top10_mean=4.465`
- [x] 门③ 现算 **4.465**（与 11-28 / 11-29 同值但窗口已连续滑动两次：剔除 10-30 组 6 条、无新增入窗，被剔条目均未进 Top10 → **Top10 集合与均分不变**，非「未现算」）；已在报告 §5.1 与 MOC 注明「同值属巧合，下一批勿沿用」
- [x] 残差复核 **不适用**（状态日无 `nonxr_1130`），未生成 `data/residual_1130.json`；历史 rate 留档 1.52%（11-26）/ 5.71%（11-27）
- [x] 前端重建 `verified: {papers:1332, notes:954, batches:86}`；11-30 卡 `count=0` + `refPapers=63`（前沿参考）；`BATCH_LABELS` 补 1 条中文标签
- [x] 前端冒烟 **PASS**：`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true；5 标签渲染 4/2/2/3/1；排序 8 项单调性 + 隐藏开关 + 弹层三组交互；`nCards=86`；lastThree 首卡 2026-11-30；`PAGE_ERRORS: none`（内联脚本另做 `node --check` 双块通过）
- [x] 总索引刷新：状态注记追加 11-30、批次表加 1 行（`2026-11-30 | — | 0 新稿`，状态日**不配明细段**，与 11-22 / 11-23 / 11-28 / 11-29 同例）、速查入口「最新运行状态」换 11-30 报告、「最后更新」行改 11-30
- [x] 交付前抽查 `title == id` / `len(title)<12`：本日无新增 registry 行，历史抽查仍 0 命中
- [x] 渠道② 已实推并核验：批次 commit **`6470cb8`**（23 变更）→ 增量推送 24 blob → 远端 main **`e40f77e5`**；deploy run **`46296502474`** 首发 `Found 0 artifact(s)` 失败（O-13 平台侧）→ `gh run rerun` 一次即 **success**；线上 **7,642,049 bytes**、LF 归一化 md5 **`73e13108fa8cd87d49da6f0105eccf96`** 与本地**逐字节相等**；线上 DATA 1332/954/86、11-30 卡 count=0 / refPapers=63
- [x] 渠道① 不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 根与子路径均 **403 / 3,174 bytes** → 报告与 run_log 写「渠道①不可用（累计第 **41** 批挂账）」，**未声称已发布**

**2026-11-29（上一批，留档：状态日 · 11-27 周五公告组连续第 2 日未释放 · 0 新稿）**

- [x] `python scripts/check_release.py` → **N/A（状态日）**（G1 **1332/954/85** ｜ G2 `gates_1129.json` 状态日分支验窗口字段 → PASS ｜ G3 本批无新稿、泄漏 0 → PASS ｜ R 残差「不适用」，**未补造 residual 文件**）；C-16 后记账默认开启，已自动写入 `data/verdicts.jsonl`（共 **11** 批）
- [x] `python scripts/check_audit_guard.py` 无违规（**32 份**脚本：守卫 14 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1129.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前）
- [x] 对账 `audit_listing_1129.py` **7/7 分类 exit 0**：最新公告日**均为 2026-11-26**（CV 288/GR 10/HC 20/MM 7/RO 109/AI 248/IV 13 = **695 槽位**，逐分类 declared=got）；`NEW_DAYS = [2026-11-27, 2026-11-28, 2026-11-29]` 三日 `declared=None / got=0` → **11-27 周五组连续第 2 日未释放**（工作日公告跳空，同 10-29 / 11-12；周末为 `skipDays`）
- [x] 交叉复核（`scripts/probe_1129.py`）：`recent?cb=1129a`（cs.CV / cs.AI / cs.RO）、`pastweek`（7/7 分类）、跨学科 `math.AP` / `cs.CL` / `physics.optics` `pastweek` → **均为 `Thu, 26 Nov 2026`**，排除分类级与本机故障
- [x] 上一组复采：11-26 组逐分类 **declared=got（695 槽位）**，未入馆 **513 篇**，与 11-28 运行 `missed_prev_1128.json` **513/513 逐篇 id 一致（双向差集 0）**；唯一论文 **569 篇**（569 − 56 已入馆 = 513）
- [x] 漏网复核：`scripts/filter_missed_1129.py`（摘要取自 11-27（上一批，849 条）+ 11-28（398 条）；**今日 RSS 为空文件不可用**）→ 摘要覆盖 **513/513 = 1.0000**，摘要/标题级命中 **47 篇全部**落在 11-27 处置集合 → **0 漏网**（`data/missed_xr_1129.json` 为空）
- [x] RSS 判读：`OK_CATS=7/7`、**`WROTE=0`**，七分类**全部 0 条目**——本次**无陈旧 feed 陷阱**（与 11-28 的 cs.AI 398 条重戳不同），仍按 listing 日期头复核后判状态日
- [x] `data/gates_1129.json` 四字段齐全且布尔自洽（`today_max=null`、`margin=null`、`heavy_day_raw/heavy_day/blockbuster/s_awarded` 全 false、`verdict=no_candidate_status_day`）+ `window_excludes_today=true`、`window_excludes_this_run_batches=true`、`this_run_batches_excluded=[]` + `window_lo/hi = 2026-10-30 / 2026-11-29`、`in_window=639`、`top10_mean=4.465`
- [x] 门③ 现算 **4.465**（与 11-28 同值但窗口已滑动：下界 10-29→10-30 剔除 20 条（10-29 批）均未进 Top10，**Top10 集合与均分不变**，非「未现算」）；已在报告 §5.1 与 MOC 注明「同值属巧合，下一批勿沿用」
- [x] 残差复核 **不适用**（状态日无 `nonxr_1129`），未生成 `data/residual_1129.json`；历史 rate 留档 1.52%（11-26）/ 5.71%（11-27），距 12% 阈值远
- [x] 前端重建 `verified: {papers:1332, notes:954, batches:85}`；11-29 卡 `count=0` + `refPapers=63`（前沿参考）、11-27 卡 `表内=55`、backfill-1127 卡 `表内=8`；`BATCH_LABELS` 补 1 条中文标签
- [x] 前端冒烟 **PASS**：`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true；5 标签渲染 4/2/2/3/1；排序 8 项单调性 + 隐藏开关 + 弹层三组交互；`nCards=85`；lastThree 首卡 2026-11-29；`PAGE_ERRORS: none`（内联脚本另做 `node --check` 双块通过）
- [x] 总索引刷新：状态注记追加 11-29、批次表加 1 行（`2026-11-29 | — | 0 新稿`，状态日**不配明细段**，与 11-22 / 11-23 / 11-28 同例）、速查入口「最新运行状态」换 11-29 报告、「最后更新」行改 11-29
- [x] 交付前抽查 `title == id` / `len(title)<12`：本日无新增 registry 行，历史抽查仍 0 命中
- [x] 渠道② 已实推并核验（三次增量，最终态一致）：批次 commit **`1ba933f`**（23 变更）→ 文档回填 **`6527cbc`**（4 变更）→ MOC 注记补全 + 重建前端 **`af1947c`**（2 变更）→ 远端 main **`10856ec4`**，deploy run **`46177586225` success**；线上 **7,618,188 bytes**、LF 归一化 md5 **`b0138b2d38ec1e5cd36aa3a2c4d6b589`** 与本地**逐字节相等**；线上 DATA 1332/954/85、11-29 卡 count=0 / refPapers=63、11-27 卡 count=55
- [x] 渠道① 不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 根与子路径均 **403 / 3,174 bytes** → 报告与 run_log 写「渠道①不可用（累计第 **40** 批挂账）」，**未声称已发布**

**2026-11-28（上一批，留档：状态日 · 11-27 周五公告组未释放 · 0 新稿）**

- [x] `python scripts/check_release.py` → **N/A（状态日）**（G1 **1332/954/84** ｜ G2 `gates_1128.json` 状态日分支验窗口字段 → PASS ｜ G3 本批无新稿、泄漏 0 → PASS ｜ R 残差「不适用」，**未补造 residual 文件**）；按 C-14 口径记 N/A，不 `--record`
- [x] `python scripts/check_audit_guard.py` 无违规（**31 份**脚本：守卫 13 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1128.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前）
- [x] 对账 `audit_listing_1128.py` **7/7 分类 exit 0**：最新公告日**均为 2026-11-26**（CV 288/GR 10/HC 20/MM 7/RO 109/AI 248/IV 13 = **695 槽位**，逐分类 declared=got）；`NEW_DAYS = [2026-11-27, 2026-11-28]` 两日 `declared=None / got=0` → **11-27 周五组未释放**（工作日公告跳空，同 10-29 / 11-12）
- [x] 交叉复核：`recent?cb=1128a` 与 `pastweek`（cs.CV）均 `Thu, 26 Nov 2026`；跨学科 `math.AP` / `cs.CL` `pastweek` 同为 11-26 → 排除分类级 / 本机故障
- [x] 上一组复采：11-26 组重新拉取去重 **569 篇唯一**（`data/group_1126_1128.json`），已入馆 **56**（11-27 主批 55 逐篇在组内 + 1 篇库内既有 cross 再公告），未入馆 **513**；摘要覆盖 **513/513 = 1.0000**，摘要/标题级命中 **47 篇全部**落在 11-27 处置集合 → **0 漏网**（`data/missed_xr_1128.json` 为空）
- [x] RSS 判读（本日关键）：`OK_CATS=7/7`、`WROTE=398`；6 分类 0 条目；cs.AI 398 条 `lastBuildDate` Fri 27 Nov 05:00 UTC、条目 `published` 全为 11-27，**看似新公告**，逐条 `base_id` 比对上一批 `2026-11-27.jsonl`（849 条）→ **全部在内、`cur_only=0`** → 判为陈旧 feed 重戳日期，不构成新稿
- [x] `data/gates_1128.json` 四字段齐全且布尔自洽（`today_max=null`、`margin=null`、`heavy_day_raw/heavy_day/blockbuster/s_awarded` 全 false、`verdict=no_candidate_status_day`）+ `window_excludes_today=true`、`window_excludes_this_run_batches=true`、`this_run_batches_excluded=[]` + `window_lo/hi = 2026-10-29 / 2026-11-28`、`in_window=659`、`top10_mean=4.465`
- [x] 门③ 现算 **4.465**（较上批 4.459 +0.006：10-28 批出窗、11-27 批入库含 backfill 4.43）；窗口每日滑动，已在报告与 MOC 注明「下一批勿沿用」
- [x] 残差复核 **不适用**（状态日无 `nonxr_1128`），未生成 `data/residual_1128.json`；历史 rate 留档 1.52%（11-26）/ 5.71%（11-27），距 12% 阈值远
- [x] 前端重建 `verified: {papers:1332, notes:954, batches:84}`；11-28 卡 `count=0` + `refPapers=63`（前沿参考）、11-27 卡 `表内=55`、backfill-1127 卡 `表内=8`；`BATCH_LABELS` 补 1 条中文标签
- [x] 前端冒烟 **PASS**：`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true；5 标签渲染 4/2/2/3/1；排序 8 项单调性 + 隐藏开关 + 弹层三组交互；`nCards=84`；lastThree 首卡 2026-11-28；`PAGE_ERRORS: none`（内联脚本另做 `node --check` 双块通过）
- [x] 总索引刷新：状态注记追加 11-28、批次表加 1 行（`2026-11-28 | — | 0 新稿`，状态日**不配明细段**，与 11-22 / 11-23 同例）、速查入口「最新运行状态」换 11-28 报告、「最后更新」行由 11-24（积压未更新）修正为 11-28；自检：批次表 78 行 / 明细段 64 段，缺段 20 行**全部为状态日或历史早批**（本批新增 1 行属状态日、无段，不计失配）
- [x] 交付前抽查 `title == id` / `len(title)<12`：本日无新增行（registry 无变更），历史抽查仍 0 命中
- [x] 渠道② 已实推并核验：本地 commit **`ccfc99d`**（23 文件）→ 增量推送（**23** 变更 / 2,579 未变 / 删除 0）→ 远端 main **`88abd8b2`** → deploy run **`46051337762` success**；线上 **HTTP 200 / 7,594,781 bytes**、含 `const DATA`，LF 归一化 md5 **`df69a604fdb66b88c87ed339283c05b2`** 与本地**逐字节相等**；线上 DATA 1332/954/84、11-28 卡 count=0 / refPapers=63、11-27 卡 count=55、backfill-1127 卡 count=8
- [x] 渠道① 不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy` → 报告与 run_log 写「渠道①不可用（累计第 **39** 批挂账）」，**未声称已发布**

**2026-11-27（上一批，留档：11-26 周四公告批次，单日组、无周末积压；非重磅日无 S）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1332/954/83** ｜ G2 `gates_1127.json` 无缺、险过四字段齐 ｜ G3 本批授予S=False、backfill 记S=0、泄漏 0 ｜ R 残差 **5.7%**）；`--record` 已写入 `data/verdicts.jsonl`（共 **9** 批）
- [x] `python scripts/check_audit_guard.py` 无违规（**30 份**脚本：守卫 12 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1127.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前，并传入第三参数窗口下界 2026-11-25）
- [x] 对账 `audit_listing_1127.py` **7/7 分类 exit 0**：11-26 组 **695 槽位 / 569 唯一**（CV 288/GR 10/HC 20/MM 7/RO 109/AI 248/IV 13）；11-27 组 `declared=None`（未释放）；11-25 组复采逐分类 declared=got（CV 302/302 含 `skip=500` 补 90、AI 300/300 含补 48）→ **无新增漏跑窗口**
- [x] 上一组复采核验（`scripts/missed_xr_1127.py`）：11-25 组未入馆 **569 = 624 − 55**，摘要覆盖 **569/569 = 1.0000**、缺摘要 0；摘要/标题级命中 **53 篇全部**落在上批处置集合 → **0 漏网**（`leak_n=0`）
- [x] `data/gates_1127.json` 四字段齐全且布尔自洽（`today_max=4.35`、`heavy_day_raw=false`、`heavy_day=false`、`margin=-0.109`、`blockbuster=false`、`s_awarded=false`、`verdict=non_blockbuster`）+ `window_excludes_today/this_run_batches` 留痕 + `window_lo/hi = 2026-10-28 / 2026-11-27`、`in_window=626`
- [x] **门② 回补一次**：纯值 Top10 仅 4 赛道（重建与SLAM×5）→ 剔 2611.34932（4.01，该赛道第 5 篇、**仍入馆写笔记记 A**）补 2611.33467（4.00，世界模型与仿真）→ 定稿 5 赛道；`gates_1127.json` 的 `gate2.rescreen_ops` 与笔记正文均留痕
- [x] **库内 cross 再公告去重**：2611.30173 在池内且 `in_registry=true`（11-25 批 3.71），初版定稿误纳入 → 移入 REJECT，主批 44→43、全量 64→63，并**重跑 `build_scored_1127.py` 与 `gates_1127.py`**（否则门① 会与自身比对、虚高且无效）；run_log 与报告 §5.2 已写明
- [x] 残差复核：扫描 **525**、判 **30**（**5.71%**）、采纳 **12**（另跑全文抓取：11 FULL + 1 PARTIAL）；`verdicts.jsonl` 逐条 525 行（分母口径沿用「写满全行」）；rate 显著高于近批 1.5–2.8%，未达 12% 上报阈值，**未自行扩表**，缺口方向记入报告 §6.3
- [x] 全文：63 篇串行 3 s/篇 → **62 L0/FULL + 1 L1/PARTIAL**；字符 23,717–312,858。**O-12 守卫首次真实拦截**：2611.33313 的 ar5iv 返回摘要落地页（4,551 字符、含 "Skip to main content"）→ PARTIAL + TEC/EXP 下调至 2/2、value 2.23、C 级仅入馆
- [x] 前端重建 `verified: {papers:1332, notes:954, batches:83}`；11-27 卡 `表内=55`（A37/B13/C5）、backfill-1127 卡 `表内=8`（A7/B1），均非 0（`7dim-table.md` 保留 `arXiv` 列）；`BATCH_LABELS` 补 2 条中文标签
- [x] 前端冒烟 **PASS**：`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true；5 标签渲染 4/2/2/3/1；排序 8 项单调性 + 隐藏开关（localStorage 落盘/复原）+ 弹层三组交互；`nCards=83`；lastThree 首卡 2026-11-27；`PAGE_ERRORS: none`（内联脚本另做 `node --check` 通过）
- [x] 总索引刷新：状态注记追加 11-27、速查入口换「最新一期 MOC-2026-11-27 / 上一期 11-26 / 笔记 954 篇」、批次表加 2 行、页尾加 2 个明细段、页首换 1,332（1,370 → 1,406 行）；自检「新增 2 行 ↔ 新增 2 段」通过（历史遗留 2 处不匹配仍为 2026-10-07 缺行与 backfill-2603-2609 异名，已白名单）
- [x] 交付前抽查 `title == id` / `len(title)<12`：新增 63 行 0 命中；新增档位 0 S / 44 A / 14 B / 5 C，与 gates/scored 一致
- [x] 渠道② 已实推并核验：本地 commit **`4d5fa2e`** → 增量推送（**127** 变更 / 2,456 未变 / 删除 0）→ 远端 main **`3d8cec6c`** → deploy run **`45882725875` success**；线上 **HTTP 200 / 4,840,812 字符**、含 `const DATA`、含 `2026-11-27`，与本地**逐字节相等**
- [x] 渠道① 不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy` → 报告与 run_log 写「渠道①不可用（累计第 **38** 批挂账）」（渠道① 实测部分见 §附录，未声称已发布）


**2026-11-26（上一批，留档：11-25 周三公告批次，单日组、无周末积压；重磅日）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1269/896/81** ｜ G2 `gates_1126.json` 无缺、险过四字段齐 ｜ G3 本批授予S=True、backfill 记S=0、泄漏 0 ｜ R 残差 **1.5%**）
- [x] 对账 `audit_listing_1126.py` **7/7 分类 exit 0**：11-25 组 **761 槽位 / 624 唯一**（CV 302/GR 11/HC 21/MM 7/RO 111/AI 300/IV 9）；11-26 组 `declared=None`（未释放）；11-24 组复采逐分类 declared=got（494/13/61/18/191/485/23 = 1,285 槽位）→ **无新增漏跑窗口**
- [x] 上一组复采核验（新增 `scripts/missed_xr_1126.py`）：11-24 组未入馆 **977 = 1,045 − 68**，摘要覆盖 **977/977 = 1.0000**、缺摘要 0；摘要/标题级命中 **84 篇全部**落在上批处置集合（scored 74 / pool 146 / nonxr 899 / old_replace 35 四集合的并集覆盖）→ **0 漏网**（`leak_n=0`）
- [x] `data/gates_1126.json` 四字段齐全且布尔自洽（`today_max=4.57`、`heavy_day_raw=true`、`heavy_day=true`、`margin=+0.138`、`blockbuster=true`、`s_awarded=true`、`verdict=blockbuster_heavy_day`）+ `window_excludes_today/this_run_batches` 留痕 + `window_lo/hi = 2026-10-27 / 2026-11-26`、`in_window=580`
- [x] 残差复核：扫描 **527**、判 **8**（**1.52%**）、采纳 **8**；`verdicts.jsonl` 逐条 527 行（分母口径沿用「写满全行」才得 1.52%）；另通读补入 3 篇（2611.31757 / 2611.32034 / 2611.32396，未被自动 flagged，已在 gates 的 `recall.note` 与报告 §5.3 显式写明）
- [x] 全文：63 篇串行 3 s/篇 → **63 L0/FULL、无 PARTIAL**；字符 24,073–242,491。**O-12 守卫已入库**（`grade_evidence()` + `LANDING_RE`），本批未触发即生效
- [x] 前端重建 `verified: {papers:1269, notes:896, batches:81}`；11-26 卡 `表内=55`（S3/A18/B28/C6）、backfill-1126 卡 `表内=8`（A6/B1/C1），均非 0（`7dim-table.md` 保留 `arXiv` 列）；`BATCH_LABELS` 补 2 条中文标签
- [x] 前端冒烟 **PASS**：`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true；5 标签渲染 4/2/2/3/1；排序 8 项单调性 + 隐藏开关（localStorage 落盘/复原）+ 弹层三组交互；`nCards=81`；lastThree 首卡 2026-11-26；`PAGE_ERRORS: none`
- [x] 总索引刷新：状态注记追加 11-26、速查入口换「最新一期 MOC-2026-11-26 / 上一期 11-25 / 笔记 896 篇」、批次表加 2 行、页尾加 2 个明细段、页首换 1,269（1,334 → 1,370 行）；自检「新增 2 行 ↔ 新增 2 段」通过（历史遗留 2 处不匹配仍为 2026-10-07 缺行与 backfill-2603-2609 异名，已白名单）
- [x] 交付前抽查 `title == id` / `len(title)<12`：新增 63 行 0 命中；新增档位 S 3 / A 24 / B 29 / C 7，与 gates/scored 一致
- [x] 渠道② 已实推并核验：本地 commit **`3779e92`** → 增量推送（**112** 变更 / 2,349 未变 / 删除 0）→ 远端 main **`7c5829c0`** → deploy run **`45682436410`** 首跑 failure（`No artifacts named "github-pages"`）、`gh run rerun` 后 **success**；线上 **HTTP 200 / 7,018,738 bytes**、含 `const DATA`、LF 归一化 md5 **`b88af674cce7deaa335707dc52c85ea6`** 与本地**逐字节相等**；收尾文档提交 `184d2b10` 的部署曾因 Actions 侧 `Found 0 artifact(s)` 连续 3 次失败（见 O-13），平台恢复后最终提交 **`97867606`** 的 run **`45683331850` success**，线上复验仍 200 且 md5 一致
- [x] 渠道① 不可用：本会话 ToolSearch **无** `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 仍 403 → 报告与 run_log 写「渠道①不可用（累计第 **37** 批挂账）」，**未声称已发布**


**2026-11-25（上一批，留档：11-24 周二公告批次，含 11-21/11-22 周末积压）**

- [x] `python scripts/check_release.py` → **PASS**（G1 **1206/840/79** ｜ G2 `gates_1125.json` 无缺、险过四字段齐 ｜ G3 本批授予S=False、backfill 记S=0、泄漏 0 ｜ R 残差 **2.5%**）；`--record` 已写入 `data/verdicts.jsonl`（共 **5** 批）
- [x] `python scripts/check_audit_guard.py` 无违规（**28 份**脚本：守卫 10 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1125.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前，并传入第三参数窗口下界 2026-11-23）
- [x] 对账 `audit_listing_1125.py` **7/7 分类 exit 0**：11-24 组 **1,285 槽位 / 1,045 唯一**（CV 494/GR 13/HC 61/MM 18/RO 191/AI 485/IV 23）；11-25 组 `declared=None`（未释放）；11-23 组复采逐分类 declared=got（506 槽位 / 404 唯一）；未入馆 363 篇摘要级 **363/363** 覆盖（0 篇缺摘要），命中 40 篇**全部**在上批处置集合 → **0 漏网**
- [x] `data/gates_1125.json` 四字段齐全且布尔自洽（`today_max=4.21`、`heavy_day_raw=false`、`margin=-0.222`、`blockbuster=false`、`s_awarded=false`）+ `window_excludes_today/this_run_batches` 与 `this_run_batches_excluded` 留痕 + `window_lo/hi = 2026-10-26 / 2026-11-25`、`in_window=514`
- [x] 残差复核：扫描 **899**、判 **22**（**2.45%**）、采纳 **6** → 主批 68；`verdicts.jsonl` 逐条 **899 行**（分母坑复现：先写满 899 行才得 2.45%，只写命中行会得 100%）
- [x] 全文：74 篇串行 3 s/篇 → **72 L0/FULL + 2 L1/PARTIAL**（2611.29647 / 2611.30012 为 ar5iv 摘要落地页，手动改判并同步 `.txt` 头）；字符 4,581–312,858。**守卫仍未落地，见 O-12**
- [x] 前端重建 `verified: {papers:1206, notes:840, batches:79}`；11-25 卡 `表内=68`（44A/22B/2C）、backfill-1125 卡 `表内=6`（2A/4B），均非 0（`7dim-table.md` 保留 `arXiv` 列）；`BATCH_LABELS` 补 2 条中文标签
- [x] 前端冒烟 **PASS**：papersEqDisk / notesEqDisk / batchesEqDisk 全 true；5 标签渲染 4/2/2/3/1；排序 8 项单调性 + 隐藏开关（localStorage 落盘/复原）+ 弹层三组交互；`nCards=79`；lastThree 首卡 2026-11-25；`PAGE_ERRORS: none`
- [x] 总索引刷新：状态注记追加 11-25、速查入口换「最新一期 MOC-2026-11-25 / 上一期 11-24 / 笔记 840 篇」、批次表加 2 行（2026-11-25、backfill-1125）、页尾加 2 个明细段、页首换 1,206（1,300 → 1,334 行）；自检「新增 2 行 ↔ 新增 2 段」通过（历史遗留 2 处不匹配为 2026-10-07 缺行与 backfill-2603-2609 行标签异名，已白名单）
- [x] 交付前抽查 `title == id` / `len(title)<12`：新增 74 行 **0 命中**；新增档位 0 S / 46 A / 26 B / 2 C，与 gates/scored 一致
- [x] 渠道② 已实推并核验：本地 commit **`80207fa`** → 增量推送（**140** 变更 / 2,214 未变 / 删除 0）→ 远端 main **`9c94e831`** → deploy run **`45468795909` success（31 s）**；线上 **HTTP 200 / 6,533,825 bytes**、含 `const DATA`、LF 归一化 md5 **`f5a589aa…`** 与本地**逐字节相等**
- [x] 渠道① 不可用：ToolSearch 无 `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 根与 `/index.html` 均 **403 / 3,174 bytes** → 报告与 run_log 均写「渠道①不可用（累计第 **36** 批挂账）」，**未声称已发布**

**2026-11-24（上一批，留档）**

- [x] `python scripts/check_release.py` → **PASS**（G1 1132/768/77 ｜ G2 `gates_1124.json` 无缺、险过四字段齐 ｜ G3 本批授予S=False、backfill 记S=0、泄漏 0 ｜ R 残差 2.2%）；`--record` 已写入 `data/verdicts.jsonl`（共 4 批）
- [x] `python scripts/check_audit_guard.py` 无违规（**27 份**脚本：守卫 9 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1124.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前，并传入第三参数窗口下界 2026-11-20）
- [x] 对账 `audit_listing_1124.py` **7/7 分类 exit 0**：11-23 组 506 槽位 / 404 唯一；11-21、11-22 `declared=None / got=0`（周末 skipDays）；11-20 组复采逐分类 declared=got（605 槽位 / 508 唯一）；未入馆 471 篇摘要级 471/471 覆盖，命中 43 篇**全部**在上批处置集合 → 0 漏网
- [x] `data/gates_1124.json` 四字段齐全且布尔自洽（`today_max=4.27`、`heavy_day_raw=false`、`margin=-0.162`、`blockbuster=false`、`s_awarded=false`）+ `window_excludes_today/this_run_batches` 与 `this_run_batches_excluded` 留痕 + `window_lo/hi = 2026-10-25 / 2026-11-24`、`in_window=464`
- [x] 残差复核：扫描 **371**、判 **8**（**2.2%**）、采纳 **8** → 主批 41；`verdicts.jsonl` 逐条 **371 行**（首版仅 14 行致 rate 57.1% 的分母坑已写入 run_log 与报告 §5.3）
- [x] 前端重建 `verified: {papers:1132, notes:768, batches:77}`（5,808.8 KB）；11-24 卡 count=41（24A/17B）、backfill-1124 卡 count=9（7A/2B），两卡 `表内` 均非 0（`7dim-table.md` 保留 `arXiv` 列）
- [x] 前端冒烟 **PASS**：papersEqDisk / notesEqDisk / batchesEqDisk 全 true；5 标签渲染 4/2/2/3/1；7 档排序 + 隐藏开关（localStorage 落盘/复原）+ 弹层三组交互；nCards=77；lastThree 首卡 2026-11-24；PAGE_ERRORS none
- [x] 总索引刷新：状态注记追加 11-24、速查入口换「最新一期 MOC-2026-11-24 / 上一期 11-21」、批次表加 2 行（2026-11-24、backfill-1124）、页尾加 2 个明细段、页脚换 11-24（1,132 / 768 / 77）
- [x] 交付前抽查 `title == id` / `len(title)<12`：新增 50 行 **0 命中**；新增档位分布 0 S / 31 A / 19 B / 0 C，与 gates/scored 一致
- [x] 渠道② 已实推并核验：本地 commit **`f0774fa`** → 增量推送（101 变更 / 2119 未变 / 60.37 MB）→ 远端 main **`67868a4b`**（`pushedAt` 2026-11-23T18:59:25Z）→ deploy run **`45244161325` success**（18:59:54Z）；线上 **HTTP 200**、含 `const DATA`、md5 **`0705fad6…`** 与本地 LF 归一化版**逐字节相等**
- [x] 渠道① 不可用：ToolSearch 无 `workbuddy_sites_deploy` → 报告与 run_log 均写「渠道①不可用（累计第 **35** 批挂账）」，未声称已发布

**2026-11-23（上一批，留档）**

- [x] `python scripts/check_release.py` → **WARN / rc=0**（G1 1082/718/**75** PASS ｜ G2 `gates_1123.json` 无缺、四字段齐 PASS ｜ G3 本批授予S=False、泄漏 0 PASS ｜ R 残差「未执行」= 状态日无 `nonxr_1123`，如实登记未补造）
- [x] `python scripts/check_audit_guard.py` 无违规（**26 份**脚本：守卫 8 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1123.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前）
- [x] 对账 `audit_listing_1123.py` **7/7 分类 exit 0**、11-20 组逐分类 declared=got（605 槽位 / 508 唯一）；未入馆 471 篇摘要级 471/471 覆盖，命中 43 篇**全部**在上批处置集合 → 0 漏网
- [x] `data/gates_1123.json` 四字段齐全且布尔自洽（`today_max=null`、`heavy_day_raw=false`、`margin=null`、`blockbuster=false`、`s_awarded=false`）+ `window_excludes_*` 三项留痕
- [x] 残差复核：状态日不适用（无新增 nonxr），未生成 `residual_1123.json`；历史 rate 2.8% → 1.6% 连续低位
- [x] 前端重建 `verified: {papers:1082, notes:718, batches:75}`；11-23 卡片 count=0 + **refPapers=39**；两个 `<script>` 块 `node --check` 通过
- [x] 前端冒烟 PASS（磁盘不变量 + 5 标签渲染 + 7 档排序 / 隐藏开关 / 弹层三组交互，nCards=75，lastThree 首卡 2026-11-23，零页面异常）；**修正冒烟脚本冷启动竞态**（固定 sleep 2500ms → 就绪轮询 ≤30s，不改断言口径）
- [x] 总索引刷新：状态注记追加 11-23、速查入口换「最新运行状态=状态报告 2026-11-23」、批次表加 1 行、页脚换 11-23（库内 1,082 / 笔记 718 / daily 75）
- [x] 交付前抽查 `title == id` / `len(title)<12`：0 命中（未改 registry，无备份需要）
- [x] 本文件 §1/§4/§5 已按事实更新（O-1 → 34 批；§4 增 11-23 状态日 WARN 说明）
- [x] 渠道② 已实推并核验：本地 commit **`fcebc54`** → 增量推送 **23 blob** → 远端 main **`9be55d2c`**（`pushedAt` 2026-11-22T18:40:36Z）→ deploy run **`45056432539` success**；线上 **5,643,592 bytes**，Range 5×1MB 重组后与本地 LF 归一化版 **md5 `36ed272a…` 完全一致（byte-equal=True）**，DATA 1082/718/75、11-23 卡片 count=0 / refPapers=39 与本地逐项一致
- [x] 渠道① 不可用：ToolSearch 无 `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 根与子路径均 **403 / 3,174 bytes** → 报告与 run_log 均写「渠道①不可用（累计第 **34** 批挂账）」，未声称已发布

**2026-11-22（上一批，留档）**

- [x] `python scripts/check_release.py` → **WARN / rc=0**（G1 1082/718/**74** PASS ｜ G2 `gates_1122.json` 无缺、险过四字段齐 PASS ｜ G3 本批授予S=False、泄漏 0 PASS ｜ R 残差「未执行」= 状态日无 `nonxr_1122`，如实登记未补造）
- [x] `python scripts/check_audit_guard.py` 无违规（**25 份**脚本：守卫 7 / 基线豁免 18 / 违规 0；本日新增 `audit_listing_1122.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前）
- [x] 对账 `audit_listing_1122.py` **7/7 分类 exit 0**、11-20 组逐分类 declared=got（605 槽位 / 508 唯一）；未入馆 471 篇摘要级 471/471 覆盖，命中 43 篇**全部**在上批处置集合 → 0 漏网
- [x] `data/gates_1122.json` 四字段齐全且布尔自洽（`today_max=null`、`heavy_day_raw=false`、`margin=null`、`blockbuster=false`、`s_awarded=false`）+ `window_excludes_*` 三项留痕
- [x] 残差复核：状态日不适用（无新增 nonxr），未生成 `residual_1122.json`；历史 rate 2.8% → 1.6% 连续低位
- [x] 前端重建 `verified: {papers:1082, notes:718, batches:74}`；11-22 卡片 count=0 + **refPapers=39**；两个 `<script>` 块 `node --check` 通过
- [x] 前端冒烟 PASS（磁盘不变量 + 4 标签渲染 + 7 档排序 / 隐藏开关 / 弹层三组交互，nCards=74，lastThree 首卡 2026-11-22，零页面异常）
- [x] 总索引刷新：状态注记追加 11-22、速查入口换「最新运行状态=状态报告 2026-11-22」、批次表加 1 行、头部批次清单追加、页脚换 11-22（库内 1,082 / 笔记 718 / MOC 61）
- [x] 交付前抽查 `title == id` / `len(title)<12`：0 命中（未改 registry，无备份需要）
- [x] 本文件 §1/§4/§5 已按事实更新（O-1 → 33 批；§4 增 11-22 状态日 WARN 说明）
- [x] 渠道② 已实推并核验：本地 commit `13528da` → 远端 main **`17b296a1`**（增量 20 文件）→ deploy run `44936806929` 首次失败（`Fetching artifact metadata failed`，github#16/#17 已知间歇故障）→ **重跑 success**；线上 **HTTP 200 / 5,628,313 bytes**，Range 5×1MB 重组后与本地 LF 归一化版 **md5 `05eacac8…` 完全一致（byte-equal=True）**，线上 DATA 1082/718/74 与 11-22 卡片逐项一致
- [x] 渠道① 不可用：ToolsSearch 无 `workbuddy_sites_deploy`，`xr-paper-hub.app.workbuddy.host` 根与子路径均 **403 / 3,174 bytes** → 报告与 run_log 均写「渠道①不可用（累计第 **33** 批挂账）」，未声称已发布

**2026-11-21（上一批，留档）**

- [x] `python scripts/check_release.py` 全 PASS（G1 1082/718/73 ｜ G2 `gates_1121.json` 无缺、险过四字段齐 ｜ G3 本批授予S=False、泄漏 0 ｜ R 残差 1.6%）
- [x] `python scripts/check_release.py --record` 已把本批判决写入 `data/verdicts.jsonl`（`2026-11-21` PASS，residual_rate 0.0162）
- [x] `data/residual_1121.json` 已生成（431 扫描 / 7 判 / 1.6%），报告含「残差复核」一行（6 处）
- [x] 前端重建 `verified: {papers:1082, notes:718, batches:73}`；冒烟 PASS（nCards=73）
- [x] 渠道② commit `82a2222` → main `4fd76fe8` → deploy `44798357045` success；渠道① 32 批挂账
