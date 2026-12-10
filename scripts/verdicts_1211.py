# -*- coding: utf-8 -*-
"""对 data/residual_1211（440 条 nonxr）逐批通读后的判定落盘。

判 1 口径 = 属于 12 赛道之一（同 decision_probe.py 的 q2.1 定义）。
本批判 1 共 12 条（全部采纳，再走全文抓取→评分）；其余 428 条判 0。
红线：verdicts.jsonl 与 residual_1211.json 只报警，不写 registry。
"""
import io, json, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

KEEP = {
    "2612.13905": ("内容生成", "PartKey：冻结 3D 生成骨干上的免标注部件级 3D 生成"),
    "2612.14280": ("化身与人体", "LoFA-T2T2M：语言化格式对齐的可控文本到动作生成"),
    "2612.14282": ("化身与人体", "Anymotion：可控人体动作编辑的数据集/基准/基线"),
    "2612.14370": ("重建与SLAM", "LongTermSeg3D：在线零样本 3D 实例分割 + 长期地图更新"),
    "2612.14391": ("重建与SLAM", "ASAP-3R：几何基础模型极端稀疏视角的免训练加速"),
    "2612.14445": ("重建与SLAM", "Artisan3D：智能体消歧几何/材质/光照的室内场景重建"),
    "2612.14469": ("内容生成", "NaviCraft：原生 3D 潜空间的可泛化场景编辑"),
    "2612.14693": ("渲染与显示", "N log²N 辐射度全局光照求解（负光可收敛，可视化/渲染）"),
    "2612.15002": ("交互与输入", "GVT：稀疏 HD-sEMG 短窗手指关节运动解码（可穿戴手部输入）"),
    "2612.15059": ("内容生成", "Reference Forcing：带视觉参考的多轮交互式流式视频生成"),
    "2612.15464": ("化身与人体", "Beyond Motion Copying：指令引导的角色动画（保留原动作其余属性）"),
    "2612.15487": ("世界模型与仿真", "AHa-3D：3D 反馈精修循环的智能体 Real2Sim 重建"),
}


def main():
    idx = json.load(io.open("data/residual_1211/index.json", encoding="utf-8"))
    lines, n1 = [], 0
    for e in idx:
        pid = e["id"]
        if pid in KEEP:
            tr, why = KEEP[pid]
            lines.append(json.dumps({"n": e["n"], "verdict": 1, "track": tr, "why": why},
                                    ensure_ascii=False))
            n1 += 1
        else:
            lines.append(json.dumps({"n": e["n"], "verdict": 0}, ensure_ascii=False))
    open("data/residual_1211/verdicts.jsonl", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("index", len(idx), "verdict1", n1, "rate", round(n1 / len(idx) * 100, 2))


if __name__ == "__main__":
    main()
