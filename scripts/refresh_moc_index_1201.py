# -*- coding: utf-8 -*-
"""刷新 papers/MOC/MOC-总索引.md 到 2026-12-01 批次（定点替换 + 追加，不重写全文）。

做四件事：
  1) 头部「累计 / 跨度」与 registry 对齐，并追加 12-01 批次计数；
  2) 在 2026-11-30 状态注记后插入 2026-12-01 状态注记（公告日≠拉取日 + 积压窗口、三关数值、
     证据等级、剔除原因、残差复核、cross 说明）；
  3) 刷新「一、速查入口」四行；
  4) 「批次索引」表追加 2 行 + 文末追加 2 个 Top10 明细段。
自检：明细段必须能在批次表找到对应行；历史遗留 2 处不匹配列入白名单。
"""
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(ROOT)
P = 'papers/MOC/MOC-总索引.md'
D = json.load(open('data/scored_1201.json', encoding='utf-8'))
G = json.load(open('data/gates_1201.json', encoding='utf-8'))
RES = json.load(open('data/residual_1201.json', encoding='utf-8'))
REJ = json.load(open('data/rejected_1201.json', encoding='utf-8'))
AUD = json.load(open('data/audit_1201_days.json', encoding='utf-8'))
MAN = json.load(open('data/fulltext/_manifest.json', encoding='utf-8'))
g1, g2, g3 = G['gate1'], G['gate2'], G['gate3']
SLOTS, UNIQ = G['audit']['announce_slots'], G['audit']['announce_unique']

MAIN = [p for p in D if not p['batch'].startswith('backfill')]
BF = [p for p in D if p['batch'].startswith('backfill')]
TOP = [p for p in MAIN if p['id'] in G['top10']]
TOP.sort(key=lambda r: (-r['value'], -r['scores']['IMP'], -r['scores']['NOV'], r['id']))
BF.sort(key=lambda r: (-r['value'], -r['scores']['IMP'], -r['scores']['NOV'], r['id']))
GRM = {}
for p in MAIN:
    GRM[p['grade']] = GRM.get(p['grade'], 0) + 1
GRB = {}
for p in BF:
    GRB[p['grade']] = GRB.get(p['grade'], 0) + 1
N_KW = sum(1 for p in MAIN if p.get('recall') == 'KW')
N_TE = sum(1 for p in MAIN if str(p.get('recall', '')).startswith('TITLE_EXTRA'))
N_RES = sum(1 for p in MAIN if p.get('recall') == 'RESIDUAL_ADOPT')
from collections import Counter
REJ_TOP = '、'.join('%s %d' % (k, v) for k, v in Counter(REJ.values()).most_common())

reg = sum(1 for line in open('papers/library/registry.jsonl', encoding='utf-8') if line.strip())
notes = len([f for f in os.listdir('papers/notes') if f.endswith('.md')])
daily = len([d for d in os.listdir('papers/daily') if os.path.isdir(os.path.join('papers/daily', d))])
moc = len([f for f in os.listdir('papers/MOC') if f.endswith('.md')])
chars = [MAN[p['id']]['chars'] for p in D]

txt = open(P, encoding='utf-8').read()
ls = txt.split('\n')
orig_len = len(ls)

# ---------- 1) 头部计数 ----------
assert '累计 **1,332 篇**' in ls[3], ls[3][:120]
ls[3] = ls[3].replace('累计 **1,332 篇**', '累计 **%s 篇**' % format(reg, ','))
ls[3] = ls[3].replace('跨度 2026-09-15 ~ 2026-11-27', '跨度 2026-09-15 ~ 2026-12-01')
assert ls[3].rstrip().endswith('本批无 S）**。'), ls[3][-60:]
ls[3] = ls[3].rstrip()[:-1] + (
    ' **2026-12-01 周二处理 11-30 公告批次（主批 62 篇 = 49 新 + 13 残差采纳，S3/A38/B14/C7 + '
    'backfill-1201 补录 5 篇 A3/C2，门③ 4.57 vs 4.465 / margin +0.105、blockbuster=true，本批授 3 个 S）**。')

# ---------- 2) 状态注记 ----------
NOTE = (
 '> **状态注记（2026-12-01）**：周二 02:30，处理 **2026-11-30（周一）公告批次**（公告日≠拉取日，诚实口径）。'
 '**积压窗口**：11-27（周五）公告组**连续 3 日未释放**（11-28 / 11-29 / 11-30 三次运行均为状态日，'
 'listing 的 11-27 组 `declared=None / got=0`），其积压与 11-30 组**一次性合并释放**——'
 '**%s 槽位 / %s 篇唯一**（跨列表重复 %s 条；CV 410 / GR 17 / HC 31 / MM 8 / RO 177 / AI 410 / IV 27，逐分类 declared=got）。'
 '这是本调度单批处理过的**最大公告组**（前纪录为 11-25 组 695 槽位），也是首次出现「周五组 + 周一组合并释放」。'
 '**提交日分布**（API `published`，RSS 的 `pubDate` 是公告时间戳不可当提交日用）：'
 '11-27×23 / 11-26×19 / 11-30×13 / 11-25×5 / 11-19×1 / 10-30×1 —— 主体是周五提交，11-28/29 周末无提交。'
 '**上一公告组复核**：11-26 组 695 槽位复采逐分类 `declared=got`（cs.CV 288/288 含 `skip=500` 后补采 198 条；'
 'cs.AI 248/248；cs.RO 109/109），未入馆 **513 篇**与 11-27 批记录 ID 集合逐篇一致、'
 '本批 KW/扩展词命中**交集 0** → **0 漏网**。'
 '**数据源**：RSS 7 分类 `--no-filter` 去重 **1,348 条**（`WROTE=1348`、`OK_CATS=7/7`），'
 '**listing %s 篇 100%% 被 RSS 覆盖（缺收 0）**、摘要覆盖率 **1.0000** → 免 API `id_list` 枚举；'
 'API 仅用于 54 篇提交日核验。'
 '**召回三层**：摘要级 KW **108** + 标题级扩展词补扫 **33** = **141 篇** → 逐篇核摘要剔 **92 篇**'
 '（8 条带词边界正则归因：%s）→ **49 篇**（KW %d + 扩展词 %d）；**第 3.5 步残差复核**'
 '（`data/residual_1201.json`，755 条逐条判定落 `verdicts.jsonl`）扫描 **%d 条**、判 **%d 条**（**%.2f%%**，'
 '低于 11-27 批的 5.71%%）、**采纳 %d 篇**（全部另跑全文抓取与评分，清单未直接并库）→ **主批 62 篇**。'
 '**backfill**：11-30 公告 RSS 中 `replace` 类 XR 命中 45 篇 → 二筛取 **5 篇**（首发 2025-03-03 ~ 2026-10-20；'
 '2610.27690 NeoWorld-3 以 4.50 为最高，按口径仍记 A）。'
 '**全文**：67 篇串行 3 s/篇 → **67 L0 / FULL、零降级**（最近一次真实降级是 11-27 批 2611.33313 L1/PARTIAL）；'
 '字符 %s–%s。'
 '**三关**：门① max Jaccard **%.3f**（%s vs 库内 %s）；'
 '门② 纯值 Top10 覆盖 **%d 赛道**（%s）→ **未回补、一次通过**，全批 %d 赛道全覆盖；'
 '门③ 当日最高 **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（半开窗口 [%s, %s)、**%d 条入窗**、'
 '按 batch 剔除 `%s`、现算）→ **margin %+.3f ≥ 0.05**，`heavy_day_raw=%s`、`blockbuster=%s`、'
 '**授 3 个 S**（2611.36099 4.57 / 2611.36991 4.35 / 2611.36476 4.30）。'
 '这是 2026-11-17 引入 blockbuster 口径以来**第二次**成立（首次为 11-26 批 margin +0.138）；'
 '**基线已从 4.432 → 4.459 → 4.465 连续上移**（库内三个 4.57 锚点 2611.06817 / 2611.11169 / 2611.32198），'
 '重磅日门槛随库增长而抬高，需在后续批次持续记录。'
 '**cross 说明**：主批含 8 篇 `cross`（首次进入某分类、非库内 v2 再公告），其中 Top10 第 4 名 '
 '2611.35007 提交日为 **11-19**、2611.34997 为 **10-30**（C 级），阅读时须区分公告日与首发日。'
 'OUTDATED / SUPERSEDED **0**。'
 '主批 **%d S / %d A / %d B / %d C**（C 级 %d 篇仅入馆不写笔记）；'
 'backfill-1201 **%d 篇 %d A / %d C**（最高 4.50，按口径不评 S、不参与重磅日判定）。'
 'registry 1,332 → **%s**（+67，备份 `registry.jsonl.bak-20261201`）；原子笔记 **%d**、daily **%d**、MOC **%d**。\n' % (
     format(SLOTS, ','), format(UNIQ, ','), format(SLOTS - UNIQ, ','),
     format(UNIQ, ','), REJ_TOP, N_KW, N_TE,
     RES['n_scanned'], RES['n_flagged'], RES['rate'] * 100, N_RES,
     format(min(chars), ','), format(max(chars), ','),
     g1['max_jaccard'], g1['pair'][0], g1['pair'][1], g2['n_tracks'],
     '、'.join('%s×%d' % (k, v) for k, v in g2['top10_tracks'].items()), len(g2['all_batch_tracks']),
     g3['today_max'], g3['base'], g3['window_lo'], g3['window_hi'], g3['window_n'],
     '、'.join(g3['this_run_batches_excluded']), g3['margin'], g3['heavy_day_raw'], g3['blockbuster'],
     GRM.get('S', 0), GRM.get('A', 0), GRM.get('B', 0), GRM.get('C', 0),
     len([p for p in MAIN if p['grade'] == 'C']),
     len(BF), GRB.get('A', 0), GRB.get('C', 0),
     format(reg, ','), notes, daily, moc))
idx = [i for i, line in enumerate(ls) if line.startswith('> **状态注记（2026-11-30）**')]
assert len(idx) == 1, idx
ls.insert(idx[0] + 1, NOTE)


# ---------- 3) 速查入口 ----------
def sub1(old, new):
    global txt
    i = '\n'.join(ls)
    assert i.count(old) == 1, ('速查入口锚点不唯一/未找到', old[:60], i.count(old))
    ls[:] = i.replace(old, new).split('\n')


sub1('| 最新一期 | [MOC · 2026-11-27](./MOC-2026-11-27.md) |',
     '| 最新一期 | [MOC · 2026-12-01](./MOC-2026-12-01.md) |')
sub1('| 上一期 | [MOC · 2026-11-26](./MOC-2026-11-26.md) |',
     '| 上一期 | [MOC · 2026-11-27](./MOC-2026-11-27.md) |')
sub1('| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 954 篇） |',
     '| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |' % notes)
old_run = [line for line in ls if line.startswith('| 最新运行状态 |')][0]
new_run = ('| 最新运行状态 | [运行报告 2026-12-01](../../reports/XR-Daily-Report-2026-12-01.md)'
           '（**11-30 周一公告批次，合并 11-27 周五积压组：主批 62 篇（49 新 + 13 残差采纳）+ backfill 5 篇**'
           ' = S3/A38/B14/C7 与 A3/C2；**重磅日授 3 个 S**，门③ **4.57 > 4.465（margin +0.105、blockbuster=true）**；'
           '公告日≠拉取日；listing **1,080 槽位 / 896 篇唯一**、RSS 1,348 条 100% 覆盖（缺收 0）→ 免 id_list；'
           'KW 108 + 标题补扫 33 = 141 → 剔 92 → 49，残差 755 判 13（1.72%）采纳 13 → 62；'
           '全文 67 篇 **L0/FULL 零降级**；Top10 覆盖 **6 赛道、未回补**；'
           '11-26 组复采 513 篇未入馆、命中交集 0 → 0 漏网）'
           '｜上一期 [运行报告 2026-11-27](../../reports/XR-Daily-Report-2026-11-27.md)'
           '（11-26 公告批次 55 + 8 篇，门③ 4.35 < 4.459 / margin −0.109，无 S）'
           '｜最新真实批次 [MOC 2026-12-01](./MOC-2026-12-01.md) |')
sub1(old_run, new_run)

# ---------- 4) 批次索引 + 明细段 ----------
ROW_MAIN = (
 '| 2026-12-01 | [MOC-2026-12-01](./MOC-2026-12-01.md) | XR 62（Top10 实数 10）· 3S/38A/14B/7C · '
 '**重磅日（授 3 S，门③ 4.57 > 4.465，margin +0.105、blockbuster=true）** | '
 '11-30 周一公告批次（合并 11-27 周五积压组）真新提交 49 + 残差采纳 13 = 62 篇'
 '（提交日 11-27×23 / 11-26×19 / 11-30×13 / 11-25×5 / 11-19×1 / 10-30×1）；'
 'listing 1,080 槽位 / 896 唯一、RSS 1,348 条缺收 0 → 免 id_list；'
 'KW 108 + 标题补扫 33 = 141 → 剔 92 → 49，残差 755 判 13（1.72%）采纳 13 → 62；'
 '全文 67 L0/FULL 零降级；门② 6 赛道未回补 |')
ROW_BF = (
 '| backfill-1201 | [MOC-backfill-1201](./MOC-backfill-1201.md) | 补录 5（3A/2C）· 非当日新提交 | '
 '11-30 公告 RSS 混入 `replace` 再公告 5 篇（首发 2025-03-03 ~ 2026-10-20）；'
 '最高 2610.27690 NeoWorld-3 4.50（达 S 线仍记 A）；按口径不评 S、不参与当日重磅日判定 |')
anchor = [i for i, line in enumerate(ls) if line.startswith('| 2026-11-30 |')]
assert len(anchor) == 1, anchor
ls.insert(anchor[0] + 1, ROW_BF)
ls.insert(anchor[0] + 1, ROW_MAIN)

DET = ['', '### 2026-12-01 新增（Top10 实数 10 篇：3 S / 7 A，重磅日）', '',
       '> 11-30（周一）公告批次，公告日≠拉取日（拉取 12-01 02:30）。11-27 周五组连续 3 日未释放，'
       '其积压与 11-30 组合并释放（1,080 槽位 / 896 唯一，提交日 11-27×23 / 11-26×19 / 11-30×13 / 11-25×5）。'
       '门③ 现算 **4.57 vs 4.465**（615 条入窗、剔除本批两批）→ `heavy_day_raw=true`、`blockbuster=true`，'
       '**授 3 个 S**（4.57 / 4.35 / 4.30）。门② 纯值 Top10 覆盖 **6 赛道，未回补**。'
       '主批 62 篇 3S/38A/14B/7C（7 篇 C 级仅入馆不写笔记）；全文 67 篇 **L0/FULL 零降级**。', '',
       '| # | 论文 | 赛道 | 分值 | 等级 | 证据 |', '|---:|---|---|---:|---|---|']
for i, p in enumerate(TOP, 1):
    DET.append('| %d | %s | %s | %.2f | %s | %s |' % (
        i, p['title_zh'], p['track'], p['value'], p['grade'], p['evidence']))
DET += ['', '### backfill-1201 补录（5 篇：3 A / 2 C，非当日新提交）', '',
        '> 11-30 公告 RSS 混入的 `replace` 类旧稿再公告 5 篇，首次入馆。首发 2025-03-03 ~ 2026-10-20。'
        '单独编号，不参与当日重磅日判定；按口径不评 S——最高 2610.27690（NeoWorld-3，4.50）'
        '即使计入主批也不改变当日最高 4.57，重磅日结论不变。', '',
        '| # | 论文 | 赛道 | 分值 | 等级 | 证据 |', '|---:|---|---|---:|---|---|']
for i, p in enumerate(BF, 1):
    DET.append('| %d | %s | %s | %.2f | %s | %s |' % (
        i, p['title_zh'], p['track'], p['value'], p['grade'], p['evidence']))
DET.append('')

while ls and ls[-1].strip() == '':
    ls.pop()
ls += DET

out = '\n'.join(ls)
if not out.endswith('\n'):
    out += '\n'
open(P, 'w', encoding='utf-8').write(out)

# ---------- 自检 ----------
ls2 = open(P, encoding='utf-8').read().split('\n')
i_tab = [i for i, line in enumerate(ls2) if line.startswith('## 批次索引（全量）')][0]
i_det = max(i for i, line in enumerate(ls2) if line.startswith('### 2026-10-02 窗口新增'))
keys = set()
for line in ls2[i_tab:i_det]:
    if line.startswith('| ') and '[MOC-' in line:
        keys.add(re.match(r'\| ([^|]+?) \|', line).group(1).strip())
missing = []
n_det = 0
for line in ls2[i_det:]:
    if not line.startswith('### '):
        continue
    n_det += 1
    m = re.match(r'(backfill-[\d\-]+|\d{4}-\d{2}-\d{2})', line[4:])
    k = m.group(1) if m else None
    if k not in keys:
        missing.append(k)
WHITELIST = {'2026-10-07', 'backfill-2603-2609'}
unexplained = [k for k in missing if k not in WHITELIST]
print('rows(linked) %d | detail sections %d | new rows 2 | new sections 2' % (len(keys), n_det))
print('明细段未在批次表找到行：%s（白名单历史遗留除外：%s）' % (missing, sorted(WHITELIST & set(missing))))
assert not unexplained, ('新增明细段缺少批次表行', unexplained)
for need in ('2026-12-01', 'backfill-1201'):
    assert need in keys, need
assert 'MOC · 2026-12-01' in out and '现有 %d 篇' % notes in out
assert '累计 **%s 篇**' % format(reg, ',') in out
assert '0 漏网' in out
print('MOC 总索引刷新完成：行数 %d -> %d；registry %d / notes %d / daily %d / moc %d' % (
    orig_len, len(ls2), reg, notes, daily, moc))
