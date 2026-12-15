import io

P = "reports/XR-Daily-Report-2026-12-16.md"
s = io.open(P, encoding="utf-8").read()
old = "> 口径（2026-12-15 起生效）：渠道①（WorkBuddy 站点托管）已停用，不再调用、不再测 403、不记挂账；发布渠道固定为**渠道②（GitHub Pages）+ 渠道③（资料库 Page，复用同一 node）**，两端均推送并核验通过才算「发布完成」。"
new = "> 口径（2026-12-15 起生效）：渠道①（WorkBuddy 站点托管）已停用（用户决定）；发布渠道固定为**渠道②（GitHub Pages）+ 渠道③（资料库 Page，复用同一 node）**，两端均推送并核验通过才算「发布完成」。"
assert old in s
s = s.replace(old, new)
io.open(P, "w", encoding="utf-8").write(s)

P2 = "papers/daily/2026-12-16/run_log.md"
t = io.open(P2, encoding="utf-8").read()
old2 = "- 前端重建、发布与渠道核验由后续步骤执行（本脚本不触碰前端、不发布）。"
assert old2 in t
new2 = (
    "- **发布核验（主会话回填）**：`build_frontend.py` verified 2169/1708/108 + `BATCH_LABELS` 补 2026-12-16 / backfill-1216；内联 script `node --check` OK；"
    "`smoke_hub.mjs` 端口 9621 **PASS**（DATA=DISK、lastThree 含 12-16、零页面异常）；`check_release.py` **PASS**（28 批）。\n"
    "- 渠道②（GitHub Pages）：commit `ff9b23d` → 增量 162 blob（未变 4,203、删除 0）→ main `02088d6a` → deploy run `49623064170` success → "
    "线上 206 / 10,893,592 bytes / DATA 2169-1708-108 / 12-16 卡 81；CI 构建改写 `meta.generated`，归一化后 md5 `32969f59…` 与本地判等。\n"
    "- 渠道③（资料库 Page）：复用 node `0eBD76vDhz62bdyUlDMgqj` 覆盖导入 + 发布 → 链接 200、产物 10,895,596 bytes（平台注入 +2,004）、"
    "DATA 段 6,629,033 相同且 JSON 判等 True。\n"
    "- 后续文档推送（`c66ac03` → `6d759f40` run `49623854289`、`502e7193` run `49624189170`）均 success，页面内容不变。"
)
t = t.replace(old2, new2)
io.open(P2, "w", encoding="utf-8").write(t)
print("ok")
