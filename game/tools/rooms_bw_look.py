"""Second picture standard for the city, hospital and laboratory: long lenses from hidden places, one visible key light, the rest of the room sinks.
Every room keeps its set; look2() replaces cameras, turns the old even light down, adds the key and hangs a few more things on bare walls."""
import math
import sys

import bpy
from mathutils import Matrix, Vector

import interiors as I
import kit
from interiors import RX, RY, at, flat, papers, put, quad, tube, wall_frame
from kit import MATS, RZ, T, box, cylinder, lamp, rnd, text

LOOK = {}
COLD, MOON, WARM, SODIUM, RED, CLINIC, FIRE = (.72, .86, 1), (.50, .66, 1), (1, .70, .38), (1, .55, .18), (1, .10, .06), (.80, .96, .90), (1, .48, .16)


def L(kind, x, y, z, e, col, size=.1, aim=None, **k):
    return lamp(kind, at(x, z, y).translation, e, col, size, aim=at(aim[0], aim[2], aim[1]).translation if aim else None, **k)


def look2(rid, cams, keys=(), dim=.22, keep=(), dress=None, done=True, tubes=True, grade=None, area=None):
    """keys: L() arguments as tuples, the last may be a dict; keep: (x, z, radius, factor) - old lamps in there stay; dim: factor for all the others; tubes: tubes away from kept lamps go dark."""
    LOOK[rid] = dict(cams=cams, keys=keys, dim=dim, keep=keep, dress=dress, done=done, tubes=tubes, grade=grade, area=area)


# ---------------------------------------------------------------- scanned surfaces in place of flat paint
def scan(name, tex, size, col, rough=(.3, .6), coat=0.0, chroma=.35, bump=1.0, contrast=1.0, spread=True, drips=.35, turn=0):
    """Scan brought to the average colour `col`; chroma: how much of the scan's own hue stays; rough: polished and dull places; drips: rare runs of dirty water."""
    import surface
    m, n = kit.new_mat(name)
    obj, pos = n.new("ShaderNodeTexCoord").outputs["Object"], n.new("ShaderNodeNewGeometry").outputs["Position"]
    vec = n.new("ShaderNodeVectorMath", {0: obj, 1: (1 / size,) * 3}, operation="MULTIPLY").outputs[0]
    if turn:
        vec = n.new("ShaderNodeVectorRotate", {"Vector": vec, "Angle": math.radians(turn)}, rotation_type="Y_AXIS").outputs[0]
    dif, k = surface._tex(n, tex, "Diffuse", vec), 1 / surface._mean(tex)
    if spread:                                                              # second copy, shifted and larger, so that no patch is seen twice
        v2 = n.new("ShaderNodeVectorMath", {0: vec, 1: (.731,) * 3, 2: (.37, .61, .19)}, operation="MULTIPLY_ADD").outputs[0]
        dif = n.mix(n.ramp(n.noise(pos, .9, 5), .46, .54), dif, surface._tex(n, tex, "Diffuse", v2))
    lum = n.math("POWER", n.math("MULTIPLY", n.new("ShaderNodeRGBToBW", {0: dif}).outputs[0], k), contrast)
    grey = n.new("ShaderNodeCombineColor", {0: lum, 1: lum, 2: lum}).outputs[0]
    hue = n.mix(1.0, dif, (k, k, k, 1), "MULTIPLY")
    c = n.mix(1.0, n.mix(chroma, grey, hue), (*col, 1), "MULTIPLY")
    use = n.ramp(n.noise(pos, 1.3, 7), .36, .66)
    c = n.mix(n.math("MULTIPLY", use, .35), c, (*[v * .45 for v in col], 1))
    if drips:
        q = n.new("ShaderNodeVectorMath", {0: pos, 1: (5.5, 5.5, .22)}, operation="MULTIPLY").outputs[0]
        run = n.math("MULTIPLY", n.ramp(n.noise(q, 1.0, 4), .60, .72), n.ramp(n.noise(pos, .55, 2), .52, .62))
        c = n.mix(n.math("MULTIPLY", run, drips), c, (.030, .020, .010, 1))
    r = n.new("ShaderNodeMix", {0: n.math("ADD", n.math("MULTIPLY", use, .6), n.math("MULTIPLY", surface._tex(n, tex, "Rough", vec), .4)), 2: rough[0], 3: rough[1]}).outputs[0]
    nor = n.new("ShaderNodeNormalMap", {"Color": surface._tex(n, tex, "nor_gl", vec), "Strength": bump * 1.4}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": r, "Normal": nor, "Coat Weight": coat, "Coat Roughness": .12}))
    return m


SWAP = dict(
    apt=dict(ceil=("worn_plaster_wall", 2.6, (.20, .17, .12), dict(rough=(.6, .9))), linobrown=("linoleum_brown", .9, (.12, .075, .04), dict(coat=.3))),
    hosp=dict(
        paintgreen=("peeling_painted_wall", 2.4, (.115, .155, .118), dict(rough=(.28, .6), coat=.12, chroma=.12, contrast=1.5)), paintcream=("worn_plaster_wall", 2.6, (.26, .235, .165), dict(rough=(.4, .8), chroma=.3)),
        tilewhite=("long_white_tiles", 1.9, (.40, .41, .355), dict(rough=(.10, .40), coat=.5, spread=False, contrast=1.6, chroma=.5, bump=1.6)), tilesq=("marble_tiles", 1.5, (.36, .37, .33), dict(rough=(.12, .45), coat=.4, spread=False)),
        tilegreen=("long_white_tiles", 1.5, (.035, .105, .070), dict(rough=(.08, .35), coat=.6, spread=False, contrast=2.2, chroma=0, bump=1.6)), lino=("floor_tiles_06", 1.2, (.17, .165, .135), dict(rough=(.14, .55), coat=.35, spread=False, contrast=1.3, chroma=.5, drips=0)),
        linobrown=("linoleum_brown", .9, (.13, .08, .045), dict(rough=(.16, .5), coat=.35, drips=0)), tiledirty=("worn_tile_floor", .8, (.15, .15, .125), dict(rough=(.12, .6), coat=.3, spread=False, drips=0)),
        clinicpaint=("green_metal_rust", 1.5, (.21, .29, .25), dict(rough=(.18, .45), coat=.3, chroma=.25)), steelgrey=("rusty_metal_04", 1.2, (.12, .14, .125), dict(rough=(.25, .55), chroma=.3)),
        concgrey=("concrete_wall_004", 2.0, (.17, .17, .155), dict(rough=(.5, .85), spread=False)), frostwhite=("blue_metal_plate", 2.4, (.42, .48, .51), dict(rough=(.22, .5), chroma=.08, coat=.2)),
        bench=("rough_wood", .9, (.16, .085, .04), dict(rough=(.25, .6), coat=.25)), enamel=("green_metal_rust", 1.1, (.30, .33, .28), dict(rough=(.14, .4), coat=.5, chroma=.1)), concbase=("dirty_tiles", 1.2, (.05, .06, .05), dict(rough=(.12, .4), coat=.4, chroma=.1))),
)
HOSP = ("atrium", "hospital", "h_nurse", "records", "h_xray", "hstair", "ward", "pharm", "h_chem", "h_mix", "h_iso", "theatre", "h_dir", "morgue", "h_cold")


def reface(area):
    """Exchange flat or streaky materials of the finished set for the area's scans; the names stay, so weathering and coverage treat them as before."""
    table, new = SWAP.get(area, {}), {}
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        for i, m in enumerate(o.data.materials):
            b = m.name.split(".")[0] if m and not m.library else None
            if b in table:
                if b not in new:
                    tex, size, col, kw = table[b]
                    new[b] = scan(b, tex, size, col, **kw)
                if m is not new[b]:
                    o.data.materials[i] = new[b]


def centre(o):
    b = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return sum(b, Vector()) / 8


def wrap(rid, fn):
    v = LOOK[rid]

    def build():
        fn()
        bpy.context.view_layer.update()
        def factor(p):
            for x, z, r, f in v["keep"]:
                if (p.x - x) ** 2 + (p.y + z) ** 2 < r * r:
                    return f
        for o in list(bpy.data.objects):
            if o.type == "LIGHT":
                o.data.energy *= factor(o.matrix_world.translation) or v["dim"]
        if v["tubes"]:
            off = {"tubelight": "tubeoff", "tubedim": "tubeoff"}
            for o in list(bpy.data.objects):
                if o.type == "MESH" and len(o.data.materials) and o.data.materials[0] and o.data.materials[0].name in off and not factor(centre(o)):
                    o.data.materials[0] = MATS[off[o.data.materials[0].name]]
        for k in v["keys"]:
            L(*(k[:-1] if isinstance(k[-1], dict) else k), **(k[-1] if isinstance(k[-1], dict) else {}))
        for o in bpy.data.objects:                                          # half the distance between warm and cold; the film look does the rest
            if o.type == "LIGHT":
                c = o.data.color
                m = max(c)
                o.data.color = [q * .58 + m * .42 * w for q, w in zip(c, (1, .92, .82))]
        if v["dress"]:
            v["dress"]()
        reface(v["area"] or ("hosp" if rid in HOSP else "apt"))
    build.look2 = True
    return build


def apply(rid, fn, cams, look):
    """Called by the registration of every room: (function, cameras, grading, done)."""
    v = LOOK.get(rid)
    if not v:
        return fn, cams, look, False
    if fn is not None and not getattr(fn, "look2", False):
        fn = wrap(rid, fn)
    return fn, v["cams"], {**(look or {}), **(v["grade"] or {})} or None, v["done"]


# ---------------------------------------------------------------- things for bare walls
def moulding(F, a, b, z, mat="panelwood", h=.09, d=.05):
    """Profiled rail along a wall between a and b."""
    box(F, (a, -d, z), (b, 0, z + h * .45), MATS[mat], .008), box(F, (a, -d * .6, z + h * .45), (b, 0, z + h), MATS[mat], .008)


def panels(F, a, b, z0, z1, n, mat="panelwood"):
    """Wainscot: stiles, rails and raised fields."""
    w = (b - a) / n
    box(F, (a, -.022, z0), (b, 0, z1), MATS[mat])
    for i in range(n):
        box(F, (a + i * w + .07, -.036, z0 + .10), (a + (i + 1) * w - .07, -.02, z1 - .09), MATS[mat], .012)
    moulding(F, a, b, z1, mat), box(F, (a, -.05, z0), (b, 0, z0 + .09), MATS[mat], .008)


def pipes(F, a, b, z, n=2, mat="iron", drop=None):
    """Parallel pipes on clips; drop = (x, z to) sends the last one down the wall."""
    for i in range(n):
        q = z + i * .13
        tube([F @ Vector((a, -.08, q)), F @ Vector((b, -.08, q))], .028 if i % 2 else .042, MATS[mat])
        for k in range(int((b - a) / 1.1) + 1):
            box(F, (a + .15 + k * 1.1, -.13, q - .05), (a + .19 + k * 1.1, 0, q + .05), MATS[mat], .004)
    if drop:
        tube([F @ Vector((drop[0], -.08, z)), F @ Vector((drop[0], -.08, drop[1]))], .034, MATS[mat]), cylinder(F @ T((drop[0], -.08, (z + drop[1]) / 2)) @ RX(90), .07, .03, MATS["rust" if "rust" in MATS else mat], n=16)


def conduit(F, pts, r=.013, mat="iron"):
    tube([F @ Vector((x, -.03, z)) for x, z in pts], r, MATS[mat])


def switch(F, x, z=1.2):
    box(F, (x - .045, -.025, z - .07), (x + .045, 0, z + .07), MATS["bakelite" if "bakelite" in MATS else "black"], .008), box(F, (x - .008, -.045, z - .01), (x + .008, -.02, z + .03), MATS["whitepaint" if "whitepaint" in MATS else "enamel"])


def frames(F, items):
    """Framed pictures: (x, z, w, h, printed material)."""
    for x, z, w, h, m in items:
        G = F @ T((x, 0, z)) @ RY(rnd.uniform(-2.5, 2.5))
        box(G, (-w / 2 - .035, -.03, -h / 2 - .035), (w / 2 + .035, 0, h / 2 + .035), MATS["panelwood" if "panelwood" in MATS else "black"], .008)
        if m not in MATS:
            I.printed(m, f"{m}.jpg")
        quad(G @ T((0, -.032, 0)), w, h, m)


def beam(a, b, r0, r1, col=COLD, k=.05):
    import aftermath as A
    A.shaft(a, b, r0, r1, col, k)


import rooms_bw_look_data  # noqa: E402,F401  (the entries)
