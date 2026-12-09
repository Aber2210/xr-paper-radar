# -*- coding: utf-8 -*-
"""生成 MOC-2026-12-10.md 并刷新 MOC-总索引.md 的固定触点（2026-12-10 批次）。"""
import collections, io, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-10", "2026-12-09"
rows = json.load(io.open("data/scored_1210.json", encoding="utf-8"))
gates = json.load(io.open("data/gates_1210.json", encoding="utf-8"))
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
daily_n = 101
moc_n = sum(1 for f in os.listdir("papers/MOC") if f.endswith(".md") and f != "MOC-总索引.md") + 1
n_new = sum(1 for r in rows if r.get("announce") == "new")
n_cross = sum(1 for r in rows if r.get("announce") == "cross")
print("registry counts", reg_n, dict(gc), "notes", note_n, "moc", moc_n)

# ---- 1. MOC-2026-12-10.md ----
head = (
    "# MOC · 2026-12-10\n\n"
    "> 公告日 **2026-12-09（周三）≠ 拉取日 2026-12-10（周四 02:30）**；本次处理 **12-09 单日公告组 712 槽位 / 597 篇唯一**"
    "（7 分类 `show=500`，cs.CV 补 261 / cs.AI 补 366，逐分类 `declared=got`）；12-10 组 02:30 尚未释放（公告时刻 08:00 北京时间，晚 5.5 小时）。"
    "**入馆 67 篇（S %d / A %d / B %d / C %d）**，其中主池甄别 47 + 残差复核采纳 20；`Announce Type` 为 `new` %d / `cross` %d；"
    "Top10 最高 **%.2f**；门① %.3f / 门② %d 赛道 / 门③ %.2f vs %.3f（margin %+.3f、`heavy_day_raw=%s`、`blockbuster=%s`）→ **重磅日，本批 %d 篇 S**。\n\n"
    % (BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_new, n_cross, rows[0]["value"],
       G1["max_jaccard"], G2["n_tracks"], G3["today_max"], G3["base"], G3["margin"],
       str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), BC.get("S", 0))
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

io.open("papers/MOC/MOC-2026-12-10.md", "w", encoding="utf-8").write(
    head + "\n".join(tbl) + "\n" + "\n".join(bul) + "\n")
print("WROTE papers/MOC/MOC-2026-12-10.md rows=%d bullets=%d" % (len(rows), len(bul) - 3))

# ---- 2. 总索引 ----
IDX = "papers/MOC/MOC-总索引.md"
bak = IDX + ".bak-20261210"
if not os.path.exists(bak):
    shutil.copyfile(IDX, bak)
    print("BACKUP", bak)

L = io.open(IDX, encoding="utf-8").read().split("\n")
orig = len(L)

old = u"累计 **1,861 篇**；跨度 2026-09-15 ~ 2026-12-08"
new = u"累计 **1,928 篇**；跨度 2026-09-15 ~ 2026-12-09"
assert L[3].count(old) == 1, "文献库计数行不匹配"
L[3] = L[3].replace(old, new)

tail_old = u"LoopMap 4.57 与视差盲 4.30 记 S）**。"
assert L[3].rstrip().endswith(tail_old), "文献库行尾部不匹配"
L[3] = L[3].rstrip() + (
    u" **2026-12-10 周四处理 12-09 公告批次（单日组 712 槽位 / 597 唯一；入馆 67 篇 = 主池 47 + 残差采纳 20，"
    u"S2/A35/B24/C6；门③ 4.65 vs 4.507 / margin +0.143、blockbuster=true → 重磅日，One-VIO 4.65 与 Atlas 4.20 记 S；"
    u"新增 COOCC 共现召回通道，命中世界模型族 6 篇）**。"
)

note = (
    u"> **状态注记（2026-12-10）**：周四 02:30，处理 **2026-12-09（周三）公告批次**（公告日≠拉取日，诚实口径）。"
    u"**积压/时点**：12-09 组于 12-09 00:00 UTC（08:00 北京时间）释放，早于本次运行 → 单日组可见；"
    u"12-10 组 02:30 尚未释放（公告时刻晚于运行 5.5 小时），故本批**只含 12-09 组**，不含 12-10 提交。"
    u"**listing 对账**（`scripts/audit_listing_1210.py`）：7/7 分类 `declared=got`，最新公告日全部 2026-12-09，"
    u"组内 **712 槽位 / 597 篇唯一**（cs.CV 221 / cs.GR 12 / cs.HC 23 / cs.MM 9 / cs.RO 124 / cs.AI 315 / eess.IV 8；"
    u"首页 `show=500` 截断，cs.CV 补采 merged 261、cs.AI 补采 merged 366）。"
    u"**上一公告组复核**：12-08 组 1,223 篇唯一（上批权威集合）中未入馆 **1,120 篇全部落入 12-09 批处置集合**"
    u"（xr_pool / nonxr / old_replace / residual 的并集）→ **0 漏网、无 backfill**；`unhandled 0`。"
    u"**RSS**（`fetch_rss.py --no-filter`）**873 条**（`new` 403 / `cross` 194 / `replace` 276），`published` 全为 2026-12-09；"
    u"listing 597 篇 **100%% 被 RSS 覆盖**（coverage 1.0000）→ 免 `id_list` 补采；与上一批文件比对 `cur_only=832`，非陈旧 feed。"
    u"**甄别（三层召回）**：摘要级 KW 命中 **55** + 标题级扩展补扫 **31** + **本批新增 COOCC 共现规则 30** = **116**（库内已有 0）→ "
    u"逐条人工判读剔除 **69** 篇（泛 CV / 医疗影像 / 遥感 / 机器人操作与 VLA / UAV / 自动驾驶 / GUI 文档 / 语音 / 量子等）→ **主池 47 篇**。"
    u"**COOCC 通道**：本批首次上线「宽词 × 锚点词共现」规则（`world model` / `4D scene` / `articulated` / `revisit` / `3D memory` / `digital twin` 等 12 词 × "
    u"3D 锚点 20 词），命中 30 条、精确率 **7/30 = 23.3%%**（低于 KW 56.4%%、标题扩展 29.0%%），但**补上了连续三批的世界模型盲区**"
    u"（采纳 7 篇全部落在世界模型与仿真 6 / 评估与数据集 1，分值 3.27–3.85）；精确率偏低源于「world model」在 LLM/RL 论文中的语义漂移 → 下批改负向共现。"
    u"**残差复核**：`residual_scan.py dump 1210` 扫描 **%d 条**非 XR、3 个 batch 逐条读完、疑似漏检 **%d 条（%.2f%%）**、**采纳 %d 条**"
    u"（化身与人体 %d / 重建与SLAM %d / 内容生成 %d / 神经渲染 %d / 渲染与显示 %d / 系统与平台 %d / 触觉与多模态 %d / 世界模型与仿真 %d；"
    u"4.16%% 低于 12%% 升级线，为近四批最低）。"
    u"**合并入馆 %d 篇（S %d / A %d / B %d / C %d）**，`Announce Type` `new` %d / `cross` %d；召回来源 KW 31 / RESIDUAL 20 / TITLE_EXTRA 9 / COOCC 7。"
    u"**全文**：**%d × L0/FULL + %d × L1/PARTIAL**（PARTIAL 为 arXiv HTML 404 + ar5iv 仅摘要落地页：2612.12671 / 2612.12910 / 2612.13255，按摘要级评估并显式声明）；"
    u"串行 3s/篇，manifest 覆盖 67/67（累计 248，未复现 O-15）。"
    u"**三关**：门① **%.3f**（%s vs 库内 %s）PASS；门② **%d 赛道**（重建与SLAM 3 / 世界模型与仿真 2 / 内容生成 2 / 化身与人体 1 / 触觉与多模态 1 / 神经渲染 1，纯值即达、未回补）PASS；"
    u"门③ **%.2f vs %.3f**（窗口 [%s, %s)、**%d 条入窗**、按 batch 剔除本批）→ margin **%+.3f**、`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **重磅日，%d 篇 S**。"
    u"**Top10**：%s。"
    u"registry **%d**（S%d / A%d / B%d / C%d）、笔记 **%d**、daily **%d**、MOC **%d**（67 篇全部入馆，C 级 6 篇仅入馆不出笔记）。"
    % (
        RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"],
        RES["by_track"].get(u"化身与人体", 0), RES["by_track"].get(u"重建与SLAM", 0),
        RES["by_track"].get(u"内容生成", 0), RES["by_track"].get(u"神经渲染", 0),
        RES["by_track"].get(u"渲染与显示", 0), RES["by_track"].get(u"系统与平台", 0),
        RES["by_track"].get(u"触觉与多模态", 0), RES["by_track"].get(u"世界模型与仿真", 0),
        len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"], n_new, n_cross,
        n_full, n_part,
        G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G2["n_tracks"],
        G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"],
        G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(),
        str(G3["s_awarded"]).lower(), BC.get("S", 0),
        u" · ".join(u"%s %s %.2f" % (r["id"], r["title_zh"].split(u"：")[0][:16], r["value"]) for r in TOP),
        reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n,
    )
)
hits = [i for i, l in enumerate(L) if l.startswith(u"> **状态注记（2026-12-09）**")]
assert len(hits) == 1, "12-09 注记行定位失败"
L.insert(hits[0] + 1, note)


def sub_line(prefix, newline):
    h = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(h) == 1, "定位失败: " + prefix
    L[h[0]] = newline


sub_line(u"| 最新一期 |", u"| 最新一期 | [MOC · 2026-12-10](./MOC-2026-12-10.md) |")
sub_line(u"| 上一期 |", u"| 上一期 | [MOC · 2026-12-09](./MOC-2026-12-09.md)（12-06 / 12-07 为状态日无 MOC） |")
sub_line(u"| 某篇论文的细节 |", u"| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |" % note_n)
sub_line(u"| 最新运行状态 |",
         u"| 最新运行状态 | [运行报告 2026-12-10](../../reports/XR-Daily-Report-2026-12-10.md)"
         u"（12-09 周三公告批次·单日组 712 槽位 / 597 唯一；主池 47 + 残差采纳 20 = **67 篇**，S2/A35/B24/C6、**2 S**"
         u"（门③ 4.65 ≥ 4.507，margin +0.143、blockbuster=true）；listing 597 ⊂ RSS 873 覆盖 1.0000；"
         u"新增 COOCC 共现通道（命中 30、精确率 23.3%%）；全文 %d FULL + %d PARTIAL；门① 0.312、门② 6 赛道；registry %d、笔记 %d） |"
         % (n_full, n_part, reg_n, note_n))

lu = [i for i, l in enumerate(L) if l.startswith(u"*最后更新：")]
assert len(lu) == 1, "最后更新行定位失败"
L[lu[0]] = (
    u"*最后更新：2026-12-10（处理 **2026-12-09 周三公告批次**，公告日≠拉取日；12-09 组 712 槽位 / 597 唯一，"
    u"7/7 分类 `declared=got`（cs.CV 补 261、cs.AI 补 366）；12-10 组 02:30 未释放；12-08 组 1,223 唯一中未入馆 1,120 全在上批处置集合 → **0 漏网免 backfill**；"
    u"RSS `--no-filter` 873 条（new 403 / cross 194 / replace 276）全 `published=2026-12-09`，listing 覆盖 **1.0000** → 免 `id_list`；"
    u"KW 55 + 标题扩展 31 + **COOCC 30** = 116 → 手工剔 69 → **主池 47**；"
    u"残差扫描 481 条 / 疑似 20（4.16%%）/ 采纳 20 → **入馆 67 篇 S2/A35/B24/C6**；"
    u"全文 %d FULL + %d L1/PARTIAL；门① **0.312** PASS、门② **6 赛道** PASS、门③ **4.65 ≥ 4.507**（[2026-11-10, 2026-12-10)、"
    u"1,030 条入窗、剔除本批）margin **+0.143** / `heavy_day_raw=true` / `blockbuster=true` → **重磅日，2 篇 S**"
    u"（One-VIO 4.65 · Atlas 4.20）；registry **%d**（S%d/A%d/B%d/C%d）、笔记 **%d**、daily **%d**、MOC **%d**）*"
    % (n_full, n_part, reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n)
)

row = (u"| 2026-12-10 | [MOC-2026-12-10](./MOC-2026-12-10.md) | "
       u"XR 67（Top10 实数 10）· 2S/35A/24B/6C · **重磅日（门③ 4.65 ≥ 4.507，margin +0.143、blockbuster=true）** | "
       u"12-09 周三公告批次（单日组 712 槽位 / 597 唯一；12-10 组 02:30 未释放）主池 47 + 残差采纳 20 = 67 篇"
       u"（`new` %d / `cross` %d）；listing 597 ⊂ RSS 873 覆盖 1.0000 → 免 id_list；KW 55 + 标题扩展 31 + COOCC 30 = 116 → 手工剔 69；"
       u"门② 6 赛道未回补；全文 %d × L0/FULL + %d × L1/PARTIAL；S = One-VIO 4.65（免标定 VIO）与 Atlas 4.20（重建-生成统一视图合成） |"
       % (n_new, n_cross, n_full, n_part))
hits = [i for i, l in enumerate(L) if l.startswith(u"| 2026-12-09 | [MOC-2026-12-09]")]
assert len(hits) == 1, "12-09 批次行定位失败"
L.insert(hits[0] + 1, row)

det = ["", u"### 2026-12-10 新增（Top10 实数 10 篇：2 S / 8 A，重磅日）", "",
       u"> 12-09（周三）公告批次，公告日≠拉取日（拉取 12-10 02:30）。12-10 组尚未释放（08:00 北京时间）。"
       u"单日组 **712 槽位 / 597 篇唯一**；主池甄别 47 + 残差采纳 20 = **67 篇**（`new` %d / `cross` %d）。"
       u"门③ 现算 **4.65 vs 4.507**（1,030 条入窗 [2026-11-10, 2026-12-10)、剔除本批）→ `heavy_day_raw=true`、"
       u"`blockbuster=true`、margin **+0.143** → **重磅日**，One-VIO 4.65 与 Atlas 4.20 记 **S**。"
       u"**替代读数留痕**：若 One-VIO 的 PER 由 5 改记 4 则 today_max 4.55、margin +0.043 < 0.05 → 退为非重磅日、S 撤回；"
       u"Atlas 4.20 恰在 S 线上，NOV 若判 4 则 4.00 记 A。故本批只能表述为**单篇能力级突破**，不得称整体突破。"
       u"本批 Top10 有 2 席（EdenLive 3.93 / VimoTracker 3.93）来自残差复核采纳；COOCC 通道 7 篇全为世界模型族、无一进 Top10（3.27–3.85）。" % (n_new, n_cross), "",
       u"| # | 论文 | 赛道 | 分值 | 等级 | 证据 |", u"|---:|---|---|---:|---|---|"]
for i, r in enumerate(TOP, 1):
    det.append(u"| %d | %s | %s | %.2f | %s | %s |"
               % (i, r["title_zh"], r["track"], r["value"], disp_grade(r), r["evidence"]))

assert L[-1].strip() == "", "文末应有空行"
L = L[:-1] + det + [""]

io.open(IDX, "w", encoding="utf-8").write("\n".join(L))
print("PATCHED %s  %d -> %d lines" % (IDX, orig, len(L)))
