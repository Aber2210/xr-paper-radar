# -*- coding: utf-8 -*-
import json, glob, io

S = {}
for f in sorted(glob.glob('data/scores_g*_1215.json')):
    S.update(json.load(open(f, encoding='utf-8')))
json.dump(S, open('data/scores_1215.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('scores', len(S))

s = open('scripts/build_scored_1212.py', encoding='utf-8').read()
s = s.replace('2026-12-12', '2026-12-15').replace('2026-12-11', '2026-12-14').replace('_1212', '_1215').replace('1212', '1215')
s = s.replace('from grade_caliber import assign_grade', 'from grade_caliber import assign_grade\nfrom gate1 import scan_gate1')
i = s.index('# ---------- 门① 同质 ----------')
j = s.index('# ---------- 门② L1 覆盖 ----------')
new = '''# ---------- 门① 同质（统一口径 gate1.py，symmetric title+title_zh） ----------
reg = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
THIS_RUN = sorted({r["batch"] for r in rows})
g1 = scan_gate1(rows, reg, THIS_RUN)
gate1_max = (g1["max_jaccard"], g1["pair"][0], g1["pair"][1])
gate1_pass = g1["pass"]
print("门①", g1["caliber"], "max", gate1_max, "watch", g1["watch_n"], "pass", gate1_pass, "legacy", g1["legacy_asymmetric"]["max_jaccard"])

'''
s = s[:i] + new + s[j:]
old_gate1 = '''    "gate1": {"max_jaccard": gate1_max[0], "pair": [gate1_max[1], gate1_max[2]], "threshold": 0.62,
              "pass": gate1_pass, "top5": [{"j": p[0], "id": p[1], "vs": p[2]} for p in pairs[:5]]},'''
assert old_gate1 in s
s = s.replace(old_gate1, '    "gate1": g1,')
s = s.replace('12-11 组 601 槽位 / 485 唯一；12-12 为周六 skipDays 无公告组；12-10 组复采 7/7 declared==got，无漏跑日',
              '12-14 组 593 槽位 / 490 唯一（周末 12-12/12-13 skipDays 积压 + 周一合并释放）；12-15 组 02:30 未释放；12-11 组复采核验 0 漏网')
open('scripts/build_scored_1215.py', 'w', encoding='utf-8').write(s)
print('written, gate1 ok', 'scan_gate1(rows' in s)
