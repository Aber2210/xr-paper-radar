# -*- coding: utf-8 -*-
"""向 run_log 追加「发布与交付」段（内容含大量反引号，必须走文件而非 shell 内联）。"""
import io

P = "papers/daily/2026-12-05/run_log.md"
t = io.open(P, encoding="utf-8").read().rstrip() + "\n"

BLOCK = """
## 发布与交付

- **9a 前端**：`scripts/build_frontend.py` → `verified: {papers: 1700, notes: 1287, batches: 96}`，
  与磁盘三计数（registry 行 / notes .md / daily 目录）完全一致；输出 `web/xr-paper-hub.html` 10,146.6 KB；
  本批两个新区块已补中文标签（`2026-12-05` / `backfill-1205`），首轮构建因缺标签显示为裸日期，补后重建。
- **发布前校验**：`scripts/check_release.py` **PASS** —— G1 计数 1700/1287/96 与 DATA 一致；
  G2 `gates_1205.json` 险过四字段（today_max / base / margin / blockbuster）齐备；
  G3 本批授予 S = False、backfill 记 S = 0、泄漏 S = 0；R 残差扫描 511 / 疑似 26（5.1%）。
  判决已记账 → `data/verdicts.jsonl`（共 17 批）。
- **冒烟**：`scripts/smoke_hub.mjs` **PASS** —— hasData / papersEqDisk / notesEqDisk / batchesEqDisk /
  lastThreePresent / allTitled / tabsRender / noPageErrors / uiSorts / uiHide / uiPop 全 true，页面零报错；
  bodyLen 20,852,937。
- **渠道②（GitHub Pages）✅ 已实推并核验**：批次 commit `6602bb2` →
  `scripts/push_to_github.py --incremental`（变更/新增 **129**、删除 0、未变 3,131，远端 3,137 个文件）
  → main **`bce4c85a`**；`deploy-pages.yml` 运行 **`47406123935`** **success**（headSha = bce4c85a）；
  线上 `https://aber2210.github.io/xr-paper-radar/` **HTTP 200 / 10,389,341 bytes**、含 `const DATA`，
  按换行归一（本地 CRLF 730 行 / 线上 LF）后与本地产物 **byte-equal**（md5 `12391245b73af6a6be51b475ba75cdd8`）。
- **渠道①（WorkBuddy 站点）不可用**：本会话 ToolSearch **无** `workbuddy_sites_deploy`；
  `xr-paper-hub.app.workbuddy.host` 根与 `/index.html` 均 **403 / 3,174 bytes** →
  记「**渠道①不可用（累计第 46 批挂账）**」，**未声称已发布**
  （口径 = 按每日运行计含状态日，与 `STATUS.md` O-1 一致；12-01 起连续 42 / 43 / 44 / 45 → 本批 46）。
- **交付物**：`reports/XR-Daily-Report-2026-12-05.md`（78 KB，Top10 精读 10 章 + 全量 7 维表 + 覆盖校验 + 附录）、
  `reports/XR-Backfill-Report-backfill-1205.md`、`papers/daily/2026-12-05/{7dim-table,scored,run_log}.md`、
  `papers/daily/backfill-1205/7dim-table.md`、`papers/MOC/MOC-2026-12-05.md`、`papers/MOC/MOC-backfill-1205.md`、
  69 篇原子笔记（74 − 5 C）。
- **本批两次数据修补（留痕）**：① `_manifest.json` 被抓取脚本整体覆盖导致主批 55 篇 `evidence/level/chars` 为空，
  已由 `scripts/fix_evidence_1205.py` 从 `.txt` 头注释回填（scored 55 行 + registry 55 行）；
  ② backfill 的「首发日」原按 RSS `published` 取，实为 replacement 公告日，已改为按 arXiv id 前缀推首发月份。
  两次修补均为「把既成事实写对」，**不改变任何分数与档位**。
"""

io.open(P, "w", encoding="utf-8").write(t + BLOCK)
print("appended", len(BLOCK))
