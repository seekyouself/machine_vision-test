"""Convert rendered EXRs into web plates: graded colour (JPEG) and 16-bit inverse depth (PNG, R=high G=low).

    python make_plates.py <render_dir> <web_assets_dir> <camera>...
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from grade import grade, load, look

NEAR = 0.5
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for cam in sys.argv[3:]:
    rgb, depth = load(str(src / f"{cam}.exr"))
    Image.fromarray(grade(rgb, depth, **look(cam))).save(dst / f"{cam}.jpg", quality=88)
    inv = np.clip(NEAR / np.maximum(depth, NEAR), 0, 1)
    q = np.round(inv * 65535).astype(np.uint16)
    Image.fromarray(np.dstack([q >> 8, q & 255, np.zeros_like(q)]).astype(np.uint8)).save(dst / f"{cam}_depth.png", optimize=True)
    info = json.loads((src / f"{cam}.json").read_text())
    (dst / f"{cam}.json").write_text(json.dumps({"matrix": info["matrix_world"], "fovX": info["fov_x_deg"], "size": info["size"], "near": NEAR}))
    print(cam, depth.min(), np.median(depth))
