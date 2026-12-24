"""Convert rendered EXRs into web plates: graded colour (WebP) and 13-bit inverse depth (lossless WebP, R=high G=low).

    python make_plates.py <render_dir> <web_assets_dir> <camera>...
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from grade import grade, load, look, wash_of

NEAR = 0.5
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for cam in sys.argv[3:]:
    rgb, depth = load(str(src / f"{cam}.exr"))
    plate = grade(rgb, depth, **look(cam))
    wash = [round(float(v), 3) for v in wash_of(plate[::4, ::4] / 255.0, look(cam).get("wash"))]      # the game tints the characters with the same colour
    Image.fromarray(plate).save(dst / f"{cam}.webp", quality=84, method=6)
    inv = np.clip(NEAR / np.maximum(depth, NEAR), 0, 1)
    q = np.minimum(np.round(inv * 8192) * 8, 65535).astype(np.uint16)                # 13 bits: about a centimetre at ten metres, and half the file
    Image.fromarray(np.dstack([q >> 8, q & 255, np.zeros_like(q)]).astype(np.uint8)).save(dst / f"{cam}_depth.webp", lossless=True, quality=100, method=6)
    info = json.loads((src / f"{cam}.json").read_text())
    (dst / f"{cam}.json").write_text(json.dumps({"matrix": info["matrix_world"], "fovX": info["fov_x_deg"], "size": info["size"], "near": NEAR, "wash": wash}))
    print(cam, depth.min(), np.median(depth))
