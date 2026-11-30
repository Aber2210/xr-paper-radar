"""2026-12-01 甄别：对 11-30 合并公告组 896 篇（listing 全集）与 replace 旧稿做摘要级 XR 过滤。

背景：11-27 周五公告组连续 3 日未释放（11-28/29/30 均为状态日）；本次 listing 显示
11-27/28/29 三个日组 declared=None，全部积压并入 **2026-11-30（周一）公告组**
（1,080 槽位 / 896 篇唯一，CV 410 / GR 17 / HC 31 / MM 8 / RO 177 / AI 410 / IV 27）。
故公告日 = 2026-11-30 ≠ 拉取日 2026-12-01。

数据来源：data/raw/2026-12-01_all.jsonl（RSS 7 分类 --no-filter 全量 1,348 条，含完整摘要）
覆盖率校验：listing 896 篇 ⊂ RSS 集合（缺收/缺摘要须为 0）→ 摘要级过滤，免 API id_list。

输出：
  data/xr_pool_1201.json       11-30 公告组 XR 命中
  data/old_replace_1201.json   replace 类旧稿 XR 命中（backfill 候选）
  data/nonxr_1201.json         本组非 XR 剔除清单（供下批复核 / 残差复核）
"""
import json, re, sys
sys.path.insert(0, "scripts")
from fetch_rss import kw_match
from kw_extra import EXTRA

DAY = "2026-11-30"


def main():
    reg = {}
    for l in open("papers/library/registry.jsonl", encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            reg[d["id"].split(":")[-1].split("v")[0]] = d

    rss = [json.loads(l) for l in open("data/raw/2026-12-01_all.jsonl", encoding="utf-8") if l.strip()]
    byid = {r["base_id"]: r for r in rss}
    newday = json.load(open("data/newday_1201.json", encoding="utf-8"))
    newday = {p: v for p, v in newday.items() if v[2] == DAY}
    print(f"listing {DAY} 组（合并 11-27..11-30 积压）{len(newday)} 篇唯一", flush=True)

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

    xr, nonxr = {}, {}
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

    nkw = sum(1 for v in xr.values() if v.get("recall") == "KW")
    print(f"\n## 摘要级 KW 命中 {nkw} 篇")
    print(f"## 标题级扩展词补扫新增 {len(extra_hits)} 篇（不计入 RSS 漏网统计）")
    for p, t, h in extra_hits:
        print(f"   + {p} {t} [{h}]")

    print(f"\n## {DAY} 公告组 XR 池合计 {len(xr)} 篇 / 非 XR {len(nonxr)} 篇")
    for p, v in sorted(xr.items(), key=lambda kv: kv[1]["cat"]):
        print(f"  {p} [{v['cat']}] {v['announce']:7s} pub={v['published_rss']} {v['title'][:82]}")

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
    print(f"\n## replace 旧稿未入馆 {n_replace} 篇 → XR 命中 {len(old)} 篇（backfill 候选）")
    for p, v in sorted(old.items()):
        print(f"  {p} [{v['cat']}] {v['title'][:82]}")

    json.dump(xr, open("data/xr_pool_1201.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(old, open("data/old_replace_1201.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(nonxr, open("data/nonxr_1201.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\nsaved data/xr_pool_1201.json", len(xr), "| old_replace", len(old), "| nonxr", len(nonxr))


if __name__ == "__main__":
    main()
