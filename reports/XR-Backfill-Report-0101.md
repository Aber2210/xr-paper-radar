# XR 旧稿补录报告 · backfill-0101

> 批次 `backfill-0101`｜RSS 公告日 **2026-12-31（周四 · 元旦假期前提前释放公告组）**｜拉取日 **2027-01-01（周五 02:30，元旦）**｜**10 篇**（旧稿 `replace` 再公告，**非当日新提交**）
> 档位 **A 5 / B 5 / C 0**（S 0，永不记 S），最高 **4.07**（2605.15141 Causal Forcing++）、次高 **3.85**（2511.17185）、第三 **3.85**；**0 篇达 S 线（≥4.20）但按口径最高记 A 并带 `grade_note`**
> 全文证据 **L0/FULL 10 / PARTIAL 0**；按口径**不参与当日重磅日判定、永不记 S、最高记 A**

## 一、这批是什么，为什么单列

`backfill-0101` 收集的是 **2026-12-31 公告组 RSS 里以 `replace` 形式「再公告」的旧论文**，不是当天的新投稿。本次 RSS `--no-filter` 全量 **674 条**，其中 `replace` 类 **261 条**；经 `scripts/triage_0101.py` 摘要筛选，未入馆的 XR 议题 `replace` 旧稿命中 **29 篇**（`data/old_replace_0101.json`）；再按「XR 核心议题 + 未入馆 + 与当日主线不重复」筛出 **10 篇**首次入馆（`data/backfill_pool_0101.json`）。

**三条必须写在前面的口径：**

1. **首发日不是公告日。** RSS 的 `published` 字段全为 2026-12-31（replacement 公告日）。真实首发月按 arXiv id 前缀推定：2025-05、2025-06、2025-08、2025-09、2025-11、2026-05、2026-08、2026-09、2026-12。
2. **不参与主批门③ 与重磅判定。** 本批最高分 4.07（主批榜首 4.15），backfill 分数不进主批 `today_max`；即便 ≥4.20 也只记 A。
3. **独立成表、独立报告、独立 MOC。** 与主批 57 篇 id 交集为 0；单独跑 `scan_gate1` 最大 Jaccard **0.364**（pair 2505.22976 ↔ arXiv:2612.02452，watch 0 对）< 0.62 **PASS**。

## 二、7 维总表（10 篇，按总分降序）

| # | arXiv | 论文 | L1 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 首发月 | 证据 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | 2605.15141 | Causal Forcing++：因果一致性蒸馏驱动少步自回归视频生成 | 生成与世界模型 | 4 | 4 | 4 | 4 | 5 | 3 | 4 | **4.07** | A | 2026-05 | FULL |
| 2 | 2511.17185 | PostCam：查询共享交叉注意力实现可控新视角视频生成 | 生成与世界模型 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A | 2025-11 | FULL |
| 3 | 2609.27656 | InternW0：异步多频世界模型驱动低延迟真机交互 | 生成与世界模型 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A | 2026-09 | FULL |
| 4 | 2608.05920 | FlaRe：浮平面辐射网络统一神经场景编辑与光线追踪 | 三维表征与渲染 | 4 | 4 | 4 | 4 | 3 | 3 | 4 | **3.77** | A | 2026-08 | FULL |
| 5 | 2508.02106 | Human-X：自回归扩散与强化学习协同的实时物理交互合成 | 化身与人体 | 4 | 3 | 4 | 4 | 4 | 3 | 3 | **3.65** | A | 2025-08 | FULL |
| 6 | 2509.23888 | AssemblyHands-X：首个无标记3D手-身协同动作理解基准 | 化身与人体 | 4 | 3 | 4 | 4 | 3 | 3 | 4 | **3.57** | B | 2025-09 | FULL |
| 7 | 2506.23042 | AutoOpti3DGS：可学习小波频域调度实现高斯泼溅稀疏化 | 三维表征与渲染 | 4 | 3 | 4 | 3 | 3 | 3 | 2 | **3.28** | B | 2025-06 | FULL |
| 8 | 2608.03637 | 稀疏毫米波雷达：生物力学约束的人体关节角估计 | 化身与人体 | 3 | 3 | 4 | 3 | 3 | 3 | 3 | **3.15** | B | 2026-08 | FULL |
| 9 | 2505.22976 | LoopNav：基于闭环导航的世界模型空间一致性基准 | 评测与数据 | 4 | 3 | 3 | 3 | 2 | 3 | 3 | **3.05** | B | 2025-05 | FULL |
| 10 | 2612.41529 | MeshPrior：训练期三维网格先验提升人像写实度 | 化身与人体 | 3 | 3 | 4 | 3 | 3 | 2 | 2 | **3.00** | B | 2026-12 | FULL |

- 统计：均值 **3.524**；L1 分布 化身与人体 4 / 生成与世界模型 3 / 三维表征与渲染 2 / 评测与数据 1；原子笔记 **10 篇**（C 级 0 篇仅入馆不出笔记）。

## 三、逐篇简章（有笔记者素材取自 `papers/notes/` 原子笔记；C 级附摘要与评分要点）

### 1. Causal Forcing++：因果一致性蒸馏驱动少步自回归视频生成（arXiv:2605.15141，4.07 A，首发约 2026-05）

- 原子笔记：[2605.15141__causal-forcing-plus-plus-distillation.md](../papers/notes/2605.15141__causal-forcing-plus-plus-distillation.md)
- 一句话结论：以单次在线教师 ODE 监督做因果一致性蒸馏初始化，逐帧 2 步 VBench Total 达 84.14（超 4 步基线 84.04），首帧延迟从 0.60s 降至 0.27s，Stage 2 成本降低约 4 倍。
- 方法与亮点：基于 Wan2.1-1.3B 构建逐帧因果 AR 学生，核心是用因果一致性蒸馏（causal CD）替代昂贵的因果 ODE 轨迹预计算做少步初始化。causal CD 学习相同的 AR 条件流映射（AR-conditional flow map），但直接从相邻时间步之间的单次在线教师 ODE 步获取监督，无需离线预存完整 PF-ODE 轨迹；随后衔接非对称 DMD 训练，并讨论 teacher forcing 缓解暴露偏差的作用。另扩展至 Genie3 式动作条件世界模型：用…
- 代表结果：逐帧 2 步版本 VBench Total 84.14、Quality 84.89、VisionReward 6.661，超过 4 步块级 Causal Forcing 的 84.04/84.59/6.326 及 Self Forcing（83.74）与 CausVid（81.33）。；逐帧 1 步版本吞吐达 20.7 FPS（A800 测量），较 4 步基线 10.4 FPS 约翻倍；2 步为 14.1 FPS，首帧延迟均由 0.60s 降至 0.27s（降幅约 50%）。；Stage 2 初始化与训练开销从 causal ODE 的约 11,600 A800 GPU·小时降至约 2,900 A800 GPU·小时（约 4× 降低），辅助存储从约 1,900 GiB 降为 0。
- 局限：延迟与吞吐在单张 A800 上测得且不含 VAE 解码耗时，与先前工作在 H100 上的报告不完全可比；逐帧 1 步生成质量明显下降；动作条件世界模型扩展目前仅实现块级 4 步，尚未达到逐帧 2 步全实时，长时交互 rollout 的物理一致性仍需更多验证。
- 可复现性：正文给出仓库 https://github.com/thu-ml/Causal-Forcing 与 https://github.com/shengshu-ai/minWM 。基座为 Wan2.1-1.3B，世界模型数据由 WorldPlay 构建；延迟在 A800 GPU 测量（不含 VAE），Stage 2 成本约 2,900 A800 GPU·小时。

### 2. PostCam：查询共享交叉注意力实现可控新视角视频生成（arXiv:2511.17185，3.85 A，首发约 2025-11）

- 原子笔记：[2511.17185__postcam-query-shared-cross-attention.md](../papers/notes/2511.17185__postcam-query-shared-cross-attention.md)
- 一句话结论：PostCam 以共享 Query 交叉注意力对齐位姿与渲染特征，合成集旋转/平移误差降至 0.0495/0.0791（基线 0.0638/0.1437），FVD 从 434.34 降至 313.02，兼顾轨迹精度与细节。
- 方法与亮点：以开源 Wan2.1 视频扩散模型为骨干，源视频经单目深度估计与目标 6-DoF 轨迹重投影得到渲染引导视频，相机轨迹编码为 Plücker 射线嵌入 z_cam。核心为 Query-Shared Cross-Attention：对含噪潜变量 z_t 线性投影得到共享 Query，分别与 z_render、z_cam 的 K/V 做交叉注意力并融合，注意力输出投影层零初始化以在早期抑制相机信号干扰，配合 1D RoPE 保持时序一致性。采用 pose-first 两阶段训练：…
- 代表结果：合成数据集旋转误差 0.0495、平移误差 0.0791，优于 ReCamMaster（0.0638/0.1437）与 TrajectoryCrafter（0.0924/0.2653），摘要报告轨迹精度领先 SOTA 约 20%。；合成集 FID 80.29、FVD 313.02，低于 ReCamMaster 的 103.74/434.34 与 DaS 的 363.52/988.56；图像质量分 64.64 高于 ReCamMaster 的 63.31。；用户研究中视觉质量 4.42±0.57、控制一致性 4.41±0.64、主观一致性 4.49±0.56（5 分制），全面高于 ReCamMaster 的 3.38/3.52/3.31。
- 局限：渲染引导依赖单目深度估计，极端深度噪声或大面积遮挡仍可能限制控制上限；两阶段训练需 8 张 H200，算力门槛较高；论文仅给出项目主页，正文未见明确的代码仓库下载 URL，且复杂非写实风格跨域泛化与用户研究样本规模证据有限。
- 可复现性：项目主页为 https://cccqaq.github.io/PostCam.github.io/ ，正文未见本方法代码仓库 URL。基座为 Wan2.1，训练集与 ReCamMaster 合成数据一致并在 OpenViD 等数据上评估；使用 8 张 NVIDIA H200 GPU，单卡 batch size 2（总 batch 16），学习率 1e-5，分两阶段训练。

### 3. InternW0：异步多频世界模型驱动低延迟真机交互（arXiv:2609.27656，3.85 A，首发约 2026-09）

- 原子笔记：[2609.27656__internw0-world-model.md](../papers/notes/2609.27656__internw0-world-model.md)
- 一句话结论：InternW0通过视频规划与动作生成的异步解耦在LIBERO取得98.6%、RoboTwin 2.0-Full取得93.12%平均成功率，真机抓取较pi_0.5提升29.6个百分点，但仿真Clean2Random均分75.60%并非最高。
- 方法与亮点：采用非对称视频-动作架构并以flow matching联合学习视觉动态与控制：大容量Video-DiT视频专家提供长时程预测，轻量Action-DiT动作专家按更快时间尺度运行（10步去噪）。核心为逐层K/V复用与观察条件上下文路由（observation-conditioned context routing）：视频规划异步进行，两次计划之间动作更新不重跑视频预测器，而用最新观测适配缓存K/V。系统以领域接口和soft prompts支持异构本体，后训练引入力信号实现接触感…
- 代表结果：LIBERO四套件平均成功率98.6%，高于pi_0.5的96.9%与GR00T-N1.7的97.0%，与LingBot-VA的98.5%、Xiaomi-Robotics-0等处于同一梯队。；RoboTwin 2.0-Full（50任务，每任务100次rollout）Clean为93.20%、Randomized为93.04%、平均93.12%，低于ABot-M0.5的94.10%与OpenWAM-alpha的93.60%。；RoboTwin Clean2Random下Clean 83.20%、Randomized 68.00%、平均75.60%，表中另有Qwen-RobotManip平均77.1%（Clean 84.7%/Rand 69.4%）更高。
- 局限：作者自述缺少对预训练规模、独立去噪条件、上下文路由与力输入的严格配对消融，Clean2Random每任务仅15次rollout、真机每项仅15次试验。60.73ms时延排除了异步视频规划开销且依赖双RTX 5090D，仿真评测与真机异步/同步执行条件不一致；实验未审计预训练数据与评测场景的重叠。
- 可复现性：项目主页：https://sage-physicalai.github.io/internw0/ ，正文未见本方法GitHub代码仓库 URL。训练数据约7200小时（含自建EgoLab 275小时）；评测含LIBERO与RoboTwin 2.0（50任务）；时延在2张RTX 5090D上测得（动作路径与视频规划各占一卡），动作路径10步去噪、25Hz控制。

### 4. FlaRe：浮平面辐射网络统一神经场景编辑与光线追踪（arXiv:2608.05920，3.77 A，首发约 2026-08）

- 原子笔记：[2608.05920__flare-radiance-networks.md](../papers/notes/2608.05920__flare-radiance-networks.md)
- 一句话结论：FlaRe统一支持递归光追与形变编辑；NeRF Synthetic网格Chamfer Distance降至5.10（2DGS为7.20），但Mip-NeRF 360的PSNR 29.07dB略低于M-NeRF360的29.23dB。
- 方法与亮点：FlaRe采用浮平面（floating planar）原语作为场景单元，每个原语具有学习嵌入z_i、局部表面坐标与视线方向，由轻量共享解码器映射到空间变化、视角相关的颜色；编码端引入无哈希碰撞的直接索引与共享LUT刻画局部纹理细节，代理几何采用八角形（octagonal proxies，alpha_min=3.44e-3）以便硬件光追遍历。同一组原语支持原语级形变、图像/文本条件外观风格化、网格提取，以及通过加速结构实现反射、折射、透明与阴影等递归射线追踪，并允许编辑后的神经…
- 代表结果：Mip-NeRF 360上FlaRe为SSIM 0.837、PSNR 29.07dB、LPIPS 0.222、FPS 41.2、显存/模型存储244MB；PSNR略低于M-NeRF360的29.23dB但显著快于其0.06 FPS。；消融表5显示在特定受控场景/配置上FlaRe达PSNR 30.60dB、SSIM 0.884、47.4 FPS与220MB（1.45M原语）；去掉view direction或decoder后PSNR跌至28.68/28.72dB。；NeRF Synthetic 8场景网格提取：FlaRe的CD为5.10、F1_0.01为0.889，优于2DGS的CD 7.20/F1 0.875与GOF的CD 7.66。
- 局限：新视角合成精度并未全面超越专用SOTA（Mip-NeRF 360 PSNR略低于M-NeRF360，风格化CLIP-S低于G-Style等），体现能力广度与单点精度之间的折中。模型存储约220至244MB偏大；光线追踪与编辑能力主要在合成/受控场景验证，缺少真实XR设备上的交互时延与用户研究。
- 可复现性：代码仓库：https://github.com/KByrski/FlaRe 。数据集为Mip-NeRF 360、Tanks and Temples、Deep Blending及NeRF Synthetic（8场景网格评测）；效率在单张RTX 5090上用CUDA events测量，训练上限30k迭代、seed 0。

### 5. Human-X：自回归扩散与强化学习协同的实时物理交互合成（arXiv:2508.02106，3.65 A，首发约 2025-08）

- 原子笔记：[2508.02106__human-x-motion-synthesis.md](../papers/notes/2508.02106__human-x-motion-synthesis.md)
- 一句话结论：Human-X结合自回归反应扩散与PHC物理追踪，在Inter-X上FID较CAMDM从1.430降至0.975、最大互穿体积IV从0.145降至0.076，规划延迟13.6ms。
- 方法与亮点：以反应者中心规范化表示双方运动与6×6接触场z=(x,y,I)。自回归DiT（8层Transformer、隐宽512、冻结DistilBERT）用历史h=20帧预测未来k=40帧干净动作z0而非噪声，扩散步数T=8、CFG权重w=5。损失含L_simple及脚接触L_foot（0.2）、接触距离L_inter（0.5）与前缀项（0.1），文本掩码率0.15。物理端基于PHC乘性actor-critic强化学习训练追踪策略，在观测中加入真实行动者运动并惩罚轨迹偏差以防互穿；经U…
- 代表结果：Inter-X在线无约束设定下，Human-X的FID为0.975，优于CAMDM（1.430）、ReGenNet（2.212）与InterGen（5.485），MMDist降至4.115（ReGenNet为5.235）。；交互质量上，Human-X的最大互穿体积IV为0.076，较CAMDM的0.145降低47.6%，跨距离FID_cd为1.692（CAMDM 2.086），T=8时延迟为13.6ms。；接入PHC物理反应策略的Human-X*将穿透降至0.026、滑步降至0.007、漂浮降至4.342（Human-X分别为0.118、0.092、8.650），但FID略升至1.220。
- 局限：扩散规划器采用窗口式自回归生成，长时交互的误差累积与多样性退化仍需关注；机器人验证仅在仿真中替换为Unitree H1模型，未在真机上演示接触安全。文本控制对复杂长句指令的遵循有限（正文结论亦指出侧重反应式运动），且多主体超过两人或动态障碍场景未评估。项目页已公开，但正文未直接给出代码仓库下载链接。
- 可复现性：项目页 https://humanx-interaction.github.io/ ，正文未见代码仓库URL。数据为Inter-X（11,388条）与InterHuman（6,022条）。单张RTX 4090d训300K步约30小时；DiT 8层512维，h=20、k=40、T=8、w=5，三项辅助损失权重0.2/0.5/0.1；物理策略基于Isaac Gym与PHC。

### 6. AssemblyHands-X：首个无标记3D手-身协同动作理解基准（arXiv:2509.23888，3.57 B，首发约 2025-09）

- 原子笔记：[2509.23888__assemblyhands-x.md](../papers/notes/2509.23888__assemblyhands-x.md)
- 一句话结论：AssemblyHands-X提供2.8M帧无标记SMPL-X手身标注（MPJPE 3.36cm），手+身融合使6类动词识别达80.6%，叠加视频后达87.7%，在Assembly101上动作识别率较纯视频提升5.8%。
- 方法与亮点：数据管线基于Assembly101标定后的第一/第三人称相机：先用2D检测器、跟踪器与姿态估计器取关键点，以置信度自适应Savitzky-Golay滤波去抖，再对上半身做置信度加权三角化（手部用专用多视角三角化），头部关键点通过单帧人工标注并借助头显相机刚体变换传播到全序列。SMPL-X拟合分单帧与序列两级：以SMPLest-X初始化，最小化L_keypoints+λ_mask·L_mask（SAM2掩码）及形状/姿态正则，序列级共享平均体型β̄并加时间平滑项。识别端用MS-…
- 代表结果：管线标注相对人工参考的3D MPJPE为3.36cm（世界系），优于文献中EgoBody报告的4.32cm水平；数据集共2.8M图像、8个外视角与4个头显视角。；AssemblyHands-X六动词识别：FreqMixFormer手+身为80.6%，较仅身体56.6%提升24.0个百分点、较仅手76.7%提升3.9个百分点；InternVideo2纯视频为83.2%。；AssemblyHands-X上InternVideo2+FreqMixFormer（身+手+视频）混合模型准确率达87.7%，高于纯视频83.2%与Gemini-3.0-Pro-Preview零样本58.8%。
- 局限：标注管线仍含人工环节（修正跟踪ID切换、每序列人工标一帧头部关键点），并非全自动；由于下半身在多视角中罕见观测，仅三角化上半身关键点，下肢靠SMPL-X正则约束。新基准的6类动词粒度较粗（远低于Assembly101的1380类），混合模型在物体识别上仅提升约2.4–2.7个百分点。多视角姿态上限与单视角估计姿态之间仍有约4个百分点的识别差距。
- 可复现性：项目页 https://tatsubanno.github.io/assemblyhands-x/ （基于Assembly101），正文未见独立代码URL与GPU型号。划分沿用AssemblyHands及Assembly101并剔除泄漏序列；识别模型为MS-G3D、FreqMixFormer、InternVideo2，交叉熵训练。管线依赖SAM2掩码与SMPLest-X微调。

### 7. AutoOpti3DGS：可学习小波频域调度实现高斯泼溅稀疏化（arXiv:2506.23042，3.28 B，首发约 2025-06）

- 原子笔记：[2506.23042__autoopti3dgs-wavelet.md](../papers/notes/2506.23042__autoopti3dgs-wavelet.md)
- 一句话结论：在LLFF与Mip-NeRF 360稀疏视角设置下，AutoOpti3DGS将高斯数较基线减少约10%至18%，PSNR保持在基线0.2dB以内，免去了Opti3DGS的15/9/5/3多尺度窗口调度。
- 方法与亮点：方法在训练监督端插入可微前向与逆向离散小波变换（DWT）：低频低通滤波器L固定，高频分析矩阵H（对应H0、H1）初始化为零，使初始仅保留LL低频子带，随后经高频学习率1e-3由渲染损失端到端更新，渐近激活高频细节。为约束H不偏离正交滤波器，引入辅助损失L_wavelet_norm（对H与其正交参考H_ref的Frobenius距离平方求和），形成单一超参的由粗到细监督。框架基于WaveCNet可微DWT推导滤波器梯度，无需改动3DGS核心优化器，可直接叠加到Vanilla 3…
- 代表结果：LLFF 3视角下，3DGS基线为20.32dB PSNR与271K原语，AutoOpti3DGS为20.29dB（含小波正交损失变体）与237K原语，原语减少约13%，训练时间60s对57s。；LLFF 3视角叠加Compact-3DGS：AutoOpti3DGS为20.34dB PSNR、177K高斯，优于Compact-3DGS的20.20dB与217K（原语减少约18%）；但叠加Mini-Splatting时为47K对52K，PSNR 20.46对20.64。；Mip-NeRF 360 12视角下，3DGS基线19.22dB/685K高斯，AutoOpti3DGS为19.32dB/583K高斯，PSNR提升0.10dB同时减少约15%原语，优于Opti3DGS的19.06dB/602K。
- 局限：实验仅覆盖LLFF 3视角与Mip-NeRF 360 12视角两个稀疏视角室内/场景基准，未验证全视角大场景或头戴设备端收益。稀疏化伴随PSNR轻微波动与训练时间增加（最多约10至20秒），且Mini-Splatting组合下PSNR反低于基线。正文中未见代码仓库链接，跨渲染器复现需自行接入。
- 可复现性：正文未见本方法代码仓库 URL。实验使用公开数据集LLFF（3视角）与Mip-NeRF 360（12视角），硬件为单张GeForce RTX 4090；基座为3DGS、Mini-Splatting、Compact-3DGS，高通滤波器学习率固定1e-3，并给出L_wavelet_norm正交参考损失公式。Opti3DGS基线参数（15/9/5/3窗口、4K迭代）亦在正文完整列出。

### 8. 稀疏毫米波雷达：生物力学约束的人体关节角估计（arXiv:2608.03637，3.15 B，首发约 2026-08）

- 原子笔记：[2608.03637__radar-biomechanical-motion-estimation.md](../papers/notes/2608.03637__radar-biomechanical-motion-estimation.md)
- 一句话结论：预测关节角与足部接触并经前向运动学保证骨长恒定，12 人留一验证 MPJPE 为 5.997 cm，在 12/12 人上优于重训基线（最佳 6.916 cm），足部接触 AUC 达 0.978，但样本仅 12 人。
- 方法与亮点：网络预测生物力学模型的关节角 q 与足部接触 logits，经前向运动学（FK）计算关节位置以保证骨长恒定。编码端用 Transformer point encoder 处理 64 帧雷达点云，接双向 LSTM（隐藏维 128×2）与残差 LayerNorm；解码端在骨骼树做图卷积，骨长由身高经两层 MLP 长度模型给出。总损失 L = w_pos L_pos + w_vel L_vel + w_lim L_lim + w_bce L_bce + w_h L_h，其中活动度极…
- 代表结果：12 人留一交叉验证平均 MPJPE 为 5.997 cm，优于 PntPoseAT（6.916）、mmMesh（7.584）与 mmPose-FK（8.998），且在 12/12 名受试者上均为最低。；平均 PA-MPJPE 为 4.429 cm（PntPoseAT 为 4.940），角度 MAE 为 6.599°（基线最低 7.586°）；相对 OpenSim 逆运动学，18 个下肢与躯干旋转自由度 MAE 为 5.782±0.945°。；99.964% 的预测关节角处于已发表生理范围内；足部接触头平衡准确率 0.939、MCC 0.877、AUC 0.978，优于 mmMesh 的 0.880/0.749/0.937。
- 局限：仅验证 12 名健康成年人的 11 种规定康复动作与实验室受控布设，未覆盖老年患者、病理步态及日常自由活动；单雷达在自遮挡与角分辨率上存在物理上限，作者指出需双雷达或更高角分辨率才能接近临床要求；训练依赖光学动捕真值，且正文未见本方法代码仓库 URL。
- 可复现性：数据集为公开 mmRadPose（https://zenodo.org/records/14738837 ），硬件为 TI FMCW 雷达板。训练用 AdamW（lr 1e-4、weight decay 1e-4）、batch 16、时窗 T=64（15 Hz）、20 epochs；正文未见本方法代码仓库 URL 与训练 GPU 型号。

### 9. LoopNav：基于闭环导航的世界模型空间一致性基准（arXiv:2505.22976，3.05 B，首发约 2025-05）

- 原子笔记：[2505.22976__loopnav-spatial-consistency.md](../papers/notes/2505.22976__loopnav-spatial-consistency.md)
- 一句话结论：LoopNav用200小时Minecraft闭环轨迹检验世界模型的空间记忆，4类基线在返程段即使最短5格导航范围的SSIM也仅约0.33–0.40，长程空间一致性仍远未解决。
- 方法与亮点：在Minecraft开放世界中基于Mineflayer规则机器人采集200小时带动作标签的闭环导航视频，采样间隔0.05秒。评测采用A→B→A（ABA）与含回访的ABCA协议：以A→B探索段作为上下文，仅对B→A返程段计算FVD、LPIPS和SSIM；摘要另提出对像素扰动不变的场景图一致性分数SGCS（正文表格未单列）。动作空间采用VPT式相机量化（yaw/pitch各11档，加前进与跳跃共24维）。基线含预训练的Oasis-500M、Mineworld，以及在LoopNav…
- 代表结果：4类基线在范围5（最短导航）ABA任务上SSIM仅0.30–0.40：DIAMOND为0.40、Oasis-5为0.36、NWM-5为0.33、Mineworld-5为0.31，正文指出模型连最简单情形都未有效掌握。；范围50时ABA任务FVD普遍高达1950–3334，LPIPS为0.64–0.86（如NWM-50的LPIPS为0.72、FVD为2715±883），长距离返程重建误差大。；真人操作路径往返偏差随距离增长：A→B与B→A在5格范围包围面积为1.83±2.20、归一化偏差0.35，到50格升至87.59±97.77与1.62±0.20，说明轨迹本身亦非严格重合。
- 局限：数据全部来自Minecraft静态方块世界，缺少深度真值、排除移动生物，向真实物理环境泛化有限；每个范围仅评18条轨迹，统计覆盖较薄。摘要主打的SGCS指标在正文Table 1中未实际报告，且轨迹自身往返就有最高87.59的面积偏差。摘要虽称数据集与代码开源，抓取正文未见明确下载URL。
- 可复现性：正文未见本方法代码仓库 URL；摘要声明数据集、基准与代码开源，但正文可见链接仅有Mineflayer与prismarine-viewer等依赖。硬件为NVIDIA RTX 4090与A800-80GB，各约1000 GPU小时；NWM为CDiT-L/2、batch size 8、上下文4帧，图像缩至64×36训练。

### 10. MeshPrior：训练期三维网格先验提升人像写实度（arXiv:2612.41529，3.00 B，首发约 2026-12）

- 原子笔记：[2612.41529__meshprior-training-3d-portrait.md](../papers/notes/2612.41529__meshprior-training-3d-portrait.md)
- 一句话结论：MeshPrior仅在训练期引入渲染网格引导与关节损失，使文本到人像在FLUX.3人评中以68.8%偏好胜过基座、99.1%胜过普通微调，但网格引导贡献了主要收益，关节项与跨骨干增益不稳定。
- 方法与亮点：对每张训练照片用冻结的SAM 3D Body估计人体网格与相机，将网格渲染在原背景位置（填补背景并中和颜色）作为guide图像；冻结VAE分别编码guide与照片，仅向照片latent加噪而保持guide tokens干净，多模态编码器联合读取guide与caption。损失由flow matching损失与预测六上肢关节热图对网格投影热图的joint loss组成。测试Plain FT（纯文本）、Joint-only、Pose-off（仅guide）与完整MeshPrior…
- 代表结果：在64个FLUX.3配对案例中，10名评审盲评照片真实感，MeshPrior对基座模型获得68.8%偏好信用（95% CI 62.0–75.4%）。；MeshPrior相对Plain FT的偏好达99.1%（249胜2负0平），但仅guide的Pose-off在32例子集上也达97.3%，说明主要收益来自输入网格引导。；完整MeshPrior对Pose-off在32例上的偏好为60.4%，交叉重采样95%区间49.0–71.0%包含50%，关节损失的额外贡献统计上不稳健。
- 局限：训练肖像数据为私有集合，不可直接复现数据分布；训练仅使用单一种子。人评主实验只有64例（部分消融32例）、10名评审，Helper LoRA对照的归档投票协议不完整。joint loss在跨区间检验中包含平局可能，且Ming Image 0.2上画质提升微弱，泛化到其他体型或非人像场景的证据有限。代码与权重承诺录用后发布，当前不可用。
- 可复现性：正文未见本方法代码仓库 URL；作者写明将在论文接收后发布训练代码与模型权重。训练使用私有肖像集（36.5%为全身抽取、38.8%含人物与物体交互，类别可重叠），硬件为2张NVIDIA H200，weight decay 0.001、梯度裁剪1.0，全量微调学习率1e-6、LoRA为2e-5（rank 16、alpha 16、dropout 0），warm-up 10步。

## 四、与主批的关系

- **互补不混入**：主批处理 `2026-12-31` 公告组的新提交（`new`/`cross`），本批处理同一公告 RSS 中的 `replace` 旧稿版本更新；两者来源字段 `announce_type` 严格区分（主批 new/cross、本批 replace），registry `batch` 分别为 `2027-01-01` 与 `backfill-0101`，`date` 统一为运行日 `2027-01-01`。
- **内容上的相互印证**：主批聚焦物理仿真精度（HighVisc-GS）、世界模拟器（Dual-Sim）、时空视频重拍（Spacetimer）与动作融合（MotionFuse）；backfill-0101 恰好提供更早或平行支线的版本参照——Causal Forcing++（4.07 A，首发 2026-05）研究逐帧 1–2 步自回归扩散蒸馏实现 0.27s 首帧延迟与 20.7 FPS 吞吐，与主批 Spacetimer（4.07 A）同属视频生成效率/可控性前沿；PostCam（3.85 A，首发 2025-11）做查询共享交叉注意力的可控新视角视频生成，LoopNav（3.05 A，首发 2025-05）以闭环导航基准检验世界模型空间一致性，与主批 Dual-Sim、PEBA 的长期一致性/记忆议题呼应。以上仅为阅读参照，不改变批次归属与档位。
- **周报归属**：`BACKFILL_RUN_DATE` 已登记 `backfill-0101` → `2027-01-01`（随运行日归入对应 ISO 周），`build_frontend.py` 自动计算刷新周报，周报不重评分、不改档位。
