# -*- coding: utf-8 -*-
"""build_status_table_1207.py —— 生成 2026-12-07 状态日的 7 维前沿参考表 + run_log。

状态日无新稿：整表为「文献库最新前沿参考（12-05 运行处理的 12-04 公告批次：主批 68 + backfill 6）」，
表头必须含 `#` 与 `arXiv` 两列（build_frontend._parse_rows 以 arXiv 列取 ID 锚点，缺列会让批次卡表内=0）。
"""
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

HEAVY = False  # 12-05 批非重磅日（4.50 vs 4.500，margin +0.000、blockbuster=false），未授予 S
rows = []
for r in scored:
    rid = r["id"]
    g = (reg.get(rid) or {}).get("grade") or assign_grade(r["value"], r["batch"], HEAVY)
    calc = assign_grade(r["value"], r["batch"], HEAVY)
    assert g == calc, "%s registry=%s calc=%s" % (rid, g, calc)
    rows.append(dict(r, grade=g))
rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))

main = [r for r in rows if r["batch"] == "2026-12-05"]
bf = [r for r in rows if r["batch"] == "backfill-1205"]
gcnt_main = {k: sum(1 for r in main if r["grade"] == k) for k in "SABC"}
gcnt_bf = {k: sum(1 for r in bf if r["grade"] == k) for k in "SABC"}
ev = collections.Counter((r.get("level"), r.get("evidence")) for r in rows)

head = """# 7 维度对比表 · 2026-12-07（文献库最新前沿参考，非当日新拉取）

> ⚠️ 说明：本运行日（周一 2026-12-07 02:30）经漏网对账 + 六源互证核验，**无新增可处理论文**——
> ① listing 7 分类（cs.CV / cs.GR / cs.HC / cs.MM / cs.RO / cs.AI / eess.IV）最新公告日**仍为 2026-12-04（周五）**，**无 12-05 / 12-06 / 12-07 公告日组**——12-05 / 12-06 为 arXiv `skipDays` 周末节律，12-07 组按公告时刻（00:00 UTC = 08:00 北京时间）尚未释放；缓存穿透与 `pastweek`、跨学科复核一致；
> ② API `export.arxiv.org` / `arxiv.org` 双主机 **200**，`cat:cs.CV` 降序前沿 `published` = **2026-12-03**；`cat:cs.CV AND submittedDate:[20261205 TO 20261207]` 逐日命中 **0 篇**；
> ③ RSS `OK_CATS=7/7`、**`WROTE=0`**：七分类**全部 0 条目**（周末 skipDays 后的周一凌晨空源，无陈旧 feed 干扰）；
> ④ 12-04 公告组（上批）完整性复采：逐分类 **declared=got**（CV 292/GR 15/HC 23/MM 5/RO 127/AI 285/IV 15 = **762 槽位**），未入馆 **540 篇**（= 608 篇唯一 − 68 已入馆），与 12-05 / 12-06 运行口径逐项一致；摘要级 XR 过滤（540/540 有 RSS 摘要，覆盖率 **1.0000**）命中 **42 篇**，全部落在 12-05 运行显式处置集合（nonxr_1205 ∪ xr_pool_1205 ∪ xr_final_1205 ∪ backfill_pool_1205 ∪ scored_1205 ∪ old_replace_1205 ∪ rejected_1205 ∪ registry）→ **0 漏网、无 backfill**。
> ⑤ 系统可用性加证（连续状态日惯例）：`arxiv.org/abs/<id>` 单篇抽检 **3/3 返回 200 且含 Abstract 正文**（`2612.05911` / `2612.04777` / `2608.00931`），站点正常可读。
> 下表为**文献库最新前沿（12-05 运行处理的 12-04 公告批次：主批 {M} 篇 + backfill-1205 {B} 篇）的 7 维参考表**，供查阅，**非「当日新论文」对比表**。

> 维度与权重固定：`Value = 0.20·IMP + 0.20·NOV + 0.15·TEC + 0.15·EXP + 0.15·PER + 0.08·TRL + 0.07·REP`；分档：S≥4.20 且 blockbuster / A 3.60–4.20 / B 3.00–3.60 / C<3.00

> 拉取窗口：无（状态日；最新公告日 2026-12-04，已由 12-05 运行完整处理，本日复核 0 漏网）

## 前沿参考（公告日 2026-12-04 · 12-05 运行处理：主批 {M} 篇 {SM}S/{AM}A/{BM}B/{CM}C + backfill-1205 {B} 篇 {SB}S/{AB}A/{BB}B/{CB}C）

| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 批次 | 证据 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
"""
head = head.replace("{M}", str(len(main))).replace("{B}", str(len(bf)))
head = head.replace("{SM}", str(gcnt_main["S"])).replace("{AM}", str(gcnt_main["A"]))
head = head.replace("{BM}", str(gcnt_main["B"])).replace("{CM}", str(gcnt_main["C"]))
head = head.replace("{SB}", str(gcnt_bf["S"])).replace("{AB}", str(gcnt_bf["A"]))
head = head.replace("{BB}", str(gcnt_bf["B"])).replace("{CB}", str(gcnt_bf["C"]))

lines = [head]
for i, r in enumerate(rows, 1):
    s = r["scores"]
    title = (r.get("title_zh") or r["title"]).replace("|", "｜")
    batch = "主批 2026-12-05" if r["batch"] == "2026-12-05" else "backfill-1205"
    lines.append(
        "| %d | [%s](https://arxiv.org/abs/%s) | %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s | %s | %s |\n"
        % (i, r["id"], r["id"], title, r["track"],
           s["IMP"], s["NOV"], s["TEC"], s["EXP"], s["PER"], s["TRL"], s["REP"],
           r["value"], r["grade"], batch, r.get("evidence", "FULL")))
lines.append("\n> 档位口径：12-05 批为**非重磅日**（当日最高 4.50 vs 库内近 30 天 Top10 均分 4.500，margin **+0.000**、`heavy_day_raw=true` 但 `blockbuster=false`——按 §7 的 0.05 差值门槛属**险过**，不得宣称重磅），"
             "按档位口径不授予 S——4.50（SLAM3R-V2）**记 A 并标注 A†（达 S 线）**；backfill-1205 不参与重磅日判定，最高 4.15 亦记 A。本日无新评分，档位与 registry 逐行一致。\n")
os.makedirs("papers/daily/2026-12-07", exist_ok=True)
io.open("papers/daily/2026-12-07/7dim-table.md", "w", encoding="utf-8").write("".join(lines))

# ---------------- run_log ----------------
G = json.load(open("data/gates_1207.json", encoding="utf-8"))
g3 = G["gate3"]
probe = json.load(open("data/probe_1207.json", encoding="utf-8"))
mis = json.load(open("data/missed_prev_1207.json", encoding="utf-8"))
mx = json.load(open("data/missed_xr_1207.json", encoding="utf-8"))
audit = json.load(open("data/audit_1207_days.json", encoding="utf-8"))
resid = json.load(open("data/residual_1205.json", encoding="utf-8"))

log = """# 运行日志 · 2026-12-07（周一 02:30 · 状态日 · 0 新稿）

## 0. 结论

- **新稿 0 篇**；**漏网 0 篇**；**无 backfill**；**无新评分 / 无新 Top10 / 不授 S**。
- 状态类型：`status_day_no_announcement` —— 12-05 / 12-06 为 arXiv `skipDays`（周末节律），12-07 组按公告时刻（00:00 UTC = 08:00 北京时间）尚未释放；本调度 02:30 早于该时刻 5.5 小时。
- registry 维持 **1,700**（S24 / A894 / B603 / C179）；笔记 **1,287**；daily 97 → **98**；MOC 维持 **80**（状态日不新增当日 MOC，与 11-22 / 11-28 / 11-29 / 11-30 / 12-06 五次状态日惯例一致，批次表以「—」占位、内容并入总索引状态注记）。

## 1. 漏网对账（第 1 步）

- 脚本 `scripts/audit_listing_1207.py`：7 分类 × `show=500` 单页 + `declared!=got` 自动补页，**7/7 成功、exit 0**（守卫口径：分类不全即 exit 2，不写 missed）。
- 逐分类最新公告日：{NEWEST}。
- 槽位合计 **{SLOTS}**，逐分类 `declared=got` 全部对上 → 12-04 组采集完整（与 12-05 / 12-06 两次复采逐项一致）。
- `NEW_DAYS = [2026-12-05, 2026-12-06, 2026-12-07]` 三日 **declared=None / got=0**（7/7 分类一致）→ `data/newday_1207.json` 为空。
- 12-04 组未入 registry **{MIS} 篇**；摘要级过滤（`scripts/filter_missed_1207.py`）覆盖率 **540/540 = 1.0000**，摘要/标题级命中 **42 篇全部已在上批处置** → `data/missed_xr_1207.json` 空（{MX} 条）→ **0 漏网**。

> 摘要来源：`data/raw/2026-12-04_all.jsonl`（859 条）+ `2026-12-05_all.jsonl`（842 条）。**今日 RSS 为空源，不可用**（0 字节 / 0 条目）。

## 2. 数据源探测（第 2 步）

| 源 | 结果 |
|---|---|
| `export.arxiv.org` | {EXPORT} |
| `arxiv.org/api/query` | {PRIMARY} |
| `cat:cs.CV` 前沿 `published` | {FRONTIER}（5 条一致） |
| `submittedDate` 12-05 / 12-06 / 12-07（cs.CV） | {D05} / {D06} / {D07} |
| RSS（`fetch_rss.py`） | `WROTE=0 OK_CATS=7/7`（七分类全空源） |
| abs 抽检 | 3/3 200 且含 Abstract |

## 3. 甄别 / 残差复核（第 3、3.5 步）

- 本日 0 候选，无 `data/nonxr_1207.json` 生成 → **残差复核不适用**（未生成 `data/residual_1207.json`，不为消项补造）。
- 历史 rate 供参考：12-05 批 **{RATE}%**（{NF}/{NS}）、12-04 批 4.6%、12-03 批 3.7%；距 12% 上报阈值仍远，不扩词表。

## 4. 全文抓取（第 4 步）

- 未执行（0 候选）。前沿参考 74 篇证据沿用 12-05 批：**72 篇 FULL（L0 71 + L1 1）+ 2 篇 PARTIAL**。

## 5. 覆盖度三关（第 6 步）

| 关 | 本日状态 | 说明 |
|---|---|---|
| 门① 最大 Jaccard < 0.62 | **不适用** | 0 候选 |
| 门② Top10 覆盖 ≥5 赛道 | **不适用** | 无新 Top10；上一批 12-05 为 **6 赛道**（未回补） |
| 门③ 价值天花板 | **仅现算基线** | 窗口 [{LO}, {HI})、**{NW} 条入窗**、Top10 均分 **{MEAN}**；`today_max/margin=null`、`heavy_day_raw/blockbuster/s_awarded=false` |

门③ 滑动说明：窗口上界 12-06 → 12-07、下界 11-06 → 11-07。出窗 `2611.06817`（4.57，11-11 批）、入窗 `2612.00969`（4.43，12-03 批）→ 均分 **4.507 → {MEAN}（{DELTA}）**。**每日必须现算，勿沿用本值。**

## 6. 失败 / 降级清单

| 项 | 状态 |
|---|---|
| 对账 7/7 | 成功 exit 0 |
| RSS 7/7 | 空源（周末 skipDays 后的周一凌晨节律，非故障） |
| API 双主机 | 200 |
| 全文抓取 | 未执行（0 候选） |
| 总索引维护 | 五处齐（文献库行 / 最后更新行 / 速查入口 / 批次表行 / 状态注记），另加 12-07 状态行 |
"""
log = (log.replace("{NEWEST}", " / ".join("%s=%s" % (c, v["newest_day"]) for c, v in audit.items()))
          .replace("{SLOTS}", str(sum(v["prev"]["got"] for v in audit.values())))
          .replace("{MIS}", str(len(mis)))
          .replace("{MX}", str(len(mx)))
          .replace("{EXPORT}", str(probe["api_hosts"]["export"]["http"]))
          .replace("{PRIMARY}", str(probe["api_hosts"]["primary"]["http"]))
          .replace("{FRONTIER}", probe["cscv_frontier"][0] if probe["cscv_frontier"] else "N/A")
          .replace("{D05}", str(probe["api_daily_total_csCV"]["20261205"]))
          .replace("{D06}", str(probe["api_daily_total_csCV"]["20261206"]))
          .replace("{D07}", str(probe["api_daily_total_csCV"]["20261207"]))
          .replace("{RATE}", str(round(resid["rate"] * 100, 2)))
          .replace("{NF}", str(resid["n_flagged"]))
          .replace("{NS}", str(resid["n_scanned"]))
          .replace("{LO}", g3["window_lo"])
          .replace("{HI}", g3["window_hi"])
          .replace("{NW}", str(g3["in_window"]))
          .replace("{MEAN}", str(g3["top10_mean"]))
          .replace("{DELTA}", ("+%.3f" % (g3["top10_mean"] - g3["prev_top10_mean"]))))
io.open("papers/daily/2026-12-07/run_log.md", "w", encoding="utf-8").write(log)

print("rows", len(rows), "main", len(main), "bf", len(bf))
print("grades main", gcnt_main, "bf", gcnt_bf)
print("evidence", dict(ev))
print("max", rows[0]["value"], rows[0]["id"], rows[0].get("title_zh"))
print("g3", g3["top10_mean"], "prev", g3["prev_top10_mean"], "inwin", g3["in_window"])
