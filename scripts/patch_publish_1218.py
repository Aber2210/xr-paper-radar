# -*- coding: utf-8 -*-
import io

P = "reports/XR-Daily-Report-2026-12-18.md"
s = io.open(P, encoding="utf-8").read()
old = "（发布后回填）"
assert old in s
new = (
    "- **口径（2026-12-15 起生效）**：渠道①（WorkBuddy 站点托管）已停用（用户决定）；发布渠道固定为**渠道②（GitHub Pages）+ 渠道③（资料库 Page，复用同一 node）**，两端均推送并核验通过才算「发布完成」。\n"
    "- **渠道②（GitHub Pages）**：本地 commit `03c8ffa` → `push_to_github.py --incremental`（Git Data API）变更/新增 192 blob、未变 4,487（远端 4,492 个文件）、删除 0 → 远端 main **`e03af629`**；"
    "push 触发 Deploy Pages run **`50134679611` success**（CI run **`50134679676` success**）。\n"
    "  - 线上核验（`scripts/check_pages_1218.py`，Range 分块 11×1MB 重组防截断）：HTTP 206、**11,351,659 bytes** = 本地构建字节数（`equal_raw True`）；`DATA` **2,284 / 1,815 / 112** 与磁盘一致；`2026-12-18` 卡 count=54 avg=3.86 max=4.70 grades S8/A38/B6/C2、`backfill-1218` 卡 count=6 avg=3.608 max=4.30 grades A3/B3；"
    "归一化 `meta.generated` 后 md5 `96b628eb98c5918f0fc4e35d98a2550c` 与本地一致（VERDICT: PASS）。\n"
    "- **渠道③（资料库 Page）**：复用 node `0eBD76vDhz62bdyUlDMgqj`（`import_html.py --node-block-id` 覆盖导入 → `publish_page.py`）→ 发布链接 `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`（301 → `https://www.workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` 最终 **HTTP 200**；编辑入口 `https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`）；"
    "发布产物 **11,353,663 bytes**（比本地多 2,004，为平台注入 `data-page-node-id` 属性与 `inject.js`）；`DATA` 段长度 6,912,271 与本地相同、JSON 判等 True、三计数 2,284 / 1,815 / 112 一致（`scripts/check_page_1218.py` PASS）。\n"
    "- 结论：**渠道② + 渠道③ 双端已发布并核验通过**。"
)
s = s.replace(old, new, 1)
io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("report §7 filled")

P2 = "papers/daily/2026-12-18/run_log.md"
t = io.open(P2, encoding="utf-8").read()
old2 = "- 前端重建、发布与渠道核验由后续步骤执行（本脚本不触碰前端、不发布）。"
assert old2 in t
new2 = (
    "- **发布与前端核验（主会话回填）**：`build_frontend.py` verified **2284/1815/112** + `BATCH_LABELS` 补 `2026-12-18` / `backfill-1218`；内联 JS 块 `node --check` PASS；"
    "`smoke_hub.mjs` **PASS**（DATA=DISK、lastThree 含 12-18、40 卡、排序/隐藏/弹层全 true、`PAGE_ERRORS: none`）；`check_release.py` **PASS**（G1 2284/1815/112、G2/G3/G5/G6 PASS，记账 30 批）；unittest 38 例 OK；`check_rules` / `health` PASS。\n"
    "- **渠道②**：commit `03c8ffa` → 增量 192 blob（未变 4,487、删除 0）→ main **`e03af629`** → Deploy Pages run `50134679611` success、CI `50134679676` success → 线上 **206 / 11,351,659 bytes**、DATA 2284/1815/112、12-18 卡 54 篇（avg 3.86 / max 4.70）、backfill-1218 卡 6 篇（avg 3.608 / max 4.30）、归一化 md5 `96b628eb…` 判等。\n"
    "- **渠道③**：node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 200（301→www）、产物 11,353,663 bytes（+2,004 注入）、DATA 段 6,912,271 相同且 JSON 判等 True、三计数一致。"
)
t = t.replace(old2, new2, 1)
io.open(P2, "w", encoding="utf-8", newline="\n").write(t)
print("run_log publish record filled")
