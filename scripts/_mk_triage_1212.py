# -*- coding: utf-8 -*-
"""由 triage_1211.py 派生 triage_1212.py（批次替换）。"""
src = open("scripts/triage_1211.py", encoding="utf-8").read()
pairs = [
    ("2026-12-11 甄别：对 12-10（周四）公告组 542 篇唯一（listing 667 槽位）",
     "2026-12-12 甄别：对 12-11（周五）公告组 485 篇唯一（listing 601 槽位）"),
    ("背景：12-10 运行已处理 12-09（周三）公告组（712 槽位 / 597 唯一 / 入馆 67，registry 1928）。",
     "背景：12-11 运行已处理 12-10（周四）公告组（667 槽位 / 542 唯一 / 入馆 60，registry 1988）。"),
    ("本次 listing 7/7 分类最新公告日 = 2026-12-10；12-11 组尚未释放（时刻未到，00:00 UTC = 08:00 北京）。",
     "本次 listing 7/7 分类最新公告日 = 2026-12-11；12-12 为周六 skipDays，无公告组。"),
    ("data/raw/2026-12-11_all.jsonl（RSS 7 分类 --no-filter 全量 828 条：",
     "data/raw/2026-12-12.jsonl（RSS 7 分类 --no-filter 全量 741 条："),
    ("new 373 / cross 169 / replace 286，published 全 2026-12-10）。",
     "new 351 / cross 134 / replace 256，published 全 2026-12-11）。"),
    ("覆盖率校验：listing 542 篇", "覆盖率校验：listing 485 篇"),
    ("本批改动（12-10 记忆要求）：COOCC 通道加**负向共现**——12-10 批 COOCC 命中 30 篇精确率仅 7/30",
     "本批改动（12-11 记忆要求）：NEG_LLM 移出 agentic / reasoning（12-11 批误挡 3 篇根因）；12-10 批 COOCC 精确率仅 7/30"),
    ('DAY = "2026-12-10"', 'DAY = "2026-12-11"'),
    ('RAW = "data/raw/2026-12-11_all.jsonl"', 'RAW = "data/raw/2026-12-12.jsonl"'),
    ('data/newday_1211.json', 'data/newday_1212.json'),
    ('"chain-of-thought", "agentic"]', '"chain-of-thought"]'),
]
for a, b in pairs:
    if a not in src:
        raise SystemExit("MISS: " + a[:60])
    src = src.replace(a, b)
src = src.replace("_1211.json", "_1212.json")
open("scripts/triage_1212.py", "w", encoding="utf-8").write(src)
print("written")
