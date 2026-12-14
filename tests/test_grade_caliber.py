# -*- coding: utf-8 -*-
"""档位口径的回归测试（B1）。

这是全库唯一「算错了也没有人发现」的地方：grade 决定页面档位筛选、报告表述与
「是否授 S」的对外结论。10 条用例覆盖阈值两侧、险过（heavy_day=False）、
backfill 封顶与参数退化，全部来自 README「档位」段与 grade_caliber 的 docstring。

运行：python -m unittest discover -s tests -v
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from grade_caliber import assign_grade  # noqa: E402


class GradeBoundary(unittest.TestCase):
    """阈值：S≥4.20 且授 S；A 3.60–4.20；B 3.00–3.60；C<3.00。"""

    def test_s_line_needs_award(self):
        # 达到 4.20 但当日未授 S（门③ 未过）→ 一律记 A
        self.assertEqual(assign_grade(4.20, "2026-12-14", False), "A")
        self.assertEqual(assign_grade(4.20, "2026-12-14", True), "S")

    def test_just_below_s_line(self):
        self.assertEqual(assign_grade(4.199, "2026-12-14", True), "A")

    def test_a_line(self):
        self.assertEqual(assign_grade(3.60, "2026-12-14", False), "A")
        self.assertEqual(assign_grade(3.599, "2026-12-14", False), "B")

    def test_b_line(self):
        self.assertEqual(assign_grade(3.00, "2026-12-14", False), "B")
        self.assertEqual(assign_grade(2.999, "2026-12-14", False), "C")

    def test_backfill_never_s(self):
        # 历史补录/旧稿再公告：即使分数与门③ 都满足，最高只记 A
        self.assertEqual(assign_grade(4.80, "backfill-1214", True), "A")
        self.assertEqual(assign_grade(4.80, "backfill-1214", False), "A")

    def test_heavy_day_none_degrades_to_a(self):
        # 不得默认 True：那会让非重磅日凭空出现 S
        self.assertEqual(assign_grade(4.20, "2026-12-14", None), "A")

    def test_accepts_string_value(self):
        self.assertEqual(assign_grade("4.35", "2026-12-14", False), "A")


if __name__ == "__main__":
    unittest.main()
