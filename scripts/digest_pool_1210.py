# -*- coding: utf-8 -*-
"""生成 1210 候选可读清单：标题 + 摘要前两句（供人工逐篇判定）。"""
import io, json, os, re

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
xr = json.load(io.open("data/xr_pool_1210.json", encoding="utf-8"))


def head(a, n=2):
    a = re.sub(r"\s+", " ", a).strip()
    parts = re.split(r"(?<=[.!?])\s+", a)
    return " ".join(parts[:n])[:420]


lines = [f"# 2026-12-09 公告组 XR 候选池（{len(xr)} 篇）\n"]
for i, (p, v) in enumerate(sorted(xr.items()), 1):
    lines.append(f"## {i}. {p} [{v['cat']}] {v['announce']} | {v['recall']}")
    lines.append(f"T: {v['title']}")
    lines.append(f"A: {head(v['abstract'])}")
    lines.append("")
io.open("data/xr_pool_1210_readable.txt", "w", encoding="utf-8").write("\n".join(lines))
print("wrote", len(xr), "entries")
