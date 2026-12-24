"""Gives every plain-coloured material a real surface: woven cloth, brushed and tarnished metal, chipped paint, moulded plastic.
Runs after a room is built and before decay.weather(); the materials keep their names and colours."""
import bpy

import kit
from kit import Nodes

CLOTH = ("cot", "blanket", "cloth", "linen", "velvet", "curtain", "sheet", "lace", "garment", "mc", "canvas", "rope", "vinyl", "felt", "seat", "shade", "drape", "fabric", "towel", "wool", "wbB")
LEAVE = ("blood", "soot", "damp", "puddle", "pane", "mirror", "glass", "flame", "night", "skin", "hair", "corpse", "mk_", "shaft", "hole", "water", "slime", "oil", "ink", "paper", "black", "shard", "twig", "roadpaint", "yellowline")
# cloth name -> (scan, metres per tile, depth of the weave)
WEAVE = {"mblanket": ("wool_boucle", .55, 2.2), "velvet": ("floral_jacquard", .42, 1.2), "curtain": ("floral_jacquard", .55, 1.2), "vinyl": ("brown_leather", .7, 1.2),
         "lace": ("floral_jacquard", .30, 1.5), "seat": ("ribbed_corduroy", .30, 1.6), "clothA": ("wool_boucle", .5, 2.0), "mc": ("rough_linen", .7, 2.6)}
# which way the grain runs in each wood scan
GRAIN = {"dark_wood": "level", "black_walnut_veneer_01": "level", "european_walnut_veneer_05": "level", "stained_pine": "level", "walnut_veneer": "upright", "rough_wood": "upright"}


class On(Nodes):
    def __init__(self, tree):
        self.t = tree


def _tex(n, tex, kind, vec):
    im = bpy.data.images.load(str(kit.ASSETS / "textures" / f"{tex}_{kind}.jpg"), check_existing=True)
    if kind != "Diffuse":
        im.colorspace_settings.name = "Non-Color"
    return n.new("ShaderNodeTexImage", {"Vector": vec}, image=im, projection="BOX", projection_blend=.12).outputs[0]


def _mean(tex, memo={}):
    if tex not in memo:
        import numpy as np
        im = bpy.data.images.load(str(kit.ASSETS / "textures" / f"{tex}_Diffuse.jpg"), check_existing=True)
        a = np.empty(len(im.pixels), np.float32)
        im.pixels.foreach_get(a)
        a = a.reshape(-1, 4)[::97, :3]
        a = np.where(a < .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
        memo[tex] = float((a @ [.2126, .7152, .0722]).mean())
    return memo[tex]


def _scaled(n, pos, size):
    return n.new("ShaderNodeVectorMath", {0: pos, 1: (1 / size,) * 3}, operation="MULTIPLY").outputs[0]


def _stretch(n, pos, v):
    return n.new("ShaderNodeVectorMath", {0: pos, 1: v}, operation="MULTIPLY").outputs[0]


def _bump(n, h, dist, strength=1.0, normal=None):
    return n.new("ShaderNodeBump", {"Height": h, "Strength": strength, "Distance": dist, **({"Normal": normal} if normal else {})}).outputs[0]


def cloth(n, b, col, name):
    tex, size, depth = next((v for k, v in WEAVE.items() if name.startswith(k)), ("hessian_230", .70, 2.6))
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    vec = _scaled(n, pos, size)
    lum = n.math("DIVIDE", n.new("ShaderNodeRGBToBW", {0: _tex(n, tex, "Diffuse", vec)}).outputs[0], _mean(tex))
    lum = n.math("POWER", lum, 2.2 if tex != "wool_boucle" else .9)
    c = n.mix(1.0, (*col, 1), n.new("ShaderNodeCombineColor", {0: lum, 1: lum, 2: lum}).outputs[0], "MULTIPLY")
    use = n.ramp(n.noise(pos, 3.1, 6), .40, .66)                                    # rubbed thin and washed pale where hands and backs have been
    c = n.mix(n.math("MULTIPLY", use, .38), c, (*[min(1, v * 1.35 + .035) for v in col], 1))
    c = n.mix(n.math("MULTIPLY", n.ramp(n.noise(pos, 1.6, 7), .56, .70), .5), c, (.045, .032, .018, 1))
    nor = n.new("ShaderNodeNormalMap", {"Color": _tex(n, tex, "nor_gl", vec), "Strength": depth}).outputs[0]
    fold = n.math("ADD", n.noise(_stretch(n, pos, (5, 15, 9)), 1.0, 3), n.math("MULTIPLY", n.noise(_stretch(n, pos, (17, 6, 11)), 1.0, 3), .6))
    nor = _bump(n, fold, .045, .9, nor)
    leather = name.startswith("vinyl")
    return c, (n.new("ShaderNodeMix", {0: use, 2: .30, 3: .62}).outputs[0] if leather else .92), nor, {"Sheen Weight": 0 if leather else .35, "Sheen Roughness": .4, "Coat Weight": .25 if leather else 0}


def _edge(n, r):
    """1 on worn outer edges, found by comparing the true normal with a rounded one."""
    geo = n.new("ShaderNodeNewGeometry")
    bev = n.new("ShaderNodeBevel", {"Radius": r}, samples=4).outputs[0]
    d = n.new("ShaderNodeVectorMath", {0: geo.outputs["Normal"], 1: bev}, operation="DOT_PRODUCT").outputs[1]
    return n.math("SUBTRACT", 1.0, n.ramp(d, .72, .985)), geo.outputs["Position"]


def metal(n, b, col, rough):
    edge, pos = _edge(n, .008)
    broad = n.ramp(n.noise(pos, 6.5, 7), .38, .66)
    brush = n.noise(_stretch(n, pos, (14, 14, 260)), 1.0, 2)
    pits = n.ramp(n.noise(pos, 90, 3), .60, .72)
    c = n.mix(n.math("MULTIPLY", broad, .62), (*[min(1, v * 1.12) for v in col], 1), (*[v * .30 + a for v, a in zip(col, (.012, .009, .005))], 1))
    c = n.mix(n.math("MULTIPLY", pits, .6), c, (.045, .022, .010, 1))
    c = n.mix(n.math("MULTIPLY", edge, .7), c, (*[min(1, v * 1.5 + .05) for v in col], 1))
    r = n.math("ADD", n.new("ShaderNodeMix", {0: broad, 2: max(.10, rough * .75), 3: min(.8, rough + .26)}).outputs[0], n.math("MULTIPLY", n.math("SUBTRACT", brush, .5), .22))
    return c, r, _bump(n, n.math("ADD", n.math("MULTIPLY", brush, .35), n.math("MULTIPLY", pits, -1.0)), .0012, .8), {}


def paint(n, b, col, rough, coat):
    edge, pos = _edge(n, .010)
    chipn = n.math("ADD", n.math("MULTIPLY", n.noise(pos, 7, 8), .7), n.math("MULTIPLY", n.noise(pos, 34, 5), .3))
    chip = n.ramp(n.math("ADD", chipn, n.math("MULTIPLY", edge, .20)), .635, .650)
    wear = n.ramp(n.noise(pos, 2.8, 7), .38, .68)
    scr = n.ramp(n.noise(_stretch(n, pos, (3, 3, 120)), 1.0, 2), .66, .74)
    c = n.mix(n.math("MULTIPLY", wear, .40), (*col, 1), (*[v * .52 + .010 for v in col], 1))
    c = n.mix(n.math("MULTIPLY", scr, .22), c, (*[min(1, v * 1.5 + .04) for v in col], 1))
    c = n.mix(chip, c, (.060, .040, .026, 1))
    r = n.new("ShaderNodeMix", {0: wear, 2: max(.14, rough * .72), 3: min(.9, rough + .22)}).outputs[0]
    r = n.new("ShaderNodeMix", {0: chip, 2: r, 3: .85}).outputs[0]
    h = n.math("ADD", n.math("MULTIPLY", n.noise(pos, 140, 2), .10), n.math("SUBTRACT", 1.0, chip))
    return c, r, _bump(n, h, .0022, .8), {"Coat Weight": coat}


def apply():
    done = 0
    for o in bpy.data.objects:
        if o.type == "MESH" and o.data and len(o.data.vertices):
            lo, hi = o.bound_box[0], o.bound_box[6]
            x, y, z = (hi[k] - lo[k] for k in range(3))
            o["upright"], o["level"] = float(z > 1.5 * max(x, y)), float(max(x, y) > 1.5 * z)
    for m in bpy.data.materials:
        name = m.name.split(".")[0]
        if m.library or not m.use_nodes or not m.users or name.startswith(LEAVE):
            continue
        for b in [x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"]:
            i = b.inputs
            if i["Base Color"].is_linked or i["Normal"].is_linked or i["Roughness"].is_linked or i["Emission Strength"].default_value > .05 or i["Transmission Weight"].default_value > .1 or i["Alpha"].is_linked or i["Alpha"].default_value < 1:
                continue
            n, col = On(m.node_tree), tuple(i["Base Color"].default_value)[:3]
            rough, coat = i["Roughness"].default_value, i["Coat Weight"].default_value
            if name.startswith(CLOTH):
                c, r, nor, more = cloth(n, b, col, name)
            elif i["Metallic"].default_value > .5:
                c, r, nor, more = metal(n, b, col, rough)
            else:
                c, r, nor, more = paint(n, b, col, rough, coat)
            for k, v in {"Base Color": c, "Roughness": r, "Normal": nor, **more}.items():
                if hasattr(v, "links"):
                    n.t.links.new(v, i[k])
                else:
                    i[k].default_value = v
            done += 1
    return done
