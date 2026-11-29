# -*- coding: utf-8 -*-
"""probe_1130.py — 连续第 3 个状态日的系统性故障复核。

检查项：
  1) 跨学科 / 本分类 listing「缓存穿透」日期头（recent?cb= 与 pastweek）
  2) API 区间逐日 total（11-27~11-30）
  3) 单篇 abs 页面可访问性抽检（排除「整站只读不了」）
  4) arXiv 首页公告区是否出现维护/延迟通知
"""
import urllib.request, re, json, time, datetime

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}
DAY_RE = re.compile(r'<h3>((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d{1,2} \w{3} \d{4})')


def get(url, timeout=60):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


out = {"checked_at": datetime.datetime.now().isoformat(timespec="seconds")}

# 1) listing 日期头
listing = {}
for tag, url in [
    ("cs.CV recent?cb=1130a", "https://arxiv.org/list/cs.CV/recent?cb=1130a"),
    ("cs.CV pastweek", "https://arxiv.org/list/cs.CV/pastweek?show=25"),
    ("math.AP pastweek", "https://arxiv.org/list/math.AP/pastweek?show=25"),
    ("cs.CL pastweek", "https://arxiv.org/list/cs.CL/pastweek?show=25"),
    ("physics.optics pastweek", "https://arxiv.org/list/physics.optics/pastweek?show=25"),
]:
    try:
        h = get(url)
        heads = DAY_RE.findall(h)
        listing[tag] = {"http": 200, "first_day": heads[0] if heads else None, "day_heads": heads[:4]}
    except Exception as e:
        listing[tag] = {"http": "ERR", "error": str(e)[:120]}
    time.sleep(8)
out["listing"] = listing

# 2) API 区间逐日 total
api = {}
for d in ("20261127", "20261128", "20261129", "20261130"):
    url = ("https://export.arxiv.org/api/query?search_query=cat:cs.CV+AND+submittedDate:[%s0000+TO+%s2359]"
           "&max_results=1" % (d, d))
    try:
        h = get(url)
        m = re.search(r"<opensearch:totalResults[^>]*>(\d+)<", h)
        api[d] = int(m.group(1)) if m else None
    except Exception as e:
        api[d] = "ERR:" + str(e)[:60]
    time.sleep(6)
out["api_daily_total_csCV"] = api

# 3) 单篇 abs 可访问性
abs_chk = {}
for pid in ("2611.34932", "2611.33313", "2611.31822"):
    try:
        h = get("https://arxiv.org/abs/" + pid)
        t = re.search(r'<h1 class="title[^"]*">\s*(?:Title:)?\s*(.*?)</h1>', h, re.S)
        abs_chk[pid] = {"http": 200, "title": re.sub(r"<[^>]+>", "", t.group(1)).strip()[:100] if t else None,
                        "has_abs_page": "Abstract:" in h}
    except Exception as e:
        abs_chk[pid] = {"http": "ERR", "error": str(e)[:120]}
    time.sleep(6)
out["abs_probe"] = abs_chk

# 4) 首页公告
try:
    h = get("https://arxiv.org/")
    txt = re.sub(r"<script.*?</script>", " ", h, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt)
    keys = ("maintenance", "delayed", "delay", "outage", "announcement", "scheduled")
    found = [txt[max(0, m.start() - 90):m.start() + 130] for k in keys for m in re.finditer(k, txt, re.I)][:6]
    out["homepage_notice_hits"] = found
except Exception as e:
    out["homepage_notice_hits"] = ["ERR:" + str(e)[:100]]

json.dump(out, open("data/probe_1130.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
