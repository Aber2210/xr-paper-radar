#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_fulltext.py — 论文全文抓取（严格串行 + 6 级降级链路）

降级链:
  L0  arXiv HTML      https://arxiv.org/html/<id>v<n>
  L1  ar5iv           https://ar5iv.labs.arxiv.org/abs/<id>
  L2  arXiv PDF       提取文本 (pypdf -> pdfminer -> pdftotext)
  L3  OpenReview      api.openreview.net
  L4  Semantic Scholar openAccessPdf / tldr
  L5  摘要降级         标记 ABSTRACT_ONLY, 绝不伪造

硬规则:
  * 完全串行, 请求间隔 >= SLEEP 秒 —— 禁止并发, 否则 arXiv 会封 IP
  * 每级失败即降级, 不阻塞整体流程
  * 结果写入 _manifest.json, 记录 level / evidence / chars

用法:
  python fetch_fulltext.py --ids 2609.00001,2609.00002 --out data/fulltext/ --abstracts data/raw/x.jsonl
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
SLEEP = 3.0
TIMEOUT = 40
MAX_RETRY = 3

MIN_FULL = 4000      # 判定 FULL 的最小字符数
MIN_PARTIAL = 800    # 低于此视为抓取失败


def log(m):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {m}", file=sys.stderr, flush=True)


def get(url, accept="text/html,application/xhtml+xml,*/*", retry=MAX_RETRY):
    for n in range(retry):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": UA, "Accept": accept,
                "Accept-Language": "en-US,en;q=0.9",
            })
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and n < retry - 1:
                w = min(60, 3 * (2 ** n))
                log(f"    HTTP {e.code} -> 退避 {w}s")
                time.sleep(w)
                continue
            return None
        except Exception as e:
            if n < retry - 1:
                w = min(60, 3 * (2 ** n))
                log(f"    {type(e).__name__} -> 退避 {w}s")
                time.sleep(w)
                continue
            return None
    return None


# ---------- HTML -> 纯文本 ----------
def html_to_text(h: bytes) -> str:
    try:
        s = h.decode("utf-8", errors="ignore")
    except Exception:
        return ""
    s = re.sub(r"(?is)<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", s)
    s = re.sub(r"(?is)<!--.*?-->", " ", s)
    # 保留段落/标题结构
    s = re.sub(r"(?i)</(p|div|h[1-6]|li|tr|section)>", "\n\n", s)
    s = re.sub(r"(?i)<br\s*/?>", "\n", s)
    s = re.sub(r"(?i)</t[dh]>", " | ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    for a, b in [("&nbsp;", " "), ("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"),
                 ("&quot;", '"'), ("&#39;", "'"), ("&mdash;", "—"), ("&ndash;", "–")]:
        s = s.replace(a, b)
    s = re.sub(r"[ \t\xa0]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


# ---------- PDF -> 文本 ----------
def pdf_to_text(b: bytes) -> str:
    tmp = os.path.join(os.environ.get("TEMP", "."), "_xr_ft.pdf")
    try:
        with open(tmp, "wb") as f:
            f.write(b)
    except Exception:
        return ""

    # 方案1: pypdf
    try:
        import pypdf
        r = pypdf.PdfReader(tmp)
        txt = "\n\n".join((p.extract_text() or "") for p in r.pages[:40])
        if len(txt) > MIN_PARTIAL:
            return txt
    except Exception:
        pass

    # 方案2: pdfminer.six (调小 line_margin 应对分栏)
    try:
        from pdfminer.high_level import extract_text
        from pdfminer.layout import LAParams
        txt = extract_text(tmp, maxpages=40, laparams=LAParams(line_margin=0.5, char_margin=2.0))
        if len(txt) > MIN_PARTIAL:
            return txt
    except Exception:
        pass

    # 方案3: 外部 pdftotext
    try:
        import subprocess
        out = subprocess.run(["pdftotext", "-layout", tmp, "-"],
                             capture_output=True, timeout=90)
        if out.returncode == 0:
            return out.stdout.decode("utf-8", errors="ignore")
    except Exception:
        pass
    return ""


# ---------- 各级抓取 ----------
def L0_arxiv_html(bid, ver):
    for v in ([ver] if ver else []) + [None]:
        url = f"https://arxiv.org/html/{bid}v{v}" if v else f"https://arxiv.org/html/{bid}"
        b = get(url)
        time.sleep(SLEEP)
        if b:
            t = html_to_text(b)
            if len(t) > MIN_PARTIAL:
                return t, url
    return "", ""


def L1_ar5iv(bid):
    b = get(f"https://ar5iv.labs.arxiv.org/abs/{bid}")
    time.sleep(SLEEP)
    if b:
        t = html_to_text(b)
        if len(t) > MIN_PARTIAL:
            return t, f"https://ar5iv.labs.arxiv.org/abs/{bid}"
    return "", ""


def L2_pdf(bid, pdf_url):
    url = pdf_url or f"https://arxiv.org/pdf/{bid}"
    b = get(url, accept="application/pdf,*/*")
    time.sleep(SLEEP)
    if b and b[:4] == b"%PDF":
        t = pdf_to_text(b)
        if len(t) > MIN_PARTIAL:
            return t, url
    return "", ""


def L3_openreview(bid):
    try:
        b = get(f"https://api.openreview.net/notes/search?query={bid}&limit=1",
                accept="application/json")
        time.sleep(SLEEP)
        if not b:
            return "", ""
        d = json.loads(b.decode("utf-8", "ignore"))
        notes = d.get("notes", [])
        if not notes:
            return "", ""
        n = notes[0]
        parts = [n.get("content", {}).get("title", "")]
        for k in ("abstract", "TLDR", "summary"):
            v = n.get("content", {}).get(k)
            if v:
                parts.append(str(v))
        t = "\n\n".join(p for p in parts if p)
        return (t, "openreview") if len(t) > 200 else ("", "")
    except Exception:
        return "", ""


def L4_s2(bid):
    url = (f"https://api.semanticscholar.org/graph/v1/paper/arXiv:{bid}"
           f"?fields=title,abstract,tldr,openAccessPdf,externalIds")
    b = get(url, accept="application/json")
    time.sleep(SLEEP)
    if not b:
        return "", ""
    try:
        d = json.loads(b.decode("utf-8", "ignore"))
        parts = [d.get("title", ""), d.get("abstract", "")]
        if d.get("tldr"):
            parts.append(d["tldr"].get("text", ""))
        pdf = (d.get("openAccessPdf") or {}).get("url")
        if pdf:
            pb = get(pdf, accept="application/pdf,*/*")
            time.sleep(SLEEP)
            if pb and pb[:4] == b"%PDF":
                parts.append(pdf_to_text(pb))
        t = "\n\n".join(p for p in parts if p)
        return (t, pdf or "s2") if len(t) > MIN_PARTIAL else ("", "")
    except Exception:
        return "", ""


def evidence_of(txt: str) -> str:
    n = len(txt)
    if n >= MIN_FULL:
        low = txt.lower()
        # 有方法+结果段才算完整正文
        if ("method" in low or "approach" in low) and \
           ("result" in low or "experiment" in low or "evaluation" in low):
            return "FULL"
        return "PARTIAL"
    if n >= MIN_PARTIAL:
        return "PARTIAL"
    return "ABSTRACT_ONLY"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True, help="逗号分隔的 arXiv base id")
    ap.add_argument("--out", required=True)
    ap.add_argument("--abstracts", default="", help="raw jsonl, 提供 pdf_url/摘要")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    meta = {}
    if args.abstracts and os.path.exists(args.abstracts):
        for line in open(args.abstracts, encoding="utf-8"):
            try:
                d = json.loads(line)
                meta[d["base_id"]] = d
            except Exception:
                pass

    manifest = {}
    for bid in [x.strip() for x in args.ids.split(",") if x.strip()]:
        log(f"=== {bid} ===")
        m = meta.get(bid, {})
        aid = m.get("arxiv_id", "") or ""
        ver = aid.split("v")[1] if "v" in aid else None
        txt, src, lvl = "", "", "L5"

        for name, fn in [
            ("L0", lambda: L0_arxiv_html(bid, ver)),
            ("L1", lambda: L1_ar5iv(bid)),
            ("L2", lambda: L2_pdf(bid, m.get("pdf_url"))),
            ("L3", lambda: L3_openreview(bid)),
            ("L4", lambda: L4_s2(bid)),
        ]:
            try:
                t, s = fn()
            except Exception as e:
                log(f"  {name} 异常: {type(e).__name__}")
                t, s = "", ""
            if len(t) > MIN_PARTIAL:
                txt, src, lvl = t, s, name
                log(f"  {name} 成功: {len(t)} 字符")
                break
            log(f"  {name} 未达标({len(t)})")

        if not txt:
            txt = (m.get("abstract") or "")
            src = "abstract-fallback"
            lvl = "L5"
            log("  L5 摘要降级")

        ev = "ABSTRACT_ONLY" if lvl == "L5" else evidence_of(txt)
        with open(os.path.join(args.out, f"{bid}.txt"), "w", encoding="utf-8") as f:
            f.write(f"# SOURCE: {src}\n# LEVEL: {lvl}\n# EVIDENCE: {ev}\n\n{txt}")
        manifest[bid] = {"level": lvl, "source": src, "evidence": ev,
                         "chars": len(txt), "title": m.get("title", "")}
        log(f"  -> {lvl} / {ev} / {len(txt)} chars")

    with open(os.path.join(args.out, "_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    log("全部完成")


if __name__ == "__main__":
    main()
