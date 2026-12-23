"""Pack rendered interface art and fonts for the web build.

    python make_ui.py <render_dir> <font_dir> <web_dir>

render_dir holds final_ui/ui_{frame,logo,panel,button,buttonon,dialog}.png, items_final/*.webp and doors/*.webp. Rerun after changing any
on-screen text: the Chinese font is cut down to the characters the sources use.
"""
import shutil
import sys
from pathlib import Path

import numpy as np
from fontTools import subset
from PIL import Image, ImageFilter

src, fonts, web = (Path(p) for p in sys.argv[1:4])
A = web / "assets"
(A / "items").mkdir(parents=True, exist_ok=True)
(A / "fonts").mkdir(exist_ok=True)


def sheet(w=1000, h=760, seed=5):
    """Aged paper with a torn, stained edge."""
    r = np.random.default_rng(seed)
    def noise(s):
        a = r.normal(0, 1, (h // s + 3, w // s + 3)).astype(np.float32)
        return np.asarray(Image.fromarray(a).resize((w, h), Image.BICUBIC))
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.minimum.reduce([x, y, w - 1 - x, h - 1 - y]) - 9 + 2.2 * noise(9) + 3.2 * noise(40) + 0.8 * noise(3)
    tone = 0.045 * noise(170) + 0.028 * noise(50) + 0.016 * noise(3) + 0.012 * r.normal(0, 1, (h, w))
    tone -= 0.34 * np.exp(-np.maximum(edge, 0) / 34) + 0.10 * np.exp(-np.maximum(edge, 0) / 130)
    ring = np.hypot(x - w * 0.80, y - h * 0.24)
    tone -= 0.13 * np.exp(-((ring - 74 - 2 * noise(30)) / 4.5) ** 2) * np.clip(0.7 + 0.4 * noise(90), 0, 1)
    tone -= 0.05 * np.exp(-((y - h * 0.5 - 1.5 * noise(120)) / 2.0) ** 2) - 0.03 * np.exp(-((y - h * 0.5 - 4) / 3.0) ** 2)
    rgb = np.clip(np.array([0.80, 0.715, 0.53])[None, None] * (1 + tone[..., None] * np.array([1, 1.12, 1.3])), 0, 1)
    a = np.clip(edge / 1.6, 0, 1)
    return Image.fromarray((np.dstack([rgb, a]) * 255).astype(np.uint8), "RGBA")


sheet().save(A / "paper.webp", quality=80)
if (src / "final_ui/ui_frame.png").exists():
    Image.open(src / "final_ui/ui_frame.png").convert("RGB").save(A / "ui_frame.webp", quality=86, method=5)
    im = Image.open(src / "final_ui/ui_logo.png").convert("RGBA")
    im.crop(im.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox()).save(A / "ui_logo.webp", quality=88, method=5)
if (src / "final_ui/ui_panel.png").exists():
    Image.open(src / "final_ui/ui_panel.png").convert("RGB").save(A / "ui_panel.webp", quality=86, method=5)
    for n, w in (("button", 620), ("buttonon", 620), ("dialog", None)):
        im = Image.open(src / f"final_ui/ui_{n}.png").convert("RGBA")
        im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox())
        (im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if w else im).save(A / f"ui_{n}.webp", quality=88, method=5)
for f in [*(src / "items_final").glob("*.webp")]:
    shutil.copy(f, A / "items" / f.name)
for f in (src / "doors").glob("door_*.webp"):
    shutil.copy(f, A / f.name)
text = "".join(p.read_text() for p in [*(web / "src").glob("*.js"), web / "index.html"]) + "".join(chr(c) for c in range(32, 127)) + "年月日上午下—·…“”‘’，。：；！？、（）《》0123456789"
for name in ("serif_sc", "type"):
    o = subset.Options()
    o.flavor, o.layout_features = "woff2", []
    f = subset.load_font(str(fonts / f"{name}.ttf"), o)
    s = subset.Subsetter(o)
    s.populate(text=text)
    s.subset(f)
    subset.save_font(f, str(A / "fonts" / f"{name}.woff2"), o)
    print(name, (A / "fonts" / f"{name}.woff2").stat().st_size // 1024, "KB")
