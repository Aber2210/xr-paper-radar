# -*- coding: utf-8 -*-
"""2026-12-17 收尾：把文档回填推送（4b1569b -> dc20f9f9）记入 STATUS.md 与总索引口径。"""
from pathlib import Path

P = Path(r"D:/Agent/WorkBuddy/Research/STATUS.md")
text = P.read_text(encoding="utf-8")
assert "dc20f9f9" not in text, "already patched"

# 1) 当前库况行补记文档回填推送
anchor = "详见 `reports/XR-Daily-Report-2026-12-17.md` 与 `papers/daily/2026-12-17/run_log.md`）"
assert text.count(anchor) == 1, text.count(anchor)
add = "；文档回填推送 commit `4b1569b` → 远端 main `dc20f9f9`（增量 10 blob、CI `49882520932` success、Deploy Pages `49882520923` success，页面未变）"
text = text.replace(anchor, anchor[:-1] + add + "）")

# 2) 勾选段末尾补一行
lines = text.split("\n")
idx = None
for i, ln in enumerate(lines):
    if ln.startswith("- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj`"):
        idx = i
        break
assert idx is not None, "channel3 checkbox not found"
new_line = ("- [x] 文档回填推送：commit `4b1569b`（STATUS/报告/run_log 回填 + 发布核验脚本）→ `push_to_github.py --incremental` 增量 10 blob → main `dc20f9f9` "
            "→ CI run `49882520932` success、Deploy Pages run `49882520923` success；`web/xr-paper-hub.html` 未入库（`.gitignore`），线上 DATA 仍 2224/1757/110")
assert lines[idx + 1].strip() == "", "expected blank line after channel3 item"
lines.insert(idx + 1, new_line)
P.write_text("\n".join(lines), encoding="utf-8")
print("STATUS patched, lines", len(lines))
