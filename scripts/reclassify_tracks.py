# -*- coding: utf-8 -*-
"""赛道分类重构 · 预演脚本（默认 dry-run，不写盘）

背景：现行 12 赛道存在命名分裂（空间计算 / 空间计算与UI）、渲染三分裂
（神经渲染 / 渲染与显示 / 重建与SLAM 内含渲染成分）以及切分轴不正交问题。
本脚本把 registry.jsonl 映射到新的两级体系（L1 大类 + L2 子类），
输出：L1 分布、L2 覆盖、需人工复核清单规模、门② 影响。

用法：
    python scripts/reclassify_tracks.py            # dry-run，仅打印统计
    python scripts/reclassify_tracks.py --dump     # 额外写出 data/reclass_preview.json
"""
import json
import collections
import sys
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "papers", "library", "registry.jsonl")

# ---------- 新体系：L1 -> L2 ----------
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

# ---------- 旧赛道 -> L1（机械映射，1:1 部分） ----------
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
    "—（非 XR）": "—（非 XR）",
}
# 需要逐篇分流的三个人为混杂桶
L1_SPLIT = {"渲染与显示", "系统与平台", "空间计算与UI", "具身交互", "空间计算"}

# ---------- L2 关键词规则（按优先级顺序匹配，先命中先得） ----------
# (L1, L2, [关键词...])
RULES = [
    # 器件 / 光学 —— 必须排在渲染规则之前，否则显示类会被 GS 关键词抢走
    ("器件触觉与系统", "显示与光学器件", ["hologra", "全息", "waveguide", "波导", "light field", "光场",
                                  "projector", "投影", "near-eye", "近眼", "display", "显示器",
                                  "裸眼", "headset", "头显", "optical see", "光栅", "lens", "透镜",
                                  "foveat", "注视点渲染", "预畸变", "空中", "volumetric display"]),
    ("器件触觉与系统", "触觉与多模态反馈", ["haptic", "触觉", "tactile", "vibrotactile", "力反馈",
                                    "sEMG", "肌电", "olfact", "嗅觉", "audio", "音频", "声学",
                                    "spatial audio", "空间音频", "multimodal", "多模态"]),
    ("器件触觉与系统", "头显与采集硬件", ["capture", "采集", "platform", "平台", "hardware", "硬件",
                                  "wearable", "可穿戴", "smart glass", "智能眼镜", "glove", "手套",
                                  "dataset capture", "ego-oscar", "robocap"]),
    ("器件触觉与系统", "系统传输与工具链", ["streaming", "流式", "transmission", "传输", "network",
                                    "网络", "6g", "runtime", "框架", "framework", "toolkit",
                                    "编译器", "compiler", "distributed", "分布式", "训练加速",
                                    "memory", "显存", "gpu", "fpga", "边缘", "edge", "端侧",
                                    "system", "系统", "中间件", "middleware"]),

    # 三维表征与渲染
    ("三维表征与渲染", "压缩流式与编码", ["压缩", "compress", "codec", "编码", "量化", "quantiz",
                                  "lod", "streaming", "流式", "tokeniz", "码率", "bitrate",
                                  "率失真", "rate-distortion", "水印", "watermark"]),
    ("三维表征与渲染", "渲染加速与实时化", ["加速", "accelerat", "real-time", "实时", "efficient",
                                    "高效", "fast", "快速", "rasteriz", "光栅化", "ray tracing",
                                    "光线追踪", "hardware", "硬件加速", "推理加速"]),
    ("三维表征与渲染", "材质光照与重打光", ["pbr", "材质", "material", "relight", "重打光", "光照",
                                   "lighting", "inverse rendering", "逆渲染", "reflect", "反射",
                                   "specular", "高光", "subsurface", "次表面", "shadow", "阴影",
                                   "appearance", "外观"]),
    ("三维表征与渲染", "动态与4D表示", ["4d", "dynamic", "动态", "deform", "可变形", "temporal",
                                 "时序", "motion", "运动", "video", "视频"]),
    ("三维表征与渲染", "场景表示与重建质量", ["gaussian", "高斯", "3dgs", "2dgs", "splat", "泼溅",
                                   "nerf", "辐射场", "radiance", "implicit", "隐式", "sdf",
                                   "voxel", "体素", "octree", "八叉树", "mesh", "网格",
                                   "novel view", "新视角", "nvs", "致密化", "densif", "剪枝",
                                   "pruning", "sparse view", "稀疏视角", "anchor", "锚点"]),

    # 空间感知与建图定位
    ("空间感知与建图定位", "SLAM与里程计", ["slam", "里程计", "odometry", "vio", "lio", "vins",
                                   "定位", "localization", "建图", "mapping", "loop closure",
                                   "回环", "bundle", "ba ", "位姿", "pose estimation"]),
    ("空间感知与建图定位", "语义建图与场景图", ["semantic map", "语义地图", "场景图", "scene graph",
                                    "open-vocabulary", "开放词汇", "语义建图", "occupancy",
                                    "占据", "导航", "navigation", "vln"]),
    ("空间感知与建图定位", "目标跟踪与运动估计", ["track", "跟踪", "追踪", "point tracking",
                                     "光流", "optical flow", "motion estimation", "运动估计",
                                     "对应", "correspondence", "match", "匹配"]),
    ("空间感知与建图定位", "三维重建与几何", ["重建", "reconstruct", "点云", "point cloud", "深度",
                                    "depth", "表面", "surface", "几何", "geometry", "配准",
                                    "registration", "stereo", "立体", "lidar", "激光雷达"]),

    # 生成与世界模型
    ("生成与世界模型", "世界模型", ["world model", "世界模型", "world-action", "世界-动作",
                            "predictive", "预测式", "生成式世界"]),
    ("生成与世界模型", "仿真数字孪生与Real2Sim", ["仿真", "simulat", "数字孪生", "digital twin",
                                      "real2sim", "sim2real", "physics", "物理", "physic"]),
    ("生成与世界模型", "三维与多视角生成", ["3d generat", "三维生成", "text-to-3d", "多视角生成",
                                 "multi-view generat", "3d asset", "资产", "avatar generat"]),
    ("生成与世界模型", "视频与图像生成编辑", ["video generat", "视频生成", "diffusion", "扩散",
                                  "image generat", "图像生成", "edit", "编辑", "styliz",
                                  "风格化", "text-to-video", "合成", "synthes"]),

    # 人机交互与界面
    ("人机交互与界面", "输入模态与交互技术", ["gesture", "手势", "gaze", "注视", "眼动", "eye",
                                  "speech", "语音", "voice", "controller", "控制器", "input",
                                  "输入", "interaction", "交互", "teleop", "遥操作", "操控"]),
    ("人机交互与界面", "空间界面与信息可视化", ["interface", "界面", "ui", "可视化", "visualiz",
                                    "layout", "布局", "菜单", "widget", "anchoring", "空间锚",
                                    "信息", "information", "display design"]),
    ("人机交互与界面", "智能体与助手", ["agent", "智能体", "llm", "vlm", "assistant", "助手",
                              "copilot", "对话", "dialogue", "conversational"]),
    ("人机交互与界面", "XR应用与用户研究", ["user study", "用户研究", "被试", "参与者", "participant",
                                 "培训", "training", "教育", "education", "医疗", "surgery",
                                 "手术", "康复", "rehab", "协作", "collaborat", "游戏", "game",
                                 "体验", "experience", "设计", "design"]),

    # 化身与人体
    ("化身与人体", "人体与手部重建", ["hand", "手部", "手姿", "body", "人体", "全身", "pose",
                            "姿态", "human", "人体重建", "face", "面部", "head", "头部"]),
    ("化身与人体", "化身生成与驱动", ["avatar", "化身", "数字人", "talking head", "语音驱动",
                            "动画", "animat", "rig", "绑定", "skinning"]),
    ("化身与人体", "动作生成与运动合成", ["motion generat", "动作生成", "运动合成", "motion",
                                "动作", "运动", "trajectory", "轨迹", "gait", "步态"]),
    ("化身与人体", "服装与外观", ["garment", "服装", "cloth", "布料", "dress", "试穿", "try-on",
                          "fashion", "外观", "texture", "纹理"]),

    # 感知与认知
    ("感知与认知", "用户感知与体验", ["晕动症", "cybersickness", "motion sickness", "认知负荷",
                            "cognitive load", "comfort", "舒适", "感知质量", "quality of experience",
                            "presence", "临场感", "usability", "可用性"]),
    ("感知与认知", "空间推理与记忆", ["spatial reasoning", "空间推理", "空间认知", "memory", "记忆",
                            "recall", "召回", "spatial qa", "vqa", "推理", "reasoning"]),
    ("感知与认知", "自我中心视频理解", ["egocentric", "自我中心", "第一人称", "first-person",
                              "ego-", "ego ", "自中心"]),
    ("感知与认知", "场景理解与语义", ["semantic", "语义", "segment", "分割", "理解", "understand",
                            "recogni", "识别", "detection", "检测", "分类", "classif",
                            "scene understanding", "场景理解"]),

    # 评测与数据
    ("评测与数据", "数据集与采集基准", ["dataset", "数据集", "benchmark", "基准", "corpus", "语料"]),
    ("评测与数据", "评测指标与协议", ["metric", "指标", "evaluat", "评估", "评测", "protocol",
                            "协议", "measure", "度量"]),
    ("评测与数据", "综述与立场论文", ["survey", "综述", "review", "回顾", "position", "立场",
                            "perspective", "展望", "roadmap", "路线图"]),
]

# 人工混杂桶的默认 L1（规则未命中时的兜底）
FALLBACK = {
    "渲染与显示": "三维表征与渲染",
    "系统与平台": "器件触觉与系统",
    "空间计算与UI": "人机交互与界面",
    "具身交互": "人机交互与界面",
    "空间计算": "感知与认知",
}


def text_of(r):
    return (r.get("title", "") + " " + (r.get("title_zh") or "")).lower()


def classify(r):
    """返回 (L1, L2, 来源, 命中关键词)。来源: direct / split-rule / split-fallback"""
    old = r.get("track", "")
    t = text_of(r)
    if old == "—（非 XR）":
        return ("—（非 XR）", "—", "nonxr", "")
    if old in L1_DIRECT:
        l1 = L1_DIRECT[old]
        # L1 已定，仅在 L1 内部选 L2
        cands = [x for x in RULES if x[0] == l1]
        for _, l2, kws in cands:
            hit = next((k for k in kws if k in t), None)
            if hit:
                return (l1, l2, "direct", hit)
        return (l1, TAXONOMY[l1][0], "direct-default", "")
    if old in L1_SPLIT:
        for l1, l2, kws in RULES:
            hit = next((k for k in kws if k in t), None)
            if hit:
                return (l1, l2, "split-rule", hit)
        return (FALLBACK[old], TAXONOMY[FALLBACK[old]][0], "split-fallback", "")
    return ("未分类", "未分类", "unknown", "")


def main():
    rows = [json.loads(l) for l in open(REG, encoding="utf-8") if l.strip()]
    out = []
    for r in rows:
        l1, l2, src, hit = classify(r)
        out.append(dict(id=r["id"], title_zh=r.get("title_zh") or r.get("title", ""),
                        old=r.get("track", ""), l1=l1, l2=l2, src=src, hit=hit,
                        in_top10=bool(r.get("in_top10")), batch=r.get("batch", "")))
    print("总条目 %d" % len(out))
    print("\n== L1 分布 ==")
    for k, v in collections.Counter(o["l1"] for o in out).most_common():
        print("  %-14s %4d  %5.1f%%" % (k, v, 100.0 * v / len(out)))
    print("\n== 来源分布 ==")
    for k, v in collections.Counter(o["src"] for o in out).most_common():
        print("  %-16s %4d" % (k, v))
    print("\n== 需人工复核（split 桶规则未命中 / 未分类） ==")
    rev = [o for o in out if o["src"] in ("split-fallback", "unknown")]
    print("  %d 篇" % len(rev))
    for o in rev[:40]:
        print("   ", o["old"], "|", o["id"], "|", o["title_zh"][:44])
    print("\n== L2 覆盖 ==")
    l2c = collections.Counter(o["l2"] for o in out)
    for l1, subs in TAXONOMY.items():
        print("  [%s]" % l1)
        for s in subs:
            print("     %-20s %4d" % (s, l2c.get(s, 0)))
    print("\n== 旧赛道 -> 新 L1 交叉 ==")
    cross = collections.Counter((o["old"], o["l1"]) for o in out)
    for (a, b), v in sorted(cross.items(), key=lambda x: -x[1]):
        print("  %-14s -> %-14s %4d" % (a, b, v))

    # 门② 影响
    byb = collections.defaultdict(list)
    for o in out:
        if o["in_top10"]:
            byb[o["batch"]].append(o)
    drops = []
    for b in sorted(byb):
        rs = byb[b]
        old_n = len(set(x["old"] for x in rs))
        new_n = len(set(x["l1"] for x in rs if x["l1"] != "—（非 XR）"))
        if new_n < old_n:
            drops.append((b, old_n, new_n))
    print("\n== 门②（Top10 覆盖赛道数）变化 ==")
    for b, a, c in drops:
        print("  %-18s %d -> %d" % (b, a, c))
    print("  下降批次 %d / %d；新体系下 <4 个 L1 的批次：%d" % (
        len(drops), len(byb),
        sum(1 for b in byb if len(set(x["l1"] for x in byb[b] if x["l1"] != "—（非 XR）")) < 4)))

    if "--dump" in sys.argv:
        p = os.path.join(ROOT, "data", "reclass_preview.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print("\n已写出", p)


if __name__ == "__main__":
    main()
