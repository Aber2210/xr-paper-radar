# -*- coding: utf-8 -*-
"""周报聚合与渲染回归测试（scripts/lib/weekly.py）。"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from lib import weekly  # noqa: E402


def paper(pid, value, grade="A", l1="三维表征与渲染", **kw):
    base = {"id": pid, "title": "T " + pid, "title_zh": "论文 " + pid, "l1": l1, "l2": "",
            "value": value, "grade": grade, "scores": {"IMP": 4, "NOV": 4, "TEC": 4, "EXP": 4,
                                                        "PER": 4, "TRL": 3, "REP": 3},
            "evidence": "FULL", "level": "L0", "top10": False, "flags": [],
            "grade_note": "", "gist": "", "recall": "KW", "batch": "2026-12-18",
            "is_backfill": False, "in_registry": True}
    base.update(kw)
    return base


class WeekMath(unittest.TestCase):
    def test_iso_week_and_bounds(self):
        self.assertEqual(weekly.iso_week("2026-12-18"), "2026-W51")
        self.assertEqual(weekly.iso_week("2026-09-20"), "2026-W38")
        self.assertEqual(weekly.week_bounds("2026-W51"), ("2026-12-14", "2026-12-20"))
        self.assertEqual(weekly.week_bounds("2026-W38"), ("2026-09-14", "2026-09-20"))
        with self.assertRaises(ValueError):
            weekly.week_bounds("2026-51")

    def test_batch_run_date(self):
        self.assertEqual(weekly.batch_run_date("2026-12-18"), "2026-12-18")
        self.assertEqual(weekly.batch_run_date("backfill-1218", main_dates=["2026-12-18"]), "2026-12-18")
        # 跨年：同年主批目录决定年份；无主批目录时用 default_year
        self.assertEqual(weekly.batch_run_date("backfill-0104", main_dates=["2027-01-04"]), "2027-01-04")
        self.assertEqual(weekly.batch_run_date("backfill-0104", default_year=2027), "2027-01-04")
        self.assertEqual(weekly.batch_run_date("backfill-1012-1015"), "2026-10-17")
        self.assertEqual(weekly.batch_run_date("backfill-2603-2609"), "2026-10-08")
        self.assertIsNone(weekly.batch_run_date("backfill-xxxx"))


class AggregateSynthetic(unittest.TestCase):
    def _days(self):
        d1 = {"key": "2026-12-17", "run_date": "2026-12-17", "is_backfill": False,
              "papers": [paper("2612.00001", 4.6, "S", batch="2026-12-17"),
                         paper("2612.00002", 3.8, "A", batch="2026-12-17")]}
        d2 = {"key": "backfill-1217", "run_date": "2026-12-17", "is_backfill": True,
              "papers": [paper("2612.00003", 4.3, "A", batch="backfill-1217",
                               is_backfill=True)]}
        d3 = {"key": "2026-12-18", "run_date": "2026-12-18", "is_backfill": False,
              "papers": [paper("2612.00002", 3.8, "A", batch="2026-12-18"),  # 周内去重（保留首见）
                         paper("2612.00004", 4.1, "A", batch="2026-12-18")]}
        d4 = {"key": "2026-12-14", "run_date": "2026-12-14", "is_backfill": False, "papers": []}
        return [d1, d2, d3, d4]

    def test_week_aggregation(self):
        reg = [{"id": "arXiv:" + p, "batch": "2026-12-17", "l1": "三维表征与渲染"}
               for p in ("2612.00001", "2612.00002")]
        weeks = weekly.aggregate_weeks(self._days(), registry=reg, today="2026-12-18")
        self.assertEqual(len(weeks), 1)
        w = weeks[0]
        self.assertEqual(w["key"], "2026-W51")
        self.assertEqual(w["count"], 4)          # 5 条去重 1 条
        self.assertEqual(w["main_count"], 3)
        self.assertEqual(w["bf_count"], 1)
        self.assertEqual(w["main_days_n"], 3)    # 12-17 / 12-18 / 12-14(状态日)
        self.assertEqual(w["bf_days_n"], 1)
        self.assertEqual(w["active_main_days"], 2)
        self.assertEqual(w["status_days"], 1)
        self.assertEqual(w["grades"], {"S": 1, "A": 3, "B": 0, "C": 0})
        self.assertEqual(w["avg"], round((4.6 + 3.8 + 4.3 + 4.1) / 4, 3))
        self.assertEqual(w["max"], 4.6)
        self.assertEqual([p["id"] for p in w["s_papers"]], ["2612.00001"])
        self.assertTrue(w["in_progress"])
        self.assertTrue(any("首周" in h for h in w["highlights"]))
        self.assertIsNotNone(w["registry_diff"])  # 合成 registry 不完整 → 如实记差异
        hero = weekly.slim_week(w)
        self.assertEqual(hero["sIds"], ["2612.00001"])
        self.assertEqual(hero["days"][0]["run_date"], "2026-12-14")
        self.assertNotIn("papers", hero)
        self.assertEqual(hero["top"][0]["id"], "2612.00001")

    def test_prev_week_and_archived(self):
        days = self._days()
        days.append({"key": "2026-12-11", "run_date": "2026-12-11", "is_backfill": False,
                     "papers": [paper("2612.00000", 3.0, "B", batch="2026-12-11")]})
        weeks = weekly.aggregate_weeks(days, registry=[], today="2026-12-18")
        self.assertEqual([w["key"] for w in weeks], ["2026-W50", "2026-W51"])
        self.assertFalse(weeks[0]["in_progress"])
        self.assertIn("环比 2026-W50", weeks[1]["highlights"][-1])
        # 当前周结束后自动转归档
        later = weekly.aggregate_weeks(days, registry=[], today="2026-12-21")
        self.assertFalse(later[1]["in_progress"])


class RenderAndSync(unittest.TestCase):
    def test_report_sections_and_backfill(self):
        days = AggregateSynthetic()._days()
        weeks = weekly.aggregate_weeks(days, registry=[], today="2026-12-18")
        md = weekly.render_week_report(weeks[0])
        for heading in ("## 一、本周概览", "## 二、本周 Top10", "## 三、本周亮点",
                        "## 四、赛道分布", "## 五、分日批次明细", "## 六、backfill 单列",
                        "## 七、口径与数据核验"):
            self.assertIn(heading, md)
        self.assertIn("进行中", md)
        self.assertIn("2612.00003", md)
        self.assertIn("backfill", md)
        idx = weekly.render_index(weeks)
        self.assertIn("XR-Weekly-Report-2026-W51.md", idx)
        self.assertIn("进行中", idx)

    def test_sync_and_check(self):
        days = AggregateSynthetic()._days()
        weeks = weekly.aggregate_weeks(days, registry=[], today="2026-12-18")
        with tempfile.TemporaryDirectory() as tmp:
            changed = weekly.sync_reports(weeks, root=tmp)
            self.assertEqual(len(changed), 2)  # 周报 + 总览
            self.assertEqual(weekly.check_reports(weeks, root=tmp), [])
            again = weekly.sync_reports(weeks, root=tmp)
            self.assertEqual(again, [])        # 幂等：内容未变不写盘
            p = weekly.report_path("2026-W51", root=tmp)
            with open(p, "a", encoding="utf-8") as f:
                f.write("\nTAMPER\n")
            errs = weekly.check_reports(weeks, root=tmp)
            self.assertTrue(any("不一致" in e for e in errs))
            os.remove(p)
            errs = weekly.check_reports(weeks, root=tmp)
            self.assertTrue(any("缺少周报" in e for e in errs))


class RealDataInvariants(unittest.TestCase):
    """真实数据不变量：只验结构/守恒，不写死会随新批增长的计数。"""

    def test_real_weeks(self):
        weeks = weekly.compute_weeks()
        self.assertGreaterEqual(len(weeks), 14)
        self.assertEqual(weeks[0]["key"], "2026-W38")
        keys = [w["key"] for w in weeks]
        self.assertEqual(keys, sorted(set(keys)))
        days = weekly.load_days()
        # 周报篇数 = 各日表解析条目之和（周内按 id 去重不改变现有数据；跨周重复各自计）
        self.assertEqual(sum(w["count"] for w in weeks), sum(len(d["papers"]) for d in days))
        for w in weeks:
            self.assertRegex(w["key"], r"^\d{4}-W\d{2}$")
            self.assertEqual(w["main_count"] + w["bf_count"], w["count"])
            self.assertGreaterEqual(w["main_days_n"], 0)
            for d in w["days"]:
                self.assertIn(d["key"], [x["key"] for x in days])
        # 报告与数据一致（每日流水线 build_frontend 会同步；测试给出明确修复命令）
        errs = weekly.check_reports(weeks)
        self.assertEqual(errs, [], "先运行 python scripts/build_weekly.py 刷新周报：%s" % errs[:3])
        # backfill 永不记 S：任何 backfill 论文 grade 不应是 S
        for w in weeks:
            for p in w["bf_papers"]:
                self.assertNotEqual(p["grade"], "S", p["id"])


if __name__ == "__main__":
    unittest.main()
