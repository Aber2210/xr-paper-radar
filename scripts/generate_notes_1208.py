# -*- coding: utf-8 -*-
"""2026-12-08 原子笔记生成：A/B 级 55 篇各一份（C 级 3 篇仅入馆不解读，符合 skill §9 硬约束 2/6）。"""
import importlib.util
import json
import os
import re
import sys

sys.path.insert(0, "scripts")


def load(mod):
    spec = importlib.util.spec_from_file_location(mod, f"scripts/{mod}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.T


T = {}
for m in ("notes_1208_top10", "notes_1208_a", "notes_1208_b"):
    T.update(load(m))
print("note content", len(T))

rows = json.load(open("data/scored_1208.json", encoding="utf-8"))
gates = json.load(open("data/gates_1208.json", encoding="utf-8"))
os.makedirs("papers/notes", exist_ok=True)


def slug(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", s)
    return s.strip("-")[:64]


def slug_zh(zh):
    # 中文标题取主标题前的英文缩写段做 slug，无英文则用 id
    m = re.match(r"([A-Za-z0-9\-\+\.\s]{2,30})[：:]", zh)
    if m:
        return slug(m.group(1))
    return ""


made, skipped_c = [], []
for r in rows:
    pid, g = r["id"], r["grade"]
    if g == "C":
        skipped_c.append(pid)
        continue
    c = T.get(pid)
    if not c:
        raise SystemExit("缺笔记内容: " + pid)
    s = slug_zh(r["title_zh"]) or slug(r["title"])[:40]
    fn = f"papers/notes/{pid}__{s or pid}.md"
    code = c.get("code") or "未提供"
    nums = "\n".join(f"- {x}" for x in c["numbers"])
    if r["recall"] == "RESIDUAL_ADOPT":
        recall_note = "RESIDUAL_ADOPT（残差复核采纳，非关键词命中）"
    else:
        recall_note = r["recall"]
    body = f"""---
id: arXiv:{pid}
title: {json.dumps(r['title'], ensure_ascii=False)}
title_zh: {r['title_zh']}
track: {r['track']}
venue: arXiv preprint ({r['published'] or r['announce_day']}, {r['cat'] or 'cs.CV'})
date: 2026-12-08
value: {r['value']:.2f}
grade: {g}
evidence: {r['evidence']}
status: CURRENT
superseded_by: []
scores: {{IMP:{r['scores']['IMP']}, NOV:{r['scores']['NOV']}, TEC:{r['scores']['TEC']}, EXP:{r['scores']['EXP']}, PER:{r['scores']['PER']}, TRL:{r['scores']['TRL']}, REP:{r['scores']['REP']}}}
fetch_level: {r['level']}
batch: 2026-12-08
announce_type: {r['announce']}
in_top10: {str(bool(r['in_top10'])).lower()}
published: {r['published']}
recall: {recall_note}
tags: [{r['track']}]
---

# {r['title_zh']}

## 一句话结论
{r['gist']}

## 要解决的问题
{c['problem']}

## 方法详解
{c['method']}

## 实验与结果
{nums}

## 创新点与贡献
- {c['novelty']}

## 局限与风险
- {c['limits']}

## 与文献库的关系
- 本批新增（batch `2026-12-08`，公告日 `2026-12-07`，公告类型 `{r['announce']}`，召回通道 `{recall_note}`），赛道「{r['track']}」。
- 公告日 2026-12-07（周一）≠ 拉取日 2026-12-08；12-05/12-06 为周末 skipDays 无公告组，本批为 12-07 单日公告组（561 槽位 / 470 篇唯一）。
- 本批 OUTDATED / SUPERSEDED 判定为 0，未发现直接取代关系。

## 可复现性（代码/数据/硬件）
- 代码/数据：{code}
- 全文证据：{r['evidence']}（{r['level']}，{r['chars']:,} 字符）

## 行动建议
- {'精读级：优先读方法章节与实验表，注意其与库内同赛道工作（近 30 天）的差异点。' if g == 'A' else '浏览级：关注问题设定与结论，方法细节按需回看。'}
- {'该篇入选当日 Top10，报告第三章有对应深度解读。' if r['in_top10'] else '未入 Top10，报告中以 7 维表形式给出。'}
"""
    open(fn, "w", encoding="utf-8").write(body)
    made.append(fn)

print("notes written", len(made), "C-level skipped", len(skipped_c), skipped_c)
n = len([f for f in os.listdir("papers/notes") if f.endswith(".md")])
print("notes on disk", n)
