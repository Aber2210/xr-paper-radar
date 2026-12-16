# -*- coding: utf-8 -*-
"""2026-12-17 原子笔记落盘：49 篇非 C 级（C 级 6 篇仅入馆，不写笔记）。

主批 50 篇（batch=2026-12-17，其中 C 6 篇 → 写笔记 44 篇）+ backfill-1217 5 篇（全 A → 写 5 篇）= 49 篇。
backfill 笔记的 batch 字段写 backfill-1217、announce_type=replace，date 统一 2026-12-17。
"""
import io, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DAY, ANN = "2026-12-17", "2026-12-16"
rows = {r["id"]: r for r in json.load(io.open("data/scored_1217.json", encoding="utf-8"))}
DIG = json.load(io.open("data/notes_digest_1217.json", encoding="utf-8"))

assert len(rows) == 55, len(rows)
assert len(DIG) == 55, len(DIG)
keep = {i for i, r in rows.items() if r["grade"] != "C"}
assert len(keep) == 49, len(keep)
assert keep <= set(DIG), "digest 缺待写清单: %s" % (keep - set(DIG))
assert "2612.23926" in keep and "2508.04078" in keep

written = 0
for i, d in DIG.items():
    if i not in keep:      # C 级仅入馆，不写笔记
        continue
    r = rows[i]
    s = r["scores"]
    d = dict(d)
    for k, v in list(d.items()):
        if isinstance(v, list) and k != "tags":
            d[k] = "\n".join("- " + str(x).lstrip("- ").strip() for x in v)
    d["tags"] = [str(t) for t in d["tags"]]
    slug = re.sub(r"[^a-z0-9\-]+", "-", d["slug"].lower()).strip("-")[:40] or i.replace(".", "")
    fn = "papers/notes/%s__%s.md" % (i, slug)
    tags = ", ".join(d["tags"])
    is_bf = r["batch"].startswith("backfill")
    body = [
        "---",
        "id: arXiv:%s" % i,
        'title: "%s"' % r["title"].replace('"', "'"),
        "title_zh: %s" % d["zh"],
        "track: %s" % r["track"],
        "l1: %s" % r["l1"],
        "l2: %s" % r["l2"],
        "l2_conf: %s" % r["l2_conf"],
        "venue: arXiv preprint (%s, %s)" % (r["published"], r["cat"]),
        "date: %s" % DAY,
        "value: %.2f" % r["value"],
        "grade: %s" % r["grade"],
        "evidence: %s" % r["evidence"],
        "status: CURRENT",
        "superseded_by: []",
        "scores: {IMP:%d, NOV:%d, TEC:%d, EXP:%d, PER:%d, TRL:%d, REP:%d}"
        % (s["IMP"], s["NOV"], s["TEC"], s["EXP"], s["PER"], s["TRL"], s["REP"]),
        "fetch_level: %s" % r["level"],
        "batch: %s" % r["batch"],
        "announce_type: %s" % ("replace" if is_bf else r["announce"]),
        "in_top10: %s" % ("true" if r["in_top10"] else "false"),
        "published: %s" % r["published"],
        "recall: \"%s\"" % r["recall"],
        "tags: [%s]" % tags,
        "---",
        "",
        "# %s" % d["zh"],
        "",
        "## 一句话结论",
        d["one"],
        "",
        "## 要解决的问题",
        d["problem"],
        "",
        "## 方法详解",
        d["method"],
        "",
        "## 实验与结果",
        d["results"],
        "",
        "## 创新点与贡献",
        d["contrib"],
        "",
        "## 局限与风险",
        d["limits"],
        "",
        "## 与文献库的关系",
        d["relation"],
        "",
        "## 可复现性（代码/数据/硬件）",
        d["repro"],
        "",
        "## 行动建议",
        d["action"],
        "",
        "- 全文证据：%s（%s，%s 字符）" % (r["evidence"], r["level"], r["chars"]),
        "",
    ]
    io.open(fn, "w", encoding="utf-8", newline="\n").write("\n".join(body))
    written += 1

n_files = len([f for f in os.listdir("papers/notes") if f.endswith(".md")])
print("notes written", written, "| bf notes", sum(1 for i in keep if rows[i]["batch"].startswith("backfill")),
      "| main notes", sum(1 for i in keep if not rows[i]["batch"].startswith("backfill")))
print("files in papers/notes:", n_files)
assert written == 49, written
assert n_files == 1757, n_files
