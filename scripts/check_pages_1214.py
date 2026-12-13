"""2026-12-14 线上页面核验：HTTP 200 / 含 const DATA / 三计数 / 与本地 LF 归一化版 md5 对比。"""
import hashlib, json, os, urllib.request

URL = "https://aber2210.github.io/xr-paper-radar/"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",
      "Cache-Control": "no-cache"}

os.chdir(r"D:\Agent\WorkBuddy\Research")

req = urllib.request.Request(URL, headers=UA)
with urllib.request.urlopen(req, timeout=180) as r:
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
print("has const DATA:", "const DATA" in txt)
i = txt.find("const DATA")
j = txt.find("{", i)
data, _ = json.JSONDecoder().raw_decode(txt[j:])
reg = sum(1 for l in open("papers/library/registry.jsonl", encoding="utf-8") if l.strip())
notes = len([f for f in os.listdir("papers/notes") if f.endswith(".md")])
daily = len([d for d in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", d))])
for k, v in (("papers", reg), ("notes", notes), ("batches", daily)):
    got = data[k] if isinstance(data.get(k), int) else len(data.get(k) or [])
    print("  DATA.%s=%s vs disk %s -> %s" % (k, got, v, "OK" if got == v else "MISMATCH"))
keys = [c.get("key") or c.get("date") for c in (data.get("daily") or [])]
print("cards", len(keys), "| has 2026-12-14:", "2026-12-14" in keys)
for c in (data.get("daily") or []):
    if (c.get("key") or c.get("date")) == "2026-12-14":
        print("  2026-12-14 card:", {kk: c.get(kk) for kk in ("key", "count", "avg", "max", "refPapers") if kk in c})
        if "refPapers" in c:
            print("  refPapers len =", len(c.get("refPapers") or []))
