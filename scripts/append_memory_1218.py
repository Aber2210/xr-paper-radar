# -*- coding: utf-8 -*-
import io

RUN = (
    "\n\n## 2026-12-18（周五 02:30）· 处理 2026-12-17 周四公告组 · 主批 54 篇 + backfill-1218 6 篇 · 重磅日授 S 8 篇\n\n"
    "- **对账**：`audit_listing_1218.py` 7/7 exit 0，最新公告日全部 **2026-12-17**；12-17 组 **614 槽位 / 501 唯一**"
    "（CV 204 / GR 19 / HC 32 / MM 11 / RO 100 / AI 227 / IV 21，逐分类 `declared=got`）；12-18 组 `declared=None`（02:30 早于 08:00 公告时刻）；"
    "12-16 组复采 710 槽位 / 588 唯一，未入馆 **537** 篇全落上批处置集合（`check_prev1217_1218.py` 摘要覆盖 1.0000、KW 命中 42 全已处置）→ **0 漏网**。\n"
    "- **数据源**：export 与 arxiv API 200/200；RSS 7 分类 `--no-filter` **753 条**（new 328 / replace 252 / cross 173，published 全 2026-12-17T00:00:00Z）；listing 覆盖率 **1.0000**（501/501）→ 免 id_list。\n"
    "- **甄别**：KW 58 + 标题扩展 28 + COOCC 14 = 100 → 人工 **keep 38 / drop 62**（机器人 23 / LLM 等 15 / 泛 CV 13 / 遥感自驾 7 / 医学 4；未归组 0）；"
    "`old_replace` 27（筛 6 → backfill-1218）/ `nonxr` 401 / `inreg` 0；残差扫描 **401 条判 16（4.0%）采纳 16**（生成 7 / 三维 3 / 空间 3 / 化身 2 / 评测 1）；主批 **54 篇 = 主池 38 + 残差 16**。\n"
    "- **全文**：`fetch_1218.py` 60 篇（主批 54 + backfill 6）→ **57 L0/FULL + 3 PARTIAL**（2612.25203 / 2612.25393 ar5iv、2612.25479 html 仅落地页 chrome；chars 2,456–5,007），无 MISSING/429；manifest 1,990→**2,050**（O-15 未复发）；G6 2,050/2,050。\n"
    "- **评分**：4 组子代理（g00–g03：15/15/15/15）→ 主批 **S8/A38/B6/C2**（均值 3.860）；backfill **A3/B3**（均值 3.608，最高 4.30 记 A 带 grade_note）。"
    "**严重度校准**：子代理五维 5 分率 24.5%（1216/1217 两批 9.9%）→ 主会话按统一锚点逐篇复核 `OVERRIDE` **26 篇**（主批 24 + bf 2，依据见 `build_scored_1218.py`）；量化预览脚本试算后弃用（会误降 Narcissus 等真 S）。\n"
    "- **三关**：门① symmetric **0.417**（2612.25832 vs arXiv:2611.40451；watch 1 对判读非同质、legacy 0.385）PASS；"
    "门② **4 个 L1 纯值即达 PASS**（生成与世界模型 3 / 化身与人体 1 / 空间感知与建图定位 4 / 感知与认知 2；未回补）；"
    "门③ **4.70 vs 4.566**（[2026-11-18, 2026-12-18)、1,273 条入窗、剔本批两批）margin **+0.134**、heavy_day_raw=true、blockbuster=true、s_awarded=true → **重磅日授 S 8 篇**"
    "（2612.26114 4.70 / 2612.26671 4.42 / 2612.27150 4.42 / 2612.25705 4.35 / 2612.26381 4.34 / 2612.27228 4.34 / 2612.25196 4.30 / 2612.26339 4.22）。\n"
    "- **敏感性口径**：S 全部由 2612.26114（Narcissus 4.70）单篇支撑；其任一 0.20 维度（IMP/NOV）5→4 → **4.50**，任一 0.15 维度（TEC/PER）5→4 → **4.55**，均 < 4.566 → margin 转负、blockbuster=false → **全批 0 S**（次高 4.42 不能独立触发）；4.70 比窗口前最高 4.65（2612.12068，12-10）高 0.05，属窗口新最高。\n"
    "- **backfill-1218**：RSS `replace` 252 条中 XR 未入馆 27 篇筛 6 篇：DB-VIO 4.30 A / HOLODECK 2.0 3.77 A / MURMR 3.70 A / FlexGuard 3.47 B / 光场遮挡去除 3.32 B / 间歇 GNSS LI-SLAM 3.09 B；首发月 2025-07~2026-07，单列不混入主批。\n"
    "- **产物**：registry 2,224 → **2,284**（+60，备份 `registry.jsonl.bak-20261218`）/ notes **1,815**（+58）/ daily **112**（+2）/ MOC 期次 **56**"
    "（`MOC-2026-12-18.md` + `MOC-backfill-1218.md`，总索引备份 `.bak-20261218`）/ 报告 30,873 + backfill 9,312 字符。\n"
    "- **门禁**：`check_release.py` **PASS**（G1 2284/1815/112、G2 四字段+窗口、G3 授予 S=True/backfill S=0/泄漏 0、R 4.0% OK、G5 PASS、G6 2,050/2,050，记账 30 批）；"
    "unittest 38 例 OK；`check_rules` PASS（R1–R5）；`check_audit_guard` PASS（51 份、违规 0）；`health` 无劣化；`smoke_hub.mjs` **PASS**（自选端口 9517，DATA=DISK，lastThree 含 12-18）。\n"
    "- **发布**：渠道② commit `03c8ffa` → 增量 192 blob（未变 4,487、删除 0）→ main `e03af629` → deploy `50134679611` success、CI `50134679676` success → 线上 **206 / 11,351,659 bytes**、DATA 2284-1815-112、12-18 卡 54 篇 avg 3.86 max 4.70、backfill-1218 卡 6 篇 avg 3.608 max 4.30；归一化 `meta.generated` 后 md5 `96b628eb…` 与本地判等；"
    "渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 301→www 最终 200、产物 11,353,663 bytes（+2,004 注入）、DATA 段 6,912,271 相同且 JSON 判等 True、三计数一致。发布记录回填 commit `d6e10a8` 增量推送。\n"
    "- **本批踩坑**：① `extract_js_1117.py` 抽出的 **block0 是 `<script id=\"hub-data\" type=\"application/json\">` 的 JSON**，`node --check block0.js` 会报 `Unexpected token ':'`（对象字面量被判成块标签）——应 `json.loads` 校验 block0，只对 JS 块（block1/block2）跑 `node --check`；"
    "② 子代理 **三篇误标 PARTIAL**（2604.05156 / 2612.26249 / 2612.25656 manifest 实为 L0/FULL）→ 用 `_fix_gist_1218.py` 清掉 gist/digest 中「PARTIAL」字样，真实 PARTIAL 为 2612.25203 / 2612.25393 / 2612.25479；"
    "③ 渠道③ `workbuddy.link/p/...` 返回 **301** 而非 200，需跟随重定向确认最终 200（www.workbuddy.link）；产物仍为 200；"
    "④ `data/backfill_pool_1218.json` 漏 `cat`/`published_rss`/`announce` 字段 → 从 `old_replace_1218.json` 回填后再评分。\n"
    "- **下次必读**：① **12-19（周六）02:30**：若 12-18 周五公告组于 12-18 08:00 北京时间释放则处理 12-18 组；周六若 `skipDays` 无新组则走状态日（须 listing 日期头 + API 前沿 + RSS 三源互证）；"
    "② 门③ 现算（窗口 [2026-11-19, 2026-12-19)，本批 60 篇入窗、11-18 出窗；现基线 4.566 仅参考）；"
    "③ 评分提示词须明确「5 分稀缺、历史 5 分率约 10%」并给维度配额，防子代理严重度漂移（本批 24.5% 触发 26 篇人工 OVERRIDE）；"
    "④ 硬件显示侧（波导/可变焦/近眼光学）连续多批 0 篇；⑤ `audit_listing_*.py` 用 `http_get`/`parse_listing_page` 命名，收尾前清 `scripts/_*.py`。\n"
)

PIT = (
    "\n\n## 2026-12-18 执行史（第四十八次运行 · 周五 · 12-17 周四公告批次）\n\n"
    "- **状态**：成功（**主批 54 篇 S8/A38/B6/C2（均值 3.860，Top10 门槛 4.12，最高 Narcissus 4.70）+ backfill-1218 6 篇 A3/B3（最高 4.30）**；重磅日授 S 8 篇）。\n"
    "- **对账**：12-17 单日组 **614 槽位 / 501 唯一**（7/7 declared=got：CV 204 / GR 19 / HC 32 / MM 11 / RO 100 / AI 227 / IV 21）；12-18 组 02:30 未释放；12-16 复采 710/588，未入馆 537 篇全已处置 → 0 漏网；RSS --no-filter 753 条（new 328 / replace 252 / cross 173），覆盖率 1.0000。\n"
    "- **甄别/残差**：KW 58 + 标题扩展 28 + COOCC 14 = 100 → keep 38 / drop 62；残差 401 判 16（4.0%）全采纳；主批 38 + 16 = 54；旧稿 replace 27 筛 6 → backfill-1218；全文 60 = 57 L0/FULL + 3 PARTIAL；manifest 1,990→2,050。\n"
    "- **评分校准**：4 组子代理 5 分率 24.5% vs 历史 9.9%（严重度漂移）→ 主会话逐篇锚点复核 OVERRIDE **26 篇**；定量预览脚本试算后弃用。\n"
    "- **三关**：门① 0.417（watch 1 对判读非同质、legacy 0.385）PASS；门② 4 L1 纯值即达（未回补）PASS；门③ **4.70 vs 4.566**（[2026-11-18, 2026-12-18)、1,273 条入窗、剔两批）margin **+0.134**、blockbuster=true → 授 S 8 篇；敏感性：Narcissus 任一 0.20 维 5→4 → 4.50、任一 0.15 维 → 4.55 均 < 4.566 → 0 S；4.70 为窗口新最高（前最高 4.65）。\n"
    "- **产物**：registry 2,224→2,284；notes 1,757→1,815；daily 110→112；MOC 56；报告 `XR-Daily-Report-2026-12-18.md` + `XR-Backfill-Report-1218.md`；check_release PASS（30 批）；unittest 38 OK；check_rules/health/audit_guard PASS；smoke PASS。\n"
    "- **发布**：渠道② commit 03c8ffa → main e03af629 → deploy 50134679611 success（线上 206 / 11,351,659 bytes、md5 norm 96b628eb… 判等）；渠道③ node 0eBD76vDhz62bdyUlDMgqj 覆盖发布（链接 301→www 200、产物 11,353,663 bytes、DATA 段 6,912,271 相同 JSON 判等 True）；发布记录回填 commit d6e10a8 推送。\n"
    "- **新踩坑**：① block0 是 JSON 数据块，`node --check` 会报 Unexpected token ':'（预期），应 `json.loads`；JS 块为 block1/block2；"
    "② 子代理把 3 篇 FULL 误标 PARTIAL（2604.05156/2612.26249/2612.25656）→ 清除误标；③ 渠道③短链返回 301（→www 200），核验须跟随重定向；"
    "④ backfill 池缺 cat/published_rss/announce 字段 → 从 old_replace 回填。\n"
    "- **下次必读**：① 12-19（周六）看 12-18 周五公告组是否于 12-18 08:00（北京时间）释放；周末 skipDays 则状态日；② 门③ 现算（勿沿用 4.566）；③ 评分提示词定位「5 分稀缺」防漂移；④ 硬件显示侧仍 0 篇。\n"
)

for p, txt in (
    (r"D:/Agent/WorkBuddy/Research/.workbuddy/memory/automations/728fcb37-4f34-42c0-be0d-2e6662ccc5d5/memory.md", RUN),
    (r"D:/Agent/WorkBuddy/Research/.workbuddy/memory/automations/5c3e1e0a-8a20-4391-905c-7edd23d74a2b/memory.md", PIT),
):
    s = io.open(p, encoding="utf-8").read()
    assert "## 2026-12-18（周五 02:30）" not in s
    assert "## 2026-12-18 执行史（第四十八次运行" not in s
    io.open(p, "w", encoding="utf-8").write(s.rstrip("\n") + txt)
    print("ok", p)
