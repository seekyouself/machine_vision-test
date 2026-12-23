"""Status-screen hardware and title logo, rendered as plates for the web UI.

    python ui_frame.py <asset_dir> <font_dir> <out_dir> [frame] [logo] [panel] [button] [buttonon] [dialog] [--size 1600x900] [--samples 48]

Panel units: 16 x 9, y down from the top like the page. LAYOUT is shared with the stylesheet.
"""
import argparse
import math
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

import interiors
import kit
from interiors import MATS, RX, RY, RZ, T, at, box, cylinder, lamp, lathe, mesh, new_mat, plain, quad, text, tube
from kit import add, rnd

LAYOUT = {"portrait": (0.75, 0.62, 2.45, 2.72), "ecg": (2.98, 0.80, 6.22, 2.60), "equip": (6.86, 0.80, 9.42, 2.60), "main": (0.82, 3.24, 9.42, 6.72),
          "text": (0.82, 7.22, 9.42, 8.38), "items": (10.30, 1.98, 15.18, 7.94)}
TABS = [(10.18 + i * 1.30, 0.62, 10.18 + i * 1.30 + 1.16, 1.22, s) for i, s in enumerate(("物品", "文件", "地图", "关闭"))]


def P(x, y, out=0.0):
    """Page position to a frame on the panel surface; -Y points at the viewer."""
    return T((x - 8, -out, 4.5 - y))


def rect(x0, y0, x1, y1, a, b, mat, bevel=0.0):
    """Block over the page rectangle, from `a` to `b` units above the panel."""
    return box(Matrix(), (x0 - 8, -b, 4.5 - y1), (x1 - 8, -a, 4.5 - y0), MATS[mat], bevel)


def worn(name, paint, metal=(0.28, 0.25, 0.20), size=4.0, rough=0.42, wear=0.5, bump_tex="rusty_metal_04", coat=0.15):
    """Paint chipped to bare metal along edges and in patches, with grime in the recesses."""
    m, n = new_mat(name)
    geo = n.new("ShaderNodeNewGeometry")
    pos = geo.outputs["Position"]
    bev = n.new("ShaderNodeBevel", {"Radius": 0.055}, samples=6).outputs[0]
    dot = n.new("ShaderNodeVectorMath", {0: bev, 1: geo.outputs["True Normal"]}, operation="DOT_PRODUCT").outputs["Value"]
    edge = n.ramp(dot, 0.995, 0.86)
    chip = n.math("ADD", n.math("MULTIPLY", edge, 0.62), n.math("SUBTRACT", n.noise(pos, 2.3, 10), 0.5))
    bare = n.ramp(chip, 0.34 - 0.18 * wear, 0.40 - 0.18 * wear)
    vec = n.new("ShaderNodeVectorMath", {0: pos, 1: (1 / size,) * 3}, operation="MULTIPLY").outputs[0]
    im = lambda k: bpy.data.images.load(str(kit.ASSETS / "textures" / f"{bump_tex}_{k}.jpg"), check_existing=True)
    nrm = im("nor_gl")
    nrm.colorspace_settings.name = "Non-Color"
    tex = lambda i: n.new("ShaderNodeTexImage", {"Vector": vec}, image=i, projection="BOX", projection_blend=0.2).outputs[0]
    grey = n.new("ShaderNodeRGBToBW", {0: tex(im("Diffuse"))}).outputs[0]
    var = n.math("ADD", 0.55, n.math("MULTIPLY", grey, 1.3))
    col = n.new("ShaderNodeVectorMath", {0: (*paint,), "Scale": var}, operation="SCALE").outputs[0]
    met = n.mix(n.ramp(n.noise(pos, 6, 8), 0.45, 0.62), (*metal, 1), (0.10, 0.045, 0.018, 1))
    col = n.mix(bare, col, met)
    ao = n.new("ShaderNodeAmbientOcclusion", {"Distance": 0.5}, samples=6).outputs["AO"]
    col = n.mix(n.math("MULTIPLY", n.ramp(ao, 0.95, 0.35), 0.85), col, (0.008, 0.006, 0.004, 1))
    col = n.mix(n.math("MULTIPLY", n.ramp(n.noise(pos, 0.7, 8), 0.42, 0.70), 0.55), col, (0.016, 0.012, 0.007, 1))
    r = n.math("ADD", rough - 0.12, n.math("MULTIPLY", n.noise(pos, 5, 9), 0.42))
    scr = n.noise(n.new("ShaderNodeVectorMath", {0: pos, 1: (1.2, 1, 30)}, operation="MULTIPLY").outputs[0], 2.0, 6)
    nor = n.new("ShaderNodeNormalMap", {"Color": tex(nrm), "Strength": 0.5}).outputs[0]
    nor = n.new("ShaderNodeBump", {"Height": n.math("SUBTRACT", n.math("MULTIPLY", scr, 0.15), bare), "Strength": 0.35, "Distance": 0.03, "Normal": nor}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": r, "Metallic": n.math("MULTIPLY", bare, 0.95), "Normal": nor, "Coat Weight": coat, "Coat Roughness": 0.35}))


def leather():
    m, n = new_mat("leather")
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    v = n.new("ShaderNodeTexVoronoi", {"Vector": pos, "Scale": 17.0}, feature="DISTANCE_TO_EDGE").outputs[0]
    col = n.mix(n.ramp(n.noise(pos, 1.1, 9), 0.38, 0.70), (0.050, 0.034, 0.022, 1), (0.012, 0.009, 0.007, 1))
    col = n.mix(n.math("MULTIPLY", n.ramp(n.noise(pos, 3.5, 10), 0.60, 0.72), 0.45), col, (0.10, 0.065, 0.038, 1))
    h = n.math("ADD", n.ramp(v, 0.0, 0.05), n.math("MULTIPLY", n.noise(pos, 1.5, 4), 1.2))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": 0.52, "Normal": n.new("ShaderNodeBump", {"Height": h, "Strength": 0.35, "Distance": 0.03}).outputs[0]}))


def bezel(r, w, a, b, mat, inner="void", lip="brassw", bevel=0.05):
    x0, y0, x1, y1 = r
    for q in ((x0 - w, y0 - w, x1 + w, y0), (x0 - w, y1, x1 + w, y1 + w), (x0 - w, y0, x0, y1), (x1, y0, x1 + w, y1)):
        rect(*q, a, b, mat, bevel)
    if lip:
        e = 0.045
        for q in ((x0 - e, y0 - e, x1 + e, y0), (x0 - e, y1, x1 + e, y1 + e), (x0 - e, y0, x0, y1), (x1, y0, x1 + e, y1)):
            rect(*q, a, b + 0.05, lip, 0.014)
    if inner:
        rect(x0, y0, x1, y1, 0.0, a + 0.012, inner)


def screw(x, y, h=0.0, r=0.085, mat="steelw", slot=None):
    F = P(x, y, h) @ RX(90)
    lathe(F, [(0, 0.05), (r * 0.7, 0.045), (r, 0.02), (r, 0), (0, 0)], MATS[mat], 22)
    a = rnd.uniform(0, 180) if slot is None else slot
    box(F @ RZ(a), (-r * 0.8, -r * 0.11, 0.042), (r * 0.8, r * 0.11, 0.052), MATS["void"])


def knob(x, y, h, r, mat="bakelite", mark=30):
    F = P(x, y, h) @ RX(90)
    lathe(F, [(r * 1.25, 0), (r * 1.25, 0.03), (r, 0.05), (r * 0.94, 0.24), (r * 0.80, 0.28), (0, 0.28)], MATS[mat], 36)
    for i in range(18):
        cylinder(F @ RZ(i * 20) @ T((r * 0.98, 0, 0.05)), 0.018, 0.18, MATS[mat], n=8)
    box(F @ RZ(mark), (-0.012, r * 0.3, 0.275), (0.012, r * 0.85, 0.29), MATS["ivory"])


def materials(fonts):
    interiors.PRINTS = kit.ASSETS / "prints"
    interiors.materials()
    kit.FONT = str(fonts / "serif_sc.ttf")
    worn("shell", (0.052, 0.056, 0.040), wear=0.55), worn("shell2", (0.034, 0.036, 0.030), wear=0.65, size=3.0)
    worn("brassw", (0.150, 0.095, 0.035), (0.42, 0.28, 0.11), 3.0, 0.32, 0.85), worn("steelw", (0.10, 0.10, 0.098), (0.38, 0.37, 0.35), 2.0, 0.35, 0.8)
    worn("key", (0.030, 0.028, 0.026), (0.36, 0.25, 0.11), 2.0, 0.30, 0.45)
    leather()
    plain("void", (0.002, 0.002, 0.002), 0.7), plain("ivory", (0.50, 0.44, 0.32), 0.5), plain("engrave", (0.42, 0.33, 0.18), 0.6), plain("lens", (0.10, 0.008, 0.004), 0.1, coat=1.0)
    plain("lensG", (0.01, 0.10, 0.03), 0.1, coat=1.0, emit=0.6)


def frame():
    L = LAYOUT
    rect(-1, -1, 17, 10, -0.6, -0.30, "shell2")
    rect(0.12, 0.12, 15.88, 8.88, -0.4, 0.0, "shell", 0.09)                         # case lid
    rect(0.30, 0.28, 9.82, 3.02, 0.0, 0.10, "shell2", 0.05), rect(0.30, 3.02 + 0.02, 9.82, 8.72, 0.0, 0.07, "shell", 0.05), rect(9.92, 0.28, 15.70, 8.72, 0.0, 0.08, "shell2", 0.05)
    bezel(L["portrait"], 0.15, 0.10, 0.24, "steelw"), bezel(L["ecg"], 0.24, 0.10, 0.34, "shell2", bevel=0.10), bezel(L["equip"], 0.16, 0.10, 0.24, "steelw", inner="leather")
    bezel(L["main"], 0.20, 0.07, 0.30, "shell2", bevel=0.09), bezel(L["text"], 0.15, 0.07, 0.24, "steelw")
    x0, y0, x1, y1 = L["items"]
    bezel(L["items"], 0.20, 0.08, 0.28, "steelw", inner="leather", bevel=0.07)
    cw, ch = (x1 - x0) / 2, (y1 - y0) / 4
    rect(x0 + cw - 0.035, y0, x0 + cw + 0.035, y1, 0.08, 0.17, "brassw", 0.02)
    for j in range(1, 4):
        rect(x0, y0 + j * ch - 0.035, x1, y0 + j * ch + 0.035, 0.08, 0.165, "brassw", 0.02)
    for i in range(3):
        for j in range(5):
            screw(x0 + i * cw + (0.0 if i == 1 else (-0.10 if i == 0 else 0.10)), y0 + j * ch + (-0.10 if j == 0 else 0.10 if j == 4 else 0), 0.17 if i == 1 and 0 < j < 4 else 0.28, 0.06, "brassw")
    for i in range(2):                                                               # stitched leather pads
        for j in range(4):
            a, b, c, d = x0 + i * cw + 0.12, y0 + j * ch + 0.12, x0 + (i + 1) * cw - 0.12, y0 + (j + 1) * ch - 0.12
            rect(a, b, c, d, 0.05, 0.115, "leather", 0.05)
    for tx0, ty0, tx1, ty1, s in TABS:                                               # tab keys with jewel lamps
        rect(tx0 - 0.05, ty0 - 0.05, tx1 + 0.05, ty1 + 0.05, 0.08, 0.12, "void"), rect(tx0, ty0, tx1, ty1, 0.08, 0.27, "key", 0.05)
        e = 0.03
        for q in ((tx0 + .06, ty0 + .06, tx1 - .06, ty0 + .06 + e), (tx0 + .06, ty1 - .06 - e, tx1 - .06, ty1 - .06), (tx0 + .06, ty0 + .06, tx0 + .06 + e, ty1 - .06), (tx1 - .06 - e, ty0 + .06, tx1 - .06, ty1 - .06)):
            rect(*q, 0.25, 0.285, "brassw", 0.008)
        text(P((tx0 + tx1) / 2, (ty0 + ty1) / 2 + 0.01, 0.275), s, 0.54, MATS["ivory"], depth=0.012)
        F = P((tx0 + tx1) / 2, 1.47, 0.08) @ RX(90)
        lathe(F, [(0.10, 0), (0.10, 0.05), (0.075, 0.08), (0.07, 0.06)], MATS["brassw"], 24), lathe(F, [(0.07, 0.04), (0.055, 0.09), (0, 0.11)], MATS["lens"], 20)
    for x, y in ((0.42, 0.42), (15.58, 0.42), (0.42, 8.58), (15.58, 8.58), (9.87, 0.42), (9.87, 8.58), (0.42, 3.05), (9.70, 3.05), (0.42, 5.0), (0.42, 6.95), (9.70, 6.95), (10.04, 1.74), (15.46, 1.74), (10.04, 8.40), (15.46, 8.40), (6.52, 0.45), (6.52, 2.84), (2.72, 0.45), (2.72, 2.84)):
        screw(x, y, 0.08, 0.10)
    for sx, sy in ((0, 0), (1, 0), (0, 1), (1, 1)):                                   # brass corner guards
        X, Y = (lambda v: v if not sx else 16 - v), (lambda v: v if not sy else 9 - v)
        for (a, b), (c, d) in (((0.02, 0.02), (1.15, 0.24)), ((0.02, 0.02), (0.24, 1.15))):
            rect(min(X(a), X(c)), min(Y(b), Y(d)), max(X(a), X(c)), max(Y(b), Y(d)), -0.1, 0.16, "brassw", 0.05)
        screw(X(0.95), Y(0.13), 0.16, 0.06, "steelw"), screw(X(0.13), Y(0.95), 0.16, 0.06, "steelw")
    for y, mk in ((1.28, 25), (2.12, 140)):                                          # tuning knobs and lamp by the tube
        knob(6.52, y, 0.10, 0.14, mark=mk)
    for i in range(7):                                                               # speaker slots
        rect(9.60, 3.55 + i * 0.12, 9.74, 3.60 + i * 0.12, 0.05, 0.075, "void")
    tube([P(x, y, o).translation for x, y, o in ((0.52, 2.9, 0.12), (0.50, 3.2, 0.26), (0.50, 3.9, 0.22), (0.52, 6.4, 0.24), (0.50, 6.9, 0.26), (0.54, 7.4, 0.12))], 0.045, MATS["rubber"])
    tube([P(x, y, o).translation for x, y, o in ((9.86, 2.2, 0.12), (9.86, 2.6, 0.24), (9.84, 6.2, 0.22), (9.86, 7.0, 0.12))], 0.04, MATS["copper"])
    for y in (3.9, 5.1, 6.3):
        rect(0.42, y - 0.05, 0.60, y + 0.05, 0.05, 0.28, "steelw", 0.02), rect(9.77, y - 0.045, 9.94, y + 0.045, 0.05, 0.27, "steelw", 0.02)
    rect(0.95, 2.79, 2.25, 2.99, 0.10, 0.14, "brassw", 0.02), text(P(1.60, 2.895, 0.145), "E. MARLOW", 0.34, MATS["void"], depth=0.004)
    text(P(4.60, 2.88, 0.105), "CONDITION", 0.34, MATS["engrave"], depth=0.004), text(P(8.14, 2.88, 0.105), "EQUIPPED", 0.34, MATS["engrave"], depth=0.004)
    rect(11.0, 8.24, 14.5, 8.60, 0.08, 0.125, "brassw", 0.02), text(P(12.75, 8.425, 0.13), "HOLLIN BAY HARBOR POLICE  FIELD KIT 17", 0.32, MATS["void"], depth=0.004)
    text(P(5.1, 7.02, 0.075), "- NOTES -", 0.28, MATS["engrave"], depth=0.003)
    lamp("AREA", (-9, -9, 9), 5200, (1, 0.80, 0.55), 3.0, aim=(-1, 0, 0)), lamp("AREA", (11, -7, -1), 900, (0.50, 0.68, 1), 4.0, aim=(4, 0, 0)), lamp("AREA", (0, -14, 0), 520, (1, 0.9, 0.75), 9.0, aim=(0, 0, 0))


PANEL = {"title": (0.92, 0.62, 11.40, 1.52), "stamp": (12.02, 0.62, 15.08, 1.52), "list": (0.92, 2.20, 5.42, 8.30), "body": (6.14, 2.20, 15.08, 6.94), "note": (6.14, 7.46, 15.08, 8.30)}


def panel():
    """The same case with its other lid down: a name strip, a leather bay for the keys, one wide window and a strip for notes."""
    L = PANEL
    rect(-1, -1, 17, 10, -0.6, -0.30, "shell2")
    rect(0.12, 0.12, 15.88, 8.88, -0.4, 0.0, "shell", 0.09)
    rect(0.30, 0.28, 15.70, 1.84, 0.0, 0.10, "shell2", 0.05), rect(0.30, 1.88, 5.76, 8.72, 0.0, 0.08, "shell2", 0.05), rect(5.80, 1.88, 15.70, 8.72, 0.0, 0.07, "shell", 0.05)
    bezel(L["title"], 0.15, 0.10, 0.24, "steelw"), bezel(L["stamp"], 0.15, 0.10, 0.24, "steelw", inner="leather")
    bezel(L["list"], 0.18, 0.08, 0.28, "steelw", inner="leather", bevel=0.07)
    bezel(L["body"], 0.20, 0.07, 0.30, "shell2", bevel=0.09), bezel(L["note"], 0.15, 0.07, 0.24, "steelw")
    for x, y in ((0.46, 0.42), (15.54, 0.42), (0.46, 8.58), (15.54, 8.58), (11.71, 0.42), (11.71, 1.70), (5.78, 2.02), (5.78, 8.58), (5.92, 7.18), (15.42, 7.18), (15.42, 2.02), (0.52, 2.02), (0.52, 1.70), (15.48, 1.70)):
        screw(x, y, 0.08, 0.10)
    for x in (0.92 + i * 4.5 for i in range(2)):
        for y in (2.20, 5.25, 8.30):
            screw(x + (-0.10 if x < 2 else 0.10), y, 0.28, 0.06, "brassw")
    for sx, sy in ((0, 0), (1, 0), (0, 1), (1, 1)):
        X, Y = (lambda v: v if not sx else 16 - v), (lambda v: v if not sy else 9 - v)
        for (a, b), (c, d) in (((0.02, 0.02), (1.15, 0.24)), ((0.02, 0.02), (0.24, 1.15))):
            rect(min(X(a), X(c)), min(Y(b), Y(d)), max(X(a), X(c)), max(Y(b), Y(d)), -0.1, 0.16, "brassw", 0.05)
        screw(X(0.95), Y(0.13), 0.16, 0.06, "steelw"), screw(X(0.13), Y(0.95), 0.16, 0.06, "steelw")
    text(P(13.55, 1.09, 0.03), "FIELD KIT 17", 0.40, MATS["engrave"], depth=0.004)
    text(P(10.6, 7.23, 0.075), "- NOTES -", 0.28, MATS["engrave"], depth=0.003)
    tube([P(x, y, o).translation for x, y, o in ((5.90, 2.6, 0.12), (5.88, 2.9, 0.24), (5.88, 6.2, 0.22), (5.90, 6.7, 0.12))], 0.04, MATS["copper"])
    for y in (3.4, 4.6, 5.8):
        rect(5.80, y - 0.045, 5.97, y + 0.045, 0.05, 0.27, "steelw", 0.02)
    lights()


def lights():
    lamp("AREA", (-9, -9, 9), 5200, (1, 0.80, 0.55), 3.0, aim=(-1, 0, 0)), lamp("AREA", (11, -7, -1), 900, (0.50, 0.68, 1), 4.0, aim=(4, 0, 0)), lamp("AREA", (0, -14, 0), 520, (1, 0.9, 0.75), 9.0, aim=(0, 0, 0))


def button(on=False):
    """One long key of the bay, 12 x 1.8, jewel lamp at the left. Lettered by the page."""
    rect(2.0, 3.6, 14.0, 5.4, 0.0, 0.42, "key", 0.12)
    e = 0.07
    for q in ((2.18, 3.78, 13.82, 3.78 + e), (2.18, 5.22 - e, 13.82, 5.22), (2.18, 3.78, 2.18 + e, 5.22), (13.82 - e, 3.78, 13.82, 5.22)):
        rect(*q, 0.38, 0.46, "brassw", 0.02)
    F = P(3.0, 4.5, 0.42) @ RX(90)
    lathe(F, [(0.34, 0), (0.34, 0.14), (0.25, 0.22), (0.23, 0.16)], MATS["brassw"], 40)
    plain("lit", (1, 0.16, 0.05), 0.2, emit=9), lathe(F, [(0.23, 0.10), (0.19, 0.24), (0.10, 0.30), (0, 0.32)], MATS["lit" if on else "lens"], 32)
    lights()
    if on:
        lamp("AREA", (-5.0, -2.2, 0), 60, (1, 0.34, 0.12), 0.8, aim=(-3.0, 0, 0)), lamp("AREA", (1.5, -4.5, -3.0), 420, (1, 0.42, 0.16), 6.0, aim=(1.0, 0, 0))


def buttonon():
    button(True)


def dialog():
    """Frame for boxes that open over the picture; stretched by its middle."""
    r = (1.0, 1.0, 15.0, 8.0)
    bezel(r, 0.42, 0.0, 0.42, "shell2", inner=None, bevel=0.14), bezel((0.74, 0.74, 15.26, 8.26), 0.06, 0.42, 0.50, "brassw", inner=None, lip=None, bevel=0.02)
    for x in (0.80, 15.20):
        for y in (0.80, 8.20):
            rect(x - 0.36, y - 0.36, x + 0.36, y + 0.36, 0.40, 0.54, "brassw", 0.05), screw(x, y, 0.54, 0.20, "steelw")
    lights()


def logo():
    worn("logometal", (0.20, 0.155, 0.10), (0.60, 0.48, 0.30), 2.0, 0.34, 0.9)
    text(P(8, 3.7), "霍林湾", 5.6, MATS["logometal"], depth=0.16)
    kit.FONT = str(FONTS / "type.ttf")
    text(P(8, 6.55), "H O L L I N   B A Y", 1.05, MATS["logometal"], depth=0.07)
    for o in bpy.context.scene.objects:
        if o.type == "FONT":
            o.data.bevel_depth, o.data.bevel_resolution = (0.035 if o.data.size > 2 else 0.006), 3
    lamp("AREA", (-7, -5, 7), 2600, (1, 0.72, 0.42), 1.5, aim=(-1, 0, 0)), lamp("AREA", (8, -3, -5), 420, (0.45, 0.62, 1), 2.0, aim=(2, 0, 0)), lamp("AREA", (0, -14, 1), 420, (1, 0.85, 0.7), 6.0, aim=(0, 0, 0))


def render(path, size, samples, alpha):
    interiors.configure(size, samples, 0)
    s = bpy.context.scene
    d = bpy.data.cameras.new("c")
    d.type, d.ortho_scale = "ORTHO", 16
    s.camera = add("c", d, T((0, -20, 0)) @ RX(90))
    s.render.film_transparent = alpha
    s.view_settings.view_transform = "Filmic" if "Filmic" in [i.identifier for i in s.view_settings.bl_rna.properties["view_transform"].enum_items] else s.view_settings.view_transform
    if hasattr(s.render.image_settings, "media_type"):
        s.render.image_settings.media_type = "IMAGE"
    s.render.image_settings.file_format, s.render.image_settings.color_mode, s.render.image_settings.color_depth = "PNG", "RGBA" if alpha else "RGB", "8"
    s.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("assets", type=Path), p.add_argument("fonts", type=Path), p.add_argument("out", type=Path)
    p.add_argument("what", nargs="*", default=["frame", "logo", "panel", "button", "buttonon", "dialog"])
    p.add_argument("--size", default="1600x900"), p.add_argument("--samples", type=int, default=48)
    a = p.parse_args()
    FONTS = a.fonts.resolve()
    a.out.mkdir(parents=True, exist_ok=True)
    for what in a.what:
        MATS.clear()
        kit.ASSETS = a.assets.resolve()
        bpy.ops.wm.read_factory_settings(use_empty=True)
        materials(FONTS)
        globals()[what]()
        render(a.out.resolve() / f"ui_{what}.png", [int(v) for v in a.size.split("x")], a.samples, what not in ("frame", "panel"))
