# -*- coding: utf-8 -*-
"""sync_skill.py —— 项目内执行规范（SKILL.md）副本校验与恢复

背景
----
2026-12-12 用户决定：该执行规范**不再装入 `~/.workbuddy/skills/`**。其内容
（arXiv 7 分类、7 维评分、8 L1/32 L2 体系、原子笔记模板）只对本项目有意义，
装在用户级会在其他项目的 skill 列表中出现。

因此：
- **唯一源**：`skills/xr-paper-daily-brief/SKILL.md`（项目内，纳入 git）。
- 自动化 prompt 直接按路径读取该文件，不经过 skill 加载机制。
- 本脚本不再有「部署到 skills 目录」的方向，只负责**校验副本完整性**与
  **从备份恢复**。

用法
----
    python scripts/sync_skill.py                      # 校验副本完整性（默认）
    python scripts/sync_skill.py --restore-from DIR   # 从备份目录恢复 SKILL.md
    python scripts/sync_skill.py --compare DIR        # 与某目录逐文件比对 md5

注：`skills/xr-paper-daily-brief/scripts/` 下的 fetch_arxiv.py / fetch_fulltext.py
是 skill 原自带的独立副本（6,415 / 9,577 字节），**不被本项目使用**——SKILL.md
引用的 `scripts/*.py` 一律指项目根下的 `scripts/`（9,673 / 13,155 字节，含
O-12 landing 守卫与 O-15 manifest 守卫）。保留它们仅为历史完整，不参与校验。
"""
import argparse
import hashlib
import os
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
WS = os.path.join(ROOT, "skills", "xr-paper-daily-brief")
SKILL = os.path.join(WS, "SKILL.md")

# 副本必须包含的关键章节（缺失即判定副本损坏）
REQUIRED = ["执行总览", "覆盖率校验", "赛道分类体系", "全文抓取", "产物组织", "硬约束"]
# SKILL.md 引用的项目脚本（必须存在于项目根 scripts/）
REFS = ["scripts/fetch_arxiv.py", "scripts/fetch_fulltext.py", "scripts/fetch_rss.py"]
# 与备份比对时覆盖的文件
CMP_FILES = ["SKILL.md", "scripts/fetch_arxiv.py", "scripts/fetch_fulltext.py"]


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def check():
    if not os.path.exists(SKILL):
        print(f"FAIL: 副本不存在 {SKILL}")
        return 1
    s = open(SKILL, encoding="utf-8").read()
    missing = [k for k in REQUIRED if k not in s]
    print(f"副本：{SKILL}")
    print(f"  字节 {len(s.encode('utf-8'))} ｜ md5 {md5(SKILL)}")
    if missing:
        print(f"FAIL: 缺关键章节 {missing}")
        return 1
    print(f"  关键章节 {len(REQUIRED)}/{len(REQUIRED)} 齐")
    absent = [r for r in REFS if not os.path.exists(os.path.join(ROOT, r))]
    if absent:
        print(f"FAIL: SKILL.md 引用的项目脚本缺失 {absent}")
        return 1
    print(f"  引用的项目脚本 {len(REFS)}/{len(REFS)} 存在")
    print("\n校验通过。")
    return 0


def compare(src):
    ok = True
    for rel in CMP_FILES:
        a, b = os.path.join(src, rel), os.path.join(WS, rel)
        if not os.path.exists(a):
            print(f"  {rel:34s} 源缺"); ok = False
        elif not os.path.exists(b):
            print(f"  {rel:34s} 副本缺"); ok = False
        else:
            same = md5(a) == md5(b)
            ok &= same
            print(f"  {rel:34s} {'一致' if same else '不一致'}")
    return 0 if ok else 1


def restore(src):
    s = os.path.join(src, "SKILL.md")
    if not os.path.exists(s):
        print(f"FAIL: 备份缺 SKILL.md：{s}")
        return 1
    if os.path.exists(SKILL):
        bak = SKILL + ".bak-restore"
        shutil.copy2(SKILL, bak)
        print(f"现有副本已备份 -> {os.path.basename(bak)}")
    os.makedirs(os.path.dirname(SKILL), exist_ok=True)
    shutil.copy2(s, SKILL)
    same = md5(s) == md5(SKILL)
    print(f"已恢复 SKILL.md（md5 {md5(SKILL)[:12]}）"
          f"{'，校验一致' if same else '，校验不一致'}")
    return 0 if same else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--restore-from", metavar="DIR", help="从备份目录恢复 SKILL.md")
    ap.add_argument("--compare", metavar="DIR", help="与指定目录逐文件比对 md5")
    args = ap.parse_args()
    if args.restore_from:
        return restore(args.restore_from)
    if args.compare:
        return compare(args.compare)
    return check()


if __name__ == "__main__":
    sys.exit(main())
