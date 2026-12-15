# -*- coding: utf-8 -*-
"""数据层回归测试（B2）：原子写、逐行容错、台账追加语义。

对应的两种历史故障：
  * 「registry 末行被截断 → 263 个脚本一起崩」→ read_jsonl 必须报行号而不是抛
  * 「写一半中断留下半截文件」→ write_text_atomic 必须不留残骸

运行：python -m unittest discover -s tests -v
"""
import io
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from lib.io_utils import file_eol, read_jsonl, write_json_atomic, write_text_atomic  # noqa: E402
from lib.registry import append_records, index_by_base_id  # noqa: E402


class TmpDir(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def path(self, name):
        return os.path.join(self.d, name)


class ReadJsonl(TmpDir):
    def test_truncated_last_line_is_reported_not_raised(self):
        p = self.path("x.jsonl")
        with io.open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write('{"id": "a"}\n{"id": "b"}\n{"id": "c"}\n{"id": "d", "ti')
        rows, errors = read_jsonl(p)
        self.assertEqual([r["id"] for r in rows], ["a", "b", "c"])
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0][0], 4)          # 行号从 1 开始，指向被截断的末行

    def test_missing_file(self):
        rows, errors = read_jsonl(self.path("nope.jsonl"))
        self.assertEqual(rows, [])
        self.assertEqual(len(errors), 1)

    def test_blank_lines_ignored(self):
        p = self.path("y.jsonl")
        with io.open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write('{"id": "a"}\n\n\n{"id": "b"}\n')
        rows, errors = read_jsonl(p)
        self.assertEqual(len(rows), 2)
        self.assertEqual(errors, [])


class AtomicWrite(TmpDir):
    def test_text_roundtrip_and_no_leftover(self):
        p = self.path("a.txt")
        write_text_atomic(p, "第一行\n第二行\n")
        with io.open(p, encoding="utf-8") as f:
            self.assertEqual(f.read(), "第一行\n第二行\n")
        leftovers = [x for x in os.listdir(self.d) if x != "a.txt"]
        self.assertEqual(leftovers, [], "临时文件未清理: %s" % leftovers)

    def test_overwrites_existing(self):
        p = self.path("b.txt")
        write_text_atomic(p, "old\n")
        write_text_atomic(p, "new\n")
        with io.open(p, encoding="utf-8") as f:
            self.assertEqual(f.read(), "new\n")

    def test_json_atomic(self):
        p = self.path("c.json")
        write_json_atomic(p, {"中文": [1, 2, 3]})
        with io.open(p, encoding="utf-8") as f:
            self.assertEqual(json.load(f), {"中文": [1, 2, 3]})

    def test_crlf_preserved_for_jsonl_append(self):
        p = self.path("r.jsonl")
        with io.open(p, "wb") as f:
            f.write(b'{"id": "arXiv:2612.00001", "grade": "A"}\r\n')
        write_text_atomic(p, '{"id": "2"}\n', newline=file_eol(p))
        with io.open(p, "rb") as f:
            self.assertIn(b"\r\n", f.read())


class AppendRecords(TmpDir):
    def _seed(self, crlf=False):
        p = self.path("reg.jsonl")
        eol = "\r\n" if crlf else "\n"
        with io.open(p, "wb") as f:
            f.write(('{"id": "arXiv:2612.00001", "grade": "A"}' + eol +
                     '{"id": "arXiv:2612.00002", "grade": "B"}' + eol).encode("utf-8"))
        return p

    def test_adds_only_new(self):
        p = self._seed()
        recs = [
            {"id": "arXiv:2612.00001", "grade": "A"},            # 已在库 → 跳过
            {"id": "arXiv:2612.00003", "grade": "C", "grade_note": "说明"},  # 新增
        ]
        self.assertEqual(append_records(recs, path=p), 1)
        rows, errors = read_jsonl(p)
        self.assertEqual(errors, [])
        self.assertEqual([r["id"].split(":")[-1] for r in rows], ["2612.00001", "2612.00002", "2612.00003"])
        self.assertEqual(rows[-1]["grade_note"], "说明")

    def test_idempotent(self):
        p = self._seed()
        recs = [{"id": "2612.00003", "grade": "C"}]
        self.assertEqual(append_records(recs, path=p), 1)
        self.assertEqual(append_records(recs, path=p), 0)        # 第二次不重复追加

    def test_base_id_versions_dedupe(self):
        p = self._seed()
        self.assertEqual(append_records([{"id": "arXiv:2612.00001v2", "grade": "A"}], path=p), 0)

    def test_preserves_original_lines_and_eol(self):
        p = self._seed(crlf=True)
        append_records([{"id": "arXiv:2612.00009", "grade": "C"}], path=p)
        with io.open(p, "rb") as f:
            raw = f.read()
        self.assertTrue(raw.startswith(b'{"id": "arXiv:2612.00001", "grade": "A"}\r\n'))  # 既有行原文未变
        self.assertEqual(raw.count(b"\r\n"), raw.count(b"\n"))                              # 全文件 CRLF
        self.assertNotIn(b"\n\n", raw)


class IndexByBaseId(unittest.TestCase):
    def test_index_and_duplicate_first_wins(self):
        rows = [{"id": "arXiv:2612.00001", "grade": "A"},
                {"id": "2612.00001v2", "grade": "X"},
                {"id": "arXiv:2612.00002", "grade": "B"}]
        idx = index_by_base_id(rows)
        self.assertEqual(set(idx), {"2612.00001", "2612.00002"})
        self.assertEqual(idx["2612.00001"]["grade"], "A")


if __name__ == "__main__":
    unittest.main()
