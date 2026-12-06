# -*- coding: utf-8 -*-
"""append_memory_1207.py —— 追加 2026-12-07 执行记忆（实例 memory + 主 memory）。"""
import io

INST = ".workbuddy/memory/automations/5c3e1e0a-8a20-4391-905c-7edd23d74a2b/memory.md"
MAIN = ".workbuddy/memory/automations/728fcb37-4f34-42c0-be0d-2e6662ccc5d5/memory.md"

inst = """
## 2026-12-07 执行史（周一凌晨 · 状态日 · 12-07 组尚未释放 · 0 新稿）

- **状态**：成功（**0 新稿、0 漏网、无 backfill**；registry 维持 **1,700**（S24/A894/B603/C179），笔记 **1,287**，daily 97→**98**，MOC 维持 **80**）。
- **核心判定**：12-05（周六）/ 12-06（周日）为 arXiv `skipDays` 周末节律；**12-07（周一）组按 00:00 UTC = 08:00 北京时间释放，晚于本次 02:30 运行 5.5 小时 → 属「时刻未到」**，不是工作日跳空（10-29/11-12/11-27），也不是停摆。listing 7/7 分类最新公告日 **仍为 2026-12-04**，`NEW_DAYS=[12-05,12-06,12-07]` 三日 `declared=None/got=0`；`audit_listing_1207.py` exit 0、槽位 **762**（CV 292/GR 15/HC 23/MM 5/RO 127/AI 285/IV 15，逐分类 declared=got）。
- **八路互证**：listing 日期头 + 缓存穿透 `recent?cb=1207a`（CV/RO/AI）+ `pastweek` 7/7 + 跨学科 math.AP/cs.CL/physics.optics（均 12-04）+ API **双主机均 200**、前沿 **12-03**、`submittedDate` 12-05/06/07 逐日 **0** + RSS `WROTE=0 OK_CATS=7/7` 七分类全空源（无陈旧 feed）+ abs 抽检 **3/3 200 含 Abstract**（2612.05911 / 2612.04777 / 2608.00931）。
- **对账**：12-04 组复采 762 槽位 / **608 唯一**（与 12-05、12-06 逐项一致），未入馆 **540 = 608 − 68**（本组无库内 cross，减法可用）；摘要覆盖 **540/540 = 1.0000**（取自 `2026-12-04_all` 859 + `2026-12-05_all` 842；今日 RSS 空源不可用）；命中 **42 篇全部落在 12-05 处置集合** → `missed_xr_1207.json` 空。
- **门③ 现算**：**4.493**（[2026-11-07, 2026-12-07)、**892 条**入窗、无追加批）；4.507 → 4.493（−0.014）：出窗 `2611.06817` 4.57（11-11 批）、入窗 `2612.00969` 4.43（12-03 批）。四布尔 false、`window_excludes_*` 三项齐。
- **产物**：状态报告 1（15,291 字符，含 §7.4 发布记录）+ 前沿参考 7 维表（74 篇：主批 68 + backfill-1205 6）+ run_log + 对账 JSON 6 份 + `gates_1207.json` + `probe_1207.json` + `probe_listing_1207.json` + MOC 总索引维护（五处）。
- **发布**：`check_release` **N/A**（G1 1700/1287/98、G2 状态日分支、G3 无泄漏；自动记账 → **19 批**）；`check_audit_guard` **PASS**（40 份：守卫 22 / 豁免 18 / 违规 0）；`node --check` 抽 2 块通过；`smoke_hub.mjs 9489` **PASS**（98 卡、lastThree 12-07/12-06/12-05、7 档排序/隐藏/弹层全绿、零异常、bodyLen 20,964,867）。渠道② ✅ 三次增量推送：批次 commit `220fbe5` → 27 blob → main **`f4c51924`** → deploy **`47686641640` success**（首发即成功）→ 线上 **200 / 10,442,201 bytes / LF md5 `bf37e877…` byte-equal / DATA 1700-1287-98 / 12-07 卡 count=0 + refPapers=74**；文档回填 `d73dc61` → main `5e3abc8a` → deploy `47686816730` success（页面字节不变）；记录性推送 → main **`cb56b26c`** → deploy `47686938719` success。渠道① ⚠️ ToolSearch 无 `workbuddy_sites_deploy`，站点根与 `/index.html` 均 **403 / 3,174 bytes** → 挂账 **48 批**（10-21~12-07）。
- **本批要点（下批注意）**：① 12-08（周二）02:30 应处理「12-05 + 12-06 + 12-07」合并公告组，须标注「公告日≠拉取日」并逐篇核 API `published`（周末提交会集中在 12-08 组）；② 门③ 现算（勿沿用 4.493）；③ 渠道① 挂账 48 批；④ **O-15 manifest 覆盖未修**（本日无全文抓取，未触发），下次真实批抓完先断言 `len(_manifest.json) == 本篇数`；⑤ 硬件显示侧连续多批无器件级破冰。
"""

main = """
## 2026-12-07 批次（周一凌晨状态日 · 12-07 组尚未释放 · 0 新稿）—— 结论与新增要点

**结果**：0 新稿、0 漏网、无 backfill。registry 维持 **1,700**（S24/A894/B603/C179），notes **1,287**，daily 97→**98**，MOC **80**。listing 7/7 最新公告日仍 **12-04**，`NEW_DAYS=[12-05,12-06,12-07]` 三日 `declared=None/got=0`；缓存穿透 `cb=1207a` + pastweek 7/7 + 跨学科三分类均 12-04；API 双主机 200、前沿 12-03、区间逐日 0；RSS `WROTE=0 OK_CATS=7/7`；abs 抽检 3/3 200。12-04 组复采 762 槽位 / 608 唯一，未入馆 540 = 608 − 68，摘要 540/540，命中 42 篇全在 12-05 处置集合。门③ 现算 **4.493**（[11-07, 12-07)、892 条；4.507 → 4.493，出窗 2611.06817 4.57 / 入窗 2612.00969 4.43）。发布：`check_release` **N/A**（自动记账 19 批）、`check_audit_guard` PASS（40 份）、冒烟 **PASS**（98 卡、lastThree 12-07）；渠道② 三次增量：`220fbe5`→main **`f4c51924`**→deploy **`47686641640` success**→线上 10,442,201 bytes / md5 `bf37e877…` byte-equal / DATA 1700-1287-98 / 12-07 卡 count=0 + refPapers=74；回填 `d73dc61`→`5e3abc8a`→`47686816730` success（页面不变）；记录性 `→ cb56b26c`→`47686938719` success。渠道① 挂账 **48 批**。

**本批要点（下批注意）**
1. **「时刻未到」是第四种状态**：此前只区分「周末 skipDays」「工作日跳空」「上游停摆」。周一 02:30 运行必然早于 08:00 公告时刻，判定应写「12-07 组尚未释放」而非「无公告」——报告与 MOC 已按此措辞，避免把预测说成事实。
2. **八路互证已成型**（listing 日期头 / 缓存穿透 / pastweek / 跨学科 / API 双主机前沿 / API 逐日 submittedDate / RSS / abs 抽检）：状态日固定动作，缺一路就要在报告里写「未做」。
3. **`check_release` 状态日自动记账到 19 批**，不要 `--record`、不要补造 `residual_1207.json`。
4. **文档二次推送会再触发一次 Pages 部署**：判据仍是「线上 md5 == 本地 LF 归一化 md5」，本批三次部署全部 success，页面字节自始未变（`web/` 只在第一批变）。
5. MOC 批次表 62 行 / 明细段 47 段 / 状态日占位 20 行；新增行属状态日、无明细段，属惯例，不得当成漏写。

**下次必读**：① **12-08（周二）02:30 处理「12-05 + 12-06 + 12-07」合并公告组**（若上游正常，周一 08:00 后释放），标注「公告日≠拉取日」、逐篇核 `published`、现算门③；② 该合并组槽位可能明显大于单日组（周末积压），`show=500` 单页不够时按 `declared≠got` 自动补页，注意 `audit_listing_*.py` 的补页逻辑已支持 `showing first/last/next`；③ 渠道① 挂账 48 批；④ **O-15 manifest 覆盖未修**，真实批抓完先断言条目数；⑤ 硬件显示侧仍无器件级破冰。
"""

for path, text, mark in ((INST, inst, "## 2026-12-07 执行史"), (MAIN, main, "## 2026-12-07 批次")):
    s = io.open(path, encoding="utf-8").read()
    if mark in s:
        print("skip (already present)", path)
        continue
    if not s.endswith("\n"):
        s += "\n"
    s += text
    io.open(path, "w", encoding="utf-8").write(s)
    print("appended", path, "->", len(s), "chars")
