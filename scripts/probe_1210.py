# -*- coding: utf-8 -*-
"""2026-12-10 采集探针：RSS 构成、覆盖率、陈旧 feed 判定、API 双主机前沿核验。"""
import io, json, re, urllib.request, collections, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

rss = [json.loads(l) for l in io.open("data/raw/2026-12-10_all.jsonl", encoding="utf-8") if l.strip()]
byid = {r["base_id"]: r for r in rss}


def atype(r):
    m = re.search(r"Announce Type:\s*(\w+)", r.get("abstract", ""))
    return m.group(1) if m else "NA"


print("RSS 条数:", len(rss))
print("announce:", collections.Counter(atype(r) for r in rss))
print("published:", collections.Counter(r["published"][:10] for r in rss))

prev = [json.loads(l) for l in io.open("data/raw/2026-12-09_all.jsonl", encoding="utf-8") if l.strip()]
prev_ids = {r["base_id"] for r in prev}
cur_only = {r["base_id"] for r in rss} - prev_ids
print("上一批 RSS", len(prev), "→ cur_only", len(cur_only), "（0 即陈旧 feed）")

newday = json.load(io.open("data/newday_1210.json", encoding="utf-8"))
d9 = {p: v for p, v in newday.items() if v[2] == "2026-12-09"}
cov = sum(1 for p in d9 if p in byid)
print(f"12-09 组 listing {len(d9)} 篇，RSS 覆盖 {cov}（{cov/len(d9):.4f}），缺收 {len(d9)-cov}")
miss = [p for p in d9 if p not in byid]
if miss:
    print("缺收示例:", miss[:10])

# API 双主机前沿核验（只判 latest 与当日区间计数，不枚举 id_list）
def q(host, url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, str(e)

import xml.etree.ElementTree as ET
NS = {"a": "http://www.w3.org/2005/Atom"}
for host in ("export.arxiv.org", "arxiv.org"):
    url = (f"http://{host}/api/query?search_query=cat:cs.CV&start=0&max_results=1"
           "&sortBy=submittedDate&sortOrder=descending")
    st, body = q(host, url)
    latest = ""
    if st == 200:
        try:
            root = ET.fromstring(body)
            e = root.find(".//a:entry/a:published", NS)
            latest = e.text if e is not None else "?"
        except Exception as ex:
            latest = f"parse_err:{ex}"
    print(f"API[{host}] status={st} latest_published={latest}")

for d in ("202609", ):
    pass
for day in ("20261209", "20261210"):
    url = (f"http://export.arxiv.org/api/query?search_query=cat:cs.CV+AND+submittedDate:[{day}0000+TO+{day}2359]"
           "&start=0&max_results=1")
    st, body = q("export.arxiv.org", url)
    tot = "?"
    if st == 200:
        try:
            root = ET.fromstring(body)
            tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
            tot = tot.text if tot is not None else "?"
        except Exception as ex:
            tot = f"parse_err:{ex}"
    print(f"API submittedDate {day}: total={tot}")
