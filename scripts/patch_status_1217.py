# -*- coding: utf-8 -*-
"""2026-12-17 STATUS.md 台账更新：最后更新 / 上一轮降级 / 库况 / 最近一批 / §5 自检。"""
import io
import shutil

P = "STATUS.md"
shutil.copyfile(P, P + ".bak-20261217")
L = io.open(P, encoding="utf-8").read().split("\n")


def idx(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix):
            return i
    raise SystemExit("NOT FOUND: " + prefix[:60])


NEW_LAST = (
    "- **最后更新**：2026-12-17（**真实运行 · 处理 2026-12-16 周三公告批次 · 重磅日授 S 2 篇 · 主批入馆 50 篇 + backfill-1217 5 篇**："
    "listing `audit_listing_1217.py` 7/7 分类 `declared=got`、最新公告日全部 **2026-12-16**，12-16 组 **710 槽位 / 588 篇唯一**"
    "（CV 234 / GR 10 / HC 35 / MM 11 / RO 110 / AI 298 / IV 12），12-17 组 02:30 `declared=None`（早于 08:00 公告时刻）；"
    "12-15 组复采 1,168 槽位 / 1,001 唯一，未入馆 **920** 篇全落上批处置集合（`check_prev1216_1217.py` 摘要覆盖 1.0000、KW 命中 86 全已处置）→ **0 漏网**；"
    "RSS `--no-filter` **859 条**（new 412 / replace 271 / cross 176）、listing 覆盖率 **1.0000**；"
    "甄别 KW 59 + 标题扩展 27 + COOCC 13 = 99（COOCC 挡 12）→ 池 99 + 残差采纳 15 = 114 → 人工 **keep 50 / drop 64**（未归组 0）；"
    "残差复核扫描 **488 条判 15（3.07%）采纳 15**；主批 **50 篇 = 主池 35 + 残差 15**；全文 **55/55 L0/FULL**（无 PARTIAL）、manifest 1,935→**1,990**（O-15 未复发）；"
    "**S2 / A33 / B9 / C6**、均值 3.624；三关 **门① symmetric 0.545 PASS**（2612.23577 vs arXiv:2611.35287；watch 4 对均非同质、legacy 0.571）、"
    "**门② 4 个 L1 纯值即达 PASS**（未回补，rescreen_ops=[]）、**门③ 4.65 vs 4.551**（[2026-11-17, 2026-12-17)、1,234 条入窗、剔本批两批）"
    "margin **+0.099**、`heavy_day_raw=true`、`blockbuster=true`、`s_awarded=true` → **重磅日授 S 2 篇**（CROSS 2 4.65 / JODY 4.27）；"
    "**敏感性口径**：S 由 CROSS 2 单篇 4.65 支撑，其任一 0.15 维度（TEC/EXP/PER）5→4 即 4.50 < 4.551、margin 转负 → 全批 0 S（JODY 4.27 不足以独立触发）；"
    "`backfill-1217` 5 篇（RSS `replace` 旧稿再公告，A5，最高 3.95）单列不混入主批；"
    "`check_release` **PASS**（G1 2224/1757/110、G2/G3/G5 PASS、R 3.1% OK、G6 1,990/1,990、记账 **29 批**）；unittest 38 例 OK、`check_rules`/`health` PASS；冒烟 **PASS**；"
    "渠道② main **`d483714c`**（commit `c205261` → 增量 124 blob → deploy `49881300122` success、CI `49881299784` success）→ 线上 **206 / 11,105,225 bytes**、"
    "`DATA` 2224/1757/110、12-17 卡 50 篇 avg 3.624 max 4.65、backfill-1217 卡 5 篇、归一化 md5 `48a83e34…` 判等；"
    "渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布 → 200、产物 11,107,229 bytes、DATA 段 6,761,307 相同且 JSON 判等 True。"
    "详见 `reports/XR-Daily-Report-2026-12-17.md` 与 `papers/daily/2026-12-17/run_log.md`）"
)

i = idx("- **最后更新**：")
old_last = L[i]
L[i] = NEW_LAST
body = old_last.split("：", 1)[1]
L.insert(i + 1, "- **上一轮记录（2026-12-16 流水线批）**：" + body)

i = idx("- **当前库况**：")
L[i] = (
    "- **当前库况**：registry **2,224** / notes **1,757** / daily **110** / MOC 期次 **55**（`MOC-2026-*.md` 55 份）"
    "｜ 最新真实批次 **2026-12-17**（处理 12-16 周三公告组：主批 50 篇 = 主池 35 + 残差采纳 15，S2/A33/B9/C6，均值 3.624；"
    "另 `backfill-1217` 5 篇 A5；门③ 4.65 vs 4.551、margin +0.099、blockbuster=true → 重磅日授 S 2 篇：CROSS 2 4.65 / JODY 4.27）"
    "｜ 门③ 现算基线 **4.551**（窗口 [2026-11-17, 2026-12-17)、**1,234 条**入窗）"
    "｜ **待处理窗口 = 2026-12-18（周五）02:30**（12-17 周四公告组预计 12-17 08:00 北京时间释放，晚于本次 02:30 运行）"
    "｜ 渠道② 线上 main **`d483714c`**（本批 commit `c205261` → 增量 **124 blob**（未变 4,366、删除 0）→ deploy run `49881300122` **success**）"
    "｜ 线上 **206（Range 11 段）/ 11,105,225 bytes**、含 `id=\"hub-data\"` 与 `const DATA`、`DATA` **2224/1757/110**、12-17 卡 count=50 / avg=3.624 / max=4.65"
    "｜ md5：归一化 `\"generated\":\"…\"` 后双方 `48a83e34…` 判等、字节数相等"
    " ｜ **同步状态核验禁用 git ref 比较**（Git Data API 重建 commit，远端 sha ≠ 本地 sha 属正常）"
    "｜ 渠道③ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**、产物 11,107,229 bytes（比本地多 2,004 为平台注入属性与 `inject.js`）、"
    "`DATA` 段 6,761,307 与本地相同（JSON 判等 True）、`DATA` **2,224/1,757/110**、含 12-17"
)

i = idx("- **最近一批**：")
old_recent = L[i]
L[i] = (
    "- **最近一批**：`2026-12-17`（真实批 · 12-16 周三公告组，主批 50 篇 + backfill-1217 5 篇）判 **PASS**（G1 **2224/1757/110** 三计数一致、DATA 同值；"
    "G2 `gates_1217.json` 无缺、四字段齐（`heavy_day_raw=true` / `margin=+0.099` / `blockbuster=true` / `s_awarded=true`）+ 窗口三项留痕"
    "（`this_run_batches_excluded=['2026-12-17','backfill-1217']`）；G3 本批授予 S=True、backfill 记 S=0、泄漏 0；R 残差 **3.1%（15/488）** OK；"
    "G5 批次表行 + 最后更新行 + 明细段齐；**G6 清单 1,990/1,990 一一对应 + 单调性 1,935→1,990** OK）。记账已写入 `data/verdicts.jsonl`（共 **29 批**）。"
    "**读数提示**：门③ today_max **4.65** vs 基线 **4.551**（[2026-11-17, 2026-12-17)、**1,234 条入窗**、剔本批两批）→ margin **+0.099 ≥ 0.05**、blockbuster=true → "
    "**重磅日授 S 2 篇**（CROSS 2 4.65 / JODY 4.27）；**4.65 与库内窗口最高（2612.12068，12-10）并列、非新纪录**，被突破的是 Top10 均分（4.551）。"
    "**敏感性**：CROSS 2 任一 0.15 权重维度（TEC/EXP/PER）5→4 → 4.50 < 4.551、margin 转负 → 全批 0 S；JODY 下调不影响 CROSS 2 仍授 S（仅少 1 篇）。"
    "门① symmetric **0.545**（2612.23577 PivotSplat vs arXiv:2611.35287；watch 4 对判读非同质、legacy 0.571 仅对照）；门② **4 个 L1 纯值即达 PASS**（未回补）。"
    "上一组 12-15 复采 1,168/1,001、未入馆 **920 篇全已处置** → 0 漏网；`backfill-1217` 为 RSS `replace` 旧稿再公告 5 篇（首发月 2025-08~2026-11，A5，最高 3.95），"
    "单列、永不记 S、不参与重磅判定。渠道②/③ 均已发布并核验。"
)
L.insert(i + 1, "- **上一批**：" + old_recent.split("：", 1)[1])

old_head = "**2026-12-16（真实运行 · 12-15 周二公告组 · 主批 81 篇 + backfill-1216 9 篇 · 0 S）**"
k = idx(old_head)
NEW_CHECK = """**2026-12-17（真实运行 · 12-16 周三公告组 · 主批 50 篇 + backfill-1217 5 篇 · 重磅日 2 S）**

- [x] 漏网对账先行：`audit_listing_1217.py` 7/7 分类 exit 0，最新公告日全 2026-12-16；12-16 组 710 槽位 / 588 唯一（CV 234 / GR 10 / HC 35 / MM 11 / RO 110 / AI 298 / IV 12），12-17 组 `declared=None`；12-15 组复采 1,168/1,001、未入馆 920 篇全部入处置集合（摘要覆盖 1.0000、KW 命中 86 全已处置）→ 0 漏网
- [x] 数据源探测：API（export + arxiv.org）200/200；RSS 200，items 333、`lastBuildDate` Wed 16 Dec 2026 05:32:12 UTC（skipDays 含周六/日）；abs 抽检 200 含 Abstract
- [x] RSS `--no-filter` **859 条**（new 412 / replace 271 / cross 176），listing 覆盖率 588/588 = **1.0000** → 免 id_list
- [x] 甄别：KW 59 + 标题扩展 27 + COOCC 13 = 99（COOCC 负向/无锚点挡 12）→ `nonxr` 488 / `old_replace` 22 / `inreg` 1（2612.22282 CamTrace）；池 99 + 残差 15 = 114 → 人工 keep 50 / drop 64（机器人 25 / 遥感 12 / 泛 CV 11 / LLM 10 / 医学 6 / 未归组 0）
- [x] 残差复核：`residual_scan.py dump/ingest 1217` 扫描 **488 条**、疑似 **15 条（3.07%）**、采纳 15（化身与人体 4 / 生成与世界模型 4 / 空间感知与建图定位 3 / 三维表征与渲染 2 / 感知与认知 2）；只报警不入库，采纳者走全流程
- [x] 全文：`fetch_1217.py`（55 篇 = 主池 50 + backfill 5）→ **55/55 L0/FULL**，无 PARTIAL/失败/429；manifest 1,935→**1,990**（O-15 未复发）；G6 1,990/1,990；首跑 33 篇后 `_manifest.json` 文件锁 `PermissionError`，前台重跑 55/55 闭环
- [x] 评分：4 组子代理（g00–g03：14/14/14/13）产出 `scores_g0X_1217.json` / `notes_digest_g0X_1217.json` 合并；主批 **S2 / A33 / B9 / C6**、均值 3.624；backfill **A5**；`OVERRIDE={}` 未做校准调整；无 grade_note（两篇 ≥4.20 均授 S）
- [x] 三关：门① **0.545** PASS（watch 4 对：0.545/0.533/0.400/0.400 均非同质、legacy 0.571 仅对照）；门② **4 个 L1 纯值即达 PASS**（空间感知 1 / 三维表征 3 / 生成与世界 3 / 化身与人体 3，未回补）；门③ **4.65 vs 4.551**（[2026-11-17, 2026-12-17)、1,234 条入窗、剔本批两批）margin **+0.099**、heavy_day_raw=true、blockbuster=true、s_awarded=true → **重磅日授 S 2 篇（2612.23926 4.65 / 2612.24861 4.27）**
- [x] 产物：registry **2,169→2,224**（备份 `registry.jsonl.bak-20261217`）/ notes **1,757**（+49）/ daily **110**（+2）/ MOC 期次 **55**；`MOC-2026-12-17.md` + `MOC-backfill-1217.md` + 总索引（备份 `.bak-20261217`）；报告 `XR-Daily-Report-2026-12-17.md`、`XR-Backfill-Report-1217.md`（§七发布记录已回填；`%%` 残留 0）
- [x] 前端：`BATCH_LABELS` 补 `2026-12-17` + `backfill-1217`；`build_frontend.py` verified **2224/1757/110**；内联 JS 块 `node --check` PASS；`smoke_hub.mjs` **PASS**（自选端口 + 独立 profile；DATA=DISK、lastThree 含 12-17、40 卡、隐藏/弹层/排序全 true、`PAGE_ERRORS: none`）
- [x] `check_release.py` **PASS**（G1 2224/1757/110、G2 四字段+窗口、G3 授予 S=True/backfill S=0/泄漏 0、R 3.1% OK、G5 PASS、G6 1,990/1,990；自动记账 29 批）；`check_audit_guard.py` PASS（50 份、违规 0）；`check_rules.py` PASS；unittest 38 例 OK；`health.py` 无劣化（审计中 1217 新增脚本已清除 R1/R2 违规）
- [x] 渠道② 实际推送并核验：commit `c205261` → 增量 124 blob（未变 4,366、删除 0）→ main **`d483714c`** → deploy run `49881300122` success（CI `49881299784` success）→ 线上 206 / 11,105,225 bytes / DATA 2224-1757-110 / 12-17 卡 50 篇 avg 3.624 max 4.65 / backfill-1217 卡 5 篇；归一化 `meta.generated` 后 md5 `48a83e34…` 判等
- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 200、产物 11,107,229 bytes（平台注入 +2,004）、DATA 段 6,761,307 相同且 JSON 判等 True、三计数一致（未新建节点）


"""
L.insert(k, NEW_CHECK)
io.open(P, "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("STATUS updated, lines", len(L))
