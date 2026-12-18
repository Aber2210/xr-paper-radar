# -*- coding: utf-8 -*-
"""2026-12-19 批次：生成 MOC-2026-12-19.md / MOC-backfill-1219.md，并刷新 MOC-总索引.md。

红线：先备份 MOC-总索引.md.bak-20261219；不改 S 级总表；不破坏已有行（仅替换固定行 + 插入新行）。
本批事实：非重磅日（门③ 4.40 vs 4.586，margin -0.186，blockbuster=false）→ 0 篇 S；主批 53 篇 A35/B12/C6；
4 篇达 S 线记 A 带 grade_note；backfill-1219 3 篇 A2/C1；registry 2340 / notes 1864 / daily 114 / MOC 57。
"""
import collections, io, json, os, re, shutil
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-19", "2026-12-18"
ROWS = json.load(io.open("data/scored_1219.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1219.json", encoding="utf-8"))
G1, G2, G3, RES, BC = G["gate1"], G["gate2"], G["gate3"], G["residual"], G["batch_counts"]
BCM, BCB = G["batch_counts_main"], G["batch_counts_backfill"]
AUD = G["audit"]
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1219"]
assert len(MAIN) == 53 and len(BF) == 3, (len(MAIN), len(BF))
MAIN.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
BF.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
TOP = [r for r in MAIN if r["in_top10"]]
assert [r["id"] for r in TOP] == G["top10"], [r["id"] for r in TOP]
ge_s = sorted([r for r in MAIN if r["value"] >= S_MIN], key=lambda r: -r["value"])
s_rows = [r for r in MAIN if r["grade"] == "S"]
assert len(s_rows) == 0 and len(ge_s) == 4, (len(s_rows), len(ge_s))
assert not G3["blockbuster"] and not G3["s_awarded"] and not G3["heavy_day_raw"]
assert BCM == {"A": 35, "B": 12, "C": 6} and BCB == {"A": 2, "C": 1}
n_new = sum(1 for r in MAIN if r["announce"] == "new")
n_cross = sum(1 for r in MAIN if r["announce"] == "cross")
assert (n_new, n_cross) == (44, 9), (n_new, n_cross)
AUD_SLOTS, AUD_UNIQ = AUD["announce_slots"], AUD["announce_unique"]
assert (AUD_SLOTS, AUD_UNIQ) == (727, 604)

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


def first_month(pid):
    return "20%s-%s" % (pid[:2], pid[2:4])


def link_for(r):
    return "→（C 级仅入馆）" if r["grade"] == "C" else "[→](../notes/%s)" % notes[r["id"]]


# ---------------- 1) MOC-2026-12-19.md ----------------
L = []
A = L.append
A("# MOC · %s" % DAY)
A("")
A("> 公告日 **2026-12-18（周五 08:00 释放）≠ 拉取日 2026-12-19（周六 02:30）**；本次处理 **12-18 单日公告组 727 槽位 / 604 篇唯一**（7 分类 `show=500`，逐分类 `declared=got`）；12-19 组 02:30 尚未释放（早于 08:00 公告时刻）。")
A("> **主批入馆 %d 篇（S %d / A %d / B %d / C %d）**，其中主池甄别 %d + 残差复核采纳 %d；`Announce Type` 为 `new` %d / `cross` %d；Top10 最高 **%.2f**；门① %.3f（symmetric，watch %d 对）/ 门② %d 个 L1（纯值即达、未回补）/ 门③ %.2f vs %.3f（margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s`）→ **非重磅日、授予 S %d 篇**；%d 篇达 S 线按校准口径记 A 带 grade_note（%s）。"
  % (len(MAIN), BCM.get("S", 0), BCM["A"], BCM["B"], BCM["C"], len(MAIN) - RES["adopted"], RES["adopted"], n_new, n_cross, TOP[0]["value"],
     G1["max_jaccard"], G1.get("watch_n", 0), G2["n_l1"], G3["today_max"], G3["base"], G3["margin"],
     str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), str(G3["s_awarded"]).lower(),
     len(s_rows), len(ge_s), "、".join("%s %.2f" % (r["id"], r["value"]) for r in ge_s)))
A("> **口径说明（门③ 现算）**：今日最高 %.2f < 库内近 30 天 Top10 均分 %.3f（窗口 [%s, %s)、%d 条入窗、按 batch 剔本批）→ margin **%+.3f**，非重磅日，不得授予 S；达线 %d 篇（≥ S 线）按校准口径记 A 并带 `grade_note`，不构成 S 授予。窗口基线最高为 2612.26114（4.70，12-18，上批重磅日）。"
  % (G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"], G3["margin"],
     len(ge_s)))
A("> **评分校准披露**：四组子代理 5 分率 10.2%（40/392，符合历史 ~10%）→ 仅 1 篇 OVERRIDE（2612.29009 EXP/PER/TRL 2→3，见 `scripts/build_scored_1219.py`），校准后主批均值 3.684；证据 PARTIAL 2 篇（2612.27394 B / 2612.27926 C，L1/ar5iv 短落地页）已按摘要级保守评分并披露。")
A("> **backfill-1219 单列**：%d 篇旧稿 `replace` 再公告（RSS 公告日 2026-12-18，非当日新提交，A %d / C %d / 最高 %.2f）→ [MOC · backfill-1219](./MOC-backfill-1219.md)，不参与当日重磅日判定。"
  % (len(BF), BCB.get("A", 0), BCB.get("C", 0), BF[0]["value"]))
A("")
A("## Top10（链接笔记，按加权降序）")
A("")
A("| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |")
A("|---|---|---|---|---|---|---|---|")
for n, r in enumerate(TOP, 1):
    one, _ = note_body(r["id"])
    A("| %d | %s | %s | %s | %.2f | %s | %s | %s |"
      % (n, r["id"], r["title_zh"], r["l1"], r["value"], r["grade"], one.replace("|", "／"), link_for(r)))
A("")
A("## 全量分组表（主批 %d 篇，按 L1 分组）" % len(MAIN))
A("")
order = ["三维表征与渲染", "空间感知与建图定位", "生成与世界模型", "化身与人体", "感知与认知",
         "评测与数据", "人机交互与界面", "器件触觉与系统"]
l1c = collections.Counter(r["l1"] for r in MAIN)
assert set(l1c) == set(order), set(l1c) ^ set(order)
for l1 in order:
    grp = [r for r in MAIN if r["l1"] == l1]
    grp.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
    A("### %s（%d 篇）" % (l1, len(grp)))
    A("")
    A("| # | arXiv | 论文 | 总分 | 档 | 证据 | 笔记 |")
    A("|---|---|---|---|---|---|---|")
    for i, r in enumerate(grp, 1):
        A("| %d | %s | %s | %.2f | %s | %s | %s |"
          % (i, r["id"], r["title_zh"], r["value"], r["grade"], r["evidence"], link_for(r)))
    A("")
A("## Backfill")
A("")
A("- [MOC · backfill-1219](./MOC-backfill-1219.md)：**%d 篇**（A %d / C %d，最高 %.2f），旧稿 `replace` 再公告，RSS 公告日 2026-12-18、非当日新提交；不参与当日重磅日判定、最高记 A。"
  % (len(BF), BCB.get("A", 0), BCB.get("C", 0), BF[0]["value"]))
A("- 独立报告：[XR-Backfill-Report-1219.md](../../reports/XR-Backfill-Report-1219.md)；独立 7 维表：[papers/daily/backfill-1219/7dim-table.md](../daily/backfill-1219/7dim-table.md)。")
A("")
A("## 计数")
A("")
A("- 主批 %d 篇 = 主池 %d + 残差采纳 %d；S %d / A %d / B %d / C %d；主批笔记 %d 篇（C 级 %d 篇仅入馆不出笔记）；含 backfill-1219 %d 篇合计 %d 篇、笔记 %d 篇。"
  % (len(MAIN), len(MAIN) - RES["adopted"], RES["adopted"], BCM.get("S", 0), BCM["A"], BCM["B"], BCM["C"],
     len(MAIN) - BCM["C"], BCM["C"], len(BF), len(MAIN) + len(BF), len(MAIN) - BCM["C"] + len(BF) - BCB.get("C", 0)))
A("- 累计：registry 2,340、原子笔记 1,864、daily 114 个批次目录（本批新增 2026-12-19 与 backfill-1219）、MOC 当期 57（另有 backfill MOC）。")
A("")
io.open("papers/MOC/MOC-%s.md" % DAY, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("WROTE papers/MOC/MOC-%s.md rows=%d" % (DAY, len(MAIN)))

# ---------------- 2) MOC-backfill-1219.md ----------------
B = []
A = B.append
A("# MOC · backfill-1219")
A("")
A("> 旧稿 `replace` 再公告 **%d 篇**，按诚实口径单独编号，**不参与当日重磅日判定、永不记 S、最高记 A**；**RSS 公告日 2026-12-18，非当日新提交**；首发月份（按 arXiv id 前缀）**%s**；RSS `published` 全为 2026-12-18（replacement 公告日，非首发日）。"
  % (len(BF), "、".join(sorted({first_month(r["id"]) for r in BF}))))
A("")
A("## 本批论文（按加权降序）")
A("")
A("| # | arXiv | 论文 | L1 | 赛道（旧） | 总分 | 档 | 首发月 | 证据 | 笔记 |")
A("|---|---|---|---|---|---|---|---|---|---|")
for n, r in enumerate(BF, 1):
    A("| %d | %s | %s | %s | %s | %.2f | %s | %s | %s | %s |"
      % (n, r["id"], r["title_zh"], r["l1"], r["track"], r["value"], r["grade"], first_month(r["id"]),
         r["evidence"], link_for(r)))
A("")
A("## 批次要点")
A("")
for r in BF:
    gist, _ = note_body(r["id"])
    A("- **%s**（%s，%.2f %s，首发 %s）：%s" % (r["title_zh"], r["id"], r["value"], r["grade"], first_month(r["id"]), gist or r.get("gist", "")))
A("")
A("## 计数")
A("")
A("- 本批 %d 篇：A %d / B %d / C %d / S 0（永不记 S）；均值 %.3f、最高 %.2f；全文 %d/%d 全部 L0/FULL；笔记 %d 篇（C 级 1 篇仅入馆不出笔记）。"
  % (len(BF), BCB.get("A", 0), BCB.get("B", 0), BCB.get("C", 0), sum(r["value"] for r in BF) / len(BF), BF[0]["value"],
     sum(1 for r in BF if r["evidence"] == "FULL"), len(BF), len(BF) - BCB.get("C", 0)))
A("- 不参与当日主批（53 篇）重磅日判定；当日主批 S 0 篇（非重磅日：门③ 4.40 < 4.586）。累计计数见 [MOC · 2026-12-19](./MOC-2026-12-19.md) 与 [MOC · 总索引](./MOC-总索引.md)。")
A("")
io.open("papers/MOC/MOC-backfill-1219.md", "w", encoding="utf-8", newline="\n").write("\n".join(B))
print("WROTE papers/MOC/MOC-backfill-1219.md rows=%d" % len(BF))

# ---------------- 3) 计数（最终值：现有 registry + 尚未追加的 scored 行） ----------------
reg_rows = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
reg_ids = {r["id"] for r in reg_rows}
pending = [r for r in ROWS if "arXiv:" + r["id"] not in reg_ids]
gc = collections.Counter(r["grade"] for r in reg_rows)
for r in pending:
    gc[r["grade"]] += 1
reg_n = len(reg_rows) + len(pending)
note_n = len([f for f in os.listdir("papers/notes") if f.endswith(".md")])
daily_n = len([d for d in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", d))])
moc_n = len([f for f in os.listdir("papers/MOC") if re.match(r"MOC-2026-\d{2}-\d{2}\.md$", f)])
moc_bf_n = len([f for f in os.listdir("papers/MOC") if re.match(r"MOC-backfill-.*\.md$", f)])
print("FINAL COUNTS registry", reg_n, "pending", len(pending), dict(gc), "notes", note_n, "daily", daily_n, "moc", moc_n, "moc_bf", moc_bf_n)
assert reg_n == 2340 and note_n == 1864 and daily_n == 114 and moc_n == 57, (reg_n, note_n, daily_n, moc_n)
assert gc["S"] == 43 and gc["A"] == 1284 and gc["B"] == 771 and gc["C"] == 242, dict(gc)

# ---------------- 4) 刷新 MOC-总索引.md ----------------
IDX = "papers/MOC/MOC-总索引.md"
bak = IDX + ".bak-20261219"
if not os.path.exists(bak):
    shutil.copyfile(IDX, bak)
    print("BACKUP", bak)
orig = io.open(IDX, encoding="utf-8").read().split("\n")
L = list(orig)
modified_idx = set()

# 4.1 顶部计数行
old = "累计 **2,284 篇**；跨度 2026-09-15 ~ 2026-12-17"
new = "累计 **2,340 篇**；跨度 2026-09-15 ~ 2026-12-18"
assert L[4].count(old) == 1, "文献库计数行不匹配"
L[4] = L[4].replace(old, new).rstrip() + (
    " **2026-12-19 周六处理 12-18 周五公告批次（单日组 727 槽位 / 604 唯一；主批入馆 53 篇 = 主池 41 + 残差采纳 12，A35/B12/C6、0 S；"
    "门③ 4.40 vs 4.586 / margin -0.186、blockbuster=false → 非重磅日，4 篇达 S 线记 A 带 grade_note；12-19 组 02:30 未释放；"
    "backfill-1219 3 篇旧稿 replace 单列；子代理 5 分率 10.2%、1 篇 OVERRIDE）**."
)
modified_idx.add(4)

# 4.2 状态注记（插在 12-18 注记之后）
note = (
    "> **状态注记（2026-12-19）**：周六 02:30，处理 **2026-12-18（周五）单日公告批次**（公告日≠拉取日，诚实口径）。"
    "**时点**：12-18 组于 12-18 00:00 UTC（08:00 北京时间）释放，早于本次运行 02:30，可见单日组；12-19 组 02:30 尚未释放（早于 08:00 公告时刻、`declared=None / got=0`）。"
    "**listing 对账**（`scripts/audit_listing_1219.py`，PREV_DAY=12-17 / NEW_DAYS=12-18..12-19）：7/7 分类 exit 0，最新公告日全部 **2026-12-18**，"
    "12-18 组 **727 槽位（CV 222 / GR 14 / HC 33 / MM 10 / RO 107 / AI 326 / IV 15，逐分类 declared=got、无需补页）/ 604 篇唯一**"
    "（去重后按唯一归属分类：AI 250 / CV 222 / RO 83 / HC 30 / IV 11 / GR 6 / MM 2）。"
    "**上一公告组复核**：12-17 组未入馆 **447 = 501 − 54** 全部落入 12-18 批处置集合、摘要覆盖 1.0000、KW 命中 40 篇全已处置 → **0 漏网**。"
    "**数据源**：API 双主机 200（提交前沿 2026-12-17T18:59:59Z）、RSS `--no-filter` **868 条**（cs.AI 366 / cs.CV 310 / cs.RO 119 / cs.HC 40 / cs.GR 16 / eess.IV 12 / cs.MM 5；new 392 / replace 264 / cross 212，`published` 全 2026-12-18T00:00:00Z），listing 604 覆盖率 **1.0000** → 免 id_list。"
    "**甄别**：KW 51 + 标题扩展 21 + COOCC 22 = **94** 候选；`nonxr` 510 / `old_replace` 22 / `coocc_dropped` 20 / `inreg` 0。"
    "**人工判读**：池 94 + 残差采纳 12 = 106 篇待定 → **keep 53 / drop 53**；剔除分布：机器人操作/具身策略/导航/世界模型(机器人) 18 / 遥感测绘·无人机·自驾·工业建筑 13 / LLM·安全·系统·理论·其他 9 / 医学·生物医学·健康传感 8 / 泛 CV·视频理解与生成·2D 其他 5；主批 **53 篇 = 主池 41 + 残差采纳 12**。"
    "**残差复核**：`residual_scan.py dump/ingest` 扫描 **510 条** nonxr（verdicts 510）、疑似漏检 **12 条（2.35%%）**、**采纳 12 条**（生成与世界模型 5 / 三维表征与渲染 3 / 化身与人体 2 / 空间感知与建图定位 1 / 评测与数据 1）。"
    "**入馆主批 53 篇（S 0 / A 35 / B 12 / C 6）**，`new` 44 / `cross` 9；召回来源 KW 28 / RESIDUAL_ADOPT 12 / KW_COOCC 7 / TITLE_EXTRA 6；**backfill-1219 3 篇**（A 2 / C 1，旧稿 replace 再公告，RSS 公告日 2026-12-18，单列）。"
    "**全文**：**56 篇（主批 53 + backfill 3）：L0/FULL 54 + L1/PARTIAL 2**（2612.27394 L1/ar5iv 4,729、2612.27926 L1/ar5iv 4,401，仅落地页 chrome，按摘要级披露）；manifest 2,050 → 2,106（+56），O-15 未复发。"
    "**评分**：四组子代理 5 分率 10.2%%（40/392，符合历史 ~10%%）→ 仅 1 篇 OVERRIDE（2612.29009 EXP/PER/TRL 2→3），校准后主批均值 3.684。"
    "**三关**：门① **0.545**（symmetric 口径，2612.28413 vs 库内 arXiv:2610.29936；watch 2 对：2612.28413↔2610.29936、2612.27421↔2612.23454，审读摘要判非同质重复、仅提示人工复核；legacy 对照 0.462）PASS；"
    "门② **4 个 L1**（生成与世界模型 4 / 空间感知与建图定位 3 / 化身与人体 2 / 感知与认知 1；纯值即达、未回补，`rescreen_ops=[]`）PASS；"
    "门③ **4.40 vs 4.586**（窗口 [2026-11-19, 2026-12-19)、1,294 条入窗、按 batch 剔除本批两批，窗口不含本次运行追加的批）→ margin **−0.186**、`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日、0 篇 S**；"
    "4 篇达 S 线（2612.27309 4.40 / 2612.28101 4.35 / 2612.28413 4.35 / 2612.28641 4.23）按校准口径记 A 并带 `grade_note`。"
    "**Top10**：%s。"
    "**backfill-1219**：3 篇（A 2 / C 1，最高 4.35 记 A；首发月 2023-09～2026-09；不参与当日重磅日判定）。"
    "registry **%d**（S%d / A%d / B%d / C%d）、笔记 **%d**、daily **%d**、MOC 当期 **%d**（C 级 6+1 篇仅入馆不出笔记）。"
    % (
        " · ".join("%s %s %.2f" % (r["id"], r["title_zh"].split("：")[0][:16], r["value"]) for r in TOP),
        reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n,
    )
)
hits = [i for i, l in enumerate(L) if l.startswith("> **状态注记（2026-12-18）**")]
assert len(hits) == 1, "12-18 注记行定位失败"
L.insert(hits[0] + 1, note)


def sub_line(prefix, newline):
    h = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(h) == 1, "定位失败: " + prefix
    modified_idx.add(h[0])
    L[h[0]] = newline


sub_line("| 最新一期 |", "| 最新一期 | [MOC · 2026-12-19](./MOC-2026-12-19.md) |")
sub_line("| 上一期 |", "| 上一期 | [MOC · 2026-12-18](./MOC-2026-12-18.md)（backfill-1219 另见 [MOC-backfill-1219](./MOC-backfill-1219.md)） |")
sub_line("| 某篇论文的细节 |", "| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |" % note_n)
sub_line("| 最新运行状态 |",
         "| 最新运行状态 | [运行报告 2026-12-19](../../reports/XR-Daily-Report-2026-12-19.md)"
         "（12-18 周五单日公告批次·727 槽位 / 604 唯一；主池 41 + 残差采纳 12 = **53 篇**，A35/B12/C6、0 S；"
         "门③ 4.40 < 4.586，margin −0.186、blockbuster=false → **非重磅日、0 篇 S**；"
         "listing 604 ⊂ RSS 868 覆盖 1.0000；全文 54 FULL + 2 PARTIAL（含 backfill 3 FULL）；"
         "门① 0.545（watch 2）、门② 4 个 L1 未回补；backfill-1219 3 篇单列；registry %d、笔记 %d） |"
         % (reg_n, note_n))

# 4.3 最后更新行
lu = [i for i, l in enumerate(L) if l.startswith("*最后更新：")]
assert len(lu) == 1, "最后更新行定位失败"
L[lu[0]] = (
    "*最后更新：2026-12-19（处理 **2026-12-18 周五单日公告组**，公告日≠拉取日；12-18 组 **727 槽位 / 604 唯一**，7/7 分类 `declared=got`；"
    "12-19 组 02:30 未释放；12-17 组未入馆 447 = 501 − 54 全落上批处置集合、摘要覆盖 1.0000 → **0 漏网**；"
    "RSS `--no-filter` 868 条（new 392 / replace 264 / cross 212）全 `published=2026-12-18`，listing 覆盖 **1.0000**；"
    "KW 51 + 标题扩展 21 + COOCC 22 = 94 → 人工判读（含残差 12）keep 53 / drop 53；残差扫描 510 条 / 疑似 12（2.35%%）/ 采纳 12 → "
    "**入馆主批 53 篇 A35/B12/C6、0 S**（另 backfill-1219 3 篇 A2/C1 单列）；全文 56 篇 L0/FULL 54 + L1/PARTIAL 2；"
    "四组子代理 5 分率 10.2%%、1 篇 OVERRIDE；"
    "门① **0.545**（symmetric，watch 2 对）PASS、门② **4 个 L1** PASS（未回补）、"
    "门③ **4.40 < 4.586**（[2026-11-19, 2026-12-19)、1,294 条入窗、剔除本批）margin **−0.186** / `heavy_day_raw=false` / `blockbuster=false` / `s_awarded=false` → **非重磅日、0 篇 S**"
    "（4 篇达 S 线记 A 带 grade_note：2612.27309 4.40 / 2612.28101 4.35 / 2612.28413 4.35 / 2612.28641 4.23）；"
    "registry **%d**（S%d/A%d/B%d/C%d）、笔记 **%d**、daily **%d**、MOC **%d**）*"
    % (reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n)
)
modified_idx.add(lu[0])

# 4.4 批次索引表加两行（插在 12-18 行之后）
hits = [i for i, l in enumerate(L) if l.startswith("| 2026-12-18 |")]
assert len(hits) == 1, "12-18 批次行定位失败"
row_main = ("| 2026-12-19 | [MOC-2026-12-19](./MOC-2026-12-19.md) | "
            "XR 53（Top10 实数 10）· A35/B12/C6、0 S · **非重磅日（门③ 4.40 < 4.586，margin −0.186、blockbuster=false）→ 0 篇 S；4 篇达 S 线记 A 带 grade_note** | "
            "12-18 周五单日公告批次（727 槽位 / 604 唯一，7/7 declared=got）主池 41 + 残差采纳 12 = 53 篇（`new` 44 / `cross` 9）；"
            "listing 604 ⊂ RSS 868 覆盖 1.0000 → 免 id_list；KW 51 + 标题扩展 21 + COOCC 22 = 94 → keep 53 / drop 53；残差 510/12（2.35%）/12；"
            "四组子代理 5 分率 10.2%、1 篇 OVERRIDE（均值 3.684）；门① 0.545（watch 2）/ 门② 4 个 L1（纯值即达、未回补）；全文 54 FULL + 2 PARTIAL（主批）+ backfill 3 FULL；"
            "最高 2612.27309 4.40（达 S 线但门③ 未判重磅日记 A） |")
row_bf = ("| backfill-1219 | [MOC-backfill-1219](./MOC-backfill-1219.md) | 补录 3（A2/C1）· 非当日新提交 | "
          "12-18 公告 RSS `replace` 264 条中 XR 且未入馆旧稿 22 篇、二筛 3 篇（首发 2023-09 ~ 2026-09；Gaussian-JEPA 4.35 A、Domain3D-CIL 4.08 A、体积视频综述 2.47 C）；按口径不评 S、不参与当日重磅日判定 |")
L[hits[0] + 1:hits[0] + 1] = [row_main, row_bf]

# 4.5 末尾追加明细段
det = [
    "",
    "### 2026-12-19 新增（Top10 实数 10 篇：A 10，非重磅日 0 S；含 backfill-1219 3 篇单列）",
    "",
    "> 12-18（周五）单日公告批次，公告日≠拉取日（拉取 12-19 02:30）。12-19 组 02:30 尚未释放。组内 **727 槽位 / 604 篇唯一**；"
    "主池甄别 41 + 残差采纳 12 = 主批 **53 篇**（`new` 44 / `cross` 9）；**backfill-1219 3 篇单列**（旧稿 `replace` 再公告，RSS 公告日 2026-12-18，A2/C1，不参与重磅判定）。"
    "门③ 现算 **4.40 vs 4.586**（1,294 条入窗 [2026-11-19, 2026-12-19)、剔除本批）→ `heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false`、margin **−0.186** → **非重磅日、0 篇 S**；"
    "4 篇达 S 线（≥4.20：2612.27309 4.40 / 2612.28101 4.35 / 2612.28413 4.35 / 2612.28641 4.23）按校准口径记 A 并带 `grade_note`；窗口基线最高仍为 2612.26114（4.70，12-18）。"
    "门① 0.545（watch 2 对，审读摘要判非同质重复、仅提示人工复核）/ 门② 4 个 L1（纯值即达、未回补）。"
    "**评分校准披露**：四组子代理 5 分率 10.2%%（40/392，符合历史 ~10%%）→ 仅 1 篇 OVERRIDE（2612.29009 EXP/PER/TRL 2→3），校准后主批均值 3.684；证据 PARTIAL 2 篇按摘要级保守评分并披露。"
    "全批 A 占 %.1f%%（%d/%d，含 S 则 %d/%d）。来源结构：KW 28 / 残差采纳 12 / KW+COOCC 7 / 标题扩展 6；残差率 2.35%%（12/510）；全文 56 篇（主批 53 + backfill 3）：L0/FULL 54 + L1/PARTIAL 2。"
    "backfill-1219 3 篇（id · 分值 · 档）：%s；详见 [MOC-backfill-1219](./MOC-backfill-1219.md)。"
    % (100.0 * BCM["A"] / len(MAIN), BCM["A"], len(MAIN), BCM["A"] + BCM.get("S", 0), len(MAIN),
       " / ".join("%s %.2f %s" % (r["id"], r["value"], r["grade"]) for r in BF)),
    "",
    "| # | 论文 | L1 | 分值 | 等级 | 证据 |",
    "|---:|---|---|---:|---|---|",
]
for i, r in enumerate(TOP, 1):
    det.append("| %d | %s | %s | %.2f | %s | %s |"
               % (i, r["title_zh"], r["l1"], r["value"], r["grade"], r["evidence"]))
while L and L[-1].strip() == "":
    L.pop()
L = L + det + [""]


def table_rows(lines):
    s = next(i for i, l in enumerate(lines) if l.startswith("## 批次索引（全量）"))
    e = next(i for i in range(s + 1, len(lines)) if lines[i].startswith("### "))
    return [l for l in lines[s:e] if l.startswith("| ") and not l.startswith("|---") and not l.startswith("| 日期 |")]


orig_rows = table_rows(orig)
new_rows = table_rows(L)
assert len(new_rows) == len(orig_rows) + 2, (len(orig_rows), len(new_rows))
assert sum(1 for l in new_rows if l.startswith("| 2026-12-19 |")) == 1
assert sum(1 for l in new_rows if l.startswith("| backfill-1219 |")) == 1
assert sum(1 for l in L if l.startswith("### 2026-12-19 新增")) == 1
assert sum(1 for l in L if l.startswith("### 2026-12-18 新增")) == 1
assert sum(1 for l in L if l.startswith("> **状态注记（2026-12-19）**")) == 1
assert sum(1 for l in L if l.startswith("> **状态注记（2026-12-18）**")) == 1


def block(lines, a, b):
    s = next(i for i, l in enumerate(lines) if l.startswith(a))
    e = next(i for i in range(s + 1, len(lines)) if lines[i].startswith(b))
    return lines[s:e]


assert block(orig, "## 二、等级总表", "## 三、按赛道组织") == block(L, "## 二、等级总表", "## 三、按赛道组织"), "S/A 等级总表被改动"

fixed_prefixes = ("| 最新一期 |", "| 上一期 |", "| 某篇论文的细节 |", "| 最新运行状态 |", "*最后更新：")
replaced_texts = {l for l in orig if any(l.startswith(p) for p in fixed_prefixes)}
replaced_texts.add(orig[4])
it = iter(L)
missing = []
for l in orig:
    if l in replaced_texts:
        continue
    found = False
    for x in it:
        if x == l:
            found = True
            break
    if not found:
        missing.append(l[:80])
assert not missing, "已有行被破坏: %s" % missing[:3]

io.open(IDX, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("PATCHED %s  %d -> %d lines | batch rows %d -> %d | detail 2026-12-19 x1 | S table unchanged"
      % (IDX, len(orig), len(L), len(orig_rows), len(new_rows)))
