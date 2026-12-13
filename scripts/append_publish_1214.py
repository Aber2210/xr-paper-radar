"""向 2026-12-14 报告追加「发布状态」段（渠道②/③ 实测值）。"""
import io

P = "reports/XR-Daily-Report-2026-12-14.md"
s = io.open(P, encoding="utf-8").read()

ADD = """

## 八、发布状态（本批实测）

### 8.1 前端构建与自检

- `scripts/build_frontend.py` → `verified: {'papers': 2040, 'notes': 1598, 'batches': 105}`，与磁盘三计数一致；`BATCH_LABELS` 已补 `2026-12-14` 中文标签。
- 内联两块 `<script>` 抽出后 `node --check` → **OK**（8,922,069 字符）。
- `scripts/smoke_hub.mjs`（自选端口 **9481**、独立 `--user-data-dir`）→ **PASS**：`DISK` = `DATA` = 2040/1598/105，`lastThree` = 2026-12-14 / 12-13 / 12-12，7 档排序单调、隐藏与弹层恢复、`PAGE_ERRORS: none`，`bodyLen` 27,581,679。
- `scripts/check_release.py` → **N/A**（状态日）：G1 2040/1598/105 PASS；G2 `gates_1214.json` 状态日分支 + 窗口三项 PASS；G3 授 S=False / backfill 0 / 泄漏 0 PASS；R 不适用；G5 批次表行 + 最后更新行 OK；**G6 清单 1,806 条 / .txt 1,806 一一对应 + 必填字段齐** OK。自动记账 → `data/verdicts.jsonl` 共 **26 批**。

### 8.2 渠道①（WorkBuddy 站点托管）—— 不可用

- 本会话 ToolSearch 检索 `workbuddy_sites_deploy` **无结果**（工具不在工具集）；`https://xr-paper-hub.app.workbuddy.host/` 与 `/index.html` 现测均 **403 / 3,174 bytes**。
- 按整改口径 2：**不声称渠道①已发布**，记为「渠道①不可用（累计第 **55** 批挂账）」，并由渠道③ 承担 WorkBuddy 侧发布。

### 8.3 渠道②（GitHub Pages）—— 已发布并核验

| 项 | 值 |
|---|---|
| 本地提交 | `67c0a34`（2026-12-14：周一状态日 0 新稿……daily 105） |
| 增量推送 | `push_to_github.py --incremental`：变更/新增 **26**、删除 0、未变 4,045；blob 26/26；远端 main → **`151cbe1f`** |
| 内容一致性 | `web/xr-paper-hub.html` 本地 blob `e8662bf5…` = 远端 contents sha `e8662bf5…`（逐字节一致） |
| 部署 | deploy-pages.yml run `49148139285` **success**（2m14s） |
| 线上核验 | **HTTP 200 / 14,048,527 bytes**、含 `const DATA`、`DATA` **2040/1598/105** 与磁盘一致、12-14 卡 `count=0` + `refPapers=52` |
| md5 | 线上 `ede86627…` = 本地 **LF 归一化**版 `ede86627…`（byte-equal） |

### 8.4 渠道③（资料库 Page，复用 node）—— 已发布并核验

| 项 | 值 |
|---|---|
| 覆盖导入 | `import_html.py web/xr-paper-hub.html --node-block-id 0eBD76vDhz62bdyUlDMgqj` → `KS_IMPORT_OK`（**未新建节点**，链接恒定） |
| 发布 | `publish_page.py --node-id 0eBD76vDhz62bdyUlDMgqj` → `KS_PAGE_PUBLISH https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` |
| 链接核验 | `curl -L` → **200**（裸链 301 → `www.workbuddy.link`，6321 bytes 外壳） |
| 产物核验 | 产物 14,051,182 bytes、含 `const DATA`、`DATA` **2040/1598/105** 与磁盘一致；比本地多 2,655 字符为平台注入属性（`DATA` 段差 87 字符），**不按整文件 md5 判等** |

- 编辑态链接：`https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`；发布态链接：`https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`。前者需登录编辑，后者对外只读。
"""

assert "## 八、发布状态" not in s
io.open(P, "w", encoding="utf-8").write(s.rstrip("\n") + ADD)
print("appended publish section, chars", len(s) + len(ADD))
