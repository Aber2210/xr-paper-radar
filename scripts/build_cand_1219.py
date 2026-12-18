# -*- coding: utf-8 -*-
"""2026-12-18 公告 / 2026-12-19 拉取 候选池定稿：keep 53（主池 41 + 残差采纳 12）→ data/cand_1219.json（含 legacy track 供分组/报告用）。

legacy track 映射（历史 12 赛道口径，仅作兼容字段）：
  三维表征与渲染 → 神经渲染 / 渲染与显示（加速类）
  空间感知与建图定位 → 重建与SLAM
  生成与世界模型 → 世界模型与仿真 / 内容生成（三维生成类）
  人机交互与界面 → 空间计算与UI
  化身与人体 → 化身与人体
  感知与认知 → 感知与认知
  器件触觉与系统 → 触觉与多模态 / 渲染与显示（显示器件）
  评测与数据 → 评估与数据集
"""
import json, io, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

L2_TRACK = {
    "渲染加速与实时化": "渲染与显示",
    "系统传输与工具链": "系统与平台",
    "显示与光学器件": "渲染与显示",
}


def legacy_track(l1, l2):
    if l2 in L2_TRACK:
        return L2_TRACK[l2]
    return {
        "三维表征与渲染": "神经渲染",
        "空间感知与建图定位": "重建与SLAM",
        "生成与世界模型": ("内容生成" if l2 in ("三维与多视角生成", "视频与图像生成编辑") else "世界模型与仿真"),
        "人机交互与界面": "空间计算与UI",
        "化身与人体": "化身与人体",
        "感知与认知": "感知与认知",
        "器件触觉与系统": "触觉与多模态",
        "评测与数据": "评估与数据集",
    }[l1]


keep = json.load(io.open("data/xr_pool_1219_keep.json", encoding="utf-8"))
out = {}
for p, r in keep.items():
    out[p] = {
        "title": r["title"],
        "abstract": r["abstract"],
        "cat": r.get("cat"),
        "announce": r.get("announce", "new"),
        "published_rss": r.get("published_rss"),
        "recall": r.get("recall"),
        "l1": r["l1"],
        "l2": r["l2"],
        "l2_conf": r["l2_conf"],
        "track": legacy_track(r["l1"], r["l2"]),
        "why": r["why"],
    }
json.dump(out, open("data/cand_1219.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("cand", len(out))
from collections import Counter
print(Counter(v["track"] for v in out.values()).most_common())
