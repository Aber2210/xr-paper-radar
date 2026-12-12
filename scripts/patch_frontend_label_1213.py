"""为 build_frontend.py 的 BATCH_LABELS 补 2026-12-13 状态日标签。"""
import io
P = "scripts/build_frontend.py"
s = io.open(P, encoding="utf-8").read()
anchor = "registry 2,040 / 笔记 1,598 / daily 103）\"}"
assert s.count(anchor) == 1, s.count(anchor)
new_label = (
    ',\n                "2026-12-13": "2026-12-13 · 无新稿（周日状态日）：12-12 周六 / 12-13 周日均为 arXiv '
    "`skipDays` 周末节律，且周日公告组按 00:00 UTC = 08:00 北京时间释放、晚于本次 02:30 运行约 5.5 小时；listing 7/7 最新公告日"
    "仍为 2026-12-11（601 槽位：CV 208 / GR 11 / HC 18 / MM 3 / RO 94 / AI 260 / IV 7，逐分类 declared=got），"
    "NEW_DAYS 12-12 / 12-13 均 declared=None / got=0；缓存穿透 recent?cb=1213a + pastweek 7/7 + 跨学科 math.AP / cs.CL / "
    "physics.optics 均 12-11；API 双主机 200、published 前沿 2026-12-10、submittedDate 12-12 与 12-13（cs.CV、cs.AI）"
    "total 全 0；RSS OK_CATS=7/7、WROTE=13 —— 6 分类 0 条目，cs.AI 403 条与上批 741 条比对 cur_only=0 判陈旧 feed"
    "（pubDate 全为 Sat, 12 Dec 2026 00:00:00 -0500）；abs 抽检 2612.16144 返回 200 含 Abstract；"
    "12-11 组复采 601 槽位 / 485 唯一，未入馆 433 = 485 − 52，全部落在 12-12 处置集合（newday_1212 / xr_pool_1212 / "
    "nonxr_1212 / old_replace_1212），摘要覆盖 433/433 = 1.0000、摘要级 KW 命中 35 篇全部已处置 → 0 漏网免 backfill；"
    "门① / 门② 不适用（0 候选；上批 symmetric 0.385 / legacy 0.294、watch 0 对、6 个 L1）；门③ 现算 4.537"
    "（窗口 [2026-11-13, 2026-12-13)、1,133 条入窗、无本批追加批），today_max/margin=null → 不授 S（与上批同值属巧合："
    "出窗 11-12 与入窗 12-12 批 52 条均未改变 Top10 集合）；registry 维持 2,040 / 笔记 1,598 / daily 104）。\""
)
s = s.replace(anchor, "registry 2,040 / 笔记 1,598 / daily 103）\"" + new_label + "}")
io.open(P, "w", encoding="utf-8").write(s)
print("patched, 2026-12-13 label count:", s.count('"2026-12-13"'))
