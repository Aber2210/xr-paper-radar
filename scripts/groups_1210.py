# -*- coding: utf-8 -*-
"""生成 67 篇的分组清单（供笔记/章节子代理使用）与 C 级清单。"""
import io, json, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
rows = json.load(io.open("data/scored_1210.json", encoding="utf-8"))
man = json.load(io.open("data/fulltext/_manifest.json", encoding="utf-8"))

nonc = [r for r in rows if r["grade"] != "C"]
crows = [r for r in rows if r["grade"] == "C"]
print("non-C", len(nonc), "C", len(crows))

NG = 6
groups = [[] for _ in range(NG)]
for k, r in enumerate(nonc):
    groups[k % NG].append(r)

out = {}
for g, gs in enumerate(groups):
    lines = []
    for r in gs:
        lines.append(f"- {r['id']} | {r['track']} | {r['grade']} {r['value']} | {r['scores']} | {r['title_zh']} | chars={man[r['id']]['chars']} {man[r['id']]['level']}/{man[r['id']]['evidence']}")
    io.open(f"data/note_group_1210_g{g}.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    out[f"g{g}"] = [r["id"] for r in gs]
    print(f"g{g}", len(gs))
json.dump(out, io.open("data/note_groups_1210.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\nC 级：")
for r in crows:
    print(" ", r["id"], r["value"], r["track"], r["title_zh"])
