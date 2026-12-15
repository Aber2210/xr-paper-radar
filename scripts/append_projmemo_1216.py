# -*- coding: utf-8 -*-
import io
import os

day = "D:/Agent/WorkBuddy/Research/.workbuddy/memory/2026-12-16.md"
body = (
    "# 2026-12-16（周三 02:30）· 处理 2026-12-15 周二公告组\n\n"
    "- 对账：12-15 单日组 1,168 槽位 / 1,001 唯一，7/7 declared=got；12-14 复采 593/490，未入馆 451 篇全已处置 → 0 漏网；12-16 组 02:30 未释放。\n"
    "- 甄别：RSS --no-filter 1,522 条（replace 521），listing 覆盖 1.0000；KW 93 + 标题扩展 42 + COOCC 29 = 164 → keep 58 / drop 106；残差 837 判 23（2.75%）全采纳 → 主批 81 篇。\n"
    "- backfill-1216：RSS replace 旧稿 9 篇（A8/B1，最高 4.00，首发 2024-10~2026-10）单列。\n"
    "- 评分：主批 S0/A51/B16/C14（均值 3.617），6 组子代理 + 主会话合并；全文 90/90 L0/FULL；manifest 1,845→1,935。\n"
    "- 三关：门① symmetric 0.545 PASS；门② 纯值 4 L1 → cap 回补一次（去 2612.19983、补 2612.20218）→ 5 L1 PASS；门③ 4.57 vs 4.530 margin +0.040、blockbuster=false → 0 S，7 篇 ≥4.20 记 A†。\n"
    "- 产物：registry 2,169 / notes 1,708 / daily 108 / MOC 54；报告 XR-Daily-Report-2026-12-16.md + XR-Backfill-Report-1216.md；check_release PASS（28 批）；smoke PASS。\n"
    "- 发布：渠道② main 02088d6a → deploy 49623064170 success（线上 206 / 10,893,592 bytes，DATA 归一化 md5 判等）；渠道③ node 0eBD76vDhz62bdyUlDMgqj 覆盖发布（DATA JSON 判等 True）。\n"
    "- 新坑：CI 现场构建改写 meta.generated → 渠道② 核验口径改为「字节数 + 归一化 generated 后 md5 + DATA 三计数」；library 脚本 client 模式须 ToolSearch connect_open_platform 换票后 --token-stdin。\n"
)
if not os.path.exists(day):
    io.open(day, "w", encoding="utf-8").write(body)
    print("created daily log")

mp = "D:/Agent/WorkBuddy/Research/.workbuddy/memory/MEMORY.md"
s = io.open(mp, encoding="utf-8").read()
add = (
    "\n- **渠道② 线上产物不再与本地 byte-equal（2026-12-16 起）**：`web/xr-paper-hub.html` 已出仓、CI 现场 `build_frontend.py` 构建，"
    "`meta.generated = datetime.now()` → 每次部署都不同。**核验口径：字节数相等 + `\"generated\":\"…\"` 归一化后 md5 判等 + DATA 三计数/批次卡一致**。\n"
    "- **资料库（library）脚本调用（2026-12-16）**：`runtime_context.py` 输出 `mode=client` 时须先 ToolSearch `connect_open_platform` → DeferExecuteTool `{skill_id:'library'}` 取 token，"
    "再 `printf '%s' <token> | python page/import_html.py --token-stdin <html> --node-block-id <id>`；脚本在 `.../plugins/marketplaces/workbuddy-builtin/skills/library/page/`"
    "（`import_html.py` / `publish_page.py` / `list_page_publish_artifacts.py`）。\n"
    "- **backfill 首次跨年（2026-12-16）**：`backfill-1216` 9 篇首发月 2024-10~2026-10（RSS replace 再公告），单列不混入主批、最高记 A；替换候选池 `data/backfill_pool_<MMDD>.json` 需人工筛。\n"
)
assert "渠道② 线上产物不再与本地 byte-equal" not in s
io.open(mp, "w", encoding="utf-8").write(s.rstrip("\n") + add)
print("MEMORY.md updated")
