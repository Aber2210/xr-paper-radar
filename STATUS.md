# STATUS.md — 运行状态与未完成事项

> **每轮更新规则（写死，勿删）**
> 1. 每次每日运行或整改批次结束后更新本文件：顶部时间、§1 增删、§4 判决状态、§5 自检结果。
> 2. 只在**事实变化**时改动；不要为了"看起来在维护"而刷新时间戳。
> 3. 每条必须四要素：现象 / 影响 / 当前处置 / 触发条件或责任。
> 4. 关闭的事项从 §1 移入 §2，保留编号，不删除（可追溯）。

- **最后更新**：2026-12-08（**真实运行 · 处理 2026-12-07 周一公告批次 · 入馆 58 篇 · 0 S**：12-05（周六）/ 12-06（周日）为 arXiv `skipDays` 周末节律（`declared=None / got=0`），周末提交积压至 12-07 08:00 北京时间释放 → **合并组 561 槽位 / 470 篇唯一**（7/7 分类 `declared=got`），12-08 组 02:30 未释放（时刻未到）；RSS `--no-filter` **689 条**（`new` 333 / `cross` 137 / `replace` 219）全 `published=2026-12-07`，listing 470 篇 **覆盖率 1.0000** → 免 `id_list`；KW 47 + 标题级补扫 26 = 73 → 人工剔非 XR **33** + 全文后剔 1（`2612.06910` 车辆轨迹误命中）→ **39 篇**；残差复核扫描 `nonxr` **397 条** → 疑似 **19 篇（4.8%）** → 采纳 **19**（世界模型 8 / 化身 3 / 重建 3 / 内容 2 / 渲染 2 / 神经渲染 1）→ **入馆 58 篇（A39 / B16 / C3，S 0；`new` 49 / `cross` 9）**；全文 **57 × L0/FULL + 1 × L1/PARTIAL**（`2612.07166` 综述仅 5,589 字符），串行 3s、0 限流、0 OUTDATED，manifest **78 条**（**未复现 O-15 覆盖**）；三关 **门① 0.357**（`2612.07225` vs `arXiv:2609.33330`）/ **门② 6 赛道**（未回补）/ **门③ 4.39 vs 4.493**（[2026-11-08, 2026-12-08)、**869 条入窗**、剔除本批 `2026-12-08`）→ margin **−0.103**、`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日不授 S**，**5 篇达 4.20 线**（4.39 / 4.32 / 4.30 / 4.27 / 4.22）记 **A†**；`check_release` **PASS**（G1/G2/G3 + R 4.8%，自动记账 → **20 批**））
- **上一轮记录（2026-12-07）**：**状态日 · 12-07 周一公告组尚未释放 · 0 新稿**：12-05 / 12-06 为 arXiv `skipDays` 周末节律，12-07 组公告时刻 00:00 UTC = **08:00 北京时间**，晚于本次 02:30 运行 5.5 小时——属**时刻未到**，与「工作日跳空」（10-29 / 11-12 / 11-27）性质不同；listing 7/7 分类最新公告日仍为 **2026-12-04**、`NEW_DAYS=[12-05,12-06,12-07]` 三日 `declared=None / got=0`，缓存穿透 `recent?cb=1207a`（CV/RO/AI）+ `pastweek` 7/7 + 跨学科 math.AP / cs.CL / physics.optics 均 12-04；API **双主机均 200**、前沿 2026-12-03、`submittedDate` 12-05/06/07 逐日 **0 篇**；RSS **七分类全空源**（`WROTE=0 OK_CATS=7/7`，无陈旧 feed）；`arxiv.org/abs` 抽检 **3/3 200 且含 Abstract**；12-04 组复采 **762 槽位（逐分类 declared=got）/ 608 唯一**，未入馆 **540 = 608 − 68**、摘要覆盖 **540/540 = 1.0000**、命中 **42 篇全部落在 12-05 处置集合 → 0 漏网、无 backfill**；门③ 现算 **4.493**（[2026-11-07, 2026-12-07)、**892 条入窗**、无追加批；出窗 2611.06817 4.57 / 入窗 2612.00969 4.43 → 4.507 降 0.014）；`check_release` **N/A**（G1/G2/G3 PASS、R 不适用，自动记账 → 19 批））
- **当前库况**：registry **1758** / notes **1342** / daily **99** ｜ 最新真实批次 **2026-12-08**（58 篇 = 39 新 + 19 残差采纳，A39/B16/C3，门③ margin −0.103、blockbuster=false，5 篇达线记 A†）｜ 12-08 卡 count=58（Top10 标记 10）｜ 门③ 现算基线 **4.493**（窗口 [2026-11-08, 2026-12-08)、**869 条**入窗；窗口内 4.57×3（2611.11169 / 2611.32198 / 2611.36099）、4.50×3（2603.01178 / 2610.27690 / 2612.05911）、4.43×4（2611.21143 / 2611.26625 / 2611.31822 / 2612.00969））｜ **待处理窗口 = 2026-12-09（周三）02:30 处理 12-08 公告组**（12-08 组 08:00 北京时间释放，含周二提交 + 可能的周一余量）
- **回滚点**：`v1.0-20261118`（本地 + 远端）

## 1. 未完成事项（Open）

| ID | 现象 | 影响 | 当前处置 | 触发条件 / 责任 |
|---|---|---|---|---|
| O-1 | 渠道① `xr-paper-hub.app.workbuddy.host` 返回 403（3174 bytes） | 双渠道变单渠道 | 不修；报告如实写「渠道①不可用（第 N 批挂账）」，禁止声称已发布 | 托管侧重签后可恢复；累计 **49 批**（2026-10-21 ~ 12-08，按每日运行计含状态日；12-08 ToolSearch 仍无 `workbuddy_sites_deploy`） |
| O-2 | registry 内 65 行赛道非规范（63 行「—（非 XR）」+ `具身交互` 1 + `空间计算` 1） | 统计口径轻微失真 | **WONTFIX**：前端有 `#8a93a8` 兜底配色，改数据需动 65 行并重建前端 | 若将来做赛道重分类时一并处理 |
| O-4 | `audit_gap_listing.py` 未并入「目标组 >500 条补页」逻辑 | 极端大日组可能少采 | **WONTFIX**（随 R-03 抽库一并放弃）；每日实例以 `audit_listing_1117.py` 为模板，含补采 | 若某日目标组 >500 且 declared≠got 时报错（守卫会 exit 2） |
| O-5 | `send_automation_result` 在部分会话不可见 | 收尾汇报可能失败 | 观察项：不可见时改用 present_files + 报告正文 | 连续 2 次不可见则改指令 |
| O-7 | 11-18 / 11-19 两批未做残差复核（脚本 11-19 才上线） | 历史漏检未知 | 不回补；从 11-20 批起记录 rate | — |
| O-8 | golden 仅 25/100 kw-missed + 20/20 accepted 有人工标签 | 精确率/召回基于小样本（n=40） | 已记 CI；如需收窄 ±2pp 需再标约 400 条 | 用户决定是否扩大标注 |
| O-9 | 历史 `data/gates_*.json`（≤1117）缺 `window_excludes_*` 留痕字段 | 事后无法自证当时口径 | **grandfather 不回算**（与门③ 历史值政策一致） | 仅新批必须齐四字段 |
| O-10 | `update_moc_<MMDD>.py` 等一次性锚点脚本，重跑即 `ANCHOR NOT FOUND` | 无法幂等重跑 | 已知限制，不修；重跑前用 `git show <批次前commit>` 还原 MOC | 需要重跑时按此办法 |
| O-11 | Jev API 返回 **451**（法律原因不可用）；AnyJev 需本地 LLM，本机无 GPU | 决策模型路线受阻 | 搁置；已用现有模型做盲评基线（7/7 精确） | 若区域放开或有 GPU 再评估 |
| O-13 | `deploy-pages.yml` 的 **artifact 可见性竞态**：`Upload artifact` 已 finalize（Artifact ID `15412292649`、5,181,611 bytes），`deploy-pages` 在 **0.4 s 后**查询却 `Found 0 artifact(s)` 并**直接失败**——12-01 连续 3 次复现（run `46491265308` / `46492100269` / `46492258143`），事后查 `actions/runs/<id>/artifacts` 产物已在；且 **`gh run rerun --failed` 会再上传一份同名产物** → `Multiple artifacts named "github-pages" ... count is 2`，比原故障更难恢复 | push / schedule 重部署会随机空跑（内容、权限均无关，纯时序） | **已处置**：workflow 在 Upload 与 Deploy 之间加 `sleep 10`（远端 `b95530c0`），push 触发 run `46492480989` **一次 success**；**遇 `No artifacts` 不要 rerun**，改用 `gh workflow run deploy-pages.yml --ref main` 起全新 run（同 SHA、尝试号 1） | `schedule` 触发（每日 22:00 UTC）待实测确认；若仍失败再评估把 artifact 名带 `run_attempt` 后缀 |
| O-14 | **Git Data API 推送后 push 事件未生成 workflow run**：12-03 批 `push_to_github.py --incremental` 成功（远端 main `0b74947b`、`pushedAt=19:01:10Z`、`gh api .../git/ref/heads/main` 同 sha），但 `gh api /actions/runs` 无对应 `head_sha` 的 run（前后各批 push 均有 run），改用 `gh workflow run` 后一次 success | 若长期静默，线上会停留在上一版而不报错——「推了但没部署」属静默失败 | **已处置**：每批推送后必须核 `gh run list`/`actions/runs?head_sha`；无 run 则 `gh workflow run deploy-pages.yml --ref main` 兜底，再核线上 md5 | 若连续 2 批复现，把兜底触发写进 `push_to_github.py` 尾部（现为人工步骤） |
| O-15 | **`fetch_fulltext.py` 的 `data/fulltext/_manifest.json` 被「整体覆盖」而非追加**：分批抓取（主批 → 残差+backfill）后 manifest 只剩最后一批条目（12-05 实测 19 条，应为 74），使主批 55 篇 `evidence/level/chars` 在 scoring 阶段为空 | 7 维表「证据」列空白、笔记写「0 字符」、`FULL/PARTIAL` 计数偏小；**不修则每批分批抓取都会复发** | **本批手工回填**（`scripts/fix_evidence_1205.py`，从 `.txt` 头 `# LEVEL/# EVIDENCE` 回填 scored 55 行 + registry 55 行，删除并重生 69 篇笔记）；**待改脚本**：manifest 写入改为「读入 → update → 写回」，并在抓取结束断言 `len(manifest) == 本篇数`（**2026-12-08 复核：抓前 19 → 抓后 78 条、本批 59 篇全在 → 未复现覆盖；但脚本仍未改，属侥幸非已修，O-15 保持 Open**） | 下一批起：抓完立即核对 `len(_manifest.json)` 是否等于篇数，不等号先修再进评分 |
| O-16 | **总索引「五处」维护无自动校验**：12-05 批漏写批次表行、且「最后更新」行自 11-30 起**连续 5 批**未改，无人报错（12-06 批发现并补齐，见 C-18） | 批次表与页脚口径失真，事后难以按批次回溯；「最后更新」失真会误导读者以为台账停更 | **已局部修补**（C-18）+ 本批起收尾固定五项：文献库行 / 最后更新行 / 速查入口 / 批次表行 / 状态注记；`update_moc_*.py` 的内联自检已跑「批次表行数 vs 明细段数 vs 状态日占位行」三项计数，但**未纳入 check_release** | 若下一批再出现「批次表行缺失」或「最后更新滞后 >1 批」，把该三项计数升级为 `check_release` 的 G5 硬门（当前为 WARN 级人工步骤） |

## 2. 已关闭（保留编号，不删）

| ID | 项 | 关闭依据 | 日期 |
|---|---|---|---|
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
| C-13 | `MOC-总索引.md` 11-20 明细段缺失（批次表有行、正文无 `### 2026-11-20 新增` 段） | 总索引无法按批次查到该批 Top10 | 11-21 运行补齐该段（10 行 Top10 表 + 门③ 留痕 + 一行「本节为 11-20 运行遗漏、于 11-21 补齐」标注）；后续批次收尾增加「总索引明细段数 = 批次表行数」自检 | 已修；若再出现同类缺段，按此段标注补写 |
| C-18 | **12-05 批总索引两处缺漏**：① 批次表缺 `| 2026-12-05 |` 行（明细段 `### 2026-12-05 新增` 与状态注记都写了）；② 「最后更新」行自 **11-30** 起连续 5 批（12-01~12-05）未更新，仍指向 11-30 状态日 | ① 导致「批次表行数 == 明细段数」自检不通过、按批次回溯缺行；② 页脚口径永远停在 5 天前 | **12-06 批一并补齐**：补写 12-05 行（标注「本行为 12-06 批次补记」）、更新「最后更新」为 12-06，并保留 `.bak-20261206` 备份；台账现「批次表 61 行 / 明细段 47 段 / 状态日占位 19 行」，差额 4 段为 09-21/09-23/10-07/10-09 早期无表行批次（历史常态，不回补） | 见 O-16（若再复发则升级为 check_release G5） |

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
- **最近一批**：`2026-12-08` 判 **PASS**（G1 **1758/1342/99** 三计数一致（DATA 同值）；G2 `gates_1208.json` 无缺、险过四字段齐（`heavy_day_raw=false` / `margin=−0.103` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-08]`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 **4.8%（19/397）** OK；G4 冒烟 `SMOKE: PASS`（三计数等于磁盘、99 卡、`lastThree` 含 12-08、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`））。记账已写入 `data/verdicts.jsonl`（共 **20 批**）。**口径修正（本批新增）**：`gates_1208.json` 首版把库内 Top10 明细写成 `lib_top10`，与 `check_release` 期望的 `top10_lib` 不一致 → 首判 **WARN**；按别名统一回 `top10_lib` 后重判 **PASS**（下游无消费方受影响的核查已完成，`build_scored_1208.py` 同步改字段名）。**读数提示**：`today_max=4.39` 低于基线 **4.493**（margin **−0.103**）→ `blockbuster=false` → **不授 S**；**5 篇达 4.20 线**（4.39 触觉 / 4.32 注视意图 / 4.30 相机漂移 / 4.27 3D 记忆 / 4.22 4D 手部）全部记 **A†**——是 11-27 之后「达线篇数最多、margin 仍为负」的一批，结构上「腰更宽、顶更薄」（A 39/58 = 67.2%、B 16、C 3，≥4.00 仅 10 篇）。**险过计时**：门③ 已三次险过（11-18 +0.027 / 11-21 +0.007 / 12-05 +0.000）吃掉 3 个潜在 S，本批直接 −0.103；规则复审触发条件仍是「事后被判定为重磅却记 A」，**本批无此实例**，故不改 margin 阈值。**残差复核价值（本批最强证据）**：Top10 中 **5 席**（#3 Re-Aim 4.30 / #4 Ithaca 4.27 / #7 RIM-Hash 4.07 / #9 GeoStitch 4.07 / #10 Onto 4.05）由残差清单捞回；连续第 2 批「world model / 3D memory / revisiting」措辞构成关键词盲区 → **建议把这三条补进关键词表**，否则每日仍需人工通读约 400 条兜底。**0 处 OVERRIDE**（七维打分全采信，总分由脚本重算）。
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
