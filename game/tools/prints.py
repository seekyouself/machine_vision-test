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


# ---- knotted carpets: drawn at 2 px a knot, one quarter mirrored; guard stripes, a meander border of palmettes, a lattice field of blossoms and curled leaves
def leaf(d, x, y, r, a, bend, cols):
    """Long curled leaf with a rib and saw-toothed outer edge."""
    P, Q = [], []
    for i in range(15):
        t = i / 14
        b = a + bend * t
        x, y = x + math.cos(b) * r / 14, y + math.sin(b) * r / 14
        w = r * .17 * math.sin(math.pi * min(1, t * 1.05)) ** .8 * (1.0 + (.18 if i % 2 else 0))
        P.append((x + math.cos(b + 1.57) * w, y + math.sin(b + 1.57) * w)), Q.append((x - math.cos(b + 1.57) * w * .55, y - math.sin(b + 1.57) * w * .55))
    d.polygon(P + Q[::-1], fill=cols[0])
    d.line([((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(P, Q)], fill=cols[1], width=max(1, int(r / 22)))


def palmette(d, x, y, r, a, cols):
    """Fan blossom seen from the side: rings of petals from the outside in, a calyx and a stalk."""
    dark, pale, mid, core = cols
    for k, (rr, col, n, w) in enumerate(((1.0, dark, 9, .20), (.90, pale, 9, .15), (.70, mid, 7, .15), (.52, dark, 7, .10), (.44, core, 5, .12), (.24, pale, 3, .10))):
        for i in range(n):
            t = a + (i / (n - 1) - .5) * (3.7 - k * .25)
            petal(d, x, y, r * rr * (1 - .22 * abs(i / (n - 1) - .5) * 2), t, r * w, col)
    for s in (-1, 1):
        petal(d, x, y, r * .50, a + math.pi + s * .75, r * .11, mid)
    d.ellipse([x - r * .13, y - r * .13, x + r * .13, y + r * .13], fill=core)


def rosette(d, x, y, r, cols, n=8):
    dark, pale, mid, core = cols
    for rr, col, w, o in ((1.0, dark, .30, 0), (.90, pale, .22, 0), (.62, mid, .17, .5), (.42, dark, .13, 0)):
        for i in range(n):
            petal(d, x, y, r * rr, (i + o) * 2 * math.pi / n, r * w, col)
    d.ellipse([x - r * .20, y - r * .20, x + r * .20, y + r * .20], fill=core), d.ellipse([x - r * .09, y - r * .09, x + r * .09, y + r * .09], fill=dark)


def stem(d, pts, col, w=3):
    d.line(pts, fill=col, width=w, joint="curve")


def band(d, W, H, inset, width, bg, draw, step, line=IVORY):
    """Border stripe along the left and top of the quarter; draw(put, k) gets local coordinates: s along, t across (0 to 1)."""
    d.rectangle([inset, inset, W, inset + width], fill=bg), d.rectangle([inset, inset, inset + width, H], fill=bg)
    for q in (inset, inset + width):
        d.rectangle([q - 1, q - 1, W, q + 1], fill=line), d.rectangle([q - 1, q - 1, q + 1, H], fill=line)
    for L_, f, turn in ((W, lambda s, t: (inset + s, inset + t * width), 0), (H, lambda s, t: (inset + t * width, inset + s), 1)):
        n = max(2, round((L_ - inset - width) / step))
        st = (L_ - inset - width) / n
        for k in range(n):
            draw(f, width + (k + .5) * st, st, k, turn)


def small(cols, r=.36):
    return lambda f, s, st, k, turn: (rosette(ImageDraw_[0], *f(s, .5), st * r, cols, 6), [petal(ImageDraw_[0], *f(s + st * .5, .5), st * .20, a, st * .06, cols[2]) for a in (0, 1.57, 3.14, 4.71)])


ImageDraw_ = [None]


def meander(cols, width, leafc, vinec):
    def go(f, s, st, k, turn):
        d, up = ImageDraw_[0], 1 if k % 2 else -1
        stem(d, [f(s + (i / 16 - .5) * st, .5 + up * .30 * math.cos(math.pi * (i / 16 - .5))) for i in range(17)], vinec, 4)
        x, y = f(s, .5 - up * .06)
        a = (math.pi / 2 if up < 0 else -math.pi / 2) if not turn else (0 if up < 0 else math.pi)
        palmette(d, x, y, width * .40, a, cols)
        for e in (-1, 1):
            q = f(s + e * st * .36, .5 + up * .16)
            b = a + math.pi + e * (.9 if not turn else -.9)
            leaf(d, *q, width * .42, b, e * 1.1, leafc), rosette(d, *f(s + e * st * .5, .5), width * .15, (cols[0], cols[1], cols[3], cols[2]), 6)
    return go


def lattice(d, x0, y0, W, H, pal, u, rnd, keepout=None):
    """Field: rosettes on a diamond lattice, four palmettes between them, curled leaves round each diamond."""
    dark, ivory, gold, green, accent, vinec = pal
    nx, ny = int((W - x0) / u) + 3, int((H - y0) / (u * .625)) + 3
    for lay in range(3):
        for j in range(-1, ny):
            for i in range(-1, nx):
                x, y = W - i * u - (u / 2 if j % 2 else 0), H - j * u * 1.25 / 2 * 1.0
                if x < x0 - u or y < y0 - u:
                    continue
                if lay == 0:
                    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                        pts = [(x + sx * u / 2 * t + sy * sx * 12 * math.sin(math.pi * 2 * t), y + sy * u * .625 * t + 8 * math.sin(math.pi * 2 * t)) for t in (k / 14 for k in range(15))]
                        stem(d, pts, vinec, 3)
                        q = pts[7]
                        rosette(d, *q, u * .055, (dark, accent, gold, ivory), 5)
                elif lay == 1:
                    for sx in (-1, 1):
                        leaf(d, x + sx * u * .20, y - u * .22, u * .40, math.pi / 2 + sx * .5, -sx * 1.0, (green if (i + j) % 2 else gold, dark))
                    for sy in (-1, 1):
                        for sx in (-1, 1):
                            leaf(d, x + sx * u * .06, y + sy * u * .24, u * .16, sy * 1.57 + sx * .9, sx * .8, (vinec, dark))
                else:
                    if j % 2:
                        rosette(d, x, y, u * .165, (dark, ivory, accent, gold), 8)
                    else:
                        palmette(d, x, y + u * .02, u * .19, -math.pi / 2 if (i + j // 2) % 2 else math.pi / 2, (dark, accent if (i + j // 2) % 3 else ivory, gold, ivory))


def knots(a, scale, wear, seed, pile=(1.0, 1.0)):
    """Rows of knots, abrash (dye lots changing across the rows), a worn path down the middle and bare warp in the worst places."""
    im = Image.fromarray(a.astype(np.uint8)).resize((a.shape[1] * scale, a.shape[0] * scale), Image.LANCZOS)
    f = np.asarray(im).astype(np.float32)
    h, w = f.shape[:2]
    r = np.random.default_rng(seed)
    y, x = np.mgrid[:h, :w]
    k = .78 + .15 * np.sin(x * 2 * np.pi / 4) * np.sin(y * 2 * np.pi / 4 + (x // 4 % 2) * np.pi) + .16 * r.random((h, w))
    rows = np.repeat(np.cumsum(r.normal(0, .02, h // 24 + 1)), 24)[:h]
    f *= (k * (1 + np.clip(rows - rows.mean(), -.14, .14))[:, None])[..., None]
    def cloud(c, s):
        return np.asarray(Image.fromarray((np.random.default_rng(s).random((h // c + 2, w // c + 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.
    n = .55 * cloud(150, seed + 1) + .3 * cloud(50, seed + 2) + .15 * cloud(16, seed + 3)
    path = np.exp(-(((x / w - .5) / .30) ** 2))
    worn = np.clip((n + .30 * path - .70) * 4.0, 0, 1) * wear
    warp = np.array([122, 106, 82]) * (.62 + .38 * (x // 3 % 2))[..., None]
    f = f * (1 - worn[..., None]) + warp * worn[..., None] * .8
    return Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))


RUST, SAND, TEAL, OLIVE, BLACKR = (146, 58, 32), (206, 186, 142), (40, 78, 78), (84, 92, 52), (22, 14, 16)


def rug(name, field, ground, accent, seed):
    W, H = 768, 1116                                                        # one quarter of 1.5 x 2.2 m
    q = Image.new("RGB", (W, H), field)
    d = ImageDraw_[0] = ImageDraw.Draw(q)
    lattice(d, 236, 236, W, H, (BLACKR, SAND, GOLD, OLIVE, accent, (150, 104, 52)), 132, random.Random(seed))
    med = lambda k: [(W + 330 * k * (1 + .085 * math.cos(16 * t)) * math.cos(t), H + 452 * k * (1 + .085 * math.cos(16 * t)) * math.sin(t)) for t in (math.pi + i * math.pi / 2 / 90 for i in range(91))] + [(W, H)]
    d.polygon(med(1.05), fill=BLACKR), d.polygon(med(1.0), fill=SAND), d.polygon(med(.965), fill=ground)
    for i in range(6):                                                      # medallion: a wreath, then a paler heart
        t = math.pi + (i + .5) * math.pi / 12
        x, y = W + 262 * math.cos(t), H + 360 * math.sin(t)
        palmette(d, x, y, 58, t, (BLACKR, SAND, accent, GOLD)), leaf(d, x, y, 84, t + 1.9, 1.0, (OLIVE, BLACKR)), leaf(d, x, y, 84, t - 1.9, -1.0, (OLIVE, BLACKR))
    d.polygon(med(.60), fill=GOLD), d.polygon(med(.575), fill=field)
    for i in range(4):
        t = math.pi + (i + .5) * math.pi / 8
        rosette(d, W + 142 * math.cos(t), H + 196 * math.sin(t), 34, (BLACKR, SAND, GOLD, accent))
    d.polygon(med(.27), fill=SAND), d.polygon(med(.25), fill=ground), rosette(d, W, H, 84, (BLACKR, SAND, accent, GOLD), 16)
    d.rectangle([0, 0, W, 235], fill=BLACKR), d.rectangle([0, 0, 235, H], fill=BLACKR)
    band(d, W, H, 14, 30, accent, small((BLACKR, SAND, GOLD, BLACKR)), 34), band(d, W, H, 52, 134, ground, meander((BLACKR, SAND, accent, GOLD), 134, (OLIVE, BLACKR), (176, 132, 70)), 132), band(d, W, H, 194, 34, SAND, small((BLACKR, field, ground, GOLD)), 40)
    knots(mirror(q), 1, .75, seed).save(out / f"{name}.jpg", quality=92)


rug("rug_red", (104, 22, 20), (20, 28, 52), (150, 62, 36), 3)
rug("rug_blue", (24, 40, 56), (98, 28, 24), (146, 92, 46), 8)


def runner():
    """Repeat of the corridor runner, 1.15 m square: field of the same lattice between two borders."""
    W, H = 512, 512
    q = Image.new("RGB", (W, H), (96, 20, 18))
    d = ImageDraw_[0] = ImageDraw.Draw(q)
    lattice(d, 150, -40, W, H, (BLACKR, SAND, GOLD, OLIVE, RUST, (150, 104, 52)), 163.84, random.Random(5))
    cols, n = (BLACKR, SAND, RUST, GOLD), 4
    for x0, x1, bg in ((0, 14, BLACKR), (14, 40, RUST), (40, 128, (20, 28, 52)), (128, 154, SAND)):
        d.rectangle([x0, 0, x1, H], fill=bg)
    [d.rectangle([x - 1, 0, x + 1, H], fill=SAND) for x in (14, 40, 128)], d.rectangle([153, 0, 156, H], fill=BLACKR)
    for k in range(-1, 14):
        rosette(d, 27, (k + .5) * H / 13, 13, (BLACKR, SAND, GOLD, BLACKR), 6), rosette(d, 141, (k + .5) * H / 13, 13, (BLACKR, (96, 20, 18), (20, 28, 52), GOLD), 6)
    for k in range(-1, n + 1):
        up, y, st = 1 if k % 2 else -1, (k + .5) * H / n, H / n
        stem(d, [(84 + up * 26 * math.cos(math.pi * (i / 16 - .5)), y + (i / 16 - .5) * st) for i in range(17)], (176, 132, 70), 4)
        palmette(d, 84 - up * 5, y, 36, 0 if up < 0 else math.pi, cols)
        for e in (-1, 1):
            leaf(d, 84 + up * 14, y + e * st * .36, 40, (math.pi if up < 0 else 0) - e * .9 * -up, e * 1.0, (OLIVE, BLACKR)), rosette(d, 84, y + e * st * .5, 13, (BLACKR, SAND, GOLD, RUST), 6)
    knots(mirror(q), 2, .75, 5).save(out / "runner.jpg", quality=92)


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
