"""追加 2026-12-15 执行记录到两份自动化记忆文件。"""
import io

INST = r".workbuddy/memory/automations/5c3e1e0a-8a20-4391-905c-7edd23d74a2b/memory.md"
MAIN = r".workbuddy/memory/automations/728fcb37-4f34-42c0-be0d-2e6662ccc5d5/memory.md"

TEXT = """

## 2026-12-15（周二 02:30）· 处理 2026-12-14 周一合并公告组 · 入馆 39 篇 · 非重磅日 0 S

- **对账**：`audit_listing_1215.py` 7/7 exit 0，最新公告日全部 **2026-12-14**；12-14 组 **593 槽位 / 490 唯一**（CV 167 / GR 5 / HC 41 / MM 4 / RO 90 / AI 268 / IV 18，逐分类 `declared=got`）；12-12/12-13/12-15 组 `declared=None`/`got=0`。上一组 12-11 复采 601 槽位 / 485 唯一，未入馆 433 篇全落上批处置集合（`check_prev1211_1215.py` 三判据全成立、摘要覆盖 1.0000、KW 命中 35 全已处置）→ **0 漏网无 backfill**。
- **数据源**：API 双主机 200；RSS cs.CV 200（261 items、`lastBuildDate` Mon 14 Dec 05:03:09 UTC，skipDays Sat/Sun）；API cs.CV 前沿 `published=2026-12-11`；abs `2612.16144` 200 含 Abstract。RSS `--no-filter` **712 条**（new 338 / replace 222 / cross 152，`published` 全 2026-12-14）、listing 覆盖率 **1.0000**（490/490）。
- **甄别**：KW 43 + TITLE_EXTRA 19 + COOCC 11 = 73；`nonxr` 417 / `old_replace` 23 / `coocc_dropped` 3（均「无视觉/3D 锚点」）/ `inreg` 0；人工定稿池 82（73 + 残差 9）→ **keep 39 / drop 43**（机器人操作/具身策略 16（含 2612.17806）/ 泛 CV 13 / 遥感无人机自驾 7 / LLM·agent·安全 7 / 未归组 0）。
- **残差复核**：`residual_scan.py dump/ingest 1215` 扫描 **417 条**、疑似 **9 条（2.2%，近 6 批低位）**、采纳 9（三维表征与渲染 2 / 化身与人体 2 / 生成与世界模型 2 / 感知与认知 2 / 评测与数据 1）；只报警不入库。
- **全文**：`fetch_1215.py` → **39/39 L0/FULL**（无 PARTIAL、无失败、无 429）；manifest 1,806 → **1,845**（39/39，O-15 未复发）；G6 1,845/1,845。
- **评分**：4 组（10/10/10/9）× 主会话按标准权重重算 → **S0 / A23 / B11 / C5**，均值 **3.602**、中位 3.77；Top10：PolySplat 4.37 / WorldMemory 4.35 / EPO 4.22 / AnnoAnything3D 4.15 / RISC-3D 4.07 / 实时说话头 3.93 / VantagePoint 3.92 / VGTT 3.92 / Q3DPress 3.92 / FCP 3.85。
- **三关**：门①（`gate1.scan_gate1` symmetric）**0.500**（2612.17828 vs arXiv:2611.15435）PASS；watch 2 对（0.400：2612.18343↔2612.03438；0.500：2612.17828↔2611.15435）判读非同质；legacy 0.429 对照。门② Top10 覆盖 **7 个 L1**（任一 ≤4）PASS、纯值即达未回补。门③ **4.37 vs 4.530**（窗口 [2026-11-15, 2026-12-15)、**1,105 条入窗**、剔本批）margin **−0.160**、`heavy_day_raw=false`、`blockbuster=false`、`s_awarded=false` → **0 S**；3 篇 ≥4.20 按 `grade_caliber` 记 **A**（A† 标注）。
- **产物**：registry 2,040 → **2,079**（备份 `registry.jsonl.bak-20261215`；S33/A1109/B724/C213）/ notes **1,632**（+34，C 级 5 篇仅入馆不出笔记）/ daily **106** / MOC 期次 **53**（`MOC-2026-12-15.md`，总索引 1684→1703 行，备份 `.bak-20261215`）/ 报告 `reports/XR-Daily-Report-2026-12-15.md`（回填后 31,858 字符）。
- **门禁**：`check_release` **PASS**（G1 2079/1632/106；G2 四字段 + 窗口三项；G3 授予 S=False、backfill S=0、泄漏 0；R 2.2% OK；G5 PASS；G6 1,845/1,845；自动记账 **27 批**）；`smoke_hub.mjs` **PASS**（DATA=DISK 2079/1632/106、lastThree 含 12-15、无页面异常）；内联 script `node --check` OK。
- **发布**：渠道②（GitHub Pages）commit `c2fed61` → 增量 **122 blob**（未变 4,074、删除 0）→ 远端 main **`40319489`** → deploy run **`49368354111` success** → 线上 **HTTP 200 / 10,551,367 bytes**、含 `id="hub-data"` 与 `const DATA`、`DATA` 2079/1632/106、12-15 卡 39/3.602/4.37、md5 `def6c1b86ac8c1e2312a3276ddeaf3d7` = 本地 LF 归一化 **byte-equal**。渠道③（资料库 Page）复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + publish → 发布链接 `curl -L` **200**、产物 10,553,371 bytes（比本地 +2,004 为平台注入属性与 inject.js）、**`DATA` 段长度 6,416,906 与本地相同且 JSON 判等 True**、三计数一致、含 12-15。渠道① 现测 `workbuddy_sites_deploy` 仍不在工具集、站点 **403 / 3,174 bytes** → **第 56 批挂账，未声称已发布**。
- **本批新增踩坑**：① **把日志写进仓库会挡推送**——`data/push_1215.log` / `data/import_1215.log` 未跟踪即令 `push_to_github.py` 报「工作区有未提交改动」拒绝推送（exit 3）；日志一律写 `D:/Agent/.tmp/`，或提交前确认 `git status --porcelain` 为空。② 资料库**发布态产物会给所有标签注入 `data-page-node-id`（并插入 `inject.js` 标签）**，连 `<script id="hub-data">` 标签本身也被加 `data-pnid-children`，解析产物不能按字面 `<script id="hub-data" type="application/json">` 找，须定位 `id="hub-data"` 后的 `>` 与 `</script>`；尽管标签变了，`DATA` 文本段仍可逐字符一致（本批 data 段 6,416,906 相同、JSON 判等 True）。③ 前端 DATA 的批次卡在顶层键 **`batches`**（不是 `daily`），每卡字段 `key/count/avg/max/refPapers`。
- **下次必读**：① **12-16（周三）02:30 处理 12-15 周二公告组**（本次 02:30 早于 08:00 公告时刻，12-15 组尚未释放；须先对账确认 12-15 组槽位）；② 门③ 必须**现算**（窗口滑至 [2026-11-16, 2026-12-16)；12-15 批 39 条与 11-15 出窗条目将改变基线，勿沿用 4.530）；③ 渠道① 挂账 56 批，渠道②/③ 继续每批实际发布并核验；④ 抓取后继续断言 manifest 覆盖篇数（O-15 守卫）；⑤ 硬件显示侧仍无器件级破冰。
"""

for path in (INST, MAIN):
    s = io.open(path, encoding="utf-8").read()
    assert "## 2026-12-15（周二 02:30）" not in s, path
    io.open(path, "a", encoding="utf-8").write(TEXT)
    print("appended", path, "->", len(s) + len(TEXT))
