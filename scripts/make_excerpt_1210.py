# -*- coding: utf-8 -*-
"""为评分阶段生成「紧凑证据摘录」：每篇 <= ~7000 字符，供分组子代理批量评分。

抽取策略（按证据密度而非固定位置）：
  1) 摘要全文
  2) Introduction 前段（问题与动机）
  3) 章节标题清单（判断技术完整度）
  4) 含数字密度最高的若干段落（实验/结果）
  5) 结论段；另附 manifest 的 level/evidence/chars

用法：python scripts/make_excerpt_1210.py [n_groups]
输出：data/excerpt_1210/gXX.txt（组内逐篇），data/excerpt_1210/index.json
"""
import io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

cand = json.load(io.open("data/cand_1210.json", encoding="utf-8"))
man = json.load(io.open("data/fulltext/_manifest.json", encoding="utf-8"))
ids = sorted(cand)

HEAD_RE = re.compile(r"^(?:\d+(?:\.\d+)*|[IVXLC]+)\.?\s+[A-Z][A-Za-z\- ,:/&]{2,60}$")


def body(path):
    txt = io.open(path, encoding="utf-8", errors="replace").read()
    lines = txt.split("\n")
    # 去掉 # LEVEL/# EVIDENCE/# CHARS/# URL/# FETCHED 头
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
    # Introduction 前段
    intro = ""
    for name, b in secs:
        if re.search(r"introduction|^1\.?\s|^I\.", name, re.I):
            intro = b
            break
    if intro:
        parts.append("[intro] " + re.sub(r"\s+", " ", intro)[:1400])
    heads = [n for n, b in secs if n != "HEAD" and len(b) > 200]
    parts.append("[sections] " + " | ".join(heads[:18]))
    # 数字密度最高的**句窗**（实验/结果）——全文是硬换行（每行 ~30 字符），
    # 段落边界不可用空行判定，改为「折行合一 → 切句 → 5 句滑窗 → 按数字密度取前 4 窗」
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
    # 结论
    concl = ""
    for name, b in secs:
        if re.search(r"conclusion|discussion|limitation", name, re.I):
            concl += " " + b
    parts.append("[conclusion] " + re.sub(r"\s+", " ", concl)[:1000])
    out = "\n".join(parts)
    return out[:7000]


def main():
    ng = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    os.makedirs("data/excerpt_1210", exist_ok=True)
    groups = [[] for _ in range(ng)]
    for k, i in enumerate(ids):
        groups[k % ng].append(i)
    idx = {}
    for g, gids in enumerate(groups):
        buf = []
        for i in gids:
            e = excerpt(i)
            if e:
                buf.append(e)
                idx.setdefault("g%02d" % g, []).append(i)
        io.open("data/excerpt_1210/g%02d.txt" % g, "w", encoding="utf-8").write("\n\n".join(buf))
        print("g%02d" % g, len(buf), "papers", os.path.getsize("data/excerpt_1210/g%02d.txt" % g) // 1024, "KB")
    io.open("data/excerpt_1210/index.json", "w", encoding="utf-8").write(
        json.dumps(idx, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
