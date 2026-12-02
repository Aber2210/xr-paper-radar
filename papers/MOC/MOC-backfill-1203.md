# MOC · backfill-1203

> 旧稿 `replace` 再公告 **6 篇**，按诚实口径单独编号，不参与当日重磅日判定、最高记 A；首发 2026-12-02 ~ 2026-12-02。

## 本批论文（按加权降序）

| # | 论文 | 赛道 | 总分 | 等级 | 证据 | 笔记 |
|---|---|---|---|---|---|---|
| 1 | HoloMotion-1.5：100 GPU 小时内用万小时数据训练 0.4B MoE 人形动作跟踪器 | 化身与人体 | 4.30 | A | FULL | [→](../notes/2611.39976__holomotion-1-5-training-a-0-4b-moe-transformer-for-h.md) |
| 2 | 既视迭代：用循环 Transformer 做多视图三维重建 | 重建与SLAM | 4.20 | A | FULL | [→](../notes/2605.30215__d-ej-a-view-looping-transformers-for-multi-view-3d-r.md) |
| 3 | FAST-LIVO-RS：卷帘快门感知的激光-惯性-视觉里程计 | 重建与SLAM | 3.93 | A | FULL | [→](../notes/2611.40722__fast-livo-rs-rolling-shutter-aware-lidar-inertial-vi.md) |
| 4 | 几何高斯：解耦高斯泼溅中的外观与几何 | 神经渲染 | 3.65 | A | FULL | [→](../notes/2606.05124__geometry-gaussians-decoupling-appearance-and-geometr.md) |
| 5 | G-Skin：用生成式视觉先验学习绑定三维高斯 | 化身与人体 | 3.57 | B | FULL | [→](../notes/2608.01726__g-skin-learning-to-bind-3d-gaussians-with-generative.md) |
| 6 | 触觉该在哪个潜空间生成：图像潜变量还保留材质识别能力吗 | 触觉与多模态 | 3.27 | B | FULL | [→](../notes/2611.15834__where-to-generate-touch-do-image-latents-preserve-ma.md) |

## 批次要点

- **HoloMotion-1.5：100 GPU 小时内用万小时数据训练 0.4B MoE 人形动作跟踪器**（2611.39976，4.30 A）：万小时人形跟踪训练压到 83 GPU-hours，成功率 90.36%。
- **既视迭代：用循环 Transformer 做多视图三维重建**（2605.30215，4.20 A）：单块循环 K 次替代堆深度：117 M 参数、IR 80.3%，步数可调。
- **FAST-LIVO-RS：卷帘快门感知的激光-惯性-视觉里程计**（2611.40722，3.93 A）：行时间建模进 ESIKF，26 ms/帧，RS 序列漂移降到厘米级。
- **几何高斯：解耦高斯泼溅中的外观与几何**（2606.05124，3.65 A）：几何透明度解耦颜色与表面，TransLab PSNR 39.95。
- **G-Skin：用生成式视觉先验学习绑定三维高斯**（2608.01726，3.57 B）：2D 生成先验监督高斯蒙皮，免 rigging 数据，PSNR 26.58。
- **触觉该在哪个潜空间生成：图像潜变量还保留材质识别能力吗**（2611.15834，3.27 B）：按材质识别保持率选潜空间：SD-VAE 掉 0.3，16× 离散掉 6.5 起。
