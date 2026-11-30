"""2026-12-01 人工判定落盘：141 候选 → 采纳 49 篇（含赛道），其余剔除并归类原因。

判定口径：12 赛道定义见 skill §5.2。剔除集中在
  自驾/机器人操作与 VLA、医学影像（MRI/CT/内镜/病理）、通用 LLM 与 NLP、
  遥感测绘与卫星、无线通信、通用 2D 视觉与可解释性、纯机器人硬件（触觉传感器/人形控制）。
"""
import json

ADOPT = {
    "2611.34997": "渲染与显示",     # 空中 2D 投影体积显示（真正的显示硬件）
    "2611.35007": "世界模型与仿真", # JEPA 世界模型 content-geometry 权衡
    "2611.35119": "重建与SLAM",     # SCALE4D 度量 4D 建模
    "2611.35124": "交互与输入",     # Argus 可穿戴 VIO 动作捕捉
    "2611.35174": "重建与SLAM",     # S3-SLAM 单目 3DGS SLAM
    "2611.35287": "神经渲染",       # 前馈 GS 无界场景几何精度
    "2611.35307": "重建与SLAM",     # MeRM 稀疏视图网格重建
    "2611.35382": "神经渲染",       # SSF-GS 致密化
    "2611.35452": "重建与SLAM",     # SplatTether 3DGS 地图 VIO 定位
    "2611.35523": "神经渲染",       # Cavity Splatting 3DGS 水印
    "2611.35610": "世界模型与仿真", # IndoorMem 平面图空间脚手架
    "2611.35724": "触觉与多模态",   # 气味图谱 + VR 嗅觉
    "2611.35823": "交互与输入",     # VR 游戏（呼吸驱动）
    "2611.35962": "化身与人体",     # 2D→3D 人体重建综述
    "2611.36099": "重建与SLAM",     # LingBot-Map 2.0 流式重建
    "2611.36186": "神经渲染",       # Edit2MeshGS 场景编辑 + 网格
    "2611.36203": "化身与人体",     # StereoHand 自中心立体手部运动
    "2611.36220": "重建与SLAM",     # ARCH3D 分层建筑重建
    "2611.36315": "评估与数据集",   # ProxyVerse-15K 可编辑 3D 代理
    "2611.36369": "化身与人体",     # HandQuery 4D 手部重建
    "2611.36394": "内容生成",       # ArtReveal 铰接物体生成
    "2611.36476": "世界模型与仿真", # CamCanvas 相机绝对位姿控制
    "2611.36484": "内容生成",       # MeshAxiom 3D 资产栈
    "2611.36535": "世界模型与仿真", # HOIWorld 灵巧世界模型
    "2611.36562": "化身与人体",     # HiT 眼镜/手表 IMU 人体运动
    "2611.36594": "交互与输入",     # 手持工具位姿估计
    "2611.36849": "感知与认知",     # SpatialToM 空间心智理论
    "2611.36854": "感知与认知",     # HandContextLLM 可穿戴手部任务理解
    "2611.36925": "神经渲染",       # 3DGS 窄基线
    "2611.36957": "重建与SLAM",     # FReSH 场景-手联合重建
    "2611.36991": "内容生成",       # Rattan 网格生成
    "2611.37003": "世界模型与仿真", # World-R0 统一世界模型表征
    "2611.37005": "内容生成",       # TOPFlow 网格顶点生成
    "2611.37026": "世界模型与仿真", # Revisit with Evidence 空间记忆
    "2611.37083": "触觉与多模态",   # TouchAtlas 世界配准触觉图
    "2611.37087": "化身与人体",     # UniFoS 人体高斯
    "2611.37118": "评估与数据集",   # HABI-12K 合成室内数据集
    "2611.37182": "感知与认知",     # Zero to Hero 6DoF 位姿
    "2611.37259": "重建与SLAM",     # GTR-Mesh 几何纹理网格
    "2611.37349": "内容生成",       # Kiln 艺术家网格生成
    "2611.37387": "内容生成",       # TESLA 原生 4DGS 生成
    "2611.37444": "重建与SLAM",     # GS-SLAM 关键帧选择
    "2611.37461": "重建与SLAM",     # FlowSurf4D 动态表面重建
    "2611.37505": "系统与平台",     # Vibe Coding Reality AR 快速原型
    "2611.37560": "重建与SLAM",     # MGOE 前馈重建物体排除
    "2611.37686": "感知与认知",     # PREP 自中心长视频记忆
    "2611.37891": "重建与SLAM",     # InstanceRecon 实例分解重建
    "2611.37946": "重建与SLAM",     # Jojo4D 动态场景 BA
    "2611.37956": "神经渲染",       # 4EVER 体积视频精确渲染
}


def main():
    pool = json.load(open("data/xr_pool_1201.json", encoding="utf-8"))
    assert set(ADOPT) <= set(pool), sorted(set(ADOPT) - set(pool))
    rejected = {}
    for p in pool:
        if p in ADOPT:
            continue
        t = pool[p]["title"].lower()
        a = pool[p]["abstract"].lower()
        if any(k in t + a for k in ["driving", "lidar", "autonomous vehicle", "traffic"]):
            why = "自驾/交通感知"
        elif any(k in t + a for k in ["mri", "ct ", "computed tomography", "histolog", "endoscop",
                                      "pulmonary", "prostate", "cardiac", "mitral", "lung"]):
            why = "医学影像"
        elif any(k in t + a for k in ["vla", "manipulation", "humanoid", "grasp", "robot"]):
            why = "机器人操作/人形控制"
        elif any(k in t + a for k in ["llm", "language model", "recommendation", "speculative",
                                      "token", "vlm"]):
            why = "通用 LLM/NLP"
        elif any(k in t + a for k in ["satellite", "remote sensing", "sar ", "aerial navigation"]):
            why = "遥感测绘"
        elif any(k in t + a for k in ["ofdm", "wireless", "channel"]):
            why = "无线通信"
        elif any(k in t + a for k in ["gaze", "saliency", "cam ", "interpretab", "autoencoder",
                                      "segmentation", "handwritten", "bangla", "receptive field"]):
            why = "通用 2D 视觉/可解释性"
        else:
            why = "其他非 XR"
        rejected[p] = why
    json.dump(ADOPT, open("data/adopt_1201.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(rejected, open("data/rejected_1201.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    print("adopt", len(ADOPT), Counter(ADOPT.values()))
    print("rejected", len(rejected), Counter(rejected.values()))


if __name__ == "__main__":
    main()
