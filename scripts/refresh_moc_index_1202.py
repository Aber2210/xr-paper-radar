# -*- coding: utf-8 -*-
"""刷新 papers/MOC/MOC-总索引.md 到 2026-12-02 批次（定点替换 + 追加，不重写全文）。

做四件事：
  1) 头部「累计 / 跨度」与 registry 对齐，并追加 12-02 批次计数；
  2) 在 2026-12-01 状态注记后插入 2026-12-02 状态注记（公告日≠拉取日、单日组、三关数值、
     证据等级、剔除原因、残差复核、cross 说明、TRL 校准披露）；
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
D = json.load(open('data/scored_1202.json', encoding='utf-8'))
G = json.load(open('data/gates_1202.json', encoding='utf-8'))
RES = json.load(open('data/residual_1202.json', encoding='utf-8'))
REJ = json.load(open('data/rejected_1202_labeled.json', encoding='utf-8'))
MAN = json.load(open('data/fulltext/_manifest.json', encoding='utf-8'))
g1, g2, g3 = G['gate1'], G['gate2'], G['gate3']
SLOTS, UNIQ = G['audit']['announce_slots'], G['audit']['announce_unique']

MAIN = [p for p in D if not p['batch'].startswith('backfill')]
BF = [p for p in D if p['batch'].startswith('backfill')]
TOP = [p for p in MAIN if p['id'] in G['top10']]
TOP.sort(key=lambda r: (-r['value'], -r['scores']['IMP'], -r['scores']['NOV'], r['id']))
BF.sort(key=lambda r: (-r['value'], -r['scores']['IMP'], -r['scores']['NOV'], r['id']))
GRM, GRB = {}, {}
for p in MAIN:
    GRM[p['grade']] = GRM.get(p['grade'], 0) + 1
for p in BF:
    GRB[p['grade']] = GRB.get(p['grade'], 0) + 1
N_KW = sum(1 for p in MAIN if p.get('recall') == 'KW')
N_TE = sum(1 for p in MAIN if str(p.get('recall', '')).startswith('TITLE_EXTRA'))
N_RES = sum(1 for p in MAIN if p.get('recall') == 'RESIDUAL_ADOPT')
from collections import Counter
REJ_TOP = '、'.join('%s %d' % (k, v) for k, v in Counter(x['reason'] for x in REJ.values()).most_common())

reg = sum(1 for line in open('papers/library/registry.jsonl', encoding='utf-8') if line.strip())
notes = len([f for f in os.listdir('papers/notes') if f.endswith('.md')])
daily = len([d for d in os.listdir('papers/daily') if os.path.isdir(os.path.join('papers/daily', d))])
moc = len([f for f in os.listdir('papers/MOC') if f.endswith('.md')])
chars = [MAN[p['id']]['chars'] for p in D]

txt = open(P, encoding='utf-8').read()
ls = txt.split('\n')
orig_len = len(ls)

# ---------- 1) 头部计数 ----------
assert '累计 **1,399 篇**' in ls[3], ls[3][:120]
ls[3] = ls[3].replace('累计 **1,399 篇**', '累计 **%s 篇**' % format(reg, ','))
ls[3] = ls[3].replace('跨度 2026-09-15 ~ 2026-12-01', '跨度 2026-09-15 ~ 2026-12-02')
assert ls[3].rstrip().endswith('，本批授 3 个 S）**。'), ls[3][-60:]
ls[3] = ls[3].rstrip()[:-1] + (
    ' **2026-12-02 周三处理 12-01 公告批次（12-02 组未释放，单日组；主批 79 篇 = 61 新 + 18 残差采纳，'
    'A36/B31/C12 + backfill-1202 补录 5 篇 A2/B3，门③ 4.08 vs 4.497 / margin −0.417、blockbuster=false，'
    '本批无 S）**。')

# ---------- 2) 状态注记 ----------
NOTE = (
 '> **状态注记（2026-12-02）**：周三 02:30，处理 **2026-12-01（周二）公告批次**（公告日≠拉取日，诚实口径）。'
 '**单日组**：12-02 公告组尚未释放（arXiv 公告在 08:00 北京时间前后完成），'
 'listing 12-02 组 `declared=None / got=0`，7 分类最新公告日均为 12-01 —— '
 '**%s 槽位 / %s 篇唯一**（跨列表重复 %s 条；CV 576 / GR 19 / HC 51 / MM 6 / RO 274 / AI 600 / IV 16，'
 '逐分类 declared=got；cs.CV `skip=500 merged=76 total=576/576`、cs.AI `merged=100 total=600/600`）。'
 '与 11-30/12-01 两批（11-27 周五组跳空后与 11-30 组合并释放）性质不同：本批**不含积压**，'
 '因此分数天花板与窗口密度都低于前两批。'
 '**上一公告组复核**：11-30 合并组 896 篇唯一、registry 已含 62 篇、未入馆 **834 篇**，'
 '用 11-30/12-01/12-02 三份 RSS 合并补摘要，覆盖率 **1.0000**；XR 命中 **92 篇全部落在上批处置集合**'
 '（`data/missed_xr_1202.json` → `leak: []`）→ **0 漏网**。'
 '**对账告警**：cs.CV / cs.AI 的 `prev dec=None got=0`（PREV_DAY=11-30）属窗口错位（11-30 合并组槽位记在 12-01 组），'
 '`ok_cats=7/7` 故 audit exit 0，结论有效。'
 '**数据源**：RSS 7 分类 `--no-filter` 去重 **1,738 条**（`WROTE=1738`、`OK_CATS=7/7`；'
 '公告类型 new 896 / replace 497 / cross 345），**listing 1,241 篇 100%% 被 RSS 覆盖（缺收 0）** → 免 API `id_list`；'
 'API 探针 200，cs.CV 在 [11-29, 12-03) 共 374 条、最新 `<published>` = 2026-11-30T18:59Z。'
 '**召回三层**：摘要级 KW **136** + 标题级扩展词补扫 **59** = **195 篇**候选池 → 逐篇核摘要剔 **134 篇**'
 '（9 条归因：%s）→ **61 篇**（KW %d + 扩展词 %d）；**第 3.5 步残差复核**'
 '（`data/residual_1202.json`，1,046 条逐条判定落 `verdicts.jsonl`）扫描 **%d 条**、判 **%d 条**（**%.2f%%**，'
 '11-27 批 5.71%% → 12-01 批 1.72%% → 本批 3.35%%，未触发连续 3 日 >12%% 上报）、**采纳 %d 篇**'
 '（全部另跑全文抓取与评分，清单未直接并库）→ **主批 79 篇**。'
 '**backfill**：12-01 公告 RSS 中 `replace` 类 497 篇 → XR 命中 **59 篇** → 二筛取 **5 篇**'
 '（首发 2026-05～2026-10；2606.27720 Scene-and-Human 与 2610.37098 SplatScout 均 3.70 为最高，按口径不参与重磅日判定）。'
 '**全文**：主批 79 篇串行 3 s/篇（5 分 17 秒）→ **78 L0/FULL + 1 L1/PARTIAL**'
 '（2611.39152 tele-ultrasound mobile AR，4,521 字符）；backfill 5 篇全 L0/FULL（67,177–87,090 字符）；'
 '全批字符 %s–%s。'
 '**三关**：门① max Jaccard **%.3f**（%s vs 库内 %s）；'
 '门② 纯值 Top10 覆盖 **%d 赛道**（%s）→ **未回补、一次通过**，全批 %d 赛道全覆盖；'
 '门③ 当日最高 **%.2f** vs 库内近 30 天 Top10 均分 **%.3f**（半开窗口 [%s, %s)、**%d 条入窗**、'
 '按 batch 剔除 `%s`、现算）→ **margin %+.3f**，`heavy_day_raw=%s`、`blockbuster=%s`、**不授 S**。'
 '本批无 S 是**双重不成立**：4.08 既低于 4.20 分数下限，也低于 4.497 基线；窗口内 4.57 有四个'
 '（2611.06817 / 2611.11169 / 2611.32198 / 2611.36099）、4.50 有两个，'
 '**基线已从 4.432 → 4.459 → 4.465 → 4.497 连续上移**，单日组对合并组的天花板劣势是结构性的，'
 '不应读成「论文变差」。'
 '**cross 说明**：主批含 **15 篇 `cross`**（首次进入某分类、非库内 v2 再公告），'
 'RSS `published` 全为 12-01（公告时间戳，不可当提交日），故不据此调整批次归属。OUTDATED / SUPERSEDED **0**。'
 '**TRL 校准（5 篇，显式披露）**：子代理对 8 篇给 TRL≥4，主会话核查全文后对无公开代码/无部署证据者回落至 3——'
 'SHrank 4.23→3.92（TRL 5→3、EXP 5→4，**直接改变 Top1 归属**）、FLINCH 3.93→3.85、'
 'Persistence Floors 3.90→3.82、Adversarial Procedural Modeling 3.88→3.80、GauBlend 3.60→3.52。'
 '主批 **%d S / %d A / %d B / %d C**（C 级 %d 篇仅入馆不写笔记）；'
 'backfill-1202 **%d 篇 %d A / %d B**（最高 3.70）。'
 'registry 1,399 → **%s**（+84，备份 `registry.jsonl.bak-20261202`）；原子笔记 **%d**、daily **%d**、MOC **%d**。\n' % (
     format(SLOTS, ','), format(UNIQ, ','), format(SLOTS - UNIQ, ','),
     REJ_TOP, N_KW, N_TE,
     RES['n_scanned'], RES['n_flagged'], RES['rate'] * 100, N_RES,
     format(min(chars), ','), format(max(chars), ','),
     g1['max_jaccard'], g1['pair'][0], g1['pair'][1], g2['n_tracks'],
     '、'.join('%s×%d' % (k, v) for k, v in g2['top10_tracks'].items()), len(g2['all_batch_tracks']),
     g3['today_max'], g3['base'], g3['window_lo'], g3['window_hi'], g3['window_n'],
     '、'.join(g3['this_run_batches_excluded']), g3['margin'], g3['heavy_day_raw'], g3['blockbuster'],
     GRM.get('S', 0), GRM.get('A', 0), GRM.get('B', 0), GRM.get('C', 0),
     len([p for p in MAIN if p['grade'] == 'C']),
     len(BF), GRB.get('A', 0), GRB.get('B', 0),
     format(reg, ','), notes, daily, moc))
idx = [i for i, line in enumerate(ls) if line.startswith('> **状态注记（2026-12-01）**')]
assert len(idx) == 1, idx
ls.insert(idx[0] + 1, NOTE)


# ---------- 3) 速查入口 ----------
def sub1(old, new):
    global txt
    i = '\n'.join(ls)
    assert i.count(old) == 1, ('速查入口锚点不唯一/未找到', old[:60], i.count(old))
    ls[:] = i.replace(old, new).split('\n')


sub1('| 最新一期 | [MOC · 2026-12-01](./MOC-2026-12-01.md) |',
     '| 最新一期 | [MOC · 2026-12-02](./MOC-2026-12-02.md) |')
sub1('| 上一期 | [MOC · 2026-11-27](./MOC-2026-11-27.md) |',
     '| 上一期 | [MOC · 2026-12-01](./MOC-2026-12-01.md) |')
sub1('| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 1012 篇） |',
     '| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 %d 篇） |' % notes)
old_run = [line for line in ls if line.startswith('| 最新运行状态 |')][0]
new_run = ('| 最新运行状态 | [运行报告 2026-12-02](../../reports/XR-Daily-Report-2026-12-02.md)'
           '（**12-01 周二公告批次，12-02 组未释放 → 单日组：主批 79 篇（61 新 + 18 残差采纳）+ backfill 5 篇**'
           ' = A36/B31/C12 与 A2/B3；**本批无 S**，门③ **4.08 < 4.497（margin −0.417、blockbuster=false）**；'
           '公告日≠拉取日；listing **1,542 槽位 / 1,241 篇唯一**、RSS 1,738 条 100% 覆盖（缺收 0）→ 免 id_list；'
           'KW 136 + 标题补扫 59 = 195 → 剔 134 → 61，残差 1,046 判 35（3.35%）采纳 18 → 79；'
           '全文 78 L0/FULL + 1 L1/PARTIAL；Top10 覆盖 **6 赛道、未回补**；'
           '11-30 组合并复核 834 篇未入馆、XR 92 篇全已处置 → 0 漏网）'
           '｜上一期 [运行报告 2026-12-01](../../reports/XR-Daily-Report-2026-12-01.md)'
           '（11-30 周一公告批次合并 11-27 周五积压组 62 + 5 篇，门③ 4.57 > 4.465 / margin +0.105，授 3 个 S）'
           '｜最新真实批次 [MOC 2026-12-02](./MOC-2026-12-02.md) |')
sub1(old_run, new_run)

# ---------- 4) 批次索引 + 明细段 ----------
ROW_MAIN = (
 '| 2026-12-02 | [MOC-2026-12-02](./MOC-2026-12-02.md) | XR 79（Top10 实数 10）· 0S/36A/31B/12C · '
 '**非重磅日（无 S，门③ 4.08 < 4.497，margin −0.417、blockbuster=false）** | '
 '12-01 周二公告批次（12-02 组 02:30 未释放 → 单日组）真新提交 61 + 残差采纳 18 = 79 篇；'
 'listing 1,542 槽位 / 1,241 唯一、RSS 1,738 条（new 896 / replace 497 / cross 345）缺收 0 → 免 id_list；'
 'KW 136 + 标题补扫 59 = 195 → 剔 134 → 61，残差 1,046 判 35（3.35%）采纳 18 → 79；'
 '全文 78 L0/FULL + 1 L1/PARTIAL；门② 6 赛道未回补 |')
ROW_BF = (
 '| backfill-1202 | [MOC-backfill-1202](./MOC-backfill-1202.md) | 补录 5（2A/3B）· 非当日新提交 | '
 '12-01 公告 RSS 混入 `replace` 再公告 59 篇 XR 候选中筛 5 篇（Scene-and-Human / FujinSplat / MV-Forcing / MiXR / SplatScout）；'
 '最高 3.70；按口径不评 S、不参与当日重磅日判定 |')
anchor = [i for i, line in enumerate(ls) if line.startswith('| 2026-12-01 |')]
assert len(anchor) == 1, anchor
ls.insert(anchor[0] + 1, ROW_BF)
ls.insert(anchor[0] + 1, ROW_MAIN)

DET = ['', '### 2026-12-02 新增（Top10 实数 10 篇：0 S / 10 A，非重磅日）', '',
       '> 12-01（周二）公告批次，公告日≠拉取日（拉取 12-02 02:30）。12-02 公告组尚未释放，'
       '故本批为**单日组**（1,542 槽位 / 1,241 唯一），不含积压。'
       '门③ 现算 **4.08 vs 4.497**（682 条入窗 [11-02, 12-02)、剔除本批两批）→ `heavy_day_raw=false`、'
       '`blockbuster=false`，**不授 S**；4.08 亦低于 4.20 分数下限，双重不成立。'
       '门② 纯值 Top10 覆盖 **6 赛道，未回补**。主批 79 篇 0S/36A/31B/12C（12 篇 C 级仅入馆不写笔记）；'
       '全文 78 L0/FULL + 1 L1/PARTIAL。', '',
       '| # | 论文 | 赛道 | 分值 | 等级 | 证据 |', '|---:|---|---|---:|---|---|']
for i, p in enumerate(TOP, 1):
    DET.append('| %d | %s | %s | %.2f | %s | %s |' % (
        i, p['title_zh'], p['track'], p['value'], p['grade'], p['evidence']))
DET += ['', '### backfill-1202 补录（5 篇：2 A / 3 B，非当日新提交）', '',
        '> 12-01 公告 RSS 混入的 `replace` 类旧稿再公告，497 篇中 XR 命中 59 篇，二筛取 5 篇首次入馆。'
        '单独编号，不参与当日重磅日判定；最高 3.70 远低于 4.20，即使计入主批也不改变当日最高 4.08。', '',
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
for need in ('2026-12-02', 'backfill-1202'):
    assert need in keys, need
assert 'MOC · 2026-12-02' in out and '现有 %d 篇' % notes in out
assert '累计 **%s 篇**' % format(reg, ',') in out
assert '0 漏网' in out
print('MOC 总索引刷新完成：行数 %d -> %d；registry %d / notes %d / daily %d / moc %d' % (
    orig_len, len(ls2), reg, notes, daily, moc))
