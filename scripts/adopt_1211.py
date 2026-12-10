# -*- coding: utf-8 -*-
"""2026-12-11 残差采纳 + 候选池合并。

主池 48（data/xr_pool_1211_keep.json）+ 残差采纳 12（data/residual_1211.json flagged）→ cand_1211.json
红线：采纳者仍须走「全文抓取 → 评分 → 产物」，不得直接写 registry。
"""
import io, json, os, re
from collections import Counter

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    nonxr = json.load(io.open("data/nonxr_1211.json", encoding="utf-8"))
    keep = json.load(io.open("data/xr_pool_1211_keep.json", encoding="utf-8"))
    res = json.load(io.open("data/residual_1211.json", encoding="utf-8"))
    flagged = {f["id"]: f for f in res["flagged"]}

    adopt = {}
    for p, f in flagged.items():
        if p not in nonxr:
            raise SystemExit("missing in nonxr: " + p)
        r = dict(nonxr[p])
        r["track"] = f["track"]
        r["recall"] = "RESIDUAL"
        r["source"] = "RESIDUAL"
        r["residual_why"] = f.get("why", "")
        adopt[p] = r
    io.open("data/residual_adopt_1211.json", "w", encoding="utf-8").write(
        json.dumps(adopt, ensure_ascii=False, indent=1))

    cand = {}
    for p, v in keep.items():
        v = dict(v)
        rec = v.get("recall", "")
        v["source"] = ("KW_COOCC" if rec.startswith("KW_COOCC") else
                       "COOCC_RECOVERED" if rec.startswith("COOCC_RECOVERED") else
                       "KW" if rec.startswith("KW") else "TITLE_EXTRA")
        cand[p] = v
    for p, v in adopt.items():
        cand[p] = v
    io.open("data/cand_1211.json", "w", encoding="utf-8").write(
        json.dumps(cand, ensure_ascii=False, indent=1))

    ids = sorted(cand)
    bad = [i for i in ids if not re.fullmatch(r"\d{4}\.\d{4,5}", i)]
    if bad:
        raise SystemExit("bad ids: %s" % bad)
    io.open("data/_ids_1211_clean.txt", "w", encoding="utf-8").write(",".join(ids))

    print("keep", len(keep), "adopt", len(adopt), "cand", len(cand))
    print("tracks:", Counter(v["track"] for v in cand.values()).most_common())
    print("announce:", Counter(v["announce"] for v in cand.values()).most_common())
    print("source:", Counter(v["source"] for v in cand.values()).most_common())
    print("ids:", len(ids))


if __name__ == "__main__":
    main()
