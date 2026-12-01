# -*- coding: utf-8 -*-
"""2026-12-02 产物：7 维表 / scored.md / run_log / 原子笔记 / MOC / registry 幂等追加。

口径要点（不可改写）：
- 公告日 2026-12-01（周二）≠ 拉取日 2026-12-02（周三 02:30）。
- 12-02 组截至 02:30 未释放（早于 08:00 北京时间），故本次只处理 12-01 单日公告组：
  1,542 槽位 / 1,241 篇唯一（7 分类 show=500 分页，declared=got）。
- 主批 79（KW 56 + 标题扩展词 5 + 残差采纳 18）+ backfill 5（replace 旧稿再公告）= 84。
- 三关：门① 0.250 / 门② 6 赛道（未回补）/ 门③ 4.08 vs 4.497（margin −0.417，blockbuster=false）→ 无 S。
- C 级 12 篇仅入馆，不写笔记。
"""
import io
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
DATE, MMDD, ANN = "2026-12-02", "1202", "2026-12-01"

D = json.load(open("data/scored_%s.json" % MMDD, encoding="utf-8"))
G = json.load(open("data/gates_%s.json" % MMDD, encoding="utf-8"))
MAN = json.load(open("data/fulltext/_manifest.json", encoding="utf-8"))
RES = json.load(open("data/residual_%s.json" % MMDD, encoding="utf-8"))
REJ = json.load(open("data/rejected_%s_labeled.json" % MMDD, encoding="utf-8"))
DIG = {}
for k in range(1, 10):
    for r in json.load(open("data/digest_%s_g%d.json" % (MMDD, k), encoding="utf-8")):
        DIG[r["id"]] = r
assert len(DIG) == 84, len(DIG)
assert len(D) == 84, len(D)
assert not [p["id"] for p in D if p["id"] not in DIG]

TOP10 = G["top10"]
MAIN = [p for p in D if not p["batch"].startswith("backfill")]
BF = [p for p in D if p["batch"].startswith("backfill")]
MAIN.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
BF.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))

DIMS = ["IMP", "NOV", "TEC", "EXP", "PER", "TRL", "REP"]
g1, g2, g3 = G["gate1"], G["gate2"], G["gate3"]
SLOTS = G["audit"]["announce_slots"]
UNIQ = G["audit"]["announce_unique"]
N_KW = sum(1 for p in MAIN if p.get("recall") == "KW")
N_TITLE = sum(1 for p in MAIN if str(p.get("recall", "")).startswith("TITLE_EXTRA"))
N_RES = sum(1 for p in MAIN if p.get("recall") == "RESIDUAL_ADOPT")
N_NEW = N_KW + N_TITLE
POOL = len(REJ) + len(MAIN) - N_RES
RATE = RES["rate"] * 100
GR, GRM = {}, {}
for p in D:
    GR[p["grade"]] = GR.get(p["grade"], 0) + 1
for p in MAIN:
    GRM[p["grade"]] = GRM.get(p["grade"], 0) + 1
BASELINE_NOTE = ("库内近 30 天 Top10 均分 **%.3f**（%s–%s 六批的 4.5+ 锚点仍全部在窗内），"
                 "当日最高 **%.2f** → margin **%+.3f**，blockbuster=**%s**，本批**不授 S**"
                 % (g3["base"], "11-06", "12-01", g3["today_max"], g3["margin"], g3["blockbuster"]))


def line(p, idx, with_batch=False):
    cells = [str(idx), p["id"], p["title_zh"].replace("|", "/"), p["track"]]
    cells += [str(p["scores"][d]) for d in DIMS]
    cells += ["**%.2f**" % p["value"], p["grade"], p["announce"] or "new", p["evidence"]]
    return "| " + " | ".join(cells) + " |"


HDR = ("| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |\n"
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")

os.makedirs("papers/daily/%s" % DATE, exist_ok=True)
os.makedirs("papers/daily/backfill-%s" % MMDD, exist_ok=True)
os.makedirs("papers/notes", exist_ok=True)

# ---------- 7dim 主批 ----------
L = ["# 7 维对比表 · %s（主批 %d 篇 = %d 新 + %d 残差采纳）\n" % (DATE, len(MAIN), N_NEW, N_RES),
     "权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；"
     "档位 S≥4.20 且 blockbuster / A3.60–4.20 / B3.00–3.60 / C<3.00。",
     "公告日 %s（周二）≠ 拉取日 %s（周三 02:30）；12-02 组截至 02:30 未释放，本次处理单日组 "
     "%d 槽位 / %d 篇唯一。\n" % (ANN, DATE, SLOTS, UNIQ),
     "## 主批（公告日 %s，%d 篇）\n" % (ANN, len(MAIN)), HDR]
for i, p in enumerate(MAIN, 1):
    L.append(line(p, i) + "\n")
open("papers/daily/%s/7dim-table.md" % DATE, "w", encoding="utf-8").writelines(L)

# ---------- 7dim backfill ----------
L = ["# 7 维对比表 · backfill-%s（%d 篇）\n" % (MMDD, len(BF)),
     "权重同上；**backfill 永不记 S**（即使 ≥4.20），且不参与当日重磅日判定。",
     "本批为 2026-12-01 公告 RSS 中 `replace` 类再公告的旧稿，首发 %s ~ %s；"
     "自 59 条 replace 候选中按「XR 核心议题 + 未入馆」筛出 %d 篇。\n"
     % (min(p["published"] for p in BF), max(p["published"] for p in BF), len(BF)),
     "| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 首发日 | 证据 |\n"
     "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"]
for k, p in enumerate(BF, 1):
    cells = [str(k), p["id"], p["title_zh"].replace("|", "/"), p["track"]]
    cells += [str(p["scores"][d]) for d in DIMS]
    cells += ["**%.2f**" % p["value"], p["grade"], p["published"] or "—", p["evidence"]]
    L.append("| " + " | ".join(cells) + " |\n")
open("papers/daily/backfill-%s/7dim-table.md" % MMDD, "w", encoding="utf-8").writelines(L)

# ---------- scored.md ----------
L = ["# 评分明细与覆盖校验 · %s\n" % DATE,
     "## 1. 数据源与召回\n",
     "- listing 7 分类 `show=500` 分页，公告组 %d 槽位 / **%d 篇唯一**（`declared = got`，7/7 分类无截断）；"
     "listing ⊂ RSS，缺收 **0** → 免 API `id_list`。" % (SLOTS, UNIQ),
     "- RSS `--no-filter` 去重 **1,738 条**（`WROTE=1738 OK_CATS=7/7`）：new 896 / replace 497 / cross 345。",
     "- 摘要级 KW 命中 **%d** + 标题级扩展词补扫 **%d** = 候选池 **%d**，逐篇核摘要剔 **%d** → XR **%d**。"
     % (N_KW, N_TITLE, POOL, len(REJ), len(MAIN) - N_RES),
     "- 第 3.5 步残差复核：扫描 **%d** 条，疑似漏检 **%d** 条（**%.2f%%**），采纳 **%d** 条。"
     % (RES["n_scanned"], RES["n_flagged"], RATE, N_RES),
     "- 主批合计 **%d 篇**；backfill **%d 篇**（replace 旧稿，单列）。\n" % (len(MAIN), len(BF)),
     "## 2. 覆盖度三关\n",
     "- 门① 同质去重：max Jaccard **%.3f**（%s vs 库内 %s，阈值 0.62）→ **%s**。"
     % (g1["max_jaccard"], g1["pair"][0], g1["pair"][1], "PASS" if g1["pass"] else "FAIL"),
     "- 门② 赛道覆盖：纯值 Top10 覆盖 **%d 赛道**（%s）→ **%s**（未触发回补）。"
     % (g2["n_tracks"], "、".join("%s×%d" % (k, v) for k, v in g2["top10_tracks"].items()),
        "PASS" if g2["pass"] else "FAIL"),
     "- 门③ 价值天花板：当日最高 **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**"
     "（半开窗口 [%s, %s)、%d 条入窗、按 batch 剔除本次两批 %s）→ margin **%+.3f**，"
     "heavy_day_raw=%s，blockbuster=**%s** → **授 %d 个 S**。"
     % (g3["today_max"], g3["base"], g3["window_lo"], g3["window_hi"], g3["window_n"],
        g3["this_run_batches_excluded"], g3["margin"], g3["heavy_day_raw"], g3["blockbuster"],
        GR.get("S", 0)),
     "- 全批赛道分布：%s。\n" % "、".join("%s %d" % (k, v) for k, v in
                                    sorted(g2["all_batch_tracks"].items(), key=lambda kv: -kv[1])),
     "## 3. 档位\n",
     "- 全批：**S %d / A %d / B %d / C %d**（%d 篇）；主批：S %d / A %d / B %d / C %d。"
     % (GR.get("S", 0), GR.get("A", 0), GR.get("B", 0), GR.get("C", 0), len(D),
        GRM.get("S", 0), GRM.get("A", 0), GRM.get("B", 0), GRM.get("C", 0)),
     "- C 级（<3.00）仅入馆、不解读：%s。" % "、".join(p["id"] for p in D if p["grade"] == "C"),
     "- backfill 最高 **%.2f**（%s），按口径记 A。\n" % (BF[0]["value"], BF[0]["id"]),
     "## 4. Top10\n",
     "| # | arXiv | 论文 | 赛道 | 总分 | 档 |\n|---|---|---|---|---|---|"]
for k, pid in enumerate(TOP10, 1):
    p = next(x for x in MAIN if x["id"] == pid)
    L.append("| %d | %s | %s | %s | %.2f | %s |\n" % (k, pid, p["title_zh"].replace("|", "/"), p["track"], p["value"], p["grade"]))
L.append("\n## 5. 全文证据\n")
full = [p for p in D if p["evidence"] == "FULL"]
part = [p for p in D if p["evidence"] == "PARTIAL"]
L.append("- **%d 篇 L0/FULL**（%s–%s 字符），**%d 篇 PARTIAL**（%s，%s 字符）。\n"
         % (len(full), format(min(p["chars"] for p in full), ","), format(max(p["chars"] for p in full), ","),
            len(part), "、".join(p["id"] for p in part) if part else "无",
            format(min(p["chars"] for p in part), ",") if part else "—"))
open("papers/daily/%s/scored.md" % DATE, "w", encoding="utf-8").writelines(L)

# ---------- run_log ----------
L = ["# 运行日志 · %s\n" % DATE,
     "## 时间线\n",
     "- 02:30 启动；磁盘自检 C: 11.0 GB / D: 189 GB 可用（C 盘 88% 已用，仍余 >10 GB 门槛）。",
     "- 02:31 listing 对账 `scripts/audit_listing_1202.py`（7 分类 show=500，窗口下界 2026-11-30）："
     "**7/7 分类最新公告日 = 2026-12-01**，12-02 组 `declared=None/got=0`（未释放）；"
     "12-01 组 %d 槽位 / %d 篇唯一，`declared=got` 全部对上 → **无新增漏跑日**。" % (SLOTS, UNIQ),
     "- 02:31 对账 `[CHECK]` 中 cs.CV / cs.AI 的 `prev dec=None got=0`：因 11-30 为周一合并释放日、"
     "其槽位记在 12-01 组，非抓取缺陷；11-30 组已由当日的 896 篇唯一记录与 `newday_1201.json` 的 896 条 "
     "`day=2026-11-30` 交叉证实，`ok_cats=7/7` 故 audit 仍 exit 0。",
     "- 02:32 API 探针：`arxiv.org/api/query` 200、`export.arxiv.org` 200；cs.CV 在 [11-29, 12-03) 共 374 条，"
     "最新 `<published>` = **2026-11-30T18:59Z**（对应 12-01 公告组），12-01 之后无新提交；未触发 RSS 兜底条件。",
     "- 02:32 RSS `--no-filter` 7 分类：**WROTE=1738 OK_CATS=7/7**，条目 `published` 全为 2026-12-01。",
     "- 02:33 甄别 `scripts/triage_1202.py`：候选 %d → 收录 %d / 旧稿 replace 59 / 非 XR %d / 库内既有 0，"
     "XR 池摘要覆盖率 **1.0000**。" % (POOL + 59 + 0, len(MAIN) - N_RES, len(REJ)),
     "- 02:34 定稿 `scripts/final_pool_1202.py`（硬编码赛道表）+ 残差复核 dump %d 条 / 逐批通读 → verdicts %d 行 "
     "→ 采纳 %d（%.2f%%）。" % (RES["n_scanned"], RES["n_scanned"], N_RES, RATE),
     "- 02:38–02:44 全文抓取：先 79 篇（61 + 18），严格串行 3 s/篇，耗时 5 分 17 秒；"
     "**78 篇 L0/FULL + 1 篇 L1/PARTIAL**（2611.39152 tele-ultrasound mobile AR，4,521 字符）。",
     "- 03:07 backfill 5 篇补抓：59 条 replace 候选中按 XR 核心议题筛 5 篇，全部 L0/FULL（6.7–8.7 万字符）。",
     "- 02:46–03:05 9 组 digest 并行解读（8 组覆盖 79 篇 + 1 组覆盖 backfill 5 篇），主会话按标准权重复核落 scored。",
     "- 03:12 校准：8 篇 TRL≥4 中 4 篇（SHrank / FLINCH / Persistence Floors / Adversarial Procedural Modeling /"
     "GauBlend）无公开代码也无真机部署证据，TRL 回落 3；SHrank 主实验仅 2 个数据集，EXP 5→4。",
     "- 03:16 三关：门① %.3f / 门② %d 赛道（未回补）/ 门③ %.2f vs %.3f（margin %+.3f，blockbuster=%s）→ 无 S。"
     % (g1["max_jaccard"], g2["n_tracks"], g3["today_max"], g3["base"], g3["margin"], g3["blockbuster"]),
     "",
     "## 甄别剔除（%d 篇）\n" % len(REJ)]
for k, v in sorted(__import__("collections").Counter(x["reason"] for x in REJ.values()).items(), key=lambda kv: -kv[1]):
    L.append("- %s：%d 篇" % (k, v))
L += ["- 归因由 `scripts/classify_rejected_1202.py` 按标题关键词机械打标，供趋势观察，不代替逐篇人工判断。",
      "",
      "## 数据修补\n",
      "- 无。交付前 `title == id` / `len(title) < 12` 抽查 0 命中。",
      "- `data/rejected_1202.json` 原为 `{id: title}`，无归因字段；本次补 `rejected_1202_labeled.json`（含 reason），"
      "旧文件保留不动。",
      "",
      "## 降级与失败\n",
      "- 1 篇 PARTIAL（2611.39152，L1 ar5iv 仅 4,521 字符，摘要+引言+部分方法，已在笔记与报告中标注）。",
      "- 无 RSS 分类失败；无 429；无 API 406/502。",
      "- 子代理 digest 的 TRL/EXP 初评偏高，主会话按 OVERRIDE 校准（见 `scripts/build_scored_%s.py`）。" % MMDD,
      ""]
open("papers/daily/%s/run_log.md" % DATE, "w", encoding="utf-8").writelines([x + "\n" for x in L])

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
    for kw in ["gaussian", "slam", "vr", "ar ", "haptic", "tactile", "avatar", "world model",
               "diffusion", "head-mounted", "eye tracking", "egocentric", "depth", "vio",
               "relight", "hand", "event camera", "light field", "gaze", "mesh"]:
        if kw.strip() in txt:
            base.append(kw.strip())
    return base[:5]


n_notes = 0
for p in D:
    if p["grade"] == "C":
        continue
    g = DIG[p["id"]]
    fn = "papers/notes/%s__%s.md" % (p["id"], slugify(p["title"]))
    if os.path.exists(fn):
        print("skip", fn)
        continue
    bf = p["batch"].startswith("backfill")
    if bf:
        rel_line = ("- 本批为旧稿 `replace` 再公告（首发 %s），按诚实口径单独编号为 `backfill-%s`，"
                    "**不参与当日重磅日判定**，按口径最高记 A。" % (p["published"], MMDD))
        rel_note = ("- 公告日 %s（周二）≠ 拉取日 %s；本篇首发 %s，本次以 replace 被 RSS 命中，"
                    "首发日与当期工作须区分阅读。" % (ANN, DATE, p["published"]))
    else:
        rank = "，本批 Top10 第 %d 名" % (TOP10.index(p["id"]) + 1) if p["id"] in TOP10 else ""
        rel_line = "- 本批新增（batch `%s`，公告类型 `%s`），赛道「%s」%s" % (
            p["batch"], p["announce"] or "new", p["track"], rank)
        rel_note = ("- 公告日 %s（周二）≠ 拉取日 %s；本批为 12-01 单日公告组（%d 槽位 / %d 篇唯一），"
                    "API 首次提交日 %s。" % (ANN, DATE, SLOTS, UNIQ, p["published"]))
    if p.get("recall") == "RESIDUAL_ADOPT":
        rel_note += ("\n- **由第 3.5 步残差复核捞回**：摘要级 KW 与标题级扩展词均未命中，"
                     "说明词表在该表述上仍有语义缺口；仍走完全流程（全文抓取→评分）后才入馆。")
    elif str(p.get("recall", "")).startswith("TITLE_EXTRA"):
        rel_note += ("\n- **由标题级扩展词补扫捞回**（`%s`）：摘要未触发 KW，标题命中扩展词表。" % p["recall"])
    if p["value"] >= 4.20 and p["grade"] == "A":
        rel_note += ("\n- 达 S 线（≥4.20）但%s，按校准关记 A。"
                     % ("本批 `blockbuster=false`" if not g3["blockbuster"] else "backfill 不参与重磅日判定"))
    if p["grade"] == "S":
        rel_note += ("\n- 本批门③ margin %+.3f、`blockbuster=true`，按口径授 S（≥4.20 且重磅日）。" % g3["margin"])
    rel_note += "\n- 本批 OUTDATED / SUPERSEDED 判定为 0，未发现直接取代关系。"
    action = ("- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。" if p["grade"] in ("S", "A")
              else "- 浏览级：关注问题设定与结论，方法细节按需回看。")
    cd = (p.get("code") or "").strip()
    action += ("\n- 有公开代码/项目页，可先跑通再评估迁移成本。" if "http" in cd and not cd.startswith("未")
               else "\n- 未提供代码，复现需按正文细节自行实现。")
    body = NOTE.format(
        id=p["id"], title=p["title"], title_zh=p["title_zh"], track=p["track"], venue=p["venue"],
        date=DATE, value="%.2f" % p["value"], grade=p["grade"], evidence=p["evidence"],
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
        import glob as _g
        hit = _g.glob("papers/notes/%s__*" % p["id"])
        link = "[→](../notes/%s)" % os.path.basename(hit[0]).replace("\\", "/") if hit else "→（C 级仅入馆）"
        L.append("| %d | %s | %s | %.2f | %s | %s | %s |"
                 % (k, p["title_zh"].replace("|", "/"), p["track"], p["value"], p["grade"], p["evidence"], link))
    L += ["", "## 批次要点", ""]
    for p in papers:
        L.append("- **%s**（%s，%.2f %s）：%s" % (p["title_zh"], p["id"], p["value"], p["grade"], p["concl"]))
    open(path, "w", encoding="utf-8").writelines([x + "\n" for x in L])


moc(MAIN, "papers/MOC/MOC-%s.md" % DATE,
    "MOC · %s" % DATE,
    "> 公告日 **%s（周二）≠ 拉取日 %s（周三 02:30）**；12-02 组截至 02:30 未释放（早于 08:00 北京时间），"
    "本次处理 12-01 单日公告组，共 **%d 槽位 / %d 篇唯一**（7 分类 `show=500` 分页，`declared=got`）。"
    "主批 **%d 篇（A %d / B %d / C %d，S 0）**，Top10 最高 **%.2f**；门① %.3f / 门② %d 赛道 / "
    "门③ %.2f vs %.3f（margin %+.3f，blockbuster=%s）→ **非重磅日，本批无 S**。"
    % (ANN, DATE, SLOTS, UNIQ, len(MAIN), GRM.get("A", 0), GRM.get("B", 0), GRM.get("C", 0),
       MAIN[0]["value"], g1["max_jaccard"], g2["n_tracks"], g3["today_max"], g3["base"], g3["margin"], g3["blockbuster"]))
moc(BF, "papers/MOC/MOC-backfill-%s.md" % MMDD,
    "MOC · backfill-%s" % MMDD,
    "> 旧稿 `replace` 再公告 **%d 篇**，按诚实口径单独编号，不参与当日重磅日判定、最高记 A；"
    "首发 %s ~ %s。" % (len(BF), min(p["published"] for p in BF), max(p["published"] for p in BF)))

# ---------- registry ----------
import shutil
import datetime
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
