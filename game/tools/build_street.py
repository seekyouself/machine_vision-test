"""Build the night street set and render its fixed cameras with Cycles.

    python build_street.py <asset_dir> <out_dir> --cam street --size 960x540 --samples 16
"""
import argparse
import json
import math
import random
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

import street_story

T, RZ = Matrix.Translation, lambda deg: Matrix.Rotation(math.radians(deg), 4, "Z")
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
ROAD, WALL = 4.0, 6.5          # half-widths: kerb line and building line
GROUND_H, FLOOR_H = 3.8, 3.0
ALLEY = (12.0, 15.6)           # y range of the alley on the left side
rnd = random.Random(7)

CAMERAS = {  # location, target, focal length (mm, 36 mm sensor)
    "street": ((4.9, -1.6, 4.6), (-1.4, 13.0, 0.95), 24),
    "alley": ((-22.6, 12.7, 3.1), (-11.0, 14.3, 1.25), 24),
    "corner": ((-4.35, 3.0, 1.05), (3.2, 12.6, 2.0), 22),
    "front": ((2.6, 11.4, 3.3), (6.0, 4.4, 0.9), 22),
    "north": ((-1.6, 12.4, 3.3), (0.9, 23.0, 1.0), 22),
    "south": ((-5.9, 7.4, 3.2), (4.4, -1.2, 0.7), 24),
    "shopside": ((-2.4, 6.2, 3.4), (-6.1, 12.4, 0.8), 22),
}


# ---------------------------------------------------------------- materials
class Nodes:
    """Tiny helper for wiring shader nodes."""

    def __init__(self, mat):
        self.t = mat.node_tree
        self.t.nodes.clear()
        self.out = self.new("ShaderNodeOutputMaterial")

    def new(self, kind, inputs=None, **props):
        n = self.t.nodes.new(kind)
        for k, v in props.items():
            setattr(n, k, v)
        for k, v in (inputs or {}).items():
            if isinstance(v, bpy.types.NodeSocket):
                self.t.links.new(v, n.inputs[k])
            else:
                n.inputs[k].default_value = v
        return n

    def math(self, op, a, b=0.0, clamp=False):
        return self.new("ShaderNodeMath", {0: a, 1: b}, operation=op, use_clamp=clamp).outputs[0]

    def ramp(self, value, lo, hi):
        return self.new("ShaderNodeMapRange", {"Value": value, "From Min": lo, "From Max": hi}).outputs[0]

    def noise(self, vec, scale, detail=4.0):
        return self.new("ShaderNodeTexNoise", {"Vector": vec, "Scale": scale, "Detail": detail}).outputs[0]

    def mix(self, fac, a, b, blend="MIX"):
        n = self.t.nodes.new("ShaderNodeMix")
        n.data_type, n.blend_type = "RGBA", blend
        for sock, v in ((n.inputs[0], fac), (n.inputs[6], a), (n.inputs[7], b)):
            if isinstance(v, bpy.types.NodeSocket):
                self.t.links.new(v, sock)
            else:
                sock.default_value = v
        return n.outputs[2]

    def surface(self, shader):
        self.t.links.new(shader.outputs[0], self.out.inputs[0])


MATS = {}


def new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    MATS[name] = m
    return m, Nodes(m)


def plain(name, col, rough=0.5, metal=0.0, emit=0.0, coat=0.0):
    if name in MATS:
        return MATS[name]
    m, n = new_mat(name)
    n.surface(n.new("ShaderNodeBsdfPrincipled", {
        "Base Color": (*col, 1), "Roughness": rough, "Metallic": metal, "Coat Weight": coat,
        "Emission Color": (*col, 1), "Emission Strength": emit}))
    return m


def textured(name, tex, size, tint=(1, 1, 1), wet=0.0, world=False, bump=1.0):
    """Box-projected texture; `size` is metres per tile, `wet` adds puddles and gloss."""
    m, n = new_mat(name)
    if world:
        pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    else:
        pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    vec = n.new("ShaderNodeVectorMath", {0: pos, 1: (1 / size,) * 3}, operation="MULTIPLY").outputs[0]

    def image(kind):
        img = bpy.data.images.load(str(ASSETS / "textures" / f"{tex}_{kind}.jpg"), check_existing=True)
        if kind != "Diffuse":
            img.colorspace_settings.name = "Non-Color"
        return n.new("ShaderNodeTexImage", {"Vector": vec}, image=img, projection="BOX",
                     projection_blend=0.1).outputs[0]

    dirt = n.ramp(n.noise(pos, 0.7, 6), 0.35, 0.7)
    col = n.mix(1.0, image("Diffuse"), (*tint, 1), "MULTIPLY")
    col = n.mix(n.math("MULTIPLY", dirt, 0.55), col, (0.012, 0.011, 0.01, 1))
    rough = image("Rough")
    strength = bump
    if wet:
        puddle = n.ramp(n.noise(pos, 0.42, 3), 0.50, 0.60)
        col = n.mix(1.0, col, (0.42, 0.42, 0.45, 1), "MULTIPLY")
        damp = n.math("MULTIPLY", rough, 1 - 0.62 * wet)
        rough = n.new("ShaderNodeMix", {0: puddle, 2: damp, 3: 0.035}).outputs[0]
        strength = n.new("ShaderNodeMix", {0: puddle, 2: bump, 3: 0.03}).outputs[0]
    normal = n.new("ShaderNodeNormalMap", {"Color": image("nor_gl"), "Strength": strength}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": rough, "Normal": normal}))
    return m


def glass_mat():
    m, n = new_mat("glass")
    grime = n.noise(n.new("ShaderNodeTexCoord").outputs["Object"], 3.0)
    fres = n.new("ShaderNodeFresnel", {"IOR": 1.5}).outputs[0]
    clear = n.new("ShaderNodeBsdfTransparent", {"Color": (0.72, 0.76, 0.74, 1)})
    gloss = n.new("ShaderNodeBsdfGlossy", {"Roughness": n.ramp(grime, 0.2, 2.5)})
    n.surface(n.new("ShaderNodeMixShader", {0: n.math("ADD", fres, 0.05), 1: clear.outputs[0], 2: gloss.outputs[0]}))
    return m


def flame_mat():
    m, n = new_mat("flame")
    uv = n.new("ShaderNodeTexCoord").outputs["UV"]
    sep = n.new("ShaderNodeSeparateXYZ", {0: uv})
    u, v = sep.outputs[0], sep.outputs[1]
    seed = n.new("ShaderNodeObjectInfo").outputs["Random"]
    p = n.new("ShaderNodeCombineXYZ", {0: n.math("MULTIPLY", u, 3.2), 1: n.math("MULTIPLY", v, 1.5),
                                       2: n.math("MULTIPLY", seed, 40)}).outputs[0]
    wob = n.math("SUBTRACT", n.noise(p, 1.8, 5), 0.5)
    x = n.math("ADD", n.math("SUBTRACT", u, 0.5), n.math("MULTIPLY", wob, n.math("MULTIPLY", v, 1.3)))
    width = n.math("MULTIPLY", n.math("SUBTRACT", 1.0, v), 0.40)
    core = n.math("SUBTRACT", 1.0, n.math("DIVIDE", n.math("ABSOLUTE", x), n.math("ADD", width, 0.001)), True)
    dens = n.math("MULTIPLY", core, n.ramp(n.noise(p, 3.5, 5), 0.32, 0.62))
    col = n.mix(dens, (1.0, 0.13, 0.01, 1), (1.0, 0.55, 0.16, 1))
    em = n.new("ShaderNodeEmission", {"Color": col, "Strength": n.math("MULTIPLY", dens, 16)})
    n.surface(n.new("ShaderNodeAddShader", {0: em.outputs[0], 1: n.new("ShaderNodeBsdfTransparent").outputs[0]}))
    return m


def paint_mat():
    """Worn road paint."""
    m, n = new_mat("roadpaint")
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    keep = n.ramp(n.noise(pos, 5.0, 8), 0.40, 0.52)
    body = n.new("ShaderNodeBsdfPrincipled", {"Base Color": (0.42, 0.41, 0.36, 1), "Roughness": 0.25})
    n.surface(n.new("ShaderNodeMixShader", {0: keep, 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: body.outputs[0]}))
    return m


def window_glow():
    """A lit room behind a blind: warm, uneven, darker towards the bottom."""
    m, n = new_mat("roomglow")
    c = n.new("ShaderNodeTexCoord").outputs["Generated"]
    z = n.new("ShaderNodeSeparateXYZ", {0: c}).outputs[2]
    blind = n.math("ADD", 0.55, n.math("MULTIPLY", n.math("SINE", n.math("MULTIPLY", z, 150)), 0.3))
    lvl = n.math("MULTIPLY", blind, n.math("ADD", 0.25, z))
    n.surface(n.new("ShaderNodeEmission", {"Color": (1, 0.60, 0.28, 1), "Strength": n.math("MULTIPLY", lvl, 1.7)}))
    return m


# ---------------------------------------------------------------- geometry
def add(name, data, matrix, mat=None):
    o = bpy.data.objects.new(name, data)
    o.matrix_world = matrix
    bpy.context.scene.collection.objects.link(o)
    if mat:
        data.materials.append(mat)
    return o


def mesh(name, verts, faces, matrix, mat, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    if smooth:
        me.shade_smooth()
    return add(name, me, matrix, mat)


def box(F, lo, hi, mat, bevel=0.0):
    x0, y0, z0 = lo
    x1, y1, z1 = hi
    v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = mesh("box", v, f, F, mat)
    if bevel:
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments = bevel, 3
    return o


def cylinder(F, r, h, mat, r2=None, n=24):
    r2 = r if r2 is None else r2
    v = [(q * math.cos(2 * math.pi * i / n), q * math.sin(2 * math.pi * i / n), z)
         for q, z in ((r, 0), (r2, h)) for i in range(n)]
    f = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    return mesh("cyl", v, f, F, mat)


def tube(points, r, mat, sag=0.0):
    c = bpy.data.curves.new("tube", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution = "3D", r, 2
    pts = [Vector(p) for p in points]
    if sag:
        a, b = pts
        pts = [a.lerp(b, i / 16) - Vector((0, 0, sag * 4 * (i / 16) * (1 - i / 16))) for i in range(17)]
    s = c.splines.new("POLY")
    s.points.add(len(pts) - 1)
    for sp, p in zip(s.points, pts):
        sp.co = (*p, 1)
    return add("tube", c, Matrix(), mat)


def text(F, s, size, mat, neon=False, depth=0.03):
    """Text standing in the local XZ plane, centred on the origin, readable from -Y."""
    c = bpy.data.curves.new("text", "FONT")
    c.body, c.size, c.align_x, c.align_y = s, size, "CENTER", "CENTER"
    c.font = bpy.data.fonts.load(FONT, check_existing=True)
    if neon:
        c.fill_mode, c.bevel_depth, c.bevel_resolution = "NONE", 0.017, 2
    else:
        c.extrude = depth
    return add("text", c, F @ Matrix.Rotation(math.pi / 2, 4, "X"), mat)


def lamp(kind, loc, energy, color, size=0.1, aim=None, angle=100, blend=0.6):
    d = bpy.data.lights.new("lamp", kind)
    d.energy, d.color = energy, color
    if kind == "AREA":
        d.size = size
    else:
        d.shadow_soft_size = size
    if kind == "SPOT":
        d.spot_size, d.spot_blend = math.radians(angle), blend
    o = add("lamp", d, T(loc))
    if aim is not None:
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y")
    o.visible_camera = False
    return o


# ---------------------------------------------------------------- asset library
LIB = {}


def library(name):
    if name not in LIB:
        with bpy.data.libraries.load(str(ASSETS / "models" / name / f"{name}.blend")) as (src, dst):
            dst.objects = src.objects
        LIB[name] = {o.name.strip(): o for o in dst.objects if o and o.type == "MESH"}
        for o in LIB[name].values():
            for i, m in enumerate(o.data.materials):
                if m and m.name.endswith("_glass"):
                    o.data.materials[i] = MATS["glass"]
    return LIB[name]


def place(name, F, parts=None, recentre=True):
    """Instance an asset (or some of its parts) with its origin moved to F."""
    objs = library(name)
    parts = parts or [k for k in objs if "LOD" not in k or k.endswith("LOD0")]
    base = objs[parts[0]].matrix_basis.translation.copy() if recentre else Vector()
    out = []
    for p in parts:
        o = objs[p].copy()
        o.parent = None
        o.matrix_world = F @ T(-base) @ objs[p].matrix_basis
        bpy.context.scene.collection.objects.link(o)
        out.append(o)
    return out


def module(part, F, mat=None):
    """One facade module; its origin is the lower right corner of the panel."""
    for o in place("modular_urban_apartments_facade", F, [part]):
        if mat:
            o.material_slots[0].link = "OBJECT"
            o.material_slots[0].material = mat


# ---------------------------------------------------------------- buildings
def building(F, cols, floors, wall, trim, lit=0.12, ground=None, crown=True, windows=True, depth=6.0):
    """Facade in the local XZ plane looking towards -Y, x from 0 to 3*cols."""
    w, top = 3 * cols, GROUND_H + FLOOR_H * floors
    box(F, (0, 0.35, GROUND_H), (w, depth, top + 0.6), MATS["black"])
    styles = ["centered_large", "centered_double", "centered_small"]
    style = rnd.choice(styles)
    for f in range(floors):
        z = GROUND_H + FLOOR_H * f
        for c in range(cols):
            M = F @ T((3 * c + 3, 0, z))
            if not windows or (windows == "sparse" and rnd.random() < 0.55):
                module("wall_standard_standard_01", M, wall)
                continue
            v = "02" if f == 0 else "03"
            module(f"wall_window_{style}_{v}", M, wall)
            module(f"window_{style}_{v}", M)
            if rnd.random() < lit:
                box(F, (3 * c + 0.3, 0.30, z + 0.3), (3 * c + 2.7, 0.34, z + 2.6), MATS["roomglow"])
    for c in range(cols):
        M = F @ T((3 * c + 3, 0, 0))
        module("cornice_standard_standard_01", M @ T((0, -0.05, GROUND_H - 0.12 - 3.4)), trim)
        if crown:
            module("crown_standard_standard_01", M @ T((0, 0, top - 4.05)))
        if ground == "wall":
            for z in (0.0, 0.8):
                module("wall_standard_standard_01", M @ T((0, 0.002 * z, z)), wall)
            module("dado_standard_standard_01", M @ T((0, -0.02, 1.0)), trim)
    if ground == "wall":
        box(F, (0, 0.2, 0), (w, depth, GROUND_H), MATS["black"])


def shop(F, x0, w, sign, sign_mat, wall, state="lit", light=(1, 0.8, 0.55), neon=None, kind="shelves"):
    """Ground-floor shopfront with a real interior behind the glass."""
    x1 = x0 + w
    frame, dark = MATS["frame"], MATS["black"]
    for a in (x0, x1 - 0.32):
        box(F, (a, -0.10, 0), (a + 0.32, 0.35, GROUND_H - 0.4), wall, 0.015)
    box(F, (x0, -0.16, 2.75), (x1, 0.3, 3.45), MATS["signboard"], 0.02)
    box(F, (x0, -0.06, 3.45), (x1, 0.3, GROUND_H), wall)
    if sign:
        text(F @ T(((x0 + x1) / 2, -0.19, 3.1)), sign, 0.46, sign_mat)
    # interior shell
    box(F, (x0, 0.3, -0.05), (x1, 4.2, 0.16), MATS["shopfloor"])
    box(F, (x0, 4.1, 0), (x1, 4.3, GROUND_H), MATS["interior"])
    box(F, (x0, 0.3, 3.0), (x1, 4.2, 3.1), MATS["interior"])
    for a in (x0, x1 - 0.05):
        box(F, (a, 0.3, 0), (a + 0.05, 4.2, GROUND_H), MATS["interior"])
    door_w, a, b = 1.1, x0 + 0.32, x1 - 0.32
    if state == "shutter":
        n = max(1, round((b - a) / 2.2))
        for i in range(n):
            s = (b - a) / n / 2.2
            part = "rollershutter_window_01_graffiti" if i % 2 else "rollershutter_window_01"
            off = -3.0 if i % 2 else 0.0
            for o in place("rollershutter_window_01", F @ T((a + (i + 0.5) * (b - a) / n, 0.12, 0.15))
                           @ Matrix.Diagonal((s, 1, 1.40, 1)) @ T((off, 0, 0)), [part], recentre=False):
                pass
        return
    box(F, (a, -0.02, 0.14), (b - door_w, 0.2, 0.62), MATS["tile"], 0.01)
    n = max(1, round((b - door_w - a) / 1.5))
    for i in range(n + 1):
        x = a + i * (b - door_w - a) / n
        box(F, (x - 0.035, 0.0, 0.6), (x + 0.035, 0.12, 2.75), frame)
    for z in (0.62, 2.2, 2.7):
        box(F, (a, 0.0, z - 0.03), (b, 0.12, z + 0.03), frame)
    for i in range(n):
        if state == "broken" and i == 1:
            continue
        x = a + i * (b - door_w - a) / n
        box(F, (x, 0.05, 0.6), (x + (b - door_w - a) / n, 0.06, 2.7), MATS["glass"])
    # door
    box(F, (b - door_w + 0.04, 0.03, 0.16), (b - 0.02, 0.09, 2.2), MATS["glass"])
    for u in (b - door_w + 0.02, b - 0.09):
        box(F, (u, 0.0, 0.14), (u + 0.09, 0.12, 2.2), frame)
    box(F, (b - door_w, 0.0, 0.14), (b, 0.12, 0.38), frame)
    # contents
    if kind == "shelves":
        for i in range(int(w // 1.6)):
            x = x0 + 0.8 + i * 1.6
            for z in (0.3, 0.8, 1.3, 1.8):
                box(F, (x, 1.6, z), (x + 0.06 + 0.9, 2.1, z + 0.03), frame)
                u = x + 0.03
                while u < x + 0.85:
                    s = rnd.uniform(0.06, 0.14)
                    if rnd.random() < 0.7:
                        box(F, (u, 1.62, z + 0.03), (u + s, 1.9, z + rnd.uniform(0.12, 0.36)), rnd.choice(GOODS))
                    u += s + 0.02
    else:  # bar or diner: counter, stools, booths, back shelf of bottles
        box(F, (x0 + 0.6, 2.5, 0.16), (x1 - 1.6, 3.0, 1.2), MATS["wood"], 0.02)
        box(F, (x0 + 0.5, 2.4, 1.2), (x1 - 1.5, 3.1, 1.26), MATS["steel"], 0.01)
        for i in range(int((w - 2.4) // 0.8)):
            S = F @ T((x0 + 1.0 + i * 0.8, 2.05, 0.16))
            cylinder(S, 0.03, 0.7, MATS["steel"])
            cylinder(S @ T((0, 0, 0.7)), 0.18, 0.09, MATS["redvinyl"])
            cylinder(S, 0.18, 0.02, MATS["steel"])
        for i in range(int(w * 5)):
            cylinder(F @ T((x0 + 0.4 + i * 0.19, 3.9, 1.7 + 0.4 * (i % 2))), 0.035, rnd.uniform(0.2, 0.3), rnd.choice(GOODS), 0.02, 8)
    if state in ("lit", "broken"):
        k = 1.0 if state == "lit" else 0.35
        for i in range(max(1, int(w // 2.5))):
            x = x0 + (i + 0.5) * w / max(1, int(w // 2.5))
            box(F, (x - 0.6, 1.4, 2.93), (x + 0.6, 1.6, 2.98), MATS["tubelight"] if state == "lit" else dark)
            lamp("AREA", F @ Vector((x, 1.5, 2.88)), 75 * k, light, 0.9, F @ Vector((x, 1.0, 0)))
    if neon:
        s, m, col = neon
        text(F @ T((a + (b - door_w - a) / 2, 0.02, 2.0)), s, 0.42, m, neon=True)
        lamp("POINT", F @ Vector((a + (b - door_w - a) / 2, -0.25, 2.0)), 14, col, 0.25)


def blade_sign(F, s, z, mat, col, size=0.62, energy=60):
    """Vertical neon sign standing out from the wall."""
    h = len(s) * size * 0.92
    box(F, (-0.09, -1.25, z), (0.09, -0.35, z + h + 0.25), MATS["signboard"], 0.03)
    for k in (z + 0.3, z + h - 0.1):
        box(F, (-0.02, -0.4, k), (0.02, 0.05, k + 0.05), MATS["frame"])
    for i, ch in enumerate(s):
        for side in (-1, 1):
            M = F @ T((side * 0.12, -0.80, z + h - (i + 0.42) * size * 0.92 + 0.1)) @ RZ(90 * side)
            text(M, ch, size, mat, neon=True)
    for side in (-1, 1):
        for y in (-1.18, -0.42):
            v = [F @ Vector((side * 0.11, y, z + 0.08)), F @ Vector((side * 0.11, y, z + h + 0.17))]
            tube(v, 0.012, mat)
        lamp("AREA", F @ Vector((side * 0.3, -0.8, z + h / 2)), energy, col, 0.9, F @ Vector((side * 3, -1.6, 0)))


def fire_escape(F, z0, floors):
    """Stacked landings against a wall; F's origin is the wall line."""
    lib = "modular_fire_escape"
    p = "modular_fire_escape_"
    B = F @ T((0, -0.85, 0))
    for f in range(floors):
        z = z0 + FLOOR_H * f
        place(lib, B @ T((0, 0, z + 2.9)), [p + "platform_bottom"], recentre=False)
        place(lib, B @ T((0, 0, z + 1.9)), [p + "railing_bottom"], recentre=False)
        if f < floors - 1:
            place(lib, B @ T((0, 0, z)) @ Matrix.Diagonal((1, 1, FLOOR_H / 4.0, 1)) @ T((0, 0, 0.9)), [p + "stairs"], recentre=False)
    place(lib, B @ T((-5.6, 0, z0 - 1.55)), [p + "ladder_bottom"], recentre=False)


# ---------------------------------------------------------------- vehicles
def loft(F, sections, mat, subsurf=2):
    """Skin mirrored cross-sections, each a list of (half_x, z) from bottom centre to top centre, at y."""
    verts, n = [], None
    for y, half in sections:
        ring = [(x, y, z) for x, z in half] + [(-x, y, z) for x, z in half[-2:0:-1]]
        n = len(ring)
        verts += ring
    faces = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)
             for i in range(len(sections) - 1) for j in range(n)]
    faces += [tuple(range(n))[::-1], tuple(range((len(sections) - 1) * n, len(sections) * n))]
    o = mesh("loft", verts, faces, F, mat, smooth=True)
    s = o.modifiers.new("s", "SUBSURF")
    s.levels = s.render_levels = subsurf
    return o


def sedan(F, paint, police=False, burnt=False):
    """Boxy early-90s sedan, front towards -Y."""
    def sec(y, w, zb, zt, crown=0.03):
        return y, [(0, zb), (w * 0.86, zb), (w * 0.97, zb + 0.10), (w, (zb + zt) / 2), (w * 0.985, zt - 0.10), (w * 0.93, zt), (0, zt + crown)]

    loft(F, [sec(-2.46, 0.78, 0.34, 0.66), sec(-2.42, 0.86, 0.26, 0.74), sec(-2.1, 0.90, 0.24, 0.80), sec(-1.4, 0.92, 0.24, 0.87),
             sec(-0.8, 0.93, 0.24, 0.93), sec(0.4, 0.93, 0.24, 0.95), sec(1.5, 0.92, 0.24, 0.96), sec(2.2, 0.90, 0.26, 0.95),
             sec(2.42, 0.87, 0.30, 0.90), sec(2.46, 0.80, 0.38, 0.84)], paint)
    lo = [(-0.80, -0.92, 0.92), (0.80, -0.92, 0.92), (0.80, 1.62, 0.94), (-0.80, 1.62, 0.94)]
    hi = [(-0.61, -0.18, 1.40), (0.61, -0.18, 1.40), (0.61, 1.02, 1.40), (-0.61, 1.02, 1.40)]
    mesh("cabin", lo + hi, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], F, MATS["black"] if burnt else MATS["carglass"])
    loft(F, [(-0.24, [(0, 1.38), (0.60, 1.38), (0.62, 1.40), (0.58, 1.42), (0, 1.43)]), (0.4, [(0, 1.38), (0.62, 1.38), (0.64, 1.41), (0.60, 1.445), (0, 1.46)]),
             (1.08, [(0, 1.38), (0.60, 1.38), (0.62, 1.40), (0.58, 1.42), (0, 1.43)])], paint)
    W = lambda p: F @ Vector(p)
    for a, b in zip(lo, hi):
        tube([W(a), W(b)], 0.035, paint)
    for s in (-1, 1):
        tube([W((s * 0.815, 0.42, 0.93)), W((s * 0.625, 0.42, 1.40))], 0.035, paint)
        box(F, (s * 0.93 - 0.07, -0.72, 0.96), (s * 0.93 + 0.07, -0.58, 1.08), MATS["black"], 0.02)
        box(F, (s * 0.935 - 0.012, -1.0, 0.50), (s * 0.935 + 0.012, 1.1, 0.55), MATS["black"])
        for y in (0.30, 1.22):
            box(F, (s * 0.932 - 0.012, y - 0.16, 0.80), (s * 0.932 + 0.012, y, 0.84), MATS["steel"], 0.005)
        for y in (-1.50, 1.45):
            R = F @ T((s * 0.70, y, 0.33)) @ Matrix.Rotation(s * math.pi / 2, 4, "Y")
            cylinder(R, 0.405, 0.226, MATS["black"], n=40)
            cylinder(R, 0.325, 0.235, MATS["rubber"], 0.31, n=40)
            cylinder(R, 0.20, 0.243, MATS["steel"], 0.17, n=24)
            cylinder(R, 0.08, 0.252, MATS["black"], 0.07, n=12)
        box(F, (s * 0.66 - 0.17, -2.475, 0.55), (s * 0.66 + 0.17, -2.36, 0.69), MATS["black" if burnt else "headlight"], 0.02)
        box(F, (s * 0.66 - 0.18, 2.38, 0.66), (s * 0.66 + 0.18, 2.48, 0.80), MATS["black" if burnt else "taillight"], 0.02)
    box(F, (-0.46, -2.47, 0.54), (0.46, -2.40, 0.69), MATS["frame"], 0.01)
    box(F, (-0.89, -2.54, 0.32), (0.89, -2.34, 0.49), MATS["black"], 0.05)
    box(F, (-0.89, 2.34, 0.36), (0.89, 2.54, 0.55), MATS["black"], 0.05)
    box(F, (-0.24, 2.53, 0.40), (0.24, 2.555, 0.52), MATS["plate"])
    if police:
        for s in (-1, 1):
            box(F, (s * 0.94 - 0.012, -0.78, 0.56), (s * 0.94 + 0.012, 1.12, 0.79), MATS["white"], 0.008)
            text(F @ T((s * 0.955, 0.17, 0.675)) @ RZ(90 * s), "POLICE", 0.21, MATS["ink"], depth=0.004)
        box(F, (-0.58, 0.26, 1.46), (0.58, 0.52, 1.50), MATS["black"], 0.01)
        box(F, (-0.57, 0.28, 1.50), (-0.12, 0.50, 1.60), MATS["beaconR"], 0.03)
        box(F, (0.12, 0.28, 1.50), (0.57, 0.50, 1.60), MATS["beaconB"], 0.03)
        lamp("POINT", F @ Vector((-0.75, 0.39, 1.85)), 130, (1, 0.03, 0.02), 0.08)
        lamp("POINT", F @ Vector((0.75, 0.39, 1.85)), 170, (0.03, 0.10, 1), 0.08)


def bus(F):
    """City bus, length along local X."""
    L, W, body = 5.4, 1.27, MATS["buspaint"]
    box(F, (-L, -W, 0.38), (L, W, 1.35), body, 0.08)
    box(F, (-L, -W, 2.35), (L, W, 3.05), body, 0.14)
    box(F, (-L + 0.05, -W + 0.06, 1.30), (L - 0.05, W - 0.06, 2.40), MATS["carglass"])
    box(F, (-L - 0.005, -W - 0.006, 1.0), (L + 0.005, W + 0.006, 1.16), MATS["busstripe"], 0.01)
    for i in range(9):
        x = -L + i * 2 * L / 8
        box(F, (x - 0.06, -W, 1.3), (x + 0.06, W, 2.4), body)
    for x in (-3.5, 3.1):
        for s in (-1, 1):
            R = F @ T((x, s * 1.02, 0.5)) @ Matrix.Rotation(-s * math.pi / 2, 4, "X")
            cylinder(R, 0.60, 0.262, MATS["black"], n=40)
            cylinder(R, 0.49, 0.27, MATS["rubber"], n=40)
            cylinder(R, 0.26, 0.28, MATS["steel"], 0.2)
    text(F @ T((0.4, -W - 0.01, 2.68)), "BLACKWATER TRANSIT", 0.30, MATS["ink"], depth=0.004)


# ---------------------------------------------------------------- street dressing
def flames(loc, w, h, n, energy):
    for _ in range(n):
        a = rnd.uniform(-35, 35)
        s = rnd.uniform(0.6, 1.0)
        F = T(Vector(loc) + Vector((rnd.uniform(-w, w) * 0.55, rnd.uniform(-w, w) * 0.4, 0))) @ RZ(a)
        o = mesh("flame", [(-w * s / 2, 0, 0), (w * s / 2, 0, 0), (w * s / 2, 0, h * s), (-w * s / 2, 0, h * s)], [(0, 1, 2, 3)], F, MATS["flame"])
        uv = o.data.uv_layers.new()
        for l, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))):
            l.uv = c
        o.visible_shadow = o.visible_diffuse = False
    lamp("POINT", Vector(loc) + Vector((0, 0, h * 0.5)), energy, (1, 0.36, 0.09), 0.35)


def street_light(x, y, on=True):
    s = 1 if x < 0 else -1
    m = MATS["pole"]
    cylinder(T((x, y, 0.15)), 0.16, 0.5, m, 0.12)
    cylinder(T((x, y, 0.6)), 0.085, 6.6, m, 0.06)
    tube([(x, y, 7.1), (x + s * 0.5, y, 7.45), (x + s * 1.9, y, 7.6)], 0.045, m)
    box(T((x + s * 2.2, y, 7.58)), (-0.42, -0.15, -0.06), (0.42, 0.15, 0.08), m, 0.05)
    if on:
        box(T((x + s * 2.25, y, 7.5)), (-0.28, -0.10, -0.02), (0.28, 0.10, 0.02), MATS["sodium"])
        lamp("SPOT", (x + s * 2.25, y, 7.4), 1500, (1, 0.60, 0.26), 0.16, (x + s * 2.4, y, 0), 128, 0.8)


def traffic_light(x, y):
    m = MATS["pole"]
    s = 1 if x < 0 else -1
    cylinder(T((x, y, 0.15)), 0.10, 5.4, m, 0.08)
    tube([(x, y, 5.3), (x + s * 3.6, y, 5.6)], 0.05, m)
    B = T((x + s * 3.4, y - 0.02, 4.55))
    box(B, (-0.17, -0.13, 0), (0.17, 0.13, 0.98), MATS["signalbody"], 0.03)
    for i, k in enumerate(("lensoff", "amber", "lensoff")):
        C = B @ T((0, -0.13, 0.18 + 0.31 * i)) @ Matrix.Rotation(math.pi / 2, 4, "X")
        cylinder(C, 0.105, 0.02, MATS[k])
        cylinder(C, 0.125, 0.11, MATS["signalbody"], 0.125).data.polygons[-1].select = False
    lamp("POINT", B @ Vector((0, -0.45, 0.49)), 10, (1, 0.45, 0.05), 0.1)


def litter(regions, count):
    """Loose paper and debris as two merged meshes."""
    for mat, size, share in (("paper", 0.085, 0.5), ("grit", 0.03, 2.2)):
        v, f = [], []
        for _ in range(int(count * share)):
            x0, x1, y0, y1, z = rnd.choice(regions)
            x, y, a = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(0, 6.3)
            w, h = size * rnd.uniform(0.6, 1.3), size * rnd.uniform(0.6, 1.4)
            i = len(v)
            for dx, dy in ((-w, -h), (w, -h), (w, h), (-w, h)):
                v.append((x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a), z + 0.006 + rnd.uniform(0, 0.03)))
            f.append((i, i + 1, i + 2, i + 3))
        mesh(mat, v, f, Matrix(), MATS[mat])


def trash_pile(F, n, spread):
    for _ in range(n):
        s = rnd.uniform(0.9, 1.35)
        place("trashbag", F @ T((rnd.gauss(0, spread), rnd.gauss(0, spread * 0.45), 0)) @ RZ(rnd.uniform(0, 360)) @ Matrix.Scale(s, 4))


def can(F, rust=False, lid=True):
    p = "metal_trash_can" + ("_rust" if rust else "")
    parts = [p, p + "_handle_left", p + "_handle_right"] + ([p + "_lid"] if lid else [])
    place("metal_trash_can", F @ T((0.5 if rust else -0.5, 0, 0)), parts, recentre=False)


def dumpster(F, mat):
    box(F, (-0.95, -0.55, 0.18), (0.95, 0.55, 1.15), mat, 0.03)
    for i in range(6):
        x = -0.85 + i * 0.34
        box(F, (x - 0.03, -0.60, 0.25), (x + 0.03, 0.60, 1.10), mat, 0.01)
    box(F, (-1.0, -0.62, 1.10), (1.0, 0.62, 1.18), mat, 0.01)
    box(F @ T((0, 0.6, 1.2)) @ Matrix.Rotation(math.radians(-9), 4, "X"), (-0.98, -1.22, 0), (0.0, 0, 0.05), MATS["black"], 0.015)
    box(F @ T((0, 0.6, 1.2)) @ Matrix.Rotation(math.radians(-78), 4, "X"), (0.02, -1.22, 0), (0.98, 0, 0.05), MATS["black"], 0.015)
    for x in (-0.8, 0.8):
        for y in (-0.42, 0.42):
            cylinder(F @ T((x - 0.03, y, 0.09)) @ Matrix.Rotation(math.pi / 2, 4, "Y"), 0.09, 0.06, MATS["rubber"])


# ---------------------------------------------------------------- the set
GOODS = []


def make_materials():
    plain("black", (0.012, 0.012, 0.013), 0.6)
    plain("amberpane", (1, 0.55, 0.22), 0.4, emit=0.55)
    glass_mat(), flame_mat(), paint_mat(), window_glow()
    plain("carglass", (0.008, 0.010, 0.012), 0.06, coat=1.0)
    plain("frame", (0.045, 0.045, 0.05), 0.35, 0.8)
    plain("steel", (0.45, 0.45, 0.46), 0.28, 1.0)
    plain("rubber", (0.016, 0.016, 0.016), 0.75)
    plain("pole", (0.06, 0.07, 0.065), 0.45, 0.6)
    plain("signboard", (0.035, 0.033, 0.036), 0.4)
    plain("interior", (0.30, 0.27, 0.21), 0.8)
    plain("shopfloor", (0.16, 0.14, 0.12), 0.25)
    plain("wood", (0.09, 0.04, 0.02), 0.35)
    plain("redvinyl", (0.30, 0.015, 0.015), 0.3)
    plain("tile", (0.045, 0.085, 0.075), 0.2)
    plain("plate", (0.55, 0.55, 0.45), 0.4)
    plain("white", (0.62, 0.62, 0.62), 0.3, coat=0.6)
    plain("ink", (0.02, 0.02, 0.05), 0.4)
    plain("paper", (0.20, 0.19, 0.165), 0.5)
    plain("grit", (0.07, 0.065, 0.06), 0.8)
    plain("signalbody", (0.20, 0.13, 0.015), 0.5)
    plain("lensoff", (0.03, 0.01, 0.01), 0.2)
    plain("policepaint", (0.014, 0.016, 0.022), 0.22, coat=1.0)
    plain("carred", (0.13, 0.012, 0.012), 0.25, coat=1.0)
    plain("cartan", (0.17, 0.14, 0.10), 0.3, coat=1.0)
    plain("char", (0.02, 0.017, 0.015), 0.85)
    plain("buspaint", (0.40, 0.38, 0.32), 0.35, coat=0.5)
    plain("busstripe", (0.03, 0.12, 0.13), 0.35)
    plain("tape", (0.55, 0.38, 0.02), 0.4)
    for n, c, e in (("tubelight", (1, 0.86, 0.66), 9), ("sodium", (1, 0.62, 0.28), 60), ("amber", (1, 0.42, 0.03), 22),
                    ("headlight", (1, 0.85, 0.62), 3), ("taillight", (0.8, 0.015, 0.01), 1.2), ("beaconR", (1, 0.02, 0.015), 26),
                    ("beaconB", (0.03, 0.10, 1), 34), ("neonR", (1, 0.04, 0.05), 7), ("neonG", (0.06, 1, 0.38), 3.6), ("neonB", (0.07, 0.36, 1), 7),
                    ("neonO", (1, 0.26, 0.04), 4), ("signW", (1, 0.84, 0.60), 0.9), ("signG", (0.10, 0.90, 0.38), 1.1), ("bulb", (1, 0.74, 0.42), 30)):
        plain(n, c, 0.4, emit=e)
    for i, c in enumerate(((0.35, 0.05, 0.04), (0.45, 0.40, 0.30), (0.05, 0.12, 0.25), (0.06, 0.20, 0.10), (0.42, 0.26, 0.05))):
        GOODS.append(plain(f"goods{i}", c, 0.4))
    textured("asphalt", "asphalt_02", 2.6, wet=1.0, world=True)
    textured("pavement", "concrete_pavement", 2.0, (0.8, 0.8, 0.8), wet=0.7, world=True)
    textured("kerb", "concrete_wall_008", 2.0, (0.7, 0.7, 0.68), wet=0.5, world=True)
    textured("brickA", "brick_wall_006", 1.5, (0.75, 0.62, 0.58))
    textured("brickB", "red_brick_03", 1.5, (0.62, 0.50, 0.46))
    textured("brickC", "dark_brick_wall", 1.0, (0.95, 0.88, 0.82))
    textured("plaster", "worn_plaster_wall", 3.0, (0.55, 0.55, 0.50))
    textured("stone", "concrete_tile_facade", 3.0, (0.62, 0.60, 0.55))
    textured("concrete", "concrete_wall_008", 3.0, (0.55, 0.54, 0.52))
    textured("dumpgreen", "rusty_metal_02", 1.6, (0.25, 0.42, 0.33))


def ground():
    y0, y1 = -14, 40
    box(Matrix(), (-ROAD, y0, -0.2), (ROAD, y1, 0), MATS["asphalt"])
    for s in (-1, 1):
        a, b = sorted((s * ROAD, s * (ROAD + 0.22)))
        box(Matrix(), (a, y0, -0.2), (b, y1, 0.15), MATS["kerb"], 0.02)
        a, b = sorted((s * (ROAD + 0.22), s * (WALL + 0.5)))
        box(Matrix(), (a, y0, -0.2), (b, y1, 0.148), MATS["pavement"])
    box(Matrix(), (-25, ALLEY[0], -0.2), (-WALL - 0.5, ALLEY[1], 0.10), MATS["asphalt"])
    paint = MATS["roadpaint"]
    for i in range(9):
        x = -3.6 + i * 0.9
        box(Matrix(), (x - 0.22, 7.2, 0), (x + 0.22, 9.8, 0.004), paint)
    box(Matrix(), (0.1, 6.3, 0), (3.8, 6.65, 0.004), paint)
    for y in (-6, -2, 2, 12, 16, 20, 24):
        for x in (-0.09, 0.09):
            box(Matrix(), (x - 0.04, y, 0), (x + 0.04, y + 3.4, 0.004), paint)
    for x, y in ((1.6, 11.6), (-1.9, 3.6), (0.8, 19)):
        for o in place("water_manhole_cover", T((x, y, 0.004)) @ Matrix.Scale(1.15, 4)):
            pass


def apartment_entrance(F, w):
    """Front door of the apartment house: stone porch, transom light, the double door chained from the inside."""
    M = MATS
    c = 3.4
    box(F, (0, 0.0, 0), (c - 0.95, 0.4, GROUND_H), M["brickB"]), box(F, (c + 0.95, 0.0, 0), (w, 0.4, GROUND_H), M["brickB"]), box(F, (c - 0.95, 0.0, 2.95), (c + 0.95, 0.4, GROUND_H), M["brickB"])
    for s in (-1, 1):
        box(F, (c + s * 0.95 - 0.16, -0.22, 0), (c + s * 0.95 + 0.16, 0.05, 2.95), M["stone"], 0.02)
    box(F, (c - 1.25, -0.34, 2.95), (c + 1.25, 0.05, 3.35), M["stone"], 0.02), box(F, (c - 1.2, -0.75, 0), (c + 1.2, 0.3, 0.28), M["stone"], 0.02)
    text(F @ T((c, -0.36, 3.15)), "214 CANNERY", 0.20, M["signW"], depth=0.01)
    box(F, (c - 0.80, 0.18, 2.42), (c + 0.80, 0.22, 2.90), M["amberpane"])
    for s in (-1, 1):
        a, b = sorted((c + s * 0.02, c + s * 0.80))
        box(F, (a, 0.12, 0.28), (b, 0.19, 2.40), M["wood"], 0.01), box(F, (a + 0.14, 0.10, 1.25), (b - 0.14, 0.125, 2.22), M["amberpane"]), box(F, (a + 0.14, 0.10, 0.45), (b - 0.14, 0.13, 1.05), M["wood"], 0.02)
        for k in range(4):
            tube([F @ Vector((a + 0.18 + k * 0.14, 0.085, 1.25)), F @ Vector((a + 0.18 + k * 0.14, 0.085, 2.22))], 0.010, M["steel"])
        box(F, (c + s * 0.08 - 0.015, 0.04, 1.02), (c + s * 0.08 + 0.015, 0.12, 1.24), M["steel"], 0.008)
    for x, z in ((0.55, 1.2), (1.45, 1.2)):                                   # boarded ground-floor windows
        box(F, (x - 0.36, -0.03, z), (x + 0.36, 0.05, z + 1.5), M["black"])
        for k in range(4):
            box(F @ T((x, -0.06, z + 0.2 + k * 0.36)) @ Matrix.Rotation(math.radians((5, -4, 7, -6)[k]), 4, "Y"), (-0.46, -0.03, -0.09), (0.46, 0.0, 0.09), M["wood"], 0.004)
    lamp("SPOT", F @ Vector((c, -0.55, 2.85)), 260, (1, 0.66, 0.36), 0.06, F @ Vector((c, -0.5, 0)), 140, 0.7)
    lamp("POINT", F @ Vector((c, 0.6, 1.9)), 60, (1, 0.62, 0.32), 0.2)
    box(F, (c - 0.8, 0.9, 0), (c + 0.8, 0.95, 2.9), M["interior"])


def set_street():
    ground()
    R = lambda y: T((WALL, y, 0)) @ RZ(-90)      # right side, local +x runs towards -y
    L = lambda y: T((-WALL, y, 0)) @ RZ(90)      # left side, local +x runs towards +y
    M = MATS
    # right side
    building(R(4), 4, 3, M["brickC"], M["stone"], ground=None)
    shop(R(4), 0, 6, "CORVIN PHARMACY", M["signG"], M["stone"], "broken", (0.8, 0.95, 0.85))
    blade_sign(R(-1.95), "DRUGS", 4.3, M["neonG"], (0.1, 1, 0.45), 0.5, 45)
    shop(R(4), 6, 6, "VIDEO CELLAR", M["signW"], M["stone"], "shutter")
    building(R(13), 3, 4, M["brickA"], M["stone"], 0.2)
    shop(R(13), 0, 9, "MARLOWE'S DINER", M["neonR"], M["stone"], "lit", (1, 0.72, 0.42), ("OPEN 24 HRS", M["neonB"], (0.1, 0.42, 1)), "bar")
    building(R(25), 4, 5, M["brickB"], M["stone"], 0.25)
    apartment_entrance(R(25), 5.0)
    shop(R(25), 5, 7, "HOTEL ALDER", M["signW"], M["stone"], "lit", (1, 0.62, 0.32), None, "bar")
    building(R(40), 5, 4, M["brickC"], M["stone"], 0.1, "wall")
    blade_sign(R(17), "HOTEL", 4.6, M["neonR"], (1, 0.06, 0.05), 0.72, 110)
    # left side, split by the alley
    building(L(-6), 6, 4, M["brickB"], M["stone"], 0.1)
    shop(L(-6), 0, 6, "", M["signW"], M["stone"], "shutter")
    shop(L(-6), 6, 5, "BOOKS", M["signW"], M["stone"], "dark")
    shop(L(-6), 11, 7, "PAWN & LOAN", M["signW"], M["stone"], "shutter")
    building(L(ALLEY[1]), 4, 4, M["brickA"], M["stone"], 0.15)
    shop(L(ALLEY[1]), 0, 6, "THE NIGHTJAR", M["neonO"], M["stone"], "lit", (1, 0.45, 0.22), ("BAR", M["neonB"], (0.1, 0.42, 1)), "bar")
    shop(L(ALLEY[1]), 6, 6, "SHOE REPAIR", M["signW"], M["stone"], "shutter")
    building(L(27.6), 4, 5, M["brickC"], M["stone"], 0.1, "wall")
    building(T((-9, 40, 0)), 6, 6, M["brickB"], M["stone"], 0.2, "wall")

    # the south end is walled off by an old warehouse behind the quarantine fence
    building(T((11, -14, 0)) @ RZ(180), 7, 4, M["brickC"], M["stone"], 0.12, "wall")
    for x, a in ((-4.6, 3), (-2.3, -4), (0.0, 2), (2.3, 5), (4.6, -3)):
        place("concrete_road_barrier", T((x, -8.6, 0)) @ RZ(a), ["concrete_road_barrier_LOD0"])
    street_light(4.6, -10.5, True)
    # light on the pavement behind the bus: this way to the tram hill
    lamp("SPOT", (-5.2, 28.5, 5.5), 1500, (1, 0.62, 0.28), 0.2, (-5.3, 23.5, 0.2), 80, 0.7)
    # wrecks and roadblock
    sedan(T((1.4, 11.0, 0)) @ RZ(38), M["policepaint"], police=True)
    sedan(T((-2.7, 16.6, 0)) @ RZ(172), M["cartan"])
    sedan(T((2.9, 19.4, 0)) @ RZ(-14), M["char"], burnt=True)
    sedan(T((-2.95, 0.2, 0)) @ RZ(3), M["carred"])
    place("covered_car", T((2.95, 1.6, 0)) @ RZ(180))
    bus(T((1.2, 25.6, 0)) @ RZ(-11))                                       # leaves the left pavement free: the way to the tram hill
    for x, y, a in ((-3.1, 21.7, 8), (-1.3, 22.1, -6), (0.5, 21.9, 12)):
        place("concrete_road_barrier", T((x, y, 0)) @ RZ(a), ["concrete_road_barrier_LOD0"])
    flames((2.9, 18.7, 0.85), 1.5, 2.3, 7, 900)
    flames((-2.4, 24.0, 0.05), 1.3, 1.9, 5, 700)
    place("barrel_03", T((4.6, 23.2, 0.15)))
    place("Barrel_01", T((3.5, 22.6, 0.0)) @ RZ(40))

    for x, y, on in ((-4.6, 5.4, True), (4.6, 14.6, True), (-4.6, 22.5, False), (4.6, -3.0, True)):
        street_light(x, y, on)
    traffic_light(-4.45, 10.4)
    place("fire_hydrant", T((4.75, 7.6, 0.15)) @ RZ(-90), ["fire_hydrant_aged"])
    place("utility_box_02", T((-6.05, 0.8, 0.15)) @ RZ(90))
    place("utility_box_01", T((6.2, 12.4, 0.15)) @ RZ(-90))
    trash_pile(T((5.5, 4.6, 0.15)) @ RZ(90), 6, 0.55)
    trash_pile(T((-5.6, 9.9, 0.15)) @ RZ(90), 5, 0.45)
    can(T((5.8, 5.9, 0.15)), rust=True)
    for x, y, z, a in ((-5.2, 8.9, 0.15, 20), (-5.35, 8.95, 0.45, 65), (5.0, 3.6, 0.15, 10)):
        place("cardboard_box_01", T((x, y, z)) @ RZ(a) @ Matrix.Scale(1.1, 4))
    for x, y, a in ((0.4, 14.8, 0), (-0.7, 18.1, 0)):
        place("old_tyre", T((x, y, 0.12)) @ Matrix.Rotation(math.pi / 2, 4, "X"))
    # police tape between the traffic light and the roadblock
    for z in (0.95, 0.99, 1.03):
        tube([(-4.4, 10.4, z), (-0.2, 11.9, z - 0.05)], 0.018, M["tape"], sag=0.16)
    for a, b in (((-6.5, 6, 8.4), (6.5, 9, 9.0)), ((-6.5, 7, 7.6), (6.5, 16, 8.2)), ((-6.5, 18, 9), (6.5, 14, 8)), ((-6.5, 25, 8), (6.5, 27, 9)), ((-6.5, 1, 9.2), (6.5, 3, 8.3))):
        tube([a, b], 0.014, M["black"], sag=0.7)
    litter([(-ROAD, ROAD, 0, 24, 0), (-WALL, -ROAD - 0.3, 0, 24, 0.15), (ROAD + 0.3, WALL, 0, 24, 0.15), (-22, -7, *ALLEY, 0.10)], 260)


def set_alley():
    y0, y1 = ALLEY
    M = MATS
    N = T((-WALL - 18, y1, 0))                   # north wall, faces -y
    S = T((-WALL, y0, 0)) @ RZ(180)              # south wall, faces +y
    building(N, 6, 4, M["brickC"], M["concrete"], 0.18, "wall", False, "sparse")
    building(S, 6, 4, M["brickB"], M["concrete"], 0.18, "wall", False, "sparse")
    box(Matrix(), (-24.8, y0 - 1, 0), (-24.4, y1 + 1, 14), M["brickA"])
    fire_escape(N @ T((12.2, 0, 0)), 4.2, 4)
    # back door of the bar with a caged lamp
    D = N @ T((5.9, 0, 0.10))
    box(D, (-0.62, -0.10, 0), (0.62, 0.05, 2.28), M["frame"], 0.02)
    box(D, (-0.50, -0.13, 0.04), (0.50, -0.05, 2.18), M["dumpgreen"], 0.01)
    box(D, (0.34, -0.17, 1.0), (0.40, -0.12, 1.14), M["steel"], 0.01)
    box(D, (-0.9, -1.0, -0.02), (0.9, 0, 0.10), M["concrete"], 0.02)
    box(D, (-0.8, -0.85, 2.62), (0.8, 0, 2.68), M["frame"])
    box(D, (-0.09, -0.36, 2.46), (0.09, -0.20, 2.60), M["bulb"], 0.05)
    lamp("SPOT", D @ Vector((0, -0.30, 2.42)), 420, (1, 0.62, 0.30), 0.07, D @ Vector((0, -0.75, 0)), 140, 0.7)
    text(D @ T((0, -0.14, 1.62)), "NO EXIT", 0.17, M["white"], depth=0.004)
    # cold flood lamp deeper in, on the south wall
    box(S, (12.3, -0.32, 4.1), (12.7, -0.02, 4.28), M["frame"], 0.02)
    box(S, (12.34, -0.30, 4.07), (12.66, -0.06, 4.10), M["tubelight"])
    lamp("SPOT", S @ Vector((12.5, -0.25, 4.0)), 420, (0.62, 0.80, 1.0), 0.08, S @ Vector((12.3, -1.6, 0)), 130, 0.7)
    dumpster(T((-14.9, y1 - 0.75, 0.10)) @ RZ(3), M["dumpgreen"])
    trash_pile(T((-16.5, y1 - 0.5, 0.10)), 6, 0.35)
    trash_pile(T((-11.6, y0 + 0.5, 0.10)), 4, 0.4)
    can(T((-13.0, y0 + 0.5, 0.10)))
    can(T((-17.9, y0 + 0.5, 0.10)) @ RZ(200), rust=True)
    for i, (dx, dz, a) in enumerate(((0, 0, 12), (0.5, 0, -20), (0.2, 0.3, 40))):
        place("cardboard_box_01", T((-15.6 + dx, y0 + 0.45, 0.10 + dz)) @ RZ(a))
    place("wooden_crate_01", T((-9.6, y1 - 0.5, 0.10)) @ RZ(8) @ Matrix.Scale(1.2, 4))
    place("plastic_crate_01", T((-9.5, y1 - 0.5, 0.50)) @ RZ(30))
    for x, z in ((5.0, 5.4), (11.2, 5.2)):
        place("exterior_aircon_unit", S @ T((x, -0.28, z)), ["exterior_aircon_unit_rusted"])
    place("power_box_01", S @ T((7.6, -0.02, 1.7)), ["power_box_01_box", "power_box_01_door"])
    for x in (3.1, 9.4, 16.5):
        tube([S @ Vector((x, -0.09, 0.1)), S @ Vector((x, -0.09, 15))], 0.055, M["pole"])
    tube([S @ Vector((0.4, -0.06, 2.9)), S @ Vector((17.5, -0.06, 2.9))], 0.03, M["pole"])
    for a, b in (((-10, y0, 6.4), (-12, y1, 7.0)), ((-14, y0, 8.4), (-13, y1, 7.8)), ((-17, y0, 6.6), (-18, y1, 7.4))):
        tube([a, b], 0.012, M["black"], sag=0.3)


def lighting():
    w = bpy.data.worlds.new("night")
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value = (0.10, 0.16, 0.26, 1)
    bg.inputs[1].default_value = 0.10
    lamp("AREA", (-5, 6, 22), 900, (0.45, 0.62, 1.0), 14, (0, 14, 0))
    # a breath of town glow on the far façades, so that lit windows sit in walls and not in the air
    lamp("AREA", (0, 27.5, 13), 900, (1, 0.62, 0.36), 9, (0, 40, 7))
    lamp("AREA", (0, -5, 13), 420, (0.6, 0.72, 1.0), 9, (0, -14, 7))
    lamp("AREA", (-15, 13.8, 17), 420, (0.45, 0.62, 1.0), 4, (-15, 13.8, 0))


def camera(name):
    loc, target, lens = CAMERAS[name]
    d = bpy.data.cameras.new(name)
    d.lens, d.clip_start, d.clip_end = lens, 0.05, 120
    o = add(name, d, T(loc))
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y")
    bpy.context.scene.camera = o
    return o


def render(cam, size, samples, threads, out):
    s = bpy.context.scene
    r, c = s.render, s.cycles
    r.engine, c.device = "CYCLES", "CPU"
    r.resolution_x, r.resolution_y = size
    r.threads_mode, r.threads = "FIXED", threads
    r.use_persistent_data = True
    c.samples, c.use_adaptive_sampling, c.adaptive_threshold = samples, True, 0.02
    c.use_denoising, c.denoiser = True, "OPENIMAGEDENOISE"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transparent_max_bounces = 6, 2, 3, 12
    c.sample_clamp_indirect, c.caustics_reflective, c.caustics_refractive = 4.0, False, False
    s.view_layers[0].use_pass_z = True
    img = r.image_settings
    if hasattr(img, "media_type"):
        img.media_type = "MULTI_LAYER_IMAGE"
    img.file_format, img.color_depth = "OPEN_EXR_MULTILAYER", "16"
    r.filepath = str(out / f"{cam}.exr")
    o = camera(cam)
    bpy.context.view_layer.update()
    bpy.ops.render.render(write_still=True)
    info = {"matrix_world": [list(row) for row in o.matrix_world], "lens_mm": o.data.lens, "sensor_mm": 36, "size": size,
            "fov_x_deg": math.degrees(o.data.angle_x)}
    (out / f"{cam}.json").write_text(json.dumps(info, indent=1))


def main():
    global ASSETS
    p = argparse.ArgumentParser()
    p.add_argument("assets", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--cam", nargs="+", choices=CAMERAS, default=list(CAMERAS))
    p.add_argument("--size", default="960x540")
    p.add_argument("--samples", type=int, default=16)
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--save-blend", action="store_true")
    a = p.parse_args()
    ASSETS = a.assets.resolve()
    a.out.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    make_materials()
    set_street()
    set_alley()
    lighting()
    street_story.dress(ASSETS)
    if a.save_blend:
        bpy.ops.wm.save_as_mainfile(filepath=str((a.out / "street.blend").resolve()))
    for cam in a.cam:
        render(cam, [int(v) for v in a.size.split("x")], a.samples, a.threads, a.out.resolve())


if __name__ == "__main__":
    main()
