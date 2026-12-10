# -*- coding: utf-8 -*-
"""主会话复核修正（第二轮）：3 篇 COOCC 捞回条目在首轮摘录中 [abstract] 为空（记录源自
coocc_dropped，无 abstract 字段），子代理按「证据不足」保守给分。本脚本：
1) 从 RSS 回填 abstract 到 cand_1211.json；
2) 对 2612.14580 / 2612.15307 按全文实测证据上调 EXP/PER（并记录依据）；
3) 2612.15486 复核后维持（512² 算力持平，收益为细节保真，EXP3/PER3 合理）。
"""
import io, json, os, re

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

rss = {}
for l in io.open("data/raw/2026-12-11_all.jsonl", encoding="utf-8"):
    if l.strip():
        d = json.loads(l)
        rss[d["base_id"]] = d

cand = json.load(io.open("data/cand_1211.json", encoding="utf-8"))
fixed = []
for p in ("2612.14580", "2612.15486", "2612.15307"):
    a = re.sub(r"^arXiv:\S+\s+Announce Type:\s*\w+\s+Abstract:\s*", "", rss[p]["abstract"]).strip()
    cand[p]["abstract"] = a
    fixed.append((p, len(a)))
io.open("data/cand_1211.json", "w", encoding="utf-8").write(
    json.dumps(cand, ensure_ascii=False, indent=1))
print("abstract 回填:", fixed)

S = json.load(io.open("data/scores_1211.json", encoding="utf-8"))

S["2612.14580"] = {
    "zh": "AtlasFunGraph：语义图谱引导的功能性 3D 场景图构建",
    "track": "感知与认知",
    "gist": "以语义图谱引导层级部件检测与局部-远程功能关系推理，在 SceneFun3D/FunGraph3D/FunThor 上功能三元组 R@5 分别领先最佳基线 11.3 / 17.8 / 34.8 个百分点，代码开源",
    "scores": {"IMP": 3, "NOV": 4, "TEC": 4, "EXP": 4, "PER": 4, "TRL": 3, "REP": 4},
    "why": ("IMP=3：功能性 3D 场景图服务室内场景理解与交互（AR/具身），属重要但已有 SceneFun3D 等基线在做的方向。"
            "NOV=4：以「语义图谱」渐进更新部件类别/归属/功能关系模板，并用局部到远程推理补足细粒度部件，属显著的新表述。"
            "TEC=4：方法分部件检测与关系推理两段，含消融（IV-C）与定性评测（IV-B3）。"
            "EXP=4：三个数据集（SceneFun3D / FunGraph3D / FunThor）+ 下游功能问答验证。"
            "PER=4：功能三元组 R@5 领先 11.3/17.8/34.8 个百分点、部件节点 R@3 领先 17.5/13.0/22.0，增益大但绝对基线值未在摘录中给出。"
            "TRL=3：作者给出 GitHub 代码链接（simpletj/AtlasFunGraph），可复现原型。"
            "REP=4：有代码链接 + 三数据集评测。"
            "复核说明：首轮因 [abstract] 为空被判「证据不足」，主会话按全文数值上调 EXP/PER/TEC/REP。"),
}

S["2612.15307"] = {
    "zh": "WorldScape 3.0：现实接地的智能体世界模型与开放式交互",
    "track": "世界模型与仿真",
    "gist": "以可执行、可版本化的白盒 Scene IR 分离「状态-物理」与「外观」，支持单图/单目视频/语言建世界、在线结构化雕刻与多智能体实时交互，流式渲染 >30 FPS",
    "scores": {"IMP": 4, "NOV": 4, "TEC": 4, "EXP": 3, "PER": 3, "TRL": 3, "REP": 2},
    "why": ("IMP=4：可编辑、可交互、照片级实时的开放式世界模型是空间计算/具身的核心瓶颈。"
            "NOV=4：白盒 Scene IR + UE 自动采集 + few-step 因果流式蒸馏 + 多智能体「单一权威仿真/多视角并行渲染」，架构级新表述。"
            "TEC=4：采集-重建-配对导出-推理-多智能体全链路均有小节与附录校验（含 ProxyStudio 核验）。"
            "EXP=3：系统级定量（>30 FPS 流式、Table 3 重建完成率 75.1%/24.9%）与特性对比表，但缺与基线的方法级指标对比。"
            "PER=3：实时性指标明确（>30 FPS），但无渲染质量/交互成功率的基线数值，按保守值。"
            "TRL=3：已成体系的采集-重建-合成管线与工程组件，未见开源或产品声明。"
            "REP=2：无代码/数据发布说明。"
            "复核说明：首轮 [abstract] 缺失导致 EXP/PER 记 2，主会话按全文（>30 FPS、Table 3）上调至 3。"),
}

io.open("data/scores_1211.json", "w", encoding="utf-8").write(
    json.dumps(S, ensure_ascii=False, indent=1))
print("patched 2 papers; total", len(S))
