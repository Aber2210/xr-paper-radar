"""在 12-13 报告 §7.4 写入实际发布记录（渠道②/③/① 与核验数值）。"""
import io

P = "reports/XR-Daily-Report-2026-12-13.md"
s = io.open(P, encoding="utf-8").read()
old = "- 详见本文件末尾「发布状态」段（构建计数 / 冒烟 / 渠道② / 渠道③ / 渠道① 挂账数）。"
assert s.count(old) == 1
new = """### 7.4 发布记录

**构建**：`scripts/build_frontend.py` → `verified: {'papers': 2040, 'notes': 1598, 'batches': 104}`，与磁盘三计数一致；
产出 `web/xr-paper-hub.html` 13,699.1 KB（本地 14,027,898 bytes）。两块内联 `<script>` 抽出后 `node --check` → `SYNTAX_OK`。

**冒烟**：`scripts/smoke_hub.mjs`（未指定端口 → 9400–9999 自选空闲口 + 独立 `--user-data-dir`）→ `SMOKE: PASS`；
`DISK` 与 `DATA` 均为 **2040 / 1598 / 104**，104 张每日卡、`lastThree` 含 `2026-12-13`、
7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`。

**渠道②（GitHub Pages，已实际推送）**：本地 commit `fb24a86` → `push_to_github.py --incremental`
（变更/新增 **25**、删除 0、未变 4,018）→ 远端 main **`61291d45`** → push 事件自动触发
`deploy-pages.yml` run **`49011628208` success** → 线上
`https://aber2210.github.io/xr-paper-radar/` **HTTP 200 / 14,027,160 bytes**、含 `const DATA` 与 `2026-12-13`、
与本地 LF 归一化 **byte-equal**（md5 `f4d8212a7c1820b366284d75c762c910`）。

**渠道③（资料库 Page，降级路径，已发布）**：复用既有 node `0eBD76vDhz62bdyUlDMgqj`（**未新建节点**，分享链接恒定）→
`import_html.py --node-block-id` 覆盖 → `publish_page.py` →
发布态 `https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` **HTTP 200**（跟随 301 → `www.workbuddy.link`）；
产物 `https://workbuddy-space-static.codebuddy.work/page/0eBD76vDhz62bdyUlDMgqj/s7L9xAYHpX2h/xr-paper-hub.html`
带 `Referer` 下载 **200 / 14,029,815 bytes**、`DATA` 段长度 **2,285,514**（与本地一致）、`DATA` 三计数 **2,040 / 1,598 / 104**、含 `2026-12-13`。
（整文件比本地多 1,917 字符，经比对为平台注入的 `data-page-node-id` 编辑属性，非内容差异。）
编辑态：`https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`。

**渠道①（WorkBuddy 站点托管）**：`workbuddy_sites_deploy` 仍不在工具集中；域名 `https://xr-paper-hub.app.workbuddy.host/`
本批**复测仍 403 / 3,174 bytes** → 如实记「**渠道①不可用（累计第 54 批挂账）**」，**未声称已发布**；
WorkBuddy 侧发布由渠道③ 承担。
"""
s = s.replace(old, new)
io.open(P, "w", encoding="utf-8").write(s)
print("report §7.4 written; contains 7.4:", "### 7.4 发布记录" in s, "len", len(s))
