"""Early-90s sedan and city bus, modelled in code."""
import math

import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from kit import MATS, T, RZ, add, box, cylinder, lamp, loft, mesh, text, tube


def lathe(F, profile, mat, n=40):
    v = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in profile for i in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
         for j in range(len(profile) - 1) for i in range(n)]
    return mesh("lathe", v, f, F, mat, smooth=True)


def surface_of(obj):
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    ev = obj.evaluated_get(dg)
    me = ev.to_mesh()
    tree = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    ev.to_mesh_clear()
    return tree


def wheel(F, x, y, s, hub="steel", flat=False):
    R = F @ T((s * x, y, 0.33)) @ Matrix.Rotation(s * math.pi / 2, 4, "Y")
    lathe(R, [(0.19, -0.10), (0.30, -0.105), (0.322, -0.085), (0.33, -0.05), (0.33, 0.05), (0.322, 0.085), (0.30, 0.105),
              (0.225, 0.098), (0.212, 0.07)], MATS["rubber"])
    for z in (-0.045, 0.0, 0.045):
        lathe(R @ T((0, 0, z)), [(0.3305, -0.006), (0.3315, 0), (0.3305, 0.006)], MATS["black"])
    lathe(R, [(0.216, 0.07), (0.214, 0.092), (0.196, 0.088), (0.188, 0.05), (0.15, 0.028), (0.11, 0.045), (0.085, 0.07), (0.05, 0.078), (0, 0.080)], MATS[hub])
    for i in range(10):
        a = 2 * math.pi * i / 10
        box(R @ Matrix.Rotation(a, 4, "Z"), (0.135, -0.017, 0.02), (0.172, 0.017, 0.043), MATS["black"], 0.006)
    for i in range(5):
        a = 2 * math.pi * i / 5
        cylinder(R @ T((0.062 * math.cos(a), 0.062 * math.sin(a), 0.07)), 0.009, 0.018, MATS["steel"], n=6)


def sedan(F, paint, police=False, burnt=False, lights=True):
    """Front towards -Y, origin on the ground under the centre."""
    M = MATS
    W = lambda p: F @ Vector(p)

    def sec(y, w, zb, zt, crown=0.03):
        z1 = zb + 0.4 * (zt - zb)
        return y, [(0, zb), (w * 0.88, zb), (w * 0.975, zb + 0.06), (w, z1), (w, z1 + 0.04), (w * 0.985, zt - 0.09),
                   (w * 0.955, zt - 0.02), (w * 0.90, zt), (0, zt + crown)]

    body = loft(F, [sec(-2.47, 0.80, 0.36, 0.68), sec(-2.45, 0.86, 0.28, 0.735), sec(-2.35, 0.90, 0.25, 0.765), sec(-1.9, 0.92, 0.24, 0.82),
                    sec(-1.4, 0.93, 0.24, 0.865), sec(-0.98, 0.935, 0.24, 0.905), sec(-0.8, 0.94, 0.24, 0.925), sec(0.4, 0.945, 0.24, 0.945),
                    sec(1.5, 0.935, 0.24, 0.96), sec(1.75, 0.93, 0.24, 0.965), sec(2.25, 0.91, 0.26, 0.945), sec(2.42, 0.88, 0.29, 0.92),
                    sec(2.47, 0.82, 0.38, 0.86)], paint, 2)
    surf = surface_of(body)

    def side(y, z, s, off=0.0):
        hit = surf.ray_cast(Vector((s * 2, y, z)), Vector((-s, 0, 0)))[0]
        return hit + Vector((s * off, 0, 0)) if hit else Vector((s * 0.9, y, z))

    def above(x, y, off=0.0):
        hit = surf.ray_cast(Vector((x, y, 3)), Vector((0, 0, -1)))[0]
        return hit + Vector((0, 0, off)) if hit else Vector((x, y, 0.9))

    def seam(pts, r=0.0055, mat="black"):
        tube([W(p) for p in pts], r, M[mat])

    def patch(s, y0, y1, z0, z1, mat, off=0.004, nu=10, nv=5):
        v = [side(y0 + (y1 - y0) * i / nu, z0 + (z1 - z0) * j / nv, s, off) for i in range(nu + 1) for j in range(nv + 1)]
        f = [(i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1) for i in range(nu) for j in range(nv)]
        mesh("patch", v, f, F, mat, smooth=True)

    # wheel arches cut out of the shell
    for y in (-1.50, 1.45):
        cut = cylinder(F @ T((-1.2, y, 0.34)) @ Matrix.Rotation(math.pi / 2, 4, "Y"), 0.395, 2.4, M["black"], n=48)
        cut.hide_render = cut.hide_viewport = True
        cut.display_type = "WIRE"
        b = body.modifiers.new("arch", "BOOLEAN")
        b.operation, b.object, b.solver = "DIFFERENCE", cut, "EXACT"
        if hasattr(b, "material_mode"):
            b.material_mode = "TRANSFER"
        for s in (-1, 1):
            wheel(F, 0.815, y, s, "rust" if burnt else ("steel" if police else "hubcap"))
            ring = [side(y + 0.405 * math.cos(a), 0.34 + 0.405 * math.sin(a), s, 0.002) for a in (math.radians(8 + 164 * i / 24) for i in range(25))]
            seam(ring, 0.011, "black" if burnt else "frame")
    box(F, (-0.62, -2.2, 0.20), (0.62, 2.2, 0.34), M["black"])

    # greenhouse
    lo = [(-0.815, -0.96, 0.915), (0.815, -0.96, 0.915), (0.80, 1.66, 0.945), (-0.80, 1.66, 0.945)]
    hi = [(-0.625, -0.20, 1.405), (0.625, -0.20, 1.405), (0.61, 1.04, 1.405), (-0.61, 1.04, 1.405)]
    if not burnt:
        mesh("cabin", lo + hi, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], F, M["autoglass"])
    loft(F, [(-0.27, [(0, 1.385), (0.60, 1.385), (0.632, 1.40), (0.60, 1.418), (0, 1.43)]), (-0.1, [(0, 1.385), (0.62, 1.385), (0.645, 1.405), (0.61, 1.435), (0, 1.455)]),
             (0.9, [(0, 1.385), (0.62, 1.385), (0.64, 1.405), (0.60, 1.435), (0, 1.455)]), (1.11, [(0, 1.385), (0.59, 1.385), (0.62, 1.40), (0.58, 1.418), (0, 1.43)])], paint)
    for a, b in zip(lo, hi):
        tube([W(a), W(b)], 0.034, paint)
    for i in range(4):
        tube([W(lo[i]), W(lo[(i + 1) % 4])], 0.014, M["black"])
        tube([W(hi[i]), W(hi[(i + 1) % 4])], 0.013, M["black"])
    for s in (-1, 1):
        for y in (0.40, 1.22):                        # B pillar and rear quarter divider
            k = (y - 0.35) * 0.18
            tube([W((s * 0.812, y, 0.93)), W((s * 0.625, y - k, 1.40))], 0.030 if y < 1 else 0.016, M["black"] if y > 1 else paint)

    # interior
    seat = M["char" if burnt else "seat"]
    for x in (-0.38, 0.38):
        box(F @ T((x, 0.18, 0.62)) @ Matrix.Rotation(math.radians(-14), 4, "X"), (-0.25, 0, 0), (0.25, 0.13, 0.52), seat, 0.05)
        box(F @ T((x, 0.32, 1.16)), (-0.12, 0, 0), (0.12, 0.08, 0.13), seat, 0.03)
    box(F, (-0.68, 1.12, 0.6), (0.68, 1.28, 1.12), seat, 0.05)
    box(F, (-0.74, -0.86, 0.80), (0.74, -0.42, 0.955), M["black"], 0.05)
    lathe(F @ T((-0.38, -0.34, 1.0)) @ Matrix.Rotation(math.radians(-62), 4, "X"), [(0.17, 0), (0.185, 0.012), (0.20, 0), (0.185, -0.012), (0.17, 0)], M["black"])

    # panel gaps, handles, mouldings
    zs = [0.30 + 0.062 * i for i in range(11)]
    for s in (-1, 1):
        for y in (-0.80, 0.42, 1.30):
            seam([side(y + (0.10 * max(0, 0.62 - z) if y > 1 else 0), z, s) for z in zs[: 9 if y > 1 else 11]])
        seam([side(-0.80 + 0.105 * i, 0.30, s) for i in range(20)])
        if not burnt:
            tube([W(side(-2.05 + 0.16 * i, 0.545, s, 0.004)) for i in range(26) if not (-1.96 < -2.05 + 0.16 * i < -1.06 or 0.99 < -2.05 + 0.16 * i < 1.90)], 0.0145, M["black"])
            for y in (0.20, 1.08):
                p = side(y, 0.80, s)
                box(F @ T(p), (-0.016, -0.085, -0.018), (0.016, 0.085, 0.018), M["steel"], 0.006)
        p = side(-0.66, 0.90, s)
        box(F @ T((s * 1.02, -0.70, 1.0)), (-0.085, -0.045, -0.055), (0.085, 0.05, 0.06), paint, 0.025)
        box(F @ T((s * 1.02, -0.65, 1.0)), (-0.07, 0, -0.045), (0.07, 0.008, 0.048), M["mirror"])
        tube([W(p), W((s * 0.98, -0.69, 0.98))], 0.015, M["black"])
    seam([side(1.72 + 0.09 * math.cos(a), 0.80 + 0.06 * math.sin(a), 1) for a in (2 * math.pi * i / 16 for i in range(17))], 0.004)
    seam([above(-0.80 + 0.08 * i, -0.985) for i in range(21)])                                  # hood
    for s in (-1, 1):
        seam([above(s * (0.80 - 0.004 * i), -0.985 - 0.09 * i) for i in range(16)])
        seam([above(s * 0.34, -1.05 - 0.09 * i, -0.002) for i in range(14)], 0.004)
        seam([above(s * 0.78, 1.74 + 0.07 * i) for i in range(10)])                              # boot lid
    seam([above(-0.78 + 0.078 * i, 1.74) for i in range(21)])

    # nose
    dark = burnt or not lights
    box(F, (-0.47, -2.485, 0.53), (0.47, -2.40, 0.70), M["black"], 0.008)
    for i in range(7):
        box(F, (-0.45, -2.495, 0.545 + 0.022 * i), (0.45, -2.475, 0.552 + 0.022 * i), M["rust" if burnt else "steel"])
    for x in (-0.47, 0.0, 0.47):
        box(F, (x - 0.008, -2.50, 0.53), (x + 0.008, -2.47, 0.70), M["rust" if burnt else "steel"])
    for s in (-1, 1):
        box(F, (s * 0.655 - 0.175, -2.475, 0.535), (s * 0.655 + 0.175, -2.33, 0.695), M["frame"], 0.012)
        for x in (0.575, 0.735):
            box(F, (s * x - 0.07, -2.49, 0.55), (s * x + 0.07, -2.46, 0.68), M["black" if burnt else "lampoff" if dark else "headlight"], 0.018)
        box(F, (s * 0.855 - 0.03, -2.44, 0.55), (s * 0.855 + 0.03, -2.30, 0.68), M["black" if burnt else "amberlens"], 0.012)
        box(F, (s * 0.60 - 0.26, 2.40, 0.63), (s * 0.60 + 0.26, 2.495, 0.80), M["frame"], 0.012)
        for x0, w, m in ((0.72, 0.12, "tailoff" if dark else "taillight"), (0.53, 0.06, "amberlens"), (0.41, 0.05, "lampoff")):
            box(F, (s * x0 - w, 2.47, 0.645), (s * x0 + w, 2.503, 0.785), M["black" if burnt else m], 0.008)
    for y0, y1, z0, z1 in ((-2.60, -2.36, 0.30, 0.49), (2.38, 2.60, 0.34, 0.55)):
        box(F, (-0.90, y0, z0), (0.90, y1, z1), M["char" if burnt else "bumper"], 0.045)
        yy = y0 if y0 < 0 else y1
        box(F, (-0.86, yy - 0.012, (z0 + z1) / 2 - 0.022), (0.86, yy + 0.012, (z0 + z1) / 2 + 0.022), M["black"], 0.008)
    if not burnt:
        box(F, (-0.16, 2.60, 0.375), (0.16, 2.616, 0.52), M["plate"], 0.004)
        text(F @ T((0, 2.618, 0.445)) @ RZ(180), "HB 4K7", 0.10, M["ink"], depth=0.002)
        for x in (-0.35, 0.28):
            tube([W((x, -0.95, 0.945)), W((x + 0.24, -0.80, 1.035)), W((x + 0.52, -0.86, 1.0))], 0.007, M["black"])
        tube([W(above(0.72, -1.05)), W((0.76, -0.95, 1.72))], 0.0035, M["steel"])
        cylinder(F @ T((0.5, 2.58, 0.27)) @ Matrix.Rotation(math.pi / 2, 4, "X"), 0.028, 0.3, M["frame"])

    if police:
        for s in (-1, 1):
            patch(s, -0.78, 1.28, 0.33, 0.89, M["white"])
            for y in (0.42,):
                seam([side(y, z, s, 0.004) for z in zs[1:10]])
            tube([W(side(-0.78 + 0.10 * i, 0.545, s, 0.006)) for i in range(21)], 0.0145, M["black"])
            for y in (0.20, 1.08):
                box(F @ T(side(y, 0.80, s, 0.006)), (-0.016, -0.085, -0.018), (0.016, 0.085, 0.018), M["steel"], 0.006)
            x = side(0.2, 0.69, s, 0.006)[0]
            text(F @ T((x, 0.20, 0.67)) @ RZ(90 * s), "POLICE", 0.185, M["ink"], depth=0.003)
            text(F @ T((side(0.2, 0.42, s, 0.006)[0], 0.25, 0.42)) @ RZ(90 * s), "HOLLIN BAY  ·  CAR 17", 0.075, M["ink"], depth=0.003)
        text(F @ T((0, 0.80, 1.458)) @ Matrix.Rotation(-math.pi / 2, 4, "X"), "17", 0.42, M["white"], depth=0.002)
        box(F, (-0.60, 0.25, 1.46), (0.60, 0.53, 1.495), M["black"], 0.01)
        for x0, x1, m in ((-0.60, -0.30, "beaconR"), (-0.29, -0.13, "beaconR"), (0.13, 0.29, "beaconB"), (0.30, 0.60, "beaconB")):
            box(F, (x0, 0.27, 1.50), (x1, 0.51, 1.61), M[m], 0.03)
        box(F, (-0.12, 0.27, 1.50), (0.12, 0.51, 1.59), M["steel"], 0.02)
        lamp("POINT", F @ Vector((-0.75, 0.39, 1.85)), 110, (1, 0.03, 0.02), 0.08)
        lamp("POINT", F @ Vector((0.75, 0.39, 1.85)), 150, (0.03, 0.10, 1), 0.08)
        for s in (-1, 1):                                                                      # push bar
            tube([W((s * 0.36, -2.62, 0.30)), W((s * 0.36, -2.68, 0.45)), W((s * 0.34, -2.66, 0.80))], 0.022, M["black"])
        for z in (0.44, 0.62, 0.78):
            tube([W((-0.38, -2.675, z)), W((0.38, -2.675, z))], 0.019, M["black"])
        cylinder(F @ T((-0.90, -0.86, 1.08)) @ Matrix.Rotation(math.pi / 2, 4, "X"), 0.075, 0.09, M["steel"], 0.05)


def bus(F):
    """City bus along local X; the detailed side faces -Y."""
    M = MATS
    L, W, body = 5.4, 1.27, M["buspaint"]
    P = lambda p: F @ Vector(p)
    box(F, (-L, -W, 0.42), (L, W, 1.32), body, 0.05)
    box(F, (-L, -W, 2.36), (L, W, 2.92), body, 0.06)
    loft(F @ RZ(90), [(y, [(0, 2.80), (1.20, 2.80), (1.26, 2.88), (1.05, 3.02), (0, 3.08)]) for y in (-L, -L + 0.2, L - 0.2, L)], body, 1)
    for s in (-1, 1):
        box(F, (-L + 0.05, s * (W - 0.055) - 0.004, 1.30), (L - 0.05, s * (W - 0.055) + 0.004, 2.40), M["autoglass"])
        box(F, (s * (L - 0.05) - 0.004, -W + 0.1, 1.2), (s * (L - 0.05) + 0.004, W - 0.1, 2.45), M["autoglass"])
    box(F, (-L, -W - 0.008, 0.98), (L, W + 0.008, 1.16), M["busstripe"], 0.004)
    box(F, (-L, -W - 0.010, 1.19), (L, W + 0.010, 1.215), M["steel"], 0.004)
    # interior: floor, seats, rails, a couple of dying tubes
    box(F, (-L + 0.1, -W + 0.1, 0.8), (L - 0.1, W - 0.1, 0.86), M["black"])
    for i in range(10):
        for y in (-0.75, 0.75):
            box(F, (-4.6 + i * 0.92, y - 0.40, 1.1), (-4.5 + i * 0.92, y + 0.40, 1.78), M["busseat"], 0.04)
    for y in (-0.35, 0.35):
        tube([P((-L + 0.2, y, 2.28)), P((L - 0.2, y, 2.28))], 0.016, M["steel"])
    box(F, (-1.2, -0.05, 2.30), (0.2, 0.05, 2.34), M["tubelight"])
    lamp("AREA", P((-0.5, 0, 2.25)), 22, (0.75, 0.95, 0.85), 0.8, P((-0.5, 0, 0)))
    for i in range(9):
        x = -L + 0.06 + i * (2 * L - 0.12) / 8
        for s in (-1, 1):
            box(F, (x - 0.055, s * W - 0.035, 1.3), (x + 0.055, s * W + 0.002, 2.4), body, 0.006)
            if i < 8:
                a, b = x + 0.055, x + (2 * L - 0.12) / 8 - 0.055
                for z in (1.32, 1.98, 2.37):
                    box(F, (a, s * W - 0.05, z - 0.014), (b, s * W - 0.012, z + 0.014), M["black"])
                for u in (a, b):
                    box(F, (u - 0.014, s * W - 0.05, 1.32), (u + 0.014, s * W - 0.012, 2.37), M["black"])
    # folding doors on the visible side
    for x in (-4.72, 1.35):
        box(F, (x - 0.62, -W - 0.012, 0.46), (x + 0.62, -W + 0.02, 2.42), M["black"], 0.01)
        for dx in (-0.31, 0.31):
            box(F, (x + dx - 0.27, -W - 0.022, 0.52), (x + dx + 0.27, -W - 0.008, 2.36), M["frame"], 0.01)
            box(F, (x + dx - 0.20, -W - 0.028, 0.72), (x + dx + 0.20, -W - 0.02, 2.24), M["carglass"], 0.02)
            tube([P((x + dx * 0.25, -W - 0.05, 1.0)), P((x + dx * 0.25, -W - 0.05, 1.8))], 0.012, M["steel"])
    for i in range(13):                                                                          # riveted panel joints
        x = -L + 0.4 + i * 0.83
        box(F, (x - 0.004, -W - 0.004, 0.45), (x + 0.004, -W + 0.01, 0.98), M["black"])
    box(F, (-3.3, -W - 0.03, 0.50), (-0.2, -W, 0.95), M["frame"], 0.006)                          # advert
    box(F, (-3.26, -W - 0.034, 0.53), (-0.24, -W, 0.92), M["posterB"])
    text(F @ T((-1.75, -W - 0.037, 0.77)), "GREENWAY PHARMA", 0.19, M["white"], depth=0.002)
    text(F @ T((-1.75, -W - 0.037, 0.60)), "A HEALTHIER HOLLIN BAY", 0.10, M["white"], depth=0.002)
    text(F @ T((2.9, -W - 0.004, 2.64)), "HOLLIN BAY TRANSIT", 0.24, M["ink"], depth=0.003)
    box(F, (-3.6, -W - 0.02, 2.48), (-1.3, -W, 2.80), M["black"], 0.01)
    text(F @ T((-2.45, -W - 0.024, 2.64)), "OUT OF SERVICE", 0.21, M["ledamber"], depth=0.002)
    for i in range(6):
        box(F, (-L + 0.6 + i * 1.95, -W - 0.02, 2.86), (-L + 0.72 + i * 1.95, -W + 0.02, 2.90), M["amberlens"], 0.005)
    for x in (-3.15, 3.2):
        for s in (-1, 1):
            R = F @ T((x, s * 1.02, 0.5)) @ Matrix.Rotation(-s * math.pi / 2, 4, "X")
            cylinder(R, 0.61, 0.256, M["black"], n=48)
            lathe(R, [(0.30, 0.255), (0.42, 0.29), (0.47, 0.285), (0.49, 0.25), (0.49, 0.10)], M["rubber"])
            lathe(R, [(0.31, 0.26), (0.29, 0.275), (0.26, 0.23), (0.16, 0.22), (0.13, 0.28), (0, 0.29)], M["steel"])
            for i in range(8):
                a = 2 * math.pi * i / 8
                cylinder(R @ T((0.20 * math.cos(a), 0.20 * math.sin(a), 0.225)), 0.014, 0.025, M["steel"], n=6)
