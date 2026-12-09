import json, re

p = 'D:/Agent/WorkBuddy/Research/data/scores_1210/g00.json'
d = json.load(open(p, encoding='utf-8'))
d['2612.12264']['gist'] = "以预训练视频扩散 SDS 联合优化蒙皮与骨架，Hard Concrete 门控可微筛选紧凑骨架；24 个 RigXL 网格 J2B 3.53×10⁻² 优于 Pinocchio 4.98，OOD 用户完整性 3.97/5。"
d['2612.12430']['zh'] = "Hybrid3D-RL：混合空间 RL 的 3D 生成后训练"
d['2612.12430']['gist'] = "I-LRM 复用生成器几何先验从潜表示判别质量（排序准确率 88.12%），HRPO 融合渲染与潜奖励做偏好优化；90 图测试集 ULIP-2 0.2920 优于 TRELLIS.2 的 0.2874。"
d['2612.12569']['gist'] = "以 3DGS 初始化视图置信度、NeRF 搜索可信分布并蒸馏进扩散，实现连续置信度；三个基准全面领先，Masked FID 与 warping error 平均降 20.3%/20.5%。"
d['2612.12910']['gist'] = "形状模型先验加耳部 DiffusionNet 与多视角热图融合，估计 205 点耳廓关键点；55 人交叉验证 1.65mm（单视图 1.88mm），83% 平方误差沿轮廓，HRTF 中位变化 1.99dB。"
d['2612.13043']['gist'] = "记忆单元为「光线—patch 记录」，地址由相机位姿给出，读写均不估深度；重访 PSNR 比 2D 记忆高 1.1dB、比 3D 高 2.6dB，20 秒轨迹 PSNR 15.25 vs 14.62。"
d['2612.13194']['gist'] = "内容 token 加风格 token 调制每层解码器，单次前向重绘高斯化身；四风格平均 ArtFID 12.85（DGE 25.35）、耗时 0.71s vs 135s，支持强度控制与风格混合。"
d['2612.13532']['zh'] = "TouchCompass：分层视触觉世界动作模型"
d['2612.13532']['gist'] = "32,081 条视触觉语言动作轨迹（105 任务）加三时间尺度触觉闭环 WAM；8 项真机任务平均 73.75 分，比最强基线 50.75 高 23 分，预训练后 79.75。"
d['2612.13701']['zh'] = "Twin-in-the-Loop：共享数字孪生多体世界模型"
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

d = json.load(open(p, encoding='utf-8'))
src = open('D:/Agent/WorkBuddy/Research/data/excerpt_1210/g00.txt', encoding='utf-8').read()
ids = re.findall(r'^### (\S+) \|', src, flags=re.M)
bad = []
for k, v in d.items():
    if set(v) != {'track', 'zh', 'gist', 'scores', 'why'}:
        bad.append((k, 'keysets'))
    sc = v['scores']
    if set(sc) != {'IMP', 'NOV', 'TEC', 'EXP', 'PER', 'TRL', 'REP'}:
        bad.append((k, 'dimkeys'))
    for m, x in sc.items():
        if not (isinstance(x, int) and not isinstance(x, bool) and 1 <= x <= 5):
            bad.append((k, m, x))
    for m in ['IMP', 'NOV', 'TEC', 'EXP', 'PER', 'TRL', 'REP']:
        if re.search(m + r'=\d：', v['why']) is None:
            bad.append((k, 'why', m))
    if len(v['zh']) > 30:
        bad.append((k, 'zh_len', len(v['zh'])))
    if len(v['gist']) > 120:
        bad.append((k, 'gist_len', len(v['gist'])))
    mm = re.search(re.escape(k) + r' \| .*?track=(\S+)', src)
    if mm and mm.group(1) != v['track']:
        bad.append((k, 'track', v['track'], mm.group(1)))

print('papers:', len(d), 'src_ids:', len(ids), 'ids_match:', ids == list(d.keys()))
print('problems:', bad)
vals = [x for v in d.values() for x in v['scores'].values()]
print('scores_all_1to5_int:', all(isinstance(x, int) and 1 <= x <= 5 for x in vals))
print('avg:', round(sum(vals) / len(vals), 2), '| 5-count:', vals.count(5), '| 4-count:', vals.count(4))
