# -*- coding: utf-8 -*-
"""2026-12-18 STATUS.md 台账更新：最后更新 / 上一轮降级 / 当前库况 / §4 判决 / §5 自检。"""
import io
import shutil

P = "STATUS.md"
shutil.copyfile(P, P + ".bak-20261218")
L = io.open(P, encoding="utf-8").read().split("\n")


def idx(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix):
            return i
    raise SystemExit("NOT FOUND: " + prefix[:60])


NEW_LAST = (
    "- **最后更新**：2026-12-18（**真实运行 · 处理 2026-12-17 周四公告批次 · 重磅日授 S 8 篇 · 主批入馆 54 篇 + backfill-1218 6 篇**："
    "listing `audit_listing_1218.py` 7/7 分类 `declared=got`、最新公告日全部 **2026-12-17**，12-17 组 **614 槽位 / 501 篇唯一**"
    "（CV 204 / GR 19 / HC 32 / MM 11 / RO 100 / AI 227 / IV 21），12-18 组 02:30 `declared=None`（早于 08:00 公告时刻）；"
    "12-16 组复采 710 槽位 / 588 唯一，未入馆 **537** 篇全落上批处置集合（`check_prev1217_1218.py` 三判据成立、摘要覆盖 1.0000、KW 命中 42 全已处置）→ **0 漏网**；"
    "RSS `--no-filter` **753 条**（new 328 / replace 252 / cross 173）、listing 覆盖率 **1.0000**；"
    "甄别 KW 58 + 标题扩展 28 + COOCC 14 = 100 → 人工 keep 38 / drop 62（机器人 23 / LLM 等 15 / 泛 CV 13 / 遥感自驾 7 / 医学 4；未归组 0）；"
    "`old_replace` 27 / `nonxr` 401 / `inreg` 0；残差复核 **401 条判 16（4.0%）采纳 16**；"
    "主批 **54 篇 = 主池 38 + 残差 16**；全文 **60/60 = L0/FULL 57 + PARTIAL 3**（2612.25203 / 2612.25393 / 2612.25479：ar5iv×2 + html×1 仅落地页 chrome）、manifest 1,990→**2,050**（O-15 未复发）；"
    "**S8 / A38 / B6 / C2**、均值 3.860；backfill-1218 6 篇（RSS `replace` 旧稿再公告，A3/B3，最高 4.30 DB-VIO 记 A 带 grade_note）单列；"
    "**评分校准 26 篇**（主批 24 + backfill 2；四组子代理 5 分率 24.5% vs 历史 9.9% 的严重度漂移 → 主会话按统一锚点 `OVERRIDE`，逐条依据见 `build_scored_1218.py`）；"
    "三关 **门① symmetric 0.417 PASS**（2612.25832 vs arXiv:2611.40451；watch 1 对判读非同质、legacy 0.385 仅对照）、"
    "**门② 纯值即达 4 个 L1 PASS**（生成与世界模型 3 / 化身与人体 1 / 空间感知与建图定位 4 / 感知与认知 2；未回补，rescreen_ops=[]）、"
    "**门③ 4.70 vs 4.566**（[2026-11-18, 2026-12-18)、**1,273 条入窗**、剔本批两批 `['2026-12-18','backfill-1218']`）margin **+0.134**、`heavy_day_raw=true`、`blockbuster=true`、`s_awarded=true` → **重磅日授 S 8 篇**"
    "（2612.26114 4.70 / 2612.26671 4.42 / 2612.27150 4.42 / 2612.25705 4.35 / 2612.26381 4.34 / 2612.27228 4.34 / 2612.25196 4.30 / 2612.26339 4.22）；"
    "**敏感性口径**：S 全部依赖 2612.26114（Narcissus 4.70）单篇，其任一 0.20 权重维度（IMP/NOV）5→4 即 **4.50**、任一 0.15 维度（TEC/PER）5→4 即 **4.55**，均 < 4.566 → margin 转负 → **全批 0 S**；"
    "4.70 高于窗口最高 **4.65**（2612.12068，12-10）0.05，**为窗口新最高**；"
    "`check_release` **PASS**（G1 2284/1815/112、G2/G3/G5/G6 PASS、R 4.0% OK、G6 2,050/2,050、记账 **30 批**）；"
    "unittest 38 例 OK、`check_rules`/`health`/`check_audit_guard` PASS；冒烟 **PASS**；"
    "渠道② main **`e03af629`**（commit `03c8ffa` → 增量 192 blob（未变 4,487、删除 0）→ deploy `50134679611` success、CI `50134679676` success）→ 线上 **206 / 11,351,659 bytes**、"
    "`DATA` 2284/1815/112、12-18 卡 54 篇 avg 3.86 max 4.70、backfill-1218 卡 6 篇 avg 3.608 max 4.30、归一化 `meta.generated` 后 md5 `96b628eb…` 判等；"
    "渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布 → 链接 301→www 最终 **200**、产物 **11,353,663 bytes**（平台注入 +2,004）、`DATA` 段 6,912,271 相同且 JSON 判等 True、三计数一致。"
    "详见 `reports/XR-Daily-Report-2026-12-18.md` 与 `papers/daily/2026-12-18/run_log.md`）"
)

i = idx("- **最后更新**：")
old_last = L[i]
L[i] = NEW_LAST
body = old_last.split("：", 1)[1]
L.insert(i + 1, "- **上一轮记录（2026-12-17 流水线批）**：" + body)

i = idx("- **当前库况**：")
L[i] = (
    "- **当前库况**：registry **2,284** / notes **1,815** / daily **112** / MOC 期次 **56**（`MOC-2026-*.md` 56 份）"
    "｜ 最新真实批次 **2026-12-18**（处理 12-17 周四公告组：主批 54 篇 = 主池 38 + 残差采纳 16，S8/A38/B6/C2，均值 3.860；"
    "另 `backfill-1218` 6 篇 A3/B3；门③ 4.70 vs 4.566、margin +0.134、blockbuster=true → 重磅日授 S 8 篇）"
    "｜ 门③ 现算基线 **4.566**（窗口 [2026-11-18, 2026-12-18)、**1,273 条**入窗）"
    "｜ **待处理窗口 = 2026-12-19（周六）02:30**（12-18 周五公告组预计 12-18 08:00 北京时间释放，晚于本次 02:30 运行）"
    "｜ 渠道② 线上 main **`e03af629`**（本批 commit `03c8ffa` → 增量 **192 blob**（未变 4,487、删除 0）→ deploy run `50134679611` **success**、CI `50134679676` **success**）"
    "｜ 线上 **206（Range 11 段）/ 11,351,659 bytes**、含 `id=\"hub-data\"` 与 `const DATA`、`DATA` **2284/1815/112**、12-18 卡 count=54 / avg=3.86 / max=4.70"
    "｜ md5：归一化 `\"generated\":\"…\"` 后双方 `96b628eb…` 判等、字节数相等"
    " ｜ **同步状态核验禁用 git ref 比较**（Git Data API 重建 commit，远端 sha ≠ 本地 sha 属正常）"
    "｜ 渠道③ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` 最终 **HTTP 200**（301→www）、产物 11,353,663 bytes（比本地多 2,004 为平台注入属性与 `inject.js`）、"
    "`DATA` 段 6,912,271 与本地相同（JSON 判等 True）、`DATA` **2,284/1,815/112**、含 12-18 与 backfill-1218"
)

i = idx("- **最近一批**：")
old_recent = L[i]
L[i] = (
    "- **最近一批**：`2026-12-18`（真实批 · 12-17 周四公告组，主批 54 篇 + backfill-1218 6 篇）判 **PASS**（G1 **2284/1815/112** 三计数一致、DATA 同值；"
    "G2 `gates_1218.json` 无缺、四字段齐（`heavy_day_raw=true` / `margin=+0.134` / `blockbuster=true` / `s_awarded=true`）+ 窗口三项留痕"
    "（`this_run_batches_excluded=['2026-12-18','backfill-1218']`）；G3 本批授予 S=True、backfill 记 S=0、泄漏 0；R 残差 **4.0%（16/401）** OK；"
    "G5 批次表行 + 最后更新行 + 明细段齐；**G6 清单 2,050/2,050 一一对应 + 单调性 1,990→2,050** OK）。记账已写入 `data/verdicts.jsonl`（共 **30 批**）。"
    "**读数提示**：门③ today_max **4.70** vs 基线 **4.566**（[2026-11-18, 2026-12-18)、**1,273 条入窗**、剔本批两批）→ margin **+0.134 ≥ 0.05** → **重磅日授 S 8 篇**；"
    "**敏感性**：S 全部依赖 4.70 单篇（Narcissus），任一 0.20 维度降 1 → 4.50、任一 0.15 维度降 1 → 4.55，均 < 4.566 → margin 转负 → 全批 0 S（次高 4.42 不能独立触发）；"
    "4.70 比窗口前最高 4.65（2612.12068）高 0.05，属新窗口最高。门① symmetric **0.417**（2612.25832 vs arXiv:2611.40451；watch 1 对判读非同质、legacy 0.385 仅对照）；"
    "门② **4 个 L1 纯值即达 PASS**（未回补）。上一组 12-16 复采 710/588、未入馆 **537 篇全已处置** → 0 漏网；`backfill-1218` 为 RSS `replace` 旧稿再公告 6 篇"
    "（首发月 2025-07~2026-07，A3/B3，最高 4.30 记 A 带 grade_note），单列、永不记 S、不参与重磅判定。渠道②/③ 均已发布并核验。"
)
L.insert(i + 1, "- **上一批**：" + old_recent.split("：", 1)[1])

old_head = "**2026-12-17（真实运行 · 12-16 周三公告组 · 主批 50 篇 + backfill-1217 5 篇 · 重磅日 2 S）**"
k = idx(old_head)
NEW_CHECK = """**2026-12-18（真实运行 · 12-17 周四公告组 · 主批 54 篇 + backfill-1218 6 篇 · 重磅日 8 S）**

- [x] 漏网对账先行：`audit_listing_1218.py` 7/7 分类 exit 0，最新公告日全 2026-12-17；12-17 组 614 槽位 / 501 唯一（CV 204 / GR 19 / HC 32 / MM 11 / RO 100 / AI 227 / IV 21），12-18 组 `declared=None`；12-16 组复采 710/588、未入馆 537 篇全落上批处置集合（摘要覆盖 1.0000、KW 命中 42 全已处置）→ 0 漏网
- [x] 数据源探测：API（export + arxiv.org）200/200；RSS 200、7 分类 `--no-filter` **753 条**、`lastBuildDate` Thu 17 Dec 2026 05:36:30 UTC；abs 抽检 200 含 Abstract
- [x] RSS `--no-filter` **753 条**（new 328 / replace 252 / cross 173）、listing 覆盖率 501/501 = **1.0000** → 免 id_list
- [x] 甄别：KW 58 + 标题扩展 28 + COOCC 14 = 100 → 人工 keep 38 / drop 62（机器人操作/具身 23 / LLM 安全系统等 15 / 泛 CV 13 / 遥感自驾工业 7 / 医学 4；未归组 0）；`old_replace` 27 篇筛 6 → backfill-1218；`nonxr` 401 / `inreg` 0
- [x] 残差复核：`residual_scan.py dump/ingest 1218` 扫描 **401 条**、疑似 **16 条（4.0%）**、采纳 16（生成与世界模型 7 / 三维表征与渲染 3 / 空间感知与建图定位 3 / 化身与人体 2 / 评测与数据 1）；只报警不入库，采纳者走全流程
- [x] 全文：`fetch_1218.py`（60 篇 = 主批 54 + backfill 6）→ **57 L0/FULL + 3 L0/L1 PARTIAL**（2612.25203 / 2612.25393 ar5iv、2612.25479 html 仅落地页 chrome，chars 2,456–5,007）、无 MISSING/429；manifest 1,990→**2,050**；G6 2,050/2,050
- [x] 评分：4 组子代理（g00–g03：15/15/15/15）产出 `scores_g0X_1218.json` / `notes_digest_g0X_1218.json` 合并 60 篇；**严重度校准**：子代理五维 5 分率 24.5%（1216/1217 为 9.9%）→ 主会话按统一锚点逐篇复核并 `OVERRIDE` **26 篇**；主批 **S8 / A38 / B6 / C2**、均值 3.860；backfill **A3 / B3**、均值 3.608
- [x] 三关：门① **0.417** PASS（watch 1 对：2612.25832 vs arXiv:2611.40451 判读非同质、legacy 0.385 仅对照）；门② **4 个 L1 纯值即达 PASS**（生成与世界模型 3 / 化身与人体 1 / 空间感知与建图定位 4 / 感知与认知 2；未回补）；门③ **4.70 vs 4.566**（[2026-11-18, 2026-12-18)、1,273 条入窗、剔本批两批）margin +0.134、heavy_day_raw=true、blockbuster=true、s_awarded=true → **重磅日授 S 8 篇**（敏感性：Narcissus 任一 0.20 维 5→4 → 4.50、0.15 维 5→4 → 4.55，均 < 4.566 → 0 S；4.70 破窗口前最高 4.65）
- [x] 产物：registry **2,224→2,284**（备份 `registry.jsonl.bak-20261218`）/ notes **1,815**（+58）/ daily **112**（+2）/ MOC 期次 **56**；`MOC-2026-12-18.md` + `MOC-backfill-1218.md` + 总索引（备份 `.bak-20261218`）；报告 `XR-Daily-Report-2026-12-18.md`、`XR-Backfill-Report-1218.md`（§七发布记录已回填）
- [x] 前端：`BATCH_LABELS` 补 `2026-12-18` + `backfill-1218`；`build_frontend.py` verified **2284/1815/112**；内联 JS 块 `node --check` PASS（block1/block2；block0 为 JSON 数据块 `json.loads` PASS）；`smoke_hub.mjs` **PASS**（自选端口 9517 + 独立 profile；DATA=DISK、lastThree 含 12-18、40 卡、隐藏/弹层/排序全 true、`PAGE_ERRORS: none`）
- [x] `check_release.py` **PASS**（G1 2284/1815/112、G2 四字段+窗口、G3 授予 S=True/backfill S=0/泄漏 0、R 4.0% OK、G5 PASS、G6 2,050/2,050；自动记账 30 批）；`check_audit_guard.py` PASS（51 份、违规 0）；`check_rules.py` PASS（R1–R5）；unittest 38 例 OK；`health.py` 无劣化
- [x] 渠道② 实际推送并核验：commit `03c8ffa` → 增量 192 blob（未变 4,487、删除 0）→ main **`e03af629`** → deploy run `50134679611` success、CI `50134679676` success → 线上 206 / 11,351,659 bytes / DATA 2284-1815-112 / 12-18 卡 54 篇 avg 3.86 max 4.70 / backfill-1218 卡 6 篇 avg 3.608 max 4.30；归一化 `meta.generated` 后 md5 `96b628eb…` 判等
- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 301→www 最终 200、产物 11,353,663 bytes（平台注入 +2,004）、DATA 段 6,912,271 相同且 JSON 判等 True、三计数一致（未新建节点）


"""
L.insert(k, NEW_CHECK)
io.open(P, "w", encoding="utf-8").write("\n".join(L))
print("STATUS updated, lines", len(L))
