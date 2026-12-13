# -*- coding: utf-8 -*-
"""status_digest.py —— 从 STATUS.md 直接生成「清点摘要」，避免手写计数漂移

由来：2026-12-14 一份手写摘要写「§1 未完成 11 条」并列了 11 个编号，
实际是 12 条（漏了当天新登记的 O-20）。此前也有过「批次表行数 / 明细段数」手数出错。
计数一律由本脚本产出，摘要只引用输出，不再人工数。

用法：
    python scripts/status_digest.py            # 打印摘要
    python scripts/status_digest.py --json      # 机器可读
"""
import argparse
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)


def section(text, no):
    """取 `## <no>.` 到下一个 `## ` 之间的正文。"""
    m = re.search(r"^##\s*%s\..*?$(.*?)(?=^##\s)" % no, text, re.M | re.S)
    return m.group(1) if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    text = io.open("STATUS.md", encoding="utf-8").read()
    s1, s2 = section(text, 1), section(text, 2)
    open_ids = re.findall(r"^\|\s*(O-\d+)\s*\|", s1, re.M)
    closed = re.findall(r"^\|\s*(C-\d+)\s*\|", s2, re.M)
    nums = sorted(int(x.split("-")[1]) for x in closed)
    gaps = [i for i in range(1, nums[-1] + 1) if i not in nums] if nums else []

    dirty = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
    local = subprocess.run(["git", "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True).stdout.strip()

    out = {
        "open_count": len(open_ids), "open_ids": open_ids,
        "closed_count": len(closed), "closed_range": [nums[0], nums[-1]] if nums else [0, 0],
        "closed_gaps": gaps,
        "worktree_clean": not dirty,
        "local_head": local,
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0

    print("§1 未完成：%d 条 → %s" % (out["open_count"], " / ".join(open_ids)))
    print("§2 已关闭：%d 条 → C-%d ~ C-%d%s"
          % (out["closed_count"], out["closed_range"][0], out["closed_range"][1],
             "，缺号 %s" % gaps if gaps else "，编号连续"))
    print("工作区：%s ｜ 本地 HEAD：%s" % ("干净" if out["worktree_clean"] else "有未提交改动", local))
    print("\n注意：远端 sha 与本地必然不同（Git Data API 重建 commit），"
          "核对同步只能比内容或看远端 commit message，不比 sha 相等。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
