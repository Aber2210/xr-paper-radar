# -*- coding: utf-8 -*-
"""生成 MOC-2026-12-08.md 并刷新 MOC-总索引.md 的五处固定触点。"""
import io, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DAY = "2026-12-08"
ANN = "2026-12-07"

rows = json.load(io.open("data/scored_1208.json", encoding="utf-8"))
gates = json.load(io.open("data/gates_1208.json", encoding="utf-8"))
rows.sort(key=lambda r: (-r["value"], r["id"]))

# ---- 笔记文件名索引 ----
notes = {}
for f in os.listdir("papers/notes"):
    m = re.match(r"^(\d{4}\.\d{4,5})__(.+)\.md$", f)
    if m:
        notes[m.group(1)] = f


def note_body(pid):
    """返回 (gist, [numbers...])"""
    f = notes.get(pid)
    if not f:
        return "", []
    txt = io.open(os.path.join("papers/notes", f), encoding="utf-8").read()
    def sec(name):
        m = re.search(r"## " + name + r"\n(.*?)(?=\n## |\Z)", txt, re.S)
        return m.group(1).strip() if m else ""
    g = sec("一句话结论").replace("\n", "")
    nums = []
    for line in sec("实验与结果").split("\n"):
        line = line.strip()
        if line.startswith("- "):
            nums.append(line[2:].strip())
    return g, nums


def disp_grade(r):
    return "A†" if (r["grade"] == "A" and r["value"] >= 4.20) else r["grade"]


G3 = gates["gate3"]
G1 = gates["gate1"]
G2 = gates["gate2"]
RES = gates["residual"]
BC = gates["batch_counts"]

# ---- 1. MOC-2026-12-08.md ----
head = (
    "# MOC · 2026-12-08\n\n"
    "> 公告日 **2026-12-07（周一）≠ 拉取日 2026-12-08（周二 02:30）**；12-05（周六）/ 12-06（周日）为 arXiv `skipDays` 周末节律"
    "（`declared=None / got=0`），周末提交积压至 12-07 周一 08:00 北京时间释放 → 本次处理**合并组 561 槽位 / 470 篇唯一**"
    "（7 分类 `show=500`，`declared=got`）；12-08 组 02:30 尚未释放。"
    "主批真新提交 39 + 残差采纳 19 = **58 篇（A %d / B %d / C %d，S 0）**，`Announce Type` 为 `new` 49 / `cross` 9；Top10 最高 **%.2f**；"
    "门① %.3f / 门② %d 赛道 / 门③ %.2f vs %.3f（margin %s、`heavy_day_raw=%s`、`blockbuster=%s`）→ **非重磅日，本批无 S**"
    "（5 篇达 4.20 线记 **A†**）。\n\n"
    % (
        BC["A"], BC["B"], BC["C"], rows[0]["value"],
        G1["max_jaccard"], G2["n_tracks"], G3["today_max"], G3["base"],
        ("%+.3f" % G3["margin"]).replace("-", "−"), str(G3["heavy_day_raw"]).lower(), str(G3["blockbuster"]).lower(),
    )
)

tbl = ["## 本批论文（按加权降序）", "", "| # | 论文 | 赛道 | 总分 | 等级 | 证据 | 笔记 |",
       "|---|---|---|---|---|---|---|"]
for i, r in enumerate(rows, 1):
    g = disp_grade(r)
    if r["grade"] == "C":
        link = "→（C 级仅入馆）"
    else:
        link = "[→](../notes/%s)" % notes[r["id"]]
    tbl.append("| %d | %s | %s | %.2f | %s | %s | %s |"
               % (i, r["title_zh"], r["track"], r["value"], g, r["evidence"], link))

bul = ["", "## 批次要点", ""]
for r in rows:
    gist, nums = note_body(r["id"])
    if not gist:
        gist = r.get("gist", "")
    extra = ""
    # gist 已含硬数字（含 % / → / ×）时不再追加实验条目，避免重复
    if nums and not any(k in gist for k in ("%", "→", "×")):
        first = nums[0].split("（")[0].strip().rstrip("。")
        if first:
            extra = "（" + first + "）"
    bul.append("- **%s**（%s，%.2f %s）：%s%s"
               % (r["title_zh"], r["id"], r["value"], disp_grade(r), gist, extra))

io.open("papers/MOC/MOC-2026-12-08.md", "w", encoding="utf-8").write(
    head + "\n".join(tbl) + "\n" + "\n".join(bul) + "\n")
print("WROTE papers/MOC/MOC-2026-12-08.md  rows=%d bullets=%d" % (len(rows), len(bul) - 3))

# ---- 2. 刷新 MOC-总索引.md ----
IDX = "papers/MOC/MOC-总索引.md"
bak = IDX + ".bak-20261208"
if not os.path.exists(bak):
    shutil.copyfile(IDX, bak)
    print("BACKUP", bak)

L = io.open(IDX, encoding="utf-8").read().split("\n")
orig_len = len(L)

# 2.1 顶部文献库行：计数与跨度
old = "累计 **1,700 篇**；跨度 2026-09-15 ~ 2026-12-05"
new = "累计 **1,758 篇**；跨度 2026-09-15 ~ 2026-12-07"
assert L[3].count(old) == 1, "文献库计数行不匹配"
L[3] = L[3].replace(old, new)

# 2.2 文献库行尾部追加本批段落
tail_old = "**2026-12-07 周一状态日 0 新稿**（12-07 组 02:30 未释放，公告时刻 08:00 北京时间；12-04 组复核 0 漏网；registry 维持 1,700）。"
assert L[3].rstrip().endswith(tail_old), "文献库行尾部不匹配"
L[3] = L[3].rstrip() + (
    " **2026-12-08 周二处理 12-07 公告批次（周末 12-05/12-06 `skipDays` 积压合并组 561 槽位 / 470 唯一；"
    "主批 58 篇 = 真新 39 + 残差采纳 19，A39/B16/C3，门③ 4.39 vs 4.493 / margin −0.103、blockbuster=false，"
    "本批无 S——4.39/4.32/4.30/4.27/4.22 五篇达 S 线均记 A†）**。"
)

# 2.3 新增状态注记（插在 12-07 注记之后）
note = (
    "> **状态注记（2026-12-08）**：周二 02:30，处理 **2026-12-07（周一）公告批次**（公告日≠拉取日，诚实口径）。"
    "**积压窗口**：12-05（周六）/ 12-06（周日）为 arXiv `skipDays` 周末节律（`declared=None / got=0`），"
    "周末提交积压至周一 08:00 北京时间释放 → 合并组 **561 槽位 / 470 篇唯一**（7 分类 `show=500`，`declared=got`）；"
    "12-08 公告组 02:30 尚未释放（公告时刻 08:00，晚于本次运行 5.5 小时）。"
    "**listing 对账**（`scripts/audit_listing_1208.py`）：7/7 分类 `declared=got`；12-04 组复采 292/15/23/5/127/285/15 全部 `declared=got`、0 漏网、免 backfill。"
    "**RSS**（`fetch_rss.py --no-filter`）689 条（`new` 333 / `cross` 137 / `replace` 219），`published` 全为 2026-12-07；"
    "listing 470 篇 **100%% 被 RSS 覆盖**（coverage 1.0000）→ 免 `id_list` 补采；陈旧 feed 检查 `cur_only=62~66`。"
    "**甄别**：KW 命中 47 + 标题级补扫 26 = 73（库内已有 0）→ 手工剔除 33 篇非 XR（数学 PDE / 病理切片 / 自动驾驶与 LiDAR / 机器人操作与 VLA 路由 / 笔迹数据集 / AI 免责声明研究等）→ **XR 池 40**；"
    "全文后追加剔除 1 篇（2612.06910 车辆操纵轨迹规划，`hand` 标题扩展误命中，沉没成本舍弃）→ 39。"
    "**残差复核**：`residual_scan.py dump 1208` 扫描 **%d 条**非 XR、逐批读完 3 个 batch、疑似漏检 **%d 条（%.1f%%）**、**采纳 %d 条**"
    "（世界模型与仿真 %d / 化身与人体 %d / 重建与SLAM %d / 内容生成 %d / 渲染与显示 %d / 神经渲染 %d；"
    "连续第 2 批「world model / 3D memory / revisiting」措辞构成关键词盲区，未触发 12%% 升级线）。"
    "**合并入馆 %d 篇（A %d / B %d / C %d，S 0）**，`Announce Type` `new` 49 / `cross` 9。"
    "**全文**：manifest 78 条（主批 38 × L0/FULL + 1 × L1/PARTIAL 2612.07166 综述体 5,589 字符；残差 19 全 L0/FULL；串行 3s，0 限流 0 OUTDATED）。"
    "**三关**：门① **%.3f**（%s vs %s）PASS；门② **%d 赛道**（触觉 2 / 交互 1 / 世界模型 3 / 化身 2 / 神经渲染 1 / 重建 1）PASS 未回补；"
    "门③ **%.2f vs %.3f**（窗口 [%s, %s)、%d 条入窗、剔除本批 `2026-12-08`）→ margin **%+.3f**、`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **非重磅日，本批无 S**；"
    "5 篇达 4.20 线（4.39 / 4.32 / 4.30 / 4.27 / 4.22）按口径记 **A†**。"
    "**Top10**：%s。"
    "registry **1,758**（S24/A933/B619/C182）、笔记 **1,342**、daily **99**、MOC **81**（本批 58 篇全部入馆，其中 C 级 3 篇仅入馆不出笔记）。"
    % (
        RES["scanned"], RES["flagged"], RES["rate"] * 100, RES["adopted"],
        RES["by_track"].get("世界模型与仿真", 0), RES["by_track"].get("化身与人体", 0),
        RES["by_track"].get("重建与SLAM", 0), RES["by_track"].get("内容生成", 0),
        RES["by_track"].get("渲染与显示", 0), RES["by_track"].get("神经渲染", 0),
        len(rows), BC["A"], BC["B"], BC["C"],
        G1["max_jaccard"], G1["pair"][0], G1["pair"][1], G2["n_tracks"],
        G3["today_max"], G3["base"], G3["window_lo"], G3["window_hi"], G3["window_n"],
        G3["margin"],
        "2612.07380 可扩展 XR 触觉 4.39 · 2612.06653 GazeWAM 4.32 · 2612.07976 Re-Aim 4.30 · 2612.06631 Ithaca 4.27 · "
        "2612.07222 STIER 4.22 · 2612.06393 Ani4D 4.07 · 2612.07147 RIM-Hash 4.07 · 2612.07365 MT-HOI 4.07 · "
        "2612.07843 GeoStitch 4.07 · 2612.07009 Onto 4.05",
    )
)
# 找 12-07 注记行索引后插入
idx_1207 = [i for i, l in enumerate(L) if l.startswith("> **状态注记（2026-12-07）**")]
assert len(idx_1207) == 1, "12-07 注记行定位失败"
L.insert(idx_1207[0] + 1, note)

# 2.4 速查入口四行
def sub_line(prefix, newline):
    hits = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(hits) == 1, "定位失败: " + prefix
    L[hits[0]] = newline

sub_line("| 最新一期 |", "| 最新一期 | [MOC · 2026-12-08](./MOC-2026-12-08.md) |")
sub_line("| 上一期 |", "| 上一期 | [MOC · 2026-12-05](./MOC-2026-12-05.md)（12-06 / 12-07 为状态日无 MOC） |")
sub_line("| 某篇论文的细节 |", "| 某篇论文的细节 | [原子笔记目录](../notes/)（现有 1342 篇） |")
sub_line("| 最新运行状态 |",
         "| 最新运行状态 | [运行报告 2026-12-08](../../reports/XR-Daily-Report-2026-12-08.md)"
         "（12-07 周一公告批次·周末积压合并组 561 槽位 / 470 唯一；真新 39 + 残差采纳 19 = **58 篇**，A39/B16/C3、**0 S**"
         "（门③ 4.39 < 4.493，margin −0.103、blockbuster=false）；listing 470 ⊂ RSS 689 覆盖 1.0000；全文 57 FULL + 1 PARTIAL；"
         "门① 0.357、门② 6 赛道；registry 1,758、笔记 1,342） |")

# 2.5 最后更新行
lu = [i for i, l in enumerate(L) if l.startswith("*最后更新：")]
assert len(lu) == 1, "最后更新行定位失败"
L[lu[0]] = (
    "*最后更新：2026-12-08（处理 **2026-12-07 周一公告批次**，公告日≠拉取日；12-05 / 12-06 为 `skipDays` 周末节律，"
    "周末提交积压至周一 08:00 北京时间释放 → 合并组 **561 槽位** / **470 唯一**（7/7 分类 `declared=got`）；"
    "12-08 组 02:30 未释放；12-04 组复采 292/15/23/5/127/285/15 全 `declared=got` → **0 漏网免 backfill**；"
    "RSS `--no-filter` 689 条（new 333 / cross 137 / replace 219）全 `published=2026-12-07`，listing 470 篇覆盖 **1.0000** → 免 `id_list`；"
    "KW 47 + 标题扩展 26 = 73 → 剔非 XR 33 + 全文后剔 1 → **XR 池 39**；残差扫描 397 条 / 疑似 19（4.8%）/ 采纳 19 → **入馆 58 篇 A39/B16/C3**；"
    "全文 57 FULL + 1 L1/PARTIAL；门① **0.357** PASS、门② **6 赛道** PASS、门③ **4.39 < 4.493**（[2026-11-08, 2026-12-08)、869 条入窗、剔除本批）"
    "margin **−0.103** / `heavy_day_raw=false` / `blockbuster=false` → **非重磅日无 S**，5 篇达 4.20 线记 A†；"
    "registry **1,758**（S24/A933/B619/C182）、笔记 **1,342**、daily **99**、MOC **81**）*"
)

# 2.6 批次索引表：插入本批行
row = ("| 2026-12-08 | [MOC-2026-12-08](./MOC-2026-12-08.md) | "
       "XR 58（Top10 实数 10）· 0S/39A/16B/3C · **非重磅日（无 S，门③ 4.39 < 4.493，margin −0.103、blockbuster=false）** | "
       "12-07 周一公告批次（周末 12-05/12-06 `skipDays` 积压，561 槽位 / 470 唯一；12-08 组 02:30 未释放）"
       "真新提交 39 + 残差采纳 19 = 58 篇（`new` 49 / `cross` 9）；listing 470 ⊂ RSS 689 覆盖 1.0000 → 免 id_list；"
       "KW 47 + 标题扩展 26 = 73 → 剔非 XR 33 + 全文后剔 1 = 39；门② 6 赛道未回补；全文 57 × L0/FULL + 1 × L1/PARTIAL；"
       "5 篇达 4.20 线记 A†（触觉 4.39 / 注视意图 4.32 / 相机漂移 4.30 / 3D 记忆 4.27 / 4D 手部 4.22） |")
hits = [i for i, l in enumerate(L) if l.startswith("| 2026-12-07 | — |")]
assert len(hits) == 1, "12-07 批次行定位失败"
L.insert(hits[0] + 1, row)

# 2.7 明细段：追加到文末
top = [r for r in rows if r.get("in_top10")]
det = ["", "### 2026-12-08 新增（Top10 实数 10 篇：0 S / 10 A，非重磅日）", "",
       "> 12-07（周一）公告批次，公告日≠拉取日（拉取 12-08 02:30）。12-05 / 12-06 为 arXiv `skipDays` 周末节律（`declared=None`），"
       "周末提交积压至周一释放 → **合并组 561 槽位 / 470 篇唯一**；12-08 公告组 02:30 尚未释放（公告时刻 08:00 北京时间）。"
       "真新提交 39 + 残差采纳 19 = **58 篇**（`new` 49 / `cross` 9）。门③ 现算 **4.39 vs 4.493**"
       "（869 条入窗 [2026-11-08, 2026-12-08)、剔除本批 `2026-12-08`）→ `heavy_day_raw=false`、`blockbuster=false` → 非重磅日无 S，"
       "5 篇达 4.20 线记 **A†**。其中 Top2 / Top4 / Top7 / Top9 / Top10 共 5 篇来自**残差复核采纳**"
       "（keywords 漏检后由人工逐条复核捞回），是「world model / 3D memory / revisiting」措辞盲区的直接证据。", "",
       "| # | 论文 | 赛道 | 分值 | 等级 | 证据 |", "|---:|---|---|---:|---|---|"]
for i, r in enumerate(top, 1):
    det.append("| %d | %s | %s | %.2f | %s | %s |"
               % (i, r["title_zh"], r["track"], r["value"], disp_grade(r), r["evidence"]))

assert L[-1].strip() == "" and L[-2].strip() == "", "文末空行结构变化"
L = L[:-1] + det + [""]

io.open(IDX, "w", encoding="utf-8").write("\n".join(L))
print("PATCHED %s  %d -> %d lines" % (IDX, orig_len, len(L)))
