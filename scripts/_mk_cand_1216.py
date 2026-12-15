    
import io
s = io.open('scripts/build_cand_1215.py', encoding='utf-8').read()
s = s.replace('2026-12-15 候选池定稿：keep 39 → data/cand_1215.json', '2026-12-16 候选池定稿：keep 81（主池 58 + 残差采纳 23）→ data/cand_1216.json')
s = s.replace('data/xr_pool_1215_keep.json', 'data/xr_pool_1216_keep.json')
s = s.replace('data/cand_1215.json', 'data/cand_1216.json')
io.open('scripts/build_cand_1216.py', 'w', encoding='utf-8').write(s)
print('ok')
