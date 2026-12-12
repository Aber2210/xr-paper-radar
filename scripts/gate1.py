# -*- coding: utf-8 -*-
"""门① 同质去重 —— 统一口径模块（2026-12-12 定，自 2026-12-13 批起生效）

背景
----
2026-12-12 复核发现门① 存在两个问题：

1. **两侧字段不对等（真实缺陷）**
   旧实现用「新稿 title + gist」对「库内 title + title_zh」。registry 没有
   gist/abstract 字段（2040 条全无），新稿侧多带一段中文评述，token 集合显著更大、
   并集更大，Jaccard 被**系统性压低** → 门① 偏松。
   实测四批（12-09~12-12）：旧口径 max 0.364/0.312/0.333/0.294，
   对等口径 max 0.545/0.417/0.417/0.385，差值 +0.084 ~ +0.181。
   四批判定**零翻转**（全部仍 < 0.62），故改口径无回归。

2. **watch 关注对机制形同虚设**
   0.4 ≤ J < 0.62 的「同质关注对」本应提示人工复核，但旧口径下四批全部为 0。
   对等口径下 12-09 有 4 对、12-10 有 2 对、12-11 有 2 对；经逐对人工判读，
   8 对**无一是同质重复**（最高 0.545 为 SplatStamp 水印 vs 特征编码，任务不同），
   但其中 3 对属高度相关工作，正是 watch 该提示的范畴。

口径定义
--------
symmetric（主判定，自 12-13 起）：两侧均 title + title_zh。registry 侧唯一可对等
    的字段组合；Jaccard 天然要求两侧可比。
legacy（仅对照留痕）：新稿 title + gist vs 库 title + title_zh。保留以便与历史
    报告数字对账，**不参与判定**。

阈值 0.62 不变（对等口径下四批实测最高 0.545，余量 0.075）。
历史批次不回算（grandfather，与 O-9 门③ 历史值政策一致）。

用法
----
    from gate1 import scan_gate1
    g1 = scan_gate1(rows, reg, this_run_batches)
    gates["gate1"] = g1
"""
import json
import re

THRESHOLD = 0.62
WATCH_LO = 0.40

STOP = set("the a an of and for with on in to via from by is are we our this that using based "
           "approach method paper propose proposed results show shows can be as at it its than "
           "which while such not no more most new".split())


def toks(s):
    return {w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(w) > 2 and w not in STOP}


def _scan(rows, reg_pool, make_a):
    """对每篇新稿与库池全体算 Jaccard，取最大值。返回按 J 降序的 (j, id, vs) 列表。"""
    lib = [(r["id"], toks(r.get("title", "") + " " + r.get("title_zh", ""))) for r in reg_pool]
    out = []
    for r in rows:
        a = make_a(r)
        best, bid = 0.0, ""
        for rid, rt in lib:
            if not rt:
                continue
            j = len(a & rt) / len(a | rt) if (a | rt) else 0.0
            if j > best:
                best, bid = j, rid
        out.append((round(best, 3), r["id"], bid))
    out.sort(reverse=True)
    return out


def scan_gate1(rows, reg, this_run_batches, threshold=THRESHOLD):
    """计算门①。

    rows              本批条目，需含 id / title / title_zh / gist
    reg               registry 全量条目
    this_run_batches  本批 batch 值集合，从库池中剔除（重跑幂等）
    """
    this_run = set(this_run_batches or ())
    reg_pool = [r for r in reg if str(r.get("batch") or "") not in this_run]

    pairs = _scan(rows, reg_pool, lambda r: toks(r.get("title", "") + " " + r.get("title_zh", "")))
    legacy = _scan(rows, reg_pool, lambda r: toks(r.get("title", "") + " " + r.get("gist", "")))

    if not pairs:
        raise SystemExit("门① 无可比对新稿")

    top = pairs[0]
    watch = [p for p in pairs if WATCH_LO <= p[0] < threshold]
    return {
        "caliber": "symmetric_title",
        "max_jaccard": top[0],
        "pair": [top[1], top[2]],
        "threshold": threshold,
        "pass": top[0] < threshold,
        "top5": [{"j": p[0], "id": p[1], "vs": p[2]} for p in pairs[:5]],
        "watch_pairs": [{"j": p[0], "id": p[1], "vs": p[2]} for p in watch],
        "watch_n": len(watch),
        "legacy_asymmetric": {
            "max_jaccard": legacy[0][0],
            "pair": [legacy[0][1], legacy[0][2]],
            "note": "新稿 title+gist vs 库 title+title_zh，字段不对等系统性偏松，仅作对账，不参与判定",
        },
        "lib_pool_n": len(reg_pool),
    }


if __name__ == "__main__":
    # 自检：用最近一批真实数据跑双口径，输出对账结果
    import io
    import os
    import sys

    ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    os.chdir(ROOT)
    mmdd = sys.argv[1] if len(sys.argv) > 1 else "1212"
    day = "2026-%s-%s" % (mmdd[:2], mmdd[2:])
    S = json.load(open("data/scores_%s.json" % mmdd, encoding="utf-8"))
    pool = json.load(open("data/cand_%s.json" % mmdd, encoding="utf-8"))
    reg = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
    rows = [{"id": i, "title": pool.get(i, {}).get("title", ""), "title_zh": s["zh"], "gist": s["gist"]}
            for i, s in sorted(S.items())]
    g1 = scan_gate1(rows, reg, {day})
    print(json.dumps(g1, ensure_ascii=False, indent=1))
