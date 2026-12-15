# -*- coding: utf-8 -*-
import io

RUN = (
    "\n\n## 2026-12-16（周三 02:30）· 处理 2026-12-15 周二公告组 · 主批 81 篇 + backfill-1216 9 篇 · 非重磅日 0 S\n\n"
    "- **对账**：`audit_listing_1216.py` 7/7 exit 0，最新公告日全部 **2026-12-15**；12-15 组 **1,168 槽位 / 1,001 唯一**"
    "（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21，逐分类 `declared=got`）；12-16 组 `declared=None`（02:30 早于 08:00 公告时刻）；"
    "12-14 组复采 593 槽位 / 490 唯一，未入馆 **451** 篇全落上批处置集合（`check_prev1215_1216.py` 三判据成立、摘要覆盖 1.0000、KW 命中 24 全已处置）→ **0 漏网**。\n"
    "- **数据源**：export 与 arxiv API 200；RSS 200（610 items，lastBuild Tue 15 Dec，早于释放）；abs 200。RSS `--no-filter` **1,522 条**（new/cross/replace，replace 521），listing 覆盖率 **1.0000**（1001/1001）。\n"
    "- **甄别**：KW 93 + 标题扩展 42 + COOCC 29 = 164（COOCC 挡 30）；`nonxr` 837 / `old_replace` 50 / `inreg` 0；人工 keep 58 / drop 106"
    "（机器人 45 / 泛CV 23 / 遥感 19 / LLM 12 / 医学 7 / 未归组 0）；残差扫描 837 判 23（2.75%）采纳 23（生成6/化身5/三维5/空间4/评测3）→ 主批 81 篇。\n"
    "- **全文**：90/90 L0/FULL（67 + 23），无 PARTIAL；manifest 1,845 → 1,912 → **1,935**（O-15 未复发）；G6 1,935/1,935。\n"
    "- **评分**：6 组子代理（15 篇/组）→ 主批 **S0/A51/B16/C14**（均值 3.617）；backfill **A8/B1**（均值 3.850，最高 4.00）；7 篇 ≥4.20 记 A†；`OVERRIDE={}`。\n"
    "- **三关**：门① symmetric **0.545**（2612.20864 vs arXiv:2612.07365，watch 2 对非同质，legacy 0.462）PASS；"
    "门② 纯值 Top10 仅 4 L1 → **cap 回补一次**（去 2612.19983 4.15、补 2612.20218 4.07）→ 5 L1 PASS；"
    "门③ **4.57 vs 4.530**（[2026-11-16, 2026-12-16)、1,144 条入窗、剔本批两批）margin **+0.040**、heavy_day_raw=true、blockbuster=false → **0 S**。\n"
    "- **backfill-1216**：RSS `replace` 旧稿再公告，XR 未入馆 50 篇中筛 9 篇（首发月 2024-10~2026-10），单列不混入主批、最高记 A。\n"
    "- **产物**：registry 2,079 → **2,169**（备份 `registry.jsonl.bak-20261216`）/ notes **1,708**（+76）/ daily **108**（+2）/ MOC 期次 **54**"
    "（`MOC-2026-12-16.md` + `MOC-backfill-1216.md`，总索引备份 `.bak-20261216`）/ 报告 33,252 + backfill 14,385 字符。\n"
    "- **门禁**：`check_release.py` **PASS**（G1 2169/1708/108、G2 四字段+窗口、G3 授予 S=False/backfill S=0/泄漏 0、R 2.75% OK、G5 PASS、G6 1,935/1,935，记账 28 批）；"
    "`check_audit_guard.py` PASS（49 份、违规 0）；`smoke_hub.mjs` **PASS**（端口 9621）；内联 script `node --check` OK。\n"
    "- **发布**：渠道② commit `ff9b23d` → 增量 162 blob → main `02088d6a` → deploy `49623064170` success → 线上 206 / **10,893,592 bytes** / DATA 2169-1708-108 / 12-16 卡 81；"
    "CI 现场构建改写 `meta.generated` → 归一化后 md5 `32969f59…` 与本地判等。渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 200、产物 10,895,596 bytes（+2,004）、"
    "DATA 段 6,629,033 相同且 JSON 判等 True。文档回填后续推送 `c66ac03`→`6d759f40`（run `49623854289`）、`502e7193`（run `49624189170`）、`79ab096d` 均 success，页面内容不变。\n"
    "- **本批要点**：① 门③ 首次出现「heavy_day_raw=true 但 margin +0.040 < 0.05」的险过形态（7 篇 ≥4.20 全记 A†，不得称 S）；② 门② 首次触发 cap 回补（12-15 前均为纯值即达）；"
    "③ 残差率 2.75% 较上批 2.2% 回升，残差采纳 23 篇占主批 28.4%；④ backfill 9 篇首次跨年（2024-10 起），`replace` 旧稿持续混入 RSS。\n"
    "- **下次必读**：① **12-17（周四）02:30 处理 12-16 周三公告组**（本次 02:30 早于 08:00，12-16 组未释放）；② 门③ 必须现算（窗口滑至 [2026-11-17, 2026-12-17)，本批 81 + backfill 9 入窗、11-16 出窗）；"
    "③ 渠道② 核验口径已改为「字节数 + 归一化 `meta.generated` 后 md5 + DATA 三计数」（CI 构建写当前时间）；④ O-15 守卫与 title==id 抽查继续每批执行。\n"
)

PIT = (
    "\n\n## 2026-12-16（周三 02:30）· 12-15 周二公告组 · 主批 81 篇 + backfill-1216 9 篇 · 非重磅日 0 S\n\n"
    "- **结果**：主批 81 篇（S0/A51/B16/C14，均值 3.617，Top10 门槛 4.07，最高 360°-JEPA 4.57）+ backfill-1216 9 篇（A8/B1，最高 4.00）；registry 2,079→**2,169**、notes 1,632→**1,708**、daily 106→**108**、MOC 54。\n"
    "- **对账**：12-15 单日组 **1,168 槽位 / 1,001 唯一**（7/7 declared=got）；12-14 复采 593/490，未入馆 451 篇全已处置 → 0 漏网；RSS --no-filter 1,522 条（replace 521）、覆盖率 1.0000。\n"
    "- **甄别/残差**：KW 93 + 标题扩展 42 + COOCC 29 = 164 → keep 58 / drop 106；残差 837 判 23（2.75%）全采纳；全文 90/90 L0/FULL；manifest 1,845→1,935。\n"
    "- **三关**：门① symmetric 0.545（watch 2 对非同质、legacy 0.462）；门② 纯值 4 L1 → **cap 回补一次**（去 2612.19983、补 2612.20218）→ 5 L1；"
    "门③ **4.57 vs 4.530**，margin **+0.040**、heavy_day_raw=true、blockbuster=false → **0 S**，7 篇 ≥4.20 记 A†。\n"
    "- **发布**：build verified 2169/1708/108；smoke PASS（9621）；check_release **PASS**（28 批，G6 1,935/1,935）。渠道② main `02088d6a` → deploy `49623064170` success → 线上 206 / 10,893,592 bytes；"
    "渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 200、产物 10,895,596 bytes、DATA JSON 判等 True。\n"
    "- **本批新增踩坑（重要）**：\n"
    "  ① **渠道② 线上与本地不再 byte-equal**：`web/xr-paper-hub.html` 已出仓、CI 现场 `build_frontend.py` 构建，而脚本把 `datetime.now()` 写入 `meta.generated` → 线上/本地 md5 必然不同。"
    "**核验口径改为：字节数相等 + 把 `\"generated\":\"…\"` 归一化后 md5 判等（本批 `32969f59…`）+ DATA 三计数/批次卡一致**，不得因 md5 不等而误报发布失败。\n"
    "  ② **资料库（library）脚本在 client 模式需换票**：`runtime_context.py` 输出 `mode=client` → 必须先 `ToolSearch connect_open_platform` → `DeferExecuteTool {skill_id:'library'}` 取 token → `printf '%s' <token> | python page/import_html.py --token-stdin …`。"
    "脚本实际路径：`C:/Users/Admin/.workbuddy/plugins/marketplaces/workbuddy-builtin/skills/library/page/{import_html,publish_page,list_page_publish_artifacts}.py`（缓存目录多版本会过期，用 marketplaces 那份）。\n"
    "  ③ **Bash heredoc 含中文引号会报 `unexpected EOF`**（本批两次）→ 改写脚本文件再执行；**给仓库写日志会挡推送**，日志一律 `D:/Agent/.tmp/`。\n"
    "  ④ `check_release.py` 在前端未重建时会记一条 FAIL 到 `data/verdicts.jsonl`（同批次之后重跑会更新为 PASS），属预期；不要把首跑 FAIL 当作数据缺陷。\n"
    "  ⑤ 每日文档回填提交会额外触发 CI 部署（每次改写 `meta.generated`）；报告只记最终「归一化判等」口径即可，勿逐次追改 md5。\n"
    "- **下次必读**：① 12-17（周四）02:30 处理 12-16 公告组；② 门③ 现算（窗口 [2026-11-17, 2026-12-17)）；③ 门② cap 回补已首触发，若再次「纯值 4 L1」需核对回补是否总选到正确条目；④ 残差率回升至 2.75%，关注是否继续上行。\n"
)

for p, txt in (
    (r".workbuddy/memory/automations/728fcb37-4f34-42c0-be0d-2e6662ccc5d5/memory.md", RUN),
    (r".workbuddy/memory/automations/5c3e1e0a-8a20-4391-905c-7edd23d74a2b/memory.md", PIT),
):
    s = io.open(p, encoding="utf-8").read()
    assert "## 2026-12-16（周三 02:30）" not in s
    io.open(p, "w", encoding="utf-8").write(s.rstrip("\n") + txt)
    print("ok", p)
