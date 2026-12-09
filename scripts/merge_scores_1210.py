# -*- coding: utf-8 -*-
"""合并 6 组评分 → data/scores_1210.json，并按标准权重重算 value（主会话口径）。"""
import glob, io, json

S = {}
for p in sorted(glob.glob("data/scores_1210/g*.json")):
    d = json.load(io.open(p, encoding="utf-8"))
    S.update(d)
    print(p, len(d))
cand = json.load(io.open("data/cand_1210.json", encoding="utf-8"))
print("total", len(S), "cand", len(cand))
print("missing", [i for i in cand if i not in S], "extra", [i for i in S if i not in cand])
DIMS = ["IMP", "NOV", "TEC", "EXP", "PER", "TRL", "REP"]
bad = [i for i, s in S.items()
       if any(not isinstance(s["scores"][k], int) or not 1 <= s["scores"][k] <= 5 for k in DIMS)]
print("bad scores", bad)
tr = [(i, S[i]["track"], cand[i]["track"]) for i in S if S[i]["track"] != cand[i]["track"]]
print("track mismatch", tr)
json.dump(S, io.open("data/scores_1210.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

W = {"IMP": .20, "NOV": .20, "TEC": .15, "EXP": .15, "PER": .15, "TRL": .08, "REP": .07}
rows = [(i, round(sum(W[k] * s["scores"][k] for k in W), 2), s["track"]) for i, s in S.items()]
rows.sort(key=lambda x: -x[1])
for r in rows[:22]:
    print(r)
print("mean", round(sum(r[1] for r in rows) / len(rows), 3))
print(">=4.20", sum(1 for r in rows if r[1] >= 4.2),
      "3.6-4.2", sum(1 for r in rows if 3.6 <= r[1] < 4.2),
      "3.0-3.6", sum(1 for r in rows if 3.0 <= r[1] < 3.6),
      "<3.0", sum(1 for r in rows if r[1] < 3.0))
