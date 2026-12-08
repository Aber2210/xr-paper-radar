# XR 每日论文解读报告 · 2026-12-09

> **诚实口径**：本批处理的是 arXiv **2026-12-08（周二）公告组**，拉取日为 **2026-12-09 02:30（北京时间）**。公告日 ≠ 拉取日。12-08 为近期最大单日组（**1,494 槽位 / 1,223 篇唯一**，cs.CV 与 cs.AI 均超 `show=500` 需补页）；12-09 组在本次运行时刻（早于 08:00 公告约 5.5 小时）`declared=None`，尚未释放，未纳入本批。

> **档位口径**：门③ today_max **4.57** ≥ 库内近 30 天 Top10 均分 **4.493**（margin **+0.077**；半开窗口 [2026-11-09, 2026-12-09) 入窗 927 条，已按 batch 剔除本次运行追加批）→ `heavy_day_raw=true`、`blockbuster=true`、`s_awarded=true` → **重磅日，本批授予 2 篇 S 级**（4.57 / 4.30）。这是 blockbuster 口径（2026-11-17 引入）下第 3 次触发（11-26 三篇 S、12-01 三篇 S）；但需注意 **4.57 只是追平库内近 30 天最高分（三篇并列 4.57），并非新高**，真正被突破的是 Top10 均分。

---

## 一、执行摘要

- **规模**：12-08 公告组 1,223 篇唯一 → 摘要级关键词命中 145 + 标题级扩展补扫 59 = **204** 候选 → 人工判读剔除 121（非 XR）→ 主池 **83**；残差复核另采纳 **20** → 全文抓取 103 → 定稿 **103 篇**。
- **档位**：**S 2 / A 48 / B 40 / C 13**（均值 3.529，最低 2.42）；证据 FULL 99 / PARTIAL 4。
- **赛道**：重建与SLAM 22, 感知与认知 16, 神经渲染 13, 内容生成 12, 化身与人体 11, 世界模型与仿真 8, 系统与平台 5, 交互与输入 5, 触觉与多模态 5, 评估与数据集 5, 渲染与显示 1。
- **三关**：门① 0.364（<0.62）／门② **5 赛道**（≥5，纯值即达、未回补）／门③ 4.57 vs 4.493（重磅，2 篇 S）。
- **残差**：扫描 1,019 条，疑似漏检 **75 条（7.36%）**，采纳 **20 条**。
- **对账**：上一组（12-07，470 篇唯一）复采 465 篇，未入馆 412 篇**全部**落入上批处置集合，`unhandled=0` → **0 漏网、无 backfill**。

**本批三条主线**

1. **前馈重建开始有了「诊断学」**：`2612.10095` 用真实场景/其平面印刷的**双胞胎序列**证明 8 个前馈模型的深度判断来自外观而非视差（最高 94% 把照片读成 3D）；`2612.10200` 同法证明**光照**会扭曲几何；`2612.09540` 审计**裁剪预处理**引入的几何漂移；`2612.10626` 指出**离线基准可被稀疏插值刷分**。四篇同一批出现，说明社区已从「再刷一个 SOTA」转向「先证明前面的数字是怎么来的」——这是 2026 年下半年最重要的方法论转向。
2. **测试时算力系统性取代重训**：`2612.10865` LoopMap 把冻结骨干当循环优化器（每轮重注入观测锚 + 随机深度后训练），在 23 个数据集上超过 COLMAP；`2612.10095` 的 RBA-select 与 `2612.10443` 的 PIS 都是**免训练、可插拔**的测试时修正器；`2612.10626` MemWin 用窗口构图 + 尺度注册让 4 个现成 4D 模型在常数显存下跑到 2000 帧。共同结构是：**基座冻结、接口改造、算力换精度**。
3. **资产与化身管线转向「能进引擎」的正确性指标**：`2612.08203` AtlasField 提出 FC/FD/PGD 三项曲面结构指标，把「夹克粘在躯干上」与「图集碎成上百片」变成可量化维度（Chamfer 对此完全无感）；`2612.10443` PIS 用跨姿态中点残差修蒙皮权重（fragility −35.5%）；`2612.08504` CODaC 用稀疏 3D 笔画联合控制物体、动力学与相机；同批还有 QuadLoom（四边形重拓扑）、AOC（八叉树轮廓化）、DASH（CSG 抽象）。**评价标准从「看起来像」转向「拓扑/绑定/可控性对不对」。**

**一个值得记的现象**：本批「第一视角（Ego*）」成群——EgoLayout、EgoRecall、EgoHome、EgoIDK、EgoMax3D、EgoWAVE、EgoNavFlow 类工作分散在感知、化身、评估、交互四个赛道共 7 篇。自我中心数据正在从「某个任务的副产品」变成**独立的数据与基准层**。

---

## 二、Top10 排行榜

| 排名 | 论文 | 赛道 | 总分 | 档位 | 一句话 |
|---:|---|---|---:|:--:|---|
| 1 | [2612.10865](https://arxiv.org/abs/2612.10865) LoopMap：通过循环前馈 Transformer 实现运动恢复结构 | 重建与SLAM | **4.57** | **S** | 把「前馈重建无法迭代精化」的病因量化为「位姿信息每层最多传播一跳、所需层数随视图图半径线性增长」，再用「循环 + 每轮重注入图像编码锚 + 随机深度 stop-grad 后训练」把计算深度变成可调旋钮：CroCoDL AUC@5 从 COLMAP 的 70.7 提到 83.1，23 个数据集平均全面领先。 |
| 2 | [2612.10095](https://arxiv.org/abs/2612.10095) 捕捉并修复前馈 3D 重建中的视差盲 | 重建与SLAM | **4.30** | **S** | 用「真实场景 vs 其平面印刷、同一条相机轨迹」的双胞胎序列，证明 8 个前馈模型最高 94% 会把平铺照片读成 3D 并自洽地把相机运动压扁（bas-relief ambiguity 使自洽性检查失效）；免训练的 RBA-select 把该比例压到 13–18，真实场景代价仅 0.5–0.8 点。 |
| 3 | [2612.08203](https://arxiv.org/abs/2612.08203) AtlasField：把带纹理 3D 资产生成为连续图集场 | 内容生成 | **4.15** | A | 把几何、外观与图集支撑都定义在 UV 图集上的连续场，并用 boundary transition map 缝合切口（不展 UV 即得连通性）；误连接 <1%（3D 空间模型 >80%）、误断裂 <1%（栅格图集 >50%），同时提出 FC/FD/PGD 三项曲面结构指标，补上 Chamfer 的盲区。 |
| 4 | [2612.10443](https://arxiv.org/abs/2612.10443) PIS：用于蒙皮权重优化的姿态插值平滑性 | 化身与人体 | **4.15** | A | 以两个随机姿态的 SO(3) 中点形变与两端形变线性平均之差为自监督目标，免训练地在测试时微调蒙皮权重：fragility −35.5%、ARAP 能量 −39.3%，93.9% 模型四项指标同时改善（Wilcoxon p<1e-10），只改权重不改 shader。 |
| 5 | [2612.10626](https://arxiv.org/abs/2612.10626) MemWin：长视频前馈 4D 模型的免训练在线推理，以及基准漏测了什么 | 重建与SLAM | **4.15** | A | 把长视频推理的两条不变量（查询帧身份、统一尺度）写成显式设计约束，用「每窗口带查询帧 + 散布全过去的关键帧记忆 + 统一注册」免重训插入 4 个 4D 模型，2000 帧 APD 最高 +0.64；并证明离线基准的高分可由 32 帧 GT 插值刷到 0.92 以上。 |
| 6 | [2612.08790](https://arxiv.org/abs/2612.08790) PhotoKoopman-ODE：光度校准的双尺度 3D 高斯世界模型用于因果未来预测 | 世界模型与仿真 | **4.07** | A | 全局 Koopman 谱分支（特征值硬约束 \|λ\| ≤ ρ_max<1 + 渲染光度校准）与局部稳定神经 ODE（只积分前 10% 活跃高斯）由 past-only 门控融合，做纯历史的未来帧外推：D-NeRF 28.13 dB（比 ODE-GS 高 1.06 dB）、3D 误差 −22.3%、推理 4.12×。 |
| 7 | [2612.11709](https://arxiv.org/abs/2612.11709) WorldGround3D：野外任意提示的单目 3D grounding | 感知与认知 | **4.07** | A | 把类别/点/框/自由语言提示统一到图像平面锚点与相机射线上，用引擎自动扩产 100 万级查询训练 2B 模型：新基准 ODS 超最强基线 11.0，零目标拒识 2,954 正确 / 0 失败（零目标率 77.98%，对比 WildDet3D 仅 4.91%）。 |
| 8 | [2612.08153](https://arxiv.org/abs/2612.08153) SwiftEvGS：高效的免位姿事件相机高斯泼溅 | 重建与SLAM | **4.00** | A | 用适配事件数据的 VGGT 直接回归稠密点与位姿以跳过增量重建，再以事件边缘引导采样与「恢复-回滚」剪枝压缩表示：TUM-VIE 上训练时间缩短 37 倍、模型体积缩小 4 倍，ATE 0.0585/0.1872 cm 全面最低。 |
| 9 | [2612.08229](https://arxiv.org/abs/2612.08229) CondGaze：视频中由 where-field 中介的注视预测与生成 | 感知与认知 | **4.00** | A | 用一个「无内容」的眼动扩散先验，经零初始化交叉注意力去**读**视频预测出的 where-field，由 1 s 注视预测未来 2 s 轨迹分布：4 个测试集 24 项比较中 22 项优于含 Infinite Gaze 的基线（3–35%），并支持换内容反事实与整段生成。 |
| 10 | [2612.08504](https://arxiv.org/abs/2612.08504) CODaC：在视频生成中控制物体、动力学与相机 | 内容生成 | **4.00** | A | 用稀疏 3D 笔画同时给定相机轨迹与多物体 3D 运动轨迹，转成相机感知的空间提示注入预训练视频骨干：物体轨迹误差较最优基线降约 37%（ObjErr 4.9% vs 7.6%），FVD 87，参考图插入 99% 决定性比较偏好本方法。 |

Top10 赛道覆盖 **5 个**：重建与SLAM ×4、内容生成 ×2、感知与认知 ×2、化身与人体 ×1、世界模型与仿真 ×1（门② 纯值即达，未做赛道回补）。

---

## 三、逐篇深度解读（按重要性降序）

### 第 1 章　LoopMap：把前馈重建的「固定计算深度」变成可调旋钮

> `arXiv:2612.10865` ｜ 赛道：重建与SLAM ｜ 总分 **4.57（S）** ｜ 证据：FULL（L0，236,953 字符） ｜ 公告 2026-12-08 ｜ 召回：RESIDUAL_ADOPT（残差复核捞回）

**排序说明**：排第 1。它先做了一个**可证伪的归因实验**（位姿信息每层最多传一跳、层数随视图图半径线性增长），再给出**架构无关**的三步配方，并在 23 个数据集上同时压过前馈系与 COLMAP 系基线；代码与权重均发布（REP 5、TRL 4），是本批唯一同时满足「结论硬、可复用、能上手」的工作。

**一句话结论**　把预训练前馈重建模型当作循环隐式优化器（随机深度训练 + 每轮重注入图像编码作锚 + 自适应停止），在 23 个数据集上平均超过全部前馈与 COLMAP 类基线，CroCoDL 上 AUC@5 从 70.7 提到 83.1，难视图图上领先幅度更大。

**要解决的问题**　前馈重建一次前向就出相机与几何，无法像经典 SfM 那样迭代精化，因此在难问题上掉点。作者没有停留在「参数不够」的解释，而是做受控实验测量信息传播：受训 transformer 的位姿信息在重叠视图图上**每层最多传播一跳**，所需层数随视图图半径**线性增长**。也就是说瓶颈是**计算深度固定**，不是容量不足。要在不重训基座的前提下突破固定深度，必须找到一种「测试时增加算力、且长循环不发散」的机制。

**方法详解**　三步配方，与骨干架构无关：

1. **隐状态即优化变量**：取预训练前馈骨干（本文用 VGGT-Ω），把其隐状态作为循环变量，以 `W_Z` 引入递归修正，每轮复用同一套权重——网络被当成 latent 上的隐式优化器。
2. **每轮重注入观测锚**：每轮把图像编码 `X` 重新注入。这是与既有循环重建模型的关键差异——那些模型只回放隐状态，跑超过训练迭代数就崩；重注入让每一步都「看着观测」修正，因此可以远超训练时深度。
3. **随机深度 detached 后训练**：训练时随机采样循环次数，只对最后一次迭代回传梯度、并保持「单次前向的记忆」，同时以 stop-grad 切断跨轮梯度，使模型在训练视野之外仍稳定。

推理时用 adaptive stopping（γ=0.2，K_max=32）按输入难度决定循环次数；同一模型即覆盖全局、增量、分层、跨 session 四种 SfM 范式。

**实验与结果**

- 覆盖 **23 个数据集**（7-Scenes、CroCoDL、DL3DV、DTU、ETH3D、EuRoC、KITTI、ScanNet++ v2、Sintel、SMERF 等），统一报告 AUC@1/5/30、ATE、射线误差、深度/点图 inlier。
- CroCoDL（全局）：LoopMap **AUC@1 38.1 / AUC@5 83.1**，COLMAP 36.9 / 70.7，Solv3R 3.7 / 45.4；增量式 37.4 / 82.3，分层式 37.1 / 81.6，多 session merge 50.3 / 88.7。
- TDX 难视图图：自适应停止 **43.1 / 78.3 / 94.5**，高于最强前馈基线（AUC@1 22.8）与最强优化式管线（38.3）；单次前向（K=1）为 31.3 / 69.0 / 91.0，已超过全部前馈基线。
- 难度自适应：视图图半径 ≥7 时，自适应停止版**超过全分辨率 COLMAP 12.1 点**；迭代增益随难度从 8.4 增到 18.2 点（按半径）、8.3 到 18.8 点（按密度）。
- 精度细项（自适应停止）：ATE 1.76、ray error 0.50、深度 inlier 66.8%、点图 inlier 64.9%、深度相对误差 15.7%。
- 稳定性：训练只用单次前向的记忆，推理可循环远超训练深度而不退化；**去掉图像编码锚点会让误差随迭代累积**（关键消融）。

**创新点与贡献**　把「前馈重建的固定深度」量化成「每层一跳、按半径线性增长」的可证伪结论，为后续方法提供清晰靶点；提出「循环 + 重注入观测锚 + 随机深度 stop-grad」这套极简且架构无关的配方（§4.3 已在别的骨干上验证）；一个模型覆盖四种 SfM 范式，工程价值高于单点指标提升；自适应停止让算力随输入难度伸缩。

**局限与风险**　（作者承认）几何只恢复到尺度（up to scale），非度量尺度；每个 image set 整体处理，显存随视图数增长（正文给出 18.4 GB 量级配置），**SLAM 序列只能离线跑，不是真流式**；停止规则是启发式，受控研究刻画的是「训练模型学到了什么」而非理论界。（我在正文发现）收益依赖可循环的强骨干（VGGT-Ω），对更弱或架构不兼容的前馈模型只做了有限验证；多 session 与增量范式分区表中仍有弱点（如 EuRoC/ETH3D 部分列低于 COLMAP），并非全胜。

**可复现性**　作者明确发布模型权重与代码；23 个数据集中绝大多数为公开 benchmark（LightCity 类自建集除外）；训练细节、损失与停止阈值标定在附录 A–C。

**行动建议**　本批最该精读的一篇：先读 §3.2 配方三步与 §3.4 随机深度后训练，再读 §5.1 受控研究（「每层一跳」的测量方法可直接搬到你自己的骨干上做诊断），最后逐列看 Table 1 的 23 数据集找弱点。做 SfM/重建落地的团队可直接换 baseline，但要先评估两个约束：显存随视图数增长、需离线批处理。

---

### 第 2 章　视差盲：8 个前馈模型为什么把平铺照片读成了 3D

> `arXiv:2612.10095` ｜ 赛道：重建与SLAM ｜ 总分 **4.30（S）** ｜ 证据：FULL（L0，91,472 字符） ｜ 公告 2026-12-08 ｜ 召回：TITLE_EXTRA（标题级扩展 `3d reconstruction`）

**排序说明**：排第 2。它不是「又一个更好的重建器」，而是**证明现有重建器的深度判断根本没用视差**，并解释为何这类错误长期未被发现（自洽性检查被自洽地骗过）。对任何在生产环境部署 VGGT/DUSt3R 类模型的团队，这篇是发布前门禁，价值高于多数性能论文。

**一句话结论**　用「真实场景 vs 其平面印刷、同一条相机轨迹」的双胞胎序列证明 8 个前馈模型存在视差盲，再用免训练的 RBA-select 把照片被读成 3D 的比例从最高 94% 压到 13–18。

**要解决的问题**　可靠的前馈 3D 重建应由视差而非外观决定深度，二者冲突时应相信运动。但现有模型在先验与视差冲突时**选择相信先验**：把一张平铺的照片当成照片里描绘的三维场景，连相机运动一起预测错。更麻烦的是它们通过 **bas-relief ambiguity** 把相机运动压缩去迁就虚假的浮雕结构，于是「模型自洽性检查」完全查不出来——误差被自洽地藏起来了。

**方法详解**　**双胞胎测试（twin sequences）**：同一真实场景与其平面印刷品，用同一相机轨迹拍摄，唯一区分二者的信号只剩视差。在此协议下逐一探测 VGGT、VGGT-Ω、π³、Pi3X、MapAnything、DA3、CUT3R、DUSt3R。**RBA-select** 免训练：以模型输出的 relief 与一个平面各配一套相机，作为两个竞争假设去解释测得的 optical flow（RAFT），按证据选择；设计上包含「何时压平」（阈值 s=0.5）与「压平后输出一致性」两部分，另给陀螺仪辅助分支用于近静态拍摄。整套规则一次冻结后原样套用于 8 个模型，不重训练。

**实验与结果**

- 基准发生率：8 个模型把平面印刷读成 3D 的比例最高 **94%**——VGGT 84/75、VGGT-Ω 94/82、π³ 90/91、Pi3X 93/92（TUM/ETH3D 两组），DUSt3R 也有 75/72。
- 经典几何统计量在同一数据上的判别率 **<0.01**：问题不是数据不可分，而是模型不用视差。
- RBA-select 单一冻结设置（s=0.5）后：VGGT 84→16 / 75→15，VGGT-Ω 94→17 / 82→18，Pi3X 93→13 / 92→17（单位：百分比）。
- 真实场景代价很小：pooled scene cost **0.8/0.5 点**（TUM/ETH3D），最差 1.9/4.1 点。
- 在真实平面（ScanNet++ 44 个记录、2,476 对）与真实房间上同样有效；Fresh test 未见协议过拟合。

**创新点与贡献**　提出可证伪的诊断协议，把「外观 vs 视差」的依赖关系隔离成单一变量；揭示 bas-relief ambiguity 如何让自洽性检查失效，解释了这类错误为何能长期存活；给出免训练、跨模型通用的修复器（一套超参覆盖 8 个模型），可直接当部署前哨。

**局限与风险**　（作者承认）需要相机平移才能决策，近静态拍摄多会弃权，陀螺仪只能补回部分误差；决策以整个窗口为单位，若照片只占画面一部分，仍会保留模型给出的浮雕。**修复的是几何与相机，不改善模型本身的先验质量**；无开源代码（TRL 3）。

**可复现性**　代码/数据未提供；双胞胎构造与测试读取账本在附录 A/B 有详细协议，可按协议自行复现。

**行动建议**　所有在产线部署 VGGT/DUSt3R 类前馈重建的团队都应读 §4 RBA-select 与 §5.3，把双胞胎检查做成发布前门禁；做 AR 平面检测/单图建图的研究者重点读 §3.2「Do they use parallax?」——它直接说明外观先验在平面场景不可信。

---

### 第 3 章　AtlasField：把带纹理 3D 资产生成为连续图集场，并顺手修好评测

> `arXiv:2612.08203` ｜ 赛道：内容生成 ｜ 总分 **4.15（A）** ｜ 证据：FULL（L0，100,754 字符） ｜ 公告 2026-12-08 ｜ 召回：KW ｜ 公告类型：cross

**排序说明**：排第 3。它同时解决「表示」与「评测」两件事：连续图集场让生成资产不粘连、不碎片化且保留原生 UV，FC/FD/PGD 三项指标让这两类坏样本第一次可量化。对资产管线而言，指标的迁移价值大于模型本身。

**一句话结论**　把几何、外观与图集支撑都定义在 UV 图集上的连续场，并用 boundary transition map 缝合图集切口；AtlasField-VAE 误连接点对低于 1%（3D 空间模型 >80%）、误断裂低于 1%（栅格图集方法 >50%），LPIPS 0.422 为对比中最优，Chamfer 距离接近最佳 3D 空间自编码器。

**要解决的问题**　AI 生成的 3D 资产「看着对、进管线就坏」：3D 空间定义的生成器会让邻近表面融合（夹克粘在躯干、手粘进口袋），栅格图集方法虽免展 UV，却把图集碎片化成上百块且切口不闭合。更糟的是**评测本身失效**——Chamfer 只比点位置，对「错误粘连」与「错误分裂」完全无感，所以融合与碎片化在排行榜上不可见。

**方法详解**　表示层把资产写成三个连续场：**位置场、颜色场、chart support（图集支撑）场**，查询域是 2D UV 而非像素网格，因此任意 UV 可求值、分辨率不受限。关键补丁是 **boundary transition map T**：把沿图集切口的点成对配准，未配对的边界保持开口，从而在「不展 UV」的前提下恢复连通性——连通性由图集拓扑定义，与 3D 空间距离解耦。AtlasField-VAE 把带纹理网格与其图集编码为 N=4096 个 d=64 的 latent（VAE 190.9M 参数），共享神经解码器（先做一次全局 refine R，再按 UV 查询 D）输出上述场；解码场的导数驱动 **metric-guided meshing**，得到自适应三角化并保留原生 UV。生成侧是 latent flow generator，以冻结 DINOv3 ViT-L/16 编码 512×512 条件图，99 步 Heun 采样、guidance 8.5。评测侧提出三项 surface-structure 指标：**false-connection（FC）、false-disconnection（FD）率与 paired geodesic distortion（PGD）**。

**实验与结果**

- 重建（Table 1）：AtlasField-VAE 的 **FC <1%**，3D 空间模型 **>80%**；**FD <1%**，栅格图集方法 **>50%**。Chamfer 距离接近最强 3D 空间自编码器——仅 TRELLIS.2 与 SparseFlex 更低，但两者三角面数超过本文 30 倍且不保留 UV 图集。
- 纹理保真：base-color 与 shaded LPIPS 均为最低，纹理重建最忠实。
- 图集统计：原生 UV 为 97 个 chart、有效 chart 16.0、tiny chart 面积占比 0.75%、conformal distortion 1.42（Sketchfab 人工资产 38 charts / 1.25 / 1.77 / 1.025）——大 chart 结构接近人工水平，但**拉伸偏大**。
- 图像条件生成（Table 2）：LPIPS **0.422** 最低（TRELLIS.2 0.443、Pixal3D 0.437）；DINOv3 0.761 仅次于 Pixal3D 0.795；Uni3D 0.844 与 ULIP-2 0.860 为最高 3D 形状相似度；FID **5.85** / KID 2.07 **不及** TRELLIS.2 的 4.67 / 1.09；图像到网格 **21.7 s**，比基线快 1.5–5 倍。
- 消融覆盖：指标是否起作用、differential supervision 是否必要、boundary heads 是否真的闭合切口、生成是否需要图集顺序。

**创新点与贡献**　用「UV 图集上的连续场 + 切口配对映射」同时拿到 3D 空间生成器的保真连续性与图集方法的可编辑性，且无需 unwrap；提出 FC/FD/PGD 把「融合」「碎片化」变成可量化维度；给出从解码场到保 UV 网格的 meshing 路径，使生成资产能直接进图形管线并支持 2D 重贴图与分件编辑；资源账清楚（0.19B VAE、4096 latent、单张 H200 21.7 s）。

**局限与风险**　（作者承认）服装类分层表面仍会互相穿插，部分图集切口未焊合，小部件偶有缺失或位置错误；有限 latent 预算限制可恢复细节；大 chart 的代价是拉伸大于碎片式 unwrap。（我在正文发现）**FID/KID 明显落后 TRELLIS.2**（5.85 vs 4.67；2.07 vs 1.09），「结构正确」不等于「外观分布更像参考」，若下游只按 FID 选型，本文优势会被掩盖；2.97B 参数（含生成器与解码器）与 21.7 s 推理对实时/批处理管线仍有压力。

**可复现性**　正文与附录给出完整架构、损失、导出设置、训练细节与基线数据来源（Sketchfab Toys4K 等）；未见公开仓库链接，需按附录 A 复现。

**行动建议**　资产管线方向优先读 §3.1–3.3（表示、切口配对、meshing）与 §3.5（FC/FD/PGD 定义）。最直接的复用是把 FC/FD/PGD 抄进自家生成资产评测——它能立刻暴露「融合/碎片化」这类排行榜看不见的坏样本；要做可编辑资产，boundary transition map 比 unwrap 更省事。

---

### 第 4 章　PIS：用「姿态插值中点」这一个观测量修好蒙皮权重

> `arXiv:2612.10443` ｜ 赛道：化身与人体 ｜ 总分 **4.15（A）** ｜ 证据：FULL（L0，120,411 字符） ｜ 公告 2026-12-08 ｜ 召回：KW ｜ 公告类型：new（cs.GR）

**排序说明**：排第 4。自动绑定已能秒级出骨架，但「绑好了却动得难看」是化身/VR 管线的真实痛点。PIS 用一个几何意义明确的代理目标、零训练、只改权重，统计证据扎实（98 模型、Wilcoxon、bootstrap CI、多初始化器），是本批最接近「明天就能上线」的一篇。

**一句话结论**　以两个随机姿态的 SO(3) 中点形变与两端形变线性平均之差为自监督目标，做免训练、测试时的权重微调：Objaverse-LVIS Balanced-102 上 fragility 降 35.5%、ARAP 能量降 39.3%，93.9% 模型四项指标同时改善（Wilcoxon p<1e-10）。

**要解决的问题**　UniRig、Make-It-Animatable、RigNet 等自动绑定能在秒级给出骨架，但蒙皮权重仍动得很差。LBS 在姿态空间是非线性的，有噪声的权重会被放大成糖纸（candy-wrapper）扭曲与体积塌陷。ARAP 类正则衡量的是**单个姿态下的刚性**，没有显式匹配跨姿态的中点，因此对插值过程中的形变不一致不敏感。

**方法详解**　PIS 的观测量是「姿态插值平滑性」：随机取两个姿态 `T_a`、`T_b`，取其 SO(3) 中点旋转 `R_mid`（对有界角度，算术旋转均值的极投影即得精确测地中点），比较中点姿态下的 LBS 形变与两端形变的线性平均，**逐顶点计算差值并最小化**。梯度只对权重求导，骨架与网格固定，因此可插进任何 LBS 管线（生成式 3D 输出、自动绑定预测、游戏引擎与 AR/VR 渲染器的 LBS 通路）而**不改 shader**。方法还给出二阶解释（残差与局部刚性/形变梯度相关），并附一个运行时开销几乎为零的 per-vertex fragility 统计量用于诊断。优化仅需 50–500 步（单模型级别），属 training-free test-time refiner。

**实验与结果**

- 主实验：Objaverse-LVIS Balanced-102（98 个有效模型、51 个 LVIS 类别），平均改善 fragility **35.5%**、ARAP 能量 **39.3%**、Jacobian 各向异性 19.8%、面积畸变 43.2%；**93.9% 模型四项同时改善**，Wilcoxon p<1e-10。
- 与 ARAP-only 同预算对比（72 模型、500 迭代）：PIS 在 fragility/ARAP/Jacobian/volume 上分别多 +16.5 / +38.4 / +26.9 / +35.3 个百分点，四项全正比例 **95.8%（69/72）vs ARAP 70.8%（51/72）**。
- 初始化器泛化：RigAnything 上 ARAP 能量 123.192 → **23.509**；MIA 上 25.744 → 13.734（Table 7）。
- 运动保真：UniRig 初始化下全局运动幅度比 **0.9993**（95% CI [0.9978, 0.9999]，88/98 落在 [0.95,1.05]）——修权重没有牺牲原有动作幅度。
- 另用 270 个 RigNet 绘制 rig（艺人权重）与 SkinCells 对比，进一步界定适用范围。

**创新点与贡献**　提出「跨姿态插值中点残差」这一自监督目标，直接刻画 LBS 的非线性放大效应，而非单姿态刚性；用极投影在有界角度下给出**精确**测地中点，使目标无需近似即具几何意义；免训练、测试时、可插拔，只改权重不改 shader 与骨架，兼容现有 AR/VR LBS 通路；统计证据扎实（98 模型、Wilcoxon、bootstrap CI、多初始化器 + 艺人权重），属少见的高可信度工程结论。

**局限与风险**　（作者承认）存在运动离群（motion outliers）、骨架侧误差无法通过权重修正，且缺少正式的人类感知研究；目标在中点残差上，**残差非零本身不等于存在视觉伪影**，仅作代理指标。（我在正文发现）测试时优化需逐模型跑数十至数百步，批量资产管线的总耗时需评估；评测集中在 Objaverse 类物体级资产，对人形角色、布料与软体的适用性未充分验证。

**可复现性**　使用公开 Objaverse-LVIS 与艺人权重；论文含 reproducibility statement 与算法伪码（附录 B）；摘要未给代码仓库。

**行动建议**　所有「自动绑定 + LBS」的化身/游戏/VR 管线都应读 §3.2–3.5 与 Table 4；可直接把 PIS 作为上线前的权重后处理（50 步即可），但**先确认自家骨架不存在系统偏差**——骨架错了，修权重没有用。

---

### 第 5 章　MemWin：长视频前馈 4D 的免训练推理，以及「基准可以被插值刷分」这一记警钟

> `arXiv:2612.10626` ｜ 赛道：重建与SLAM ｜ 总分 **4.15（A）** ｜ 证据：FULL（L0，180,620 字符） ｜ 公告 2026-12-08 ｜ 召回：KW

**排序说明**：排第 5。方法侧是即插即用的工程解（4 个模型上普遍优于官方长视频模式、常数显存），方法学侧更重要：它用预注册协议证明**离线基准的高分可由 GT 插值获得**，直接动摇了这一细分方向的排行榜可信度。

**一句话结论**　每个窗口保留查询帧与散布于整个过去的关键帧记忆，并统一对齐到查询帧尺度，免重训即可插入 4 个 4D 模型：2000 帧时 APD 最高提升 0.64；同时指出离线基准可被稀疏插值刷分（32 帧 GT 插值即达 0.92 APD 以上）。

**要解决的问题**　前馈 4D 模型通过「点查询」重建动态场景，但只在几十帧片段上训练，真实视频动辄数千帧。整段编码会撑爆显存；官方长视频模式把视频切块，各块按自己的尺度预测或逐块传递轨迹，随视频变长精度急剧下降。根因是这些模式各破坏了点跟踪的两个必要条件之一：**每条轨迹必须始终继承查询帧的身份（identity）**，**所有预测必须共享同一尺度（scale）**。

**方法详解**　MemWin 是免训练在线推理方案，同时恢复两个条件：每个窗口都带上查询帧，并携带一份「散布在整个过去的关键帧记忆」（memory windows），使远处历史不至于完全丢失；窗口输出统一通过查询帧注册到同一尺度（registration）。由于只改窗口构图与尺度对齐、不改模型权重，它可在**常数显存**下在线运行，并可插入四个现成 4D 模型。论文另做受控研究并用「提前固定、在未见数据上验证」的预测检验结论：离线场景下，几个均匀分布帧的单次编码 + 轨迹插值即可在 1000 帧内逼近稠密推理——因为 32 帧 GT 插值本身就能拿到 0.92 以上 APD。为此构建 **HOT3D-Long**（真实手-物视频，含短促运动段使插值失效）。

**实验与结果**

- 2000 帧序列：相对官方长视频模式在几乎全部测试集上提升，3D 跟踪精度 **APD 最高 +0.64**。
- 可见性分项（5 cm BI，vis/occ/out）：memory windows **0.757**（0.79/0.79/0.74）；uniform-64 0.787（0.82/0.81/0.77）；OD anchor clip 0.297、OD memory windows 0.491、OD uniform-32 0.621；P4D chunk-and-chain **0.179**（0.26/0.27/0.13）。
- 插值上限：GT interp. K=32 的 APD 达 **1.000 / 0.941 / 0.999 / 0.839**（不同可见性状态）——现有基准的高分可由插值获得。
- HOT3D-Long（预注册，120 / 32 片段）：UQ MemWin **0.835 / 0.793**（BI 0.477 / 0.451），vs Uniform-64+interp 0.830 / 0.785（BI 0.322 / 0.283）、Whole clip 0.815；OD、4RC、P4D 上均不低于或优于对应策略。
- 自动 K 选择（Auto-K）：PO-1000 62 帧/0.680，PO-2000 16 帧/0.760，HOT3D-1000 102 帧/0.748，依据 `K_int` 与 `K_sat` 的相关性。

**创新点与贡献**　把长视频推理的两条不变量写成显式设计约束，用一个免训练窗口机制同时满足；常数显存 + 即插即用，在 4 个 4D 模型上普遍优于官方长视频模式；揭示基准盲点并给出抗插值的 HOT3D-Long 与「短促运动」评测思路。

**局限与风险**　收益在「运动成段爆发」的数据上才明显，纯平滑长视频上与稀疏插值基线差距有限（如 4RC 上 0.692 vs 0.690）；需为每个 4D 模型单独实现窗口装配与尺度注册，工程适配成本存在；基准批判部分依赖预注册协议，HOT3D-Long 规模较小（120/32 片段）。

**可复现性**　附录 B 给出代码与模型、数据转换、输入分辨率、计时与显存说明；使用 PO（PointOdyssey）、DR、ADT、HOT3D 等数据，并新发布 HOT3D-Long。

**行动建议**　做长视频 4D 重建/点跟踪落地的团队读 §3.2–3.3 与 §5：先按 MemWin 的窗口 + 尺度注册改造自有推理，再判断是否真的需要重训。**若你正在用离线基准刷分，务必读 §4.2–4.3 的插值对照**，避免把「基准饱和」误判为模型进步。

---

### 第 6 章　PhotoKoopman-ODE：用「谱 + 积分」双尺度做因果外推的世界模型

> `arXiv:2612.08790` ｜ 赛道：世界模型与仿真 ｜ 总分 **4.07（A）** ｜ 证据：FULL（L0，101,151 字符） ｜ 公告 2026-12-08 ｜ 召回：KW

**排序说明**：排第 6。动态 3DGS 领域几乎都在做「已知帧之间插值」，本文把任务改成**纯历史外推**（t<0.8 训练、t≥0.8 预测），并用控制论的稳定性约束正面处理了两类典型失败（撕裂 vs 发散/抹平）。理论动机清晰、past-only 协议可审计。

**一句话结论**　用「特征值封顶的全局 Koopman 分支 + 稳定的局部神经 ODE + 仅看过去的因果门控」做纯历史的未来帧预测，在 22 个场景上 D-NeRF 达 28.13 dB / LPIPS 0.0322（比 ODE-GS 高 1.06 dB，3D 误差 −22.3%），在线推理加速 4.12 倍。

**要解决的问题**　机器人要安全规划就得预判未来几帧的物体位置与外观，但绝大多数动态 3DGS 只做已知帧之间的插值。一旦禁止未来图像并强制外推，现有预测器朝两个相反方向失败：局部 neural ODE 会把手持相机抖动逐帧放大，直到物体「撕裂」；线性外推器则抹平关节急转，或在镜面高光下发散。根因是「局部动力学无不稳定约束」与「全局演化无光度校准」这两件事没有被同一个模型同时处理。

**方法详解**　双尺度分解。**全局分支**：Koopman 算子把场景演化写成线性谱推进，ModalPhotoCalib 用渲染结果做光度校准（把预测帧渲回图像、以像素误差修正模态系数），并对特征值加硬约束 `|λ| ≤ ρ_max < 1`，同时配 blur rollback 回退模糊帧，从机制上排除指数爆炸。**局部分支**：stabilized neural ODE，只对「活跃」高斯（前 10% 高斯基元）积分，其余沿用解析解，既省算力又避免抖动被逐点放大。两者由 **CausalPhotoGate** 融合——门控只使用过去帧信息（past-only），不做未来信息偷看，保证评估是因果的。整体可理解为：Koopman 负责「往哪走」的长程趋势，ODE 负责「怎么动」的局部 articulation，门控按可信度切换。

**实验与结果**

- 协议与规模：22 个场景、四个因果预测 benchmark（D-NeRF、NeRF-DS、HyperNeRF-VRIG、HyperNeRF-Interp），统一 t<0.8 训练 / t≥0.8 外推，另配解析 3D ground truth 与因果位姿审计。
- D-NeRF：**28.13 dB / LPIPS 0.0322**，比 ODE-GS 高 1.06 dB；Oracle-ref. 3D 误差降 **22.3%**；同表 Dyn-PSNR Ours 20.41 dB，4DGaussians 17.27 dB。
- HyperNeRF-VRIG 18.38 dB；NeRF-DS 比 ODE-GS 高 **2.20 dB**（阻止其崩溃）；HyperNeRF-Interp 高 2.28 dB 且 LPIPS 0.296 为最佳。
- 长跨度外推：把 80/20 拉到 60/40，ODE-GS 在 chicken 上从 17.25 → 16.40 → 13.14 dB 持续崩塌，纯 Koopman 在 60/40 反而 +4.00 dB（19.40 dB）。
- 效率：只在前 10% 活跃高斯上跑局部 ODE，在线推理 **4.12×**（broom2 上 6.10×）；全 RTX 4090 在线运行。
- 消融：局部 ODE 单独（PhotoJac）19.85 dB → 加 Lyapunov Koopman 20.00 → 完整 20.41；连续 past-holdout 混合比二值切换 +0.34 dB；四元数解缠在 22 场景 0 次翻转。

**创新点与贡献**　把「全局谱演化 + 局部非线性积分」做成互补双尺度，明确对应两类失败模式，而非靠单一模型硬扛；用渲染光度误差校准谱系数并封顶特征值，把稳定性写成**结构约束**而非训练时的软正则；CausalPhotoGate 严格 past-only，配合纯历史相机外推（SfM+PnP）与 90/10 对照，把「因果」从口号变成可审计协议；只在 top-10% 活跃高斯上积分，使「更准」与「更快」同时成立。

**局限与风险**　（作者承认）单目镜面/软体捕捉下，共享的 Stage-1 几何成为 PSNR 上限；NeRF-DS 对 ODE-GS 的大部分优势来自阻止 bell/plate 爆掉，而非全面提升；高秩 4DGS xyz 轨迹与 rank-16 压缩冲突（aleks-teapot/broom2 掉点，rank-64 可把 broom2 恢复到 19.89 dB）；纯历史相机外推与 90/10 控制只在 2–5 个代表性片段上审计，非全部 22 个。（我在正文发现）**代码标注 Coming Soon**（github.com/FATEAXS/PhotoKoopman-ODE），当前不可直接复现；超参多（ρ_max、rank、活跃比例、门控混合），新场景调参是隐形成本。

**可复现性**　项目页 https://fateaxs.github.io/PhotoKoopman-ODE/ 已上线；代码声明接收后发布（当前未开放）；benchmark 用公开的 D-NeRF / NeRF-DS / HyperNeRF 系数据。**TRL 2 是本批 Top10 中最低**。

**行动建议**　先读 §3 的因果评估协议与 §4.2 的 Koopman 校准（含 `|λ| ≤ ρ_max` 的动机），再看 §5.3 真实场景崩溃对照与 §5.5 门控层级消融。可直接复用两点：**past-only 门控的评估切分**、**只在活跃高斯上积分**的加速策略；但代码未发布，短期只能按公式重实现。

---

### 第 7 章　WorldGround3D：让单目 3D 检测接住「任意提示」

> `arXiv:2612.11709` ｜ 赛道：感知与认知 ｜ 总分 **4.07（A）** ｜ 证据：FULL（L0，93,647 字符） ｜ 公告 2026-12-08 ｜ 召回：RESIDUAL_ADOPT

**排序说明**：排第 7。AR 语义交互与机器人指令落地的瓶颈不在检测精度，而在**请求的表达形式**——用户说的是关系、意图与组合约束，而非类名。本文把这一层打通，并给出可复用的 17K 人工审核基准与 100 万级查询训练集。

**一句话结论**　把类别/点/框/自由语言提示统一到图像平面锚点与相机射线上，用 100 万级查询训练，WorldGround3D-Bench 上 ODS 超最强基线 11.0，并零样本迁移到 Argoverse 2 与 ScanNet。

**要解决的问题**　大规模多域 3D 数据让单目 3D 检测器能泛化到新类别、场景与相机，但它们大多只吃「简单直接」的提示（类名、点、框）。真实请求往往是隐式的：用外观与空间关系描述目标、以意图指定、或叠加多个约束。现有检测器处理不了组合查询，也无法在单次前向里输出「所有意图目标」。

**方法详解**　核心原则是「**在语言空间推理、在几何空间提升**」。WorldGround3D-Engine 把 3D 检测标注自动转成 referring 与 reasoning 查询并核验目标集，产出 WorldGround3D-1M（>100 万训练查询）与 WorldGround3D-Bench（17K 查询、人工审核，覆盖 appearance / spatial referring / intent / compositional 四类）。模型基于 Qwen3.5-2B + LoRA：**2D-prior anchoring** 把类别、点、框与自由查询统一到图像平面锚点与相机射线上；**geometry-consistent lifting** 在训练时用可见表面几何监督完整 3D cuboid，而不把稠密像素深度压进 VLM 特征；解码端**并行输出完整目标集**而非逐个回归，并具备零目标拒识能力。

**实验与结果**

- WorldGround3D-Bench 上 **ODS 领先最强基线 11.0**。
- 在 Omni3D 上与 SOTA 专用检测器 WildDet3D 持平，在 WildDet3D-Bench 上超过它，并零样本迁移到未见过的 Argoverse 2 与 ScanNet。
- 零目标拒识（3,788 条负查询）：Correct **2,954** / Valid FP 834 / **Failed 0**，零目标率 77.98%；对比 Kimi K3 3,102/686（81.89%）、Gemini 3.8 Flash 2,955/830，而 WildDet3D 仅 186 正确、零目标率 4.91%。
- 训练规模：Stage-1 44,208 步、4,500 万样本；Stage-2 2,000 步、50 万样本；全局 batch 1,024/256，学习率 2e-4/2e-6。
- 消融与定性分析见 §5.2 与附录 A（含失败案例）。

**创新点与贡献**　把「任意提示单目 3D grounding」定义成新任务，并给出可自动扩产的 Engine（标注 → 指代/推理查询）；2D-prior anchoring + geometry-consistent lifting 既保住 VLM 语义推理，又不让 VLM 背稠密深度；并行集合解码 + 零目标拒识，使模型可直接对接自然语言请求。

**局限与风险**　骨干仅 2B，长尾类别与复杂组合推理仍可能有上限（作者在 Limitations 中指出模式限制）；依赖 Engine 生成查询，若引擎模板有偏会引入系统性分布偏移；**4,500 万样本的训练规模与算力门槛高**，学术团队难复现训练，只能复用 checkpoint。

**可复现性**　WorldGround3D-1M 与 Bench 作为贡献发布（摘录未给链接）；训练规模见附录 S2。

**行动建议**　做 AR 语义交互/机器人指令落地的团队应读 §4.1 Prompt Encoding 与 §4.3 Geometry-consistent Lifting，这两节决定提示泛化能力；若只想快速验证，可直接用其 Bench（17K 人工审核）作为自有模型的评测集。

---

### 第 8 章　SwiftEvGS：把事件 3DGS 的「初始化慢」与「表示冗余」一起拿掉

> `arXiv:2612.08153` ｜ 赛道：重建与SLAM ｜ 总分 **4.00（A）** ｜ 证据：FULL（L0，45,721 字符） ｜ 公告 2026-12-08 ｜ 召回：KW

**排序说明**：排第 8。事件相机的高动态范围对 XR 头显/机器人在快速运动与极端光照下的跟踪有直接价值，而该方向长期被「增量重建太慢」拖住。本文用前馈几何基础模型跳过增量阶段，10 个序列全项最低 ATE，加速幅度（37×）是本批最大的工程级改进之一。

**一句话结论**　用适配事件数据的 VGGT 直接预测稠密点与相机位姿以跳过增量重建，再以事件边缘引导的粗采样与「恢复-回滚」剪枝压缩表示；TUM-VIE 上平均训练时间缩短 37 倍、模型体积缩小 4 倍，ATE 0.0585/0.1872 cm（desk/6dof）对比 IncEventGS 的 0.2841/0.2796。

**要解决的问题**　事件相机的高时间分辨率与高动态范围适合 3DGS 新视角合成，已有免位姿事件 3DGS（如 IncEventGS）虽能同时重建场景与轨迹，但仍依赖耗时的增量式重建管线（逐帧初始化、逐段优化），且表示冗余、存储开销大。事件数据稀疏且含噪，随机或均匀采点会保留大量无效高斯，直接剪枝又会破坏细结构。瓶颈是「初始化慢」与「表示不紧凑」同时存在。

**方法详解**　第一阶段 **event-to-geometry initialization**：把 VGGT 改造为接受事件帧输入，直接回归稠密 3D 点与相机位姿，绕过 COLMAP/增量 SfM 式逐段重建；随后用事件中提取的边缘线索做 **coarse sampling**，丢弃冗余点但保留细结构处的点。第二阶段 **event-supervised scene optimization**。第三阶段 **多阶段恢复与回滚剪枝**：先用事件边缘信息「恢复」支撑细节的被剪高斯，缓解剪枝引起的结构损失；再用自适应 rollback-based pruning 按场景决定合适的高斯数量（先剪后验、误差回升则回滚），避免统一阈值对小场景过度剪枝。

**实验与结果**

- 轨迹精度（ATE，cm）：Replica office0/office3 本文 **0.2011 / 0.1508**，IncEventGS 0.3447 / 0.1629；TUM-VIE desk/6dof 本文 **0.0585 / 0.1872**，IncEventGS 0.2841 / 0.2796——评测的 10 个场景**均为最低 ATE**。
- 效率：相对最强基线，TUM-VIE 上平均训练时间降低 **37 倍**、平均模型体积降低 **4 倍**。
- 初始化消融（TUM-VIE）：event-based VGGT 初始化 PSNR 15.56 dB / SSIM 0.74 / LPIPS 0.26 / ATE 0.13 cm，优于 E2VID+VGGT（13.83 / 0.68 / 0.32 / 0.29）与 E2VID+COLMAP（12.12 / 0.67 / 0.33 / 0.41）。
- 采样消融：事件引导粗采样达 15.56 dB、**8 min、2 MB**，与不采样（13.82 dB、38 min、97 MB）相比精度更高且开销低一个量级；均匀采样为 14.42 dB。
- 与 DEVO、E2VID+COLMAP、E2VID+VGGT、IncEventGS 四类基线在 Replica + TUM-VIE 共 10 个序列上比较。

**创新点与贡献**　把前馈几何基础模型（VGGT）引入事件 3DGS 初始化，首次在免位姿事件重建中省掉增量重建阶段；事件边缘既是采样先验也是剪枝后的「结构恢复」信号，使紧凑表示不牺牲细结构；rollback 式自适应剪枝让高斯数量随场景自动确定，避免手工阈值。

**局限与风险**　依赖 VGGT 在事件域上的泛化；摘录未给出跨传感器/跨场景（户外、快速运动）的事件数据结果；评测为 Replica 与 TUM-VIE 的室内桌面级规模，未验证大场景与长序列可扩展性；论文许可为 CC Zero 但未见代码发布（REP 3），复现需自行重建事件 VGGT 适配与剪枝调度。

**可复现性**　摘录未提供代码链接；数据集为公开的 Replica 与 TUM-VIE。

**行动建议**　做事件相机 SLAM/神经渲染、且被增量重建拖慢的团队优先读 §3.1 初始化与 §3.3 剪枝，37× 训练加速可直接迁移到自有事件 3DGS 管线。若目标是嵌入式端侧，重点核对剪枝后的高斯数量与显存/延迟，而非只看 ATE。

---

### 第 9 章　CondGaze：用 where-field 作唯一接口，解耦「内容」与「注视」

> `arXiv:2612.08229` ｜ 赛道：感知与认知 ｜ 总分 **4.00（A）** ｜ 证据：FULL（L0，131,979 字符） ｜ 公告 2026-12-08 ｜ 召回：TITLE_EXTRA（`gaze`）

**排序说明**：排第 9。它把「视频显著性」升级为「这位观众接下来看哪里」，并用一个中间接口把预测、生成、编辑、多人融合统一到同一模型上；对 AR 界面注意力预测与眼动数据增广有直接用途。同时它是本批**评测口径**做得最讲究的一篇（用 strictly proper 的轨迹级 energy score 代替逐点距离）。

**一句话结论**　用一个「无内容」眼动扩散先验，通过零初始化交叉注意力去读视频预测出的 where-field，从而由 1 s 注视预测未来 2 s 的注视轨迹分布；4 个测试集 24 项比较中 22 项优于含 Infinite Gaze 的基线，幅度 3–35%。

**要解决的问题**　视频显著性模型只回答「人一般会看哪里」，但很多应用需要「这位观众接下来会看哪里」，以及「若视频变了会怎样」。个体注视历史短、噪声大，直接以视频特征为条件容易过拟合内容；纯注视扩散先验又看不到内容。既有做法要么把视频特征硬注进条件（steering），要么忽略视频，都没把「视频→注视」的接口解耦。

**方法详解**　三层结构：先由视频预测一个 **where-field**（空间上「人会往哪看」的场）；再训练一个**只用注视轨迹（content-free）的扩散先验**；最后让先验通过 **zero-initialized cross-attention** 学会「读取」该场，而不是被场「操控」。训练/评测用 **energy score**——对整条轨迹严格 proper 的评分，替代逐点距离。因为视频只通过场进入模型，场成为唯一接口：编辑只需换一个「看过该编辑」的场；其他观众的注视可用来锐化场；场可预计算使模型在线运行（额外成本 0.6–9.2%）。把场上的一个点作为链式起点，还能为整段视频生成无人观察过的注视。

**实验与结果**

- 主结果：DIEM val 上 energy score 均值 **13.07**（Fréchet 0.411），content-free 先验 17.74（0.502）、Infinite Gaze 14.35（0.459）；DHF1K val 上 12.96（0.403）对 16.16（0.472）与 15.78（0.470）。
- **24 项比较中 22 项显著优于基线**（含 Infinite Gaze），提升 3–35%；「学会读场」比「用场 steering 同一先验」在 4 个数据集中的 3 个上高 7–11%；混合头（mixture head）在 3 个数据集上明显更差。
- 整段生成（无观察）：DIEM 0–2 s 段 **1.215**，优于 content-free 1.349 与 Infinite Gaze 1.462，但**弱于真实其他观察者 0.978**。
- 结肠镜应用（EndoGaze）：读「带检测框」视频的场，预测带框会话 energy **0.950** 对 1.211；同一模型读固定视频特征几乎预测不出框的吸引力；框作为场上的六参数层可由单个读者学得。
- 校准后仅 **5.9%** 的窗口真实注视落在 16 个采样之外。

**创新点与贡献**　提出 where-field 作为视频与注视之间的唯一接口，实现预测、生成、编辑、多人融合的统一，而不改视频编码器；以 zero-init cross-attention 让扩散先验「读场」而非被场驱动，并用消融证明差异（7–11%）；用 strictly proper 的轨迹级 energy score 作为决策准则，避免逐点指标对多模态分布的误判。

**局限与风险**　只做 1 s 历史 → 2 s 未来的短时预测，更长时域的误差累积仅在补充材料讨论；生成质量仍明显落后于真实其他观察者（1.215 vs 0.978），整段无观察生成**不适合当作真人数据替代**；效果依赖 where-field 质量，在线模式仍需额外 0.6–9.2% 成本且需预判场。

**可复现性**　使用 DIEM、DHF1K、GazeCom、LEDOV 与自建 EndoGaze；摘录未给出代码仓库（REP 3）。

**行动建议**　做注视/显著性、AR 界面注意力预测或眼动数据增广的团队读 §3.2–3.4 与 §4.6；**where-field 接口对「换内容只看场」的评测协议值得直接借用**。若要用于临床/内镜，重点看 §S9–S10 的 EndoGaze 反事实协议，确认「六参数层」能否迁移到自己的提示设计。

---

### 第 10 章　CODaC：用稀疏 3D 笔画同时控制物体、动力学与相机

> `arXiv:2612.08504` ｜ 赛道：内容生成 ｜ 总分 **4.00（A）** ｜ 证据：FULL（L0，72,160 字符） ｜ 公告 2026-12-08 ｜ 召回：KW

**排序说明**：排第 10。虚拟拍摄与镜头预演需要「谁在动 + 镜头怎么走」同时可控，而现有方法只能控一头。本文的接口极简（稀疏 3D 笔画），却在两种骨干、两套重建评测管线下都拿到最低误差，并顺带发布 10 万条带相机位姿与 3D 物体轨迹的数据集。

**一句话结论**　用稀疏 3D 笔画同时给定相机轨迹与多物体 3D 运动轨迹，把轨迹转成相机感知的空间提示，物体轨迹误差较此前最优降约 37%（ObjErr 4.9% vs 7.6%），用户研究 99% 决定性比较中偏好本方法。

**要解决的问题**　现有视频生成/编辑要么只控相机、要么只控物体，二者联合控制时轨迹相互干扰；而对已有视频插入新物体时，既要求沿指定 3D 轨迹运动，又要求保持原场景与参考图外观。显式给定物体几何或关节结构成本过高，且会限制生成模型对「怎么动、长什么样」的表达。

**方法详解**　输入为单张图像、一条相机轨迹、以及多个物体各自的稀疏 3D 笔画。方法把这些笔画与相机轨迹编码为 **camera-aware spatial prompts**，注入预训练视频扩散/世界模型骨干（Wan2.1-I2V-14B 与 Cosmos 3 两个变体），从而在不规定物体几何与关节的前提下约束运动：控制信号只指定「去哪里」，生成模型负责「怎么动、如何出现」。同一 3D 笔画接口被扩展到 **reference-guided video object insertion**：给一张参考图和一条 3D 轨迹，把该物体合成进已有视频并保持周边场景一致。为训练与评测构建 **CODaC-Video**：10 万条视频，带稠密相机位姿与 3D 物体轨迹标注。

**实验与结果**

- 相机–物体联合控制（Table 1，两套重建评测管线 SAM3+ViPE / VGGT-Omega+CoTracker3）：本方法（Cosmos3）RotErr **0.31°/0.34°**、TransErr **1.59%/1.55%**、ObjErr **4.9%/5.0%**，全部指标最低。
- 对比基线：ATI ObjErr 7.8%/7.6%、Wan-Move 9.1%/8.8%、VerseCrafter 10.9%/10.1%、SymphoMotion 14.3%/12.2%；相对最优基线物体轨迹误差降低约 **37%**。
- 视频质量 FVD：本方法 **87**（Wan 骨干 99），基线 127–172。
- 相同 Wan2.1-I2V-14B 骨干下（Ours (Wan)）仍取得 ObjErr 7.6%/6.8% 与 FVD 99，说明增益**不只来自更强骨干**。
- 参考图物体插入：**94%** 的评分确认轨迹遵循与参考保真；**99%** 的决定性比较偏好 CODaC。

**创新点与贡献**　用单一「稀疏 3D 笔画」接口同时控制相机与多物体轨迹，避免显式建模物体几何/关节；把该接口扩展到参考图引导的视频物体插入，兼顾场景保持与外观保真；发布 CODaC-Video（10 万视频、稠密相机位姿 + 3D 物体轨迹），填补联合控制评测的空白；在两种骨干与两套重建管线下都取得最低误差与最佳 FVD，结论不依赖单一评测管线。

**局限与风险**　（作者承认）生成视频仍有伪影，部分反映预训练生成器能力上限；评测依赖重建管线（ViPE/CoTracker3）测轨迹误差，**重建失败帧被剔除并取中位数**，可能低估困难轨迹的误差；稀疏笔画对快速自遮挡、物体间穿插等复杂动力学的可控性未单独量化；未报告推理成本与显存。

**可复现性**　CODaC-Video（10 万条带相机位姿与 3D 物体轨迹标注）为本文贡献数据集；摘要未给代码仓库地址。

**行动建议**　做虚拟拍摄、镜头预演或 AR 视频合成的团队读 §3.2–3.4 与 Table 1；可直接复用「稀疏 3D 笔画 → 相机感知提示」这一接口做自家控制层，但需自测推理时延与多物体遮挡场景。

---

## 四、当日全量 7 维度对比表

权重 IMP0.20·NOV0.20·TEC0.15·EXP0.15·PER0.15·TRL0.08·REP0.07；档位 S 需 ≥4.20 **且** blockbuster=true，A 3.60–4.20，B 3.00–3.60，C <3.00。排序为加权总分降序（同分按 IMP、NOV、id 升序）。证据等级 L0=arXiv HTML 全文、L1=ar5iv 降级。

| # | 论文 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档位 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:--:|
| 1 | [2612.10865](https://arxiv.org/abs/2612.10865) Structure-from-Motion by Looping a Feedforward Transformer | 重建与SLAM | 5 | 4 | 5 | 5 | 4 | 4 | 5 | **4.57** | S |
| 2 | [2612.10095](https://arxiv.org/abs/2612.10095) Catching and Repairing Parallax Blindness in Feed-Forward 3D | 重建与SLAM | 4 | 4 | 5 | 5 | 5 | 3 | 3 | **4.30** | S |
| 3 | [2612.08203](https://arxiv.org/abs/2612.08203) AtlasField: Learning Textured 3D Assets as Continuous Atlase | 内容生成 | 4 | 4 | 5 | 5 | 4 | 3 | 3 | **4.15** | A |
| 4 | [2612.10443](https://arxiv.org/abs/2612.10443) PIS: Pose-Interpolation Smoothness for Skinning Weight Refin | 化身与人体 | 4 | 4 | 5 | 4 | 5 | 3 | 3 | **4.15** | A |
| 5 | [2612.10626](https://arxiv.org/abs/2612.10626) MemWin: Training-Free Online Inference for Feed-Forward 4D M | 重建与SLAM | 4 | 4 | 4 | 5 | 4 | 4 | 4 | **4.15** | A |
| 6 | [2612.08790](https://arxiv.org/abs/2612.08790) PhotoKoopman-ODE: Photometrically Calibrated Dual-Scale 3D G | 世界模型与仿真 | 4 | 4 | 5 | 5 | 4 | 2 | 3 | **4.07** | A |
| 7 | [2612.11709](https://arxiv.org/abs/2612.11709) WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild | 感知与认知 | 4 | 4 | 4 | 5 | 4 | 3 | 4 | **4.07** | A |
| 8 | [2612.08153](https://arxiv.org/abs/2612.08153) SwiftEvGS: Efficient Event-Based Pose-Free Gaussian Splattin | 重建与SLAM | 4 | 4 | 4 | 4 | 5 | 3 | 3 | **4.00** | A |
| 9 | [2612.08229](https://arxiv.org/abs/2612.08229) CondGaze: Field-Mediated Gaze Forecasting and Generation in  | 感知与认知 | 4 | 4 | 4 | 5 | 4 | 3 | 3 | **4.00** | A |
| 10 | [2612.08504](https://arxiv.org/abs/2612.08504) CODaC: Controlling Objects, Dynamics and Cameras in Video Ge | 内容生成 | 4 | 4 | 4 | 4 | 5 | 3 | 3 | **4.00** | A |
| 11 | [2612.08657](https://arxiv.org/abs/2612.08657) OVGGT++: Stable KV-Cache Retention for Constant-Cost Streami | 重建与SLAM | 4 | 4 | 4 | 4 | 4 | 4 | 4 | **4.00** | A |
| 12 | [2612.08678](https://arxiv.org/abs/2612.08678) Harness4D: Closed-Loop 4D Perception, Physical Verification, | 重建与SLAM | 4 | 4 | 4 | 4 | 4 | 4 | 4 | **4.00** | A |
| 13 | [2612.08816](https://arxiv.org/abs/2612.08816) Motion Streaming Needs Less History: A Future-Driven Model f | 化身与人体 | 4 | 4 | 4 | 4 | 5 | 3 | 3 | **4.00** | A |
| 14 | [2612.09555](https://arxiv.org/abs/2612.09555) Transformer-Based Joint Entropy Modeling for Progressive Los | 系统与平台 | 4 | 4 | 4 | 4 | 5 | 3 | 3 | **4.00** | A |
| 15 | [2612.10951](https://arxiv.org/abs/2612.10951) VoLoDSplat: Voxel-based Hierarchical Feed-forward Gaussian S | 神经渲染 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | **4.00** | A |
| 16 | [2612.10018](https://arxiv.org/abs/2612.10018) EgoWAVE: Eye and Head Motion Decide When and Where to Encode | 交互与输入 | 4 | 4 | 4 | 4 | 4 | 4 | 3 | **3.93** | A |
| 17 | [2612.09386](https://arxiv.org/abs/2612.09386) EgoMax3D: Evidence-Guided Correction of High-Uncertainty Joi | 化身与人体 | 4 | 4 | 4 | 5 | 3 | 3 | 4 | **3.92** | A |
| 18 | [2612.09691](https://arxiv.org/abs/2612.09691) Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded | 感知与认知 | 4 | 4 | 4 | 4 | 4 | 3 | 4 | **3.92** | A |
| 19 | [2612.10442](https://arxiv.org/abs/2612.10442) DressFlow: Unifying Geometry and Motion for Dynamic Garment  | 化身与人体 | 4 | 4 | 4 | 4 | 4 | 3 | 4 | **3.92** | A |
| 20 | [2612.11369](https://arxiv.org/abs/2612.11369) FootAnchor: Gait-Grounded Metric Scale Refinement for Online | 化身与人体 | 4 | 4 | 4 | 4 | 4 | 3 | 4 | **3.92** | A |
| 21 | [2612.08009](https://arxiv.org/abs/2612.08009) CamLoop4D: Controllable 4D Scene Generation by Closing the C | 内容生成 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | **3.85** | A |
| 22 | [2612.08348](https://arxiv.org/abs/2612.08348) RoomActor: Metric Human Motion from a Single Photograph and  | 化身与人体 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A |
| 23 | [2612.09356](https://arxiv.org/abs/2612.09356) STAROcc: Structural Semantic Attraction-Resistant Modeling f | 感知与认知 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A |
| 24 | [2612.09874](https://arxiv.org/abs/2612.09874) 3D Consistency Tokens: Explicit Geometric Anchors for Feedfo | 神经渲染 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A |
| 25 | [2612.10577](https://arxiv.org/abs/2612.10577) StructRecon: Robust Prior-Guided Neural Mapping under Trajec | 重建与SLAM | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A |
| 26 | [2612.10637](https://arxiv.org/abs/2612.10637) SONATINE: Spatial Audio Understanding via Tool-Integrated Re | 触觉与多模态 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A |
| 27 | [2612.10836](https://arxiv.org/abs/2612.10836) AffordArt: Generating Interaction-Ready Articulated 3D Asset | 内容生成 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | **3.85** | A |
| 28 | [2612.11021](https://arxiv.org/abs/2612.11021) MonoManiac: A Discriminative Method for Flying-Pixel-Free Mo | 感知与认知 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | **3.85** | A |
| 29 | [2612.11389](https://arxiv.org/abs/2612.11389) Just Point Transformers | 感知与认知 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | **3.85** | A |
| 30 | [2612.11499](https://arxiv.org/abs/2612.11499) HoloCode: A Code-Centric Multi-Agent Framework for Image-to- | 内容生成 | 4 | 4 | 4 | 3 | 4 | 4 | 3 | **3.78** | A |
| 31 | [2612.08637](https://arxiv.org/abs/2612.08637) TeamEgoWAM: A Joint World-Action Model for Egocentric Teams | 世界模型与仿真 | 4 | 4 | 4 | 4 | 4 | 2 | 3 | **3.77** | A |
| 32 | [2612.10571](https://arxiv.org/abs/2612.10571) Factor Forcing: Distillation Beyond Teacher Matching for Str | 化身与人体 | 4 | 4 | 4 | 4 | 4 | 2 | 3 | **3.77** | A |
| 33 | [2612.11598](https://arxiv.org/abs/2612.11598) EgoIDK: Benchmarking Abstention under Missing Visual Evidenc | 评估与数据集 | 4 | 4 | 4 | 5 | 2 | 3 | 4 | **3.77** | A |
| 34 | [2612.11717](https://arxiv.org/abs/2612.11717) PointSplatV2: Query-Based Feed-Forward 4D Gaussian Reconstru | 神经渲染 | 4 | 4 | 4 | 4 | 4 | 2 | 3 | **3.77** | A |
| 35 | [2612.10476](https://arxiv.org/abs/2612.10476) Single-Image Avatars as Neural Dynamical Systems | 化身与人体 | 4 | 5 | 4 | 3 | 3 | 3 | 3 | **3.75** | A |
| 36 | [2612.08438](https://arxiv.org/abs/2612.08438) GeoFix: Repairing Sparse-View 3DGS Renders with Multi-View G | 神经渲染 | 3 | 4 | 4 | 4 | 4 | 3 | 4 | **3.72** | A |
| 37 | [2612.08858](https://arxiv.org/abs/2612.08858) EgoLayout: Towards a Structured Human-Understandable Scene R | 感知与认知 | 3 | 4 | 4 | 4 | 4 | 3 | 4 | **3.72** | A |
| 38 | [2612.08135](https://arxiv.org/abs/2612.08135) Waypoint-2: A Separable Causal Video World Model for Real-Ti | 世界模型与仿真 | 4 | 4 | 4 | 3 | 4 | 3 | 3 | **3.70** | A |
| 39 | [2612.08160](https://arxiv.org/abs/2612.08160) Kinematics-Enhanced Global Human Motion Capture with a Movin | 化身与人体 | 4 | 4 | 3 | 4 | 4 | 3 | 3 | **3.70** | A |
| 40 | [2612.08518](https://arxiv.org/abs/2612.08518) EverWorld: Explore, Interact, and Revisit a Persistent World | 世界模型与仿真 | 4 | 4 | 4 | 3 | 4 | 3 | 3 | **3.70** | A |
| 41 | [2612.08726](https://arxiv.org/abs/2612.08726) AIR: Agentic Inverse Rendering of Indoor Lighting and Materi | 渲染与显示 | 4 | 4 | 3 | 3 | 4 | 4 | 4 | **3.70** | A |
| 42 | [2612.08809](https://arxiv.org/abs/2612.08809) PanoPact: Grounding Video World Models with Panoramic Memory | 世界模型与仿真 | 4 | 4 | 4 | 3 | 4 | 3 | 3 | **3.70** | A |
| 43 | [2612.09218](https://arxiv.org/abs/2612.09218) StareToPair: Secure Group Pairing in Extended Reality Throug | 系统与平台 | 4 | 4 | 4 | 4 | 3 | 3 | 3 | **3.70** | A |
| 44 | [2612.09463](https://arxiv.org/abs/2612.09463) NativeTouch: Native Tactile Alignment with the MLLM Hierarch | 触觉与多模态 | 4 | 4 | 4 | 3 | 4 | 3 | 3 | **3.70** | A |
| 45 | [2612.10200](https://arxiv.org/abs/2612.10200) Light Shouldn't Distort Geometry in Feed-Forward 3D Reconstr | 重建与SLAM | 4 | 4 | 4 | 4 | 4 | 2 | 2 | **3.70** | A |
| 46 | [2612.10299](https://arxiv.org/abs/2612.10299) ScanRepair: Benchmarking Agentic Recovery of Missing Surface | 评估与数据集 | 4 | 4 | 4 | 4 | 2 | 4 | 4 | **3.70** | A |
| 47 | [2612.11034](https://arxiv.org/abs/2612.11034) VibeShaping: Visual-Physical 3D Scene Reconstruction from a  | 重建与SLAM | 4 | 4 | 4 | 3 | 4 | 3 | 3 | **3.70** | A |
| 48 | [2612.11062](https://arxiv.org/abs/2612.11062) HOI-GPT: Agentic 4D Hand-Object Reconstruction | 化身与人体 | 4 | 4 | 4 | 4 | 4 | 2 | 2 | **3.70** | A |
| 49 | [2612.11094](https://arxiv.org/abs/2612.11094) GVF: XYT 3D Gaussian Video Field for Generic Video Represent | 神经渲染 | 4 | 4 | 4 | 4 | 3 | 3 | 3 | **3.70** | A |
| 50 | [2612.08164](https://arxiv.org/abs/2612.08164) DAH-GS: Degradation-Aware Hyperspectral Gaussian Splatting f | 神经渲染 | 3 | 4 | 4 | 4 | 3 | 4 | 4 | **3.65** | A |
| 51 | [2612.08903](https://arxiv.org/abs/2612.08903) What Matters in sEMG-to-Pose Decoding? An empirical Study vi | 交互与输入 | 4 | 3 | 4 | 5 | 3 | 2 | 3 | **3.57** | B |
| 52 | [2612.10366](https://arxiv.org/abs/2612.10366) SemWM: Data-Efficient Streaming World Models with Semantic A | 世界模型与仿真 | 4 | 3 | 4 | 4 | 4 | 2 | 3 | **3.57** | B |
| 53 | [2612.08303](https://arxiv.org/abs/2612.08303) A Video Diffusion Transformer as a Better Gaussian Atlas Gen | 内容生成 | 3 | 4 | 4 | 4 | 4 | 2 | 3 | **3.57** | B |
| 54 | [2612.09748](https://arxiv.org/abs/2612.09748) ViPFixer: View-Aware Video Diffusion with Anchored Photograp | 神经渲染 | 4 | 4 | 4 | 4 | 3 | 2 | 2 | **3.55** | B |
| 55 | [2612.10398](https://arxiv.org/abs/2612.10398) VSurf: Feed-forward Visual Surface Learning with Structured  | 重建与SLAM | 4 | 4 | 4 | 4 | 3 | 2 | 2 | **3.55** | B |
| 56 | [2612.10725](https://arxiv.org/abs/2612.10725) InRaST: Accelerating Gaussian-Splatting SLAM with In-Rasteri | 重建与SLAM | 4 | 4 | 4 | 3 | 4 | 2 | 2 | **3.55** | B |
| 57 | [2612.10959](https://arxiv.org/abs/2612.10959) 3DE-Agent: Toward Universal Instruction-Driven Agentic 3D Ed | 内容生成 | 4 | 4 | 4 | 3 | 3 | 3 | 3 | **3.55** | B |
| 58 | [2612.11115](https://arxiv.org/abs/2612.11115) SceneFabric: Compiling Language into Executable Dynamic Scen | 世界模型与仿真 | 4 | 4 | 4 | 3 | 3 | 3 | 3 | **3.55** | B |
| 59 | [2612.11133](https://arxiv.org/abs/2612.11133) TSDF Surface Verification in Stereo SLAM | 重建与SLAM | 3 | 3 | 4 | 4 | 5 | 2 | 3 | **3.52** | B |
| 60 | [2612.08049](https://arxiv.org/abs/2612.08049) Specification Choices for Egocentric SLAM Capture Devices: A | 系统与平台 | 4 | 3 | 3 | 5 | 3 | 3 | 3 | **3.50** | B |
| 61 | [2612.08223](https://arxiv.org/abs/2612.08223) WireDiT: A Vertex-Slot Diffusion Transformer for 3D Wirefram | 重建与SLAM | 3 | 4 | 4 | 3 | 3 | 4 | 4 | **3.50** | B |
| 62 | [2612.09141](https://arxiv.org/abs/2612.09141) Explicit Contact Fields: Cross-Sensor Tactile Representation | 触觉与多模态 | 3 | 4 | 4 | 3 | 4 | 3 | 3 | **3.50** | B |
| 63 | [2612.09495](https://arxiv.org/abs/2612.09495) From Unified Scene Tokens to Adaptive Gaussians for Compact  | 重建与SLAM | 3 | 4 | 4 | 4 | 4 | 2 | 2 | **3.50** | B |
| 64 | [2612.09587](https://arxiv.org/abs/2612.09587) QuadLoom: Agentic Edge-Flow Planning and Construction for Qu | 内容生成 | 3 | 4 | 4 | 4 | 3 | 3 | 3 | **3.50** | B |
| 65 | [2612.08017](https://arxiv.org/abs/2612.08017) EgoRecall: 3D Visual Grounding from Streaming Egocentric Obs | 感知与认知 | 4 | 4 | 4 | 4 | 1 | 3 | 4 | **3.47** | B |
| 66 | [2612.08339](https://arxiv.org/abs/2612.08339) Adaptive Octree Contouring for Scalable High-Fidelity Mesh R | 内容生成 | 4 | 4 | 4 | 3 | 3 | 2 | 3 | **3.47** | B |
| 67 | [2612.10359](https://arxiv.org/abs/2612.10359) OVSQA: No-Reference Quality Assessment for Novel View Synthe | 评估与数据集 | 3 | 3 | 4 | 4 | 4 | 3 | 3 | **3.45** | B |
| 68 | [2612.09224](https://arxiv.org/abs/2612.09224) Toward Automated UI-Attack Vetting of WebXR Apps | 系统与平台 | 4 | 4 | 4 | 2 | 3 | 3 | 3 | **3.40** | B |
| 69 | [2612.11716](https://arxiv.org/abs/2612.11716) EVATalk: Accurate and Diverse Speech-driven 3D Facial Animat | 化身与人体 | 3 | 3 | 4 | 4 | 4 | 3 | 2 | **3.38** | B |
| 70 | [2612.08113](https://arxiv.org/abs/2612.08113) WavNAF: Learning Wave Propagation Priors for Neural Acoustic | 神经渲染 | 3 | 4 | 4 | 3 | 3 | 3 | 3 | **3.35** | B |
| 71 | [2612.08739](https://arxiv.org/abs/2612.08739) SDFleap: Neural SDF Just Needs a Good Start | 重建与SLAM | 3 | 4 | 3 | 3 | 4 | 3 | 3 | **3.35** | B |
| 72 | [2612.09524](https://arxiv.org/abs/2612.09524) ParS3R: Feed-Forward Part-Aware Hierarchical Semantic 3D Sce | 重建与SLAM | 3 | 4 | 3 | 4 | 4 | 2 | 2 | **3.35** | B |
| 73 | [2612.10413](https://arxiv.org/abs/2612.10413) SuperArt: Articulated Object Decomposition with Consistent S | 内容生成 | 3 | 4 | 4 | 3 | 3 | 3 | 3 | **3.35** | B |
| 74 | [2612.10607](https://arxiv.org/abs/2612.10607) Compact CSG Abstraction of 3D Shapes with Differentiable Hal | 内容生成 | 3 | 4 | 4 | 3 | 3 | 3 | 3 | **3.35** | B |
| 75 | [2612.09212](https://arxiv.org/abs/2612.09212) Geometry-Aware Token Reduction for Zero-Shot Monocular Depth | 感知与认知 | 3 | 3 | 4 | 4 | 2 | 4 | 4 | **3.30** | B |
| 76 | [2612.10270](https://arxiv.org/abs/2612.10270) IntrinsicGrid: Fast Material-Aware 3D Intrinsic Decompositio | 神经渲染 | 3 | 3 | 4 | 3 | 4 | 3 | 3 | **3.30** | B |
| 77 | [2612.10824](https://arxiv.org/abs/2612.10824) PMVSplat: Pyramidal Multi-View Stereo-Based Generalizable 3D | 神经渲染 | 3 | 3 | 3 | 4 | 3 | 4 | 4 | **3.30** | B |
| 78 | [2612.10864](https://arxiv.org/abs/2612.10864) DMVA-GS: Depth-guided Generalizable 3D Gaussian Splatting wi | 神经渲染 | 3 | 3 | 3 | 4 | 3 | 4 | 4 | **3.30** | B |
| 79 | [2612.11255](https://arxiv.org/abs/2612.11255) RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian | 重建与SLAM | 4 | 3 | 3 | 3 | 4 | 3 | 2 | **3.28** | B |
| 80 | [2612.08944](https://arxiv.org/abs/2612.08944) VisNet: Projective Geometry-View Fusion for Point Cloud Visi | 感知与认知 | 3 | 3 | 4 | 4 | 3 | 2 | 3 | **3.22** | B |
| 81 | [2612.08033](https://arxiv.org/abs/2612.08033) GazeSync: Reproducible Synchronization of Screen Interaction | 交互与输入 | 3 | 3 | 4 | 3 | 2 | 4 | 4 | **3.15** | B |
| 82 | [2612.08286](https://arxiv.org/abs/2612.08286) Triangulation-Guided and Adaptive Matching for 3DGS Surface  | 重建与SLAM | 3 | 3 | 4 | 4 | 2 | 3 | 3 | **3.15** | B |
| 83 | [2612.11220](https://arxiv.org/abs/2612.11220) Evaluating the Usability of Password Managers in Virtual Rea | 交互与输入 | 3 | 3 | 3 | 5 | 2 | 3 | 3 | **3.15** | B |
| 84 | [2612.08218](https://arxiv.org/abs/2612.08218) EgoHome: Benchmarking Fine-Grained Egocentric Annotations ac | 评估与数据集 | 4 | 3 | 3 | 3 | 2 | 3 | 4 | **3.12** | B |
| 85 | [2612.10215](https://arxiv.org/abs/2612.10215) T-LRM: teporal-aware LRM for multi-view dynamic scene recons | 重建与SLAM | 3 | 3 | 4 | 3 | 3 | 2 | 3 | **3.07** | B |
| 86 | [2612.11483](https://arxiv.org/abs/2612.11483) Placing the Bottleneck: Spatial Latent Scene Representations | 世界模型与仿真 | 3 | 3 | 4 | 3 | 3 | 2 | 3 | **3.07** | B |
| 87 | [2612.08793](https://arxiv.org/abs/2612.08793) LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via F | 重建与SLAM | 4 | 3 | 3 | 3 | 3 | 2 | 2 | **3.05** | B |
| 88 | [2612.08949](https://arxiv.org/abs/2612.08949) SplatStamp: Multi-View Visible Watermarking for Feed-Forward | 神经渲染 | 3 | 3 | 4 | 3 | 2 | 3 | 3 | **3.00** | B |
| 89 | [2612.09540](https://arxiv.org/abs/2612.09540) A Crop Is a Camera Change: Auditing Preprocessing-Induced Ge | 重建与SLAM | 3 | 3 | 3 | 3 | 3 | 3 | 3 | **3.00** | B |
| 90 | [2612.10082](https://arxiv.org/abs/2612.10082) RePDepth: Redesigning Lightweight Monocular Depth Estimation | 感知与认知 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | **3.00** | B |
| 91 | [2612.08116](https://arxiv.org/abs/2612.08116) SplatSound: Synchronized Audio-Visual Scenes with 3D Gaussia | 神经渲染 | 3 | 4 | 3 | 2 | 3 | 2 | 3 | **2.97** | C |
| 92 | [2612.10300](https://arxiv.org/abs/2612.10300) FALD-Stereo: Frequency-Aware Low-Rank Distillation for Effic | 感知与认知 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | **2.93** | C |
| 93 | [2612.09190](https://arxiv.org/abs/2612.09190) Touch Is Not Enough: Context-Dependent Interpretation and Pr | 触觉与多模态 | 3 | 3 | 3 | 3 | 3 | 2 | 3 | **2.92** | C |
| 94 | [2612.10899](https://arxiv.org/abs/2612.10899) Mathes: Multi-Agent Tool Harness Framework with Evolving Str | 重建与SLAM | 3 | 4 | 3 | 3 | 2 | 2 | 2 | **2.90** | C |
| 95 | [2612.08285](https://arxiv.org/abs/2612.08285) Multi-modal LLMs for Nuanced Analysis of Human Behavior in V | 交互与输入 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | **2.85** | C |
| 96 | [2612.10796](https://arxiv.org/abs/2612.10796) UniScene: A Unified Generative Scene Model for Jointly Predi | 内容生成 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | **2.85** | C |
| 97 | [2612.08557](https://arxiv.org/abs/2612.08557) PI-SAE: Aligning Sparse Autoencoders with Shape-Part Concept | 感知与认知 | 3 | 4 | 3 | 2 | 3 | 1 | 2 | **2.82** | C |
| 98 | [2612.10681](https://arxiv.org/abs/2612.10681) LE-Filter: Reimagining 3D Point Cloud Denoising through Bije | 感知与认知 | 3 | 3 | 3 | 3 | 3 | 1 | 2 | **2.77** | C |
| 99 | [2612.08881](https://arxiv.org/abs/2612.08881) What Do Foundation Models Know About Physics? | 感知与认知 | 4 | 3 | 3 | 3 | 1 | 2 | 2 | **2.75** | C |
| 100 | [2612.08126](https://arxiv.org/abs/2612.08126) Natural-Image Stereograms for Feed-Forward 3D Models | 评估与数据集 | 3 | 3 | 3 | 3 | 1 | 1 | 3 | **2.54** | C |
| 101 | [2612.09752](https://arxiv.org/abs/2612.09752) Sparse Scene Encoding with Foveated View Set Transformers | 感知与认知 | 3 | 4 | 3 | 2 | 1 | 1 | 2 | **2.52** | C |
| 102 | [2612.09004](https://arxiv.org/abs/2612.09004) 3DGS Compression Framework: A Tutorial for the curious | 系统与平台 | 2 | 2 | 3 | 2 | 2 | 4 | 5 | **2.52** | C |
| 103 | [2612.10668](https://arxiv.org/abs/2612.10668) The more the better? Multisensory redundant mappings to conv | 触觉与多模态 | 2 | 3 | 3 | 3 | 2 | 1 | 2 | **2.42** | C |

---

## 五、覆盖率校验与筛选过程

### 5.1 三关结果

| 关 | 判据 | 数值 | 结论 |
|---|---|---|---|
| 门① 同质 | 最大 Jaccard < 0.62 | **0.364**（2612.11034 vs 库内 arXiv:2606.03994） | PASS |
| 门② 赛道 | Top10 ≥5 赛道 | **5 赛道**（重建4/内容2/感知2/化身1/世界模型1） | PASS（未回补） |
| 门③ 天花板 | today_max ≥ 库内近 30 天 Top10 均分 | **4.57 vs 4.493**（margin +0.077） | **重磅日，授予 2 篇 S** |

门① Top5 相似对：2612.11034↔arXiv:2606.03994 0.364；2612.10824↔arXiv:2610.35902 0.333；2612.10200↔arXiv:2611.26493 0.333；2612.08949↔arXiv:2610.20590 0.316；2612.10951↔arXiv:2611.02658 0.294。最高值 0.364 距阈值 0.62 有大幅余量，本批无「同题重做」。

门③ 口径细节（须与 `data/gates_1209.json` 一致）：窗口 [2026-11-09, 2026-12-09) 半开，入窗 **927 条**，按 batch 剔除本次追加批；库内该窗口 Top10 均分 4.493（Top10 内部有三篇 4.57：arXiv:2611.11169 / 2611.32198 / 2611.36099）。因此本批 LoopMap 的 4.57 **只是追平历史最高分**，真正突破的是「Top10 均分」这一聚集度指标——这一点必须明说，否则容易被读成「本批出现史上最强论文」。

### 5.2 本批形态：厚腰 + 双 S，且 A 档内部高度聚集

103 篇里 A 档 48 篇（3.60–4.20），B 档 40 篇，C 档 13 篇，均值 3.529。分值分布高度聚集：**3.70 上 12 篇、3.85 上 9 篇、4.00 上 8 篇**，4.15 上 3 篇，4.07 上 2 篇——即 103 篇中有 32 篇（31%）落在 3.70–4.00 这三个刻度上。

**诚实说明（这决定了本批的形态）**：本批 **NOV=5 仅 1 篇**（`2612.10476` 单图像化身作为神经动力系统 NeuAvatar，3.75/A）；连排名第 1 的 LoopMap 创新维也只记 4（「循环 + 重注入观测锚」在循环重建系已有雏形，其贡献在**归因与配方化**而非全新机制）。换句话说，**A 档里 48 篇的高分主要来自 TEC/EXP/PER 三轴（工程完整、实验扎实、性能领先），不是来自范式突破**——这是「厚腰」的结构性原因，也是本批 Top10 第 3–10 名全部落在 4.00–4.15、彼此差距不足 0.15 的原因。评分未为拉开分布而拔高；S 的授予严格读取 `gates_1209.json` 的 `gate3.blockbuster`（四项留痕：`heavy_day_raw`/`margin`/`blockbuster`/`s_awarded`），而非「today_max 高就给」。

### 5.3 残差复核

- 扫描 `data/nonxr_1209.json` **1,019 条**（切片 6 批，3 组并行逐条通读，编号 1–1019 无缺无重），疑似漏检 **75 条（7.36%）**，采纳 **20 条**（只报警不入库 → 采纳者一律重走全文抓取 + 评分）。
- 7.36% 低于 12% 升级线，**未触发关键词表调整**；但与 12-08 批的 4.8%、11-27 的 4–5% 相比明显抬升，值得盯住。75 条疑似按赛道：重建与SLAM 21、内容生成 17、化身与人体 14、世界模型与仿真 10、感知与认知 4、评估与数据集 3、神经渲染 3、交互与输入 1、渲染与显示 1、触觉与多模态 1。
- 采纳 20 条（按赛道）：重建与SLAM 6、内容生成 5、世界模型与仿真 3、化身与人体 3、感知与认知 1、交互与输入 1、渲染与显示 1。**这 20 条里有 13 条落在 A 档及以上（S 1 / A 12），仅 5 条 B、2 条 C**——其中 `2612.10865`（第 1，S）、`2612.11709`（第 7，A）进 Top10，`2612.08657`/`2612.08678`/`2612.08816` 三条并列 4.00 但因门②多样性排序未进 Top10。**残差桶里藏着当日最高分论文**，这一事实本身就说明关键词层的漏检代价不可忽略。
- **判读**：漏检集中在「4D 场景生成 / 世界模型 / 铰接 3D 资产」三类表述（如 `CamLoop4D`、`EverWorld`、`PanoPact`、`AffordArt`、`SceneFabric`），这些标题常不含 XR/3D 关键词。**这已是连续第三批把「世界模型 + 持久/重访」列为最大漏检源**；按用户既定红线，连续 3 日 rate >12% 才升级上报——本批 7.36% 未触线，但**漏检结构已稳定复现，建议下批把 `world model`、`4D scene`、`articulated asset` 三个组合提为摘要级必备词**，而不是继续靠残差兜底。

---

## 六、附录

### 6.1 数据源与采集

**listing 对账（`scripts/audit_listing_1209.py`，7 分类 `show=500`，逐分类 `declared=got`）**

- cs.CV：最新 **2026-12-08**；12-08 组 **540/540**（首页 500 + `skip=500` 补 40）；12-07 组已被 12-08 大组挤出首页（`declared=None`，另由 `audit_prev1207_paged_1209.py` 分页补采 **227/227**）；12-09 组 `declared=None`。
- cs.AI：最新 2026-12-08；12-08 组 **551/551**（首页 500 + 补 51）；12-07 组同样被挤出（分页补采 **219/219**）；12-09 组 `declared=None`。
- cs.GR：最新 2026-12-08；12-08 组 32/32；12-07 组 6/6；12-09 组 `declared=None`。
- cs.HC：最新 2026-12-08；12-08 组 66/66；12-07 组 20/20；12-09 组 `declared=None`。
- cs.MM：最新 2026-12-08；12-08 组 17/17；12-07 组 4/4；12-09 组 `declared=None`。
- cs.RO：最新 2026-12-08；12-08 组 253/253；12-07 组 74/74；12-09 组 `declared=None`。
- eess.IV：最新 2026-12-08；12-08 组 35/35；12-07 组 11/11；12-09 组 `declared=None`。
- 合计：12-08 组 **1,494 槽位 / 1,223 篇唯一**（7 分类 `ok_cats=7/7`，无 `exit 2`）。

**RSS 与覆盖**

- RSS 7/7 分类成功：`--no-filter` 去重 **1,825 条**（new 867 / cross 356 / replace 602），`published` 全为 2026-12-08。
- 陈旧性判定：与上一批 `data/raw/2026-12-08_all.jsonl`（689 条）比对 `cur_only=**1807**` → **非陈旧 feed**。
- listing 1,223 篇在 RSS 全量中覆盖率 **1.0000（缺收 0）** → 摘要级过滤直接使用 RSS 全量，未走 API `id_list`（规避 429 静默丢批）。

### 6.2 剔除与降级清单

**（1）人工剔除非 XR 121 篇**（KW 145 + 标题扩展 59 = 204 候选 → 保留 83）。理由以「泛 CV/图像与视频生成（无 3D 表示）、机器人操作与 VLA、医疗影像、遥感与地理信息、UAV/自动驾驶、GUI 与文档 agent、语音与 NLP、量子/地球物理/材料」为主，逐条明细：

- `2612.08003`：Contour-Driven Attention Mechanisms for Improved Cross-Modal I… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08051`：Modular Geometric Complementary Filtering of Distributed IMUs … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08063`：TACT: Tracking Asking Cost over Time for Personalized Clarific… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08104`：Do We Need Autoregression for Token-Based Speech Enhancement? ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08155`：CS:WM: A Coactive Code World Model for Multi-Agent Environment… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08175`：Anatomical Support in Sparse-View X-ray-to-CT Reconstruction: … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08215`：From a Few Demos to the Whole Table: Active Noise Maps for Spa… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08334`：A frame-event multimodal sensor-fusion approach for low-latenc… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08337`：Beyond the Tool Tip: Arm and Grasp Kinematics Distinguish Surg… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08369`：Gate Presence Is Not a Safety Invariant: Semantic Floors for S… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08462`：Remember Where It Was: Language-Indexed Spatial Memory for Emb… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08487`：PLAID: Patch Gaussian Latent Discriminant Modeling for Few-Sho… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08574`：Dynamic Airspace: A Benchmark for 4D Semantic Occupancy Genera… ｜UAV 4D 占据世界模型（无人机域）
- `2612.08611`：Vision-Based Punch Evasion and Rapid Stance Recovery for Human… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08651`：ESM-VLA: Event-Linked Spatial Memory for Hierarchical Robot Ma… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08660`：SpatialNav: Revisit-Aware Spatial Exploration with Active View… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08689`：SG2Dex: Transferring Gripper VLAs to Dexterous Hands via Selec… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08757`：Voxel Entropy for Efficient Individual Tree Stem Detection ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08766`：Social Harness: Continual Self-Improvement for Robot Social In… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08791`：Beyond Missing Modalities: A Dynamic Target-Evidence Degradati… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08832`：How Far Is an IK Solution from the Closest Reachable Pose? Cer… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08917`：MaskTag: A Self-Referenced Passive Interface for Respiratory H… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.08946`：$\Delta$-Plan: World-Model Planning Before the Next Frame via … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09014`：SARA: Spatially-Aware Relation Alignment with Dynamic Scope Co… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09018`：SpaDAG: Planning and Learning with Checkable Task Graphs for S… ｜VLM 工具调用空间推理（agent 规划）
- `2612.09021`：NORTH: a training-free Near-identical Object mask Recovery and… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09034`：Verbind: A Universal Spatial Client and Consent-Gated Runtime … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09116`：EvoTac-VLA: Unifying Interaction Foresight and Contact Dynamic… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09138`：THING: Driving Frozen Vision-Based Robot Policies by Active To… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09151`："The Robot Was Listening to Me": Exploring Neurodivergent User… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09160`：When Geometry Is Not Enough: Expressivity Limits of Fisher-Met… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09193`：Beyond Decodability: Understanding LLM-Generated Affective Tou… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09231`：OmniDiMM: Bridging 1D, 2D, and 3D with Any-to-Any Multimodal M… ｜通用 1D/2D/3D 多模态生成（非 XR）
- `2612.09232`：Swim-out-of-Sim: Precise and Robust Underwater Manipulation wi… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09240`：Who Controls What in Human-Robot Manipulation? A Framework and… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09378`：Robo3DSG: Benchmarking Spatial Understanding in Vision-Languag… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09404`：Self-Correcting Extraction from Handwritten Forms via External… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09411`：Positive-only geospatial discovery through conditional generat… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09418`：Text2EMG: Text-Conditioned Multichannel sEMG Generation via Fl… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09421`：Beyond Encoder Tokens: Learning Query Prefixes for Autoregress… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09427`：Pseudo-depth-assisted medical image segmentation via branch-sp… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09437`：Hear the Contact: Retargeting Human Hand Motion and Sound to a… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09444`：SoundMimic: Tracking Hand Motion and Contact Sound through a D… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09491`：Bridging Geometry and Parameters: Asymmetric Prior Distillatio… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09518`：On Approximating Universal Representations with Local Orthogon… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09539`：BRIM: Beyond Reference for Identity-Preserving Makeup Synthesi… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09601`：Physics-Aware Retargeting and Minute-Scale Motion Tracking on … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09634`：Depth Hybrid Attention ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09653`：TouchWAM: Unification Unlocks Scale for Tactile Dexterous Worl… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09671`：SAKI: A Zero-Reference Scene-Adaptive Auto-Tuning Framework fo… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09718`：DexWAM: Learning General Dexterous World Action Model from Ego… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09727`：Response-Guided Content Takeover for Multimodal Object Trackin… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09739`：CryoSHARP: A Unified Gaussian Splatting Framework for Homogene… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09755`：CityLoop: Sandbox for Tool-Grounded Urban Navigation ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09794`：Decoupling Spatial Memory in Navigation World Models ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09833`：CatchAnything: Fast Tracking Meets Sparse Memory-Guided MLLM G… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09894`：SCULPT: Spatially Constrained Updates via Learned Perceptual T… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09895`：Ego2Multi: Zero-Shot Transfer from Human Egocentric Demonstrat… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09925`：ConAct: Contact as Action for Multi-Fingered Robot Hand Polici… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09942`：Learning Feedforward Actions with Flow Matching for Remote Mag… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09952`：Tracking in a Pneumatic Soft Robot with Learned Koopman Contro… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.09997`：Uncertainty-Aware 3D Reconstruction of Planetary Surfaces from… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10030`：NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Ca… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10060`：ActuatorTwin: Physics-Guided Actuator Modeling for Sim-to-Real… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10063`：Image Quality, Not Disclosure Labels, Shapes the Credibility o… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10097`：SkillContour: Steering Agent Skill Consolidation with Behavior… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10136`：DexFIT: Force Informed Transfer for Dexterous Manipulation usi… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10186`：DexWavelet: Wavelet-Domain Action Refinement for Dexterous Emb… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10228`：Game Agents Are Zero-Shot Robot Agents: Gamified Embodiment Al… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10232`：IntraRec: Untrained 3D Anomaly Detection via Intra-Instance St… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10279`：Temporally Enhanced Global 3D Human Pose Estimation from Radar… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10325`：Source Motion Forcing for Trajectory-Consistent Causal Video G… ｜因果视频生成（无 3D 表示）
- `2612.10335`：A Contact-Force-Informed Benchmark for Manipulation Relationsh… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10383`：RoadSplat: Feed-forward Road Surface Reconstruction with Meshg… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10438`：TCSC: Time-Consistent Synchronization and Completion for Bridg… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10453`：CleanGuide: Clean-Action-Aligned Guidance for Deployment-Time … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10468`：MapVLM: Hierarchical Map Understanding from Spatial Perception… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10495`：Fused Geospatial Embeddings for Compact Neural Representations… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10497`：Ensemble Detectors with Domain-Adaptive Post-Processing for Si… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10515`：BioMedEureka: Turning Real-World Patient Journeys Into A Self-… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10529`：Mental Chronometry for Vision-Language Models: Claims of Spati… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10533`：ToaSt: Touch as a State for Agentic Robot Manipulation ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10538`：LoRa-MOS: Density-Decay-Robust LiDAR Moving Object Segmentatio… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10543`：gwskills: Curated skills and low-cost Jev routing close the we… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10550`：Dex-DAgger: Correcting Dexterous Hand Policies with a Complian… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10561`：RoboDeliberator: Benchmarking Agentic Cognitive Capabilities i… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10611`：PointSimAD: Training-free Zero-shot 3D Anomaly Detection via I… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10615`：Feasibility Over Force: A Friction-Cone Wrench Representation … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10655`：SparCity: Grounding 3D Generative Priors with Sparse Satellite… ｜城市级数字孪生（自动驾驶/遥感）
- `2612.10702`：EMBODY: From Egocentric Human Demonstrations to Whole-Body Hum… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10741`：WE-Dream: Generalizable Humanoid World-Action Models with Late… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10819`：ROLLER: Unlocking 3D SLAM for Underwater Robots with a Rotatin… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10844`：IPD: Iterative-Prompt Distillation for Online Domain Adaptatio… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10851`：AnySyn: Making Unimodal Generators Any-to-Any Multimodal from … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10888`：ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Loc… ｜视频编辑（3D 代理仅作中间件）
- `2612.10940`：OneExo: From One Demonstration to Generalizable Humanoid Loco-… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10974`：Evaluation of a Cross-Domain SSL-Pretrained Point-Cloud Encode… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.10977`：Hands-on Policy Distillation for Diffusion ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11025`：SPARE: Learning Safety-Aware Shared Control of Quadrotors ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11071`：LynnReal-Omni 2.0: Scaling Agentic Multimodal Video Models wit… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11084`：The Blind Skateboarder: Unlocking Dexterous Robotic Skateboard… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11085`：PRISM: Prompt-Queried Rotation-Equivariant Representations for… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11116`：ClickWise: From Target Presence to Actionability in GUI Ground… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11123`：GeoWeave: Aligned Cross-View Benchmark and Method for 3D City … ｜城市级 3D 生成（自动驾驶/测绘）
- `2612.11224`：Peekaboo: Visibility-Adaptive World-Action Models for Occlusio… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11240`：CEFFYL: Modelling Deformable Object Shape for Improved Point T… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11248`：TunnelWeave: Semantic-Spatial Vision-Language Coupling for Pro… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11283`：A Layered Taxonomy for Industrial Mobile Robots: Determine Wha… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11304`：FM-RAG Fusion: Globally Consistent Open-Vocabulary Hierarchica… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11417`：PhysConSR: Learning Fast Differentiable Physically-Informed Co… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11437`：Rosheta: Can Vision-Language Models Read What Pharmacists Read… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11498`：Humanoid World: A Comprehensive Benchmark for Humanoid Loco-Ma… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11516`：Dual-Branch Adaptation of Geospatial Foundation Models for Sat… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11546`：Surface-Structured Deformation Graphs for Dynamic 3D Gaussian … ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11564`：GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement f… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11628`：SpaVLA: From Explicit 3D Spatial Understanding to Robotic Mani… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11650`：From Words to Rows: Prompt-Conditioned Real-Time Semantic Mapp… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11655`：RaSTAR: Joint Multi-Person Tracking and Interaction-Aware Acti… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11662`：Absence and Presence of Noise-Robust Quantum Learning Advantag… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11705`：ContactForge: Amortizing Dexterous Skill Learning via a Shared… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR
- `2612.11710`：How Should We Scale Visual Generation at Test Time? Depth, Bre… ｜泛 CV/机器人/医疗/遥感/GUI 等非 XR

**（2）旧稿/替换稿未采纳 66 条**（`data/old_replace_1209.json`，`Announce Type=replace` 且不在库内）：按红线「不把旧稿当新稿入馆」全部跳过；本批 `inreg_1209.json` 为 **0 篇**（库内既有论文再公告 0 篇），故无「v2 再公告」类重复。

**（3）降级 4 篇**（`evidence=PARTIAL`）：见 6.3。

### 6.3 证据等级与抓取失败

- 抓取 103 篇（主池 83 + 残差采纳 20），**串行 3s/篇**，无 429/406 阻塞、无抓取失败。
- 证据：**FULL 99（L0 arXiv HTML）+ PARTIAL 4（L1 ar5iv 仅摘要页）**，ABSTRACT_ONLY 0。
- 4 篇 PARTIAL：`2612.08881`（4,576 字符）/ `2612.08793`（5,008）/ `2612.10725`（5,016）/ `2612.10668`（5,086）——均因 arXiv HTML 404 且 ar5iv 只返回摘要页，按摘要级评估并在 7 维表标 `PARTIAL`；其中 `2612.10668`（2.42/C）、`2612.08881`（2.75/C）本就落在 C 档，结论不受证据等级影响；`2612.10725`（3.55/B）、`2612.08793`（3.05/B）分数应视为**下界**。
- `_manifest.json` 覆盖 **103/103**（累计 161 条），抓后断言 `len(_manifest) == 本篇数` 通过，**未复现 O-15 覆盖缺陷**。

### 6.4 与上批次的衔接

- 上批（2026-12-08，处理 12-07 组）定稿 58 篇；本批后累计 **registry 1,861**（+103；S 26 / A 981 / B 659 / C 195）、**notes 1,432**（+90，C 级 13 篇仅入馆不解读）、**daily 100**、**MOC 82**。
- **上一公告组（12-07）复核结论**：权威组 **470 篇**（上批 `newday_1208.json` 中 `day=2026-12-07`），今日复采覆盖 **465 篇**；未入馆 **412 篇全部**落入上批处置集合（`xr_pool_1208` 73 / `nonxr_1208` 397 / `old_replace_1208` 24 / `inreg_1208` 0 / `residual_1208` 19 的并集覆盖），`unhandled = []` → **0 漏网，无需 backfill**。
- 5 篇 `auth_not_recollected`（`2612.06509` / `06718` / `06735` / `07016` / `07380`）经核**均已入馆**（上批 report 中 Top10 含 07380），仅今日分页未覆盖，非遗漏。

### 6.5 遗留与下批注意

1. **12-09 组待下批处理**：本次运行时刻 02:30 早于公告 08:00（北京时间）约 5.5 小时，12-09 组 `declared=None`。下批应处理 **12-09（周三）组**，并在第 1 步对账时先确认 12-09 组完整释放（若首页仍被 12-08 大组挤压，须分页补采）。
2. **关键词盲区已连续三批复现**：世界模型 / 4D 场景生成 / 铰接资产三类表述是稳定漏检源，本批 7.36% 的残差率虽未触 12% 升级线，但结构一致。建议下批将 `world model`、`4D scene`、`articulated`、`revisit` 四个组合提为摘要级必备词，**不要再靠残差兜底**。
3. **摘录器硬换行坑（本批已修）**：`make_excerpt_1209.py` 首版按空行切段，而 arXiv HTML 拼出的全文本为硬换行（每行约 30 字符）、无空行边界，导致 `[numbers]` 段全空、三个分组的首轮评分缺实验证据。已改为「折行合一 → 分句 → 5 句滑窗 → 数字密度 Top4」，并对 g00/g01/g02 各跑一轮复核（共调 9 篇，均为 PER/TEC 上调 1 分）。**下批务必先抽检 `[numbers]` 段非空再分发评分**。
4. **基准口径风险提示**：本批 `2612.10626` 证明离线 4D 基准可被稀疏插值刷分，`2612.10095` 证明前馈重建的自洽性检查可被 bas-relief ambiguity 骗过。**库内既有笔记中凡引用这两类指标的结论，下批起应标注「基准有效性存疑」**，避免把饱和分数当进步。
5. **渠道①（WorkBuddy 托管）**：本会话仍无 `workbuddy_sites_deploy` 工具，按整改口径记「渠道①不可用（累计第 50 批挂账）」，**不得声称已发布**。

### 6.6 发布核验（收尾实测）

- **发布门**：`python scripts/check_release.py` → **VERDICT: PASS**。G1 计数 registry 1,861 / notes 1,432 / daily 100 与 DATA 三计数一致；G2 留痕 `gates_1209.json` 缺项「无」、险过四字段（`heavy_day_raw`/`margin`/`blockbuster`/`s_awarded`）齐；G3 档位：近年批 1,861 行、本批授予 S=True、backfill 记 S=0、本批泄漏 S=0。记账写入 `data/verdicts.jsonl`，累计 **21 批**。
- **前端冒烟**：`node scripts/smoke_hub.mjs` → **SMOKE: PASS**。`papers 1861 / notes 1432 / batches 100` 与磁盘一致；`lastThree` = 2026-12-09 / 2026-12-08 / 2026-12-07 齐；100 张卡全部有标题；七档排序单调（dateAsc/Desc、countAsc/Desc、avgAsc/Desc、maxDesc）；隐藏 + 弹层恢复均正常；`PAGE_ERRORS: none`；`bodyLen 23,341,565`。
- **前端构建**：`python scripts/build_frontend.py` → `verified: {'papers': 1861, 'notes': 1432, 'batches': 100}`；`BATCH_LABELS` 已补 `2026-12-09` 中文标签（含槽位/口径/三关/S 授予/registry 全链路）。
- **渠道② GitHub Pages**：本地 commit `0db8ac8`（144 个变更：报告、MOC-2026-12-09、总索引五处刷新、registry、daily 三件套、90 篇笔记、web 汇总页）→ `push_to_github.py --incremental` 增量推送 **167 blob**（未变 3,463、删除 0）→ main **`b77c2fd2`**；push 事件自动生成 run **`48146546491`**（Deploy Pages）→ **success**。
- **线上实测**：`https://aber2210.github.io/xr-paper-radar/` → **HTTP 200 / 11,692,080 bytes**、含 `const DATA`、LF 归一化 **md5 与本地 byte-equal**（`6fd689569532a5fce2337e44b5ca0f66`）。线上 DATA 解析：**papers 1,861 / notes 1,432 / batches 100**；12-09 卡 `count=103` / `avg=3.529` / `max=4.57` / Top10 标记 **10** / 档位 S2·A48·B40·C13。
- **渠道① WorkBuddy 托管**：本会话无 `workbuddy_sites_deploy` 工具，**未发布、不声称已发布**，累计第 **50** 批挂账。
- **文档回填推送**：报告 §6.6 与 `STATUS.md` 收尾内容 commit `e609acd` → 增量推送 **5 blob** → main **`2906d5e6`** → run **`48147148048`** success；线上仍 **11,692,080 bytes**、md5 `6fd68956…` **未变**（页面内容不含报告与 STATUS，属预期）。

