# -*- coding: utf-8 -*-
"""append_publish_1207.py —— 向 12-07 报告与 run_log 追加发布记录（含反引号，故写成脚本文件执行）。"""
import io

REP = "reports/XR-Daily-Report-2026-12-07.md"
s = io.open(REP, encoding="utf-8").read()

old_head = "### 7.4 诚实口径汇总"
assert s.count(old_head) == 1
pub = """### 7.4 发布记录（双渠道）

| 渠道 | 状态 | 证据 |
|---|---|---|
| 渠道② GitHub Pages | **✅ 已实推并核验（单次推送）** | 本地 commit `220fbe5` → `scripts/push_to_github.py --incremental`（Git Data API，走 `api.github.com`，**未使用 git push 协议**）：变更/新增 **27** blob、删除 0、未变 3,276（远端 3,281 文件）→ 远端 main **`f4c51924`**（`pushedAt` 2026-12-06T18:39:50Z）；push 事件**自动生成** `deploy-pages.yml` run **`47686641640`**（未复现 O-14）→ **success**（首次即成功）；线上 `https://aber2210.github.io/xr-paper-radar/` **HTTP 200 / 10,442,201 bytes**、含 `const DATA`、按换行归一后与本地 `web/xr-paper-hub.html` **逐字节相等**（md5 `bf37e877445ccc0db50c9e9160e60fba`）；线上 DATA **1700 / 1287 / 98**、`2026-12-07` 卡 `count=0` + `refPapers=74` |
| 渠道① WorkBuddy 托管 | **⚠️ 不可用（累计第 48 批挂账）** | 本会话 ToolSearch **无** `workbuddy_sites_deploy` 工具；`https://xr-paper-hub.app.workbuddy.host/` 与 `/index.html` 均 **403 / 3,174 bytes** → 按整改口径 **不声称已发布**；恢复后首次运行须先补部署再报成功，且分享链接**不再视为恒定** |

### 7.5 诚实口径汇总"""
s = s.replace(old_head, pub, 1)
# 原「诚实口径」四条后补第 5 条
old5 = "4. 无 S 级、无 Top10 更新、无 registry 变更、无新笔记。"
assert s.count(old5) == 1
s = s.replace(old5, old5 + "\n5. 渠道② 已实推并逐字节核验；渠道① 连续第 48 批不可用，**未声称已发布**。", 1)
io.open(REP, "w", encoding="utf-8").write(s)
print("report", len(s), "chars; 7.4/7.5:", s.count("### 7.4 发布记录"), s.count("### 7.5 诚实口径"))

LOG = "papers/daily/2026-12-07/run_log.md"
g = io.open(LOG, encoding="utf-8").read()
anchor = "| 总索引维护 | 五处齐（文献库行 / 最后更新行 / 速查入口 / 批次表行 / 状态注记），另加 12-07 状态行 |"
assert g.count(anchor) == 1
g = g.replace(anchor, anchor + """
| 发布 渠道② | **✅ commit `220fbe5` → 增量 27 blob → main `f4c51924` → deploy `47686641640` success（首发即成功）→ 线上 200 / 10,442,201 bytes / LF 归一化 md5 `bf37e877…` byte-equal / DATA 1700-1287-98 / 12-07 卡 count=0 + refPapers=74** |
| 发布 渠道① | **⚠️ 不可用（累计第 48 批挂账）**：ToolSearch 无 `workbuddy_sites_deploy`，站点根与 `/index.html` 均 403 / 3,174 bytes，**未声称已发布** |""", 1)
io.open(LOG, "w", encoding="utf-8").write(g)
print("runlog", len(g), "chars")
