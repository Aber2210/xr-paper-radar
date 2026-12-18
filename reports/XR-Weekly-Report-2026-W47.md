# XR 周报总结 · 2026-W47（2026-11-16 ~ 2026-11-22）

> 周期：**2026-11-16（周一）~ 2026-11-22（周日）**（ISO 周 `2026-W47`）｜ 状态：**已归档**（数据截至 2026-11-22）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 12 个批次目录：主批运行日 7 / backfill 5），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 147 篇（主批 129 / backfill 18）｜主批运行日 7 个（有稿 5 / 0 新稿 2）｜backfill 目录 5 个
- 均分 3.627（主批 3.622）｜中位 3.70｜最高 4.43（WinDEX：面向灵巧遥操作与策略学习的野外度…，A）
- S 级 0 篇（沿用各日判定）
- 覆盖 8 个 L1（空间感知与建图定位 36 / 三维表征与渲染 30 / 化身与人体 20 / 生成与世界模型 15）｜证据 FULL 141 / PARTIAL 6 / ABSTRACT_ONLY 0
- 环比 2026-W46：篇数 +43（104→147）｜均分 +0.190（3.437→3.627）｜最高 -0.14（4.57→4.43）｜S -1

- 证据：FULL 141 / PARTIAL 6 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：未标注 147

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2611.21143](https://arxiv.org/abs/2611.21143) | WinDEX：面向灵巧遥操作与策略学习的野外度量三维手部运动重建 | 化身与人体 | 4.43 | A | 立体鱼眼加惯性的野外采集与标注，43.61FPS离线、171FPS流式；世界MPJPE 37.29mm，策略成功率61%。 1000 小时野外标注 + 独立光动捕审计，把「采集-标注-蒸馏-部署-策略」打成闭环；代价是依赖自研 CyberCap 头戴硬件，且数据与代码未声明开源。 | [笔记](../papers/notes/2611.21143__windex-metric-hand-motion-teleoperation.md) |
| 2 | [2611.26625](https://arxiv.org/abs/2611.26625) | AnyVIO：跨平台的前馈流式视觉惯性里程计 | 空间感知与建图定位 | 4.43 | A | 把流式几何基础模型与惯性基础模型前馈融合，得到跨平台、免调参、恒算力的度量 VIO：九数据集 APE 11.19→5.86 m，70 ms/帧出位姿，4798 帧吞吐不衰减。 | [笔记](../papers/notes/2611.26625__anyvio-feed-forward-streaming-visual-inertial-odomet.md) |
| 3 | [2611.21479](https://arxiv.org/abs/2611.21479) | LynnReal-Hand：以手部控制解锁世界交互 | 生成与世界模型 | 4.37 | A | 手控视频世界模型三阶段训练，FVD 181.67、MANO Dice 93.02，540p 单卡 18.03 FPS。 开源权重与 100K 手交互片段，使「手作为世界模型控制器」从概念变成可跑的单卡实时系统（540p/18 FPS/H200）。 | [笔记](../papers/notes/2611.21479__lynnreal-hand-hand-controlled-world-model.md) |
| 4 | [2611.23417](https://arxiv.org/abs/2611.23417) | 自回归视角模型（AVM） | 三维表征与渲染 | 4.33 | A | 放弃显式 3D 表示，把场景生成为沿相机路径展开的「视角流」并用检索式有界上下文维持一致性：回访 PSNR 28.04，对比世界模型基线 10.12–12.29，相机可控性 70.67 对 3.91。 | [笔记](../papers/notes/2611.23417__autoregressive-view-model.md) |
| 5 | [2611.26540](https://arxiv.org/abs/2611.26540) | AURA：音频驱动的流式数字人 | 化身与人体 | 4.32 | A | 用 DMD 蒸馏 + 逐 chunk 混合时间步 + RoPE 重索引把音频驱动说话人做成真流式：1.3B 单卡 20.7 fps（teacher 0.90 fps），FVD 195.5 反而优于 teacher 的 210.8。 | [笔记](../papers/notes/2611.26540__aura-audio-driven-streaming-avatar.md) |
| 6 | [2611.26603](https://arxiv.org/abs/2611.26603) | Depth Pro 2：锐利且时序一致的度量单目深度估计 | 空间感知与建图定位 | 4.30 | A | 单一网络同时给出锐利、时序一致、度量准确的深度：11 个数据集零样本平均排名第一，Jitter 1.39 对 π³ 2.13，1080p 流式 53 fps。 | [笔记](../papers/notes/2611.26603__depth-pro-2-sharp-and-temporally-consistent-metric-m.md) |
| 7 | [2611.19773](https://arxiv.org/abs/2611.19773) | SemLite-GS：面向无人机倾斜影像轻量建筑重建的语义选择并行高斯泼溅 | 空间感知与建图定位 | 4.30 | A | 语义选择式并行3DGS：101栋建筑平均CD 0.914m，耗时较CityGS-X降75.3% 把并行单位从「空间分块」改成「楼栋身份」，101 栋平均 CD 0.914 m、5 场景累计 3.48 h（较 CityGS-X 降 75.3%），代码开源。 | [笔记](../papers/notes/2611.19773__semlite-gs-semantic-parallel-building-reconstruction.md) |
| 8 | [2611.22095](https://arxiv.org/abs/2611.22095) | CueSplat：学习调度稀疏形变以实现边缘设备上的动态高斯泼溅 | 三维表征与渲染 | 4.30 | A | 冻结 4DGS 主干、按预测可靠性与渲染贡献调度稀疏形变评估，Jetson AGX Orin 上取得 1.75–6.74× 加速，PSNR 仅降 ≤0.16 dB。 | [笔记](../papers/notes/2611.22095__cuesplat-learning-to-schedule-sparse-deformation-for.md) |
| 9 | [2611.22164](https://arxiv.org/abs/2611.22164) | HandRSI：手部姿态估计的递归自我改进 | 化身与人体 | 4.30 | A | 编码 agent 递归改写推理 harness 并按信息源蒸馏回网络，配合十指标无回退门，HOT3D MPJPE-p 12.97→8.37 mm（−35%）、jitter −52%。 | [笔记](../papers/notes/2611.22164__handrsi-recursive-self-improvement-for-hand-pose.md) |
| 10 | [2611.24805](https://arxiv.org/abs/2611.24805) | 面向智能穿戴设备的端侧高效 RAW 联合压缩与复原 | 器件触觉与系统 | 4.30 | A | 端侧轻量编码 + 后台重解码的非对称 RAW 联合压缩复原，在 Rokid Glass 真机实测，SIDD 0.25 bpp 下达 52.90 dB，BD-rate 相对最强级联 VVC+NAFNet 降低 70.5%。 | [笔记](../papers/notes/2611.24805__edge-efficient-joint-raw-image-compression-and-resto.md) |

> backfill 批次 18 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

本周无 S 级（沿用各日判定；达线但未授 S 的批次按各日口径记 A，详见各日报告）。

- **本周最高分**：WinDEX：面向灵巧遥操作与策略学习的野外度量三维手部运动重建（2611.21143，4.43，A，化身与人体）：立体鱼眼加惯性的野外采集与标注，43.61FPS离线、171FPS流式；世界MPJPE 37.29mm，策略成功率61%。 1000 小时野外标注 + 独立光动捕审计，把「采集-标注-蒸馏-部署-策略」打成闭环；代价是依赖自研 CyberCap 头戴硬件，且数据与代码未声明开源。
- **行动建议**：按 B 级浏览，暂不进入选型。

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 空间感知与建图定位 | 36 | 24.5% | 3.736 | 4.43 | 0 | 27 | 7 | 2 |
| 三维表征与渲染 | 30 | 20.4% | 3.679 | 4.33 | 0 | 15 | 13 | 2 |
| 化身与人体 | 20 | 13.6% | 3.713 | 4.43 | 0 | 16 | 1 | 3 |
| 生成与世界模型 | 15 | 10.2% | 3.835 | 4.37 | 0 | 10 | 5 | 0 |
| 评测与数据 | 14 | 9.5% | 3.279 | 3.95 | 0 | 2 | 9 | 3 |
| 感知与认知 | 12 | 8.2% | 3.829 | 4.28 | 0 | 10 | 2 | 0 |
| 人机交互与界面 | 11 | 7.5% | 2.889 | 3.73 | 0 | 3 | 3 | 5 |
| 器件触觉与系统 | 9 | 6.1% | 3.652 | 4.30 | 0 | 5 | 3 | 1 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-11-16 | `2026-11-16` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-16.md) · [7维表](../papers/daily/2026-11-16/7dim-table.md) · [运行日志](../papers/daily/2026-11-16/run_log.md) |
| 2026-11-17 | `2026-11-17` | 主批 | 13 | 3.433 | 3.93 | A5/B6/C2 | [日报告](./XR-Daily-Report-2026-11-17.md) · [MOC](../papers/MOC/MOC-2026-11-17.md) · [7维表](../papers/daily/2026-11-17/7dim-table.md) · [运行日志](../papers/daily/2026-11-17/run_log.md) |
| 2026-11-17 | `backfill-1117` | backfill | 3 | 3.983 | 4.07 | A3 | [backfill 报告](./XR-Backfill-Report-1117.md) · [MOC](../papers/MOC/MOC-backfill-1117.md) · [7维表](../papers/daily/backfill-1117/7dim-table.md) · [运行日志](../papers/daily/backfill-1117/run_log.md) |
| 2026-11-18 | `2026-11-18` | 主批 | 33 | 3.549 | 4.43 | A19/B7/C7 | [日报告](./XR-Daily-Report-2026-11-18.md) · [MOC](../papers/MOC/MOC-2026-11-18.md) · [7维表](../papers/daily/2026-11-18/7dim-table.md) · [运行日志](../papers/daily/2026-11-18/run_log.md) |
| 2026-11-18 | `backfill-1118` | backfill | 6 | 3.427 | 3.93 | A2/B3/C1 | [backfill 报告](./XR-Backfill-Report-backfill-1118.md) · [MOC](../papers/MOC/MOC-backfill-1118.md) · [7维表](../papers/daily/backfill-1118/7dim-table.md) · [运行日志](../papers/daily/backfill-1118/run_log.md) |
| 2026-11-19 | `2026-11-19` | 主批 | 21 | 3.603 | 4.30 | A12/B7/C2 | [日报告](./XR-Daily-Report-2026-11-19.md) · [MOC](../papers/MOC/MOC-2026-11-19.md) · [7维表](../papers/daily/2026-11-19/7dim-table.md) · [运行日志](../papers/daily/2026-11-19/run_log.md) |
| 2026-11-19 | `backfill-1119` | backfill | 4 | 3.655 | 3.85 | A3/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1119.md) · [MOC](../papers/MOC/MOC-backfill-1119.md) · [7维表](../papers/daily/backfill-1119/7dim-table.md) · [运行日志](../papers/daily/backfill-1119/run_log.md) |
| 2026-11-20 | `2026-11-20` | 主批 | 25 | 3.712 | 4.33 | A18/B4/C3 | [日报告](./XR-Daily-Report-2026-11-20.md) · [MOC](../papers/MOC/MOC-2026-11-20.md) · [7维表](../papers/daily/2026-11-20/7dim-table.md) · [运行日志](../papers/daily/2026-11-20/run_log.md) |
| 2026-11-20 | `backfill-1120` | backfill | 3 | 3.757 | 4.05 | A2/B1 | [backfill 报告](./XR-Backfill-Report-1120.md) · [MOC](../papers/MOC/MOC-backfill-1120.md) · [7维表](../papers/daily/backfill-1120/7dim-table.md) · [运行日志](../papers/daily/backfill-1120/run_log.md) |
| 2026-11-21 | `2026-11-21` | 主批 | 37 | 3.704 | 4.43 | A23/B13/C1 | [日报告](./XR-Daily-Report-2026-11-21.md) · [MOC](../papers/MOC/MOC-2026-11-21.md) · [7维表](../papers/daily/2026-11-21/7dim-table.md) · [运行日志](../papers/daily/2026-11-21/run_log.md) |
| 2026-11-21 | `backfill-1121` | backfill | 2 | 3.765 | 4.08 | A1/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1121.md) · [MOC](../papers/MOC/MOC-backfill-1121.md) · [7维表](../papers/daily/backfill-1121/7dim-table.md) |
| 2026-11-22 | `2026-11-22` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-22.md) · [7维表](../papers/daily/2026-11-22/7dim-table.md) · [运行日志](../papers/daily/2026-11-22/run_log.md) |

## 六、backfill 单列（18 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2610.09195](https://arxiv.org/abs/2610.09195) | StableGrasp：从单张图像重建物理稳定的人手抓取 | 化身与人体 | 4.08 | A | `backfill-1121` | [笔记](../papers/notes/2610.09195__stablegrasp-reconstructing-physically-stable-human-h.md) |
| 2 | [2611.17238](https://arxiv.org/abs/2611.17238) | HEIR：利用自我中心意图的人机交互数据集与基准 | 感知与认知 | 4.07 | A | `backfill-1117` | [笔记](../papers/notes/2611.17238__heir-egocentric-intent-hri-dataset.md) |
| 3 | [2606.07179](https://arxiv.org/abs/2606.07179) | EvoGS：用演化树构建连续分层高斯泼溅的可扩展 3D 流式传输 | 三维表征与渲染 | 4.05 | A | `backfill-1120` | [笔记](../papers/notes/2606.07179__evogs-constructing-continuous-layered-gaussian-splat.md) |
| 4 | [2608.19372](https://arxiv.org/abs/2608.19372) | 缺失的触觉：感知并显示局部接触几何，让遥操作更接近人类灵巧性 | 器件触觉与系统 | 4.01 | A | `backfill-1117` | [笔记](../papers/notes/2608.19372__missing-touch-localized-contact-teleoperation.md) |
| 5 | [2607.03875](https://arxiv.org/abs/2607.03875) | MACRO：面向特写渲染优化的免训练多平面注意力 | 三维表征与渲染 | 3.93 | A | `backfill-1118` | [笔记](../papers/notes/2607.03875__macro-multiplane-attention-closeup-rendering.md) |
| 6 | [2501.12764](https://arxiv.org/abs/2501.12764) | 基于栅格的子图拼接：同时优化全局占据地图与局部子图坐标的高效算法 | 空间感知与建图定位 | 3.87 | A | `backfill-1117` | [笔记](../papers/notes/2501.12764__grid-based-submap-joining-pose-only-gn.md) |
| 7 | [2606.04493](https://arxiv.org/abs/2606.04493) | 平滑内点、跳变外点：面向双视图对应学习的频率感知 Mamba | 空间感知与建图定位 | 3.85 | A | `backfill-1119` | [笔记](../papers/notes/2606.04493__smooth-inliers-erratic-outliers-frequency-aware-mamb.md) |
| 8 | [2610.27275](https://arxiv.org/abs/2610.27275) | 点云配准中最大团与最大一致集表述的关系研究 | 空间感知与建图定位 | 3.84 | A | `backfill-1119` | [笔记](../papers/notes/2610.27275__on-maximum-clique-and-maximum-consensus-formulations.md) |
| 9 | [2511.16349](https://arxiv.org/abs/2511.16349) | LoC-IN：神经渲染先验 LiDAR 地图中的相机实时定位 | 空间感知与建图定位 | 3.81 | A | `backfill-1118` | [笔记](../papers/notes/2511.16349__loc-in-localization-neural-rendered-lidar.md) |
| 10 | [2511.18173](https://arxiv.org/abs/2511.18173) | EgoControl：基于 3D 全身姿态的可控自我中心视频生成 | 化身与人体 | 3.77 | A | `backfill-1120` | [笔记](../papers/notes/2511.18173__egocontrol-controllable-egocentric-video-generation-.md) |
| 11 | [2607.05598](https://arxiv.org/abs/2607.05598) | SSA-3DGS：无监督去除 3D 高斯泼溅中的屏幕空间伪影 | 三维表征与渲染 | 3.65 | A | `backfill-1119` | [笔记](../papers/notes/2607.05598__ssa-3dgs-unsupervised-removal-of-screen-space.md) |
| 12 | [2611.18267](https://arxiv.org/abs/2611.18267) | TetraCoder：面向神经场的自适应四面体编码 | 三维表征与渲染 | 3.58 | B | `backfill-1118` | [笔记](../papers/notes/2611.18267__tetracoder-adaptive-tetrahedral-encoding.md) |
| 13 | [2605.09586](https://arxiv.org/abs/2605.09586) | DeformMaster：从视频学习可交互的物理-神经形变物体世界模型 | 生成与世界模型 | 3.55 | B | `backfill-1118` | [笔记](../papers/notes/2605.09586__deformmaster-physics-neural-deformable-world-model.md) |
| 14 | [2605.05712](https://arxiv.org/abs/2605.05712) | EgoEMG：面向手部位姿估计的双侧肌电与第一视角视觉数据集 | 评测与数据 | 3.49 | B | `backfill-1118` | [笔记](../papers/notes/2605.05712__egoemg-egocentric-emg-hand-dataset.md) |
| 15 | [2405.15125](https://arxiv.org/abs/2405.15125) | HDR-GS：借助高斯泼溅实现千倍加速的高效高动态范围新视角合成 | 三维表征与渲染 | 3.45 | B | `backfill-1121` | [笔记](../papers/notes/2405.15125__hdr-gs-efficient-high-dynamic-range-novel-view-synth.md) |
| 16 | [2607.08514](https://arxiv.org/abs/2607.08514) | 自我中心视频语言模型是否同时捕捉了手部与物体线索？ | 感知与认知 | 3.45 | B | `backfill-1120` | [笔记](../papers/notes/2607.08514__do-egocentric-video-language-models-capture-both-han.md) |
| 17 | [2605.22631](https://arxiv.org/abs/2605.22631) | HolisticMotion：稀疏跟踪下全身运动的整体建模 | 化身与人体 | 3.28 | B | `backfill-1119` | [笔记](../papers/notes/2605.22631__holisticmotion-holistic-modeling-for-motion-reconstr.md) |
| 18 | [2609.31117](https://arxiv.org/abs/2609.31117) | 面向服务环境半自主移动机器人导航的 XR 笔式控制接口对比评估 | 人机交互与界面 | 2.20 | C | `backfill-1118` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **12** 个（主批 7 + backfill 5）；解析 XR 条目 **147** 条，周内按 id 去重后 **147** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（147 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
