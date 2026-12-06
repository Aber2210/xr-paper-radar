# -*- coding: utf-8 -*-
"""note_docs_push_1207.py —— 记录「文档回填二次推送」的实测结果（报告 + STATUS）。"""
import io

REP = "reports/XR-Daily-Report-2026-12-07.md"
s = io.open(REP, encoding="utf-8").read()
old = "线上 DATA **1700 / 1287 / 98**、`2026-12-07` 卡 `count=0` + `refPapers=74` |"
assert s.count(old) == 1
s = s.replace(old, old.replace(" |", "") +
              "；**文档回填二次推送**：commit `d73dc61` → 6 blob → main `5e3abc8a` → deploy `47686816730` success，"
              "线上字节与 md5 **完全相同**（`web/` 未改，二次推送不改页面字节属正常） |", 1)
io.open(REP, "w", encoding="utf-8").write(s)
print("report", len(s))

P = "STATUS.md"
t = io.open(P, encoding="utf-8").read()
old2 = "线上 DATA **1700/1287/98**、12-07 卡 `count=0` + `refPapers=74`"
assert t.count(old2) == 1
t = t.replace(old2, old2 + "；**文档回填二次推送** commit `d73dc61` → main `5e3abc8a` → deploy `47686816730` success，页面字节与 md5 **不变**（`web/` 未改）", 1)
io.open(P, "w", encoding="utf-8").write(t)
print("status", len(t))
