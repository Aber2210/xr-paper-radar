"""2026-12-14 状态日互证：RSS 陈旧判定 + 缓存穿透 + pastweek + 跨学科 + API 逐日。

六路（不含已完成的 listing 对账 / API 前沿 / abs 抽检）：
  A RSS cs.AI 403 条是否陈旧（与 12-12 批 741 条 base_id 比较，cur_only==0 即陈旧）
  B 缓存穿透 cs.CV recent?cb=1214a → newest 日头
  C pastweek 7 分类 → newest + declared
  D 跨学科 math.AP / cs.CL / physics.optics → newest
  E API submittedDate 逐日 12-12 / 12-13（cs.CV、cs.AI）
  F 今日 RSS 命中 13 条的 published 分布（判断是否旧稿）
"""
import json, re, time, urllib.request, urllib.error

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}
MONTHS = {'Jan': '01', 'Feb': '02', 'Mar': '03', 'Apr': '04', 'May': '05', 'Jun': '06',
          'Jul': '07', 'Aug': '08', 'Sep': '09', 'Oct': '10', 'Nov': '11', 'Dec': '12'}
DAY_RE = r'<h3>((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d{1,2} \w{3} \d{4})([^<]*)</h3>'
CNT_RE = re.compile(r'showing\s+(?:(?:first|last|next)\s+)?(\d+)\s+of\s+(\d+)\s+entries')
OUT = {}


def get(url, tries=4, timeout=60):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            print("  retry", i + 1, e, flush=True)
            time.sleep(min(45, 5 * 2 ** i))
    return None


def days(html):
    res = []
    for m in re.finditer(DAY_RE, html):
        dm = re.match(r'(\w{3}), (\d{1,2}) (\w{3}) (\d{4})', m.group(1))
        if not dm:
            continue
        day = "%s-%s-%02d" % (dm.group(4), MONTHS[dm.group(3)], int(dm.group(2)))
        c = CNT_RE.search(m.group(2))
        res.append((day, int(c.group(2)) if c else None))
    return res


# A. RSS 陈旧判定
cur = set()
for line in open("data/raw/2026-12-14.jsonl", encoding="utf-8"):
    if line.strip():
        _d = json.loads(line)
        cur.add((_d.get("base_id") or _d.get("arxiv_id") or "").split(":")[-1].split("v")[0])
prev = set()
try:
    for line in open("data/raw/2026-12-13.jsonl", encoding="utf-8"):
        if line.strip():
            _e = json.loads(line)
            prev.add((_e.get("base_id") or _e.get("arxiv_id") or "").split(":")[-1].split("v")[0])
except FileNotFoundError:
    pass
# 还需含全部 cs.AI 条目（fetch_rss 已按关键词过滤，故另读原始 RSS 以取全量）
raw_txt = get("https://rss.arxiv.org/rss/cs.AI")
allids, pubs = set(), {}
if raw_txt:
    for m in re.finditer(r"<item>.*?</item>", raw_txt, re.S):
        blk = m.group(0)
        aid = re.search(r"abs/(\d{4}\.\d{4,5})", blk)
        if not aid:
            continue
        allids.add(aid.group(1))
        pm = re.search(r"<pubDate>(.*?)</pubDate>", blk, re.S)
        pubs[aid.group(1)] = pm.group(1).strip() if pm else ""
OUT["rss_cs_ai"] = {
    "items": len(allids),
    "prev_batch_ids": len(prev),
    "cur_only": len(allids - prev),
    "stale": len(allids - prev) == 0,
    "pubDate_set": sorted(set(pubs.values()))[:5],
}
print("A RSS cs.AI:", OUT["rss_cs_ai"], flush=True)
time.sleep(3)

# B. 缓存穿透
h = get("https://arxiv.org/list/cs.CV/recent?cb=1214a&show=500")
dd = days(h) if h else []
OUT["cache_bust_cs_cv"] = {"newest": dd[0][0] if dd else None, "days": dd[:3]}
print("B cache-bust cs.CV:", OUT["cache_bust_cs_cv"], flush=True)
time.sleep(6)

# C. pastweek 7 分类
pw = {}
for c in ["cs.CV", "cs.GR", "cs.HC", "cs.MM", "cs.RO", "cs.AI", "eess.IV"]:
    hh = get("https://arxiv.org/list/%s/pastweek?show=500" % c)
    d2 = days(hh) if hh else []
    pw[c] = {"newest": d2[0][0] if d2 else None, "declared": d2[0][1] if d2 else None,
             "days": len(d2)}
    print("C pastweek", c, pw[c], flush=True)
    time.sleep(6)
OUT["pastweek"] = pw

# D. 跨学科
cross = {}
for c in ["math.AP", "cs.CL", "physics.optics"]:
    hh = get("https://arxiv.org/list/%s/recent?show=500" % c)
    d2 = days(hh) if hh else []
    cross[c] = {"newest": d2[0][0] if d2 else None, "declared": d2[0][1] if d2 else None}
    print("D cross", c, cross[c], flush=True)
    time.sleep(6)
OUT["cross"] = cross

# E. API 逐日
api = {}
for d in ["20261212", "20261213", "20261214"]:
    for cat in ["cs.CV", "cs.AI"]:
        u = ("https://export.arxiv.org/api/query?search_query=cat:%s+AND+submittedDate:[%s0000+TO+%s2359]"
             "&max_results=5" % (cat, d, d))
        txt = get(u)
        n = len(re.findall(r"<entry>", txt)) if txt else None
        tot = re.search(r"<opensearch:totalResults[^>]*>(\d+)<", txt) if txt else None
        api["%s_%s" % (d, cat)] = {"entries": n, "total": int(tot.group(1)) if tot else None}
        print("E API", d, cat, api["%s_%s" % (d, cat)], flush=True)
        time.sleep(3)
OUT["api_daily"] = api

json.dump(OUT, open("data/verify_1214.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("WROTE data/verify_1214.json", flush=True)
