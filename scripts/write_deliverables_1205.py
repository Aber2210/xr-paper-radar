# -*- coding: utf-8 -*-
"""2026-12-05 产物：7 维表 / scored.md / run_log / 原子笔记 / MOC / registry 幂等追加。

口径要点（不可改写）：
- 公告日 2026-12-04（周五）≠ 拉取日 2026-12-05（周六 02:30）。
- 12-05 组截至 02:30 未释放（早于 08:00 北京时间），故本次只处理 12-04 单日公告组：
  762 槽位 / 608 篇唯一（7 分类 show=500，declared=got）。
- 主批 55 新 + 残差采纳 13 = 68 + backfill 6 = 74。
- 三关：门① 0.273 / 门② 6 赛道（未回补）/ 门③ 4.50 vs 4.500（margin 0.000，heavy_raw=true、blockbuster=false）→ 无 S。
- C 级 5 篇仅入馆，不写笔记。
"""
import collections
import glob
import io
import json
import os
import re
import shutil
import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
DATE, MMDD, ANN = "2026-12-05", "1205", "2026-12-04"

D = json.load(open(f"data/scored_{MMDD}.json", encoding="utf-8"))
G = json.load(open(f"data/gates_{MMDD}.json", encoding="utf-8"))
RES = json.load(open(f"data/residual_{MMDD}.json", encoding="utf-8"))
REJ = json.load(open(f"data/rejected_{MMDD}_labeled.json", encoding="utf-8"))
DIG = {}
for f in sorted(glob.glob(f"data/digest_{MMDD}_g*.json")) + [f"data/digest_{MMDD}_bf.json"]:
    for r in json.load(open(f, encoding="utf-8")):
        DIG[r["id"]] = r
assert len(DIG) == 74, len(DIG)
assert len(D) == 74, len(D)
assert not [p["id"] for p in D if p["id"] not in DIG]

TOP10 = G["top10"]
MAIN = [p for p in D if not p["batch"].startswith("backfill")]
BF = [p for p in D if p["batch"].startswith("backfill")]
MAIN.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
BF.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))

DIMS = ["IMP", "NOV", "TEC", "EXP", "PER", "TRL", "REP"]
g1, g2, g3 = G["gate1"], G["gate2"], G["gate3"]
SLOTS, UNIQ = G["audit"]["announce_slots"], G["audit"]["announce_unique"]
N_KW = sum(1 for p in MAIN if p.get("recall") == "KW")
N_TITLE = sum(1 for p in MAIN if str(p.get("recall", "")).startswith("TITLE_EXTRA"))
N_RES = sum(1 for p in MAIN if p.get("recall") == "RESIDUAL_ADOPT")
N_NEW = N_KW + N_TITLE
POOL = N_NEW + len(REJ)
RATE = RES["rate"] * 100
GR, GRM = collections.Counter(p["grade"] for p in D), collections.Counter(p["grade"] for p in MAIN)
FULL = [p for p in D if p["evidence"] == "FULL"]
PART = [p for p in D if p["evidence"] == "PARTIAL"]


def line(p, idx):
    cells = [str(idx), p["id"], p["title_zh"].replace("|", "/"), p["track"]]
    cells += [str(p["scores"][d]) for d in DIMS]
    gr = p["grade"] + ("†" if p["value"] >= 4.20 and p["grade"] == "A" else "")
    cells += [f"**{p['value']:.2f}**", gr, p["announce"] or "new", p["evidence"]]
    return "| " + " | ".join(cells) + " |\n"


HDR = ("| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |\n"
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")

os.makedirs(f"papers/daily/{DATE}", exist_ok=True)
os.makedirs(f"papers/daily/backfill-{MMDD}", exist_ok=True)

# ---------- 7dim 主批 ----------
L = [f"# 7 维对比表 · {DATE}（主批 {len(MAIN)} 篇 = {N_NEW} 新 + {N_RES} 残差采纳）\n",
     "权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；"
     "档位 S≥4.20 且 blockbuster / A3.60–4.20 / B3.00–3.60 / C<3.00。",
     f"公告日 {ANN}（周五）≠ 拉取日 {DATE}（周六 02:30）；12-05 组截至 02:30 未释放，本次处理单日组 "
     f"{SLOTS} 槽位 / {UNIQ} 篇唯一。",
     "† = 总分 ≥4.20 但门③ `margin < 0.05`、`blockbuster=false`，按校准关记 A（「达 S 线」而非重磅日，不得对外称重磅工作）。\n",
     f"## 主批（公告日 {ANN}，{len(MAIN)} 篇）\n", HDR]
for i, p in enumerate(MAIN, 1):
    L.append(line(p, i))
open(f"papers/daily/{DATE}/7dim-table.md", "w", encoding="utf-8").writelines([x if x.endswith(chr(10)) else x + chr(10) for x in L])

def first_month(pid):
    """arXiv id 前缀 -> 首发年月（2604.xxxxx -> 2026-04）。RSS 的 published 是 replacement 公告日，不能当首发日。"""
    return "20%s-%s" % (pid[:2], pid[2:4])


# ---------- 7dim backfill ----------
L = [f"# 7 维对比表 · backfill-{MMDD}（{len(BF)} 篇）\n",
     "权重同上；**backfill 永不记 S**（即使 ≥4.20），且不参与当日重磅日判定。",
     f"本批为 {ANN} 公告 RSS 中 `replace` 类再公告的旧稿（RSS 257 条 replace 中 XR 命中 28 条），"
     f"按「XR 核心议题 + 未入馆 + 与当日主线不重复」筛出 {len(BF)} 篇；"
     f"首发月份（按 arXiv id 前缀）**{'、'.join(sorted({first_month(p['id']) for p in BF}))}**；"
     f"RSS `published` 全为 {ANN}，是 replacement 的公告日而非首发日，两列须分开读。\n",
     "| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 首发月 | RSS公告 | 证据 |\n"
     "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"]
for k, p in enumerate(BF, 1):
    cells = [str(k), p["id"], p["title_zh"].replace("|", "/"), p["track"]]
    cells += [str(p["scores"][d]) for d in DIMS]
    cells += [f"**{p['value']:.2f}**", p["grade"], first_month(p["id"]), p["published"] or "—", p["evidence"]]
    L.append("| " + " | ".join(cells) + " |\n")
open(f"papers/daily/backfill-{MMDD}/7dim-table.md", "w", encoding="utf-8").writelines([x if x.endswith(chr(10)) else x + chr(10) for x in L])

# ---------- scored.md ----------
L = [f"# 评分明细与覆盖校验 · {DATE}\n",
     "## 1. 数据源与召回\n",
     f"- listing 7 分类 `show=500`，公告组 {SLOTS} 槽位 / **{UNIQ} 篇唯一**（`declared = got`，7/7 分类无截断）；"
     "listing ⊂ RSS，缺收 **0** → 免 API `id_list`。",
     "- RSS `--no-filter` 去重 **865 条**（`WROTE=865 OK_CATS=7/7`）：new 448 / replace 257 / cross 160；"
     "与上一批 RSS（859 条）做 base_id 比对 `cur_only=842`，确认非陈旧 feed。",
     f"- 摘要级 KW 命中 **68** + 标题级扩展词补扫新增 **29** = 候选池 **{POOL}**，逐篇核摘要剔 "
     f"**{len(REJ)}** → 收录 **{len(MAIN) - N_RES}**（KW {N_KW} + 标题扩展 {N_TITLE}）；"
     f"再经第 3.5 步残差复核采纳 **{N_RES}** → 主批 **{len(MAIN)}**。",
     f"- 第 3.5 步残差复核：扫描 **{RES['n_scanned']}** 条，疑似漏检 **{RES['n_flagged']}** 条（**{RATE:.2f}%**），"
     f"采纳 **{N_RES}** 条。",
     f"- 主批合计 **{len(MAIN)} 篇**；backfill **{len(BF)} 篇**（replace 旧稿，单列）。\n",
     "## 2. 覆盖度三关\n",
     f"- 门① 同质去重：max Jaccard **{g1['max_jaccard']:.3f}**（{g1['pair'][0]} vs 库内 {g1['pair'][1]}，"
     f"阈值 0.62）→ **{'PASS' if g1['pass'] else 'FAIL'}**。",
     f"- 门② 赛道覆盖：Top10 覆盖 **{g2['n_tracks']} 赛道**（"
     + "、".join(f"{k}×{v}" for k, v in g2["top10_tracks"].items())
     + f"）→ **{'PASS' if g2['pass'] else 'FAIL'}**（未触发回补；重建与SLAM 占 10 席中的 3 席，"
       "世界模型与仿真 2 席，其余四赛道各 1 席，与全批结构占比大体一致）。",
     f"- 门③ 价值天花板：当日最高 **{g3['today_max']:.2f}** vs 库内近 30 天 Top10 均分 **{g3['base']:.3f}**"
     f"（半开窗口 [{g3['window_lo']}, {g3['window_hi']})、{g3['window_n']} 条入窗、按 batch 剔除本次两批 "
     f"{g3['this_run_batches_excluded']}）→ margin **{g3['margin']:+.3f}**，heavy_day_raw={g3['heavy_day_raw']}，"
     f"blockbuster=**{g3['blockbuster']}** → **授 {GR.get('S', 0)} 个 S**。",
     "- 全批赛道分布：" + "、".join(f"{k} {v}" for k, v in
                                sorted(g2["all_batch_tracks"].items(), key=lambda kv: -kv[1])) + "。\n",
     "## 3. 档位\n",
     f"- 全批：**S {GR.get('S', 0)} / A {GR.get('A', 0)} / B {GR.get('B', 0)} / C {GR.get('C', 0)}**（{len(D)} 篇）；"
     f"主批：S {GRM.get('S', 0)} / A {GRM.get('A', 0)} / B {GRM.get('B', 0)} / C {GRM.get('C', 0)}。",
     "- C 级（<3.00）仅入馆、不解读：" + "、".join(p["id"] for p in D if p["grade"] == "C") + "。",
     f"- backfill 最高 **{BF[0]['value']:.2f}**（{BF[0]['id']}），按口径记 A。\n",
     "## 4. Top10\n",
     "| # | arXiv | 论文 | 赛道 | 总分 | 档 |\n|---|---|---|---|---|---|"]
for k, pid in enumerate(TOP10, 1):
    p = next(x for x in MAIN if x["id"] == pid)
    L.append(f"| {k} | {pid} | {p['title_zh'].replace('|', '/')} | {p['track']} | {p['value']:.2f} | {p['grade']} |\n")
L.append("\n## 5. 全文证据\n")
L.append(f"- **{len(FULL)} 篇 FULL**（L0 {sum(1 for p in FULL if p['level'] == 'L0')} / "
         f"L1 {sum(1 for p in FULL if p['level'] == 'L1')}，"
         f"{min(p['chars'] for p in FULL):,}–{max(p['chars'] for p in FULL):,} 字符）；"
         f"**{len(PART)} 篇 PARTIAL**（"
         + "、".join(f"{p['id']} {p['chars']:,}" for p in sorted(PART, key=lambda x: -x['chars']))
         + " 字符；arXiv HTML v1 经 curl 复核 404、ar5iv 仅返摘要落地页，"
         "已在笔记与报告中显式声明并按摘要级评估）。\n")
open(f"papers/daily/{DATE}/scored.md", "w", encoding="utf-8").writelines([x if x.endswith(chr(10)) else x + chr(10) for x in L])

# ---------- run_log ----------
L = [f"# 运行日志 · {DATE}\n",
     "## 时间线\n",
     "- 02:30 启动；磁盘自检 C: 11.1 GB / D: 204.0 GB 可用（C 盘余量 >10 GB 门槛，TEMP/TMP 指向 D:\\Agent\\.tmp）。",
     f"- 02:31 listing 对账 `scripts/audit_listing_{MMDD}.py`（7 分类 show=500，窗口下界 {ANN}）："
     f"**7/7 分类最新公告日 = {ANN}**，12-05 组 `declared=None/got=0`（未释放）；"
     f"12-04 组 {SLOTS} 槽位 / {UNIQ} 篇唯一，`declared=got` 全部对上；12-03 组复采 687 槽位 / 551 篇唯一，"
     "`declared=got` 亦全部对上"
     " → **无漏跑公告日**（11-27 组已由 12-01 合并组覆盖，12-01/12-02/12-03 三组分别由 12-02/12-03/12-04 批处理）。"
     "cs.CV / cs.AI 的 12-03 组单页不足，按 `skip=500` 补页合并（83 / 28 条）。",
     "- 02:33 RSS `--no-filter` 7 分类：**WROTE=865 OK_CATS=7/7**，条目 `published` 全为 2026-12-04；"
     f"与上一批 RSS（859 条）做 base_id 比对 `cur_only=842`（非陈旧 feed）；listing {UNIQ} 篇 100% 被 RSS 覆盖"
     f"（缺收 0、摘要覆盖 {UNIQ}/{UNIQ} = 1.0000）→ 免 API `id_list`；API 双主机仅做 availability 探针（均 200）。",
     f"- 02:34 甄别 `scripts/triage_{MMDD}.py`：KW 68 + 标题级扩展词 29 = 候选 {POOL} → 逐篇核摘要剔 {len(REJ)} "
     f"→ XR {len(MAIN) - N_RES}；库内既有 cross 再公告 0 篇。",
     f"- 02:35 定稿池 `xr_final_{MMDD}.json`（{len(MAIN) - N_RES} 篇，赛道逐篇指定）+ 残差复核 dump "
     f"{RES['n_scanned']} 条 / 3 批逐条通读 → verdicts {RES['n_scanned']} 行 → 疑似漏检 "
     f"{RES['n_flagged']}（{RATE:.2f}%）、采纳 {N_RES}。",
     f"- 02:36–02:42 全文抓取：主批 {len(MAIN) - N_RES} 篇串行 3 s/篇（54 L0 + 1 L1，后者为摘要落地页，人工改判 PARTIAL）；"
     f"残差 {N_RES} 篇 + backfill {len(BF)} 篇分批补抓（17 L0 + 2 L1，其中 1 篇同判 PARTIAL）。"
     f"共 {len(D)} 篇：**{len(FULL)} 篇 FULL + {len(PART)} 篇 PARTIAL**。",
     "- 02:50–03:05 **9 组** digest 并行解读（g1–g7 覆盖主批 55 篇，g8 覆盖残差采纳 13 篇，bf 覆盖 backfill 6 篇）。",
     "- 03:06 主会话按标准权重重算（子代理自报分值不直接采信），并抽检 8 处关键数字"
     "（8.68 cm ATE / 0.5001 双向误差 / 0.724 AR / LPIPS .191→.165 / +7.20 dB / 16.46 dB / 22.04 dB / 2.05 测地误差）"
     " 均可在全文检索到；**本批无 OVERRIDE（0 处上下调）**，铁律性 TRL 口径已由子代理执行"
     "（2612.04759 / 2612.04777 / 2612.04715 等仅「将开源」→ TRL 3）。",
     f"- 03:07 三关：门① {g1['max_jaccard']:.3f} / 门② {g2['n_tracks']} 赛道（未回补）/ "
     f"门③ {g3['today_max']:.2f} vs {g3['base']:.3f}（margin {g3['margin']:+.3f}，heavy_day_raw={g3['heavy_day_raw']}，"
     f"blockbuster={g3['blockbuster']}）→ **无 S**（见 §降级与失败末条的口径说明）。",
     "- 03:08 上一公告组（12-03，551 篇唯一）交叉核验：未入馆 494 篇，摘要覆盖 **1.0000**"
     "（摘要取自 12-04 / 12-05 / 12-03 三份 RSS 全量，非仅今日文件），摘要/标题级命中 57 篇全部落在上批处置集合"
     "（`xr_pool_1204 ∪ nonxr_1204 ∪ rejected_1204 ∪ old_replace_1204 ∪ scored_1204`）→ **0 漏网**"
     "（`data/missed_xr_1205.json` 的 `leak` 为空）。",
     "",
     f"## 甄别剔除（{len(REJ)} 篇）\n"]
for k, v in sorted(collections.Counter(x["reason"] for x in REJ.values()).items(), key=lambda kv: -kv[1]):
    L.append(f"- {k}：{v} 篇")
L += ["- 归因由关键词机械打标（`data/rejected_1205_labeled.json`），供趋势观察，不代替逐篇人工判断。",
      "",
      "## 数据修补\n",
      "- 无 registry 修补（本批未发现 `title == id` / 过短标题；交付前抽查 0 命中）。",
      "- 2612.04761 与 2612.04994 的 manifest 由 `L1/FULL` 人工改判为 `L1/PARTIAL`："
      "`arxiv.org/html/<id>v1` 经 curl 复核 **404**，ar5iv 返回值为摘要落地页（5,251 / 5,763 字符，"
      "首屏即 `Skip to main content`、无 Introduction/Method 正文）。脚本的字符数阈值（>4,000 即 FULL）兜不住，"
      "仍属 O-12 类边界，已在 `.txt` 头加 `# NOTE` 并显式声明按摘要级评估。",
      "",
      "## 降级与失败\n",
      f"- {len(PART)} 篇 PARTIAL：{'、'.join(p['id'] for p in PART)}（TEC/EXP 各记 2，总分 2.47 / 2.62 → C 级仅入馆）。",
      "- 无 RSS 分类失败；无 429；无 API 406/502；全文抓取零重试失败。",
      f"- 残差采纳 {N_RES} 篇与主批同批评分，但 `recall=RESIDUAL_ADOPT` 单独留痕，便于按周统计采纳率。",
      "- **档位边界留痕（本批特殊）**：`today_max=4.50` 与库内基线 `4.500` **恰好持平** → `heavy_day_raw=True`、"
      "`margin=0.000 < 0.05` → `blockbuster=False` → 授 0 个 S，4.50（2612.05911 SLAM3R-V2）记 A 并在表内标「达 S 线」。"
      "这与 11-18（margin +0.027）、11-21（+0.007）同属「险过」条款，不得宣称为重磅工作。",
      ""]
open(f"papers/daily/{DATE}/run_log.md", "w", encoding="utf-8").writelines([x + "\n" for x in L])

# ---------- 原子笔记 ----------
NOTE = '''---
id: arXiv:{id}
title: {title}
title_zh: {title_zh}
track: {track}
venue: {venue}
date: {date}
value: {value}
grade: {grade}
evidence: {evidence}
status: CURRENT
superseded_by: []
scores: {{IMP:{IMP}, NOV:{NOV}, TEC:{TEC}, EXP:{EXP}, PER:{PER}, TRL:{TRL}, REP:{REP}}}
fetch_level: {level}
batch: {batch}
announce_type: {announce}
in_top10: {in_top10}
published: {published}
recall: {recall}
tags: [{tags}]
---

# {title_zh}

## 一句话结论
{concl}

## 要解决的问题
{problem}

## 方法详解
{method}

## 实验与结果
{exp}

## 创新点与贡献
{nov}

## 局限与风险
{lim}

## 与文献库的关系
{rel_line}
{rel_note}

## 可复现性（代码/数据/硬件）
- 代码/项目页：{code}
- 全文证据：{evidence}（{level}，{chars} 字符）

## 行动建议
{action}
'''


def bullets(x):
    if isinstance(x, (list, tuple)):
        return "\n".join("- " + str(i).strip() for i in x if str(i).strip())
    return "\n".join("- " + s.strip() for s in re.split(r"[；。]", str(x)) if s.strip())


def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:52]


def tags_for(p, g):
    base = [p["track"]]
    txt = (p["title"] + " " + str(g.get("method", ""))).lower()
    for kw in ["gaussian", "slam", "vr", "haptic", "tactile", "avatar", "world model",
               "diffusion", "head-mounted", "eye tracking", "egocentric", "depth", "vio",
               "relight", "hand", "event camera", "light field", "gaze", "mesh"]:
        if kw in txt:
            base.append(kw)
    return base[:5]


n_notes = 0
for p in D:
    if p["grade"] == "C":
        continue
    g = DIG[p["id"]]
    fn = f"papers/notes/{p['id']}__{slugify(p['title'])}.md"
    if os.path.exists(fn):
        print("skip", fn)
        continue
    bf = p["batch"].startswith("backfill")
    if bf:
        rel_line = (f"- 本批为旧稿 `replace` 再公告（首发月份 {first_month(p['id'])}），按诚实口径单独编号为 "
                    f"`backfill-{MMDD}`，**不参与当日重磅日判定**，按口径最高记 A。")
        rel_note = (f"- 公告日 {ANN}（周五）≠ 拉取日 {DATE}；本篇首发月份 {first_month(p['id'])}，"
                    "本次以 replace 被 RSS 命中，RSS 的 `published` 是 replacement 公告日而非首发日，"
                    "首发时间与当期工作须区分阅读。")
    else:
        rank = f"，本批 Top10 第 {TOP10.index(p['id']) + 1} 名" if p["id"] in TOP10 else ""
        rel_line = f"- 本批新增（batch `{p['batch']}`，公告类型 `{p['announce'] or 'new'}`），赛道「{p['track']}」{rank}"
        rel_note = f"- 公告日 {ANN}（周五）≠ 拉取日 {DATE}；本批为 12-04 单日公告组（{SLOTS} 槽位 / {UNIQ} 篇唯一）。"
    if p.get("recall") == "RESIDUAL_ADOPT":
        rel_note += ("\n- **由第 3.5 步残差复核捞回**：摘要级 KW 与标题级扩展词均未命中，"
                     "说明词表在该表述上仍有语义缺口；仍走完全流程（全文抓取→评分）后才入馆。")
    elif str(p.get("recall", "")).startswith("TITLE_EXTRA"):
        rel_note += f"\n- **由标题级扩展词补扫捞回**（`{p['recall']}`）：摘要未触发 KW，标题命中扩展词表。"
    if p["value"] >= 4.20 and p["grade"] == "A":
        rel_note += (f"\n- 达 S 线（≥4.20）但"
                     + ("backfill 不参与重磅日判定" if bf else f"本批 `blockbuster=false`（门③ margin {g3['margin']:+.3f}）")
                     + "，按校准关记 A。")
    if p["grade"] == "S":
        rel_note += f"\n- 本批门③ margin {g3['margin']:+.3f}、`blockbuster=true`，按口径授 S（≥4.20 且重磅日）。"
    rel_note += "\n- 本批 OUTDATED / SUPERSEDED 判定为 0，未发现直接取代关系。"
    if p["evidence"] == "PARTIAL":
        rel_note += "\n- **证据等级 PARTIAL**：全文不可得（arXiv HTML 404 + ar5iv 摘要落地页），本章仅摘要级评估。"
    action = ("- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。" if p["grade"] in ("S", "A")
              else "- 浏览级：关注问题设定与结论，方法细节按需回看。")
    cd = (p.get("code") or "").strip()
    action += ("\n- 有公开代码/项目页，可先跑通再评估迁移成本。" if "http" in cd and not cd.startswith("未")
               else "\n- 未提供代码，复现需按正文细节自行实现。")
    body = NOTE.format(
        id=p["id"], title=p["title"], title_zh=p["title_zh"], track=p["track"], venue=p["venue"],
        date=DATE, value=f"{p['value']:.2f}", grade=p["grade"], evidence=p["evidence"],
        IMP=p["scores"]["IMP"], NOV=p["scores"]["NOV"], TEC=p["scores"]["TEC"], EXP=p["scores"]["EXP"],
        PER=p["scores"]["PER"], TRL=p["scores"]["TRL"], REP=p["scores"]["REP"],
        level=p["level"], batch=p["batch"], announce=p["announce"] or "new",
        in_top10=str(p["in_top10"]).lower(), published=p["published"],
        recall=p.get("recall") or "KW", tags=", ".join(tags_for(p, g)),
        concl=p["concl"], problem=p["problem"], method=p["method"],
        exp=bullets(p["key_numbers"]), nov=bullets(p["novelty"]), lim=bullets(p["limitations"]),
        rel_line=rel_line, rel_note=rel_note, code=(p.get("code") or "正文未提供"),
        chars=format(p["chars"], ","), action=action)
    open(fn, "w", encoding="utf-8").write(body)
    n_notes += 1
print("notes written", n_notes)


# ---------- MOC ----------
def moc(papers, path, title, intro):
    L = ["# " + title, "", intro, "", "## 本批论文（按加权降序）", "",
         "| # | 论文 | 赛道 | 总分 | 等级 | 证据 | 笔记 |", "|---|---|---|---|---|---|---|"]
    for k, p in enumerate(papers, 1):
        hit = glob.glob(f"papers/notes/{p['id']}__*")
        link = f"[→](../notes/{os.path.basename(hit[0]).replace(chr(92), '/')})" if hit else "→（C 级仅入馆）"
        L.append(f"| {k} | {p['title_zh'].replace('|', '/')} | {p['track']} | {p['value']:.2f} | "
                 f"{p['grade']} | {p['evidence']} | {link} |")
    L += ["", "## 批次要点", ""]
    for p in papers:
        L.append(f"- **{p['title_zh']}**（{p['id']}，{p['value']:.2f} {p['grade']}）：{p['concl']}")
    open(path, "w", encoding="utf-8").writelines([x + "\n" for x in L])


moc(MAIN, f"papers/MOC/MOC-{DATE}.md", f"MOC · {DATE}",
    f"> 公告日 **{ANN}（周五）≠ 拉取日 {DATE}（周六 02:30）**；12-05 组截至 02:30 未释放（早于 08:00 北京时间），"
    f"本次处理 12-04 单日公告组，共 **{SLOTS} 槽位 / {UNIQ} 篇唯一**（7 分类 `show=500`，`declared=got`）。"
    f"主批 **{len(MAIN)} 篇（A {GRM.get('A', 0)} / B {GRM.get('B', 0)} / C {GRM.get('C', 0)}，S 0）**，"
    f"Top10 最高 **{MAIN[0]['value']:.2f}**；门① {g1['max_jaccard']:.3f} / 门② {g2['n_tracks']} 赛道 / "
    f"门③ {g3['today_max']:.2f} vs {g3['base']:.3f}（margin {g3['margin']:+.3f}，blockbuster={g3['blockbuster']}）"
    "→ **非重磅日，本批无 S**。")
moc(BF, f"papers/MOC/MOC-backfill-{MMDD}.md", f"MOC · backfill-{MMDD}",
    f"> 旧稿 `replace` 再公告 **{len(BF)} 篇**，按诚实口径单独编号，不参与当日重磅日判定、最高记 A；"
    f"首发月份（按 arXiv id 前缀）{'、'.join(sorted({first_month(p['id']) for p in BF}))}，"
    f"RSS `published` 全为 {ANN}（replacement 公告日，非首发日）。")

# ---------- registry ----------
bak = "papers/library/registry.jsonl.bak-%s" % datetime.date.today().strftime("%Y%m%d")
if not os.path.exists(bak):
    shutil.copy("papers/library/registry.jsonl", bak)
    print("backup ->", bak)

have = set()
for l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if l.strip():
        have.add(json.loads(l)["id"])
add = 0
with io.open("papers/library/registry.jsonl", "a", encoding="utf-8") as f:
    for p in D:
        rid = "arXiv:" + p["id"]
        if rid in have:
            continue
        rec = {"id": rid, "title": p["title"], "title_zh": p["title_zh"], "track": p["track"],
               "date": DATE, "value": p["value"], "grade": p["grade"], "scores": p["scores"],
               "status": "CURRENT", "evidence": p["evidence"], "fetch_level": p["level"],
               "fulltext_chars": p["chars"], "in_top10": p["in_top10"], "batch": p["batch"],
               "announce_type": p["announce"] or "new", "published": p["published"], "flags": []}
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        add += 1
print("registry +", add)
n = sum(1 for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip())
notes = len([x for x in os.listdir("papers/notes") if x.endswith(".md")])
daily = len([x for x in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", x))])
print("COUNT registry=%d notes=%d daily=%d" % (n, notes, daily))
