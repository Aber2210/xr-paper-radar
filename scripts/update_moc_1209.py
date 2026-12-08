# -*- coding: utf-8 -*-
"""生成 MOC-2026-12-09.md 并刷新 MOC-总索引.md 的固定触点（2026-12-09 批次）。"""
import collections, io, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-09", "2026-12-08"
rows = json.load(io.open("data/scored_1209.json", encoding="utf-8"))
gates = json.load(io.open("data/gates_1209.json", encoding="utf-8"))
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
reg_n, note_n, daily_n, moc_n = sum(gc.values()), sum(1 for f in os.listdir("papers/notes") if f.endswith(".md")), 100, 82
print("registry counts", reg_n, dict(gc))

# ---- 1. MOC-2026-12-09.md ----
head = (
    "# MOC · 2026-12-09\n\n"
    "> 公告日 **2026-12-08（周二）≠ 拉取日 2026-12-09（周三 02:30）**；本次处理 **12-08 单日公告组 1,403 槽位 / 1,223 篇唯一**"
    "（7 分类 `show=500`，cs.CV 540 / cs.AI 551 触发补页，逐分类 `declared=got`）；12-09 组 02:30 尚未释放（公告时刻 08:00 北京时间，晚 5.5 小时）。"
    "**入馆 103 篇（S %d / A %d / B %d / C %d）**，其中主池甄别 83 + 残差复核采纳 20；`Announce Type` 为 `new` 79 / `cross` 24；"
    "Top10 最高 **%.2f**；门① %.3f / 门② %d 赛道 / 门③ %.2f vs %.3f（margin %+.3f、`heavy_day_raw=%s`、`blockbuster=%s`）→ **重磅日，本批 %d 篇 S**。\n\n"
    % (BC.get("S", 0), BC["A"], BC["B"], BC["C"], rows[0]["value"], G1["max_jaccard"], G2["n_tracks"],
       G3["today_max"], G3["base"], G3["margin"], str(G3["heavy_day_raw"]).lower(),
       str(G3["blockbuster"]).lower(), BC.get("S", 0))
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

io.open("papers/MOC/MOC-2026-12-09.md", "w", encoding="utf-8").write(
    head + "\n".join(tbl) + "\n" + "\n".join(bul) + "\n")
print("WROTE papers/MOC/MOC-2026-12-09.md rows=%d bullets=%d" % (len(rows), len(bul) - 3))

# ---- 2. 总索引 ----
IDX = "papers/MOC/MOC-总索引.md"
bak = IDX + ".bak-20261209"
if not os.path.exists(bak):
    shutil.copyfile(IDX, bak)
    print("BACKUP", bak)

L = io.open(IDX, encoding="utf-8").read().split("\n")
orig = len(L)

old = "累计 **1,758 篇**；跨度 2026-09-15 ~ 2026-12-07"
new = "累计 **1,861 篇**；跨度 2026-09-15 ~ 2026-12-08"
assert L[3].count(old) == 1, "文献库计数行不匹配"
L[3] = L[3].replace(old, new)

tail_old = "本批无 S——4.39/4.32/4.30/4.27/4.22 五篇达 S 线均记 A†）**。"
assert L[3].rstrip().endswith(tail_old), "文献库行尾部不匹配"
L[3] = L[3].rstrip() + (
    " **2026-12-09 周三处理 12-08 公告批次（单日组 1,403 槽位 / 1,223 唯一；入馆 103 篇 = 主池 83 + 残差采纳 20，"
    "S2/A48/B40/C13；门③ 4.57 vs 4.493 / margin +0.077、blockbuster=true → 重磅日，LoopMap 4.57 与视差盲 4.30 记 S）**。"
)

note = (
    "> **状态注记（2026-12-09）**：周三 02:30，处理 **2026-12-08（周二）公告批次**（公告日≠拉取日，诚实口径）。"
    "**积压/时点**：12-08 组于 12-08 00:00 UTC（08:00 北京时间）释放，早于本次运行 → 单日组可见；"
    "12-09 组 02:30 尚未释放（公告时刻晚于运行 5.5 小时），故本批**只含 12-08 组**，不含 12-09 提交。"
    "**listing 对账**（`scripts/audit_listing_1209.py`）：7/7 分类 `declared=got`，最新公告日全部 2026-12-08，"
    "组内 **1,403 槽位 / 1,223 篇唯一**（cs.CV 540 / cs.GR 32 / cs.HC 66 / cs.MM 17 / cs.RO 253 / cs.AI 551 / eess.IV 35；"
    "cs.CV、cs.AI 各补 1 页，skip=500 分别 merged 40 / 51）。"
    "**上一公告组复核**：12-07 组 470 篇唯一（上批权威集合）中未入馆 **412 篇全部落入 12-08 批处置集合**"
    "（xr_pool 73 / nonxr 397 / old_replace 24 / residual 19 的并集）→ **0 漏网、无 backfill**；"
    "今日 5 分类复采 115 槽位 + cs.CV/cs.AI 分页补采 446 条，覆盖 465/470（另 5 篇已入馆且被新组挤出分页可达范围）。"
    "**RSS**（`fetch_rss.py --no-filter`）**1,825 条**（`new` 867 / `cross` 356 / `replace` 602），`published` 全为 2026-12-08；"
    "listing 1,223 篇 **100%% 被 RSS 覆盖**（coverage 1.0000）→ 免 `id_list` 补采；与上一批文件比对 `cur_only=1807`，非陈旧 feed。"
    "**甄别**：摘要级 KW 命中 **145** + 标题级扩展补扫 **59** = **204**（库内已有 0）→ 逐条人工判读剔除 **121** 篇"
    "（泛 CV / 医疗影像 / 遥感 / 机器人操作与 VLA / UAV / 自动驾驶 / GUI 文档 / 语音 / 量子等）→ **主池 83 篇**。"
    "**残差复核**：`residual_scan.py dump 1209` 扫描 **%d 条**非 XR、6 个 batch 逐条读完（三组并行复核）、疑似漏检 **%d 条（%.2f%%）**、**采纳 %d 条**"
    "（重建与SLAM %d / 内容生成 %d / 化身与人体 %d / 世界模型与仿真 %d / 感知与认知 %d / 交互与输入 %d / 渲染与显示 %d 等；"
    "7.36%% 低于 12%% 升级线，但「4D 场景生成 / 世界模型 / 3D 资产铰接」仍是主要盲区）。"
    "**合并入馆 %d 篇（S %d / A %d / B %d / C %d）**，`Announce Type` `new` 79 / `cross` 24。"
    "**全文**：**%d × L0/FULL + %d × L1/PARTIAL**（PARTIAL 为 arXiv HTML 404 + ar5iv 仅摘要页：2612.08881 / 2612.10668 / 2612.08793 / 2612.10725，按摘要级评估并显式声明）；串行 3s，manifest 覆盖 103/103（未复现 O-15）。"
    "**三关**：门① **%.3f**（%s vs 库内 %s）PASS；门② **%d 赛道**（重建 4 / 内容 2 / 感知 2 / 化身 1 / 世界模型 1，纯值即达、未回补）PASS；"
    "门③ **%.2f vs %.3f**（窗口 [%s, %s)、**%d 条入窗**、按 batch 剔除本批）→ margin **%+.3f**、`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **重磅日，%d 篇 S**。"
    "**Top10**：%s。"
    "registry **%d**（S26 / A%d / B%d / C%d）、笔记 **%d**、daily **%d**、MOC **%d**（103 篇全部入馆，C 级 13 篇仅入馆不出笔记）。"
    % (
        RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"],
        RES["by_track"].get("重建与SLAM", 0), RES["by_track"].get("内容生成", 0),
        RES["by_track"].get("化身与人体", 0), RES["by_track"].get("世界模型与仿真", 0),
        RES["by_track"].get("感知与认知", 0), RES["by_track"].get("交互与输入", 0),
        RES["by_track"].get("渲染与显示", 0),
        len(rows), BC.get("S", 0), BC["A"], BC["B"], BC["C"],
        n_full, n_part,
        G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G2["n_tracks"],
        G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"],
        G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(),
        str(G3["s_awarded"]).lower(), BC.get("S", 0),
        " · ".join("%s %s %.2f" % (r["id"], r["title_zh"].split("：")[0][:16], r["value"]) for r in TOP),
        reg_n, gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n,
    )
)
hits = [i for i, l in enumerate(L) if l.startswith("> **状态注记（2026-12-08）**")]
assert len(hits) == 1, "12-08 注记行定位失败"
L.insert(hits[0] + 1, note)


def sub_line(prefix, newline):
    h = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(h) == 1, "定位失败: " + prefix
    L[h[0]] = newline


sub_line("| 最新一期 |", "| 最新一期 | [MOC · 2026-12-09](./MOC-2026-12-09.md) |")
sub_line("| 上一期 |", "| 上一期 | [MOC · 2026-12-08](./MOC-2026-12-08.md)（12-06 / 12-07 为状态日无 MOC） |")
sub_line("| 某篇论文的细节 |", "| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |" % note_n)
sub_line("| 最新运行状态 |",
         "| 最新运行状态 | [运行报告 2026-12-09](../../reports/XR-Daily-Report-2026-12-09.md)"
         "（12-08 周二公告批次·单日组 1,403 槽位 / 1,223 唯一；主池 83 + 残差采纳 20 = **103 篇**，S2/A48/B40/C13、**2 S**"
         "（门③ 4.57 ≥ 4.493，margin +0.077、blockbuster=true）；listing 1,223 ⊂ RSS 1,825 覆盖 1.0000；全文 %d FULL + %d PARTIAL；"
         "门① 0.364、门② 5 赛道；registry %d、笔记 %d） |" % (n_full, n_part, reg_n, note_n))

lu = [i for i, l in enumerate(L) if l.startswith("*最后更新：")]
assert len(lu) == 1, "最后更新行定位失败"
L[lu[0]] = (
    "*最后更新：2026-12-09（处理 **2026-12-08 周二公告批次**，公告日≠拉取日；12-08 组 1,403 槽位 / 1,223 唯一，"
    "7/7 分类 `declared=got`（cs.CV 补 40、cs.AI 补 51）；12-09 组 02:30 未释放；12-07 组 470 唯一复采 465/470、"
    "未入馆 412 全在上批处置集合 → **0 漏网免 backfill**；RSS `--no-filter` 1,825 条（new 867 / cross 356 / replace 602）"
    "全 `published=2026-12-08`，listing 覆盖 **1.0000** → 免 `id_list`；KW 145 + 标题扩展 59 = 204 → 手工剔 121 → **主池 83**；"
    "残差扫描 1,019 条 / 疑似 75（7.36%%）/ 采纳 20 → **入馆 103 篇 S2/A48/B40/C13**；"
    "全文 %d FULL + %d L1/PARTIAL；门① **0.364** PASS、门② **5 赛道** PASS、门③ **4.57 ≥ 4.493**（[2026-11-09, 2026-12-09)、"
    "927 条入窗、剔除本批）margin **+0.077** / `heavy_day_raw=true` / `blockbuster=true` → **重磅日，2 篇 S**"
    "（LoopMap 4.57 · 视差盲 4.30）；registry **%d**（S26/A%d/B%d/C%d）、笔记 **%d**、daily **%d**、MOC **%d**）*"
    % (n_full, n_part, reg_n, gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n)
)

row = ("| 2026-12-09 | [MOC-2026-12-09](./MOC-2026-12-09.md) | "
       "XR 103（Top10 实数 10）· 2S/48A/40B/13C · **重磅日（门③ 4.57 ≥ 4.493，margin +0.077、blockbuster=true）** | "
       "12-08 周二公告批次（单日组 1,403 槽位 / 1,223 唯一；12-09 组 02:30 未释放）主池 83 + 残差采纳 20 = 103 篇"
       "（`new` 79 / `cross` 24）；listing 1,223 ⊂ RSS 1,825 覆盖 1.0000 → 免 id_list；KW 145 + 标题扩展 59 = 204 → 手工剔 121；"
       "门② 5 赛道未回补；全文 %d × L0/FULL + %d × L1/PARTIAL；S = LoopMap 4.57（SfM 循环前馈）与视差盲 4.30（前馈 3D 重建诊断） |"
       % (n_full, n_part))
hits = [i for i, l in enumerate(L) if l.startswith("| 2026-12-08 | [MOC-2026-12-08]")]
assert len(hits) == 1, "12-08 批次行定位失败"
L.insert(hits[0] + 1, row)

det = ["", "### 2026-12-09 新增（Top10 实数 10 篇：2 S / 8 A，重磅日）", "",
       "> 12-08（周二）公告批次，公告日≠拉取日（拉取 12-09 02:30）。12-09 组尚未释放（08:00 北京时间）。"
       "单日组 **1,403 槽位 / 1,223 篇唯一**；主池甄别 83 + 残差采纳 20 = **103 篇**（`new` 79 / `cross` 24）。"
       "门③ 现算 **4.57 vs 4.493**（927 条入窗 [2026-11-09, 2026-12-09)、剔除本批）→ `heavy_day_raw=true`、"
       "`blockbuster=true`、margin **+0.077** → **重磅日**，LoopMap 4.57 与「视差盲」4.30 记 **S**。"
       "本批 Top10 有 2 席来自残差复核采纳（AtlasField 4.15 / 视差盲 4.30 之主池来源见各条 recall）。", "",
       "| # | 论文 | 赛道 | 分值 | 等级 | 证据 |", "|---:|---|---|---:|---|---|"]
for i, r in enumerate(TOP, 1):
    det.append("| %d | %s | %s | %.2f | %s | %s |"
               % (i, r["title_zh"], r["track"], r["value"], disp_grade(r), r["evidence"]))

assert L[-1].strip() == "", "文末应有空行"
L = L[:-1] + det + [""]

io.open(IDX, "w", encoding="utf-8").write("\n".join(L))
print("PATCHED %s  %d -> %d lines" % (IDX, orig, len(L)))
