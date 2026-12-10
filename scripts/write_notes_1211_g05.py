# -*- coding: utf-8 -*-
"""生成 data/notes_digest_1211_g05.json（g05 批次原子笔记素材）。"""
import json, os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "data", "notes_digest_1211_g05.json")

papers = []

# ---------------- 1 ----------------
papers.append({
 "id": "2612.14280",
 "zh": "LoFA-T2T2M：以纯语言格式对齐实现可控文本驱动动作生成",
 "slug": "lofa-action-language-t2m",
 "one": "用「think 块 → 16 维可读 Action Language → 扩散执行器」替代黑盒 VAE token，在 HumanML3D 上取得 FID 0.143（MG-MotionLLM 0.303、MotionGPT 0.232），R-Precision Top-1 0.514。",
 "problem": "文本到动作生成长期被退化为「文本嵌入 → 动作 token/latent」的浅层映射：语言是离散组合的符号空间，动作是连续受物理约束的空间，二者之间缺少中间解释层，导致高层语义连贯性与物理合理性都难保证。过程不可解释，用户既看不到「为什么这句提示词变成这段动作」，也无法编辑中间量，只能反复改输入描述或接受模型给的结果。已有 LLM 方法虽用语言做规划，但下游渲染器无结构化约束，脚本与物理执行之间仍是断开的。作者希望把生成重写为语言域内可读、可改、可推理的编译过程，再交给物理执行器落地。",
 "method": "整体是三段式「think → plan → act」。①Thinking stage：LLM 生成 think 块，含四个认知步骤——Narrative Decomposition（把「一个人开心地跳舞」这类粗略描述拆成肢体级描述，训练数据直接用 MG-MotionLLM 的 Motion Scripts 对齐）、Kinematic Motion Analysis（用 Action Language 的词汇写动作伪代码，指名具体关节与目标位置）、representative poses（给出起始/高潮/收束的幅度与核心关节最大伸展和空间限位）、Change Trends（总结全局速度与节奏趋势）。②Planning stage：Action Language 是 16 维可解释运动描述子——核心脊柱 2 维（颈相对骨盆的侧向/前后距离）、上肢 6 维（左右手相对肩的 XYZ）、下肢 6 维（左右脚相对髋的 XYZ）、环境接触 2 维（双脚到地垂直距离），取自 PoseScript。连续值在 HumanML3D 上用 K-Means 量化，最频繁簇中心作中性基线，其余按簇边界映射为每特征 3–8 个定性等级（far/close/high/low），以免人工阈值造成类别倾斜；再用数值软边界（迟滞）+ 三帧确认抑制阈值附近抖动。输出采用事件驱动稀疏表示，只在状态切换时产生 token，解码时按上一帧值填充即可恢复 16×T 矩阵，等价无损且省上下文。LLM 用 Qwen3-0.6B（词表扩 55 个动作 token），LLaMA-Factory 全参 SFT（LR 1e-4、cosine、bs 128、15 epoch、2×A100 80GB），多任务输入含 text-to-motion（0/1/2/3 个 think 步骤组合）、motion-to-text、motion completion；再用 GRPO（LR 5e-5、0.5 epoch、冻结执行器）对齐动作空间，每 prompt 采 3 个候选由冻结 MEE 转动作、按与 GT 的 MSE 打分，奖励用 1000 次 rollout 统计做 min-max 归一化。③Motion Execution Engine：基于 Light-T2M 的 patch 下采样 + 双向 Mamba 全局时序建模，另加 in-frame Transformer（24 个拓扑 token = 22 关节 token + root token + 4 维足-地接触 token；1 层 4 头、d=128），让 Mamba 只管帧间、Transformer 只管帧内关节协调。Bridging Network 先用轻量网络从 16D 离散表示直接回归 263D 粗动作先验（膨胀 1D 卷积 + 解码器），再把先验与 FiLM 参数作为只读引导注入主网络。融合不拼接而用残差：Δ_fused = MLP_cons(MLP1(c_16D) ⊕ MLP2(c_text) ⊕ MLP3(c_coarse))，再以残差加到被 FiLM 调制后的运动特征上，使 Action Language 管结构边界、文本调风格、先验保物理连续。MEE 训练 LR 4e-4、bs 2048、600 epoch，保留 FID 最优 5 个检查点。",
 "results": [
  "HumanML3D 生成：FID 0.143，优于 CoMo 0.262、MotionGPT 0.232、MG-MotionLLM 0.303（但高于非 LLM 的 Light-T2M 0.040、MoMask 0.045）；R-Precision Top-1/2/3 = 0.514/0.704/0.798，Diversity 9.742。",
  "HumanML3D 动作描述（captioning）：R-Precision 0.610/0.903（Top-1/Top-3）、MM-Dist 2.564、BertScore 40.6，全面优于 MotionGPT（0.543/0.827、2.821、32.4）与 MG-MotionLLM（0.592/0.866、2.581、36.7）。",
  "KIT-ML 跨数据集：仅文本的 MEE（Text-Only）FID 0.158，优于 MoMask 等连续基线；因沿用 MG-MotionLLM 的文本，全流程未在 KIT-ML 上完整评估。",
  "消融（HumanML3D）：去掉 think 后 FID 0.213、R-Precision 0.481；用 26 维 Action Language 为 0.182；把残差融合换成直接拼接 FID 0.442 且训练震荡不收敛；给 GT 16D Action Language 时 MEE 重构 FID 0.026。",
  "用户研究：22 人、40 段视频（20 段 HumanML3D 测试 + 10 段 GotoZero 零样本 + 10 段编辑样本），1–3 分制，编辑任务优势最明显（MotionGPT 因不支持编辑被排除）。"
 ],
 "contrib": [
  "把 text-to-motion 重构成「语言→语言」编译过程，think 块把空间轨迹、关键帧状态与因果动态显式写出，用户可改中间变量（如把脚的状态等级从 2 改为 1）并回灌 LLM 重新生成。",
  "用 16 维可读 Action Language 取代 VAE 隐码本：只保留 16 个相对空间量（脊柱/上下肢/接触），配合数据驱动 K-Means 量化与事件稀疏编码，兼顾可读性与 token 预算。",
  "语义规划（LLM）与物理执行（扩散 + 双向 Mamba + 帧内 Transformer）显式解耦，并用粗 263D 先验 + FiLM 只读引导 + 残差多模态融合把约束锚定在生成起点。",
  "同一显式表示还提升了动作理解与描述（captioning 上 R-Precision/BertScore 全领先），说明可读中间表示是双向接口。"
 ],
 "limits": "生成保真度仍明显落后于不用 LLM 的强基线（FID 0.143 vs Light-T2M 0.040、MoMask 0.045），可解释性换取了质量代价。16 维表示只覆盖 16 个相对量、省掉肘膝等中间关节，像「鼓掌时两手同层」这类细节纯 Action Language 表达不出，必须靠文本补；量化级数与边界耦合 HumanML3D 分布，跨数据集与手部/全身精细动作未验证。编辑增益主要来自用户研究与定性图，缺系统化的编辑精度量化指标。",
 "relation": "新增，库内未见同题；与库内 text-to-motion 条目（2612.00865 ManyBody、2612.07664 MotionEVA）同赛道，但那两条走物理/流式 VAE，本篇用可编辑 Action Language 取代隐码本。",
 "repro": "论文仅声明 CC BY 4.0 与作者联系方式，未声明代码或权重发布。数据为公开 HumanML3D（14,616 段 / 44,970 条文本）与 KIT-ML（3,911 段 / 6,278 条文本）；硬件：SFT 用 2×A100 80GB，MEE 需 bs 2048 训练 600 epoch，推理硬件未声明。",
 "action": "可作为「LLM 规划 + 可编辑中间表示 + 扩散执行」的范式参考；若考虑落地，重点借鉴 16 维定义与量化/稀疏化流程，并正视其与非生成式 SOTA 的 FID 差距。",
 "tags": ["text-to-motion", "action-language", "chain-of-thought", "diffusion-executor", "editability", "humanml3d"]
})

# ---------------- 2 ----------------
papers.append({
 "id": "2612.14477",
 "zh": "HeteroGS：面向边缘设备的 GPU–DLA 异构 3D 高斯泼溅实时加速",
 "slug": "heterogs-gpu-dla-edge-3dgs",
 "one": "在 Jetson AGX Orin 上用 0.5× 光栅化 + DLA 异步超分 + 两阶段剪枝，把 3DGS 端到端吞吐从 54 FPS 提到 108 FPS，较 LightGaussian 最高 2.76×（Deep Blending，PSNR 仅降 0.28 dB）。",
 "problem": "3DGS 用百万级显式高斯基元实现实时新视角合成，但部署到嵌入式平台时受算力、显存带宽与功耗三重限制。主要瓶颈在光栅化：每个被投影高斯覆盖的所有像素都要按深度做顺序 alpha 混合，分辨率一升，像素级混合次数与带宽开销迅速失控。已有加速方法要么剪枝（LightGaussian、PUP-GS）、要么优化渲染器，但全部只压 GPU，把 Jetson SoC 上独立的 DLA 完全闲置。真正把负载分给 DLA 还有三个工程障碍：常见 SR 网络的插值/sigmoid/分组卷积在 DLA 上会回退 GPU，0.5× 渲染与 bicubic 下采样之间存在降质域差，GPU↔DLA 拷贝会把分载收益吃回去。",
 "method": "整条流水线把渲染切给 GPU、超分切给 DLA。①低层渲染器重写：绕过 PyTorch 直接调 CUDA kernel，把框架开销从占总 GPU 时间 18.9% 降到 0.0%，光栅化占比升到 77.2%；几何/bin/image 三块中间缓冲在初始化时各预分配 512 MB 替代逐帧 cudaMalloc/cudaFree；渲染目标分配为 cuDLA 注册缓冲，为后续零拷贝做准备。②低分辨率光栅化 + 两阶段剪枝：分辨率降 0.5×，像素数减 4 倍，alpha 混合负载同比减少；Stage 1 仅在投影半径 r_i ≤ τ_r 且不透明度 α_i < τ_s 时剔除（τ_r=3.0、τ_s=0.5），专门针对又小又近透明的高斯；Stage 2 用绝对不透明度阈值 τ_a（0.005 或 0.05）把近透明高斯无条件剔除，两个判断都在投影后的预处理 kernel 里做，被剔的基元不进入 tile 分配、不产生排序与混合成本。③DLA 原生超分网络：只允许 3×3 Conv + ReLU（bilinear 插值、sigmoid、分组卷积在 DLA 上要么不支持要么极慢）；GPU 侧 CUDA 预处理做 PixelUnshuffle(s=2) 把 3×H×W 折成 12×H/2×W/2，INT8 量化 x̂=⌊clamp(x,0,1)·127.45⌋；DLA 跑 4 层 64 通道 Conv3×3+ReLU，再一层 Conv3×3 扩通道供 PixelShuffle(×4)，输出 Î_HR=clamp(PixelShuffle(f(x′),4)+↑2(I_LR),0,1)，上采样、残差与 clamp 都在 GPU 轻量后处理核里完成，保证 DLA 端零回退。训练时每块用 5 分支 RepBlock（3×3、1×1、1×1→3×3、3×3→1×1、identity），部署时结构重参数化成单个 3×3 Conv，数学等价、零质量损失。④域匹配训练：LR 训练图不用 bicubic，而用 Mipmap-GS 在 0.5× 下渲出的抗锯齿图，让 SR 学到的正是本流水线的降质分布（普通 3DGS 低分辨率优化会出现针状伪影）。⑤异构异步流水线：渲染目标作为 cuDLA 注册缓冲，GPU 直接写入、DLA 从同一物理地址读，取消设备间拷贝；专用 DLA 工作线程用非阻塞 cudlaSubmitTask 提交（API 开销 110.016 μs），使 GPU 画第 N+1 帧与 DLA 超分第 N 帧完全重叠；32 槽环形缓冲 + CUDA event 滑窗同步（i_GPU − i_DLA < W，W=32）防止 GPU 覆盖未被消费的帧。",
 "results": [
  "Tanks & Temples：无剪枝 76.05 FPS / 23.68 dB（LightGaussian 57.57 / 23.67，即 1.32×）；高剪枝 141.60 FPS / 21.49 dB（2.46×，PSNR 代价 2.18 dB）；PUP-GS 118.72 FPS / 22.48 dB。",
  "Deep Blending：无剪枝 74.75 FPS / 29.21 dB（LightGaussian 38.34 / 29.34，1.95×）；高剪枝 105.69 FPS / 29.06 dB（2.76×，仅 −0.28 dB）。",
  "Mip-NeRF 360：无剪枝 69.64 FPS / 26.54 dB（3DGS 18.02 FPS / 27.63 dB，3.86×）；高剪枝 100.23 FPS / 25.12 dB，比 PUP-GS 快 1.67× 但 PSNR 低 1.94 dB；掉点集中在 Bonsai、Kitchen 等细结构室内场景。",
  "能效：Tanks & Temples Train 上 1.0× 为 54.0 FPS / 38.77 W / 1.39 FPS·W⁻¹，0.5×+DLA 为 107.9 FPS / 36.09 W / 2.99 FPS·W⁻¹（能效 2.15×，吞吐 2× 同时降功耗）；同帧率匹配下低层渲染器比 PyTorch 参考平均降功耗 32.1%，J/frame 改善 1.5×。",
  "剪枝参数扫描（Deep Blending）：τ_a 从 0.005 提到 0.05，DrJohnson 77.0→96.2 FPS（PSNR 28.69→28.57，−0.12 dB；相对不做剪枝的 70.0 FPS 提升 37.4%），Playroom 84.0→115.2 FPS（−0.15 dB）；单纯放大半径阈值到 15.0 只掉到 27.58 dB 而无对应收益，说明绝对不透明度阈值才是有效杠杆。"
 ],
 "contrib": [
  "把 Jetson 上闲置的 DLA 与 GPU 组成异构渲染流水线：GPU 0.5× 光栅化省 4× 像素，DLA 异步超分把推理延迟藏进下一帧光栅化时间。",
  "DLA 兼容的 SR 设计：全 3×3 Conv + ReLU、RepVGG 结构重参数化、INT8 量化，并把 PixelShuffle/上采样/残差搬到 GPU 后处理核，实现 DLA 端零回退。",
  "用 Mipmap-GS 生成 0.5× 抗锯齿训练图做域匹配，消除「渲染降采样 ≠ bicubic 降采样」的域差。",
  "零拷贝 cuDLA 缓冲 + 32 槽滑窗异步 + 低层渲染器重构，把跨处理器通信与框架开销从关键路径移除，并同时报告 FPS/W 等能效指标。"
 ],
 "limits": "超分网络按场景训练，未见场景需重训（作者自陈）。最优剪枝阈值随场景变化，缺自适应选择机制，需人工扫参数。0.5× 光栅化在细结构室内场景走样明显，高剪枝档 PSNR 已掉到 21.49 dB（Tanks），质量—速度权衡要按场景调。仅在 Jetson AGX Orin 单平台验证，未涉及其它 SoC 的 DLA 指令集差异。",
 "relation": "新增，库内未见同题；与库内边缘端 3DGS 条目（2610.09821 Efficient 3D Gaussian Head Avatars for Edge Devices）互补：那篇压模型规模，这篇压光栅化与硬件流水线。",
 "repro": "未声明代码/权重发布。硬件明确：NVIDIA Jetson AGX Orin 64GB（12 核 ARM CPU、2048 核 Ampere GPU、2 个 DLA 核），用 jetson_clocks 固定频率、tegrastats 测板级功耗。数据为公开 Tanks & Temples、Deep Blending、Mip-NeRF 360；SR 训练对需用 Mipmap-GS 逐场景生成。",
 "action": "若做 XR 一体机/边缘渲染，这套 DLA 卸载 + 零拷贝 + 滑窗同步是可直接复用的工程模板；评估时注意其 SR 每场景重训与剪枝阈值人工调的成本。",
 "tags": ["3d-gaussian-splatting", "edge-device", "jetson-orin", "dla", "super-resolution", "real-time-rendering"]
})

# ---------------- 3 ----------------
papers.append({
 "id": "2612.14494",
 "zh": "同姿态、不同零件：用语义引导的 SO(3) 等变池化对齐并规范化跨类别部分点云",
 "slug": "same-pose-different-pieces",
 "one": "仅用几何坐标、无需重叠或对应点，在 ShapeNetCore 部分观测下把跨实例成对配准的中位旋转误差从 EquivReg 的 123.5° 降到 8.2°，Acc@15° 从 0.7% 提到 70.4%；单物体规范化中位误差 3.4°、Acc@15° 82.9%。",
 "problem": "主流 3D 配准假设两次观测来自同一几何体，但类别级位姿推理与抓取朝向迁移需要对齐不同实例，甚至跨类别：此时几何本身不同、部件结构不一致，点对应可能根本不存在，跨类别时「对应部件」也可能缺席。部分观测进一步恶化——视角差异大时两次观测可能几乎没有共享可见结构，而相似视角下可见的也可能是不同部件。已有等变配准方法（EquivReg）只保证旋转等变，不保证跨实例一致性，在部分观测下会从 5.7° 崩到 123.5°。规范化方法要么不用可得的 GT 朝向、要么需要类别标签或按类别分模型，类别无关的部分观测规范化仍是空白。作者要在任意 SO(3) 旋转、仅几何坐标（可加几何法向）下同时解决跨实例成对配准与单物体规范化。",
 "method": "方法核心是「语义说清看到了什么，等变几何说清它朝哪」，再用同一个闭式求解器统一成对与规范化两种用法。①问题设定：每个观测独立去均值、按 95 分位点-质心距离各向同性缩放（保 SO(3) 等变）；成对目标求 R_AB=R_B R_A^T，规范化目标求绝对 R；不要求逐点对应、重叠区域或共享语义部件。②语义分支：把每个训练物体多视角渲染并抽 DINOv2 描述子（d=1024），反投影到可见表面点后按视角平均，得逐点目标 D^gt；用 Point Transformer V3 g_φ 从几何直接回归 D(X)，损失 L_sem=(1/N)Σ_i[1−cos(D_i,D_i^gt)+λ‖D_i−D_i^gt‖²₂]。训练时施加随机 SO(3) 旋转并混合完整/部分观测，使描述子近似旋转不变、关联「结构是什么」而非「当前怎么摆」；推理阶段完全不需要图像或 DINOv2。③几何分支：基于 Vector Neurons 的 SO(3) 等变编码器（沿用 EquivReg 设计）保留逐点向量特征 V∈R^{N×C×3}，满足 f_θ(XR^T)=f_θ(X)R^T；并把表面法向（按观测质心定向）作为额外等变通道与坐标拼接输入，这是相对 EquivReg 的增量。④语义引导等变池化（SGE）：共享 MLP h_ψ 逐点把语义描述子映射成每通道 C 个非负权重 w_i=softplus(h_ψ(D_i))，按通道归一化 w̄_{i,c}=w_{i,c}/Σ_j w_{j,c}，再聚合 F_c=Σ_i w̄_{i,c}V_{i,c}∈R³，堆成 F∈R^{C×3}。论文给出证明：权重旋转不变时，标量加权不破坏 VN 的等变性，故 F(XR^T)≈F(X)R^T；与 EquivReg 的 mean pooling 相比，语义决定「哪些局部结构参与全局朝向」，这对不同可见结构的跨实例部分观测尤其关键。⑤旋转恢复：对 F_A、F_B 解正交 Procrustes（Kabsch–Umeyama 闭式、可微），无需对应点、迭代优化或额外位姿回归头。⑥两种用法共用同一编码器：成对 R_AB=P(F(X_A),F(X_B))；规范化引入跨实例跨类别共享的可学习规范特征参考 F*∈R^{C×3}，R_A=P(F*,F(X_A))，它与编码器联合优化、由 GT 绝对旋转锚定到数据集规范朝向，因此单个物体一次前向即可得绝对位姿，相对位姿再复合。⑦训练：先训语义预测器并冻结；再联合优化 VN 编码器、语义加权网络与 F*，用测地旋转损失（成对用相对、规范化用绝对）；完整与部分各训一个类别无关模型，跨类别再用混合类别成对训练，附录含歧义感知的损失截断。",
 "results": [
  "部分观测成对配准（ShapeNetCore，10,380 对同类别实例、各自独立旋转）：宏中位 8.2°、Acc@15° 70.4%，EquivReg 从完整物体的 5.7°/80.3% 崩到 123.5°/0.7%（中位误差降约 15×）。",
  "部分观测规范化（20,760 个单物体观测）：3.4°、Acc@15° 82.9%；最强基线 SE3-Pose 中位 25.4°，SE(3)-eSCOPE 的 Acc@15° 只有 50.1%（中位 60.4°）。",
  "跨类别（5,500 对、55 个类别组合）：混合类别训练把宏中位从 73.1°→2.4°（完整）、70.8°→9.9°（部分），同类别性能几乎不掉（完整 2.2° vs 2.3°，部分 8.2° vs 9.7°）；规范化复合在 ShapeNet 跨类别部分对上是 7.7°。",
  "视角分离鲁棒性（959 对、视角夹角 0°–180° 扫描）：两种用法中位误差变化 ≤1.2°、Acc@15° 变化 ≤6 点（>20° 后 ≤3 点），近乎对置视角下仍维持约 6° / 70%。",
  "零样本迁移 OmniObject3D 真实扫描（850 对、7 类别）：成对完整 5.7°/79.4%@15°（EquivReg 34.5°/47.0%），成对部分 21.8°/49.2%；规范化完整 4.6°/88.2%，部分 9.8°/64.0%（SE3-Pose 部分 47.9°/15.7%）。",
  "消融（完整物体）：仅等变 + mean pooling 宏 Acc@5/15/30 = 16.0/79.0/83.9，仅语义 59.6/86.0/91.5，语义 + 等变（本方法）89.8/95.1/95.9，说明两支互补。"
 ],
 "contrib": [
  "首个面向「不同实例、含跨类别、部分-部分、任意 SO(3)、无重叠也无共享可见语义部件」的成对点云配准方法。",
  "从纯几何直接学近似旋转不变的 DINOv2 语义描述子（含空间上不连通的部分区域），并用语义权重驱动 SO(3) 等变池化，替代 EquivReg 的均值池化。",
  "可学习规范特征参考 F*：让单物体规范化复用同一闭式 Procrustes 求解器，既不需要位姿回归头，也不需要类别标签或分模型训练。",
  "配套 ShapeNetCore 完整/部分、跨类别与 OmniObject3D 零样本基准，并量化视角分离鲁棒性。"
 ],
 "limits": "几何本身歧义的场景（对称物体、缺乏显著结构的部分视角）下唯一 SO(3) 无法恢复，作者靠人工检查在训练前剔除歧义类别与不一致规范朝向的实例来回避该问题。真实扫描的部分观测在域偏移下仍显著退化（成对 21.8° vs 完整的 5.7°），且规范化在真实部分扫描上不如直接成对配准（34.8° vs 21.8°，见附录）。语义分支依赖 DINOv2 离线渲染目标与反投影管线，规范朝向定义依赖数据集的标注约定。",
 "relation": "新增，库内未见同题；与库内配准/SLAM 条目（2609.18893 SOL-SLAM、2610.29647 2D 点云配准）设定相反——那些假设同一几何的低重叠配准，这篇做不同实例的类别级朝向对齐。",
 "repro": "论文给出项目页 https://royamoyal.github.io/SamePoseDifferentPieces ；未明确声明代码随论文发布。数据公开：ShapeNetCore 11 个刚性类别，划分 10,449/1,384/2,076；OmniObject3D 170 个扫描、7 个共有类别；部分观测按随机相机（FOV 45°–70°）渲染、每物体 2,048 个可见点。训练硬件未声明。",
 "action": "类别级位姿估计与抓取朝向迁移可直接复用「SGE 池化 + Procrustes 求解 + 可学习 F*」的组合；接入自有数据前需先做对称/歧义实例筛选，否则指标会被不可解样本拉垮。",
 "tags": ["point-cloud-registration", "so3-equivariance", "cross-category", "canonicalization", "semantic-pooling", "procrustes"]
})

# ---------------- 4 ----------------
papers.append({
 "id": "2612.14607",
 "zh": "SpatialRT：面向逼真具身仿真的 200 倍以上加速",
 "slug": "spatialrt-cuda-embodied-sim",
 "one": "纯 CUDA 渲染引擎把物理与视觉渲染解耦，单张 RTX 4090 上支撑 65,535 个并行世界与 1.01M FPS（0.08 MiB/环境），较复杂场景仿真器加速 208×–2,466×。",
 "problem": "训练通用具身智能体需要在同一物理世界里做操作、足式运动、室内导航与 3D 飞行的大规模闭环交互，而现有仿真器把物理引擎与重型图形管线绑死：一打开逼真相机，单 GPU 并发就从数万世界坍缩到约 1,000（约 50K FPS），在 headless 数据中心 GPU 上更掉到几十到几百 FPS、每实例 >18 GiB。第二个后果是世界碎片化：受显存墙限制，室内套件止于房间墙、城市仿真只有空心立面，无法同时容纳可进入的室内与城市级室外。相机位姿依赖不断更新的策略动作，观测无法离线预渲染，因此视觉合成成为在线学习的关键路径瓶颈。作者要一个与物理后端完全解耦、不用图形 API、场景显存 O(1) 的渲染算子。",
 "method": "①解耦：任意物理后端（GPU-PhysX 5、MuJoCo、UE5 Chaos、AirSim）独立演进接触与刚体动力学，只把紧凑位姿张量 T∈R^{N×L×7} 写进 GPU 显存；SpatialRT 把静态建筑与全局光照（10⁵–10⁸ 三角面）一次性固定在共享显存，动态连杆/物体/门/同伴智能体每世界仅 10²–10⁴ 三角面。②离线烘焙：任意度量 3D 源（UE5.8.2 世界、Isaac/RoboLab USD、Unity/CARLA、CAD、LiDAR-RGB 扫描）在 2–6 秒内编译成只读场景缓存：一个 360° sRGB + 径向度量深度探针的 3D 网格（含烘焙 GI 与遮挡几何），加 ESDF 与水密碰撞网格供亚毫秒 GPU 接触/障碍查询；缓存共享 → 静态显存 O(1)。③运行期合成：全部在 4 个融合 CUDA kernel（405 KiB 二进制，sm_80/sm_89）里跑，挂在训练进程的 PyTorch cudaStream 上，零链接 OpenGL/Vulkan/Hydra/UE5 RHI。每步把动态顶点从 T 变换、按双光半球 PBR + ACES 着色、分箱到 16×16 tile；每个 tile 的 Thread 0 通过共享内存广播最近 3 个可见性一致的探针，每个像素线程对这 3 个探针对球面深度做展开 5 步定点求交，恢复连续 6-DoF 视差深度 Z_s 并按匹配方向 ω_j 混合颜色 I_s=Σw_jC_j(ω_j)/Σw_j（距离与深度残差权重保门口/拐角锐边）。④寄存器级度量深度融合：Z*=min(Z_s,Z_d)，I*=I_d 若 Z_d<Z_s，否则 σI_s（σ 把接触软阴影投到静态面上），实现精确 3D 互遮挡（机器人可被墙挡住、同伴可见、腕部相机有真实视差），并把每环境静态显存开销降到零；结果以 FP16 RGB-D 直接写入 tensor.data_ptr()，无中间 framebuffer、无 CPU 往返、无 per-world 图形分配。⑤两行 Python 接入：适配器在实例化前剥掉宿主图形管线分配、自动抽取 USD/URDF 关节网格、把批 CUDA RGB-D 写入原生观测缓冲，使 1B–6B VLA/WAM 能与多百万三角面场景同进程共存于 80 GiB GPU。测试时策略零样本部署到原生 UE5.8.2（Vulkan 实时渲染 + Chaos 复杂网格碰撞，SpatialRT 完全关闭），操作任务另用 500 Hz 局部 PhysX/MuJoCo 协同仿真。⑥SpatialWorld：UE5.8.2 内 661 个设计师两层室内模板（15 类商业场所、0.44 cm 门净空阈值）→ 15,408 个平面/材质/光照变体（446 种凸包可抓物、28 类）→ 6,991 栋城市建筑的语义店面与轮廓对齐，凿出 50,202 个可进入门洞、17,288 个两层室内场地、2,069,744 个交互刚体；57–84.5 ms 运行时结构编辑 + 确定性回滚；四路零泄漏城市分区（Train / Val-Seen / Val-Unseen-Layout / 空间缓冲的 Test-Unseen-District）；发布 3,600 episode 的 SpatialWorld-Bench 与合并 Matterport3D 72 栋、InternScenes、OpenFlyV2 的 SceneCapsule。",
 "results": [
  "并发与吞吐：65,535 世界 @80²（静态+ESDF）达 1.01M FPS（RTX 4090）/ 543.8K FPS（A800），0.08 MiB/环境，较工作站峰值 1,024 世界高 64×；11 个关节机器人 @128² 时 8,192 世界 405.9K FPS、65,535 世界 220.1K FPS（A800）。同表对比 Isaac Sim 1,024 环境 / 4,847 FPS、Habitat-Sim 7,552 FPS、UE5.8.2 单进程 408 FPS、MuJoCo 2,181 FPS。",
  "与原生 UE5.8.2 的等价性：同 6-DoF 位姿下离探针门口 PSNR 38.23 dB（SSIM 0.9682），公里级航拍深度 MAE 0.357 m，玻璃/天空/门口零 floater；GPU ESDF 碰撞查询与 UE5 复杂网格扫掠一致率 99.69%（室内 2 cm）/ 99.77%（3D 航拍 25 cm）；MuJoCo 与 GPU-PhysX 抓取轨迹差 2.90 mm，对 500 Hz UE5 协同仿真差 0.13–0.65 mm。",
  "集群在线学习：48×A800 上 893K FPS（较原生 UE5 378×）、总加速 342×–1,427×；1.10B OpenFlyV2 AeroBrain-1B rollout 501.6K FPS（仿真加速 397.7×）；端到端在线 RL 与交互式 DAgger 提速 41.3×–140.9×（Matterport3D R2R-CE 72 栋、20.24M 三角面、10,819 条指令：48.0 h → 69.7 min）。",
  "策略迁移：摩擦抓取 75.0%，街到大厅足式运动 75.0%（2.8 min 训练）；R2R-CE 1,839 个 Val-Unseen episode 上 SPL 0.222 vs 纯 R2R Habitat CMA 0.220（SR 23.9% vs 24.0%），导航误差低 1.53 m（6.07 vs 7.60）；零样本进原生 UE5.8.2 Vulkan+Chaos 的 88 个分层 episode 上 SR 28.4%（25/88）、OSR 37.5%、SPL 0.255。",
  "6B 世界-动作模型同驻 80 GiB headless GPU 后训练：多帧渲染 5.6×、rollout 2.4×、耦合训练 3.3×（摘要另述 3.29×）；1.10B OpenFlyV2 未见场景真机 UE5 上 SR 80.0%、碰撞 0.0%，3D 峡谷飞行 93.8% 无碰撞。"
 ],
 "contrib": [
  "物理-渲染解耦的四 kernel 纯 CUDA 算子：2–6 秒烘焙、免训练、无 floater、精确多智能体 3D 遮挡，两行 Python 接入存量仿真器，把逼真视觉并发拉到 state-only 物理的量级。",
  "O(1) 共享场景缓存打破 city-to-interior 共存的显存墙，配套建成并发布 SpatialWorld（17,288 个可进入两层室内、50,202 个自动门、2.07M+ 可抓物）与 3,600 episode 零泄漏基准。",
  "单 GPU 208×–2,466×、集群 342×–1,427× 仿真加速，并让端到端在线 RL/DAgger 提速 41.3×–140.9×，可在训练卡上与十亿参数模型同驻。",
  "同一 runtime 统一摩擦抓取、足式运动、72 栋 R2R-CE 与十亿参数航拍后训练，并零样本部署进活体 UE5.8.2。"
 ],
 "limits": "设计上是刻意特化：静态几何与 GI 烘焙进缓存，因此结构可变场景（新开门洞、动态光照、可破坏物）只能靠 57–84.5 ms 重烘焙或探针近似，动态几何在寄存器内只合成 32 个共享三角面。深度来自 3 探针球面深度求交的近似，镜面/玻璃/大视差区域仍靠探针密度兜底。SpatialWorld 与 SceneCapsule 绑定 UE5.8.2 资产与商业引擎许可，复现门槛高。策略侧提升有限：R2R-CE SR 23.9% 仍与非解耦基线同量级，加速主要体现在基础设施吞吐而非策略能力。",
 "relation": "新增，库内未见同题；与库内世界模型/仿真条目（2611.33779 DuoWM、2609.26007 Skytopia）互补——那些做动作条件预测模型，这篇做闭环训练所需的观测合成基础设施。",
 "repro": "代码地址 https://github.com/xkqin/SpatialRT ；发布 SpatialWorld、SceneCapsule（Matterport3D 72 栋 / InternScenes / OpenFlyV2 场景缓存）与 3,600 episode 的 SpatialWorld-Bench 任务规范；硬件：RTX 4090、A800（单卡）与 48×A800 集群、80 GiB headless GPU，另需 UE5.8.2 原生工程做零样本验证。",
 "action": "若计划做大规模闭环训练或世界-动作模型后训练，这是基础设施级候选；采用前先核对自有场景能否转成度量 3D 源、以及 GPU 型号与 UE5 资产许可是否满足。",
 "tags": ["embodied-simulation", "cuda-rendering", "world-model-training", "concurrency", "sim-to-real", "city-scale"]
})

# ---------------- 5 ----------------
papers.append({
 "id": "2612.14907",
 "zh": "RectifiedSF：Mamba 融合的整流流点云场景流估计",
 "slug": "rectifiedsf-mamba-scene-flow",
 "one": "首个用于 LiDAR 场景流的 Rectified Flow 框架，仅用合成数据训练即在 KITTI_s/KITTI_o 上取得 SOTA EPE3D 0.0059 m / 0.0232 m，参数量 3.388 M、FLOPs 21.487 G，推理 154.58 ms。",
 "problem": "场景流估计要为相邻点云恢复逐点运动，核心障碍是跨帧对应歧义：LiDAR 稀疏、采样不规则、遮挡使可靠局部对应难以建立，相似几何区域易误匹配，遮挡区干脆没有对应。基于扩散的方法（DifFlow3D、DiffSF）用条件去噪做层次精修，但训练参考路径弯曲、更新方向随生成时间变化，少步推理的端点误差偏大；warping 式迭代精修则会把初始误差逐步累积到后续匹配。作者希望把估计表述为从噪声到目标流的连续概率输运，用直线参考路径 + 直接残差预测压低少步误差，同时保留遮挡与稀疏区域的鲁棒性。",
 "method": "①Rectified Flow 表述：v̄=dX^τ/dτ=v_θ(X^τ | PC1,PC2,τ)，τ∈[0,1)；训练时对每对噪声-目标样本线性插值构造直线路径 X^τ=(1−τ)X⁰+τX¹，目标速度 v_target=X¹−X⁰ 为与该对样本对应的常量速度。②中间状态抽样（仅训练）：X⁰=e~N(0,I)，X¹=Δflow_gt=flow_gt−flow_{l,n−1}，即相对上一轮估计的残差；把上一轮估计加回 X^τ 即得场景流空间中的参考路径，估计沿固定方向线性逼近真值。③动态生成时间采样：用均值与标准差随 epoch 线性变化的 logit-normal 采样——训练早期偏向小/中 τ 学粗运动，后期提高后段 τ 概率精修端点；作者对比 uniform、U 形 cosh（a=4）、固定 logit-normal（μ=−0.8、σ=0.8）后选此方案。④直接场景流残差预测：利用刚体结构——同一物体的 N_o 个点共享 R∈SO(3) 与 t∈R³，位移满足 f_i=(R−I)x_i+t，联合流集 M_rigid 只有至多 6 个自由度；因此不预测中间路径速度，而直接以残差为目标，把点间运动关系写进学习目标，在稀疏/噪声削弱单点对应时提供共享线索（输出维度与速度相同）。⑤动态引导条件：把中间状态当作粗残差，得粗流与 warp 坐标 x_i^τ=x_i+flow_coarse,i，在 warp 坐标上取 KNN，并以 SetConv（MLP + max pooling，注入生成时间嵌入 τ）得隐式几何条件；跨帧匹配条件来自 dynamic correlation——源点云每次按当前流 warp，特征/空间/运动对齐三路各取 16 邻域拼成 48 项做通道 max 池化，并随流估计更新。⑥特征提取：Mamba 分层编码器用 KNN 聚合与下采样，每层接双向 Mamba；点云无序，故每层前用 Hilbert（层 0–1，保全局空间连续与邻域一致）与 Z-order（层 2–3，位运算低开销保局部性）混合排序，编码 Encode(x,b,g)=(b≪k_bit)|φ⁻¹(⌊x/g⌋)，处理后回排原序；点数 8192/2048/512/256/64。⑦双分支 Mamba 预测器：空间序分支保留局部几何以区分相似特征的相邻不同物体，特征序分支按运动特征得分排序让线索跨空间邻域传播；标量权重 α 平衡两支、逐元素门 w_{l,n} 动态权衡上一隐状态与新匹配证据，双向扫描 O(N) 复杂度（对比稠密全局匹配 O(N²)）。⑧训练：FlyingThings3D 560 epoch、bs 4、2×RTX 3090、AdamW（β1=0.9、β2=0.999）、LR 1e-3 + CosineAnnealingLR；每层 4 轮精修、主结果 4 步推理。",
 "results": [
  "FlyingThings3D_s（19,640/3,824 对）：EPE3D 0.0087（DiffSF 0.0062、GMSF 0.0090、MSBRN 0.0150），Outliers3D 0.0211，Acc3DS 0.9887、Acc3DR 0.9961；比 MSBRN 降 42.0%。",
  "KITTI_s（142 对，仅合成训练、无微调）：EPE3D 0.0059、Outliers3D 0.0736、Acc3DS >99%，所有报告指标最优；比 MSBRN 降 46.4%，比 DiffSF 降 39.8% 且只用其 5.89% FLOPs、36.52% 参数。KITTI_o 上 EPE3D 0.0232，较 MSBRN 降 47.27%。",
  "Waymo Open（3DSFLabelling 伪标签协议）：EPE3D 0.0284 vs DifFlow3D 0.0317（降 10.41%），Acc3DS 0.9470、Acc3DR 0.9730、Outliers3D 0.1930；Argoverse EPE3D 0.0760（DifFlow3D 0.0830）。",
  "效率：8,192 点、单 RTX 3090 上 154.58 ms（DifFlow3D 229.7、MSBRN 221.1、RCP 2854.6 ms），FLOPs 21.487 G、参数 3.388 M。",
  "消融：特征序分支单独 EPE3D 0.0065 vs 空间序 0.0077，双分支 0.0059（KITTI_s）；把残差目标换成速度目标 FT3D_s 从 0.0087 恶化到 0.0134；双分支换 GRU 误差升 16.1%（FT3D_s）/35.6%（KITTI_s）；1 步 Rectified Flow 即可 0.0090 m，4 步更优，增到 8/16 步反因中间预测误差累积而变差。"
 ],
 "contrib": [
  "首次把 Rectified Flow 引入 LiDAR 场景流：直线参考路径 + 常量速度目标，使少步推理端点误差显著低于 VP 扩散（同目标系数下条件协方差 (1−s)²I < (1−s²)I）。",
  "用刚体 6-DoF 结构直接预测场景流残差而非中间路径速度，既对齐物理位移又给歧义区带来点间运动线索。",
  "动态引导条件随生成时间与当前流估计同步 warp，几何条件与跨帧匹配条件都随匹配状态自适应。",
  "双分支 Mamba + Hilbert/Z-order 混合曲线排序，以 O(N) 扫描替代 O(N²) 稠密全局匹配，实现 3.4 M 参数、155 ms 的低延迟，并保持跨数据集泛化。"
 ],
 "limits": "仍是两帧框架，长时间遮挡下的时序一致性有限（作者列为未来工作）。户外数据集（Waymo、Argoverse）依赖 3DSFLabelling 伪标签，无 GT 位姿时精度上限受伪标签质量约束，Argoverse 上 Acc3DS 仅 0.6250，跨域稳定性明显弱于 KITTI。推理步数需固定 4 步，1 步略差、8/16 步反而退化，说明步数策略并不自适应。合成到真实的差距仍在：FlyingThings3D 上 0.0087 不及 DiffSF 的 0.0062。",
 "relation": "新增，库内仅 2612.02196 FoundationFlow 同属场景流估计，但那条走零样本直接回归，此篇走生成式整流流精修，可作为「直接回归 vs 生成式精修」的对照。",
 "repro": "未声明代码发布。数据公开：FlyingThings3D（25,000 场景）、KITTI（200 训练/200 测试场景，无微调）、Waymo Open（158,081 训练 / 39,987 验证帧）、Argoverse（18 序列、450 对），伪标签用 3DSFLabelling；硬件 2×RTX 3090 训练、单 RTX 3090 测速。",
 "action": "需要低延迟车载/机器人 LiDAR 场景流时值得复现其「RF 残差表述 + 双分支 Mamba」；落地前先确认目标域的伪标签可得性，并接受两帧框架的时序上限。",
 "tags": ["scene-flow", "rectified-flow", "mamba", "lidar", "few-step-inference", "point-cloud"]
})

# ---------------- 6 ----------------
papers.append({
 "id": "2612.15008",
 "zh": "AMODE：面向高效视觉世界模型的行动锚定运动分解",
 "slug": "amode-motion-decomposition-world-model",
 "one": "把 TSSM 世界模型隐状态分解为内容锚点 + 动作驱动运动残差，在 hidden size 384（默认 512）下将 TWISTER 的 Atari100K 人类归一化均值从 162% 提到 178%、STORM 从 127% 提到 145%。",
 "problem": "Transformer 世界模型整体处理观测，连续帧高度冗余：反复编码几乎相同的静态内容，浪费容量与显存、拖慢想象 rollout。这种时间冗余还诱导模型偏向静态重建、对动作不敏感——不同动作给出被平均的相似未来，形成 transition collapse，削弱因果推理，使想象轨迹不足以支撑控制。同时，小的一步预测误差在长时 rollout 中累积漂移；而 Transformer 自注意力随序列长度二次增长、视觉 token 维度又高，使扩展到大模型或复杂环境在算力上不可行。作者要在不牺牲预测质量的前提下，把动力学建模压进低维运动子空间。",
 "method": "①动机：用 Shannon 熵度量 TWISTER 隐状态与其一阶差分，26 个 Atari100K 游戏上差分隐状态的熵显著低于原隐状态，说明差分去掉了共享静态内容、留下稀疏低熵运动信号。②分解假设：z_t=m_t+u_t（m 慢变内容、u 快变运动），‖m_{t+1}−m_t‖≤ρ；若运动增量谱衰减更快（Assumption 3），则同秩 r 下压缩运动增量不比压缩全隐状态更有损（Theorem 1，界为被丢弃的协方差尾能量 ∑_{i>r}λ_i），这为「只压运动残差」提供依据。③运动提取：阈值化后向差分 M_k(z_t,z_{t−k})=g_MoC(1(‖z_t−z_{t−k}‖₂>ε)⊙(z_t−z_{t−k}))，g_MoC 为轻量运动压缩器，ε 过滤数值噪声与弱编码波动，k 默认 1（增大 k 可抑制背景闪烁但降低时间局部性）。④运动动力学：TSSM（masked self-attention）以 stop-gradient 的过去运动序列与历史动作为条件预测下一步压缩运动 Δm_{t+1}=f_φ({M_k(sg(z_τ),sg(z_{τ−k}))},a_{1:t})；stop-gradient 阻止动力学损失把编码器拉向「易预测的静态外观」。⑤加性转移：Δz_{t+1}=g_MoL(Δm_{t+1})，ẑ_{t+1}=g_D(z_t+Δz_{t+1})，z_t 作为内容锚点保留全状态信息，运动只做增量。⑥动作锚定多样性正则（β_div=0.05，弱抗塌缩正则）：同一运动历史下换一个动作 ã_t，离散动作用 L_div^disc=E[max(0,sim(Δz,Δz̃))] 惩罚正余弦相似；连续动作用 L_div^cont=E[max(0,m(d_a)−d_z(Δz,Δz̃))]，其中 m(d_a)=m_max·tanh(d_a/τ) 随归一化动作距离增大，即动作越远要求运动差越大，近邻动作允许相似。⑦动作条件化多尺度时间判别器：D={D_ωi} 各自在长度 k_i 的隐子序列与对应 k_i 个动作上做 hinge 对抗（每步只采 m_i 个子序列以省算力），世界模型最小化 L_adv=−ΣE[D(ẑ,a)]；这既抑制多样性正则在语义上无意义的高方差，又约束长时 rollout 的动作-轨迹一致性。⑧配置：默认 hidden size 384（backbone 默认 512），Atari100K 26 游戏、DM Control 20 任务，5 seeds 平均。",
 "results": [
  "Atari100K 人类归一化得分：TWISTER 162%→178%（均值）、77%→89%（中位）、人类水平游戏数 12→13；STORM 127%→145%、58%→70%；TWISTER+AMODE 为全表最强（TWM+AMODE 110%/56%）。",
  "压缩鲁棒性：hidden 384 且无 AMODE 时 STORM 127%→73%、TWISTER 162%→92% 双双崩；有 AMODE 时 384 与 512 几乎持平（STORM 145% vs 150%，TWISTER 178% vs 182%），说明增益不是靠容量削减。",
  "DeepMind Visual Control Suite（20 任务）：STORM 728.7→753.7，TWISTER 801.8→832.9（中位 913.4 最佳）；对比 DreamerPro 770.9、DreamerV3 739.6、TD-MPC2 720.9。",
  "单游戏（相对各自基线）：TWISTER Alien 970→1602、Chopper Command 910→1765、Qbert 3197→5270；TWM Up N Down 15982→18255。",
  "消融（STORM 骨架）：仅运动分解 140%/67%，仅多样性正则+时间判别器 134%/64%，两者合用 145%/70%（原始 127%/58%）。",
  "效率：单张 H100 80GB、混合精度、64×64 输入下，AMODE 同时降低 STORM/TWISTER 的训练 FLOPs 与峰值显存，视觉 tokenizer 不变；同设置下 Δ-IRIS 因需把预测 token 解码回图像再进 actor-critic 而开销更高。"
 ],
 "contrib": [
  "指出 Transformer 世界模型的时间冗余是低效与 rollout 不稳的主因，并用隐状态/差分的熵测量给出实证。",
  "提出内容锚点 + 压缩运动残差的加性转移，使 TSSM 可在显著更小的 hidden size 下建模，且跨 TWM/STORM/TWISTER 三个骨架一致有效。",
  "给出 rank-r 压缩失真界（Theorem 1），证明在运动增量谱衰减更快时，压缩运动增量不劣于压缩全隐状态，为设计提供理论依据。",
  "用动作锚定多样性正则 + 动作条件化多尺度时间判别器缓解动作不敏感与长时漂移，两者互补（消融中单独与合用均有增益）。"
 ],
 "limits": "只在 TSSM 家族（TWM/STORM/TWISTER）上验证，未验证扩散式世界模型、连续时间动力学或大规模控制基础模型是否同样受益（作者自陈）。评测限于 Atari100K 与 DM Control 这类低维离散/简单连续控制，视觉真实感与 3D 场景未覆盖。多样性正则仍是弱启发式约束，理论上无法保证只作用于动作相关运动，作者仅以 NPC 密集环境（Alien、Ms. Pacman）不掉点作为经验证据。",
 "relation": "新增，库内未见同题；与库内世界模型条目（2611.33779 DuoWM、2609.26007 Skytopia）互补——那些关注动作条件化输入与场景，这篇关注动力学表示的冗余与压缩效率。",
 "repro": "未声明 AMODE 自身代码；三个 backbone 代码为公开外链（STORM github.com/weipu-zhang/STORM、TWISTER github.com/burchim/TWISTER、Δ-IRIS github.com/vmicheli/delta-iris）。数据为公开 Atari100K（26 游戏、10 万交互）与 DM Control。硬件：效率测量用单张 H100 80GB、混合精度、未开 gradient checkpointing；训练总卡数未在摘录中给出。",
 "action": "若在有限算力下训视觉世界模型，AMODE 是能直接插到现有 TSSM 上的低成本改动（先跑通对应 backbone 仓库再替换运动/内容分解与辅助损失）；跨出 TSSM 家族前需自行验证迁移性。",
 "tags": ["world-model", "tssm", "latent-decomposition", "action-sensitivity", "efficiency", "atari100k"]
})

# ---------------- 7 ----------------
papers.append({
 "id": "2612.15166",
 "zh": "Chord：以语义与实例分组统一高斯泼溅与点云预训练",
 "slug": "chord-gs-pointcloud-pretraining",
 "one": "共享编码器 + 高斯专用流联合预训练，可提示实例头在 8 个设置中 7 个领先（ScanNet 74.54 vs SNAP-C 69.80 IoU@1），开放词表分割 4 个基准全胜（ScanNet++ 35.60 vs Chorus 29.60 mIoU）。",
 "problem": "3D 场景编码器通常只吃高斯泼溅或只吃点云，图像基础模型的语义先验与 3D 实例标注也各自使用，缺少跨表示的联合预训练，导致同一场景在不同表示下特征不通用。图像蒸馏特征让「哪些样本属于同一物体」只能隐含在特征里，缺显式的实例分组监督。多数据集联合训练还带来标注口径冲突（什么算一个实例）与源差异（语言/视觉教师目标随源变化）。作者希望一个编码器同时从高斯与点云学语义和实例分组，且推理时任一表示单独可用、不依赖源标识或配对观测。",
 "method": "①编码器双流：公共流为 Point Transformer V3 分层骨干 + Utonia 的旋转位置编码，两种表示共用同一权重（位置必有，颜色/法向缺则置零）；高斯输入额外走高斯专用流（同分层设计、通道更少），复用公共流的高斯中心与池化分配，使两流 token 一一对应。②高斯残差读出：w_lt=σ(ψ_l([ĉ_lt;ĝ_lt]))，f_lt=c_lt+α_l·w_lt·φ_l(ĝ_lt)，φ_l 把高斯特征投影到公共维度、α_l 为可学习尺度、σ 为 sigmoid 门；点云输入时 f_lt=c_lt。公共特征 c_lt 继续流向下一层，头只看读出 f_lt；逐层读出拼接成逐点稠密描述 z_i，再进共享头 H_inst（mask 特征 m_i）与 H_h（语言/视觉特征 y_i^h）。③可提示实例预训练：点提示 j 选某样本 p_j 作种子，目标掩码 M_ij=1[k_i=k_{p_j}]（类无关），多数提示是单点，加背景点或框的提示共用同一目标。「细预测 + 粗修正」：查询 u_j 由种子 mask 特征 + 提示类型/位置嵌入构成，最深两层读出融合成粗上下文 token，经两路注意力更新得 u′_j 与 v′_tj；logit ℓ_ij=τcos(m_i,u_j)+b+ητcos(v′_{t(i)j},u′_j)，细项直接训稠密 mask 特征、粗项补场景上下文。损失为 BCE + Dice + focal，另有质量头回归预测掩码与目标的 IoU，用于推理时给不同提示的掩码排序。④跨视角实例一致：每样本编码弱视角（大 yaw + 小 roll/pitch）与强视角（全轴大旋转），对两视角都出现的实例最小化平均 mask 特征的余弦距离（GS 与 PC 各一次）。⑤图像特征：语言/视觉头回归离线提升到高斯上的 SigLIP2 与 DINOv3 特征（改自 VALA），余弦 + smooth-L1，语言头另加语义类对比损失。⑥GS→PC 分组迁移：点云没有逐点图像目标，用共享标注组转监督——语言特征按语义类聚合（可跨多把椅子），视觉特征按实例聚合；L_fixed,g^h=D(ȳ_P,g^h, t̄_G,g^h) 传教师特征，L_pred,g^h=D(ȳ_P,g^h, sg(ȳ_G,g^h)) 对齐模型自身 GS 输出并覆盖无存储目标的组；只需共享组身份，不需点到高斯对应。⑦异构源：17 个源（Syn4D、ARKitScenes、ScanNet/++、Matterport3D、HM3D、InteriorGS、HSSD、Hypersim、Replica、SAGE-10k、DL3DV、UrbanSyn、RealDriveSim、Paris-Lille-3D、WHU-Urban3D、FOR-instanceV2），各源只激活其数据支持的损失；源条件化只加在预测头（残差仿射 x↦x+γ_d⊙x+β_d），编码器从不接收源标识；训练时随机把 γ/β 置零，使同一头也学会无条件模式，推理用无条件 feed-forward。⑧训练：公共编码器由 Utonia 初始化，先以实例监督训编码器与实例头，再联合训所有头并逐步开启图像特征与 GS→PC 迁移。",
 "results": [
  "可提示实例分割（单前景点，IoU@1）：ScanNet 74.54（SNAP-C 69.80、Easy3D 69.34、Point-SAM 50.88）、ScanNet++ 56.41（44.69/44.55/13.39）、S3DIS crops 62.97 / full 61.87、KITTI-360 crops 70.85 / static full 42.67、Waymo single scan 76.33（SNAP-C 69.15）；仅 KITTI-360 single scan 落后 SNAP-C（77.28 vs 79.69），8 个设置赢 7 个。",
  "单树自动分割（FOR-instanceV2，29 场景 / 1,744 棵树）：F1 85.1 vs ForestFormer3D 84.0（召回 82.1 vs 76.9、精度 88.2 vs 92.5），森林仅占联合训练采样 4.8%，实例头只加 2.80 M 参数（对手查询解码器单件即 6.54 M）。",
  "开放词表语义分割（前景 mIoU）：ScanNet200 25.33、Matterport3D 21.57、ScanNet++ 35.60（Chorus 29.60，+6.00）、InteriorGS 24.90（Chorus 15.70），四个基准全胜；仅用三源训练的版本 ScanNet++ 已达 34.14（+4.54）。",
  "编码器迁移（SPFormer，val AP50）：ScanNet 80.38（Utonia 69.59、Volt-B 76.06、Chorus 75.69）、ScanNet200 49.20（47.02）、ScanNet++ 58.80（54.15）。",
  "数据高效语义分割（ScanNet）：20 个标注点/场景微调 76.5 vs Utonia 73.0，8 个有限标注设置中赢 7 个（+0.3–3.5%）；但有限场景数时仍不及 Utonia（1% 49.2 vs 49.4、5% 64.4 vs 70.4、10% 74.7 vs 76.1）。",
  "推理开销：ScanNet++ 上场景编码 1.45 s、每次点击解码 5.2 ms、自动分割（4,096 seeds）5.2 s（单 H100）；消融显示联合训练基本不损单项（语言 AP50 33.5/32.1 对应 GS/PC，仅训语言目标 33.5，仅训实例目标实例 49.7/52.3 对应完整 49.8/52.0）。"
 ],
 "contrib": [
  "公共流 + 高斯专用流的双流编码器：同一权重吃高斯泼溅或点云，推理时任一表示单独可用，不依赖源标识。",
  "把「可提示实例掩码」当显式预训练任务，与图像基础模型的语言/视觉特征联合优化，使语义与实例分组互相受益而非互相竞争。",
  "GS→PC 分组迁移：用共享语义类/实例组的均值做固定与预测双目标，绕开点到高斯一一对应，让无图像目标的点云也能学到教师特征。",
  "源条件化只放头上且训练时可丢弃，兼顾 17 源标注口径差异与无条件推理；证据显示特征可迁移到实例分割、功能部件分割与 3D 视觉语言理解，并具旋转鲁棒性（随机 3D 旋转下同实例检索 R@1 至少 +31.8%）。"
 ],
 "limits": "预计算并存储提升后的图像特征随训练数据增长成本上升（作者自陈）；多数据集「什么算一个实例」的口径差异仍在，且当前预训练缺对象与部件的一致标签（只到对象级），共享数据引擎与部件级监督仍待补。只覆盖点云与高斯泼溅两种表示，其它 3D 格式未验证。有限场景数（1–5%）时不及 Utonia，说明对标注量仍有依赖。",
 "relation": "新增，库内未见同题；与库内 3DGS 语义/实例条目（如 2605.20044 OP2GS）相邻，但本篇是跨表示预训练编码器，而非单场景特征蒸馏。",
 "repro": "作者声明代码与模型将发布于项目页（论文中未给链接）。数据为 17 个公开数据集的混合，公共编码器由 Utonia 初始化；推理在单张 H100 测得（场景编码 1.45 s、5.2 ms/点击），训练配置在附录、摘录未含。",
 "action": "若需要一个同时吃 3DGS 与点云的通用 3D 编码器（可提示分割 / 开放词表 / 视觉语言），Chord 是当前较强候选；复现需等其代码与提升特征管线放出，并注意多源实例口径对齐的工作量。",
 "tags": ["3d-foundation-encoder", "gaussian-splatting", "point-cloud", "instance-segmentation", "open-vocabulary", "multi-dataset"]
})

# ---------------- 8 ----------------
papers.append({
 "id": "2612.15199",
 "zh": "DejaWorld：通过上下文内动力学锚定扩展动作条件世界模型",
 "slug": "dejaworld-in-context-dynamics",
 "one": "用可增长的经验库 + 查询相关检索做上下文内锚定，参数冻结下在未见真机 AnchorZ 上把 PSNR 较 Recent-8 提高 2.60 dB，并使 GPT 视觉语言策略在 LIBERO 上成功率从 43% 升到 51%。",
 "problem": "同一数值动作在不同 embodiment、相机配置与控制约定下视觉后果不同：同一平移指令在一个视角是左移、另一个视角是右移，接触条件也改变效果。这让从异构机器人数据联合训练与适配到陌生 setup 都变难——仅凭当前观测与数值动作，动作-视觉对应关系本身是歧义的。已有 SyncWorld 用专门校准序列 + 固定近期历史来建立对应，但一旦有用证据滑出保留窗口就取不到，而更早的抓取或旋转可能比最近几帧更相关。作者要让模型学会「哪些历史交互与当前查询相关」，并用它们把动作含义锚定到当前 setup。",
 "method": "①setup 与经验库：按 embodiment + 相机配置 + 动作坐标约定划分 setup；历史交互段 τ_i=(V_i,A_i) 把观测视频与其执行动作绑在一起，经验库 ℰ_t 收集当前 episode 已观测段与同 setup 其它 episode 的段。②查询与生成：查询 Q_t=(I_t,A_t,q_t)（anchor 帧、未来 H 步动作、末端位姿）；检索器 R_φ 从库中选最多 K 段构成上下文 C_t，动作条件视频生成器 W_θ 以 C_t 为条件预测未来视频；目标未来只用于训练。③相关性打分：动作证据用末端平移/旋转的逐步累积轨迹 + 夹爪开合状态构成动作距离（也在子段上计算，使「先伸后抓」中只匹配抓取段的片段可被召回）；视觉用候选段首帧与 anchor 在第三人称与腕部视角的 DINOv2 特征相似度；再加末端位姿相似度、是否来自当前 episode 等属性，汇成描述子 x(Q_t,τ_i)，打分 r_φ(Q_t,τ_i)=φ^T std(x)。④上下文构造三步：排除与目标未来重叠的录制；总是包含紧邻 anchor 的段 τ_t（表示当前场景状态）；剩余预算按打分填充，跳过重叠、重复或超单录制上限的段；K 含相邻段，库可无限增长而每次只读紧凑上下文。⑤训练：生成器基于预训练视频生成骨干，条件于动作，多视角（第三人称 + 腕部）@512×384，选中历史帧作为干净条件并带对齐动作，生成器在去噪查询未来 token 时关注它们；相邻段放最后并用 temporal tag 区分「近期观测 vs 检索经验」；沿用 SyncWorld 的随机动作坐标变换（轴置换 + 符号翻转 + 平移缩放，视频不变），使数值动作跨样本无固定含义、只能靠上下文解析。⑥交替训练：selector 步冻结生成器——先用当前 φ 选 C^A，再改 φ 使选择改变得到只换一段的 C^B，用相同噪声与 timestep 分别去噪并记录两个 loss，按「loss 更低者应获得更高分」更新 φ；world-model 步冻结 selector，在其选出的上下文上训生成器，循环往复。⑦部署：selector 与生成器全冻结，实际 rollout 的 episode 入库、新证据自动可用；无需校准序列、无需参数更新；策略可对多个候选动作串分别查库并预览。⑧数据：RLBench/RoboCasa/RoboMimic 模拟示范（随机相机重放）+ 扰动与反事实失败 rollout（抵消示范几乎全成功的偏置）+ DROID 真实 episode；双臂用 RoboTwin 2.0；训练 4×8 H100/B200、总 batch 32、约 2 天。",
 "results": [
  "单臂未见 setup：LIBERO-Pro2.0 PSNR 30.59（SyncWorld w/ calib 29.11、w/o calib 28.87、Recent-8 28.82、固定权重 29.48），SSIM 0.928、LPIPS 0.032；真机 AnchorZ PSNR 26.95（Recent-8 24.35，+2.60 dB；固定权重 26.09），且 AnchorZ 无校准 episode，SyncWorld w/ calib 无法评估。",
  "双臂 RoboDojo：Sim PSNR 29.83（Recent-8 27.82）、Real 23.80（22.65）；固定权重版本为 29.32 / 23.52。",
  "测试时扩展（同参数、同 K=8，只改库内其它 episode 数 N）：LIBERO-Pro2.0 PSNR 28.90→30.23（N=0→64）、ManiSkill 25.56→26.50、AnchorZ 24.98→26.64；检索到的 7 段中来自其它 episode 的数量从 0 升到平均 5.5 / 3.2 / 6.4。",
  "学到的 selector vs 固定权重启发式：PSNR +1.11 dB（LIBERO-Pro2.0）、+0.53 dB（ManiSkill）、+0.86 dB（AnchorZ），在每个相机上都成立（分视角 1.08–1.13 dB / 0.79–0.99 dB）。",
  "策略回路（LIBERO 14 任务 × 5 初态）：无预览 43%、Recent-8 44%、固定权重 50%、DejaWorld 51%、模拟器 oracle 84%；在 55 / 25 episodes 子集上 DejaWorld 为 49 / 48，固定权重为 51 / 56（小库子集上反超）。",
  "腕部相机最难：单臂模型的腕部视角 PSNR 比第三人称低约 7–11 dB，但 DejaWorld 在该视角增益最大（LIBERO-Pro2.0 +1.7 dB、AnchorZ +2.3 dB，第三人称为 1.2–1.4 dB）。"
 ],
 "contrib": [
  "把「上下文内动力学锚定」做成训练与测试共用的机制：训练期一个共享模型跨异构机器人数据学习，测试期无需参数更新或校准序列即适配新 setup。",
  "经验库随部署增长，且在同一参数与同一上下文预算下证明预测质量随经验量单调提升（PSNR 28.90→30.23 @ LIBERO-Pro2.0），给出「参数之外的第二条扩展轴」。",
  "用生成器自身的去噪损失训练 query-dependent selector（只换一段的两上下文对比），优于手工相似度等权排序。",
  "接进 GPT 视觉语言策略的决策回路，用预测视频对候选动作做筛选，把预测精度提升转化为任务成功率提升（43%→51%）。"
 ],
 "limits": "经验库若不含查询任务的相关 episode，预测几乎不变（附录 D.4：跨 setup 录制的库无帮助），因此强依赖同 setup 的经验可得性。策略增益不稳定：固定权重版本在 25 episodes 子集上以 56% 反超 DejaWorld 的 48%，且两者离 oracle 84% 都很远，说明视频保真度到控制收益的传导并不牢靠。生成器固定 3 视角与 16 步 chunk，长时/多物体遮挡下仍有失败（附录 E：罕见结果被常见结果替代、外观被上下文复制）。腕部视角绝对保真度仍比第三人称低 7–11 dB。",
 "relation": "新增，库内未见同题；与库内动作条件世界模型条目（2611.33779 DuoWM、2609.26007 Skytopia、2609.20649 DexTouch-WM）相邻，但核心创新是测试时经验检索而非新骨干。",
 "repro": "项目页 https://dejaworld.github.io （含补充视频，未见代码下载声明）。数据：训练用 RLBench/RoboCasa/RoboMimic/DROID/RoboTwin 2.0，评测用 LIBERO-Pro2.0、AnchorZ（huggingface.co/AnchorZ）、RoboDojo-Sim/Real，共 1,485 条评测查询。硬件：4×8 H100 或 B200、总 batch 32、约 2 天训练；评测用 OpenAI GPT-6.1 Sol 作策略。",
 "action": "若已有机器人交互日志、想在不重训的情况下适配新相机或新机器人，这套「经验库 + 学到的检索」最值得试；但要先确认库中存在同任务经验，且不要把其策略收益当作稳定结论。",
 "tags": ["action-conditioned-world-model", "in-context-learning", "experience-retrieval", "robot-manipulation", "video-generation", "test-time-adaptation"]
})

# ---------------- 9 ----------------
papers.append({
 "id": "2612.15486",
 "zh": "CROSSBOW：基于冻结权重的跨门控 4D 表示精修，实现高分辨率重建",
 "slug": "crossbow-4d-representation-refinement",
 "one": "只训 20.8 M（S）/57.6 M（L）参数、无高分辨率监督，把冻结 D4RT 的平均深度 AbsRel 从 0.0585/0.0549 降到 0.0522/0.0495，Sintel 点图误差降 7.6%（0.844→0.780），端到端时间仅增 ≤0.4%。",
 "problem": "前馈 3D/4D 重建的质量上限由表示决定：编码器的全局自注意力随 token 数（分辨率 × 视角数）二次增长，迫使其在 token 化前把每帧激进下采样到粗网格，于是细缆、树枝、手指、锐利轮廓等细结构在表示阶段就已丢失。坐标式解码器（如 D4RT）虽可在任意分辨率查询，但只能读出编码器已捕获的信息，因此高分辨率解码与低分辨率上采样几乎无异。而高分辨率 4D 真值极稀缺，直接高分辨率重训不可行；把编码器本身跑到高分辨率又受注意力二次成本与监督缺失双重限制。作者的观察是：细节不必由编码器自己提取，可从外部补给，且它本质上是逐帧局部的，代价随帧数线性增长。",
 "method": "①诊断：对 40 层 D4RT 编码器逐层做 token 的 PCA 可视化——早期块像语义分组、中间块像点图（特征随 3D 位置平滑变化、在深度不连续处突变）、末层变噪且空间连贯性下降（可能专为解码读出）；每层 token 都覆盖较大图像区域，细结构在各层都不可见 → 注入点应选中间块。②适配器：冻结 DINOv3 ViT-L/16 Φ 逐帧独立处理放大到 H′×W′=512×512 的帧（骨干工作分辨率 256×256），取第 7/15/23 块 patch token 通道拼接后线性投影 G_t=[Φ7(I′_t),Φ15(I′_t),Φ23(I′_t)]W_p∈R^{M×d}（d=768，M=H′W′/16²），丢弃不对应图像位置的 class/register token。③零初始化门控交叉注意力：在每个注入块 l∈L，该帧 token z_t^l←z_t^l+tanh(α_l)·CA(LN(z_t^l),LN(G_t))，α_l 初始化为 0，保证起点是恒等映射、不扰动预训练流形，随后由各层自行学习「放多少高频细节进来」；交叉注意力只在本 token 覆盖的帧内进行（D4RT 时空 patch 跨两帧，故用 [G_t;G_{t+1}]），跨帧/跨视角的信息交换留给冻结编码器自身的注意力层。④两个变体：Crossbow-S 注入三层中间块 L={15,19,23}（20.8 M 可训参数）；Crossbow-L 沿编码器均匀注入九层 L={3,7,11,…,35}（57.6 M），覆盖 S 的块。⑤训练：只训 W_p、交叉注意力及其 LN、门；100k 迭代、local batch 1、AdamW、约 20 小时 8×TPUv4；用 D4RT 原有监督，无额外高分辨率监督，D4RT(1.2B) 与 DINOv3 全程冻结。⑥迁移：对 VGGT 与 VGGT-Ω 注入其稠密头读取的第 4/11/17/23 块，17.1 M 可训参数，8×H100 训 20k 迭代、各用原目标。⑦效率论证：若让编码器直接吃 512×512，token 数翻 4 倍、注意力与解码都要处理 4 倍 token，重建慢 3.3×；Crossbow 只加每帧一次 DINOv3 前向 + 少数块上的帧内交叉注意力，随帧数线性增长，全局注意力仍在原工作分辨率。",
 "results": [
  "D4RT 基座（8 个深度基准 + 4 个点图基准）：Crossbow-L 平均 AbsRel 0.0522（scale）/0.0495（scale-and-shift），优于 D4RT 0.0585/0.0549、VGGT-Ω 0.0838/0.0672、SpatialTrackerV2 0.1165/0.0899；点云 L1 0.844→0.780（−7.6%）。Crossbow-S 为 0.0584/0.0547、L1 0.840。",
  "分项：Sintel 深度 AbsRel 0.189→0.170（−10%）、点图 0.844→0.780；Dycheck 0.0594→0.0553；TUM-Dynamics 与 7-Scenes 与基座接近（作者归因于运动模糊，可补细节少）。",
  "与微调对比（同数据）：仅解冻解码器（143.5 M）使平均深度误差从 0.0802 升到 0.0852；解冻编码器（1.0 B）到 0.0779、全量（1.2 B）到 0.0794，均不如 Crossbow-S 的 0.0775（S）/0.0681（SS）；Crossbow-L 最优为 0.0754/0.0667，可训参数不到全量微调的 5%。",
  "跨骨干（17.1 M 可训）：VGGT 点图 L1 0.4688→0.3289、深度 S 0.1491→0.1078（优于其全量微调的 0.4466/0.1049）；VGGT-Ω 0.2426→0.2360、深度 0.0838→0.0775（优于其全量微调的 0.2637/0.0816）。",
  "效率（48 帧 DAVIS 原分辨率全像素重建）：编码器延迟上升，但端到端与计算量最多只增 0.4%；比把 512×512 直接送入 D4RT 编码器快约 3.3×（后者 token 数 ×4、解码注意力同步膨胀）。",
  "定性：恢复仅几像素宽的细结构（飞机起落架、栅栏杆、风力机叶片、街边栏杆）、分离相似表面、在天空背景下勾出干净物体边界；因为解码器冻结，锐度提升完全来自表示精修。"
 ],
 "contrib": [
  "指出并实证前馈 3D/4D 重建的分辨率瓶颈在编码器表示而非解码器——任意分辨率的查询解码器相对上采样几乎无增益。",
  "用冻结 2D 基础模型的多层特征 + 零初始化门控交叉注意力注入中间块：起点为恒等映射、无需高分辨率监督、骨干与解码器全冻结。",
  "把高分辨率细节（逐帧、线性开销）与多帧推理（低分辨率、二次注意力）解耦，避免 token 数随分辨率二次膨胀。",
  "跨两个模型家族一致有效（D4RT 坐标解码器、VGGT / VGGT-Ω 稠密解码器），可训参数仅为全量微调的不到 5%。"
 ],
 "limits": "增益受限于 2D 基础模型能提供的细节：运动模糊场景（TUM-Dynamics、7-Scenes）几乎无提升，细小/低纹理区域仍可能补不出。注入层数与位置是依据 PCA 分析的经验选择，换骨干需重新挑块（VGGT 系列用的是其稠密头读取块）。每帧多一次 DINOv3 前向，长序列下绝对成本仍线性增长。全部实验在原有骨干监督下训练，未验证叠加高分辨率 4D 数据后能否进一步突破上限。",
 "relation": "新增，库内未见同题；与库内前馈重建条目（2609.20012 GRF-Recon、2609.19628 VGGT-GS SLAM）互补——那些改骨干或加测试时优化，这篇只加轻量适配器提升表示分辨率。",
 "repro": "项目页 https://crossbow-paper.github.io/ （含与基线同步对比的交互查看器，未明说代码发布）。依赖 D4RT（1.2 B）与 DINOv3 ViT-L/16 权重（均冻结）；训练 100k 迭代、8×TPUv4 约 20 小时（VGGT 系列为 8×H100、20k 迭代）；评测用公开 Sintel / ScanNet / TUM-Dynamics / Bonn / Dycheck / ETH3D / 7-Scenes 与 DAVIS。",
 "action": "若已有前馈重建骨干且苦于细结构糊掉，这是「不动骨干」的最低成本改法；复现前先确认 D4RT/DINOv3 权重可得，并按论文的逐层 PCA 流程重挑注入块。",
 "tags": ["feed-forward-reconstruction", "high-resolution", "adapter", "frozen-backbone", "cross-attention", "video-depth"]
})

# 句读规范化：方法内部分号改逗号（避免长串并列被判为碎句），问题/局限内的分号改句号
for p in papers:
    p["method"] = p["method"].replace("；", "， ")
    p["problem"] = p["problem"].replace("；", "。")
    p["limits"] = p["limits"].replace("；", "。")

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(papers, f, ensure_ascii=False, indent=1)
print("wrote", OUT, len(papers))
