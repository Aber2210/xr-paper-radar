# -*- coding: utf-8 -*-
import io

RUN = (
    "\n\n## 2026-12-17（周四 02:30）· 处理 2026-12-16 周三公告组 · 主批 50 篇 + backfill-1217 5 篇 · 重磅日授 S 2 篇\n\n"
    "- **对账**：`audit_listing_1217.py` 7/7 exit 0，最新公告日全部 **2026-12-16**；12-16 组 **710 槽位 / 588 唯一**"
    "（CV 234 / GR 10 / HC 35 / MM 11 / RO 110 / AI 298 / IV 12，逐分类 `declared=got`）；12-17 组 `declared=None`（02:30 早于 08:00 公告时刻）；"
    "12-15 组复采 1,168 槽位 / 1,001 唯一，未入馆 **920** 篇全落上批处置集合（`check_prev1216_1217.py` 摘要覆盖 1.0000、KW 命中 86 全已处置）→ **0 漏网**。\n"
    "- **数据源**：export 与 arxiv API 200/200；RSS 200（333 items，lastBuild Wed 16 Dec 2026 05:32:12 UTC）；abs 200。RSS `--no-filter` **859 条**（new 412 / replace 271 / cross 176），listing 覆盖率 **1.0000**（588/588）→ 免 id_list。\n"
    "- **甄别**：KW 59 + 标题扩展 27 + COOCC 13 = 99（COOCC 挡 12）；`nonxr` 488 / `old_replace` 22 / `inreg` 1（CamTrace）；池 99 + 残差 15 = 114 → 人工 **keep 50 / drop 64**"
    "（机器人 25 / 遥感 12 / 泛CV 11 / LLM 10 / 医学 6 / 未归组 0）；残差扫描 488 判 15（3.07%）采纳 15（化身4/生成4/空间3/三维2/感知2）→ 主批 50 篇 = 主池 35 + 残差 15。\n"
    "- **全文**：55/55 L0/FULL（主池 50 + backfill 5），无 PARTIAL；manifest 1,935 → **1,990**（O-15 未复发）；G6 1,990/1,990；首跑 33 篇后 `_manifest.json` 文件锁 `PermissionError`，前台重跑 55/55 闭环。\n"
    "- **评分**：4 组子代理（g00–g03：14/14/14/13）→ 主批 **S2/A33/B9/C6**（均值 3.624）；backfill **A5**（均值 3.722，最高 3.95）；`OVERRIDE={}`；无 grade_note（两篇 ≥4.20 均授 S）。\n"
    "- **三关**：门① symmetric **0.545**（2612.23577 PivotSplat vs arXiv:2611.35287，watch 4 对 0.545/0.533/0.400/0.400 均非同质，legacy 0.571）PASS；"
    "门② **4 个 L1 纯值即达 PASS**（空间感知 1 / 三维表征 3 / 生成与世界 3 / 化身与人体 3，未回补）；"
    "门③ **4.65 vs 4.551**（[2026-11-17, 2026-12-17)、1,234 条入窗、剔本批两批）margin **+0.099**、heavy_day_raw=true、blockbuster=true、s_awarded=true → **重磅日授 S 2 篇**（2612.23926 CROSS 2 4.65 / 2612.24861 JODY 4.27）。\n"
    "- **敏感性口径**：4.65 与库内窗口最高（2612.12068，12-10）并列、非新纪录；S 由 CROSS 2 单篇支撑，其任一 0.15 权重维度（TEC/EXP/PER）5→4 → 4.50 < 4.551、margin 转负 → 全批 0 S（JODY 4.27 不足以独立触发）；JODY 下调只少 1 篇 S、不改变 CROSS 2 的 S。\n"
    "- **backfill-1217**：RSS `replace` 旧稿再公告，XR 未入馆 22 篇中筛 5 篇（首发月 2025-08/2025-12/2026-04/2026-09/2026-11；RLGS 3.95 / XR 遥操作可视化模态 3.80 / FROMAT 3.62 / LOCI 3.62 / 单目深度日常失效 3.62，全 A），单列不混入主批、最高记 A。\n"
    "- **产物**：registry 2,169 → **2,224**（备份 `registry.jsonl.bak-20261217`）/ notes **1,757**（+49）/ daily **110**（+2）/ MOC 期次 **55**"
    "（`MOC-2026-12-17.md` + `MOC-backfill-1217.md`，总索引备份 `.bak-20261217`）/ 报告 29,402 + backfill 8,596 字符。\n"
    "- **门禁**：`check_release.py` **PASS**（G1 2224/1757/110、G2 四字段+窗口、G3 授予 S=True/backfill S=0/泄漏 0、R 3.1% OK、G5 PASS、G6 1,990/1,990，记账 29 批）；"
    "unittest 38 例 OK；`check_rules` PASS（audit_listing_1217 的 `get`/`parse_page` 改名 `http_get`/`parse_listing_page` 消 R2）；`health` 无劣化；`smoke_hub.mjs` **PASS**（自选端口，DATA=DISK，lastThree 含 12-17）。\n"
    "- **发布**：渠道② commit `c205261` → 增量 124 blob（未变 4,366、删除 0）→ main `d483714c` → deploy `49881300122` success（CI `49881299784` success）→ 线上 **206 / 11,105,225 bytes** / DATA 2224-1757-110 / 12-17 卡 50 篇 avg 3.624 max 4.65 / backfill-1217 卡 5 篇；"
    "归一化 `meta.generated` 后 md5 `48a83e34…` 与本地判等。渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 200、产物 11,107,229 bytes（+2,004）、DATA 段 6,761,307 相同且 JSON 判等 True、三计数一致。\n"
    "- **本批要点**：① 重磅日（门③ margin +0.099）授 2 篇 S，4.65 仅追平窗口最高、均分被突破；② 门① 0.545 为近期最高（PivotSplat vs 无界场景 GS，4 对 watch 均非同质，不剔除）；③ 门② 纯值 4 L1 恰达下限、未回补；④ 残差率 3.07% 较上批 2.75% 略升，采纳 15 篇占主批 30%；⑤ backfill 5 篇全 A（3.95 起）。\n"
    "- **下次必读**：① **12-18（周五）02:30 处理 12-17 周四公告组**（本次 02:30 早于 08:00，12-17 组未释放）；② 门③ 必须现算（窗口滑至 [2026-11-18, 2026-12-18)，本批 50 + bf 5 入窗、11-17 出窗）；"
    "③ `audit_listing_*.py` 新写时函数名不要用 `get`/`parse_page`（check_rules R2 白名单只减不增），用 `http_get`/`parse_listing_page`；④ 临时 `_*.py` 脚本在 check_rules 前必须删除（R1 扫描 scripts/ 全部 .py）。\n"
)

PIT = (
    "\n\n## 2026-12-17（周四 02:30）· 12-16 周三公告组 · 主批 50 篇 + backfill-1217 5 篇 · 重磅日授 S 2 篇\n\n"
    "- **结果**：主批 50 篇（S2/A33/B9/C6，均值 3.624，Top10 门槛 3.99，最高 CROSS 2 4.65）+ backfill-1217 5 篇（A5，最高 3.95）；registry 2,169→**2,224**、notes 1,708→**1,757**、daily 108→**110**、MOC 55。\n"
    "- **对账**：12-16 单日组 **710 槽位 / 588 唯一**（7/7 declared=got）；12-15 复采 1,168/1,001，未入馆 920 篇全已处置 → 0 漏网；RSS --no-filter 859 条（replace 271）、覆盖率 1.0000。\n"
    "- **甄别/残差**：KW 59 + 标题扩展 27 + COOCC 13 = 99 → 池 99 + 残差 15 = 114 → keep 50 / drop 64；残差 488 判 15（3.07%）全采纳；全文 55/55 L0/FULL；manifest 1,935→1,990。\n"
    "- **三关**：门① symmetric 0.545（watch 4 对非同质、legacy 0.571）；门② 4 L1 纯值即达（未回补）；"
    "门③ **4.65 vs 4.551**，margin **+0.099**、heavy_day_raw=true、blockbuster=true、s_awarded=true → **授 S 2 篇**（2612.23926 4.65 / 2612.24861 4.27）。\n"
    "- **发布**：build verified 2224/1757/110；smoke PASS；check_release **PASS**（29 批，G6 1,990/1,990）。渠道② commit `c205261` → main `d483714c` → deploy `49881300122` success → 线上 206 / 11,105,225 bytes、归一化 md5 `48a83e34…` 判等；"
    "渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 200、产物 11,107,229 bytes、DATA 段 6,761,307 相同且 JSON 判等 True。\n"
    "- **本批踩坑**：\n"
    "  ① **check_rules R2 只减不增**：新写的 `audit_listing_1217.py` 若沿用 1216 模板的 `def get(` / `def parse_page(` 会直接 FAIL（1216 在基线内、1217 不在）→ 改名 `http_get` / `parse_listing_page` 即可（不改逻辑）。\n"
    "  ② **临时 `_inspect*.py` 等带 `4.20` 字面量会触发 R1 FAIL** → 收尾前删 `scripts/_*.py` 临时脚本。\n"
    "  ③ **`fetch_fulltext` 首跑 `PermissionError` 抢占 `_manifest.json`**（另一后台进程占锁）：前台重跑 55/55 成功；日志显示 manifest 1,935→1,990。\n"
    "  ④ `write_daily` 类脚本中「keep 数」须按「池 + 残差采纳」口径表述（本批 99+15=114 → keep 50 / drop 64，主批 50 = 主池 35 + 残差 15），勿写成「50 + 残差 15」。\n"
    "  ⑤ 重磅日报告/台账必须同时写「敏感性」：CROSS 2 任一 0.15 维度降 1 → 4.50 < 4.551 → 0 S，且 4.65 仅追平窗口最高（2612.12068）。\n"
    "- **下次必读**：① 12-18（周五）02:30 处理 12-17 公告组；② 门③ 现算（窗口 [2026-11-18, 2026-12-18)）；③ 硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇；④ 残差率 3.07% 略升，继续观察是否回落。\n"
)

for p, txt in (
    (r".workbuddy/memory/automations/728fcb37-4f34-42c0-be0d-2e6662ccc5d5/memory.md", RUN),
    (r".workbuddy/memory/automations/5c3e1e0a-8a20-4391-905c-7edd23d74a2b/memory.md", PIT),
):
    s = io.open(p, encoding="utf-8").read()
    assert "## 2026-12-17（周四 02:30）" not in s
    io.open(p, "w", encoding="utf-8").write(s.rstrip("\n") + txt)
    print("ok", p)
