# -*- coding: utf-8 -*-
"""生成 12-12 残差复核判定：非 XR 401 条逐条判定，verdict=0 为默认，标出 16 条疑似应收录。

判定依据：data/residual_1212/batch_*.txt 的标题 + 摘要前两句（逐批通读，未读全文）。
"""
import json, io

ADOPT = {
    13: ("评测与数据", "多相机同步采集 + 标定 + 3D 人体步态的可复现框架，属采集基准类"),
    68: ("三维表征与渲染", "Latent Attention Models：从视频学几何/运动表征且与外观解耦，几何基础模型"),
    113: ("评测与数据", "SCALE3D：整层室内激光扫描 + 建筑真值数据集，超房间尺度 3D 场景基准"),
    119: ("化身与人体", "审问动作表征是否真捕获运动（区分主体运动学 / 相机自运动 / 场景几何），动作迁移"),
    191: ("空间感知与建图定位", "OmniSG：全模态场景图解析器，带接地持久实例"),
    208: ("空间感知与建图定位", "RayCal：从野外视频标定任意中心相机 ray map（含强畸变），XR 相机标定"),
    213: ("生成与世界模型", "PhysCoder：单目视频转物理接地仿真（Real2Sim），估计几何/位姿/相机/物理属性"),
    244: ("感知与认知", "VLM 空间推理基准：部分中心推理与跨视角正确性、参考系判断"),
    267: ("三维表征与渲染", "Grog3D：稀疏视角完整场景 3D 接地生成（补洞 + 推断不可见几何）"),
    284: ("生成与世界模型", "Planopolis：单张布局生成写实 3D 城市世界，保布局的几何生成"),
    311: ("生成与世界模型", "PhysDuo：组合式神经刚体点云仿真器，自接触 + 成对接触动力学"),
    324: ("化身与人体", "KEEPSIGN：遮挡与模糊下保留手形与面部线索的 3D 手语动作"),
    353: ("生成与世界模型", "DONK：多玩家世界模型，共享环境一致视角 + 各玩家动作后果"),
    374: ("器件触觉与系统", "EfficientStream：面向手机/智能眼镜的实时流式视频理解"),
    376: ("化身与人体", "UpMimic：异构动捕/视频/生成动作在同一人体上的物理接地与重定向"),
    397: ("空间感知与建图定位", "MAGE：智能体式度量几何估计，用「偶然标尺」恢复绝对尺度"),
}


def main():
    nonxr = json.load(io.open("data/nonxr_1212.json", encoding="utf-8"))
    index = {e["n"]: e["id"] for e in json.load(io.open("data/residual_1212/index.json", encoding="utf-8"))}
    lines = []
    for n in sorted(index):
        if n in ADOPT:
            tr, why = ADOPT[n]
            lines.append(json.dumps({"n": n, "verdict": 1, "track": tr, "why": why}, ensure_ascii=False))
        else:
            lines.append(json.dumps({"n": n, "verdict": 0}, ensure_ascii=False))
    io.open("data/residual_1212/verdicts.jsonl", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("verdicts", len(lines), "adopt", len(ADOPT), "nonxr", len(nonxr))


if __name__ == "__main__":
    main()
