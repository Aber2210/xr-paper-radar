# -*- coding: utf-8 -*-
"""finalize_status_1207.py —— 用实测发布数据替换 STATUS.md 的 @@PUBLISH@@ 占位。"""
import io

P = "STATUS.md"
s = io.open(P, encoding="utf-8").read()
assert s.count("@@PUBLISH@@") == 1
line = ("**✅ 已实推并核验（单次推送）**：commit `220fbe5` → 增量推送 **27 blob**（未变 3,276 / 删除 0 / 远端 3,281 文件）→ main "
        "**`f4c51924`**；push 事件自动生成 run **`47686641640`** → **success**（首发即成功，未复现 O-14）；线上 **200 / 10,442,201 bytes**、"
        "含 `const DATA`、LF 归一化 md5 **`bf37e877…`** 与本地 **byte-equal**；线上 DATA **1700/1287/98**、12-07 卡 `count=0` + `refPapers=74`")
s = s.replace("@@PUBLISH@@", line, 1)
io.open(P, "w", encoding="utf-8").write(s)
print("ok", len(s), "leftover:", s.count("@@PUBLISH@@"))
