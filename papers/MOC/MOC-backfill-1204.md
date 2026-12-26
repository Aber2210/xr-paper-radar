# MOC · backfill-1204

> 旧稿 `replace` 再公告 **6 篇**，按诚实口径单独编号，不参与当日重磅日判定、最高记 A；首发 2026-12-03 ~ 2026-12-03。

## 本批论文（按加权降序）

| # | 论文 | 赛道 | 总分 | 等级 | 证据 | 笔记 |
|---|---|---|---|---|---|---|
| 1 | GARD-GS：几何引导的锚点正则蒸馏——从点云到高斯泼溅 | 神经渲染 | 4.00 | A | FULL | [→](../notes/2608.05704__gard-gs-geometry-guided-anchor-regularized-distillat.md) |
| 2 | GSWAM：面向机器人操作的统一高斯世界动作模型 | 世界模型与仿真 | 4.00 | A | FULL | [→](../notes/2612.01342__gswam-a-unified-gaussian-world-action-model-for-robo.md) |
| 3 | TransmissiveGS：残差引导的解耦高斯泼溅透射场景重建与渲染 | 神经渲染 | 3.85 | A | FULL | [→](../notes/2605.10705__transmissivegs-residual-guided-disentangled-gaussian.md) |
| 4 | EgoExo-WM：释放第三人称视频用于第一人称世界模型 | 世界模型与仿真 | 3.85 | A | FULL | [→](../notes/2605.15477__egoexo-wm-unlocking-exo-video-for-ego-world-models.md) |
| 5 | Velox：空间记忆让世界模型更高效 | 世界模型与仿真 | 3.70 | A | FULL | [→](../notes/2610.22311__velox-spatial-memory-makes-world-models-efficient.md) |
| 6 | 几何先验引导的野外神经隐式表面重建 | 重建与SLAM | 3.30 | B | FULL | [→](../notes/2505.07373__geometric-prior-guided-neural-implicit-surface-recon.md) |

## 批次要点

- **GARD-GS：几何引导的锚点正则蒸馏——从点云到高斯泼溅**（2608.05704，4.00 A）：把稠密点云无损转成轻量 3DGS 并在 1% 高斯下保持测量几何，为城市级数字孪生提供了“几何不再重估”的实用路线。
- **GSWAM：面向机器人操作的统一高斯世界动作模型**（2612.01342，4.00 A）：把场景动力学与动作统一到 3D anchor 潜空间后，GSWAM 在仿真与真实操作任务上同时刷新动作成功率与未来场景预测精度。
- **TransmissiveGS：残差引导的解耦高斯泼溅透射场景重建与渲染**（2605.10705，3.85 A）：以双高斯解耦加残差引导，在非平面透射场景上同时拿到大幅领先的透射面几何与更优的逆渲染质量。
- **EgoExo-WM：释放第三人称视频用于第一人称世界模型**（2605.15477，3.85 A）：用 3D 人体运动打通 exo 视频与 ego 世界模型，在多数据集预测与目标导向规划上稳定优于 ego-only 基线。
- **Velox：空间记忆让世界模型更高效**（2610.22311，3.70 A）：用视锥薄板对应做区域级软路由，在不改预训练模型的前提下把长 rollout 的 attention 成本压到近常数，质量与 dense 基本持平。
- **几何先验引导的野外神经隐式表面重建**（2505.07373，3.30 B）：通过抗噪的稀疏点正则与过滤后的法向先验，在 Heritage-Recon 取得最佳平均 F1，是一套稳健但增益有限的增量式改进。
