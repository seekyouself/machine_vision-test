"""Set dressing: everything that makes the block look lived in and then abandoned."""
import math

from mathutils import Matrix, Vector

from kit import (FLOOR_H, GROUND_H, MATS, T, RZ, Nodes, box, cylinder, lamp, loft, mesh, new_mat, place, plain, rnd, text, tube)
from vehicles import lathe

RX = lambda deg: Matrix.Rotation(math.radians(deg), 4, "X")
RY = lambda deg: Matrix.Rotation(math.radians(deg), 4, "Y")


# ---------------------------------------------------------------- materials
def decal_mat(name, col, rough, edge=0.75, warp=1.1, alpha=1.0, scale=4.0):
    """Irregular stain that fills its quad and fades out towards the border."""
    m, n = new_mat(name)
    g = n.new("ShaderNodeTexCoord").outputs["Generated"]
    flat = n.new("ShaderNodeVectorMath", {0: g, 1: (1, 1, 0)}, operation="MULTIPLY").outputs[0]
    d = n.new("ShaderNodeVectorMath", {0: flat, 1: (0.5, 0.5, 0)}, operation="DISTANCE").outputs["Value"]
    world = n.new("ShaderNodeNewGeometry").outputs["Position"]
    r = n.math("ADD", n.math("MULTIPLY", d, 2.0), n.math("MULTIPLY", n.math("SUBTRACT", n.noise(world, scale, 7), 0.5), warp))
    mask = n.math("MULTIPLY", n.ramp(r, edge, edge - 0.10), alpha)
    body = n.new("ShaderNodeBsdfPrincipled", {"Base Color": (*col, 1), "Roughness": rough})
    n.surface(n.new("ShaderNodeMixShader", {0: mask, 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: body.outputs[0]}))


def car_paint(name, col, rough=0.22, dirt=0.5, coat=1.0):
    """Clear-coated paint, dirty towards the sills and beaded with rain."""
    m, n = new_mat(name)
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    z = n.new("ShaderNodeSeparateXYZ", {0: pos}).outputs[2]
    grime = n.math("ADD", n.ramp(z, 0.75, 0.25), n.math("SUBTRACT", n.noise(pos, 5, 8), 0.45), True)
    grime = n.math("MULTIPLY", grime, dirt, True)
    base = n.mix(grime, (*col, 1), (0.045, 0.036, 0.026, 1))
    drops = n.new("ShaderNodeTexVoronoi", {"Vector": pos, "Scale": 55.0}).outputs["Distance"]
    bump = n.new("ShaderNodeBump", {"Strength": 0.25, "Distance": 0.003, "Height": n.ramp(drops, 0.32, 0.12)}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {
        "Base Color": base, "Roughness": n.math("ADD", rough, n.math("MULTIPLY", grime, 0.5)),
        "Coat Weight": n.math("MULTIPLY", n.math("SUBTRACT", 1.0, grime), coat), "Coat Roughness": 0.04, "Coat Normal": bump, "Normal": bump}))


def burnt_paint():
    m, n = new_mat("char")
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    k = n.ramp(n.noise(pos, 3.5, 9), 0.44, 0.60)
    fine = n.noise(pos, 40, 6)
    bump = n.new("ShaderNodeBump", {"Strength": 0.5, "Distance": 0.01, "Height": fine}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(k, (0.012, 0.011, 0.010, 1), (0.10, 0.038, 0.015, 1)), "Roughness": 0.85, "Normal": bump}))


def auto_glass():
    m, n = new_mat("autoglass")
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    drops = n.new("ShaderNodeTexVoronoi", {"Vector": pos, "Scale": 60.0}).outputs["Distance"]
    bump = n.new("ShaderNodeBump", {"Strength": 0.3, "Distance": 0.003, "Height": n.ramp(drops, 0.32, 0.12)}).outputs[0]
    fres = n.new("ShaderNodeFresnel", {"IOR": 1.5}).outputs[0]
    clear = n.new("ShaderNodeBsdfTransparent", {"Color": (0.42, 0.46, 0.45, 1)})
    gloss = n.new("ShaderNodeBsdfGlossy", {"Roughness": 0.04, "Normal": bump})
    n.surface(n.new("ShaderNodeMixShader", {0: n.math("ADD", fres, 0.06), 1: clear.outputs[0], 2: gloss.outputs[0]}))


def cloth(name, col):
    m, n = new_mat(name)
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    w = n.noise(pos, 2.0, 6)
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(n.ramp(w, 0.45, 0.7), (*col, 1), tuple(c * 0.35 for c in col) + (1,)), "Roughness": 0.9}))


def materials():
    decal_mat("blood", (0.045, 0.002, 0.002), 0.08, 0.72, 1.3)
    decal_mat("bloodsmear", (0.040, 0.002, 0.002), 0.18, 0.66, 1.9, 0.85, 7)
    decal_mat("oil", (0.006, 0.006, 0.007), 0.05, 0.78, 1.0, 0.85, 2)
    decal_mat("scorch", (0.004, 0.004, 0.004), 0.7, 0.85, 0.7, 0.85, 2)
    decal_mat("skid", (0.006, 0.006, 0.006), 0.5, 0.95, 0.9, 0.6, 9)
    car_paint("policepaint", (0.012, 0.013, 0.018))
    car_paint("carred", (0.13, 0.012, 0.012))
    car_paint("cartan", (0.17, 0.14, 0.10), 0.3, 0.8, 0.7)
    car_paint("buspaint", (0.36, 0.34, 0.28), 0.4, 0.9, 0.3)
    car_paint("white", (0.55, 0.55, 0.54), 0.3, 0.5, 0.6)
    burnt_paint(), auto_glass()
    cloth("curtain", (0.30, 0.26, 0.20)), cloth("curtain2", (0.20, 0.10, 0.08)), cloth("sheet", (0.42, 0.41, 0.38))
    cloth("awningR", (0.22, 0.02, 0.02)), cloth("awningW", (0.40, 0.38, 0.32)), cloth("awningG", (0.02, 0.10, 0.06))
    plain("mirror", (0.7, 0.72, 0.72), 0.08, 1.0)
    plain("hubcap", (0.30, 0.30, 0.31), 0.35, 1.0)
    plain("rust", (0.09, 0.035, 0.015), 0.85, 0.3)
    plain("seat", (0.05, 0.045, 0.04), 0.8)
    plain("busseat", (0.03, 0.06, 0.12), 0.6)
    plain("bumper", (0.09, 0.09, 0.095), 0.45)
    plain("lampoff", (0.30, 0.30, 0.30), 0.12, coat=1.0)
    plain("tailoff", (0.12, 0.004, 0.004), 0.12, coat=1.0)
    plain("amberlens", (0.35, 0.10, 0.01), 0.15, coat=1.0)
    plain("ledamber", (1, 0.38, 0.03), 0.4, emit=2.2)
    plain("bodybag", (0.012, 0.012, 0.014), 0.24, coat=0.4)
    plain("orange", (0.42, 0.075, 0.01), 0.45)
    plain("reflective", (0.55, 0.55, 0.52), 0.25)
    plain("mailblue", (0.02, 0.045, 0.15), 0.3, coat=0.5)
    plain("boxyellow", (0.32, 0.20, 0.02), 0.35, coat=0.4)
    plain("boxred", (0.24, 0.02, 0.015), 0.35, coat=0.4)
    plain("signgreen", (0.01, 0.10, 0.05), 0.35)
    plain("shard", (0.30, 0.38, 0.36), 0.04, 0.3, coat=1.0)
    plain("brickbit", (0.14, 0.055, 0.04), 0.9)
    plain("leaf", (0.07, 0.045, 0.015), 0.6)
    plain("posterA", (0.36, 0.33, 0.25), 0.7)
    plain("posterB", (0.04, 0.11, 0.13), 0.5)
    plain("posterC", (0.26, 0.05, 0.03), 0.6)
    plain("card", (0.18, 0.12, 0.07), 0.85)


# ---------------------------------------------------------------- small pieces
def decal(mat, x, y, z, w, h, a=0):
    F = T((x, y, z)) @ RZ(a)
    mesh("decal", [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [(0, 1, 2, 3)], F, MATS[mat])


def scatter(mat, cx, cy, z, sx, sy, count, size, thick=0.0, tilt=0.0):
    """Gaussian scatter of small flat or chunky pieces merged into one mesh."""
    v, f = [], []
    for _ in range(count):
        x, y = rnd.gauss(cx, sx), rnd.gauss(cy, sy)
        R = T((x, y, z + 0.004)) @ RZ(rnd.uniform(0, 360)) @ RX(rnd.uniform(-tilt, tilt))
        a, b, c = (size * rnd.uniform(0.5, 1.4) for _ in range(3))
        i = len(v)
        if thick:
            h = thick * rnd.uniform(0.6, 1.3)
            v += [tuple(R @ Vector(p)) for p in ((-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a, -b, h), (a * 0.9, -b, h), (a, b * 0.9, h), (-a, b, h))]
            f += [tuple(i + k for k in q) for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
        else:
            v += [tuple(R @ Vector(p)) for p in ((-a, -b * 0.6, 0), (b, -c * 0.4, 0), (0, c, 0))]
            f.append((i, i + 1, i + 2))
    mesh("scatter", v, f, Matrix(), MATS[mat])


POSTERS = (("posterA", "MISSING", "LAST SEEN\nCANNERY ST.\n\nCALL 555-0148", "ink"),
           ("posterC", "CURFEW", "8 PM - 6 AM\nBY ORDER OF\nTHE MAYOR", "posterA"),
           ("posterB", "BLOOD\nDRIVE", "GREENWAY PHARMA\nSATURDAY", "posterA"),
           ("posterA", "FERRY\nCANCELLED", "UNTIL\nFURTHER NOTICE", "ink"))


def poster(F, k=None, s=1.0):
    bg, head, body, ink = POSTERS[rnd.randrange(4) if k is None else k]
    F = F @ RY(rnd.uniform(-4, 4)) @ Matrix.Scale(s, 4)
    box(F, (-0.24, -0.008, -0.34), (0.24, 0, 0.34), MATS[bg])
    text(F @ T((0, -0.010, 0.19)), head, 0.095, MATS[ink], depth=0.001)
    text(F @ T((0, -0.010, -0.14)), body, 0.050, MATS[ink], depth=0.001)


def curtain(F, x0, x1, z0, z1, mat, y=0.26):
    n = 28
    v = [(x0 + (x1 - x0) * i / n, y + 0.025 * math.sin(i * 1.9), z) for i in range(n + 1) for z in (z0, z1)]
    mesh("curtain", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], F, MATS[mat], smooth=True)


def window_ac(F):
    box(F, (-0.34, -0.42, 0), (0.34, 0.1, 0.42), MATS["interior"], 0.02)
    for i in range(9):
        box(F, (-0.30, -0.43, 0.05 + i * 0.038), (0.30, -0.415, 0.066 + i * 0.038), MATS["frame"])
    for x in (-0.26, 0.26):
        tube([F @ Vector((x, -0.38, 0)), F @ Vector((x, 0, -0.32))], 0.012, MATS["frame"])


def boards(F, w, h, n=4):
    for i in range(n):
        box(F @ T((rnd.uniform(-0.05, 0.05), -0.05 - 0.012 * (i % 2), (i + 0.5) * h / n)) @ RY(rnd.uniform(-9, 9)),
            (-w / 2 - 0.12, -0.022, -0.085), (w / 2 + 0.12, 0, 0.085), MATS["plank"], 0.004)


def facade_dressing(F, cols, floors, skip=()):
    """Curtains, air conditioners, boarded windows, downpipes and cabling on the upper storeys."""
    for f in range(floors):
        z = GROUND_H + FLOOR_H * f
        for c in range(cols):
            if (c, f) in skip:
                continue
            x, q = 3 * c + 1.5, rnd.random()
            if q < 0.55:
                m = rnd.choice(("curtain", "curtain2", "curtain"))
                curtain(F, x - 1.2, x - rnd.uniform(0.15, 0.7), z + 0.25, z + 2.4, m)
                curtain(F, x + rnd.uniform(0.15, 0.7), x + 1.2, z + 0.25, z + 2.4, m)
            if q > 0.80 and f < 3:
                window_ac(F @ T((x + rnd.choice((-0.45, 0.45)), -0.12, z + 0.42)))
            elif 0.68 < q < 0.80 and f < 2:
                boards(F @ T((x, -0.16, z + 0.5)), 1.8, 1.7)
    top = GROUND_H + FLOOR_H * floors
    for x in (0.12, 3 * cols - 0.12):
        tube([F @ Vector((x, -0.12, top - 0.2)), F @ Vector((x, -0.12, 0.35)), F @ Vector((x, -0.26, 0.18))], 0.05, MATS["pole"])
        for k in range(int(top // 1.6)):
            box(F, (x - 0.07, -0.18, 0.9 + 1.6 * k), (x + 0.07, 0, 0.94 + 1.6 * k), MATS["frame"])
    for z in (GROUND_H + 0.12, GROUND_H + 0.20):
        tube([F @ Vector((0.2, -0.05, z)), F @ Vector((3 * cols - 0.2, -0.05, z))], 0.014, MATS["black"])
    for _ in range(cols):
        x = rnd.uniform(0.5, 3 * cols - 0.5)
        box(F, (x - 0.10, -0.12, GROUND_H + 0.06), (x + 0.10, 0, GROUND_H + 0.34), MATS["frame"], 0.01)


def roof_clutter(F, w, top):
    for x in (w * 0.25, w * 0.7):
        tube([F @ Vector((x, 1.2, top)), F @ Vector((x, 1.2, top + 3.0))], 0.02, MATS["black"])
        for k in range(5):
            tube([F @ Vector((x - 0.5 + 0.06 * k, 1.2, top + 2.0 + 0.2 * k)), F @ Vector((x + 0.5 - 0.06 * k, 1.2, top + 2.0 + 0.2 * k))], 0.009, MATS["black"])


def awning(F, x0, x1, a="awningR", b="awningW", z=2.78, out=1.15):
    n = max(4, round((x1 - x0) / 0.32))
    w = (x1 - x0) / n
    for i in range(n):
        x, m = x0 + i * w, MATS[a if i % 2 else b]
        mesh("awning", [(x, -0.18, z), (x + w, -0.18, z), (x + w, -out, z - 0.52), (x, -out, z - 0.52), (x, -out, z - 0.74), (x + w / 2, -out, z - 0.79), (x + w, -out, z - 0.74)],
             [(0, 1, 2, 3), (3, 2, 6, 5, 4)], F, m)
    for x in (x0, x1):
        tube([F @ Vector((x, -0.1, z - 0.6)), F @ Vector((x, -out, z - 0.53))], 0.012, MATS["frame"])


def goosenecks(F, x0, x1, n, energy=16):
    for i in range(n):
        x = x0 + (i + 0.5) * (x1 - x0) / n
        P = lambda y, z: F @ Vector((x, y, z))
        tube([P(-0.05, 3.62), P(-0.35, 3.80), P(-0.62, 3.78), P(-0.70, 3.66)], 0.014, MATS["frame"])
        lathe(F @ T((x, -0.72, 3.52)) @ RX(24), [(0.03, 0.14), (0.06, 0.12), (0.15, 0.0), (0.155, -0.01)], MATS["frame"], 20)
        cylinder(F @ T((x, -0.71, 3.53)), 0.03, 0.05, MATS["bulb"], n=10)
        lamp("SPOT", P(-0.68, 3.50), energy, (1, 0.72, 0.42), 0.04, P(-0.1, 3.0), 110)


def shopfront_details(F, x0, x1, broken=False):
    """Door furniture, notices and window stickers on a shopfront built by kit.shop."""
    b, d = x1 - 0.32, 1.1
    tube([F @ Vector((b - d + 0.16, -0.05, 0.9)), F @ Vector((b - d + 0.16, -0.05, 1.45))], 0.014, MATS["steel"])
    box(F, (b - d / 2 - 0.16, 0.0, 1.5), (b - d / 2 + 0.16, 0.02, 1.68), MATS["posterA"], 0.004)
    text(F @ T((b - d / 2, -0.006, 1.59)), "CLOSED", 0.075, MATS["boxred"], depth=0.002)
    for _ in range(int((x1 - x0) // 2)):
        poster(F @ T((rnd.uniform(x0 + 0.8, b - d - 0.5), 0.045, rnd.uniform(1.1, 1.5))), s=rnd.uniform(0.7, 1.0))
    poster(F @ T((x0 + 0.16, -0.105, 1.6)), s=0.55)
    if broken:
        n = max(1, round((b - d - x0 - 0.32) / 1.5))
        w = (b - d - x0 - 0.32) / n
        cx = x0 + 0.32 + 1.5 * w
        for i in range(26):                              # jagged glass left in the frame
            t, s = rnd.random(), rnd.uniform(0.08, 0.38)
            side = rnd.randrange(4)
            p, q, u = {0: ((t, 0), (t + 0.08, 0), (t + 0.03, s)), 1: ((t, 1), (t + 0.08, 1), (t + 0.05, 1 - s)),
                       2: ((0, t), (0, t + 0.1), (s, t + 0.04)), 3: ((1, t), (1, t + 0.1), (1 - s, t + 0.05))}[side]
            mesh("jag", [(cx - w / 2 + a * w, 0.055, 0.6 + c * 2.1) for a, c in (p, q, u)], [(0, 1, 2)], F, MATS["shard"])
        for i, z in enumerate((0.9, 1.75)):
            box(F @ T((cx, -0.03, z)) @ RY(-7 + 12 * i), (-w / 2 - 0.2, -0.025, -0.09), (w / 2 + 0.2, 0, 0.09), MATS["plank"], 0.004)


def rooftop_sign_frame(F, x0, x1):
    box(F, (x0 - 0.02, -0.20, 3.43), (x1 + 0.02, -0.12, 3.48), MATS["steel"], 0.004)
    box(F, (x0 - 0.02, -0.20, 2.72), (x1 + 0.02, -0.12, 2.77), MATS["steel"], 0.004)


# ---------------------------------------------------------------- street furniture
def sawhorse(F):
    for x in (-0.75, 0.75):
        for s in (-1, 1):
            tube([F @ Vector((x, s * 0.28, 0)), F @ Vector((x, 0, 0.95))], 0.022, MATS["plank"])
    box(F, (-1.1, -0.045, 0.80), (1.1, 0.0, 1.0), MATS["mailblue"], 0.006)
    text(F @ T((0, -0.048, 0.90)), "POLICE LINE  DO NOT CROSS", 0.115, MATS["reflective"], depth=0.002)


def cone(F):
    box(F, (-0.18, -0.18, 0), (0.18, 0.18, 0.03), MATS["black"], 0.01)
    lathe(F, [(0.13, 0.03), (0.095, 0.24)], MATS["orange"], 24)
    lathe(F, [(0.095, 0.24), (0.072, 0.38)], MATS["reflective"], 24)
    lathe(F, [(0.072, 0.38), (0.028, 0.66), (0.0, 0.665)], MATS["orange"], 24)


def meter(F):
    cylinder(F, 0.028, 1.08, MATS["pole"])
    box(F, (-0.075, -0.055, 1.08), (0.075, 0.055, 1.28), MATS["frame"], 0.02)
    cylinder(F @ T((0, 0.05, 1.28)) @ RX(90), 0.085, 0.10, MATS["frame"])
    cylinder(F @ T((0, -0.045, 1.29)) @ RX(90), 0.06, 0.012, MATS["lampoff"])


def news_box(F, mat, title):
    box(F, (-0.24, -0.20, 0.22), (0.24, 0.20, 1.02), MATS[mat], 0.02)
    box(F @ T((0, -0.20, 1.02)) @ RX(35), (-0.24, 0, 0), (0.24, 0.24, 0.03), MATS[mat], 0.01)
    box(F, (-0.18, -0.215, 0.62), (0.18, -0.195, 0.95), MATS["carglass"], 0.01)
    box(F, (-0.15, -0.218, 0.66), (0.15, -0.212, 0.90), MATS["posterA"])
    text(F @ T((0, -0.222, 0.86)), "DEAD WALK?", 0.045, MATS["ink"], depth=0.001)
    text(F @ T((0, -0.208, 0.45)), title, 0.085, MATS["reflective"], depth=0.002)
    for x in (-0.2, 0.2):
        for y in (-0.16, 0.16):
            box(F, (x - 0.02, y - 0.02, 0), (x + 0.02, y + 0.02, 0.22), MATS["frame"])


def mailbox(F):
    box(F, (-0.26, -0.26, 0.20), (0.26, 0.26, 1.0), MATS["mailblue"], 0.02)
    cylinder(F @ T((-0.26, 0, 1.0)) @ RY(90), 0.26, 0.52, MATS["mailblue"], n=32)
    box(F, (-0.19, -0.27, 1.05), (0.19, -0.20, 1.12), MATS["black"], 0.01)
    text(F @ T((0, -0.264, 0.66)), "U.S. MAIL", 0.085, MATS["reflective"], depth=0.002)
    for x in (-0.2, 0.2):
        for y in (-0.2, 0.2):
            box(F, (x - 0.025, y - 0.025, 0), (x + 0.025, y + 0.025, 0.22), MATS["mailblue"])


def phone_booth(F):
    for x in (-0.44, 0.44):
        for y in (-0.44, 0.44):
            box(F, (x - 0.03, y - 0.03, 0), (x + 0.03, y + 0.03, 2.2), MATS["steel"], 0.006)
    box(F, (-0.48, -0.48, 2.16), (0.48, 0.48, 2.42), MATS["mailblue"], 0.02)
    for a in range(4):
        text(F @ RZ(90 * a) @ T((0, -0.485, 2.29)), "PHONE", 0.15, MATS["signW"], depth=0.003)
    for a in (90, 180, 270):
        for z0, z1 in ((0.25, 1.05), (1.1, 2.12)):
            box(F @ RZ(a), (-0.41, -0.445, z0), (0.41, -0.435, z1), MATS["glass"])
        box(F @ RZ(a), (-0.41, -0.46, 1.05), (0.41, -0.42, 1.10), MATS["steel"])
    box(F, (-0.18, 0.28, 1.05), (0.18, 0.42, 1.62), MATS["frame"], 0.02)
    box(F, (-0.15, 0.26, 1.40), (-0.09, 0.30, 1.60), MATS["black"], 0.01)
    tube([F @ Vector(p) for p in ((-0.12, 0.27, 1.40), (-0.16, 0.05, 1.02), (-0.06, -0.05, 0.72), (0.0, -0.08, 0.62))], 0.007, MATS["steel"])
    box(F @ T((0.0, -0.08, 0.47)) @ RY(18), (-0.025, -0.025, -0.02), (0.025, 0.025, 0.17), MATS["black"], 0.012)
    box(F, (-0.25, -0.25, 2.12), (0.25, 0.25, 2.15), MATS["tubelight"])
    lamp("AREA", F @ Vector((0, 0, 2.10)), 16, (0.85, 1, 0.92), 0.5, F @ Vector((0, 0, 0)))


def bench(F):
    p = "modular_street_seating"
    place(p, F @ T((1.1, 0, 0)), ["seat", "seat_back", "crossbar", "back_support_r", "back_support_l"], recentre=False)
    place(p, F @ T((1.1, 0, 0)), ["legs_single"], recentre=False)
    place(p, F @ T((0.95, 0, 0)), ["legs_double"], recentre=False)


def body_bag(F):
    prof = lambda w, h: [(0, 0), (w, 0), (w * 1.04, h * 0.35), (w * 0.72, h * 0.85), (0, h)]
    loft(F, [(y, prof(w, h)) for y, w, h in ((-0.98, 0.10, 0.07), (-0.94, 0.18, 0.20), (-0.72, 0.17, 0.17), (-0.45, 0.25, 0.24), (-0.1, 0.25, 0.25),
                                            (0.15, 0.23, 0.21), (0.5, 0.18, 0.16), (0.85, 0.15, 0.20), (0.98, 0.09, 0.09))], MATS["bodybag"])
    tube([F @ Vector((0.03 * math.sin(3 * y), y, h + 0.012)) for y, h in ((-0.7, 0.17), (-0.45, 0.235), (-0.1, 0.245), (0.15, 0.205), (0.5, 0.157))], 0.006, MATS["steel"])
    for y, s in ((-0.5, 1), (-0.5, -1), (0.4, 1), (0.4, -1)):
        tube([F @ Vector((s * 0.2, y - 0.09, 0.12)), F @ Vector((s * 0.33, y, 0.03)), F @ Vector((s * 0.2, y + 0.09, 0.12))], 0.012, MATS["black"])


def street_sign(F, s, z=2.6):
    box(F, (-0.45, -0.012, z), (0.45, 0.012, z + 0.2), MATS["signgreen"], 0.004)
    for a in (0, 180):
        text(F @ RZ(a) @ T((0, -0.014, z + 0.10)), s, 0.115, MATS["reflective"], depth=0.002)


def pallet(F):
    for i in range(7):
        box(F, (-0.6, -0.5 + i * 0.155, 0.10), (0.6, -0.40 + i * 0.155, 0.122), MATS["plank"], 0.002)
    for x in (-0.55, 0.0, 0.55):
        box(F, (x - 0.045, -0.5, 0.022), (x + 0.045, 0.53, 0.10), MATS["plank"])
        box(F, (x - 0.045, -0.5, 0.0), (x + 0.045, 0.53, 0.022), MATS["plank"])


def grate(x, y, z, w, h):
    box(Matrix(), (x - w / 2, y - h / 2, z - 0.05), (x + w / 2, y + h / 2, z + 0.004), MATS["black"])
    n = int(h / 0.05)
    for i in range(n + 1):
        yy = y - h / 2 + i * h / n
        box(Matrix(), (x - w / 2, yy - 0.010, z), (x + w / 2, yy + 0.010, z + 0.012), MATS["rust"])
    for xx in (x - w / 2, x + w / 2):
        box(Matrix(), (xx - 0.015, y - h / 2, z), (xx + 0.015, y + h / 2, z + 0.014), MATS["rust"])


def crack(x, y, a, length, z=0.0):
    pts, a = [(x, y, z)], math.radians(a)
    for _ in range(int(length / 0.22)):
        a += rnd.gauss(0, 0.33)
        x, y = x + 0.22 * math.cos(a), y + 0.22 * math.sin(a)
        pts.append((x, y, z))
    tube(pts, rnd.uniform(0.006, 0.013), MATS["tar"])


def duct(points, r=0.24):
    """Square sheet-metal duct with flanged joints; points are world positions."""
    for a, b in zip(points, points[1:]):
        a, b = Vector(a), Vector(b)
        L = (b - a).length
        F = T(a) @ (b - a).to_track_quat("X", "Z").to_matrix().to_4x4()
        box(F, (-r, -r, -r), (L + r, r, r), MATS["galv"], 0.01)
        for i in range(int(L // 0.9) + 1):
            box(F, (i * 0.9 - 0.02, -r - 0.025, -r - 0.025), (i * 0.9 + 0.02, r + 0.025, r + 0.025), MATS["galv"], 0.004)


# ---------------------------------------------------------------- dressing of the two areas
def dress_street(road, wall):
    M = MATS
    at = lambda x, y, a=0, z=0.15: T((x, y, z)) @ RZ(a)
    # incident around the patrol car
    for x, y, a in ((-1.2, 5.9, -8), (3.0, 5.0, 14), (-3.0, 12.6, 24)):
        sawhorse(at(x, y, a, 0))
    for x, y in ((0.3, 5.5), (1.7, 5.2), (-2.8, 6.5), (3.75, 6.9), (-0.9, 13.4)):
        cone(at(x, y, rnd.uniform(0, 90), 0))
    cone(T((2.35, 4.35, 0.15)) @ RX(97))
    for x, y, a, z in ((-5.35, 6.75, 88, 0.15), (-5.45, 8.0, 94, 0.15), (-1.55, 11.2, 40, 0.0)):
        body_bag(at(x, y, a, z))
    decal("blood", -1.7, 10.7, 0.006, 1.9, 1.5, 20)
    decal("bloodsmear", -3.0, 9.0, 0.007, 0.9, 4.2, 52)
    decal("bloodsmear", -5.2, 7.3, 0.156, 1.0, 2.3, 10)
    decal("blood", 3.0, 8.4, 0.007, 1.0, 0.8, 0)
    decal("bloodsmear", 5.0, 10.1, 0.156, 0.7, 2.6, -14)
    decal("scorch", 2.8, 19.0, 0.006, 5.2, 7.0, -14)
    decal("scorch", -2.4, 24.0, 0.006, 3.6, 3.2, 0)
    for x, y, w, h in ((1.0, 3.6, 0.9, 0.7), (-1.3, 1.5, 1.6, 1.0), (2.6, 13.6, 1.3, 0.9), (-2.4, 14.4, 1.0, 1.6)):
        decal("oil", x, y, 0.005, w, h, rnd.uniform(0, 180))
    for dx in (0.0, 1.5):
        decal("skid", 2.9 + dx * 0.75 - 0.6, 14.6 + dx * 0.5, 0.0055, 0.24, 6.5, 24)
        decal("skid", -3.2 + dx, 9.5, 0.0055, 0.2, 8.0, 3)
    scatter("brass", 0.1, 9.5, 0.0, 0.8, 0.5, 34, 0.011, 0.008)
    scatter("shard", 1.0, 13.2, 0.0, 0.8, 0.6, 260, 0.013, tilt=25)
    scatter("shard", -5.4, 9.2, 0.15, 0.5, 1.0, 420, 0.018, tilt=25)
    scatter("shard", 2.6, 17.0, 0.0, 0.9, 0.7, 260, 0.014, tilt=25)
    scatter("brickbit", 4.9, 17.6, 0.15, 0.5, 0.9, 90, 0.045, 0.05, 25)
    scatter("grit", 4.7, 17.6, 0.10, 0.9, 1.2, 700, 0.016, 0.02, 25)
    for s in (-1, 1):                                    # wet leaves and dirt banked against the kerb
        for k in range(9):
            scatter("leaf", s * (road - 0.16), k * 2.4 + 0.6, 0.0, 0.09, 0.8, 70, 0.022, tilt=18)
            scatter("grit", s * (road - 0.14), k * 2.4 + 1.6, 0.0, 0.08, 0.9, 130, 0.010, 0.010)
            scatter("leaf", s * (wall - 0.25), k * 2.4, 0.15, 0.15, 0.9, 22, 0.022, tilt=18)
        for y in (4.2, 11.1, 17.8):
            grate(s * (road - 0.24), y, 0.002, 0.42, 0.62)
    for x, y, a, l in ((-3.6, 1, 60, 9), (0.8, 2.4, 100, 8), (3.4, 9.6, 140, 7), (-1.2, 14, 80, 9), (2.0, 16, 170, 5), (-3.4, 11, 20, 5), (0.4, -1, 45, 5), (1.6, 6.8, 10, 3.5)):
        crack(x, y, a, l)
    for x0, y0, x1, y1 in ((-3.2, 3.0, -1.6, 5.2), (0.9, 12.0, 2.6, 13.1), (-0.8, 16.4, 0.7, 19.0), (1.9, -0.4, 3.3, 1.2)):
        box(Matrix(), (x0, y0, -0.05), (x1, y1, 0.003), M["patch"])
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
            tube([(*a, 0), (*b, 0)], 0.009, M["tar"])

    # pavement furniture, right side
    news_box(at(4.75, 11.6, -90), "boxyellow", "TRIBUNE")
    news_box(at(4.75, 12.2, -90), "boxred", "HERALD")
    mailbox(at(4.8, 9.0, -90))
    for y in (2.4, 5.9, 16.2, 18.8):
        meter(at(4.45, y, -90))
    bench(at(6.05, 7.4, -90))
    place("standing_chalkboard_01", at(5.55, 10.7, -65))
    place("planter_box_01", at(6.1, 12.9, 90))
    place("plastic_monobloc_chair_01", T((5.3, 5.0, 0.42)) @ RZ(40) @ RX(92))
    place("outdoor_table_chair_set_01", at(5.65, 9.1, 12))
    # left side
    phone_booth(at(-5.7, 2.9, 90))
    for y in (1.6, 7.4, 17.4, 20.0):
        meter(at(-4.45, y, 90))
    news_box(at(-4.8, 4.3, 90), "boxred", "HERALD")
    street_sign(at(-4.45, 10.4, 0), "CANNERY ST", 3.0)
    street_sign(at(-4.45, 10.4, 90), "W 9TH AVE", 3.25)
    place("wheelchair_01", at(-5.15, 10.9, 150))
    place("vintage_suitcase", at(-0.35, 3.1, 25, 0), ["vintage_suitcase_01_bottom", "vintage_suitcase_01_top", "vintage_suitcase_01_handle", "vintage_suitcase_01_clasp"], recentre=False)
    place("vintage_suitcase", T((0.2, 3.9, 0.13)) @ RZ(-50) @ RX(90), ["vintage_suitcase_02_bottom", "vintage_suitcase_02_top", "vintage_suitcase_02_handle", "vintage_suitcase_02_clasp"], recentre=False)
    for i in range(5):
        a = rnd.uniform(0, 360)
        mesh("cloth", [(x * 0.3, y * 0.24, 0.02 + 0.03 * math.sin(4 * x + a) * math.cos(3 * y)) for x in (-1, -0.5, 0, 0.5, 1) for y in (-1, -0.4, 0.3, 1)],
             [(4 * p + q, 4 * p + 4 + q, 4 * p + 5 + q, 4 * p + 1 + q) for p in range(4) for q in range(3)],
             T((rnd.gauss(0.1, 0.5), rnd.gauss(3.6, 0.4), 0.005)) @ RZ(a), M[rnd.choice(("curtain2", "sheet", "awningG", "curtain"))], smooth=True)
    place("metal_jerrycan", at(3.2, 16.2, 70, 0))
    place("baseball_bat", T((-2.3, 10.2, 0.03)) @ RZ(35) @ RX(90))
    place("rusted_wheel_rim_01", T((1.1, 16.4, 0.08)) @ RX(90))
    for x, y, a in ((-6.0, 11.3, 5), (6.15, 3.2, -100)):
        place("wooden_crate_02", at(x, y, a), ["wooden_crate_02_crate"])
    place("plastic_crate_02", at(5.9, 14.7, 20))
    for i in range(7):
        a = rnd.uniform(0, 360)
        box(T((rnd.uniform(-5.9, -4.8), rnd.uniform(8.2, 11.6), 0.155)) @ RZ(a), (-0.3, -0.22, 0), (0.3, 0.22, 0.008), M["card"])
    place("street_rat", at(5.2, 4.0, 200, 0.152) @ Matrix.Scale(1.7, 4))


def dress_alley(N, S, y0, y1):
    M = MATS
    z = 0.10
    n = lambda x, y, h: N @ Vector((x, y, h))
    s = lambda x, y, h: S @ Vector((x, y, h))
    # ductwork, conduits and meters
    duct([n(9.0, -0.42, 2.6), n(9.0, -0.42, 7.6), n(11.8, -0.42, 7.6)])
    duct([s(8.8, -0.36, 3.6), s(15.2, -0.36, 3.6)], 0.20)
    box(S, (15.0, -0.70, 3.32), (15.6, 0, 3.88), M["galv"], 0.01)
    for i in range(6):
        box(S @ T((15.62, -0.35, 3.40 + 0.08 * i)) @ RY(35), (-0.01, -0.3, -0.035), (0.01, 0.3, 0.035), M["frame"])
    for h, r in ((3.05, 0.022), (3.13, 0.022), (3.24, 0.035)):
        tube([n(0.3, -0.05, h), n(8.5, -0.05, h), n(8.5, -0.05, h + 5)], r, M["pole"])
    for i in range(3):
        F = N @ T((7.35 + 0.42 * i, -0.02, 1.35))
        box(F, (-0.15, -0.12, 0), (0.15, 0, 0.42), M["frame"], 0.012)
        cylinder(F @ T((0, -0.11, 0.27)) @ RX(90), 0.10, 0.06, M["lampoff"])
        tube([F @ Vector((0, -0.05, 0.42)), F @ Vector((0, -0.05, 1.70))], 0.018, M["pole"])
    for i in range(4):
        a, b = rnd.uniform(1, 16), rnd.uniform(1, 16)
        tube([s(a, -0.05, rnd.uniform(4, 6)), s(b, -0.05, rnd.uniform(4, 6))], 0.012, M["black"], sag=0.25)
    # posters, notices, paint
    for x, h, k in ((3.6, 1.7, 0), (4.15, 1.62, 1), (4.7, 1.75, 0)):
        poster(N @ T((x, -0.012, h)), k)
    for x, h, k in ((14.0, 1.6, 3), (14.5, 1.7, 2), (9.9, 1.6, 0)):
        poster(S @ T((x, -0.012, h)), k)
    text(S @ T((11.9, -0.012, 1.55)) @ RY(-6), "THEY DON'T\nSTAY DEAD", 0.46, M["spray"], depth=0.001)
    text(N @ T((1.6, -0.012, 1.5)) @ RY(5), "REPENT", 0.42, M["spray"], depth=0.001)
    # door extras: keypad, push bar, buzzer, threshold stains
    D = N @ T((5.9, 0, z))
    box(D, (0.72, -0.05, 1.15), (0.86, 0, 1.40), M["frame"], 0.01)
    box(D, (0.76, -0.056, 1.32), (0.82, -0.05, 1.35), M["beaconR"])
    for x in (-0.44, 0.44):
        for h in (0.25, 1.1, 1.95):
            box(D, (x - 0.02, -0.15, h), (x + 0.02, -0.12, h + 0.12), M["frame"], 0.004)
    box(D, (-0.42, -0.145, 0.06), (0.42, -0.13, 0.34), M["steel"], 0.004)
    decal("bloodsmear", *(D @ Vector((0.2, -1.4, 0)))[:2], z + 0.006, 1.0, 2.2, -20)
    decal("blood", -13.6, 13.4, z + 0.006, 1.2, 1.0)
    # barred window next to the door
    W = N @ T((2.2, 0, 1.3))
    box(W, (-0.7, 0.0, 0.95), (0.7, 0.02, 2.0), M["carglass"])
    for a, b in (((-0.76, -0.06, 0.89), (0.76, 0, 0.96)), ((-0.76, -0.06, 1.99), (0.76, 0, 2.06)), ((-0.76, -0.06, 0.89), (-0.69, 0, 2.06)), ((0.69, -0.06, 0.89), (0.76, 0, 2.06))):
        box(W, a, b, M["concrete"], 0.006)
    for i in range(9):
        tube([W @ Vector((-0.62 + 0.155 * i, -0.10, 0.9)), W @ Vector((-0.62 + 0.155 * i, -0.10, 2.05))], 0.010, M["rust"])
    # ground clutter
    for i in range(4):
        pallet(T((-11.9 + 0.03 * i, y1 - 0.72, z + 0.125 * i)) @ RZ(rnd.uniform(-3, 3)))
    pallet(T((-10.4, y1 - 0.22, z + 0.62)) @ RX(78))
    place("hand_truck", T((-19.4, y0 + 0.40, z)) @ RZ(170))
    place("wooden_ladder", T((-9.0, y0 + 0.55, z)) @ RZ(80))
    for x, a in ((-20.3, 0), (-20.72, 30)):
        place("propane_tank", T((x, y0 + 0.36, z)) @ RZ(a))
    for i, (x, h) in enumerate(((-14.6, 0), (-14.6, 0.26), (-14.1, 0))):
        place("plastic_crate_02", T((x, y0 + 0.42, z + h)) @ RZ(8 * i))
    place("wine_bottles_01", T((-14.35, y0 + 0.40, z + 0.51)) @ RZ(12) @ Matrix.Scale(0.6, 4))
    place("Television_01", T((-17.0, y0 + 0.42, z)) @ RZ(160))
    place("old_tyre", T((-12.6, y0 + 0.42, z + 0.12)) @ RX(90))
    place("old_tyre", T((-12.55, y0 + 0.45, z + 0.36)) @ RX(88))
    place("plastic_monobloc_chair_01", T((-18.4, y1 - 0.5, z)) @ RZ(25))
    place("street_rat", T((-15.9, 13.1, z + 0.002)) @ RZ(120) @ Matrix.Scale(1.7, 4))
    for _ in range(9):
        box(T((rnd.uniform(-21, -9), rnd.choice((rnd.uniform(y0 + 0.2, y0 + 1.0), rnd.uniform(y1 - 1.0, y1 - 0.2))), z + 0.004)) @ RZ(rnd.uniform(0, 360)), (-0.3, -0.22, 0), (0.3, 0.22, 0.008), M["card"])
    for k in range(8):
        x = -21 + 1.8 * k
        scatter("grit", x, y0 + 0.15, z, 0.8, 0.10, 220, 0.012, 0.012)
        scatter("grit", x, y1 - 0.15, z, 0.8, 0.10, 220, 0.012, 0.012)
        scatter("leaf", x, 13.8, z, 0.8, 0.8, 26, 0.020, tilt=18)
    scatter("shard", -14.0, 12.8, z, 0.5, 0.3, 160, 0.014, tilt=25)
    scatter("brickbit", -10.5, y0 + 0.4, z, 0.5, 0.2, 40, 0.045, 0.05, 25)
    grate(-15.4, 13.7, z, 0.6, 0.6)
    grate(-10.0, 13.8, z, 0.6, 0.6)
    for x, a in ((-20, 10), (-16, -20), (-11, 30)):
        crack(x, 13.8, a, 3.5, z)
    # washing line high up, catching the street light
    a, b = Vector((-13.2, y0, 6.9)), Vector((-13.8, y1, 7.0))
    tube([a, b], 0.006, M["black"], sag=0.12)
    for i, m in enumerate(("sheet", "curtain2", "sheet")):
        p = a.lerp(b, 0.25 + 0.25 * i)
        curtain(T((p.x, p.y, p.z - 0.10)) @ RZ(99), -0.36, 0.36, -1.0 - 0.15 * i, 0, m, 0)
