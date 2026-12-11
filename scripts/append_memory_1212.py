# -*- coding: utf-8 -*-
import io

p = ".workbuddy/memory/automations/5c3e1e0a-8a20-4391-905c-7edd23d74a2b/memory.md"
t = io.open(p, encoding="utf-8").read().rstrip("\n")

t += """

## 2026-12-12（周六 02:30）· 处理 2026-12-11 周五公告组 · 入馆 52 篇 · 非重磅日 0 S
- **对账**：`audit_listing_1212.py` 7/7 `declared=got`，最新公告日 12-11；单日组 **601 槽位 / 485 唯一**；**12-12 组 `declared=None/got=0`（周六 skipDays）**；12-10 组复采 7/7（cs.AI 补 15）→ unhandled=0，无 backfill。
- **采集**：RSS `--no-filter` **741 条**（new 351 / cross 134 / replace 256），published 全 12-11；listing 485 覆盖 **1.0000**。
- **甄别**：KW 45 + TITLE_EXTRA 27 + COOCC 12 = 84；keep **36** / drop **48**（泛 CV 21 / 机器人 18 / 遥感医疗 5 / 其他 4 / 未归组 0）；**NEG_LLM 移出 agentic/reasoning 后 COOCC 零误挡**。
- **残差**：401 扫描 → 16（**4.0%**，连续第 5 批低位）→ 采纳 16；「不再新增召回通道」的判断成立。
- **全文**：48 L0/FULL + 4 L1/PARTIAL（15574 / 16144 / 16687 / 17345，ar5iv 仅摘要页，7.7% 高于上批 1.7%）；manifest 52/52。
- **三关**：门① 0.294 / 门② **6 个 L1**（任一 ≤4，未回补）/ 门③ **4.42 vs 4.537**（[11-12, 12-12)、1,100 条入窗、剔除本批）margin **−0.117**、blockbuster=**false** → **0 篇 S**；4 篇 ≥4.20（16139 / 17342 / 17162 / 15683）按 grade_caliber 记 **A** + grade_note。
- **档位**：S0/A33/B15/C4，均值 3.711、中位 3.77（A 占 63.5% → 稳态高产日，非突破日）。
- **发布**：check_release **PASS**（2040/1598/103，记账 24 批）；冒烟 **PASS**（独立端口 9477）；渠道② commit `02691b2` → 增量 109 blob → main `cdc6e965` → run `48853183530` success → 线上 200 / 14,006,192 bytes / DATA 一致 / LF md5 `85818a12…` byte-equal；渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 200、产物 14,008,847 bytes、DATA 一致；渠道① ❌ 仍无 `workbuddy_sites_deploy` → **第 53 批挂账**。文档更新后二次推送 `227f8de6` / run `48854791066` success（HTML 未变，md5 仍 byte-equal）。
- **本次新增经验**：① 评分文件格式若与上批不同（本次为扁平 IMP..REP + note，而非嵌套 scores/zh/gist），必须先写 `notes_digest_<MMDD>.json` 补 zh/gist 再合并，否则 `build_scored` 直接 KeyError；② 报告里手写 52 行表格必出错位/占位行，**表格一律用脚本从 scored 生成**；③ STATUS / 报告的长文本改动用 `Write` 落 .py 补丁脚本再跑，**不要用 bash heredoc 内联 python**（内容含单引号即报 `unexpected EOF`）；④ `papers/MOC` 实际是 98 个文件（含 .bak 与索引），状态行写「期次 52」而非文件数。
- **下次必读**：① **12-13（周日）02:30 处理 12-12 公告组——但 12-12 是周六 skipDays，大概率为状态日**，须六路一致再落 N/A，不补造 residual；② 门③ 基线须**现算**（窗口滑至 [11-13, 12-13)，12-12 批条目仍在内）；③ 抓取阶段对 ar5iv <6,000 字符结果**自动换源重试**（abs → HTML → ar5iv），压 PARTIAL 比例；④ 残差率连续 5 批低位，别再扩召回通道；⑤ 渠道① 挂账 53 批，渠道③ 已常态执行（O-18 关闭）。
"""
io.open(p, "w", encoding="utf-8").write(t + "\n")
print("memory lines", (t + "\n").count("\n"))
