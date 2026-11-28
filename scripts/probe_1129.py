"""11-29 多源互证：缓存穿透 / pastweek / 跨学科 / API 前沿 / RSS 空源判定。"""
import urllib.request, re, time, json

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}
MONTHS = {'Jan': '01', 'Feb': '02', 'Mar': '03', 'Apr': '04', 'May': '05', 'Jun': '06',
          'Jul': '07', 'Aug': '08', 'Sep': '09', 'Oct': '10', 'Nov': '11', 'Dec': '12'}
DAY_RE = r'<h3>((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d{1,2} \w{3} \d{4})([^<]*)</h3>'


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            print("  retry", i + 1, e, flush=True)
            time.sleep(min(40, 5 * 2 ** i))
    return None


def newest_day(html):
    if not html:
        return None
    ds = []
    for m in re.finditer(DAY_RE, html):
        dm = re.match(r'(\w{3}), (\d{1,2}) (\w{3}) (\d{4})', m.group(1))
        if dm:
            ds.append(f"{dm.group(4)}-{MONTHS[dm.group(3)]}-{int(dm.group(2)):02d}")
    return max(ds) if ds else None


print("=== A. 缓存穿透 recent?cb ===", flush=True)
for c in ["cs.CV", "cs.AI", "cs.RO"]:
    print(f"  {c} recent?cb=1129a ->", newest_day(get(f"https://arxiv.org/list/{c}/recent?skip=0&show=25&cb=1129a")), flush=True)
    time.sleep(3)

print("=== B. pastweek ===", flush=True)
for c in ["cs.CV", "cs.AI", "cs.GR", "cs.HC", "cs.MM", "cs.RO", "eess.IV"]:
    print(f"  {c} pastweek ->", newest_day(get(f"https://arxiv.org/list/{c}/pastweek?skip=0&show=25")), flush=True)
    time.sleep(3)

print("=== C. 跨学科 pastweek ===", flush=True)
for c in ["math.AP", "cs.CL", "physics.optics"]:
    print(f"  {c} pastweek ->", newest_day(get(f"https://arxiv.org/list/{c}/pastweek?skip=0&show=25")), flush=True)
    time.sleep(3)

print("=== D. API submittedDate 前沿 ===", flush=True)
import xml.etree.ElementTree as ET
NS = {"atom": "http://www.w3.org/2005/Atom"}
API = "https://export.arxiv.org/api/query"
for host in ["https://export.arxiv.org/api/query", "http://arxiv.org/api/query"]:
    try:
        url = host + "?search_query=cat:cs.CV&start=0&max_results=5&sortBy=submittedDate&sortOrder=descending"
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as r:
            txt = r.read().decode("utf-8", "replace")
        root = ET.fromstring(txt)
        pubs = [(e.find("atom:id", NS).text.split("/abs/")[-1], e.find("atom:published", NS).text[:10])
                for e in root.findall("atom:entry", NS)]
        print(f"  {host} -> {pubs}", flush=True)
    except Exception as e:
        print(f"  {host} FAILED {e}", flush=True)
    time.sleep(4)

print("=== E. API 空窗核验 [20261127 TO 20261129] cs.CV ===", flush=True)
for d in ["20261127", "20261128", "20261129"]:
    try:
        url = (f"https://export.arxiv.org/api/query?search_query=cat:cs.CV+AND+submittedDate:[{d}0000+TO+{d}2359]"
               f"&start=0&max_results=3")
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as r:
            txt = r.read().decode("utf-8", "replace")
        root = ET.fromstring(txt)
        n = len(root.findall("atom:entry", NS))
        tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
        print(f"  {d}: entries={n} total={tot.text if tot is not None else '?'}", flush=True)
    except Exception as e:
        print(f"  {d} FAILED {e}", flush=True)
    time.sleep(4)
