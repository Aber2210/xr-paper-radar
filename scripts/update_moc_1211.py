# -*- coding: utf-8 -*-
"""生成 MOC-2026-12-11.md 并刷新 MOC-总索引.md 的固定触点（2026-12-11 批次）。"""
import collections, io, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-11", "2026-12-10"
rows = json.load(io.open("data/scored_1211.json", encoding="utf-8"))
gates = json.load(io.open("data/gates_1211.json", encoding="utf-8"))
rows.sort(key=lambda r: (-r["value"], r["id"]))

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


G1, G2, G3, RES, BC = gates["gate1"], gates["gate2"], gates["gate3"], gates["residual"], gates["batch_counts"]
TOP = [r for r in rows if r.get("in_top10")]
n_full = sum(1 for r in rows if r["evidence"] == "FULL")
n_part = len(rows) - n_full
gc = collections.Counter()
for _l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if _l.strip():
        gc[json.loads(_l)["grade"]] += 1
reg_n = sum(gc.values())
note_n = sum(1 for f in os.listdir("papers/notes") if f.endswith(".md"))
daily_n = len(os.listdir("papers/daily"))
moc_n = len([f for f in os.listdir("papers/MOC") if re.match(r"MOC-2026-\d{2}-\d{2}\.md$", f)])
n_new = sum(1 for r in rows if r.get("announce") == "new")
n_cross = sum(1 for r in rows if r.get("announce") == "cross")
topic = collections.Counter(r["track"] for r in TOP)
print("registry", reg_n, dict(gc), "notes", note_n, "daily", daily_n, "moc", moc_n)

# ---- 1. MOC-2026-12-11.md ----
head = (
    "# MOC · 2026-12-11\n\n"
    "> 公告日 **2026-12-10（周四）≠ 拉取日 2026-12-11（周五 02:30）**；本次处理 **12-10 单日公告组 %d 槽位 / %d 篇唯一**"
    "（7 分类 `show=500`，cs.AI 补采 1 页 merged 70，逐分类 `declared=got`）；12-11 组 02:30 尚未释放（公告时刻 08:00 北京时间，晚 5.5 小时）。"
    "**入馆 %d 篇（S %d / A %d / B %d / C %d）**，其中主池甄别 48 + 残差复核采纳 12；`Announce Type` 为 `new` %d / `cross` %d；"
    "Top10 最高 **%.2f**；门① %.3f / 门② %d 赛道 / 门③ %.2f vs %.3f（margin %+.3f，**临界通过**）→ 机械口径判重磅日、本批 %d 篇 S，"
    "但 margin 仅高出阈值 0.001，不宣称「整体突破」。\n\n"
    % (int(sum((v["new"][ANN]["declared"] or 0) for v in json.load(io.open("data/audit_1211_days.json", encoding="utf-8")).values())),
       len({k for k, v in json.load(io.open("data/newday_1211.json", encoding="utf-8")).items() if v[2] == ANN}),
       len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_new, n_cross, rows[0]["value"],
       G1["max_jaccard"], G2["n_tracks"], G3["today_max"], G3["base"], G3["margin"], BC.get("S", 0))
)

tbl = ["## 本批论文（按加权降序）", "", "| # | 论文 | 赛道 | 总分 | 等级 | 证据 | 笔记 |",
       "|---|---|---|---|---|---|---|"]
for i, r in enumerate(rows, 1):
    link = "→（C 级仅入馆）" if r["grade"] == "C" else "[→](../notes/%s)" % notes[r["id"]]
    tbl.append("| %d | %s | %s | %.2f | %s | %s | %s |"
               % (i, r["title_zh"], r["track"], r["value"], disp_grade(r), r["evidence"], link))

bul = ["", "## 批次要点", ""]
for r in rows:
    gist, nums = note_body(r["id"])
    if not gist:
        gist = r.get("gist", "")
    extra = ""
    if nums and not any(k in gist for k in ("%", "→", "×")):
        first = nums[0].split("（")[0].strip().rstrip("。")
        if first:
            extra = "（" + first + "）"
    bul.append("- **%s**（%s，%.2f %s）：%s%s"
               % (r["title_zh"], r["id"], r["value"], disp_grade(r), gist, extra))

io.open("papers/MOC/MOC-2026-12-11.md", "w", encoding="utf-8").write(
    head + "\n".join(tbl) + "\n" + "\n".join(bul) + "\n")
print("WROTE papers/MOC/MOC-2026-12-11.md rows=%d bullets=%d" % (len(rows), len(bul) - 3))

# ---- 2. 总索引 ----
IDX = "papers/MOC/MOC-总索引.md"
bak = IDX + ".bak-20261211"
if not os.path.exists(bak):
    shutil.copyfile(IDX, bak)
    print("BACKUP", bak)

L = io.open(IDX, encoding="utf-8").read().split("\n")
orig = len(L)

old = u"累计 **1,928 篇**；跨度 2026-09-15 ~ 2026-12-09"
new = u"累计 **1,988 篇**；跨度 2026-09-15 ~ 2026-12-10"
assert L[3].count(old) == 1, "文献库计数行不匹配"
L[3] = L[3].replace(old, new)

L[3] = L[3].rstrip() + (
    u" **2026-12-11 周五处理 12-10 公告批次（单日组 667 槽位 / 542 唯一；入馆 60 篇 = 主池 48 + 残差采纳 12，"
    u"S5/A37/B15/C3；门③ 4.58 vs 4.529 / margin +0.051、blockbuster=true（临界通过，仅高阈值 0.001）→ 5 篇 S；"
    u"COOCC 加负向共现，误挡 3 篇已捞回）**。"
)

note = (
    u"> **状态注记（2026-12-11）**：周五 02:30，处理 **2026-12-10（周四）公告批次**（公告日≠拉取日，诚实口径）。"
    u"**积压/时点**：12-10 组于 12-10 00:00 UTC（08:00 北京时间）释放，早于本次运行 → 单日组可见；"
    u"12-11 组 02:30 尚未释放（公告时刻晚于运行 5.5 小时），故本批**只含 12-10 组**，不含 12-11 提交。"
    u"**listing 对账**（`scripts/audit_listing_1211.py`）：7/7 分类 `declared=got`，最新公告日全部 2026-12-10，"
    u"组内 **667 槽位 / 542 篇唯一**（cs.CV 243 / cs.GR 15 / cs.HC 29 / cs.MM 9 / cs.RO 107 / cs.AI 255 / eess.IV 9；"
    u"cs.AI 首页仅列 245 条 → 自动补采 1 页 merged 70）。"
    u"**上一公告组复核**：12-09 组 597 篇唯一中已入馆 67、未入馆 **530 篇全部落入 12-10 批处置集合**"
    u"（xr_pool 116 / nonxr 481 / old_replace 34 / residual 20）→ **0 漏网、无 backfill**；`unhandled=0`。"
    u"**RSS**（`fetch_rss.py --no-filter`）**828 条**（`new` 373 / `cross` 169 / `replace` 286），`published` 全为 2026-12-10；"
    u"listing 542 篇 **100%% 被 RSS 覆盖**（coverage 1.0000）→ 免 `id_list` 补采；与上一批文件比对 `cur_only=798`，非陈旧 feed。"
    u"**甄别（三层召回 + 负向共现）**：摘要级 KW 命中 **62**（保留 34）+ 标题级扩展补扫 **31**（保留 8）+ COOCC 共现 **9**（保留 3）"
    u"= 102 候选 + 负向规则误伤捞回 3（2612.15307 / 2612.15486 / 2612.14580）= **105**；逐条人工判读剔除 **57** 篇"
    u"（泛 CV/视频处理 24 / 机器人操作与具身策略 22 / 遥感测绘与工业监测 5 / 医疗影像 3 / 其他 3）→ **主池 48 篇**。"
    u"**COOCC 负向共现（12-10 记忆要求）**：broad 词必须同时命中视觉-3D 锚点且不得出现 LLM/RL 语境词；共挡下 **13 条**，"
    u"其中 3 条经人工复核为误挡（`agentic` / `reasoning` 触发的 WorldScape 3.0、CROSSBOW、AtlasFunGraph）→ 误挡率 23.1%%，"
    u"COOCC 保留率由 12-10 的 23.3%% 升至 33.3%%，规则方向正确但需把负向词限定在「与 LLM/文本语境共现」时才生效。"
    u"**残差复核**：`residual_scan.py dump 1211` 扫描 **%d 条**非 XR、3 个 batch（190/190/60）逐条读完、疑似漏检 **%d 条（%.2f%%）**、"
    u"**采纳 %d 条**（内容生成 3 / 化身与人体 3 / 重建与SLAM 3 / 渲染与显示 1 / 交互与输入 1 / 世界模型与仿真 1；"
    u"2.73%% 低于 12%% 升级线，且为近五批最低，说明 KW + 标题扩展 + COOCC 三层已基本覆盖）。"
    u"**合并入馆 %d 篇（S %d / A %d / B %d / C %d）**，`Announce Type` `new` %d / `cross` %d；召回来源 KW 34 / RESIDUAL 12 / TITLE_EXTRA 8 / COOCC 3 / COOCC_RECOVERED 3。"
    u"**全文**：**%d × L0/FULL + %d × L1/PARTIAL**（PARTIAL 为 2612.15059：arXiv HTML 404 + ar5iv 仅摘要落地页，按摘要级评估并显式声明）；"
    u"串行 3s/篇，manifest 覆盖 60/60（累计 308，未复现 O-15）。"
    u"**三关**：门① **%.3f**（%s vs 库内 %s）PASS；门② **%d 赛道**（%s，纯值即达、未回补）PASS；"
    u"门③ **%.2f vs %.3f**（窗口 [%s, %s)、**%d 条入窗**、按 batch 剔除本批）→ margin **%+.3f**、`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s`"
    u" → **机械口径重磅日，%d 篇 S（临界通过，margin 仅高阈值 0.001）**。"
    u"**敏感性留痕**：2612.14607 SpatialRT 的 PER 若由 5 改记 4 → 值 4.43、margin −0.099 → S 全部撤回；"
    u"故本批只能表述为「单批强批次 / 单篇能力级突破」，不得称整体突破，也不得与「窗口最高分 4.65」混淆（本批最高 4.58 < 4.65）。"
    u"**Top10**：%s。"
    u"registry **%d**（S%d / A%d / B%d / C%d）、笔记 **%d**、daily **%d**、MOC **%d**（%d 篇全部入馆，C 级 %d 篇仅入馆不出笔记）。"
    % (
        RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"],
        len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_new, n_cross,
        n_full, n_part,
        G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G2["n_tracks"],
        u" / ".join(u"%s %d" % (k, v) for k, v in G2["top10_tracks"].items()),
        G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"],
        G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(),
        str(G3["s_awarded"]).lower(), BC.get("S", 0),
        u" · ".join(u"%s %s %.2f" % (r["id"], r["title_zh"].split(u"：")[0][:16], r["value"]) for r in TOP),
        reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n, len(rows), BC["C"],
    )
)
hits = [i for i, l in enumerate(L) if l.startswith(u"> **状态注记（2026-12-10）**")]
assert len(hits) == 1, "12-10 注记行定位失败"
L.insert(hits[0] + 1, note)


def sub_line(prefix, newline):
    h = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(h) == 1, "定位失败: " + prefix
    L[h[0]] = newline


sub_line(u"| 最新一期 |", u"| 最新一期 | [MOC · 2026-12-11](./MOC-2026-12-11.md) |")
sub_line(u"| 上一期 |", u"| 上一期 | [MOC · 2026-12-10](./MOC-2026-12-10.md)（12-08 / 12-09 均为真实批次，无状态日） |")
sub_line(u"| 某篇论文的细节 |", u"| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |" % note_n)
sub_line(u"| 最新运行状态 |",
         u"| 最新运行状态 | [运行报告 2026-12-11](../../reports/XR-Daily-Report-2026-12-11.md)"
         u"（12-10 周四公告批次·单日组 667 槽位 / 542 唯一；主池 48 + 残差采纳 12 = **%d 篇**，S%d/A%d/B%d/C%d；"
         u"门③ %.2f ≥ %.3f，margin %+.3f、blockbuster=true（**临界，仅高 0.001**）；listing 542 ⊂ RSS 828 覆盖 1.0000；"
         u"COOCC 加负向共现、误挡 3 篇已捞回；全文 %d FULL + %d PARTIAL；门① %.3f、门② %d 赛道；registry %d、笔记 %d） |"
         % (len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"],
            G3["today_max"], G3["base"], G3["margin"], n_full, n_part,
            G1["max_jaccard"], G2["n_tracks"], reg_n, note_n))

lu = [i for i, l in enumerate(L) if l.startswith(u"*最后更新：")]
assert len(lu) == 1, "最后更新行定位失败"
L[lu[0]] = (
    u"*最后更新：2026-12-11（处理 **2026-12-10 周四公告批次**，公告日≠拉取日；12-10 组 667 槽位 / 542 唯一，"
    u"7/7 分类 `declared=got`（cs.AI 补 70）；12-11 组 02:30 未释放；12-09 组 597 唯一中未入馆 530 全在上批处置集合 → **0 漏网免 backfill**；"
    u"RSS `--no-filter` 828 条（new 373 / cross 169 / replace 286）全 `published=2026-12-10`，listing 覆盖 **1.0000** → 免 `id_list`；"
    u"KW 62 + 标题扩展 31 + **COOCC 9** = 102（+ 误伤捞回 3）→ 手工剔 57 → **主池 48**；"
    u"残差扫描 440 条 / 疑似 12（2.73%%）/ 采纳 12 → **入馆 %d 篇 S%d/A%d/B%d/C%d**；"
    u"全文 %d FULL + %d L1/PARTIAL；门① **%.3f** PASS、门② **%d 赛道** PASS、门③ **%.2f ≥ %.3f**（[%s, %s)、"
    u"%d 条入窗、剔除本批）margin **%+.3f** / `heavy_day_raw=%s` / `blockbuster=%s` → **机械判定重磅日、%d 篇 S（临界通过）**"
    u"（SpatialRT 4.58 · SCALE 4.50 · Atosek 4.42 · BEEP 4.22 · Aion 4.20）；registry **%d**（S%d/A%d/B%d/C%d）、笔记 **%d**、daily **%d**、MOC **%d**）*"
    % (len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_full, n_part,
       G1["max_jaccard"], G2["n_tracks"], G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"],
       G3["window_n"], G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(),
       BC.get("S", 0), reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n)
)

row = (u"| 2026-12-11 | [MOC-2026-12-11](./MOC-2026-12-11.md) | "
       u"XR %d（Top10 实数 %d）· S%d/A%d/B%d/C%d · **机械判定重磅日（门③ %.2f ≥ %.3f，margin %+.3f、blockbuster=true，临界仅高 0.001）** | "
       u"12-10 周四公告批次（单日组 667 槽位 / 542 唯一；12-11 组 02:30 未释放）主池 48 + 残差采纳 12 = %d 篇"
       u"（`new` %d / `cross` %d）；listing 542 ⊂ RSS 828 覆盖 1.0000 → 免 id_list；KW 62 + 标题扩展 31 + COOCC 9 = 102（+捞回 3）→ 手工剔 57；"
       u"门② %d 赛道未回补；全文 %d × L0/FULL + %d × L1/PARTIAL；S = SpatialRT 4.58（200× 具身仿真）/ SCALE 4.50（SLAM 尺度漂移）/ "
       u"Atosek 4.42（亚厘米 XR 跟踪）/ BEEP 4.22（实体信念空间感知）/ Aion 4.20（连续时间 4D） |"
       % (len(rows), len(TOP), BC.get("S", 0), BC["A"], BC["B"], BC["C"],
          G3["today_max"], G3["base"], G3["margin"], len(rows), n_new, n_cross,
          G2["n_tracks"], n_full, n_part))
hits = [i for i, l in enumerate(L) if l.startswith(u"| 2026-12-10 | [MOC-2026-12-10]")]
assert len(hits) == 1, "12-10 批次行定位失败"
L.insert(hits[0] + 1, row)

det = ["", u"### 2026-12-11 新增（Top10 实数 %d 篇：%d S / %d A，机械判定重磅日但为临界通过）" % (len(TOP), BC.get("S", 0), sum(1 for r in TOP if r["grade"] == "A")), "",
       u"> 12-10（周四）公告批次，公告日≠拉取日（拉取 12-11 02:30）。12-11 组尚未释放（08:00 北京时间）。"
       u"单日组 **667 槽位 / 542 篇唯一**；主池甄别 48 + 残差采纳 12 = **%d 篇**（`new` %d / `cross` %d）。"
       u"门③ 现算 **%.2f vs %.3f**（%d 条入窗 [%s, %s)、剔除本批）→ `heavy_day_raw=%s`、`blockbuster=%s`、margin **%+.3f**。"
       u"**必须保留的限定**：margin 仅高出阈值 0.001，属临界通过；若 2612.14607 的 PER 由 5 改记 4，其值 4.58→4.43、margin 转 −0.099、S 全部撤回。"
       u"本批最高分 4.58 **低于**库内 30 天最高分 4.65（2612.12068 One-VIO），故不得称「史上最强」或「整体突破」。"
       u"来源结构：KW 34 / 残差采纳 12 / 标题扩展 8 / COOCC 3 / 负向规则捞回 3；残差率 2.73%% 为近五批最低。"
       % (len(rows), n_new, n_cross, G3["today_max"], G3["base"], G3["window_n"],
          G3["window_lo"], G3["window_hi"], str(G3["heavy_day_raw"]).lower(),
          str(G3["blockbuster"]).lower(), G3["margin"]), "",
       u"| # | 论文 | 赛道 | 分值 | 等级 | 证据 |", u"|---:|---|---|---:|---|---|"]
for i, r in enumerate(TOP, 1):
    det.append(u"| %d | %s | %s | %.2f | %s | %s |"
               % (i, r["title_zh"], r["track"], r["value"], disp_grade(r), r["evidence"]))

assert L[-1].strip() == "", "文末应有空行"
L = L[:-1] + det + [""]

io.open(IDX, "w", encoding="utf-8").write("\n".join(L))
print("PATCHED %s  %d -> %d lines" % (IDX, orig, len(L)))
