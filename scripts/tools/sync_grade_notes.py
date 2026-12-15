# -*- coding: utf-8 -*-
"""sync_grade_notes.py —— 把 data/scored_*.json 里的 grade_note 补进 registry（B2 前置）。

背景（两次复现）：`build_scored_*` 会为「达 S 线但门③ 未判重磅」的论文写 grade_note，
但 `write_deliverables_*` 构造台账记录时**不带该字段** → registry 里恒为 0 条，
读者无法从页面/台账得知 4.37 记 A 而 4.50 记 S 的理由。
2026-12-14 手工回填 10 条；2026-12-15 运行又新增 3 条未入账 → 说明必须做成常规工具，
直到 B2 的 lib/registry.append_records() 把该字段纳入写入契约。

做法：只做**行内文本插入**（在 "grade": "X", 之后插入 "grade_note": "..."），
不改任何数值/档位、不重排键序、保持原文件行尾（CRLF）。默认 dry-run。

用法：
    python scripts/tools/sync_grade_notes.py            # 只看差异
    python scripts/tools/sync_grade_notes.py --apply    # 写盘（先备份为 .bak-<日期>-gradenote）
"""
import argparse
import glob
import io
import json
import os
import shutil
import sys
import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REG = os.path.join(ROOT, "papers", "library", "registry.jsonl")


def collect_notes():
    """scored 中间产物 → {base_id: note}；同一 id 多处出现时取最先出现（按文件名排序）。"""
    notes = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "data", "scored*.json"))):
        try:
            d = json.load(io.open(p, encoding="utf-8"))
        except (ValueError, OSError):
            continue
        rows = d if isinstance(d, list) else (d.get("pool") or d.get("papers") or [])
        if not isinstance(rows, list):
            continue
        for r in rows:
            if isinstance(r, dict) and r.get("grade_note") and r.get("id"):
                bid = r["id"].split(":")[-1].split("v")[0]
                notes.setdefault(bid, r["grade_note"].strip())
    return notes


def main():
    ap = argparse.ArgumentParser(description="回填 registry 的 grade_note")
    ap.add_argument("--apply", action="store_true", help="写盘；默认只打印")
    args = ap.parse_args()

    notes = collect_notes()
    raw = io.open(REG, "rb").read()
    crlf = raw.count(b"\r\n") > 0 and raw.count(b"\r\n") == raw.count(b"\n")
    eol = "\r\n" if crlf else "\n"
    lines = raw.decode("utf-8").split(eol)

    pending, patched = [], 0
    out = []
    for ln in lines:
        if not ln.strip():
            out.append(ln)
            continue
        rec = json.loads(ln)
        bid = rec["id"].split(":")[-1].split("v")[0]
        if bid in notes and "grade_note" not in rec:
            note = notes[bid].replace('"', "'")
            token = '"grade": %s,' % json.dumps(rec.get("grade", ""), ensure_ascii=False)
            if token in ln:
                ln = ln.replace(token, token + ' "grade_note": %s,' % json.dumps(note, ensure_ascii=False), 1)
                patched += 1
                pending.append((rec["id"], rec.get("value"), rec.get("grade"), note[:44]))
        out.append(ln)

    print("scored 中带 grade_note 的论文: %d | 本次可补: %d | 文件行尾: %s"
          % (len(notes), patched, "CRLF" if crlf else "LF"))
    for p in pending[:8]:
        print("  +", p)

    if not args.apply:
        print("[dry-run] 加 --apply 写盘")
        return 0
    if patched == 0:
        return 0

    bak = REG + ".bak-%s-gradenote" % datetime.date.today().strftime("%Y%m%d")
    if not os.path.exists(bak):
        shutil.copy(REG, bak)
        print("备份 ->", os.path.relpath(bak, ROOT))
    io.open(REG, "wb").write(eol.join(out).encode("utf-8"))

    # 回读校验：行数、唯一 id、可解析
    rows = [json.loads(l) for l in io.open(REG, encoding="utf-8") if l.strip()]
    print("回读校验: 行 %d / 唯一 id %d / 带 grade_note %d"
          % (len(rows), len({r["id"] for r in rows}), sum(1 for r in rows if r.get("grade_note"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
