# -*- coding: utf-8 -*-
"""2026-12-01 定稿评分：合并 7 组 digest（主批 49 + 残差采纳 13 + backfill 5 = 67）。

权重 IMP .20 / NOV .20 / TEC .15 / EXP .15 / PER .15 / TRL .08 / REP .07。
校准纪律：库内 4.50+（riMESA 4.50 / Open-HumanScale 4.57 / Map2SLAM 4.57 / MoGe-4D 4.57）为能力级锚点；
本批无单篇达 4.50 的证据强度，主会话对 6 篇做上下调（见 OVERRIDE 注释）。
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grade_caliber import assign_grade  # noqa: E402

W = {"IMP": .20, "NOV": .20, "TEC": .15, "EXP": .15, "PER": .15, "TRL": .08, "REP": .07}
MMDD, DAY = "1201", "2026-12-01"
ANN = "2026-11-30"

# 主会话校准（相对子代理初评）——每条都有全文事实依据
OVERRIDE = {
    # 综述类（非新方法）：NOV 下调，REP 上调（覆盖面广）
    "2611.35962": {"NOV": 2, "TEC": 3},
    "2611.36381": {"NOV": 3, "IMP": 4},
    # 无量化指标的媒体艺术原型：EXP/PER 下调
    "2611.34997": {"EXP": 2, "PER": 2},
    "2611.35823": {"EXP": 2},
    # 纯基准/数据集：PER 通常不是其贡献维度，避免虚高
    "2611.37118": {"PER": 3},
    "2611.36206": {"PER": 3},
}

dig = {}
for f in sorted(glob.glob("data/digest_1201_g*.json")):
    for r in json.load(open(f, encoding="utf-8")):
        if r["id"] in dig:
            raise SystemExit("DUP " + r["id"])
        dig[r["id"]] = r
print("digest", len(dig))

main = json.load(open("data/xr_final_1201.json", encoding="utf-8"))
old = json.load(open("data/backfill_pool_1201.json", encoding="utf-8"))
res = json.load(open("data/residual_1201.json", encoding="utf-8"))
adopt = {x["id"]: x["track"] for x in res["flagged"]}
nonxr = json.load(open("data/nonxr_1201.json", encoding="utf-8"))
pub = json.load(open("data/published_1201.json", encoding="utf-8"))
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
    rows.append({
        "id": i,
        "title": g["title"],
        "title_zh": g["title_zh"],
        "track": track,
        "batch": batch,
        "announce": ("replace" if i in old else rec.get("announce", "new")),
        "recall": recall,
        "published": pub.get(i, {}).get("published", rec.get("published_rss", "")),
        "cat": rec.get("cat", pub.get(i, {}).get("cat", "")),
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
print("value 分布 top12:", [(r["id"], r["value"]) for r in rows[:12]])
print("value 分布 bottom5:", [(r["id"], r["value"]) for r in rows[-5:]])
json.dump(rows, open("data/scored_%s.json" % MMDD, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("scored", len(rows), "-> data/scored_%s.json" % MMDD)
