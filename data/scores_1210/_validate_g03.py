import json, re

src = open(r"D:\Agent\WorkBuddy\Research\data\excerpt_1210\g03.txt", encoding="utf-8").read()
ids = re.findall(r"^### (\S+) \|", src, re.M)
tracks = dict(re.findall(r"^### (\S+) \|.*\n\[caption\] track=(\S+)", src, re.M))
d = json.load(open(r"D:\Agent\WorkBuddy\Research\data\scores_1210\g03.json", encoding="utf-8"))

KEYS = ["IMP", "NOV", "TEC", "EXP", "PER", "TRL", "REP"]
ok = True
print("json parse: OK")
print("papers in txt: %d | in json: %d" % (len(ids), len(d)))
print("ids match: %s" % ("yes" if set(ids) == set(d) else "NO %s" % (set(ids) ^ set(d))))
for i in ids:
    e = d[i]; s = e["scores"]
    if sorted(s) != sorted(KEYS):
        ok = False; print("score keys bad", i, sorted(s))
    for k, v in s.items():
        if not (isinstance(v, int) and 1 <= v <= 5):
            ok = False; print("bad value", i, k, v)
    if e["track"] != tracks[i]:
        ok = False; print("track mismatch", i, e["track"], tracks[i])
    miss = [k for k in KEYS if k + "=" not in e["why"]]
    if miss:
        ok = False; print("why missing", i, miss)
    if len(e["zh"]) > 30:
        ok = False; print("zh too long", i, len(e["zh"]))
    if len(e["gist"]) > 120:
        ok = False; print("gist too long", i, len(e["gist"]))
    print("  %s track=%s sum=%d" % (i, e["track"], sum(s.values())))

print("values/track/why/length checks: %s" % ("PASS" if ok else "FAIL"))
allv = [v for e in d.values() for v in e["scores"].values()]
means = {i: sum(e["scores"].values()) / 7 for i, e in d.items()}
print("score range %d-%d | mean %.2f | count(mean>=4.5)=%d" % (
    min(allv), max(allv), sum(allv) / len(allv), sum(1 for m in means.values() if m >= 4.5)))
print("n = %d" % len(d))
