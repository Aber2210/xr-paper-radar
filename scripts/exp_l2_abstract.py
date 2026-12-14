# -*- coding: utf-8 -*-
"""exp_l2_abstract.py —— 用「人工裁决过的 289 条」当金标准，测试加入摘要能否降低 L2 判错

不写任何数据；只测三种输入口径的共识率：
  T   = 标题 + 笔记一句话结论（现行）
  A   = 标题 + arXiv 摘要
  T+A = 标题 + 笔记 + 摘要
方法：临时把该 id 从 OVERRIDE 摘掉再 classify（否则直接返回 manual），比完恢复。
"""
import glob
import io
import json
import os
import sys

os.chdir(r"D:/Agent/WorkBuddy/Research")
sys.path.insert(0, "scripts")
import migrate_tracks as mt


def build_abstracts():
    idx = {}
    for p in glob.glob("data/raw/*.jsonl"):
        try:
            for line in io.open(p, encoding="utf-8", errors="replace"):
                line = line.strip()
                if not line:
                    continue
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                aid = (d.get("base_id") or d.get("arxiv_id") or "").replace("arXiv:", "")
                ab = (d.get("abstract") or "").strip()
                if aid and ab and aid not in idx:
                    idx[aid] = ab
        except Exception:
            continue
    return idx


def main():
    rows = [json.loads(l) for l in io.open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
    truth = {r["id"].replace("arXiv:", ""): r.get("l2") for r in rows if r.get("l2_conf") == "manual"}
    absd = build_abstracts()
    notes = mt.load_note_text()
    print("金标准(manual) %d 条；有摘要 %d 条" % (len(truth), sum(1 for k in truth if k in absd)))

    arms = {"T": 0, "A": 0, "T+A": 0, "Tonly": 0}
    covered = {"T": 0, "A": 0, "T+A": 0, "Tonly": 0}
    errs = []
    for r in rows:
        bid = r["id"].replace("arXiv:", "")
        if bid not in truth:
            continue
        note_body, note_tag = notes.get(bid, ("", ""))
        ab = absd.get(bid, "")
        saved = mt.OVERRIDE.pop(bid, None)
        try:
            got_t = mt.classify(r, (note_body, note_tag))["l2"]
            got_to = mt.classify(r, ("", ""))["l2"]
            got_a = mt.classify(r, (ab, ""))["l2"] if ab else None
            got_ta = mt.classify(r, (note_body + " " + ab, note_tag))["l2"] if ab else None
        finally:
            if saved:
                mt.OVERRIDE[bid] = saved
        for k, v in (("T", got_t), ("A", got_a), ("T+A", got_ta), ("Tonly", got_to)):
            if v is None:
                continue
            covered[k] += 1
            if v == truth[bid]:
                arms[k] += 1
        if got_ta and got_ta != truth[bid]:
            errs.append((bid, truth[bid], got_t, got_ta))

    for k in ("T", "A", "T+A", "Tonly"):
        n = covered[k]
        print("  %-4s 共识 %3d / %3d = %.1f%%" % (k, arms[k], n, 100.0 * arms[k] / max(1, n)))
    print("\nT+A 仍错（真值 / T / T+A）前 12：")
    for e in errs[:12]:
        print("   %s  %s  | T=%s | T+A=%s" % e)
    print("T+A 仍错合计 %d" % len(errs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
