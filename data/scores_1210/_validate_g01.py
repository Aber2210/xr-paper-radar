import json, re

src = open('data/excerpt_1210/g01.txt', encoding='utf-8').read()
ids = re.findall(r'^### (\S+) \|', src, flags=re.M)
tracks = dict(re.findall(r'^### (\S+) \|.*\n\[caption\] track=(\S+)', src, flags=re.M))
d = json.load(open('data/scores_1210/g01.json', encoding='utf-8'))
keys = ['IMP', 'NOV', 'TEC', 'EXP', 'PER', 'TRL', 'REP']
print('parsed OK, entries =', len(d))
print('ids in file =', len(ids), '| ids match:', set(ids) == set(d.keys()))
ok = True
for i in ids:
    e = d.get(i)
    if e is None:
        print('MISSING', i); ok = False; continue
    if e['track'] != tracks[i]:
        print('TRACK MISMATCH', i, e['track'], tracks[i]); ok = False
    if sorted(e['scores'].keys()) != sorted(keys):
        print('BAD KEYS', i); ok = False
    for k in keys:
        v = e['scores'][k]
        if not (isinstance(v, int) and not isinstance(v, bool) and 1 <= v <= 5):
            print('BAD SCORE', i, k, repr(v)); ok = False
    hits = re.findall(r'(\w+)=(\d)：', e['why'])
    if len(hits) != 7 or [h[0] for h in hits] != keys:
        print('WHY format bad', i, hits); ok = False
    if len(e['zh']) > 30:
        print('ZH too long', i, len(e['zh'])); ok = False
    if len(e['gist']) > 120:
        print('GIST too long', i, len(e['gist'])); ok = False
    avg = sum(e['scores'][k] for k in keys) / 7
    print(i, e['track'], [e['scores'][k] for k in keys], 'avg=%.2f' % avg, 'zhlen=%d gistlen=%d' % (len(e['zh']), len(e['gist'])))
print('extra keys:', set(d) - set(ids))
print('ALL CHECKS PASS' if ok and len(ids) == 11 == len(d) else 'CHECKS FAILED')
