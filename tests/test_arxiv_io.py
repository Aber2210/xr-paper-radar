# -*- coding: utf-8 -*-
"""抓取语义回归测试（B2）。

钉住两条会「悄悄分叉」的行为：
  * 4xx 不重试（库内 55 份副本里只有 3 份做对）
  * 5xx / 网络错误才指数退避
"""
import os
import sys
import unittest
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from lib.arxiv_io import FetchError, get  # noqa: E402


def http_error(url, code):
    return urllib.error.HTTPError(url, code, "err", {}, None)


class FakeOpener:
    def __init__(self, script):
        self.script = list(script)
        self.calls = []

    def __call__(self, url, timeout):
        self.calls.append((url, timeout))
        item = self.script.pop(0) if self.script else "ok"
        if isinstance(item, Exception):
            raise item
        return item


class GetSemantics(unittest.TestCase):
    def test_success_first_try(self):
        op = FakeOpener(["hello"])
        self.assertEqual(get("http://x", opener=op, sleep=lambda s: None), "hello")
        self.assertEqual(len(op.calls), 1)

    def test_4xx_not_retried(self):
        op = FakeOpener([http_error("http://x", 404), "should-not-reach"])
        with self.assertRaises(FetchError) as cm:
            get("http://x", opener=op, sleep=lambda s: None)
        self.assertEqual(len(op.calls), 1, "404 不该被重试")
        self.assertIn("404", str(cm.exception))

    def test_403_not_retried(self):
        op = FakeOpener([http_error("http://x", 403)])
        with self.assertRaises(FetchError):
            get("http://x", opener=op, sleep=lambda s: None)
        self.assertEqual(len(op.calls), 1)

    def test_5xx_retried_then_ok(self):
        slept = []
        op = FakeOpener([http_error("http://x", 503), http_error("http://x", 502), "ok"])
        self.assertEqual(get("http://x", opener=op, sleep=slept.append), "ok")
        self.assertEqual(len(op.calls), 3)
        self.assertEqual(slept, [5, 10])

    def test_network_error_retried(self):
        slept = []
        op = FakeOpener([TimeoutError("timed out"), "ok"])
        self.assertEqual(get("http://x", opener=op, sleep=slept.append), "ok")
        self.assertEqual(slept, [5])

    def test_exhausted_raises(self):
        slept = []
        op = FakeOpener([TimeoutError("t")] * 3)
        with self.assertRaises(FetchError):
            get("http://x", tries=3, opener=op, sleep=slept.append)
        self.assertEqual(len(op.calls), 3)
        self.assertEqual(slept, [5, 10])          # 最后一次失败后不再 sleep

    def test_backoff_capped(self):
        slept = []
        op = FakeOpener([TimeoutError("t")] * 6)
        with self.assertRaises(FetchError):
            get("http://x", tries=6, backoff=40, max_wait=60, opener=op, sleep=slept.append)
        self.assertTrue(all(s <= 60 for s in slept), slept)
        self.assertEqual(slept[:2], [40, 60])


if __name__ == "__main__":
    unittest.main()
