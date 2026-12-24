"""Inventory art: every item modelled up close and rendered as a turntable strip.

    python ui_items.py <asset_dir> <font_dir> <out_dir> [items...] [--frames 16] [--samples 24]

Each item becomes {id}.webp, FRAMES cells of 320x240 side by side with alpha; cell 0 is the tray icon.
Models are in centimetres, z up, with their most readable side towards -y.
"""
import argparse
import math
import random
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont

import interiors
import kit
from interiors import MATS, RX, RY, RZ, T, box, cylinder, lamp, lathe, mesh, new_mat, plain, put, quad, text, tube
from kit import add
from ui_frame import worn

W, H = 320, 240
I4 = Matrix()
r = random.Random(4)


def label(name, w, h, draw, rough=0.55):
    """Printed carton face; `draw` paints on a PIL canvas of w x h."""
    im = Image.new("RGB", (w, h))
    draw(ImageDraw.Draw(im))
    a = np.asarray(im).astype(np.float32)
    n = np.random.default_rng(len(name)).normal(0, 1, (h // 6 + 1, w // 6 + 1))
    n = np.asarray(Image.fromarray(n.astype(np.float32)).resize((w, h), Image.BICUBIC))[..., None]
    im = Image.fromarray(np.clip(a * (0.93 + 0.07 * n) - 6 * np.maximum(n, 0), 0, 255).astype(np.uint8))
    path = TMP / f"{name}.png"
    im.save(path)
    m, nn = new_mat(name)
    img = bpy.data.images.load(str(path))
    col = nn.new("ShaderNodeTexImage", {"Vector": nn.new("ShaderNodeTexCoord").outputs["UV"]}, image=img).outputs[0]
    nn.surface(nn.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": rough}))
    return name


def F(kind, size):
    return ImageFont.truetype(str(FONTS / f"{kind}.ttf"), size)


def turned(M, prof, mat, n=40):
    return lathe(M, prof, MATS[mat], n)


def extrude(pts, t, mat, M=I4, bevel=0.0):
    """Side profile in x/z, thickness t along y."""
    n = len(pts)
    v = [(x, s * t / 2, z) for s in (-1, 1) for x, z in pts]
    o = mesh("extr", v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], M, MATS[mat])
    if bevel:
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments, b.limit_method = bevel, 3, "ANGLE"
    return o


# ---------------------------------------------------------------- weapons
def knife():
    extrude([(1.0, -1.55), (15.5, -1.55), (18.2, -0.2), (19.6, 1.35), (13.0, 1.30), (11.8, 1.75), (1.0, 1.75)], 0.42, "blade", bevel=0.10)
    extrude([(1.0, -1.58), (15.4, -1.58), (18.0, -0.3), (17.2, -0.55), (15.0, -0.70), (1.0, -0.70)], 0.18, "edge", bevel=0.04)
    extrude([(2.5, 0.30), (12.0, 0.30), (12.0, 0.62), (2.5, 0.62)], 0.46, "gundark")
    box(I4, (0.2, -1.0, -2.6), (1.1, 1.0, 2.5), MATS["gun"], 0.2)
    for i in range(11):
        turned(T((-0.1 - i * 1.02, 0, 0)) @ RY(-90) @ Matrix.Diagonal((1.0, 0.74, 1, 1)), [(0, 0), (1.42, 0), (1.62, 0.22), (1.62, 0.76), (1.42, 1.0), (0, 1.0)], "leatherwrap", 28)
    turned(T((-11.3, 0, 0)) @ RY(-90) @ Matrix.Diagonal((1.0, 0.8, 1, 1)), [(0, 0), (1.7, 0), (1.9, 0.4), (1.7, 1.3), (0.7, 1.6), (0, 1.6)], "gun", 28)


def handgun():
    put("service_pistol", RZ(180), only=["slide_a", "pistol_a", "trigger_a", "hammer_a"], s=100)


def shotgun():
    extrude([(-37, -4.6), (-36.5, -11.2), (-30, -9.8), (-14, -4.3), (-9.5, -6.4), (-6.8, -5.6), (-6.0, -1.3), (-14, -0.3)], 3.6, "stockwood", bevel=1.1)
    box(I4, (-37.9, -1.75, -11.3), (-36.9, 1.75, -4.6), MATS["rubber"], 0.35)
    extrude([(-7, -2.4), (11, -2.4), (13.0, -1.5), (13.0, 2.4), (-2, 2.4), (-7, 0.8)], 3.2, "gun", bevel=0.45)
    box(I4, (-0.5, -1.72, 0.0), (6.5, -1.5, 1.5), MATS["gundark"], 0.1), box(I4, (0.2, -1.8, 0.25), (6.0, -1.6, 1.25), MATS["steelw"], 0.2)
    for rad, z, x1 in ((1.12, 1.35, 57), (1.18, -1.25, 47)):
        turned(T((12.5, 0, z)) @ RY(90), [(0, 0), (rad, 0), (rad, x1 - 12.5), (rad * 0.72, x1 - 12.5), (rad * 0.72, x1 - 16), (0, x1 - 16)], "gun", 32)
    turned(T((46.8, 0, -1.25)) @ RY(90), [(1.35, 0), (1.35, 2.0), (0.9, 2.6), (0, 2.6)], "gun", 32), box(I4, (45, -0.5, -1.2), (46.4, 0.5, 1.4), MATS["gun"], 0.15), cylinder(T((55.5, 0, 2.5)), 0.22, 0.5, MATS["brass"], n=16)
    prof = [(1.4, 0)]
    for i in range(13):
        prof += [(2.10, 0.35 + i * 1.12), (2.10, 0.95 + i * 1.12), (1.86, 1.1 + i * 1.12), (1.86, 1.35 + i * 1.12)]
    turned(T((20, 0, -1.25)) @ RY(90), prof + [(1.4, 15.2)], "stockwood", 40)
    tube([Vector(p) for p in ((-3.2, 0, -2.3), (-3.0, 0, -4.8), (-1.0, 0, -5.8), (2.4, 0, -5.4), (3.6, 0, -4.0), (3.8, 0, -2.3))], 0.32, MATS["gun"]), extrude([(-0.2, -2.3), (0.6, -4.9), (1.0, -4.8), (1.0, -2.3)], 0.6, "steelw", bevel=0.1)


def magnum():
    extrude([(-7.3, -10.4), (-3.2, -11.3), (-0.2, -3.6), (1.4, -2.4), (-0.8, 0.6), (-3.9, 1.0), (-4.3, -1.4), (-4.9, -5.0)], 2.9, "stockwood", bevel=0.8)
    extrude([(-4.0, 1.0), (-0.9, -2.2), (7.6, -2.2), (8.0, 2.9), (0.6, 2.9), (0.0, 3.3), (-2.8, 3.0)], 2.1, "nickel", bevel=0.35)
    C = T((1.1, 0, 0.45)) @ RY(90)
    turned(C, [(0, 0), (1.75, 0), (1.95, 0.25), (1.95, 4.3), (1.75, 4.7), (0, 4.7)], "nickel", 48)
    for i in range(6):
        a = math.radians(i * 60)
        turned(C @ T((2.02 * math.cos(a), 2.02 * math.sin(a), 1.6)), [(0, 0), (0.30, 0.3), (0.38, 1.0), (0.38, 3.2), (0, 3.2)], "gundark", 18)
    turned(T((7.6, 0, 1.75)) @ RY(90), [(0, 0), (0.98, 0), (0.98, 15.2), (0.86, 15.4), (0.58, 15.4), (0.58, 13.5), (0, 13.5)], "nickel", 40)
    extrude([(7.6, 2.3), (22.6, 2.3), (22.6, 3.15), (7.6, 3.15)], 0.8, "nickel", bevel=0.12), extrude([(7.6, -0.9), (16.0, -0.9), (17.0, 0.2), (22.6, 0.6), (22.6, 1.4), (7.6, 1.4)], 1.15, "nickel", bevel=0.3)
    extrude([(19.2, 3.1), (22.0, 3.1), (21.6, 4.15), (20.9, 4.15)], 0.32, "enamelred", bevel=0.06), box(I4, (0.4, -0.9, 2.8), (2.0, 0.9, 3.5), MATS["gundark"], 0.15)
    extrude([(-3.6, 1.2), (-2.2, 1.0), (-1.6, 3.2), (-2.7, 4.7), (-4.4, 4.9), (-4.6, 4.2), (-3.4, 3.4)], 0.75, "gundark", bevel=0.15)
    tube([Vector(p) for p in ((-0.4, 0, -2.1), (0.0, 0, -4.4), (2.0, 0, -5.4), (4.6, 0, -4.9), (5.6, 0, -2.1))], 0.30, MATS["nickel"]), extrude([(1.4, -2.1), (2.2, -4.5), (2.7, -4.4), (2.8, -2.1)], 0.55, "gundark", bevel=0.1)
    cylinder(T((-3.4, -1.55, -5.0)) @ RX(90), 0.35, 0.12, MATS["brass"], n=18)


# ---------------------------------------------------------------- ammunition
def cartridge(M, rad, h, tip=None, mat="brass", hull=None):
    turned(M, [(0, 0), (rad * 0.98, 0), (rad * 1.08, 0.05), (rad * 1.08, 0.18), (rad * 0.9, 0.24), (rad, 0.34), (rad, h if not hull else h * 0.32)], mat, 24)
    if hull:
        turned(M, [(rad * 0.98, h * 0.32), (rad * 0.98, h * 0.94), (rad * 0.8, h), (0, h * 0.97)], hull, 24)
    else:
        turned(M, [(rad * 0.93, h), (rad * 0.90, h + tip * 0.35), (rad * 0.6, h + tip * 0.8), (0, h + tip)], "copper", 24)


def ammo_box(name, big, small, bg, fg, w, d, h, shell):
    def face(d_):
        d_.rectangle([0, 0, 640, 400], fill=bg)
        d_.rectangle([0, 288, 640, 330], fill=fg)
        d_.text((320, 140), big, font=F("serif", 150), fill=fg, anchor="mm")
        d_.text((320, 309), small, font=F("type", 34), fill=bg, anchor="mm")
        d_.text((320, 364), "HARBOR ARMS CO.", font=F("type", 28), fill=fg, anchor="mm")
        d_.rectangle([12, 12, 628, 388], outline=fg, width=5)
    lab = label(name, 640, 400, face)
    plain("carton" + name, tuple((c / 255) ** 2.2 for c in bg), 0.6)
    t = 0.12
    c = MATS["carton" + name]
    for lo, hi in (((-w / 2, -d / 2, 0), (w / 2, -d / 2 + t, h)), ((-w / 2, d / 2 - t, 0), (w / 2, d / 2, h)), ((-w / 2, -d / 2, 0), (-w / 2 + t, d / 2, h)), ((w / 2 - t, -d / 2, 0), (w / 2, d / 2, h)), ((-w / 2, -d / 2, 0), (w / 2, d / 2, t))):
        box(I4, lo, hi, c, 0.03)
    for a, ww, off in ((0, w, d / 2), (180, w, d / 2), (90, d, w / 2), (-90, d, w / 2)):
        quad(RZ(a) @ T((0, -off - 0.015, h / 2)), ww * 0.985, h * 0.98, lab)
    box(T((0, d / 2, h)) @ RX(62), (-w / 2, 0, -t / 2), (w / 2, d * 0.98, t / 2), c, 0.03)
    shell(w, d, h)


def ammo9():
    def fill(w, d, h):
        for i in range(8):
            for j in range(5):
                cartridge(T((-w / 2 + 0.75 + i * 1.07, -d / 2 + 0.8 + j * 1.07, h - 2.0)), 0.48, 1.9, 1.0)
        for x, y, a in ((-5.6, -4.6, 25), (-3.0, -5.6, -50), (5.4, -4.4, 80)):
            cartridge(T((x, y, 0.5)) @ RZ(a) @ RY(90), 0.48, 1.9, 1.0)
    ammo_box("ammo9", "9mm", "50 CARTRIDGES", (28, 58, 92), (226, 214, 184), 9.4, 6.0, 4.6, fill)


def ammo44():
    def fill(w, d, h):
        for i in range(6):
            for j in range(4):
                cartridge(T((-w / 2 + 1.0 + i * 1.45, -d / 2 + 1.0 + j * 1.4, h - 2.8)), 0.62, 3.0, 1.2)
        for x, y, a in ((-6.0, -5.0, 20), (5.0, -5.2, 130)):
            cartridge(T((x, y, 0.65)) @ RZ(a) @ RY(90), 0.62, 3.2, 1.2)
    ammo_box("ammo44", ".44", "MAGNUM  24 CARTRIDGES", (30, 28, 27), (206, 162, 84), 9.6, 6.4, 5.6, fill)


def shells():
    def fill(w, d, h):
        for i in range(5):
            for j in range(3):
                cartridge(T((-w / 2 + 1.35 + i * 2.15, -d / 2 + 1.35 + j * 2.1, h - 4.6)), 1.0, 5.6, hull="hull")
        for x, y, a in ((-6.4, -6.0, 15), (4.6, -6.6, -160)):
            cartridge(T((x, y, 1.05)) @ RZ(a) @ RY(90), 1.0, 5.8, hull="hull")
    ammo_box("shells", "12", "GAUGE BUCKSHOT", (120, 26, 20), (232, 216, 176), 11.4, 7.0, 6.4, fill)


# ---------------------------------------------------------------- herbs
def plant(x, y, cols, s=1.0, seed=1):
    q = random.Random(seed)
    M = T((x, y, 0)) @ Matrix.Scale(s, 4)
    turned(M, [(0, 0), (3.0, 0), (3.1, 0.2), (4.0, 5.2), (4.35, 5.25), (4.5, 5.5), (4.5, 6.5), (4.3, 6.7), (3.95, 6.6), (3.85, 5.8), (0, 5.7)], "terracotta", 48)
    for _ in range(60):
        a, d = q.uniform(0, 6.28), q.uniform(0, 3.6)
        turned(M @ T((d * math.cos(a), d * math.sin(a), 5.6)), [(0, 0.35), (0.25, 0.2), (0.35, 0)], "soil", 7)
    n, k = 8, 4
    for i in range(46):
        t = i / 45
        a = i * 2.399 + q.uniform(-.2, .2)
        root, lift = 5.8 + t * 4.2, math.radians(12 + 66 * t + q.uniform(-8, 8))
        L, w = (6.6 - 2.6 * t) * q.uniform(0.85, 1.12), (1.35 - 0.35 * t) * q.uniform(0.9, 1.1)
        droop = q.uniform(0.9, 1.5) * (1.1 - 0.5 * t)
        v, stem = [], []
        for u in range(n + 1):
            s_ = u / n
            ang = lift - droop * s_
            stem.append((stem[-1][0] + L / n * math.cos(ang), stem[-1][1] + L / n * math.sin(ang)) if stem else (0.25, 0))
            ww = w * math.sin(math.pi * min(1, 0.06 + 0.94 * s_) ** 0.75) + 0.02
            for j in range(k + 1):
                c = (j / k - 0.5) * 2
                v.append((stem[-1][0], c * ww, stem[-1][1] + 0.30 * abs(c) * ww + 0.08 * math.sin(s_ * 16) * abs(c)))
        mesh("leaf", v, [(u * (k + 1) + j, (u + 1) * (k + 1) + j, (u + 1) * (k + 1) + j + 1, u * (k + 1) + j + 1) for u in range(n) for j in range(k)], M @ T((0, 0, root)) @ RZ(math.degrees(a)), MATS[cols], True)
    tube([M @ Vector((0, 0, 5.6)), M @ Vector((0.2, 0, 10.5))], 0.28, MATS["stem"])


def powder(M, cols):
    """Mixed herbs: ground leaves on a square of waxed paper."""
    n = 16
    v = [((i / n - .5) * 15, (j / n - .5) * 13, 0.5 + 2.2 * max(0, max(abs(i / n - .5), abs(j / n - .5)) * 2 - 0.55) ** 1.4 + 0.18 * math.sin(i * 1.7 + j * 0.9)) for i in range(n + 1) for j in range(n + 1)]
    mesh("wrap", v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], M, MATS["wax"], True)
    for i in range(1500):
        a, d = r.uniform(0, 6.283), 4.6 * r.random() ** 0.6
        h = 2.7 * max(0, 1 - (d / 4.7) ** 1.5) + 0.55
        s = r.uniform(0.18, 0.55)
        P = M @ T((d * math.cos(a) * 1.15, d * math.sin(a), h * r.uniform(0.8, 1.04))) @ RZ(r.uniform(0, 360)) @ RX(r.uniform(-60, 60))
        mesh("chip", [(-s, -s * .5, 0), (s, -s * .4, 0.03), (s * .7, s * .5, 0), (-s * .6, s * .6, 0.05)], [(0, 1, 2, 3)], P, MATS[cols[(int(a / 6.283 * len(cols)) + (r.random() < 0.18)) % len(cols)]])


# ---------------------------------------------------------------- everything else
def spray():
    def art(d):
        d.rectangle([0, 0, 1024, 512], fill=(226, 222, 208)), d.rectangle([0, 0, 1024, 70], fill=(24, 104, 66)), d.rectangle([0, 442, 1024, 512], fill=(24, 104, 66))
        for x in (256, 768):
            d.rectangle([x - 26, 96, x + 26, 236], fill=(24, 104, 66)), d.rectangle([x - 70, 140, x + 70, 192], fill=(24, 104, 66))
            d.text((x, 296), "急救喷雾", font=F("serif_sc", 74), fill=(44, 40, 38), anchor="mm"), d.text((x, 370), "FIRST AID SPRAY", font=F("type", 38), fill=(44, 40, 38), anchor="mm"), d.text((x, 412), "STERILE  300 ML", font=F("type", 26), fill=(90, 84, 78), anchor="mm")
    lab, n, R, z0, z1 = label("spraylabel", 1024, 512, art, 0.28), 64, 3.3, 1.0, 14.2
    o = mesh("can", [(R * math.sin(2 * math.pi * i / n), -R * math.cos(2 * math.pi * i / n), z) for i in range(n + 1) for z in (z0, z1)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], I4, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = ((lp.vertex_index // 2) / n + 0.25, lp.vertex_index % 2)
    turned(I4, [(0, 0.3), (2.9, 0.3), (3.1, 0), (3.4, 0.15), (3.45, 0.6), (3.3, 1.0)], "steelclean"), turned(I4, [(3.3, 14.2), (3.45, 14.5), (3.4, 14.9), (3.0, 15.1), (2.4, 16.0), (1.7, 16.6), (1.5, 16.6), (1.5, 17.0), (0, 17.0)], "steelclean")
    turned(T((0, 0, 17.0)), [(0.5, 0), (0.5, 0.7), (1.05, 0.7), (1.1, 0.9), (1.05, 2.1), (0.9, 2.3), (0, 2.15)], "white", 32), cylinder(T((0, -1.0, 18.5)) @ RX(90), 0.22, 0.12, MATS["black"], n=14)


def ribbon():
    turned(I4, [(0, 0), (6.6, 0), (6.8, 0.2), (6.8, 1.5), (6.6, 1.5), (6.6, 0.4), (0, 0.4)], "tin", 64)
    for x in (-3.1, 3.1):
        M = T((x, 0, 0.45))
        turned(M, [(0.5, 0), (2.9, 0), (2.95, 0.1), (2.9, 0.2), (0.9, 0.2), (0.9, 1.6), (2.9, 1.6), (2.95, 1.7), (2.9, 1.8), (0.5, 1.8), (0.5, 0)], "steelclean", 48), turned(M, [(0.9, 0.25), (2.5, 0.25), (2.5, 1.55), (0.9, 1.55)], "inkribbon", 48)
        for i in range(5):
            a = i * 72
            cylinder(M @ RZ(a) @ T((1.7, 0, 1.78)), 0.42, 0.06, MATS["black"], n=20)
    pts = [(-3.1 - 2.2, -1.0, 1.35), (-3.4, -3.2, 1.5), (0, -5.0, 1.9), (3.4, -3.4, 1.5), (5.3, -1.0, 1.35)]
    v = [(x, y, z + s) for x, y, z in pts for s in (-0.6, 0.6)]
    mesh("strip", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(pts) - 1)], I4, MATS["inkribbon"], True)


def keyring(metal, cn, en, tag, ink):
    M = T((0, 0, 0.3))
    pts = [Vector((-6.2 + 2.0 * math.cos(t), 0, 2.35 * math.sin(t))) for t in (math.pi * 2 * i / 40 for i in range(41))]
    tube(pts, 0.42, MATS[metal])
    turned(T((-4.0, 0, 0)) @ RY(90), [(0, -0.3), (0.55, -0.3), (0.85, 0), (0.55, 0.35), (0.85, 0.7), (0.5, 1.1), (0.46, 9.6), (0.6, 9.8), (0.46, 10.0), (0.40, 10.6), (0, 10.6)], metal, 28)
    extrude([(3.4, 0), (3.4, -2.8), (4.1, -2.8), (4.1, -1.9), (4.6, -1.9), (4.6, -2.9), (5.8, -2.9), (5.8, -1.6), (5.3, -1.6), (5.3, -1.0), (5.8, -1.0), (5.8, 0)], 0.42, metal, bevel=0.05)
    def art(d):
        d.rectangle([0, 0, 400, 240], fill=tag), d.rectangle([14, 14, 386, 226], outline=(96, 40, 26), width=5), d.text((215, 92), cn, font=F("serif_sc", 92 if len(cn) < 3 else 80 if len(cn) < 5 else 66), fill=ink, anchor="mm"), d.text((215, 178), en, font=F("type", 42), fill=ink, anchor="mm")
    lab = label("tag", 400, 240, art, 0.8)
    G = T((-10.4, -0.4, -3.4)) @ RY(18)
    box(G, (-3.3, 0.0, -2.0), (3.3, 0.14, 2.0), MATS["wax"], 0.03), quad(G @ T((0, -0.02, 0)), 6.5, 3.95, lab), quad(G @ RZ(180) @ T((0, -0.17, 0)), 6.5, 3.95, lab)
    tube([G @ Vector((2.6, 0.05, 1.2)), Vector((-8.4, -0.3, -0.6)), Vector((-7.9, 0.3, 0.7)), Vector((-8.6, 0.3, -0.7)), G @ Vector((2.6, 0.2, 1.2))], 0.07, MATS["tin" if cn == "公园" else "rubber"])


def storageKey():
    keyring("keybrass", "仓库", "STORAGE", (196, 176, 128), (50, 34, 24))


def parkKey():
    keyring("gun", "公园", "EVIDENCE C", (188, 184, 160), (44, 40, 36))


def theatreKey():
    keyring("steelclean", "手术室", "O.R.", (204, 212, 206), (24, 54, 48))


def crank():
    """Hand crank for the mortuary drawers: socket at the left, turning grip at the right."""
    turned(T((-7.0, 1.6, 0)) @ RX(90), [(0, 0), (1.5, 0), (1.62, 0.15), (1.62, 3.1), (1.45, 3.25), (0.82, 3.25), (0.82, 1.2), (0, 1.2)], "steelw", 6)
    extrude([(-7.6, -0.95), (5.6, -0.70), (6.4, 0), (5.6, 0.70), (-7.6, 0.95), (-8.3, 0)], 0.75, "gun", bevel=0.12)
    turned(T((5.6, 0.2, 0)) @ RX(90), [(0, -0.2), (0.62, -0.2), (0.62, 1.1), (0.95, 1.2), (1.15, 2.0), (1.22, 4.2), (1.05, 5.6), (0.55, 6.1), (0, 6.15)], "enamelred", 32)
    turned(T((5.6, 0.75, 0)) @ RX(90), [(0, -0.35), (0.78, -0.35), (0.85, -0.1), (0.85, 0.2), (0, 0.2)], "nickel", 6)
    text(T((-1.0, -0.40, 0)), "ST. AGNES  M-4", 0.95, MATS["brass"], depth=0.03)


def valveWheel():
    """Cast hand wheel off a sluice valve, five spokes and a square socket."""
    plain("enamelyel", (0.42, 0.24, 0.025), 0.42, coat=0.35)
    ring = lambda r, w, mat, y=0.0: tube([Vector((r * math.cos(t), y, r * math.sin(t))) for t in (math.pi * 2 * i / 60 for i in range(61))], w, MATS[mat])
    ring(8.2, 0.95, "enamelyel")
    for i in range(5):
        a = math.radians(90 + i * 72)
        c, s_ = math.cos(a), math.sin(a)
        tube([Vector((1.4 * c, 0.1, 1.4 * s_)), Vector((4.6 * c, 0.5, 4.6 * s_)), Vector((8.0 * c, 0, 8.0 * s_))], 0.58, MATS["enamelyel"])
    turned(T((0, 1.2, 0)) @ RX(90), [(1.0, 0), (2.1, 0), (2.25, 0.2), (2.25, 1.9), (1.9, 2.3), (1.0, 2.3), (1.0, 0)], "enamelyel", 36)
    turned(T((0, 1.0, 0)) @ RX(90), [(0.0, 0.0), (1.05, 0.0), (1.05, 2.0), (0.72, 2.0), (0.72, 0.6), (0, 0.6)], "steelw", 4)


def carKey():
    keyring("nickel", "17号车", "UNIT 17", (52, 66, 92), (222, 222, 210))


def key203():
    keyring("keybrass", "203", "ALDER HOTEL", (112, 34, 28), (236, 214, 164))


def serviceKey():
    keyring("gun", "员工通道", "SERVICE", (38, 40, 38), (226, 206, 150))


def key301():
    keyring("keybrass", "301", "OLD APTS", (176, 164, 130), (50, 34, 24))


def chiefKey():
    keyring("nickel", "局长室", "CHIEF", (34, 44, 66), (224, 196, 120))


def recordsKey():
    keyring("steelclean", "病案室", "RECORDS", (204, 212, 206), (24, 54, 48))


def pumpKey():
    keyring("gun", "泵房", "PUMPS  H", (196, 160, 40), (34, 28, 20))


def serum():
    """A loaded syringe, needle to the right."""
    turned(T((-5, 0, 0)) @ RY(90), [(1.42, 0), (1.42, 10.2), (0.7, 10.8), (0.42, 11.2), (0.42, 12.0), (0.12, 12.1), (0.09, 17.0), (0, 17.1)], "vial", 40)
    turned(T((-5, 0, 0)) @ RY(90), [(0, 2.6), (1.24, 2.6), (1.24, 10.0), (0.5, 10.6), (0, 10.6)], "milk", 40), turned(T((-5, 0, 0)) @ RY(90), [(0, 2.0), (1.30, 2.0), (1.30, 2.6), (0, 2.6)], "rubber", 40)
    turned(T((-5, 0, 0)) @ RY(90), [(0, -4.0), (1.35, -4.0), (1.45, -3.8), (1.35, -3.5), (0.34, -3.4), (0.34, 2.0), (0, 2.0)], "nickel", 32), box(T((-5, 0, 0)), (-0.25, -0.9, -2.9), (0.15, 0.9, 2.9), MATS["nickel"], 0.12)
    def art(d):
        d.rectangle([0, 0, 512, 256], fill=(214, 208, 188)), d.rectangle([0, 0, 512, 44], fill=(130, 30, 22)), d.text((256, 140), "04", font=F("serif", 130), fill=(40, 34, 30), anchor="mm"), d.text((256, 226), "GREENWAY  1 DOSE", font=F("type", 34), fill=(40, 34, 30), anchor="mm")
    lab, n = label("serumlabel", 512, 256, art, 0.3), 24
    o = mesh("band", [(x, -1.46 * math.cos(a), 1.46 * math.sin(a)) for a in (math.radians(-62 + 124 * i / n) for i in range(n + 1)) for x in (-2.0, 3.4)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], I4, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = (lp.vertex_index % 2, (lp.vertex_index // 2) / n)


def fuse():
    M = RY(90) @ T((0, 0, -7))
    turned(M, [(1.75, 2.6), (1.95, 2.8), (1.95, 11.2), (1.75, 11.4)], "porcelain", 48)
    for S_ in (M, T((0, 0, 0)) @ RY(-90) @ T((0, 0, -7))):
        turned(S_, [(0, 0.2), (1.5, 0.2), (2.05, 0.5), (2.1, 0.8), (2.1, 2.5), (2.2, 2.6), (2.2, 2.9), (1.9, 3.0)], "coppercap", 48), box(S_, (-0.22, -1.1, -2.6), (0.22, 1.1, 0.4), MATS["coppercap"], 0.08)
    def art(d):
        d.rectangle([0, 0, 512, 256], fill=(206, 200, 180)), d.rectangle([0, 0, 512, 34], fill=(130, 30, 22)), d.text((256, 116), "60 A", font=F("serif", 100), fill=(40, 34, 30), anchor="mm"), d.text((256, 204), "STREET MAINS  500 V", font=F("type", 34), fill=(40, 34, 30), anchor="mm")
    lab, n = label("fuselabel", 512, 256, art, 0.3), 24
    o = mesh("band", [(x, -1.98 * math.cos(a), 1.98 * math.sin(a)) for a in (math.radians(-62 + 124 * i / n) for i in range(n + 1)) for x in (-3.5, 3.5)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], I4, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = (lp.vertex_index % 2, (lp.vertex_index // 2) / n)


def radio():
    b = MATS["radioshell"]
    box(I4, (-3.4, -1.9, 0), (3.4, 1.9, 15.5), b, 0.55), box(I4, (-3.1, -2.15, 1.0), (3.1, -1.7, 8.4), b, 0.25), box(I4, (-3.55, -2.0, 0.8), (3.55, 2.0, 1.3), MATS["gundark"], 0.1), box(I4, (-3.55, -2.0, 8.9), (3.55, 2.0, 9.3), MATS["gundark"], 0.1)
    for i in range(9):
        box(I4, (-2.5, -2.25, 1.8 + i * 0.68), (2.5, -2.1, 2.1 + i * 0.68), MATS["black"], 0.04)
    box(I4, (-2.5, -2.02, 10.6), (2.5, -1.85, 13.6), MATS["black"], 0.15), box(I4, (-2.2, -2.08, 10.9), (2.2, -1.95, 13.3), MATS["lcd"], 0.05), text(T((0, -2.1, 12.1)), "CH 17", 1.5, MATS["black"], depth=0.02)
    turned(T((2.1, 0, 15.4)), [(0.9, 0), (0.95, 0.8), (0.55, 1.2), (0.42, 5), (0.36, 13.0), (0.55, 13.2), (0.5, 13.9), (0, 14.1)], "rubber", 24)
    for x in (-2.2, -0.4):
        turned(T((x, 0, 15.4)), [(0.75, 0), (0.72, 1.3), (0.6, 1.45), (0, 1.45)], "gundark", 24)
    box(I4, (-3.75, -0.8, 10.0), (-3.3, 0.8, 13.0), MATS["enamelred"], 0.2)
    text(T((0, -1.93, 14.45)), "HARBOR POLICE", 0.85, MATS["brass"], depth=0.03)


def boltCutter():
    """Long-handled cutters lying in the picture plane, jaws to the right."""
    for s in (-1, 1):
        tube([Vector((2.2, 0, s * .55)), Vector((-1.5, 0, s * 1.5)), Vector((-9.6, 0, s * 2.3))], .36, MATS["tin"]), tube([Vector((-7.0, 0, s * 2.04)), Vector((-12.6, 0, s * 2.62))], .56, MATS["rubber"])
        extrude([(1.6, s * .15), (2.4, s * 1.25), (5.0, s * 1.05), (5.6, s * .55), (4.4, s * .12)], .55, "gun", bevel=.06), extrude([(5.0, s * .10), (5.2, s * 1.15), (7.0, s * 1.35), (9.0, s * .85), (9.9, s * .06)], .50, "steelw", bevel=.10), extrude([(6.0, s * .02), (6.2, s * .5), (8.8, s * .4), (9.9, s * .02)], .30, "edge", bevel=.04)
        for x, z, r in ((2.3, s * .72, .34), (5.3, s * .62, .34)):
            cylinder(T((x, .45, z)) @ RX(90), r, .9, MATS["nickel"], n=6)
    box(T((4.0, 0, 0)), (-1.9, -.36, -.42), (1.7, -.28, .42), MATS["gun"], .03), box(T((4.0, 0, 0)), (-1.9, .28, -.42), (1.7, .36, .42), MATS["gun"], .03)


def staffCard():
    def art(d):
        d.rectangle([0, 0, 640, 400], fill=(206, 208, 198)), d.rectangle([0, 0, 640, 84], fill=(28, 74, 52)), d.text((28, 42), "GREENWAY", font=F("type", 50), fill=(226, 230, 214), anchor="lm")
        d.rectangle([34, 116, 206, 336], fill=(118, 124, 120)), d.ellipse([84, 150, 156, 232], fill=(62, 58, 54)), d.pieslice([54, 236, 186, 420], 180, 360, fill=(42, 46, 50)), d.rectangle([34, 337, 206, 400], fill=(206, 208, 198))
        d.text((240, 150), "艾琳·沃斯", font=F("serif_sc", 50), fill=(30, 34, 32), anchor="lm"), d.text((240, 212), "医学联络员", font=F("serif_sc", 36), fill=(60, 66, 62), anchor="lm"), d.text((240, 286), "SUBLEVEL B4", font=F("type", 44), fill=(142, 30, 20), anchor="lm"), d.text((240, 344), "NO. 0417-C", font=F("type", 34), fill=(60, 66, 62), anchor="lm")
    def back(d):
        d.rectangle([0, 0, 640, 400], fill=(188, 190, 180)), d.rectangle([0, 46, 640, 136], fill=(20, 18, 18)), d.text((320, 250), "PROPERTY OF GREENWAY", font=F("type", 36), fill=(60, 66, 62), anchor="mm")
    front, rear = label("card", 640, 400, art, .3), label("cardback", 640, 400, back, .3)
    box(I4, (-8.1, -.12, -5.1), (8.1, .12, 5.1), MATS["wax"], .10), quad(T((0, -.13, 0)), 16.0, 10.0, front), quad(RZ(180) @ T((0, -.13, 0)), 16.0, 10.0, rear)
    box(T((0, 0, 5.6)), (-1.1, -.2, -.7), (1.1, .2, .7), MATS["nickel"], .08)
    tube([Vector((-.6, 0, 6.2)), Vector((-2.4, .2, 7.6)), Vector((-1.0, .3, 8.8)), Vector((1.4, .2, 8.4)), Vector((.6, 0, 6.2))], .20, MATS["clothC" if "clothC" in MATS else "rubber"])


# ---------------------------------------------------------------- Blackwater: medicine, tools, cards, tapes
def ring_(r_, w, mat, M=I4, squash=1.0):
    return tube([M @ Vector((r_ * math.cos(t), 0, r_ * squash * math.sin(t))) for t in (math.pi * 2 * i / 48 for i in range(49))], w, MATS[mat])


def colour(name, c, rough=.45, emit=0, coat=.3):
    plain(name, c, rough, emit=emit) if emit else plain(name, c, rough, coat=coat)
    return name


def decal(name, w, h, draw, R, z0, z1, M=I4, half=62):
    """Label bent round an upright bottle of radius R."""
    lab, n = label(name, w, h, draw, .4), 28
    o = mesh("band", [(R * math.sin(a), -R * math.cos(a), z) for a in (math.radians(-half + 2 * half * i / n) for i in range(n + 1)) for z in (z0, z1)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], M, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = ((lp.vertex_index // 2) / n, lp.vertex_index % 2)


def gauze_roll(M=I4, mat="gauze", R=3.0, h=6.0, tail=7.0):
    """Roll of bandage standing on end, its loose end lying in front."""
    prof = [(.7, 0), (R, 0), (R + .06, .15), (R + .06, h - .15), (R, h), (.7, h), (.7, 0)]
    turned(M, prof, mat, 56)
    pts = [Vector(((.75 + (R - .75) * t / 130) * math.cos(t * .27), (.75 + (R - .75) * t / 130) * math.sin(t * .27), h + .03)) for t in range(131)]
    tube([M @ p for p in pts], .045, MATS["gauzedark"])
    for k in range(9):
        ring = [M @ Vector(((R + .07) * math.cos(a), (R + .07) * math.sin(a), .4 + k * (h - .8) / 8)) for a in (i * math.pi / 24 for i in range(49))]
        tube(ring, .018, MATS["gauzedark"])
    n = 18
    v = []
    for i in range(n + 1):
        t = i / n
        x, y = (R * math.sin(t * 5) , -R * math.cos(t * 5)) if t < .18 else (R * math.sin(.9) + tail * (t - .18), -R * math.cos(.9) - 2.4 * math.sin((t - .18) * 2.2))
        v += [(x, y, .1 + .5 * math.sin(t * 9) * t), (x + .2 * t, y - .5 * t, h * (1 - .25 * t) + .2 * math.sin(t * 7))]
    mesh("tail", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], M, MATS[mat], True)


def cross(d, x, y, s, fill):
    d.rectangle([x - s, y - s // 3, x + s, y + s // 3], fill=fill), d.rectangle([x - s // 3, y - s, x + s // 3, y + s], fill=fill)


def bandage():
    gauze_roll()
    for x in (-1.2, .6):
        box(T((x, -3.1, 3.0)), (-.5, -.12, -.25), (.5, .05, .25), MATS["nickel"], .05)


def antiseptic(M=I4):
    turned(M, [(0, 0), (2.9, 0), (3.1, .3), (3.1, 8.2), (2.8, 9.2), (1.3, 10.4), (1.25, 11.2), (0, 11.2)], "amberglass", 48), turned(M, [(0, .3), (2.8, .3), (2.8, 6.8), (0, 6.8)], "amberfluid", 40), turned(M @ T((0, 0, 11.0)), [(0, 0), (1.65, 0), (1.65, 2.0), (1.5, 2.2), (0, 2.2)], "white", 32)
    for i in range(18):
        a = i * math.pi / 9
        box(M @ T((1.65 * math.cos(a), 1.65 * math.sin(a), 11.2)) @ RZ(i * 20), (-.05, -.09, 0), (.08, .09, 1.7), MATS["white"])
    def art(d):
        d.rectangle([0, 0, 640, 400], fill=(228, 222, 204)), d.rectangle([0, 0, 640, 74], fill=(150, 34, 24)), cross(d, 92, 200, 52, (150, 34, 24)), d.text((400, 190), "消毒药水", font=F("serif_sc", 92), fill=(44, 34, 28), anchor="mm"), d.text((400, 286), "FOR WOUNDS ONLY", font=F("type", 38), fill=(44, 34, 28), anchor="mm"), d.text((320, 352), "CITY HEALTH STORES", font=F("type", 28), fill=(110, 80, 60), anchor="mm")
    decal("antiseptic", 640, 400, art, 3.14, 1.4, 6.9, M)


def tablets(M=I4):
    """Foil strip of ten, three already pressed out, in front of its carton."""
    def art(d):
        d.rectangle([0, 0, 640, 360], fill=(222, 226, 214)), d.rectangle([0, 0, 640, 70], fill=(38, 84, 150)), d.text((330, 170), "解毒片", font=F("serif_sc", 108), fill=(30, 40, 60), anchor="mm"), d.text((320, 268), "10 TABLETS", font=F("type", 44), fill=(38, 84, 150), anchor="mm")
    lab = label("tabletbox", 640, 360, art)
    C = M @ T((0, 2.4, 0)) @ RZ(6)
    box(C, (-5.2, -1.1, 0), (5.2, 1.1, 5.9), MATS["paperw"], .08), quad(C @ T((0, -1.12, 2.95)), 10.3, 5.8, lab)
    S = M @ T((-.4, -1.2, .4)) @ RZ(-9) @ RX(-24)
    box(S, (-4.6, -.05, 0), (4.6, .05, 3.9), MATS["foil"], .03)
    for i in range(10):
        P = S @ T((-3.6 + (i % 5) * 1.8, -.05, 1.05 + 1.8 * (i // 5))) @ RX(90)
        if i in (2, 3, 8):
            cylinder(P, .56, .03, MATS["black"], n=20)
        else:
            turned(P, [(.68, 0), (.62, .28), (.4, .42), (0, .46)], "bluepill", 24)


def kit_box(name, col, cn, extra):
    """Open tin with its contents standing in it: what two or three things become when combined."""
    M = I4
    c = colour("kit" + name, tuple((v / 255) ** 2.2 for v in col), .4)
    for lo, hi in (((-6, -3.6, 0), (6, 3.6, .3)), ((-6, -3.6, 0), (6, -3.3, 4.2)), ((-6, 3.3, 0), (6, 3.6, 4.2)), ((-6, -3.6, 0), (-5.7, 3.6, 4.2)), ((5.7, -3.6, 0), (6, 3.6, 4.2))):
        box(M, lo, hi, MATS[c], .08)
    L_ = T((0, 3.6, 4.2)) @ RX(14)
    box(L_, (-6, 0, 0), (6, .3, 7.0), MATS[c], .08)
    def art(d):
        d.rectangle([0, 0, 640, 230], fill=(232, 228, 212)), cross(d, 90, 115, 60, (168, 30, 22)), d.text((390, 88), cn, font=F("serif_sc", 84), fill=(40, 36, 32), anchor="mm"), d.text((390, 176), "FIELD DRESSING", font=F("type", 36), fill=(90, 70, 56), anchor="mm")
    quad(M @ T((0, -3.62, 2.1)), 10.6, 3.7, label("kitlab" + name, 640, 230, art))
    def art2(d):
        d.rectangle([0, 0, 640, 360], fill=col), cross(d, 320, 180, 120, (232, 228, 212))
    quad(L_ @ T((0, -.02, 3.5)), 11, 6.2, label("kitlid" + name, 640, 360, art2))
    extra()


def pressure():
    gauze_roll(T((-2.6, .6, 0)), R=2.7, h=5.6, tail=4), gauze_roll(T((3.2, 1.2, 0)) @ RZ(20), R=2.5, h=5.0, tail=2.5)
    P = T((.4, -3.6, .1)) @ RZ(8)
    box(P, (-3.6, -1.8, 0), (3.6, 1.8, 1.1), MATS["gauze"], .45), box(P, (-4.8, -.7, .35), (4.8, .7, .75), MATS["straptan"], .1), box(P, (-.8, -.9, .7), (.8, .9, 1.35), MATS["nickel"], .1)


def woundkit():
    kit_box("GR", (128, 30, 24), "清创包", lambda: (gauze_roll(T((-3.2, .4, .3)), R=2.1, h=5.6, tail=.5), antiseptic(T((2.6, .3, .3)) @ Matrix.Scale(.62, 4)), tube([Vector((.0, -1.6, .4)), Vector((.3, -1.4, 6.4))], .14, MATS["nickel"]), tube([Vector((.5, -1.6, .4)), Vector((.45, -1.4, 6.4))], .14, MATS["nickel"])))


def antidote_wrap():
    gauze_roll(T((-1.6, .9, 0)), R=2.8, h=6.0, tail=5), tablets(T((2.2, -2.6, 0)) @ Matrix.Scale(.62, 4))


def fullkit():
    kit_box("GRB", (34, 92, 66), "全效包", lambda: (gauze_roll(T((-3.6, .5, .3)), R=1.9, h=5.4, tail=.4), antiseptic(T((.4, .4, .3)) @ Matrix.Scale(.56, 4)), tablets(T((3.6, .8, .6)) @ Matrix.Scale(.42, 4)), tube([Vector((2.0, -1.8, .4)), Vector((2.4, -1.5, 6.0))], .3, MATS["vial"])))


def injector():
    """Spring-loaded first aid pen, cap at the right."""
    A_ = T((-8, 0, 0)) @ RY(90)
    turned(A_, [(0, 0), (1.15, 0), (1.25, .2), (1.25, 1.0), (1.05, 1.1), (1.05, 1.5), (1.5, 1.6), (1.6, 1.9), (1.6, 11.2), (1.45, 11.5), (0, 11.5)], "penwhite", 48), turned(A_, [(1.62, 2.6), (1.68, 2.7), (1.68, 3.3), (1.62, 3.4)], "enamelred", 48), turned(A_ @ T((0, 0, 11.4)), [(1.3, 0), (1.45, .2), (1.35, 3.6), (1.0, 4.4), (0, 4.6)], "enamelred", 40), turned(A_, [(0, -.5), (.7, -.5), (.8, -.3), (.8, 0), (0, 0)], "enamelred", 32)
    box(T((2.0, -1.58, 0)), (-1.4, -.06, -.45), (1.4, .1, .45), MATS["amberfluid"], .1)
    def art(d):
        d.rectangle([0, 0, 640, 260], fill=(232, 230, 220)), cross(d, 80, 130, 56, (168, 30, 22)), d.text((380, 98), "急救针", font=F("serif_sc", 104), fill=(40, 36, 34), anchor="mm"), d.text((380, 200), "PRESS TO THIGH  10 s", font=F("type", 34), fill=(120, 40, 30), anchor="mm")
    lab, n = label("pen", 640, 260, art, .3), 20
    o = mesh("band", [(x, -1.64 * math.cos(a), 1.64 * math.sin(a)) for a in (math.radians(-58 + 116 * i / n) for i in range(n + 1)) for x in (-4.3, .4)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], I4, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = (lp.vertex_index % 2, (lp.vertex_index // 2) / n)
    box(T((-1.0, 0, 1.6)), (-2.6, -.3, 0), (2.4, .3, .22), MATS["nickel"], .06)


def cassette(M=I4, cn="空白", en="C-60", col=(214, 204, 176), ink=(40, 34, 30), shell="gundark"):
    box(M, (-5.0, -.45, -3.2), (5.0, .45, 3.2), MATS[shell], .18), box(M, (-3.6, -.62, -3.2), (3.6, .62, -1.9), MATS[shell], .12)
    def art(d):
        d.rectangle([0, 0, 640, 360], fill=col), d.rectangle([0, 0, 640, 40], fill=(168, 44, 30)), d.rectangle([0, 48, 640, 60], fill=(206, 140, 40)), d.text((320, 116), cn, font=F("serif_sc", 74), fill=ink, anchor="mm"), d.text((320, 322), en, font=F("type", 40), fill=ink, anchor="mm")
        for y in (176,):
            d.line([60, y, 580, y], fill=(120, 110, 96), width=2)
    quad(M @ T((0, -.47, .75)), 8.8, 4.2, label("cas" + en.replace(" ", "")[:8], 640, 360, art))
    box(M, (-2.4, -.52, -.45), (2.4, -.46, .75), MATS["black"], .06)
    for x in (-1.6, 1.6):
        turned(M @ T((x, -.50, .15)) @ RX(90), [(.42, 0), (.62, 0), (.62, .06), (.42, .06)], "white", 24)
        for i in range(6):
            box(M @ T((x, -.52, .15)) @ RY(i * 60), (-.05, -.05, .26), (.05, .02, .44), MATS["white"])
    for x in (-4.6, 4.6):
        for z in (-2.8, 2.8):
            cylinder(M @ T((x, -.45, z)) @ RX(90), .2, .05, MATS["nickel"], n=12)


def video(cn, en, col=(222, 214, 190), pencil=None):
    M = I4
    box(M, (-9.4, -1.25, -5.1), (9.4, 1.25, 5.1), MATS["gundark"], .2)
    for x in (-4.4, 4.4):
        cylinder(M @ T((x, -1.22, .3)) @ RX(90), 2.3, .06, MATS["black"], n=40), turned(M @ T((x, -1.26, .3)) @ RX(90), [(.8, 0), (1.25, 0), (1.25, .1), (.8, .1)], "white", 28), cylinder(M @ T((x, -1.24, .3)) @ RX(90), 1.9 if x < 0 else 1.5, .04, MATS["inkribbon"], n=36)
    def art(d):
        d.rectangle([0, 0, 720, 300], fill=col), d.rectangle([0, 0, 720, 36], fill=(30, 74, 120)), d.text((360, 128), cn, font=F("serif_sc", 82 if len(cn) < 8 else 62), fill=(34, 30, 28), anchor="mm"), d.text((360, 232), en, font=F("type", 48), fill=(34, 30, 28), anchor="mm")
        if pencil:
            d.text((650, 276), pencil, font=F("type", 30), fill=(120, 116, 110), anchor="mm")
    quad(M @ T((0, -1.36, .3)), 8.2, 4.0, label("vid" + "".join(c for c in en if c.isalnum()), 720, 300, art)), box(M, (-9.4, -1.32, 3.9), (9.4, -1.2, 5.1), MATS["gun"], .06)


def card(cn, en, band, no, person=True, stain=False):
    """Access card: colour band, portrait, chip; `stain` eats into the print."""
    def art(d):
        d.rectangle([0, 0, 640, 400], fill=(214, 216, 208)), d.rectangle([0, 0, 640, 92], fill=band), d.text((26, 46), cn, font=F("serif_sc", 58), fill=(240, 238, 226), anchor="lm"), d.text((614, 48), en, font=F("type", 32), fill=(240, 238, 226), anchor="rm")
        if person:
            d.rectangle([34, 122, 204, 340], fill=(126, 132, 130)), d.ellipse([84, 156, 154, 238], fill=(58, 54, 52)), d.pieslice([54, 242, 184, 430], 180, 360, fill=(40, 44, 50)), d.rectangle([34, 341, 204, 400], fill=(214, 216, 208))
        d.rectangle([250, 130, 330, 192], fill=(196, 160, 74)), d.line([290, 130, 290, 192], fill=(120, 90, 30), width=3), d.line([250, 161, 330, 161], fill=(120, 90, 30), width=3), d.text((250, 236), no, font=F("type", 42), fill=(40, 42, 44), anchor="lm")
        q = random.Random(no)
        x = 250
        while x < 600:
            w = q.randrange(2, 9)
            d.rectangle([x, 280, x + w, 350], fill=(30, 30, 32))
            x += w + q.randrange(3, 9)
        if stain:
            for _ in range(60):
                x, y, s = q.gauss(170, 110), q.gauss(230, 80), q.uniform(10, 46)
                d.ellipse([x - s, y - s * .8, x + s, y + s * .8], fill=q.choice(((168, 150, 96), (196, 182, 136), (150, 128, 84))))
    def back(d):
        d.rectangle([0, 0, 640, 400], fill=(196, 198, 190)), d.rectangle([0, 46, 640, 136], fill=(20, 18, 18)), d.rectangle([0, 340, 640, 400], fill=band)
    front, rear = label("card" + no.replace(" ", ""), 640, 400, art, .25), label("cardb" + no.replace(" ", ""), 640, 400, back, .25)
    box(I4, (-8.1, -.12, -5.1), (8.1, .12, 5.1), MATS["wax"], .10), quad(T((0, -.13, 0)), 16.0, 10.0, front), quad(RZ(180) @ T((0, -.13, 0)), 16.0, 10.0, rear)


def word_card():
    """Folded word list: three columns too small to read, one line underlined."""
    def art(d):
        d.rectangle([0, 0, 480, 640], fill=(222, 212, 180)), d.text((240, 44), "译 码 卡", font=F("serif_sc", 46), fill=(60, 24, 18), anchor="mm"), d.line([30, 78, 450, 78], fill=(60, 24, 18), width=4)
        q = random.Random(2)
        for i in range(15):
            for x, k in ((36, i + 1), (252, i + 16)):
                d.text((x, 108 + i * 34), f"{k:02}  " + "".join(q.choice("ABCDEFGHIKLMNORST") for _ in range(q.randrange(4, 8))) if k != 30 else "30  HEARTH", font=F("type", 25), fill=(50, 40, 34), anchor="lm")
        d.line([248, 600, 440, 600], fill=(170, 30, 20), width=4)
    lab = label("wordcard", 480, 640, art, .8)
    n = 12
    f = lambda x: -.9 * math.sin((x + 6) / 12 * math.pi) * .6 + .25 * math.sin(x * 1.3)
    for s in (0, .1):
        o = mesh("sheet", [(x, f(x) + s, z) for x in (-6 + 12 * i / n for i in range(n + 1)) for z in (-8, 8)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], I4, MATS[lab if not s else "wax"], True)
        uv = o.data.uv_layers.new(name="UVMap")
        for lp in o.data.loops:
            uv.data[lp.index].uv = ((lp.vertex_index // 2) / n, lp.vertex_index % 2)
    box(T((0, -.6, 7.6)), (-1.0, -.3, -.9), (1.0, .8, 1.2), MATS["nickel"], .15)


def smg():
    extrude([(-11, -1.6), (14, -1.6), (14, 1.9), (13, 2.5), (-10, 2.5), (-11, 1.8)], 3.4, "gun", bevel=.35), extrude([(-5.6, -1.6), (-1.6, -1.6), (-2.8, -9.8), (-7.0, -9.4)], 2.8, "gundark", bevel=.5)
    extrude([(4.0, -1.4), (7.0, -1.4), (6.7, -8.0), (6.0, -15.6), (3.2, -15.2), (4.0, -8.0)], 2.0, "gun", bevel=.2)
    for i in range(5):
        box(T((5.0 - .1 * i, 0, -5 - i * 2)), (-1.4, -1.06, -.12), (1.5, 1.06, .12), MATS["gundark"])
    turned(T((14, 0, .6)) @ RY(90), [(0, 0), (1.5, 0), (1.5, 4.4), (1.2, 4.6), (.75, 4.6), (.75, 9.6), (.95, 9.7), (.95, 11.2), (.45, 11.2), (.45, 9), (0, 9)], "gundark", 32)
    for i in range(5):
        for a in (0, 60, 120, 180, 240, 300):
            cylinder(T((15 + i * .75, 0, .6)) @ RX(a) @ T((0, 0, 1.45)), .2, .12, MATS["black"], n=10)
    for z in (1.6, -.8):
        tube([Vector((-11, 0, z)), Vector((-22, 0, z - .8))], .32, MATS["steelw"])
    box(T((-22.4, 0, -.8)), (-.6, -1.3, -4.6), (.4, 1.3, 2.6), MATS["rubber"], .3), box(I4, (-8, -.5, 2.4), (-6.6, .5, 3.7), MATS["gundark"], .1), box(I4, (11.4, -.3, 2.4), (12.2, .3, 4.0), MATS["gundark"], .08), box(I4, (-1, -1.75, .1), (5, -1.6, 1.4), MATS["black"], .1), cylinder(T((1.5, -1.6, 1.8)) @ RX(90), .45, 1.2, MATS["steelw"], n=20)
    tube([Vector(p) for p in ((-1.6, 0, -1.6), (-1.0, 0, -4.4), (1.8, 0, -4.8), (3.6, 0, -1.7))], .28, MATS["gun"]), extrude([(.2, -1.6), (1.0, -1.6), (.7, -3.8), (.2, -3.9)], .5, "steelw", bevel=.08)


def harpoon(M=I4, L=30.0):
    turned(M @ RY(90), [(0, 0), (.42, 0), (.42, L), (.6, L + .1), (.6, L + 1.2), (.35, L + 3.0), (0, L + 4.6)], "steelclean", 24)
    for a in (0, 180):
        extrude([(L + 1.0, .5), (L - 3.4, 2.0), (L - 3.0, 1.4), (L + .2, .3)], .3, "steelw", M @ RX(a), .05)
    for i in range(6):
        turned(M @ T((1.2 + i * .5, 0, 0)) @ RY(90), [(.44, 0), (.5, .1), (.44, .2)], "gundark", 20)


def spear():
    tube([Vector((-24, 0, .6)), Vector((22, 0, .6))], 1.1, MATS["enamelyel"]), harpoon(T((-8, 0, 2.3)), 34), extrude([(-22, -.6), (-14, -.6), (-12.5, -2.2), (-15.4, -10), (-19.6, -9.4), (-18.2, -2.6), (-22, -2.4)], 2.8, "gundark", bevel=.6)
    tube([Vector(p) for p in ((-13.4, 0, -1.6), (-12.8, 0, -5), (-9.2, 0, -5.2), (-8.4, 0, -.4))], .3, MATS["gun"]), extrude([(-11.8, -.6), (-11.0, -.6), (-11.4, -3.8), (-12.0, -3.8)], .5, "steelw", bevel=.06)
    box(T((21, 0, .6)), (-1.6, -1.7, -1.7), (1.2, 1.7, 2.8), MATS["gundark"], .4)
    for s in (-1, 1):
        tube([Vector((21, s * 1.4, 1.6)), Vector((8, s * 1.9, 2.3)), Vector((-6.8, s * .4, 2.6))], .38, MATS["rubber"])
    extrude([(-34, -2.6), (-32.8, 2.4), (-24, 1.7), (-24, -.6), (-31.2, -3.0)], 2.4, "gundark", bevel=.5), turned(T((4, 0, -2.4)) @ RX(90) @ T((0, 0, -1.6)), [(0, 0), (2.2, 0), (2.2, .4), (1.1, .5), (1.1, 2.7), (2.2, 2.8), (2.2, 3.2), (0, 3.2)], "gun", 32), turned(T((4, 0, -2.4)) @ RX(90) @ T((0, 0, -1.0)), [(1.1, 0), (1.8, 0), (1.8, 2), (1.1, 2)], "white", 32)


def spears():
    for i, (x, z, a) in enumerate(((0, 0, 8), (.6, 1.5, 3), (-1.0, 3.0, 12), (.3, 4.4, 6))):
        harpoon(T((x - 14, i * .7, z - 2)) @ RY(-a), 26)
    for x in (-8, 2):
        box(T((x, .9, .7)) @ RY(-7), (-.7, -1.7, -3.1), (.7, 2.2, 3.4), MATS["straptan"], .5)


def flash():
    turned(I4, [(0, 0), (2.3, 0), (2.5, .2), (2.5, .9), (2.2, 1.0), (2.2, 9.6), (2.5, 9.7), (2.5, 10.4), (2.3, 10.6), (1.2, 10.7), (1.2, 11.6), (0, 11.6)], "gun", 48)
    for z in (2.2, 4.0, 5.8, 7.6):
        for a in range(6):
            cylinder(RZ(a * 60 + (z > 4) * 30) @ T((0, -2.18, z + .4)) @ RX(90), .48, .06, MATS["black"], n=18)
    turned(I4, [(2.22, 8.9), (2.26, 8.9), (2.26, 9.4), (2.22, 9.4)], "bluepill", 48), box(T((0, 0, 11.4)), (-1.0, -.9, 0), (1.4, .9, 1.4), MATS["steelw"], .2), tube([Vector((1.0, 0, 12.6)), Vector((2.6, 0, 12.2)), Vector((3.2, 0, 10.6)), Vector((3.2, 0, 4.4))], .3, MATS["steelw"]), ring_(1.3, .14, "nickel", T((-2.3, 0, 12.0))), tube([Vector((-1.1, 0, 12.0)), Vector((.8, 0, 12.0))], .13, MATS["nickel"])


def pouch():
    box(I4, (-7, -2.6, 0), (7, 2.6, 8.4), MATS["canvas"], 1.3), box(I4, (-7.1, -3.0, 4.2), (7.1, 2.7, 9.0), MATS["canvas"], 1.1), box(I4, (-5, -3.6, .9), (5, -2.4, 4.9), MATS["canvasd"], .7)
    for z in (5.0,):
        tube([Vector((-5.6 + i * 1.12, -3.08, z + .1 * math.sin(i))) for i in range(11)], .13, MATS["nickel"])
    for s in (-1, 1):
        box(T((s * 7, 0, 5.4)), (-.2, -.5, -1.6), (.5, .7, 1.6), MATS["nickel"], .2), tube([Vector((s * 7, .4, 5.4)), Vector((s * 10, 2.4, 6.0)), Vector((s * 9.4, 6.2, 6.6)), Vector((s * 3, 8.4, 6.9)), Vector((0, 8.6, 6.9))], .55, MATS["canvasd"])
    box(I4, (-1.3, -3.7, 5.0), (1.3, -3.0, 7.0), MATS["gundark"], .25)


def crowbar():
    pts = [(-17, 0, 1.4), (-15.2, 0, .3), (-12, 0, 0), (0, 0, 0), (10, 0, 0), (13.6, 0, .3), (16.0, 0, 1.9), (16.8, 0, 4.4), (15.6, 0, 6.8), (13.2, 0, 7.8)]
    tube([Vector(p) for p in pts], .85, MATS["crowred"])
    extrude([(-20.2, 3.4), (-17.0, .5), (-16.0, 1.6), (-20.0, 3.7)], 2.0, "steelw", bevel=.12)
    for s in (-1, 1):
        extrude([(13.6, 7.0), (13.4, 8.7), (9.8, 8.6), (9.4, 8.2)], .65, "steelw", T((0, s * .62, 0)), .1)
    for i in range(12):
        turned(T((-7 + i * .85, 0, 0)) @ RY(90 + (4 if i % 2 else -4)), [(.86, 0), (1.0, .1), (1.0, .7), (.86, .8)], "wax", 20)


def wire_cutter():
    for s in (-1, 1):
        tube([Vector((3, 0, s * .4)), Vector((-1, 0, s * 1.4)), Vector((-6, 0, s * 2.6)), Vector((-13, 0, s * 2.2))], .95, MATS["enamelyel"]), extrude([(2.0, s * .1), (2.6, s * 1.7), (6.2, s * 1.4), (9.6, s * .25), (9.0, s * .05)], .8, "gun", bevel=.1), extrude([(4.2, s * .06), (4.8, s * .55), (9.0, s * .16), (9.5, s * .04)], .5, "edge", bevel=.03)
        for i in range(5):
            turned(T((-6 - i * 1.2, 0, s * (2.6 - .07 * i))) @ RY(90), [(.96, 0), (1.12, .15), (1.12, .5), (.96, .65)], "gundark", 20)
    cylinder(T((3.0, .7, 0)) @ RX(90), 1.1, 1.4, MATS["nickel"], .1, 28), cylinder(T((3.0, -.7, 0)) @ RX(90), .5, .15, MATS["gundark"], n=6)


def chip(letter, col):
    """Moulded key block with gold contacts and a big letter."""
    m = colour("chip" + letter, col, .4)
    box(I4, (-3.6, -1.1, -2.6), (3.6, 1.1, 5.0), MATS[m], .45), box(I4, (-2.8, -.35, -6.0), (2.8, .35, -2.4), MATS["chipgreen"], .08)
    for i in range(7):
        box(I4, (-2.45 + i * .72, -.40, -5.8), (-2.05 + i * .72, .40, -3.0), MATS["brass"], .03)
    box(I4, (-2.6, -1.2, -1.6), (2.6, -1.0, 2.6), MATS["gundark"], .15), text(T((0, -1.24, .55)), letter, 3.4, MATS["white"], depth=.06), box(I4, (-2.4, -1.2, 3.3), (-1.4, -1.05, 3.9), MATS["ledred"], .05), text(T((.9, -1.14, 3.6)), "BRIDGE", .7, MATS["white"], depth=.03)
    ring_(1.0, .16, "nickel", T((0, 0, 5.7)))


def bottle(name, cn, en, glass, fluid, cap, lab, level=.7, h=8.0):
    turned(I4, [(0, 0), (2.3, 0), (2.5, .25), (2.5, h - 1.6), (2.2, h - .8), (1.2, h), (1.2, h + .9), (0, h + .9)], glass, 48), turned(I4, [(0, .3), (2.25, .3), (2.25, .3 + (h - 2) * level), (0, .3 + (h - 2) * level)], fluid, 40), turned(T((0, 0, h + .5)), [(0, 0), (1.55, 0), (1.55, 1.3), (1.4, 1.5), (0, 1.5)], cap, 32)
    def art(d):
        d.rectangle([0, 0, 640, 380], fill=(230, 226, 210)), d.rectangle([0, 0, 640, 70], fill=lab), d.text((320, 180), cn, font=F("serif_sc", 112 if len(cn) < 4 else 88), fill=(36, 32, 30), anchor="mm"), d.text((320, 306), en, font=F("type", 42), fill=lab, anchor="mm")
    decal("btl" + name, 640, 380, art, 2.54, 1.2, 5.3)


def vial(name, cn, en, fluid, cap, lab, fill=.62):
    """Slim stoppered tube standing in a small steel clip."""
    turned(I4, [(0, 0), (.9, .15), (1.35, .8), (1.35, 11.0), (1.5, 11.2), (1.5, 11.7), (1.2, 11.7)], "vial", 40), turned(I4, [(0, .3), (.8, .4), (1.2, .95), (1.2, .5 + 10 * fill), (0, .5 + 10 * fill)], fluid, 36), turned(T((0, 0, 11.0)), [(0, 0), (1.25, 0), (1.3, .7), (1.75, .75), (1.75, 2.3), (1.5, 2.6), (0, 2.6)], cap, 32)
    def art(d):
        d.rectangle([0, 0, 420, 520], fill=(232, 228, 214)), d.rectangle([0, 0, 420, 80], fill=lab), d.text((210, 210), cn, font=F("serif_sc", 120 if len(cn) < 3 else 92 if len(cn) < 4 else 72), fill=(36, 32, 30), anchor="mm"), d.text((210, 340), en, font=F("type", 52), fill=(60, 50, 44), anchor="mm")
        for i in range(12):
            d.rectangle([60 + i * 26, 410, 66 + i * 26 + (i * 7) % 11, 480], fill=(40, 36, 34))
    decal("vial" + name, 420, 520, art, 1.38, 4.4, 9.4, half=80)
    turned(I4, [(1.40, 2.4), (1.62, 2.4), (1.62, 3.2), (1.40, 3.2)], "nickel", 36), turned(T((0, 0, -.5)), [(0, 0), (2.3, 0), (2.4, .2), (2.4, .7), (1.2, 1.0), (0, 1.0)], "steelclean", 40)
    for a in (40, 160, 280):
        tube([RZ(a) @ Vector((1.6, 0, 2.8)), RZ(a) @ Vector((2.1, 0, 1.6)), RZ(a) @ Vector((2.0, 0, .2))], .13, MATS["nickel"])


def ampoule():
    """Sedative: one brown snap ampoule in its foam bed."""
    box(T((0, 0, -1.1)), (-6.6, -2.6, -1.4), (6.6, 2.6, 0), MATS["foamgrey"], .3)
    M = T((-5.0, 0, 0)) @ RY(90)
    turned(M, [(0, 0), (1.1, .1), (1.3, .4), (1.3, 6.4), (.95, 7.1), (.55, 7.4), (.6, 7.9), (.8, 8.6), (.5, 9.8), (.2, 10.4), (0, 10.5)], "amberglass", 40), turned(M, [(0, .3), (1.05, .4), (1.05, 5.4), (0, 5.4)], "amberfluid", 32), turned(M, [(.58, 7.35), (.63, 7.45), (.58, 7.55)], "white", 30)
    def art(d):
        d.rectangle([0, 0, 640, 300], fill=(226, 224, 210)), d.text((320, 110), "镇静剂", font=F("serif_sc", 120), fill=(60, 30, 80), anchor="mm"), d.text((320, 232), "WARD 3  -  N. HASKELL", font=F("type", 42), fill=(60, 30, 80), anchor="mm")
    lab, n = label("amp", 640, 300, art, .3), 20
    o = mesh("band", [(x, -1.33 * math.cos(a), 1.33 * math.sin(a)) for a in (math.radians(-20 + 100 * i / n) for i in range(n + 1)) for x in (-4.3, 1.0)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], I4, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = (lp.vertex_index % 2, (lp.vertex_index // 2) / n)


def wedding_ring():
    turned(RX(78), [(.92, -.28), (1.10, -.28), (1.16, -.14), (1.18, 0), (1.16, .14), (1.10, .28), (.92, .28), (.90, 0), (.92, -.28)], "ringgold", 96)
    for i in range(9):
        a = math.radians(60 + i * 7.5)
        box(RX(78) @ RZ(math.degrees(a)) @ T((.905, 0, 0)), (-.012, -.02, -.10 + .04 * (i % 2)), (.01, .02, .10), MATS["keybrass"])


def canister():
    """K stock in its cold flask: steel jacket, frosted window, carrying loop, two latches."""
    turned(I4, [(0, 0), (4.0, 0), (4.3, .3), (4.3, 1.3), (3.9, 1.5), (3.9, 13.0), (4.3, 13.2), (4.3, 14.4), (4.0, 14.8), (1.4, 15.0), (0, 15.0)], "steelclean", 56), turned(I4, [(3.92, 11.4), (3.98, 11.4), (3.98, 12.3), (3.92, 12.3)], "kviolet", 56)
    box(T((0, -3.72, 7.2)), (-1.2, -.35, -3.2), (1.2, .1, 3.2), MATS["gundark"], .4), box(T((0, -3.95, 7.2)), (-.7, -.2, -2.7), (.7, .05, 2.7), MATS["kviolet"], .3)
    for s in (-1, 1):
        box(T((s * 4.1, 0, 13.0)), (-.35, -.8, -1.3), (.35, .8, 1.5), MATS["nickel"], .15)
        tube([Vector((s * 3.0, 0, 14.6)), Vector((s * 3.0, 0, 17.2)), Vector((s * 1.8, 0, 18.2)), Vector((0, 0, 18.4))], .45, MATS["rubber"])
    def art(d):
        d.rectangle([0, 0, 300, 420], fill=(228, 226, 214)), d.text((150, 150), "K", font=F("serif", 210), fill=(90, 20, 90), anchor="mm"), d.text((150, 310), "09 / 20", font=F("type", 52), fill=(40, 36, 40), anchor="mm"), d.rectangle([0, 366, 300, 420], fill=(170, 34, 24))
    decal("kstock", 300, 420, art, 3.94, 3.6, 9.4, RZ(48), 26)


def film_roll():
    turned(I4, [(0, 0), (2.2, 0), (2.35, .15), (2.35, .5), (2.15, .6), (2.15, 7.0), (2.35, 7.1), (2.35, 7.5), (2.2, 7.6), (1.0, 7.6), (1.0, 8.6), (.6, 8.6), (.6, 7.8), (0, 7.8)], "gundark", 48)
    def art(d):
        d.rectangle([0, 0, 640, 300], fill=(204, 150, 34)), d.rectangle([0, 200, 640, 300], fill=(30, 28, 28)), d.text((320, 98), "TRI  400", font=F("serif", 100), fill=(30, 28, 28), anchor="mm"), d.text((320, 250), "谁都行，带出去", font=F("serif_sc", 52), fill=(226, 214, 186), anchor="mm")
    decal("film", 640, 300, art, 2.18, .9, 6.7, half=80)
    n = 16
    v = []
    for i in range(n + 1):
        t = i / n
        v += [(2.1 + 9 * t, -.6 - 2.6 * math.sin(t * 2.4), .9 + .3 * t), (2.1 + 9 * t, -.6 - 2.6 * math.sin(t * 2.4), 6.7 + .3 * t)]
    mesh("strip", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], I4, MATS["inkribbon"], True)
    for i in range(14):
        t = (i + .6) / 15
        for z in (1.15, 6.05):
            box(T((2.1 + 9 * t, -.6 - 2.6 * math.sin(t * 2.4), z + .3 * t)) @ RZ(-math.degrees(math.atan2(2.6 * 2.4 * math.cos(t * 2.4), 9))), (-.13, -.04, 0), (.13, .04, .4), MATS["gauze"])


def recorder():
    """Portable cassette recorder with a tape in the well."""
    box(I4, (-7, -2.2, 0), (7, 2.2, 21), MATS["gundark"], .7), box(I4, (-6.2, -2.5, 8.6), (6.2, -2.0, 18.4), MATS["gun"], .3), cassette(T((0, -2.55, 13.2)))
    for i in range(6):
        box(I4, (-5.9 + i * 2.0, -2.6, 5.9), (-4.1 + i * 2.0, -1.8, 7.7), MATS["enamelred" if i == 0 else "steelclean"], .18)
    for i in range(9):
        for j in range(4):
            cylinder(T((-5 + i * .75, -2.2, 1.4 + j * .95)) @ RX(90), .24, .05, MATS["black"], n=10)
    turned(T((4.2, -2.2, 3.0)) @ RX(90), [(0, .5), (1.0, .5), (1.1, .3), (1.1, 0)], "steelclean", 30), tube([Vector((-6.6, 0, 20.4)), Vector((-6.6, 0, 24)), Vector((6.6, 0, 24)), Vector((6.6, 0, 20.4))], .5, MATS["steelw"]), text(T((-2.6, -2.25, 19.6)), "VOICE MASTER", .9, MATS["white"], depth=.03)


def paint_new():
    for n, c, r_ in (("gauze", (.62, .58, .48), .95), ("gauzedark", (.34, .31, .25), .95), ("paperw", (.60, .60, .54), .7), ("straptan", (.30, .21, .12), .9), ("canvas", (.10, .11, .065), .95), ("canvasd", (.055, .06, .036), .95), ("foamgrey", (.10, .10, .11), .95)):
        plain(n, c, r_)
    for n, c in (("bluepill", (.05, .16, .52)), ("penwhite", (.62, .62, .58)), ("crowred", (.36, .035, .02)), ("chipgreen", (.02, .13, .05)), ("enamelyel", (.42, .24, .025))):
        plain(n, c, .4, coat=.35)
    plain("foil", (.55, .55, .56), .22, 1.0), plain("ringgold", (.66, .42, .14), .14, 1.0), plain("ledred", (1, .06, .03), .4, emit=5), plain("kviolet", (.55, .05, .70), .3, emit=1.6), plain("amberfluid", (.42, .10, .012), .2, emit=.10), plain("palegold", (.72, .56, .16), .2, emit=.15), plain("clearblue", (.32, .55, .66), .2, emit=.12), plain("nine", (.62, .22, .38), .2, emit=.14), plain("greenvac", (.12, .62, .34), .2, emit=.18), plain("brownfluid", (.10, .035, .010), .2)
    m, n = new_mat("amberglass")
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": (.78, .34, .07, 1), "Roughness": .05, "Transmission Weight": .92, "IOR": 1.18}))


NEW = {"herbG": (14, 26, bandage), "herbR": (12, 14, antiseptic), "herbB": (14, 24, tablets), "herbGG": (14, 30, pressure), "herbGR": (22, 28, woundkit), "herbGB": (14, 26, antidote_wrap), "herbGRB": (22, 28, fullkit),
       "spray": (12, 14, injector), "ribbon": (16, 12, cassette), "recorder": (20, 14, recorder), "flash": (16, 14, flash), "pouch": (18, 22, pouch), "smg": (12, 8, smg), "spear": (12, 10, spear), "spears": (14, 12, spears), "crowbar": (10, 10, crowbar), "wireCutter": (12, 12, wire_cutter), "valve": (18, 10, lambda: valveWheel()),
       "landlord": (14, 12, lambda: keyring("keybrass", "住户", "301 / STORE", (176, 164, 130), (50, 34, 24))), "hotelKey": (14, 12, lambda: keyring("keybrass", "旅馆", "203 / OFFICE", (112, 34, 28), (236, 214, 164))), "guardKey": (14, 12, lambda: keyring("nickel", "保安", "W. BRIGGS", (38, 40, 38), (226, 206, 150))), "pressKey": (14, 12, lambda: keyring("nickel", "采访部", "NEWSROOM", (34, 54, 92), (228, 214, 170))),
       "towerKey": (14, 12, lambda: keyring("gun", "塔楼", "CLOCK / ROOF", (196, 176, 128), (50, 34, 24))), "gardenKey": (14, 12, lambda: keyring("keybrass", "花园", "GREENHOUSE", (62, 104, 60), (236, 230, 200))), "aquaKey": (14, 12, lambda: keyring("steelclean", "馆务", "AQUARIUM", (20, 84, 96), (236, 226, 186))),
       "staffCard": (14, 8, lambda: card("员工卡", "MIDTOWN MALL", (44, 82, 58), "M 0042")), "medCard": (14, 8, lambda: card("医院门禁", "CITY HOSPITAL", (30, 78, 140), "H 0917", stain=True)), "blue": (14, 8, lambda: card("蓝卡", "LEVEL 1", (24, 78, 168), "KL 0004")), "red": (14, 8, lambda: card("红卡", "LEVEL 2", (172, 30, 24), "KL 0002")), "gold": (14, 8, lambda: card("金卡", "LEVEL 3", (176, 128, 30), "KL 0001")), "codeCard": (14, 10, word_card),
       "chipA": (18, 12, lambda: chip("A", (.42, .05, .03))), "chipB": (18, 12, lambda: chip("B", (.03, .10, .36))), "tape": (16, 14, lambda: video("九月二十四日", "WEATHER", pencil="A.K.")), "gateTape": (16, 14, lambda: video("正门素材", "19:20", (206, 196, 160))), "film": (14, 18, film_roll), "ring": (24, 20, wedding_ring),
       "reagentA": (12, 12, lambda: bottle("A", "底液", "BASE  -  KEEP COOL", "vial", "palegold", "nickel", (150, 116, 30))), "reagentB": (12, 12, lambda: bottle("B", "稳定剂", "STABILISER", "amberglass", "brownfluid", "gundark", (96, 54, 30), .6, 7.0)), "reagentC": (14, 12, lambda: vial("C", "抗体", "0372", "clearblue", "bluepill", (40, 96, 160))), "mixed": (14, 12, lambda: vial("M", "混合液", "9 : 9", "nine", "gundark", (120, 46, 84), .72)), "vaccine2": (14, 12, lambda: vial("V", "疫苗", "ONE DOSE", "greenvac", "enamelred", (28, 116, 74), .5)),
       "sedative": (14, 22, ampoule), "kstock": (16, 12, canister)}


# azimuth of cell 0, camera pitch, builder
ITEMS = {"knife": (18, 16, knife), "handgun": (0, 8, handgun), "shotgun": (14, 10, shotgun), "magnum": (12, 8, magnum), "ammo9": (28, 28, ammo9), "shells": (28, 28, shells), "ammo44": (28, 28, ammo44),
         "herbG": (10, 24, lambda: plant(0, 0, "leafG")), "herbR": (10, 24, lambda: plant(0, 0, "leafR", 1, 2)), "herbB": (10, 24, lambda: plant(0, 0, "leafB", 1, 3)),
         "herbGG": (20, 34, lambda: powder(I4, ("leafG", "leafG2"))), "herbGR": (20, 34, lambda: powder(I4, ("leafG", "leafR"))), "herbGB": (20, 34, lambda: powder(I4, ("leafG", "leafB"))), "herbGRB": (20, 34, lambda: powder(I4, ("leafG", "leafR", "leafB"))),
         "spray": (12, 12, spray), "ribbon": (16, 42, ribbon), "storageKey": (14, 12, storageKey), "fuse": (24, 22, fuse), "radio": (24, 14, radio), "boltCutter": (12, 10, boltCutter), "staffCard": (14, 8, staffCard), "parkKey": (14, 12, parkKey), "theatreKey": (14, 12, theatreKey), "serum": (20, 14, serum),
         "carKey": (14, 12, carKey), "key203": (14, 12, key203), "serviceKey": (14, 12, serviceKey), "key301": (14, 12, key301), "chiefKey": (14, 12, chiefKey), "recordsKey": (14, 12, recordsKey), "pumpKey": (14, 12, pumpKey), "crank": (-24, 18, crank), "valveWheel": (-26, 14, valveWheel)}

ITEMS.update(NEW)


def materials():
    interiors.PRINTS = kit.ASSETS / "prints"
    interiors.materials()
    kit.FONT = str(FONTS / "type.ttf")
    metal = dict(size=30.0, bump_tex="metal_plate_02", coat=0.0)
    def tough(name, col, rough, met, scale=0.6, amt=0.25):
        m, n = new_mat(name)
        pos = n.new("ShaderNodeTexCoord").outputs["Object"]
        k = n.noise(pos, scale, 9)
        c = n.mix(n.ramp(k, 0.42, 0.70), (*col, 1), tuple(v * 0.45 for v in col) + (1,))
        ru = n.math("ADD", rough - amt / 2, n.math("MULTIPLY", k, amt))
        n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": ru, "Metallic": met, "Normal": n.new("ShaderNodeBump", {"Height": n.noise(pos, 7, 6), "Strength": 0.06, "Distance": 0.1}).outputs[0]}))
    tough("gun", (0.055, 0.058, 0.066), 0.36, 0.95), tough("gundark", (0.018, 0.018, 0.02), 0.45, 0.7), tough("nickel", (0.42, 0.41, 0.39), 0.24, 1.0), tough("steelw", (0.32, 0.32, 0.31), 0.30, 1.0), tough("steelclean", (0.50, 0.50, 0.49), 0.24, 1.0)
    tough("blade", (0.17, 0.175, 0.18), 0.34, 1.0), tough("edge", (0.55, 0.55, 0.55), 0.16, 1.0), tough("keybrass", (0.44, 0.27, 0.09), 0.30, 1.0, 0.9, 0.35), tough("coppercap", (0.46, 0.20, 0.09), 0.28, 1.0, 0.7, 0.35), tough("tin", (0.20, 0.045, 0.03), 0.35, 0.6)
    tough("terracotta", (0.30, 0.105, 0.05), 0.85, 0.0, 0.5), tough("soil", (0.022, 0.013, 0.008), 0.95, 0.0), tough("wax", (0.50, 0.42, 0.28), 0.6, 0.0, 0.3), tough("leatherwrap", (0.055, 0.030, 0.016), 0.6, 0.0, 0.8), tough("inkribbon", (0.010, 0.010, 0.012), 0.6, 0.0), tough("hull", (0.30, 0.018, 0.012), 0.35, 0.0), tough("radioshell", (0.030, 0.036, 0.032), 0.55, 0.0)
    m, n = new_mat("vial")
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": (0.86, 0.94, 0.90, 1), "Roughness": 0.04, "Transmission Weight": 0.95, "IOR": 1.18}))
    plain("milk", (0.78, 0.72, 0.52), 0.35, emit=0.12)
    plain("lcd", (0.20, 0.30, 0.14), 0.3, emit=0.5), plain("stem", (0.06, 0.10, 0.03), 0.7)
    for name, a, b in (("leafG", (0.050, 0.150, 0.022), (0.16, 0.30, 0.05)), ("leafG2", (0.09, 0.17, 0.03), (0.22, 0.30, 0.08)), ("leafR", (0.23, 0.014, 0.010), (0.42, 0.07, 0.03)), ("leafB", (0.022, 0.062, 0.21), (0.10, 0.18, 0.38))):
        m, n = new_mat(name)
        o = n.new("ShaderNodeSeparateXYZ", {0: n.new("ShaderNodeTexCoord").outputs["Object"]})
        rib = n.math("ABSOLUTE", o.outputs[1])
        vein = n.math("ADD", n.ramp(rib, 0.10, 0.02), n.math("MULTIPLY", n.ramp(n.math("SINE", n.math("ADD", n.math("MULTIPLY", o.outputs[0], 9), n.math("MULTIPLY", rib, -9))), 0.82, 1.0), 0.5))
        c = n.mix(vein, n.mix(n.ramp(n.noise(n.new("ShaderNodeNewGeometry").outputs["Position"], 0.45, 6), 0.4, 0.7), (*a, 1), tuple(v * 0.5 for v in a) + (1,)), (*b, 1))
        n.surface(n.new("ShaderNodeMixShader", {0: 0.28, 1: n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": 0.45}).outputs[0], 2: n.new("ShaderNodeBsdfTranslucent", {"Color": c}).outputs[0]}))
    m, n = new_mat("stockwood")
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    g = n.noise(n.new("ShaderNodeVectorMath", {0: pos, 1: (0.09, 1.1, 1.1)}, operation="MULTIPLY").outputs[0], 1.6, 9)
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(n.ramp(g, 0.38, 0.64), (0.175, 0.068, 0.026, 1), (0.045, 0.017, 0.008, 1)), "Roughness": 0.34, "Coat Weight": 0.4}))


def render(name, frames, samples, out):
    az, pitch, build = ITEMS[name]
    MATS.clear(), interiors.LIB.clear(), r.seed(4)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    materials(), paint_new()
    build()
    s = bpy.context.scene
    objs = [o for o in s.objects if o.type in ("MESH", "FONT", "CURVE")]
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo, hi = (Vector([f(p[i] for p in pts) for i in range(3)]) for f in (min, max))
    mid = (lo + hi) / 2
    interiors.configure((W, H), samples, 0)
    s.world.node_tree.nodes["Background"].inputs[0].default_value = (0.10, 0.10, 0.11, 1)
    s.render.film_transparent = True
    if hasattr(s.render.image_settings, "media_type"):
        s.render.image_settings.media_type = "IMAGE"
    s.render.image_settings.file_format, s.render.image_settings.color_mode, s.render.image_settings.color_depth = "PNG", "RGBA", "8"
    d = bpy.data.cameras.new("c")
    d.lens = 90
    cam = s.camera = add("c", d, I4)
    fov = d.angle_x
    # one distance for every frame, so nothing pumps while it turns
    need = lambda a: max(max(abs(q.x) / math.tan(fov / 2), abs(q.y) / (math.tan(fov / 2) * H / W)) + q.z for q in ((T((0, 0, 0)) @ RX(-90 + pitch) @ RZ(-a) @ T(-mid)) @ p for p in pts))
    D, D0 = max(need(az + 360 * i / 24) for i in range(24)) * 1.06, need(az) * 1.07
    rig = bpy.data.objects.new("rig", None)
    s.collection.objects.link(rig)
    k = D0 / 40
    for loc, e, col, size in (((-14 * k, -22 * k, 26 * k), 9000, (1, 0.86, 0.66), 9 * k), ((24 * k, 2 * k, 14 * k), 9000, (0.62, 0.76, 1), 6 * k), ((-4 * k, 22 * k, 16 * k), 7000, (1, 0.7, 0.45), 8 * k), ((4 * k, -30 * k, -6 * k), 1600, (0.9, 0.95, 1), 14 * k)):
        o = lamp("AREA", loc, e * k * k, col, size, aim=(0, 0, 0))
        if o is None:
            o = [q for q in s.objects if q.type == "LIGHT"][-1]
        o.parent = rig
    cells = []
    for i in range(frames):
        a = az + 360 * i / frames
        R = T(mid) @ RZ(a)
        rig.matrix_world = R
        cam.matrix_world = R @ RX(90 - pitch) @ T((0, 0, D0 if i == 0 else D))
        s.render.filepath = str(TMP / "f.png")
        bpy.ops.render.render(write_still=True)
        cells.append(Image.open(TMP / "f.png").convert("RGBA").copy())
    sheet = Image.new("RGBA", (W * frames, H))
    for i, c in enumerate(cells):
        sheet.paste(c, (i * W, 0))
    sheet.save(out / f"{name}.webp", quality=82, method=5)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("assets", type=Path), p.add_argument("fonts", type=Path), p.add_argument("out", type=Path)
    p.add_argument("items", nargs="*", default=[])
    p.add_argument("--frames", type=int, default=16), p.add_argument("--samples", type=int, default=24)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    kit.ASSETS, FONTS, TMP = a.assets.resolve(), a.fonts.resolve(), a.out.resolve() / "tmp" / "_".join(a.items[:1] or ["all"])
    TMP.mkdir(parents=True, exist_ok=True)
    for name in a.items or ITEMS:
        render(name, a.frames, a.samples, a.out)
