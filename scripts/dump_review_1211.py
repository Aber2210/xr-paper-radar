# -*- coding: utf-8 -*-
"""把 XR 候选池 + COOCC 负向挡下条目导出为可通读的清单（标题 + 摘要前两句）。"""
import json, re

pool = json.load(open('data/xr_pool_1211.json', encoding='utf-8'))
drop = json.load(open('data/coocc_dropped_1211.json', encoding='utf-8'))


def first2(a):
    a = re.sub(r'\s+', ' ', a).strip()
    s = re.split(r'(?<=\.)\s+', a)
    return ' '.join(s[:2])[:420]


lines = []
for p, v in sorted(pool.items()):
    lines.append(f"{p} [{v['cat']}|{v['announce']}|{v['recall'].split(':')[0]}] {v['title']}\n    {first2(v['abstract'])}")
lines.append('\n=== COOCC 负向挡下 ===')
for p, v in sorted(drop.items()):
    lines.append(f"{p} {v['why']} {v.get('broad')} {v.get('neg','')} {v['title']}")
open('data/_review_1211.txt', 'w', encoding='utf-8').write('\n'.join(lines))
print('lines', len(lines))
