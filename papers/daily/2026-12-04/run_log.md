# 运行日志 · 2026-12-04

## 时间线

- 02:30 启动；磁盘自检 C: 10 GB / D: 188 GB 可用（C 盘余量 >10 GB 门槛）。
- 02:31 listing 对账 `scripts/audit_listing_1204.py`（7 分类 show=500，窗口下界 2026-12-03）：**7/7 分类最新公告日 = 2026-12-03**，12-04 组 `declared=None/got=0`（未释放）；12-03 组 687 槽位 / 551 篇唯一，`declared=got` 全部对上；12-02 组复采 895 槽位亦 `declared=got` → **无漏跑公告日**。cs.CV / cs.AI 的 12-02 组单页不足，按 `skip=500` 补页合并（123 / 98 条）。
- 02:33 RSS `--no-filter` 7 分类：**WROTE=859 OK_CATS=7/7**，条目 `published` 全为 2026-12-03；listing 551 篇 100% 被 RSS 覆盖（缺收 0、摘要覆盖 551/551 = 1.0000）→ 免 API `id_list`；API 双主机仅做 availability 探针（均 200）。
- 02:34 甄别 `scripts/triage_1204.py`：候选 103 → 收录 46 / 非 XR 57 / 库内既有 cross 再公告 1 篇（2611.38361，已剔除）。
- 02:35 定稿池 `xr_final_1204.json`（46 篇，赛道逐篇指定）+ 残差复核 dump 447 条 / 3 批逐条通读 → verdicts 447 行 → 疑似漏检 18（4.03%）、采纳 10。
- 02:36–02:49 全文抓取：主批 46 篇串行 3 s/篇；残差 10 篇 + backfill 6 篇分批补抓（共 62 篇，1 篇 PARTIAL）。
- 02:50–03:10 8 组 digest 并行解读（g1–g7 覆盖主批，g8 覆盖补入的 Splagent，bf 覆盖 backfill 6 篇）。
- 03:11 主会话按标准权重重算（子代理分不直接采信），校准 3 处：2612.03965 IMP 5→4；2612.04156 TRL 4→3（SimSure-100K 仅声明将发布）；2612.04142 TRL 4→3（代码未发布）。
- 03:13 三关：门① 0.238 / 门② 5 赛道（未回补）/ 门③ 4.30 vs 4.500（margin -0.200，blockbuster=False）→ 无 S。
- 03:14 上一公告组（12-02，749 篇唯一）交叉核验：未入馆 674 篇，摘要覆盖 **1.0000**（摘要取自 12-03 RSS 全量 859 条，非今日文件），摘要/标题级命中全部落在上批处置集合 → **0 漏网**（`data/missed_xr_1204.json` 为空）。

## 甄别剔除（57 篇）

- 机器人操作·人形运动：23 篇
- 通用大模型·Agent：12 篇
- 自动驾驶·遥感：9 篇
- 医学影像：5 篇
- 无线信道建模：4 篇
- 其他非沉浸式3D：2 篇
- 二维视觉·文档：2 篇
- 归因由关键词机械打标（`data/rejected_1204_labeled.json`），供趋势观察，不代替逐篇人工判断。

## 数据修补

- 无 registry 修补。交付前 `title == id` / `len(title) < 12` 抽查 0 命中。
- 补入 2612.03734（Splagent）：初筛误判为非 XR，复核摘要后确认属「3DGS 引导的物体级室内重建」，补抓全文（L0/FULL 104,622 字符）后按 重建与SLAM 入池；主批 45→46。

## 降级与失败

- 1 篇 PARTIAL：2612.02982。`arxiv.org/html/2612.02982v1` 经 curl 复核 404，ar5iv 仅返 4,637 字符摘要落地页（无 Introduction/Method 节），已显式声明并按摘要级评估，TEC/EXP 记 2。
- 无 RSS 分类失败；无 429；无 API 406/502；全文抓取零重试失败。
- 残差采纳 10 篇与主批同批评分，但 `recall=RESIDUAL_ADOPT` 单独留痕，便于按周统计采纳率。

## 产物与索引同步

- 7 维表（主批 56 / backfill 6）、`scored.md`、本日志、原子笔记 **58** 篇（62 篇减 4 篇 C 级）、当日 MOC 与 backfill MOC 全部落盘。
- registry 幂等追加 **62** 条（1,564 → **1,626**），追加前备份 `papers/library/registry.jsonl.bak-20261204`；`write_deliverables` 输出 `COUNT registry=1626 notes=1218 daily=94`。
- **补齐 12-03 批次遗漏的索引同步**：`MOC-总索引.md` 的「批次索引（全量）」缺 12-03 / backfill-1203 两行、速查入口仍指向 12-02、文献库计数仍写 1,564、状态注记缺 12-03 段 —— 本次一并补齐（12-03 状态注记标注「于 2026-12-04 批次补记」，不冒充当日写入）。
- 索引校验：批次表 **89 行**（其中 **24 行为状态日 0 新稿**，按惯例无明细段）对应明细段 **67 个**；差额 2 来自历史遗留（`backfill-2603-2609` 行在表中标为 `2026-10-09 (backfill)`；`2026-10-07` 有明细段无独立行）——**本批 2 行 2 段一一对应**，MOC 文件链接 0 缺失。
- 前端 `build_frontend.py`：`BATCH_LABELS` 新增 `2026-12-04` / `backfill-1204` 中文标签；内建后置校验 `verified: {papers: 1626, notes: 1218, batches: 94}` 与磁盘一致（未绕过 FATAL 分支）。
- 校验链：`node --check` 抽 2 个 script 块 **均通过**；`smoke_hub.mjs` CDP 冒烟 **PASS**（lastThree = 12-04/12-03/12-02，7 档排序单调、隐藏与弹层恢复正常、`PAGE_ERRORS: none`）；`check_release.py` G1/G2/G3 **全 PASS**（`verdicts.jsonl` 累计 16 批）。

## 发布渠道

- **渠道①**（`workbuddy_sites_deploy`）：本会话 ToolSearch **无** 该工具；`xr-paper-hub.app.workbuddy.host` 根与 `/index.html` 均 **403 / 3,174 bytes** → **渠道①不可用（累计第 45 批挂账）**，未声称已发布。
- **渠道②**（GitHub Pages）：`git add -A` + commit **`85c4998`**（112 个文件变更）→ `scripts/push_to_github.py --incremental`（**严禁 git push 直推**）→ 增量 **112 blob**（未变 3,025 / 删除 0）→ 远端 main **`d011d388`**。**push 事件正常生成** workflow run **`47180963692`**（O-14 未复现），`gh run watch` 全步骤 success（含 `Wait for artifact visibility`，O-13 的 sleep 补丁生效）。线上核验：`check_pages_1130.py` → **byte-equal(LF)=True**、md5 `997758f2e23629f5981384d2dbc98b9c` 双端一致、`live DATA 1626/1218/94`。


