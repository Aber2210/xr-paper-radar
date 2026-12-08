# -*- coding: utf-8 -*-
"""准备原子笔记任务单：按 excerpt 分组分配 103 篇，生成 slug/文件名与元数据。

输出 data/notes_brief_1209/gXX.json —— 供笔记撰写子代理逐篇生成 papers/notes/<id>__<slug>.md
"""
import io, json, os, re, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

rows = json.load(io.open("data/scored_1209.json", encoding="utf-8"))
idx = json.load(io.open("data/excerpt_1209/index.json", encoding="utf-8"))
byid = {r["id"]: r for r in rows}

STOP = set("a an the of for with on in to via from by and or at as is are be using towards toward".split())


def slug(title):
    t = re.sub(r"[^A-Za-z0-9 ]+", " ", title).lower()
    ws = [w for w in t.split() if w not in STOP and len(w) > 2][:4]
    s = "-".join(ws)[:34].strip("-")
    return s or "paper"


def main():
    os.makedirs("data/notes_brief_1209", exist_ok=True)
    used = set()
    total = 0
    for g, ids in idx.items():
        brief = []
        for i in ids:
            r = byid[i]
            sl = slug(r["title"])
            base = "%s__%s" % (i, sl)
            if base in used:
                base += "-2"
            used.add(base)
            brief.append({
                "id": i,
                "file": "papers/notes/%s.md" % base,
                "title": r["title"],
                "title_zh": r["title_zh"],
                "track": r["track"],
                "value": r["value"],
                "grade": r["grade"],
                "grade_note": r.get("grade_note", ""),
                "scores": r["scores"],
                "gist": r["gist"],
                "evidence": r["evidence"],
                "level": r["level"],
                "chars": r["chars"],
                "cat": r["cat"],
                "announce": r["announce"],
                "published": r["published"],
                "announce_day": r["announce_day"],
                "recall": r["recall"],
                "in_top10": r["in_top10"],
                "batch": r["batch"],
                "excerpt": "data/excerpt_1209/%s.txt" % g,
                "fulltext": "data/fulltext/%s.txt" % i,
            })
        io.open("data/notes_brief_1209/%s.json" % g, "w", encoding="utf-8").write(
            json.dumps(brief, ensure_ascii=False, indent=1))
        total += len(brief)
        print(g, len(brief))
    print("total", total)


if __name__ == "__main__":
    main()
