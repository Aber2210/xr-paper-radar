"""2026-12-13 门③ 现算（状态日：today_max 为 N/A，仅记录基线口径）。

口径：date ∈ [今天-30天, 今天) 的半开区间；按 batch 剔除本次运行追加的批次（本日为状态日，无追加批次）。
"""
import json, datetime

TODAY = datetime.date(2026, 12, 13)
LO = TODAY - datetime.timedelta(days=30)
EXCL_BATCHES = {"2026-12-13"}

rows = []
for line in open("papers/library/registry.jsonl", encoding="utf-8"):
    if not line.strip():
        continue
    d = json.loads(line)
    try:
        dt = datetime.date.fromisoformat(d.get("date", ""))
    except Exception:
        continue
    if not (LO <= dt < TODAY):
        continue
    if d.get("batch") in EXCL_BATCHES:
        continue
    try:
        v = float(d.get("value"))
    except (TypeError, ValueError):
        continue
    rows.append((d["id"], v, d.get("date"), d.get("batch")))

rows.sort(key=lambda r: (-r[1], r[0]))
top10 = rows[:10]
mean = round(sum(r[1] for r in top10) / len(top10), 3)
out = {
    "date": "2026-12-13",
    "today_max": None,
    "status_day": True,
    "gate3": {
        "today_max": None,
        "base": mean,
        "top10_mean": mean,
        "margin": None,
        "heavy_day_raw": None,
        "blockbuster": False,
        "s_awarded": False,
        "window_lo": LO.isoformat(),
        "window_hi": TODAY.isoformat(),
        "window_n": len(rows),
        "in_window": len(rows),
        "top10_lib": [[r[0], r[1], r[2]] for r in top10],
        "window_excludes_today": True,
        "window_excludes_this_run_batches": True,
        "this_run_batches_excluded": sorted(EXCL_BATCHES),
        "note": "状态日无新稿，today_max 与 margin 不适用；基线仅作留痕，供下一真实批对照。",
    },
}
json.dump(out, open("data/gates_1213.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("window [%s, %s) n=%d" % (LO, TODAY, len(rows)))
print("top10 mean =", mean)
for r in top10:
    print("  ", r)
print("WROTE data/gates_1213.json")
