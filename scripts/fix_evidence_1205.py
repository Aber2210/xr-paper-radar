# -*- coding: utf-8 -*-
"""修补 1205 批的 evidence/level/chars：源头是 data/fulltext/<id>.txt 的头注释。

背景：data/fulltext/_manifest.json 在残差/backfill 分批补抓时被整体覆盖，只剩 19 条，
导致主批 55 篇 scored 的 evidence/level/chars 全空（7 维表「证据」列空白、笔记写「，0 字符」）。
本文不改判定，只把头注释里的既成事实回填到 scored_1205.json 与 registry.jsonl 本批 74 行。
"""
import io
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)

DATE, MMDD = "2026-12-05", "1205"
D = json.load(open(f"data/scored_{MMDD}.json", encoding="utf-8"))
ids = [p["id"] for p in D]
print("scored", len(D))

hdr = {}
for pid in ids:
    fn = f"data/fulltext/{pid}.txt"
    if not os.path.exists(fn):
        print("MISSING TXT", pid)
        continue
    head = io.open(fn, encoding="utf-8").read(1400)
    full = io.open(fn, encoding="utf-8").read()
    lv = re.search(r"^# LEVEL:\s*(\S+)", head, re.M)
    ev = re.search(r"^# EVIDENCE:\s*(\S+)", head, re.M)
    ch = re.search(r"^# CHARS:\s*(\d+)", head, re.M)
    if not (lv and ev):
        print("BAD HEADER", pid)
        continue
    # 本批文件头不带 CHARS 行：字符数口径 = 去掉 "# " 头注释后的正文 strip 长度
    # （与旧批 `# CHARS` 完全一致，已在 2612.04777/04855/04715/04994 四篇上逐一对齐）
    n = int(ch.group(1)) if ch else len(
        "\n".join(l for l in full.splitlines() if not l.startswith("# ")).strip())
    hdr[pid] = {"level": lv.group(1), "evidence": ev.group(1), "chars": n}

print("header ok", len(hdr), "of", len(D))

changed = 0
for p in D:
    h = hdr.get(p["id"])
    if not h:
        continue
    if (p.get("evidence"), p.get("level"), p.get("chars")) != (h["evidence"], h["level"], h["chars"]):
        p["evidence"], p["level"], p["chars"] = h["evidence"], h["level"], h["chars"]
        changed += 1
json.dump(D, open(f"data/scored_{MMDD}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("scored patched", changed)

import collections
print("evidence:", dict(collections.Counter(p["evidence"] for p in D)))
print("level:", dict(collections.Counter(p["level"] for p in D)))
part = [p["id"] for p in D if p["evidence"] == "PARTIAL"]
print("PARTIAL:", part)

# registry 本批 74 行同步
rows = []
n_fix = 0
for l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if not l.strip():
        continue
    r = json.loads(l)
    base = r["id"].split(":")[-1].split("v")[0]
    if r.get("date") == DATE and base in hdr:
        h = hdr[base]
        if (r.get("evidence"), r.get("fetch_level"), r.get("fulltext_chars")) != (
                h["evidence"], h["level"], h["chars"]):
            r["evidence"], r["fetch_level"], r["fulltext_chars"] = h["evidence"], h["level"], h["chars"]
            n_fix += 1
    rows.append(r)
with io.open("papers/library/registry.jsonl", "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("registry rows", len(rows), "patched", n_fix)
