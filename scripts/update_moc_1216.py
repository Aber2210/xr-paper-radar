# -*- coding: utf-8 -*-
"""2026-12-16 批次：生成 MOC-2026-12-16.md / MOC-backfill-1216.md，并刷新 MOC-总索引.md。

红线：先备份 MOC-总索引.md.bak-20261216；不改 S 级总表；不破坏已有行（仅替换 3 类固定行 + 插入新行）。
计数按「现有 registry + 尚未追加的 scored 行」预估最终值（registry 2169 / notes 1708 / daily 108 / MOC 54）。
"""
import collections, io, json, os, re, shutil
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-16", "2026-12-15"
ROWS = json.load(io.open("data/scored_1216.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1216.json", encoding="utf-8"))
G1, G2, G3, RES, BC = G["gate1"], G["gate2"], G["gate3"], G["residual"], G["batch_counts"]
BCM, BCB = G["batch_counts_main"], G["batch_counts_backfill"]
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1216"]
assert len(MAIN) == 81 and len(BF) == 9
MAIN.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
BF.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
TOP = [r for r in MAIN if r["in_top10"]]
assert [r["id"] for r in TOP] == G["top10"]
ge420 = sorted([r for r in MAIN if r["value"] >= S_MIN], key=lambda r: -r["value"])
n_new = sum(1 for r in MAIN if r["announce"] == "new")
n_cross = sum(1 for r in MAIN if r["announce"] == "cross")
assert (n_new, n_cross) == (71, 10)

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
    return "A†" if (r["grade"] == "A" and r["value"] >= S_MIN) else r["grade"]


def first_month(pid):
    return "20%s-%s" % (pid[:2], pid[2:4])


def link_for(r):
    return "→（C 级仅入馆）" if r["grade"] == "C" else "[→](../notes/%s)" % notes[r["id"]]


# ---------------- 1) MOC-2026-12-16.md ----------------
L = []
A = L.append
A("# MOC · %s" % DAY)
A("")
A("> 公告日 **2026-12-15（周二 08:00 释放）≠ 拉取日 2026-12-16（周三 02:30）**；本次处理 **12-15 单日公告组 1,168 槽位 / 1,001 篇唯一**（7 分类 `show=500`，逐分类 `declared=got`）；12-16 组 02:30 尚未释放（早于 08:00 公告时刻）。")
A("> **主批入馆 81 篇（S 0 / A %d / B %d / C %d）**，其中主池甄别 58 + 残差复核采纳 %d；`Announce Type` 为 `new` %d / `cross` %d；Top10 最高 **%.2f**；门① %.3f（symmetric，watch %d 对）/ 门② %d 个 L1（触发一次 cap 回补：drop AnyGSLoc 4.15 → add EgoShift 4.07）/ 门③ %.2f vs %.3f（margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s`）→ **非重磅日、全批无 S**；%d 篇达 4.20 分数线者按校准口径记 A 并留痕 `grade_note`（表中标 A†）。"
  % (BCM["A"], BCM["B"], BCM["C"], RES["adopted"], n_new, n_cross, TOP[0]["value"],
     G1["max_jaccard"], G1.get("watch_n", 0), G2["n_l1"], G3["today_max"], G3["base"], G3["margin"],
     str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), str(G3["s_awarded"]).lower(), len(ge420)))
A("> **backfill-1216 单列**：%d 篇旧稿 `replace` 再公告（RSS 公告日 2026-12-15，非当日新提交）→ [MOC · backfill-1216](./MOC-backfill-1216.md)，不参与当日重磅日判定。" % len(BF))
A("")
A("## Top10（链接笔记，按加权降序）")
A("")
A("| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |")
A("|---|---|---|---|---|---|---|---|")
for n, r in enumerate(TOP, 1):
    one, _ = note_body(r["id"])
    A("| %d | %s | %s | %s | %.2f | %s | %s | %s |"
      % (n, r["id"], r["title_zh"], r["l1"], r["value"], disp_grade(r), one.replace("|", "／"), link_for(r)))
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
          % (i, r["id"], r["title_zh"], r["value"], disp_grade(r), r["evidence"], link_for(r)))
    A("")
A("## Backfill")
A("")
A("- [MOC · backfill-1216](./MOC-backfill-1216.md)：**%d 篇**（A %d / B %d，最高 %.2f），旧稿 `replace` 再公告，RSS 公告日 2026-12-15、非当日新提交；不参与当日重磅日判定、最高记 A。"
  % (len(BF), BCB["A"], BCB["B"], BF[0]["value"]))
A("- 独立报告：[XR-Backfill-Report-1216.md](../../reports/XR-Backfill-Report-1216.md)；独立 7 维表：[papers/daily/backfill-1216/7dim-table.md](../daily/backfill-1216/7dim-table.md)。")
A("")
A("## 计数")
A("")
A("- 主批 81 篇 = 主池 58 + 残差采纳 23；A 51 / B 16 / C 14 / S 0；主批笔记 67 篇（C 级 14 篇仅入馆不出笔记）；含 backfill-1216 9 篇合计 90 篇、笔记 76 篇。")
A("- 累计：registry 2,169、原子笔记 1,708、daily 108 个批次目录（本批新增 2026-12-16 与 backfill-1216）、MOC 当期 54（另有 33 个 backfill MOC）。")
A("")
io.open("papers/MOC/MOC-%s.md" % DAY, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("WROTE papers/MOC/MOC-%s.md rows=%d" % (DAY, len(MAIN)))

# ---------------- 2) MOC-backfill-1216.md ----------------
B = []
A = B.append
A("# MOC · backfill-1216")
A("")
A("> 旧稿 `replace` 再公告 **%d 篇**，按诚实口径单独编号，**不参与当日重磅日判定、永不记 S、最高记 A**；**RSS 公告日 2026-12-15，非当日新提交**；首发月份（按 arXiv id 前缀）**%s**；RSS `published` 全为 2026-12-15（replacement 公告日，非首发日）。"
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
    A("- **%s**（%s，%.2f %s，首发 %s）：%s" % (r["title_zh"], r["id"], r["value"], r["grade"], first_month(r["id"]), gist))
A("")
A("## 计数")
A("")
A("- 本批 %d 篇：A %d / B %d / C 0 / S 0（永不记 S）；均值 %.3f、最高 %.2f；全文 %d/%d 全部 L0/FULL；笔记 %d 篇。"
  % (len(BF), BCB["A"], BCB["B"], sum(r["value"] for r in BF) / len(BF), BF[0]["value"],
     sum(1 for r in BF if r["evidence"] == "FULL"), len(BF), len(BF)))
A("- 不参与当日主批（81 篇）重磅日判定；当日主批 0 篇 S。累计计数见 [MOC · 2026-12-16](./MOC-2026-12-16.md) 与 [MOC · 总索引](./MOC-总索引.md)。")
A("")
io.open("papers/MOC/MOC-backfill-1216.md", "w", encoding="utf-8", newline="\n").write("\n".join(B))
print("WROTE papers/MOC/MOC-backfill-1216.md rows=%d" % len(BF))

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
assert reg_n == 2169 and note_n == 1708 and daily_n == 108 and moc_n == 54, (reg_n, note_n, daily_n, moc_n)
assert gc["S"] == 33 and gc["A"] == 1168 and gc["B"] == 741 and gc["C"] == 227, dict(gc)

# ---------------- 4) 刷新 MOC-总索引.md ----------------
IDX = "papers/MOC/MOC-总索引.md"
bak = IDX + ".bak-20261216"
if not os.path.exists(bak):
    shutil.copyfile(IDX, bak)
    print("BACKUP", bak)
orig = io.open(IDX, encoding="utf-8").read().split("\n")
L = list(orig)
modified_idx = set()

# 4.1 顶部计数行
old = "累计 **2,079 篇**；跨度 2026-09-15 ~ 2026-12-14"
new = "累计 **2,169 篇**；跨度 2026-09-15 ~ 2026-12-15"
assert L[4].count(old) == 1, "文献库计数行不匹配"
L[4] = L[4].replace(old, new).rstrip() + (
    " **2026-12-16 周三处理 12-15 周二公告批次（单日组 1,168 槽位 / 1,001 唯一；主批入馆 81 篇 = 主池 58 + 残差采纳 23，S0/A51/B16/C14；"
    "门③ 4.57 vs 4.53 / margin +0.040、heavy_day_raw=true 但 blockbuster=false → 非重磅日、0 篇 S，7 篇达 4.20 记 A；12-16 组 02:30 未释放；"
    "backfill-1216 9 篇旧稿 replace 单列）**。"
)
modified_idx.add(4)

# 4.2 状态注记（插在 12-15 注记之后）
note = (
    "> **状态注记（2026-12-16）**：周三 02:30，处理 **2026-12-15（周二）单日公告批次**（公告日≠拉取日，诚实口径）。"
    "**时点**：12-15 组于 12-15 00:00 UTC（08:00 北京时间）释放，早于本次运行 02:30，可见单日组；12-16 组 02:30 尚未释放（早于 08:00 公告时刻、`declared=None / got=0`）。"
    "**listing 对账**（`scripts/audit_listing_1216.py`，PREV_DAY=12-14 / NEW_DAYS=12-15..12-16）：7/7 分类 exit 0，最新公告日全部 **2026-12-15**，"
    "12-15 组 **1,168 槽位（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21，逐分类 declared=got）/ 1,001 篇唯一**。"
    "**上一公告组复核**：12-14 组复采 593 槽位 / 490 唯一，未入馆 **451 = 490 − 39** 全部落入上批处置集合、摘要覆盖 1.0000、KW 命中 24 篇全已处置 → **0 漏网**（无 listing 漏网型 backfill）。"
    "**数据源**：API 双主机 200（提交前沿 2026-12-14T18:59:05Z）、RSS `--no-filter` **1,522 条**（new 732 / replace 521 / cross 269，`published` 全 2026-12-15），listing 1,001 覆盖率 **1.0000** → 免 id_list。"
    "**甄别**：KW 93 + 标题扩展 42 + COOCC 29 = **164** 候选；`coocc_dropped` 30 / `nonxr` 837 / `old_replace` 50 / `inreg` 0。"
    "**人工判读**：池 **164** → **keep 58 / drop 106**；剔除分布：机器人操作/具身策略/遥操作/人形 45 / 泛 CV·图像处理·2D 其他 23 / 遥感测绘·无人机·自驾·工业检测 19 / LLM·安全·网络·系统·其他 12 / 医学·生物医学 7；58 + 残差采纳 23 = 主批 **81 篇**。"
    "**残差复核**：`residual_scan.py dump/ingest 1216` 扫描 **837 条** nonxr（verdicts 837）、疑似漏检 **23 条（2.75%%）**、**采纳 23 条**（三维表征与渲染 5 / 生成与世界模型 6 / 化身与人体 5 / 空间感知与建图定位 4 / 评测与数据 3）。"
    "**入馆主批 81 篇（S 0 / A 51 / B 16 / C 14）**，`new` 71 / `cross` 10；召回来源 KW 40 / RESIDUAL_ADOPT 23 / TITLE_EXTRA 10 / KW_COOCC 8；**backfill-1216 9 篇**（A 8 / B 1，旧稿 replace 再公告，RSS 公告日 2026-12-15，单列）。"
    "**全文**：**90 篇（主批 81 + backfill 9）全部 L0/FULL**，无 PARTIAL；manifest 1,845 → 1,912（主池 58 + backfill 9）→ 1,935（残差采纳 23），O-15 未复发。"
    "**三关**：门① **0.545**（symmetric 口径，2612.20864 vs 库内 arXiv:2612.07365；watch 2 对 0.545 / 0.462，逐对判读非同质重复、仅提示人工复核；legacy 对照 0.462）PASS；"
    "门② **5 个 L1**（三维表征与渲染 3 / 空间感知与建图定位 4 / 生成与世界模型 1 / 化身与人体 1 / 感知与认知 1；纯值 4 个 L1，触发一次 cap 回补：drop 2612.19983 AnyGSLoc 4.15、add 2612.20218 EgoShift 4.07）PASS；"
    "门③ **4.57 vs 4.530**（窗口 [2026-11-16, 2026-12-16)、1,144 条入窗、按 batch 剔除本批）→ margin **+0.040**、`heavy_day_raw=true`、`blockbuster=false`、`s_awarded=false` → **非重磅日、0 篇 S**（险过条款）；"
    "7 篇达 4.20 线（2612.22573 4.57 / 2612.22760 4.50 / 2612.20963 4.35 / 2612.20355 4.30 / 2612.19402 4.23 / 2612.22925 4.23 / 2612.20533 4.20）按 `grade_caliber` 统一记 A 并留痕 `grade_note`。"
    "**Top10**：%s。"
    "**backfill-1216**：9 篇（A 8 / B 1，最高 4.00；首发月 2024-10 / 2025-12 / 2026-03 / 2026-06 / 2026-07 / 2026-08 / 2026-10；不参与当日重磅日判定）。"
    "registry **%d**（S%d / A%d / B%d / C%d）、笔记 **%d**、daily **%d**、MOC 当期 **%d**（C 级 %d 篇仅入馆不出笔记）。"
    % (
        " · ".join("%s %s %.2f" % (r["id"], r["title_zh"].split("：")[0][:16], r["value"]) for r in TOP),
        reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n, BCM["C"],
    )
)
hits = [i for i, l in enumerate(L) if l.startswith("> **状态注记（2026-12-15）**")]
assert len(hits) == 1, "12-15 注记行定位失败"
L.insert(hits[0] + 1, note)


def sub_line(prefix, newline):
    h = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(h) == 1, "定位失败: " + prefix
    modified_idx.add(h[0])
    L[h[0]] = newline


sub_line("| 最新一期 |", "| 最新一期 | [MOC · 2026-12-16](./MOC-2026-12-16.md) |")
sub_line("| 上一期 |", "| 上一期 | [MOC · 2026-12-15](./MOC-2026-12-15.md)（backfill-1216 另见 [MOC-backfill-1216](./MOC-backfill-1216.md)） |")
sub_line("| 某篇论文的细节 |", "| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |" % note_n)
sub_line("| 最新运行状态 |",
         "| 最新运行状态 | [运行报告 2026-12-16](../../reports/XR-Daily-Report-2026-12-16.md)"
         "（12-15 周二单日公告批次·1,168 槽位 / 1,001 唯一；主池 58 + 残差采纳 23 = **81 篇**，S0/A51/B16/C14；"
         "门③ 4.57 > 4.530，margin +0.040、heavy_day_raw=true 但 blockbuster=false → **非重磅日 0 篇 S**；"
         "listing 1,001 ⊂ RSS 1,522 覆盖 1.0000；全文 81 FULL + 0 PARTIAL（含 backfill 90 FULL）；"
         "门① 0.545、门② 5 个 L1（cap 回补 1 次）；backfill-1216 9 篇单列；registry %d、笔记 %d） |"
         % (reg_n, note_n))

# 4.3 最后更新行
lu = [i for i, l in enumerate(L) if l.startswith("*最后更新：")]
assert len(lu) == 1, "最后更新行定位失败"
L[lu[0]] = (
    "*最后更新：2026-12-16（处理 **2026-12-15 周二单日公告组**，公告日≠拉取日；12-15 组 **1,168 槽位 / 1,001 唯一**，7/7 分类 `declared=got`；"
    "12-16 组 02:30 未释放；12-14 组复采 593 槽位 / 490 唯一，未入馆 451 篇全落上批处置集合 → **0 漏网**；"
    "RSS `--no-filter` 1,522 条（new 732 / replace 521 / cross 269）全 `published=2026-12-15`，listing 覆盖 **1.0000**；"
    "KW 93 + 标题扩展 42 + COOCC 29 = 164 → 人工判读 keep 58 / drop 106；残差扫描 837 条 / 疑似 23（2.75%%）/ 采纳 23 → "
    "**入馆主批 81 篇 S0/A51/B16/C14**（另 backfill-1216 9 篇 A8/B1 单列）；全文 90 篇全部 L0/FULL（主批 81 + backfill 9）；"
    "门① **0.545**（symmetric，watch 2 对）PASS、门② **5 个 L1** PASS（cap 回补 1 次）、"
    "门③ **4.57 > 4.530**（[2026-11-16, 2026-12-16)、1,144 条入窗、剔除本批）margin **+0.040** / `heavy_day_raw=true` / `blockbuster=false` → **非重磅日、0 篇 S**"
    "（7 篇达线均记 A†：360°-JEPA 4.57 · RelScan 4.50 · Dust 4.35 等）；"
    "registry **%d**（S%d/A%d/B%d/C%d）、笔记 **%d**、daily **%d**、MOC **%d**）*"
    % (reg_n, gc["S"], gc["A"], gc["B"], gc["C"], note_n, daily_n, moc_n)
)
modified_idx.add(lu[0])

# 4.4 批次索引表加两行
hits = [i for i, l in enumerate(L) if l.startswith("| 2026-12-15 |")]
assert len(hits) == 1, "12-15 批次行定位失败"
row_main = ("| 2026-12-16 | [MOC-2026-12-16](./MOC-2026-12-16.md) | "
            "XR 81（Top10 实数 10）· S0/A51/B16/C14 · **非重磅日（门③ 4.57 > 4.530，margin +0.040、heavy_day_raw=true 但 blockbuster=false）→ 0 篇 S** | "
            "12-15 周二单日公告批次（1,168 槽位 / 1,001 唯一，7/7 declared=got）主池 58 + 残差采纳 23 = 81 篇（`new` 71 / `cross` 10）；"
            "listing 1,001 ⊂ RSS 1,522 覆盖 1.0000 → 免 id_list；KW 93 + 标题扩展 42 + COOCC 29 = 164 → keep 58 / drop 106；残差 837/23（2.75%）/23；"
            "门② 5 个 L1（cap 回补 1 次：drop 2612.19983 AnyGSLoc 4.15 → add 2612.20218 EgoShift 4.07）；全文 90 篇 L0/FULL（主批 81 + backfill 9）；"
            "最高 360°-JEPA 4.57 / RelScan 4.50 / Dust 4.35（7 篇达线均记 A†） |")
row_bf = ("| backfill-1216 | [MOC-backfill-1216](./MOC-backfill-1216.md) | 补录 9（8A/1B）· 非当日新提交 | "
          "12-15 公告 RSS `replace` 521 条中 XR 且未入馆旧稿 50 篇、二筛 9 篇（首发 2024-10 ~ 2026-10；PPReg/DA360/ScaRF-SLAM 4.00、"
          "MVHOI/HyperGS/GaussianSelector/UniWorld/Space Track 3.85、Forwardrobe 3.40）；按口径不评 S、不参与当日重磅日判定 |")
L[hits[0] + 1:hits[0] + 1] = [row_main, row_bf]

# 4.5 末尾追加明细段
det = [
    "",
    "### 2026-12-16 新增（Top10 实数 10 篇：0 S / 10 A，非重磅日；含 backfill-1216 9 篇单列）",
    "",
    "> 12-15（周二）单日公告批次，公告日≠拉取日（拉取 12-16 02:30）。12-16 组 02:30 尚未释放。组内 **1,168 槽位 / 1,001 篇唯一**；"
    "主池甄别 58 + 残差采纳 23 = 主批 **81 篇**（`new` 71 / `cross` 10）；**backfill-1216 9 篇单列**（旧稿 `replace` 再公告，RSS 公告日 2026-12-15，A 8 / B 1，不参与重磅判定）。"
    "门③ 现算 **4.57 vs 4.530**（1,144 条入窗 [2026-11-16, 2026-12-16)、剔除本批）→ `heavy_day_raw=true`、`blockbuster=false`、`s_awarded=false`、margin **+0.040**（险过条款）。"
    "门① 0.545（watch 2 对 0.545 / 0.462，均非同质、仅提示人工复核）/ 门② 5 个 L1（纯值 4 个 L1，cap 回补 1 次：drop 2612.19983 AnyGSLoc 4.15 → add 2612.20218 EgoShift 4.07）。"
    "**必须保留的口径**：本批 7 篇 ≥4.20（2612.22573 4.57 / 2612.22760 4.50 / 2612.20963 4.35 / 2612.20355 4.30 / 2612.19402 4.23 / 2612.22925 4.23 / 2612.20533 4.20），"
    "但门③ 未判重磅日，按 `grade_caliber` 统一记 **A** 并写 `grade_note`；不得把「7 篇超 4.20」表述为「7 篇 S」。"
    "全批 A 占 %.1f%%（%d/%d）。来源结构：KW 40 / 残差采纳 23 / 标题扩展 10 / COOCC 8；残差率 2.75%%（23/837）；全文 90 篇（主批 81 + backfill 9）全部 L0/FULL。"
    "backfill-1216 9 篇（id · 分值）：%s；详见 [MOC-backfill-1216](./MOC-backfill-1216.md)。"
    % (100.0 * BCM["A"] / len(MAIN), BCM["A"], len(MAIN),
       " / ".join("%s %.2f %s" % (r["id"], r["value"], r["grade"]) for r in BF)),
    "",
    "| # | 论文 | L1 | 分值 | 等级 | 证据 |",
    "|---:|---|---|---:|---|---|",
]
for i, r in enumerate(TOP, 1):
    det.append("| %d | %s | %s | %.2f | %s | %s |"
               % (i, r["title_zh"], r["l1"], r["value"], disp_grade(r), r["evidence"]))
# 去掉原文件末尾空行再追加
while L and L[-1].strip() == "":
    L.pop()
L = L + det + [""]

# ---- 自检：批次索引表行数（+2）、明细段、已有行不被破坏、S 表不变 ----
def table_rows(lines):
    s = next(i for i, l in enumerate(lines) if l.startswith("## 批次索引（全量）"))
    e = next(i for i in range(s + 1, len(lines)) if lines[i].startswith("### "))
    return [l for l in lines[s:e] if l.startswith("| ") and not l.startswith("|---") and not l.startswith("| 日期 |")]


orig_rows = table_rows(orig)
new_rows = table_rows(L)
assert len(new_rows) == len(orig_rows) + 2, (len(orig_rows), len(new_rows))
assert sum(1 for l in new_rows if l.startswith("| 2026-12-16 |")) == 1
assert sum(1 for l in new_rows if l.startswith("| backfill-1216 |")) == 1
assert sum(1 for l in L if l.startswith("### 2026-12-16 新增")) == 1
assert sum(1 for l in L if l.startswith("### 2026-12-15 新增")) == 1
assert sum(1 for l in L if l.startswith("> **状态注记（2026-12-16）**")) == 1
assert sum(1 for l in L if l.startswith("> **状态注记（2026-12-15）**")) == 1

# S 级总表段落逐字节不变（不改 S 表）
def block(lines, a, b):
    s = next(i for i, l in enumerate(lines) if l.startswith(a))
    e = next(i for i in range(s + 1, len(lines)) if lines[i].startswith(b))
    return lines[s:e]


assert block(orig, "## 二、等级总表", "## 三、按赛道组织") == block(L, "## 二、等级总表", "## 三、按赛道组织"), "S/A 等级总表被改动"

# 已有行全部保留（除 1 个计数行 + 4 个速查固定行 + 最后更新行被替换；其余按原顺序为子序列）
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
print("PATCHED %s  %d -> %d lines | batch rows %d -> %d | detail 2026-12-16 x1 | S table unchanged"
      % (IDX, len(orig), len(L), len(orig_rows), len(new_rows)))
