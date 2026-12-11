# -*- coding: utf-8 -*-
"""把发布记录回填进 2026-12-12 报告 §七"""
import io

p = "reports/XR-Daily-Report-2026-12-12.md"
s = io.open(p, encoding="utf-8").read()

old = """- **渠道②（GitHub Pages）** / **渠道③（资料库 Page）**：见本报告末尾「发布运行记录」小节（构建后回填）。"""
assert old in s, "锚点：发布记录"

new = """- **发布门**：`python scripts/check_release.py` → **VERDICT: PASS**
  - G1 计数 registry **2,040** / notes **1,598** / daily **103** ｜ 前端 DATA **2,040/1,598/103** → 一致。
  - G2 `gates_1212.json` 四项留痕齐（`heavy_day_raw=false` / `margin=−0.117` / `blockbuster=false` / `s_awarded=false`）+ 窗口三项（`window_excludes_today` / `window_excludes_this_run_batches` / `this_run_batches_excluded=[2026-12-12]`）。
  - G3 本批授予 S=false、backfill 记 S=0、本批泄漏 S=0。
  - R 残差复核 **4.0%（16/401）** → OK（阈值 12%）。
  - 记账已写入 `data/verdicts.jsonl`，累计 **24 批**。
- **前端冒烟**：`node scripts/smoke_hub.mjs 9477` → **SMOKE: PASS**
  - `DATA` 2,040 / 1,598 / 103 = 磁盘 `DISK` 同值；`lastThree = [2026-12-12, 2026-12-11, 2026-12-10]`；103 张批次卡；7 档排序单调；隐藏开关落盘与复原；信息弹层开合正常；`PAGE_ERRORS: none`。
  - 使用独立端口 + 独立 `--user-data-dir`，未复现 O-17（复用旧实例给出陈旧读数）。
- **渠道①（WorkBuddy 站点托管）**：本会话工具集中**不存在** `workbuddy_sites_deploy`（以「sites deploy / 发布应用 / deploy site」检索无命中）→ 按整改口径 9b 记为**不可用挂账（累计第 53 批，2026-10-21 起）**，**不声称已发布**。渠道③ 已稳定承担 WorkBuddy 侧发布（见下）。
- **渠道②（GitHub Pages）**：
  - 本地提交 `02691b2`（99 个变更条目）；`python scripts/push_to_github.py --incremental` → **109 个 blob**（未变 3,904、删除 0）。
  - 远端 `Aber2210/xr-paper-radar:main` = **`cdc6e965`**（`committer.date = 2026-12-11T18:58:39Z`）。
  - workflow run **`48853183530`**（head_sha = `cdc6e965`）**success**（约 50 s，未出现 O-13 / O-14，未启用 `gh workflow run` 兜底）。
  - 线上核验：`https://aber2210.github.io/xr-paper-radar/` **HTTP 200 / 14,006,192 bytes**；完整拉回解析 `const DATA` 为 **2,040 / 1,598 / 103**，页面含 `2026-12-12` 批次键；LF 归一化 md5 **`85818a120bffd182cc9344f1038f00fe`** 与本地 `web/xr-paper-hub.html` **byte-equal**。
- **渠道③（资料库 Page）**：
  - 复用既有节点 `0eBD76vDhz62bdyUlDMgqj`（kind=web，**未新建节点**，分享链接保持恒定）；`import_html.py --node-block-id` 覆盖 → `publish_page.py` → `KS_PAGE_PUBLISH https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`。
  - 线上核验：发布页 **HTTP 200**；发布产物 **14,008,847 bytes**，含 `const DATA`，解析为 **2,040 / 1,598 / 103**，页面含 `2026-12-12`（623 次出现，含批次标签与卡片）→ 与本地一致。
- **回滚点**：本批前远端 main `2fda32a2`（12-11 批次线上版本）；registry 备份 `papers/library/registry.jsonl.bak-20261212`，总索引备份 `papers/MOC/MOC-总索引.md.bak-20261212`。
"""

s = s.replace(old, new, 1)
io.open(p, "w", encoding="utf-8").write(s)
print("report §7 rewritten, lines =", s.count("\n"))
