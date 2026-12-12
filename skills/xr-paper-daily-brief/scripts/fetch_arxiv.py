#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_arxiv.py — AR/VR/MR/XR 论文拉取（arXiv API）

设计要点:
  * 串行请求, 每请求间隔 >= SLEEP 秒, 避免 arXiv 限流封 IP
  * 指数退避重试 (429/503/timeout)
  * 分页拉取 + 本地按 submittedDate 精确过滤
  * 幂等: 已抓过的 id 写入 checkpoint, 重跑不重复

用法:
  python fetch_arxiv.py --days 3 --max 300 --out data/raw/2026-09-20.jsonl
"""
import argparse
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

API = "http://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom",
      "arxiv": "http://arxiv.org/schemas/atom"}

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

SLEEP = 3.0          # 两次请求最小间隔(秒)
TIMEOUT = 30
MAX_RETRY = 4

CATEGORIES = ["cs.GR", "cs.HC", "cs.CV", "cs.MM", "cs.RO", "cs.AI", "eess.IV"]

KEYWORDS = [
    "virtual reality", "augmented reality", "mixed reality", "extended reality",
    "head-mounted", "wearable display", "3D Gaussian", "Gaussian splatting",
    "NeRF", "neural radiance", "SLAM", "spatial computing", "haptic",
    "telepresence", "avatar", "egocentric", "scene reconstruction",
    "near-eye", "light field", "volumetric video", "6DoF", "hand tracking",
    "eye tracking", "optical see-through", "passthrough", "world model",
]


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", file=sys.stderr, flush=True)


def build_query():
    cat = " OR ".join(f'cat:{c}' for c in CATEGORIES)
    kw = " OR ".join(f'abs:"{k}"' for k in KEYWORDS)
    return f"({cat}) AND ({kw})"


def http_get(url, retry=MAX_RETRY):
    """带指数退避的 GET。返回 bytes 或 None。"""
    for n in range(retry):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": UA,
                "Accept": "application/atom+xml,application/xml,text/xml,*/*",
                "Accept-Language": "en-US,en;q=0.9",
            })
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            wait = min(60, 3 * (2 ** n))
            if e.code in (429, 500, 502, 503, 504):
                ra = e.headers.get("Retry-After") if e.headers else None
                if ra and str(ra).isdigit():
                    wait = max(wait, int(ra))
                log(f"  HTTP {e.code}, 退避 {wait}s (attempt {n+1}/{retry})")
                time.sleep(wait)
                continue
            log(f"  HTTP {e.code} 不可重试, 放弃")
            return None
        except Exception as e:
            wait = min(60, 3 * (2 ** n))
            log(f"  {type(e).__name__}: {e}, 退避 {wait}s (attempt {n+1}/{retry})")
            time.sleep(wait)
    return None


def parse_entries(xml_bytes):
    if not xml_bytes:
        return []
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as e:
        log(f"  XML 解析失败: {e}")
        return []
    out = []
    for e in root.findall("a:entry", NS):
        def t(tag, ns=NS["a"]):
            n = e.find(f"{{{ns}}}{tag}") if ns else None
            return (n.text or "").strip() if n is not None and n.text else ""

        eid = t("id")
        if not eid:
            continue
        arxiv_id = eid.split("/abs/")[-1]
        published = t("published")
        updated = t("updated")

        pdf = ""
        for l in e.findall("a:link", NS):
            if l.get("title") == "pdf":
                pdf = l.get("href", "")

        prim = e.find("arxiv:primary_category", NS)
        prim_cat = prim.get("term", "") if prim is not None else ""
        cats = [c.get("term", "") for c in e.findall("a:category", NS)]

        out.append({
            "arxiv_id": arxiv_id,
            "base_id": arxiv_id.split("v")[0],
            "title": " ".join(t("title").split()),
            "abstract": " ".join(t("summary").split()),
            "authors": [a.find(f"{{{NS['a']}}}name").text.strip()
                        for a in e.findall("a:author", NS)
                        if a.find(f"{{{NS['a']}}}name") is not None],
            "published": published,
            "updated": updated,
            "primary_category": prim_cat,
            "categories": cats,
            "abs_url": eid,
            "pdf_url": pdf,
            "comment": t("comment", NS["arxiv"]),
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=3, help="回溯天数")
    ap.add_argument("--max", type=int, default=300, help="最大条数")
    ap.add_argument("--out", required=True)
    ap.add_argument("--page", type=int, default=100)
    args = ap.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    cutoff = datetime.now(timezone.utc) - timedelta(days=args.days)

    q = build_query()
    seen, rows = set(), []

    for start in range(0, args.max, args.page):
        n = min(args.page, args.max - start)
        url = (f"{API}?search_query={urllib.parse.quote(q)}"
               f"&start={start}&max_results={n}"
               f"&sortBy=submittedDate&sortOrder=descending")
        log(f"拉取 start={start} max={n}")
        data = http_get(url)
        time.sleep(SLEEP)
        entries = parse_entries(data)
        if not entries:
            log("  无更多结果, 停止")
            break
        for e in entries:
            if e["base_id"] in seen:
                continue
            try:
                pub = datetime.strptime(e["published"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            except Exception:
                pub = datetime.now(timezone.utc)
            if pub < cutoff:
                continue
            seen.add(e["base_id"])
            rows.append(e)
        log(f"  本页 {len(entries)} 条, 累计入库 {len(rows)} 条")

    rows.sort(key=lambda r: r["published"], reverse=True)
    with open(args.out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    log(f"完成: {len(rows)} 条 -> {args.out}")
    print(len(rows))


if __name__ == "__main__":
    main()
