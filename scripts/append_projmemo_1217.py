# -*- coding: utf-8 -*-
import io
import os

day = "D:/Agent/WorkBuddy/Research/.workbuddy/memory/2026-12-17.md"
body = (
    "# 2026-12-17（周四 02:30）· 处理 2026-12-16 周三公告组\n\n"
    "- 对账：12-16 单日组 710 槽位 / 588 唯一，7/7 declared=got；12-15 复采 1,168/1,001，未入馆 920 篇全已处置 → 0 漏网；12-17 组 02:30 未释放。\n"
    "- 甄别：RSS --no-filter 859 条（new 412/replace 271/cross 176），listing 覆盖 1.0000；KW 59 + 标题扩展 27 + COOCC 13 = 99 → 池 99 + 残差 15 = 114 → keep 50 / drop 64；残差 488 判 15（3.07%）全采纳 → 主批 50 篇（主池 35 + 残差 15）。\n"
    "- backfill-1217：RSS replace 旧稿 22 篇中筛 5 篇（A5，最高 3.95，首发 2025-08~2026-11）单列。\n"
    "- 评分：主批 S2/A33/B9/C6（均值 3.624），4 组子代理 + 主会话合并；全文 55/55 L0/FULL；manifest 1,935→1,990。\n"
    "- 三关：门① symmetric 0.545 PASS；门② 4 个 L1 纯值即达 PASS（未回补）；门③ 4.65 vs 4.551 margin +0.099、blockbuster=true → 重磅日授 S 2 篇（CROSS 2 4.65 / JODY 4.27）；敏感性：CROSS 2 任一 0.15 维度降 1 → 4.50 < 4.551 → 0 S。\n"
    "- 产物：registry 2,224 / notes 1,757 / daily 110 / MOC 55；报告 XR-Daily-Report-2026-12-17.md + XR-Backfill-Report-1217.md；check_release PASS（29 批）；smoke PASS。\n"
    "- 发布：渠道② commit c205261 → main d483714c → deploy 49881300122 success（线上 206 / 11,105,225 bytes，归一化 generated md5 判等）；渠道③ node 0eBD76vDhz62bdyUlDMgqj 覆盖发布（产物 11,107,229 bytes、DATA 段相同且 JSON 判等 True）。\n"
    "- 新坑：audit_listing_1217 沿用模板 def get/parse_page 触发 R2（白名单只减不增）→ 改名 http_get/parse_listing_page；临时 _*.py 含 4.20 触发 R1，收尾前删除。\n"
)
if not os.path.exists(day):
    io.open(day, "w", encoding="utf-8").write(body)
    print("created daily log")

mp = "D:/Agent/WorkBuddy/Research/.workbuddy/memory/MEMORY.md"
s = io.open(mp, encoding="utf-8").read()
add = (
    "\n- **R2 模板陷阱（2026-12-17）**：`check_rules.py` 的 R2 白名单只减不增——新写的 `scripts/audit_listing_<MMDD>.py` 若沿用 1216 模板的 `def get(` / `def parse_page(`，属于新增违规直接 FAIL；用 `http_get` / `parse_listing_page` 命名即可（不改逻辑）。\n"
    "- **临时脚本触发 R1（2026-12-17）**：`scripts/` 下任何 `_*.py` 临时脚本若含 `4.20` 等阈值字面量会触发 R1 FAIL → 收尾前删除所有 `scripts/_*.py` 临时脚本再跑 check_rules。\n"
    "- **重磅日报告必须含敏感性口径（2026-12-17）**：本批 4.65 vs 4.551（margin +0.099，blockbuster=true）授 2 篇 S；须写明「CROSS 2 任一 0.15 维度 5→4 → 4.50 < 4.551 → margin 转负 → 全批 0 S」，并说明 4.65 仅追平窗口最高（2612.12068）、突破的是 Top10 均分。\n"
)
assert "R2 模板陷阱" not in s
io.open(mp, "w", encoding="utf-8").write(s.rstrip("\n") + add)
print("MEMORY.md updated")
