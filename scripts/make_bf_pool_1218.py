# -*- coding: utf-8 -*-
"""2026-12-18 backfill 候选定稿：old_replace_1218.json（27 篇）→ 6 篇 XR 旧稿再公告。"""
import json, io, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PICK = {
    "2507.11797": ("人机交互与界面", "XR应用与用户研究", "MURMR：混合现实头显多模态协作行为自动分析"),
    "2508.05899": ("生成与世界模型", "三维与多视角生成", "HOLODECK 2.0：视觉语言引导可编辑 3D 世界生成"),
    "2509.18662": ("器件触觉与系统", "触觉与多模态反馈", "FlexGuard：力量训练上身反馈安全脚手架设计空间"),
    "2604.05156": ("空间感知与建图定位", "SLAM与里程计", "间歇 GNSS 路标-惯性 SLAM 同步观测器设计"),
    "2606.19985": ("三维表征与渲染", "场景表示与重建质量", "光场遮挡移除：VLM 语义精化混合框架"),
    "2607.22123": ("空间感知与建图定位", "SLAM与里程计", "Learned VIO Needs an Anchor：门控物理先验双分支 VIO"),
}

old = json.load(io.open("data/old_replace_1218.json", encoding="utf-8"))
out = {}
for p, (l1, l2, why) in PICK.items():
    r = old[p]
    assert not r.get("in_registry"), p
    out[p] = {
        "cat": r.get("cat"),
        "title": r["title"],
        "abstract": r["abstract"],
        "announce": r.get("announce", "replace"),
        "published_rss": r.get("published_rss"),
        "l1": l1, "l2": l2, "l2_conf": "manual", "why": why,
    }
json.dump(out, open("data/backfill_pool_1218.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("backfill_pool", len(out))
for p, v in out.items():
    print(p, v["l1"], "|", v["l2"], "|", v["title"][:70])
