"""2026-12-15 报告 §七发布记录回填（渠道①②③ 实测值）。"""
import io

P = "reports/XR-Daily-Report-2026-12-15.md"
s = io.open(P, encoding="utf-8").read()
old = "## 七、发布记录\n\n（发布后回填）"
assert s.count(old) == 1, s.count(old)
NEW = """## 七、发布记录

### 7.1 前端构建与自检

- `scripts/build_frontend.py` → `verified: {'papers': 2079, 'notes': 1632, 'batches': 106}`，与磁盘三计数一致；`BATCH_LABELS` 已补 `2026-12-15` 中文标签。
- 产出 `web/xr-paper-hub.html` 本地 **10,551,367 bytes**（10,304.1 KB），CRLF 0；内联脚本抽出后 `node --check` → **OK**。
- `scripts/smoke_hub.mjs`（自选空闲端口、独立 `--user-data-dir`）→ **PASS**：`DISK` = `DATA` = **2079/1632/106**，`lastThree` 含 2026-12-15，7 档排序单调、隐藏开关与弹层恢复、`PAGE_ERRORS: none`。

### 7.2 渠道②（GitHub Pages，必须实际推送）—— 已发布并核验

| 项 | 值 |
|---|---|
| 本地提交 | `c2fed61`（2026-12-15：12-14 周一合并公告批次 · 39 篇 · 0 S） |
| 增量推送 | `push_to_github.py --incremental`：变更/新增 **122**、删除 0、未变 4,074（远端 4,085 文件）；blob 122/122；远端 main → **`40319489`**（全 SHA `40319489b3574791724bd2e9aec5418d24c182eb`）；GitHub `pushedAt=2026-12-14T19:06:12Z` |
| 部署 | push 自动触发 `deploy-pages.yml` run **`49368354111`** → **success**（19:06:15Z → 19:06:58Z） |
| 线上核验 | **HTTP 200 / 10,551,367 bytes**、含 `id="hub-data"` 与 `const DATA`、`DATA` **2079/1632/106** 与磁盘一致、12-15 卡 `count=39 / avg=3.602 / max=4.37` |
| md5 | 线上 `def6c1b86ac8c1e2312a3276ddeaf3d7` = 本地 **LF 归一化**版 `def6c1b86ac8c1e2312a3276ddeaf3d7`（**byte-equal**） |

### 7.3 渠道③（资料库 Page，降级路径）—— 已发布并核验

| 项 | 值 |
|---|---|
| 覆盖导入 | `import_html.py "D:/Agent/WorkBuddy/Research/web/xr-paper-hub.html" --node-block-id 0eBD76vDhz62bdyUlDMgqj` → `KS_IMPORT_OK`（**复用既有节点，未新建**，链接恒定） |
| 发布 | `publish_page.py --node-id 0eBD76vDhz62bdyUlDMgqj` → `KS_PAGE_PUBLISH https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj` |
| 链接核验 | `curl -L` → **HTTP 200**（裸链接 301 → `www.workbuddy.link`，外壳 6,333 bytes） |
| 产物核验 | 发布产物 `.../page/0eBD76vDhz62bdyUlDMgqj/B9LHyvyUN67W/xr-paper-hub.html` 带 Referer 下载 **10,553,371 bytes**（比本地多 **2,004** 字符，经逐标签比对为平台注入的 `data-page-node-id` 等属性与 `inject.js` 标签，非内容差异）；`DATA` 段长度 **6,416,906** 与本地**完全相同**、JSON 对象判等 **True**、三计数 **2079/1632/106**、含 `2026-12-15` 卡（`count=39 / avg=3.602 / max=4.37`）；**不按整文件 md5 判等** |

- 编辑态链接：`https://www.workbuddy.cn/space/d/0eBD76vDhz62bdyUlDMgqj`；发布态链接：`https://workbuddy.link/p/0eBD76vDhz62bdyUlDMgqj`。前者需登录可编辑，后者对外只读。

### 7.4 渠道①（WorkBuddy 站点托管）—— 不可用

- 当前会话工具集仍无 `workbuddy_sites_deploy`；本批现测 `https://xr-paper-hub.app.workbuddy.host/` → **403 / 3,174 bytes**。
- 按整改口径：**不声称渠道①已发布**，记「渠道①不可用（累计第 **56** 批挂账：2026-10-21 ~ 12-15，按每日运行计含状态日）」，WorkBuddy 侧发布由渠道③ 承担。
"""
s = s.replace(old, NEW)
io.open(P, "w", encoding="utf-8").write(s)
print("report §七 backfilled; chars", len(s), "| contains 7.4:", "### 7.4" in s, "| placeholder left:", "（发布后回填）" in s)
