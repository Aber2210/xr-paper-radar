# -*- coding: utf-8 -*-
"""build_weekly.py —— 周报总结生成/历史回填/校验入口。

默认行为：逐日读取 `papers/daily/*/7dim-table.md`，按 ISO 周聚合，写出
  reports/XR-Weekly-Report-<YYYY-Www>.md（每周一份）
  reports/XR-Weekly-Index.md（周度总览）
内容未变的文件不重写（幂等，适合每日自动运行）。

用法：
    python scripts/build_weekly.py                  # 全量回填 / 刷新全部周报 + 总览
    python scripts/build_weekly.py --week 2026-W51 # 只刷新指定周（不写总览）
    python scripts/build_weekly.py --check         # 只校验磁盘报告与当前数据一致（不写盘）
    python scripts/build_weekly.py --date 2026-12-18  # 指定「今天」（复现/测试 in-progress 判定）

自动执行：`scripts/build_frontend.py` 每次构建都会调用同一 lib 聚合与同步，
因此每日自动化流水线跑完每日产物后会自动刷新当周周报与前端「周报总结」标签页。
"""
import argparse
import sys

from lib import weekly


def main():
    ap = argparse.ArgumentParser(description="周报总结生成与历史回填")
    ap.add_argument("--week", help="只处理指定 ISO 周（如 2026-W51）")
    ap.add_argument("--check", action="store_true", help="只校验报告与数据一致，不写盘")
    ap.add_argument("--date", help="覆盖生成时的日期 YYYY-MM-DD（用于复现 in-progress 状态）")
    args = ap.parse_args()

    weeks = weekly.compute_weeks(today=args.date)
    if not weeks:
        print("ERROR: 未在 papers/daily/ 找到可解析的 7dim-table.md", file=sys.stderr)
        return 2
    if args.week:
        if not any(w["key"] == args.week for w in weeks):
            print("ERROR: 周 %s 不在当前数据覆盖范围（%s ~ %s）"
                  % (args.week, weeks[0]["key"], weeks[-1]["key"]), file=sys.stderr)
            return 2

    if args.check:
        errors = weekly.check_reports(weeks)
        if errors:
            for e in errors:
                print("ERROR:", e)
            print("WEEKLY CHECK: FAIL (%d)" % len(errors))
            return 1
        print("WEEKLY CHECK: PASS（%d 周，%s ~ %s）" % (len(weeks), weeks[0]["key"], weeks[-1]["key"]))
        return 0

    note_cache = {}
    changed = weekly.sync_reports(weeks, only_week=args.week, write_index=(not args.week),
                                  note_cache=note_cache)
    total = sum(w["count"] for w in weeks)
    main_total = sum(w["main_count"] for w in weeks)
    bf_total = sum(w["bf_count"] for w in weeks)
    print("WEEKLY: %d 周（%s ~ %s）｜篇数 %d（主批 %d / backfill %d）"
          % (len(weeks), weeks[0]["key"], weeks[-1]["key"], total, main_total, bf_total))
    for w in weeks:
        if args.week and w["key"] != args.week:
            continue
        print("  %-8s %s ~ %s  篇数=%-3d 主批=%-3d bf=%-2d 均分=%-5s 最高=%-5s S=%d%s"
              % (w["key"], w["start"], w["end"], w["count"], w["main_count"], w["bf_count"],
                 "%.3f" % w["avg"] if w["avg"] is not None else "—",
                 "%.2f" % w["max"] if w["max"] is not None else "—",
                 w["grades"].get("S", 0), "  [进行中]" if w["in_progress"] else ""))
    if changed:
        print("WROTE %d 个文件：" % len(changed))
        for rel in changed:
            print("  -", rel)
    else:
        print("无变更（报告内容与当前数据一致）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
