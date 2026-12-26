# XR 周报总结 · 2026-W52（2026-12-21 ~ 2026-12-27）

> 周期：**2026-12-21（周一）~ 2026-12-27（周日）**（ISO 周 `2026-W52`）｜ 状态：**进行中**（数据截至 2026-12-27；本周尚未结束，后续每日运行自动刷新，周结束后自动归档）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 13 个批次目录：主批运行日 7 / backfill 6），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 335 篇（主批 291 / backfill 44）｜主批运行日 7 个（有稿 5 / 0 新稿 2）｜backfill 目录 6 个
- 均分 3.600（主批 3.567）｜中位 3.65｜最高 4.50（DA3：任意视角几何与位姿统一预测，A）
- S 级 0 篇（沿用各日判定）
- 覆盖 8 个 L1（生成与世界模型 78 / 三维表征与渲染 73 / 空间感知与建图定位 59 / 化身与人体 31）｜证据 FULL 325 / PARTIAL 10 / ABSTRACT_ONLY 0
- 环比 2026-W51：篇数 +35（300→335）｜均分 -0.081（3.681→3.600）｜最高 -0.20（4.70→4.50）｜S -10

- 证据：FULL 325 / PARTIAL 10 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：KW 148 / RESIDUAL_ADOPT 67 / TITLE_EXTRA 45 / replace 41 / KW_COOCC 31 / GAP_BACKFILL 3

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2612.38632](https://arxiv.org/abs/2612.38632) | Memor：一套记忆解码多种空间智能任务 | 感知与认知 | 4.47 | A | Memor以位姿与几何预训练得到统一场景记忆（6B），长上下文ATE 0.030/AUC 79.7，无BA在2048视角内匹配SfM，冻结骨干即可解码四类空间任务。 | [笔记](../papers/notes/2612.38632__memor-flexible-memory-decoding.md) |
| 2 | [2612.35478](https://arxiv.org/abs/2612.35478) | DMap：高效稠密匹配与光束法平差重建 | 空间感知与建图定位 | 4.35 | A | 从冻结多视主干 latent 特征提取稠密对应并按视图摊销计算，再以规则视图图在 2D 像素网格上做稠密光束法平差（百万深度变量毫秒级并行边缘化）；ETH3D 相对位姿 AUC@1° 达 88.6%，代码将开源。 | [笔记](../papers/notes/2612.35478__dmap-dense-matching-bundle-adjustment.md) |
| 3 | [2612.29875](https://arxiv.org/abs/2612.29875) | Memento：把物体与时刻分离的可形变数字孪生 | 生成与世界模型 | 4.35 | A | 物体与「时刻」的分解很关键：材料归物体、静息形状归交互，预测可脱离录像。 | [笔记](../papers/notes/2612.29875__memento-object-moment-deformable-twin.md) |
| 4 | [2612.30758](https://arxiv.org/abs/2612.30758) | WorldMirror 3：几何感知稀疏注意力的可扩展前馈三维重建 | 空间感知与建图定位 | 4.35 | A | 千视图级前馈重建的关键架构工作，SpatialBench 上全面领先且更快，必读。 | [笔记](../papers/notes/2612.30758__worldmirror3-geometry-aware-sparse-atten.md) |
| 5 | [2612.32052](https://arxiv.org/abs/2612.32052) | GaugeLift：无训练修正3D目标定位中两种相消的误差 | 空间感知与建图定位 | 4.35 | A | 把免训练3D检测误差拆解为距离偏差与可见表面偏移两种稳定且反号的误差（车辆相消、行人叠加），无标签读出偏差曲线并修正；nuScenes val上五种冻结深度模型mAP提升0.05至0.10，自用模型0.139升至0.241。 | [笔记](../papers/notes/2612.32052__gaugelift-cancelling-depth-errors.md) |
| 6 | [2612.29746](https://arxiv.org/abs/2612.29746) | JEPath：面向第一人称导航的 JEPA 世界模型 | 生成与世界模型 | 4.30 | A | 把「预测绝对位置」换成「预测自运动再沿路径积分」，第一人称导航泛化明显突破。 | [笔记](../papers/notes/2612.29746__jepath-jepa-world-model-first-person-nav.md) |
| 7 | [2612.29769](https://arxiv.org/abs/2612.29769) | BOP-Active：主动 6D 位姿估计的「看哪里、信什么」基准与 PROVE | 评测与数据 | 4.30 | A | 首个统一的主动 6D 位姿估计交互式基准加上免训练的验证与探索平衡策略，适合机器人抓取与位姿估计方向精读。 | [笔记](../papers/notes/2612.29769__bop-active-prove-6d-pose.md) |
| 8 | [2612.41148](https://arxiv.org/abs/2612.41148) | I,ERICA：全双工VR具身对话数字人 | 人机交互与界面 | 4.28 | A | 全双工VR数字人：RTF 0.23 vs 0.46、唇同步0.906、120 Hz立体流到独立头显，20人研究中多数排第一。 | [笔记](../papers/notes/2612.41148__i-erica-embodied-codec-agent.md) |
| 9 | [2612.34022](https://arxiv.org/abs/2612.34022) | 视频模型的对象物理上下文适应 | 生成与世界模型 | 4.25 | A | 让视频世界模型从参考视频里读懂物体物理：Experience Prompting视频准确率96.7%，对比Qwen-Wan-L的80.0%，仅用合成数据训练即可迁移到真实场景与真机器人。 | [笔记](../papers/notes/2612.34022__experience-prompting-object-physics.md) |
| 10 | [2612.35215](https://arxiv.org/abs/2612.35215) | BullsEye：浏览器内混合几何与神经的眼动追踪 | 人机交互与界面 | 4.23 | A | BullsEye用显式几何估头姿、旋转虚拟相机校平双眼、再让视线射线与屏幕求交，学习部件只有5.19M参数的眼条网络；两个基准各校准预算上全面胜出，浏览器部署率100%，并在标签页内用WebAssembly训练联邦适配保护隐私。 | [笔记](../papers/notes/2612.35215__bullseye-browser-webcam-eye-tracking.md) |

> backfill 批次 44 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

本周无 S 级（沿用各日判定；达线但未授 S 的批次按各日口径记 A，详见各日报告）。

- **本周最高分**：Memor：一套记忆解码多种空间智能任务（2612.38632，4.47，A，感知与认知）：Memor以位姿与几何预训练得到统一场景记忆（6B），长上下文ATE 0.030/AUC 79.7，无BA在2048视角内匹配SfM，冻结骨干即可解码四类空间任务。
- **行动建议**：做空间智能统一底座的团队可在权重公开后基于冻结记忆训解码器，并先在自有XR场景验证扩展性。

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 生成与世界模型 | 78 | 23.3% | 3.694 | 4.35 | 0 | 51 | 24 | 3 |
| 三维表征与渲染 | 73 | 21.8% | 3.624 | 4.50 | 0 | 41 | 29 | 3 |
| 空间感知与建图定位 | 59 | 17.6% | 3.709 | 4.50 | 0 | 37 | 19 | 3 |
| 化身与人体 | 31 | 9.3% | 3.574 | 4.16 | 0 | 19 | 9 | 3 |
| 感知与认知 | 27 | 8.1% | 3.659 | 4.47 | 0 | 13 | 13 | 1 |
| 评测与数据 | 26 | 7.8% | 3.497 | 4.30 | 0 | 13 | 11 | 2 |
| 人机交互与界面 | 24 | 7.2% | 3.119 | 4.28 | 0 | 9 | 7 | 8 |
| 器件触觉与系统 | 17 | 5.1% | 3.484 | 4.15 | 0 | 6 | 9 | 2 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-12-21 | `2026-12-21` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-21.md) · [7维表](../papers/daily/2026-12-21/7dim-table.md) · [运行日志](../papers/daily/2026-12-21/run_log.md) |
| 2026-12-22 | `2026-12-22` | 主批 | 49 | 3.669 | 4.35 | A33/B14/C2 | [日报告](./XR-Daily-Report-2026-12-22.md) · [MOC](../papers/MOC/MOC-2026-12-22.md) · [7维表](../papers/daily/2026-12-22/7dim-table.md) · [运行日志](../papers/daily/2026-12-22/run_log.md) |
| 2026-12-22 | `backfill-1222` | backfill | 7 | 3.717 | 4.07 | A5/B2 | [backfill 报告](./XR-Backfill-Report-1222.md) · [MOC](../papers/MOC/MOC-backfill-1222.md) · [7维表](../papers/daily/backfill-1222/7dim-table.md) · [运行日志](../papers/daily/backfill-1222/run_log.md) |
| 2026-12-23 | `2026-12-23` | 主批 | 95 | 3.505 | 4.35 | A46/B37/C12 | [日报告](./XR-Daily-Report-2026-12-23.md) · [MOC](../papers/MOC/MOC-2026-12-23.md) · [7维表](../papers/daily/2026-12-23/7dim-table.md) · [运行日志](../papers/daily/2026-12-23/run_log.md) |
| 2026-12-23 | `backfill-1223` | backfill | 8 | 3.861 | 4.20 | A7/B1 | [backfill 报告](./XR-Backfill-Report-1223.md) · [MOC](../papers/MOC/MOC-backfill-1223.md) · [7维表](../papers/daily/backfill-1223/7dim-table.md) · [运行日志](../papers/daily/backfill-1223/run_log.md) |
| 2026-12-24 | `2026-12-24` | 主批 | 54 | 3.591 | 4.20 | A29/B21/C4 | [日报告](./XR-Daily-Report-2026-12-24.md) · [MOC](../papers/MOC/MOC-2026-12-24.md) · [7维表](../papers/daily/2026-12-24/7dim-table.md) · [运行日志](../papers/daily/2026-12-24/run_log.md) |
| 2026-12-24 | `backfill-1224` | backfill | 8 | 3.965 | 4.40 | A7/B1 | [backfill 报告](./XR-Backfill-Report-1224.md) · [MOC](../papers/MOC/MOC-backfill-1224.md) · [7维表](../papers/daily/backfill-1224/7dim-table.md) · [运行日志](../papers/daily/backfill-1224/run_log.md) |
| 2026-12-25 | `2026-12-25` | 主批 | 50 | 3.519 | 4.47 | A22/B25/C3 | [日报告](./XR-Daily-Report-2026-12-25.md) · [MOC](../papers/MOC/MOC-2026-12-25.md) · [7维表](../papers/daily/2026-12-25/7dim-table.md) · [运行日志](../papers/daily/2026-12-25/run_log.md) |
| 2026-12-25 | `backfill-1225` | backfill | 9 | 3.494 | 3.92 | A4/B4/C1 | [backfill 报告](./XR-Backfill-Report-1225.md) · [MOC](../papers/MOC/MOC-backfill-1225.md) · [7维表](../papers/daily/backfill-1225/7dim-table.md) · [运行日志](../papers/daily/backfill-1225/run_log.md) |
| 2026-12-26 | `2026-12-26` | 主批 | 43 | 3.610 | 4.28 | A25/B15/C3 | [日报告](./XR-Daily-Report-2026-12-26.md) · [MOC](../papers/MOC/MOC-2026-12-26.md) · [7维表](../papers/daily/2026-12-26/7dim-table.md) · [运行日志](../papers/daily/2026-12-26/run_log.md) |
| 2026-12-26 | `backfill-1226` | backfill | 9 | 4.143 | 4.50 | A9 | [backfill 报告](./XR-Backfill-Report-1226.md) · [MOC](../papers/MOC/MOC-backfill-1226.md) · [7维表](../papers/daily/backfill-1226/7dim-table.md) · [运行日志](../papers/daily/backfill-1226/run_log.md) |
| 2026-12-26 | `backfill-1226-gap` | backfill | 3 | 3.607 | 3.85 | A2/B1 | [backfill 报告](./XR-Backfill-Report-1226-gap.md) · [MOC](../papers/MOC/MOC-backfill-1226-gap.md) · [7维表](../papers/daily/backfill-1226-gap/7dim-table.md) · [运行日志](../papers/daily/backfill-1226-gap/run_log.md) |
| 2026-12-27 | `2026-12-27` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-27.md) · [7维表](../papers/daily/2026-12-27/7dim-table.md) · [运行日志](../papers/daily/2026-12-27/run_log.md) |

## 六、backfill 单列（44 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2511.10647](https://arxiv.org/abs/2511.10647) | DA3：任意视角几何与位姿统一预测 | 空间感知与建图定位 | 4.50 | A | `backfill-1226` | [笔记](../papers/notes/2511.10647__depth-anything-3.md) |
| 2 | [2605.13794](https://arxiv.org/abs/2605.13794) | BlitzGS：城市级3DGS分布式加速 | 三维表征与渲染 | 4.50 | A | `backfill-1226` | [笔记](../papers/notes/2605.13794__blitzgs-distributed-city-3dgs.md) |
| 3 | [2507.12462](https://arxiv.org/abs/2507.12462) | STV2：统一前馈式3D点跟踪 | 空间感知与建图定位 | 4.50 | A | `backfill-1226` | [笔记](../papers/notes/2507.12462__spatialtrackerv2-3d-point-tracking.md) |
| 4 | [2412.09608](https://arxiv.org/abs/2412.09608) | TGH：长时体视频的时序高斯层次表示 | 三维表征与渲染 | 4.47 | A | `backfill-1226` | [笔记](../papers/notes/2412.09608__temporal-gaussian-hierarchy.md) |
| 5 | [2606.01247](https://arxiv.org/abs/2606.01247) | TVRBench：目标视角复现基准与闭环强化学习 | 感知与认知 | 4.40 | A | `backfill-1224` | [笔记](../papers/notes/2606.01247__tvrbench-target-viewpoint-reproduction.md) |
| 6 | [2509.25191](https://arxiv.org/abs/2509.25191) | VGGT-X：无COLMAP的可扩展3DGS重建 | 空间感知与建图定位 | 4.35 | A | `backfill-1224` | [笔记](../papers/notes/2509.25191__vggt-x-scalable-colmap-free-3dgs.md) |
| 7 | [2509.19297](https://arxiv.org/abs/2509.19297) | 体素对齐的前馈3DGS预测范式 | 三维表征与渲染 | 4.20 | A | `backfill-1223` | [笔记](../papers/notes/2509.19297__volsplat-voxel-aligned-3dgs.md) |
| 8 | [2112.01517](https://arxiv.org/abs/2112.01517) | ENeRF：粗几何引导实时自由视角视频 | 三维表征与渲染 | 4.15 | A | `backfill-1226` | [笔记](../papers/notes/2112.01517__enerf-realtime-freeview-video.md) |
| 9 | [2605.29891](https://arxiv.org/abs/2605.29891) | DVSM：解码器共享的极简视图合成模型最优 | 三维表征与渲染 | 4.15 | A | `backfill-1224` | [笔记](../papers/notes/2605.29891__dvsm-decoder-only-view-synthesis.md) |
| 10 | [2610.10855](https://arxiv.org/abs/2610.10855) | 单目人手视频驱动的灵巧手交互迁移 | 化身与人体 | 4.15 | A | `backfill-1223` | [笔记](../papers/notes/2610.10855__dexterous-hand-video-to-robot.md) |
| 11 | [2603.09703](https://arxiv.org/abs/2603.09703) | ProGS：3DGS渐进式编码与流式传输 | 三维表征与渲染 | 4.07 | A | `backfill-1224` | [笔记](../papers/notes/2603.09703__progressive-3dgs-coding.md) |
| 12 | [2606.01493](https://arxiv.org/abs/2606.01493) | SplatShot：单张无约束照片驱动的 3DGS 场景人物替换 | 化身与人体 | 4.07 | A | `backfill-1222` | [笔记](../papers/notes/2606.01493__splatshot-3dgs-person-replacement.md) |
| 13 | [2603.23487](https://arxiv.org/abs/2603.23487) | TETO：用RGB教师蒸馏真实事件流的运动估计与插帧 | 空间感知与建图定位 | 4.00 | A | `backfill-1224` | [笔记](../papers/notes/2603.23487__teto-event-motion-distillation-vfi.md) |
| 14 | [2606.24874](https://arxiv.org/abs/2606.24874) | FLUX3D：扩散对齐稀疏表征的高保真 3D 高斯生成 | 生成与世界模型 | 4.00 | A | `backfill-1222` | [笔记](../papers/notes/2606.24874__flux3d-diffusion-aligned-sparse-3dgs.md) |
| 15 | [2609.01899](https://arxiv.org/abs/2609.01899) | TAPVid-MV：多视角3D点追踪基准 | 评测与数据 | 3.92 | A | `backfill-1226` | [笔记](../papers/notes/2609.01899__tapvid-mv-multiview-benchmark.md) |
| 16 | [2412.03517](https://arxiv.org/abs/2412.03517) | NVComposer：免外部位姿对齐的多视角生成式NVS | 生成与世界模型 | 3.92 | A | `backfill-1225` | [笔记](../papers/notes/2412.03517__nvcomposer-unposed-multi-view-nvs.md) |
| 17 | [2606.20545](https://arxiv.org/abs/2606.20545) | WRBench：世界模型是否维持持久状态核的诊断基准 | 生成与世界模型 | 3.92 | A | `backfill-1223` | [笔记](../papers/notes/2606.20545__wrbench-persistent-state-core.md) |
| 18 | [2508.07372](https://arxiv.org/abs/2508.07372) | DIP-GS：深度图像先验稀疏视角高斯重建 | 三维表征与渲染 | 3.85 | A | `backfill-1226` | [笔记](../papers/notes/2508.07372__dip-gs-sparse-view-recovery.md) |
| 19 | [2603.14669](https://arxiv.org/abs/2603.14669) | RenderMem：以渲染作为空间记忆读取的视角条件空间推理 | 感知与认知 | 3.85 | A | `backfill-1222` | [笔记](../papers/notes/2603.14669__rendermem-rendering-as-spatial-memory-re.md) |
| 20 | [2604.05621](https://arxiv.org/abs/2604.05621) | 第一人称交互视频重建可交互3D场景 | 空间感知与建图定位 | 3.85 | A | `backfill-1223` | [笔记](../papers/notes/2604.05621__funrec-egocentric-functional-scene.md) |
| 21 | [2609.36454](https://arxiv.org/abs/2609.36454) | DynamicHOI：物理感知的耦合手-物交互重建 | 化身与人体 | 3.85 | A | `backfill-1223` | [笔记](../papers/notes/2609.36454__dynamichoi-coupled-dynamics-recon.md) |
| 22 | [2611.36051](https://arxiv.org/abs/2611.36051) | GazeSplat：把瞬时注视绑定到 3DGS 持久实例的视野外移动操作 | 人机交互与界面 | 3.85 | A | `backfill-1226-gap` | [笔记](../papers/notes/2611.36051__gazesplat-persistent-instance-binding.md) |
| 23 | [2612.22218](https://arxiv.org/abs/2612.22218) | GLIMPSE：面向行为解码与预测的注视—瞳孔自监督表征 | 感知与认知 | 3.85 | A | `backfill-1226-gap` | [笔记](../papers/notes/2612.22218__glimpse-gaze-pupil-encoder.md) |
| 24 | [2601.00051](https://arxiv.org/abs/2601.00051) | TeleWorld：生成-重建-引导闭环实时4D世界模型 | 生成与世界模型 | 3.75 | A | `backfill-1225` | [笔记](../papers/notes/2601.00051__teleworld-realtime-4d-world-model.md) |
| 25 | [2604.11038](https://arxiv.org/abs/2604.11038) | 第一视角视频建模可交互3D物体：函数模板与基准 | 空间感知与建图定位 | 3.75 | A | `backfill-1224` | [笔记](../papers/notes/2604.11038__egofun3d-function-template-3d-objects.md) |
| 26 | [2310.08585](https://arxiv.org/abs/2310.08585) | Im4D：网格几何与图像混合动态新视角合成 | 三维表征与渲染 | 3.70 | A | `backfill-1225` | [笔记](../papers/notes/2310.08585__im4d-hybrid-dynamic-nvs.md) |
| 27 | [2511.09827](https://arxiv.org/abs/2511.09827) | AHA!：3DGS场景中的人体化身与动态物体动画 | 化身与人体 | 3.70 | A | `backfill-1223` | [笔记](../papers/notes/2511.09827__aha-avatar-scene-animation-gs.md) |
| 28 | [2602.05132](https://arxiv.org/abs/2602.05132) | ARGaze：有界记忆在线流式注视估计 | 人机交互与界面 | 3.70 | A | `backfill-1226` | [笔记](../papers/notes/2602.05132__argaze-streaming-gaze.md) |
| 29 | [2603.17980](https://arxiv.org/abs/2603.17980) | Motion-MLLM：融合 IMU 自我运动的多模态大模型三维场景理解 | 感知与认知 | 3.70 | A | `backfill-1222` | [笔记](../papers/notes/2603.17980__motion-mllm-egomotion-mllm.md) |
| 30 | [2608.23984](https://arxiv.org/abs/2608.23984) | 源脸真伪检测：3D高斯头像基准与二阶段检测器 | 评测与数据 | 3.70 | A | `backfill-1225` | [笔记](../papers/notes/2608.23984__source-face-authenticity-3d-gaussian-hea.md) |
| 31 | [2611.03033](https://arxiv.org/abs/2611.03033) | GPU常驻：实时纹理网格重建与接缝校正 | 三维表征与渲染 | 3.70 | A | `backfill-1226` | [笔记](../papers/notes/2611.03033__gpu-native-textured-mesh-reconstruction.md) |
| 32 | [2603.20391](https://arxiv.org/abs/2603.20391) | 单目模型驱动的多视图人体网格恢复 | 化身与人体 | 3.65 | A | `backfill-1223` | [笔记](../papers/notes/2603.20391__multi-view-hmr-test-time-adaptation.md) |
| 33 | [2612.25288](https://arxiv.org/abs/2612.25288) | LLM智能体编程铰接动作：可编辑视频生成 | 生成与世界模型 | 3.65 | A | `backfill-1224` | [笔记](../papers/notes/2612.25288__agentic-articulated-motion-programming.md) |
| 34 | [2609.34347](https://arxiv.org/abs/2609.34347) | SAIL：解耦声学—空间编码与双流 Q-Former 的空间音频大模型 | 人机交互与界面 | 3.62 | A | `backfill-1222` | [笔记](../papers/notes/2609.34347__sail-spatial-audio-llm.md) |
| 35 | [2609.31198](https://arxiv.org/abs/2609.31198) | 光场基元：4D射线空间的可微基元 | 三维表征与渲染 | 3.57 | B | `backfill-1223` | [笔记](../papers/notes/2609.31198__light-field-primitive-nvs.md) |
| 36 | [2606.11129](https://arxiv.org/abs/2606.11129) | WorldOlympiad：世界模型三轨评测基准 | 评测与数据 | 3.50 | B | `backfill-1225` | [笔记](../papers/notes/2606.11129__worldolympiad-world-model-benchmark.md) |
| 37 | [2504.07955](https://arxiv.org/abs/2504.07955) | BoxDreamer：用包围盒角点做稀疏视角物体6D位姿 | 空间感知与建图定位 | 3.50 | B | `backfill-1225` | [笔记](../papers/notes/2504.07955__boxdreamer-box-corners-pose.md) |
| 38 | [2610.07883](https://arxiv.org/abs/2610.07883) | ReVar3R：面向前馈三维重建的规范（gauge）感知扰动不确定性 | 空间感知与建图定位 | 3.50 | B | `backfill-1222` | [笔记](../papers/notes/2610.07883__revar3r-gauge-aware-perturbation-uncerta.md) |
| 39 | [2602.12508](https://arxiv.org/abs/2602.12508) | PressureSLAT：单目图像重建3D接触压力场 | 器件触觉与系统 | 3.35 | B | `backfill-1225` | [笔记](../papers/notes/2602.12508__pressureslat-monocular-3d-pressure-field.md) |
| 40 | [2610.01148](https://arxiv.org/abs/2610.01148) | OptimusMesh：稀疏潜枢轴点云生成网格 | 生成与世界模型 | 3.35 | B | `backfill-1224` | [笔记](../papers/notes/2610.01148__sparse-latent-pivot-mesh.md) |
| 41 | [2611.03520](https://arxiv.org/abs/2611.03520) | PanoTac：低成本密集三轴触觉指尖 | 器件触觉与系统 | 3.30 | B | `backfill-1225` | [笔记](../papers/notes/2611.03520__panotac-dense-tri-axis-tactile.md) |
| 42 | [2412.14005](https://arxiv.org/abs/2412.14005) | PVSNet：单视图输入的实时位置感知新视角合成 | 三维表征与渲染 | 3.28 | B | `backfill-1222` | [笔记](../papers/notes/2412.14005__pvsnet-real-time-position-aware-view-syn.md) |
| 43 | [2612.20092](https://arxiv.org/abs/2612.20092) | M2Gaze：跨舱内与道路视角的多乘员 3D 注视目标数据集 | 评测与数据 | 3.12 | B | `backfill-1226-gap` | [笔记](../papers/notes/2612.20092__m2gaze-multi-occupant-gaze.md) |
| 44 | [2507.22810](https://arxiv.org/abs/2507.22810) | VRISE：VR沉浸式测绘教学实验室 | 人机交互与界面 | 2.73 | C | `backfill-1225` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **13** 个（主批 7 + backfill 6）；解析 XR 条目 **335** 条，周内按 id 去重后 **335** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（335 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
