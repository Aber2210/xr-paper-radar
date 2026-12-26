# -*- coding: utf-8 -*-
"""parse.py —— 7 维表与原子笔记的解析（B1：从 build_frontend.py 逐字抽出）。

抽出的两个目的，缺一不可：
  1. 可测试：原先定义在 526 行、无 main() 的 build_frontend 顶层，
     `import build_frontend` 会连带读 1,598 篇笔记并重写 10MB 产物，无法单测；
  2. 可复用：后续批次需要读同一份表/笔记时，不应再复制第 N 份实现。

行为约束：结果必须与抽取前逐字段一致。验收方式：重建产物后与 HEAD 版本比对 DATA
（除 meta.generated），要求完全相同。

与原文的唯一差异（两处，均为显式化）：
  * parse_note(path) -> parse_note(path, paper_index, url_of)
    （原实现依赖模块级 paper_index 与 rel 的隐式全局）
"""
import os
import re

from lib.config import DIMS, NONXR
from lib.paths import ROOT, read_text


def split_label(label):
    """把批次 label 拆成 (日期, 一句结论, 运行说明)。

    label 形态：'2026-12-15 · 12-14 周一合并公告批次（39 篇 · 0 S，门① …）'
      → ('2026-12-15', '12-14 周一合并公告批次', '39 篇 · 0 S，门① …')
    早期批次 label 可能只有日期（'2026-09-21'）或没有括注 → 结论回退为空串，说明回退为空串。
    """
    lab = (label or "").strip()
    m = re.match(r"^(\d{4}-\d{2}-\d{2})\s*·\s*(.*)$", lab, re.S)
    if not m and re.match(r"^\d{4}-\d{2}-\d{2}$", lab):
        return lab, "", ""          # 只有日期的早期批次：无结论、无说明
    date = m.group(1) if m else ""
    rest = m.group(2).strip() if m else lab
    k = rest.find("（")
    if k < 0:
        return date, rest, ""
    head = rest[:k].strip()
    detail = rest[k + 1:]
    if detail.endswith("）"):
        detail = detail[:-1]
    return date, head, detail.strip()


def base_id(full_id):
    """arXiv id 归一：去 arXiv: 前缀与 vN 后缀。全库唯一实现。"""
    return full_id.split(":")[-1].split("v")[0]


def _cols_of(lines):
    """在表体行中定位表头行并返回列名列表，无表头返回 None。"""
    hi = next((i for i, l in enumerate(lines) if l.startswith("|") and "IMP" in l), None)
    if hi is None:
        return None, None
    return hi, [c.strip() for c in lines[hi].strip().strip("|").split("|")]


def _parse_rows(body, hi, cols, paper_index):
    """按列名映射解析数据行。"""
    def find(*names):
        for i, c in enumerate(cols):
            if any(n in c for n in names):
                return i
        return None
    ci = find("arXiv")
    ct = find("标题", "题名", "论文")
    ctr = cols.index("赛道") if "赛道" in cols else None
    cdim = {d: cols.index(d) for d in DIMS if d in cols}
    ctot = find("总分", "加权", "Value")
    cg = find("等级", "档")
    cout = cols.index("落后") if "落后" in cols else None
    cnew = find("新入馆", "新")
    cev = find("证据", "证")
    rows = []
    for ln in body[hi + 1:]:
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < len(cols):
            continue
        if all(re.match(r"^:?-+:?$", c) for c in cells if c):
            continue
        m = re.search(r"(\d{4}\.\d{4,5})", cells[ci]) if ci is not None else None
        if not m:
            continue
        pid = m.group(1)
        title = cells[ct] if ct is not None else ""
        top10_mark = "Top10" in title or "TOP10" in title
        title = re.sub(r"[⭐★\s]*Top10\s*", "", title).strip()
        scores = {}
        for d, i in cdim.items():
            try:
                scores[d] = float(cells[i])
            except (ValueError, IndexError):
                scores[d] = 0
        val = None
        if ctot is not None:
            mm = re.search(r"\d+(?:\.\d+)?", cells[ctot])
            if mm:
                val = float(mm.group(0))
        if val is None:
            val = round(sum(scores[d] * WEIGHTS[d] for d in DIMS), 3)
        grade = ""
        if cg is not None:
            gm = re.search(r"[SABC]", cells[cg])
            grade = gm.group(0) if gm else ""
        outdated = False
        if cout is not None:
            ov = cells[cout].strip()
            outdated = bool(ov) and ov not in ("—", "-", "–", "")
        newmark = cells[cnew] if cnew is not None else ""
        evmark = cells[cev] if cev is not None else ""
        rows.append({"rank": len(rows) + 1, "id": pid, "title_zh": title,
                     "track": cells[ctr] if ctr is not None else "",
                     "scores": {d: (int(scores[d]) if scores[d] == int(scores[d]) else scores[d]) for d in DIMS},
                     "value": val, "grade": grade, "outdated": outdated,
                     "top10Mark": top10_mark, "newMark": newmark, "evMark": evmark})
    return rows


def parse_daily_table(path, paper_index):
    """解析每日 7 维对比表：按 ## 分节，区分 Top10/其余XR/非XR/全量(带✅新标记)/前沿参考。

    返回 (window, xr_rows, ref_rows)。xr_rows 为当日新入选 XR 论文（已按 registry 剔除非 XR）。
    """
    txt = read_text(path)
    lines = txt.split("\n")
    window = ""
    m = re.search(r"^>[ \t]*(?:拉取窗口|数据窗口|时间窗口|拉取日)[：:](.+)$", txt, re.M)
    if m:
        window = m.group(1).strip().replace("**", "")
    if not window:
        m = re.search(r"^>[ \t]*(?:⚠️\s*)?(?:说明|注)[：:](.+)$", txt, re.M)
        if m:
            window = m.group(1).strip().replace("**", "")
    is_ref = ("非当日新拉取" in txt) or ("最新前沿参考" in txt)
    # 分节
    secs, cur_head, cur = [], "", []
    for ln in lines:
        if ln.startswith("## "):
            if cur:
                secs.append((cur_head, cur))
            cur_head, cur = ln[3:].strip(), []
        else:
            cur.append(ln)
    if cur:
        secs.append((cur_head, cur))
    xr, refs, seen = [], [], set()
    for head, body in secs:
        h = head or ""
        is_nonxr = ("非 XR" in h) or ("非XR" in h)
        is_full = ("全量" in h) or ("命中" in h)
        hi, cols = _cols_of(body)
        if hi is None:
            continue
        rows = _parse_rows(body, hi, cols, paper_index)
        for r in rows:
            if r["id"] in seen:
                continue
            if is_nonxr:
                continue
            if is_full and any("新" == c or "新入馆" in c for c in cols) and "✅" not in r["newMark"]:
                continue  # 全量参考节中仅收 ✅ 新入馆行
            seen.add(r["id"])
            if is_ref:
                refs.append(r)
            else:
                xr.append(r)
    # registry 剔除非 XR 归属
    xr = [r for r in xr if (paper_index.get(r["id"]) or {}).get("track") != NONXR]
    refs = [r for r in refs if (paper_index.get(r["id"]) or {}).get("track") != NONXR]
    for lst in (xr, refs):
        for i, r in enumerate(lst):
            r["rank"] = i + 1
    return window, xr, refs


def parse_note(path, paper_index, url_of):
    txt = read_text(path)
    m = re.match(r"---\n(.*?)\n---\n?", txt, re.S)
    fm_text, body = (m.group(1), txt[m.end():]) if m else ("", txt)
    fm = {}
    for ln in fm_text.split("\n"):
        mm = re.match(r"^([\w]+):\s*(.*)$", ln)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip().strip('"')
    tags = []
    tm = re.search(r"tags:\s*\[([^\]]*)\]", fm_text)
    if tm:
        tags = [t.strip() for t in tm.group(1).split(",") if t.strip()]
    sections = []
    for mm in re.finditer(r"^##[ \t]+(.+?)\n(.*?)(?=^##[ \t]+|\Z)", body, re.M | re.S):
        sections.append({"h": mm.group(1).strip(), "body": mm.group(2).strip()})
    nid = base_id(fm.get("id", "")) or os.path.basename(path).split("__")[0]
    p = paper_index.get(nid, {})
    return {
        "file": url_of(os.path.join(ROOT, "papers/notes", os.path.basename(path))),
        "id": nid,
        "title": fm.get("title") or p.get("title", ""),
        "title_zh": fm.get("title_zh") or p.get("title_zh", ""),
        "track": fm.get("l1") or p.get("track", "—"),
        "trackLegacy": fm.get("track") or p.get("trackLegacy", ""),
        "l2": fm.get("l2") or p.get("l2", ""),
        "l2Conf": fm.get("l2_conf") or p.get("l2Conf", ""),
        "date": fm.get("date") or p.get("date", ""),
        "batch": p.get("batch", ""),
        "grade": fm.get("grade") or p.get("grade", "C"),
        "value": float(fm["value"]) if fm.get("value") else p.get("value"),
        "evidence": fm.get("evidence") or p.get("evidence", "ABSTRACT_ONLY"),
        "tags": tags,
        "flags": p.get("flags", []),
        "sections": sections,
    }
