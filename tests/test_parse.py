# -*- coding: utf-8 -*-
"""解析层回归测试（B1）。

覆盖两件事：
  1. 合成样本的边界行为（分节归类、非 XR 剔除、全量节只收 ✅、无表头跳过）；
  2. 真实数据的不变量（每天的表都能解析出条目、id 形态合法、笔记有分节）。

运行：python -m unittest discover -s tests -v
"""
import os
import re
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from lib.config import NONXR  # noqa: E402
from lib.parse import base_id, parse_daily_table, parse_note, split_label  # noqa: E402

HDR = ("| # | arXiv | 标题 | 赛道 | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 等级 | 新入馆 | 证据 |\n"
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")


def row(rank, pid, title, track, value, grade, newmark="", scores="5 | 4 | 4 | 4 | 4 | 3 | 3"):
    return "| %d | %s | %s | %s | %s | %.2f | %s | %s | FULL |\n" % (
        rank, pid, title, track, scores, value, grade, newmark)


class BaseId(unittest.TestCase):
    def test_variants(self):
        self.assertEqual(base_id("arXiv:2612.12345"), "2612.12345")
        self.assertEqual(base_id("arXiv:2612.12345v2"), "2612.12345")
        self.assertEqual(base_id("2612.12345v3"), "2612.12345")


class SplitLabel(unittest.TestCase):
    """批次标题切分：结论上卡头、说明进悬浮层（B4 卡片重设计）。"""

    def test_full(self):
        d, h, t = split_label("2026-12-15 · 12-14 周一合并公告批次（39 篇 · 0 S，门① 0.500）")
        self.assertEqual((d, h, t), ("2026-12-15", "12-14 周一合并公告批次", "39 篇 · 0 S，门① 0.500"))

    def test_no_parens(self):
        self.assertEqual(split_label("2026-09-20 · 基线建库"), ("2026-09-20", "基线建库", ""))

    def test_bare_date(self):
        self.assertEqual(split_label("2026-09-21"), ("2026-09-21", "", ""))

    def test_backfill_without_date(self):
        d, h, _t = split_label("backfill · 11-03 公告 RSS 混入旧稿再公告")
        self.assertEqual(d, "")
        self.assertIn("backfill", h)


class DailyTableSynthetic(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def _write(self, text):
        p = os.path.join(self.tmp, "7dim-table.md")
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        return p

    def test_sections_and_nonxr(self):
        text = ("> 拉取窗口：2026-12-12 00:00 ~ 23:59 UTC\n\n"
                "## Top10（当日新入选）\n\n" + HDR +
                row(1, "2612.00001", "⭐ Top10 论文甲", "三维表征与渲染", 4.30, "A", "✅新") +
                "\n## 其余 XR\n\n" + HDR +
                row(2, "2612.00002", "论文乙", NONXR, 2.90, "C") +
                row(3, "2612.00003", "论文丙", "空间感知与建图定位", 3.50, "B"))
        path = self._write(text)
        idx = {"2612.00001": {"track": "三维表征与渲染"},
               "2612.00002": {"track": NONXR},
               "2612.00003": {"track": "空间感知与建图定位"}}
        window, xr, refs = parse_daily_table(path, idx)
        self.assertEqual(window, "2026-12-12 00:00 ~ 23:59 UTC")
        ids = [r["id"] for r in xr]
        self.assertEqual(ids, ["2612.00001", "2612.00003"])   # 非 XR 被正常收录后按 registry 剔除
        self.assertEqual(refs, [])
        self.assertEqual(xr[0]["rank"], 1)
        self.assertEqual(xr[0]["value"], 4.30)
        self.assertEqual(xr[0]["grade"], "A")
        self.assertEqual(xr[0]["top10Mark"], True)
        self.assertEqual(xr[0]["title_zh"], "论文甲")   # Top10 标记从标题剥离

    def test_full_section_only_takes_new_mark(self):
        text = ("## 全量命中（含往期）\n\n" + HDR +
                row(1, "2612.00010", "新稿", "三维表征与渲染", 3.90, "A", "✅新") +
                row(2, "2612.00011", "旧稿", "三维表征与渲染", 3.80, "A"))
        idx = {"2612.00010": {"track": "三维表征与渲染"}, "2612.00011": {"track": "三维表征与渲染"}}
        _w, xr, _r = parse_daily_table(self._write(text), idx)
        self.assertEqual([r["id"] for r in xr], ["2612.00010"])

    def test_ref_table_goes_to_refs(self):
        text = ("## 最新前沿参考（非当日新拉取）\n\n" + HDR +
                row(1, "2612.00020", "前沿", "三维表征与渲染", 4.10, "A"))
        idx = {"2612.00020": {"track": "三维表征与渲染"}}
        _w, xr, refs = parse_daily_table(self._write(text), idx)
        self.assertEqual(xr, [])
        self.assertEqual([r["id"] for r in refs], ["2612.00020"])

    def test_no_header_section_is_skipped(self):
        text = "## 说明\n\n这里没有表格。\n\n## Top10\n\n" + HDR + row(1, "2612.00030", "甲", "x", 3.00, "B")
        idx = {"2612.00030": {"track": "x"}}
        _w, xr, _r = parse_daily_table(self._write(text), idx)
        self.assertEqual(len(xr), 1)


class NoteParse(unittest.TestCase):
    def test_frontmatter_and_sections(self):
        text = ("---\n"
                "id: arXiv:2612.00001\n"
                "title: English Title\n"
                "title_zh: 中文标题\n"
                "track: 三维表征与渲染\n"
                "l1: 三维表征与渲染\n"
                "l2: 场景表示与重建质量\n"
                "l2_conf: high\n"
                "date: 2026-12-12\n"
                "grade: A\n"
                "value: 4.3\n"
                "evidence: FULL\n"
                "tags: [甲, 乙]\n"
                "---\n\n"
                "## 一句话结论\n\n结论文本。\n\n## 方法\n\n方法文本。\n")
        d = tempfile.mkdtemp()
        p = os.path.join(d, "2612.00001__demo.md")
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        n = parse_note(p, {}, lambda _p: "https://example.invalid/note.md")
        self.assertEqual(n["id"], "2612.00001")
        self.assertEqual(n["title_zh"], "中文标题")
        self.assertEqual(n["track"], "三维表征与渲染")
        self.assertEqual(n["l2"], "场景表示与重建质量")
        self.assertAlmostEqual(n["value"], 4.3)
        self.assertEqual(n["tags"], ["甲", "乙"])
        self.assertEqual([s["h"] for s in n["sections"]], ["一句话结论", "方法"])
        self.assertEqual(n["file"], "https://example.invalid/note.md")


class RealDataInvariants(unittest.TestCase):
    """真实数据的不变量：每天的表都能解析、id 形态合法。"""

    def test_all_daily_tables_parse(self):
        import glob
        paths = sorted(glob.glob(os.path.join(ROOT, "papers", "daily", "*", "7dim-table.md")))
        self.assertGreater(len(paths), 50, "样本太少，可能路径变了")
        total = 0
        for p in paths:
            _w, xr, refs = parse_daily_table(p, {})
            for r in xr + refs:
                self.assertRegex(r["id"], r"^\d{4}\.\d{4,5}$", "%s 里的 id 形态异常" % p)
                total += 1
        self.assertGreater(total, 500)

    def test_all_notes_parse(self):
        import glob
        paths = sorted(glob.glob(os.path.join(ROOT, "papers", "notes", "*.md")))
        self.assertGreater(len(paths), 1000)
        for p in paths:
            n = parse_note(p, {}, lambda _p: "")
            self.assertRegex(n["id"], r"^\d{4}\.\d{4,5}$", "%s 的 id 解析异常" % p)
            self.assertTrue(n["sections"], "%s 没有解析出任何 ## 分节" % p)


if __name__ == "__main__":
    unittest.main()
