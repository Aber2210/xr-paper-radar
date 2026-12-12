"""STATUS.md 2026-12-13 状态日更新：顶部最后更新/上一轮记录、当前库况、O-1 挂账数、§4 判决、§5 自检清单。"""
import io, shutil

P = "STATUS.md"
shutil.copyfile(P, P + ".bak-20261213")
L = io.open(P, encoding="utf-8").read().split("\n")
orig = len(L)


def idx(prefix):
    for i, s in enumerate(L):
        if s.startswith(prefix):
            return i
    raise SystemExit("NOT FOUND: " + prefix[:50])


# ① 顶部：把 12-12 的「最后更新」降级为「上一轮记录」，并写新的 12-13 最后更新
i = idx("- **最后更新**：2026-12-12（")
old = L[i]
assert old.startswith("- **最后更新**：2026-12-12"), old[:60]
body = old[len("- **最后更新**："):]          # 以「2026-12-12（…」开头
prev_line = "- **上一轮记录（2026-12-12）**：" + body[len("2026-12-12"):]
new_line = (
    "- **最后更新**：2026-12-13（**状态日 · 0 新稿 · 无新评分 / 无新 Top10 / 不授 S**："
    "12-12（周六）/ 12-13（周日）均为 arXiv `skipDays`，且周日公告组按 00:00 UTC = 08:00 北京时间释放，"
    "**晚于本次 02:30 运行约 5.5 小时** → 属「周末 skipDays + 时刻未到」双重原因，**非抓取失败、非工作日跳空**；"
    "listing（`audit_listing_1213.py`）**7/7 分类 exit 0**、最新公告日**全部 2026-12-11**，"
    "12-11 组复采 **601 槽位 / 485 唯一**（CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7，逐分类 `declared=got`），"
    "`NEW_DAYS=[12-12,12-13]` 两日 `declared=None`/`got=0`；**上一公告组复核 0 漏网**：未入馆 **433 = 485 − 52**，"
    "`check_prev1211_1213.py` 三判据全成立（433 ⊂ `newday_1212`；433 ⊂ `xr_pool_1212`∪`nonxr_1212`∪`old_replace_1212`；"
    "`missed ∩ registry = ∅`），摘要覆盖 **433/433 = 1.0000**、摘要级 KW 命中 **35 篇全部已在上批处置集合**；"
    "**八路互证**：缓存穿透 `recent?cb=1213a`（12-11）/ `pastweek` 7/7（12-11）/ 跨学科 math.AP·cs.CL·physics.optics 3/3（12-11）/ "
    "API `export` 与 `arxiv.org` **双主机 200**、`published` 前沿 **2026-12-10**、`submittedDate` 12-12 与 12-13（cs.CV、cs.AI）"
    "**total 全 0** / RSS `OK_CATS=7/7`、`WROTE=13` 但 cs.AI 403 条与上批 741 条比对 **`cur_only=0` → 陈旧 feed**"
    "（`pubDate` 全为 `Sat, 12 Dec 2026 00:00:00 -0500`）/ `arxiv.org/abs/2612.16144` 抽检 200 含 Abstract；"
    "`check_release` **N/A**（G1 **2040/1598/104** 三计数 = DATA；G2 `gates_1213.json` 状态日分支 + 窗口字段齐；"
    "G3 授 S=False、泄漏 0；R 不适用（无 `nonxr_1213`，**未补造** `residual_1213.json`）；G5 状态日行与最后更新行齐 → OK，"
    "自动记账 → **25 批**）；冒烟 **PASS**（独立端口，`DISK`=`DATA` **2040/1598/104**、`lastThree` 含 12-13、`PAGE_ERRORS: none`）；"
    "**门③ 现算 4.537**（窗口 [2026-11-13, 2026-12-13)、**1,133 条入窗**、无本批追加批）—— `today_max/margin=null`、四布尔全 false，"
    "**与上批同值属巧合**（出窗 11-12 与入窗 12-12 批 52 条均未改变 Top10 集合），不是「未现算」；"
    "详细口径见 `papers/daily/2026-12-13/run_log.md` 与 `reports/XR-Daily-Report-2026-12-13.md`）"
)
L[i] = new_line
L.insert(i + 1, prev_line)

# ② 当前库况行
i = idx("- **当前库况**：")
L[i] = (
    "- **当前库况**：registry **2,040** / notes **1,598** / daily **104** / MOC 期次 **52**"
    "（`MOC-2026-*.md` 52 份；目录含索引与备份共 99 个文件）｜ 最新真实批次 **2026-12-12**"
    "（52 篇 = 主池 36 + 残差采纳 16，S0/A33/B15/C4，门③ margin −0.117、blockbuster=false，0 篇 S）｜ "
    "12-13 为**状态日**（无新稿、无新评分，daily 目录仅含 7dim 前沿参考与 run_log）｜ "
    "门③ 现算基线 **4.537**（窗口 [2026-11-13, 2026-12-13)、**1,133 条**入窗）｜ "
    "**待处理窗口 = 2026-12-15（周二）02:30**（12-14 周一的 02:30 仍早于 08:00 公告时刻；"
    "周末 12-12/12-13 提交 + 12-14 周一提交预计于周一 08:00 一并释放，周二首次可见）｜ "
    "渠道② 线上 main **`61291d45`**（本批 commit `fb24a86` → 增量 **25 blob**（未变 4,018、删除 0）→ "
    "deploy run `49011628208` **success**）｜ 线上 **200 / 14,027,160 bytes**、含 `const DATA` 与 `2026-12-13`、"
    "与本地 LF 归一化 **byte-equal**（md5 `f4d8212a…`）｜ **同步状态核验禁用 git ref 比较**"
    "（Git Data API 重建 commit，远端 sha ≠ 本地 sha 属正常；本地无 `origin/main` ref，`git log origin/main..HEAD` "
    "为空属**假象**，必须用 `gh api /repos/.../commits`）｜ 渠道③ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` "
    "**HTTP 200**（跟随 301 → www）、产物 14,029,815 bytes（比本地多 1,917 字符为平台注入 `data-page-node-id` 属性，"
    "`DATA` 段长度 2,285,514 与本地一致）、`DATA` **2,040/1,598/104**、含 12-13"
)

# ③ O-1 挂账计数 53 → 54
i = idx("| O-1 | 渠道①")
L[i] = (
    L[i].replace("累计 **53 批**（2026-10-21 ~ 12-12", "累计 **54 批**（2026-10-21 ~ 12-13")
    .replace("渠道① 旧域名本批未再复测", "渠道① 旧域名本批**复测仍 403 / 3,174 bytes**")
)

# ④ §4 判决：新增 12-13 N/A，12-12 降级为上一批
i = idx("- **最近一批**：`2026-12-12`")
L[i] = "- **上一批**：`2026-12-12`" + L[i][len("- **最近一批**：`2026-12-12`"):]
L.insert(i, (
    "- **最近一批**：`2026-12-13`（周日状态日 · 周末 `skipDays` 且早于公告时刻）判 **N/A**"
    "（G1 **2040/1598/104** 三计数一致、DATA 同值；G2 `gates_1213.json` 走状态日分支（`today_max=null`）、"
    "`window_excludes_*` 三项齐、`this_run_batches_excluded=['2026-12-13']`；G3 授予 S=False、backfill 记 S=0、泄漏 0（本批无新稿）；"
    "R 残差「不适用」（状态日无 `nonxr` 池，**未补造** `residual_1213.json`）；G4 冒烟 **PASS**（104 卡、`lastThree` 含 12-13）；"
    "G5 批次表行 + 最后更新行齐）。记账已写入 `data/verdicts.jsonl`（共 **25 批**）。"
    "**读数提示**：门③ 现算 **4.537**（[2026-11-13, 2026-12-13)、**1,133 条入窗**、无追加批），较上批 **同值**——"
    "出窗 11-12（无条目进 Top10）与入窗 12-12 批 52 条（最高 4.42 < 4.537）**均未改变 Top10 集合**，故均分不变；"
    "**同值属巧合，已现算**。`today_max/margin=null`、四布尔全 false，**不构成任何重磅判断**。"
    "**性质说明**：本次是「周末 `skipDays` + 时刻未到」**双重原因**；12-11 组 485 唯一稿已由 12-12 批消化 52 篇，"
    "其余 **433 篇逐篇复核 0 漏网**；RSS `WROTE=13` 为 cs.AI 陈旧 feed（`cur_only=0`），**未计入候选**。"
    "**0 处 OVERRIDE / 0 篇新评分 / 0 条 registry 变更**。"
))

# ⑤ §5 自检清单
i = idx("## 5. 每轮自检清单（收尾前逐条打勾）")
assert L[i + 1] == ""
block = [
    "",
    "**2026-12-13（状态日 · 0 新稿 · 12-11 组复采 0 漏网）**",
    "",
    "- [x] 对账先于拉取：`audit_listing_1213.py` **7/7 exit 0**，最新公告日**全部 2026-12-11**，12-11 组 **601 槽位 / 485 唯一**；`NEW_DAYS=[12-12,12-13]` 两日 `declared=None`/`got=0`（周六/周日 `skipDays`）",
    "- [x] 上一公告组（12-11）复采逐分类 `declared=got`（208/11/18/3/94/260/7）→ 未入馆 **433**，`check_prev1211_1213.py` 三判据全成立 + 摘要覆盖 **1.0000** + KW 命中 35 篇全在处置集合 → **`unhandled=0`、0 漏网无 backfill**",
    "- [x] 八路互证：listing / 缓存穿透 `cb=1213a` / `pastweek` 7/7 / 跨学科 3/3 / API 双主机 200 + 前沿 12-10 / API `submittedDate` 12-12·12-13 total 0 / RSS 7 分类（cs.AI `cur_only=0` 陈旧 feed）/ `abs` 抽检 200 → 一致",
    "- [x] 残差复核：**不适用**（无 `nonxr_1213`），**未补造** `residual_1213.json`；今日 RSS 13 条 KW 命中全属陈旧 feed，未计入",
    "- [x] 门③ **现算 4.537**（[2026-11-13, 2026-12-13)、**1,133 条入窗**、无追加批）；`today_max=null`、`margin=null`、四布尔全 false → **不授 S**；与上批同值已注明属巧合",
    "- [x] 产物：`papers/daily/2026-12-13/{7dim-table,run_log}.md`（7dim 为上一批 52 篇前沿参考）、`reports/XR-Daily-Report-2026-12-13.md`；registry **未变更**（2040）、notes **未新增**（1598）",
    "- [x] 总索引五处：顶部文献库/批次叙述行 + 状态注记段 + 速查入口（最新运行状态 / 上一期）+ 批次表「—」占位行 + `最后更新` 行（备份 `MOC-总索引.md.bak-20261213`）",
    "- [x] 前端：`BATCH_LABELS` 补 12-13 标签 → `build_frontend.py` `verified {'papers':2040,'notes':1598,'batches':104}`；两块内联脚本 `node --check` SYNTAX_OK",
    "- [x] 发布门 `check_release.py` **N/A**（G1/G2/G3/G5 全 PASS；R 不适用；记账 **25 批**）；`check_audit_guard.py` PASS（46 份 / 守卫 28 / 违规 0）",
    "- [x] 冒烟 `smoke_hub.mjs`（未指定端口 → 自动选空闲口）**PASS**（`DISK`=`DATA` 2040/1598/104、104 卡、`lastThree` 含 12-13、排序/隐藏/弹层全通过、`PAGE_ERRORS: none`）",
    "- [x] **渠道②**：commit `fb24a86` → `push_to_github.py --incremental` 变更 **25** → 远端 main **`61291d45`** → run **`49011628208` success** → 线上 **200 / 14,027,160 bytes**、含 `const DATA` 与 `2026-12-13`、LF md5 `f4d8212a…` 与本地 **byte-equal**",
    "- [x] **渠道③**：复用 node `0eBD76vDhz62bdyUlDMgqj`（未新建）→ `import_html.py --node-block-id` 覆盖 → `publish_page.py` → **HTTP 200**（跟随 301 → www）、产物 14,029,815 bytes、`DATA` 段与本地同长（2,285,514）、`DATA` **2,040/1,598/104**、含 12-13",
    "- [x] **渠道①**：`workbuddy_sites_deploy` 仍不在工具集；旧域名复测 **403 / 3,174 bytes** → 记**不可用挂账（累计第 54 批）**，未声称已发布",
]
L[i + 1:i + 1] = block

io.open(P, "w", encoding="utf-8").write("\n".join(L))
print("STATUS lines %d -> %d" % (orig, len(L)))
for probe in ["- **最后更新**：2026-12-13", "- **上一轮记录（2026-12-12）**", "累计 **54 批**",
              "- **最近一批**：`2026-12-13`", "**2026-12-13（状态日", "daily **104**"]:
    print("CHECK", probe, "->", sum(1 for x in L if probe in x))
