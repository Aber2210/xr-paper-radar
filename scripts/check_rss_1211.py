# -*- coding: utf-8 -*-
"""RSS 新鲜度与 published 分布核查（12-11 批次）。"""
import json, collections, os

cur = [json.loads(l) for l in open('data/raw/2026-12-11_all.jsonl', encoding='utf-8') if l.strip()]
print('cur', len(cur))
print('published dist', collections.Counter(r['published'][:10] for r in cur).most_common(5))
print('announce dist', collections.Counter(
    (__import__('re').search(r'Announce Type:\s*(\w+)', r.get('abstract', '')) or [None, 'NA'])[1]
    if __import__('re').search(r'Announce Type:\s*(\w+)', r.get('abstract', '')) else 'NA'
    for r in cur).most_common(6))

prev_path = 'data/raw/2026-12-10_all.jsonl'
if os.path.exists(prev_path):
    prev = {json.loads(l)['base_id'] for l in open(prev_path, encoding='utf-8') if l.strip()}
    curs = {r['base_id'] for r in cur}
    print(f'prev {len(prev)} | cur_only {len(curs - prev)} | prev_only {len(prev - curs)} | overlap {len(curs & prev)}')
