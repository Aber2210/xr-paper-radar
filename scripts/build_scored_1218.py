# -*- coding: utf-8 -*-
"""2026-12-18 定稿评分：主批 54 篇（主池 38 + 残差采纳 16）+ backfill-1218 6 篇 = 60 篇。

权重 IMP .20 / NOV .20 / TEC .15 / EXP .15 / PER .15 / TRL .08 / REP .07。
分类口径：8 L1 + 32 L2（l1/l2/l2_conf），legacy track 保留。
主会话校准 OVERRIDE（相对子代理初评，每条有全文事实依据）。
"""
import collections
import datetime
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade_caliber import assign_grade, S_MIN
from gate1 import scan_gate1

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)

W = {"IMP": .20, "NOV": .20, "TEC": .15, "EXP": .15, "PER": .15, "TRL": .08, "REP": .07}
MMDD, DAY, ANN = "1218", "2026-12-18", "2026-12-17"
TODAY = datetime.date(2026, 12, 18)
LO = (TODAY - datetime.timedelta(days=30)).isoformat()
BF_BATCH = "backfill-1218"

# 主会话校准：仅在「证据强度与档位不匹配」处调整（子代理普遍给 EXP/PER 偏高）
# 主会话校准（2026-12-18）：四组子代理在 IMP/NOV/TEC/EXP/PER 五维的 5 分率 24.5%（1216/1217 两批 9.9%），
# 存在整体上浮一档的严重度漂移；按统一锚点逐篇以全文证据复核（5=顶会级/显著提升/完整验证；4=合格；REP 最高 4）。
OVERRIDE = {
    # 26114 Narcissus：IMP/NOV/TEC/PER 5 维持（24 平台、真机 134/134、开源）；EXP 5→4（真机定量仅 YAM 单平台，其余定性）；REP 5→4
    "2612.26114": {"EXP": 4, "REP": 4},
    # 27228 OpenVGL：NOV/EXP/PER 5（50K 标注匹配百万级 SOTA）；IMP 5→4（数据成本非唯一瓶颈）；TEC 4 不变；REP 5→4
    "2612.27228": {"IMP": 4, "REP": 4},
    # 25705 Coop3rSLAM：NOV/PER 5（解耦式协同 SLAM，传低 43×）；IMP/TEC/EXP 5→4（基准与开销常规）
    "2612.25705": {"IMP": 4, "TEC": 4, "EXP": 4},
    # 26671 PMM：NOV/TEC/PER 5（闭环联合训练+一阶梯度回传，落倒降一量级）；IMP/EXP 5→4（仅仿真）
    "2612.26671": {"IMP": 4, "EXP": 4},
    # 27150 CAB：NOV/TEC/EXP 5（LTT 保证、2,623 对盲测、72 条件风险≤0.62%）；IMP/PER 5→4（1.68–2.71×，插件收益）
    "2612.27150": {"IMP": 4, "PER": 4},
    # 26381 ARMA：NOV/EXP/PER 5（修复 90% 掩码、斜率 0.80/0.77、重缩放领先 15pp）；IMP/TEC/REP 5→4
    "2612.26381": {"IMP": 4, "TEC": 4, "REP": 4},
    # 25832 WorldMax：IMP/TEC/PER 5→4（人评胜率 61.9 vs 38.1、耗时 -43%）；NOV 5 维持
    "2612.25832": {"IMP": 4, "TEC": 4, "PER": 4},
    # 26339 PanoWorld 2.0：TEC/EXP 5 维持；IMP/NOV 5→4（显式结构增益 +2.98–18.98pp）
    "2612.26339": {"IMP": 4, "NOV": 4},
    # 27224 NanoRelive：PER 5 维持（20.9×、显存 -43%）；TEC/EXP 5→4（PSNR 11.96 低于 NeoVerse 12.40）
    "2612.27224": {"TEC": 4, "EXP": 4},
    # 27192 3D 滑块：NOV 5 维持；PER 5→4（Gap 0.000 vs 0.148，断裂率 4.0 vs 4.2 增益有限）
    "2612.27192": {"PER": 4},
    # 26331 StreamReason：NOV/PER 5 维持；IMP/TEC 5→4（基准增益 75.6 vs 71.5）
    "2612.26331": {"IMP": 4, "TEC": 4},
    # 25474 手术世界模型：EXP 5 维持（39 名医生盲评）；IMP/NOV/TEC 5→4（SAFE 基准+组合训练，范围限手术仿真）
    "2612.25474": {"IMP": 4, "NOV": 4, "TEC": 4},
    # 26249 Lorikeet：NOV 5 维持；IMP/TEC/REP 5→4（13 任务可比专用模型，摘录无数值表）
    "2612.26249": {"IMP": 4, "TEC": 4, "REP": 4},
    # 25196 cuVSLAM：TEC/PER 5 维持（APE 0.242→0.097、3.8×、<2ms）；IMP 5→4（工程集成增量）
    "2612.25196": {"IMP": 4},
    # 26059 AlignDeformer：NOV 5 维持；TEC/EXP/PER 5→4（人类偏好 2–3×/10×、LSR 0.810 vs 0.120）
    "2612.26059": {"TEC": 4, "EXP": 4, "PER": 4},
    # 25685 ReSurf-Endo：IMP/TEC/EXP 5→4（PSNR 34.54 vs 32.72；单模态内镜）
    "2612.25685": {"IMP": 4, "TEC": 4, "EXP": 4},
    # 25372 AutoCOLMAP：EXP 5 维持（8 数据集、5 骨干）；IMP/TEC 5→4（搜索 1–18h/场景）
    "2612.25372": {"IMP": 4, "TEC": 4},
    # 25726 Quorum：EXP 5 维持（25h、10 标注者）；IMP/NOV/TEC 5→4
    "2612.25726": {"IMP": 4, "NOV": 4, "TEC": 4},
    # 26306 PI-EMG：TEC/EXP 5→4（增益 9–16%，单数据集）
    "2612.26306": {"TEC": 4, "EXP": 4},
    # 25667 MITE：NOV/TEC 5→4（FA 68.6 vs 50.0，EVIMO2 增益有限）
    "2612.25667": {"NOV": 4, "TEC": 4},
    # 26984 Ω-GS：TEC 5 维持；EXP 5→4（13 静态场景）
    "2612.26984": {"EXP": 4},
    # 26777 CommunityWeaver：TEC 5 维持；EXP 5→4（长程导航进入率 16%）
    "2612.26777": {"EXP": 4},
    # 26110 AA-LIO：IMP 5→4（仅 2 数据集、GEODE 绝对 APE 仍 20–70 m）
    "2612.26110": {"IMP": 4},
    # 27153 SSUP3R：PER 5→4（教师含噪，增益限于深度/法线）
    "2612.27153": {"PER": 4},
    # backfill 同口径校准：2607.22123 DB-VIO IMP/NOV/TEC→4（EuRoC t_rel 2.31 vs 9.13、漂移降 63–80%，仍为增量式 VIO）
    "2607.22123": {"IMP": 4, "NOV": 4, "TEC": 4},
    # 2508.05899 HOLODECK 2.0（旧稿 v4）：IMP/TEC/EXP 5→4（PSA 38.04 仍低于 PartCrafter 58.76）
    "2508.05899": {"IMP": 4, "TEC": 4, "EXP": 4},
}

S = json.load(open("data/scores_1218.json", encoding="utf-8"))
pool = json.load(open("data/cand_1218.json", encoding="utf-8"))
bf = json.load(open("data/backfill_pool_1218.json", encoding="utf-8"))
nonxr = json.load(open("data/nonxr_1218.json", encoding="utf-8"))
newday = json.load(open("data/newday_1218.json", encoding="utf-8"))
res = json.load(open("data/residual_1218.json", encoding="utf-8"))
man = json.load(open("data/fulltext/_manifest.json", encoding="utf-8"))

_L2_TRACK = {"渲染加速与实时化": "渲染与显示", "系统传输与工具链": "系统与平台", "显示与光学器件": "渲染与显示"}


def legacy_track(l1, l2):
    if l2 in _L2_TRACK:
        return _L2_TRACK[l2]
    return {
        "三维表征与渲染": "神经渲染",
        "空间感知与建图定位": "重建与SLAM",
        "生成与世界模型": ("内容生成" if l2 in ("三维与多视角生成", "视频与图像生成编辑") else "世界模型与仿真"),
        "人机交互与界面": "空间计算与UI",
        "化身与人体": "化身与人体",
        "感知与认知": "感知与认知",
        "器件触觉与系统": "触觉与多模态",
        "评测与数据": "评估与数据集",
    }[l1]


res_ids = {i for i, v in pool.items() if (v or {}).get("recall") == "RESIDUAL"}
reg_ids = set()
for l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if l.strip():
        d = json.loads(l)
        if str(d.get("batch") or "") != DAY:
            reg_ids.add(d["id"].split(":")[-1].split("v")[0])

allids = list(pool) + list(bf)
dupe = [i for i in allids if i in reg_ids]
if dupe:
    raise SystemExit("库内已有，不得重复入馆: %s" % dupe)
missing = [i for i in allids if i not in man]
if missing:
    raise SystemExit("manifest 缺: %s" % missing)
assert set(S) == set(allids), "scores 与 cand+bf 不一致: %s" % (set(S) ^ set(allids))

rows = []
for i in sorted(allids):
    s = S[i]
    sc = dict(s["scores"])
    sc.update(OVERRIDE.get(i, {}))
    if i in bf:
        rec = bf[i]
        batch = BF_BATCH
        track = legacy_track(rec["l1"], rec["l2"])
        l1, l2, l2c = rec["l1"], rec["l2"], rec.get("l2_conf", "manual")
        announce, recall = "replace", "replace"
        pub, cat, aday = rec.get("published_rss") or "", rec.get("cat") or "", ANN
    else:
        rec = pool[i]
        batch = DAY
        l1 = s.get("l1") or rec.get("l1") or ""
        l2 = s.get("l2") or rec.get("l2") or ""
        l2c = s.get("l2_conf") or rec.get("l2_conf") or ""
        track = s.get("track") or rec.get("track") or legacy_track(l1, l2)
        announce = rec.get("announce") or "new"
        recall = ("RESIDUAL_ADOPT" if i in res_ids else (rec.get("recall") or "KW"))
        nd = newday.get(i)
        aday = nd[2] if nd else ANN
        pub, cat = rec.get("published_rss") or "", rec.get("cat") or ""
    rows.append({
        "id": i, "title": rec.get("title", ""), "title_zh": s["zh"],
        "track": track, "l1": l1, "l2": l2, "l2_conf": l2c,
        "batch": batch, "gist": s["gist"], "announce": announce, "recall": recall,
        "published": pub, "cat": cat, "announce_day": aday,
        "value": round(sum(W[k] * sc[k] for k in W), 2),
        "scores": sc,
        "evidence": man[i].get("evidence", ""), "level": man[i].get("level", ""),
        "chars": man[i].get("chars", 0),
    })

rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
main = [r for r in rows if r["batch"] == DAY]
bfr = [r for r in rows if r["batch"] == BF_BATCH]
print("papers", len(rows), "main", len(main), "backfill", len(bfr),
      "| residual adopted", sum(1 for r in rows if r["recall"] == "RESIDUAL_ADOPT"))
print("L1 分布:", dict(collections.Counter(r["l1"] for r in rows)))
print("main top15:", [(r["id"], r["value"]) for r in main[:15]])
print("bf:", [(r["id"], r["value"]) for r in bfr])

# ---------- 门① 同质（统一口径 gate1.py，symmetric title+title_zh） ----------
reg = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
THIS_RUN = sorted({r["batch"] for r in rows})
g1 = scan_gate1(rows, reg, THIS_RUN)
print("门①", g1["caliber"], "max", g1["max_jaccard"], g1["pair"], "watch", g1["watch_n"],
      "pass", g1["pass"], "legacy", g1["legacy_asymmetric"]["max_jaccard"])
print("门① watch:", [(w.get("id"), w.get("vs"), w.get("j")) for w in g1.get("watch", [])][:12])

# ---------- 门② L1 覆盖（主批 Top10） ----------
top = main[:10]
pure = dict(collections.Counter(r["l1"] for r in top))
rescreen = []
CAP = 4


def rebalance(top):
    while True:
        cnt = collections.Counter(r["l1"] for r in top)
        over = [k for k, v in cnt.items() if v > CAP]
        have = set(cnt)
        need_new = len(have) < 4
        if not over and not need_new:
            break
        k = max(over, key=lambda k: cnt[k]) if over else max(cnt, key=lambda k: cnt[k])
        cand_d = [r for r in top if r["l1"] == k]
        drop = min(cand_d, key=lambda r: (r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
        pool_rest = [r for r in main if r not in top]
        if over:
            pool_rest = [r for r in pool_rest if r["l1"] not in have]
        if not pool_rest:
            break
        best_val = max(r["value"] for r in pool_rest)
        add = sorted([r for r in pool_rest if r["value"] == best_val],
                     key=lambda r: (-r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))[0]
        top = [r for r in top if r is not drop] + [add]
        top.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
        rescreen.append({"drop": drop["id"], "add": add["id"], "reason": ("cap" if over else "diversity")})
    return top


top = rebalance(list(top))
cov = collections.Counter(r["l1"] for r in top)
gate2_pass = (len(cov) >= 4) and (max(cov.values()) <= CAP)
print("门② 纯值 L1:", pure, "→ 定稿:", dict(cov), "pass", gate2_pass, "回补", rescreen)

# ---------- 门③ 天花板（主批 today_max；窗口半开剔除本批两批） ----------
win = [r for r in reg if LO <= r.get("date", "") < TODAY.isoformat()
       and str(r.get("batch") or "") not in THIS_RUN]
lib_top = sorted(win, key=lambda r: (-r.get("value", 0), r["id"]))[:10]
base = round(sum(r["value"] for r in lib_top) / len(lib_top), 4) if lib_top else 0.0
today_max = max(r["value"] for r in main)
margin = round(today_max - base, 4)
heavy_raw = today_max >= base
blockbuster = bool(heavy_raw and margin >= 0.05)
print("门③ window=[%s, %s) 入窗 %d 条" % (LO, TODAY, len(win)))
print("门③ today_max=%s base=%s margin=%s heavy_raw=%s blockbuster=%s" % (today_max, base, margin, heavy_raw, blockbuster))
print("门③ 库内 Top10:", [(r["id"], r["value"], r.get("date")) for r in lib_top])

top_ids = {t["id"] for t in top}
for r in rows:
    r["grade"] = assign_grade(r["value"], r["batch"], blockbuster)
    r["in_top10"] = r["id"] in top_ids
    if r["value"] >= S_MIN and r["grade"] == "A":
        r["grade_note"] = ("达 S 分数线（4.20）但门③ 未判重磅日，按校准口径记 A" if r["batch"] == DAY
                           else "backfill 批次按口径最高记 A")

json.dump(rows, open("data/scored_1218.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
gd = collections.Counter(r["grade"] for r in rows)
print("档位(全):", dict(gd))
print("档位(主批):", dict(collections.Counter(r["grade"] for r in main)))
print("Top10:")
for t in top:
    print("  ", t["id"], t["value"], t["grade"], t["l1"], t["title_zh"][:40])

aud = json.load(open("data/audit_1218_days.json", encoding="utf-8"))
slots = sum((v["new"][ANN] or {}).get("declared") or 0 for v in aud.values())
uniq = len(newday)
print("公告槽位", slots, "唯一", uniq)

gates = {
    "date": DAY, "announce_day": ANN, "pull_day": DAY,
    "batch_counts": dict(gd),
    "batch_counts_main": dict(collections.Counter(r["grade"] for r in main)),
    "batch_counts_backfill": dict(collections.Counter(r["grade"] for r in bfr)),
    "gate1": g1,
    "gate2": {"top10_l1": dict(cov), "n_l1": len(cov), "cap": CAP, "pass": gate2_pass,
              "threshold": "Top10 覆盖 ≥4 个 L1 且任一 L1 ≤4 篇",
              "pure_l1": pure, "rescreen_ops": rescreen,
              "all_batch_l1": dict(collections.Counter(r["l1"] for r in main))},
    "gate3": {"today_max": today_max, "base": base, "top10_mean": base, "margin": margin,
              "heavy_day_raw": heavy_raw, "blockbuster": blockbuster, "s_awarded": bool(blockbuster),
              "window_lo": LO, "window_hi": TODAY.isoformat(), "window_n": len(win),
              "in_window": len(win), "top10_lib": [[r["id"], r["value"], r.get("date")] for r in lib_top],
              "window_excludes_today": True, "window_excludes_this_run_batches": True,
              "this_run_batches_excluded": THIS_RUN},
    "top10": [t["id"] for t in top],
    "backfill_batch": BF_BATCH,
    "backfill_top": [[r["id"], r["value"], r["grade"]] for r in bfr[:10]],
    "residual": {"scanned": res["n_scanned"], "flagged": res["n_flagged"], "verdicts": res.get("n_verdicts"),
                 "rate": res["rate"], "adopted": len(res_ids), "by_track": res["by_track"]},
    "audit": {"announce_slots": slots, "announce_unique": uniq,
              "note": "12-17 组 614 槽位 / 501 唯一（7/7 declared=got）；12-18 组 02:30 尚未释放；12-16 组复采核验 0 漏网（537 篇全落上批处置集合）"},
}
json.dump(gates, open("data/gates_1218.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved data/scored_1218.json / data/gates_1218.json")
