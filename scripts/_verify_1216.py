# -*- coding: utf-8 -*-
import io, sys, json, os, re
sys.stdout.reconfigure(encoding="utf-8")
L = io.open("papers/MOC/MOC-总索引.md", encoding="utf-8").read().split("\n")
print("MOC index lines", len(L))
print("line5 head:", L[4][:160])
print("line5 tail:", L[4][-360:])
for i, l in enumerate(L):
    if l.startswith(("| 最新一期 |", "| 上一期 |", "| 某篇论文的细节 |", "| 最新运行状态 |", "*最后更新：", "> **状态注记（2026-12-16）**", "### 2026-12-16 新增")):
        print(i, "|", l[:260])
print("--- batch rows around 12-15/12-16/backfill-1216/backfill-1204")
for i, l in enumerate(L):
    if l.startswith(("| 2026-12-15 |", "| 2026-12-16 |", "| backfill-1216 |", "| backfill-1204 |")):
        print(i, "|", l[:220])
print("--- new detail section tail")
idx = next(i for i, l in enumerate(L) if l.startswith("### 2026-12-16 新增"))
for l in L[idx: idx + 20]:
    print(l[:240])
print("--- MOC-2026-12-16 checks")
m = io.open("papers/MOC/MOC-2026-12-16.md", encoding="utf-8").read()
print("headings:", [l for l in m.split("\n") if l.startswith("## ") or l.startswith("### ")])
rows = [l for l in m.split("\n") if l.startswith("| ") and not l.startswith("|---") and "arXiv" not in l and "|---" not in l]
print("table data rows total (Top10 10 + grouped 81):", len(rows))
print("link missing:", m.count("→（C 级仅入馆）"), "note links:", len(re.findall(r"\]\(\.\./notes/", m)))
bf = io.open("papers/MOC/MOC-backfill-1216.md", encoding="utf-8").read()
print("bf moc links:", len(re.findall(r"\]\(\.\./notes/", bf)), "rows:", len([l for l in bf.split("\n") if l.startswith("| ") and "arXiv" not in l and "|---" not in l]))
# verify notes frontmatter samples
for pid in ["2612.22573", "2410.05044"]:
    f = [x for x in os.listdir("papers/notes") if x.startswith(pid + "__")][0]
    txt = io.open("papers/notes/" + f, encoding="utf-8").read()
    print("=== note", f)
    print("\n".join(txt.split("\n")[:26]))
    print("... tail:", txt.strip().split("\n")[-1])
# registry new rows samples
reg = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
r1 = [r for r in reg if r["batch"] == "2026-12-16"][0]
r2 = [r for r in reg if r["batch"] == "backfill-1216"][0]
print("reg main sample keys", list(r1.keys()))
print("reg main sample", json.dumps(r1, ensure_ascii=False)[:600])
print("reg bf sample", json.dumps(r2, ensure_ascii=False)[:600])
# daily 7dim headers
for p in ["papers/daily/2026-12-16/7dim-table.md", "papers/daily/backfill-1216/7dim-table.md"]:
    s = io.open(p, encoding="utf-8").read().split("\n")
    hdr = [l for l in s if l.startswith("| # | arXiv")][0]
    print(p, "header:", hdr)
print("new files sizes:")
for p in ["reports/XR-Daily-Report-2026-12-16.md", "reports/XR-Backfill-Report-1216.md", "papers/MOC/MOC-2026-12-16.md", "papers/MOC/MOC-backfill-1216.md", "papers/MOC/MOC-总索引.md", "papers/daily/2026-12-16/7dim-table.md", "papers/daily/2026-12-16/scored.md", "papers/daily/2026-12-16/run_log.md", "papers/daily/backfill-1216/7dim-table.md", "papers/daily/backfill-1216/run_log.md"]:
    raw = open(p, "rb").read()
    print(" ", p, "lines", raw.count(b"\n"), "bytes", len(raw), "chars", len(raw.decode("utf-8")))
