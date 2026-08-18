"""公平比较官方模型和迁移学习模型，并自动生成 Markdown 报告。

这个脚本不负责训练模型，只负责“测试和比较”已经训练好的模型。
运行后会：

1. 读取测试集图片和 YOLO 格式标签；
2. 分别让官方模型、迁移学习模型进行预测；
3. 计算 Precision、Recall、mAP50、mAP50-95；
4. 保存少量预测示例图片；
5. 生成 runs/model_comparison/comparison_report.md。

特别说明：官方 YOLO 模型使用 COCO 类别编号，而本项目数据集使用自己的
类别编号，因此脚本会先筛选官方模型中的车辆类别，再统一按“车辆/car”评估。
"""

import os
from datetime import datetime
from pathlib import Path

os.environ.setdefault("YOLO_CONFIG_DIR", str(Path(__file__).resolve().parents[1] / ".ultralytics"))
os.environ.setdefault("MPLCONFIGDIR", str(Path(__file__).resolve().parents[1] / ".matplotlib"))

import numpy as np
from PIL import Image
from ultralytics import YOLO


# 项目根目录。当前文件位于 tools/compare_models.py，parents[1] 就是项目根目录。
ROOT = Path(__file__).resolve().parents[1]

# 数据集目录，以及测试图片和测试标签目录。
DATASET = ROOT / "datasets" / "aau_weather_vehicle"
IMAGES = DATASET / "images" / "test"
LABELS = DATASET / "labels" / "test"

# 官方模型路径。
OFFICIAL = ROOT / "model" / "yolov8n.pt"

# 新的单类别模型路径。single_cls=True 的新训练完成后，优先使用它。
TRANSFER = ROOT / "runs" / "aau_weather_yolov8n-3060-car" / "weights" / "best.pt"

# 如果新的单类别模型还不存在，就暂时使用之前的四类别模型。
FALLBACK = ROOT / "runs" / "aau_weather_yolov8n-3060-4" / "weights" / "best.pt"

# 对比结果输出目录。
OUT = ROOT / "runs" / "model_comparison"

# 官方 COCO 模型中的车辆类别编号：
# 2 = car，3 = motorcycle，5 = bus，7 = truck。
# 官方模型的其他类别，例如 person、bicycle，不参与本次车辆评估。
OFFICIAL_VEHICLE_IDS = {2, 3, 5, 7}


# =============================================================================
# 通用配置区：换项目时通常只改下面这 6 个路径。
# 代码默认使用 Ultralytics 标准 YOLO 目录结构，但图片目录和标签目录
# 也可以直接填写成任意实际存在的目录，不要求项目名称相同。
# =============================================================================

# 数据集 YAML，仅用于在报告中记录数据集来源。
DATA_YAML = Path(r"datasets/aau_weather_vehicle/data.yaml")

# 测试图片目录和对应的 YOLO 标签目录。
IMAGES = Path(r"datasets/aau_weather_vehicle/images/test")
LABELS = Path(r"datasets/aau_weather_vehicle/labels/test")

# 官方模型和迁移学习模型权重。
OFFICIAL = Path(r"model/yolov8n.pt")
# 当前已有的迁移学习模型。新的单类别模型训练完成后，把这一行改成
# runs/aau_weather_yolov8n-3060-car/weights/best.pt 即可。
TRANSFER = Path(r"runs/aau_weather_yolov8n-3060-4/weights/best.pt")

# 结果输出目录。
OUT = Path(r"runs/model_comparison")

# 下面两个配置不是路径：
# 官方 COCO 模型中 2=car、3=motorcycle、5=bus、7=truck。
# 如果官方模型不是 COCO 模型，请按它自己的类别编号修改这个集合。
OFFICIAL_VEHICLE_IDS = {2, 3, 5, 7}

# 允许用户从任意目录运行脚本：相对路径相对于当前 PowerShell 目录。
DATA_YAML = DATA_YAML.expanduser().resolve()
IMAGES = IMAGES.expanduser().resolve()
LABELS = LABELS.expanduser().resolve()
OFFICIAL = OFFICIAL.expanduser().resolve()
TRANSFER = TRANSFER.expanduser().resolve()
OUT = OUT.expanduser().resolve()
FALLBACK = TRANSFER
OUT.mkdir(parents=True, exist_ok=True)


def iou(a, b):
    """计算两个矩形框的 IoU（交并比）。

    IoU = 两个框的交集面积 / 两个框的并集面积。
    当 IoU >= 0.5 时，本脚本认为预测框正确匹配了真实框。

    a、b 的格式都是：[x1, y1, x2, y2]。
    """
    x1, y1 = np.maximum(a[:2], b[:2])
    x2, y2 = np.minimum(a[2:], b[2:])
    inter = max(0, x2 - x1) * max(0, y2 - y1)
    area_a = max(0, a[2] - a[0]) * max(0, a[3] - a[1])
    area_b = max(0, b[2] - b[0]) * max(0, b[3] - b[1])
    return inter / max(area_a + area_b - inter, 1e-9)


def load_gt(label_path, width, height):
    """读取一张图片的 YOLO 标签，并转换成像素坐标框。

    YOLO 标签格式是：
        class_id center_x center_y width height

    其中坐标都是相对于图片宽高的 0~1 比例。本函数把它转换成：
        [左上角x, 左上角y, 右下角x, 右下角y]

    由于本次比较把所有车辆都当成一个类别，所以这里不使用 class_id，
    只保留目标框的位置。
    """
    boxes = []
    if not label_path.exists():
        return boxes
    for line in label_path.read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) != 5:
            continue
        _, cx, cy, w, h = map(float, parts)
        boxes.append(np.array([(cx - w / 2) * width, (cy - h / 2) * height,
                               (cx + w / 2) * width, (cy + h / 2) * height]))
    return boxes


def evaluate(label, model_path, official=False):
    """使用一个模型评估整个测试集。

    参数：
        label: 结果名称，例如 official 或 transfer。
        model_path: 模型权重路径。
        official: 是否为官方 COCO 模型。官方模型需要过滤非车辆类别。

    返回一个字典，里面保存该模型的总体指标。
    """
    model = YOLO(str(model_path))
    detections = []
    total_gt = 0
    # 读取测试集中的所有文件。实际项目中测试目录应只放图片。
    image_paths = sorted(IMAGES.glob("*"))
    for index, image_path in enumerate(image_paths):
        width, height = Image.open(image_path).size
        gt = load_gt(LABELS / f"{image_path.stem}.txt", width, height)
        total_gt += len(gt)
        # conf=0.001 是为了保留低置信度预测，便于计算完整 PR 曲线和 AP。
        # 最终实际使用时，报告中的 Precision/Recall 会再按 conf=0.25 统计。
        kwargs = {"source": str(image_path), "imgsz": 640, "conf": 0.001,
                  "iou": 0.7, "device": 0, "verbose": False,
                  "save": index < 12, "project": str(OUT / "predictions"),
                  "name": label, "exist_ok": True}
        result = model.predict(**kwargs)[0]
        for box, conf, cls in zip(result.boxes.xyxy.cpu().numpy(),
                                   result.boxes.conf.cpu().numpy(),
                                   result.boxes.cls.cpu().numpy().astype(int)):
            # 官方模型只保留 car、motorcycle、bus、truck；person 等类别直接忽略。
            if official and cls not in OFFICIAL_VEHICLE_IDS:
                continue
            detections.append((str(image_path), float(conf), box, gt))

    def ap_at(threshold):
        """计算指定 IoU 阈值下的 AP。

        先按置信度从高到低排列预测，然后逐个判断 TP/FP，形成 Precision-Recall
        曲线，再用 101 个 Recall 采样点计算面积。threshold=0.5 对应 mAP50。
        """
        ordered = sorted(detections, key=lambda x: x[1], reverse=True)
        used = {}
        tp, fp = [], []
        for image, _, box, gt in ordered:
            matches = [iou(box, g) for g in gt]
            best = int(np.argmax(matches)) if matches else -1
            if best >= 0 and matches[best] >= threshold and (image, best) not in used:
                used[(image, best)] = True
                tp.append(1)
                fp.append(0)
            else:
                tp.append(0)
                fp.append(1)
        if not tp or total_gt == 0:
            return 0.0
        precision = np.cumsum(tp) / np.maximum(np.cumsum(tp) + np.cumsum(fp), 1)
        recall = np.cumsum(tp) / total_gt
        recall_points = np.linspace(0, 1, 101)
        return float(np.mean(np.interp(recall_points, np.r_[0, recall], np.r_[1, precision])))

    def pr_at(conf=0.25, threshold=0.5):
        """在固定置信度和 IoU 阈值下计算 Precision、Recall。

        conf=0.25：低于 0.25 的预测不参与统计。
        threshold=0.5：预测框与真实框 IoU 至少为 0.5 才算正确。
        """
        filtered = [d for d in detections if d[1] >= conf]
        used, tp, fp = set(), 0, 0
        for image, _, box, gt in filtered:
            matches = [iou(box, g) for g in gt]
            best = int(np.argmax(matches)) if matches else -1
            if best >= 0 and matches[best] >= threshold and (image, best) not in used:
                used.add((image, best)); tp += 1
            else:
                fp += 1
        fn = total_gt - tp
        return tp / max(tp + fp, 1), tp / max(tp + fn, 1)

    p, r = pr_at()
    return {"label": label, "model": str(model_path), "precision": p, "recall": r,
            "map50": ap_at(0.5), "map5095": float(np.mean([ap_at(x) for x in np.arange(0.5, 1.0, 0.05)])),
            "images": len(image_paths), "instances": total_gt}


def write_report(rows):
    """把两个模型的指标写成 Markdown 报告。

    rows[0] 是官方模型结果，rows[1] 是迁移学习模型结果。
    同时计算“迁移学习模型 - 官方模型”的指标差值，方便判断迁移学习是否有效。
    """
    official, transfer = rows
    def f(x): return f"{x:.4f}"
    delta = [transfer[k] - official[k] for k in ("precision", "recall", "map50", "map5095")]
    text = f"""# 官方模型与迁移学习模型对比报告

生成时间：{datetime.now():%Y-%m-%d %H:%M:%S}

## 测试条件

- 测试集：`datasets/aau_weather_vehicle/images/test`
- 测试图片：{official['images']} 张
- 真实车辆目标：{official['instances']} 个
- 图片尺寸：640×640，GPU：`device=0`
- 置信度阈值：0.25，IoU 匹配阈值：0.5
- 官方模型只保留 COCO 的 motorcycle/car/bus/truck，再统一按“车辆”计算

## 模型

| 模型 | 权重 |
|---|---|
| 官方模型 | `{official['model']}` |
| 迁移学习模型 | `{transfer['model']}` |

## 指标对比

| 模型 | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|
| 官方模型 | {f(official['precision'])} | {f(official['recall'])} | {f(official['map50'])} | {f(official['map5095'])} |
| 迁移学习模型 | {f(transfer['precision'])} | {f(transfer['recall'])} | {f(transfer['map50'])} | {f(transfer['map5095'])} |
| 迁移学习模型 - 官方模型 | {f(delta[0])} | {f(delta[1])} | {f(delta[2])} | {f(delta[3])} |

## 结论

重点看 mAP50-95 和 Recall。mAP50-95 更高表示定位更准确，Recall 更高表示漏检更少。最终还应打开两组预测图片，检查雨天、雪天、夜间和远距离车辆。

## 结果目录

本报告：`runs/model_comparison/comparison_report.md`

预测示例图：`runs/model_comparison/predictions/official` 和 `runs/model_comparison/predictions/transfer`
"""
    path = OUT / "comparison_report.md"
    path.write_text(text, encoding="utf-8")
    return path


def main():
    """脚本入口：检查模型、选择权重、执行评估并生成报告。"""
    OUT.mkdir(parents=True, exist_ok=True)

    # 新的 single_cls 模型存在时优先使用；否则使用旧的四类别模型，
    # 这样在新模型尚未训练完成时也可以先测试脚本。
    transfer = TRANSFER if TRANSFER.exists() else FALLBACK
    if not OFFICIAL.exists() or not transfer.exists():
        raise FileNotFoundError("请确认官方模型和迁移学习 best.pt 均存在。")
    # official=True 会筛选 COCO 车辆类别；迁移学习模型默认所有预测都是车辆。
    rows = [evaluate("official", OFFICIAL, official=True), evaluate("transfer", transfer)]
    report = write_report(rows)
    print(f"Comparison finished. Report: {report}")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
