# -*- coding: utf-8 -*-
"""2026-12-09 残差采纳：从 data/residual_1209.json 的 75 条报警清单中人工挑选 20 条入候选池。

红线：采纳者仍须走「全文抓取 → 评分 → 产物」，不得直接写 registry。
产出：
  data/residual_adopt_1209.json   采纳清单（含 track / why）
  data/cand_1209.json             本批候选池 = 主池 83 + 残差采纳 20
"""
import json, io

ADOPT = {
    "2612.08009": ("内容生成", "4D 场景生成，相机轨迹闭环"),
    "2612.08285": ("交互与输入", "虚拟环境中人类行为的多模态分析"),
    "2612.08348": ("化身与人体", "单图+文本生成度量级人体动作，场景交互"),
    "2612.08518": ("世界模型与仿真", "可探索可重访的持久世界生成"),
    "2612.08657": ("重建与SLAM", "流式视频 3D 几何重建与缓存"),
    "2612.08678": ("重建与SLAM", "单目视频 4D 多物体交互重建"),
    "2612.08726": ("渲染与显示", "室内光照材质逆渲染与重打光"),
    "2612.08793": ("重建与SLAM", "激光-视觉-惯性里程计融合"),
    "2612.08809": ("世界模型与仿真", "全景记忆增强世界模型一致性"),
    "2612.08816": ("化身与人体", "实时人体动作流式生成"),
    "2612.10398": ("重建与SLAM", "前馈式视觉表面学习与场景状态"),
    "2612.10577": ("重建与SLAM", "轨迹受限退化几何下的神经建图"),
    "2612.10796": ("内容生成", "统一生成式场景模型"),
    "2612.10836": ("内容生成", "可交互铰接 3D 资产生成"),
    "2612.10865": ("重建与SLAM", "循环前馈 Transformer 的 SfM"),
    "2612.10959": ("内容生成", "指令驱动的 agentic 3D 编辑"),
    "2612.11115": ("世界模型与仿真", "语言编译为可执行动态场景"),
    "2612.11499": ("内容生成", "代码化图像到 3D 场景生成"),
    "2612.11709": ("感知与认知", "单目任意提示 3D 定位"),
    "2612.11716": ("化身与人体", "语音驱动 3D 面部动画"),
}


def main():
    nonxr = json.load(io.open("data/nonxr_1209.json", encoding="utf-8"))
    keep = json.load(io.open("data/xr_pool_1209_keep.json", encoding="utf-8"))
    adopt = {}
    for p, (track, why) in ADOPT.items():
        if p not in nonxr:
            raise SystemExit("missing in nonxr: " + p)
        r = dict(nonxr[p])
        r["track"] = track
        r["recall"] = "RESIDUAL"
        r["source"] = "RESIDUAL"
        r["residual_why"] = why
        adopt[p] = r
    io.open("data/residual_adopt_1209.json", "w", encoding="utf-8").write(
        json.dumps(adopt, ensure_ascii=False, indent=1))

    cand = {}
    for p, v in keep.items():
        v = dict(v)
        v["source"] = "KW" if v.get("recall", "").startswith("KW") else "TITLE_EXTRA"
        cand[p] = v
    for p, v in adopt.items():
        cand[p] = v
    io.open("data/cand_1209.json", "w", encoding="utf-8").write(
        json.dumps(cand, ensure_ascii=False, indent=1))
    from collections import Counter
    print("cand", len(cand), "| keep", len(keep), "| adopt", len(adopt))
    print("tracks:", Counter(v["track"] for v in cand.values()).most_common())
    print("source:", Counter(v["source"] for v in cand.values()).most_common())
    print("IDS=" + ",".join(sorted(adopt)))


if __name__ == "__main__":
    main()
