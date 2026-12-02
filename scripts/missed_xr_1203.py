# -*- coding: utf-8 -*-
"""2026-12-03 复核上一公告组（2026-12-01）是否漏网。

口径（2026-11-26 教训）：上一组「未入馆」篇数 = 上批 unique − 上批主批+backfill 入馆数，
核验集合必须并入 registry（库内既有 cross 再公告会被误报成漏网）。
摘要来源必须是「上一批的 RSS 文件」（data/raw/2026-12-02_all.jsonl，含 12-01 组），
今日 RSS 只含 12-02 组。
"""
import json
import os
import re
import sys

sys.path.insert(0, "scripts")
from fetch_rss import kw_match  # noqa: E402
from kw_extra import EXTRA  # noqa: E402

PREV = "2026-12-01"


def load_jsonl(p):
    out = []
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            if l.strip():
                out.append(json.loads(l))
    return out


def main():
    missed = json.load(open("data/missed_prev_1203.json", encoding="utf-8"))
    print("上一组未入馆:", len(missed), flush=True)

    rss = {}
    for f in ("data/raw/2026-12-02_all.jsonl", "data/raw/2026-12-01_all.jsonl"):
        for r in load_jsonl(f):
            rss.setdefault(r["base_id"], r)
    print("上一批 RSS 记录:", len(rss), flush=True)

    have_abs = [p for p in missed if p in rss and len(rss[p].get("abstract", "")) > 80]
    print("摘要覆盖: %d/%d = %.4f" % (len(have_abs), len(missed), len(have_abs) / max(1, len(missed))), flush=True)

    hits = {}
    for p in have_abs:
        r = rss[p]
        a = re.sub(r"^arXiv:\S+\s+Announce Type:\s*\w+\s+Abstract:\s*", "", r["abstract"])
        txt = r["title"] + " " + a
        ext = [w for w in EXTRA if w in r["title"].lower()]
        if kw_match(txt) or ext:
            hits[p] = {"title": r["title"], "cat": missed[p][0],
                       "why": "KW" if kw_match(txt) else "EXTRA:" + ",".join(ext[:3])}
    print("摘要/标题级 XR 命中:", len(hits), flush=True)

    # 上批处置集合（含 registry）
    handled = set()
    for f in ("data/xr_pool_1202.json", "data/rejected_1202.json",
              "data/backfill_pool_1202.json", "data/inreg_1202.json"):
        if os.path.exists(f):
            handled |= set(json.load(open(f, encoding="utf-8")).keys())
    for r in json.load(open("data/scored_1202.json", encoding="utf-8")):
        handled.add(r["id"])
    for r in load_jsonl("papers/library/registry.jsonl"):
        handled.add(r["id"].split(":")[-1].split("v")[0])
    print("上批处置集合:", len(handled), flush=True)

    leak = {p: v for p, v in hits.items() if p not in handled}
    print("未处置命中（疑似漏网）:", len(leak), flush=True)
    for p, v in sorted(leak.items()):
        print("  !", p, v["cat"], v["title"][:80], v["why"], flush=True)

    json.dump(leak, open("data/missed_xr_1203.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("saved data/missed_xr_1203.json | hits=%d leak=%d" % (len(hits), len(leak)), flush=True)


if __name__ == "__main__":
    main()
