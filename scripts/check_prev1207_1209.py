# -*- coding: utf-8 -*-
"""12-07 公告组 0 漏网复核（2026-12-09）。

口径：
- 权威组集合取上一批 `data/newday_1208.json` 中 day==2026-12-07 的 470 篇（上批 declared=got 采全）。
- 今日复采：5 分类来自 audit_listing_1209（missed_prev_1209.json），cs.CV/cs.AI 来自分页补采
  audit_prev1207_paged_1209.json —— 合并后与权威集合比对完整性。
- 未入馆者逐篇核对上一批的处置集合（xr_pool_1208 / nonxr_1208 / old_replace_1208 / inreg_1208 /
  residual_1208 flagged）：若全部已处置 → 0 漏网；出现「未处置」条目 → 记入 missed_xr_1209.json 报警。
"""
import io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY = "2026-12-07"


def ids_of(path, day=None):
    d = json.load(io.open(path, encoding="utf-8"))
    if day is None:
        return set(d)
    return {k for k, v in d.items() if (v[2] if isinstance(v, list) and len(v) > 2 else None) == day}


def main():
    reg = set()
    for l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
        if l.strip():
            reg.add(json.loads(l)["id"].split(":")[-1].split("v")[0])

    auth = ids_of("data/newday_1208.json", DAY)
    prev_missed = set(json.load(io.open("data/missed_prev_1209.json", encoding="utf-8")))
    paged = json.load(io.open("data/audit_prev1207_paged_1209.json", encoding="utf-8"))
    paged_ids = set()
    for c, v in paged.items():
        paged_ids |= set(v["entries"])
    recoll = prev_missed | paged_ids

    disp = {}
    for f in ("xr_pool_1208.json", "nonxr_1208.json", "old_replace_1208.json", "inreg_1208.json"):
        disp[f] = set(json.load(io.open("data/" + f, encoding="utf-8")))
    res = json.load(io.open("data/residual_1208.json", encoding="utf-8"))
    disp["residual_1208"] = {x["id"] for x in res["flagged"]}
    handled = set().union(*disp.values())

    unreg = auth - reg
    unhandled = sorted(unreg - handled)
    missing_in_recoll = sorted(auth - recoll)
    out = {
        "announce_day": DAY,
        "authoritative_group": len(auth),
        "recollected_today": len(recoll),
        "recoll_covers_auth": len(auth & recoll),
        "auth_not_recollected": missing_in_recoll,
        "registered_from_group": len(auth & reg),
        "unregistered": len(unreg),
        "unregistered_handled_last_batch": len(unreg & handled),
        "unregistered_unhandled": unhandled,
        "disposition_sizes": {k: len(v) for k, v in disp.items()},
    }
    json.dump(out, io.open("data/check_prev1207_1209.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    json.dump({i: ["unhandled", ""] for i in unhandled},
              io.open("data/missed_xr_1209.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, v in out.items():
        if not isinstance(v, list):
            print(f"{k}: {v}")
    print("auth_not_recollected:", len(missing_in_recoll), missing_in_recoll[:10])
    print("unhandled:", len(unhandled), unhandled[:10])


if __name__ == "__main__":
    main()
