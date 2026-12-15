    
import io
s = io.open('scripts/make_excerpt_1215.py', encoding='utf-8').read()
s = s.replace('2026-12-15 评分阶段：生成紧凑证据摘录（每篇 <= ~7000 字符）并分成 4 组。',
              '2026-12-16 评分阶段：生成紧凑证据摘录（主批 81 + backfill 9 = 90 篇）并分组。')
s = s.replace('data/cand_1215.json', 'data/cand_1216.json')
s = s.replace('data/excerpt_1215', 'data/excerpt_1216')
s = s.replace('scripts/make_excerpt_1215.py', 'scripts/make_excerpt_1216.py')
s = s.replace('''cand = json.load(io.open("data/cand_1216.json", encoding="utf-8"))''',
'''cand = json.load(io.open("data/cand_1216.json", encoding="utf-8"))
_bf = json.load(io.open("data/backfill_pool_1216.json", encoding="utf-8"))
_TR = {"三维表征与渲染": "神经渲染", "空间感知与建图定位": "重建与SLAM", "生成与世界模型": "内容生成",
       "人机交互与界面": "空间计算与UI", "化身与人体": "化身与人体", "感知与认知": "感知与认知",
       "器件触觉与系统": "触觉与多模态", "评测与数据": "评估与数据集"}
for _k, _v in _bf.items():
    _v = dict(_v)
    _v["track"] = _TR[_v["l1"]]
    _v["announce"] = "replace"
    cand[_k] = _v''')
io.open('scripts/make_excerpt_1216.py', 'w', encoding='utf-8').write(s)
print('ok')
