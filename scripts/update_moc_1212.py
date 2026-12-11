# -*- coding: utf-8 -*-
"""生成 MOC-2026-12-12.md 并刷新 MOC-总索引.md 的固定触点（2026-12-12 批次）。"""
import collections, io, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-12", "2026-12-11"
rows = json.load(io.open("data/scored_1212.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1212.json", encoding="utf-8"))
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
l1c = collections.Counter(r["l1"] for r in rows)
print("registry", reg_n, dict(gc), "notes", note_n, "daily", daily_n, "moc", moc_n)

# ---- 1. MOC-2026-12-12.md ----
aud = json.load(io.open("data/audit_1212_days.json", encoding="utf-8"))
newday = json.load(io.open("data/newday_1212.json", encoding="utf-8"))
slots = int(sum((v["new"][ANN] or {}).get("declared") or 0 for v in aud.values()))
uniq = len({k for k, v in newday.items() if v[2] == ANN})

head = (
    "# MOC · 2026-12-12\n\n"
    "> 公告日 **2026-12-11（周五）≠ 拉取日 2026-12-12（周六 02:30）**；本次处理 **12-11 单日公告组 %d 槽位 / %d 篇唯一**"
    "（7 分类 `show=500`，逐分类 `declared=got`）；**12-12 为周六 skipDays，无公告组**（各分类 `declared=None`、`got=0`，属正常态）。\n"
    "> **入馆 %d 篇（S %d / A %d / B %d / C %d）**，其中主池甄别 %d + 残差复核采纳 %d；`Announce Type` 为 `new` %d / `cross` %d；"
    "Top10 最高 **%.2f**；门① %.3f / 门② %d 个 L1 / 门③ %.2f vs %.3f（margin **%+.3f**，`blockbuster=false`）"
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

# ---- 2. 总索引 ----
IDX = "papers/MOC/MOC-总索引.md"
bak = IDX + ".bak-20261212"
if not os.path.exists(bak):
    shutil.copyfile(IDX, bak)
    print("BACKUP", bak)

L = io.open(IDX, encoding="utf-8").read().split("\n")
orig = len(L)

old = u"累计 **1,988 篇**；跨度 2026-09-15 ~ 2026-12-10"
new = u"累计 **2,040 篇**；跨度 2026-09-15 ~ 2026-12-11"
assert L[4].count(old) == 1, "文献库计数行不匹配: %r" % L[4][:80]
L[4] = L[4].replace(old, new)

L[4] = L[4].rstrip() + (
    u" **2026-12-12 周六处理 12-11 公告批次（单日组 601 槽位 / 485 唯一；入馆 52 篇 = 主池 36 + 残差采纳 16，"
    u"S0/A33/B15/C4；门③ 4.42 vs 4.537 / margin −0.117、blockbuster=false → 非重磅日、0 篇 S，4 篇达 4.20 记 A；"
    u"12-12 为周六 skipDays 无公告组）**。"
)

note = (
    u"> **状态注记（2026-12-12）**：周六 02:30，处理 **2026-12-11（周五）公告批次**（公告日≠拉取日，诚实口径）。"
    u"**时点**：12-11 组于 12-11 00:00 UTC（08:00 北京时间）释放，早于本次运行 → 单日组可见；"
    u"**12-12 组为周六 skipDays，arXiv 不出新公告组**（各分类 listing `declared=None`、`got=0`），"
    u"故本批**只含 12-11 组**，不存在「当日新论文」，报告与 MOC 均按此表述。"
    u"**listing 对账**（`scripts/audit_listing_1212.py`）：7/7 分类 `declared=got`，最新公告日全部 2026-12-11，"
    u"组内 **601 槽位 / 485 篇唯一**（cs.CV / cs.GR / cs.HC / cs.MM / cs.RO / cs.AI / eess.IV 七分类；cs.AI 首页不足时自动补页）。"
    u"**上一公告组复核**：12-10 组复采 243/15/29/9/107/255/9，**7/7 `declared=got`**（cs.AI 补 1 页 merged 15），"
    u"未入馆条目全部落入 12-11 批处置集合 → `unhandled=0`，**0 漏网、无 backfill**。"
    u"**RSS**（`fetch_rss.py --no-filter`）**741 条**（`new` 351 / `cross` 134 / `replace` 256），`published` 全为 2026-12-11；"
    u"listing 485 篇 **100%% 被 RSS 覆盖**（coverage 1.0000）→ 免 `id_list` 补采。"
    u"**甄别（三层召回 + 负向共现）**：KW 命中 **45** + 标题扩展 **27** + COOCC 共现 **12** = **84** 候选；"
    u"`nonxr` 401 / `old_replace` 22 / `coocc_dropped` 12 / `inreg` 0（库内既有再公告 0 篇）。"
    u"**负向词调整（回应 12-11 记忆）**：`NEG_LLM` 已把 `agentic` / `reasoning` 移出硬挡表 → 本批 COOCC **无一篇被误挡**（上批 3 例误挡），"
    u"保留率 6/12 = 50%%，说明其余负向词（`language model` / `llm` / `tokens`）仍在正确发挥作用。"
    u"**人工判读**：池 **100**（84 + 残差采纳 16）→ **keep %d / drop %d**；剔除原因分布：泛 CV/图像与视频处理 **21** / "
    u"机器人操作与具身策略 **18** / 遥感测绘与医疗影像 **5** / 其他 **4** / 未归组 **0**。"
    u"**残差复核**：`residual_scan.py dump/ingest 1212` 扫描 **%d 条**非 XR（分母 `len(nonxr)`，另记 verdicts %d）、"
    u"疑似漏检 **%d 条（%.1f%%）**、**采纳 %d 条**（生成与世界模型 4 / 化身与人体 3 / 空间感知与建图定位 3 / 评测与数据 2 / "
    u"三维表征与渲染 2 / 感知与认知 1 / 器件触觉与系统 1）；4.0%% 为**连续第 5 批低位**（前四批 2.7–4.6%%）→ 三通道召回已稳定，下批不再新增召回通道。"
    u"**合并入馆 %d 篇（S %d / A %d / B %d / C %d）**，`Announce Type` `new` %d / `cross` %d；召回来源 KW 24 / RESIDUAL 16 / TITLE_EXTRA 6 / KW_COOCC 6。"
    u"**全文**：**%d × L0/FULL + %d × L1/PARTIAL**（PARTIAL：2612.15574 / 2612.16144 / 2612.16687 / 2612.17345，均 ar5iv 仅摘要落地页，"
    u"按摘要级评估并显式声明；比例 7.7%% 高于上批 1.7%%，下批应对 <6,000 字符结果自动换源重试）；manifest 覆盖 52/52（累计 360，O-15 未复发）。"
    u"**三关**：门① **%.3f**（%s vs 库内 %s）PASS；门② **%d 个 L1**（%s，任一 L1 ≤%d 篇，纯值即达、未回补）PASS；"
    u"门③ **%.2f vs %.3f**（窗口 [%s, %s)、**%d 条入窗**、按 batch 剔除本批）→ margin **%+.3f**、`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s`"
    u" → **非重磅日、%d 篇 S**；%d 篇达 4.20 线（%s）按 `grade_caliber` 统一记 A 并留痕。"
    u"**敏感性留痕**：即使把最高分篇目单项上调一档（MirR3R EXP 5→4 → 4.27；MAGE PER 5→4 → 4.20），"
    u"margin 仍为负（−0.267 / −0.337），结论方向稳健；本批应表述为「稳态高产日」（A 占 %.1f%%）而非突破日。"
    u"**Top10**：%s。"
    u"registry **%d**（S%d / A%d / B%d / C%d）、笔记 **%d**、daily **%d**、MOC **%d**（%d 篇全部入馆，C 级 %d 篇仅入馆不出笔记）。"
    % (
        len(rows) - RES["adopted"], len(rows) - (len(rows) - RES["adopted"]),
        RES["scanned"], RES.get("verdicts") or 0, RES["flagged"], RES["rate"] * 100, RES["adopted"],
        len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_new, n_cross,
        n_full, n_part,
        G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G2["n_l1"],
        u" / ".join(u"%s %d" % (k, v) for k, v in G2["top10_l1"].items()), G2["cap"],
        G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"],
        G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(),
        str(G3["s_awarded"]).lower(), BC.get("S", 0), len(ge420),
        u" / ".join(u"%s %.2f" % (r["id"], r["value"]) for r in ge420),
        100.0 * BC["A"] / len(rows),
        u" · ".join(u"%s %s %.2f" % (r["id"], r["title_zh"].split(u"：")[0][:16], r["value"]) for r in TOP),
        reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n, len(rows), BC["C"],
    )
)
hits = [i for i, l in enumerate(L) if l.startswith(u"> **状态注记（2026-12-11）**")]
assert len(hits) == 1, "12-11 注记行定位失败"
L.insert(hits[0] + 1, note)


def sub_line(prefix, newline):
    h = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(h) == 1, "定位失败: " + prefix
    L[h[0]] = newline


sub_line(u"| 最新一期 |", u"| 最新一期 | [MOC · 2026-12-12](./MOC-2026-12-12.md) |")
sub_line(u"| 上一期 |", u"| 上一期 | [MOC · 2026-12-11](./MOC-2026-12-11.md)（12-12 为周六 skipDays，无状态日） |")
sub_line(u"| 某篇论文的细节 |", u"| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |" % note_n)
sub_line(u"| 最新运行状态 |",
         u"| 最新运行状态 | [运行报告 2026-12-12](../../reports/XR-Daily-Report-2026-12-12.md)"
         u"（12-11 周五公告批次·单日组 601 槽位 / 485 唯一；主池 36 + 残差采纳 16 = **%d 篇**，S%d/A%d/B%d/C%d；"
         u"门③ %.2f < %.3f，margin %+.3f、blockbuster=false → **非重磅日 0 篇 S**；listing 485 ⊂ RSS 741 覆盖 1.0000；"
         u"`agentic`/`reasoning` 移出负向表后 COOCC 无误挡；全文 %d FULL + %d PARTIAL；门① %.3f、门② %d 个 L1；registry %d、笔记 %d） |"
         % (len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"],
            G3["today_max"], G3["base"], G3["margin"], n_full, n_part,
            G1["max_jaccard"], G2["n_l1"], reg_n, note_n))

lu = [i for i, l in enumerate(L) if l.startswith(u"*最后更新：")]
assert len(lu) == 1, "最后更新行定位失败"
L[lu[0]] = (
    u"*最后更新：2026-12-12（处理 **2026-12-11 周五公告批次**，公告日≠拉取日；12-11 组 %d 槽位 / %d 唯一，"
    u"7/7 分类 `declared=got`；**12-12 为周六 skipDays，无公告组**；12-10 组复采 7/7 `declared=got`（cs.AI 补 15）→ **0 漏网免 backfill**；"
    u"RSS `--no-filter` 741 条（new 351 / cross 134 / replace 256）全 `published=2026-12-11`，listing 覆盖 **1.0000**；"
    u"KW 45 + 标题扩展 27 + COOCC 12 = 84 → 手工判读 keep %d / drop %d；残差扫描 %d 条 / 疑似 %d（%.1f%%）/ 采纳 %d → "
    u"**入馆 %d 篇 S%d/A%d/B%d/C%d**；全文 %d FULL + %d PARTIAL；门① **%.3f** PASS、门② **%d 个 L1** PASS、"
    u"门③ **%.2f < %.3f**（[%s, %s)、%d 条入窗、剔除本批）margin **%+.3f** / `blockbuster=%s` → **非重磅日、0 篇 S**"
    u"（Top1 MirR3R 4.42 · MAGE 4.35 · DONK 4.27 · FORM-HOI 4.22，四篇均记 A）；registry **%d**（S%d/A%d/B%d/C%d）、笔记 **%d**、daily **%d**、MOC **%d**）*"
    % (slots, uniq, len(rows) - RES["adopted"], len(rows) - (len(rows) - RES["adopted"]),
       RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"],
       len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_full, n_part,
       G1["max_jaccard"], G2["n_l1"], G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"],
       G3["window_n"], G3["margin"], str(G3["blockbuster"]).lower(),
       reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n)
)

row = (u"| 2026-12-12 | [MOC-2026-12-12](./MOC-2026-12-12.md) | "
       u"XR %d（Top10 实数 %d）· S%d/A%d/B%d/C%d · **非重磅日（门③ %.2f < %.3f，margin %+.3f、blockbuster=false）→ 0 篇 S** | "
       u"12-11 周五公告批次（单日组 %d 槽位 / %d 唯一；12-12 周六 skipDays 无公告组）主池 36 + 残差采纳 16 = %d 篇"
       u"（`new` %d / `cross` %d）；listing 485 ⊂ RSS 741 覆盖 1.0000 → 免 id_list；KW 45 + 标题扩展 27 + COOCC 12 = 84 → keep %d；"
       u"`agentic`/`reasoning` 移出负向表 → COOCC 无误挡；门② %d 个 L1 未回补；全文 %d × L0/FULL + %d × L1/PARTIAL；"
       u"最高分 = MirR3R 4.42（镜面三点化）/ MAGE 4.35（偶然标尺度量）/ DONK 4.27（多玩家世界状态）/ FORM-HOI 4.22（4D HOI 数据集），均记 A |"
       % (len(rows), len(TOP), BC.get("S", 0), BC["A"], BC["B"], BC["C"],
          G3["today_max"], G3["base"], G3["margin"], slots, uniq, len(rows), n_new, n_cross,
          len(rows) - RES["adopted"], G2["n_l1"], n_full, n_part))
hits = [i for i, l in enumerate(L) if l.startswith(u"| 2026-12-11 | [MOC-2026-12-11]")]
assert len(hits) == 1, "12-11 批次行定位失败"
L.insert(hits[0] + 1, row)

det = ["", u"### 2026-12-12 新增（Top10 实数 %d 篇：0 S / %d A，非重磅日）" % (len(TOP), sum(1 for r in TOP if r["grade"] == "A")), "",
       u"> 12-11（周五）公告批次，公告日≠拉取日（拉取 12-12 02:30）。**12-12 为周六 skipDays，arXiv 无新公告组**。"
       u"单日组 **%d 槽位 / %d 篇唯一**；主池甄别 %d + 残差采纳 %d = **%d 篇**（`new` %d / `cross` %d）。"
       u"门③ 现算 **%.2f vs %.3f**（%d 条入窗 [%s, %s)、剔除本批）→ `heavy_day_raw=%s`、`blockbuster=%s`、margin **%+.3f**。"
       u"**必须保留的口径**：本批有 %d 篇 ≥4.20（%s），但门③ 未判重磅日，按 `grade_caliber` 统一记 **A** 并写 `grade_note`；"
       u"不得把「4 篇超 4.20」表述为「4 篇 S」。全批 A 占 %.1f%%（%d/%d）但天花板低于库内近 30 天均值，只能称「稳态高产日」。"
       u"来源结构：KW 24 / 残差采纳 16 / 标题扩展 6 / COOCC 6；残差率 4.0%% 为连续第 5 批低位；PARTIAL 4 篇（7.7%%）。"
       % (slots, uniq, len(rows) - RES["adopted"], RES["adopted"], len(rows), n_new, n_cross,
          G3["today_max"], G3["base"], G3["window_n"], G3["window_lo"], G3["window_hi"],
          str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), G3["margin"],
          len(ge420), u" / ".join(u"%s %.2f" % (r["id"], r["value"]) for r in ge420),
          100.0 * BC["A"] / len(rows), BC["A"], len(rows)), "",
       u"| # | 论文 | L1 | 分值 | 等级 | 证据 |", u"|---:|---|---|---:|---|---|"]
for i, r in enumerate(TOP, 1):
    det.append(u"| %d | %s | %s | %.2f | %s | %s |"
               % (i, r["title_zh"], r["l1"], r["value"], disp_grade(r), r["evidence"]))

assert L[-1].strip() == "", "文末应有空行"
L = L[:-1] + det + [""]

io.open(IDX, "w", encoding="utf-8").write("\n".join(L))
print("PATCHED %s  %d -> %d lines" % (IDX, orig, len(L)))
