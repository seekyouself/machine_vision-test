"""Interior sets for the fixed cameras: caretaker's office, apartment hall, storage, hotel lobby.

    python render_rooms.py <asset_dir> <out_dir> --cam office1 hall2 ... --size 1280x720 --samples 64
    python render_rooms.py <asset_dir> <out_dir> --room office --save-blend

Rooms use the game's floor coordinates: at(x, z) maps to Blender (x, -z). Furniture faces +z at rot 0.
"""
import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

import kit
from kit import MATS, RZ, T, Nodes, add, box, cylinder, lamp, mesh, new_mat, plain, rnd, text, textured, tube
from vehicles import lathe

RX = lambda a: Matrix.Rotation(math.radians(a), 4, "X")
RY = lambda a: Matrix.Rotation(math.radians(a), 4, "Y")
S = lambda k: Matrix.Scale(k, 4)
at = lambda x, z, y=0.0, rot=0.0: T((x, -z, y)) @ RZ(rot)
PRINTS = None

# name: (position, target, focal length); game coordinates x, y (up), z
CAMERAS = {
    "office1": ((2.72, 2.40, 2.20), (-0.95, 0.62, -0.95), 23), "office2": ((-2.72, 2.30, 2.15), (1.75, 0.62, -0.75), 23),
    "hall1": ((2.55, 2.42, 0.72), (-5.0, 0.50, -0.12), 27), "hall2": ((-2.45, 2.42, -0.72), (5.6, 0.55, 0.12), 27), "hall3": ((6.35, 2.50, 0.85), (5.85, 0.30, -4.3), 26), "hall4": ((5.10, 2.40, -6.70), (6.0, 0.40, -1.9), 22),
    "storage1": ((3.20, 2.62, 2.65), (-1.0, 0.45, -0.55), 23), "storage2": ((3.20, 2.45, -0.35), (-1.7, 0.60, -2.30), 23), "storage3": ((-3.20, 2.55, -2.70), (1.0, 0.45, 1.0), 21),
    "hotel1": ((5.15, 3.30, 4.15), (-1.5, 0.45, -0.55), 21), "hotel2": ((-5.05, 3.05, 0.00), (1.6, 0.55, -2.95), 22), "hotel3": ((-5.10, 3.20, 4.10), (1.7, 0.45, -0.5), 21),
}


# ---------------------------------------------------------------- materials
def printed(name, file, rough=0.8, tint=1.0, emit=0.0, coat=0.0, dirt=0.35, bump=0.0):
    """Image on a UV-mapped surface with a little grime."""
    if name in MATS:
        return MATS[name]
    m, n = new_mat(name)
    img = bpy.data.images.load(str(PRINTS / file), check_existing=True)
    col = n.new("ShaderNodeTexImage", {"Vector": n.new("ShaderNodeTexCoord").outputs["UV"]}, image=img, extension="REPEAT").outputs[0]
    base = n.mix(1.0, col, (tint, tint, tint, 1), "MULTIPLY")
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    base = n.mix(n.math("MULTIPLY", n.ramp(n.noise(pos, 2.3, 7), 0.45, 0.7), dirt), base, (0.02, 0.015, 0.01, 1))
    kw = {"Base Color": base, "Roughness": rough, "Coat Weight": coat, "Emission Color": col, "Emission Strength": emit}
    if bump:
        kw["Normal"] = n.new("ShaderNodeBump", {"Height": n.new("ShaderNodeRGBToBW", {0: col}).outputs[0], "Strength": bump, "Distance": 0.004}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", kw))
    return m


PAPERS = {"wall_olive.jpg": ((.080, .058, .024), (.330, .260, .135)), "wall_green.jpg": ((.030, .052, .036), (.120, .150, .095)), "wall_red.jpg": ((.105, .018, .014), (.270, .085, .045))}


def wallpaper(name, file, peel=0.5, tint=(1, 1, 1), width=0.62, plaster="damaged_plaster"):
    """Printed paper over plaster: peels in ragged patches, water-stained from the ceiling and the skirting."""
    m, n = new_mat(name)
    obj = n.new("ShaderNodeTexCoord").outputs["Object"]
    sep = n.new("ShaderNodeSeparateXYZ", {0: obj})
    img = lambda f, vec, non=False: _img(n, f, vec, non)
    uv = n.new("ShaderNodeCombineXYZ", {0: n.math("DIVIDE", sep.outputs[0], width), 1: n.math("DIVIDE", sep.outputs[2], width * 2)}).outputs[0]
    ground, figure = PAPERS.get(file, ((.18, .15, .09), (.34, .28, .16)))
    dv = n.new("ShaderNodeCombineXYZ", {0: n.math("DIVIDE", sep.outputs[2], .46), 1: n.math("DIVIDE", sep.outputs[0], .46)}).outputs[0]
    fig = n.ramp(n.new("ShaderNodeRGBToBW", {0: img(kit.ASSETS / "textures" / "floral_jacquard_Diffuse.jpg", dv)}).outputs[0], .043, .066)
    pat = n.mix(1.0, n.mix(fig, (*ground, 1), (*figure, 1)), (*tint, 1), "MULTIPLY")
    seam = n.ramp(n.math("ABSOLUTE", n.math("SUBTRACT", n.math("FRACT", n.math("DIVIDE", sep.outputs[0], .53)), .5)), .4965, .499)
    pat = n.mix(n.math("MULTIPLY", seam, .6), pat, (.03, .022, .012, 1))
    pv = n.new("ShaderNodeCombineXYZ", {0: n.math("DIVIDE", sep.outputs[0], 1.8), 1: n.math("DIVIDE", sep.outputs[2], 1.8)}).outputs[0]
    root = kit.ASSETS / "textures"
    pla = n.mix(1.0, img(root / f"{plaster}_Diffuse.jpg", pv), (0.62, 0.56, 0.46, 1), "MULTIPLY")
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    height = n.new("ShaderNodeSeparateXYZ", {0: pos}).outputs[2]
    ragged = n.math("ADD", n.math("MULTIPLY", n.noise(pos, 1.1, 2), 0.72), n.math("MULTIPLY", n.noise(pos, 9.0, 8), 0.28))
    ragged = n.math("ADD", ragged, n.math("MULTIPLY", n.ramp(height, 1.5, 2.8), 0.05))
    lim = 0.70 - 0.16 * peel
    gone = n.ramp(ragged, lim, lim + 0.008)
    lip = n.math("MULTIPLY", n.ramp(ragged, lim - 0.022, lim), n.math("SUBTRACT", 1.0, gone))
    col = n.mix(gone, n.mix(n.math("MULTIPLY", lip, 0.55), pat, (0.55, 0.48, 0.36, 1)), pla)
    streak = n.noise(n.new("ShaderNodeVectorMath", {0: pos, 1: (3.4, 3.4, 0.22)}, operation="MULTIPLY").outputs[0], 1.0, 7)
    damp = n.math("MULTIPLY", n.ramp(streak, 0.46, 0.70), n.math("ADD", 0.22, n.math("MULTIPLY", n.ramp(height, 1.4, 2.9), 0.55)))
    col = n.mix(damp, col, (0.045, 0.030, 0.014, 1))
    col = n.mix(n.math("MULTIPLY", n.ramp(n.noise(pos, 0.9, 6), 0.42, 0.72), 0.45), col, (0.030, 0.024, 0.014, 1))
    h = n.math("ADD", n.math("MULTIPLY", n.math("SUBTRACT", 1.0, gone), 0.5), n.math("MULTIPLY", lip, 0.9))
    h = n.math("ADD", h, n.math("MULTIPLY", n.noise(pos, 30, 5), 0.25))
    h = n.math("ADD", h, n.math("MULTIPLY", n.math("MULTIPLY", fig, n.math("SUBTRACT", 1.0, gone)), 0.22))
    nor = n.new("ShaderNodeBump", {"Height": h, "Strength": 0.7, "Distance": 0.006}).outputs[0]
    rough = n.new("ShaderNodeMix", {0: n.ramp(streak, 0.46, 0.7), 2: 0.72, 3: 0.40}).outputs[0]
    rough = n.math("SUBTRACT", rough, n.math("MULTIPLY", fig, .26))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": rough, "Normal": nor}))
    return m


def _img(n, path, vec, non=False):
    im = bpy.data.images.load(str(path), check_existing=True)
    if non:
        im.colorspace_settings.name = "Non-Color"
    return n.new("ShaderNodeTexImage", {"Vector": vec}, image=im).outputs[0]


def polished(name, tex, size, tint, rough=(0.22, 0.55), coat=0.3, axis=None):
    """Varnished wood or stone with worn gloss, scratches and dust in the corners."""
    m, n = new_mat(name)
    obj = n.new("ShaderNodeTexCoord").outputs["Object"]
    vec = n.new("ShaderNodeVectorMath", {0: obj, 1: (1 / size,) * 3}, operation="MULTIPLY").outputs[0]
    if axis:
        vec = n.new("ShaderNodeVectorRotate", {"Vector": vec, "Angle": math.pi / 2}, rotation_type=f"{axis}_AXIS").outputs[0]
    elif tex in surface.GRAIN:                                               # grain follows the length of each piece: upright on posts, level on rails
        s, f = n.new("ShaderNodeSeparateXYZ", {0: vec}).outputs, n.new("ShaderNodeSeparateXYZ", {0: n.new("ShaderNodeTexCoord").outputs["Normal"]}).outputs
        side = n.math("GREATER_THAN", n.math("ABSOLUTE", f[0]), .6)
        across = n.new("ShaderNodeMix", {0: side, 2: s[0], 3: s[1]}).outputs[0]
        turned = n.new("ShaderNodeCombineXYZ", {0: s[2], 1: s[2], 2: across}).outputs[0]
        piece = n.new("ShaderNodeAttribute", attribute_type="OBJECT", attribute_name="upright" if surface.GRAIN[tex] == "level" else "level").outputs["Fac"]
        vec = n.mix(piece, vec, turned)
    im = lambda k: bpy.data.images.load(str(kit.ASSETS / "textures" / f"{tex}_{k}.jpg"), check_existing=True)
    nrm = im("nor_gl")
    nrm.colorspace_settings.name = "Non-Color"
    boxed = lambda i: n.new("ShaderNodeTexImage", {"Vector": vec}, image=i, projection="BOX", projection_blend=0.08).outputs[0]
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    dirt = n.ramp(n.noise(pos, 1.7, 7), 0.40, 0.72)
    raw = boxed(im("Diffuse"))                                               # deeper grain: the dark pores drop, the light bands stay
    raw = n.mix(1.0, raw, n.new("ShaderNodeMapRange", {0: n.math("DIVIDE", n.new("ShaderNodeRGBToBW", {0: raw}).outputs[0], surface._mean(tex)), **({1: .80, 2: 1.20, 3: .30, 4: 1.75} if "veneer" in tex or tex == "dark_wood" else {1: .55, 2: 1.45, 3: .55, 4: 1.45})}).outputs[0], "MULTIPLY")
    col = n.mix(1.0, raw, (*tint, 1), "MULTIPLY")
    col = n.mix(n.math("MULTIPLY", dirt, 0.40), col, (0.018, 0.013, 0.008, 1))
    r = n.new("ShaderNodeMix", {0: n.math("ADD", n.math("MULTIPLY", dirt, 0.8), n.math("MULTIPLY", n.noise(pos, 24, 6), 0.2)), 2: rough[0], 3: rough[1]}).outputs[0]
    nor = n.new("ShaderNodeNormalMap", {"Color": boxed(nrm), "Strength": 1.3}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": r, "Normal": nor, "Coat Weight": coat, "Coat Roughness": 0.25}))
    return m


def stain(name, col, rough, lo=0.72, warp=1.4, alpha=1.0, scale=4.0, drip=False):
    m, n = new_mat(name)
    g = n.new("ShaderNodeTexCoord").outputs["UV"]
    d = n.new("ShaderNodeVectorMath", {0: g, 1: (0.5, 0.5, 0)}, operation="DISTANCE").outputs["Value"]
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    p2 = n.new("ShaderNodeVectorMath", {0: pos, 1: (1, 1, 0.16 if drip else 1)}, operation="MULTIPLY").outputs[0]
    r = n.math("ADD", n.math("MULTIPLY", d, 2.0), n.math("MULTIPLY", n.math("SUBTRACT", n.noise(p2, scale, 7), 0.5), warp))
    mask = n.math("MULTIPLY", n.ramp(r, lo, lo - (0.35 if drip else 0.08)), alpha)
    body = n.new("ShaderNodeBsdfPrincipled", {"Base Color": (*col, 1), "Roughness": rough})
    n.surface(n.new("ShaderNodeMixShader", {0: mask, 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: body.outputs[0]}))


def drape(name, col):
    m, n = new_mat(name)
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    c = n.mix(n.ramp(n.noise(pos, 2.0, 6), 0.40, 0.72), (*col, 1), tuple(v * 0.3 for v in col) + (1,))
    a = n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": 0.92, "Sheen Weight": 0.25})
    b = n.new("ShaderNodeBsdfTranslucent", {"Color": c})
    n.surface(n.new("ShaderNodeMixShader", {0: 0.22, 1: a.outputs[0], 2: b.outputs[0]}))


def materials():
    kit.glass_mat()
    plain("black", (0.010, 0.010, 0.011), 0.6)
    plain("iron", (0.045, 0.045, 0.048), 0.42, 0.9), plain("steel", (0.42, 0.42, 0.43), 0.30, 1.0), plain("chrome", (0.6, 0.6, 0.6), 0.12, 1.0)
    plain("brass", (0.52, 0.33, 0.11), 0.26, 1.0), plain("oldbrass", (0.24, 0.155, 0.06), 0.42, 1.0), plain("copper", (0.35, 0.13, 0.06), 0.4, 1.0)
    plain("rubber", (0.016, 0.016, 0.016), 0.8), plain("ink", (0.015, 0.014, 0.014), 0.5), plain("bakelite", (0.018, 0.013, 0.011), 0.16, coat=0.8)
    plain("paper", (0.50, 0.45, 0.33), 0.85), plain("shade", (0.55, 0.42, 0.24), 0.8), plain("porcelain", (0.62, 0.60, 0.54), 0.15, coat=0.6)
    plain("enamel", (0.05, 0.10, 0.075), 0.28, coat=0.6), plain("enamelred", (0.20, 0.018, 0.014), 0.30, coat=0.5), plain("white", (0.55, 0.54, 0.50), 0.4)
    plain("cork", (0.22, 0.12, 0.055), 0.95), plain("shard", (0.30, 0.38, 0.36), 0.04, 0.3, coat=1.0), plain("twig", (0.05, 0.035, 0.02), 0.9)
    plain("mirror", (0.50, 0.50, 0.47), 0.06, 1.0)
    polished("redmetal", "blue_metal_plate", 1.3, (0.50, 0.075, 0.055), (0.22, 0.55), 0.4)
    m, n = new_mat("pane")                                                  # filthy window glass: no sharp gloss, so no fireflies
    grime = n.math("ADD", 0.25, n.math("MULTIPLY", n.noise(n.new("ShaderNodeNewGeometry").outputs["Position"], 5.0, 7), 0.6))
    n.surface(n.new("ShaderNodeMixShader", {0: grime, 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: n.new("ShaderNodeBsdfDiffuse", {"Color": (0.05, 0.06, 0.07, 1)}).outputs[0]}))
    for name, c, e in (("bulb", (1, 0.68, 0.34), 28), ("bulbcold", (0.75, 0.88, 1), 14), ("exitglow", (0.05, 1, 0.35), 2.6), ("redglow", (1, 0.04, 0.02), 9),
                       ("dial", (1, 0.72, 0.36), 1.6), ("flame", (1, 0.55, 0.16), 26), ("night", (0.05, 0.09, 0.16), 0.55), ("neonspill", (1, 0.05, 0.05), 1.3)):
        plain(name, c, 0.4, emit=e)
    m, n = new_mat("greenglass")
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": (0.01, 0.16, 0.07, 1), "Roughness": 0.08, "Coat Weight": 1.0, "Transmission Weight": 0.35, "Emission Color": (0.03, 0.42, 0.16, 1), "Emission Strength": 0.35}))
    m, n = new_mat("opal")
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": (0.8, 0.7, 0.5, 1), "Roughness": 0.3, "Emission Color": (1, 0.62, 0.28, 1), "Emission Strength": 5.5}))
    m, n = new_mat("opaloff")
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": (0.42, 0.38, 0.30, 1), "Roughness": 0.25, "Coat Weight": 0.6}))
    wallpaper("paperolive", "wall_olive.jpg", 0.55), wallpaper("papergreen", "wall_green.jpg", 0.75, (1.25, 1.2, 1.1)), wallpaper("paperred", "wall_red.jpg", 0.42, (1.0, 0.95, 0.9), 0.74)
    polished("panelwood", "dark_wood", 1.1, (0.36, 0.32, 0.27)), polished("panelwoodH", "dark_wood", 1.1, (0.32, 0.285, 0.24), axis="Y")
    polished("doorwood", "walnut_veneer", 1.4, (0.40, 0.31, 0.24), (0.2, 0.5)), polished("mahogany", "black_walnut_veneer_01", 1.3, (0.66, 0.44, 0.32), (0.12, 0.45), 0.5)
    polished("floorwood", "old_wooden_floor_02", 1.9, (0.55, 0.47, 0.39), (0.20, 0.62), 0.25), polished("hallfloor", "wood_floor_worn", 2.2, (0.34, 0.29, 0.25), (0.16, 0.6), 0.3)
    polished("bench", "rough_wood", 1.0, (0.75, 0.60, 0.45), (0.5, 0.85), 0.0), polished("marbletop", "marble_01", 1.2, (0.42, 0.38, 0.33), (0.06, 0.3), 0.6)
    polished("checker", "checkered_pavement_tiles", 2.4, (0.72, 0.66, 0.56), (0.06, 0.42), 0.5), polished("ironplate", "metal_plate_02", 1.0, (0.35, 0.36, 0.36), (0.3, 0.6), 0.0)
    polished("greenmetal", "rusty_metal_04", 1.5, (0.32, 0.44, 0.36), (0.3, 0.6), 0.1), polished("bluemetal", "blue_metal_plate", 1.5, (0.6, 0.6, 0.55), (0.35, 0.6), 0.1)
    textured("ceil", "plastered_wall_04", 2.6, (0.42, 0.38, 0.30)), textured("ceilwet", "damaged_plaster", 2.4, (0.50, 0.46, 0.37)), textured("concfloor", "concrete_floor_worn_001", 2.6, (0.50, 0.48, 0.44), wet=0.55, world=True)
    textured("concwall", "worn_plaster_wall", 2.6, (0.40, 0.46, 0.41)), textured("concbase", "concrete_wall_008", 2.6, (0.42, 0.42, 0.40)), textured("rust", "rusty_metal_02", 0.9, (0.75, 0.6, 0.5))
    textured("plastergrey", "damaged_plaster", 2.0, (0.55, 0.52, 0.44))
    for nme, c in (("velvetred", (0.16, 0.012, 0.012)), ("curtain", (0.24, 0.17, 0.09)), ("sheet", (0.42, 0.40, 0.34)), ("lace", (0.50, 0.46, 0.38))):
        drape(nme, c)
    stain("blood", (0.050, 0.002, 0.002), 0.07, 0.78, 1.4), stain("blooddry", (0.050, 0.006, 0.004), 0.35, 0.66, 2.0, 0.9, 6), stain("bloodwall", (0.055, 0.003, 0.002), 0.22, 0.70, 1.9, 0.95, 7, True)
    stain("soot", (0.006, 0.005, 0.004), 0.8, 0.85, 1.0, 0.75, 2.5), stain("damp", (0.030, 0.020, 0.009), 0.35, 0.85, 1.3, 0.7, 2.2), stain("puddle", (0.012, 0.012, 0.011), 0.03, 0.72, 1.1, 0.85, 2.0)


# ---------------------------------------------------------------- placing things
def _world(o, memo={}):
    w = o.matrix_basis.copy()
    if o.parent:
        w = _world(o.parent) @ o.matrix_parent_inverse @ w
    return w


LIB = {}


def library(name):
    if name not in LIB:
        with bpy.data.libraries.load(str(kit.ASSETS / "models" / name / f"{name}.blend")) as (src, dst):
            dst.objects = src.objects
        LIB[name] = [(o, _world(o)) for o in dst.objects if o and o.type == "MESH" and not o.name.startswith(("wdg", "Sphere_stash", "rig"))
                     and ("LOD" not in o.name or "LOD0" in o.name)]
    return LIB[name]


def put(name, M, only=None, skip=(), s=1.0, wall=False, mat=None):
    """Instance an asset standing on M (or hung against it when wall=True). Returns its height."""
    objs = [(o, w) for o, w in library(name) if (not only or any(k in o.name for k in ([only] if isinstance(only, str) else only))) and not any(k in o.name for k in skip)]
    if not objs:
        raise ValueError(f"{name}: no part matches {only}; has {[o.name for o, _ in library(name)]}")
    p = [w @ Vector(c) for o, w in objs for c in o.bound_box]
    lo, hi = (Vector([f(q[i] for q in p) for i in range(3)]) for f in (min, max))
    pivot = Vector(((lo.x + hi.x) / 2, hi.y if wall else (lo.y + hi.y) / 2, (lo.z + hi.z) / 2 if wall else lo.z))
    if not isinstance(M, Matrix):
        M = at(*M)
    for o, w in objs:
        c = o.copy()
        c.parent, c.animation_data_clear()
        c.parent = None
        for mod in list(c.modifiers):
            if mod.type == "ARMATURE":
                c.modifiers.remove(mod)
        c.matrix_world = M @ S(s) @ T(-pivot) @ w
        if mat:
            for sl in c.material_slots:
                sl.link, sl.material = "OBJECT", MATS[mat]
        bpy.context.scene.collection.objects.link(c)
    return (hi.z - lo.z) * s


def quad(M, w, h, mat, rep=(1, 1), bend=0.0, seg=1):
    """UV-mapped sheet in M's local XZ plane facing -Y, centred; `bend` curls it."""
    v, f, uv = [], [], []
    for i in range(seg + 1):
        for j in range(seg + 1):
            a, b = i / seg, j / seg
            v.append(((a - .5) * w, -bend * ((a - .5) ** 2 + (b - .5) ** 2) * 4 * (0.6 + 0.4 * math.sin(3 * a + 2 * b)), (b - .5) * h))
            uv.append((a * rep[0], b * rep[1]))
    k = seg + 1
    f = [(i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1) for i in range(seg) for j in range(seg)]
    o = mesh("quad", v, f, M, MATS[mat], smooth=seg > 1)
    layer = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        layer.data[lp.index].uv = uv[lp.vertex_index]
    return o


def flat(x, z, y, w, h, mat, rot=0.0, **k):
    return quad(at(x, z, y, rot) @ RX(-90), w, h, mat, **k)


def papers(x, z, y, n, spread, kinds=("doc0", "doc1", "doc2", "doc3")):
    for i in range(n):
        k = kinds[rnd.randrange(len(kinds))]
        big = k == "newspaper"
        flat(rnd.gauss(x, spread), rnd.gauss(z, spread), y + 0.004 + i * 0.0012, 0.34 if big else 0.21, 0.48 if big else 0.297, k, rnd.uniform(0, 360), seg=4, bend=rnd.uniform(0.002, 0.014))


def debris(x, z, y, n, spread, mat="plastergrey", size=0.03):
    v, f = [], []
    for _ in range(n):
        F = at(rnd.gauss(x, spread), rnd.gauss(z, spread), y, rnd.uniform(0, 360))
        a, b, h = (size * rnd.uniform(0.2, 1.3) for _ in range(3))
        i = len(v)
        v += [tuple(F @ Vector(p)) for p in ((-a, -b, 0), (a, -b * .7, 0), (a * .8, b, 0), (-a, b * .8, 0), (-a * .7, -b * .8, h * .6), (a * .7, -b * .5, h * .5), (a * .5, b * .7, h * .6), (-a * .8, b * .5, h * .5))]
        f += [tuple(i + k for k in q) for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
    mesh("debris", v, f, Matrix(), MATS[mat])


# ---------------------------------------------------------------- architecture. Wall frames: x along, z up, room towards -y
def wall_frame(side, x0, z0, x1, z1):
    return {"N": lambda: at(x0, z0), "S": lambda: at(x1, z1, 0, 180), "W": lambda: at(x0, z1, 0, 90), "E": lambda: at(x1, z0, 0, -90)}[side]()


def moulding(F, a, b, z, steps, mat, up=True):
    """Stack of (height, projection) courses."""
    for h, d in steps:
        box(F, (a, -d, z), (b, 0.0, z + h), MATS[mat], min(h, d) * 0.35)
        z += h


def wainscot(F, a, b, h=0.98, mat="panelwood"):
    if b - a < 0.05:
        return
    box(F, (a, -0.022, 0), (b, 0, h), MATS[mat])
    moulding(F, a, b, 0, ((0.15, 0.045), (0.025, 0.034)), mat + "H")
    moulding(F, a, b, h, ((0.022, 0.034), (0.035, 0.056), (0.012, 0.040)), mat + "H")
    n = max(1, round((b - a) / 0.52))
    w = (b - a) / n
    for i in range(n):
        x0, x1 = a + i * w + 0.055, a + (i + 1) * w - 0.055
        if x1 - x0 < 0.06:
            continue
        z0, z1 = 0.25, h - 0.09
        for lo, hi in (((x0, z0), (x1, z0 + 0.018)), ((x0, z1 - 0.018), (x1, z1)), ((x0, z0), (x0 + 0.018, z1)), ((x1 - 0.018, z0), (x1, z1))):
            box(F, (lo[0], -0.040, lo[1]), (hi[0], -0.02, hi[1]), MATS[mat], 0.006)
        if x1 - x0 > 0.16:
            box(F, (x0 + 0.05, -0.036, z0 + 0.05), (x1 - 0.05, -0.02, z1 - 0.05), MATS[mat], 0.012)


def wall(F, length, h, paper, gaps=(), dado=True, crown=True, rail=False, base="panelwood"):
    """gaps: (centre, width, height, kind[, options]) for doors; (centre, width, height, 'window', sill) for windows."""
    x = 0.0
    for g in [*sorted(gaps), None]:
        e = g[0] - g[1] / 2 if g else length
        if e > x:
            box(F, (x, 0, 0), (e, 0.14, h), MATS[paper])
            if dado:
                wainscot(F, x, e, mat=base)
            else:
                moulding(F, x, e, 0, ((0.13, 0.025), (0.02, 0.018)), base + "H")
        if not g:
            break
        c, w, gh, kind, *opt = g
        a, b = c - w / 2, c + w / 2
        if kind == "window":
            sill = opt[0]
            box(F, (a, 0, 0), (b, 0.14, sill), MATS[paper])
            box(F, (a, 0, sill + gh), (b, 0.14, h), MATS[paper])
            if dado:
                wainscot(F, a, b, mat=base)
            window(F @ T((c, 0, sill)), w, gh, *opt[1:])
        else:
            box(F, (a, 0, gh), (b, 0.14, h), MATS[paper])
            DOORS[kind](F @ T((c, 0, 0)), w, gh, *opt)
        x = b
    if crown:
        moulding(F, 0, length, h - 0.15, ((0.04, 0.025), (0.055, 0.055), (0.055, 0.10)), base + "H")
    if rail:
        moulding(F, 0, length, h - 0.62, ((0.02, 0.018), (0.025, 0.030)), base + "H")


def casing(F, w, h, mat="panelwood", cw=0.11):
    for s in (-1, 1):
        x = s * (w / 2 + cw / 2 - 0.01)
        box(F, (x - cw / 2, -0.035, 0), (x + cw / 2, 0.10, h), MATS[mat], 0.008)
        box(F, (x - cw / 2 + 0.03, -0.048, 0.2), (x + cw / 2 - 0.03, -0.03, h), MATS[mat], 0.008)
        box(F, (x - cw / 2 - 0.008, -0.052, 0), (x + cw / 2 + 0.008, 0.02, 0.2), MATS[mat], 0.008)
    moulding(F, -w / 2 - cw - 0.02, w / 2 + cw + 0.02, h, ((0.10, 0.042), (0.025, 0.066), (0.03, 0.088)), mat + "H")


def knob(F, x, z, mat="brass", plate=True):
    if plate:
        box(F, (x - 0.028, -0.012, z - 0.13), (x + 0.028, 0.0, z + 0.09), MATS["oldbrass"], 0.004)
        cylinder(F @ T((x, -0.013, z - 0.075)) @ RX(90), 0.007, 0.004, MATS["black"], n=10)
    lathe(F @ T((x, 0, z)) @ RX(90), [(0.0, 0), (0.012, 0), (0.010, 0.030), (0.022, 0.036), (0.030, 0.050), (0.026, 0.064), (0.0, 0.070)], MATS[mat], 20)


def panel_leaf(F, w, h, mat="doorwood", layout=((0.24, 0.62), (0.92, 1.05), (1.16, 1.92))):
    box(F, (-w / 2, 0.02, 0.005), (w / 2, 0.06, h), MATS[mat])
    for z0, z1 in layout:
        for s in ((-1, 1) if z1 - z0 > 0.2 else (0,)):
            hw = w * 0.17 if s else w * 0.36
            cx = s * w * 0.215
            z1 = min(z1, h - 0.13)
            for lo, hi in (((cx - hw, z0), (cx + hw, z0 + 0.022)), ((cx - hw, z1 - 0.022), (cx + hw, z1)), ((cx - hw, z0), (cx - hw + 0.022, z1)), ((cx + hw - 0.022, z0), (cx + hw, z1))):
                box(F, (lo[0], 0.004, lo[1]), (hi[0], 0.022, hi[1]), MATS[mat], 0.006)
            if z1 - z0 > 0.2:
                box(F, (cx - hw + 0.055, 0.008, z0 + 0.055), (cx + hw - 0.055, 0.022, z1 - 0.055), MATS[mat], 0.012)


def door_wood(F, w, h, number=None, side=1, boarded=False, ajar=0):
    casing(F, w, h)
    if ajar:                                                               # forced: dark room behind, leaf hanging inwards
        box(F, (-w / 2, 0.85, 0), (w / 2, 0.9, h), MATS["black"])
        for x in (-w / 2 - 0.05, w / 2):
            box(F, (x, 0.1, 0), (x + 0.05, 0.9, h), MATS["black"])
        F = F @ T((-side * w / 2, 0.06, 0)) @ RZ(side * ajar) @ RY(side * 1.5) @ T((side * w / 2, 0, 0))
    panel_leaf(F, w, h)
    knob(F @ T((0, 0.02, 0)), side * w * 0.41, 1.02)
    box(F, (-w / 2, -0.01, 0), (w / 2, 0.08, 0.018), MATS["oldbrass"])
    if number:
        text(F @ T((0, 0.012, 1.70)), number, 0.085, MATS["brass"], depth=0.004)
        cylinder(F @ T((0, 0.02, 1.53)) @ RX(90), 0.009, 0.01, MATS["brass"], n=12)
    if boarded:
        for z, a in ((0.72, 5), (1.22, -7), (1.72, 4)):
            B = F @ T((0, -0.055, z)) @ RY(a)
            box(B, (-w * 0.72, -0.012, -0.075), (w * 0.72, 0.012, 0.075), MATS["bench"], 0.004)
            for s in (-1, 1):
                for q in (-0.03, 0.035):
                    cylinder(B @ T((s * w * 0.63, -0.012, q)) @ RX(90), 0.007, 0.004, MATS["iron"], n=8)


def door_metal(F, w, h, sign=None, mat="greenmetal"):
    for s in (-1, 1):
        box(F, (s * (w / 2 + 0.03) - 0.05, -0.03, 0), (s * (w / 2 + 0.03) + 0.05, 0.10, h + 0.06), MATS["ironplate"], 0.006)
    box(F, (-w / 2 - 0.08, -0.03, h), (w / 2 + 0.08, 0.10, h + 0.08), MATS["ironplate"], 0.006)
    box(F, (-w / 2, 0.02, 0.005), (w / 2, 0.07, h), MATS[mat], 0.004)
    box(F, (-w / 2 + 0.05, 0.008, 0.03), (w / 2 - 0.05, 0.022, 0.33), MATS["ironplate"], 0.003)
    box(F, (-0.14, 0.008, 1.36), (0.14, 0.022, 1.76), MATS["ironplate"], 0.004)
    box(F, (-0.10, 0.004, 1.40), (0.10, 0.012, 1.72), MATS["black"])
    for i in range(6):
        tube([F @ Vector((-0.10 + i * 0.04, 0.002, 1.40)), F @ Vector((-0.10 + i * 0.04, 0.002, 1.72))], 0.0012, MATS["steel"])
        tube([F @ Vector((-0.10, 0.002, 1.42 + i * 0.056)), F @ Vector((0.10, 0.002, 1.42 + i * 0.056))], 0.0012, MATS["steel"])
    for s in (-1, 1):
        for z in (0.25, 1.05, 1.85):
            cylinder(F @ T((-w / 2 + 0.005, 0.0, z)), 0.014, 0.12, MATS["steel"], n=10)
    tube([F @ Vector(p) for p in ((w * 0.36, 0.02, 0.92), (w * 0.36, -0.055, 0.94), (w * 0.36, -0.055, 1.16), (w * 0.36, 0.02, 1.18))], 0.011, MATS["steel"])
    box(F, (w * 0.36 - 0.03, 0.008, 1.22), (w * 0.36 + 0.03, 0.02, 1.32), MATS["brass"], 0.004)
    for i in range(14):
        a = i / 7 * math.pi
        cylinder(F @ T(((w / 2 - 0.03) * (1 if i % 2 else -1), 0.02, 0.12 + i * 0.14)) @ RX(90), 0.008, 0.006, MATS["steel"], n=8)
    if sign:
        box(F, (-0.24, -0.004, 1.86), (0.24, 0.02, 1.98), MATS["enamel"], 0.004)
        text(F @ T((0, -0.006, 1.92)), sign, 0.07, MATS["white"], depth=0.001)


def door_lift(F, w, h):
    """Elevator: brass surround, two sliding leaves stuck ajar, floor dial."""
    for s in (-1, 1):
        box(F, (s * (w / 2 + 0.09) - 0.10, -0.06, 0), (s * (w / 2 + 0.09) + 0.10, 0.10, h + 0.02), MATS["marbletop"], 0.01)
        box(F, (s * (w / 2 + 0.01) - 0.02, -0.075, 0), (s * (w / 2 + 0.01) + 0.02, 0.0, h), MATS["oldbrass"], 0.005)
    box(F, (-w / 2 - 0.19, -0.06, h), (w / 2 + 0.19, 0.10, h + 0.36), MATS["marbletop"], 0.01)
    moulding(F, -w / 2 - 0.22, w / 2 + 0.22, h + 0.36, ((0.03, 0.08), (0.03, 0.11)), "panelwoodH")
    box(F, (-w / 2, 0.9, 0), (w / 2, 0.95, h), MATS["black"])
    for s in (-1, 1):
        x0, x1 = (s * 0.055, s * (w / 2)) if s > 0 else (-w / 2, -0.055)
        box(F, (min(x0, x1), 0.02, 0.01), (max(x0, x1), 0.05, h), MATS["bluemetal"], 0.004)
        for i in range(3):
            z = 0.12 + i * (h - 0.2) / 3
            L = F
            for lo, hi in (((min(x0, x1) + 0.06, z), (max(x0, x1) - 0.06, z + 0.012)), ((min(x0, x1) + 0.06, z + (h - 0.2) / 3 - 0.08), (max(x0, x1) - 0.06, z + (h - 0.2) / 3 - 0.068))):
                box(L, (lo[0], 0.010, lo[1]), (hi[0], 0.022, hi[1]), MATS["oldbrass"], 0.003)
            for xx in (min(x0, x1) + 0.06, max(x0, x1) - 0.072):
                box(L, (xx, 0.010, z), (xx + 0.012, 0.022, z + (h - 0.2) / 3 - 0.068), MATS["oldbrass"], 0.003)
    D = F @ T((0, -0.062, h + 0.05))
    pts = [(0.24 * math.cos(t), 0, 0.24 * math.sin(t)) for t in (math.pi * i / 24 for i in range(25))]
    mesh("dial", [(0, 0, 0)] + pts, [tuple(range(26))], D, MATS["dial"])
    tube([D @ Vector(p) for p in pts], 0.012, MATS["brass"])
    for i in range(6):
        t = math.pi * (0.1 + 0.8 * i / 5)
        text(D @ T((0.195 * math.cos(t), -0.004, 0.195 * math.sin(t))), str(6 - i), 0.045, MATS["ink"], depth=0.001)
    t = math.pi * (0.1 + 0.8 * 3 / 5)
    tube([D @ Vector((0, -0.01, 0.0)), D @ Vector((0.16 * math.cos(t), -0.01, 0.16 * math.sin(t)))], 0.005, MATS["enamelred"])
    P = F @ T((w / 2 + 0.42, 0, 1.15))
    box(P, (-0.05, -0.036, -0.10), (0.05, 0, 0.10), MATS["oldbrass"], 0.005)
    for z, m in ((0.035, "bulb"), (-0.035, "black")):
        cylinder(P @ T((0, -0.036, z)) @ RX(90), 0.014, 0.007, MATS[m], n=16)


def door_glass(F, w, h):
    casing(F, w, h)
    box(F, (-w / 2, 0.10, 0), (w / 2, 0.12, h), MATS["neonspill"])
    for s in (-1, 1):
        L = F @ T((s * w / 4, 0, 0))
        q = w / 4 - 0.005
        for lo, hi in (((-q, 0), (q, 0.24)), ((-q, h - 0.12), (q, h)), ((-q, 0), (-q + 0.09, h)), ((q - 0.09, 0), (q, h)), ((-q, 1.0), (q, 1.09))):
            box(L, (lo[0], 0.02, lo[1]), (hi[0], 0.06, hi[1]), MATS["doorwood"], 0.006)
        box(L, (-q, 0.037, 0.2), (q, 0.043, h - 0.1), MATS["glass"])
        tube([L @ Vector((-s * (q - 0.045), y, z)) for y, z in ((0.02, 0.9), (-0.05, 0.92), (-0.05, 1.34), (0.02, 1.36))], 0.013, MATS["brass"])
        quad(L @ T((0, 0.030, 1.62)), q * 1.9, 0.75, "lace")


def door_double(F, w, h):
    casing(F, w, h, cw=0.14)
    for s in (-1, 1):
        L = F @ T((s * w / 4, 0, 0))
        panel_leaf(L, w / 2 - 0.006, h, "mahogany")
        knob(L @ T((0, 0.02, 0)), -s * (w / 4 - 0.07), 1.02)


DOORS = {"wood": door_wood, "metal": door_metal, "lift": door_lift, "glass": door_glass, "double": door_double}


def window(F, w, h, blinds=0.7, curtains=None, boards=0):
    """Sash window with grimy glass and a broken venetian blind. F origin: bottom centre."""
    casing_w = 0.09
    for s in (-1, 1):
        box(F, (s * (w / 2 + 0.03) - casing_w / 2, -0.035, -0.02), (s * (w / 2 + 0.03) + casing_w / 2, 0.10, h + 0.02), MATS["panelwood"], 0.008)
    moulding(F, -w / 2 - 0.12, w / 2 + 0.12, h, ((0.09, 0.04), (0.03, 0.075)), "panelwoodH")
    box(F, (-w / 2 - 0.12, -0.10, -0.05), (w / 2 + 0.12, 0.10, -0.01), MATS["panelwoodH"], 0.008)
    for lo, hi in (((-w / 2, 0), (w / 2, 0.06)), ((-w / 2, h - 0.05), (w / 2, h)), ((-w / 2, h * 0.5 - 0.025), (w / 2, h * 0.5 + 0.025)), ((-w / 2, 0), (-w / 2 + 0.045, h)), ((w / 2 - 0.045, 0), (w / 2, h)), ((-0.012, 0), (0.012, h))):
        box(F, (lo[0], 0.05, lo[1]), (hi[0], 0.09, hi[1]), MATS["panelwood"], 0.004)
    quad(F @ T((0, 0.07, h / 2)), w, h, "pane")
    if blinds:
        n = int(h / 0.042)
        for i in range(n):
            z = h - 0.03 - i * 0.042
            if z < h * (1 - blinds):
                break
            if rnd.random() < 0.06:
                continue
            sag = rnd.uniform(-1.2, 1.2) if rnd.random() < 0.85 else rnd.uniform(-9, 9)
            box(F @ T((0, 0.02, z)) @ RY(sag) @ RX(32), (-w / 2 + 0.03, -0.018, -0.0008), (w / 2 - 0.03, 0.018, 0.0008), MATS["white"])
        for s in (-1, 1):
            tube([F @ Vector((s * w * 0.3, 0.0, h)), F @ Vector((s * w * 0.3, 0.0, h * (1 - blinds)))], 0.0015, MATS["paper"])
    if curtains:
        tube([F @ Vector((-w / 2 - 0.28, -0.12, h + 0.17)), F @ Vector((w / 2 + 0.28, -0.12, h + 0.17))], 0.014, MATS["oldbrass"])
        for s in (-1, 1):
            curtain(F @ T((s * (w / 2 + 0.06), -0.12, 0)), 0.46, -1.0, h + 0.16, curtains)
    for i in range(boards):
        B = F @ T((0, -0.05, h * (i + 0.7) / (boards + 0.3))) @ RY(rnd.uniform(-9, 9))
        box(B, (-w / 2 - 0.10, -0.014, -0.07), (w / 2 + 0.10, 0.012, 0.07), MATS["bench"], 0.004)


def curtain(F, w, z0, z1, mat, folds=6, depth=0.045):
    n, k = folds * 8, 10
    v = [((i / n - 0.5) * w * (1 - 0.25 * math.sin(math.pi * j / k)), depth * math.sin(i / 8 * 2 * math.pi) * (0.6 + 0.6 * j / k) + 0.012 * math.sin(i * 1.3), z1 + (z0 - z1) * j / k) for j in range(k + 1) for i in range(n + 1)]
    mesh("drape", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(k) for i in range(n)], F, MATS[mat], smooth=True)


def floor(x0, z0, x1, z1, mat):
    box(Matrix(), (x0, -z1, -0.1), (x1, -z0, 0), MATS[mat])


def ceiling(x0, z0, x1, z1, h, mat, coffer=0):
    box(Matrix(), (x0, -z1, h), (x1, -z0, h + 0.1), MATS[mat])


# ---------------------------------------------------------------- built props
def typewriter(M):
    b, s = MATS["bakelite"], MATS["steel"]
    box(M, (-0.19, -0.19, 0.012), (0.19, 0.17, 0.060), b, 0.02)
    box(M, (-0.175, -0.02, 0.05), (0.175, 0.16, 0.155), b, 0.03)
    for x in (-0.17, 0.17):
        box(M, (x - 0.022, -0.06, 0.04), (x + 0.022, 0.16, 0.175), b, 0.016)
    for r in range(4):                                                     # keys on stalks
        for i in range(11 - r % 2):
            x, y, z = -0.150 + i * 0.030 + (r % 2) * 0.015, -0.165 + r * 0.032, 0.066 + r * 0.013
            tube([M @ Vector((x, y, z)), M @ Vector((x * 0.8, 0.0, 0.085))], 0.0014, s)
            cylinder(M @ T((x, y, z)), 0.0115, 0.004, s, n=14)
            cylinder(M @ T((x, y, z + 0.004)), 0.0098, 0.0025, MATS["porcelain"], n=14)
    box(M, (-0.075, -0.186, 0.060), (0.075, -0.176, 0.068), s, 0.003)
    for i in range(25):                                                    # type basket
        a = math.radians(200 + i * 5.8)
        tube([M @ Vector((0.085 * math.cos(a), 0.0 + 0.06 * math.sin(a), 0.120)), M @ Vector((0.016 * math.cos(a), 0.055, 0.158))], 0.0012, s)
    C = M @ T((0.03, 0.095, 0.195))
    cylinder(C @ T((-0.215, 0, 0)) @ RY(90), 0.021, 0.43, MATS["rubber"], n=24)
    for x in (-0.24, 0.215):
        cylinder(C @ T((x, 0, 0)) @ RY(90), 0.027, 0.025, b, n=20)
    box(C, (-0.21, -0.004, -0.034), (0.21, 0.05, -0.022), s, 0.003)
    tube([C @ Vector((-0.215, -0.01, 0.0)), C @ Vector((-0.255, -0.05, 0.015)), C @ Vector((-0.262, -0.09, 0.028))], 0.0035, s)
    for x in (-0.09, 0.09):
        cylinder(M @ T((x, 0.03, 0.155)), 0.030, 0.012, s, n=22)
        cylinder(M @ T((x, 0.03, 0.156)), 0.024, 0.014, MATS["ink"], n=22)
    quad(C @ T((-0.01, 0.022, 0.095)) @ RX(-14), 0.20, 0.23, "doc2", seg=6, bend=0.02)
    text(M @ T((0, -0.022, 0.122)), "ARDEN", 0.022, MATS["brass"], depth=0.001)


def bankers_lamp(M):
    b = MATS["brass"]
    lathe(M, [(0, 0), (0.085, 0), (0.085, 0.012), (0.060, 0.022), (0.018, 0.034), (0.010, 0.06), (0.010, 0.27), (0.0, 0.275)], b, 32)
    tube([M @ Vector((-0.10, 0, 0.27)), M @ Vector((-0.10, 0, 0.305)), M @ Vector((0.10, 0, 0.305)), M @ Vector((0.10, 0, 0.27))], 0.005, b)
    n, k = 16, 10
    v = [(-0.135 + 0.27 * i / k, -0.075 * math.cos(math.pi * j / n) , 0.262 + 0.062 * math.sin(math.pi * j / n)) for i in range(k + 1) for j in range(n + 1)]
    mesh("shade", v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(k) for j in range(n)], M, MATS["greenglass"], True)
    cylinder(M @ T((-0.07, 0, 0.285)) @ RY(90), 0.012, 0.14, MATS["bulb"], n=12)
    tube([M @ Vector((0.05, -0.02, 0.26)), M @ Vector((0.05, -0.02, 0.19))], 0.0012, b)


def ashtray(M):
    lathe(M, [(0, 0.004), (0.045, 0.004), (0.058, 0.026), (0.064, 0.026), (0.052, 0), (0, 0)], MATS["porcelain"], 28)
    cylinder(M @ T((0, 0, 0.004)), 0.043, 0.006, MATS["soot2"] if "soot2" in MATS else MATS["ink"], n=20)
    for a in (20, 140, 260):
        cylinder(M @ RZ(a) @ T((0.02, 0, 0.012)) @ RY(80), 0.004, 0.032, MATS["paper"], n=8)


def sconce(F, lit=True, energy=14):
    """Brass wall bracket with a frosted tulip shade."""
    b = MATS["oldbrass"]
    lathe(F @ RX(90), [(0, 0), (0.055, 0), (0.050, 0.012), (0.026, 0.022), (0, 0.026)], b, 28)
    tube([F @ Vector(p) for p in ((0, -0.02, 0), (0, -0.07, -0.035), (0, -0.12, -0.03), (0, -0.14, 0.02))], 0.008, b)
    lathe(F @ T((0, -0.14, 0.02)), [(0.0, 0), (0.030, 0.004), (0.034, 0.02), (0.026, 0.026)], b, 24)
    lathe(F @ T((0, -0.14, 0.035)), [(0.026, 0), (0.052, 0.03), (0.060, 0.07), (0.050, 0.11), (0.064, 0.145), (0.076, 0.155)], MATS["opal" if lit else "opaloff"], 28)
    if lit:
        lamp("POINT", F @ Vector((0, -0.17, 0.22)), energy * 2.4, (1, 0.62, 0.30), 0.05)


def ceiling_lamp(M, drop=0.35, lit=True, energy=60, spot=True):
    """Pendant with an enamelled shade; M is on the ceiling."""
    lathe(M @ RX(180), [(0, 0), (0.06, 0), (0.05, 0.02), (0.012, 0.035), (0.0, 0.04)], MATS["oldbrass"], 24)
    tube([M @ Vector((0, 0, 0)), M @ Vector((0, 0, -drop))], 0.004, MATS["black"])
    L = M @ T((0, 0, -drop - 0.13))
    o = lathe(L, [(0.0, 0.135), (0.03, 0.13), (0.04, 0.085), (0.10, 0.06), (0.19, 0.012), (0.20, 0.0), (0.188, 0.006), (0.09, 0.052), (0.03, 0.075)], MATS["enamel"], 40)
    lathe(L @ T((0, 0, -0.012)), [(0.0, 0.0), (0.028, 0.012), (0.034, 0.035), (0.020, 0.07), (0.012, 0.085)], MATS["bulb" if lit else "opaloff"], 20)
    if lit:
        p = L @ Vector((0, 0, -0.03))
        if spot:
            lamp("SPOT", p, energy * 3.2, (1, 0.70, 0.42), 0.05, aim=p - Vector((0, 0, 1)), angle=150, blend=0.8)
        lamp("POINT", p - Vector((0, 0, 0.12)), energy * 0.42, (1, 0.68, 0.38), 0.08)


def radiator(F, w=0.9, h=0.66):
    n = int(w / 0.075)
    for i in range(n):
        x = -w / 2 + (i + 0.5) * w / n
        for y in (-0.06, -0.135):
            tube([F @ Vector(p) for p in ((x, y, 0.07), (x, y, h - 0.03))], 0.021, MATS["white2"])
        for z in (0.10, h - 0.045):
            tube([F @ Vector((x, -0.05, z)), F @ Vector((x, -0.145, z))], 0.026, MATS["white2"])
    for z in (0.10, h - 0.045):
        tube([F @ Vector((-w / 2, -0.098, z)), F @ Vector((w / 2, -0.098, z))], 0.018, MATS["white2"])
    tube([F @ Vector(p) for p in ((w / 2, -0.098, 0.10), (w / 2 + 0.09, -0.098, 0.10), (w / 2 + 0.09, -0.098, 0.0))], 0.014, MATS["copper"])
    cylinder(F @ T((w / 2 + 0.09, -0.098, 0.12)), 0.022, 0.04, MATS["black"], n=12)
    for s in (-1, 1):
        box(F, (s * w * 0.42 - 0.02, -0.12, 0), (s * w * 0.42 + 0.02, -0.07, 0.07), MATS["white2"])


def book_row(M, x0, x1, seed=0, lean=True):
    objs = [o for o, _ in library("book_encyclopedia_set_01")]
    x = x0
    while x < x1:
        o = objs[rnd.randrange(len(objs))]
        w = max(0.018, o.dimensions.x)
        a = rnd.uniform(8, 20) if lean and rnd.random() < 0.10 else rnd.uniform(-1, 1)
        put("book_encyclopedia_set_01", M @ T((x + w / 2, rnd.uniform(-0.01, 0.01), 0)) @ RY(a), only=[o.name], s=rnd.uniform(0.82, 1.02))
        x += w + 0.002 + (0.05 if a > 7 else 0)
        if rnd.random() < 0.06:
            x += rnd.uniform(0.05, 0.15)


def corkboard(F, w=1.15, h=0.78):
    box(F, (-w / 2, -0.02, -h / 2), (w / 2, 0, h / 2), MATS["cork"])
    for lo, hi in (((-w / 2 - 0.03, -h / 2 - 0.03), (w / 2 + 0.03, -h / 2)), ((-w / 2 - 0.03, h / 2), (w / 2 + 0.03, h / 2 + 0.03)), ((-w / 2 - 0.03, -h / 2), (-w / 2, h / 2)), ((w / 2, -h / 2), (w / 2 + 0.03, h / 2))):
        box(F, (lo[0], -0.035, lo[1]), (hi[0], 0, hi[1]), MATS["panelwood"], 0.006)
    for x, z, k, a, s in ((-0.36, 0.10, "doc0", 3, 0.9), (-0.10, 0.14, "poster0", -4, 0.62), (0.13, 0.17, "doc3", 6, 0.8), (0.38, 0.08, "poster1", -3, 0.72), (-0.32, -0.22, "doc1", -7, 0.7), (0.10, -0.18, "newspaper", 2, 0.62), (0.40, -0.25, "doc2", 9, 0.6), (-0.10, -0.24, "doc3", -2, 0.55)):
        big = k == "newspaper"
        quad(F @ T((x, -0.026 - rnd.random() * 0.008, z)) @ RY(a), (0.34 if big else 0.21) * s * 1.25, (0.48 if big else 0.297) * s * 1.25, k, seg=5, bend=rnd.uniform(0.004, 0.02))
        cylinder(F @ T((x, -0.03, z + 0.15 * s)) @ RX(90), 0.007, 0.012, MATS["enamelred"], n=10)


def painting(F, w, h, name="fancy_picture_frame_02", tilt=0.0):
    put(name, F @ RY(tilt), wall=True, s=w / {"fancy_picture_frame_02": 0.66, "fancy_picture_frame_01": 0.60, "ornate_mirror_01": 0.49, "hanging_picture_frame_02": 0.75, "hanging_picture_frame_03": 0.39, "hanging_picture_frame_01": 0.59}[name])


def body(M):
    """Shape of a person under a stained sheet."""
    n, k = 46, 22
    v = []
    for i in range(n + 1):
        for j in range(k + 1):
            y, x = (i / n - 0.5) * 2.1, (j / k - 0.5) * 0.98
            t = y + 0.98
            w = 0.17 if t < 0.28 else 0.26 if t < 1.0 else 0.20
            top = (0.21 * math.exp(-((t - 0.17) / 0.12) ** 2) + 0.23 * math.exp(-((t - 0.62) / 0.30) ** 2) + 0.15 * math.exp(-((t - 1.25) / 0.42) ** 2) + 0.21 * math.exp(-((t - 1.86) / 0.08) ** 2))
            z = top * math.exp(-(abs(x) / w) ** 3.2) + 0.030 + 0.012 * math.sin(9 * x + 5 * y) * math.sin(4 * y + 2 * x) + 0.010 * abs(math.sin(22 * x + 3 * y))
            v.append((x + 0.02 * math.sin(5 * y), y, z))
    o = mesh("sheet", v, [(i * (k + 1) + j, (i + 1) * (k + 1) + j, (i + 1) * (k + 1) + j + 1, i * (k + 1) + j + 1) for i in range(n) for j in range(k)], M, MATS["sheet"], True)
    o.modifiers.new("s", "SUBSURF").render_levels = 1


def baluster(M, h, mat="mahogany"):
    lathe(M, [(0.026, 0), (0.026, 0.10 * h), (0.014, 0.13 * h), (0.030, 0.30 * h), (0.034, 0.38 * h), (0.015, 0.62 * h), (0.013, 0.80 * h), (0.024, 0.86 * h), (0.024, h)], MATS[mat], 14)


def column(M, h=4.0):
    box(M, (-0.30, -0.30, 0), (0.30, 0.30, 0.16), MATS["marbletop"], 0.012)
    box(M, (-0.26, -0.26, 0.16), (0.26, 0.26, 0.24), MATS["mahogany"], 0.03)
    box(M, (-0.215, -0.215, 0.24), (0.215, 0.215, h - 0.30), MATS["mahogany"], 0.012)
    for a in range(4):
        F = M @ RZ(90 * a) @ T((0, -0.215, 0))
        for z0, z1 in ((0.36, 1.10), (1.24, h - 0.62)):
            for lo, hi in (((-0.15, z0), (0.15, z0 + 0.02)), ((-0.15, z1 - 0.02), (0.15, z1)), ((-0.15, z0), (-0.13, z1)), ((0.13, z0), (0.15, z1))):
                box(F, (lo[0], -0.016, lo[1]), (hi[0], 0.002, hi[1]), MATS["mahogany"], 0.006)
            box(F, (-0.10, -0.014, z0 + 0.05), (0.10, 0.002, z1 - 0.05), MATS["mahogany"], 0.012)
    for z, r in ((h - 0.50, 0.24), (h - 0.30, 0.26), (h - 0.20, 0.31), (h - 0.10, 0.36)):
        box(M, (-r, -r, z), (r, r, z + 0.10), MATS["mahogany"], 0.025)


def wire(points, r=0.004, mat="black"):
    tube([Vector((x, -z, y)) for x, y, z in points], r, MATS[mat])


def pipe_run(points, r, mat="rust", flange=True):
    p = [Vector((x, -z, y)) for x, y, z in points]
    tube(p, r, MATS[mat])
    for a, b in zip(p, p[1:]):
        d = (b - a)
        q = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        for t in ([0.06, d.length - 0.10] + [k * 1.1 for k in range(1, int(d.length / 1.1))]):
            if 0 < t < d.length - 0.04:
                cylinder(T(a) @ q @ T((0, 0, t)), r * 1.35, 0.035, MATS[mat], n=16)


# ---------------------------------------------------------------- rooms
def room_office():
    floor(-3, -2.5, 3, 2.5, "floorwood")
    ceiling(-3, -2.5, 3, 2.5, 2.7, "ceil")
    N, SO, W, E = (wall_frame(s, -3, -2.5, 3, 2.5) for s in "NSWE")
    wall(N, 6, 2.7, "paperolive")
    wall(SO, 6, 2.7, "paperolive")
    wall(W, 5, 2.7, "paperolive", [(2.0, 1.35, 1.15, "window", 1.22, 0.35, "curtain", 5)])
    wall(E, 5, 2.7, "paperolive", [(3.1, 1.0, 2.1, "wood", None, 1)])
    flat(0.35, 0.55, 0.004, 1.9, 2.75, "rug_red", 83)
    # desk
    h = put("metal_office_desk", (-1.35, -1.99))
    typewriter(at(-1.35, -1.90, h, 3))
    bankers_lamp(at(-2.05, -2.18, h, 14))
    put("binder_notebook", (-1.90, -1.72, h, 24), only=[o.name for o, _ in library("binder_notebook")][:1])
    put("clipboard", (-0.82, -2.18, h, -18)), put("stationery_supplies", (-1.02, -2.32, h, 8), only=["cup", "eraser"])
    put("vintage_stapler", (-0.60, -2.24, h, 40)), ashtray(at(-1.68, -2.28, h)), put("cigarette_pack", at(-1.82, -2.34, h, 30) @ RX(90) @ T((0, 0, 0)))
    papers(-1.02, -1.80, h, 5, 0.10), papers(-1.75, -1.92, h, 2, 0.05)
    A.drop("GreenChair_01", -2.38, -1.30, 62, (-88, 0))
    # over the desk
    corkboard(N @ T((1.50, -0.002, 1.78)))
    put("wall_clock", N @ T((2.48, 0, 2.08)), wall=True)
    quad(N @ T((2.50, -0.006, 1.62)) @ RY(2), 0.26, 0.35, "calendar", seg=3, bend=0.008)
    quad(N @ T((0.42, -0.008, 1.76)) @ RY(-1.5), 0.66, 0.49, "citymap", seg=5, bend=0.012)
    # shelves
    put("wooden_bookshelf_worn", (0.52, -2.19))
    B = at(0.52, -2.19)
    for z, a, b in ((0.395, -0.60, -0.15), (0.965, 0.10, 0.56), (1.285, -0.60, 0.20)):   # half the books went into the stove
        book_row(B @ T((0, -0.10, z)), a, b)
    put("cardboard_box_01", B @ T((-0.34, -0.03, 0.115)) @ RZ(84), s=0.74), put("cardboard_box_01", B @ T((0.22, -0.05, 0.675)) @ RZ(66), s=0.68)
    for z, x in ((0.675, -0.42), (0.675, -0.30), (0.965, -0.35), (1.665, 0.1), (1.665, 0.22), (1.665, 0.30)):
        put("russian_food_cans_01", B @ T((x, -0.08, z)) @ RZ(rnd.uniform(0, 90)), only=[library("russian_food_cans_01")[0][0].name])
    put("vintage_suitcase", B @ T((0.05, 0, 2.06)) @ RX(90) @ T((0, 0, -0.07)), only="suitcase_01", s=0.9), put("cardboard_box_01", B @ T((-0.38, 0.0, 2.06)) @ RZ(80), s=0.75)
    # item box: heavy military chest
    put("wooden_military_crate", (2.05, -2.06), s=1.18)
    put("vintage_radio_transceiver", (2.18, -2.16, 0.545, -8), s=0.8)
    put("korean_fire_extinguisher_01", (2.76, -1.25, 0, -90))
    # sofa corner under the window
    put("sofa_03", (-2.47, 0.55, 0, 90), s=0.93)
    put("side_table_tall_01", (-2.68, 2.18)), put("vintage_oil_lamp", (-2.68, 2.18, 0.76), s=0.6)
    hc = put("WoodenTable_01", (-1.42, 0.62, 0, 90), s=0.62)
    put("jug_01", (-1.44, 0.40, hc, 40)), put("pot_enamel_01", (-1.40, 0.95, hc, 20), s=0.55), papers(-1.42, 0.68, hc, 2, 0.05, ("newspaper", "doc1"))
    # table by the door
    ht = put("wooden_table_02", (2.36, 2.02), s=1.0)
    put("medical_box", (2.70, 2.14, ht, 90), s=0.7), put("plastic_thermos", (2.05, 2.26, ht, 30)), put("vintage_flashlight", (1.98, 2.02, ht, 130), s=0.8)
    put("cardboard_box_01", (1.55, 2.24, 0, 8)), put("rubber_boots", (2.72, 1.30, 0, -80), only=["dirty_l_LOD0", "dirt_r_LOD0"])
    KB = E @ T((1.95, 0, 1.58))                                             # key rack
    box(KB, (-0.26, -0.022, -0.16), (0.26, 0, 0.16), MATS["panelwood"], 0.008)
    for i in range(12):
        x, z = -0.20 + (i % 6) * 0.08, 0.07 - (i // 6) * 0.15
        tube([KB @ Vector((x, -0.02, z)), KB @ Vector((x, -0.04, z)), KB @ Vector((x, -0.045, z + 0.01))], 0.0022, MATS["brass"])
        if i not in (2, 7, 8):
            box(KB @ T((x, -0.036, z - 0.055)) @ RY(rnd.uniform(-8, 8)), (-0.009, -0.002, -0.022), (0.009, 0.002, 0.045), MATS["brass" if i % 3 else "steel"], 0.001)
    painting(E @ T((0.75, 0, 1.75)), 0.52, 0.6, "hanging_picture_frame_03", 4)
    painting(W @ T((4.05, 0, 1.78)), 0.62, 0.6, "fancy_picture_frame_01", -3)
    put("metal_trash_can", (-0.18, -2.18), s=0.48), papers(0.05, -1.75, 0, 5, 0.22), papers(1.3, 1.4, 0, 3, 0.35, ("newspaper", "doc0", "doc3"))
    put("wooden_broom", at(-2.93, -0.98, 0, 90) @ RX(-7)), debris(-0.2, 0.6, 0, 60, 1.5, size=0.012)
    flat(-0.9, 1.9, 0.003, 1.1, 0.9, "damp"), quad(N @ T((5.2, -0.003, 2.2)), 1.2, 1.2, "damp")
    # what three nights did to the room
    A.mark(N @ T((5.25, 0, 1.75)), "tally", 0.75, -2), A.mark(W @ T((3.98, 0, 1.75)), "w_notsleep", 1.25, 3)
    A.mark(E @ T((3.75, 0, 1.35)), "hand", 0.17, 12), A.mark(E @ T((3.1, -0.01, 1.35)), "claws", 0.5, 8), A.bullets(E, 2.55, 1.5, 4, 0.12, 0.2)
    A.picture(W @ T((0.9, 0, 1.72)), "photo2", 0.13, 5), A.picture(N @ T((0.86, 0, 1.35)), "photo0", 0.11, -8)
    A.garment(-0.55, 1.55, "linen", 12, s=2.0), A.garment(-0.25, 1.75, "clothD", 40, s=1.8), box(at(-1.12, 1.72, 0, 20), (-0.24, -0.15, 0), (0.24, 0.15, 0.10), MATS["linen"], 0.045)
    A.garment(-2.45, 0.05, "clothB", 80, 0.50, 1.5), flat(-0.62, 1.60, 0.075, 0.55, 0.45, "blooddry", 30)
    for i in range(9):
        k = library("russian_food_cans_01")[i % 3][0].name
        A.drop("russian_food_cans_01", rnd.gauss(-1.25, 0.28), rnd.gauss(2.15, 0.14), rnd.uniform(0, 360), (90 if i % 3 == 0 else 0, 0), only=[k])
    A.drop("wine_bottles_01", -1.75, 1.92, 30, (90, 0), only=[library("wine_bottles_01")[0][0].name]), put("medical_box", (0.02, 1.62, 0, 30), s=0.8)
    for i in range(12):
        A.drop("book_encyclopedia_set_01", rnd.gauss(0.55, 0.42), rnd.gauss(-1.45, 0.2), rnd.uniform(0, 360), (0, rnd.choice((90, 90, 78))), only=[library("book_encyclopedia_set_01")[i % len(library("book_encyclopedia_set_01"))][0].name])
    papers(0.4, -1.0, 0, 9, 0.5, ("doc0", "doc1", "newspaper", "doc3")), A.casings(1.8, 0.7, 14, 0.28), A.trace(1.35, 0.95, "drag0", 0.42, 78, length=1.9), A.candles(-0.05, 2.12, 6, 0.10, energy=7), A.candles(-1.62, -2.30, 3, 0.05, h, 0.4, 0)
    A.torn_ceiling(-3, -2.5, 3, 2.5, 2.699, "ceilwet", [(-0.75, -1.05, 0.50, 0.36)]), A.rubble(-0.55, -0.95, 0.30, 0.5), flat(0.3, -0.2, 0.0055, 1.3, 1.0, "damp", 20)
    ceiling_lamp(at(0.25, 0.25, 2.7), 0.30, True, 46)
    lamp("POINT", at(-2.05, -2.14, h + 0.23).translation, 26, (1, 0.62, 0.30), 0.04)
    lamp("POINT", at(-2.68, 2.18, 1.1).translation, 14, (1, 0.45, 0.14), 0.03)
    lamp("SPOT", (-6.6, 0.55, 4.3), 5200, (0.42, 0.60, 1.0), 0.06, aim=(-0.6, -0.55, 0.2), angle=34, blend=0.3)
    A.shaft((-3.1, 2.15, -0.45), (-0.2, 0.1, 0.1), 0.42, 0.75, strength=0.04)
    sky((-3.9, -2.5, 0.4), (-3.85, 1.6, 3.4))


def sky(lo, hi):
    """Dim night card outside a window; light passes through it."""
    o = box(Matrix(), lo, hi, MATS["night"])
    o.visible_shadow = o.visible_diffuse = o.visible_glossy = False


def runner_strip(x0, z0, x1, z1, w=1.15):
    long_x = abs(x1 - x0) > abs(z1 - z0)
    n = abs(x1 - x0) if long_x else abs(z1 - z0)
    flat((x0 + x1) / 2, (z0 + z1) / 2, 0.005, w, n, "runner", 90 if long_x else 0, rep=(1, round(n / w)), seg=1)


def vending_machine(M):
    box(M, (-0.44, -0.36, 0.06), (0.44, 0.36, 1.86), MATS["redmetal"], 0.03)
    box(M, (-0.40, -0.33, 0), (0.40, 0.33, 0.08), MATS["black"])
    F = M @ T((0, -0.362, 0))
    quad(F @ T((-0.09, -0.004, 1.14)), 0.58, 1.02, "vending")
    box(F, (-0.40, -0.012, 0.61), (0.22, 0.0, 0.63), MATS["chrome"]), box(F, (-0.40, -0.012, 1.65), (0.22, 0.0, 1.67), MATS["chrome"])
    for x in (-0.40, 0.205):
        box(F, (x, -0.012, 0.61), (x + 0.018, 0.0, 1.67), MATS["chrome"])
    text(F @ T((-0.02, -0.004, 1.755)), "COLA", 0.13, MATS["white"], depth=0.002)
    box(F, (0.26, -0.02, 0.95), (0.40, 0, 1.45), MATS["steel"], 0.006), box(F, (0.29, -0.026, 1.32), (0.37, -0.015, 1.335), MATS["black"])
    for i in range(6):
        cylinder(F @ T((0.30 + (i % 2) * 0.06, -0.02, 1.05 + (i // 2) * 0.07)) @ RX(90), 0.016, 0.010, MATS["white"], n=14)
    box(F, (-0.32, -0.014, 0.18), (0.16, 0.0, 0.44), MATS["black"], 0.01), box(F, (-0.30, -0.03, 0.26), (0.14, -0.01, 0.43), MATS["ironplate"], 0.008)


def room_hall():
    H = 3.35                                                                # 一楼层高 11'-10 1/2" = 3.62 米（图纸第 2 张），减楼板得净高
    floor(-7, -1.1, 7, 1.1, "hallfloor"), floor(4.8, -7, 7, -1.1, "hallfloor")
    A.torn_ceiling(-7, -1.1, 7, 1.1, H, "ceilwet", [(-1.15, -0.35, 0.95, 0.60), (3.55, 0.3, 0.6, 0.45)]), A.torn_ceiling(4.8, -7, 7, -1.1, H, "ceilwet", [(6.35, -4.9, 0.5, 0.9)])
    SO = at(7, 1.1, 0, 180)                                                 # x here runs from 7 down to -7
    wall(SO, 14, H, "papergreen", [(12.0, 1.0, 2.1, "wood", "101", 1), (8.15, 0.95, 2.1, "wood", "102", -1, True), (1.7, 0.95, 2.1, "wood", "104", 1)], rail=True)
    NO = at(-7, -1.1)
    wall(NO, 11.8, H, "papergreen", [(3.0, 0.95, 2.1, "wood", "103", 1, False, 52), (7.0, 1.0, 2.1, "metal", "STORAGE"), (10.5, 0.95, 2.1, "wood", "105", -1)], rail=True)
    wall(at(-7, 1.1, 0, 90), 2.2, H, "papergreen", [(1.1, 1.3, 2.1, "lift")])
    WW = at(4.8, -1.1, 0, 90)
    wall(WW, 5.9, H, "papergreen", [(3.4, 0.95, 2.1, "wood", "106", -1, False, 38)], rail=True)
    EE = at(7, -7, 0, -90)
    wall(EE, 8.1, H, "papergreen", [(1.9, 1.15, 1.35, "window", 1.10, 0.55, "lace"), (4.4, 1.15, 1.35, "window", 1.10, 0.85, "lace")], rail=True)
    NN = at(4.8, -7)
    wall(NN, 2.2, H, "papergreen", [(1.1, 1.05, 2.1, "metal")], rail=True)
    box(NN, (0.78, -0.10, 2.27), (1.42, -0.02, 2.47), MATS["black"], 0.01), text(NN @ T((1.10, -0.105, 2.37)), "EXIT", 0.15, MATS["exitglow"], depth=0.002)
    lamp("POINT", at(5.9, -6.7, 2.3).translation, 6, (0.10, 1, 0.42), 0.08)
    for x in (-5.6, -2.4, 2.6, 4.75):                                        # ceiling ribs
        box(at(x, 0), (-0.09, -1.1, H - 0.16), (0.09, 1.1, H), MATS["panelwood"], 0.02)
    box(at(5.9, -1.15), (-1.1, -0.09, H - 0.16), (1.1, 0.09, H), MATS["panelwood"], 0.02), box(at(5.9, -4.3), (-1.1, -0.09, H - 0.16), (1.1, 0.09, H), MATS["panelwood"], 0.02)
    runner_strip(-6.6, 0, 4.7, 0), runner_strip(5.9, -6.6, 5.9, 0.6)
    # console table with mirror
    h = put("ClassicConsole_01", (-2.90, 0.80, 0, 180), s=0.92)
    put("antique_ceramic_vase_01", (-3.38, 0.86, h, 20), s=0.85), put("standing_picture_frame_01", (-2.42, 0.88, h, 200))
    painting(SO @ T((9.90, 0, 1.72)), 0.60, 0.9, "ornate_mirror_01", 2)
    for i in range(9):                                                      # dead flowers
        a = rnd.uniform(0, 6.28)
        tube([at(-3.38, 0.86, h + 0.30).translation, at(-3.38 + 0.09 * math.cos(a), 0.86 + 0.09 * math.sin(a), h + 0.52).translation, at(-3.38 + 0.2 * math.cos(a), 0.86 + 0.16 * math.sin(a), h + rnd.uniform(0.44, 0.62)).translation], 0.0025, MATS["twig"])
    vending_machine(at(3.30, 0.72, 0, 180))
    radiator(NO @ T((5.05, 0, 0)), 0.95)
    painting(NO @ T((3.95, 0, 1.74)), 0.70, 0.8, "fancy_picture_frame_02", -5), painting(NO @ T((8.45, 0, 1.70)), 0.66, 0.6, "fancy_picture_frame_01", 24), painting(SO @ T((2.75, 0, 1.75)), 0.62, 0.6, "fancy_picture_frame_02", 3)
    painting(NO @ T((1.15, 0, 1.72)), 0.50, 0.6, "hanging_picture_frame_03", -4), painting(WW @ T((1.6, 0, 1.70)), 0.70, 0.6, "fancy_picture_frame_01", -6), painting(WW @ T((5.0, 0, 1.72)), 0.56, 0.7, "fancy_picture_frame_02", 4)
    put("korean_fire_extinguisher_01", (1.10, -0.88, 0, 0)), put("fire_alarm", NO @ T((8.02, 0, 1.45)), wall=True)
    # wing
    put("painted_wooden_chair_01", (6.45, -6.25, 0, -35)), put("wheelchair_01", (5.20, -5.35, 0, 62)), put("vintage_suitcase", (6.66, -2.45, 0, -78), only="suitcase_02"), put("vintage_suitcase", at(6.52, -2.05, 0.12, -40) @ RX(90), only="suitcase_01")
    put("trashbag", (5.12, -1.72, 0, 40), s=0.8)
    A.corpse("prone_woman", 5.62, -3.55, 14), flat(5.72, -3.4, 0.008, 1.9, 1.7, "blood", 20), flat(5.8, -4.9, 0.008, 0.7, 2.4, "blooddry", 6)
    quad(WW @ T((2.35, -0.045, 0.95)), 1.1, 1.5, "bloodwall"), quad(NO @ T((8.9, -0.045, 1.05)), 0.9, 1.4, "bloodwall")
    papers(-1.0, 0.45, 0.002, 6, 0.35, ("doc0", "doc1", "newspaper")), papers(5.6, -5.4, 0.002, 6, 0.4), papers(1.9, -0.55, 0.002, 4, 0.25), papers(-5.6, -0.4, 0.002, 4, 0.35)
    put("cardboard_box_01", (4.35, -0.82, 0, 12)), put("cardboard_box_01", (4.42, -0.80, 0.33, 40), s=0.8), put("wicker_basket_01", (-6.55, 0.80, 0, 30))
    quad(NO @ T((5.9, -0.006, 1.55)) @ RY(-3), 0.30, 0.42, "poster2", seg=4, bend=0.02), quad(SO @ T((11.1, -0.006, 1.55)) @ RY(2), 0.30, 0.42, "poster1", seg=4, bend=0.02)
    debris(-3.8, -0.5, 0, 90, 0.5), debris(2.0, 0.3, 0, 60, 0.9, size=0.015), debris(5.7, -4.6, 0, 70, 0.9, size=0.02)
    for x, z, w in ((-4.0, -0.5, 1.5), (1.6, 0.4, 1.3), (5.5, -5.6, 1.4)):
        o = flat(x, z, H - 0.003, w, w * 0.8, "damp")
        o.matrix_world = at(x, z, H - 0.004) @ RX(90)
    # someone was pulled out of 103 and into the lift
    A.trace(-4.35, -0.70, "drag0", 0.62, 62, length=1.5), A.trace(-5.75, -0.18, "drag1", 0.62, 84, length=2.7), A.mark(at(-7, 1.1, 0, 90) @ T((1.36, -0.03, 1.25)), "handdrag", 0.34, 6), A.mark(at(-7, 1.1, 0, 90) @ T((0.86, -0.03, 1.45)), "hands", 0.75, -8)
    A.mark(NO @ T((10.5, -0.02, 1.55)), "w_dontopen", 0.95, 2), A.mark(NO @ T((4.0, -0.05, 1.15)), "hand", 0.19, -30), A.mark(NO @ T((4.35, -0.05, 1.05)), "hand", 0.19, -55)
    # the officer who covered them
    A.corpse("sit_cop", -1.45, 0.86, 178, pool=1.0), A.mark(SO @ T((8.42, -0.05, 1.15)), "spatter1", 0.9), A.casings(-0.6, 0.3, 26, 0.3), A.bullets(NO, 6.0, 1.45, 9, 0.45, 0.3), A.bullets(NO, 4.6, 1.5, 6, 0.3, 0.25), A.mark(NO @ T((5.95, -0.01, 1.45)), "spatter0", 0.9)
    A.rubble(-1.55, -0.55, 0.42, 0.8), A.rubble(3.7, -0.35, 0.28, 0.4), A.rubble(6.55, -4.75, 0.34, 0.5), A.shaft((-1.15, H + 0.1, -0.35), (-1.45, 0.05, -0.45), 0.5, 0.75, strength=0.05), lamp("SPOT", at(-1.10, -0.3, H + 0.38).translation, 170, (0.45, 0.62, 1.0), 0.1, aim=at(-1.5, -0.5, 0).translation, angle=95, blend=0.6)
    A.luggage(-5.9, 0.55, 20, 4), A.luggage(2.2, 0.62, -30, 5), A.garment(0.9, 0.2), A.garment(5.35, -2.6)
    for x, z in ((-3.4, 0.3), (0.35, -0.35), (1.6, 0.55), (5.9, -1.7), (6.2, -5.7)):
        A.shoe(x, z, side=rnd.random() < .5, mat=rnd.choice(("rubber", "panelwood")))
    A.trace(1.7, -0.1, "steps", 0.5, 95), A.trace(3.9, 0.15, "steps", 0.5, 88), A.trace(5.75, -1.7, "drag1", 0.6, 8, length=2.8), A.mark(EE @ T((3.15, -0.05, 1.7)), "w_theyhear", 1.15, -3), A.mark(EE @ T((6.2, -0.05, 1.5)), "handdrag", 0.4), A.picture(NO @ T((8.55, -0.03, 1.2)), "photo1", 0.12, 9), A.mark(NN @ T((1.1, -0.03, 1.2)), "hands", 0.85, 3)
    ceiling_lamp(at(-4.4, 0, H), 0.16, True, 26), ceiling_lamp(at(1.2, 0, H) @ RY(9), 0.26, True, 22), ceiling_lamp(at(5.9, -4.2, H), 0.16, True, 30)
    for F, x, on, e in ((NO, 2.15, True, 4), (NO, 9.35, False, 0), (SO, 13.3, False, 0), (WW, 4.35, False, 0), (WW, 0.55, True, 4)):
        sconce(F @ T((x, -0.0, 1.86)), on, e)
    for z in (-5.1, -2.6):                                                   # moonlight through the wing windows
        lamp("SPOT", (12.0, -z + 0.9, 5.2), 3600, (0.45, 0.62, 1.0), 0.10, aim=(5.6, -z, 0.7), angle=22, blend=0.25)
        sky((7.8, -z - 1.6, 0.4), (7.85, -z + 1.6, 3.6))


def room_storage():
    H = 3.0
    floor(-3.5, -3, 3.5, 3, "concfloor"), A.torn_ceiling(-3.5, -3, 3.5, 3, H, "concbase", [(1.25, 2.1, 0.7, 0.45)])
    N, SO, W, E = (wall_frame(s, -3.5, -3, 3.5, 3) for s in "NSWE")
    for F, L, g in ((N, 7, ()), (SO, 7, [(3.5, 1.0, 2.1, "metal", "HALL")]), (W, 6, ()), (E, 6, ())):
        wall(F, L, H, "concwall", g, dado=False, crown=False, base="panelwood")
        box(F, (0, -0.03, 0), (L if not g else 2.9, 0.0, 0.42), MATS["concbase"], 0.01)
    for x in (-2.2, 0.0, 2.2):
        box(at(x, 0), (-0.11, -3, H - 0.22), (0.11, 3, H), MATS["rust"], 0.01), box(at(x, 0), (-0.02, -3, H - 0.34), (0.02, 3, H - 0.2), MATS["rust"])
    # shelving
    def stock(M, w, levels, kinds, d=0.0):
        for z in levels:
            x = -w / 2 + 0.05
            while x < w / 2 - 0.16:
                k, half, s = kinds[rnd.randrange(len(kinds))]
                if x + 2 * half > w / 2:
                    break
                if rnd.random() > 0.12:
                    put(k[0], M @ T((x + half, d + rnd.uniform(-0.03, 0.03), z)) @ RZ(rnd.uniform(-9, 9)), only=k[1], s=s)
                x += 2 * half + rnd.uniform(0.01, 0.07)
    box_ = (("cardboard_box_01", None), 0.17, 0.80)
    small = (("cardboard_box_01", None), 0.12, 0.55)
    cans = [(("oil_tin", None), 0.07, 1.0), (("can_rusted", None), 0.065, 1.0), (("bleach_bottle", None), 0.05, 1.0), (("all_purpose_cleaner", None), 0.085, 1.0), (("multi_cleaner_5_litre", None), 0.115, 1.0), (("metal_jerrycan_green", None), 0.17, 0.85)]
    K = at(-1.5, 0.2, 0, 90)
    put("steel_frame_shelves_03", K, s=0.95)
    stock(K @ T((-0.55, 0, 0)), 1.02, (0.632, 1.258), [box_, small, *cans]), stock(K @ T((0.55, 0, 0)), 1.02, (0.632, 1.040, 1.668), [box_, small, *cans]), stock(K, 2.0, (2.19,), [box_])
    for z in (1.30,):
        R = at(-3.18, z, 0, 90)
        put("worn_metal_rack", R)
        stock(R, 0.82, (0.435, 0.925, 1.415), [small, *cans])
    A.drop("worn_metal_rack", -2.55, 2.40, 74, (0, 62)), A.rubble(1.15, 2.25, 0.30, 0.6, mat="concbase", wood=False)
    for i, k in enumerate((*cans, *cans, box_, small)):
        A.drop(k[0][0], rnd.gauss(-2.0, 0.35), rnd.gauss(2.1, 0.3), rnd.uniform(0, 360), (rnd.choice((90, 90, 0)), 0), s=k[2])
    # the shelter, and how it ended
    A.mark(N @ T((2.42, -0.01, 2.28)), "w_help", 1.15, -2), A.mark(SO @ T((3.5, -0.02, 1.15)), "claws", 0.55, 4), A.mark(SO @ T((3.55, -0.02, 1.35)), "hands", 0.95, -4), A.mark(SO @ T((4.75, -0.02, 1.65)), "w_ran", 1.4, 3)
    A.corpse("sit_worker", -1.45, -2.66, 4, pool=1.1), A.mark(N @ T((2.05, -0.035, 1.15)), "spatter2", 0.95), A.casings(-1.2, -1.9, 5, 0.2)
    A.garment(0.55, -1.2, "clothB", 10, s=2.3), A.garment(1.75, -1.25, "clothD", -12, s=2.2), A.garment(0.1, -0.55, "linen", 60, s=1.6), A.garment(-2.55, -0.55, "clothA", 40, s=1.9)
    A.trace(1.4, 1.95, "drag1", 0.65, -62, length=2.6), A.trace(-0.55, 1.7, "steps", 0.45, 40), flat(0.75, -1.05, 0.03, 1.0, 0.8, "blooddry", 12)
    A.candles(1.25, -1.75, 7, 0.11, energy=7), A.drop("plastic_thermos", 0.95, -1.75, 30, (90, 0)), A.picture(E @ T((1.25, -0.035, 1.25)), "photo4", 0.12, 6), A.picture(E @ T((1.42, -0.035, 1.28)), "photo5", 0.12, -7)
    # pallets of crates in the middle
    put("wooden_crate_02", (1.40, 1.05, 0, 4)), put("wooden_crate_02", (1.62, 0.05, 0, 92), s=0.92), put("wooden_crate_01", (1.42, 0.85, 0.46, 82), s=0.95), put("cardboard_box_01", (1.50, 0.15, 0.42, 20))
    put("cardboard_box_01", (1.44, 1.42, 0.46, -14), s=0.9), put("crowbar_01", at(1.30, 0.42, 0.44, 40) @ RX(90))
    # work bench
    B = at(0.70, -2.62)
    for i in range(4):
        box(B, (-0.86, -0.33 + i * 0.165, 0.765), (0.86, -0.17 + i * 0.165, 0.82), MATS["bench"], 0.006)
    for x in (-0.78, 0.78):
        for y in (-0.27, 0.27):
            box(B, (x - 0.045, y - 0.045, 0), (x + 0.045, y + 0.045, 0.765), MATS["bench"], 0.006)
        box(B, (x - 0.03, -0.27, 0.62), (x + 0.03, 0.27, 0.74), MATS["bench"], 0.004)
    box(B, (-0.80, -0.28, 0.20), (0.80, 0.28, 0.235), MATS["bench"], 0.004)
    put("metal_toolbox", B @ T((-0.42, 0.02, 0.235)) @ RZ(8)), put("wooden_bucket_02", B @ T((0.42, 0, 0.235)), s=0.55), put("oil_tin", B @ T((0.02, 0.08, 0.235)))
    put("bench_vice_01", B @ T((-0.70, -0.14, 0.82)) @ RZ(0)), put("drill_press_01", B @ T((0.72, 0.06, 0.82)), s=0.82), put("small_oil_can_01", B @ T((0.12, 0.20, 0.82)) @ RZ(20)), put("can_rusted", B @ T((-0.40, 0.22, 0.82)))
    P = N @ T((4.20, 0, 1.62))                                               # pegboard
    box(P, (-0.72, -0.02, -0.40), (0.72, 0, 0.40), MATS["bench"], 0.004)
    for x, nme, s, z in ((-0.52, "pipe_wrench", 1.0, 0.02), (-0.34, "hatchet", 1.25, 0.05), (-0.16, "crowbar_01", 0.95, -0.02), (0.05, "pipe_wrench", 0.75, 0.06), (0.24, "hatchet", 1.0, 0.0), (0.46, "crowbar_01", 0.7, 0.0)):
        put(nme, P @ T((x, -0.022, z)) @ RZ(90 if nme != "pipe_wrench" else 0), wall=True, s=s), cylinder(P @ T((x, -0.02, z + 0.16)) @ RX(90), 0.004, 0.03, MATS["steel"], n=8)
    # shotgun rack: board, two felt-lined hooks
    R = N @ T((1.15, 0, 1.40))
    box(R, (-0.62, -0.028, -0.30), (0.62, 0, 0.34), MATS["panelwood"], 0.012), box(R, (-0.55, -0.036, -0.24), (0.55, -0.02, 0.28), MATS["panelwood"], 0.012)
    for x in (-0.33, 0.33):
        tube([R @ Vector(p) for p in ((x, -0.03, 0.0), (x, -0.13, -0.01), (x, -0.15, 0.04))], 0.011, MATS["oldbrass"])
    text(R @ T((0, -0.038, 0.20)), "PROPERTY OF THE CARETAKER", 0.035, MATS["brass"], depth=0.001)
    put("metal_tool_chest", (2.86, -2.45, 0, -90), only=["metal_tool_chest"], skip=("hinge",), s=1.0)
    put("barrel_03", (3.10, -1.45), s=0.95), put("wooden_crate_01", (2.62, -1.60, 0, 20)), put("wooden_crate_01", (2.70, -1.62, 0.32, -8), s=0.86), put("metal_jerrycan", (2.05, -2.68, 0, 15)), put("metal_jerrycan_green", (2.30, -2.72, 0, -10))
    put("hand_truck", (-0.60, -2.62, 0, 10)), put("wooden_ladder", at(-3.28, -1.35, 0, 90) @ RX(-8)), put("old_tyre", (-2.98, -2.42, 0, 0)), put("old_tyre", (-2.95, -2.40, 0.20, 30)) , put("wooden_broom", at(-0.25, -2.90, 0, 0) @ RX(-6))
    put("cement_bag", (2.95, 1.75, 0, 20)), put("cement_bag", (2.92, 1.72, 0.17, 60)), put("cement_bag", (3.0, 1.80, 0.34, 5)), put("wooden_bucket_02", (2.55, 1.25), s=0.6), put("propane_tank", (3.15, 0.95), s=0.9)
    put("power_box_01", E @ T((3.1, 0, 1.55)), wall=True)
    pipe_run([(-3.38, 2.62, 2.9), (-3.38, 2.62, -2.85), (3.3, 2.62, -2.85), (3.3, 0.0, -2.85)], 0.055), pipe_run([(-3.30, 2.42, 2.9), (-3.30, 2.42, -2.80), (-0.9, 2.42, -2.80), (-0.9, 0.0, -2.80)], 0.032, "copper")
    pipe_run([(-0.7, 2.70, -2.9), (-0.7, 2.70, 2.9)], 0.075)
    wire([(0, 2.72, 0.9), (0.0, 2.74, -2.94), (3.45, 2.74, -2.94), (3.45, 1.8, -0.15)], 0.007), wire([(-0.6, 2.72, -1.7), (0.0, 2.74, -1.7)], 0.007)
    flat(-0.3, 1.9, 0.004, 1.5, 1.2, "puddle"), flat(0.5, -1.2, 0.004, 1.2, 0.9, "puddle", 30), flat(2.3, 2.1, 0.005, 0.9, 1.4, "blooddry", 40), quad(W @ T((1.0, -0.035, 1.0)), 1.0, 1.6, "bloodwall")
    papers(0.4, 1.0, 0.002, 6, 0.6), debris(-2.3, -1.2, 0, 120, 0.7), debris(0.6, 2.0, 0, 70, 0.9, size=0.018)
    ceiling_lamp(at(0, 0.7, H - 0.2) @ RX(8), 0.32, True, 42), ceiling_lamp(at(-0.6, -1.7, H - 0.2), 0.36, True, 24)
    lamp("POINT", at(2.2, -2.3, 2.0).translation, 5, (0.5, 0.75, 1), 0.2)


def key_cabinet(F, w=3.4, h=1.35, cols=10, rows=4):
    box(F, (-w / 2, -0.16, -h / 2), (w / 2, 0, h / 2), MATS["black"])
    moulding(F, -w / 2 - 0.06, w / 2 + 0.06, h / 2, ((0.05, 0.19), (0.04, 0.23)), "mahoganyH"), moulding(F, -w / 2 - 0.05, w / 2 + 0.05, -h / 2 - 0.06, ((0.06, 0.20),), "mahoganyH")
    cw, ch = w / cols, h / rows
    for i in range(cols + 1):
        box(F, (-w / 2 + i * cw - 0.011, -0.185, -h / 2), (-w / 2 + i * cw + 0.011, 0, h / 2), MATS["mahogany"], 0.003)
    for j in range(rows + 1):
        box(F, (-w / 2, -0.182, -h / 2 + j * ch - 0.011), (w / 2, 0, -h / 2 + j * ch + 0.011), MATS["mahogany"], 0.003)
    for i in range(cols):
        for j in range(rows):
            x, z = -w / 2 + (i + .5) * cw, -h / 2 + (j + .5) * ch
            box(F, (x - 0.05, -0.192, z + ch / 2 - 0.052), (x + 0.05, -0.18, z + ch / 2 - 0.018), MATS["brass"], 0.002)
            text(F @ T((x, -0.193, z + ch / 2 - 0.035)), f"{j + 1}{i + 1:02d}", 0.026, MATS["ink"], depth=0.0005)
            tube([F @ Vector((x, -0.16, z + 0.04)), F @ Vector((x, -0.185, z + 0.04))], 0.003, MATS["brass"])
            if rnd.random() < 0.62:
                box(F @ T((x, -0.182, z - 0.04)) @ RY(rnd.uniform(-10, 10)), (-0.018, -0.004, -0.05), (0.018, 0.004, 0.03), MATS["enamelred"], 0.004), box(F @ T((x, -0.182, z)), (-0.006, -0.002, -0.02), (0.006, 0.002, 0.04), MATS["brass"])
            elif rnd.random() < 0.5:
                quad(F @ T((x, -0.10, z - 0.05)) @ RY(rnd.uniform(-14, 14)), 0.15, 0.10, "doc3")


def reception(M, w=4.4, d=0.66, h=1.05):
    box(M, (-w / 2, -d / 2 + 0.03, 0.10), (w / 2, d / 2, h), MATS["mahogany"]), box(M, (-w / 2 + 0.03, -d / 2 + 0.07, 0), (w / 2 - 0.03, d / 2, 0.12), MATS["black"])
    F = M @ T((0, -d / 2 + 0.03, 0))
    moulding(F, -w / 2 - 0.02, w / 2 + 0.02, 0.09, ((0.09, 0.035), (0.03, 0.022)), "mahoganyH"), moulding(F, -w / 2 - 0.02, w / 2 + 0.02, h - 0.12, ((0.04, 0.022), (0.05, 0.045)), "mahoganyH")
    n = 6
    for i in range(n):
        x0, x1 = -w / 2 + (i + .12) * w / n, -w / 2 + (i + .88) * w / n
        for lo, hi in (((x0, 0.27), (x1, 0.295)), ((x0, 0.84), (x1, 0.865)), ((x0, 0.27), (x0 + 0.025, 0.865)), ((x1 - 0.025, 0.27), (x1, 0.865))):
            box(F, (lo[0], -0.026, lo[1]), (hi[0], 0, hi[1]), MATS["mahogany"], 0.008)
        box(F, (x0 + 0.08, -0.022, 0.35), (x1 - 0.08, 0, 0.785), MATS["mahogany"], 0.018)
        baluster(F @ T((-w / 2 + i * w / n, -0.03, 0.21)), 0.70)
    for s in (-1, 1):
        G = M @ T((s * w / 2, 0, 0)) @ RZ(90 * s)
        for lo, hi in (((-0.24, 0.27), (0.24, 0.295)), ((-0.24, 0.84), (0.24, 0.865)), ((-0.24, 0.27), (-0.215, 0.865)), ((0.215, 0.27), (0.24, 0.865))):
            box(G, (lo[0], -0.024, lo[1]), (hi[0], 0, hi[1]), MATS["mahogany"], 0.008)
    box(M, (-w / 2 - 0.09, -d / 2 - 0.07, h), (w / 2 + 0.09, d / 2 + 0.04, h + 0.05), MATS["marbletop"], 0.012)
    tube([M @ Vector((x, -d / 2 - 0.07, 0.17)) for x in (-w / 2 + 0.1, w / 2 - 0.1)], 0.021, MATS["oldbrass"])
    for i in range(5):
        x = -w / 2 + 0.2 + i * (w - 0.4) / 4
        tube([M @ Vector((x, -d / 2 - 0.07, 0.17)), M @ Vector((x, -d / 2 + 0.04, 0.17))], 0.012, MATS["oldbrass"])


def staircase(M, w=1.75, n=9, rise=0.175, run=0.25):
    """Climbs towards +y with a carpet runner and a turned balustrade on the +x side."""
    for i in range(n):
        y, z = i * run, i * rise
        box(M, (-w / 2, y, 0), (w / 2, y + run + 0.01, z + rise - 0.035), MATS["mahogany"]), box(M, (-w / 2, y - 0.03, z + rise - 0.035), (w / 2 + 0.03, y + run, z + rise), MATS["mahogany"], 0.008)
        quad(M @ T((0, y - 0.034, z + rise / 2)), w * 0.62, rise, "runner", rep=(1, 0.15)), quad(M @ T((0, y + run / 2 - 0.02, z + rise + 0.003)) @ RX(-90), w * 0.62, run + 0.02, "runner", rep=(1, 0.22))
        tube([M @ Vector((-w * 0.33, y - 0.012 + run, z + rise + 0.012)), M @ Vector((w * 0.33, y - 0.012 + run, z + rise + 0.012))], 0.007, MATS["brass"])
        for k in (0.25, 0.75):
            baluster(M @ T((w / 2 - 0.05, y + run * k, z + rise)), 0.80 + rise * (k - 0.25))
    s = rise / run
    A, B = Vector((w / 2 - 0.05, 0, rise + 0.80)), Vector((w / 2 - 0.05, n * run, rise + 0.80 + n * rise))
    for r, dz in ((0.034, 0.03), (0.024, 0.0)):
        tube([M @ (A + Vector((0, 0, dz))), M @ (B + Vector((0, 0, dz)))], r, MATS["mahogany"])
    P = M @ T((w / 2 - 0.05, -0.10, 0))
    box(P, (-0.075, -0.075, 0), (0.075, 0.075, 1.12), MATS["mahogany"], 0.012), box(P, (-0.095, -0.095, 0), (0.095, 0.095, 0.16), MATS["mahogany"], 0.012), box(P, (-0.10, -0.10, 1.12), (0.10, 0.10, 1.16), MATS["mahogany"], 0.012)
    lathe(P @ T((0, 0, 1.16)), [(0.05, 0), (0.035, 0.02), (0.075, 0.07), (0.082, 0.11), (0.06, 0.155), (0.0, 0.175)], MATS["mahogany"], 28)


def room_hotel():
    """Hotel lobby, after HABS CA-2781 sheet 3 (plan), sheet 13 (section B) and sheet 14 (lobby ceiling and column).
    16.44 x 10.86 m and two storeys high, with the entry on Broadway, the lift and stair hall on the north west,
    the desk alcove on the north east, and a mezzanine gallery over both. Three lit places, the rest dark."""
    H, HM, MZ, SOF = 5.80, 3.40, 3.76, 3.40                                 # lobby, alcoves, mezzanine floor top, its soffit
    X0, Z0, X1, Z1 = -6.02, -6.96, 10.42, 3.90                              # the lobby itself
    EX0, EX1, EZ1 = -1.56, 1.62, 9.64                                       # entry from the street
    RX0, RZ0 = 2.62, -10.31                                                 # desk alcove
    FX1, FZ0 = -2.56, -11.70                                                # lift and stair hall
    P = lambda x, z, y=0.0: at(x, z, y).translation
    def slab(x0, z0, x1, z1, y, t, mat="ceil"):
        box(Matrix(), (x0, -z1, y), (x1, -z0, y + t), MATS[mat])
    # ---------------------------------------------------------------- floors
    floor(X0, Z0, X1, Z1, "checker"), floor(EX0, Z1, EX1, EZ1, "marbletop"), floor(RX0, RZ0, X1, Z0, "checker"), floor(X0, FZ0, FX1, Z0, "checker")
    for a, b in ((X0 + .5, X1 - .5),):                                      # mosaic border round the open floor, worn through the carpet
        for z in (Z0 + .5, Z1 - .5):
            box(Matrix(), (a, -z - .30, 0), (b, -z + .30, .006), MATS["runner"])
    for z in (Z0 + .5, Z1 - .5):
        for x in (X0 + .5, X1 - .5):
            box(Matrix(), (x - .30, -z - .30, 0), (x + .30, -z + .30, .006), MATS["runner"])
    for x in (X0 + .5, X1 - .5):
        box(Matrix(), (x - .30, -(Z1 - .5), 0), (x + .30, -(Z0 + .5), .006), MATS["runner"])
    flat(2.6, -1.4, .008, 4.6, 5.2, "rug_red"), flat(-3.4, -3.2, .007, 2.6, 2.2, "rug_blue", 90)
    # ---------------------------------------------------------------- walls of the two storey room
    N, S, W, E = (wall_frame(s, X0, Z0, X1, Z1) for s in "NSWE")
    L_, D_ = X1 - X0, Z1 - Z0
    wall(W, D_, H, "paperred", [(D_ - 7.3, 1.5, 3.1, "window", 1.15, 0.0, "velvetred", 2)], rail=True, base="panelwood")
    wall(E, D_, H, "paperred", [(2.6, 1.5, 3.1, "window", 1.15, 0.0, "velvetred", 3), (7.4, 1.1, 2.3, "wood")], rail=True, base="panelwood")
    # south: the entry breaks the wall; a tall window each side
    for a, b in ((0.0, EX0 - X0), (EX1 - X0, L_)):
        wall(S @ T((L_ - b, 0, 0)), b - a, H, "paperred", [(1.9, 1.6, 3.2, "window", 1.10, 0.0, "velvetred", 1)] if b - a > 4 else (), rail=True, base="panelwood")
    box(S, (L_ - (EX1 - X0), 0, 3.15), (L_ - (EX0 - X0), .14, H), MATS["paperred"]), casing(S @ T((L_ - (EX1 + EX0) / 2 + X0, 0, 0)), EX1 - EX0, 3.15, "panelwood", .16)
    # north: lift piers in the middle, the two alcoves open at 3.40
    wall(N @ T((FX1 - X0, 0, 0)), RX0 - FX1, H, "paperred", [(1.46, 1.3, 2.42, "lift"), (3.72, 1.3, 2.42, "lift")], rail=True, base="panelwood")
    for a, b in ((0.0, FX1 - X0), (RX0 - X0, L_)):
        box(N, (a, 0, SOF), (b, .14, H), MATS["paperred"]), moulding(N @ T((0, 0, 0)), a, b, SOF - .16, ((.05, .03), (.06, .06)), "panelwoodH")
    # ---------------------------------------------------------------- entry hall, lower and lighter
    EN, ES, EW, EE = (wall_frame(s, EX0, Z1, EX1, EZ1) for s in "NSWE")
    el, ed = EX1 - EX0, EZ1 - Z1
    wall(EW, ed, 3.60, "paperred", (), rail=True, base="panelwood"), wall(EE, ed, 3.60, "paperred", (), rail=True, base="panelwood")
    wall(ES, el, 3.60, "paperred", [(el / 2, 1.5, 2.85, "glass")], rail=True, base="panelwood")
    slab(EX0, Z1, EX1, EZ1, 3.60, .14)
    quad(ES @ T((el / 2, -.08, 3.0)), 1.9, .5, "zh_sg_ad" if "zh_sg_ad" in MATS else "sg_ad")
    # fanlight over the street door, boarded on the outside
    box(ES, (el / 2 - .95, -.06, 2.95), (el / 2 + .95, -.02, 3.42), MATS["pane"]), box(ES, (el / 2 - .99, -.09, 2.91), (el / 2 + .99, -.05, 2.99), MATS["panelwood"], .01)
    # ---------------------------------------------------------------- alcoves under the mezzanine
    for x0, z0, x1, z1, side in ((RX0, RZ0, X1, Z0, "R"), (X0, FZ0, FX1, Z0, "F")):
        A_, B_, C_, D2 = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
        wall(A_, x1 - x0, HM, "paperred", (), rail=False, base="panelwood")
        wall(C_, z1 - z0, HM, "paperred", (), rail=False, base="panelwood"), wall(D2, z1 - z0, HM, "paperred", (), rail=False, base="panelwood")
        slab(x0, z0, x1, z1, HM, .36)
    # mezzanine floor over the alcoves and 1.86 m out over the lobby, and its rail
    slab(X0, FZ0, X1, -5.10, SOF, MZ - SOF)
    for x in [X0 + .18 + i * .92 for i in range(int((X1 - X0) / .92))]:
        box(at(x, -5.10, MZ), (-.028, -.028, 0), (.028, .028, .92), MATS["oldbrass"], .004)
    for y, r in ((.92, .034), (.46, .020)):
        box(Matrix(), (X0, 5.10 - r, MZ + y), (X1, 5.10 + r, MZ + y + 2 * r), MATS["oldbrass"], r * .5)
    box(Matrix(), (X0, 5.10 - .09, MZ - .04), (X1, 5.10 + .09, MZ + .02), MATS["mahogany"], .01)
    # ---------------------------------------------------------------- coffered ceiling (sheet 14: 0.42 m beams, octagon over each column)
    slab(X0, -5.10, X1, Z1, H, .14)
    bw, bd = .42, .34
    xs = [X0 + (X1 - X0) * i / 4 for i in range(5)]
    zs = [-5.10 + (Z1 + 5.10) * j / 2 for j in range(3)]
    for x in xs:
        box(Matrix(), (x - bw / 2, -Z1, H - bd), (x + bw / 2, 5.10, H), MATS["ceil"], .02), box(Matrix(), (x - bw / 2 + .07, -Z1, H - bd + .10), (x + bw / 2 - .07, 5.10, H - bd + .17), MATS["ceil"], .015)
    for z in zs:
        box(Matrix(), (X0, -z - bw / 2, H - bd), (X1, -z + bw / 2, H), MATS["ceil"], .02), box(Matrix(), (X0, -z - bw / 2 + .07, H - bd + .10), (X1, -z + bw / 2 - .07, H - bd + .17), MATS["ceil"], .015)
    for x in xs:
        for z in zs:
            lathe(at(x, z, H - bd - .11), [(0, 0), (.30, 0), (.32, .05), (.26, .11), (0, .11)], MATS["ceil"], 8)
    moulding(N @ T((0, 0, 0)), 0, L_, H - .46, ((.08, .05), (.09, .10), (.10, .17)), "panelwoodH")
    for F, n_ in ((S, L_), (W, D_), (E, D_)):
        moulding(F, 0, n_, H - .46, ((.08, .05), (.09, .10), (.10, .17)), "panelwoodH")
    # ---------------------------------------------------------------- the two columns (sheet 14: octagonal, moulded cap 0.41)
    for x in (-2.28, 2.28):
        lathe(at(x, 0), [(.52, 0), (.52, .10), (.44, .19), (.40, .26), (.375, .30), (.375, 5.05), (.40, 5.12), (.44, 5.21), (.50, 5.31), (.54, 5.39), (.50, 5.46), (.46, 5.80)], MATS["plastergrey"], 8)
        lathe(at(x, 0, .44), [(0, 0), (.95, 0), (.95, -.44)], MATS["velvetred"], 8)                       # the ring of seating round the foot
        lathe(at(x, 0, .44), [(.52, 0), (.95, .02), (.98, -.04)], MATS["bench"], 8)
    for x in (X0 + .07, X1 - .07):                                           # pilasters answering the columns
        for z in (0, -3.4):
            box(at(x, z), (-.07 if x > 0 else -.0, -.34, 0), (.0 if x > 0 else .07, .34, H - .46), MATS["panelwood"], .012)
    # ---------------------------------------------------------------- 1 the way in: street light through the glass, the brightest thing
    lamp("AREA", P(0.03, EZ1 - .25, 2.5), 150, (1, .80, .50), 1.6, aim=P(0.1, 2.0, 1.0))
    lamp("SPOT", P(0.03, 7.6, 3.3), 80, (1, .86, .60), .25, aim=P(0.1, 4.4, .4), angle=80, blend=.7)
    lamp("AREA", P(0.6, 1.2, H - 1.15), 150, (.92, .86, .72), 6.0, aim=P(0.6, 1.2, 0))                  # dim wash off the coffers, so the ceiling is not a black lid
    put("potted_plant_01", (EX0 + .45, 8.6, 0, 20), s=1.1), put("potted_plant_02", (EX1 - .45, 8.5, 0, -30), s=1.0)
    A.trace(0.1, 6.4, "steps", .6, 2), A.trace(0.3, 4.9, "steps", .6, -4), flat(0.2, 5.6, .004, 1.6, 2.4, "puddle")
    # ---------------------------------------------------------------- 2 the lifts: one car stopped between floors, its light still on
    for x, open_ in ((-1.10, .28), (1.16, 0)):
        F = N @ T((x - X0, 0, 0))
        for q in ((-.78, -.72, 0, 2.62), (.72, .78, 0, 2.62), (-.78, .78, 2.54, 2.62)):
            box(F, (q[0], -.08, q[2]), (q[1], .02, q[3]), MATS["oldbrass"], .012)
        box(F, (-.72, .0, 0), (.72, .10, 2.54), MATS["black"]), moulding(F, -.86, .86, 2.62, ((.05, .04), (.05, .08)), "panelwoodH")
        for s in (-1, 1):
            box(F, (s * open_ + (0 if s < 0 else .02), -.10, .02), (s * (.74 + open_), -.03, 2.54), MATS["bluemetal"] if "bluemetal" in MATS else MATS["steel"], .01)
        cylinder(F @ T((0, -.10, 2.80)) @ RX(90), .19, .02, MATS["oldbrass"], n=24), text(F @ T((0, -.13, 2.80)), "2", .16, MATS["black"], depth=.002)
    lamp("SPOT", P(-1.10, -6.55, 2.2), 150, (.95, .92, .78), .22, aim=P(-1.3, -4.6, .2), angle=90, blend=.6)
    lamp("POINT", P(0.0, -6.2, 2.9), 40, (.9, .88, .74), .1)
    A.drop("vintage_suitcase", -1.9, -5.9, 40, (0, 70), only="suitcase_01"), A.garment(-.4, -5.4, "clothB", 20, 0, 1.1), A.shoe(.9, -5.0, side=True)
    # ---------------------------------------------------------------- 3 the desk: the save corner, the one place that reads as safe
    DK = at(5.90, -8.30, 0, 180)
    reception(DK, 4.5, .70, 1.05), key_cabinet(wall_frame("N", RX0, RZ0, X1, Z0) @ T((5.90 - RX0, 0, 1.80)), 3.0, 1.25, 9, 4)
    bankers_lamp(DK @ T((-1.30, -.22, 1.05))), lamp("POINT", P(4.70, -8.05, 1.35), 70, (1, .72, .38), .07)
    lamp("SPOT", P(5.90, -7.30, 3.15), 110, (1, .80, .52), .18, aim=P(5.9, -8.6, 1.0), angle=70, blend=.75)
    put("cassette_player", DK @ T((.55, -.20, 1.05)) @ RZ(8)), papers(6.6, -8.1, 1.055, 5, .5, ("doc0", "doc2", "newspaper"))
    for i, (dx, t) in enumerate(((-.62, "zh_doc1"), (.05, "zh_doc3"))):
        quad(DK @ T((dx, -.02, 1.057)) @ RX(-90) @ RZ(6 - i * 11), .22, .28, t if t in MATS else "doc1")
    put("vintage_telephone_wall_clock", DK @ T((1.55, -.18, 1.05)) @ RZ(-14), s=.8), put("office_notepads", DK @ T((-.05, .18, 1.05)))
    put("modern_arm_chair_01", (7.9, -9.3, 0, 150), s=.95), put("drawer_cabinet", (9.6, -9.5, 0, 180), s=.95)
    quad(wall_frame("N", RX0, RZ0, X1, Z0) @ T((3.3, -.06, 2.34)), 1.5, .34, "zh_sg_duty" if "zh_sg_duty" in MATS else "sg_duty")
    # ---------------------------------------------------------------- the stair and lift hall, dark but readable
    staircase(at(-4.30, -11.25, 0, 180), 1.30, 9)
    box(at(-4.30, -9.40), (-.95, -.06, 0), (.95, .06, 1.05), MATS["oldbrass"], .01)
    put("vintage_grandfather_clock_01", (-5.62, -10.55, 0, 90), s=1.05), put("GothicCommode_01", (-3.1, -10.6, 0, -90), s=.95)
    lamp("POINT", P(-4.3, -10.1, 2.9), 55, (.9, .72, .45), .09)
    lamp("SPOT", P(-4.30, -9.20, 3.05), 48, (.92, .76, .50), .16, aim=P(-4.3, -11.3, 1.2), angle=78, blend=.7)   # over the stair, so the way up reads
    put("vintage_oil_lamp", (-3.30, -10.95, .92)), lamp("POINT", P(-3.30, -10.95, 1.05), 18, (1, .62, .28), .05)
    # ---------------------------------------------------------------- what happened here
    A.drop("Chandelier_03", 0.4, 0.6, 20, (24, 14), s=1.5, sink=.12), A.rubble(0.4, 0.5, .65, 1.9), A.glass_bits(0.4, 0.6, 300, .85)
    box(Matrix(), (-1.4, -2.0, H - .16), (2.2, 1.0, H), MATS["lath"] if "lath" in MATS else MATS["ceil"])
    put("sofa_02", (8.3, 1.9, 0, -112), s=1.06), put("ArmChair_01", (6.5, 3.0, 0, 160), mat=None), put("ArmChair_01", (9.3, -1.0, 0, -140), mat=None)
    ht = put("gothic_coffee_table", (7.6, 0.9, 0, 6), s=.82)
    papers(7.5, .8, ht, 3, .1, ("newspaper", "doc1")), put("ceramic_vase_02", (7.95, 1.25, ht), s=.7)
    # porter's trolley left where the last guests dropped their bags
    TR = at(-4.30, 2.20, 0, 24)
    box(TR, (-.62, -.40, .30), (.62, .40, .38), MATS["mahogany"], .012)
    for u in (-.56, .56):
        for v in (-.34, .34):
            cylinder(TR @ T((u, v, .38)), .018, 1.02, MATS["oldbrass"], n=12)
            cylinder(TR @ T((u, v, .09)), .018, .21, MATS["oldbrass"], n=10), lathe(TR @ T((u, v, .0)), [(0, 0), (.09, .0), (.09, .09), (0, .09)], MATS["black"], 12)
    for v in (-.34, .34):
        tube([TR @ Vector((-.56, v, 1.40)), TR @ Vector((.56, v, 1.40))], .018, MATS["oldbrass"])
    put("vintage_suitcase", TR @ T((-.24, .02, .38)) @ RZ(8), only="suitcase_01"), put("vintage_suitcase", TR @ T((.30, -.06, .38)) @ RZ(-14), only="suitcase_02")
    A.garment(-3.55, 1.65, "clothD", 40, 0, 1.0)
    # the chair somebody pulled up to the desk, and a lamp at the near end so the counter is not a black slab
    put("ArmChair_01", (7.55, -6.60, 0, -36), mat=None), put("vintage_suitcase", (8.15, -7.45, 0, 28), only="suitcase_02")
    lamp("POINT", P(7.55, -8.05, 1.30), 34, (1, .74, .42), .08)
    put("sofa_02", (-4.6, 1.4, 0, 72), s=1.0), put("vintage_suitcase", (-3.4, 2.6, 0, 24), only="suitcase_01"), A.luggage(-4.9, -1.2, 30, 3)
    put("potted_plant_01", (-5.45, -0.5), s=1.15), put("potted_plant_02", (10.0, 3.3), s=1.2)
    A.corpse("slump_woman", -5.3, -4.2, 64, y=.02), A.corpse("prone_man", 3.2, -4.6, 150, pool=1.1)
    flat(3.2, -4.4, .009, 2.0, 1.3, "blood", 25), flat(1.4, -2.2, .008, 2.4, .8, "blooddry", 28), quad(E @ T((3.0, -.05, 1.3)), .8, 1.6, "bloodwall")
    A.mark(S @ T((L_ - (EX0 - X0) + .7, -.012, 1.25)), "hands", .9, 3)
    papers(1.2, 1.8, .002, 8, 1.4, ("doc0", "doc2", "newspaper")), papers(-2.4, -5.6, .002, 5, .7, ("newspaper", "doc3")), debris(1.0, .4, 0, 90, 1.2)
    for F, x, z, w, n_, t in ((W, 4.2, 2.2, 1.1, "fancy_picture_frame_02", 0), (W, 7.6, 2.1, .75, "fancy_picture_frame_01", 3), (E, 5.4, 2.2, 1.0, "fancy_picture_frame_02", -3), (S, 3.2, 2.1, .9, "fancy_picture_frame_02", 2)):
        painting(F @ T((x, 0, z)), w, w, n_, t)



ROOMS = {"office": room_office, "hall": room_hall, "storage": room_storage, "hotel": room_hotel}


WEATHER = {}                                                                # room: decay.weather() settings
FLOOR_Y, WALK = {}, {}      # per room: fn(x, z) -> height of the ground, and the rectangles [x0, z0, x1, z1] a player may be in

def camera(name):
    p, t, lens, *roll = CAMERAS[name]
    d = bpy.data.cameras.new(name)
    d.lens, d.sensor_width, d.clip_start = lens, 36, 0.03
    o = add(name, d, Matrix())
    a, b = at(p[0], p[2], p[1]).translation, at(t[0], t[2], t[1]).translation
    o.matrix_world = T(a) @ (b - a).to_track_quat("-Z", "Y").to_matrix().to_4x4() @ RZ(roll[0] if roll else 0)
    bpy.context.scene.camera = o
    return o


def setup(assets, prints):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    palette(assets, prints)


def palette(assets, prints):
    """Materials and printed matter, added to whatever file is open."""
    global PRINTS
    kit.ASSETS, PRINTS = Path(assets).resolve(), Path(prints).resolve()
    materials()
    for k in ("panelwood", "mahogany"):
        if k + "H" not in MATS:
            MATS[k + "H"] = MATS[k]
    plain("white2", (0.30, 0.28, 0.23), 0.45, coat=0.3)
    for f in PRINTS.glob("*.jpg"):
        k = f.stem
        if not k.startswith("wall"):
            printed(k, f.name, 0.95 if k.startswith(("rug", "runner")) else 0.8, 0.55 if k.startswith(("rug", "runner")) else 0.75, emit=0.5 if k == "vending" else 1.6 if k.startswith("screen") else 0.0,
                    bump=0.5 if k.startswith(("rug", "runner")) else 0.0, dirt=0.55 if k.startswith(("rug", "runner")) else 0.35)


def configure(size, samples, threads):
    s = bpy.context.scene
    r, c = s.render, s.cycles
    r.engine = "CYCLES"
    r.resolution_x, r.resolution_y = size
    if threads:
        r.threads_mode, r.threads = "FIXED", threads
    r.use_persistent_data = True
    c.samples, c.use_adaptive_sampling, c.adaptive_threshold = samples, True, 0.02
    c.use_denoising, c.denoiser, c.use_light_tree = True, "OPENIMAGEDENOISE", True
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 6, 3, 3, 4, 10
    c.sample_clamp_indirect, c.caustics_reflective, c.caustics_refractive = 3.0, False, False
    w = bpy.data.worlds.new("w")
    s.world, w.use_nodes = w, True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.010, 0.012, 0.016, 1)
    s.view_layers[0].use_pass_z = True
    img = r.image_settings
    if hasattr(img, "media_type"):
        img.media_type = "MULTI_LAYER_IMAGE"
    img.file_format, img.color_depth = "OPEN_EXR_MULTILAYER", "16"


def build(room, assets):
    MATS.clear(), LIB.clear(), kit.LIB.clear(), rnd.seed(11)
    setup(assets, Path(assets) / "prints")
    A.materials(), A.extras()
    printed("tv_static", "static.jpg", .3, emit=2.6), printed("sg_subway_lit", "sg_subway.jpg", .4, emit=1.3)
    ROOMS[room]()
    surface.apply()
    decay.weather(**WEATHER.get(room, {}))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("assets", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--cam", nargs="+", choices=list(CAMERAS), default=[])
    p.add_argument("--room", choices=ROOMS)
    p.add_argument("--size", default="960x540")
    p.add_argument("--samples", type=int, default=16)
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--save-blend", action="store_true")
    a = p.parse_args()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    rooms = {}
    for c in a.cam or [c for c in CAMERAS if a.room and c.startswith(a.room)]:
        rooms.setdefault(c.rstrip("0123456789"), []).append(c)
    size = [int(v) for v in a.size.split("x")]
    for room, cams in rooms.items():
        build(room, a.assets)
        configure(size, a.samples, a.threads)
        if a.save_blend:
            for c in cams:
                camera(c)
            bpy.ops.file.pack_all()
            bpy.ops.wm.save_as_mainfile(filepath=str(out / f"{room}.blend"), compress=True)
            continue
        for c in cams:
            o = camera(c)
            bpy.context.scene.render.filepath = str(out / f"{c}.exr")
            bpy.context.view_layer.update()
            bpy.ops.render.render(write_still=True)
            (out / f"{c}.json").write_text(json.dumps({"matrix_world": [list(r) for r in o.matrix_world], "fov_x_deg": math.degrees(o.data.angle_x), "size": size}))


import aftermath as A  # noqa: E402  (both modules build on the helpers above)
import decay  # noqa: E402
import surface  # noqa: E402
