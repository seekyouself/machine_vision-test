"""Greenway B4, southern half: goods intake, the shaft with the olive tree, lounge, Voss's suite, cold wing."""
import math

import aftermath as A
import grade
import interiors as I
import kit
import labkit as L
import sets as K
import victims
from interiors import RX, RY, at, flat, papers, put, quad, wall_frame
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, new_mat, plain, rnd, text, tube
from mathutils import Matrix, Vector
from vehicles import lathe

V = lambda *p: Vector(p)
KEEP = {"lstone": None, "ltrav": None, "ltravF": None, "olive": None, "olivebark": (.0, .3, .0), "lcopper": (.0, .1, .0), "lwalnut": (.05, .15, .0), "lleather": (.05, .1, .0), "sheet": (.0, .2, .0)}
TUNE = {**L.CLEAN, **KEEP}
victims.POSES["watch"] = dict(hip=(0, -.44, 0), hips=(-.02,), spine=(.06,), chest=(.02,), neck=(.05,), head=(.10,), thighL=(-1.50, 0, .10), shinL=(1.5,), thighR=(-1.48, 0, -.08), shinR=(1.45,), armL=(-.55, 0, .16), foreL=(-.95,), armR=(-.55, 0, -.14), foreR=(-.95,))


AMB = (1, .34, .045)


# ---------------------------------------------------------------- materials
def _stone(name, light, dark, strata, rough, pores=.0, joint=None):
    """Cut stone: soft bedding layers, open pores, factory polish. strata = scale per axis; joint = (tile x, tile y) for floors."""
    m, n = new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    warp = n.new("ShaderNodeVectorMath", {0: pos, 1: strata}, operation="MULTIPLY").outputs[0]
    bed = n.math("ADD", n.math("MULTIPLY", n.noise(warp, 1.0, 6), .7), n.math("MULTIPLY", n.noise(pos, 1.4, 4), .3))
    c = n.mix(n.ramp(bed, .36, .66), (*dark, 1), (*light, 1))
    kw = {}
    if pores:
        h = n.noise(n.new("ShaderNodeVectorMath", {0: warp, 1: (9, 9, 9)}, operation="MULTIPLY").outputs[0], 1.0, 3)
        hole = n.ramp(h, .63, .70)
        c = n.mix(n.math("MULTIPLY", hole, pores), c, tuple(v * .28 for v in dark) + (1,))
        kw["Normal"] = n.new("ShaderNodeBump", {"Height": n.math("SUBTRACT", 1.0, hole), "Strength": .35, "Distance": .004}).outputs[0]
    if joint:
        p = n.new("ShaderNodeSeparateXYZ", {0: pos}).outputs
        e = lambda v, t: n.math("LESS_THAN", n.math("ABSOLUTE", n.math("SUBTRACT", n.math("FRACT", n.math("DIVIDE", v, t)), .5)), .004 / t)
        c = n.mix(n.math("MAXIMUM", e(p[0], joint[0]), e(p[1], joint[1])), c, tuple(v * .25 for v in dark) + (1,))
    r = n.new("ShaderNodeMix", {0: n.ramp(n.noise(pos, 2.2, 5), .4, .7), 2: rough[0], 3: rough[1]}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": r, **kw}))


def materials():
    K.materials(), L.materials()
    if "ltrav" in MATS:
        return
    for k in ("lglass", "lglassT", "lfluid"):                                          # the coverage tool sees through anything called glass
        MATS[k].name = "glass_" + k
    _stone("ltrav", (.56, .48, .37), (.33, .26, .185), (1.1, 1.1, 8.0), (.26, .42), .8)
    _stone("ltravF", (.40, .375, .33), (.26, .235, .20), (1.0, 6.0, 1.0), (.10, .24), .5, (1.2, .8))
    _stone("lstone", (.050, .054, .058), (.022, .024, .027), (1.6, 1.6, 1.6), (.07, .20))
    plain("lcopper", (.55, .26, .13), .24, 1.0), plain("lamberD", L.AMBER, .4, emit=2.2), plain("lamb", AMB, .4, emit=5), plain("lgreen", (.1, 1, .35), .4, emit=5), plain("lblind", (1, .86, .66), .4, emit=3.4), plain("lwarmD", L.WARM, .4, emit=2.0), plain("lhalo", (.92, .96, 1), .4, emit=26)
    for i, e in enumerate((4, 2.4, 1.3, .7, .3)):
        plain(f"lv{i}", L.TEAL, .4, emit=e)
    I.polished("lwalnut", "walnut_veneer", 1.5, (.62, .46, .34), (.22, .42), .3, axis="Y"), I.polished("lwalnutT", "walnut_veneer", 1.5, (.62, .46, .34), (.12, .32), .5)
    I.polished("lleather", "brown_leather", .8, (.52, .30, .18), (.28, .5), .15)
    plain("lwet", (.012, .016, .018), .08)
    m, n = new_mat("lfilm")                                                                  # thin water on a pale floor: only its gloss shows
    d = n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeTexCoord").outputs["UV"], 1: (.5, .5, 0)}, operation="DISTANCE").outputs["Value"]
    k = n.ramp(n.math("ADD", n.math("MULTIPLY", d, 2.0), n.math("SUBTRACT", n.noise(n.new("ShaderNodeNewGeometry").outputs["Position"], 2.2, 5), .5)), .78, .72)
    film = n.new("ShaderNodeMixShader", {0: n.math("ADD", n.new("ShaderNodeFresnel", {"IOR": 1.33}).outputs[0], .05), 1: n.new("ShaderNodeBsdfTransparent", {"Color": (.62, .68, .70, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfGlossy", {"Roughness": .02}).outputs[0]}).outputs[0]
    n.surface(n.new("ShaderNodeMixShader", {0: k, 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: film}))
    m, n = new_mat("lvinyl")
    n.surface(n.new("ShaderNodeMixShader", {0: .35, 1: n.new("ShaderNodeBsdfTranslucent", {"Color": (.70, .76, .76, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfGlossy", {"Roughness": .15, "Color": (.5, .55, .55, 1)}).outputs[0]}))
    m, n = new_mat("glass_rime")
    MATS["lrimeG"] = m
    k = n.math("MULTIPLY", n.ramp(n.noise(n.new("ShaderNodeNewGeometry").outputs["Position"], 7, 9), .42, .66), .62)
    n.surface(n.new("ShaderNodeMixShader", {0: k, 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: n.new("ShaderNodeBsdfDiffuse", {"Color": (.6, .72, .8, 1)}).outputs[0]}))
    m, n = new_mat("lice")
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    thick = n.math("ADD", .30, n.math("MULTIPLY", n.ramp(n.noise(pos, 6.0, 6), .40, .62), .55))
    body = n.new("ShaderNodeBsdfDiffuse", {"Color": (.62, .74, .82, 1)}).outputs[0]
    n.surface(n.new("ShaderNodeAddShader", {0: n.new("ShaderNodeMixShader", {0: thick, 1: n.new("ShaderNodeBsdfTransparent", {"Color": (.80, .90, .95, 1)}).outputs[0], 2: body}).outputs[0], 1: n.new("ShaderNodeBsdfGlossy", {"Roughness": .12, "Color": (.05, .06, .065, 1)}).outputs[0]}))
    m, n = new_mat("olive")
    back = n.new("ShaderNodeNewGeometry").outputs["Backfacing"]
    var = n.new("ShaderNodeObjectInfo").outputs["Random"]
    c = n.mix(back, n.mix(var, (.055, .105, .035, 1), (.12, .17, .06, 1)), (.27, .32, .24, 1))
    n.surface(n.new("ShaderNodeMixShader", {0: .28, 1: n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": .38}).outputs[0], 2: n.new("ShaderNodeBsdfTranslucent", {"Color": (.22, .34, .08, 1)}).outputs[0]}))
    m, n = new_mat("olivebark")
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    q = n.new("ShaderNodeVectorMath", {0: pos, 1: (5, 5, 1.1)}, operation="MULTIPLY").outputs[0]
    h = n.math("ADD", n.math("MULTIPLY", n.noise(q, 2.4, 8), .75), n.math("MULTIPLY", n.noise(pos, 28, 4), .25))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(n.ramp(h, .36, .62), (.045, .034, .025, 1), (.27, .235, .185, 1)), "Roughness": .8, "Normal": n.new("ShaderNodeBump", {"Height": h, "Strength": .9, "Distance": .06}).outputs[0]}))


# ---------------------------------------------------------------- parts
def gate(F, w=1.5, h=2.4, col="lamb", label=None, leaf="lfrost", glow=.5, sub=None, reader=True, ice=False):
    """Door in a deep lit reveal; F at the centre of the opening on the wall line. The light ring is the access colour."""
    rgb = {"lamb": AMB, "lline": L.TEAL, "lred": L.RED}.get(col, L.WHITE)
    H, d = h, .42
    for s in (-1, 1):
        box(F, (min(s * w / 2, s * (w / 2 + .24)), -.13, 0), (max(s * w / 2, s * (w / 2 + .24)), d + .1, H + .24), MATS["ldark"], .025)
        box(F, (min(s * (w / 2 - .012), s * (w / 2 + .05)), -.05, .02), (max(s * (w / 2 - .012), s * (w / 2 + .05)), .03, H + .05), MATS[col])
        box(F, (min(s * (w / 2 + .10), s * (w / 2 + .115)), -.134, .0), (max(s * (w / 2 + .10), s * (w / 2 + .115)), -.12, H + .115), MATS[col])
        box(F, (min(s * .02, s * w / 2), d - .06, .01), (max(s * .02, s * w / 2), d - .02, H), MATS[leaf], .0)
        box(F, (min(s * .004, s * .055), d - .085, .01), (max(s * .004, s * .055), d - .01, H), MATS["lsteel"], .006)
        box(F, (min(s * .02, s * w / 2), d - .08, .92), (max(s * .02, s * w / 2), d - .05, 1.02), MATS["lsteel"], .004)
        box(F, (min(s * .02, s * w / 2), d - .08, .01), (max(s * .02, s * w / 2), d - .05, .22), MATS["lsteel"], .004)
    box(F, (-w / 2, -.13, H), (w / 2, d + .1, H + .24), MATS["ldark"], .025), box(F, (-w / 2, -.05, H - .012), (w / 2, .03, H + .05), MATS[col]), box(F, (-w / 2 - .11, -.134, H + .10), (w / 2 + .11, -.12, H + .115), MATS[col])
    box(F, (-w / 2, -.13, -.004), (w / 2, d, .004), MATS["lsteel"]), box(F, (-w / 2 - .2, d + .5, 0), (w / 2 + .2, d + .55, H + .2), MATS["black"])
    if leaf == "lfrost" and glow:
        lamp("AREA", F @ V(0, d + .42, 1.3), 60 * glow, rgb if ice is False else L.WHITE, 1.2, aim=F @ V(0, -1, 1.1))
    lamp("AREA", F @ V(0, -.02, H - .06), 22, rgb, .5, aim=F @ V(0, -.9, 0)), lamp("POINT", F @ V(0, -.35, H - .25), 9, rgb, .12)
    if label:
        text(F @ T((0, -.137, H + .175)), label, .085, MATS["lcove"], depth=.001)
    if sub:
        text(F @ T((0, d - .09, 1.55)), sub, .30, MATS["lwhite"], depth=.001)
    if reader:
        R = F @ T((w / 2 + .48, -.015, 1.16))
        box(R, (-.07, -.04, -.13), (.07, .02, .13), MATS["ldark"], .014), box(R, (-.05, -.045, .01), (.05, -.038, .10), MATS[col]), cylinder(R @ T((0, -.038, -.06)) @ RX(90), .032, .007, MATS["lsteel"], n=24)
    if ice:
        for i in range(46):
            x, up = rnd.uniform(-w / 2, w / 2), rnd.random() < .6
            cylinder(F @ T((x, d - .11 - rnd.random() * .05, H - .0 if up else 0)) @ (RX(180) if up else Matrix()), rnd.uniform(.012, .04), rnd.uniform(.06, .5), MATS["lice"], .002, 7)


def clad(F, a, b, z0, z1, mat, n=None, back="ldark", pad=.012, gap=.006, y=0.0):
    """Row of panels between a and b with shadow gaps."""
    if b - a < .03:
        return
    box(F, (a, y + .06, z0), (b, y + .16, z1), MATS[back])
    n = n or max(1, round((b - a) / 1.2))
    w = (b - a) / n
    for i in range(n):
        box(F, (a + i * w + gap, y - pad, z0 + gap), (a + (i + 1) * w - gap, y + .08, z1 - gap), MATS[mat], .007)


def slats(F, a, b, z0, z1, step=.13, w=.05, d=.09, mat="lwalnut", back="ldark"):
    box(F, (a, .05, z0), (b, .16, z1), MATS[back])
    n = int((b - a) / step)
    v, f = [], []
    for i in range(n):
        x = a + (i + .5) * (b - a) / n
        k = len(v)
        v += [(p, q, r) for p in (x - w / 2, x + w / 2) for q in (.055 - d, .055) for r in (z0, z1)]
        f += [tuple(k + e for e in t) for t in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    mesh("slats", v, f, F, MATS[mat])


def ftext(x, z, s, size, mat="lsteel", rot=0, y=.004):
    """Letters let into the floor."""
    return text(at(x, z, y, rot) @ RX(-90), s, size, MATS[mat], depth=.001)


def curve(a, b, sag, n=7):
    """Bent path between two points, bulging by the vector sag."""
    return [a.lerp(b, i / n) + sag * 4 * (i / n) * (1 - i / n) for i in range(n + 1)]


# ---------------------------------------------------------------- the olive tree
def twig(seed, n=15, length=.42):
    """One leafy spray along +z, about 30 lance-shaped leaves in pairs."""
    q = kit.random.Random(seed)
    v, f = [], []
    for i in range(n):
        z = length * (.12 + .88 * i / (n - 1))
        for s in (0, 180):
            M = T((0, 0, z)) @ RZ(i * 87 + s + q.uniform(-25, 25)) @ RX(-q.uniform(28, 66)) @ RY(q.uniform(-30, 30))
            l, w, k, c = q.uniform(.065, .10), q.uniform(.0085, .013), len(v), q.uniform(-.012, .012)
            v += [tuple(M @ V(*p)) for p in ((0, 0, 0), (-w, .002, l * .35), (0, -.003, l * .4), (w, .002, l * .35), (-w * .7, c, l * .72), (w * .7, c, l * .72), (0, c * 2.2, l))]
            f += [tuple(k + e for e in t) for t in ((0, 2, 1), (0, 3, 2), (1, 2, 6, 4), (2, 3, 5, 6))]
    k = len(v)
    v += [(-.003, 0, 0), (.003, .002, 0), (0, .001, length)]
    f.append((k, k + 1, k + 2))
    me = kit.bpy.data.meshes.new("twig")
    me.from_pydata(v, [], f), me.shade_smooth(), me.materials.append(MATS["olive"])
    return me


def olive(R=3.5, base=-20.4, clusters=84, per=24):
    """Trunk of twisted strands rising out of the well, open crown of leaf clouds level with the walkway."""
    q, bark = kit.random.Random(5), "olivebark"
    for i in range(8):                                                                    # trunk
        pts, a = [], i * .785
        for k in range(23):
            z = base + (0.55 - base) * k / 22
            t = a + (z - base) * .16 + .25 * math.sin(k * .9 + i)
            r = .34 + .05 * math.sin(k * 1.3 + i * 2) + .30 * max(0, 1 - (z - base) / 3) ** 2 - .10 * k / 22
            pts.append(V(r * math.cos(t), r * math.sin(t), z))
        K.tapered(pts, .33, .19, bark)
    for i in range(13):                                                                   # roots in the basin
        a, l = i * .483 + q.uniform(-.1, .1), q.uniform(2.4, 4.6)
        K.tapered(curve(V(.3 * math.cos(a), .3 * math.sin(a), base + 1.5), V(l * math.cos(a), l * math.sin(a), base - .1), V(0, 0, -.35)), .24, .05, bark)
    limbs, tips = [], []
    for i in range(7):
        a = i * .8976 + q.uniform(-.2, .2)
        l, up = q.uniform(1.4, 2.2), q.uniform(1.1, 2.5)
        p = curve(V(.15 * math.cos(a), .15 * math.sin(a), .1), V(l * math.cos(a), l * math.sin(a), up), V(-.25 * math.sin(a), .25 * math.cos(a), .22) * q.choice((-1, 1)), 9)
        p = [w + V(*(q.uniform(-.05, .05) for _ in range(3))) for w in p]
        K.tapered(p, .17, .07, bark)
        limbs += p[4:]
    sprays = [twig(s) for s in range(6)]
    for i in range(clusters):
        t, u = i * 2.39996, (i + .5) / clusters
        el = -.30 + 1.27 * u                                                               # sine of the elevation: mostly the upper shell
        s = q.uniform(.60, 1.0)
        co = math.sqrt(max(0, 1 - min(1, el) ** 2)) if el < 1 else 0
        c = V(R * co * s * math.cos(t), R * co * s * math.sin(t), 1.35 + 2.5 * min(1, el) * s)
        g = min(limbs, key=lambda w: (w - c).length + (.8 if w.z > c.z + .4 else 0))
        way = curve(g, c, V(q.uniform(-.2, .2), q.uniform(-.2, .2), .16), 6)
        K.tapered(way, .045, .012, bark)
        out = (c - V(0, 0, .8)).normalized()
        for _ in range(per):
            d = (out * .75 + V(q.gauss(0, .6), q.gauss(0, .6), q.gauss(.05, .5))).normalized()
            p = c.lerp(way[4], q.random() * .7) + V(q.gauss(0, .15), q.gauss(0, .15), q.gauss(0, .12))
            kit.add("spray", sprays[q.randrange(6)], T(p) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4() @ RZ(q.uniform(0, 360)) @ I.S(q.uniform(.75, 1.35)))
        tips.append(c)
    return tips


# ---------------------------------------------------------------- the shaft
C8 = math.cos(math.pi / 8)
SIDES = dict(S=(0, 1), SW=(-.70711, .70711), W=(-1, 0), NW=(-.70711, -.70711), N=(0, -1), NE=(.70711, -.70711), E=(1, 0), SE=(.70711, .70711))
HIDE, SHOW = [], []


def side(k, ap, y=0.0):
    ox, oz = SIDES[k]
    return at(ox * ap, oz * ap, y, math.degrees(math.atan2(-ox, -oz)))


def octring(r0, r1, z0, z1, mat, gap=()):
    """Octagonal ring between two apothems."""
    v, f = [], []
    for i in range(8):
        a = math.pi / 8 + i * math.pi / 4
        v += [(r / C8 * math.cos(a), r / C8 * math.sin(a), z) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1))]
    for i in range(8):
        if i not in gap:
            f += [(4 * i + k, 4 * i + (k + 1) % 4, 4 * ((i + 1) % 8) + (k + 1) % 4, 4 * ((i + 1) % 8) + k) for k in range(4)]
    return mesh("oct", v, f, Matrix(), MATS[mat])


def torus(M, R, r, mat, n=72):
    return lathe(M, [(R + r * math.cos(t), r * math.sin(t)) for t in (k * math.pi / 4 for k in range(9))], MATS[mat], n)


def room_shaft():
    materials()
    HIDE.clear(), SHOW.clear()
    before = set(kit.bpy.data.objects)
    Ho, half = 7.6, 8.4 * math.tan(math.pi / 8)
    # upper drum and ceiling: everything here disappears for the view straight down
    for k in SIDES:
        F = side(k, 8.4)
        if k in ("N", "NW", "NE"):
            box(F, (-half, .02, 3.35), (half, .30, 3.62), MATS["lwhite"], .01), box(F, (-half, .02, 6.35), (half, .30, Ho), MATS["lwhite"])
            L.glazing(F, -half + .1, half - .1, 3.62, 6.35, bay=1.7)
            box(F, (-half - .8, .1, 3.45), (half + .8, 3.0, 3.6), MATS["ldark"]), box(F, (-half - .8, .1, 6.4), (half + .8, 3.0, 6.5), MATS["lwhite"])
            clad(F @ T((0, 2.7, 0)), -half - 1, half + 1, 3.6, 6.4, "lwalnut", 7)
            for x in (-2.2, 0, 2.2):
                box(F, (x - .7, 1.3, 6.36), (x + .7, 1.5, 6.40), MATS["lwarmD"]), lamp("AREA", F @ V(x, 1.4, 6.3), 38, L.WARM, .7, aim=F @ V(x, 1.9, 3.6))
        else:
            slats(F, -half, half, 3.35, Ho - .5, .16)
            box(F, (-half, -.02, 3.36), (half, .05, 3.40), MATS["lwarmD"])
        box(F, (-half, -.02, Ho - .5), (half, .1, Ho), MATS["lwhite"])
    F = side("NW", 8.4) @ T((-1.75, 0, 0))                                                                    # the desk behind the glass, and who sits there
    box(F, (-1.3, .55, 4.30), (1.5, 1.15, 4.34), MATS["ldark"], .01), box(F, (-1.2, 1.0, 3.6), (-1.15, 1.1, 4.3), MATS["lsteel"]), box(F, (1.35, 1.0, 3.6), (1.4, 1.1, 4.3), MATS["lsteel"])
    w = F @ V(.25, 1.45, 0)
    A.corpse("watch_medic", w.x, -w.y, 45, y=3.68, seed=3), box(F, (0, 1.35, 4.03), (.5, 1.75, 4.13), MATS["ldark"], .03), box(F, (.02, 1.72, 4.13), (.48, 1.80, 4.78), MATS["ldark"], .03)
    quad(F @ T((.25, 2.55, 5.0)), 3.0, 2.5, "lblind")
    for x in (-.85, 1.15):
        L.display(F @ T((x, .85, 4.34)) @ RZ(180), "screen1", energy=0)
    octring(8.4, 9.6, Ho, Ho + .2, "ldark"), octring(2.9, 8.4, Ho + .25, Ho + .3, "ldark"), octring(2.75, 2.95, Ho - .22, Ho + .3, "lwhite"), octring(2.735, 2.75, Ho - .15, Ho - .10, "lcove"), mesh("lid", [(-3.2, -3.2, Ho + 2), (3.2, -3.2, Ho + 2), (3.2, 3.2, Ho + 2), (-3.2, 3.2, Ho + 2)], [(0, 1, 2, 3)], Matrix(), MATS["ldark"])
    octring(2.9, 3.0, Ho, Ho + 2, "lgrey"), octring(5.55, 5.75, Ho - .06, Ho + .25, "lwhite")
    for i in range(8):                                                                     # ribs across the ceiling
        R = RZ(22.5 + 45 * i)
        box(R, (2.95, -.13, Ho - .34), (8.95, .13, Ho + .2), MATS["lwhite"], .03), box(R, (3.1, -.02, Ho - .347), (8.6, .02, Ho - .33), MATS["lcove"])
        box(RZ(45 * i), (3.0, -.05, Ho - .02), (8.4, .05, Ho + .2), MATS["lgrey"])
    torus(T((0, 0, 5.7)), 2.35, .035, "lhalo"), torus(T((0, 0, 5.76)), 2.35, .075, "lsteel")
    for i in range(4):
        a = math.radians(45 + 90 * i)
        tube([V(2.35 * math.cos(a), 2.35 * math.sin(a), 5.8), V(2.6 * math.cos(a), 2.6 * math.sin(a), Ho + .1)], .008, MATS["lsteel"])
    HIDE.extend(o for o in set(kit.bpy.data.objects) - before if o.type != "LIGHT")

    # eight walls with eight doors
    doors = dict(S=("lamb", "GOODS INTAKE", "1"), SW=("lamb", "RECEPTION", "2"), W=("lline", "CRYO WING", "3"), NW=("lline", "CRYO WING", "4"), N=("lred", "SPECIMEN HALL", "5"), NE=("lline", "GLASSHOUSE", "6"), E=("lamb", "PIER LIFT", "7"), SE=("lamb", "PROJECT LIAISON", "8"))
    for k, (col, name, no) in doors.items():
        F, g = side(k, 8.4), 1.0
        for a, b in ((-half, -g), (g, half)):
            box(F, (a, -.02, 0), (b, .1, .14), MATS["ldark"]), clad(F, a, b, .14, .98, "ltrav", 2), box(F, (a, .01, .98), (b, .06, 1.01), MATS["lline"]), clad(F, a, b, 1.01, 2.86, "lwhite", 2)
        clad(F, -g, g, 2.6, 2.86, "lwhite", 1)
        v = [(-half, .1, 2.86), (half, .1, 2.86), (half - .23, -.55, 2.98), (-half + .23, -.55, 2.98), (-half, .1, 3.35), (half, .1, 3.35), (half - .23, -.55, 3.10), (-half + .23, -.55, 3.10)]
        mesh("canopy", v, [(0, 1, 2, 3), (4, 7, 6, 5), (3, 2, 6, 7)], F, MATS["lwhite"]), box(F, (-half + .25, -.50, 2.945), (half - .25, -.46, 2.965), MATS["lcove"])
        lamp("AREA", F @ V(0, -.42, 2.9), 11, L.WHITE, 1.6, aim=F @ V(0, -.75, 0)).data.shape = "DISK"
        gate(F, col=col, label=name, sub=no, leaf="lsteel" if k == "E" else "lfrost", ice=k == "NW", glow=.35)
    for i in range(8):                                                                     # corner piers
        R = RZ(22.5 + 45 * i) @ T((8.4 / C8, 0, 0))
        HIDE.append(box(R, (-.30, -.16, 3.4), (.2, .16, Ho), MATS["lwhite"], .04)), box(R, (-.30, -.16, 0), (.2, .16, 3.4), MATS["lwhite"], .04), box(R, (-.306, -.012, .25), (-.29, .012, 2.8), MATS["lcove" if i % 2 else "ldim"])
    # walkway: dark stone in wedges, steel joints, a pale inlaid band, lettering
    octring(5.42, 8.5, -.30, -.012, "lsteel")
    for i in range(8):
        for r0, r1, m, n in ((5.52, 6.02, "lstone", 3), (6.03, 6.12, "ltravF", 1), (6.13, 7.70, "lstone", 4), (7.71, 7.80, "ltravF", 1), (7.81, 8.42, "lstone", 5)):
            c = RZ(45 * i)
            for j in range(n):
                y = lambda r, u: (2 * u / n - 1) * r * math.tan(math.pi / 8)
                e = .003
                mesh("slab", [(r0, y(r0, j) + e, 0), (r1, y(r1, j) + e, 0), (r1, y(r1, j + 1) - e, 0), (r0, y(r0, j + 1) - e, 0)], [(0, 1, 2, 3)], c, MATS[m])
    octring(5.40, 5.52, -.42, .035, "lwhite"), octring(5.385, 5.40, -.09, -.07, "lv1"), octring(5.40, 8.4, -.45, -.30, "lwhite")
    for k, (col, name, no) in doors.items():
        ox, oz = SIDES[k]
        r = math.degrees(math.atan2(-ox, -oz))
        if k == "E":                                                                       # turned to face the camera on this side
            ftext(7.25, .28, name, .20, "lsteel", -135), ftext(6.85, -.14, no, .62, "lsteel", -135)
            continue
        if k == "SW":
            ftext(-5.55, 4.85, name, .20, "lsteel", 43), ftext(-5.15, 5.27, no, .62, "lsteel", 43)
            continue
        ftext(ox * 7.42, oz * 7.42, name, .20, "lsteel", r), ftext(ox * 6.75, oz * 6.75, no, .62, "lsteel", r)
    for i, (s, m) in enumerate((("RECEPTION", "lsteel"), ("CRYO", "lsteel"), ("SPECIMENS", "lsteel"), ("GLASSHOUSE", "lsteel"), ("WARD", "lwhite"), ("LIFT", "lsteel"))):
        ftext(-6.60 + i * .155, 2.62 + i * .165, s, .16, m, 43)
    # balustrade, with one bay gone
    p = [(5.5 / C8 * math.cos(math.pi / 8 + i * math.pi / 4), -5.5 / C8 * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(9)]
    keep, MATS["lline"] = MATS["lline"], MATS["lv2"]
    L.balustrade([p[i] for i in range(9)], 1.05, .03, broken=((0, 1), (0, 2)))
    MATS["lline"] = keep
    for i in range(8):
        a, b = (at(*p[j], 1.10).translation for j in (i, i + 1))
        tube([a, b], .034, MATS["lwalnut"])
    # fire bulkhead housings: a slot in the floor, a frame, the header the shutter drops from
    for rot, x in ((157.5, -1), (22.5, 1)):
        R = RZ(rot)
        for a, b in ((5.98, 6.12), (8.42, 8.75)):
            box(R, (a, -.14, 0), (b, .14, 2.66), MATS["lwhite"], .02), box(R, (a - .004 if a > 7 else b - .012, -.03, .1), (a + .012 if a > 7 else b + .004, .03, 2.6), MATS["lamberD"])
        box(R, (5.98, -.19, 2.62), (8.75, .19, 3.12), MATS["lwhite"], .03), box(R, (6.1, -.05, 2.60), (8.4, .05, 2.63), MATS["black"]), box(R, (6.1, -.055, -.004), (8.4, .055, .004), MATS["lrubber"])
        for s in (0, 180):
            text(R @ T((7.35, 0, 2.87)) @ RZ(s) @ T((0, -.195, 0)), "FIRE BULKHEAD  " + ("W" if x < 0 else "E"), .13, MATS["ldark"], depth=.001)
            for i in range(14):
                box(R @ T((7.35, 0, 2.69)) @ RZ(s) @ T((-1.05 + i * .15, -.194, 0)), (0, 0, -.03), (.075, .01, .03), MATS["lamberD" if i % 2 else "ldark"])
    # five floors below, each darker than the last
    for i in range(5):
        y = -3.7 * (i + 1)
        octring(5.40, 5.55, y - .42, y + .04, "lwhite"), octring(5.385, 5.40, y - .10, y - .05, f"lv{i}"), octring(5.5, 8.5, y - .4, y - .02, "lgrey"), octring(8.3, 8.4, y, y + 3.3, "lgrey"), octring(5.47, 5.485, y + .12, y + 1.0, "lglassT"), octring(5.45, 5.505, y + 1.02, y + 1.06, "lsteel")
        for j in range(8):
            R = RZ(22.5 + 45 * j)
            box(R, (5.95, -.12, y), (6.25, .12, y + 3.3), MATS["lwhite"], .02)
            if j % 3 == i % 3:
                for e in (-.62, .04):
                    box(RZ(45 * j), (8.24, e, y + .02), (8.31, e + .58, y + 2.3), MATS[f"lv{min(4, i + 2)}"])
        if i < 4:
            lamp("POINT", V(2.9 * (-1) ** i, 2.4, y + 1.6), (110, 60, 30, 14)[i], L.TEAL, .4).visible_glossy = False
        torus(T((0, 0, y + 1.2)), .95 - .04 * i, .03, "lhalo" if i < 1 else f"lv{i}")
    octring(0.01, 5.5, -20.6, -20.5, "lstone"), lamp("POINT", V(1.6, -1.2, -18.4), 130, L.TEAL, .3)
    torus(T((0, 0, .02)), .92, .035, "lhalo"), torus(T((0, 0, -.045)), .92, .06, "lsteel")
    for i in range(4):
        a = math.radians(20 + 90 * i)
        tube([V(.92 * math.cos(a), .92 * math.sin(a), 0), V(.4 * math.cos(a), .4 * math.sin(a), -.05)], .012, MATS["lsteel"])
    olive()
    box(at(-.05, .62, .30) @ RX(8), (-.17, -.012, -.11), (.17, .012, .11), MATS["lcopper"], .006), text(at(-.05, .635, .32) @ RX(8), "TWELVE YEARS OLD", .028, MATS["ink"], depth=.001)
    # light: a hard source above the crown throws leaf shadows on the walkway, rings light the trunk
    lamp("SPOT", V(.3, .2, 7.3), 5200, (.90, .95, 1), .16, aim=V(.3, .2, 0), angle=100, blend=.4)
    for i in range(3):
        a = i * 2.094 + .5
        lamp("POINT", V(1.0 * math.cos(a), 1.0 * math.sin(a), .12), 55, (1, .90, .74), .10)
    lamp("AREA", V(0, 0, 5.6), 280, (.92, .96, 1), 3.6, aim=V(0, 0, 0)).data.shape = "DISK"
    m = octring(8.75, 30, 3.0, 3.2, "ldark")                                               # the service deck around it, for the view straight down
    SHOW.append(m)
    for i in range(8):
        R = RZ(45 * i)
        for x in (10.2, 11.6, 13.4):
            SHOW.append(box(R, (x, -x * .41, 3.2), (x + .12, x * .41, 3.3), MATS["lgrey"]))
        SHOW.append(box(R, (9.4, -.5, 3.2), (15, .5, 3.6), MATS["lgrey"], .05)), SHOW.append(box(R, (9.6, -.02, 3.6), (14.5, .02, 3.62), MATS["lv3"]))
    # what happened here
    q = side("NE", 5.5)                                                                    # rope of sheets over the broken bay
    k = q @ V(.55, 0, 1.12)
    rope = [k + V(.12, .05, -.35), k + V(.06, .07, -.02), k + V(-.03, 0, .05), k + V(-.10, -.07, -.05), k + V(-.13, -.10, -.55), k + V(-.10, -.08, -1.5), k + V(-.16, -.12, -3.2), k + V(-.12, -.10, -6), k + V(-.14, -.12, -9.2)]
    K.tapered(rope, .045, .04, "sheet"), K.tapered([w + V(.03, .02, .01) for w in rope], .03, .035, "sheet")
    for w in (k + V(-.02, 0, .04), k + V(-.13, -.10, -.75), k + V(-.12, -.10, -2.1), k + V(-.15, -.11, -3.9), k + V(-.13, -.11, -6)):
        lathe(T(w) @ RX(20), [(0, -.09), (.06, -.06), (.085, 0), (.06, .06), (0, .09)], MATS["sheet"], 12), box(T(w) @ RY(40) @ RZ(rnd.uniform(0, 180)), (-.01, -.05, -.24), (.01, .05, 0), MATS["sheet"], .008)
    A.garment(4.75, -4.35, "sheet", 30, s=1.3), A.shoe(4.35, -4.75, 40), A.shoe(4.55, -4.95, 95, side=True), A.glass_bits(4.4, -4.4, 90, .32)
    F = side("E", 8.4)                                                                     # nobody was let into the lift
    A.corpse("sit_medic", 7.75, 1.55, -95, pool=.9), A.mark(F @ T((-.45, .32, 1.25)), "hands", .8), A.luggage(6.9, 1.9, 40, 2), A.mark(F @ T((-1.65, -.03, 1.7)), "w_let", .9, -3)
    M = at(7.5, -1.75, 0, 8)
    box(M, (-.36, -.95, .74), (.36, .95, .80), MATS["lsteel"], .015), box(M, (-.33, -.92, .80), (.33, .92, .90), MATS["linen"], .035)
    for x in (-.30, .30):
        for y in (-.8, .8):
            tube([M @ V(x, y, .08), M @ V(x, y * .85, .76)], .014, MATS["chrome"]), cylinder(M @ T((x - .015, y, .06)) @ RY(90), .06, .03, MATS["rubber"], n=16)
        tube([M @ V(x * 1.25, -.5, .8), M @ V(x * 1.25, -.5, 1.02), M @ V(x * 1.25, .5, 1.02), M @ V(x * 1.25, .5, .8)], .010, MATS["chrome"])
    for y in (-.45, .1, .55):
        box(M, (-.35, y - .03, .895), (.35, y + .03, .912), MATS["lleather"], .004)
    F = side("S", 8.4)                                                                     # intercom
    R = F @ T((-2.6, -.02, 1.35))
    box(R, (-.16, -.05, -.24), (.16, .02, .24), MATS["ldark"], .02), box(R, (-.11, -.056, .06), (.11, -.048, .19), MATS["black"])
    for i in range(6):
        box(R, (-.09, -.058, .07 + i * .02), (.09, -.052, .076 + i * .02), MATS["lsteel"])
    cylinder(R @ T((0, -.05, -.06)) @ RX(90), .035, .012, MATS["lsteel"]), cylinder(R @ T((0, -.05, -.17)) @ RX(90), .016, .012, MATS["lgreen"]), lamp("POINT", R @ V(0, -.2, -.1), 2.5, (.1, 1, .35), .03)
    F = side("N", 8.4)                                                                     # manual release
    R = F @ T((-2.9, -.03, 1.25))
    box(R, (-.24, -.07, -.34), (.24, .03, .34), MATS["lwhite"], .02), box(R, (-.17, -.078, -.27), (.17, -.066, .16), MATS["enamelred"], .01), cylinder(R @ T((0, -.075, -.05)) @ RX(90), .05, .05, MATS["lsteel"]), box(R @ T((0, -.12, -.05)) @ RY(-35), (-.018, -.012, 0), (.018, .012, .24), MATS["lsteel"], .006)
    text(R @ T((0, -.073, .26)), "BULKHEAD RELEASE", .038, MATS["ldark"], depth=.001), text(R @ T((0, -.073, .205)), "FROM THE INNER SIDE ONLY", .024, MATS["ldark"], depth=.001), lamp("POINT", R @ V(0, -.35, .2), 4, L.AMBER, .05)
    F = side("W", 8.4)                                                                     # slippers of the people who went in
    for i in range(6):
        for e in (-.055, .055):
            M = F @ T((1.45 + i * .27 + e, -.34 + .05 * math.sin(i * 3.1), 0)) @ RZ(rnd.uniform(-7, 7))
            box(M, (-.043, -.13, 0), (.043, .13, .018), MATS["linen"], .012), box(M, (-.045, .0, .016), (.045, .12, .055), MATS["sheet"], .02)
    A.corpse("sit_patient", -7.8, 2.75, 97), A.trace(-7.2, 1.55, "drag1", .55, 175, length=1.9)
    M = F @ T((-1.35, -.75, 0)) @ RZ(12)
    cylinder(M, .16, .02, MATS["lsteel"]), cylinder(M, .016, 1.15, MATS["lsteel"]), box(M @ T((0, 0, 1.3)) @ RX(-12), (-.19, -.012, -.17), (.19, .012, .17), MATS["ldark"], .01)
    for i, (t, z) in enumerate((("ONE WAY", .055), ("SUBJECTS ONLY", .032), ("LEAVE YOUR SLIPPERS HERE", .019))):
        text(M @ T((0, 0, 1.3)) @ RX(-12) @ T((0, -.015, .08 - i * .075)), t, z, MATS["lline" if not i else "lcove"], depth=.001)
    for k, x in (("S", 2.35), ("SW", -2.4), ("SE", 2.45), ("NW", 2.45)):          # stone benches
        M = side(k, 8.4) @ T((x, -.30, 0))
        box(M, (-.75, -.22, .36), (.75, .27, .44), MATS["ltrav"], .012), box(M, (-.68, -.10, 0), (.68, .2, .36), MATS["ldark"]), box(M, (-.7, -.13, .33), (.7, -.11, .345), MATS["lwarm"])
    M = side("NW", 8.4) @ T((-1.9, -.9, 0))
    A.corpse("prone_worker", -4.2, -7.0, 200, pool=.9), A.casings(-3.2, -6.6, 9, .3)
    M = side("SW", 8.4)
    A.trace(-6.7, 1.7, "drag1", .7, 8, length=2.4), A.mark(side("W", 8.4) @ T((.4, .31, 1.2)), "handdrag", .5)


_camera = I.camera


def camera(name):
    """The view straight down needs the ceiling out of the way."""
    if name.startswith("shaft"):
        for o in HIDE:
            o.hide_render = name == "shaft5"
        for o in SHOW:
            o.hide_render = name != "shaft5"
    return _camera(name)


I.camera = camera
I.ROOMS["shaft"], I.WEATHER["shaft"] = room_shaft, dict(dust=.10, grime=.30, fade=.0, tune=TUNE)
I.CAMERAS.update(shaft1=((1.75, 1.0, 8.05), (.9, 2.35, -2), 19), shaft2=((-1.5, 4.75, 6.75), (-7.0, .25, 1.55), 22), shaft3=((4.9, 4.1, -1.85), (7.75, .2, 1.1), 19), shaft4=((7.1, 1.65, -3.25), (-1.2, 1.35, -8.0), 21), shaft5=((0, 15.5, .05), (0, 0, 0), 17))


def _ring(step=.4, a=5.62, b=8.35):
    """The octagonal walkway as strips."""
    out, k = [], math.sqrt(2)
    for i in range(round(2 * 8.4 / step)):
        z = -8.4 + (i + .5) * step
        o, n = min(b, b * k - abs(z)), min(a, a * k - abs(z)) if abs(z) < a else 0
        out += [[-o, z - step / 2, o, z + step / 2]] if n <= 0 else [[-o, z - step / 2, -n, z + step / 2], [n, z - step / 2, o, z + step / 2]]
    return [[round(v, 2) for v in r] for r in out]


I.WALK["shaft"] = _ring()
I.FLOOR_Y["shaft"] = lambda x, z: 0.0
grade.LOOKS["shaft"] = dict(target=.13, fog=.007, sat=.95)


# ================================================================ intake: from the dirty end to the clean one
def conc(F, a, b, z0, z1, mat="concbase", w=1.25, h=1.4):
    """Shuttered concrete: big plates, tie holes."""
    box(F, (a, .03, z0), (b, .2, z1), MATS["black"])
    n, m = max(1, round((b - a) / w)), max(1, round((z1 - z0) / h))
    p, q = (b - a) / n, (z1 - z0) / m
    for i in range(n):
        for j in range(m):
            box(F, (a + i * p + .004, rnd.uniform(-.006, .006), z0 + j * q + .004), (a + (i + 1) * p - .004, .1, z0 + (j + 1) * q - .004), MATS[mat], .006)
            for u in (.2, .8):
                cylinder(F @ T((a + (i + u) * p, -.004, z0 + (j + .5) * q)) @ RX(90), .022, .006, MATS["hole"], n=12)


def hazard(F, a, b, z, h=.12, y=-.012):
    n = round((b - a) / .14)
    w = (b - a) / n
    for i in range(n):
        mesh("stripe", [(a + i * w, y, z), (a + (i + 1) * w, y, z), (a + (i + 1) * w + h * .0, y, z + h), (a + i * w, y, z + h)], [(0, 1, 2, 3)], F, MATS["lyellow" if i % 2 else "black"])


def leaf(M, h=1.5, w=.62, mat="lleaf"):
    """The company's mark: one olive leaf, split along its vein."""
    for s in (-1, 1):
        n = 26
        edge = [(s * (.012 + w / 2 * math.sin(math.pi * (i / n) ** .85) ** .9), 0, (i / n - .5) * h) for i in range(n + 1)]
        vein = [(s * .014, 0, (i / n - .5) * h) for i in range(n + 1)]
        v = edge + vein + [(x, .04, z) for x, _, z in edge + vein]
        k = n + 1
        f = [(i, i + 1, k + i + 1, k + i) if s < 0 else (k + i, k + i + 1, i + 1, i) for i in range(n)]
        mesh("leaf", v[:2 * k], f, M, MATS[mat]), mesh("leafside", v, [(i, i + 1, 2 * k + i + 1, 2 * k + i) for i in range(n)], M, MATS["ldark"])
    box(M, (-.012, 0, -h / 2 - .22), (.012, .02, -h / 2 + .06), MATS[mat])


def tote(M, open_=False, frost=False):
    """White transport case, 0.62 x 0.95 x 0.45."""
    box(M, (-.31, -.475, 0), (.31, .475, .36), MATS["lwhite"], .03), box(M, (-.315, -.48, .30), (.315, .48, .325), MATS["ldark"])
    for y in (-.3, 0, .3):
        for x in (-.312, .312):
            box(M, (x - .012, y - .03, .02), (x + .012, y + .03, .35), MATS["lwhite"], .008)
    for x in (-.18, .18):
        box(M, (x - .035, -.495, .25), (x + .035, -.47, .37), MATS["lsteel"], .006)
    text(M @ T((0, -.4775, .16)), "KEEP AT 4\u00b0C", .045, MATS["lteal"], depth=.001), leaf(M @ T((-.22, -.4775, .16)) @ RY(25), .12, .05, "lteal"), leaf(M @ T((-.3245, 0, .19)) @ RZ(-90) @ RY(25), .2, .08, "lteal"), leaf(M @ T((.3245, 0, .19)) @ RZ(90) @ RY(25), .2, .08, "lteal")
    lid = M @ T((0, 0, .36)) if not open_ else M @ T((.31, 0, .36)) @ RY(105) @ T((-.31, 0, 0))
    box(lid, (-.32, -.485, 0), (.32, .485, .09), MATS["lwhite"], .03)
    if open_:
        box(M, (-.27, -.43, .345), (.27, .43, .362), MATS["black"])
        for i in range(3):
            for j in range(4):
                cylinder(M @ T((-.17 + i * .17, -.31 + j * .205, .362)), .055, .004, MATS["lgrey"], n=20)
                if (i, j) in ((0, 3), (1, 3)):
                    cylinder(M @ T((-.17 + i * .17, -.31 + j * .205, .362)), .038, .07, MATS["lfluid"], n=20)
        lamp("POINT", M @ V(0, .1, .55), 2.5, L.TEAL, .05)


def footmarks(pts, size=(.12, .30), mat="lwet", stride=.62, spread=.10, y=.004):
    """Trail of bare feet along plan points."""
    k, left = 0, 0.0
    for (xa, za), (xb, zb) in zip(pts, pts[1:]):
        d = math.hypot(xb - xa, zb - za)
        t = left
        while t < d:
            u, nx, nz = t / d, -(zb - za) / d, (xb - xa) / d
            s = 1 if k % 2 else -1
            x, z, a = xa + (xb - xa) * u + nx * spread * s, za + (zb - za) * u + nz * spread * s, math.degrees(math.atan2(-(xb - xa), -(zb - za)))
            M = at(x, z, y + .0004 * (k % 5), a + rnd.uniform(-7, 7))
            lathe(M @ T((0, -size[1] * .30, 0)) @ Matrix.Diagonal((1, 1.15, 1, 1)), [(size[0] * .36, 0), (0, .0006)], MATS[mat], 14), lathe(M @ T((s * size[0] * -.05, size[1] * .16, 0)) @ Matrix.Diagonal((1, 1.25, 1, 1)), [(size[0] * .48, 0), (0, .0006)], MATS[mat], 14)
            lathe(M @ T((s * size[0] * .12, -size[1] * .08, 0)) @ Matrix.Diagonal((.62, 2.2, 1, 1)), [(size[0] * .40, 0), (0, .0006)], MATS[mat], 14)
            for i in range(5):
                lathe(M @ T((s * (-.42 + i * .20) * size[0], size[1] * (.42 - .025 * i * i * .5), 0)), [(size[0] * (.15 - .015 * i), 0), (0, .0006)], MATS[mat], 9)
            k += 1
            t += stride / 1
        left = t - d


def lilies(M, n=7):
    lathe(M, [(0, 0), (.075, 0), (.085, .02), (.06, .16), (.055, .26), (.075, .33), (.068, .33), (.048, .26), (.052, .03), (0, .03)], MATS["lglassT"], 28)
    q = kit.random.Random(2)
    for i in range(n):
        a, l = i * 2.4, q.uniform(.45, .72)
        tip = V(.26 * math.cos(a) * q.uniform(.5, 1), .26 * math.sin(a) * q.uniform(.5, 1), l)
        tube([M @ w for w in curve(V(.02 * math.cos(a), .02 * math.sin(a), .04), tip, V(0, 0, .08), 6)], .005, MATS["olive"])
        d = (tip.normalized() * .6 + V(math.cos(a) * .7, math.sin(a) * .7, .25)).normalized()
        B = M @ T(tip) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        for k in range(6):
            v, f = [], []
            for j in range(6):
                t = j / 5
                w = .034 * math.sin(math.pi * min(1, t * .93 + .06)) ** .8
                rr, z = .012 + .10 * t ** 2.2, .15 * t - .05 * t ** 4
                v += [(rr, -w, z), (rr + .006, 0, z - .004), (rr, w, z)]
            f = [(3 * j + e, 3 * j + 1 + e, 3 * j + 4 + e, 3 * j + 3 + e) for j in range(5) for e in (0, 1)]
            mesh("petal", v, f, B @ RZ(60 * k), MATS["lpetal"], True)
            tube([B @ V(0, 0, .02), B @ V(.03 * math.cos(k), .03 * math.sin(k), .13)], .0016, MATS["lcopper"])
        for j in range(3):
            c = V(0, 0, .1).lerp(tip, .3 + .2 * j)
            kit.add("spray", twig(j, 5, .14), M @ T(c) @ RZ(q.uniform(0, 360)) @ RX(55), None)


def extra():
    materials()
    if "lyellow" in MATS:
        return
    plain("lyellow", (.55, .33, .02), .5), plain("lleaf", (.50, .95, .50), .4, emit=2.6), plain("lpetal", (.86, .84, .78), .5), plain("ltop", (1, .93, .82), .3, emit=2.4), plain("lscreen", (.03, .10, .10), .2, emit=.6)


def room_intake():
    extra()
    # --- goods bay
    I.floor(-3.6, 4.2, 3.6, 9.1, "concfloor")
    Hb = 4.1
    E, W, S, N = (wall_frame(q, -3.5, 4.2, 3.5, 9.0) for q in "EWSN")
    conc(E, 0, 4.8, 0, Hb), conc(W, 0, 4.8, 0, Hb), conc(N, 0, 2.15, 0, Hb), conc(N, 4.85, 7, 0, Hb), conc(N, 2.15, 4.85, 2.85, Hb), conc(S, 0, 2.1, 0, Hb), conc(S, 4.9, 7, 0, Hb), conc(S, 2.1, 4.9, 2.8, Hb)
    for F, l in ((E, 4.8), (W, 4.8)):
        hazard(F, 0, l, .95)
    box(at(0, 0), (-3.6, -9.1, Hb), (3.6, -4.2, Hb + .2), MATS["concbase"])
    for z in (4.9, 6.5, 8.1):
        box(at(0, z), (-3.5, -.14, Hb - .38), (3.5, .14, Hb), MATS["concbase"], .02)
    for x, d, m in ((-3.05, .13, "rust"), (-2.68, .07, "lsteel"), (3.05, .10, "iron")):
        tube([at(x, 9, Hb - .55).translation, at(x, 4.2, Hb - .55).translation], d, MATS[m])
    for x in (-2.45, 2.45):                                                                 # lift: steel frame we look out of
        box(at(x * .55, 9.05), (-.12, -.16, 0), (.12, .16, 2.75), MATS["ironplate"], .02)
    box(at(0, 9.05), (-1.5, -.16, 2.62), (1.5, .16, 2.85), MATS["ironplate"], .02), hazard(at(0, 8.88), -1.2, 1.2, 2.66, .14, 0)
    box(at(0, 10), (-1.35, -.95, -.12), (1.35, .95, .0), MATS["ironplate"])
    for s in (-1, 1):
        box(at(s * 1.32, 10), (-.03, -.95, 0), (.03, .95, 2.7), MATS["bluemetal"])
        for i in range(5):
            tube([at(s * (1.18 - i * .035), 9.22 + i * .016, .05).translation, at(s * (1.18 - i * .035), 9.22 + i * .016, 2.6).translation], .012, MATS["iron"])
    # roller line with this week's delivery
    for x in (-2.82, -1.58):
        box(at(x, 6.95), (-.03, -1.5, .46), (.03, 1.5, .56), MATS["lsteel"], .006)
    for z in (5.6, 6.9, 8.25):
        for x in (-2.82, -1.58):
            box(at(x, z), (-.03, -.03, 0), (.03, .03, .46), MATS["lsteel"])
    for i in range(26):
        cylinder(at(-2.80, 5.52 + i * .115, .535) @ RY(90), .024, 1.2, MATS["lsteel"], n=12)
    tote(at(-2.2, 6.0, .56, 90)), tote(at(-2.2, 6.95, .56, 92)), tote(at(-2.2, 7.95, .56, 88) , True)
    tote(at(2.75, 8.2, 0, 4)), tote(at(2.75, 8.2, .455, -3)), tote(at(2.72, 8.18, .91, 7))
    put("hand_truck", (3.05, 6.9, 0, -90)), box(N @ T((1.05, -.05, 1.6)), (-.45, 0, -.3), (.45, .03, .3), MATS["lwhite"], .01), text(N @ T((1.05, -.056, 1.7)), "GREENWAY  B4", .11, MATS["lteal"], depth=.001), text(N @ T((1.05, -.056, 1.5)), "GOODS IN  /  TUESDAY", .06, MATS["ldark"], depth=.001)
    A.corpse("sit_hazmat", 3.12, 5.3, -92, pool=1.0), A.trace(2.2, 5.9, "drag0", .7, 40, length=2.0), A.mark(E @ T((1.15, -.01, .95)), "handdrag", .45), A.casings(1.2, 6.4, 7, .3)
    for x, z, e in ((-1.5, 6.9, 420), (2.3, 6.0, 150)):                                      # high-bay lamps
        lathe(at(x, z, 3.15), [(.27, 0), (.25, .10), (.10, .22), (.06, .34), (0, .34)], MATS["enamel"], 32), lathe(at(x, z, 3.17), [(0, 0), (.20, 0), (.18, .05), (0, .08)], MATS["bulb" if e > 200 else "opal"], 24), tube([at(x, z, 3.45).translation, at(x, z, Hb).translation], .012, MATS["iron"])
        lamp("SPOT", at(x, z, 3.1).translation, e, (1, .66, .34), .14, aim=at(x, z, 0).translation, angle=112, blend=.7)
    # --- decontamination tunnel
    y0, y1, w, h = -1.0, 4.2, 1.32, 2.5
    box(at(0, 0), (-w, -y1, -.1), (w, -y0, 0), MATS["lresin"]) if "lresin" in MATS else L.floor(-w, y0, w, y1, "lwhite")
    n = 7
    for i in range(n):
        z0 = y1 - .06 - i * (y1 - y0) / n
        z1 = z0 - (y1 - y0) / n
        for s in (-1, 1):
            a, b = min(s * w, s * (w + .2)), max(s * w, s * (w + .2))
            box(at(0, 0), (a, -z0 + .06, 0), (b, -z1 - .02, h - .25), MATS["lwhite"], .03), box(at(0, 0), (min(s * (w - .22), s * (w + .02)), -z0 + .06, h - .27), (max(s * (w - .22), s * (w + .02)), -z1 - .02, h - .02), MATS["lwhite"], .08)
            box(at(0, 0), (min(s * (w + .02), s * (w + .05)), -z0 - .02, .05), (max(s * (w + .02), s * (w + .05)), -z0 + .06, h - .1), MATS["lcove"])
            for q in (.45, 1.05, 1.65):
                M = at(s * w, (z0 + z1) / 2, q) @ RY(-90 * s)
                lathe(M, [(.05, 0), (.05, .012), (.022, .02), (.022, .05), (.034, .06), (.028, .085), (0, .085)], MATS["lsteel"], 18)
            tube([at(s * (w - .012), z0 - .06, 1.35).translation, at(s * (w - .012), z1 + .02, 1.35).translation], .012, MATS["lsteel"])
        box(at(0, 0), (-w, -z0 + .06, h), (w, -z1 - .02, h + .12), MATS["lwhite"], .03), box(at(0, 0), (-w + .15, -z0 - .02, h + .0), (w - .15, -z0 + .06, h + .03), MATS["lcove"])
        lathe(at(0, (z0 + z1) / 2, h) @ RX(180), [(.16, 0), (.16, .02), (.13, .035), (0, .035)], MATS["lsteel"], 30)
        lamp("AREA", at(0, z0, h - .03).translation, 26 if i else 40, L.WHITE, 1.3, aim=at(0, z0, 0).translation)
    for s in (-1, 1):                                                                       # gutters
        box(at(0, 0), (min(s * 1.05, s * 1.30), -y1, .001), (max(s * 1.05, s * 1.30), -y0, .004), MATS["black"])
        for i in range(86):
            box(at(s * 1.175, y0 + .03 + i * .06), (-.12, -.015, .002), (.12, .015, .012), MATS["lsteel"])
    F = at(0, 4.2)
    for s in (-1, 1):
        box(F, (min(s * 1.32, s * 1.62), -.10, 0), (max(s * 1.32, s * 1.62), .1, 2.8), MATS["ldark"], .02)
        hazard(F @ T((s * 1.47, 0, 0)) @ RY(90), -2.7, -.1, -.08, .16, -.105)
        for i in range(3):                                                                   # strip curtain, tied back
            K.tapered([F @ V(s * (1.24 - i * .07), .06 + i * .02, 2.5), F @ V(s * (1.25 - i * .04), .08, 1.5), F @ V(s * 1.27, .09, 1.15), F @ V(s * (1.24 - i * .05), .10, .15)], .07, .05, "lvinyl")
    box(F, (-1.62, -.10, 2.5), (1.62, .1, 2.85), MATS["ldark"], .02), text(F @ T((0, -.105, 2.67)), "ALL STAFF RINSE BEFORE ENTRY", .105, MATS["lcove"], depth=.001)
    flat(.2, 2.9, .003, 1.6, 1.9, "lfilm", 20), flat(-.4, .6, .003, 1.3, 2.2, "lfilm", 80)
    footmarks([(.25, 5.2), (.05, 3.0), (-.1, .8), (.1, -1.4), (.3, -3.1)])
    # --- lobby
    H = 3.7
    L.floor(-4, -9, 4, -1, "ltravF")
    E, W, S, N = (wall_frame(q, -4, -9, 4, -1) for q in "EWSN")
    for F, l in ((E, 8), (W, 8)):
        box(F, (0, -.02, 0), (l, .1, .10), MATS["ldark"]), box(F, (0, -.05, H - .16), (l, .02, H - .13), MATS["lwhite"])
    clad(W, 0, 8, .10, 1.8, "ltrav", 5), clad(W, 0, 8, 1.8, H, "ltrav", 5)
    clad(E, 0, 1.2, .1, H, "ltrav", 1), clad(E, 6.9, 8, .1, H, "ltrav", 1), slats(E, 1.2, 6.9, .1, H, .11, .05, .07)
    leaf(E @ T((3.0, -.09, 2.35)) @ RY(28), 1.7, .74), text(E @ T((4.65, -.09, 1.30)), "FEEL LIKE YOURSELF AGAIN.", .20, MATS["ltop"], depth=.01), lamp("AREA", E @ V(3.2, -.5, 2.4), 26, (.55, 1, .6), 1.0, aim=E @ V(3.4, -3, .4))
    for a, b in ((0, 2.65), (5.35, 8)):
        clad(S, a, b, .10, H, "lwhite", 2)
    clad(S, 2.65, 5.35, 2.62, H, "lwhite", 2)
    for a, b in ((0, 1.1), (6.9, 8)):
        clad(N, a, b, .1, H, "ltrav", 1)
    clad(N, 1.1, 6.9, 2.72, H, "lwhite", 4)
    for a, b in ((1.1, 2.9), (5.1, 6.9)):
        L.glazing(N, a, b, .12, 2.72, bay=.9), box(N, (a, .0, 0), (b, .16, .12), MATS["ldark"])
    gate(N @ T((4, 0, 0)), w=1.5, col="lamberD", label="ATRIUM", leaf="lglass", glow=0)
    tw = [twig(i) for i in range(4)]                                                         # the tree behind the glass
    for i in range(420):
        a, rr = rnd.uniform(0, 6.283), rnd.uniform(.3, 1) ** .6
        kit.add("spray", tw[i % 4], at(3.1 * rr * math.cos(a), -13.4, 2.0 + 1.5 * rr * math.sin(a)) @ T((0, rnd.uniform(-.8, .8), 0)) @ RZ(rnd.uniform(0, 360)) @ RX(rnd.uniform(0, 100)) @ I.S(1.3))
    K.tapered([at(.2, -13.4, -1).translation, at(0, -13.4, .4).translation, at(-.4, -13.4, 1.6).translation], .34, .14, "olivebark"), K.tapered([at(0, -13.4, .3).translation, at(.7, -13.3, 1.8).translation], .2, .07, "olivebark")
    quad(at(0, -16.5, 2), 16, 6, "lv4"), lamp("SPOT", at(0, -12.6, 6).translation, 900, L.WHITE, .2, aim=at(0, -13.4, 1).translation, angle=80), torus(at(0, -13.4, 3.9), 1.5, .03, "lhalo"), box(at(0, -11.5), (-6, -1.2, -.1), (6, 2, 0), MATS["lstone"]), L.balustrade([(-6, -11.9), (6, -11.9)])
    c = at(0, -4.8)
    el = Matrix.Diagonal((1.55, 1, 1, 1))
    lathe(c @ el @ T((0, 0, H)), [(1.55, 0), (1.55, .3), (0, .3)], MATS["lwhite"], 72), torus(c @ el @ T((0, 0, H + .1)), 1.5, .03, "lwarm", 72)
    v, k = [], 72                                                                            # ceiling with the oval opening
    for i in range(k):
        a = 2 * math.pi * i / k
        e = 1 / max(abs(math.cos(a)) / 4.0, abs(math.sin(a)) / 4.2)
        v += [(1.55 * 1.55 * math.cos(a), 1.55 * math.sin(a), H), (e * math.cos(a), e * math.sin(a), H)]
    mesh("ceiling", v, [(2 * i, 2 * i + 1, 2 * ((i + 1) % k) + 1, 2 * ((i + 1) % k)) for i in range(k)], c, MATS["lwhite"])
    torus(at(0, -5, 2.45) @ el, .80, .032, "lamb", 72), torus(at(0, -5, 2.50) @ el, .80, .05, "lcopper", 72)
    for a in (40, 140, 220, 320):
        a = math.radians(a)
        tube([at(1.24 * math.cos(a), -5 - .8 * math.sin(a), 2.5).translation, at(1.24 * math.cos(a), -5 - .8 * math.sin(a), H + .3).translation], .005, MATS["lcopper"])
    lamp("AREA", at(0, -5, 2.4).translation, 75, (1, .62, .30), 1.3, aim=at(0, -5, 0).translation).data.shape = "DISK"
    D = at(0, -5) @ Matrix.Diagonal((1.3, .5, 1, 1))                                         # the desk
    lathe(D, [(.80, 0), (.80, .08)], MATS["ldark"], 64), lathe(D, [(.82, .085), (.82, .105)], MATS["lwarm"], 64), lathe(D, [(0, .08), (.84, .08), (.93, .35), (.97, .75), (1.0, .98), (1.0, 1.0)], MATS["ltrav"], 64), lathe(D, [(1.0, 1.0), (1.02, 1.0), (1.02, 1.04), (.97, 1.045), (0, 1.045)], MATS["ltop"], 64)
    P = at(-.15, -4.72, 1.047, 0)
    for i in range(5):                                                                       # outline of a palm on the glowing top
        box(P @ T((-.052 + i * .026 + (-.012 if i == 0 else 0), .055 - abs(i - 2.4) * .011 - (.05 if i == 0 else 0), 0)) @ RZ((2 - i) * 7 + (24 if i == 0 else 0)), (-.010, 0, 0), (.010, .085, .001), MATS["ldark"], 0)
    lathe(P @ Matrix.Diagonal((1, 1.05, 1, 1)), [(.062, 0), (0, .001)], MATS["ldark"], 24)
    M = at(.62, -4.98, 1.045, -18)
    box(M, (-.16, -.05, 0), (.16, .10, .10), MATS["ldark"], .02), box(M @ T((0, 0, .1)) @ RX(-14), (-.20, 0, 0), (.20, .025, .34), MATS["ldark"], .012), box(M @ T((0, 0, .1)) @ RX(-14), (-.18, -.003, .02), (.18, .002, .32), MATS["lscreen"]), text(M @ T((0, 0, .1)) @ RX(-14) @ T((0, -.006, .215)), "WELCOME BACK", .038, MATS["lamb"], depth=.001), text(M @ T((0, 0, .1)) @ RX(-14) @ T((0, -.006, .12)), "PLACE HAND ON DESK", .020, MATS["lcove"], depth=.001)
    torus(M @ T((0, -.09, .035)) @ RX(12), .036, .010, "lamb", 28), lamp("POINT", M @ V(0, -.25, .25), 3, AMB, .05)
    # thirty-four pairs, waiting
    M = at(-3.55, -3.4, 0, 90)
    box(M, (-1.4, -.26, .44), (1.4, .28, .51), MATS["lwalnutT"], .015)
    for x in (-1.36, 0, 1.36):
        box(M, (x - .03, -.22, 0), (x + .03, .25, .44), MATS["ldark"], .006)
    box(M, (-1.36, .22, .40), (1.36, .24, .42), MATS["lwarm"])
    k = 0
    for row, (y, cnt) in enumerate(((.10, 11), (-.20, 11), (-.55, 12))):
        for i in range(cnt):
            x = -1.27 + i * 2.54 / (cnt - 1)
            if abs(x) < .06 and row < 2:
                x += .09
            g = M @ V(x, y, 0)
            m = ("rubber", "panelwood", "lleather", "linen", "lwhite", "clothB")[(i * 5 + row * 3) % 6]
            for e in (-.052, .052):
                q = M @ V(x + e, y, 0)
                A.shoe(q.x, -q.y, 90 + rnd.uniform(-5, 5), m, .92)
            box(M @ T((x, y - .165, 0)) @ RX(-14), (-.026, 0, 0), (.026, .002, .055), MATS["lwhite"]), text(M @ T((x, y - .165, 0)) @ RX(-14) @ T((0, -.002, .03)), f"{k + 1:02d}", .026, MATS["ldark"], depth=.0005)
            k += 1
    M = at(3.55, -2.2, 0, -90)
    box(M, (-.55, -.24, .38), (.55, .26, .45), MATS["lwalnutT"], .012), box(M, (-.5, -.15, 0), (.5, .2, .38), MATS["ldark"]), A.garment(3.5, -2.55, "clothB", 20, .45, .7)
    box(at(3.5, -7.6), (-.24, -.24, 0), (.24, .24, .92), MATS["ltrav"], .01), lilies(at(3.5, -7.6, .92), 8), lamp("SPOT", at(2.9, -6.9, 3.6).translation, 130, L.WARM, .06, aim=at(3.5, -7.6, 1.2).translation, angle=32, blend=.6)
    for x in (-3.4, 3.4):
        lamp("SPOT", at(x, -4.6 if x < 0 else -3, H - .1).translation, 45, L.WARM, .06, aim=at(x * 1.12, -3.4, 0).translation, angle=60, blend=.8)
    put("potted_plant_01", (-3.4, -8.3), s=1.3)
    A.trace(.8, -2.2, "spatter1", .5, 30), A.mark(at(1.05, -4.62, .75, 12), "handdrag", .30)
    F = E @ T((0, 0, 0))


I.ROOMS["intake"], I.WEATHER["intake"] = room_intake, dict(dust=.30, grime=.45, fade=.05, tune={**TUNE, "concfloor": (.4, 1, .1), "concbase": (.3, 1, .1), "ltop": None})
I.CAMERAS.update(intake1=((.55, 1.30, 9.75), (-.25, 1.22, 2.0), 23), intake2=((-3.05, 2.65, -1.25), (-.45, .55, -6.0), 19))
I.WALK["intake"] = [[-3.4, 4.2, 3.4, 9], [-1.2, -1, 1.2, 4.2], [-3.9, -8.9, 3.9, -1]]
I.FLOOR_Y["intake"] = lambda x, z: 0.0
grade.LOOKS["intake"] = dict(target=.13, fog=.008, sat=.92)


# ================================================================ the cold wing
def cold_materials():
    if "lrime" in MATS:
        return
    m, n = new_mat("lrime")
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    h = n.math("ADD", n.math("MULTIPLY", n.noise(pos, 9, 6), .6), n.math("MULTIPLY", n.noise(pos, 60, 3), .4))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(n.ramp(h, .35, .6), (.42, .52, .60, 1), (.80, .87, .92, 1)), "Roughness": .55, "Normal": n.new("ShaderNodeBump", {"Height": h, "Strength": .8, "Distance": .03}).outputs[0]}))
    m, n = new_mat("liceF")                                                                  # dark resin under patches of frost
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    p = n.math("ADD", n.math("MULTIPLY", n.noise(pos, .42, 4), .65), n.math("MULTIPLY", n.noise(pos, 7, 8), .35))
    fr = n.ramp(p, .42, .68)
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(fr, (.030, .042, .050, 1), (.27, .34, .39, 1)), "Roughness": n.new("ShaderNodeMix", {0: fr, 2: .06, 3: .55}).outputs[0], "Normal": n.new("ShaderNodeBump", {"Height": p, "Strength": .25, "Distance": .02}).outputs[0]}))
    m, n = new_mat("lwhiteC")                                                                # wall panels, rime growing down from the ceiling and up from the floor
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    z = n.new("ShaderNodeSeparateXYZ", {0: pos}).outputs[2]
    far = n.math("ABSOLUTE", n.math("SUBTRACT", z, 1.35))
    fr = n.ramp(n.math("ADD", n.math("MULTIPLY", far, .55), n.noise(pos, 4, 9)), 1.0, 1.3)
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(fr, (.34, .38, .40, 1), (.76, .84, .90, 1)), "Roughness": n.new("ShaderNodeMix", {0: fr, 2: .22, 3: .65}).outputs[0]}))
    plain("lblue", (.55, .80, 1), .4, emit=7), plain("lblueD", (.5, .78, 1), .4, emit=1.2)


def icicles(a, b, n, lo=.05, hi=.32):
    """Row of icicles under a line between two world points."""
    for _ in range(n):
        p, l = a.lerp(b, rnd.random()), rnd.uniform(lo, hi) * rnd.uniform(.4, 1)
        cylinder(T(p) @ RX(180), .008 + l * .055, l, MATS["lice"], .001, 7)


def room_cold():
    extra(), cold_materials()
    H, x0, x1 = 3.0, -7.8, 7.8
    I.floor(x0, -3.9, x1, 3.9, "liceF")
    N, S, W, E = (wall_frame(q, x0, -3.9, x1, 3.9) for q in "NSWE")
    for F, l in ((N, 15.6), (S, 15.6), (W, 7.8)):
        clad(F, 0, l, .12, 1.0, "lwhiteC"), box(F, (0, .01, 1.0), (l, .06, 1.025), MATS["lv1"]), clad(F, 0, l, 1.03, H, "lwhiteC"), box(F, (0, -.02, 0), (l, .1, .12), MATS["ldark"])
    for a, b in ((0, .35), (2.25, 5.55), (7.45, 7.8)):
        clad(E, a, b, 0, H, "lwhiteC", 1)
    for a, col, ice, t in ((1.3, "lline", True, "EXIT TO ATRIUM"), (6.5, "lline", False, "NO EXIT")):
        clad(E, a - .95, a + .95, 2.6, H, "lwhiteC", 1), gate(E @ T((a, 0, 0)), col=col, label=t, ice=ice, reader=ice, glow=.6)
        for s in (-1, 1):
            clad(E, min(a + s * .95, a + s * .9), max(a + s * .95, a + s * .9), 0, 2.6, "lwhiteC", 1)
    box(at(0, 0), (x0, -3.9, H + .3), (x1, 3.9, H + .4), MATS["ldark"])
    for i in range(14):
        x = x0 + i * 1.2
        box(at(x, 0), (-.05, -3.9, H), (.05, 3.9, H + .24), MATS["lwhite"], .01)
    for z, s in ((2.6, 1), (-2.6, -1)):                                                      # corridor lights: only a few still run
        for i in range(13):
            x, on = x0 + .6 + i * 1.2, i in ((3, 8) if s > 0 else (2, 7, 11))
            box(at(x, z), (-.42, -.16, H + .05), (.42, .16, H + .10), MATS["lblue" if on else "tubeoff"])
            if on:
                lamp("AREA", at(x, z, H + .02).translation, 46, (.72, .88, 1), .7, aim=at(x, z, 0).translation)
    for z, r, y in ((3.55, .09, 2.72), (3.34, .05, 2.80), (-3.55, .11, 2.70), (-3.30, .05, 2.78)):   # refrigerant lines, thick with rime
        tube([at(x0, z, y).translation, at(x1, z, y).translation], r, MATS["lrime"]), icicles(at(x0, z, y - r * .8).translation, at(x1, z, y - r * .8).translation, 60, .04, .30)
        for i in range(7):
            cylinder(at(x0 + .9 + i * 2.3, z, y) @ RY(90), r + .035, .05, MATS["lsteel"], n=20)
    for F, l, m in ((N, 15.6, 6), (S, 15.6, 6), (W, 7.8, 3)):                               # ribs and a bumper rail
        for i in range(m + 1):
            x = min(max(l * i / m, .08), l - .08)
            box(F, (x - .07, -.11, 0), (x + .07, .05, H), MATS["lwhite"], .02), box(F, (x - .008, -.116, .2), (x + .008, -.10, H - .5), MATS["lblueD" if i % 2 else "ldark"])
    box(N, (.3, -.07, .78), (15.3, -.02, .90), MATS["lsteel"], .012)
    for x, h in ((-2.25, 1.25), (-1.72, 1.05)):                                             # nitrogen flasks
        lathe(at(x, -3.52), [(.20, 0), (.24, .05), (.24, h - .3), (.17, h - .12), (.07, h - .06), (.07, h), (.10, h + .01), (.10, h + .06), (0, h + .08)], MATS["lwhite"], 36), lathe(at(x, -3.52), [(.246, h * .45), (.246, h * .45 + .09)], MATS["lteal"], 36), tube([at(x, -3.52, h + .06).translation, at(x + .1, -3.6, h + .5).translation, at(x + .1, -3.62, 2.7).translation], .018, MATS["lrime"])
    # the glass store
    a0, b0 = -4.6, 7.8
    for s in (-1, 1):
        F = at(a0, s * 1.33, 0, 0) if s > 0 else at(b0, s * 1.33, 0, 180)
        box(F, (0, 0, 0), (12.4, .16, .42), MATS["lwhite"], .01), box(F, (0, -.006, .30), (12.4, .02, .315), MATS["lv1"]), box(F, (0, 0, 2.72), (12.4, .16, H + .2), MATS["lwhite"], .01)
        L.glazing(F, 0, 12.4, .45, 2.72, bay=1.55)
        for i in range(8):                                                                   # rime creeping into the corners of the panes
            for q in (0, 1):
                a = i * 1.55 + .03 + q * 1.49
                rr, m = rnd.uniform(.5, 1.2), 9
                for zc, d in ((.46, 1), (2.70, -1)):
                    v = [(a, .072, zc)] + [(a + (1 - 2 * q) * rr * math.cos(1.57 * k / m) * rnd.uniform(.75, 1.1), .072, zc + d * rr * math.sin(1.57 * k / m) * rnd.uniform(.75, 1.1)) for k in range(m + 1)]
                    mesh("rime", v, [(0, k + 1, k + 2) for k in range(m)], F, MATS["lrimeG"])
    F = at(a0 - .02, 1.33, 0, 90)
    box(F, (0, 0, 0), (2.66, .16, .42), MATS["lwhite"], .01), box(F, (0, 0, 2.72), (2.66, .16, H + .2), MATS["lwhite"], .01), L.glazing(F, 0, 2.66, .45, 2.72, bay=1.33)
    R = F @ T((1.03, 0, 1.12))                                                               # hatch where a sample waits for its owner
    box(R, (-.30, -.16, -.30), (.30, .14, .30), MATS["lwhite"], .03), box(R, (-.21, -.168, -.21), (.21, -.10, .21), MATS["ldark"], .02), box(R, (-.17, -.175, -.17), (.17, -.12, .17), MATS["black"], .01)
    for a, b in (((-.215, -.215), (.215, -.20)), ((-.215, .20), (.215, .215)), ((-.215, -.215), (-.20, .215)), ((.20, -.215), (.215, .215))):
        box(R, (a[0], -.176, a[1]), (b[0], -.166, b[1]), MATS["lline"])
    box(R, (-.17, -.24, -.18), (.17, -.12, -.165), MATS["lsteel"], .004), lamp("POINT", R @ V(0, -.32, .05), 10, L.TEAL, .05), text(R @ T((0, -.165, .25)), "SAMPLE RETURN", .045, MATS["ldark"], depth=.001), box(R, (-.16, .0, -.8), (.16, .1, -.3), MATS["lwhite"], .02)
    k = 0
    for i in range(14):                                                                      # forty-one drawers and the control unit
        for j in range(3):
            x, z = -3.6 + i * .80, .06 + j * .46
            M = at(x, .46, z)
            live = i == 5 and j == 1
            box(M, (0, .02, 0), (.80, .92, .46), MATS["ldark"])
            if live:
                box(M, (.03, -.42, .03), (.77, -.36, .43), MATS["lwhite"], .012), box(M, (.05, -.40, .05), (.75, .1, .08), MATS["lsteel"]), box(M, (.05, -.38, .05), (.08, .05, .30), MATS["lsteel"]), box(M, (.72, -.38, .05), (.75, .05, .30), MATS["lsteel"]), box(M, (.09, -.35, .10), (.71, .05, .13), MATS["ltop"])
                box(M, (.25, -.44, .33), (.55, -.42, .36), MATS["lsteel"], .004), text(M @ T((.40, -.425, .20)), "04", .20, MATS["lteal"], depth=.002), lamp("POINT", M @ V(.4, -.12, .36), 45, L.WHITE, .06), box(M, (.10, -.425, .06), (.70, -.418, .075), MATS["lcove"])
                continue
            for d in (0, 1):
                Q = M if not d else M @ T((.80, .94, 0)) @ RZ(180)
                box(Q, (.015, -.02, .015), (.785, .05, .445), MATS["lwhiteC"], .012), box(Q, (.25, -.045, .33), (.55, -.02, .36), MATS["lsteel"], .004), box(Q, (.69, -.024, .36), (.72, -.018, .39), MATS["tubeoff"])
                if not d:
                    k += 1
                    text(Q @ T((.40, -.022, .19)), "TEMP" if i == 13 and j == 2 else f"{k + (k >= 4):02d}", .10, MATS["lgrey"], depth=.001)
    box(at(0, 0), (-3.62, -.47, 1.43), (7.62, .48, 1.48), MATS["lrime"], .02)
    lamp("SPOT", at(.85, 1.05, 2.95).translation, 2400, (.85, .94, 1), .05, aim=at(.8, .62, .7).translation, angle=46, blend=.5), box(at(.8, 1.0), (-.3, -.08, 2.93), (.3, .08, 2.97), MATS["lblue"])
    for x in (-3.4, 4.6):
        lamp("AREA", at(x, 0, 2.9).translation, 60, (.45, .72, 1), 1.4, aim=at(x, 0, 0).translation)
    for x in (-2, 2.6, 6.4):
        box(at(x, -1.0), (-.5, -.05, 2.9), (.5, .05, 2.95), MATS["lblueD"])
    # west end: the dial
    D = W @ T((4.8, -.03, 1.55))
    lathe(D @ RX(90), [(.46, 0), (.46, .05), (.40, .07), (.385, .055), (0, .055)], MATS["lsteel"], 56), lathe(D @ RX(90), [(.375, .058), (0, .058)], MATS["lamberD"], 56), lathe(D @ RX(90), [(.05, .06), (.05, .10), (0, .10)], MATS["ldark"], 24)
    for a, t in ((-120, "-20"), (0, "+4"), (120, "+30")):
        c, q = math.sin(math.radians(a)), math.cos(math.radians(a))
        text(D @ T((c * .27, -.062, q * .27)), t, .095, MATS["ldark"], depth=.001)
    for i in range(41):
        a = math.radians(-130 + i * 6.5)
        box(D @ RY(math.degrees(a)) @ T((0, -.062, .35)), (-.003, -.001, -.012 if i % 5 else -.03), (.003, .001, .015), MATS["ldark"])
    box(D @ RY(-120) @ T((0, -.085, 0)), (-.010, -.006, -.06), (.010, .006, .24), MATS["enamelred"]), lamp("AREA", D @ V(0, -.30, 0), 26, L.AMBER, .6, aim=D @ V(0, -2.5, -.9))
    box(D, (-.42, -.04, -.74), (.42, .02, -.54), MATS["lwhite"], .01), text(D @ T((0, -.043, -.61)), "CLEAR THE CORRIDOR", .055, MATS["enamelred"], depth=.001), text(D @ T((0, -.043, -.69)), "BEFORE RAISING TEMPERATURE", .035, MATS["ldark"], depth=.001)
    M = at(-7.42, 1.8, 0, 90)                                                                # log desk
    box(M, (-.6, -.24, 0), (.6, .28, .88), MATS["lwhite"], .02), box(M @ T((0, 0, .88)) @ RX(6), (-.62, -.27, 0), (.62, .28, .04), MATS["ldark"], .01), L.display(M @ T((-.22, .12, .92)), "screen0", energy=5, col=L.AMBER), put("desk_lamp_arm_01", at(-7.55, 2.25, .92, 90), s=.7)
    # what is left of the shift
    box(S @ T((5.4, -.03, 1.85)), (-1.15, 0, -.07), (1.15, .03, .07), MATS["lwalnut"], .01)
    for i in range(6):
        P = S @ T((4.45 + i * .38, -.03, 1.85))
        tube([P @ V(0, 0, 0), P @ V(0, -.08, -.02), P @ V(0, -.10, .03)], .008, MATS["lsteel"]), text(P @ T((0, -.002, .045)), str(i + 1), .035, MATS["lwhite"], depth=.001)
        if i == 4:
            q, v = kit.random.Random(4), []
            for zz, w, d in ((0, .07, .05), (-.06, .20, .10), (-.18, .25, .14), (-.45, .24, .15), (-.75, .27, .17), (-1.0, .29, .18)):
                v.append((zz, w, d))
            vv, k = [], 20
            for zz, w, d in v:
                vv += [(w * math.cos(2 * math.pi * e / k) * (1 + .06 * math.sin(5 * e)), -.13 + d * .7 * math.sin(2 * math.pi * e / k) * (1 + .1 * math.sin(3 * e + zz * 9)), zz) for e in range(k)]
            o = mesh("parka", vv, [(j * k + e, j * k + (e + 1) % k, (j + 1) * k + (e + 1) % k, (j + 1) * k + e) for j in range(5) for e in range(k)], P, MATS["lyellow"], True)
            o.modifiers.new("s", "SUBSURF").render_levels = 2
            for e in (-1, 1):
                K.tapered([P @ V(e * .20, -.13, -.14), P @ V(e * .30, -.15, -.42), P @ V(e * .29, -.17, -.74)], .085, .06, "lyellow"), K.tapered([P @ V(e * .29, -.17, -.72), P @ V(e * .285, -.17, -.80)], .068, .066, "clothC")
            K.tapered([P @ V(-.12, -.12, -.03), P @ V(0, -.17, -.10), P @ V(.12, -.12, -.03)], .06, .06, "clothC")
    M = at(4.6, 3.58, 0, 180)
    box(M, (-1.0, -.24, .40), (1.0, .26, .47), MATS["lwalnutT"], .012), box(M, (-.95, -.15, 0), (.95, .2, .06), MATS["ldark"])
    for x in (-.9, .9):
        box(M, (x - .03, -.2, 0), (x + .03, .22, .4), MATS["ldark"])
    put("rubber_boots", (5.3, 3.5, 0, 170)), A.garment(3.9, 3.5, "clothB", 10, .47, .7), put("korean_fire_extinguisher_01", (-7.55, 3.6, 0, 45))
    footmarks([(-5.4, -3.2), (-6.6, -2.7), (-6.2, -1.6), (-5.3, -2.3), (-6.0, -3.1), (-5.0, -2.0), (-4.4, -3.0)], (.15, .36), "lwet", .8, .15)
    M = at(-1.6, 3.35, 0, 78)                                                                # a trolley left where it stopped
    put("industrial_storage_cart", (-2.6, 3.45, 0, 90), s=.9) if False else tote(at(-2.4, 3.5, 0, 86)), tote(at(-2.4, 3.5, .455, 93))
    A.shaft((.85, 2.95, 1.05), (.8, .5, .6), .06, .55, (.6, .8, 1), .10)


I.ROOMS["cold"], I.WEATHER["cold"] = room_cold, dict(dust=.10, grime=.25, fade=.0, tune={**TUNE, "liceF": None, "lwhiteC": None, "lrime": None})
I.CAMERAS.update(cold1=((-7.55, 1.62, 3.45), (1.0, .82, 1.15), 27), cold2=((7.45, 1.45, -3.62), (-6.0, 1.1, -1.4), 30))
I.WALK["cold"] = [[-7.8, 1.3, 7.8, 3.9], [-7.8, -3.9, -4.6, 3.9], [-7.8, -3.9, 7.8, -1.3]]
I.FLOOR_Y["cold"] = lambda x, z: 0.0
grade.LOOKS["cold"] = dict(target=.12, fog=.02, sat=.9)


# ================================================================ printed matter
def prints():
    """Papers and handwriting for these rooms, drawn once into the print folder and registered as materials."""
    from PIL import Image, ImageDraw, ImageFont
    base = "/usr/share/fonts/truetype/"
    path = lambda n: next(iter(sorted(__import__("pathlib").Path("/usr/share/fonts").rglob(n))), None)
    ft = lambda n, z: ImageFont.truetype(str(path(n)), z)
    HAND, SAN, BOLD, TYPE = "Carlito-Italic.ttf", "Carlito-Regular.ttf", "Carlito-Bold.ttf", "FreeMono.ttf"
    q = kit.random.Random(9)

    def hand(im, x, y, s, z, col, slope=0.0):
        for ch in s:
            g = Image.new("L", (z * 2, z * 2))
            ImageDraw.Draw(g).text((z // 2, z // 3), ch, font=ft(HAND, int(z * q.uniform(.92, 1.08))), fill=255)
            g = g.rotate(q.uniform(-7, 7), resample=Image.BICUBIC)
            im.paste(col, (int(x - z // 2), int(y - z // 3 + q.uniform(-.04, .04) * z)), g)
            x += ft(HAND, z).getlength(ch) * 1.06
            y += slope * z
    jobs = {}

    def notes():
        im = Image.new("RGBA", (1500, 1500), (30, 34, 40, 0))
        rows = ("Temp 36.9   pulse 88   resp 18", "Subject 04. Tolerates second dose. No fever.", "Subject 04. Refuses lunch. Asked for the window.", "S. 04 slept 6 h. Drew a boat.", "He asked me what day it is.", "He says this is like a submarine.", "Built him a sunrise. He laughed.", "He counts the steps in the corridor. 41.", "No dose today. I said the pump was broken.", "17 today. Cake. Candles not allowed.", "He is taller than me now.", "He knocked. Three, then two.", "He did not call me today.")
        for i, t in enumerate(rows):
            hand(im, 60 + q.randint(0, 40), 40 + i * 108, t, 74 - i, (24, 40, 74, 235) if i < 4 else (28, 30, 34, 235), q.uniform(-.004, .002))
        return im

    def paper(w=840, h=1188, c=(236, 233, 224)):
        im = Image.new("RGB", (w, h), c)
        return im, ImageDraw.Draw(im)

    def form():
        im, d = paper()
        d.rectangle((0, 0, 840, 26), fill=(20, 84, 84)), d.text((60, 70), "GREENWAY RESEARCH", font=ft(BOLD, 34), fill=(20, 84, 84)), d.text((60, 120), "APPLICATION TO WITHDRAW A SUBJECT", font=ft(BOLD, 42), fill=(20, 20, 24))
        for i, t in enumerate(("Subject        04", "Applicant      E. VOSS, liaison", "Relation       (left blank)", "Reason         He is seventeen.", "Date           1998")):
            d.text((60, 240 + i * 62), t, font=ft(TYPE, 32), fill=(30, 30, 34)), d.line((60, 288 + i * 62, 780, 288 + i * 62), fill=(150, 150, 146), width=2)
        for i in range(8):
            d.line((60, 620 + i * 34, 780 - q.randint(0, 200), 620 + i * 34), fill=(176, 174, 168), width=9)
        g = Image.new("RGBA", (760, 170), (0, 0, 0, 0))
        e = ImageDraw.Draw(g)
        e.rectangle((6, 6, 752, 160), outline=(178, 24, 20, 230), width=10), e.text((380, 84), "INSUFFICIENT RIGHTS", font=ft(BOLD, 70), fill=(178, 24, 20, 230), anchor="mm")
        g = g.rotate(9, expand=True, resample=Image.BICUBIC)
        im.paste(g, (30, 910), g)
        return im

    def consent():
        im, d = paper()
        d.text((420, 90), "VOLUNTARY PARTICIPATION", font=ft(BOLD, 48), fill=(20, 84, 84), anchor="mm"), d.text((420, 150), "Statement of consent", font=ft(SAN, 36), fill=(40, 40, 44), anchor="mm")
        for i in range(17):
            d.line((80, 230 + i * 36, 760 - q.randint(0, 160) * (i % 5 == 4), 230 + i * 36), fill=(168, 166, 160), width=8)
        d.text((80, 930), "I came here by my own choice.", font=ft(BOLD, 36), fill=(20, 20, 24)), d.line((80, 1080, 620, 1080), fill=(20, 20, 24), width=4), d.text((80, 1090), "Signature", font=ft(SAN, 28), fill=(70, 70, 74))
        return im

    def beans():
        im, d = paper(600, 600, (232, 214, 110))
        for i, t in enumerate(("TUESDAY NIGHT", "beans are for the", "transport crew.", "Hands off!  - M.")):
            hand(im, 50, 70 + i * 110, t, 72, (30, 34, 60))
        return im

    def kid17():
        im, d = paper(900, 700, (240, 236, 222))
        for i in range(60):
            x = q.randint(0, 900)
            d.line((x, 470 + q.randint(-10, 200), x + q.randint(60, 190), 470 + q.randint(-10, 200)), fill=(50, 110 + q.randint(-20, 30), 170), width=q.randint(6, 12))
        d.pieslice((330, 300, 600, 600), 180, 360, fill=(240, 160, 50))
        for i in range(9):
            a = math.pi * (1 + (i + .5) / 9)
            d.line((465 + 160 * math.cos(a), 450 + 160 * math.sin(a), 465 + 230 * math.cos(a), 450 + 230 * math.sin(a)), fill=(240, 160, 50), width=12)
        d.rectangle((120, 380, 260, 470), fill=(214, 90, 110)), d.rectangle((140, 330, 240, 380), fill=(246, 214, 222))
        for x in (160, 190, 220):
            d.line((x, 330, x, 290), fill=(60, 80, 160), width=8), d.ellipse((x - 8, 268, x + 8, 292), fill=(250, 180, 40))
        hand(im, 40, 30, "OCTOBER 4", 92, (170, 40, 40)), hand(im, 40, 140, "I AM 17 !!", 110, (40, 70, 160))
        return im

    def ferry():
        im, d = paper(800, 1000)
        d.rectangle((0, 0, 800, 120), fill=(24, 52, 92)), d.text((400, 60), "HOLLIN BAY FERRIES", font=ft(BOLD, 58), fill=(240, 236, 220), anchor="mm"), d.text((50, 150), "PIER 3 - MAINLAND       autumn 1998", font=ft(BOLD, 34), fill=(20, 20, 30))
        for i in range(12):
            d.text((60, 220 + i * 58), f"{5 + i:02d}:{(i * 17) % 60:02d}      {6 + i:02d}:{(i * 17 + 40) % 60:02d}      {'daily' if i % 3 else 'not Sun'}", font=ft(TYPE, 34), fill=(30, 30, 36))
        d.ellipse((40, 210, 330, 270), outline=(190, 30, 30), width=7)
        return im

    def tickets():
        im, d = paper(600, 520, (226, 206, 160))
        for y in (0, 265):
            d.rectangle((8, y + 8, 592, y + 247), outline=(150, 50, 40), width=6), d.text((36, y + 30), "ONE WAY", font=ft(BOLD, 76), fill=(150, 50, 40)), d.text((36, y + 120), "PIER 3 to MAINLAND", font=ft(BOLD, 42), fill=(40, 34, 30)), d.text((36, y + 180), ("ADULT", "YOUTH")[y > 0], font=ft(TYPE, 40), fill=(40, 34, 30))
        return im

    def knock():
        im = Image.new("RGBA", (700, 420), (40, 40, 44, 0))
        d = ImageDraw.Draw(im)
        for x in (70, 140, 210, 400, 470):
            for k in range(5):
                d.line((x + q.randint(-4, 4), 50 + q.randint(-6, 6), x + q.randint(-6, 6) + 8, 240 + q.randint(-6, 6)), fill=(40, 40, 46, 200), width=4)
        hand(im, 60, 290, "it's me", 96, (40, 40, 46, 220))
        return im

    def hours():
        im, d = paper(700, 170, (236, 230, 206))
        hand(im, 24, 14, "ON 7 in the morning", 62, (30, 40, 90)), hand(im, 24, 86, "OFF 9 at night", 62, (30, 40, 90))
        return im

    def sunrise():
        import numpy as np
        w, h = 1200, 800
        y, x = np.mgrid[0:h, 0:w] / np.array([h, w]).reshape(2, 1, 1)
        hz = .56
        sky = np.stack([.98 - .55 * (hz - y).clip(0) ** .8, .62 - .52 * (hz - y).clip(0) ** .9 + .0 * y, .38 + .35 * (hz - y).clip(0)], -1)
        sun = np.exp(-(((x - .62) * 1.5) ** 2 + (y - hz + .02) ** 2) / .012)[..., None]
        halo = np.exp(-(((x - .62) * 1.5) ** 2 + (y - hz + .02) ** 2) / .10)[..., None]
        r = np.random.default_rng(3)
        from scipy.ndimage import gaussian_filter as g, zoom
        cl = sum(g(r.normal(0, 1, (h, w)), (3 * k, 26 * k)) * k * 2.4 for k in (2, 5, 10))
        cl = np.clip(cl * 3, -.35, .8)[..., None] * (y < hz)[..., None]
        sky = sky + halo * np.array([.25, .18, .02]) + cl * np.array([.16, .02, .02]) * 1.6
        d = ((y - hz) / (1 - hz)).clip(0, 1)
        wav = sum(np.sin(2 * np.pi * (x * f + p + .4 * np.sin(9 * x + f)) + 90 / (d + .12)) for f, p in ((7, .1), (13, .5), (23, .3))) / 3
        sea = np.stack([.30 - .20 * d, .26 - .10 * d, .32 - .06 * d], -1) + (wav[..., None] * .10 + .02) * np.array([1.2, .8, .6]) * (1 - .4 * d[..., None])
        path_ = np.exp(-((x - .62) / (.03 + .13 * d)) ** 2)[..., None] * (wav[..., None] * .5 + .55)
        sea = sea + path_ * np.array([1.0, .62, .28])
        im = np.where((y < hz)[..., None], sky + sun * np.array([1, .85, .55]), sea).clip(0, 1)
        return Image.fromarray((im * 255).astype("uint8"))
    for n, fn in dict(lab_notes=notes, lab_knock=knock).items():
        f = I.PRINTS / f"{n}.png"
        if not f.exists():
            fn().save(f)
        if "mk_" + n not in MATS:
            m, t = new_mat("mk_" + n)
            i = t.new("ShaderNodeTexImage", {"Vector": t.new("ShaderNodeTexCoord").outputs["UV"]}, image=kit.bpy.data.images.load(str(f), check_existing=True), extension="CLIP")
            t.surface(t.new("ShaderNodeMixShader", {0: i.outputs[1], 1: t.new("ShaderNodeBsdfTransparent").outputs[0], 2: t.new("ShaderNodeBsdfDiffuse", {"Color": i.outputs[0]}).outputs[0]}))
    for n, fn in dict(lab_form=form, lab_consent=consent, lab_beans=beans, lab_kid17=kid17, lab_ferry=ferry, lab_tickets=tickets, lab_hours=hours, lab_sunrise=sunrise).items():
        f = I.PRINTS / f"{n}.jpg"
        if not f.exists():
            fn().save(f, quality=92)
        if n == "lab_sunrise":
            MATS.pop(n, None)
            I.printed(n, f.name, .3, 1.0, emit=3.2, dirt=0)
        else:
            I.printed(n, f.name, .8, .75)


# ================================================================ the lounge under the sea
def big_chain(x, z, y0, y1, r=.21, t=.055):
    n = int((y1 - y0) / (r * 1.75))
    for i in range(n):
        M = at(x + .05 * math.sin(i * .5), z, y0 + (i + .5) * (y1 - y0) / n) @ RZ(90 * (i % 2) + 14) @ RX(90) @ Matrix.Diagonal((.66, 1.18, 1, 1))
        torus(M, r, t, "lchain", 20)
        if i % 2:
            box(M, (-r * .9, -.03, -.03), (r * .9, .03, .03), MATS["lchain"])


def club_chair(M, mat="lleather"):
    """Dining chair: leather shell on copper legs, facing +y."""
    box(M, (-.24, -.22, .43), (.24, .24, .50), MATS[mat], .03)
    v, f, n = [], [], 10
    for i in range(n + 1):
        a = math.radians(200 + 140 * i / n)
        for rr, z in ((.25, .47), (.275, .84), (.30, .84), (.285, .47)):
            v.append((rr * math.cos(a) * .98, rr * math.sin(a) + .03, z + (.03 * math.sin(math.pi * i / n) if z > .6 else 0)))
    for i in range(n):
        f += [(4 * i + k, 4 * i + (k + 1) % 4, 4 * i + 4 + (k + 1) % 4, 4 * i + 4 + k) for k in range(4)]
    f += [(0, 1, 2, 3), (4 * n + 3, 4 * n + 2, 4 * n + 1, 4 * n)]
    mesh("shell", v, f, M, MATS[mat], False)
    for x in (-1, 1):
        for y in (-1, 1):
            tube([M @ V(x * .19, y * .17, .44), M @ V(x * .235, y * .22, 0)], .011, MATS["lcopper"])


def setting(M, seed):
    """One lunch, facing +y: plate, folded napkin, glass, a slice of lemon pie."""
    q = kit.random.Random(seed)
    lathe(M @ T((0, .20, 0)), [(0, .004), (.075, .004), (.125, .018), (.128, .022), (.075, .010), (0, .010)], MATS["porcelain"], 32)
    for i in range(3):
        a = q.uniform(0, 6)
        lathe(M @ T((.03 * math.cos(a + i * 2), .20 + .03 * math.sin(a + i * 2), .010)), [(.030, 0), (.026, .014), (0, .020)], MATS[("lleaf2", "paper", "lleather")[i]], 10)
    box(M @ T((-.20, .19, 0)) @ RZ(q.uniform(-4, 4)), (-.045, -.085, 0), (.045, .085, .012), MATS["linen2"], .005)
    for x, w in ((.155, .008), (.175, .006)):
        box(M, (x - w / 2, .11, 0), (x + w / 2, .29, .003), MATS["lsteel"])
    lathe(M @ T((.13, .37, 0)), [(.030, 0), (.034, .10), (.032, .10), (.028, .004), (0, .004)], MATS["lglassT"], 20), lathe(M @ T((.13, .37, 0)), [(.028, .005), (.031, q.uniform(.03, .08)), (0, q.uniform(.03, .08))], MATS["lfluid"], 16)
    P = M @ T((-.13, .38, 0))
    lathe(P, [(0, .003), (.05, .003), (.075, .012), (0, .008)], MATS["porcelain"], 24), mesh("pie", [(0, -.05, .01), (-.035, .04, .01), (.035, .04, .01), (0, -.05, .045), (-.035, .04, .05), (.035, .04, .05)], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], P @ RZ(q.uniform(0, 360)), MATS["lpie"])


def sea(F, w, z0, z1, depth=5.0):
    """Harbour floor behind a thick pane in wall frame F (window from x=0 to w)."""
    m, n = new_mat("lsea")
    uv = n.new("ShaderNodeSeparateXYZ", {0: n.new("ShaderNodeTexCoord").outputs["UV"]}).outputs
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    k = n.math("MULTIPLY", n.math("POWER", n.math("ADD", n.math("MULTIPLY", uv[1], .9), .08), 1.8), n.math("ADD", .55, n.math("MULTIPLY", n.noise(n.new("ShaderNodeVectorMath", {0: pos, 1: (1, .9, .18)}, operation="MULTIPLY").outputs[0], 1.2, 5), .9)))
    n.surface(n.new("ShaderNodeEmission", {"Color": n.mix(uv[1], (.02, .16, .13, 1), (.16, .62, .46, 1)), "Strength": n.math("MULTIPLY", k, 1.25)}))
    quad(F @ T((w / 2, depth, 2.4)), w + 9, 7.5, "lsea")
    v, k = [], 26
    from mathutils import noise
    for i in range(k + 1):
        for j in range(k + 1):
            x, y = -3 + (w + 6) * i / k, .35 + (depth - .4) * j / k
            v.append((x, y, z0 - .45 + .28 * noise.noise(V(x * .7, y * .9, 3)) + .08 * noise.noise(V(x * 3, y * 3, 1)) + .05 * j / k))
    mesh("seabed", v, [(i * (k + 1) + j, (i + 1) * (k + 1) + j, (i + 1) * (k + 1) + j + 1, i * (k + 1) + j + 1) for i in range(k) for j in range(k)], F, MATS["lsilt"], True)
    for x, y, r in ((-1.3, 3.6, .22), (w + .9, 4.0, .24), (w * .82, 4.4, .20)):                 # pier piles
        cylinder(F @ T((x, y, z0 - 1)), r, 7, MATS["lpile"], r * .9, 18)


def room_lounge():
    extra(), prints()
    plain("lpie", (.80, .60, .16), .4), plain("lleaf2", (.10, .20, .05), .5), plain("linen2", (.62, .60, .55), .8), plain("lchain", (.050, .045, .030), .7, .3), plain("lsilt", (.09, .12, .08), .9), plain("lpile", (.035, .05, .035), .9), plain("lcream", (.62, .57, .48), .5)
    m, n = new_mat("lcaust")                                                                 # moving water, thrown on the ceiling
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    w = n.new("ShaderNodeVectorMath", {0: pos, 1: n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeTexNoise", {"Vector": pos, "Scale": 1.1}).outputs[1], 1: (.9, .9, .9)}, operation="MULTIPLY").outputs[0]}, operation="ADD").outputs[0]
    ridge = lambda sc: n.math("POWER", n.math("SUBTRACT", 1.0, n.math("ABSOLUTE", n.math("SUBTRACT", n.math("MULTIPLY", n.noise(w, sc, 1), 2.0), 1.0))), 16.0)
    fall = n.ramp(n.new("ShaderNodeSeparateXYZ", {0: pos}).outputs[0], .8, -5.6)
    n.surface(n.new("ShaderNodeAddShader", {0: n.new("ShaderNodeEmission", {"Color": (.30, .95, .74, 1), "Strength": n.math("MULTIPLY", n.math("MULTIPLY", ridge(1.5), n.math("ADD", .3, ridge(2.6))), n.math("MULTIPLY", fall, .55))}).outputs[0], 1: n.new("ShaderNodeBsdfTransparent").outputs[0]}))
    H = 3.3
    L.floor(-5.9, -3.9, 5.9, 3.9, "ltravF")
    I.flat(-1.6, .6, .003, 6.2, 3.7, "lstone")
    W, S = wall_frame("W", -5.9, -3.9, 5.9, 3.9), wall_frame("S", -5.9, -3.9, 5.9, 3.9)
    N, C, N2, E = at(-5.9, -3.9), at(2.5, -3.9, 0, -90), at(2.5, -.5), at(5.9, -.5, 0, -90)
    base = lambda F, a, b: (box(F, (a, -.02, 0), (b, .1, .10), MATS["ldark"]), box(F, (a, .02, .10), (b, .05, .115), MATS["lwarmD"]))
    clad(N, 0, 1.6, .12, H, "ltrav", 1), slats(N, 1.6, 6.8, .12, H, .11, .05, .07), clad(N, 6.8, 8.4, .12, H, "ltrav", 1), clad(S, 0, 11.8, .12, 2.1, "ltrav", 7), clad(S, 0, 11.8, 2.1, H, "ltrav", 7), clad(C, 0, 3.4, .12, H, "lwalnut", 3), clad(N2, 0, 3.4, .12, H, "ltrav", 2)
    clad(E, 0, 1.1, .12, H, "ltrav", 1), clad(E, 3.1, 4.4, .12, H, "ltrav", 1), clad(E, 1.1, 3.1, 2.6, H, "ltrav", 1)
    for F, a, b in ((N, 0, 8.4), (S, 0, 11.8), (C, 0, 3.4), (N2, 0, 3.4), (E, 0, 1.1), (E, 3.1, 4.4)):
        base(F, a, b)
    gate(E @ T((2.1, 0, 0)), label="ATRIUM", glow=.4)
    # the window: five metres of sea behind twenty centimetres of glass
    a, b, z0, z1 = .55, 5.55, .42, 2.85                                                       # along the west wall from the south end
    clad(W, 0, a - .1, .12, H, "ltrav", 1), clad(W, b + .1, 7.8, .12, H, "ltrav", 2), clad(W, a - .1, b + .1, .0, z0 - .1, "ltrav", 4), clad(W, a - .1, b + .1, z1 + .1, H, "ltrav", 4)
    for lo, hi in (((a - .14, z0 - .14), (a, z1 + .14)), ((b, z0 - .14), (b + .14, z1 + .14)), ((a, z0 - .14), (b, z0)), ((a, z1), (b, z1 + .14))):
        box(W, (lo[0], -.10, lo[1]), (hi[0], .42, hi[1]), MATS["lcopper"], .02)
    for i in range(24):
        t = i / 23
        for z in (z0 - .07, z1 + .07):
            cylinder(W @ T((a + (b - a) * t, -.10, z)) @ RX(90), .022, .012, MATS["lsteel"], n=6)
    for y in (.10, .34):
        mesh("pane", [(a, y, z0), (b, y, z0), (b, y, z1), (a, y, z1)], [(0, 1, 2, 3)], W, MATS["lglass"])
    sea(W @ T((a, 0, 0)), b - a, z0, z1)
    big_chain(-8.0, 1.55, -.2, 5.2)
    A.corpse("float_man", -7.55, 2.55, 60, y=1.95, seed=4)                                    # only the feet show under the lintel
    lamp("AREA", W @ V((a + b) / 2, .75, 2.0), 260, (.22, .95, .70), 2.6, aim=W @ V((a + b) / 2, -3, .6)), lamp("SPOT", W @ V((a + b) / 2, 1.5, 4.8), 500, (.4, 1, .8), .4, aim=W @ V((a + b) / 2, 2.4, 0), angle=100)
    # ceiling: walnut coffers in a pale frame
    box(at(0, 0), (-5.95, -3.95, H + .22), (5.95, 3.95, H + .3), MATS["lwalnut"])
    for i in range(6):
        x = -5.9 + i * 2.36
        box(at(x, 0), (-.13, -3.9, H - .02), (.13, 3.9, H + .24), MATS["lcream"], .012)
    for z in (-3.9, -1.3, 1.3, 3.9):
        box(at(0, z), (-5.9, -.13, H), (5.9, .13, H + .24), MATS["lcream"], .012)
    for i in range(5):
        for zc in (-2.6, 0, 2.6):
            x = -5.9 + (i + .5) * 2.36
            for s in (-1, 1):
                box(at(x, zc), (s * 1.02 - .012, -1.1, H + .15), (s * 1.02 + .012, 1.1, H + .17), MATS["lwarmD"])
    quad(at(-3.4, 0, H - .035) @ RX(90), 5.0, 7.7, "lcaust"), quad(S @ T((9.2, -.02, 1.8)), 5.0, 2.8, "lcaust")
    # the long table
    M = at(-1.6, .6)
    box(M, (-2.3, -.6, .70), (2.3, .6, .755), MATS["lwalnutT"], .012)
    for x in (-1.75, 1.75):
        box(M, (x - .05, -.42, .0), (x + .05, .42, .70), MATS["lcopper"], .01)
    box(M, (-1.7, -.03, .25), (1.7, .03, .33), MATS["lwalnut"], .01)
    k = 0
    for i in range(6):
        for s in (0, 180):
            x = -1.90 + i * .76
            Q = at(-1.6 + x, .6 + (.6 if s == 0 else -.6), .757, s)
            setting(Q, k), club_chair(at(-1.6 + x, .6 + (.78 if s == 0 else -.78), 0, s))
            k += 1
    for s, rot in ((-1, -90), (1, 90)):
        Q = at(-1.6 + s * 2.3, .6, .757, rot)
        setting(Q, k), club_chair(at(-1.6 + s * 2.48, .6, 0, rot))
        k += 1
    for i, x in enumerate((-2.9, -1.0, .2)):                                                  # water jug, lemons, flowers
        if i == 1:
            lathe(at(x, .6, .757), [(0, 0), (.06, 0), (.13, .05), (.15, .08), (.14, .08), (.06, .012), (0, .012)], MATS["lcopper"], 32)
            for j in range(5):
                lathe(at(x + .06 * math.cos(j * 1.3), .6 + .06 * math.sin(j * 1.3), .80 + .02 * (j % 2)) @ RX(70) @ RZ(j * 50), [(0, -.045), (.012, -.04), (.030, -.015), (.030, .015), (.010, .04), (0, .046)], MATS["lpie"], 14)
        else:
            lathe(at(x, .6, .757), [(0, 0), (.05, 0), (.06, .08), (.04, .2), (.05, .25), (.045, .25), (.034, .2), (.05, .08), (0, .01)], MATS["lglassT"], 24)
    for x in (-3.1, -1.6, -.1):                                                               # copper pendants
        lathe(at(x, .6, 1.95), [(.20, 0), (.205, .012), (.16, .13), (.05, .22), (.03, .30), (0, .30)], MATS["lcopper"], 40), lathe(at(x, .6, 1.965), [(.185, 0), (.15, .11), (0, .13)], MATS["opal"], 32), tube([at(x, .6, 2.25).translation, at(x, .6, H + .2).translation], .006, MATS["ldark"])
        lamp("SPOT", at(x, .6, 1.94).translation, 95, (1, .70, .40), .10, aim=at(x, .6, 0).translation, angle=125, blend=.55)
    # signing desk
    M = at(-1.8, -3.35)
    box(M, (-1.1, -.35, .98), (1.1, .35, 1.03), MATS["marbletop"], .008), box(M, (-1.02, -.27, .10), (1.02, .33, .98), MATS["ltrav"], .01), box(M, (-1.0, -.29, .93), (1.0, -.27, .945), MATS["lwarm"]), box(M, (-.95, -.2, 0), (.95, .3, .1), MATS["ldark"])
    text(N @ T((4.1, -.10, 2.35)), "VOLUNTARY REGISTRATION", .17, MATS["lcopper"], depth=.01), text(N @ T((4.1, -.10, 2.10)), "YOUR NAME IS ENOUGH", .075, MATS["lcopper"], depth=.006)
    for i in range(6):
        flat(-1.75, -3.42, 1.032 + i * .003, .21, .297, "lab_consent", 180 + rnd.uniform(-5, 5) if False else rnd.uniform(-5, 5))
    flat(-1.42, -3.30, 1.033, .21, .297, "lab_consent", -14), box(at(-2.25, -3.45, 1.03, 8), (-.13, -.18, 0), (.13, .18, .05), MATS["lab_consent"] if False else MATS["linen2"])
    cylinder(at(-1.55, -3.36, 1.046, 62) @ RX(90), .007, .14, MATS["lcopper"], .005, 12), lathe(at(-1.30, -3.52, 1.03), [(.035, 0), (.035, .012), (.012, .03), (.012, .05), (0, .05)], MATS["lcopper"], 20), tube([at(-1.55, -3.36, 1.05).translation, at(-1.47, -3.40, 1.034).translation, at(-1.40, -3.50, 1.034).translation, at(-1.30, -3.52, 1.06).translation], .003, MATS["lcopper"])
    I.bankers_lamp(at(-2.55, -3.5, 1.03, 10)), lamp("SPOT", at(-1.75, -2.7, 3.2).translation, 130, L.WARM, .05, aim=at(-1.75, -3.4, 1).translation, angle=46, blend=.6)
    # the founder's typewriter under its cover, lid lifted, and the locker
    M = at(-4.45, -3.3)
    box(M, (-.38, -.34, 0), (.38, .34, .82), MATS["ltrav"], .012), box(M, (-.42, -.38, .82), (.42, .38, .86), MATS["lcopper"], .008), I.typewriter(M @ T((0, 0, .86)) @ RZ(180) if False else M @ T((0, 0, .86)))
    for a_, b_ in (((-.40, .33, .86), (.40, .345, 1.42)), ((-.40, -.34, .86), (-.388, .34, 1.42)), ((.388, -.34, .86), (.40, .34, 1.42))):
        box(M, a_, b_, MATS["lglass"])
    text(M @ T((0, -.385, .84)), "THE FIRST CONSENT WAS TYPED ON THIS MACHINE", .022, MATS["ink"], depth=.001), lamp("SPOT", at(-4.45, -2.9, 3.2).translation, 90, L.WARM, .04, aim=at(-4.45, -3.3, .9).translation, angle=30, blend=.5)
    M = at(-5.55, -1.55, 0, 90)
    box(M, (-.46, -.28, .06), (.46, .30, .56), MATS["lwhite"], .03), box(M, (-.40, -.22, 0), (.40, .25, .06), MATS["ldark"]), box(M, (-.465, -.285, .40), (.465, .305, .415), MATS["ldark"]), box(M, (-.09, -.31, .34), (.09, -.27, .46), MATS["lsteel"], .01), box(M, (-.30, -.284, .22), (.30, -.279, .23), MATS["lline"])
    # coffee corner on the east wall of the long room
    M = at(2.17, -2.9, 0, -90)
    box(M, (-.72, -.30, .08), (.72, .30, .90), MATS["lwalnut"], .01), box(M, (-.75, -.33, .90), (.75, .32, .94), MATS["marbletop"], .008), box(M, (-.7, -.24, 0), (.7, .3, .08), MATS["ldark"])
    G = M @ T((.05, .02, .94))
    box(G, (-.27, -.18, .04), (.27, .22, .12), MATS["ldark"], .015), box(G, (-.27, .02, .12), (.27, .22, .46), MATS["lsteel"], .02), box(G, (-.27, -.20, .34), (.27, .22, .48), MATS["lcopper"], .025), box(G, (-.24, -.19, .118), (.24, 0, .124), MATS["lsteel"])
    for x in (-.12, .12):
        cylinder(G @ T((x, -.12, .28)), .032, .06, MATS["lsteel"], n=20), tube([G @ V(x, -.14, .30), G @ V(x, -.27, .28)], .013, MATS["ldark"])
    for i in range(5):
        lathe(G @ T((-.2 + i * .1, .05, .48)), [(.022, 0), (.034, .055), (.031, .055), (.02, .004), (0, .004)], MATS["porcelain"], 18)
    A.picture(G @ T((-.13, -.205, .41)), "lab_beans", .12, -4), lathe(M @ T((-.5, -.05, .94)), [(.030, 0), (.040, .10), (.037, .10), (.028, .004), (0, .004)], MATS["linen2"], 18), lathe(M @ T((.52, .05, .94)), [(.06, 0), (.06, .2), (.03, .24), (0, .24)], MATS["lglassT"], 20)
    box(C, (.4, -.24, 1.75), (1.6, -.0, 1.78), MATS["lcopper"], .004), box(C, (.42, -.22, 1.742), (1.58, -.19, 1.75), MATS["lwarm"]), lamp("AREA", C @ V(1.0, -.25, 1.72), 14, L.WARM, .8, aim=C @ V(1.0, -.3, .9))
    for i in range(9):
        lathe(C @ T((.5 + i * .125, -.12, 1.78)), [(.028, 0), (.040, .07), (.036, .07), (.024, .004), (0, .004)], MATS["porcelain"], 16)
    # sideboard by the door
    M = at(4.4, 3.52, 0, 180)
    box(M, (-.9, -.33, .12), (.9, .35, .76), MATS["lwalnut"], .012), box(M, (-.92, -.35, .76), (.92, .35, .79), MATS["marbletop"], .006), box(M, (-.8, -.2, 0), (.8, .25, .12), MATS["ldark"])
    for x in (-.3, .3):
        box(M, (x - .003, -.335, .14), (x + .003, -.32, .74), MATS["ldark"])
    for i in range(12):
        lathe(M @ T((-.55, 0, .79 + i * .010)), [(0, 0), (.08, 0), (.135, .014), (.13, .016), (0, .004)], MATS["porcelain"], 28)
    lathe(M @ T((.62, .05, .79)), [(.07, 0), (.10, .10), (.05, .24), (.065, .30), (.055, .30), (.04, .24), (0, .02)], MATS["ltrav"], 28)
    tw = [twig(i) for i in range(3)]
    for i in range(14):
        kit.add("spray", tw[i % 3], M @ T((.62, .05, 1.06)) @ RZ(i * 137) @ RX(rnd.uniform(8, 50)) @ I.S(rnd.uniform(1.0, 1.5)))
    I.painting(S @ T((1.6, -.01, 1.75)), 1.15, .85), lamp("SPOT", S @ V(1.5, -1.0, 3.2), 60, L.WARM, .05, aim=S @ V(1.5, 0, 1.3), angle=50, blend=.7)
    # two seats at the glass, one still turned to the sea
    put("modern_arm_chair_01", (-4.55, 2.95, 0, -70)), A.garment(-4.2, 3.05, "clothB", 40, .42, .6) if False else None
    put("potted_plant_02", (-5.45, 3.45), s=1.0) if False else None
    L.planter(at(5.45, 0.05, 0, 90) if False else at(3.3, -.22), 1.3, .4, .5)


I.ROOMS["lounge"], I.WEATHER["lounge"] = room_lounge, dict(dust=.12, grime=.25, fade=.0, tune={**TUNE, "marbletop": (.05, .1, 0), "ltop": None})
I.CAMERAS.update(lounge1=((5.55, 1.05, 3.05), (-5.4, 1.12, .55), 27), lounge2=((-5.6, 2.15, 3.3), (-.8, .75, -2.6), 23))
I.WALK["lounge"] = [[-5.9, -3.9, 2.5, 3.9], [2.5, -.5, 5.9, 3.9]]
I.FLOOR_Y["lounge"] = lambda x, z: 0.0
grade.LOOKS["lounge"] = dict(target=.14, fog=.006, sat=1.0)


# ================================================================ Voss's suite
def room_voss():
    extra(), prints()
    cloth = lambda nm, a, b, c, sz: None
    if "lplaid" not in MATS:                                                                 # checked quilt
        m, n = new_mat("lplaid")
        p = n.new("ShaderNodeSeparateXYZ", {0: n.new("ShaderNodeTexCoord").outputs["Object"]}).outputs
        st = lambda v, w, q: n.math("LESS_THAN", n.math("FRACT", n.math("DIVIDE", v, w)), q)
        c = n.mix(n.math("MULTIPLY", st(p[0], .22, .5), .6), (.42, .10, .06, 1), (.06, .09, .20, 1))
        c = n.mix(n.math("MULTIPLY", st(p[1], .22, .5), .5), c, (.52, .40, .22, 1))
        c = n.mix(n.math("MAXIMUM", st(p[0], .22, .06), st(p[1], .22, .06)), c, (.60, .52, .38, 1))
        n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": .9, "Sheen Weight": .3}))
        plain("lpine", (.42, .25, .12), .45), plain("lcap", (.70, .10, .06), .3, emit=1.6), plain("lstem", (1, .78, .5), .4, emit=3), plain("lcream", (.62, .57, .48), .5), plain("lwallK", (.40, .44, .42), .7), plain("ltape", (.45, .40, .25), .6), plain("lrug", (.16, .22, .28), .95), plain("lstar", (.7, .95, .5), .5, emit=.9)
    H = 2.9
    L.floor(-3.9, -2.9, .6, 2.9, "lfloor2"), L.floor(.6, -2.9, 3.9, 2.9, "floorwood" if False else "lwalnutT")
    N, S, W, E = (wall_frame(q, -3.9, -2.9, 3.9, 2.9) for q in "NSWE")
    clad(N, 0, 4.5, .1, .98, "lgrey", 4), box(N, (0, .01, .98), (4.5, .06, 1.005), MATS["lline"]), clad(N, 0, 4.5, 1.01, H, "lwhite", 4), clad(S, 3.3, 7.8, .1, .98, "lgrey", 4), box(S, (3.3, .01, .98), (7.8, .06, 1.005), MATS["lline"]), clad(S, 3.3, 7.8, 1.01, H, "lwhite", 4)
    g = 1.7                                                                                   # door centre along the west wall, from the south end
    for a, b in ((0, g - .99), (g + .99, 5.8)):
        clad(W, a, b, .1, H, "lwhite", max(1, round((b - a) / 1.3)))
    clad(W, g - .99, g + .99, 2.64, H, "lwhite", 1), gate(W @ T((g, 0, 0)), label="ATRIUM", glow=.45, reader=False)
    for F, a, b in ((N, 4.6, 7.8), (S, 0, 3.2), (E, 0, 5.8)):                                  # her half: painted boards, a pine rail
        clad(F, a, b, .1, 1.05, "lpine", round((b - a) / .16)), box(F, (a, -.05, 1.05), (b, .05, 1.10), MATS["lpine"], .008), box(F, (a, 0, 1.10), (b, .12, H), MATS["lwallK"])
    for F, l in ((N, 7.8), (S, 7.8), (W, g - .99), (E, 5.8)):
        box(F, (0, -.02, 0), (l, .1, .1), MATS["ldark"])
    box(at(0, 0), (-3.95, -2.95, H + .2), (3.95, 2.95, H + .3), MATS["ldark"])
    for i in range(5):
        box(at(-3.9 + i * 1.125, 0), (-.05, -2.9, H), (.05, 2.9, H + .2), MATS["lwhite"], .01)
    box(at(-1.7, -1.2), (-1.0, -.10, H - .02), (1.0, .10, H + .03), MATS["lcove"]), lamp("AREA", at(-1.7, -1.2, H - .06).translation, 55, L.WHITE, 1.4, aim=at(-1.7, -1.4, 0).translation)
    box(at(-1.7, 1.4), (-1.0, -.10, H - .02), (1.0, .10, H + .03), MATS["tubeoff"])
    box(at(0, 0), (.65, -2.9, H), (3.9, 2.9, H + .05), MATS["lwallK"])
    for i in range(34):                                                                       # paper stars on his ceiling
        x, z, z_ = rnd.uniform(.9, 3.7), rnd.uniform(-2.7, 2.6), rnd.uniform(.02, .045)
        lathe(at(x, z, H - .004) @ RZ(rnd.uniform(0, 72)), [(z_, 0), (0, -.001)], MATS["lstar"], 5)
    # the glass wall with her notes
    F = at(.6, .9, 0, 90)
    L.glazing(F, 0, 3.8, .06, 2.72, bay=1.9), box(F, (0, 0, 2.72), (5.8 - 2.0, .16, H + .1), MATS["ldark"]), box(at(.6, 2.6), (-.08, -.32, 0), (.08, .32, H), MATS["lwhite"], .01), box(at(.6, 1.6), (-.08, -.72, 2.4), (.08, .72, H), MATS["lwhite"], .01)
    A.mark(at(.52, -.03, 1.42, -90), "lab_notes", 1.72, 0, .004)
    # her desk
    M = at(-2.2, -2.32)
    box(M, (-1.2, -.40, .72), (1.2, .42, .76), MATS["lwalnutT"], .01)
    for x in (-1.12, 1.12):
        box(M, (x - .04, -.34, 0), (x + .04, .38, .72), MATS["lsteel"], .006)
    box(M, (.35, -.30, .30), (1.0, .36, .70), MATS["lwhite"], .012), L.display(M @ T((-.75, .15, .76)) @ RZ(14), "screen1", energy=6, col=L.TEAL), box(M, (-.98, -.22, .76), (-.52, -.06, .785), MATS["lwhite"], .008), I.bankers_lamp(M @ T((-.05, .18, .76)))
    papers(-2.4, -2.42, .764, 2, .05, ("doc1", "doc2")), flat(-1.75, -2.5, .765, .21, .297, "lab_form", 6), put("binder_notebook", (-2.95, -2.6, .76, 20)) , lathe(at(-1.95, -2.62, .76), [(.034, 0), (.038, .09), (.034, .09), (.03, .004), (0, .004)], MATS["porcelain"], 20)
    P = M @ T((.82, .02, .76))                                                                # printer, still feeding
    box(P, (-.24, -.18, 0), (.24, .20, .20), MATS["lwhite"], .02), box(P, (-.20, -.20, .06), (.20, -.17, .10), MATS["black"]), box(P, (-.16, .10, .20), (.16, .22, .40), MATS["lwhite"], .01), cylinder(P @ T((.18, -.182, .15)) @ RX(90), .009, .004, MATS["lred"], n=10)
    quad(P @ T((0, -.27, .05)) @ RX(-58), .21, .26, "lab_form", bend=.03, seg=5)
    for i in range(15):
        a = i / 14
        flat(-1.38 + rnd.gauss(0, .13 + .17 * a), -1.78 + .72 * a + rnd.gauss(0, .10), .004 + i * .0013, .21, .297, "lab_form", rnd.uniform(-50, 50), seg=4, bend=rnd.uniform(.003, .016))
    put("GreenChair_01", (-2.35, -1.55, 0, 200)) if False else None
    C_ = at(-2.45, -1.45, 0, 25)                                                              # her chair, pushed back; a cardigan on it
    lathe(C_, [(.27, .05), (.27, .07), (.03, .10), (.03, .42), (.05, .43), (0, .43)], MATS["lsteel"], 5), box(C_, (-.24, -.23, .43), (.24, .23, .50), MATS["lseat"], .035), box(C_ @ T((0, -.24, .50)) @ RX(8), (-.22, -.03, .06), (.22, .03, .50), MATS["lseat"], .03), box(C_, (-.02, -.25, .40), (.02, -.21, .6), MATS["lsteel"])
    B = N @ T((.85, -.012, 1.62))                                                             # board: timetable, two tickets
    box(B, (-.62, -.012, -.42), (.62, .0, .42), MATS["cork"]), box(B, (-.65, -.02, -.45), (.65, -.004, -.42), MATS["lwalnut"]), box(B, (-.65, -.02, .42), (.65, -.004, .45), MATS["lwalnut"])
    A.picture(B @ T((-.33, -.012, .02)), "lab_ferry", .42, -2), A.picture(B @ T((.12, -.012, .12)), "lab_tickets", .27, 5), A.picture(B @ T((.44, -.012, -.12)), "photo2", .20, -6), A.picture(B @ T((.14, -.012, -.22)), "doc3", .17, 3)
    M = at(-3.6, -.6, 0, 90)                                                                  # low shelf
    box(M, (-.7, -.25, 0), (.7, .27, .78), MATS["lwhite"], .012)
    for x in (-.35, .35):
        box(M, (x - .30, -.262, .10), (x + .30, -.25, .72), MATS["lgrey"], .006), box(M, (x - .06, -.275, .60), (x + .06, -.26, .615), MATS["lsteel"])
    put("decorative_book_set_01", M @ T((-.42, .05, .78))), put("standing_picture_frame_01", M @ T((.45, .1, .78)) @ RZ(10))
    A.mark(W @ T((g - 1.42, -.004, 1.45)), "lab_knock", .42)                                  # pencil marks by the door
    # his room
    M = at(3.2, -1.75)                                                                        # pine bed, head to the north
    for y, h in ((.95, 1.02), (-.98, .62)):
        box(M, (-.52, y - .03, 0), (.52, y + .03, h), MATS["lpine"], .02)
    for x in (-.50, .50):
        box(M, (x - .02, -.98, .22), (x + .02, .95, .40), MATS["lpine"], .01)
    box(M, (-.47, -.95, .30), (.47, .93, .48), MATS["linen2"] if "linen2" in MATS else MATS["linen"], .05), box(M @ T((0, .68, .47)) @ RX(8), (-.32, -.18, 0), (.32, .18, .12), MATS["lcream"], .05)
    v, k = [], 30
    from mathutils import noise
    for i in range(k + 1):
        for j in range(k + 1):
            x, y = (i / k - .5) * 1.26, -.99 + 1.35 * j / k
            fold = .10 * max(0, 1 - abs(y - .30) / .10) * (1 + .3 * math.sin(6 * x))
            drop = max(0, abs(x) - .50)
            v.append((math.copysign(min(abs(x), .515 + .02 * math.sin(9 * y)), x), y, .50 + .018 * noise.noise(V(x * 5, y * 5, 2)) + fold - drop * 1.9))
    mesh("quilt", v, [(i * (k + 1) + j, (i + 1) * (k + 1) + j, (i + 1) * (k + 1) + j + 1, i * (k + 1) + j + 1) for i in range(k) for j in range(k)], M, MATS["lplaid"], True)
    M = at(2.35, -2.62)                                                                       # stool with the mushroom lamp
    box(M, (-.24, -.22, .46), (.24, .22, .50), MATS["lpine"], .012)
    for x in (-.19, .19):
        for y in (-.17, .17):
            box(M, (x - .02, y - .02, 0), (x + .02, y + .02, .46), MATS["lpine"])
    lathe(M @ T((-.05, 0, .50)), [(.055, 0), (.045, .03), (.035, .10), (.040, .17), (0, .17)], MATS["lstem"], 28), lathe(M @ T((-.05, 0, .50)), [(.03, .145), (.125, .150), (.135, .175), (.115, .235), (.065, .275), (0, .287)], MATS["lcap"], 36)
    for a, h, rr in ((-90, .22, .121), (-40, .245, .10), (-140, .25, .098), (0, .20, .13), (-70, .272, .06)):
        t = math.radians(a)
        lathe(M @ T((-.05 + rr * math.cos(t), rr * math.sin(t), .50 + h)), [(0, -.012), (.016, 0), (0, .010)], MATS["lcream"], 12)
    lamp("POINT", M @ V(-.05, -.02, .60), 16, (1, .58, .28), .06), lamp("POINT", M @ V(-.05, -.22, .84), 12, (1, .50, .26), .08)
    for nme, x, z, w, t in (("kid0", 6.35, 1.42, .30, -3), ("kid1", 6.78, 1.38, .30, 4), ("kid2", 7.22, 1.45, .30, -2), ("lab_kid17", 6.92, 1.86, .46, 2)):
        A.picture(N @ T((x, -.002, z)), nme, w, t)
        box(N @ T((x, -.012, z + w * .36)) @ RY(t), (-.03, 0, -.012), (.03, .002, .012), MATS["ltape"])
    F = E @ T((3.15, 0, 1.58))                                                                # the false window
    quad(F @ T((0, -.03, 0)), 1.62, 1.08, "lab_sunrise")
    for lo, hi in (((-.90, -.63), (.90, -.53)), ((-.90, .53), (.90, .63)), ((-.90, -.63), (-.80, .63)), ((.80, -.63), (.90, .63)), ((-.022, -.55), (.022, .55)), ((-.82, -.018), (.82, .018))):
        box(F, (lo[0], -.085, lo[1]), (hi[0], 0, hi[1]), MATS["lcream"], .01)
    box(F, (-.96, -.16, -.67), (.96, 0, -.63), MATS["lcream"], .01), lamp("AREA", F @ V(0, -.12, 0), 75, (1, .60, .32), 1.3, aim=F @ V(-.2, -3, -1.1))
    I.curtain(F @ T((-.98, -.10, 0)), .34, -.80, .72, "lcurt" if "lcurt" in MATS else "lace", 4), I.curtain(F @ T((.98, -.10, 0)), .34, -.80, .72, "lcurt" if "lcurt" in MATS else "lace", 4)
    tube([F @ V(.88, -.03, -.62), F @ V(.96, -.03, -.9), F @ V(1.0, -.03, -1.40), F @ V(1.55, -.03, -1.42)], .007, MATS["ldark"])
    for z in (-.86, -1.2):
        box(F @ T((.985, -.032, z)) @ RY(70), (-.012, -.008, -.06), (.012, .0, .06), MATS["ltape"])
    A.picture(F @ T((.62, -.0, -.78)), "lab_hours", .34, 2)
    M = at(2.2, 2.52, 0, 180)                                                                 # toy chest with the things he kept
    box(M, (-.8, -.25, .04), (.8, .30, .56), MATS["lpine"], .015), box(M, (-.82, -.27, .56), (.82, .31, .60), MATS["lpine"], .012), text(M @ T((0, -.255, .30)), "S U B M A R I N E", .085, MATS["lteal"], depth=.001)
    put("rubber_duck_toy", M @ T((-.55, .05, .60)) @ RZ(20)), put("football", M @ T((.55, .08, .60))) , put("cassette_player", M @ T((-.18, .1, .60)))
    lathe(at(2.05, .35, .003), [(.78, 0), (.78, .010), (0, .012)], MATS["lrug"], 48)
    for a in (.66, .5):
        torus(at(2.05, .35, .012), a, .012, "lcream", 48)
    S_ = at(1.65, .55, .02, 30)                                                               # a cardboard submarine on the rug
    lathe(S_ @ T((-.32, 0, .11)) @ RY(90), [(0, 0), (.06, .02), (.10, .12), (.10, .46), (.05, .60), (0, .64)], MATS["ltape"], 20), box(S_, (-.08, -.04, .19), (.08, .04, .32), MATS["ltape"], .01), tube([S_ @ V(.04, 0, .31), S_ @ V(.04, 0, .42), S_ @ V(.10, 0, .42)], .010, MATS["enamelred"])
    A.shoe(2.75, -.55, 175, "linen", .9), A.shoe(2.62, -.52, 188, "linen", .9)


I.ROOMS["voss"], I.WEATHER["voss"] = room_voss, dict(dust=.12, grime=.25, fade=.0, tune={**TUNE, "lpine": (.05, .15, 0), "lcream": (.05, .15, 0)})
for _k in [k for k in I.CAMERAS if k.startswith("voss")]:
    del I.CAMERAS[_k]
I.CAMERAS.update(voss1=((-3.55, 1.55, 2.6), (1.7, 1.15, -1.05), 24), voss2=((3.55, 2.35, 2.35), (1.9, .55, -1.7), 20))
I.WALK["voss"] = [[-3.9, -2.9, 3.9, 2.9]]
I.FLOOR_Y["voss"] = lambda x, z: 0.0
grade.LOOKS["voss"] = dict(target=.14, fog=.004, sat=1.0)
