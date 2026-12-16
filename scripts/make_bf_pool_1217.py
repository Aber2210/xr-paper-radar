# -*- coding: utf-8 -*-
"""2026-12-17 backfill 候选定稿：old_replace_1217.json（22 篇）→ 5 篇 XR 旧稿再公告。"""
import json, io, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PICK = {
    "2508.04078": ("三维表征与渲染", "场景表示与重建质量", "RLGS：强化学习自适应 3DGS 超参调优"),
    "2512.09617": ("三维表征与渲染", "材质光照与重打光", "FROMAT：三流特征路由生成式新视角合成材质迁移"),
    "2604.03730": ("人机交互与界面", "XR应用与用户研究", "XR 机器人遥操作可视化模态评估"),
    "2609.40222": ("生成与世界模型", "世界模型", "LOCI：流式世界模型空间线性记忆"),
    "2611.20518": ("评测与数据", "评测指标与协议", "单目度量深度均值之外：日常场景尺度失效分析"),
}

old = json.load(io.open("data/old_replace_1217.json", encoding="utf-8"))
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
json.dump(out, open("data/backfill_pool_1217.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("backfill_pool", len(out))
for p, v in out.items():
    print(p, v["l1"], "|", v["l2"], "|", v["title"][:70])
