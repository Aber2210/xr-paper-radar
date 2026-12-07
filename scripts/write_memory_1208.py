# -*- coding: utf-8 -*-
"""向两个 automations memory 追加 2026-12-08 执行摘要（UTF-8 直写，避免 shell 引号问题）。"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

ADD_MAIN = """

### 2026-12-08（真实运行 · 12-07 周一公告批次 · 入馆 58 篇 · 0 S）

- **状态**：成功。12-05（周六）/ 12-06（周日）为 `skipDays`（`declared=None`），周末提交积压至 12-07 08:00 北京时间释放 → **合并组 561 槽位 / 470 唯一**；12-08 组 02:30 未释放（时刻未到）；12-04 组复采 292/15/23/5/127/285/15 全 `declared=got` → 0 漏网、免 backfill。
- **采集**：RSS `WROTE=66 OK_CATS=7/7`；`--no-filter` **689 条**（new 333 / cross 137 / replace 219）全 `published=2026-12-07`；listing 470 篇覆盖 **1.0000** → 免 `id_list`；陈旧 feed `cur_only=62~66`。
- **甄别**：KW 47 + 标题扩展 26 = **73** → 剔非 XR **33** → 40 → 全文后剔 1（`2612.06910` 车辆轨迹，`hand` 误命中）→ **39**；残差扫 `nonxr` **397** 判 **19（4.8%）** 采纳 19 → **58 篇（A39/B16/C3，S 0；new 49 / cross 9）**。
- **三关**：门① **0.357**（2612.07225 vs 2609.33330）/ 门② **6 赛道**（未回补）/ 门③ **4.39 vs 4.493**（[11-08, 12-08)、869 条入窗、剔本批）margin **−0.103**、`heavy_day_raw=false`、`blockbuster=false` → **无 S**；5 篇达 4.20 线记 **A†**（4.39/4.32/4.30/4.27/4.22）。
- **Top10**：2612.07380 触觉 4.39 · 2612.06653 GazeWAM 4.32 · 2612.07976 Re-Aim 4.30 · 2612.06631 Ithaca 4.27 · 2612.07222 STIER 4.22 · 2612.06393 Ani4D 4.07 · 2612.07147 RIM-Hash 4.07 · 2612.07365 MT-HOI 4.07 · 2612.07843 GeoStitch 4.07 · 2612.07009 Onto 4.05。**其中 5 席（#3/#4/#7/#9/#10）来自残差采纳**。
- **全文**：57 × L0/FULL + 1 × L1/PARTIAL（`2612.07166` 综述 5,589 字符）；manifest 抓前 19 → 抓后 **78 条**、本批 59 篇全在 → **未复现 O-15**。
- **产物**：registry **1700→1758**（备份 `.bak-20261208`，含 `announce_day`）｜ notes **1287→1342**（+55，C 级 3 篇不解读）｜ daily **98→99** ｜ `MOC-2026-12-08.md`（58 行 + 58 条要点）｜ 总索引**五处**齐（备份 `.bak-20261208`）｜ 报告 30,215 字符（含 6.6 发布核验）。
- **踩坑**：① `residual_scan.py` **分母 bug**（旧版把判定行数当扫描总数 → 首跑误报 19/19 = 100%），改为 `len(nonxr)` + 另存 `n_verdicts`；② `daily/7dim-table.md` 首版**无独立 arXiv 列且无 `## ` 分节** → `build_frontend.py` 解析出 **表内=0**（12-08 卡片空白、avg/max 均 None），按 12-05 口径重写表头（`# | arXiv | 论文 | … | 档 | 公告 | 证据` + `## 主批` 分节）后 =58；**凡自写 daily 表必须先对齐 `build_frontend` 的列名与分节要求**；③ `gates_1208.json` 字段 `lib_top10` 与 `check_release` 期望的 `top10_lib` 不一致 → 首判 **WARN**，统一后 **PASS**（下游无消费方）。
- **发布**：渠道② ✅ commit `27ea44b` → 增量 **167 blob** → main **`3ad9f2c7`** → run `47896337588` success；线上 **200 / 10,822,277 bytes**、md5 byte-equal、DATA **1758/1342/99**、12-08 卡 58 篇 / Top10 标记 10；文档二次推送 `8ae9c5b` → `0dc95a96` → run `47896731596` success，页面字节**不变**。渠道① ❌ 本会话仍无 `workbuddy_sites_deploy` → **累计第 49 批挂账**，未声称已发布。
- **下次必读**：① **12-09（周三）02:30 处理 12-08 单日公告组**（周二提交，08:00 释放）；② 门③ 基线 **4.493** 须现算——12-09 批将出窗 `2611.11169` 4.57（11-11 批）、入窗本批 4.39，基线大概率回落，勿沿用；③ **关键词盲区**：`world model` / `3D memory` / `revisit` 连续两批为残差最大来源（本批 Top10 5 席靠人工捞回），建议休整时补词表；④ O-15 manifest 覆盖**脚本仍未改**，真实批抓完先断言条目数；⑤ 渠道① 挂账 49 批。
"""

ADD_PTR = """

### 2026-12-08（真实批 · 12-07 周一公告批次 · 58 篇 · 0 S）

- 12-05/12-06 周末 `skipDays` 积压至 12-07 08:00 释放：**561 槽位 / 470 唯一**；真新 39 + 残差采纳 19 = **58 篇（A39/B16/C3，S 0，new 49/cross 9）**。
- 门① 0.357 / 门② 6 赛道 / 门③ **4.39 vs 4.493**（869 条入窗、剔本批）margin −0.103、blockbuster=false → 无 S，5 篇达线记 A†；Top10 最高 2612.07380 触觉 4.39，**5 席来自残差采纳**。
- registry 1700→**1758** / notes 1287→**1342** / daily 98→**99**；MOC + 总索引五处 + 报告齐；`check_release` **PASS**（20 批）、`smoke_hub` **PASS**。
- 渠道② ✅ main `3ad9f2c7` → run `47896337588` success，线上 200 / 10,822,277 bytes / md5 byte-equal；渠道① ❌ 挂账 **49 批**。
- 新增踩坑见 5c3e1e0a memory：残差分母 bug、daily 表缺 arXiv 列导致前端表内=0、gates `lib_top10` 口径漂移（WARN→PASS）。
"""

p1 = ".workbuddy/memory/automations/5c3e1e0a-8a20-4391-905c-7edd23d74a2b/memory.md"
p2 = ".workbuddy/memory/automations/728fcb37-4f34-42c0-be0d-2e6662ccc5d5/memory.md"
for p, add in ((p1, ADD_MAIN), (p2, ADD_PTR)):
    t = io.open(p, encoding="utf-8").read().rstrip("\n")
    if "2026-12-08（真实" in t:
        print("SKIP already present:", p)
        continue
    io.open(p, "w", encoding="utf-8").write(t + add)
    print("APPENDED", p, "chars", len(t + add))
