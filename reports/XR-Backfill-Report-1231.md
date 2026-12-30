# XR 旧稿补录报告 · backfill-1231

> 批次 `backfill-1231`｜RSS 公告日 **2026-12-30（周三 · 正常工作日公告）**｜拉取日 **2026-12-31（周四 02:30）**｜**12 篇**（旧稿 `replace` 再公告，**非当日新提交**）
> 档位 **A 9 / B 2 / C 1**（S 0，永不记 S），最高 **4.45**（2611.22385 DGV-DLIVO）、次高 **3.90**（2609.38985）、第三 **3.85**；**1 篇达 S 线（≥4.20）但按口径最高记 A 并带 `grade_note`**
> 全文证据 **12 篇 L0/FULL**（100% FULL），无 PARTIAL；按口径**不参与当日重磅日判定、永不记 S、最高记 A**

## 一、这批是什么，为什么单列

`backfill-1231` 收集的是 **2026-12-30 正常工作日公告组 RSS 里以 `replace` 形式「再公告」的旧论文**，不是当天的新投稿。本次 RSS `--no-filter` 全量 **686 条**，其中 `replace` 类 **284 条**；经 `scripts/triage_1231.py` 摘要筛选，未入馆的 XR 议题 `replace` 旧稿命中 **42 篇**（`data/old_replace_1231.json`）；再按「XR 核心议题 + 未入馆 + 与当日主线不重复」筛出 **12 篇**首次入馆（`data/backfill_pool_1231.json`）。

**三条必须写在前面的口径：**

1. **首发日不是公告日。** RSS 的 `published` 字段全为 2026-12-30（replacement 公告日）。真实首发月按 arXiv id 前缀推定：2024-12、2026-04、2026-05、2026-06、2026-08、2026-09、2026-11（本批含 2024-12 首发的 XR 无障碍综述/立场类工作 2412.16321）。
2. **不参与主批门③ 与重磅判定。** 本批 4.45 最高分高于主批榜首 4.20，但 backfill 分数不进主批 `today_max`；即便 ≥4.20 也只记 A。
3. **独立成表、独立报告、独立 MOC。** 与主批 43 篇 id 交集为 0；单独跑 `scan_gate1` 最大 Jaccard **0.357**（pair 2604.09201 ↔ arXiv:2611.25865，watch 0 对）< 0.62 **PASS**。

## 二、7 维总表（12 篇，按总分降序）

| # | arXiv | 论文 | L1 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 首发月 | 证据 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | 2611.22385 | DGV-DLIVO：退化导引的激光雷达-惯性-视觉里程计 | 空间感知与建图定位 | 4 | 4 | 5 | 5 | 5 | 4 | 4 | **4.45** | A | 2026-11 | FULL |
| 2 | 2609.38985 | MeshOctave：基于顶点分裂与重连级联的原生三维网格生成 | 生成与世界模型 | 4 | 5 | 4 | 4 | 3 | 3 | 3 | **3.90** | A | 2026-09 | FULL |
| 3 | 2604.05638 | PanopticQuery：4D场景统一查询时推理 | 感知与认知 | 4 | 4 | 4 | 3 | 5 | 3 | 3 | **3.85** | A | 2026-04 | FULL |
| 4 | 2604.09201 | CT-1：视觉-语言-相机模型向相机可控视频生成迁移空间推理知识 | 生成与世界模型 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A | 2026-04 | FULL |
| 5 | 2606.06891 | Stream3D-VLM：增量几何先验驱动的在线三维空间理解 | 感知与认知 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A | 2026-06 | FULL |
| 6 | 2608.20335 | 4DAnyone：从随手单目视频重建可自由视角4D人体 | 化身与人体 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A | 2026-08 | FULL |
| 7 | 2606.03499 | Poison-3DGS：3D高斯泼溅投毒可检测性的分阶段基准 | 评测与数据 | 4 | 4 | 4 | 4 | 2 | 4 | 4 | **3.70** | A | 2026-06 | FULL |
| 8 | 2605.30940 | SwanSphere：面向全景视频与文本的流式空间音频生成框架 | 器件触觉与系统 | 4 | 3 | 4 | 4 | 4 | 3 | 3 | **3.65** | A | 2026-05 | FULL |
| 9 | 2606.07514 | UniSHARP：通用相机的单目高斯视图合成 | 三维表征与渲染 | 4 | 3 | 4 | 4 | 4 | 3 | 3 | **3.65** | A | 2026-06 | FULL |
| 10 | 2605.07604 | SAM 3D Animal：可提示的野外多动物三维重建 | 空间感知与建图定位 | 3 | 3 | 4 | 4 | 3 | 3 | 3 | **3.30** | B | 2026-05 | FULL |
| 11 | 2608.20626 | PULSE：基于流体逻辑顺序激励的可穿戴气动触觉单元 | 器件触觉与系统 | 3 | 3 | 4 | 3 | 3 | 2 | 3 | **3.07** | B | 2026-08 | FULL |
| 12 | 2412.16321 | XR for All：产业实践者视角下的 XR 无障碍集成障碍与支持需求 | 人机交互与界面 | 4 | 3 | 3 | 3 | 2 | 2 | 3 | **2.97** | C | 2024-12 | FULL |

- 统计：均值 **3.674**；L1 分布 空间感知与建图定位 2 / 生成与世界模型 2 / 感知与认知 2 / 器件触觉与系统 2 / 化身与人体 1 / 评测与数据 1 / 三维表征与渲染 1 / 人机交互与界面 1；原子笔记 **11 篇**（C 级 1 篇仅入馆不出笔记）。

## 三、逐篇简章（有笔记者素材取自 `papers/notes/` 原子笔记；C 级附摘要与评分要点）

### 1. DGV-DLIVO：退化导引的激光雷达-惯性-视觉里程计（arXiv:2611.22385，4.45 A，首发约 2026-11）

- 原子笔记：[2611.22385__dgv-dlivo-tunnel-fusion.md](../papers/notes/2611.22385__dgv-dlivo-tunnel-fusion.md)
- 一句话结论：DGV-DLIVO在6条退化序列纵向RMSE均最低：40m洞道2.047m、80m低光1.395m（较基线降96.3%），CPU耗时32.70ms/帧。
- 方法与亮点：以DLIO为激光惯性底座。退化导引视觉模块将LiDAR退化方向d^W投影为像平面方向w，用方向Scharr响应与结构矩阵投影能量η_j=w^TΩ_j^2Dw筛选高信息patch；跟踪时将patch中心射线与局部LiDAR平面求交得米制锚点P^W，按IMU先验重投影并以粗到细ZNCC匹配。融合阶段把2D残差提升为锚点深度的伪3D残差，构造仅作用于退化方向的秩一信息矩阵Ω_i^3D=α_i d^W(d^W)^T并掩蔽旋转Jacobian列；同时以投影算子Q_L从LiDAR法方程中…
- 代表结果：在全部6条纵向几何退化外场序列F2–F7上纵向RMSE均最低：40m车载泄洪洞F3为2.047m，而DLIO为22.953m；端到端位移比108.6%（-43.45m对参考-40m）。；80m低光手持序列F7上DGV-DLIVO纵向RMSE为1.395m、位移比97.8%，较最佳竞争方法FAST-LIO2的37.523m降低96.3%。；两条100m往返手持序列F5、F6分别将纵向RMSE降低82.8%和88.1%（相对各序列最佳竞争基线）；非退化序列F1上其RMSE为0.230m，略高于R3LIVE最优的0.118m。
- 局限：作者说明外场数据集因设施保密协议和访问限制不公开，外部团队难以直接复现其真实隧道定量表。低对比度图像导致可靠patch匹配稀疏时，退化方向只能依赖IMU预积分维持，漂移随无约束时间间隔增长（F7五次运行标准差达0.301m）。此外方法在非退化的普通走廊F1上并非最优，性能依赖LiDAR局部平面拟合点数、退化方向估计准确性与相机-雷达标定质量，适用面聚焦长通道轴向退化而非任意室内自由环境。
- 可复现性：源码公开于https://github.com/0RayZhang0/DGV-DLIVO，补充视频见https://youtu.be/wk4OWfhpPH8；作者明确声明外场及分析数据因保密与设施访问限制不公开。硬件平台为Livox Mid-360激光雷达（内置IMU）、Basler单目相机及无独显Intel i7-13820H机载电脑，支持10Hz在线运行（均值32.70ms/帧）；对比方法沿用默认参数并共享内外参，场景含4个仿真序列与7个自采真实序列。

### 2. MeshOctave：基于顶点分裂与重连级联的原生三维网格生成（arXiv:2609.38985，3.90 A，首发约 2026-09）

- 原子笔记：[2609.38985__meshoctave-split-rewire-mesh.md](../papers/notes/2609.38985__meshoctave-split-rewire-mesh.md)
- 一句话结论：MeshOctave以并行分裂-重连扩散生成网格，CD-L2为0.0392（LATO.2为0.0406），10尺度约90秒而AR基线约15分钟。
- 方法与亮点：MeshOctave用二分体素网格分辨率替代网格简化定义尺度：粗化为确定性同体素顶点合并并继承连接；逆操作split-and-rewire并行决定父面的八分子顶点实例化（split），并以离散结构token重连局部拓扑（rewire）。每次尺度跃迁只增1 bit精度，父面作为无序集合无需整网序列化，支持变长网格与自适应加密。生成器采用尺度条件masked-uniform离散扩散，混合掩码与均匀噪声token在尺度内迭代去噪、尺度间级联，设AR head处理连接依赖并用Foca…
- 代表结果：几何与法向指标（Table 2，测试含ObjaverseXL/Toys4K的300网格及200个大模型生成网格，每网格采样4,096点）：MeshOctave的CD-L2 0.0392、CD-L1 0.0581、HD 0.0645、|NC| 0.8478全面优于最强流匹配基线LATO.2的0.0406/0.0595/0.0665/0.8333，也优于LATO（0.0430/0.0621/0.0741/0.8273）与MeshRipple（0.0468/0.0691/0.0948/0.8141）。；相对其余基线的几何差距：自回归基线DeepMesh的CD-L2为0.0505（HD 0.0957、|NC| 0.8187），MeshSilk为0.0622，MeshAnythingV2达0.1103；MeshOctave的CD-L2为0.0392，但作者也承认其跨尺度延迟高于单尺度流匹配模型。；推理延迟：每个尺度约8 s（20个扩散步），10个尺度总计约90 s且耗时对面数近似不敏感；ARMesh与VertexRegen生成5k面约需15分钟，论文报告约10×加速（附录指出5k–10k面区间AR基线有效性未验证）。
- 局限：作者明确指出跨尺度仍是顺序生成，延迟高于单尺度flow matching，且粗尺度拓扑错误缺乏回退机制、可能向后传播。几何误差相对最强流基线LATO.2的优势幅度较小（如CD-L2仅从0.0406到0.0392），主要效率对比对象是慢速自回归模型；测试集几何样本量为300+200个，缺少大规模感知用户研究或3D打印/渲染管线兼容性测试。正文仅有项目主页，未明确给出代码开源链接。
- 可复现性：正文摘录未提及代码链接；项目主页为 https://maymhappy.github.io/MeshOctave/ 。网络与训练超参披露充分：小时glass骨干624M参数（宽度1024、16头、FFN宽2816），条件编码器8层宽768（193M参数、1024 latents），输入40,960个点-法向对（从50k表面采样点抽取），数据增强含随机缩放与概率0.5的高斯抖动（σ=0.01）；8×H800 80GB、bf16混合精度与梯度检查点训练7天。数据为Objaverse与Toys4K过滤的350K网格。

### 3. PanopticQuery：4D场景统一查询时推理（arXiv:2604.05638，3.85 A，首发约 2026-04）

- 原子笔记：[2604.05638__panopticquery-4d-query-reasoning.md](../papers/notes/2604.05638__panopticquery-4d-query-reasoning.md)
- 一句话结论：在Panoptic-L4D上，动作mAcc由4D LangSplat的34.72%升至83.66%，空间mAcc由21.26%升至81.19%；单查询优化约20分钟。
- 方法与亮点：冻结预训练4DGS几何外观，查询时渲染V=8路RGB/深度视频。先由Multi-View Semantic Grounder（Qwen3-VL 8B+Samwise）生成各视角2D掩码；再做Multi-View Semantic Consensus，将掩码按深度反投影并跨视角重投影，以>60%重叠初筛可见性，按帧IoU>δ（0.3）、一致帧比例>ϵ（0.5）投票，保留票数>τ（0.3）的可靠掩码。最后4D Grounding Lifting用轻量MLP ϕ_θ(γ(X),γ(…
- 代表结果：Panoptic-L4D（289条合成查询）动作类mAcc/mIoU达83.66%/75.14%，对比4D LangSplat的34.72%/29.00%和LangSplat的18.27%/12.72%。；Panoptic-L4D空间关系mAcc/mIoU为81.19%/72.97%，4D LangSplat为21.26%/15.13%；属性mAcc/mIoU为76.72%/67.11%，4D LangSplat为71.78%/54.30%。；Neu3D外部数据集上动作、空间、交互mAcc分别为91.67%、73.33%、78.57%，高于4D LangSplat的83.33%、53.33%、57.14%。
- 局限：作者明确指出方法面向短至中期场景推理，长时长序列中的跟踪与记忆仍是难点。每个查询仍需在A800上优化特征场约20分钟，尚非即时的前馈检索，且效果依赖预训练4DGS重建质量、深度精度和外部VLM推理能力。真实集动作与交互子类各只有4条查询，统计代表性有限；V≤6时复杂查询因视角重叠不足明显掉分。
- 可复现性：正文摘录未提及代码链接。实验在单张NVIDIA A800上完成；骨干为预训练4DGS，语义推理用Qwen3-VL（8B），分割用Samwise，默认V=8视角。投票阈值δ=0.3、ϵ=0.5、τ=0.3；特征场优化lr=5×10⁻⁴、2000次迭代。数据集含自建Panoptic-L4D（未给出公开下载链接）、Neu3D与InterDigital Light Field Video Dataset。

### 4. CT-1：视觉-语言-相机模型向相机可控视频生成迁移空间推理知识（arXiv:2604.09201，3.85 A，首发约 2026-04）

- 原子笔记：[2604.09201__ct1-camera-video-control.md](../papers/notes/2604.09201__ct1-camera-video-control.md)
- 一句话结论：CT-1用带WavReg小波正则的DiT生成相机轨迹，CameraBench100成功率81.6%，较最佳提示基线64.9%相对提升25.7%。
- 方法与亮点：CT-1从图像v与文本ℓ学习轨迹分布p_θ(K|v,ℓ)。视觉-语言模块编码图文后，可学习标记<CAM>与扩散步嵌入相加为条件token c=e_s+e_cam，送入相机DiT去噪。训练在L_diff外加入WavReg小波正则：对预测轨迹做Haar多级小波分解，分离低频a_L与高频d_l并分尺度加权，总目标L_diff+β·L_wav（最优β=0.1），抑制抖动又保留运动趋势。推理时与视频生成器解耦，轨迹注入CameraNoise（Wan2.1）或CameraCtrl、Mot…
- 代表结果：CameraBench100平均成功率（两名专家一致判定）：CT-1为81.6%，高于Wan2.2 w/ PE的64.9%（相对+25.7%）、Wan2.2 w/o PE的62.1%（+31.4%）、LTX-Video w/ PE的45.5%与MotionCtrl/CameraCtrl轨迹输入路线的20.2%–30.1%。；CameraBench100分项成功率：Dolly-in 88.0、Pan Left/Right 86.1、Truck Left/Right 71.4、Tilt Down/Up 75.0、Regular Speed 87.6、Complex Motion 81.5，均高于Table 1中最佳对比项（如Wan2.2 w/ PE对应68.0/63.9/50.0/62.5/76.4/68.5）。；VBench画质与运动指标：CT-1的Aesthetic Quality 0.585、Imaging Quality 0.709、Motion Smoothness 0.990优于Wan2.1的0.565/0.685/0.977；但Dynamic Degree为0.830，低于LTX-Video的0.981。
- 局限：主定量基准CameraBench100仅100个样本，成功率依赖两名领域专家主观一致判定，存在规模与评估者偏差；论文承认动态/出分布提示下基础视频骨干对镜头语义本身不够敏感。VBench的Dynamic Degree（0.830）低于部分基线，说明轨迹可控并不自动带来更高动态幅度。正文仅给出项目主页而未提供公开代码仓库链接，CT-200K的公开下载政策在摘录中也未明确。
- 可复现性：正文摘录未提及代码链接；项目主页为 https://gulucaptain.github.io/Camera-Transformer-1/ （已注明被ACM MM 2026接收）。训练使用32张NVIDIA GPU（具体型号未注明），输入分辨率224×224，DiT端到端训练学习率1×10^-5、batch size 512；视频生成推理在单张NVIDIA GPU上运行。下游训练基座为CameraNoise/Wan2.1，评测含CameraBench100及RealEstate10K、MultiCamVideo、DrivingDoJo定性结果。

### 5. Stream3D-VLM：增量几何先验驱动的在线三维空间理解（arXiv:2606.06891，3.85 A，首发约 2026-06）

- 原子笔记：[2606.06891__stream3d-vlm-online-geometry.md](../papers/notes/2606.06891__stream3d-vlm-online-geometry.md)
- 一句话结论：Stream3D-VLM-8B在1FPS在线均分58.8（微调Qwen基线47.8），时机准确率86.7%、延迟0.39s，VSI-Bench达65.9%。
- 方法与亮点：以Qwen2.5-VL为骨干，将流式控制建模为next-token预测：新增<SEP>（继续摄入）与<END>（触发回答）token，总损失L=λL_stream+L_LM（最优λ=2.0）。冻结StreamVGGT-1B增量输出相机与几何token，VSFI用MLP投影后以2D视觉token为query、3D几何token为key/value做cross-attention并加残差。即插即用GAVC将patch按深度与位姿反投影为体素、加位置编码后做空间K-Means聚类，…
- 代表结果：在1 FPS流式Stream3D-Bench上，Stream3D-VLM-8B平均准确率58.8，高于Qwen2.5-VL-7B(FT)的47.8、VideoLLM-online-8B(FT)的34.6与GPT-5的35.0；4B版平均准确率亦达54.6。；同基准下8B版Answer-Timing Acc.为86.7%（Qwen2.5-VL-7B(FT)为73.1%），TTFT为62ms、端到端延迟0.39s（基线分别为106ms、0.53s），显存占用36.6G（4B版为20.7G、延迟0.24s）。；离线VSI-Bench上8B版平均准确率65.9%，超过空间推理模型VLM-3R-8B的60.9%和Gemini-2.5 Pro的51.5%；4B版达55.2%。
- 局限：正文未设专门局限性章节，但方法严重依赖冻结StreamVGGT-1B在线估计的深度和相机位姿，深度漂移或低纹理遮挡误差会直接传入VSFI与GAVC体素坐标。评测与训练场景以室内数据集（ScanNet、ScanNet++、ARKitScenes、S3DIS等）为主，默认流式输入仅1 FPS，快速头部转动或室外高速运动下的时机决策泛化未充分验证。8B版仍需36.6G显存，距离轻量级AR眼镜端侧部署较远；自建Stream3D-1M和Stream3D-Bench依赖规则模板与VLM生成校验，可能带有模板分布偏差。
- 可复现性：正文摘录未提及代码链接；给出项目主页https://stream3d-vlm.github.io/。骨干为Qwen2.5-VL-3B/7B系列与StreamVGGT-1B，训练采用AdamW（weight decay=0.03）、混合数据1个epoch，冻结MLLM视觉编码器与空间编码器，训练VSFI和LLM；推理默认1 FPS并使用KV cache。数据包括自建Stream3D-1M、VSI-590K及评测集Stream3D-Bench（ScanNet 4,525、ScanNet++ 4,082、ARKitScenes 1,430条样本）、VSI-Bench、ScanQA、ScanRefer、Scan2Cap。正文未明确给出训练用GPU型号与训练时长。

### 6. 4DAnyone：从随手单目视频重建可自由视角4D人体（arXiv:2608.20335，3.85 A，首发约 2026-08）

- 原子笔记：[2608.20335__4danyone-monocular-4d-avatar.md](../papers/notes/2608.20335__4danyone-monocular-4d-avatar.md)
- 一句话结论：4DAnyone用定长参考打包与目标组轮换生成多视角一致视频，DNA-Rendering上4DGS重建PSNR达24.15（基线最高20.55）。
- 方法与亮点：4DAnyone先用GVHMR恢复3D骨骼并做深度缓冲渲染，经3D-aware skeleton encoder注入几何条件以消除2D姿态歧义。针对单次DiT装不下数十视角的问题，Reference Context Packing（RCP）用混合分辨率patchify（(1,4,4)与(1,8,8)卷积，token降至1/4与1/16）将参考视图压为定长上下文，复杂度保持O(1)；Target Context Routing（TCR）在高噪声去噪步轮换目标分组传递跨组结构，低…
- 代表结果：生成视频跨视角一致性（DNA-Rendering）：PSNR 24.33、SSIM 0.862、LPIPS 0.163，优于微调基线ReCamMaster†的21.47/0.806/0.210与MV-Performer的21.25/0.799/0.222。；生成视频跨视角一致性（DyMVHumans）：PSNR 24.48、LPIPS 0.109，优于ReCamMaster†的21.94/0.142与MV-Performer的19.98/0.182。；下游4DGS重建（DNA-Rendering）：PSNR 24.15、SSIM 0.863、LPIPS 0.159，对比ReCamMaster†的20.55/0.807/0.214、MV-Performer的20.38/0.826/0.191。
- 局限：作者在附录中展示两类失败：远离身体的宽松飘动衣物缺乏骨骼约束而跨视角不一致，以及HMR误判罕见姿态（如足尖站立被判为平足）会被所有视角忠实继承。整条流程串行预处理、多卡视频生成与FreeTimeGS优化合计约35分钟，距离交互式实时建模较远。定量评测仅在DNA-Rendering的10段序列与DyMVHumans的3段序列等有限测试片段上进行，且自建MVGameHuman未给出公开下载链接。
- 可复现性：正文多次提及code repository与project page，但抓取文本中未见具体代码URL链接。数据集：DNA-Rendering（51k视频）、DyMVHumans（60相机阵列评测）、SynCamVideo（34k）、TedTalk（42k）、Pexels（20k）及自建MVGameHuman（38k，未说明公开发布）。硬件与超参：单张RTX 4090做预处理（GVHMR）与4DGS优化（Adam lr 1.6×10⁻⁴、50k迭代、16相机×121帧），多视角生成在4×H20-3E上约3.1 min（Turbo 4步去噪），支持16/32/48相机分层多GPU推理。

### 7. Poison-3DGS：3D高斯泼溅投毒可检测性的分阶段基准（arXiv:2606.03499，3.70 A，首发约 2026-06）

- 原子笔记：[2606.03499__poison-3dgs-stage-detection.md](../papers/notes/2606.03499__poison-3dgs-stage-detection.md)
- 一句话结论：Poison-3DGS含100场景与1253个变体；StealthAttack几何阶段AUROC达0.878，GuardSplat最高仅0.483。
- 方法与亮点：基准按3DGS流水线产物定义四阶段：S1多视图图像、S2 SfM几何、S3训练动态、S4最终高斯参数。遵循attack-agnostic协议，检测器仅按产物类型分配官方冻结权重，不给攻击标签或投毒样本训练，统一输出场景异常分数。S1对MVSS-Net等逐视图分数max pooling并用SoftPatch+自校准；S2用Sonata等点云检测器；S3统计GradNorm-style与Spectral-style动态；S4用SplatFormer等冻结编码器池化高斯嵌入，以le…
- 代表结果：基准含来自8个数据集的100个干净基础场景（50室内、50室外）及1253个投毒变体：StealthAttack 220、Poison-Splat 264、3D-GSW 254、GuardSplat 263、GaussTrap 252。；StealthAttack在S1 SoftPatch+达0.837 AUROC、S2点云检测器Sonata达0.878 AUROC、S3 GradNorm-style达0.728 AUROC，几何阶段S2信号最强。；Poison-Splat虽在S1注入图像扰动，但S1最佳检测器AUROC仅0.540，S3升至0.579，S4 SplatFormer达0.707（Gaussian-MAE为0.657、SceneSplat为0.520）。
- 局限：基准只覆盖当前公开或可复现实现的5个攻击族，作者将攻击套件扩充与未来防御缓解列为后续方向，本文并不提供新的防御或净化方法。评测采用的现成冻结检测器对隐蔽水印（GuardSplat AUROC 0.483）和低可见图像扰动（Poison-Splat S1 0.540）检出能力很弱，说明可检结论高度依赖现有表示而非理论上不可检。此外S3协议要求访问训练过程动态，拿到黑盒最终3DGS资产的外部用户只能依赖S4；小样本干净参考库还存在组成敏感性。
- 可复现性：代码公开于https://github.com/bhqanhuit/Poison-3DGS，基准数据链接为https://huggingface.co/datasets/anonymous-user-submission/Poison-3DGS。干净场景来自Mip-NeRF 360、Tanks-and-Temples、Free、Deep Blending、LLFF、ARKitScenes、ScanNet++、DL3DV八个数据集；检测器使用官方预发布权重，报告AUROC、FPR@95与2000次bootstrap标准误，正文给出k=2至100参考库敏感性实验，具体GPU型号与总运行时长未在摘录段落中列明。

### 8. SwanSphere：面向全景视频与文本的流式空间音频生成框架（arXiv:2605.30940，3.65 A，首发约 2026-05）

- 原子笔记：[2605.30940__swansphere-streaming-spatial-audio.md](../papers/notes/2605.30940__swansphere-streaming-spatial-audio.md)
- 一句话结论：SwanSphere以因果自回归扩散实现流式FOA空间音频生成，首块延迟0.21s，全景视频条件下FD降至120.28（OmniAudio为157.67）。
- 方法与亮点：SwanSphere将四通道FOA空间音频编码到4通道FOA-VAE潜空间，用因果自回归扩散Transformer（causal AR DiT）按块流式生成，借历史缓存维持连贯并解耦语义规划与局部声学渲染。视觉端提出Spatial Video-Audio Contrastive（SVAC）对比学习，构造基于物理旋转与时间偏移的时空负样本，将视频特征对齐到声学空间域。随后用多目标在线DPO（ODPO）联合优化音质、语义与方位奖励。数据侧先以声学强度向量估计方位、俯仰和距离并平滑…
- 代表结果：全景视频到空间音频：SwanSphere（1.09B）FD为120.28、KL为1.36，优于OmniAudio的157.67/1.93与MMAudio+AS的261.65/2.43，首块/总推理时间为0.21s/9.13s（OmniAudio为0.85s）。；空间方位误差：在全景视频测试中，平均角误差ΔAngular为1.03，低于OmniAudio的1.27和ViSAGe的1.59；Δabsθ=1.14、Δabsϕ=0.40（ViSAGe分别为1.57/0.63）。；主观听感：MOS-SQ达4.32±0.15、MOS-AF达4.44±0.20，高于OmniAudio的4.12±0.18/4.27±0.17（真值4.60/4.58）。
- 局限：作者指出空间标注主要描述主导声源，演唱会等多声源并发场景建模不足，跨未知录音环境与设备的泛化仍待验证。模型1.09B参数虽首块快，但9.13s总生成耗时仍非极短，训练依赖2张H800与2张阶段共50万步的高算力投入。此外作者明确提示空间音频深伪风险并主张非商业研究许可，正文未提供代码仓库链接。
- 可复现性：未提供代码仓库链接（仅有演示页https://swanaigc.github.io；正文未给出GitHub地址）。数据：自建SwanSphere 165,000对（测试占5%且视频ID不重叠）、约3,100条有效空间标注（300条评测），预训练混合AudioCaps、VGGSound、WavText5k、AudioSet约1M样本。训练：2×NVIDIA H800、混合精度、batch size 80，第一阶段200,000步，冻结VAE编码器后解码器再训300,000步；AdamW学习率1e-5/2e-5。

### 9. UniSHARP：通用相机的单目高斯视图合成（arXiv:2606.07514，3.65 A，首发约 2026-06）

- 原子笔记：[2606.07514__unisharp-universal-view-synthesis.md](../papers/notes/2606.07514__unisharp-universal-view-synthesis.md)
- 一句话结论：UniSHARP 统一高斯预测，WildRGB-D PSNR 达 21.556（SHARP 为 18.300），鱼眼集 LPIPS 降至 0.167。
- 方法与亮点：提出 Ray Based Universal Representation，把高斯基元沿相机射线与径向距离参数化，在全向空间对齐不同投影的特征与高斯。编码端用 UniK3D 风格 ViT-L 骨干提取 2D 语义与 3D 空间特征，隐式对齐后联合解码：Geometry Anchored Gaussians 生成几何锚定的高斯，Feature Conditioned Gaussian Residuals 叠加细节残差。渲染按相机分流：透视用 gsplat，全景先渲 cube-m…
- 代表结果：WildRGB-D 上 PSNR/SSIM/LPIPS 为 21.556/0.674/0.143，优于 SHARP（18.300/0.568/0.212）与 Flash3D（17.378/0.553/0.395）。；DL3DV 上 PSNR 19.468、LPIPS 0.196，优于 Flash3D 的 18.024/0.414 与 SHARP 的 17.368/0.286。；RealEstate10K 上 PSNR 24.495、LPIPS 0.087，对比 SHARP 的 24.215 与 0.101。
- 局限：作者指出模型是前馈高斯预测而非生成式场景补全，当目标视角大面积超出源图可见范围时，边界外区域容易出现空洞或支撑不足的结构。此外模型依赖 ViT-L 骨干和 10^6 步训练，训练成本高；对未见过相机畸变模型的外推边界仍需实测。
- 可复现性：项目页：https://insta360-research-team.github.io/Unisharp-website/ ；正文及全文摘录未提及代码链接。训练超参完整（ViT-L UniK3D 初始化、Adam 10^6 迭代、各损失权重明确），数据集包括 WildRGB-D、DL3DV、RealEstate10K、ScanNet++ Fisheye 与自建 OmniRooms 系列；未给出单张推理耗时与显存数据。

### 10. SAM 3D Animal：可提示的野外多动物三维重建（arXiv:2605.07604，3.30 B，首发约 2026-05）

- 原子笔记：[2605.07604__sam-3d-animal-promptable.md](../papers/notes/2605.07604__sam-3d-animal-promptable.md)
- 一句话结论：无提示时 Animal3D 误差 80.7 mm（AniMer 81.0），低可见度组 ViTPose 提示使 APTv2 mAP 相对提升 57%。
- 方法与亮点：采用 ViT-Huge 编码 512×512 图像，六层 SAM 式 Transformer 解码器通过跨注意力处理参数、框、二维/三维关键点与交互提示 token，输出 P=30 个候选实例并按置信度筛选，无需预裁剪框。训练先以匈牙利二分匹配对齐预测与真值，再优化多任务损失 L=λparams·Lparams+λ2D·L2D+λ3D·L3D+λbox·Lbox（权重 1/5/5/1），并随机丢弃掩码与部分或全部关键点做 prompt dropout。推理可接人工或 ViTP…
- 代表结果：在 Animal3D 无提示设置下，Ours 的 PA-MPJPE 为 80.7 mm、mAP 为 49.3，优于 AniMer 的 81.0 mm 与 47.2；接入 ViTPose 后 PA-MPJPE 仍为 80.7 mm，GT 关键点提示下降至 75.8 mm；在 APTv2 上，Ours 无提示 PCK@0.1 达 87.9，显著高于 GenZoo 的 64.1 与 AniMer 的 62.4，但 AP 为 49.4，低于 GenZoo 的 55.5 与 AniMer 的 51.8；在分布外 Animal Kingdom 上，Ours 无提示 AP/mAP 达 45.0/12.6，高于 AniMer 的 39.7/10.4；加入 ViTPose 后 AP 升至 50.5、mAP 升至 14.5
- 局限：SMAL+ 形状空间主要适配四足类动物，且模型未显式约束动物之间的相对深度顺序，严重遮挡时空间排布可能错误。Herd3D 的重叠渲染会出现朝向不一致、五官错配和个体肢体融合，表明训练数据本身带有生成伪影。此外无提示 AP 在部分基准低于专用基线，最终性能对提示质量和数量存在依赖。
- 可复现性：正文摘录未提及代码链接，全文亦未见本方法代码或 Herd3D 下载地址。测试集为 Animal3D、APTv2（图注亦称 APT-36K）和 Animal Kingdom；训练输入 512×512、ViT-H 通道 1280、P=30，AdamW 初始学习率 2×10^-5、前 15 epoch warmup，两阶段各 250 epoch，梯度累积 16，使用 4 张 RTX 4090。

### 11. PULSE：基于流体逻辑顺序激励的可穿戴气动触觉单元（arXiv:2608.20626，3.07 B，首发约 2026-08）

- 原子笔记：[2608.20626__pulse-pneumatic-haptic-sleeve.md](../papers/notes/2608.20626__pulse-pneumatic-haptic-sleeve.md)
- 一句话结论：PULSE将袖套气动阀从5减至2（少60%），10人引导方向正确率93.3%，但强度识别率仅78.5%–81.5%。
- 方法与亮点：PULSE是扁平织物气动执行器：充气时囊体使顶部横向软管弯折阻断气流，瘪气时导通，形成气动反相器并对皮肤施加法向力。5个PULSE首尾相接成流体环形振荡器，一个恒压输入驱动顺序充放气，第二输入配合switch执行器换向，下拉电阻管提供延迟。周期模型类比RC电路：管阻用Darcy–Weisbach方程加实验拟合的附加电阻项，囊体电容由屈曲/解屈压力拟合（三次多项式R²=0.9885）。再以权重α=0.925的优化目标选定执行器直径与管长管径。台架测试用Mini40六轴力传感器与…
- 代表结果：硬件缩减：5个PULSE环形袖套仅需2个气动输入与2个电磁阀，相比典型5阀配置减少60%，且可扩展至任意奇数个执行器仍保持2个阀。；周期与力输出：袖套振荡周期为1.16±0.03 s至1.56±0.01 s（对应扫描速度13.8至10.3 cm/s），输出力范围1.07–2.04 N；周期模型实测RMSE为0.035 s（2.12%误差），泄气时间约0.69 s。；模型误差随结构增大：3个与5个PULSE时周期模型RMSE分别为0.0611 s（6.70%）和0.229 s（16.0%）；直径25/30/35 mm时模型相对误差为5.17%/11.9%/20.8%。
- 局限：系统实验仍接墙式压缩空气管线、使用外置气管与调节阀，尚未实现机载气源和真正便携，作者也指出充放气滞后（hysteresis）与长期鲁棒性尚未充分表征。模型误差随PULSE数量或直径增大升至16%–20.8%；High强度连续性仅2.8/5、强度识别率低于80%，且最大过冲个体差异大。用户样本只有10人且年龄集中在23–27岁，无对照袖套同场对比，也未在XR或患者康复场景实测。
- 可复现性：正文摘录未提及代码链接，全文未见CAD/代码公开仓库地址；论文为IEEE RA Letters接收稿（DOI: 10.1109/LRA.2026.3761661）。关键复现参数较具体：执行器直径优化值28 mm、级间连接管长40 cm/内径0.80 mm、下拉电阻管长5.8 cm/内径0.50 mm（优化段还给出0.50 mm下拉内径），30 cm延迟管对应约1 s间隔；控制使用Proportion Air QB1X压力调节器（分辨率0.294 kPa）、Arduino UNO与GVP-211电磁阀，模拟皮肤为4 mm Ecoflex 00-30。

### 12. XR for All：产业实践者视角下的 XR 无障碍集成障碍与支持需求（arXiv:2412.16321，2.97 C，首发约 2024-12）

- **C 级（<3.00）仅入馆、不出原子笔记**（在 registry 中留档）。
- 核心要点：访谈25名XR产业从业者并评估20条无障碍指南，揭示快速开发文化、平台与应用责任错位及早期设计缺位；21人偏好免费开源第三方组件，现有3D指南难以直接照搬。
- 问题与方法：XR依赖多模态与具身交互，残障用户的无障碍需求不同于2D软件，但行业缺少公认且可落地的标准。已有工作多聚焦终端用户技术，较少理解产业开发者的动机、工程阻碍与测试习惯。本文旨在回答开发者在哪里受阻、3D虚拟世界指南能否迁移到XR，以及他们需要何种工具支持。
- 降档原因：样本仅25人且23人为男性，便利抽样与 purposive sampling 可能吸引本身更支持无障碍的开发者（作者明确承认招募偏差），且每人讨论的指南子集熟悉度不同。XR行业碎片化严重，质性结论不宜直接外推为全行业比例；研究未实现或验证所建议的无障碍工具包，也未大规模调查非工程决策者。（PER 2、TRL 2、EXP 3，实证验证与性能增益证据偏弱）。

## 四、与主批的关系

- **互补不混入**：主批处理 `2026-12-30` 公告组的新提交（`new`/`cross`），本批处理同一公告 RSS 中的 `replace` 旧稿版本更新；两者来源字段 `announce_type` 严格区分（主批 new/cross、本批 replace），registry `batch` 分别为 `2026-12-31` 与 `backfill-1231`，`date` 统一为运行日 `2026-12-31`。
- **内容上的相互印证**：主批榜首是 PixelWorld「代码直生视频」与交互/持久记忆世界模型（OpenWorldWM、OmniNWM-fast、GWM-Elysium）；本批补录的旧稿恰好提供更早或相邻支线的参照——DGV-DLIVO（4.45 A）在轴向几何退化通道里以投影式秩一信息矩阵融合 LiDAR 与视觉补丁约束，长通道漂移控制极强（但外场数据集因保密不公开，外部复现受限）；MeshOctave（3.90 A）提出并行顶点分裂-重连级联离散扩散做原生三维网格生成；Stream3D-VLM（3.85 A，2026-06 首发后 replace 再公告）做增量几何先验在线三维空间理解。以上比较仅为同批阅读参照，不改变各自批次归属与档位。
- **周报归属**：`BACKFILL_RUN_DATE` 已登记 `backfill-1231` → `2026-12-31`（随运行日归入对应 ISO 周），`build_frontend.py` 自动计算刷新周报，周报不重评分、不改档位。
