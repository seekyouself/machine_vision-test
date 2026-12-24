"""Region two, lower town: the tram hill, Customs Square and the great hall of the harbour precinct."""
import math
import random
from pathlib import Path

import aftermath as A
import bpy
import grade
import interiors as I
import kit
import rooms_civic as RC
import sets as K
from interiors import RX, RY, at, flat, lathe, moulding, papers, polished, put, quad, tube, wall_frame, wire
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, new_mat, plain, rnd, text, textured
from mathutils import Matrix, Vector

FONTS = Path(__file__).resolve().parents[2]
WARM, MOON, SODIUM = (1, .66, .34), (.46, .63, 1.0), (1, .56, .22)


# ---------------------------------------------------------------- shared helpers
def art(name, draw, size, **kw):
    """Printed matter of this region, drawn once with PIL and kept with the other prints."""
    from PIL import Image, ImageDraw
    f = I.PRINTS / f"lower_{name}.jpg"
    if not f.exists():
        im = Image.new("RGB", size, "#d8d2bd")
        draw(im, ImageDraw.Draw(im))
        im.save(f, quality=90)
    MATS.pop(f"lower_{name}", None)
    return I.printed(f"lower_{name}", f.name, **kw)


def font(kind, size):
    from PIL import ImageFont
    if kind == "sans":
        return ImageFont.truetype(kit.FONT, size)
    return ImageFont.truetype(str(next(p for p in (kit.ASSETS.parent / "fonts" / "ttf", kit.ASSETS / "fonts") if p.exists()) / f"{kind}.ttf"), size)


def line(d, x, y, s, f, fill="#181410"):
    d.text((x, y), s, font=f, fill=fill, anchor="mm")


PROTO = {}


def inst(key, M, make):
    """Copy of a small part built once: make(Matrix()) returns one object or a list."""
    if key not in PROTO or PROTO[key][0] is not MATS.get("brass"):
        o = make(Matrix())
        o = o if isinstance(o, (list, tuple)) else [o]
        PROTO[key] = (MATS["brass"], o)
        for q in o:
            q.matrix_world = T((0, 0, -500)) @ q.matrix_world
            q.hide_render = True
    for q in PROTO[key][1]:
        c = q.copy()
        c.hide_render, c.matrix_world = False, M @ T((0, 0, 500)) @ q.matrix_world
        bpy.context.scene.collection.objects.link(c)


def prism(F, poly, y0, y1, mat, bevel=0.0):
    """Polygon in F's XZ plane pushed from y0 to y1."""
    n = len(poly)
    o = mesh("prism", [(x, y, z) for y in (y0, y1) for x, z in poly], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], F, MATS[mat])
    if bevel:
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments = bevel, 2
    return o


def arch_wall(F, w, h, aw, spring, t, mat, n=20, rise=None):
    """Wall panel centred on F (front at y 0, back at t) with a round-headed opening."""
    r, rise = aw / 2, rise or aw / 2
    arc = [(-r * math.cos(math.pi * i / n), spring + rise * math.sin(math.pi * i / n)) for i in range(n + 1)]
    quads = [[(-w / 2, 0), (-r, 0), (-r, spring), (-w / 2, spring)], [(r, 0), (w / 2, 0), (w / 2, spring), (r, spring)]]
    top = [(-w / 2 + w * i / n, h) for i in range(n + 1)]
    quads += [[arc[i], arc[i + 1], top[i + 1], top[i]] for i in range(n)]
    quads += [[(-w / 2, spring), arc[0], top[0]], [arc[n], (w / 2, spring), top[n]]]
    v, f = [], []
    for y in (0, t):
        for q in quads:
            k = len(v)
            v += [(x, y, z) for x, z in q]
            f.append(tuple(range(k, k + len(q))) if y == 0 else tuple(range(k, k + len(q)))[::-1])
    rim = [(-r, 0)] + arc + [(r, 0)]
    for a, b in zip(rim, rim[1:]):
        k = len(v)
        v += [(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], t, b[1]), (a[0], t, a[1])]
        f.append((k, k + 1, k + 2, k + 3))
    return mesh("archwall", v, f, F, MATS[mat])


def arc_band(F, r0, r1, spring, y0, y1, mat, n=24, a0=0, a1=180):
    v = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        v += [(r * math.cos(a), y, spring + r * math.sin(a)) for r, y in ((r0, y1), (r0, y0), (r1, y0), (r1, y1))]
    f = [(i * 4 + j, (i + 1) * 4 + j, (i + 1) * 4 + j + 1, i * 4 + j + 1) for i in range(n) for j in range(3)] + [(0, 1, 2, 3), (4 * n + 3, 4 * n + 2, 4 * n + 1, 4 * n)]
    return mesh("arcband", v, f, F, MATS[mat])


def link(M, r=.022, mat="chainsteel"):
    return tube([M @ Vector((r * .62 * math.cos(k * .7854), 0, r * 1.35 * math.sin(k * .7854))) for k in range(9)], r * .27, MATS[mat])


def bigchain(points, r=.036, sag=0.0):
    """Heavy chain through game points (x, y, z), links shared."""
    P = [at(p[0], p[2], p[1]).translation for p in points]
    k = 0
    for a, b in zip(P, P[1:]):
        L = (b - a).length
        n = max(2, int(L / (r * 2.05)))
        for i in range(n):
            t = (i + .5) / n
            p = a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t)))
            d = (b - a).normalized() - Vector((0, 0, sag * 4 * (1 - 2 * t) / L))
            inst(f"link{r}", T(p) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4() @ RZ(90 * (k % 2)), lambda M: link(M, r))
            k += 1


def pulley(M, r=.16, mat="oldbrass"):
    """Grooved wheel, axle along M's y."""
    Q = M @ RX(90)
    lathe(Q, [(0, -.03), (r * .2, -.03), (r * .22, -.012), (r * .78, -.012), (r, -.035), (r * .9, 0), (r, .035), (r * .78, .012), (r * .22, .012), (r * .2, .03), (0, .03)], MATS[mat], 32)
    for s in (-1, 1):
        box(M, (-.022, s * .055 - .008, -.05), (.022, s * .055 + .008, r * 1.5), MATS["iron"], .004)


def column(M, h, r=.15, mat="marblewhite", cap="brass", base=.22):
    """Round shaft with entasis, turned base and a leafy bronze capital."""
    box(M, (-r * 1.45, -r * 1.45, 0), (r * 1.45, r * 1.45, base * .4), MATS["marbledark"], .01)
    lathe(M, [(r * 1.4, base * .4), (r * 1.42, base * .6), (r * 1.15, base * .7), (r * 1.12, base * .8), (r * 1.25, base * .9), (r * 1.02, base), (r * 1.03, h * .4), (r * .88, h - r * 2.2)], MATS[mat], 32)
    z = h - r * 2.2
    lathe(M, [(r * .95, z - .02), (r * 1.0, z), (r * .9, z + .02), (r * .95, z + r * .8), (r * 1.25, z + r * 1.6), (r * 1.3, z + r * 1.75), (0, z + r * 1.75)], MATS[cap], 32)
    for i in range(8):
        a = i * 45
        lathe(M @ RZ(a) @ T((r * 1.12, 0, z + r * 1.32)) @ RX(90), [(0, -r * .22), (r * .30, -r * .2), (r * .30, r * .2), (0, r * .22)], MATS[cap], 14)
        prism(M @ RZ(a + 22.5) @ T((0, -r * 1.0, 0)), [(-r * .3, z + .01), (r * .3, z + .01), (r * .22, z + r * .8), (0, z + r * 1.1), (-r * .22, z + r * .8)], -.02, .03, cap, .006)
    box(M, (-r * 1.5, -r * 1.5, h - r * .45), (r * 1.5, r * 1.5, h), MATS["marblewhite"], .012)


def marble(name, col, vein, rough=(.05, .30), scale=1.6):
    m, n = new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    w = n.new("ShaderNodeVectorMath", {0: pos, 1: n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeTexNoise", {"Vector": pos, "Scale": 1.3, "Detail": 5.0}).outputs[1], 1: (1.5, 1.5, 1.5)}, operation="MULTIPLY").outputs[0]}, operation="ADD").outputs[0]
    v = n.math("ABSOLUTE", n.math("SUBTRACT", n.noise(w, scale, 6), .5))
    wear = n.noise(pos, 1.1, 6)
    c = n.mix(n.ramp(v, .035, .0), (*col, 1), (*vein, 1))
    c = n.mix(n.math("MULTIPLY", n.ramp(wear, .45, .75), .35), c, tuple(k * .35 for k in col) + (1,))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": n.new("ShaderNodeMix", {0: n.ramp(wear, .35, .7), 2: rough[0], 3: rough[1]}).outputs[0], "Coat Weight": .3}))
    return m


def chequer(name, size=.62, a=(.50, .47, .40), b=(.014, .015, .016)):
    """Black and white marble squares: each its own slab, veined, worn dull where people walked, wet near (0, 1)."""
    m, n = new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    s = n.new("ShaderNodeSeparateXYZ", {0: pos}).outputs
    u, v = (n.math("DIVIDE", s[i], size) for i in (0, 1))
    fu, fv = n.math("FLOOR", u), n.math("FLOOR", v)
    odd = n.math("PINGPONG", n.math("ADD", fu, fv), 1)
    rn = n.new("ShaderNodeTexWhiteNoise", {"Vector": n.new("ShaderNodeCombineXYZ", {0: fu, 1: fv}).outputs[0]}).outputs[0]
    off = n.new("ShaderNodeCombineXYZ", {0: n.math("MULTIPLY", rn, 40), 1: n.math("MULTIPLY", rn, 17), 2: rn}).outputs[0]
    p = n.new("ShaderNodeVectorMath", {0: pos, 1: off}, operation="ADD").outputs[0]
    p = n.new("ShaderNodeVectorMath", {0: p, 1: n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeTexNoise", {"Vector": p, "Scale": 1.6, "Detail": 4.0}).outputs[1], 1: (1.2,) * 3}, operation="MULTIPLY").outputs[0]}, operation="ADD").outputs[0]
    vn = n.math("ABSOLUTE", n.math("SUBTRACT", n.noise(p, 2.1, 6), .5))
    vein = n.ramp(vn, .03, 0)
    white = n.mix(vein, tuple(k * 1 for k in a) + (1,), (.20, .19, .17, 1))
    white = n.mix(n.math("MULTIPLY", rn, .4), white, (.34, .30, .23, 1))
    black = n.mix(n.math("MULTIPLY", vein, .5), (*b, 1), (.16, .16, .15, 1))
    col = n.mix(odd, white, black)
    e = lambda f: n.math("MINIMUM", n.math("FRACT", f), n.math("SUBTRACT", 1, n.math("FRACT", f)))
    joint = n.math("LESS_THAN", n.math("MINIMUM", e(u), e(v)), .008)
    wear = n.ramp(n.noise(pos, .8, 7), .40, .68)
    col = n.mix(joint, n.mix(n.math("MULTIPLY", wear, .35), col, (.06, .05, .035, 1)), (.02, .018, .014, 1))
    dist = n.new("ShaderNodeVectorMath", {0: pos, 1: (1.3, -1.6, 0)}, operation="DISTANCE").outputs["Value"]
    wet = n.ramp(n.math("ADD", dist, n.math("MULTIPLY", n.math("SUBTRACT", n.noise(pos, .9, 5), .5), 5)), 2.4, 1.9)
    r = n.new("ShaderNodeMix", {0: wear, 2: .10, 3: .38}).outputs[0]
    r = n.new("ShaderNodeMix", {0: wet, 2: r, 3: .03}).outputs[0]
    col = n.mix(n.math("MULTIPLY", wet, .45), col, (.01, .01, .012, 1))
    nor = n.new("ShaderNodeBump", {"Height": n.math("SUBTRACT", n.math("MULTIPLY", rn, .15), joint), "Strength": .35, "Distance": .004}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": r, "Normal": nor}))
    return m


def bronze(name, col=(.20, .115, .045), green=(.05, .13, .10), amount=.62, rough=.27):
    m, n = new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    p2 = n.new("ShaderNodeVectorMath", {0: pos, 1: (3, 3, .7)}, operation="MULTIPLY").outputs[0]
    g = n.math("MULTIPLY", n.ramp(n.noise(p2, 1.6, 8), .50, .72), amount)
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(g, n.mix(n.noise(pos, 5, 6), (*col, 1), tuple(c * .4 for c in col) + (1,)), (*green, 1)), "Metallic": n.math("SUBTRACT", 1, g), "Roughness": n.new("ShaderNodeMix", {0: g, 2: rough, 3: .75}).outputs[0]}))
    return m


def moon_from(target, hole, dist, energy, angle, size=.10, color=MOON, blend=.25):
    a, b = Vector(at(target[0], target[2], target[1]).translation), Vector(at(hole[0], hole[2], hole[1]).translation)
    return lamp("SPOT", a + (b - a).normalized() * dist, energy, color, size, aim=a, angle=angle, blend=blend)


def L(kind, x, y, z, e, col, size=.1, aim=None, **k):
    return lamp(kind, at(x, z, y).translation, e, col, size, aim=at(aim[0], aim[2], aim[1]).translation if aim else None, **k)


# ---------------------------------------------------------------- police: a customs palace, later a precinct
G2, CEIL = 4.2, 8.7                    # gallery floor, main ceiling
BAYS = (-4.4, -1.95, .5, 2.95, 5.4)     # arcade axes (z)


def hall_materials():
    RC.extras()
    marble("marblewhite", (.42, .39, .32), (.17, .15, .12)), marble("marbledark", (.018, .030, .024), (.10, .12, .09)), marble("marblestep", (.36, .33, .27), (.16, .14, .11), (.16, .45))
    chequer("chequer"), bronze("bronze"), bronze("bronzebright", (.46, .28, .10), amount=.30, rough=.36), bronze("bronzedark", (.095, .058, .026), (.035, .075, .058), .55)
    K.glazed("tilegreen", (.018, .085, .050), .20, .10), K.glazed("tilecream", (.30, .28, .19), .20, .10)
    polished("hallplaster", "plastered_wall_04", 3.0, (.62, .56, .42), (.55, .8), 0), polished("hallstone", "plastered_wall_04", 2.4, (.70, .64, .50), (.5, .75), 0), textured("carpet", "velour_velvet", 1.0, (.50, .035, .028))
    textured("coffer", "plastered_wall_04", 2.2, (.40, .37, .29)), textured("cofferdeep", "plastered_wall_04", 2.2, (.13, .20, .17))
    polished("rail", "black_walnut_veneer_01", 1.3, (.50, .27, .17), (.10, .4), .6), plain("moonglass", (.10, .17, .30), .5, emit=.30), plain("dimglass", (.05, .085, .15), .5, emit=.16), plain("lead", (.10, .105, .115), .55, .85)
    plain("ropered", (.16, .012, .012), .9), plain("opalbig", (1, .66, .34), .4, emit=3.2), plain("steelgrey", (.13, .15, .14), .42, .3), plain("bluelamp", (.05, .16, .9), .3, emit=2.2), plain("canvas", (.17, .16, .12), .95)
    lines = ("CITY HOSPITAL", "PIER THREE", "RIVERSIDE PARK", "SUBWAY, LINE 2", "CITY HOSPITAL", "FOUNDERS SQUARE")
    for i, s in enumerate(lines):
        def draw(im, d, i=i, s=s):
            from PIL import Image
            d.rectangle((0, 0, 420, 82), fill="#8c1712"), line(d, 210, 42, "MISSING", font("sans", 66), "#efe8d4")
            ph = Image.open(I.PRINTS / f"photo{i}.jpg").convert("RGB")
            w = min(ph.size)
            ph = ph.crop(((ph.size[0] - w) // 2, 0, (ph.size[0] + w) // 2, w)).resize((340, 340))
            im.paste(ph, (40, 100)), line(d, 210, 470, "LAST SEEN:", font("sans", 30)), line(d, 210, 512, s, font("sans", 31), "#8c1712" if "HOSPITAL" in s else "#181410")
        art(f"missing{i}", draw, (420, 550), rough=.7, dirt=.15)
    def duty(im, d):
        line(d, 300, 50, "CHANNEL 6  /  ON DUTY TONIGHT", font("sans", 28)), line(d, 300, 96, "SEPTEMBER 27", font("type", 34))
        for i, (a, b) in enumerate((("DORIS", "FRONT DESK"), ("ORTIZ", "STUDIO"), ("BRANDT", "CONTROL"), ("MILO", "ROOF"), ("L. SHAW", "OUT - PARK"))):
            y = 170 + i * 84
            d.line((30, y + 40, 570, y + 40), fill="#7b7566", width=2), d.text((50, y - 14), a, font=font("type", 38), fill="#181410"), d.text((290, y - 14), b, font=font("type", 34), fill="#181410")
        d.text((40, 640), "NOBODY CAME TO", font=font("type", 52), fill="#a01410"), d.text((40, 700), "RELIEVE US.", font=font("type", 52), fill="#a01410")
    art("duty", duty, (600, 790), rough=.7, dirt=.15)
    def plate(im, d):
        im.paste("#0c2238", (0, 0, 1000, 200)), d.rectangle((12, 12, 988, 188), outline="#d8d2bd", width=6), line(d, 430, 72, "HARBOR BROADCASTING", font("sans", 64), "#e8e2cf"), line(d, 430, 146, "ALL VISITORS REPORT TO THE FRONT DESK", font("sans", 30), "#e8e2cf")
        d.ellipse((830, 28, 974, 172), fill="#c23318"), line(d, 902, 98, "6", font("sans", 120), "#f4ead2")
    art("desk", plate, (1000, 200), rough=.4, dirt=.2, emit=.05)


def baluster(M):
    return lathe(M, [(.030, 0), (.030, .05), (.013, .08), (.013, .16), (.026, .24), (.034, .32), (.026, .42), (.012, .56), (.012, .70), (.026, .76), (.020, .80), (.030, .84), (.030, .88)], MATS["brass"], 12)


def balustrade(a, b, step=.165, h=.88, ends=(True, True)):
    """Brass balusters between two game points (x, y, z) under a walnut handrail; slopes are allowed."""
    A_, B_ = at(a[0], a[2], a[1]).translation, at(b[0], b[2], b[1]).translation
    flat_ = math.hypot(B_.x - A_.x, B_.y - A_.y)
    n = max(1, round(flat_ / step))
    for i in range(n):
        inst("baluster", T(A_.lerp(B_, (i + .5) / n)) @ Matrix.Diagonal((1, 1, h / .88, 1)), baluster)
    up = Vector((0, 0, h + .03))
    tube([A_ + up, B_ + up], .040, MATS["rail"]), tube([A_ + up + Vector((0, 0, .035)), B_ + up + Vector((0, 0, .035))], .026, MATS["rail"]), tube([A_ + Vector((0, 0, h)), B_ + Vector((0, 0, h))], .014, MATS["brass"]), tube([A_ + Vector((0, 0, .02)), B_ + Vector((0, 0, .02))], .020, MATS["brass"])


def newel(x, z, y=0.0, h=1.12, globe=False, lit=True, e=70):
    M = at(x, z, y)
    box(M, (-.15, -.15, 0), (.15, .15, .14), MATS["marbledark"], .012), box(M, (-.12, -.12, .14), (.12, .12, h - .08), MATS["marblewhite"], .008), box(M, (-.155, -.155, h - .08), (.155, .155, h), MATS["marbledark"], .016)
    for a in range(4):
        box(M @ RZ(90 * a), (-.07, -.128, .26), (.07, -.11, h - .2), MATS["marbledark"], .004)
    if globe:
        P = M @ T((0, 0, h))
        lathe(P, [(.09, 0), (.095, .02), (.05, .05), (.022, .10), (.030, .16), (.018, .22), (.016, .62), (.034, .66), (.018, .70), (.018, .86), (.07, .90), (.08, .93), (0, .93)], MATS["brass"], 24)
        lathe(P @ T((0, 0, .92)), [(.05, 0), (.13, .06), (.155, .15), (.13, .25), (.05, .31), (0, .315)], MATS["opalbig" if lit else "opaloff"], 28)
        if lit:
            o = lamp("POINT", P @ Vector((0, 0, 1.08)), e, WARM, .15)
    else:
        lathe(M @ T((0, 0, h)), [(.05, 0), (.04, .02), (.085, .07), (.09, .11), (.06, .165), (0, .18)], MATS["brass"], 24)


def flight(M, w, n, rise, run, runner=.0):
    """Marble steps climbing towards M's +y, with a carpet held by brass rods."""
    for i in range(n):
        y, z = i * run, i * rise
        box(M, (-w / 2, y, 0), (w / 2, y + run + .01, z + rise - .03), MATS["marblestep"]), box(M, (-w / 2, y - .03, z + rise - .035), (w / 2, y + run + .01, z + rise), MATS["marblestep"], .012)
        if runner:
            box(M, (-runner / 2, y - .036, z), (runner / 2, y - .028, z + rise), MATS["carpet"]), box(M, (-runner / 2, y - .038, z + rise - .002), (runner / 2, y + run + .01, z + rise + .007), MATS["carpet"], .004)
            for s in (-1, 1):
                box(M, (s * runner / 2 - .03 * (s > 0) - .03 * (s < 0) * 0, y - .039, z + rise), (s * runner / 2 + .03 * (s < 0), y + run + .01, z + rise + .009), MATS["oldbrass"])
            tube([M @ Vector((-runner / 2 - .05, y - .045, z + .012)), M @ Vector((runner / 2 + .05, y - .045, z + .012))], .008, MATS["brass"])


def pier(F, w=.72, h=3.62):
    """Ground-floor pier in F's frame: tiled below, pilaster and bronze capital above."""
    box(F, (-w / 2, -.05, 0), (w / 2, .02, .26), MATS["marbledark"], .01), box(F, (-w / 2 + .01, -.03, .26), (w / 2 - .01, .02, 1.50), MATS["tilegreen"]), box(F, (-w / 2, -.055, 1.50), (w / 2, .02, 1.56), MATS["bronze"], .01), box(F, (-w / 2 + .02, -.04, 1.56), (w / 2 - .02, .0, 1.60), MATS["marbledark"], .008)
    P = F @ T((0, -.0, 0))
    box(P, (-.19, -.085, 1.60), (.19, 0, h - .32), MATS["marblewhite"], .008), box(P, (-.13, -.095, 1.72), (.13, -.08, h - .44), MATS["marbledark"], .004)
    box(P, (-.22, -.12, 1.60), (.22, 0, 1.68), MATS["marblewhite"], .012)
    for z, q, m in ((h - .32, .21, "bronzebright"), (h - .10, .27, "marblewhite")):
        box(P, (-q, -.10 - (q - .19), z), (q, 0, z + (.22 if m != "marblewhite" else .10)), MATS[m], .015)
    for s in (-1, 0, 1):
        lathe(P @ T((s * .13, -.12, h - .20)) @ RX(90), [(.055, 0), (.05, .02), (.02, .03), (0, .034)], MATS["bronzebright"], 16)


def arcade(F, axes, kinds, sgn):
    """One long side of the hall in a wall frame whose x runs along the wall; axes are bay centres in that frame."""
    for c, k in zip(axes, kinds):
        B = F @ T((c, 0, 0))
        arch_wall(B, 2.45, 3.62, 1.74, 2.05, .42, "hallplaster")
        arc_band(B, .87, 1.02, 2.05, -.05, .01, "marblewhite"), arc_band(B, .86, .90, 2.05, -.065, .3, "marbledark"), prism(B, [(-.09, 2.86), (.09, 2.86), (.14, 3.22), (-.14, 3.22)], -.12, .01, "marblewhite", .012)
        for s in (-1, 1):
            box(B, (s * .945 - .085, -.05, 1.98), (s * .945 + .085, .3, 2.07), MATS["marbledark"], .008)
        if k == "wall":
            box(B, (-.9, .40, 0), (.9, .48, 1.5), MATS["tilegreen"]), box(B, (-.9, .39, 1.5), (.9, .48, 3.0), MATS["hallplaster"]), box(B, (-.9, .375, 1.48), (.9, .42, 1.54), MATS["bronze"], .006), box(B, (-.9, .36, 0), (.9, .42, .2), MATS["marbledark"], .008)
    for c in [axes[0] - 1.225] + [(a + b) / 2 for a, b in zip(axes, axes[1:])] + [axes[-1] + 1.225]:
        pier(F @ T((c, 0, 0)))
    a, b = min(axes) - 1.6, max(axes) + 1.6
    moulding(F, a, b, 3.62, ((.10, .13), (.05, .17), (.20, .12), (.05, .18), (.07, .26), (.05, .30), (.06, .22)), "hallstone")
    n = int((b - a) / .16)
    for i in range(n):
        x = a + (i + .5) * (b - a) / n
        inst("dentil", F @ T((x, -.20, 3.955)), lambda M: box(M, (-.045, -.05, 0), (.045, .05, .07), MATS["hallstone"], .004))


def upper_arcade(F, axes):
    for c in axes:
        B = F @ T((c, .02, G2))
        A_ = arch_wall(B @ T((0, 0, 2.55)), 2.45, CEIL - G2 - 2.55, 2.12, .02, .26, "hallplaster", rise=.95)
        arc = [(1.06 * math.cos(math.pi * i / 24), .02 + .95 * math.sin(math.pi * i / 24)) for i in range(25)]
        tube([B @ Vector((x, -.03, 2.55 + z)) for x, z in arc], .045, MATS["marblewhite"]), prism(B @ T((0, 0, 2.55)), [(-.08, .93), (.08, .93), (.12, 1.28), (-.12, 1.28)], -.09, .01, "bronzebright", .01)
    for c in [axes[0] - 1.225] + [(a + b) / 2 for a, b in zip(axes, axes[1:])] + [axes[-1] + 1.225]:
        column(F @ T((c, .15, G2)), 2.58, .115, cap="bronzebright")
    for c in axes:
        P, Q = F @ Vector((c - 1.06, .10, G2)), F @ Vector((c + 1.06, .10, G2))
        balustrade((P.x, P.z, -P.y), (Q.x, Q.z, -Q.y))
    a, b = min(axes) - 1.6, max(axes) + 1.6
    moulding(F @ T((0, .02, 0)), a, b, CEIL - .48, ((.05, .05), (.10, .03), (.05, .10), (.10, .16), (.06, .24), (.08, .30), (.04, .34)), "hallstone")


def framed_door(F, w, h, mat="mahogany", sign=None, arch=False):
    """Office door in a marble surround."""
    for s in (-1, 1):
        box(F, (s * (w / 2 + .09) - .09, -.07, 0), (s * (w / 2 + .09) + .09, .1, h + .02), MATS["marblewhite"], .012), box(F, (s * (w / 2 + .09) - .11, -.09, 0), (s * (w / 2 + .09) + .11, .1, .25), MATS["marbledark"], .01)
    moulding(F, -w / 2 - .2, w / 2 + .2, h, ((.18, .08), (.04, .11), (.05, .17), (.03, .20)), "marblewhite")
    I.panel_leaf(F, w, h, mat), I.knob(F @ T((0, .02, 0)), w * .4, 1.02), box(F, (-w / 2, .0, .02), (w / 2, .022, .22), MATS["oldbrass"], .003)
    if sign:
        box(F, (-.34, -.0, 1.60), (.34, .02, 1.78), MATS["brass"], .004), text(F @ T((0, -.004, 1.69)), sign, .085, MATS["ink"], depth=.001)


def bust(M, name="marble_bust_01"):
    box(M, (-.22, -.22, 0), (.22, .22, .10), MATS["marbledark"], .01), box(M, (-.17, -.17, .10), (.17, .17, 1.0), MATS["marbledark"], .012), box(M, (-.22, -.22, 1.0), (.22, .22, 1.07), MATS["marbledark"], .012), put(name, M @ T((0, 0, 1.07)), s=1.15)


def scale(M):
    """The merchants' balance of 1898: a cast bronze column with gimballed beam, lead on the left pan, three empty moulds on the right."""
    lathe(M, [(1.12, 0), (1.12, .10), (1.06, .14), (0, .14)], MATS["marbledark"], 8), lathe(M @ RZ(22.5), [(.86, .14), (.86, .20), (.78, .24), (.76, .62), (.84, .68), (.84, .74), (0, .74)], MATS["marblewhite"], 8)
    for a in range(8):
        F = M @ RZ(45 * a) @ T((0, -.735, 0))
        box(F, (-.24, -.02, .30), (.24, 0, .58), MATS["bronze"], .01)
        if a % 2 == 0:
            text(F @ T((0, -.024, .44)), ("FAIR", "WEIGHT", "FAIR", "WEIGHT")[a // 2], .125, MATS["bronzebright"], depth=.008)
        lathe(F @ T((-.31, -.0, .16)), [(.05, 0), (.045, .02), (.03, .06), (.03, .42), (.05, .46), (.055, .5)], MATS["bronzebright"], 12)
    lathe(M, [(.46, .74), (.48, .80), (.40, .86), (.30, .90), (.33, .97), (.20, 1.06), (.135, 1.20), (.15, 1.45), (.19, 1.52), (.15, 1.58), (.115, 1.66), (.095, 2.30), (.13, 2.40), (.20, 2.47), (.20, 2.53), (.12, 2.58), (.10, 2.80), (.15, 2.86), (.05, 2.98), (.03, 3.14), (.06, 3.19), (.055, 3.24), (0, 3.28)], MATS["bronzebright"], 36)
    for a in range(12):                                                    # fluting and claw feet
        tube([M @ RZ(30 * a) @ Vector((.108, 0, 1.68)), M @ RZ(30 * a) @ Vector((.094, 0, 2.28))], .013, MATS["bronzebright"])
    for a in range(4):
        P = M @ RZ(45 + 90 * a)
        kit.mesh  # noqa: B018
        tube([P @ Vector(q) for q in ((.18, 0, 1.14), (.34, 0, 1.12), (.44, 0, .98), (.46, 0, .84), (.56, 0, .78))], .040, MATS["bronzebright"]), lathe(P @ T((.56, 0, .74)), [(.07, 0), (.075, .05), (.04, .09), (0, .1)], MATS["bronzebright"], 16)
    tilt = 7.0                                                             # lead has pulled the left arm down
    B = M @ T((0, 0, 2.66)) @ RY(-tilt)
    for y in (-.05, .05):
        prism(B, [(-1.12, -.035), (-.6, -.05), (0, -.11), (.6, -.05), (1.12, -.035), (1.12, .035), (.6, .085), (.12, .19), (-.12, .19), (-.6, .085), (-1.12, .035)], y - .016, y + .016, "bronzebright", .008)
    for i in range(1, 8):
        for s in (-1, 1):
            lathe(B @ T((s * i * .135, -.072, .01)) @ RX(90), [(.028, 0), (.024, .008), (0, .012)], MATS["bronzebright"], 12)
    cylinder(B @ T((0, .12, .03)) @ RX(90), .075, .24, MATS["brass"], n=28), tube([B @ Vector((0, -.09, .16)), B @ Vector((0, -.09, -.62))], .010, MATS["brass"])
    D = M @ T((0, -.135, 2.05))
    arc_band(D, .15, .20, 0, -.012, .012, "brass", 20, 200, 340)
    for s, zpan in ((-1, 1.02), (1, 1.34)):
        E = B @ Vector((s * 1.09, 0, 0))
        C = Vector((E.x, E.y, 0)) - M.translation
        lathe(T(E) @ RX(90), [(.05, -.09), (.055, -.05), (.03, -.04), (.03, .04), (.055, .05), (.05, .09)], MATS["brass"], 20)
        P = M @ T((C.x, C.y, zpan))
        lathe(P, [(0, 0), (.20, .005), (.40, .035), (.47, .075), (.485, .09), (.475, .095), (.46, .085), (.39, .05), (.20, .025), (0, .022)], MATS["bronzebright"], 48)
        top = Vector((E.x, E.y, E.z - .10))
        lathe(T(top), [(0, .06), (.035, .05), (.04, 0), (.02, -.03), (0, -.03)], MATS["brass"], 16)
        for a in (45, 135, 225, 315):
            q = P @ Vector((.47 * math.cos(math.radians(a)), .47 * math.sin(math.radians(a)), .09))
            d = top - q
            n = int(d.length / .05)
            for i in range(n):
                inst("thinlink", T(q + d * ((i + .5) / n)) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4() @ RZ(90 * (i % 2)), lambda Q: link(Q, .024, "brass"))
        if s < 0:
            box(P @ T((0, 0, .03)) @ RZ(12), (-.24, -.20, 0), (.24, .20, .36), MATS["lead"], .025), text(P @ T((0, 0, .03)) @ RZ(12) @ T((0, -.203, .19)), "500 LB", .10, MATS["lead"], depth=.008)
            tube([P @ Vector((-.08, 0, .39)), P @ Vector((-.08, 0, .47)), P @ Vector((.08, 0, .47)), P @ Vector((.08, 0, .39))], .016, MATS["iron"])
        else:                                                              # mould block: three sunk shapes
            moulds(P @ T((0, 0, .055)))
    return M


def moulds(P):
    """Bronze insert with a fish, a lamp and an anchor cut into it (dark sunk shapes with a bright rim)."""
    lathe(P, [(0, 0), (.37, 0), (.38, .03), (.37, .055), (0, .055)], MATS["bronze"], 40)
    fish = [(-.10, 0), (-.05, .042), (.02, .046), (.07, .016), (.115, .05), (.105, 0), (.115, -.05), (.07, -.016), (.02, -.046), (-.05, -.042)]
    lampo = [(-.045, -.08), (.045, -.08), (.05, -.055), (.032, -.045), (.05, .015), (.03, .05), (.03, .065), (.012, .07), (.012, .09), (-.012, .09), (-.012, .07), (-.03, .065), (-.03, .05), (-.05, .015), (-.032, -.045), (-.05, -.055)]
    anchor = [(-.012, .055), (-.05, .055), (-.05, .035), (-.012, .035), (-.012, -.055), (-.06, -.03), (-.085, .0), (-.09, -.045), (-.05, -.08), (0, -.095), (.05, -.08), (.09, -.045), (.085, 0), (.06, -.03), (.012, -.055), (.012, .035), (.05, .035), (.05, .055), (.012, .055), (.022, .08), (0, .10), (-.022, .08)]
    for sh, x, y, a, k in ((fish, 0, .185, 0, 1.25), (lampo, -.17, -.10, 0, 1.25), (anchor, .17, -.10, 0, 1.2)):
        Q = P @ T((x, y, .056)) @ RZ(a)
        lathe(Q @ T((0, 0, -.004)), [(0, 0), (.15, 0), (.152, .008), (.142, .010), (.138, .005), (0, .005)], MATS["bronzebright"], 32)
        n = len(sh)
        mesh("mould", [(u * k, v * k, .0025) for u, v in sh], [tuple(range(n))], Q, MATS["black"])
        tube([Q @ Vector((u * k, v * k, .004)) for u, v in sh + sh[:1]], .0045, MATS["brass"])


def bronze_doors(F, w=2.3, h=2.95):
    """The way out: two cast leaves with pierced grilles, moonlight behind, three bars across, racked by one rod."""
    for s in (-1, 1):
        box(F, (s * (w / 2 + .20) - .20, -.10, 0), (s * (w / 2 + .20) + .20, .2, h), MATS["marblewhite"], .015), box(F, (s * (w / 2 + .20) - .23, -.14, 0), (s * (w / 2 + .20) + .23, .2, .34), MATS["marbledark"], .015)
        lathe(F @ T((s * (w / 2 + .20), -.12, 0)), [(.13, .34), (.14, .40), (.11, .44), (.105, h - .40), (.12, h - .36), (.12, h - .32), (.17, h - .06), (.18, h - .02), (0, h - .02)], MATS["marbledark"], 28)
    moulding(F, -w / 2 - .46, w / 2 + .46, h, ((.09, .16), (.26, .12), (.05, .20), (.07, .28), (.05, .32)), "marblewhite")
    text(F @ T((0, -.125, h + .22)), "WEIGH  ·  DECLARE  ·  DEPART".replace("·", "-"), .135, MATS["bronzebright"], depth=.012)
    box(F, (-w / 2, .16, 0), (w / 2, .18, h), MATS["moonglass"])
    for s in (-1, 1):
        D = F @ T((s * w / 4, 0, 0))
        q = w / 4 - .008
        for (x0, z0, x1, z1) in ((-q, 0, q, .26), (-q, 2.72, q, h), (-q, 0, -q + .10, h), (q - .10, 0, q, h), (-q, .92, q, 1.02), (-q, 1.72, q, 1.82)):
            box(D, (x0, .02, z0), (x1, .11, z1), MATS["bronze"], .008)
        for z0, z1 in ((.26, .92), (1.02, 1.72)):
            box(D, (-q + .08, .05, z0), (q - .08, .10, z1), MATS["bronzedark"]), box(D, (-q + .16, .036, z0 + .07), (q - .16, .06, z1 - .07), MATS["bronze"], .02)
            c = (z0 + z1) / 2
            if z0 < .5:                                                    # ship under sail
                prism(D @ T((0, .036, c - .10)), [(-.17, 0), (.17, 0), (.13, -.07), (-.12, -.07)], -.022, .01, "bronzebright", .006)
                for x, u, v in ((-.08, .07, .20), (.05, .08, .24)):
                    prism(D @ T((x, .036, c - .08)), [(-u * .3, 0), (u, 0), (u * .9, v * .5), (-u * .3, v)], -.02, .01, "bronzebright", .006)
            else:
                lathe(D @ T((0, .036, c)) @ RX(90), [(.17, 0), (.165, .022), (.13, .028), (.12, .010), (.05, .012), (.04, .03), (0, .036)], MATS["bronzebright"], 28)
                for a in range(8):
                    prism(D @ T((0, .036, c)) @ RY(45 * a), [(-.022, .03), (.022, .03), (0, .125)], -.026, 0, "bronzebright", .003)
        for i in range(7):                                                 # pierced grille
            tube([D @ Vector((-q + .10 + (i + .5) * (2 * q - .2) / 7, .06, 1.82)), D @ Vector((-q + .10 + (i + .5) * (2 * q - .2) / 7, .06, 2.72))], .012, MATS["bronze"])
        for i in range(5):
            tube([D @ Vector((-q + .10, .055, 1.91 + i * .18)), D @ Vector((q - .10, .055, 1.91 + i * .18))], .010, MATS["bronze"])
        for x in (-q + .05, q - .05):
            for i in range(11):
                inst("rivet", D @ T((x, .02, .13 + i * .262)) @ RX(90), lambda M: lathe(M, [(.022, 0), (.018, .012), (0, .018)], MATS["bronzebright"], 10))
        lathe(D @ T((-s * (q - .05), .02, 1.36)) @ RX(90), [(.05, 0), (.05, .02), (.02, .03), (.02, .06), (.045, .08), (.045, .11), (0, .13)], MATS["brass"], 24)
    box(F, (-.012, .015, 0), (.012, .02, h), MATS["moonglass"])
    for z in (.60, 1.37, 2.27):                                            # the three bars
        box(F, (-w / 2 - .30, -.115, z - .055), (w / 2 + .10, -.055, z + .055), MATS["iron"], .010)
        for x in (-w / 2 + .10, -.30, .30, w / 2 - .10):
            box(F, (x - .05, -.15, z - .10), (x + .05, .03, z - .055), MATS["bronzebright"], .006), box(F, (x - .05, -.15, z - .10), (x + .05, -.12, z + .09), MATS["bronzebright"], .006)
        lathe(F @ T((-w / 2 - .26, -.115, z)) @ RX(90), [(.055, 0), (.05, .03), (0, .035)], MATS["brass"], 18)
    box(F, (-w / 2 - .285, -.165, .45), (-w / 2 - .235, -.125, h - .30), MATS["iron"], .008)
    P = Vector((-w / 2 - .26, -.24, h - .45))
    pulley(F @ T(P) @ RZ(90), .14)
    return F @ (P + Vector((0, -.02, .15)))


def dome(cx, cz, r, y0, hole):
    """Glass dome on an iron frame; panes whose centre lies near `hole` (angle deg, ring) are gone and their ribs torn."""
    n, rings, H = 20, 5, 2.7
    pt = lambda a, k: at(cx + r * math.cos(k / rings * math.pi / 2 * .96) * math.cos(a), cz - r * math.cos(k / rings * math.pi / 2 * .96) * math.sin(a), y0 + .45 + H * math.sin(k / rings * math.pi / 2 * .96)).translation
    gone = lambda i, k: (i % n, k) in hole
    v, f = [], []
    for i in range(n):
        for k in range(rings):
            a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
            if gone(i, k):
                if rnd.random() < .8:                                       # teeth left in the frame
                    a, b, c = pt(a0, k), pt(a0, k + 1), pt(a1, k)
                    q = len(v)
                    v += [tuple(a), tuple(a.lerp(b, rnd.uniform(.4, .9))), tuple(a.lerp(c, rnd.uniform(.12, .35)))]
                    f.append((q, q + 1, q + 2))
                continue
            q = len(v)
            v += [tuple(pt(a0, k)), tuple(pt(a1, k)), tuple(pt(a1, k + 1)), tuple(pt(a0, k + 1))]
            f.append((q, q + 1, q + 2, q + 3))
    mesh("dome", v, f, Matrix(), MATS["domeglass"])
    for i in range(n):
        a, run = 2 * math.pi * i / n, []
        for k in range(rings + 1):
            if k < rings and gone(i, k) and gone(i - 1, k):
                if len(run) > 1:
                    p = run[-1]
                    tube(run, .034, MATS["iron"])
                    tube([p, p + Vector((rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), -.35)), p + Vector((rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), -.85))], .030, MATS["iron"])
                run = []
                continue
            run.append(pt(a, k))
        if len(run) > 1:
            tube(run, .034, MATS["iron"])
    for k in range(rings + 1):
        for i in range(n):
            if not (gone(i, k) and gone(i, k - 1)):
                tube([pt(2 * math.pi * i / n, k), pt(2 * math.pi * (i + 1) / n, k)], .055 if k == 0 else .022, MATS["iron"])
    lathe(at(cx, cz, y0 + .45 + H), [(0, .1), (.34, .06), (.36, -.06), (.2, -.12), (.05, -.3), (0, -.32)], MATS["bronze"], 24)


def dome_ceiling(cx, cz, r, x0, z0, x1, z1, y):
    """Coffered ceiling with a round opening: ring slab, sunk panels between crossing beams, bronze roses."""
    n = 96
    v, f = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        c, s = math.cos(a), math.sin(a)
        k = min(((x1 if c > 0 else x0) - cx) / c if abs(c) > 1e-6 else 1e9, ((z1 if s > 0 else z0) - cz) / s if abs(s) > 1e-6 else 1e9)
        v += [tuple(at(cx + r * c, cz + r * s, y + .30).translation), tuple(at(cx + k * c, cz + k * s, y + .30).translation)]
    f = [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * n), (2 * i + 2) % (2 * n)) for i in range(n)]
    mesh("ceilring", v, f, Matrix(), MATS["cofferdeep"])
    lathe(at(cx, cz, y), [(r, .5), (r, .02), (r + .06, -.06), (r + .18, -.10), (r + .30, -.05), (r + .34, .05), (r + .34, .32)], MATS["hallstone"], 72)
    lathe(at(cx, cz, y), [(r + .02, .02), (r - .05, .05), (r - .05, .10), (r, .13)], MATS["bronzebright"], 72)
    R, p = r + .30, 1.2
    nx, nz = round((x1 - x0) / p), round((z1 - z0) / p)
    px, pz = (x1 - x0) / nx, (z1 - z0) / nz
    def beam(ax, c, a, b):
        if b - a < .05:
            return
        M = at(c, 0) if ax == "z" else at(0, c)
        for w, z in ((.17, .05), (.11, 0)):
            box(M, (-w, -b, y + z), (w, -a, y + .31), MATS["coffer"], .012) if ax == "z" else box(M, (a, -w, y + z), (b, w, y + .31), MATS["coffer"], .012)
    for i in range(nx + 1):
        c = x0 + i * px
        d = R * R - (c - cx) ** 2
        h = math.sqrt(d) if d > 0 else 0
        beam("z", c, z0, cz - h) if h else beam("z", c, z0, z1)
        if h:
            beam("z", c, cz + h, z1)
    for j in range(nz + 1):
        c = z0 + j * pz
        d = R * R - (c - cz) ** 2
        h = math.sqrt(d) if d > 0 else 0
        beam("x", c, x0, cx - h) if h else beam("x", c, x0, x1)
        if h:
            beam("x", c, cx + h, x1)
    for i in range(nx):
        for j in range(nz):
            x, z = x0 + (i + .5) * px, z0 + (j + .5) * pz
            if math.hypot(x - cx, z - cz) > R + .35:
                inst("rose", at(x, z, y + .29), lambda M: [lathe(M, [(.17, 0), (.16, -.03), (.09, -.035), (.07, -.07), (0, -.09)], MATS["bronzebright"], 16)] + [lathe(M @ RZ(45 * q) @ T((.12, 0, -.02)), [(.045, 0), (.04, -.025), (0, -.035)], MATS["bronzebright"], 10) for q in range(8)])


def tall_window(F, w, h, z=0.0, lit="dimglass", bars=(4, 6)):
    """Round-headed iron window in a stone surround; F at the sill line's centre."""
    r = w / 2
    pts = [(-r, z)] + [(-r * math.cos(math.pi * i / 18), z + h - r + r * math.sin(math.pi * i / 18)) for i in range(19)] + [(r, z)]
    mesh("glass", [(x, -.004, q) for x, q in pts], [tuple(range(len(pts)))], F, MATS[lit])
    arc_band(F, r - .02, r + .14, z + h - r, -.10, .01, "marblewhite")
    for s in (-1, 1):
        box(F, (s * (r + .06) - .08, -.10, z), (s * (r + .06) + .08, .01, z + h - r), MATS["marblewhite"], .01)
    box(F, (-r - .22, -.18, z - .10), (r + .22, .01, z), MATS["marblewhite"], .015), prism(F, [(-.08, z + h - .02), (.08, z + h - .02), (.13, z + h + .26), (-.13, z + h + .26)], -.15, 0, "marblewhite", .01)
    for i in range(1, bars[0]):
        x = -r + i * w / bars[0]
        tube([F @ Vector((x, -.02, z)), F @ Vector((x, -.02, z + h - r + math.sqrt(max(0, r * r - x * x))))], .016, MATS["iron"])
    for j in range(1, bars[1]):
        q = z + j * (h - r) / (bars[1] - 1)
        tube([F @ Vector((-r, -.02, q)), F @ Vector((r, -.02, q))], .014, MATS["iron"])


def filing(M, n=4, open_=None, mat="steelgrey"):
    box(M, (-.23, -.30, 0), (.23, .30, .34 * n + .06), MATS[mat], .008)
    for i in range(n):
        d = .28 if i == open_ else 0
        box(M, (-.21, -.315 - d, .05 + i * .34), (.21, -.28, .36 + i * .34), MATS[mat], .006), box(M, (-.05, -.33 - d, .22 + i * .34), (.05, -.312 - d, .245 + i * .34), MATS["steel"], .003), box(M, (-.04, -.32 - d, .28 + i * .34), (.04, -.312 - d, .32 + i * .34), MATS["paper"])
        if d:
            box(M, (-.20, -.30 - d, .06 + i * .34), (.20, -.28, .10 + i * .34), MATS[mat])
            for k in range(6):
                box(M @ T((0, -.33 - d + .06 + k * .045, .08 + i * .34)) @ RX(rnd.uniform(-9, 9)), (-.18, -.002, 0), (.18, .002, .25), MATS["paper"])


def ship_case(M):
    """Model steamer in a glass case on a mahogany plinth, the pride of the customs house."""
    box(M, (-.40, -.30, 0), (.40, .30, .10), MATS["mahogany"], .012), box(M, (-.36, -.26, .10), (.36, .26, .84), MATS["mahogany"], .012), box(M, (-.42, -.32, .84), (.42, .32, .92), MATS["mahogany"], .015), box(M, (-.18, -.268, .40), (.18, -.258, .54), MATS["brass"], .004)
    text(M @ T((0, -.272, .47)), "S.S. HALCYON", .045, MATS["ink"], depth=.001)
    for x in (-.39, .39):
        for y in (-.29, .29):
            box(M, (x - .012, y - .012, .92), (x + .012, y + .012, 1.55), MATS["brass"], .002)
    box(M, (-.402, -.302, 1.54), (.402, .302, 1.57), MATS["brass"], .004)
    S = M @ T((0, 0, 1.02)) @ RZ(6)
    kit.loft(S @ RZ(90), [(-.36, [(0, .07), (.004, .10), (.006, .13), (0, .13)]), (-.22, [(0, 0), (.04, .02), (.055, .11), (0, .11)]), (.2, [(0, 0), (.045, .02), (.06, .10), (0, .10)]), (.34, [(0, .05), (.03, .07), (.04, .12), (0, .12)])], MATS["enamelred"], 1)
    box(S, (-.15, -.035, .10), (.17, .035, .16), MATS["porcelain"], .004), box(S, (-.10, -.028, .16), (.02, .028, .20), MATS["porcelain"], .004)
    for x in (-.02, .07):
        cylinder(S @ T((x, 0, .16)), .017, .13, MATS["black"], n=12)
    for x in (-.24, .24):
        tube([S @ Vector((x, 0, .1)), S @ Vector((x, 0, .42))], .004, MATS["brass"])
    tube([S @ Vector(q) for q in ((-.35, 0, .13), (-.24, 0, .42), (.24, 0, .42), (.33, 0, .13))], .0015, MATS["black"])


def stanchion(x, z, y=0.0):
    lathe(at(x, z, y), [(0, 0), (.16, 0), (.16, .015), (.05, .035), (.018, .06), (.018, .90), (.03, .93), (.03, .97), (0, 1.0)], MATS["brass"], 20)


def mattress(x, z, a, y=0.0, blanket=None):
    box(at(x, z, y, a), (-.38, -.92, .01), (.38, .92, .15), MATS["mattress"], .055)
    if blanket:
        A.garment(x, z + .1, blanket, a, y + .16, 1.7)


def room_police():
    import rooms_bw_tv as TV
    hall_materials(), TV.prints()
    I.printed("clocklit", "clockface.jpg", .3, 1.0, emit=.10, dirt=.15)
    m, n = new_mat("domeglass")                                            # frosted by dirt, moon behind it
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    e = n.ramp(n.noise(pos, 1.2, 6), .30, .75)
    n.surface(n.new("ShaderNodeEmission", {"Color": (.16, .27, .50, 1), "Strength": n.math("ADD", .05, n.math("MULTIPLY", e, .42))}))
    X, X2, Z0, Z1 = 6.0, 8.62, -7.0, 7.0
    box(at(0, 0), (-X, -Z1, -.1), (X, 7.0, 0), MATS["chequer"])
    for s in (-1, 1):                                                      # gallery floors
        box(at(s * (X + X2) / 2, 0), (-(X2 - X) / 2, -Z1, G2 - .12), ((X2 - X) / 2, -Z0, G2), MATS["marblestep"]), box(at(s * 7.32, .2, G2), (-.55, -6.3, 0), (.55, 6.6, .008), MATS["carpet"], .003)
        for q in (-.55, .52):
            box(at(s * 7.32 + q, .2, G2), (0, -6.3, 0), (.03, 6.6, .010), MATS["oldbrass"])
        box(at(s * (X + X2) / 2, 0), (-(X2 - X) / 2, -Z1, 8.25), ((X2 - X) / 2, -Z0, 8.35), MATS["hallplaster"])
        for z in [(a + b) / 2 for a, b in zip(BAYS, BAYS[1:])] + [-5.6]:
            box(at(s * 7.3, z, 8.05), (-1.3, -.10, 0), (1.3, .10, .22), MATS["coffer"], .02)
    # floor inlay round the scale
    C = at(0, 2.2, 0)
    for r0, r1, y, mm in ((2.02, 2.06, .004, "brass"), (1.62, 2.02, .003, "marbledark"), (1.58, 1.62, .004, "brass")):
        v = [(r * math.cos(math.pi * i / 48), r * math.sin(math.pi * i / 48), y) for i in range(96) for r in (r0, r1)]
        mesh("inlay", v, [(2 * i, 2 * i + 1, (2 * i + 3) % 192, (2 * i + 2) % 192) for i in range(96)], C, MATS[mm])
    for i in range(16):
        q = .30 if i % 4 == 0 else .20
        mesh("inlay", [(-.055, 1.65, .0045), (.055, 1.65, .0045), (0, 1.65 + q + .05, .0045)], [(0, 1, 2)], C @ RZ(22.5 * i), MATS["brass"])
    for x0, z0, x1, z1 in ((-5.75, 6.75, 5.75, 6.75), (-5.75, -5.2, -5.75, 6.75), (5.75, -5.2, 5.75, 6.75)):
        box(at((x0 + x1) / 2, (z0 + z1) / 2), (-abs(x1 - x0) / 2 - .17, -abs(z1 - z0) / 2 - .17, 0), (abs(x1 - x0) / 2 + .17, abs(z1 - z0) / 2 + .17, .003), MATS["marbledark"])
    W, E = at(-X, 0, 0, 90), at(X, 0, 0, -90)                                # W: local x = -z ... E: local x = z
    wx, ex = [-z for z in reversed(BAYS)], list(BAYS)
    arcade(W, wx, ("wall", "wall", "shutter", "wall", "wall"), 1), arcade(E, ex, ("wall", "wall", "door", "wall", "wall"), -1)
    upper_arcade(W, wx), upper_arcade(E, ex)
    for F, s in ((W, 1), (E, -1)):                                         # where the side flights reach the galleries
        a, b = (5.42, 7.0) if s > 0 else (-7.0, -5.42)
        box(F, (a, .02, 7.35), (b, .28, CEIL), MATS["hallplaster"]), box(F, (a, 0, 0), (b, .42, G2 - .15), MATS["hallplaster"])
        box(F, ((-7.0, 0, 0) if s > 0 else (6.55, 0, 0)), ((-6.55, .3, CEIL) if s > 0 else (7.0, .3, CEIL)), MATS["hallplaster"])
    N, SO = at(0, Z0), at(0, Z1, 0, 180)
    # north wall
    box(N, (-X2, 0, 0), (X2, .2, G2 + .2), MATS["hallplaster"]), box(N, (-X2, 0, G2), (-1.6, .2, CEIL + .3), MATS["hallplaster"]), box(N, (1.6, 0, G2), (X2, .2, CEIL + .3), MATS["hallplaster"]), box(N, (-1.7, 0, 5.0), (1.7, .2, CEIL + .3), MATS["hallplaster"])
    moulding(N, -X, X, CEIL - .48, ((.05, .05), (.10, .03), (.05, .10), (.10, .16), (.06, .24), (.08, .30), (.04, .34)), "hallstone")
    bolt = bronze_doors(N @ T((0, -.02, 2.1)))
    for s in (-1, 1):
        box(N, (s * 1.86 - .16, -.09, 2.1), (s * 1.86 + .16, 0, CEIL - .45), MATS["marblewhite"], .01), box(N, (s * 1.86 - .10, -.10, 2.6), (s * 1.86 + .10, -.08, CEIL - 1.0), MATS["marbledark"], .005), box(N, (s * 1.86 - .22, -.16, CEIL - .80), (s * 1.86 + .22, 0, CEIL - .48), MATS["bronzebright"], .02)
        tall_window(N @ T((s * 3.95, 0, 0)), 1.7, 3.0, 5.05)
    K_ = N @ T((0, -.04, 7.05))                                           # stopped clock
    lathe(K_ @ RX(90), [(1.04, -.02), (1.04, .06), (.98, .13), (.90, .15), (.86, .09), (.84, .05)], MATS["bronzebright"], 64), quad(K_ @ T((0, -.05, 0)), 1.72, 1.72, "clocklit")
    for ang, L_, w in ((128.5, .44, .036), (102, .68, .024)):
        prism(K_ @ T((0, -.065, 0)) @ RY(ang), [(-w * .5, -.14), (w * .5, -.14), (w, L_ * .6), (0, L_), (-w, L_ * .6)], -.008, .004, "black")
    cylinder(K_ @ T((0, -.08, 0)) @ RX(90), .05, .02, MATS["brass"], n=20)
    for a in range(12):
        lathe(K_ @ RY(30 * a) @ T((0, -.14, .95)) @ RX(90), [(.03, 0), (.025, .012), (0, .018)], MATS["brass"], 10)
    B = N @ T((0, -.03, 5.62))                                             # the little door of the automaton
    for s in (-1, 1):
        prism(B @ T((s * .62, 0, .1)), [(-s * .28, 0), (s * .34, 0), (s * .30, .12), (s * .12, .22), (-s * .05, .42), (-s * .28, .5)], -.08, .05, "marblewhite", .015)
    box(B, (-.30, -.10, -.06), (.30, .05, .40), MATS["mahogany"], .01), box(B, (-.40, -.26, -.10), (.40, .05, -.05), MATS["marblewhite"], .012), box(B, (-.22, -.115, 0), (-.005, -.09, .34), MATS["doorwood"], .008), box(B, (.005, -.115, 0), (.22, -.09, .34), MATS["doorwood"], .008)
    for x in (-.03, .03):
        lathe(B @ T((x, -.115, .17)) @ RX(90), [(.012, 0), (.014, .015), (0, .02)], MATS["brass"], 10)
    # south wall and the street doors
    arch_wall(SO, 4.0, 5.2, 2.5, 2.9, .25, "hallplaster"), box(SO, (-X2, 0, 0), (-2.0, .25, CEIL + .3), MATS["hallplaster"]), box(SO, (2.0, 0, 0), (X2, .25, CEIL + .3), MATS["hallplaster"]), box(SO, (-2.0, 0, 5.2), (2.0, .25, CEIL + .3), MATS["hallplaster"])
    arc_band(SO, 1.25, 1.48, 2.9, -.10, .02, "marblewhite"), prism(SO, [(-.12, 4.1), (.12, 4.1), (.19, 4.62), (-.19, 4.62)], -.18, 0, "marblewhite", .015)
    v = [(1.25 * math.cos(math.pi * i / 24), .14, 2.95 + 1.2 * math.sin(math.pi * i / 24)) for i in range(25)]
    mesh("glass", v, [tuple(range(25))], SO, MATS["moonglass"])
    for i in range(1, 8):
        a = math.pi * i / 8
        tube([SO @ Vector((.35 * math.cos(a), .10, 2.95 + .35 * math.sin(a))), SO @ Vector((1.25 * math.cos(a), .10, 2.95 + 1.25 * math.sin(a)))], .018, MATS["iron"])
    arc_band(SO, .31, .37, 2.95, .08, .12, "iron"), box(SO, (-1.27, -.03, 2.80), (1.27, .20, 2.98), MATS["bronze"], .012)
    for s in (-1, 1):
        D = SO @ T((s * .625, .04, 0))
        I.panel_leaf(D, 1.235, 2.8, "mahogany", ((.24, .74), (.94, 1.70), (1.84, 2.62))), box(D, (-.60, .0, .02), (.60, .022, .20), MATS["brass"], .003), tube([D @ Vector((-s * .50, y, z)) for y, z in ((.02, 1.0), (-.06, 1.02), (-.06, 1.42), (.02, 1.44))], .016, MATS["brass"])
        box(SO, (s * 1.36 - .11, -.10, 0), (s * 1.36 + .11, .1, 2.92), MATS["marblewhite"], .012), box(SO, (s * 1.36 - .14, -.13, 0), (s * 1.36 + .14, .1, .34), MATS["marbledark"], .012), box(SO, (s * 1.36 - .15, -.14, 2.84), (s * 1.36 + .15, .1, 2.98), MATS["marbledark"], .01)
        tall_window(SO @ T((s * 3.9, 0, 0)), 1.6, 3.0, 5.05)
        for x0, x1 in ((1.62, 5.95),):
            a, b = sorted((s * x0, s * x1))
            box(SO, (a, -.03, .26), (b, .02, 1.5), MATS["tilegreen"]), box(SO, (a, -.05, 0), (b, .02, .26), MATS["marbledark"], .01), box(SO, (a, -.055, 1.5), (b, .02, 1.56), MATS["bronze"], .01)
    moulding(SO, -X, X, 4.55, ((.05, .06), (.08, .04), (.06, .12), (.05, .16)), "hallstone")
    moulding(SO, -X, X, CEIL - .48, ((.05, .05), (.10, .03), (.05, .10), (.10, .16), (.06, .24), (.08, .30), (.04, .34)), "hallstone")
    # ceiling and dome
    dc, dr = (.3, .7), 3.9
    dome_ceiling(*dc, dr, -X, Z0, X, Z1, CEIL)
    hole = {((i + 15) % 20, k) for i, k in ((1, 1), (2, 1), (1, 2), (2, 2), (3, 2), (2, 3), (1, 3), (3, 3), (0, 2), (2, 0), (3, 1))}
    dome(*dc, dr, CEIL, hole)
    # grand staircase
    flight(at(0, -1.6), 3.84, 12, .175, .25, 2.3), box(at(0, 0), (-2.0, 4.6, 0), (2.0, 7.0, 2.1), MATS["marblestep"]), box(at(0, -5.7, 2.1), (-1.15, -1.14, 0), (1.15, 1.1, .008), MATS["carpet"], .003)
    for s in (-1, 1):
        flight(at(s * 2.0, -6.21, 2.1, -90 * s), 1.56, 12, .175, .3333, .95)
        F = at(s * 2.0, 0, 0, 90)                                          # local x = z of blender = -z(game)
        prism(F, [(1.55, 0), (5.42, 0), (5.42, 2.16), (4.58, 2.16), (1.55, .06)], -.10, .10, "marblewhite"), prism(F @ T((0, s * .105, 0)), [(2.0, .24), (5.40, .24), (5.40, 1.88), (4.66, 1.88), (2.0, .20)], -.012, .012, "tilegreen")
        prism(F, [(1.55, .02), (4.60, 2.10), (5.45, 2.10), (5.45, 2.22), (4.56, 2.22), (1.55, .16)], -.14, .14, "marbledark", .01)
        Q = at(0, -5.45)                                                   # masonry under the side flight
        pts = [(s * 2.0, 0), (s * 6.0, 0), (s * 6.0, 4.26), (s * 2.0, 2.16)]
        prism(Q, pts, -.03, .12, "hallplaster"), prism(Q, [(s * 2.1, .26), (s * 5.95, .26), (s * 5.95, 1.5), (s * 2.1, 1.5)], -.06, 0, "tilegreen"), prism(Q, [(s * 2.05, 1.5), (s * 5.98, 1.5), (s * 5.98, 1.56), (s * 2.05, 1.56)], -.085, 0, "bronze", .008), prism(Q, [(s * 2.05, 0), (s * 5.98, 0), (s * 5.98, .26), (s * 2.05, .26)], -.09, 0, "marbledark", .01)
        prism(Q, [(s * 1.95, 2.10), (s * 6.0, 4.22), (s * 6.0, 4.38), (s * 1.95, 2.26)], -.12, .14, "marbledark", .01)
        prism(Q, [(s * 3.6, 1.75), (s * 5.7, 1.75), (s * 5.7, 3.65), (s * 3.6, 2.60)], -.055, 0, "marblewhite", .012), prism(Q, [(s * 3.72, 1.87), (s * 5.58, 1.87), (s * 5.58, 3.42), (s * 3.72, 2.52)], -.065, 0, "marbledark", .006)
        balustrade((s * 2.0, .16, -1.72), (s * 2.0, 2.22, -4.60), h=.86), balustrade((s * 2.0, 2.22, -4.72), (s * 2.0, 2.22, -5.38), h=.86)
        balustrade((s * 2.12, 2.32, -5.45), (s * 5.92, 4.32, -5.45), h=.86)
        newel(s * 2.0, -1.55, 0, 1.2, True, True, 95 if s > 0 else 70), newel(s * 2.0, -5.45, 2.1, 1.2)
        moulding(N, *sorted((s * 2.05, s * 5.98)), 4.75, ((.05, .05), (.06, .08), (.04, .11)), "hallstone")
    # the chain, from the lead to the bolts
    scale(at(0, 2.2))
    bigchain([(-1.08, 1.02, 2.2), (-1.08, .10, 2.2)]), pulley(at(-1.08, 2.36, .10, 90), .13), box(at(-1.08, 2.2), (-.16, -.24, 0), (.16, .24, .03), MATS["iron"], .008)
    box(at(-1.6, .35, 0, math.degrees(math.atan2(1.05, 3.55))), (-.05, -1.85, 0), (.05, 1.85, .006), MATS["iron"], .002)
    bigchain([(-1.12, .025, 2.1), (-2.10, .025, -1.18)]), pulley(at(-2.12, -1.22, .14, 0) @ RZ(75), .13), box(at(-2.14, -1.22), (-.14, -.14, 0), (.14, .14, .03), MATS["iron"], .008)
    bigchain([(-2.22, .14, -1.24), (-2.28, 5.35, -5.9)], sag=.04), pulley(at(-2.28, -5.95, 5.40) @ RZ(68), .15), box(at(-2.28, -6.5, 5.36), (-.03, -.03, 0), (.03, .5, .06), MATS["iron"], .006)
    b = bolt
    bigchain([(-2.24, 5.52, -6.0), (b.x, b.z + .14, -b.y)], sag=.05), bigchain([(b.x, b.z, -b.y - .02), (b.x, b.z - .55, -b.y - .04)])
    # east arcade: detention photos; west: shutter to the detectives
    Ds = E @ T((.5, .16, 0))
    framed_door(Ds, 1.46, 2.05), box(E, (-.4, .30, 2.0), (1.4, .36, 3.0), MATS["dimglass"])
    for s in (-1, 1):
        I.knob(Ds @ T((0, .02, 0)), s * .07, 1.02), box(Ds, (-.006 + s * .0, .005, 0), (.006, .021, 2.05), MATS["black"])
    text(E @ T((.5, -.075, 3.42)), "STUDIO 1", .16, MATS["bronzebright"], depth=.012)
    G = W @ T((-.5, .10, 0))
    for i in range(24):
        cylinder(G @ T((-.86, .02, .06 + i * .112)) @ RY(90), .058, 1.72, MATS["shutter"], n=10)
    for s in (-1, 1):
        box(G, (s * .86 - .05, -.09, 0), (s * .86 + .05, .08, 2.6), MATS["iron"], .008)
    box(G, (-.92, -.16, 2.32), (.92, .10, 2.74), MATS["shutter"], .03), box(G, (-.86, -.05, .0), (.86, .06, .09), MATS["iron"], .01), text(W @ T((-.5, -.075, 3.34)), "NEWSROOM", .16, MATS["bronzebright"], depth=.012)
    Kp = W @ T((-1.725, -.04, 1.28))
    box(Kp, (-.11, -.08, -.17), (.11, 0, .17), MATS["ironplate"], .012), box(Kp, (-.075, -.085, .06), (.075, -.078, .13), MATS["black"]), box(Kp, (-.02, -.095, .09), (.02, -.085, .11), MATS["redglow"])
    for i in range(12):
        box(Kp @ T((-.05 + (i % 3) * .05, -.082, .02 - (i // 3) * .042)), (-.018, -.008, -.015), (.018, 0, .015), MATS["steel"], .003)
    tube([Kp @ Vector((0, -.02, .17)), Kp @ Vector((0, -.02, 2.2))], .010, MATS["steel"]), lamp("POINT", Kp @ Vector((0, -.28, .1)), 7, (1, .08, .04), .04)
    Mb = E @ T((2.95, .34, 0))                                             # six missing people, two rows of three
    box(Mb, (-.80, -.02, .72), (.80, .02, 2.36), MATS["cork"]), [box(Mb, a_, b_, MATS["mahogany"], .008) for a_, b_ in (((-.84, -.05, .68), (.84, .03, .74)), ((-.84, -.05, 2.34), (.84, .03, 2.40)), ((-.84, -.05, .68), (-.78, .03, 2.4)), ((.78, -.05, .68), (.84, .03, 2.4)))]
    for i in range(6):
        A.picture(Mb @ T((-.51 + (i % 3) * .51, -.025, 1.93 - (i // 3) * .76)), f"lower_missing{i}", .46, (2, -3, 1.5, -2, 3, -1.5)[i], .006)
    L("SPOT", 4.55, 2.95, 2.95, 45, WARM, .05, (6.3, 1.45, 2.95), angle=70, blend=.6), I.sconce(E @ T((2.95, -.02, 2.42)) @ T((0, 0, .2)), False)
    for F, c in ((E, -4.4), (E, -1.95), (W, 1.95)):                          # furnished niches
        put("painted_wooden_bench", F @ T((c, .16, 0)), s=.82)
    I.radiator(W @ T((-5.4, .38, 0)), 1.2, .8), I.corkboard(W @ T((1.95, .36, 1.95)), 1.2, .8), quad(W @ T((-2.95, .37, 1.95)), 1.35, .95, "citymap"), I.corkboard(E @ T((-1.95, .36, 1.95)), 1.2, .8), A.picture(E @ T((-4.4, .37, 1.95)), "sg_routemap", 1.2, 0, 0)
    filing(E @ T((5.0, .08, 0)), 4, 2), filing(E @ T((5.5, .08, 0))), put("Television_01", E @ T((5.0, .10, 1.42)) @ RZ(12), s=.9), put("cardboard_box_01", E @ T((5.5, .1, 1.42)))
    for F, c, on in ((W, -4.175, 1), (W, .725, 1), (W, 3.175, 1), (E, -3.175, 1), (E, -.725, 0), (E, 1.725, 1), (E, 4.175, 1)):
        I.sconce(F @ T((c, -.08, 2.35)) @ Matrix.Scale(1.35, 4), bool(on), 12)
    # front desk
    D = at(-4.0, 4.3, 0, 180)
    I.reception(D, 2.3, .82, 1.05), I.reception(at(-5.35, 4.55, 0, 180), .5, .4, 1.05) if False else None
    I.bankers_lamp(at(-4.72, 4.42, 1.10, 170)), I.typewriter(at(-3.02, 4.38, 1.10, 10)), papers(-4.35, 4.25, 1.105, 4, .08), put("vintage_telephone_wall_clock", (-4.05, 4.45, 1.10, 200), s=.8), put("clipboard", (-3.6, 4.45, 1.10, 20)), put("vintage_radio_transceiver", (-3.55, 4.62, 1.10, 185), s=.8)
    tube([at(-4.05, 4.5, 1.14).translation, at(-4.35, 4.80, 1.08).translation, at(-4.6, 4.95, .55).translation, at(-4.72, 5.12, .62).translation], .007, MATS["black"])
    put("modern_arm_chair_01", (-4.15, 5.65, 0, 150)), A.corpse("sit_woman", -4.95, 5.35, 160, pool=1.1, seed=3), box(at(-4.80, 5.02, .64, 30) @ RX(60), (-.022, -.02, -.10), (.022, .02, .10), MATS["bakelite"], .012)
    for i, (x, n_, o) in enumerate(((-5.55, 4, None), (-3.5, 4, 1), (-3.02, 4, None), (-2.54, 3, None))):
        filing(at(x, 6.6, 0, 180), n_, o)
    for x, y in ((-3.5, 1.42), (-3.02, 1.42)):
        put("cardboard_box_01", (x, 6.6, y, rnd.uniform(-8, 8)))
    A.picture(SO @ T((4.62, -.035, 2.25)), "bwx_star", .62, 2, 0), TV.lobby(), I.corkboard(SO @ T((3.2, -.03, 2.35)), 1.3, .85)
    Sg = SO @ T((3.75, -.10, 3.45))                                        # precinct sign bolted to the old wall
    box(Sg, (-1.55, -.03, -.31), (1.55, .10, .31), MATS["iron"], .008), quad(Sg @ T((0, -.034, 0)), 3.0, .58, "lower_desk")
    for x in (2.05, 5.75):                                                 # panelled upper walls
        for q in (-1, 1):
            box(SO, (q * x - .16, -.08, 4.8), (q * x + .16, 0, CEIL - .45), MATS["marblewhite"], .01), box(SO, (q * x - .20, -.14, CEIL - .78), (q * x + .20, 0, CEIL - .48), MATS["bronzebright"], .02)
    K.tube_light(at(-3.9, 5.2, 3.1), 1.5, .0, (.9, 1, .86), 0), [tube([at(x, 5.2, 3.1).translation, at(x, 5.2, CEIL).translation], .005, MATS["iron"]) for x in (-4.5, -3.3)]
    # duty roster on an easel
    R = at(-1.62, 5.45, 0, 172)
    for x in (-.30, .30):
        tube([R @ Vector((x * 1.3, -.10, 0)), R @ Vector((x * .8, .10, 1.85))], .016, MATS["mahogany"])
    tube([R @ Vector((0, .50, 0)), R @ Vector((0, .10, 1.7))], .016, MATS["mahogany"]), box(R @ T((0, .02, 1.22)) @ RX(-6), (-.36, -.012, -.46), (.36, .012, .46), MATS["mahogany"], .008), quad(R @ T((0, .002, 1.22)) @ RX(-6), .62, .815, "lower_duty")
    # the family that was let in
    mattress(3.62, 5.15, 86, blanket="linen"), mattress(3.75, 6.05, 93, blanket="clothB"), mattress(5.15, 4.62, 4, blanket="clothC"), put("rubber_duck_toy", (3.02, 5.18, .16, 60), s=.45), put("throw_pillows_01", (4.35, 5.15, .16, 20), s=.8) if False else None
    A.luggage(5.35, 6.2, 30, 3), put("vintage_oil_lamp", (2.55, 5.55)), put("football", (4.6, 3.9), only="deflated"), put("plastic_thermos", (4.5, 5.6))
    # benches that held the street doors, moved aside one by one
    put("painted_wooden_bench", (2.35, 6.32, 0, 200), s=.98), put("painted_wooden_bench", at(-1.35, 6.55, 0, 184), s=.98) if False else None, A.trace(.9, 6.0, "claws", 1.0, 70)
    A.corpse("curl_man", .4, -1.0, 40, pool=1.0) if False else None
    # plinths beside the stairs
    ship_case(at(3.6, -2.6, 0, 8)), box(at(-3.6, -2.6), (-.32, -.32, 0), (.32, .32, .12), MATS["marbledark"], .01), box(at(-3.6, -2.6), (-.26, -.26, .12), (.26, .26, .62), MATS["marbledark"], .012), box(at(-3.6, -2.6), (-.32, -.32, .62), (.32, .32, .70), MATS["marbledark"], .012), put("potted_plant_02", (-3.6, -2.6, .70), s=1.0)
    # visitors' line
    for a, b in (((1.9, 4.6), (1.9, 3.4)),):
        pass
    stanchion(-2.3, 3.0), stanchion(-3.7, 2.75), wire([(-2.3, .93, 3.0)] + [(-2.3 - 1.4 * t, .93 - .22 * 4 * t * (1 - t), 3.0 - .25 * t) for t in (.1, .2, .3, .4, .5, .6, .7, .8, .9)] + [(-3.7, .93, 2.75)], .016, "ropered")
    put("wooden_military_crate", (-5.52, 3.1, 0, 90), s=1.0)
    # what came through the roof
    A.glass_bits(2.4, 1.2, 260, .8), A.rubble(3.05, 1.0, .45, .8, mat="hallstone", wood=False), flat(1.7, .9, .006, 2.6, 2.0, "puddle", 20)
    for x, z, a, l in ((3.0, .6, 30, 1.4), (2.6, 1.5, -50, .9)):
        tube([at(x, z, .03).translation, (at(x, z, .10, a) @ Vector((l * .5, .08, 0))), (at(x, z, .03, a) @ Vector((l, 0, 0)))], .030, MATS["iron"])
    A.trace(3.0, 1.8, "drag1", .7, 200, length=1.8), papers(-2.9, 2.2, .002, 5, .3)
    A.casings(.7, -1.1, 16, .25), A.trace(-.2, -.95, "steps", .5, 175)
    gallery(N, SO)
    lathe(SO @ T((0, -.03, 6.85)) @ RX(90), [(1.05, 0), (1.05, .06), (.98, .10), (.94, .05), (.72, .05), (.70, .09), (.66, .04), (0, .04)], MATS["bronze"], 48), text(SO @ T((0, -.10, 6.98)), "1898", .42, MATS["bronzebright"], depth=.02)
    prism(SO @ T((0, -.07, 6.55)), [(-.45, 0), (.45, 0), (.36, -.17), (-.34, -.17)], -.04, .01, "bronzebright", .01)
    for a in range(24):
        lathe(SO @ T((0, -.03, 6.85)) @ RY(15 * a) @ T((0, -.05, .83)) @ RX(90), [(.05, 0), (.04, .02), (0, .03)], MATS["bronzebright"], 10)
    # light: moon through the torn dome on the scale; tungsten everywhere else
    moon_from((0, 1.6, 2.2), (2.3, 10.9, 3.3), 15, 34000, 15, .10, blend=.35)
    A.shaft((2.4, 11.3, 3.35), (-.1, .1, 2.15), .75, 1.35, strength=.055)
    L("AREA", 0, 8.4, .8, 140, (.56, .68, 1), 6, (0, 0, .8))
    for s in (-1, 1):                                                      # quiet fill so that floors, stairs and doorways read
        L("AREA", s * 7.3, 7.9, -3.0, 55, (.85, .80, .74), 2.2, (s * 7.3, 0, -3.0)), L("AREA", s * 7.3, 7.9, 3.4, 45, (.85, .80, .74), 2.2, (s * 7.3, 0, 3.4))
        L("AREA", s * 4.2, 8.0, -4.4, 75, (.78, .80, .90), 1.8, (s * 3.6, 2.8, -6.6)), L("AREA", s * 3.2, 3.9, -.6, 34, (1, .80, .58), 1.6, (s * 5.2, 0, -3.6))
    L("SPOT", -2.2, 8.3, 2.6, 260, (.62, .72, 1), .2, (0, 5.2, -7), angle=60, blend=.8)
    L("POINT", -4.72, 1.42, 4.30, 34, WARM, .06), L("AREA", 0, 3.6, 6.7, 10, MOON, 1.6, (0, 0, 2.5))
    L("SPOT", 0, 5.2, -4.4, 160, WARM, .12, (0, 3.5, -7), angle=62, blend=.9), L("SPOT", 0, 6.0, -5.4, 36, WARM, .06, (0, 7.05, -7), angle=100, blend=.7), L("POINT", 0, 4.0, -6.45, 5, MOON, .3)


def gallery(N, SO):
    """Both upper corridors: green tile, office doors, what was left behind."""
    for s, F in ((-1, at(-8.6, 0, 0, 90)), (1, at(8.6, 0, 0, -90))):
        k = -s                                                             # local x of the frame = k*(-z) ... W: x=-z, E: x=z
        X_ = (lambda z: -z) if s < 0 else (lambda z: z)
        box(F, (-7.0, 0, 0), (7.0, .2, CEIL), MATS["hallplaster"]), box(F, (-7.0, -.025, G2), (7.0, .02, G2 + 1.35), MATS["tilegreen"]), box(F, (-7, -.045, G2), (7, 0, G2 + .22), MATS["marbledark"], .008), box(F, (-7, -.045, G2 + 1.35), (7, 0, G2 + 1.41), MATS["bronze"], .008)
        moulding(F, -7, 7, 7.95, ((.05, .05), (.08, .04), (.05, .10), (.08, .16)), "hallstone")
        framed_door(F @ T((X_(1.5), -.03, G2)), 1.12, 2.2, sign="OFFICES" if s > 0 else "MAKE-UP")
        for z in (-5.6, -3.175, -.725, 4.175):
            P = F @ T((X_(z), -.02, G2))
            box(P, (-.16, -.05, 1.41), (.16, 0, 3.72), MATS["marblewhite"], .008), box(P, (-.20, -.09, 3.55), (.20, 0, 3.76), MATS["bronzebright"], .012)
        for z in (-3.175, 4.175) if s > 0 else (-.725, -5.6):
            I.sconce(F @ T((X_(z), -.07, G2 + 1.95)) @ Matrix.Scale(1.3, 4), True, 13)
    M = N @ T((7.3, -.03, G2))                                              # clock room door
    framed_door(M, 1.10, 2.2, sign="CLOCK ROOM"), lathe(M @ T((0, -.02, 2.98)) @ RX(90), [(.30, 0), (.30, .05), (.25, .07), (0, .06)], MATS["bronze"], 28)
    for x0, x1 in ((6.0, 6.55), (8.05, 8.6), (-8.6, -6.0)):
        box(N, (x0, -.025, G2), (x1, .02, G2 + 1.35), MATS["tilegreen"]), box(N, (x0, -.045, G2 + 1.35), (x1, 0, G2 + 1.41), MATS["bronze"], .008)
    tall_window(N @ T((-7.3, 0, 0)), 1.2, 2.2, G2 + 1.0), tall_window(SO @ T((7.3, 0, 0)), 1.2, 2.2, G2 + 1.0), tall_window(SO @ T((-7.3, 0, 0)), 1.2, 2.2, G2 + 1.0)
    # east: a lamp knocked over, files thrown out of the chief's cabinet, a bust that keeps watching
    P = at(6.75, 5.55, G2 + .15, -8) @ RX(-83)
    lathe(P @ T((0, 0, 1.42)), [(.05, 0), (.13, .06), (.155, .15), (.13, .25), (.05, .31), (0, .315)], MATS["opalbig"], 28), lamp("POINT", P @ Vector((.05, .30, 1.62)), 26, WARM, .12)
    for x, z in ((7.32, 1.2), (-7.32, 1.6)):                               # pendant globes
        q = at(x, z, 6.95)
        tube([q.translation, at(x, z, 8.25).translation], .012, MATS["brass"]), lathe(q, [(.06, .02), (.09, 0), (.09, -.03), (.05, -.04)], MATS["brass"], 20), lathe(q, [(.07, -.03), (.16, -.11), (.17, -.19), (.11, -.29), (0, -.32)], MATS["opalbig"], 24)
        lamp("SPOT", q @ Vector((0, 0, -.36)), 330, WARM, .10, aim=q @ Vector((0, 0, -3)), angle=125, blend=.9), lamp("POINT", q @ Vector((0, 0, -.42)), 22, WARM, .15)
    lathe(P, [(.17, 0), (.17, .03), (.05, .06), (.02, .10), (.02, 1.25), (.035, 1.28), (.02, 1.32), (.02, 1.42), (.08, 1.46), (0, 1.46)], MATS["brass"], 24), A.glass_bits(7.6, 4.1, 80, .2, G2)
    bust(at(8.2, -4.4, G2, -90)), bust(at(-8.2, 4.95, G2, 90)), put("painted_wooden_bench", (8.25, -1.4, G2, -90), s=.95), filing(at(8.25, -2.75, G2, -90), 4, 1), papers(7.3, 3.0, G2 + .012, 6, .25), put("vintage_suitcase", (8.1, 2.95, G2, 70), only="suitcase_01")
    for F, z, w, n_, t in ((1, -2.0, .9, "fancy_picture_frame_02", 0), (1, 5.35, .8, "fancy_picture_frame_01", -7), (-1, -2.0, .9, "fancy_picture_frame_02", 4), (-1, 5.3, .8, "fancy_picture_frame_01", 0), (-1, -4.4, .8, "fancy_picture_frame_02", 0)):
        I.painting(at(F * 8.58, z, G2 + 2.35, -90 * F), w, w, n_, t)
    # west: cabinets pushed towards the corridor door, somebody held this side
    filing(at(-8.22, .35, G2, 84), 4), filing(at(-8.1, 2.65, G2, 104), 4, 2), A.corpse("sit_cop", -8.25, -2.35, 90, G2, pool=.8, seed=9), A.casings(-7.5, -1.6, 40, .35, G2 + .01), A.mark(at(-8.57, -2.3, G2 + 1.05, 90), "spatter0", .7), put("chinese_screen_panels", (-8.15, 6.2, G2, 60), s=.9)


def police_floor(x, z):
    if abs(x) > 6:
        return G2
    if z < -5.4 and abs(x) > 2:
        return 2.1 + (abs(x) - 2) / 4 * 2.1
    if abs(x) <= 2 and z < -4.6:
        return 2.1
    if abs(x) <= 2 and z <= -1.6:
        return (-1.6 - z) / 3 * 2.1
    return 0.0


I.ROOMS["police"] = room_police
I.WEATHER["police"] = dict(dust=.30, grime=.50, fade=.10)
I.CAMERAS.update({
    "police1": ((5.25, 1.25, 6.75), (.2, 2.65, -1.9), 24), "police2": ((-.71, 3.54, -6.86), (-.06, 1.82, 2.69), 23), "police3": ((-2.25, 3.0, 6.45), (-5.0, .35, -.8), 31),
    "police4": ((7.95, 5.25, 6.6), (6.75, 5.0, -3.6), 27), "police5": ((-5.1, 7.15, -6.75), (-7.35, 4.35, -.3), 24), "police6": ((5.7, 6.0, -3.6), (-2.4, 2.9, -6.2), 27)})
I.WALK["police"] = [[-5.9, -5.3, 5.9, 6.9], [-1.9, -6.9, 1.9, -4.6], [1.9, -6.9, 6.1, -5.5], [-6.1, -6.9, -1.9, -5.5], [6.1, -6.9, 8.5, 5.4], [-8.5, -6.9, -6.1, 5.4]]
I.FLOOR_Y["police"] = police_floor
grade.LOOKS["police"] = dict(target=.18, fog=.010, sat=1.0, black=.010, warm=1.1)


# ---------------------------------------------------------------- the open air: materials, facades, the customs house seen from outside
def setts(name, w=.13, h=.11, wet=.5, tint=(.17, .165, .155)):
    """Granite paving stones: every stone its own tone and tilt, water standing in the low places."""
    m, n = new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    p = n.new("ShaderNodeVectorMath", {0: pos, 1: n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeTexNoise", {"Vector": pos, "Scale": 1.1, "Detail": 2.0}).outputs[1], 1: (.09, .09, 0)}, operation="MULTIPLY").outputs[0]}, operation="ADD").outputs[0]
    t = n.new("ShaderNodeTexBrick", {"Vector": p, "Color1": (0, 0, 0, 1), "Color2": (1, 1, 1, 1), "Mortar": (.5, .5, .5, 1), "Scale": 1.0, "Mortar Size": .009, "Mortar Smooth": .6, "Brick Width": w, "Row Height": h})
    r, joint = n.new("ShaderNodeSeparateColor", {0: t.outputs[0]}).outputs[0], t.outputs[1]
    col = n.mix(r, tuple(c * .55 for c in tint) + (1,), (*tint, 1))
    col = n.mix(n.math("MULTIPLY", n.noise(pos, 22, 5), .5), col, (.05, .05, .048, 1))
    col = n.mix(joint, col, (.010, .010, .009, 1))
    pool = n.ramp(n.noise(pos, .38, 4), .52, .60)
    pool = n.math("MULTIPLY", pool, wet * 1.6, True)
    col = n.mix(n.math("MULTIPLY", pool, .6), col, (.008, .009, .010, 1))
    ro = n.new("ShaderNodeMix", {0: pool, 2: n.new("ShaderNodeMix", {0: r, 2: .20, 3: .42}).outputs[0], 3: .03}).outputs[0]
    ht = n.math("MULTIPLY", n.math("ADD", n.math("SUBTRACT", n.math("MULTIPLY", r, .35), joint), n.math("MULTIPLY", n.noise(pos, 30, 4), .3)), n.math("SUBTRACT", 1, n.math("MULTIPLY", pool, .97)))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": ro, "Normal": n.new("ShaderNodeBump", {"Height": ht, "Strength": .55, "Distance": .014}).outputs[0]}))
    return m


def street_materials():
    RC.extras(), RC.street_extras()
    setts("setts"), setts("settsroad", .20, .11, .8, (.11, .108, .10))
    polished("limestone", "plastered_wall_04", 3.2, (.62, .60, .53), (.5, .8), 0), polished("limedark", "concrete_tile_facade", 2.6, (.42, .40, .36), (.5, .8), 0), marble("marblewhite", (.42, .39, .32), (.17, .15, .12)), marble("marbledark", (.018, .030, .024), (.10, .12, .09))
    bronze("bronze", rough=.34), bronze("bronzebright", (.46, .28, .10), amount=.35, rough=.36), bronze("bronzedark", (.095, .058, .026), (.035, .075, .058), .55), bronze("coppergreen", (.10, .09, .05), (.10, .25, .20), 1.25, .45), bronze("statue", (.14, .09, .04), (.06, .15, .12), .9, .38)
    for n_, c, e in (("clockface2", (1, .80, .50), 3.4), ("bluebox", (.06, .20, 1), 3.0), ("redcross", (1, .03, .02), 14), ("farwin", (1, .60, .28), 1.5), ("farcold", (.62, .84, 1), 1.0), ("tramlight", (.86, .95, 1), 9), ("moonglass", (.10, .17, .30), .22), ("paperlamp", (1, .72, .42), 6)):
        plain(n_, c, .4, emit=e)
    plain("signW", (1, .82, .55), .4, emit=1.6), plain("neoncyan", (.10, .80, 1), .4, emit=14), textured("brickB", "red_brick_03", 1.5, (.62, .50, .46)), plain("night2", (.006, .008, .012), 1), plain("signboard", (.03, .045, .04), .4, coat=.3), plain("shopfloor", (.09, .07, .05), .5), plain("interior", (.22, .19, .14), .85), plain("wood", (.10, .05, .025), .4, coat=.4), plain("tile", (.05, .10, .09), .25, coat=.5), plain("redvinyl", (.22, .02, .02), .35), plain("gilt", (.62, .42, .12), .35, .9), plain("canvas", (.17, .16, .12), .95), plain("farhill", (.010, .014, .014), 1)
    kit.GOODS[:] = [plain(f"goods{i}", c, .5) for i, c in enumerate(((.30, .05, .03), (.04, .12, .22), (.35, .28, .10), (.08, .20, .09), (.30, .27, .22), (.16, .06, .14)))]


def fluted(M, h, r, mat="limestone"):
    """Ionic column with entasis: 20 flutes, attic base, volutes and abacus."""
    n, prof = 100, [(1.0, r * 1.3), (.995, r * 2), (.985, h * .4), (.93, h * .75), (.86, h - r * 1.25)]
    box(M, (-r * 1.42, -r * 1.42, 0), (r * 1.42, r * 1.42, r * .42), MATS[mat], .015)
    v = []
    for k, z in prof:
        for i in range(n):
            q = r * k * (1 - .075 * abs(math.sin(i / n * math.pi * 20)) ** .7)
            v.append((q * math.cos(2 * math.pi * i / n), q * math.sin(2 * math.pi * i / n), z))
    out = [mesh("fluted", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], M, MATS[mat])]
    out.append(lathe(M, [(r * 1.38, r * .42), (r * 1.42, r * .58), (r * 1.36, r * .72), (r * 1.12, r * .78), (r * 1.10, r * .92), (r * 1.24, r * .98), (r * 1.24, r * 1.12), (r * 1.02, r * 1.2), (r, r * 1.32)], MATS[mat], 40))
    z = h - r * 1.25
    out.append(lathe(M, [(r * .86, z - .03), (r * .95, z), (r * .88, z + .04), (r * 1.10, z + r * .55), (r * 1.10, z + r * .8), (0, z + r * .8)], MATS[mat], 40))
    for s in (-1, 1):
        out.append(cylinder(M @ T((s * r * 1.02, r * 1.05, z + r * .22)) @ RX(90), r * .40, r * 2.1, MATS[mat], n=24))
        for y in (-1, 1):
            pts = [M @ Vector((s * (r * 1.02) + s * (r * .40 - .33 * r * a / 14) * math.cos(a * .9), y * r * 1.06, z + r * .22 + (r * .40 - .33 * r * a / 14) * math.sin(a * .9))) for a in range(15)]
            out.append(tube(pts, r * .055, MATS[mat]))
    out.append(box(M, (-r * 1.2, -r * 1.08, z + r * .60), (r * 1.2, r * 1.08, z + r * .92), MATS[mat], .02))
    out.append(box(M, (-r * 1.42, -r * 1.42, h - r * .33), (r * 1.42, r * 1.42, h), MATS[mat], .03))
    return out


def stone_window(F, w, h, lit=None, arch=False, balcony=False):
    """Tall sash in a moulded surround; F at the sill's centre on the wall line."""
    box(F, (-w / 2, -.01, 0), (w / 2, .02, h), MATS[lit or "moonglass" if lit else "hole"])
    for s in (-1, 1):
        box(F, (s * (w / 2 + .11) - .11, -.13, -.05), (s * (w / 2 + .11) + .11, .02, h), MATS["limestone"], .015)
    moulding(F, -w / 2 - .30, w / 2 + .30, h, ((.22, .13), (.05, .20), (.07, .28), (.05, .33)), "limestone"), box(F, (-w / 2 - .30, -.26, -.17), (w / 2 + .30, .02, -.02), MATS["limestone"], .02)
    if arch:
        prism(F, [(-w / 2 - .36, h + .39), (w / 2 + .36, h + .39), (0, h + .39 + w * .38)], -.30, .01, "limestone", .02)
    for x in (-w / 6, w / 6):
        box(F, (x - .018, -.05, 0), (x + .018, 0, h), MATS["iron"])
    for z in (h * .27, h * .54, h * .80):
        box(F, (-w / 2, -.05, z - .018), (w / 2, 0, z + .018), MATS["iron"])


def customs(M, near=True):
    """The customs house of 1898. M: ground, centre of the front line of the wings (M's -y looks at the square)."""
    PH, CH, EN = .9, 9.0, 1.45                                              # podium, columns end, entablature height
    TOP = CH + EN
    # wings: rusticated ground floor, tall windows above, parapet with urns
    for s in (-1, 1):
        a, b = sorted((s * 5.35, s * 14.2))
        box(M, (a, 0, 0), (b, 8, TOP), MATS["limestone"]), box(M, (a, -.10, 0), (b, 0, .75), MATS["limedark"], .02)
        for j in range(6 if near else 0):                                   # joints of the rustic work
            z = .75 + j * .55
            for i in range(10):
                x = a + (i + .5 * (j % 2)) * .885
                if x < b - .1:
                    box(M, (max(a, x) + .012, -.09, z + .012), (min(b, x + .885) - .012, .01, z + .55 - .012), MATS["limestone"], .02)
        if not near:
            box(M, (a, -.09, .75), (b, 0, 4.05), MATS["limestone"])
        moulding(M, a, b, 4.05, ((.10, .10), (.22, .16), (.08, .26)), "limestone")
        moulding(M, a, b, CH, ((.30, .10), (.05, .16), (.50, .11), (.10, .20), (.14, .30), (.10, .52), (.10, .60), (.16, .66)), "limestone")
        box(M, (a, .0, TOP), (b, .35, TOP + .25), MATS["limestone"], .02), box(M, (a, -.05, TOP + .95), (b, .40, TOP + 1.12), MATS["limestone"], .02)
        for i in range(int((b - a) / .26)):
            x = a + (i + .5) * .26
            if near:
                inst("stonebal", M @ T((x, .17, TOP + .25)), lambda Q: lathe(Q, [(.09, 0), (.09, .06), (.045, .12), (.095, .28), (.06, .46), (.045, .58), (.09, .64), (.09, .70)], MATS["limestone"], 12))
        for i, x in enumerate((6.95, 9.75, 12.55)):
            lit = {(-1, 1): "farwin", (1, 2): "farcold"}.get((s, i))
            stone_window(M @ T((s * x, -.02, 5.0)), 1.35, 2.85, lit, arch=i % 2 == 0)
            if near:
                W = M @ T((s * x, -.09, 1.35))
                box(W, (-.62, -.01, 0), (.62, .02, 2.15), MATS["hole"]), prism(W, [(-.62, 2.15), (.62, 2.15), (.75, 2.62), (-.75, 2.62)], -.06, .02, "limestone", .02), box(W, (-.80, -.14, -.16), (.80, .02, -.02), MATS["limestone"], .015)
                for k in range(8):
                    tube([W @ Vector((-.54 + k * .155, -.06, 0)), W @ Vector((-.54 + k * .155, -.06, 2.15))], .014, MATS["iron"])
                for z in (.5, 1.6):
                    box(W, (-.62, -.075, z), (.62, -.045, z + .035), MATS["iron"])
        for x in (5.7, 8.35, 11.15, 13.9):
            box(M, (s * x - .28, -.15, 4.45), (s * x + .28, 0, CH - .45), MATS["limestone"], .015), box(M, (s * x - .36, -.24, CH - .45), (s * x + .36, 0, CH), MATS["limestone"], .03), box(M, (s * x - .34, -.22, 4.45), (s * x + .34, 0, 4.75), MATS["limestone"], .02)
        for x in (8.35, 13.9):
            lathe(M @ T((s * x, .17, TOP + 1.12)), [(.22, 0), (.22, .1), (.08, .2), (.30, .5), (.34, .72), (.18, .86), (.10, .95), (.05, 1.2), (0, 1.25)], MATS["limestone"], 20)
        box(M, (s * 5.62 - .30, -2.0, 0), (s * 5.62 + .30, 0, PH), MATS["limedark"], .02)
    # portico: podium, steps, six columns, pediment with an anchor in it
    box(M, (-5.32, -.10, 0), (5.32, 3.6, PH), MATS["limedark"]), box(M, (-5.32, -.12, PH - .12), (5.32, 3.6, PH), MATS["limestone"], .02)
    for i in range(6):
        box(M, (-5.32, -1.6 + i * .25, 0), (5.32, 0, .15 * (i + 1)), MATS["limedark"], .015)
    for x in (-5, -3, -1, 1, 3, 5):
        fluted(M @ T((x, .50, PH)), CH - PH, .40) if near else cylinder(M @ T((x, .5, PH)), .4, CH - PH, MATS["limestone"], .34, 16)
    box(M, (-5.6, -.05, CH), (5.6, 3.2, CH + .30), MATS["limestone"], .02)
    moulding(M @ T((0, -.0, 0)), -5.62, 5.62, CH, ((.30, .06), (.05, .12), (.50, .07), (.10, .18), (.14, .28), (.10, .50), (.10, .58), (.16, .64)), "limestone"), box(M, (-5.62, 0, CH), (5.62, 3.4, TOP), MATS["limestone"])
    text(M @ T((0, -.085, CH + .60)), "CUSTOMS HOUSE", .50, MATS["bronzebright"], depth=.04)
    for i in range(38 if near else 0):
        inst("bigdentil", M @ T((-5.5 + i * .2973, -.24, CH + .97)), lambda Q: box(Q, (-.08, -.06, 0), (.08, .06, .12), MATS["limestone"], .008))
    rise = 2.35
    prism(M, [(-5.5, TOP), (5.5, TOP), (0, TOP + rise - .25)], .10, 3.4, "limestone")
    for s in (-1, 1):
        a = math.degrees(math.atan2(rise, 6.25))
        R = M @ T((0, 0, TOP + rise)) @ (RY(a) if s > 0 else RZ(180) @ T((0, -2.7, 0)) @ RY(a)) if False else M @ T((0, 0, TOP + rise)) @ RY(s * a)
        x0, x1 = sorted((0, s * 6.70))
        for z0, z1, y in ((-.42, -.28, -.20), (-.28, -.14, -.46), (-.14, .04, -.64)):
            box(R, (x0, y, z0), (x1, 3.4, z1), MATS["limestone"], .015)
        box(R, (x0, -.70, .04), (x1, 3.4, .09), MATS["coppergreen"], .01)
    A_ = M @ T((0, .08, TOP + .80))                                         # relief: anchor in a wreath of rope
    tube([A_ @ Vector((.62 * math.cos(i * .2618), -.03, .62 * math.sin(i * .2618))) for i in range(25)], .07, MATS["limestone"]), box(A_, (-.05, -.12, -.42), (.05, 0, .38), MATS["limestone"], .02), box(A_, (-.24, -.12, .16), (.24, 0, .24), MATS["limestone"], .02), arc_band(A_, .30, .40, -.08, -.12, 0, "limestone", 16, 200, 340)
    for s in (-1, 1):
        prism(A_ @ T((s * 1.9, 0, -.15)), [(-.95, -.38), (.95, -.38), (.95 * (s < 0) - .2 * (s > 0), .30), (.2 * (s < 0) - .95 * (s > 0), .30)], -.08, 0, "limestone", .03)
    # tower with the lit clock
    B = M @ T((0, 6.2, 0))
    box(B, (-2.7, -2.7, TOP), (2.7, 2.7, 14.6), MATS["limestone"]), moulding(B @ T((0, -2.7, 0)), -2.8, 2.8, 14.3, ((.10, .1), (.12, .25), (.12, .34)), "limestone")
    box(B, (-2.35, -2.35, 14.6), (2.35, 2.35, 19.2), MATS["limestone"])
    for a in range(4):
        Q = B @ RZ(90 * a) @ T((0, -2.35, 0))
        for s in (-1, 1):
            box(Q, (s * 2.05 - .32, -.16, 14.6), (s * 2.05 + .32, 0, 18.6), MATS["limestone"], .02)
        moulding(Q, -2.5, 2.5, 18.6, ((.18, .10), (.16, .30), (.14, .52), (.10, .62)), "limestone")
        prism(Q, [(-2.0, 19.18), (2.0, 19.18), (0, 20.1)], -.3, .2, "limestone", .03)
        if a in (0, 1, 3):
            C = Q @ T((0, -.02, 16.65))
            lathe(C @ RX(90), [(1.92, -.05), (1.92, .12), (1.80, .20), (1.66, .20), (1.62, .08), (1.60, .04)], MATS["bronze"], 48), lathe(C @ RX(90), [(0, .045), (1.62, .045)], MATS["clockface2"], 48)
            for i in range(12):
                R = C @ RY(30 * i)
                box(R, (-.05 if i % 3 else -.085, -.075, 1.12 if i % 3 else 1.02), (.05 if i % 3 else .085, -.05, 1.48), MATS["black"])
            tube([C @ Vector((1.0 * math.cos(i * .1309), -.055, 1.0 * math.sin(i * .1309))) for i in range(49)], .018, MATS["black"])
            for ang, L_, w in ((128.5, .92, .11), (102, 1.42, .075)):
                prism(C @ T((0, -.09, 0)) @ RY(ang), [(-w * .5, -.3), (w * .5, -.3), (w, L_ * .6), (0, L_), (-w, L_ * .6)], -.02, .02, "black")
    lathe(B @ RZ(22.5), [(2.2, 19.2), (2.2, 19.7), (1.5, 20.0), (1.5, 21.6), (1.75, 21.7), (1.75, 21.9), (1.62, 22.1), (1.45, 23.0), (1.0, 23.9), (.4, 24.5), (.12, 24.8), (.08, 26.4), (0, 26.5)], MATS["coppergreen"], 8)


def block(x, z, w, d, h, rot=0, lit=.10, mat="limedark", y=0.0, step=(1.5, 2.8)):
    """Distant city block: dark mass with a sparse grid of lit windows on all four sides, two joined meshes."""
    B = at(x, z, y, rot)
    box(B, (-w / 2, -d / 2, -6), (w / 2, d / 2, h), MATS[mat]), box(B, (-w / 2 - .2, -d / 2 - .2, h - .4), (w / 2 + .2, d / 2 + .2, h), MATS[mat])
    if rnd.random() < .6:
        box(B, (-w * .2, -d * .2, h), (w * .1, d * .2, h + rnd.uniform(1, 2.6)), MATS[mat])
    for m, q in (("hole", 1), ("farwin", lit), ("farcold", lit * .35)):
        v, f = [], []
        for side, L_, off in ((0, w, d / 2), (90, d, w / 2), (180, w, d / 2), (270, d, w / 2)):
            R = B @ RZ(side) @ T((0, -off - (.03 if m == "hole" else .05), 0))
            for i in range(int((L_ - .6) / step[0])):
                for j in range(int((h - 1.2) / step[1])):
                    if rnd.random() < q:
                        a, b = -L_ / 2 + .55 + i * step[0], 1.1 + j * step[1]
                        k = len(v)
                        v += [tuple(R @ Vector(p)) for p in ((a, 0, b), (a + .8, 0, b), (a + .8, 0, b + 1.5), (a, 0, b + 1.5))]
                        f.append((k, k + 1, k + 2, k + 3))
        if f:
            mesh("windows", v, f, Matrix(), MATS[m])


def frontage(F, cols, floors, brick, shops=(), lit=.10, dress=True):
    """Street front: real brick storeys over shops. shops: (x0, width, sign, state, kind, awning, neon)."""
    kit.building(F, cols, floors, MATS[brick], MATS["stone"], lit)
    if dress:
        K.D.facade_dressing(F, cols, floors)
    x = 0
    for x0, w, sign, state, kind, aw, neon in shops:
        kit.shop(F, x0, w, sign, MATS["gilt"], MATS[brick], state, (1, .72, .42), neon, kind)
        if state != "shutter":
            K.D.shopfront_details(F, x0, x0 + w, state == "broken")
        if aw:
            K.D.awning(F, x0 + .1, x0 + w - .1, *aw)
        elif sign and state != "shutter":
            K.D.goosenecks(F, x0, x0 + w, max(1, int(w / 2.4)), 12)
        x = x0 + w
    if x < 3 * cols - .1:
        box(F, (x, 0, 0), (3 * cols, 3, kit.GROUND_H), MATS[brick]), box(F, (x, -.05, 0), (3 * cols, .02, .5), MATS["stone"], .01)


def lamp_post(x, z, y=0.0, lit=True, e=700, arms=2, rot=0, h=4.3):
    """Cast-iron square lamp with opal globes."""
    P = at(x, z, y, rot)
    lathe(P, [(.30, 0), (.30, .12), (.22, .18), (.20, .55), (.24, .60), (.13, .75), (.075, .95), (.06, 2.2), (.085, 2.25), (.055, 2.35), (.045, h - .35), (.09, h - .3), (.09, h - .22), (0, h - .1)], MATS["iron"], 20)
    pts = [(0, 0, h)] if arms == 1 else [(-.55, 0, h - .12), (.55, 0, h - .12)]
    for i, p in enumerate(pts):
        if arms > 1:
            tube([P @ Vector((0, 0, h - .55)), P @ Vector((p[0] * .6, 0, h - .55)), P @ Vector((p[0], 0, h - .35)), P @ Vector(p)], .025, MATS["iron"])
        on = lit and (i == 0 or arms == 1)
        G = P @ T(p)
        lathe(G, [(.08, 0), (.17, .08), (.21, .22), (.17, .36), (.06, .44), (0, .45)], MATS["opalbig" if on else "opaloff"], 24), lathe(G, [(.10, -.03), (.10, .02), (.06, .04)], MATS["iron"], 16), lathe(G, [(.09, .43), (.05, .50), (.015, .60), (0, .62)], MATS["iron"], 16)
        if on:
            lamp("POINT", G @ Vector((0, -.0, .22)), e, SODIUM, .2)


def table(M, sign, y=.74):
    box(M, (-.46, -.36, y - .035), (.46, .36, y), MATS["whitepaint"], .006)
    for x in (-.40, .40):
        for s in (-1, 1):
            tube([M @ Vector((x, s * .30, 0)), M @ Vector((x * .9, -s * .24, y - .04))], .011, MATS["steel"])
    art("tab_" + sign.replace("-", ""), lambda im, d: (line(d, 200, 85, sign, font("sans", 120)), line(d, 200, 165, "HAVE PAPERS READY", font("sans", 26))), (400, 200), rough=.8, dirt=.1)
    C = M @ T((.22, .10, y))
    quad(C @ T((0, -.05, .12)) @ RX(-14), .44, .22, "lower_tab_" + sign.replace("-", "")), quad(C @ T((0, .0, .12)) @ RZ(180) @ RX(-14), .44, .22, "lower_tab_" + sign.replace("-", ""))
    for s in (-1, 1):
        box(M @ T((-.14 + s * .11, -.08, y)), (-.105, -.15, 0), (.105, .15, .018), MATS["paper"], .004), quad(M @ T((-.14 + s * .11, -.08, y + .020)) @ RX(-90), .19, .28, "doc0")


def suitcase_line(points, n, y=0.0):
    """Luggage left standing in a queue along a polyline."""
    seg = [(a, b, math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(points, points[1:])]
    total = sum(s[2] for s in seg)
    for i in range(n):
        q = (i + .5) / n * total
        for a, b, L_ in seg:
            if q <= L_:
                break
            q -= L_
        x, z = a[0] + (b[0] - a[0]) * q / L_ + rnd.uniform(-.12, .12), a[1] + (b[1] - a[1]) * q / L_
        an, k = math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) + rnd.uniform(-22, 22), i % 7
        if k in (0, 2, 3, 5):
            put("vintage_suitcase", (x, z, y, an), only=f"suitcase_0{1 + (i // 2) % 2}", s=rnd.uniform(.9, 1.15))
        elif k == 1:
            put("vintage_suitcase", (x, z, y, an), only="suitcase_02"), put("vintage_suitcase", at(x, z, y + .34, an + 14) @ RX(90) @ T((0, 0, -.1)), only="suitcase_01", s=.8)
        elif k == 4:
            put("wicker_basket_01", (x, z, y, an), s=.95), A.garment(x, z, "clothB", an, y + .22, .6)
        else:
            put("cardboard_box_01", (x, z, y, an), s=1.1), put("vintage_oil_lamp", (x, z, y + .36, an), s=.8)


def statue_pilot(M):
    """'The Pilot', 1898: granite plinth with a bronze figure pointing at the harbour; a child's mitten hangs from the finger."""
    import victims
    lathe(M @ RZ(22.5), [(1.45, 0), (1.45, .18), (1.30, .22), (1.30, .42), (0, .42)], MATS["limedark"], 8)
    box(M, (-.72, -.72, .42), (.72, .72, .62), MATS["limedark"], .03), box(M, (-.58, -.58, .62), (.58, .58, 1.95), MATS["limedark"], .02), box(M, (-.72, -.72, 1.95), (.72, .72, 2.12), MATS["limedark"], .03)
    for a in range(4):
        F = M @ RZ(90 * a) @ T((0, -.59, 1.30))
        box(F, (-.42, -.02, -.42), (.42, .01, .42), MATS["statue"], .012)
        if a == 0:
            text(F @ T((0, -.024, .12)), "THE PILOT", .13, MATS["bronzebright"], depth=.008), text(F @ T((0, -.024, -.12)), "1898", .13, MATS["bronzebright"], depth=.008)
        else:
            tube([F @ Vector((.24 * math.cos(i * .5236), -.03, .24 * math.sin(i * .5236))) for i in range(13)], .03, MATS["bronzebright"])
    victims.POSES["pilot"] = dict(hip=(0, 0, 0), hips=(0, .1, 0), spine=(-.04, .12, 0), chest=(-.06, .1, 0), head=(-.05, .25, 0), armR=(-1.50, 0, -.12), foreR=(-.06,), armL=(.05, 0, .16), foreL=(-.5,), thighL=(-.22, 0, .10), shinL=(.10,), thighR=(.10, 0, -.06), shinR=(.05,))
    before = set(bpy.data.objects)
    k = 1.42
    o = victims.victim("pilot_worker", M @ T((0, 0, 2.12)) @ Matrix.Scale(k, 4), 5)
    objs = [q for q in bpy.data.objects if q not in before]
    for q in objs:
        for i in range(len(q.data.materials) if hasattr(q.data, "materials") else 0):
            q.data.materials[i] = MATS["statue"]
    # coat, and the mitten on the hand that reaches out furthest
    pts = [o.matrix_world @ v.co for v in o.data.vertices]
    M3 = M.to_3x3()
    tip = min(pts, key=lambda p: (M.inverted() @ p).y)
    lathe(M @ T((0, 0, 2.12)), [(.50, 0), (.48, .06), (.35, .10), (0, .12)], MATS["statue"], 20)
    G = T(tip) @ M3.to_4x4()
    tube([G @ Vector((0, .02, .02)), G @ Vector((.01, .03, -.10))], .004, MATS["ropered"]), box(G @ T((0, .03, -.19)), (-.045, -.018, -.07), (.045, .018, .09), MATS["ropered"], .018), box(G @ T((.05, .03, -.17)) @ RY(-28), (-.016, -.015, -.045), (.016, .015, .035), MATS["ropered"], .012)


def coach_wreck(M):
    """Evacuation coach on its side: M at the middle of its length on the ground, local -x is the nose, roof towards M's -y."""
    F = M @ T((0, 1.45, 1.28)) @ RX(90)
    V_ = K.V
    V_.bus(F)
    L_, W = 5.4, 1.27
    for x in (-3.4, 0, 3.4):                                               # roof hatches and air conditioner
        box(F, (x - .4, -.4, 3.05), (x + .4, .4, 3.14), MATS["buspaint"], .02)
    box(F, (1.1, -.75, 3.02), (2.7, .75, 3.28), MATS["white2"], .04)
    N = F @ T((-1.9, 0, 3.095)) @ RZ(0)
    text(N @ RX(-90), "EVAC 4", .85, MATS["ink"], depth=.002)
    H = F @ T((-L_, 0, 0))                                                 # nose: bumper, lamps, wipers, the message written from inside
    box(H, (-.16, -W - .03, .42), (.05, W + .03, .72), MATS["bumper"], .03), box(H, (-.05, -.9, .95), (0, .9, 1.12), MATS["black"], .01)
    for s in (-1, 1):
        cylinder(H @ T((-.01, s * .92, .90)) @ RY(-90), .12, .05, MATS["headlight" if s > 0 else "opaloff"], n=24), tube([H @ Vector((-.03, s * .5, 1.25)), H @ Vector((-.05, s * .15, 1.85))], .012, MATS["black"])
    t = text(H @ T((-.075, .0, 1.86)) @ RZ(-90) @ Matrix.Diagonal((-1, 1, 1, 1)), "STILL PEOPLE\nIN HERE", .34, MATS["paper"], depth=.001)
    t.data.space_line = .95
    p = H @ Vector((-.14, .92, .90))
    return H, p


def room_plaza():
    street_materials()
    plain("opalbig", (1, .60, .26), .4, emit=5.0), plain("ropered", (.30, .014, .012), .9)
    box(at(0, 0), (-42, -30, -.3), (13.0, 30, 0), MATS["setts"])
    for r in (2.6, 5.4):                                                   # rings of pale stone round the statue
        v = [(q * math.cos(math.pi * i / 48), q * math.sin(math.pi * i / 48), .004) for i in range(96) for q in (r, r + .22)]
        mesh("inlay", v, [(2 * i, 2 * i + 1, (2 * i + 3) % 192, (2 * i + 2) % 192) for i in range(96)], at(0, 1.2), MATS["limedark"])
    C = at(0, -6.6)
    customs(C)
    # loggia: the bronze-faced street doors, police box above, two blue lamps
    D = at(0, -9.9, .9)
    box(D, (-5.4, 0, -.1), (5.4, .3, 8.6), MATS["limestone"]), box(D, (-5.4, -.06, 0), (5.4, 0, .5), MATS["limedark"], .015)
    for s in (-1, 1):
        box(D, (s * 5.4 - .1, -3.3, 0), (s * 5.4 + .1, .1, 8.3), MATS["limestone"]), stone_window(D @ T((s * 3.55, -.03, 1.35)), 1.25, 2.9, "farwin" if s > 0 else None, arch=True)
        box(D, (s * 1.62 - .24, -.22, 0), (s * 1.62 + .24, 0, 3.5), MATS["limestone"], .02), I.panel_leaf(D @ T((s * .68, -.10, 0)), 1.34, 3.2, "bronzedark", ((.24, .80), (1.0, 1.95), (2.12, 3.0)))
        for x in (.12, 1.24):
            for z in range(12):
                inst("rivet", D @ T((s * x, -.09, .14 + z * .27)) @ RX(90), lambda M: lathe(M, [(.022, 0), (.018, .012), (0, .018)], MATS["bronzebright"], 10))
        Lp = D @ T((s * 2.12, -.30, 2.35))
        tube([D @ Vector((s * 2.12, 0, 2.2)), D @ Vector((s * 2.12, -.30, 2.2)), Lp @ Vector((0, 0, 0))], .025, MATS["iron"]), lathe(Lp, [(.07, 0), (.16, .08), (.20, .24), (.16, .40), (.07, .48), (0, .5)], MATS["blueglobe"], 24)
        lamp("POINT", Lp @ Vector((0, -.05, .24)), 210, (.16, .34, 1), .2)
    box(D, (-1.95, -.34, 3.3), (1.95, 0, 3.62), MATS["limestone"], .02), box(D, (-1.45, -.52, 3.72), (1.45, -.10, 4.32), MATS["iron"], .02), box(D, (-1.40, -.53, 3.77), (1.40, -.50, 4.27), MATS["bluebox"]), text(D @ T((0, -.54, 4.02)), "POLICE", .42, MATS["white"], depth=.012)
    box(D, (.22, -.13, .05), (1.12, -.08, 2.05), MATS["bronze"], .01), lathe(D @ T((.34, -.13, 1.02)) @ RX(90), [(.05, 0), (.05, .02), (.02, .03), (.02, .06), (.045, .08), (0, .12)], MATS["brass"], 20)
    lamp("AREA", D @ Vector((0, -.8, 4.1)), 60, (.2, .4, 1), 1.6, aim=D @ Vector((0, -2.2, 0))), lamp("POINT", D @ Vector((0, -1.9, 7.2)), 90, WARM, .3)
    Pq = at(3.4, -9.86, 2.05)
    box(Pq, (-.42, -.04, -.32), (.42, .0, .32), MATS["bronze"], .01), text(Pq @ T((0, -.05, .14)), "HOLLIN BAY CUSTOMS 1898", .05, MATS["bronzebright"], depth=.004), text(Pq @ T((0, -.05, 0)), "ALL WHO ENTER OR LEAVE", .048, MATS["bronzebright"], depth=.004), text(Pq @ T((0, -.05, -.10)), "THIS PORT DECLARE HERE", .048, MATS["bronzebright"], depth=.004), A.picture(Pq @ T((.05, -.05, -.42)), "doc2", .24, 4)
    # city: west side street, south row with the hill between, all of it going on beyond the square
    Wn = at(-13.4, 2.6, 0, 90)
    frontage(Wn, 2, 3, "brickC", ((0, 6, "STEAMSHIP TICKETS", "shutter", "shelves", None, None),), .12)
    Ws = at(-13.4, 13.6, 0, 90)
    frontage(Ws, 2, 3, "brickA", ((0, 6, "PILOT HOUSE BAR", "broken", "bar", None, ("BAR", MATS["neonspill"], (1, .1, .08))),), .15)
    # Canal Street runs west between them: shut by a pile-up, blocks go on behind it
    K.car(at(-14.6, 6.4, 0, 100), MATS["cartan"], lights=False), K.car(at(-14.2, 4.0, 0, 62), MATS["char"], burnt=True, lights=False), kit.flames(at(-14.4, 3.9, .8).translation, 1.2, 1.7, 6, 420), A.drop("concrete_road_barrier", -13.4, 5.5, 88, only="LOD0") if False else kit.place("concrete_road_barrier", at(-13.2, 6.3, 0, 84), ["concrete_road_barrier_LOD0"])
    for i, (x, z, w, d, h) in enumerate(((-24, 0.5, 9, 7, 13), (-24, 12, 9, 8, 11), (-36, .5, 10, 7, 17), (-36, 12, 10, 8, 14), (-52, 6, 10, 16, 20))):
        block(x, z, w, d, h, 0, .14, "brickC" if i % 2 else "limedark")
    kit.street_light(-17.5, -7.6, True)
    So = at(13.5, 10.7, 0, 180)
    frontage(So, 6, 3, "brickC", ((0, 6, "HARBOR MUTUAL", "shutter", "shelves", None, None), (6, 6, "ALDER TEA ROOM", "lit", "bar", ("awningG", "awningW"), None), (12, 6, "CHANDLER & SONS", "broken", "shelves", None, None)), .12)
    H_ = at(-9, 10, 0) @ RX(5.14)                                          # tram hill dropping away to the south
    box(H_, (-4.8, -40, -.3), (4.4, 0, -.002), MATS["settsroad"])
    for x in (-.72, .72):
        box(H_, (x - .035, -40, -.02), (x + .035, 0, .004), MATS["railsteel"]), box(at(-9 + x, 4, 0), (-.035, -6, -.02), (.035, 7.9, .006), MATS["railsteel"])
    for i, (x, z, w, d, h) in enumerate(((-18, 24, 8, 10, 9), (0.6, 21, 9, 12, 8), (-18, 38, 8, 12, 7), (.5, 37, 9, 12, 6), (14, 26, 12, 12, 8))):
        block(x, z, w, d, h, 0, .16, "brickC" if i % 2 else "limedark", y=-3 - i)
    # stable yard gate, north-west: lantern light through the crack
    Y = at(-13.2, -3.4, 0, 90)
    arch_wall(Y @ T((1.75, 0, 0)), 3.5, 5.2, 2.5, 2.4, .5, "limestone"), arc_band(Y @ T((1.75, 0, 0)), 1.25, 1.55, 2.4, -.09, .02, "limedark"), box(Y, (0, -.12, 5.2), (3.5, .5, 5.5), MATS["limedark"], .02)
    box(Y, (.5, .62, 0), (3.0, .66, 3.8), MATS["paperlamp"])
    for s in (-1, 1):
        G = Y @ T((1.75 + s * .64, .35, 0))
        box(G, (-.60, 0, .04), (.60, .09, 3.75), MATS["mahogany"], .01)
        for z in (.45, 1.5, 2.55):
            box(G, (-.58, -.03, z), (.58, .01, z + .10), MATS["iron"], .008)
        for i in range(5):
            box(G, (-.6 + i * .24 - .008, -.006, .04), (-.6 + i * .24 + .008, .002, 3.7), MATS["black"])
    text(Y @ T((1.75, -.13, 4.65)), "MOUNTED DIVISION", .26, MATS["iron"], depth=.02), lamp("SPOT", Y @ Vector((1.75, .55, 1.6)), 120, (1, .55, .2), .05, aim=Y @ Vector((1.75, -4, 0)), angle=60, blend=.5), put("wooden_bucket_02", Y @ T((3.1, -.4, 0))), papers(-12.6, -4.2, .003, 2, .2)
    # east: the park behind its iron fence, gate chained from the other side, the coach lying across the way
    box(at(30, 4), (-17, -30, -.32), (24, 30, -.01), MATS["leafground"]), box(at(13.05, 1.7), (-.25, -9.5, 0), (.25, 9.5, .38), MATS["limedark"], .02)
    import rooms_city as CT
    CT.fence(13.05, -8.2, 13.05, -.75, 2.7), CT.fence(13.05, 2.75, 13.05, 11, 2.7)
    for z in (-.75, 2.75):
        box(at(13.05, z), (-.36, -.36, 0), (.36, .36, 3.3), MATS["limedark"], .03), box(at(13.05, z), (-.46, -.46, 3.3), (.46, .46, 3.5), MATS["limedark"], .03), lathe(at(13.05, z, 3.5), [(.18, 0), (.10, .1), (.26, .32), (.26, .44), (.10, .62), (0, .66)], MATS["limedark"], 20)
    Gt = at(13.05, 1.0, 0, -90)
    put("large_iron_gate", Gt, s=1.0), quad(Gt @ T((0, -.12, 3.55)), 2.3, .62 * 2.3 / 2.3, "sg_park") if False else None
    arc_pts = [Gt @ Vector((1.6 * math.cos(math.pi * i / 16), 0, 3.2 + .9 * math.sin(math.pi * i / 16))) for i in range(17)]
    tube(arc_pts, .035, MATS["iron"]), tube([Gt @ Vector((-1.6, 0, 3.2)), Gt @ Vector((1.6, 0, 3.2))], .03, MATS["iron"]), text(Gt @ T((0, -.03, 3.48)), "ALDER PARK", .34, MATS["gilt"], depth=.015)
    for i in range(3):
        bigchain([(12.86, .95 + i * .11, .75), (12.86, 1.0 + i * .10, 1.25)], .022, .08)
    for i in range(10):                                                    # ribbons tied to the bars
        z = rnd.uniform(-.4, 2.4)
        quad(at(12.95, z, rnd.uniform(1.1, 1.7), -90 + rnd.uniform(-25, 25)), .05, rnd.uniform(.3, .55), rnd.choice(("lace", "ribbonr")) if "ribbonr" in MATS else "lace", seg=4, bend=.03)
    lamp_post(17.0, 3.4, 0, True, 1500, 1, h=3.9), lamp_post(24, -6, 1, True, 700, 1, h=3.9)
    for i, (x, z, h) in enumerate(((16.0, -3.5, 9), (18.5, 6.5, 10), (20, .2, 11), (15.5, 9.5, 9), (24, -11, 12), (26, 4, 12), (15.4, -8, 8))):
        K.bare_tree(x, z, h, i + 51)
    flat(20, .8, .0, 14, 2.4, "crackfloor", 8)
    hill()
    # evacuation desk
    for x, a, b in ((-9.6, "A-D", "E-H"), (-7.2, "I-L", "M-P"), (-4.8, "Q-T", "U-Z")):
        table(at(x - .46, -2.2, 0, rnd.uniform(-3, 3)), a), table(at(x + .47, -2.2, 0, rnd.uniform(-3, 3)), b)
        put("plastic_monobloc_chair_01", (x - .4, -3.0, 0, rnd.uniform(-25, 25)))
    A.drop("plastic_monobloc_chair_01", -6.6, -3.2, 50, (-88, 0)), A.drop("plastic_monobloc_chair_01", -4.2, -3.3, 110, (0, 85)), put("boombox", (-10.05, -2.35, .74, 160), s=.8), put("vintage_flashlight", (-4.9, -2.3, .76, 60)), papers(-7.4, -1.5, .004, 7, .5, ("doc0", "doc1"))
    Bn = at(-7.2, -3.75, 0)                                                # banner between two poles
    for x in (-3.4, 3.4):
        tube([Bn @ Vector((x, 0, 0)), Bn @ Vector((x, 0, 3.1))], .03, MATS["steel"]), box(Bn, (x - .35, -.05, 0), (x + .35, .05, .05), MATS["iron"]), put("cement_bag", Bn @ T((x, 0, .05)), s=.8) if False else None
    art("banner", lambda im, d: (im.paste("#c9c2ac", (0, 0, 1600, 230)), line(d, 800, 80, "EVACUATION REGISTRATION", font("sans", 104), "#7c140f"), line(d, 800, 180, "ONE BAG EACH  -  STAY IN LINE  -  COACHES LEAVE EVERY 20 MINUTES", font("sans", 40))), (1600, 230), rough=.9, dirt=.3)
    quad(Bn @ T((0, -.04, 2.65)) @ RY(1.0), 6.6, .95, "lower_banner", seg=8, bend=.05), quad(Bn @ T((0, .04, 2.65)) @ RZ(180) @ RY(-1.0), 6.6, .95, "lower_banner", seg=8, bend=.05)
    suitcase_line([(-9.9, -1.3), (-10.7, 0), (-11.4, 1.6), (-11.5, 3.6), (-11.2, 5.4), (-11.7, 7.4), (-12.2, 9.0)], 27)
    # floodlight mast by the desks, still running: the light on the columns
    Fm = at(-11.6, -1.2, 0, 0)
    for a in range(3):
        tube([Fm @ Vector((0, 0, 1.0)), Fm @ RZ(120 * a) @ Vector((.6, 0, 0))], .022, MATS["yellowline"])
    tube([Fm, Fm @ Vector((0, 0, 3.7))] if False else [Fm @ Vector((0, 0, .5)), Fm @ Vector((0, 0, 3.7))], .035, MATS["yellowline"]), tube([Fm @ Vector((-.5, 0, 3.7)), Fm @ Vector((.5, 0, 3.7))], .025, MATS["yellowline"])
    tgt = at(1.5, -6.8, 6.0).translation
    for x in (-.4, .4):
        p = Fm @ Vector((x, 0, 3.72))
        R = T(p) @ (tgt - p).to_track_quat("-Y", "Z").to_matrix().to_4x4()
        box(R, (-.20, -.02, -.14), (.20, .12, .14), MATS["iron"], .015), box(R, (-.17, -.03, -.11), (.17, -.015, .11), MATS["tramlight"])
    lamp("SPOT", Fm @ Vector((0, -.1, 3.75)), 5200, (1, .84, .62), .10, aim=tgt, angle=64, blend=.75), put("portable_generator", (-12.4, -2.0, 0, 70))
    statue_pilot(at(0, 1.2, 0, 14)), A.candles(.6, 2.75, 6, .3, 0, .8, 9), quad(at(.1, 2.62, .16, 6) @ RX(-20), .18, .23, "photo1"), quad(at(.42, 2.58, .16, -8) @ RX(-20), .18, .23, "photo3")
    # the coach, a patrol car that came to help, what they carried
    H, p = coach_wreck(at(7.3, .25, 0, 27.5))
    lamp("SPOT", p, 900, (1, .86, .62), .06, aim=at(-3.5, 5.6, .0).translation, angle=58, blend=.6), A.glass_bits(2.4, 3.4, 260, .6), flat(3.6, 2.9, .006, 3.2, 1.8, "oilspill", 20), A.trace(4.6, 4.0, "drag0", .8, 150, length=2.4)
    K.car(at(3.3, 6.2, 0, -32), MATS["policepaint"], police=True), lamp("POINT", at(3.2, 6.0, 1.75).translation, 150, (.12, .22, 1), .1), lamp("POINT", at(3.6, 6.3, 1.75).translation, 90, (1, .05, .03), .1)
    A.corpse("prone_man", 8.8, 4.3, 60, pool=1.2), A.corpse("sit_cop", 1.45, 5.0, 200, pool=.9), A.casings(1.6, 5.6, 50, .5), A.luggage(5.4, 4.6, 30, 5), A.luggage(9.8, 3.6, -40, 5), A.shoe(6.8, 4.4), A.shoe(7.6, 5.0, side=True), A.garment(4.6, 5.2)
    for x, z, a in ((11.9, 6.0, 84), (11.9, -4.0, 96)):
        kit.place("concrete_road_barrier", at(x, z, 0, a), ["concrete_road_barrier_LOD0"])
    K.D.sawhorse(at(-6.0, 9.6, 0, 14)), K.D.cone(at(-5.0, 8.8)), quad(at(-6.0, 9.5, 1.12, 194), .8, .56, "sg_evac") if False else None
    # south kerb furniture, lamps, wires
    box(at(4.2, 10.2), (-9, -.5, 0), (9, .5, .14), MATS["pavement"], .02), K.D.bench(at(6.4, 9.7, .14, 180)), K.D.mailbox(at(-3.2, 10.1, .14, 180)) , K.D.phone_booth(at(11.9, 9.7, .14, 200)), put("trashbag", (9.6, 10.0, .14))
    lamp_post(-5.2, 6.8, 0, True, 900, 2, 20), lamp_post(8.6, 7.6, 0, False, 0, 2, -15), lamp_post(-7.6, -5.3, 0, False, 0, 2), lamp_post(7.6, -5.3, 0, True, 520, 2)
    for a, b, s in (((-13.4, 9.5, 8.5), (0, 9.8, 10.7), .8), ((-13.4, 9, 1), (13.5, 10.4, 10.7), 1.2)):
        tube([at(a[0], a[2], a[1]).translation, at(b[0], b[2], b[1]).translation], .012, MATS["black"], sag=s)
    pl = [at(x, z, y).translation for x, z, y in ((-9, -4, 5.6), (-9, 10, 5.6), (-9, 40, 2.6))]
    tube(pl, .010, MATS["black"]), tube([at(-13.4, 6, 6.2).translation, at(-9, 6, 5.6).translation, at(-5.2, 6.8, 4.1).translation], .008, MATS["black"])
    put("potted_plant_02", (4.15, -9.2, .9), s=1.4), put("potted_plant_02", (-4.15, -9.2, .9), s=1.4), put("painted_wooden_bench", (-3.4, -9.4, .9, 0))
    # sky: cold bounce, fires in the lower town
    L("SUN", 0, 30, 20, .10, MOON, .03, (6, 0, 0)), L("AREA", -2, 15, 12, 1500, (.40, .54, .90), 14, (1, 0, 0)), L("POINT", -9, 3, 26, 1500, (1, .34, .10), 2), L("AREA", 24, 12, -4, 700, (.45, .60, .9), 9, (14, 0, 2))


def hill():
    """The slope behind the park: dark ground, streets of houses, and on the brow the hospital with its red cross."""
    n, k = 28, 10
    H = lambda u, v: 1.5 + 20 * (v ** 1.3) * (1 + .10 * math.sin(u * 7) + .06 * math.sin(u * 17 + v * 5))
    v = [tuple(at(34 + 62 * (j / k) * math.cos(a) , -34 * (j / k) - 6 + 70 * (i / n - .5), H(i / n, j / k)).translation) for i in range(n + 1) for j in range(k + 1) for a in (0,)]
    mesh("hill", v, [(i * (k + 1) + j, i * (k + 1) + j + 1, (i + 1) * (k + 1) + j + 1, (i + 1) * (k + 1) + j) for i in range(n) for j in range(k)], Matrix(), MATS["farhill"], True)
    for i in range(34):
        j, u = rnd.uniform(.12, .95), rnd.uniform(.05, .95)
        if .30 < u < .56 and j > .60:
            continue
        x, z = 34 + 62 * j, -34 * j - 6 + 70 * (u - .5)
        block(x, z, rnd.uniform(5, 8), rnd.uniform(5, 8), rnd.uniform(4, 9), rnd.uniform(-8, 8), .10, "farhill", y=H(u, j) - 1)
    x, z, y = 80, -36.5, 15.5
    block(x, z, 14, 26, 15, 0, .22, "limedark", y=y), block(x - 4, z - 2, 10, 9, 23, 0, .16, "limedark", y=y), block(x + 2, z + 15, 10, 12, 10, 0, .16, "limedark", y=y)
    C = at(x - 9.4, z - 2, y + 19.5, -90 - 25)
    for a, b in ((.75, 2.6), (2.6, .75)):
        box(C, (-a, -.3, -b), (a, .3, b), MATS["redcross"])
    lamp("POINT", C @ Vector((0, -3.5, 0)), 5000, (1, .05, .03), 1)


def plaza_floor(x, z):
    if abs(x) > 5.32 or z > -5.0:
        return 0.0
    return .9 if z < -6.5 else (-5.0 - z) / 1.5 * .9


I.ROOMS["plaza"] = room_plaza
I.WEATHER["plaza"] = dict(dust=.05, grime=.62, fade=.18)
I.CAMERAS.update({"plaza1": ((-11.79, .94, 10.75), (2.0, 6.2, -6.27), 18), "plaza2": ((2.2, 5.1, -5.9), (-6.6, -.4, 2.4), 24), "plaza3": ((-2.9, 1.5, 9.2), (10.5, 2.7, -.6), 22)})
I.WALK["plaza"] = [[-13, -6.5, 13, 10], [-5, -9.8, 5, -6.5]]
I.FLOOR_Y["plaza"] = plaza_floor
grade.LOOKS["plaza"] = dict(target=.17, fog=.012, sat=1.05, black=.012, warm=1.1)


# ---------------------------------------------------------------- tram hill
def rise(z):
    return min(2.4, max(0.0, (12.5 - z) * .09))


SLOPE = math.degrees(math.atan(.09))
on_hill = lambda x, z, y=0.0, rot=0.0: at(x, z, (12.5 - z) * .09 + y) @ RX(SLOPE) @ RZ(rot)


def plan(M, pts, z0, z1, mat, bevel=0.0):
    n = len(pts)
    o = mesh("plan", [(x, y, z) for z in (z0, z1) for x, y in pts], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], M, MATS[mat])
    if bevel:
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments = bevel, 2
    return o


def tram(M):
    """Number 7: a wooden-bodied hill tram, front towards local -y, 8.6 m long; lights still on."""
    K.V  # noqa: B018
    W, L_ = 1.16, 4.3
    shell = lambda g=0.0: [(-W - g, -L_ + .75), (-.72 - g, -L_ + .16 - g), (0, -L_ - g), (.72 + g, -L_ + .16 - g), (W + g, -L_ + .75), (W + g, L_ - .75), (.72 + g, L_ - .16 + g), (0, L_ + g), (-.72 - g, L_ - .16 + g), (-W - g, L_ - .75)]
    P = lambda *p: M @ Vector(p)
    plan(M, shell(-.02), .52, .78, "iron"), plan(M, shell(.02), .74, .84, "tramcream", .01)
    side = lambda x0, x1, y0, y1, z0, z1, mat, b=.006: box(M, (min(x0, x1), y0, z0), (max(x0, x1), y1, z1), MATS[mat], b)
    ends = shell()
    panels = [(ends[i], ends[(i + 1) % 10]) for i in range(10)]
    for k, (a, b) in enumerate(panels):                                    # skirt, belt, letter board along every face
        a, b = Vector((*a, 0)), Vector((*b, 0))
        d = b - a
        F = M @ T(a) @ RZ(math.degrees(math.atan2(d.y, d.x)))
        ln = d.length
        door = k == 9 and False
        box(F, (0, 0, .80), (ln, .05, 1.42), MATS["tramgreen"], .004), box(F, (-.005, -.018, 1.42), (ln + .005, .06, 1.49), MATS["tramcream"], .008), box(F, (-.005, -.012, .84), (ln + .005, .05, .90), MATS["tramcream"], .006)
        box(F, (0, 0, 2.42), (ln, .05, 2.80), MATS["tramcream"], .004), box(F, (-.01, -.02, 2.80), (ln + .01, .08, 2.86), MATS["tramgreen"], .01), box(F, (0, -.006, 1.02), (ln, .0, 1.04), MATS["gilt"])
        n = max(1, round(ln / .92))
        for i in range(n + 1):
            x = i * ln / n
            box(F, (max(0, x - .045), -.006, 1.46), (min(ln, x + .045), .05, 2.44), MATS["tramgreen"], .006)
        box(F, (0, -.002, 2.12), (ln, .04, 2.15), MATS["tramgreen"])
        for i in range(n):
            x0, x1 = i * ln / n + .045, (i + 1) * ln / n - .045
            pried = k == 9 and i == 6
            if pried or rnd.random() < .10:
                continue
            quad(F @ T(((x0 + x1) / 2, .022, 1.95)), x1 - x0, .95, "tramglass")
    side(-W - .03, -W + .06, 2.55, 3.45, .60, 2.42, "black", 0), box(M @ T((-W - .02, 2.50, 0)) @ RZ(-70), (0, -.03, .62), (.44, .01, 2.40), MATS["tramgreen"], .01), box(M @ T((-W - .02, 3.50, 0)) @ RZ(20) @ RY(4), (0, -.03, .62), (.05, .42, 2.36), MATS["tramgreen"], .01)
    K.V
    kit.loft(M, [(-L_ - .06, [(0, 2.82), (.55, 2.84), (.60, 2.88), (.40, 2.95), (0, 2.98)]), (-L_ + .7, [(0, 2.82), (1.22, 2.84), (1.26, 2.90), (.85, 3.06), (0, 3.12)]), (L_ - .7, [(0, 2.82), (1.22, 2.84), (1.26, 2.90), (.85, 3.06), (0, 3.12)]), (L_ + .06, [(0, 2.82), (.55, 2.84), (.60, 2.88), (.40, 2.95), (0, 2.98)])], MATS["tramroof"], 1)
    box(M, (-.55, -3.0, 3.05), (.55, 3.0, 3.34), MATS["tramcream"], .03), box(M, (-.66, -3.1, 3.34), (.66, 3.1, 3.42), MATS["tramroof"], .03)
    for i in range(7):
        for s in (-1, 1):
            box(M, (s * .545, -2.8 + i * .8, 3.12), (s * .56, -2.25 + i * .8, 3.28), MATS["tramlight" if i % 3 else "black"])
    # inside: benches, poles, straps, lamps
    box(M, (-W + .05, -L_ + .5, .84), (W - .05, L_ - .5, .88), MATS["shopfloor"]), box(M, (-W + .05, -L_ + .5, 2.78), (W - .05, L_ - .5, 2.80), MATS["tramcream"])
    for s in (-1, 1):
        for i in range(7):
            y = -2.6 + i * .8
            box(M, (s * .42, y, 1.22), (s * (W - .08), y + .42, 1.28), MATS["bench"], .01), box(M, (s * .42, y + .40, 1.28), (s * (W - .08), y + .46, 1.78), MATS["bench"], .01)
        tube([P(s * .36, -3.2, 2.62), P(s * .36, 3.2, 2.62)], .014, MATS["brass"])
        for i in range(9):
            tube([P(s * .36, -2.9 + i * .72, 2.62), P(s * .36, -2.9 + i * .72, 2.36)], .008, MATS["bench"])
        for y in (-3.1, 0, 3.1):
            tube([P(s * .36, y, .88), P(s * .36, y, 2.78)], .016, MATS["brass"])
    for y in (-2.4, -.8, .8, 2.4):
        box(M, (-.14, y - .3, 2.72), (.14, y + .3, 2.775), MATS["tramlight"])
    for y in (-2.2, 0, 2.2):
        lamp("AREA", P(0, y, 2.68), 85, (.80, .92, 1), 1.0, aim=P(0, y, 0))
        for s in (-1, 1):
            lamp("SPOT", P(s * .3, y, 2.55), 190, (.80, .92, 1), .25, aim=P(s * 3.4, y, .3), angle=95, blend=.8)
    # controller with a glove left on it, fare box, headlamp, route number, trolley pole
    cylinder(M @ T((.30, -3.45, .88)), .13, .95, MATS["bronze"], n=20), tube([P(.30, -3.45, 1.86), P(.30, -3.45, 1.92), P(.12, -3.60, 1.94)], .016, MATS["brass"]), box(M @ T((.12, -3.60, 1.96)) @ RZ(30), (-.05, -.06, -.03), (.05, .06, .04), MATS["bakelite"], .02)
    box(M, (-.62, -3.2, .88), (-.36, -2.95, 1.75), MATS["steel"], .02), quad(M @ T((-.49, -3.215, 1.55)), .24, .16, "lower_nofare")
    cylinder(M @ T((0, -L_ - .02, 1.12)) @ RX(90), .15, .08, MATS["brass"], n=28), cylinder(M @ T((0, -L_ - .10, 1.12)) @ RX(90), .125, .02, MATS["headlight"], n=28), lamp("SPOT", P(0, -L_ - .2, 1.12), 300, (1, .88, .66), .06, aim=P(.1, -L_ - 6, .0), angle=70, blend=.6)
    for s, y in ((-1, -L_ - .02), (1, L_ + .02)):
        F = M @ T((0, y, 2.62)) @ RZ(0 if s < 0 else 180)
        box(F, (-.40, -.10, -.16), (.40, .05, .17), MATS["iron"], .02), quad(F @ T((0, -.103, 0)), .74, .28, "lower_route")
    for s in (-1, 1):                                                      # names on the flanks
        text(M @ T((s * (W + .012), .2, 1.20)) @ RZ(90 * s), "HOLLIN BAY STREET RAILWAY", .20, MATS["gilt"], depth=.003), text(M @ T((s * (W + .012), -3.0 * 1, 1.20)) @ RZ(90 * s), "7", .34, MATS["gilt"], depth=.003)
    for y in (-2.2, 2.2):
        box(M, (-.85, y - .9, .25), (.85, y + .9, .55), MATS["iron"], .03)
        for s in (-1, 1):
            for q in (-.55, .55):
                cylinder(M @ T((s * .62, y + q, .22)) @ RY(90 * s), .30, .10, MATS["railsteel"], n=32)
    box(M @ T((0, -L_ - .05, .30)) @ RX(24), (-.8, -.35, -.02), (.8, .05, .02), MATS["iron"], .01)
    for i in range(9):
        tube([P(-.75 + i * .19, -L_ + .05, .48), P(-.75 + i * .19, -L_ - .42, .12)], .012, MATS["iron"])
    tube([P(0, .6, 3.42), P(.9, 3.4, 5.4)], .022, MATS["iron"]), cylinder(M @ T((0, .6, 3.40)), .2, .10, MATS["iron"], n=20)


def oldtown():
    """Looking down from the hill: roofs stepping to the water, the blown-up waterfront viaduct, the bay, a ferry with its lights on."""
    r = random.Random(4)
    box(at(0, 60, -9.5) @ RX(10.5), (-90, -26, -1), (90, 47, 0), MATS["night2"])
    for row, z in enumerate((22, 31, 40, 49, 58, 66)):
        for i in range(-6, 7):
            if i == 0 and row < 5:
                continue
            x = i * 9.6 + (1.0 if i > 0 else -1.0) + r.uniform(-.6, .6)
            y = -1.2 - (z - 14) * .19
            h = r.uniform(4.5, 8.5) - .5 * row
            block(x, z, r.uniform(7.4, 8.8), 6.8, h, r.uniform(-2, 2), .15, r.choice(("brickC", "limedark", "limedark")), y=y, step=(1.4, 2.5))
            if r.random() < .5:
                B = at(x + r.uniform(-2, 2), z + r.uniform(-1.5, 1.5), y + h)
                cylinder(B, .9, 1.7, MATS["bench"], n=14), cylinder(B @ T((0, 0, 1.7)), .98, .7, MATS["iron"], .05, 14)
    for z in (20, 29, 38, 47):                                             # lamps down the street, one block after another
        lamp_post(-5.0 if z % 2 else 5.0, z, -1.0 - (z - 14) * .19, True, 420, 1)
    # viaduct: two decks on portal frames; three bays lie in the road
    zv, yv = 78, -13.2
    for i in range(-9, 10):
        x = i * 9.0
        down = i in (0, 1, 2)
        for dz in (-3.4, 3.4):
            box(at(x, zv + dz, yv), (-.6, -.6, 0), (.6, .6, 9.6 if not down else r.uniform(2.5, 7)), MATS["concgrey"], .04)
        if not down:
            for y in (4.8, 9.6):
                box(at(x, zv, yv + y), (-.7, -4.4, -.9), (.7, 4.4, 0), MATS["concgrey"], .04)
        if i < 9 and i not in (-1, 0, 1, 2):
            for y in (4.8, 9.6):
                box(at(x + 4.5, zv, yv + y), (-4.6, -4.8, 0), (4.6, 4.8, .5), MATS["concgrey"], .04)
                for s in (-1, 1):
                    box(at(x + 4.5, zv, yv + y), (-4.6, s * 4.7 - .1, .5), (4.6, s * 4.7 + .1, 1.3), MATS["concgrey"], .02)
    for x, y, a, b in ((-4.6, 3.4, 26, 3), (-3.6, 7.2, 34, -4), (4.2, .8, -5, 9), (11, 1.4, 11, -7), (22.0, 3.6, -27, 4), (21.2, 7.4, -33, -3)):
        box(at(x, zv + b * .2, yv + y) @ RY(a) @ RX(b), (-4.4, -4.6, 0), (4.4, 4.6, .5), MATS["concgrey"], .06)
        for k in range(6):
            q = at(x, zv, yv + y) @ RY(a) @ RX(b)
            tube([q @ Vector((4.3, -4 + k * 1.6, .2)), q @ Vector((5.3 + r.uniform(-.3, .3), -4 + k * 1.6, .1 - r.uniform(0, .8)))], .05, MATS["rust"])
    for x, z, e in ((3, 74, 9000), (17, 82, 7000), (-32, 70, 3500)):
        L("POINT", x, yv + 3.2, z, e, (1, .34, .09), 1.5), kit.flames(at(x, z, yv + 1.2).translation, 3.0, 4.2, 6, 900)
    # piers, water, far shore, ferry
    box(at(0, 240), (-400, -240, yv - 1.4), (400, 150, yv - 1.3), MATS["waterflood"])
    for x in (-34, 8, 44):
        box(at(x, 98), (-5, -13, yv - 1), (5, 13, yv + .6), MATS["night2"]), block(x, 96, 8, 20, 4.5, 0, .05, "limedark", y=yv + .6)
    kit.lamp("POINT", at(8, 88, yv + 9).translation, 2600, (.55, .75, 1), .6)
    F = at(15, 175, yv - 1, 14)
    box(F, (-19, -4, 0), (19, 4, 4), MATS["limedark"]), box(F, (-16, -3.5, 4), (15, 3.5, 8), MATS["whitepaint"]), box(F, (-8, -2.5, 8), (4, 2.5, 10.5), MATS["whitepaint"]), cylinder(F @ T((-3, 0, 10.5)), 1.3, 3.5, MATS["enamelred"], n=16)
    for y, n, x0 in ((5.4, 22, -15.2), (2.2, 14, -14), (8.9, 8, -7.4)):
        for i in range(n):
            box(F, (x0 + i * 1.38, -4.05 if y < 4 else -3.56 if y < 8 else -2.56, y), (x0 + .85 + i * 1.38, -3.4 if y > 4 else -3.9, y + 1.1), MATS["ferrywin"])
    lamp("POINT", F @ Vector((0, -12, 9)), 24000, (1, .80, .52), 2)
    m, n = new_mat("skyglow")                                               # low cloud lit from under by the fires
    s = n.new("ShaderNodeSeparateXYZ", {0: n.new("ShaderNodeTexCoord").outputs["UV"]}).outputs
    c = n.noise(n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeTexCoord").outputs["UV"], 1: (9, 3.2, 1)}, operation="MULTIPLY").outputs[0], 1.6, 6)
    e = n.math("MULTIPLY", n.ramp(s[1], .75, .0), n.math("ADD", .25, n.math("MULTIPLY", c, 1.1)))
    n.surface(n.new("ShaderNodeEmission", {"Color": n.mix(n.ramp(s[1], .0, .4), (.30, .13, .06, 1), (.045, .065, .11, 1)), "Strength": n.math("MULTIPLY", e, .55)}))
    o = quad(at(0, 380, 40, 180) @ T((0, 0, 0)), 900, 120, "skyglow") if False else quad(at(0, 380, 42) , 900, 120, "skyglow")
    o.visible_diffuse = o.visible_shadow = False


def bride(M):
    """Dressmaker's dummy in an unfinished wedding dress."""
    lathe(M, [(.20, 0), (.19, .03), (.03, .06), (.022, .75)], MATS["mahogany"], 20)
    n, k = 64, 14
    prof = [(.62, .10), (.60, .16), (.50, .40), (.38, .68), (.24, .92), (.135, 1.05), (.135, 1.10), (.175, 1.22), (.19, 1.32), (.175, 1.42), (.14, 1.50), (.06, 1.55), (.05, 1.63), (0, 1.66)]
    v = [(r * (1 + .10 * math.sin(i * 6.2832 / n * 13) * max(0, 1 - z / 1.0)) * math.cos(6.2832 * i / n), .72 * r * (1 + .10 * math.sin(i * 6.2832 / n * 13) * max(0, 1 - z / 1.0)) * math.sin(6.2832 * i / n), z) for r, z in prof for i in range(n)]
    mesh("dress", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], M, MATS["bridal"], True)


def room_tramhill():
    import rooms_bw_city as BW
    street_materials(), BW.side_mats(), plain("signred", (1, .10, .05), .4, emit=3.2)
    plain("opalbig", (1, .60, .26), .4, emit=5.0), plain("tramgreen", (.018, .075, .045), .28, coat=.6), plain("tramcream", (.42, .36, .24), .35, coat=.4), plain("tramroof", (.06, .062, .06), .6), plain("ferrywin", (1, .82, .55), .4, emit=9), plain("bridal", (.62, .60, .55), .8)
    m, n = new_mat("tramglass")
    n.surface(n.new("ShaderNodeMixShader", {0: n.math("ADD", .12, n.math("MULTIPLY", n.ramp(n.noise(n.new("ShaderNodeNewGeometry").outputs["Position"], 3, 6), .42, .72), .45)), 1: n.new("ShaderNodeBsdfTransparent", {"Color": (.82, .88, .86, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfPrincipled", {"Base Color": (.10, .11, .10, 1), "Roughness": .15}).outputs[0]}))
    art("nofare", lambda im, d: (line(d, 150, 65, "NO FARE", font("type", 56)), line(d, 150, 135, "TONIGHT", font("type", 56))), (300, 200), rough=.9, dirt=.1)
    art("route", lambda im, d: (im.paste("#0a0a0a", (0, 0, 740, 280)), line(d, 90, 140, "7", font("sans", 210), "#ffd98a"), line(d, 445, 140, "FOUNDERS SQ", font("sans", 72), "#ffd98a")), (740, 280), rough=.4, emit=1.2)
    art("notice", lambda im, d: (line(d, 250, 60, "EVACUATION", font("sans", 62), "#8c1712"), line(d, 250, 150, "PROCEED TO", font("sans", 44)), line(d, 250, 210, "FOUNDERS ARCADE", font("sans", 44)), line(d, 250, 330, "TO REGISTER", font("sans", 60)), d.line((60, 334, 440, 322), fill="#8c1712", width=9), line(d, 255, 430, "stand in line", font("type", 62), "#8c1712")), (500, 520), rough=.9, dirt=.2)
    # ground: the whole hill is one tilted plane, with the cross street cut through the blocks
    G = on_hill(0, 12.5)
    box(G, (-60, -40, -.4), (60, 26.7, 0), MATS["settsroad"]), box(at(4, -34), (-50, -12, 1.9), (50, 20, 2.39), MATS["setts"])
    cl = lambda z: (12.5 - z) / math.cos(math.radians(SLOPE))
    for s in (-1, 1):                                                      # pavements stop at the corners
        for z0, z1 in ((12.5, -5.2), (-11.0, -14.6)) if s < 0 else ((12.5, .9), (-3.4, -5.2), (-11.0, -14.6)):
            box(G, (min(s * 3.75, s * 5.0), cl(z0) - (12 if z0 > 12 else 0), 0), (max(s * 3.75, s * 5.0), cl(z1), .035), MATS["pavement"], .01), box(G, (s * 3.75 - .09, cl(z0) - (12 if z0 > 12 else 0), 0), (s * 3.75 + .09, cl(z1), .05), MATS["stone"], .015)
    for x in (-.72, .72):
        box(G, (x - .06, -40, 0), (x + .06, 26.7, .004), MATS["black"]), box(G, (x - .035, -40, 0), (x + .035, 26.7, .010), MATS["railsteel"])
    for x in (-3.0, 3.0):
        for i in range(8):
            for z in (-5.35, -10.9):
                pass
    for i in range(9):                                                     # crossings on both sides of the junction
        for z in (-4.6, -11.6):
            q = on_hill(-3.2 + i * .8, z, .012)
            quad(q @ RX(-90), .42, 1.3, "roadpaint")
    # blocks along the hill, each house a step higher than the last
    W_ = lambda z, n: at(-4.8, z, rise(z) + .27 * n / 2, 90)
    E_ = lambda z, n: at(4.8, z, rise(z + 3 * n) + .27 * n / 2, -90)
    Fg = W_(12.5, 2)
    kit.building(Fg, 2, 3, MATS["brickA"], MATS["stone"], .10), K.D.facade_dressing(Fg, 2, 3)
    Q = at(-4.8, 10.45, rise(10.45), 90)                                    # car park exit: concrete portal, iron leaves standing open
    box(Q, (-2.05, -.04, -.6), (-1.25, .5, 3.7), MATS["concgrey"], .015), box(Q, (1.25, -.04, -.2), (3.95, .5, 3.7), MATS["concgrey"], .015), box(Q, (-1.3, -.06, 2.7), (1.3, .5, 3.75), MATS["concgrey"], .015), box(Q, (-1.3, 3.5, -.6), (1.3, 3.6, 3), MATS["hole"]), quad(Q @ T((0, -.08, 3.2)), 2.0, .56, "sg_parking")
    for s in (-1, 1):
        box(Q, (s * 1.28 - .03, .1, -.5), (s * 1.28 + .03, 3.5, 2.75), MATS["concgrey"])
    lamp("POINT", Q @ Vector((0, 1.6, 2.3)), 30, (.8, 1, .85), .1)
    RC.bars(Q @ T((-1.22, -.05, .02)), 0, 2.44, 2.55)                        # shut and locked: nobody gets out that way
    ch = Q @ T((-1.10, -.08, 0))
    c = ch @ Vector((1.12, -.03, 1.25))
    bigchain([(c.x, c.z, -c.y), (c.x + .03, c.z - .62, -c.y + .02)], .020), bigchain([(c.x, c.z, -c.y), (c.x - .04, c.z - .38, -c.y - .05)], .020)
    frontage(W_(6.5, 2), 2, 4, "brickC", ((0, 6, "NORTHWAY CAMERA", "shutter", "shelves", None, None),), .12)
    frontage(W_(.5, 2), 2, 3, "brickB" if "brickB" in MATS else "brickA", ((0, 6, "奥西尼洋服", "broken", "shelves", ("awningG", "awningW"), None),), .10)
    T_ = W_(.5, 2)
    bride(T_ @ T((1.75, .75, .16)) @ RZ(12)), lamp("SPOT", T_ @ Vector((1.7, 1.6, 2.8)), 260, (1, .76, .48), .1, aim=T_ @ Vector((1.75, .6, .9)), angle=75, blend=.7), put("wooden_table_02", T_ @ T((3.3, 2.6, .16)), s=1.0), A.glass_bits(-4.2, -1.2, 220, .4, rise(-1.2) + .03)
    frontage(W_(-11.0, 2), 2, 3, "brickC", ((0, 6, "广场报摊", "lit", "shelves", None, None),), .14)
    frontage(E_(6.6, 2), 2, 3, "brickC", ((0, 6, "海湾洗衣", "lit", "shelves", None, ("WASH", MATS["neoncyan"], (.1, .8, 1))),), .14)
    frontage(E_(.6, 2), 2, 4, "brickA", ((0, 6, "拓荒五金", "shutter", "shelves", None, None),), .10)
    BW.mall_dock(E_(-17, 2))                                               # the arcade's goods entrance, where this street ends
    # what the hill runs down into, after the 1921 atlas sheet 45: a wood yard, a gas works with its foundry, a haulage yard
    for dx, name, col in ((-13.4, "木料场", "signW"), (-15.6, "煤气厂", "signG"), (-17.8, "铸造厂", "signW"), (-20.0, "货运场", "signG")):
        G = W_(dx, 2)
        box(G, (0, -.12, 3.05), (3.6, .22, 3.78), MATS["signboard"], .02)
        text(G @ T((1.8, -.15, 3.42)), name, .44, MATS["gilt"])
        lamp("SPOT", G @ Vector((1.8, -.95, 4.25)), 60, (1, .80, .52), .09, aim=G @ Vector((1.8, 0, 3.4)), angle=70, blend=.6)
    for x, a in ((-3.6, 4), (-1.5, -5), (.6, 3), (2.7, -4)):
        kit.place("concrete_road_barrier", at(x, -14.9, 2.4, a), ["concrete_road_barrier_LOD0"])
    K.D.sawhorse(at(-1.0, -14.5, 2.4, 6))
    box(at(6.8, -4.35, 1.2), (-2.0, -1.1, -1), (6, 1.1, 10.5), MATS["brickC"]), box(at(4.78, -4.35, 1.2), (-.03, -1.12, -1), (.05, 1.12, .6), MATS["stone"], .01), quad(at(4.74, -4.3, 3.3, -90), 1.5, 2.0, "sg_volt")
    # dead-end court between the houses: washing, a family that waited behind it
    y0 = rise(-1.3)
    box(at(11.2, -1.3), (-2.4, -4, -1), (3, 4, 11), MATS["brickC"]), box(at(8.0, -.05 - 1.3), (-3.2, -2.0, y0 - .30), (3.2, 2.0, y0 - .02), MATS["setts"]) if False else box(at(11.2, -1.3), (-2.45, -1.95, 0), (-2.38, 1.95, y0 + .5), MATS["stone"], .01)
    kit.fire_escape(at(8.78, -2.2, y0 - 1.2, -90) @ T((1.2, 0, 0)), 3.2, 2), box(at(8.72, .0, y0, -90), (-.5, -.05, 0), (.5, .02, 2.1), MATS["rustpaint"], .01)
    for a, b, h in (((4.9, .35), (8.7, -.3), 3.3), ((4.9, -1.15), (8.7, -1.35), 2.75), ((4.9, -.6), (8.7, .2), 5.4)):
        tube([at(a[0], a[1], y0 + h).translation, at(b[0], b[1], y0 + h).translation], .006, MATS["paper"], sag=.10)
    for x, z, w, hh, r_, m_ in ((7.55, -1.29, 1.7, 1.55, 3, "sheet"), (6.05, -1.20, .95, 1.3, 3, "linen"), (6.9, .02, .8, .9, 10, "clothB")):
        I.curtain(at(x, z, y0 + (2.62 if z < -1 else 3.12), -r_), w, -hh, 0, m_, 5, .035)
    A.corpse("sit_man", 8.15, -2.2, -40, y0 - .02), A.corpse("sit_woman", 7.35, -2.72, 10, y0 + .03), put("wicker_basket_01", (7.0, -1.95, y0 + .02, 30)), put("medical_box", (6.65, -2.35, y0 + .03, 20), s=.7), A.garment(7.7, -1.9, "clothB", 20, y0 + .02, 1.7)
    put("wooden_lantern_01", (7.75, -2.05, y0, 20), s=.9), L("POINT", 7.75, y0 + .35, -2.0, 60, (1, .58, .24), .06), put("wooden_crate_01", (7.95, -.25, y0 - .05, 12), s=.9), put("trashbag", (8.2, .3, y0 - .1)), put("wooden_crate_02", (5.4, -2.95, y0 + .06, 4), s=.7), put("metal_trash_can", (5.1, .25, y0 - .1), s=.95)
    # the tram, off the rails and stopped by the hill
    tram(on_hill(.9, -1.5, .02, 24) @ RY(-3.0))
    for i in range(5):                                                     # torn-up setts along its path
        A.debris if False else I.debris(-1.0 + i * .2 - 1.0, -7.4 + i * .5, rise(-7.4 + i * .5), 60, .35, "stone", .07)
    A.glass_bits(-1.0, .8, 200, .6, rise(.8)), A.glass_bits(2.9, 3.4, 160, .5, rise(3.4))
    # what else is standing about
    def car(x, z, a, mat, y=0.0, **k):
        K.car(on_hill(x, z, y, a), MATS[mat], **k)
    car(-2.95, 6.6, 6, "cartan", lights=False), car(3.1, 8.7, 192, "carred", lights=True), car(-2.9, 2.6, 2, "policepaint", lights=False) if False else None
    kit.place("covered_car", on_hill(2.9, -13.6 - 1.5, 0, 88)) if False else None
    # south: the road down is stopped by a pile-up
    car(-1.0, 16.6, 74, "cartan", lights=False), car(2.6, 15.6, 118, "char", burnt=True, lights=False), car(1.2, 19.0, 96, "carred"), kit.flames(on_hill(2.6, 15.6, .8).translation, 1.4, 1.8, 6, 650), K.V.bus(on_hill(-1.2, 21.5, 0, 9))
    # west arm of the junction: a truck jack-knifed into a delivery van; east arm: police line, burning car. Streets go on behind both
    box(on_hill(-7.2, -8.6, 0, 98), (-3.6, -1.15, .7), (2.6, 1.15, 3.3), MATS["whitepaint"], .04), text(on_hill(-6.05, -8.4, 2.1, 98 - 90) if False else on_hill(-6.03, -8.75, 2.2, 98), "COLD HARBOR FISH", .5, MATS["policeblue"], depth=.01), box(on_hill(-6.7, -4.95 - .3, 0, 130), (-1.1, -1.05, .5), (1.1, 1.05, 2.4), MATS["enamelred"], .12), box(on_hill(-6.7, -5.25, 0, 130), (-1.12, -.95, 1.45), (1.12, .95, 2.15), MATS["carglass"], .05), car(-6.4, -11.4, 60, "cartan", lights=False)
    for q in (-2.6, 1.6):
        for s in (-1, 1):
            cylinder(on_hill(-7.2, -8.6, .48, 98) @ T((q, s * .95, 0)) @ RX(90 * s), .48, .26, MATS["rubber"], n=28)
    car(7.6, -8.4, 20, "char", burnt=True, lights=False), kit.flames(on_hill(7.6, -8.4, .8).translation, 1.4, 2.0, 7, 900), flat(7.6, -8.4, rise(-8.4) + .05, 6, 5, "soot"), car(10.6, -7.0, 84, "policepaint", police=True)
    for z in (-6.2, -8.1, -10.0):
        kit.place("concrete_road_barrier", on_hill(5.3, z, 0, 90 + rnd.uniform(-6, 6)), ["concrete_road_barrier_LOD0"])
    K.D.sawhorse(on_hill(4.9, -5.3, 0, 60)), quad(on_hill(5.02, -8.1, 1.15, -90), 1.1, .78, "sg_quarantine")
    for x, z, w, d, h in ((-14, -1.6, 9, 7.2, 12), (-14, -15, 9, 7.4, 10), (-25, -1.6, 10, 7.2, 15), (-25, -15, 10, 7.4, 13), (-37, -8, 10, 18, 17), (17, -1.8, 9, 7.0, 10), (17, -15, 9, 7.6, 12), (29, -1.8, 11, 7, 14), (29, -15, 11, 7.6, 16), (42, -8, 10, 18, 19), (-14, 8, 8, 9, 11), (16, 8, 9, 9, 10)):
        block(x, z, w, d, h, 0, .16, "brickC" if (x + z) % 2 > 1 else "limedark", y=rise(z))
    for x in (-12, -21, 13, 24):
        lamp_post(x, -5.4 if x % 2 else -11, 1.8, True, 900, 1)
    # the square at the top, and the clock
    customs(at(9, -28.9, 2.4), False), BW.station_roof(at(9, -28.9, 2.4)), block(-12, -26, 10, 9, 13, 0, .14, "brickC", y=2.4), block(27, -27, 9, 9, 15, 0, .14, "limedark", y=2.4), lamp("SPOT", at(-3, -21, 5).translation, 7000, (1, .84, .62), .2, aim=at(9, -29, 9).translation, angle=70, blend=.8)
    # lamps, wires, street furniture
    lamp_post(4.25, -11.4, rise(-11.4), True, 620, 1), lamp_post(-4.3, -4.9, rise(-4.9), False, 0, 1), lamp_post(-4.25, 3.6, rise(3.6), True, 620, 1), lamp_post(4.25, 11.8, rise(11.8), True, 420, 1)
    lamp_post(-4.3, -11.5, rise(-11.5), False, 0, 1), quad(on_hill(-4.24, -11.34, 1.55, 35), .42, .44, "lower_notice")
    for z, h in ((10, 6.2), (1, 7.2), (-5.4, 7.4), (-12, 7.6)):
        tube([at(-4.8, z, rise(z) + h).translation, at(4.8, z, rise(z) + h).translation], .010, MATS["black"], sag=.35)
    w = lambda z, y: (0, rise(z) + y, z)
    tube([at(0, z, rise(z) + 6.0).translation for z in (30, 10, 1, -4.0)], .012, MATS["black"]), tube([at(0, z, rise(z) + 6.1).translation for z in (-12, -20, -30)], .012, MATS["black"])
    wire([(0, rise(-12) + 6.1, -12), (1.4, rise(-11) + 4.6, -11.3), (3.4, rise(-11) + 3.9, -11.2), (4.2, rise(-11.4) + 4.0, -11.4), (4.0, rise(-11) + 2.4, -10.9), (3.55, rise(-10.6) + .9, -10.6), (3.0, rise(-10.2) + .06, -10.1), (2.1, rise(-9.9) + .03, -9.9)], .013)
    put("fire_hydrant", (4.3, 5.4, rise(5.4) + .03), only="fire_hydrant_aged"), K.D.mailbox(on_hill(-4.3, 4.6, .03, 90)), K.D.news_box(on_hill(4.35, 3.0, .03, -90), "mailblue", "HARBOR POST"), put("trashbag", (4.3, 1.4, rise(1.4) + .03)), put("trashbag", (-4.4, -3.6, rise(-3.6) + .03, 40)), K.D.street_sign(on_hill(-4.35, -11.9, 0, 0), "CANAL ST"), put("metal_trash_can", (4.35, 4.3, rise(4.3) + .03))
    A.corpse("prone_man", 2.6, 6.1, 40, rise(6.1), pool=1.2), A.corpse("sit_cop", -4.35, -9.9 + 6.0 - .6, 90, rise(-4.5) + .03, pool=.8), A.luggage(-3.0, -.4, 30, 5) if False else None, A.trace(-2.2, 4.2, "steps", .5, 190, rise(4.2) + .06)
    for x, z, a in ((-1.9, 9.0, 40), (-1.4, 8.3, 100), (1.6, 10.8, 10)):
        put("vintage_suitcase", (x, z, rise(z), a), only="suitcase_01")
    papers(1.4, 9.6, rise(9.6) + .03, 6, .4, ("newspaper", "doc3"))
    oldtown()
    # light: sodium lamps, the tram's cold white, fires; a cold wash from the clouds
    L("AREA", -3, 14, 2, 900, (.42, .56, .92), 11, (0, 0, 0)), L("AREA", 0, 12, -18, 700, (1, .62, .30), 6, (0, 1.5, -8)), L("SUN", 0, 30, 0, .07, MOON, .03, (-6, 0, -12))


I.ROOMS["tramhill"] = room_tramhill
I.WEATHER["tramhill"] = dict(dust=.04, grime=.70, fade=.18)
I.CAMERAS.update({"tramhill1": ((-3.63, 1.02, 13.37), (3.0, 4.1, -8.49), 22), "tramhill2": ((-3.2, 7.2, -17.4), (1.5, 1.9, 3.0), 28)})
I.WALK["tramhill"] = [[-4.8, -14, 4.8, 12.5], [4.8, -3.2, 8.6, .6]]
I.FLOOR_Y["tramhill"] = lambda x, z: rise(z)
grade.LOOKS["tramhill"] = dict(target=.17, fog=.010, sat=1.08, black=.012, warm=1.1)


# ---------------------------------------------------------------- the street that was buried in 1889
def buried_front(F, w, sign, kind, lit=0.0):
    """Shopfront of the drowned pavement: panelled riser, cast pilasters, gilt fascia, a dusty room behind the glass. F: left corner, room towards -y."""
    a, b, dw = .16, w - .16, .95
    for x in (0, w):
        box(F, (x - .15, -.13, 0), (x + .15, .15, 2.55), MATS["oldgreen"], .012), box(F, (x - .19, -.17, 0), (x + .19, .1, .30), MATS["oldgreen"], .012), box(F, (x - .10, -.145, .45), (x + .10, -.12, 2.15), MATS["oldgreen"], .006), box(F, (x - .20, -.19, 2.35), (x + .20, .1, 2.55), MATS["oldgreen"], .015)
    box(F, (-.15, -.10, 2.42), (w + .15, .2, 2.90), MATS["fascia"], .01), moulding(F, -.18, w + .18, 2.90, ((.05, .14), (.06, .22), (.04, .26)), "oldgreen"), text(F @ T((w / 2, -.115, 2.655)), sign, .27, MATS["gilt"], depth=.008)
    box(F, (a, -.03, 0), (b - dw, .12, .62), MATS["oldgreen"], .008)
    n = 3
    for i in range(n):
        x0, x1 = a + (b - dw - a) * i / n + .06, a + (b - dw - a) * (i + 1) / n - .06
        box(F, (x0, -.05, .12), (x1, -.02, .52), MATS["oldgreen"], .015)
    for i in range(3):
        x = a + (b - dw - a) * i / 2
        box(F, (x - .03, -.01, .62), (x + .03, .07, 2.42), MATS["oldgreen"], .006)
    box(F, (a, -.02, .60), (b - dw, .10, .66), MATS["oldgreen"], .008), box(F, (a, -.01, 1.96), (b, .07, 2.02), MATS["oldgreen"], .006), quad(F @ T(((a + b - dw) / 2, .03, 1.52)), b - dw - a, 1.8, "tramglass")
    D = F @ T((b - dw / 2, .10, 0))
    I.panel_leaf(D, dw - .06, 1.94, "oldgreen", ((.12, .70), (.86, 1.80)))
    I.knob(D @ T((0, .02, 0)), -.36, 1.0)
    box(F, (0, .15, -.05), (w, 2.7, 0), MATS["floorwood"]), box(F, (-.05, 2.6, 0), (w + .05, 2.7, 3.0), MATS["oldpaper"]), box(F, (-.05, .15, 0), (.02, 2.7, 3.0), MATS["oldpaper"]), box(F, (w - .02, .15, 0), (w + .05, 2.7, 3.0), MATS["oldpaper"]), box(F, (0, .15, 2.95), (w, 2.7, 3.0), MATS["oldpaper"])
    if lit:
        lamp("POINT", F @ Vector((w * .42, 1.3, 2.3)), lit, (1, .74, .44), .12)


def glass_lights(x0, x1, z0, z1, y, e=60, shade=None):
    """Panel of purple pavement prisms in an iron grid, street light behind; `shade` = (x, z) of a pair of soles standing on it."""
    nx, nz = round((x1 - x0) / .13), round((z1 - z0) / .13)
    v, f = [], []
    for i in range(nx):
        for j in range(nz):
            x, z = x0 + (i + .5) * (x1 - x0) / nx, z0 + (j + .5) * (z1 - z0) / nz
            if rnd.random() < .06 or shade and any(((x - shade[0] - dx) / .10) ** 2 + ((z - shade[1] - dz) / .22) ** 2 < 1 for dx, dz in ((-.13, 0), (.15, -.20))):
                continue
            k = len(v)
            v += [tuple(at(x + a, z + b, y - .02).translation) for a, b in ((-.048, -.048), (.048, -.048), (.048, .048), (-.048, .048))]
            f.append((k, k + 1, k + 2, k + 3))
    mesh("prisms", v, f, Matrix(), MATS["prism"]), box(at((x0 + x1) / 2, (z0 + z1) / 2, y), (-(x1 - x0) / 2 - .06, -(z1 - z0) / 2 - .06, -.015), ((x1 - x0) / 2 + .06, (z1 - z0) / 2 + .06, .1), MATS["iron"])
    o = L("AREA", (x0 + x1) / 2, y - .06, (z0 + z1) / 2, e, (.72, .46, 1), 1, ((x0 + x1) / 2, 0, (z0 + z1) / 2))
    o.data.shape, o.data.size, o.data.size_y = "RECTANGLE", x1 - x0, z1 - z0


def barber_pole(M, lit=True):
    """Glass cylinder with spiral stripes between brass caps, on a wall bracket."""
    m, n = new_mat("barber")
    s = n.new("ShaderNodeSeparateXYZ", {0: n.new("ShaderNodeTexCoord").outputs["Object"]}).outputs
    a = n.math("DIVIDE", n.math("ARCTAN2", s[1], s[0]), 2 * math.pi)
    q = n.math("FRACT", n.math("ADD", a, n.math("MULTIPLY", s[2], 2.6)))
    col = n.mix(n.math("LESS_THAN", q, .30), n.mix(n.math("LESS_THAN", n.math("ABSOLUTE", n.math("SUBTRACT", q, .65)), .12), (.95, .82, .62, 1), (.03, .08, .55, 1)), (.75, .015, .01, 1))
    n.surface(n.new("ShaderNodeEmission", {"Color": col, "Strength": 2.6 if lit else .05}))
    cylinder(M, .095, .72, MATS["barber"], n=32)
    for z, up in ((0, -1), (.72, 1)):
        lathe(M @ T((0, 0, z)) @ (RX(180) if up < 0 else Matrix()), [(.12, -.03), (.125, .02), (.10, .05), (.105, .09), (.07, .15), (.03, .18), (.035, .21), (0, .24)], MATS["brass"], 28)
    for z in (-.10, .82):
        tube([M @ Vector((0, 0, z)), M @ Vector((0, .30, z))], .016, MATS["iron"])
    if lit:
        lamp("POINT", M @ Vector((0, -.26, .36)), 34, (1, .62, .48), .12)


def barber_chair(M):
    lathe(M, [(.30, 0), (.30, .04), (.12, .08), (.07, .14), (.07, .42), (.12, .46), (0, .47)], MATS["steel"], 28)
    box(M, (-.27, -.27, .46), (.27, .27, .60), MATS["leatherred"], .05), box(M @ T((0, .24, .58)) @ RX(-14), (-.25, -.05, 0), (.25, .07, .72), MATS["leatherred"], .05), box(M @ T((0, .44, 1.30)) @ RX(-10), (-.12, -.05, 0), (.12, .05, .18), MATS["leatherred"], .04)
    for s in (-1, 1):
        box(M, (s * .31 - .045, -.25, .72), (s * .31 + .045, .26, .79), MATS["leatherred"], .02), tube([M @ Vector((s * .31, -.2, .72)), M @ Vector((s * .30, -.1, .50))], .02, MATS["steel"])
    box(M @ T((0, -.52, .22)) @ RX(28), (-.18, -.14, -.02), (.18, .14, .01), MATS["steel"], .01)


def room_under():
    K.materials(), K.road_materials(), RC.extras()
    setts("setts", .24, .12, .75, (.13, .11, .095)), bronze("bronze"), polished("oldgreen", "peeling_painted_wall", 1.6, (.16, .24, .18), (.35, .7), .2), polished("fascia", "dark_wood", 1.2, (.10, .10, .11), (.3, .6), .2), plain("gilt", (.62, .42, .12), .35, .9), polished("leatherred", "leather_red_02", .7, (.62, .30, .26), (.25, .55), .3), textured("oldpaper", "decrepit_wallpaper", 1.8, (.55, .47, .36)), textured("oldbrick", "red_brick_03", 1.5, (.46, .36, .30)), textured("oldvault", "worn_brick_wall", 1.6, (.40, .33, .28))
    plain("prism", (.50, .26, .95), .3, emit=1.9), plain("workbulb", (1, .74, .42), .4, emit=22), polished("board", "rough_wood", 1.0, (.55, .46, .36), (.35, .75), 0)
    m, n = new_mat("tramglass")
    n.surface(n.new("ShaderNodeMixShader", {0: n.math("ADD", .10, n.math("MULTIPLY", n.ramp(n.noise(n.new("ShaderNodeNewGeometry").outputs["Position"], 3, 6), .42, .72), .5)), 1: n.new("ShaderNodeBsdfTransparent", {"Color": (.80, .84, .80, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfPrincipled", {"Base Color": (.09, .085, .07, 1), "Roughness": .15}).outputs[0]}))
    art("tour", lambda im, d: (im.paste("#22352c", (0, 0, 520, 700)), d.rectangle((14, 14, 506, 686), outline="#c9b57c", width=5), line(d, 260, 80, "THE BURIED CITY", font("sans", 50), "#e4d7ac"), line(d, 260, 150, "WALKING TOUR", font("sans", 40), "#e4d7ac"), line(d, 260, 260, "AFTER THE FIRE OF 1889", font("sans", 32), "#e4d7ac"), line(d, 260, 305, "THE STREETS WERE RAISED", font("sans", 32), "#e4d7ac"), line(d, 260, 350, "BY ONE FULL STOREY", font("sans", 32), "#e4d7ac"), line(d, 260, 480, "STAY WITH YOUR GUIDE", font("sans", 36), "#e4d7ac"), line(d, 260, 530, "KEEP OUT OF THE SHOPS", font("sans", 36), "#e4d7ac"), line(d, 260, 630, "TUESDAYS CLOSED", font("sans", 34), "#d8a13a")), (520, 700), rough=.5, dirt=.35)
    H = 3.35
    floor_ = box(at(0, 0), (-8.4, -5.6, -.2), (8.4, 2.0, 0), MATS["setts"])
    box(at(0, 0), (-8.6, -5.8, H), (8.6, 5, H + .3), MATS["hole"])
    # north: the shops
    N = at(-8.0, -1.85)
    buried_front(N @ T((2.2, 0, 0)), 3.7, "TONSORIAL PARLOR", "barber", 70), buried_front(N @ T((6.35, 0, 0)), 3.9, "LOANS & PLEDGES", "pawn", 16), buried_front(N @ T((10.7, 0, 0)), 3.2, "DR. PELL, DENTIST", "dentist", 0)
    for x0, x1 in ((-.4, 2.0), (6.05, 6.2), (10.4, 10.55), (14.05, 16.6)):
        box(N, (x0, -.02, 0), (x1, .3, H), MATS["oldbrick"])
    box(N, (-.4, .0, 2.98), (16.6, .3, H), MATS["oldbrick"])
    B = N @ T((2.2, 0, 0))                                                 # barber: two chairs before a long mirror, bottles, a coat still hanging
    barber_chair(B @ T((.95, 1.35, 0)) @ RZ(0) @ RZ(168)), barber_chair(B @ T((2.15, 1.45, 0)) @ RZ(190))
    box(B, (.3, 2.28, .82), (2.9, 2.6, .88), MATS["marbletop"], .01), box(B, (.35, 2.56, 1.02), (2.85, 2.6, 2.25), MATS["mirror"]), [box(B, a_, b_, MATS["mahogany"], .012) for a_, b_ in (((.27, 2.52, .96), (2.93, 2.62, 1.03)), ((.27, 2.52, 2.24), (2.93, 2.62, 2.34)), ((.27, 2.52, .96), (.35, 2.62, 2.34)), ((2.85, 2.52, .96), (2.93, 2.62, 2.34)))]
    for i in range(9):
        lathe(B @ T((.5 + i * .27, 2.42, .88)), [(.035, 0), (.035, .12), (.012, .16), (.012, .21), (0, .21)], MATS[("enamelred", "greenglass", "brass", "porcelain")[i % 4]], 12)
    barber_pole(N @ T((2.0, -.30, 1.30)))
    P = N @ T((6.35, 0, 0))                                                # pawnbroker: grille, counter, three brass balls, unredeemed things
    box(P, (.3, .9, 0), (3.5, 1.35, 1.02), MATS["mahogany"], .012)
    for i in range(20):
        tube([P @ Vector((.35 + i * .165, 1.1, 1.02)), P @ Vector((.35 + i * .165, 1.1, 2.1))], .008, MATS["brass"])
    put("vintage_radio_transceiver", P @ T((.7, .5, .66)), s=.8), put("mantel_clock_01", P @ T((1.35, .42, .66)), s=.9), put("brass_vase_01", P @ T((2.0, .45, .66)), s=.6), box(P, (.2, .25, .60), (2.7, .8, .66), MATS["bench"], .01), put("vintage_grandfather_clock_01", P @ T((3.0, 2.2, 0)), s=.95)
    for dx, dz in ((-.13, 0), (.13, 0), (0, -.20)):
        lathe(P @ T((3.6 + dx * 0, -.42 + dx, 2.18 + dz)), [(0, -.09), (.06, -.07), (.09, 0), (.06, .07), (0, .09)], MATS["brass"], 24)
    tube([P @ Vector((3.6, 0, 2.38)), P @ Vector((3.6, -.60, 2.38))], .014, MATS["iron"])
    Dn = N @ T((10.7, 0, 0))                                                # dentist: a gilt molar over the door
    G = Dn @ T((.35, -.42, 2.12))
    tube([Dn @ Vector((.35, 0, 2.46)), G @ Vector((0, 0, .34)), G @ Vector((0, 0, .2))], .014, MATS["iron"]), box(G, (-.15, -.12, 0), (.15, .12, .22), MATS["gilt"], .07)
    for x in (-.085, .085):
        lathe(G @ T((x, 0, .05)) @ RX(180), [(.06, 0), (.055, .10), (.02, .24), (0, .25)], MATS["gilt"], 14)
    A.planks(Dn @ T((1.1, -.06, 1.45)), 1.9, 1.3, 4)
    # south: brick piers and relieving arches carrying the street, with the bay where the well is
    So = at(8.4, 1.85, 0, 180)
    def spring(c, w=2.6, d=.7, blind=True):
        Q = at(c, 1.85, 0, 180)
        arch_wall(Q, w, H, w - .75, 1.35, d, "oldbrick", rise=1.15)
        v = [((w - .75) / 2 + .13) for _ in (0,)]
        for i in range(15):                                                # voussoirs
            a = math.pi * (i + .5) / 15
            box(Q @ T(((w - .75) / 2 * math.cos(a) * 1.0, -.03, 1.35 + 1.15 * math.sin(a))) @ RY(-math.degrees(math.atan2(math.sin(a) / 1.15, math.cos(a) / ((w - .75) / 2))) + 90), (-.075, 0, .01), (.075, .1, .24), MATS["oldvault"], .01)
        if blind:
            box(Q, (-w / 2, d - .05, 0), (w / 2, d + .1, H), MATS["oldvault"])
    for c in (-7.1, -4.5, -1.9, .7):
        spring(c)
    box(at(2.5, 1.85, 0, 180), (-.5, 0, 0), (.5, .8, H), MATS["oldbrick"]), box(at(7.5, 1.85, 0, 180), (-1.0, 0, 0), (1.1, .8, H), MATS["oldbrick"])
    Q = at(4.7, 1.85, 0, 180)
    arch_wall(Q, 3.5, H, 3.3, 1.75, .45, "oldbrick", rise=1.10)
    for x0, z0, x1, z1 in ((2.6, 2.2, 2.9, 5.5), (6.5, 2.2, 6.8, 5.5), (2.6, 5.35, 6.8, 5.65)):
        box(at(0, 0), (x0, -z1, 0), (x1, -z0, H), MATS["oldvault"])
    mark = quad(at(.7 + 1.3 + .0, 1.80, 1.95, 180), .9, .10, "damp") if False else None
    W_ = at(2.5, 1.84, 0, 180)                                              # high-water mark, over head height
    box(W_, (-.40, -.012, 2.02), (.40, .0, 2.05), MATS["whitepaint"]), text(W_ @ T((0, -.012, 2.17)), "HIGH WATER 1911", .085, MATS["whitepaint"], depth=.002)
    # ends: hotel stair door, car park door
    We, Ea = at(-8.0, 1.85, 0, 90), at(8.0, -1.85, 0, -90)
    for F, c, sg in ((We, 1.85, "HOTEL"), (Ea, 1.45, "GARAGE")):
        K.slab(F, 3.7, H, "oldbrick", None, gaps=[(c, 1.05, 2.1, "metal", sg)], base=None)
    I.sconce if False else K.caged_bulb(Ea @ T((1.45, -.02, 2.5)) @ RX(90), 26, True), K.caged_bulb(We @ T((1.85, -.02, 2.5)) @ RX(90), 14, True)
    # ceiling: iron beams, brick jack arches, purple glass set in the pavement above
    for i in range(9):
        x = -8 + i * 2
        box(at(x, 0), (-.09, -2.0, H - .30), (.09, 2.0, H - .27), MATS["rust"]), box(at(x, 0), (-.012, -2.0, H - .28), (.012, 2.0, H), MATS["rust"]), box(at(x, 0), (-.09, -2.0, H - .04), (.09, 2.0, H), MATS["rust"])
        if i < 8:
            v = [(x + 2 * q / 10, -yy, H - .22 + .24 * math.sin(math.pi * q / 10)) for q in range(11) for yy in (-2.0, 2.0)]
            mesh("vault", v, [(2 * q, 2 * q + 2, 2 * q + 3, 2 * q + 1) for q in range(10)], Matrix(), MATS["oldvault"], True)
    for x0, sh, e in ((-6.7, None, 26), (-2.7, (-2.0, -.2), 60), (1.3, None, 60), (5.3, None, 22)):
        glass_lights(x0, x0 + 1.4, -.75, .75, H - .24, e, sh)
    A.shaft((-2.0, H - .3, 0), (-2.0, .05, 0), .62, 1.0, (.68, .46, 1), .10), A.shaft((2.0, H - .3, 0), (2.0, .05, 0), .62, 1.0, (.68, .46, 1), .10)
    box(at(4.7, 3.7), (-1.9, -1.9, H - .15), (1.9, 1.9, H), MATS["oldvault"])
    # planked walk for visitors, rope rail, string of work lamps
    for i in range(62):
        x = -7.7 + i * .235
        if i in (23, 24, 41):
            continue
        box(at(x, .55, .10, rnd.uniform(-1.5, 1.5)) @ RX(rnd.uniform(-.5, .5)), (-.105, -.62, -.018), (.105, .62, .018), MATS["board"], .005)
    for z in (.10, 1.0):
        box(at(-.4, z, .04), (-7.3, -.04, -.04), (7.3, .04, .045), MATS["bench"], .005)
    box(at(4.75, 2.55, .06), (-.55, -1.2, -.03), (.55, 1.2, .03), MATS["board"], .008) if False else None
    pts = [(-7.8, 2.75), (-5.6, 2.62), (-3.2, 2.66), (-.8, 2.60), (1.6, 2.64), (4.0, 2.60), (6.4, 2.66), (7.8, 2.72)]
    for i, ((xa, ya), (xb, yb)) in enumerate(zip(pts, pts[1:])):
        tube([at(xa, 1.62, ya).translation, at(xb, 1.62, yb).translation], .009, MATS["black"], sag=.10)
        if i:
            G, on = at(xa, 1.60, ya - .12), i in (2, 5)
            K.caged_bulb(G @ RX(180), 44, on, (1, .72, .40))
    art_ = at(-6.7, 1.80, 1.62, 180)
    box(art_, (-.40, -.03, -.52), (.40, 0, .52), MATS["mahogany"], .01), quad(art_ @ T((0, -.034, 0)), .70, .94, "lower_tour"), L("SPOT", -6.7, 2.9, .9, 26, WARM, .05, (-6.7, 1.6, 1.85), angle=60, blend=.7)
    # the well: iron ladder down to the culvert
    w = at(4.7, 4.72, 0)
    lathe(w, [(.52, -.2), (.52, .16), (.55, .20), (.70, .20), (.74, .14), (.74, 0)], MATS["concgrey"], 40), cylinder(w @ T((0, 0, .17)), .53, .035, MATS["ironplate"], n=40)
    for i in range(7):
        box(w @ RZ(i * 26), (-.44, -.02, .205), (.44, .02, .215), MATS["iron"], .003)
    tube([w @ Vector((-.12, -.25, .22)), w @ Vector((-.10, -.25, .30)), w @ Vector((.10, -.25, .30)), w @ Vector((.12, -.25, .22))], .014, MATS["steel"])
    for s in (-1, 1):
        tube([w @ Vector((s * .22, .52, .2)), w @ Vector((s * .22, .52, 1.25)), w @ Vector((s * .22, .62, 1.38))], .022, MATS["rustpaint"])
    for z in (.45, .75, 1.05):
        tube([w @ Vector((-.22, .52, z)), w @ Vector((.22, .52, z))], .014, MATS["rustpaint"])
    text(at(4.7, 5.33, 2.05), "", .1, MATS["whitepaint"]) if False else text(at(4.7, 5.34, 1.95, 180), "CULVERT NO. 3", .17, MATS["whitepaint"], depth=.002), text(at(4.7, 5.34, 1.72, 180), "GREENWAY LEASE - KEEP CLEAR", .085, MATS["whitepaint"], depth=.002)
    K.caged_bulb(at(3.02, 4.2, 2.35) @ RZ(90) @ RX(90), 40, True, (1, .72, .40)), put("wooden_crate_01", (6.1, 5.0, 0, 10), s=.8), put("rubber_boots", (3.25, 4.85, 0, 40)), put("vintage_flashlight", (3.3, 4.4, 0, 60))
    # traces: a tour group that was down here when it began
    A.corpse("sit_woman", -1.05, 1.55, 180, pool=.9), A.corpse("prone_worker", 5.75, 3.05, 200, pool=1.1), A.mark(at(-1.05, 1.80, 1.1, 180), "spatter1", .7), A.trace(1.2, -.8, "drag0", .7, 80, .004, 2.2), A.glass_bits(2.3, -1.45, 160, .4), papers(-3.2, 1.35, .13, 5, .25, ("doc2", "doc3")), A.shoe(-4.1, .3, y=.13) if False else A.shoe(-4.1, -.6), put("vintage_video_camera", (-.2, 1.35, .12, 40)), put("wooden_ladder", at(7.3, -1.62, 0) @ RX(-8), s=.9), put("Barrel_01", (-7.35, -1.35)), put("wooden_crate_02", (6.9, -1.35, 0, 15), s=.8), put("cement_bag", (6.95, -.75, 0, 80))
    A.rubble(-.1, -1.45, .4, .6, mat="oldbrick", wood=False), flat(-5.3, -.9, .003, 2.6, 1.0, "puddle"), flat(.4, -1.0, .003, 2.4, 1.0, "puddle"), flat(4.7, 3.0, .003, 2.0, 1.4, "puddle")
    L("AREA", 0, 3.0, 0, 26, (.75, .70, .85), 5, (0, 0, 0)), L("AREA", 4.7, 3.0, 3.7, 14, (1, .80, .58), 2, (4.7, 0, 3.7))


I.ROOMS["under"] = room_under
I.WEATHER["under"] = dict(dust=.40, grime=.65, fade=.22)
I.CAMERAS.update({"under1": ((-7.55, .95, 1.30), (1.2, 1.20, -.75), 24), "under2": ((6.05, 2.55, 5.05), (1.2, .55, -1.1), 22)})
I.WALK["under"] = [[-8, -1.7, 8, 1.7], [3, 1.7, 6.4, 5.2]]
I.FLOOR_Y["under"] = lambda x, z: 0.0
grade.LOOKS["under"] = dict(target=.17, fog=.012, sat=1.05, black=.011, warm=1.1)


for _k in ("rooms_bw_city", "rooms_bw_tv", "rooms_bw_sub", "rooms_bw_park", "rooms_bw_hosp", "rooms_hosp", "rooms_bw_lab"):                     # Blackwater City's own rooms, kept out of the shared list
    if (Path(__file__).parent / f"{_k}.py").exists():
        __import__(_k)
