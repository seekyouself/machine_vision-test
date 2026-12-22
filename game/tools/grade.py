"""Turn a raw EXR render into the final plate: fog, bloom, film curve, grade, grain.

    python grade.py <render.exr> <out.png>
"""
import sys
from pathlib import Path

import numpy as np
import OpenEXR
from PIL import Image
from scipy.ndimage import gaussian_filter


def load(path):
    ch = {n: c for part in OpenEXR.File(path, separate_channels=True).parts for n, c in part.channels.items()}
    pick = lambda end: next(c.pixels for n, c in ch.items() if n.endswith(end))
    rgb = np.stack([pick(f"Combined.{c}") for c in "RGB"], -1).astype(np.float32)
    depth = next(c.pixels for n, c in ch.items() if "Depth" in n).astype(np.float32)
    return rgb, depth


def blur(img, sigma):
    return np.stack([gaussian_filter(img[..., i], sigma, mode="nearest", truncate=3) for i in range(3)], -1)


def grade(rgb, depth, exposure=1.5, fog=0.011):
    h, w = depth.shape
    k = w / 1920
    lights = np.minimum(rgb, 6.0)
    near, mid, far = blur(lights, 6 * k), blur(lights, 28 * k), blur(lights, 110 * k)
    d = np.minimum(depth, 60)
    f = (1 - np.exp(-fog * np.maximum(d - 3, 0)))[..., None]
    haze = np.array([0.020, 0.028, 0.036]) + 0.50 * far + 0.15 * mid
    img = rgb * (1 - f) + haze * f
    img += 0.06 * near + 0.045 * mid + 0.035 * far
    img *= exposure
    lum = img @ np.array([0.2126, 0.7152, 0.0722])
    img = lum[..., None] + (img - lum[..., None]) * 0.88
    img = np.maximum(img, 0)
    img = (img * (2.51 * img + 0.03)) / (img * (2.43 * img + 0.59) + 0.14)
    lum = np.clip(img @ np.array([0.2126, 0.7152, 0.0722]), 0, 1)[..., None]
    img += (1 - lum) ** 3 * np.array([-0.002, 0.004, 0.009]) + lum * np.array([0.010, 0.003, -0.012])
    y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]
    img *= (1 - 0.32 * np.clip((x ** 2 + y ** 2) / 2, 0, 1) ** 1.3)[..., None]
    img = np.clip(img, 0, 1) ** (1 / 2.2)
    img += np.random.default_rng(1).normal(0, 0.010, (h, w, 1))
    return (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)


INDOOR = dict(exposure=2.1, fog=0.022)


def look(cam):
    """Grade settings for a camera name: interiors sit under a heavier haze and a longer exposure."""
    return INDOOR if cam.startswith(("office", "hall", "storage", "hotel")) else {}


if __name__ == "__main__":
    Image.fromarray(grade(*load(sys.argv[1]), **look(Path(sys.argv[1]).stem))).save(sys.argv[2])
