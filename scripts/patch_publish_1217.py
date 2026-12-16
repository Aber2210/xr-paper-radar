# -*- coding: utf-8 -*-
import io

P = "reports/XR-Daily-Report-2026-12-17.md"
s = io.open(P, encoding="utf-8").read()
old = "（发布后回填）"
assert old in s
new = (
    "- **口径（2026-12-15 起生效）**：渠道①（WorkBuddy 站点托管）已停用（用户决定）；发布渠道固定为**渠道②（GitHub Pages）+ 渠道③（资料库 Page，复用同一 node）**，两端均推送并核验通过才算「发布完成」。\n"
    "- **渠道②（GitHub Pages）**：本地 commit `c205261` → `push_to_github.py --incremental`（Git Data API）变更/新增 124 blob、未变 4,366、删除 0 → 远端 main **`d483714c`**；"
    "push 触发 Deploy Pages run **`49881300122` success**（CI run **`49881299784` success**）。\n"
    "  - 线上核验（`scripts/check_pages_1217.py`，Range 分块 11×1MB 重组防截断）：HTTP 206、**11,105,225 bytes** = 本地构建字节数；`DATA` **2,224 / 1,757 / 110** 与磁盘一致；`2026-12-17` 卡 count=50 avg=3.624 max=4.65 grades S2/A33/B9/C6、`backfill-1217` 卡 count=5 avg=3.722 max=3.95；"
    "归一化 `meta.generated` 后 md5 `48a83e34ac3201d0eebda90832e539ee` 与本地一致。\n"
    "- **渠道③（资料库 Page）**：复用 node `0eBD76vDhz62bdyUlDMgqj`（`import_html.py --node-block-id` 覆盖导入 → `publish_page.py`）→ 链接 `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**；"
    "发布产物 **11,107,229 bytes**（比本地多 2,004，为平台注入 `data-page-node-id` 属性与 `inject.js`）；`DATA` 段长度 6,761,307 与本地相同、JSON 判等 True、三计数 2,224 / 1,757 / 110 一致（`scripts/check_page_1217.py` PASS）。\n"
    "- 结论：**渠道② + 渠道③ 双端已发布并核验通过**。"
)
s = s.replace(old, new, 1)
io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("report §7 filled")

P2 = "papers/daily/2026-12-17/run_log.md"
t = io.open(P2, encoding="utf-8").read()
old2 = "- 前端重建、发布与渠道核验由后续步骤执行（本脚本不触碰前端、不发布）。"
assert old2 in t
new2 = (
    "- **发布与前端核验（主会话回填）**：`build_frontend.py` verified **2224/1757/110** + `BATCH_LABELS` 补 `2026-12-17` / `backfill-1217`；内联 JS 块 `node --check` PASS；"
    "`smoke_hub.mjs` **PASS**（DATA=DISK、lastThree 含 12-17、40 卡、排序/隐藏/弹层全 true、`PAGE_ERRORS: none`）；`check_release.py` **PASS**（G1 2224/1757/110、G2/G3/G5/G6 PASS，记账 29 批）；unittest 38 例 OK；`check_rules` / `health` PASS。\n"
    "- **渠道②**：commit `c205261` → 增量 124 blob（未变 4,366、删除 0）→ main **`d483714c`** → Deploy Pages run `49881300122` success、CI `49881299784` success → 线上 **206 / 11,105,225 bytes**、DATA 2224/1757/110、12-17 卡 50 篇（avg 3.624 / max 4.65）与 backfill-1217 卡 5 篇（avg 3.722 / max 3.95）、归一化 md5 `48a83e34…` 判等。\n"
    "- **渠道③**：node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 200、产物 11,107,229 bytes（+2,004 注入）、DATA 段 6,761,307 相同且 JSON 判等 True、三计数一致。"
)
t = t.replace(old2, new2, 1)
io.open(P2, "w", encoding="utf-8", newline="\n").write(t)
print("run_log publish record filled")
