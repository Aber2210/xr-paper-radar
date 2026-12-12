# -*- coding: utf-8 -*-
"""sync_skill.py —— skill 包「工作区副本 ⇄ skills 目录」双向同步

背景
----
2026-12-12 用户确立规则：**允许改动 skill，但必须先备份到工作区，更新后同步到
skills 目录**。此前 SKILL.md 位于 `~/.workbuddy/skills/`（不在本仓库内），改动
无法纳入版本控制、无法回滚。

约定
----
- **工作区副本是版本控制的源**：`skills/xr-paper-daily-brief/`（纳入 git）。
- **skills 目录是部署目标**：`~/.workbuddy/skills/xr-paper-daily-brief/`。

方向
----
    python scripts/sync_skill.py            # 部署：工作区 -> skills（默认）
    python scripts/sync_skill.py --backup   # 备份：skills -> 工作区

同步范围
--------
- `SKILL.md`：**默认同步**。文档口径两处必须一致。
- `scripts/`：**默认不同步**。两处脚本**不同源**——skills 目录是 skill 自带的独立
  副本（fetch_fulltext.py 9,577 字节），工作区是项目实际使用的版本（13,155 字节，
  含 O-12 landing 守卫与 O-15 manifest 守卫）。盲目覆盖会破坏 skill 独立性。
  确需同步时显式加 `--with-scripts`。

安全
----
- 部署前把 skills 目录的目标文件备份为 `<name>.bak-<YYYYmmdd-HHMMSS>`（`.gitignore`
  已排除 `*.bak-*`，不会污染版本库）。
- 同步后逐文件比对 md5，不一致即 exit 1。
- `--dry-run` 只报告计划，不写盘。
"""
import argparse
import datetime
import hashlib
import os
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
WS = os.path.join(ROOT, "skills", "xr-paper-daily-brief")
SK = os.path.expanduser("~/.workbuddy/skills/xr-paper-daily-brief")

DOC_FILES = ["SKILL.md"]
SCRIPT_FILES = ["scripts/fetch_arxiv.py", "scripts/fetch_fulltext.py"]


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backup", action="store_true", help="skills -> 工作区（备份）")
    ap.add_argument("--with-scripts", action="store_true", help="连同 scripts/ 一起同步")
    ap.add_argument("--dry-run", action="store_true", help="只报告计划，不写盘")
    args = ap.parse_args()

    src_root, dst_root = (SK, WS) if args.backup else (WS, SK)
    files = DOC_FILES + (SCRIPT_FILES if args.with_scripts else [])
    mode = "备份 skills→工作区" if args.backup else "部署 工作区→skills"

    print(f"模式：{mode}")
    print(f"  源：{src_root}")
    print(f"  目标：{dst_root}")
    print(f"  文件：{len(files)} 个（scripts {'含' if args.with_scripts else '不含'}）\n")

    if not os.path.isdir(src_root):
        print(f"ERROR: 源目录不存在 {src_root}")
        return 1

    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    plan, skipped = [], []
    for rel in files:
        s = os.path.join(src_root, rel)
        d = os.path.join(dst_root, rel)
        if not os.path.exists(s):
            print(f"ERROR: 源缺文件 {s}")
            return 1
        if os.path.exists(d) and md5(s) == md5(d):
            skipped.append(rel)
            continue
        plan.append((rel, s, d))

    if skipped:
        print(f"已一致、跳过 {len(skipped)} 个：{', '.join(skipped)}")
    if not plan:
        print("\n无需同步。")
        return 0

    print(f"\n待同步 {len(plan)} 个：")
    for rel, s, d in plan:
        state = "覆盖" if os.path.exists(d) else "新增"
        print(f"  [{state}] {rel}")

    if args.dry_run:
        print("\n--dry-run：未写盘。")
        return 0

    # 部署方向才备份目标（备份方向的目标是工作区，由 git 保护，无需额外 .bak）
    if not args.backup:
        for rel, _, d in plan:
            if os.path.exists(d):
                bak = d + ".bak-" + stamp
                shutil.copy2(d, bak)
                print(f"  目标已备份 -> {os.path.basename(bak)}")

    for rel, s, d in plan:
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copy2(s, d)

    print("\n校验：")
    ok = True
    for rel, s, d in plan:
        same = md5(s) == md5(d)
        ok &= same
        print(f"  {rel:34s} {'一致' if same else '不一致'}")

    if not ok:
        print("\nERROR: 同步后校验失败")
        return 1
    print(f"\n完成：{len(plan)} 个文件已同步，校验通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
