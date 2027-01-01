# -*- coding: utf-8 -*-
"""build_frontend.py — 从 registry + 原子笔记 + 每日 7 维表生成前端归纳整理页。

输出：web/xr-paper-hub.html（自包含单页，深色主题，五个标签页）

数据源与口径：
  papers/daily/<date>/7dim-table.md   各日权威论文清单（每日解读卡片以此为准）
  papers/library/registry.jsonl       全量评分登记（论文库 / 七维对比 / 富化信息）
  papers/notes/*.md                   原子笔记（frontmatter + ## 分节）
  papers/MOC/MOC-总索引.md            各日状态注记
  reports/*.md                        解读报告（链接）
"""
import json, os, re, glob, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ---- 解析层已抽到 scripts/lib/（B1）：本文件只保留调用，不再新写解析实现 ----
from lib.config import DIMS, NONXR, WEIGHTS          # noqa: E402
from lib.parse import base_id, parse_daily_table, parse_note, split_label   # noqa: E402
from lib.paths import read_text                       # noqa: E402
from lib import weekly as weekly_lib                  # noqa: E402

DIM_DEFS = {
    "IMP": "领域公认卡脖子 / 高频痛点",
    "NOV": "新范式 / 新架构",
    "TEC": "理论 + 系统 + 消融齐全",
    "EXP": "多数据集 + 真机 + 大样本用户实验",
    "PER": "相对 SOTA 提升 > 30%",
    "TRL": "已产品化 / 开源可商用（TRL 1-9 映射）",
    "REP": "有代码 + 数据 + 高引用 / 顶会",
}
BATCH_LABELS = {"2026-09-20": "2026-09-20 · 基线建库",
                "2026-10-17": "2026-10-17 · 10-16 公告批次（积压补齐）",
                "2026-10-18": "2026-10-18 · 无新稿（周日漏网对账日）",
                "2026-10-19": "2026-10-19 · 10-13~10-16 漏网补充补录（重磅日）",
                "2026-10-20": "2026-10-20 · 10-19 公告批次（重磅日）",
                "2026-10-21": "2026-10-21 · 10-20 公告批次（最大公告日，非重磅）",
                "2026-10-22": "2026-10-22 · 10-21 公告批次（非重磅，无 backfill）",
                "2026-10-23": "2026-10-23 · 10-22 公告批次（非重磅）",
                "2026-10-24": "2026-10-24 · 10-23 公告批次（非重磅，listing 对账补齐漏网 5 篇）",
                "2026-10-25": "2026-10-25 · 无新稿（周日漏网对账日，10-23 公告组复核 0 漏网）",
                "2026-10-26": "2026-10-26 · 无新稿（周一凌晨，周末积压公告未到时刻，10-23 公告组 411 篇全量复核 0 漏网）",
                "2026-10-27": "2026-10-27 · 10-26 公告批次（周末积压，非重磅，listing+RSS 互证）",
                "2026-10-28": "2026-10-28 · 10-27 公告批次（非重磅，listing+RSS 互证 0 漏网）",
                "2026-10-29": "2026-10-29 · 10-28 公告批次（非重磅，listing+RSS 互证 0 漏网；含 ParetoGS 补录）",
                "2026-10-30": "2026-10-30 · 无新稿（10-29 公告批次未释放：listing/API/RSS 三源互证；10-28 公告组复核 0 漏网）",
                "2026-10-31": "2026-10-31 · 10-30 公告批次（10-29 公告跳空后延迟释放，非重磅，listing+RSS 互证 0 漏网）",
                "2026-11-01": "2026-11-01 · 无新稿（周日周末无公告，listing/API/RSS 三源互证；10-30 公告组 728 篇全量重采复核 0 漏网）",
                "2026-11-02": "2026-11-02 · 无新稿（周一凌晨，周末积压公告时刻 08:00 晚于运行时刻；10-30 公告组单页复采 declared=got，710 篇摘要级复核 0 漏网）",
                "2026-11-03": "2026-11-03 · 11-02 公告批次（周末积压周一释放，非重磅，listing+RSS 互证 0 漏网；Top10 实数 9 篇）",
                "2026-11-04": "2026-11-04 · 11-03 公告批次（非重磅，listing 1000 篇+RSS 互证 62 篇中 35 篇 XR；门② 重筛一次；Top10 实数 10 篇全 A）",
                "2026-11-05": "2026-11-05 · 11-04 公告批次（非重磅，listing 450 篇+RSS 互证 22 篇中 9 篇 XR；Top10 实数 7 篇）",
                "2026-11-06": "2026-11-06 · 11-05 公告批次（重磅日 1 篇 S，listing 398 篇+RSS 互证 22 篇中 12 篇 XR；Top10 实数 10 篇）",
                "2026-11-07": "2026-11-07 · 11-06 公告批次（非重磅无 S，RSS 周六空源 listing 唯一采集渠道，386 篇摘要级命中 35 篇中 23 篇 XR；Top10 实数 10 篇）",
                "2026-11-08": "2026-11-08 · 无新稿（周日周六 skipDays 无公告，listing/API/RSS 三源互证；11-06 公告组 386 篇单页复采复核 0 漏网）",
                "2026-11-09": "2026-11-09 · 无新稿（周一凌晨，周末积压公告时刻 08:00 晚于运行时刻；11-06 公告组 386 篇单页复采复核 0 漏网）",
                "2026-11-10": "2026-11-10 · 11-09 公告批次（周末积压周一释放，非重磅无 S，listing 377 篇+RSS 互证 17 篇 v1 中 14 篇 XR；4 篇达 S 线记 A；Top10 实数 10 篇）",
                "2026-11-11": "2026-11-11 · 11-10 公告批次（重磅日 1 篇 S，listing 868 篇摘要级命中 49 篇 = RSS 真新 49 篇；31 篇 XR，Top10 实数 10 篇）",
                "2026-11-12": "2026-11-12 · 11-11 公告批次（非重磅无 S，listing 436 篇摘要级命中 28 篇 = RSS 真新 28 篇；15 篇 XR，Top10 实数 10 篇）",
                "2026-11-13": "2026-11-13 · 无新稿（arXiv 11-12 公告批次未释放，工作日公告跳空第 2 次；listing/API/RSS + 跨学科四分类五重互证；11-11 组 436 篇复采复核 0 漏网）",
                "backfill-1012-1015": "backfill · 10-12~10-15 漏网补录",
                "backfill-1020": "backfill · 10-16 漏网 + 旧稿再公告补录",
                "backfill-1021": "backfill · 旧稿 replace/cross 再公告补录",
                "backfill-1023": "backfill · 10-21 漏网补录 + 旧稿 replace/cross 再公告",
                "backfill-1024": "backfill · 10-23 公告 RSS 混入旧稿 replace 再公告",
                "backfill-1027": "backfill · 10-26 公告 RSS 混入旧稿 replace/cross 再公告（8 篇）",
                "backfill-1028": "backfill · 10-27 公告 RSS 混入旧稿 replace/cross 再公告（10 篇）",
                "backfill-1029": "backfill · 10-28 公告 RSS 混入旧稿 replace/cross 再公告（4 篇）",
                "backfill-1031": "backfill · 10-30 公告 RSS 混入旧稿 replace/cross 再公告（6 篇）",
                "backfill-1103": "backfill · 11-02 公告 RSS 混入旧稿 replace 再公告（2 篇）",
                "backfill-1104": "backfill · 11-03 公告 RSS 混入旧稿 replace/cross 再公告（8 篇）",
                "backfill-1105": "backfill · 11-04 公告 RSS 混入旧稿 replace/cross 再公告（8 篇）",
                "backfill-1106": "backfill · 11-05 公告 RSS 混入旧稿 replace/cross 再公告（6 篇）",
                "backfill-1110": "backfill · 11-09 公告 RSS 混入旧稿 v2+ 再公告（4 篇）",
                "backfill-1111": "backfill · 11-10 公告 RSS 混入旧稿 v2/v3 再公告（8 篇）",
                "backfill-1112": "backfill · 11-11 公告 RSS 混入旧稿 v2/v3 再公告（4 篇）",
                "2026-11-14": "2026-11-14 · 11-13 公告批次（11-12 跳空后延迟释放，合并 11-11/11-12 两日提交；非重磅无 S，listing 601 篇摘要级命中 43 篇 = RSS 真新 43 篇 + 标题级补扫 5 篇；20 篇 XR，Top10 实数 10 篇）",
                "backfill-1114": "backfill · 11-13 公告 RSS 混入旧稿 v2/v3 再公告（8 篇）",
                "2026-11-15": "2026-11-15 · 无新稿（周日周末 skipDays 无公告；listing 七分类最新日组 11-13 + 缓存穿透/pastweek + 跨学科 math.AP/cs.CL + API 前沿 11-12/区间 0 篇 + RSS 7 分类空源五重互证；11-13 组 601 篇复采复核 0 漏网）",
                "2026-11-16": "2026-11-16 · 无新稿（周一凌晨 02:30 早于周末积压公告时刻 08:00 北京时间；listing 七分类最新日组 11-13、无 11-14/11-15/11-16 组；缓存穿透/pastweek + 跨学科 math.AP/cs.CL + API 前沿 11-12 且三日区间各 0 篇 + RSS 7 分类空源五重互证；11-13 组 601 篇复采复核 0 漏网）",
                "backfill-2603-2609": "backfill · 2603–2609 旧稿补录",
                "2026-11-17": "2026-11-17 · 11-16 周一公告批次（周末 11-14/11-15 提交积压于周一 08:00 北京时间释放；非重磅无 S，listing 271 篇摘要级 KW 11 + 标题级补扫 22 → 剔 20 篇误命中 → XR 13 篇，Top10 实数 10 篇）",
                "backfill-1117": "backfill · 11-16 公告 RSS 混入旧稿 v2 再公告（3 篇）",
                "2026-11-18": "2026-11-18 · 11-17 周二公告批次（公告日≠拉取日；非重磅无 S——门③ 机械 heavy_day 但差值仅 0.027 属险过，按 skill §8.6.3 拒绝 S，4 篇 ≥4.20 记 A；listing 844 篇 100% 被 RSS 覆盖，KW 56 条命中 66 + 标题级补扫 36 → 剔 69 篇误命中 → XR 33 篇，Top10 实数 10 篇覆盖 6 赛道；全文 35×L0/FULL + 4×L1/PARTIAL）",
                "backfill-1118": "backfill · 11-17 公告 RSS 混入旧稿 v2/v3 再公告（6 篇，最高 MACRO 3.93 记 A）",
                "2026-11-19": "2026-11-19 · 11-18 周三公告批次（公告日≠拉取日；非重磅无 S，门③ 4.30 < 4.4230；listing 496 篇 100% 被 RSS 覆盖，KW 命中 37 + 标题级补扫 21 → 剔 37 篇误命中 → XR 21 篇，Top10 实数 10 篇覆盖 6 赛道；全文 25×L0/FULL）",
                "backfill-1119": "backfill · 11-18 公告 RSS 混入旧稿 v2/v3 再公告（4 篇，最高 SFMambaNet 3.85 记 A）",
                "2026-11-20": "2026-11-20 · 11-19 周四公告批次（公告日≠拉取日；非重磅无 S，门③ 4.33 < 4.4230；listing 502 篇 100% 被 RSS 覆盖，KW 52 + 标题级补扫 16 → 剔 43 → 22 篇，残差复核采纳 3 篇 → 主批 25 篇，Top10 实数 10 篇覆盖 7 赛道；全文 28 篇含 1 篇 PARTIAL）",
                "backfill-1120": "backfill · 11-19 公告 RSS 混入旧稿 v2 再公告（3 篇，最高 EvoGS 4.05 记 A）",
                "2026-11-21": "2026-11-21 · 11-20 周五公告批次（公告日≠拉取日；非重磅无 S——门③ 4.43 vs 4.4230 margin 仅 +0.007 属险过，按 skill §8.6.3 拒绝 S，6 篇 ≥4.20 记 A；listing 508 篇 100% 被 RSS 覆盖，KW 47 + 标题级补扫 30 → 剔 43 → 34 篇，残差复核采纳 3 篇 → 主批 37 篇，Top10 实数 10 篇覆盖 5 赛道（门② 重筛一次）；全文 39 篇全 L0/FULL）",
                "backfill-1121": "backfill · 11-20 公告 RSS 混入旧稿 v3/v2 再公告（2 篇：StableGrasp 4.08 记 A / HDR-GS 3.45 记 B）",
                "2026-11-22": "2026-11-22 · 无新稿（周日 skipDays 无公告；listing 7/7 分类最新公告日 11-20，缓存穿透/pastweek/跨学科复验一致；API 前沿 11-19、RSS 7 分类空源；11-20 公告组 508 篇复采，未入馆 471 篇摘要级 43 篇命中全在上批处置集合 → 0 漏网；门③ 现算 4.432）",
                "2026-11-23": "2026-11-23 · 无新稿（周一凌晨状态日：周末提交积压于周一 00:00 UTC = 08:00 北京时间公告，晚于本次 02:30 运行；listing 7/7 分类最新公告日 11-20、无 11-21/22/23 日组，API 前沿 11-19、三日区间各 0 篇，RSS 7 分类空源；11-20 公告组 508 篇复采，未入馆 471 篇摘要级 43 篇命中全在上批处置集合 → 0 漏网；门③ 现算 4.432，464 条入窗）",
                "2026-11-24": "2026-11-24 · 11-23 周一公告批次（公告日≠拉取日；非重磅无 S——门③ 4.27 vs 4.432 margin −0.162，3 篇 4.27 达 S 线按 skill §8.6.3 记 A；11-21/11-22 周末 skipDays 无公告段；listing 506 槽位 / 404 篇唯一且 100% 被 RSS 639 条覆盖（缺收 0）→ 免 id_list；KW + 标题级补扫 75 → 剔 42 → 33 篇，残差复核 371 判 8（2.2%）采纳 8 篇 → 主批 41 篇，Top10 实数 10 篇覆盖 7 赛道（未重筛）；全文 49 L0/FULL + 1 L1/PARTIAL）",
                "backfill-1124": "backfill · 11-23 公告 RSS 混入旧稿 v2 再公告（9 篇：WiTac 4.16 记 A / FIRE3D 3.93 / R3D 3.92 / GLUT 3.87 / PRISM-SLAM 3.78 / TailorGS 3.78 / MIR-Depth 3.73 / 本体感知膜 3.58 B / EgoPhys 3.58 B）",
                "2026-11-25": "2026-11-25 · 11-24 周二公告批次（公告日≠拉取日；11-21/11-22 周末 skipDays 并入本批；非重磅无 S——门③ 4.21 vs 4.432 margin −0.222，HoloSplat 4.21 达 S 线按 skill §8.6.3 记 A；listing 1,285 槽位 / 1,045 篇唯一且 100% 被 RSS 1,547 条覆盖（缺收 0）→ 免 id_list；KW 100 + 标题级补扫 46 → 剔 84 → 62 篇，残差复核 899 判 22（2.45%）采纳 6 篇 → 主批 68 篇，Top10 实数 10 篇覆盖 6 赛道（未重筛）；全文 66 L0/FULL + 2 L1/PARTIAL）",
                "backfill-1125": "backfill · 11-24 公告 RSS 混入旧稿 replace 再公告（6 篇：UniView 3.77 A / GraspHOI 3.70 A / 电触觉装置 3.48 B / 高斯视角索引 3.40 B / IBPA 3.30 B / VR 导管训练 3.23 B）",
                "2026-11-26": "2026-11-26 · 11-25 周三公告批次（公告日≠拉取日；单日公告组无周末积压；重磅日授 3 个 S——门③ 4.57 vs 4.432、margin +0.138、blockbuster=true：MoGe-4D 4.57 / A Mesh to Remember 4.40 / AirLeg 4.38；listing 761 槽位 / 624 篇唯一且 100% 被 RSS 921 条覆盖（缺收 0）→ 免 id_list；KW 61 + 标题级补扫 36 → 剔 53 → 44 篇，残差复核 527 判 8（1.52%）采纳 8 + 通读补 3 → 主批 55 篇，Top10 实数 10 篇覆盖 5 赛道（未重筛）；全文 63 篇全 L0/FULL，O-12 守卫已入库）",
                "backfill-1126": "backfill · 11-25 公告 RSS 混入旧稿 replace 再公告（8 篇：PLANING 3.85 A / Seek-and-View 3.85 A / EgoPathBench 3.77 A / BARISTA 3.72 A / SEER-VAR 3.70 A / QNN-GS 3.62 A / OP2GS 3.50 B / 注视+SoM 2.77 C）",
                "2026-11-27": "2026-11-27 · 11-26 周四公告批次（公告日≠拉取日；单日公告组；非重磅日无 S——门③ 4.35 vs 4.459、margin −0.109、blockbuster=false，ProManO 4.35 / AnyCam 4.35 / Who Is Ego 4.20 达 S 线按校准关记 A；listing 695 槽位 / 569 篇唯一且 100% 被 RSS 849 条覆盖（缺收 0）→ 免 id_list；KW 67 + 标题级补扫 25 → 剔 49（含 1 篇库内 cross 再公告 2611.30173）→ 43 篇，残差复核 525 判 30（5.71%）采纳 12 → 主批 55 篇，Top10 实数 10 篇覆盖 5 赛道（门② 回补一次）；全文 62 L0/FULL + 1 L1/PARTIAL）",
                "backfill-1127": "backfill · 11-26 公告 RSS 混入旧稿 replace 再公告（8 篇：G0.7 4.43 A / HPC 4.22 A / ArtMesh 4.15 A / torch-dgx 4.00 A / 3DSS 3.85 A / EgoCaptioner 3.72 A / LightFuse 3.62 A / GazeVLM 3.55 B）",
                "2026-11-28": "2026-11-28 · 无新稿（11-27 周五公告组未释放：listing 7/7 分类最新公告日仍 11-26、11-27/11-28 declared=None，缓存穿透/pastweek/跨学科复验一致；API 前沿 11-25 且 [20261126 TO 20261128] 0 篇；RSS 6 分类空源、cs.AI 398 条为陈旧 feed（全部 ⊂ 上批 849 条，cur_only=0）；11-26 公告组 695 槽位 / 569 唯一，未入馆 513 篇摘要覆盖 513/513、命中 47 篇全在 11-27 处置集合 → 0 漏网；门③ 现算 4.465、659 条入窗）",
                "2026-11-29": "2026-11-29 · 无新稿（11-27 周五公告组连续第 2 日未释放：listing 7/7 分类最新公告日仍 11-26、11-27/28/29 declared=None，缓存穿透 recent?cb=1129a / pastweek 7/7 / 跨学科 math.AP·cs.CL·physics.optics 复验一致；API export 200、前沿 11-25、[20261127 TO 20261129] 逐日 0 篇（第二主机 arxiv.org 超时一次）；RSS WROTE=0 OK_CATS=7/7 七分类全空源，无陈旧 feed 干扰；11-26 公告组 695 槽位 / 569 唯一，未入馆 513 篇与上日逐篇一致（双向差集 0）、摘要 513/513 覆盖、命中 47 篇全在 11-27 处置集合 → 0 漏网；门③ 现算 4.465、639 条入窗，与上日同值因出窗 20 条均未进 Top10）",
                "2026-11-30": "2026-11-30 · 无新稿（11-27 周五公告组连续第 3 日未释放：listing 7/7 分类最新公告日仍 11-26、11-27/28/29/30 declared=None，缓存穿透 recent?cb=1130a / pastweek 7/7 / 跨学科 math.AP·cs.CL·physics.optics 复验一致；API export 200、前沿 11-25、[20261127 TO 20261130] 逐日 0 篇；RSS WROTE=0 OK_CATS=7/7 七分类全空源；系统可用性加证 abs 抽检 3/3 200 含 Abstract、首页无维护公告 → 站点可读、缺的是公告批次；11-26 公告组 695 槽位 / 569 唯一，未入馆 513 篇与上两日逐篇一致（双向差集 0）、摘要 513/513 覆盖、命中 47 篇全在 11-27 处置集合 → 0 漏网；门③ 现算 4.465、633 条入窗，与上两日同值因剔除 6 条均未进 Top10）",
                "2026-12-01": "2026-12-01 · 11-30 周一公告批次（合并 11-27 周五积压组；公告日≠拉取日；重磅日授 3 个 S——门③ 4.57 vs 4.465、margin +0.105、blockbuster=true：LingBot-Map 2.0 4.57 / Rattan 4.35 / CamCanvas 4.30；listing 1,080 槽位 / 896 篇唯一且 100% 被 RSS 1,348 条覆盖（缺收 0）→ 免 id_list；KW 108 + 标题级补扫 33 → 剔 92 → 49 篇，残差复核 755 判 13（1.72%）采纳 13 → 主批 62 篇，Top10 实数 10 篇覆盖 6 赛道（未回补）；全文 67 篇全 L0/FULL 零降级；提交日 11-27×23 / 11-26×19 / 11-30×13 / 11-25×5）",
                "backfill-1201": "backfill · 11-30 公告 RSS 混入旧稿 replace 再公告（5 篇：NeoWorld-3 4.50 A / RORA 3.85 A / LiteGS 3.60 A / 沉浸式房间 2.96 C / GSComplete 2.80 C）",
                "2026-12-02": "2026-12-02 · 12-01 周二公告批次（12-02 组 02:30 未释放 → 单日组，不含积压；公告日≠拉取日；非重磅日无 S——门③ 4.08 vs 4.497、margin −0.417、blockbuster=false，4.08 亦低于 4.20 分数下限，双重不成立；listing 1,542 槽位 / 1,241 篇唯一且 100% 被 RSS 1,738 条覆盖（缺收 0；new 896 / replace 497 / cross 345）→ 免 id_list；KW 136 + 标题级补扫 59 = 195 → 剔 134 → 61 篇，残差复核 1,046 判 35（3.35%）采纳 18 → 主批 79 篇，Top10 实数 10 篇覆盖 6 赛道（未回补）；全文 78 L0/FULL + 1 L1/PARTIAL；11-30 合并组复核 834 篇未入馆、XR 92 篇全已处置 → 0 漏网）",
                "backfill-1202": "backfill · 12-01 公告 RSS 混入旧稿 replace 再公告（59 篇 XR 候选中筛 5 篇：Scene-and-Human 3.70 A / SplatScout 3.70 A / MV-Forcing 3.55 B / FujinSplat 3.50 B / MiXR 3.28 B）",
                "2026-12-03": "2026-12-03 · 12-02 周二公告批次（12-03 组 02:30 未释放 → 单日组，895 槽位 / 749 篇唯一，不含积压；公告日≠拉取日；非重磅日无 S——门③ 4.43 vs 4.497、margin −0.067、blockbuster=false，为近一个月最接近线的一次未达；listing 100% 被 RSS 1,148 条覆盖（缺收 0；new 555 / replace 399 / cross 194）→ 免 id_list；KW 90 + 标题级补扫 38 = 128 → 剔 72 → 56 篇，残差复核 621 判 19（3.06%）采纳 19 → 主批 75 篇，Top10 实数 10 篇覆盖 5 赛道（未回补）；全文 71 L0/FULL + 4 L1/PARTIAL；12-01 组复核 1,162 篇未入馆、XR 134 篇全已处置 → 0 漏网；残差复核捞回当日 Top1（WorldLifter 4.43）与 Top5（One 4RROW 4.27））",
                "backfill-1203": "backfill · 12-02 公告 RSS 混入旧稿 replace 再公告（399 篇中 XR 命中 47 篇，二筛取 6 篇：HoloMotion-1.5 4.30 A / 既视迭代 4.20 A / FAST-LIVO-RS 3.93 A / 几何高斯 3.65 A / G-Skin 3.57 B / 触觉潜空间 3.27 B）",
                "2026-12-04": "2026-12-04 · 12-03 周四公告批次（12-04 组 02:30 未释放 → 单日组，687 槽位 / 551 篇唯一，不含积压；公告日≠拉取日；非重磅无 S——门③ 4.30 vs 4.500、margin −0.200、blockbuster=false，4.30 PVGT 与 4.22 SimSure 达 4.20 线仍记 A；listing 7/7 declared=got + RSS 859 条 100% 覆盖（缺收 0）→ 免 id_list；KW 76 + 标题补扫 27 = 103 → 剔 57 → 46 + 残差采纳 10 = 56 篇（A42/B10/C4）；门② 5 赛道临界通过、未回补；全文 61 L0/FULL + 1 L1/PARTIAL；交互与输入、空间计算与UI 缺席）",
                "backfill-1204": "backfill · 12-03 公告 RSS 混入旧稿 replace 再公告（308 条 replace 中 XR 未入馆 6 篇：GARD-GS 4.00 A / GSWAM 4.00 A / TransmissiveGS 3.85 A / EgoExo-WM 3.85 A / Velox 3.70 A / 野外隐式表面 3.30 B）",
                "2026-12-05": "2026-12-05 · 12-04 周五公告批次（12-05 组 02:30 未释放 → 单日组，762 槽位 / 608 篇唯一，不含积压；公告日≠拉取日；非重磅无 S——门③ 4.50 vs 4.500、margin +0.000、heavy_day_raw=true 但 blockbuster=false，4.50 SLAM3R-V2 与 4.20 WorldPrism 达 4.20 线仍记 A†；listing 7/7 declared=got + RSS 865 条 100% 覆盖（缺收 0）→ 免 id_list；KW 68 + 标题补扫 29 = 97 → 剔 42 → 55 + 残差采纳 13 = 68 篇（A36/B27/C5）；门① 0.273、门② 6 赛道未回补；全文 72 FULL（L0 71 + L1 1）+ 2 PARTIAL；Top10 中 2 篇由残差复核捞回）",
                "backfill-1205": "backfill · 12-04 公告 RSS 混入旧稿 replace 再公告（257 条 replace 中 XR 未入馆 6 篇：Stipple 4.15 A / Mesh BDF 3.85 A / SplatFlux 3.85 A / Any3DAvatar 3.65 A / BAT-WAM 3.45 B / SpatialProbe 3.35 B；首发月 2026-04~11，RSS published 为 replacement 公告日）",
                "2026-12-06": "2026-12-06 · 无新稿（周日 skipDays 无 12-05/12-06 公告组；listing 7/7 最新公告日 12-04，缓存穿透/pastweek/跨学科复验一致；API 双主机 200、前沿 12-03、区间逐日 0 篇；RSS 7 分类空源；abs 抽检 3/3 200；12-04 组 762 槽位 / 608 唯一，未入馆 540 篇摘要 540/540 覆盖、命中 42 篇全在 12-05 处置集合 → 0 漏网；门③ 现算 4.507、904 条入窗）",
                "2026-12-07": "2026-12-07 · 无新稿（12-05/12-06 为周末 skipDays，12-07 组 02:30 尚未释放——公告时刻 08:00 北京时间；listing 7/7 最新公告日仍为 12-04，缓存穿透 cb=1207a + pastweek 7/7 + 跨学科三分类均 12-04；API 双主机 200、前沿 12-03、submittedDate 三日逐日 0 篇；RSS 7 分类空源；abs 抽检 3/3 200；12-04 组 762 槽位 / 608 唯一，未入馆 540 篇摘要 540/540 覆盖、命中 42 篇全在 12-05 处置集合 → 0 漏网；门③ 现算 4.493、892 条入窗）",
                "2026-12-08": "2026-12-08 · 12-07 周一公告批次（周末 12-05/12-06 为 skipDays 积压合并组，561 槽位 / 470 篇唯一；12-08 组 02:30 未释放——公告时刻 08:00 北京时间；公告日≠拉取日；非重磅无 S——门③ 4.39 vs 4.493、margin −0.103、blockbuster=false，4.39/4.32/4.30/4.27/4.22 五篇达 4.20 线记 A†；listing 7/7 declared=got，470 篇 100% 被 RSS 689 条（--no-filter：new 333 / cross 137 / replace 219）覆盖 → 免 id_list；KW 47 + 标题级补扫 26 = 73 → 剔 33 篇非 XR → 40，全文后剔 1（2612.06910 车辆轨迹误命中）→ 39 + 残差采纳 19 = 58 篇（A39/B16/C3，new 49 / cross 9）；残差复核 397 条判 19（4.8%）采纳 19，未触发 12% 升级线；门① 0.357、门② 6 赛道未回补；全文 57 × L0/FULL + 1 × L1/PARTIAL；Top10 中 5 篇（#3/#4/#7/#9/#10）由残差复核捞回；registry 1,758 / 笔记 1,342）",
                "2026-12-09": "2026-12-09 · 12-08 周二公告批次（近期最大单日组 1,494 槽位 / 1,223 篇唯一，cs.CV 540 补 40、cs.AI 551 补 51；12-09 组 02:30 未释放——公告时刻 08:00 北京时间；公告日≠拉取日；**重磅日授 2 个 S**——门③ 4.57 vs 4.493、margin +0.077、blockbuster=true（blockbuster 口径下第 3 次触发；4.57 仅追平库内窗口最高分）：LoopMap 4.57 S / 视差盲 4.30 S；listing 7/7 declared=got，1,223 篇 100% 被 RSS 1,825 条（--no-filter：new 867 / cross 356 / replace 602）覆盖（缺收 0）→ 免 id_list；KW 145 + 标题级补扫 59 = 204 → 剔 121 篇非 XR → 83，残差复核 1,019 条判 75（7.36%）采纳 20（13 篇落 A 档及以上，含当日第 1 名）→ 103 篇（S2/A48/B40/C13，new 79 / cross 24）；门① 0.364、门② 5 赛道纯值即达未回补；全文 99 × L0/FULL + 4 × L1/PARTIAL；12-07 组复核 470 权威 / 412 未入馆全部已处置 → 0 漏网无 backfill；registry 1,861 / 笔记 1,432 / daily 100）",
                "2026-12-10": "2026-12-10 · 12-09 周三公告批次（单日组 712 槽位 / 597 篇唯一，cs.CV 221 补 261、cs.AI 315 补 366；12-10 组 02:30 未释放——公告时刻 08:00 北京时间；公告日≠拉取日；**重磅日授 2 个 S**——门③ 4.65 vs 4.507、margin +0.143、blockbuster=true：One-VIO 4.65 S / Atlas 4.20 S（Atlas 恰在 S 线上，NOV 若判 4 则记 A；One-VIO 若 PER 记 4 则 today_max 4.55、margin +0.043<0.05 → 退为非重磅日、S 撤回 → 本批只可称单篇能力级突破，不可称整体突破）；listing 7/7 declared=got，597 篇 100% 被 RSS 873 条（--no-filter：new 403 / cross 194 / replace 276）覆盖（缺收 0）→ 免 id_list；**本批新增 COOCC 共现召回通道**（12 宽词 × 20 锚点词）：KW 55 + 标题级补扫 31 + COOCC 30 = 116 → 剔 69 篇非 XR → 主池 47，残差复核 481 条判 20（4.16%，近四批最低）采纳 20 → 67 篇（S2/A35/B24/C6，new 60 / cross 7）；COOCC 精确率 7/30=23.3%（低于 KW 56.4%），但补上连续三批的世界模型盲区（采纳 7 篇全为该族，3.27–3.85，无一进 Top10）；门① 0.312、门② 6 赛道纯值即达未回补；全文 64 × L0/FULL + 3 × L1/PARTIAL（2612.12671 / 2612.12910 / 2612.13255：arXiv HTML 404 + ar5iv 仅摘要页）；12-08 组复核 1,223 权威 / 1,120 未入馆全部已处置 → 0 漏网无 backfill；registry 1,928 / 笔记 1,493 / daily 101）",
                "2026-12-11": "2026-12-11 · 12-10 周四公告批次（单日组 667 槽位 / 542 篇唯一，cs.CV 243 / cs.AI 255；12-11 组 02:30 未释放——公告时刻 08:00 北京时间；公告日≠拉取日；**重磅日授 5 个 S**——门③ 4.58 vs 4.529、margin +0.051、blockbuster=true，但仅高出阈值 0.001 属临界通过：SpatialRT 的 PER 若改记 4 则 today_max 4.43、margin −0.099、S 全撤（NOV 记 3 则 4.38 / −0.149），只能称单批强批次、单篇能力级突破，不得称整体突破，且 4.58 仍低于窗口最高 4.65：SpatialRT 4.58 / SCALE 4.50 / Atosek 4.42 / BEEP 4.22 / Aion 4.20；listing 7/7 declared=got，542 篇 100% 被 RSS 828 条（--no-filter：new 373 / cross 169 / replace 286）覆盖（缺收 0）→ 免 id_list；KW 62 + 标题级补扫 31 + COOCC 9 = 102 → 剔 57 篇非 XR → 主池 48（含负向共现误挡捞回 3 篇）→ + 残差采纳 12 = 60 篇（S5/A37/B15/C3，new 54 / cross 6）；**COOCC 本批加负向共现 NEG_LLM**（broad 词须同时命中视觉-3D 锚点且不含 LLM/RL 语境词）：挡下 13 条、误挡 3 条、保留率 23.3%→33.3%；残差复核 440 条判 12（2.73%，近五批最低）采纳 12，未触发 12% 升级线；门① 0.333、门② 6 赛道纯值即达未回补；全文 59 × L0/FULL + 1 × L1/PARTIAL（2612.15059：arXiv HTML 404 + ar5iv 仅摘要页）；12-09 组复核 530 篇未入馆全部落在 12-10 批处置集合 → unhandled=0、0 漏网无 backfill；旧稿 34 篇单列 backfill 候选未混入；registry 1,988 / 笔记 1,550 / daily 102）",
                "2026-12-12": "2026-12-12 · 12-11 周五公告批次（单日组 601 槽位 / 485 篇唯一；**12-12 为周六 skipDays，arXiv 无新公告组**——各分类 declared=None / got=0，本批只含 12-11 组，公告日≠拉取日；**非重磅日、0 篇 S**——门③ today_max 4.42 < 库内近 30 天 Top10 均分 4.537（窗口 [2026-11-12, 2026-12-12)、1,100 条入窗、剔除本批）margin −0.117、heavy_day_raw=false、blockbuster=false；4 篇达 4.20 线按 grade_caliber 记 A 并留痕 grade_note：MirR3R 4.42（镜面三点化）/ MAGE 4.35（偶然标尺度量）/ DONK 4.27（多玩家世界状态）/ FORM-HOI 4.22（4D HOI 数据集）；敏感性：MirR3R EXP 5→4 → 4.27、MAGE PER 5→4 → 4.20，margin 仍为负 → 结论稳健；listing 7/7 declared=got，485 篇 100% 被 RSS 741 条（--no-filter：new 351 / cross 134 / replace 256）覆盖（缺收 0）→ 免 id_list；KW 45 + 标题级扩展 27 + COOCC 12 = 84 → 手工判读 keep 36 / drop 48（泛 CV 21 / 机器人操作 18 / 遥感医疗 5 / 其他 4 / 未归组 0）→ + 残差采纳 16 = 52 篇（S0/A33/B15/C4，new 47 / cross 5）；**NEG_LLM 已移出 agentic / reasoning** → 本批 COOCC 无误挡（上批 3 例误挡）；残差复核 401 条判 16（4.0%，连续第 5 批低位）采纳 16，未触发 12% 升级线；门① 0.294（2612.16687 vs 库内 2612.12538）、门② 6 个 L1（空间感知 3 / 生成与世界模型 2 / 化身 2 / 评测 1 / 器件 1 / 三维表征 1）纯值即达未回补；全文 48 × L0/FULL + 4 × L1/PARTIAL（2612.15574 / 2612.16144 / 2612.16687 / 2612.17345：ar5iv 仅摘要页，7.7% 高于上批 1.7%）；12-10 组复采 7/7 declared=got（cs.AI 补 15）→ 0 漏网无 backfill；旧稿 22 篇单列 backfill 候选未混入；registry 2,040 / 笔记 1,598 / daily 103）",
                "2026-12-13": "2026-12-13 · 无新稿（周日状态日）：12-12 周六 / 12-13 周日均为 arXiv `skipDays` 周末节律，且周日公告组按 00:00 UTC = 08:00 北京时间释放、晚于本次 02:30 运行约 5.5 小时；listing 7/7 最新公告日仍为 2026-12-11（601 槽位：CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7，逐分类 declared=got），NEW_DAYS 12-12 / 12-13 均 declared=None / got=0；缓存穿透 recent?cb=1213a + pastweek 7/7 + 跨学科 math.AP / cs.CL / physics.optics 均 12-11；API 双主机 200、published 前沿 2026-12-10、submittedDate 12-12 与 12-13（cs.CV、cs.AI）total 全 0；RSS OK_CATS=7/7、WROTE=13 —— 6 分类 0 条目，cs.AI 403 条与上批 741 条比对 cur_only=0 判陈旧 feed（pubDate 全为 Sat, 12 Dec 2026 00:00:00 -0500）；abs 抽检 2612.16144 返回 200 含 Abstract；12-11 组复采 601 槽位 / 485 唯一，未入馆 433 = 485 − 52，全部落在 12-12 处置集合（newday_1212 / xr_pool_1212 / nonxr_1212 / old_replace_1212），摘要覆盖 433/433 = 1.0000、摘要级 KW 命中 35 篇全部已处置 → 0 漏网免 backfill；门① / 门② 不适用（0 候选；上批 symmetric 0.385 / legacy 0.294、watch 0 对、6 个 L1）；门③ 现算 4.537（窗口 [2026-11-13, 2026-12-13)、1,133 条入窗、无本批追加批），today_max/margin=null → 不授 S（与上批同值属巧合：出窗 11-12 与入窗 12-12 批 52 条均未改变 Top10 集合）；registry 维持 2,040 / 笔记 1,598 / daily 104）。",
                "2026-12-14": "2026-12-14 · 无新稿（周一状态日 · 连续第 2 个）：12-12 周六 / 12-13 周日为 arXiv `skipDays` 周末节律，12-14 周一公告组按 00:00 UTC = 08:00 北京时间释放、晚于本次 02:30 运行约 5.5 小时（时刻未到，非工作日跳空也非上游停摆）；listing 7/7 最新公告日仍为 2026-12-11（601 槽位：CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7，逐分类 declared=got），NEW_DAYS 12-12 / 12-13 / 12-14 均 declared=None / got=0；缓存穿透 recent?cb=1214a + pastweek 7/7 + 跨学科 math.AP / cs.CL / physics.optics 均 12-11；API 双主机 200、published 前沿 2026-12-10、submittedDate 12-12 / 12-13 / 12-14（cs.CV、cs.AI 六查询）total 全 0；RSS fetch_rss.py WROTE=0、OK_CATS=7/7 —— 七分类全空源（lastBuildDate Sun, 13 Dec 05:00 UTC），本次无陈旧 feed 陷阱（cs.AI 亦 0 条目，与 12-13 的 403 条陈旧情形不同）；abs 抽检 2612.16144 返回 200 含 Abstract；12-11 组复采 601 槽位 / 485 唯一，未入馆 433 = 485 − 52，全部落在 12-12 处置集合（newday_1212 / xr_pool_1212 / nonxr_1212 / old_replace_1212），摘要覆盖 433/433 = 1.0000、摘要级 KW 命中 35 篇全部已处置 → 0 漏网免 backfill；门① / 门② 不适用（0 候选；上批 symmetric 0.294 / legacy 0.294、watch 0 对、6 个 L1）；门③ 现算 4.537（窗口 [2026-11-14, 2026-12-14)、1,133 条入窗、无本批追加批），today_max/margin=null → 不授 S（与上批同值属巧合：出窗日 11-13 与入窗日 12-13 在 registry 中各 0 条，Top10 集合未变）；registry 维持 2,040 / 笔记 1,598 / daily 105）。",
                "2026-12-15": "2026-12-15 · 12-14 周一合并公告批次（593 槽位 / 490 唯一；入馆 39 篇 S0/A23/B11/C5，非重磅日 0 S，3 篇达 4.20 记 A）：周末 12-12/12-13 skipDays 积压 + 周一提交合并释放（公告日 2026-12-14 ≠ 拉取日 2026-12-15 02:30），12-15 组 02:30 未释放；listing 7/7 declared=got（CV 167 / GR 5 / HC 41 / MM 4 / RO 90 / AI 268 / IV 18）；12-11 组复采 601 槽位 / 485 唯一、未入馆 433 篇全部落入上批处置集合 → 0 漏网免 backfill；RSS --no-filter 712 条（new 338 / replace 222 / cross 152，published 全 2026-12-14），listing 覆盖 1.0000；KW 43 + 标题扩展 19 + COOCC 11 = 73 → 人工判读 keep 39 / drop 43；残差扫描 417 条 / 疑似 9（2.2%）/ 采纳 9；主池 30 + 残差 9 = 39 篇；全文 39 × L0/FULL（无 PARTIAL）；门① symmetric 0.500（2612.17828 vs arXiv:2611.15435；watch 2 对非同质、legacy 0.429）PASS；门② 7 个 L1 PASS 未回补；门③ 4.37 vs 4.530（[2026-11-15, 2026-12-15)、1,105 条入窗、剔除本批）margin −0.160、blockbuster=false → 非重磅日 0 S；Top10：PolySplat 4.37(A†) / WorldMemory 4.35(A†) / EPO 4.22(A†) / AnnoAnything3D 4.15 / RISC-3D 4.07 / 实时说话头 3.93 / VantagePoint 3.92 / VGTT 3.92 / Q3DPress 3.92 / FCP 3.85；registry 2,079 / 笔记 1,632 / daily 106 / MOC 当期 53。",
                "2026-12-16": "2026-12-16 · 12-15 周二公告批次（1,168 槽位 / 1,001 篇唯一；入馆 81 篇 S0/A51/B16/C14，非重磅日 0 S，7 篇达 4.20 记 A†；另 backfill-1216 9 篇单列）：12-16 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）；listing 7/7 declared=got（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21）；12-14 组复采 593 槽位 / 490 唯一、未入馆 451 篇全部落入上批处置集合 → 0 漏网；RSS --no-filter 1,522 条（replace 521），listing 覆盖 1.0000；KW 93 + 标题扩展 42 + COOCC 29 = 164 → 人工判读 keep 58 / drop 106；残差扫描 837 条 / 疑似 23（2.75%）/ 采纳 23；主批 58 + 残差 23 = 81 篇；全文 67 + 23 = 90 × L0/FULL（无 PARTIAL）；门① symmetric 0.545（2612.20864 vs arXiv:2612.07365；watch 2 对非同质、legacy 0.462）PASS；门② 纯值 Top10 仅 4 个 L1 未达 → cap 回补一次（去 2612.19983 4.15、补 2612.20218 4.07）→ 5 个 L1 PASS；门③ 4.57 vs 4.530（[2026-11-16, 2026-12-16)、1,144 条入窗、剔除本批两批）margin +0.040、heavy_day_raw=true、blockbuster=false → 非重磅日 0 S；Top10：360°-JEPA 4.57(A†) / RelScan 4.50(A†) / Dust 4.35(A†) / SKEL-X 4.30(A†) / VIREO 4.23(A†) / GenMap 4.23(A†) / VoxWeave 4.20(A†) / PhysVIO 4.15 / Finite-Patch CVO 4.15 / EgoShift 4.07；registry 2,169 / 笔记 1,708 / daily 108 / MOC 当期 54。",
                "backfill-1216": "backfill · 12-15 公告 RSS 混入旧稿 replace 再公告（521 条 replace 中 XR 未入馆 50 篇，筛 9 篇：PPReg 4.00 A / DA360 4.00 A / ScaRF-SLAM 4.00 A / MVHOI 3.85 A / HyperGS 3.85 A / GaussianSelector 3.85 A / UniWorld 3.85 A / Space Track 3.85 A / Forwardrobe 3.40 B；首发月 2024-10~2026-10，RSS published 为 replacement 公告日）",
                "2026-12-17": "2026-12-17 · 12-16 周三公告批次（710 槽位 / 588 篇唯一；入馆 50 篇 S2/A33/B9/C6，重磅日授 S 2 篇 CROSS 2 4.65 / JODY 4.27；另 backfill-1217 5 篇单列）：12-17 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）；listing 7/7 declared=got（CV 234 / GR 10 / HC 35 / MM 11 / RO 110 / AI 298 / IV 12）；12-15 组复采 1,168 槽位 / 1,001 唯一、未入馆 920 篇全部落入上批处置集合 → 0 漏网；RSS --no-filter 859 条（new 412 / replace 271 / cross 176），listing 覆盖 1.0000；KW 59 + 标题扩展 27 + COOCC 13 = 99 → 人工判读（含残差 15）keep 50 / drop 64；残差扫描 488 条 / 疑似 15（3.07%）/ 采纳 15；主批 35 + 残差 15 = 50 篇；全文 55 × L0/FULL（无 PARTIAL）；门① symmetric 0.545（2612.23577 vs arXiv:2611.35287；watch 4 对非同质、legacy 0.571）PASS；门② 纯值即达 4 个 L1（未回补）PASS；门③ 4.65 vs 4.551（[2026-11-17, 2026-12-17)、1,234 条入窗、剔本批两批）margin +0.099、heavy_day_raw=true、blockbuster=true、s_awarded=true → 重磅日授 S 2 篇（敏感性：CROSS 2 任一 0.15 维度降 1 即 4.50 < 4.551、0 S）；Top10：CROSS 2 4.65(S) / JODY 4.27(S) / CSVR 4.18 / UniBody 4.15 / PokeBot 4.15 / CHASER 4.12 / ScatterFoam 4.12 / HMR-GPT 4.07 / Design2Real 4.00 / PNFSurf 3.99；registry 2,224 / 笔记 1,757 / daily 110 / MOC 当期 55。",
                "backfill-1217": "backfill · 12-16 公告 RSS 混入旧稿 replace 再公告（271 条 replace 中 XR 未入馆 22 篇，筛 5 篇：RLGS 3.95 A / 操作员该看到什么·XR 遥操作可视化模态 3.80 A / FROMAT 3.62 A / LOCI 3.62 A / 单目度量深度日常失效 3.62 A；首发月 2025-08~2026-11，RSS published 为 replacement 公告日）",
                "2026-12-18": "2026-12-18 · 12-17 周四公告批次（614 槽位 / 501 篇唯一；入馆 60 篇 S8/A41/B9/C2，主批 54 篇 S8/A38/B6/C2 + backfill-1218 6 篇单列；重磅日授 S 8 篇 Narcissus 4.70 / PMM 4.42 / CAB 4.42 / Coop3rSLAM 4.35 / ARMA 4.34 / OpenVGL 4.34 / cuVSLAM 4.30 / PanoWorld 2.0 4.22）：12-18 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）；listing 7/7 declared=got（CV 204 / GR 19 / HC 32 / MM 11 / RO 100 / AI 227 / IV 21）；12-16 组复采核验 0 漏网（537 篇全落上批处置集合）；RSS --no-filter 753 条（new 328 / replace 252 / cross 173），listing 覆盖 1.0000；KW 58 + 标题扩展 28 + COOCC 14 = 100 → keep 38 / drop 62；残差复核 401 条 / 疑似 16（4.0%）/ 采纳 16；主批 38 + 残差 16 = 54 篇；旧稿 replace 27 篇筛 6 → backfill-1218；全文 60 = L0/FULL 57 + PARTIAL 3；评分校准 26 篇（子代理 5 分率 24.5%）；门① symmetric 0.417（2612.25832 vs arXiv:2611.40451；watch 1 对、legacy 0.385）PASS；门② 纯值即达 4 个 L1（未回补）PASS；门③ 4.70 vs 4.566（[2026-11-18, 2026-12-18)、1,273 条入窗、剔本批两批）margin +0.134、heavy_day_raw=true、blockbuster=true、s_awarded=true → 重磅日授 S 8 篇（敏感性：Narcissus 任一 0.20 维度 5→4 即 4.50、任一 0.15 维度 5→4 即 4.55，均 < 4.566 → 0 S）；Top10：Narcissus 4.70(S) / PMM 4.42(S) / CAB 4.42(S) / Coop3rSLAM 4.35(S) / ARMA 4.34(S) / OpenVGL 4.34(S) / cuVSLAM 4.30(S) / PanoWorld 2.0 4.22(S) / StreamReason 4.19 / WorldMax 4.12；registry 2,284 / 笔记 1,815 / daily 112 / MOC 当期 56。",
                "backfill-1218": "backfill · 12-17 公告 RSS 混入旧稿 replace 再公告（252 条 replace 中 XR 未入馆 27 篇，筛 6 篇：DB-VIO 4.30 A / HOLODECK 2.0 3.77 A / MURMR 3.70 A / FlexGuard 3.47 B / 光场遮挡去除 3.32 B / 间歇 GNSS LI-SLAM 3.09 B；首发月 2025-07~2026-07，RSS published 为 replacement 公告日）",
                "2026-12-19": "2026-12-19 · 12-18 周五公告批次（727 槽位 / 604 篇唯一；入馆 56 篇 A37/B12/C7、0 S，主批 53 篇 A35/B12/C6 + backfill-1219 3 篇 A2/C1 单列；非重磅日：门③ 4.40 < 4.586、margin −0.186 → 0 篇 S，4 篇达 S 线记 A 带 grade_note：LeShell 4.40 / The Bend Is in the Data 4.35 / MetHoR 4.35 / mmSpaceRig 4.23）：12-19 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）；listing 7/7 declared=got（CV 222 / GR 14 / HC 33 / MM 10 / RO 107 / AI 326 / IV 15）；12-17 组复采核验 0 漏网（447 篇全落上批处置集合）；RSS --no-filter 868 条（new 392 / replace 264 / cross 212），listing 覆盖 1.0000；KW 51 + 标题扩展 21 + COOCC 22 = 94 → keep 41 / drop 53；残差复核 510 条 / 疑似 12（2.35%）/ 采纳 12；主批 41 + 残差 12 = 53 篇；旧稿 replace 22 篇筛 3 → backfill-1219；全文 56 = L0/FULL 54 + PARTIAL 2；子代理 5 分率 10.2%、1 篇 OVERRIDE；门① symmetric 0.545（2612.28413 vs arXiv:2610.29936；watch 2 对、legacy 0.462）PASS；门② 纯值即达 4 个 L1（未回补）PASS；门③ 4.40 vs 4.586（[2026-11-19, 2026-12-19)、1,294 条入窗、剔本批两批）margin −0.186、heavy_day_raw=false、blockbuster=false、s_awarded=false → 非重磅日 0 篇 S；Top10：LeShell 4.40 / The Bend Is in the Data 4.35 / MetHoR 4.35 / mmSpaceRig 4.23 / 几何基础模型隐私保护Token适配 4.18 / GeoSVS 4.15 / DARC 4.15 / RigiTree 4.12 / SpatialXAI 4.12 / AMoMo 4.12；registry 2,340 / 笔记 1,864 / daily 114 / MOC 当期 57。",
                "backfill-1219": "backfill · 12-18 公告 RSS 混入旧稿 replace 再公告（264 条 replace 中 XR 未入馆 22 篇，筛 3 篇：Gaussian-JEPA 4.35 A / Domain3D-CIL 4.08 A / 体积视频综述 2.47 C；首发月 2023-09~2026-09，RSS published 为 replacement 公告日）",
                "2026-12-20": "2026-12-20 · 无新稿（周日状态日）：12-19 周六 / 12-20 周日为 arXiv `skipDays` 周末节律（RSS 频道内嵌 skipDays Sat/Sun），不产生新公告日组；listing 7/7 最新公告日仍为 2026-12-18（727 槽位：CV 222 / GR 14 / HC 33 / MM 10 / RO 107 / AI 326 / IV 15，逐分类 declared=got），NEW_DAYS 12-19 / 12-20 均 declared=None / got=0；缓存穿透 recent?cb=1220a + pastweek 7/7 + 跨学科 math.AP / cs.CL / physics.optics 均 12-18；API 双主机 200、published 前沿 2026-12-17、submittedDate 12-19 / 12-20（cs.CV、cs.AI 共 4 查询）total 全 0；RSS fetch_rss.py WROTE=0、OK_CATS=7/7 —— 七分类全空源（cs.CV items=0，lastBuildDate Sat, 19 Dec 2026 05:00:00 UTC），无陈旧 feed；abs 抽检 2612.27309 返回 200 含 Abstract；12-18 组复采 727 槽位 / 604 唯一，未入馆 551 = 604 − 53，全部落在 12-19 处置集合（xr_pool_1219 / nonxr_1219 / old_replace_1219），摘要覆盖 551/551 = 1.0000、摘要级 KW 命中 51 篇全部已处置 → 0 漏网免 backfill；门① / 门② 不适用（0 候选；上批 symmetric 0.545 / legacy 0.462、watch 2 对、4 个 L1）；门③ 现算 4.586（窗口 [2026-11-20, 2026-12-20)、1,325 条入窗、无本批追加批），today_max/margin=null → 不授 S（与上批同值：Top10 集合未变）；registry 维持 2,340 / 笔记 1,864 / daily 115）。",
                "2026-12-21": "2026-12-21 · 无新稿（周一凌晨状态日）：12-19 周六 / 12-20 周日为 arXiv `skipDays` 周末节律，12-21（周一）公告组于 00:00 UTC = 08:00 北京时间释放、晚于本次 02:30 运行（时刻未到）；listing 7/7 最新公告日仍为 2026-12-18（727 槽位：CV 222 / GR 14 / HC 33 / MM 10 / RO 107 / AI 326 / IV 15，逐分类 declared=got），NEW_DAYS 12-19 / 12-20 / 12-21 均 declared=None / got=0；缓存穿透 recent?cb=1221a + pastweek 7/7 + 跨学科 math.AP / cs.CL / physics.optics 均 12-18；API 双主机 200、published 前沿 2026-12-17、submittedDate 12-19 / 12-20 / 12-21（cs.CV、cs.AI 共 6 查询）total 全 0；RSS fetch_rss.py WROTE=0、OK_CATS=7/7 —— 七分类全空源（cs.CV lastBuildDate Sun, 20 Dec 2026 05:00:00 +0000，skipDays 含 Sat/Sun），无陈旧 feed；abs 抽检 2612.27309 返回 200 含 Abstract；12-18 组复采 727 槽位 / 604 唯一，未入馆 551 = 604 - 53，全部落在 12-19 处置集合（xr_pool_1219 / nonxr_1219 / old_replace_1219），摘要覆盖 551/551 = 1.0000、摘要级 KW 命中 51 篇全部已处置 → 0 漏网免 backfill；门① / 门② 不适用（0 候选；上批 symmetric 0.545 / legacy 0.462、watch 2 对、4 个 L1）；门③ 现算 4.586（窗口 [2026-11-21, 2026-12-21)、1,297 条入窗、无本批追加批），today_max/margin=null → 不授 S（与上批同值：Top10 集合未变，11-20 批 28 条出窗）；registry 维持 2,340 / 笔记 1,864 / daily 116）。",
                "2026-12-22": "2026-12-22 · 12-21 周一公告批次（609 槽位 / 504 篇唯一；入馆 56 篇 A38/B16/C2、0 S，主批 49 篇 A33/B14/C2 + backfill-1222 7 篇 A5/B2 单列；非重磅日：门③ 4.35 < 4.586、margin −0.236 → 0 篇 S，5 篇达 S 线记 A 带 grade_note：Memento 4.35 / WorldMirror 3 4.35 / JEPath 4.30 / BOP-Active 4.30 / InstantGS 4.20）：12-19 周六 / 12-20 周日 skipDays 无公告组；listing 7/7 declared=got（CV 200 / GR 8 / HC 22 / MM 8 / RO 93 / AI 268 / IV 10）；12-18 组复采核验 0 漏网（551 篇全落上批处置集合）；RSS --no-filter 749 条（new 329 / replace 245 / cross 175），listing 覆盖 1.0000；KW 51 + 标题扩展 28 + COOCC 15 = 94 → keep 35 / drop 59；残差复核 410 条 / 疑似 14（3.4%）/ 采纳 14；主批 35 + 残差 14 = 49 篇；旧稿 replace 25 篇筛 7 → backfill-1222；全文 56 = L0/FULL 56 + PARTIAL 0；子代理五维 5 分率 7.1%、0 篇 OVERRIDE；门① symmetric 0.545（2612.30758 vs arXiv:2611.26493；watch 2 对、legacy 0.462）PASS；门② 纯值即达 4 个 L1（未回补）PASS；门③ 4.35 vs 4.586（[2026-11-22, 2026-12-22)、1,258 条入窗、剔本批两批）margin −0.236、heavy_day_raw=false、blockbuster=false、s_awarded=false → 非重磅日 0 篇 S；Top10：Memento 4.35 / WorldMirror 3 4.35 / JEPath 4.30 / BOP-Active 4.30 / InstantGS 4.20 / FLiTo 4.15 / C4RT 4.05 / Flash4DGS 4.00 / LR-Bench 与 SLP 4.00 / StyleRecall 4.00；registry 2,396 / 笔记 1,918 / daily 118 / MOC 当期 58。",
                "backfill-1222": "backfill · 12-21 公告 RSS 混入旧稿 replace 再公告（245 条 replace 中 XR 未入馆 25 篇，筛 7 篇：SplatShot 4.07 A / FLUX3D 4.00 A / RenderMem 3.85 A / Motion-MLLM 3.70 A / SAIL 3.62 A / ReVar3R 3.50 B / PVSNet 3.28 B；首发月 2024-12~2026-10，RSS published 为 replacement 公告日）",
                "2026-12-23": "2026-12-23 · 12-22 周二公告批次（1,358 槽位 / 1,120 篇唯一；cs.AI 561 条含 skip=500 补页；入馆 103 篇 A53/B38/C12、0 S，主批 95 篇 A46/B37/C12 + backfill-1223 8 篇 A7/B1 单列；非重磅日：门③ 4.35 < 4.586、margin −0.236 → 0 篇 S，5 篇达 S 线记 A 带 grade_note：DMap 4.35 / GaugeLift 4.35 / Experience Prompting 4.25 / BullsEye 4.23 / Atlas 4.20）：12-23 组 02:30 尚未释放（declared=None）；listing 7/7 declared=got（CV 477 / GR 16 / HC 76 / MM 5 / RO 196 / AI 561 / IV 27）；12-21 组复采核验 0 漏网（455 篇全落上批处置集合）；RSS --no-filter 1,706 条（new 814 / replace 586 / cross 306），listing 覆盖 1.0000；KW 109 + 标题扩展 54 + COOCC 25 = 188 → keep 95 / drop 119；残差复核 932 条 / 疑似 26（2.79%）/ 采纳 26；主批 69 + 残差 26 = 95；旧稿 replace 62 篇筛 8 → backfill-1223；全文 103 = L0/FULL 101 + L1/PARTIAL 2；五组子代理五维 5 分率 7.6%、1 篇 OVERRIDE（Martel 4.03→3.63）；门① symmetric 0.571（2612.32778 vs arXiv:2611.31023；watch 9 对、legacy 0.444）PASS；门② 纯值即达 5 个 L1（未回补）PASS；门③ 4.35 vs 4.586（[2026-11-23, 2026-12-23)、1,314 条入窗、剔本批两批）margin −0.236、heavy_day_raw=false、blockbuster=false、s_awarded=false → 非重磅日 0 篇 S；Top10：DMap 4.35 / GaugeLift 4.35 / Experience Prompting 4.25 / BullsEye 4.23 / Atlas 4.20 / ORDO-GS 4.15 / BVHMesh 4.15 / GazeField 4.08 / EgoChem 4.00 / Caladan 4.00；registry 2,499 / 笔记 2,009 / daily 120 / MOC 当期 59。",
                "backfill-1223": "backfill · 12-22 公告 RSS 混入旧稿 replace 再公告（586 条 replace 中 XR 未入馆 62 篇，筛 8 篇：VolSplat 4.20 A / OmniHOI 4.15 A / WRBench 3.92 A / FunRec 3.85 A / DynamicHOI 3.85 A / AHA! 3.70 A / 单目多视图 HMR 3.65 A / 光场基元 3.57 B；首发月 2025-09~2026-10，RSS published 为 replacement 公告日）",
                "2026-12-24": "2026-12-24 · 12-23 周三公告批次（661 槽位 / 548 篇唯一；入馆 54 篇 A29/B21/C4、0 S，另 backfill-1224 8 篇 A7/B1 单列；非重磅日：门③ 4.20 < 4.586、margin −0.386 → 0 篇 S，1 篇达 S 线记 A 带 grade_note：LookAhead 4.20）：12-24 组 02:30 尚未释放（declared=None）；listing 7/7 declared=got（CV 203 / GR 9 / HC 40 / MM 3 / RO 109 / AI 288 / IV 9）；12-22 组复采核验 0 漏网（1,120 唯一中未入馆 1,025 篇全落上批处置集合）；RSS --no-filter 909 条（new 365 / replace 361 / cross 183），listing 覆盖 1.0000；KW 55 + 标题扩展 28 + COOCC 22 = 105 → keep 47 / drop 58（drop：机器人操作等 29 / 遥感自驾等 9 / 泛CV等 8 / LLM等 8 / 医学等 4）；残差复核 443 条 / 疑似 7（1.58%）/ 采纳 7；主批 47 + 残差 7 = 54 篇（召回 KW 27 / 标题扩展 12 / COOCC 8 / 残差 7；new 45 / cross 9）；旧稿 replace 361 条中 XR 未入馆 40 篇筛 8 → backfill-1224；全文 62 = L0/FULL 61 + L1/PARTIAL 1（2612.37032 Touch-AoE）；四组子代理五维 5 分率 8.7%（27/310）、0 篇 OVERRIDE；门① symmetric 0.500（2612.35608 vs arXiv:2612.11062；watch 4 对、legacy 0.375）PASS；门② 纯值即达 5 个 L1（未回补）PASS；门③ 4.20 vs 4.586（[2026-11-24, 2026-12-24)、1,417 条入窗、剔本批两批）margin −0.386、heavy_day_raw=false、blockbuster=false、s_awarded=false → 非重磅日 0 篇 S；Top10：LookAhead 4.20 / Joi 1 4.16 / FoRE 4.15 / 记忆证据复用 4.15 / Pygmalion 4.05 / VoxWM 4.05 / MORSE 4.01 / W4Mem 4.00 / Swivel 3.92 / StatefulSplats 3.86；registry 2,561 / 笔记 2,067 / daily 122 / MOC 当期 60。",
                "backfill-1224": "backfill · 12-23 公告 RSS 混入旧稿 replace 再公告（361 条 replace 中 XR 未入馆 40 篇，筛 8 篇：TVRBench 4.40 A / VGGT-X 4.35 A / DVSM 4.15 A / ProGS 4.07 A / TETO 4.00 A / EgoFun3D 3.75 A / 铰接动作编程 3.65 A / OptimusMesh 3.35 B；首发月 2025-09~2026-12，RSS published 为 replacement 公告日）",
                "2026-12-25": "2026-12-25 · 12-24 周四公告批次（561 槽位 / 491 篇唯一；入馆 50 篇 A22/B25/C3、0 S，另 backfill-1225 9 篇 A4/B4/C1 单列；非重磅日：门③ 4.47 < 4.586、margin −0.116 → 0 篇 S，1 篇达 S 线记 A 带 grade_note：Memor 4.47）：12-25 组 02:30 尚未释放（declared=None）；listing 7/7 declared=got（CV 167 / GR 11 / HC 28 / MM 3 / RO 96 / AI 251 / IV 5）；12-23 组复采核验 0 漏网（548 唯一中未入馆 494 篇全落上批处置集合）；RSS --no-filter 840 条（new 326 / replace 349 / cross 165），listing 覆盖 1.0000；KW 51 + 标题扩展 27 + COOCC 14 = 92 → keep 50 / drop 54（drop：机器人操作等 25 / LLM等 13 / 泛CV等 8 / 遥感自驾等 6 / 医学等 2）；残差复核 399 条 / 疑似 12（3.01%）/ 采纳 12；主批 38 + 残差 12 = 50 篇（召回 KW 25 / 标题扩展 8 / COOCC 5 / 残差 12；new 42 / cross 8）；旧稿 replace 349 条中 XR 未入馆 39 篇筛 9 → backfill-1225；全文 59 = L0/FULL 55 + L1/PARTIAL 4（2612.38455 / 2612.38778 / 2612.39026 / 2612.39363）；四组子代理五维 5 分率 5.8%（17/295）、0 篇 OVERRIDE；门① symmetric 0.500（2612.38762 vs arXiv:2612.28172；watch 1 对、legacy 0.333）PASS；门② 7 个 L1（纯值 4 L1、生成与世界模型 7 篇超 cap → cap 回补 3 次）PASS；门③ 4.47 vs 4.586（[2026-11-25, 2026-12-25)、1,429 条入窗、剔本批两批）margin −0.116、heavy_day_raw=false、blockbuster=false、s_awarded=false → 非重磅日 0 篇 S；Top10：Memor 4.47 / StreamRender-H3 4.15 / PrintTac 4.15 / 视频编辑当编程 4.12 / MemReVeil 4.00 / AnticipSteer 4.00 / L²WM 4.00 / EViL 3.85 / MARO 3.80 / GazeSwipe 3.40；registry 2,620 / 笔记 2,122 / daily 124 / MOC 当期 61。",
                "backfill-1225": "backfill · 12-24 公告 RSS 混入旧稿 replace 再公告（349 条 replace 中 XR 未入馆 39 篇，筛 9 篇：NVComposer 3.92 A / TeleWorld 3.75 A / Im4D 3.70 A / 源脸真伪检测 3.70 A / WorldOlympiad 3.50 B / BoxDreamer 3.50 B / PressureSLAT 3.35 B / PanoTac 3.30 B / VRISE 2.73 C；首发月 2023-10~2026-11，RSS published 为 replacement 公告日）",
                "2026-12-26": "2026-12-26 · 12-25 周五公告批次（535 槽位 / 451 篇唯一；入馆 43 篇 A25/B15/C3、0 S，另 backfill-1226 9 篇 A9 单列；非重磅日：门③ 4.28 < 4.586、margin −0.306 → 0 篇 S，1 篇达 S 线记 A 带 grade_note：I,ERICA 4.28）：12-26 组为周六 skipDays 未释放（declared=None）；listing 7/7 declared=got（CV 153 / GR 8 / HC 28 / MM 5 / RO 89 / AI 240 / IV 12）；12-24 组复采核验 0 漏网（491 唯一中未入馆 441 篇全落上批处置集合）；RSS --no-filter 773 条（new 308 / replace 322 / cross 143），listing 覆盖 1.0000；KW 42 + 标题扩展 24 + COOCC 17 = 83 → keep 43 / drop 48（drop：机器人操作等 25 / 泛CV等 7 / 遥感自驾等 7 / LLM等 7 / 医学等 2）；残差复核 368 条 / 疑似 8（2.17%）/ 采纳 8；主批 35 + 残差 8 = 43 篇（召回 KW 22 / 标题扩展 6 / COOCC 7 / 残差 8；new 35 / cross 8）；旧稿 replace 322 条中 XR 未入馆 42 篇筛 9 → backfill-1226；全文 52 = L0/FULL 50 + L1/PARTIAL 2（2612.40755 / 2612.41455）；四组子代理首评五维 5 分率 8.2%（30/364）、3 处下调 OVERRIDE（I,ERICA EXP→4 / Uspace EXP→4 / WorldShop NOV→4）定稿 7.4%；门① symmetric 0.500（2612.40687 vs arXiv:2610.21634；watch 6 对、legacy 0.368）PASS；门② 5 个 L1（纯值 5 L1、未触发 cap 回补）PASS；门③ 4.28 vs 4.586（[2026-11-26, 2026-12-26)、1,414 条入窗、剔本批两批）margin −0.306、heavy_day_raw=false、blockbuster=false、s_awarded=false → 非重磅日 0 篇 S；Top10：I,ERICA 4.28 / LiZARD 4.15 / Parts2Sim 4.05 / PercepTune 4.05 / Uspace 4.05 / 前馈4DGS 4.00 / WorldPACE 4.00 / SIFT-4D 4.00 / SpecGS 3.85 / IPS 3.85；registry 2,672 / 笔记 2,171 / daily 126 / MOC 当期 62。",
                "2026-12-27": "2026-12-27 · 无新稿（周日状态日）：12-26 周六 / 12-27 周日为 arXiv `skipDays` 周末节律，不产生新公告日组；listing 7/7 最新公告日仍为 2026-12-25（535 槽位：CV 153 / GR 8 / HC 28 / MM 5 / RO 89 / AI 240 / IV 12，逐分类 declared=got），NEW_DAYS 12-26 / 12-27 均 declared=None / got=0；缓存穿透 recent?cb=1227a + pastweek 7/7 + 跨学科 math.AP / cs.CL / physics.optics 均 12-25；API 双主机 200、published 前沿 2026-12-24T18:59:57Z、submittedDate 12-26 / 12-27（cs.CV、cs.AI 共 4 查询）total 全 0；RSS fetch_rss.py WROTE=0、OK_CATS=7/7 —— 七分类全空源（cs.CV lastBuildDate Sat, 26 Dec 2026 05:00:00 +0000，skipDays 含 Sat/Sun），无陈旧 feed；abs 抽检 2612.41148 返回 200 含 Abstract；12-25 组复采 535 槽位 / 451 唯一，未入馆 408 = 451 - 43，全部落在 12-26 处置集合（xr_pool_1226 83 / nonxr_1226 368 / old_replace_1226 42），摘要覆盖 408/408 = 1.0000、摘要级 KW 命中 30 篇全部已处置 → 0 漏网免 backfill；门① / 门② 不适用（0 候选；上批 symmetric 0.500 / legacy 0.368、watch 6 对、5 个 L1）；门③ 现算 4.579（窗口 [2026-11-27, 2026-12-27)、1,406 条入窗、无本批追加批），today_max/margin=null → 不授 S（较上批 4.586 变动 −0.007：11-26 批 63 条出窗、12-26 日期 55 条入窗）；registry 维持 2,675 / 笔记 2,174 / daily 128）。",
                "2026-12-28": "2026-12-28 · 无新稿（周一凌晨状态日）：12-26 周六 / 12-27 周日为 arXiv `skipDays` 周末节律，12-28 周一公告组（合并周末积压与周一提交）00:00 UTC = 08:00 北京时间释放、晚于本次 02:30 运行，当前 listing 最新公告日仍为 2026-12-25；listing 7/7 最新公告日 2026-12-25（535 槽位：CV 153 / GR 8 / HC 28 / MM 5 / RO 89 / AI 240 / IV 12，逐分类 declared=got），NEW_DAYS 12-26 / 12-27 / 12-28 均 declared=None / got=0；缓存穿透 recent?cb=1228a + pastweek 7/7 + 跨学科 math.AP / cs.CL / physics.optics 均 12-25；API 双主机 200、published 前沿 2026-12-24T18:59:57Z、submittedDate 12-26 / 12-27 / 12-28（cs.CV、cs.AI 共 6 查询）total 全 0；RSS fetch_rss.py WROTE=0、OK_CATS=7/7 —— 七分类全空源（cs.CV lastBuildDate Sun, 27 Dec 2026 05:00:00 +0000，skipDays 含 Sat/Sun），无陈旧 feed；abs 抽检 2612.39901 返回 200 含 Abstract；12-25 组复采 535 槽位 / 451 唯一，未入馆 408 = 451 - 43，全部落在 12-26 处置集合（xr_pool_1226 83 / nonxr_1226 368 / old_replace_1226 42），摘要覆盖 408/408 = 1.0000、摘要级 KW 命中 30 篇全部已处置 → 0 漏网免 backfill；门① / 门② 不适用（0 候选；最近真实批 12-26 symmetric 0.500 / legacy 0.368、watch 6 对、5 个 L1）；门③ 现算 4.579（窗口 [2026-11-28, 2026-12-28)、1,343 条入窗、无本批追加批），today_max/margin=null → 不授 S（与上批 4.579 持平：11-27 批 63 条出窗、12-27 无入窗条目，Top10 集合不变）；registry 维持 2,675 / 笔记 2,174 / daily 129）。",
                "2026-12-29": "2026-12-29 · 无新稿（周二状态日 · arXiv 圣诞假期公告顺延）：12-25 周五为 arXiv 圣诞假期无公告日；据 arXiv 官方博客 2026-11-25 公告，2026-12-24 14:00 ET 至 12-28 14:00 ET 间接受稿件统一于 20:00 ET 12-28 = 01:00 UTC 12-29 = 09:00 北京时间 12-29 公告，晚于本次 02:30 运行约 6.5 小时，listing 最新公告日仍为 2026-12-25；listing 7/7 最新公告日 2026-12-25（535 槽位：CV 153 / GR 8 / HC 28 / MM 5 / RO 89 / AI 240 / IV 12，逐分类 declared=got），NEW_DAYS 12-26 / 12-27 / 12-28 / 12-29 均 declared=None / got=0；缓存穿透 recent?cb=1229a + pastweek 7/7 + 跨学科 math.AP / cs.CL / physics.optics 均 12-25；API 双主机 200、published 前沿 2026-12-24T18:59:57Z、submittedDate 12-26 / 12-27 / 12-28 / 12-29（cs.CV、cs.AI 共 8 查询）total 全 0；RSS fetch_rss.py WROTE=0、OK_CATS=7/7 —— 七分类全空源（cs.CV lastBuildDate Mon, 28 Dec 2026 05:00:00 +0000，skipDays 含 Sat/Sun），无陈旧 feed；abs 抽检 2612.39901 返回 200 含 Abstract；12-25 组复采 535 槽位 / 451 唯一，未入馆 408 = 451 - 43，全部落在 12-26 处置集合（xr_pool_1226 83 / nonxr_1226 368 / old_replace_1226 42），摘要覆盖 408/408 = 1.0000、摘要级 KW 命中 30 篇全部已处置 → 0 漏网免 backfill；门① / 门② 不适用（0 候选；最近真实批 12-26 symmetric 0.500 / legacy 0.368、watch 6 对、5 个 L1）；门③ 现算 4.579（窗口 [2026-11-29, 2026-12-29)、1,343 条入窗、无本批追加批），today_max/margin=null → 不授 S（与上批 4.579 持平：11-28 周六无条目出窗、12-28/12-29 无入窗条目，Top10 集合不变）；registry 维持 2,675 / 笔记 2,174 / daily 130；下一可处理窗口 12-30（周三）02:30（12-29 09:00 释放假期积压合并组）。",
                "backfill-1226": "backfill · 12-25 公告 RSS 混入旧稿 replace 再公告（322 条 replace 中 XR 未入馆 42 篇，筛 9 篇：DA3 4.50 A / BlitzGS 4.50 A / STV2 4.50 A / TGH 4.47 A / ENeRF 4.15 A / TAPVid-MV 3.92 A / DIP-GS 3.85 A / ARGaze 3.70 A / GPU常驻网格 3.70 A；4 篇达 S 线按口径记 A 带 grade_note；首发月 2021-12~2026-11，RSS published 为 replacement 公告日）",
                "backfill-1226-gap": "backfill · 2026-12-26 外部周报 Top 缺口补录（D:\\Code\\XR 周报 #15/#17 Top10 未入库且带 arXiv ID 的 3 篇：GazeSplat 3.85 A / GLIMPSE 3.85 A / M2Gaze 3.12 B；不参与当日重磅日判定、永不记 S、最高记 A）",
                "2026-12-30": "2026-12-30 · 12-29 周二圣诞假期合并公告批次（公告日≠拉取日，1,138 槽位 / 952 篇唯一，CV 403/AI 450 补页采齐；候选 77 经门①剔除 LFPV2 1 篇后入馆主批 76 篇 A35/B25/C16、0 S，另 backfill-1230 13 篇 A5/B6/C2 单列）：公告于 12-29 09:00 北京时间释放，12-30 组 declared=None 未释放；listing 7/7 declared=got，12-25 组未入馆 408 篇复采 0 漏网；RSS --no-filter 1,739 条（new 646/replace 787/cross 306）listing 覆盖 1.0000 免 id_list；KW 91 + 标题扩展 65 + COOCC 22 = 178 → 主池入选 62 / drop 116，残差 774 条/疑似 15（1.94%）/采纳 15 → 候选 77；门①首轮 0.667（2612.44141 LFPV2 vs 库内 LFP 2609.31198）剔除后 max 0.455（watch 2）PASS；门②纯值生成与世界模型 5 篇超 cap 4 → cap 回补 1 次（剔 ProxyAnything 3.93、补 Splataverse 3.77）→ 5 个 L1 PASS；门③ 4.22 vs 4.579（窗口 2026-11-30 至 2026-12-30（半开）、1,343 条入窗、剔本批两批）margin −0.359、blockbuster=false → 非重磅日 0 S，接力强迫 4.22 达 S 线记 A 带 grade_note；全文抓取 90 篇 L0/FULL 86 + PARTIAL 4（均 C 档仅入馆），manifest 2441→2531 断言通过；五组首评五维 5 分 33/450（7.33%）、5 处下调 OVERRIDE 定稿 28/450（6.22%）；Top10：接力强迫 4.22 / CRISP-SLAM 4.16 / GOLD 4.15 / 3DProgramWorld 4.13 / 视频扩散评论家手部 4.13 / PhyStory 4.07 / LaRenderer 4.05 / FlashSfM 3.95 / TACER 3.93 / Splataverse 3.77；registry 2,764 / 笔记 2,245 / daily 132 / MOC 当期 63。",
                "backfill-1230": "backfill · 12-29 假期合并公告 RSS 混入旧稿 replace 再公告（787 条未入馆 replace 中 XR 命中 98 篇，筛 13 篇：HelixWorld 4.20 A / HorizonStream 4.05 A / TactoHand 4.00 A / 代价体长期三维点跟踪 3.70 A / 空间音频生成编辑 3.63 A / Seam360GS 3.58 B / MoDGS 3.50 B / HPR3D 3.43 B 等；HelixWorld 达 S 线按口径记 A 带 grade_note，永不记 S、不参与当日重磅判定；首发月 2024-06~2026-10，RSS published 为 replacement 公告日）",
    "2026-12-31": "12-30 周三公告批次 · 12-31 凌晨拉取（2A 真实批，公告日≠拉取日；479 槽位 / 402 篇唯一，入馆主批 43 篇，门① 0.429 / 门② 5 L1 / 门③ 4.20 vs 4.579 非重磅日 0 S）",
    "backfill-1231": "backfill · 12-30 公告 RSS 混入旧稿 replace 再公告（284 条 replace 中 XR 未入馆 42 篇，筛 12 篇：DGV-DLIVO 4.45 A / MeshOctave 3.90 A / 4 篇 3.85 A 等；首发月 2024-12~2026-09，RSS published 为 replacement 公告日；不参与当日重磅日判定、永不记 S、最高记 A）",
    "2027-01-01": "12-31 周四元旦前提前释放公告批次 · 01-01 元旦拉取（2A 真实批，公告日≠拉取日；479 槽位 / 413 篇唯一，入馆主批 57 篇，门① 0.500 / 门② 6 L1 / 门③ 4.15 vs 4.572 非重磅日 0 S）",
      "backfill-0101": "backfill · 12-31 公告 RSS 旧稿 replace 再公告（261 条 replace 中 XR 未入馆 29 篇，筛 10 篇：Causal Forcing++ 4.07 A / PostCam 3.85 A / InternW0 3.85 A 等；首发月 2025-05~2026-12，RSS published 为 replacement 公告日；不参与当日重磅日判定、永不记 S、最高记 A）",
    "2027-01-02": "01-01 周五公告组 · 01-02 周六拉取（2A 真实批，公告日≠拉取日；官方假期公告原称 01-01 无公告但 listing 实测 443 槽位 / 372 篇唯一，入馆主批 41 篇，门① 0.500 / 门② 5 L1 / 门③ 4.15 vs 4.572 非重磅日 0 S）",
    "backfill-0102": "backfill · 01-01 公告 RSS 旧稿 replace 再公告（278 条 replace 中 XR 未入馆 31 篇，筛 6 篇：MoSAT 3.77 A 等，其余 5 篇 B；首发月 2023-01~2026-12，RSS published 为 replacement 公告日；不参与当日重磅日判定、永不记 S、最高记 A）"}


# 发布形态：GitHub Pages 的站点根就是 web/，`../reports/...` 会落到站点根之外（实测 404）。
# 文档本身已在同仓公开仓库里，统一指向仓库文件页：零体积、零额外发布步骤。
REPO_BLOB = "https://github.com/Aber2210/xr-paper-radar/blob/main/"


def rel(p):
    return REPO_BLOB + os.path.relpath(p, ROOT).replace(os.sep, "/")








# ---------------- registry → papers ----------------
papers = []
for line in read_text(os.path.join(ROOT, "papers/library/registry.jsonl")).split("\n"):
    line = line.strip()
    if not line:
        continue
    r = json.loads(line)
    papers.append({
        "id": base_id(r["id"]),
        "title": r.get("title", ""),
        "title_zh": r.get("title_zh") or r.get("title", ""),
        # track 字段自 2026-12-11 起承载新体系 L1；旧 12 赛道保留在 trackLegacy 便于回溯
        "track": r.get("l1") or r.get("track", "—"),
        "trackLegacy": r.get("track", ""),
        "l2": r.get("l2", ""),
        "l2Conf": r.get("l2_conf", ""),
        "date": r.get("date", ""),
        "batch": r.get("batch", "未标注"),
        "value": r.get("value"),
        "grade": r.get("grade", "C"),
        # 判档理由：registry 里 2026-12-14 起才回填（此前只存在于 data/scored_*.json 中间产物，
        # 页面与台账都看不到「为什么 4.42 记 A 而不是 S」）。空则前端不渲染任何提示。
        "gradeNote": r.get("grade_note", ""),
        "scores": {k: int((r.get("scores") or {}).get(k, 0)) for k in DIMS},
        "evidence": r.get("evidence", "ABSTRACT_ONLY"),
        "level": r.get("fetch_level", ""),
        "top10": bool(r.get("in_top10")),
        "flags": list(r.get("flags") or []),
    })
papers.sort(key=lambda p: (p["date"], p["id"]))

# 构建期契约断言（B4）：页面把 grade 直接写进 class 属性、把 file 写进 href，
# 「档位是枚举、链接是 https」此前只是约定。一条脏数据就能破坏属性结构或生成坏链。
_bad_grade = sorted({p["grade"] for p in papers} - {"S", "A", "B", "C"})
if _bad_grade:
    raise SystemExit("FATAL: registry 出现非枚举档位 %r —— 拒绝产出（先修数据或口径）" % _bad_grade)
_bad_url = [p["id"] for p in papers if p.get("id") is None]
if _bad_url:
    raise SystemExit("FATAL: paper 缺少 id: %r" % _bad_url[:3])
paper_index = {p["id"]: p for p in papers}

# ---------------- notes ----------------


notes = [parse_note(p, paper_index, rel) for p in sorted(glob.glob(os.path.join(ROOT, "papers/notes/*.md")))]
notes.sort(key=lambda n: (n["date"], n["id"]))

# 同上：笔记的 file 链接必须是 https（否则页面 href 会指向本地路径/被注入破坏）
_bad_file = [n["id"] for n in notes if n.get("file") and not str(n["file"]).startswith("https://")]
if _bad_file:
    raise SystemExit("FATAL: 笔记 file 链接不是 https: %r" % _bad_file[:3])
note_index = {}
for i, n in enumerate(notes):
    note_index.setdefault(n["id"], i)

# ---------------- MOC 状态注记 ----------------
status_notes = {}
moc_total = os.path.join(ROOT, "papers/MOC/MOC-总索引.md")
if os.path.exists(moc_total):
    for ln in read_text(moc_total).split("\n"):
        m = re.match(r"^>\s*\*\*状态注记（([^）]+)）\*\*：(.+)$", ln.strip())
        if m:
            txt = m.group(2).strip()
            txt = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
                         lambda mm: '<a href="' + mm.group(2).replace("../../", "../") + '" target="_blank">' + mm.group(1) + "</a>", txt)
            status_notes[m.group(1).strip()] = txt.replace("**", "")


def first_sentence(path, maxlen=200):
    if not os.path.exists(path):
        return ""
    for ln in read_text(path).split("\n"):
        ln = ln.strip().lstrip("-*# ").strip()
        if len(ln) > 12:
            return ln[:maxlen]
    return ""


# ---------------- 每日批次（以各日 7 维表为权威清单） ----------------
RUN_ORDER = {"backfill-2603-2609": ("2026-10-09", 1)}


def _sort_key(key):
    """批次排序键：backfill 依附所属公告日，序号 1 表示排在同日主批之后。

    旧实现直接用 key 字符串排序：`backfill-*` 的字典序大于 `2026-*`，
    倒序时 backfill 卡全部顶到首屏，与「按抓取时间倒序」的说明相反。

    注意次键方向：前端 skDesc 在日期相同时用 `x[1]-y[1]`（升序），
    所以主批取 0、backfill 取 1，页面才会把主批排在前面。
    2026-11-17 复评踩坑：先取 -1 时页面首卡仍是 backfill-1117，
    而 Python 镜像用 sorted(reverse=True) 会把次键一并反转，断言假绿。
    """
    if key in RUN_ORDER:
        return RUN_ORDER[key]
    m = re.match(r"^backfill-(?:26\d{2}-)?(\d{2})(\d{2})", key)
    if m:
        return ("2026-%s-%s" % (m.group(1), m.group(2)), 1)
    return (key, 0)
batches = []
daily_root = os.path.join(ROOT, "papers/daily")
for key in sorted(os.listdir(daily_root)):
    dpath = os.path.join(daily_root, key)
    if not os.path.isdir(dpath):
        continue
    tbl_path = os.path.join(dpath, "7dim-table.md")
    window, rows, ref_rows = parse_daily_table(tbl_path, paper_index) if os.path.exists(tbl_path) else ("", [], [])
    if not window:
        wm = re.search(r"^[>\s]*\**([^\n]{0,200}?(?:提交日|公告日)[^\n]{0,120})", read_text(tbl_path), re.M) if os.path.exists(tbl_path) else None
        if wm:
            window = wm.group(1).strip().strip("*").strip()[:180]
    # 富化：registry 证据/Top10/警示 + 笔记可用性
    def enrich(r):
        p = paper_index.get(r["id"])
        if p:
            r["evidence"] = p["evidence"]
            r["level"] = p["level"]
            r["top10"] = p["top10"] or r.get("top10Mark", False)
            r["flags"] = p["flags"]
        else:
            ev = None
            if "★" in (r.get("evMark") or ""):
                ev = "FULL"
            elif "☆" in (r.get("evMark") or ""):
                ev = "ABSTRACT_ONLY"
            r["evidence"] = ev
            r["level"] = None
            r["top10"] = r.get("top10Mark", False)
            r["flags"] = []
        r.pop("top10Mark", None)
        r.pop("newMark", None)
        r.pop("evMark", None)
        return r
    rows = [enrich(r) for r in rows]
    ref_rows = [enrich(r) for r in ref_rows]
    inreg = sum(1 for r in rows if r["id"] in paper_index)
    grades = {g: sum(1 for r in rows if r["grade"] == g) for g in "SABC"}
    links = {}
    if key.startswith("backfill"):
        cand = {"report": "reports/XR-Backfill-Report-%s.md" % key,
                "moc": "papers/MOC/MOC-%s.md" % key,
                "table": "papers/daily/%s/7dim-table.md" % key,
                "log": "papers/daily/%s/run_log.md" % key}
        # 兜底：2603-2609 专用报告/MOC（其 key 即 backfill-2603-2609，天然命中自身）
        fb = {"report": "reports/XR-Backfill-Report-2603-2609.md",
              "moc": "papers/MOC/MOC-backfill-2603-2609.md"}
        for k, v in fb.items():
            if not os.path.exists(os.path.join(ROOT, cand[k])):
                cand[k] = v
    else:
        cand = {"report": "reports/XR-Daily-Report-%s.md" % key,
                "moc": "papers/MOC/MOC-%s.md" % key,
                "table": "papers/daily/%s/7dim-table.md" % key,
                "log": "papers/daily/%s/run_log.md" % key}
    for k, v in cand.items():
        fp = os.path.join(ROOT, v)
        if os.path.exists(fp):
            links[k] = rel(fp)
    if not window:
        rl = first_sentence(os.path.join(dpath, key, "run_log.md"))
        window = rl or ("当日无新稿（周末 / API 索引停滞）" if not rows else "")
    sn = status_notes.get(key) or status_notes.get(key + " backfill", "")
    if not sn and not rows:
        sn = first_sentence(os.path.join(dpath, key, "run_log.md"), 240)
    note = ""
    if rows and inreg < len(rows):
        note = "表中 %d 篇，其中 %d 篇已入文献库（%d 篇为历史运行登记遗漏，仅在当日表中留存）" % (len(rows), inreg, len(rows) - inreg)
    if not rows and ref_rows:
        note = "当日无新稿；下表为文献库最新前沿参考（%d 篇，非当日新拉取）" % len(ref_rows)
    batches.append({
        "key": key, "label": BATCH_LABELS.get(key, key), "window": window,
        "count": len(rows), "papers": rows, "refPapers": ref_rows,
        "avg": round(sum(r["value"] for r in rows) / len(rows), 3) if rows else None,
        "max": max((r["value"] for r in rows), default=None),
        "grades": grades, "statusNote": sn, "note": note, "links": links,
        "_sort": _sort_key(key),
    })
batches.sort(key=lambda b: b["_sort"])

# 卡片标题口径（B4 之后）：把 label 拆成「一句结论 + 运行说明」，结论上标题、说明进悬浮层。
# 早期批次 label 只有日期 → 结论回退成「入选 N 篇 / 无新稿」，保证每张卡都有可读标题。
for _b in batches:
    _date, _head, _detail = split_label(_b["label"])
    if not _head:
        _head = ("入选 %d 篇" % _b["count"]) if _b["count"] else "无新稿"
    _b["headline"] = _head
    _b["runDetail"] = _detail
    _b["dateText"] = _date or _b["key"]
    # 短标签：表格「批次」列与下拉用；长 label（含整段运行说明）只进悬浮层，
    # 原先直接把 1,188 字符的 label 当列值，货格行高被撑到两百像素（2026-12-15 发现）。
    _dt = _b["dateText"]
    if re.match(r"^\d{4}-\d{2}-\d{2}$", _dt or ""):
        _b["shortLabel"] = (_dt + " · " + _head) if _head else _dt
    elif (_head or "").lower().startswith("backfill"):
        _b["shortLabel"] = _head
    else:
        _b["shortLabel"] = (_b["key"] + " · " + _head) if _head else _b["key"]
# _sort 保留在 JSON 中：前端「每日解读」排序需要（backfill 需依附 10-09 批次之后）

# ---------------- facets / trend ----------------
facets = {"tracks": {}, "batches": [], "noteTracks": {}, "l2": {}, "noteL2": {}}
for p in papers:
    if p["track"] != NONXR:          # 非 XR 留存条目不再作为可选赛道（UI 层已去掉该分类）
        facets["tracks"][p["track"]] = facets["tracks"].get(p["track"], 0) + 1
    if p["track"] != NONXR and p.get("l2"):
        facets["l2"][p["l2"]] = facets["l2"].get(p["l2"], 0) + 1
for n in notes:
    facets["noteTracks"][n["track"]] = facets["noteTracks"].get(n["track"], 0) + 1
    if n["track"] != NONXR and n.get("l2"):
        facets["noteL2"][n["l2"]] = facets["noteL2"].get(n["l2"], 0) + 1
for b in batches:
    xr_in_reg = sum(1 for p in papers if p["batch"] == b["key"] and p["track"] != NONXR)
    facets["batches"].append({"key": b["key"], "label": b.get("shortLabel") or b["label"], "n": xr_in_reg})

trend = [{"label": b["label"].split(" · ")[0], "count": b["count"], "avg": b["avg"]}
         for b in batches if b["count"] > 0]

# 批次中文标签只序列化一次（key → label）：此前每篇论文各带一份 ~280 字符的
# batchLabel 副本，2040 篇合计 571K 字符、98% 冗余（84 个唯一值重复 2040 次）。
_short_by_key = {b["key"]: (b.get("shortLabel") or b["label"]) for b in batches}
batch_labels = {p["batch"]: _short_by_key.get(p["batch"], p["batch"]) for p in papers}

# ---------------- 周报（ISO 周聚合；逐日读取各日 7dim-table.md） ----------------
# 唯一实现见 scripts/lib/weekly.py；每次构建同步周报 Markdown（内容未变不写盘），
# 保证「每日数据更新 → 当周周报与前端周报标签页自动刷新」。
weeks_rich = weekly_lib.compute_weeks()
weekly_changed = weekly_lib.sync_reports(weeks_rich)
weeks = []
for _w in weeks_rich:
    _sw = weekly_lib.slim_week(_w)
    _rp = os.path.join(ROOT, "reports", "XR-Weekly-Report-%s.md" % _w["key"])
    if os.path.exists(_rp):
        _sw["report"] = rel(_rp)
    weeks.append(_sw)

data = {
    "papers": papers, "notes": notes, "batches": batches, "trend": trend,
    "weeks": weeks,
    "facets": facets, "dimDefs": DIM_DEFS,
    "noteIndex": note_index, "batchLabels": batch_labels,
    "meta": {"generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")},
}

tpl = read_text(os.path.join(ROOT, "scripts/frontend_template.html"))
MARK = "/*__DATA__*/"
if MARK not in tpl:
    raise SystemExit("FATAL: 模板缺少注入标记 %s（拒绝产出空壳页）" % MARK)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = tpl.replace(MARK, payload, 1)
if payload not in html:
    raise SystemExit("FATAL: 标记存在但 payload 未被注入")
out = os.path.join(ROOT, "web/xr-paper-hub.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
# newline="\n" 固定产物行尾：默认模式在 Windows 写 CRLF、在 Linux 写 LF，
# 会让同一份数据产出字节不同的文件（STATUS 里做的「与本地 byte-equal」比对因此依赖构建机）。
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

# 后置校验：唯一可信的口径是写盘后的产物，而不是内存里的对象。
# 旧实现只打印内存计数，模板标记被删时会产出 `const DATA = ;` 且 exit 0（实测复现）。
# 2026-12-14 起数据以 `<script id="hub-data" type="application/json">` 承载，
# 校验点随之改为该块的文本可被 JSON 解析（不再依赖 JS 语法正确性）。
written = read_text(out)
m = re.search(r'<script id="hub-data" type="application/json">(.*?)</script>', written, re.S)
if not m:
    raise SystemExit('FATAL: 产物缺少 <script id="hub-data"> 数据块')
try:
    back = json.loads(m.group(1).replace("<\\/", "</"))
except ValueError as e:
    raise SystemExit("FATAL: 产物 DATA 不可解析: %s" % e)
for k, n in (("papers", len(papers)), ("notes", len(notes)), ("batches", len(batches)),
             ("weeks", len(weeks))):
    got = len(back.get(k) or [])
    if got != n:
        raise SystemExit("FATAL: 产物 %s=%d 与源 %d 不一致" % (k, got, n))
print("verified:", {k: len(back[k]) for k in ("papers", "notes", "batches")})
print("weekly:", len(weeks), "| reports synced:", len(weekly_changed))
print("papers:", len(papers), "| notes:", len(notes), "| batches:", len(batches))
print("output:", out, "| size:", round(os.path.getsize(out) / 1024, 1), "KB")
for b in batches:
    print("  %-30s 表内=%-3d  grades=%s avg=%s max=%s" % (
        b["label"], b["count"],
        {g: v for g, v in b["grades"].items() if v}, b["avg"], b["max"]))
