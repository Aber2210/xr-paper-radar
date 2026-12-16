# -*- coding: utf-8 -*-
"""2026-12-17 残差逐条判定：默认 0，命中的 15 条写 1 + 赛道 + 依据。"""
import io, json

idx = json.load(io.open("data/residual_1217/index.json", encoding="utf-8"))
n_of = {r["id"]: r["n"] for r in idx}

ADOPT = {
    "2612.23668": ("三维表征与渲染", "刚性 SE(3) 位姿位置编码用于多视图 Transformer"),
    "2612.24028": ("感知与认知", "全景 ERP 开放词表分割的文本-视觉提示协作"),
    "2612.24569": ("生成与世界模型", "户型图→可编辑 3D 场景程序→室内漫游视频生成"),
    "2612.24867": ("生成与世界模型", "热-力-辐射耦合 MPM 材质视觉仿真（从图像反演物理属性）"),
    "2612.25010": ("生成与世界模型", "代码世界模拟器 + 视频模型作实时渲染器"),
    "2612.25124": ("空间感知与建图定位", "几何预训练表征做多视图视觉消歧（异常帧剔除/位姿估计）"),
    "2612.23561": ("化身与人体", "交互反馈优化的场景感知人体动作生成"),
    "2612.24306": ("感知与认知", "360 全景球面掩码 JEPA 自监督表征"),
    "2612.24119": ("空间感知与建图定位", "超高分辨率航拍前馈 3R（分块注意力）"),
    "2612.25145": ("三维表征与渲染", "MapSplat：前馈几何延伸至被遮挡表面（2.6D）"),
    "2612.23863": ("化身与人体", "智能体式单目人体运动网格精修"),
    "2612.24195": ("化身与人体", "UniBody：单解码器无标签加速 SAM 3D Body 全身网格"),
    "2612.24253": ("空间感知与建图定位", "边界与固定装置引导的室内 3D 重建平面图细化"),
    "2612.24289": ("生成与世界模型", "Pro3D-Editor++：文本引导 3D 编辑的主动视角接地"),
    "2612.24746": ("化身与人体", "FAVOR：遮挡下音视频 4D 人脸重建"),
}

L = []
for r in idx:
    pid = r["id"]
    if pid in ADOPT:
        l1, why = ADOPT[pid]
        rec = {"n": r["n"], "verdict": 1, "l1": l1, "track": l1, "why": why}
    else:
        rec = {"n": r["n"], "verdict": 0}
    L.append(json.dumps(rec, ensure_ascii=False))
io.open("data/residual_1217/verdicts.jsonl", "w", encoding="utf-8").write("\n".join(L) + "\n")
print("total", len(L), "adopt", sum(1 for r in idx if r["id"] in ADOPT))
print("check n", [n_of[p] for p in ADOPT])
