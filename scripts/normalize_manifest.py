# -*- coding: utf-8 -*-
"""normalize_manifest.py —— 统一 data/fulltext/_manifest.json 的字段口径并补全残缺条目

背景（STATUS O-15 / 12-13 复盘）：
  1. `backfill_manifest.py` 的头部映射把 .txt 的 `# URL:` 写进了 manifest 的 `source` 字段，
     而 `fetch_fulltext.py` 写的是 `url`。同一份清单里出现两套字段名，下游
     `write_reports_*.py` 用 `MAN[id].get('url', '—')`，对回填条目会静默输出 `—`。
  2. 12-05 那次运行用了仓库外的脚本变体，写出的条目只有 level/evidence/chars/source/title
     （无 fetched）；另有 78 条更早的条目只有 level/evidence/title（无 chars、无 URL）。
     `backfill_manifest.py` 按「已存在条目不覆盖」跳过了它们，残缺一直留到现在。

规则（只增不删，绝不丢弃既有字段）：
  * url      ：保留既有 `url`；否则把 `source` 改名为 `url`；否则从 .txt 头
               `# URL:` / `# SOURCE:` 读取。
  * chars    ：保留既有值；否则按 .txt 正文长度推算（已验证：1,677 条既有 chars 的条目
               与该算法 100% 吻合，0 条不等）。
  * fetched  ：保留既有值；否则用文件 mtime，并在条目上加 `fetched_src: "mtime"`
               以区别于抓取时写入的精确时间。mtime 可信度已核对：12-05 的 74 条落在
               02:38:10–02:40:11，与 fulltext_1205.log / fulltext_1205b.log 吻合。
  * 派生文件 ：`.joined` / `_top10_condensed` / `_top10_wrapped` 等非 arXiv id 不入清单。

用法：
    python scripts/normalize_manifest.py            # 预演，只报告
    python scripts/normalize_manifest.py --write    # 落盘（先自动备份）
"""
import argparse
import datetime
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)

MANI = os.path.join("data", "fulltext", "_manifest.json")
FT_DIR = os.path.join("data", "fulltext")

# 派生文件：文件名不是 arXiv base_id，不该进清单
DERIVED = re.compile(r"(\.joined$|^_)")


def find_txt(bid):
    """在 data/fulltext 及子目录中定位 <bid>.txt。"""
    direct = os.path.join(FT_DIR, bid + ".txt")
    if os.path.exists(direct):
        return direct
    for d, _dirs, fs in os.walk(FT_DIR):
        if (bid + ".txt") in fs:
            return os.path.join(d, bid + ".txt")
    return None


def read_head(path):
    """读 .txt 头部 `# KEY: value` 行与正文起始偏移。"""
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    lines = text.splitlines()
    head = {}
    i = 0
    while i < len(lines) and lines[i].startswith("# "):
        k, _, v = lines[i][2:].partition(": ")
        head[k.strip()] = v.strip()
        i += 1
    while i < len(lines) and lines[i].strip() == "":
        i += 1
    body = "\n".join(lines[i:])
    return head, body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="落盘（默认只预演）")
    args = ap.parse_args()

    if not os.path.exists(MANI):
        sys.exit("找不到 %s" % MANI)
    with open(MANI, encoding="utf-8") as fh:
        man = json.load(fh)
    if not isinstance(man, dict):
        sys.exit("%s 顶层不是对象" % MANI)

    before_n = len(man)
    stats = {"url_from_source": 0, "url_from_head": 0, "url_missing": 0,
             "chars_from_body": 0, "fetched_from_mtime": 0, "txt_missing": 0}
    detail = []

    for bid in sorted(man):
        e = man[bid]
        changed = []
        p = find_txt(bid)
        head = body = None
        if p:
            head, body = read_head(p)
        else:
            stats["txt_missing"] += 1

        # --- url ---
        if "url" not in e:
            if "source" in e:
                e["url"] = e.pop("source")
                stats["url_from_source"] += 1
                changed.append("source→url")
            elif head and (head.get("URL") or head.get("SOURCE")):
                e["url"] = head.get("URL") or head.get("SOURCE")
                stats["url_from_head"] += 1
                changed.append("url←head")
            else:
                stats["url_missing"] += 1
                changed.append("url 仍缺")

        # --- chars ---
        if "chars" not in e and body is not None:
            e["chars"] = len(body)
            stats["chars_from_body"] += 1
            changed.append("chars←正文长度")

        # --- fetched ---
        if not e.get("fetched") and p:
            ts = datetime.datetime.fromtimestamp(os.path.getmtime(p))
            e["fetched"] = ts.isoformat(timespec="seconds")
            e["fetched_src"] = "mtime"
            stats["fetched_from_mtime"] += 1
            changed.append("fetched←mtime")

        if changed:
            detail.append((bid, changed))

    print("清单条目：%d（未增删）" % len(man))
    print("  url  ← source 改名 : %d" % stats["url_from_source"])
    print("  url  ← .txt 头部   : %d" % stats["url_from_head"])
    print("  url  仍缺          : %d" % stats["url_missing"])
    print("  chars← 正文长度    : %d" % stats["chars_from_body"])
    print("  fetched← mtime     : %d" % stats["fetched_from_mtime"])
    if stats["txt_missing"]:
        print("  !! 找不到 .txt     : %d（这些条目无法补全）" % stats["txt_missing"])
    print("  改动条目合计       : %d" % len(detail))
    for bid, ch in detail[:12]:
        print("     %-16s %s" % (bid, "、".join(ch)))
    if len(detail) > 12:
        print("     …… 另 %d 条" % (len(detail) - 12))

    # 完整性自检：不允许条目减少，不允许出现派生文件
    if len(man) != before_n:
        sys.exit("守卫：条目数变化 %d → %d，拒绝落盘" % (before_n, len(man)))
    bad = [k for k in man if DERIVED.search(k)]
    if bad:
        sys.exit("守卫：清单含派生文件 id %s，拒绝落盘" % bad[:5])

    # 归一后字段自检
    lack = [k for k, v in man.items()
            if not all(f in v for f in ("level", "evidence", "chars", "url", "fetched"))]
    print("  归一后仍缺必填字段 : %d %s" % (len(lack), lack[:8]))

    if not args.write:
        print("\n预演结束，未落盘。确认无误后加 --write。")
        return

    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    bak = MANI + ".bak-" + ts
    with open(MANI, "rb") as fh:
        raw = fh.read()
    with open(bak, "wb") as fh:
        fh.write(raw)
    print("\n已备份 → %s（%d bytes）" % (bak, len(raw)))

    tmp = MANI + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(man, fh, ensure_ascii=False, indent=1)
    os.replace(tmp, MANI)
    print("已写入 %s（%d 条）" % (MANI, len(man)))


if __name__ == "__main__":
    main()
