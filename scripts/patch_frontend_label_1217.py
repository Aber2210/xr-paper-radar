# -*- coding: utf-8 -*-
p = "scripts/build_frontend.py"
s = open(p, encoding="utf-8").read()
assert '"2026-12-17"' not in s and '"backfill-1217"' not in s
anchor = '首发月 2024-10~2026-10，RSS published 为 replacement 公告日）"}'
assert s.count(anchor) == 1, s.count(anchor)
label = ("2026-12-17 · 12-16 周三公告批次（710 槽位 / 588 篇唯一；入馆 50 篇 S2/A33/B9/C6，重磅日授 S 2 篇 CROSS 2 4.65 / JODY 4.27；另 backfill-1217 5 篇单列）："
         "12-17 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）；"
         "listing 7/7 declared=got（CV 234 / GR 10 / HC 35 / MM 11 / RO 110 / AI 298 / IV 12）；"
         "12-15 组复采 1,168 槽位 / 1,001 唯一、未入馆 920 篇全部落入上批处置集合 → 0 漏网；"
         "RSS --no-filter 859 条（new 412 / replace 271 / cross 176），listing 覆盖 1.0000；"
         "KW 59 + 标题扩展 27 + COOCC 13 = 99 → 人工判读（含残差 15）keep 50 / drop 64；残差扫描 488 条 / 疑似 15（3.07%）/ 采纳 15；"
         "主批 35 + 残差 15 = 50 篇；全文 55 × L0/FULL（无 PARTIAL）；"
         "门① symmetric 0.545（2612.23577 vs arXiv:2611.35287；watch 4 对非同质、legacy 0.571）PASS；"
         "门② 纯值即达 4 个 L1（未回补）PASS；"
         "门③ 4.65 vs 4.551（[2026-11-17, 2026-12-17)、1,234 条入窗、剔本批两批）margin +0.099、heavy_day_raw=true、blockbuster=true、s_awarded=true → 重磅日授 S 2 篇"
         "（敏感性：CROSS 2 任一 0.15 维度降 1 即 4.50 < 4.551、0 S）；"
         "Top10：CROSS 2 4.65(S) / JODY 4.27(S) / CSVR 4.18 / UniBody 4.15 / PokeBot 4.15 / CHASER 4.12 / ScatterFoam 4.12 / HMR-GPT 4.07 / Design2Real 4.00 / PNFSurf 3.99；"
         "registry 2,224 / 笔记 1,757 / daily 110 / MOC 当期 55。")
bflabel = ("backfill · 12-16 公告 RSS 混入旧稿 replace 再公告（271 条 replace 中 XR 未入馆 22 篇，筛 5 篇：RLGS 3.95 A / "
           "操作员该看到什么·XR 遥操作可视化模态 3.80 A / FROMAT 3.62 A / LOCI 3.62 A / 单目度量深度日常失效 3.62 A；"
           "首发月 2025-08~2026-11，RSS published 为 replacement 公告日）")
new = anchor[:-1] + ',\n                "2026-12-17": "' + label + '",\n                "backfill-1217": "' + bflabel + '"}'
s = s.replace(anchor, new)
open(p, "w", encoding="utf-8").write(s)
print("added 12-17 + backfill-1217 labels")
