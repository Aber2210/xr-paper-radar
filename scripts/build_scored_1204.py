# -*- coding: utf-8 -*-
"""2026-12-04 定稿评分：合并 8 组 digest（主批 45 + 残差采纳 10 + backfill 6 = 61）。

权重 IMP .20 / NOV .20 / TEC .15 / EXP .15 / PER .15 / TRL .08 / REP .07。
校准纪律：库内 4.50+（riMESA / Open-HumanScale / Map2SLAM / MoGe-4D）为能力级锚点；
本批先看子代理初评分布，再由主会话对证据强度与档位不匹配处做上下调（见 OVERRIDE）。
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

W = {"IMP": .20, "NOV": .20, "TEC": .15, "EXP": .15, "PER": .15, "TRL": .08, "REP": .07}
MMDD, DAY = "1204", "2026-12-04"
ANN = "2026-12-03"

# 主会话校准（相对子代理初评）——每条须有全文事实依据
OVERRIDE = {
    # Picture over Parallax（2612.03965）：子代理给 IMP=5。该文是「线索冲突诊断研究」，
    # 揭示前馈重建默认前端忽略视差、过度信任图像，属重要失效发现，但不解决领域瓶颈本身；
    # 对照库内 4.5+ 锚点（能力级基础模型），IMP 5→4，总分 4.20→4.00。
    "2612.03965": {"IMP": 4},
    # SimSure（2612.04156）：项目页仅「声明将发布」SimSure-100K 与转换工具，当前无可用代码/数据，
    # 按 12-02 批确立的 TRL 口径（无公开代码/无部署证据 → 回落 3）TRL 4→3，总分 4.30→4.22。
    "2612.04156": {"TRL": 3},
    # VIStream（2612.04142）：代码「将随项目页发布」，当前不可复现，TRL 4→3，总分 4.23→4.15。
    "2612.04142": {"TRL": 3},
}

dig = {}
for f in sorted(glob.glob("data/digest_%s_g*.json" % MMDD)) + ["data/digest_%s_bf.json" % MMDD]:
    for r in json.load(open(f, encoding="utf-8")):
        if r["id"] in dig:
            raise SystemExit("DUP " + r["id"])
        dig[r["id"]] = r
print("digest", len(dig))

main = json.load(open("data/xr_final_%s.json" % MMDD, encoding="utf-8"))
old = json.load(open("data/backfill_pool_%s.json" % MMDD, encoding="utf-8"))
adopt_list = json.load(open("data/adopt_%s.json" % MMDD, encoding="utf-8"))
residual = json.load(open("data/residual_%s.json" % MMDD, encoding="utf-8"))
adopt = {f["id"]: f["track"] for f in residual["flagged"] if f["id"] in set(adopt_list)}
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
        rec, batch = nonxr.get(i, {}), DAY
        av = adopt[i]
        track = av["track"] if isinstance(av, dict) else av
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

rows.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
print("value top15:", [(r["id"], r["value"]) for r in rows[:15]])
print("value bottom5:", [(r["id"], r["value"]) for r in rows[-5:]])
import collections
print("批次分布:", dict(collections.Counter(r["batch"] for r in rows)))
print("赛道分布:", dict(collections.Counter(r["track"] for r in rows)))
for k in W:
    v = [r["scores"][k] for r in rows]
    print("  %s 均值 %.2f 最大 %d 计5 %d 计4 %d" % (k, sum(v) / len(v), max(v),
                                              sum(1 for x in v if x == 5), sum(1 for x in v if x == 4)))
json.dump(rows, open("data/scored_%s.json" % MMDD, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("scored", len(rows), "-> data/scored_%s.json" % MMDD)
