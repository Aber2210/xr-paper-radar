# -*- coding: utf-8 -*-
"""2026-12-10 交付物：daily 三件套（7dim-table / scored / run_log）+ registry 幂等追加。"""
import collections, io, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY, ANN, MMDD = "2026-12-10", "2026-12-09", "1210"

rows = json.load(io.open("data/scored_1210.json", encoding="utf-8"))
gates = json.load(io.open("data/gates_1210.json", encoding="utf-8"))
auth = json.load(io.open("data/audit_1210_days.json", encoding="utf-8"))
res = json.load(io.open("data/residual_1210.json", encoding="utf-8"))
chk = json.load(io.open("data/check_prev1208_1210.json", encoding="utf-8"))
cand = json.load(io.open("data/cand_1210.json", encoding="utf-8"))
drop = json.load(io.open("data/xr_drop_1210.json", encoding="utf-8"))
rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
G1, G2, G3 = gates["gate1"], gates["gate2"], gates["gate3"]
BC = gates["batch_counts"]
top = [r for r in rows if r["in_top10"]]
os.makedirs("papers/daily/%s" % DAY, exist_ok=True)


def cls(v):
    r = v.get("recall", "")
    if r == "RESIDUAL":
        return "RESIDUAL"
    if r.startswith("KW_COOCC"):
        return "COOCC"
    if r == "KW":
        return "KW"
    return "TITLE_EXTRA"


SRC = collections.Counter(cls(v) for v in cand.values())
PARTIAL = [r["id"] for r in rows if r["evidence"] != "FULL"]
slots = sum((v["new"][ANN]["declared"] or 0) for v in auth.values())
uniq = len({k for k, v in json.load(io.open("data/newday_1210.json", encoding="utf-8")).items()
            if v[2] == ANN})


def disp(r):
    return "A†" if (r["grade"] == "A" and r["value"] >= 4.20) else r["grade"]


# ---------- 1. 7dim-table.md ----------
t = ["# 7 维对比表 · %s（12-09 公告批次，入馆 %d 篇 = 主池 %d + 残差采纳 %d）"
     % (DAY, len(rows), len(rows) - SRC["RESIDUAL"], SRC["RESIDUAL"]), ""]
t.append("权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 S≥4.20 且 blockbuster=true / A3.60–4.20 / B3.00–3.60 / C<3.00。")
t.append("公告日 2026-12-09（周三）≠ 拉取日 2026-12-10（周四 02:30）；12-09 单日组 **%d 槽位 / %d 篇唯一**；12-10 组 02:30 尚未释放（时刻未到）。" % (slots, uniq))
t.append("门③ 判为重磅日（%.2f ≥ %.3f，margin %+.3f、blockbuster=true），故 ≥4.20 者记 S；未达 4.20 的 A 级不再标 †。"
         % (G3["today_max"], G3["base"], G3["margin"]))
t.append("")
t.append("## 主批（公告日 2026-12-09，%d 篇）" % len(rows))
t.append("")
t.append("| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 公告 | 证据 |")
t.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(rows, 1):
    s = r["scores"]
    t.append("| %d | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s | %s | %s |"
             % (i, r["id"], r["title_zh"], r["track"], s["IMP"], s["NOV"], s["TEC"], s["EXP"],
                s["PER"], s["TRL"], s["REP"], r["value"], disp(r), r["announce"],
                "FULL" if r["evidence"] == "FULL" else "PARTIAL"))
t.append("")
t.append("> 说明：全部 %d 篇为本批新入馆（`new` %d / `cross` %d）；C 级 %d 篇仅入馆不解读；PARTIAL %d 篇（%s，arXiv HTML 404 + ar5iv 仅摘要页）按摘要级评估，已显式声明。"
         % (len(rows), sum(1 for r in rows if r["announce"] == "new"),
            sum(1 for r in rows if r["announce"] == "cross"), BC["C"], len(PARTIAL), " / ".join(PARTIAL)))
io.open("papers/daily/%s/7dim-table.md" % DAY, "w", encoding="utf-8").write("\n".join(t) + "\n")

# ---------- 2. scored.md ----------
s2 = ["# 评分明细与覆盖度校验 · %s" % DAY, ""]
s2.append("## 一、评分口径")
s2.append("- 权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位由 `scripts/grade_caliber.py::assign_grade` 单点实现。")
s2.append("- 评分依据：全文证据摘录（`data/excerpt_1210/g0*.txt`，折行合一后按数字密度取句窗）+ 6 组交叉评分，主会话按标准权重重算总分（不采信子组自算总分）。")
s2.append("- 档位分布：S %d / A %d / B %d / C %d（均值 %.3f）。"
         % (BC.get("S", 0), BC["A"], BC["B"], BC["C"], sum(r["value"] for r in rows) / len(rows)))
s2.append("")
s2.append("## 二、覆盖度三关")
s2.append("- 门① 同质去重：最大 Jaccard **%.3f**（%s vs 库内 %s），阈值 0.62 → **PASS**。"
         % (G1["max_jaccard"], G1["pair"][0], G1["pair"][1]))
s2.append("  - Top5 相似对：" + "；".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in G1["top5"]))
s2.append("- 门② 赛道覆盖：定稿 Top10 覆盖 **%d 赛道**（%s），纯值即达、未触发回补 → **PASS**；全批 %d 赛道。"
         % (G2["n_tracks"], " / ".join("%s %d" % (k, v) for k, v in G2["top10_tracks"].items()),
            len(G2["all_batch_tracks"])))
s2.append("- 门③ 价值天花板：today_max **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（窗口 [%s, %s)、%d 条入窗、按 batch 剔除本批）"
         " → margin **%+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、`s_awarded=%s` → **重磅日，%d 篇 S**。"
         % (G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"], G3["margin"],
            str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), str(G3["s_awarded"]).lower(),
            BC.get("S", 0)))
s2.append("")
s2.append("## 三、定稿 Top10")
s2.append("| # | arXiv | 论文 | 赛道 | 总分 | 档 |")
s2.append("|---|---|---|---|---|---|")
for i, r in enumerate(top, 1):
    s2.append("| %d | %s | %s | %s | %.2f | %s |" % (i, r["id"], r["title_zh"], r["track"], r["value"], disp(r)))
s2.append("")
s2.append("## 四、召回与剔除")
s2.append("- 摘要级 KW 命中 **55** + 标题级扩展补扫 **31** + 本批新增 COOCC 共现规则 **30** = **116** 候选；逐条人工判读剔除 **%d** 篇非 XR → 主池 **%d**（KW %d / COOCC %d / 标题扩展 %d）。"
         % (len(drop), sum(SRC[k] for k in ("KW", "COOCC", "TITLE_EXTRA")), SRC["KW"], SRC["COOCC"], SRC["TITLE_EXTRA"]))
s2.append("- COOCC 规则（本批新增）：`world model` / `4d scene` / `articulated` / `revisit` / `scene graph` 等宽泛词必须与 3D/空间锚点同现才计入召回；30 条命中里精确率 **7/30 = 23.3%**（其余 23 条为机器人世界模型/视频理解），远低于 KW 的 31/55 = 56.4%。")
s2.append("- 残差复核：扫描 **%d** 条非 XR、疑似漏检 **%d**（%.2f%%）、采纳 **%d** → 合计 **%d** 篇。"
         % (res["n_scanned"], res["n_flagged"], res["rate"] * 100, SRC["RESIDUAL"], len(rows)))
s2.append("- 剔除原因分布：机器人操作与世界模型（VLA/抓取/人形/四足/铰接仿真）最多，其次泛 CV 与视频理解、遥感测绘、医疗影像、自动驾驶、LLM/agent；逐条原因见 `data/xr_drop_1210.json`。")
s2.append("")
s2.append("## 五、OUTDATED / SUPERSEDED")
s2.append("- 本批 **0** 条：未发现被本批新作取代的库内论文，亦未发现本批论文依赖已被淘汰技术栈的证据。")
io.open("papers/daily/%s/scored.md" % DAY, "w", encoding="utf-8").write("\n".join(s2) + "\n")

# ---------- 3. run_log.md ----------
rl = ["# 运行日志 · %s（12-09 公告批次）" % DAY, ""]
rl.append("## 1. 对账（先于拉取）")
rl.append("- `scripts/audit_listing_1210.py`：7 分类 `show=500`；最新公告日全部 **2026-12-09**；12-09 组 **%d 槽位 / %d 篇唯一**"
          "（cs.CV 221 / cs.GR 12 / cs.HC 23 / cs.MM 9 / cs.RO 124 / cs.AI 315 / eess.IV 8）；12-10 组 `declared=None`（02:30 未释放，属「时刻未到」）。" % (slots, uniq))
rl.append("- 上一公告组（12-08，1,494 槽位 / 1,223 唯一）复核：`scripts/check_prev1208_1210.py` —— 权威组 **%d**、今日复采覆盖 **%d**、"
          "已入馆 %d、未入馆 **%d** 全部落入 12-09 批处置集合（xr_pool 204 / nonxr 1,019 / old_replace 66 / residual 75），`unhandled=0` → **0 漏网、无 backfill**。"
          % (chk["authoritative_group"], chk["recoll_covers_auth"], chk["registered_from_group"], chk["unregistered"]))
rl.append("- 说明：12-08 大组被 12-09 新组挤出首页，cs.CV / cs.AI 各自动补采 1 页（merged 261 / 366），逐分类 `declared=got`。")
rl.append("")
rl.append("## 2. 数据源与采集")
rl.append("- `export.arxiv.org` 200（前沿 submittedDate **2026-12-08T18:59:59Z**）、第二主机 `arxiv.org/api/query` 本次超时（WinError 10060，历史偶发）；"
          "`submittedDate` 12-09 / 12-10 逐日 total=0（12-09 提交尚未公告，符合 08:00 北京时间释放口径）。")
rl.append("- RSS 7/7 分类成功，`--no-filter` 去重 **873 条**（new 403 / cross 194 / replace 276），`published` 全为 2026-12-09；"
          "与上一批 `2026-12-09_all`（1,825 条）比对 `cur_only=832` → 非陈旧 feed。")
rl.append("- listing %d 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 摘要级过滤直接使用 RSS 全量，免 API `id_list`。" % uniq)
rl.append("")
rl.append("## 3. 甄别")
rl.append("- 库内既有 cross 再公告 **0** 篇；KW 55 + 标题扩展 31 + COOCC 30 = **116**；人工判读剔除 **%d**（原因见 `data/xr_drop_1210.json`）→ 主池 **47**。" % len(drop))
rl.append("- 残差复核：`residual_scan.py dump/ingest 1210`，%d 条切片 3 批（190/190/101）逐条通读，疑似 **%d**（%.2f%%）、采纳 **20** → 合计 **%d** 篇。"
          % (res["n_scanned"], res["n_flagged"], res["rate"] * 100, len(rows)))
rl.append("")
rl.append("## 4. 全文抓取")
rl.append("- 67 篇串行 3s/篇；**64 × L0/FULL + 3 × L1/PARTIAL**（%s：arXiv HTML 各 404、ar5iv 仅返回摘要落地页，正文不可得 → 按摘要级评估并在表中标 PARTIAL）。" % " / ".join(PARTIAL))
rl.append("- manifest 覆盖 **67/67**（累计 248 条；抓后断言 `len(_manifest.json) == 本篇数` 通过，未复现 O-15）。")
rl.append("")
rl.append("## 5. 评分与三关")
rl.append("- 6 组交叉评分（每组 10–12 篇）× 主会话按标准权重重算；S %d / A %d / B %d / C %d。"
          % (BC.get("S", 0), BC["A"], BC["B"], BC["C"]))
rl.append("- 门① %.3f PASS；门② %d 赛道 PASS（纯值即达，未回补）；门③ %.2f vs %.3f（[%s, %s)、%d 条入窗、剔除本批）margin %+.3f、`heavy_day_raw=%s`、`blockbuster=%s` → 重磅日 %d 篇 S。"
          % (G1["max_jaccard"], G2["n_tracks"], G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"],
             G3["window_n"], G3["margin"], str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(), BC.get("S", 0)))
rl.append("- 校准说明：today_max 4.65（2612.12068 One-VIO）为库内 1,861 篇中最高分，且较窗口均分高 0.143；"
          "若严格按「准确率提升」口径把该篇 PER 记 4（免标定场景的跟踪序列数 101/109 vs 最强基线 41/109、AUC 0.87 vs 0.20 已远超 30%，故本批判 PER=5），"
          "则 today_max 降至 4.55、margin +0.043 < 0.05 → 属「险过」、S 不授予。替代读数已写入报告 §5.5。")
rl.append("")
rl.append("## 6. 产物")
rl.append("- 报告 `reports/XR-Daily-Report-2026-12-10.md`；原子笔记 %d 篇（C 级 %d 篇仅入馆）；当日 MOC；总索引五处刷新；registry 1,861 → %d。"
          % (len(rows) - BC["C"], BC["C"], 1861 + len(rows)))
rl.append("- 失败/降级清单：3 篇 PARTIAL（见 §4）；无抓取失败、无限流。")
rl.append("")
rl.append("## 7. 已知问题与下批注意")
rl.append("- COOCC 规则首跑精确率 23.3%（7/30），低于 KW 层 56.4%：词表扩召回已见效（7 篇入池、含 Top10 若干），但「world model」在机器人域噪声极大，"
          "下批建议把 `world model` 与 `robot*/manipulat*/humanoid/locomotion` 的**负向共现**显式排除，而非继续放宽锚点。")
rl.append("- 2612.12910（耳廓关键点）与 2612.12671（可穿戴离合器）同为 PARTIAL 且行数极短，已在评分时下压 TEC/EXP；下批遇 chars<6000 且首屏含 `Skip to main content` 一律直接判 PARTIAL，勿浪费时间重抓。")
rl.append("- 本批 Top10 门槛 3.92、Top10 只有 2 篇 ≥4.00：属「厚腰薄顶」延续，门③ 靠单篇 4.65 撑起，报告已注明不得称「整体突破」。")
io.open("papers/daily/%s/run_log.md" % DAY, "w", encoding="utf-8").write("\n".join(rl) + "\n")
print("WROTE daily 3 files")

# ---------- 4. registry ----------
REG = "papers/library/registry.jsonl"
BAK = REG + ".bak-20261210"
if not os.path.exists(BAK):
    shutil.copyfile(REG, BAK)
    print("BACKUP", BAK)
exist = set()
for l in io.open(REG, encoding="utf-8"):
    if l.strip():
        exist.add(json.loads(l)["id"].split(":")[-1].split("v")[0])
add = skip = 0
with io.open(REG, "a", encoding="utf-8") as f:
    for r in rows:
        if r["id"] in exist:
            skip += 1
            continue
        f.write(json.dumps({
            "id": "arXiv:" + r["id"], "title": r["title"], "title_zh": r["title_zh"],
            "track": r["track"], "date": DAY, "value": r["value"], "grade": r["grade"],
            "scores": r["scores"], "status": "CURRENT", "evidence": r["evidence"],
            "fetch_level": r["level"], "fulltext_chars": r["chars"],
            "in_top10": bool(r["in_top10"]), "batch": DAY, "announce_day": ANN,
        }, ensure_ascii=False) + "\n")
        add += 1
print("registry added", add, "skipped", skip)
gc = collections.Counter()
for l in io.open(REG, encoding="utf-8"):
    if l.strip():
        gc[json.loads(l)["grade"]] += 1
print("registry total", sum(gc.values()), dict(sorted(gc.items())))
