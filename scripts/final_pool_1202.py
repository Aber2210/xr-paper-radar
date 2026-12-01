# -*- coding: utf-8 -*-
"""2026-12-02 定稿 XR 池：对 195 篇 KW/扩展词候选逐篇核摘要后的收录清单（61 篇）+ 剔除归因。

剔除口径（沿用 11-19 以来的一致性）：主题落在自驾/机器人操作与导航/医学影像/遥感测绘/
通用 LLM 与 IR/2D 视觉任务/通信与光学器件的，一律不收，即使摘要里出现 "spatial"/"tracking"/
"hand" 等泛词。只保留与 VR/AR/MR/XR 或沉浸式内容管线（重建、渲染、化身、世界模型、
空间交互、触觉、显示）有直接关系的稿件。
"""
import json
from collections import Counter

TRACK = {
    "2611.38076": "重建与SLAM",     # event 6-DoF relocalization
    "2611.38189": "化身与人体",     # 3D face subtle expressions
    "2611.38215": "重建与SLAM",     # depth-enhanced visual relocalization (AR/MR)
    "2611.38391": "神经渲染",       # SH optimizer for 3DGS memory
    "2611.38397": "评估与数据集",   # WM-Bench egocentric working memory
    "2611.38609": "内容生成",       # WorldSmith 3D/4D agentic creation
    "2611.38666": "评估与数据集",   # S3AL hand-object annotation
    "2611.38753": "化身与人体",     # GauBlend one-shot head avatar
    "2611.38765": "重建与SLAM",     # short-long memory streaming recon
    "2611.38785": "神经渲染",       # 3DGS degraded inputs
    "2611.38893": "世界模型与仿真",  # MultiControl multi-agent egocentric WM
    "2611.38950": "化身与人体",     # EgoM3 multi-human mesh from egocentric
    "2611.39108": "重建与SLAM",     # state-based online 3D recon
    "2611.39121": "重建与SLAM",     # Keystone SfM refinement
    "2611.39124": "神经渲染",       # 4D NVS test-time solver
    "2611.39152": "系统与平台",     # tele-ultrasound mobile AR
    "2611.39165": "神经渲染",       # SimpleTet tetrahedral NVS
    "2611.39219": "空间计算与UI",   # RealityTrace XR interface
    "2611.39362": "神经渲染",       # PerturbGS camera perturbations
    "2611.39370": "内容生成",       # PanoTrek explorable 3D worlds
    "2611.39390": "化身与人体",     # SoulLink avatar affect
    "2611.39478": "重建与SLAM",     # FoundationCov predictive covariance
    "2611.39576": "内容生成",       # Scribe3D VR sketch to 3D
    "2611.39665": "重建与SLAM",     # TwinScape-GS city-scale surfaces
    "2611.39679": "内容生成",       # MIRA HOI video generation
    "2611.39800": "重建与SLAM",     # Trac3R pose-grounded object recon
    "2611.39801": "渲染与显示",     # JADE subsurface scattering
    "2611.39952": "感知与认知",     # aViTs foveated tokenisation
    "2611.39957": "系统与平台",     # neurosurgical AR trajectory
    "2611.40152": "神经渲染",       # Warp-2DGS
    "2611.40241": "内容生成",       # long-term HOI composition
    "2611.40252": "空间计算与UI",   # reality-virtuality continuum transition
    "2611.40342": "神经渲染",       # wide-angle Gaussian ray tracing
    "2611.40471": "感知与认知",     # egocentric trajectory spatial reasoning
    "2611.40498": "评估与数据集",   # WhoMoved-Bench 4D recon
    "2611.40500": "重建与SLAM",     # RAPP3R relational 3D recon
    "2611.40630": "触觉与多模态",   # V2SA-Bench spatial audio for AR/VR
    "2611.40662": "化身与人体",     # CATCH hand-object from egocentric
    "2611.40717": "空间计算与UI",   # immersive/situated analytics patterns
    "2611.40737": "感知与认知",     # EgoSPARK egocentric causal QA
    "2611.40830": "化身与人体",     # Proteus clothed humans
    "2611.41022": "系统与平台",     # android avatar teleoperation data
    "2611.41137": "重建与SLAM",     # VGGT-Long++
    "2611.41228": "世界模型与仿真",  # relational state spatial WM
    "2611.41237": "世界模型与仿真",  # WorldCompiler streaming world state
    "2611.41251": "重建与SLAM",     # CoAgent3D cooperative repair
    "2611.41273": "重建与SLAM",     # Fix4D 4D tracking refinement
    "2611.41312": "评估与数据集",   # EmoRama3D affective 3D environments
    "2611.41353": "神经渲染",       # Foresight dynamic GS uncertainty
    "2611.41415": "感知与认知",     # StreamTAP3D 3D point tracking
    "2611.41423": "感知与认知",     # MURIS indoor map reasoning
    "2611.41540": "评估与数据集",   # RealMobility-117K articulated
    "2611.41552": "触觉与多模态",   # Rosetta Touch tactile dataset
    "2611.41593": "触觉与多模态",   # HapTwin visuo-haptic articulated
    "2611.41597": "系统与平台",     # FRAME VR facial-reactive film
    "2611.41686": "重建与SLAM",     # EvSync4D event-RGB calibration
    "2611.41695": "世界模型与仿真",  # Dynamics-Claw streaming 4D world
    "2611.41722": "重建与SLAM",     # Stable3R streaming recon
    "2611.41827": "世界模型与仿真",  # reciprocal world models
    "2611.41893": "神经渲染",       # FlowSplat normalizing flows
    "2611.41905": "重建与SLAM",     # Scaffold3D SfM-conditioned pointmap
}

REJECT = {
    "robot": "机器人操作/导航/人形（25 篇）",
    "driving": "自动驾驶/城市道路重建（9 篇）",
    "medical": "医学影像与临床（5 篇）",
    "remote": "遥感/农业/海洋/地球观测（4 篇）",
    "llm": "通用 LLM / IR / 文档理解（13 篇）",
    "vision2d": "2D 检测跟踪与视频理解（14 篇）",
    "hw": "通信/光学器件/计算摄影（6 篇）",
    "other": "其他非 XR（8 篇）",
}


def main():
    xr = json.load(open("data/xr_pool_1202.json", encoding="utf-8"))
    final = {}
    for i, tr in TRACK.items():
        if i not in xr:
            raise SystemExit("轨道表里的 id 不在候选池: " + i)
        rec = dict(xr[i])
        rec["track"] = tr
        final[i] = rec
    left = [i for i in xr if i not in TRACK]
    print("候选 %d → 收录 %d，剔除 %d" % (len(xr), len(final), len(left)))
    print("赛道分布:", Counter(v["track"] for v in final.values()).most_common())
    json.dump(final, open("data/xr_final_1202.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({i: xr[i]["title"] for i in left}, open("data/rejected_1202.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("saved data/xr_final_1202.json")


if __name__ == "__main__":
    main()
