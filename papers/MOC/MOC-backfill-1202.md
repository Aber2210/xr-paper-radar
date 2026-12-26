# MOC · backfill-1202

> 旧稿 `replace` 再公告 **5 篇**，按诚实口径单独编号，不参与当日重磅日判定、最高记 A；首发 2026-12-01 ~ 2026-12-01。

## 本批论文（按加权降序）

| # | 论文 | 赛道 | 总分 | 等级 | 证据 | 笔记 |
|---|---|---|---|---|---|---|
| 1 | 人体与场景同一世界重建 | 化身与人体 | 3.70 | A | FULL | [→](../notes/2606.27720__scene-and-human-in-one-world-reconstruction-in-a-fee.md) |
| 2 | 高斯场景部件级指代分割 | 感知与认知 | 3.70 | A | FULL | [→](../notes/2610.37098__splatscout-query-driven-part-level-referring-segment.md) |
| 3 | 四维锚定长多视角视频生成 | 内容生成 | 3.55 | B | FULL | [→](../notes/2607.05376__mv-forcing-long-multi-view-video-generation-via-4d-g.md) |
| 4 | RAW 域穿烟高斯泼溅 | 神经渲染 | 3.50 | B | FULL | [→](../notes/2609.06017__fujinsplat-seeing-through-smoke-with-raw-domain-nove.md) |
| 5 | AR 就地几何采集与重组 | 空间计算与UI | 3.28 | B | FULL | [→](../notes/2605.09620__mixr-harvesting-and-recomposing-geometry-from-real-w.md) |

## 批次要点

- **人体与场景同一世界重建**（2606.27720，3.70 A）：以人体作米制标尺联合解出场景尺度，HS-V 降至 0.030。
- **高斯场景部件级指代分割**（2610.37098，3.70 A）：闭环感知让 VLM 控制观察与分割，mIoU 0.538 近基线两倍。
- **四维锚定长多视角视频生成**（2607.05376，3.55 B）：时间×视角双自回归加 4D 几何桥，162 帧 Mat.Pix 提升 88%。
- **RAW 域穿烟高斯泼溅**（2609.06017，3.50 B）：RAW 分离烟与 ISP，均值 18.42 dB，超基线 2.57 dB。
- **AR 就地几何采集与重组**（2605.09620，3.28 B）：空间排布作硬约束，TLX 2.50 对 3.56，12/12 偏好。
