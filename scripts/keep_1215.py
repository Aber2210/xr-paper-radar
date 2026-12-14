# -*- coding: utf-8 -*-
"""2026-12-15 人工甄别定稿：xr_pool_1215.json（73 篇）+ 残差采纳 9 篇 → keep 39 / drop 43。"""
import json, io, os
from collections import Counter

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

KEEP = {
    # 三维表征与渲染
    "2612.17828": ("三维表征与渲染", "场景表示与重建质量", "VGGT 无位姿稀疏视角 3DGS 初始化"),
    "2612.17945": ("三维表征与渲染", "场景表示与重建质量", "Look Again：智能体引导校正的交互式高斯场景分割"),
    "2612.18033": ("三维表征与渲染", "场景表示与重建质量", "3D-GIFs：3D 高斯红外场多感官（RGB-热）重建"),
    "2612.18122": ("三维表征与渲染", "场景表示与重建质量", "ProbProj：高斯泼溅的概率投影相机自适应优化"),
    "2612.18148": ("三维表征与渲染", "渲染加速与实时化", "PolySplat：按负载区间感知的 3DGS 光栅化"),
    "2612.18343": ("三维表征与渲染", "场景表示与重建质量", "RISC-3D：真实采集到可交互 3D 场景（3DGS 环境）"),
    "2612.18731": ("三维表征与渲染", "场景表示与重建质量", "观测接地 3D 网格生成（Latent Forcing）"),
    # 空间感知与建图定位
    "2612.17794": ("空间感知与建图定位", "目标跟踪与运动估计", "RivetAR：移动 AR 连续动态锚定"),
    "2612.17922": ("空间感知与建图定位", "语义建图与场景图", "SAGE-Map：训练无关开放词表稠密语义建图"),
    "2612.18211": ("空间感知与建图定位", "语义建图与场景图", "ObsOcc：观测结构化高斯占据（具身场景语义占据）"),
    "2612.18375": ("空间感知与建图定位", "SLAM与里程计", "3D 基础模型位姿的边缘化优化（重审）"),
    "2612.18683": ("空间感知与建图定位", "三维重建与几何", "光度立体先验增强稀疏 MVS"),
    # 生成与世界模型
    "2612.18100": ("生成与世界模型", "仿真数字孪生与Real2Sim", "EgoReal2Sim：自我中心手-物交互物理仿真生成"),
    "2612.18243": ("生成与世界模型", "世界模型", "FCP：潜世界模型长程规划的未来上下文"),
    "2612.18338": ("生成与世界模型", "世界模型", "WorldTriage：多模态世界模型信念的证据修复"),
    "2612.18458": ("生成与世界模型", "三维与多视角生成", "AnchorWorld：最优传输的空间可控 3D 世界生成"),
    "2612.18615": ("生成与世界模型", "视频与图像生成编辑", "DECODE：长自回归视频生成漂移解耦"),
    "2612.18685": ("生成与世界模型", "三维与多视角生成", "Mosaic4D：射线锚定 4D 网格生成"),
    "2612.18975": ("生成与世界模型", "世界模型", "V-JEPA 2 视频世界模型表示几何与因果可控性"),
    # 人机交互与界面
    "2612.17565": ("人机交互与界面", "XR应用与用户研究", "R3Coach：原位 XR 健身训练重建-推荐-指导闭环"),
    "2612.18723": ("人机交互与界面", "XR应用与用户研究", "AR 博物馆前哥伦布陶器纹饰交互探索"),
    # 化身与人体
    "2612.17691": ("化身与人体", "动作生成与运动合成", "HArMo：自我中心双手 MANO 动作预测（混合现实辅助）"),
    "2612.18207": ("化身与人体", "人体与手部重建", "MiroHand：自我中心手部重建统一多模态模型"),
    "2612.18467": ("化身与人体", "化身生成与驱动", "MyoFLAME：FLAME 面部模型的逆物理肌肉激活层"),
    "2612.18661": ("化身与人体", "化身生成与驱动", "音驱动说话头实时化蒸馏（交互式化身）"),
    # 感知与认知
    "2512.15160": ("感知与认知", "空间推理与记忆", "EagleVision：BEV 接地思维链的视频空间推理"),
    "2612.17775": ("感知与认知", "空间推理与记忆", "Locate, Then Orient：3D 场景中情境态位姿检索"),
    "2612.18693": ("感知与认知", "空间推理与记忆", "LiveSpace：流式空间智能在线空间记忆"),
    # 器件触觉与系统
    "2612.18012": ("器件触觉与系统", "系统传输与工具链", "VGTT：6G 沉浸式通信的前馈视觉几何 token 传输"),
    # 评测与数据
    "2612.17667": ("评测与数据", "数据集与采集基准", "EgoREACH：真实工作场景自我中心动作/轨迹/3D 手部数据集"),
}

# 残差采纳 9 篇（来自 residual_1215.json，只作人工挑选输入，仍走全文+评分）
RESIDUAL = {
    "2612.17681": ("化身与人体", "人体与手部重建", "GHOST：未同步多视角人体 3D 重建"),
    "2612.17715": ("评测与数据", "数据集与采集基准", "AnnoAnything3D：2D 基础模型自动 3D 框标注"),
    "2612.17889": ("三维表征与渲染", "场景表示与重建质量", "EdiTok：token 空间编辑 3D 场景"),
    "2612.17656": ("三维表征与渲染", "场景表示与重建质量", "ObjBridge：对象级语言-3D 模型到场景检索"),
    "2612.18273": ("化身与人体", "动作生成与运动合成", "人体姿态生成先验学习"),
    "2612.18421": ("生成与世界模型", "三维与多视角生成", "ArchaeoRestore：视频生成的 3D 考古修复"),
    "2612.18487": ("感知与认知", "场景理解与语义", "3D-VLM 查询感知视觉 token 压缩"),
    "2612.18403": ("生成与世界模型", "世界模型", "WorldMemory：世界动作模型回忆+预测统一"),
    "2612.19038": ("感知与认知", "空间推理与记忆", "ArcheOne-3D：任意 3D 物体 grounding"),
}

DROP_GROUPS = {
    "遥感测绘/地球观测/无人机/自驾": [
        "2612.14367", "2612.17379", "2612.17421", "2612.17894", "2612.18392", "2612.18840", "2612.19001",
    ],
    "机器人操作/具身策略（VLA/抓取/人形/导航）": [
        "2612.17692", "2612.17694", "2612.17733", "2612.17761", "2612.17848", "2612.17858", "2612.17873",
        "2612.18062", "2612.18131", "2612.18377", "2612.17806", "2612.18505", "2612.18506", "2612.18550", "2612.18951",
        "2612.18985",
    ],
    "LLM/agent/安全/非 XR 评测": [
        "2612.17453", "2612.17580", "2612.17593", "2612.17710", "2612.17998", "2612.18160", "2612.18600",
    ],
    "泛 CV / 图像处理 / 其他": [
        "2612.17486", "2612.17699", "2612.17704", "2612.17744", "2612.17758", "2612.17981", "2612.18182",
        "2612.18259", "2612.18406", "2612.18497", "2612.18597", "2612.18760", "2612.18861",
    ],
}


def main():
    pool = json.load(io.open("data/xr_pool_1215.json", encoding="utf-8"))
    nonxr = json.load(io.open("data/nonxr_1215.json", encoding="utf-8"))
    res = json.load(io.open("data/residual_1215.json", encoding="utf-8"))
    for f in res["flagged"]:
        pid = f["id"]
        if pid in nonxr and pid not in pool:
            r = dict(nonxr[pid])
            r["recall"] = "RESIDUAL"
            pool[pid] = r
    print("pool(含残差) =", len(pool))
    reason_of = {}
    for reason, ids in DROP_GROUPS.items():
        for p in ids:
            reason_of[p] = reason
    keep, drop = {}, {}
    for p, r in pool.items():
        if p in KEEP:
            l1, l2, why = KEEP[p]
        elif p in RESIDUAL:
            l1, l2, why = RESIDUAL[p]
        else:
            rec = dict(r)
            rec["reason"] = reason_of.get(p, "泛 CV / 其他")
            drop[p] = rec
            continue
        rec = dict(r)
        rec.update({"l1": l1, "l2": l2, "l2_conf": "manual", "why": why})
        if p in RESIDUAL and "recall" not in rec:
            rec["recall"] = "RESIDUAL"
        keep[p] = rec
    print("keep", len(keep), "drop", len(drop))
    print("L1:", Counter(v["l1"] for v in keep.values()).most_common())
    print("L2:", Counter(v["l2"] for v in keep.values()).most_common())
    print("recall:", Counter(v["recall"].split(":")[0] for v in keep.values()).most_common())
    print("drop reasons:", Counter(v["reason"] for v in drop.values()).most_common())
    unmapped = [p for p, v in drop.items() if v["reason"] == "泛 CV / 其他"]
    print("未归组剔除:", len(unmapped), unmapped)
    json.dump(keep, open("data/xr_pool_1215_keep.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(drop, open("data/xr_pool_1215_drop.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
