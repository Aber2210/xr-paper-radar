"""2026-12-16 渠道②线上核验：Range 分块下载（防代理截断）→ HTTP 状态 / DATA 内容 / 三计数 / md5。"""
import hashlib
import json
import os
import urllib.request

URL = "https://aber2210.github.io/xr-paper-radar/?cb=1216"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
      "Cache-Control": "no-cache"}

os.chdir(r"D:\Agent\WorkBuddy\Research")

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
print("HTTP", status, "chunks", len(parts), "bytes", len(body))

local = open("web/xr-paper-hub.html", "rb").read()
local_lf = local.replace(b"\r\n", b"\n")
md5_live = hashlib.md5(body).hexdigest()
md5_local_lf = hashlib.md5(local_lf).hexdigest()
print("md5 live", md5_live)
print("md5 local_lf", md5_local_lf, "EQ" if md5_live == md5_local_lf else "DIFF")

txt = body.decode("utf-8", "replace")
print("has id=hub-data:", 'id="hub-data"' in txt, "| has const DATA:", "const DATA" in txt)
i = txt.find('id="hub-data"')
j = txt.find(">", i) + 1
k = txt.find("</script>", j)
data = json.loads(txt[j:k])
reg = sum(1 for line in open("papers/library/registry.jsonl", encoding="utf-8") if line.strip())
notes = len([f for f in os.listdir("papers/notes") if f.endswith(".md")])
daily = len([d for d in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", d))])
for key, val in (("papers", reg), ("notes", notes), ("batches", daily)):
    got = data[key] if isinstance(data.get(key), int) else len(data.get(key) or [])
    print("  DATA.%s=%s vs disk %s -> %s" % (key, got, val, "OK" if got == val else "MISMATCH"))
keys = [c.get("key") or c.get("date") for c in (data.get("batches") or [])]
print("cards", len(keys), "| has 2026-12-16:", "2026-12-16" in keys)
for c in (data.get("batches") or []):
    if (c.get("key") or c.get("date")) == "2026-12-16":
        print("  2026-12-16 card:", {kk: c.get(kk) for kk in ("key", "count", "avg", "max", "refPapers") if kk in c},
              "refPapers len =", len(c.get("refPapers") or []))
