# -*- coding: utf-8 -*-
"""把 AAU RainSnow 的 RGB COCO 标注安全转换为 YOLO 检测数据集。"""

from collections import defaultdict
from pathlib import Path
import json
import shutil


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATASET_ROOT = PROJECT_DIR / "videos" / "aau_rainsnow" / "aaurainsnow"
ANNOTATION_FILE = DATASET_ROOT / "aauRainSnow-rgb.json"
OUTPUT_ROOT = PROJECT_DIR / "datasets" / "aau_weather_vehicle"

# 原始 COCO 类别编号 -> 自定义 YOLO 类别编号。
CLASS_MAP = {
    3: 0,  # car
    6: 1,  # bus
    8: 2,  # truck
    4: 3,  # motorbike -> motorcycle
}
CLASS_NAMES = ["car", "bus", "truck", "motorcycle"]

# 按路口划分，避免同一个路口的相似画面同时出现在训练和测试中。
SPLIT_BY_SCENE = {
    "train": {"Egensevej", "Hadsundvej", "Hasserisvej", "Hobrovej"},
    "val": {"Hjorringvej", "Ostre"},
    "test": {"Ringvej"},
}


def choose_split(file_name: str) -> str | None:
    """根据 JSON 中的相对路径判断数据集划分。"""
    scene = Path(file_name).parts[0]
    for split, scenes in SPLIT_BY_SCENE.items():
        if scene in scenes:
            return split
    return None


def clip_bbox(bbox, width: int, height: int):
    """裁剪边界框到图片范围，返回 x1,y1,x2,y2；无效框返回 None。"""
    x, y, w, h = map(float, bbox)
    if w <= 0 or h <= 0:
        return None
    x1 = max(0.0, min(float(width), x))
    y1 = max(0.0, min(float(height), y))
    x2 = max(0.0, min(float(width), x + w))
    y2 = max(0.0, min(float(height), y + h))
    if x2 <= x1 or y2 <= y1:
        return None
    return x1, y1, x2, y2


def to_yolo_line(category_id: int, bbox, width: int, height: int):
    clipped = clip_bbox(bbox, width, height)
    if clipped is None or category_id not in CLASS_MAP:
        return None
    x1, y1, x2, y2 = clipped
    center_x = ((x1 + x2) / 2) / width
    center_y = ((y1 + y2) / 2) / height
    box_width = (x2 - x1) / width
    box_height = (y2 - y1) / height
    class_id = CLASS_MAP[category_id]
    return f"{class_id} {center_x:.6f} {center_y:.6f} {box_width:.6f} {box_height:.6f}"


def main():
    if not ANNOTATION_FILE.exists():
        raise FileNotFoundError(f"找不到标注文件：{ANNOTATION_FILE}")

    data = json.loads(ANNOTATION_FILE.read_text(encoding="utf-8"))
    image_by_id = {image["id"]: image for image in data["images"]}
    annotations_by_image = defaultdict(list)
    for annotation in data["annotations"]:
        annotations_by_image[annotation["image_id"]].append(annotation)

    stats = {split: {"images": 0, "labels": 0, "skipped": 0}
             for split in SPLIT_BY_SCENE}

    for image in data["images"]:
        split = choose_split(image["file_name"])
        if split is None:
            continue

        image_path = DATASET_ROOT / Path(image["file_name"])
        if not image_path.exists():
            print(f"跳过缺失图片：{image_path}")
            stats[split]["skipped"] += 1
            continue

        lines = []
        for annotation in annotations_by_image.get(image["id"], []):
            line = to_yolo_line(
                annotation["category_id"],
                annotation["bbox"],
                int(image["width"]),
                int(image["height"]),
            )
            if line is not None:
                lines.append(line)

        # 默认不加入没有有效车辆框的图片，避免官方漏标图片污染训练集。
        if not lines:
            stats[split]["skipped"] += 1
            continue

        relative_name = Path(image["file_name"])
        safe_stem = "__".join(relative_name.with_suffix("").parts)
        output_image = OUTPUT_ROOT / "images" / split / f"{safe_stem}.png"
        output_label = OUTPUT_ROOT / "labels" / split / f"{safe_stem}.txt"
        output_image.parent.mkdir(parents=True, exist_ok=True)
        output_label.parent.mkdir(parents=True, exist_ok=True)

        shutil.copy2(image_path, output_image)
        output_label.write_text("\n".join(lines) + "\n", encoding="utf-8")
        stats[split]["images"] += 1
        stats[split]["labels"] += len(lines)

    yaml_text = (
        f"path: {OUTPUT_ROOT.as_posix()}\n"
        "train: images/train\n"
        "val: images/val\n"
        "test: images/test\n\n"
        "names:\n"
        "  0: car\n"
        "  1: bus\n"
        "  2: truck\n"
        "  3: motorcycle\n"
    )
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    (OUTPUT_ROOT / "data.yaml").write_text(yaml_text, encoding="utf-8")

    print(f"转换完成：{OUTPUT_ROOT}")
    for split, values in stats.items():
        print(f"{split}: 图片 {values['images']}，标签 {values['labels']}，跳过 {values['skipped']}")
    print(f"data.yaml：{OUTPUT_ROOT / 'data.yaml'}")


if __name__ == "__main__":
    main()
