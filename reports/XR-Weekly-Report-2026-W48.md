# XR 周报总结 · 2026-W48（2026-11-23 ~ 2026-11-29）

> 周期：**2026-11-23（周一）~ 2026-11-29（周日）**（ISO 周 `2026-W48`）｜ 状态：**已归档**（数据截至 2026-11-29）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 11 个批次目录：主批运行日 7 / backfill 4），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 250 篇（主批 219 / backfill 31）｜主批运行日 7 个（有稿 4 / 0 新稿 3）｜backfill 目录 4 个
- 均分 3.624（主批 3.610）｜中位 3.70｜最高 4.57（MoGe-4D：高效、灵活、统一的稠密运动与几何，S）
- S 级 3 篇：2611.32198 4.57（MoGe-4D：高效、灵活、统一的…）、2611.32445 4.40（值得记住的网格：交互式视频世界中的…）、2611.32523 4.38（AirLeg：鲁棒精确的自监督视觉…）
- 覆盖 8 个 L1（空间感知与建图定位 64 / 三维表征与渲染 40 / 化身与人体 38 / 生成与世界模型 34）｜证据 FULL 246 / PARTIAL 4 / ABSTRACT_ONLY 0
- 环比 2026-W47：篇数 +103（147→250）｜均分 -0.003（3.627→3.624）｜最高 +0.14（4.43→4.57）｜S +3

- 证据：FULL 246 / PARTIAL 4 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：未标注 250

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2611.32198](https://arxiv.org/abs/2611.32198) | MoGe-4D：高效、灵活、统一的稠密运动与几何 | 空间感知与建图定位 | 4.57 | S | 把 4D 预测收敛成「一次 query 返回 allo/ego 成对点图」这一接口：几何、运动、相机位姿由同一组稠密坐标给出，位姿退化为闭式刚体对齐且不依赖参考帧——3D 跟踪全点 RelEPE 相机系 0.084 vs V-DPM 0.160（−47.5%）、世界系 0.077 vs 0.138，多视图重建全局点 … | [笔记](../papers/notes/2611.32198__moge-4d-efficient-flexible-and-unified-dense-motion-.md) |
| 2 | [2611.32445](https://arxiv.org/abs/2611.32445) | 值得记住的网格：交互式视频世界中的持久外观 | 生成与世界模型 | 4.40 | S | 把 coarse mesh 当地址而不是画布：在物体自身坐标系按表面积分 cell 存渲染器自己的 K/V，使外观随物体移动与关节运动一起走、跨 agent 共享同一地址——动态场景 object permanence 91.5 vs 最强基线 34.7（HSSD）、94.1 vs 43.4（MutableWorld… | [笔记](../papers/notes/2611.32445__a-mesh-to-remember-persistent-appearance-for-interac.md) |
| 3 | [2611.32523](https://arxiv.org/abs/2611.32523) | AirLeg：鲁棒精确的自监督视觉—惯性—腿式 SLAM 系统 | 空间感知与建图定位 | 4.38 | S | 把 imperative learning 用于「仿真预训练本体感知模型 → 真机」的跨模态自适应：腿式里程计精化视觉地图，精化后的地图再以重投影而非位姿回归监督网络，并用稀疏伴随避免展开 BA——GrandTour 17 条序列常规 ATE 0.15 m / 困难 0.23 m，是唯一全部 17 条都 <0.4 m… | [笔记](../papers/notes/2611.32523__airleg-a-robust-and-accurate-self-supervised-visual-.md) |
| 4 | [2611.34480](https://arxiv.org/abs/2611.34480) | ProManO：超越 Sim(3)、以视觉惯性锚点实现前馈几何的度量升级 | 空间感知与建图定位 | 4.35 | A | 把「用哪种变换把前馈稠密几何对齐到 VIO 稀疏锚点」从设计选择变成可推导结论：证明标定后与内参相容的变换恰为 Sim(3) 与无穷远平面 3 自由度的 10 维浸入子流形（多出的模式在图像中不可见），并把沿射线锚点协方差、可观测性门控与可认证相似同步放进同一个 EM——EuRoC F1 53.99% / CD 0.… | [笔记](../papers/notes/2611.34480__promano-beyond-sim-3-for-metric-upgrade-of-feed-forw.md) |
| 5 | [2611.34944](https://arxiv.org/abs/2611.34944) | AnyCam：用任意物体表征相机来做视频生成 | 生成与世界模型 | 4.35 | A | 用锚物体的 3D 高斯沿目标轨迹渲染出的图当相机信号，替换参数化位姿与几何 warp，一次拿到尺度感知、视角完备、相对物体三个性质——CO3D PSNR 14.08、anchor IoU 0.814（GEN3C 0.346、FID 74.8→56.0），417 帧长视频旋转误差 10.94° vs 27.93°，流式… | [笔记](../papers/notes/2611.34944__anycam-anything-can-represent-camera-for-video-gener.md) |
| 6 | [2611.26744](https://arxiv.org/abs/2611.26744) | forth：以仅前向的代理-控制配对夯实触觉 VLA 执行 | 器件触觉与系统 | 4.27 | A | 把触觉 VLA 的适配与滑移门控全部压在纯前向路径上（Forward-Forward + 零阶），冻结 4-bit 骨干：LIBERO 97.6% 追平反传，峰值显存仅 334 MB（1/7.12）、延迟 58.8 ms（1/2），滑移门控夹持力 0.77 N 对 reflex ramp 22.43 N（1/29）。 | [笔记](../papers/notes/2611.26744__forth-grounding-tactile-vla-execution-via-forward-on.md) |
| 7 | [2611.27290](https://arxiv.org/abs/2611.27290) | EgoLAM：从手部与头部运动学习潜动作 | 化身与人体 | 4.27 | A | 用同参考系实测手腕位姿给潜动作瓶颈做监督、把头动作为独立条件交给前向模型，并用对抗与 warp 一致性把相机运动挤出码中：LIBERO 三套件 79.38%（比专家 BC 高 28.73 点），首次给出 AD/IC 两项可诊断「潜动作是否真装了运动」的第一视角指标。 | [笔记](../papers/notes/2611.27290__egolam-learning-latent-actions-from-hand-and-head-mo.md) |
| 8 | [2611.27963](https://arxiv.org/abs/2611.27963) | 非穿透世界模型 | 生成与世界模型 | 4.27 | A | 首次把非穿透写成无几何世界模型上的约束问题，并证明生成器隐状态已含碰撞信息：六个模型平均违规率 74%→16%（LingBot 89%→4%），Pred 模式每条仅多 0.7 s 而原始后处理要 53.7 s。 | [笔记](../papers/notes/2611.27963__non-penetrating-world-models.md) |
| 9 | [2611.31140](https://arxiv.org/abs/2611.31140) | HoloSplat：面向前馈人体重建的实时 token 流式传输 | 化身与人体 | 4.21 | A | 把码率控制点从 Gaussian 属性前移到 Gaussian head 之前的 token 空间，并用零膨胀逆自回归熵编码：4×RTX 5090 上 32.2 FPS @ 50 Mbit/s，笔记本 3050 Ti 解码单帧 22.1 ms，Pro 档 208.2 kB/帧仅为未压缩 float32 的 1/22.… | [笔记](../papers/notes/2611.31140__holosplat-real-time-token-streaming-for-feed-forward.md) |
| 10 | [2611.34489](https://arxiv.org/abs/2611.34489) | 谁是 Ego？将跨视角相机佩戴者识别与分割扩展到人类之外 | 感知与认知 | 4.20 | A | 把「佩戴者就在相机所在处」这一几何事实变成识别读出：冻结 VGGT-Ω 一次前向取相对位姿，用候选 mask 反投影射线与对极方向的角偏移加相机距离排序，替代外观匹配——FindEgo-1M 1.16M 对 / 12 类佩戴者，最难未见类 71.1 vs 最强 3D 模型 42.1，比 GPT-6 Astra 高 3… | [笔记](../papers/notes/2611.34489__who-is-ego-scaling-cross-view-camera-wearer-identifi.md) |

> backfill 批次 31 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

### 1. MoGe-4D：高效、灵活、统一的稠密运动与几何（2611.32198，4.57，S）

- **一句话结论**：把 4D 预测收敛成「一次 query 返回 allo/ego 成对点图」这一接口：几何、运动、相机位姿由同一组稠密坐标给出，位姿退化为闭式刚体对齐且不依赖参考帧——3D 跟踪全点 RelEPE 相机系 0.084 vs V-DPM 0.160（−47.5%）、世界系 0.077 vs 0.138，多视图重建全局点 AUC@25 79.26% vs 同数据同初始化训练的 π3 73.41%，Oxford-Spires 500 帧单次前向零样本仍比基线快 1.7–4.3×。

**行动建议**（摘自原子笔记）：

- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。
- 有公开代码/项目页，可先跑通再评估迁移成本。
- 本批门③ margin +0.138、`blockbuster=true`，按口径授 S（≥4.20 且重磅日），可作对外引用重点。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2611.32198__moge-4d-efficient-flexible-and-unified-dense-motion-.md)

### 2. 值得记住的网格：交互式视频世界中的持久外观（2611.32445，4.40，S）

- **一句话结论**：把 coarse mesh 当地址而不是画布：在物体自身坐标系按表面积分 cell 存渲染器自己的 K/V，使外观随物体移动与关节运动一起走、跨 agent 共享同一地址——动态场景 object permanence 91.5 vs 最强基线 34.7（HSSD）、94.1 vs 43.4（MutableWorlds），跨 agent 一致性 79.99 vs 42.60，720p 41.1 FPS 且 8,001 帧 rollout 峰值显存 <45 GiB。

**行动建议**（摘自原子笔记）：

- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。
- 未提供代码，复现需按正文细节自行实现。
- 本批门③ margin +0.138、`blockbuster=true`，按口径授 S（≥4.20 且重磅日），可作对外引用重点。

- **赛道**：生成与世界模型 ｜ 证据：FULL ｜ [笔记](../papers/notes/2611.32445__a-mesh-to-remember-persistent-appearance-for-interac.md)

### 3. AirLeg：鲁棒精确的自监督视觉—惯性—腿式 SLAM 系统（2611.32523，4.38，S）

- **一句话结论**：把 imperative learning 用于「仿真预训练本体感知模型 → 真机」的跨模态自适应：腿式里程计精化视觉地图，精化后的地图再以重投影而非位姿回归监督网络，并用稀疏伴随避免展开 BA——GrandTour 17 条序列常规 ATE 0.15 m / 困难 0.23 m，是唯一全部 17 条都 <0.4 m 的方法；Unitree Go2 上漂移 0.59% vs 最佳对手 OKVIS2 1.55%。

**行动建议**（摘自原子笔记）：

- 纳入重点精读：方法与实验节可直接支撑选题与技术选型。
- 有公开代码/项目页，可先跑通再评估迁移成本。
- 本批门③ margin +0.138、`blockbuster=true`，按口径授 S（≥4.20 且重磅日），可作对外引用重点。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2611.32523__airleg-a-robust-and-accurate-self-supervised-visual-.md)

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 空间感知与建图定位 | 64 | 25.6% | 3.698 | 4.57 | 2 | 40 | 20 | 2 |
| 三维表征与渲染 | 40 | 16.0% | 3.597 | 4.22 | 0 | 22 | 16 | 2 |
| 化身与人体 | 38 | 15.2% | 3.652 | 4.27 | 0 | 25 | 11 | 2 |
| 生成与世界模型 | 34 | 13.6% | 3.755 | 4.43 | 1 | 24 | 8 | 1 |
| 感知与认知 | 26 | 10.4% | 3.591 | 4.20 | 0 | 15 | 9 | 2 |
| 器件触觉与系统 | 19 | 7.6% | 3.548 | 4.27 | 0 | 9 | 8 | 2 |
| 评测与数据 | 16 | 6.4% | 3.597 | 4.07 | 0 | 10 | 6 | 0 |
| 人机交互与界面 | 13 | 5.2% | 3.135 | 3.57 | 0 | 0 | 10 | 3 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-11-23 | `2026-11-23` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-23.md) · [7维表](../papers/daily/2026-11-23/7dim-table.md) · [运行日志](../papers/daily/2026-11-23/run_log.md) |
| 2026-11-24 | `2026-11-24` | 主批 | 41 | 3.687 | 4.27 | A24/B17 | [日报告](./XR-Daily-Report-2026-11-24.md) · [MOC](../papers/MOC/MOC-2026-11-24.md) · [7维表](../papers/daily/2026-11-24/7dim-table.md) · [运行日志](../papers/daily/2026-11-24/run_log.md) |
| 2026-11-24 | `backfill-1124` | backfill | 9 | 3.814 | 4.16 | A7/B2 | [backfill 报告](./XR-Backfill-Report-backfill-1124.md) · [MOC](../papers/MOC/MOC-backfill-1124.md) · [7维表](../papers/daily/backfill-1124/7dim-table.md) |
| 2026-11-25 | `2026-11-25` | 主批 | 68 | 3.633 | 4.21 | A44/B22/C2 | [日报告](./XR-Daily-Report-2026-11-25.md) · [MOC](../papers/MOC/MOC-2026-11-25.md) · [7维表](../papers/daily/2026-11-25/7dim-table.md) · [运行日志](../papers/daily/2026-11-25/run_log.md) |
| 2026-11-25 | `backfill-1125` | backfill | 6 | 3.480 | 3.77 | A2/B4 | [backfill 报告](./XR-Backfill-Report-backfill-1125.md) · [MOC](../papers/MOC/MOC-backfill-1125.md) · [7维表](../papers/daily/backfill-1125/7dim-table.md) |
| 2026-11-26 | `2026-11-26` | 主批 | 55 | 3.477 | 4.57 | S3/A18/B28/C6 | [日报告](./XR-Daily-Report-2026-11-26.md) · [MOC](../papers/MOC/MOC-2026-11-26.md) · [7维表](../papers/daily/2026-11-26/7dim-table.md) · [运行日志](../papers/daily/2026-11-26/run_log.md) |
| 2026-11-26 | `backfill-1126` | backfill | 8 | 3.598 | 3.85 | A6/B1/C1 | [backfill 报告](./XR-Backfill-Report-backfill-1126.md) · [MOC](../papers/MOC/MOC-backfill-1126.md) · [7维表](../papers/daily/backfill-1126/7dim-table.md) |
| 2026-11-27 | `2026-11-27` | 主批 | 55 | 3.655 | 4.35 | A37/B13/C5 | [日报告](./XR-Daily-Report-2026-11-27.md) · [MOC](../papers/MOC/MOC-2026-11-27.md) · [7维表](../papers/daily/2026-11-27/7dim-table.md) · [运行日志](../papers/daily/2026-11-27/run_log.md) |
| 2026-11-27 | `backfill-1127` | backfill | 8 | 3.942 | 4.43 | A7/B1 | [backfill 报告](./XR-Backfill-Report-backfill-1127.md) · [MOC](../papers/MOC/MOC-backfill-1127.md) · [7维表](../papers/daily/backfill-1127/7dim-table.md) |
| 2026-11-28 | `2026-11-28` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-28.md) · [7维表](../papers/daily/2026-11-28/7dim-table.md) · [运行日志](../papers/daily/2026-11-28/run_log.md) |
| 2026-11-29 | `2026-11-29` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-11-29.md) · [7维表](../papers/daily/2026-11-29/7dim-table.md) · [运行日志](../papers/daily/2026-11-29/run_log.md) |

## 六、backfill 单列（31 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2611.31822](https://arxiv.org/abs/2611.31822) | G0.7：用长上下文扩展快速世界动作模型 | 生成与世界模型 | 4.43 | A | `backfill-1127` | [笔记](../papers/notes/2611.31822__g0-7-scaling-up-a-fast-world-action-model-with-long-.md) |
| 2 | [2602.00671](https://arxiv.org/abs/2602.00671) | HPC：面向流式动态高斯泼溅压缩的层次化点式隐表示 | 三维表征与渲染 | 4.22 | A | `backfill-1127` | [笔记](../papers/notes/2602.00671__hpc-hierarchical-point-based-latent-representation-f.md) |
| 3 | [2611.21057](https://arxiv.org/abs/2611.21057) | WiTac：面向富接触操作的腕部信息触觉表示 | 器件触觉与系统 | 4.16 | A | `backfill-1124` | [笔记](../papers/notes/2611.21057__witac-wrist-informed-tactile-representations-for-con.md) |
| 4 | [2605.16582](https://arxiv.org/abs/2605.16582) | ArtMesh：带运动一致动力学的部件感知铰接网格场 | 空间感知与建图定位 | 4.15 | A | `backfill-1127` | [笔记](../papers/notes/2605.16582__artmesh-part-aware-articulated-mesh-fields-with-moti.md) |
| 5 | [2606.11390](https://arxiv.org/abs/2606.11390) | 基于多 GPU PyTorch 后端的大规模高斯泼溅 | 器件触觉与系统 | 4.00 | A | `backfill-1127` | [笔记](../papers/notes/2606.11390__large-scale-gaussian-splatting-with-a-multi-gpu-pyto.md) |
| 6 | [2609.08848](https://arxiv.org/abs/2609.08848) | FIRE3D：一分钟内完成的前馈交互式三维场景重建 | 空间感知与建图定位 | 3.93 | A | `backfill-1124` | [笔记](../papers/notes/2609.08848__fire3d-feed-forward-interactive-3d-scene-reconstruct.md) |
| 7 | [2607.02921](https://arxiv.org/abs/2607.02921) | R3D：面向第一视角可穿戴设备的定量三维空间推理 | 评测与数据 | 3.92 | A | `backfill-1124` | [笔记](../papers/notes/2607.02921__r3d-quantitative-3d-spatial-reasoning-for-egocentric.md) |
| 8 | [2605.19889](https://arxiv.org/abs/2605.19889) | GLUT：用于连续色彩变换的三维高斯查找表 | 三维表征与渲染 | 3.87 | A | `backfill-1124` | [笔记](../papers/notes/2605.19889__glut-3d-gaussian-lookup-table-for-continuous-color-t.md) |
| 9 | [2601.22046](https://arxiv.org/abs/2601.22046) | PLANING：松耦合三角-高斯流式三维重建框架 | 空间感知与建图定位 | 3.85 | A | `backfill-1126` | [笔记](../papers/notes/2601.22046__planing-a-loosely-coupled-triangle-gaussian-framewor.md) |
| 10 | [2605.05876](https://arxiv.org/abs/2605.05876) | 3DSS：用于逆渲染的三维表面泼溅 | 三维表征与渲染 | 3.85 | A | `backfill-1127` | [笔记](../papers/notes/2605.05876__3dss-3d-surface-splatting-for-inverse-rendering.md) |
| 11 | [2610.11810](https://arxiv.org/abs/2610.11810) | 面向多视图空间理解的 Seek-and-View 推理 | 感知与认知 | 3.85 | A | `backfill-1126` | [笔记](../papers/notes/2610.11810__seek-and-view-reasoning-for-multi-view-spatial-under.md) |
| 12 | [2605.19257](https://arxiv.org/abs/2605.19257) | PRISM-SLAM：面向尺度感知度量 SLAM 的概率光线锚定推理 | 空间感知与建图定位 | 3.78 | A | `backfill-1124` | [笔记](../papers/notes/2605.19257__prism-slam-probabilistic-ray-grounded-inference-for-.md) |
| 13 | [2609.31248](https://arxiv.org/abs/2609.31248) | TailorGS：为三维高斯泼溅量身定制的密度控制 | 三维表征与渲染 | 3.78 | A | `backfill-1124` | [笔记](../papers/notes/2609.31248__tailorgs-made-to-measure-density-control-for-3d-gaus.md) |
| 14 | [2608.04701](https://arxiv.org/abs/2608.04701) | UniView：基于视频扩散模型的大基线视角合成 | 三维表征与渲染 | 3.77 | A | `backfill-1125` | [笔记](../papers/notes/2608.04701__uniworld-view-large-baseline-view-synthesis-via-vide.md) |
| 15 | [2609.16610](https://arxiv.org/abs/2609.16610) | EgoPathBench：评估视觉语言模型的零样本第一人称 waypoint 决策 | 评测与数据 | 3.77 | A | `backfill-1126` | [笔记](../papers/notes/2609.16610__egopathbench-evaluating-zero-shot-egocentric-waypoin.md) |
| 16 | [2611.25417](https://arxiv.org/abs/2611.25417) | MIR-Depth：透明物体单视角 RGB-D 深度补全的多区间精化 | 空间感知与建图定位 | 3.73 | A | `backfill-1124` | [笔记](../papers/notes/2611.25417__mir-depth-multi-range-refinement-for-single-view-rgb.md) |
| 17 | [2605.12074](https://arxiv.org/abs/2605.12074) | BARISTA：面向组合式视觉理解的多任务第一人称基准 | 评测与数据 | 3.72 | A | `backfill-1126` | [笔记](../papers/notes/2605.12074__barista-a-multi-task-egocentric-benchmark-for-compos.md) |
| 18 | [2611.26380](https://arxiv.org/abs/2611.26380) | EgoCaptioner：面向全面细粒度第一视角视频描述 | 感知与认知 | 3.72 | A | `backfill-1127` | [笔记](../papers/notes/2611.26380__egocaptioner-towards-comprehensive-and-fine-grained-.md) |
| 19 | [2508.17255](https://arxiv.org/abs/2508.17255) | SEER-VAR：面向车载增强现实的语义第一人称环境推理器 | 感知与认知 | 3.70 | A | `backfill-1126` | [笔记](../papers/notes/2508.17255__seer-var-semantic-egocentric-environment-reasoner-fo.md) |
| 20 | [2608.28386](https://arxiv.org/abs/2608.28386) | GraspHOI：单张野外图像的手指级抓握全身三维人物-物体重建 | 化身与人体 | 3.70 | A | `backfill-1125` | [笔记](../papers/notes/2608.28386__grasphoi-full-body-3d-human-object-reconstruction-wi.md) |
| 21 | [2512.12898](https://arxiv.org/abs/2512.12898) | 基于查询卷积神经网络的高保真 Gaussian Splatting | 三维表征与渲染 | 3.62 | A | `backfill-1126` | [笔记](../papers/notes/2512.12898__towards-high-fidelity-gaussian-splatting-with-querie.md) |
| 22 | [2608.29269](https://arxiv.org/abs/2608.29269) | LightFuse：多扫描融合与二维高斯光线追踪的可重打光交互式场景重建 | 三维表征与渲染 | 3.62 | A | `backfill-1127` | [笔记](../papers/notes/2608.29269__lightfuse-relightable-interactive-gaussian-scene-rec.md) |
| 23 | [2601.13574](https://arxiv.org/abs/2601.13574) | 用于实时三维形状重建的高可变形本体感知膜 | 器件触觉与系统 | 3.58 | B | `backfill-1124` | [笔记](../papers/notes/2601.13574__highly-deformable-proprioceptive-membrane-for-real-t.md) |
| 24 | [2606.16202](https://arxiv.org/abs/2606.16202) | EgoPhys：从第一视角视频构建可形变物体的物理信息数字孪生 | 生成与世界模型 | 3.58 | B | `backfill-1124` | [笔记](../papers/notes/2606.16202__egophys-physics-informed-digital-twins-for-deformabl.md) |
| 25 | [2509.16476](https://arxiv.org/abs/2509.16476) | GazeVLM：以注视引导中央凹式推理的高效视觉语言模型 | 人机交互与界面 | 3.55 | B | `backfill-1127` | [笔记](../papers/notes/2509.16476__gazevlm-gaze-guided-foveated-inference-for-efficient.md) |
| 26 | [2605.20044](https://arxiv.org/abs/2605.20044) | OP2GS：面向三维实例分割的双不透明度无特征 Gaussian Splatting | 三维表征与渲染 | 3.50 | B | `backfill-1126` | [笔记](../papers/notes/2605.20044__op2gs-feature-free-gaussian-splatting-with-dual-opac.md) |
| 27 | [2511.20578](https://arxiv.org/abs/2511.20578) | 面向沉浸式人机交互的用户定制无缆电触觉装置 | 器件触觉与系统 | 3.48 | B | `backfill-1125` | [笔记](../papers/notes/2511.20578__a-user-customized-and-untethered-electro-haptic-devi.md) |
| 28 | [2610.41373](https://arxiv.org/abs/2610.41373) | 可查询高斯视角索引：检索、定位与智能体式视角搜索 | 三维表征与渲染 | 3.40 | B | `backfill-1125` | [笔记](../papers/notes/2610.41373__queryable-gaussian-view-index-retrieval-localization.md) |
| 29 | [2607.11627](https://arxiv.org/abs/2607.11627) | IBPA：结合孔洞检测的增量球旋转实时自由曲面网格重建 | 空间感知与建图定位 | 3.30 | B | `backfill-1125` | [笔记](../papers/notes/2607.11627__ibpa-real-time-free-form-manifold-mesh-reconstructio.md) |
| 30 | [2605.00389](https://arxiv.org/abs/2605.00389) | 边玩边学：VR 中超声引导导管置入训练的游戏化反馈 | 人机交互与界面 | 3.23 | B | `backfill-1125` | [笔记](../papers/notes/2605.00389__play-and-learn-gamified-feedback-for-ultrasound-guid.md) |
| 31 | [2604.03667](https://arxiv.org/abs/2604.03667) | 利用注视与 Set-of-Mark 提示提升 VLLM 的第一人称人-物交互预判 | 感知与认知 | 2.77 | C | `backfill-1126` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **11** 个（主批 7 + backfill 4）；解析 XR 条目 **250** 条，周内按 id 去重后 **250** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（250 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
