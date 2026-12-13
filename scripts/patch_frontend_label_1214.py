"""为 build_frontend.py 的 BATCH_LABELS 补 2026-12-14 中文标签。"""
import io

p = "scripts/build_frontend.py"
s = io.open(p, encoding="utf-8").read()
anchor = 'registry 维持 2,040 / 笔记 1,598 / daily 104）。"}'
assert s.count(anchor) == 1, s.count(anchor)

label = (
    "2026-12-14 · 无新稿（周一状态日 · 连续第 2 个）：12-12 周六 / 12-13 周日为 arXiv `skipDays` 周末节律，"
    "12-14 周一公告组按 00:00 UTC = 08:00 北京时间释放、晚于本次 02:30 运行约 5.5 小时（时刻未到，非工作日跳空也非上游停摆）；"
    "listing 7/7 最新公告日仍为 2026-12-11（601 槽位：CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7，逐分类 declared=got），"
    "NEW_DAYS 12-12 / 12-13 / 12-14 均 declared=None / got=0；缓存穿透 recent?cb=1214a + pastweek 7/7 + 跨学科 "
    "math.AP / cs.CL / physics.optics 均 12-11；API 双主机 200、published 前沿 2026-12-10、submittedDate 12-12 / 12-13 / 12-14"
    "（cs.CV、cs.AI 六查询）total 全 0；RSS fetch_rss.py WROTE=0、OK_CATS=7/7 —— 七分类全空源（lastBuildDate Sun, 13 Dec 05:00 UTC），"
    "本次无陈旧 feed 陷阱（cs.AI 亦 0 条目，与 12-13 的 403 条陈旧情形不同）；abs 抽检 2612.16144 返回 200 含 Abstract；"
    "12-11 组复采 601 槽位 / 485 唯一，未入馆 433 = 485 − 52，全部落在 12-12 处置集合（newday_1212 / xr_pool_1212 / "
    "nonxr_1212 / old_replace_1212），摘要覆盖 433/433 = 1.0000、摘要级 KW 命中 35 篇全部已处置 → 0 漏网免 backfill；"
    "门① / 门② 不适用（0 候选；上批 symmetric 0.294 / legacy 0.294、watch 0 对、6 个 L1）；"
    "门③ 现算 4.537（窗口 [2026-11-14, 2026-12-14)、1,133 条入窗、无本批追加批），today_max/margin=null → 不授 S"
    "（与上批同值属巧合：出窗日 11-13 与入窗日 12-13 在 registry 中各 0 条，Top10 集合未变）；"
    "registry 维持 2,040 / 笔记 1,598 / daily 105）。"
)

new = anchor[:-2] + '",\n                "2026-12-14": "' + label + '"}'
s = s.replace(anchor, new)
io.open(p, "w", encoding="utf-8").write(s)
print("added 12-14 label, len delta", len(s) - len(io.open(p, encoding="utf-8").read()) if False else "ok")
