# 运行日志 · 2026-12-15（12-14 周一合并公告批次）

## 1. 对账（先于拉取）
- `scripts/audit_listing_1215.py`（`PREV_DAY=2026-12-11`、`NEW_DAYS=[12-12, 12-13, 12-14, 12-15]`，7 分类 `show=500` + `declared≠got` 自动补页）：7/7 分类 exit 0，最新公告日**全部为 2026-12-14**。
- 12-14 合并公告组（周末 12-12/12-13 `skipDays` 积压 + 周一提交合并释放）**593 槽位 / 490 篇唯一**：cs.CV 167 / cs.GR 5 / cs.HC 41 / cs.MM 4 / cs.RO 90 / cs.AI 268 / eess.IV 18，逐分类 `declared=got`（cs.AI 补 1 页 merged 28 为上一组复核）。
- 12-12 / 12-13 / 12-15 三日组 `declared=None / got=0`（周末 skipDays；12-15 组 02:30 早于 08:00 北京时间公告时刻「尚未释放」）。
- 上一公告组（12-11）复核：`scripts/check_prev1211_1215.py`，复采 601 槽位 / 485 唯一，未入馆 **433 = 485 − 52** 全部落入 12-12 批处置集合（xr_pool 84 / nonxr 401 / old_replace 22）、摘要覆盖 **1.0000**、KW 命中 35 篇全在处置集合 → **0 漏网、无 backfill**。

## 2. 数据源与采集
- `scripts/probe_1215.py`：export.arxiv.org / arxiv.org API 双主机 200；RSS cs.CV 200（261 items，lastBuild Mon, 14 Dec 2026 05:03 UTC，skipDays 含周六/周日）；API cs.CV 前沿 `published=2026-12-11`；abs 抽检 200 含 Abstract。
- `scripts/fetch_rss.py --out data/raw/2026-12-15.jsonl --no-filter`：**WROTE=712 OK_CATS=7/7**，`published` 全为 **2026-12-14**（new 338 / replace 222 / cross 152）；与上一批 RSS 比对 `cur_only=712`（上一批 12-14 文件为空，非陈旧 feed）。
- listing 490 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 甄别直接使用 RSS 摘要，免 API `id_list`。

## 3. 甄别
- `scripts/triage_1215.py`：KW 命中 43 + 标题扩展 19 + COOCC 共现 11 = **73** 候选；`NEG_LLM` 不含 `agentic` / `reasoning`，本批 COOCC 负向挡下 3 篇且均因「无视觉/3D 锚点」（无误挡）。
- 处置集合：`xr_pool_1215.json` 73 / `nonxr_1215.json` 417 / `old_replace_1215.json` 23 / `coocc_dropped_1215.json` 3 / `inreg_1215.json` 0。
- 残差复核（第 3.5 步）：`residual_scan.py dump/ingest 1215`，**417 条**切片逐条通读（verdicts 417），疑似漏检 **9 条（2.2%）**、**采纳 9 条**（三维表征与渲染 2 / 化身与人体 2 / 生成与世界模型 2 / 感知与认知 2 / 评测与数据 1），并入人工挑选池；只报警不入库。
- 人工定稿 `scripts/keep_1215.py`：池 82（73 + 残差 9）→ **keep 39 / drop 43**。剔除分组：机器人操作/具身策略 16 / 泛 CV·图像处理 13 / 遥感测绘·无人机·自驾 7 / LLM·agent·安全 7，未归组 0。
- 召回来源：KW 21 / RESIDUAL 9 / TITLE_EXTRA 6 / KW_COOCC 3；公告类型 new 34 / cross 5。

## 4. 全文抓取
- `scripts/fetch_1215.py` → `fetch_fulltext.py --ids <39>` 串行；**39 × L0/FULL**（无 PARTIAL、无失败、无限流）。
- manifest 覆盖 **39/39**（1,806 → **1,845** 条），抓后断言 `MISSING == []` 通过，**未复现 O-15**；G6 将核对清单与 `.txt` 一一对应（1,845/1,845）。
- 摘录器 `scripts/make_excerpt_1215.py` 产出 `data/excerpt_1215/g00..g03.txt`（10/10/10/9 篇，44–50 KB）；`[numbers]` 段过短 0 篇。

## 5. 评分与三关
- 4 组分组评分（g00–g03）× 主会话按标准权重重算；**S 0 / A 23 / B 11 / C 5**，均值 **3.602**、中位 3.77。
- 门①（统一 `scripts/gate1.py::scan_gate1`，symmetric `title+title_zh` 口径）：最大 Jaccard **0.500**（2612.17828 vs 库内 arXiv:2611.15435）< 0.62 → **PASS**；watch 关注对 2 对（0.400–0.500：2612.18343↔2612.03438 0.400、2612.17828↔2611.15435 0.500），逐对判读任务不同、非同质重复；legacy 对照 0.429（不参与判定）。
- 门② Top10 覆盖 **7 个 L1**（三维表征与渲染 2 / 生成与世界模型 2 / 空间感知与建图定位 1 / 评测与数据 1 / 化身与人体 1 / 感知与认知 2 / 器件触觉与系统 1），任一 L1 ≤4 → **PASS**，纯值即达、未触发回补；全批 8 个 L1。
- 门③ today_max **4.37** vs 库内近 30 天 Top10 均分 **4.530**（窗口 [2026-11-15, 2026-12-15)、1,105 条入窗、按 batch 剔除本批）→ margin **−0.160**，`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日，全批无 S**；3 篇 ≥4.20（2612.18148 4.37 / 2612.18403 4.35 / 2612.18375 4.22）按 `grade_caliber` 记 A 并写入 `grade_note`。
- 库内 Top10（进窗）：2612.12068 4.65 / 2612.14607 4.58 / 2611.32198 4.57 / 2611.36099 4.57 / 2612.10865 4.57 / 2610.27690 4.50 / 2612.05911 4.50 / 2612.14392 4.50 / 2611.21143 4.43 / 2611.26625 4.43。
- 判读：本批 A 占 59.0%、最高 4.37 低于库内近 30 天均值，属**稳态高产日**而非突破日；硬件显示侧（波导/可变焦/近眼光学）继续 0 篇。

## 6. 产物
- 报告 `reports/XR-Daily-Report-2026-12-15.md`；原子笔记 **34 篇**（C 级 5 篇仅入馆）；`MOC-2026-12-15.md` + 总索引五处刷新；registry **2,040 → 2,079**（备份 `registry.jsonl.bak-20261215`）；daily 目录 105 → 106。
- 失败/降级清单：无抓取失败、无限流、无 429、无 PARTIAL。
- 发布核验：`check_release.py` PASS（G6 1,845/1,845、自动记账 27 批）；冒烟 PASS；渠道② main `40319489` → deploy run `49368354111` success → 线上 200 / 10,551,367 bytes / md5 `def6c1b8…` = 本地 LF 归一化、DATA 2079/1632/106；渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布 → 链接 200、产物 10,553,371 bytes（平台注入 +2,004）、DATA JSON 判等 True；渠道① 403/3,174 bytes 第 56 批挂账、未声称已发布。

## 7. 已知问题与下批注意
- **残差率 2.2%（9/417）为近 6 批最低**；召回三层稳定，继续不新增通道。
- 3 篇达 4.20 但门③ 未判重磅日 → 仅记 A†，禁止称 S。
- 渠道①（WorkBuddy 站点托管）工具仍缺失，挂账第 56 批；渠道③（资料库 Page，复用 node `0eBD76vDhz62bdyUlDMgqj`）与渠道②（GitHub Pages）继续执行，见报告 §七。
