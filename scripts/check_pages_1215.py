"""2026-12-15 渠道②线上核验：HTTP 200 / DATA 内容 / 三计数 / 与本地 LF 归一化 md5 对比。"""
import hashlib
import json
import os
import urllib.request

URL = "https://aber2210.github.io/xr-paper-radar/?cb=1215"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
      "Cache-Control": "no-cache"}

os.chdir(r"D:\Agent\WorkBuddy\Research")

req = urllib.request.Request(URL, headers=UA)
with urllib.request.urlopen(req, timeout=300) as r:
    status = r.status
    body = r.read()
print("HTTP", status, "bytes", len(body))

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
print("cards", len(keys), "| has 2026-12-15:", "2026-12-15" in keys)
for c in (data.get("batches") or []):
    if (c.get("key") or c.get("date")) == "2026-12-15":
        print("  2026-12-15 card:", {kk: c.get(kk) for kk in ("key", "count", "avg", "max", "refPapers") if kk in c},
              "refPapers len =", len(c.get("refPapers") or []))
