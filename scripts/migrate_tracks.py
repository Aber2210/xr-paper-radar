# -*- coding: utf-8 -*-
"""赛道分类迁移：12 赛道 -> 两级体系（L1 大类 + L2 子类）

设计要点
--------
1. 判定轴唯一：按「论文主要贡献落在哪一技术层」归类。
2. 旧赛道分两类处理：
   - 语义明确的 9 个旧赛道 -> L1 机械映射，L2 在该 L1 内部用关键词加权选；
   - 3 个人为混杂桶（渲染与显示 / 系统与平台 / 空间计算与UI）+ 2 个体系外脏值
     （具身交互 / 空间计算）-> 在全部 L2 上打分竞争，胜者决定 L1。
3. 打分：标题命中权重 3，正文（笔记「一句话结论 + 要解决的问题」）命中权重 1（上限 4）。
4. 保留旧字段 `track` 作为历史口径，新增 `l1` / `l2`。

用法
----
    python scripts/migrate_tracks.py                 # dry-run，输出统计
    python scripts/migrate_tracks.py --review        # 额外写 data/reclass_review.md
    python scripts/migrate_tracks.py --apply         # 写 registry + 1550 篇笔记 frontmatter
"""
import json
import os
import re
import glob
import collections
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "papers", "library", "registry.jsonl")
NOTES = os.path.join(ROOT, "papers", "notes")

NONXR = "—（非 XR）"

TAXONOMY = {
    "三维表征与渲染": ["场景表示与重建质量", "压缩流式与编码", "渲染加速与实时化",
                 "材质光照与重打光", "动态与4D表示"],
    "空间感知与建图定位": ["SLAM与里程计", "三维重建与几何", "语义建图与场景图",
                   "目标跟踪与运动估计"],
    "生成与世界模型": ["三维与多视角生成", "视频与图像生成编辑", "世界模型",
                 "仿真数字孪生与Real2Sim"],
    "人机交互与界面": ["输入模态与交互技术", "空间界面与信息可视化",
                 "XR应用与用户研究", "智能体与助手"],
    "化身与人体": ["人体与手部重建", "化身生成与驱动", "动作生成与运动合成",
              "服装与外观"],
    "感知与认知": ["场景理解与语义", "空间推理与记忆", "自我中心视频理解",
              "用户感知与体验"],
    "器件触觉与系统": ["显示与光学器件", "触觉与多模态反馈", "头显与采集硬件",
                 "系统传输与工具链"],
    "评测与数据": ["数据集与采集基准", "评测指标与协议", "综述与立场论文"],
}

L1_DIRECT = {
    "神经渲染": "三维表征与渲染",
    "重建与SLAM": "空间感知与建图定位",
    "内容生成": "生成与世界模型",
    "世界模型与仿真": "生成与世界模型",
    "交互与输入": "人机交互与界面",
    "化身与人体": "化身与人体",
    "感知与认知": "感知与认知",
    "触觉与多模态": "器件触觉与系统",
    "评估与数据集": "评测与数据",
    NONXR: NONXR,
}
L1_SPLIT = {"渲染与显示", "系统与平台", "空间计算与UI", "具身交互", "空间计算"}
FALLBACK_L1 = {
    "渲染与显示": "三维表征与渲染",
    "系统与平台": "器件触觉与系统",
    "空间计算与UI": "人机交互与界面",
    "具身交互": "人机交互与界面",
    "空间计算": "感知与认知",
}

# (L1, L2, 关键词) —— 顺序即同级裁决优先级
RULES = [
    # 评测与数据：优先级最高（主要贡献是数据集/基准/指标/综述时覆盖主题）
    ("评测与数据", "数据集与采集基准", ["dataset", "数据集", "benchmark", "基准", "corpus",
                                "语料", "采集与标注", "annotation", "大规模数据",
                                "众包", "crowdsourc", "开源平台"]),
    ("评测与数据", "评测指标与协议", ["metric", "指标", "evaluat", "评估", "评测", "protocol",
                            "协议", "measure", "度量", "quality assessment", "质量评估",
                            "user study design", "benchmark design"]),
    ("评测与数据", "综述与立场论文", ["survey", "综述", "review", "回顾", "position", "立场",
                            "perspective", "展望", "roadmap", "路线图", "十年", "decade",
                            "未来", "future of", "law", "经验法则"]),

    # 器件触觉与系统
    ("器件触觉与系统", "显示与光学器件", ["hologra", "全息", "waveguide", "波导", "light field",
                                  "光场", "projector", "投影", "near-eye", "近眼",
                                  "display", "显示", "裸眼", "headset", "头显", "optical",
                                  "光学", "lens", "透镜", "foveat", "注视点渲染", "预畸变",
                                  "空中", "volumetric", "体积显示", "splatting display",
                                  "光栅", "衍射", "diffract", "polariz", "偏振", "lcos",
                                  "microled", "micro-oled", "panel", "屏幕", "视差", "parallax"]),
    ("器件触觉与系统", "触觉与多模态反馈", ["haptic", "触觉", "tactile", "vibrotactile",
                                    "力反馈", "force feedback", "semg", "肌电", "olfact",
                                    "嗅觉", "spatial audio", "空间音频", "声学", "acoustic",
                                    "audio", "音频", "多模态反馈", "multimodal feedback",
                                    "electro", "电触", "力觉", "温度反馈", "thermal feedback"]),
    ("器件触觉与系统", "头显与采集硬件", ["capture", "采集", "capture platform", "硬件平台",
                                  "hardware", "硬件", "wearable", "可穿戴", "smart glass",
                                  "智能眼镜", "glove", "手套", "头戴", "head-mounted",
                                  "传感器", "sensor", "imu", "低功耗", "power", "电池",
                                  "prototype device", "装置", "device"]),
    ("器件触觉与系统", "系统传输与工具链", ["streaming", "流式", "transmission", "传输", "network",
                                    "网络", "6g", "runtime", "工具链", "toolkit",
                                    "编译器", "compiler", "分布式训练",
                                    "distributed training", "显存", "gpu", "fpga", "边缘",
                                    "edge", "端侧", "中间件", "middleware", "部署",
                                    "deployment", "云边", "云-边", "编码器", "pipeline",
                                    "自动化", "workflow"]),

    # 三维表征与渲染
    ("三维表征与渲染", "压缩流式与编码", ["压缩", "compress", "codec", "编码", "量化", "quantiz",
                                  "lod", "streaming", "流式", "tokeniz", "码率", "bitrate",
                                  "率失真", "rate-distortion", "水印", "watermark", "轻量",
                                  "compact", "存储", "storage"]),
    ("三维表征与渲染", "渲染加速与实时化", ["加速", "accelerat", "real-time", "实时", "efficient",
                                    "高效", "fast", "快速", "rasteriz", "光栅化",
                                    "ray tracing", "光线追踪", "推理加速", "吞吐", "throughput",
                                    "latency", "延迟", "fps", "帧率", "负载均衡",
                                    "异构", "heterogeneous"]),
    ("三维表征与渲染", "材质光照与重打光", ["pbr", "材质", "material", "relight", "重打光",
                                   "光照", "lighting", "inverse rendering", "逆渲染",
                                   "reflect", "反射", "specular", "高光", "subsurface",
                                   "次表面", "shadow", "阴影", "appearance", "外观建模",
                                   "brdf", "全局光照", "global illumination", "radiance",
                                   "辐射度", "打光"]),
    ("三维表征与渲染", "动态与4D表示", ["4d", "dynamic", "动态", "deform", "可变形", "temporal",
                                 "时序", "时变", "time-varying", "运动场景", "dynamic scene",
                                 "volumetric video", "体积视频", "自由视点视频"]),
    ("三维表征与渲染", "场景表示与重建质量", ["gaussian", "高斯", "3dgs", "2dgs", "splat",
                                   "泼溅", "nerf", "辐射场", "radiance field", "implicit",
                                   "隐式", "sdf", "voxel", "体素", "octree", "八叉树",
                                   "mesh", "网格", "novel view", "新视角", "nvs", "致密化",
                                   "densif", "剪枝", "pruning", "sparse view", "稀疏视角",
                                   "无位姿", "pose-free", "前馈",
                                   "feed-forward", "泛化", "generaliz"]),

    # 空间感知与建图定位
    ("空间感知与建图定位", "SLAM与里程计", ["slam", "里程计", "odometry", "vio", "lio", "vins",
                                   "定位", "localization", "建图", "mapping",
                                   "loop closure", "回环", "bundle adjustment", "位姿",
                                   "pose estimation", "视觉惯性", "visual-inertial",
                                   "激光雷达", "lidar", "惯导", "里程", "定位与建图",
                                   "标定", "calibration", "视场角", "相机朝向", "6d 位姿",
                                   "空间锚", "anchor", "锚点", "漂移", "drift"]),
    ("空间感知与建图定位", "语义建图与场景图", ["semantic map", "语义地图", "场景图",
                                    "scene graph", "open-vocabulary", "开放词汇",
                                    "语义建图", "occupancy", "占据", "导航", "navigation",
                                    "vln", "视觉语言导航", "语义分割建图", "地图构建"]),
    ("空间感知与建图定位", "目标跟踪与运动估计", ["track", "跟踪", "追踪", "point tracking",
                                     "光流", "optical flow", "运动估计", "motion estimation",
                                     "对应", "correspondence", "匹配", "matching",
                                     "运动分割", "运动恢复", "scene flow", "场景流"]),
    ("空间感知与建图定位", "三维重建与几何", ["重建", "reconstruct", "点云", "point cloud",
                                    "深度估计", "depth", "表面", "surface", "几何",
                                    "geometry", "配准", "registration", "stereo", "立体",
                                    "多视图", "multi-view", "补全", "completion",
                                    "网格重建", "mesh reconstruction", "三维", "3d",
                                    "深度超分", "depth super-resolution", "单光子", "tof"]),

    # 生成与世界模型
    ("生成与世界模型", "世界模型", ["world model", "世界模型", "world-action", "世界-动作",
                            "生成式世界", "预测式世界", "可玩世界", "playable world",
                            "world simulator", "世界模拟器", "next state", "下一状态"]),
    ("生成与世界模型", "仿真数字孪生与Real2Sim", ["仿真", "simulat", "数字孪生", "digital twin",
                                      "real2sim", "sim2real", "物理", "physic", "physically",
                                      "可交互环境", "interactive environment", "资产",
                                      "asset", "blender", "游戏引擎", "game engine",
                                      "环境生成", "scene generation"]),
    ("生成与世界模型", "三维与多视角生成", ["3d generat", "三维生成", "text-to-3d",
                                 "多视角生成", "multi-view generat", "3d asset",
                                 "资产生成", "点云生成", "网格生成", "shape generat",
                                 "物体生成", "object generat", "scene generat"]),
    ("生成与世界模型", "视频与图像生成编辑", ["video generat", "视频生成", "diffusion", "扩散",
                                  "image generat", "图像生成", "edit", "编辑", "styliz",
                                  "风格化", "text-to-video", "合成", "synthes",
                                  "inpainting", "补全", "去模糊", "超分", "super-resolution"]),

    # 人机交互与界面
    ("人机交互与界面", "输入模态与交互技术", ["gesture", "手势", "gaze", "注视", "眼动",
                                  "eye tracking", "speech", "语音", "voice", "controller",
                                  "控制器", "input", "输入", "interaction", "交互",
                                  "teleop", "遥操作", "操控", "typing", "输入方式",
                                  "交互技术", "交互设计", "指点", "selection", "选择"]),
    ("人机交互与界面", "空间界面与信息可视化", ["interface", "界面", "ui", "可视化", "visualiz",
                                    "layout", "布局", "菜单", "widget", "空间锚定",
                                    "anchoring", "信息呈现", "information display",
                                    "字幕", "caption", "标注", "overlay", "叠加",
                                    "多屏", "桌面", "dashboard", "入口", "转场", "过渡"]),
    ("人机交互与界面", "智能体与助手", ["agent", "智能体", "llm", "vlm", "assistant", "助手",
                              "copilot", "对话", "dialogue", "conversational", "提示",
                              "prompt", "大模型", "大语言模型", "gemini", "gpt", "claude",
                              "代码生成", "code generation", "vibe coding"]),
    ("人机交互与界面", "XR应用与用户研究", ["user study", "用户研究", "被试", "参与者",
                                 "participant", "培训", "教育", "education",
                                 "医疗", "surgery", "手术", "康复", "rehab", "协作",
                                 "collaborat", "游戏", "game", "体验", "experience",
                                 "设计研究", "design study", "定性", "qualitative",
                                 "访谈", "interview", "问卷", "词汇", "vocabulary",
                                 "语言学习", "元宇宙", "metaverse", "音乐", "社交"]),

    # 化身与人体
    ("化身与人体", "人体与手部重建", ["hand", "手部", "手姿", "hand pose", "body", "人体",
                            "全身", "whole-body", "human pose", "姿态估计", "face",
                            "面部", "head", "头部", "人体重建", "human reconstruct",
                            "手物交互", "hand-object", "骨架", "skeleton", "关键点"]),
    ("化身与人体", "化身生成与驱动", ["avatar", "化身", "数字人", "talking head", "语音驱动",
                            "动画", "animat", "rig", "绑定", "skinning", "角色",
                            "character", "表情驱动", "面部驱动", "虚拟形象"]),
    ("化身与人体", "动作生成与运动合成", ["motion generat", "动作生成", "运动合成",
                                "motion synthesis", "human motion", "人体运动",
                                "gait", "步态", "舞蹈", "co-speech", "伴随语音",
                                "动作捕捉", "motion capture"]),
    ("化身与人体", "服装与外观", ["garment", "服装", "cloth", "布料", "dress", "试穿",
                          "try-on", "fashion", "发型", "hair", "妆容", "makeup"]),

    # 感知与认知
    ("感知与认知", "用户感知与体验", ["晕动症", "cybersickness", "motion sickness", "认知负荷",
                            "cognitive load", "comfort", "舒适", "感知质量",
                            "quality of experience", "presence", "临场感", "usability",
                            "可用性", "用户感知", "视觉疲劳", "视疲劳", "沉浸感",
                            "注视预测", "gaze prediction", "注视合成", "眼动分析",
                            "眼部", "眼睛", "生理", "physiolog", "眼动", "注视", "gaze",
                            "视线", "情感", "emotion", "震颤", "tremor"]),
    ("感知与认知", "空间推理与记忆", ["spatial reasoning", "空间推理", "空间认知",
                            "spatial memory", "记忆", "memory", "recall", "召回",
                            "vqa", "视觉问答", "推理", "reasoning", "空间理解",
                            "spatial understanding", "心智模型", "认知地图",
                            "物体放置", "placement", "retarget"]),
    ("感知与认知", "自我中心视频理解", ["egocentric", "自我中心", "第一人称", "first-person",
                              "ego-", "自中心", "头戴相机", "wearable camera",
                              "life-log", "生活日志"]),
    ("感知与认知", "场景理解与语义", ["semantic", "语义", "segment", "分割", "理解",
                            "understand", "recogni", "识别", "detection", "检测",
                            "分类", "classif", "场景理解", "scene understanding",
                            "开放词汇", "open-vocabulary", "视觉定位", "grounding",
                            "字幕生成", "captioning"]),
]


# 泛化词：出现在标题里也只算 1 分，避免「三维 / 生成 / 重建 / 交互」这类词把论文拉进多个 L2 造成平局
GENERIC = {
    "三维", "3d", "重建", "理解", "动作", "运动", "外观", "纹理", "生成", "仿真", "系统",
    "方法", "模型", "学习", "视频", "图像", "场景", "交互", "设计", "评估", "数据", "网络",
    "高效", "实时", "快速", "多视角", "多模态", "深度", "点云", "网格", "语义", "感知",
    "框架", "平台", "硬件", "输入", "显示", "音频", "导航", "编辑", "合成", "分割", "识别",
    "检测", "分类", "推理", "记忆", "界面", "装置", "设备", "工具", "视觉", "空间",
    "加速", "扩散", "diffusion", "超分", "super-resolution", "编辑", "匹配", "对应",
    "框架", "平台", "传感器", "sensor", "训练", "training", "并行", "parallel",
}

# 短语停用：命中这些短语时不应触发「高斯 / gaussian」等 3DGS 关键词
PHRASE_STOP = ["高斯混合", "gaussian mixture", "高斯过程", "gaussian process"]

# 各 L1 内的「兜底型」L2：同一 L1 内有更具体的规则在标题命中时，兜底规则降权
BASE_L2 = {
    ("三维表征与渲染", "场景表示与重建质量"),
    ("空间感知与建图定位", "三维重建与几何"),
    ("感知与认知", "场景理解与语义"),
    ("人机交互与界面", "输入模态与交互技术"),
}


def load_rows():
    return [json.loads(l) for l in open(REG, encoding="utf-8") if l.strip()]


def load_note_text():
    """id -> (正文片段, tags)。正文取「一句话结论 + 要解决的问题」，最多 1500 字符。"""
    out = {}
    for f in glob.glob(os.path.join(NOTES, "*.md")):
        try:
            s = open(f, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        m = re.search(r"^id:[ \t]*arXiv:(\S+)", s, re.M)
        if not m:
            continue
        bid = m.group(1).strip()
        body = ""
        for sec in ("一句话结论", "要解决的问题"):
            mm = re.search(r"^##[ \t]*" + sec + r"[ \t]*\n(.+?)(?=\n##|\Z)", s, re.M | re.S)
            if mm:
                body += mm.group(1)
        tags = ""
        mt = re.search(r"^tags:[ \t]*(.+)$", s, re.M)
        if mt:
            tags = mt.group(1)
        out[bid] = (body[:1500], tags)
    return out


# 无任何关键词命中时的兜底 L2（按旧赛道语义最常见子类，而非 L1 首项）
DEFAULT_L2 = {
    "神经渲染": "场景表示与重建质量",
    "重建与SLAM": "三维重建与几何",
    "内容生成": "三维与多视角生成",
    "世界模型与仿真": "世界模型",
    "交互与输入": "输入模态与交互技术",
    "化身与人体": "人体与手部重建",
    "感知与认知": "场景理解与语义",
    "触觉与多模态": "触觉与多模态反馈",
    "评估与数据集": "数据集与采集基准",
    "三维表征与渲染": "场景表示与重建质量",
    "空间感知与建图定位": "三维重建与几何",
    "生成与世界模型": "世界模型",
    "人机交互与界面": "XR应用与用户研究",
    "器件触觉与系统": "系统传输与工具链",
    "评测与数据": "数据集与采集基准",
}

# 跨 L1 纠正：旧「感知与认知」里混入大量几何/深度/位姿/跟踪工作，应归空间感知与建图定位
GEOM_SIGNAL = ["深度估计", "depth estimation", "单目深度", "立体", "stereo", "位姿",
               "pose", "跟踪", "tracking", "点云", "point cloud", "光流",
               "optical flow", "占据", "occupancy", "几何", "geometry", "标定",
               "calibration", "场景图", "scene graph", "网格", "mesh", "去噪"]


# 人工复核覆盖（逐条审阅 212 条混杂桶 + 抽样直映桶后确定，优先级最高，可审计）
OVERRIDE = {
    "2609.21226": ("空间感知与建图定位", "语义建图与场景图"),   # 3DGS 场景中的运动规划
    "2610.09116": ("器件触觉与系统", "系统传输与工具链"),       # 论文→3DGS 代码的智能体工具链
    "2610.26338": ("器件触觉与系统", "系统传输与工具链"),       # 端侧 3DGS XR 工具包
    "2610.30468": ("器件触觉与系统", "系统传输与工具链"),       # 3DGS 自主科研框架
    "2611.22240": ("三维表征与渲染", "渲染加速与实时化"),       # 跨设备统一 3DGS 训练
    "2606.11390": ("器件触觉与系统", "系统传输与工具链"),       # 多 GPU 后端大规模训练
    "2610.38117": ("人机交互与界面", "XR应用与用户研究"),       # VR 消防训练难度调节
    "2611.39957": ("人机交互与界面", "XR应用与用户研究"),       # 移动 AR 神经外科规划
    "2612.00818": ("器件触觉与系统", "系统传输与工具链"),       # 极低内存视频感知系统
    "2612.14271": ("感知与认知", "场景理解与语义"),             # 自由空间与物体定位
    "2611.02537": ("人机交互与界面", "空间界面与信息可视化"),   # 手术 3D 剖面可视化
    "2612.01380": ("空间感知与建图定位", "SLAM与里程计"),      # 流式 3D 定位
    "2611.03254": ("空间感知与建图定位", "语义建图与场景图"),   # 室内移动轨迹生成
    "2611.13296": ("人机交互与界面", "空间界面与信息可视化"),   # XR 元胞自动机交互框架
    "2611.14062": ("人机交互与界面", "输入模态与交互技术"),     # VR 遥操作人在环
    "2610.25006": ("人机交互与界面", "输入模态与交互技术"),     # MR 半自主遥操作
    "2609.31418": ("人机交互与界面", "输入模态与交互技术"),     # 语义高斯映射 + VR 遥操作
    "2611.26485": ("人机交互与界面", "输入模态与交互技术"),     # 手术遥操作共享控制
    "2605.00389": ("人机交互与界面", "XR应用与用户研究"),       # VR 超声训练游戏化
    "2611.41597": ("感知与认知", "用户感知与体验"),             # 面部反应自适应 VR 电影
    "2611.41022": ("人机交互与界面", "XR应用与用户研究"),       # 替身中介社交互动
    "2611.20546": ("三维表征与渲染", "渲染加速与实时化"),       # 3DGS 基元数据管理框架
    "2607.03875": ("三维表征与渲染", "场景表示与重建质量"),     # 特写渲染多平面注意力
    "2610.28004": ("器件触觉与系统", "显示与光学器件"),         # 编码孔径相机设计
    "2610.36674": ("评测与数据", "综述与立场论文"),             # XR 范式二维框架
    "2611.05176": ("人机交互与界面", "空间界面与信息可视化"),   # AR 元建模平台
    "2611.29168": ("感知与认知", "空间推理与记忆"),             # 度量/几何专家任务路由
    "2612.12850": ("人机交互与界面", "XR应用与用户研究"),       # XR+AI 改造应用
    "2610.05772": ("人机交互与界面", "XR应用与用户研究"),       # 视觉假体 VR 导航
    "2609.27235": ("人机交互与界面", "XR应用与用户研究"),       # MR 并行设计协作
    "2612.09224": ("评测与数据", "评测指标与协议"),             # WebXR UI 攻击自动审查
    "2611.28649": ("感知与认知", "空间推理与记忆"),             # 多视图几何内化的空间智能
    "2609.17814": ("感知与认知", "用户感知与体验"),             # 注视精确扩散合成
    "2612.07945": ("三维表征与渲染", "材质光照与重打光"),       # 热核纹理合成
    "2611.28085": ("生成与世界模型", "视频与图像生成编辑"),     # 低光视频增强
    "2611.12319": ("三维表征与渲染", "渲染加速与实时化"),       # GPU SM 级负载不均衡
    "2612.00146": ("人机交互与界面", "输入模态与交互技术"),     # AR 动作预览与机器人策略
    "2611.23054": ("三维表征与渲染", "材质光照与重打光"),       # 3DGS 美学调色与迁移
    "2610.29106": ("三维表征与渲染", "场景表示与重建质量"),     # 稀疏视图 NeRF 密度漂移
    "2609.36736": ("化身与人体", "化身生成与驱动"),             # 神经活动到语音/化身控制
    "2610.23496": ("空间感知与建图定位", "SLAM与里程计"),      # 动态 SLAM 两阶段优化
    "2611.00509": ("器件触觉与系统", "触觉与多模态反馈"),       # 多模态体感刺激肩垫
    "2611.37182": ("空间感知与建图定位", "SLAM与里程计"),      # 6DoF 位姿估计
    "2611.40922": ("生成与世界模型", "三维与多视角生成"),       # 程序化室内建模
    "2610.09853": ("三维表征与渲染", "场景表示与重建质量"),     # 免位姿前馈 3DGS 精炼
    "2611.35962": ("化身与人体", "服装与外观"),                 # identity 与 cloth 感知建模
    "2609.38281": ("评测与数据", "综述与立场论文"),             # 医疗 XR 隐私安全综述
    "2609.38514": ("评测与数据", "综述与立场论文"),             # VR 认知康复系统化综述
    "2609.34512": ("器件触觉与系统", "头显与采集硬件"),         # 腕部自中心示教捕捉设备
    "2609.35619": ("空间感知与建图定位", "语义建图与场景图"),   # 3DGS 场景碰撞感知运动规划
}


# §3.3 裁决表优先于关键词计分：标题已明确为 SLAM/里程计或几何重建时，
# 「目标跟踪与运动估计」不得认领（2026-12-14 修：该桶 44 条里 11 条违反方案明文规则，
# 典型是 TFD-SfM「无轨迹」——英文 Trackless 含 track，反向命中）。
TRACK_RULE = ("空间感知与建图定位", "目标跟踪与运动估计")
SUPPRESS_TRACK = re.compile(
    r"slam|里程计|odometry|\bvio\b|\blio\b|视觉惯性|视觉-惯性|立体-惯性|立体惯性|激光雷达|lidar|"
    r"表面重建|点云上采样|上采样|upsampl|运动恢复结构|\bsfm\b|稠密重建|"
    r"trackless|无轨迹|无对应|correspondence-free|无匹配", re.I)
# 合取条件（2026-12-14 补）：标题含「重建/amodal」且**不含**任何跟踪类词时，
# 也应归重建而非跟踪。只加"重建"会误伤「重建与跟踪」这类双主题稿，故用合取。
GEOM_ONLY = re.compile(r"重建|reconstruct|amodal", re.I)
TRACK_TOKENS = re.compile(r"跟踪|追踪|对应|场景流|运动分割|track|matching|correspondence", re.I)


def _suppress_track(title):
    if SUPPRESS_TRACK.search(title):
        return True
    return bool(GEOM_ONLY.search(title)) and not TRACK_TOKENS.search(title)


def score_rules(title, body, allowed, prior):
    scored = []
    title_hit_l1 = set()
    for idx, (l1, l2, kws) in enumerate(RULES):
        if l1 not in allowed:
            continue
        if (l1, l2) == TRACK_RULE and _suppress_track(title):
            continue
        th = [k for k in kws if k in title]
        if th:
            title_hit_l1.add((l1, l2))
    for idx, (l1, l2, kws) in enumerate(RULES):
        if l1 not in allowed:
            continue
        if (l1, l2) == TRACK_RULE and _suppress_track(title):
            continue
        th = [k for k in kws if k in title]
        bh = [k for k in kws if k in body]
        s = sum(1 if k in GENERIC else 3 for k in th) + min(len(bh), 6)
        if th and (l1, l2) not in BASE_L2:
            s += 2  # 具体规则在标题命中时的优先加成
        if (l1, l2) in BASE_L2:
            # 同一 L1 内有更具体的规则在标题命中时，兜底规则降权
            if any(o[0] == l1 and o[1] != l2 for o in title_hit_l1):
                s = s * 0.25
        if prior and l1 == prior:
            s += 1.5
        if s > 0:
            scored.append((s, -idx, l1, l2, th[:4] or bh[:4]))
    scored.sort(reverse=True)
    return scored


# 载入数据文件形式的人工裁决（2026-12-14 起）：registry 里有 277 条 l2_conf=manual，
# 而硬编码 OVERRIDE 只有 50 条 —— 直接 --apply 会把差额 227 条人工判断按规则重算覆盖。
# 文件优先、硬编码兜底，使 --apply 变为幂等安全。导出见 scripts/export_overrides.py。
_OVR_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "track_override.json")
if os.path.exists(_OVR_JSON):
    try:
        with open(_OVR_JSON, encoding="utf-8") as _f:
            for _k, _v in json.load(_f).items():
                OVERRIDE[_k] = (_v[0], _v[1])
    except Exception as _e:
        print("WARN: 载入 track_override.json 失败（沿用硬编码）：%s" % _e)


def classify(r, note):
    old = r.get("track", "")
    if old == NONXR:
        return dict(l1=NONXR, l2="—", score=0, margin=0, conf="fixed", hits="", alt="")
    bid = r["id"].replace("arXiv:", "")
    if bid in OVERRIDE:
        l1, l2 = OVERRIDE[bid]
        return dict(l1=l1, l2=l2, score=99, margin=99, conf="manual", hits="人工复核",
                    alt="")
    title = (r.get("title", "") + " " + (r.get("title_zh") or "") + " " +
             (r.get("tags") if isinstance(r.get("tags"), str) else "")).lower()
    for ph in PHRASE_STOP:
        title = title.replace(ph, " ")
    body, ntags = note
    body = (body + " " + ntags).lower()

    if old in L1_DIRECT:
        allowed = {L1_DIRECT[old]}
        prior = None
        # 跨 L1 纠正：旧「感知与认知」中的几何/深度/位姿/跟踪工作归空间感知与建图定位
        if old == "感知与认知" and any(k in title for k in GEOM_SIGNAL):
            allowed = {"空间感知与建图定位"}
    elif old in L1_SPLIT:
        allowed = set(TAXONOMY.keys())
        prior = FALLBACK_L1.get(old)
    else:
        allowed = set(TAXONOMY.keys())
        prior = None

    scored = score_rules(title, body, allowed, prior)
    # 跨 L1 信号：全量规则下是否存在明显更强的其他 L1（用于暴露旧赛道归属错误）
    allsc = score_rules(title, body, set(TAXONOMY.keys()), None)
    alt = ""
    if allsc and allsc[0][2] != (L1_DIRECT.get(old) or ""):
        if old in L1_DIRECT and allsc[0][0] >= 6 and allsc[0][2] != L1_DIRECT[old]:
            alt = "%s/%s(%s)" % (allsc[0][2], allsc[0][3], allsc[0][0])

    if not scored:
        l1 = L1_DIRECT.get(old) or FALLBACK_L1.get(old) or "未分类"
        if old == "感知与认知" and any(k in title for k in GEOM_SIGNAL):
            l1 = "空间感知与建图定位"
        l2 = DEFAULT_L2.get(old) or DEFAULT_L2.get(l1, "未分类")
        if l2 not in TAXONOMY.get(l1, []):
            l2 = DEFAULT_L2.get(l1, "未分类")
        return dict(l1=l1, l2=l2, score=0, margin=0, conf="none", hits="", alt=alt)
    best = scored[0]
    # 竞争者只看不同 L2
    comp = [x for x in scored[1:] if x[3] != best[3]]
    second = comp[0][0] if comp else 0
    margin = best[0] - second
    # 2026-12-14 实测（以 289 条人工裁决为金标准）：margin>=6 时与人工一致 74%；
    # 3–6 仅 25%；1–3 仅 3%；margin=0（并列）反而 41%——margin 不能当连续置信度。
    # 故只二分：>=6 记 high；其余一律 medium（=未经人工核验），不再用「3 分即 high」。
    conf = "high" if margin >= 6 else "medium"
    return dict(l1=best[2], l2=best[3], score=best[0], margin=round(margin, 2),
                conf=conf, hits=",".join(best[4]), alt=alt)


def main():
    rows = load_rows()
    notes = load_note_text()
    res = []
    for r in rows:
        bid = r["id"].replace("arXiv:", "")
        c = classify(r, notes.get(bid, ("", "")))
        c["id"] = r["id"]
        c["old"] = r.get("track", "")
        c["title_zh"] = r.get("title_zh") or r.get("title", "")
        c["in_top10"] = bool(r.get("in_top10"))
        c["batch"] = r.get("batch", "")
        c["has_note"] = bid in notes
        res.append(c)

    print("总条目 %d（带笔记 %d）" % (len(res), sum(1 for x in res if x["has_note"])))
    print("\n== 置信度 ==")
    for k, v in collections.Counter(x["conf"] for x in res).most_common():
        print("  %-8s %4d  %5.1f%%" % (k, v, 100.0 * v / len(res)))
    print("\n== L1 分布 ==")
    for k, v in collections.Counter(x["l1"] for x in res).most_common():
        print("  %-14s %4d  %5.1f%%" % (k, v, 100.0 * v / len(res)))
    print("\n== L2 覆盖 ==")
    l2c = collections.Counter(x["l2"] for x in res)
    for l1, subs in TAXONOMY.items():
        print("  [%s] %d" % (l1, sum(l2c.get(s, 0) for s in subs)))
        for s in subs:
            print("     %-20s %4d" % (s, l2c.get(s, 0)))
    print("\n== 旧赛道 -> L1 ==")
    cross = collections.Counter((x["old"], x["l1"]) for x in res)
    for (a, b), v in sorted(cross.items(), key=lambda x: -x[1]):
        print("  %-14s -> %-14s %4d" % (a, b, v))

    if "--review" in sys.argv:
        p = os.path.join(ROOT, "data", "reclass_review.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write("# 重分类复核清单\n\n")
            f.write("> 由 `scripts/migrate_tracks.py --review` 生成，供人工复核。\n")
            f.write("> `none` = 无任何关键词命中（走兜底 L2）；`low` = 存在同分竞争或跨 L1 强信号；"
                    "`medium` = 竞争者分差 1–2。\n\n")
            for lvl in ("none", "low", "medium"):
                sub = [x for x in res if x["conf"] == lvl]
                f.write("## %s（%d 篇）\n\n" % (lvl, len(sub)))
                f.write("| 旧赛道 | id | 标题 | 建议 L1 | 建议 L2 | 分 | 命中 | 跨L1信号 |\n"
                        "|---|---|---|---|---|---|---|---|\n")
                for x in sorted(sub, key=lambda y: (y["old"], y["id"])):
                    f.write("| %s | %s | %s | %s | %s | %s | %s | %s |\n" % (
                        x["old"], x["id"].replace("arXiv:", ""), x["title_zh"][:38],
                        x["l1"], x["l2"], x["score"], x["hits"], x.get("alt", "")))
                f.write("\n")
        print("\n已写出复核清单:", p)

    if "--apply" in sys.argv:
        apply_migration(rows, res)


def apply_migration(rows, res):
    idx = {x["id"]: x for x in res}
    # 1) registry
    out = []
    for r in rows:
        c = idx[r["id"]]
        new = {}
        for k, v in r.items():
            new[k] = v
            if k == "track":
                new["l1"] = c["l1"]
                new["l2"] = c["l2"]
                new["l2_conf"] = c["conf"]
        out.append(new)
    with open(REG, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("registry 已写：%d 条（新增 l1/l2/l2_conf，保留 track）" % len(out))

    # 2) notes frontmatter（保留各文件原有换行符，不做全局归一化）
    n = 0
    for fp in glob.glob(os.path.join(NOTES, "*.md")):
        s = open(fp, encoding="utf-8", errors="ignore", newline="").read()
        eol = "\r\n" if "\r\n" in s[:2000] else "\n"
        m = re.search(r"^id:[ \t]*arXiv:(\S+)", s, re.M)
        if not m:
            continue
        bid = m.group(1).strip()
        c = idx.get("arXiv:" + bid)
        if not c:
            continue
        if re.search(r"^l1:", s, re.M):
            s = re.sub(r"^l1:.*?(\r?)$", lambda mm: "l1: " + c["l1"] + mm.group(1),
                       s, flags=re.M)
            s = re.sub(r"^l2:.*?(\r?)$", lambda mm: "l2: " + c["l2"] + mm.group(1),
                       s, flags=re.M)
            s = re.sub(r"^l2_conf:.*?(\r?)$",
                       lambda mm: "l2_conf: " + c["conf"] + mm.group(1), s, flags=re.M)
        else:
            # 注意：行尾 \r 由 group(2) 捕获并在最后一行后原样补回，避免产生 \r\r\n 或丢失 \r
            s = re.sub(r"^(track:[ \t]*.*?)(\r?)$",
                       lambda mm: mm.group(1) + eol +
                       "l1: " + c["l1"] + eol + "l2: " + c["l2"] + eol +
                       "l2_conf: " + c["conf"] + mm.group(2),
                       s, count=1, flags=re.M)
        with open(fp, "w", encoding="utf-8", newline="") as f:
            f.write(s)
        n += 1
    print("笔记 frontmatter 已更新：%d 篇" % n)


if __name__ == "__main__":
    main()
