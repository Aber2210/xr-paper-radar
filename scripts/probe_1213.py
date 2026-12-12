"""2026-12-13 数据源探针：export/arxiv.org API + RSS 各一次，另取 API 提交前沿。"""
import urllib.request, urllib.error, re, time, json

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}
OUT = {}


def head(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return {"status": r.status, "bytes": len(body), "sec": round(time.time() - t0, 1), "body": body}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "bytes": 0, "sec": round(time.time() - t0, 1), "body": b"", "err": str(e)}
    except Exception as e:
        return {"status": None, "bytes": 0, "sec": round(time.time() - t0, 1), "body": b"", "err": repr(e)}


# 1) export.arxiv.org API 探针
r1 = head("https://export.arxiv.org/api/query?search_query=all:electron&max_results=1")
OUT["export_probe"] = {k: v for k, v in r1.items() if k != "body"}
print("export.arxiv.org/api/query:", OUT["export_probe"], flush=True)

# 2) arxiv.org/api/query 探针（第二主机）
r2 = head("https://arxiv.org/api/query?search_query=all:electron&max_results=1")
OUT["arxiv_probe"] = {k: v for k, v in r2.items() if k != "body"}
print("arxiv.org/api/query:", OUT["arxiv_probe"], flush=True)

# 3) RSS 探针（cs.CV）
r3 = head("https://rss.arxiv.org/rss/cs.CV")
OUT["rss_probe"] = {k: v for k, v in r3.items() if k != "body"}
if r3["body"]:
    txt = r3["body"].decode("utf-8", "replace")
    OUT["rss_probe"]["items"] = txt.count("<item>")
    m = re.search(r"<lastBuildDate>(.*?)</lastBuildDate>", txt, re.S)
    OUT["rss_probe"]["lastBuild"] = m.group(1).strip() if m else None
    OUT["rss_probe"]["skipDays"] = re.findall(r"<day>(\w+)</day>", txt)
print("rss.arxiv.org/rss/cs.CV:", OUT["rss_probe"], flush=True)

# 4) API 提交前沿（cs.CV top5 submittedDate 降序）
if r1["status"] == 200:
    u = ("https://export.arxiv.org/api/query?search_query=cat:cs.CV&start=0&max_results=5"
         "&sortBy=submittedDate&sortOrder=descending")
    r4 = head(u, timeout=60)
    if r4["status"] == 200:
        pubs = re.findall(r"<published>(.*?)</published>", r4["body"].decode("utf-8", "replace"))
        OUT["frontier"] = pubs[:5]
        print("cs.CV frontier published:", pubs[:5], flush=True)
    else:
        OUT["frontier"] = f"HTTP {r4['status']}"
        print("frontier query failed:", r4["status"], flush=True)

# 5) abs 抽检（可读性）
r5 = head("https://arxiv.org/abs/2612.16144")
OUT["abs_check"] = {"status": r5["status"], "has_abstract": b"Abstract" in r5["body"]}
print("abs 2612.16144:", OUT["abs_check"], flush=True)

json.dump(OUT, open("data/probe_1213.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("WROTE data/probe_1213.json", flush=True)
