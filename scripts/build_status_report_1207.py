# -*- coding: utf-8 -*-
"""build_status_report_1207.py —— 生成 2026-12-07 周一状态日运行报告（0 新稿）。"""
import io, json, os, sys, collections
sys.path.insert(0, "scripts")
from grade_caliber import assign_grade

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

scored = json.load(open("data/scored_1205.json", encoding="utf-8"))
reg = {}
for l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if l.strip():
        r = json.loads(l)
        reg[r["id"].split(":")[-1].split("v")[0]] = r
G = json.load(open("data/gates_1207.json", encoding="utf-8"))
g3 = G["gate3"]
audit = json.load(open("data/audit_1207_days.json", encoding="utf-8"))
probe = json.load(open("data/probe_1207.json", encoding="utf-8"))
plist = json.load(open("data/probe_listing_1207.json", encoding="utf-8"))
resid = json.load(open("data/residual_1205.json", encoding="utf-8"))
gates05 = json.load(open("data/gates_1205.json", encoding="utf-8"))

rows = []
for r in scored:
    g = (reg.get(r["id"]) or {}).get("grade") or assign_grade(r["value"], r["batch"], False)
    rows.append(dict(r, grade=g))
rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
main = [r for r in rows if r["batch"] == "2026-12-05"]
bf = [r for r in rows if r["batch"] == "backfill-1205"]
top10_ids = gates05["top10"]
top10 = [r for r in rows if r["id"] in top10_ids]
top10.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
gcnt_main = {k: sum(1 for r in main if r["grade"] == k) for k in "SABC"}
gcnt_bf = {k: sum(1 for r in bf if r["grade"] == k) for k in "SABC"}
ev = collections.Counter((r.get("level"), r.get("evidence")) for r in rows)

tbl = ["| # | arXiv | 标题 | 赛道 | 总分 | 等级 | 批次 |", "|---|---|---|---|---:|---|---|"]
for i, r in enumerate(rows, 1):
    batch = "主批 12-05" if r["batch"] == "2026-12-05" else "backfill-1205"
    title = (r.get("title_zh") or r["title"]).replace("|", "｜")
    tbl.append("| %d | %s | %s | %s | **%.2f** | %s | %s |" % (i, r["id"], title, r["track"], r["value"], r["grade"], batch))

t10 = ["| 排名 | arXiv | 标题 | 赛道 | 总分 | 等级 |", "|---:|---|---|---|---:|---|"]
for i, r in enumerate(top10, 1):
    mark = " A†" if r["value"] >= 4.20 and not gates05["gate3"].get("s_awarded") else ""
    t10.append("| %d | %s | %s | %s | **%.2f** | %s%s |" % (
        i, r["id"], (r.get("title_zh") or r["title"]).replace("|", "｜"), r["track"], r["value"], r["grade"], mark))

lib_tbl = ["| # | arXiv | 分数 | 档 | 日期 | 批次 |", "|---|---|---:|---|---|---|"]
for i, r in enumerate(g3["top10_lib"], 1):
    lib_tbl.append("| %d | %s | %.2f | %s | %s | %s |" % (i, r["id"], r["value"], r["grade"], r["date"], r["batch"]))

acats = "；".join("%s %d/%d" % (c, v["prev"]["got"], v["prev"]["declared"]) for c, v in audit.items())
slots = sum(v["prev"]["got"] for v in audit.values())
newdays = ("2026-12-05", "2026-12-06", "2026-12-07")
cats_new_all_zero = all(v["new"][d]["got"] == 0 for v in audit.values() for d in newdays)
newest_set = sorted({v["newest_day"] for v in audit.values()})
abs_ok = sum(1 for v in probe["abs_probe"].values() if v.get("http") == 200)
api_tot = probe["api_daily_total_csCV"]
pw_set = sorted({v["newest"] for v in plist["pastweek"].values()})
cb_set = sorted({v["newest"] for v in plist["cb_recent"].values()})
cr_set = sorted({v["newest"] for v in plist["cross"].values()})
delta = g3["top10_mean"] - g3["prev_top10_mean"]

doc = """# XR 每日论文雷达 · 运行报告 · 2026-12-07（周一 02:30）

> **运行性质：状态日（0 新稿）· 周一公告尚未释放**。
> listing 7 分类实测最新公告日**仍为 2026-12-04（周五）**：12-05（周六）/ 12-06（周日）为 arXiv `skipDays` 周末节律；12-07（周一）公告组按 00:00 UTC = 08:00 北京时间释放，**晚于本次 02:30 运行时刻约 5.5 小时**。
> 上一批（12-05 运行）已完整处理 12-04 公告组（主批 68 篇 + backfill 6 篇）。
> **本报告不含任何「当日新论文」、新评分或新 Top10**；第四节为文献库最新前沿参考表（74 篇，逐行与 registry 一致）。
> 公告日 ≠ 拉取日：本日**没有可处理的公告日**，故不产生新批次编号。

## 一、执行摘要

| 项 | 结果 |
|---|---|
| 新稿 | **0**（12-05 / 12-06 周末 `skipDays`；12-07 组尚未释放） |
| 漏网 | **0**（12-04 组未入馆 540 篇，摘要级命中 42 篇全部已在 12-05 运行显式处置） |
| backfill | **无** |
| registry | **1,700 条**（S24 / A894 / B603 / C179），无变更 |
| 笔记 / daily | **1,287 / 98**（新增本日状态目录 1 个 → 98） |
| 门③ 现算参考 | **{MEAN}**（窗口 [{LO}, {HI})，**{NW} 条入窗**） |
| S 级 | **0**（状态日不评新稿，不授 S） |
| 残差复核 | 不适用（无新增 `nonxr_1207` 集合） |

**一句话结论**：连续第 2 个「无可处理公告组」的运行日（12-06 为周末 `skipDays`，本日为**公告未到时刻**）；12-04 公告组 608 篇唯一稿已由 12-05 批消化 68 篇，其余 540 篇逐篇复核 **0 漏网**。**下一可处理窗口 = 今日 08:00 北京时间之后**，预计 **2026-12-08（周二）02:30** 批次处理「12-05 + 12-06 + 12-07」合并公告组，届时须标注「公告日≠拉取日」并逐篇核 `published`。

## 二、漏网对账（第 1 步）

### 2.1 公告日头核验（目标窗口 ≥ 2026-12-05）

- 脚本 `scripts/audit_listing_1207.py`（7 分类 × `show=500` 单页，`declared≠got` 自动补页），**7/7 分类成功，exit 0**；守卫口径：分类不全即 `exit 2` 且不写 missed 文件（本次未触发）。
- 逐分类最新公告日 **{NEWEST}**，槽位合计 **{SLOTS}**：{ACATS}。
- `NEW_DAYS = [2026-12-05, 2026-12-06, 2026-12-07]` 三日 **`declared=None`、`got=0`**（{ZERO_DESC}）→ 无公告日段（`data/newday_1207.json` 为空，0 条）。
- 交叉复核（`scripts/probe_listing_1207.py`）：缓存穿透 `recent?cb=1207a`（cs.CV / cs.RO / cs.AI）最新日 **{CB}**；`pastweek` 7/7 分类 **{PW}**；跨学科 `math.AP` / `cs.CL` / `physics.optics` `pastweek` **{CR}** → 排除「单页缓存」与分类级/本机故障。
- 页面日组分布：12-04 **762** 槽位、12-03 **576**、12-02 **208**（`show=500` 单页只列出最近若干日组，更早日期不列属正常分页行为，**不得据此推断只有两三天**）。

### 2.2 12-04 公告组完整性复核（验证上批处理完整性）

- 复采逐分类 **`declared=got`**（**{SLOTS} 槽位**；唯一论文 **608 篇**，与 12-05 / 12-06 两次运行逐项一致）。
- 已入馆 **68 篇** = 12-05 主批 **68 篇**（本组无库内 cross 混入，故 `608 − 68 = 540` 可用）；未入馆 **540 篇**。
- 摘要级 XR 过滤（`scripts/filter_missed_1207.py`，RSS 摘要来自 `2026-12-04_all.jsonl`（859 条）与 `2026-12-05_all.jsonl`（842 条）；**今日 RSS 为空源（0 条目）不可用**；**540/540 覆盖，覆盖率 1.0000**）命中 **42 篇**。
- 42 篇 **全部**落在 12-05 运行处置集合（`nonxr_1205` ∪ `xr_pool_1205` ∪ `xr_final_1205` ∪ `backfill_pool_1205` ∪ `scored_1205` ∪ `old_replace_1205` ∪ `rejected_1205` ∪ registry）→ **0 漏网**，`data/missed_xr_1207.json` 为空，**无需 backfill**。

## 三、数据源探测与多源互证（第 2 步）

| 源 | 结果 |
|---|---|
| `export.arxiv.org/api/query` | **{EXPORT}** |
| `arxiv.org/api/query` | **{PRIMARY}**（双主机均 200） |
| `cat:cs.CV` 降序前沿 `published` | **{FRONTIER}**（top-5 一致；为 12-04 公告组的提交日，已全部入馆） |
| `submittedDate` 空窗核验（cs.CV） | 12-05 **{D05}** / 12-06 **{D06}** / 12-07 **{D07}** |
| listing（7 分类 + 缓存穿透 + pastweek） | 最新日组 **2026-12-04**，三日 **无日组** |
| 跨学科（math.AP / cs.CL / physics.optics） | 同为 **2026-12-04** |
| RSS（`fetch_rss.py`） | `OK_CATS=7/7`、**`WROTE=0`**：七分类**全部 0 条目**（周末 skipDays 后的周一凌晨空源；**无 11-28 型陈旧 feed**——不存在「非空但陈旧」的可疑集合） |
| 站点可读性抽检 | `arxiv.org/abs/<id>` **{ABSOK}/3 返回 200 且含 Abstract 正文**（2612.05911 / 2612.04777 / 2608.00931） |

**判定**：listing 日期头 / 缓存穿透 / pastweek / 跨学科 / API 双主机前沿 / API `submittedDate` 逐日 / RSS / abs 抽检 **八路互证**一致 → **无可处理公告组，非本机或代理故障**。

### 3.1 时序说明（本模式核心）

- arXiv `skipDays` 含周六、周日 → **周末不产生公告日组**；周五（12-04）组已由 12-05 运行处理完毕。
- 周一（12-07）组在 **00:00 UTC = 08:00 北京时间**释放；本调度固定在 02:30 → 本次必然早于释放时刻。
- 因此「周末提交（12-05 / 12-06）+ 周一提交（12-07）」预计在 **12-08（周二）02:30** 一次性可见（合并组），须逐篇核 `published` 以区分提交日，禁止把整组标成「12-07 当日新论文」。

> 历史警示：memory 的「下次必读」只是预测，已被多次证伪（11-21 周六实际有 11-20 组可处理、11-24 周二实际是 11-23 周一组、12-05 预测「12-05 组已释放」实际未释放）。**判路径一律先看 listing `newest`，不看星期几。**

## 四、文献库最新前沿参考（12-04 公告批次 · 74 篇 · 非当日新拉取）

下两表为 12-05 运行处理的批次（主批 {M} 篇 {SM}S/{AM}A/{BM}B/{CM}C + backfill-1205 {B} 篇 {SB}S/{AB}A/{BB}B/{CB}C），完整 7 维表见 [papers/daily/2026-12-07/7dim-table.md](../papers/daily/2026-12-07/7dim-table.md)。

### 4.1 该批 Top10（定稿，门② 6 赛道未回补）

{T10}

> 门② 记录：该批定稿 Top10 覆盖 **6 赛道**（重建与SLAM 3 · 世界模型与仿真 2 · 感知与认知 2 · 内容生成 1 · 空间计算与UI 1 · 神经渲染 1），**纯值即达 ≥5，未回补**。
> 档位：`heavy_day_raw=true`（4.50 ≥ 4.500）但 **margin +0.000 < 0.05** → `blockbuster=false` → **不授 S**；4.50（SLAM3R-V2）与 4.20（WorldPrism）**均记 A**，前者标 A†（达 S 线）。

### 4.2 全量（74 篇，按加权分降序）

{TBL}

## 五、覆盖度校验（第 6 步）

| 关 | 本日状态 | 说明 |
|---|---|---|
| 门① 最大 Jaccard < 0.62 | **不适用** | 0 候选，无本批集合可比 |
| 门② Top10 覆盖 ≥5 赛道 | **不适用** | 无新 Top10；上一批（12-05）纯值 **6 赛道**、未回补 |
| 门③ 价值天花板 | **仅现算基线** | 窗口 [{LO}, {HI})、**{NW} 条入窗**、Top10 均分 **{MEAN}**；今日无候选 → `today_max=null`、`margin=null`、`heavy_day_raw=blockbuster=s_awarded=false` |

### 5.1 门③ 库内 Top10（现算，供下一批对照）

{LIB}

> 均分 **{MEAN}**，较上一批（12-05 记录 **{PREV}**）**降 {ABS_DELTA}**：窗口滑动后出窗 `2611.06817`（4.57，11-11 批）、入窗 `2612.00969`（4.43，12-03 批）→ 差值 −0.14 / 10 = −0.014。**每日必须现算**，下一批（12-08）勿沿用 {MEAN}。

## 六、残差复核（第 3.5 步）

- 状态日无新增 `data/nonxr_1207.json`，`residual_scan.py` **未执行**，不生成 `data/residual_1207.json`（**不为消 N/A 补造**）。
- 上一真实批（12-05）rate = **{RATE}%（{NF}/{NS}）**，分赛道：{TRACKS}。
- 近批 rate 序列：12-02 **3.35%** · 12-03 **3.06%** · 12-04 **4.03%** · 12-05 **{RATE}%**；距 12% 上报阈值仍远，**不触发连续超标计数**（连续 3 日 >12% 才上报）。
- 12-05 批残差采纳 **13 篇**（主要来自「世界模型与仿真」10 条报警中的 5 条），属语义缺口而非词表缺口，**不扩词表**。

## 七、附录

### 7.1 证据等级分布（前沿参考 74 篇）

| 等级 | 篇数 |
|---|---|
| L0 / FULL | {E0} |
| L1 / FULL | {E1} |
| L1 / PARTIAL | {E2} |
| ABSTRACT_ONLY | 0 |

### 7.2 失败 / 降级清单

| 项 | 状态 |
|---|---|
| 对账 7/7 分类 | 成功，exit 0 |
| RSS 七分类 | 空源（`WROTE=0 OK_CATS=7/7`），非故障 |
| API 双主机 | 均 200 |
| abs 单篇抽检 | 3/3 200，含 Abstract |
| 上一公告组摘要覆盖 | 540/540 = 1.0000 |
| 全文抓取 | 本日未执行（0 候选） |
| 总索引维护 | 五处齐（文献库行 / 最后更新行 / 速查入口 / 批次表行 / 状态注记），新增 12-07 状态行 |

### 7.3 产物清单

| 产物 | 路径 |
|---|---|
| 状态报告 | `reports/XR-Daily-Report-2026-12-07.md` |
| 前沿参考 7 维表（74 篇） | `papers/daily/2026-12-07/7dim-table.md` |
| 运行日志 | `papers/daily/2026-12-07/run_log.md` |
| 对账数据 | `data/audit_1207_days.json`、`audit_1207_alldays.json`、`newday_1207.json`、`missed_prev_1207.json`、`missed_new_1207.json`、`missed_xr_1207.json` |
| 门③ 留痕 | `data/gates_1207.json` |
| 多源互证 | `scripts/probe_1207.py` → `data/probe_1207.json`；`scripts/probe_listing_1207.py` → `data/probe_listing_1207.json` |

### 7.4 诚实口径汇总

1. 本日**没有可处理的公告日**，不产生批次号，不评新稿。
2. 前沿参考 74 篇**均为 12-05 运行已评分内容**，非本日新拉取；证据等级与档位沿用该批，未重新判定。
3. 门③ **{MEAN}** 为基线值，仅用于下一批校准，不构成任何「重磅日」判断。
4. 无 S 级、无 Top10 更新、无 registry 变更、无新笔记。
"""

doc = (doc.replace("{MEAN}", str(g3["top10_mean"]))
          .replace("{LO}", g3["window_lo"]).replace("{HI}", g3["window_hi"])
          .replace("{NW}", str(g3["in_window"]))
          .replace("{NEWEST}", " / ".join(newest_set))
          .replace("{SLOTS}", str(slots)).replace("{ACATS}", acats)
          .replace("{ZERO_DESC}", "7/7 分类一致" if cats_new_all_zero else "存在非零分类，需复核")
          .replace("{CB}", " / ".join(cb_set)).replace("{PW}", " / ".join(pw_set))
          .replace("{CR}", " / ".join(cr_set))
          .replace("{EXPORT}", str(probe["api_hosts"]["export"]["http"]))
          .replace("{PRIMARY}", str(probe["api_hosts"]["primary"]["http"]))
          .replace("{FRONTIER}", probe["cscv_frontier"][0] if probe["cscv_frontier"] else "N/A")
          .replace("{D05}", str(api_tot["20261205"])).replace("{D06}", str(api_tot["20261206"]))
          .replace("{D07}", str(api_tot["20261207"]))
          .replace("{ABSOK}", str(abs_ok))
          .replace("{T10}", chr(10).join(t10)).replace("{TBL}", chr(10).join(tbl))
          .replace("{LIB}", chr(10).join(lib_tbl))
          .replace("{PREV}", str(g3["prev_top10_mean"]))
          .replace("{ABS_DELTA}", "%.3f" % abs(delta))
          .replace("{RATE}", str(round(resid["rate"] * 100, 2)))
          .replace("{NF}", str(resid["n_flagged"])).replace("{NS}", str(resid["n_scanned"]))
          .replace("{TRACKS}", "；".join("%s %d" % (k, v) for k, v in resid["by_track"].items()))
          .replace("{E0}", str(ev[("L0", "FULL")])).replace("{E1}", str(ev[("L1", "FULL")]))
          .replace("{E2}", str(ev[("L1", "PARTIAL")]))
          .replace("{M}", str(len(main))).replace("{B}", str(len(bf)))
          .replace("{SM}", str(gcnt_main["S"])).replace("{AM}", str(gcnt_main["A"]))
          .replace("{BM}", str(gcnt_main["B"])).replace("{CM}", str(gcnt_main["C"]))
          .replace("{SB}", str(gcnt_bf["S"])).replace("{AB}", str(gcnt_bf["A"]))
          .replace("{BB}", str(gcnt_bf["B"])).replace("{CB}", str(gcnt_bf["C"])))
io.open("reports/XR-Daily-Report-2026-12-07.md", "w", encoding="utf-8").write(doc)
print("written", len(doc), "chars; rows", len(rows), "main", len(main), "bf", len(bf), "top10", len(top10))
print("newest_set", newest_set, "slots", slots, "api", api_tot, "abs_ok", abs_ok)
print("leftover placeholders:", [t for t in ("{MEAN", "{T10}", "{TBL}", "{E0}", "{SLOTS}") if t in doc])
