# -*- coding: utf-8 -*-
"""check_release.py —— 打标签前的发布门（与 README「版本与回滚」一致）

三条硬门，任一不过即 exit 1：
  G1 计数一致：registry 行数 / notes 文件数 / daily 目录数 == web/xr-paper-hub.html 的 DATA
  G2 留痕齐全：最近一批 data/gates_<日期>.json 必须带门③ 口径字段
  G3 档位自洽：≥4.20 的 S 只在「本批授予 S」时出现；backfill 永不记 S
  G6 全文清单完整（O-15/C-25）：_manifest.json 与 data/fulltext 下 .txt 一一对应、
     必填字段齐、条目数不低于上次提交

两项诊断（WARN 级，不阻塞发布）：
  G5 总索引五处维护（O-16）：最新批次是否同时有批次表行 / 明细段 / 最后更新行
  R  残差复核漏检率 > 12% 记 WARN

用法：
    python scripts/check_release.py            # G1-G3 + G5 + G6 + R
    python scripts/check_release.py --smoke    # 追加前端冒烟（调用 smoke_hub.mjs，约 45s）
"""
import argparse
import datetime
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)

GATE3_KEYS = ("window_excludes_today", "window_excludes_this_run_batches",
              "this_run_batches_excluded")
CALIBER_KEYS = ("heavy_day_raw", "margin", "blockbuster", "s_awarded")

MANI = os.path.join("data", "fulltext", "_manifest.json")
FT_DIR = os.path.join("data", "fulltext")
# 派生文件：文件名不是 arXiv base_id，不该进清单
DERIVED_RE = re.compile(r"(\.joined$|^_)")
MANI_REQUIRED = ("level", "evidence", "chars", "url", "fetched")


def check_manifest():
    """G6 全文清单完整性。返回 (fails, warns, lines)。

    背景：2026-12-05 那次运行用了**仓库外的脚本变体**，把 _manifest.json 从 1,384 条
    整体覆盖成 19 条（净丢 1,365 条），而 1,812 份 .txt 完好。此后 7 批每批都记
    「O-15 未复发」，没人比对清单条数与 .txt 份数 —— 直到 2026-12-13。
    fetch_fulltext.py 的 O-15 守卫只能防「同一次运行内条目减少」，防不了「换脚本覆盖」，
    故在此加一道独立于抓取脚本的校验。

    三项：
      * 一一对应：.txt 有而清单无（漏登记）/ 清单有而 .txt 无（证据链断裂）→ FAIL
      * 必填字段 level/evidence/chars/url/fetched 齐 → FAIL
      * 条目数不低于上次提交（单调不减）→ FAIL
      * 残留 `source` 字段（口径漂移，下游读 url 会静默拿到 None）→ WARN
    """
    fails, warns, lines = [], [], []
    if not os.path.exists(MANI):
        lines.append("G6 全文清单：未找到 %s → 跳过" % MANI)
        return fails, warns, lines
    try:
        man = json.load(open(MANI, encoding="utf-8"))
    except Exception as e:
        fails.append("G6 _manifest.json 解析失败：%s" % e)
        lines.append("G6 全文清单：解析失败 → FAIL")
        return fails, warns, lines
    if not isinstance(man, dict):
        fails.append("G6 _manifest.json 顶层不是对象")
        lines.append("G6 全文清单：顶层不是对象 → FAIL")
        return fails, warns, lines

    txt_ids = set()
    for d, _dirs, fs in os.walk(FT_DIR):
        for f in fs:
            if f.endswith(".txt"):
                pid = f[:-4]
                if not DERIVED_RE.search(pid):
                    txt_ids.add(pid)

    miss = sorted(txt_ids - set(man))          # .txt 有、清单无
    orphan = sorted(set(man) - txt_ids)        # 清单有、.txt 无
    lack = sorted(k for k, v in man.items()
                  if not all(f in v for f in MANI_REQUIRED))
    src_left = sorted(k for k, v in man.items() if "source" in v)

    # 单调性：与上次提交的清单比。取不到（无 git / 未提交）时降级为 WARN，不静默跳过。
    prev_n = None
    try:
        r = subprocess.run(["git", "show", "HEAD:" + MANI.replace("\\", "/")],
                           capture_output=True, text=True, encoding="utf-8", timeout=60)
        if r.returncode == 0 and r.stdout.strip():
            prev_n = len(json.loads(r.stdout))
    except Exception:
        prev_n = None
    if prev_n is None:
        warns.append("G6 单调性未校验（取不到 HEAD 版本的清单：非 git 环境或清单尚未提交）")
        lines.append("   单调性：取不到上次提交版本 → WARN（该项未校验）")

    lines.append("G6 全文清单：条目 %d ｜ .txt %d（派生文件已排除）" % (len(man), len(txt_ids)))
    if miss:
        fails.append("G6 有 %d 份 .txt 未登记进清单：%s" % (len(miss), miss[:5]))
        lines.append("   未登记 .txt：%d %s → FAIL" % (len(miss), miss[:5]))
    if orphan:
        fails.append("G6 清单有 %d 条但 .txt 不存在（证据链断裂）：%s" % (len(orphan), orphan[:5]))
        lines.append("   清单孤儿条目：%d %s → FAIL" % (len(orphan), orphan[:5]))
    if lack:
        fails.append("G6 有 %d 条缺必填字段 %s：%s"
                     % (len(lack), "/".join(MANI_REQUIRED), lack[:5]))
        lines.append("   缺必填字段：%d %s → FAIL" % (len(lack), lack[:5]))
    if prev_n is not None and len(man) < prev_n:
        fails.append("G6 清单条目减少（上次提交 %d → 现 %d），疑似被覆盖" % (prev_n, len(man)))
        lines.append("   条目减少：%d → %d → FAIL" % (prev_n, len(man)))
    if src_left:
        warns.append("G6 有 %d 条仍用 source 字段（应统一为 url）" % len(src_left))
        lines.append("   残留 source 字段：%d → WARN" % len(src_left))
    if not (miss or orphan or lack or src_left) and (prev_n is None or len(man) >= prev_n):
        lines.append("   一一对应 / 必填字段 / 单调性%s → OK"
                     % ("" if prev_n is None else "（上次提交 %d）" % prev_n))
    return fails, warns, lines


def load_data_counts():
    """读产物内嵌 DATA 的计数。

    2026-12-14 起数据承载格式从 `const DATA = {...}`（JS 对象字面量）改为
    `<script id="hub-data" type="application/json">{...}</script>` + JSON.parse：
    同体积下后者解析快一个数量级，且可被 JSON 校验而非 JS 语法校验。
    两种格式都读，避免发布门成为格式变更的连带故障点。
    """
    html = open("web/xr-paper-hub.html", encoding="utf-8", errors="replace").read()
    m = re.search(r'<script id="hub-data" type="application/json">(.*?)</script>', html, re.S)
    if m:
        d = json.loads(m.group(1).replace("<\\/", "</"))
    else:
        i = html.index("const DATA = ") + len("const DATA = ")
        j = html.index(";\n</script>", i)
        d = json.loads(html[i:j].replace("<\\/", "</"))
    return len(d["papers"]), len(d["notes"]), len(d["batches"])


def latest_gates(batch=None):
    """返回 (路径, 批次日期 YYYY-MM-DD)；传 batch（YYYY-MM-DD）可指定某一天，用于补记状态日。

    批次日**必须读文件内容里的 gate3.window_hi**：实际文件名是 gates_MMDD.json（如 gates_1119.json），
    早期版本用文件名正则只认 gates_YYYY-MM-DD.json，回退成 "1119"，导致下游 `batch` 与
    `backfill-<MMDD>` 全部拼错 —— G3 的「本批泄漏 S」检查一直在空跑（2026-11-19 自查发现）。
    """
    files = glob.glob("data/gates_*.json")
    if not files:
        return None, None
    # 按**文件内容里的批次日**取最大，而不是按文件名排序取最后一个：
    # 2026-11-20 曾出现 `gates_2026-11-20.json`，字典序永远排最后，会遮蔽后续所有
    # `gates_MMDD.json`，让 G2/G3 静默跑在错的文件上（STATUS C-10）。
    cand = []
    for p in files:
        d = None
        try:
            g = json.load(open(p, encoding="utf-8"))
            d = (g.get("gate3") or {}).get("window_hi") or g.get("date")
        except Exception:
            pass
        if not (isinstance(d, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d)):
            m = re.search(r"gates_(\d{2})(\d{2})\.json$", p)
            d = "2026-%s-%s" % m.groups() if m else None
        if d:
            cand.append((p, d))
    if batch:
        for p, d in cand:
            if d == batch:
                return p, d
        return None, batch
    return max(cand, key=lambda x: x[1]) if cand else (sorted(files)[-1], None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    # 默认记账：曾经因为「状态日 N/A 没什么可记的」被漏写，台账断档（2026-11-28）。
    # 记账成本近零，默认写、需要只读时用 --no-record。
    ap.add_argument("--record", dest="record", action="store_true", default=True,
                    help="把判决写入 data/verdicts.jsonl（默认开启，按批次幂等）")
    ap.add_argument("--no-record", dest="record", action="store_false", help="只打印不记账")
    ap.add_argument("--batch", help="指定批次日 YYYY-MM-DD（默认取最新），用于补记状态日")
    args = ap.parse_args()
    fails = []

    # G1
    reg = sum(1 for l in open("papers/library/registry.jsonl", encoding="utf-8") if l.strip())
    notes = len(glob.glob("papers/notes/*.md"))
    daily = len([d for d in os.listdir("papers/daily") if os.path.isdir(os.path.join("papers/daily", d))])
    dp, dn, db = load_data_counts()
    ok1 = (reg, notes, daily) == (dp, dn, db)
    print("G1 计数：registry %d / notes %d / daily %d ｜ DATA %d/%d/%d → %s"
          % (reg, notes, daily, dp, dn, db, "PASS" if ok1 else "FAIL"))
    if not ok1:
        fails.append("G1 计数与前端 DATA 不一致")

    # G2
    gp, gdate = latest_gates(args.batch)
    g3 = {}
    status_day = False
    warns = []
    if gp is None:
        print("G2 留痕：未找到 data/gates_*.json → FAIL")
        fails.append("G2 缺 gates 文件")
    else:
        g = json.load(open(gp, encoding="utf-8"))
        g3 = g.get("gate3", {})
        # 状态日（0 新稿）：门③ 无 today_max/margin，四字段天然不存在，不能按缺失判 FAIL
        status_day = (g.get("run_type") == "status_day") or (g3.get("today_max") is None)
        miss = [k for k in GATE3_KEYS if k not in g3]
        # 字段口径漂移检测（2026-12-02 起 gates 用 base/lib_top10/window_n，top10_mean 被去掉）：
        # 别名能读出来不代表没问题——静默改名会让台账/下游写出 null，必须显式记一条 WARN。
        aliases = [("top10_mean", "base"), ("in_window", "window_n"), ("top10_lib", "lib_top10")]
        drift = ["%s→%s" % (a, b) for a, b in aliases if a not in g3 and b in g3]
        if drift:
            print("WARN: gates 字段口径漂移（%s），已按别名读取；建议统一回 top10_mean/in_window/top10_lib"
                  % "、".join(drift))
            warns.append("gates 字段口径漂移：%s" % "、".join(drift))
        # 2026-11-18 起引入险过口径，四字段随之一并要求
        has_caliber = all(k in g3 for k in CALIBER_KEYS)
        bad_caliber = [k for k in CALIBER_KEYS if k in g3 and k in ("heavy_day_raw", "blockbuster", "s_awarded")
                       and not isinstance(g3[k], bool)]
        if status_day:
            ok2 = not miss
            print("G2 留痕：%s 状态日（0 新稿）→ 门③ 不适用，验窗口字段 %s → %s"
                  % (os.path.basename(gp), "齐" if ok2 else ("缺 %s" % miss), "PASS" if ok2 else "FAIL"))
        else:
            ok2 = not miss and (has_caliber or "blockbuster" not in g3) and not bad_caliber
            print("G2 留痕：%s 缺 %s ｜ 险过四字段 %s → %s"
                  % (os.path.basename(gp), miss or "无", "齐" if has_caliber else "不适用/缺", "PASS" if ok2 else "FAIL"))
        if not ok2:
            fails.append("G2 %s 留痕不全" % os.path.basename(gp))

    # G3
    eligible = None
    if g3:
        eligible = bool(g3.get("blockbuster", g3.get("heavy_day")))
    rows = [json.loads(l) for l in open("papers/library/registry.jsonl", encoding="utf-8") if l.strip()]
    s_high = [r for r in rows if r.get("grade") == "S" and r.get("value", 0) >= 4.2]
    s_bf = [r for r in rows if r.get("grade") == "S" and str(r.get("batch", "")).startswith("backfill")]
    # 若最近一批未授予 S，则本批不应存在 S
    this_batch = []
    if gdate:
        mmdd = gdate[5:7] + gdate[8:10] if "-" in gdate else gdate[4:]
        this_batch = [r for r in rows if r.get("batch") in (gdate, "backfill-" + mmdd)]
    leaked = [r["id"] for r in this_batch if r.get("grade") == "S"] if eligible is False else []
    ok3 = not s_bf and not leaked
    print("G3 档位：近年批 %d 行 ｜ 本批授予S=%s ｜ backfill记S=%d ｜ 本批泄漏S=%d%s → %s"
          % (len(rows), eligible, len(s_bf), len(leaked),
             "（状态日，本批无新稿）" if status_day else "", "PASS" if ok3 else "FAIL"))
    if not ok3:
        fails.append("G3 档位自洽失败：backfill记S=%s 泄漏=%s" % ([r["id"] for r in s_bf], leaked))

    # 附加：冒烟。不传端口 → smoke_hub.mjs 自选空闲端口（O-17：固定端口可能撞上残留
    # Edge 实例，旧实现会复用它并给出陈旧读数）。
    if args.smoke:
        # timeout：历史上 smoke 挂过 11 分钟（O-17），发布门不能无限等待
        p = subprocess.run(["node", "scripts/smoke_hub.mjs"], capture_output=True, text=True, timeout=180)
        tail = [l for l in (p.stdout or "").splitlines() if l.startswith("SMOKE:")]
        ok4 = p.returncode == 0 and tail and tail[-1].endswith("PASS")
        print("G4 冒烟：%s → %s" % (tail[-1] if tail else "无输出", "PASS" if ok4 else "FAIL"))
        if not ok4:
            fails.append("G4 前端冒烟未通过")

    # R 残差复核（诊断项：不阻塞发布，超阈值记 WARN）
    resid_rate = None
    if status_day:
        print("R 残差复核：状态日 0 新稿 → 不适用（无 nonxr 池可扫）")
    elif gdate:
        rp = "data/residual_%s.json" % (gdate[5:7] + gdate[8:10])
        if os.path.exists(rp):
            rd = json.load(open(rp, encoding="utf-8"))
            resid_rate = rd.get("rate")
            print("R 残差复核：扫描 %s 条、疑似漏检 %s 条（%.1f%%）→ %s"
                  % (rd.get("n_scanned", 0), rd.get("n_flagged", 0), 100 * (resid_rate or 0),
                     "WARN" if (resid_rate or 0) > 0.12 else "OK"))
            if (resid_rate or 0) > 0.12:
                warns.append("残差漏检率 %.1f%% > 12%%（连续 3 日需上报）" % (100 * resid_rate))
        else:
            print("R 残差复核：未见 data/residual_%s.json → 未执行" % (gdate[5:7] + gdate[8:10]))
            warns.append("第 3.5 步残差复核未执行")

    # G5 总索引五处维护（O-16）：当前为 WARN 级，不阻塞发布。
    # 升级为硬门的触发条件（O-16）是「下一批再出现批次表行缺失，或最后更新滞后 >1 批」；
    # 该条件自 12-06 修复后至今未满足（12-07~12-12 连续正常），故保持 WARN，
    # 仅把原先的人工核对步骤自动化，避免再次漏检。
    idx_path = "papers/MOC/MOC-总索引.md"
    if not os.path.exists(idx_path):
        print("G5 总索引：未找到 %s → 跳过" % idx_path)
    elif not gdate:
        print("G5 总索引：无批次日 → 跳过")
    else:
        s = open(idx_path, encoding="utf-8").read()
        has_row = bool(re.search(r"^\|\s*%s\s*\|" % re.escape(gdate), s, flags=re.M))
        has_seg = bool(re.search(r"^###\s*%s\s*新增" % re.escape(gdate), s, flags=re.M))
        upd_dates = re.findall(r"最后更新[：:]\s*(\d{4}-\d{2}-\d{2})", s)
        has_upd = gdate in upd_dates
        # 状态日（0 新稿）本就没有明细段，只验批次表行与最后更新行
        need = [("批次表行", has_row), ("最后更新行", has_upd)]
        if not status_day:
            need.append(("明细段", has_seg))
        miss5 = [n for n, ok in need if not ok]
        if miss5:
            print("G5 总索引：%s 缺 %s → WARN" % (gdate, "、".join(miss5)))
            warns.append("总索引缺 %s（%s）" % ("、".join(miss5), gdate))
        else:
            print("G5 总索引：%s 批次表行 / 最后更新行%s 均在 → OK"
                  % (gdate, "" if status_day else " / 明细段"))

    # G6 全文清单完整性（O-15/C-25）：与批次无关，状态日同样执行
    g6_fails, g6_warns, g6_lines = check_manifest()
    for ln in g6_lines:
        print(ln)
    fails.extend(g6_fails)
    warns.extend(g6_warns)

    # 判决：FAIL > WARN > N/A（状态日）> PASS
    level = "FAIL" if fails else ("WARN" if warns else ("N/A" if status_day else "PASS"))
    for f in fails:
        print("ERROR:", f)
    for w in warns:
        print("WARN :", w)
    print("VERDICT: %s%s" % (level, "" if level == "PASS" else " —— 见上方逐条原因"))

    if args.record:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        rec = {"batch": gdate, "verdict": level, "status_day": status_day,
               "counts": {"papers": reg, "notes": notes, "batches": daily},
               "gate3": {"top10_mean": g3.get("top10_mean", g3.get("base")),
                         "today_max": g3.get("today_max"), "margin": g3.get("margin"),
                         "blockbuster": g3.get("blockbuster"), "s_awarded": g3.get("s_awarded")},
               "residual_rate": resid_rate, "reasons": fails + warns,
               "at": now}
        path = "data/verdicts.jsonl"
        hist = []
        if os.path.exists(path):
            hist = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
        # 同批次重跑：**保留首次记账时间**，只把重跑时刻记到 rechecked_at。
        # 否则一次事后复检会把 `at` 覆盖成复检时刻，丢失「这批是什么时候过门的」（2026-12-13 曾发生）。
        prev = [r for r in hist if r.get("batch") == gdate]
        if prev and prev[0].get("at"):
            rec["rechecked_at"] = now
            rec["at"] = prev[0]["at"]
        hist = [r for r in hist if r.get("batch") != gdate] + [rec]
        hist.sort(key=lambda r: r.get("batch") or "")
        with open(path, "w", encoding="utf-8") as f:
            for r in hist:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("判决已记账 -> %s（共 %d 批）" % (path, len(hist)))

    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
