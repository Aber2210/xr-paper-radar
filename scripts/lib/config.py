# -*- coding: utf-8 -*-
"""config.py —— 跨脚本共用的口径常量（B1）。

只放**纯常量**，不放逻辑；档位判定仍在 grade_caliber.assign_grade()。
"""

# 非 XR 留存标记：全库统一用这一个字符串，禁止各处再造字面量
NONXR = "—（非 XR）"

# 7 维与固定权重（跨日可比的前提）
DIMS = ["IMP", "NOV", "TEC", "EXP", "PER", "TRL", "REP"]
WEIGHTS = {"IMP": .20, "NOV": .20, "TEC": .15, "EXP": .15, "PER": .15, "TRL": .08, "REP": .07}
