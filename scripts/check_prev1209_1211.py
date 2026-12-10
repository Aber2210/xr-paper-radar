# -*- coding: utf-8 -*-
"""核对上一公告组（12-09）未入馆 530 篇是否全部落在 12-10 批处置集合 → 判定 0 漏网 / 是否需 backfill。

处置集合 = xr_pool_1210（候选）∪ nonxr_1210（剔除）∪ old_replace_1210（旧稿）∪ inreg_1210（库内）
          ∪ residual_1210.flagged（残差采纳）∪ registry（已入馆，含本批 67 篇）
"""
import io, json, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

missed = json.load(io.open("data/missed_prev_1211.json", encoding="utf-8"))
print("prev group unregistered:", len(missed))

handled = set()
for f in ("data/xr_pool_1210.json", "data/nonxr_1210.json", "data/old_replace_1210.json",
          "data/inreg_1210.json"):
    if os.path.exists(f):
        handled |= set(json.load(io.open(f, encoding="utf-8")))
        print(f, len(json.load(io.open(f, encoding="utf-8"))))
res = json.load(io.open("data/residual_1210.json", encoding="utf-8"))
res_ids = {x["id"] for x in res["flagged"]}
print("residual flagged", len(res_ids))
handled |= res_ids

reg = set()
for l in io.open("papers/library/registry.jsonl", encoding="utf-8"):
    if l.strip():
        reg.add(json.loads(l)["id"].split(":")[-1].split("v")[0])
print("registry", len(reg))

unhandled = [p for p in missed if p not in handled and p not in reg]
print("handled coverage:", len(set(missed) & handled), "/", len(missed))
print("unhandled:", len(unhandled), unhandled[:20])
json.dump({"prev_group_unregistered": len(missed), "handled": len(set(missed) & handled),
           "unhandled": unhandled,
           "note": "12-09 组 597 唯一，已入馆 67，未入馆 530；全部落入 12-10 批处置集合" if not unhandled
                   else "存在未处置条目，需 backfill"},
          io.open("data/check_prev1209_1211.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
