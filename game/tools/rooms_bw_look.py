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


def look2(rid, cams, keys=(), dim=.22, keep=(), dress=None, done=True, tubes=True, grade=None):
    """keys: L() arguments as tuples, the last may be a dict; keep: (x, z, radius, factor) - old lamps in there stay; dim: factor for all the others; tubes: tubes away from kept lamps go dark."""
    LOOK[rid] = dict(cams=cams, keys=keys, dim=dim, keep=keep, dress=dress, done=done, tubes=tubes, grade=grade)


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
        if v["dress"]:
            v["dress"]()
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
