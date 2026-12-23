"""Parts for the Greenway complex: a place that was expensive and spotless until last week.

Frames follow kit.py: a wall frame F has +x along the wall, -y into the room, +z up; at(x, z, y) is a floor point.
Light comes from the building itself (coves, floor seams, glass), so keep loose lamps few and motivated.
"""
import math

import interiors as I
import kit
import sets as K
from interiors import RX, RY, at, quad
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, new_mat, plain, rnd, text, tube
from mathutils import Matrix, Vector
from vehicles import lathe

WHITE, WARM, TEAL, AMBER, RED = (.80, .91, 1.0), (1, .80, .56), (.16, .85, .80), (1, .50, .12), (1, .05, .03)
CLEAN = {k: (.05, .10, .0) for k in ("lwhite", "lgrey", "ldark", "lfloor", "lfloor2", "lsteel", "lteal", "lrubber", "lseat", "loak")}    # wear for these materials: pass as tune= to WEATHER


def _panel(name, col, rough, coat=.35, metal=0.0, bump=0.0, scale=9.0):
    """Factory-finished surface: even colour, gloss broken only by wiping marks."""
    m, n = new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    wipe = n.noise(n.new("ShaderNodeVectorMath", {0: pos, 1: (1.2, 1.2, 3.6)}, operation="MULTIPLY").outputs[0], 1.6, 5)
    kw = {"Base Color": n.mix(n.math("MULTIPLY", n.ramp(wipe, .45, .75), .22), (*col, 1), tuple(c * .62 for c in col) + (1,)), "Metallic": metal, "Coat Weight": coat, "Coat Roughness": .12,
          "Roughness": n.new("ShaderNodeMix", {0: n.ramp(wipe, .40, .70), 2: rough, 3: min(1, rough + .16)}).outputs[0]}
    if bump:
        kw["Normal"] = n.new("ShaderNodeBump", {"Height": n.noise(pos, scale * 20, 3), "Strength": bump, "Distance": .002}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", kw))
    return m


def _resin(name, col, line, tile=1.2):
    """Poured floor with hairline joints: glossy enough to carry every light in the room."""
    m, n = new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    p = n.new("ShaderNodeSeparateXYZ", {0: pos}).outputs
    edge = lambda v: n.math("LESS_THAN", n.math("ABSOLUTE", n.math("SUBTRACT", n.math("FRACT", n.math("DIVIDE", v, tile)), .5)), .0035)
    joint = n.math("MAXIMUM", edge(p[0]), edge(p[1]))
    scuff, film = n.noise(pos, 1.1, 7), n.noise(pos, 5.5, 6)
    c = n.mix(n.math("MULTIPLY", n.ramp(scuff, .46, .74), .38), (*col, 1), tuple(v * .45 for v in col) + (1,))
    r = n.math("ADD", n.new("ShaderNodeMix", {0: n.ramp(scuff, .44, .66), 2: .05, 3: .20}).outputs[0], n.math("MULTIPLY", film, .06))
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(joint, c, (*line, 1)), "Roughness": r, "Coat Weight": .25, "Coat Roughness": .08}))


def _glass(name, tint, frost=0.0, haze=.03):
    m, n = new_mat(name)
    f = n.math("ADD", n.new("ShaderNodeFresnel", {"IOR": 1.45}).outputs[0], haze)
    through = n.new("ShaderNodeBsdfTransparent", {"Color": (*tint, 1)}).outputs[0]
    if frost:
        through = n.new("ShaderNodeMixShader", {0: frost, 1: through, 2: n.new("ShaderNodeBsdfTranslucent", {"Color": (*tint, 1)}).outputs[0]}).outputs[0]
    n.surface(n.new("ShaderNodeMixShader", {0: f, 1: through, 2: n.new("ShaderNodeBsdfGlossy", {"Roughness": .05, "Color": (.9, .95, 1, 1)}).outputs[0]}))


def materials():
    if "lwhite" in MATS:
        return
    _panel("lwhite", (.60, .62, .62), .30), _panel("lgrey", (.21, .225, .235), .38), _panel("ldark", (.035, .040, .045), .30), _panel("lteal", (.030, .20, .20), .30), _panel("lrubber", (.030, .031, .033), .62, 0, bump=.4)
    _panel("lsteel", (.55, .57, .58), .24, .1, 1.0), _panel("lseat", (.05, .17, .17), .60, 0, bump=.3), _panel("loak", (.34, .19, .085), .34, .3)
    _resin("lfloor", (.34, .36, .37), (.05, .055, .06)), _resin("lfloor2", (.055, .062, .068), (.20, .21, .21))
    _glass("lglass", (.86, .95, .94)), _glass("lglassT", (.52, .86, .84), 0, .05), _glass("lfrost", (.62, .78, .80), .75), _glass("lfluid", (.55, .92, .80), .12, .02)
    for n, c, e in (("lcove", WHITE, 9), ("lwarm", WARM, 7), ("lline", TEAL, 6), ("lamber", AMBER, 7), ("lred", RED, 9), ("ldim", WHITE, 1.2)):
        plain(n, c, .4, emit=e)


# ---------------------------------------------------------------- shell
def wall(F, L, H, gaps=(), dado=.95, cove=True, panel=1.2, line="lline", lit=1.0, upper="lwhite", lower="lgrey", energy=26):
    """Panelled wall. gaps: (x, width, height, kind) with kind 'open' | 'glass' | 'door' | 'doorshut'; glass runs from the dado up.
    A dark plinth, a lower band, a light seam at `dado`, big upper panels, and a cove washing down from the ceiling."""
    ends, x = [], 0.0
    for g in sorted(gaps):
        ends.append((x, g[0])), ends.append(None)
        x = g[0] + g[1]
    runs = [r for r in ends if r] + [(x, L)]
    def field(a, b, z0, z1):
        if b - a < .02 or z1 - z0 < .02:
            return
        box(F, (a, .06, z0), (b, .16, z1), MATS["ldark"])
        n = max(1, round((b - a) / panel))
        w = (b - a) / n
        for i in range(n):
            p, q = a + i * w + .006, a + (i + 1) * w - .006
            if z0 < .15:
                box(F, (p, .0, z0), (q, .08, min(z1, .14)), MATS["ldark"], .004)
            lo = max(z0, .15)
            if lo < dado:
                box(F, (p, -.012, lo), (q, .08, min(z1, dado - .03)), MATS[lower], .008)
            up = max(z0, dado + .03)
            if up < z1:
                cut = 2.55 if z1 > 3.2 and up < 2.4 else None
                box(F, (p, -.004, up), (q, .08, (cut or z1) - .006), MATS[upper], .008)
                if cut:
                    box(F, (p, -.004, cut + .006), (q, .08, z1), MATS[upper], .008)
        if z0 < dado < z1 and line:
            box(F, (a, .02, dado - .012), (b, .06, dado + .012), MATS[line])
    for a, b in runs:
        field(a, b, 0, H)
    for g in gaps:
        a, w, h, kind = g[:4]
        field(a, a + w, h, H)
        if kind == "glass":
            field(a, a + w, 0, dado * .55)
            glazing(F, a, a + w, dado * .55, h)
        else:
            portal(F, a, w, h, kind, *g[4:])
    if cove:
        box(F, (0, -.26, H - .16), (L, -.02, H - .13), MATS["lwhite"], .006), box(F, (0, -.27, H - .16), (L, -.24, H - .04), MATS["lwhite"], .004)
        if lit:
            n = max(1, round(L / 1.6))
            for i in range(n):
                a, b = L * i / n + .05, L * (i + 1) / n - .05
                on = rnd.random() < lit
                box(F, (a, -.20, H - .125), (b, -.12, H - .105), MATS["lcove" if on else "tubeoff"])
                if on:
                    lamp("AREA", F @ Vector(((a + b) / 2, -.16, H - .19)), energy * lit, WHITE, .5, aim=F @ Vector(((a + b) / 2, -.45, 0)))


def glazing(F, a, b, z0, z1, mat="lglass", bay=1.5, frame="ldark", broken=()):
    """Framed glass between two heights; `broken` lists bays with only shards left."""
    n = max(1, round((b - a) / bay))
    w = (b - a) / n
    box(F, (a, .03, z0 - .03), (b, .13, z0 + .03), MATS[frame], .006), box(F, (a, .03, z1 - .04), (b, .13, z1), MATS[frame], .006)
    for i in range(n + 1):
        x = a + i * w
        box(F, (x - .025, .03, z0), (x + .025, .13, z1), MATS[frame], .005)
    for i in range(n):
        p, q = a + i * w + .025, a + (i + 1) * w - .025
        if i not in broken:
            kit.mesh("pane", [(p, .08, z0), (q, .08, z0), (q, .08, z1), (p, .08, z1)], [(0, 1, 2, 3)], F, MATS[mat])
            continue
        m = 14
        for k in range(m):
            u0, u1 = p + (q - p) * k / m, p + (q - p) * (k + 1) / m
            for z, s in ((z0, 1), (z1, -1)):
                if rnd.random() < .8:
                    kit.mesh("shard", [(u0, .08, z), (u1, .08, z), ((u0 + u1) / 2 + rnd.uniform(-.05, .05), .08, z + s * rnd.uniform(.05, .34) * (1.4 if k in (0, m - 1) else 1))], [(0, 1, 2)], F, MATS[mat])


def portal(F, x, w, h, kind="door", label=None, col="lline"):
    """Thick lit surround with a two-leaf sliding door: 'open' (no leaf), 'door' (a hand's width open) or 'doorshut'."""
    for a, b in ((x - .17, x), (x + w, x + w + .17)):
        box(F, (a, -.09, 0), (b, .22, h + .17), MATS["ldark"], .02)
    box(F, (x - .17, -.09, h), (x + w + .17, .22, h + .17), MATS["ldark"], .02)
    for a, b in ((x - .006, x + .008), (x + w - .008, x + w + .006)):
        box(F, (a, -.05, .04), (b, -.02, h), MATS[col])
    box(F, (x, -.05, h - .012), (x + w, -.02, h + .004), MATS[col])
    if kind != "open":
        gap = .0 if kind == "doorshut" else .07
        for s in (0, 1):
            a, b = (x, x + w / 2 - gap) if s == 0 else (x + w / 2 + gap, x + w)
            box(F, (a, .06, .015), (b, .12, h), MATS["lwhite"], .012), box(F, (a + .05, .048, .25), (b - .05, .07, 1.0), MATS["lgrey"], .01), box(F, (a + .05, .048, 1.08), (b - .05, .07, h - .15), MATS["lwhite"], .01)
            e = b - .035 if s == 0 else a + .015
            box(F, (e, .044, .3), (e + .02, .07, h - .3), MATS["lrubber"])
        box(F, (x, .13, 0), (x + w, .16, h), MATS["black"])
    if label:
        text(F @ T((x + w / 2, -.095, h + .085)), label, .10, MATS["lcove"], depth=.001)
    R = F @ T((x + w + .36, -.02, 1.18))                                             # wristband reader
    box(R, (-.06, -.035, -.11), (.06, .02, .11), MATS["ldark"], .014), box(R, (-.042, -.040, .0), (.042, -.034, .085), MATS[col]), cylinder(R @ T((0, -.034, -.055)) @ RX(90), .028, .006, MATS["lsteel"], n=24)
    lamp("POINT", F @ Vector((x + w / 2, -.35, h - .1)), 5, {"lline": TEAL, "lred": RED, "lamber": AMBER}.get(col, WHITE), .15)


def floor(x0, z0, x1, z1, mat="lfloor"):
    return I.floor(x0, z0, x1, z1, mat)


def path(points, w=.9, mat="lfloor2", edge="lline"):
    """Dark guide strip let into the floor with a thin luminous border: tells the eye where the building wants you to go."""
    for (xa, za), (xb, zb) in zip(points, points[1:]):
        a, b = min(xa, xb), max(xa, xb)
        c, d = min(za, zb), max(za, zb)
        a, b, c, d = (a, b, c - w / 2, d + w / 2) if b - a >= d - c else (a - w / 2, b + w / 2, c, d)
        I.flat((a + b) / 2, (c + d) / 2, .002, b - a, d - c, mat)
        if edge:
            for q in ([(a, c, b, c + .015), (a, d - .015, b, d)] if b - a >= d - c else [(a, c, a + .015, d), (b - .015, c, b, d)]):
                I.flat((q[0] + q[2]) / 2, (q[1] + q[3]) / 2, .003, max(q[2] - q[0], .015), max(q[3] - q[1], .015), edge)


def ceiling(x0, z0, x1, z1, H, bay=2.4, lit=.7, energy=90, dark="ldark"):
    """Dark plenum behind white ribs with flush light panels in some bays; dead ones hang open."""
    box(at(0, 0), (x0, -z1, H + .35), (x1, -z0, H + .45), MATS[dark])
    nx, nz = max(1, round((x1 - x0) / bay)), max(1, round((z1 - z0) / bay))
    dx, dz = (x1 - x0) / nx, (z1 - z0) / nz
    for i in range(nx + 1):
        box(at(x0 + i * dx, 0), (-.07, -z1, H), (.07, -z0, H + .30), MATS["lwhite"], .01)
    for j in range(nz + 1):
        box(at(0, z0 + j * dz), (x0, -.05, H + .04), (x1, .05, H + .26), MATS["lwhite"], .01)
    for i in range(nx):
        for j in range(nz):
            cx, cz = x0 + (i + .5) * dx, z0 + (j + .5) * dz
            if (i + j) % 2:
                tube([at(cx - dx / 2, cz + .3, H + .3).translation, at(cx + dx / 2, cz + .3, H + .3).translation], .05, MATS["lsteel"]), tube([at(cx - dx / 2, cz - .2, H + .32).translation, at(cx + dx / 2, cz - .2, H + .32).translation], .03, MATS["lteal"])
                continue
            on = rnd.random() < lit
            box(at(cx, cz), (-dx * .36, -dz * .30, H + .10), (dx * .36, dz * .30, H + .14), MATS["lwhite"], .01), box(at(cx, cz), (-dx * .33, -dz * .27, H + .088), (dx * .33, dz * .27, H + .102), MATS["lcove" if on else "tubeoff"])
            if on:
                lamp("AREA", at(cx, cz, H + .06).translation, energy, WHITE, min(dx, dz) * .5, aim=at(cx, cz, 0).translation)


def balustrade(points, h=1.05, y=0.0, broken=()):
    """Glass rail with a steel cap; points in plan (x, z)."""
    for i, ((xa, za), (xb, zb)) in enumerate(zip(points, points[1:])):
        a, b = at(xa, za, y).translation, at(xb, zb, y).translation
        n = max(1, round((b - a).length / 1.3))
        for k in range(n + 1):
            p = a.lerp(b, k / n)
            box(T(p), (-.018, -.018, 0), (.018, .018, h), MATS["lsteel"], .004)
        for k in range(n):
            if (i, k) in broken:
                continue
            p, q = a.lerp(b, (k + .03) / n), a.lerp(b, (k + .97) / n)
            kit.mesh("rail", [(*p.xy, p.z + .09), (*q.xy, q.z + .09), (*q.xy, q.z + h - .08), (*p.xy, p.z + h - .08)], [(0, 1, 2, 3)], Matrix(), MATS["lglassT"])
        tube([a + Vector((0, 0, h)), b + Vector((0, 0, h))], .026, MATS["lsteel"]), tube([a + Vector((0, 0, .06)), b + Vector((0, 0, .06))], .014, MATS["lline"])


# ---------------------------------------------------------------- furniture
def counter(x, z, r0, r1, a0, a1, h=1.08, mat="lwhite", glow="lline", top="loak"):
    """Curved reception desk (angles in degrees, 0 = +x, counter-clockwise in Blender's plan) with a lit toe line."""
    M, n = at(x, z), max(8, int(abs(a1 - a0) / 5))
    def ring(ra, rb, z0, z1, m):
        v, f = [], []
        for i in range(n + 1):
            t = math.radians(a0 + (a1 - a0) * i / n)
            v += [(q * math.cos(t), q * math.sin(t), w) for q, w in ((ra, z0), (rb, z0), (rb, z1), (ra, z1))]
        for i in range(n):
            for k in range(4):
                f.append((4 * i + k, 4 * i + (k + 1) % 4, 4 * i + 4 + (k + 1) % 4, 4 * i + 4 + k))
        f += [(0, 1, 2, 3), (4 * n + 3, 4 * n + 2, 4 * n + 1, 4 * n)]
        kit.mesh("ring", v, f, M, MATS[m])
    ring(r1 - .10, r1 - .04, 0, .10, "ldark"), ring(r1 - .05, r1 - .01, .10, .125, glow), ring(r1 - .10, r1, .125, h - .05, mat), ring(r1 - .34, r1 + .05, h - .05, h, top), ring(r0, r1 - .10, .70, .74, "lgrey")


def bench(M, w=2.4, d=.75, h=.90, shelves=True, sink=False):
    """Laboratory bench: white resin top, drawers below, a glass shelf with bottles above."""
    box(M, (-w / 2, -d / 2, h - .04), (w / 2, d / 2, h), MATS["lwhite"], .008), box(M, (-w / 2 + .05, -d / 2 + .06, .10), (w / 2 - .05, d / 2 - .02, h - .04), MATS["lgrey"], .01), box(M, (-w / 2 + .05, -d / 2 + .11, 0), (w / 2 - .05, d / 2 - .02, .10), MATS["ldark"])
    n = max(2, round(w / .55))
    for i in range(n):
        a = -w / 2 + .06 + i * (w - .12) / n
        for k, (z0, z1) in enumerate(((.12, .52), (.54, .70), (.72, h - .06))):
            box(M, (a + .008, -d / 2 + .045, z0), (a + (w - .12) / n - .008, -d / 2 + .07, z1), MATS["lwhite"], .005), box(M, (a + .10, -d / 2 + .030, z1 - .035), (a + (w - .12) / n - .10, -d / 2 + .042, z1 - .022), MATS["lsteel"])
    if shelves:
        for s in (-1, 1):
            box(M, (s * (w / 2 - .06) - .015, d / 2 - .05, h), (s * (w / 2 - .06) + .015, d / 2 - .02, h + .85), MATS["lsteel"], .003)
        for z in (.42, .80):
            box(M, (-w / 2 + .05, d / 2 - .26, h + z), (w / 2 - .05, d / 2 - .01, h + z + .012), MATS["lglassT"])
            for i in range(int(w / .13)):
                if rnd.random() < .72:
                    lathe(M @ T((-w / 2 + .14 + i * .13, d / 2 - .14 + rnd.uniform(-.03, .03), h + z + .014)), [(.03, 0), (.034, .02), (.034, .11), (.014, .145), (.014, .17), (0, .17)], MATS[rnd.choice(("lfluid", "lglassT", "greenglass", "porcelain"))], 14)
        box(M, (-w / 2 + .1, d / 2 - .24, h + .405), (w / 2 - .1, d / 2 - .20, h + .418), MATS["lcove"]), lamp("AREA", M @ Vector((0, d / 2 - .22, h + .38)), 9 * w, WHITE, .5, aim=M @ Vector((0, -.1, h)))


def display(M, name="screen0", w=.62, h=.38, stand=True, energy=6, col=TEAL):
    """Thin monitor, facing -y."""
    box(M, (-w / 2 - .012, 0, .16), (w / 2 + .012, .025, .184 + h), MATS["ldark"], .006), quad(M @ T((0, -.002, .172 + h / 2)), w, h, name)
    if stand:
        box(M, (-.02, .02, 0), (.02, .045, .2), MATS["lsteel"]), box(M, (-.12, -.06, 0), (.12, .10, .012), MATS["lsteel"], .004)
    lamp("POINT", M @ Vector((0, -.16, .2 + h / 2)), energy, col, .12)


def rack(M, h=2.1, busy=.6, col="lline"):
    box(M, (-.40, -.40, 0), (.40, .42, h), MATS["ldark"], .012)
    kit.mesh("pane", [(-.36, -.415, .08), (.36, -.415, .08), (.36, -.415, h - .08), (-.36, -.415, h - .08)], [(0, 1, 2, 3)], M, MATS["lglassT"])
    for j in range(int((h - .2) / .095)):
        z = .10 + j * .095
        box(M, (-.35, -.408, z), (.35, -.39, z + .08), MATS["lgrey"], .003)
        for k in range(12):
            if rnd.random() < busy * .55:
                box(M, (-.31 + k * .05, -.413, z + .03), (-.295 + k * .05, -.405, z + .045), MATS[col if rnd.random() < .86 else rnd.choice(("lamber", "lred"))])


def pod(M, occupant=None, r=.60, h=2.35, lit=1.0, broken=False, label="04", light=TEAL, line="lline"):
    """Growth vessel: white collars, clear cylinder, fluid lit from beneath; label towards -y."""
    lathe(M, [(r + .26, 0), (r + .26, .05), (r + .20, .09), (r + .20, .44), (r + .12, .52), (r + .02, .55), (0, .55)], MATS["lwhite"], 48), lathe(M, [(r + .205, .16), (r + .215, .16), (r + .215, .185), (r + .205, .185)], MATS[line if lit else "tubeoff"], 48)
    lathe(M @ T((0, 0, h)), [(0, 0), (r + .02, 0), (r + .14, .06), (r + .16, .34), (r + .05, .44), (0, .44)], MATS["lwhite"], 48), lathe(M @ T((0, 0, .555)), [(0, 0), (r - .06, 0), (r - .06, .012), (0, .012)], MATS[line if lit else "tubeoff"], 40)
    for a in (35, 145, 215, 325):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        box(M @ T(((r + .07) * c, (r + .07) * s, .5)) @ RZ(a), (-.025, -.05, 0), (.025, .05, h - .45), MATS["lsteel"], .008)
    n, v, f = 56, [], []
    q = kit.random.Random(label)
    for i in range(n):
        a = 2 * math.pi * i / n
        top = h if not broken else .55 + .14 + abs(.6 * math.sin(a * 1.5 + .6)) + q.uniform(0, .25)
        v += [(r * math.cos(a), r * math.sin(a), .55), (r * math.cos(a), r * math.sin(a), top)]
        f.append((2 * i, 2 * ((i + 1) % n), 2 * ((i + 1) % n) + 1, 2 * i + 1))
    kit.mesh("tank", v, f, M, MATS["lglass" if broken or not lit else "lfluid"], True)
    text(M @ T((0, -r - .222, .33)), label, .12, MATS["ldark"], depth=.001)
    for i in range(4):
        a = .9 + i * .45
        tube([M @ Vector((.4 * math.cos(a), .4 * math.sin(a), h + .4)), M @ Vector((.45 * math.cos(a), .5 * math.sin(a), h + .9)), M @ Vector((.6 * math.cos(a), .75, h + 1.5))], .045, MATS["lrubber" if i % 2 else "lsteel"])
    if lit:
        lamp("POINT", M @ Vector((0, 0, .85)), 46 * lit, light, .28), lamp("POINT", M @ Vector((0, -.2, h - .15)), 24 * lit, light, .2)
    if occupant:
        import aftermath as A
        g = M.translation
        A.corpse(occupant, g.x, -g.y, q.uniform(-20, 20), y=.72)


def stool(x, z, fallen=False):
    M = at(x, z) if not fallen else at(x, z, .2, rnd.uniform(0, 360)) @ RX(90)
    lathe(M, [(.24, 0), (.24, .02), (.03, .05), (.025, .50), (.17, .52), (.18, .56), (.16, .59), (0, .59)], MATS["lseat"], 24)


def sofa(M, w=1.9):
    """Lounge bench, low and square."""
    box(M, (-w / 2, -.38, .08), (w / 2, .40, .38), MATS["lgrey"], .03), box(M, (-w / 2, .22, .38), (w / 2, .42, .82), MATS["lseat"], .05)
    for i in range(int(w / .62)):
        box(M, (-w / 2 + .02 + i * .62, -.36, .38), (-w / 2 + .60 + i * .62, .22, .52), MATS["lseat"], .045)


def planter(M, w=1.6, d=.45, h=.5):
    box(M, (-w / 2, -d / 2, 0), (w / 2, d / 2, h), MATS["lwhite"], .02), box(M, (-w / 2 + .04, -d / 2 + .04, h - .03), (w / 2 - .04, d / 2 - .04, h - .01), MATS["earth"])
    for i in range(int(w / .4)):
        p = M @ Vector((-w / 2 + .25 + i * .4, 0, h - .03))
        I.put(rnd.choice(("fern_02", "potted_plant_01", "shrub_02")), (p.x, -p.y, p.z, rnd.uniform(0, 360)), s=rnd.uniform(.45, .8))
