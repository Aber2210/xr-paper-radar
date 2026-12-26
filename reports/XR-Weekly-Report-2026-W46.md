# XR 周报总结 · 2026-W46（2026-11-09 ~ 2026-11-15）

> 周期：**2026-11-09（周一）~ 2026-11-15（周日）**（ISO 周 `2026-W46`）｜ 状态：**已归档**（数据截至 2026-11-15）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 11 个批次目录：主批运行日 7 / backfill 4），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 104 篇（主批 80 / backfill 24）｜主批运行日 7 个（有稿 4 / 0 新稿 3）｜backfill 目录 4 个
- 均分 3.437（主批 3.390）｜中位 3.54｜最高 4.57（Map2SLAM：从流式地图预测到实时 SLAM，S）
- S 级 1 篇：2611.11169 4.57（Map2SLAM：从流式地图预测到…）
- 覆盖 8 个 L1（空间感知与建图定位 32 / 三维表征与渲染 14 / 人机交互与界面 14 / 化身与人体 14）｜证据 FULL 99 / PARTIAL 5 / ABSTRACT_ONLY 0
- 环比 2026-W45：篇数 -10（114→104）｜均分 +0.003（3.434→3.437）｜最高 +0.00（4.57→4.57）｜S +0

- 证据：FULL 99 / PARTIAL 5 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：未标注 104

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2611.11169](https://arxiv.org/abs/2611.11169) | Map2SLAM：从流式地图预测到实时 SLAM | 空间感知与建图定位 | 4.57 | S | 把冻结的 streaming 3DFM 预测当作可修订的 SLAM 状态后，Map2SLAM 在 KITTI 上把平均 ATE 从次优非标定方法 ABot-Recon 的 13.56 m 降到 7.56 m（降幅超过 44%），VBR 上从 9.97 m 降到 5.15 m，Oxford Spires 上达 3.07… | [笔记](../papers/notes/2611.11169__map2slam-streaming-3dfm-slam.md) |
| 2 | [2611.09458](https://arxiv.org/abs/2611.09458) | 跨注入的左右一致迭代立体匹配 | 空间感知与建图定位 | 4.37 | A | 把显式带符号的左右不一致量作为迭代细化每步的输入线索（cross-injection），可在 FoundationStereo 上把 Booster 的 LR 不一致误差减半以上，并把单视图视差误差一并降低，额外开销仅 +23.9%（896 ms 增至 1111 ms）。 | [笔记](../papers/notes/2611.09458__left-right-consistent-stereo-cross-injection.md) |
| 3 | [2611.08578](https://arxiv.org/abs/2611.08578) | HaNDF：物体条件化的几何神经手部距离场 | 化身与人体 | 4.34 | A | HaNDF 用物体条件化的黎曼神经距离场统一建模手部可行配置，在 HOI4D 补全上把 Δq 从 16.60° 降到 12.57°、FID 从 0.156 降到 0.060，生成任务 FID 0.5466 远优于 LatentHOI 的 2.7843，且 200 步推理仅 12 ms。 | [笔记](../papers/notes/2611.08578__handf-object-conditioned-hand-distance-field.md) |
| 4 | [2611.09074](https://arxiv.org/abs/2611.09074) | Emo-LiveSync：带显式情绪控制的实时通用唇形同步 | 生成与世界模型 | 4.23 | A | 基于 LivePortrait 隐关键点空间做音频蒸馏，Emo-LiveSync 在 HDTF 上把 LMD 降到 2.74、FID 降到 5.64，同时在单卡 RTX 3090 上达到 24 FPS（41.66 ms 延迟），首次把实时性、跨风格角色泛化与显式情绪控制放进同一框架。 | [笔记](../papers/notes/2611.09074__emo-livesync-realtime-emotional-lipsync.md) |
| 5 | [2611.09089](https://arxiv.org/abs/2611.09089) | EventHOI：智能眼镜上事件驱动的手-物交互低功耗记录 | 器件触觉与系统 | 4.23 | A | 在 50 小时 Nymeria（97 人）基准与 19.8 小时自采真机数据上，EventHOI 将常开后端功耗降低 5.8–10.4×、上行带宽降低 2.9×（降至 <130 kbps 以适配 BLE），而 HOI 识别精度仅下降 1.2%。 | [笔记](../papers/notes/2611.09089__eventhoi-event-driven-hoi-logging.md) |
| 6 | [2611.11586](https://arxiv.org/abs/2611.11586) | FastGRT：加速 3D 高斯光线追踪的训练 | 三维表征与渲染 | 4.17 | A | 把光线遍历与混合解耦并复用前向命中后，FastGRT 在 Mip-NeRF 360、Tanks and Temples、Deep Blending、Zip-NeRF 上训练比 3DGRT 快 1.9–4.97×，渲染质量持平（Mip-NeRF 360 PSNR 28.08 vs 27.88），且是首个开源的支持训练与… | [笔记](../papers/notes/2611.11586__fastgrt-vulkan-gaussian-ray-tracing.md) |
| 7 | [2611.10239](https://arxiv.org/abs/2611.10239) | DASH-SLAM：深度尺度传播的免标定米制单目 SLAM | 空间感知与建图定位 | 4.16 | A | 无标定单目下 TUM 平均 Sim(3) ATE 0.028 m（AMB3R 0.036）、Replica 0.008 m（DA3-Streaming 0.019），尺度偏差仅 2.1% 与 5.0%，并在 659–1427 m 野外序列上优于 VGGT-SLAM。 | [笔记](../papers/notes/2611.10239__dash-slam-anchor-scale-chaining.md) |
| 8 | [2611.15153](https://arxiv.org/abs/2611.15153) | MatrixSplat：面向 GPU 的矩阵并行、特征可扩展 3D Gaussian Splatting（3D 高斯泼溅）渲染 | 三维表征与渲染 | 4.15 | A | Mip-NeRF 360 上端到端达 599.9 FPS（3DGS 156.0、3DGS+TC-GS 295.1），LERF 702.6 FPS、3D-OVS 510.9 FPS，最高为 3DGS 的 3.8×、TC-GS 的 2×；特征维 D=256 时渲染核时间降 36.7×；替换四个快速渲染器的混合核再获 1.… | [笔记](../papers/notes/2611.15153__matrixsplat-matrix-parallel-3dgs.md) |
| 9 | [2611.10699](https://arxiv.org/abs/2611.10699) | PLS-GS：概率激光雷达脚手架驱动的紧凑表面对齐高斯泼溅 | 空间感知与建图定位 | 4.14 | A | 在 GauU-Scene V2 五个大尺度室外场景上，PLS-GS 把平均 precision（几何精度）从 0.330 提到 0.484、Chamfer 距离从 0.820 m 降到 0.703 m，同时 anchor 少 2.8×、模型体积为基线 42%、帧率 1.7×，代价是平均 PSNR 从 27.10 降到… | [笔记](../papers/notes/2611.10699__probabilistic-lidar-scaffold-gs.md) |
| 10 | [2611.12319](https://arxiv.org/abs/2611.12319) | 缓解 GPU 上 3D 高斯泼溅的 SM 级负载不均衡 | 三维表征与渲染 | 4.08 | A | 在大尺度城市场景 Hier-3DGS 上把 alpha blending 平均加速 2.93×、最不均衡帧最高 5.64×（摘要写作 5.6×），24 个场景相对原渲染器的画质差最多 0.0015 dB PSNR，且无需重训练或改动场景表示。 | [笔记](../papers/notes/2611.12319__sm-level-load-balance-3dgs.md) |

> backfill 批次 24 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

### 1. Map2SLAM：从流式地图预测到实时 SLAM（2611.11169，4.57，S）

- **一句话结论**：把冻结的 streaming 3DFM 预测当作可修订的 SLAM 状态后，Map2SLAM 在 KITTI 上把平均 ATE 从次优非标定方法 ABot-Recon 的 13.56 m 降到 7.56 m（降幅超过 44%），VBR 上从 9.97 m 降到 5.15 m，Oxford Spires 上达 3.07 m，同时以 518×154 输入在 RTX 5090D 上保持 28 FPS 以上。

**行动建议**（摘自原子笔记）：

重点 §3.2（Keyframe Probe 与窗口重初始化对齐）与 §4.2 消融（Pairwise Geometry 与 GNC-TLS 分工明确，前者治误检、后者治冲突）、§4.3 描述子分析。风险：所有增益都相对“冻结模型 + 调度”，换更强 3DFM 后可能被吸收；无内参下尺度靠窗口重放恢复，长距离纯旋转等退化运动需重点验证。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2611.11169__map2slam-streaming-3dfm-slam.md)

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 空间感知与建图定位 | 32 | 30.8% | 3.711 | 4.57 | 1 | 17 | 13 | 1 |
| 三维表征与渲染 | 14 | 13.5% | 3.764 | 4.22 | 0 | 10 | 4 | 0 |
| 人机交互与界面 | 14 | 13.5% | 2.535 | 3.66 | 0 | 1 | 4 | 9 |
| 化身与人体 | 14 | 13.5% | 3.595 | 4.34 | 0 | 8 | 5 | 1 |
| 评测与数据 | 9 | 8.7% | 3.160 | 3.76 | 0 | 1 | 5 | 3 |
| 器件触觉与系统 | 8 | 7.7% | 3.375 | 4.23 | 0 | 3 | 2 | 3 |
| 感知与认知 | 8 | 7.7% | 3.300 | 3.80 | 0 | 1 | 6 | 1 |
| 生成与世界模型 | 5 | 4.8% | 3.672 | 4.28 | 0 | 3 | 1 | 1 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-11-09 | `2026-11-09` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-09.md) · [7维表](../papers/daily/2026-11-09/7dim-table.md) · [运行日志](../papers/daily/2026-11-09/run_log.md) |
| 2026-11-10 | `2026-11-10` | 主批 | 14 | 3.741 | 4.37 | A7/B7 | [日报告](./XR-Daily-Report-2026-11-10.md) · [MOC](../papers/MOC/MOC-2026-11-10.md) · [7维表](../papers/daily/2026-11-10/7dim-table.md) · [运行日志](../papers/daily/2026-11-10/run_log.md) |
| 2026-11-10 | `backfill-1110` | backfill | 4 | 3.515 | 4.00 | A2/B2 | [backfill 报告](./XR-Backfill-Report-backfill-1110.md) · [MOC](../papers/MOC/MOC-backfill-1110.md) · [7维表](../papers/daily/backfill-1110/7dim-table.md) · [运行日志](../papers/daily/backfill-1110/run_log.md) |
| 2026-11-11 | `2026-11-11` | 主批 | 31 | 3.377 | 4.57 | S1/A14/B6/C10 | [日报告](./XR-Daily-Report-2026-11-11.md) · [MOC](../papers/MOC/MOC-2026-11-11.md) · [7维表](../papers/daily/2026-11-11/7dim-table.md) · [运行日志](../papers/daily/2026-11-11/run_log.md) |
| 2026-11-11 | `backfill-1111` | backfill | 8 | 3.506 | 4.22 | A3/B4/C1 | [backfill 报告](./XR-Backfill-Report-backfill-1111.md) · [MOC](../papers/MOC/MOC-backfill-1111.md) · [7维表](../papers/daily/backfill-1111/7dim-table.md) · [运行日志](../papers/daily/backfill-1111/run_log.md) |
| 2026-11-12 | `2026-11-12` | 主批 | 15 | 3.320 | 4.08 | A6/B6/C3 | [日报告](./XR-Daily-Report-2026-11-12.md) · [MOC](../papers/MOC/MOC-2026-11-12.md) · [7维表](../papers/daily/2026-11-12/7dim-table.md) · [运行日志](../papers/daily/2026-11-12/run_log.md) |
| 2026-11-12 | `backfill-1112` | backfill | 4 | 3.643 | 4.15 | A2/B2 | [backfill 报告](./XR-Backfill-Report-backfill-1112.md) · [MOC](../papers/MOC/MOC-backfill-1112.md) · [7维表](../papers/daily/backfill-1112/7dim-table.md) · [运行日志](../papers/daily/backfill-1112/run_log.md) |
| 2026-11-13 | `2026-11-13` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-13.md) · [7维表](../papers/daily/2026-11-13/7dim-table.md) · [运行日志](../papers/daily/2026-11-13/run_log.md) |
| 2026-11-14 | `2026-11-14` | 主批 | 20 | 3.218 | 4.15 | A6/B9/C5 | [日报告](./XR-Daily-Report-2026-11-14.md) · [MOC](../papers/MOC/MOC-2026-11-14.md) · [7维表](../papers/daily/2026-11-14/7dim-table.md) · [运行日志](../papers/daily/2026-11-14/run_log.md) |
| 2026-11-14 | `backfill-1114` | backfill | 8 | 3.695 | 4.50 | A4/B4 | [backfill 报告](./XR-Backfill-Report-backfill-1114.md) · [MOC](../papers/MOC/MOC-backfill-1114.md) · [7维表](../papers/daily/backfill-1114/7dim-table.md) · [运行日志](../papers/daily/backfill-1114/run_log.md) |
| 2026-11-15 | `2026-11-15` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-15.md) · [7维表](../papers/daily/2026-11-15/7dim-table.md) · [运行日志](../papers/daily/2026-11-15/run_log.md) |

## 六、backfill 单列（24 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2603.01178](https://arxiv.org/abs/2603.01178) | riMESA：面向真实世界协同 SLAM 的共识 ADMM | 空间感知与建图定位 | 4.50 | A | `backfill-1114` | [笔记](../papers/notes/2603.01178__rimesa-consensus-admm-cslam.md) |
| 2 | [2607.14203](https://arxiv.org/abs/2607.14203) | Instant NuRec：面向驾驶场景仿真的前馈三维高斯重建 | 生成与世界模型 | 4.28 | A | `backfill-1114` | [笔记](../papers/notes/2607.14203__instant-nurec-driving-3dgs.md) |
| 3 | [2609.11894](https://arxiv.org/abs/2609.11894) | 面向毫米波雷达新视角合成的三维点泼溅 | 三维表征与渲染 | 4.22 | A | `backfill-1111` | [笔记](../papers/notes/2609.11894__3dps-radar-point-splatting.md) |
| 4 | [2505.20858](https://arxiv.org/abs/2505.20858) | TFD-SfM：无轨迹稠密运动恢复结构 | 空间感知与建图定位 | 4.15 | A | `backfill-1112` | [笔记](../papers/notes/2505.20858__tfd-sfm-track-free-bundle-adjustment.md) |
| 5 | [2605.11594](https://arxiv.org/abs/2605.11594) | PointForward：点对齐表示的前馈驾驶场景重建 | 空间感知与建图定位 | 4.00 | A | `backfill-1111` | [笔记](../papers/notes/2605.11594__pointforward-point-aligned-driving.md) |
| 6 | [2605.16981](https://arxiv.org/abs/2605.16981) | 重思长序列循环三维重建的状态更新门 | 空间感知与建图定位 | 4.00 | A | `backfill-1110` | [笔记](../papers/notes/2605.16981__adaptive-frame-gating-streaming-reconstruction.md) |
| 7 | [2511.18127](https://arxiv.org/abs/2511.18127) | SFHand：流式第一视角 3D 手部预测的预测式表征学习 | 化身与人体 | 3.85 | A | `backfill-1110` | [笔记](../papers/notes/2511.18127__sfhand-streaming-egocentric-hand-forecasting.md) |
| 8 | [2605.22715](https://arxiv.org/abs/2605.22715) | AnyMo：野外人体运动的几何感知与设置无关建模 | 化身与人体 | 3.85 | A | `backfill-1112` | [笔记](../papers/notes/2605.22715__anymo-setup-agnostic-imu.md) |
| 9 | [2605.12297](https://arxiv.org/abs/2605.12297) | EgoEV-HandPose：双目事件相机的第一视角三维手部姿态与手势识别 | 化身与人体 | 3.82 | A | `backfill-1111` | [笔记](../papers/notes/2605.12297__ego-ev-handpose-stereo-event.md) |
| 10 | [2510.03857](https://arxiv.org/abs/2510.03857) | OMG4：面向高效动态场景表示的优化最小 4D Gaussian Splatting | 三维表征与渲染 | 3.80 | A | `backfill-1114` | [笔记](../papers/notes/2510.03857__omg4-minimal-4d-gaussian.md) |
| 11 | [2605.21714](https://arxiv.org/abs/2605.21714) | AVI-HT：面向手套式 3D 手部追踪的自适应视觉–IMU 融合 | 化身与人体 | 3.73 | A | `backfill-1114` | [笔记](../papers/notes/2605.21714__avi-ht-vision-imu-gloved-hand.md) |
| 12 | [2609.00775](https://arxiv.org/abs/2609.00775) | VOIM：免训练开放词表三维实例建图（RGB-D 与单目 SLAM） | 空间感知与建图定位 | 3.51 | B | `backfill-1111` | [笔记](../papers/notes/2609.00775__voim-open-vocab-instance-mapping.md) |
| 13 | [2603.09741](https://arxiv.org/abs/2603.09741) | ENIGMA-360：面向工业场景人类行为理解的自我–外部视角数据集 | 评测与数据 | 3.49 | B | `backfill-1114` | [笔记](../papers/notes/2603.09741__enigma-360-ego-exo-industrial.md) |
| 14 | [2603.10801](https://arxiv.org/abs/2603.10801) | PolGS++：物理引导的偏振高斯泼溅快速反射表面重建 | 空间感知与建图定位 | 3.45 | B | `backfill-1111` | [笔记](../papers/notes/2603.10801__polgs-plus-plus-polarimetric-gs.md) |
| 15 | [2607.05243](https://arxiv.org/abs/2607.05243) | GUSH3R：单目视频前馈式动态人体–场景高斯重建 | 空间感知与建图定位 | 3.42 | B | `backfill-1114` | [笔记](../papers/notes/2607.05243__gush3r-feedforward-human-scene.md) |
| 16 | [2608.04971](https://arxiv.org/abs/2608.04971) | 探索投影与头显之间的跨现实转场：面向沉浸式数字艺术 | 器件触觉与系统 | 3.37 | B | `backfill-1112` | [笔记](../papers/notes/2608.04971__cr-projection-mr-transitions.md) |
| 17 | [2508.16731](https://arxiv.org/abs/2508.16731) | COSMO-Bench：协同 SLAM 优化基准 | 评测与数据 | 3.34 | B | `backfill-1114` | [笔记](../papers/notes/2508.16731__cosmo-bench-cslam-optimization.md) |
| 18 | [2512.14329](https://arxiv.org/abs/2512.14329) | 可穿戴数据驱动的生成式数字化身预测任务条件下的卒中后步态 | 化身与人体 | 3.26 | B | `backfill-1111` | [笔记](../papers/notes/2512.14329__wearable-avatar-post-stroke-gait.md) |
| 19 | [2503.00868](https://arxiv.org/abs/2503.00868) | 物理驱动的单目视频动态流体资产提取：生成式 3DGS | 生成与世界模型 | 3.20 | B | `backfill-1112` | [笔记](../papers/notes/2503.00868__fluid-asset-generative-3dgs.md) |
| 20 | [2607.24409](https://arxiv.org/abs/2607.24409) | 高端街景影像视觉定位的精度潜力 | 空间感知与建图定位 | 3.17 | B | `backfill-1110` | [笔记](../papers/notes/2607.24409__street-level-imagery-visual-localization-accurac.md) |
| 21 | [2605.31557](https://arxiv.org/abs/2605.31557) | EGOSTREAM：第一视角流式情景记忆的诊断基准 | 评测与数据 | 3.04 | B | `backfill-1110` | [笔记](../papers/notes/2605.31557__egostream-streaming-episodic-memory-benchmark.md) |
| 22 | [2503.00747](https://arxiv.org/abs/2503.00747) | LFX：融合形态灵活的光场建模用于稠密语义分割与显著目标检测 | 感知与认知 | 3.00 | B | `backfill-1111` | [笔记](../papers/notes/2503.00747__lfx-light-field-unified-perception.md) |
| 23 | [2512.10095](https://arxiv.org/abs/2512.10095) | ReflFlow：几何引导光线追踪的动态高光重建 | 三维表征与渲染 | 3.00 | B | `backfill-1114` | [笔记](../papers/notes/2512.10095__reflflow-dynamic-specular-raytracing.md) |
| 24 | [2608.30368](https://arxiv.org/abs/2608.30368) | SpectraTac：分布式色彩感知的紧凑无相机光学触觉传感器 | 器件触觉与系统 | 2.79 | C | `backfill-1111` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **11** 个（主批 7 + backfill 4）；解析 XR 条目 **104** 条，周内按 id 去重后 **104** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（104 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
