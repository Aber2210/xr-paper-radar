"""2026-12-16 渠道③发布产物核验：内容计数、DATA 段长度、批次卡与平台注入差异。"""
import json
import os
import re

os.chdir(r"D:\Agent\WorkBuddy\Research")

local = open("web/xr-paper-hub.html", "rb").read()
art = open(r"D:\Agent\.tmp\page_1216_artifact.html", "rb").read()
lt = local.decode("utf-8")
at = art.decode("utf-8")
print("local bytes", len(local), "artifact bytes", len(art), "diff", len(art) - len(local))


def data_json(t):
    i = t.find('id="hub-data"')
    j = t.find(">", i) + 1
    k = t.find("</script>", j)
    seg = t[j:k]
    return json.loads(seg), len(seg)


ld, ll = data_json(lt)
ad, al = data_json(at)
print("DATA seg len local", ll, "artifact", al, "diff", al - ll)

reg = sum(1 for line in open("papers/library/registry.jsonl", encoding="utf-8") if line.strip())
notes = len([f for f in os.listdir("papers/notes") if f.endswith(".md")])
daily = len([d for d in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", d))])
for k, v in (("papers", reg), ("notes", notes), ("batches", daily)):
    lv = len(ld[k]) if isinstance(ld[k], list) else ld[k]
    av = len(ad[k]) if isinstance(ad[k], list) else ad[k]
    print("  %s local=%s artifact=%s disk=%s -> %s" % (k, lv, av, v, "OK" if (lv == av == v) else "MISMATCH"))

keys = [c.get("key") or c.get("date") for c in (ad.get("batches") or [])]
print("cards", len(keys), "| has 2026-12-16:", "2026-12-16" in keys)
for c in (ad.get("batches") or []):
    if (c.get("key") or c.get("date")) == "2026-12-16":
        print("  2026-12-16 card:", {kk: c.get(kk) for kk in ("key", "count", "avg", "max", "refPapers") if kk in c})

# 平台注入属性差异定位（双引号拆分比较）
la = re.findall(r'<[^>]+>', lt)
aa = re.findall(r'<[^>]+>', at)
diffs = [(x, y) for x, y in zip(la, aa) if x != y]
print("tag count local", len(la), "artifact", len(aa), "differing tags", len(diffs))
for x, y in diffs[:6]:
    print("  local:", x[:160])
    print("  art  :", y[:220])
print("DATA equal:", ld == ad)
