# -*- coding: utf-8 -*-
"""合并 4 组子代理评分/摘要 → data/scores_1217.json、data/notes_digest_1217.json。"""
import io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

idx = json.load(io.open("data/excerpt_1217/index.json", encoding="utf-8"))
scores, digests = {}, {}
for g, ids in idx.items():
    s = json.load(io.open("data/scores_g%s_1217.json" % g[1:], encoding="utf-8"))
    d = json.load(io.open("data/notes_digest_g%s_1217.json" % g[1:], encoding="utf-8"))
    assert set(s) == set(ids), (g, set(s) ^ set(ids))
    assert set(d) == set(ids), (g, set(d) ^ set(ids))
    for i in ids:
        sc = s[i]
        assert set(sc["scores"]) == {"IMP", "NOV", "TEC", "EXP", "PER", "TRL", "REP"}, (i, sc["scores"])
        for k, v in sc["scores"].items():
            assert isinstance(v, int) and 1 <= v <= 7, (i, k, v)
        scores[i] = {"zh": sc["zh"], "gist": sc["gist"], "scores": sc["scores"]}
        dig = dict(d[i])
        for k in ("zh", "slug", "one", "problem", "method", "results", "contrib", "limits",
                  "relation", "repro", "action", "tags"):
            assert k in dig, (i, k)
        # 归一化 list 字段为字符串列表
        for k in ("results", "contrib", "tags"):
            v = dig[k]
            if isinstance(v, str):
                dig[k] = [x.strip("- ").strip() for x in v.split("\n") if x.strip()]
            dig[k] = [str(x) for x in dig[k]]
        dig["zh"] = sc["zh"]
        digests[i] = dig
assert set(scores) == set(digests) == {i for ids in idx.values() for i in ids}, "总集合不一致"
json.dump(scores, io.open("data/scores_1217.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(digests, io.open("data/notes_digest_1217.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("merged scores", len(scores), "digest", len(digests))
W = {"IMP": .20, "NOV": .20, "TEC": .15, "EXP": .15, "PER": .15, "TRL": .08, "REP": .07}
rank = sorted(scores.items(), key=lambda kv: -sum(W[k] * kv[1]["scores"][k] for k in W))
for i, v in rank:
    val = sum(W[k] * v["scores"][k] for k in W)
    print("%.2f %s %s" % (val, i, v["zh"][:44]))
