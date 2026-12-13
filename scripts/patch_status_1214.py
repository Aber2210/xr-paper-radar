"""2026-12-14 STATUS.md 台账更新：最后更新 / 上一轮记录降级 / 库况 / O-1 挂账 / §4 判决 / §5 自检。"""
import io, shutil

P = "STATUS.md"
shutil.copyfile(P, P + ".bak-20261214")
L = io.open(P, encoding="utf-8").read().split("\n")
orig = len(L)


def idx(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix):
            return i
    raise SystemExit("NOT FOUND: " + prefix[:60])


NEW_LAST = (
    "- **最后更新**：2026-12-14（**状态日 · 0 新稿 · 连续第 2 个 · 无新评分 / 无新 Top10 / 不授 S**："
    "12-12（周六）/ 12-13（周日）为 arXiv `skipDays`；12-14（周一）公告组按 00:00 UTC = 08:00 北京时间释放，"
    "**晚于本次 02:30 运行约 5.5 小时** → 属「周末 skipDays + 周一时刻未到」，**非工作日跳空、非上游停摆**"
    "（API 双主机 200、abs 200 已证站点可读）；listing（`audit_listing_1214.py`）**7/7 分类 exit 0**、"
    "最新公告日**全部 2026-12-11**，12-11 组复采 **601 槽位 / 485 唯一**（CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / "
    "AI 260 / IV 7，逐分类 `declared=got`），`NEW_DAYS=[12-12,12-13,12-14]` 三日 `declared=None`/`got=0`；"
    "**上一公告组复核 0 漏网**：未入馆 **433 = 485 − 52**，`check_prev1211_1214.py` 三判据全成立"
    "（433 ⊂ `newday_1212`；433 ⊂ `xr_pool_1212`∪`nonxr_1212`∪`old_replace_1212`；`missed ∩ registry = ∅`），"
    "摘要覆盖 **433/433 = 1.0000**、摘要级 KW 命中 **35 篇全部已在上批处置集合**；"
    "**八路互证**：缓存穿透 `recent?cb=1214a`（12-11）/ `pastweek` 7/7（12-11）/ 跨学科 "
    "math.AP·cs.CL·physics.optics 3/3（12-11）/ API `export` 与 `arxiv.org` **双主机 200**、`published` 前沿 "
    "**2026-12-10**、`submittedDate` 12-12/12-13/12-14（cs.CV、cs.AI）**六个查询 total 全 0** / "
    "RSS `fetch_rss.py` **`WROTE=0`、`OK_CATS=7/7`** —— 七分类**全空源**（`lastBuildDate` Sun, 13 Dec 05:00 UTC），"
    "**本次无陈旧 feed 陷阱**（cs.AI 亦 0 条目，区别于 12-13 的 403 条陈旧 feed）/ `arxiv.org/abs/2612.16144` 抽检 200 含 Abstract；"
    "`check_release` **N/A**（G1 **2040/1598/105** 三计数 = DATA；G2 `gates_1214.json` 状态日分支 + 窗口字段齐；"
    "G3 授 S=False、泄漏 0；R 不适用（无 `nonxr_1214`，**未补造** `residual_1214.json`）；"
    "G5 状态日行与最后更新行齐 → OK；**G6 清单 1,806 条 / .txt 1,806 一一对应** → OK；自动记账 → **26 批**）；"
    "冒烟 **PASS**（自选端口 9481、独立 profile，`DISK`=`DATA` **2040/1598/105**、`lastThree` 含 12-14、`PAGE_ERRORS: none`）；"
    "**门③ 现算 4.537**（窗口 [2026-11-14, 2026-12-14)、**1,133 条入窗**、无本批追加批）—— `today_max/margin=null`、"
    "四布尔全 false，**与上批同值属巧合**（出窗日 11-13 与入窗日 12-13 在 registry 中**各 0 条**，Top10 集合未变），"
    "不是「未现算」；详细口径见 `papers/daily/2026-12-14/run_log.md` 与 `reports/XR-Daily-Report-2026-12-14.md`）"
)

i = idx("- **最后更新**：")
old_last = L[i]
L[i] = NEW_LAST
body = old_last.split("：", 1)[1]
L.insert(i + 1, "- **上一轮记录（2026-12-13）**：" + body)

# 库况
i = idx("- **当前库况**：")
L[i] = (
    "- **当前库况**：registry **2,040** / notes **1,598** / daily **105** / MOC 期次 **52**"
    "（`MOC-2026-*.md` 52 份）｜ 最新真实批次 **2026-12-12**（52 篇 = 主池 36 + 残差采纳 16，S0/A33/B15/C4，"
    "门③ margin −0.117、blockbuster=false，0 篇 S）｜ **12-13 / 12-14 为连续两个状态日**（无新稿、无新评分，"
    "daily 目录仅含 7dim 前沿参考与 run_log）｜ 门③ 现算基线 **4.537**（窗口 [2026-11-14, 2026-12-14)、**1,133 条**入窗）"
    "｜ **待处理窗口 = 2026-12-15（周二）02:30**（周末 12-12/12-13 + 12-14 周一提交预计于周一 08:00 一并释放，"
    "12-14 的 02:30 早于该时刻）｜ 渠道② 线上 main **`151cbe1f`**（本批 commit `67c0a34` → 增量 **26 blob**"
    "（未变 4,045、删除 0）→ deploy run `49148139285` **success**，2m14s）｜ 线上 **200 / 14,048,527 bytes**、"
    "含 `const DATA` 与 `2026-12-14`、与本地 LF 归一化 **byte-equal**（md5 `ede86627…`）、`DATA` **2040/1598/105**、"
    "12-14 卡 count=0 + refPapers=52 ｜ **同步状态核验禁用 git ref 比较**（Git Data API 重建 commit，远端 sha ≠ 本地 sha 属正常）"
    "｜ 渠道③ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**（`curl -L` 跟随 301 → www）、"
    "产物 14,051,182 bytes（比本地多 2,655 字符为平台注入 `data-page-node-id` 等属性，`DATA` 段长度与本地差 87 字符）、"
    "`DATA` **2,040/1,598/105**、含 12-14"
)

# O-1 挂账
i = idx("| O-1 |")
L[i] = L[i].replace("累计 **54 批**（2026-10-21 ~ 12-13", "累计 **55 批**（2026-10-21 ~ 12-14")
L[i] = L[i].replace("渠道① 旧域名本批**复测仍 403 / 3,174 bytes**", "渠道① 旧域名本批**复测仍 403 / 3,174 bytes**（12-14 现测，工具集仍无 `workbuddy_sites_deploy`）")

# §4 判决：最近一批 -> 上一批，并插入新最近一批
i = idx("- **最近一批**：`2026-12-13`")
L[i] = L[i].replace("- **最近一批**：`2026-12-13`", "- **上一批**：`2026-12-13`", 1)
NEW_JUDGE = (
    "- **最近一批**：`2026-12-14`（周一状态日 · 周末 `skipDays` + 公告时刻未到）判 **N/A**"
    "（G1 **2040/1598/105** 三计数一致、DATA 同值；G2 `gates_1214.json` 走状态日分支（`today_max=null`）、"
    "`window_excludes_*` 三项齐、`this_run_batches_excluded=['2026-12-14']`；G3 授予 S=False、backfill 记 S=0、泄漏 0"
    "（本批无新稿）；R 残差「不适用」（状态日无 `nonxr` 池，**未补造** `residual_1214.json`）；"
    "G4 冒烟 **PASS**（105 卡、`lastThree` 含 12-14）；G5 批次表行 + 最后更新行齐；**G6 清单 1,806/1,806 一一对应 + 必填字段齐**）。"
    "记账已写入 `data/verdicts.jsonl`（共 **26 批**）。**读数提示**：门③ 现算 **4.537**"
    "（[2026-11-14, 2026-12-14)、**1,133 条入窗**、无追加批），**与上批同值**——出窗日 11-13 与入窗日 12-13 "
    "在 registry 中**各 0 条**，窗口内条目数与 Top10 集合均未变，故均分不变；**同值属巧合，已现算**。"
    "`today_max/margin=null`、四布尔全 false，**不构成任何重磅判断**。"
    "**性质说明**：本次是「周末 `skipDays`（12-12/12-13）+ 周一时刻未到（12-14 组 08:00 释放）」；"
    "12-11 组 485 唯一稿已由 12-12 批消化 52 篇，其余 **433 篇逐篇复核 0 漏网**；"
    "RSS 七分类**全空源**（`WROTE=0`），既无新公告也无陈旧 feed 重戳，**不存在把旧稿误计新稿的风险**。"
    "**0 处 OVERRIDE / 0 篇新评分 / 0 条 registry 变更**。"
)
L.insert(i, NEW_JUDGE)

# §5 自检清单
i = idx("## 5. 每轮自检清单（收尾前逐条打勾）")
BLOCK = [
    "",
    "**2026-12-14（状态日 · 每日流水线）**",
    "",
    "- [x] 漏网对账先行：`audit_listing_1214.py` 7/7 分类 exit 0，最新公告日全 12-11；三日组 `declared=None`；未入馆 433 篇摘要覆盖 1.0000、KW 命中 35 篇全在上批处置集合 → 0 漏网",
    "- [x] 数据源探测：API 双主机 200、前沿 12-10；`submittedDate` 12-12/12-13/12-14 六查询 total 全 0；RSS `WROTE=0 OK_CATS=7/7` 全空源（无陈旧 feed）；abs 抽检 200",
    "- [x] 残差复核：状态日不适用（无 `nonxr_1214`），**未补造** `residual_1214.json`；rate 跟踪连续 5 批低位（4.0%）",
    "- [x] 门③ 现算：4.537（[2026-11-14, 2026-12-14)、1,133 条入窗、无追加批）；`gates_1214.json` 保留 `heavy_day_raw`/`margin`/`blockbuster`/`s_awarded` 四字段",
    "- [x] 产物：`papers/daily/2026-12-14/{7dim-table.md,run_log.md}`、`reports/XR-Daily-Report-2026-12-14.md`、总索引五处（顶部叙述 / 状态注记 / 速查入口 / 最后更新 / 批次表行，备份 `.bak-20261214`）",
    "- [x] 前端：`build_frontend.py` verified **2040/1598/105**；内联两块 script `node --check` OK；`smoke_hub.mjs` **PASS**（DATA=DISK、lastThree 含 12-14、零页面异常）",
    "- [x] `check_release.py` **N/A**（G1/G2/G3/G5 PASS、G6 1,806/1,806 OK，自动记账 26 批）；无 `--record` 手填",
    "- [x] 渠道① 现测不可用（工具集无 `workbuddy_sites_deploy`、站点 403/3,174 bytes）→ 第 **55** 批挂账，未声称已发布",
    "- [x] 渠道② 实际推送并核验：commit `67c0a34` → 增量 26 blob → main **`151cbe1f`** → deploy `49148139285` success → 线上 200 / 14,048,527 bytes / md5 `ede86627…` = 本地 LF 归一化版",
    "- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 200、产物 14,051,182 bytes、DATA 三计数一致（未新建节点，链接恒定）",
    "",
]
L[i + 1:i + 1] = BLOCK

io.open(P, "w", encoding="utf-8").write("\n".join(L))
print("STATUS lines %d -> %d" % (orig, len(L)))
for probe in ["- **最后更新**：2026-12-14", "- **上一轮记录（2026-12-13）**", "- **当前库况**：registry **2,040** / notes **1,598** / daily **105**",
              "累计 **55 批**", "- **最近一批**：`2026-12-14`", "**2026-12-14（状态日 · 每日流水线）**"]:
    print("CHECK", probe[:36], "->", sum(1 for x in L if probe in x))
