# -*- coding: utf-8 -*-
"""paths.py —— 仓库路径与文本读取的唯一实现（B1/B2）。

为什么集中：全库曾有一千余处以相对路径直接打开数据文件，因此只能从仓库根运行；
且读写编码/换行各写各的（utf-8-sig 与 utf-8 混用、CRLF 未归一）。
本模块只做两件事：定位仓库根、按统一口径读文本。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read_text(path):
    """读文本：容忍 BOM（utf-8-sig）、非法字节替换、CRLF 归一为 LF。

    与旧 script 内联实现逐字等价（build_frontend.read_text 原样搬入）。
    """
    with io.open(path, "rb") as f:
        return f.read().decode("utf-8-sig", "replace").replace("\r\n", "\n")


def data(*parts):
    return os.path.join(ROOT, "data", *parts)


def papers(*parts):
    return os.path.join(ROOT, "papers", *parts)


def reports(*parts):
    return os.path.join(ROOT, "reports", *parts)
