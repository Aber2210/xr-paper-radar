# -*- coding: utf-8 -*-
"""2026-12-02 定稿评分：合并 9 组 digest（主批 61 + 残差采纳 18 + backfill 5 = 84）。

权重 IMP .20 / NOV .20 / TEC .15 / EXP .15 / PER .15 / TRL .08 / REP .07。
校准纪律：库内 4.50+（riMESA 4.50 / Open-HumanScale 4.57 / Map2SLAM 4.57 / MoGe-4D 4.57）为能力级锚点；
本批先看子代理初评分布，再由主会话对证据强度与档位不匹配处做上下调（见 OVERRIDE）。
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade_caliber import assign_grade  # noqa: E402

W = {"IMP": .20, "NOV": .20, "TEC": .15, "EXP": .15, "PER": .15, "TRL": .08, "REP": .07}
MMDD, DAY = "1202", "2026-12-02"
ANN = "2026-12-01"

# 主会话校准（相对子代理初评）——每条都有全文事实依据
# 纪律：TRL≥4 须有「公开代码/工件」或「真机部署验证」证据；本批 8 篇 TRL≥4 中 4 篇两无，统一回落到 3。
OVERRIDE = {
    # SHrank：全文无 github / 无 artifact 声明，主实验仅 Mip-NeRF 360 + Deep Blending 两套 → TRL 5→3、EXP 5→4
    "2611.38391": {"TRL": 3, "EXP": 4},
    # FLINCH：表情库未公开，无代码 → TRL 4→3
    "2611.38189": {"TRL": 3},
    # Persistence Floors：诊断性分析（「复制末帧已能得多少分」），非可用系统 → TRL 4→3
    "2611.39709": {"TRL": 3},
    # Adversarial Procedural Modeling：仅「code available for revision」（审稿期代码），非公开工件 → TRL 4→3
    "2611.40922": {"TRL": 3},
    # GauBlend：无代码 / 无部署证据 → TRL 4→3
    "2611.38753": {"TRL": 3},
}

dig = {}
for f in sorted(glob.glob("data/digest_%s_g*.json" % MMDD)):
    for r in json.load(open(f, encoding="utf-8")):
        if r["id"] in dig:
            raise SystemExit("DUP " + r["id"])
        dig[r["id"]] = r
print("digest", len(dig))

main = json.load(open("data/xr_final_%s.json" % MMDD, encoding="utf-8"))
old = json.load(open("data/backfill_pool_%s.json" % MMDD, encoding="utf-8"))
adopt = json.load(open("data/adopt_%s.json" % MMDD, encoding="utf-8"))
nonxr = json.load(open("data/nonxr_%s.json" % MMDD, encoding="utf-8"))
newday = json.load(open("data/newday_%s.json" % MMDD, encoding="utf-8"))
man = json.load(open("data/fulltext/_manifest.json", encoding="utf-8"))

allids = list(main) + list(adopt) + list(old)
missing = [i for i in allids if i not in dig]
if missing:
    raise SystemExit("digest 缺: %s" % missing)

rows = []
for i in allids:
    g = dig[i]
    s = dict(g["scores"])
    s.update(OVERRIDE.get(i, {}))
    if i in main:
        rec, track, batch = main[i], main[i]["track"], DAY
        recall = rec.get("recall") or "KW"
    elif i in adopt:
        rec, track, batch = nonxr.get(i, {}), adopt[i], DAY
        recall = "RESIDUAL_ADOPT"
    else:
        rec, track, batch = old[i], old[i]["track"], "backfill-%s" % MMDD
        recall = "replace"
    if not isinstance(track, str) or not track:
        raise SystemExit("track 非法: %s -> %r" % (i, track))
    ev = man.get(i, {})
    nd = newday.get(i) or []
    rows.append({
        "id": i,
        "title": g["title"],
        "title_zh": g["title_zh"],
        "track": track,
        "batch": batch,
        "announce": ("replace" if i in old else rec.get("announce", "new")),
        "recall": recall,
        "published": rec.get("published_rss") or (nd[2] if len(nd) > 2 else ""),
        "cat": rec.get("cat") or (nd[0] if nd else ""),
        "venue": g.get("venue", "arXiv preprint"),
        "code": g.get("code", "未提供"),
        "problem": g["problem"],
        "method": g["method"],
        "key_numbers": g["key_numbers"],
        "novelty": g["novelty"],
        "limitations": g["limitations"],
        "concl": g["concl"],
        "value": round(sum(W[k] * s[k] for k in W), 2),
        "scores": s,
        "evidence": ev.get("evidence", ""),
        "level": ev.get("level", ""),
        "chars": ev.get("chars", 0),
    })

# 分数分布自查
rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
print("value 分布 top15:", [(r["id"], r["value"]) for r in rows[:15]])
print("value 分布 bottom5:", [(r["id"], r["value"]) for r in rows[-5:]])
import collections
print("批次分布:", dict(collections.Counter(r["batch"] for r in rows)))
print("赛道分布:", dict(collections.Counter(r["track"] for r in rows)))
for k in W:
    v = [r["scores"][k] for r in rows]
    print("  %s 均值 %.2f 最大 %d 计5 %d" % (k, sum(v) / len(v), max(v), sum(1 for x in v if x == 5)))
json.dump(rows, open("data/scored_%s.json" % MMDD, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("scored", len(rows), "-> data/scored_%s.json" % MMDD)
