# XR 周报总结 · 2026-W44（2026-10-26 ~ 2026-11-01）

> 周期：**2026-10-26（周一）~ 2026-11-01（周日）**（ISO 周 `2026-W44`）｜ 状态：**已归档**（数据截至 2026-11-01）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 11 个批次目录：主批运行日 7 / backfill 4），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 99 篇（主批 71 / backfill 28）｜主批运行日 7 个（有稿 4 / 0 新稿 3）｜backfill 目录 4 个
- 均分 3.727（主批 3.714）｜中位 3.79｜最高 4.37（ACD-GS：非对称曲率感知致密化的 3D 高…，A）
- S 级 0 篇（沿用各日判定）
- 覆盖 8 个 L1（三维表征与渲染 25 / 空间感知与建图定位 23 / 感知与认知 11 / 生成与世界模型 10）｜证据 FULL 97 / PARTIAL 2 / ABSTRACT_ONLY 0
- 环比 2026-W43：篇数 -56（155→99）｜均分 +0.234（3.493→3.727）｜最高 -0.20（4.57→4.37）｜S -5

- 证据：FULL 97 / PARTIAL 2 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：未标注 99

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2610.39399](https://arxiv.org/abs/2610.39399) | ACD-GS：非对称曲率感知致密化的 3D 高斯泼溅 | 三维表征与渲染 | 4.37 | A | ACD-GS 以渲染深度二阶曲率为先验非对称调控克隆/分裂，辅以多视图光度门控与容量自适应优化，训练中原生抑制冗余高斯：三大数据集高斯数与存储平均降约 60%（DB 151.9、Mip360 274.3、T&T 150.4 MB），Deep Blending 平均 PSNR 25.12 dB、SSIM 0.834 为… | [笔记](../papers/notes/2610.39399__acd-gs-asymmetric-curvature-aware-densification-.md) |
| 2 | [2610.34263](https://arxiv.org/abs/2610.34263) | RacerGS：残差自回归上下文的 3D 高斯泼溅压缩 | 三维表征与渲染 | 4.35 | A | 哈希投影+FiLM自回归GRU+残差熵编码：较3DGS压缩150×、较Scaffold-GS 28×且更保真（+2.31/+0.56 dB）；Mip360高档13.61 MB/27.84 dB。 | [笔记](../papers/notes/2610.34263__racergs-residual-autoregressive-context-for-3d-g.md) |
| 3 | [2610.37602](https://arxiv.org/abs/2610.37602) | RESPLE2：惯性知情的非均匀 B 样条递归多传感器里程计 | 空间感知与建图定位 | 4.30 | A | 在 GrandTour、JEPLO、PPS TV、HOPPER、HANDI 等手持/履带/腿式/腿式四旋翼平台上，RESPLE2 以非均匀 B 样条 + IEKF 实现与 SOTA 相当或更优的实时估计：JEPLO 全部 8 条序列 APE 最低（LKIO 0.005–0.010 m），HOPPER 在 ±4 g 内… | [笔记](../papers/notes/2610.37602__resple2-inertial-informed-recursive-non-uniform-.md) |
| 4 | [2610.39745](https://arxiv.org/abs/2610.39745) | UniffordInteractor：人-多物体交互的统一可承受性推理 | 化身与人体 | 4.30 | A | UniffordInteractor 提出“先推理后交互”框架：微调 3D-MLLM 的统一可承受性推理器联合预测人-物与物-物 affordance，再由层级自回归生成器合成长时程多物体交互。HIMO 上 FID 1.199、C% 0.348、Coll% 0.181 均最佳，ParaHome FID 0.536；3… | [笔记](../papers/notes/2610.39745__uniffordinteractor-reasoning-the-unified-afforda.md) |
| 5 | [2610.38951](https://arxiv.org/abs/2610.38951) | GradSplat：前向传播内梯度精化的前馈 3D 高斯泼溅 | 三维表征与渲染 | 4.27 | A | GradSplat 在前馈 3DGS 前向传播内执行学习式梯度步自 refined 高斯：RealEstate10K 两套六视图协议 PSNR/SSIM 均列 9 法最佳（窄 33.683 dB/0.9593，宽 26.755/0.8993），单模型支持 6→42 视图且 42 视图 PSNR 34.801 dB；D… | [笔记](../papers/notes/2610.38951__gradsplat-gradients-inside-the-forward-pass-for-.md) |
| 6 | [2610.40495](https://arxiv.org/abs/2610.40495) | LucidLyra：前馈生成式可查询 3D 场景重建与联合理解 | 三维表征与渲染 | 4.22 | A | LucidLyra 以视频扩散模型为骨干兼作监督源，把冻结 2D 基础模型（SAM/RADSeg）知识经多任务蒸馏进前馈 Gaussian 解码器，从单图产出带几何、外观、语义与实例特征的可查询 3DGS。LucidLyra-SDG 上 mIoU 64.1、mTrackPR 21.5，较最强基线 +31.7 与 +9… | [笔记](../papers/notes/2610.40495__lucidlyra-feed-forward-generative-3d-scene-recon.md) |
| 7 | [2610.37036](https://arxiv.org/abs/2610.37036) | GraftRay：路径追踪的物理一致网格插入高斯场景 | 生成与世界模型 | 4.20 | A | 在 FIPT 合成场景上，GraftRay 以 ΔPSNR 35.17、阴影 IoU 0.76（DiffusionRenderer 版；RGB↔X 版为 34.29/0.77）刷新 mesh 插入高斯场景的 SOTA，大幅超过 IRGS（28.40/0.50）与 EAG-PT（24.26/0.40）等基线，且单卡 R… | [笔记](../papers/notes/2610.37036__graftray-physically-based-mesh-insertion-into-ga.md) |
| 8 | [2610.34233](https://arxiv.org/abs/2610.34233) | BoundedGS：高分辨率 3DGS 训练的单卡显存有界执行 | 器件触觉与系统 | 4.15 | A | 负载有界叶片执行+候选投影+紧凑梯度：6M高斯下1K–16K渲染工作集恒为1.073–1.077 GiB；五个5K场景显存9.97→1.76 GiB（-82.3%），PSNR仅降0.02 dB。 | [笔记](../papers/notes/2610.34233__boundedgs-memory-efficient-high-resolution-train.md) |
| 9 | [2610.35152](https://arxiv.org/abs/2610.35152) | CGR-GS：复杂度先验正则的可泛化人体高斯泼溅 | 化身与人体 | 4.15 | A | 以着装人体几何+纹理熵定义复杂度先验正则高斯密度：THuman2.0/2K2K/X-Humans 32.42/31.68/31.96 dB（+1.49/+1.01/+1.36）、33.96 FPS。 | [笔记](../papers/notes/2610.35152__complexity-guided-regularization-for-generalizab.md) |
| 10 | [2610.36853](https://arxiv.org/abs/2610.36853) | LingGS：几何预测与相机跟踪解耦的高保真高斯 SLAM | 空间感知与建图定位 | 4.15 | A | LingGS 把冻结流式 3D 基础模型（LingBot-Map）当虚拟 RGB-D 传感器、用直接深度残差的显式几何求解器替代模型自带相机头，在 4 个数据集上渲染 PSNR 全部最高（较基线最高 +3.1 dB，Oxford Spires 26.35 dB）、深度 L1 全部最低，ATE 较相机头最高降 87.6… | [笔记](../papers/notes/2610.36853__linggs-decoupling-feed-forward-geometry-predicti.md) |

> backfill 批次 28 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

本周无 S 级（沿用各日判定；达线但未授 S 的批次按各日口径记 A，详见各日报告）。

- **本周最高分**：ACD-GS：非对称曲率感知致密化的 3D 高斯泼溅（2610.39399，4.37，A，三维表征与渲染）：ACD-GS 以渲染深度二阶曲率为先验非对称调控克隆/分裂，辅以多视图光度门控与容量自适应优化，训练中原生抑制冗余高斯：三大数据集高斯数与存储平均降约 60%（DB 151.9、Mip360 274.3、T&T 150.4 MB），Deep Blending 平均 PSNR 25.12 dB、SSIM 0.834 为对比方法最佳且训练最快。
- **行动建议**：3DGS 生产管线的即插即用模块：三大数据集高斯数与存储平均降约 60%（DB 151.9 / Mip360 274.3 / T&T 150.4 MB）且 Deep Blending PSNR 25.12 dB 最佳、训练最快，代码已公开；极端压缩下纯显式表征容量上限使高频纹理受损（作者建议轻量 MLP 混合架构）、曲率来自渲染深度依赖当前高斯质量、与后置量化/熵编码组合未评测。

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 三维表征与渲染 | 25 | 25.3% | 3.932 | 4.37 | 0 | 22 | 3 | 0 |
| 空间感知与建图定位 | 23 | 23.2% | 3.753 | 4.30 | 0 | 17 | 6 | 0 |
| 感知与认知 | 11 | 11.1% | 3.492 | 3.92 | 0 | 6 | 4 | 1 |
| 生成与世界模型 | 10 | 10.1% | 3.706 | 4.23 | 0 | 6 | 3 | 1 |
| 评测与数据 | 9 | 9.1% | 3.621 | 4.14 | 0 | 7 | 1 | 1 |
| 化身与人体 | 8 | 8.1% | 3.765 | 4.30 | 0 | 5 | 3 | 0 |
| 器件触觉与系统 | 7 | 7.1% | 3.734 | 4.15 | 0 | 5 | 2 | 0 |
| 人机交互与界面 | 6 | 6.1% | 3.342 | 4.30 | 0 | 2 | 3 | 1 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-10-26 | `2026-10-26` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-10-26.md) · [7维表](../papers/daily/2026-10-26/7dim-table.md) · [运行日志](../papers/daily/2026-10-26/run_log.md) |
| 2026-10-27 | `2026-10-27` | 主批 | 7 | 3.547 | 3.85 | A4/B3 | [日报告](./XR-Daily-Report-2026-10-27.md) · [MOC](../papers/MOC/MOC-2026-10-27.md) · [7维表](../papers/daily/2026-10-27/7dim-table.md) · [运行日志](../papers/daily/2026-10-27/run_log.md) |
| 2026-10-27 | `backfill-1027` | backfill | 8 | 3.561 | 4.27 | A4/B4 | [backfill 报告](./XR-Backfill-Report-backfill-1027.md) · [MOC](../papers/MOC/MOC-backfill-1027.md) · [7维表](../papers/daily/backfill-1027/7dim-table.md) · [运行日志](../papers/daily/backfill-1027/run_log.md) |
| 2026-10-28 | `2026-10-28` | 主批 | 26 | 3.650 | 4.35 | A18/B6/C2 | [日报告](./XR-Daily-Report-2026-10-28.md) · [MOC](../papers/MOC/MOC-2026-10-28.md) · [7维表](../papers/daily/2026-10-28/7dim-table.md) · [运行日志](../papers/daily/2026-10-28/run_log.md) |
| 2026-10-28 | `backfill-1028` | backfill | 10 | 3.954 | 4.30 | A9/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1028.md) · [MOC](../papers/MOC/MOC-backfill-1028.md) · [7维表](../papers/daily/backfill-1028/7dim-table.md) · [运行日志](../papers/daily/backfill-1028/run_log.md) |
| 2026-10-29 | `2026-10-29` | 主批 | 20 | 3.675 | 4.30 | A14/B4/C2 | [日报告](./XR-Daily-Report-2026-10-29.md) · [MOC](../papers/MOC/MOC-2026-10-29.md) · [7维表](../papers/daily/2026-10-29/7dim-table.md) · [运行日志](../papers/daily/2026-10-29/run_log.md) |
| 2026-10-29 | `backfill-1029` | backfill | 4 | 3.657 | 3.73 | A3/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1029.md) · [MOC](../papers/MOC/MOC-backfill-1029.md) · [7维表](../papers/daily/backfill-1029/7dim-table.md) · [运行日志](../papers/daily/backfill-1029/run_log.md) |
| 2026-10-30 | `2026-10-30` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-10-30.md) · [7维表](../papers/daily/2026-10-30/7dim-table.md) · [运行日志](../papers/daily/2026-10-30/run_log.md) |
| 2026-10-31 | `2026-10-31` | 主批 | 18 | 3.914 | 4.37 | A13/B5 | [日报告](./XR-Daily-Report-2026-10-31.md) · [MOC](../papers/MOC/MOC-2026-10-31.md) · [7维表](../papers/daily/2026-10-31/7dim-table.md) · [运行日志](../papers/daily/2026-10-31/run_log.md) |
| 2026-10-31 | `backfill-1031` | backfill | 6 | 3.778 | 4.07 | A5/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1031.md) · [MOC](../papers/MOC/MOC-backfill-1031.md) · [7维表](../papers/daily/backfill-1031/7dim-table.md) · [运行日志](../papers/daily/backfill-1031/run_log.md) |
| 2026-11-01 | `2026-11-01` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-01.md) · [7维表](../papers/daily/2026-11-01/7dim-table.md) · [运行日志](../papers/daily/2026-11-01/run_log.md) |

## 六、backfill 单列（28 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2609.31418](https://arxiv.org/abs/2609.31418) | CognitiveReality：机器人无关语义高斯映射与沉浸式协同 VR 遥操作 | 人机交互与界面 | 4.30 | A | `backfill-1028` | [笔记](../papers/notes/2609.31418__cognitivereality-robot-agnostic-semantic-gaussia.md) |
| 2 | [2607.01202](https://arxiv.org/abs/2607.01202) | World from Motion：单目视频生成式动态高斯重建 | 三维表征与渲染 | 4.27 | A | `backfill-1027` | [笔记](../papers/notes/2607.01202__world-from-motion-generative-dynamic-gaussian-re.md) |
| 3 | [2609.02847](https://arxiv.org/abs/2609.02847) | RoGe：端到端隐式重建与生成的新视角合成 | 三维表征与渲染 | 4.27 | A | `backfill-1028` | [笔记](../papers/notes/2609.02847__roge-novel-view-synthesis-via-end-to-end-implici.md) |
| 4 | [2602.13444](https://arxiv.org/abs/2602.13444) | FlowHOI：语义接地的手物交互流匹配生成 | 生成与世界模型 | 4.23 | A | `backfill-1028` | [笔记](../papers/notes/2602.13444__flowhoi-flow-based-semantics-grounded-generation.md) |
| 5 | [2604.19673](https://arxiv.org/abs/2604.19673) | InHabit：基于图像基础模型的 3D 人-场景交互数据规模化生成 | 评测与数据 | 4.07 | A | `backfill-1031` | [笔记](../papers/notes/2604.19673__inhabit-scaling-3d-human-scene-interaction-data-.md) |
| 6 | [2603.28064](https://arxiv.org/abs/2603.28064) | 4DSurf：SDF 流正则的动态场景表面重建 | 空间感知与建图定位 | 4.00 | A | `backfill-1028` | [笔记](../papers/notes/2603.28064__textit-4dsurf-high-fidelity-dynamic-scene-surfac.md) |
| 7 | [2605.18553](https://arxiv.org/abs/2605.18553) | StableHand：质量感知的世界空间双手运动估计 | 化身与人体 | 4.00 | A | `backfill-1028` | [笔记](../papers/notes/2605.18553__stablehand-quality-aware-flow-matching-for-world.md) |
| 8 | [2605.07351](https://arxiv.org/abs/2605.07351) | SplitGS-Loc：高斯劈分消解多对一对应的视觉定位 | 空间感知与建图定位 | 3.94 | A | `backfill-1031` | [笔记](../papers/notes/2605.07351__disambiguating-2d-3d-correspondences-in-gaussian.md) |
| 9 | [2605.31352](https://arxiv.org/abs/2605.31352) | Haptic Sorter：触觉探索与可微操作势统一的在线形状估计与分拣 | 器件触觉与系统 | 3.93 | A | `backfill-1028` | [笔记](../papers/notes/2605.31352__haptic-sorter-a-unified-planning-framework-for-o.md) |
| 10 | [2601.00705](https://arxiv.org/abs/2601.00705) | RGS-SLAM：重思高斯 SLAM 致密化——静止采样视角 | 空间感知与建图定位 | 3.92 | A | `backfill-1027` | [笔记](../papers/notes/2601.00705__rethinking-densification-in-gaussian-slam-a-stat.md) |
| 11 | [2604.07279](https://arxiv.org/abs/2604.07279) | Mem3R：混合记忆的流式 3D 重建 | 空间感知与建图定位 | 3.92 | A | `backfill-1028` | [笔记](../papers/notes/2604.07279__mem3r-streaming-3d-reconstruction-with-hybrid-me.md) |
| 12 | [2608.05663](https://arxiv.org/abs/2608.05663) | Vorch-Streamer：实时长时文本到音视频流式化身生成 | 化身与人体 | 3.85 | A | `backfill-1027` | [笔记](../papers/notes/2608.05663__vorch-streamer-extending-human-audio-visual-gene.md) |
| 13 | [2510.01767](https://arxiv.org/abs/2510.01767) | LoBE-GS：负载均衡的高效大规模 3DGS 训练 | 三维表征与渲染 | 3.73 | A | `backfill-1029` | [笔记](../papers/notes/2510.01767__lobe-gs-load-balanced-and-efficient-3d-gaussian-.md) |
| 14 | [2608.08285](https://arxiv.org/abs/2608.08285) | Ego-OSCAR：开源头戴双目-惯性第一人称采集系统 | 器件触觉与系统 | 3.72 | A | `backfill-1031` | [笔记](../papers/notes/2608.08285__ego-oscar-egocentric-open-source-stereo-capture-.md) |
| 15 | [2605.30488](https://arxiv.org/abs/2605.30488) | CoMo3R-SLAM：学习式 3D 重建先验的协同单目稠密 SLAM | 空间感知与建图定位 | 3.72 | A | `backfill-1028` | [笔记](../papers/notes/2605.30488__como3r-slam-collaborative-monocular-dense-slam-w.md) |
| 16 | [2608.27562](https://arxiv.org/abs/2608.27562) | VidParse：免训练的第一视角流程在线解析 | 感知与认知 | 3.72 | A | `backfill-1031` | [笔记](../papers/notes/2608.27562__vidparse-online-parsing-of-egocentric-procedures.md) |
| 17 | [2604.23018](https://arxiv.org/abs/2604.23018) | AmaraSpatial-10K：空间计算与具身 AI 的 3D 资产数据集 | 评测与数据 | 3.67 | A | `backfill-1029` | [笔记](../papers/notes/2604.23018__amaraspatial-10k-a-spatially-and-semantically-al.md) |
| 18 | [2605.29583](https://arxiv.org/abs/2605.29583) | BitC-3DGS：位压缩 token 化的高容量 3DGS 水印 | 三维表征与渲染 | 3.65 | A | `backfill-1031` | [笔记](../papers/notes/2605.29583__bitc-3dgs-high-capacity-3d-gaussian-splatting-wa.md) |
| 19 | [2605.31466](https://arxiv.org/abs/2605.31466) | VolFill：体素流匹配的单图 amodal 场景重建 | 空间感知与建图定位 | 3.65 | A | `backfill-1029` | [笔记](../papers/notes/2605.31466__volfill-single-view-amodal-3d-scene-reconstructi.md) |
| 20 | [2606.01950](https://arxiv.org/abs/2606.01950) | MRO-GWM：物体中心高斯世界模型的刚体动力学预测 | 生成与世界模型 | 3.65 | A | `backfill-1028` | [笔记](../papers/notes/2606.01950__learning-action-conditional-and-object-centric-g.md) |
| 21 | [2610.25068](https://arxiv.org/abs/2610.25068) | LENS：边缘 FPGA 场景记忆——机器人定位与神经泼溅加速 | 器件触觉与系统 | 3.65 | A | `backfill-1027` | [笔记](../papers/notes/2610.25068__localization-and-neural-splatting-on-the-edge-an.md) |
| 22 | [2508.04236](https://arxiv.org/abs/2508.04236) | PIS3R：深度 3D 重建的超大视差图像拼接 | 空间感知与建图定位 | 3.58 | B | `backfill-1029` | [笔记](../papers/notes/2508.04236__pis3r-very-large-parallax-image-stitching-via-de.md) |
| 23 | [2501.12060](https://arxiv.org/abs/2501.12060) | GSVC：以 2D 高斯泼溅为基元的视频表示与压缩 | 三维表征与渲染 | 3.57 | B | `backfill-1031` | [笔记](../papers/notes/2501.12060__gsvc-efficient-video-representation-and-compress.md) |
| 24 | [2601.00913](https://arxiv.org/abs/2601.00913) | CleanGS：帕累托视图选择的免训练 3DGS 场景清理 | 三维表征与渲染 | 3.52 | B | `backfill-1028` | [笔记](../papers/notes/2601.00913__cleangs-pareto-guided-post-hoc-cleanup-of-3d-gau.md) |
| 25 | [2606.15417](https://arxiv.org/abs/2606.15417) | 从帧流到时序图：VLM 上下文学习的第一视角动作识别 | 感知与认知 | 3.50 | B | `backfill-1027` | [笔记](../papers/notes/2606.15417__from-frames-to-temporal-graphs-in-context-egocen.md) |
| 26 | [2412.01090](https://arxiv.org/abs/2412.01090) | STATIC：表面法线引导的双分支对齐与时序集成（视频单目深度一致性） | 空间感知与建图定位 | 3.15 | B | `backfill-1027` | [笔记](../papers/notes/2412.01090__static-surface-normal-guided-two-branch-alignmen.md) |
| 27 | [2503.21288](https://arxiv.org/abs/2503.21288) | 自由手牙科操作的双边触觉遥操作系统 | 器件触觉与系统 | 3.15 | B | `backfill-1027` | [笔记](../papers/notes/2503.21288__haptic-bilateral-teleoperation-system-for-free-h.md) |
| 28 | [2608.16499](https://arxiv.org/abs/2608.16499) | OccamView：对象条件化的帧预算主动 3DGS 重建视角选择 | 空间感知与建图定位 | 3.00 | B | `backfill-1027` | [笔记](../papers/notes/2608.16499__occamview-object-conditioned-view-selection-for-.md) |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **11** 个（主批 7 + backfill 4）；解析 XR 条目 **99** 条，周内按 id 去重后 **99** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（99 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
