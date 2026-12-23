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


# azimuth of cell 0, camera pitch, builder
ITEMS = {"knife": (18, 16, knife), "handgun": (0, 8, handgun), "shotgun": (14, 10, shotgun), "magnum": (12, 8, magnum), "ammo9": (28, 28, ammo9), "shells": (28, 28, shells), "ammo44": (28, 28, ammo44),
         "herbG": (10, 24, lambda: plant(0, 0, "leafG")), "herbR": (10, 24, lambda: plant(0, 0, "leafR", 1, 2)), "herbB": (10, 24, lambda: plant(0, 0, "leafB", 1, 3)),
         "herbGG": (20, 34, lambda: powder(I4, ("leafG", "leafG2"))), "herbGR": (20, 34, lambda: powder(I4, ("leafG", "leafR"))), "herbGB": (20, 34, lambda: powder(I4, ("leafG", "leafB"))), "herbGRB": (20, 34, lambda: powder(I4, ("leafG", "leafR", "leafB"))),
         "spray": (12, 12, spray), "ribbon": (16, 42, ribbon), "storageKey": (14, 12, storageKey), "fuse": (24, 22, fuse), "radio": (24, 14, radio), "boltCutter": (12, 10, boltCutter), "staffCard": (14, 8, staffCard), "parkKey": (14, 12, parkKey), "theatreKey": (14, 12, theatreKey), "serum": (20, 14, serum),
         "carKey": (14, 12, carKey), "key203": (14, 12, key203), "serviceKey": (14, 12, serviceKey), "key301": (14, 12, key301), "chiefKey": (14, 12, chiefKey), "recordsKey": (14, 12, recordsKey), "pumpKey": (14, 12, pumpKey), "crank": (-24, 18, crank), "valveWheel": (-26, 14, valveWheel)}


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
    materials()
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
