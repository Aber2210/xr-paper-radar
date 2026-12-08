# -*- coding: utf-8 -*-
"""2026-12-09 人工甄别定稿：对 xr_pool_1209.json（204 篇）逐篇判读，产出 keep / drop，
并按 12 赛道归类。判读依据 = 标题 + 摘要前两句（不做全文推断）。

口径：
- 保留：AR/VR/MR/XR 及强相关（3DGS/NeRF/重建/SLAM/动捕/化身/触觉/空间计算/近眼/眼动/3D 内容/世界模型）。
- 剔除：仅字面命中「spatial/tracking/depth/hand/presence」的泛 CV、遥感、医疗影像、
  机器人操作（VLA/抓取/人形/水下/无人机）、GUI/文档/语音/量子/地球物理等。
"""
import json, io

KEEP = {
    "2612.08017": "感知与认知",      # EgoRecall streaming egocentric 3DVG
    "2612.08033": "交互与输入",      # GazeSync eye tracking sync
    "2612.08049": "系统与平台",      # head-worn egocentric VIO device spec
    "2612.08113": "神经渲染",        # WavNAF neural acoustic fields
    "2612.08116": "神经渲染",        # SplatSound 3DGS + spatial audio
    "2612.08126": "重建与SLAM",      # natural-image stereograms for FF 3D
    "2612.08135": "世界模型与仿真",  # Waypoint-2 real-time video world model
    "2612.08153": "重建与SLAM",      # SwiftEvGS event pose-free 3DGS
    "2612.08160": "化身与人体",      # global human mocap mono + IMU
    "2612.08164": "神经渲染",        # DAH-GS hyperspectral GS
    "2612.08203": "内容生成",        # AtlasField textured 3D assets
    "2612.08218": "评估与数据集",    # EgoHome egocentric annotations
    "2612.08223": "重建与SLAM",      # WireDiT 3D wireframe recon
    "2612.08229": "感知与认知",      # CondGaze gaze forecasting
    "2612.08286": "重建与SLAM",      # triangulation-guided 3DGS surface
    "2612.08303": "内容生成",        # video DiT as Gaussian Atlas generator
    "2612.08339": "内容生成",        # adaptive octree contouring mesh VAE
    "2612.08438": "神经渲染",        # GeoFix sparse-view 3DGS repair
    "2612.08504": "内容生成",        # CODaC camera-controlled video gen
    "2612.08557": "感知与认知",      # PI-SAE 3D multimodal FM interpretability
    "2612.08637": "世界模型与仿真",  # TeamEgoWAM egocentric world-action
    "2612.08739": "重建与SLAM",      # SDFleap neural SDF
    "2612.08790": "世界模型与仿真",  # PhotoKoopman-ODE 3DGS world model
    "2612.08858": "感知与认知",      # EgoLayout scene representation
    "2612.08881": "感知与认知",      # FM physics knowledge (tactile/audio/spatial)
    "2612.08903": "交互与输入",      # sEMG-to-3D hand pose
    "2612.08944": "神经渲染",        # VisNet point cloud visibility
    "2612.08949": "神经渲染",        # SplatStamp 3DGS watermark
    "2612.09004": "系统与平台",      # 3DGS compression tutorial/codec
    "2612.09141": "触觉与多模态",    # explicit contact fields tactile repr
    "2612.09190": "触觉与多模态",    # affective haptics context-dependent
    "2612.09212": "感知与认知",      # geometry-aware token reduction MDE
    "2612.09218": "系统与平台",      # StareToPair XR secure pairing
    "2612.09224": "系统与平台",      # WebXR UI-attack vetting
    "2612.09356": "感知与认知",      # STAROcc open-vocab 3D occupancy
    "2612.09386": "化身与人体",      # EgoMax3D egocentric full-body recon
    "2612.09463": "触觉与多模态",    # NativeTouch tactile MLLM
    "2612.09495": "重建与SLAM",      # scene tokens -> adaptive Gaussians
    "2612.09524": "重建与SLAM",      # ParS3R part-aware semantic 3D recon
    "2612.09540": "重建与SLAM",      # crop-induced geometry drift FF 3D
    "2612.09555": "系统与平台",      # progressive mesh compression
    "2612.09587": "内容生成",        # QuadLoom quad retopology
    "2612.09691": "感知与认知",      # Despa depth-grounded VLM spatial
    "2612.09748": "神经渲染",        # ViPFixer video diffusion 3DGS repair
    "2612.09752": "感知与认知",      # foveated view set transformers
    "2612.09874": "神经渲染",        # 3D consistency tokens feedforward 3DGS
    "2612.10018": "交互与输入",      # EgoWAVE AR glasses eye/head encoding
    "2612.10082": "感知与认知",      # RePDepth lightweight MDE
    "2612.10095": "重建与SLAM",      # parallax blindness FF 3D recon
    "2612.10200": "重建与SLAM",      # illumination distorts FF geometry
    "2612.10215": "重建与SLAM",      # T-LRM dynamic multi-view recon
    "2612.10270": "神经渲染",        # IntrinsicGrid 3D intrinsic editing
    "2612.10299": "评估与数据集",    # ScanRepair LiDAR missing surface benchmark
    "2612.10300": "感知与认知",      # FALD-Stereo efficient stereo
    "2612.10359": "评估与数据集",    # OVSQA NVS quality assessment
    "2612.10366": "世界模型与仿真",  # SemWM streaming world models
    "2612.10413": "内容生成",        # SuperArt superquadric articulated objects
    "2612.10442": "化身与人体",      # DressFlow dynamic garment recon
    "2612.10443": "化身与人体",      # PIS skinning weight refinement (rigging)
    "2612.10476": "化身与人体",      # single-image avatars neural dynamical systems
    "2612.10571": "化身与人体",      # Factor Forcing streaming talking avatars
    "2612.10607": "内容生成",        # compact CSG abstraction
    "2612.10626": "重建与SLAM",      # MemWin long-video 4D models
    "2612.10637": "触觉与多模态",    # SONATINE spatial audio LLM
    "2612.10668": "触觉与多模态",    # multisensory redundant mappings in VR
    "2612.10681": "感知与认知",      # LE-Filter point cloud denoising
    "2612.10725": "重建与SLAM",      # InRaST Gaussian-splatting SLAM accel
    "2612.10824": "神经渲染",        # PMVSplat generalizable 3DGS
    "2612.10864": "神经渲染",        # DMVA-GS depth-guided generalizable 3DGS
    "2612.10899": "重建与SLAM",      # Mathes agentic single-view 3D recon
    "2612.10951": "神经渲染",        # VoLoDSplat voxel feedforward GS
    "2612.11021": "感知与认知",      # MonoManiac monocular metric geometry
    "2612.11034": "重建与SLAM",      # VibeShaping single-image 3D scene
    "2612.11062": "化身与人体",      # HOI-GPT 4D hand-object recon
    "2612.11094": "神经渲染",        # GVF 3D Gaussian video field
    "2612.11133": "重建与SLAM",      # TSDF surface verification stereo SLAM
    "2612.11220": "交互与输入",      # password managers in VR
    "2612.11255": "重建与SLAM",      # RGB SLAM planar Gaussian
    "2612.11369": "化身与人体",      # FootAnchor online HMR metric scale
    "2612.11389": "感知与认知",      # Just Point Transformers
    "2612.11483": "世界模型与仿真",  # spatial latent scene reps for world models
    "2612.11598": "评估与数据集",    # EgoIDK abstention egocentric benchmark
    "2612.11717": "神经渲染",        # PointSplatV2 feedforward 4D GS
}

DROP_REASON = {
    "2612.08574": "UAV 4D 占据世界模型（无人机域）",
    "2612.09018": "VLM 工具调用空间推理（agent 规划）",
    "2612.10325": "因果视频生成（无 3D 表示）",
    "2612.10655": "城市级数字孪生（自动驾驶/遥感）",
    "2612.11123": "城市级 3D 生成（自动驾驶/测绘）",
    "2612.10888": "视频编辑（3D 代理仅作中间件）",
    "2612.09231": "通用 1D/2D/3D 多模态生成（非 XR）",
}


def main():
    pool = json.load(io.open("data/xr_pool_1209.json", encoding="utf-8"))
    keep, drop = {}, {}
    for p, v in pool.items():
        if p in KEEP:
            v = dict(v)
            v["track"] = KEEP[p]
            keep[p] = v
        else:
            v = dict(v)
            v["drop_reason"] = DROP_REASON.get(p, "泛 CV/机器人/医疗/遥感/GUI 等非 XR")
            drop[p] = v
    io.open("data/xr_pool_1209_keep.json", "w", encoding="utf-8").write(
        json.dumps(keep, ensure_ascii=False, indent=1))
    io.open("data/xr_drop_1209.json", "w", encoding="utf-8").write(
        json.dumps(drop, ensure_ascii=False, indent=1))
    from collections import Counter
    print("pool", len(pool), "keep", len(keep), "drop", len(drop))
    print("tracks:", Counter(v["track"] for v in keep.values()).most_common())
    print("announce:", Counter(v["announce"] for v in keep.values()).most_common())
    print("ids:", ",".join(sorted(keep)))


if __name__ == "__main__":
    main()
