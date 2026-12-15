# -*- coding: utf-8 -*-
p = "scripts/build_frontend.py"
s = open(p, encoding="utf-8").read()
assert '"2026-12-16"' not in s and '"backfill-1216"' not in s
anchor = 'registry 2,079 / 笔记 1,632 / daily 106 / MOC 当期 53。"}'
assert s.count(anchor) == 1, s.count(anchor)
label = ("2026-12-16 · 12-15 周二公告批次（1,168 槽位 / 1,001 篇唯一；入馆 81 篇 S0/A51/B16/C14，非重磅日 0 S，7 篇达 4.20 记 A†；另 backfill-1216 9 篇单列）："
         "12-16 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）；"
         "listing 7/7 declared=got（CV 419 / GR 18 / HC 50 / MM 17 / RO 190 / AI 453 / IV 21）；"
         "12-14 组复采 593 槽位 / 490 唯一、未入馆 451 篇全部落入上批处置集合 → 0 漏网；"
         "RSS --no-filter 1,522 条（replace 521），listing 覆盖 1.0000；"
         "KW 93 + 标题扩展 42 + COOCC 29 = 164 → 人工判读 keep 58 / drop 106；残差扫描 837 条 / 疑似 23（2.75%）/ 采纳 23；"
         "主批 58 + 残差 23 = 81 篇；全文 67 + 23 = 90 × L0/FULL（无 PARTIAL）；"
         "门① symmetric 0.545（2612.20864 vs arXiv:2612.07365；watch 2 对非同质、legacy 0.462）PASS；"
         "门② 纯值 Top10 仅 4 个 L1 未达 → cap 回补一次（去 2612.19983 4.15、补 2612.20218 4.07）→ 5 个 L1 PASS；"
         "门③ 4.57 vs 4.530（[2026-11-16, 2026-12-16)、1,144 条入窗、剔除本批两批）margin +0.040、heavy_day_raw=true、blockbuster=false → 非重磅日 0 S；"
         "Top10：360°-JEPA 4.57(A†) / RelScan 4.50(A†) / Dust 4.35(A†) / SKEL-X 4.30(A†) / VIREO 4.23(A†) / GenMap 4.23(A†) / "
         "VoxWeave 4.20(A†) / PhysVIO 4.15 / Finite-Patch CVO 4.15 / EgoShift 4.07；registry 2,169 / 笔记 1,708 / daily 108 / MOC 当期 54。")
bflabel = ("backfill · 12-15 公告 RSS 混入旧稿 replace 再公告（521 条 replace 中 XR 未入馆 50 篇，筛 9 篇：PPReg 4.00 A / DA360 4.00 A / "
           "ScaRF-SLAM 4.00 A / MVHOI 3.85 A / HyperGS 3.85 A / GaussianSelector 3.85 A / UniWorld 3.85 A / Space Track 3.85 A / Forwardrobe 3.40 B；"
           "首发月 2024-10~2026-10，RSS published 为 replacement 公告日）")
new = anchor[:-1] + ',\n                "2026-12-16": "' + label + '",\n                "backfill-1216": "' + bflabel + '"}'
s = s.replace(anchor, new)
open(p, "w", encoding="utf-8").write(s)
print("added 12-16 + backfill-1216 labels")
