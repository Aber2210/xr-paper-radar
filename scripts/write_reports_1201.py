# -*- coding: utf-8 -*-
"""2026-12-01 最终解读报告 + backfill 报告。

口径要点（不可改写）：
- 公告日 2026-11-30（周一）≠ 拉取日 2026-12-01（周二 02:30）。
- 11-27（周五）公告组连续 3 日（11-28/29/30 状态日）未释放，其积压与 11-30 组合并释放
  为 1,080 槽位 / 896 篇唯一；API 提交日 11-27×23 / 11-26×19 / 11-30×13 / 11-25×5 / 11-19×1 / 10-30×1。
- 主批 62（49 新 + 13 残差采纳）+ backfill 5 = 67；全批 S3/A41/B14/C9。
- 门③ 4.57 vs 4.465、margin +0.105 ≥ 0.05 → blockbuster=true → 授 3 个 S
  （这是 2026-11-17 引入 blockbuster 口径以来**第二次**成立，首次为 11-26 批 margin +0.138）。
- 门② 6 赛道、未触发回补；门① 0.222。
"""
import json
import os
import re
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(ROOT)
DATE, MMDD, ANN = '2026-12-01', '1201', '2026-11-30'

D = json.load(open('data/scored_%s.json' % MMDD, encoding='utf-8'))
G = json.load(open('data/gates_%s.json' % MMDD, encoding='utf-8'))
RES = json.load(open('data/residual_%s.json' % MMDD, encoding='utf-8'))
AUD = json.load(open('data/audit_%s_days.json' % MMDD, encoding='utf-8'))
MAN = json.load(open('data/fulltext/_manifest.json', encoding='utf-8'))
XR = json.load(open('data/xr_pool_%s.json' % MMDD, encoding='utf-8'))
OLD = json.load(open('data/old_replace_%s.json' % MMDD, encoding='utf-8'))
NON = json.load(open('data/nonxr_%s.json' % MMDD, encoding='utf-8'))
REJ = json.load(open('data/rejected_%s.json' % MMDD, encoding='utf-8'))

DIG = {}
for k in range(1, 8):
    for r in json.load(open('data/digest_%s_g%d.json' % (MMDD, k), encoding='utf-8')):
        DIG[r['id']] = r

g1, g2, g3 = G['gate1'], G['gate2'], G['gate3']
SLOTS, UNIQ = G['audit']['announce_slots'], G['audit']['announce_unique']
MAIN = [p for p in D if not p['batch'].startswith('backfill')]
BF = [p for p in D if p['batch'].startswith('backfill')]
TOP = [p for p in MAIN if p['id'] in G['top10']]
TOP.sort(key=lambda r: (-r['value'], -r['scores']['IMP'], -r['scores']['NOV'], r['id']))
MAIN.sort(key=lambda r: (-r['value'], -r['scores']['IMP'], -r['scores']['NOV'], r['id']))
BF.sort(key=lambda r: (-r['value'], -r['scores']['IMP'], -r['scores']['NOV'], r['id']))
GR, GRM, GRB = (Counter(p['grade'] for p in D), Counter(p['grade'] for p in MAIN),
                Counter(p['grade'] for p in BF))
N_KW = sum(1 for p in MAIN if p.get('recall') == 'KW')
N_TE = sum(1 for p in MAIN if str(p.get('recall', '')).startswith('TITLE_EXTRA'))
N_RES = sum(1 for p in MAIN if p.get('recall') == 'RESIDUAL_ADOPT')
POOL = 141
NREJ = len(REJ)
BASE = g3.get('base', g3.get('top10_mean'))
WINN = g3.get('window_n', g3.get('in_window'))
RATE = RES['rate'] * 100


def bl(items):
    if isinstance(items, (list, tuple)):
        return '\n'.join('- ' + str(x).strip() for x in items if str(x).strip())
    return '\n'.join('- ' + x.strip() for x in re.split(r'[；。]', str(items)) if x.strip())


def why(p):
    s = DIG[p['id']]['scores_why']
    out = {}
    for m in re.finditer(r'(IMP|NOV|TEC|EXP|PER|TRL|REP)=(\d)[：:](.*?)(?=(?:IMP|NOV|TEC|EXP|PER|TRL|REP)=\d[：:]|$)', s, re.S):
        out[m.group(1)] = m.group(3).strip(' 。')
    return out


def pub_dist(rows):
    c = Counter(p['published'] for p in rows)
    return ' / '.join('%s×%d' % (k[5:], v) for k, v in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))


L = []
A = L.append

# ==================== 主报告 ====================
A('# XR 每日论文雷达 · %s\n' % DATE)
A('> **诚实口径**：本批处理的是 **%s（周一）公告批次**，拉取时刻 **%s 02:30（北京时间）**。'
  '11-27（周五）公告组**连续 3 日未释放**（11-28 / 11-29 / 11-30 三次运行均为状态日，'
  'listing 的 11-27 组 `declared=None / got=0`），其积压与 11-30 组**一次性合并释放**：'
  '**%s 槽位 / %s 篇唯一**（跨列表重复 %s 条）。'
  '因此本批既不是「单日组」也不是「只含周一提交」，而是一个**跨 11-25 ~ 11-30 的合并窗口**：'
  'API `published` 实测 %s。'
  'arXiv **公告日 ≠ 拉取日 ≠ 首次提交日**；RSS 的 `pubDate` 是公告时间戳（本批全为 Mon 30 Nov 06:00 UTC），'
  '**不能当提交日**使用。\n' % (ANN, DATE, format(SLOTS, ','), format(UNIQ, ','),
                            format(SLOTS - UNIQ, ','), pub_dist(MAIN)))
A('> 覆盖范围：cs.CV / cs.GR / cs.HC / cs.MM / cs.RO / cs.AI / eess.IV 七分类 listing'
  '（`show=500` 单页 + `skip` 补页，逐分类 `declared=got` 核对）。'
  '%s 组逐分类槽位：%s。\n' % (ANN, ' / '.join('%s %d' % (k.replace('cs.', '').replace('eess.', ''), v['new'][ANN]['got'])
                                          for k, v in AUD.items())))

A('\n## 一、执行摘要\n')
A('**本批 %d 篇（主批 %d + backfill %d），%d S / %d A / %d B / %d C；Top10 实数 10 篇，最高 %.2f（2611.36099 LingBot-Map 2.0 的可再巩固流式重建）。**'
  ' 门③ 现算：当日最高 %.2f vs 库内近 30 天 Top10 均分 **%.3f**（%d 条入窗，半开窗口 [%s, %s)，'
  '按 batch 剔除本次追加的 `%s`），margin **%+.3f ≥ 0.05** → `heavy_day_raw=%s`、`blockbuster=%s` → **授 %d 个 S**。'
  '这是 2026-11-17 引入 blockbuster 口径以来**第二次**成立（首次为 11-26 批 margin +0.138），'
  '两次的当日最高分都是 **4.57**——库内已有三个 4.57 锚点（2611.06817 / 2611.11169 / 2611.32198），'
  '基线因此从 4.432 抬到 **4.465**，重磅日的门槛正在随库增长而上移。\n' % (
      len(D), len(MAIN), len(BF), GR['S'], GR['A'], GR['B'], GR['C'], TOP[0]['value'],
      g3['today_max'], BASE, WINN, g3['window_lo'], g3['window_hi'],
      '、'.join(g3['this_run_batches_excluded']), g3['margin'], g3['heavy_day_raw'],
      g3['blockbuster'], GR['S']))

A('当日四条主线：\n')
A('1. **流式重建的瓶颈从「精度」转向「可修正性」：把历史写成可重写的状态，而不是只读缓存**。'
  '2611.36099 LingBot-Map 2.0 把几何上下文按层切成 **committed（前 12 层，遵循因果可见性、对后续视图归纳不变）** 与 '
  '**revisable（后 12 层，再巩固时对全部保留关键帧双向注意力重算）**，新的 KV 与 camera-head cache **原位写回**，'
  '让历史位姿与深度被真正改写而不是被外挂后端「修正轨迹」——VBR 长轨迹 ATE **29.21 → 17.01（在线）→ 4.72 m（再巩固）**、'
  'AUC@5 **8.66 → 37.94**，Oxford Spires ATE **3.92 m / AUC@30 93.16**（CLoSeR 4.45 / 81.16）、KITTI 9.42 / 87.73，'
  '单帧流式 27.51 views/s 时 AUC@30 已 77.28；同一条线上 2611.37946 Jojo4D 把**经典 BA 拉回动态场景**'
  '（7 数据集 373 片段平均 F1@2cm **65.9 → 80.9**、旋转误差减半到 0.36°），2611.35452 SplatTether 则把 '
  '3DGS 对应做成**不确定性加权的 reprojection 因子**（ScanNet 平均 ATE **0.110 vs 0.196 m**、45 ms/帧），'
  '两者共同说明：**约束应该加在「对应层」，而不是在输出轨迹上做事后平滑**。'
  '效率一侧 2611.36151 VGGT-μ 把问题改回「只回归相对位姿 + 信息矩阵」：**120M 参数 / 500 帧 / 1.4 s / AUC@30 90.3**'
  '（π³ 959M / 113.3 s / 91.9），1,500 帧 4 s / 9 GiB 而 VGGT-Ω 直接 OOM，IMC23 SfM AUC@10 **87.0**（GLOMAP 86.2 / COLMAP 73.6，81 s vs 358 / 2290 s）。\n')
A('2. **世界模型把「记忆」从权重里搬出来，做成可检索的外部结构**。'
  '2611.36476 CamCanvas 的核心洞察是「回到访问过的位姿是**检索内容**，不是执行运动」：'
  '纯旋转存 equirectangular panorama、平移存彩色点云，用写入掩码保证**每个位置只写一次、永不覆盖**，'
  '90° 跳变回访的 return AUC 从 **0 → 94.7**、中位误差 **70° → 0.2°**（位姿估计器下限约 0.1°），'
  'RealEstate10K 跳变返回 PSNR 9.9 → 21.0 dB；消融把「只写首访」改成每次覆盖即从 93.5 崩到 4.7，'
  '直接证明收益来自「不覆盖」这一条设计。2611.35610 IndoorMem 用**平面图**当检索索引与几何先验'
  '（重访 MEt3R **0.425 vs 0.656**、零重叠率 5.81% vs 16.74%、写入+检索 **0.088 s/clip** vs 9.289），'
  '2611.37359 MemoRenderer 的记忆检索把长 rollout 的 M.MSE 从 0.0220 压到 **0.00995** 且检索快 1.96×，'
  '2611.37686 PREP 更进一步让**预测失败驱动写入**（MM-Lifelong **47.8 vs 36.8**、EgoLifeQA 74.5、'
  '存储 **0.93 MB/小时**，一周 0.15 GB 对 169–334 GB）。而 2611.36088 LongWM-Bench 给出冷水：'
  '300 个 60–180 秒任务上 EC 最高仅 **35.70**、8/12 个模型低于 20——这四篇解决的是「记得住、找得回」，'
  '**不是「演化对」**。\n')
A('3. **3D 资产的目标从「能看」变成「可执行、可预算」**。'
  '2611.36484 MeshAxiom 把**面数预算**做成条件 token（log 编码 2K/4K/8K），配 agent 可调用的工具栈：'
  'CD **0.1249** vs TRELLIS 0.3009、HD 0.3053 vs 0.5948，4K 预算中位 **6.7 s**，'
  '请求 2K/4K/8K 实得 1,978 / 4,188 / 8,837 面——第一次让「要多少面」变成可以下单的参数。'
  '2611.36991 Rattan 把网格生成因子化为 p(V|c)p(E|V,c)，并用 CTMC 在**离散结构上单调生长**：'
  '关键是解耦「可行构造顺序 π」与「连续事件时间」，使训练状态可 simulation-free 采样、'
  '从而彻底绕开序列化与 latent autoencoder 的 reconstruction–generation gap'
  '（Toys4K CD **1.46 / HD 3.88** vs Nexus† 2.24 / 7.32，训练快 4.9–12×，16K 点已超过 40K Nexus†）。'
  '同一方向上 2611.37005 TOPFlow（树结构占据后验，仅多 **0.034%** 参数把 DCD 降到 0.262）、'
  '2611.36394 ArtReveal（揭示区 F@2% **86.7 vs 79.8**，铰接资产可随新观测增量修正）、'
  '2611.37387 TESLA（原生 4DGS 生成 FVD **876.25 → 778.43**、9.2 s）、'
  '2611.37932 Mundo（scene program + proxy，F1@25 **41.0 → 51.3**）共同把「资产」推向可编辑、可仿真、可复用的程序对象。\n')
A('4. **人体与触觉共同收敛到「无标定 + 世界系」**。'
  '2611.36562 HiT 处理的是最脏的输入：1–6 个 IMU、**不给佩戴位置、不做 T-pose 标定**，'
  '靠 mounting / position 两种增广与「平均加速度平面内分量转到 +x」的规范化，'
  '十个未见数据集零样本活动识别 **43.9% → 65.1%**（macro-F1 58.8 vs 36.6），'
  '而重挂载下 MPJPE 仅 7.82 → 7.88 cm，段识别 93.6%——**「不标定」不再是精度借口**。'
  '2611.37083 TouchAtlas 把「接触必在面上、接触期间保持不动」写成因子图约束，'
  '把盲区接触误差从 **16.2 压到 3.6 mm（−78%）**，首次把触觉地图注册进世界坐标系；'
  '重建一侧 2611.36369 HandQuery（DexYCB **4.38 mm** vs JUMP-Hand 5.45、零样本较 MAMMA 降 39%、'
  '**3 相机即胜基线 8 相机**）、2611.36203 StereoHand（Abs-MPJPE **45.83 → 16.24 mm**、'
  'ATE **11.08 → 1.07 cm**，手部米制深度与相机轨迹共享同一几何底座）、'
  '2611.36957 FReSH（无标定稀疏视频 PA-MPVPE **3.75 mm**，超过标定方法）、'
  '2611.35119（米制尺度作为可条件化变量，metric AJ 54.45 / 52.18 / 65.17 且**无需尺度对齐**）'
  '构成同一条论证链：**先让尺度/标定成为可学变量，再谈精度**。\n')
A('另有三处方法论提示值得单独记：2611.35523 把「水印可见性」从纹理技巧变成**几何量**'
  '（可优化 Gaussian 腔体，非目标视图水印识别 **74.65% → 1.24%** 而目标视图保持 95.36%）；'
  '2611.35284 FACET 把共享解码器放进**可形变平面组件坐标系**，一张图同时可形变、可抬升、可光线追踪'
  '（Kodak PSNR 81.35 dB）；2611.36923 把「该看还是该推」拆成两张可学的**分解可见性图**'
  '（occupancy IoU +11.3%、规划快 **19.8×**、真机零样本发现率 **54.2% → 79.2%**）。\n')

A('**筛选与复核**：摘要级 KW 命中 **%d** 篇 + 标题级扩展词补扫 **%d** 篇 = 候选池 **%d** 篇；逐篇核摘要剔 **%d** 篇'
  '（8 条归因规则见 §5.2），得 **%d** 篇；第 3.5 步残差复核扫描 **%d 条**、判 **%d 条**应收录'
  '（**%.2f%%**，低于 11-27 批的 5.71%%）、**采纳 %d 篇**（全部另走全文抓取与评分）→ 主批 **%d 篇**。'
  '上一公告组（11-26 组，**695 槽位**）复采逐分类 `declared=got`，未入馆 **513 篇**与 11-27 批记录的 ID 集合'
  '**逐篇一致**，且本次 KW / 扩展词命中**无一篇落入其中** → **0 漏网**（无需补漏）。\n' % (
      N_KW, N_TE, POOL, NREJ, POOL - NREJ, RES['n_scanned'], RES['n_flagged'], RATE, N_RES, len(MAIN)))

# ---- 二、Top10 ----
A('\n## 二、Top10 排行榜\n')
A('| 排名 | 论文 | 赛道 | 总分 | 档 | 证据 | 关键贡献 |')
A('|---|---|---|---|---|---|---|')
SHORT = {
 '2611.36099': '按层把几何上下文切成 committed / revisable，再巩固时原位改写历史 KV：VBR ATE 29.21→17.01→4.72 m，AUC@5 8.66→37.94，Oxford Spires 3.92 m / AUC@30 93.16。',
 '2611.36991': '解耦构造顺序与事件时间，用 CTMC 在离散结构上「生长」网格，绕开序列化与 latent AE：Toys4K CD 1.46 / HD 3.88（Nexus† 2.24 / 7.32），训练快 4.9–12×。',
 '2611.36476': '把世界存成注意力窗口之外的画布（全景 + 点云），每位置只写一次：90° 回访 return AUC 0→94.7、中位误差 70°→0.2°，RealEstate10K PSNR 9.9→21.0。',
 '2611.35007': 'SVReg 用无 stop-gradient 的随机方向方差下限把 latent 变成平滑地图：第一人称 Medium hard 92.9%（SG 21.2%）、U-maze hard 95.6%、PushT 87.3%。',
 '2611.35307': '把 2D-3D 结构错配改写为 NGT 预聚合（像素对齐目标预训练 + 冻结几何 token）：8 视图 CD 0.069 优于 128 视图优化的 GOF 0.309。',
 '2611.36484': '面数预算条件 + 双 transformer + agent 工具栈：CD 0.1249（TRELLIS 0.3009）、HD 0.3053、4K 中位 6.7 s，2K/4K/8K 实得 1,978/4,188/8,837 面。',
 '2611.37686': '预测失败驱动写入、层级自发涌现：MM-Lifelong 47.8%（GEB 36.8）、EgoLifeQA 74.5%、存储 0.93 MB/h（基线 5–17 MB/h）。',
 '2611.37956': '4D 椭球 primitive + 只在最近 16 个 primitive 上做精确积分：252 FPS、mPSNR 32.61（ST Gaussians 32.08），平均 MSE 降 10%。',
 '2611.35909': '用 object query 取代聚类（DAVIS J&F 78.9 vs IGGT4D 59.9、VIPSeg VEQ 34.3 vs 24.7），100 帧 19 s 而 IGGT 直接 OOM。',
 '2611.36315': 'harness 蒸馏把强模型当 coding agent 在 render–compare–edit 环里造 proxy：14,923 段 / 112 小时，proxy-to-video 三域均超 MiniMax-H3 0.55–1.11 dB。',
}
for i, p in enumerate(TOP, 1):
    A('| %d | %s（%s） | %s | **%.2f** | %s | %s | %s |' % (
        i, p['title_zh'], p['id'], p['track'], p['value'], p['grade'], p['evidence'], SHORT[p['id']]))
A('\n> **门② 未触发回补**：纯值 Top10 覆盖 **%d 赛道**（%s）≥ 5 → 一次通过。'
  '全批 **%d 赛道**（12 赛道体系全覆盖），重建与SLAM 18 / 世界模型与仿真 11 / 神经渲染 9 / 化身与人体 7 / '
  '内容生成 6 / 感知与认知 4 / 评估与数据集 3 / 交互与输入 3 / 触觉与多模态 2 / 渲染与显示 2 / 系统与平台 1 / 空间计算与UI 1。\n' % (
      g2['n_tracks'], '、'.join('%s×%d' % (k, v) for k, v in g2['top10_tracks'].items()),
      len(g2['all_batch_tracks'])))
A('> **OUTDATED / SUPERSEDED 均为 0**：本批未发现「同问题更优且更晚」的直接取代关系。'
  '需要区分的是**公告类型**：主批含 8 篇 `cross`（首次进入某个分类，**不是**库内 v2 再公告、'
  '也不重复入馆），其中 Top10 第 4 名 2611.35007 的 API 提交日是 **2026-11-19**（cross 到 cs.LG）、'
  '2611.34997 更早（**2026-10-30**，cross 到 eess.IV，2.52 C 级）；'
  '另 5 篇 `replace` 旧稿单列 `backfill-%s`，**不计入当日 Top10 与重磅日判定**。\n' % MMDD)

# ---- 三、逐篇解读 ----
A('\n## 三、逐篇深度解读\n')
for i, p in enumerate(TOP, 1):
    g = DIG[p['id']]
    A('\n### 第 %d 章 %s（%s · %s · %.2f %s）\n' % (
        i, p['title_zh'], p['id'], p['track'], p['value'], p['grade']))
    A('**一句话结论**：%s\n' % p['concl'])
    A('**要解决的问题**\n\n%s\n' % g['problem'])
    A('**方法详解**\n\n%s\n' % g['method'])
    A('**实验与结果**\n\n%s\n' % bl(g['key_numbers']))
    A('**创新点与贡献**\n\n%s\n' % bl(g['novelty']))
    A('**局限与风险**\n\n%s\n' % bl(g['limitations']))
    rel = '- 本批新增（batch `%s`，公告类型 `%s`），赛道「%s」，API 首次提交日 %s。' % (
        p['batch'], p['announce'] or 'new', p['track'], p['published'])
    if p['announce'] == 'cross':
        rel += ('\n- **本篇为 cross 公告**：提交日 %s，本次首次进入七分类集合的某个分类，'
                '不是库内重复、也不是 v2 再公告；阅读时请区分「公告日 %s」与「首发日 %s」。'
                % (p['published'], ANN, p['published']))
    if p.get('recall') == 'RESIDUAL_ADOPT':
        rel += ('\n- **由第 3.5 步残差复核捞回**：摘要级 KW 与标题级扩展词均未命中，说明现词表在该表述上仍有语义缺口'
                '（该篇走完「全文抓取 → 7 维评分 → 产物」全流程后才入馆，清单本身未直接并库）。')
    rel += '\n- 与库内同赛道论文构成并列参考；本批 OUTDATED/SUPERSEDED 判定为 0。'
    A('**与文献库的关系**\n\n%s\n' % rel)
    A('**可复现性**\n\n- 代码/项目页：%s\n- 全文证据：%s（%s，%s 字符，%s）\n' % (
        p.get('code') or '正文未提供', p['evidence'], MAN[p['id']]['level'],
        format(MAN[p['id']]['chars'], ','), MAN[p['id']].get('url', '—')))
    act = '- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。' if p['grade'] in ('S', 'A') else '- 浏览级。'
    cd = (p.get('code') or '').strip()
    if 'http' in cd and not cd.startswith('未'):
        act += '\n- 有公开代码/项目页，可先跑通再评估迁移成本。'
    else:
        act += '\n- 未见公开代码，复现需按正文细节自行实现。'
    if p['grade'] == 'S':
        act += ('\n- 本批门③ margin %+.3f ≥ 0.05、`blockbuster=true`，按口径授 S：可作对外引用重点，'
                '但结论仍按论文级证据表述（未做产品化验证）。' % g3['margin'])
    A('**行动建议**\n\n%s\n' % act)

# ---- 四、7 维表 ----
A('\n## 四、当日全量 7 维度对比表\n')
A('权重：IMP 0.20 · NOV 0.20 · TEC 0.15 · EXP 0.15 · PER 0.15 · TRL 0.08 · REP 0.07；'
  '档位：S ≥4.20 **且** `blockbuster=true`，A 3.60–4.20，B 3.00–3.60，C <3.00（仅入馆不解读、不写笔记）。'
  '完整表（含公告类型与证据列）见 [papers/daily/%s/7dim-table.md](../papers/daily/%s/7dim-table.md)，'
  'backfill 见 [papers/daily/backfill-%s/7dim-table.md](../papers/daily/backfill-%s/7dim-table.md)。\n' % (
      DATE, DATE, MMDD, MMDD))
A('| # | arXiv | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for i, p in enumerate(MAIN, 1):
    s = p['scores']
    A('| %d | %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | **%.2f** | %s |' % (
        i, p['id'], p['title_zh'][:34].replace('|', '/'), p['track'], s['IMP'], s['NOV'], s['TEC'],
        s['EXP'], s['PER'], s['TRL'], s['REP'], p['value'], p['grade']))

# ---- 五、覆盖率校验 ----
A('\n## 五、覆盖率校验与筛选过程\n')
A('### 5.1 漏网对账（第 1 步，先于拉取）\n')
A('- 7 分类最新公告日**全部为 %s（周一）**；11-27 / 11-28 / 11-29 与 12-01 四天 `declared=None / got=0`'
  '——这解释了为什么 11-28 / 11-29 / 11-30 三次运行都是「0 新稿」状态日。\n' % ANN)
A('- %s 组逐分类 `declared=got`：%s = **%s 槽位**，唯一论文 **%s 篇**（跨列表重复 **%s 条**）。'
  '这是本调度单批处理过的**最大公告组**（前纪录为 11-25 组 695 槽位），也是首次出现「周五组 + 周一组合并释放」的形态。\n' % (
      ANN, ' / '.join('%s %d' % (k, v['new'][ANN]['got']) for k, v in AUD.items()),
      format(SLOTS, ','), format(UNIQ, ','), format(SLOTS - UNIQ, ',')))
A('- 上一公告组（11-26 组 695 槽位）复采逐分类 `declared=got`（cs.CV 288/288，其中 `skip=500` 后单页补采 **198** 条；'
  'cs.AI 248/248；cs.RO 109/109；其余 10/20/7/13 全取到）→ **无新增漏跑窗口**。'
  '未入馆 **513 篇**（= 11-26 组唯一数 − 11-27 批已入馆 55）与 11-27 批记录的 ID 集合**逐篇一致**，'
  '且本批 KW / 扩展词命中**无一篇落入其中**（交集 0）→ **0 漏网**，无需补漏。\n')
A('### 5.2 数据源与召回\n')
A('- RSS 7 分类 `--no-filter` 去重 **1,348 条**（`WROTE=1348`、`OK_CATS=7/7`，任一分类失败即 `exit 2`，本批未触发）；'
  '`lastBuildDate` = Mon 30 Nov 07:42 UTC，条目 `pubDate` 全为 2026-11-30（公告时间戳）。'
  'listing %s 篇 **100%% 被 RSS 覆盖（缺收 0）**、摘要覆盖率 **1.0000**（%s/%s）→ '
  '**免 API `id_list` 枚举**，规避 429 静默丢批；API 仅用于 54 篇的提交日核验。\n' % (
      format(UNIQ, ','), format(UNIQ, ','), format(UNIQ, ',')))
A('- 召回三层：摘要级 KW **108** + 标题级扩展词补扫 **33** = **%d 篇命中** → 逐篇核摘要剔 **%d 篇** → **%d 篇**'
  '（其中 KW **%d** + 扩展词 **%d**）；残差采纳 **%d** → **主批 %d 篇**。入选主批的列表类别分布：%s。\n' % (
      POOL, NREJ, POOL - NREJ, N_KW, N_TE, N_RES, len(MAIN),
      ' / '.join('%s %d' % (k, v) for k, v in Counter(p['cat'] for p in MAIN).most_common())))
A('- **被剔除的 %d 篇池内条目**按 8 条带词边界的正则规则归因（完整清单 `data/rejected_%s.json`）：\n' % (NREJ, MMDD))
A('| 剔除归因 | 篇数 | 代表性标题（英文原题截断） |')
A('|---|---|---|')
EXAMPLES = {
    '机器人操作/人形控制': ['2611.35954', '2611.35306'],
    '其他非 XR': ['2611.37898', '2611.37420'],
    '自驾/交通感知': ['2611.37689', '2611.36334'],
    '医学影像': ['2611.37901', '2611.35796'],
    '通用 LLM/NLP': ['2611.37439', '2611.35339'],
    '通用 2D 视觉/可解释性': ['2611.36276', '2611.35925'],
    '遥感测绘': ['2611.35692', '2611.37888'],
    '无线通信': ['2611.36959'],
}
for rule, cnt in Counter(REJ.values()).most_common():
    ex = '；'.join((XR.get(i, {}) or {}).get('title', i)[:46].replace('|', '/') for i in EXAMPLES[rule])
    A('| %s | %d | %s |' % (rule, cnt, ex))
A('\n  归因为**自动规则打标**，跨类边界可能有个别误标（例如 2611.37282 ZEGO 实为自我中心操作数据集、'
  '被并入「自驾/交通感知」），但不影响剔除结论（两者都不在本雷达的 12 赛道核心内）。\n')
A('\n  误命中主因：`hand` 多为手写体 OCR / 手部 X 光，`spatial` 多指空间推理基准与地理偏见，'
  '`gaussian` 大量落在高斯过程 / EDA，`tracking` 多为状态跟踪与航空建图，'
  '`mesh` / `3d reconstruction` 本次新增的扩展词也带进了一批工业检测与医学重建。\n')
A('### 5.3 第 3.5 步残差复核（只报警，不改库）\n')
A('残差复核：扫描 **%d** 条，疑似漏检 **%d** 条（**%.2f%%**），采纳 **%d** 条。\n' % (
    RES['n_scanned'], RES['n_flagged'], RATE, N_RES))
A('| # | arXiv | 标题 | 赛道 | 处置 |')
A('|---|---|---|---|---|')
ADOPT = {p['id'] for p in MAIN if p.get('recall') == 'RESIDUAL_ADOPT'}
for it in RES['flagged']:
    A('| %d | %s | %s | %s | %s |' % (
        it['n'], it['id'], it['title'][:62].replace('|', '/'), it['track'],
        '**采纳入本批**' if it['id'] in ADOPT else '留待人工挑选池（本批未入馆）'))
A('\n> 采纳口径：%d 篇全部为 12 赛道内的核心表述（%s），且与已入馆条目无同质（全批门① max Jaccard %.3f < 0.62）。'
  '清单本身只作报警、**未直接并入 registry**——%d 篇均另行走「全文抓取 → 7 维评分 → 产物」全流程。'
  '残差率 **%.2f%%** 低于 11-27 批的 5.71%%，但**采纳绝对数 13 为近批最高**（占主批 21%%），'
  '说明词表缺的是「新表述」而不是「新词」：漏检集中在「可再巩固 / 记忆写入 / 世界系触觉 / 手部联合重建」。\n' % (
      len(ADOPT), '、'.join('%s %d' % (k, v) for k, v in RES['by_track'].items()), g1['max_jaccard'],
      len(ADOPT), RATE))
A('### 5.4 三关\n')
A('| 关卡 | 口径 | 本批数值 | 结论 |')
A('|---|---|---|---|')
A('| 门① 同质度 | 与库内非本批条目最大 Jaccard < 0.62 | **%.3f**（%s vs 库内 %s） | PASS |' % (
    g1['max_jaccard'], g1['pair'][0], g1['pair'][1]))
A('| 门② 赛道覆盖 | Top10 覆盖 ≥5 赛道 | **%d 赛道**（%s），未回补 | PASS（一次通过） |' % (
    g2['n_tracks'], '、'.join('%s×%d' % (k, v) for k, v in g2['top10_tracks'].items())))
A('| 门③ 价值天花板 | today_max ≥ 近 30 天 Top10 均分，且 margin ≥ 0.05 才授 S | **%.2f vs %.3f**，margin **%+.3f** | **重磅日，blockbuster=true，授 %d 个 S** |' % (
    g3['today_max'], BASE, g3['margin'], GR['S']))
A('\n> 门③ 留痕（`data/gates_%s.json`）：`window_lo=%s`、`window_hi=%s`、`window_excludes_today=%s`、'
  '`window_excludes_this_run_batches=%s`、`this_run_batches_excluded=%s`、`heavy_day_raw=%s`、'
  '`margin=%.4f`、`blockbuster=%s`、`s_awarded=%s`；入窗 **%d 条**。\n' % (
      MMDD, g3['window_lo'], g3['window_hi'], g3['window_excludes_today'],
      g3['window_excludes_this_run_batches'], '、'.join(g3['this_run_batches_excluded']),
      g3['heavy_day_raw'], g3['margin'], g3['blockbuster'], g3['s_awarded'], WINN))
A('> 窗口为**半开区间** [今天−30 天, 今天)，且按 batch 剔除本次运行追加的两批（`2026-12-01`、`backfill-%s`）。'
  '入窗 10 条锚点为 %s。'
  '本批 `today_max %.2f` **与库内三个 4.57 锚点并列**，但基线是**均分 4.465**，差 **+0.105 ≥ 0.05** → 重磅日成立。'
  '需要注意：这不是「大幅超越」，而是**刚好跨过 0.05 的门槛线**，因此 3 个 S 的对外表述应落在'
  '「能力级突破 + 明确边界」，而非「全面领先」。\n' % (
      MMDD, '、'.join('%s %.2f' % (x[0].replace('arXiv:', ''), x[1]) for x in g3['lib_top10']),
      g3['today_max']))
A('### 5.5 评分披露（影响档位与可信度的三处判定）\n')
A('- **67 篇全部 L0 / FULL**（字符 %s–%s）：本批无 ar5iv 降级、无摘要落地页、无 PARTIAL，'
  '`grade_evidence()` 守卫未拦下任何一篇（最近一次拦下真实降级是 11-27 批的 2611.33313：'
  'ar5iv 返回摘要落地页，被判 PARTIAL 并按摘要级证据降至 2.23 C 级）。\n' % (
      format(min(p['chars'] for p in D), ','), format(max(p['chars'] for p in D), ',')))
A('- **6 处主会话校准**（相对子代理初评，全部有全文事实依据，见 `scripts/build_scored_' + MMDD + '.py` 的 `OVERRIDE`）：'
  '4 篇综述 / 媒体艺术原型被下调并落入 C 级——2611.35962（人体重建综述，NOV 2 / TEC 3 → **2.20**）、'
  '2611.36381（Foveation 综述，NOV 3 / IMP 4 → **2.37**）、2611.34997（雾中空中投影原型，EXP 2 / PER 2 → **2.52**）、'
  '2611.35823（VR 疗愈游戏，EXP 2 → **1.85**）；另 2 篇只修 PER 不动档位——2611.37118 HABI-12K（→3.65 A）与 '
  '2611.36206 ReWorldBench（→3.50 B），因为「纯基准/数据集」的 PER 通常不是其贡献维度。\n')
A('- **9 篇 C 级仅入馆、不写笔记**：%s。均为「单一场景应用 / 装置描述 / 增量改进 / 综述」或证据不足，'
  '缺可迁移方法；按口径 C 级留 registry 供查重与去重，不生成原子笔记、不进 Top10。\n' % (
      '、'.join('%s %s %.2f' % (p['id'], p['title_zh'], p['value']) for p in D if p['grade'] == 'C')))
A('- **三个 S 的证据边界**（直接取自各篇 digest 的 `limitations`，未改写）：'
  '2611.36099 保留关键帧的 context token 与存档 H_k **随关键帧数线性增长**、再巩固对关键帧数是**二次复杂度**，'
  '尚不是终身运行的常数内存方案，且主表增益部分来自同时强化 base model，GCR 的净贡献只能靠 KITTI 消融间接说明；'
  '2611.36991 的纯插入过程**无法撤回早期假阳性边**、面朝向未定义，且只在 ≤8K 顶点 / 1024³ 量化的 Objaverse-XL 艺术网格上训练，'
  '对比依赖对 Nexus 的**受控重实现**（Nexus 无公开代码）；'
  '2611.36476 依赖 VGGT 深度与位姿，其 **0.1–0.2° 误差构成评测下限**，平移画布在遮挡与弱纹理处写入的错误几何**永不修正**，'
  '且只在两个 backbone 上验证、缺长时探索与画布内存增长评估。\n')

# ---- 六、附录 ----
A('\n## 六、附录\n')
A('### 6.1 全文抓取与证据等级\n')
A('- %d 篇（%d + %d）严格串行 3 s/篇（`scripts/fetch_fulltext.py`，分两批：49 篇 3m14s、18 篇）：'
  '**%s / %s**；字符数 %s–%s。\n' % (
      len(D), len(MAIN), len(BF),
      ' / '.join('%s %d' % (k, v) for k, v in sorted(Counter(p['level'] for p in D).items())),
      ' / '.join('%s %d' % (k, v) for k, v in sorted(Counter(p['evidence'] for p in D).items())),
      format(min(p['chars'] for p in D), ','), format(max(p['chars'] for p in D), ',')))
A('- 抽检 2611.36099（29.21 / 4.72 / 37.94 / 1280×720 / 0.6 m / 30 pixels）与 2611.34997（PM 比例）的关键数字'
  '与全文一致；标题完整性抽查 `title == id` / `len(title) < 12` **0 命中**。\n')
A('### 6.2 本批数据文件\n')
A('- `data/audit_%s_days.json` / `audit_%s_alldays.json`：对账原始记录（7 分类日期头、declared/got、skip 补页）\n'
  '- `data/newday_%s.json`（%s 组 896 唯一）、`data/missed_new_%s.json`（896）、`data/missed_prev_%s.json`（上一组未入馆 513）\n'
  '- `data/xr_pool_%s.json`（141）、`data/old_replace_%s.json`（45）、`data/nonxr_%s.json`（755）、`data/rejected_%s.json`（92）\n'
  '- `data/residual_%s.json` + `data/residual_%s/{index,verdicts}.jsonl`（755 条逐条判定）\n'
  '- `data/xr_final_%s.json`（49）、`data/adopt_%s.json`（49）、`data/backfill_pool_%s.json`（5）、'
  '`data/published_%s.json`（54）、`data/scored_%s.json`（67）、`data/gates_%s.json`\n'
  '- `data/digest_%s_g1..g7.json`（67 篇精读 digest）、`data/fulltext/<id>.txt` + `_manifest.json`\n' % (
      MMDD, MMDD, MMDD, MMDD, MMDD, MMDD, MMDD, MMDD, MMDD, MMDD, MMDD, MMDD,
      MMDD, MMDD, MMDD, MMDD, MMDD, MMDD, MMDD))
A('### 6.3 待办与风险\n')
A('- **门③ 基线漂移已经可以量化**：4.432（11-26 前）→ 4.459（11-27）→ **4.465（本批）**。'
  '三个 4.57 锚点使均分被抬高，本批靠 +0.105 过关、11-26 靠 +0.138；'
  '若后续再来两个 4.57 级工作，基线会逼近 4.50，重磅日将实质上「不可触发」。'
  '**建议在 MOC 中持续记录基线与锚点变化**，并在基线 >4.48 时提出口径复议，而不是靠调高单篇分数去凑。\n')
A('- **cross 占比 8/62 = 12.9%，其中 2 篇提交日远早于本批**（2611.35007 提交 11-19 仍进 Top10 第 4 名、'
  '2611.34997 提交 10-30 为 C 级）。这不是错误（规则允许非库内 cross 入馆），但会让「当日新稿」的叙事被稀释；'
  '下批起在 Top10 表里直接标注 `cross` 来源与首发日，避免读者把 11-19 的工作当成 11-30 的新进展。\n')
A('- **backfill 5 篇占 7.5%**：全部为 `replace` 再公告，首发跨度 2025-03-03 ~ 2026-10-20。'
  '其中 2503.01199（LiteGS，首发 **2025-03-03**，距今 21 个月）与 2511.08763（沉浸式房间，2025-11-11）'
  '已在笔记显著标注首发日；2610.27690 NeoWorld-3 以 **4.50** 成为本批第二高分，'
  '但按口径 backfill 不参与重磅日判定、**最高记 A**——即使把它计入，当日最高也只是 4.57（不变），结论不受影响。\n')
A('- **渠道①（WorkBuddy 站点）仍不可用**：本会话无可用部署工具，`xr-paper-hub.app.workbuddy.host` 维持 403 → '
  '按整改口径记「累计第 **42** 批挂账」，**未声称已发布**；'
  '渠道②（GitHub Pages）已实推并核验，不影响本地知识库与报告完整性。\n')

open('reports/XR-Daily-Report-%s.md' % DATE, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('main report chars', len('\n'.join(L)))

# ==================== backfill 报告 ====================
B = []
b = B.append
b('# XR Backfill 报告 · backfill-%s\n' % MMDD)
b('> **非当日新提交**：本批 %d 篇均为 %s 公告 RSS 混入的 `replace` 类旧稿再公告，**首次入馆**。'
  '按诚实口径单独编号，**不参与当日重磅日判定**、按口径**最高记 A**。'
  '本批最高 **%.2f**（2610.27690 NeoWorld-3），即使计入主批也不改变当日最高 4.57，重磅日结论不变。\n' % (
      len(BF), ANN, BF[0]['value']))
b('> 首发提交日（API `published`，非公告日）：%s —— 即本次是「旧稿更新后 replace 再公告」，不是当期新工作。\n' % (
    '；'.join('%s = %s' % (p['id'], p['published']) for p in sorted(BF, key=lambda x: x['published']))))
b('\n## 一、摘要\n')
b('%s 公告 RSS 中 `replace` 类且摘要级 XR 命中 **%d 篇**（已扣已入馆者），逐篇核摘要取 **%d 篇**——'
  '其余多为机器人操作、医学影像、点云检测、通用视觉等非 XR 方向。定稿 **A %d / B %d / C %d，无 S**。\n' % (
      ANN, len(OLD), len(BF), GRB['A'], GRB['B'], GRB['C']))
b('\n## 二、逐篇解读\n')
b('> 本批 C 级 %d 篇（%s）按口径仅入馆、不写笔记与不展开章节，仅在 7 维表中列出。\n' % (
    GRB['C'], '、'.join('%s %s' % (p['id'], p['title_zh']) for p in BF if p['grade'] == 'C') or '无'))
for i, p in enumerate([x for x in BF if x['grade'] != 'C'], 1):
    g = DIG[p['id']]
    b('\n### %d. %s（%s · %s · %.2f %s）\n' % (i, p['title_zh'], p['id'], p['track'], p['value'], p['grade']))
    b('**一句话结论**：%s\n' % p['concl'])
    b('**要解决的问题**\n\n%s\n' % g['problem'])
    b('**方法详解**\n\n%s\n' % g['method'])
    b('**实验与结果**\n\n%s\n' % bl(g['key_numbers']))
    b('**创新点**\n\n%s\n' % bl(g['novelty']))
    b('**局限与风险**\n\n%s\n' % bl(g['limitations']))
    b('**可复现性**\n\n- 代码/项目页：%s\n- 全文证据：%s（%s，%s 字符）\n- 首发提交日 %s（本批为 `replace` 再公告）\n' % (
        p.get('code') or '正文未提供', p['evidence'], MAN[p['id']]['level'],
        format(MAN[p['id']]['chars'], ','), p['published']))
b('\n## 三、完整 7 维表\n')
b('见 [papers/daily/backfill-%s/7dim-table.md](../papers/daily/backfill-%s/7dim-table.md)。\n' % (MMDD, MMDD))
open('reports/XR-Backfill-Report-backfill-%s.md' % MMDD, 'w', encoding='utf-8').write('\n'.join(B) + '\n')
print('backfill report chars', len('\n'.join(B)))
