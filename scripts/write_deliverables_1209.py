# -*- coding: utf-8 -*-
"""2026-12-09 交付物：daily 三件套（7dim-table / scored / run_log）+ registry 幂等追加。"""
import collections, io, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY, ANN, MMDD = "2026-12-09", "2026-12-08", "1209"

rows = json.load(io.open("data/scored_1209.json", encoding="utf-8"))
gates = json.load(io.open("data/gates_1209.json", encoding="utf-8"))
auth = json.load(io.open("data/audit_1209_days.json", encoding="utf-8"))
res = json.load(io.open("data/residual_1209.json", encoding="utf-8"))
chk = json.load(io.open("data/check_prev1207_1209.json", encoding="utf-8"))
rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
G1, G2, G3 = gates["gate1"], gates["gate2"], gates["gate3"]
BC = gates["batch_counts"]
top = [r for r in rows if r["in_top10"]]
os.makedirs("papers/daily/%s" % DAY, exist_ok=True)


def disp(r):
    return "A†" if (r["grade"] == "A" and r["value"] >= 4.20) else r["grade"]


# ---------- 1. 7dim-table.md ----------
t = ["# 7 维对比表 · %s（12-08 公告批次，入馆 %d 篇 = 主池 83 + 残差采纳 20）" % (DAY, len(rows)), ""]
t.append("权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 S≥4.20 且 blockbuster=true / A3.60–4.20 / B3.00–3.60 / C<3.00。")
t.append("公告日 2026-12-08（周二）≠ 拉取日 2026-12-09（周三 02:30）；12-08 单日组 1,403 槽位 / 1,223 篇唯一；12-09 组 02:30 尚未释放。")
t.append("门③ 判为重磅日（4.57 ≥ 4.493，margin +0.077、blockbuster=true），故 ≥4.20 者记 S；未达 4.20 的 A 级不再标 †。")
t.append("")
t.append("## 主批（公告日 2026-12-08，%d 篇）" % len(rows))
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
t.append("> 说明：全部 %d 篇为本批新入馆（`new` %d / `cross` %d）；C 级 %d 篇仅入馆不解读；PARTIAL %d 篇（ar5iv 仅摘要页）按摘要级评估。"
         % (len(rows), sum(1 for r in rows if r["announce"] == "new"), sum(1 for r in rows if r["announce"] == "cross"),
            BC["C"], sum(1 for r in rows if r["evidence"] != "FULL")))
io.open("papers/daily/%s/7dim-table.md" % DAY, "w", encoding="utf-8").write("\n".join(t) + "\n")

# ---------- 2. scored.md ----------
s2 = ["# 评分明细与覆盖度校验 · %s" % DAY, ""]
s2.append("## 一、评分口径")
s2.append("- 权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位由 `scripts/grade_caliber.py::assign_grade` 单点实现。")
s2.append("- 评分依据：全文证据摘录（`data/excerpt_1209/g0*.txt`，按数字密度抽取实验句窗）+ 分组交叉评分，主会话按标准权重重算总分。")
s2.append("- 档位分布：S %d / A %d / B %d / C %d（均值 %.3f）。" % (BC.get("S", 0), BC["A"], BC["B"], BC["C"],
                                                          sum(r["value"] for r in rows) / len(rows)))
s2.append("")
s2.append("## 二、覆盖度三关")
s2.append("- 门① 同质去重：最大 Jaccard **%.3f**（%s vs 库内 %s），阈值 0.62 → **PASS**。"
          % (G1["max_jaccard"], G1["pair"][0], G1["pair"][1]))
s2.append("  - Top5 相似对：" + "；".join("%s↔%s %.3f" % (p["id"], p["vs"], p["j"]) for p in G1["top5"]))
s2.append("- 门② 赛道覆盖：定稿 Top10 覆盖 **%d 赛道**（%s），纯值即达、未触发回补 → **PASS**；全批 11 赛道。"
          % (G2["n_tracks"], " / ".join("%s %d" % (k, v) for k, v in G2["top10_tracks"].items())))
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
s2.append("- 摘要级 KW 命中 145 + 标题级扩展补扫 59 = **204** 候选；逐条人工判读剔除 **121** 篇非 XR → 主池 **83**。")
s2.append("- 残差复核：扫描 **%d** 条非 XR、疑似漏检 **%d**（%.2f%%）、采纳 **%d** → 合计 **%d** 篇。"
          % (res["n_scanned"], res["n_flagged"], res["rate"] * 100, 20, len(rows)))
s2.append("- 剔除原因分布（摘要级）：泛 CV/图像与视频生成（无 3D 表示）、机器人操作与 VLA、医疗影像、遥感与地理信息、"
          "UAV/自动驾驶、GUI 与文档 agent、语音与 NLP、量子/地球物理/材料等；详见 `data/xr_drop_1209.json`。")
s2.append("")
s2.append("## 五、OUTDATED / SUPERSEDED")
s2.append("- 本批 **0** 条：未发现被本批新作取代的库内论文，亦未发现本批论文依赖已被淘汰技术栈的证据。")
io.open("papers/daily/%s/scored.md" % DAY, "w", encoding="utf-8").write("\n".join(s2) + "\n")

# ---------- 3. run_log.md ----------
slots = sum((v["new"][ANN]["declared"] or 0) for v in auth.values())
rl = ["# 运行日志 · %s（12-08 公告批次）" % DAY, ""]
rl.append("## 1. 对账（先于拉取）")
rl.append("- `scripts/audit_listing_1209.py`：7 分类 `show=500` 单页；最新公告日全部 **2026-12-08**；12-08 组 **%d 槽位 / 1,223 篇唯一**"
          "（cs.CV 540 补 40、cs.AI 551 补 51）；12-09 组 `declared=None`（02:30 未释放）。" % slots)
rl.append("- 上一公告组（12-07）复核：`scripts/audit_prev1207_paged_1209.py` 对 cs.CV/cs.AI 分页补采（12-08 大组把 12-07 组挤出首页），"
          "`scripts/check_prev1207_1209.py` 比对：权威组 470 篇、今日复采覆盖 465、未入馆 **%d** 全部落入上批处置集合 → **0 漏网、无 backfill**；"
          "另 5 篇已入馆但今日分页未覆盖（2612.06509 / 06718 / 06735 / 07016 / 07380）。"
          % chk["unregistered"])
rl.append("")
rl.append("## 2. 数据源与采集")
rl.append("- `export.arxiv.org` 与 listing 均可用；RSS 7/7 分类成功，`--no-filter` 去重 **1,825 条**（new 867 / cross 356 / replace 602），"
          "`published` 全为 2026-12-08；与上一批 `2026-12-08_all`（689 条）比对 `cur_only=1807` → 非陈旧 feed。")
rl.append("- listing 1,223 篇在 RSS 集合中覆盖率 **1.0000（缺收 0）** → 摘要级过滤直接使用 RSS 全量，免 API `id_list`（规避 429 静默丢批）。")
rl.append("")
rl.append("## 3. 甄别")
rl.append("- 库内既有 cross 再公告 0 篇；KW 145 + 标题扩展 59 = 204；人工判读剔除 121（原因见 `data/xr_drop_1209.json`）→ 主池 83。")
rl.append("- 残差复核：`residual_scan.py dump/ingest 1209`，1,019 条切片 6 批逐条通读（3 组并行），疑似 **%d**（%.2f%%）、采纳 **20**。"
          % (res["n_flagged"], res["rate"] * 100))
rl.append("")
rl.append("## 4. 全文抓取")
rl.append("- 主池 83 篇 + 残差 20 篇，串行 3s/篇；**99 × L0/FULL + 4 × L1/PARTIAL**"
          "（2612.08881 / 2612.10668 / 2612.08793 / 2612.10725：arXiv HTML 404 + ar5iv 仅摘要页，按摘要级评估并在表中标 PARTIAL）。")
rl.append("- manifest 覆盖 **103/103**（161 条累计；抓后断言 `len(_manifest.json) == 本篇数` 通过，未复现 O-15）。")
rl.append("")
rl.append("## 5. 评分与三关")
rl.append("- 分组评分（6 组）× 主会话按标准权重重算；S %d / A %d / B %d / C %d。"
          % (BC.get("S", 0), BC["A"], BC["B"], BC["C"]))
rl.append("- 门① %.3f PASS；门② %d 赛道 PASS（未回补）；门③ %.2f vs %.3f（%d 条入窗，剔除本批）margin %+.3f、blockbuster=%s → 重磅日 %d 篇 S。"
          % (G1["max_jaccard"], G2["n_tracks"], G3["today_max"], G3["base"], G3["window_n"], G3["margin"],
             str(G3["blockbuster"]).lower(), BC.get("S", 0)))
rl.append("")
rl.append("## 6. 产物")
rl.append("- 报告 `reports/XR-Daily-Report-2026-12-09.md`；原子笔记 90 篇（C 级 13 篇仅入馆）；当日 MOC；总索引五处刷新；registry 1,758 → 1,861。")
rl.append("- 失败/降级清单：4 篇 PARTIAL（见 §4）；无抓取失败、无限流。")
rl.append("")
rl.append("## 7. 已知问题与下批注意")
rl.append("- `[numbers]` 摘录器首版按空行切段，而全文本为硬换行 → 该段为空，导致 3 个分组首轮评分缺实验证据；已改为「折行合一 + 5 句滑窗」并复核调整（g00 调 2 篇、g01 调 4 篇、g02 调 3 篇）。")
rl.append("- `residual_scan` 6 批切片（1,019 条）宜并行复核；单批 190 条已接近单次通读上限。")
rl.append("- 关键词盲区仍集中在「4D 场景生成 / 世界模型 / 铰接 3D 资产」，本批残差采纳的 20 篇中有 2 篇进入 Top10（2612.08203、2612.10095 之主池来源与残差来源需逐条核对 recall 字段）。")
io.open("papers/daily/%s/run_log.md" % DAY, "w", encoding="utf-8").write("\n".join(rl) + "\n")
print("WROTE daily 3 files")

# ---------- 4. registry ----------
REG = "papers/library/registry.jsonl"
BAK = REG + ".bak-20261209"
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
