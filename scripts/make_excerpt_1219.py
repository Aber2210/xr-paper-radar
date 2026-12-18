# -*- coding: utf-8 -*-
"""2026-12-18 公告组评分阶段：生成紧凑证据摘录（主批 53 + backfill 3 = 56 篇）并分组。

抽取策略（沿用 1209 修正版，证据密度优先）：
  1) 摘要全文  2) Introduction 前段  3) 章节标题清单
  4) 数字密度最高的 5 句滑窗（实验/结果，硬换行全文先折行合一再切句）
  5) 结论段；附 manifest 的 level/evidence/chars

用法：python scripts/make_excerpt_1219.py [n_groups]
输出：data/excerpt_1219/gXX.txt、data/excerpt_1219/index.json
"""
import io, json, os, re, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

cand = json.load(io.open("data/cand_1219.json", encoding="utf-8"))
_bf = json.load(io.open("data/backfill_pool_1219.json", encoding="utf-8"))
_TR = {"三维表征与渲染": "神经渲染", "空间感知与建图定位": "重建与SLAM", "生成与世界模型": "内容生成",
       "人机交互与界面": "空间计算与UI", "化身与人体": "化身与人体", "感知与认知": "感知与认知",
       "器件触觉与系统": "触觉与多模态", "评测与数据": "评估与数据集"}
for _k, _v in _bf.items():
    _v = dict(_v)
    _v["track"] = _TR[_v["l1"]]
    _v["announce"] = "replace"
    cand[_k] = _v
man = json.load(io.open("data/fulltext/_manifest.json", encoding="utf-8"))
ids = sorted(cand)

HEAD_RE = re.compile(r"^(?:\d+(?:\.\d+)*|[IVXLC]+)\.?\s+[A-Z][A-Za-z\- ,:/&]{2,60}$")


def body(path):
    txt = io.open(path, encoding="utf-8", errors="replace").read()
    lines = txt.split("\n")
    i = 0
    while i < len(lines) and lines[i].startswith("# "):
        i += 1
    return "\n".join(lines[i:]).strip()


def sections(txt):
    out, cur, buf = [], "HEAD", []
    for ln in txt.split("\n"):
        s = ln.strip()
        if HEAD_RE.match(s) and len(s) < 70:
            out.append((cur, "\n".join(buf)))
            cur, buf = s, []
        else:
            buf.append(ln)
    out.append((cur, "\n".join(buf)))
    return out


def num_density(p):
    return len(re.findall(r"\d+(?:\.\d+)?", p)) / (len(p) / 100.0 + 1)


def excerpt(i):
    c = cand[i]
    p = "data/fulltext/%s.txt" % i
    if not os.path.exists(p):
        return None
    txt = body(p)
    m = man.get(i, {})
    parts = []
    parts.append("### %s | %s\n[caption] track=%s cat=%s announce=%s level=%s/%s chars=%s"
                 % (i, c["title"], c["track"], c.get("cat"), c.get("announce"),
                    m.get("level"), m.get("evidence"), m.get("chars")))
    parts.append("[abstract] " + re.sub(r"\s+", " ", c.get("abstract", ""))[:1600])
    secs = sections(txt)
    intro = ""
    for name, b in secs:
        if re.search(r"introduction|^1\.?\s|^I\.", name, re.I):
            intro = b
            break
    if intro:
        parts.append("[intro] " + re.sub(r"\s+", " ", intro)[:1400])
    heads = [n for n, b in secs if n != "HEAD" and len(b) > 200]
    parts.append("[sections] " + " | ".join(heads[:18]))
    stream = re.sub(r"\s*\n\s*", " ", txt)
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(\[])", stream) if s.strip()]
    wins = []
    for k in range(0, max(1, len(sents) - 5), 3):
        w = " ".join(sents[k:k + 5])
        if 120 < len(w) < 1200:
            wins.append((num_density(w), w))
    wins.sort(reverse=True)
    picked, seen = [], set()
    for d, w in wins:
        key = w[:60]
        if key in seen:
            continue
        seen.add(key)
        picked.append(w)
        if len(picked) >= 4:
            break
    parts.append("[numbers] " + "\n--- ".join(x[:900] for x in picked)[:2800])
    concl = ""
    for name, b in secs:
        if re.search(r"conclusion|discussion|limitation", name, re.I):
            concl += " " + b
    parts.append("[conclusion] " + re.sub(r"\s+", " ", concl)[:1000])
    return "\n".join(parts)[:5200]


def main():
    ng = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    os.makedirs("data/excerpt_1219", exist_ok=True)
    # 按赛道轮转分组，保证每组赛道分散
    by_track = defaultdict(list)
    for i in ids:
        by_track[cand[i]["track"]].append(i)
    order, k = [], 0
    while any(by_track.values()):
        for tr in sorted(by_track):
            if by_track[tr]:
                order.append(by_track[tr].pop(0))
    groups = [[] for _ in range(ng)]
    for j, i in enumerate(order):
        groups[j % ng].append(i)
    idx = {}
    for g, gids in enumerate(groups):
        buf, empty_num = [], []
        for i in sorted(gids):
            e = excerpt(i)
            if e:
                buf.append(e)
                idx.setdefault("g%02d" % g, []).append(i)
                if "[numbers] " in e and len(e.split("[numbers] ")[1].split("[conclusion]")[0].strip()) < 80:
                    empty_num.append(i)
        io.open("data/excerpt_1219/g%02d.txt" % g, "w", encoding="utf-8").write("\n\n".join(buf))
        print("g%02d" % g, len(buf), "papers",
              os.path.getsize("data/excerpt_1219/g%02d.txt" % g) // 1024, "KB",
              "| numbers 段过短:", empty_num)
    io.open("data/excerpt_1219/index.json", "w", encoding="utf-8").write(
        json.dumps(idx, ensure_ascii=False, indent=1))
    print("total", sum(len(v) for v in idx.values()))


if __name__ == "__main__":
    main()
