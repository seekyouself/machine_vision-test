# -*- coding: utf-8 -*-
"""从恶劣天气视频中按间隔抽取图片，供后续人工标注使用。"""

from pathlib import Path
import argparse
import cv2


PROJECT_DIR = Path(__file__).resolve().parents[1]
VIDEO_DIR = PROJECT_DIR / "videos"
OUTPUT_DIR = PROJECT_DIR / "datasets" / "weather_raw"


def extract_frames(video_path: Path, output_dir: Path, every: int, max_frames: int = 0):
    """从一个视频每隔 every 帧保存一张图片。"""
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"无法打开视频：{video_path}")

    output_dir.mkdir(parents=True, exist_ok=True)
    frame_index = 0
    saved = 0

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        if frame_index % every == 0:
            output_path = output_dir / f"{video_path.stem}_{frame_index:06d}.jpg"
            # Windows 下 OpenCV 的 imwrite 可能无法直接处理中文路径。
            # 先编码成 JPG，再由 pathlib 写入文件，兼容中文目录和文件名。
            ok_encode, encoded = cv2.imencode(".jpg", frame)
            if not ok_encode:
                raise RuntimeError(f"图片保存失败：{output_path}")
            output_path.write_bytes(encoded.tobytes())
            saved += 1
            if max_frames > 0 and saved >= max_frames:
                break

        frame_index += 1

    cap.release()
    print(f"{video_path.name}: 读取 {frame_index + 1} 帧，保存 {saved} 张")


def main():
    parser = argparse.ArgumentParser(description="恶劣天气视频抽帧工具")
    parser.add_argument("--every", type=int, default=30,
                        help="每隔多少帧保存一张，默认30")
    parser.add_argument("--max-frames", type=int, default=0,
                        help="每个视频最多保存多少张，0表示不限制")
    args = parser.parse_args()

    if args.every <= 0:
        parser.error("--every 必须是正整数")
    if args.max_frames < 0:
        parser.error("--max-frames 不能小于0")

    videos = {
        "rain": VIDEO_DIR / "雨天.mp4",
        "fog": VIDEO_DIR / "雾天.mp4",
        "snow": VIDEO_DIR / "雪天单车道.mp4",
    }

    for weather, video_path in videos.items():
        if not video_path.exists():
            print(f"跳过不存在的视频：{video_path}")
            continue
        extract_frames(video_path, OUTPUT_DIR / weather,
                       args.every, args.max_frames)

    print(f"抽帧完成，图片目录：{OUTPUT_DIR}")


if __name__ == "__main__":
    main()
