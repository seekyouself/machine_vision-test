# -*- coding: utf-8 -*-
"""把 YOLO 标签画回图片，生成标注检查预览图。"""

from pathlib import Path
from PIL import Image, ImageDraw

# ============================================================
# 只需要修改下面三个路径
# ============================================================
IMAGE_DIR = Path(r"C:\seek\folder\machine_vision\项目\车辆检测\datasets\aau_weather_vehicle\images\val")     #图片路径
LABEL_DIR = Path(r"C:\seek\folder\machine_vision\项目\车辆检测\datasets\aau_weather_vehicle\labels\val")     #标签路径
OUTPUT_DIR = Path(r"C:\seek\folder\machine_vision\项目\车辆检测\datasets\aau_weather_vehicle\output")   #输出路径


def main():
    image_dir = IMAGE_DIR
    label_dir = LABEL_DIR
    output_dir = OUTPUT_DIR

    if not image_dir.exists():
        raise FileNotFoundError(f"图片目录不存在：{image_dir}")
    if not label_dir.exists():
        raise FileNotFoundError(f"标签目录不存在：{label_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)
    image_exts = {".jpg", ".jpeg", ".png", ".bmp"}
    count = 0

    for image_path in sorted(image_dir.iterdir()):
        if image_path.suffix.lower() not in image_exts:
            continue
        label_path = label_dir / f"{image_path.stem}.txt"
        if not label_path.exists():
            print(f"跳过无标签图片：{image_path.name}")
            continue

        image = Image.open(image_path).convert("RGB")
        draw = ImageDraw.Draw(image)
        width, height = image.size

        for line_no, line in enumerate(label_path.read_text(encoding="utf-8").splitlines(), 1):
            values = line.split()
            if len(values) != 5:
                print(f"格式错误：{label_path.name} 第{line_no}行")
                continue
            class_id, cx, cy, box_w, box_h = values
            cx, cy, box_w, box_h = map(float, (cx, cy, box_w, box_h))
            x1 = int((cx - box_w / 2) * width)
            y1 = int((cy - box_h / 2) * height)
            x2 = int((cx + box_w / 2) * width)
            y2 = int((cy + box_h / 2) * height)
            draw.rectangle((x1, y1, x2, y2), outline="red", width=3)
            draw.text((x1, max(0, y1 - 18)), f"class {class_id}", fill="red")

        image.save(output_dir / image_path.name)
        count += 1

    print(f"预览完成：{count}张")
    print(f"输出目录：{output_dir}")


if __name__ == "__main__":
    main()
