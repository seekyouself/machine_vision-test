"""Founders Arcade: bridge hall, staff stairs, third floor (arcade, manager, beds, clinic, isolation, cinema), basement, freight lift, skybridge."""
import math
import random

import bpy

import aftermath as A
import interiors as I
import rooms_mall as R1
import sets as K
from interiors import RX, RY, S, at, flat, lathe, papers, pipe_run, put, quad, tube, wire
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont
from rooms_deep import bottles
from rooms_mall import (V3, band, bear, boxes, chairs, cot, counter, crate, d_glass, d_steel, fill, flood, globe, goods, hole, letters, neon, post, pr, rack, reg, rope, sheet, sheeted, shelf, shell, table, tape, themed)
from rooms_mall2 import COLD, GREEN, MOON, WARM, desk_lamp, dial, glow, lockers, monitor, pegtools, scol, spot, tubes

PY = "rooms_mall3.py"
R1.PRINTS.update({
    "ml_six": (900, 1000, "#d9d3bd", [("MAIN FUSE 60 A", "black", 84, "#9a1a14", .5, .10), ("FREIGHT LIFT\nPROJECTION\nDOOR ACCESS\nBASEMENT LIGHTS\nCOLD STORE\nFOUNTAIN", "bold", 54, "#1c1c1c", .38, .50), ("25\n15\n10\n10\n20\n15", "mono", 54, "#1c1c1c", .82, .50), ("ONE AMP OVER AND IT TRIPS", "bold", 40, "#9a1a14", .5, .91)], [("frame", .02, "#222")]),
    "ml_coin": (900, 700, "#2a0d34", [("COIN PALACE", "black", 120, "#ff5aa8", .5, .22), ("OPEN TILL MIDNIGHT", "bold", 58, "#7de8e0", .5, .46), ("Shelter children play free 4 - 6 pm", "bold", 40, "#f1ead6", .5, .74)], [("stars",)]),
    "ml_exitw": (900, 300, "#f1efe6", [("WHITE  >  BEDS", "black", 92, "#333", .5, .5)], [("frame", .03, "#333")]),
    "ml_rail": (1100, 300, "#1d2a22", [("BASEMENT  B1", "black", 110, "#e8e2cf", .5, .34), ("PLANT   LIFT   REFUSE   COLD STORE", "bold", 46, "#d9b45c", .5, .74)], []),
})


def hand(size):
    d = I.PRINTS.parent.parent
    for p in (d / "fonts" / "ttf", d / "assets" / "fonts"):
        for f in sorted(p.glob("*.ttf")) if p.exists() else ():
            if any(k in f.stem.lower() for k in ("hand", "marker", "caveat", "rock", "script", "kalam", "daylight", "shadows", "reenie", "covered")):
                return ImageFont.truetype(str(f), size)
    return ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-BoldItalic.ttf", size)


def screen_prints():
    """The cinema screen in three lights: white (both hands), blue filter (only the red writing), red filter (only the blue digits)."""
    if (I.PRINTS / "ml_scr_white.jpg").exists():
        return
    red, blue = [("GO UP TO 3", .30, 210), ("DON'T DRINK THE WATER", .52, 170), ("WAIT FOR DOCTOR", .74, 200)], [("7", .22, 620), ("2", .50, 620), ("4", .78, 620)]
    for name, bg, a, b in (("white", (226, 220, 200), (196, 26, 22), (32, 70, 190)), ("blue", (40, 72, 190), (8, 10, 34), None), ("red", (196, 34, 24), None, (26, 4, 8))):
        im = Image.new("RGB", (1800, 1000), bg)
        d = ImageDraw.Draw(im)
        if b:
            for t, x, s in blue:
                d.text((1800 * x, 500), t, font=hand(s), fill=b, anchor="mm", stroke_width=14, stroke_fill=b)
        if a:
            for t, y, s in red:
                L = Image.new("L", (1800, 1000), 0)
                ImageDraw.Draw(L).text((900, 1000 * y), t, font=hand(s), fill=255, anchor="mm", stroke_width=5, stroke_fill=255)
                im.paste(a, mask=L.rotate(random.Random(t).uniform(-3, 3), center=(900, 1000 * y)))
                r = random.Random(t)
                for _ in range(5):                                                # paint runs
                    x, y0, h = r.randrange(300, 1500), 1000 * y + 40, r.randrange(30, 120)
                    d = ImageDraw.Draw(im)
                    d.line([x, y0, x, y0 + h], fill=a, width=6)
        im.save(I.PRINTS / f"ml_scr_{name}.jpg", quality=90)


def poly(P, H, lower, upper=None, split=1.1, fl="lino", gaps=None, band_=None, ceil="tile", base="black", cmat="ceil", missing=.08):
    """Room with slanted walls. P runs clockwise on the plan (north up); gaps = {edge: [(metres along, width, height, kind, ...)]}. Returns W(edge, metres, height)."""
    x0, x1, z0, z1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)
    F = []
    for i, (a, b) in enumerate(zip(P, P[1:] + P[:1])):
        r = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))
        F.append(at(a[0], a[1], 0, r))
        K.slab(F[-1], math.dist(a, b), H + .4, lower, upper, split, (gaps or {}).get(i, ()), band=band_, base=base)
    I.floor(x0 - .1, z0 - .1, x1 + .1, z1 + .1, fl)
    if ceil == "tile":
        K.tile_ceiling(x0, z0, x1, z1, H, missing=missing, drooping=.02, mat=cmat)
    elif ceil:
        I.ceiling(x0, z0, x1, z1, H, ceil)
    fill(x0 + .1 * (x1 - x0), z0 + .1 * (z1 - z0), x1 - .1 * (x1 - x0), z1 - .1 * (z1 - z0), H)
    return lambda i, u, h=0.0: F[i] @ T((u, 0, h))


def inside(P, n):
    """Walk rectangles covering a polygon in n strips along z, kept .3 m off the slanted walls."""
    z0, z1, out = min(p[1] for p in P) + .25, max(p[1] for p in P) - .25, []
    for k in range(n):
        a, b = z0 + (z1 - z0) * k / n, z0 + (z1 - z0) * (k + 1) / n
        lo, hi = -1e9, 1e9
        for z in (a, (a + b) / 2, b):
            xs = sorted(p[0] + (q[0] - p[0]) * (z - p[1]) / (q[1] - p[1]) for p, q in zip(P, P[1:] + P[:1]) if (p[1] - z) * (q[1] - z) < 0)
            if len(xs) >= 2:
                lo, hi = max(lo, xs[0]), min(hi, xs[-1])
        if hi - lo > .9:
            out.append([round(lo + .28, 2), round(a, 2), round(hi - .28, 2), round(b + .02, 2)])
    return out


def facades():
    """Painted fronts for the city: six buildings with real window rows, and one long backdrop of the skyline with its smoke."""
    from PIL import ImageChops, ImageFilter
    names = [f"ml_front{k}" for k in range(6)]
    for k, n in enumerate(names):
        f = I.PRINTS / f"{n}.jpg"
        if f.exists():
            continue
        r = random.Random(40 + k)
        cols, rows = (9, 12, 7, 10, 14, 8)[k], (12, 16, 9, 14, 18, 11)[k]
        W_, H_ = 1000, int(1000 * rows * 1.15 / cols * .9)
        base = ((58, 34, 28), (50, 50, 54), (66, 56, 44), (46, 34, 32), (40, 44, 52), (62, 46, 34))[k]
        im = Image.new("RGB", (W_, H_), base)
        d = ImageDraw.Draw(im)
        for _ in range(9000):
            x, y, q = r.randrange(W_), r.randrange(H_), r.uniform(.75, 1.2)
            d.rectangle([x, y, x + r.randrange(6, 26), y + 5], fill=tuple(int(c * q) for c in base))
        cw, ch = W_ / cols, H_ / rows
        lit_rows = {r.randrange(rows) for _ in range(3)}
        glow_ = Image.new("RGB", (W_, H_))
        g = ImageDraw.Draw(glow_)
        fire = {(r.randrange(cols), r.randrange(rows)) for _ in range(3)} if k in (0, 3, 5) else set()
        for j in range(rows):
            y0 = j * ch
            d.rectangle([0, y0 + ch * .93, W_, y0 + ch], fill=tuple(int(c * 1.35) for c in base)), d.line([0, y0 + ch, W_, y0 + ch], fill=(10, 9, 9), width=3)
            for i in range(cols):
                a, b, c, e = i * cw + cw * .22, y0 + ch * .20, i * cw + cw * .78, y0 + ch * .82
                d.rectangle([a - 6, b - 6, c + 6, e + 9], fill=tuple(int(q * 1.45) for q in base))
                col = (12, 14, 20)
                if (i, j) in fire:
                    col = (255, 150, 40)
                    g.ellipse([a - cw * .7, b - ch * 1.6, c + cw * .7, e], fill=(255, 96, 16))
                    d.polygon([(a, b), (c, b), (c + 14, b - ch * .9), (a - 10, b - ch * .8)], fill=(10, 8, 8))
                elif r.random() < (.62 if j in lit_rows else .09):
                    col = r.choice(((244, 186, 104), (232, 160, 84), (250, 208, 140), (170, 196, 214)))
                    q = r.uniform(.45, 1)
                    col = tuple(int(v * q) for v in col)
                    g.rectangle([a, b, c, e], fill=tuple(int(v * .5) for v in col))
                d.rectangle([a, b, c, e], fill=col)
                if sum(col) > 200 and r.random() < .6:                            # blind, curtain or somebody's shelf
                    d.rectangle([a, b, c, b + (e - b) * r.uniform(.2, .6)], fill=tuple(int(v * .55) for v in col))
                d.line([(a + c) / 2, b, (a + c) / 2, e], fill=(20, 18, 18), width=5), d.line([a, (b + e) / 2, c, (b + e) / 2], fill=(20, 18, 18), width=4)
        im = ImageChops.screen(im, glow_.filter(ImageFilter.GaussianBlur(26)))
        im.save(f, quality=88)
    f = I.PRINTS / "ml_skyline.jpg"
    if not f.exists():
        r = random.Random(8)
        W_, H_ = 4000, 1100
        im = Image.new("RGB", (W_, H_))
        d = ImageDraw.Draw(im)
        for y in range(H_):
            t = (y / H_) ** 2.2
            d.line([0, y, W_, y], fill=(int(20 + 120 * t), int(24 + 44 * t), int(40 + 6 * t)))
        hot = [(520, 1.0), (1240, .6), (1900, 1.2), (2500, .5), (3080, 1.0), (3700, .7)]
        g = Image.new("RGB", (W_, H_))
        e = ImageDraw.Draw(g)
        for x, k in hot:
            for q in range(6):
                z = (1 - q / 6)
                e.ellipse([x - 420 * k * z, 900 - 380 * k * z, x + 420 * k * z, 900 + 380 * k * z], fill=(int(60 + 190 * (1 - z)), int(22 + 90 * (1 - z)), 12))
        im = ImageChops.screen(im, g.filter(ImageFilter.GaussianBlur(70)))
        for x, k in hot:                                                         # columns of smoke leaning with the wind, lit from below
            sm, sh = Image.new("L", (W_, H_), 0), Image.new("RGB", (W_, H_))
            a, b = ImageDraw.Draw(sm), ImageDraw.Draw(sh)
            for q in range(150):
                t = q / 150
                u, v, w = x + 620 * t ** 1.5 + r.gauss(0, 20 + 90 * t), 900 - 1000 * t, (24 + 150 * t) * k ** .5 * r.uniform(.6, 1.1)
                l = (1 - t) ** 2.4
                a.ellipse([u - w, v - w * .8, u + w, v + w * .8], fill=int(235 - 90 * t)), b.ellipse([u - w, v - w * .8, u + w, v + w * .8], fill=tuple(int(p + q_ * l * r.uniform(.6, 1.1)) for p, q_ in ((17, 170), (16, 66), (20, 14))))
            im.paste(sh.filter(ImageFilter.GaussianBlur(9)), mask=sm.filter(ImageFilter.GaussianBlur(16)))
        d = ImageDraw.Draw(im)
        for lo, hi, c, p in ((640, 860, (34, 26, 30), .05), (760, 960, (20, 17, 22), .09), (880, 1020, (10, 10, 14), .12)):
            u = -30
            while u < W_:
                w, y = r.randrange(50, 170), r.randrange(lo, hi)
                d.rectangle([u, y, u + w, H_], fill=c)
                if r.random() < .3:
                    d.rectangle([u + w * .3, y - 26, u + w * .5, y], fill=c), d.line([u + w * .7, y - 60, u + w * .7, y], fill=c, width=4)
                for a in range(u + 8, u + w - 10, 15):
                    for b in range(y + 10, H_, 20):
                        if r.random() < p:
                            d.rectangle([a, b, a + 6, b + 9], fill=r.choice(((236, 172, 90), (214, 140, 70), (150, 170, 190))))
                u += w + r.choice((0, 0, 0, 20))
        fl = Image.new("RGB", (W_, H_))
        e = ImageDraw.Draw(fl)
        for x, k in hot:
            for _ in range(34):
                u, h, w = x + r.gauss(0, 60 * k), r.uniform(30, 190) * k, r.uniform(7, 20)
                e.polygon([(u - w, 960), (u + r.gauss(0, 14), 960 - h), (u + w, 960)], fill=(255, r.randrange(90, 190), 44))
        im = ImageChops.screen(im, fl.filter(ImageFilter.GaussianBlur(5)))
        im.filter(ImageFilter.GaussianBlur(1.2)).save(f, quality=90)
    for n in names:
        I.printed(n, n + ".jpg", .85, .9, emit=.85) if n not in MATS else None
    I.printed("ml_skyline", "ml_skyline.jpg", 1, 0, emit=.95) if "ml_skyline" not in MATS else None


def city(x0, x1, z, y0, seed=4):
    """The burning city north of the bridge: painted skyline far off, two rows of modelled blocks with painted fronts, fires and smoke between them."""
    r = random.Random(seed)
    facades()
    if "ctower" not in MATS:
        plain("ctower", (.030, .030, .036), .9), plain("cwin", (1, .72, .38), .5, emit=2.2), plain("cfire", (1, .30, .06), .5, emit=9), plain("cred", (1, .04, .02), .5, emit=30)
    o = quad(at((x0 + x1) / 2 - 10, z - 88, y0 + 24), 250, 69, "ml_skyline")
    o.visible_diffuse = o.visible_shadow = False
    k = 0
    for d, lo, hi, xa, xb in ((17, 8, 13, x0 - 34, x1 - 3), (34, 14, 23, x0 - 48, x1 + 30)):
        x = xa
        while x < xb:
            b, h, q = r.uniform(8, 13), r.uniform(lo, hi), z - d - r.uniform(0, 4)
            box(Matrix(), (x, -q, y0), (x + b, -q + 7, y0 + h), MATS["ctower"]), box(Matrix(), (x - .25, -q - .35, y0 + h - .5), (x + b + .25, -q + .2, y0 + h + .15), MATS["concgrey"], .03)
            quad(at(x + b / 2, q + .02, y0 + h / 2), b, h - .5, f"ml_front{k % 6}")
            if k % 2:
                box(Matrix(), (x + b * .2, -q + 1.5, y0 + h), (x + b * .45, -q + 4, y0 + h + 2.2), MATS["ctower"])
            else:                                                                # water tank on legs
                cylinder(at(x + b * .7, q - 2.5, y0 + h + 1.6), 1.1, 1.9, MATS["ctower"], n=16), cylinder(at(x + b * .7, q - 2.5, y0 + h + 3.5), 1.2, .7, MATS["ctower"], .05, 16)
                for u in (-.8, .8):
                    for v in (-.8, .8):
                        box(at(x + b * .7 + u, q - 2.5 + v, y0 + h), (-.06, -.06, 0), (.06, .06, 1.7), MATS["ctower"])
            k += 1
            x += b + r.choice((.1, .1, 2.6, 4.0))
    for x, d, s in ((x0 - 6, 13, 1.0), (x0 + 11, 14, 1.3), (x0 + 19, 27, 1.8)):
        for q in range(12):
            h = r.uniform(1.4, 3.6) * s
            lathe(at(x + r.gauss(0, 1.3 * s), z - d + r.gauss(0, .5), y0), [(0, 0), (.42 * s, h * .12), (.34 * s, h * .4), (.12 * s, h * .75), (0, h)], MATS["cfire"], 8)
        lamp("POINT", V3(x, y0 + 4, z - d + 2.5), 5200 * s, (1, .38, .11), 1.2)
    for x, q in ((x0 + 3, 11), (x0 + 8.5, 12.4), (x0 + 15.5, 10.6)):
        put("covered_car", (x, z - q, y0, r.uniform(60, 120)))


def station_front(x, y0):
    """West front of the TV station that the bridge runs into: lit floors, sign, and the big clock beside the bridge."""
    facades()
    F = at(x, 0, y0, -90)                                                         # local x runs south to north? positive is north
    for a, b in ((-30, -1.9), (1.9, 34)):
        box(F, (a, 0, 0), (b, 6, 21), MATS["concgrey"])
    box(F, (-1.9, 0, 12.7), (1.9, 6, 21), MATS["concgrey"])
    sgn = 1 if (F @ Vector((1, 0, 0))).y > 0 else -1
    X = lambda north: north * sgn
    for k in range(12):                                                          # piers and window bands
        u = X(3.0 + k * 2.6)
        box(F, (u - .22, -.35, 0), (u + .22, 0, 20.4), MATS["mcreamst"], .03)
    for h in (4.2, 7.6, 14.6, 18.0):
        for k in range(11):
            u = X(4.3 + k * 2.6)
            on = (k * 5 + int(h)) % 4 == 0 or h == 14.6 and k < 5
            box(F, (u - .95, -.10, h), (u + .95, -.02, h + 2.0), MATS["cwin" if on else "mblack"]), box(F, (u - .03, -.14, h), (u + .03, -.09, h + 2.0), MATS["miron"]), box(F, (u - 1.05, -.24, h - .16), (u + 1.05, 0, h), MATS["mcreamst"], .02)
    C = F @ T((X(8.2), -.55, 11.5))
    cylinder(C @ RX(-90), 1.95, .5, MATS["ironplate"], n=48), dial(C @ S(9.5) @ T((0, .0, 0)), .165, 5, 5, "mgold"), lamp("AREA", C @ Vector((0, -1.6, -1.4)), 90, (1, .9, .7), 1.2, aim=C.translation)
    letters(F @ T((X(18.0), -.45, 12.0)), "CHANNEL 9", 1.5, "ntube_p", "black", .08), box(F, (min(X(3), X(34)), -.9, 20.4), (max(X(3), X(34)), .3, 21.2), MATS["mcreamst"], .05)
    lamp("AREA", F @ Vector((X(10), -7, 1.5)), 1500, (1, .52, .22), 7, aim=F @ Vector((X(10), 0, 12)))
    for a in (-1.6, 1.6):
        tube([F @ Vector((X(12) + a, 3, 21)), F @ Vector((X(12), 3, 40))], .09, MATS["iron"])
    for h in (28, 34, 40):
        lathe(F @ T((X(12), 2.8, h)), [(0, -.25), (.25, 0), (0, .25)], MATS["cred"], 10)


# ================================================================= second floor, east
BP = [(50.5, -6.1), (52.7, -4.9), (53.4, -7.0), (61.2, -2.5), (56.6, 13.6), (50.5, 11.2)]


def room_bridge():
    H = 4.4
    n = 30.0
    W = poly(BP, H, "mcreamst", "mcream", 1.2, "mterr", {2: [(5.4, 1.8, 2.4, hole)], 3: [(6.0, 1.7, 2.4, K.door_swing, "miron", True), (8.0, 1.7, 2.4, K.door_swing, "miron", True)], 5: [(11.2, 1.6, 2.3, hole)]}, "mgold", "mcream", "mdark")
    # skybridge portal: sign, key panel with two slots, the lamp over it
    sheet(W(2, 5.4, 2.92), "ml_bridge", 3.4, emit=.5)
    for s in (-1.02, 1.02):
        box(W(2, 5.4 + s), (-.10, -.10, 0), (.10, 0, 2.6), MATS["stainless"], .01)
    G = W(2, 3.55, 1.25)
    box(G, (-.24, -.12, -.30), (.24, 0, .32), MATS["ironplate"], .02), box(G, (-.18, -.125, .10), (.18, -.12, .26), MATS["exitglow" if "exitglow" in MATS else "redglow"])
    for x in (-.10, .10):
        box(G, (x - .05, -.14, -.16), (x + .05, -.12, -.02), MATS["mblack"], .004), box(G, (x - .03, -.145, -.10), (x + .03, -.138, -.085), MATS["redglow"])
    lamp("SPOT", G @ Vector((0, -.9, 1.5)), 60, WARM, .05, aim=G @ Vector((0, 0, 0)), angle=60, blend=.6)
    # upper-street doors: chained from outside, furniture piled up against them, boards, the crowd's leavings
    for u in (6.0, 8.0):
        for q in (-.4, .4):
            sheet(W(3, u + q, 1.75) @ T((0, -.03, 0)), "ml_notice", .4, rnd.uniform(-4, 4))
        letters(W(3, u, 2.7), "MARKET STREET", .22, "mgold", "serif", .02)
    A.mark(W(3, 7.0, 1.3) @ T((0, -.05, 0)), "hands", 1.5, 0), A.mark(W(3, 3.2, 1.9), "w_let", 2.0, 2), A.trace(57.5, 5.5, "drag1", 1.2, 100)
    for x, z, a, t in ((56.9, 6.2, 60, 88), (56.4, 7.6, 100, 90), (57.3, 4.6, 20, 80)):
        A.drop("painted_wooden_bench", x, z, a, (t, 0), s=.9)
    A.corpse("prone_man", 56.9, 5.3, 80, pool=1.0), A.corpse("sit_woman", 57.7, 3.1, -70, pool=.6), A.corpse("prone_woman", 55.6, 8.6, 120, pool=1.0)
    for k in range(7):
        A.shoe(56.0 + rnd.uniform(-1.2, .9), 6.5 + rnd.uniform(-2, 2), side=k % 2 == 0)
    # information desk under a chandelier, wall of the missing
    counter(at(53.4, 2.6, 0, 70), 2.6, .7, 1.05, "mahogany"), sheet(at(53.4, 2.6) @ RZ(70) @ T((0, -.31, .58)), "ml_dir", .72), papers(53.4, 2.7, 1.055, 5, .2), desk_lamp(53.3, 3.4, 1.05, 200, 26)
    for x, z, on in ((54.6, -1.8, 1), (55.4, 3.6, 0), (54.2, 7.8, 1)):
        for a in range(4):
            q = at(x, z, H - 1.0, a * 90)
            tube([q @ Vector((0, 0, .1)), q @ Vector((.3, 0, 0)), q @ Vector((.42, 0, .16))], .014, MATS["mgold"]), globe(q @ T((.42, 0, .28)), on and a != 2, 0, .11)
        tube([V3(x, H - .9, z), V3(x, H, z)], .015, MATS["mgold"]), glow((x, H - 1.2, z), 120 if on else 0, WARM, .3) if on else None
    for i in range(6):
        for j in range(2):
            A.picture(W(4, 1.0 + i * .52, 1.45 + .55 * j), rnd.choice(("photo0", "photo1", "photo2", "photo3", "photo4", "photo5", "kid1", "lower_missing2")), .36, rnd.uniform(-5, 5))
    A.candles(52.3, 11.2, 8, .3, 0, .8, 14), put("fern_02", (51.2, 10.2)), put("Sofa_01", (51.3, 6.6, 0, 90), s=.9), put("Sofa_01", (51.3, 9.0, 0, 90), s=.9), bear(51.35, 8.7, 80, .3, .42), A.luggage(53.2, 6.9, 30), put("vintage_suitcase", (52.4, 5.4, 0, 60)), flat(54.6, 1.6, .004, 3.0, 5.0, "rug_red", 20), band(54.8, 5.2, "B"), band(55.0, 5.4, "Y"), scol(55.6, -3.2, H, .22), scol(53.0, 8.9, H, .22)
    rope([(56.2, -2.7), (57.3, -1.3)]), rope([(58.6, -1.6), (58.0, -.6)]), put("metal_office_desk", (59.2, -.6, 0, -106), s=.9), put("clipboard", at(59.1, -.5, .70, -80))
    # sky-blue light through the portal and the fan-light over the street doors
    box(W(3, 7.0, 3.1), (-2.2, -.02, 0), (2.2, 0, .85), MATS["mdusk"]), [box(W(3, 4.8 + k * .73, 3.1), (-.03, -.04, 0), (.03, 0, .85), MATS["miron"]) for k in range(7)]
    lamp("AREA", W(3, 7.0, 3.4) @ Vector((0, -.2, 0)), 170, MOON, 2.4, aim=V3(54, 0, 4)), lamp("AREA", W(2, 5.4, 1.4) @ Vector((0, .5, 0)), 60, MOON, 1.5, aim=V3(55, .2, 1))


reg("m_bridge", "连廊大厅", room_bridge,
    [((51.0, 3.3, 10.4), (56.2, .9, 1.0), 23), ((60.2, 2.9, -1.4), (54.0, .8, 4.6), 23), ((51.0, 2.9, -4.8), (57.6, 1.0, -1.8), 23), ((52.6, 1.5, 4.6), (58.6, 1.4, -2.9), 28), ((55.9, 3.6, 12.2), (54.6, .5, 4.5), 23)],
    inside(BP, 7), [("m_ring2", 50.5, 0, 90, 1.6), ("skywalk", 58.08, -4.3, -30, 1.8)],
    [(53.4, 2.6, 1.07, "问讯台上"), (51.4, 6.6, .45, "沙发上"), (52.4, 5.4, .3, "行李箱旁"), (59.1, -.4, .72, "连廊口的登记桌上")],
    [(56.55, -5.1, "连廊的面板：两个密钥插槽"), (59.0, 5.0, "通往市场街的大门：从外面锁死，里面全是手印"), (57.9, 1.6, "墙上的字：放我们出去"), (52.6, 11.8, "寻人照片和蜡烛"), (54.8, 5.2, "剪断的蓝腕带")],
    [(55.0, 4.4)], ["二楼消防卷帘 6 号从大厅一侧落在 (50.5,0) 宽1.6 高2.3", "连廊门（两扇）(58.08,-4.30) 宽1.8 高2.4，墙面朝向西南30度", "面板灯：红变绿 (56.5,-5.2) 高1.4"], level=2, look=dict(target=.18, warm=1.2), py=PY)


def sole(x, z, y, rot, right, m="soleb"):
    """One small, even shoe print: ball and heel."""
    if m not in MATS:
        plain(m, (.060, .006, .004), .35, coat=.4)
    M, s = at(x, z, y, rot), 1 if right else -1
    for cy, a, b in ((.055, .036, .070), (-.075, .026, .034)):
        mesh("sole", [(s * .006 * (cy > 0) + a * math.cos(k * math.pi / 8), cy + b * math.sin(k * math.pi / 8), 0) for k in range(16)], [tuple(range(16))], M, MATS[m])


def staff2Y(x, z):
    return 0.0 if x < 41.5 else (4.6 if x > 48.3 or z < 10.9 else (x - 41.5) / 6.8 * 4.6)


def room_staff2():
    """Two landings joined by one long flight; the upper gallery turns back over the cage store."""
    U, H = 4.6, 7.4
    P = lambda s, x0, z0, x1, z1, g=(), h=H: K.slab(I.wall_frame(s, x0, z0, x1, z1), abs(x1 - x0) if s in "NS" else abs(z1 - z0), h, "paintgreen", "paintcream", 1.3, g, band="yellowline", base="black")
    I.floor(37.0, 5, 41.5, 12.9, "mdock"), I.ceiling(37.0, 4.9, 50.6, 13.0, H, "concbase")
    P("N", 37.0, 5, 42.2, 5, [(2.5, 1.2, 2.1, d_steel, "ml_staff")]), P("W", 37.0, 5, 37.0, 12.9), P("S", 37.0, 12.9, 50.5, 12.9), P("N", 41.5, 5, 50.5, 5, h=U)
    N = at(42.2, 5, U)
    K.slab(N, 8.3, H - U, "paintgreen", "paintcream", 1.3, [(1.5, 1.2, 2.1, d_steel, "ml_staff")], band="yellowline", base="black"), K.slab(at(50.5, 5, U, -90), 7.9, H - U, "paintgreen", "paintcream", 1.3, [(6.9, 1.1, 2.1, d_steel, None, "enamelred")], band="yellowline", base="black"), K.slab(at(50.5, 5, 0, -90), 7.9, U, "paintgreen")
    letters(at(50.45, 11.9, U + 2.3, -90), "PROJECTION", .16, "mwhite", "bold", .004), letters(at(39.5, 5.0, 2.4), "2", .5, "mwhite", "black", .004), letters(at(45.2, 5.0, U + 1.75), "3", .7, "mwhite", "black", .004)
    box(Matrix(), (42.2, -7.2, U - .22), (50.5, -5, U), MATS["mdock"]), box(Matrix(), (48.3, -12.9, U - .22), (50.5, -7.2, U), MATS["mdock"])
    box(Matrix(), (41.45, -10.9, 0), (41.55, -5, 2.6), MATS["paintcream"]), box(Matrix(), (41.44, -10.9, 0), (41.56, -5, 1.3), MATS["concgrey"]), box(Matrix(), (42.1, -7.2, 0), (42.2, -5, U), MATS["paintcream"])
    n = 26
    for i in range(n):
        x = 41.5 + i * 6.8 / n
        box(Matrix(), (x, -12.9, max(0, i * U / n - .25)), (x + 6.8 / n + .02, -10.9, (i + 1) * U / n), MATS["concgrey"], .008), box(Matrix(), (x - .005, -12.88, (i + 1) * U / n - .03), (x + .045, -10.92, (i + 1) * U / n + .004), MATS["yellowline" if i % 5 == 0 else "iron"])
    tube([V3(41.5, 1.0, 12.8), V3(48.3, U + 1.0, 12.8)], .022, MATS["rustpaint"]), tube([V3(41.5, 1.0, 10.95), V3(48.3, U + 1.0, 10.95)], .022, MATS["rustpaint"])
    for i in range(0, n + 1, 3):
        x = 41.5 + i * 6.8 / n
        tube([V3(x, i * U / n, 10.95), V3(x, i * U / n + 1.0, 10.95)], .014, MATS["rustpaint"])
    K.rail([(42.25, U, 7.15), (48.35, U, 7.15), (48.35, U, 10.9)])
    I.floor(41.55, 7.2, 48.3, 10.9, "mdock")                                      # the pit below: folded cots and crates, seen through the rail
    for k in range(5):
        crate(43.0 + k * .9, 8.2 + .5 * (k % 2), rnd.uniform(-10, 10)), crate(43.1 + k * .9, 8.2 + .5 * (k % 2), rnd.uniform(-10, 10), .39)
    put("wheelchair_01", (46.9, 9.9, 0, 200)), A.body_bag(44.6, 9.9, 80), A.body_bag(44.7, 10.3, 86)
    # the nurse's prints come down the stairs in pairs and turn to the door; hers are small and even
    for k in range(26):
        x = 41.5 + (k + .5) * 6.8 / n
        if k % 2 == 0 or k > 22:
            sole(x + .02, 11.75 + (.09 if k % 4 else -.09), (k + 1) * U / n + .006, 90, k % 4 == 0)
    for k in range(4):
        sole(48.6 + k * .42, 11.75 + (.09 if k % 2 else -.09), U + .006, 90, k % 2 == 0)
    pts = [(41.2, 11.75), (40.7, 11.6), (40.3, 11.2), (40.05, 10.6), (39.9, 9.95), (39.8, 9.3), (39.7, 8.65), (39.65, 8.0), (39.6, 7.35), (39.55, 6.7), (39.5, 6.05), (39.5, 5.5)]
    for k, ((x, z), (u, v)) in enumerate(zip(pts, pts[1:])):
        a = math.atan2(-(v - z), u - x)
        sole(x - .09 * math.sin(a) * (1 if k % 2 else -1), z - .09 * math.cos(a) * (1 if k % 2 else -1), .007, math.degrees(a) - 90, k % 2 == 0)
    # the queue went up here: barriers, a trolley of tubes, rolls of bands, a cold box set down half way
    rope([(40.75, 7.3), (40.75, 8.7), (40.75, 10.1)]), chairs([(38.1, 7.1, 80), (38.1, 6.4, 95)], "SchoolChair_01")
    G = at(38.75, 10.2, 0, 70)
    for z in (.30, .82):
        box(G, (-.40, -.25, z), (.40, .25, z + .03), MATS["stainless"], .008)
    for u in (-.37, .37):
        for v in (-.22, .22):
            cylinder(G @ T((u, v, .06)), .014, 1.0, MATS["chrome"], n=10), cylinder(G @ T((u - .015, v, .05)) @ RY(90), .05, .03, MATS["rubber"], n=14)
    tube_rack(G @ T((-.1, .08, .85))), band_roll(G @ T((.25, -.10, .85)), "B"), band_roll(G @ T((.06, -.13, .85)), "W"), tube_rack(G @ T((0, 0, .33)), full=.3)
    cold_box(40.9, 6.5, -70), band_roll(at(39.9, 8.2, 0, 40), "Y")
    for k in range(10):
        band(39.4 + rnd.gauss(0, .5), 8.3 + rnd.gauss(0, .7), "WYB"[k % 3], .002)
    # stairwell furniture: ducts, hose, a dropped stretcher, notices, arrows painted on the wall by the escorts
    box(Matrix(), (37.3, -9.6, 6.85), (50.4, -9.0, 7.28), MATS["ironplate"], .02), [box(Matrix(), (37.3 + k * 1.3, -9.63, 6.82), (37.36 + k * 1.3, -8.97, 7.3), MATS["ironplate"]) for k in range(11)]
    G = at(41.45, 7.9, 0, -90)
    sheet(G @ T((.9, 0, 1.75)), "ml_blood", .8, -1), sheet(G @ T((-1.7, 0, 1.7)), "ml_notice", .5, 2), box(G @ T((-.5, 0, 1.55)), (-.6, -.04, 0), (.6, 0, .09), MATS["bench"], .005)
    for k, m in enumerate(("linen", "clothB", "linen", "mblanket")):
        cylinder(G @ T((-.95 + k * .3, -.04, 1.59)) @ RX(90), .012, .07, MATS["steel"], n=8), I.curtain(G @ T((-.95 + k * .3, -.10, 0)), .24, .72 + .1 * (k % 2), 1.60, m, 3, .035)
    spot((39.2, 3.6, 7.4), (41.4, 1.2, 7.9), 45, COLD, .1, 80)
    G = at(37.0, 12.0, 1.0, 90)
    box(G, (-.35, -.16, 0), (.35, 0, .75), MATS["enamelred"], .02), box(G, (-.29, -.165, .06), (.29, -.155, .69), MATS["glassm"]), letters(G @ T((0, -.17, .84)), "FIRE HOSE", .09, "enamelred", "bold", .003)
    for k in range(3):
        G = at(47.4 - k * 2.2, 12.89, staff2Y(47.4 - k * 2.2, 11.8) + 1.75, 180)
        box(G, (-.35, -.006, -.05), (.18, 0, .05), MATS["wbB"]), mesh("ah", [(.18, -.007, -.14), (.42, -.007, 0), (.18, -.007, .14)], [(0, 1, 2)], G, MATS["wbB"])
    letters(at(41.0, 12.89, 2.3, 180), "BLUE BANDS THIS WAY UP", .16, "wbB", "black", .003), sheet(at(38.6, 12.89, 1.7, 180), "ml_safe", .7), sheet(at(37.0, 6.2, 1.7, 90), "ml_notice", .5, 2), sheet(at(50.49, 9.2, U + 1.7, -90), "ml_line", .8, 1), sheet(at(48.9, 5.01, U + 1.65), "ml_blood", .55, -2)
    A.garment(45.4, 6.2, "linen", y=U, s=1.5), papers(44.6, 6.3, U + .004, 6, .4), A.trace(49.4, 8.6, "drag1", .9, 0, U), A.hospital_bed(at(48.95, 9.4, U, 176), "linen", bare=True)
    lockers(at(37.0, 8.4, 0, 90), 6, open_=(1, 4)), put("metal_trash_can", (37.5, 12.4), only="metal_trash_can_rust"), put("cardboard_box_01", (40.9, 5.55, 0, 6)), A.garment(38.6, 9.4, "linen"), put("medical_box", (40.9, 9.9, 0, 20)), papers(39.4, 9.8, .003, 7, .4), chairs([(38.0, 11.9, 120)], "SchoolChair_01"), sheet(at(40.6, 12.89, 1.6, 180), "ml_tags", .7, 2)
    A.corpse("sit_medic", 49.9, 6.0, -60, y=U, pool=.6), put("tool_cart", (50.0, 8.6, U, -90)), sheet(at(47.6, 5.01, U + 1.6), "ml_bio", .5), band(46.4, 6.6, "W", U), band(46.55, 6.4, "W", U), band(46.2, 6.5, "B", U), A.mark(at(46.4, 5.0, U + 1.4), "handdrag", .7, 4), tape((42.4, 7.12), (45.4, 7.12), U + .8)
    pipe_run([(37.3, 7.1, 12.75), (50.3, 7.1, 12.75)], .07, "rust"), pipe_run([(37.15, .1, 12.7), (37.15, 7.3, 12.7)], .05, "rust")
    fill(37, 5, 41.5, 12.9, 6.5, 1.6), fill(42, 5, 50.5, 12.9, 7.3), K.tube_light(at(39.3, 8.6, 3.2, 90), 1.2, 1, hang=0), [tube([V3(39.3, 3.25, z), V3(39.3, H, z)], .004, MATS["steel"]) for z in (8.1, 9.1)], K.tube_light(at(45.0, 12.0, H - .1), 1.2, .8), K.tube_light(at(46.2, 6.1, H - .1), 1.2, 1), K.caged_bulb(at(50.45, 10.4, U + 2.2, -90) @ RX(90), 16, True, (1, .15, .06))
    glow((45, 1.6, 9.0), 10, (.6, .8, 1), .2)


reg("m_staff2", "二三楼员工楼梯", room_staff2,
    [((37.5, 2.5, 5.6), (40.3, .7, 9.8), 23), ((37.4, 2.7, 12.4), (44.6, 2.0, 11.2), 25), ((49.9, 7.0, 12.3), (43.2, 3.4, 11.6), 25), ((50.0, 6.9, 5.5), (45.0, 5.1, 6.9), 24)],
    [[37.55, 5.2, 41.35, 12.7], [41.3, 11.1, 48.4, 12.7], [48.45, 5.2, 50.3, 12.7], [42.4, 5.2, 50.3, 7.0]],
    [("m_ring2", 39.5, 5, 0, 1.2), ("m_ring3", 43.7, 5, 0, 1.2), ("m_proj", 50.5, 11.9, -90)],
    [(40.9, 9.9, .25, "楼梯脚的药箱"), (50.0, 8.6, .9, "三楼平台的推车上")],
    [(45.0, 11.8, "楼梯上的鞋印：护士鞋，步子又小又匀，从三楼一路下来"), (46.3, 6.5, "两条白腕带和一条剪断的蓝腕带：有人在这里换过"), (44.6, 7.2, "栏杆下面堆着公司的箱子和装好的尸袋")],
    [], [], staff2Y, "x<41.5?0:(x>48.3||z<10.9?4.6:(x-41.5)/6.8*4.6)", level=2, weather=dict(dust=.4, grime=.85, fade=.15), look=dict(target=.17, sat=.95), py=PY)


# ================================================================= third floor
def cabinet(x, z, rot, k, on=True):
    cabinet_at(at(x, z, 0, rot), k, on)


def cabinet_at(M, k, on=True):
    """Arcade cabinet facing M's -y."""
    side, col = ("mcA", "mcB", "mcD", "mpink", "mteal")[k % 5], ((1, .2, .5), (.2, .8, 1), (1, .6, .15), (.4, 1, .5))[k % 4]
    prof = [(-.40, 0), (.40, 0), (.40, 1.85), (-.30, 1.85), (-.36, 1.55), (-.10, 1.42), (-.02, .98), (-.40, .86)]
    for s in (-.36, .33):
        mesh("side", [(s + q, a, b) for q in (0, .03) for a, b in prof], [tuple(range(7, -1, -1)), tuple(range(8, 16))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)], M, MATS[side])
    box(M, (-.33, -.36, 0), (.33, .38, .84), MATS["mblack"]), mesh("deck", [(-.33, -.38, .86), (.33, -.38, .86), (.33, -.02, .97), (-.33, -.02, .97)], [(0, 1, 2, 3)], M, MATS["stainless"]), box(M, (-.33, .0, .97), (.33, .38, 1.84), MATS["mblack"])
    g = f"ml_game{1 + k % 2}"
    quad(M @ T((0, -.075, 1.20)) @ RX(-10), .56, .42, pr(g, 1.6) if on else "mblack")
    sheet(M @ T((0, -.335, 1.69)) @ RX(10), "ml_coin", .62, emit=1.0 if on else 0) if k % 3 == 0 else box(M @ T((0, -.33, 1.69)) @ RX(10), (-.33, 0, -.13), (.33, .01, .13), MATS[("ntube_p", "ntube_t", "ntube_y")[k % 3] if on and k % 2 else "mcE"])
    for s in (-.16, .14):
        cylinder(M @ T((s, -.24, .90)), .008, .10, MATS["steel"], n=8), lathe(M @ T((s, -.24, 1.01)), [(0, -.02), (.02, 0), (0, .02)], MATS["enamelred"], 10)
        for q in range(3):
            cylinder(M @ T((s + .05 + q * .035, -.22, .905)), .012, .012, MATS[("enamelred", "yellowline", "mteal")[q]], n=10)
    box(M, (-.14, -.365, .30), (.14, -.355, .62), MATS["ironplate"], .005)
    if on:
        lamp("POINT", M @ Vector((0, -.45, 1.25)), 9, col, .15)


def room_arcade():
    H = 3.1
    PL = [(-6.5, -13.5), (4, -13.5), (4, -5), (0, -5), (0, 4.8), (-6.5, 4.8)]
    W = poly(PL, H, "mblack", "mcB", 1.0, "mcarpet", {3: [(5.0, 1.6, 2.3, hole)]}, "ntube_p", "mblack")
    neon(W(0, 5.2, 2.45), "COIN PALACE", .62, "ntube_p", (1, .12, .4), 60), neon(W(5, 9.0, 2.3), "TOP SCORE", .42, "ntube_t", (.1, .9, .85), 40)
    k = 0
    for x in (-5.6, -4.7, -3.8, -2.9, -1.2, -.3, .6, 1.5, 2.4):
        k += 1
        cabinet(x, -13.05, 0 + rnd.uniform(-3, 3), k, k in (2, 3, 6, 9))
    for z, s in ((-10.9, 0), (-10.0, 0), (-7.4, 1), (-6.5, 1), (-2.6, 0), (-1.7, 1), (.9, 0), (1.8, 1)):
        k += 1
        cabinet(-6.05, z, 90, k, s)
    for i, z in enumerate((-10.6, -9.7, -8.8)):                                   # island back to back; one pushed over
        k += 1
        cabinet(-1.6, z, 90 * 1, k, i == 1), cabinet(-.75, z, -90, k + 2, i != 1)
    for z in (-11.0, -8.0):
        cabinet(3.5, z, -90, k + int(z), z > -9)
    # air hockey used as an operating table, prize counter with bears, change booth
    box(at(-3.6, -7.0), (-1.1, -.6, .5), (1.1, .6, .82), MATS["mcB"], .03), box(at(-3.6, -7.0), (-1.02, -.52, .82), (1.02, .52, .825), MATS["mwhite"]), A.garment(-3.4, -7.0, "linen", y=.83, s=1.6), flat(-3.7, -7.0, .835, .7, .5, "blood"), put("medical_box", at(-4.5, -6.8, .83, 20), s=.7), glow((-3.6, 1.7, -7.0), 14, WARM, .1)
    for x in (-4.4, -2.8):
        box(at(x, -7.0), (-.1, -.4, 0), (.1, .4, .5), MATS["mblack"])
    counter(at(2.0, -5.85, 0, 180), 3.2, .55, 1.0, "mcA", "mblack", glass=True), shelf(at(2.0, -5.0, 0, 180), 3.2, .32, 2.2, 5, "mblack", .5, size=(.10, .22))
    for i in range(6):
        bear(.7 + i * .5, -5.2, 180 + rnd.uniform(-20, 20), .26, 1.35)
    cabinet(-3.9, 4.2, 180, 4, True), cabinet(-3.0, 4.2, 180, 7, False), put("bar_chair_round_01", (-3.9, 3.3), s=.9), put("bar_chair_round_01", (-4.3, -11.9), s=.9), A.drop("bar_chair_round_01", -2.4, 1.2, 40, (90, 0), s=.9), A.drop("bar_chair_round_01", 1.6, -11.4, 130, (90, 0), s=.9)
    cot(at(-1.0, 3.7, 0, 0), blanket="clothB"), cot(at(-1.95, 3.7, 0, 0), blanket="clothD"), A.shoe(-1.5, 2.5, s=.65, mat="mcA"), bear(-.9, 3.3, 30, .24, .42)
    A.corpse("sit_man", -.45, -3.8, -90, pool=.8), A.corpse("prone_woman", -3.2, -3.4, 30, pool=1.1), A.trace(-2.2, -.2, "drag0", 1.0, 80), A.trace(-3.4, -5.2, "drag1", 1.0, 10), sheet(W(3, 1.6, 1.7), "ml_coin", .9), papers(-2.7, 2.0, .003, 5, .4)
    for i in range(40):
        cylinder(at(rnd.gauss(1.4, .5), rnd.gauss(-7.0, .3), .002), .013, .003, MATS["mgold"], n=10)
    spot((2.0, 3.0, -7.4), (2.0, .9, -5.6), 90, WARM, .06, 80), spot((-3.2, 3.0, 1.6), (-3.2, 0, -.6), 60, (.7, .6, 1), .1, 90), lamp("AREA", V3(-.3, 1.7, 0), 50, MOON, 1.4, aim=V3(-3, .3, -.5)), I.ceiling_lamp(at(.6, -9.6, H), .4, True, 22)


reg("m_arcade", "街机厅", room_arcade,
    [((-.6, 2.7, 4.3), (-3.6, .8, -1.6), 23), ((-5.7, 2.5, -4.4), (-.6, .9, -9.0), 22), ((3.4, 2.7, -12.4), (-1.0, .8, -8.2), 22), ((-6.0, 2.6, -12.4), (-3.0, .8, -6.6), 23), ((-3.6, 1.5, 2.2), (-.3, 1.2, -1.2), 26)],
    [[-5.55, -12.5, 3.1, -6.3], [-5.55, -6.4, -.2, 4.6]], [("m_ring3", 0, 0, -90, 1.6)],
    [(-4.4, -6.8, .85, "桌上冰球台的药箱旁"), (2.6, -5.9, 1.02, "奖品柜台上"), (-3.0, 3.6, .05, "角落机台下面")],
    [(-3.6, -7.0, "桌上冰球台被当成了手术台"), (2.0, -5.3, "奖品架：小熊一只没少"), (-1.4, 3.7, "孩子们的行军床支在机器旁边，靠着屏幕的光睡觉"), (-4.7, -12.9, "还在演示画面的街机"), (0, -3.3, "海报：避难所的孩子四点到六点免费玩")],
    [(-2.4, -1.0)], ["正门卷帘 (0,0) 宽1.6 高2.3（可选）"], level=3, look=dict(target=.17, sat=1.15), py=PY)


def burning(x):
    """Street seen through the office windows: smoke lit from below, dark blocks, two houses on fire. One strip, three crops."""
    from PIL import Image, ImageDraw, ImageFilter
    key = f"burn{int(x * 10)}"
    for q in (-2.6, .2, 3.0):
        f = I.PRINTS / f"ml_burn{int(q * 10)}.jpg"
        if f.exists():
            continue
        r = random.Random(77)
        W_, H_ = 2400, 520
        im = Image.new("RGB", (W_, H_))
        d = ImageDraw.Draw(im)
        for y in range(H_):
            t = (y / H_) ** 1.6
            d.line([0, y, W_, y], fill=(int(22 + 120 * t), int(24 + 46 * t), int(38 + 2 * t)))
        g = Image.new("RGB", (W_, H_))
        e = ImageDraw.Draw(g)
        for cx, k in ((1080, 1.0), (1330, .6), (300, .4), (2150, .5)):
            e.ellipse([cx - 260 * k, 330 - 260 * k, cx + 260 * k, 330 + 260 * k], fill=(int(230 * k), int(96 * k), 20))
        for _ in range(26):
            u, v, k = r.uniform(0, W_), r.uniform(20, 300), r.uniform(60, 200)
            e.ellipse([u - k, v - k * .4, u + k, v + k * .4], fill=(14, 14, 20))
        im = Image.blend(im, g.filter(ImageFilter.GaussianBlur(60)), .5)
        d = ImageDraw.Draw(im)
        for lo, hi, c in ((180, 300, (22, 19, 24)), (270, 380, (9, 9, 13))):
            u = -40
            while u < W_:
                w, y = r.randrange(70, 190), r.randrange(lo, hi)
                d.rectangle([u, y, u + w, H_], fill=c)
                for a in range(u + 10, u + w - 14, 22):
                    for b in range(y + 14, H_, 30):
                        if r.random() < .07:
                            d.rectangle([a, b, a + 9, b + 14], fill=r.choice(((240, 176, 90), (150, 170, 190))))
                u += w + r.choice((0, 0, 14))
        fl = Image.new("RGB", (W_, H_))
        e = ImageDraw.Draw(fl)
        for cx in (1040, 1090, 1150, 1320, 300, 2140):
            for _ in range(16):
                u, h, w = cx + r.gauss(0, 34), r.uniform(40, 170), r.uniform(8, 20)
                e.polygon([(u - w, 440), (u + r.gauss(0, 12), 440 - h), (u + w, 440)], fill=(255, r.randrange(90, 180), 40))
        fl = fl.filter(ImageFilter.GaussianBlur(5))
        from PIL import ImageChops
        im = ImageChops.screen(im, fl).filter(ImageFilter.GaussianBlur(1.6))
        o = int((q + 2.6) / 5.6 * (W_ - 640))
        im.crop((o, 0, o + 640, H_)).save(f, quality=88)
    if key not in MATS:
        I.printed(key, f"ml_{key}.jpg", .3, .5, emit=1.1)


def tube_rack(M, n=12, full=1.0):
    """Steel rack of blood tubes, caps sorted by band colour."""
    box(M, (-.24, -.09, 0), (.24, .09, .03), MATS["steel"], .004), box(M, (-.24, -.09, .055), (.24, .09, .062), MATS["steel"], .002)
    for q in (-.235, .225):
        box(M, (q, -.09, 0), (q + .01, .09, .062), MATS["steel"])
    for i in range(n):
        for j in range(3):
            if rnd.random() < full:
                c = M @ T((-.20 + i * .4 / (n - 1), -.055 + j * .055, .02))
                cylinder(c, .008, .09, MATS["blooddrip"], n=8), cylinder(c @ T((0, 0, .09)), .0095, .018, MATS["wb" + "WYB"[j]], n=8)


def band_roll(M, col, r=.085):
    """Roll of wristbands with a loose end."""
    lathe(M, [(.03, 0), (r, 0), (r, .035), (.03, .035), (.03, 0)], MATS["wb" + col], 24), lathe(M, [(.022, -.001), (.03, -.001), (.03, .037), (.022, .037)], MATS["mcard"], 16)
    mesh("tail", [(r * .98 + i * .035, -.01 * i, z) if 0 else (r * .7 + i * .04, -r * .7 - .004 * i * i, z) for i in range(7) for z in (.001, .034)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(6)], M, MATS["wb" + col])


def cold_box(x, z, rot, open_=False, y=0.0):
    """The company's refrigerated box: steel, blue lid, red seal. Open: frost, foam and rows of ampoules."""
    M = at(x, z, y, rot)
    if not open_:
        box(M, (-.33, -.24, 0), (.33, .24, .33), MATS["stainless"], .03), box(M, (-.34, -.25, .33), (.34, .25, .40), MATS["wbB"], .02), box(M, (-.05, -.262, .18), (.05, -.24, .42), MATS["enamelred"], .004)
    else:
        for a, b in (((-.33, -.24, 0), (.33, -.20, .33)), ((-.33, .20, 0), (.33, .24, .33)), ((-.33, -.2, 0), (-.29, .2, .33)), ((.29, -.2, 0), (.33, .2, .33))):
            box(M, a, b, MATS["stainless"], .008)
        box(M, (-.29, -.2, 0), (.29, .2, .22), MATS["mfrost"]), box(M @ T((0, .25, .33)) @ RX(-108), (-.34, 0, -.03), (.34, .50, .04), MATS["wbB"], .02), box(M, (-.05, -.262, .10), (.05, -.24, .24), MATS["enamelred"], .004)
        for i in range(9):
            for j in range(5):
                if (i * 7 + j * 3) % 11:
                    cylinder(M @ T((-.24 + i * .06, -.14 + j * .07, .22)), .012, .05, MATS["glassm"], n=8), cylinder(M @ T((-.24 + i * .06, -.14 + j * .07, .27)), .011, .014, MATS["wbB"], n=8)
    box(M, (-.27, -.247, .10), (-.08, -.24, .26), MATS["paper"]), letters(M @ T((.18, -.243, .20)), "KRONOS", .06, "wbB", "black", .002)


def drag(x, z, name, w, rot=0.0, y=0.0):
    """Drag mark that starts and ends in a pool instead of a straight edge."""
    A.trace(x, z, name, w, rot, y)
    M = at(x, z, y, rot)
    for s, q in ((1, 1.5), (-1, .8)):
        p = M @ Vector((-.1 * w * s, s * 1.85 * w, 0))
        flat(p.x, -p.y, y + .009, w * q * .6, w * q * .75, "blood", rot + 40 * s)


def room_boss():
    H = 3.0
    W = shell(-5, -4, 5, 4, H, "panelwood", "papergreen", 1.1, "mparq", {"N": [(2.55, 1.2, 2.1, "wood")]}, band="mahogany", ceil="mcream", base="mahogany")
    # window wall over the street, burning below
    for x in (-2.6, .2, 3.0):
        G = W("S", x, .95)
        box(G, (-1.1, -.04, -.06), (1.1, .02, 1.75), MATS["mahogany"], .01), box(G, (-1.0, -.05, 0), (1.0, -.04, 1.65), MATS["mblack"]), burning(x), quad(G @ T((0, -.052, .825)), 2.0, 1.65, f"burn{int(x * 10)}")
        for q in (-.34, .34):
            box(G, (q - .02, -.07, 0), (q + .02, -.04, 1.65), MATS["mahogany"])
        for i in range(9):
            if rnd.random() < .85:
                box(G @ T((0, -.10, 1.62 - i * .075)) @ RX(35), (-1.0, -.022, 0), (1.0, .022, .002), MATS["linen"])
    lamp("AREA", V3(.2, 1.9, 3.7), 60, (.7, .62, .8), 2.0, aim=V3(0, .3, -1)), glow((.2, 1.5, 3.4), 14, (1, .35, .1), .4)
    # desk: drawer pulled out, phone off the hook, the lamp still on; the manager behind it
    D = at(-1.2, .9, 0, 180)
    box(D, (-1.1, -.5, .72), (1.1, .5, .78), MATS["mahogany"], .012)
    for s in (-1, 1):
        box(D, (s * .8 - .28, -.46, 0), (s * .8 + .28, .46, .72), MATS["panelwood"], .01)
        for q in range(3):
            box(D, (s * .8 - .24, .455 + (.24 if (s, q) == (1, 2) else 0), .08 + q * .21), (s * .8 + .24, .475 + (.24 if (s, q) == (1, 2) else 0), .26 + q * .21), MATS["mahogany"], .006), cylinder(D @ T((s * .8, .48 + (.24 if (s, q) == (1, 2) else 0), .17 + q * .21)) @ RX(-90), .016, .02, MATS["oldbrass"], n=10)
    box(D, (.58, .3, .50), (1.02, .69, .53), MATS["bench"]), box(D, (-.98, -.505, .15), (.98, -.48, .70), MATS["panelwood"], .005)
    I.bankers_lamp(at(-1.9, .75, .78, 180)), glow((-1.9, 1.15, .85), 26, (1, .78, .42), .06), papers(-1.0, .9, .785, 7, .22), put("ClassicConsole_01", W("W", 1.6, 0)), I.ashtray(at(-.5, .7, .78))
    put("ArmChair_01", (-1.2, 1.95, 0, 170)), A.corpse("slump_man", -1.2, 1.85, 175, y=.02), flat(-1.2, 2.2, .007, 1.0, .8, "blood")
    # safe, filing cabinets emptied, contracts burnt in the bin; the plaque with the company's thanks
    box(W("E", 2.4), (-.42, -.7, 0), (.42, -.02, 1.15), MATS["ironplate"], .03), box(W("E", 2.4) @ T((-.40, -.72, 0)) @ RZ(-70), (0, -.05, .08), (.78, .03, 1.08), MATS["ironplate"], .02), box(W("E", 2.4), (-.34, -.71, .10), (.34, -.69, 1.06), MATS["hole"])
    for z in (-1.4, -.7, 0.0):
        put("drawer_cabinet", W("E", z) @ T((0, -.30, 0))) if z != -.7 else A.drop("drawer_cabinet", 3.7, -.6, -60, (82, 0))
    papers(3.0, -.4, .003, 16, .7), put("metal_trash_can", (-3.3, 1.9), only="metal_trash_can_rust"), sheet(W("N", -.8, 1.75), "ml_mission", .9), sheet(W("N", -3.2, 1.75), "ml_graph", .8, 2), sheet(W("W", 1.6, 1.8), "ml_portrait", .7), put("Shelf_01", W("W", -2.2, 0) @ T((0, -.2, 0)))
    put("Sofa_01", (-3.3, -2.9, 0, 0), s=.95), A.garment(-3.4, -2.8, "mblanket", y=.44, s=1.4), put("CoffeeTable_01", (-3.2, -1.7), s=.9), put("wine_bottles_01", at(-3.3, -1.7, .42)), flat(-1.6, -.3, .004, 4.4, 3.2, "rug_red", 90), put("fern_02", (4.5, -3.4)), put("vintage_grandfather_clock_01", (4.6, 3.4, 0, -120))
    letters(W("E", -2.7, 2.2), "FOUNDERS ARCADE CO.", .15, "mgold", "serif", .01), sheet(W("E", -2.7, 1.6), "ml_safe", .5), A.casings(-1.6, 1.4, 3), A.mark(W("W", 1.0, 1.4), "spatter1", .9), drag(1.9, -2.2, "drag0", .6, 160), A.corpse("prone_cop", 1.8, 1.3, 150, pool=1.0), crate(3.9, -3.3, 6), crate(3.9, -3.3, -4, .39)
    I.ceiling_lamp(at(-.4, -1.6, H), .5, True, 34)


reg("m_boss", "经理办公室", room_boss,
    [((4.4, 2.6, -3.4), (-1.0, .7, .6), 23), ((-4.5, 2.4, 3.3), (.6, .7, -.8), 23), ((-3.4, 1.6, -1.0), (.8, .9, 2.0), 24), ((1.0, 2.6, 3.5), (-2.8, .6, -1.8), 23)],
    [[-4.85, -3.85, 4.85, 3.85]], [("m_ring3", 2.55, -4, 0, 1.2)],
    [(-2.0, 1.4, .55, "经理桌拉开的抽屉（.44 左轮）"), (-.8, .8, .8, "桌面文件下（员工卡）"), (-3.3, -1.7, .45, "茶几的酒瓶旁"), (4.2, 2.4, .6, "敞开的保险柜里")],
    [(-1.2, 1.5, "办公桌后的经理"), (-.8, -4, "公司的感谢状：七号站点"), (-3.2, -4, "“反应率”图表，红线往上走"), (4.3, 2.4, "被搬空的保险柜"), (3.4, -.5, "倒下的文件柜，合同撒了一地：商场卖了两次"), (.2, 4, "百叶窗外的街，正在烧")],
    [(1.0, -.6)], [], level=3, weather=dict(dust=.45, grime=.6, fade=.12), look=dict(target=.17, warm=1.25), off=(-.5, 9), py=PY)


def room_beds():
    H = 3.3
    W = shell(-7, -4.5, 7, 4.5, H, "mcream", "mcream", 1.1, "hallfloor", {"S": [(0, 1.2, 2.2, d_glass)]}, band="mteal", missing=.10)
    letters(W("N", 0, 2.75), "COMMUNITY ROOM", .32, "mgold", "serif", .02)
    r = random.Random(8)
    # tape lines on the floor divide the room in three; a banner in each colour
    for x in (-2.35, 2.35):
        flat(x, -1.2, .005, .08, 6.4, "yellowline")
    for x, m, s in ((-4.7, "wbW", "WHITE"), (0, "wbY", "YELLOW"), (4.7, "wbB", "BLUE")):
        box(W("N", x, 1.95), (-1.0, -.02, 0), (1.0, 0, .45), MATS[m]), letters(W("N", x, 2.17) @ T((0, -.025, 0)), s, .28, "mblack" if s != "BLUE" else "mwhite", "black", .004)
    for i in range(3):                                                            # white: left in a hurry
        for j in range(3):
            x, z = -6.2 + i * 1.45, -3.4 + j * 2.35
            if (i, j) == (1, 1):
                A.drop("folding_wooden_stool", x, z + .4, 40, (90, 0)), A.garment(x, z, "mblanket", s=1.7)
                continue
            cot(at(x + r.uniform(-.12, .12), z + r.uniform(-.1, .1), 0, r.uniform(-9, 9)), blanket=r.choice(("mblanket", "clothB", "clothD", "clothA")), pillow=r.random() < .7)
            if r.random() < .6:
                A.garment(x + .6, z + .5)
            if r.random() < .5:
                A.shoe(x + .55, z - .3)
    A.luggage(-4.9, 2.6, 20), put("vintage_suitcase", (-6.4, 3.8, 0, 70)), papers(-4.0, .4, .003, 5, .5), bear(-3.5, -3.1, 20, .26, .42), put("plastic_thermos", (-5.5, -1.2)), band(-3.9, 1.1, "W"), band(-5.4, 2.0, "W")
    for i in range(3):                                                            # yellow: nobody changed the sheets
        for j in range(3):
            x, z = -1.45 + i * 1.45, -3.4 + j * 2.2
            if j == 2 and i == 1:
                continue
            A.hospital_bed(at(x, z, 0, 180 * 0 + r.uniform(-4, 4)), "linen") if j == 0 else cot(at(x, z, 0, r.uniform(-6, 6)), "mcot", "linen")
            flat(x + r.uniform(-.1, .1), z + r.uniform(-.3, .2), .635 if j == 0 else .475, r.uniform(.4, .65), r.uniform(.5, .8), "blood", r.uniform(0, 90))
            if (i + j) % 2:
                flat(x + .45, z + .4, .006, r.uniform(.6, 1.0), r.uniform(.5, .9), "blooddry", r.uniform(0, 90))
    A.iv_stand(-.72, -3.9), A.iv_stand(.75, -3.8), A.iv_stand(1.0, 1.9, 30, True), A.trace(.2, 1.9, "drag1", 1.0, 20), A.trace(.0, 3.4, "drag0", 1.0, 0), A.corpse("prone_man", .1, 1.0, 50, pool=.9), A.curtain_rail(-2.3, -4.2, -2.3, -1.4, 2.1, "linen", (0, .6)), sheeted(1.75, 2.6, 80), sheet(W("N", -1.7, 1.5), "ml_tags", .55)
    for i in range(3):                                                            # blue: stripped, folded, squared off
        for j in range(3):
            x, z = 3.35 + i * 1.40, -3.4 + j * 2.35
            M = at(x, z, 0, 0)
            cot(M, "wbB", None, True), box(M @ T((0, -.62, .40)), (-.24, -.17, 0), (.24, .17, .035), MATS["wbB"], .012), box(M @ T((0, -.62, .435)), (-.24, -.17, 0), (.24, .17, .035), MATS["linen"], .012), box(M @ T((0, -.62, .47)), (-.23, -.16, 0), (.23, .16, .03), MATS["wbB"], .012)
            for q in (-.07, .07):
                A.shoe(x + .15 + q, z + 1.12, 180, r.choice(("rubber", "panelwood", "mcA")), s=.7 if (i, j) == (2, 1) else 1)
    K.tube_light(at(4.7, -1.4, H), 1.2, 1), K.tube_light(at(4.7, 1.6, H), 1.2, 1), K.tube_light(at(.1, -2.6, H), 1.2, .5, loose=12), K.tube_light(at(-4.8, 1.4, H), 1.2, 0, loose=30), glow((-4.6, 1.2, -1.4), 24, WARM, .1), put("wooden_lantern_01", (-4.5, -1.2)), A.mark(W("W", 1.6, 1.7), "w_notsleep", 1.7, -2), sheet(W("E", 0, 1.8), "ml_safe", .8)
    lamp("AREA", V3(0, 2.0, 4.3), 50, MOON, 1.6, aim=V3(0, .4, 0)), table(at(5.8, 3.9, 0, 180), 1.6, .6), papers(5.8, 3.9, .735, 4, .1), put("clipboard", at(5.3, 3.85, .735, 170))


reg("m_beds", "避难所床位", room_beds,
    [((6.4, 2.8, 3.9), (1.4, .6, -1.4), 23), ((-6.4, 2.7, 3.9), (-1.6, .5, -1.6), 23), ((1.9, 1.5, 3.5), (5.0, .5, -2.0), 25), ((-2.2, 2.8, -4.0), (.6, .5, 1.4), 22)],
    [[-6.85, -4.3, 6.85, 4.35]], [("m_ring3", 0, 4.5, 180, 1.2)],
    [(-3.5, -3.1, .45, "白区的床上，小熊旁"), (1.45, -1.2, .5, "黄区的床边"), (5.4, 3.9, .75, "蓝区的登记桌上")],
    [(4.7, -1.2, "蓝区：床单叠得整整齐齐，床脚一双双鞋，人一个都没有"), (0, -1.2, "黄区：全是血，没人来换床单"), (-4.8, -1.0, "白区：走得很急，被子还掀着"), (4.75, 1.3, "一双很小的鞋"), (-7, 1.6, "墙上的字：别睡着")],
    [(-3.2, 2.3), (.9, .6)], [], level=3, look=dict(target=.18, warm=1.0), off=(18.45, -9.5), py=PY)


def phleb(x, z, rot=0, bloody=False):
    """Blood-draw chair with padded arms."""
    M = at(x, z, 0, rot)
    box(M, (-.27, -.28, .38), (.27, .25, .50), MATS["vinylred"], .04), box(M @ T((0, .26, .48)) @ RX(-14), (-.26, -.05, 0), (.26, .06, .72), MATS["vinylred"], .04), cylinder(M, .28, .03, MATS["chrome"], n=24), cylinder(M, .04, .40, MATS["chrome"], n=14)
    for s in (-1, 1):
        box(M, (s * .40 - .09, -.42, .70), (s * .40 + .09, .16, .76), MATS["vinylred"], .025), tube([M @ Vector((s * .40, .05, .70)), M @ Vector((s * .30, .05, .44))], .014, MATS["chrome"])
    if bloody:
        flat(x + .1, z + .5, .006, .8, .6, "blooddry")


def room_blood():
    H = 3.0
    W = shell(-6, -4, 6, 4, H, "mwhite", "mwhite", 1.0, "mfloorw", {"N": [(-1.65, 1.2, 2.2, d_steel, "ml_blood", "stainless")], "E": [(0, 1.1, 2.1, hole)]}, band="wbB", missing=.04)
    sheet(W("N", 1.9, 2.3), "ml_screen3", 2.4) if "ml_screen3" in R1.PRINTS else None
    # four stations in a row between curtains, all clean but one
    for i, x in enumerate((-4.6, -2.4, -.2, 2.0)):
        phleb(x, 2.3, 0, i == 2), put("tool_cart", (x + .85, 3.0, 0, 180), s=.85), A.iv_stand(x - .7, 3.1)
        if i < 3:
            A.curtain_rail(x + 1.32, 3.9, x + 1.32, 1.5, 2.2, "mwhite", (0, (.95, .5, .7)[i]))
        for q in range(4):
            cylinder(at(x + .72 + q * .06, 2.95, .84), .008, .08, MATS["blooddrip" if q < 3 else "glassm"], n=8)
    drag(.2, 1.0, "drag1", .55, 60), drag(4.0, .4, "drag0", .6, 90), A.corpse("prone_medic", 3.7, 1.8, 100, pool=1.0)
    # intake desk: chairs, numbers, three boxes of bands
    table(at(-3.9, -2.6, 0, 0), 2.0, .75, cloth="wbB"), monitor(at(-4.4, -2.6, .735, 0), "ml_screen3" if "ml_screen3" in R1.PRINTS else "screen0", 5), papers(-3.7, -2.7, .74, 6, .15)
    for i, c in enumerate("WYB"):
        x = -3.55 + i * .28
        box(at(x, -2.45, .735), (-.12, -.10, 0), (.12, .10, .08), MATS["mcard"], .004)
        for k in range(8 if c != "B" else 2):
            band(x + rnd.uniform(-.07, .07), -2.45 + rnd.uniform(-.05, .05), c, .80 + .003 * k)
    chairs([(-3.9, -3.3, 0), (-3.4, -1.6, 180), (-4.5, -1.5, 160)]), sheet(W("W", -2.4, 1.7), "ml_tags", .9), sheet(W("W", .6, 1.7), "ml_blood", .7)
    # sample rack with a note tucked under it, cold boxes sealed exactly like the one she opened
    S_ = W("N", 2.9)
    box(S_, (-1.9, -.65, 0), (1.9, 0, .88), MATS["mwhite"], .01), box(S_, (-1.92, -.68, .88), (1.92, 0, .92), MATS["stainless"], .008)
    for k in range(3):
        for i in range(12):
            for j in range(3):
                cylinder(S_ @ T((-1.55 + k * .55 + i * .036, -.28 + j * .05, .94)), .007, .085, MATS["blooddrip"], n=8), cylinder(S_ @ T((-1.55 + k * .55 + i * .036, -.28 + j * .05, 1.022)), .008, .016, MATS[("wbB", "wbY", "wbW")[k]], n=8)
        box(S_ @ T((-1.35 + k * .55, -.23, .92)), (-.24, -.09, 0), (.24, .09, .035), MATS["steel"], .004)
    quad(S_ @ T((-1.15, -.42, .925)) @ RZ(12) @ RX(-90), .15, .20, "doc1")
    put("industrial_microscope", S_ @ T((.45, -.33, .92)), s=.9), put("medical_box", S_ @ T((1.1, -.3, .92)) @ RZ(10))
    lathe(S_ @ T((1.55, -.35, .92)), [(0, 0), (.13, .005), (.17, .03)], MATS["porcelain"], 24)
    for k in range(9):
        cylinder(S_ @ T((1.55 + rnd.uniform(-.09, .09), -.35 + rnd.uniform(-.09, .09), .935 + .006 * k)), .034, .010, MATS["mcC" if k % 3 else "mahogany"], n=14)
    for x, z, y in ((5.3, -3.3, 0), (5.3, -3.3, .42), (4.55, -3.45, 0)):
        M = at(x, z, y, -18 + 10 * y)
        box(M, (-.33, -.24, 0), (.33, .24, .33), MATS["stainless"], .03), box(M, (-.34, -.25, .33), (.34, .25, .40), MATS["wbB"], .02), box(M, (-.05, -.262, .18), (.05, -.24, .42), MATS["enamelred"], .004), box(M, (-.24, -.246, .10), (.02 - .1, -.24, .26), MATS["paper"])
    # queue barriers back from the door, a trolley of tubes nobody collected, rolls of bands, the open cold box
    rope([(-.4, -1.2), (.9, -1.2), (2.2, -1.2)]), rope([(-.4, -.1), (.9, -.1)]), A.drop("SchoolChair_01", 2.0, .1, 130, (90, 0)) if 0 else None
    G = at(3.4, .1, 0, 14)
    for z in (.30, .82):
        box(G, (-.45, -.28, z), (.45, .28, z + .03), MATS["stainless"], .008)
    for u in (-.42, .42):
        for v in (-.25, .25):
            cylinder(G @ T((u, v, .06)), .014, 1.0, MATS["chrome"], n=10), cylinder(G @ T((u - .015, v, .05)) @ RY(90), .05, .03, MATS["rubber"], n=14)
    tube_rack(G @ T((-.15, -.12, .85))), tube_rack(G @ T((-.12, .12, .85)) @ RZ(4), full=.7), tube_rack(G @ T((.05, 0, .33)), full=.4)
    for k, c in enumerate("BWY"):
        band_roll(G @ T((.30, -.17 + k * .02, .85 + .036 * k)), c)
    cold_box(1.7, .55, 200, True), papers(1.4, 1.0, .003, 4, .25), glow((1.7, .7, .5), 5, (.6, .8, 1), .12)
    for x, z, c in ((2.3, .8, "B"), (.2, .5, "W")):
        band_roll(at(x, z, 0, rnd.uniform(0, 360)), c)
    for k in range(9):
        band(2.4 + rnd.gauss(0, .3), .7 + rnd.gauss(0, .25), "BBW"[k % 3], .002)
    spot((4.2, 2.8, -1.8), (5.1, .4, -3.3), 60, COLD, .05, 50)
    crate(5.4, 3.3, -80), crate(5.4, 3.3, -86, .39), crate(5.35, 2.55, -90), put("trashbag", (4.6, 3.5)), post(5.2, -1.2), box(W("E", 0, 2.25), (-.35, -.06, 0), (.35, 0, .22), MATS["wbY"], .01), letters(W("E", 0, 2.36) @ T((0, -.062, 0)), "ISOLATION", .10, "mblack", "black", .003), sheet(W("E", -1.2, 1.6), "ml_bio", .42), band(1.9, .3, "B"), band(-1.3, -1.2, "W")
    tubes([(-3.6, 0, H, 1), (0, 0, H, 1), (3.6, -1.0, H, .9), (2.4, 2.6, H, .1, 0, 18)]), lamp("AREA", V3(0, 2.8, 1.5), 60, COLD, 2.0, aim=V3(0, 0, 1.4))


reg("m_blood", "抽血站", room_blood,
    [((5.4, 2.6, 3.4), (-1.2, .8, -.6), 23), ((-5.5, 2.5, 3.4), (1.6, .8, -1.2), 23), ((-1.0, 1.5, -.7), (3.8, 1.0, -3.4), 25), ((5.4, 2.6, -2.4), (-1.6, .7, 1.6), 23)],
    [[-5.85, -3.85, 5.85, 3.85]], [("m_ring3", -1.65, -4, 0, 1.2), ("m_iso", 6, 0, -90)],
    [(4.0, -3.7, 1.0, "操作台上的药箱旁"), (-4.6, -2.5, .76, "登记桌上"), (2.0, -3.6, .95, "血样架下（梅的便条）"), (-1.6, 3.0, .85, "采血推车上")],
    [(5.3, -3.2, "冷藏箱：一样的箱子，一样的封条"), (1.9, -3.7, "血样架，按颜色分三排"), (4.45, -3.6, "一盘给献血者的饼干，一块也没少"), (-3.3, -2.5, "三盒腕带，蓝的快用完了"), (-.2, 2.3, "第三张采血椅，扶手上的带子断了"), (6, 0, "通隔离间的门，这边打不开")],
    [(1.0, .2)], ["通隔离间的单向门 (6,0) 宽1.1 高2.1"], level=3, weather=dict(dust=.25, grime=.45, fade=.05), look=dict(target=.21, sat=.92, warm=.85), off=(16.0, 9), py=PY)


def room_iso():
    H = 2.8
    W = shell(-4.4, -3.5, 4.4, 3.5, H, "mwhite", "mwhite", 1.0, "mfloorw", {"N": [(.2, 1.2, 2.2, d_steel, "ml_bio", "stainless")], "W": [(.5, 1.1, 2.1, hole)]}, band="wbY", missing=.05)
    # observation window to the gallery on the left of the door
    G = W("N", -2.6, 1.0)
    box(G, (-1.15, -.05, -.06), (1.15, .02, 1.16), MATS["stainless"], .01), box(G, (-1.06, -.055, 0), (1.06, -.05, 1.08), MATS["mdusk"]), box(G, (-.02, -.07, 0), (.02, -.05, 1.08), MATS["stainless"]), A.mark(G @ T((0, -.06, .5)), "hands", 1.3)
    lamp("AREA", V3(-2.6, 1.6, -3.2), 26, WARM, 1.6, aim=V3(-1.6, .3, 0))
    # three plastic cells: frames with torn sheeting, beds with straps
    for i, x in enumerate((-2.7, 0, 2.7)):
        for q in (-1.25, 1.25):
            tube([V3(x + q, 0, .5), V3(x + q, 2.3, .5)], .018, MATS["chrome"]), tube([V3(x + q, 2.3, .5), V3(x + q, 2.3, 3.4)], .018, MATS["chrome"])
        tube([V3(x - 1.25, 2.3, .5), V3(x + 1.25, 2.3, .5)], .018, MATS["chrome"])
        for s, w in ((-1, (.95, .4, .7)[i]), (1, (.3, .5, .85)[i])):
            I.curtain(at(x + s * (1.25 - w * .55), .5), w * 1.1, .08 if i != 1 else .5, 2.28, "plastic", 5, .04)
        A.hospital_bed(at(x, 2.15, 0, 180), "linen", bare=i == 1), A.iv_stand(x + .85, 2.9, 0, i == 1)
        for y in (1.7, 2.4):
            box(at(x, y, .62), (-.47, -.03, 0), (.47, .03, .012), MATS["panelwood"]) if i != 1 else tube([V3(x - .45, .5, y), V3(x - .6, .1, y), V3(x - .75, .02, y - .2)], .012, MATS["panelwood"])
        flat(x + .1, 2.0, .64 if i != 1 else .006, .6, .8, "blood", 20 * i), letters(at(x, .495, 2.42, 180), f"0{i + 1}", .20, "mblack", "black", .003), letters(at(x, .515, 2.42), f"0{i + 1}", .20, "mblack", "black", .003), box(at(x, .505, 2.30), (-.2, -.005, 0), (.2, .005, .24), MATS["mwhite"])
    drag(.2, 1.2, "drag1", .55, 0), drag(-1.5, -.8, "drag0", .6, 70), A.mark(W("E", 1.6, 1.4), "claws", 1.0, 8), A.mark(W("S", 0, 1.5), "spatter2", 1.4), sheet(W("E", -1.6, 1.7), "ml_graph", .7)
    C = W("N", 2.9)
    box(C, (-1.2, -.6, 0), (1.2, 0, .88), MATS["mwhite"], .01), box(C, (-1.22, -.63, .88), (1.22, 0, .92), MATS["stainless"], .008), put("binder_notebook", C @ T((-.5, -.3, .92)) @ RZ(8)), bottles(C @ T((.5, -.2, .92)), .7, 6, .16), monitor(C @ T((.05, -.35, .92)), "ml_screen3" if "ml_screen3" in R1.PRINTS else "screen0", 5), sheet(W("N", 2.9, 1.75), "ml_tags", .7)
    A.corpse("sit_medic", 3.9, -.6, -90, pool=.6), put("wheelchair_01", (-3.6, -2.0, 0, 130)), A.shoe(-.9, -1.4), A.shoe(1.4, .1), band(.9, -.4, "Y"), band(-2.2, .1, "Y"), papers(1.5, -1.5, .003, 6, .4)
    tubes([(0, -1.2, H, 1), (2.8, 1.9, H, .15), (-2.7, 2.0, H, .9), (.2, 2.1, H, 0, 0, 26)]), K.beacon(at(4.3, .4, 2.3, -90) @ RX(90), 12, (1, .5, .05), "yellowline")


reg("m_iso", "隔离间", room_iso,
    [((4.0, 2.45, -2.9), (-1.2, .7, .8), 22), ((-4.0, 2.4, -2.9), (1.4, .7, .9), 22), ((-.1, 1.5, 3.1), (.6, .9, -2.4), 22)],
    [[-4.25, -3.35, 4.25, 3.35]], [("m_ring3", .2, -3.5, 0, 1.2), ("m_blood", -4.4, .5, 90)],
    [(2.4, -3.2, .95, "操作台上的活页夹（抽血站操作规范）"), (3.5, -3.2, .95, "操作台药瓶旁"), (0, 2.2, .5, "二号床的床架上")],
    [(0, 2.0, "二号床：束缚带从里面扯断了"), (-2.6, -3.5, "观察窗，玻璃上全是手印"), (4.4, 1.6, "墙上的抓痕"), (2.4, -3.2, "《抽血站操作规范》")],
    [(-2.4, -.4), (1.8, -.2)], ["通抽血站的单向门 (-4.4,.5) 宽1.1 高2.1，从这边打开"], level=3, weather=dict(dust=.2, grime=.7, fade=.05), look=dict(target=.19, sat=.92, warm=.9), off=(26.6, 8.5), py=PY)


def room_ticket():
    H = 3.4
    W = shell(-6, -3.25, 6, 3.25, H, "mcA", "mcream", 1.1, "mcarpet", {"S": [(1.7, 1.2, 2.2, d_glass)]}, band="mgold", ceil="mcream", base="mgold")
    neon(W("N", -2.6, 2.75), "MERIDIAN", .52, "ntube_y", (1, .6, .2), 50)
    # ticket booth: half-round counter, brass grille, glass
    B = at(-3.4, -1.9)
    for i in range(10):
        a = math.pi + i * math.pi / 10
        M = B @ T((1.5 * math.cos(a + .157), 1.1 * math.sin(a + .157), 0)) @ RZ(math.degrees(math.atan2(1.1 * math.cos(a + .157), -1.5 * math.sin(a + .157))))
        box(M, (-.24, -.04, 0), (.24, .04, 1.0), MATS["mahogany"], .01), box(M, (-.25, -.14, 1.0), (.25, .10, 1.05), MATS["mdark"], .01), box(M, (-.22, -.006, 1.18), (.22, .006, 2.1), MATS["glassm"]), box(M, (-.245, -.02, 1.05), (-.215, .02, 2.15), MATS["mgold"]), box(M, (-.25, -.05, 2.12), (.25, .05, 2.45), MATS["mcA"], .01)
    letters(B @ T((0, -1.18, 2.28)), "TICKETS", .22, "mgold", "serif", .01), put("CashRegister_01", B @ T((.3, -.62, 1.05)), s=.8), put("metal_stool_01", (-3.4, -2.2)), papers(-3.8, -1.2, 1.06, 5, .12), desk_lamp(-4.2, -1.5, 1.05, 30, 40)
    # concession stand: popcorn machine lit, cups stacked, mice have been
    counter(at(2.2, -1.75), 4.0, .6, 1.02, "mcA", "mdark", glass=True)
    P = at(1.0, -1.75, 1.03)
    box(P, (-.32, -.25, 0), (.32, .25, .12), MATS["enamelred"], .01), box(P, (-.32, -.25, .75), (.32, .25, .95), MATS["enamelred"], .02), box(P, (-.30, -.23, .12), (.30, .23, .75), MATS["glassm"]), letters(P @ T((0, -.255, .85)), "POPCORN", .10, "mgold", "round", .003), glow((1.0, 1.65, -1.75), 10, WARM, .05)
    for _ in range(140):
        x, y = rnd.uniform(-.26, .26), rnd.uniform(-.2, .2)
        lathe(P @ T((x, y, .13 + rnd.uniform(0, .20) * (1 - abs(x) * 2))), [(0, -.012), (.014, 0), (0, .012)], MATS["linen"], 6)
    for k in range(6):
        for j in range(4):
            cylinder(at(2.0 + k * .10, -1.7 + .02 * (k % 2), 1.03 + j * .03), .04, .12, MATS["mcA" if k % 2 else "mwhite"], .048, 12)
    put("CashRegister_01", at(3.6, -1.75, 1.03), s=.8), sheet(W("N", 2.2, 2.35), "ml_menu", 1.9, emit=.7), shelf(W("N", 1.2), 1.8, .34, 1.7, 4, "mahogany", .4), shelf(W("N", 3.2), 1.8, .34, 1.7, 4, "mahogany", .3)
    for z, n in ((-1.4, "ml_film1"), (.6, "ml_film2")):
        box(W("W", z, 1.6), (-.5, -.05, -.72), (.5, 0, .72), MATS["mgold"], .012), sheet(W("W", z, 1.6) @ T((0, -.05, 0)), n, .82, emit=.5)
    box(W("E", 0, 1.6), (-.5, -.05, -.72), (.5, 0, .72), MATS["mgold"], .012), sheet(W("E", 0, 1.6) @ T((0, -.05, 0)), "ml_film3", .82), sheet(W("E", 1.7, 1.6), "ml_line", .9, 2), sheet(W("S", -1.6, 1.7), "ml_teddy", .8)
    rope([(-4.6, .4), (-3.4, .9), (-2.0, .4)]), rope([(-4.4, 1.7), (-3.2, 2.1), (-1.8, 1.7)])
    # the queue slept here: blankets along the wall, a pushchair-sized gap left for someone
    for x in (-4.9, -3.6, 4.6):
        A.garment(x, 2.7, rnd.choice(("mblanket", "clothB", "clothD")), 0, s=1.9)
    put("vintage_suitcase", (-5.5, 2.4, 0, 30)), put("throw_pillows_01", (-2.6, 2.8)), A.shoe(-4.0, 2.2), A.shoe(4.2, 2.2, s=.7), put("ArmChair_01", (5.2, 2.2, 0, -130)), A.corpse("sit_man", .1, 2.9, 180, pool=.5), papers(.6, 1.2, .003, 7, .5), A.trace(1.6, 1.2, "drag0", 1.0, 0), put("wheelchair_01", (4.7, -.2, 0, 200)), band(-2.9, 1.3, "W"), band(-1.3, 1.1, "W")
    for x, on in ((-3.6, 1), (.4, 0), (3.6, 1)):
        globe(at(x, .8, H - .8), on, 46 if on else 0, .17), tube([V3(x, H - .62, .8), V3(x, H, .8)], .01, MATS["mgold"])
    lamp("AREA", V3(1.7, 1.8, 3.1), 26, MOON, 1.0, aim=V3(1.4, .4, 0))


reg("m_ticket", "影院售票处", room_ticket,
    [((5.5, 2.7, 2.7), (-1.0, .8, -.6), 23), ((-5.5, 1.6, 2.8), (.4, 1.2, -1.2), 23), ((-.6, 2.7, -2.7), (2.6, .6, 1.6), 21)],
    [[-5.85, -.6, 5.85, 3.1], [-1.75, -3.1, 0, -.5]], [("m_ring3", 1.7, 3.25, 180, 1.2)],
    [(-3.5, -.9, 1.07, "售票窗台上（放映员的提醒）"), (2.9, -1.7, 1.05, "小卖部柜台上"), (-5.5, 2.4, .3, "行李箱旁")],
    [(-3.4, -.8, "售票亭，窗口压着一张给放映员的便条"), (1.0, -1.7, "爆米花机还亮着"), (-6, -.4, "《长码头》海报，七点一刻的场次"), (-4.2, 2.7, "靠墙排着的毯子：没床位的人睡在这里"), (6, 1.7, "登记须知：没有腕带就没有饭")],
    [], [], level=3, weather=dict(dust=.45, grime=.55, fade=.12), look=dict(target=.18, warm=1.3), off=(42.0, -8.25), py=PY)


CP = [(50.5, -7.9), (53.5, -6.3), (54.3, -9.0), (64.4, -3.4), (58.9, 11.1), (53.6, 8.2), (50.5, 10.4)]
CROT = math.degrees(math.atan2(-5.6, 10.1))
CIN = lambda u, v, y=0.0, rot=0: at(59.35, -6.2, y, CROT) @ T((u, -v, 0)) @ RZ(rot)      # u along the screen, v metres in front of it
PROJ_W = (56.25, 9.65)                                                                   # middle of the projection window


def room_cinema():
    H = 5.6
    screen_prints()
    W = poly(CP, H, "velvetred", "mcA", 1.2, "mcarpet", {6: [(10.4, 1.6, 2.3, hole)], 4: [(1.0, 1.0, 2.1, hole)]}, "mgold", "mblack", "mgold")
    # stage, screen, curtains; the writing goes right across it
    box(CIN(0, .7), (-5.0, -.9, 0), (5.0, .75, .55), MATS["mahogany"], .02), box(CIN(0, .25, .95), (-3.95, -.02, -.08), (3.95, .04, 4.35), MATS["mblack"], .01), I.printed("scrw", "ml_scr_white.jpg", .8, .6, emit=.55) if "scrw" not in MATS else None, quad(CIN(0, .28, 3.0), 7.6, 4.15, "scrw")
    for s in (-1, 1):
        I.curtain(CIN(s * 4.5, .45), 1.5, .56, 5.3, "velvetred", 7, .10)
    I.curtain(CIN(0, .42), 10.4, 4.95, 5.55, "velvetred", 30, .06), box(CIN(0, .5, 4.95), (-5.2, -.06, -.05), (5.2, 0, .02), MATS["mgold"])
    lamp("AREA", CIN(0, .9, 3.0).translation, 120, (1, .92, .76), 5.0, aim=CIN(0, 8, .4).translation), lamp("SPOT", V3(PROJ_W[0] - .2, 2.35, PROJ_W[1] - .35), 500, (1, .95, .82), .03, aim=CIN(0, .3, 3.0).translation, angle=44, blend=.05), A.shaft((PROJ_W[0] - .2, 2.3, PROJ_W[1] - .3), (59.2, 2.9, -5.6), .08, 1.9, (1, .92, .75), .05)
    # rows of folding seats with an aisle down the middle, some torn out
    r = random.Random(12)
    for j in range(7):
        v = 3.2 + j * 1.15
        for i in range(-6, 7):
            u = i * .60 + (.45 if i >= 0 else -.45)
            p = CIN(u, v).translation
            x, z = p.x, -p.y
            if not (51.2 < x and all((b[0] - a[0]) * (z - a[1]) - (b[1] - a[1]) * (x - a[0]) > .7 * math.dist(a, b) for a, b in zip(CP, CP[1:] + CP[:1]))) or r.random() < .05 or (abs(z) < 1.3 and x < 53.5) or math.dist((x, z), (54.6, 7.2)) < 1.4:
                continue
            M = CIN(u, v, 0, 180)
            box(M, (-.24, .10, .42), (.24, .20, .98), MATS["velvetred"], .035)
            box(M @ T((0, .10, .42)) @ RX(0 if r.random() < .3 else 62), (-.23, -.42, 0), (.23, 0, .10), MATS["velvetred"], .03)
            for s in (-.28, .25):
                box(M, (s, -.25, 0), (s + .03, .16, .62), MATS["iron"], .005), box(M, (s - .01, -.28, .60), (s + .045, .12, .64), MATS["mahogany"], .006)
    # people still sitting in it
    for u, v, k in ((-2.85, 4.35, "chair_man"), (1.65, 5.5, "chair_woman"), (2.25, 5.5, "chair_man"), (-1.65, 7.8, "slump_man")):
        M = CIN(u, v)
        p = M.translation
        A.corpse(k, p.x, -p.y, 180 + CROT, y=.04)
    A.trace(55.2, .8, "drag1", 1.1, 20), A.trace(57.8, 1.0, "drag0", 1.1, 60), A.garment(56.4, 2.4), A.shoe(55.6, 3.0), A.shoe(57.2, -1.4), papers(55.0, -2.4, .003, 7, .6), A.luggage(53.0, 3.2, 40), put("trashbag", (52.0, 8.4)), cot(at(51.6, 5.8, 0, 0), blanket="mblanket"), cot(at(51.6, -4.9, 0, 10), blanket="clothB"), band(56.2, .4, "W"), band(56.0, .7, "Y"), put("oil_tin", CIN(-3.9, 1.0, .55)), put("spray_paint_bottles", CIN(3.4, 1.1, .55)), put("wooden_ladder", CIN(4.3, .8, .55) @ RX(-10))
    # projection window high in the back wall, wall lamps, exit sign over the entry
    G = W(4, 3.0, 2.25)
    box(G, (-.62, -.05, -.24), (.62, .01, .26), MATS["mgold"], .01), box(G, (-.55, -.055, -.18), (.55, -.05, .20), MATS["mem"])
    for i, u in ((3, 4.5), (3, 9.0), (5, 2.0), (0, 1.7), (6, 4.0), (6, 14.6)):
        lathe(W(i, u, 1.9) @ T((0, -.03, 0)), [(.05, 0), (.13, .12), (.15, .26), (.14, .26), (.04, .02)], MATS["mgold"], 16), lamp("SPOT", W(i, u, 2.1) @ Vector((0, -.14, 0)), 40, WARM, .05, aim=W(i, u, 4.6) @ Vector((0, -.10, 0)), angle=100, blend=.8) if i in (3, 0) or u == 14.6 else None
    letters(W(6, 10.4, 2.55), "EXIT", .20, "mexit", "black", .02), glow((51.0, 2.4, 0), 12, (1, .12, .06), .1), lamp("AREA", V3(50.8, 1.6, 0), 24, MOON, 1.2, aim=V3(54, .2, 0))


reg("m_cinema", "影院", room_cinema,
    [((51.2, 3.6, 5.4), (57.6, 1.5, -2.8), 22), ((63.0, 3.6, -2.6), (55.2, .5, 3.0), 23), ((58.4, 3.9, 9.8), (56.8, 1.6, -1.0), 22), ((55.0, 2.9, -7.0), (54.6, .5, 1.6), 22), ((57.2, 1.6, 2.2), (59.2, 2.4, -5.8), 24)],
    inside(CP, 8), [("m_ring3", 50.5, 0, 90, 1.6), ("m_proj", 58.02, 10.62, -29)],
    [(56.0, -6.7, .6, "舞台边，油漆罐旁"), (51.6, 5.8, .45, "后排角落的行军床上"), (53.0, 3.2, .15, "撑开的行李箱旁")],
    [(59.2, -5.0, "银幕：红笔和蓝笔的字叠在一起，看不清"), (57.4, -2.6, "第一排坐着一个很胖的人，肚子在动"), (56.3, 9.4, "放映窗，机器还开着"), (51.6, 5.8, "睡在影院里的人留下的铺盖")],
    [(54.6, 3.4), (57.2, -2.6)], ["银幕三种光：贴图 ml_scr_white / ml_scr_blue / ml_scr_red（素材目录 prints），中心约 (59.21,-5.95) 高3.0，宽7.6 高4.15，面向西南29度", "肿胀者从第一排 (57.2,-2.6) 站起", "通放映室的单向门 (58.02,10.62) 宽1.0 高2.1"], level=3, weather=dict(dust=.45, grime=.6, fade=.1), look=dict(target=.17, fog=.012, warm=1.15), py=PY)


PP = [(50.5, 10.4), (53.6, 8.2), (58.9, 11.1), (56.5, 16.4), (50.5, 14.0)]


def room_proj():
    H = 3.1
    W = poly(PP, H, "paintgreen", "concgrey", 1.2, "hallfloor", {1: [(5.0, 1.0, 2.1, hole)], 4: [(2.1, 1.1, 2.1, d_steel, "ml_staff", "enamelred")]}, "yellowline", "concbase")
    a = math.degrees(math.atan2(-2.9, 5.3))
    # window to the auditorium: the lit screen beyond
    G = W(1, 3.0, 1.75)
    box(G, (-.72, -.06, -.32), (.72, .02, .36), MATS["ironplate"], .01), box(G, (-.62, -.065, -.24), (.62, -.06, .28), MATS["mblack"])
    screen_prints()
    I.printed("scrw2", "ml_scr_white.jpg", .6, .8, emit=.9) if "scrw2" not in MATS else None
    quad(G @ T((0, -.07, .02)), .84, .46, "scrw2"), lamp("AREA", G @ Vector((0, -.12, .02)), 16, (1, .92, .76), .7, aim=G @ Vector((0, -2, -.8)))
    # projector on its pedestal, aimed at the window: lamphouse, two reels, filter wheel with three colours
    M = W(1, 3.0) @ T((0, -1.05, 0))
    lathe(M, [(0, 0), (.32, 0), (.32, .04), (.12, .10), (.10, .85), (.18, .92), (0, .92)], MATS["miron"], 20)
    box(M, (-.20, -.75, .92), (.20, .10, 1.30), MATS["miron"], .03), box(M, (-.24, -.85, 1.24), (.24, -.20, 1.78), MATS["ironplate"], .05), cylinder(M @ T((0, -.52, 1.78)), .09, .35, MATS["ironplate"], n=16), box(M, (-.12, .10, 1.05), (.12, .42, 1.62), MATS["miron"], .03), cylinder(M @ T((0, .42, 1.70 - .0)) @ RX(-90), .06, .22, MATS["chrome"], .07, 20)
    for y, z, r in ((.05, 2.15, .30), (-.35, .62, .30)):
        for s in (.16, .21):
            lathe(M @ T((s, y, z)) @ RY(90), [(0, 0), (r, 0), (r, .008), (0, .008)], MATS["steel"], 32)
        cylinder(M @ T((.17, y, z)) @ RY(90), r * .72, .04, MATS["black"], n=28)
    tube([M @ Vector((.19, .05, 2.42)), M @ Vector((.19, .30, 1.62)), M @ Vector((.19, .28, 1.10)), M @ Vector((.19, -.35, .92))], .004, MATS["black"])
    D = M @ T((0, .60, 1.70))
    cylinder(D @ RX(-90), .24, .015, MATS["miron"], n=32)
    for k, c in enumerate(("fltr", "fltg", "fltb")):
        q = math.radians(90 + 120 * k)
        cylinder(D @ T((.13 * math.cos(q), -.006, .13 * math.sin(q) - 0)) @ RX(-90), .075, .027, MATS[c], n=22)
    glow(tuple((lambda p: (p.x, p.z, -p.y))(M @ Vector((0, .85, 1.7)))), 16, (1, .92, .75), .05)
    box(W(1, 1.3, 1.45), (-.22, -.10, -.18), (.22, 0, .18), MATS["ironplate"], .01)
    for k, c in enumerate(("fltr", "fltg", "fltb")):
        cylinder(W(1, 1.3, 1.45) @ T((-.13 + .13 * k, -.10, 0)) @ RX(90), .035, .03, MATS[c], n=16)
    # film-can cabinet with a three-digit lock
    C = W(3, 2.0)
    box(C, (-1.0, -.5, 0), (1.0, 0, 2.05), MATS["ironplate"], .015), box(C, (-.95, -.53, .06), (-.02, -.50, 1.98), MATS["bluemetal"], .01), box(C, (.02, -.53, .06), (.95, -.50, 1.98), MATS["bluemetal"], .01), box(C, (-.13, -.58, 1.02), (.13, -.53, 1.18), MATS["oldbrass"], .01)
    for k in range(3):
        cylinder(C @ T((-.075 + .075 * k - .025, -.585, 1.10)) @ RY(90), .032, .05, MATS["mwhite"], n=18)
    letters(C @ T((0, -.535, 1.75)), "REELS", .16, "mwhite", "black", .003), sheet(C @ T((.5, -.535, 1.35)), "ml_film1", .3)
    for k in range(9):
        lathe(W(3, 4.6) @ T((0, -.4, .045 * k)), [(0, 0), (.20, 0), (.205, .02), (.20, .04), (0, .04)], MATS["steel" if k % 3 else "mfoil"], 28)
    for k in range(5):
        lathe(W(3, 5.2) @ T((0, -.45, .045 * k)), [(0, 0), (.20, 0), (.205, .02), (.20, .04), (0, .04)], MATS["steel"], 28)
    # splicing bench, armchair, the projectionist's supper
    B = W(2, 3.2)
    box(B, (-1.2, -.65, .80), (1.2, 0, .85), MATS["bench"], .01)
    for x in (-1.1, 1.1):
        box(B, (x - .04, -.6, 0), (x + .04, -.05, .8), MATS["bench"])
    for x in (-.6, .5):
        lathe(B @ T((x, -.33, 1.05)) @ RX(90), [(0, 0), (.18, 0), (.18, .008), (0, .008)], MATS["steel"], 28), box(B, (x - .02, -.34, .85), (x + .02, -.30, 1.05), MATS["iron"])
    p = B @ Vector((-.1, -.35, .85))
    desk_lamp(p.x, -p.y, .85, -110, 30), put("plastic_thermos", B @ T((.95, -.3, .85))), sheet(W(2, 1.2, 1.7), "ml_film2", .7, 2), sheet(W(2, 4.6, 1.75), "ml_film3", .6, -3), put("ArmChair_01", (52.4, 13.2, 0, 40)), A.garment(52.4, 13.1, "clothD", y=.45, s=1.2), I.ashtray(at(53.2, 13.9, .0)), put("wooden_crate_02", (51.2, 13.6, 0, 80)), papers(54.0, 12.0, .003, 6, .4), A.trace(52.0, 12.0, "steps", .7, 90)
    tube([W(0, 1.2, 2.6) @ Vector((0, -.1, 0)), W(0, 3.4, 2.6) @ Vector((0, -.1, 0))], .02, MATS["rust"]), K.tube_light(at(54.0, 12.8, H), 1.2, .5), K.caged_bulb(W(4, 3.0, 2.3), 14, True, (1, .2, .08))


reg("m_proj", "放映室", room_proj,
    [((51.0, 2.7, 13.3), (56.0, 1.0, 11.2), 21), ((57.9, 2.7, 11.6), (53.6, .9, 12.6), 21), ((55.6, 1.75, 14.6), (55.3, 1.45, 9.8), 24)],
    inside(PP, 6), [("m_staff2", 50.5, 11.9, 90), ("m_cinema", 57.99, 10.6, 151)],
    [(53.0, 14.3, 1.1, "片盒柜里（三位数锁）"), (57.4, 13.9, .87, "接片台上"), (52.4, 13.1, .5, "扶手椅上")],
    [(55.4, 10.7, "放映机：换片盘上有红绿蓝三块滤色片"), (55.9, 9.7, "放映窗，从这里看得见银幕"), (54.9, 15.6, "片盒柜，三位数的锁"), (52.4, 13.2, "放映员的椅子，搭着外套，人不在")],
    [], ["滤色片盘可转：红、绿、蓝、空", "放映窗里的银幕：同影院三张贴图", "通影院的单向门 (57.99,10.60) 宽1.0 高2.1"], level=3, weather=dict(dust=.5, grime=.7, fade=.15), look=dict(target=.17, warm=1.15), py=PY)


# ================================================================= freight lift and basement
def room_lift():
    H = 2.7
    W = shell(-1.4, -1.75, 1.4, 1.75, H, "bluemetal", "bluemetal", 1.2, "ironplate", {"S": [(0, 1.7, 2.3, hole)]}, band="yellowline", ceil="ironplate")
    for s, a, b in (("N", -1.4, 1.4), ("W", -1.75, 1.75), ("E", -1.75, 1.75)):
        for h in (.35, .95):
            G = W(s, (a + b) / 2, h)
            box(G, (-(b - a) / 2, -.06, 0), ((b - a) / 2, -.02, .16), MATS["bench"], .006)
        for k in range(int((b - a) / .7)):
            box(W(s, a + .35 + k * .7, 0), (-.012, -.02, 1.25), (.012, 0, H), MATS["ironplate"])
    P = W("E", 1.0, 1.35)
    box(P, (-.16, -.06, -.34), (.16, 0, .34), MATS["stainless"], .01)
    for k, s in enumerate(("B1", "1", "2", "3")):
        cylinder(P @ T((-.06, -.06, -.24 + k * .14)) @ RX(90), .035, .02, MATS["bulb" if s == "3" else "mwhite"], n=18), letters(P @ T((.07, -.062, -.24 + k * .14)), s, .07, "mblack", "black", .002)
    letters(W("N", 0, 2.1), "FREIGHT ONLY", .20, "mwhite", "bold", .003), letters(W("N", 0, 1.8), "MAX 2000 KG", .15, "yellowline", "bold", .003)
    # company stretcher half loaded, bands swept into the corner: the way the blues left
    A.hospital_bed(at(-.75, -.45, 0, 0), "linen"), box(at(-.75, -.2, .66), (-.47, -.03, 0), (.47, .03, .012), MATS["panelwood"]), box(at(-.75, -.9, .66), (-.47, -.03, 0), (.47, .03, .012), MATS["panelwood"])
    for k in range(17):
        band(1.0 + rnd.gauss(0, .13), -1.35 + rnd.gauss(0, .12), "B", .003 * k)
    A.shoe(.7, -1.3, 20), A.shoe(.95, -.8, 130, "mcA", .8), A.trace(.3, .5, "drag0", .9, 0), A.mark(W("W", .6, 1.6), "handdrag", .7, 4), A.mark(W("N", .75, 1.45), "tally", .5), quad(at(.2, .9, .01) @ RX(-90), .2, .28, "doc2")
    K.tube_light(at(0, -.5, H, 90), 1.2, .6), glow((.2, 2.3, .8), 9, (1, .75, .45), .1), lamp("AREA", V3(0, 1.7, 1.9), 14, MOON, 1.0, aim=V3(0, .5, 0))


reg("m_lift", "货梯", room_lift,
    [((1.2, 2.45, -1.5), (-.3, .8, .9), 17), ((-1.2, 2.45, 1.55), (.5, .8, -.9), 17)],
    [[-.2, -1.6, 1.25, 1.65], [-1.25, .75, 1.25, 1.65]], [("m_atriume", 0, 1.75, 180, 1.7), ("m_ring2", 0, 1.75, 180, 1.7), ("m_ring3", 0, 1.75, 180, 1.7), ("m_b1", 0, 1.75, 180, 1.7)],
    [], [(1.4, 1.0, "楼层按钮：B1、1、2、3"), (1.0, -1.35, "扫进角落的蓝腕带，十七条"), (-.75, -.5, "公司的担架床，带束缚带")],
    [], ["两扇轿门 (0,1.75) 宽1.7 高2.3", "楼层按钮灯"], weather=dict(dust=.3, grime=.9, fade=.2), look=dict(target=.16, sat=.95), off=(31.1, -6.95), py=PY)


def b1Y(x, z):
    return min(1.98, (x - 7.6) / .28 * .18) if z > 3.4 and x > 7.6 else 0.0


def room_b1():
    H = 2.7
    P = lambda s, x0, z0, x1, z1, g=(): K.slab(I.wall_frame(s, x0, z0, x1, z1), abs(x1 - x0) if s in "NS" else abs(z1 - z0), H + .1, "mblock", "concgrey", 1.2, g, band="yellowline", base="black")
    I.floor(5.2, -5, 50.5, 5.6, "mdock"), I.ceiling(5.2, -5.1, 50.6, 5.7, H, "concbase")
    P("N", 5.2, -5, 50.5, -5, [(18.3 - 5.2, 1.2, 2.1, d_steel, "ml_power", "rustpaint"), (26.8 - 5.2, 1.1, 2.1, d_steel, None, "rustgreen"), (31.1 - 5.2, 1.7, 2.3, hole), (42.5 - 5.2, 1.6, 2.2, d_steel, "ml_press", "ironplate")])
    P("S", 13, -1.2, 50.5, -1.2, [(50.5 - 43.6, 1.3, 2.1, d_steel, "ml_staff", "stainless"), (50.5 - 29.9, 1.2, 2.1, d_steel, None, "rustpaint")]), P("E", 50.5, -5, 50.5, -1.2), P("W", 5.2, -5, 5.2, 5.6), P("S", 5.2, 5.6, 13, 5.6), P("E", 13, -1.2, 13, 5.6)
    # stairs up to the staff passage
    for i in range(20):
        box(Matrix(), (7.6 + i * .28, -5.45, max(0, .18 * i - .3)), (7.6 + (i + 1) * .28 + .01, -3.45, .18 * (i + 1)), MATS["concgrey"], .006)
    box(Matrix(), (7.6, -3.45, 0), (13, -3.35, .9), MATS["concgrey"]), tube([V3(7.6, 1.0, 3.45), V3(12.9, 4.3, 3.45)], .02, MATS["rustpaint"]), sheet(at(5.21, 1.0, 1.8, 90), "ml_rail", 1.5)
    # pipes, cable trays, carts of linen, a queue of loaded trolleys waiting for the lift
    for z, y, r, m in ((-4.8, 2.45, .09, "rust"), (-4.55, 2.5, .05, "copper"), (-4.28, 2.42, .11, "ironplate"), (-3.98, 2.54, .05, "rust")):
        pipe_run([(13.2, y, z), (47.2 if z > -4.4 else 50.3, y, z)], r, m)
    for x in (15.5, 21.0, 28.0, 34.5, 39.0, 46.5):
        box(Matrix(), (x - .05, 1.2, H - .12), (x + .05, 5, H), MATS["ironplate"])
    for x, z, a in ((34.2, -4.35, 90), (36.6, -4.35, 90), (39.2, -4.35, 88)):
        A.hospital_bed(at(x, z, 0, a), "linen", bare=True), A.body_bag(x, z, a, .47)
    put("industrial_storage_cart", (22.5, -1.75, 0, 90)), put("hand_truck", (24.6, -1.5, 0, 180)), put("cardboard_box_01", (16.4, -1.7, 0, 10)), put("cardboard_box_01", (15.8, -1.65, 0, -8)), put("cardboard_box_01", (16.1, -1.7, .42, 4)), put("trashbag", (46.4, -4.4)), put("trashbag", (45.8, -4.5, 0, 40)), put("trashbag", (46.2, -4.3, .3, 90)), put("wheelchair_01", (33.0, -1.8, 0, 160)), put("oil_tin", (28.4, -1.6)), put("propane_tank", (27.9, -1.55)), put("metal_trash_can", (20.2, -4.6), only="metal_trash_can_rust")
    put("wooden_ladder", at(23.4, -4.95) @ RX(-9)), put("wooden_broom", at(24.4, -4.95) @ T((0, -.1, 0)) @ RX(-6)), put("vintage_flashlight", (17.4, -2.2, 0, 60)), A.corpse("prone_worker", 19.9, -2.2, 70, pool=1.0), A.corpse("sit_worker", 50.0, -2.2, -90, pool=.8), A.trace(25.6, -3.0, "drag1", 1.0, 90), A.trace(31.1, -3.4, "drag0", 1.1, 0), A.trace(41.0, -2.6, "steps", .7, 90), A.mark(at(36.0, -1.2, 1.5, 180), "w_down", 1.4, 2), A.mark(at(21.5, -5, 1.5), "handdrag", .8, -4), letters(at(31.1, -5, 2.48), "LIFT", .20, "yellowline", "black", .003), flat(37.5, -2.6, .004, 3.2, 1.6, "puddle"), flat(9.0, -1.0, .004, 2.2, 1.6, "puddle"), sheet(at(13.0, .8, 1.6, -90), "ml_notice", .5)
    put("cardboard_box_01", (6.0, -4.3, 0, 14)), put("wooden_crate_01", (6.1, 1.9, 0, 6)), papers(9.6, -3.0, .003, 6, .5)
    for x, k in ((10.0, .8), (17.0, 0), (22.2, 1), (31.1, 1), (38.2, .15), (43.6, 1), (48.6, 0)):
        K.tube_light(at(x, -3.1, H), 1.2, k, loose=22 if x == 48.6 else 0)
    fill(5.4, -4.8, 12.8, 5.2, H, 1.3), fill(13, -4.8, 50.3, -1.4, H, .8), K.caged_bulb(at(12.98, 2.9, 2.3, -90) @ RX(90), 14, True, (1, .15, .06)), K.caged_bulb(at(29.0, -4.98, 2.35) @ RX(90), 12, True, (1, .15, .06)), glow((12.2, 4.6, 4.6), 8, WARM, .1)


reg("m_b1", "地下后勤走廊", room_b1,
    [((5.7, 2.45, -4.4), (10.4, .7, 1.4), 22), ((13.4, 2.4, -1.6), (22.6, .7, -3.6), 26), ((30.0, 2.45, -1.6), (20.4, .6, -3.4), 26), ((28.4, 2.4, -1.6), (36.8, .7, -3.7), 26), ((50.0, 2.4, -4.5), (41.6, .7, -2.6), 25), ((40.6, 2.4, -1.6), (31.4, .7, -3.9), 26)],
    [[5.4, -4.85, 13.1, 2.9], [5.4, 2.8, 7.6, 5.4], [7.5, 3.6, 11.6, 5.35], [13.0, -4.85, 50.3, -1.35]],
    [("m_staff1", 9.6, 4.5, -90, 1.8), ("m_power", 18.3, -5, 180, 1.2), ("m_tools", 26.8, -5, 180), ("m_lift", 31.1, -5, 180, 1.7), ("m_press", 42.5, -5, 180, 1.6), ("m_boil", 29.9, -1.2, 0, 1.2), ("m_cold", 43.6, -1.2, 0, 1.3)],
    [(22.5, -1.8, .8, "储物车上"), (6.1, 1.9, .5, "木箱上"), (17.4, -2.2, .05, "工人掉的手电旁")],
    [(36.6, -4.3, "推床上装好的尸袋，排队等货梯"), (31.1, -4.8, "货梯：没有电"), (36, -1.2, "墙上的字"), (5.3, 1.0, "地下一层指示牌")],
    [(24.4, -2.9), (45.0, -2.8)], ["货梯外门 (31.1,-5) 宽1.7 高2.3", "供电前全黑：灯由游戏压暗"], b1Y, "z>3.4&&x>7.6?Math.min(1.98,(x-7.6)/.28*.18):0", level=-1, weather=dict(dust=.3, grime=1.0, fade=.2), look=dict(target=.14, sat=.9), py=PY)


def switchgear(M, w=.8, h=2.0, k=0):
    box(M, (-w / 2, -.55, 0), (w / 2, 0, h), MATS["ironplate"], .012), box(M, (-w / 2 + .03, -.57, .08), (w / 2 - .03, -.55, h - .06), MATS["paintgreen"], .008)
    for i in range(3):
        cylinder(M @ T((-.2 + .2 * i, -.57, h - .28)) @ RX(90), .065, .02, MATS["mwhite"], n=20), cylinder(M @ T((-.2 + .2 * i, -.57, h - .48)) @ RX(90), .014, .015, MATS[("redglow", "bulb", "black")[(i + k) % 3]], n=10)
    box(M, (-.05, -.62, .95), (.05, -.57, 1.25), MATS["enamelred"], .01)
    for i in range(6):
        box(M, (-w / 2 + .1, -.575, .16 + i * .05), (w / 2 - .1, -.568, .18 + i * .05), MATS["black"])


def room_power():
    H = 3.0
    W = shell(-4.5, -3.5, 4.5, 3.5, H, "mblock", "concgrey", 1.2, "mdock", {"S": [(2.8, 1.2, 2.1, d_steel, "ml_power", "rustpaint")]}, ceil="concbase", band="yellowline")
    for i in range(5):
        switchgear(W("N", -3.9 + i * .84), k=i)
    # main board: six big switches with lamps, a 60 A meter and the empty fuse clips
    B = W("N", 2.1)
    box(B, (-1.55, -.32, .55), (1.55, 0, 2.35), MATS["mdark"], .015), box(B, (-1.60, -.34, .50), (1.60, 0, .56), MATS["ironplate"], .01), box(B, (-1.60, -.34, 2.33), (1.60, 0, 2.40), MATS["ironplate"], .01)
    for i, s in enumerate(("LIFT", "PROJ.", "ACCESS", "B1 LT.", "COLD", "FOUNT.")):
        G = B @ T((-1.25 + i * .42, -.32, 1.05))
        box(G, (-.10, -.03, -.20), (.10, 0, .24), MATS["porcelain"], .012)
        on = i in (4, 5)
        tube([G @ Vector((0, -.04, 0)), G @ Vector((0, -.16, .13 if on else -.13))], .018, MATS["copper"]), lathe(G @ T((0, -.17, .14 if on else -.14)), [(0, -.035), (.028, 0), (0, .035)], MATS["enamelred"], 12), cylinder(G @ T((0, 0, .34)) @ RX(90), .022, .02, MATS["bulb" if on else "black"], n=12), letters(G @ T((0, -.003, -.29)), s, .062, "mwhite", "bold", .002)
    D = B @ T((-.55, -.33, 1.95))
    cylinder(D @ RX(90), .24, .03, MATS["mgold"], n=36), cylinder(D @ T((0, -.03, 0)) @ RX(90), .215, .004, MATS["dialwhite" if "dialwhite" in MATS else "mwhite"], n=36)
    for k in range(13):
        a = math.radians(210 - k * 20)
        box(D @ T((.17 * math.cos(a), -.036, .17 * math.sin(a))) @ RY(90 - math.degrees(a)), (-.004, -.002, 0), (.004, 0, .035), MATS["enamelred" if k > 9 else "ink"])
    tube([D @ Vector((0, -.045, 0)), D @ Vector((-.15, -.045, -.08))], .005, MATS["ink"]), letters(D @ T((0, -.037, -.11)), "60 A", .07, "ink", "black", .001)
    G = B @ T((.75, -.33, 1.95))
    box(G, (-.34, -.03, -.20), (.34, 0, .20), MATS["porcelain"], .01), letters(G @ T((0, -.033, .13)), "MAIN FUSE", .07, "ink", "bold", .001)
    for s in (-.2, .2):
        box(G, (s - .035, -.10, -.06), (s + .035, -.03, .06), MATS["copper"], .006)
    sheet(W("E", -1.6, 1.65), "ml_six", .72, 1), sheet(W("W", -1.4, 1.75), "ml_power", .7), spot((1.9, 2.8, -1.4), (2.0, 1.4, -3.5), 130, (1, .82, .56), .05, 75), glow((-2.4, 1.4, -2.3), 5, (1, .1, .05), .1)
    # transformers in a cage, cable trench, the electrician's corner with a cot
    for z in (.3, 1.9):
        box(at(-3.5, z), (-.6, -.55, .12), (.6, .55, 1.45), MATS["paintgreen"], .03)
        for k in range(8):
            box(at(-3.5, z), (-.55 + k * .15, -.62, .25), (-.52 + k * .15, .62, 1.3), MATS["ironplate"])
        for k in (-.3, 0, .3):
            lathe(at(-3.5 + k, z, 1.45), [(.05, 0), (.07, .05), (.04, .08), (.07, .13), (.04, .16), (.06, .22), (0, .25)], MATS["porcelain"], 14), wire([(-3.5 + k, 1.7, z), (-3.7 + k, 2.4, z), (-4.4, 2.75, z)], .014)
    for z in (-.7, 2.9):
        tube([V3(-4.5, 1.0, z), V3(-2.55, 1.0, z)], .02, MATS["yellowline"])
    tube([V3(-2.55, 1.0, -.7), V3(-2.55, 1.0, 2.9)], .02, MATS["yellowline"]), [tube([V3(-2.55, 0, z), V3(-2.55, 1.0, z)], .02, MATS["yellowline"]) for z in (-.7, .5, 1.7, 2.9)]
    for k in range(5):
        wire([(.6 + k * .1, .02, -3.0), (.3 + k * .12, .015, -1.2), (-1.0 + k * .1, .015, .4), (-2.4, .02, 1.0 + k * .12)], .016)
    put("metal_office_desk", W("E", 1.7) @ T((0, -.45, 0)), s=.9), desk_lamp(4.0, 1.3, .70, -90, 30), papers(4.0, 1.9, .705, 5, .14), put("vintage_radio_transceiver", at(4.1, 2.3, .70, -90), s=.7), A.drop("SchoolChair_01", 2.9, 1.7, 30, (90, 0)), put("metal_toolbox", (1.2, -2.5, 0, 14)), put("fire_alarm", W("S", .6, 1.6), wall=True), put("rubber_boots", (.4, 3.1, 0, 170)), A.garment(-.6, 3.0, "clothB"), A.trace(1.6, .8, "steps", .7, 170), flat(.2, 1.4, .004, 1.8, 1.2, "puddle"), pipe_run([(-4.4, 2.8, 3.2), (4.4, 2.8, 3.2)], .06, "rust")
    I.ceiling_lamp(at(.4, .8, H), .5, True, 26), K.caged_bulb(W("S", 1.6, 2.4) @ RX(0), 10, True, (1, .15, .06))


reg("m_power", "配电室", room_power,
    [((4.0, 2.6, 3.0), (-.4, 1.0, -1.8), 22), ((-2.0, 1.9, .4), (2.3, 1.4, -3.3), 25), ((-4.1, 2.6, -2.4), (1.6, .7, 1.6), 22)],
    [[-2.4, -3.0, 4.35, 3.35], [-4.3, -2.9, -2.3, -.8]], [("m_b1", 2.8, 3.5, 180, 1.2)],
    [(4.0, 2.0, .72, "值班桌上"), (1.2, -2.5, .3, "工具箱里")],
    [(2.1, -3.2, "主配电盘：六个开关、六十安的表、空着的保险丝夹"), (4.5, -1.6, "配电室告示：各路用电"), (-3.5, 1.1, "变压器，还在嗡嗡响"), (4.1, 2.3, "一台收不到台的收音机")],
    [], ["六个开关手柄和指示灯：墙面 z=-3.5，x=.85 起每隔 .42，高 1.05", "电流表指针 (1.55,-3.2) 高1.95", "保险丝夹 (2.85,-3.2) 高1.95"], level=-1, weather=dict(dust=.4, grime=.9, fade=.15), look=dict(target=.16, warm=1.15), off=(15.5, -8.5), py=PY)


def room_tools():
    H = 2.7
    W = shell(-2.9, -3, 2.9, 3, H, "mblock", "concgrey", 1.2, "mdock", {"S": [(.35, 1.1, 2.1, d_steel, None, "rustgreen")]}, ceil="concbase")
    for z in (-1.9, .1, 2.0):
        shelf(W("W", z), 1.9, .45, 2.2, 5, "ironplate", .85, stock=themed("tool"), back=False)
    counter(W("N", 0) @ T((0, -.35, 0)), 4.6, .65, .9, "bench", "bench"), put("bench_vice_01", at(-1.5, -2.7, .9)), put("metal_toolbox", at(.2, -2.65, .9, 8)), desk_lamp(1.2, -2.6, .9, 0, 44), put("small_oil_can_01", at(.8, -2.5, .9)), box(W("N", 0, 1.15), (-2.2, -.03, 0), (2.2, 0, 1.2), MATS["mply"])
    pegtools(W("N", 0, .95) @ T((0, -.035, 0)), ((-1.75, 1.1, "saw"), (-1.05, 1.1, "saw"), (-1.95, .6, "ham"), (-1.6, .6, "ham"), (-1.25, .6, "ham"), (-.9, .6, "ham"), (-.45, .8, "axe"), (-.1, .8, "axe"), (.55, 1.1, "wre"), (.8, 1.1, "wre"), (1.05, 1.1, "wre"), (1.3, 1.1, "wre"), (.55, .6, "wre"), (.8, .6, "wre"), (1.05, .6, "wre"), (1.8, 1.05, "saw"), (1.55, .55, "ham"), (1.9, .55, "ham")))
    spot((.2, 2.6, -1.4), (0, 1.7, -3), 90, (1, .84, .60), .06, 110)
    put("tool_cart", (2.4, -.6, 0, -90)), put("portable_generator", (2.2, 1.1, 0, -90)), put("metal_jerrycan", (2.4, 2.0)), put("metal_jerrycan_green", (2.45, 2.4, 0, 30)), put("wooden_ladder", W("E", .2, 0) @ RX(-8)), put("small_lpg_tank", (-1.8, 2.7)), K.valve(W("E", -1.8, 1.5)), pipe_run([(2.75, .1, -1.8), (2.75, 2.6, -1.8)], .05, "rust"), crate(-.9, 1.0, 20), papers(-.2, .4, .003, 4, .3), A.trace(.4, 1.8, "steps", .7, 0), put("oil_tin", (-1.4, -1.9)), flat(.9, .6, .004, 1.0, .8, "oil" if "oil" in MATS else "blooddry"), sheet(W("E", 2.2, 1.7), "ml_staff", .5), A.garment(1.4, -1.6, "clothB")
    I.ceiling_lamp(at(0, .3, H), .5, True, 50)


reg("m_tools", "工具间", room_tools,
    [((2.4, 2.35, 2.5), (-.6, .8, -1.0), 20), ((-2.2, 2.3, -2.2), (.8, .7, 1.0), 20)],
    [[-2.4, -2.3, 2.75, 2.85]], [("m_b1", .35, 3, 180)],
    [(.2, -2.6, .95, "工作台的工具箱里"), (2.4, -.6, .85, "工具车上"), (-2.6, .1, 1.1, "铁架中层"), (-.9, 1.0, .4, "公司的箱子上")],
    [(0, -3, "工具墙，一件不少：没人来得及拿"), (2.2, 1.1, "发电机，油箱是空的")], [], [], level=-1, look=dict(target=.17, warm=1.25), off=(26.45, -8.0), py=PY)


def room_press():
    H = 3.6
    W = shell(-5.5, -4, 5.5, 4, H, "mblock", "concgrey", 1.2, "mdock", {"S": [(1.0, 1.6, 2.2, d_steel, "ml_press", "ironplate")]}, ceil="concbase", band="yellowline")
    # the compactor: hopper, ram, control post; bales of clothes, shoes, cases
    M = at(-1.6, -2.4)
    box(M, (-1.9, -1.2, 0), (1.9, 1.3, .35), MATS["ironplate"], .02), box(M, (-1.9, -1.2, .35), (-1.7, 1.3, 1.7), MATS["rustgreen"], .02), box(M, (1.7, -1.2, .35), (1.9, 1.3, 1.7), MATS["rustgreen"], .02), box(M, (-1.9, 1.1, .35), (1.9, 1.3, 2.9), MATS["rustgreen"], .02), box(M, (-1.7, -1.2, .35), (1.7, -1.05, .95), MATS["rustgreen"], .02), box(M, (-1.6, -.9, 2.1), (1.6, 1.05, 2.45), MATS["ironplate"], .02), box(M, (-1.9, -1.25, .92), (1.9, -1.05, 1.0), MATS["yellowline"], .01)
    for s in (-1, 1):
        cylinder(M @ T((s * .9, 0, 2.45)), .12, 1.1, MATS["chrome"], n=20), cylinder(M @ T((s * .9, 0, 2.95)), .20, .65, MATS["ironplate"], n=20)
        box(M, (s * 1.8 - .1, -1.2, 1.7), (s * 1.8 + .1, -1.0, 2.9), MATS["rustgreen"], .02)
    box(M, (-1.9, -1.2, 2.75), (1.9, -1.0, 3.0), MATS["rustgreen"], .02), letters(M @ T((0, -1.21, 2.87)), "KEEP CLEAR", .17, "yellowline", "black", .004)
    for _ in range(13):
        A.garment(-1.6 + rnd.uniform(-1.4, 1.4), -2.4 + rnd.uniform(-.7, .7), rnd.choice(("clothA", "clothB", "clothC", "clothD", "mcA", "mcB", "mcE", "linen")), y=.75 + rnd.uniform(0, .25), s=rnd.uniform(1.0, 1.5))
    for i, (x, z, y, a) in enumerate(((3.6, -3.0, 0, 4), (4.6, -3.1, 0, -5), (4.1, -3.1, .86, 8), (4.7, -1.8, 0, 84), (4.65, -1.75, .86, 92))):
        B = at(x, z, y, a)
        box(B, (-.46, -.40, 0), (.46, .40, .85), MATS[("clothA", "clothD", "clothB", "clothC", "mcE")[i]], .09)
        for q in (-.25, 0, .25):
            tube([B @ Vector(p) for p in ((q, -.41, 0), (q, -.41, .86), (q, .41, .86), (q, .41, 0))], .006, MATS["steel"])
        for _ in range(9):
            v = B @ Vector((rnd.uniform(-.4, .4), -.40, rnd.uniform(.1, .75)))
            box(T(v) @ RZ(a + rnd.uniform(-20, 20)) @ RX(rnd.uniform(-30, 30)), (-.12, -.04, -.03), (.12, .05, .03), MATS[rnd.choice(("mcA", "mcB", "mcC", "mcE", "mcF", "linen"))], .02)
    # the unsorted heap: cases and single shoes
    for k in range(34):
        A.shoe(-4.0 + rnd.gauss(0, .55), 1.4 + rnd.gauss(0, .5), side=rnd.random() < .5, mat=rnd.choice(("rubber", "panelwood", "mcA", "mahogany", "mwhite")), s=rnd.choice((1, 1, 1, .9, .7)))
    for x, z, a, y in ((-4.7, .4, 20, 0), (-4.8, 2.4, 70, 0), (-3.8, 2.9, 130, 0)):
        put("vintage_suitcase", (x, z, y, a))
    A.drop("wheelchair_01", -2.8, 2.9, 30, (88, 0)), bear(-4.2, .9, 60, .32), put("trashbag", (.6, -3.5)), put("trashbag", (1.2, -3.3, 0, 70)), put("trashbag", (.9, -3.4, .35, 20)), put("rusted_spade_01", W("E", 1.0, 0) @ T((0, -.1, 0)) @ RX(-8)), put("industrial_storage_cart", (4.6, 1.4, 0, 90))
    P = at(.85, -1.2)
    box(P, (-.05, -.05, 0), (.05, .05, 1.0), MATS["ironplate"]), box(P, (-.16, -.10, 1.0), (.16, .08, 1.42), MATS["yellowline"], .01)
    for k, m in enumerate(("exitglow" if "exitglow" in MATS else "bulb", "enamelred", "mblack")):
        cylinder(P @ T((0, -.10, 1.33 - k * .11)) @ RX(90), .032, .025, MATS[m], n=16)
    A.trace(-1.4, -.6, "drag1", 1.1, 0), A.trace(.6, 1.6, "drag0", 1.0, 10), flat(-1.4, -.8, .005, 2.0, .9, "blooddry"), A.corpse("prone_worker", 2.6, .4, 60, pool=1.0), A.mark(W("W", -1.0, 1.7), "w_sorry", 1.4, -2), band(-3.2, 1.0, "B"), band(-3.0, 1.7, "B"), sheet(W("E", -1.0, 2.1), "ml_press", .9)
    spot((-1.6, 3.4, .6), (-1.6, .8, -2.2), 260, (1, .84, .60), .08, 80), K.tube_light(at(3.0, 1.0, H), 1.2, 1), K.tube_light(at(-3.4, 2.2, H), 1.2, .4, loose=14), K.beacon(at(-1.6, -1.25, 3.05), 14, (1, .5, .05), "yellowline")


reg("m_press", "垃圾压缩站", room_press,
    [((4.8, 2.9, 3.3), (-1.4, .9, -1.6), 22), ((-4.9, 2.7, 3.4), (1.0, .8, -1.4), 22), ((1.6, 1.6, -.2), (-3.4, .6, 1.2), 23)],
    [[-5.3, -1.0, 5.3, 3.85], [.6, -2.9, 2.9, -.9]], [("m_b1", 1.0, 4, 180, 1.6)],
    [(4.6, 1.4, .85, "储物车上"), (-4.7, .4, .35, "行李堆上"), (.85, -1.2, 1.45, "压缩机操作台旁")],
    [(-1.6, -1.4, "压缩机：里面不是垃圾，是衣服"), (4.1, -2.7, "打成捆的衣服，五捆"), (-4.0, 1.4, "一堆单只的鞋"), (-5.5, -1.0, "墙上的字：对不起"), (-3.1, 1.3, "剪断的蓝腕带")],
    [(-.4, 1.2)], ["压缩机压板和绿、红按钮 (.85,-1.2)"], level=-1, weather=dict(dust=.4, grime=1.0, fade=.2), look=dict(target=.17, sat=.95), off=(41.5, -9.0), py=PY)


def room_boil():
    H = 3.8
    W = shell(-5.7, -4.1, 5.7, 4.1, H, "mbrick", "mbrick", 1.2, "mdock", {"N": [(.15, 1.2, 2.1, d_steel, None, "rustpaint")], "E": [(.8, 1.1, 2.1, hole)]}, ceil="concbase")
    # two riveted fire-tube boilers from 1911, one door open on dying coals
    for x, hot in ((-3.4, 1), (-.4, 0)):
        M = at(x, 2.1)
        cylinder(M @ T((0, 1.5, 1.45)) @ RX(90), 1.12, 3.0, MATS["ironplate"], n=44), cylinder(M @ T((0, -1.42, 1.45)) @ RX(90), 1.18, .10, MATS["rustpaint"], n=44)
        for k in range(24):
            a = k * math.pi / 12
            lathe(M @ T((1.10 * math.cos(a), -1.53, 1.45 + 1.10 * math.sin(a))) @ RX(90), [(0, .025), (.03, .015), (.035, 0)], MATS["iron"], 8)
        for z, r in ((1.95, .32), (.85, .42)):
            cylinder(M @ T((0, -1.52, z)) @ RX(90), r, .05, MATS["iron"], n=32) if not (hot and z < 1) else (cylinder(M @ T((0, -1.50, z)) @ RX(90), r, .035, MATS["mfire"], n=32), box(M @ T((-.45, -1.55, z)) @ RZ(-105), (0, -.05, -.42), (.84, 0, .42), MATS["iron"], .02), lamp("SPOT", M @ Vector((0, -1.62, z)), 130, (1, .36, .08), .15, aim=M @ Vector((.2, -4, 0)), angle=130, blend=.9))
        box(M, (-1.1, -1.4, 0), (1.1, 1.5, .40), MATS["mbrick"]), pipe_run([(x, 2.5, 1.2), (x, 3.4, 1.2)], .11, "rust"), K.valve(M @ T((.45, -1.55, 1.55))), cylinder(M @ T((-.45, -1.52, 2.05)) @ RX(90), .12, .04, MATS["mwhite"], n=24), tube([M @ Vector((-.45, -1.57, 2.05)), M @ Vector((-.38, -1.57, 2.12))], .005, MATS["ink"])
    pipe_run([(-5.5, 3.4, 1.2), (5.5, 3.4, 1.2)], .15, "rust"), pipe_run([(-5.5, 3.0, -3.8), (5.5, 3.0, -3.8)], .07, "copper"), pipe_run([(2.0, .1, 3.6), (2.0, 3.4, 3.6)], .09, "rust"), pipe_run([(4.9, .1, 3.4), (4.9, 3.6, 3.4)], .12, "ironplate"), K.valve(at(2.0, 3.45, 1.3))
    # water tank, pump, coal heap; blankets where the maintenance crew hid from the noise
    cylinder(at(3.6, 2.7, .3), .85, 1.9, MATS["rustgreen"], n=36), cylinder(at(3.6, 2.7, 0), .7, .3, MATS["iron"], n=20), put("Barrel_01", (5.0, -1.0)), put("barrel_03", (5.1, -1.8, 0, 30)), I.debris(-4.9, -.4, 0, 130, .4, "black", .07), put("rusted_spade_01", (-4.1, -.2, .03, 60)), counter(W("W", -2.6) @ T((0, -.4, 0)), 1.8, .6, .88, "bench", "bench"), put("metal_toolbox", at(-5.2, -2.4, .88, 90)), put("vintage_oil_lamp", at(-5.3, -3.0, .88)), glow((-5.0, 1.3, -3.0), 20, (1, .6, .25), .06)
    cot(at(-3.0, -3.3, 0, 90), blanket="mblanket"), cot(at(3.6, -3.4, 0, 90), blanket="clothB"), put("plastic_crate_01", (2.2, -3.5)), put("russian_food_cans_01", at(2.2, -3.5, .31)), A.shoe(-1.7, -2.8), papers(.6, -1.2, .003, 4, .4), flat(1.6, .4, .004, 2.6, 1.8, "puddle"), A.trace(3.6, .6, "drag0", .9, 90), A.mark(W("W", 1.0, 2.2), "w_quiet", 1.7, 1), sheet(W("N", 1.7, 1.6), "ml_staff", .5), A.corpse("sit_worker", 5.2, -2.7, -70, pool=.5), band(4.6, .7, "Y")
    lamp("AREA", V3(-1.9, 3.5, -1.6), 70, (1, .72, .45), 1.6, aim=V3(-1.9, 1.4, .7)), spot((-1.9, 3.3, -2.6), (-.4, 1.6, .6), 90, WARM, .08, 80), I.ceiling_lamp(at(1.4, -1.4, H), .9, True, 60), K.caged_bulb(W("E", 1.9, 2.4), 12, True, (1, .2, .07)), lamp("AREA", V3(5.4, 1.4, .8), 14, (.6, .85, 1), .9, aim=V3(3, 0, .6))


reg("m_boil", "锅炉房", room_boil,
    [((5.1, 3.0, -3.4), (-1.6, .8, .6), 22), ((-5.2, 2.9, -3.5), (1.4, .8, .2), 22), ((.0, 2.6, -3.7), (-2.6, .8, .8), 22)],
    [[-5.5, -3.9, 5.5, .35], [1.1, .3, 5.5, 1.7]], [("m_b1", .15, -4.1, 0, 1.2), ("m_cold", 5.7, .8, -90)],
    [(-5.2, -2.5, .9, "工作台上"), (3.6, -3.4, .45, "行军床上"), (5.0, -1.4, .95, "油桶上")],
    [(-3.4, .4, "一九一一年的锅炉，炉膛里还有余火"), (-3.0, -3.3, "维修班的铺盖：这里吵，外面听不见他们"), (-5.7, 1.0, "墙上的字：安静"), (5.7, .8, "通冷冻仓库的门，这边打不开")],
    [], ["通冷冻仓库的单向门 (5.7,.8) 宽1.1 高2.1"], level=-1, weather=dict(dust=.4, grime=1.0, fade=.2), look=dict(target=.16, fog=.014, warm=1.3), off=(29.75, 2.9), py=PY)


def room_cold():
    H = 3.0
    W = shell(-5.9, -4.1, 5.9, 4.1, H, "stainless", "mfrost", 1.6, "mdock", {"N": [(2.0, 1.3, 2.1, d_steel, "ml_staff", "stainless")], "W": [(.8, 1.1, 2.1, hole)]}, ceil="mfrost")
    for x0, x1, z0, z1 in ((-5.8, 5.8, 3.0, 4.0), (-5.8, -4.6, 1.8, 4.0), (4.4, 5.8, -4.0, 4.0)):
        flat((x0 + x1) / 2, (z0 + z1) / 2, .004, x1 - x0, z1 - z0, "mfrost")
    # evaporators with icicles
    for x in (-3.0, 2.6):
        box(at(x, 3.6, 2.2), (-1.1, -.4, 0), (1.1, .4, .62), MATS["stainless"], .02)
        for s in (-.55, .55):
            cylinder(at(x + s, 3.19, 2.5) @ RX(90), .24, .02, MATS["black"], n=28)
        for k in range(16):
            h = rnd.uniform(.08, .38)
            cylinder(at(x - 1.0 + k * .13, 3.25, 2.2 - h), .001, h, MATS["mfrost"], .016, 8)
    # food on one side, the site's other stock on the other: racks of bags with tags
    for x in (-4.4, -2.3):
        shelf(at(x, 4.05, 0, 180), 1.95, .5, 2.0, 4, "chrome", .6, size=(.18, .36), back=False)
    for i, x in enumerate((-.2, 1.3, 2.8, 4.3)):
        for y in (.30, 1.05) if i != 2 else (.30,):
            for s in (-.33, .33):
                tube([V3(x + s, y, 1.1), V3(x + s, y, 3.2)], .018, MATS["tubing"])
            box(at(x, 2.15, y), (-.36, -1.05, 0), (.36, 1.05, .02), MATS["stainless"]), A.body_bag(x, 2.15, rnd.uniform(-3, 3), y + .02)
        for sx in (-.36, .36):
            for z in (1.12, 3.18):
                tube([V3(x + sx, 0, z), V3(x + sx, 1.7, z)], .018, MATS["tubing"])
    for x, z, a in ((3.2, -2.6, 88), (4.9, -1.2, 4)):
        A.hospital_bed(at(x, z, 0, a), "linen", bare=True), A.body_bag(x, z, a, .47)
    # one opened from inside; a patient sat down by the door
    A.hospital_bed(at(-.4, -2.3, 0, 100), "linen", bare=True), A.garment(-.4, -2.2, "bodybag", y=.5, s=1.8), A.garment(.5, -1.4, "bodybag", s=1.3), A.trace(.9, -.6, "steps", .7, 120), A.mark(W("W", 1.7, 1.3) @ T((0, -.01, 0)), "claws", .9, 5), A.mark(W("W", -.4, 1.5), "hands", 1.2), A.corpse("sit_woman", -5.4, -.8, 90), A.corpse("sit_man", -5.4, -1.9, 80)
    for x, z, y, a in ((-4.9, -3.4, 0, 4), (-4.9, -3.4, .41, -3), (-4.1, -3.5, 0, 6), (-3.3, -3.5, 0, 0), (-3.7, -3.45, .41, 9)):
        crate(x, z, a, y)
    crate(-2.4, -3.45, 12, lid=False), put("medical_box", (-1.4, -3.6, 0, 20)), put("industrial_storage_cart", (-2.6, .6, 0, 80)), papers(-2.6, -1.6, .003, 5, .4), band(.2, -1.7, "Y"), band(2.0, .3, "B"), sheet(W("N", -.4, 1.7), "ml_list", .6), sheet(W("E", 0, 1.8), "ml_bio", .5)
    for x in (-3.6, -1.2):
        tube([V3(x, 2.75, -1.2), V3(x, 2.75, 2.6)], .03, MATS["steel"])
        for z in (-.4, .5, 1.4):
            M = at(x, z, .9)
            if x < -3 or z > 1:
                lathe(M, [(0, 0), (.12, .05), (.16, .35), (.12, .8), (.15, 1.05), (.05, 1.35), (0, 1.4)], MATS["linen"], 14), tube([M @ Vector((0, 0, 1.38)), M @ Vector((0, 0, 1.86))], .008, MATS["steel"])
    for x, z, k in ((-3.0, -1.6, 1), (1.6, -1.0, 1), (4.0, 1.2, .15), (-.6, 2.2, .8)):
        K.tube_light(at(x, z, H), 1.2, k, (.68, .88, 1))
    lamp("AREA", V3(1.5, 2.7, .2), 60, (.55, .8, 1), 2.0, aim=V3(1.5, 0, 1.4)), glow((-5.3, 2.4, .8), 10, (1, .4, .15), .1)


reg("m_cold", "冷冻仓库", room_cold,
    [((5.3, 2.6, -3.5), (-.6, .7, .6), 22), ((-5.3, 2.6, 3.4), (1.0, .7, -1.2), 22), ((-2.0, 1.6, -2.9), (1.8, .8, 1.8), 23)],
    [[-5.7, -2.95, 5.7, .95], [-5.7, .9, -.9, 3.3], [-.9, -3.9, 5.7, -2.8]], [("m_b1", 2.0, -4.1, 0, 1.3), ("m_boil", -5.9, .8, 90)],
    [(-1.4, -3.6, .3, "墙边的药箱"), (-2.6, .6, .85, "储物车上"), (-2.4, -3.4, .4, "开着盖的补给箱里")],
    [(-.3, -2.2, "一只从里面撕开的尸袋"), (2.0, 1.4, "架子上的尸袋，挂着黄牌"), (-3.6, .5, "冻肉和人挂在同一间屋里"), (-5.4, -1.3, "靠门坐着的两个人，门从外面锁着"), (-3.7, -3.3, "公司的箱子：九月二十八日收货")],
    [(.9, -.4)], ["通锅炉房的单向门 (-5.9,.8) 宽1.1 高2.1，从这边打开"], level=-1, weather=dict(dust=.1, grime=.7, fade=.05), look=dict(target=.18, sat=.85, warm=.6, fog=.02), off=(41.6, 2.9), py=PY)


# ================================================================= skybridge
def room_skywalk():
    """Runs along x from the arcade (west) to the TV station (east); glass both sides, the street nine metres below."""
    L_, HW_, H = 24.0, 1.7, 3.0
    I.floor(0, -HW_, L_, HW_, "mterr"), box(Matrix(), (0, -HW_ - .2, -.5), (L_, HW_ + .2, -.02), MATS["miron"]), box(Matrix(), (0, -HW_ - .1, H), (L_, HW_ + .1, H + .15), MATS["miron"])
    for s in (-1, 1):
        n = 10
        for i in range(n + 1):
            x = i * L_ / n
            tube([V3(x, 0, s * HW_), V3(x, H - .5, s * HW_), V3(x, H, s * (HW_ - .5))], .055, MATS["miron"])
        for h in (.45, 1.05, 2.45):
            tube([V3(0, h, s * HW_), V3(L_, h, s * HW_)], .03 if h != 1.05 else .04, MATS["miron" if h != 1.05 else "mgold"])
        box(Matrix(), (0, -s * HW_ - .03, 0), (L_, -s * HW_ + .03, .45), MATS["miron"])
        for i in range(n):
            if (s, i) in ((-1, 5), (1, 7)):
                A.glass_bits((i + .5) * L_ / n, s * (HW_ - .4), 60, .4)
                continue
            box(Matrix(), (i * L_ / n + .06, -s * HW_ - .006, .48), ((i + 1) * L_ / n - .06, -s * HW_ + .006, 2.43), MATS["glassm"])
    # end walls
    for x, a, to in ((0, 90, "FOUNDERS ARCADE"), (L_, -90, "HARBOR BROADCASTING")):
        F = at(x, HW_ if a == 90 else -HW_, 0, a)
        K.slab(F, 2 * HW_, H, "mcreamst", "mcream", 1.2, [(HW_, 1.8, 2.4, hole if x == 0 else K.door_swing, *(() if x == 0 else ("stainless",)))], base="mdark"), letters(at(x, 0, 2.68, a) @ T((0, -.02, 0)), to, .20, "mgold", "serif", .01)
    # what the crossing left behind; crates that never got over
    crate(16.6, 1.25, 4), crate(16.6, 1.25, -5, .39), A.hospital_bed(at(19.0, -1.1, 0, 90), "linen", bare=True), A.body_bag(19.0, -1.1, 90, .47), A.corpse("sit_medic", 7.0, 1.35, 180, pool=.5), A.luggage(4.2, -.9, 40), A.trace(11.6, .1, "drag0", 1.0, 90), A.trace(17.4, .2, "steps", .7, 90), band(12.4, -.5, "B"), band(9.7, .6, "W"), papers(13.6, .5, .003, 7, .5), flat(12.4, -.9, .004, 1.8, 1.1, "puddle"), A.shoe(10.4, -1.2)
    y0 = -9.5
    city(0, L_, 0, y0), station_front(L_ + .4, y0)
    # south side: the street with the arcade's front doors, chained; people pressed inside
    box(Matrix(), (-30, -40, y0 - .3), (60, 40, y0), MATS["asphalt" if "asphalt" in MATS else "mdock"])
    F = at(9.5, 20.0, y0, 180)
    box(F, (-22, 0, 0), (22, 3, 16), MATS["mbrick"])
    for k in range(-4, 5):
        for h in (6.2, 10.0):
            box(F, (k * 4 - .9, -.06, h), (k * 4 + .9, 0, h + 2.2), MATS["mcreamst"], .02), box(F, (k * 4 - .75, -.08, h + .15), (k * 4 + .75, -.05, h + 2.05), MATS["cwin" if k in (-1, 2) and h < 7 else "ctower"])
    box(F, (-5.2, -.5, 4.6), (5.2, 0, 5.3), MATS["mcreamst"], .03), letters(F @ T((0, -.52, 4.95)), "FOUNDERS ARCADE", .55, "mgold", "serif", .03), box(F, (-4.4, -.05, 0), (4.4, .02, 4.4), MATS["mlit2"])
    for k in range(5):
        box(F, (-4.4 + k * 2.2 - .10, -.16, 0), (-4.4 + k * 2.2 + .10, 0, 4.5), MATS["miron"], .02)
    box(F, (-4.4, -.14, 2.6), (4.4, 0, 2.75), MATS["miron"])
    for h in (.9, 1.35, 1.8):
        K.chain(F @ Vector((-4.3, -.22, h + .15)), F @ Vector((4.3, -.22, h - .1)), .35, .05)
    import victims
    for k in range(14):
        p = F @ Vector((-3.9 + k * .6, -.10, 0))
        A.corpse(rnd.choice(("reach_man", "wave_woman", "stand_man", "reach_woman")), p.x, -p.y, 180 + rnd.uniform(-15, 15), y=y0) if "reach" in victims.POSES else None
    lamp("AREA", F @ Vector((0, -1.0, 3.6)), 700, (1, .60, .28), 6.0, aim=F @ Vector((0, -5, 0))), lamp("SPOT", V3(9.5, 1.0, 9.0), 2600, MOON, .4, aim=F @ Vector((0, 0, 2.0)), angle=70, blend=.8)
    for x, z, a in ((1.5, 12.0, 70), (15.6, 13.0, 110), (20.0, 8.5, 95)):
        put("covered_car", (x, z, y0, a))
    for x, z in ((13.0, 14.6), (5.5, 13.6)):
        for q in range(6):
            lathe(at(x + rnd.gauss(0, .5), z + rnd.gauss(0, .3), y0), [(0, 0), (.35, .3), (.25, .9), (.08, 1.6), (0, 2.0)], MATS["cfire"], 8)
        lamp("POINT", V3(x, y0 + 2.5, z), 900, (1, .4, .1), .5)
    for z, e in ((-9, 420), (8, 260)):
        lamp("AREA", V3(12, 7, z), e, MOON, 9.0, aim=V3(12, 0, 0))
    K.tube_light(at(4.4, 0, H, 90), 1.2, .8), K.tube_light(at(13.2, 0, H, 90), 1.2, 0, loose=20), K.tube_light(at(21.6, 0, H, 90), 1.2, .9)


reg("skywalk", "空中连廊", room_skywalk,
    [((.8, 2.5, 1.2), (13.0, .9, -1.6), 24), ((15.6, 2.2, 1.3), (22.6, 2.0, -5.5), 21), ((23.2, 2.5, -1.2), (12.0, .7, .7), 25), ((13.4, 2.4, -1.35), (9.6, -5.2, 17.0), 24)],
    [[.15, -1.5, 23.85, 1.5]], [("m_bridge", 0, 0, 90, 1.8), ("tv_lobby", 24, 0, -90, 1.8)],
    [(16.6, 1.2, .85, "没运过去的补给箱上")],
    [(12.0, -1.6, "整座城：烧着的街区，电视台的天线还亮着红灯"), (10.0, 1.6, "往下看：正门外面缠着三道铁链，门里的人还在推"), (19.0, -1.0, "推到一半的担架床")],
    [], ["通商场的门 (0,0) 宽1.8 高2.4"], level=2, weather=dict(dust=.35, grime=.6, fade=.1), look=dict(target=.17, sat=1.05), py=PY)
