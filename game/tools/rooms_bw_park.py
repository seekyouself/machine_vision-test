"""Blackwater City: Riverside Park, the army's last camp, and the embankment.
Order of the grounds after the measured drawings of Woodward Park, Tulsa (HALS OK-20): a timber bridge in the rock garden, the long axis, the glasshouses beside it, the gardeners' yard at the back."""
import json
import math

import aftermath as A
import interiors as I
import kit
import rooms_bw_city as BW
import rooms_city as CT
import rooms_civic as RC
import rooms_lower as RL
import sets as K
import vehicles as V
from interiors import RX, RY, at, debris, flat, lathe, papers, pipe_run, put, quad, tube, wall_frame
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd, text
from mathutils import Matrix, Vector
from mathutils.geometry import tessellate_polygon
from rooms_bw_city import COLD, L, MOON, RED, SODIUM, WARM, art, font, lines, reg

GEN = (1, .80, .52)


def prints():
    art("telegram", lines((330, 40, "PRIORITY  -  CIPHER", "sans", 34, "#7c1a14"), (330, 130, "07 21 03", "type", 60, "#1b1b1b"), (330, 205, "16 09", "type", 60, "#1b1b1b"), (330, 280, "28 11", "type", 60, "#1b1b1b"), (330, 350, "ALL UNITS NORTH OF THE RIVER", "type", 22, "#1b1b1b")), (660, 400), "#d9cda2", rough=.8, dirt=.15)
    art("pkmap", lambda im, d: (d.rectangle((0, 0, 1000, 700), fill="#c9c2a0"), d.polygon([(0, 0), (1000, 0), (1000, 120), (640, 170), (300, 120), (0, 190)], fill="#8fa9ad"), [d.line(q, fill="#6b6650", width=7) for q in (((60, 400), (940, 380)), ((240, 180), (260, 660)), ((520, 200), (500, 660)), ((770, 170), (760, 660)), ((60, 560), (940, 540)))], [d.ellipse((x - r, y - r, x + r, y + r), outline="#a01c14", width=9) for x, y, r in ((520, 380, 60), (520, 380, 150), (520, 380, 260))], d.text((520, 640), "ALL  -  0600", font=font("sans", 60), fill="#a01c14", anchor="mm")), (1000, 700), rough=.8, dirt=.2)
    art("armygate", lines((300, 60, "ARMY AREA", "sans", 62, "#f0ead2"), (300, 126, "WAIT HERE FOR EVACUATION", "sans", 34, "#f0ead2"), (300, 176, "BRING WATER", "sans", 34, "#e8b030")), (600, 220), "#29321f", rough=.6, dirt=.3)
    art("live", lines((250, 60, "FENCE IS LIVE", "sans", 54, "#1b1b1b"), (250, 126, "SWITCH IN COMMAND TENT", "sans", 30, "#1b1b1b")), (500, 170), "#e0b020", rough=.6, dirt=.3)
    art("aqua", lines((700, 90, "AQUARIUM", "sans", 130, "#dff4f6")), (1400, 180), "#123c48", rough=.3, emit=1.6, dirt=.1)


def mats():
    K.materials(), K.road_materials(), BW.outdoor(), prints()
    plain("canvas", (.040, .045, .024), .92), plain("canvasF", (.013, .018, .008), .95), plain("canvasD", (.06, .065, .042), .9), plain("khakipaint", (.085, .095, .055), .45), plain("tyre", (.012, .012, .012), .85), plain("glasspane", (.10, .16, .14), .12, alpha=.30) if "alpha" in plain.__code__.co_varnames else None
    plain("greeniron", (.20, .24, .19), .5), plain("emberhot", (1, .16, .02), .6, emit=7), plain("emberdim", (.8, .07, .01), .6, emit=1.6), plain("mudwet", (.035, .026, .018), .18), plain("aqualight", (.06, .42, .58), .4, emit=.55), plain("bandwhite", (.62, .62, .58), .4), plain("opalbig", (1, .66, .34), .4, emit=3.2), plain("floodon", (1, .86, .62), .4, emit=9)


# ---------------------------------------------------------------- army things
def tent(M, w, d, eave, ridge, open_=True, mat="canvas"):
    """Ridge tent seen from outside: ridge along M's y, mouth at -y."""
    n, m = 12, 14
    def sheet(f, a, b):
        v = [f(i / a, j / b) for i in range(a + 1) for j in range(b + 1)]
        mesh("canvas", v, [(i * (b + 1) + j, (i + 1) * (b + 1) + j, (i + 1) * (b + 1) + j + 1, i * (b + 1) + j + 1) for i in range(a) for j in range(b)], M, MATS[mat], True)
    for s in (-1, 1):
        sheet(lambda u, v, s=s: (s * w / 2 * u, d * v, ridge + (eave - ridge) * u - .10 * math.sin(u * math.pi) * (1 + .4 * math.sin(v * 18.8))), n, m), sheet(lambda u, v, s=s: (s * (w / 2 + .10 * u * u) + s * .03 * math.sin(v * 40), d * v, eave * (1 - u)), 6, 28)
        for k in range(4):
            y = d * k / 3
            tube([M @ Vector((s * w / 2, y, eave)), M @ Vector((s * (w / 2 + .9), y, 0))], .007, MATS["bench"])
        for y in (0, d):
            tube([M @ Vector((s * w / 2, y, 0)), M @ Vector((s * w / 2, y, eave))], .03, MATS["bench"])
    mesh("gable", [(-w / 2, d, 0), (w / 2, d, 0), (w / 2, d, eave), (0, d, ridge), (-w / 2, d, eave)], [(0, 1, 2, 3, 4)], M, MATS[mat])
    o = .62 if open_ else .02
    for s in (-1, 1):
        mesh("flap", [(s * w / 2, 0, 0), (s * o, -.02, 0), (s * o * .9, -.02, eave), (0, 0, ridge), (s * w / 2, 0, eave)], [(0, 1, 2, 3, 4)], M, MATS[mat])
    for y in (.05, d - .05):
        tube([M @ Vector((0, y, 0)), M @ Vector((0, y, ridge))], .04, MATS["bench"])


def fallen_tent(x, z, rot, w=3.3, d=2.6, seed=1):
    """Army ridge tent whose back pole has gone: mouth (M's -y) still up on its A-frame, ridge pole slanting down into the folds; a lantern inside."""
    import random
    r = random.Random(seed)
    M, n, m, ph = at(x, z, 0, rot), 26, 18, r.uniform(0, 6)
    top = lambda v: 1.98 - 1.62 * v ** 1.15
    def side(s, u, v):                                                      # u from ridge to ground, v from mouth to back
        y, h, b = (v - .5) * d, top(v), w / 2 * (1 - .10 * v)
        sag, fold = .13 * math.sin(math.pi * u) * (.5 + v), max(0, v - .45) * .30
        return (s * (b * u + .02 * math.sin(v * 21)), y, max(.015, h * (1 - u) - sag * h * .5 + fold * math.sin(v * 17 + u * 6 * s + ph) * math.sin(math.pi * min(1, u + .15))))
    for s in (-1, 1):
        v = [side(s, i / m, j / n) for i in range(m + 1) for j in range(n + 1)]
        mesh("tentside", v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(m) for j in range(n)], M, MATS["canvas"], True)
        for j in (n // 3, 2 * n // 3):                                      # panel seams, reinforced hem
            tube([M @ (Vector(side(s, i / m, j / n)) + Vector((s * .006, 0, .008))) for i in range(m + 1)], .009, MATS["burlap"])
        tube([M @ (Vector(side(s, 1, j / n)) + Vector((0, 0, .02))) for j in range(n + 1)], .018, MATS["burlap"])
        # flap folded back from the mouth, tied with a tape
        a, b = Vector(side(s, .10, 0)), Vector(side(s, 1, 0))
        mesh("flap", [a, b, b + Vector((s * .22, -.32, 0)), a.lerp(b, .55) + Vector((s * .10, -.30, .06))], [(0, 1, 2, 3)], M, MATS["canvas"])
        tube([M @ Vector((s * (w / 2 + .02), -d / 2 - .03, 0)), M @ Vector((-s * .13, -d / 2 - .03, 2.16))], .035, MATS["bench"])          # A-frame, ends crossing above the ridge
        for v_, o in ((0.0, -.35), (.33, 0), (.66, .1)):                     # guy ropes and pegs
            p, g = Vector(side(s, .38, v_)), Vector((s * (w / 2 + .62), (v_ - .5) * d + o, 0))
            tube([M @ p, M @ g], .010, MATS["burlap"]), tube([M @ (g + Vector((0, 0, -.02))), M @ (g + Vector((s * .05, 0, .17)))], .016, MATS["bench"])
        tube([M @ Vector((0, -d / 2, 1.98)), M @ Vector((s * .3, -d / 2 - 1.15, 0))], .010, MATS["burlap"])
    tube([M @ Vector((0, -d / 2 - .16, 2.03)), M @ Vector((0, d / 2 - .25, .42))], .038, MATS["bench"]), tube([M @ Vector((.25, d / 2 - .3, .05)), M @ Vector((1.35, d / 2 + .15, .06))], .035, MATS["bench"])
    text(M @ Matrix(((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))) @ T((w * .285, -d * .22, .92)) @ RZ(90) @ RX(-math.degrees(math.atan2(w / 2, 1.7))), f"{seed + 6}", .42, MATS["whitepaint"], depth=.001)
    # inside: cot, kit bag, lantern still burning
    box(M, (.12, -d * .42, .30), (.78, d * .22, .34), MATS["canvasD"], .02), A.garment(*(lambda p: (p.x, -p.y))(M @ Vector((.45, -d * .15, 0))), "clothC", rot, .36, 1.2), put("wooden_lantern_01", M @ T((-.45, -d * .30, 0)), s=.8), lamp("POINT", M @ Vector((-.40, -d * .22, .62)), 34, (1, .62, .28), .06), lamp("POINT", M @ Vector((-.1, d * .02, .75)), 14, (1, .62, .28), .15)


def truck(F):
    """Two-and-a-half tonner of nobody's army: bonnet to M's -y, canvas over hoops, 6.0 x 2.2 m, drop-side down."""
    P, B = MATS["khakipaint"], MATS["bumper"]
    box(F, (-.45, -2.9, .62), (.45, 3.0, .80), MATS["black"], .02), box(F, (-1.08, -.25, .92), (1.08, 3.05, 1.06), P, .02)
    for s in (-1, 1):
        box(F, (s * 1.08 - .04, -.25, 1.06), (s * 1.08 + .04, 3.05, 1.62), P, .015)
        for i in range(6):
            box(F, (s * 1.12 - .03, -.2 + i * .62, 1.0), (s * 1.12 + .03, -.12 + i * .62, 1.64), P, .008)
    box(F, (-1.05, -.25, 1.06), (1.05, -.18, 1.75), P, .01)
    n, m = 16, 12                                                          # hood of the load bed
    v = [(1.06 * math.cos(math.pi * i / n) * (1 if abs(math.cos(math.pi * i / n)) < .9 else 1), -.22 + 3.2 * j / m, 1.60 + 1.05 * math.sin(math.pi * i / n) ** .55 - .05 * abs(math.sin(j * math.pi / 2))) for i in range(n + 1) for j in range(m + 1)]
    mesh("hood", v, [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for i in range(n) for j in range(m)], F, MATS["canvas"], True), mesh("hoodfront", [(1.06 * math.cos(math.pi * i / n), -.21, 1.60 + 1.05 * math.sin(math.pi * i / n) ** .55) for i in range(n + 1)], [tuple(range(n + 1))], F, MATS["canvas"])
    box(F, (-.98, -1.55, .85), (.98, -.32, 1.45), P, .05), box(F, (-.94, -1.45, 1.45), (.94, -.36, 2.16), MATS["black"], .05), box(F, (-.98, -1.50, 2.10), (.98, -.32, 2.22), P, .05)
    for a, b in ((-.96, -.88), (-.04, .04), (.88, .96)):
        box(F, (a, -1.52, 1.40), (b, -1.42, 2.14), P, .012)
    for s in (-1, 1):
        box(F, (s * .97 - .02, -.42, 1.4), (s * .97 + .02, -.33, 2.14), P, .01), box(F, (s * .97 - .02, -1.50, 1.4), (s * .97 + .02, -1.42, 2.14), P, .01), quad(F @ T((s * .955, -.92, 1.78)) @ RZ(90), 1.0, .62, "dirtyglass"), quad(F @ T((s * .46, -1.475, 1.78)), .82, .60, "dirtyglass")
        box(F, (s * .74 - .30, -2.75, .95), (s * .74 + .30, -1.45, 1.06), P, .05), box(F, (s * .74 - .28, -2.78, .72), (s * .74 + .28, -2.68, 1.02), P, .03)
        cylinder(F @ T((s * .78, -2.76, 1.22)) @ RX(90), .12, .10, P, n=24), cylinder(F @ T((s * .78, -2.862, 1.22)) @ RX(90), .10, .012, MATS["shard"], n=24)
        tube([F @ Vector((s * .98, -1.35, 1.5)), F @ Vector((s * 1.22, -1.45, 1.6)), F @ Vector((s * 1.22, -1.45, 1.9))], .012, MATS["iron"]), box(F @ T((s * 1.22, -1.46, 1.88)), (-.09, -.015, -.13), (.09, .015, .13), B, .008), box(F, (s * .95 - .18, -1.35, .55), (s * .95 + .18, -.6, .60), MATS["black"], .01)
        for y in (-2.05, 1.05, 2.15):
            for k in ((0,) if y < 0 else (0, 1)):
                R = F @ T((s * (.86 - k * .26), y, .47)) @ RY(90)
                cylinder(R @ T((0, 0, -.12)), .47, .24, MATS["tyre"], n=40), cylinder(R @ T((0, 0, s * .125 - .01)), .25, .02, P, n=30), cylinder(R @ T((0, 0, s * .15 - .02)), .09, .05, P, n=20)
                for a in range(20):
                    box(R @ RZ(a * 18), (.455, -.045, -.12), (.485, .045, .12), MATS["tyre"], .006)
    box(F, (-.42, -2.72, .90), (.42, -1.45, 1.42), P, .09), [box(F, (-.36 + i * .09, -2.76, .95), (-.32 + i * .09, -2.70, 1.36), P, .006) for i in range(9)], box(F, (-1.05, -3.02, .60), (1.05, -2.86, .82), P, .02), box(F @ T((0, 3.06, 1.02)) @ RX(8), (-1.04, 0, -.55), (1.04, .05, 0), P, .012)
    for x in (-.8, .8):
        box(F, (x - .06, -3.10, .62), (x + .06, -3.0, .74), MATS["iron"], .01)
    text(F @ T((-1.135, .9, 1.32)) @ RZ(-90), "RELIEF  7", .22, MATS["whitepaint"], depth=.001), text(F @ T((1.135, 1.6, 1.32)) @ RZ(90), "RELIEF  7", .22, MATS["whitepaint"], depth=.001)


def camp_light(x, z, on, aim, e=900, h=3.3):
    """Two heads on a wooden pole fed by the generator."""
    P = at(x, z)
    cylinder(P, .055, h, MATS["bench"], n=14), box(P @ T((0, 0, h - .25)), (-.4, -.03, 0), (.4, .03, .06), MATS["bench"])
    for a in (0, 120, 240):
        tube([P @ RZ(a) @ Vector((0, 0, h * .7)), P @ RZ(a) @ Vector((.75, 0, 0))], .007, MATS["iron"])
    D = Vector((aim[0] - x, z - aim[1]))
    r = math.degrees(math.atan2(D.y, D.x)) + 90
    for s in (-.28, .28):
        H = at(x, z, h - .12) @ RZ(r) @ T((s, -.05, 0)) @ RX(-28)
        box(H, (-.14, -.06, -.11), (.14, .08, .11), MATS["khakipaint"], .02), box(H, (-.115, -.066, -.085), (.115, -.058, .085), MATS["floodon" if on else "opaloff"], .004)
    if on:
        lamp("SPOT", (at(x, z, h - .15) @ RZ(r) @ T((0, -.25, 0))).translation, e, GEN, .10, aim=at(aim[0], aim[1], 0).translation, angle=95, blend=.75)


def hedge(x0, z0, x1, z1, h=1.5, w=.7):
    L_, a = math.hypot(x1 - x0, z1 - z0), -math.degrees(math.atan2(z1 - z0, x1 - x0))
    box(at(x0, z0, 0, a), (0, -w * .28, 0), (L_, w * .28, h * .85), MATS["black"], .1)
    n = int(L_ / .75)
    for i in range(n + 1):
        for y, k in ((0, .95), (h * .42, .85)):
            put("shrub_02", (x0 + (x1 - x0) * i / max(1, n), z0 + (z1 - z0) * i / max(1, n), y, rnd.uniform(0, 360)), only=f"_{'abcd'[(i + int(y)) % 4]}_LOD0", s=k * rnd.uniform(.8, 1.05), mat=None if i % 3 else "bark")


def mesh_fence(x0, z0, x1, z1, h=2.3, gap=None):
    """Welded wire on steel posts with a coil on top; gap: (from, to) along it stays open for a live piece."""
    L_, a = math.hypot(x1 - x0, z1 - z0), -math.degrees(math.atan2(z1 - z0, x1 - x0))
    F = at(x0, z0, 0, a)
    ok = lambda x: not (gap and gap[0] < x < gap[1])
    for i in range(int(L_ / .13) + 1):
        if ok(i * .13):
            tube([F @ Vector((i * .13, 0, .05)), F @ Vector((i * .13, 0, h))], .0035, MATS["steel"])
    spans = [(0, L_)] if not gap else [(0, gap[0]), (gap[1], L_)]
    for a_, b_ in spans:
        for j in range(int(h / .13)):
            tube([F @ Vector((a_, 0, .08 + j * .13)), F @ Vector((b_, 0, .08 + j * .13))], .0035, MATS["steel"])
        n = max(1, round((b_ - a_) / 2.4))
        for i in range(n + 1):
            cylinder(F @ T((a_ + (b_ - a_) * i / n, 0, 0)), .035, h + .15, MATS["rustpaint"], n=12)
        k = int((b_ - a_) * 34)
        tube([F @ Vector((a_ + (b_ - a_) * i / k, .20 * math.cos(i * .62), h + .22 + .20 * math.sin(i * .62))) for i in range(k + 1)], .005, MATS["steel"])


def skyline(z, y=0.0, n=13, x0=-34, dx=5.2, seed=5):
    """The city across the way: dark slabs with a faint surface, a few fires."""
    import random
    r = random.Random(seed)
    for i in range(n):
        w, h = r.uniform(4, 6.5), r.uniform(8, 20)
        B = at(x0 + i * dx, z - r.uniform(0, 6), y)
        box(B, (-w / 2, 0, -2), (w / 2, 4, h), MATS["wornbrick" if i % 2 else "concgrey"])
        for a in range(int(w / 1.5)):
            for b in range(int(h / 2.6)):
                box(B, (-w / 2 + .45 + a * 1.5, -.05, 1.2 + b * 2.6), (-w / 2 + 1.25 + a * 1.5, .02, 2.6 + b * 2.6), MATS["winlit" if r.random() < .03 else "hole"])


def ground(paths, seed=3):
    I.floor(-30, -26, 30, 26, "leafground")
    for p in paths:
        flat(*p[:2], .010 + rnd.uniform(0, .004), *p[2:4], "crackfloor", p[4] if len(p) > 4 else 0)


def night(e=.10):
    lamp("SUN", at(0, 0, 20).translation, e, (.48, .62, 1.0), .02, aim=at(5, -7, 0).translation)


# ---------------------------------------------------------------- west gate and the timber bridge of the rock garden
def bridge_y(x, z=0):
    u = (x - 3.0) / 2.3
    return .55 * (1 - u * u) if abs(u) < 1 else 0.0


def room_pk_gate():
    mats()
    I.floor(-30, -26, 1.0, 26, "leafground"), I.floor(5.0, -26, 30, 26, "leafground"), box(at(3, 0), (-2.1, -26, -1.5), (2.1, 26, -1.05), MATS["mudwet"])
    flat(-3.0, 0, .012, 8.0, 2.8, "crackfloor"), flat(6.6, 0, .012, 3.4, 2.6, "crackfloor"), flat(-4.0, -2.8, .014, 2.0, 4.6, "crackfloor")
    for x0, s in ((1.0, 1), (5.0, -1)):                                      # rock banks of the dry stream
        box(at(x0, 0), (-.05, -26, -1.4), (.05, 26, -.02), MATS["earth"])
        for i in range(26):
            put("rock_moss_set_01", (x0 + s * rnd.uniform(-.1, .6), rnd.uniform(-6.5, 6.5), rnd.uniform(-1.0, -.35), rnd.uniform(0, 360)), only=f"rock0{i % 6 + 1}" if False else None, s=rnd.uniform(.25, .45)) if i < 7 else box(at(x0 + s * rnd.uniform(-.2, .5), rnd.uniform(-7, 7), rnd.uniform(-1.1, -.25), rnd.uniform(0, 90)) @ RX(rnd.uniform(-20, 20)), (-.35, -.25, -.18), (.35, .25, .18), MATS["limedark"], .10)
    flat(3.0, 1.0, -1.04, 3.6, 12, "puddle")
    # arched bridge, 16 ft span, sticks for rails
    n = 17
    for i in range(n):
        x = .85 + i * 4.3 / (n - 1)
        box(at(x, 0, bridge_y(x)) @ RY(math.degrees(math.atan(2 * .55 * (x - 3.0) / 5.29))), (-.125, -1.12, -.05), (.125, 1.12, .0), MATS["bench"], .012)
    for s in (-1, 1):
        for dy, r in ((-.16, .10), (.92, .055), (.50, .035)):
            tube([at(x, s * 1.08, bridge_y(x) + dy).translation for x in [.7 + k * .23 for k in range(21)]], r, MATS["bark"])
        for k in range(8):
            x = 1.0 + k * .57
            tube([at(x, s * 1.08, bridge_y(x) - .1).translation, at(x, s * 1.08, bridge_y(x) + .98).translation], .045, MATS["bark"])
            if k < 7:
                tube([at(x, s * 1.08, bridge_y(x) + .02).translation, at(x + .57, s * 1.08, bridge_y(x + .57) + .88).translation], .022, MATS["bark"])
    # gate, wall, railings
    for s in (-1, 1):
        P = at(-7.6, s * 1.75)
        box(P, (-.38, -.38, 0), (.38, .38, 3.1), MATS["limedark"], .03), lathe(P @ T((0, 0, 3.1)), [(.30, 0), (.30, .1), (.12, .16), (.30, .42), (.26, .62), (0, .74)], MATS["limedark"], 20), box(at(-7.6, s * 6.0), (-.18, -3.9, 0), (.18, 3.9, 1.0), MATS["limedark"], .02), CT.fence(-7.6, s * 2.15, -7.6, s * 9.8, 2.4)
    put("large_iron_gate", at(-7.3, -1.3, 0, 100), only="left_door"), put("large_iron_gate", at(-6.7, 1.45, 0, 65), only="right_door")
    # out in the road: the last pier of the viaduct and its lamp
    box(at(-13.5, -4), (-.8, -.6, 0), (.8, .6, 6), MATS["limedark"], .04), box(at(-13.5, 4), (-.8, -.6, 0), (.8, .6, 6), MATS["limedark"], .04), box(at(-14, 0, 5.4), (-2, -9, 0), (.8, 9, 1.2), MATS["rustpaint"], .02), L("SPOT", -13, 5.2, 0, 700, SODIUM, .12, (-9.0, 0, 0), angle=110, blend=.7)
    # checkpoint: the queue for water; sandbags, board, trestle, floodlight still running
    quad(at(-5.6, 2.55, 1.45, 24), 1.5, .55, "bwx_armygate"), [cylinder(at(-5.6, 2.57, 0, 24) @ T((s * .7, 0, 0)), .03, 1.75, MATS["bench"], n=10) for s in (-1, 1)]
    RC.sandbags(at(-1.4, 2.35, 0, 8), 4, 4), RC.sandbags(at(-1.6, -2.4, 0, -6), 3, 3), K.D.sawhorse(at(-2.2, -1.2, 0, 70)), A.drop("folding_wooden_stool", -2.0, 1.4, 40, (85, 0)), put("old_military_crate", (-.55, 2.2, 0, 12), s=.9), camp_light(-.2, 3.2, True, (-4.2, -.2), 1200)
    box(at(-3.3, 3.2), (-.75, -.35, .72), (.75, .35, .76), MATS["bench"], .008), [box(at(-3.3, 3.2), (a - .03, b - .03, 0), (a + .03, b + .03, .72), MATS["bench"]) for a in (-.68, .68) for b in (-.28, .28)]
    for i in range(5):
        put(("plastic_jerrycan", "jug_01", "plastic_container")[i % 3], (-3.85 + i * .28, 3.2, .76, rnd.uniform(0, 90)), s=.7)
    for i in range(9):
        put(("plastic_jerrycan", "wooden_bucket_02", "jug_01")[i % 3], (-5.2 + i * .33 + rnd.uniform(-.1, .1), 1.62 + rnd.uniform(-.2, .3), 0, rnd.uniform(0, 360)), s=rnd.uniform(.7, 1))
    # ticket kiosk of the park, wall of the missing
    Kk = at(-5.9, -3.2)
    lathe(Kk, [(0, 0), (.95, 0), (.95, .95), (1.02, .98), (1.02, 1.02), (.92, 1.04)], MATS["rustgreen"], 8), lathe(Kk, [(.90, 2.2), (1.25, 2.22), (1.25, 2.3), (.2, 2.95), (.05, 3.2), (0, 3.2)], MATS["rustgreen"], 8)
    for i in range(8):
        a = i * math.pi / 4
        box(Kk @ T((.88 * math.cos(a), .88 * math.sin(a), 0)), (-.035, -.035, 1.0), (.035, .035, 2.25), MATS["rustgreen"])
    for i in range(12):
        quad(Kk @ RZ(22.5 + 45 * (i % 3)) @ T((rnd.uniform(-.25, .25), -.90, .3 + .22 * (i // 3) * .8)) @ RY(rnd.uniform(-9, 9)), .17, .22, f"photo{i % 6}")
    A.candles(-5.0, -2.45, 6, .22, 0, .8, 6), A.candles(-5.6, -2.0, 4, .16, 0, .8, 5), L("POINT", -5.1, .6, -2.2, 34, (1, .55, .2), .1)
    # the glasshouse path goes north; its lit gable stands behind the hedge
    glass_gable(at(-3.4, -6.4), 5.0, True), hedge(-1.4, -4.4, .5, -4.6, 1.6), hedge(-7.2, 4.6, .4, 4.9, 1.8), hedge(5.4, -4.2, 9.0, -4.4, 1.7), hedge(5.4, 4.2, 9.0, 4.4, 1.7)
    # towards the camp
    camp_light(8.8, -2.3, True, (6.6, .2), 500), tent(at(12.5, -.5, 0, -70), 3.6, 4.5, 1.6, 2.6), mesh_fence(8.6, -4.2, 8.6, -1.35), mesh_fence(8.6, 1.35, 8.6, 4.2)
    for i, (x, z, h) in enumerate(((-9.5, -7, 9), (1.8, -6.5, 8), (6.8, -7.5, 10), (6.5, 6.6, 9), (-4, 7.5, 9), (12, 5, 9), (12, -7, 10), (-.6, 9, 10))):
        K.bare_tree(x, z, h, i + 3)
    A.corpse("prone_cop", 6.4, .9, 100, pool=1.1), A.corpse("sit_woman", -4.6, 2.0, 20, pool=0), A.trace(-1.2, .2, "steps", .5, 92, .02), A.trace(1.2, .1, "steps", .45, 88, .05), A.trace(-4.4, .1, "steps", .5, 95, .02), A.trace(5.9, -.3, "drag1", .8, 92, .02, 2.2), A.casings(-1.6, 1.6, 40, .5), papers(-3.4, .6, .02, 12, 1.5, ("doc0", "newspaper", "doc2")), debris(-2, 0, 0, 200, 4, "earth", .02)
    for i in range(12):
        put("dry_branches_medium_01", (rnd.uniform(-7, 8), rnd.choice((-1, 1)) * rnd.uniform(1.9, 4), 0, rnd.uniform(0, 360)), only=f"_{'abc'[i % 3]}", s=rnd.uniform(.4, .8))
    night(.14), L("SPOT", 10, 9, -8, 2600, MOON, .4, (3.0, 0, 0), angle=60, blend=.6), L("POINT", 3.0, -.4, -2.0, 60, COLD, .5)


def glass_gable(M, w, lit=False, h=2.2, r=1.5, door=True):
    """End of the glasshouse: white iron bars, arched gable, double door in the middle."""
    n = 10
    for i in range(n + 1):
        x = -w / 2 + w * i / n
        top = h + r * math.sqrt(max(0, 1 - (2 * x / w) ** 2))
        box(M, (x - .02, -.03, .55 if not (door and abs(x) < .7) else 2.2), (x + .02, .03, top), MATS["greeniron"])
    a = [M @ Vector((-w / 2 * math.cos(k * math.pi / 24), 0, h + r * math.sin(k * math.pi / 24))) for k in range(25)]
    tube(a, .05, MATS["greeniron"])
    for s in (-1, 1):
        box(M, (min(s * .72, s * w / 2), -.12, 0), (max(s * .72, s * w / 2), .12, .55), MATS["wornbrick"], .02), box(M, (s * .72 - .04, -.05, 0), (s * .72 + .04, .05, 2.2), MATS["greeniron"], .006), box(M @ T((s * .70, -.04, 0)) @ RZ(-s * 105), (-.66 if s > 0 else 0, -.02, .04), (0 if s > 0 else .66, .02, .75), MATS["greeniron"], .006)
        D = M @ T((s * .70, -.04, 0)) @ RZ(-s * 105)
        for k in range(3):
            x = -s * (.02 + k * .31)
            box(D, (x - .02, -.02, .04), (x + .02, .02, 2.12), MATS["greeniron"])
        box(D, (min(0, -s * .66), -.02, 2.08), (max(0, -s * .66), .02, 2.14), MATS["greeniron"])
        quad(M @ T((s * (w / 4 + .36), .0, 1.35)), w / 2 - .74, 1.55, "dirtyglass")
    for z in (.55, 1.35, 2.2, 2.9):
        ww = w if z <= h else w * math.sqrt(max(0, 1 - ((z - h) / r) ** 2))
        for a_, b_ in ((-ww / 2, -.72), (.72, ww / 2)) if z < 2.1 else ((-ww / 2, ww / 2),):
            box(M, (a_, -.025, z - .02), (b_, .025, z + .02), MATS["greeniron"])
    if lit:
        lamp("AREA", M @ Vector((0, 1.6, 2.6)), 90, (.55, 1, .70), 2.0, aim=M @ Vector((0, -2, .2)))


# ---------------------------------------------------------------- the camp. state 0: four lamps; 1: after the telegram two; 2: the lorry has rolled into the water tower
TRUCK0, TRUCK2 = (3.0, -2.35, -56), (-.95, .85, -50)
TOWER = (-3.7, 2.9)


def camp(state=0):
    mats()
    ground([(0, 0, 17, 2.6, 3), (1.2, 0, 2.6, 13, 4), (-5.4, -3.4, 2.2, 6, 0)])
    flat(.4, .8, .022, 7.5, 5.0, "mudwet", 20) if False else None
    for x, z, w, d, a in ((.3, 1.0, 4.4, 1.8, 40), (-2.0, -.2, 2.6, 1.2, 10), (5.6, .6, 3.0, 1.6, -20), (.6, 4.6, 2.6, 1.2, 0)):
        flat(x, z, .026, w, d, "puddle", a)
    fallen_tent(-3.7, -2.9, 14, 3.4, 2.7, 1), fallen_tent(3.6, 3.1, 168, 3.5, 2.6, 2)
    # rows of the hospital tent spilled: cots, blankets
    for x, z, a in ((-1.55, -4.7, 80), (5.9, 4.9, 20)):
        put("old_bed_frame", (x, z, 0, a), s=.85), A.garment(x, z, "clothC", a, .42, 1.8)
    # foot of the water tower: four legs, ring, tank up in the dark, taps
    W = at(*TOWER)
    cylinder(W, 1.30, .28, MATS["concgrey"], n=40), cylinder(W, .30, 7.5, MATS["rustpaint"], n=26)
    for a in range(4):
        P = W @ RZ(45 + a * 90)
        tube([P @ Vector((1.12, 0, .25)), P @ Vector((.98, 0, 7.4))], .085, MATS["rustpaint"]), box(P @ T((1.12, 0, .28)), (-.17, -.17, 0), (.17, .17, .05), MATS["rustpaint"], .01)
        Q = W @ RZ(45 + a * 90)
        for z0, z1 in ((.3, 2.5), (2.5, 4.9)):
            tube([Q @ Vector((1.1, 0, z0)), W @ RZ(135 + a * 90) @ Vector((1.05, 0, z1))], .02, MATS["iron"]), tube([Q @ Vector((1.05, 0, z1)), W @ RZ(135 + a * 90) @ Vector((1.1, 0, z0))], .02, MATS["iron"])
        tube([Q @ Vector((1.05, 0, 2.5)), W @ RZ(135 + a * 90) @ Vector((1.05, 0, 2.5))], .04, MATS["rustpaint"])
    cylinder(W @ T((0, 0, 7.3)), 2.6, 3.2, MATS["rustpaint"], n=40)
    for a in (-60, 0, 60, 180):
        P = W @ RZ(a) @ T((0, -.31, .95))
        tube([P @ Vector((0, 0, 0)), P @ Vector((0, -.14, 0)), P @ Vector((0, -.16, -.08))], .022, MATS["oldbrass"])
    quad(W @ RZ(30) @ T((0, -.33, 1.9)), .6, .2, "bwx_live") if False else None
    if state == 2:
        truck(at(TRUCK2[0], TRUCK2[1], 0, TRUCK2[2] - 0)), A.glass_bits(-2.4, 2.0, 200, .5), flat(-2.6, 1.9, .03, 3.4, 2.2, "puddle", 30)
        A.trace(1.4, -.9, "drag1", .5, 128, .02, 3.0)
    else:
        truck(at(*TRUCK0[:2], 0, TRUCK0[2]))
        box(at(1.0, -1.35, 0, -56), (-.5, -.12, 0), (.5, .12, .16), MATS["bench"], .02)
    # camp fence: the west side with its gap from the gate, tents behind the wire, the live grille to the river in the east
    mesh_fence(-7.8, -6.3, -7.8, -1.3), mesh_fence(-7.8, 1.3, -7.8, 6.3), mesh_fence(7.8, -6.3, 7.8, 6.3, gap=(4.3, 6.1)), mesh_fence(-7.8, 6.3, 4.6, 6.3), mesh_fence(6.4, 6.3, 7.8, 6.3), mesh_fence(-4.7, -6.3, 1.4, -6.3), mesh_fence(4.6, -6.3, 7.8, -6.3)
    quad(at(7.72, .55, 1.5, -90), .75, .26, "bwx_live")
    for z in (-2.0, -.2):
        cylinder(at(7.8, z), .06, 2.6, MATS["bench"], n=12), lathe(at(7.8, z, 2.6), [(.02, 0), (.05, .03), (.03, .06), (.05, .09), (.02, .13)], MATS["enamel"], 14)
    # command tent (north-east), glasshouse gable (north-west), gardeners' shed (south-east)
    tent(at(3.0, -6.6, 0, 0), 3.8, 5, 1.9, 3.0), lamp("AREA", at(3.0, -8.2, 2.2).translation, 110, WARM, 1.2, aim=at(3.0, -5, 0).translation), text(at(3.0, -6.62, 2.35), "COMMAND", .17, MATS["whitepaint"], depth=.002)
    glass_gable(at(-5.9, -6.9), 3.6, True), box(at(-5.9, -9.5), (-1.7, -2, 0), (1.7, 2, .5), MATS["wornbrick"])
    Sh = at(5.5, 6.7, 0, 180)
    box(Sh, (-2.4, .02, 0), (-.55, 2.5, 2.6), MATS["wornbrick"], .01), box(Sh, (.55, .02, 0), (2.4, 2.5, 2.6), MATS["wornbrick"], .01), box(Sh, (-.55, .02, 2.1), (.55, 2.5, 2.6), MATS["wornbrick"]), I.door_wood(Sh @ T((0, 0, 0)), 1.0, 2.05) if hasattr(I, "door_wood") else None, mesh("roof", [(-2.6, -.25, 2.55), (2.6, -.25, 2.55), (2.6, 1.3, 3.5), (-2.6, 1.3, 3.5)], [(0, 1, 2, 3)], Sh, MATS["roofing" if "roofing" in MATS else "black"]), K.caged_bulb(Sh @ T((0, .02, 2.35)) @ RX(90), 16, True)
    # lamp poles: two die with the telegram
    camp_light(-6.6, -1.9, True, (-4.8, .6), 1500), camp_light(6.7, -3.4, state == 0, (4.6, -.6), 1300), camp_light(-.2, 5.6, state == 0, (-.6, 2.8), 1300), camp_light(1.0, -5.6, True, (.4, -2.2), 1500)
    # life of the camp: supply stacks, mess table with cups, stretcher row under canvas along the south
    for x, z, a in ((6.9, -5.4, 5), (6.95, -4.7, -4), (-6.9, 5.3, 8)):
        put("wooden_military_crate", (x, z, 0, a)), put("old_military_crate", (x + .05, z, .52, a + 12), s=.8)
    RC.sandbags(at(-6.6, 2.2, 0, 78), 4, 4), RC.sandbags(at(5.6, -5.6, 0, 4), 3, 4), put("wooden_picnic_table", (-6.3, 4.0, 0, 90), s=.85), put("pot_enamel_01", (-6.3, 4.0, .66, 0)), put("metal_jerrycan_green", (6.7, 1.7, 0, 20)), put("metal_jerrycan_green", (6.95, 2.0, 0, -30)), put("portable_generator", (.15, -5.55, 0, 90), s=.9)
    for i, x in enumerate((-2.6, -1.75, -.9)):
        A.body_bag(x, 5.55, 88 + i * 3) if i != 1 else (A.garment(x, 5.5, "canvasD", 90, 0, 1.7), A.trace(x + .2, 4.6, "drag0", .7, 170, .03, 1.9))
    A.corpse("prone_cop", -.7, -1.5, 40, pool=1.3), A.corpse("sit_cop", 6.6, .1 - 3.1, 250, pool=.9), A.casings(-.2, -.6, 90, 1.1), A.casings(4.6, 1.0, 60, .8), A.trace(-5.4, .4, "steps", .5, 90, .03), A.trace(2.9, .7, "drag1", .8, 60, .03, 2.4), A.trace(6.3, -.9, "steps", .5, 95, .03), papers(1.4, -3.6, .03, 10, 1.0, ("doc0", "doc2")), debris(0, 0, 0, 260, 5.0, "earth", .02)
    for x, z in ((-2.2, 1.0), (4.9, .5)):                                    # where the two oil drums will stand (live): scorched rings
        flat(x, z, .030, 1.0, 1.0, "mudwet")
    for i, (x, z, h) in enumerate(((-10, -9, 9), (-1.6, -9, 10), (9.5, -8.5, 10), (10.5, 3.6, 9), (-10, 3.5, 9), (-4, 9, 10), (1.5, 9.5, 9), (10, 9.5, 10), (8.6, -13, 11))):
        K.bare_tree(x, z, h, i + 13)
    for i in range(16):
        x, z = rnd.uniform(-7.4, 7.4), rnd.choice((-1, 1)) * rnd.uniform(4.8, 6.1)
        put("dry_branches_medium_01", (x, z, 0, rnd.uniform(0, 360)), only=f"_{'abc'[i % 3]}", s=rnd.uniform(.4, .8))
    for x, z, w, d in ((0, -11, 20, 5), (0, 11, 20, 5), (12, 0, 5, 16), (-12, 0, 5, 16)):
        L("AREA", x, 5.5, z, 90, (.5, .64, 1), 6, (x * .6, 0, z * .6))
    night(.12), L("SPOT", -9, 9, 8, 2400, MOON, .5, (.5, 0, .5), angle=75, blend=.7)


CAMPCAMS = [((-7.1, 2.35, .9), (1.2, .55, -.4), 25), ((7.2, 2.35, -.1), (-2.0, .5, .7), 25), ((.9, 2.3, 5.9), (.6, .5, -1.6), 24), ((-1.7, 2.4, -5.9), (-1.6, .4, 1.0), 23), ((7.2, 2.35, 5.7), (1.6, .5, -1.4), 23), ((-7.2, 2.4, -5.6), (-4.6, .5, .8), 23)]


# ---------------------------------------------------------------- command tent
def room_pk_tent():
    mats()
    w, d, e, r = 6.4, 6.0, 2.05, 3.05
    I.floor(-12, -10, 12, 10, "leafground"), flat(0, 0, .010, 6.2, 5.8, "plankfloor" if "plankfloor" in MATS else "crackfloor")
    for i in range(12):
        box(at(-2.9 + i * .53, 0), (-.25, -2.8, 0), (.25, 2.8, .035), MATS["bench"], .008)
    n, m = 14, 20
    for s in (-1, 1):
        v = [(s * w / 2 * i / n, -d / 2 + d * j / m, r + (e - r) * i / n - .13 * math.sin(math.pi * i / n) * (1 + .3 * math.sin(j * 1.57))) for i in range(n + 1) for j in range(m + 1)]
        mesh("roof", v, [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m)], at(0, 0), MATS["canvas"], True)
        v = [(s * (w / 2 + .05 * math.sin(j * 1.9) + .10 * (1 - i / 5)), -d / 2 + d * j / 40, e * i / 5) for i in range(6) for j in range(41)]
        mesh("side", v, [(i * 41 + j, (i + 1) * 41 + j, (i + 1) * 41 + j + 1, i * 41 + j + 1) for i in range(5) for j in range(40)], at(0, 0), MATS["canvas"], True)
        for y in (-2.9, -1, 1, 2.9):
            tube([at(s * (w / 2 - .04), y, 0).translation, at(s * (w / 2 - .04), y, e).translation], .03, MATS["bench"]), tube([at(s * (w / 2 - .04), y, e).translation, at(0, y, r - .02).translation], .025, MATS["bench"])
    tube([at(0, -2.95, r - .05).translation, at(0, 2.95, r - .05).translation], .04, MATS["bench"])
    for z in (-1.1, 1.1):
        cylinder(at(.9 if z > 0 else .9, z), .045, 2.55, MATS["bench"], n=14)
    mesh("back", [(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, e), (0, 0, r), (-w / 2, 0, e)], [(0, 1, 2, 3, 4)], at(0, -2.98), MATS["canvas"])
    for s in (-1, 1):                                                       # mouth to the camp, one flap tied back
        o = .62 if s > 0 else .52
        mesh("flap", [(s * w / 2, 0, 0), (s * o, 0, 0), (s * o, 0, 2.0), (0, 0, r), (s * w / 2, 0, e)], [(0, 1, 2, 3, 4)], at(0, 2.98), MATS["canvas"])
    camp_light(1.6, 7.0, True, (.2, 3.4), 500), K.bare_tree(-3, 9, 8, 4), K.bare_tree(3.4, 10, 9, 6), mesh_fence(-6, 8.5, 6, 8.5)
    # map table in the middle; cups that are still warm; the plan
    put("dining_table" if False else "wooden_table_02", (-.7, -.2, 0, 0)), None
    H = .80
    box(at(-.7, -.2), (-1.05, -.62, H - .04), (1.05, .62, H), MATS["bench"], .01), quad(at(-.7, -.2, H + .012) @ RX(-90), 1.6, 1.05, "bwx_pkmap")
    for x, z in ((-1.55, .15), (.05, -.55), (.12, .2), (-1.4, -.6)):
        cylinder(at(x, z, H), .042, .09, MATS["enamel"], n=20), cylinder(at(x, z, H + .078), .036, .004, MATS["black"], n=18)
    I.bankers_lamp(at(-1.5, -.45, H, 20)) if False else None, put("hanging_industrial_lamp", at(-.7, -.2, 2.72), s=.55), L("SPOT", -.7, 2.0, -.2, 260, WARM, .08, (-.7, 0, -.2), angle=125, blend=.7)
    # signals bench: field radio, code pad with the telegram, two handsets, fuse board that feeds the fence
    B = at(1.6, -2.45)
    box(B, (-1.2, -.34, .70), (1.2, .34, .74), MATS["bench"], .008), [box(B, (a - .03, b - .03, 0), (a + .03, b + .03, .70), MATS["bench"]) for a in (-1.12, 1.12) for b in (-.28, .28)]
    put("vintage_radio_transceiver", B @ T((-.6, .06, .74))), quad(B @ T((.10, -.10, .75)) @ RX(-90) @ RZ(0), .42, .255, "bwx_telegram"), put("ClassicConsole_01", B @ T((9, 9, 0))) if False else None, put("cassette_player", B @ T((.82, .02, .74)) @ RZ(-14)), put("desk_lamp_arm_01", B @ T((.40, .20, .74)) @ RZ(200)), L("SPOT", 1.9, 1.5, -2.25, 60, WARM, .03, (1.7, .74, -2.3), angle=95, blend=.7), L("POINT", 1.0, 1.05, -2.2, 6, (.4, 1, .6), .05)
    box(at(2.95, -1.0, 0, -90), (-.40, -.10, .9), (.40, .06, 1.7), MATS["khakipaint"], .015), text(at(2.95, -1.0, 0, -90) @ T((0, -.105, 1.58)), "CAMP POWER", .07, MATS["whitepaint"], depth=.001)
    for i in range(4):
        text(at(2.95, -1.0, 0, -90) @ T((-.27 + i * .18, -.105, 1.0)), ("L1", "L2", "FENCE", "TAPS")[i], .045, MATS["whitepaint"], depth=.001), box(at(2.95, -1.0, 0, -90) @ T((-.27 + i * .18, -.10, 1.28)), (-.05, -.02, -.10), (.05, .01, .10), MATS["black"], .004)
    tube([at(2.9, -1.0, .9).translation, at(2.8, -.6, .06).translation, at(2.6, 1.6, .05).translation, at(1.0, 3.2, .04).translation], .018, MATS["black"])
    # four cots, none slept in; the officer in the chair with a pocket torn open; hats in a row
    for i, z in enumerate((-2.2, 1.35, 2.25)):
        box(at(-2.45, z), (-.62, -.32, .36), (.72, .32, .40), MATS["canvasD"], .02), [tube([at(-2.45 + a, z - .3, 0).translation, at(-2.45 + a, z + .3, .37).translation], .014, MATS["bench"]) for a in (-.5, .1, .6)], [tube([at(-2.45 + a, z + .3, 0).translation, at(-2.45 + a, z - .3, .37).translation], .014, MATS["bench"]) for a in (-.5, .1, .6)], A.garment(-2.35, z, "canvas", 90, .42, 1.5)
    A.corpse("sit_cop", -.75, -2.6, 0, .035, pool=.9), L("SPOT", -.6, 2.3, -1.3, 60, WARM, .05, (-.75, .6, -2.5), angle=70, blend=.8), A.trace(.6, .9, "drag1", .8, 110, .042, 2.2), A.casings(1.6, 1.7, 30, .5), put("old_military_crate", (2.6, 2.3, 0, -90), s=.9), put("ammo_box", (2.5, 2.2, .40, 30)), put("medical_box", (-2.6, .35, 0, 80)), put("wooden_military_crate", (-2.7, -.75, 0, 90), s=.9), put("plastic_thermos", (.3, .25, H)), put("folding_wooden_stool", (.6, -.9, .035, 40)), put("folding_wooden_stool", (-1.0, .85, .035, 5)), A.drop("folding_wooden_stool", .9, .35, 70, (88, 0), .05), papers(.5, .2, .04, 11, 1.1, ("doc0", "doc2", "doc3")), papers(-.6, -.2, H + .02, 5, .3), put("standing_chalkboard_01", (2.55, .4, .035, -90), s=.8)
    K.caged_bulb(at(0, 2.2, r - .10) @ RX(180), 16, True), L("AREA", .1, 2.2, 3.8, 60, COLD, 1.0, (0, .3, 0)), L("AREA", 0, 2.7, 0, 16, WARM, 3.0, (0, 0, 0))


# ---------------------------------------------------------------- the glasshouse
def room_pk_green():
    mats()
    x0, x1, z0, z1, h, r = -6.5, 6.5, -3.4, 3.4, 2.3, 1.9
    I.floor(-20, -16, 20, 16, "leafground"), flat(0, 0, .008, 13, 6.8, "crackfloor")
    for i in range(13):                                                     # floor gratings over the hot pipes
        K.D.grate(-6 + i * 1.0, 0, .016, .94, .5) if i % 2 == 0 else None
    # ribs, purlins, panes; a hole in the roof over the middle where something sits
    n = 18
    P = lambda a: (-(3.4) * math.cos(a), h + r * math.sin(a))
    import random
    q = random.Random(8)
    for i in range(14):
        x = x0 + i
        if i % 2 == 0:
            tube([at(x, z, y).translation for z, y in [(z0, 0), (z0, h)] + [P(math.pi * k / n) for k in range(1, n)] + [(z1, h), (z1, 0)]], .045, MATS["greeniron"])
        else:
            tube([at(x, z, y).translation for z, y in [(z0, .6), (z0, h)] + [P(math.pi * k / n) for k in range(1, n)] + [(z1, h), (z1, .6)]], .02, MATS["greeniron"])
    for k in range(0, n + 1, 2):
        z, y = P(math.pi * k / n)
        tube([at(x0, z, y).translation, at(x1, z, y).translation], .028, MATS["greeniron"])
    for s, z in ((-1, z0), (1, z1)):
        for y in (.6, 1.45):
            box(at(0, z), (x0, -.025, y - .02), (x1, .025, y + .02), MATS["greeniron"])
        gap = (3.4, 5.0) if s > 0 else (99, 99)
        for a, b in ((x0, min(x1, gap[0])), (gap[1], x1)):
            if b > a:
                box(at(0, z), (a, -.14, 0), (b, .14, .6), MATS["wornbrick"], .015)
        for i in range(13):
            for y0, y1 in ((.62, 1.43), (1.47, h)):
                if q.random() < .86 and not (gap[0] - .5 < x0 + i + .5 < gap[1] + .5):
                    quad(at(x0 + i + .5, z, (y0 + y1) / 2, 0 if s < 0 else 180), .95, y1 - y0, "dirtyglass")
    for i in range(13):
        for k in range(0, n, 2):
            (a, b), (c, d_) = P(math.pi * k / n), P(math.pi * (k + 2) / n)
            hole = abs(x0 + i + .5 - .8) < 1.7 and 4 <= k <= 10
            if not hole and q.random() < .84:
                mesh("pane", [at(x0 + i + .03, a, b).translation, at(x0 + i + .97, a, b).translation, at(x0 + i + .97, c, d_).translation, at(x0 + i + .03, c, d_).translation], [(0, 1, 2, 3)], T((0, 0, 0)), MATS["dirtyglass"])
    glass_gable(at(x0, 0, 0, 90), 6.8, False, h, r), glass_gable(at(x1, 0, 0, -90), 6.8, False, h, r, False), box(at(x1, 0, 0, -90), (-.72, -.12, 0), (.72, .12, .55), MATS["wornbrick"])
    Dg = at(4.2, z1, 0, 180)                                                 # side door to the camp
    for s in (-1, 1):
        box(Dg, (s * .74 - .04, -.05, 0), (s * .74 + .04, .05, 2.3), MATS["greeniron"], .006)
    box(Dg @ T((-.70, .03, 0)) @ RZ(68), (0, -.02, .02), (1.3, .02, .9), MATS["greeniron"], .008), quad(Dg @ T((-.70, .03, 0)) @ RZ(68) @ T((.65, 0, 1.5)), 1.2, 1.1, "dirtyglass")
    # beds: two long rows and a middle bench around a cast-iron basin; what grew here grew wrong
    def bed(xa, xb, z, w=.95):
        box(at(0, z), (xa, -w / 2, .0), (xb, w / 2, .12), MATS["wornbrick"], .01), [box(at(0, z), (a, -w / 2 + .05, .1), (a + .09, w / 2 - .05, .72), MATS["bench"]) for a in [xa + .1 + 1.3 * k for k in range(int((xb - xa) / 1.3) + 1)] if a < xb - .1], box(at(0, z), (xa, -w / 2, .70), (xb, w / 2, .76), MATS["bench"], .01), box(at(0, z), (xa, -w / 2, .76), (xb, -w / 2 + .04, .90), MATS["bench"]), box(at(0, z), (xa, w / 2 - .04, .76), (xb, w / 2, .90), MATS["bench"]), box(at(0, z), (xa + .04, -w / 2 + .04, .76), (xb - .04, w / 2 - .04, .84), MATS["earth"])
        for i in range(int((xb - xa) * 2.6)):
            x, k = xa + .25 + i * (1 / 2.6), rnd.random()
            put(rnd.choice(("fern_02", "nettle_plant", "weed_plant_02", "shrub_03", "pachira_aquatica_01")) if k < .72 else rnd.choice(("potted_plant_01", "potted_plant_02")), (x, z + rnd.uniform(-.2, .2), .82, rnd.uniform(0, 360)), s=rnd.uniform(.35, .7) if k < .72 else .55, mat="bark" if rnd.random() < .35 else None)
    bed(-6.1, 2.9, 2.75), bed(-6.1, -.9, -2.75), bed(2.4, 6.1, -2.75), bed(-4.2, -1.2, -.05, 1.1), bed(2.7, 5.3, -.05, 1.0)
    Bn = at(.7, -.1)
    lathe(Bn, [(.95, 0), (.95, .42), (1.02, .44), (1.02, .50), (.86, .50), (.84, .2), (0, .2)], MATS["stonecarved"], 44), cylinder(Bn, .85, .36, MATS["waterflood"], n=44), lathe(Bn, [(.10, .2), (.07, .9), (.34, 1.0), (.36, 1.06), (0, 1.02)], MATS["stonecarved"], 28)
    # rootlike growth up one rib and over the glass, pale fruit like blisters
    for i in range(16):
        x, z = 6.0 + rnd.uniform(-.8, .3), -2.6 + rnd.uniform(-.4, .8)
        p, y = [(x, z, .8)], .8
        for k in range(9):
            x, z, y = max(-1.5, x - rnd.uniform(-.1, .55)), max(-3.2, min(2.6, z + rnd.uniform(-.25, .32))), min(y + rnd.uniform(.12, .5), 3.7)
            p.append((x, z, y))
        tube([at(a, b, c).translation for a, b, c in p], rnd.uniform(.012, .035), MATS["bark"])
        for a, b, c in p[3::2]:
            lathe(at(a, b, c - .10), [(0, 0), (.035, .015), (.045, .05), (.02, .09), (0, .10)], MATS["linen"], 12)
    # hot pipes, tools, gardener and the engineer with the rucksack (wire cutters)
    for z in (-3.22, 3.22):
        for y in (.18, .34):
            pipe_run([(x0 + .3, z, y), (2.9 if z > 0 else x1 - .3, z, y)], .045, "rustpaint")
    A.corpse("sit_cop", 1.2, 2.0, 200, pool=.9), A.luggage(1.8, 1.75, 30, 3), A.corpse("prone_worker", -4.9, 1.2, 100, pool=1.0), A.trace(-2.6, 1.15, "drag0", .8, 92, .02, 2.6), A.glass_bits(.8, .3, 420, 1.3), A.glass_bits(-3.4, 1.2, 80, .5), put("compost_bags", (-1.7, -1.25, 0, 20), s=.8) if False else None, A.drop("wooden_bucket_02", -1.4, 1.3, 40, (90, 0)), A.drop("wooden_ladder", -.2, -2.55, 0, (-14, 0), 0, .95), put("rusted_spade_01", at(-6.3, -1.9, 0, 60) @ RX(-10)), put("garden_gnome", (5.9, .9, 0, -70)), papers(2.6, 1.5, .02, 6, .7, ("doc0", "doc2")), flat(.6, .9, .02, 2.6, 1.6, "puddle"), flat(-3.0, -1.3, .02, 3.0, 1.0, "puddle"), debris(0, 0, 0, 150, 3.4, "earth", .02)
    # light: growing lamps still on over two beds, moon through the hole
    for x, z, on in ((-3.4, 2.6, True), (3.9, -2.6, True), (-4.0, -2.6, False)):
        H = at(x, z, 2.35)
        box(H, (-.75, -.12, 0), (.75, .12, .06), MATS["greeniron"], .01), box(H, (-.70, -.05, -.02), (.70, .05, 0), MATS["tubelight" if on else "tubeoff"])
        [tube([H @ Vector((s * .6, 0, .05)), H @ Vector((s * .6, 0, 1.0))], .006, MATS["iron"]) for s in (-1, 1)]
        if on:
            lamp("AREA", H @ Vector((0, 0, -.06)), 110, (.66, 1, .62), .9, aim=H @ Vector((0, 0, -2)))
    L("SPOT", 1.6, 9.0, -2.2, 3800, MOON, .3, (.7, 0, .3), angle=26, blend=.5), A.shaft((1.3, 5.0, -1.2), (.75, .3, .1), .7, 1.1, strength=.06), L("POINT", -6.0, 1.6, 0, 30, SODIUM, .3), L("AREA", 4.3, 2.4, 4.6, 60, GEN, 1.0, (4.2, .2, 2.0)), night(.10)
    for i, (x, z, h_) in enumerate(((-8, -7, 9), (0, -8, 10), (7, -7.5, 9), (9.5, 1, 9), (-2, 7.5, 9))):
        K.bare_tree(x, z, h_, i + 31)


# ---------------------------------------------------------------- gardeners' shed
def room_pk_shed():
    mats()
    x0, z0, x1, z1, H = -2.8, -2.2, 2.8, 2.2, 2.6
    I.floor(x0, z0, x1, z1, "concgrey")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    def win(F, w, h):
        box(F, (-w / 2, 0, 0), (w / 2, .15, 1.1), MATS["wornbrick"]), box(F, (-w / 2 - .05, -.05, 1.08), (w / 2 + .05, .1, 1.13), MATS["bench"])
        for i in range(4):
            box(F, (-w / 2 + i * w / 3 - .02, .02, 1.1), (-w / 2 + i * w / 3 + .02, .07, h), MATS["bench"])
        quad(F @ T((0, .05, (1.1 + h) / 2)), w, h - 1.1, "dirtyglass"), lamp("AREA", F @ Vector((0, .5, 1.9)), 60, MOON, 1.0, aim=F @ Vector((.2, -2, 0)))
    K.slab(N, 5.6, H, "wornbrick", None, [(4.1, 1.0, 2.05, "wood")]), K.slab(S, 5.6, H, "wornbrick", None), K.slab(W, 4.4, H, "wornbrick", None, [(2.4, 1.6, 2.0, win)]), K.slab(E, 4.4, H, "wornbrick", None)
    for i in range(7):                                                      # open roof timbers
        x = -2.7 + i * .9
        box(at(x, 0, H), (-.05, -2.3, 0), (.05, 2.3, .16), MATS["bench"]), None
    box(at(0, 0, H + .5), (-3, -2.4, 0), (3, 2.4, .05), MATS["bench"]), box(at(.2, .7, H + .16), (-1.6, -.5, 0), (1.6, .5, .05), MATS["bench"]), put("wicker_basket_01", (-.6, .7, H + .21, 0)), put("wooden_crate_01", (.7, .7, H + .21, 20), s=.8)
    # bench along the south wall: vice, pots, the reporter's notebook beside a candle and a spent flashbulb
    B = S @ T((3.0, -.36, 0))
    box(B, (-2.2, -.36, .82), (1.7, .34, .88), MATS["bench"], .012), [box(B, (a - .05, b - .05, 0), (a + .05, b + .05, .82), MATS["bench"]) for a in (-2.1, -.2, 1.6) for b in (-.28, .26)], box(B, (-2.1, -.28, .22), (1.6, .28, .26), MATS["bench"])
    put("bench_vice_01", B @ T((1.35, -.20, .88))), put("binder_notebook", B @ T((-.45, -.12, .885)) @ RZ(18)), put("vintage_video_camera", B @ T((-.95, .02, .88)) @ RZ(-30), s=.9), put("vintage_oil_lamp", B @ T((-.10, .12, .88))), lamp("POINT", B @ Vector((-.10, .02, 1.28)), 40, (1, .60, .26), .04), lamp("SPOT", B @ Vector((-.3, -.2, 2.3)), 70, WARM, .05, aim=B @ Vector((-.4, -.1, .9)), angle=85, blend=.8)
    for i in range(9):
        lathe(B @ T((-2.0 + (i % 5) * .22, .10 - .22 * (i // 5), .88)), [(0, 0), (.055, 0), (.075, .13), (.085, .13), (.085, .155), (.065, .155), (.06, .02), (0, .02)], MATS["wornbrick"], 20)
    for i in range(6):
        put(("plastic_container", "can_rusted", "metal_jerrycan", "cement_bag", "wooden_bucket_02", "oil_tin")[i], B @ T((-1.8 + i * .62, 0, .26)), s=.8)
    # key board on the east wall: every hook has a number, one key left (live)
    KB = E @ T((2.6, -.02, 1.55))
    box(KB, (-.42, -.03, -.28), (.42, 0, .28), MATS["mahogany"], .008), text(KB @ T((0, -.035, .20)), "GARDEN  KEYS", .06, MATS["enamel"], depth=.001)
    for i in range(10):
        cylinder(KB @ T((-.33 + (i % 5) * .165, -.03, .07 - .2 * (i // 5))) @ RX(70), .006, .05, MATS["oldbrass"], n=10), cylinder(KB @ T((-.33 + (i % 5) * .165, -.031, .115 - .2 * (i // 5))) @ RX(90), .022, .003, MATS["enamel"], n=16)
    lamp("SPOT", KB @ Vector((0, -.8, .9)), 40, WARM, .04, aim=KB @ Vector((0, 0, -.05)), angle=60, blend=.8)
    # long tools on the north wall, mower, sacks
    for i, (n_, a) in enumerate((("rusted_spade_01", 0), ("wooden_broom", 4), ("rusted_spade_01", -5))):
        put(n_, N @ T((.6 + i * .5, -.10, .02)) @ RX(-5) @ RZ(a * 4))
    put("hatchet", N @ T((2.2, -.04, 1.5)) @ RY(90)) if False else None
    M = at(-1.85, -.55, 0, 28)
    cylinder(M @ T((-.32, 0, .14)) @ RY(90), .12, .64, MATS["steel"], n=24), [cylinder(M @ T((s * .37 - .03, 0, .15)) @ RY(90), .15, .06, MATS["rustgreen"], n=26) for s in (-1, 1)], box(M, (-.34, -.06, .27), (.34, .12, .34), MATS["rustgreen"], .02), [tube([M @ Vector((s * .22, .08, .2)), M @ Vector((s * .22, 1.0, .95)), M @ Vector((s * .05, 1.1, 1.0))], .016, MATS["bench"]) for s in (-1, 1)]
    put("compost_bags", (2.2, -1.5, 0, -80), s=.9), put("cement_bag", (-2.4, 1.0, 0, 90)), put("metal_tool_chest", (2.45, 1.5, 0, -90), s=.9), put("rubber_boots", (.6, -1.9, 0, 10)), put("wooden_ladder", W @ T((3.8, -.15, 0)) @ RX(-7), s=.9), put("folding_wooden_stool", (-.1, 1.05, 0, 200)), A.garment(-.9, .7, "clothC", 30, .01, 1.6), RL.mattress(-1.0, .55, 95, 0, "clothB") if False else None
    # she spent the night here: blanket, film cans, someone came through the door later
    for i in range(3):
        cylinder(at(.5 + i * .12, 1.2 - i * .1, 0), .017, .048, MATS["black" if i else "enamel"], n=14)
    A.corpse("sit_worker", 1.7, -.6 + 1.0, 250, pool=.8) if False else A.corpse("prone_worker", .9, -.35, 150, pool=1.1), A.trace(1.2, -1.4, "drag1", .7, 178, .006, 1.6), A.mark(N @ T((4.1, -.05, 1.35)), "hands", .55, 5), papers(-.2, .5, .004, 7, .6, ("doc0", "newspaper")), debris(0, 0, 0, 130, 1.8, "earth", .018), A.picture(E @ T((1.2, -.02, 1.6)), "calendar", .32, 3)
    K.caged_bulb(at(.8, -.6, H - .02) @ RX(180), 24, True), L("SPOT", .8, 2.45, -.6, 110, WARM, .06, (.7, 0, -.3), angle=130, blend=.8)


# ---------------------------------------------------------------- embankment: the bridge ends in the air
def room_quay():
    mats()
    x0, x1, z0, z1 = -11, 11, -2.6, 2.4
    I.floor(-30, -2.7, 34, 14, "leafground"), flat(0, -.1, .010, 23, 4.6, "pavement"), box(at(0, -32, -2.6), (-60, -30, 0), (60, 29.2, .02), MATS["water" if "river" not in MATS else "river"])
    box(at(0, -2.7), (-30, 0, -3), (34, .3, -.01), MATS["limedark"]), box(at(0, -2.75), (-30, -.22, 0), (34, .22, .16), MATS["limedark"], .03)
    for i in range(16):
        x = -10.8 + i * 1.44
        if i not in (9, 10):
            lathe(at(x, -2.72, .16), [(.10, 0), (.10, .06), (.05, .10), (.05, .72), (.08, .76), (.09, .84), (0, .92)], MATS["iron"], 16)
            if i not in (8, 11, 15):
                for y in (.45, .82):
                    tube([at(x, -2.72, y + .1).translation, at(x + 1.44, -2.72, y + .1).translation], .022, MATS["iron"])
    A.drop("large_iron_gate", 3.4, -1.7, 10, (88, 0)) if False else None, tube([at(2.1, -2.72, .55).translation, at(2.7, -3.2, .3).translation, at(3.0, -3.5, -.4).translation], .022, MATS["iron"])
    # the road bridge: approach span over the walk's west half, broken in midstream, bars still glowing
    def span(x, za, zb, y0, y1, w=6.0):
        n = 9
        v = []
        for i in range(n + 1):
            u = i / n
            for a, b in ((-w / 2, 0), (w / 2, 0), (w / 2, -.9), (-w / 2, -.9)):
                v.append((x + a, -(za + (zb - za) * u), y0 + (y1 - y0) * u * u + b))
        mesh("span", v, [(4 * i + k, 4 * i + (k + 1) % 4, 4 * i + 4 + (k + 1) % 4, 4 * i + 4 + k) for i in range(n) for k in range(4)] + [(0, 1, 2, 3), (4 * n, 4 * n + 1, 4 * n + 2, 4 * n + 3)], T((0, 0, 0)), MATS["concgrey"])
        for s in (-1, 1):
            K.rail([(x + s * (w / 2 - .15), y0 + (y1 - y0) * (i / 6) ** 2, za + (zb - za) * i / 6) for i in range(7)], 1.0, "rustpaint", .035, 1.5)
    bx = -4.5
    span(bx, 16, -9, 5.2, 5.2), span(bx, -9, -17.5, 5.2, 3.9), span(bx, -45, -29, 5.2, 4.4)
    for z in (-9, -30, -44):
        box(at(bx, z, -2.6), (-2.6, -.8, 0), (2.6, .8, 7.0), MATS["limedark"], .05), box(at(bx, z, 3.9), (-3.1, -1.0, 0), (3.1, 1.0, .5), MATS["limedark"], .04)
    box(at(bx, 5.2), (-2.6, -.8, 0), (2.6, .8, 4.4), MATS["limedark"], .05)
    for i in range(30):                                                     # torn ends
        for za, y, s in ((-17.4, 3.75, -1), (-29.1, 4.2, 1)):
            x = bx - 2.9 + i * .2
            a, b = rnd.uniform(.5, 1.7), rnd.uniform(-1.0, .15)
            p = [at(x, za, y + rnd.uniform(-.5, .1)).translation]
            p += [p[0] + Vector((rnd.uniform(-.15, .15), -s * a * .5, b * .25)), p[0] + Vector((rnd.uniform(-.25, .25), -s * a, b))]
            tube(p, .035, MATS["emberhot" if i % 3 else "emberdim"])
    for za, y in ((-17.5, 3.5), (-29.0, 4.0)):
        for i in range(9):
            box(at(bx - 2.6 + i * .65, za, y, rnd.uniform(0, 90)) @ RX(rnd.uniform(-40, 40)), (-.3, -.25, -.25), (.3, .25, .25), MATS["concgrey"], .05)
        L("POINT", bx, y - .2, za - .8 if za > -20 else za + .8, 900, (1, .22, .04), .6).visible_glossy = False
    box(at(bx + 1.2, -23, -2.9) @ RX(24) @ RY(9), (-2.6, -3.0, -.4), (2.6, 3.0, .4), MATS["concgrey"], .06), V.sedan(at(bx + .6, -21.5, -1.9, 160) @ RX(-20), MATS["cartan"], lights=False), setattr(L("POINT", bx + 2, -1.2, -22, 260, (1, .25, .06), .5), "visible_glossy", False)
    # far shore: factory town with the company's chimneys, fires
    skyline(-58, -1.5, 16, -44, 6.2, 5), [setattr(L("POINT", x, 4, -50, e, (1, .34, .10), 1.5), "visible_glossy", False) for x, e in ((-24, 5200), (6, 3600), (26, 5200))]
    for x, h in ((12, 26), (16.5, 30)):
        cylinder(at(x, -56, -1), 1.3, h, MATS["concgrey"], .9, 28), cylinder(at(x, -56, h - 1), .25, .3, MATS["redglow"], n=12)
    # mud washed over the paving: ten people and a child walked through it towards the aquarium
    flat(2.4, .55, .016, 12.5, 2.4, "mudwet", 2), flat(7.5, .2, .018, 6.0, 1.7, "mudwet", -3), flat(-7.8, 1.2, .016, 5, 1.6, "mudwet", 5)
    def foot(x, z, a, s, side):
        M = at(x, z, .021, a) @ T((side * .10 * s, 0, 0))
        for dy, r, k in ((-.055, .044, 2.1), (.095, .032, 1.2)):
            v = [((r * math.cos(t * .449)) * s, (dy + r * k * math.sin(t * .449)) * s, 0) for t in range(14)]
            mesh("foot", v, [tuple(range(14))], M, MATS["black"])
            tube([M @ Vector((p[0] * 1.12, p[1] * 1.06, .004)) for p in v + v[:1]], .006 * s, MATS["earth"])
    for p in range(10):
        z, x, k = -.35 + (p % 5) * .42 + rnd.uniform(-.08, .08), -3.6 + rnd.uniform(0, 4.5), 0
        end = x + rnd.uniform(3.5, 6.5) if p > 2 else 9.6
        while x < min(9.6, end):
            foot(x, z + .10 * math.sin(x * .8 + p), 90 + rnd.uniform(-7, 7), rnd.uniform(.95, 1.1), 1 if k % 2 else -1)
            x, k = x + rnd.uniform(.58, .70), k + 1
    x, k = -3.4, 0
    while x < 9.6:                                                          # the child, next to a bigger pair
        foot(x, -.62 + .06 * math.sin(x), 90 + rnd.uniform(-10, 10), .62, .8 if k % 2 else -.8)
        x, k = x + .36, k + 1
    M = at(4.55, -.98, .024, 30)
    tube([M @ Vector((.05 * math.cos(a * .5), .032 * math.sin(a * .5), .012)) for a in range(12)], .010, MATS["bandwhite"]), L("SPOT", 4.6, 3.4, -.2, 60, (.7, .85, 1), .05, (4.55, 0, -.95), angle=34, blend=.8)
    # aquarium: white shell building, its door light lies on the wet stone
    Aq = at(11.3, 0, 0, -90)
    K.slab(Aq @ T((-6.0, 0, 0)), 16, 7.5, "lwhite" if "lwhite" in MATS else "limestone" if "limestone" in MATS else "enamel", None, [(6.0, 2.6, 3.0, lambda F, w, h: (box(F, (-w / 2, 1.6, 0), (w / 2, 1.7, h), MATS["aqualight"]), [box(F, (x - .035, .0, 0), (x + .035, .08, h), MATS["steel"], .005) for x in (-1.27, -.62, .62, 1.27)], box(F, (-w / 2, 0, 2.3), (w / 2, .08, 2.37), MATS["steel"]), quad(F @ T((-.95, .04, 1.2)), .62, 2.3, "dirtyglass"), quad(F @ T((.95, .04, 1.2)), .62, 2.3, "dirtyglass")))], base=None) if False else None
    m = "limedark"
    plain("palestone", (.30, .33, .33), .6), plain("tankbronze", (.12, .20, .17), .35, .8)
    for x in (-6.9, -4.3, -1.75, 1.75, 4.3, 6.1, 8.7):                        # pilasters with caps, plinth, two string courses
        box(Aq, (x - .24, -.34, 0), (x + .24, .05, 5.7), MATS["palestone"], .03), box(Aq, (x - .32, -.42, 5.62), (x + .32, .05, 5.86), MATS["palestone"], .02), box(Aq, (x - .32, -.42, 0), (x + .32, .05, .75), MATS[m], .03)
        for k in (-.12, 0, .12):
            box(Aq, (x + k - .018, -.352, .9), (x + k + .018, -.33, 5.5), MATS["black"])
    box(Aq, (-7, -.30, 0), (-1.45, .05, .62), MATS[m], .03), box(Aq, (1.45, -.30, 0), (9, .05, .62), MATS[m], .03)
    for z_, o, h_ in ((5.86, .50, .16), (6.02, .62, .12), (6.14, .40, .34)):
        box(Aq, (-7.1, -o, z_), (9.1, .1, z_ + h_), MATS["palestone"], .02)
    for i in range(40):                                                     # dentils under the cornice
        box(Aq, (-7 + i * .4, -.46, 5.70), (-6.82 + i * .4, -.05, 5.86), MATS["palestone"], .01)
    wv = [(-7.1 + i * .1, 6.48 + .34 * abs(math.sin((i * .1 - .1) * .982))) for i in range(163)]          # parapet in waves
    mesh("waves", [(x_, -.30, 6.45) for x_, _ in wv] + [(x_, -.30, z_) for x_, z_ in wv] + [(x_, .1, z_) for x_, z_ in wv], [(i, i + 1, i + 164, i + 163) for i in range(162)] + [(i + 163, i + 164, i + 327, i + 326) for i in range(162)], Aq, MATS["palestone"])
    V_ = Aq @ T((0, 2.6, 6.4))                                               # glass barrel roof of the main hall behind, lit from the tanks
    for i in range(9):
        tube([V_ @ Vector((3.4 * math.cos(a * math.pi / 16), i * .45, 2.5 * math.sin(a * math.pi / 16))) for a in range(17)], .05, MATS["steel"])
    for a in range(1, 16, 2):
        tube([V_ @ Vector((3.4 * math.cos(a * math.pi / 16), 0, 2.5 * math.sin(a * math.pi / 16))), V_ @ Vector((3.4 * math.cos(a * math.pi / 16), 3.6, 2.5 * math.sin(a * math.pi / 16)))], .03, MATS["steel"])
    mesh("gablelight", [(3.3 * math.cos(a * math.pi / 16), .06, 2.42 * math.sin(a * math.pi / 16)) for a in range(17)], [tuple(range(17))], V_, MATS["aqualight"])
    # the sign: a bronze sturgeon as long as the door is wide, swimming over the letters, light behind it
    up = [(-1.75, .02), (-1.45, .10), (-1.05, .20), (-.55, .27), (-.05, .28), (.40, .24), (.62, .22), (.78, .44), (.98, .17), (1.35, .10), (1.62, .12), (1.98, .48), (1.86, .10), (2.02, -.16), (1.62, -.03)]
    lo = [(1.20, -.06), (1.02, -.26), (.80, -.10), (.30, -.17), (.02, -.40), (-.18, -.20), (-.70, -.20), (-.98, -.42), (-1.12, -.17), (-1.50, -.07)]
    box(Aq, (-1.48, -.16, 4.08), (1.48, -.05, 5.52), MATS["aqualight"], .01)
    Fi, pt = Aq @ T((0, -.52, 4.80)) @ RY(-5) @ Matrix.Scale(.80, 4), up + lo
    k_ = len(pt)
    mesh("fish", [(a, -.07, b) for a, b in pt] + [(a, .05, b) for a, b in pt], [tuple(t) for t in tessellate_polygon([[Vector((a, b, 0)) for a, b in pt]])] + [(i, (i + 1) % k_, k_ + (i + 1) % k_, k_ + i) for i in range(k_)], Fi, MATS["tankbronze"])
    for i in range(13):                                                     # the row of bony plates, eye, barbels
        mesh("scute", [(-1.05 + i * .19, -.09, .06), (-.97 + i * .19, -.11, .12 - .004 * i), (-.89 + i * .19, -.09, .06), (-.97 + i * .19, -.09, .0)], [(0, 1, 2, 3)], Fi, MATS["palestone"])
    cylinder(Fi @ T((-1.38, -.07, .05)) @ RX(90), .035, .02, MATS["aqualight"], n=16), [tube([Fi @ Vector((-1.55 + .06 * i, -.05, -.04)), Fi @ Vector((-1.60 + .06 * i, -.05, -.22))], .010, MATS["tankbronze"]) for i in range(3)]
    for s in (-1.2, 0, 1.2):
        tube([Fi @ Vector((s, 0, 0)), Fi @ Vector((s, .5, 0))], .025, MATS["steel"])
    lamp("SPOT", Aq @ Vector((0, -2.0, 3.3)), 260, (.7, .95, 1), .1, aim=Aq @ Vector((0, -.4, 5.1)), angle=70, blend=.7), lamp("SPOT", Aq @ Vector((-4.6, -2.4, .3)), 200, (.45, .85, 1), .1, aim=Aq @ Vector((-4.3, 0, 4.4)), angle=60, blend=.8), lamp("SPOT", Aq @ Vector((4.6, -2.4, .3)), 200, (.45, .85, 1), .1, aim=Aq @ Vector((4.3, 0, 4.4)), angle=60, blend=.8)
    box(Aq, (-7, 0, 0), (-1.3, 6, 6.5), MATS[m], .04), box(Aq, (1.3, 0, 0), (9, 6, 6.5), MATS[m], .04), box(Aq, (-1.3, 0, 2.9), (1.3, 6, 6.5), MATS[m], .04), box(Aq, (-1.3, 2.4, 0), (1.3, 2.5, 2.9), MATS["aqualight"]), box(Aq, (-2.4, -1.5, 3.0), (2.4, .1, 3.2), MATS["concgrey"], .03)
    for x in (-1.26, -.60, .60, 1.26):
        box(Aq, (x - .035, .05, 0), (x + .035, .13, 2.9), MATS["steel"], .005)
    box(Aq, (-1.3, .05, 2.3), (1.3, .13, 2.37), MATS["steel"]), quad(Aq @ T((-.93, .09, 1.15)), .62, 2.3, "dirtyglass"), quad(Aq @ T((.93, .09, 1.15)), .62, 2.3, "dirtyglass"), quad(Aq @ T((0, -.40, 3.62)), 3.0, .386, "bwx_aqua"), box(Aq, (-1.55, -.39, 3.38), (1.55, .0, 3.86), MATS["black"], .02)
    for x in (-3.0, -5.6, 3.0, 5.2, 7.4):                                     # tall slots with tank light behind
        box(Aq, (x - .28, -.02, 1.2), (x + .28, .02, 5.2), MATS["aqualight"]), [box(Aq, (x - .30, -.05, 1.2 + j), (x + .30, .0, 1.25 + j), MATS["steel"]) for j in range(5)]
    lamp("AREA", Aq @ Vector((0, -.4, 2.6)), 300, (.35, .85, 1), 2.4, aim=Aq @ Vector((0, -5, 0))), lamp("AREA", Aq @ Vector((0, -1.0, 4.6)), 120, (.55, .9, 1), 2.0, aim=Aq @ Vector((0, -4, 0)))
    # west end: the wire the army closed (its middle panel lies cut), benches, dog lead, a pram nobody took
    mesh_fence(-11.2, -2.4, -11.2, 2.8, gap=(1.6, 3.4)), quad(at(-11.12, 1.7, 1.5, 90), .75, .26, "bwx_live"), K.D.bench(at(-1.2, 1.95, 0, 180)), K.D.bench(at(6.4, 2.05, 0, 184)), put("metal_trash_can", (.2, 2.1), s=.9), A.luggage(-2.9, 1.7, 20, 4), A.shoe(1.4, 1.6), A.shoe(2.0, -.1, side=True, s=.6), A.garment(3.4, 1.5, "clothA", 40), A.corpse("sit_man", 8.6, 2.0, 180, pool=.7), A.corpse("prone_woman", -8.0, -1.2, 70, pool=1.1), A.casings(-9.6, .6, 40, .5), papers(-5, .6, .03, 9, 1.6, ("newspaper", "doc0"))
    hedge(-10.8, 3.3, -7.8, 3.4, 1.7), hedge(-1.4, 3.4, 10.5, 3.3, 1.7)
    for i, (x, z, h) in enumerate(((-9, 5, 9), (1, 5.6, 9), (6, 6, 10), (-13.5, -.5, 8), (9.6, 5.4, 8))):
        K.bare_tree(x, z, h, i + 51)
    RL.lamp_post(-9.6, 2.5, 0, True, 700, 1), RL.lamp_post(2.6, 2.55, 0, False, 0, 1)
    for x, z, w, d in ((-6.6, -.8, 3.0, 1.4), (.4, -1.5, 3.4, .9), (9.2, -.6, 2.6, 2.0)):
        flat(x, z, .024, w, d, "puddle", rnd.uniform(-12, 12))
    night(.16), L("SPOT", 14, 16, -20, 9000, MOON, .8, (1, 0, 0), angle=50, blend=.7), L("AREA", 0, 5, 7, 280, (.5, .64, 1), 7, (0, 0, 0))


# ---------------------------------------------------------------- registration
LP = dict(target=.165, fog=.022, sat=.92, black=.014, warm=1.05)
_we = dict(dust=.05, grime=.7, fade=.25)
grade_ = __import__("grade")
reg("pk_gate", "公园西门", room_pk_gate, [((8.0, 3.2, 2.6), (-2.6, .6, -.3), 26), ((-6.9, 2.9, 2.4), (3.2, .7, -1.1), 25), ((.6, 2.4, -3.6), (-6.4, .8, .9), 24)], [[-7.3, -1.3, 1.0, 2.0], [-5.0, -4.6, -.2, -1.3], [.9, -.9, 5.1, .9], [5.0, -2.2, 8.4, 2.2]],
    [("underpass", -7.2, 0, 90, 2.4), ("park", 8.3, 0, -90, 2.4), ("pk_green", -3.4, -4.5, 0, 1.3)], [(-3.3, 2.8, .78, "领水的长桌上"), (-.55, 2.0, .5, "军用木箱上")], [(-5.9, -2.3, "售票亭上贴的寻人照片"), (-3.8, 1.6, "排了一地的空水桶"), (3.0, 0, "圆木拱桥，桥下的溪已经干了")], [(5.8, 0), (-1.0, -.6)], [], bridge_y, "Math.abs(x-3)<2.3?0.55*(1-Math.pow((x-3)/2.3,2)):0", _we, LP, "rooms_bw_park.py")
_cw = [[-7.5, -6.0, 7.5, 6.0]]
reg("park", "中央营地", lambda: camp(0), CAMPCAMS, _cw, [("pk_gate", -7.4, 0, 90, 2.4), ("pk_tent", 3.0, -5.9, 0, 1.2), ("pk_shed", 5.5, 6.0, 180, 1.1), ("pk_green", -5.9, -5.9, 0, 1.3), ("quay", 7.4, -1.1, -90, 1.8)],
    [(6.3, -4.9, .9, "弹药箱上（头领的钥匙开）"), (-6.0, 4.0, .66, "野餐桌上"), (-1.4, -4.4, .4, "行军床上")], [(2.4, -2.0, "卡车：喇叭、手刹"), (-2.2, 1.0, "油桶"), (4.9, .5, "油桶"), (-3.7, 2.4, "水塔脚，四个水龙头"), (7.5, -1.1, "带电的铁网，后面是河堤"), (-.7, -1.5, "侦察队长"), (-1.7, 5.3, "三个尸袋，一个是空的")],
    [(-6.2, 1.2), (6.2, 2.2), (0, 5.0), (-1.0, -3.6)], ["两只油桶和火（-2.2,1.0 / 4.9,0.5）", "通河堤的铁网一格（x 7.8, z -2.0..-0.2）", "雾分层贴片", "狗的眼睛反光", "营地灯闪烁"], None, "0", _we, LP, "rooms_bw_park.py")
for _id, _s in (("parkb", 1), ("parkc", 2)):
    I.ROOMS[_id], I.WEATHER[_id], I.WALK[_id], I.FLOOR_Y[_id], grade_.LOOKS[_id] = (lambda s=_s: camp(s)), _we, _cw, (lambda x, z: 0.0), LP
    for _i, _c in enumerate(CAMPCAMS):
        I.CAMERAS[f"{_id}{_i + 1}"] = _c
_p = BW.OUT / "park.json"
if _p.exists():
    _d = json.loads(_p.read_text())
    _d["states"] = {"missile": dict(cams="parkb1..6", note="译电之后：只剩两盏灯亮（-6.6,-1.9 和 1.0,-5.6）"), "truckRolled": dict(cams="parkc1..6", note="手刹松开：卡车停在水塔脚下", truck=dict(before=list(TRUCK0), after=list(TRUCK2), size=[2.2, 6.0]))}
    if _p.read_text() != json.dumps(_d, ensure_ascii=False, indent=1):
        _p.write_text(json.dumps(_d, ensure_ascii=False, indent=1))
reg("pk_tent", "指挥帐篷（存档）", room_pk_tent, [((2.45, 2.02, 2.75), (-.8, .75, -.9), 20), ((-2.5, 2.0, -2.7), (1.5, .75, .7), 20)], [[-2.9, -2.8, 2.9, 2.9]], [("park", 0, 2.85, 180, 1.1)], [(-1.4, .55, .8, "地图桌上"), (2.5, 2.1, .6, "弹药箱上"), (-2.4, .35, .3, "急救箱旁")],
    [(1.7, -2.1, "密码电报"), (1.0, -2.1, "野战电台"), (2.4, -2.1, "磁带录音机（存档）"), (-.75, -2.1, "军官：胸袋里的译码卡"), (-.7, .4, "地图：三个红圈"), (2.8, -1.0, "营地电闸：铁网"), (.05, -.2, "还是温的咖啡")], [], ["电台指示灯", "铁网闸刀（2.85, 1.28, -0.9）"], weather=dict(dust=.15, grime=.4, fade=.1), look=dict(target=.17, fog=.004, sat=.98, black=.012, warm=1.1), py="rooms_bw_park.py")
reg("pk_green", "温室花房", room_pk_green, [((-6.1, 2.7, 1.7), (1.4, .7, .1), 24), ((6.1, 2.8, 2.6), (-1.0, .6, -.2), 24), ((-.5, 2.6, -3.1), (4.6, .6, 1.4), 22), ((1.7, 2.6, -3.1), (-4.6, .5, -.6), 23)], [[-6.3, -3.2, 6.3, 3.2]], [("park", 4.2, 3.2, 180, 1.3), ("pk_gate", -6.2, 0, 90, 1.3)], [(1.8, 1.6, .25, "工兵的背包里（军用剪）"), (-1.0, -1.7, .3, "倒掉的水桶旁"), (5.9, -1.4, .3, "角落里")],
    [(1.2, 1.7, "工兵的尸体和背包"), (.7, 1.0, "水池，水面上落着碎玻璃"), (5.4, -2.2, "爬满玻璃顶的根"), (.8, 0, "屋顶的破洞")], [(-3.0, 1.2), (4.9, 1.2)], ["破洞下的雨滴（可选）"], weather=dict(dust=.1, grime=.7, fade=.2), look=dict(target=.17, fog=.012, sat=.95, black=.012, warm=1.0), py="rooms_bw_park.py")
reg("pk_shed", "园丁工具房", room_pk_shed, [((-2.55, 2.25, -1.95), (1.0, .7, 1.0), 22), ((2.55, 2.25, 1.0), (-1.0, .7, -.5), 22)], [[-2.6, -2.0, 2.6, 2.0]], [("park", 1.3, -2.05, 0, 1.0)], [(2.4, 1.2, .8, "工具柜上"), (-.9, .7, .1, "毯子旁"), (2.1, -1.2, .4, "肥料袋上")], [(2.65, .4, "钥匙板：花园钥匙"), (.2, 1.6, "莉迪亚的采访本"), (-1.8, -.5, "割草机")], [(.4, .4)], ["钥匙（2.75, 1.42, 0.4）"], weather=dict(dust=.3, grime=.7, fade=.1), look=dict(target=.17, fog=.003, sat=1.0, black=.012, warm=1.15), py="rooms_bw_park.py")
reg("quay", "河堤步道（断桥）", room_quay, [((-10.4, 2.6, 2.2), (1.6, .9, -1.6), 25), ((10.2, 2.7, 1.9), (-2.6, 1.0, -2.6), 25), ((-1.6, 1.9, 1.7), (10.8, 1.4, -.4), 26), ((2.6, 2.0, 2.2), (-3.4, 2.6, -14.0), 25)], [[-11.0, -2.4, 10.9, 2.3]], [("park", -10.9, .1, 90, 1.8), ("q_hall", 10.8, 0, -90, 1.2)], [(.2, 1.7, .9, "垃圾桶旁"), (-2.9, 1.4, .3, "散开的行李里")], [(-1.0, -2.2, "断桥，钢筋还是红的"), (4.5, -1.0, "泥里的白腕带"), (6.0, .2, "十来个人和一个孩子的脚印"), (10.6, 0, "水族馆的门")], [(3.6, 1.2), (8.0, -1.0)], ["河面波光（可选）"], weather=_we, look=dict(target=.165, fog=.012, sat=.98, black=.012, warm=1.0), py="rooms_bw_park.py")
