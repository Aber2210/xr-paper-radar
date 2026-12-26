# XR Backfill 报告 · backfill-1201

> **非当日新提交**：本批 5 篇均为 2026-11-30 公告 RSS 混入的 `replace` 类旧稿再公告，**首次入馆**。按诚实口径单独编号，**不参与当日重磅日判定**、按口径**最高记 A**。本批最高 **4.50**（2610.27690 NeoWorld-3），即使计入主批也不改变当日最高 4.57，重磅日结论不变。

> 首发提交日（API `published`，非公告日）：2503.01199 = 2025-03-03；2511.08763 = 2025-11-11；2608.04842 = 2026-08-05；2609.08449 = 2026-09-08；2610.27690 = 2026-10-20 —— 即本次是「旧稿更新后 replace 再公告」，不是当期新工作。


## 一、摘要

2026-11-30 公告 RSS 中 `replace` 类且摘要级 XR 命中 **45 篇**（已扣已入馆者），逐篇核摘要取 **5 篇**——其余多为机器人操作、医学影像、点云检测、通用视觉等非 XR 方向。定稿 **A 3 / B 0 / C 2，无 S**。


## 二、逐篇解读

> 本批 C 级 2 篇（2511.08763 沉浸式房间中的多智能体运动动力学建模、2609.08449 GSComplete：基于 2D 扩散先验的 Gaussian Splat 补全）按口径仅入馆、不写笔记与不展开章节，仅在 7 维表中列出。


### 1. NeoWorld-3：从像素到代码定义的物理世界（2610.27690 · 世界模型与仿真 · 4.50 A）

**一句话结论**：把场景重建为可执行程序树并用物理回路校验，真机零示教成功率从 π0.5 的 12.5% 提到 52.5%，同时开源 10K 关节资产。

**要解决的问题**

现有 3D 重建重外观不重物理交互：NeRF/3DGS 给不出可仿真几何，生成式 3D（TRELLIS、SAM 3D）缺关节结构，articulated 重建（SINGAPO、PhysX-Anything）的物理有效性与仿真稳定性仍差。编码 agent（VIGA、Articraft、Real2Code）能写可编辑程序，但有三个场景级缺陷：自回归 token 缺连续数值精度、对不齐尺度与位姿；单 agent 编辑整场景会跨物体互相破坏且缺视觉仲裁；只在静止或稀疏位姿做物理检查，漏掉开口网格、全关节范围碰撞与物理上不合理的摆放。

**方法详解**

场景建成 hierarchical scene program tree：根是墙/地等房间级结构，内部节点按语义或空间分组，叶节点是可编辑 grounded prototype P=(S,θ,T)——S 是可执行的 Python 构造程序，T 是场景位姿，参数分三类 θ=(θ_meas,θ_fit,θ_asm)：量测值由多视图分割 + MoGe-3 深度反投影与自由空间 carving 得到（含阵列数量、间距、表面颜色），拟合值对多视图数值优化，假设值保留 agent 对被遮挡内部（如微波炉内壁颜色）的语义先验；部件间用显式 joint（类型/轴/运动范围）连接，可直接导出仿真，重复实例共享 S、θ 只改 T，共享参数 θ_k 保证抽屉面板等同尺寸联动。Hierarchical agentic harness 三原则：planner 清点物体并把树切成不相交子树并行建模，每个 agent 只看自己子树但可见全场景；任何编辑与异议必须引用支持视图，被多视图否证的编辑一律回滚（MLLM critic 标出缺失物体、类别/朝向错误、面片错位），先修语义与拓扑再做数值拟合，避免“用扭曲尺寸补偿缺失部件”；物理作为第二 critic，把穿透、悬空、开口与关节扫掠碰撞回传给 owning agent。NeoSDK 做 physics-in-the-loop 优化：在 GPU 上批量执行 S 得张量几何并一次光栅化，用 cross-entropy method 在可行域搜 θ（只搜“移动 ε 会改变至少 τ 像素可见表面”的方向，先朝向后形状），位姿 T 用 yaw+平面偏移穷举；随后校验 mesh 闭合流形、全关节范围扫掠碰撞与摆放穿透，可修的自动修（水密闭合、最小位移修正），修不了的带视觉+物理证据回报。最后把 twin 导出 MuJoCo，agent 在 twin 内把任务写成 state machine 并 rollout 自改，零示教迁移到真实双臂（力由电机电流估计做柔顺控制）。

**实验与结果**

- RoboCasa365 场景 DINOv3 0.863（VIGA 0.785），Obj@25% 0.685（0.288）、Pair@10cm 0.284（0.018）、OCD 15.6 cm（42.5 cm）
- 3DCodeBench：Framed IoU 0.7310（VIGA 0.5870）、Chamfer 0.0380（0.0602）、闭合率 99.1%（Articraft 69.8%）
- PartNet-Mobility 77 件：关节类型准确率 91.45%、轴误差 0.2687 rad、pivot 误差 0.0996、闭合 100%
- 真机四任务共 120 trials：52.5%（21/40）对 π0.5 的 12.5%（5/40）、SIMPACT 的 7.5%（3/40），平均分 0.57 对 0.15/0.13
- 发布 NeoWorld-10K：10K 关节化资产、912 个叶类、19 个领域

**创新点**

- 把“可编辑程序”与“物理在校验回路中”真正合起来：并行 GPU 参数/位姿拟合解决连续精度，物理 critic（闭合、全范围关节碰撞、摆放穿透）解决仿真可用性
- 层级程序树 + planner 分区并行 + 证据仲裁回滚，把单 agent 的场景级编辑变成可扩展协作，并让每个改动可追溯到具体物体节点
- 从照片重建直接打通 Real-Sim-Real 零示教操作（真机 52.5%），同时开源 10K 关节化资产与工具链，超出纯重建论文的验证范围

**局限与风险**

- 只用被动视觉，无法确定内部质量分布、质心偏移、摩擦系数与被遮挡关节限位，作者承认需主动探测/触觉才能消歧
- 强依赖前沿闭源 MLLM 与大量算力，单场景需多轮 agent 建模 + GPU 拟合，成本与可复现性受限；无开源代码则第三方难以复现数字
- 真机成功率的“zero-shot”仍包含部署前在 twin 内反复 rollout 精修与短暂真机 refinement，且每任务仅 10 个布局、单人评分

**可复现性**

- 代码/项目页：https://github.com/NeoWorldProject/NeoWorldStudio
- 全文证据：FULL（L0，192,440 字符）
- 首发提交日 2026-10-20（本批为 `replace` 再公告）


### 2. RORA：带关节的真实物体重建（2608.04842 · 重建与SLAM · 3.85 A）

**一句话结论**：用静态单次扫描加学习-free 的边界几何关节建议，在 33 个关节中恢复 32 个、角度误差 ≤2°，并把人工成本减半，使带关节真实物体可直接进仿真采数据。

**要解决的问题**

用 NeRF/3DGS 把真实环境复制进仿真能缩小 sim-to-real gap，但带关节的物体难以进入仿真：多状态方法需要把物体摆到多个关节配置分别拍摄，关节数增加时配置组合指数增长，且部分方法假设所有活动件都挂在同一静态基座上，无法表达运动链。VLM 与学习式方法依赖训练资产池与语义先验，对分布外真实物体泛化差，语义标签不清时关节会放错位置。

**方法详解**

整条流水线是六阶段、学习-free 的 real-to-sim 方案，输入只是一段静态物体的 RGB 扫描视频。首先用 GS2Mesh 得到初始 Gaussian 与 mesh，并按 mask 投影比例过滤高斯；随后做网格精修：去小于 0.2D_R 的碎块、screened Poisson 重建、去 z<0 顶点、decimate 到 15k 面、各向同性 remesh 到 0.01D_R 边长并封底补洞。用 CoACD 把网格切成互不重叠的凸片，假设活动件在扫描构型下呈挤出形状；用户点击把凸片分组成 part（part 1 为静态体），标签传到网格顶点，高斯按最近三个顶点多数投票继承同一分割。核心是 Automatic Joint Suggestion：对每个 part 的边界环，用 SVM 拟合单平面法向 n，用硬分配 EM 拟合两平面（凸/凹）并取交线 x=n1×n2，得到单向连接 (o,n,x)。再用匈牙利匹配按 c_ab=w_p‖o_a−o_b‖/D_A+w_a(1−|n_aᵀn_b|) 双向融合成 B=(o,n,x,p)，其中 p=n×x；同一 part 对存在多个接口时补一个 pair-level 候选。用户在 GUI 里为每个 part 对选候选、指定 revolute 或 prismatic 并微调，系统按 BFS 组成运动树，把闭环或一对多关节的非法选择丢弃。导出 URDF 时每个 link 携带 mesh 与绑定高斯，关节范围默认 revolute 为 [−π,π]、prismatic 为 [−D_A,D_A]，可直接进入 Isaac Sim 与 Unreal Engine。

**实验与结果**

- PartNet-Mobility 16 物体 33 关节中恢复 32/33（Articulate-Anything 28/33、ScrewSplat 14/33、Articulate AnyMesh 22/33）
- RORA-Full 角度误差 Cat. I 0.74°、Cat. II 1.64°、Cat. III 0.89°，位置误差 ≤2.04%（AA 在 Cat. III 为 40.04°）
- 15 人用户研究：带建议 56.0 s / 32.2 次输入（手工 103.6 s / 59.1 次），时长与输入近减半
- Cat. II 零状态 SSIM 0.862（ScrewSplat 0.773、AA 0.763），Cat. III 0.883（AA 0.585）
- 21/32 个关节在选中候选后被人工微调，单物体总编辑时间不足 1 min

**创新点**

- 只用一次静态扫描、不需移动关节，从边界几何直接推候选轴，绕开多状态采集与配置数指数增长
- 学习-free 的关节建议：单平面法向、两平面交线、二者叉积分别覆盖 prismatic、hinge 与薄件关节，并做双向融合与 pair-level 候选
- 导出 mesh 加绑定高斯的混合 URDF，可直接进 Isaac Sim 与 Unreal Engine 做灵巧操作数据采集

**局限与风险**

- 分割与关节建议依赖几何特征，未挤出或相对整体极小的活动件会失败；反射/透明表面与扫描中被遮挡的面无法重建
- 仍需人工分组与选关节（21/32 需微调），本质是半自动，扩展到成百上千物体时人工成本仍在
- 只在 16 个 PartNet-Mobility 物体与少量真实物体上验证，未做 sim-to-real 策略迁移实验，也未统计大规模真实资产成功率

**可复现性**

- 代码/项目页：https://anonymous.4open.science/w/project-rora-FD49/
- 全文证据：FULL（L0，48,254 字符）
- 首发提交日 2026-08-05（本批为 `replace` 再公告）


### 3. LiteGS：通过系统与算法协同设计在亚分钟内训练 3DGS 的高性能框架（2503.01199 · 神经渲染 · 3.60 A）

**一句话结论**：相对 3DGS 最高 13.4× 加速，515 s 达 PSNR 28.25（3DGS-MCMC 28.08、3142 s），训练慢是三层系统性问题。

**要解决的问题**

3DGS 渲染很快但训练要几十分钟到数小时，已有加速工作（DISTWAR、Taming 3DGS 的 per-splat 并行、TC-GS 的 tensor core）都只打单一瓶颈。真正的瓶颈有三层：底层每个 primitive 的梯度要跨 tile 用 atomic_add 归约，冲突严重、GPU 利用率低；中层百万级 primitive 无序追加在数组尾部，空间局部性差导致 cache miss 与 warp divergence；算法层用 view-space position gradient 幅值判断 densify，既无法区分欠重建与只是没收敛，又被周期性 opacity reset 制造的瞬态大梯度污染。

**方法详解**

底层改成“一 warp 一 tile”的 warp-based raster：每线程循环处理多个像素，先做线程内归约，再只做一次 warp 级归约，把每 tile 的 warp reduction 从 warp 数降到 1。这带来明显的寄存器压力，第一招是 scanline 算法：把 2D Gaussian 指数沿扫描线分解为 Basic + Linear·j + Quad·j²，系数每条扫描线只算一次、后续像素增量更新，每像素变量从 7 个降到 3 个、乘法从 9 次降到 3 次。第二招是分层混合精度：blending 中的 G、T、c 用 FP16（比 BF16 更适合迭代透射率），颜色与 opacity 梯度用 half2 打包使 warp reduction 次数减半，协方差则用“求最大指数、对齐尾数、整数 warp-reduce-add、重建”的整数化浮点归约保精度。中层引入 Morton（Z-order）编码，每 5 个 epoch 及每次 densify 后重排 primitive，每 128 个成 cluster 并建 AABB，在 cluster 粒度做视锥剔除与连续内存压缩，使稀疏梯度更新也按 cluster 而非按 primitive 生效。算法层用 opacity 梯度方差作为 densify 指标：C_i·Var = S_i − M_i²/C_i（S 为梯度平方和、M 为梯度和），低方差表示优化器意见一致只是未收敛、高方差表示单个 Gaussian 已无法表达局部几何。同时把硬 opacity reset 换成每 10 epoch 的 opacity decay（减半），并把 densify 间隔放宽到 5 epoch，等场景进入准稳态后再用方差做判断。

**实验与结果**

- 相对原始 3DGS 训练加速最高 13.4×、primitive 数减少最高 5.8×，质量相当或更好
- Mip-NeRF 360 上 LiteGS-quality PSNR 28.25、515 s，3DGS-MCMC 28.08、3142 s（约 6× 加速且 +0.17 dB）
- 比当时最快的轻量方案 Mini-Splatting v2 快 1.4×（Mip-NeRF 360 145 s vs 214 s）
- garden-5728k 上 forward 6.81→3.01 ms、backward 9.28→6.93 ms（相对 tensor-core 方案），相对原始 atomic raster 快 7–13×
- 去掉 Cluster-Cull-Compact 后 Mip-NeRF 360 训练从 515 s 增到 701 s（+36%），质量几乎不变

**创新点**

- 用一 warp 一 tile 加 scanline 二次型增量与分层混合精度，把梯度归约从多 warp 降到单 warp，属算子级的实质重构而非换库
- 把实时渲染的 Cluster-Cull-Compact 范式用 Morton 码搬进 3DGS 动态训练循环，并让稀疏更新按 cluster 对齐内存
- 提出 opacity 梯度方差作为 densify 判据替代有歧义的梯度幅值，并配 opacity decay 取代硬 reset（Mip-NeRF 360 上 PSNR 27.13→28.12）

**局限与风险**

- 全部实验限于静态场景与单张 RTX 3090，未验证动态、大场景与多卡扩展
- Morton 排序只看 primitive 中心，忽略尺寸与各向异性（作者自列为未来工作）；densify 超参按三种参数规模分别设定
- 整数化 warp-reduce 依赖 Ampere 及更新架构的整数归约指令，跨厂商与旧卡的可移植性及实际收益未评估

**可复现性**

- 代码/项目页：https://github.com/MooreThreads/LiteGS
- 全文证据：FULL（L0，48,625 字符）
- 首发提交日 2025-03-03（本批为 `replace` 再公告）


## 三、完整 7 维表

见 [papers/daily/backfill-1201/7dim-table.md](../papers/daily/backfill-1201/7dim-table.md)。

