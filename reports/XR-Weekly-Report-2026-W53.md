# XR 周报总结 · 2026-W53（2026-12-28 ~ 2027-01-03）

> 周期：**2026-12-28（周一）~ 2027-01-03（周日）**（ISO 周 `2026-W53`）｜ 状态：**进行中**（数据截至 2027-01-02；本周尚未结束，后续每日运行自动刷新，周结束后自动归档）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 10 个批次目录：主批运行日 6 / backfill 4），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 258 篇（主批 217 / backfill 41）｜主批运行日 6 个（有稿 4 / 0 新稿 2）｜backfill 目录 4 个
- 均分 3.536（主批 3.539）｜中位 3.63｜最高 4.45（DGV-DLIVO：退化导引的激光雷达-惯性-…，A）
- S 级 0 篇（沿用各日判定）
- 覆盖 8 个 L1（三维表征与渲染 61 / 生成与世界模型 57 / 空间感知与建图定位 52 / 化身与人体 32）｜证据 FULL 251 / PARTIAL 7 / ABSTRACT_ONLY 0
- 环比 2026-W52：篇数 -77（335→258）｜均分 -0.064（3.600→3.536）｜最高 -0.05（4.50→4.45）｜S +0

- 证据：FULL 251 / PARTIAL 7 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：KW 118 / RESIDUAL_ADOPT 56 / replace 41 / TITLE_EXTRA 23 / KW_COOCC 20

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2612.43772](https://arxiv.org/abs/2612.43772) | 接力强迫：1.58次网络函数评估下的实时流式视频生成 | 生成与世界模型 | 4.22 | A | 通过先在流式机制下训练接力教师再做展开轨迹蒸馏，系统在一点五八次网络评估下同时超越四步基线的画质与两倍以上的前代实时吞吐，但用户研究仅来自内部二十一人。 | [笔记](../papers/notes/2612.43772__relay-forcing-streaming.md) |
| 2 | [2612.47147](https://arxiv.org/abs/2612.47147) | PixelWorld：LLM直接编写并执行像素程序生成物理一致视频 | 生成与世界模型 | 4.20 | A | LLM写Python直接生成RGB帧，在9个基准主指标领先：Physics-IQ达60.46（最佳视频模型51.11），PCVE达0.788。 | [笔记](../papers/notes/2612.47147__pixelworld-pixel-programming.md) |
| 3 | [2612.44390](https://arxiv.org/abs/2612.44390) | CRISP-SLAM：免标定、旋转一致、前馈引导的公里级驾驶单目 SLAM | 空间感知与建图定位 | 4.16 | A | 通过建模并在因子图中联合估计前馈几何网络的系统性旋转偏差，配合回环门控的相机内参自标定，免内参单目SLAM可在公里级驾驶路线上实现低漂移实时定位。 | [笔记](../papers/notes/2612.44390__crisp-slam.md) |
| 4 | [2612.43654](https://arxiv.org/abs/2612.43654) | GOLD：基于Utonia蒸馏特征的无重力方向不变激光雷达位置识别 | 空间感知与建图定位 | 4.15 | A | GOLD通过随机旋转蒸馏Utonia获得方向不变点特征，在任意倾侧旋转下R@1波动不超3.1个百分点且Oxford forests召回90.6%远超BEVPlace++的48.9%，代码与权重均已开放。 | [笔记](../papers/notes/2612.43654__gold-lidar-place-rec.md) |
| 5 | [2612.45474](https://arxiv.org/abs/2612.45474) | OpenWorldWM一致性基准：视频世界模型的熟悉度鸿沟与免训练3D引导 | 评测与数据 | 4.15 | A | 基准发现5个世界模型熟悉物体RVF/EVF比陌生高13.9/16.8分，免训练3D引导将鸿沟缩至4.8/2.6分。 | [笔记](../papers/notes/2612.45474__open-world-world-model-consistency.md) |
| 6 | [2612.46525](https://arxiv.org/abs/2612.46525) | OmniNWM-fast：实时交互式四维驾驶世界模型 | 生成与世界模型 | 4.15 | A | 八卡生成达 19.2/31.5 FPS，长时 FVD 较 OmniDreams 降 70.3%，单卡新视角查询达 29 Hz。 | [笔记](../papers/notes/2612.46525__omninwm-fast-4d-driving.md) |
| 7 | [2612.47900](https://arxiv.org/abs/2612.47900) | HighVisc-GS：参考系锚定隐式MPM高粘度材料仿真 | 三维表征与渲染 | 4.15 | A | HighVisc-GS以参考系固定权重隐式MPM驱动高粘度仿真，泊肃叶流误差1.8%–2.9%（PhysGaussian为24%–130%），Cross-Couette误差2.2%–4.2%（17.3%–91.2%）。 | [笔记](../papers/notes/2612.47900__highvisc-gs-viscous-sim.md) |
| 8 | [2612.48815](https://arxiv.org/abs/2612.48815) | Dual-Sim：物理与生成互锁的机器人操作世界模拟器 | 生成与世界模型 | 4.15 | A | 以运动学带噪反演做播种，Dual-Sim 的 EWMScore 达 64.67（基线 59.11），零样本 Franka 轨迹精度 32.52（基线 14.59），与真机成功率 Pearson r 最高 0.99。 | [笔记](../papers/notes/2612.48815__dual-sim-physical-generative-simulator.md) |
| 9 | [2612.49221](https://arxiv.org/abs/2612.49221) | SHaRe：面向野外第一人称视频的单目与双目统一三维手部度量重建 | 化身与人体 | 4.15 | A | SHaRe以解耦的深度图接口与双眼表面精修在五个基准上将平均绝对3D关节误差降至13.51 mm（较StereoHand的28.23 mm降低52.1%），单目同权重亦达20.70 mm并优于对方双目输入。 | [笔记](../papers/notes/2612.49221__share-stereo-3d-hand-reconstruction-egoc.md) |
| 10 | [2612.41623](https://arxiv.org/abs/2612.41623) | 3DProgramWorld：面向稠密三维动力学的可编程世界模型学习 | 生成与世界模型 | 4.13 | A | 3DProgramWorld让LLM编写并迭代自带学习算法的可执行三维物理程序，仅学172回合练习数据即在BEHAVIOR-1K测试误差1.92 cm优于PointWorld的2.13 cm，推理无需GPU。 | [笔记](../papers/notes/2612.41623__3dprogramworld.md) |

> backfill 批次 41 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

本周无 S 级（沿用各日判定；达线但未授 S 的批次按各日口径记 A，详见各日报告）。

- **本周最高分**：接力强迫：1.58次网络函数评估下的实时流式视频生成（2612.43772，4.22，A，生成与世界模型）：通过先在流式机制下训练接力教师再做展开轨迹蒸馏，系统在一点五八次网络评估下同时超越四步基线的画质与两倍以上的前代实时吞吐，但用户研究仅来自内部二十一人。
- **行动建议**：研发XR实时交互世界模型的团队应优先关注其接力教师初始化与后段GAN调度，可直接复用到自研少步流式学生模型上。工程部署时需先在目标消费级GPU（如RTX 4090/5090）上实测量化后的帧率与动作到画面延迟，并谨慎对待内部用户研究结论，补充外部用户盲测。

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 三维表征与渲染 | 61 | 23.6% | 3.511 | 4.15 | 0 | 28 | 27 | 6 |
| 生成与世界模型 | 57 | 22.1% | 3.687 | 4.22 | 0 | 40 | 11 | 6 |
| 空间感知与建图定位 | 52 | 20.2% | 3.613 | 4.45 | 0 | 30 | 17 | 5 |
| 化身与人体 | 32 | 12.4% | 3.566 | 4.15 | 0 | 17 | 12 | 3 |
| 人机交互与界面 | 16 | 6.2% | 3.036 | 3.80 | 0 | 2 | 4 | 10 |
| 评测与数据 | 16 | 6.2% | 3.491 | 4.15 | 0 | 6 | 9 | 1 |
| 器件触觉与系统 | 12 | 4.7% | 3.348 | 4.00 | 0 | 6 | 4 | 2 |
| 感知与认知 | 12 | 4.7% | 3.445 | 4.00 | 0 | 7 | 3 | 2 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-12-28 | `2026-12-28` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-28.md) · [7维表](../papers/daily/2026-12-28/7dim-table.md) · [运行日志](../papers/daily/2026-12-28/run_log.md) |
| 2026-12-29 | `2026-12-29` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-29.md) · [7维表](../papers/daily/2026-12-29/7dim-table.md) · [运行日志](../papers/daily/2026-12-29/run_log.md) |
| 2026-12-30 | `2026-12-30` | 主批 | 76 | 3.442 | 4.22 | A35/B25/C16 | [日报告](./XR-Daily-Report-2026-12-30.md) · [MOC](../papers/MOC/MOC-2026-12-30.md) · [7维表](../papers/daily/2026-12-30/7dim-table.md) · [运行日志](../papers/daily/2026-12-30/run_log.md) |
| 2026-12-30 | `backfill-1230` | backfill | 13 | 3.432 | 4.20 | A5/B6/C2 | [backfill 报告](./XR-Backfill-Report-1230.md) · [MOC](../papers/MOC/MOC-backfill-1230.md) · [7维表](../papers/daily/backfill-1230/7dim-table.md) · [运行日志](../papers/daily/backfill-1230/run_log.md) |
| 2026-12-31 | `2026-12-31` | 主批 | 43 | 3.674 | 4.20 | A30/B9/C4 | [日报告](./XR-Daily-Report-2026-12-31.md) · [MOC](../papers/MOC/MOC-2026-12-31.md) · [7维表](../papers/daily/2026-12-31/7dim-table.md) · [运行日志](../papers/daily/2026-12-31/run_log.md) |
| 2026-12-31 | `backfill-1231` | backfill | 12 | 3.674 | 4.45 | A9/B2/C1 | [backfill 报告](./XR-Backfill-Report-1231.md) · [MOC](../papers/MOC/MOC-backfill-1231.md) · [7维表](../papers/daily/backfill-1231/7dim-table.md) · [运行日志](../papers/daily/backfill-1231/run_log.md) |
| 2027-01-01 | `2027-01-01` | 主批 | 57 | 3.552 | 4.15 | A30/B21/C6 | [日报告](./XR-Daily-Report-2027-01-01.md) · [MOC](../papers/MOC/MOC-2027-01-01.md) · [7维表](../papers/daily/2027-01-01/7dim-table.md) · [运行日志](../papers/daily/2027-01-01/run_log.md) |
| 2027-01-01 | `backfill-0101` | backfill | 10 | 3.524 | 4.07 | A5/B5 | [backfill 报告](./XR-Backfill-Report-0101.md) · [MOC](../papers/MOC/MOC-backfill-0101.md) · [7维表](../papers/daily/backfill-0101/7dim-table.md) · [运行日志](../papers/daily/backfill-0101/run_log.md) |
| 2027-01-02 | `2027-01-02` | 主批 | 41 | 3.557 | 4.15 | A21/B14/C6 | [日报告](./XR-Daily-Report-2027-01-02.md) · [MOC](../papers/MOC/MOC-2027-01-02.md) · [7维表](../papers/daily/2027-01-02/7dim-table.md) · [运行日志](../papers/daily/2027-01-02/run_log.md) |
| 2027-01-02 | `backfill-0102` | backfill | 6 | 3.412 | 3.77 | A1/B5 | [backfill 报告](./XR-Backfill-Report-0102.md) · [MOC](../papers/MOC/MOC-backfill-0102.md) · [7维表](../papers/daily/backfill-0102/7dim-table.md) · [运行日志](../papers/daily/backfill-0102/run_log.md) |

## 六、backfill 单列（41 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2611.22385](https://arxiv.org/abs/2611.22385) | DGV-DLIVO：退化导引的激光雷达-惯性-视觉里程计 | 空间感知与建图定位 | 4.45 | A | `backfill-1231` | [笔记](../papers/notes/2611.22385__dgv-dlivo-tunnel-fusion.md) |
| 2 | [2609.38123](https://arxiv.org/abs/2609.38123) | HelixWorld：实时交互式音视世界模型 | 生成与世界模型 | 4.20 | A | `backfill-1230` | [笔记](../papers/notes/2609.38123__helixworld-av-world-model.md) |
| 3 | [2605.15141](https://arxiv.org/abs/2605.15141) | Causal Forcing++：因果一致性蒸馏驱动少步自回归视频生成 | 生成与世界模型 | 4.07 | A | `backfill-0101` | [笔记](../papers/notes/2605.15141__causal-forcing-plus-plus-distillation.md) |
| 4 | [2605.23889](https://arxiv.org/abs/2605.23889) | HorizonStream：用于流式三维重建的长时域注意力 | 空间感知与建图定位 | 4.05 | A | `backfill-1230` | [笔记](../papers/notes/2605.23889__horizonstream-streaming-3d.md) |
| 5 | [2610.39585](https://arxiv.org/abs/2610.39585) | TactoHand：从视频学习基于几何的手部表面稠密交互场 | 化身与人体 | 4.00 | A | `backfill-1230` | [笔记](../papers/notes/2610.39585__tactohand-fields.md) |
| 6 | [2609.38985](https://arxiv.org/abs/2609.38985) | MeshOctave：基于顶点分裂与重连级联的原生三维网格生成 | 生成与世界模型 | 3.90 | A | `backfill-1231` | [笔记](../papers/notes/2609.38985__meshoctave-split-rewire-mesh.md) |
| 7 | [2511.17185](https://arxiv.org/abs/2511.17185) | PostCam：查询共享交叉注意力实现可控新视角视频生成 | 生成与世界模型 | 3.85 | A | `backfill-0101` | [笔记](../papers/notes/2511.17185__postcam-query-shared-cross-attention.md) |
| 8 | [2604.05638](https://arxiv.org/abs/2604.05638) | PanopticQuery：4D场景统一查询时推理 | 感知与认知 | 3.85 | A | `backfill-1231` | [笔记](../papers/notes/2604.05638__panopticquery-4d-query-reasoning.md) |
| 9 | [2604.09201](https://arxiv.org/abs/2604.09201) | CT-1：视觉-语言-相机模型向相机可控视频生成迁移空间推理知识 | 生成与世界模型 | 3.85 | A | `backfill-1231` | [笔记](../papers/notes/2604.09201__ct1-camera-video-control.md) |
| 10 | [2606.06891](https://arxiv.org/abs/2606.06891) | Stream3D-VLM：增量几何先验驱动的在线三维空间理解 | 感知与认知 | 3.85 | A | `backfill-1231` | [笔记](../papers/notes/2606.06891__stream3d-vlm-online-geometry.md) |
| 11 | [2608.20335](https://arxiv.org/abs/2608.20335) | 4DAnyone：从随手单目视频重建可自由视角4D人体 | 化身与人体 | 3.85 | A | `backfill-1231` | [笔记](../papers/notes/2608.20335__4danyone-monocular-4d-avatar.md) |
| 12 | [2609.27656](https://arxiv.org/abs/2609.27656) | InternW0：异步多频世界模型驱动低延迟真机交互 | 生成与世界模型 | 3.85 | A | `backfill-0101` | [笔记](../papers/notes/2609.27656__internw0-world-model.md) |
| 13 | [2608.05920](https://arxiv.org/abs/2608.05920) | FlaRe：浮平面辐射网络统一神经场景编辑与光线追踪 | 三维表征与渲染 | 3.77 | A | `backfill-0101` | [笔记](../papers/notes/2608.05920__flare-radiance-networks.md) |
| 14 | [2609.23797](https://arxiv.org/abs/2609.23797) | MoSAT：基于空间音频与文本描述的人体动作生成 | 化身与人体 | 3.77 | A | `backfill-0102` | [笔记](../papers/notes/2609.23797__mosat-spatial-audio-text-motion.md) |
| 15 | [2407.13337](https://arxiv.org/abs/2407.13337) | 基于代价体融合的长期三维点跟踪 | 空间感知与建图定位 | 3.70 | A | `backfill-1230` | [笔记](../papers/notes/2407.13337__3d-point-tracking-cost-volume.md) |
| 16 | [2606.03499](https://arxiv.org/abs/2606.03499) | Poison-3DGS：3D高斯泼溅投毒可检测性的分阶段基准 | 评测与数据 | 3.70 | A | `backfill-1231` | [笔记](../papers/notes/2606.03499__poison-3dgs-stage-detection.md) |
| 17 | [2508.02106](https://arxiv.org/abs/2508.02106) | Human-X：自回归扩散与强化学习协同的实时物理交互合成 | 化身与人体 | 3.65 | A | `backfill-0101` | [笔记](../papers/notes/2508.02106__human-x-motion-synthesis.md) |
| 18 | [2605.30940](https://arxiv.org/abs/2605.30940) | SwanSphere：面向全景视频与文本的流式空间音频生成框架 | 器件触觉与系统 | 3.65 | A | `backfill-1231` | [笔记](../papers/notes/2605.30940__swansphere-streaming-spatial-audio.md) |
| 19 | [2606.07514](https://arxiv.org/abs/2606.07514) | UniSHARP：通用相机的单目高斯视图合成 | 三维表征与渲染 | 3.65 | A | `backfill-1231` | [笔记](../papers/notes/2606.07514__unisharp-universal-view-synthesis.md) |
| 20 | [2610.34415](https://arxiv.org/abs/2610.34415) | 基于可执行规划与自蒸馏 Transfusion 的空间音频生成与编辑 | 器件触觉与系统 | 3.63 | A | `backfill-1230` | [笔记](../papers/notes/2610.34415__ambit-spatial-audio.md) |
| 21 | [2508.20080](https://arxiv.org/abs/2508.20080) | Seam360GS：面向真实双鱼眼全向图像的无缝360度高斯泼溅 | 三维表征与渲染 | 3.58 | B | `backfill-1230` | [笔记](../papers/notes/2508.20080__seam360gs-dual-fisheye.md) |
| 22 | [2509.23888](https://arxiv.org/abs/2509.23888) | AssemblyHands-X：首个无标记3D手-身协同动作理解基准 | 化身与人体 | 3.57 | B | `backfill-0101` | [笔记](../papers/notes/2509.23888__assemblyhands-x.md) |
| 23 | [2612.43471](https://arxiv.org/abs/2612.43471) | LumiOmini：空间对齐的室内图像交互式光照编辑 | 三维表征与渲染 | 3.55 | B | `backfill-0102` | [笔记](../papers/notes/2612.43471__lumiomini-spatial-lighting-editing.md) |
| 24 | [2406.00434](https://arxiv.org/abs/2406.00434) | MoDGS：融合深度先验的随意单目视频动态高斯泼溅 | 三维表征与渲染 | 3.50 | B | `backfill-1230` | [笔记](../papers/notes/2406.00434__modgs-mono-dynamic-gs.md) |
| 25 | [2512.22808](https://arxiv.org/abs/2512.22808) | EgoReAct：由第一人称视频实时驱动的三维人体反应生成 | 化身与人体 | 3.50 | B | `backfill-0102` | [笔记](../papers/notes/2512.22808__egoreact-egocentric-reaction-generation.md) |
| 26 | [2604.01207](https://arxiv.org/abs/2604.01207) | TRACE：基于实体重建与几何对齐上下文视频掩码的高保真 3D 场景编辑 | 三维表征与渲染 | 3.50 | B | `backfill-0102` | [笔记](../papers/notes/2604.01207__trace-mesh-guided-3dgs-editing.md) |
| 27 | [2507.11971](https://arxiv.org/abs/2507.11971) | HPR3D：用于高保真三维重建与可控编辑的层级代理表示 | 三维表征与渲染 | 3.43 | B | `backfill-1230` | [笔记](../papers/notes/2507.11971__hpr3d-proxy-reconstruction.md) |
| 28 | [2605.07604](https://arxiv.org/abs/2605.07604) | SAM 3D Animal：可提示的野外多动物三维重建 | 空间感知与建图定位 | 3.30 | B | `backfill-1231` | [笔记](../papers/notes/2605.07604__sam-3d-animal-promptable.md) |
| 29 | [2506.23042](https://arxiv.org/abs/2506.23042) | AutoOpti3DGS：可学习小波频域调度实现高斯泼溅稀疏化 | 三维表征与渲染 | 3.28 | B | `backfill-0101` | [笔记](../papers/notes/2506.23042__autoopti3dgs-wavelet.md) |
| 30 | [2509.09546](https://arxiv.org/abs/2509.09546) | 基于乳头状形貌的神经形态学初始滑移检测系统 | 器件触觉与系统 | 3.23 | B | `backfill-1230` | [笔记](../papers/notes/2509.09546__neurotac-scnn-slip.md) |
| 31 | [2603.20857](https://arxiv.org/abs/2603.20857) | FRoG：快速且鲁棒的形变三维高斯泼溅 | 三维表征与渲染 | 3.23 | B | `backfill-1230` | [笔记](../papers/notes/2603.20857__frog-deformable-gs.md) |
| 32 | [2607.17773](https://arxiv.org/abs/2607.17773) | FillGauss：面向 3D 高斯泼溅的细粒度填充感知撞击声音生成 | 三维表征与渲染 | 3.15 | B | `backfill-0102` | [笔记](../papers/notes/2607.17773__fillgauss-fill-aware-impact-sound.md) |
| 33 | [2608.03637](https://arxiv.org/abs/2608.03637) | 稀疏毫米波雷达：生物力学约束的人体关节角估计 | 化身与人体 | 3.15 | B | `backfill-0101` | [笔记](../papers/notes/2608.03637__radar-biomechanical-motion-estimation.md) |
| 34 | [2608.20626](https://arxiv.org/abs/2608.20626) | PULSE：基于流体逻辑顺序激励的可穿戴气动触觉单元 | 器件触觉与系统 | 3.07 | B | `backfill-1231` | [笔记](../papers/notes/2608.20626__pulse-pneumatic-haptic-sleeve.md) |
| 35 | [2505.22976](https://arxiv.org/abs/2505.22976) | LoopNav：基于闭环导航的世界模型空间一致性基准 | 评测与数据 | 3.05 | B | `backfill-0101` | [笔记](../papers/notes/2505.22976__loopnav-spatial-consistency.md) |
| 36 | [2502.09960](https://arxiv.org/abs/2502.09960) | 全局-局部遥操作接口：选择性直接映射与避奇异运动映射 | 人机交互与界面 | 3.01 | B | `backfill-1230` | [笔记](../papers/notes/2502.09960__gl-teleop-interface.md) |
| 37 | [2301.08107](https://arxiv.org/abs/2301.08107) | SHITARA：通过环形空气涡环向听障人士发送非接触触觉警报 | 器件触觉与系统 | 3.00 | B | `backfill-0102` | [笔记](../papers/notes/2301.08107__air-vortex-haptic-alarm.md) |
| 38 | [2612.41529](https://arxiv.org/abs/2612.41529) | MeshPrior：训练期三维网格先验提升人像写实度 | 化身与人体 | 3.00 | B | `backfill-0101` | [笔记](../papers/notes/2612.41529__meshprior-training-3d-portrait.md) |
| 39 | [2412.16321](https://arxiv.org/abs/2412.16321) | XR for All：产业实践者视角下的 XR 无障碍集成障碍与支持需求 | 人机交互与界面 | 2.97 | C | `backfill-1231` | — |
| 40 | [2509.19073](https://arxiv.org/abs/2509.19073) | WaveletGaussian：基于小波域扩散的稀疏视角3D高斯物体重建 | 三维表征与渲染 | 2.85 | C | `backfill-1230` | — |
| 41 | [2410.06475](https://arxiv.org/abs/2410.06475) | 三维表示方法综述：存储结构与查询能力视角 | 评测与数据 | 2.20 | C | `backfill-1230` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **10** 个（主批 6 + backfill 4）；解析 XR 条目 **258** 条，周内按 id 去重后 **258** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（258 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
