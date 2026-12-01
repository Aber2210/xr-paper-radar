# 运行日志 · 2026-12-02

## 时间线

- 02:30 启动；磁盘自检 C: 11.0 GB / D: 189 GB 可用（C 盘 88% 已用，仍余 >10 GB 门槛）。
- 02:31 listing 对账 `scripts/audit_listing_1202.py`（7 分类 show=500，窗口下界 2026-11-30）：**7/7 分类最新公告日 = 2026-12-01**，12-02 组 `declared=None/got=0`（未释放）；12-01 组 1542 槽位 / 1241 篇唯一，`declared=got` 全部对上 → **无新增漏跑日**。
- 02:31 对账 `[CHECK]` 中 cs.CV / cs.AI 的 `prev dec=None got=0`：因 11-30 为周一合并释放日、其槽位记在 12-01 组，非抓取缺陷；11-30 组已由当日的 896 篇唯一记录与 `newday_1201.json` 的 896 条 `day=2026-11-30` 交叉证实，`ok_cats=7/7` 故 audit 仍 exit 0。
- 02:32 API 探针：`arxiv.org/api/query` 200、`export.arxiv.org` 200；cs.CV 在 [11-29, 12-03) 共 374 条，最新 `<published>` = **2026-11-30T18:59Z**（对应 12-01 公告组），12-01 之后无新提交；未触发 RSS 兜底条件。
- 02:32 RSS `--no-filter` 7 分类：**WROTE=1738 OK_CATS=7/7**，条目 `published` 全为 2026-12-01。
- 02:33 甄别 `scripts/triage_1202.py`：候选 254 → 收录 61 / 旧稿 replace 59 / 非 XR 134 / 库内既有 0，XR 池摘要覆盖率 **1.0000**。
- 02:34 定稿 `scripts/final_pool_1202.py`（硬编码赛道表）+ 残差复核 dump 1046 条 / 逐批通读 → verdicts 1046 行 → 采纳 18（3.35%）。
- 02:38–02:44 全文抓取：先 79 篇（61 + 18），严格串行 3 s/篇，耗时 5 分 17 秒；**78 篇 L0/FULL + 1 篇 L1/PARTIAL**（2611.39152 tele-ultrasound mobile AR，4,521 字符）。
- 03:07 backfill 5 篇补抓：59 条 replace 候选中按 XR 核心议题筛 5 篇，全部 L0/FULL（6.7–8.7 万字符）。
- 02:46–03:05 9 组 digest 并行解读（8 组覆盖 79 篇 + 1 组覆盖 backfill 5 篇），主会话按标准权重复核落 scored。
- 03:12 校准：8 篇 TRL≥4 中 4 篇（SHrank / FLINCH / Persistence Floors / Adversarial Procedural Modeling /GauBlend）无公开代码也无真机部署证据，TRL 回落 3；SHrank 主实验仅 2 个数据集，EXP 5→4。
- 03:16 三关：门① 0.250 / 门② 6 赛道（未回补）/ 门③ 4.08 vs 4.497（margin -0.417，blockbuster=False）→ 无 S。

## 甄别剔除（134 篇）

- 机器人/人形/操作：37 篇
- LLM/VLM 空间推理：23 篇
- 其他非沉浸式 3D/工程：22 篇
- 2D 视觉/视频/文档：18 篇
- 自驾/道路场景：9 篇
- 医学/生物医学：8 篇
- LiDAR/惯导定位：8 篇
- 通信/光学/计算摄影：5 篇
- 遥感/航空/农业：4 篇
- 归因由 `scripts/classify_rejected_1202.py` 按标题关键词机械打标，供趋势观察，不代替逐篇人工判断。

## 数据修补

- 无。交付前 `title == id` / `len(title) < 12` 抽查 0 命中。
- `data/rejected_1202.json` 原为 `{id: title}`，无归因字段；本次补 `rejected_1202_labeled.json`（含 reason），旧文件保留不动。

## 降级与失败

- 1 篇 PARTIAL（2611.39152，L1 ar5iv 仅 4,521 字符，摘要+引言+部分方法，已在笔记与报告中标注）。
- 无 RSS 分类失败；无 429；无 API 406/502。
- 子代理 digest 的 TRL/EXP 初评偏高，主会话按 OVERRIDE 校准（见 `scripts/build_scored_1202.py`）。

