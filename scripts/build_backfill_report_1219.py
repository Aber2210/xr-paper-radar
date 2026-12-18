# -*- coding: utf-8 -*-
"""生成 reports/XR-Backfill-Report-1219.md（backfill-1219 3 篇旧稿 replace 再公告补录）。"""
import collections, io, json, os, re
from grade_caliber import S_MIN  # 档位线单一来源（规则门 R1：禁止字面量）

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY, ANN = "2026-12-19", "2026-12-18"
ROWS = json.load(io.open("data/scored_1219.json", encoding="utf-8"))
G = json.load(io.open("data/gates_1219.json", encoding="utf-8"))
MAIN = [r for r in ROWS if r["batch"] == DAY]
BF = [r for r in ROWS if r["batch"] == "backfill-1219"]
OLD = json.load(io.open("data/old_replace_1219.json", encoding="utf-8"))
RAW = [json.loads(l) for l in io.open("data/raw/2026-12-19_all.jsonl", encoding="utf-8") if l.strip()]
rss_replace = sum(1 for r in RAW if re.search(r"Announce Type:\s*replace\b", r.get("abstract", "")))
BF.sort(key=lambda r: (-r["value"], -r["scores"]["IMP"], -r["scores"]["NOV"], r["id"]))
gd = collections.Counter(r["grade"] for r in BF)
l1c = collections.Counter(r["l1"] for r in BF)
ev = collections.Counter(r["evidence"] for r in BF)
mean_v = round(sum(r["value"] for r in BF) / len(BF), 3)
assert len(BF) == 3 and gd.get("C", 0) == 1 and len(OLD) == 22
assert sum(r["value"] >= S_MIN for r in BF) == 1
assert rss_replace == 264


def first_month(pid):
    return "20%s-%s" % (pid[:2], pid[2:4])


months = sorted({first_month(r["id"]) for r in BF})
month_span = "%s ～ %s" % (months[0], months[-1])

notes_index = {}
for f in os.listdir("papers/notes"):
    m = re.match(r"^(\d{4}\.\d{4,5})__(.+)\.md$", f)
    if m:
        notes_index[m.group(1)] = f


def read_note(pid):
    f = notes_index.get(pid)
    if not f:
        return None
    txt = io.open(os.path.join("papers/notes", f), encoding="utf-8").read()
    secs = {}
    for m in re.finditer(r"^## (.+?)\n(.*?)(?=\n## |\Z)", txt, re.S | re.M):
        val = m.group(2).strip().split("\n- 全文证据：")[0].strip()
        secs[m.group(1).strip()] = val
    return secs


val_cnt = collections.Counter(round(r["value"], 2) for r in BF)
val_txt = "、".join("%d 篇 %.2f" % (c, v) for v, c in sorted(val_cnt.items(), reverse=True))

L = []
A = L.append
A("# XR 旧稿补录报告 · backfill-1219")
A("")
A("> 批次 `backfill-1219`｜RSS 公告日 **2026-12-18（周五）**｜拉取日 **2026-12-19（周六 02:30）**｜**3 篇**（旧稿 `replace` 再公告，**非当日新提交**）")
A(f"> 档位 **A {gd['A']} / B 0 / C {gd['C']}**，最高 **{BF[0]['value']:.2f}**（{BF[0]['id']}，按口径记 A）")
A(f"> 全文证据 **{ev['FULL']} 篇 L0/FULL**，无 PARTIAL；按口径**不参与当日重磅日判定、永不记 S、最高记 A**")
A("")
A("## 一、这批是什么，为什么单列")
A("")
A(f"`backfill-1219` 收集的是 **2026-12-18 公告的 RSS 里以 `replace` 形式「再公告」的旧论文**，不是当天的投稿。本期 RSS 全量 **{len(RAW):,} 条**，其中 `replace` 类 **{rss_replace} 条**；经 `scripts/triage_1219.py` 摘要筛选，XR 议题且未入馆的 replace 旧稿命中 **{len(OLD)} 篇**（`data/old_replace_1219.json`）；再按「XR 核心议题 + 未入馆 + 与当日主线不重复」筛出 **{len(BF)} 篇**首次入馆。")
A("")
A("**三条必须写在前面的口径：**")
A("")
A(f"1. **首发日不是今天。** RSS 的 `published` 字段全为 2026-12-18T00:00:00Z，那是 **replacement 的公告日**。真实首发由 arXiv id 前缀给出：`2309` = 2023-09、`2608` = 2026-08、`2609` = 2026-09。本期跨度 **{month_span}**。表内单列「首发月」一列，与 RSS 公告日分开读。")
A(f"2. **永不记 S。** 即使分数 ≥{S_MIN:.2f} 也按 A 记；且不参与当日重磅日判定。本期最高 {BF[0]['value']:.2f}（{BF[0]['id']}）触及 {S_MIN:.2f} 线，按校准口径记 A 并带 grade_note（`backfill 批次按口径最高记 A`）。")
A(f"3. **不影响主批结论。** 若把这 {len(BF)} 篇并入口径，当日最高仍是主批的 {G['gate3']['today_max']:.2f}（Today max 不变），门③ `blockbuster={str(G['gate3']['blockbuster']).lower()}`、主批 S {sum(1 for r in MAIN if r['grade'] == 'S')} 篇（非重磅日）的结论**不受影响**；backfill 自身按口径不记 S。")
A("")
A(f"## 二、7 维总表（{len(BF)} 篇，按总分降序）")
A("")
A("| # | arXiv | 论文 | L1 | 赛道（旧） | IMP | NOV | TEC | EXP | PER | TRL | REP | 总分 | 档 | 首发月 | RSS公告 | 证据 |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, r in enumerate(BF, 1):
    s = r["scores"]
    A(f"| {n} | {r['id']} | {r['title_zh']} | {r['l1']} | {r['track']} | {s['IMP']} | {s['NOV']} | {s['TEC']} | {s['EXP']} | {s['PER']} | {s['TRL']} | {s['REP']} | **{r['value']:.2f}** | {r['grade']} | {first_month(r['id'])} | {r['published']} | {r['evidence']} |")
A("")
A(f"**档位与结构**：A {gd['A']} / B 0 / C {gd['C']}，均值 **{mean_v:.3f}**；L1 分布：{' / '.join('%s %d' % (k, v) for k, v in l1c.most_common())}。分布：{val_txt}；全部 L0/FULL。")
A("")
A("## 三、逐篇简章（素材取自 `papers/notes/` 原子笔记）")
A("")
for n, r in enumerate(BF, 1):
    sec = read_note(r["id"])
    A(f"### {n}. {r['title_zh']}（{r['id']} · {r['l1']} · 首发 {first_month(r['id'])} · {r['value']:.2f} {r['grade']}）")
    A("")
    A(f"`arXiv:{r['id']}` · RSS 公告 {r['published']}（replace 再公告） · `{r['cat']}` · 证据 {r['evidence']}（{r['level']}，{r['chars']:,} 字符） · 原赛道 `{r['track']}` / L2 `{r['l2']}`")
    A("")
    if not sec:
        A("**C 级仅入馆不出笔记。** 摘要要点：" + r.get("gist", "").replace("\n", " "))
        A("")
        continue
    A("**一句话结论。** " + sec["一句话结论"].replace("\n", " "))
    A("")
    A("**要解决的问题。** " + sec["要解决的问题"].replace("\n", " "))
    A("")
    A("**方法详解。** " + sec["方法详解"].replace("\n", " "))
    A("")
    A("**实验与结果。**")
    A("")
    A(sec["实验与结果"])
    A("")
    A("**创新点与贡献。**")
    A("")
    A(sec["创新点与贡献"])
    A("")
    A("**局限与风险。** " + sec["局限与风险"].replace("\n", " "))
    A("")
    A("**可复现性。** " + sec["可复现性（代码/数据/硬件）"].replace("\n", " "))
    A("")
    A("**行动建议。** " + sec["行动建议"].replace("\n", " "))
    A("")

A("## 四、与主批的关系")
A("")
cand = json.load(io.open("data/cand_1219.json", encoding="utf-8"))
bfpool = json.load(io.open("data/backfill_pool_1219.json", encoding="utf-8"))
A(f"- **重复度**：{len(BF)} 篇与主批 {len(MAIN)} 篇无 id 重叠（`cand_1219.json` 与 `backfill_pool_1219.json` 交集 {len(set(cand) & set(bfpool))}）；与当日主报告 `reports/XR-Daily-Report-2026-12-19.md` 分开成文，主报告章节不混入旧稿。")
A(f"- **是否改变结论**：**不改变**。本批最高 {BF[0]['value']:.2f}（{BF[0]['id']}）虽 ≥{S_MIN:.2f} 线但按口径记 A；当日主批 `today_max` 仍为 {G['gate3']['today_max']:.2f}，`blockbuster={str(G['gate3']['blockbuster']).lower()}`、主批 S {sum(1 for r in MAIN if r['grade'] == 'S')} 篇的结论不变；本批自身永不记 S。")
A(f"- **入馆口径**：registry 追加 {len(BF)} 条，`date={DAY}`、`batch=backfill-1219`、`announce_type=replace`、`in_top10=false`；笔记 {len(BF) - gd['C']} 篇（`batch: backfill-1219`、`announce_type: replace`，C 级 1 篇仅入馆不出笔记）；daily 目录 `papers/daily/backfill-1219/`；MOC `papers/MOC/MOC-backfill-1219.md`；总索引批次表单列一行。")
A("")
out = "reports/XR-Backfill-Report-1219.md"
txt = "\n".join(L)
io.open(out, "w", encoding="utf-8", newline="\n").write(txt)
print("WROTE", out, "lines", len(L), "chars", len(txt), "doublepct", txt.count("%%"))
