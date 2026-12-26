# MOC · backfill-1205

> 旧稿 `replace` 再公告 **6 篇**，按诚实口径单独编号，不参与当日重磅日判定、最高记 A；首发月份（按 arXiv id 前缀）2026-04、2026-06、2026-08、2026-10、2026-11，RSS `published` 全为 2026-12-04（replacement 公告日，非首发日）。

## 本批论文（按加权降序）

| # | 论文 | 赛道 | 总分 | 等级 | 证据 | 笔记 |
|---|---|---|---|---|---|---|
| 1 | Stipple：结合视觉惯性 SLAM 的实时光度 3DGS | 重建与SLAM | 4.15 | A | FULL | [→](../notes/2608.00931__stipple-real-time-photometric-3dgs-with-visual-inert.md) |
| 2 | Mesh BDF：面向 3D 原生网格生成的重心占优场 | 内容生成 | 3.85 | A | FULL | [→](../notes/2606.31777__mesh-bdf-barycentric-dominance-field-for-3d-native-m.md) |
| 3 | SplatFlux：从视频潜变量前馈重建与生成 4D 高斯 | 神经渲染 | 3.85 | A | FULL | [→](../notes/2610.28257__splatflux-feed-forward-4d-gaussian-reconstruction-an.md) |
| 4 | Any3DAvatar：单张人像的快速高保真全头 3D 虚拟人重建 | 化身与人体 | 3.65 | A | FULL | [→](../notes/2604.13856__any3davatar-fast-and-high-quality-full-head-3d-avata.md) |
| 5 | BAT-WAM：在灵巧手世界动作模型中桥接动作与触觉 | 触觉与多模态 | 3.45 | B | FULL | [→](../notes/2611.10967__bat-wam-bridging-action-and-touch-in-world-action-mo.md) |
| 6 | SpatialProbe：诊断视觉语言模型面向细粒度空间推理的内部 3D 表示 | 感知与认知 | 3.35 | B | FULL | [→](../notes/2611.39740__spatialprobe-diagnosing-internal-3d-representations-.md) |

## 批次要点

- **Stipple：结合视觉惯性 SLAM 的实时光度 3DGS**（2608.00931，4.15 A）：把 VI-SLAM 的关键帧、共视与回环耦合进 3DGS 增量优化，并在原始鱼眼上在线标定光度，实时重建较既有实时方法高 7.2 dB，媲美离线参考。
- **Mesh BDF：面向 3D 原生网格生成的重心占优场**（2606.31777，3.85 A）：BDF 用「重心坐标最大值」把离散网格拓扑变成可扩散的连续纹理，绕开 AR 的面数、分辨率与鲁棒性瓶颈，并在同一框架内统一生成原生网格与 PBR 材质。
- **SplatFlux：从视频潜变量前馈重建与生成 4D 高斯**（2610.28257，3.85 A）：SplatFlux 用一个「潜到 4DGS」的共享解码器同时完成动态重建与条件生成，靠显式动态概率与伪标签蒸馏实现无标注的静态-动态解耦。
- **Any3DAvatar：单张人像的快速高保真全头 3D 虚拟人重建**（2604.13856，3.65 A）：少步去噪加训练期外观监督使单图全头重建在 0.64 秒内完成，并在两个公开数据集上全面优于六个近期基线。
- **BAT-WAM：在灵巧手世界动作模型中桥接动作与触觉**（2611.10967，3.45 B）：BAT-WAM 用独立码本加 RGB 条件连续潜桥让关节状态与全手触觉互相监督，在掩码补全、未来触觉预测与七项真机任务上一致超过基线。
- **SpatialProbe：诊断视觉语言模型面向细粒度空间推理的内部 3D 表示**（2611.39740，3.35 B）：SpatialProbe 沿构建-操作-使用链、跨四个表示位置探测 18 个开源 VLM，发现 3D 属性越细越早断裂，且闭环规划失败与之一致。
