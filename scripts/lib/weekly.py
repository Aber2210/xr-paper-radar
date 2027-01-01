# -*- coding: utf-8 -*-
"""weekly.py —— 周报总结的聚合、渲染与同步（唯一实现）。

口径（与既有「每日解读」一致，不另造阈值）：
  * 周界：ISO 周（周一~周日），按**批次运行日**归属：
      - 主批 `YYYY-MM-DD` → 当日；
      - `backfill-MMDD` → `2026-MM-DD`；
      - 两个特殊历史 backfill 显式映射（见 BACKFILL_RUN_DATE）。
  * 日清单：逐日读取 `papers/daily/<批次>/7dim-table.md`（每日解读权威清单），
    复用 `lib.parse.parse_daily_table` 解析；用 `registry.jsonl` 富化 l1/l2/证据/警示；
    同一天表内同 id 只计一次。周内按 id 去重。
  * 派生汇总：不改变任何日批次的评分、档位与门③ 判决；S 级仅沿用各日 grade，
    backfill 批次单列、永不记 S、不参与当日重磅日判定。
  * 与 registry 的历史口径差如实记录在 `registry_diff`，并在周报「口径与数据核验」披露。

入口：
  * `scripts/build_weekly.py`（全量回填/增量刷新/校验）
  * `scripts/build_frontend.py`（每次构建自动调用 compute_weeks + sync_reports）
"""
import collections
import datetime
import glob
import os
import re
import statistics

from lib.config import NONXR
from lib.io_utils import write_text_atomic
from lib.parse import base_id, parse_daily_table, parse_note
from lib.paths import ROOT, read_text
from lib.registry import index_by_base_id, load_registry

DAILY_DIR = os.path.join(ROOT, "papers", "daily")
NOTES_DIR = os.path.join(ROOT, "papers", "notes")
REPORTS_DIR = os.path.join(ROOT, "reports")

# 两个不符合 `backfill-MMDD` 形态的历史批次：按项目文档记录的实际运行日归属。
BACKFILL_RUN_DATE = {
    "backfill-1012-1015": "2026-10-17",
    "backfill-2603-2609": "2026-10-08",
    "backfill-1226-gap": "2026-12-26",  # 2026-12-26 外部周报 Top 缺口补录（3 篇 arXiv）
    "backfill-1230": "2026-12-30",  # 2026-12-30 运行补录 12-29 公告 RSS replace 旧稿（13 篇）
    "backfill-1231": "2026-12-31",  # 2026-12-31 运行补录 12-30 公告 RSS replace 旧稿（12 篇）
    "backfill-0101": "2027-01-01",  # 2027-01-01 运行补录 12-31 公告 RSS replace 旧稿（10 篇）
    "backfill-0102": "2027-01-02",  # 2027-01-02 运行补录 01-01 公告 RSS replace 旧稿（6 篇）
}

# 旧 12 赛道 → 新 L1 的兜底映射：仅用于日表里有、registry 里没有的极少数历史行。
# 与 registry 中同旧赛道的主要落点一致；正常行一律优先用 registry 的 l1。
LEGACY_TRACK_TO_L1 = {
    "三维表征与渲染": "三维表征与渲染",
    "神经渲染": "三维表征与渲染",
    "渲染与显示": "三维表征与渲染",
    "空间感知与建图定位": "空间感知与建图定位",
    "重建与SLAM": "空间感知与建图定位",
    "生成与世界模型": "生成与世界模型",
    "内容生成": "生成与世界模型",
    "世界模型与仿真": "生成与世界模型",
    "化身与人体": "化身与人体",
    "具身交互": "化身与人体",
    "感知与认知": "感知与认知",
    "空间计算": "感知与认知",
    "人机交互与界面": "人机交互与界面",
    "空间计算与UI": "人机交互与界面",
    "交互与输入": "人机交互与界面",
    "器件触觉与系统": "器件触觉与系统",
    "触觉与多模态": "器件触觉与系统",
    "系统与平台": "器件触觉与系统",
    "评测与数据": "评测与数据",
    "评估与数据集": "评测与数据",
}

L1_ORDER = ["三维表征与渲染", "空间感知与建图定位", "生成与世界模型", "化身与人体",
            "感知与认知", "人机交互与界面", "器件触觉与系统", "评测与数据"]

_WEEK_RE = re.compile(r"^(\d{4})-W(\d{2})$")
_ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_NOTE_FILES_CACHE = None


def batch_run_date(batch_key, main_dates=None, default_year=None):
    """批次键 → 运行日（ISO date）。约定见模块文档；无法识别返回 None。

    `backfill-MMDD` 不含年份：优先按同日主批目录（main_dates 里以 `-MMDD` 结尾的键）推断年份，
    其次用 default_year / 当前年，避免跨年后仍写死 2026。
    """
    if _ISO_DATE_RE.match(batch_key or ""):
        return batch_key
    if batch_key in BACKFILL_RUN_DATE:
        return BACKFILL_RUN_DATE[batch_key]
    m = re.match(r"^backfill-(\d{2})(\d{2})$", batch_key or "")
    if m:
        mmdd = m.group(1) + m.group(2)
        year = None
        for k in (main_dates or []):
            if _ISO_DATE_RE.match(k) and (k[5:7] + k[8:10]) == mmdd:
                y = int(k[:4])
                year = y if year is None else max(year, y)
        if year is None:
            year = default_year or datetime.date.today().year
        return "%04d-%s-%s" % (year, m.group(1), m.group(2))
    return None


def iso_week(date_str):
    d = datetime.date.fromisoformat(date_str)
    y, w, _ = d.isocalendar()
    return "%04d-W%02d" % (y, w)


def week_bounds(week_key):
    m = _WEEK_RE.match(week_key or "")
    if not m:
        raise ValueError("非法 ISO 周键: %r（应形如 2026-W51）" % (week_key,))
    y, w = int(m.group(1)), int(m.group(2))
    start = datetime.date.fromisocalendar(y, w, 1)
    end = datetime.date.fromisocalendar(y, w, 7)
    return start.isoformat(), end.isoformat()


def _collapse(text):
    return " ".join((text or "").split())


def _cell(text):
    return _collapse(str(text or "").replace("|", "／"))


def _short_title(title, limit=28):
    t = _collapse(title)
    return t if len(t) <= limit else t[:limit - 1] + "…"


def _is_xr_record(rec):
    return (rec.get("l1") or rec.get("track")) != NONXR


def _note_files():
    global _NOTE_FILES_CACHE
    if _NOTE_FILES_CACHE is None:
        out = {}
        for p in glob.glob(os.path.join(NOTES_DIR, "*.md")):
            fn = os.path.basename(p)
            pid = fn.split("__")[0]
            out.setdefault(pid, p)
        _NOTE_FILES_CACHE = out
    return _NOTE_FILES_CACHE


def _note_brief(pid, cache):
    """读原子笔记的「一句话结论」与「行动建议」；复用 lib.parse.parse_note。"""
    if pid in cache:
        return cache[pid]
    path = _note_files().get(pid)
    one, advice = "", ""
    if path and os.path.exists(path):
        try:
            note = parse_note(path, {}, lambda _p: "")
            secs = {s["h"]: s["body"] for s in (note.get("sections") or [])}
            # 与既有报告一致：截掉笔记末尾的「- 全文证据：」附注，避免混进正文
            one = _collapse(secs.get("一句话结论", "").split("\n- 全文证据：")[0])
            advice = secs.get("行动建议", "").split("\n- 全文证据：")[0].strip()
        except Exception:
            one, advice = "", ""
    cache[pid] = (one, advice)
    return cache[pid]


def _enrich_row(batch_key, row, paper_index):
    pid = row["id"]
    reg = paper_index.get(pid) or {}
    l1 = reg.get("l1") or LEGACY_TRACK_TO_L1.get(row.get("track", ""), row.get("track") or "未归类")
    if reg:
        evidence = reg.get("evidence") or "ABSTRACT_ONLY"
        level = reg.get("level") or reg.get("fetch_level") or ""
        top10 = bool(reg.get("in_top10")) or bool(row.get("top10Mark"))
        flags = list(reg.get("flags") or [])
        title = reg.get("title") or row.get("title_zh", "")
        title_zh = reg.get("title_zh") or row.get("title_zh", "")
        gist = reg.get("gist") or ""
        recall = reg.get("recall") or ""
        l2 = reg.get("l2") or ""
        grade_note = reg.get("grade_note") or ""
    else:
        ev_mark = row.get("evMark") or ""
        evidence = "FULL" if "★" in ev_mark else ("ABSTRACT_ONLY" if "☆" in ev_mark else None)
        level = ""
        top10 = bool(row.get("top10Mark"))
        flags = []
        title = row.get("title_zh", "")
        title_zh = row.get("title_zh", "")
        gist = ""
        recall = ""
        l2 = ""
        grade_note = ""
    return {
        "id": pid,
        "title": title,
        "title_zh": title_zh,
        "l1": l1,
        "l2": l2,
        "value": row.get("value"),
        "grade": row.get("grade", "C"),
        "scores": dict(row.get("scores") or {}),
        "evidence": evidence,
        "level": level,
        "top10": top10,
        "flags": flags,
        "grade_note": grade_note,
        "gist": gist,
        "recall": recall,
        "batch": batch_key,
        "is_backfill": batch_key.startswith("backfill"),
        "in_registry": bool(reg),
    }


def _stats(papers):
    """一组论文的计数/均值/中位/最高/档位统计。"""
    grades = {g: 0 for g in "SABC"}
    vals = []
    for p in papers:
        grades[p.get("grade", "C")] = grades.get(p.get("grade", "C"), 0) + 1
        if p.get("value") is not None:
            vals.append(float(p["value"]))
    avg = round(statistics.mean(vals), 3) if vals else None
    median = round(statistics.median(vals), 3) if vals else None
    mx = max(vals) if vals else None
    return {"count": len(papers), "avg": avg, "median": median, "max": mx, "grades": grades}


def _order_key(p):
    sc = p.get("scores") or {}
    return (-(p.get("value") or 0), -(sc.get("IMP") or 0), -(sc.get("NOV") or 0), p.get("id") or "")


def load_days(paper_index=None):
    """逐日读取 papers/daily/*/7dim-table.md（跳过无日表的目录），返回按运行日排序的批次列表。"""
    if paper_index is None:
        paper_index = index_by_base_id(load_registry())
    days = []
    if not os.path.isdir(DAILY_DIR):
        return days
    dir_names = sorted(os.listdir(DAILY_DIR))
    main_dates = [k for k in dir_names if _ISO_DATE_RE.match(k)]
    for key in dir_names:
        path = os.path.join(DAILY_DIR, key)
        tbl = os.path.join(path, "7dim-table.md")
        if not os.path.isdir(path) or not os.path.exists(tbl):
            continue
        run_date = batch_run_date(key, main_dates=main_dates)
        if run_date is None:
            # 未知批次命名不猜测归属，直接跳过并提示（避免污染周统计）
            print("WARN weekly: 无法确定批次 %s 的运行日，已跳过" % key)
            continue
        window, rows, ref_rows = parse_daily_table(tbl, paper_index)
        seen, papers = set(), []
        for r in rows:
            if r["id"] in seen:
                continue
            seen.add(r["id"])
            papers.append(_enrich_row(key, r, paper_index))
        days.append({
            "key": key,
            "run_date": run_date,
            "week": iso_week(run_date),
            "is_backfill": key.startswith("backfill"),
            "window": window,
            "papers": papers,
            "ref_count": len(ref_rows),
        })
    return days


def _day_summary(day):
    st = _stats(day["papers"])
    return {
        "key": day["key"],
        "run_date": day["run_date"],
        "is_backfill": day["is_backfill"],
        "count": st["count"],
        "avg": st["avg"],
        "max": st["max"],
        "grades": st["grades"],
        "window": day.get("window", ""),
    }


def _registry_diff(week_days, all_papers, registry):
    batch_keys = {d["key"] for d in week_days}
    reg_ids = {base_id(r.get("id", "")) for r in registry
               if r.get("batch") in batch_keys and _is_xr_record(r)}
    table_ids = {p["id"] for p in all_papers}
    if reg_ids == table_ids:
        return None
    return {
        "table_n": len(table_ids),
        "registry_n": len(reg_ids),
        "table_only": sorted(table_ids - reg_ids),
        "registry_only": sorted(reg_ids - table_ids),
    }


def _l1_stats(papers):
    by = collections.defaultdict(list)
    for p in papers:
        by[p.get("l1") or "未归类"].append(p)
    out = {}
    for l1, ps in by.items():
        st = _stats(ps)
        out[l1] = {"count": st["count"], "avg": st["avg"], "max": st["max"], "grades": st["grades"]}
    return out


def _fmt_signed_avg(cur, prev):
    if cur is None or prev is None:
        return "—"
    return "%+.3f" % (cur - prev)


def _highlights(w):
    out = []
    out.append("收录 %d 篇（主批 %d / backfill %d）｜主批运行日 %d 个（有稿 %d / 0 新稿 %d）｜backfill 目录 %d 个"
               % (w["count"], w["main_count"], w["bf_count"], w["main_days_n"],
                  w["active_main_days"], w["status_days"], w["bf_days_n"]))
    if w["count"]:
        mx = w["max_paper"]
        out.append("均分 %.3f（主批 %s）｜中位 %s｜最高 %.2f（%s，%s）"
                   % (w["avg"], "%.3f" % w["main_avg"] if w["main_avg"] is not None else "—",
                      "%.2f" % w["median"] if w["median"] is not None else "—",
                      w["max"], _short_title(mx["title_zh"], 24), mx["grade"]))
    else:
        out.append("本周 0 新稿（全部为状态日）")
    if w["s_papers"]:
        names = ["%s %.2f（%s）" % (p["id"], p["value"], _short_title(p["title_zh"], 18))
                 for p in w["s_papers"][:5]]
        more = " 等 %d 篇" % len(w["s_papers"]) if len(w["s_papers"]) > 5 else ""
        out.append("S 级 %d 篇：%s%s" % (len(w["s_papers"]), "、".join(names), more))
    else:
        out.append("S 级 0 篇（沿用各日判定）")
    l1_sorted = sorted(w["l1"].items(), key=lambda kv: (-kv[1], kv[0]))
    l1_txt = " / ".join("%s %d" % (k, v) for k, v in l1_sorted[:4]) or "—"
    ev = w["evidence"]
    out.append("覆盖 %d 个 L1（%s）｜证据 FULL %d / PARTIAL %d / ABSTRACT_ONLY %d"
               % (len(l1_sorted), l1_txt, ev.get("FULL", 0), ev.get("PARTIAL", 0), ev.get("ABSTRACT_ONLY", 0)))
    prev = w.get("prev")
    if prev:
        out.append("环比 %s：篇数 %+d（%d→%d）｜均分 %s（%.3f→%.3f）｜最高 %+.2f（%.2f→%.2f）｜S %+d"
                   % (prev["key"], w["count"] - prev["count"], prev["count"], w["count"],
                      _fmt_signed_avg(w["avg"], prev["avg"]), prev["avg"] or 0, w["avg"] or 0,
                      (w["max"] or 0) - (prev["max"] or 0), prev["max"] or 0, w["max"] or 0,
                      w["grades"].get("S", 0) - prev["s_count"]))
    else:
        out.append("首周（无上一周对比）")
    return out


def aggregate_weeks(days, registry=None, today=None):
    """把逐日批次聚合成周报结构列表（按 ISO 周升序）。

    days 元素：{"key","run_date","is_backfill","papers":[...]}。
    """
    if registry is None:
        registry = load_registry()
    if today is None:
        # 默认「今天」取数据最新运行日（而非系统日期）：本地时区 (UTC+8) 与 CI (UTC)
        # 跨 UTC 零点时系统日期不同，会让 in_progress 判定翻转、周报与磁盘不一致。
        today = max((d["run_date"] for d in days if d.get("run_date")), default=None)
    today_str = today.isoformat() if hasattr(today, "isoformat") else str(today or datetime.date.today().isoformat())

    grouped = collections.defaultdict(list)
    for d in days:
        wk = d.get("week") or iso_week(d["run_date"])
        day = dict(d)
        day["week"] = wk
        grouped[wk].append(day)

    weeks = []
    prev_brief = None
    for wk in sorted(grouped):
        week_days = sorted(grouped[wk], key=lambda d: (d["run_date"], 1 if d["is_backfill"] else 0, d["key"]))
        start, end = week_bounds(wk)
        all_papers, seen = [], set()
        for day in week_days:
            for p in day["papers"]:
                if p["id"] in seen:
                    continue
                seen.add(p["id"])
                all_papers.append(p)
        main_papers = [p for p in all_papers if not p["is_backfill"]]
        bf_papers = [p for p in all_papers if p["is_backfill"]]
        main_sorted = sorted(main_papers, key=_order_key)
        bf_sorted = sorted(bf_papers, key=_order_key)
        s_papers = sorted([p for p in main_papers if p.get("grade") == "S"], key=_order_key)
        st = _stats(all_papers)
        main_st = _stats(main_papers)
        bf_st = _stats(bf_papers)
        day_summaries = [_day_summary(d) for d in week_days]
        main_days = [d for d in day_summaries if not d["is_backfill"]]
        bf_days = [d for d in day_summaries if d["is_backfill"]]
        active_main_days = sum(1 for d in main_days if d["count"] > 0)
        max_paper = sorted(all_papers, key=_order_key)[0] if all_papers else None
        l1 = collections.Counter(p.get("l1") or "未归类" for p in all_papers)
        l1_ordered = {k: l1[k] for k in sorted(l1, key=lambda x: (-l1[x], x))}
        evidence = collections.Counter((p.get("evidence") or "—") for p in all_papers)
        recall = collections.Counter((p.get("recall") or "").split(":")[0] or "—" for p in all_papers)
        data_through = max(d["run_date"] for d in week_days)
        week = {
            "key": wk,
            "start": start,
            "end": end,
            "in_progress": start <= today_str <= end,
            "data_through": data_through,
            "days": day_summaries,
            "papers": all_papers,
            "main_papers": main_sorted,
            "bf_papers": bf_sorted,
            "top10": main_sorted[:10],
            "top5": main_sorted[:5],
            "s_papers": s_papers,
            "count": st["count"],
            "main_count": len(main_papers),
            "bf_count": len(bf_papers),
            "main_days_n": len(main_days),
            "bf_days_n": len(bf_days),
            "active_main_days": active_main_days,
            "status_days": len(main_days) - active_main_days,
            "avg": st["avg"],
            "main_avg": main_st["avg"],
            "bf_avg": bf_st["avg"],
            "median": st["median"],
            "max": st["max"],
            "main_max": main_st["max"],
            "bf_max": bf_st["max"],
            "grades": st["grades"],
            "main_grades": main_st["grades"],
            "bf_grades": bf_st["grades"],
            "max_paper": ({k: max_paper[k] for k in ("id", "title_zh", "title", "value", "grade", "l1")}
                          if max_paper else None),
            "l1": dict(l1_ordered),
            "l1_stats": _l1_stats(all_papers),
            "evidence": dict(evidence),
            "recall": dict(recall),
            "registry_diff": _registry_diff(week_days, all_papers, registry),
            "prev": prev_brief,
        }
        week["highlights"] = _highlights(week)
        prev_brief = {"key": wk, "count": st["count"], "avg": st["avg"], "max": st["max"],
                      "s_count": st["grades"].get("S", 0)}
        weeks.append(week)
    return weeks


def compute_weeks(paper_index=None, registry=None, today=None):
    """读取全部日表 + registry 并返回周报结构列表（供 CLI 与 build_frontend 共用）。"""
    if registry is None:
        registry = load_registry()
    if paper_index is None:
        paper_index = index_by_base_id(registry)
    return aggregate_weeks(load_days(paper_index), registry=registry, today=today)


def slim_week(w):
    """前端 DATA.weeks 用的精简结构（不重复携带全量论文对象）。"""
    top_src = w["top5"] if w["top5"] else w["bf_papers"][:5]
    top = [{k: p.get(k) for k in ("id", "title_zh", "title", "value", "grade", "l1",
                                  "evidence", "top10", "flags")} for p in top_src]
    return {
        "key": w["key"],
        "start": w["start"],
        "end": w["end"],
        "inProgress": bool(w["in_progress"]),
        "dataThrough": w["data_through"],
        "count": w["count"],
        "mainCount": w["main_count"],
        "bfCount": w["bf_count"],
        "mainDays": w["main_days_n"],
        "bfDays": w["bf_days_n"],
        "activeMainDays": w["active_main_days"],
        "statusDays": w["status_days"],
        "avg": w["avg"],
        "mainAvg": w["main_avg"],
        "median": w["median"],
        "max": w["max"],
        "grades": w["grades"],
        "l1": w["l1"],
        "evidence": w["evidence"],
        "recall": w["recall"],
        "days": [{k: d.get(k) for k in ("key", "run_date", "is_backfill", "count", "avg", "max", "grades")}
                 for d in w["days"]],
        "top": top,
        "sIds": [p["id"] for p in w["s_papers"]],
        "registryDiff": w["registry_diff"],
        "highlights": w["highlights"],
    }


def _md_link(label, rel_path, abs_path):
    if os.path.exists(abs_path):
        return "[%s](%s)" % (label, rel_path)
    return ""


def _day_links(day):
    key = day["key"]
    parts = []
    if not day["is_backfill"]:
        parts.append(_md_link("日报告", "./XR-Daily-Report-%s.md" % key,
                              os.path.join(REPORTS_DIR, "XR-Daily-Report-%s.md" % key)))
        parts.append(_md_link("MOC", "../papers/MOC/MOC-%s.md" % key,
                              os.path.join(ROOT, "papers", "MOC", "MOC-%s.md" % key)))
    else:
        suffix = key[-4:] if re.match(r"^backfill-\d{4}$", key) else key.split("backfill-", 1)[-1]
        cands = [("backfill 报告", "./XR-Backfill-Report-%s.md" % key,
                  os.path.join(REPORTS_DIR, "XR-Backfill-Report-%s.md" % key))]
        if suffix != key:
            cands.append(("backfill 报告", "./XR-Backfill-Report-%s.md" % suffix,
                          os.path.join(REPORTS_DIR, "XR-Backfill-Report-%s.md" % suffix)))
        for label, relp, absp in cands:
            link = _md_link(label, relp, absp)
            if link:
                parts.append(link)
        parts.append(_md_link("MOC", "../papers/MOC/MOC-%s.md" % key,
                              os.path.join(ROOT, "papers", "MOC", "MOC-%s.md" % key)))
    parts.append(_md_link("7维表", "../papers/daily/%s/7dim-table.md" % key,
                          os.path.join(DAILY_DIR, key, "7dim-table.md")))
    parts.append(_md_link("运行日志", "../papers/daily/%s/run_log.md" % key,
                          os.path.join(DAILY_DIR, key, "run_log.md")))
    return " · ".join([p for p in parts if p]) or "—"


def _note_link(pid):
    path = _note_files().get(pid)
    if path and os.path.exists(path):
        return "[笔记](../papers/notes/%s)" % os.path.basename(path)
    return "—"


def _grade_summary(grades):
    parts = ["%s%d" % (g, grades.get(g, 0)) for g in "SABC" if grades.get(g, 0)]
    return "/".join(parts) if parts else "—"


def render_week_report(w, note_cache=None):
    """生成一份周报 Markdown 文本（确定性：只依赖周数据，不含生成时刻）。"""
    if note_cache is None:
        note_cache = {}
    L = []
    A = L.append
    status = ("**进行中**（数据截至 %s；本周尚未结束，后续每日运行自动刷新，周结束后自动归档）" % w["data_through"]
              if w["in_progress"] else "**已归档**（数据截至 %s）" % w["data_through"])
    A("# XR 周报总结 · %s（%s ~ %s）" % (w["key"], w["start"], w["end"]))
    A("")
    A("> 周期：**%s（周一）~ %s（周日）**（ISO 周 `%s`）｜ 状态：%s。" % (w["start"], w["end"], w["key"], status))
    A("> 数据来源：逐日读取 `papers/daily/<批次>/7dim-table.md`（本周 %d 个批次目录：主批运行日 %d / backfill %d），用 `papers/library/registry.jsonl` 富化赛道、证据等级与警示。"
      % (w["main_days_n"] + w["bf_days_n"], w["main_days_n"], w["bf_days_n"]))
    A("> 口径：周报为已完成日批次的**派生汇总**，不改变各日评分、档位与门③ 判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，backfill 批次单列、**永不记 S**、不参与当日重磅日判定；公告日≠拉取日及各日三关数值见对应日报告与 MOC。")
    A("")
    A("## 一、本周概览")
    A("")
    for h in w["highlights"]:
        A("- " + h)
    A("")
    ev = w["evidence"]
    A("- 证据：FULL %d / PARTIAL %d / ABSTRACT_ONLY %d / 未标注 %d"
      % (ev.get("FULL", 0), ev.get("PARTIAL", 0), ev.get("ABSTRACT_ONLY", 0), ev.get("—", 0)))
    if w["count"]:
        A("- 收录来源：" + (" / ".join("%s %d" % (("未标注" if k == "—" else k), v)
                                       for k, v in sorted(w["recall"].items(), key=lambda kv: (-kv[1], kv[0]))) or "—"))
    A("")

    A("## 二、本周 Top10（主批，按加权降序）")
    A("")
    if w["top10"]:
        if w["main_count"] < 10:
            A("> 本周主批 %d 篇（不足 10 篇，按实际篇数列全）；backfill 单列见 §六。" % w["main_count"])
            A("")
        A("| # | arXiv | 论文 | L1 | 总分 | 档 | 一句话结论 | 笔记 |")
        A("|---|---|---|---|---|---|---|---|")
        for i, p in enumerate(w["top10"], 1):
            one, _advice = _note_brief(p["id"], note_cache)
            if not one:
                one = (_collapse(p.get("gist") or "") or "—")
            one = one if len(one) <= 160 else one[:159] + "…"
            A("| %d | [%s](https://arxiv.org/abs/%s) | %s | %s | %.2f | %s | %s | %s |"
              % (i, p["id"], p["id"], _cell(p["title_zh"]), _cell(p["l1"]), p["value"],
                 p["grade"], _cell(one), _note_link(p["id"])))
        if w["bf_papers"]:
            A("")
            A("> backfill 批次 %d 篇不参与主批 Top10，明细见 §六。" % w["bf_count"])
    else:
        A("本周无主批新稿。")
    A("")

    A("## 三、本周亮点（S 级与高价值）")
    A("")
    if w["s_papers"]:
        for i, p in enumerate(w["s_papers"], 1):
            one, advice = _note_brief(p["id"], note_cache)
            A("### %d. %s（%s，%.2f，S）" % (i, p["title_zh"], p["id"], p["value"]))
            A("")
            A("- **一句话结论**：" + (one or _collapse(p.get("gist") or "") or "—"))
            if advice:
                A("")
                A("**行动建议**（摘自原子笔记）：")
                A("")
                A(advice)
                A("")
            A("- **赛道**：%s ｜ 证据：%s ｜ %s" % (p.get("l1") or "—", p.get("evidence") or "—", _note_link(p["id"])))
            A("")
    else:
        A("本周无 S 级（沿用各日判定；达线但未授 S 的批次按各日口径记 A，详见各日报告）。")
        A("")
        if w["top10"]:
            p = w["top10"][0]
            one, advice = _note_brief(p["id"], note_cache)
            A("- **本周最高分**：%s（%s，%.2f，%s，%s）：%s"
              % (p["title_zh"], p["id"], p["value"], p["grade"], p.get("l1") or "—",
                 one or _collapse(p.get("gist") or "") or "—"))
            if advice:
                A("- **行动建议**：" + _collapse(advice))
            A("")

    A("## 四、赛道分布（L1）")
    A("")
    if w["l1_stats"]:
        A("| L1 | 篇数 | 占比 | 均分 | 最高 | S | A | B | C |")
        A("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
        total = w["count"] or 1
        for l1 in sorted(w["l1_stats"], key=lambda k: (-w["l1_stats"][k]["count"], k)):
            s = w["l1_stats"][l1]
            g = s["grades"]
            A("| %s | %d | %.1f%% | %s | %s | %d | %d | %d | %d |"
              % (_cell(l1), s["count"], 100.0 * s["count"] / total,
                 "%.3f" % s["avg"] if s["avg"] is not None else "—",
                 "%.2f" % s["max"] if s["max"] is not None else "—",
                 g.get("S", 0), g.get("A", 0), g.get("B", 0), g.get("C", 0)))
    else:
        A("本周无新稿，无赛道分布。")
    A("")

    A("## 五、分日批次明细")
    A("")
    A("| 运行日 | 批次 | 类型 | 篇数 | 均分 | 最高 | 档位 | 链接 |")
    A("|---|---|---|---:|---:|---:|---|---|")
    for d in w["days"]:
        A("| %s | `%s` | %s | %d | %s | %s | %s | %s |"
          % (d["run_date"], d["key"], "backfill" if d["is_backfill"] else "主批", d["count"],
             "%.3f" % d["avg"] if d["avg"] is not None else "—",
             "%.2f" % d["max"] if d["max"] is not None else "—",
             _grade_summary(d["grades"]), _day_links(d)))
    A("")

    A("## 六、backfill 单列（%d 篇）" % w["bf_count"])
    A("")
    if w["bf_papers"]:
        A("> backfill 为旧稿/漏网补录，单列展示、**永不记 S**、不参与当日重磅日判定。")
        A("")
        A("| # | arXiv | 论文 | L1 | 总分 | 档 | 批次 | 笔记 |")
        A("|---|---|---|---|---|---|---|---|")
        for i, p in enumerate(w["bf_papers"], 1):
            A("| %d | [%s](https://arxiv.org/abs/%s) | %s | %s | %.2f | %s | `%s` | %s |"
              % (i, p["id"], p["id"], _cell(p["title_zh"]), _cell(p["l1"]), p["value"],
                 p["grade"], p["batch"], _note_link(p["id"])))
    else:
        A("本周无 backfill 批次。")
    A("")

    A("## 七、口径与数据核验")
    A("")
    parsed_n = sum(d["count"] for d in w["days"])
    A("- 逐日读取：本周相关 `papers/daily/<批次>/7dim-table.md` **%d** 个（主批 %d + backfill %d）；解析 XR 条目 **%d** 条，周内按 id 去重后 **%d** 篇。"
      % (w["main_days_n"] + w["bf_days_n"], w["main_days_n"], w["bf_days_n"], parsed_n, w["count"]))
    diff = w["registry_diff"]
    if diff:
        A("- 与 `registry.jsonl` 核对：存在历史口径差（本表 %d 篇 vs 库内对应批次 XR %d 篇；仅表内 %s；仅库内 %s）。周报按各日 7 维表（每日解读权威清单）汇总，如实披露，不修改库。"
          % (diff["table_n"], diff["registry_n"],
             "、".join("`%s`" % x for x in diff["table_only"]) or "无",
             "、".join("`%s`" % x for x in diff["registry_only"]) or "无"))
    else:
        A("- 与 `registry.jsonl` 核对：本表口径与库内对应批次 XR 篇数一致（%d 篇）。" % w["count"])
    A("- 周报为派生汇总：各日评分/档位/三关判决以对应日报告、MOC 与 `data/gates_*.json` 为准；backfill 永不记 S。")
    A("- 生成与刷新：`python scripts/build_weekly.py`（支持 `--week 2026-W51` / `--check`）；`python scripts/build_frontend.py` 构建时会自动同步本报告；总览见 [XR-Weekly-Index.md](./XR-Weekly-Index.md)，全库索引见 [MOC-总索引](../papers/MOC/MOC-总索引.md)。")
    A("")
    return "\n".join(L)


def render_index(weeks):
    L = []
    A = L.append
    A("# XR 周报总览（周报索引）")
    A("")
    if not weeks:
        A("暂无周报数据（未找到 `papers/daily/*/7dim-table.md`）。")
        A("")
        return "\n".join(L)
    total = sum(w["count"] for w in weeks)
    total_main = sum(w["main_count"] for w in weeks)
    total_bf = sum(w["bf_count"] for w in weeks)
    total_s = sum(w["grades"].get("S", 0) for w in weeks)
    weighted_vals = [w["avg"] * w["count"] for w in weeks if w["avg"] is not None and w["count"]]
    overall_avg = round(sum(weighted_vals) / total, 3) if total else None
    top_week = max(weeks, key=lambda w: (w["max"] if w["max"] is not None else -1, w["key"]))
    A("> 自动生成：逐日读取 `papers/daily/*/7dim-table.md` 并按 ISO 周（周一~周日、按批次运行日）聚合；口径同各周报（派生汇总，不改各日判决；S 级仅沿用各日判定，backfill 单列且永不记 S）。")
    A("> 覆盖 **%s ~ %s**，共 **%d 周**；累计收录 **%d 篇**（主批 %d / backfill %d），S 级 **%d 篇**，加权均分 **%s**；最高分 **%.2f**（%s，%s）。"
      % (weeks[0]["start"], weeks[-1]["end"], len(weeks), total, total_main, total_bf, total_s,
         "%.3f" % overall_avg if overall_avg is not None else "—",
         top_week["max"] or 0, _short_title(top_week["max_paper"]["title_zh"], 26) if top_week["max_paper"] else "—",
         top_week["key"]))
    A("> 当前周如未结束会标注「进行中」；每日运行 `scripts/build_frontend.py` 会自动刷新当周周报与前端「周报总结」标签页。")
    A("")
    A("## 每周一览（最新在前）")
    A("")
    A("| 周 | 周期 | 状态 | 批次（主/bf） | 篇数（主/bf） | 均分 | 最高 | S/A/B/C | 最高分论文 | 周报 |")
    A("|---|---|---|---:|---:|---:|---:|---|---|---|")
    for w in reversed(weeks):
        g = w["grades"]
        mx = w["max_paper"]
        max_cell = "%.2f %s" % (w["max"], _short_title(mx["title_zh"], 22)) if mx else "—"
        A("| %s | %s ~ %s | %s | %d / %d | %d / %d | %s | %s | %d/%d/%d/%d | %s | [周报](./XR-Weekly-Report-%s.md) |"
          % (w["key"], w["start"], w["end"], "进行中" if w["in_progress"] else "已归档",
             w["main_days_n"], w["bf_days_n"], w["main_count"], w["bf_count"],
             "%.3f" % w["avg"] if w["avg"] is not None else "—",
             "%.2f" % w["max"] if w["max"] is not None else "—",
             g.get("S", 0), g.get("A", 0), g.get("B", 0), g.get("C", 0), _cell(max_cell), w["key"]))
    A("")
    diffs = [w["key"] for w in weeks if w.get("registry_diff")]
    if diffs:
        A("> 口径注：%s 的 7 维表逐日汇总与 `registry.jsonl` 对应批次 XR 计数存在历史差异，已在该周周报 §七 逐条披露。"
          % "、".join(diffs))
        A("")
    return "\n".join(L)


def report_path(week_key, root=None):
    return os.path.join(root or ROOT, "reports", "XR-Weekly-Report-%s.md" % week_key)


def index_path(root=None):
    return os.path.join(root or ROOT, "reports", "XR-Weekly-Index.md")


def sync_reports(weeks, only_week=None, write_index=True, root=None, note_cache=None):
    """把周报与总览原子写盘（内容未变则跳过），返回实际变更的相对路径列表。"""
    root = root or ROOT
    rep_dir = os.path.join(root, "reports")
    os.makedirs(rep_dir, exist_ok=True)
    if note_cache is None:
        note_cache = {}
    changed = []
    for w in weeks:
        if only_week and w["key"] != only_week:
            continue
        path = report_path(w["key"], root=root)
        text = render_week_report(w, note_cache=note_cache)
        try:
            old = read_text(path)
        except OSError:
            old = None
        if old != text:
            write_text_atomic(path, text, newline="\n")
            changed.append(os.path.relpath(path, root).replace(os.sep, "/"))
    if write_index:
        path = index_path(root=root)
        text = render_index(weeks)
        try:
            old = read_text(path)
        except OSError:
            old = None
        if old != text:
            write_text_atomic(path, text, newline="\n")
            changed.append(os.path.relpath(path, root).replace(os.sep, "/"))
    return changed


def check_reports(weeks, root=None, note_cache=None):
    """校验磁盘上的周报/总览与当前数据一致；返回错误列表（空表示一致）。"""
    root = root or ROOT
    if note_cache is None:
        note_cache = {}
    errors = []
    expected_keys = set()
    for w in weeks:
        expected_keys.add(w["key"])
        path = report_path(w["key"], root=root)
        want = render_week_report(w, note_cache=note_cache)
        try:
            got = read_text(path)
        except OSError:
            errors.append("缺少周报: %s" % os.path.relpath(path, root))
            continue
        if got != want:
            errors.append("周报内容与数据不一致: %s" % os.path.relpath(path, root))
    idx = index_path(root=root)
    want_idx = render_index(weeks)
    try:
        got_idx = read_text(idx)
        if got_idx != want_idx:
            errors.append("总览与数据不一致: %s" % os.path.relpath(idx, root))
    except OSError:
        errors.append("缺少周报总览: %s" % os.path.relpath(idx, root))
    rep_dir = os.path.join(root, "reports")
    if os.path.isdir(rep_dir):
        for fn in sorted(os.listdir(rep_dir)):
            m = re.match(r"^XR-Weekly-Report-(\d{4}-W\d{2})\.md$", fn)
            if m and m.group(1) not in expected_keys:
                errors.append("存在过期周报（无对应数据周）: reports/%s" % fn)
    return errors
