# -*- coding: utf-8 -*-
"""把表格与附录碎片注入 2026-12-09 报告。"""
import io

RPT = "reports/XR-Daily-Report-2026-12-09.md"
TMP = r"D:/Agent/.tmp/rpt1209"

t = io.open(RPT, encoding="utf-8").read()
table = io.open(TMP + "/table.md", encoding="utf-8").read()
tail = io.open(TMP + "/tail.md", encoding="utf-8").read()
drops = io.open(TMP + "/drops.md", encoding="utf-8").read()

tail = tail.replace("@@DROPS@@", drops.strip())
assert "@@DROPS@@" not in tail
assert "@@TABLE@@" in t and "@@DROPS_SECTION@@" in t
t = t.replace("@@DROPS_SECTION@@", tail.strip())
t = t.replace("@@TABLE@@", table.strip())
assert "@@" not in t
io.open(RPT, "w", encoding="utf-8", newline="\n").write(t)

n = t.count("\n")
print("lines", n, "chars", len(t))
print("drop lines", sum(1 for ln in t.split("\n") if ln.startswith("- `2612.")))
