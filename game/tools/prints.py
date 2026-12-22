"""Original printed matter for the interiors: rugs, wallpaper, papers, posters, dials.

    python prints.py <out_dir> [font_dir]
"""
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
FONTS = Path(sys.argv[2]) if len(sys.argv) > 2 else None
SANS = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"


def font(kind, size):
    return ImageFont.truetype(SANS if kind == "sans" or FONTS is None else str(FONTS / f"{kind}.ttf"), size)


# ---------------------------------------------------------------- woven patterns
def petal(d, x, y, r, a, w, col):
    p = [(x + math.cos(a) * r * t + math.cos(a + math.pi / 2) * w * math.sin(math.pi * t) * s,
          y + math.sin(a) * r * t + math.sin(a + math.pi / 2) * w * math.sin(math.pi * t) * s)
         for s, ts in ((1, range(0, 9)), (-1, range(8, -1, -1))) for t in (k / 8 for k in ts)]
    d.polygon(p, fill=col)


def flower(d, x, y, r, cols, n=8, a0=0.0):
    for k in range(n):
        petal(d, x, y, r, a0 + k * 2 * math.pi / n, r * 0.24, cols[0])
        petal(d, x, y, r * 0.66, a0 + k * 2 * math.pi / n, r * 0.13, cols[1])
    d.ellipse([x - r * .25, y - r * .25, x + r * .25, y + r * .25], fill=cols[2])


def vine(d, pts, col, leaf, rnd, w=2):
    d.line(pts, fill=col, width=w, joint="curve")
    for (x0, y0), (x1, y1) in zip(pts[::3], pts[1::3]):
        a = math.atan2(y1 - y0, x1 - x0)
        for s in (-1, 1):
            petal(d, x0, y0, rnd.uniform(9, 15), a + s * rnd.uniform(0.6, 1.1), 3.4, leaf)


def border(d, W, H, inset, width, bg, cols, step):
    d.rectangle([inset, inset, W, H], fill=bg)
    n = max(2, round((W - inset) / step))
    for i in range(n):
        flower(d, inset + (i + .5) * step, inset + width / 2, width * .38, cols, 6, i * .5)
    for i in range(max(2, round((H - inset) / step))):
        flower(d, inset + width / 2, inset + (i + .5) * step, width * .38, cols, 6, i * .5)


def mirror(q):
    a = np.asarray(q)
    a = np.concatenate([a, a[:, ::-1]], 1)
    return np.concatenate([a, a[::-1]], 0)


def weave(a, scale, wear, seed):
    """Knot texture, fading and traffic wear."""
    im = Image.fromarray(a.astype(np.uint8)).resize((a.shape[1] * scale, a.shape[0] * scale), Image.LANCZOS)
    f = np.asarray(im).astype(np.float32)
    h, w = f.shape[:2]
    r = np.random.default_rng(seed)
    y, x = np.mgrid[:h, :w]
    f *= (0.80 + 0.14 * ((x // 3 + y // 2) % 2) + 0.12 * r.random((h, w)))[..., None]
    n = np.asarray(Image.fromarray((r.random((h // 90 + 2, w // 90 + 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.
    f = f * (1 - wear * n[..., None]) + np.array([70, 58, 44]) * (wear * 0.6 * n[..., None])
    return Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))


RED, NAVY, IVORY, GOLD, GREEN, DARK = (112, 22, 20), (22, 26, 48), (196, 176, 134), (164, 116, 48), (52, 66, 46), (32, 12, 12)


def rug(name, W, H, field, ground, seed, scale=2):
    rnd = random.Random(seed)
    q = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(q)
    border(d, W, H, 6, 14, GOLD, (RED, IVORY, NAVY), 16)
    border(d, W, H, 20, 44, ground, (IVORY, field, GOLD), 46)
    border(d, W, H, 64, 14, IVORY, (NAVY, GOLD, RED), 16)
    d.rectangle([80, 80, W, H], fill=field)
    for k in range(7):                                             # scrolling vines in the field
        x, y = rnd.uniform(90, W), rnd.uniform(90, H)
        a, pts = rnd.uniform(0, 6.28), []
        for i in range(40):
            pts.append((x, y))
            a += 0.16 * math.sin(i * .28 + k)
            x, y = x + 6 * math.cos(a), y + 6 * math.sin(a)
        vine(d, [p for p in pts if p[0] > 86 and p[1] > 86] or [(100, 100), (101, 101)], GOLD, GREEN, rnd)
    for _ in range(26):
        flower(d, rnd.uniform(96, W), rnd.uniform(96, H), rnd.uniform(9, 21), rnd.choice([(IVORY, ground, GOLD), (GOLD, IVORY, NAVY), (ground, GOLD, IVORY)]), rnd.choice([6, 8]))
    for k, c in ((1.0, GOLD), (.94, ground), (.74, IVORY), (.70, field), (.46, GOLD), (.42, ground)):   # medallion at the centre corner
        R = 0.74 * (W - 80) * k
        pts = [(W + R * (1 + .10 * math.cos(16 * t)) * math.cos(t), H + R * 1.25 * (1 + .10 * math.cos(16 * t)) * math.sin(t)) for t in (math.pi + i * math.pi / 2 / 60 for i in range(61))]
        d.polygon(pts + [(W, H)], fill=c)
        if k in (.94, .70):
            for i in range(1, 7):
                t = math.pi + (i - .5) * math.pi / 12
                flower(d, W + R * .86 * math.cos(t), H + R * 1.08 * math.sin(t), 11, (IVORY, GOLD, RED), 6)
    flower(d, W, H, 0.24 * (W - 80), (IVORY, GOLD, RED), 16)
    weave(mirror(q), scale, .55, seed).save(out / f"{name}.jpg", quality=90)


rug("rug_red", 256, 372, RED, NAVY, 3)
rug("rug_blue", 256, 372, (28, 40, 52), (92, 26, 22), 8)


def runner():
    W, H = 128, 128
    q = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(q)
    d.rectangle([5, 0, W, H], fill=GOLD)
    d.rectangle([9, 0, W, H], fill=NAVY)
    for i in range(3):
        flower(d, 24, (i + .5) * H / 3, 12, (GOLD, IVORY, RED), 6)
    d.rectangle([39, 0, 42, H], fill=GOLD)
    d.rectangle([43, 0, W, H], fill=(96, 18, 17))
    for s in (0, 1):
        vine(d, [(62 + 13 * math.sin(i / 24 * 3.14 + s * 3.14), i / 24 * H) for i in range(25)], GOLD, (130, 84, 36), random.Random(2 + s))
    flower(d, W, H, 40, ((130, 84, 36), IVORY, NAVY), 12)
    flower(d, W, 0, 24, (GOLD, (96, 18, 17), IVORY), 8)
    weave(mirror(q), 3, .55, 5).save(out / "runner.jpg", quality=90)


runner()


def damask(name, bg, fg, hi):
    S = 256
    q = Image.new("RGB", (S // 2 * 2, S * 2), bg)
    d = ImageDraw.Draw(q)

    def motif(cx, cy, k=1.0):
        P = lambda pts: [(cx + s * x * k, cy + y * k) for s, x, y in pts]
        for w, c in ((1.0, fg), (.72, bg), (.5, fg)):
            d.polygon([(cx + s * w * 58 * k * math.sin(math.pi * t) ** .8, cy - 104 * k * w + 190 * k * w * t) for s, r in ((1, range(25)), (-1, range(24, -1, -1))) for t in (i / 24 for i in r)], fill=c)
        for r, w, c in ((62, 17, fg), (50, 10, hi), (40, 6, bg)):          # tulip of broad overlapping petals
            for j in range(-2, 3):
                petal(d, cx + j * 5 * k, cy + 44 * k, r * k * (1.25 - abs(j) * .16), -math.pi / 2 + j * .42, w * k, c)
        for s in (-1, 1):                                                   # paired scrolls below
            pts = [(cx + s * (8 + 30 * t) * k * math.cos(t * 4.2), cy + (52 + 30 * t * math.sin(t * 4.2)) * k) for t in (i / 24 for i in range(25))]
            d.line(pts, fill=fg, width=max(2, int(7 * k)), joint="curve")
        flower(d, cx, cy - 58 * k, 15 * k, (hi, bg, fg), 8)
        for i in range(3):
            petal(d, cx, cy + 74 * k, 44 * k, math.pi / 2 + (i - 1) * .6, 8 * k, fg)

    for x, y in ((128, 128), (0, 384), (256, 384), (128, 640), (0, -128), (256, -128)):
        motif(x, y, 1.12)
    for x, y in ((0, 128), (256, 128), (128, 384)):
        motif(x, y, .62)
    for x in (0, 64, 128, 192, 256):
        d.line([(x, 0), (x, 512)], fill=tuple(int(b * .93) for b in bg), width=2)
    a = np.asarray(q.filter(ImageFilter.GaussianBlur(.6))).astype(np.float32)
    a *= (0.94 + 0.06 * np.random.default_rng(1).random(a.shape[:2]))[..., None]
    Image.fromarray(a.astype(np.uint8)).resize((512, 1024), Image.LANCZOS).save(out / f"{name}.jpg", quality=92)


damask("wall_olive", (118, 110, 78), (92, 86, 56), (140, 130, 92))
damask("wall_green", (72, 84, 66), (52, 64, 50), (98, 106, 80))
damask("wall_red", (104, 44, 34), (74, 26, 22), (138, 84, 52))


# ---------------------------------------------------------------- paper
def paper(w, h, tone=(206, 192, 158), seed=0, stain=True):
    r = np.random.default_rng(seed)
    n = np.asarray(Image.fromarray((r.random((9, 7)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.
    a = np.array(tone) * (0.84 + 0.18 * n + 0.03 * r.random((h, w)))[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if stain:
        d = ImageDraw.Draw(im, "RGBA")
        x, y = r.uniform(.2, .8) * w, r.uniform(.2, .8) * h
        for k in range(3):
            d.ellipse([x - 50 + k, y - 50 + k, x + 50 - k, y + 50 - k], outline=(96, 60, 24, 70), width=3)
    return im


def lines(d, x, y, w, n, step, seed, ink=(44, 40, 38), size=3):
    r = random.Random(seed)
    for i in range(n):
        if r.random() < .12:
            continue
        cx, end = x, x + w * r.uniform(.72, 1)
        while cx < end:
            k = r.uniform(8, 36)
            d.line([(cx, y + i * step), (min(cx + k, end), y + i * step)], fill=ink, width=size)
            cx += k + 7


def docs():
    for i in range(4):
        im = paper(420, 594, [(206, 196, 168), (190, 178, 140), (208, 202, 184), (182, 164, 122)][i], i)
        d = ImageDraw.Draw(im)
        d.text((40, 34), ["TENANT NOTICE", "WORK ORDER", "HARBOR PATROL", "RECEIPT"][i], font=font("type", 34), fill=(40, 34, 32))
        d.line([(40, 78), (380, 78)], fill=(40, 34, 32), width=2)
        lines(d, 40, 104, 340, 24, 18, i)
        if i == 1:
            d.text((190, 470), "OVERDUE", font=font("sans", 38), fill=(150, 34, 26))
        im.save(out / f"doc{i}.jpg", quality=90)
    im = paper(640, 900, (186, 176, 148), 9)
    d = ImageDraw.Draw(im)
    d.text((320, 52), "THE HOLLIN BAY LEDGER", font=font("serif", 46), fill=(28, 26, 26), anchor="mm")
    d.line([(24, 90), (616, 90)], fill=(28, 26, 26), width=3)
    d.text((320, 142), "HARBOR CLOSED", font=font("sans", 62), fill=(24, 22, 22), anchor="mm")
    d.rectangle([24, 190, 350, 430], fill=(84, 80, 72))
    for k in range(70):
        r = random.Random(k)
        x = 24 + r.random() * 290
        d.rectangle([x, 190 + r.random() * 190, x + 10 + r.random() * 26, 430], fill=(r.randrange(30, 110),) * 3)
    for c in range(3):
        lines(d, 24 + c * 202, 456 if c < 2 else 196, 184, 32 if c < 2 else 54, 13, c + 20, size=2)
    im.save(out / "newspaper.jpg", quality=90)
    im = paper(700, 520, (178, 168, 132), 12, False)               # town map
    d, r = ImageDraw.Draw(im), random.Random(4)
    d.polygon([(0, 390), (170, 360), (300, 420), (470, 370), (700, 410), (700, 520), (0, 520)], fill=(104, 124, 122))
    for i in range(10):
        for j in range(6):
            x, y = 30 + i * 66 + j * 5, 30 + j * 56
            d.rectangle([x, y, x + 54, y + 44], fill=(150 + r.randrange(-8, 8), 138, 104), outline=(94, 84, 60))
    d.line([(0, 200), (700, 226)], fill=(150, 60, 40), width=5)
    d.ellipse([330, 150, 384, 204], outline=(170, 24, 16), width=6)
    d.line([(384, 190), (540, 372)], fill=(170, 24, 16), width=4)
    d.text((24, 474), "HOLLIN BAY  -  STREET PLAN", font=font("type", 28), fill=(40, 36, 30))
    im.save(out / "citymap.jpg", quality=90)
    im = paper(420, 560, (204, 196, 176), 15, False)               # calendar
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 420, 190], fill=(60, 78, 82))
    d.polygon([(0, 190), (90, 90), (170, 150), (260, 60), (420, 190)], fill=(36, 48, 50))
    d.text((210, 224), "OCTOBER", font=font("serif", 44), fill=(120, 26, 20), anchor="mm")
    for k in range(31):
        x, y = 46 + (k + 2) % 7 * 55, 274 + (k + 2) // 7 * 52
        d.text((x, y), str(k + 1), font=font("type", 26), fill=(40, 36, 34), anchor="mm")
        if k < 12:
            d.line([(x - 18, y - 16), (x + 18, y + 14)], fill=(160, 24, 18), width=4)
    im.save(out / "calendar.jpg", quality=90)
    for i, (h, b, c) in enumerate((("MISSING", "LAST SEEN\nCANNERY ST.", (198, 184, 146)), ("CURFEW", "8 PM - 6 AM\nBY ORDER OF\nTHE MAYOR", (176, 82, 48)),
                                   ("FERRY\nCANCELLED", "UNTIL FURTHER\nNOTICE", (190, 188, 170)))):
        im = paper(400, 560, c, 30 + i, False)
        d = ImageDraw.Draw(im)
        d.multiline_text((200, 84), h, font=font("sans", 62), fill=(30, 22, 20), anchor="mm", align="center")
        if i == 0:
            d.rectangle([110, 140, 290, 360], fill=(70, 64, 58))
            d.ellipse([155, 170, 245, 280], fill=(140, 126, 108))
            d.pieslice([125, 280, 275, 440], 180, 360, fill=(44, 42, 44))
        d.multiline_text((200, 450 if i == 0 else 330), b, font=font("type", 34), fill=(30, 22, 20), anchor="mm", align="center", spacing=10)
        im.save(out / f"poster{i}.jpg", quality=90)


docs()


def vending():
    im = Image.new("RGB", (512, 900), (24, 30, 34))
    d, r = ImageDraw.Draw(im), random.Random(3)
    cols = [(150, 26, 22), (196, 170, 60), (30, 84, 120), (40, 104, 60), (186, 184, 172), (160, 80, 26)]
    for row in range(5):
        y = 40 + row * 150
        for c in range(6):
            if r.random() < .22:
                continue
            x, k = 34 + c * 76, cols[r.randrange(6)]
            d.rounded_rectangle([x, y, x + 56, y + 104], 8, fill=k)
            d.rectangle([x, y + 34, x + 56, y + 62], fill=tuple(min(255, int(v * 1.6 + 30)) for v in k))
            d.rectangle([x + 5, y, x + 12, y + 104], fill=tuple(min(255, v + 50) for v in k))
        d.rectangle([20, y + 106, 492, y + 118], fill=(120, 124, 122))
        for c in range(6):
            d.rectangle([44 + c * 76, y + 120, 80 + c * 76, y + 134], fill=(200, 194, 170))
    im.save(out / "vending.jpg", quality=92)


vending()
print(sorted(p.name for p in out.glob("*.jpg")))
