"""回填 2026-12-14 执行记录到两份自动化记忆文件。"""
import io

INST = r".workbuddy/memory/automations/5c3e1e0a-8a20-4391-905c-7edd23d74a2b/memory.md"
MAIN = r".workbuddy/memory/automations/728fcb37-4f34-42c0-be0d-2e6662ccc5d5/memory.md"

INST_TEXT = """

## 2026-12-14（周一 02:30）· 状态日（连续第 2 个）· 0 新稿 · 12-11 组复核 0 漏网

- **状态**：成功，无新稿/无漏网/无 backfill。registry 维持 **2,040**（S33/A1086/B713/C208）、笔记 **1,598**、daily 104 → **105**、MOC 期次 **52**。
- **对账**：`audit_listing_1214.py` 7/7 exit 0，最新公告日全 **12-11**；12-11 组复采 **601 槽位 / 485 唯一**（CV208/GR11/HC18/MM3/RO94/AI260/IV7，逐分类 declared=got）；`NEW_DAYS=[12-12,12-13,12-14]` 三日 `declared=None`。
- **复核**：未入馆 **433 = 485 − 52**；`check_prev1211_1214.py` 三判据全成立、摘要覆盖 433/433、KW 命中 35 篇全在上批处置集合 → 0 漏网。
- **八路互证**：缓存穿透 `cb=1214a`（12-11）/ pastweek 7/7 / 跨学科 3/3 / API 双主机 200、前沿 12-10、`submittedDate` 12-12~12-14 六查询 total 全 0 / RSS **`WROTE=0 OK_CATS=7/7` 全空源（无陈旧 feed）** / abs 200。
- **门③**：现算 **4.537**（[2026-11-14, 2026-12-14)、1,133 条、无追加批）；**与上批同值属巧合**（11-13 与 12-13 各 0 条入窗）。
- **发布**：build verified 2040/1598/105；`node --check` OK；smoke PASS（9481，DATA=DISK，lastThree 含 12-14）；`check_release` N/A（G1/G2/G3/G5 PASS、**G6 1,806/1,806** OK，记账 26 批）。渠道② commit `67c0a34` → main `151cbe1f` → deploy `49148139285` success → 线上 200 / 14,048,527 bytes / md5 `ede86627…` = 本地 LF 归一化。渠道③ 复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖 + publish → 200、产物 14,051,182 bytes、DATA 一致。渠道① 第 **55** 批挂账（工具集仍无 `workbuddy_sites_deploy`，站点 403/3,174 bytes）。
- **本批新增经验**：① `gates_<MMDD>.py` 的 `TODAY` 是 `datetime.date(Y, M, D)` 而非 ISO 字符串，**全局把 `2026-12-13` 替换成 `2026-12-14` 不会改到它** → 首跑窗口仍是旧窗口；复制 gates 脚本必须单独修 TODAY 并核对 print 出的窗口边界。② 重算「同值」必须核对窗口内两侧各日条数（本次 11-13/12-13 均 0 条），否则无法区分「巧合」与「未现算」。③ `import_html.py` 无参数调用只报「文件路径无效」，不是参数错误；覆盖节点必须传 `--node-block-id`。
- **下次必读**：① **12-15（周二）02:30 处理「12-12/12-13 周末 + 12-14 周一」合并组**（槽位可能显著大于单日组，`show=500` 不足时按 declared≠got 补页），标注「公告日≠拉取日」、逐篇核 `published`；② 门③ 必须现算（12-15 起 12-14 批入窗、11-14 backfill 条目出窗，勿沿用 4.537）；③ 渠道① 挂账 55 批、渠道③ 常态执行；④ 抓取阶段对 ar5iv <6,000 字符结果换源重试（压 PARTIAL）。
"""

MAIN_TEXT = """

## 2026-12-14 批次（周一状态日 · 连续第 2 个 · 0 新稿）

- **结果**：0 新稿、0 漏网、无 backfill。registry 维持 **2,040**、notes **1,598**、daily **105**。listing 7/7 最新公告日 **12-11**；`NEW_DAYS=12-12/12-13/12-14` 三日 `declared=None`；12-11 组复采 601 槽位 / 485 唯一，未入馆 433 篇全落 12-12 处置集合、摘要覆盖 1.0000、KW 命中 35 篇全已处置。
- **数据源**：API 双主机 200、前沿 12-10、`submittedDate` 三日六查询 total 全 0；RSS **七分类全空源 `WROTE=0`**（无陈旧 feed，区别于 12-13）。
- **门③**：4.537（[11-14, 12-14)、1,133 条、无追加批），与上批同值为巧合（两端各 0 条入窗）。
- **发布**：渠道② main `151cbe1f` → deploy `49148139285` success → 线上 14,048,527 bytes / md5 byte-equal；渠道③ 复用 node 覆盖 + publish → 200、产物 DATA 三计数一致；渠道① 第 55 批挂账。
- **新坑**：`gates_*.py` 的 TODAY 是 `datetime.date()` 元组调用，**字符串替换不会命中**，复制脚本必须单独改并核对输出的窗口边界。
- **下次必读**：① 12-15（周二）02:30 处理周末 + 周一合并组，`show=500` 不足时补页；② 门③ 现算；③ 渠道① 挂账 55 批。
"""

for path, text in ((INST, INST_TEXT), (MAIN, MAIN_TEXT)):
    s = io.open(path, encoding="utf-8").read()
    assert "2026-12-14" not in s, path
    io.open(path, "a", encoding="utf-8").write(text)
    print("appended", path, "->", len(s) + len(text))
