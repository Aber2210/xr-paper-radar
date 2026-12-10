# -*- coding: utf-8 -*-
"""合并 4 组评分（data/scores_1211/g0*.json）→ data/scores_1211.json。

归一化：why 统一为字符串「IMP=4：…。NOV=…」（12-09 曾因 dict/str 混用导致拼接 TypeError）。
校验：id 集合 == cand_1211、7 维齐全、整数 1–5、track 合法、zh/gist 非空。
"""
import io, json, os, re
from collections import Counter

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TRACKS = {"渲染与显示", "重建与SLAM", "神经渲染", "交互与输入", "触觉与多模态", "化身与人体",
          "空间计算与UI", "感知与认知", "系统与平台", "内容生成", "世界模型与仿真", "评估与数据集"}
DIMS = ["IMP", "NOV", "TEC", "EXP", "PER", "TRL", "REP"]

cand = json.load(io.open("data/cand_1211.json", encoding="utf-8"))
S = {}
for g in range(4):
    p = "data/scores_1211/g%02d.json" % g
    d = json.load(io.open(p, encoding="utf-8"))
    print(p, len(d))
    for k, v in d.items():
        if k in S:
            raise SystemExit("dup " + k)
        S[k] = v

only_c = set(cand) - set(S)
only_s = set(S) - set(cand)
print("cand", len(cand), "scored", len(S), "cand-only", only_c, "score-only", only_s)
if only_c or only_s:
    raise SystemExit("id 集合不一致")

bad = []
for k, v in S.items():
    for d in DIMS:
        if not isinstance(v["scores"].get(d), int) or not 1 <= v["scores"][d] <= 5:
            bad.append((k, d, v["scores"].get(d)))
    if v.get("track") not in TRACKS:
        bad.append((k, "track", v.get("track")))
    if not v.get("zh") or not v.get("gist"):
        bad.append((k, "zh/gist", ""))
if bad:
    raise SystemExit("非法值: %s" % bad[:10])

out = {}
for k, v in S.items():
    why = v.get("why") or {}
    if isinstance(why, dict):
        s = "。".join("%s=%d：%s" % (d, v["scores"][d], str(why.get(d, "")).strip())
                     for d in DIMS if why.get(d))
        if why.get("track"):
            s += "。赛道调整：" + str(why["track"])
        why_s = s
    else:
        why_s = str(why)
    out[k] = {"zh": v["zh"], "track": v["track"], "gist": v["gist"],
              "scores": {d: v["scores"][d] for d in DIMS}, "why": why_s}

io.open("data/scores_1211.json", "w", encoding="utf-8").write(
    json.dumps(out, ensure_ascii=False, indent=1))
print("tracks:", Counter(v["track"] for v in out.values()).most_common())
print("dim means:", {d: round(sum(v["scores"][d] for v in out.values()) / len(out), 2) for d in DIMS})
