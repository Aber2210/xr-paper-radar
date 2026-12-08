"""2026-12-09 补充对账：cs.CV / cs.AI 的 2026-12-07 组被 12-08 大组（540/551 条）挤出首页，
需按 skip 补采第 2/3 页才能完整复采 12-07 组（上批 58 篇来源），用于 0 漏网复核。

输出 data/audit_prev1207_paged_1209.json：
  {cat: {"declared": n, "got": n, "entries": {id: title}, "pages": [...]}}
"""
import json, re, time, sys
sys.path.insert(0, "scripts")
from audit_listing_1209 import get, parse_page, DAY_RE, CNT_RE

DAY = "2026-12-07"
CATS = ["cs.CV", "cs.AI"]
SHOW = 500


def main():
    reg = set()
    for l in open("papers/library/registry.jsonl", encoding="utf-8"):
        if l.strip():
            d = json.loads(l)
            reg.add(d["id"].split(":")[-1].split("v")[0])
    out = {}
    for c in CATS:
        got, decl, pages = {}, None, []
        for skip in (0, SHOW, SHOW * 2, SHOW * 3):
            html = get(f"https://arxiv.org/list/{c}/recent?skip={skip}&show={SHOW}")
            if not html:
                print(f"[{c}] skip={skip} FAILED", flush=True)
                break
            p = parse_page(html)
            days = {dd: len(e) for dd, _, e in p}
            hit = 0
            for dd, dec, e in p:
                if dd == DAY:
                    decl = decl or dec
                    for k, v in e.items():
                        if k not in got:
                            got[k] = v
                            hit += 1
            pages.append({"skip": skip, "days": days, "added": hit})
            print(f"[{c}] skip={skip} days={days} added={hit} total={len(got)} decl={decl}", flush=True)
            if decl and len(got) >= decl:
                break
            if any(dd < DAY for dd in days):
                break
            time.sleep(8)
        out[c] = {"declared": decl, "got": len(got), "entries": got, "pages": pages,
                  "unreg": [k for k in got if k not in reg]}
        print(f"[{c}] {DAY} declared={decl} got={len(got)} unreg={len(out[c]['unreg'])}", flush=True)
        time.sleep(8)
    json.dump(out, open("data/audit_prev1207_paged_1209.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    # 与昨日 listing 集合比对（data/newday_1208.json 中 day==2026-12-07）
    prev = json.load(open("data/newday_1208.json", encoding="utf-8"))
    prev_cv = {k for k, v in prev.items() if v[2] == DAY}
    now = set()
    for c, v in out.items():
        now |= set(v["entries"])
    print("yesterday 12-07 union:", len(prev_cv), "| today paged union(CV+AI):", len(now), flush=True)
    print("today_only:", len(now - prev_cv), "yesterday_only:", len(prev_cv - now), flush=True)
    json.dump({"yesterday_only": sorted(prev_cv - now), "today_only": sorted(now - prev_cv)},
              open("data/diff_1207_group_1209.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
