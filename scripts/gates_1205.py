# -*- coding: utf-8 -*-
"""gates_1204.py — 覆盖度三关 + 档位定稿（2026-12-04 公告批次，拉取日 2026-12-05）。

门① 同质：本批每篇 vs 库内（追加前）标题+问题+方法 token Jaccard，取最大值；阈值 0.62。
门② 方向：Top10 赛道覆盖数 ≥5（不足则从 B 级池回补冷门赛道）。
门③ 天花板：today_max vs 库内近 30 天 Top10 均分（半开窗口 [today-30, today)、按 batch 剔除本次两批）；
       blockbuster = 机械 heavy_day **且** margin ≥ 0.05（险过不授 S）。
"""
import io, json, os, re, datetime, collections, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade_caliber import assign_grade

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
TODAY = datetime.date(2026, 12, 5)
LO = (TODAY - datetime.timedelta(days=30)).isoformat()
MMDD = "1205"
DAY = "2026-12-05"
ANN = "2026-12-04"

rows = json.load(open(f"data/scored_{MMDD}.json", encoding="utf-8"))
reg = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
THIS_RUN = sorted({r["batch"] for r in rows})
print("本次运行批次:", THIS_RUN)

# ---------- 门① ----------
STOP = set("the a an of and for with on in to via from by is are we our this that using based "
           "approach method paper propose proposed results show shows can be as at it its than "
           "which while such not no more most new".split())


def toks(s):
    return {w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(w) > 2 and w not in STOP}


reg_pool = [r for r in reg if str(r.get("batch") or "") not in THIS_RUN]
reg_toks = [(r["id"], toks(r.get("title", "") + " " + r.get("title_zh", ""))) for r in reg_pool]

pairs = []
for r in rows:
    a = toks(r["title"] + " " + r["problem"] + " " + r["method"])
    best, bid = 0.0, ""
    for rid, rt in reg_toks:
        if not rt:
            continue
        j = len(a & rt) / len(a | rt) if (a | rt) else 0.0
        if j > best:
            best, bid = j, rid
    pairs.append((round(best, 3), r["id"], bid))
pairs.sort(reverse=True)
gate1_max = pairs[0]
print("门① top5:", pairs[:5])
gate1_pass = gate1_max[0] < 0.62

# ---------- 门② ----------
main = [r for r in rows if not r["batch"].startswith("backfill")]
main.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
TOPN = 10
top = main[:TOPN]
pure_tracks = dict(collections.Counter(r["track"] for r in top))
rescreen = []
for _ in range(3):
    if len({r["track"] for r in top}) >= 5:
        break
    over = collections.Counter(r["track"] for r in top).most_common(1)[0][0]
    cand = [r for r in top if r["track"] == over]
    drop = min(cand, key=lambda r: (r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
    have = {r["track"] for r in top}
    pool = [r for r in main if r not in top and r["track"] not in have]
    if not pool:
        break
    best_val = max(r["value"] for r in pool)
    tie = sorted([r for r in pool if r["value"] == best_val],
                 key=lambda r: (-r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
    add = tie[0]
    top = [r for r in top if r is not drop] + [add]
    top.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
    rescreen.append({"drop": drop["id"], "drop_track": drop["track"], "drop_value": drop["value"],
                     "add": add["id"], "add_track": add["track"], "add_value": add["value"]})
cov = collections.Counter(r["track"] for r in top)
gate2_pass = len(cov) >= 5
print("门② 纯值赛道:", pure_tracks, "→ 定稿:", dict(cov), "覆盖", len(cov))
print("门② 回补:", rescreen)
print("全批赛道:", dict(collections.Counter(r["track"] for r in rows)))

# ---------- 门③ ----------
win = [r for r in reg if LO <= r.get("date", "") < TODAY.isoformat()
       and str(r.get("batch") or "") not in THIS_RUN]
lib_top = sorted(win, key=lambda r: (-r.get("value", 0), r["id"]))[:10]
base = round(sum(r["value"] for r in lib_top) / len(lib_top), 4) if lib_top else 0.0
today_max = max(r["value"] for r in main)
margin = round(today_max - base, 4)
heavy_raw = today_max >= base
blockbuster = bool(heavy_raw and margin >= 0.05)
print(f"门③ window=[{LO}, {TODAY}) 入窗 {len(win)} 条")
print(f"门③ today_max={today_max} base={base} margin={margin} heavy_raw={heavy_raw} blockbuster={blockbuster}")
print("门③ 库内 Top10:", [(r["id"], r["value"], r.get("date")) for r in lib_top])

# ---------- 档位 ----------
for r in rows:
    r["grade"] = assign_grade(r["value"], r["batch"], blockbuster)
    r["in_top10"] = r["id"] in {t["id"] for t in top}
json.dump(rows, open(f"data/scored_{MMDD}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

grades = collections.Counter(r["grade"] for r in rows)
grades_main = collections.Counter(r["grade"] for r in main)
print("档位 全批:", dict(grades), "| 主批:", dict(grades_main))
print("Top10:", [(t["id"], t["value"], t["track"]) for t in top])

aud = json.load(open(f"data/audit_{MMDD}_days.json", encoding="utf-8"))
slots = sum(v["new"][ANN]["declared"] or 0 for v in aud.values())
uniq = len(json.load(open(f"data/newday_{MMDD}.json", encoding="utf-8")))
gates = {
    "date": DAY,
    "announce_day": ANN,
    "pull_day": DAY,
    "batch_counts": dict(grades),
    "main_counts": dict(grades_main),
    "gate1": {"max_jaccard": gate1_max[0], "pair": [gate1_max[1], gate1_max[2]],
              "threshold": 0.62, "pass": gate1_pass,
              "top5": [{"j": p[0], "id": p[1], "vs": p[2]} for p in pairs[:5]]},
    "gate2": {"top10_tracks": dict(cov), "n_tracks": len(cov), "pass": gate2_pass,
              "pure_tracks": pure_tracks, "rescreen_ops": rescreen,
              "all_batch_tracks": dict(collections.Counter(r["track"] for r in rows))},
    "gate3": {"today_max": today_max, "base": base, "top10_mean": base, "margin": margin,
              "heavy_day_raw": heavy_raw, "blockbuster": blockbuster,
              "s_awarded": bool(blockbuster), "window_lo": LO, "window_hi": TODAY.isoformat(),
              "window_n": len(win), "in_window": len(win),
              "lib_top10": [[r["id"], r["value"], r.get("date")] for r in lib_top],
              "top10_lib": [{"id": r["id"], "value": r["value"], "date": r.get("date")} for r in lib_top],
              "window_excludes_today": True, "window_excludes_this_run_batches": True,
              "this_run_batches_excluded": THIS_RUN},
    "top10": [t["id"] for t in top],
    "audit": {"announce_slots": slots, "announce_unique": uniq},
}
json.dump(gates, open(f"data/gates_{MMDD}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved data/gates_%s.json" % MMDD)
