# -*- coding: utf-8 -*-
"""export_overrides.py —— 把 registry 里已人工裁决的 l1/l2 导出为 data/track_override.json

为什么必须做：`migrate_tracks.py` 的 OVERRIDE 是硬编码的 50 条，而 registry 里有 277 条
`l2_conf=manual`。两者相差 227 条 —— 直接跑 `--apply` 会把这 227 条人工裁决**按规则重算覆盖**。
本脚本把现状固化成文件，供脚本加载，使 apply 变为幂等安全。

用法：
    python scripts/export_overrides.py            # dry-run，只报数
    python scripts/export_overrides.py --write
"""
import argparse
import io
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
OUT = "data/track_override.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    rows = [json.loads(l) for l in open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
    man = {}
    for r in rows:
        if r.get("l2_conf") == "manual" and r.get("l1") and r.get("l2"):
            man[r["id"].replace("arXiv:", "")] = [r["l1"], r["l2"]]

    old = {}
    if os.path.exists(OUT):
        old = json.load(io.open(OUT, encoding="utf-8"))

    print("registry 人工裁决 %d 条；既有 override 文件 %d 条" % (len(man), len(old)))
    diff = [k for k in man if k in old and old[k] != man[k]]
    print("与文件冲突（以 registry 为准）: %d %s" % (len(diff), diff[:3]))

    if not args.write:
        print("[dry-run] 加 --write 落盘")
        return 0
    json.dump(man, io.open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print("已写 %s（%d 条）" % (OUT, len(man)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
