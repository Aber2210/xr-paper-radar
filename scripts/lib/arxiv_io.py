# -*- coding: utf-8 -*-
"""arxiv_io.py —— arXiv 抓取的唯一实现（B2）。

为什么必须唯一（§11「禁止复制语义」的典型例）：
  库内 55 份 `get(url, tries=5)` 副本里，只有 3 份是权威实现（区分 HTTP 状态码），
  其余一律 `except Exception` → 404/403 也被重试 5 次，每个 URL 白等约 2 分钟。
  这类差异不会报错，只会让不同脚本的「抓取结论」悄悄不一致。

语义（与权威实现一致）：
  * 4xx：**不重试**，立即 FetchError（URL 确实不存在，重试没有意义）
  * 5xx / 网络错误 / 超时：指数退避重试，最多 tries 次
  * 返回解码后的文本（utf-8，非法字节替换）

可测试性：`opener` 与 `sleep` 可注入（默认分别是 urllib 与 time.sleep），
单测不需要网络。
"""
import time
import urllib.error
import urllib.request

DEFAULT_UA = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
}


class FetchError(RuntimeError):
    """抓取失败：4xx 直接失败，或重试耗尽。"""


def _urlopen_text(url, timeout):
    req = urllib.request.Request(url, headers=DEFAULT_UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def get(url, tries=5, timeout=90, backoff=5, max_wait=60, opener=None, sleep=time.sleep):
    """抓取 URL 文本；4xx 不重试，5xx/网络错误指数退避。"""
    opener = opener or _urlopen_text
    last = None
    for i in range(tries):
        try:
            return opener(url, timeout)
        except urllib.error.HTTPError as e:
            code = getattr(e, "code", 0)
            if 400 <= code < 500:
                raise FetchError("HTTP %d（4xx 不重试）%s" % (code, url[:90])) from e
            last = e
        except Exception as e:  # 网络层集中收敛：URLError/TimeoutError/OSError 等
            last = e
        if i < tries - 1:
            sleep(min(max_wait, backoff * (2 ** i)))
    raise FetchError("重试 %d 次仍失败：%s（%s）" % (tries, url[:90], last))
