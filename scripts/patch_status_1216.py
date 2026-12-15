"""2026-12-16 STATUS.md 台账更新：最后更新 / 上一轮降级 / 库况 / §4 判决 / §5 自检。"""
import io
import shutil

P = "STATUS.md"
shutil.copyfile(P, P + ".bak-20261216")
L = io.open(P, encoding="utf-8").read().split("\n")


def idx(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix):
            return i
    raise SystemExit("NOT FOUND: " + prefix[:60])


NEW_LAST = (
    "- **最后更新**：2026-12-16（**真实运行 · 处理 2026-12-15 周二公告批次 · 主批入馆 81 篇 + backfill-1216 9 篇 · 非重磅日 0 S**："
    "listing `audit_listing_1216.py` 7/7 分类 `declared=got`、最新公告日全部 **2026-12-15**，12-15 组 **1,168 槽位 / 1,001 篇唯一**"
    "（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21），12-16 组 02:30 `declared=None`（早于 08:00 公告时刻）；"
    "12-14 组复采 593 槽位 / 490 唯一，未入馆 **451** 篇全落上批处置集合（`check_prev1215_1216.py` 三判据成立、摘要覆盖 1.0000、KW 命中 24 全已处置）→ **0 漏网**；"
    "RSS `--no-filter` **1,522 条**（replace 521）、listing 覆盖率 **1.0000**；"
    "甄别 KW 93 + 标题扩展 42 + COOCC 29 = 164 → 人工 keep 58 / drop 106（未归组 0）；残差复核 **837 条判 23（2.75%）采纳 23**；"
    "主批 58 + 残差 23 = **81 篇**；全文 **67 + 23 = 90/90 L0/FULL**（无 PARTIAL）、manifest 1,845→**1,935**（O-15 未复发）；"
    "**S0 / A51 / B16 / C14**、均值 3.617；三关 **门① symmetric 0.545 PASS**（watch 2 对非同质、legacy 0.462）、"
    "**门② 纯值 4 个 L1 → cap 回补一次**（去 2612.19983 4.15、补 2612.20218 4.07）→ **5 个 L1 PASS**、"
    "**门③ 4.57 vs 4.530**（[2026-11-16, 2026-12-16)、1,144 条入窗、剔本批两批）margin **+0.040**、`heavy_day_raw=true`、`blockbuster=false` → **0 S**"
    "（7 篇 ≥4.20 记 A†：360°-JEPA 4.57 / RelScan 4.50 / Dust 4.35 / SKEL-X 4.30 / VIREO 4.23 / GenMap 4.23 / VoxWeave 4.20）；"
    "`backfill-1216` 9 篇（RSS `replace` 旧稿再公告，A8/B1，最高 4.00）单列不混入主批；"
    "`check_release` **PASS**（G1 2169/1708/108、G2/G3/G5 PASS、R 2.75% OK、G6 1,935/1,935、记账 **28 批**）；冒烟 **PASS**；"
    "渠道② main **`02088d6a`**（commit `ff9b23d` → 增量 162 blob → deploy `49623064170` success）→ 线上 **206 / 10,893,592 bytes**、"
    "`DATA` 2169/1708/108、归一化 `meta.generated` 后 md5 判等；渠道③ node `0eBD76vDhz62bdyUlDMgqj` 覆盖发布 → 200、产物 DATA JSON 判等 True。"
    "详见 `reports/XR-Daily-Report-2026-12-16.md` 与 `papers/daily/2026-12-16/run_log.md`）"
)

i = idx("- **最后更新**：")
old_last = L[i]
L[i] = NEW_LAST
body = old_last.split("：", 1)[1]
L.insert(i + 1, "- **上一轮记录（2026-12-15 流水线批）**：" + body)

i = idx("- **当前库况**：")
L[i] = (
    "- **当前库况**：registry **2,169** / notes **1,708** / daily **108** / MOC 期次 **54**（`MOC-2026-*.md` 54 份）"
    "｜ 最新真实批次 **2026-12-16**（处理 12-15 周二公告组：主批 81 篇 = 主池 58 + 残差采纳 23，S0/A51/B16/C14，均值 3.617；"
    "另 `backfill-1216` 9 篇 A8/B1；门③ margin +0.040、blockbuster=false，0 篇 S）"
    "｜ 门③ 现算基线 **4.530**（窗口 [2026-11-16, 2026-12-16)、**1,144 条**入窗）"
    "｜ **待处理窗口 = 2026-12-17（周四）02:30**（12-16 周三公告组预计 12-16 08:00 北京时间释放，晚于本次 02:30 运行）"
    "｜ 渠道② 线上 main **`02088d6a`**（本批 commit `ff9b23d` → 增量 **162 blob**（未变 4,203、删除 0）→ deploy run `49623064170` **success**）"
    "｜ 线上 **206（Range 11 段）/ 10,893,592 bytes**、含 `id=\"hub-data\"` 与 `const DATA`、`DATA` **2169/1708/108**、12-16 卡 count=81 / avg=3.617 / max=4.57"
    "｜ md5：CI 现场构建写入 `meta.generated` 时间戳（线上 2026-12-15 19:06 vs 本地 2026-12-16 03:01）→ 原文 md5 不同，**归一化 `\"generated\":\"…\"` 后双方 `32969f59…` 判等**、字节数相等"
    " ｜ **同步状态核验禁用 git ref 比较**（Git Data API 重建 commit，远端 sha ≠ 本地 sha 属正常）"
    "｜ 渠道③ `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**、产物 10,895,596 bytes（比本地多 2,004 为平台注入属性与 `inject.js`）、"
    "`DATA` 段 6,629,033 与本地相同（JSON 判等 True）、`DATA` **2,169/1,708/108**、含 12-16"
)

i = idx("- **最近一批**：")
old_recent = L[i]
L[i] = (
    "- **最近一批**：`2026-12-16`（真实批 · 12-15 周二公告组，主批 81 篇 + backfill-1216 9 篇）判 **PASS**（G1 **2169/1708/108** 三计数一致、DATA 同值；"
    "G2 `gates_1216.json` 无缺、四字段齐（`heavy_day_raw=true` / `margin=+0.040` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项留痕"
    "（`this_run_batches_excluded=['2026-12-16','backfill-1216']`）；G3 本批授予 S=False、backfill 记 S=0、泄漏 0；R 残差 **2.75%（23/837）** OK；"
    "G5 批次表行 + 最后更新行 + 明细段齐；**G6 清单 1,935/1,935 一一对应 + 单调性 1,845→1,935** OK）。记账已写入 `data/verdicts.jsonl`（共 **28 批**）。"
    "**读数提示**：门③ today_max **4.57** vs 基线 **4.530**（[2026-11-16, 2026-12-16)、**1,144 条入窗**、剔本批两批）→ margin **+0.040 < 0.05** → "
    "`heavy_day_raw=true` 而 `blockbuster=false` → **非重磅日 0 篇 S**；**7 篇 ≥4.20** 按 `grade_caliber` 统一记 **A**（A† 标注，`grade_note` 留痕）。"
    "门① symmetric **0.545**（2612.20864 vs arXiv:2612.07365；watch 2 对判读非同质、legacy 0.462 仅对照）；门② 纯值 Top10 仅 4 个 L1 → **cap 回补一次**"
    "（去 2612.19983 4.15、补 2612.20218 4.07）→ 5 个 L1 PASS。上一组 12-14 复采 593/490、未入馆 **451 篇全已处置** → 0 漏网；"
    "`backfill-1216` 为 RSS `replace` 旧稿再公告 9 篇（首发月 2024-10~2026-10，A8/B1，最高 4.00），单列、永不记 S、不参与重磅判定。渠道②/③ 均已发布并核验。"
)
L.insert(i + 1, "- **上一批**：" + old_recent.split("：", 1)[1])

old_head = "**2026-12-15（真实运行 · 12-14 周一合并公告组 · 39 篇 · 0 S）**"
k = idx(old_head)
NEW_CHECK = """**2026-12-16（真实运行 · 12-15 周二公告组 · 主批 81 篇 + backfill-1216 9 篇 · 0 S）**

- [x] 漏网对账先行：`audit_listing_1216.py` 7/7 分类 exit 0，最新公告日全 2026-12-15；12-15 组 1,168 槽位 / 1,001 唯一（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21），12-16 组 `declared=None`；12-14 组复采 593/490、未入馆 451 篇全部入处置集合（摘要覆盖 1.0000、KW 命中 24 全已处置）→ 0 漏网
- [x] 数据源探测：API（export + arxiv.org）200；RSS 200，items 610、`lastBuildDate` Tue 15 Dec（工程早于公告释放）；abs 抽检 200 含 Abstract
- [x] RSS `--no-filter` **1,522 条**（replace 521），listing 覆盖率 1,001/1,001 = **1.0000**
- [x] 甄别：KW 93 + 标题扩展 42 + COOCC 29 = 164（COOCC 挡 30）→ `nonxr` 837 / `old_replace` 50 / `inreg` 0；人工 keep 58 / drop 106（机器人 45 / 泛 CV 23 / 遥感 19 / LLM 12 / 医学 7 / 未归组 0）
- [x] 残差复核：`residual_scan.py` 扫描 **837 条**、疑似 **23 条（2.75%）**、采纳 23（生成与世界模型 6 / 化身与人体 5 / 三维表征 5 / 空间感知 4 / 评测与数据 3）；只报警不入库，采纳者走全流程
- [x] 全文：`fetch_1216.py`（67 篇）+ `fetch_residual_1216.py`（23 篇）→ **90/90 L0/FULL**，无 PARTIAL/失败/429；manifest 1,845→1,912→**1,935**（O-15 未复发）；G6 1,935/1,935
- [x] 评分：6 组子代理产出 `scores_g0X_1216.json` / `notes_digest_g0X_1216.json` 合并；主批 **S0 / A51 / B16 / C14**、均值 3.617；backfill **A8 / B1**；7 篇 ≥4.20 记 A†；`OVERRIDE={}` 未做校准调整
- [x] 三关：门① **0.545** PASS（watch 2 对非同质，legacy 0.462 仅对照）；门② **纯值 4 L1 → cap 回补一次**（去 2612.19983 4.15、补 2612.20218 4.07）→ **5 L1** PASS；门③ **4.57 vs 4.530**（[2026-11-16, 2026-12-16)、1,144 条入窗、剔本批两批）margin +0.040、heavy_day_raw=true、blockbuster=false → 0 S
- [x] 产物：registry **2,079→2,169**（备份 `registry.jsonl.bak-20261216`）/ notes **1,708**（+76）/ daily **108**（+2）/ MOC 期次 **54**；`MOC-2026-12-16.md` + `MOC-backfill-1216.md` + 总索引（备份 `.bak-20261216`）；报告 `XR-Daily-Report-2026-12-16.md`、`XR-Backfill-Report-1216.md`（§七发布记录已回填；`%%` 残留 0）
- [x] 前端：`BATCH_LABELS` 补 `2026-12-16` + `backfill-1216`；`build_frontend.py` verified **2169/1708/108**；内联 script `node --check` OK；`smoke_hub.mjs` **PASS**（端口 9621 + 独立 profile；DATA=DISK、lastThree 含 12-16、隐藏/弹层/排序全 true、`PAGE_ERRORS: none`）
- [x] `check_release.py` **PASS**（G1 2169/1708/108、G2 四字段+窗口、G3 授予 S=False/backfill S=0/泄漏 0、R 2.75% OK、G5 PASS、G6 1,935/1,935；自动记账 28 批）；`check_audit_guard.py` PASS（49 份、违规 0）
- [x] 渠道② 实际推送并核验：commit `ff9b23d` → 增量 162 blob（未变 4,203、删除 0）→ main **`02088d6a`** → deploy run `49623064170` success → 线上 206 / 10,893,592 bytes / DATA 2169-1708-108 / 12-16 卡 81；md5 差异仅在 `meta.generated`（归一化后 `32969f59…` 判等）
- [x] 渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 链接 200、产物 10,895,596 bytes（平台注入 +2,004）、DATA 段 6,629,033 相同且 JSON 判等 True、三计数一致（未新建节点）


"""
L.insert(k, NEW_CHECK)
io.open(P, "w", encoding="utf-8").write("\n".join(L))
print("STATUS updated, lines", len(L))
