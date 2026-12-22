"""Traces of the outbreak: victims, blood trails, wall writing, collapse, barricades, abandoned belongings."""
import json
import math

import bpy
from mathutils import Matrix, Vector, noise

import interiors as I
import kit
from interiors import RX, RY, S, at, debris, drape, flat, library, papers, put, quad, tube, wire
from kit import MATS, RZ, T, add, box, cylinder, lamp, loft, mesh, new_mat, plain, rnd

BODIES = {}
WETMARKS = ("hand", "spatter", "drag", "steps", "w_dont", "w_help", "w_they", "w_sorry", "w_let", "w_ran")


# ---------------------------------------------------------------- materials
def materials():
    for f in I.PRINTS.glob("*.png"):
        m, n = new_mat("mk_" + f.stem)
        im = n.new("ShaderNodeTexImage", {"Vector": n.new("ShaderNodeTexCoord").outputs["UV"]}, image=bpy.data.images.load(str(f), check_existing=True), extension="CLIP")
        wet = f.stem.startswith(WETMARKS)
        b = n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(1.0, im.outputs[0], (0.62, 0.55, 0.55, 1) if wet else (0.8, 0.8, 0.8, 1), "MULTIPLY"), "Roughness": 0.22 if wet else 0.7})
        n.surface(n.new("ShaderNodeMixShader", {0: im.outputs[1], 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: b.outputs[0]}))
    m, n = new_mat("corpse")
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    c = n.new("ShaderNodeVertexColor", layer_name="Col").outputs[0]
    c = n.mix(1.0, c, (0.42, 0.40, 0.38, 1), "MULTIPLY")
    c = n.mix(n.math("MULTIPLY", n.ramp(n.noise(pos, 7, 8), 0.45, 0.66), 0.7), c, (0.018, 0.014, 0.010, 1))
    fold = n.noise(n.new("ShaderNodeVectorMath", {0: pos, 1: (1, 1, 0.45)}, operation="MULTIPLY").outputs[0], 16, 3)
    h = n.math("ADD", n.math("MULTIPLY", n.math("ABSOLUTE", n.math("SUBTRACT", fold, 0.5)), 2.4), n.math("MULTIPLY", n.noise(pos, 130, 3), 0.12))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": 0.72, "Normal": n.new("ShaderNodeBump", {"Height": h, "Strength": 0.9, "Distance": 0.022}).outputs[0]}))
    m, n = new_mat("bodybag")
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    h = n.math("ABSOLUTE", n.math("SUBTRACT", n.noise(n.new("ShaderNodeVectorMath", {0: pos, 1: (1, .5, 1)}, operation="MULTIPLY").outputs[0], 9, 4), 0.5))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": (0.016, 0.016, 0.018, 1), "Roughness": 0.38, "Normal": n.new("ShaderNodeBump", {"Height": h, "Strength": 1.0, "Distance": 0.06}).outputs[0]}))
    m, n = new_mat("shaft")                                                 # dust hanging in a beam of light
    uv = n.new("ShaderNodeTexCoord").outputs["UV"]
    v = n.new("ShaderNodeSeparateXYZ", {0: uv}).outputs[1]
    face = n.new("ShaderNodeLayerWeight", {"Blend": 0.5}).outputs["Facing"]
    k = n.math("MULTIPLY", n.math("POWER", n.math("SUBTRACT", 1.0, face, True), 3.0), n.math("MULTIPLY", n.math("POWER", n.math("SUBTRACT", 1.0, v), 1.5), n.ramp(v, 0.02, 0.35)))
    k = n.math("MULTIPLY", k, n.math("ADD", 0.5, n.noise(n.new("ShaderNodeNewGeometry").outputs["Position"], 1.6, 4)))
    col = n.new("ShaderNodeObjectInfo").outputs["Color"]
    n.surface(n.new("ShaderNodeAddShader", {0: n.new("ShaderNodeEmission", {"Color": col, "Strength": n.math("MULTIPLY", k, n.new("ShaderNodeObjectInfo").outputs["Alpha"])}).outputs[0], 1: n.new("ShaderNodeBsdfTransparent").outputs[0]}))
    plain("hole", (0.004, 0.004, 0.004), 0.95), plain("casing", (0.48, 0.30, 0.10), 0.32, 1.0), plain("wax", (0.50, 0.44, 0.32), 0.45), plain("lath", (0.10, 0.068, 0.040), 0.9)
    plain("tubing", (0.34, 0.35, 0.34), 0.38, 0.9), plain("mattress", (0.30, 0.31, 0.29), 0.8), plain("plastic", (0.34, 0.36, 0.35), 0.35), plain("tag", (0.36, 0.05, 0.03), 0.6)
    for k, c in (("clothA", (0.13, 0.05, 0.045)), ("clothB", (0.05, 0.07, 0.11)), ("clothC", (0.17, 0.15, 0.11)), ("clothD", (0.05, 0.075, 0.055)), ("linen", (0.15, 0.142, 0.118))):
        drape(k, c)
    I.stain("ash", (0.05, 0.045, 0.04), 0.95, 0.95, 1.0, 0.7, 3.0)
    try:
        BODIES.update(json.loads((kit.ASSETS / "bodies.json").read_text())) if not BODIES else None
    except FileNotFoundError:
        raise SystemExit("bodies.json is missing: cd game/web && node scripts/bodies.mjs <asset_dir>/bodies.json")


# ---------------------------------------------------------------- marks
def mark(M, name, w, tilt=0.0, off=0.006):
    """A decal on a wall frame, `w` metres wide."""
    im = bpy.data.images.load(str(I.PRINTS / f"{name}.png"), check_existing=True)
    o = quad(M @ T((0, -off, 0)) @ RY(tilt), w, w * im.size[1] / im.size[0], "mk_" + name)
    o.visible_shadow = False
    return o


_lift = [0.004]


def trace(x, z, name, w, rot=0.0, y=0.0, length=None):
    """A decal on the floor; its top edge points away from the viewer at rot 0."""
    im = bpy.data.images.load(str(I.PRINTS / f"{name}.png"), check_existing=True)
    _lift[0] = 0.004 + (_lift[0] - 0.004 + 0.0004) % 0.006
    o = flat(x, z, y + _lift[0], w, length or w * im.size[1] / im.size[0], "mk_" + name, rot)
    o.visible_shadow = False
    return o


def picture(M, name, w, tilt=0.0, curl=0.012):
    """A printed JPG pinned to a wall frame."""
    im = bpy.data.images.load(str(I.PRINTS / f"{name}.jpg"), check_existing=True)
    return quad(M @ T((0, -0.008, 0)) @ RY(tilt), w, w * im.size[1] / im.size[0], name, seg=5 if curl else 1, bend=curl)


def bullets(F, x, z, n, sx=0.4, sz=0.25):
    for _ in range(n):
        P = F @ T((rnd.gauss(x, sx), -0.004, rnd.gauss(z, sz)))
        r = rnd.uniform(0.010, 0.017)
        o = quad(P, r * 9, r * 9, "chip")
        o.visible_shadow = False
        cylinder(P @ RX(90), r, 0.004, MATS["hole"], n=9)


def casings(x, z, n, spread=0.3, y=0.0):
    for _ in range(n):
        cylinder(at(rnd.gauss(x, spread), rnd.gauss(z, spread), y + 0.006, rnd.uniform(0, 360)) @ RX(90), 0.0055, 0.024, MATS["casing"], n=8)


# ---------------------------------------------------------------- the dead
def corpse(key, x, z, rot=0.0, y=0.0, pool=0.0):
    """Victim baked by web/scripts/bodies.mjs, e.g. sit_cop, prone_medic."""
    me = bpy.data.meshes.get("bd_" + key)
    if not me:
        d = BODIES[key]
        p = d["pos"]
        me = bpy.data.meshes.new("bd_" + key)
        me.from_pydata([(p[i], -p[i + 2], p[i + 1]) for i in range(0, len(p), 3)], [], [tuple(d["idx"][i:i + 3]) for i in range(0, len(d["idx"]), 3)])
        c = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        for i in range(len(p) // 3):
            c.data[i].color = (*d["col"][3 * i:3 * i + 3], 1)
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        me.materials.append(MATS["corpse"])
    o = bpy.data.objects.new(key, me)
    o.matrix_world = at(x, z, y, rot)
    bpy.context.scene.collection.objects.link(o)
    if pool:
        flat(x + rnd.uniform(-.1, .1), z + rnd.uniform(-.1, .1), y + 0.007, pool, pool * 0.85, "blood", rot + 20)
    return o


def body_bag(x, z, rot=0.0, y=0.0, tag=True):
    F = at(x, z, y, rot)
    prof = lambda w, h: [(0, 0), (w, 0), (w * 1.04, h * 0.35), (w * 0.72, h * 0.85), (0, h)]
    loft(F, [(yy, prof(w * rnd.uniform(.95, 1.05), h * rnd.uniform(.92, 1.08))) for yy, w, h in ((-0.98, 0.10, 0.07), (-0.94, 0.18, 0.20), (-0.72, 0.17, 0.17), (-0.45, 0.25, 0.24), (-0.1, 0.25, 0.25), (0.15, 0.23, 0.21), (0.5, 0.18, 0.16), (0.85, 0.15, 0.20), (0.98, 0.09, 0.09))], MATS["bodybag"])
    tube([F @ Vector((0.03 * math.sin(3 * yy), yy, h + 0.012)) for yy, h in ((-0.7, 0.17), (-0.45, 0.235), (-0.1, 0.245), (0.15, 0.205), (0.5, 0.157))], 0.005, MATS["steel"])
    if tag:
        box(F @ T((0.12, 0.8, 0.19)) @ RZ(rnd.uniform(0, 60)), (-0.05, -0.028, 0), (0.05, 0.028, 0.003), MATS["tag" if rnd.random() < .5 else "paper"])


# ---------------------------------------------------------------- ruin
def drop(name, x, z, rot=0.0, tilt=(0, 0), y=0.0, s=1.0, sink=0.0, **kw):
    """Asset knocked over: tilted by (about x, about y) degrees and rested on the floor by its lowest corner."""
    only, skip = kw.get("only"), kw.get("skip", ())
    objs = [(o, w) for o, w in library(name) if (not only or any(k in o.name for k in ([only] if isinstance(only, str) else only))) and not any(k in o.name for k in skip)]
    p = [w @ Vector(c) for o, w in objs for c in o.bound_box]
    lo, hi = (Vector([f(q[i] for q in p) for i in range(3)]) for f in (min, max))
    piv = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z))
    R = at(0, 0, 0, rot) @ RX(tilt[0]) @ RY(tilt[1])
    pts = [R @ S(s) @ T(-piv) @ (w @ v.co) for o, w in objs for v in list(o.data.vertices)[::max(1, len(o.data.vertices) // 400)]]
    low = min(q.z for q in pts)
    cx, cy = (sum(f(q[i] for q in pts) for f in (min, max)) / 2 for i in (0, 1))
    return put(name, at(x, z, y - low - sink) @ T((-cx, -cy, 0)) @ R, s=s, **kw)


def ragged(M, w, h, holes, mat, thick=0.02, cell=0.07, seed=0):
    """Sheet in M's XZ plane (like quad) with torn openings: holes are (x, z, rx, rz) from its centre."""
    nx, nz = max(2, round(w / cell)), max(2, round(h / cell))
    r = kit.random.Random(seed) if hasattr(kit, "random") else rnd
    pt = lambda i, j: ((i / nx - .5) * w + (r.uniform(-.3, .3) * cell if 0 < i < nx else 0), 0, (j / nz - .5) * h + (r.uniform(-.3, .3) * cell if 0 < j < nz else 0))
    v = [pt(i, j) for i in range(nx + 1) for j in range(nz + 1)]

    def inside(x, z):
        for hx, hz, rx, rz in holes:
            a = math.atan2(z - hz, x - hx)
            wob = 1 + 0.16 * math.sin(3 * a + hx) + 0.11 * math.sin(7 * a + 2 * hz) + 0.08 * math.sin(13 * a)
            if ((x - hx) / rx) ** 2 + ((z - hz) / rz) ** 2 < wob:
                return True
        return False
    f = []
    for i in range(nx):
        for j in range(nz):
            a, b, c, d = i * (nz + 1) + j, (i + 1) * (nz + 1) + j, (i + 1) * (nz + 1) + j + 1, i * (nz + 1) + j + 1
            for t in ((a, b, c), (a, c, d)):
                if not inside(sum(v[k][0] for k in t) / 3, sum(v[k][2] for k in t) / 3):
                    f.append(t)
    o = mesh("ragged", v, f, M, MATS[mat])
    m = o.modifiers.new("t", "SOLIDIFY")
    m.thickness, m.offset = thick, -1
    return o


def torn_ceiling(x0, z0, x1, z1, h, mat, holes):
    """Plaster ceiling with fallen-in patches (x, z, rx, rz): joists, laths and dangling cable show in the gap."""
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
    ragged(at(cx, cz, h) @ RX(90), x1 - x0, z1 - z0, [(x - cx, z - cz, rx, rz) for x, z, rx, rz in holes], mat, 0.03, 0.08)
    box(Matrix(), (x0, -z1, h + 0.42), (x1, -z0, h + 0.46), MATS["hole"])
    for x, z, rx, rz in holes:
        k = x - rx * 1.4
        while k < x + rx * 1.4:                                              # joists
            box(at(k, z, h + 0.05), (-0.03, -rz * 1.5, 0), (0.03, rz * 1.5, 0.2), MATS["lath"], 0.004)
            k += 0.42
        for _ in range(int(16 * rx)):                                        # snapped laths around the edge
            a, L = rnd.uniform(0, 6.283), rnd.uniform(0.18, 0.55)
            box(at(x + rx * .97 * math.cos(a), z + rz * .97 * math.sin(a), h - 0.01, rnd.uniform(-8, 8) + (90 if rnd.random() < .5 else 0)) @ RY(rnd.uniform(5, 60)), (-L / 2, -0.014, -0.005), (L / 2, 0.014, 0.003), MATS["lath"])
        for _ in range(2):
            a = rnd.uniform(0, 6.283)
            px, pz, L = x + rx * .6 * math.cos(a), z + rz * .6 * math.sin(a), rnd.uniform(0.5, 1.25)
            wire([(px, h + 0.1, pz), (px + .05, h - L * .5, pz + .04), (px + rnd.uniform(-.14, .14), h - L, pz + rnd.uniform(-.1, .1))], 0.006)


def rubble(x, z, r, n=1.0, y=0.0, mat="plastergrey", wood=True):
    """Heap under a collapse: dust, chips, slabs, laths."""
    flat(x, z, y + 0.003, r * 3.4, r * 3.0, "ash", rnd.uniform(0, 90))
    debris(x, z, y, int(260 * n), r * 0.85, mat, 0.018), debris(x, z, y, int(80 * n), r * 0.55, mat, 0.05), debris(x, z, y, int(26 * n), r * 0.38, mat, 0.11)
    for _ in range(int(9 * n)):
        a, b = rnd.uniform(0.10, 0.26), rnd.uniform(0.08, 0.20)
        box(at(rnd.gauss(x, r * .45), rnd.gauss(z, r * .45), y + rnd.uniform(0.03, 0.13), rnd.uniform(0, 360)) @ RX(rnd.uniform(-28, 28)) @ RY(rnd.uniform(-28, 28)), (-a, -b, 0), (a, b, 0.024), MATS[mat], 0.006)
    if wood:
        for _ in range(int(15 * n)):
            L = rnd.uniform(0.2, 0.75)
            box(at(rnd.gauss(x, r * .6), rnd.gauss(z, r * .6), y + rnd.uniform(0.02, 0.16), rnd.uniform(0, 360)) @ RY(rnd.uniform(-20, 20)), (-L / 2, -0.016, 0), (L / 2, 0.016, 0.009), MATS["lath"])


def glass_bits(x, z, n=60, spread=0.4, y=0.0):
    v, f = [], []
    for _ in range(n):
        F, s = at(rnd.gauss(x, spread), rnd.gauss(z, spread), y + 0.004, rnd.uniform(0, 360)) @ RX(rnd.uniform(-9, 9)), rnd.uniform(0.008, 0.055)
        i = len(v)
        v += [tuple(F @ Vector(p)) for p in ((-s, -s * .5, 0), (s * .8, -s * rnd.uniform(.1, .6), 0), (s * rnd.uniform(-.4, .4), s, 0))]
        f.append((i, i + 1, i + 2))
    mesh("shards", v, f, Matrix(), MATS["shard"])


def planks(F, w, h, n=5, mat="bench", nails=True):
    """Boards nailed across an opening centred on F, in a hurry."""
    for i in range(n):
        z, L = -h / 2 + (i + .5) * h / n + rnd.uniform(-.04, .04), w * rnd.uniform(1.05, 1.28)
        G = F @ T((rnd.uniform(-.06, .06), -0.035 - (i % 2) * 0.022, z)) @ RY(rnd.uniform(-9, 9))
        box(G, (-L / 2, -0.012, -0.075), (L / 2, 0.012, 0.075), MATS[mat], 0.004)
        for s in (-1, 1) if nails else ():
            for q in (-.03, .035):
                cylinder(G @ T((s * (L / 2 - .06), -0.013, q)) @ RX(90), 0.005, 0.004, MATS["iron"], n=8)


def garment(x, z, mat=None, rot=None, y=0.0, s=1.0):
    """Dropped piece of clothing or bedding."""
    n, q0 = 44, Vector((rnd.uniform(0, 90), rnd.uniform(0, 90), 0))
    W, D = 0.62 * s, 0.48 * s
    ridge = lambda p: 1 - abs(noise.noise(p)) * 2.0
    v = []
    for i in range(n + 1):
        for j in range(n + 1):
            p = Vector(((i / n - .5) * W, (j / n - .5) * D, 0))
            warp = noise.noise_vector(q0 + p * 3.2)
            k = Vector((p.x + warp.x * .10, p.y + warp.y * .10, 0))
            e = min(1.0, 5 * min(i / n, 1 - i / n, j / n, 1 - j / n) + .25)            # edges lie flatter
            h = 0.020 * max(0, ridge(q0 + k * 6.5)) ** 3 + 0.014 * max(0, ridge(q0 + k * 15)) ** 2 + 0.030 * max(0, noise.noise(q0 + p * 2.4)) + 0.004 * noise.noise(q0 + p * 40)
            v.append((k.x, k.y, 0.006 + h * e * min(1.6, s ** .5) * 1.15))
    o = mesh("garment", v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], at(x, z, y, rnd.uniform(0, 360) if rot is None else rot), MATS[mat or rnd.choice(("clothA", "clothB", "clothC", "clothD"))], True)
    o.modifiers.new("s", "SUBSURF").render_levels = 1
    return o


def shoe(x, z, rot=None, mat="rubber", s=1.0, side=False):
    prof = lambda w, h: [(0, 0), (w, 0), (w * 1.05, h * .3), (w * .8, h * .85), (0, h)]
    F = at(x, z, 0.045 * s if side else 0, rnd.uniform(0, 360) if rot is None else rot) @ (RY(80) if side else Matrix()) @ S(s)
    loft(F, [(-0.145, prof(.020, .030)), (-0.125, prof(.038, .048)), (-0.06, prof(.045, .062)), (0.0, prof(.038, .080)), (0.06, prof(.036, .098)), (0.115, prof(.034, .100)), (0.135, prof(.018, .070))], MATS[mat])


def luggage(x, z, rot=0.0, spill=4):
    """A suitcase burst open with its contents trodden into the floor."""
    drop("vintage_suitcase", x, z, rot, (90, 0), only="suitcase_01")
    for _ in range(spill):
        garment(x + rnd.gauss(0, .38), z + rnd.gauss(0, .38), s=rnd.uniform(.7, 1.0))
    for _ in range(spill // 2):
        shoe(x + rnd.gauss(0, .5), z + rnd.gauss(0, .5), side=rnd.random() < .5, mat=rnd.choice(("rubber", "panelwood")))


def candles(x, z, n=5, spread=0.12, y=0.0, lit=0.7, energy=5):
    top = []
    for _ in range(n):
        px, pz, h, r = rnd.gauss(x, spread), rnd.gauss(z, spread), rnd.uniform(0.03, 0.15), rnd.uniform(0.014, 0.028)
        cylinder(at(px, pz, y), r, h, MATS["wax"], r * .92, 14), cylinder(at(px, pz, y), r * 2.1, 0.006, MATS["wax"], r * 1.4, 14)
        if rnd.random() < lit:
            kit.lathe(at(px, pz, y + h + 0.008), [(0, 0), (.005, .008), (.004, .02), (0, .038)], MATS["flame"], 8) if hasattr(kit, "lathe") else I.lathe(at(px, pz, y + h + 0.008), [(0, 0), (.005, .008), (.004, .02), (0, .038)], MATS["flame"], 8)
            top.append(h)
    if top and energy:
        lamp("POINT", at(x, z, y + 0.24).translation, energy, (1, 0.50, 0.17), 0.05)


def shaft(a, b, r0, r1, color=(0.5, 0.68, 1.0), strength=0.12):
    """Visible beam from a to b (game coordinates x, y, z)."""
    A, B = (at(p[0], p[2], p[1]).translation for p in (a, b))
    q, L, n = (B - A).to_track_quat("Z", "Y").to_matrix().to_4x4(), (B - A).length, 28
    v = [(r * math.cos(6.2832 * i / n), r * math.sin(6.2832 * i / n), z) for r, z in ((r0, 0), (r1, L)) for i in range(n)]
    o = mesh("shaft", v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], T(A) @ q, MATS["shaft"], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = (0, 0 if lp.vertex_index < n else 1)
    o.color = (*color, strength)
    o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    return o


def hospital_bed(M, sheet="linen", raised=0.0, bare=False):
    """Steel ward bed, head towards +y, 0.92 x 2.05 m."""
    P = lambda *p: M @ Vector(p)
    for x in (-.44, .44):
        tube([P(x, -1.0, .10), P(x, -1.0, .92), P(x * .8, -1.0, 1.0), P(0, -1.0, 1.0)], .016, MATS["tubing"]), tube([P(x, 1.0, .10), P(x, 1.0, 1.08), P(x * .8, 1.0, 1.16), P(0, 1.0, 1.16)], .016, MATS["tubing"])
        tube([P(x, -1.0, .46), P(x, 1.0, .46)], .020, MATS["tubing"])
        tube([P(x * 1.06, -.35, .52), P(x * 1.06, -.35, .86), P(x * 1.06, .55, .86), P(x * 1.06, .55, .52)], .011, MATS["tubing"]), tube([P(x * 1.06, -.35, .70), P(x * 1.06, .55, .70)], .009, MATS["tubing"])
        for y in (-1.0, 1.0):
            cylinder(M @ T((x - .018, y, .055)) @ RY(90), .055, .036, MATS["rubber"], n=18)
    for y in (-1.0, 1.0):
        for z in (.62, .80):
            tube([P(-.44, y, z), P(.44, y, z)], .009, MATS["tubing"])
    for i in range(12):
        box(M, (-.43, -.94 + i * .165, .45), (.43, -.91 + i * .165, .465), MATS["tubing"])
    if not bare:
        box(M, (-.43, -.97, .475), (.43, .97, .60), MATS["mattress"], .035)
        n = 20
        v = [((i / n - .5) * 1.06, (j / n - .5) * 1.5 - .15, .612 + .016 * math.sin(13 * i / n + 5 * j / n) * math.sin(9 * j / n) - (0.55 * max(0, abs(i / n - .5) * 1.06 - .44) / .09 * .5 if abs(i / n - .5) * 1.06 > .44 else 0)) for i in range(n + 1) for j in range(n + 1)]
        mesh("bedsheet", v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], M, MATS[sheet], True)
        box(M @ T((0, .78, .605)) @ RX(8), (-.28, -.17, 0), (.28, .17, .10), MATS["linen"], .045)


def iv_stand(x, z, rot=0.0, fallen=False):
    M = at(x, z, 0.03 if fallen else 0, rot) @ (RX(88) if fallen else Matrix())
    P = lambda *p: M @ Vector(p)
    tube([P(0, 0, .08), P(0, 0, 1.92)], .010, MATS["chrome"])
    for a in range(5):
        c, s_ = math.cos(a * 1.2566), math.sin(a * 1.2566)
        tube([P(0, 0, .10), P(.26 * c, .26 * s_, .05)], .010, MATS["chrome"])
    tube([P(-.11, 0, 1.86), P(-.09, 0, 1.92), P(.09, 0, 1.92), P(.11, 0, 1.86)], .006, MATS["chrome"])
    box(M, (.05, -.018, 1.56), (.17, .018, 1.80), MATS["plastic"], .014), box(M, (.06, -.021, 1.57), (.16, .012, 1.65), MATS["blooddrip"], .01)
    tube([P(.11, 0, 1.56), P(.14, .02, 1.3), P(.05, .06, 1.0), P(.12, .05, .75)], .003, MATS["plastic"])


def curtain_rail(x0, z0, x1, z1, h=2.1, mat="linen", cover=(0, 1)):
    """Ward curtain hanging off a ceiling rail between two floor points."""
    A, B = at(x0, z0, h).translation, at(x1, z1, h).translation
    tube([A, B], .010, MATS["chrome"])
    n, q = 70, (B - A).normalized()
    side = Vector((-q.y, q.x, 0))
    v = []
    for i in range(n + 1):
        t = cover[0] + (cover[1] - cover[0]) * i / n
        p = A.lerp(B, t)
        for z, amp in ((h - .02, .018), (h * .5, .045), (.22 + .02 * math.sin(i * .7), .07)):
            v.append(tuple(Vector((p.x, p.y, 0)) + side * amp * math.sin(i * 1.05) + Vector((0, 0, z))))
    o = mesh("wardcurtain", v, [(i * 3 + k, i * 3 + 3 + k, i * 3 + 4 + k, i * 3 + 1 + k) for i in range(n) for k in (0, 1)], Matrix(), MATS[mat], True)
    o.modifiers.new("s", "SUBSURF").render_levels = 1
    return o


def extras():
    """Materials that depend on interiors.materials()."""
    I.stain("chip", (0.20, 0.18, 0.14), 0.95, 0.60, 1.3, 0.95, 40.0)
    plain("blooddrip", (0.06, 0.004, 0.003), 0.15, coat=0.6)
