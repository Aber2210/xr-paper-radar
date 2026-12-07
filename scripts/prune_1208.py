# -*- coding: utf-8 -*-
"""2026-12-08 人工剔除非 XR 候选（标题级扩展词误命中为主），产出 keep / drop 清单。"""
import json

p = json.load(open("data/xr_pool_1208.json", encoding="utf-8"))

DROP = {
    "2612.06344": "数学 PDE（Walk on Gaussian Level Sets），非图形学",
    "2612.06487": "机器人手指力矩标定，非 XR 触觉渲染",
    "2612.06501": "病理学细胞嵌入",
    "2612.06583": "自动驾驶 CARLA 异常检测基准",
    "2612.06676": "MLLM 视觉表征分析，非空间计算",
    "2612.06768": "扩散语言模型 RL 后训练",
    "2612.06770": "特征上采样算子",
    "2612.06913": "线性注意力理论",
    "2612.06923": "人形机器人全身运动操作",
    "2612.06937": "消化道内镜仿真（医学）",
    "2612.06941": "VLA 失败检测",
    "2612.07005": "解码器深度循环推理加速",
    "2612.07070": "空间转录组预测",
    "2612.07083": "EEG 听觉空间注意解码",
    "2612.07130": "CT 合成（医学）",
    "2612.07141": "航天器 6D 位姿",
    "2612.07278": "LiDAR 驾驶场景重建",
    "2612.07356": "在轨目标抓取环检测",
    "2612.07406": "纤毛磁触觉传感器（机器人纹理识别）",
    "2612.07446": "空间自适应卷积自编码器",
    "2612.07450": "VLA token 路由",
    "2612.07484": "儿童绘画生成",
    "2612.07612": "流式视频助手",
    "2612.07646": "少比特视频复原",
    "2612.07707": "野山参鉴定",
    "2612.07716": "LiDAR 未知目标分割（驾驶）",
    "2612.07820": "控制障碍函数",
    "2612.07856": "手写字符数据集",
    "2612.07930": "航拍多目标跟踪",
    "2612.07931": "果实位姿估计",
    "2612.07938": "AI 免责声明措辞的用户研究（非 XR）",
    "2612.07985": "立体视觉机器人操作",
    "2612.06916": "零样本视频复原（场景建模正则）",
}

missing = [k for k in DROP if k not in p]
assert not missing, missing
keep = {k: v for k, v in p.items() if k not in DROP}
print("pool", len(p), "drop", len(DROP), "keep", len(keep))
json.dump(keep, open("data/xr_pool_1208_keep.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({k: dict(p[k], drop_reason=DROP[k]) for k in DROP},
          open("data/xr_drop_1208.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(",".join(sorted(keep)))
