# -*- coding: utf-8 -*-
"""trim_backups.py —— registry 备份轮转（B0）。

背景：`papers/library/registry.jsonl.bak-YYYYMMDD[后缀]` 按日累积，实测 42 个 / 25MB 无清理；
且**同日第二次写盘不会刷新备份**（`if not os.path.exists(bak)`），所以「备份 = 当天第一份」，
并非「紧邻上一次改动」。本工具只做轮转，不改写入方（那些是按日冻结脚本）。

保留策略：
  * 最近 --keep 个（按文件名中的日期 + 后缀排序，默认 10）
  * 每个月保留最早的一个（跨月回溯点，默认开启）
其余**移动**到 --dest（仓库外），不删除。

默认 dry-run，打印将移动的清单；加 --apply 才真正移动。

用法：
    python scripts/tools/trim_backups.py --dest D:/Agent/archive/registry
    python scripts/tools/trim_backups.py --dest D:/Agent/archive/registry --apply
"""
import argparse
import glob
import io
import os
import re
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LIB = os.path.join(ROOT, "papers", "library")
PAT = re.compile(r"registry\.jsonl\.bak-(\d{8})([A-Za-z]*)$")


def collect():
    out = []
    for p in glob.glob(os.path.join(LIB, "registry.jsonl.bak-*")):
        m = PAT.search(os.path.basename(p))
        if not m:
            continue
        out.append((m.group(1), m.group(2), p))
    out.sort(key=lambda t: (t[0], t[1]))
    return out


def plan(items, keep):
    """返回 (保留, 移动)。保留 = 最近 keep 个 + 每月最早一个。"""
    n = len(items)
    keep_idx = set(range(max(0, n - keep), n))
    first_of_month = {}
    for i, (date, _suf, _p) in enumerate(items):
        first_of_month.setdefault(date[:6], i)
    keep_idx |= set(first_of_month.values())
    keep_list = [items[i] for i in sorted(keep_idx)]
    move_list = [items[i] for i in range(n) if i not in keep_idx]
    return keep_list, move_list


def main():
    ap = argparse.ArgumentParser(description="registry 备份轮转")
    ap.add_argument("--dest", required=True, help="归档目录（仓库外）")
    ap.add_argument("--keep", type=int, default=10, help="保留最近多少个（默认 10）")
    ap.add_argument("--apply", action="store_true", help="真正移动；默认只打印")
    args = ap.parse_args()

    items = collect()
    if not items:
        print("没有匹配的备份文件")
        return 0
    keep_list, move_list = plan(items, args.keep)
    total = sum(os.path.getsize(p) for _d, _s, p in items)
    move_bytes = sum(os.path.getsize(p) for _d, _s, p in move_list)

    print("备份 %d 个 / %.1f MB；保留 %d 个，移动 %d 个（%.1f MB）"
          % (len(items), total / 1048576, len(keep_list), len(move_list), move_bytes / 1048576))
    print("保留：", ", ".join(d + s for d, s, _p in keep_list))
    if move_list:
        print("移动：", ", ".join(d + s for d, s, _p in move_list[:12]),
              "..." if len(move_list) > 12 else "")

    if not args.apply:
        print("\n[dry-run] 加 --apply 执行移动")
        return 0
    if not move_list:
        return 0

    os.makedirs(args.dest, exist_ok=True)
    moved, failed = 0, []
    for _d, _s, p in move_list:
        dst = os.path.join(args.dest, os.path.basename(p))
        try:
            shutil.move(p, dst)
            moved += 1
        except OSError as e:
            failed.append((os.path.basename(p), str(e)[:60]))
    print("已移动 %d 个 -> %s" % (moved, args.dest))
    if failed:
        print("失败 %d 个：" % len(failed))
        for f in failed[:5]:
            print("  ", f)
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
