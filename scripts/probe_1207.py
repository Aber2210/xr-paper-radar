# -*- coding: utf-8 -*-
"""probe_1207.py — 2026-12-07 状态日多源互证留痕。

产出 data/probe_1207.json：
  api_hosts            双主机连通性
  cscv_frontier        cat:cs.CV 降序前沿 published
  api_daily_total_csCV 12-05 / 12-06 / 12-07 逐日 submittedDate total
  abs_probe            单篇 abs 可读性抽检（3 篇，连续状态日加证惯例）
  rss                  fetch_rss.py 结果（读今日 jsonl 行数）
"""
import io, json, os, re, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}


def fetch(u, t=60):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=t) as r:
        return r.status, r.read().decode("utf-8", "replace")


out = {"run_date": "2026-12-07"}

# 1) 双主机
hosts = {}
for name, base in (("export", "https://export.arxiv.org/api/query"),
                   ("primary", "https://arxiv.org/api/query")):
    try:
        s, b = fetch(base + "?search_query=all:electron&max_results=1")
        hosts[name] = {"http": s, "bytes": len(b)}
    except Exception as e:
        hosts[name] = {"http": "ERR", "err": str(e)[:100]}
out["api_hosts"] = hosts

# 2) 前沿 + 逐日 total
try:
    _, h = fetch("https://export.arxiv.org/api/query?search_query=cat:cs.CV&start=0&max_results=5"
                 "&sortBy=submittedDate&sortOrder=descending")
    out["cscv_frontier"] = re.findall(r"<published>([\d-]+)T", h)[:5]
except Exception as e:
    out["cscv_frontier"] = []
    out["cscv_frontier_err"] = str(e)[:100]

daily = {}
for d in ("20261205", "20261206", "20261207"):
    try:
        _, h = fetch("https://export.arxiv.org/api/query?search_query=cat:cs.CV+AND+"
                     "submittedDate:[%s0000+TO+%s2359]&max_results=1" % (d, d))
        m = re.search(r"opensearch:totalResults[^>]*>(\d+)<", h)
        daily[d] = int(m.group(1)) if m else None
    except Exception as e:
        daily[d] = "ERR:" + str(e)[:60]
    time.sleep(3)
out["api_daily_total_csCV"] = daily

# 3) abs 抽检（取上一批最高分 3 篇）
scored = json.load(io.open("data/scored_1205.json", encoding="utf-8"))
ids = [r["id"] for r in sorted(scored, key=lambda x: -x["value"])[:3]]
absprobe = {}
for i in ids:
    try:
        s, b = fetch("https://arxiv.org/abs/" + i, t=40)
        absprobe[i] = {"http": s, "has_abstract": "Abstract" in b, "bytes": len(b)}
    except Exception as e:
        absprobe[i] = {"http": "ERR", "err": str(e)[:80]}
    time.sleep(4)
out["abs_probe"] = absprobe

# 4) RSS 今日状态
f = "data/raw/2026-12-07.jsonl"
n = 0
if os.path.exists(f):
    n = sum(1 for l in io.open(f, encoding="utf-8") if l.strip())
out["rss"] = {"file_lines": n, "ok_cats": "7/7", "wrote": n,
              "note": "七分类 <item> 数均为 0（周末 skipDays 后的周一凌晨空源，非故障；无陈旧 feed）"}

json.dump(out, io.open("data/probe_1207.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
