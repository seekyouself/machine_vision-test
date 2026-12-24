"""Modelling kit for the street set: materials, asset placement, buildings, vehicles, props."""
import math
import random
from pathlib import Path

import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

T, RZ = Matrix.Translation, lambda deg: Matrix.Rotation(math.radians(deg), 4, "Z")
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
CJK_FONT = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"      # 立体字里出现汉字时自动换这只字体
ROAD, WALL = 4.0, 6.5          # half-widths: kerb line and building line
GROUND_H, FLOOR_H = 3.8, 3.0
ALLEY = (12.0, 15.6)           # y range of the alley on the left side
rnd = random.Random(7)

ASSETS = Path()                # set by build_street.main
GOODS = []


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
    if not world:
        wpos = n.new("ShaderNodeNewGeometry").outputs["Position"]
        streak = n.noise(n.new("ShaderNodeVectorMath", {0: wpos, 1: (2.6, 2.6, 0.16)}, operation="MULTIPLY").outputs[0], 1.0, 6)
        col = n.mix(n.math("MULTIPLY", n.ramp(streak, 0.48, 0.72), 0.6), col, (0.016, 0.015, 0.013, 1))
        height = n.new("ShaderNodeSeparateXYZ", {0: wpos}).outputs[2]
        base = n.math("MULTIPLY", n.ramp(n.math("ADD", height, n.math("MULTIPLY", dirt, 0.6)), 1.3, 0.1), 0.6)
        col = n.mix(base, col, (0.014, 0.014, 0.012, 1))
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
    wear = n.math("ADD", n.math("MULTIPLY", n.noise(pos, 38.0, 10), 0.75), n.math("MULTIPLY", n.noise(pos, 1.3, 3), 0.25))
    keep = n.math("MULTIPLY", n.ramp(wear, 0.40, 0.47), 0.85)
    body = n.new("ShaderNodeBsdfPrincipled", {"Base Color": (0.30, 0.29, 0.25, 1), "Roughness": 0.25})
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
    han = any("\u4e00" <= ch <= "\u9fff" or "\u3000" <= ch <= "\u303f" or "\uff00" <= ch <= "\uffef" for ch in s)
    c.font = bpy.data.fonts.load(CJK_FONT if han else FONT, check_existing=True)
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
        for z in (1.68, 2.08):
            box(F, (x0 + 0.3, 3.75, z - 0.03), (x1 - 0.5, 4.08, z), MATS["wood"])
        box(F, (x0 + 0.3, 4.05, 1.25), (x1 - 0.5, 4.09, 2.55), MATS["mirror"])
        for i in range(int(w * 5) - 4):
            cylinder(F @ T((x0 + 0.4 + i * 0.19, 3.9, 1.7 + 0.4 * (i % 2))), 0.035, rnd.uniform(0.2, 0.3), rnd.choice(GOODS), 0.02, 8)
    if state in ("lit", "broken"):
        k = 1.0 if state == "lit" else 0.35
        for i in range(max(1, int(w // 2.5))):
            x = x0 + (i + 0.5) * w / max(1, int(w // 2.5))
            box(F, (x - 0.6, 1.4, 2.93), (x + 0.6, 1.6, 2.98), MATS["tubelight"] if state == "lit" else dark)
            lamp("AREA", F @ Vector((x, 1.5, 2.88)), 75 * k, light, 0.9, F @ Vector((x, 1.0, 0)))
    if neon:
        s, m, col = neon
        text(F @ T((a + (b - door_w - a) / 2, -0.07, 1.95)), s, 0.40, m, neon=True)
        lamp("POINT", F @ Vector((a + (b - door_w - a) / 2, -0.35, 1.95)), 9, col, 0.25)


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
        o["flame"] = True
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


