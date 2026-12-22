"""Marks people left behind: blood, handprints, wall writing, memorial photos, signs. Transparent PNGs plus a few JPGs.

    python prints_story.py <font_dir> <print_dir>
"""
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import gaussian_filter, map_coordinates

fonts, out = Path(sys.argv[1]), Path(sys.argv[2])
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F = lambda kind, size: ImageFont.truetype(SANS if kind == "sans" else str(fonts / f"{kind}.ttf"), size)


def field(w, h, s, seed):
    n = gaussian_filter(np.random.default_rng(seed).normal(size=(h, w)), s, mode="wrap")
    return (n - n.min()) / (n.max() - n.min())


def warp(mask, amp, s, seed):
    a = np.asarray(mask, np.float32)
    h, w = a.shape
    y, x = np.mgrid[:h, :w].astype(np.float32)
    dx, dy = ((field(w, h, s, seed + k) - .5) * 2 * amp for k in (0, 1))
    return Image.fromarray(map_coordinates(a, [y + dy, x + dx], order=1, mode="constant").astype(np.uint8))


def save(name, mask, col, wear=0.35, seed=0, tone=0.35):
    """Colour + alpha: thin where the mark was dry, dark where it pooled."""
    a = np.asarray(mask, np.float32) / 255
    h, w = a.shape
    dry = field(w, h, 1.4, seed + 5) * 0.6 + field(w, h, 9, seed + 6) * 0.4
    a = a * np.clip(1 - wear * np.clip((dry - 0.45) * 7, 0, 1), 0, 1)
    shade = 1 - tone * field(w, h, 14, seed + 7)
    rgb = np.stack([np.full((h, w), c) * shade for c in col], -1)
    Image.fromarray(np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(out / f"{name}.png")


BLOOD = (74, 9, 7)


def hand(d, x, y, s, flip=1, a0=0.0):
    rot = lambda p: (x + s * (p[0] * flip * math.cos(a0) - p[1] * math.sin(a0)), y + s * (p[0] * flip * math.sin(a0) + p[1] * math.cos(a0)))
    d.polygon([rot(p) for p in ((-26, 34), (-32, 0), (-27, -26), (24, -30), (30, -2), (20, 36), (0, 42))], fill=255)
    for bx, by, ang, L, r in ((-22, -30, -0.20, 46, 8), (-7, -36, -0.05, 56, 8.5), (9, -34, 0.08, 52, 8), (22, -26, 0.24, 40, 7), (-30, 10, -1.0, 46, 9)):
        for t in range(3):
            l0, l1 = t * L / 3 + 5, (t + 1) * L / 3
            p0, p1 = (rot((bx + math.sin(ang) * l, by - math.cos(ang) * l)) for l in (l0, l1))
            d.line([p0, p1], fill=255, width=int(r * 2 * s))
            for p in (p0, p1):
                d.ellipse([p[0] - r * s, p[1] - r * s, p[0] + r * s, p[1] + r * s], fill=255)


def hands():
    im = Image.new("L", (512, 512))
    hand(ImageDraw.Draw(im), 256, 290, 3.0)
    save("hand", warp(im, 6, 8, 1).filter(ImageFilter.GaussianBlur(1.5)), BLOOD, 0.75, 1)
    im = Image.new("L", (640, 1024))                                          # fingers dragged down a wall
    d = ImageDraw.Draw(im)
    hand(d, 300, 190, 2.0, 1, 0.12)
    for i, (x, L) in enumerate(((236, 560), (272, 690), (310, 640), (346, 470))):
        for t in range(L):
            k = 1 - t / L
            xx = x + 30 * math.sin(t / 230 + i * .2) + t * 0.05
            d.line([(xx - 13 * k, 150 + t), (xx + 13 * k, 150 + t)], fill=int(235 * k ** .6))
    save("handdrag", warp(im, 5, 10, 2).filter(ImageFilter.GaussianBlur(1.2)), BLOOD, 0.7, 2)
    im = Image.new("L", (1024, 640))                                          # many hands
    r = random.Random(8)
    for k in range(17):
        q = Image.new("L", im.size)
        hand(ImageDraw.Draw(q), r.uniform(90, 930), r.uniform(120, 520), r.uniform(1.05, 1.35), r.choice((-1, 1)), r.uniform(-0.5, 0.5))
        im = ImageChops.lighter(im, q.point(lambda v, m=r.uniform(.35, .95): int(v * m)))
    save("hands", warp(im, 5, 8, 3).filter(ImageFilter.GaussianBlur(1)), BLOOD, 0.85, 3)


def blood():
    for k in range(3):                                                         # impact spatter with runs
        r, im = random.Random(20 + k), Image.new("L", (900, 1100))
        d = ImageDraw.Draw(im)
        cx, cy = 450, 380
        for _ in range(520):
            a, q = r.uniform(0, 6.283), abs(r.gauss(0, 1)) * 170
            s = max(1.5, r.gauss(9, 7) * (1.2 - q / 620))
            x, y = cx + q * math.cos(a) * 1.1, cy + q * math.sin(a)
            d.line([(x, y), (x + s * 2.4 * math.cos(a), y + s * 2.4 * math.sin(a))], fill=255, width=int(s * 1.5) + 1)
            d.ellipse([x - s, y - s, x + s, y + s], fill=255)
        for _ in range(15):
            x, y, L = r.gauss(cx, 95), r.gauss(cy, 60), r.uniform(120, 600)
            w = r.uniform(3, 8)
            d.line([(x, y), (x + r.uniform(-5, 5), y + L)], fill=235, width=int(w))
            d.ellipse([x - w, y + L - w, x + w, y + L + w * 1.8], fill=245)
        save(f"spatter{k}", warp(im, 7, 9, 30 + k).filter(ImageFilter.GaussianBlur(1.3)), BLOOD, 0.4, 40 + k)
    for k in range(2):                                                         # something heavy was dragged
        w, h = 512, 2048
        y, x = np.mgrid[:h, :w].astype(np.float32)
        c = w / 2 + 46 * np.sin(y / 330 + k) + 20 * np.sin(y / 90)
        streaks = gaussian_filter(np.random.default_rng(50 + k).normal(size=(h, w)), (150, 3), mode="wrap")
        streaks = (streaks - streaks.min()) / np.ptp(streaks)
        band = np.clip(1.25 - np.abs(x - c) / (105 + 30 * np.sin(y / 210)), 0, 1)
        fade = np.clip((h - y) / 260, 0, 1) * np.clip(y / 40, 0, 1)
        a = np.clip((band * 0.9 + streaks * 1.1 - 0.95) * 3, 0, 1) * fade
        save(f"drag{k}", Image.fromarray((a * 255).astype(np.uint8)), BLOOD, 0.55, 52 + k)
    im = Image.new("L", (512, 1400))                                          # footprints walking away
    d, r = ImageDraw.Draw(im), random.Random(3)
    for i in range(9):
        q, x, y = 1 - i / 10, 256 + (62 if i % 2 else -62), 1320 - i * 150
        d.ellipse([x - 27, y - 70, x + 27, y + 14], fill=int(250 * q)), d.ellipse([x - 21, y + 22, x + 21, y + 70], fill=int(250 * q))
    save("steps", warp(im, 5, 8, 60).filter(ImageFilter.GaussianBlur(1.2)), BLOOD, 0.95, 61)
    im = Image.new("L", (700, 700))                                          # claws
    d = ImageDraw.Draw(im)
    for i in range(4):
        pts = [(150 + i * 96 + t * 1.6 + 14 * math.sin(t / 30), 70 + t * 5.6) for t in range(100)]
        for t, p in enumerate(pts):
            w = 9 * math.sin(math.pi * min(1, (t + 6) / 104)) + 1
            d.ellipse([p[0] - w, p[1] - w, p[0] + w, p[1] + w], fill=255)
    save("claws", warp(im, 4, 5, 62), (18, 14, 11), 0.25, 62)


def write(name, s, col, size=150, spray=False, seed=0, width=None, drip=0.6, tally=0):
    """Lettering by hand: every glyph jitters; wet paint runs."""
    r, f = random.Random(seed), F("sans", size)
    lines = s.split("\n")
    w = width or int(max(f.getlength(t) for t in lines) * 1.10 + size)
    h = int(size * 1.25 * len(lines) + size * 1.6)
    im = Image.new("L", (w, h))
    drips = []
    for j, t in enumerate(lines):
        x = (w - f.getlength(t) * 1.04) / 2
        for ch in t:
            q = Image.new("L", (size * 2, size * 2))
            ImageDraw.Draw(q).text((size, size), ch, font=F("sans", int(size * r.uniform(.92, 1.08))), fill=255, anchor="mm")
            q = q.rotate(r.uniform(-7, 7), Image.BICUBIC)
            y = int(size * (0.75 + 1.25 * j) + r.uniform(-.06, .06) * size)
            im.paste(ImageChops.lighter(im.crop((int(x + f.getlength(ch) / 2 - size), y - size, int(x + f.getlength(ch) / 2 + size), y + size)), q), (int(x + f.getlength(ch) / 2 - size), y - size))
            if ch != " " and r.random() < drip:
                drips.append((x + f.getlength(ch) * r.uniform(.25, .75), y + size * .32, size * abs(r.gauss(0, .55))))
            x += f.getlength(ch) * 1.04
    d = ImageDraw.Draw(im)
    for x, y, L in drips:
        d.line([(x, y), (x, y + L)], fill=240, width=max(3, size // 26)), d.ellipse([x - size / 40, y + L - 4, x + size / 40, y + L + size / 18], fill=250)
    im = warp(im, size * .035, size * .09, seed + 70)
    if spray:
        soft = im.filter(ImageFilter.GaussianBlur(size * .07))
        a = np.asarray(soft, np.float32) / 255
        dots = np.random.default_rng(seed).random(a.shape) < a * 0.8
        im = ImageChops.lighter(im.filter(ImageFilter.GaussianBlur(size * .025)), Image.fromarray((np.where(dots, 160, 0) * np.clip(a * 2, 0, 1)).astype(np.uint8)))
    save(name, im, col, 0.45, seed + 71)


def tally():
    im, r = Image.new("L", (900, 420)), random.Random(5)
    d = ImageDraw.Draw(im)
    for g in range(6):
        x, y = 60 + (g % 4) * 205, 60 + (g // 4) * 180
        for i in range(5 if g < 5 else 3):
            if i < 4:
                d.line([(x + i * 32 + r.uniform(-4, 4), y + r.uniform(-6, 6)), (x + i * 32 + r.uniform(-4, 4), y + 120)], fill=255, width=7)
            else:
                d.line([(x - 16, y + 96), (x + 116, y + 22)], fill=255, width=7)
    save("tally", warp(im, 3, 6, 80), (22, 17, 13), 0.5, 80)


def drawings():
    pal = [(176, 40, 32), (40, 70, 150), (36, 110, 50), (196, 150, 30), (30, 26, 24), (150, 80, 30)]
    for k in range(4):
        r, im = random.Random(90 + k), Image.new("RGB", (420, 300), (196, 186, 160))
        d = ImageDraw.Draw(im)
        wob = lambda pts, c, w=5: d.line([(x + r.uniform(-3, 3), y + r.uniform(-3, 3)) for x, y in pts], fill=c, width=w)
        man = lambda x, y, s, c: (d.ellipse([x - 13 * s, y - 60 * s, x + 13 * s, y - 34 * s], outline=c, width=4), wob([(x, y - 34 * s), (x, y)], c), wob([(x - 22 * s, y + 40 * s), (x, y), (x + 22 * s, y + 40 * s)], c), wob([(x - 28 * s, y - 24 * s), (x, y - 16 * s), (x + 28 * s, y - 24 * s)], c))
        if k == 0:
            wob([(230, 230), (230, 130), (300, 70), (370, 130), (370, 230), (230, 230)], pal[0])
            for i, s in enumerate((1.3, 1.15, .75)):
                man(60 + i * 62, 190, s, pal[(1, 0, 2)[i]])
            for a in range(8):
                wob([(50, 40), (50 + 40 * math.cos(a * .785), 40 + 40 * math.sin(a * .785))], pal[3])
        elif k == 1:
            for i in range(7):
                man(40 + i * 55, 190 + r.uniform(-20, 20), 1.0, pal[4])
            man(210, 250, .7, pal[0])
            for _ in range(60):
                x, y = r.uniform(10, 410), r.uniform(10, 60)
                wob([(x, y), (x + 30, y + 14)], (60, 56, 60), 3)
        elif k == 2:
            man(150, 170, 1.4, pal[4]), man(290, 200, .8, pal[0])
            for _ in range(46):
                x, y = r.gauss(150, 26), r.gauss(120, 50)
                wob([(x, y), (x + r.uniform(-34, 34), y + r.uniform(-34, 34))], pal[0], 4)
            d.text((60, 262), "DADDY IS SICK", font=F("type", 26), fill=pal[4])
        else:
            wob([(40, 230), (100, 170), (320, 170), (380, 230), (40, 230)], pal[1], 7), wob([(160, 170), (160, 110), (250, 110), (250, 170)], pal[1], 6)
            for i in range(9):
                wob([(i * 50, 246 + (i % 2) * 12), (i * 50 + 50, 246 + ((i + 1) % 2) * 12)], pal[1], 4)
            d.text((130, 262), "WE GO ON BOAT", font=F("type", 26), fill=pal[4])
        im.filter(ImageFilter.GaussianBlur(.6)).save(out / f"kid{k}.jpg", quality=90)


def photos():
    for k in range(6):
        r, im = random.Random(110 + k), Image.new("RGB", (300, 380), (190, 182, 160))
        d = ImageDraw.Draw(im)
        tone = [(92, 84, 70), (70, 80, 88), (98, 76, 62), (60, 66, 58), (104, 96, 84), (72, 62, 60)][k]
        d.rectangle([18, 18, 282, 300], fill=tone)
        dark = tuple(int(v * .42) for v in tone)
        for i in range(1 + k % 3):
            x = 150 + (i - (k % 3) / 2) * 84
            s = 1.0 if k % 3 == 0 else .72
            d.pieslice([x - 86 * s, 196 - 0 * s, x + 86 * s, 420], 180, 360, fill=dark), d.ellipse([x - 38 * s, 96 + 30 * (1 - s), x + 38 * s, 200], fill=tuple(int(v * 1.55) for v in tone)), d.pieslice([x - 44 * s, 84 + 30 * (1 - s), x + 44 * s, 190], 180, 360, fill=dark)
        d.rectangle([0, 300, 300, 380], fill=(190, 182, 160)), d.rectangle([0, 0, 300, 18], fill=(190, 182, 160)), d.rectangle([282, 0, 300, 380], fill=(190, 182, 160)), d.rectangle([0, 0, 18, 380], fill=(190, 182, 160))
        d.text((150, 338), ["ELLEN", "COME HOME", "TOM + JUNE", "HAVE YOU SEEN HIM", "GRANDMA", "WE WAIT AT PIER 3"][k], font=F("type", 24), fill=(40, 34, 34), anchor="mm")
        im.filter(ImageFilter.GaussianBlur(.9)).save(out / f"photo{k}.jpg", quality=90)


def sign(name, w, h, bg, items, wear=0.5, seed=0, border=None):
    """Printed or enamelled sign; items: (text, x, y, size, colour, font)."""
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    if border:
        d.rectangle([10, 10, w - 11, h - 11], outline=border, width=8)
    for t, x, y, s, c, f in items:
        if t == "ARROWR":
            d.line([(x - s, y), (x + s * .6, y)], fill=c, width=s // 3), d.polygon([(x + s * .3, y - s * .5), (x + s, y), (x + s * .3, y + s * .5)], fill=c)
        elif t == "ARROWL":
            d.line([(x + s, y), (x - s * .6, y)], fill=c, width=s // 3), d.polygon([(x - s * .3, y - s * .5), (x - s, y), (x - s * .3, y + s * .5)], fill=c)
        elif t == "DISC":
            d.ellipse([x - s, y - s, x + s, y + s], fill=c)
        elif t == "CROSS":
            d.rectangle([x - s, y - s * .32, x + s, y + s * .32], fill=c), d.rectangle([x - s * .32, y - s, x + s * .32, y + s], fill=c)
        elif t == "HAZARD":
            d.polygon([(x, y - s), (x + s * 1.1, y + s * .85), (x - s * 1.1, y + s * .85)], fill=c), d.polygon([(x, y - s * .72), (x + s * .85, y + s * .70), (x - s * .85, y + s * .70)], fill=bg), d.rectangle([x - s * .07, y - s * .3, x + s * .07, y + s * .28], fill=c), d.ellipse([x - s * .09, y + s * .4, x + s * .09, y + s * .58], fill=c)
        else:
            d.multiline_text((x, y), t, font=F(f, s), fill=c, anchor="mm", align="center", spacing=int(s * .3))
    a = np.asarray(im, np.float32)
    k = np.clip((field(w, h, 2.2, seed) * .5 + field(w, h, 16, seed + 1) * .5 - .55) * 6, 0, 1)[..., None] * wear
    a = a * (1 - k) + np.array([66, 48, 34]) * k
    a *= (0.72 + 0.4 * field(w, h, 40, seed + 2))[..., None]
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(out / f"{name}.jpg", quality=91)


def clock():
    """Station clock dial; the hands are modelled in the set."""
    w = 700
    im = Image.new("RGB", (w, w), (196, 186, 158))
    d, c = ImageDraw.Draw(im), w / 2
    d.ellipse([14, 14, w - 14, w - 14], outline=(26, 22, 20), width=8)
    for i in range(60):
        a, r = math.radians(i * 6), 318
        k = 34 if i % 5 == 0 else 14
        d.line([(c + r * math.sin(a), c - r * math.cos(a)), (c + (r - k) * math.sin(a), c - (r - k) * math.cos(a))], fill=(26, 22, 20), width=9 if i % 5 == 0 else 3)
    for i in range(12):
        a = math.radians((i + 1) * 30)
        d.text((c + 238 * math.sin(a), c - 238 * math.cos(a)), str(i + 1), font=F("serif", 74), fill=(26, 22, 20), anchor="mm")
    d.text((c, c + 110), "HARBOR PRECINCT 1911", font=F("serif", 22), fill=(70, 52, 40), anchor="mm")
    a = np.asarray(im, np.float32) * (0.62 + 0.55 * field(w, w, 46, 77))[..., None]
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(out / "clockface.jpg", quality=91)


def signs():
    ink, cream, red, green = (24, 22, 22), (208, 200, 178), (142, 26, 20), (22, 96, 62)
    sign("sg_agnes", 1500, 260, (30, 74, 74), [("CROSS", 130, 130, 84, cream, ""), ("ST. AGNES HOSPITAL", 860, 130, 100, cream, "sans")], .5, 21)
    sign("sg_ambul", 900, 170, cream, [("AMBULANCE", 450, 85, 120, red, "sans")], .3, 22)
    sign("sg_morgue", 700, 240, (30, 34, 36), [("B1  MORGUE", 350, 120, 92, cream, "sans")], .5, 23)
    sign("sg_pharmacy", 900, 240, (24, 78, 60), [("CROSS", 110, 120, 64, cream, ""), ("DISPENSARY", 530, 120, 96, cream, "sans")], .45, 24)
    sign("sg_theatre", 1100, 280, cream, [("OPERATING THEATRE", 550, 95, 80, ink, "sans"), ("SILENCE PLEASE", 550, 205, 58, red, "sans")], .5, 25, ink)
    sign("sg_floors", 640, 860, (28, 50, 52), [("ST. AGNES", 320, 80, 72, cream, "serif"), ("3   ISOLATION WARD C\n     OPERATING THEATRE\n\n2   CLOSED\n\n1   EMERGENCY\n\nB1  MORGUE", 330, 470, 42, cream, "type")], .45, 26, cream)
    sign("sg_wanted", 620, 860, cream, [("MISSING", 310, 90, 120, red, "sans"), ("DISC", 310, 350, 150, (112, 100, 84), ""), ("DISC", 310, 320, 62, (60, 50, 42), ""), ("LAST SEEN AT\nST. AGNES HOSPITAL", 310, 640, 44, ink, "type"), ("CALL HARBOR PRECINCT", 310, 780, 36, ink, "type")], .3, 27, ink)
    sign("sg_duty", 900, 640, (224, 216, 194), [("NIGHT WATCH  12 OCT", 450, 70, 58, ink, "type"), ("HALE      FRONT DESK\nORTIZ     CELLS\nBRANDT    CAR 17\nMIRO      EVIDENCE\nKOVACS    HOSPITAL\n", 440, 330, 48, ink, "type"), ("NOBODY RELIEVED", 450, 575, 54, red, "type")], .25, 28)
    sign("sg_pier", 1300, 340, (24, 48, 78), [("PIER 3", 290, 170, 136, cream, "sans"), ("HOLLIN BAY\nFERRY COMPANY", 910, 170, 66, cream, "serif")], .6, 29, cream)
    sign("sg_volt", 520, 620, (190, 148, 36), [("HAZARD", 260, 210, 150, ink, ""), ("HIGH\nVOLTAGE", 260, 480, 84, ink, "sans")], .5, 30, ink)
    sign("sg_basin", 1000, 260, (170, 164, 146), [("SETTLING BASIN", 500, 90, 96, ink, "sans"), ("NO SWIMMING  NO SMOKING", 500, 200, 46, red, "sans")], .7, 31, ink)
    sign("sg_records", 800, 200, (34, 30, 28), [("DETECTIVES - CELLS", 400, 100, 72, cream, "serif")], .4, 32)
    sign("sg_parking", 900, 260, (26, 52, 96), [("DISC", 130, 130, 88, cream, ""), ("P", 130, 128, 130, (26, 52, 96), "sans"), ("GARAGE", 560, 128, 130, cream, "sans")], .55, 33)
    sign("sg_emergency", 1100, 220, red, [("EMERGENCY", 480, 110, 120, cream, "sans"), ("ARROWR", 960, 110, 70, cream, "")], .5, 1)
    sign("sg_ward", 900, 260, (50, 92, 92), [("WARD C", 450, 90, 110, cream, "sans"), ("ISOLATION - NO VISITORS", 450, 200, 46, cream, "sans")], .5, 2)
    sign("sg_triage", 520, 700, cream, [("TRIAGE", 260, 80, 84, ink, "sans"), ("RED     BEDS FULL\nYELLOW  HALLWAY\nGREEN   GO HOME\nBLACK   CHAPEL", 260, 320, 38, ink, "type"), ("CHAPEL FULL", 260, 580, 62, red, "sans")], .3, 3, ink)
    sign("sg_quarantine", 760, 540, (188, 146, 34), [("HAZARD", 380, 150, 110, ink, ""), ("QUARANTINE", 380, 330, 88, ink, "sans"), ("DO NOT ENTER", 380, 430, 62, ink, "sans")], .45, 4, ink)
    sign("sg_line", 1500, 260, (26, 52, 96), [("DISC", 140, 130, 88, (196, 150, 40), ""), ("H", 140, 128, 120, ink, "sans"), ("CANNERY STREET", 840, 128, 120, cream, "sans")], .5, 5)
    sign("sg_exit", 700, 240, (20, 20, 22), [("EXIT TO PARK", 390, 120, 76, cream, "sans"), ("ARROWL", 80, 120, 46, cream, "")], .4, 6)
    sign("sg_subway", 900, 260, (26, 52, 96), [("DISC", 140, 130, 84, (196, 150, 40), ""), ("H", 140, 128, 112, ink, "sans"), ("SUBWAY", 560, 128, 130, cream, "sans")], .5, 7)
    sign("sg_routemap", 1500, 180, cream, [("HARBOR LINE", 190, 40, 36, ink, "sans"), *[t for i, n in enumerate(("PIER 3", "CANNERY ST", "CITY PARK", "ST. AGNES", "WATERWORKS", "GREENWAY")) for t in (("DISC", 150 + i * 240, 100, 20, (26, 52, 96), ""), (n, 150 + i * 240, 148, 26, ink, "sans"))]], .3, 8)
    sign("sg_level", 520, 620, (190, 148, 36), [("P2", 260, 250, 320, ink, "sans"), ("EXIT RAMP CLOSED", 260, 520, 44, ink, "sans")], .5, 9)
    sign("sg_greenway", 1100, 300, (18, 66, 50), [("GREENWAY", 550, 120, 150, cream, "sans"), ("PHARMACEUTICAL RESEARCH - SUBLEVEL 4", 550, 236, 40, cream, "sans")], .35, 10)
    sign("sg_bio", 560, 640, (190, 148, 36), [("HAZARD", 280, 220, 160, ink, ""), ("BSL-4", 280, 460, 110, ink, "sans"), ("SUIT REQUIRED", 280, 560, 44, ink, "sans")], .35, 11, ink)
    sign("sg_sewer", 760, 300, (170, 164, 146), [("CHANNEL 3", 380, 100, 96, ink, "sans"), ("AUTHORISED STAFF ONLY", 380, 220, 44, red, "sans")], .7, 12, ink)
    sign("sg_park", 900, 360, (38, 56, 40), [("ALDER PARK", 450, 130, 120, (196, 172, 110), "serif"), ("CLOSES AT DUSK", 450, 270, 52, (196, 172, 110), "serif")], .5, 13, (196, 172, 110))
    sign("sg_evac", 620, 860, cream, [("EVACUATION\nPOINT", 310, 160, 82, red, "sans"), ("WOMEN AND CHILDREN\nBOARD FIRST\n\nONE BAG PER PERSON\n\nNO BITTEN\nNO EXCEPTIONS", 310, 540, 42, ink, "type")], .3, 14, red)
    sign("sg_ad", 1100, 620, (52, 84, 74), [("DISC", 800, 260, 180, (190, 170, 120), ""), ("FEEL LIKE\nYOURSELF\nAGAIN.", 340, 230, 92, cream, "serif"), ("GREENWAY - FOR A HEALTHIER HOLLIN BAY", 550, 540, 38, cream, "sans")], .5, 15)
    sign("sg_ad2", 1100, 620, (108, 70, 38), [("ADLER HOTEL", 550, 220, 130, cream, "serif"), ("ROOMS WITH A HARBOUR VIEW", 550, 400, 52, cream, "serif")], .55, 16)
    # screens
    for k in range(3):
        r, im = random.Random(130 + k), Image.new("RGB", (512, 384), (2, 12, 10))
        d, c = ImageDraw.Draw(im), [(60, 220, 150), (230, 120, 40), (220, 50, 40)][k]
        if k == 0:
            for j in range(4):
                y0, pts = 60 + j * 84, []
                for x in range(20, 492, 3):
                    p = (x + j * 31) % 110
                    pts.append((x, y0 + 14 - (46 if 50 < p < 55 else -18 if 55 <= p < 60 else 5 * math.sin(p / 9)) * (0 if j > 1 else 1)))
                d.line(pts, fill=c, width=3)
        elif k == 1:
            for j in range(15):
                d.text((24, 18 + j * 23), "".join(r.choice("0123456789ABCDEF ") for _ in range(r.randrange(14, 38))), font=F("type", 17), fill=c)
        else:
            d.rectangle([24, 24, 488, 360], outline=c, width=6), d.text((256, 130), "CONTAINMENT", font=F("sans", 46), fill=c, anchor="mm"), d.text((256, 220), "FAILURE", font=F("sans", 74), fill=c, anchor="mm"), d.text((256, 310), "SUBLEVEL 4  02:41", font=F("type", 28), fill=c, anchor="mm")
        for y in range(0, 384, 3):
            d.line([(0, y), (512, y)], fill=(0, 0, 0))
        im.filter(ImageFilter.GaussianBlur(.8)).save(out / f"screen{k}.jpg", quality=90)
    n = np.random.default_rng(3).normal(120, 60, (240, 320)).clip(0, 255) * (0.6 + 0.4 * np.sin(np.arange(240) / 14))[:, None]
    Image.fromarray(np.stack([n * .8, n * .92, n], -1).astype(np.uint8)).resize((640, 480)).save(out / "static.jpg", quality=90)


hands(), blood(), tally(), drawings(), photos(), signs(), clock()
SPRAY, WHITE = (120, 16, 12), (168, 164, 152)
for args in (("w_dontopen", "DON'T OPEN\nDEAD INSIDE", BLOOD), ("w_help", "HELP\n6 ALIVE", BLOOD), ("w_nobeds", "NO MORE BEDS", SPRAY), ("w_god", "GOD LEFT\nBY FERRY", SPRAY), ("w_theyhear", "THEY HEAR YOU", BLOOD),
             ("w_sorry", "I'M SORRY\nANNA", BLOOD), ("w_lied", "GREENWAY LIED", SPRAY), ("w_down", "DON'T GO\nDOWN", SPRAY), ("w_notsleep", "THEY DO NOT\nSLEEP", (24, 20, 18)), ("w_bitten", "BITTEN ->", SPRAY),
             ("w_clear", "17/10\nCLEAR\n0 FOUND", WHITE), ("w_x", "X", SPRAY), ("w_let", "LET ME OUT", BLOOD), ("w_mom", "MOM WE WENT\nTO THE PARK", WHITE), ("w_ran", "THEY LOCKED US IN", BLOOD),
             ("w_quiet", "BE QUIET\nSHE LISTENS", BLOOD), ("w_hold", "HOLD THE\nDOOR", SPRAY), ("w_boat", "BOAT AT DAWN", WHITE), ("w_voss", "VOSS KNEW", BLOOD), ("w_nohelp", "NO HELP\nIS COMING", SPRAY), ("w_water", "IT IS IN\nTHE WATER", BLOOD), ("w_forgive", "FORGIVE US", (24, 20, 18))):
    name, s, col = args
    write(name, s, col, 170, spray=col != BLOOD, seed=sum(map(ord, name)))
print(len(list(out.glob("*"))), "prints")
