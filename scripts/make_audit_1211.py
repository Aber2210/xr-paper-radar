"""由 audit_listing_1210.py 派生 12-11 版本（只改 PREV_DAY / NEW_DAYS / 输出文件名 / 注释）。"""
import re

s = open('scripts/audit_listing_1210.py', encoding='utf-8').read()
s = s.replace('2026-12-10 对账', '2026-12-11 对账')
s = s.replace('PREV_DAY = "2026-12-08"', 'PREV_DAY = "2026-12-09"')
s = s.replace('NEW_DAYS = ["2026-12-09", "2026-12-10"]', 'NEW_DAYS = ["2026-12-10", "2026-12-11"]')
s = s.replace('12-08 运行已处理 12-08（周二）公告组（1,494 槽位 / 1,223 唯一，入馆 103 篇，registry 1861）',
              '12-10 运行已处理 12-09（周三）公告组（712 槽位 / 597 唯一，入馆 67 篇，registry 1928）')
s = s.replace('本日（周四 02:30）复核 12-08 组 0 漏网，并采集 12-09 / 12-10 两个可能的公告组',
              '本日（周五 02:30）复核 12-09 组 0 漏网，并采集 12-10 / 12-11 两个可能的公告组')
s = s.replace('12-09（周三）公告组于 00:00 UTC = 08:00 北京时间 12-09 释放，早于本次运行 → 应可见；',
              '12-10（周四）公告组于 00:00 UTC = 08:00 北京时间 12-10 释放，早于本次运行 → 应可见；')
s = s.replace('12-10 组按 08:00 北京时间释放，晚于本次 02:30 → 可能 declared=None。',
              '12-11 组按 08:00 北京时间释放，晚于本次 02:30 → 可能 declared=None。')
for a, b in [('audit_1210_', 'audit_1211_'), ('newday_1210', 'newday_1211'),
             ('missed_prev_1210', 'missed_prev_1211'), ('missed_new_1210', 'missed_new_1211')]:
    s = s.replace(a, b)
open('scripts/audit_listing_1211.py', 'w', encoding='utf-8').write(s)

import ast
ast.parse(s)
print('written, syntax ok')
for line in s.splitlines():
    if 'PREV_DAY =' in line or 'NEW_DAYS =' in line:
        print(line)
