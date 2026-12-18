# XR 每日论文雷达 · 论文解读知识库

> AR / VR / MR / XR 方向每日论文自动追踪 → 7 维度评分 → Top10 全文精读 → 原子化笔记 + MOC 索引的知识库，以及一个自包含的前端归纳整理页。

## 这是什么

一个每日自动运行的论文雷达：从 arXiv（RSS + API 双通道）拉取 7 个分类（cs.CV / cs.GR / cs.HC / cs.MM / cs.RO / cs.AI / eess.IV）的最新论文，按 XR 关键词与人工判读甄别，用固定的 7 维度体系评分，选出前十做全文精读，沉淀为「原子笔记 + MOC 索引」形式的知识库，并汇总成一个可检索、可筛选、可排序的单页应用。

## 在线访问

| 渠道 | 链接 |
|---|---|
| 前端归纳整理页（WorkBuddy 托管） | **暂停**：https://xr-paper-hub.app.workbuddy.host/ 当前返回 403「链接不完整」，待托管侧重签 |
| 前端归纳整理页（GitHub Pages，每日 06:00 同步） | https://aber2210.github.io/xr-paper-radar/ |

两个渠道内容同源，均为 `web/xr-paper-hub.html` 这一个**自包含单文件**（页面本身无外部依赖，双击即可打开；页面内的报告/笔记链接指向本仓库文件页，需联网）。
GitHub Pages 由 `.github/workflows/deploy-pages.yml` 自动部署：仓库内已提交该文件则直接使用，否则在构建时从 WorkBuddy 托管链接拉取最新版本（双模式，保证两渠道同源）。

## 目录结构

```
web/xr-paper-hub.html      前端归纳页（自包含单文件，由 build_frontend 生成；2026-12-15 起**不再入库**，CI 构建，约 10 MB）
papers/
  library/registry.jsonl   文献库总账（每篇一行：7 维评分/档位/证据等级/批次/l1/l2/track）
  notes/                   原子笔记（每篇一篇：结论/方法/实验/创新/局限）
  MOC/                     每日 MOC + 总索引（状态注记/排行榜/赛道分布）
  daily/<日期>/            每日 7 维对比表、评分明细、运行日志
reports/                   每日解读报告、backfill 报告与周报（XR-Weekly-Report-<YYYY-Www>.md / XR-Weekly-Index.md）
scripts/                   全流程脚本（拉取/评分/产物/前端构建/周报/漏网对账）
data/                      中间数据（RSS 落盘、评分 JSON、漏网审计产物）
```

## 7 维度评分体系（固定权重保证跨日可比）

| 维度 | 含义 | 权重 |
|---|---|---|
| IMP | 问题重要性 | 0.20 |
| NOV | 方法创新性 | 0.20 |
| TEC | 技术完整度 | 0.15 |
| EXP | 实验强度 | 0.15 |
| PER | 性能增益 | 0.15 |
| TRL | 落地成熟度 | 0.08 |
| REP | 可复现与影响力 | 0.07 |

档位：S ≥ 4.20 **且当日通过门③（重磅日）**；A 3.60–4.20；B 3.00–3.60；C < 3.00。
**「险过」不授予 S**：当日最高分与库内近 30 天 Top10 均分之差 **< 0.05** 时，即使机械判为重磅日，也不得宣称重磅工作——本批按 `blockbuster=false` 参与档位判定，因此 **A 的上界不封顶于 4.20**（≥4.20 而 S 未授予者一律记 A，并在表内注明达线）。`data/gates_<日期>.json` 同时保留 `heavy_day_raw`（机械值）/ `margin` / `blockbuster`（参与档位判定）/ `s_awarded` 四个字段，事后可自证用的是哪套口径。
backfill 批次（历史补录/旧稿再公告）最高记 A，不参与当日 S 级判定——因此**「等级 S」不等于「分数 ≥ 4.20」**：
按价值找论文请用分数排序，按"当日重磅"找请用等级。

每次运行还执行覆盖度三关（防同质、保方向覆盖、防评分拔高）：① 与文献库最大标题 Jaccard < 0.62；② Top10 覆盖 ≥ 4 个 L1 大类且任一 L1 ≤ 4 篇；③ 当日最高分对比库内近 30 天 Top10 均分（非重磅日不拔高、不虚构 S 级）。

## 赛道分类体系

2026-12-11 起采用两级体系：**8 个 L1 大类 + 32 个 L2 子类**，判定轴为「论文主要贡献落在哪一技术层」，单标签。
registry 与笔记 frontmatter 写 `l1` / `l2` / `l2_conf`；旧 12 赛道保留在 `track` 字段作为历史口径。
改造背景、量化依据与迁移记录见 `reports/赛道分类重构方案.md`，迁移脚本 `scripts/migrate_tracks.py`（默认 dry-run，`--apply` 才写盘）。

## 证据等级口径

- `FULL`：已抓取全文（arxiv.org/html，L0），评分经全文复核；
- `PARTIAL`：正文不完整（ar5iv 降级），按摘要级评估并显式标注；
- `ABSTRACT_ONLY`：仅摘要评分，registry 如实标注。

## 周报总结

按 **ISO 周（周一~周日）** 汇总，按批次运行日归属；逐日读取 `papers/daily/*/7dim-table.md`（每日解读权威清单）并用 `papers/library/registry.jsonl` 富化。

- 产物：`reports/XR-Weekly-Report-<YYYY-Www>.md`（每周一份）与 `reports/XR-Weekly-Index.md`（周度总览）；前端归纳页新增「周报总结」标签页。
- 口径：周报是派生汇总，不改各日评分/档位/三关判决；S 级仅沿用各日 `blockbuster=true` 的授予结果，**backfill 单列、永不记 S**；与 registry 的历史口径差在该周周报 §七如实披露。
- 当周未结束时标注「进行中」，随每日运行自动刷新；周结束后自动归档。
- 历史回填 / 手动刷新 / 校验：

```bash
python scripts/build_weekly.py                 # 逐日读取历史数据并刷新全部周报 + 总览（内容未变不写盘）
python scripts/build_weekly.py --week 2026-W51 # 只刷新指定周
python scripts/build_weekly.py --check         # 只校验报告与数据一致（不写盘）
```

- 自动执行：唯一聚合/渲染实现在 `scripts/lib/weekly.py`；`scripts/build_frontend.py` 每次构建都会自动调用并同步周报文件、注入前端 `DATA.weeks`。每日自动化流水线既有步骤必跑 `build_frontend.py`，因此未来新数据落盘后会自动更新周报与前端，无需另设定时任务。方案评估见 `reports/周报总结方案评估_20261218.md`。

## 自动化

每日定时运行（WorkBuddy 自动化任务驱动）：拉取 → 甄别 → 评分 → 三关 → Top10 全文精读 → 笔记/报告/MOC/registry → **重建前端 → 发布更新**。中断或漏跑的公告日由「漏网对账」机制（arXiv listing 页按公告日对账 registry）兜底补录。

## 本地重建前端

```bash
python scripts/build_frontend.py   # 从 registry/notes/daily 表重新生成 web/xr-paper-hub.html
```

## 诚实口径

- 报告显式区分「公告日」与「拉取日」；积压窗口如实标注，不伪装当日新论文。
- 评分不虚构：低量日不凑数，非重磅日无 S 级；方法路线落后者在索引与章节处标 ⚠️。
- backfill 批次（历史漏网/旧稿补录）单独编号，不与当日新稿混淆。

## 版本与回滚

每批交付后打一个注释标签，标签即「已验证可用」的回滚点：

```bash
git tag -n1                                   # 列出全部回滚点
git reset --hard <tag>                        # 全量回滚（代码 + 产物 + registry）
git checkout <tag> -- scripts/                # 只回滚脚本，保留已产出的知识库
```

标签口径：`v<主>.<次>-<日期>`（如 `v1.0-20261118`）。打标签前必须让发布门通过：

```bash
python scripts/check_release.py --smoke   # G1 计数一致 / G2 留痕齐全 / G3 档位自洽 / G4 前端冒烟
```

`data/fulltext/_manifest.json` 随版本提交（正文不入库），保证回滚后仍能复算 L0/FULL 与字符数。
