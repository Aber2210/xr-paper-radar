"""2026-12-14 状态日产物：daily 目录 + 报告 + 总索引五处维护。

输入：data/scored_1212.json（上一真实批 52 篇）、data/gates_1214.json、data/audit_1214_days.json、
      data/check_prev1211_1214.json、data/verify_1214.json、data/probe_1214.json
输出：papers/daily/2026-12-14/{7dim-table.md,run_log.md}、reports/XR-Daily-Report-2026-12-14.md、
      papers/MOC/MOC-总索引.md（五处就地修补）
"""
import json, os, io, shutil

ROOT = r"D:\Agent\WorkBuddy\Research"
os.chdir(ROOT)

TODAY = "2026-12-14"
PREV_BATCH = "2026-12-12"
ANN = "2026-12-11"

scored = json.load(open("data/scored_1212.json", encoding="utf-8"))
gates = json.load(open("data/gates_1214.json", encoding="utf-8"))
audit = json.load(open("data/audit_1214_days.json", encoding="utf-8"))
chk = json.load(open("data/check_prev1211_1214.json", encoding="utf-8"))
ver = json.load(open("data/verify_1214.json", encoding="utf-8"))
probe = json.load(open("data/probe_1214.json", encoding="utf-8"))

REG_N = 2040
GRADE = {"S": 33, "A": 1086, "B": 713, "C": 208}
NOTES_N = 1598
MOC_PERIOD = 52

# ---------------- 前瞻表：上一批 52 篇 ----------------
rows = sorted(scored, key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
slots = {c: audit[c]["prev"]["got"] for c in audit}
slot_total = sum(slots.values())
NEW_DAYS = ["2026-12-12", "2026-12-13", "2026-12-14"]
gd = gates["gate3"]
api_daily = ver.get("api_daily", {})

L = []
L.append("# 7 维度对比表 · 2026-12-14（文献库最新前沿参考，非当日新拉取）")
L.append("")
L.append("> ⚠️ 说明：本运行日（周一 2026-12-14 02:30）经漏网对账 + 八路互证核验，**无新增可处理论文**——")
L.append("> ① listing 7 分类（cs.CV / cs.GR / cs.HC / cs.MM / cs.RO / cs.AI / eess.IV）最新公告日**全部为 2026-12-11（周五）**，"
         "**无 12-12 / 12-13 / 12-14 公告日组**：12-12（周六）/ 12-13（周日）为 arXiv `skipDays` 周末节律；"
         "12-14（周一）组按 00:00 UTC = 08:00 北京时间释放，**晚于本次 02:30 运行约 5.5 小时**（时刻未到）；")
L.append("> ② 缓存穿透 `recent?cb=1214a`（cs.CV）、`pastweek` 7/7、跨学科 `math.AP` / `cs.CL` / `physics.optics` 复验一致（均 12-11）；")
L.append("> ③ API `export.arxiv.org` / `arxiv.org` **双主机 200**，`cat:cs.CV` 降序前沿 `published` = **2026-12-10**；"
         "`submittedDate` 12-12 / 12-13 / 12-14（cs.CV、cs.AI 两分类共 6 个查询）**total 全为 0**；")
L.append("> ④ RSS `fetch_rss.py` **`WROTE=0`、`OK_CATS=7/7`**：七分类**全空源**（`lastBuildDate` Sun, 13 Dec 05:00 UTC），"
         "本次**无陈旧 feed 陷阱**（cs.AI 亦 0 条目）；")
L.append("> ⑤ 12-11 公告组（上批）完整性复采：逐分类 **declared=got**（CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7 = **"
         + str(slot_total) + " 槽位**），唯一论文 **485 篇**；已入馆 52（= 12-12 主批），未入馆 **433 篇**，"
         "摘要覆盖 **433/433 = 1.0000**，摘要/标题级 KW 命中 **35 篇全部落在 12-12 处置集合** → **0 漏网、无 backfill**。")
L.append("")
L.append("> 下表为**文献库最新前沿（12-12 运行处理的 12-11 公告批次：52 篇）的 7 维参考表**，供查阅，**非「当日新论文」对比表**。")
L.append("")
L.append("> 维度与权重固定：`Value = 0.20·IMP + 0.20·NOV + 0.15·TEC + 0.15·EXP + 0.15·PER + 0.08·TRL + 0.07·REP`；"
         "分档：S ≥ 4.20 且 `blockbuster=true` / A 3.60–4.20 / B 3.00–3.60 / C < 3.00")
L.append("")
L.append("> 拉取窗口：无（状态日；最新公告日 2026-12-11，已由 12-12 运行完整处理，本日复核 0 漏网）")
L.append("")
L.append("## 前沿参考（公告日 2026-12-11 · 12-12 运行处理：52 篇 0S/33A/15B/4C）")
L.append("")
L.append("| # | arXiv | 论文 | L1 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 证据 |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(rows, 1):
    s = r["scores"]
    g = r["grade"]
    if r.get("grade_note") and g == "A":
        g = "A†"
    L.append("| %d | [%s](https://arxiv.org/abs/%s) | %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s | %s |"
             % (i, r["id"], r["id"], r["title_zh"], r.get("l1", r.get("track", "")),
                s["IMP"], s["NOV"], s["TEC"], s["EXP"], s["PER"], s["TRL"], s["REP"], r["value"], g,
                r.get("evidence", "")))
L.append("")
L.append("> 档位口径：12-12 批为**非重磅日**（当日最高 4.42 vs 库内近 30 天 Top10 均分 4.537，margin **−0.117**、`blockbuster=false`），"
         "按档位口径不授予 S —— 4 篇 ≥4.20（2612.16139 / 2612.17342 / 2612.17162 / 2612.15683）**记 A 并标 A†**。"
         "本日无新评分，档位与 registry 逐行一致。")
L.append("")
os.makedirs("papers/daily/" + TODAY, exist_ok=True)
io.open("papers/daily/" + TODAY + "/7dim-table.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print("WROTE 7dim-table.md rows=", len(rows))

# ---------------- run_log ----------------
v_rss = ver.get("rss_cs_ai", {})
R = []
R.append("# 运行日志 · 2026-12-14（周一 02:30 · 状态日 · 0 新稿）")
R.append("")
R.append("## 0. 结论")
R.append("")
R.append("- **新稿 0 篇**；**漏网 0 篇**；**无 backfill**；**无新评分 / 无新 Top10 / 不授 S**。")
R.append("- 状态类型：`status_day_weekend_skipdays_plus_time_not_reached` —— 12-12（周六）/ 12-13（周日）为 arXiv `skipDays`；"
         "12-14（周一）公告组按 00:00 UTC = 08:00 北京时间释放，本次 02:30 运行早于该时刻约 5.5 小时。")
R.append("- registry 维持 **2,040**（S33 / A1086 / B713 / C208）；笔记 **1,598**；daily 104 → **105**；"
         "MOC 期次维持 **52**（状态日不新增当日 MOC，与 11-22/11-28/11-29/11-30/12-06/12-07/12-13 七次状态日惯例一致，"
         "批次表以「—」占位、内容并入总索引状态注记）。")
R.append("")
R.append("## 1. 漏网对账（第 1 步）")
R.append("")
R.append("- 脚本 `scripts/audit_listing_1214.py`：7 分类 × `show=500` 单页 + `declared!=got` 自动补页，**7/7 成功、exit 0**"
         "（守卫口径：分类不全即 exit 2，不写 missed）。")
R.append("- 逐分类最新公告日：cs.CV / cs.GR / cs.HC / cs.MM / cs.RO / cs.AI / eess.IV **全部 = 2026-12-11**。")
R.append("- 12-11 组槽位合计 **%d**，逐分类 `declared=got` 全部对上 → 采集完整："
         "CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7。" % slot_total)
R.append("- `NEW_DAYS = [2026-12-12, 2026-12-13, 2026-12-14]` 三日 **declared=None / got=0**（7/7 分类一致）"
         "→ `data/newday_1214.json` 为空。")
R.append("- 12-11 组未入 registry **433 篇**（= 485 唯一 − 52 已入馆）；`scripts/check_prev1211_1214.py`："
         "433/433 **全部落在 12-12 批处置集合**（`newday_1212` 485 ∪ `xr_pool_1212` 84 ∪ `nonxr_1212` 401 ∪ `old_replace_1212` 22），"
         "`missed & registry = 0`、`not_seen = 0`、`not_disposed = 0`；摘要覆盖 **433/433 = 1.0000**，"
         "摘要/标题级 KW 命中 **35 篇**、**全部已在处置集合内** → **0 漏网**，`data/missed_xr_1214.json` 空。")
R.append("- 页面日组分布（槽位）：12-11 **%d** · 12-10 652 · 12-09 225 · 12-08 325 · 12-07 41"
         "（`show=500` 单页只列最近若干日组，更早日期不列属正常分页行为，不得据此推断日组数量）。" % slot_total)
R.append("")
R.append("## 2. 数据源探测与八路互证（第 2 步）")
R.append("")
R.append("| 源 / 路 | 结果 |")
R.append("|---|---|")
R.append("| `export.arxiv.org/api/query` | **200**（%s s / %s B） |"
         % (probe.get("export_probe", {}).get("sec"), probe.get("export_probe", {}).get("bytes")))
R.append("| `arxiv.org/api/query`（第二主机） | **200**（%s s / %s B） |"
         % (probe.get("arxiv_probe", {}).get("sec"), probe.get("arxiv_probe", {}).get("bytes")))
R.append("| `cat:cs.CV` 降序前沿 `published` | **2026-12-10**（top-5 一致） |")
R.append("| API `submittedDate` 12-12 / 12-13 / 12-14（cs.CV、cs.AI） | **total 全 0**（六个查询） |")
R.append("| listing 7 分类日期头 | 最新 **2026-12-11**，三日组 `declared=None` |")
R.append("| 缓存穿透 `recent?cb=1214a`（cs.CV） | 最新 **2026-12-11**（208 槽位） |")
R.append("| `pastweek` 7 分类 | **7/7 = 2026-12-11**（CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7） |")
R.append("| 跨学科 `math.AP` / `cs.CL` / `physics.optics` | **3/3 = 2026-12-11**（61 / 101 / 21 槽位） |")
R.append("| RSS（`fetch_rss.py`） | **`WROTE=0`、`OK_CATS=7/7`**：七分类全空源，**无陈旧 feed 陷阱**（cs.AI 亦 0 条目） |")
R.append("| `arxiv.org/abs/2612.16144` 抽检 | **200 且含 Abstract 正文** |")
R.append("")
R.append("**判定**：八路一致 → **无可处理公告组，非本机或代理故障**。本日 RSS 七分类均为 0 条目（`items=0`、"
         "`cur_only=0`），与 12-13 的 cs.AI 陈旧 feed 情形不同：**今日 RSS 完全无信息量**，不产生任何候选。")
R.append("")
R.append("## 3. 甄别 / 残差复核（第 3、3.5 步）")
R.append("")
R.append("- 甄别：无候选池（0 新稿），不产生 `xr_pool_1214` / `nonxr_1214`。")
R.append("- 残差复核：**不适用**——`data/nonxr_1214.json` 不存在，按口径不补造 `residual_1214.json`。")
R.append("- 残差率跟踪（近六批）：4.80% → 7.36% → 4.16% → 2.73% → 4.00% → 4.00%（12-13 状态日无值，取 12-12 批 4.0%），"
         "连续 5 批低位，「不再新增召回通道、转优化精度」的判断继续成立。")
R.append("")
R.append("## 4. 评分与覆盖度（第 5、6 步）")
R.append("")
R.append("- 7 维评分：**不适用**（0 新稿）。")
R.append("- 门① 同质去重：不适用；上一批（12-12）symmetric 口径 **0.294**（legacy 0.294 同值），watch **0 对**、PASS。")
R.append("- 门② 方向覆盖：不适用；上一批 **6 个 L1**、任一 ≤4 篇、未回补。")
R.append("- 门③ 价值天花板：**现算** baseline = **%.3f**（窗口 [%s, %s)、**%d 条入窗**、无本批追加批次）；"
         "`today_max = null`、`margin = null`、`blockbuster = false`、`s_awarded = false` → 状态日不授 S。"
         % (gd["base"], gd["window_lo"], gd["window_hi"], gd["window_n"]))
R.append("")
R.append("## 5. 产物")
R.append("")
R.append("- 本目录：`7dim-table.md`（上一批 52 篇前沿参考）、`run_log.md`（本文件）。")
R.append("- 报告：`reports/XR-Daily-Report-2026-12-14.md`。")
R.append("- 总索引五处维护：顶部文献库/批次叙述行、`最后更新` 行、速查入口（最新运行状态 + 上一期）、批次表新增「—」占位行、状态注记段。")
R.append("- registry **未变更**；notes **未新增**（状态日不写笔记）。")
R.append("")
R.append("## 6. 失败与降级")
R.append("")
R.append("- 无抓取失败、无限流、无 L5 降级（本日未抓全文）。")
R.append("- 本批无新增脚本缺陷；`gates_1214.py` 由 1213 版复制后 `TODAY = datetime.date(2026, 12, 13)` 未随 ISO 字符串一并替换，"
         "首跑窗口仍为 [11-13, 12-13)，已修正为 `date(2026, 12, 14)` 并重算（窗口 [11-14, 12-14)、n=1133、base 4.537）。")
R.append("")
R.append("## 7. 下批预期")
R.append("")
R.append("- **下一可处理窗口 = 2026-12-15（周二）02:30**：周一（12-14）02:30 仍早于 08:00 公告时刻，"
         "故「12-12/12-13 周末提交 + 12-14 周一提交」的合并组预计在周一 08:00 释放、周二 02:30 首次可见。")
R.append("- 该合并组槽位可能明显大于单日组（周末 + 周一共三日提交），`show=500` 单页不足时按 `declared≠got` 自动补页。")
R.append("- 门③ 基线在 12-15 须**重新现算**（勿沿用 %.3f：12-14 批次将入窗，11-14 backfill 条目将出窗）。" % gd["base"])
R.append("")
io.open("papers/daily/" + TODAY + "/run_log.md", "w", encoding="utf-8").write("\n".join(R) + "\n")
print("WROTE run_log.md")

# ---------------- 报告 ----------------
P = []
P.append("# XR 每日论文雷达 · 运行报告 · 2026-12-14（周一 02:30）")
P.append("")
P.append("> **运行性质：状态日（0 新稿）· 周末 `skipDays` + 周一公告时刻未到**。")
P.append("> listing 7 分类实测最新公告日**全部为 2026-12-11（周五）**：12-12（周六）/ 12-13（周日）为 arXiv `skipDays` 周末节律；"
         "12-14（周一）公告组按 00:00 UTC = 08:00 北京时间释放，**晚于本次 02:30 运行约 5.5 小时**。")
P.append("> 上一真实批（12-12 运行）已完整处理 12-11 公告组（52 篇）；12-13 为第一个状态日。")
P.append("> **本报告不含任何「当日新论文」、新评分或新 Top10**；第四节为文献库最新前沿参考表（52 篇，逐行与 registry 一致）。")
P.append("")
P.append("## 一、执行摘要")
P.append("")
P.append("| 项 | 结果 |")
P.append("|---|---|")
P.append("| 新稿 | **0**（12-12 周六 / 12-13 周日 `skipDays`；12-14 周一公告时刻 08:00 晚于 02:30 运行） |")
P.append("| 漏网 | **0**（12-11 组未入馆 433 篇，摘要覆盖 1.0000，KW 命中 35 篇全部已在 12-12 处置集合） |")
P.append("| backfill | **无** |")
P.append("| registry | **2,040 条**（S33 / A1086 / B713 / C208），无变更 |")
P.append("| 笔记 / daily | **1,598 / 105**（新增本日状态目录 1 个） |")
P.append("| 门③ 现算参考 | **%.3f**（窗口 [%s, %s)、**%d 条入窗**、无本批追加批次） |"
         % (gd["base"], gd["window_lo"], gd["window_hi"], gd["window_n"]))
P.append("| S 级 | **0**（状态日不评新稿，不授 S） |")
P.append("| 残差复核 | **不适用**（无 `nonxr_1214` 集合，按口径不补造 `residual_1214.json`） |")
P.append("")
P.append("**一句话结论**：第二个连续状态日。12-11 公告组 485 篇唯一稿已由 12-12 批消化 52 篇，"
         "其余 **433 篇逐篇复核 0 漏网**；八路互证确认本日无任何可处理公告组。"
         "**下一可处理窗口 = 2026-12-15（周二）02:30**（周末 + 周一提交的合并组于周一 08:00 释放，晚于 12-14 的 02:30 调度）。")
P.append("")
P.append("## 二、漏网对账（第 1 步）")
P.append("")
P.append("### 2.1 公告日头核验（目标窗口 ≥ 2026-12-12）")
P.append("")
P.append("- 脚本 `scripts/audit_listing_1214.py`（7 分类 × `show=500` 单页，`declared≠got` 自动补页），**7/7 分类成功，exit 0**；"
         "守卫口径：分类不全即 `exit 2` 且不写 missed 文件（本次未触发）。")
P.append("- 逐分类最新公告日 **2026-12-11**，槽位合计 **%d**：cs.CV 208/208；cs.GR 11/11；cs.HC 18/18；cs.MM 3/3；"
         "cs.RO 94/94；cs.AI 260/260；eess.IV 7/7。" % slot_total)
P.append("- `NEW_DAYS = [2026-12-12, 2026-12-13, 2026-12-14]` 三日 **`declared=None`、`got=0`**（7/7 分类一致）→ 无公告日段"
         "（`data/newday_1214.json` 为空，0 条）。")
P.append("- 页面日组分布（槽位）：12-11 **%d** · 12-10 652 · 12-09 225 · 12-08 325 · 12-07 41。" % slot_total)
P.append("")
P.append("### 2.2 12-11 公告组完整性复核（验证上批处理完整性）")
P.append("")
P.append("- 复采逐分类 **`declared=got`**（**%d 槽位**；唯一论文 **485 篇**，与 12-12 / 12-13 两次运行逐项一致）。" % slot_total)
P.append("- 已入馆 **52 篇**（= 12-12 主批，本组无库内 cross 混入）→ 未入馆 **433 = 485 − 52**。")
P.append("- `scripts/check_prev1211_1214.py` 三条判据全部成立：")
P.append("  - 433 篇 **全部出现在 `newday_1212`（485 唯一）**，`not_seen = 0`；")
P.append("  - 433 篇 **全部落在处置集合**（`xr_pool_1212` 84 ∪ `nonxr_1212` 401 ∪ `old_replace_1212` 22），`not_disposed = 0`；")
P.append("  - `missed & registry = 0`（无重复入馆口径错位）。")
P.append("- 摘要级复核：摘要覆盖 **433/433 = 1.0000**（摘要取自 `data/raw/2026-12-12.jsonl` 741 条），"
         "摘要/标题级 KW 命中 **35 篇**，**全部已在 12-12 处置集合内** → **0 漏网**，`data/missed_xr_1214.json` 为空，**无需 backfill**。")
P.append("")
P.append("## 三、数据源探测与多源互证（第 2 步）")
P.append("")
P.append("| 源 | 结果 |")
P.append("|---|---|")
P.append("| `export.arxiv.org/api/query` | **200**（%s s） |" % probe.get("export_probe", {}).get("sec"))
P.append("| `arxiv.org/api/query` | **200**（%s s，双主机均 200） |" % probe.get("arxiv_probe", {}).get("sec"))
P.append("| `cat:cs.CV` 降序前沿 `published` | **2026-12-10**（top-5 一致；即 12-11 公告组的提交日，已全部入馆） |")
P.append("| `submittedDate` 空窗核验 | 12-12 **0** / 12-13 **0** / 12-14 **0**（cs.CV、cs.AI 各三查，total 全 0） |")
P.append("| listing（7 分类） | 最新日组 **2026-12-11**，三日 **无日组** |")
P.append("| 缓存穿透 `recent?cb=1214a` | cs.CV **2026-12-11**（208 槽位） |")
P.append("| `pastweek`（7 分类） | **7/7 = 2026-12-11** |")
P.append("| 跨学科（math.AP / cs.CL / physics.optics） | **3/3 = 2026-12-11** |")
P.append("| RSS（`fetch_rss.py`） | **`WROTE=0`、`OK_CATS=7/7`**：七分类全空源，**无陈旧 feed** |")
P.append("| 站点可读性抽检 | `arxiv.org/abs/2612.16144` **200 且含 Abstract 正文** |")
P.append("")
P.append("**判定**：listing 日期头 / 缓存穿透 / `pastweek` / 跨学科 / API 双主机前沿 / API `submittedDate` 逐日 / RSS / abs 抽检"
         "**八路互证**一致 → **无可处理公告组，非本机或代理故障**。")
P.append("")
P.append("### 3.1 RSS 状态说明（与 12-13 的差异）")
P.append("")
P.append("- 12-13 运行遇 **cs.AI 403 条陈旧 feed**（`cur_only=0`），需专门判陈旧；**本日七分类全部 0 条目**，"
         "`items=0`、`cur_only=0`，`lastBuildDate` 停在 Sun, 13 Dec 05:00 UTC。")
P.append("- 即：RSS 本日**不含任何信息量**（既无新公告，也无旧 feed 重戳），不产生候选，也**不存在**把旧稿误计新稿的风险。")
P.append("- 因此本日结论完全依赖 listing + API + abs 三系，均已独立成立，非单一数据源推断。")
P.append("")
P.append("### 3.2 时序说明")
P.append("")
P.append("- arXiv `skipDays` 含周六、周日 → 周末不产生公告日组；周五（12-11）组已由 12-12 运行处理完毕。")
P.append("- 周一（12-14）公告组释放时刻为 00:00 UTC = 08:00 北京时间，晚于本次 02:30 —— 属「时刻未到」，"
         "**不是**工作日跳空（10-29 / 11-12 / 11-27 那类延迟），也**不是**上游停摆（API 双主机 200、abs 可读已证）。")
P.append("- 因此「12-12 / 12-13 周末提交 + 12-14 周一提交」预计在 **周一 08:00 释放**，"
         "而 12-14 的 02:30 调度仍早于该时刻 → **实际可处理窗口为 2026-12-15（周二）02:30**。")
P.append("")
P.append("## 四、文献库最新前沿参考（12-11 公告批次 · 52 篇 · 非当日新拉取）")
P.append("")
P.append("> 12-12 批次：S0 / A33 / B15 / C4，均值 3.711；全文 **48 × L0/FULL + 4 × L1/PARTIAL**；"
         "门③ **4.42 vs 4.537**（margin −0.117、`blockbuster=false`）→ 非重磅日、0 篇 S，4 篇 ≥4.20 记 **A†**。"
         "完整 7 维见 [`papers/daily/2026-12-14/7dim-table.md`](../papers/daily/2026-12-14/7dim-table.md)。")
P.append("")
P.append("| # | 论文 | L1 | 分值 | 档 | 证据 |")
P.append("|---:|---|---|---:|---|---|")
for i, r in enumerate(rows[:20], 1):
    g = r["grade"]
    if r.get("grade_note") and g == "A":
        g = "A†"
    P.append("| %d | [%s](https://arxiv.org/abs/%s) %s | %s | %.2f | %s | %s |"
             % (i, r["id"], r["id"], r["title_zh"], r.get("l1", r.get("track", "")), r["value"], g,
                r.get("evidence", "")))
P.append("")
P.append("> 仅列前 20 名（全 52 行见 7 维表）。本表**非当日新论文排行**，是 12-12 批已评分内容的静态参考，"
         "不得作为本日「Top10」引用。")
P.append("")
P.append("## 五、覆盖度校验（第 6 步）")
P.append("")
P.append("| 关 | 本日 | 上一批（12-12）留痕 |")
P.append("|---|---|---|")
P.append("| 门① 同质去重 | **不适用**（0 候选） | symmetric 口径 **0.294**（legacy 0.294），watch **0 对**，阈值 0.62 → PASS |")
P.append("| 门② 方向覆盖 | **不适用**（0 候选） | **6 个 L1**，任一 ≤4 篇，未回补 → PASS |")
P.append("| 门③ 价值天花板 | **现算 baseline = %.3f**；`today_max=null`、`margin=null`、`blockbuster=false`、`s_awarded=false` "
         "| 12-12：4.42 vs 4.537，margin −0.117、`blockbuster=false` → 0 S |" % gd["base"])
P.append("")
P.append("**门③ 口径说明**：窗口为半开区间 [%s, %s)，**不含今日**，并按 batch 剔除本次运行追加的批次"
         "（本日状态日无追加批次，`this_run_batches_excluded` 仅含占位的 `2026-12-14`）。"
         "**本次与上批同值 4.537 属巧合**：窗口自 [11-13, 12-13) 滑至 [11-14, 12-14) 时，"
         "出窗日 11-13 与入窗日 12-13 **均无 registry 条目（各 0 条）**，入窗总数仍 1,133 条、Top10 集合不变，故均分不变 —— "
         "不是「未现算」。本日不授 S。"
         % (gd["window_lo"], gd["window_hi"]))
P.append("")
P.append("## 六、残差复核（第 3.5 步）")
P.append("")
P.append("- **不适用**：状态日不产生 `data/nonxr_1214.json`，按口径**不补造** `residual_1214.json`（不构造无源清单）。")
P.append("- 本日 RSS 七分类全空源，无任何 KW 命中需复核。")
P.append("- 残差率近六批：4.80% → 7.36% → 4.16% → 2.73% → 4.00% → **4.00%**（12-12 批），连续 5 批低位；"
         "「不再新增召回通道、转优化精度」的判断继续成立（未触发「连续 3 日 rate > 12%」上报条件）。")
P.append("")
P.append("## 七、附录")
P.append("")
P.append("### 7.1 产物清单")
P.append("")
P.append("- `papers/daily/2026-12-14/7dim-table.md`（上一批 52 篇前沿参考）、`run_log.md`")
P.append("- `reports/XR-Daily-Report-2026-12-14.md`（本文件）")
P.append("- `data/`：`probe_1214.json`、`audit_1214_days.json`、`audit_1214_alldays.json`、`newday_1214.json`（空）、"
         "`missed_prev_1214.json`（433）、`missed_new_1214.json`（空）、`check_prev1211_1214.json`、`verify_1214.json`、`gates_1214.json`")
P.append("- registry **2,040 条未变更**；`papers/notes` **1,598** 未新增；总索引五处维护")
P.append("")
P.append("### 7.2 失败 / 降级")
P.append("")
P.append("- 无抓取失败、无限流、无全文降级（本日未抓全文）。")
P.append("- `scripts/gates_1214.py` 由 1213 版复制时 `TODAY` 用的是 `datetime.date(2026, 12, 13)`（非 ISO 字符串），"
         "字符串替换未命中，首跑窗口仍为 [11-13, 12-13)；已修正为 `date(2026, 12, 14)` 并重跑，结论不变（base 仍 4.537、n 仍 1,133）。")
P.append("")
P.append("### 7.3 持续缺口")
P.append("")
P.append("- **硬件显示侧（波导 / 可变焦 / Maxwellian / 光场 / 全息器件）连续 40+ 批无器件级破冰**，维持周巡检，不在状态日重复登记。")
P.append("- 渠道①（WorkBuddy 站点托管）工具仍不在工具集，站点 URL 每次运行现测；本日按降级口径走渠道③。")
P.append("")
P.append("### 7.4 发布记录")
P.append("")
P.append("- 详见本文件末尾「发布状态」段（构建计数 / 冒烟 / 渠道② / 渠道③ / 渠道① 挂账数）。")
P.append("")
io.open("reports/XR-Daily-Report-2026-12-14.md", "w", encoding="utf-8").write("\n".join(P) + "\n")
print("WROTE report lines=", len(P))
print("slot_total", slot_total, "gate3", gd["base"], gd["window_lo"], gd["window_hi"], gd["window_n"])
