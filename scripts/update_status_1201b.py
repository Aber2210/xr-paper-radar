# -*- coding: utf-8 -*-
"""STATUS.md 补记：deploy artifact 竞态的处置（O-13）+ 渠道② 最终核验结果。"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(ROOT)
P = 'STATUS.md'
ls = open(P, encoding='utf-8').read().split('\n')
n0 = len(ls)


def repl(prefix, new):
    hits = [i for i, l in enumerate(ls) if l.startswith(prefix)]
    assert len(hits) == 1, (prefix[:50], hits)
    ls[hits[0]] = new


repl('| O-13 |',
 '| O-13 | `deploy-pages.yml` 的 **artifact 可见性竞态**：`Upload artifact` 已 finalize（Artifact ID '
 '`15412292649`、5,181,611 bytes），`deploy-pages` 在 **0.4 s 后**查询却 `Found 0 artifact(s)` 并**直接失败**——'
 '12-01 连续 3 次复现（run `46491265308` / `46492100269` / `46492258143`），事后查 '
 '`actions/runs/<id>/artifacts` 产物已在；且 **`gh run rerun --failed` 会再上传一份同名产物** → '
 '`Multiple artifacts named "github-pages" ... count is 2`，比原故障更难恢复 | '
 'push / schedule 重部署会随机空跑（内容、权限均无关，纯时序） | '
 '**已处置**：workflow 在 Upload 与 Deploy 之间加 `sleep 10`（远端 `b95530c0`），'
 'push 触发 run `46492480989` **一次 success**；**遇 `No artifacts` 不要 rerun**，'
 '改用 `gh workflow run deploy-pages.yml --ref main` 起全新 run（同 SHA、尝试号 1） | '
 '`schedule` 触发（每日 22:00 UTC）待实测确认；若仍失败再评估把 artifact 名带 `run_attempt` 后缀 |')

repl('- [x] 渠道② 已实推并核验：本地 commit **`5e05386`**',
 '- [x] 渠道② 已实推并核验：本地 commit **`5e05386`** → 增量推送 **121 blob**（未变 2,636 / 删除 0）→ '
 '远端 main **`dde36241`**；push 触发的 deploy run `46491265308` **failure**（`Found 0 artifact(s)`）→ '
 '`gh run rerun --failed` 后报 `Multiple artifacts ... count is 2`（rerun 会双上传）→ '
 '`gh workflow run` 起新 run `46491596516` **success**；'
 '随后两个收尾提交 `55ce3c0`（STATUS）与 workflow 修复（远端 `b95530c0`）各自触发 run '
 '`46492100269` failure / `46492480989` **success**（加 `sleep 10` 后不再空跑）；'
 '线上 **HTTP 200 / 8,131,690 bytes**，LF 归一化 md5 **`4cd37e50…`** 与本地 `web/xr-paper-hub.html` '
 '**逐字节相等**（含 `const DATA` / `2026-12-01` / `1399`）')

open(P, 'w', encoding='utf-8').write('\n'.join(ls))
print('STATUS.md %d -> %d lines' % (n0, len(ls)))
