# -*- coding: utf-8 -*-
p = "scripts/build_frontend.py"
s = open(p, encoding="utf-8").read()
assert '"2026-12-18"' not in s and '"backfill-1218"' not in s
anchor = '单目度量深度日常失效 3.62 A；首发月 2025-08~2026-11，RSS published 为 replacement 公告日）"}'
assert s.count(anchor) == 1, s.count(anchor)
label = ("2026-12-18 · 12-17 周四公告批次（614 槽位 / 501 篇唯一；入馆 60 篇 S8/A41/B9/C2，主批 54 篇 S8/A38/B6/C2 + backfill-1218 6 篇单列；"
         "重磅日授 S 8 篇 Narcissus 4.70 / PMM 4.42 / CAB 4.42 / Coop3rSLAM 4.35 / ARMA 4.34 / OpenVGL 4.34 / cuVSLAM 4.30 / PanoWorld 2.0 4.22）："
         "12-18 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）；"
         "listing 7/7 declared=got（CV 204 / GR 19 / HC 32 / MM 11 / RO 100 / AI 227 / IV 21）；"
         "12-16 组复采核验 0 漏网（537 篇全落上批处置集合）；"
         "RSS --no-filter 753 条（new 328 / replace 252 / cross 173），listing 覆盖 1.0000；"
         "KW 58 + 标题扩展 28 + COOCC 14 = 100 → keep 38 / drop 62；残差复核 401 条 / 疑似 16（4.0%）/ 采纳 16；"
         "主批 38 + 残差 16 = 54 篇；旧稿 replace 27 篇筛 6 → backfill-1218；全文 60 = L0/FULL 57 + PARTIAL 3；"
         "评分校准 26 篇（子代理 5 分率 24.5%）；"
         "门① symmetric 0.417（2612.25832 vs arXiv:2611.40451；watch 1 对、legacy 0.385）PASS；"
         "门② 纯值即达 4 个 L1（未回补）PASS；"
         "门③ 4.70 vs 4.566（[2026-11-18, 2026-12-18)、1,273 条入窗、剔本批两批）margin +0.134、heavy_day_raw=true、blockbuster=true、s_awarded=true → 重磅日授 S 8 篇"
         "（敏感性：Narcissus 任一 0.20 维度 5→4 即 4.50、任一 0.15 维度 5→4 即 4.55，均 < 4.566 → 0 S）；"
         "Top10：Narcissus 4.70(S) / PMM 4.42(S) / CAB 4.42(S) / Coop3rSLAM 4.35(S) / ARMA 4.34(S) / OpenVGL 4.34(S) / cuVSLAM 4.30(S) / PanoWorld 2.0 4.22(S) / StreamReason 4.19 / WorldMax 4.12；"
         "registry 2,284 / 笔记 1,815 / daily 112 / MOC 当期 56。")
bflabel = ("backfill · 12-17 公告 RSS 混入旧稿 replace 再公告（252 条 replace 中 XR 未入馆 27 篇，筛 6 篇：DB-VIO 4.30 A / "
           "HOLODECK 2.0 3.77 A / MURMR 3.70 A / FlexGuard 3.47 B / 光场遮挡去除 3.32 B / 间歇 GNSS LI-SLAM 3.09 B；"
           "首发月 2025-07~2026-07，RSS published 为 replacement 公告日）")
new = anchor[:-1] + ',\n                "2026-12-18": "' + label + '",\n                "backfill-1218": "' + bflabel + '"}'
s = s.replace(anchor, new)
open(p, "w", encoding="utf-8").write(s)
print("added 12-18 + backfill-1218 labels")
