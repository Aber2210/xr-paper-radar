# -*- coding: utf-8 -*-
"""classify_rejected_1202.py — 给 134 篇被剔除的候选稿补上归因（供 run_log / 报告引用）。

规则按「先特后泛」排序，每条命中即停：
  医学 → 遥感/航空 → 自驾/道路 → LiDAR/惯导定位 → 机器人操作/人形 → LLM/VLM 空间推理
  → 2D 视觉与文档 → 通信/光学/计算摄影 → 其他非沉浸式 3D。
输出 data/rejected_1202_labeled.json = {id: {"title": ..., "reason": ...}}，并打印各桶条数。
"""
import collections
import json
import re

RULES = [
    ("医学/生物医学", r"medical|clinical|surg|endoscop|patholog|radiograph|echocardio|\bmri\b|ultrasound|dental|cell tracking|biolog|transcriptom|gait|potato|eye disease|ecg"),
    ("遥感/航空/农业", r"remote sens|satellite|earth observation|aerial|\buav\b|agricult|ocean|maritime|hydrolog|geolog|hazard|asteroid|crop"),
    ("自驾/道路场景", r"driv|autonomous vehicle|urban scene|traffic|parking|\bbev\b|\bhd map|road"),
    ("机器人/人形/操作", r"robot|manipulat|dexter|humanoid|\bvla\b|embodied|grasp|locomotion|legged|prosthe|teleoper|policy learning|in-hand|peg insertion|exoskeleton|propriocept|sensorimotor"),
    ("LiDAR/惯导定位", r"lidar|inertial odometry|livo|loam|\bimu\b|gnss|bundle adjustment|mapping via"),
    ("LLM/VLM 空间推理", r"\bllm|language model|\bvlm\b|mllm|reasoning|agent|retriev|\brag\b|instruction|prompt|tokeniz|commonsense|world model of language|reranking|transcription"),
    ("2D 视觉/视频/文档", r"detect|track|video understanding|image gener|diffusion|denois|super-resolution|low-light|deblur|anomal|counting|watermark|sketch|handwrit|table structure|font|portrait|amodal|text-to-image"),
    ("通信/光学/计算摄影", r"optical|photonic|laser|radar|antenna|\b6g\b|communication|spice|circuit|spectral|profilometr|defocus|hyperspectral|camera calibration"),
]


def label(title):
    s = title.lower()
    for name, pat in RULES:
        if re.search(pat, s):
            return name
    return "其他非沉浸式 3D/工程"


src = json.load(open("data/rejected_1202.json", encoding="utf-8"))
out = {i: {"title": t, "reason": label(t)} for i, t in src.items()}
json.dump(out, open("data/rejected_1202_labeled.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

c = collections.Counter(v["reason"] for v in out.values())
print("剔除合计", len(out))
for k, v in c.most_common():
    print("  %-22s %3d" % (k, v))
print("saved data/rejected_1202_labeled.json")
