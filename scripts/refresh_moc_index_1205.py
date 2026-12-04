# -*- coding: utf-8 -*-
"""刷新 MOC-总索引.md 至 2026-12-05：状态注记 / 速查入口 / 尾部两节。"""
import io
import json

P = "papers/MOC/MOC-总索引.md"
t = io.open(P, encoding="utf-8").read()

# ---------- 1. 状态注记 ----------
NOTE = ("> **状态注记（2026-12-05）**：周六 02:30，处理 **2026-12-04（周五）公告批次**（公告日≠拉取日，诚实口径）。"
        "**单日组**：12-05 组 `declared=None / got=0`（早于 08:00 北京时间公告时刻），7 分类最新公告日均为 12-04 —— "
        "**762 槽位 / 608 篇唯一**，`declared=got` 全部对上；12-03 组复采 **687 槽位 / 551 唯一**亦全对，**无漏跑公告日**"
        "（cs.CV / cs.AI 的 12-03 组按 `skip=500` 补页合并 83 / 28 条）。RSS `--no-filter` **865 条**"
        "（new 448 / replace 257 / cross 160），`published` 全为 12-04，与上批 859 条比对 `cur_only=842`（非陈旧 feed），"
        "listing 608 篇 **100% 被覆盖、摘要覆盖 1.0000** → 免 API `id_list`。"
        "候选池 **97**（KW 68 + 标题扩展 29）→ 剔 42 → 收录 55；残差复核 511 条中 26 疑似（**5.09%**）、采纳 13 → 主批 **68**。"
        "三关：门① **0.273**、门② **6 赛道**（未回补）、门③ **4.50 vs 4.500**（845 条入窗 [11-05, 12-05)、剔除本批两批）"
        "→ margin **+0.000**、`heavy_day_raw=true`、`blockbuster=false` → **无 S**，4.50 SLAM3R-V2 记 **A†**（达 S 线，不得称重磅）。"
        "全文 **72 FULL（L0 71 + L1 1）+ 2 PARTIAL**（2612.04761 5,251 / 2612.04994 5,763 字符，ar5iv 摘要落地页，按摘要级评估）。"
        "上一公告组（12-03）漏网核验：494 篇未入馆、覆盖 1.0000、命中 57 全落在上批处置集 → **0 漏网**。"
        "档位 全批 **A40 / B29 / C5**，主批 A36 / B27 / C5。")

anchor = "> **状态注记（2026-12-04）**"
i = t.index(anchor)
j = t.index("\n", i)
t = t[:j + 1] + "\n" + NOTE + "\n" + t[j + 1:]

# ---------- 2. 速查入口 ----------
old = "| 最新一期 | [MOC · 2026-12-04](./MOC-2026-12-04.md) |"
assert t.count(old) == 1
t = t.replace(old, "| 最新一期 | [MOC · 2026-12-05](./MOC-2026-12-05.md) |")

old = "| 上一期 | [MOC · 2026-12-03](./MOC-2026-12-03.md) |"
assert t.count(old) == 1
t = t.replace(old, "| 上一期 | [MOC · 2026-12-04](./MOC-2026-12-04.md) |")

old = "（现有 1218 篇）"
assert t.count(old) == 1
t = t.replace(old, "（现有 1287 篇）")

# 最新运行状态整行替换
lines = t.splitlines()
for k, l in enumerate(lines):
    if l.startswith("| 最新运行状态 |"):
        lines[k] = ("| 最新运行状态 | [运行报告 2026-12-05](../../reports/XR-Daily-Report-2026-12-05.md)"
                    "（**12-04 周五公告批次，12-05 组未释放 → 单日组：主批 68 篇（55 新 + 13 残差采纳）+ backfill 6 篇**"
                    " = A40/B29/C5（主批 A36/B27/C5）；**本批无 S**，门③ **4.50 vs 4.500（margin +0.000、heavy_day_raw=true、"
                    "blockbuster=false）**，4.50 SLAM3R-V2 记 A†；公告日≠拉取日；listing **762 槽位 / 608 篇唯一**、"
                    "RSS 865 条 100% 覆盖（缺收 0）→ 免 id_list；KW 68 + 标题补扫 29 = 97 → 剔 42 → 55，"
                    "残差 511 判 26（5.09%）采纳 13 → 68；全文 72 FULL + 2 PARTIAL；门② **6 赛道、未回补**；"
                    "12-03 组 494 篇未入馆全已处置 → 0 漏网；补录报告见 [backfill-1205]"
                    "(../../reports/XR-Backfill-Report-backfill-1205.md)）"
                    "｜上一期 [运行报告 2026-12-04](../../reports/XR-Daily-Report-2026-12-04.md)"
                    "（12-03 单日组，主批 56 + backfill 6，门③ 4.30 < 4.500 / margin −0.200，无 S）"
                    "｜最新真实批次 [MOC 2026-12-05](./MOC-2026-12-05.md) |")
t = "\n".join(lines)

io.open(P, "w", encoding="utf-8").write(t)
print("note+entry ok")

# ---------- 3. 尾部两节 ----------
S = json.load(open("data/scored_1205.json", encoding="utf-8"))
D = {p["id"]: p for p in S}
T = json.load(open("data/gates_1205.json", encoding="utf-8"))["top10"]
BF = [p for p in S if p["batch"] == "backfill-1205"]
BF.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))

L = ["", "### 2026-12-05 新增（Top10 实数 10 篇：0 S / 10 A，非重磅日）", ""]
L.append("> 12-04（周五）公告批次，公告日≠拉取日（拉取 12-05 02:30）。12-05 公告组尚未释放（早于 08:00 北京时间），"
         "故本批为**单日组**（762 槽位 / 608 唯一），不含周末积压。门③ 现算 **4.50 vs 4.500**（845 条入窗 [11-05, 12-05)、"
         "剔除本批两批 `2026-12-05`/`backfill-1205`）→ `heavy_day_raw=true` 但 `margin=+0.000 < 0.05`、`blockbuster=false` "
         "→ **无 S**：4.50（SLAM3R-V2）与 4.20（WorldPrism）虽均 ≥4.20，按 11-17 口径非重磅日不授 S，记 **A†**。"
         "门① **0.273**（2612.05662 vs arXiv:2610.09853）；门② **6 赛道通过**（重建与SLAM×3、世界模型与仿真×2、感知与认知×2、"
         "内容生成 1、空间计算与UI 1、神经渲染 1），未触发回补、`rescreen_ops` 为空。全批覆盖 **12/12 赛道**。"
         "全文 **72 FULL（L0 71 + L1 1）+ 2 PARTIAL**（2612.04761 / 2612.04994）。"
         "**Top10 中有 2 篇由第 3.5 步残差复核捞回**（第 8 名手部偏置、第 9 名 PhotonJEPA）——若不做该步，Top10 会缺两席。"
         "评分校准 0 处 OVERRIDE（74 篇分值直接采信，总分由主会话按标准权重重算），披露见运行报告 §5.5。")
L.append("")
L.append("| # | 论文 | 赛道 | 分值 | 等级 | 证据 |")
L.append("|---:|---|---|---:|---|---|")
for n, pid in enumerate(T, 1):
    p = D[pid]
    gr = p["grade"] + ("†" if p["value"] >= 4.20 else "")
    L.append("| %d | %s | %s | %.2f | %s | %s |" % (n, p["title_zh"].replace("|", "/"), p["track"], p["value"], gr, p["evidence"]))
L.append("")
L.append("### backfill-1205 补录（6 篇：4 A / 2 B，非当日新提交）")
L.append("")
L.append("> 12-04 公告 RSS 混入的 `replace` 类旧稿再公告，**257 条 replace** 中 XR 且未入馆者取 6 篇首次入馆。"
         "首发月份 **2026-04（2604.13856）～ 2026-11（2611.10967 / 2611.39740）**；RSS 的 `published` 全为 2026-12-04，"
         "那是 replacement 的公告日而非首发日，本表单列「首发月」一列以区分。单独编号，不参与当日重磅日判定；"
         "**最高 4.15 即使计入主批也不改变当日最高 4.50 与无 S 结论**（4.15 < 4.20 的 S 线、更远低于基线 4.500），故结论稳健。"
         "6 篇中 5 篇 L0/FULL、1 篇 L1/FULL（2610.28257 SplatFlux，arXiv HTML 404 → ar5iv 全文），无 PARTIAL。"
         "代码可运行者仅 2606.31777（项目页）与 2610.28257（L1 抓取），其余以项目页或「待开源」为主，TRL 普遍记 2–3。"
         "详见 [backfill-1205 报告](../../reports/XR-Backfill-Report-backfill-1205.md)。")
L.append("")
L.append("| # | 论文 | 赛道 | 分值 | 等级 | 首发月 | 证据 |")
L.append("|---:|---|---|---:|---|---|---|")
for n, p in enumerate(BF, 1):
    L.append("| %d | %s | %s | %.2f | %s | 20%s-%s | %s |" % (
        n, p["title_zh"].replace("|", "/"), p["track"], p["value"], p["grade"],
        p["id"][:2], p["id"][2:4], p["evidence"]))
L.append("")

body = io.open(P, encoding="utf-8").read()
if body.endswith("\n"):
    body = body.rstrip("\n")
io.open(P, "w", encoding="utf-8").write(body + "\n" + "\n".join(L) + "\n")
print("tail appended")
