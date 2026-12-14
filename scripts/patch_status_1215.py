"""2026-12-15 STATUS.md 台账更新：最后更新 / 上一轮记录降级 / 库况 / O-1 挂账 / §4 判决 / §5 自检。"""
import io
import shutil

P = "STATUS.md"
shutil.copyfile(P, P + ".bak-20261215")
L = io.open(P, encoding="utf-8").read().split("\n")
orig = len(L)


def idx(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix):
            return i
    raise SystemExit("NOT FOUND: " + prefix[:60])


NEW_LAST = (
    "- **最后更新**：2026-12-15（**真实运行 · 处理 2026-12-14 周一合并公告批次（周末 12-12/12-13 `skipDays` 积压）· 入馆 39 篇 · 非重磅日 0 S**："
    "listing `audit_listing_1215.py` 7/7 exit 0、最新公告日全部 **2026-12-14**，12-14 组 **593 槽位 / 490 唯一**"
    "（CV 167 / GR 5 / HC 41 / MM 4 / RO 90 / AI 268 / IV 18，逐分类 `declared=got`）；12-12/12-13/12-15 组 `declared=None`/`got=0`；"
    "上一组 12-11 复采 601/485，未入馆 433 篇全部落上批处置集合（`check_prev1211_1215.py` 三判据成立、摘要覆盖 1.0000、KW 命中 35 全已处置）→ **0 漏网无 backfill**；"
    "RSS `--no-filter` **712 条**（new 338 / replace 222 / cross 152，`published` 全 2026-12-14）、listing 覆盖率 **1.0000**（490/490）；"
    "KW 43 + 标题扩展 19 + COOCC 11 = 73 → 人工定稿 39（drop 43，未归组 0）；残差复核 **417 条判 9（2.2%）采纳 9**；"
    "全文 **39/39 L0/FULL**、manifest 1,806→**1,845**（O-15 未复发）；**S0 / A23 / B11 / C5**、均值 3.602；"
    "三关 **门① 0.500 PASS**（watch 2 对非同质）、**门② 7 个 L1 PASS**、**门③ 4.37 vs 4.530**"
    "（[2026-11-15, 2026-12-15)、1,105 条入窗、剔本批）margin −0.160、blockbuster=false → **0 S**（3 篇 ≥4.20 记 A†：PolySplat 4.37 / WorldMemory 4.35 / EPO 4.22）；"
    "`check_release` **PASS**（G1 2079/1632/106、G2/G3/G5 PASS、R 2.2% OK、G6 1,845/1,845、记账 **27 批**）；冒烟 **PASS**；"
    "渠道② main **`40319489`** → deploy `49368354111` success → 线上 **200 / 10,551,367 bytes / md5 `def6c1b8…` = 本地 LF 归一化**；"
    "渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布 → 200、产物 DATA 三计数一致；渠道① 403/3,174 bytes 第 **56** 批挂账。"
    "详见 `reports/XR-Daily-Report-2026-12-15.md` 与 `papers/daily/2026-12-15/run_log.md`）"
)

i = idx("- **最后更新**：")
old_last = L[i]
L[i] = NEW_LAST
body = old_last.split("：", 1)[1]
L.insert(i + 1, "- **上一轮记录（2026-12-14 20:00 代码质量整改批，非流水线）**：" + body)

# 库况
i = idx("- **当前库况**：")
L[i] = (
    "- **当前库况**：registry **2,079** / notes **1,632** / daily **106** / MOC 期次 **53**（`MOC-2026-*.md` 53 份）"
    "｜ 最新真实批次 **2026-12-15**（处理 12-14 周一合并公告组，39 篇 = 主池 30 + 残差采纳 9，S0/A23/B11/C5，均值 3.602，"
    "门③ margin −0.160、blockbuster=false，0 篇 S）｜ 门③ 现算基线 **4.530**（窗口 [2026-11-15, 2026-12-15)、**1,105 条**入窗）"
    "｜ **待处理窗口 = 2026-12-16（周三）02:30**（12-15 周二公告组预计 12-15 08:00 北京时间释放，晚于本次 02:30 运行）"
    "｜ 渠道② 线上 main **`40319489`**（本批 commit `c2fed61` → 增量 **122 blob**（未变 4,074、删除 0）→ deploy run `49368354111` **success**）"
    "｜ 线上 **200 / 10,551,367 bytes**、含 `id=\"hub-data\"` 与 `const DATA`、与本地 LF 归一化 **byte-equal**"
    "（md5 `def6c1b86ac8c1e2312a3276ddeaf3d7`）、`DATA` **2079/1632/106**、12-15 卡 count=39 / avg=3.602 / max=4.37"
    " ｜ **同步状态核验禁用 git ref 比较**（Git Data API 重建 commit，远端 sha ≠ 本地 sha 属正常）"
    "｜ 渠道③ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**（`curl -L` 跟随 301 → www）、"
    "产物 10,553,371 bytes（比本地多 2,004 字符为平台注入 `data-page-node-id` 等属性与 `inject.js` 标签）、"
    "`DATA` 段长度 6,416,906 与本地相同（JSON 判等 True）、`DATA` **2,079/1,632/106**、含 12-15"
)

# O-1 挂账
i = idx("| E-1 |")
c1 = L[i].count("累计 **55 批**（2026-10-21 ~ 12-14")
c2 = L[i].count("（12-14 现测，工具集仍无 `workbuddy_sites_deploy`）")
print("O-1 replacements:", c1, c2)
assert c1 == 1 and c2 == 1
L[i] = L[i].replace("累计 **55 批**（2026-10-21 ~ 12-14", "累计 **56 批**（2026-10-21 ~ 12-15")
L[i] = L[i].replace("（12-14 现测，工具集仍无 `workbuddy_sites_deploy`）", "（12-15 现测，工具集仍无 `workbuddy_sites_deploy`）")

# §4 判决：最近一批 -> 上一批，并插入新最近一批
i = idx("- **最近一批**：`2026-12-14`")
L[i] = L[i].replace("- **最近一批**：`2026-12-14`", "- **上一批**：`2026-12-14`", 1)
NEW_JUDGE = (
    "- **最近一批**：`2026-12-15`（真实批 · 12-14 周一合并公告组）判 **PASS**"
    "（G1 **2079/1632/106** 三计数一致、DATA 同值；G2 `gates_1215.json` 无缺、四字段齐"
    "（`heavy_day_raw=false` / `margin=−0.160` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项留痕"
    "（`this_run_batches_excluded=['2026-12-15']`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；"
    "R 残差 **2.2%（9/417）** OK；G4 冒烟 **PASS**（106 卡、`lastThree` 含 12-15、三计数=磁盘）；"
    "G5 批次表行 + 最后更新行齐；**G6 清单 1,845/1,845 一一对应 + 必填字段齐**）。记账已写入 `data/verdicts.jsonl`（共 **27 批**）。"
    "**读数提示**：门③ today_max **4.37** vs 基线 **4.530**（[2026-11-15, 2026-12-15)、**1,105 条入窗**、剔本批）→ margin **−0.160**，"
    "非重磅日；3 篇 ≥4.20 按 `grade_caliber` 统一记 A（A† 标注），不授 S。上一组 12-11 复核 0 漏网（433 篇全已处置），本批无 backfill。"
    "渠道②/③ 均已发布并核验，渠道① 403 记第 56 批挂账。"
)
L.insert(i, NEW_JUDGE)

# §5 自检清单
i = idx("## 5. 每轮自检清单（收尾前逐条打勾）")
BLOCK = [
    "",
    "**2026-12-15（真实运行 · 12-14 周一合并公告组 · 39 篇 · 0 S）**",
    "",
    "- [x] 漏网对账先行：`audit_listing_1215.py` 7/7 分类 exit 0，最新公告日全 2026-12-14；12-14 组 593 槽位 / 490 唯一、逐分类 `declared=got`；12-12/12-13/12-15 组 `declared=None`；上一组 12-11 未入馆 433 篇全部已处置 → 0 漏网无 backfill",
    "- [x] 数据源探测：API 双主机 200、前沿 12-11；RSS cs.CV 200（261 items、`lastBuildDate` Mon 14 Dec 05:03 UTC）；abs `2612.16144` 抽检 200 含 Abstract",
    "- [x] RSS `--no-filter` **712 条**（new 338 / replace 222 / cross 152，`published` 全 2026-12-14），listing 覆盖率 490/490 = **1.0000**",
    "- [x] 甄别：KW 43 + 标题扩展 19 + COOCC 11 = 73 → `nonxr` 417 / `old_replace` 23 / `coocc_dropped` 3 / `inreg` 0；人工定稿池 82（73 + 残差 9）→ keep 39 / drop 43（未归组 0）",
    "- [x] 残差复核：`residual_scan.py dump/ingest 1215` 扫描 **417 条**、疑似 **9 条（2.2%，近 6 批低位）**、采纳 9；只报警不入库，采纳者走全流程",
    "- [x] 全文：`fetch_1215.py` → **39/39 L0/FULL**，无 PARTIAL/失败/429；manifest 1,806→**1,845**（39/39，O-15 未复发）；G6 1,845/1,845",
    "- [x] 评分：4 组（10/10/10/9）× 主会话按标准权重重算 → **S0 / A23 / B11 / C5**，均值 3.602、中位 3.77；3 篇 ≥4.20（PolySplat 4.37 / WorldMemory 4.35 / EPO 4.22）记 A†",
    "- [x] 三关：门① **0.500** PASS（watch 2 对非同质，legacy 0.429 仅对照）；门② **7 个 L1** PASS（纯值即达、未回补）；门③ **4.37 vs 4.530**（[2026-11-15, 2026-12-15)、1,105 条入窗、剔本批）margin −0.160、blockbuster=false → 0 S",
    "- [x] 产物：registry **2,040→2,079**（备份 `.bak-20261215`）/ notes **1,632** / daily **106** / MOC 期次 **53**；`MOC-2026-12-15.md` + 总索引五处（备份 `MOC-总索引.md.bak-20261215`）；报告 31,858 字符（§七已回填）",
    "- [x] 前端：`build_frontend.py` verified **2079/1632/106** + `BATCH_LABELS` 补 12-15；内联 script `node --check` OK；`smoke_hub.mjs` **PASS**（自选端口 + 独立 profile，DATA=DISK、lastThree 含 12-15、零页面异常）",
    "- [x] `check_release.py` **PASS**（G1 2079/1632/106、G2 四字段+窗口、G3 授予 S=False/泄漏 0、R 2.2% OK、G5 PASS、G6 1,845/1,845；自动记账 27 批）",
    "- [x] 渠道① 现测不可用（工具集无 `workbuddy_sites_deploy`、站点 403/3,174 bytes）→ 第 **56** 批挂账，未声称已发布",
    "- [x] 渠道② 实际推送并核验：commit `c2fed61` → 增量 122 blob → main **`40319489`** → deploy run `49368354111` success → 线上 200 / 10,551,367 bytes / md5 `def6c1b8…` = 本地 LF 归一化 / DATA 2079-1632-106 / 12-15 卡 39",
    "- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 200、产物 10,553,371 bytes（平台注入 +2,004）、DATA 段 6,416,906 相同且 JSON 判等 True、三计数一致（未新建节点）",
    "",
]
L[i + 1:i + 1] = BLOCK

io.open(P, "w", encoding="utf-8").write("\n".join(L))
print("STATUS lines", orig, "->", len(L))
for probe in ["- **最后更新**：2026-12-15", "- **上一轮记录（2026-12-14 20:00 代码质量整改批，非流水线）**",
              "- **当前库况**：registry **2,079** / notes **1,632** / daily **106**", "累计 **56 批**",
              "- **最近一批**：`2026-12-15`", "**2026-12-15（真实运行 · 12-14 周一合并公告组 · 39 篇 · 0 S）**"]:
    print("CHECK", probe[:30], "->", sum(1 for x in L if probe in x))
