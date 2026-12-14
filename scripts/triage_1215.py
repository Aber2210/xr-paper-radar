# -*- coding: utf-8 -*-
"""2026-12-15 甄别：对 12-14（周一）公告组 593 槽位 / 490 篇唯一做摘要级 XR 过滤（周末+周一合并组）。

背景：12-11 运行已处理 12-10（周四）公告组（667 槽位 / 542 唯一 / 入馆 60，registry 1988）。
本次 listing 7/7 分类最新公告日 = 2026-12-14（周末 12-12/12-13 skipDays 积压 + 周一合并释放）。

数据来源：data/raw/2026-12-15.jsonl（RSS 7 分类 --no-filter 全量 712 条：
new 338 / replace 222 / cross 152，published 全 2026-12-14）。
覆盖率校验：listing 490 篇 ⊂ RSS 集合（490/490=1.0000）→ 摘要级过滤，免 API id_list。

本批改动（12-11 记忆要求）：NEG_LLM 移出 agentic / reasoning（12-11 批误挡 3 篇根因）；12-10 批 COOCC 精确率仅 7/30
（23.3%），其中 23 篇为 LLM/RL 语境的 "world model" 误命中。新规则要求 broad 词命中
**必须**同时出现视觉/3D 锚点（VIS_ANCHOR），且**不得**出现语言模型/RL 策略语境词（NEG_LLM）；
被负向规则挡下的条目逐条打印，便于事后评估。

输出：
  data/xr_pool_1215.json       12-10 公告组 XR 命中（已剔库内既有 cross 再公告）
  data/old_replace_1215.json   replace 类旧稿 XR 命中（backfill 候选）
  data/nonxr_1215.json         本组非 XR 剔除清单（供残差复核）
  data/inreg_1215.json         组内已在库（cross 再公告）条目
  data/coocc_dropped_1215.json 被负向共现规则挡下的条目（含命中词与负向词）
"""
import json, re, sys
sys.path.insert(0, "scripts")
from fetch_rss import kw_match
from kw_extra import EXTRA

DAY = "2026-12-14"
RAW = "data/raw/2026-12-15.jsonl"

BROAD = ["world model", "world models", "4d scene", "4d generation", "4d reconstruction",
         "articulated", "revisit", "revisiting", "3d memory", "spatial memory",
         "digital twin", "scene graph"]
# 视觉/3D 锚点（12-11 收紧：剔掉 video/simulat/embodied/render 之外的泛词仍保留，
# 但必须至少命中一个，才承认 broad 词的 XR 相关性）
VIS_ANCHOR = ["3d", "scene", "camera", "render", "reconstruct", "point cloud", "geometry",
              "mesh", "depth", "gaussian", "nerf", "splat", "view synthesis", "photoreal",
              "lidar", "occupancy", "multi-view", "multiview", "nerf", "avatar", "headset",
              "egocentric", "sensor", "simulat", "embodied", "video"]
# 负向：语言模型 / 纯 RL 策略语境（12-10 批 23/30 误命中来源）
NEG_LLM = ["language model", "llm", "tokens", "token-level", "text-only", "question answering",
           "code generation", "theorem", "dialogue", "knowledge graph",
           "policy optimization", "reinforcement learning agent", "rl agent", "prompt",
           "chain-of-thought"]


def coocc(text):
    """返回 (命中 broad 词, 视觉锚点, 负向词)；负向词非空即判定不相关。"""
    t = text.lower()
    hits = [b for b in BROAD if b in t]
    if not hits:
        return [], [], []
    vis = [a for a in VIS_ANCHOR if a in t]
    neg = [n for n in NEG_LLM if n in t]
    return hits, vis, neg


def main():
    reg = {}
    for l in open("papers/library/registry.jsonl", encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            reg[d["id"].split(":")[-1].split("v")[0]] = d

    rss = [json.loads(l) for l in open(RAW, encoding="utf-8") if l.strip()]
    byid = {r["base_id"]: r for r in rss}
    newday = json.load(open("data/newday_1215.json", encoding="utf-8"))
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

    coocc_hits, coocc_drop = [], {}
    for p, rec in list(nonxr.items()):
        txt = rec["title"] + " " + rec["abstract"]
        hits, vis, neg = coocc(txt)
        if not hits:
            continue
        if not vis:
            coocc_drop[p] = {"title": rec["title"], "broad": hits[:4], "why": "无视觉/3D 锚点"}
            continue
        if neg:
            coocc_drop[p] = {"title": rec["title"], "broad": hits[:4], "neg": neg[:4],
                             "why": "LLM/RL 语境"}
            continue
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
    print(f"## COOCC 共现规则新增 {len(coocc_hits)} 篇（含负向过滤）")
    for p, t, h in coocc_hits:
        print(f"   * {p} {t} [{h}]")
    print(f"## COOCC 负向规则挡下 {len(coocc_drop)} 篇")
    for p, v in sorted(coocc_drop.items()):
        print(f"   - {p} {v['why']:12s} {v['title'][:64]} {v['broad']} {v.get('neg','')}")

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

    json.dump(xr, open("data/xr_pool_1215.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(old, open("data/old_replace_1215.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(nonxr, open("data/nonxr_1215.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(inreg, open("data/inreg_1215.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(coocc_drop, open("data/coocc_dropped_1215.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\nsaved xr_pool", len(xr), "| old_replace", len(old), "| nonxr", len(nonxr),
          "| inreg", len(inreg), "| coocc_dropped", len(coocc_drop))


if __name__ == "__main__":
    main()
