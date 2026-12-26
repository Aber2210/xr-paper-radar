# -*- coding: utf-8 -*-
"""io_utils.py —— 写盘与逐行读取的唯一实现（B2）。

为什么必须唯一（对应 §11「禁止复制语义」）：
  * 全库 1,019 处 `open(..., "w")`，其中仅 3 处是「临时文件 + os.replace」；
    中断即留下半截文件。写到一半的笔记会让 parse_note 静默截断章节。
  * 读 registry 的 264 个脚本里 263 个裸调 json.loads：一行坏，全体崩在启动阶段，
    看起来像「数据全丢」。本模块把坏行降级为「报行号 + 跳过」。

约定：
  * write_text_atomic / write_json_atomic：先写同目录临时文件 → flush+fsync → os.replace；
    失败时清理临时文件，不留残骸。
  * read_jsonl：返回 (rows, errors)；errors 为 [(行号, 原因)]，行号从 1 开始。
  * 所有函数不修改入参，不依赖当前工作目录。
"""
import io
import json
import os
import tempfile


def write_text_atomic(path, text, encoding="utf-8", newline="\n"):
    """原子写文本：临时文件 + fsync + os.replace。"""
    d = os.path.dirname(os.path.abspath(path)) or "."
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".tmp-", suffix=".part")
    try:
        with os.fdopen(fd, "w", encoding=encoding, newline=newline) as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def write_json_atomic(path, obj, indent=1, ensure_ascii=False):
    text = json.dumps(obj, ensure_ascii=ensure_ascii, indent=indent) + "\n"
    write_text_atomic(path, text)


def dump_json(path, obj, indent=1):
    """别名：语义同 write_json_atomic，供从旧写法机械替换。"""
    write_json_atomic(path, obj, indent=indent)


def read_jsonl(path, encoding="utf-8"):
    """逐行解析 JSONL。坏行不抛异常，收集到 errors 里。

    返回 (rows, errors)，errors 元素为 (lineno, "原因")，lineno 从 1 开始。
    调用方要区分「真的 0 条」与「读坏了」时，检查 errors 即可。
    """
    rows, errors = [], []
    try:
        f = io.open(path, encoding=encoding, errors="replace")
    except OSError as e:
        return [], [(0, "open failed: %s" % e)]
    with f:
        for i, line in enumerate(f, 1):
            s = line.strip()
            if not s:
                continue
            try:
                rows.append(json.loads(s))
            except ValueError as e:
                errors.append((i, str(e)[:120]))
    return rows, errors


def file_eol(path):
    """返回文件现有行尾："\\r\\n" 或 "\\n"；文件不存在返回 "\\n"。"""
    try:
        with io.open(path, "rb") as f:
            raw = f.read(65536)
    except OSError:
        return "\n"
    return "\r\n" if raw.count(b"\r\n") > 0 else "\n"
