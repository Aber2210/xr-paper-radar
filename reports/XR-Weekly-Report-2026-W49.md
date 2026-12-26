# XR 周报总结 · 2026-W49（2026-11-30 ~ 2026-12-06）

> 周期：**2026-11-30（周一）~ 2026-12-06（周日）**（ISO 周 `2026-W49`）｜ 状态：**已归档**（数据截至 2026-12-06）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 12 个批次目录：主批运行日 7 / backfill 5），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 368 篇（主批 340 / backfill 28）｜主批运行日 7 个（有稿 5 / 0 新稿 2）｜backfill 目录 5 个
- 均分 3.612（主批 3.605）｜中位 3.70｜最高 4.57（可再巩固的流式三维重建，S）
- S 级 3 篇：2611.36099 4.57（可再巩固的流式三维重建）、2611.36991 4.35（Rattan：用结构化离散流“生长…）、2611.36476 4.30（CamCanvas：视频世界模型中…）
- 覆盖 8 个 L1（空间感知与建图定位 105 / 生成与世界模型 76 / 三维表征与渲染 56 / 化身与人体 38）｜证据 FULL 360 / PARTIAL 8 / ABSTRACT_ONLY 0
- 环比 2026-W48：篇数 +118（250→368）｜均分 -0.012（3.624→3.612）｜最高 +0.00（4.57→4.57）｜S +0

- 证据：FULL 360 / PARTIAL 8 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：未标注 368

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2611.36099](https://arxiv.org/abs/2611.36099) | 可再巩固的流式三维重建 | 空间感知与建图定位 | 4.57 | S | 把 VBR 的 ATE 从 29.21 m 压到 4.72 m，首次让纯前向流式重建在多数基准上胜过带回环后端的系统。 | [笔记](../papers/notes/2611.36099__reconsolidatable-streaming-3d-reconstruction.md) |
| 2 | [2612.05911](https://arxiv.org/abs/2612.05911) | SLAM3R-V2：单目 RGB 视频的全局一致稠密 SLAM | 空间感知与建图定位 | 4.50 | A | SLAM3R-V2 用 G2C 层次化回环精化把纯前馈稠密 SLAM 的漂移大幅压下（EuRoC 190→8.7 cm），在多数据集上领先在线方法且代码已开源。 | [笔记](../papers/notes/2612.05911__slam3r-v2-globally-consistent-dense-slam-from-monocu.md) |
| 3 | [2612.00969](https://arxiv.org/abs/2612.00969) | WorldLifter：单图物理落地的可控场景生成 | 生成与世界模型 | 4.43 | A | 单图加仿真加视频生成，真机成功率 55.2% vs 4.0%（13.8 倍）。 | [笔记](../papers/notes/2612.00969__worldlifter-photorealistic-controllable-and-physics-.md) |
| 4 | [2611.36991](https://arxiv.org/abs/2611.36991) | Rattan：用结构化离散流“生长”网格 | 生成与世界模型 | 4.35 | S | 在 Toys4K 把 CD 从 Nexus† 的 2.24 降到 1.46、HD 从 7.32 降到 3.88 且训练快 4.9–12×，最硬的一点是证明变基数网格可以在离散结构上直接“生长”，无需序列化也无需 latent autoencoder。 | [笔记](../papers/notes/2611.36991__rattan-growing-meshes-with-structured-discrete-flows.md) |
| 5 | [2611.36476](https://arxiv.org/abs/2611.36476) | CamCanvas：视频世界模型中的绝对相机放置 | 生成与世界模型 | 4.30 | S | 90° 跳变回访的 return AUC 从 0 升到 94.7、中位误差 70°→0.2°，把回访从运动执行改写成内容检索。 | [笔记](../papers/notes/2611.36476__camcanvas-absolute-camera-placement-in-video-world-m.md) |
| 6 | [2612.00730](https://arxiv.org/abs/2612.00730) | 基于边界参考几何输运的量程外米制深度外推 | 空间感知与建图定位 | 4.30 | A | 边界参考几何输运把远超 AbsRel 从 0.118 降到 0.062。 | [笔记](../papers/notes/2612.00730__metric-depth-extrapolation-beyond-sensing-range-via-.md) |
| 7 | [2612.01495](https://arxiv.org/abs/2612.01495) | PhysMap：面向交互场景的物性在线高斯泼溅建图 | 空间感知与建图定位 | 4.30 | A | 在线建图中估计物性，密度误差减半，模量降 20–47%，仅需 2 s。 | [笔记](../papers/notes/2612.01495__physmap-online-gaussian-splatting-mapping-of-physica.md) |
| 8 | [2612.03790](https://arxiv.org/abs/2612.03790) | PVGT：面向前馈三维重建的像素感知视觉几何 Transformer | 空间感知与建图定位 | 4.30 | A | 以 0.8% 参数代价把 sub-patch 像素证据接入跨视图注意力，在不增 token 与分辨率的前提下显著提升前馈三维重建的位姿与深度精度。 | [笔记](../papers/notes/2612.03790__pvgt-pixel-aware-visual-geometry-transformer-for-fee.md) |
| 9 | [2612.01125](https://arxiv.org/abs/2612.01125) | Anchor4D：测地感知注意力的视频驱动网格动画 | 化身与人体 | 4.27 | A | 测地偏置注意力让运动沿曲面传播，轨迹误差降 40%，4.4 s/段。 | [笔记](../papers/notes/2612.01125__anchor4d-geodesic-aware-attention-for-video-driven-m.md) |
| 10 | [2612.01686](https://arxiv.org/abs/2612.01686) | 统一 4D 重建与识别的一体化前馈模型 | 空间感知与建图定位 | 4.27 | A | 单网络统一 4D 重建、跟踪与分割，Waymo DAP 9.0 为基线 2.4 倍。 | [笔记](../papers/notes/2612.01686__one-4rrow-every-target-unified-4d-reconstruction-and.md) |

> backfill 批次 28 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

### 1. 可再巩固的流式三维重建（2611.36099，4.57，S）

- **一句话结论**：把 VBR 的 ATE 从 29.21 m 压到 4.72 m，首次让纯前向流式重建在多数基准上胜过带回环后端的系统。

**行动建议**（摘自原子笔记）：

- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。
- 有公开代码/项目页，可先跑通再评估迁移成本。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2611.36099__reconsolidatable-streaming-3d-reconstruction.md)

### 2. Rattan：用结构化离散流“生长”网格（2611.36991，4.35，S）

- **一句话结论**：在 Toys4K 把 CD 从 Nexus† 的 2.24 降到 1.46、HD 从 7.32 降到 3.88 且训练快 4.9–12×，最硬的一点是证明变基数网格可以在离散结构上直接“生长”，无需序列化也无需 latent autoencoder。

**行动建议**（摘自原子笔记）：

- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。
- 未提供代码，复现需按正文细节自行实现。

- **赛道**：生成与世界模型 ｜ 证据：FULL ｜ [笔记](../papers/notes/2611.36991__rattan-growing-meshes-with-structured-discrete-flows.md)

### 3. CamCanvas：视频世界模型中的绝对相机放置（2611.36476，4.30，S）

- **一句话结论**：90° 跳变回访的 return AUC 从 0 升到 94.7、中位误差 70°→0.2°，把回访从运动执行改写成内容检索。

**行动建议**（摘自原子笔记）：

- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。
- 未提供代码，复现需按正文细节自行实现。

- **赛道**：生成与世界模型 ｜ 证据：FULL ｜ [笔记](../papers/notes/2611.36476__camcanvas-absolute-camera-placement-in-video-world-m.md)

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 空间感知与建图定位 | 105 | 28.5% | 3.725 | 4.57 | 1 | 71 | 28 | 5 |
| 生成与世界模型 | 76 | 20.7% | 3.785 | 4.50 | 2 | 56 | 17 | 1 |
| 三维表征与渲染 | 56 | 15.2% | 3.629 | 4.15 | 0 | 34 | 20 | 2 |
| 化身与人体 | 38 | 10.3% | 3.630 | 4.30 | 0 | 24 | 11 | 3 |
| 感知与认知 | 27 | 7.3% | 3.565 | 4.15 | 0 | 15 | 9 | 3 |
| 评测与数据 | 26 | 7.1% | 3.510 | 4.07 | 0 | 15 | 8 | 3 |
| 人机交互与界面 | 22 | 6.0% | 2.933 | 4.08 | 0 | 3 | 7 | 12 |
| 器件触觉与系统 | 18 | 4.9% | 3.176 | 4.00 | 0 | 5 | 7 | 6 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-11-30 | `2026-11-30` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-30.md) · [7维表](../papers/daily/2026-11-30/7dim-table.md) · [运行日志](../papers/daily/2026-11-30/run_log.md) |
| 2026-12-01 | `2026-12-01` | 主批 | 62 | 3.603 | 4.57 | S3/A38/B14/C7 | [日报告](./XR-Daily-Report-2026-12-01.md) · [MOC](../papers/MOC/MOC-2026-12-01.md) · [7维表](../papers/daily/2026-12-01/7dim-table.md) · [运行日志](../papers/daily/2026-12-01/run_log.md) |
| 2026-12-01 | `backfill-1201` | backfill | 5 | 3.542 | 4.50 | A3/C2 | [backfill 报告](./XR-Backfill-Report-backfill-1201.md) · [MOC](../papers/MOC/MOC-backfill-1201.md) · [7维表](../papers/daily/backfill-1201/7dim-table.md) |
| 2026-12-02 | `2026-12-02` | 主批 | 79 | 3.481 | 4.08 | A36/B31/C12 | [日报告](./XR-Daily-Report-2026-12-02.md) · [MOC](../papers/MOC/MOC-2026-12-02.md) · [7维表](../papers/daily/2026-12-02/7dim-table.md) · [运行日志](../papers/daily/2026-12-02/run_log.md) |
| 2026-12-02 | `backfill-1202` | backfill | 5 | 3.546 | 3.70 | A2/B3 | [MOC](../papers/MOC/MOC-backfill-1202.md) · [7维表](../papers/daily/backfill-1202/7dim-table.md) |
| 2026-12-03 | `2026-12-03` | 主批 | 75 | 3.692 | 4.43 | A53/B17/C5 | [日报告](./XR-Daily-Report-2026-12-03.md) · [MOC](../papers/MOC/MOC-2026-12-03.md) · [7维表](../papers/daily/2026-12-03/7dim-table.md) · [运行日志](../papers/daily/2026-12-03/run_log.md) |
| 2026-12-03 | `backfill-1203` | backfill | 6 | 3.820 | 4.30 | A4/B2 | [MOC](../papers/MOC/MOC-backfill-1203.md) · [7维表](../papers/daily/backfill-1203/7dim-table.md) |
| 2026-12-04 | `2026-12-04` | 主批 | 56 | 3.709 | 4.30 | A42/B10/C4 | [日报告](./XR-Daily-Report-2026-12-04.md) · [MOC](../papers/MOC/MOC-2026-12-04.md) · [7维表](../papers/daily/2026-12-04/7dim-table.md) · [运行日志](../papers/daily/2026-12-04/run_log.md) |
| 2026-12-04 | `backfill-1204` | backfill | 6 | 3.783 | 4.00 | A5/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1204.md) · [MOC](../papers/MOC/MOC-backfill-1204.md) · [7维表](../papers/daily/backfill-1204/7dim-table.md) |
| 2026-12-05 | `2026-12-05` | 主批 | 68 | 3.571 | 4.50 | A36/B27/C5 | [日报告](./XR-Daily-Report-2026-12-05.md) · [MOC](../papers/MOC/MOC-2026-12-05.md) · [7维表](../papers/daily/2026-12-05/7dim-table.md) · [运行日志](../papers/daily/2026-12-05/run_log.md) |
| 2026-12-05 | `backfill-1205` | backfill | 6 | 3.717 | 4.15 | A4/B2 | [backfill 报告](./XR-Backfill-Report-backfill-1205.md) · [MOC](../papers/MOC/MOC-backfill-1205.md) · [7维表](../papers/daily/backfill-1205/7dim-table.md) |
| 2026-12-06 | `2026-12-06` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-06.md) · [7维表](../papers/daily/2026-12-06/7dim-table.md) · [运行日志](../papers/daily/2026-12-06/run_log.md) |

## 六、backfill 单列（28 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2610.27690](https://arxiv.org/abs/2610.27690) | NeoWorld-3：从像素到代码定义的物理世界 | 生成与世界模型 | 4.50 | A | `backfill-1201` | [笔记](../papers/notes/2610.27690__neoworld-3-from-pixels-to-code-defined-physical-worl.md) |
| 2 | [2611.39976](https://arxiv.org/abs/2611.39976) | HoloMotion-1.5：100 GPU 小时内用万小时数据训练 0.4B MoE 人形动作跟踪器 | 化身与人体 | 4.30 | A | `backfill-1203` | [笔记](../papers/notes/2611.39976__holomotion-1-5-training-a-0-4b-moe-transformer-for-h.md) |
| 3 | [2605.30215](https://arxiv.org/abs/2605.30215) | 既视迭代：用循环 Transformer 做多视图三维重建 | 空间感知与建图定位 | 4.20 | A | `backfill-1203` | [笔记](../papers/notes/2605.30215__d-ej-a-view-looping-transformers-for-multi-view-3d-r.md) |
| 4 | [2608.00931](https://arxiv.org/abs/2608.00931) | Stipple：结合视觉惯性 SLAM 的实时光度 3DGS | 空间感知与建图定位 | 4.15 | A | `backfill-1205` | [笔记](../papers/notes/2608.00931__stipple-real-time-photometric-3dgs-with-visual-inert.md) |
| 5 | [2608.05704](https://arxiv.org/abs/2608.05704) | GARD-GS：几何引导的锚点正则蒸馏——从点云到高斯泼溅 | 三维表征与渲染 | 4.00 | A | `backfill-1204` | [笔记](../papers/notes/2608.05704__gard-gs-geometry-guided-anchor-regularized-distillat.md) |
| 6 | [2612.01342](https://arxiv.org/abs/2612.01342) | GSWAM：面向机器人操作的统一高斯世界动作模型 | 生成与世界模型 | 4.00 | A | `backfill-1204` | [笔记](../papers/notes/2612.01342__gswam-a-unified-gaussian-world-action-model-for-robo.md) |
| 7 | [2611.40722](https://arxiv.org/abs/2611.40722) | FAST-LIVO-RS：卷帘快门感知的激光-惯性-视觉里程计 | 空间感知与建图定位 | 3.93 | A | `backfill-1203` | [笔记](../papers/notes/2611.40722__fast-livo-rs-rolling-shutter-aware-lidar-inertial-vi.md) |
| 8 | [2605.10705](https://arxiv.org/abs/2605.10705) | TransmissiveGS：残差引导的解耦高斯泼溅透射场景重建与渲染 | 三维表征与渲染 | 3.85 | A | `backfill-1204` | [笔记](../papers/notes/2605.10705__transmissivegs-residual-guided-disentangled-gaussian.md) |
| 9 | [2605.15477](https://arxiv.org/abs/2605.15477) | EgoExo-WM：释放第三人称视频用于第一人称世界模型 | 生成与世界模型 | 3.85 | A | `backfill-1204` | [笔记](../papers/notes/2605.15477__egoexo-wm-unlocking-exo-video-for-ego-world-models.md) |
| 10 | [2606.31777](https://arxiv.org/abs/2606.31777) | Mesh BDF：面向 3D 原生网格生成的重心占优场 | 生成与世界模型 | 3.85 | A | `backfill-1205` | [笔记](../papers/notes/2606.31777__mesh-bdf-barycentric-dominance-field-for-3d-native-m.md) |
| 11 | [2608.04842](https://arxiv.org/abs/2608.04842) | RORA：带关节的真实物体重建 | 空间感知与建图定位 | 3.85 | A | `backfill-1201` | [笔记](../papers/notes/2608.04842__rora-realistic-object-reconstruction-with-articulati.md) |
| 12 | [2610.28257](https://arxiv.org/abs/2610.28257) | SplatFlux：从视频潜变量前馈重建与生成 4D 高斯 | 三维表征与渲染 | 3.85 | A | `backfill-1205` | [笔记](../papers/notes/2610.28257__splatflux-feed-forward-4d-gaussian-reconstruction-an.md) |
| 13 | [2606.27720](https://arxiv.org/abs/2606.27720) | 人体与场景同一世界重建 | 化身与人体 | 3.70 | A | `backfill-1202` | [笔记](../papers/notes/2606.27720__scene-and-human-in-one-world-reconstruction-in-a-fee.md) |
| 14 | [2610.22311](https://arxiv.org/abs/2610.22311) | Velox：空间记忆让世界模型更高效 | 生成与世界模型 | 3.70 | A | `backfill-1204` | [笔记](../papers/notes/2610.22311__velox-spatial-memory-makes-world-models-efficient.md) |
| 15 | [2610.37098](https://arxiv.org/abs/2610.37098) | 高斯场景部件级指代分割 | 感知与认知 | 3.70 | A | `backfill-1202` | [笔记](../papers/notes/2610.37098__splatscout-query-driven-part-level-referring-segment.md) |
| 16 | [2604.13856](https://arxiv.org/abs/2604.13856) | Any3DAvatar：单张人像的快速高保真全头 3D 虚拟人重建 | 化身与人体 | 3.65 | A | `backfill-1205` | [笔记](../papers/notes/2604.13856__any3davatar-fast-and-high-quality-full-head-3d-avata.md) |
| 17 | [2606.05124](https://arxiv.org/abs/2606.05124) | 几何高斯：解耦高斯泼溅中的外观与几何 | 三维表征与渲染 | 3.65 | A | `backfill-1203` | [笔记](../papers/notes/2606.05124__geometry-gaussians-decoupling-appearance-and-geometr.md) |
| 18 | [2503.01199](https://arxiv.org/abs/2503.01199) | LiteGS：通过系统与算法协同设计在亚分钟内训练 3DGS 的高性能框架 | 三维表征与渲染 | 3.60 | A | `backfill-1201` | [笔记](../papers/notes/2503.01199__litegs-a-high-performance-framework-to-train-3dgs-in.md) |
| 19 | [2608.01726](https://arxiv.org/abs/2608.01726) | G-Skin：用生成式视觉先验学习绑定三维高斯 | 化身与人体 | 3.57 | B | `backfill-1203` | [笔记](../papers/notes/2608.01726__g-skin-learning-to-bind-3d-gaussians-with-generative.md) |
| 20 | [2607.05376](https://arxiv.org/abs/2607.05376) | 四维锚定长多视角视频生成 | 生成与世界模型 | 3.55 | B | `backfill-1202` | [笔记](../papers/notes/2607.05376__mv-forcing-long-multi-view-video-generation-via-4d-g.md) |
| 21 | [2609.06017](https://arxiv.org/abs/2609.06017) | RAW 域穿烟高斯泼溅 | 三维表征与渲染 | 3.50 | B | `backfill-1202` | [笔记](../papers/notes/2609.06017__fujinsplat-seeing-through-smoke-with-raw-domain-nove.md) |
| 22 | [2611.10967](https://arxiv.org/abs/2611.10967) | BAT-WAM：在灵巧手世界动作模型中桥接动作与触觉 | 器件触觉与系统 | 3.45 | B | `backfill-1205` | [笔记](../papers/notes/2611.10967__bat-wam-bridging-action-and-touch-in-world-action-mo.md) |
| 23 | [2611.39740](https://arxiv.org/abs/2611.39740) | SpatialProbe：诊断视觉语言模型面向细粒度空间推理的内部 3D 表示 | 感知与认知 | 3.35 | B | `backfill-1205` | [笔记](../papers/notes/2611.39740__spatialprobe-diagnosing-internal-3d-representations-.md) |
| 24 | [2505.07373](https://arxiv.org/abs/2505.07373) | 几何先验引导的野外神经隐式表面重建 | 空间感知与建图定位 | 3.30 | B | `backfill-1204` | [笔记](../papers/notes/2505.07373__geometric-prior-guided-neural-implicit-surface-recon.md) |
| 25 | [2605.09620](https://arxiv.org/abs/2605.09620) | AR 就地几何采集与重组 | 空间感知与建图定位 | 3.28 | B | `backfill-1202` | [笔记](../papers/notes/2605.09620__mixr-harvesting-and-recomposing-geometry-from-real-w.md) |
| 26 | [2611.15834](https://arxiv.org/abs/2611.15834) | 触觉该在哪个潜空间生成：图像潜变量还保留材质识别能力吗 | 器件触觉与系统 | 3.27 | B | `backfill-1203` | [笔记](../papers/notes/2611.15834__where-to-generate-touch-do-image-latents-preserve-ma.md) |
| 27 | [2511.08763](https://arxiv.org/abs/2511.08763) | 沉浸式房间中的多智能体运动动力学建模 | 人机交互与界面 | 2.96 | C | `backfill-1201` | — |
| 28 | [2609.08449](https://arxiv.org/abs/2609.08449) | GSComplete：基于 2D 扩散先验的 Gaussian Splat 补全 | 三维表征与渲染 | 2.80 | C | `backfill-1201` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **12** 个（主批 7 + backfill 5）；解析 XR 条目 **368** 条，周内按 id 去重后 **368** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（368 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
