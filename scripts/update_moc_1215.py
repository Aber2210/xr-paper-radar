# -*- coding: utf-8 -*-
"""2026-12-15 批次：生成 MOC-2026-12-15.md 并刷新 MOC-总索引.md（批次行 / 状态注记 / 明细段 / 五处固定触点）。"""
import collections, io, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-15", "2026-12-14"
rows = json.load(io.open("data/scored_1215.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1215.json", encoding="utf-8"))
rows.sort(key=lambda r: (-r["value"], r["id"]))
G1, G2, G3, RES, BC = G["gate1"], G["gate2"], G["gate3"], G["residual"], G["batch_counts"]
TOP = [r for r in rows if r.get("in_top10")]
n_full = sum(1 for r in rows if r["evidence"] == "FULL")
n_part = len(rows) - n_full
n_new = sum(1 for r in rows if r["announce"] == "new")
n_cross = sum(1 for r in rows if r["announce"] == "cross")
ge420 = sorted([r for r in rows if r["value"] >= 4.20], key=lambda r: -r["value"])

notes = {}
for f in os.listdir("papers/notes"):
    m = re.match(r"^(\d{4}\.\d{4,5})__(.+)\.md$", f)
    if m:
        notes[m.group(1)] = f


def note_body(pid):
    f = notes.get(pid)
    if not f:
        return "", []
    txt = io.open(os.path.join("papers/notes", f), encoding="utf-8").read()

    def sec(name):
        m = re.search(r"## " + name + r"\n(.*?)(?=\n## |\Z)", txt, re.S)
        return m.group(1).strip() if m else ""
    g = sec("一句话结论").replace("\n", "")
    nums = [l.strip()[2:].strip() for l in sec("实验与结果").split("\n") if l.strip().startswith("- ")]
    return g, nums


def disp_grade(r):
    return "A†" if (r["grade"] == "A" and r["value"] >= 4.20) else r["grade"]


gc = collections.Counter()
for _l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if _l.strip():
        gc[json.loads(_l)["grade"]] += 1
reg_n = sum(gc.values())
note_n = sum(1 for f in os.listdir("papers/notes") if f.endswith(".md"))
daily_n = len([d for d in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", d))])
moc_n = len([f for f in os.listdir("papers/MOC") if re.match(r"MOC-2026-\d{2}-\d{2}\.md$", f)])
print("registry", reg_n, dict(gc), "notes", note_n, "daily", daily_n, "moc", moc_n)

aud = json.load(io.open("data/audit_1215_days.json", encoding="utf-8"))
newday = json.load(io.open("data/newday_1215.json", encoding="utf-8"))
slots = int(sum((v["new"][ANN] or {}).get("declared") or 0 for v in aud.values()))
uniq = len({k for k, v in newday.items() if v[2] == ANN})

head = (
    "# MOC · 2026-12-15\n\n"
    "> 公告日 **2026-12-14（周一 08:00 释放）≠ 拉取日 2026-12-15（周二 02:30）**；本次处理 **12-14 合并公告组 %d 槽位 / %d 篇唯一**"
    "（周末 12-12/12-13 为 `skipDays` 积压 + 周一提交合并释放；7 分类 `show=500`，逐分类 `declared=got`）；12-15 组 02:30 未释放（早于 08:00 公告时刻）。\n"
    "> **入馆 %d 篇（S %d / A %d / B %d / C %d）**，其中主池甄别 %d + 残差复核采纳 %d；`Announce Type` 为 `new` %d / `cross` %d；"
    "Top10 最高 **%.2f**；门① %.3f（symmetric）/ 门② %d 个 L1 / 门③ %.2f vs %.3f（margin **%+.3f**，`blockbuster=false`）"
    "→ **非重磅日、全批无 S**；%d 篇达 4.20 分数线者按校准口径记 A 并留痕 `grade_note`。\n\n"
    % (slots, uniq, len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"],
       len(rows) - RES["adopted"], RES["adopted"], n_new, n_cross, rows[0]["value"],
       G1["max_jaccard"], G2["n_l1"], G3["today_max"], G3["base"], G3["margin"], len(ge420))
)

tbl = ["## 本批论文（按加权降序）", "", "| # | 论文 | L1 | 总分 | 等级 | 证据 | 笔记 |",
       "|---|---|---|---|---|---|---|"]
for i, r in enumerate(rows, 1):
    link = "→（C 级仅入馆）" if r["grade"] == "C" else "[→](../notes/%s)" % notes[r["id"]]
    tbl.append("| %d | %s | %s | %.2f | %s | %s | %s |"
               % (i, r["title_zh"], r["l1"], r["value"], disp_grade(r), r["evidence"], link))

bul = ["", "## 批次要点", ""]
for r in rows:
    gist, nums = note_body(r["id"])
    if not gist:
        gist = (r.get("gist") or "").split("\n")[0]
    extra = ""
    if nums and not any(k in gist for k in ("%", "→", "×")):
        first = nums[0].split("（")[0].strip().rstrip("。")
        if first:
            extra = "（" + first + "）"
    bul.append("- **%s**（%s，%.2f %s）：%s%s"
               % (r["title_zh"], r["id"], r["value"], disp_grade(r), gist, extra))

io.open("papers/MOC/MOC-%s.md" % DAY, "w", encoding="utf-8").write(
    head + "\n".join(tbl) + "\n" + "\n".join(bul) + "\n")
print("WROTE papers/MOC/MOC-%s.md rows=%d bullets=%d" % (DAY, len(rows), len(bul) - 3))

# ---- 总索引 ----
IDX = "papers/MOC/MOC-总索引.md"
bak = IDX + ".bak-20261215"
if not os.path.exists(bak):
    shutil.copyfile(IDX, bak)
    print("BACKUP", bak)

L = io.open(IDX, encoding="utf-8").read().split("\n")
orig = len(L)

old = "累计 **2,040 篇**；跨度 2026-09-15 ~ 2026-12-11"
new = "累计 **2,079 篇**；跨度 2026-09-15 ~ 2026-12-14"
assert L[4].count(old) == 1, "文献库计数行不匹配"
L[4] = L[4].replace(old, new).rstrip() + (
    " **2026-12-15 周二处理 12-14 周一公告批次（周末 skipDays 积压+周一合并组 593 槽位 / 490 唯一；入馆 39 篇 = 主池 30 + 残差采纳 9，"
    "S0/A23/B11/C5；门③ 4.37 vs 4.53 / margin −0.160、blockbuster=false → 非重磅日、0 篇 S，3 篇达 4.20 记 A；12-15 组 02:30 未释放）**。"
)

note = (
    "> **状态注记（2026-12-15）**：周二 02:30，处理 **2026-12-14（周一）合并公告批次**（公告日≠拉取日，诚实口径）。"
    "**时点**：12-12（周六）/12-13（周日）为 arXiv `skipDays`，周末提交积压至 12-14 08:00 北京时间随周一公告组一并释放；12-15 组 02:30 早于 08:00 公告时刻、尚未释放。"
    "**listing 对账**（`scripts/audit_listing_1215.py`，PREV_DAY=12-11 / NEW_DAYS=12-12..12-15）：7/7 分类 exit 0，最新公告日全部 **2026-12-14**，"
    "12-14 组 **593 槽位（CV 167 / GR 5 / HC 41 / MM 4 / RO 90 / AI 268 / IV 18，逐分类 declared=got）/ 490 篇唯一**，12-12/12-13/12-15 组 `declared=None / got=0`。"
    "**上一公告组复核**：12-11 组复采 601 槽位 / 485 唯一，未入馆 **433 = 485 − 52** 全部落入上批处置集合（xr_pool 84 / nonxr 401 / old_replace 22）、摘要覆盖 1.0000、KW 命中 35 篇全已处置 → **0 漏网、无 backfill**。"
    "**数据源**：API 双主机 200（前沿 `published` 2026-12-11）、RSS `--no-filter` **712 条**（`new` 338 / `replace` 222 / `cross` 152，`published` 全 2026-12-14），listing 490 篇覆盖率 **1.0000** → 免 id_list。"
    "**甄别**：KW 43 + 标题扩展 19 + COOCC 11 = **73** 候选；`nonxr` 417 / `old_replace` 23 / `coocc_dropped` 3 / `inreg` 0。"
    "**人工判读**：池 **82**（73 + 残差采纳 9）→ **keep %d / drop %d**；剔除分布：机器人操作/具身策略 16 / 泛 CV·图像处理 13 / 遥感测绘·无人机·自驾 7 / LLM·agent·安全 7 / 未归组 0。"
    "**残差复核**：`residual_scan.py dump/ingest 1215` 扫描 **%d 条** nonxr（verdicts %d）、疑似漏检 **%d 条（%.1f%%）**、**采纳 %d 条**"
    "（三维表征与渲染 2 / 化身与人体 2 / 生成与世界模型 2 / 感知与认知 2 / 评测与数据 1）；率值为近 6 批最低（前五批 2.7–4.6%%）。"
    "**合并入馆 %d 篇（S %d / A %d / B %d / C %d）**，`new` %d / `cross` %d；召回来源 KW 21 / RESIDUAL 9 / TITLE_EXTRA 6 / KW_COOCC 3。"
    "**全文**：**%d × L0/FULL + %d × PARTIAL**（本批全部 L0/FULL，无 PARTIAL）；manifest 覆盖 39/39（累计 1,845，O-15 未复发）。"
    "**三关**：门① **%.3f**（symmetric 口径，%s vs 库内 %s；watch 2 对 0.400–0.500，人工判读非同质重复；legacy 对照 0.429）PASS；"
    "门② **%d 个 L1**（%s，任一 L1 ≤%d 篇，纯值即达、未回补）PASS；"
    "门③ **%.2f vs %.3f**（窗口 [%s, %s)、**%d 条入窗**、按 batch 剔除本批）→ margin **%+.3f**、`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s`"
    " → **非重磅日、0 篇 S**；%d 篇达 4.20 线（%s）按 `grade_caliber` 统一记 A 并留痕。"
    "**Top10**：%s。"
    "registry **%d**（S%d / A%d / B%d / C%d）、笔记 **%d**、daily **%d**、MOC 当期 %d（C 级 %d 篇仅入馆不出笔记）。"
    % (
        len(rows) - RES["adopted"], len(rows) - (len(rows) - RES["adopted"]),
        RES["scanned"], RES.get("verdicts") or 0, RES["flagged"], RES["rate"] * 100, RES["adopted"],
        len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_new, n_cross,
        n_full, n_part,
        G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G2["n_l1"],
        " / ".join("%s %d" % (k, v) for k, v in G2["top10_l1"].items()), G2["cap"],
        G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"],
        G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(),
        str(G3["s_awarded"]).lower(), len(ge420),
        " / ".join("%s %.2f" % (r["id"], r["value"]) for r in ge420),
        " · ".join("%s %s %.2f" % (r["id"], r["title_zh"].split("：")[0][:16], r["value"]) for r in TOP),
        reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n, BC["C"],
    )
)
hits = [i for i, l in enumerate(L) if l.startswith("> **状态注记（2026-12-14）**")]
assert len(hits) == 1, "12-14 注记行定位失败"
L.insert(hits[0] + 1, note)


def sub_line(prefix, newline):
    h = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(h) == 1, "定位失败: " + prefix
    L[h[0]] = newline


sub_line("| 最新一期 |", "| 最新一期 | [MOC · 2026-12-15](./MOC-2026-12-15.md) |")
sub_line("| 上一期 |", "| 上一期 | [MOC · 2026-12-12](./MOC-2026-12-12.md)（12-13 / 12-14 为连续状态日） |")
sub_line("| 某篇论文的细节 |", "| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |" % note_n)
sub_line("| 最新运行状态 |",
         "| 最新运行状态 | [运行报告 2026-12-15](../../reports/XR-Daily-Report-2026-12-15.md)"
         "（12-14 周一合并公告批次·593 槽位 / 490 唯一；主池 30 + 残差采纳 9 = **%d 篇**，S%d/A%d/B%d/C%d；"
         "门③ %.2f < %.3f，margin %+.3f、blockbuster=false → **非重磅日 0 篇 S**；listing 490 ⊂ RSS 712 覆盖 1.0000；"
         "全文 %d FULL + %d PARTIAL；门① %.3f、门② %d 个 L1；registry %d、笔记 %d） |"
         % (len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"],
            G3["today_max"], G3["base"], G3["margin"], n_full, n_part,
            G1["max_jaccard"], G2["n_l1"], reg_n, note_n))

lu = [i for i, l in enumerate(L) if l.startswith("*最后更新：")]
assert len(lu) == 1, "最后更新行定位失败"
L[lu[0]] = (
    "*最后更新：2026-12-15（处理 **2026-12-14 周一合并公告组**，公告日≠拉取日；周末 12-12/12-13 skipDays 积压 + 周一合并释放，"
    "12-14 组 **%d 槽位 / %d 唯一**，7/7 分类 `declared=got`；12-15 组 02:30 未释放；12-11 组复采 601 槽位 / 485 唯一，未入馆 433 篇全落上批处置集合 → **0 漏网免 backfill**；"
    "RSS `--no-filter` 712 条（new 338 / replace 222 / cross 152）全 `published=2026-12-14`，listing 覆盖 **1.0000**；"
    "KW 43 + 标题扩展 19 + COOCC 11 = 73 → 人工判读 keep %d / drop %d；残差扫描 %d 条 / 疑似 %d（%.1f%%）/ 采纳 %d → "
    "**入馆 %d 篇 S%d/A%d/B%d/C%d**；全文 %d FULL + %d PARTIAL；门① **%.3f**（symmetric，watch %d 对）PASS、门② **%d 个 L1** PASS、"
    "门③ **%.2f < %.3f**（[%s, %s)、%d 条入窗、剔除本批）margin **%+.3f** / `blockbuster=%s` → **非重磅日、0 篇 S**"
    "（PolySplat 4.37 · WorldMemory 4.35 · EPO 4.22 三篇达线均记 A）；registry **%d**（S%d/A%d/B%d/C%d）、笔记 **%d**、daily **%d**、MOC **%d**）*"
    % (slots, uniq, len(rows) - RES["adopted"], len(rows) - (len(rows) - RES["adopted"]),
       RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"],
       len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_full, n_part,
       G1["max_jaccard"], G1.get("watch_n", 0), G2["n_l1"], G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"],
       G3["window_n"], G3["margin"], str(G3["blockbuster"]).lower(),
       reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n)
)

row = ("| 2026-12-15 | [MOC-2026-12-15](./MOC-2026-12-15.md) | "
       "XR %d（Top10 实数 %d）· S%d/A%d/B%d/C%d · **非重磅日（门③ %.2f < %.3f，margin %+.3f、blockbuster=false）→ 0 篇 S** | "
       "12-14 周一合并公告批次（周末 skipDays 积压+周一 593 槽位 / 490 唯一，7/7 declared=got）主池 30 + 残差采纳 9 = %d 篇"
       "（`new` %d / `cross` %d）；listing 490 ⊂ RSS 712 覆盖 1.0000 → 免 id_list；KW 43 + 标题扩展 19 + COOCC 11 = 73 → keep %d；"
       "门② %d 个 L1 未回补；全文 %d × L0/FULL + %d × L1/PARTIAL；最高分 = PolySplat 4.37 / WorldMemory 4.35 / EPO 4.22（均记 A） |"
       % (len(rows), len(TOP), BC.get("S", 0), BC["A"], BC["B"], BC["C"],
          G3["today_max"], G3["base"], G3["margin"], len(rows), n_new, n_cross,
          len(rows) - RES["adopted"], G2["n_l1"], n_full, n_part))
hits = [i for i, l in enumerate(L) if l.startswith("| 2026-12-14 |")]
assert len(hits) == 1, "12-14 批次行定位失败"
L.insert(hits[0] + 1, row)

det = ["", "### 2026-12-15 新增（Top10 实数 %d 篇：0 S / %d A，非重磅日）" % (len(TOP), sum(1 for r in TOP if r["grade"] == "A")), "",
       "> 12-14（周一）合并公告批次，公告日≠拉取日（拉取 12-15 02:30）。周末 12-12/12-13 为 `skipDays` 积压 + 周一提交合并释放；12-15 组 02:30 未释放。"
       "组内 **%d 槽位 / %d 篇唯一**；主池甄别 %d + 残差采纳 %d = **%d 篇**（`new` %d / `cross` %d）。"
       "门③ 现算 **%.2f vs %.3f**（%d 条入窗 [%s, %s)、剔除本批）→ `heavy_day_raw=%s`、`blockbuster=%s`、margin **%+.3f**。"
       "**必须保留的口径**：本批 %d 篇 ≥4.20（%s），但门③ 未判重磅日，按 `grade_caliber` 统一记 **A** 并写 `grade_note`；"
       "不得把「3 篇超 4.20」表述为「3 篇 S」。全批 A 占 %.1f%%（%d/%d）。"
       "来源结构：KW 21 / 残差采纳 9 / 标题扩展 6 / COOCC 3；残差率 %.1f%%（9/%d）；全文全部 L0/FULL。"
       % (slots, uniq, len(rows) - RES["adopted"], RES["adopted"], len(rows), n_new, n_cross,
          G3["today_max"], G3["base"], G3["window_n"], G3["window_lo"], G3["window_hi"],
          str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), G3["margin"],
          len(ge420), " / ".join("%s %.2f" % (r["id"], r["value"]) for r in ge420),
          100.0 * BC["A"] / len(rows), BC["A"], len(rows), RES["rate"] * 100, RES["scanned"]), "",
       "| # | 论文 | L1 | 分值 | 等级 | 证据 |", "|---:|---|---|---:|---|---|"]
for i, r in enumerate(TOP, 1):
    det.append("| %d | %s | %s | %.2f | %s | %s |"
               % (i, r["title_zh"], r["l1"], r["value"], disp_grade(r), r["evidence"]))

if L[-1].strip() == "":
    L = L[:-1]
L = L + det + [""]

io.open(IDX, "w", encoding="utf-8").write("\n".join(L))
print("PATCHED %s  %d -> %d lines" % (IDX, orig, len(L)))
