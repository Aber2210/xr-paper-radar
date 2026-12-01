# -*- coding: utf-8 -*-
"""backfill_pool_1202.py — 从 59 条 replace 类旧稿候选中筛出真正 XR 相关且值得回填的条目。

筛选纪律：
  - 只收 replace 公告中确属 XR 核心议题（渲染/重建/化身/内容生成/空间交互）的旧稿；
  - 剔除纯 CV/CV4EO（农业、医学影像、UAV 监测）、纯机器人操作、LLM 推理类；
  - 已入 registry 的一律不收（in_registry 必须为 False）；
  - 数量不设目标，宁缺勿滥；本批 5 篇。
"""
import json

SRC = "data/old_replace_1202.json"
OUT = "data/backfill_pool_1202.json"

PICK = {
    "2606.27720": "化身与人体",      # Scene and Human in One World：前馈一次重建人与场景
    "2609.06017": "神经渲染",        # FujinSplat：RAW 域透过烟雾的新视角合成
    "2607.05376": "内容生成",        # MV-Forcing：4D-grounded 长多视角视频生成
    "2605.09620": "空间计算与UI",    # MiXR：采集重组真实几何做就地制造
    "2610.37098": "感知与认知",      # SplatScout：高斯场景中的查询驱动部件级指代分割
}

old = json.load(open(SRC, encoding="utf-8"))
pool = {}
for i, tr in PICK.items():
    if i not in old:
        raise SystemExit("候选缺失: %s" % i)
    r = dict(old[i])
    if r.get("in_registry"):
        raise SystemExit("已在库内，不应回填: %s" % i)
    r["track"] = tr
    r["announce"] = "replace"
    pool[i] = r

json.dump(pool, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("backfill pool", len(pool), "->", OUT)
for i, r in pool.items():
    print(" ", i, r["track"], r["cat"], r["title"][:60])
print("未选 replace 旧稿:", len(old) - len(pool))
