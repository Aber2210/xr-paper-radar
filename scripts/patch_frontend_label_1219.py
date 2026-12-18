# -*- coding: utf-8 -*-
p = "scripts/build_frontend.py"
s = open(p, encoding="utf-8").read()
assert '"2026-12-19"' not in s and '"backfill-1219"' not in s
anchor = '首发月 2025-07~2026-07，RSS published 为 replacement 公告日）"}'
assert s.count(anchor) == 1, s.count(anchor)
label = ("2026-12-19 · 12-18 周五公告批次（727 槽位 / 604 篇唯一；入馆 56 篇 A37/B12/C7、0 S，主批 53 篇 A35/B12/C6 + backfill-1219 3 篇 A2/C1 单列；"
         "非重磅日：门③ 4.40 < 4.586、margin −0.186 → 0 篇 S，4 篇达 S 线记 A 带 grade_note：LeShell 4.40 / The Bend Is in the Data 4.35 / MetHoR 4.35 / mmSpaceRig 4.23）："
         "12-19 组 02:30 尚未释放（早于 08:00 北京时间公告时刻）；"
         "listing 7/7 declared=got（CV 222 / GR 14 / HC 33 / MM 10 / RO 107 / AI 326 / IV 15）；"
         "12-17 组复采核验 0 漏网（447 篇全落上批处置集合）；"
         "RSS --no-filter 868 条（new 392 / replace 264 / cross 212），listing 覆盖 1.0000；"
         "KW 51 + 标题扩展 21 + COOCC 22 = 94 → keep 41 / drop 53；残差复核 510 条 / 疑似 12（2.35%）/ 采纳 12；"
         "主批 41 + 残差 12 = 53 篇；旧稿 replace 22 篇筛 3 → backfill-1219；全文 56 = L0/FULL 54 + PARTIAL 2；"
         "子代理 5 分率 10.2%、1 篇 OVERRIDE；"
         "门① symmetric 0.545（2612.28413 vs arXiv:2610.29936；watch 2 对、legacy 0.462）PASS；"
         "门② 纯值即达 4 个 L1（未回补）PASS；"
         "门③ 4.40 vs 4.586（[2026-11-19, 2026-12-19)、1,294 条入窗、剔本批两批）margin −0.186、heavy_day_raw=false、blockbuster=false、s_awarded=false → 非重磅日 0 篇 S；"
         "Top10：LeShell 4.40 / The Bend Is in the Data 4.35 / MetHoR 4.35 / mmSpaceRig 4.23 / 几何基础模型隐私保护Token适配 4.18 / GeoSVS 4.15 / DARC 4.15 / RigiTree 4.12 / SpatialXAI 4.12 / AMoMo 4.12；"
         "registry 2,340 / 笔记 1,864 / daily 114 / MOC 当期 57。")
bflabel = ("backfill · 12-18 公告 RSS 混入旧稿 replace 再公告（264 条 replace 中 XR 未入馆 22 篇，筛 3 篇：Gaussian-JEPA 4.35 A / "
           "Domain3D-CIL 4.08 A / 体积视频综述 2.47 C；首发月 2023-09~2026-09，RSS published 为 replacement 公告日）")
new = anchor[:-1] + ',\n                "2026-12-19": "' + label + '",\n                "backfill-1219": "' + bflabel + '"}'
s = s.replace(anchor, new)
open(p, "w", encoding="utf-8").write(s)
print("added 12-19 + backfill-1219 labels")
