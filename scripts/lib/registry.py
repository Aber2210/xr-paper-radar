# -*- coding: utf-8 -*-
"""registry.py —— 文献库台账的读写唯一实现（B2）。

现状（B2 前）：264 个脚本各自直接打开台账文件逐行解析，
其中 263 个裸调 json.loads；基础 id 归一规则 `.split(":")[-1].split("v")[0]`
在 40+ 处复制。任一处的规则写错，就会出现「同一篇在两个批次里算两篇」。

本模块提供三件事：
  * load_registry()      —— 单次读取 + mtime/size 缓存（同进程内不重复解析）
  * index_by_base_id()   —— 基础 id → 记录；归一规则复用 parse.base_id
  * append_records()     —— 追加写盘：去重 + 原子替换 + 保留原文件行尾

契约：新批次写台账请走 append_records()，记录里可以带 grade_note（旧写入方会丢该字段）。
"""
import io
import json
import os

from lib.io_utils import file_eol, read_jsonl, write_text_atomic
from lib.parse import base_id
from lib.paths import ROOT

REG_PATH = os.path.join(ROOT, "papers", "library", "registry.jsonl")

_CACHE = {}  # path -> (mtime_ns, size, rows)


def load_registry(path=None, use_cache=True):
    """返回记录列表；坏行跳过（但会打印行号，不静默）。"""
    path = path or REG_PATH
    try:
        st = os.stat(path)
    except OSError:
        return []
    key = (st.st_mtime_ns, st.st_size)
    hit = _CACHE.get(path)
    if use_cache and hit and hit[:2] == key:
        return hit[2]
    rows, errors = read_jsonl(path)
    if errors:
        for lineno, msg in errors[:5]:
            print("WARN registry %s:%s 解析失败（已跳过）: %s" % (os.path.basename(path), lineno, msg),
                  flush=True)
    _CACHE[path] = (st.st_mtime_ns, st.st_size, rows)
    return rows


def index_by_base_id(rows):
    """基础 id → 记录；同 id 重复出现时保留第一条（与 build_frontend 的 note_index 同语义）。"""
    out = {}
    for r in rows:
        rid = r.get("id")
        if not rid:
            continue
        out.setdefault(base_id(rid), r)
    return out


def append_records(records, path=None, dedupe=True):
    """追加记录到台账，返回实际新增条数。

    * 去重：按 base_id 与现有记录比较（已在库则跳过）
    * 原子：整文件重写走 write_text_atomic（临时文件 + fsync + os.replace）
    * 行尾：沿用文件现有行尾（CRLF/LF），不制造混合行尾
    * 既有行按原文本保留，不重新序列化（避免键序/空白漂移造成大 diff）
    """
    path = path or REG_PATH
    eol = file_eol(path)
    try:
        with io.open(path, "rb") as f:
            raw = f.read().decode("utf-8")
        lines = raw.split("\n")
        if eol == "\r\n":
            lines = [l[:-1] if l.endswith("\r") else l for l in lines]
    except OSError:
        lines = []

    existing = []
    keep = []
    for ln in lines:
        if not ln.strip():
            continue
        keep.append(ln)
        try:
            existing.append(json.loads(ln))
        except ValueError:
            pass  # 坏行保留在文件里，但不参与去重
    seen = {base_id(r.get("id", "")) for r in existing}
    seen.discard("")

    added = []
    for r in records:
        bid = base_id(r.get("id", ""))
        if not bid or (dedupe and bid in seen):
            continue
        seen.add(bid)
        added.append(json.dumps(r, ensure_ascii=False))

    if not added:
        return 0
    write_text_atomic(path, "\n".join(keep + added) + "\n", newline=eol)
    _CACHE.pop(path, None)
    return len(added)
