# XR 周报总结 · 2026-W45（2026-11-02 ~ 2026-11-08）

> 周期：**2026-11-02（周一）~ 2026-11-08（周日）**（ISO 周 `2026-W45`）｜ 状态：**已归档**（数据截至 2026-11-08）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 11 个批次目录：主批运行日 7 / backfill 4），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 114 篇（主批 90 / backfill 24）｜主批运行日 7 个（有稿 5 / 0 新稿 2）｜backfill 目录 4 个
- 均分 3.434（主批 3.413）｜中位 3.57｜最高 4.57（Open-HumanScale：面向具身基础模…，S）
- S 级 1 篇：2611.06817 4.57（Open-HumanScale：面…）
- 覆盖 8 个 L1（空间感知与建图定位 29 / 三维表征与渲染 22 / 人机交互与界面 18 / 感知与认知 14）｜证据 FULL 109 / PARTIAL 5 / ABSTRACT_ONLY 0
- 环比 2026-W44：篇数 +15（99→114）｜均分 -0.293（3.727→3.434）｜最高 +0.20（4.37→4.57）｜S +1

- 证据：FULL 109 / PARTIAL 5 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：未标注 114

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2611.06817](https://arxiv.org/abs/2611.06817) | Open-HumanScale：面向具身基础模型的人机经验规模化开放配方 | 感知与认知 | 4.57 | S | 开放 50,000 小时精选第一人称语料 Open-HumanScale-50K 与全栈训练配方，系统证实下游 out-of-distribution 成功率随预训练时长遵循经验 log-linear scaling law（SR = a + b·log10 H，R²=0.877–0.971）；纯人类数据预训练的 H… | [笔记](../papers/notes/2611.06817__open-humanscale-an-open-recipe-for-scaling-human.md) |
| 2 | [2611.07902](https://arxiv.org/abs/2611.07902) | XM4D：可证全局最优几何优化的 4D 重建 | 空间感知与建图定位 | 4.36 | A | XM4D 将相机运动与非刚性变形分离，均建模为（缩放）旋转 QCQP 并经 SDP 松弛+GPU Burer–Monteiro 黎曼阶梯求解获可证全局最优（静态解 η<1e-3）：Replica/TUM 相机精度第一，可扩展至 2000 帧（55 min），DyCheck/NVIDIA/Syn4D 新视图渲染全面第一… | [笔记](../papers/notes/2611.07902__xm4d-4d-reconstruction-through-certifiable-geome.md) |
| 3 | [2610.41501](https://arxiv.org/abs/2610.41501) | VoxLution：体素进化的高保真 3D 室内场景生成 | 生成与世界模型 | 4.15 | A | VoxLution 用训练-free 的 resolution-invariant octant coding（ROC）把多分辨率稀疏体素八叉树串行化为单一序列，将室内场景生成转化为 coarse-to-fine 的逐块超分辨率；体素分辨率 1.5625 cm（比现有基线细 41%），3D-FRONT 上 FPD/F… | [笔记](../papers/notes/2610.41501__voxlution-evolving-voxels-for-high-fidelity-3d-s.md) |
| 4 | [2610.41602](https://arxiv.org/abs/2610.41602) | DrawSplat：Atlanta World 引导的隐式高斯 SLAM 室内重建 | 空间感知与建图定位 | 4.15 | A | DrawSplat 让显式点线几何先「起稿」结构、隐式神经高斯再「填充」细节，用 Atlanta World 共享重力先验把线诱导结构面转为高斯中心与法向的可微正则；Replica Apartment 上位姿误差较次优基线降 60%（1.09 cm vs MG-SLAM 2.77 cm），ScanNet 渲染 PSN… | [笔记](../papers/notes/2610.41602__drawsplat-atlanta-world-guided-implicit-gaussian.md) |
| 5 | [2611.07709](https://arxiv.org/abs/2611.07709) | AffineGS：空间变化仿射矫正解锁 3DGS 几何精度 | 三维表征与渲染 | 4.15 | A | AffineGS 实证单目深度先验存在区域相关分段线性视差畸变（全局对齐 K=1 仅 58.9% inlier，K=5 达 92.7%），提出空间变化仿射矫正+法线感知梯度正则+度量深度重对齐；MuSHRoom Abs Rel 0.0551（DN-Splatter Monodepth 0.3542 崩溃）、网格 F-… | [笔记](../papers/notes/2611.07709__affinegs-unlocking-accurate-geometry-in-3dgs-via.md) |
| 6 | [2610.41127](https://arxiv.org/abs/2610.41127) | MotorSense：视频-EMG 电机感觉表征配对数据集 | 评测与数据 | 4.14 | A | MotorSense 发布 100 小时配对 egocentric 视频与双臂 EMG 数据集，CLIP 式传感器运动对齐预训练使冻结视觉 backbone 在动作识别（EPIC-Kitchens-100 动词较最佳基线 +15.86）、3D 手重建（H2O MPJPE 降 4.63 mm）与接触重建（IoU +4.… | [笔记](../papers/notes/2610.41127__motorsense-a-video-emg-dataset-of-motoric-repres.md) |
| 7 | [2610.41833](https://arxiv.org/abs/2610.41833) | PGGT-Loc：基元接地的几何 Transformer 前馈相机定位 | 空间感知与建图定位 | 4.14 | A | Pggt-Loc 以 DUSt3R 式双分支跨模态 Transformer 把查询图像 patch 直接 grounding 到平面地图基元，单次前馈输出 6-DoF 位姿：ScanNet 上（0.2m,10°）召回 69.0%、中位误差 2.7°/0.14m，较 PlanaReLoc+Refine 三项召回平均相对… | [笔记](../papers/notes/2610.41833__pggt-loc-primitive-grounded-geometry-transformer.md) |
| 8 | [2611.08330](https://arxiv.org/abs/2611.08330) | InstantHand：单图前馈可动画 3D 高斯手部化身重建 | 化身与人体 | 4.08 | A | InstantHand 单图前馈生成 MANO 锚定的高斯手部化身，免测试时优化即达优化基线水平：InterHand2.6M 上 PSNR 26.21 dB/SSIM 0.866，HanCo 零样本差距≤0.14 dB，构建 2.84 秒、渲染 161 FPS。 | [笔记](../papers/notes/2611.08330__instanthand-feed-forward-3d-gaussian-splatting-f.md) |
| 9 | [2611.08288](https://arxiv.org/abs/2611.08288) | HIBS：面向在线重建的分层增量 Beta 泼溅 | 空间感知与建图定位 | 4.01 | A | HIBS 将有界 beta kernel 形状参数用作几何置信度 Dial：深度可观测性+MVS/单目一致性初始化固/软原型，误差驱动重定位回收濒死原型，闭式矩匹配实现形状保持 LOD 合并；MipNeRF360(otf) PSNR 27.47（较 i3DGS +0.81 dB）、优化时间最多省 40%，CityWa… | [笔记](../papers/notes/2611.08288__hierarchical-incremental-beta-splatting-for-onli.md) |
| 10 | [2611.06020](https://arxiv.org/abs/2611.06020) | METRIC-GS：面向 3D 高斯泼溅的选择性度量尺度估计 | 空间感知与建图定位 | 4.00 | A | METRIC-GS 从 3DGS 重建自身的语义内容读取度量尺度并在证据不足时明确弃权：在 47 个 ScanNet++ 场景（配置冻结后评测）上把分位数启发式的平均尺度误差从 21.1% 降到 16.6%（其作用的 28 个场景上 9.3%），仅把 19 个弃权场景路由给 MASt3R 的选择性混合以 60% 更少… | [笔记](../papers/notes/2611.06020__metric-gs-selective-metric-scale-estimation-for-.md) |

> backfill 批次 24 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

### 1. Open-HumanScale：面向具身基础模型的人机经验规模化开放配方（2611.06817，4.57，S）

- **一句话结论**：开放 50,000 小时精选第一人称语料 Open-HumanScale-50K 与全栈训练配方，系统证实下游 out-of-distribution 成功率随预训练时长遵循经验 log-linear scaling law（SR = a + b·log10 H，R²=0.877–0.971）；纯人类数据预训练的 HumanWAM-Vanilla 经机器人 post-training 后在 RoboTwin 2.0 取得 Clean2Clean 92.08%、Clean2Random 68.88%，人机混合 + 视觉目标条件的 HumanWAM-Goal 达 92.70%/84.60%（平均 88.65%，SOTA），并把 20 项真机零样本平均成功率从 20.0% 提升至 30.5%，展现免参数更新的具身 in-context learning。

**行动建议**（摘自原子笔记）：

从事具身预训练者应按“时长 × 任务/场景多样性联合缩放”组织语料；混合人机数据时用 1:1 robot-balanced batch 防止人体数据稀释本体控制监督，并优先采用统一度量 EEF 空间 + 视觉目标条件实现免微调部署。

- **赛道**：感知与认知 ｜ 证据：FULL ｜ [笔记](../papers/notes/2611.06817__open-humanscale-an-open-recipe-for-scaling-human.md)

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 空间感知与建图定位 | 29 | 25.4% | 3.614 | 4.36 | 0 | 16 | 10 | 3 |
| 三维表征与渲染 | 22 | 19.3% | 3.606 | 4.15 | 0 | 12 | 9 | 1 |
| 人机交互与界面 | 18 | 15.8% | 2.764 | 3.88 | 0 | 2 | 5 | 11 |
| 感知与认知 | 14 | 12.3% | 3.531 | 4.57 | 1 | 4 | 8 | 1 |
| 化身与人体 | 10 | 8.8% | 3.715 | 4.08 | 0 | 8 | 2 | 0 |
| 器件触觉与系统 | 8 | 7.0% | 3.111 | 3.38 | 0 | 0 | 6 | 2 |
| 评测与数据 | 8 | 7.0% | 3.592 | 4.14 | 0 | 3 | 4 | 1 |
| 生成与世界模型 | 5 | 4.4% | 3.488 | 4.15 | 0 | 2 | 2 | 1 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-11-02 | `2026-11-02` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-02.md) · [7维表](../papers/daily/2026-11-02/7dim-table.md) · [运行日志](../papers/daily/2026-11-02/run_log.md) |
| 2026-11-03 | `2026-11-03` | 主批 | 11 | 3.563 | 4.15 | A7/B2/C2 | [日报告](./XR-Daily-Report-2026-11-03.md) · [MOC](../papers/MOC/MOC-2026-11-03.md) · [7维表](../papers/daily/2026-11-03/7dim-table.md) · [运行日志](../papers/daily/2026-11-03/run_log.md) |
| 2026-11-03 | `backfill-1103` | backfill | 2 | 3.650 | 3.72 | A1/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1103.md) · [MOC](../papers/MOC/MOC-backfill-1103.md) · [7维表](../papers/daily/backfill-1103/7dim-table.md) · [运行日志](../papers/daily/backfill-1103/run_log.md) |
| 2026-11-04 | `2026-11-04` | 主批 | 35 | 3.239 | 3.93 | A13/B12/C10 | [日报告](./XR-Daily-Report-2026-11-04.md) · [MOC](../papers/MOC/MOC-2026-11-04.md) · [7维表](../papers/daily/2026-11-04/7dim-table.md) · [运行日志](../papers/daily/2026-11-04/run_log.md) |
| 2026-11-04 | `backfill-1104` | backfill | 8 | 3.176 | 3.58 | B5/C3 | [backfill 报告](./XR-Backfill-Report-backfill-1104.md) · [MOC](../papers/MOC/MOC-backfill-1104.md) · [7维表](../papers/daily/backfill-1104/7dim-table.md) · [运行日志](../papers/daily/backfill-1104/run_log.md) |
| 2026-11-05 | `2026-11-05` | 主批 | 9 | 3.449 | 3.99 | A5/B2/C2 | [日报告](./XR-Daily-Report-2026-11-05.md) · [MOC](../papers/MOC/MOC-2026-11-05.md) · [7维表](../papers/daily/2026-11-05/7dim-table.md) · [运行日志](../papers/daily/2026-11-05/run_log.md) |
| 2026-11-05 | `backfill-1105` | backfill | 8 | 3.578 | 3.87 | A3/B5 | [backfill 报告](./XR-Backfill-Report-backfill-1105.md) · [MOC](../papers/MOC/MOC-backfill-1105.md) · [7维表](../papers/daily/backfill-1105/7dim-table.md) · [运行日志](../papers/daily/backfill-1105/run_log.md) |
| 2026-11-06 | `2026-11-06` | 主批 | 12 | 3.668 | 4.57 | S1/A5/B6 | [日报告](./XR-Daily-Report-2026-11-06.md) · [MOC](../papers/MOC/MOC-2026-11-06.md) · [7维表](../papers/daily/2026-11-06/7dim-table.md) · [运行日志](../papers/daily/2026-11-06/run_log.md) |
| 2026-11-06 | `backfill-1106` | backfill | 6 | 3.837 | 4.10 | A5/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1106.md) · [MOC](../papers/MOC/MOC-backfill-1106.md) · [7维表](../papers/daily/backfill-1106/7dim-table.md) · [运行日志](../papers/daily/backfill-1106/run_log.md) |
| 2026-11-07 | `2026-11-07` | 主批 | 23 | 3.459 | 4.36 | A8/B12/C3 | [日报告](./XR-Daily-Report-2026-11-07.md) · [MOC](../papers/MOC/MOC-2026-11-07.md) · [7维表](../papers/daily/2026-11-07/7dim-table.md) · [运行日志](../papers/daily/2026-11-07/run_log.md) |
| 2026-11-08 | `2026-11-08` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-08.md) · [7维表](../papers/daily/2026-11-08/7dim-table.md) · [运行日志](../papers/daily/2026-11-08/run_log.md) |

## 六、backfill 单列（24 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2506.07886](https://arxiv.org/abs/2506.07886) | EgoM2P：第一人称多模态多任务预训练 | 感知与认知 | 4.10 | A | `backfill-1106` | [笔记](../papers/notes/2506.07886__egom2p-egocentric-multimodal-multitask-pretraini.md) |
| 2 | [2511.17747](https://arxiv.org/abs/2511.17747) | AEGIS：以对抗扰动保护 3D 面部化身隐私 | 化身与人体 | 4.08 | A | `backfill-1106` | [笔记](../papers/notes/2511.17747__aegis-preserving-privacy-of-3d-facial-avatars-wi.md) |
| 3 | [2401.08739](https://arxiv.org/abs/2401.08739) | EgoGen：第一人称合成数据生成器 | 感知与认知 | 3.92 | A | `backfill-1106` | [笔记](../papers/notes/2401.08739__egogen-an-egocentric-synthetic-data-generator.md) |
| 4 | [2606.29494](https://arxiv.org/abs/2606.29494) | VCS-SLAM：可见性一致的语义融合 3D 高斯 SLAM | 空间感知与建图定位 | 3.87 | A | `backfill-1105` | [笔记](../papers/notes/2606.29494__vcs-slam-visibility-consistent-semantic-fusion-f.md) |
| 5 | [2606.03994](https://arxiv.org/abs/2606.03994) | SimuScene：物理在环的单图仿真就绪组合式三维场景重建 | 空间感知与建图定位 | 3.79 | A | `backfill-1105` | [笔记](../papers/notes/2606.03994__simuscene-simulation-ready-compositional-3d-scen.md) |
| 6 | [2603.07604](https://arxiv.org/abs/2603.07604) | EmbedTalk：以高斯嵌入进行说话头合成 | 化身与人体 | 3.73 | A | `backfill-1105` | [笔记](../papers/notes/2603.07604__embedtalk-talking-head-synthesis-using-gaussian-.md) |
| 7 | [2511.11231](https://arxiv.org/abs/2511.11231) | DiTGaze：几何条件扩散增强的少样本视线估计 | 空间感知与建图定位 | 3.72 | A | `backfill-1103` | [笔记](../papers/notes/2511.11231__ditgaze-geometry-conditioned-diffusion-augmentat.md) |
| 8 | [2604.24033](https://arxiv.org/abs/2604.24033) | EvSLAM：面向高速机动的事件相机 SLAM 基准 | 评测与数据 | 3.69 | A | `backfill-1106` | [笔记](../papers/notes/2604.24033__event-based-slam-benchmark-for-high-speed-maneuv.md) |
| 9 | [2607.14836](https://arxiv.org/abs/2607.14836) | PIDiffSign：基于扩散的运动学动力学模型的三维手语产生 | 化身与人体 | 3.67 | A | `backfill-1106` | [笔记](../papers/notes/2607.14836__a-diffusion-based-kinematics-and-dynamics-model-.md) |
| 10 | [2603.22174](https://arxiv.org/abs/2603.22174) | AR 引导机器人超声联合锥束 CT 用于脊柱操作的可行性 | 人机交互与界面 | 3.58 | B | `backfill-1104` | [笔记](../papers/notes/2603.22174__feasibility-of-augmented-reality-guided-robotic-.md) |
| 11 | [2512.17541](https://arxiv.org/abs/2512.17541) | FLEG：经紧凑语义表示的任意视角前馈语言嵌入高斯泼溅 | 三维表征与渲染 | 3.58 | B | `backfill-1104` | [笔记](../papers/notes/2512.17541__fleg-feed-forward-language-embedded-gaussian-spl.md) |
| 12 | [2602.21535](https://arxiv.org/abs/2602.21535) | AdaGS：置信门控扩散自适应的无位姿稀疏视图 3DGS 重建 | 空间感知与建图定位 | 3.58 | B | `backfill-1103` | [笔记](../papers/notes/2602.21535__adags-confidence-gated-diffusion-adaptation-for-.md) |
| 13 | [2607.18539](https://arxiv.org/abs/2607.18539) | AniGS：桥接渲染与扩散先验的三维场景动画 | 三维表征与渲染 | 3.58 | B | `backfill-1105` | [笔记](../papers/notes/2607.18539__anigs-bridging-rendering-and-diffusion-prior-for.md) |
| 14 | [2606.01643](https://arxiv.org/abs/2606.01643) | 手语产生中的条件崩塌：一项诊断与覆盖度论证 | 评测与数据 | 3.57 | B | `backfill-1105` | [笔记](../papers/notes/2606.01643__conditional-collapse-in-sign-language-production.md) |
| 15 | [2611.00177](https://arxiv.org/abs/2611.00177) | AuroraWorld：面向机器人操作中外部到第一人称视频生成的结构化 4D 世界建模 | 生成与世界模型 | 3.56 | B | `backfill-1106` | [笔记](../papers/notes/2611.00177__auroraworld-structured-4d-world-modeling-for-exo.md) |
| 16 | [2608.00232](https://arxiv.org/abs/2608.00232) | 手术增强现实中的实时视觉遮挡检测 | 人机交互与界面 | 3.51 | B | `backfill-1105` | [笔记](../papers/notes/2608.00232__real-time-visual-obstruction-detection-in-surgic.md) |
| 17 | [2509.10759](https://arxiv.org/abs/2509.10759) | 4D 高斯光线追踪：基于物理的相机效应数据生成 | 三维表征与渲染 | 3.43 | B | `backfill-1104` | [笔记](../papers/notes/2509.10759__every-camera-effect-every-time-all-at-once-4d-ga.md) |
| 18 | [2603.16016](https://arxiv.org/abs/2603.16016) | FlatLands：单张第一视角图像的室内地板图补全 | 空间感知与建图定位 | 3.37 | B | `backfill-1105` | [笔记](../papers/notes/2603.16016__flatlands-indoor-floormap-completion-from-a-sing.md) |
| 19 | [2606.18588](https://arxiv.org/abs/2606.18588) | Splaxel：经像素级通信的高效分布式 3D 高斯泼溅训练 | 器件触觉与系统 | 3.31 | B | `backfill-1104` | [笔记](../papers/notes/2606.18588__splaxel-efficient-distributed-training-of-3d-gau.md) |
| 20 | [2606.26364](https://arxiv.org/abs/2606.26364) | 「真实的狗耳」：主动与被动触觉对非人类身体部件具身的影响 | 器件触觉与系统 | 3.20 | B | `backfill-1105` | [笔记](../papers/notes/2606.26364__having-dog-ears-for-real-effects-of-active-and-p.md) |
| 21 | [2508.13537](https://arxiv.org/abs/2508.13537) | EAvatar：以生成式几何先验进行表情感知的头部化身重建 | 化身与人体 | 3.08 | B | `backfill-1104` | [笔记](../papers/notes/2508.13537__eavatar-expression-aware-head-avatar-reconstruct.md) |
| 22 | [2607.20790](https://arxiv.org/abs/2607.20790) | VR 的眼部验证 | 感知与认知 | 2.93 | C | `backfill-1104` | — |
| 23 | [2511.20348](https://arxiv.org/abs/2511.20348) | 数字孪生 3D 世界重建中的材质感知高斯泼溅 | 空间感知与建图定位 | 2.78 | C | `backfill-1104` | — |
| 24 | [2605.05155](https://arxiv.org/abs/2605.05155) | Aes3D：3D 高斯泼溅的美学评估 | 评测与数据 | 2.72 | C | `backfill-1104` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **11** 个（主批 7 + backfill 4）；解析 XR 条目 **114** 条，周内按 id 去重后 **114** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（114 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
