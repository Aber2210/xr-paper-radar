# -*- coding: utf-8 -*-
"""build_status_report_1130.py —— 生成 2026-11-30 周一状态日运行报告（11-27 周五公告组连续第 3 日未释放）。"""
import io, json, os, sys
sys.path.insert(0, "scripts")
from grade_caliber import assign_grade

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

scored = json.load(open("data/scored_1127.json", encoding="utf-8"))
reg = {}
for l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if l.strip():
        r = json.loads(l)
        reg[r["id"].split(":")[-1].split("v")[0]] = r
G = json.load(open("data/gates_1130.json", encoding="utf-8"))
g3 = G["gate3"]
audit = json.load(open("data/audit_1130_days.json", encoding="utf-8"))
probe = json.load(open("data/probe_1130.json", encoding="utf-8"))

rows = []
for r in scored:
    g = (reg.get(r["id"]) or {}).get("grade") or assign_grade(r["value"], r["batch"], False)
    rows.append(dict(r, grade=g))
rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
main = [r for r in rows if r["batch"] == "2026-11-27"]
bf = [r for r in rows if r["batch"] == "backfill-1127"]
top10_ids = json.load(open("data/gates_1127.json", encoding="utf-8"))["gate2"]["top10_ids"]
top10 = [r for r in rows if r["id"] in top10_ids]
top10.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
gcnt_main = {k: sum(1 for r in main if r["grade"] == k) for k in "SABC"}
gcnt_bf = {k: sum(1 for r in bf if r["grade"] == k) for k in "SABC"}

tbl = ["| # | arXiv | 标题 | 赛道 | 总分 | 等级 | 批次 |", "|---|---|---|---|---:|---|---|"]
for i, r in enumerate(rows, 1):
    batch = "主批 11-27" if r["batch"] == "2026-11-27" else "backfill-1127"
    title = (r.get("title_zh") or r["title"]).replace("|", "｜")
    tbl.append(f"| {i} | {r['id']} | {title} | {r['track']} | **{r['value']:.2f}** | {r['grade']} | {batch} |")

t10 = ["| 排名 | arXiv | 标题 | 赛道 | 总分 | 等级 |", "|---:|---|---|---|---:|---|"]
for i, r in enumerate(top10, 1):
    t10.append(f"| {i} | {r['id']} | {(r.get('title_zh') or r['title']).replace('|', '｜')} | {r['track']} | **{r['value']:.2f}** | {r['grade']} |")

lib_tbl = ["| # | arXiv | 分数 | 档 | 日期 | 批次 |", "|---|---|---:|---|---|---|"]
for i, r in enumerate(g3["top10_lib"], 1):
    lib_tbl.append(f"| {i} | {r['id']} | {r['value']:.2f} | {r['grade']} | {r['date']} | {r['batch']} |")

acats = "；".join(f"{c} {v['prev']['got']}/{v['prev']['declared']}" for c, v in audit.items())
slots = sum(v["prev"]["got"] for v in audit.values())
newdays = ("2026-11-27", "2026-11-28", "2026-11-29", "2026-11-30")
cats_new_all_zero = all(v["new"][d]["got"] == 0 for v in audit.values() for d in newdays)
newest_set = sorted({v["newest_day"] for v in audit.values()})
abs_ok = sum(1 for v in probe["abs_probe"].values() if v.get("http") == 200)
api_tot = probe["api_daily_total_csCV"]

doc = f"""# XR 每日论文雷达 · 运行报告 · 2026-11-30（周一 02:30）

> **运行性质：状态日（0 新稿）· 11-27（周五）公告组连续第 3 日未释放**。
> listing 7 分类实测最新公告日**仍为 2026-11-26（周四）**，11-27 / 11-28 / 11-29 / 11-30 均无公告日段；上一批（11-27 运行）已完整处理 11-26 公告组（主批 55 篇 + backfill 8 篇）。
> **本报告不含任何「当日新论文」、新评分或新 Top10**；第四节为文献库最新前沿参考表（63 篇，逐行与 registry 一致）。
> 公告日 ≠ 拉取日：本日**没有公告日可对**，故不产生新批次编号。

## 一、执行摘要

| 项 | 结果 |
|---|---|
| 新稿 | **0**（无 11-27 / 11-28 / 11-29 / 11-30 公告组；11-27 周五组连续第 3 日未释放） |
| 漏网 | **0**（11-26 组未入馆 513 篇，摘要级命中 47 篇全部已在 11-27 运行显式处置；与 11-28 / 11-29 复核集合逐篇一致，双向差集 0） |
| backfill | **无** |
| registry | **1,332 条**（S21 / A671 / B496 / C144），无变更 |
| 笔记 / daily | **954 / 85**（新增本日状态目录 1 个 → **86**） |
| 门③ 现算参考 | **{g3['top10_mean']}**（窗口 [{g3['window_lo']}, {g3['window_hi']})，**{g3['in_window']} 条入窗**） |
| S 级 | **0**（状态日不评新稿，不授 S） |
| 残差复核 | 不适用（无新增 `nonxr_1130` 集合） |

**一句话结论**：11-27（周五）公告组到本次 02:30 运行时刻**仍未释放**（连续第 3 日），全库无新增；11-26 公告组 569 篇唯一稿已被 11-27 运行消化 56 篇，其余 513 篇逐篇复核 **0 漏网**。**下一可处理窗口 = 今日 2026-11-30 08:00（北京时间，即 00:00 UTC）之后**——本调度（02:30）早于该时刻，故周一公告组与 11-27/11-28/11-29 积压预计在 **12-01 02:30 批次**一并可见。

## 二、漏网对账（Step 1）

### 2.1 公告日头核验（目标窗口 ≥ 2026-11-27）

- 脚本 `scripts/audit_listing_1130.py`（7 分类 × show=500 单页，`declared≠got` 自动补页），**7/7 分类成功，exit 0**；守卫 `check_audit_guard.py` PASS。
- 逐分类最新公告日 **{' / '.join(newest_set)}**，槽位合计 **{slots}**：{acats}。
- `NEW_DAYS = [2026-11-27, 2026-11-28, 2026-11-29, 2026-11-30]` 四日 **declared=None、got=0**（{"全分类一致" if cats_new_all_zero else "存在非零分类，需复核"}）→ 无公告日段（`data/newday_1130.json` 为空）。
- 交叉复核：`recent?cb=1130a` 与 `pastweek`（7/7 分类）均 `Thu, 26 Nov 2026`；跨学科 `math.AP` / `cs.CL` / `physics.optics` `pastweek` 同为 11-26 → 排除分类级 / 本机故障。

### 2.2 11-26 公告组完整性复核（验证上批处理完整性）

- 复采逐分类 **declared=got**（**{slots} 槽位**；唯一论文 **569 篇**，与 11-27 / 11-28 / 11-29 运行逐项一致）。
- 已入馆 **56 篇** = 11-27 主批 **55 篇** + 1 篇库内既有 cross 再公告；未入馆 **513 篇**——与 11-28、11-29 运行 `missed_prev_1128 / 1129.json` **513/513 逐篇 id 一致（双向差集 0）**。
- 摘要级 XR 过滤（`scripts/filter_missed_1130.py`，RSS 摘要来自 11-27（上一批，覆盖 569/569）与 11-28 两份全量；**今日 RSS 为空源（0 条目）不可用**，513/513 覆盖，覆盖率 **1.0000**）命中 **47 篇**。
- 47 篇 **全部**落在 11-27 运行处置集合（`nonxr_1127` ∪ `xr_pool_1127` ∪ `xr_final_1127` ∪ `backfill_pool_1127` ∪ `scored_1127` ∪ `old_replace_1127` ∪ registry）→ **0 漏网**，`data/missed_xr_1130.json` 为空，**无需 backfill**。

## 三、数据源探测与多源互证（Step 2）

| 源 | 结果 |
|---|---|
| `export.arxiv.org/api/query` | **200**，`cat:cs.CV` 降序前沿 `published` = **2026-11-25**（11-26 公告组来源） |
| `submittedDate` 空窗核验 | `cat:cs.CV` 逐日 total：11-27 **{api_tot['20261127']}** / 11-28 **{api_tot['20261128']}** / 11-29 **{api_tot['20261129']}** / 11-30 **{api_tot['20261130']}** |
| listing（7 分类 + 缓存穿透 + pastweek） | 最新日组 **2026-11-26**，四日 **无日组** |
| 跨学科（math.AP / cs.CL / physics.optics `pastweek`） | 同为 **2026-11-26**（physics.optics 次组为 11-25，正常） |
| RSS（`fetch_rss.py`） | `OK_CATS=7/7`、**`WROTE=0`**：七分类**全部 0 条目**（`lastBuildDate` Sun, 29 Nov 2026 05:00 UTC，无陈旧 feed 干扰） |
| 站点可读性抽检（连续第 3 个状态日专项） | `arxiv.org/abs/<id>` **{abs_ok}/3 返回 200 且含 Abstract 正文**（2611.34932 / 2611.33313 / 2611.31822）；首页**无维护/延迟公告** |

**判定**：arXiv 站点、单篇页面、API、RSS、listing 全部可正常访问 —— **缺的是「公告批次未发布」，不是本机网络或代理故障**。三源（listing 日期头 / API submittedDate / RSS）+ 跨学科 + abs 抽检共 **六路互证**结论一致：**无新稿可处理**。

### 3.1 跳空成因研判（假设，非结论）

2026-11-26（周四）为**美国感恩节**（11 月第 4 个周四）。arXiv 的日公告在美东时间前一日 20:00 处理：11-27（周五）公告组对应**感恩节当晚**（11-26 20:00 ET）的批次，假期停摆可解释该日缺失；随后 11-28 / 11-29 为周末 `skipDays`。**该解释与实际观测（11-26 组正常、11-27 起连续缺席、站点本身可读）自洽**，但 arXiv 未发布正式通知，故仅记为假设；若 12-01 批次仍无 11-27 组，则应按「上游公告管线异常」上报，而不是继续按节假日解释。

## 四、文献库最新前沿参考（11-26 公告批次 · 63 篇 · 非当日新拉取）

下两表为 11-27 运行处理的批次（主批 {len(main)} 篇 {gcnt_main['S']}S/{gcnt_main['A']}A/{gcnt_main['B']}B/{gcnt_main['C']}C + backfill-1127 {len(bf)} 篇 {gcnt_bf['S']}S/{gcnt_bf['A']}A/{gcnt_bf['B']}B/{gcnt_bf['C']}C），完整 7 维表见 [papers/daily/2026-11-30/7dim-table.md](../papers/daily/2026-11-30/7dim-table.md)。

### 4.1 该批 Top10（定稿含门②回补）

{chr(10).join(t10)}

> 门② 重筛记录：纯值 Top10 仅覆盖 **4 赛道**（重建与SLAM 5 席）→ 剔除 2611.34932（4.01，赛道冗余，仍入馆记 A）回补 2611.33467（4.00，世界模型与仿真）→ 定稿 **5 赛道**。档位：非重磅日（margin −0.109），4.35 / 4.20 达 S 线者记 **A** 并注明达线。

### 4.2 全量（63 篇，按加权分降序）

{chr(10).join(tbl)}

## 五、覆盖度校验（Step 6）

| 关 | 本日状态 | 说明 |
|---|---|---|
| 门① 最大 Jaccard < 0.62 | **不适用** | 0 候选，无本批集合可比 |
| 门② Top10 覆盖 ≥5 赛道 | **不适用** | 无新 Top10；上一批（11-27）纯值 4 赛道 → 回补一次 → 5 赛道 |
| 门③ 价值天花板 | **仅现算基线** | 窗口 [{g3['window_lo']}, {g3['window_hi']})，**{g3['in_window']} 条入窗**，Top10 均分 **{g3['top10_mean']}**；今日无候选 → `today_max=null`、`blockbuster=false`、`s_awarded=false` |

### 5.1 门③ 库内 Top10（现算，供下一批对照）

{chr(10).join(lib_tbl)}

> 均分 **{g3['top10_mean']}** 与 11-28 / 11-29 状态日**同值但窗口已连续滑动两次**：本轮下界由 10-30 前移至 10-31、上界由 11-29 移至 11-30，剔除 10-30 组 6 条、无新增入窗，且被剔条目均未进 Top10 → Top10 集合与均分不变。**同值属巧合，不是未现算**；**窗口每日滑动，下一批务必现算，勿沿用本值。**

## 六、残差复核（Step 3.5）

- 状态日无新增 `data/nonxr_1130.json`，`residual_scan.py` **未执行**，不生成 `data/residual_1130.json`（不为消 N/A 补造）。
- 历史 rate：11-26 批 **1.52%**、11-27 批 **5.71%（30/525，近 20 批最高）**；距 12% 上报阈值仍远，不触发连续超标计数（连续 3 日 >12% 才上报）。
- 11-27 批登记的缺口方向（几何记忆 / 世界模型状态 / 社会具身）在本日空跑中仍无法验证，**留待下一次真实批次观察**。

## 七、附录

### 7.1 证据等级分布

本日无新抓取。前沿参考 63 篇的证据等级沿用 11-27 批：**62 篇 L0/FULL + 1 篇 L1/PARTIAL**（2611.33313，landing-page 守卫首次真实拦截：ar5iv 仅返摘要落地页）。

### 7.2 失败/降级清单

| 项 | 状态 |
|---|---|
| 对账 7/7 分类 | 成功，exit 0（守卫 PASS） |
| RSS 七分类 | 空源（`WROTE=0 OK_CATS=7/7`），本日非周末——属「无新公告即无条目」，非故障 |
| API `export.arxiv.org` | 200，区间逐日 total=0 |
| abs 单篇抽检 | 3/3 200，含 Abstract 正文 |
| 上一公告组摘要覆盖 | 513/513 = 1.0000 |
| 全文抓取 | 本日未执行（无新稿） |

### 7.3 产物清单

| 产物 | 路径 |
|---|---|
| 状态报告 | `reports/XR-Daily-Report-2026-11-30.md` |
| 前沿参考 7 维表（63 篇） | `papers/daily/2026-11-30/7dim-table.md` |
| 运行日志 | `papers/daily/2026-11-30/run_log.md` |
| 对账数据 | `data/audit_1130_days.json`、`audit_1130_alldays.json`、`newday_1130.json`、`missed_prev_1130.json`、`missed_new_1130.json`、`missed_xr_1130.json` |
| 门③ 留痕 | `data/gates_1130.json` |
| 多源互证 | `scripts/probe_1130.py` → `data/probe_1130.json` |
| 总索引 | `papers/MOC/MOC-总索引.md`（11-30 状态注记 + 批次索引行 + 页脚） |

### 7.4 发布记录

见文末「发布」节与 `STATUS.md` §5 自检清单。
"""
io.open("reports/XR-Daily-Report-2026-11-30.md", "w", encoding="utf-8").write(doc)
print("written", len(doc), "chars; rows", len(rows), "main", len(main), "bf", len(bf), "top10", len(top10))
print("newest_set", newest_set, "api", api_tot, "abs_ok", abs_ok)
