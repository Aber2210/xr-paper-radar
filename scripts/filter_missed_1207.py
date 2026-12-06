# -*- coding: utf-8 -*-
"""复核 12-04 公告组未入馆 540 篇：摘要级 XR 命中是否全部已被上批（12-05）显式处置。

判定：命中集合 ⊆ (nonxr_1205 ∪ xr_pool_1205 ∪ xr_final_1205 ∪ backfill_pool_1205
                  ∪ scored_1205 ∪ old_replace_1205 ∪ rejected_1205 ∪ registry)
     → 该公告组 0 漏网；否则列入漏网候选（data/missed_xr_1207.json）。

摘要来源：12-04（覆盖 12-04 组部分）、12-05（上一批 RSS 全量，覆盖 12-04 组 608/608）两份。
今日（12-07）RSS 七分类全空源（WROTE=0 OK_CATS=7/7），不可作为摘要来源。
"""

import json, re, sys
sys.path.insert(0, "scripts")
from fetch_rss import kw_match

EXTRA = ["virtual reality", "augmented reality", "mixed reality", "spatial", "immersive",
         "head mounted", "goggles", "stereo", "3d reconstruction", "novel view",
         "view synthesis", "point cloud", "mesh", "6-dof", "pose estimation",
         "hand", "gaze", "user study", "presence", "teleoperation", "sim-to-real",
         "gaussian", "radiance field", "depth", "visual odometry", "tracking"]

rss = {}
for f in ("data/raw/2026-12-04_all.jsonl", "data/raw/2026-12-05_all.jsonl"):
    n0 = len(rss)
    for l in open(f, encoding="utf-8"):
        if l.strip():
            r = json.loads(l)
            rss.setdefault(r["base_id"], r)
    print("  RSS %s: +%d" % (f, len(rss) - n0))

missed = json.load(open("data/missed_prev_1207.json", encoding="utf-8"))


def ids_of(obj):
    if isinstance(obj, dict):
        return set(obj.keys())
    return {r["id"] if isinstance(r, dict) else r for r in obj}


handled = set()
for f in ("data/nonxr_1205.json", "data/xr_pool_1205.json", "data/xr_final_1205.json",
          "data/backfill_pool_1205.json", "data/scored_1205.json", "data/old_replace_1205.json",
          "data/rejected_1205.json"):
    try:
        handled |= ids_of(json.load(open(f, encoding="utf-8")))
    except FileNotFoundError:
        print("  (missing)", f)

# registry 全集（base_id）也要并入处置集合：已入馆即已处置
reg = set()
for l in open("papers/library/registry.jsonl", encoding="utf-8"):
    if l.strip():
        d = json.loads(l)
        m = re.search(r"(\d{4}\.\d{4,5})", d["id"])
        if m:
            reg.add(m.group(1))
handled |= reg

unknown = [p for p in missed if p not in rss]
print("prev 组未入馆 %d 篇，其中 %d 篇无 RSS 摘要（无法判定）" % (len(missed), len(unknown)))
if unknown:
    print("  无摘要样例:", unknown[:8])
hits, new_hits = {}, {}
for p in missed:
    r = rss.get(p)
    if not r:
        continue
    txt = r["title"] + " " + re.sub(r"^arXiv:\S+\s+Announce Type:\s*\w+\s*Abstract:\s*", "", r.get("abstract", ""))
    t = r["title"].lower()
    hit_kw = kw_match(txt)
    hit_ex = [w for w in EXTRA if w in t]
    if hit_kw or hit_ex:
        hits[p] = {"title": r["title"], "cat": r.get("primary_category"),
                   "kw": bool(hit_kw), "extra": hit_ex[:3], "handled": p in handled}
        if p not in handled:
            new_hits[p] = hits[p]

print("摘要/标题级 XR 命中 %d 篇；其中上批未处置（潜在漏网）%d 篇" % (len(hits), len(new_hits)))
for p, v in sorted(new_hits.items()):
    print("  MISS?", p, v["cat"], v["title"][:90], v["extra"])
json.dump(new_hits, open("data/missed_xr_1207.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved data/missed_xr_1207.json", len(new_hits))
print("摘要覆盖 %d/%d = %.4f" % (len(missed) - len(unknown), len(missed),
                              (len(missed) - len(unknown)) / len(missed) if missed else 0))
