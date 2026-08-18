import os
from pathlib import Path

# Keep Ultralytics' writable settings inside this project on locked-down Windows setups.
ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("YOLO_CONFIG_DIR", str(ROOT / ".ultralytics"))
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".matplotlib"))

from ultralytics import YOLO


MODEL = ROOT / "model" / "yolov8n.pt"
DATA = ROOT / "datasets" / "aau_weather_vehicle" / "data.yaml"

if __name__ == "__main__":
    model = YOLO(str(MODEL))
    model.train(
        data=str(DATA),
        epochs=50,
        imgsz=640,
        batch=8,
        project=str(ROOT / "runs"),
        name="aau_weather_yolov8n-3060-car",
        pretrained=True,
        patience=15,
        device=0,
        workers=4,
        single_cls=True,
    )
