# -*- coding: utf-8 -*-
"""backup_fulltext.py —— 把 data/fulltext 下的全文 .txt 打成冷备 zip（STATUS O-19）

背景：全文 .txt 共 141.9 MB（1,812 份），被 `.gitignore` 排除
（`data/fulltext/*` + `!_manifest.json`），**只有本地一份、无任何备份**。
`_manifest.json` 丢了可以由 .txt 头部重建（2026-12-13 已验证可行），反向不可 ——
若 .txt 丢失，1,598 份笔记里的 `chars` / `evidence` 断言无法复算，证据链断裂。

本脚本产出：
    backups/fulltext-<YYYYMMDD-HHMM>.zip
    backups/fulltext-<YYYYMMDD-HHMM>.json   （文件数 / 字节数 / zip sha256 / 逐项校验结果）

**局限（必须如实记录）**：本备份落在**同一块磁盘**上，只能防误删、误改、脚本覆盖，
**不能防磁盘故障**。真正的冷备需要落到另一块物理盘或远端，由用户执行。

打包用 Python zipfile 逐文件 `write(f, arcname=相对路径)`，**保留目录结构**。
（不要用 PowerShell `Compress-Archive -Path <文件数组>` —— 它会摊平目录，
产出的 zip 解压后无法运行。）

用法：
    python scripts/backup_fulltext.py              # 打包 + 自检
    python scripts/backup_fulltext.py --verify X.zip   # 只校验既有包
"""
import argparse
import datetime
import hashlib
import json
import os
import sys
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)

SRC = os.path.join("data", "fulltext")
OUT_DIR = "backups"


def collect():
    """返回 [(绝对路径, 相对 data/fulltext 的 posix 路径)]，含子目录与派生文件。"""
    items = []
    for d, _dirs, fs in os.walk(SRC):
        for f in sorted(fs):
            if not f.endswith(".txt"):
                continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, SRC).replace(os.sep, "/")
            items.append((p, rel))
    return sorted(items, key=lambda x: x[1])


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(zip_path, expect_n=None):
    """打开 zip 逐项校验：能否读出、CRC 是否通过、条目数是否符合预期。"""
    bad, n, total = [], 0, 0
    with zipfile.ZipFile(zip_path) as z:
        bad_crc = z.testzip()
        if bad_crc is not None:
            bad.append("CRC 失败：%s" % bad_crc)
        for info in z.infolist():
            n += 1
            total += info.file_size
            try:
                z.read(info.filename)
            except Exception as e:
                bad.append("%s 读取失败：%s" % (info.filename, e))
    if expect_n is not None and n != expect_n:
        bad.append("条目数不符：zip %d vs 磁盘 %d" % (n, expect_n))
    return n, total, bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", help="只校验既有 zip")
    args = ap.parse_args()

    if args.verify:
        if not os.path.exists(args.verify):
            sys.exit("找不到 %s" % args.verify)
        n, total, bad = verify(args.verify)
        print("校验 %s：%d 项 / %.1f MB（解压后）" % (args.verify, n, total / 1048576))
        if bad:
            for b in bad[:20]:
                print("  !!", b)
            sys.exit("校验未通过（%d 处问题）" % len(bad))
        print("  全部条目可读、CRC 通过 → OK")
        return

    items = collect()
    if not items:
        sys.exit("在 %s 下没找到任何 .txt" % SRC)
    src_bytes = sum(os.path.getsize(p) for p, _ in items)
    print("待打包：%d 个 .txt，%.1f MB" % (len(items), src_bytes / 1048576))

    os.makedirs(OUT_DIR, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    zip_path = os.path.join(OUT_DIR, "fulltext-%s.zip" % ts)

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p, rel in items:
            z.write(p, arcname="fulltext/" + rel)

    zip_bytes = os.path.getsize(zip_path)
    n, total, bad = verify(zip_path, expect_n=len(items))
    digest = sha256_file(zip_path)

    rec = {
        "zip": zip_path,
        "zip_bytes": zip_bytes,
        "zip_sha256": digest,
        "files": len(items),
        "src_bytes": src_bytes,
        "uncompressed_bytes": total,
        "created": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": SRC,
        "verify_ok": not bad,
        "verify_problems": bad[:20],
        "note": ("同盘备份：可防误删/误改/脚本覆盖，不能防磁盘故障。"
                 "真正的冷备需落到另一块物理盘或远端，由用户执行。"),
    }
    meta_path = os.path.join(OUT_DIR, "fulltext-%s.json" % ts)
    with open(meta_path, "w", encoding="utf-8") as fh:
        json.dump(rec, fh, ensure_ascii=False, indent=1)

    print("已生成 %s" % zip_path)
    print("  压缩后 %.1f MB（原始 %.1f MB，压缩率 %.1f%%）"
          % (zip_bytes / 1048576, src_bytes / 1048576, 100.0 * zip_bytes / src_bytes))
    print("  zip 内 %d 项 / 解压后 %.1f MB" % (n, total / 1048576))
    print("  sha256 %s" % digest)
    print("  元数据 → %s" % meta_path)
    if bad:
        for b in bad[:20]:
            print("  !!", b)
        sys.exit("打包完成但自检未通过（%d 处问题），**不要**依赖这个包" % len(bad))
    print("  自检：全部条目可读、CRC 通过、条目数一致 → OK")


if __name__ == "__main__":
    main()
