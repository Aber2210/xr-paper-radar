# XR 周报总结 · 2026-W53（2026-12-28 ~ 2027-01-03）

> 周期：**2026-12-28（周一）~ 2027-01-03（周日）**（ISO 周 `2026-W53`）｜ 状态：**进行中**（数据截至 2026-12-31；本周尚未结束，后续每日运行自动刷新，周结束后自动归档）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 6 个批次目录：主批运行日 4 / backfill 2），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 144 篇（主批 119 / backfill 25）｜主批运行日 4 个（有稿 2 / 0 新稿 2）｜backfill 目录 2 个
- 均分 3.530（主批 3.526）｜中位 3.65｜最高 4.45（DGV-DLIVO：退化导引的激光雷达-惯性-…，A）
- S 级 0 篇（沿用各日判定）
- 覆盖 8 个 L1（生成与世界模型 33 / 三维表征与渲染 32 / 空间感知与建图定位 30 / 化身与人体 19）｜证据 FULL 140 / PARTIAL 4 / ABSTRACT_ONLY 0
- 环比 2026-W52：篇数 -191（335→144）｜均分 -0.070（3.600→3.530）｜最高 -0.05（4.50→4.45）｜S +0

- 证据：FULL 140 / PARTIAL 4 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：KW 67 / RESIDUAL_ADOPT 27 / replace 25 / TITLE_EXTRA 14 / KW_COOCC 11

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2612.43772](https://arxiv.org/abs/2612.43772) | 接力强迫：1.58次网络函数评估下的实时流式视频生成 | 生成与世界模型 | 4.22 | A | 通过先在流式机制下训练接力教师再做展开轨迹蒸馏，系统在一点五八次网络评估下同时超越四步基线的画质与两倍以上的前代实时吞吐，但用户研究仅来自内部二十一人。 | [笔记](../papers/notes/2612.43772__relay-forcing-streaming.md) |
| 2 | [2612.47147](https://arxiv.org/abs/2612.47147) | PixelWorld：LLM直接编写并执行像素程序生成物理一致视频 | 生成与世界模型 | 4.20 | A | LLM写Python直接生成RGB帧，在9个基准主指标领先：Physics-IQ达60.46（最佳视频模型51.11），PCVE达0.788。 | [笔记](../papers/notes/2612.47147__pixelworld-pixel-programming.md) |
| 3 | [2612.44390](https://arxiv.org/abs/2612.44390) | CRISP-SLAM：免标定、旋转一致、前馈引导的公里级驾驶单目 SLAM | 空间感知与建图定位 | 4.16 | A | 通过建模并在因子图中联合估计前馈几何网络的系统性旋转偏差，配合回环门控的相机内参自标定，免内参单目SLAM可在公里级驾驶路线上实现低漂移实时定位。 | [笔记](../papers/notes/2612.44390__crisp-slam.md) |
| 4 | [2612.43654](https://arxiv.org/abs/2612.43654) | GOLD：基于Utonia蒸馏特征的无重力方向不变激光雷达位置识别 | 空间感知与建图定位 | 4.15 | A | GOLD通过随机旋转蒸馏Utonia获得方向不变点特征，在任意倾侧旋转下R@1波动不超3.1个百分点且Oxford forests召回90.6%远超BEVPlace++的48.9%，代码与权重均已开放。 | [笔记](../papers/notes/2612.43654__gold-lidar-place-rec.md) |
| 5 | [2612.45474](https://arxiv.org/abs/2612.45474) | OpenWorldWM一致性基准：视频世界模型的熟悉度鸿沟与免训练3D引导 | 评测与数据 | 4.15 | A | 基准发现5个世界模型熟悉物体RVF/EVF比陌生高13.9/16.8分，免训练3D引导将鸿沟缩至4.8/2.6分。 | [笔记](../papers/notes/2612.45474__open-world-world-model-consistency.md) |
| 6 | [2612.46525](https://arxiv.org/abs/2612.46525) | OmniNWM-fast：实时交互式四维驾驶世界模型 | 生成与世界模型 | 4.15 | A | 八卡生成达 19.2/31.5 FPS，长时 FVD 较 OmniDreams 降 70.3%，单卡新视角查询达 29 Hz。 | [笔记](../papers/notes/2612.46525__omninwm-fast-4d-driving.md) |
| 7 | [2612.41623](https://arxiv.org/abs/2612.41623) | 3DProgramWorld：面向稠密三维动力学的可编程世界模型学习 | 生成与世界模型 | 4.13 | A | 3DProgramWorld让LLM编写并迭代自带学习算法的可执行三维物理程序，仅学172回合练习数据即在BEHAVIOR-1K测试误差1.92 cm优于PointWorld的2.13 cm，推理无需GPU。 | [笔记](../papers/notes/2612.41623__3dprogramworld.md) |
| 8 | [2612.43640](https://arxiv.org/abs/2612.43640) | 视频扩散模型即评论家：从无标注视频学习 3D 手部重建 | 化身与人体 | 4.13 | A | 把冻结视频扩散模型的流匹配重建误差当作感知二维位置与深度的可微评论家，无需三维手部标注，仅用一小时自我中心视频即可将手部相机空间定位误差降低三至七成。 | [笔记](../papers/notes/2612.43640__critichand.md) |
| 9 | [2612.42818](https://arxiv.org/abs/2612.42818) | PhyStory技术报告：持久时序记忆与实时第一人称世界模型 | 生成与世界模型 | 4.07 | A | 开源5B第一人称世界模型以全时间顺序上下文记忆17分钟内物体状态变化，LotusTea记忆分比Seedance 2.0高19分，3步蒸馏模型在B300与国产S5000上实现480p 30fps实时推理。 | [笔记](../papers/notes/2612.42818__phystory-egocentric-world.md) |
| 10 | [2612.46015](https://arxiv.org/abs/2612.46015) | Baram：实时音频驱动说话化身视频生成 | 化身与人体 | 4.07 | A | 单 H100 并发三路 480p 流（RTF 0.896），长时 LPIPS 从 0.272 降至 0.132，但相对 LongCat 胜率仅 47.8%。 | [笔记](../papers/notes/2612.46015__baram-realtime-talking-avatar.md) |

> backfill 批次 25 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

本周无 S 级（沿用各日判定；达线但未授 S 的批次按各日口径记 A，详见各日报告）。

- **本周最高分**：接力强迫：1.58次网络函数评估下的实时流式视频生成（2612.43772，4.22，A，生成与世界模型）：通过先在流式机制下训练接力教师再做展开轨迹蒸馏，系统在一点五八次网络评估下同时超越四步基线的画质与两倍以上的前代实时吞吐，但用户研究仅来自内部二十一人。
- **行动建议**：研发XR实时交互世界模型的团队应优先关注其接力教师初始化与后段GAN调度，可直接复用到自研少步流式学生模型上。工程部署时需先在目标消费级GPU（如RTX 4090/5090）上实测量化后的帧率与动作到画面延迟，并谨慎对待内部用户研究结论，补充外部用户盲测。

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 生成与世界模型 | 33 | 22.9% | 3.617 | 4.22 | 0 | 20 | 7 | 6 |
| 三维表征与渲染 | 32 | 22.2% | 3.519 | 4.05 | 0 | 16 | 12 | 4 |
| 空间感知与建图定位 | 30 | 20.8% | 3.627 | 4.45 | 0 | 19 | 8 | 3 |
| 化身与人体 | 19 | 13.2% | 3.617 | 4.13 | 0 | 11 | 7 | 1 |
| 器件触觉与系统 | 10 | 6.9% | 3.317 | 3.70 | 0 | 5 | 3 | 2 |
| 人机交互与界面 | 9 | 6.2% | 3.069 | 3.80 | 0 | 2 | 2 | 5 |
| 评测与数据 | 6 | 4.2% | 3.470 | 4.15 | 0 | 3 | 2 | 1 |
| 感知与认知 | 5 | 3.5% | 3.434 | 3.85 | 0 | 3 | 1 | 1 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-12-28 | `2026-12-28` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-28.md) · [7维表](../papers/daily/2026-12-28/7dim-table.md) · [运行日志](../papers/daily/2026-12-28/run_log.md) |
| 2026-12-29 | `2026-12-29` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-29.md) · [7维表](../papers/daily/2026-12-29/7dim-table.md) · [运行日志](../papers/daily/2026-12-29/run_log.md) |
| 2026-12-30 | `2026-12-30` | 主批 | 76 | 3.442 | 4.22 | A35/B25/C16 | [日报告](./XR-Daily-Report-2026-12-30.md) · [MOC](../papers/MOC/MOC-2026-12-30.md) · [7维表](../papers/daily/2026-12-30/7dim-table.md) · [运行日志](../papers/daily/2026-12-30/run_log.md) |
| 2026-12-30 | `backfill-1230` | backfill | 13 | 3.432 | 4.20 | A5/B6/C2 | [backfill 报告](./XR-Backfill-Report-1230.md) · [MOC](../papers/MOC/MOC-backfill-1230.md) · [7维表](../papers/daily/backfill-1230/7dim-table.md) · [运行日志](../papers/daily/backfill-1230/run_log.md) |
| 2026-12-31 | `2026-12-31` | 主批 | 43 | 3.674 | 4.20 | A30/B9/C4 | [日报告](./XR-Daily-Report-2026-12-31.md) · [MOC](../papers/MOC/MOC-2026-12-31.md) · [7维表](../papers/daily/2026-12-31/7dim-table.md) · [运行日志](../papers/daily/2026-12-31/run_log.md) |
| 2026-12-31 | `backfill-1231` | backfill | 12 | 3.674 | 4.45 | A9/B2/C1 | [backfill 报告](./XR-Backfill-Report-1231.md) · [MOC](../papers/MOC/MOC-backfill-1231.md) · [7维表](../papers/daily/backfill-1231/7dim-table.md) · [运行日志](../papers/daily/backfill-1231/run_log.md) |

## 六、backfill 单列（25 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2611.22385](https://arxiv.org/abs/2611.22385) | DGV-DLIVO：退化导引的激光雷达-惯性-视觉里程计 | 空间感知与建图定位 | 4.45 | A | `backfill-1231` | [笔记](../papers/notes/2611.22385__dgv-dlivo-tunnel-fusion.md) |
| 2 | [2609.38123](https://arxiv.org/abs/2609.38123) | HelixWorld：实时交互式音视世界模型 | 生成与世界模型 | 4.20 | A | `backfill-1230` | [笔记](../papers/notes/2609.38123__helixworld-av-world-model.md) |
| 3 | [2605.23889](https://arxiv.org/abs/2605.23889) | HorizonStream：用于流式三维重建的长时域注意力 | 空间感知与建图定位 | 4.05 | A | `backfill-1230` | [笔记](../papers/notes/2605.23889__horizonstream-streaming-3d.md) |
| 4 | [2610.39585](https://arxiv.org/abs/2610.39585) | TactoHand：从视频学习基于几何的手部表面稠密交互场 | 化身与人体 | 4.00 | A | `backfill-1230` | [笔记](../papers/notes/2610.39585__tactohand-fields.md) |
| 5 | [2609.38985](https://arxiv.org/abs/2609.38985) | MeshOctave：基于顶点分裂与重连级联的原生三维网格生成 | 生成与世界模型 | 3.90 | A | `backfill-1231` | [笔记](../papers/notes/2609.38985__meshoctave-split-rewire-mesh.md) |
| 6 | [2604.05638](https://arxiv.org/abs/2604.05638) | PanopticQuery：4D场景统一查询时推理 | 感知与认知 | 3.85 | A | `backfill-1231` | [笔记](../papers/notes/2604.05638__panopticquery-4d-query-reasoning.md) |
| 7 | [2604.09201](https://arxiv.org/abs/2604.09201) | CT-1：视觉-语言-相机模型向相机可控视频生成迁移空间推理知识 | 生成与世界模型 | 3.85 | A | `backfill-1231` | [笔记](../papers/notes/2604.09201__ct1-camera-video-control.md) |
| 8 | [2606.06891](https://arxiv.org/abs/2606.06891) | Stream3D-VLM：增量几何先验驱动的在线三维空间理解 | 感知与认知 | 3.85 | A | `backfill-1231` | [笔记](../papers/notes/2606.06891__stream3d-vlm-online-geometry.md) |
| 9 | [2608.20335](https://arxiv.org/abs/2608.20335) | 4DAnyone：从随手单目视频重建可自由视角4D人体 | 化身与人体 | 3.85 | A | `backfill-1231` | [笔记](../papers/notes/2608.20335__4danyone-monocular-4d-avatar.md) |
| 10 | [2407.13337](https://arxiv.org/abs/2407.13337) | 基于代价体融合的长期三维点跟踪 | 空间感知与建图定位 | 3.70 | A | `backfill-1230` | [笔记](../papers/notes/2407.13337__3d-point-tracking-cost-volume.md) |
| 11 | [2606.03499](https://arxiv.org/abs/2606.03499) | Poison-3DGS：3D高斯泼溅投毒可检测性的分阶段基准 | 评测与数据 | 3.70 | A | `backfill-1231` | [笔记](../papers/notes/2606.03499__poison-3dgs-stage-detection.md) |
| 12 | [2605.30940](https://arxiv.org/abs/2605.30940) | SwanSphere：面向全景视频与文本的流式空间音频生成框架 | 器件触觉与系统 | 3.65 | A | `backfill-1231` | [笔记](../papers/notes/2605.30940__swansphere-streaming-spatial-audio.md) |
| 13 | [2606.07514](https://arxiv.org/abs/2606.07514) | UniSHARP：通用相机的单目高斯视图合成 | 三维表征与渲染 | 3.65 | A | `backfill-1231` | [笔记](../papers/notes/2606.07514__unisharp-universal-view-synthesis.md) |
| 14 | [2610.34415](https://arxiv.org/abs/2610.34415) | 基于可执行规划与自蒸馏 Transfusion 的空间音频生成与编辑 | 器件触觉与系统 | 3.63 | A | `backfill-1230` | [笔记](../papers/notes/2610.34415__ambit-spatial-audio.md) |
| 15 | [2508.20080](https://arxiv.org/abs/2508.20080) | Seam360GS：面向真实双鱼眼全向图像的无缝360度高斯泼溅 | 三维表征与渲染 | 3.58 | B | `backfill-1230` | [笔记](../papers/notes/2508.20080__seam360gs-dual-fisheye.md) |
| 16 | [2406.00434](https://arxiv.org/abs/2406.00434) | MoDGS：融合深度先验的随意单目视频动态高斯泼溅 | 三维表征与渲染 | 3.50 | B | `backfill-1230` | [笔记](../papers/notes/2406.00434__modgs-mono-dynamic-gs.md) |
| 17 | [2507.11971](https://arxiv.org/abs/2507.11971) | HPR3D：用于高保真三维重建与可控编辑的层级代理表示 | 三维表征与渲染 | 3.43 | B | `backfill-1230` | [笔记](../papers/notes/2507.11971__hpr3d-proxy-reconstruction.md) |
| 18 | [2605.07604](https://arxiv.org/abs/2605.07604) | SAM 3D Animal：可提示的野外多动物三维重建 | 空间感知与建图定位 | 3.30 | B | `backfill-1231` | [笔记](../papers/notes/2605.07604__sam-3d-animal-promptable.md) |
| 19 | [2509.09546](https://arxiv.org/abs/2509.09546) | 基于乳头状形貌的神经形态学初始滑移检测系统 | 器件触觉与系统 | 3.23 | B | `backfill-1230` | [笔记](../papers/notes/2509.09546__neurotac-scnn-slip.md) |
| 20 | [2603.20857](https://arxiv.org/abs/2603.20857) | FRoG：快速且鲁棒的形变三维高斯泼溅 | 三维表征与渲染 | 3.23 | B | `backfill-1230` | [笔记](../papers/notes/2603.20857__frog-deformable-gs.md) |
| 21 | [2608.20626](https://arxiv.org/abs/2608.20626) | PULSE：基于流体逻辑顺序激励的可穿戴气动触觉单元 | 器件触觉与系统 | 3.07 | B | `backfill-1231` | [笔记](../papers/notes/2608.20626__pulse-pneumatic-haptic-sleeve.md) |
| 22 | [2502.09960](https://arxiv.org/abs/2502.09960) | 全局-局部遥操作接口：选择性直接映射与避奇异运动映射 | 人机交互与界面 | 3.01 | B | `backfill-1230` | [笔记](../papers/notes/2502.09960__gl-teleop-interface.md) |
| 23 | [2412.16321](https://arxiv.org/abs/2412.16321) | XR for All：产业实践者视角下的 XR 无障碍集成障碍与支持需求 | 人机交互与界面 | 2.97 | C | `backfill-1231` | — |
| 24 | [2509.19073](https://arxiv.org/abs/2509.19073) | WaveletGaussian：基于小波域扩散的稀疏视角3D高斯物体重建 | 三维表征与渲染 | 2.85 | C | `backfill-1230` | — |
| 25 | [2410.06475](https://arxiv.org/abs/2410.06475) | 三维表示方法综述：存储结构与查询能力视角 | 评测与数据 | 2.20 | C | `backfill-1230` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **6** 个（主批 4 + backfill 2）；解析 XR 条目 **144** 条，周内按 id 去重后 **144** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（144 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
