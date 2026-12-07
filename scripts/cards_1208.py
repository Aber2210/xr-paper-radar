# -*- coding: utf-8 -*-
"""2026-12-08 批次：从 data/fulltext/<id>.txt 抽取「证据卡」，供 7 维评分。

每张卡：标题 / 长度 / 章节标题 / 摘要 / 带数字的结果句 / 结论与局限片段。
输出 data/cards_1208/<id>.txt，并打印一份合并清单到 stdout 便于分批阅读。
"""
import json
import os
import re

ids_pool = json.load(open("data/xr_pool_1208_keep.json", encoding="utf-8"))
ids_res = [f["id"] for f in json.load(open("data/residual_1208.json", encoding="utf-8"))["flagged"]]
ids = sorted(set(ids_pool) | set(ids_res))

os.makedirs("data/cards_1208", exist_ok=True)

HEAD_RE = re.compile(r"^(?:(?:[IVXLC]+|\d+(?:\.\d+)*|[A-Z])\.?\s+)?([A-Z][A-Za-z0-9\-,:&() ]{4,70})$")
NUM_RE = re.compile(r"\d")


def body(path):
    t = open(path, encoding="utf-8").read()
    parts = t.split("\n\n", 1)
    return parts[1] if len(parts) > 1 else t


def cards(pid):
    path = f"data/fulltext/{pid}.txt"
    if not os.path.exists(path):
        return None
    t = open(path, encoding="utf-8").read()
    lvl = re.search(r"# LEVEL: (\S+)", t)
    ev = re.search(r"# EVIDENCE: (\S+)", t)
    txt = body(path)
    lines = [l.strip() for l in txt.split("\n")]
    heads = [l for l in lines if l and len(l) < 72 and HEAD_RE.match(l)][:22]

    # 摘要：正文开头 Abstract 段
    abs_txt = ""
    m = re.search(r"Abstract[:\s]*(.{200,2200}?)(?:\n\s*\n|(?=\n(?:1|I)\s+Introduction))", txt, re.S)
    if m:
        abs_txt = re.sub(r"\s+", " ", m.group(1)).strip()

    # 结果句：含数字 + 指标词
    kw = re.compile(r"(BLEU|PSNR|SSIM|LPIPS|FID|Chamfer|CD|mIoU|IoU|ATE|RPE|success rate|成功率|"
                    r"speedup|faster|倍|latency|FPS|dB|accuracy|Acc|RMSE|MAE|reduc|improv|outperform|SOTA|"
                    r"state-of-the-art|baseline)", re.I)
    cand = []
    for s in re.split(r"(?<=[.!?])\s+", txt):
        s = re.sub(r"\s+", " ", s).strip()
        if 30 < len(s) < 320 and NUM_RE.search(s) and kw.search(s):
            cand.append(s)
    seen, res = set(), []
    for s in cand:
        k = s[:60]
        if k in seen:
            continue
        seen.add(k)
        res.append(s)
        if len(res) >= 10:
            break

    lim = ""
    for pat in (r"(?:Limitations?|limitation of our|Discussion and Limitation)[:\s]*(.{100,900})",
                r"(?:Conclusion|Conclusions)[:\s]*(.{100,900})"):
        m = re.search(pat, txt, re.S | re.I)
        if m:
            lim = re.sub(r"\s+", " ", m.group(1)).strip()
            break

    card = []
    card.append(f"### {pid}  [{lvl.group(1) if lvl else '?'}/{ev.group(1) if ev else '?'}]  {len(txt)} chars")
    card.append("章节: " + " | ".join(heads[:14]))
    if abs_txt:
        card.append("摘要: " + abs_txt[:1500])
    card.append("结果句:")
    for s in res:
        card.append("  - " + s)
    if lim:
        card.append("结论/局限: " + lim[:800])
    out = "\n".join(card)
    open(f"data/cards_1208/{pid}.txt", "w", encoding="utf-8").write(out)
    return out


ok, miss = 0, []
blob = []
for pid in ids:
    c = cards(pid)
    if c:
        ok += 1
        blob.append(c)
    else:
        miss.append(pid)
print(f"cards={ok}/{len(ids)} missing={miss}")
open("data/cards_1208/_all.txt", "w", encoding="utf-8").write("\n\n".join(blob))
print("total chars", sum(len(b) for b in blob))
