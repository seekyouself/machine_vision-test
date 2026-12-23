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


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def grade(rgb, depth, target=0.15, fog=0.008, sat=1.0, black=0.018, warm=1.0):
    """Exposes for the lit part of the frame and lets the rest fall to black. target: how bright that part ends up; fog: haze per metre; warm: split between cold shadows and warm highlights."""
    luma = np.array([0.2126, 0.7152, 0.0722])
    h, w = depth.shape
    k = w / 1920
    rgb = rgb * np.clip(target / max(np.percentile(rgb @ luma, 88), 1e-4), 0.7, 4.0)
    lights = np.minimum(rgb, 9.0)
    near, mid, far = blur(lights, 5 * k), blur(lights, 26 * k), blur(lights, 120 * k)
    f = (1 - np.exp(-fog * np.maximum(np.minimum(depth, 60) - 4, 0)))[..., None]
    img = rgb * (1 - f) + (np.array([0.006, 0.009, 0.012]) + 0.42 * far + 0.10 * mid) * f + 0.045 * near + 0.05 * mid + 0.035 * far
    lum = (img @ luma)[..., None]
    img = lum + (img - lum) * sat * (0.70 + 0.36 * smooth(0.02, 0.30, lum) - 0.30 * smooth(0.8, 3.0, lum))
    img = np.maximum(img - black, 0)
    img = (img * (2.51 * img + 0.03)) / (img * (2.43 * img + 0.59) + 0.14)
    lum = np.clip(img @ luma, 0, 1)[..., None]
    img = img + (1 - lum) ** 4 * np.array([-0.003, 0.002, 0.007]) * warm + smooth(0.25, 0.9, lum) * np.array([0.012, 0.004, -0.012]) * warm
    y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]
    img = img * (1 - 0.46 * np.clip((x ** 2 * 0.9 + y ** 2 * 1.1) / 2, 0, 1) ** 1.15)[..., None]
    img = np.clip(img, 0, 1) ** (1 / 2.2)
    img = img + (img - blur(img.astype(np.float32), 1.65 * k)) * 0.55
    img = img + np.random.default_rng(1).normal(0, 1, (h, w, 1)) * (0.004 + 0.006 * (1 - lum))
    return (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)


LOOKS = {}                                                      # room (camera name without its number) -> settings for grade()


def look(cam):
    return LOOKS.get(cam.rstrip("0123456789"), {})


if __name__ == "__main__":
    Image.fromarray(grade(*load(sys.argv[1]), **look(Path(sys.argv[1]).stem))).save(sys.argv[2])
