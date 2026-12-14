# -*- coding: utf-8 -*-
p = "scripts/build_frontend.py"
s = open(p, encoding="utf-8").read()
assert '"2026-12-15"' not in s
anchor = 'registry 维持 2,040 / 笔记 1,598 / daily 105）。"}'
assert s.count(anchor) == 1
label = ("2026-12-15 · 12-14 周一合并公告批次（593 槽位 / 490 唯一；入馆 39 篇 S0/A23/B11/C5，非重磅日 0 S，3 篇达 4.20 记 A）："
         "周末 12-12/12-13 skipDays 积压 + 周一提交合并释放（公告日 2026-12-14 ≠ 拉取日 2026-12-15 02:30），12-15 组 02:30 未释放；"
         "listing 7/7 declared=got（CV 167 / GR 5 / HC 41 / MM 4 / RO 90 / AI 268 / IV 18）；"
         "12-11 组复采 601 槽位 / 485 唯一、未入馆 433 篇全部落入上批处置集合 → 0 漏网免 backfill；"
         "RSS --no-filter 712 条（new 338 / replace 222 / cross 152，published 全 2026-12-14），listing 覆盖 1.0000；"
         "KW 43 + 标题扩展 19 + COOCC 11 = 73 → 人工判读 keep 39 / drop 43；残差扫描 417 条 / 疑似 9（2.2%）/ 采纳 9；"
         "主池 30 + 残差 9 = 39 篇；全文 39 × L0/FULL（无 PARTIAL）；"
         "门① symmetric 0.500（2612.17828 vs arXiv:2611.15435；watch 2 对非同质、legacy 0.429）PASS；"
         "门② 7 个 L1 PASS 未回补；"
         "门③ 4.37 vs 4.530（[2026-11-15, 2026-12-15)、1,105 条入窗、剔除本批）margin −0.160、blockbuster=false → 非重磅日 0 S；"
         "Top10：PolySplat 4.37(A†) / WorldMemory 4.35(A†) / EPO 4.22(A†) / AnnoAnything3D 4.15 / RISC-3D 4.07 / 实时说话头 3.93 / "
         "VantagePoint 3.92 / VGTT 3.92 / Q3DPress 3.92 / FCP 3.85；registry 2,079 / 笔记 1,632 / daily 106 / MOC 当期 53。")
new = anchor[:-1] + ',\n                "2026-12-15": "' + label + '"}'
s = s.replace(anchor, new)
open(p, "w", encoding="utf-8").write(s)
print("added 12-15 label")
