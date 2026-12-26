# XR 周报总结 · 2026-W43（2026-10-19 ~ 2026-10-25）

> 周期：**2026-10-19（周一）~ 2026-10-25（周日）**（ISO 周 `2026-W43`）｜ 状态：**已归档**（数据截至 2026-10-25）。
> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 11 个批次目录：主批运行日 7 / backfill 4），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。
> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。

## 一、本周概览

- 收录 155 篇（主批 124 / backfill 31）｜主批运行日 7 个（有稿 6 / 0 新稿 1）｜backfill 目录 4 个
- 均分 3.493（主批 3.484）｜中位 3.52｜最高 4.57（记住、重访、修订：长时程 3D 几何的脚手架记…，S）
- S 级 5 篇：2610.19674 4.57（记住、重访、修订：长时程 3D 几…）、2610.23772 4.57（视频扩散化身：将视频扩散模型驯化为…）、2610.18872 4.30（EgoExplorer：原位人类运…）、2610.22778 4.30（N 维泼溅的直接条件参数化（dGS…）、2610.17474 4.27（HoOPOE：全息优化的感知目标函…）
- 覆盖 8 个 L1（三维表征与渲染 34 / 空间感知与建图定位 29 / 感知与认知 21 / 器件触觉与系统 16）｜证据 FULL 149 / PARTIAL 1 / ABSTRACT_ONLY 5
- 环比 2026-W42：篇数 +91（64→155）｜均分 +0.094（3.399→3.493）｜最高 +0.57（4.00→4.57）｜S +5

- 证据：FULL 149 / PARTIAL 1 / ABSTRACT_ONLY 5 / 未标注 0
- 收录来源：未标注 155

## 二、本周 Top10（主批，按加权降序）

| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2610.19674](https://arxiv.org/abs/2610.19674) | 记住、重访、修订：长时程 3D 几何的脚手架记忆（SMoRe） | 空间感知与建图定位 | 4.57 | S | 给前馈/流式几何基础模型（DUSt3R/VGGT/π³ 等）加一层可在线修订的「脚手架记忆」，把 Replica 重建误差从 12.85cm 压到 3.85cm（约 3.3 倍），且对流式模型同样有效。 | [笔记](../papers/notes/2610.19674__smore-scaffold-memory-3d-geometry.md) |
| 2 | [2610.23772](https://arxiv.org/abs/2610.23772) | 视频扩散化身：将视频扩散模型驯化为可控 3D 化身 | 化身与人体 | 4.57 | S | 单张图像→照片级真实、多视角一致的 3D 化身：微调视频扩散模型（VDM）获得对相机视角、面部表情与上半身姿态的精确控制；在 BecomingLit/Multiface/VFHQ 全部指标超越 3DGS 系与扩散系全部 7 个基线；单 GPU 34 小时训练，代码与 checkpoint 承诺开源。 | [笔记](../papers/notes/2610.23772__video-diffusion-avatars.md) |
| 3 | [2610.18872](https://arxiv.org/abs/2610.18872) | EgoExplorer：原位人类运动-操作视觉-动作-触觉观测站（100 小时） | 器件触觉与系统 | 4.30 | S | 用 5 个 inside-out 追踪器 + 头戴相机 + 手套构成无外部相机阵列的可穿戴系统，产出 100 小时「视觉-运动-触觉」对齐的人原位运动-操作数据；全身重建 18.0mm、手部 Tip RMS 9.5mm/成功率 100%、接触 IoU 0.915，大幅超越多视角 RGB 与惯性服方案。 | [笔记](../papers/notes/2610.18872__egoexplorer-vision-motion-touch-observatory.md) |
| 4 | [2610.22778](https://arxiv.org/abs/2610.22778) | N 维泼溅的直接条件参数化（dGS/dBS） | 三维表征与渲染 | 4.30 | S | 用直接条件参数化取代 N 维泼剪（N-DGS/UBS）中每基元的矩阵求逆与回归乘积：Mip-NeRF360 上渲染提速 89% 且 PSNR +0.78dB；五基准两核族全面持平或更优。 | [笔记](../papers/notes/2610.22778__direct-conditional-parameterization-nd-splatting.md) |
| 5 | [2610.17474](https://arxiv.org/abs/2610.17474) | HoOPOE：全息优化的感知目标函数（CGH 散斑隐藏） | 器件触觉与系统 | 4.27 | S | 为计算机生成全息（CGH）提出感知损失 HoOPOE：以人眼时空频率+颜色敏感度加权，把散斑藏进视觉不敏感区；12 人 4362 组成对比较（JOD 度量）显示显著优于 MSE/MSE-LAB/SCCGH 等基准（p<0.05，部分 p<0.001），且给出 240fps 为性价比拐点的帧率-功耗-质量实证。 | [笔记](../papers/notes/2610.17474__hoopoe-holography-perceptual-loss.md) |
| 6 | [2610.30293](https://arxiv.org/abs/2610.30293) | EgoHand：从第一人称视频进行单目 3D 手部重建 | 化身与人体 | 4.22 | A | NVIDIA 以 14M 三源语料统一到 SOMA-Hand 表示 + 相机感知双分支（CLIFF+RayPE），把第一视角单目 3D 手重建推到 zero-shot SOTA（H2O MPJPE 13.12mm，较 HaMeR 降约 32%；HOT3D 18.82 vs 58.00），推理 9ms/帧并以 Open… | [笔记](../papers/notes/2610.30293__EgoHand-从第一人称视频进行单目 3D 手部重建.md) |
| 7 | [2610.26898](https://arxiv.org/abs/2610.26898) | EGGHead：单图高效可泛化高斯头部建模 | 化身与人体 | 4.00 | A | 单图前馈高斯头部建模：GAM 按语义区域分配固定高斯预算，FFHQ 重建 PSNR 29.75 / LPIPS 0.017 超全部基线，免逐主体优化。 | [笔记](../papers/notes/2610.26898__egghead.md) |
| 8 | [2610.26920](https://arxiv.org/abs/2610.26920) | CCT-GS：编解码器兼容的 3D 高斯泼溅学习压缩 | 三维表征与渲染 | 4.00 | A | CCT-GS：SH-AC 属性图经广义变换转为 codec 友好瓶颈图并配 LoRA 场景适配，MPEG GSC CTC BD-rate 降 51.30%。 | [笔记](../papers/notes/2610.26920__cct-gs-codec-compression.md) |
| 9 | [2610.27877](https://arxiv.org/abs/2610.27877) | Gaze2HOI：注视感知的第一视角手-物交互预测意图消歧 | 感知与认知 | 4.00 | A | 注视消歧的第一视角手-物交互预测：TGSM 调制 VLM 推断意图，ACG 几何 grounding，扩散生成手-物 6-DoF 运动，EgoAIM 全面超基线。 | [笔记](../papers/notes/2610.27877__gaze2hoi.md) |
| 10 | [2610.23039](https://arxiv.org/abs/2610.23039) | 稀疏无位姿图像的帧一致前馈 3D 高斯泼溅 | 三维表征与渲染 | 3.93 | A | 冻结 VGGT 位姿 + 冻结 TokenGS 重建的「Naïve 组合」掉点不在位姿精度，而在两个可确定性修复的集成故障（坐标系不一致 + 平移尺度错配）；无训练、无 GT 位姿下达 COLMAP 天花板 0.51dB 以内且同推理速度（22.47 PSNR）。 | [笔记](../papers/notes/2610.23039__frame-consistent-feedforward-3dgs-vggt-tokengs.md) |

> backfill 批次 31 篇不参与主批 Top10，明细见 §六。

## 三、本周亮点（S 级与高价值）

### 1. 记住、重访、修订：长时程 3D 几何的脚手架记忆（SMoRe）（2610.19674，4.57，S）

- **一句话结论**：给前馈/流式几何基础模型（DUSt3R/VGGT/π³ 等）加一层可在线修订的「脚手架记忆」，把 Replica 重建误差从 12.85cm 压到 3.85cm（约 3.3 倍），且对流式模型同样有效。

**行动建议**（摘自原子笔记）：

追踪其开源状态；对做长序列 3DGS/数字孪生的管线，SMoRe 可作为 GFM 输出的即插即用后处理层评估。

- **赛道**：空间感知与建图定位 ｜ 证据：FULL ｜ [笔记](../papers/notes/2610.19674__smore-scaffold-memory-3d-geometry.md)

### 2. 视频扩散化身：将视频扩散模型驯化为可控 3D 化身（2610.23772，4.57，S）

- **一句话结论**：单张图像→照片级真实、多视角一致的 3D 化身：微调视频扩散模型（VDM）获得对相机视角、面部表情与上半身姿态的精确控制；在 BecomingLit/Multiface/VFHQ 全部指标超越 3DGS 系与扩散系全部 7 个基线；单 GPU 34 小时训练，代码与 checkpoint 承诺开源。

**行动建议**（摘自原子笔记）：

社交 XR/遥操作化身团队评估其推理成本；表情空间解耦方法可迁移至任意 VDM 驱动化身。

- **赛道**：化身与人体 ｜ 证据：FULL ｜ [笔记](../papers/notes/2610.23772__video-diffusion-avatars.md)

### 3. EgoExplorer：原位人类运动-操作视觉-动作-触觉观测站（100 小时）（2610.18872，4.30，S）

- **一句话结论**：用 5 个 inside-out 追踪器 + 头戴相机 + 手套构成无外部相机阵列的可穿戴系统，产出 100 小时「视觉-运动-触觉」对齐的人原位运动-操作数据；全身重建 18.0mm、手部 Tip RMS 9.5mm/成功率 100%、接触 IoU 0.915，大幅超越多视角 RGB 与惯性服方案。

**行动建议**（摘自原子笔记）：

人形/灵巧操作团队可直接申请使用；做 sim2real 的可用其接触标签做接触一致性校验。

- **赛道**：器件触觉与系统 ｜ 证据：FULL ｜ [笔记](../papers/notes/2610.18872__egoexplorer-vision-motion-touch-observatory.md)

### 4. N 维泼溅的直接条件参数化（dGS/dBS）（2610.22778，4.30，S）

- **一句话结论**：用直接条件参数化取代 N 维泼剪（N-DGS/UBS）中每基元的矩阵求逆与回归乘积：Mip-NeRF360 上渲染提速 89% 且 PSNR +0.78dB；五基准两核族全面持平或更优。

**行动建议**（摘自原子笔记）：

实时渲染管线（尤其 N 维/动态泼剪）可直接替换切片核；关注与 CodecSplat 的组合（快表示 + 小编码）。

- **赛道**：三维表征与渲染 ｜ 证据：FULL ｜ [笔记](../papers/notes/2610.22778__direct-conditional-parameterization-nd-splatting.md)

### 5. HoOPOE：全息优化的感知目标函数（CGH 散斑隐藏）（2610.17474，4.27，S）

- **一句话结论**：为计算机生成全息（CGH）提出感知损失 HoOPOE：以人眼时空频率+颜色敏感度加权，把散斑藏进视觉不敏感区；12 人 4362 组成对比较（JOD 度量）显示显著优于 MSE/MSE-LAB/SCCGH 等基准（p<0.05，部分 p<0.001），且给出 240fps 为性价比拐点的帧率-功耗-质量实证。

**行动建议**（摘自原子笔记）：

做全息/光场显示评估时优先采用 JOD 口径；帧率实验数据可作为近眼硬件功耗预算参考。

- **赛道**：器件触觉与系统 ｜ 证据：FULL ｜ [笔记](../papers/notes/2610.17474__hoopoe-holography-perceptual-loss.md)

## 四、赛道分布（L1）

| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 三维表征与渲染 | 34 | 21.9% | 3.484 | 4.30 | 1 | 13 | 16 | 4 |
| 空间感知与建图定位 | 29 | 18.7% | 3.541 | 4.57 | 1 | 12 | 14 | 2 |
| 感知与认知 | 21 | 13.5% | 3.395 | 4.00 | 0 | 7 | 11 | 3 |
| 器件触觉与系统 | 16 | 10.3% | 3.603 | 4.30 | 2 | 6 | 8 | 0 |
| 人机交互与界面 | 15 | 9.7% | 3.176 | 3.85 | 0 | 1 | 11 | 3 |
| 化身与人体 | 15 | 9.7% | 3.815 | 4.57 | 1 | 11 | 2 | 1 |
| 生成与世界模型 | 15 | 9.7% | 3.603 | 3.92 | 0 | 8 | 7 | 0 |
| 评测与数据 | 10 | 6.5% | 3.235 | 3.70 | 0 | 2 | 4 | 4 |

## 五、分日批次明细

| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |
|---|---|---|---:|---:|---:|---|---|
| 2026-10-19 | `2026-10-19` | 主批 | 29 | 3.411 | 4.57 | S3/A5/B15/C6 | [日报告](./XR-Daily-Report-2026-10-19.md) · [MOC](../papers/MOC/MOC-2026-10-19.md) · [7维表](../papers/daily/2026-10-19/7dim-table.md) · [运行日志](../papers/daily/2026-10-19/run_log.md) |
| 2026-10-20 | `2026-10-20` | 主批 | 12 | 3.762 | 4.57 | S2/A5/B5 | [日报告](./XR-Daily-Report-2026-10-20.md) · [MOC](../papers/MOC/MOC-2026-10-20.md) · [7维表](../papers/daily/2026-10-20/7dim-table.md) · [运行日志](../papers/daily/2026-10-20/run_log.md) |
| 2026-10-20 | `backfill-1020` | backfill | 8 | 3.765 | 4.00 | A6/B2 | [MOC](../papers/MOC/MOC-backfill-1020.md) · [7维表](../papers/daily/backfill-1020/7dim-table.md) |
| 2026-10-21 | `2026-10-21` | 主批 | 31 | 3.369 | 3.85 | A11/B15/C5 | [日报告](./XR-Daily-Report-2026-10-21.md) · [MOC](../papers/MOC/MOC-2026-10-21.md) · [7维表](../papers/daily/2026-10-21/7dim-table.md) · [运行日志](../papers/daily/2026-10-21/run_log.md) |
| 2026-10-21 | `backfill-1021` | backfill | 10 | 3.459 | 3.85 | A4/B5/C1 | [MOC](../papers/MOC/MOC-backfill-1021.md) · [7维表](../papers/daily/backfill-1021/7dim-table.md) |
| 2026-10-22 | `2026-10-22` | 主批 | 20 | 3.579 | 4.00 | A12/B6/C2 | [日报告](./XR-Daily-Report-2026-10-22.md) · [MOC](../papers/MOC/MOC-2026-10-22.md) · [7维表](../papers/daily/2026-10-22/7dim-table.md) · [运行日志](../papers/daily/2026-10-22/run_log.md) |
| 2026-10-23 | `2026-10-23` | 主批 | 15 | 3.472 | 3.78 | A7/B6/C2 | [日报告](./XR-Daily-Report-2026-10-23.md) · [MOC](../papers/MOC/MOC-2026-10-23.md) · [7维表](../papers/daily/2026-10-23/7dim-table.md) · [运行日志](../papers/daily/2026-10-23/run_log.md) |
| 2026-10-23 | `backfill-1023` | backfill | 9 | 3.280 | 3.65 | A1/B7/C1 | [backfill 报告](./XR-Backfill-Report-1023.md) · [MOC](../papers/MOC/MOC-backfill-1023.md) · [7维表](../papers/daily/backfill-1023/7dim-table.md) · [运行日志](../papers/daily/backfill-1023/run_log.md) |
| 2026-10-24 | `2026-10-24` | 主批 | 17 | 3.524 | 4.22 | A7/B10 | [日报告](./XR-Daily-Report-2026-10-24.md) · [MOC](../papers/MOC/MOC-2026-10-24.md) · [7维表](../papers/daily/2026-10-24/7dim-table.md) · [运行日志](../papers/daily/2026-10-24/run_log.md) |
| 2026-10-24 | `backfill-1024` | backfill | 4 | 3.770 | 4.15 | A2/B2 | [backfill 报告](./XR-Backfill-Report-1024.md) · [MOC](../papers/MOC/MOC-backfill-1024.md) · [7维表](../papers/daily/backfill-1024/7dim-table.md) · [运行日志](../papers/daily/backfill-1024/run_log.md) |
| 2026-10-25 | `2026-10-25` | 主批 | 0 | — | — | — | [日报告](./XR-Daily-Report-2026-10-25.md) · [7维表](../papers/daily/2026-10-25/7dim-table.md) · [运行日志](../papers/daily/2026-10-25/run_log.md) |

## 六、backfill 单列（31 篇）

> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。

| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |
|---|---|---|---|---|---|---|---|
| 1 | [2605.22190](https://arxiv.org/abs/2605.22190) | 4D 无需位姿：从未知位姿多视角视频前馈重建动态高斯 | 三维表征与渲染 | 4.15 | A | `backfill-1024` | [笔记](../papers/notes/2605.22190__4D 无需位姿-从未知位姿多视角视频前馈重建动态高斯.md) |
| 2 | [2609.16684](https://arxiv.org/abs/2609.16684) | MEgoVista：野外第一视角多视角感知的运动估计，输出度量化的 4D 手与头 | 化身与人体 | 4.15 | A | `backfill-1024` | [笔记](../papers/notes/2609.16684__MEgoVista-野外第一视角多视角感知的运动估计-输出度量化的 4D 手与头.md) |
| 3 | [2602.07891](https://arxiv.org/abs/2602.07891) | SAGE：互联网视频弱监督扩展 3D 几何基础模型 | 空间感知与建图定位 | 4.00 | A | `backfill-1020` | [笔记](../papers/notes/2602.07891__sage-gfm-internet-video-scaling.md) |
| 4 | [2602.11693](https://arxiv.org/abs/2602.11693) | OMEGA-Avatar：360° 高斯化身的单图建模（TOG） | 化身与人体 | 4.00 | A | `backfill-1020` | [笔记](../papers/notes/2602.11693__omega-avatar-360-fullhead.md) |
| 5 | [2512.19283](https://arxiv.org/abs/2512.19283) | OmniEgoCap：设备无关的序列级第一视角动作重建 | 感知与认知 | 3.85 | A | `backfill-1021` | [笔记](../papers/notes/2512.19283__omniegocap-egocentric-motion-reconstruction.md) |
| 6 | [2605.25563](https://arxiv.org/abs/2605.25563) | CodecSplat：前馈 3D 高斯泼溅的超紧凑潜编码 | 三维表征与渲染 | 3.85 | A | `backfill-1020` | [笔记](../papers/notes/2605.25563__codecsplat-ff3dgs-latent-coding.md) |
| 7 | [2606.05102](https://arxiv.org/abs/2606.05102) | ZipSplat：更少的高斯、更好的泼溅 | 三维表征与渲染 | 3.85 | A | `backfill-1021` | [笔记](../papers/notes/2606.05102__zipsplat-fewer-gaussians.md) |
| 8 | [2609.03892](https://arxiv.org/abs/2609.03892) | GraFT：基于 3D 场景图的免训练 MLLM 空间推理框架 | 空间感知与建图定位 | 3.85 | A | `backfill-1021` | [笔记](../papers/notes/2609.03892__graft-scene-graph-spatial-reasoning.md) |
| 9 | [2610.21297](https://arxiv.org/abs/2610.21297) | GeoPano：单幅全景图的几何精确 3D 重建 | 空间感知与建图定位 | 3.85 | A | `backfill-1020` | [笔记](../papers/notes/2610.21297__geopano-single-panorama-reconstruction.md) |
| 10 | [2604.00852](https://arxiv.org/abs/2604.00852) | PanoAir：全景视觉惯性 SLAM 与跨时段真实无人机数据集 | 空间感知与建图定位 | 3.80 | A | `backfill-1020` | [笔记](../papers/notes/2604.00852__panoair-panoramic-vi-slam-uav.md) |
| 11 | [2504.20829](https://arxiv.org/abs/2504.20829) | GaussTrap：针对 3DGS 的隐蔽后门攻击 | 三维表征与渲染 | 3.72 | A | `backfill-1021` | [笔记](../papers/notes/2504.20829__gausstrap-3dgs-backdoor-attack.md) |
| 12 | [2604.02107](https://arxiv.org/abs/2604.02107) | HyVGGT-VO：经典 VO 与前馈模型混合的稠密视觉里程计（IEEE LRA） | 空间感知与建图定位 | 3.65 | A | `backfill-1020` | [笔记](../papers/notes/2604.02107__hyvggt-vo-hybrid-dense-vo.md) |
| 13 | [2604.11685](https://arxiv.org/abs/2604.11685) | Unfolding 3DGS：迭代高斯概要实现紧凑渐进渲染 | 三维表征与渲染 | 3.65 | A | `backfill-1023` | [笔记](../papers/notes/2604.11685__unfoldinggs-iterative-synopsis.md) |
| 14 | [2601.14895](https://arxiv.org/abs/2601.14895) | SpatialMem：面向语言 grounding 与问答的度量对齐长时程视频记忆 | 感知与认知 | 3.55 | B | `backfill-1024` | [笔记](../papers/notes/2601.14895__SpatialMem-面向语言 grounding 与问答的度量对齐长时程视频记.md) |
| 15 | [2608.15060](https://arxiv.org/abs/2608.15060) | EgoTac：从第一视角视频预测真实场景触觉信号 | 器件触觉与系统 | 3.52 | B | `backfill-1020` | [笔记](../papers/notes/2608.15060__egotac-tactile-from-egocentric-vision.md) |
| 16 | [2605.17661](https://arxiv.org/abs/2605.17661) | Mono-Hydra++：多任务学习的实时单目场景图构建 | 空间感知与建图定位 | 3.45 | B | `backfill-1021` | [笔记](../papers/notes/2605.17661__mono-hydra-plus-plus-scene-graph.md) |
| 17 | [2606.28637](https://arxiv.org/abs/2606.28637) | PinNet：LiDAR SLAM 回环的关键点感知学习描述子 | 空间感知与建图定位 | 3.45 | B | `backfill-1020` | [笔记](../papers/notes/2606.28637__pinnet-lidar-loop-closure-descriptors.md) |
| 18 | [2511.09397](https://arxiv.org/abs/2511.09397) | OUGS：3DGS 物体感知不确定性的主动视角选择 | 三维表征与渲染 | 3.43 | B | `backfill-1021` | [笔记](../papers/notes/2511.09397__ougs-active-view-selection.md) |
| 19 | [2606.25430](https://arxiv.org/abs/2606.25430) | PRISM：几何翘曲-残差分解的前馈单图 3D 重建 | 三维表征与渲染 | 3.43 | B | `backfill-1021` | [笔记](../papers/notes/2606.25430__prism-feedforward-single-image-3d.md) |
| 20 | [2608.21009](https://arxiv.org/abs/2608.21009) | 手背图像用于 XR 沉浸式年龄保障与儿童安全 | 人机交互与界面 | 3.40 | B | `backfill-1023` | [笔记](../papers/notes/2608.21009__dorsal-hand-age-assurance-xr.md) |
| 21 | [2610.28004](https://arxiv.org/abs/2610.28004) | 可微任务驱动编码孔径相机设计（3DGS 场景表示） | 器件触觉与系统 | 3.35 | B | `backfill-1023` | [笔记](../papers/notes/2610.28004__diff-task-driven-coded-aperture.md) |
| 22 | [2610.28585](https://arxiv.org/abs/2610.28585) | SceneRig：单图生成仿真就绪 3D 场景的智能体系统 | 生成与世界模型 | 3.35 | B | `backfill-1023` | [笔记](../papers/notes/2610.28585__scenerig-agentic-sim-ready.md) |
| 23 | [2604.10809](https://arxiv.org/abs/2604.10809) | WARPED：手腕对齐渲染（第一视角示范→机器人策略） | 生成与世界模型 | 3.30 | B | `backfill-1023` | [笔记](../papers/notes/2604.10809__warped-wrist-aligned-rendering.md) |
| 24 | [2508.15169](https://arxiv.org/abs/2508.15169) | MeSS：城市网格引导、跨视角一致的扩散户外场景生成 | 生成与世界模型 | 3.23 | B | `backfill-1024` | [笔记](../papers/notes/2508.15169__MeSS-城市网格引导-跨视角一致的扩散户外场景生成.md) |
| 25 | [2610.27622](https://arxiv.org/abs/2610.27622) | 单头戴相机标注的无电子 UMI 手套数据采集 | 器件触觉与系统 | 3.23 | B | `backfill-1023` | [笔记](../papers/notes/2610.27622__head-camera-umi-glove.md) |
| 26 | [2610.26918](https://arxiv.org/abs/2610.26918) | GTSM：热状态空间动力学高斯泼溅（4D 热场重建与预测） | 三维表征与渲染 | 3.17 | B | `backfill-1023` | [笔记](../papers/notes/2610.26918__gtsm-thermal-state-space.md) |
| 27 | [2610.28131](https://arxiv.org/abs/2610.28131) | OV-Foam：幂图划分表示下的开放词汇特征提升 | 三维表征与渲染 | 3.12 | B | `backfill-1023` | [笔记](../papers/notes/2610.28131__ov-foam-powerfoam-lifting.md) |
| 28 | [2605.10760](https://arxiv.org/abs/2605.10760) | MAGS-SLAM：单目多智能体高斯泼溅 SLAM | 空间感知与建图定位 | 3.08 | B | `backfill-1021` | [笔记](../papers/notes/2605.10760__mags-slam-multi-agent-gs-slam.md) |
| 29 | [2603.24591](https://arxiv.org/abs/2603.24591) | Vibe Coding XR：用 XR Blocks 与 Gemini 加速 AI+XR 原型开发 | 人机交互与界面 | 3.00 | B | `backfill-1021` | [笔记](../papers/notes/2603.24591__vibe-coding-xr-prototyping.md) |
| 30 | [2607.06464](https://arxiv.org/abs/2607.06464) | Hilti-Trimble-Oxford：360° 视觉惯性基准（户型图先验） | 评测与数据 | 2.95 | C | `backfill-1023` | [笔记](../papers/notes/2607.06464__hilti-trimble-oxford-360-vi-bench.md) |
| 31 | [2606.16881](https://arxiv.org/abs/2606.16881) | SGM-SLAM：场景图匹配的高效分布式 SLAM | 空间感知与建图定位 | 2.93 | C | `backfill-1021` | [笔记](../papers/notes/2606.16881__sgm-slam-scene-graph-matching.md) |

## 七、口径与数据核验

- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **11** 个（主批 7 + backfill 4）；解析 XR 条目 **155** 条，周内按 id 去重后 **155** 篇。
- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（155 篇）。
- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。
- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。
