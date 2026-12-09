# -*- coding: utf-8 -*-
"""2026-12-10 甄别：对 12-09（周三）公告组 597 篇唯一（listing 712 槽位）做摘要级 XR 过滤。

背景：12-09 运行已处理 12-08（周二）公告组（1,494 槽位 / 1,223 唯一 / 入馆 103，registry 1861）。
本次 listing 7/7 分类最新公告日 = 2026-12-09；12-10 组尚未释放（时刻未到，00:00 UTC = 08:00 北京）。

数据来源：data/raw/2026-12-10_all.jsonl（RSS 7 分类 --no-filter 全量 873 条：
new 403 / cross 194 / replace 276，published 全 2026-12-09）。
覆盖率校验：listing 597 篇 ⊂ RSS 集合（缺收 0）→ 摘要级过滤，免 API id_list。

本批新增（2026-12-09 记忆要求，连续三批残差指向同一语义缺口）：
  COOCC 规则 —— 「world model / 4d scene / articulated / revisit / 3d memory」等宽泛词
  必须与 3D/空间锚点同现才计入召回，避免把 LLM/RL 的世界模型整片拉进来。
  以 recall="KW_COOCC" 单独标注，便于评估精确率。

输出：
  data/xr_pool_1210.json       12-09 公告组 XR 命中（已剔库内既有 cross 再公告）
  data/old_replace_1210.json   replace 类旧稿 XR 命中（backfill 候选）
  data/nonxr_1210.json         本组非 XR 剔除清单（供残差复核）
  data/inreg_1210.json         组内已在库（cross 再公告）条目
"""
import json, re, sys
sys.path.insert(0, "scripts")
from fetch_rss import kw_match
from kw_extra import EXTRA

DAY = "2026-12-09"

BROAD = ["world model", "world models", "4d scene", "4d generation", "4d reconstruction",
         "articulated", "revisit", "revisiting", "3d memory", "spatial memory",
         "digital twin", "scene graph"]
ANCHOR = ["3d", "scene", "camera", "render", "reconstruct", "spatial", "point cloud",
          "geometry", "mesh", "depth", "gaussian", "nerf", "video", "view ",
          "immersive", "headset", "egocentric", "simulat", "embodied", "splat"]


def coocc(text):
    t = text.lower()
    hits = [b for b in BROAD if b in t]
    if not hits:
        return []
    if any(a in t for a in ANCHOR):
        return hits
    return []


def main():
    reg = {}
    for l in open("papers/library/registry.jsonl", encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            reg[d["id"].split(":")[-1].split("v")[0]] = d

    rss = [json.loads(l) for l in open("data/raw/2026-12-10_all.jsonl", encoding="utf-8") if l.strip()]
    byid = {r["base_id"]: r for r in rss}
    newday = json.load(open("data/newday_1210.json", encoding="utf-8"))
    newday = {p: v for p, v in newday.items() if v[2] == DAY}
    print(f"listing {DAY} 组 {len(newday)} 篇唯一", flush=True)

    def announce_type(r):
        m = re.search(r"Announce Type:\s*(\w+)", r.get("abstract", ""))
        return m.group(1) if m else "NA"

    def clean_abs(a):
        return re.sub(r"^arXiv:\S+\s+Announce Type:\s*\w+\s+Abstract:\s*", "", a).strip()

    pool = {p: byid[p] for p in newday if p in byid}
    print(f"有 RSS 摘要 {len(pool)}/{len(newday)}，覆盖率 {len(pool)/len(newday):.4f}", flush=True)
    miss = [p for p in newday if p not in byid]
    if miss:
        print("缺摘要:", miss[:20], flush=True)

    xr, nonxr, inreg = {}, {}, {}
    for p, r in pool.items():
        txt = r["title"] + " " + clean_abs(r["abstract"])
        rec = {
            "day": DAY,
            "cat": r["primary_category"],
            "title": r["title"],
            "abstract": clean_abs(r["abstract"]),
            "announce": announce_type(r),
            "published_rss": r["published"][:10],
            "in_registry": p in reg,
        }
        if p in reg:
            inreg[p] = rec
            continue
        if kw_match(txt):
            rec["recall"] = "KW"
            xr[p] = rec
        else:
            nonxr[p] = rec

    extra_hits = []
    for p, rec in list(nonxr.items()):
        t = rec["title"].lower()
        hits = [w for w in EXTRA if w in t]
        if hits:
            rec["recall"] = "TITLE_EXTRA:" + ",".join(hits[:4])
            xr[p] = rec
            extra_hits.append((p, rec["title"][:70], hits[:3]))
            del nonxr[p]

    coocc_hits = []
    for p, rec in list(nonxr.items()):
        txt = rec["title"] + " " + rec["abstract"]
        hits = coocc(txt)
        if hits:
            rec["recall"] = "KW_COOCC:" + ",".join(hits[:4])
            xr[p] = rec
            coocc_hits.append((p, rec["title"][:74], hits[:3]))
            del nonxr[p]

    nkw = sum(1 for v in xr.values() if v.get("recall") == "KW")
    print(f"\n## 库内既有（cross 再公告，已剔除）{len(inreg)} 篇")
    for p, v in sorted(inreg.items()):
        print(f"   = {p} [{v['cat']}] {v['announce']:7s} {v['title'][:70]}")
    print(f"\n## 摘要级 KW 命中 {nkw} 篇")
    print(f"## 标题级扩展词补扫新增 {len(extra_hits)} 篇（不计入 RSS 漏网统计）")
    for p, t, h in extra_hits:
        print(f"   + {p} {t} [{h}]")
    print(f"## COOCC 共现规则新增 {len(coocc_hits)} 篇（本批新规则）")
    for p, t, h in coocc_hits:
        print(f"   * {p} {t} [{h}]")

    print(f"\n## {DAY} 公告组 XR 池合计 {len(xr)} 篇 / 非 XR {len(nonxr)} 篇 / 库内 {len(inreg)} 篇")
    for p, v in sorted(xr.items(), key=lambda kv: kv[1]["cat"]):
        print(f"  {p} [{v['cat']}] {v['announce']:7s} {v['recall']:18s} {v['title'][:78]}")

    old = {}
    n_replace = 0
    for r in rss:
        if announce_type(r) != "replace":
            continue
        n_replace += 1
        p = r["base_id"]
        if p in reg:
            continue
        txt = r["title"] + " " + clean_abs(r["abstract"])
        if kw_match(txt) or any(w in r["title"].lower() for w in EXTRA):
            old[p] = {
                "cat": r["primary_category"], "title": r["title"],
                "abstract": clean_abs(r["abstract"]), "announce": "replace",
                "published_rss": r["published"][:10], "in_registry": False,
            }
    print(f"\n## replace 旧稿 {n_replace} 篇（未入馆）→ XR 命中 {len(old)} 篇（backfill 候选）")
    for p, v in sorted(old.items()):
        print(f"  {p} [{v['cat']}] {v['title'][:82]}")

    json.dump(xr, open("data/xr_pool_1210.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(old, open("data/old_replace_1210.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(nonxr, open("data/nonxr_1210.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(inreg, open("data/inreg_1210.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\nsaved xr_pool", len(xr), "| old_replace", len(old), "| nonxr", len(nonxr), "| inreg", len(inreg))


if __name__ == "__main__":
    main()
