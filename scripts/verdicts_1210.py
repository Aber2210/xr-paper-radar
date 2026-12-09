# -*- coding: utf-8 -*-
"""对 data/residual_1210（481 条 nonxr）逐批通读后的判定落盘。

判 1 口径 = 属于 12 赛道之一（同 decision_probe.py 的 q2.1 定义）。
本批判 1 共 20 条，全部拟采纳（再走全文抓取→评分）；其余 461 条判 0。
红线：本文件与 residual_1210.json 只报警，不写 registry。
"""
import io, json, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

KEEP = {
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
    idx = json.load(io.open("data/residual_1210/index.json", encoding="utf-8"))
    lines = []
    n1 = 0
    for e in idx:
        pid = e["id"]
        if pid in KEEP:
            tr, why = KEEP[pid]
            lines.append(json.dumps({"n": e["n"], "verdict": 1, "track": tr, "why": why},
                                    ensure_ascii=False))
            n1 += 1
        else:
            lines.append(json.dumps({"n": e["n"], "verdict": 0}, ensure_ascii=False))
    io.open("data/residual_1210/verdicts.jsonl", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("index", len(idx), "verdict rows", len(lines), "flagged", n1,
          "rate %.2f%%" % (100.0 * n1 / len(idx)))
    missing = [k for k in KEEP if k not in {e["id"] for e in idx}]
    print("keep not in index:", missing)


if __name__ == "__main__":
    main()
