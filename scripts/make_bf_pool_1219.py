# -*- coding: utf-8 -*-
"""2026-12-18 公告组 backfill 候选定稿：old_replace_1219.json（22 篇）→ 3 篇 XR 旧稿再公告。"""
import json, io, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PICK = {
    "2309.05658": ("评测与数据", "综述与立场论文", "体积视频综述：从采集、压缩、传输到渲染与显示的全链路信息保留"),
    "2608.15651": ("三维表征与渲染", "场景表示与重建质量", "Gaussian-JEPA：3D 高斯泼溅资产的自监督潜在预测（概率化隐藏区不确定性）"),
    "2609.04860": ("评测与数据", "数据集与采集基准", "Domain3D-CIL：异构 3D 类增量学习基准（CAD/RGB-D/重建/损坏点云）"),
}

old = json.load(io.open("data/old_replace_1219.json", encoding="utf-8"))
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
json.dump(out, open("data/backfill_pool_1219.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("backfill_pool", len(out))
for p, v in out.items():
    print(p, v["l1"], "|", v["l2"], "|", v["title"][:70])
