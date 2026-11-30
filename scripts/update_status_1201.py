# -*- coding: utf-8 -*-
"""更新 STATUS.md 到 2026-12-01 批次（定点替换 + 插入，按唯一前缀定位）。"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(ROOT)
P = 'STATUS.md'
ls = open(P, encoding='utf-8').read().split('\n')
n0 = len(ls)


def find(prefix, exact=False):
    hits = [i for i, l in enumerate(ls) if (l == prefix if exact else l.startswith(prefix))]
    assert len(hits) == 1, (prefix[:40], hits)
    return hits[0]


NEW_LAST = (
 '- **最后更新**：2026-12-01（**11-30 周一公告批次，合并 11-27 周五积压组**——11-27 公告组连续 3 日未释放'
 '（11-28/29/30 状态日）后与 11-30 组一次性释放：**1,080 槽位 / 896 篇唯一**；提交日 11-27×23 / 11-26×19 / '
 '11-30×13 / 11-25×5 / 11-19×1 / 10-30×1；RSS 7 分类 1,348 条、listing 100% 覆盖 → 免 id_list；'
 'KW 108 + 标题扩展词 33 = 141 → 剔 92 → 49，残差复核 755 判 13（1.72%）采纳 13 → **主批 62 篇**；'
 'backfill-1201 补录 5 篇；**门③ 4.57 vs 4.465、margin +0.105 → blockbuster=true，授 3 个 S**'
 '（11-17 整改以来第 2 次，首次为 11-26 批 +0.138）；门① 0.222、门② 6 赛道未回补；全文 67 篇 **L0/FULL 零降级**；'
 'registry 1332 → **1399**、笔记 954 → **1012**、daily 86 → **88**）')
NEW_LIB = (
 '- **当前库况**：registry **1399** / notes **1012** / daily **88** ｜ 最新真实批次 2026-12-01'
 '（62 篇，S3/A38/B14/C7，门③ margin +0.105、blockbuster=true）｜ 12-01 卡片 count=62 / '
 'backfill-1201 卡 count=5 ｜ 门③ 现算基线 **4.465**（窗口 [2026-11-01, 2026-12-01)，615 条入窗；'
 '三个 4.57 锚点 2611.06817 / 2611.11169 / 2611.32198 使基线由 4.432 → 4.459 → 4.465 连续上移）｜ '
 '**待处理窗口 = 今日 12-01 08:00 北京时间之后的公告批次**（预计 12-02 批次可见；11-30 组已消化完）')
NEW_O1 = (
 '| O-1 | 渠道① `xr-paper-hub.app.workbuddy.host` 返回 403（3174 bytes） | 双渠道变单渠道 | '
 '不修；报告如实写「渠道①不可用（第 N 批挂账）」，禁止声称已发布 | 托管侧重签后可恢复；'
 '累计 **42 批**（2026-10-21 ~ 12-01，按每日运行计含状态日） |')
NEW_O13 = (
 '| O-13 | `deploy-pages.yml` 的 **`schedule` 触发**必失败：`No artifacts named "github-pages" were found`；'
 '**11-26 追加观察**：push 与 `workflow_dispatch` 亦会复现（run `45682922667` / `45683161976` 连续 failure），'
 '而 `Upload artifact` 明确成功，`deploy-pages` 侧 `Found 0 artifact(s)`；'
 '**12-01 追加两条关键经验**：① `gh run rerun --failed` 会**再上传一份同名 artifact**，第二次报 '
 '`Multiple artifacts named "github-pages" ... count is 2`（比原故障更难恢复）；'
 '② 正解是 **`gh workflow run deploy-pages.yml --ref main` 起一个全新 run**（同一 SHA、尝试号 1、只有一份产物）→ 一次 success | '
 'push 触发的重部署偶发空跑；用 rerun 修会把 run 弄成「双产物」死局 | '
 '未改 workflow（如实登记）。**遇 `No artifacts` 不要 rerun**，直接 `gh workflow run` 起新 run；'
 '同一 SHA 起新 run 不产生额外提交 | 若平台固化为常态故障，再评估把 artifact 名改为带 `${{ github.run_attempt }}` 后缀 |')
NEW_4 = (
 '- **最近一批**：`2026-12-01` 判 **PASS**（G1 **1399/1012/88** 三计数一致（DATA 同值）；'
 'G2 `gates_1201.json` 四字段齐 + 窗口三项留痕（`window_excludes_today` / `window_excludes_this_run_batches` / '
 '`this_run_batches_excluded=[2026-12-01, backfill-1201]`）；G3 本批授予 S=True、backfill 记 S=0、泄漏 0；'
 'R 残差 1.72% OK）。记账已写入 `data/verdicts.jsonl`（共 13 批）。'
 '上一批 `2026-11-30` 判 **N/A（状态日）**（G1 1332/954/86）；`2026-11-28` / `2026-11-29` 亦 N/A。'
 '**读数提示**：本批 `s_awarded=true` 是 11-17 整改以来第 2 次，且 margin 仅 +0.105（首次 +0.138），'
 '3 个 S 的对外表述须限定在「能力级突破 + 明确边界」。')

i = find('- **最后更新**：')
ls[i] = NEW_LAST
i = find('- **当前库况**：')
ls[i] = NEW_LIB
i = find('| O-1 |')
ls[i] = NEW_O1
i = find('| O-13 |')
ls[i] = NEW_O13
i = find('- **最近一批**：')
ls[i] = NEW_4

MARK = '**2026-11-30（状态日 · 11-27 周五公告组连续第 3 日未释放 · 0 新稿）**'
i = find(MARK, exact=True)
ls[i] = '**2026-11-30（上一批，留档：状态日 · 11-27 周五公告组连续第 3 日未释放 · 0 新稿）**'

BLOCK = [
 '**2026-12-01（11-30 周一公告批次 · 合并 11-27 周五积压组 · 主批 62 + backfill 5）**',
 '',
 '- [x] `python scripts/check_release.py` → **PASS**（G1 **1399/1012/88** ｜ '
 'G2 `gates_1201.json` 无缺、险过四字段齐 ｜ G3 授予S=True、backfill 记S=0、泄漏 0 ｜ R 残差 1.72% OK）；'
 '判决已自动记账（`data/verdicts.jsonl` 共 13 批）',
 '- [x] `python scripts/check_audit_guard.py` → **PASS**（34 份脚本：守卫 16 / 基线豁免 18 / 违规 0；'
 '本日新增 `audit_listing_1201.py` 自带 `ok_cats<7 → exit 2` 且在任何 `json.dump(...missed...)` 之前）',
 '- [x] 对账 `audit_listing_1201.py` **7/7 分类 exit 0**：最新公告日**均为 2026-11-30**；'
 '`NEW_DAYS=11-27~12-01` 中 11-27/28/29 与 12-01 四日 `declared=None / got=0`；'
 '11-30 组逐分类 declared=got（CV 410 / GR 17 / HC 31 / MM 8 / RO 177 / AI 410 / IV 27 = **1,080 槽位 / 896 唯一**）',
 '- [x] 上一组复采：11-26 组逐分类 **declared=got（695 槽位）**，未入馆 **513 篇**与 11-27 批记录 ID 集合逐篇一致；'
 '本批 KW/扩展词命中与其**交集 0** → **0 漏网**',
 '- [x] RSS：`WROTE=1348`、`OK_CATS=7/7`，`lastBuildDate` Mon 30 Nov 07:42 UTC、条目 `pubDate` 全为 11-30（公告时间戳）；'
 'listing 896 篇 **100% 覆盖（缺收 0）**、摘要覆盖率 1.0000 → 免 API `id_list`；API 仅用于 54 篇提交日核验',
 '- [x] 召回与甄别 `triage_1201.py`：KW **108** + 标题扩展词 **33** = **141** → 逐篇核摘要剔 **92**（8 条正则归因，'
 '机器人操作 25 / 其他 21 / 自驾 14 / 医学 11 / LLM 10 / 2D 视觉 6 / 遥感 4 / 无线 1）→ **49**（KW 41 + 扩展词 8）',
 '- [x] 残差复核：`residual_scan.py dump/ingest` → 扫描 **755**、判 **13（1.72%）**、采纳 **13**'
 '（低于 11-27 的 5.71%，但采纳绝对数为近批最高，占主批 21%）；清单**未并入 registry**，13 篇另跑全文与评分',
 '- [x] 全文抓取：67 篇严格串行 3 s/篇（49 篇 3m14s + 18 篇）→ **67 L0 / FULL、零降级**（24,453–192,440 字符）；'
 '抽检 2611.36099 关键数字与全文一致，`title == id` / `len(title)<12` 抽查 0 命中',
 '- [x] 评分：7 组子代理 digest（10+10+10+10+9+9+9）+ 主会话按标准权重复核；6 处 `OVERRIDE` 校准'
 '（4 篇综述/艺术原型下调至 C，2 篇纯基准只修 PER）',
 '- [x] 三关：门① **0.222**（2611.37560 vs 库内 2611.26493）；门② **6 赛道、未回补**；'
 '门③ **4.57 vs 4.465、margin +0.105 → blockbuster=true**，授 3 个 S（4.57 / 4.35 / 4.30）',
 '- [x] 前端重建 `verified: {papers:1399, notes:1012, batches:88}`；12-01 卡 `count=62` / backfill-1201 卡 `count=5`；'
 '`BATCH_LABELS` 补 2 条中文标签；两个内联脚本 `node --check` 通过',
 '- [x] 前端冒烟 **PASS**：`papersEqDisk / notesEqDisk / batchesEqDisk` 全 true；5 标签渲染 4/2/2/3/1；'
 '排序 8 项单调性 + 隐藏开关 + 弹层三组交互；`nCards=88`；lastThree 首卡 2026-12-01；`PAGE_ERRORS: none`',
 '- [x] 总索引刷新：状态注记追加 12-01（含积压窗口 / 三关 / 证据等级 / 剔除归因 / 残差 / cross 说明）、'
 '批次表加 2 行、速查入口换 12-01、头部累计 1,399 与跨度到 12-01；明细段 61 段、白名单外 0 缺行',
 '- [x] 渠道② 已实推并核验：本地 commit **`5e05386`** → 增量推送 **121 blob**（未变 2,636 / 删除 0）→ '
 '远端 main **`dde36241`**；push 触发的 deploy run `46491265308` **failure**（`Found 0 artifact(s)`）→ '
 '`gh run rerun --failed` 后报 `Multiple artifacts ... count is 2` → 改用 `gh workflow run` 起全新 run '
 '`46491596516` **success**；线上 **HTTP 200 / 8,131,690 bytes**，LF 归一化 md5 `4cd37e50…` 与本地**逐字节相等**',
 '- [x] 渠道① 不可用：无 `workbuddy_sites_deploy` 工具，`xr-paper-hub.app.workbuddy.host` 根与子路径均 '
 '**403 / 3,174 bytes** → 报告写「渠道①不可用（累计第 **42** 批挂账）」，**未声称已发布**',
 '- [x] 本文件 §1/§4/§5 已按事实更新（O-1 → 42 批；O-13 补「rerun 会产生双产物、须用 workflow_dispatch 起新 run」；'
 '§4 最近一批改记 12-01 PASS）',
 '',
]

assert ls[i + 1] == '', ls[i + 1]
ls[i + 1:i + 1] = BLOCK

open(P, 'w', encoding='utf-8').write('\n'.join(ls))
print('STATUS.md %d -> %d lines' % (n0, len(ls)))
