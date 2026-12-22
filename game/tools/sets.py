"""Architecture and fixtures shared by the city sets: tiled walls, tube lights, rails, ducts, vehicles."""
import math
import random

import bpy
import dressing as D
import kit
import vehicles as V
from interiors import DOORS, RX, RY, at, flat, lathe, mesh, moulding, pipe_run, polished, put, quad, stain, tube, wire
from kit import MATS, RZ, T, add, box, cylinder, lamp, new_mat, plain, rnd, text, textured
from mathutils import Matrix, Vector


def wet(name, col, rough=0.04, bump=0.25, scale=3.0, emit=0.0):
    """Standing water or worse: opaque, mirror-like, faintly rippled."""
    m, n = new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    scum = n.ramp(n.noise(pos, 1.4, 6), 0.50, 0.66)
    nor = n.new("ShaderNodeBump", {"Height": n.noise(pos, scale, 3), "Strength": bump, "Distance": 0.04}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(scum, (*col, 1), tuple(c * 2.6 + .012 for c in col) + (1,)), "Roughness": n.new("ShaderNodeMix", {0: scum, 2: rough, 3: 0.55}).outputs[0], "Normal": nor, "Emission Color": (*col, 1), "Emission Strength": emit}))



def glazed(name, col, w, h):
    """White glazed wall tiles in running bond: every tile a little different, some fallen off the mortar."""
    m, n = new_mat(name)
    g = n.new("ShaderNodeNewGeometry")
    p, nn = (n.new("ShaderNodeSeparateXYZ", {0: g.outputs[k]}).outputs for k in ("Position", "Normal"))
    side = n.math("GREATER_THAN", n.math("ABSOLUTE", nn[0]), n.math("ABSOLUTE", nn[1]))
    uv = n.new("ShaderNodeCombineXYZ", {0: n.new("ShaderNodeMix", {0: side, 2: p[0], 3: p[1]}).outputs[0], 1: p[2], 2: 0.0}).outputs[0]
    def bricks(a, b, mortar, smooth):
        return n.new("ShaderNodeTexBrick", {"Vector": uv, "Color1": a, "Color2": b, "Mortar": mortar, "Scale": 1.0, "Mortar Size": .0045, "Mortar Smooth": smooth, "Brick Width": w, "Row Height": h})
    t = bricks((0, 0, 0, 1), (1, 1, 1, 1), (.5, .5, .5, 1), .1)
    rnd_, joint = n.new("ShaderNodeSeparateColor", {0: t.outputs[0]}).outputs[0], t.outputs[1]
    gone = n.math("MULTIPLY", n.math("GREATER_THAN", n.math("ADD", n.math("MULTIPLY", rnd_, .35), n.ramp(n.noise(uv, .9, 3), .50, .72)), .98), n.math("LESS_THAN", joint, .5))
    bare = n.math("MAXIMUM", joint, gone)
    tint = n.mix(rnd_, (*col, 1), tuple(c * k for c, k in zip(col, (.70, .72, .66))) + (1,))
    crack = n.ramp(n.new("ShaderNodeTexVoronoi", {"Vector": uv, "Scale": 5.0}, feature="DISTANCE_TO_EDGE").outputs[0], .012, .004)
    tint = n.mix(n.math("MULTIPLY", crack, n.math("GREATER_THAN", rnd_, .62)), tint, (.05, .045, .035, 1))
    mort = n.mix(n.noise(uv, 14, 4), (.050, .044, .034, 1), (.16, .145, .115, 1))
    nor = n.new("ShaderNodeBump", {"Height": n.math("SUBTRACT", n.math("MULTIPLY", rnd_, .25), bare), "Strength": .55, "Distance": .006}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(bare, tint, mort), "Roughness": n.new("ShaderNodeMix", {0: bare, 2: .16, 3: .9}).outputs[0], "Normal": nor}))


def materials():
    textured("tilewhite", "long_white_tiles", 1.6, (0.52, 0.54, 0.48)), glazed("tilesq", (0.40, 0.41, 0.35), 0.20, 0.10), textured("tiledirty", "dirty_tiles", 1.8, (0.55, 0.55, 0.50))
    textured("lino", "old_linoleum_flooring_01", 2.4, (0.50, 0.50, 0.44)), textured("linobrown", "linoleum_brown", 2.2, (0.50, 0.46, 0.40)), textured("bluetile", "blue_floor_tiles_01", 1.6, (0.45, 0.5, 0.5))
    textured("paintgreen", "peeling_painted_wall", 2.4, (0.44, 0.54, 0.46)), textured("paintcream", "worn_mossy_plasterwall", 2.6, (0.56, 0.54, 0.44)), textured("mossbrick", "mossy_brick", 2.0, (0.42, 0.42, 0.36)), textured("wornbrick", "worn_brick_wall", 2.0, (0.42, 0.36, 0.32))
    textured("garagefloor", "garage_floor", 4.0, (0.50, 0.50, 0.48), wet=0.8, world=True), textured("crackfloor", "cracked_concrete", 3.0, (0.48, 0.47, 0.44), wet=0.5, world=True), textured("concgrey", "concrete_wall_004", 3.0, (0.46, 0.46, 0.43)), textured("concmoss", "concrete_moss", 2.4, (0.44, 0.45, 0.38))
    textured("platform", "terrazzo_tiles", 2.0, (0.40, 0.39, 0.36), wet=0.4, world=True), textured("sewerfloor", "concrete_moss", 2.6, (0.40, 0.40, 0.34), wet=0.9, world=True), textured("labfloor", "concrete_floor_painted", 3.0, (0.42, 0.46, 0.46), wet=0.7, world=True)
    textured("leafground", "leaves_forest_ground", 2.4, (0.42, 0.38, 0.32), wet=0.5, world=True), textured("mud", "brown_mud_leaves_01", 2.4, (0.40, 0.35, 0.29), wet=0.8, world=True), textured("path", "park_dirt", 2.6, (0.46, 0.43, 0.38), wet=0.8, world=True), textured("ballast", "rubble", 2.2, (0.34, 0.32, 0.30), world=True)
    textured("gridrust", "metal_grate_rusty", 0.9, (0.6, 0.55, 0.5)), textured("rustpaint", "rusty_painted_metal", 1.6, (0.46, 0.52, 0.48)), textured("rustgreen", "green_metal_rust", 1.6, (0.55, 0.60, 0.50)), textured("stonecarved", "concrete_moss", 1.4, (0.55, 0.54, 0.48))
    polished("panelwhite", "plastered_wall_04", 2.2, (0.50, 0.53, 0.50), (0.25, 0.6), 0.2), polished("stainless", "metal_plate_02", 1.6, (0.62, 0.64, 0.64), (0.22, 0.5), 0.1), polished("trainskin", "blue_metal_plate", 2.0, (0.62, 0.62, 0.58), (0.22, 0.5), 0.3)
    for name, c, e in (("tubelight", (0.80, 0.95, 0.86), 11), ("tubedim", (0.70, 0.95, 0.80), 2.2), ("sodiumglow", (1, 0.60, 0.26), 26), ("winlit", (1, 0.55, 0.22), 2.2), ("tankglow", (0.10, 0.85, 0.45), 1.5), ("led", (1, 0.40, 0.05), 1.5), ("cyanled", (0.15, 0.9, 1), 4.0), ("headlight", (1, 0.85, 0.62), 16), ("taillight", (0.8, 0.015, 0.01), 3.0)):
        plain(name, c, 0.4, emit=e)
    plain("busstripe", (.03, .12, .13), .4), plain("tubeoff", (0.32, 0.34, 0.32), 0.3), plain("seatblue", (0.035, 0.065, 0.13), 0.55), plain("seatorange", (0.26, 0.09, 0.02), 0.5), plain("yellowline", (0.36, 0.25, 0.03), 0.6), plain("railsteel", (0.20, 0.19, 0.18), 0.35, 1.0), plain("trackwood", (0.035, 0.028, 0.022), 0.9)
    plain("chainsteel", (0.30, 0.29, 0.27), 0.4, 1.0), plain("wreath", (0.02, 0.045, 0.018), 0.85), plain("petalR", (0.22, 0.012, 0.014), 0.7), plain("petalW", (0.42, 0.40, 0.33), 0.7), plain("earth", (0.030, 0.021, 0.014), 0.95), plain("bark", (0.030, 0.026, 0.022), 0.95)
    stain("slimestain", (0.05, 0.10, 0.012), 0.10, 0.80, 1.4, 0.9, 3.0), stain("oilspill", (0.006, 0.006, 0.008), 0.04, 0.78, 1.0, 0.85, 2.0)
    wet("watersewer", (0.012, 0.022, 0.011)), wet("waterflood", (0.010, 0.012, 0.012), 0.03, 0.12, 2.0), wet("slime", (0.030, 0.050, 0.012), 0.10, 0.6, 6.0)
    m, n = new_mat("tankglass")
    fres = n.new("ShaderNodeFresnel", {"IOR": 1.45}).outputs[0]
    n.surface(n.new("ShaderNodeMixShader", {0: n.math("ADD", fres, 0.03), 1: n.new("ShaderNodeBsdfTransparent", {"Color": (0.62, 0.90, 0.72, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfGlossy", {"Roughness": 0.08}).outputs[0]}))
    m, n = new_mat("dirtyglass")                                             # carriage and ward windows
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    g = n.math("ADD", 0.16, n.math("MULTIPLY", n.ramp(n.noise(pos, 3.2, 6), 0.42, 0.72), 0.55))
    n.surface(n.new("ShaderNodeMixShader", {0: g, 1: n.new("ShaderNodeBsdfTransparent", {"Color": (0.72, 0.78, 0.74, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfPrincipled", {"Base Color": (0.055, 0.052, 0.042, 1), "Roughness": 0.22}).outputs[0]}))


def road_materials():
    """Extra materials the vehicles expect."""
    own = dict(MATS)
    D.materials(), kit.paint_mat()
    MATS.update(own)
    MATS["plank"] = MATS["bench"]
    for nme, c, r_, me in (("carglass", (.008, .010, .012), .06, 0), ("frame", (.045, .045, .05), .35, .8), ("plate", (.40, .40, .33), .5, 0), ("busstripe", (.03, .12, .13), .4, 0), ("spoke", (.2, .2, .2), .4, 1), ("tape", (.42, .29, .02), .5, 0)):
        plain(nme, c, r_, me)


car = V.sedan


# ---------------------------------------------------------------- walls
def slab(F, L, H, lower, upper=None, split=1.35, gaps=(), band=None, base="concbase"):
    """Two-tone wall. gaps: (centre, width, height, kind, *options); kind is a DOORS key, 'open' or a callable."""
    x = 0.0

    def run(a, b, z0=0.0, z1=H):
        s = min(max(split, z0), z1) if upper else z1
        if s > z0:
            box(F, (a, 0, z0), (b, 0.16, s), MATS[lower])
        if upper and z1 > s:
            box(F, (a, 0.012, s), (b, 0.16, z1), MATS[upper])
        if band and z0 < split < z1:
            box(F, (a, -0.012, split - 0.05), (b, 0.02, split + 0.05), MATS[band], 0.004)
        if base and z0 == 0:
            box(F, (a, -0.02, 0), (b, 0.01, 0.12), MATS[base], 0.004)
    for g in [*sorted(gaps, key=lambda q: q[0]), None]:
        e = g[0] - g[1] / 2 if g else L
        if e > x:
            run(x, e)
        if not g:
            break
        c, w, gh, kind, *opt = g
        run(c - w / 2, c + w / 2, gh)
        (DOORS[kind] if isinstance(kind, str) else kind)(F @ T((c, 0, 0)), w, gh, *opt)
        x = c + w / 2


def door_open(F, w, h, depth=2.0, mat="black"):
    """Dark opening with a short stretch of passage."""
    box(F, (-w / 2, depth, 0), (w / 2, depth + .05, h), MATS["black"])
    for x in (-w / 2 - .05, w / 2):
        box(F, (x, 0, 0), (x + .05, depth, h), MATS[mat])
    box(F, (-w / 2, 0, h), (w / 2, depth, h + .05), MATS[mat]), box(F, (-w / 2, 0, -.05), (w / 2, depth, 0), MATS[mat])


def door_swing(F, w, h, mat="rustpaint", chained=False, ajar=0):
    """Pair of ward doors with round windows and kick plates."""
    for s in (-1, 1):
        box(F, (s * (w / 2 + .04) - .05, -.03, 0), (s * (w / 2 + .04) + .05, .12, h + .05), MATS["stainless"], .006)
        G = F @ T((s * w / 2, .05, 0)) @ RZ(s * ajar * (1 if s > 0 else .5)) @ T((-s * w / 2, 0, 0))
        a, b = (0.004, w / 2) if s > 0 else (-w / 2, -0.004)
        box(G, (a, -.022, .01), (b, .022, h), MATS[mat], .004), box(G, (a + .03, -.028, .03), (b - .03, -.02, .36), MATS["stainless"], .002)
        c = (a + b) / 2
        cylinder(G @ T((c, -.020, 1.50)) @ RX(90), .17, .012, MATS["stainless"], n=32), cylinder(G @ T((c, -.030, 1.50)) @ RX(90), .14, .006, MATS["pane"], n=32)
        tube([G @ Vector((s * .10, -.02, .92)), G @ Vector((s * .10, -.075, .94)), G @ Vector((s * .10, -.075, 1.22)), G @ Vector((s * .10, -.02, 1.24))], .012, MATS["stainless"])
    box(F, (-w / 2, -.03, h), (w / 2, .12, h + .08), MATS["stainless"], .006)
    if ajar:
        door_open(F, w, h, .9)
    if chained:
        for k in range(3):
            chain(F @ Vector((-.10, -.085, .98 + k * .07)), F @ Vector((.10, -.085, 1.02 + k * .06)), .06)
        box(F, (-.035, -.14, .84), (.035, -.10, .92), MATS["brass"], .008)


def door_grille(F, w, h, mat="iron", chained=True):
    n = int(w / .11)
    for i in range(n + 1):
        cylinder(F @ T((-w / 2 + i * w / n, 0, 0)), .010, h, MATS[mat], n=8)
    for z in (.08, h * .5, h - .06):
        box(F, (-w / 2, -.018, z - .02), (w / 2, .018, z + .02), MATS[mat], .003)
    box(F, (-w / 2, 1.6, 0), (w / 2, 1.65, h), MATS["black"])
    if chained:
        for k in range(3):
            chain(F @ Vector((-.16, -.03, 1.0 + k * .08)), F @ Vector((.16, -.03, 1.05 + k * .05)), .09)
        box(F, (-.04, -.09, .80), (.04, -.05, .89), MATS["brass"], .008)


DOORS.update(swing=door_swing, open=door_open, grille=door_grille)


def chain(a, b, sag=.1, r=.011):
    a, b = Vector(a), Vector(b)
    n = max(3, int((b - a).length * 1.12 / (r * 3.1)))
    for i in range(n):
        t = (i + .5) / n
        p = a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t)))
        d = (b - a).normalized() - Vector((0, 0, sag * 4 * (1 - 2 * t) / max(.01, (b - a).length)))
        M = T(p) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4() @ RZ(90 * (i % 2))
        tube([M @ Vector((r * math.cos(k * 1.0472), 0, r * 1.9 * math.sin(k * 1.0472))) for k in range(7)], r * .28, MATS["chainsteel"])


# ---------------------------------------------------------------- lights and ceilings
def tube_light(M, L=1.2, lit=1.0, color=(0.78, 0.95, 0.84), hang=0.0, loose=0.0, energy=34):
    """Twin fluorescent batten under M (ceiling point), long along x; `loose` lets one end hang down."""
    G = M @ T((0, 0, -hang))
    if loose:
        G = G @ T((-L / 2, 0, 0)) @ RY(loose) @ T((L / 2, 0, 0))
        tube([M @ Vector((L * .4, .03, 0)), G @ Vector((L * .42, .03, -.02))], .005, MATS["black"])
    elif hang:
        for x in (-L * .4, L * .4):
            tube([M @ Vector((x, 0, 0)), G @ Vector((x, 0, 0))], .004, MATS["iron"])
    box(G, (-L / 2, -.09, -.05), (L / 2, .09, 0), MATS["white2"], .008)
    for y in (-.045, .045):
        cylinder(G @ T((-L / 2 + .03, y, -.075)) @ RY(90), .015, L - .06, MATS["tubelight" if lit > .5 else "tubedim" if lit > 0 else "tubeoff"], n=12)
    if lit > 0:
        p = G @ Vector((0, 0, -.12))
        o = lamp("AREA", p, energy * lit * 2.2, color, L, aim=p - Vector((0, 0, 1)))
        o.data.shape, o.data.size_y = "RECTANGLE", .16
        lamp("POINT", p - Vector((0, 0, .12)), energy * lit * .35, color, .15)


def tile_ceiling(x0, z0, x1, z1, h, missing=.10, drooping=.07, mat="ceil", keep=()):
    """Suspended 0.6 m ceiling: lost panels show the void, soaked ones sag out of the grid."""
    box(Matrix(), (x0, -z1, h + .55), (x1, -z0, h + .6), MATS["hole"])
    nx, nz = round((x1 - x0) / .6), round((z1 - z0) / .6)
    w, d = (x1 - x0) / nx, (z1 - z0) / nz
    for i in range(nx + 1):
        box(at(x0 + i * w, (z0 + z1) / 2, h), (-.012, -(z1 - z0) / 2, -.004), (.012, (z1 - z0) / 2, .02), MATS["white2"])
    for j in range(nz + 1):
        box(at((x0 + x1) / 2, z0 + j * d, h), (-(x1 - x0) / 2, -.012, -.004), ((x1 - x0) / 2, .012, .02), MATS["white2"])
    for i in range(nx):
        for j in range(nz):
            c, q = at(x0 + (i + .5) * w, z0 + (j + .5) * d, h + .004), rnd.random()
            if q < missing:
                if rnd.random() < .4:
                    x, z = x0 + (i + .5) * w, z0 + (j + .5) * d
                    wire([(x, h + .3, z), (x + .06, h - .1, z + .03), (x + rnd.uniform(-.1, .1), h - rnd.uniform(.3, .9), z)], .006)
                continue
            if q < missing + drooping:
                c = c @ T((-w / 2, 0, 0)) @ RY(rnd.uniform(12, 62)) @ T((w / 2, 0, 0))
            box(c, (-w / 2 + .013, -d / 2 + .013, 0), (w / 2 - .013, d / 2 - .013, .016), MATS[mat if rnd.random() < .7 else "ceilwet"])
    pipe_run([(x0 + .5, h + .3, (z0 + z1) / 2 + .4), (x1 - .5, h + .3, (z0 + z1) / 2 + .4)], .09)
    box(at((x0 + x1) / 2, (z0 + z1) / 2 - .5, h + .2), (-(x1 - x0) / 2 + .2, -.2, 0), ((x1 - x0) / 2 - .2, .2, .26), MATS["ironplate"])


def beacon(M, energy=40, color=(1, 0.03, 0.02), mat="redglow"):
    cylinder(M, .055, .025, MATS["iron"], n=20), cylinder(M @ T((0, 0, .025)), .042, .085, MATS[mat], .034, 20)
    lamp("POINT", M @ Vector((0, 0, .16)), energy, color, .05)


def caged_bulb(M, energy=20, lit=True, color=(1, .70, .38)):
    """Bulkhead lamp; M's +z points into the room."""
    cylinder(M, .075, .035, MATS["iron"], n=20)
    lathe(M @ T((0, 0, .035)), [(0, .10), (.03, .095), (.05, .06), (.052, 0)], MATS["bulb" if lit else "opaloff"], 18)
    for a in range(4):
        c, s = math.cos(a * .785), math.sin(a * .785)
        tube([M @ Vector((-.068 * c, -.068 * s, .03)), M @ Vector((-.055 * c, -.055 * s, .11)), M @ Vector((0, 0, .15)), M @ Vector((.055 * c, .055 * s, .11)), M @ Vector((.068 * c, .068 * s, .03))], .003, MATS["iron"])
    if lit:
        lamp("POINT", M @ Vector((0, 0, .24)), energy, color, .06)


def rail(points, h=1.02, mat="rustpaint", r=.021, posts=1.3):
    """Tubular guard rail along floor points (x, y, z)."""
    P = [at(p[0], p[2], p[1]).translation for p in points]
    up = Vector((0, 0, 1))
    for z in (h, h * .52):
        tube([p + up * z for p in P], r, MATS[mat])
    for a, b in zip(P, P[1:]):
        n = max(1, round((b - a).length / posts))
        for i in range(n + 1):
            p = a.lerp(b, i / n)
            tube([p, p + up * h], r, MATS[mat]), cylinder(T(p), .05, .012, MATS[mat], n=12)


def valve(M, r=.16, mat="enamelred"):
    """Hand wheel facing M's -y."""
    G = M @ RX(90)
    tube([G @ Vector((r * math.cos(i * .2618), r * math.sin(i * .2618), 0)) for i in range(25)], .013, MATS[mat])
    for i in range(5):
        tube([G @ Vector((0, 0, 0)), G @ Vector((r * math.cos(i * 1.2566), r * math.sin(i * 1.2566), 0))], .009, MATS[mat])
    cylinder(G @ T((0, 0, -.12)), .018, .16, MATS["railsteel"], n=12), cylinder(G @ T((0, 0, -.015)), .03, .04, MATS[mat], n=16)


def screen(M, name, w=.36, h=.27, energy=5, color=(.3, 1, .7), body=True):
    """Bulky CRT monitor; the picture faces M's -y."""
    if body:
        box(M, (-w / 2 - .04, 0, 0), (w / 2 + .04, .10, h + .08), MATS["plastic"], .012), box(M, (-w / 2 + .01, .10, .03), (w / 2 - .01, .34, h + .02), MATS["plastic"], .03)
    quad(M @ T((0, -.004, h / 2 + .04)), w, h, name)
    if energy:
        lamp("POINT", M @ Vector((0, -.25, h / 2 + .04)), energy, color, .1)


def seats(M, n=4, mat="seatblue"):
    """Row of moulded waiting-room seats on a beam, facing M's -y."""
    tube([M @ Vector((-n * .29, 0, .36)), M @ Vector((n * .29, 0, .36))], .025, MATS["iron"])
    for s in (-1, 1):
        x = s * (n * .29 - .25)
        tube([M @ Vector((x, 0, .36)), M @ Vector((x, 0, .03))], .02, MATS["iron"]), box(M @ T((x, 0, 0)), (-.03, -.27, 0), (.03, .27, .03), MATS["iron"], .006)
    for i in range(n):
        G = M @ T(((i - (n - 1) / 2) * .57, 0, .40))
        v, k = [], 8
        prof = [(-.24, .02), (-.20, .035), (-.05, .01), (.10, .005), (.17, .03), (.20, .12), (.235, .30), (.26, .43), (.265, .45)]
        for j, (y, z) in enumerate(prof):
            for a in range(k + 1):
                u = a / k * 2 - 1
                v.append((u * .25 * (1 - .12 * (j > 6)), y - .03 * u * u * (j > 4), z + .035 * u * u * (j < 5)))
        o = mesh("seat", v, [(j * (k + 1) + a, j * (k + 1) + a + 1, (j + 1) * (k + 1) + a + 1, (j + 1) * (k + 1) + a) for j in range(len(prof) - 1) for a in range(k)], G, MATS[mat], True)
        o.modifiers.new("t", "SOLIDIFY").thickness = .012


def bare_tree(x, z, h=7.0, seed=0, lean=.12):
    """Leafless tree grown branch by branch."""
    r = random.Random(seed)

    def grow(p, d, L, rad, depth):
        pts, n = [p], 5
        for i in range(n):
            d = (d + Vector((r.gauss(0, .16), r.gauss(0, .16), r.gauss(.03, .10)))).normalized()
            p = p + d * (L / n)
            pts.append(p)
        tapered(pts, rad, rad * .62)
        if depth == 0:
            return
        for _ in range(3 if depth > 1 else 2):
            a = Vector((r.gauss(0, 1), r.gauss(0, 1), r.uniform(-.1, .7))).normalized()
            grow(pts[r.choice((3, 4, 5))], (d * .75 + a * .8).normalized(), L * r.uniform(.55, .82), rad * r.uniform(.42, .60), depth - 1)
    b = at(x, z).translation
    for k in range(6):                                                       # root flare
        a = k * 1.047 + r.uniform(-.3, .3)
        tapered([b + Vector((0, 0, .5)), b + Vector((.16 * math.cos(a), .16 * math.sin(a), .22)), b + Vector((.55 * math.cos(a), .55 * math.sin(a), -.03))], h * .018, h * .006)
    grow(b - Vector((0, 0, .1)), Vector((r.gauss(0, lean), r.gauss(0, lean), 1)).normalized(), h * .42, h * .030, 4)


def tapered(pts, r0, r1, mat="bark"):
    c = bpy.data.curves.new("branch", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution = "3D", 1.0, 1
    s = c.splines.new("POLY")
    s.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        s.points[i].co, s.points[i].radius = (*p, 1), r0 + (r1 - r0) * i / (len(pts) - 1)
    return add("branch", c, Matrix(), MATS[mat])


def parking_line(x0, z0, x1, z1, w=.10, mat="roadpaint"):
    L = math.hypot(x1 - x0, z1 - z0)
    o = flat((x0 + x1) / 2, (z0 + z1) / 2, .004, L, w, mat, -math.degrees(math.atan2(z1 - z0, x1 - x0)))
    o.visible_shadow = False
