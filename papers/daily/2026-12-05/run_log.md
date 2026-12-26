# 运行日志 · 2026-12-05

## 时间线

- 02:30 启动；磁盘自检 C: 11.1 GB / D: 204.0 GB 可用（C 盘余量 >10 GB 门槛，TEMP/TMP 指向 D:\Agent\.tmp）。
- 02:31 listing 对账 `scripts/audit_listing_1205.py`（7 分类 show=500，窗口下界 2026-12-04）：**7/7 分类最新公告日 = 2026-12-04**，12-05 组 `declared=None/got=0`（未释放）；12-04 组 762 槽位 / 608 篇唯一，`declared=got` 全部对上；12-03 组复采 687 槽位 / 551 篇唯一，`declared=got` 亦全部对上 → **无漏跑公告日**（11-27 组已由 12-01 合并组覆盖，12-01/12-02/12-03 三组分别由 12-02/12-03/12-04 批处理）。cs.CV / cs.AI 的 12-03 组单页不足，按 `skip=500` 补页合并（83 / 28 条）。
- 02:33 RSS `--no-filter` 7 分类：**WROTE=865 OK_CATS=7/7**，条目 `published` 全为 2026-12-04；与上一批 RSS（859 条）做 base_id 比对 `cur_only=842`（非陈旧 feed）；listing 608 篇 100% 被 RSS 覆盖（缺收 0、摘要覆盖 608/608 = 1.0000）→ 免 API `id_list`；API 双主机仅做 availability 探针（均 200）。
- 02:34 甄别 `scripts/triage_1205.py`：KW 68 + 标题级扩展词 29 = 候选 97 → 逐篇核摘要剔 42 → XR 55；库内既有 cross 再公告 0 篇。
- 02:35 定稿池 `xr_final_1205.json`（55 篇，赛道逐篇指定）+ 残差复核 dump 511 条 / 3 批逐条通读 → verdicts 511 行 → 疑似漏检 26（5.09%）、采纳 13。
- 02:36–02:42 全文抓取：主批 55 篇串行 3 s/篇（54 L0 + 1 L1，后者为摘要落地页，人工改判 PARTIAL）；残差 13 篇 + backfill 6 篇分批补抓（17 L0 + 2 L1，其中 1 篇同判 PARTIAL）。共 74 篇：**72 篇 FULL + 2 篇 PARTIAL**。
- 02:50–03:05 **9 组** digest 并行解读（g1–g7 覆盖主批 55 篇，g8 覆盖残差采纳 13 篇，bf 覆盖 backfill 6 篇）。
- 03:06 主会话按标准权重重算（子代理自报分值不直接采信），并抽检 8 处关键数字（8.68 cm ATE / 0.5001 双向误差 / 0.724 AR / LPIPS .191→.165 / +7.20 dB / 16.46 dB / 22.04 dB / 2.05 测地误差） 均可在全文检索到；**本批无 OVERRIDE（0 处上下调）**，铁律性 TRL 口径已由子代理执行（2612.04759 / 2612.04777 / 2612.04715 等仅「将开源」→ TRL 3）。
- 03:07 三关：门① 0.273 / 门② 6 赛道（未回补）/ 门③ 4.50 vs 4.500（margin +0.000，heavy_day_raw=True，blockbuster=False）→ **无 S**（见 §降级与失败末条的口径说明）。
- 03:08 上一公告组（12-03，551 篇唯一）交叉核验：未入馆 494 篇，摘要覆盖 **1.0000**（摘要取自 12-04 / 12-05 / 12-03 三份 RSS 全量，非仅今日文件），摘要/标题级命中 57 篇全部落在上批处置集合（`xr_pool_1204 ∪ nonxr_1204 ∪ rejected_1204 ∪ old_replace_1204 ∪ scored_1204`）→ **0 漏网**（`data/missed_xr_1205.json` 的 `leak` 为空）。

## 甄别剔除（42 篇）

- 机器人操作·人形运动：15 篇
- 视觉基础任务：8 篇
- 医学影像：5 篇
- 自动驾驶·遥感：5 篇
- 通用大模型·Agent：4 篇
- 其他非沉浸式：4 篇
- 内容创作2D：1 篇
- 归因由关键词机械打标（`data/rejected_1205_labeled.json`），供趋势观察，不代替逐篇人工判断。

## 数据修补

- 无 registry 修补（本批未发现 `title == id` / 过短标题；交付前抽查 0 命中）。
- 2612.04761 与 2612.04994 的 manifest 由 `L1/FULL` 人工改判为 `L1/PARTIAL`：`arxiv.org/html/<id>v1` 经 curl 复核 **404**，ar5iv 返回值为摘要落地页（5,251 / 5,763 字符，首屏即 `Skip to main content`、无 Introduction/Method 正文）。脚本的字符数阈值（>4,000 即 FULL）兜不住，仍属 O-12 类边界，已在 `.txt` 头加 `# NOTE` 并显式声明按摘要级评估。

## 降级与失败

- 2 篇 PARTIAL：2612.04994、2612.04761（TEC/EXP 各记 2，总分 2.47 / 2.62 → C 级仅入馆）。
- 无 RSS 分类失败；无 429；无 API 406/502；全文抓取零重试失败。
- 残差采纳 13 篇与主批同批评分，但 `recall=RESIDUAL_ADOPT` 单独留痕，便于按周统计采纳率。
- **档位边界留痕（本批特殊）**：`today_max=4.50` 与库内基线 `4.500` **恰好持平** → `heavy_day_raw=True`、`margin=0.000 < 0.05` → `blockbuster=False` → 授 0 个 S，4.50（2612.05911 SLAM3R-V2）记 A 并在表内标「达 S 线」。这与 11-18（margin +0.027）、11-21（+0.007）同属「险过」条款，不得宣称为重磅工作。

## 发布与交付

- **9a 前端**：`scripts/build_frontend.py` → `verified: {papers: 1700, notes: 1287, batches: 96}`，
  与磁盘三计数（registry 行 / notes .md / daily 目录）完全一致；输出 `web/xr-paper-hub.html` 10,146.6 KB；
  本批两个新区块已补中文标签（`2026-12-05` / `backfill-1205`），首轮构建因缺标签显示为裸日期，补后重建。
- **发布前校验**：`scripts/check_release.py` **PASS** —— G1 计数 1700/1287/96 与 DATA 一致；
  G2 `gates_1205.json` 险过四字段（today_max / base / margin / blockbuster）齐备；
  G3 本批授予 S = False、backfill 记 S = 0、泄漏 S = 0；R 残差扫描 511 / 疑似 26（5.1%）。
  判决已记账 → `data/verdicts.jsonl`（共 17 批）。
- **冒烟**：`scripts/smoke_hub.mjs` **PASS** —— hasData / papersEqDisk / notesEqDisk / batchesEqDisk /
  lastThreePresent / allTitled / tabsRender / noPageErrors / uiSorts / uiHide / uiPop 全 true，页面零报错；
  bodyLen 20,852,937。
- **渠道②（GitHub Pages）✅ 已实推并核验**：批次 commit `6602bb2` →
  `scripts/push_to_github.py --incremental`（变更/新增 **129**、删除 0、未变 3,131，远端 3,137 个文件）
  → main **`bce4c85a`**；`deploy-pages.yml` 运行 **`47406123935`** **success**（headSha = bce4c85a）；
  线上 `https://aber2210.github.io/xr-paper-radar/` **HTTP 200 / 10,389,341 bytes**、含 `const DATA`，
  按换行归一（本地 CRLF 730 行 / 线上 LF）后与本地产物 **byte-equal**（md5 `12391245b73af6a6be51b475ba75cdd8`）。
- **渠道①（WorkBuddy 站点）不可用**：本会话 ToolSearch **无** `workbuddy_sites_deploy`；
  `xr-paper-hub.app.workbuddy.host` 根与 `/index.html` 均 **403 / 3,174 bytes** →
  记「**渠道①不可用（累计第 46 批挂账）**」，**未声称已发布**
  （口径 = 按每日运行计含状态日，与 `STATUS.md` O-1 一致；12-01 起连续 42 / 43 / 44 / 45 → 本批 46）。
- **交付物**：`reports/XR-Daily-Report-2026-12-05.md`（80 KB，Top10 精读 10 章 + 全量 7 维表 + 覆盖校验 + 附录）、
  `reports/XR-Backfill-Report-backfill-1205.md`、`papers/daily/2026-12-05/{7dim-table,scored,run_log}.md`、
  `papers/daily/backfill-1205/7dim-table.md`、`papers/MOC/MOC-2026-12-05.md`、`papers/MOC/MOC-backfill-1205.md`、
  69 篇原子笔记（74 − 5 C）。
- **本批两次数据修补（留痕）**：① `_manifest.json` 被抓取脚本整体覆盖导致主批 55 篇 `evidence/level/chars` 为空，
  已由 `scripts/fix_evidence_1205.py` 从 `.txt` 头注释回填（scored 55 行 + registry 55 行）；
  ② backfill 的「首发日」原按 RSS `published` 取，实为 replacement 公告日，已改为按 arXiv id 前缀推首发月份。
  两次修补均为「把既成事实写对」，**不改变任何分数与档位**。
- **文档回填二次推送**：commit 加上 run_log / 报告 §6.4 / `STATUS.md` §1§4§5 / 自动化记忆的收尾改动 → 增量 **6 blob**（未变 3,256）→ main **67448a32**；deploy **47407018179** **success**；`web/` 未变，线上仍 **200 / 10,389,341 bytes**、md5 **12391245…** 与首次一致（**二次推送不改页面字节属正常**，判据是线上与本地 LF 归一后相等）。
