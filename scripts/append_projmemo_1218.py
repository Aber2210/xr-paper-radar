# -*- coding: utf-8 -*-
import io
import os

day = "D:/Agent/WorkBuddy/Research/.workbuddy/memory/2026-12-18.md"
body = (
    "# 2026-12-18（周五 02:30）· 处理 2026-12-17 周四公告组\n\n"
    "- 对账：12-17 单日组 614 槽位 / 501 唯一，7/7 declared=got；12-16 复采 710/588、未入馆 537 篇全已处置 → 0 漏网；12-18 组 02:30 未释放。\n"
    "- 甄别：RSS --no-filter 753 条（new 328 / replace 252 / cross 173），listing 覆盖 1.0000；KW 58 + 标题扩展 28 + COOCC 14 = 100 → keep 38 / drop 62；残差 401 判 16（4.0%）全采纳 → 主批 54 篇；backfill-1218 6 篇（A3/B3，最高 4.30）。\n"
    "- 评分：主批 S8/A38/B6/C2（均值 3.860）；子代理 5 分率 24.5% vs 历史 9.9% → 主会话 OVERRIDE 26 篇校准（量化预览试算后弃用）。\n"
    "- 全文 60 = 57 L0/FULL + 3 PARTIAL（2612.25203 / 2612.25393 / 2612.25479 仅落地页 chrome）；manifest 1,990→2,050。\n"
    "- 三关：门① symmetric 0.417 PASS（watch 1 对非同质）；门② 4 个 L1 纯值即达 PASS（未回补）；门③ 4.70 vs 4.566 margin +0.134、blockbuster=true → 重磅日授 S 8 篇（Narcissus 4.70 等）；敏感性：Narcissus 任一 0.20 维 5→4 → 4.50、任一 0.15 维 → 4.55 均 < 4.566 → 0 S；4.70 为窗口新最高。\n"
    "- 产物：registry 2,284 / notes 1,815 / daily 112 / MOC 56；报告 XR-Daily-Report-2026-12-18.md + XR-Backfill-Report-1218.md；check_release PASS（30 批）；unittest 38 OK；smoke PASS。\n"
    "- 发布：渠道② commit 03c8ffa → main e03af629 → deploy 50134679611 success（线上 206 / 11,351,659 bytes，归一化 generated md5 96b628eb… 判等）；渠道③ node 0eBD76vDhz62bdyUlDMgqj 覆盖发布（链接 301→www 200、产物 11,353,663 bytes、DATA 段 6,912,271 相同 JSON 判等 True）；发布记录回填 commit d6e10a8 已推。\n"
    "- 新坑：block0 为 JSON 数据块（node --check 报 Unexpected token ':' 属预期，用 json.loads；JS 块 block1/block2）；子代理 3 篇 FULL 误标 PARTIAL 已清；渠道③短链返回 301（→www 200）。\n"
)
if not os.path.exists(day):
    io.open(day, "w", encoding="utf-8").write(body)
    print("created daily log")

mp = "D:/Agent/WorkBuddy/Research/.workbuddy/memory/MEMORY.md"
s = io.open(mp, encoding="utf-8").read()
add = (
    "\n- **子代理严重度漂移校准（2026-12-18）**：1218 批四组子代理 IMP/NOV/TEC/EXP/PER 五维 5 分率 24.5%（1216/1217 为 9.9%）→ 主会话按统一锚点逐篇以全文证据复核，对 26 篇做 `OVERRIDE` 并在报告/STATUS 披露校准；量化分位预览会误降真 S（如 Narcissus），不采用；下批评分提示词须写明「5 分稀缺、历史约 10%」并给维度配额。\n"
    "- **前端 `node --check` 口径（2026-12-18）**：`extract_js_1117.py` 抽出的 block0 是 `<script id=\"hub-data\" type=\"application/json\">` 的 JSON，对它跑 `node --check` 必报 `Unexpected token ':'`（对象字面量被当块语句）——用 `json.loads` 校验 block0，只对 JS 块（block1/block2）做 `node --check`。\n"
    "- **渠道③ 短链返回 301（2026-12-18）**：`https://workbuddy.link/p/<node>` 现返回 301 → `https://www.workbuddy.link/p/<node>` 最终 200；核验链接须跟随重定向（`curl -L`）确认最终 200，产物 URL 仍 200 且比本地多 2,004 字节平台注入。\n"
    "- **重磅日敏感性写法（2026-12-18 例）**：4.70 vs 4.566（margin +0.134，blockbuster=true，S 8 篇）须写明「Narcissus 任一 0.20 维 5→4 → 4.50、任一 0.15 维 5→4 → 4.55，均 < 4.566 → margin 转负 → 全批 0 S」，并说明 4.70 高于窗口前最高 4.65（2612.12068）。\n"
)
assert "子代理严重度漂移校准" not in s
io.open(mp, "w", encoding="utf-8").write(s.rstrip("\n") + add)
print("MEMORY.md updated")
