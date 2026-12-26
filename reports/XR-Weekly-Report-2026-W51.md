# XR 周报总结 · 2026-W51（2026-12-14 ~ 2026-12-20）

> 周期：**2026-12-14（周一）~ 2026-12-20（周日）**（ISO 周 `2026-W51`）｜ 状态：**已归档**（数据截至 2026-12-20）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 11 个批次目录：主批运行日 7 / backfill 4），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 300 篇（主批 277 / backfill 23）｜主批运行日 7 个（有稿 5 / 0 新稿 2）｜backfill 目录 4 个
- 均分 3.681（主批 3.676）｜中位 3.77｜最高 4.70（Narcissus：任意视频与机器人的实到虚仿…，S）
- S 级 10 篇：2612.26114 4.70（Narcissus：任意视频与机器…）、2612.23926 4.65（CROSS 2：具备变化鲁棒重定位…）、2612.26671 4.42（PMM：通过监督跟踪物理化运动流形）、2612.27150 4.42（CAB：对应自适应预算与校准风险的…）、2612.25705 4.35（Coop3rSLAM：前馈重建先验…） 等 10 篇
- 覆盖 8 个 L1（三维表征与渲染 66 / 空间感知与建图定位 61 / 生成与世界模型 58 / 化身与人体 45）｜证据 FULL 295 / PARTIAL 5 / ABSTRACT_ONLY 0
- 环比 2026-W50：篇数 -40（340→300）｜均分 +0.055（3.626→3.681）｜最高 +0.05（4.65→4.70）｜S +1

- 证据：FULL 295 / PARTIAL 5 / ABSTRACT_ONLY 0 / 未标注 0
- 收录来源：KW 123 / RESIDUAL_ADOPT 66 / 未标注 39 / TITLE_EXTRA 29 / replace 23 / KW_COOCC 20

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2612.26114](https://arxiv.org/abs/2612.26114) | Narcissus：任意视频与机器人的实到虚仿真智能体进化 | 生成与世界模型 | 4.70 | S | Narcissus从任意机器人视频构建高保真实时仿真孪生，结合统一可变形体物理与真实反馈校准，使策略在真实硬件完成35/35拼图与五个未见布局134/134目标，而零样本/单样本基线均失败。 | [笔记](../papers/notes/2612.26114__narcissus-real-to-sim-agent-evolution.md) |
| 2 | [2612.23926](https://arxiv.org/abs/2612.23926) | CROSS 2：具备变化鲁棒重定位的多会话建图系统 | 空间感知与建图定位 | 4.65 | S | CROSS 2在CROSS的SE(3)拓扑记忆上微调VGGT-X做跨会话配准并由机载测量恢复尺度、加统计与时序验证，ROVER跨14个月及夜间重定位95至96%，四足真机1.5公里207次试验达96至99.5%。 | [笔记](../papers/notes/2612.23926__cross2-change-robust-reloc.md) |
| 3 | [2612.22573](https://arxiv.org/abs/2612.22573) | 360°-JEPA：潜在预测即全景几何所需 | 三维表征与渲染 | 4.57 | A | 360°-JEPA沿对齐物理光线做潜变量预测以适配未改动视觉编码器到全景，一次过85k全景仅1.5 GPU时，极区语义保持翻倍、DINOv3-L深度精度提升超10点。 | [笔记](../papers/notes/2612.22573__360-jepa-latent-prediction-panorama.md) |
| 4 | [2612.22760](https://arxiv.org/abs/2612.22760) | RelScan：3D扫描的开词汇关系与查询时语义开裂 | 空间感知与建图定位 | 4.50 | A | RelScan 把3D扫描一次摄入为开词汇物体关系数据库：谓词经与背景词表竞争得校准概率、OVQL组合空间/布尔算子、缺失物体由带准入控制的语义开裂生成；Replica严格实例AP 24.7对8.5，单查询0.8ms对8.8s。 | [笔记](../papers/notes/2612.22760__relscan-open-vocab-3d-object-database.md) |
| 5 | [2612.26671](https://arxiv.org/abs/2612.26671) | PMM：通过监督跟踪物理化运动流形 | 化身与人体 | 4.42 | S | PMM首次把运动学生成器与监督跟踪策略在同一循环中联合训练，经可学习动力学解码器把跟踪响应作一阶梯度回传，落倒1.01次/min比生成-再跟踪低约一个量级。 | [笔记](../papers/notes/2612.26671__pmm-physicalizing-motion-manifold.md) |
| 6 | [2612.27150](https://arxiv.org/abs/2612.27150) | CAB：对应自适应预算与校准风险的点云配准 | 空间感知与建图定位 | 4.42 | S | CAB为每对点云自适应分配对应预算并分组校准，2,623对盲测上保持全预算召回而CPU提速1.68×–2.71×（SC2-PCR/TurboReg/MAC），90%置信下失败风险≤1%。 | [笔记](../papers/notes/2612.27150__cab-adaptive-budget-registration.md) |
| 7 | [2612.27309](https://arxiv.org/abs/2612.27309) | LeShell：LeWorldModel高斯壳层上的离线潜在规划器 | 生成与世界模型 | 4.40 | A | LeShell在冻结LeWorldModel的嵌入上做无重训练离线规划，四基准闭环成功率超LeWM+CEM 14.6–38.3个百分点，规划提速49.3倍至7.0 ms。 | [笔记](../papers/notes/2612.27309__leshell-offline-latent-planner.md) |
| 8 | [2612.18148](https://arxiv.org/abs/2612.18148) | PolySplat：负载区间感知的3DGS光栅化器 | 三维表征与渲染 | 4.37 | A | 针对高斯数量与分辨率构成的负载态势，提出 warp 饱和 tile-key 发射、异步共享内存暂存与常驻 kernel 调度；在 76 目标分层基准上相对 FlashGS/gsplat/Flash3DGS/3DGS 几何平均加速 1.42×/2.47×/5.18×/7.87× 且无损画质。 | [笔记](../papers/notes/2612.18148__polysplat-workload-regime-rasterizer.md) |
| 9 | [2612.18403](https://arxiv.org/abs/2612.18403) | WorldMemory：统一回忆与预测的世界动作模型 | 生成与世界模型 | 4.35 | A | 在单个 World DiT 内建原生记忆，用同一组 memory token 同时做历史回忆与未来场景预测，推理时读固定数量 token、不随轨迹长度增长；RMBench 成功率 86.67%、RoboMemArena 82.46%，四个真实任务平均 70.83%，超最强基线 30 个百分点。 | [笔记](../papers/notes/2612.18403__worldmemory-recall-prediction-wam.md) |
| 10 | [2612.28101](https://arxiv.org/abs/2612.28101) | The Bend Is in the Data：LiDAR光束俯仰角误差 | 空间感知与建图定位 | 4.35 | A | 发现六个公开LiDAR数据集光束俯仰角存在0.075–0.24度常量偏差，提出不依赖真值轨迹的重力估计算法，在116/118组方法-序列上减小弯曲、垂直误差减半。 | [笔记](../papers/notes/2612.28101__lidar-beam-elevation-error-gravity.md) |

> backfill 批次 23 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

### 1. Narcissus：任意视频与机器人的实到虚仿真智能体进化（2612.26114，4.70，S）

- **一句话结论**：Narcissus从任意机器人视频构建高保真实时仿真孪生，结合统一可变形体物理与真实反馈校准，使策略在真实硬件完成35/35拼图与五个未见布局134/134目标，而零样本/单样本基线均失败。

**行动建议**（摘自原子笔记）：

高优先级跟进其开源工具链，用于机器人数字孪生与真实反馈校准的工程落地。

- **赛道**：生成与世界模型 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.26114__narcissus-real-to-sim-agent-evolution.md)

### 2. CROSS 2：具备变化鲁棒重定位的多会话建图系统（2612.23926，4.65，S）

- **一句话结论**：CROSS 2在CROSS的SE(3)拓扑记忆上微调VGGT-X做跨会话配准并由机载测量恢复尺度、加统计与时序验证，ROVER跨14个月及夜间重定位95至96%，四足真机1.5公里207次试验达96至99.5%。

**行动建议**（摘自原子笔记）：

长期SLAM部署应把生成式配准加时序统计验证作为重定位升级路径，而不是继续堆局部特征匹配。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.23926__cross2-change-robust-reloc.md)

### 3. PMM：通过监督跟踪物理化运动流形（2612.26671，4.42，S）

- **一句话结论**：PMM首次把运动学生成器与监督跟踪策略在同一循环中联合训练，经可学习动力学解码器把跟踪响应作一阶梯度回传，落倒1.01次/min比生成-再跟踪低约一个量级。

**行动建议**（摘自原子笔记）：

VR化身动作落地时用其「跟踪器即解码器」闭环训练替代生成-再跟踪两阶段管线。

- **赛道**：化身与人体 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.26671__pmm-physicalizing-motion-manifold.md)

### 4. CAB：对应自适应预算与校准风险的点云配准（2612.27150，4.42，S）

- **一句话结论**：CAB为每对点云自适应分配对应预算并分组校准，2,623对盲测上保持全预算召回而CPU提速1.68×–2.71×（SC2-PCR/TurboReg/MAC），90%置信下失败风险≤1%。

**行动建议**（摘自原子笔记）：

现有点云配准系统受兼容性构图耗时限制时，优先接入CAB并按流程重标定风险。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.27150__cab-adaptive-budget-registration.md)

### 5. Coop3rSLAM：前馈重建先验的无基础设施协同 SLAM（2612.25705，4.35，S）

- **一句话结论**：Coop3rSLAM 用视觉基础模型的前馈稠密 3D 先验将局部轨迹优化与跨智能体对齐解耦，取得 5.80 cm ATE RMSE，较去中心化基线提升全局地图精度 32.3%–65.7%，并以低 2.7×–43.2× 数据传输媲美中心化系统。

**行动建议**（摘自原子笔记）：

面向多机协同建图时可优先跟踪其去中心化解耦对齐与选择性共享方案，并确认代码发布与通信开销。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.25705__coop3rslam-infrastructure-less-c-slam.md)

### 6. 测量而非记忆：3D 大模型的尺度等变度量定位（2612.26381，4.34，S）

- **一句话结论**：作者发现开放 3D-LLM 回答度量问题靠记忆而非测量，提出 Caliper 修复掩码并发布 Caliper-3D 数据集，以及尺度等变 Mask Readout 与缩放训练得到的 ARMA，使尺度斜率升至 0.80/0.77，重缩放 ScanNet++ 上领先超 15 个百分点。

**行动建议**（摘自原子笔记）：

涉及 3D-LLM 度量问答时应先检查标注与掩码正确性，可用 Caliper-3D 与尺度干预评测作为标准检验。

- **赛道**：感知与认知 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.26381__arma-scale-equivariant-metric-grounding.md)

### 7. OpenVGL：多视角预训练让视觉几何学习更高效（2612.27228，4.34，S）

- **一句话结论**：OpenVGL 用密集对应预测为唯一目标在百万级视频片段上预训练多视角 Transformer，再用仅 50K 公开 3D 标注序列适配，即匹配或超越百万级标注训练的 SOTA，并提供全开放配方。

**行动建议**（摘自原子笔记）：

若需自研或复现前馈视觉几何模型，可优先基于其多视角预训练加小规模标注适配范式，并先核实代码与权重发布。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.27228__openvgl-multiview-pretraining-geometry.md)

### 8. 工业级视觉里程计：cuVSLAM 的紧耦合编码器融合（2612.25196，4.30，S）

- **一句话结论**：该文把轮式编码器里程计作为紧耦合因子加入 cuVSLAM 位姿求解器与 BA 后端，ADI-AMR 13 段基准平均 APE 由 0.242 m 降至 0.097 m，nuScenes mini 单目由 1.964 m 降至 0.523 m（3.8×），单帧仍低于 2 ms。

**行动建议**（摘自原子笔记）：

面向 AMR/轮式机器人定位时可优先参考其紧耦合因子与滑移门控设计，并先核实 cuVSLAM 接口与数据可得性。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.25196__cuvslam-tightly-coupled-encoder-fusion.md)

### 9. JODY：动态演员图与场景重建的联合优化（2612.24861，4.27，S）

- **一句话结论**：将 3D 轨迹视为潜在演员假设，联合优化演员图与动态高斯场景；较 OmniRe 动态 PSNR 最高 +6.56 dB，IDF1 提升 51.3 点，恢复 42.6% 缺失观测。

**行动建议**（摘自原子笔记）：

若做动态高斯重建与跟踪耦合，优先参考其演员图联合优化与三种轨迹退化设定。

- **赛道**：三维表征与渲染 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.24861__jody-joint-actor-graph.md)

### 10. PanoWorld 2.0：全屋重建与生成的闭环（2612.26339，4.22，S）

- **一句话结论**：PanoWorld 2.0以房间为中心的前馈网络从稀疏全景联合重建3DGS与显式结构，F1@0.5达87.47/53.69/23.56（超基线14.16/18.98/2.98pp），并以3,118套住宅基准闭合生成-重建环路。

**行动建议**（摘自原子笔记）：

做室内/房产XR重建生成时优先参考其房间中心关系注意力与F1协议。

- **赛道**：生成与世界模型 ｜ 证据：FULL ｜ [笔记](../papers/notes/2612.26339__panoworld2-whole-house-loop.md)

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 三维表征与渲染 | 66 | 22.0% | 3.750 | 4.57 | 1 | 47 | 15 | 3 |
| 空间感知与建图定位 | 61 | 20.3% | 3.812 | 4.65 | 5 | 42 | 10 | 4 |
| 生成与世界模型 | 58 | 19.3% | 3.750 | 4.70 | 2 | 40 | 10 | 6 |
| 化身与人体 | 45 | 15.0% | 3.674 | 4.42 | 1 | 28 | 12 | 4 |
| 评测与数据 | 22 | 7.3% | 3.532 | 4.15 | 0 | 15 | 3 | 4 |
| 感知与认知 | 21 | 7.0% | 3.758 | 4.34 | 1 | 15 | 4 | 1 |
| 人机交互与界面 | 17 | 5.7% | 2.928 | 3.95 | 0 | 6 | 1 | 10 |
| 器件触觉与系统 | 10 | 3.3% | 3.496 | 4.00 | 0 | 5 | 3 | 2 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-12-14 | `2026-12-14` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-14.md) · [7维表](../papers/daily/2026-12-14/7dim-table.md) · [运行日志](../papers/daily/2026-12-14/run_log.md) |
| 2026-12-15 | `2026-12-15` | 主批 | 39 | 3.602 | 4.37 | A23/B11/C5 | [日报告](./XR-Daily-Report-2026-12-15.md) · [MOC](../papers/MOC/MOC-2026-12-15.md) · [7维表](../papers/daily/2026-12-15/7dim-table.md) · [运行日志](../papers/daily/2026-12-15/run_log.md) |
| 2026-12-16 | `2026-12-16` | 主批 | 81 | 3.617 | 4.57 | A51/B16/C14 | [日报告](./XR-Daily-Report-2026-12-16.md) · [MOC](../papers/MOC/MOC-2026-12-16.md) · [7维表](../papers/daily/2026-12-16/7dim-table.md) · [运行日志](../papers/daily/2026-12-16/run_log.md) |
| 2026-12-16 | `backfill-1216` | backfill | 9 | 3.850 | 4.00 | A8/B1 | [backfill 报告](./XR-Backfill-Report-1216.md) · [MOC](../papers/MOC/MOC-backfill-1216.md) · [7维表](../papers/daily/backfill-1216/7dim-table.md) · [运行日志](../papers/daily/backfill-1216/run_log.md) |
| 2026-12-17 | `2026-12-17` | 主批 | 50 | 3.624 | 4.65 | S2/A33/B9/C6 | [日报告](./XR-Daily-Report-2026-12-17.md) · [MOC](../papers/MOC/MOC-2026-12-17.md) · [7维表](../papers/daily/2026-12-17/7dim-table.md) · [运行日志](../papers/daily/2026-12-17/run_log.md) |
| 2026-12-17 | `backfill-1217` | backfill | 5 | 3.722 | 3.95 | A5 | [backfill 报告](./XR-Backfill-Report-1217.md) · [MOC](../papers/MOC/MOC-backfill-1217.md) · [7维表](../papers/daily/backfill-1217/7dim-table.md) · [运行日志](../papers/daily/backfill-1217/run_log.md) |
| 2026-12-18 | `2026-12-18` | 主批 | 54 | 3.860 | 4.70 | S8/A38/B6/C2 | [日报告](./XR-Daily-Report-2026-12-18.md) · [MOC](../papers/MOC/MOC-2026-12-18.md) · [7维表](../papers/daily/2026-12-18/7dim-table.md) · [运行日志](../papers/daily/2026-12-18/run_log.md) |
| 2026-12-18 | `backfill-1218` | backfill | 6 | 3.608 | 4.30 | A3/B3 | [backfill 报告](./XR-Backfill-Report-1218.md) · [MOC](../papers/MOC/MOC-backfill-1218.md) · [7维表](../papers/daily/backfill-1218/7dim-table.md) · [运行日志](../papers/daily/backfill-1218/run_log.md) |
| 2026-12-19 | `2026-12-19` | 主批 | 53 | 3.684 | 4.40 | A35/B12/C6 | [日报告](./XR-Daily-Report-2026-12-19.md) · [MOC](../papers/MOC/MOC-2026-12-19.md) · [7维表](../papers/daily/2026-12-19/7dim-table.md) · [运行日志](../papers/daily/2026-12-19/run_log.md) |
| 2026-12-19 | `backfill-1219` | backfill | 3 | 3.633 | 4.35 | A2/C1 | [backfill 报告](./XR-Backfill-Report-1219.md) · [MOC](../papers/MOC/MOC-backfill-1219.md) · [7维表](../papers/daily/backfill-1219/7dim-table.md) · [运行日志](../papers/daily/backfill-1219/run_log.md) |
| 2026-12-20 | `2026-12-20` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-12-20.md) · [7维表](../papers/daily/2026-12-20/7dim-table.md) · [运行日志](../papers/daily/2026-12-20/run_log.md) |

## 六、backfill 单列（23 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2608.15651](https://arxiv.org/abs/2608.15651) | Gaussian-JEPA：3D高斯溅射自监督潜变量预测 | 三维表征与渲染 | 4.35 | A | `backfill-1219` | [笔记](../papers/notes/2608.15651__gaussian-jepa-latent-prediction.md) |
| 2 | [2607.22123](https://arxiv.org/abs/2607.22123) | DB-VIO：门控物理先验的双分支视觉惯性里程计 | 空间感知与建图定位 | 4.30 | A | `backfill-1218` | [笔记](../papers/notes/2607.22123__db-vio-dual-branch-physical-priors.md) |
| 3 | [2609.04860](https://arxiv.org/abs/2609.04860) | Domain3D-CIL：异质3D类增量学习基准与PolyMem | 评测与数据 | 4.08 | A | `backfill-1219` | [笔记](../papers/notes/2609.04860__domain3d-cil-polymem-heterogeneous.md) |
| 4 | [2410.05044](https://arxiv.org/abs/2410.05044) | PPReg：低重叠场景的先验引导3DGS光度配准 | 空间感知与建图定位 | 4.00 | A | `backfill-1216` | [笔记](../papers/notes/2410.05044__ppreg-low-overlap-3dgs-registration.md) |
| 5 | [2512.22819](https://arxiv.org/abs/2512.22819) | DA360：面向野外的360°尺度不变全景深度估计 | 空间感知与建图定位 | 4.00 | A | `backfill-1216` | [笔记](../papers/notes/2512.22819__da360-panoramic-depth-scale-invariant.md) |
| 6 | [2606.00307](https://arxiv.org/abs/2606.00307) | ScaRF-SLAM：前馈模型与经典视觉SLAM的尺度一致重建 | 空间感知与建图定位 | 4.00 | A | `backfill-1216` | [笔记](../papers/notes/2606.00307__scarf-slam-scale-consistent-mapping.md) |
| 7 | [2508.04078](https://arxiv.org/abs/2508.04078) | RLGS：基于强化学习的 3DGS 自适应超参数调优框架 | 三维表征与渲染 | 3.95 | A | `backfill-1217` | [笔记](../papers/notes/2508.04078__rlgs-rl-hparam-3dgs.md) |
| 8 | [2603.14686](https://arxiv.org/abs/2603.14686) | MVHOI：多视角条件桥接复杂人-物交互视频重演 | 化身与人体 | 3.85 | A | `backfill-1216` | [笔记](../papers/notes/2603.14686__mvhoi-3d-prior-hoi-reenactment.md) |
| 9 | [2607.11500](https://arxiv.org/abs/2607.11500) | HyperGS：快速可泛化的高斯视频表示 | 三维表征与渲染 | 3.85 | A | `backfill-1216` | [笔记](../papers/notes/2607.11500__hypergs-feedforward-gaussian-video.md) |
| 10 | [2608.01492](https://arxiv.org/abs/2608.01492) | GaussianSelector：稀疏视角下3DGS轻量人引导物体选择 | 三维表征与渲染 | 3.85 | A | `backfill-1216` | [笔记](../papers/notes/2608.01492__gaussiansselector-sparse-3dgs-selection.md) |
| 11 | [2610.32381](https://arxiv.org/abs/2610.32381) | UniWorld：面向视觉世界模型的有状态深度条件流式渲染与同步续接 | 生成与世界模型 | 3.85 | A | `backfill-1216` | [笔记](../papers/notes/2610.32381__uniworld-stateful-streaming-renderer.md) |
| 12 | [2610.38405](https://arxiv.org/abs/2610.38405) | Space Track：多模态智能体在变化3D世界中的感知、更新与行动 | 评测与数据 | 3.85 | A | `backfill-1216` | [笔记](../papers/notes/2610.38405__space-track-agentic-3d-benchmark.md) |
| 13 | [2604.03730](https://arxiv.org/abs/2604.03730) | 操作员该看到什么？XR远程操作可视化模态的用户评估 | 人机交互与界面 | 3.80 | A | `backfill-1217` | [笔记](../papers/notes/2604.03730__what-should-operator-see-xr-teleop.md) |
| 14 | [2508.05899](https://arxiv.org/abs/2508.05899) | HOLODECK 2.0：视觉语言引导的可编辑3D世界生成 | 生成与世界模型 | 3.77 | A | `backfill-1218` | [笔记](../papers/notes/2508.05899__holodeck2-vlm-3d-world-editing.md) |
| 15 | [2507.11797](https://arxiv.org/abs/2507.11797) | MURMR：混合现实中群体行为自动分析的多模态感知流水线 | 人机交互与界面 | 3.70 | A | `backfill-1218` | [笔记](../papers/notes/2507.11797__murmr-mr-group-behavior-sensing.md) |
| 16 | [2512.09617](https://arxiv.org/abs/2512.09617) | FROMAT：面向生成式新视角合成的三流特征路由外观迁移 | 三维表征与渲染 | 3.62 | A | `backfill-1217` | [笔记](../papers/notes/2512.09617__fromat-tri-stream-appearance-routing.md) |
| 17 | [2609.40222](https://arxiv.org/abs/2609.40222) | LOCI：面向流式世界模型的混合空间线性记忆架构 | 生成与世界模型 | 3.62 | A | `backfill-1217` | [笔记](../papers/notes/2609.40222__loci-spatial-linear-memory.md) |
| 18 | [2611.20518](https://arxiv.org/abs/2611.20518) | 均值掩盖了什么：单目度量深度模型在日常场景仍大量失败，且多为尺度错误 | 评测与数据 | 3.62 | A | `backfill-1217` | [笔记](../papers/notes/2611.20518__metric-depth-scale-failures.md) |
| 19 | [2509.18662](https://arxiv.org/abs/2509.18662) | FlexGuard：力量训练安全脚手架的贴身反馈设计空间 | 器件触觉与系统 | 3.47 | B | `backfill-1218` | [笔记](../papers/notes/2509.18662__flexguard-onbody-feedback-strength.md) |
| 20 | [2607.29106](https://arxiv.org/abs/2607.29106) | Forwardrobe：单图服装感知高斯人体化身 | 化身与人体 | 3.40 | B | `backfill-1216` | [笔记](../papers/notes/2607.29106__forwardrobe-garment-gaussian-avatars.md) |
| 21 | [2606.19985](https://arxiv.org/abs/2606.19985) | 视觉语言模型精化的光场遮挡去除 | 三维表征与渲染 | 3.32 | B | `backfill-1218` | [笔记](../papers/notes/2606.19985__light-field-occlusion-removal-vlm.md) |
| 22 | [2604.05156](https://arxiv.org/abs/2604.05156) | 带间歇GNSS观测的地标-惯性SLAM同步观测器设计 | 空间感知与建图定位 | 3.09 | B | `backfill-1218` | [笔记](../papers/notes/2604.05156__li-slam-observer-intermittent-gnss.md) |
| 23 | [2309.05658](https://arxiv.org/abs/2309.05658) | 从采集到显示：体积视频综述 | 评测与数据 | 2.47 | C | `backfill-1219` | — |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **11** 个（主批 7 + backfill 4）；解析 XR 条目 **300** 条，周内按 id 去重后 **300** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（300 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
