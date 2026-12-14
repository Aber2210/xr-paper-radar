# -*- coding: utf-8 -*-
"""l2_veto.py —— L2 一致性否决表（由 2026-12-14 的 55 条判错归纳）

背景：关键词打分已饱和（加摘要更差，见 data/l2_abstract_exp_1214.md）。
但判错不是随机的：集中在「孪生 L2 互换」与「跨 L1 被宽词吸走」两类。
故不用更强的分类器，而用**事后一致性否决**：标题已明确表达某类贡献、却被判给相邻 L2 时，改判。

规则必须由 ≥2 个实测错例支撑，否则不允许加入（防过拟合）。

用法：
    python scripts/l2_veto.py                 # 在现库上跑，列出将改条目（应为 0 或极少）
    python scripts/l2_veto.py --test55        # 摘掉 55 条 override 后，测规则能捞回多少
"""
import argparse
import io
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
sys.path.insert(0, "scripts")
import migrate_tracks as mt

# (名称, 标题模式, 原 L2 集合, 新 L1, 新 L2, 错例数)
VETO = [
    ("说话头/唇形→化身驱动", r"说话头|唇形|talking head|头部化身|head avatar",
     {"人体与手部重建"}, "化身与人体", "化身生成与驱动", 3),
    ("手语/动作生成→动作合成", r"手语|动作生成|动作编排|文生动作|text-to-motion|运动合成|动作组合",
     {"人体与手部重建", "化身生成与驱动"}, "化身与人体", "动作生成与运动合成", 6),
    ("3D 生成→三维与多视角生成", r"3d 场景生成|3d 资产|网格生成|高斯生成|4d 高斯|4d 生成|图集场",
     {"仿真数字孪生与Real2Sim"}, "生成与世界模型", "三维与多视角生成", 9),
    ("重建（非生成）→三维重建与几何", r"重建|reconstruct",
     {"视频与图像生成编辑", "仿真数字孪生与Real2Sim"}, "空间感知与建图定位", "三维重建与几何", 4),
    ("推理/记忆→空间推理与记忆", r"推理|记忆|reasoning|memory",
     {"三维重建与几何"}, "感知与认知", "空间推理与记忆", 3),
    ("可用性/用户研究→XR应用", r"可用性|用户研究|usability study",
     {"输入模态与交互技术"}, "人机交互与界面", "XR应用与用户研究", 3),
    ("场景图→语义建图", r"场景图|scene graph",
     {"SLAM与里程计"}, "空间感知与建图定位", "语义建图与场景图", 2),
]
EXCL = re.compile(r"生成|generate|编辑|edit|合成|synthes", re.I)


def apply_veto(title, l1, l2):
    t = (title or "").lower()
    for name, pat, src, nl1, nl2, _n in VETO:
        if l2 not in src:
            continue
        if not re.search(pat, t, re.I):
            continue
        if nl2 == "三维重建与几何" and EXCL.search(t):   # 生成类不算重建
            continue
        return nl1, nl2, name
    return l1, l2, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test55", action="store_true")
    args = ap.parse_args()

    rows = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
    notes = mt.load_note_text()

    if not args.test55:
        ch = []
        for r in rows:
            bid = r["id"].replace("arXiv:", "")
            c = mt.classify(r, notes.get(bid, ("", "")))
            l1, l2, hit = apply_veto((r.get("title") or "") + " " + (r.get("title_zh") or ""),
                                     c["l1"], c["l2"])
            if l2 != r.get("l2"):
                ch.append((r["id"], r.get("l2"), l2, hit))
        print("现库规则变更：%d 条" % len(ch))
        for x in ch[:10]:
            print("  ", x)
        return 0

    # --test55：用 2026-12-14 的 55 条人工目标当金标准，测否决表的回收率
    targets = json.load(io.open("data/l2_veto_targets.json", encoding="utf-8"))
    caught = miss = 0
    misses = []
    for bid, (tl1, tl2) in targets.items():
        r = next((x for x in rows if x["id"].endswith(bid)), None)
        if not r:
            continue
        saved = mt.OVERRIDE.pop(bid, None)
        try:
            c = mt.classify(r, notes.get(bid, ("", "")))
        finally:
            if saved:
                mt.OVERRIDE[bid] = saved
        l1, l2, hit = apply_veto((r.get("title") or "") + " " + (r.get("title_zh") or ""), c["l1"], c["l2"])
        if l2 == tl2:
            caught += 1
        else:
            miss += 1
            misses.append((bid, tl2, c["l2"], l2, hit))
    print("金标准 %d 条：规则回收 %d（%.0f%%），未回收 %d"
          % (len(targets), caught, 100.0 * caught / max(1, len(targets)), miss))
    for m in misses[:10]:
        print("   未回收 %s 目标=%s 原判=%s 规则后=%s 命中=%s" % m)

    # 误伤：对未在 targets 里、且现在是 manual 的行，规则是否要改（应尽量少）
    fp = 0
    for r in rows:
        bid = r["id"].replace("arXiv:", "")
        if bid in targets or r.get("l2_conf") != "manual":
            continue
        l1, l2, hit = apply_veto((r.get("title") or "") + " " + (r.get("title_zh") or ""),
                                 r.get("l1"), r.get("l2"))
        if l2 != r.get("l2"):
            fp += 1
    print("对既有 manual 行的误改：%d 条" % fp)
    return 0


if __name__ == "__main__":
    sys.exit(main())
