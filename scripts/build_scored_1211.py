# -*- coding: utf-8 -*-
"""2026-12-09 定稿评分：主池（关键词/标题扩展命中，人工剔除 121 篇非 XR）83 篇
+ 残差复核采纳 20 篇 = 103 篇。

权重 IMP .20 / NOV .20 / TEC .15 / EXP .15 / PER .15 / TRL .08 / REP .07。
评分依据：全文本（data/fulltext/*.txt，L0 56 篇 / L1 1 篇 / 见 manifest）证据卡 +
主会话逐篇核对关键数字。

同时产出覆盖度三关（门① 同质、门② 赛道、门③ 天花板/blockbuster）与档位。
"""
import collections
import datetime
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade_caliber import assign_grade

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)

W = {"IMP": .20, "NOV": .20, "TEC": .15, "EXP": .15, "PER": .15, "TRL": .08, "REP": .07}
MMDD, DAY, ANN = "1211", "2026-12-11", "2026-12-10"
TODAY = datetime.date(2026, 12, 11)
LO = (TODAY - datetime.timedelta(days=30)).isoformat()

S = json.load(open("data/scores_1211.json", encoding="utf-8"))
pool = json.load(open("data/cand_1211.json", encoding="utf-8"))
nonxr = json.load(open("data/nonxr_1211.json", encoding="utf-8"))
newday = json.load(open("data/newday_1211.json", encoding="utf-8"))
res = json.load(open("data/residual_1211.json", encoding="utf-8"))
man = json.load(open("data/fulltext/_manifest.json", encoding="utf-8"))
rss = {}
for l in io.open("data/raw/2026-12-11_all.jsonl", encoding="utf-8"):
    if l.strip():
        d = json.loads(l)
        rss[d["base_id"]] = d

res_ids = {i for i in S if (pool.get(i) or {}).get("source") == "RESIDUAL"}  # 仅采纳者（75 条 flagged 中入池 20）
reg_ids = set()          # 库内已有且属**更早批次**的 id（同批次已入馆不算重复，便于重跑幂等）
for l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if l.strip():
        d = json.loads(l)
        if str(d.get("batch") or "") != DAY:
            reg_ids.add(d["id"].split(":")[-1].split("v")[0])

dupe = [i for i in S if i in reg_ids]
if dupe:
    raise SystemExit("库内已有，不得重复入馆: %s" % dupe)
missing = [i for i in S if i not in man]
if missing:
    raise SystemExit("manifest 缺: %s" % missing)

rows = []
for i, s in S.items():
    rec = pool.get(i) or (nonxr.get(i) or {})
    nd = newday.get(i)
    rr = rss.get(i, {})
    batch = DAY
    rows.append({
        "id": i,
        "title": rec.get("title") or rr.get("title", ""),
        "title_zh": s["zh"],
        "track": s["track"],
        "batch": batch,
        "gist": s["gist"],
        "announce": rec.get("announce") or "new",
        "recall": ("RESIDUAL_ADOPT" if i in res_ids else (rec.get("recall") or "KW")),
        "published": rec.get("published_rss") or rr.get("published", "")[:10],
        "cat": rec.get("cat") or rr.get("primary_category", ""),
        "announce_day": (nd[2] if nd else ANN),
        "value": round(sum(W[k] * s["scores"][k] for k in W), 2),
        "scores": s["scores"],
        "evidence": man[i].get("evidence", ""),
        "level": man[i].get("level", ""),
        "chars": man[i].get("chars", 0),
    })

rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
print("papers", len(rows), "residual adopted", sum(1 for r in rows if r["recall"] == "RESIDUAL_ADOPT"))

# ---------- 门① 同质 ----------
STOP = set("the a an of and for with on in to via from by is are we our this that using based "
           "approach method paper propose proposed results show shows can be as at it its than "
           "which while such not no more most new".split())


def toks(s):
    return {w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(w) > 2 and w not in STOP}


reg = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
THIS_RUN = sorted({r["batch"] for r in rows})
reg_pool = [r for r in reg if str(r.get("batch") or "") not in THIS_RUN]
reg_toks = [(r["id"], toks(r.get("title", "") + " " + r.get("title_zh", ""))) for r in reg_pool]

pairs = []
for r in rows:
    a = toks(r["title"] + " " + r["gist"])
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
gate1_pass = gate1_max[0] < 0.62
print("门① top5:", pairs[:5], "pass", gate1_pass)

# ---------- 门② 赛道 ----------
top = rows[:10]
pure = dict(collections.Counter(r["track"] for r in top))
rescreen = []
while len({r["track"] for r in top}) < 5:
    over = collections.Counter(r["track"] for r in top).most_common(1)[0][0]
    cand = [r for r in top if r["track"] == over]
    drop = min(cand, key=lambda r: (r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
    have = {r["track"] for r in top}
    p = [r for r in rows if r not in top and r["track"] not in have]
    if not p:
        break
    best_val = max(r["value"] for r in p)
    add = sorted([r for r in p if r["value"] == best_val],
                 key=lambda r: (-r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))[0]
    top = [r for r in top if r is not drop] + [add]
    top.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
    rescreen.append({"drop": drop["id"], "add": add["id"]})
cov = collections.Counter(r["track"] for r in top)
gate2_pass = len(cov) >= 5
print("门② 纯值赛道:", pure, "→ 定稿:", dict(cov), "pass", gate2_pass, "回补", rescreen)

# ---------- 门③ 天花板 ----------
win = [r for r in reg if LO <= r.get("date", "") < TODAY.isoformat()
       and str(r.get("batch") or "") not in THIS_RUN]
lib_top = sorted(win, key=lambda r: (-r.get("value", 0), r["id"]))[:10]
base = round(sum(r["value"] for r in lib_top) / len(lib_top), 4) if lib_top else 0.0
today_max = max(r["value"] for r in rows)
margin = round(today_max - base, 4)
heavy_raw = today_max >= base
blockbuster = bool(heavy_raw and margin >= 0.05)
print(f"门③ window=[{LO}, {TODAY}) 入窗 {len(win)} 条")
print(f"门③ today_max={today_max} base={base} margin={margin} heavy_raw={heavy_raw} blockbuster={blockbuster}")
print("门③ 库内 Top10:", [(r["id"], r["value"], r.get("date")) for r in lib_top])

for r in rows:
    r["grade"] = assign_grade(r["value"], r["batch"], blockbuster)
    r["in_top10"] = r["id"] in {t["id"] for t in top}
    if r["value"] >= 4.20 and r["grade"] == "A":
        r["grade_note"] = "达 S 分数线（4.20）但门③ 未判重磅日，按校准口径记 A"

json.dump(rows, open("data/scored_1211.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
gd = collections.Counter(r["grade"] for r in rows)
print("档位:", dict(gd))
print("Top10:", [(t["id"], t["value"], t["track"], t["grade"]) for t in top])

aud = json.load(open("data/audit_1211_days.json", encoding="utf-8"))
slots = sum((v["new"][ANN] or {}).get("declared") or 0 for v in aud.values())
uniq = len({k for k, v in newday.items() if v[2] == ANN})

gates = {
    "date": DAY, "announce_day": ANN, "pull_day": DAY,
    "batch_counts": dict(gd),
    "gate1": {"max_jaccard": gate1_max[0], "pair": [gate1_max[1], gate1_max[2]], "threshold": 0.62,
              "pass": gate1_pass, "top5": [{"j": p[0], "id": p[1], "vs": p[2]} for p in pairs[:5]]},
    "gate2": {"top10_tracks": dict(cov), "n_tracks": len(cov), "pass": gate2_pass,
              "pure_tracks": pure, "rescreen_ops": rescreen,
              "all_batch_tracks": dict(collections.Counter(r["track"] for r in rows))},
    "gate3": {"today_max": today_max, "base": base, "top10_mean": base, "margin": margin,
              "heavy_day_raw": heavy_raw, "blockbuster": blockbuster, "s_awarded": bool(blockbuster),
              "window_lo": LO, "window_hi": TODAY.isoformat(), "window_n": len(win),
              "in_window": len(win), "top10_lib": [[r["id"], r["value"], r.get("date")] for r in lib_top],
              "window_excludes_today": True, "window_excludes_this_run_batches": True,
              "this_run_batches_excluded": THIS_RUN},
    "top10": [t["id"] for t in top],
    "residual": {"scanned": res["n_scanned"], "flagged": res["n_flagged"], "rate": res["rate"],
                 "adopted": len(res_ids), "by_track": res["by_track"]},
    "audit": {"announce_slots": slots, "announce_unique": uniq,
              "prev_group_unregistered": 1120,
              "prev_group_unregistered_note": "12-08 组 1,223 唯一中已入馆 103、未入馆 1,120，全部落入 12-09 批处置集合（xr_pool 204 / nonxr 1,019 / old_replace 66 / residual 75），unhandled=0 → 0 漏网"},
}
json.dump(gates, open("data/gates_1211.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved data/scored_1211.json / data/gates_1211.json")
