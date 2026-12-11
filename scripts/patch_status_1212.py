# -*- coding: utf-8 -*-
"""2026-12-12 status patch: 顶部状态 / 当前库况 / O-1 / O-18→C-21 / §4 / §5"""
import io

p = "STATUS.md"
s = io.open(p, encoding="utf-8").read()

old_prefix = "- **最后更新**：2026-12-11（"
assert s.count(old_prefix) == 1, "锚点：最后更新行"

new_line = (
    "- **最后更新**：2026-12-12（**真实运行 · 处理 2026-12-11 周五公告批次 · 入馆 52 篇 · 非重磅日 0 S**："
    "12-11 为**单日组 601 槽位 / 485 篇唯一**（7/7 分类 `declared=got`，cs.CV / cs.AI / cs.RO / cs.HC / cs.GR / cs.MM / eess.IV 七分类）；"
    "**12-12 为周六 `skipDays`，arXiv 无新公告组**（各分类 `declared=None` / `got=0`，属正常态，非抓取失败）→ 本批只含 12-11 组；"
    "RSS `--no-filter` **741 条**（`new` 351 / `cross` 134 / `replace` 256）、全 `published=2026-12-11`，listing 485 篇**覆盖率 1.0000** → 免 `id_list`；"
    "**`NEG_LLM` 已移出 `agentic` / `reasoning`**（兑现 12-11 记忆）：KW 45 + 标题扩展 27 + COOCC 12 = **84** → 手工判读 **keep 36 / drop 48**"
    "（泛 CV 21 / 机器人操作 18 / 遥感医疗 5 / 其他 4 / 未归组 0）→ **COOCC 本批零误挡**（上批 3 例误挡）；"
    "残差复核扫描 **401 条** → 疑似 **16 篇（4.0%，连续第 5 批低位）** → 采纳 **16** → **入馆 52 篇（S0 / A33 / B15 / C4，`new` 47 / `cross` 5）**，均值 **3.711**；"
    "全文 **48 × L0/FULL + 4 × L1/PARTIAL**（`2612.15574` / `2612.16144` / `2612.16687` / `2612.17345`，均 ar5iv 仅摘要页 → PARTIAL 比例 7.7%，高于上批 1.7%），"
    "manifest **52/52（累计 360，O-15 未复发）**；三关 **门① 0.294**（`2612.16687` vs `arXiv:2612.12538`）/ "
    "**门② 6 个 L1**（空间感知 3 / 生成与世界模型 2 / 化身 2 / 评测 1 / 器件 1 / 三维表征 1，纯值即达、未回补）/ "
    "**门③ 4.42 vs 4.537**（[2026-11-12, 2026-12-12)、**1,100 条入窗**、按 batch 剔除本批）→ margin **−0.117**、`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **不授 S**；"
    "**4 篇达 4.20 线按 `grade_caliber` 统一记 A**（MirR3R 4.42 / MAGE 4.35 / DONK 4.27 / FORM-HOI 4.22）并写 `grade_note`；"
    "**替代读数已留痕**：MirR3R EXP 5→4 → 4.27、MAGE PER 5→4 → 4.20，margin 仍为负（−0.267 / −0.337）→ 结论稳健，本批只可称**稳态高产日**（A 占 63.5%）；"
    "`check_release` **PASS**（G1 2040/1598/103 三计数一致；G2 四字段齐 + 窗口三项；G3 授予 S=False、泄漏 0；R 4.0% OK，自动记账 → **24 批**）；"
    "冒烟 **PASS**（DATA 2040/1598/103 = 磁盘，`lastThree` 含 12-12，`PAGE_ERRORS: none`）；"
    "上一公告组（12-10）复采 7/7 `declared=got`（cs.AI 补 15）→ **0 漏网无 backfill**，旧稿 22 篇单列 `old_replace_1212.json` 未混入"
    ")\n"
)
s = s.replace(old_prefix, new_line + "- **上一轮记录（2026-12-11）**：", 1)

# 当前库况
i = s.index("- **当前库况**：")
j = s.index("\n", i)
kuang = (
    "- **当前库况**：registry **2,040** / notes **1,598** / daily **103** / MOC **86**（当期批次 MOC **52**）｜ "
    "最新真实批次 **2026-12-12**（52 篇 = 主池 36 + 残差采纳 16，S0/A33/B15/C4，门③ margin −0.117、blockbuster=false，0 篇 S）｜ "
    "12-12 卡 count=52（Top10 标记 10，avg 3.711，max 4.42）｜ 门③ 现算基线 **4.537**（窗口 [2026-11-12, 2026-12-12)、**1,100 条**入窗）｜ "
    "**待处理窗口 = 2026-12-13（周日）02:30 处理 12-12 公告组**（**12-12 为周六 skipDays，无公告组**；周末提交将于 12-14 周一 08:00 北京时间并入下一组，"
    "故 12-13 大概率为状态日，须按六路一致再落 N/A）｜ 渠道② 线上 main **`cdc6e965`**、run `48853183530` success、线上 14,006,192 bytes 与本地 LF 归一化 "
    "**byte-equal**（md5 `85818a12…`）｜ 渠道③ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**、产物 14,008,847 bytes、`DATA` 2,040/1,598/103"
)
s = s[:i] + kuang + s[j:]

# O-1 挂账 52 → 53
old_o1 = ("累计 **52 批**（2026-10-21 ~ 12-11，按每日运行计含状态日；12-11 收尾仍未发现 `workbuddy_sites_deploy`，"
          "ToolSearch 检索「sites deploy / 发布应用 / deploy site」均无命中，**12-11 分类重构会话复查仍无命中**；"
          "旧域名 12-11 复测仍 **403 / 3,174 bytes**）")
assert old_o1 in s, "锚点：O-1 计数"
s = s.replace(old_o1,
              "累计 **53 批**（2026-10-21 ~ 12-12，按每日运行计含状态日；12-12 收尾仍未发现 `workbuddy_sites_deploy`，"
              "ToolSearch 检索「sites deploy / 发布应用 / deploy site」均无命中；渠道① 旧域名本批未再复测"
              "——渠道③ 已稳定承担 WorkBuddy 侧发布，O-18 已关闭）", 1)

# O-18 → §2 C-21
i = s.index("| O-18 |")
j = s.index("\n", i)
s = s[:i] + s[j + 1:]
c21 = ("| C-21 | O-18 渠道③ 未进自动化 | **2026-12-12 首次运行验证通过**：复用 node `0eBD76vDhz62bdyUlDMgqj` + "
       "`import_html.py --node-block-id` 覆盖 + `publish_page.py`，发布页 **HTTP 200**、产物 14,008,847 bytes、"
       "`DATA` 2,040/1,598/103 与本地一致、含 `2026-12-12` 批次键；未新建节点（分享链接保持恒定） | 12-12 |\n")
i2 = s.index("## 2. 已关闭（保留编号，不删）")
i3 = s.index("|---|", i2)
i4 = s.index("\n", i3)
s = s[:i4 + 1] + c21 + s[i4 + 1:]

# §4 本批判决 + 旧「最近一批」降级
dod = (
    "- **最近一批**：`2026-12-12` 判 **PASS**（G1 **2040/1598/103** 三计数一致、DATA 同值；G2 `gates_1212.json` 无缺、"
    "四字段齐（`heavy_day_raw=false` / `margin=−0.117` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项留痕"
    "（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-12]`）；"
    "G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 **4.0%（16/401）** OK；G4 冒烟 `SMOKE: PASS`"
    "（三计数等于磁盘、**103 卡**、`lastThree` 含 12-12、7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`））。"
    "记账已写入 `data/verdicts.jsonl`（共 **24 批**）。**首判即 PASS，0 处 OVERRIDE**（七维打分全采信，总分由脚本重算）。**口径要点**："
    "① 门③ **4.42 vs 4.537**、margin **−0.117** → `heavy_day_raw=false`、`blockbuster=false` → **0 篇 S**，"
    "是 12-05（+0.000）、12-08（−0.103）之后**又一次「高腰无顶」**；"
    "② **4 篇 ≥4.20 全部记 A**（16139 4.42 / 17342 4.35 / 17162 4.27 / 15683 4.22），脚本同时写 `grade_note`"
    "「达 S 分数线但门③ 未判重磅日」→ **不得表述为「4 篇 S」**；"
    "③ 敏感性：MirR3R EXP 5→4 → 4.27、MAGE PER 5→4 → 4.20，margin 仍为 −0.267 / −0.337，**触不到门槛（需 today_max ≥ 4.587）**"
    " → 结论方向稳健，区别于 12-11 的「临界通过」；"
    "④ **结构**：A 33/52 = **63.5%**、B 15、C 4，均值 3.711、中位 3.77——A 占比为近十批最高，但天花板低于库内 30 天均值，"
    "属**稳态高产日**而**非突破日**；"
    "⑤ **`agentic`/`reasoning` 移出 NEG_LLM 生效**：本批 COOCC 12 条零误挡（上批误挡 3 条）；"
    "⑥ **残差 4.0% 为连续第 5 批低位**（5.09 → 4.8 → 7.36 → 4.16 → 2.73 → 4.0%），**不再新增召回通道**，"
    "转优化 keep/drop 一致性与 L2 置信度（本批 `l2_conf` 全 `manual`，无 low/none，无需进 `reclass_review.md`）；"
    "⑦ **PARTIAL 比例升到 7.7%**（4/52，上批 1.7%）：ar5iv 对 12-11 组部分条目只返回落地页 → "
    "下批抓取阶段对 <6,000 字符结果自动换源重试（`arxiv.org/abs` → HTML → ar5iv）。\n"
)
i = s.index("- **最近一批**：")
s = s[:i] + dod + "- **上一批**：" + s[i + len("- **最近一批**："):]

# §5 本批自检段
chk = """**2026-12-12（真实运行 · 12-11 公告批次 · 52 篇 · 非重磅日 0 S）**

- [x] 对账先于拉取：`audit_listing_1212.py` 7/7 `declared=got`，最新公告日 12-11，单日组 **601/485**；**12-12 组 `declared=None`/`got=0`（周六 skipDays）**
- [x] 上一公告组（12-10）复采 **243/15/29/9/107/255/9 全 `declared=got`**（cs.AI 补 1 页 merged 15）→ `unhandled=0`、**0 漏网无 backfill**
- [x] RSS `--no-filter` **741 条**、`OK_CATS=7/7`、`published` 全为 12-11；listing 485 篇覆盖 **1.0000**
- [x] 甄别：KW 45 + 标题扩展 27 + COOCC 12 = 84 → keep 36 / drop 48（剔除分组 21/18/5/4、未归组 0）→ + 残差采纳 16 = **52**
- [x] 残差复核：`residual_scan.py dump/ingest 1212`，扫描 **401 条**（verdicts 401）、疑似 16（**4.0%**）、采纳 16；**只进人工挑选池，未直接写 registry**
- [x] 全文：`fetch_1212.py` → **48 L0/FULL + 4 L1/PARTIAL**；manifest **52/52**，抓后断言 `MISSING == []`（O-15 未复发）
- [x] 评分：4 组（g00–g03 各 13 篇）+ 主会话按标准权重重算 → **S0/A33/B15/C4**，均值 3.711（`build_scored_1212.py` 单点算分与分档）
- [x] 三关：门① **0.294** PASS / 门② **6 个 L1**（任一 ≤4）PASS、未回补 / 门③ **4.42 vs 4.537**（1,100 条入窗、剔除本批）margin **−0.117**、`blockbuster=false`、**0 S**
- [x] 档位留痕：4 篇 ≥4.20 全部记 A + `grade_note`；敏感性（MirR3R EXP 5→4 / MAGE PER 5→4）写入报告 §5.5、`scored.md`、MOC 注记
- [x] 产物：报告 `reports/XR-Daily-Report-2026-12-12.md`、笔记 **48** 篇、`papers/daily/2026-12-12/{7dim-table,scored,run_log}.md`、`MOC-2026-12-12.md`、总索引五处刷新、registry **1988→2040**（先备份 `registry.jsonl.bak-20261212`）
- [x] 发布门 `check_release.py` **PASS**（G1 2040/1598/103 = DATA；G2 四字段 + 窗口三项；G3 泄漏 0；R 4.0% OK；记账 24 批）
- [x] 冒烟 `smoke_hub.mjs 9477` **PASS**（独立端口，`DISK` 与 `DATA` 三项计数一致 2040/1598/103、`lastThree` 含 12-12、`PAGE_ERRORS: none`）；无 O-17 复用端口问题
- [x] **渠道②**：commit `02691b2` → `push_to_github.py --incremental` 变更 **109** → 远端 main **`cdc6e965`** → run **`48853183530` success**（50 s）→ 线上 **200 / 14,006,192 bytes**、`DATA` 2,040/1,598/103、含 `2026-12-12`、LF md5 `85818a120bffd182cc9344f1038f00fe` 与本地 **byte-equal**
- [x] **渠道③**：复用 node `0eBD76vDhz62bdyUlDMgqj`（未新建）→ `import_html.py --node-block-id` 覆盖 → `publish_page.py` → `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**、产物 14,008,847 bytes、`DATA` 2,040/1,598/103、含 12-12
- [x] **渠道①**：`workbuddy_sites_deploy` 仍不在工具集 → 记为**不可用挂账（累计第 53 批）**，未声称已发布；渠道③ 已承担 WorkBuddy 侧发布（**O-18 关闭 → C-21**）

"""
i = s.index("**2026-12-11（非流水线会话")
s = s[:i] + chk + s[i:]

io.open(p, "w", encoding="utf-8").write(s)
print("STATUS patched; lines =", s.count("\n"))
