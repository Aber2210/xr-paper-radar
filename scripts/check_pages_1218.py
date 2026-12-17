"""2026-12-18 渠道②线上核验：Range 分块下载（防代理截断）→ HTTP 状态 / DATA 内容 / 三计数 / 归一化 md5。"""
import hashlib
import json
import os
import re
import urllib.request

URL = "https://aber2210.github.io/xr-paper-radar/?cb=1218"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
      "Cache-Control": "no-cache"}

os.chdir(r"D:\Agent\WorkBuddy\Research")
OUT = r"D:\Agent\.tmp\pages_1218_live.html"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

CHUNK = 1 << 20
parts = []
start = 0
status = None
while True:
    hdr = dict(UA)
    hdr["Range"] = "bytes=%d-%d" % (start, start + CHUNK - 1)
    req = urllib.request.Request(URL, headers=hdr)
    with urllib.request.urlopen(req, timeout=300) as r:
        status = r.status
        b = r.read()
    if not b:
        break
    parts.append(b)
    start += len(b)
    total = r.headers.get("Content-Range")
    if total is None and len(b) < CHUNK:
        break
    if total and total.endswith("/%d" % start):
        break
    if len(b) < CHUNK:
        break
body = b"".join(parts)
open(OUT, "wb").write(body)
print("HTTP", status, "chunks", len(parts), "bytes", len(body))

local = open("web/xr-paper-hub.html", "rb").read()
local_lf = local.replace(b"\r\n", b"\n")
body_lf = body.replace(b"\r\n", b"\n")


def norm(x):
    return re.sub(rb'"generated":"[^"]*"', b'"generated":"<NORM>"', x)


md5_live = hashlib.md5(norm(body_lf)).hexdigest()
md5_local = hashlib.md5(norm(local_lf)).hexdigest()
print("bytes local", len(local), "live", len(body), "equal_raw", len(local) == len(body))
print("md5 norm live", md5_live)
print("md5 norm local", md5_local, "EQ" if md5_live == md5_local else "DIFF")

txt = body.decode("utf-8", "replace")
print("has id=hub-data:", 'id="hub-data"' in txt, "| has const DATA:", "const DATA" in txt)
i = txt.find('id="hub-data"')
j = txt.find(">", i) + 1
k = txt.find("</script>", j)
data = json.loads(txt[j:k])
reg = sum(1 for line in open("papers/library/registry.jsonl", encoding="utf-8") if line.strip())
notes = len([f for f in os.listdir("papers/notes") if f.endswith(".md")])
daily = len([d for d in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", d))])
ok = True
for key, val in (("papers", reg), ("notes", notes), ("batches", daily)):
    got = data[key] if isinstance(data.get(key), int) else len(data.get(key) or [])
    good = got == val
    ok = ok and good
    print("  DATA.%s=%s vs disk %s -> %s" % (key, got, val, "OK" if good else "MISMATCH"))
keys = [c.get("key") or c.get("date") for c in (data.get("batches") or [])]
print("cards", len(keys), "| has 2026-12-18:", "2026-12-18" in keys, "| has backfill-1218:", "backfill-1218" in keys)
for c in (data.get("batches") or []):
    kk = c.get("key") or c.get("date")
    if kk in ("2026-12-18", "backfill-1218"):
        print("  card", kk, {x: c.get(x) for x in ("key", "count", "avg", "max", "refPapers") if x in c},
              "refPapers len =", len(c.get("refPapers") or []),
              "grades =", c.get("grades"))
print("VERDICT:", "PASS" if (ok and md5_live == md5_local and "2026-12-18" in keys and "backfill-1218" in keys) else "FAIL")
