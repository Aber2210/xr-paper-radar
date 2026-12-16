"""2026-12-16 复采核验：上一公告组（12-15）未入馆条目是否全部在上批（12-16 批次）处置集合内。

判据（不成立即为漏网）：
  1) missed_prev_1216 的每个 id 必须出现在 newday_1212（12-14 批当日组全量 485 唯一）中；
  2) 该 id 必须落在 xr_pool_1215（XR 池）/ nonxr_1215（判非 XR）/ old_replace_1215（旧稿）三者之一；
  3) 用关键词对摘要再筛一遍，命中项若不在上批任何处置集合 → 记为疑似漏网，输出清单。
"""
import json, re, os

KW = ["virtual reality", "augmented reality", "mixed reality", "extended reality",
      "head-mounted", "head mounted", "wearable display", "3d gaussian", "gaussian splatting",
      "nerf", "slam", "spatial computing", "haptic", "telepresence", "avatar", "egocentric",
      "scene reconstruction", "near-eye", "light field", "xr ", " vr ", " ar ",
      "point cloud", "depth estimation", "6-dof", "six degrees of freedom", "view synthesis",
      "novel view", "volumetric", "immersive", "eye tracking", "gaze", "stereo", "hand pose",
      "digital twin", "world model", "3d reconstruction", "mesh reconstruction", "motion capture"]


def load(p, default=None):
    if not os.path.exists(p):
        return default
    return json.load(open(p, encoding="utf-8"))


missed = load("data/missed_prev_1217.json", {})
newday = load("data/newday_1216.json", [])
seen = set(newday) if isinstance(newday, list) else set(newday.keys())
xr = set(load("data/xr_pool_1216.json", {}).keys())
nonxr = set(load("data/nonxr_1216.json", {}).keys())
old = set(load("data/old_replace_1216.json", {}).keys())
cand = set(load("data/cand_1216.json", {}).keys())
reg = set()
for line in open("papers/library/registry.jsonl", encoding="utf-8"):
    if line.strip():
        d = json.loads(line)
        reg.add(d["id"].split(":")[-1].split("v")[0])

print("missed_prev_1216:", len(missed))
print("newday_1212(seen 12-11 group):", len(seen))
print("xr_pool/nonxr/old/cand:", len(xr), len(nonxr), len(old), len(cand))
print("union(xr,nonxr,old) =", len(xr | nonxr | old), " covers seen:", len((xr | nonxr | old) & seen))

m = set(missed)
print("missed & registry:", len(m & reg), "(应为 0)")
unseen = m - seen
print("missed NOT seen in 12-15 batch reference:", len(unseen), sorted(unseen)[:10])
disposed = xr | nonxr | old
undisposed = m - disposed
print("missed NOT in any disposition set:", len(undisposed), sorted(undisposed)[:10])

# 摘要来源：12-14 批 RSS 全量（published=12-11）
abs_map = {}
for fn in ["data/raw/2026-12-16.jsonl", "data/raw/2026-12-15.jsonl"]:
    if not os.path.exists(fn):
        continue
    for line in open(fn, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        i = d.get("id") or d.get("base_id")
        if not i:
            continue
        i = i.split(":")[-1].split("v")[0]
        a = (d.get("abstract") or d.get("summary") or "")
        if a and i in m and i not in abs_map:
            abs_map[i] = a
print("abstract coverage: %d/%d = %.4f" % (len(abs_map), len(m), len(abs_map) / max(1, len(m))))

hits = []
for i, a in abs_map.items():
    t = (missed[i][1] + " " + a).lower()
    if any(k in t for k in KW):
        hits.append(i)
print("KW hits among missed:", len(hits))
hit_unhandled = [i for i in hits if i not in disposed]
print("KW hits NOT in disposition set (疑似漏网):", len(hit_unhandled), sorted(hit_unhandled)[:20])

out = {
    "missed_prev": len(m),
    "seen_prev_file": len(seen),
    "not_seen": sorted(unseen),
    "not_disposed": sorted(undisposed),
    "abstract_coverage": round(len(abs_map) / max(1, len(m)), 4),
    "kw_hits": len(hits),
    "kw_hits_undisposed": sorted(hit_unhandled),
    "verdict": "0 漏网" if (not unseen and not undisposed and not hit_unhandled) else "CHECK",
}
json.dump(out, open("data/check_prev1216_1217.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("VERDICT:", out["verdict"])
print("WROTE data/check_prev1216_1217.json")
