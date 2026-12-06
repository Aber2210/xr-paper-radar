# -*- coding: utf-8 -*-
"""probe_listing_1207.py — listing 侧交叉复核（缓存穿透 / pastweek / 跨学科），防「单页缓存」误判。

产出 data/probe_listing_1207.json：
  cb_recent    recent?cb=1207a 的 cs.CV / cs.RO / cs.AI 最新日组
  pastweek     7 分类 pastweek 最新日组
  cross        跨学科 math.AP / cs.CL / physics.optics pastweek 最新日组
"""
import io, json, os, re, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}
MONTHS = {'Jan': '01', 'Feb': '02', 'Mar': '03', 'Apr': '04', 'May': '05', 'Jun': '06',
          'Jul': '07', 'Aug': '08', 'Sep': '09', 'Oct': '10', 'Nov': '11', 'Dec': '12'}
DAY_RE = r'<h3>((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d{1,2} \w{3} \d{4})'


def newest_of(u, t=60):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=t) as r:
        h = r.read().decode("utf-8", "replace")
    m = re.search(DAY_RE, h)
    if not m:
        return None, len(h)
    s = m.group(1)
    mm = re.match(r'\w{3}, (\d{1,2}) (\w{3}) (\d{4})', s)
    return "%s-%s-%02d" % (mm.group(3), MONTHS[mm.group(2)], int(mm.group(1))), len(h)


out = {"run_date": "2026-12-07"}
cb = {}
for c in ("cs.CV", "cs.RO", "cs.AI"):
    try:
        d, n = newest_of("https://arxiv.org/list/%s/recent?cb=1207a&show=25" % c)
        cb[c] = {"newest": d, "html_bytes": n}
    except Exception as e:
        cb[c] = {"newest": "ERR", "err": str(e)[:80]}
    time.sleep(6)
out["cb_recent"] = cb

pw = {}
for c in ("cs.CV", "cs.GR", "cs.HC", "cs.MM", "cs.RO", "cs.AI", "eess.IV"):
    try:
        d, n = newest_of("https://arxiv.org/list/%s/pastweek?show=25" % c)
        pw[c] = {"newest": d, "html_bytes": n}
    except Exception as e:
        pw[c] = {"newest": "ERR", "err": str(e)[:80]}
    time.sleep(6)
out["pastweek"] = pw

cr = {}
for c in ("math.AP", "cs.CL", "physics.optics"):
    try:
        d, n = newest_of("https://arxiv.org/list/%s/pastweek?show=25" % c)
        cr[c] = {"newest": d, "html_bytes": n}
    except Exception as e:
        cr[c] = {"newest": "ERR", "err": str(e)[:80]}
    time.sleep(6)
out["cross"] = cr

json.dump(out, io.open("data/probe_listing_1207.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
