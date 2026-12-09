# -*- coding: utf-8 -*-
"""2026-12-10 残差采纳 + 候选池合并。

主池 47（data/xr_pool_1210_keep.json）+ 残差采纳 20（data/residual_1210.json flagged）→ cand_1210.json
红线：采纳者仍须走「全文抓取 → 评分 → 产物」，不得直接写 registry。
"""
import io, json, os, re
from collections import Counter

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

ADOPT = {
    "2612.11832": ("化身与人体", "BaReFit 服装重拟合到新体型/姿态（虚拟试穿基础能力）"),
    "2612.11880": ("神经渲染", "EdenLive 实时生成式渲染：游戏引擎代理视频→增强/风格化输出"),
    "2612.12264": ("化身与人体", "RfM 用视频扩散先验零样本为静态网格绑定骨骼并生成自由视角动画"),
    "2612.12298": ("化身与人体", "UpBeat 流式共语动作生成，面向具身/虚拟人实时驱动"),
    "2612.12324": ("重建与SLAM", "Seen2Map 生成式 3D 场景先验用于主动建图"),
    "2612.12408": ("化身与人体", "IB-Mixer 文本驱动双人交互动作生成"),
    "2612.12430": ("内容生成", "Hybrid3D-RL 混合空间强化学习做高保真 3D 生成"),
    "2612.12494": ("重建与SLAM", "循环基础 Transformer 做视频几何/3D 重建"),
    "2612.12511": ("渲染与显示", "AutoLight 由单张目标图反解 3D 场景光照"),
    "2612.12536": ("重建与SLAM", "CLORB 以自生成全局上下文增强 ORB 匹配（SLAM/SfM 前端）"),
    "2612.12666": ("系统与平台", "可字节压缩特征网格的神经纹理压缩，面向游戏引擎资产"),
    "2612.12671": ("触觉与多模态", "低功耗旋转电粘附离合器，面向可穿戴触觉器件"),
    "2612.12697": ("内容生成", "Loxi-Edit 实时参考引导角色替换（直播/虚拟制作）"),
    "2612.12698": ("内容生成", "OctGrow 稀疏八叉树增长的高效高分辨率 3D 生成"),
    "2612.12912": ("重建与SLAM", "VGGT-Δ 无位姿双图 3D 变化检测"),
    "2612.13320": ("内容生成", "TAG-Edit3D 单参考图文本引导 3D 场景编辑"),
    "2612.13372": ("化身与人体", "MotionMontage 人物动作与相机运镜联合生成（电影级 3D 表演）"),
    "2612.13468": ("重建与SLAM", "让视频生成模型成为强点跟踪器（动态场景追踪）"),
    "2612.13621": ("世界模型与仿真", "SimNet++ 由真实采集重建可物理交互世界"),
    "2612.13700": ("化身与人体", "WearAct 流式高保真可交互虚拟试穿"),
}


def main():
    nonxr = json.load(io.open("data/nonxr_1210.json", encoding="utf-8"))
    keep = json.load(io.open("data/xr_pool_1210_keep.json", encoding="utf-8"))
    res = json.load(io.open("data/residual_1210.json", encoding="utf-8"))
    flagged = {f["id"]: f for f in res["flagged"]}

    adopt = {}
    for p, (track, why) in ADOPT.items():
        if p not in nonxr:
            raise SystemExit("missing in nonxr: " + p)
        if p not in flagged:
            raise SystemExit("not flagged by residual scan: " + p)
        r = dict(nonxr[p])
        r["track"] = track
        r["recall"] = "RESIDUAL"
        r["source"] = "RESIDUAL"
        r["residual_why"] = why
        adopt[p] = r
    io.open("data/residual_adopt_1210.json", "w", encoding="utf-8").write(
        json.dumps(adopt, ensure_ascii=False, indent=1))

    cand = {}
    for p, v in keep.items():
        v = dict(v)
        v["source"] = "KW" if v.get("recall", "").startswith("KW") else (
            "KW_COOCC" if v.get("recall", "").startswith("KW_COOCC") else "TITLE_EXTRA")
        cand[p] = v
    for p, v in adopt.items():
        cand[p] = v
    io.open("data/cand_1210.json", "w", encoding="utf-8").write(
        json.dumps(cand, ensure_ascii=False, indent=1))

    ids = sorted(cand)
    bad = [i for i in ids if not re.fullmatch(r"\d{4}\.\d{4,5}", i)]
    if bad:
        raise SystemExit("bad ids: %s" % bad)
    io.open("data/_ids_1210_clean.txt", "w", encoding="utf-8").write(",".join(ids))

    print("keep", len(keep), "adopt", len(adopt), "cand", len(cand))
    print("tracks:", Counter(v["track"] for v in cand.values()).most_common())
    print("announce:", Counter(v["announce"] for v in cand.values()).most_common())
    print("source:", Counter(v["source"] for v in cand.values()).most_common())
    print("ids:", len(ids))


if __name__ == "__main__":
    main()
