"""Furnishing in depth: vignettes that belong to a kind of place. S/plan/dens.py finds the free wall, floor, table tops and ceiling of a finished
set and writes the places to rooms_dress.json; dress(rid) only puts them there, so a room is the same on every build.
Frames: on a wall x runs along it, z up, the room is towards -y; islands and small things stand on the origin and face -y."""
import json
import math
import random
from pathlib import Path

import aftermath as A
import interiors as I
import sets as K
from interiors import RX, RY, S, at, flat, lathe, put, quad, tube
from kit import MATS, RZ, T, box, cylinder, lamp, mesh
from mathutils import Matrix, Vector

M_ = lambda n: MATS[n]
P = lambda M, n, x=0, y=0, z=0, r=0, **k: put(n, M @ T((x, y, z)) @ RZ(r), **k)
B = lambda M, lo, hi, m, b=.008: box(M, lo, hi, MATS[m], b)
C = lambda M, x, y, z, r, h, m, r2=None, n=16: cylinder(M @ T((x, y, z)), r, h, MATS[m], r2, n)
TU = lambda M, pts, r, m: tube([M @ Vector(p) for p in pts], r, MATS[m])
L = lambda M, x, y, z, prof, m, n=20: lathe(M @ T((x, y, z)), prof, MATS[m], n)
PR = lambda M, n, w, tilt=0: A.picture(M @ T((0, -.006, 0)), n, w, tilt)
V, ISL, UP, CEIL, SM = {}, {}, {}, {}, {}


def reg(D, name, themes, w, d, h=1.0, most=1):
    def f(fn):
        D[name] = (fn, themes.split(), w, d, h, 2 if D is SC else most)
        return fn
    return f


wall = lambda *a, **k: reg(V, *a, **k)
isle = lambda *a, **k: reg(ISL, *a, **k)
up = lambda *a, **k: reg(UP, *a, **k)
ceil = lambda *a, **k: reg(CEIL, *a, **k)


def cloth(M, w, d, mat="mblanket", r=random, h=.05, n=9):
    """A folded or dropped piece of cloth: soft bumps, no flat board."""
    a, b = r.uniform(0, 6), r.uniform(0, 6)
    v = [((i / n - .5) * w * (1 + .06 * math.sin(3 * j + a)), (j / n - .5) * d * (1 + .06 * math.sin(2 * i + b)), .004 + h * (.5 + .5 * math.sin(i * 1.3 + a + j * .5)) * (.5 + .5 * math.sin(j * 1.1 + b)) * min(1, 3 * min(i, n - i, j, n - j) / n + .1)) for i in range(n + 1) for j in range(n + 1)]
    return mesh("cloth", v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], M, MATS[mat], True)


def hung(M, w, h, mat, r, folds=4):
    """Something hanging from a hook or a bar: gathered at the top, wide at the hem."""
    n, k = 16, 6
    v = []
    for j in range(k + 1):
        t = j / k
        for i in range(n + 1):
            u = i / n * 2 - 1
            v.append((u * w / 2 * (.45 + .55 * min(1, t * 2.2)), -.05 - .035 * math.sin(i * folds * .8 + t) * (.4 + t) - .04 * (1 - u * u), -h * t))
    mesh("hung", v, [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(k) for i in range(n)], M, MATS[mat], True)


def mag(M, r):
    """Magazine or folded paper with one of our own covers."""
    n = r.choice(("ml_fall", "ml_book", "ml_film1", "ml_film2", "ml_teddy", "newspaper", "ml_menu2"))
    G = M @ RZ(r.uniform(-70, 70))
    w, h = (.16, .23) if n != "newspaper" else (.20, .27)
    B(G, (-w / 2, -h / 2, 0), (w / 2, h / 2, .006), "paper", .002), quad(G @ T((0, 0, .0068)) @ RX(-90), w, h, n)


def wheels(M, w, d, r=.035):
    for x in (-w, w):
        for y in (-d, d):
            cylinder(M @ T((x - .012, y, r)) @ RY(90), r, .024, MATS["rubber"], n=12), C(M, x, y, r, .010, .06, "steel", n=8)


def cart(M, w, d, levels, mat="stainless", rail=True):
    for z in levels:
        B(M, (-w / 2, -d / 2, z), (w / 2, d / 2, z + .02), mat), (TU(M, [(-w / 2, -d / 2, z + .07), (w / 2, -d / 2, z + .07), (w / 2, d / 2, z + .07), (-w / 2, d / 2, z + .07), (-w / 2, -d / 2, z + .07)], .006, "chrome") if rail else 0)
    for x in (-w / 2 + .012, w / 2 - .012):
        for y in (-d / 2 + .012, d / 2 - .012):
            C(M, x, y, .07, .011, levels[-1] + .03, "chrome", n=10)
    TU(M, [(w / 2, -d / 2 + .03, levels[-1]), (w / 2 + .10, -d / 2 + .03, levels[-1] + .06), (w / 2 + .10, d / 2 - .03, levels[-1] + .06), (w / 2, d / 2 - .03, levels[-1])], .011, "chrome"), wheels(M, w / 2 - .03, d / 2 - .03)


def bottle(M, x, y, z, r, mats=("glassm", "dgreen", "amberlens", "white", "mteal"), s=1.0):
    q, h = r.uniform(.022, .042) * s, r.uniform(.10, .22) * s
    L(M, x, y, z, [(0, 0), (q, 0), (q, h * .68), (q * .4, h * .82), (q * .4, h)], r.choice(mats), 14), C(M, x, y, z + h, q * .5, .016, r.choice(("white", "black", "enamelred", "steel")), n=10)
    if r.random() < .7:
        C(M, x, y, z + h * .15, q + .001, h * .38, "paper", n=14)


def cartons(M, r, n=5, w=.9, mats=("cartan", "mcard", "cartan", "white")):
    """Stack of cartons of different sizes, tape and labels, one of them open or crushed."""
    x, lv = -w / 2, []
    while x < w / 2 - .22 and n > 0:
        q = r.uniform(.28, .46)
        lv.append((x + q / 2, q, 0)), setattr(cartons, "_", 0)
        x += q + r.uniform(.01, .05)
    for x, q, _ in lv:
        z = 0
        for k in range(r.choice((1, 2, 2, 3))):
            if n <= 0:
                break
            n -= 1
            h, d, m = r.uniform(.20, .36), r.uniform(.28, .40), r.choice(mats)
            q2 = q * r.uniform(.8, 1)
            G = M @ T((x + r.uniform(-.02, .02), -d / 2 - .03 - r.uniform(0, .05), z)) @ RZ(r.uniform(-9, 9))
            B(G, (-q2 / 2, -d / 2, 0), (q2 / 2, d / 2, h), m, .006), B(G, (-.03, -d / 2 - .002, h * .55), (.03, d / 2 + .002, h + .002), "tape", 0)
            if r.random() < .6:
                quad(G @ T((q2 * .2, -d / 2 - .003, h * .4)), .10, .07, "paper")
            if k and r.random() < .3:
                for s in (-1, 1):
                    B(G @ T((s * q2 / 2, 0, h)) @ RY(s * r.uniform(20, 70)), (min(0, -s * .001) - (.0 if s > 0 else .14), -d / 2, 0), (.14 if s > 0 else 0, d / 2, .006), m, 0)
            z += h


# ---------------------------------------------------------------- clinic, along the wall
@wall("sink", "clinic lab kitchen wc", .75, .55, 1.95)
def _(M, r):
    L(M, 0, -.27, .62, [(.05, 0), (.10, .03), (.21, .15), (.235, .24), (.22, .245), (.18, .15), (.03, .09), (0, .09)], "porcelain", 28), C(M, 0, -.24, 0, .07, .64, "porcelain", .09)
    B(M, (-.24, -.10, .80), (.24, 0, .92), "porcelain", .02)
    for s in (-1, 1):
        TU(M, [(s * .10, -.05, .92), (s * .10, -.05, .98), (s * .05, -.16, 1.02), (s * .02, -.22, .98)], .010, "chrome"), B(M, (s * .10 - .035, -.065, .985), (s * .10 + .035, -.035, 1.0), "chrome")
    TU(M, [(0, -.06, .55), (0, -.02, .40), (0, .0, .40)], .02, "chrome"), put("ornate_mirror_01" if r.random() < .2 else "hanging_picture_frame_01", M @ T((0, 0, 1.55)), wall=True, s=.8, mat="mirror")
    B(M, (.30, -.10, 1.10), (.42, 0, 1.34), "white", .015), C(M, .36, -.05, 1.06, .012, .04, "steel"), B(M, (-.46, -.12, 1.15), (-.27, 0, 1.45), "white", .01), cloth(M @ T((-.365, -.06, 1.10)) @ RX(80), .17, .16, "paper", r, .01)
    A.trace, quad(M @ T((.02, -.012, .45)), .5, .6, "damp") if "damp" in MATS else 0


@wall("oxygen", "clinic lab", .62, .32, 1.45)
def _(M, r):
    for i, x in enumerate((-.19, .02, .22)):
        G = M @ T((x, -.15, 0)) @ RZ(r.uniform(0, 360))
        m = ("greenmetal", "greenmetal", "mwhite")[i]
        L(G, 0, 0, 0, [(0, 0), (.095, .0), (.095, 1.08), (.07, 1.17), (.03, 1.21), (.03, 1.26), (0, 1.26)], m, 24), C(G, 0, 0, 1.26, .018, .07, "oldbrass"), cylinder(G @ T((0, -.02, 1.30)) @ RX(90), .035, .03, MATS["dialwhite"], n=16), C(G, 0, 0, .80, .0965, .10, "white"), cylinder(G @ T((.03, 0, 1.33)), .032, .012, MATS["black"], n=8)
    TU(M, [(-.31, 0, .7), (-.31, -.27, .72), (0, -.29, .66), (.33, -.27, .72), (.33, 0, .7)], .006, "chainsteel"), TU(M, [(.02, -.2, 1.3), (.1, -.33, 1.0), (.02, -.31, .5), (.12, -.30, .06), (-.1, -.33, .02)], .007, "dgreen")


@wall("medcabinet", "clinic lab", .95, .42, 1.8)
def _(M, r):
    B(M, (-.45, -.38, 0), (.45, 0, .78), "mwhite", .012), B(M, (-.45, -.34, .80), (.45, 0, 1.78), "mwhite", .01), B(M, (-.42, -.345, .84), (.42, -.33, 1.74), "hole", 0)
    for z in (.86, 1.15, 1.44):
        B(M, (-.42, -.345, z), (.42, -.02, z + .012), "steel", 0)
        for k in range(9):
            if r.random() < .75:
                bottle(M, -.36 + k * .09, -.28 + r.uniform(-.03, .03), z + .012, r)
    B(M, (-.44, -.36, .82), (0, -.35, 1.76), "glassm", 0), B(M @ T((.44, -.35, 0)) @ RZ(r.choice((35, 70, 5))), (-.44, -.01, .82), (0, 0, 1.76), "glassm", 0)
    for x in (-.44, -.02, .42):
        B(M, (x, -.365, .82), (x + .02, -.348, 1.76), "chrome", 0)
    for x in (-.22, .22):
        B(M, (x - .21, -.39, .04), (x + .21, -.378, .74), "mwhite", .004), B(M, (x * .15 - .01, -.41, .42), (x * .15 + .01, -.39, .56), "chrome", .004)


@wall("hamper", "clinic laundry", .62, .56, .95)
def _(M, r):
    G = M @ T((0, -.30, 0)) @ RZ(r.uniform(-15, 15))
    for x in (-.24, .24):
        for y in (-.20, .20):
            C(G, x, y, .06, .010, .86, "chrome", n=8)
    TU(G, [(-.24, -.2, .92), (.24, -.2, .92), (.24, .2, .92), (-.24, .2, .92), (-.24, -.2, .92)], .012, "chrome"), wheels(G, .24, .2)
    L(G @ Matrix.Diagonal((1.15, .95, 1, 1)), 0, 0, .14, [(0, 0), (.15, .02), (.21, .22), (.20, .60), (.215, .78), (.20, .80), (.17, .70), (0, .66)], "dlinen", 26), cloth(G @ T((.03, 0, .80)), .46, .40, r.choice(("dlinen", "dgown", "wbB")), r, .16), cloth(G @ T((.20, -.24, .74)) @ RX(75), .22, .34, "bloodsmear" if r.random() < .3 else "dlinen", r, .05)


@wall("biobins", "clinic lab", .80, .42, .75)
def _(M, r):
    for x, m, h in ((-.2, "boxyellow", .52), (.2, "boxred", .46)):
        G = M @ T((x, -.2, 0)) @ RZ(r.uniform(-14, 14))
        L(G, 0, 0, 0, [(0, 0), (.145, 0), (.17, h * .5), (.175, h), (0, h)], m, 26)
        L(G @ T((r.uniform(-.03, .05), 0, h)) @ RX(r.choice((0, 0, 9))), 0, 0, 0, [(0, .035), (.10, .035), (.185, .012), (.185, -.02), (0, -.02)], "black", 26), quad(G @ T((0, -.176, h * .55)), .15, .15, "ml_bio")
    cloth(M @ T((.03, -.36, .0)), .25, .16, "dlinen", r, .05), bottle(M, -.36, -.35, 0, r)


@wall("waitbench", "clinic shop hall cinema office", 1.75, .62, .9, most=2)
def _(M, r):
    G = M @ T((0, -.33, 0)) @ RZ(r.uniform(-2, 2))
    K.seats(G, 3, r.choice(("seatblue", "seatorange", "seat"))), P(G, "vintage_suitcase", .56, .0, .42, 90 + r.uniform(-20, 20), only="_01_", s=.62) if r.random() < .5 else A.garment, cloth(G @ T((-.57, -.05, .44)), .42, .5, r.choice(("mblanket", "clothB", "clothD")), r, .09)
    P(G, "plastic_thermos", .1, -.06, .425, r.uniform(0, 360)), P(G, "rubber_boots", -.55, -.34, 0, 170, only="_dirty_l", s=.9), P(G, "office_notepads", 0, .05, .42, 30, only="_a4_a")


@wall("reccart", "clinic lab office", .85, .5, 1.05)
def _(M, r):
    G = M @ T((0, -.27, 0)) @ RZ(r.uniform(-8, 8))
    cart(G, .72, .40, (.16, .52, .88), "mwhite", False)
    for z in (.18, .54):
        x = -.33
        while x < .28:
            q = r.uniform(.018, .04)
            B(G @ T((x, 0, z)) @ RY(r.choice((0, 0, 0, 6))), (0, -.15, 0), (q, .14, r.uniform(.24, .29)), r.choice(("mcard", "wbB", "wbY", "enamelred", "mteal", "paper")), .002)
            x += q + (.002 if r.random() < .85 else .08)
    P(G, "clipboard", -.2, 0, .90, 14), B(G @ RZ(8), (.05, -.13, .90), (.30, .13, .96), "mcard", .003), P(G, "stationery_supplies", .02, .12, .90, 40, only="_pencilcup")


@wall("screen3", "clinic", 1.5, .6, 1.75)
def _(M, r):
    a = 0
    G = M @ T((-.70, -.22, 0))
    for i, q in enumerate((-22, 34, -28)):
        G2 = G @ RZ(q)
        TU(G2, [(0, 0, .02), (0, 0, 1.70), (.5, 0, 1.70), (.5, 0, .02)], .012, "chrome")
        v = [(.02 + .46 * k / 14, .012 * math.sin(k * 1.9 + i), z) for z in (.22, 1.64) for k in range(15)]
        mesh("scr", v, [(k, k + 1, k + 16, k + 15) for k in range(14)], G2, MATS["dlinen" if i != 1 else "curtain2"], True)
        G = G2 @ T((.5, 0, 0)) @ RZ(-q)
    if r.random() < .7:
        A.mark(M @ T((-.05, -.33, .9)), "spatter1", .5)


@wall("ivpair", "clinic", .8, .5, 1.9)
def _(M, r):
    for x, h in ((-.18, 1.85), (.2, 1.62)):
        G = M @ T((x, -.27, 0)) @ RZ(r.uniform(0, 90))
        for k in range(5):
            TU(G @ RZ(72 * k), [(0, 0, .09), (.24, 0, .05)], .010, "chrome"), cylinder(G @ RZ(72 * k) @ T((.24, -.012, .025)) @ RX(-90), .025, .024, MATS["rubber"], n=10)
        C(G, 0, 0, .06, .013, h, "chrome"), TU(G, [(-.12, 0, h + .02), (-.10, 0, h - .02), (0, 0, h + .04), (.10, 0, h - .02), (.12, 0, h + .02)], .005, "chrome"), B(G, (-.065, -.02, h - .32), (.065, .02, h - .06), "glassm", .015), B(G, (-.055, -.012, h - .31), (.055, .012, h - .2), "serum", .01)
        TU(G, [(0, 0, h - .32), (.05, -.03, h - .7), (-.03, -.08, .7), (.09, -.05, .4), (.2, -.1, .01)], .003, "glassm"), B(G, (-.08, -.14, 1.0), (.08, -.02, 1.24), "mwhite", .012), quad(G @ T((0, -.142, 1.16)), .10, .05, "screen0")


@wall("wheelchair", "clinic hall", 1.15, .95, 1.1)
def _(M, r):
    G = M @ T((0, -.58, 0)) @ RZ(r.choice((-35, 30, 160)))
    P(G, "wheelchair_01"), cloth(G @ T((0, -.05, .50)), .44, .5, r.choice(("mblanket", "dlinen", "mcA")), r, .08)


@wall("crutches", "clinic", .5, .3, 1.6)
def _(M, r):
    put("vintage_crutches_01", M @ T((-.12, -.18, 0)) @ RX(-7), only="_crutch01"), put("vintage_crutches_01", M @ T((.12, -.12, .0)) @ RY(9) @ RX(-4), only="_crutch02"), cloth(M @ T((.05, -.18, 0)), .3, .22, "dgown", r, .06)


@wall("supplies", "clinic lab", 1.1, .5, 1.3)
def _(M, r):
    from rooms_mall import sheet
    for x, z, k, a in ((-.26, 0, "mwhite", 4), (-.24, .40, "mwhite", -7), (.36, 0, "mteal", -3), (-.22, .80, "wbB", 11)):
        G = M @ T((x, -.25, z)) @ RZ(a)
        B(G, (-.29, -.2, 0), (.29, .2, .36), k, .014), B(G, (-.30, -.21, .32), (.30, .21, .385), "mteal", .01), sheet(G @ T((0, -.203, .17)), "ml_crate", .36)
    P(M, "medical_box", .34, -.25, .385, 18), cloth(M @ T((.36, -.24, .49)), .26, .2, "dlinen", r, .05)


@wall("ecg", "clinic lab", .7, .6, 1.35)
def _(M, r):
    G = M @ T((0, -.33, 0)) @ RZ(r.uniform(-25, 25))
    cart(G, .5, .42, (.14, .5, .86), "mwhite"), B(G, (-.20, -.15, .90), (.20, .17, 1.20), "mcream", .02), B(G, (-.16, -.156, .98), (.10, -.148, 1.16), "black", 0), quad(G @ T((-.03, -.158, 1.07)), .24, .16, "screen0")
    for k in range(4):
        cylinder(G @ T((.15, -.15, .97 + k * .055)) @ RX(90), .014, .02, MATS["black"], n=12)
    B(G, (-.17, -.13, .53), (.13, .13, .66), "bakelite", .01), TU(G, [(.15, .1, .6), (.33, -.1, .5), (.28, -.28, .2), (.1, -.34, .01), (-.15, -.38, .01)], .007, "black"), cloth(G @ T((-.02, -.02, 1.205)), .2, .3, "paper", r, .03)


@wall("linenrack", "clinic laundry hotel", 1.0, .46, 1.8)
def _(M, r):
    for x in (-.47, .45):
        for y in (-.40, -.03):
            B(M, (x, y - .012, 0), (x + .02, y + .012, 1.75), "steel", 0)
    for z in (.12, .55, .98, 1.41):
        B(M, (-.47, -.42, z), (.47, -.01, z + .02), "steel", 0)
        for x in (-.30, 0, .30):
            n = r.randint(0, 6)
            for k in range(n):
                B(M @ T((x + r.uniform(-.01, .01), -.21, z + .02 + k * .05)) @ RZ(r.uniform(-3, 3)), (-.13, -.17, 0), (.13, .17, .046), r.choice(("dlinen", "dlinen", "dgown", "wbB", "mblanket")), .018)
    cloth(M @ T((.15, -.40, .95)) @ RX(80), .3, .5, "dlinen", r, .06)


@wall("examcouch", "clinic", 1.95, .85, 1.0)
def _(M, r):
    G = M @ T((0, -.42, 0))
    for x in (-.8, .8):
        TU(G, [(x, -.28, .02), (x, -.28, .58), (x, .28, .58), (x, .28, .02)], .018, "chrome")
    B(G, (-.92, -.33, .60), (.5, .33, .70), "bakelite", .03), box(G @ T((.5, 0, .62)) @ RY(-32), (0, -.33, 0), (.5, .33, .09), MATS["bakelite"], .03), cloth(G @ T((-.2, -.02, .70)), 1.3, .5, "paper", r, .03, 14), B(G, (-.85, -.25, .14), (.75, .25, .16), "steel", 0), P(G, "cardboard_box_01", -.4, 0, .16, 84), P(G, "plastic_container", .3, 0, .16, 4, s=.7), flat
    A.mark(M @ T((.4, -.01, 1.25)), "spatter1", .5)


# ---------------------------------------------------------------- shops, offices, halls
@wall("cartons", "shop office store dock cinema kitchen clinic", 1.15, .55, 1.0, most=2)
def _(M, r):
    cartons(M, r, 6, 1.05), P(M, "office_notepads", .2, -.5, 0, 50, only="_a4_b")


@wall("filing", "office clinic police", 1.0, .72, 1.4)
def _(M, r):
    for i, x in enumerate((-.24, .24)):
        m, o = r.choice(("greenmetal", "steel", "bluemetal")), r.randint(-1, 3)
        B(M, (x - .23, -.55, 0), (x + .23, -.01, 1.32), m, .008)
        for k in range(4):
            y = .22 if k == o else 0
            B(M, (x - .21, -.565 - y, .06 + k * .315), (x + .21, -.548 - y, .35 + k * .315), m, .005), B(M, (x - .05, -.59 - y, .22 + k * .315), (x + .05, -.565 - y, .235 + k * .315), "chrome", .002), B(M, (x - .045, -.569 - y, .27 + k * .315), (x + .045, -.564 - y, .31 + k * .315), "paper", 0)
            if y:
                B(M, (x - .20, -.55 - y, .08 + k * .315), (x + .20, -.55, .09 + k * .315), m, 0), [B(M @ T((x, -.56 - q * .022, 0)) @ RX(r.uniform(-9, 9)), (-.17, 0, .10 + k * .315), (.17, .004, .34 + k * .315 + r.uniform(0, .03)), r.choice(("mcard", "paper", "wbY")), 0) for q in range(9)]
    P(M, "vintage_radio_transceiver" if r.random() < .3 else "cardboard_box_01", -.24, -.28, 1.32, r.uniform(-15, 15), s=.8), P(M, "potted_plant_02", .25, -.27, 1.32, 0, s=.45), P(M, "office_notepads", .24, -.62, 0, 20, only="_a4_c")


@wall("bookcase", "office shop", 1.4, .6, 2.1)
def _(M, r):
    P(M, "wooden_bookshelf_worn", 0, -.30)
    for z in (.11, .39, .67, .96, 1.28):
        if r.random() < .9:
            I.book_row(M @ T((0, -.30, z)), -.55, r.uniform(0, .55), r.randint(0, 99))
    mag(M @ T((.2, -.3, 1.66)), r), B(M @ T((-.2, -.3, 1.66)) @ RZ(8), (-.2, -.14, 0), (.2, .14, .22), "mcard", .005)


@wall("coatstand", "office shop hall cinema hotel", .55, .5, 1.85)
def _(M, r):
    G = M @ T((0, -.26, 0))
    L(G, 0, 0, 0, [(0, 0), (.20, 0), (.20, .03), (.05, .07), (.025, .12), (.025, 1.70), (.045, 1.74), (0, 1.80)], "mahogany", 20)
    for k in range(5):
        TU(G @ RZ(72 * k), [(0, 0, 1.58), (.12, 0, 1.60), (.16, 0, 1.70)], .010, "oldbrass")
    hung(G @ RZ(20) @ T((0, -.10, 1.62)), .46, 1.0, r.choice(("clothB", "clothD", "mcA", "mcF")), r), hung(G @ RZ(150) @ T((0, -.10, 1.60)), .40, .75, r.choice(("clothA", "mcE", "mcB")), r), L(G @ T((.1, .1, 1.70)) @ RX(12), 0, 0, 0, [(.15, 0), (.10, .012), (.085, .10), (0, .11)], "mblack", 20)
    TU(G, [(.17, -.1, 0), (.14, -.05, .8), (.10, -.05, .86), (.08, -.07, .8)], .010, "mahogany")


@wall("watercooler", "office hall shop clinic", .5, .45, 1.45)
def _(M, r):
    B(M, (-.16, -.36, 0), (.16, -.03, .95), "mwhite", .02), B(M, (-.12, -.372, .62), (.12, -.30, .80), "hole", .004), [B(M, (x - .012, -.385, .74), (x + .012, -.365, .78), m, .003) for x, m in ((-.05, "enamelred"), (.05, "bluemetal"))]
    L(M, 0, -.195, .95, [(.06, 0), (.08, .05), (.135, .12), (.135, .34), (.12, .39), (0, .40)], "dwater", 26), C(M, .20, -.2, .55, .035, .3, "white", .04), [C(M, .02 + r.uniform(-.2, .2), -.42 + r.uniform(-.03, .05), .0, .034, .08, "paper", .026) for _ in range(3)]


@wall("radiator", "office shop hall clinic cinema hotel", 1.1, .22, .75, most=2)
def _(M, r):
    I.radiator(M, .9), cloth(M @ T((.2, -.17, .52)) @ RX(78), .3, .4, r.choice(("dlinen", "clothB", "dgown", "clothD")), r, .05) if r.random() < .7 else P(M, "rubber_boots", 0, -.2, 0, 0, s=.8)


@wall("plantstand", "office hall shop cinema hotel", .7, .65, 1.4)
def _(M, r):
    P(M, "potted_plant_01", 0, -.34, 0, r.uniform(0, 360), skip=("_leaves",) if r.random() < .35 else ()), cloth(M @ T((.2, -.45, 0)), .2, .2, "earth", r, .03)


@wall("sidelamp", "office hotel cinema shop", .65, .5, 1.1)
def _(M, r):
    P(M, "side_table_01", 0, -.27), L(M, -.05, -.27, .55, [(0, 0), (.08, 0), (.05, .03), (.03, .10), (.06, .18), (.02, .26), (.02, .32), (0, .32)], "porcelain", 22), L(M, -.05, -.27, .82, [(.15, 0), (.085, .19)], "shade", 24), P(M, "standing_picture_frame_01", .15, -.22, .55, -20), P(M, "cigarette_pack", .12, -.38, .55, 40), I.ashtray(M @ T((.17, -.34, .55)))


@wall("payphone", "hall shop cinema dock", .9, .4, 1.75)
def _(M, r):
    B(M, (-.40, -.32, .85), (.40, 0, .89), "steel", .005), [B(M, (x, -.32, .89), (x + .02, 0, 1.75), "dgreen", 0) for x in (-.4, .38)], B(M, (-.40, -.32, 1.75), (.40, 0, 1.79), "steel", .005), put("korean_public_payphone_01", M @ T((-.1, -.02, 1.33)), wall=True, s=.9)
    P(M, "book_encyclopedia_set_01", .2, -.15, .89, 90, only=None, s=.5) if 0 else B(M @ T((.22, -.16, .89)) @ RZ(12), (-.10, -.13, 0), (.10, .13, .045), "wbY", .006), TU(M, [(-.05, -.12, 1.2), (.08, -.3, .8), (.1, -.33, .45), (.1, -.33, .40)], .008, "chainsteel"), B(M, (.07, -.36, .20), (.13, -.31, .40), "black", .015)


@wall("trashpair", "shop hall cinema dock kitchen office", .95, .5, .95)
def _(M, r):
    P(M, "metal_trash_can", -.22, -.28, 0, 20, only="metal_trash_can_rust"), P(M, "trashbag", .24, -.26, 0, r.uniform(0, 360)), [C(M @ T((r.uniform(-.1, .45), -.5 + r.uniform(-.02, .08), .02)) @ RZ(r.uniform(0, 180)) @ RY(90), 0, 0, -.04, .03, .10, r.choice(("mcA", "mwhite", "steel")), .036, 12) for _ in range(4)]


@wall("mopset", "shop hall clinic kitchen wc cinema store", .8, .45, 1.45)
def _(M, r):
    G = M @ T((-.12, -.24, 0))
    B(G, (-.17, -.14, .06), (.17, .14, .34), "boxyellow", .03), B(G, (-.14, -.11, .34), (.14, .11, .345), "waterflood", 0), wheels(G, .14, .11, .03), B(G, (-.15, .0, .34), (.15, .13, .46), "boxyellow", .02), put("wooden_broom", G @ T((.02, .06, .18)) @ RX(-6) @ RY(8), only="_handle", s=.95), P(M, "WetFloorSign_01", .24, -.22, 0, -25), P(M, "all_purpose_cleaner", .10, -.36, 0, 40), cloth(G @ T((.1, -.12, .35)), .2, .22, "dlinen", r, .05)


@wall("bedroll", "shop hall cinema office store hotel", 1.95, .85, .5, most=2)
def _(M, r):
    G = M @ T((0, -.40, 0)) @ RZ(r.uniform(-4, 4))
    B(G, (-.92, -.33, 0), (.75, .33, .07), r.choice(("mcot", "dlinen", "mcC")), .03), cloth(G @ T((.05, -.05, .07)), 1.35, .72, r.choice(("mblanket", "clothB", "clothA", "clothD")), r, .10, 14), P(G, "throw_pillows_01", -.70, .05, .07, 80, only="_pillow01", s=.8), P(G, "vintage_flashlight", .82, .15, 0, 70), P(G, "long_life_food", .86, -.15, 0, 30, only="_beans"), mag(G @ T((-.15, -.42, 0)), r), A.shoe
    P(G, "standing_picture_frame_02", -.88, .30, 0, 70)


@wall("camp", "shop hall cinema office store", 1.35, .8, .95)
def _(M, r):
    P(M, "wooden_crate_02", -.28, -.3, 0, 6), P(M, "vintage_oil_lamp" if r.random() < .5 else "wooden_lantern_01", -.5, -.28, .46, 0, s=.7), P(M, "tea_set_01", -.15, -.28, .46, 20, only=("_teapot_01", "_cup_small"), s=.9), P(M, "long_life_food", -.30, -.14, .46, 0, only="_milk"), P(M, "plastic_jerrycan", .42, -.25, 0, 20), P(M, "plastic_jerrycan", .47, -.55, 0, 100), P(M, "pot_enamel_01", .1, -.62, 0, 40), P(M, "folding_wooden_stool", -.38, -.72, 0, 12, s=.85) if r.random() < .5 else cloth(M @ T((-.35, -.68, 0)), .5, .35, "clothB", r, .1)


@wall("luggage", "shop hall cinema hotel office store", 1.2, .6, .8, most=2)
def _(M, r):
    P(M, "vintage_suitcase", -.25, -.22, 0, 4, only="_01_"), put("vintage_suitcase", M @ T((-.2, -.40, 0)) @ RX(-8) @ RZ(8), only="_02_", s=.9), P(M, "trashbag", .38, -.28, 0, 40, s=.85), cloth(M @ T((.25, -.5, 0)), .4, .3, r.choice(("clothA", "mcE", "clothD")), r, .09), P(M, "rubber_duck_toy" if r.random() < .3 else "plastic_thermos", .02, -.56, 0, 200, s=.7)


@wall("stackchairs", "shop hall cinema office store clinic", .75, .75, 1.4)
def _(M, r):
    for k in range(r.randint(3, 5)):
        P(M, "plastic_monobloc_chair_01", r.uniform(-.01, .01), -.36, k * .11, 180 * 0 + r.uniform(-3, 3))


@wall("vending", "shop hall cinema office", .95, .75, 1.9)
def _(M, r):
    I.vending_machine(M @ T((0, -.38, 0))), [C(M @ T((r.uniform(-.4, .4), -.82, .031)) @ RY(90) @ T((0, 0, -.06)), 0, 0, 0, .031, .115, r.choice(("enamelred", "bluemetal", "steel")), n=14) for _ in range(3)]


@wall("gumball", "shop cinema hall", .8, .4, 1.35)
def _(M, r):
    for x, m in ((-.22, "enamelred"), (.20, "boxyellow")):
        L(M, x, -.2, 0, [(0, 0), (.14, 0), (.13, .03), (.03, .06), (.025, .68), (.09, .72)], "iron", 20), B(M, (x - .10, -.30, .72), (x + .10, -.10, .98), m, .015), L(M, x, -.2, .98, [(.09, 0), (.14, .08), (.145, .15), (.11, .25), (.06, .28)], "glassm", 22), L(M, x, -.2, .985, [(0, 0), (.09, .01), (.125, .06), (.10, .10), (0, .12)], r.choice(("boxred", "wbB", "wbY")), 16), L(M, x, -.2, 1.25, [(.07, 0), (.06, .04), (0, .05)], m, 18), cylinder(M @ T((x, -.30, .86)) @ RX(90), .03, .02, MATS["chrome"], n=14)


@wall("console", "office hotel cinema hall", 1.6, .65, 1.6)
def _(M, r):
    P(M, "ClassicConsole_01", 0, -.32), P(M, "mantel_clock_01", 0, -.30, .95), P(M, "brass_candleholders", -.50, -.3, .95, 0, only="_02", s=.7), P(M, "antique_ceramic_vase_01", .48, -.30, .95, 0, s=.8), P(M, "standing_picture_frame_01", .24, -.32, .95, -15), mag(M @ T((-.22, -.42, .95)), r)


@wall("lounge", "office hotel cinema hall", 1.0, .95, 1.1, most=2)
def _(M, r):
    P(M, r.choice(("modern_arm_chair_01", "GreenChair_01", "ArmChair_01")), -.02, -.52, 0, r.uniform(-20, 20)), cloth(M @ T((.0, -.50, .46)), .5, .55, r.choice(("mblanket", "clothB", "mcF")), r, .10)


@wall("typing", "office police", 1.25, .8, 1.2)
def _(M, r):
    P(M, "wooden_table_02", 0, -.38), I.typewriter(M @ T((-.05, -.36, .80)) @ RZ(r.uniform(-6, 6))), P(M, "binder_notebook", .36, -.33, .80, 80, only="_closed"), P(M, "stationery_supplies", -.42, -.2, .80, 0), P(M, "office_notepads", -.38, -.46, .80, 12, only=("_a4_stack", "_yellow_pad"), s=.6), P(M, "wooden_bucket_02", .30, -.45, 0, 0, s=.7)


@wall("copier", "office clinic police", .95, .7, 1.15)
def _(M, r):
    B(M, (-.42, -.62, .06), (.42, -.04, .86), "mcream", .02), B(M, (-.44, -.64, .86), (.44, -.02, .98), "mdevel", .02), B(M @ T((0, -.04, .985)) @ RX(r.choice((0, -38))), (-.42, -.56, 0), (.36, 0, .035), "mcream", .01), B(M, (.20, -.655, .90), (.42, -.638, .97), "bakelite", .003)
    for k in range(3):
        B(M, (-.38, -.632, .12 + k * .23), (.38, -.615, .32 + k * .23), "mdevel", .006), B(M, (-.08, -.645, .26 + k * .23), (.08, -.63, .28 + k * .23), "black", .003)
    B(M @ T((-.45, -.34, .66)) @ RY(-14), (-.24, -.16, 0), (0, .16, .012), "bakelite", 0), B(M @ T((-.45, -.34, .675)) @ RY(-14), (-.22, -.11, 0), (-.01, .11, .02), "paper", 0), I.papers


@wall("shelfgoods", "store shop kitchen office lab", 1.25, .52, 2.15, most=2)
def _(M, r):
    P(M, "steel_frame_shelves_01", 0, -.27)
    for z in (.13, .64, 1.14, 1.65):
        x = -.50
        while x < .42:
            n = r.choice(("cardboard_box_01", "plastic_crate_01", "metal_toolbox", "oil_tin", "cardboard_box_01", "wicker_basket_01", None, "small_oil_can_01", "wooden_crate_01"))
            w = {"cardboard_box_01": .4, "plastic_crate_01": .32, "metal_toolbox": .42, "oil_tin": .15, "wicker_basket_01": .4, None: .10, "small_oil_can_01": .28, "wooden_crate_01": .6}[n]
            if n and x + w < .52:
                P(M, n, x + w / 2, -.26, z, r.uniform(-8, 8), s=.9)
            x += w + .02


@wall("easel", "shop cinema hall office", .8, .7, 1.6)
def _(M, r):
    P(M, "standing_chalkboard_01", 0, -.38, 0, r.uniform(-14, 14))


@wall("standposter", "shop cinema hall", .75, .45, 1.6)
def _(M, r):
    G = M @ T((0, -.25, 0)) @ RZ(r.uniform(-12, 12))
    L(G, 0, 0, 0, [(0, 0), (.20, 0), (.19, .03), (.02, .06), (.018, .62)], "mgold", 24), B(G, (-.31, -.02, .60), (.31, .02, 1.56), "mgold", .008), quad(G @ T((0, -.022, 1.08)), .56, .88, r.choice(("ml_fall", "ml_safe", "ml_teddy", "ml_book")))


@wall("hydrantbox", "hall shop cinema dock store clinic office", .75, .3, 1.35)
def _(M, r):
    B(M, (-.32, -.22, .55), (.32, 0, 1.30), "enamelred", .012), B(M, (-.27, -.226, .60), (.27, -.218, 1.25), "hole", 0), [TU(M, [(-.22, -.215, .72 + k * .05), (.22, -.215, .74 + k * .05)], .022, "dlinen") for k in range(9)], B(M, (-.28, -.235, .59), (.28, -.228, 1.26), "glassm", 0), B(M, (.10, -.235, 1.02), (.2, -.225, 1.12), "oldbrass", .004), put("korean_fire_extinguisher_01", M @ T((-.12, -.18, 0)) @ RZ(20), s=.82)


# ---------------------------------------------------------------- back rooms
@wall("bench", "work store dock boiler", 1.75, .75, 1.5)
def _(M, r):
    B(M, (-.85, -.68, .80), (.85, -.03, .87), "bench", .008), [B(M, (x - .04, y - .04, 0), (x + .04, y + .04, .80), "bench", .004) for x in (-.78, .78) for y in (-.62, -.1)], B(M, (-.82, -.60, .18), (.82, -.08, .21), "bench", .004)
    P(M, "bench_vice_01", -.62, -.52, .87, 0), P(M, "metal_toolbox", .52, -.32, .87, 15), P(M, "oil_tin", -.12, -.2, .87, 30), P(M, "pipe_wrench", .05, -.46, .87, 70), P(M, "small_oil_can_01", .2, -.18, .87, 0), P(M, "metal_jerrycan", -.45, -.35, .21, 80), P(M, "plastic_crate_02", .2, -.34, .21, 6), P(M, "can_rusted", -.3, -.25, .87)
    B(M, (-.75, -.02, 1.0), (.75, 0, 1.5), "mply", 0), [TU(M, [(x, -.03, 1.42), (x, -.03, 1.42 - r.uniform(.12, .32))], .010, r.choice(("steel", "rustpaint", "enamelred"))) for x in [-.65 + k * .13 for k in range(11)] if r.random() < .75], cloth(M @ T((-.1, -.56, .87)), .24, .2, "clothB", r, .04)


@wall("drums", "work store dock boiler sewer", 1.35, .7, 1.0)
def _(M, r):
    P(M, "Barrel_01", -.34, -.34, 0, 40), P(M, "barrel_03", .30, -.36, 0, 130), P(M, "metal_jerrycan_green", .02, -.60, 0, 15), P(M, "oil_tin", -.34, -.34, .88, 50), cloth(M @ T((.3, -.34, .93)), .4, .3, "clothB", r, .05)


@wall("toolchest", "work store dock boiler", .85, .5, 1.2)
def _(M, r):
    P(M, "metal_tool_chest", 0, -.24, 0, 2, s=1.15), P(M, "vintage_electric_kettle", -.12, -.22, .75, 30), P(M, "plastic_thermos", .2, -.24, .75), put("sledgehammer_01", M @ T((.44, -.12, 0)) @ RX(-5))


@wall("spools", "work store dock boiler", 1.1, .75, .9)
def _(M, r):
    for x, y, q, h in ((-.2, -.36, .32, .42), (.36, -.32, .20, .28)):
        G = M @ T((x, y, 0))
        for z in (0, h - .03):
            C(G, 0, 0, z, q, .03, "mply", n=28)
        L(G, 0, 0, .03, [(q * .5, 0)] + [(q * (.80 + .05 * (k % 2)), .02 + (h - .1) * k / 10) for k in range(11)] + [(q * .5, h - .06)], r.choice(("black", "rubber", "enamelred")), 26)
    TU(M, [(.1, -.4, .25), (.25, -.68, .02), (-.1, -.74, .015), (-.4, -.68, .015), (-.5, -.45, .015)], .012, "black"), P(M, "bolt_cutters_01", .36, -.3, .30, 40, s=.6) if 0 else P(M, "circuit_board", .36, -.32, .29, 20, s=.7)


@wall("ladder", "work store dock boiler shop", .7, .35, 2.3)
def _(M, r):
    G = M @ T((0, -.30, 0)) @ RX(-8) @ RY(r.uniform(-3, 3))
    [B(G, (x - .02, -.02, 0), (x + .02, .02, 2.25), "bench", .004) for x in (-.2, .2)], [B(G, (-.2, -.012, .25 + k * .28), (.2, .012, .28 + k * .28), "bench", 0) for k in range(7)], P(M, "wooden_bucket_02", .02, -.18, 0, 0, s=.6)


@wall("pallet", "store dock work boiler", 1.3, .95, 1.0)
def _(M, r):
    G = M @ T((0, -.5, 0)) @ RZ(r.uniform(-5, 5))
    [B(G, (-.6, y - .05, .10), (.6, y + .05, .125), "bench", 0) for y in (-.4, -.24, -.08, .08, .24, .4)], [B(G, (x - .04, -.45, 0), (x + .04, .45, .10), "bench", 0) for x in (-.52, 0, .52)]
    for k in range(3):
        for x in (-.32, .30):
            if k < 2 or x < 0:
                P(G, "cement_bag", x, 0, .125 + k * .15, 90 * (k % 2) * 0 + r.uniform(-6, 6))
    P(G, "rusted_spade_01", .55, -.2, 0, 20) if 0 else cloth(G @ T((.3, .1, .43)), .6, .5, "burlap", r, .08)


@wall("genset", "work dock boiler store", 1.15, .7, .75)
def _(M, r):
    P(M, "portable_generator", -.1, -.36, 0, r.uniform(-15, 15)), P(M, "metal_jerrycan", .42, -.25, 0, 70), TU(M, [(-.3, -.4, .3), (-.52, -.6, .02), (-.2, -.70, .015), (.3, -.62, .015), (.5, -.66, .015)], .010, "black")


@wall("lpg", "kitchen dock work", .75, .45, .8)
def _(M, r):
    P(M, "small_lpg_tank", -.16, -.24), P(M, "propane_tank", .20, -.22, 0, 60), TU(M, [(-.16, -.2, .6), (-.1, -.05, .75), (.2, -.02, .72), (.3, 0, .72)], .008, "orange" if "orange" in MATS else "rubber")


@wall("kitchenrack", "kitchen cook", 1.2, .52, 1.8)
def _(M, r):
    for x in (-.56, .56):
        for y in (-.45, -.05):
            C(M, x, y, 0, .013, 1.75, "chrome", n=8)
    for z in (.2, .65, 1.1, 1.55):
        B(M, (-.57, -.47, z), (.57, -.03, z + .018), "stainless", .002)
        x = -.46
        while x < .46:
            q = r.uniform(.07, .15)
            k = r.random()
            (L(M, x + q, -.25, z + .018, [(0, 0), (q * .95, 0), (q, .02), (q, q * 1.1), (q * .95, q * 1.1), (q * .92, .02), (0, .02)], r.choice(("steel", "stainless", "enamel")), 20) if k < .5 else bottle(M, x + q, -.2, z + .018, r, s=1.3) if k < .75 else [L(M, x + q, -.25, z + .018 + j * .014, [(0, 0), (q * .5, 0), (q, .018), (q * .9, .016), (0, .006)], "porcelain", 20) for j in range(5)] if k < .92 else 0)
            x += 2 * q + .03


@wall("fridge", "kitchen cook office", .78, .75, 1.8)
def _(M, r):
    B(M, (-.35, -.66, .05), (.35, -.04, 1.75), "mcream", .05), B(M, (-.355, -.70, .07), (.355, -.655, 1.15), "mcream", .03), B(M, (-.355, -.70, 1.17), (.355, -.655, 1.74), "mcream", .03), [B(M, (.24, -.735, z), (.27, -.70, z + .22), "chrome", .006) for z in (.85, 1.22)], quad(M @ T((-.1, -.702, 1.45)), .14, .2, "doc1"), quad(M @ T((.08, -.702, .98)) @ RY(5), .12, .09, "photo1"), P(M, "cardboard_box_01", 0, -.35, 1.75, 80, s=.8)


# ---------------------------------------------------------------- free-standing
@isle("gurney", "clinic", 2.1, .9, 1.0)
def _(M, r):
    for z in (.30,):
        B(M, (-.85, -.28, z), (.85, .28, z + .02), "steel")
    TU(M, [(-.95, -.3, .72), (.95, -.3, .72), (.95, .3, .72), (-.95, .3, .72), (-.95, -.3, .72)], .016, "chrome"), [TU(M, [(x, y, .10), (-x * .8, y, .72)], .012, "chrome") for x in (-.7, .7) for y in (-.27, .27)], wheels(M, .72, .27, .06)
    B(M, (-.92, -.28, .73), (.92, .28, .81), "bakelite", .03), cloth(M @ T((-.05, -.02, .81)), 1.5, .72, "dlinen", r, .09, 14), B(M @ T((.72, 0, .81)) @ RZ(8), (-.16, -.24, 0), (.16, .24, .10), "dlinen", .045), quad(M @ T((-.1, -.02, .905)) @ RX(-90), .45, .4, "blood") if 0 else 0, P(M, "medical_box", -.3, 0, .32, 90), cloth(M @ T((.35, -.02, .32)), .4, .4, "dgown", r, .1)


@isle("medcart", "clinic lab", .95, .65, 1.1)
def _(M, r):
    cart(M, .72, .44, (.16, .50, .84)), [bottle(M, r.uniform(-.3, .3), r.uniform(-.16, .16), z + .02, r) for z in (.16, .5, .84, .84, .84)], L(M, .12, -.05, .86, [(0, 0), (.10, .004), (.13, .035), (.125, .035), (.095, .01), (0, .008)], "stainless", 22), cloth(M @ T((-.17, .0, .86)), .24, .28, "dlinen", r, .04), B(M @ RZ(6), (-.28, -.12, .52), (-.02, .10, .64), "white", .006), B(M @ RZ(-9), (.05, -.12, .18), (.30, .12, .34), "wbB", .008), TU(M, [(.10, -.02, .885), (.2, .04, .885)], .004, "chrome")


@isle("chairpile", "shop hall cinema office clinic", 1.3, 1.1, 1.0)
def _(M, r):
    P(M, "SchoolChair_01", -.28, .1, 0, 25), put("SchoolChair_01", M @ T((.28, -.05, .28)) @ RX(90) @ RZ(40)), cloth(M @ T((-.25, .1, .47)), .35, .5, "clothD", r, .08), P(M, "cardboard_box_01", .42, .36, 0, 30)


@isle("supplystack", "clinic shop hall cinema", 1.3, .95, 1.0)
def _(M, r):
    from rooms_mall import sheet
    for x, y, z, a in ((-.3, 0, 0, 5), (.34, .04, 0, -8), (-.02, .0, .385, 14)):
        G = M @ T((x, y, z)) @ RZ(a)
        B(G, (-.29, -.2, 0), (.29, .2, .36), "mwhite", .014), B(G, (-.30, -.21, .32), (.30, .21, .385), "mteal", .01), [sheet(G @ RZ(q) @ T((0, -.203, .17)), "ml_crate", .36) for q in (0, 180)]
    B(M @ T((.45, -.33, 0)) @ RZ(30), (-.2, -.14, 0), (.2, .14, .02), "mteal", .005), P(M, "medical_tape", -.05, -.05, .77), P(M, "clipboard", .06, .04, .77, 60)


@isle("handtruck", "shop store dock work hall", 1.0, .9, 1.45)
def _(M, r):
    P(M, "hand_truck", 0, .15), P(M, "cardboard_box_01", 0, -.10, .06, 4, s=1.15), P(M, "cardboard_box_01", .02, -.09, .46, -9, s=.95), P(M, "plastic_crate_01", .42, -.2, 0, 40)


@isle("tableset", "shop hall cinema kitchen office", 1.5, 1.3, 1.0)
def _(M, r):
    P(M, "round_wooden_table_01", 0, .05, 0, 0, s=.75), P(M, "dining_chair_02", -.62, -.1, 0, 75), put("dining_chair_02", M @ T((.45, -.48, .22)) @ RX(90) @ RZ(70)), P(M, "tea_set_01", 0, .05, .757, 40, only=("_cup_small", "_teapot", "_saucer"), s=.8), P(M, "vintage_radio_transceiver", .18, .2, .757, 160, s=.6), P(M, "office_notepads", -.2, -.05, .757, 60, only="_yellow_pad", s=.7)


@isle("bench2", "hall", 1.35, .65, .95)
def _(M, r):
    P(M, "painted_wooden_bench"), cloth(M @ T((.3, -.05, .44)), .4, .4, "clothB", r, .1), P(M, "vintage_suitcase", -.45, -.45, 0, 80, only="_02_", s=.7)


@isle("crates", "store dock work boiler kitchen", 1.3, .9, .9)
def _(M, r):
    P(M, "wooden_military_crate", -.05, .1, 0, 5), P(M, "wooden_crate_02", .0, .08, .46, -8, s=.85), P(M, "metal_toolbox", .45, -.32, 0, 40), P(M, "crowbar_01", 0, -.05, .85, 0) if 0 else P(M, "oil_tin", -.5, -.3, 0)


@isle("archive", "office clinic police hotel photo", 1.3, 1.0, .75)
def _(M, r):
    for x, y, z, a, m in ((-.32, .12, 0, 8, "mcard"), (-.30, .10, .30, -6, "cartan"), (.25, .20, 0, -14, "mcard"), (.32, -.28, 0, 32, "cartan")):
        G = M @ T((x, y, z)) @ RZ(a)
        B(G, (-.21, -.16, 0), (.21, .16, .28), m, .005), B(G, (-.045, -.162, .17), (.045, -.158, .20), "hole", 0), quad(G @ T((0, -.163, .09)), .14, .08, "paper")
        if z or x > 0:
            B(G, (-.19, -.14, .275), (.19, .14, .282), "hole", 0), [B(G @ T((-.17 + k * .032, 0, .06)) @ RY(r.uniform(-5, 5)), (0, -.13, 0), (.012, .13, r.uniform(.21, .28)), r.choice(("paper", "mcard", "wbY", "mteal", "enamelred")), 0) for k in range(10)]
    B(M @ T((-.05, -.36, 0)) @ RZ(50), (-.22, -.17, 0), (.22, .17, .05), "cartan", .004), [quad(M @ T((r.uniform(-.55, .5), r.uniform(-.48, -.1), .004 + k * .002)) @ RZ(r.uniform(0, 360)) @ RX(-90), .15, .21, r.choice(("doc0", "doc1", "doc2", "doc3"))) for k in range(7)]


@isle("popspill", "cinema", 1.1, 1.0, .45)
def _(M, r):
    G = M @ T((.12, .05, .12)) @ RZ(40) @ RX(90)
    L(G, 0, 0, -.12, [(0, 0), (.085, 0), (.12, .26), (.115, .26), (.08, .01)], "mcA", 24)
    for _ in range(190):
        a, q = r.uniform(0, 6.28), abs(r.gauss(0, .24))
        L(M, -.1 + q * math.cos(a), -.22 + q * math.sin(a), .010 + max(0, .05 - q * .25) * r.random(), [(0, -.011), (.013, 0), (0, .011)], "dlinen", 6)
    [C(M @ T((r.uniform(-.4, .45), r.uniform(-.4, .4), .035)) @ RZ(r.uniform(0, 360)) @ RY(90), 0, 0, -.05, .030, .12, "mcA" if k % 2 else "white", .042, 14) for k in range(3)], cloth(M @ T((.3, .3, 0)), .35, .3, "mcA", r, .08)


@isle("fallenchair", "office hotel cinema shop", 1.1, 1.0, .5)
def _(M, r):
    put("dining_chair_02", M @ T((0, .1, .21)) @ RZ(20) @ RX(90)), [B(M @ T((r.uniform(-.5, .5), r.uniform(-.45, .1), .004)) @ RZ(r.uniform(0, 360)) @ RX(r.uniform(-12, 12)), (-.035, -.02, 0), (r.uniform(.0, .05), .03, .008), "porcelain", 0) for _ in range(12)], L(M @ T((.35, -.25, .055)) @ RZ(30) @ RX(90), 0, 0, 0, [(0, 0), (.05, 0), (.085, .06), (.08, .12), (.075, .12), (.08, .06), (0, .01)], "porcelain", 22), cloth(M @ T((-.3, -.25, 0)), .4, .3, "clothB", r, .07)


@isle("fallenscreen", "clinic lab", 1.7, 1.1, .4)
def _(M, r):
    for i, (q, h) in enumerate(((-6, 5), (22, 1))):
        G = M @ T((-.75 + i * .72, .35 - i * .05, .03 + i * .02)) @ RZ(q) @ RX(-90 + h)
        TU(G, [(0, 0, 0), (0, 0, .85), (.62, 0, .85), (.62, 0, 0), (0, 0, 0)], .012, "chrome")
        n = 14
        mesh("scr", [(.02 + .58 * k / n, .012 * math.sin(k * 1.9 + i) + .02, z) for z in (.03, .82) for k in range(n + 1)], [(k, k + 1, k + n + 2, k + n + 1) for k in range(n)], G, MATS["dlinen"], True)
    [B(M @ T((r.uniform(-.7, .7), r.uniform(-.5, .3), .01)) @ RZ(r.uniform(0, 360)), (-.03, -.012, 0), (.03, .012, .008), "glassm", 0) for _ in range(9)], cloth(M @ T((.1, -.35, 0)), .5, .3, "dgown", r, .08)


@isle("paintpots", "photo work store shop", .9, .7, .9)
def _(M, r):
    P(M, "metal_stool_02", 0, 0), P(M, "wicker_basket_01", 0, 0, .46, 20), cloth(M @ T((.0, .0, .55)), .3, .24, "clothD", r, .08), P(M, "small_oil_can_01", .35, -.15, 0, 30), mag(M @ T((-.32, -.2, 0)), r)


# ---------------------------------------------------------------- spills: flat enough to walk over, for the open middle of a room
SC = {}
spill = lambda *a, **k: reg(SC, *a, **k)


def strip(M, pts, w, mat, y=.004):
    """Ribbon lying on the floor along a curve: unrolled bandage, paper, film, wheel track."""
    v = []
    for i, p in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        d = Vector((b[0] - a[0], b[1] - a[1], 0)).normalized()
        v += [(p[0] - d.y * w / 2, p[1] + d.x * w / 2, y + (.006 if i % 2 else 0)), (p[0] + d.y * w / 2, p[1] - d.x * w / 2, y)]
    return mesh("strip", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pts) - 1)], M, MATS[mat], True)


def curve(r, L=1.6, n=16, wob=.35):
    a, x, y, o = r.uniform(-.5, .5), -L / 2, 0, []
    for _ in range(n):
        o.append((x, y)); x += L / n * math.cos(a); y += L / n * math.sin(a); a += r.uniform(-wob, wob)
    return o


@spill("traytip", "clinic lab", 1.8, 1.5, .1)
def _(M, r):
    strip(M, curve(r), .075, "dlinen"), cylinder(M @ T((.85, .15, .03)) @ RX(90), .03, .075, MATS["dlinen"], n=16)
    L(M @ T((-.3, .35, .03)) @ RX(165) @ Matrix.Diagonal((1.3, .8, 1, 1)), 0, 0, 0, [(0, 0), (.11, .003), (.14, .035), (.13, .035), (.10, .008), (0, .006)], "stainless", 24)
    for k in range(7):
        G = M @ T((r.gauss(-.1, .35), r.gauss(.1, .3), .006)) @ RZ(r.uniform(0, 360))
        TU(G, [(-.07, 0, 0), (.07, .004 * (k % 3), 0)], .003, "chrome") if k % 2 else cloth(G, .11, .10, r.choice(("dlinen", "dgown")), r, .02)
    [cylinder(M @ T((r.gauss(.1, .3), r.gauss(-.2, .25), .008)) @ RZ(r.uniform(0, 360)) @ RX(90), .007, .08, MATS["blood"], n=8) for _ in range(6)], [B(M @ T((r.gauss(-.3, .2), r.gauss(-.3, .15), .004)) @ RZ(r.uniform(0, 360)), (-.02, -.012, 0), (.02, .012, .004), "glassm", 0) for _ in range(14)]


@spill("tracks", "clinic lab hall dock", 2.6, 1.0, .05)
def _(M, r):
    c = curve(r, 2.6, 26, .10)
    for o in (-.27, .27):
        strip(M, [(x, y + o) for x, y in c][: r.randint(16, 26)], .035, "mud2", .0035)


@spill("filespill", "office police clinic photo hotel", 1.8, 1.4, .1)
def _(M, r):
    for k in range(13):
        G = M @ T((r.gauss(0, .42), r.gauss(0, .32), .004 + k * .0012)) @ RZ(r.uniform(0, 360))
        B(G, (-.15, -.11, 0), (.15, .11, .006), r.choice(("mcard", "mteal", "wbY")), .002) if k % 5 == 0 else quad(G @ RX(-90), .15, .21, r.choice(("doc0", "doc1", "doc2", "doc3", "photo1", "photo3")))
    put("office_notepads", M @ T((.4, .2, .0)), only="_yellow_pad", s=.7), [TU(M @ T((r.gauss(.1, .3), r.gauss(0, .3), .006)) @ RZ(r.uniform(0, 360)), [(-.07, 0, 0), (.07, 0, 0)], .004, r.choice(("enamelred", "boxyellow", "black"))) for _ in range(5)]


@spill("bagspill", "shop hall cinema kitchen", 1.7, 1.4, .2)
def _(M, r):
    cloth(M @ T((-.45, .1, 0)), .5, .42, "white2", r, .10), cloth(M @ T((.45, .3, 0)), .42, .34, r.choice(("clothA", "mcA", "mcE", "clothD")), r, .07)
    [cylinder(M @ T((r.gauss(.05, .3), r.gauss(-.1, .25), .037)) @ RZ(r.uniform(0, 360)) @ RX(90), .037, .10, MATS[r.choice(("enamelred", "steel", "bluemetal", "mcB"))], n=18) for _ in range(5)]
    mag(M @ T((.25, -.45, 0)), r), mag(M @ T((-.1, .5, 0)), r), A.shoe
    [B(M @ T((r.gauss(-.1, .3), r.gauss(.1, .3), 0)) @ RZ(r.uniform(0, 360)), (-.05, -.035, 0), (.05, .035, .025), r.choice(("mcA", "wbY", "mpink", "mteal")), .003) for _ in range(4)]


@spill("toolspill", "work store dock boiler", 1.6, 1.3, .1)
def _(M, r):
    put("pipe_wrench", M @ T((-.3, .1, .02)) @ RZ(40) @ RX(90)), TU(M, [(*p, .012) for p in curve(r, 1.7, 14, .7)], .010, "black"), [C(M, r.gauss(0, .3), r.gauss(0, .25), 0, .012, .008, "steel", n=6) for _ in range(12)], cloth(M @ T((.4, -.2, 0)), .3, .26, "clothB", r, .05), flat
    put("rusted_spade_01", M @ T((.2, .4, .05)) @ RZ(15) @ RX(90))


# ---------------------------------------------------------------- upper wall: origin at the height given by the placer
def _doc(M, r, names, w, n=1):
    for k in range(n):
        PR(M @ T((r.uniform(-.02, .02) + (k - (n - 1) / 2) * w * 1.12, 0, r.uniform(-.04, .04))), r.choice(names), w, r.uniform(-3, 3))


@up("notices", "clinic office police lab shop hall store dock work", .8, .1, .5, most=2)
def _(M, r):
    I.corkboard(M, .72, .46), [PR(M @ T((-.24 + k * .16 + r.uniform(-.02, .02), -.018, r.uniform(-.09, .09))), r.choice(("doc0", "doc1", "doc2", "doc3", "calendar", "ml_list", "photo2", "newspaper")), r.uniform(.10, .15), r.uniform(-9, 9)) for k in range(4)]


@up("clock", "clinic office shop hall kitchen police lab dock store cinema", .4, .1, .4)
def _(M, r):
    put("wall_clock", M, wall=True, s=1.05)


@up("lightbox", "clinic", .95, .1, .55)
def _(M, r):
    B(M, (-.44, -.07, -.24), (.44, 0, .24), "mwhite", .01), B(M, (-.41, -.074, -.20), (-.01, -.068, .20), "mlampw", 0), B(M, (.01, -.074, -.20), (.41, -.068, .20), "tubeoff", 0), quad(M @ T((-.21, -.077, 0)), .30, .38, "bwx_h_film0"), quad(M @ T((.18, -.077, -.02)) @ RY(4), .28, .36, "bwx_h_film1")


@up("dispensers", "clinic lab wc", .8, .15, .35)
def _(M, r):
    B(M, (-.36, -.10, -.14), (-.12, 0, .12), "steel", .01), cloth(M @ T((-.24, -.05, -.16)) @ RX(85), .2, .12, "paper", r, .01)
    for k, m in enumerate(("wbB", "white", "boxyellow")):
        B(M, (0 + k * .125, -.09, -.05), (.115 + k * .125, 0, .19), m, .006), cloth(M @ T((.058 + k * .125, -.095, .05)) @ RX(80), .05, .06, "dgown", r, .02)
    B(M, (.0, -.10, -.18), (.16, 0, -.08), "boxred", .008)


@up("gasoutlets", "clinic lab", .75, .12, .3)
def _(M, r):
    B(M, (-.34, -.035, -.10), (.34, 0, .10), "mdevel", .006)
    for k, m in enumerate(("greenmetal", "white", "boxyellow", "bakelite")):
        cylinder(M @ T((-.25 + k * .165, -.035, 0)) @ RX(90), .035, .03, MATS[m], n=18), cylinder(M @ T((-.25 + k * .165, -.065, 0)) @ RX(90), .015, .03, MATS["chrome"], n=12)
    L(M, -.25, -.12, -.12, [(.015, .1), (.02, 0), (.03, -.05), (.0, -.05)], "glassm", 14), TU(M, [(-.25, -.12, -.16), (-.2, -.15, -.5), (-.05, -.13, -.62), (.05, -.12, -.3)], .004, "dgreen")


@up("shelfbox", "clinic lab office shop kitchen store work", .85, .25, .4, most=2)
def _(M, r):
    B(M, (-.40, -.22, -.12), (.40, 0, -.10), r.choice(("bench", "mwhite", "steel")), .003), [B(M, (x - .01, -.18, -.24), (x + .01, 0, -.12), "iron", 0) for x in (-.3, .3)]
    x = -.36
    while x < .33:
        k = r.random()
        if k < .4:
            bottle(M, x + .04, -.11, -.10, r); x += .09
        elif k < .7:
            q = r.uniform(.10, .2); B(M @ T((x + q / 2, -.11, -.10)) @ RZ(r.uniform(-8, 8)), (-q / 2, -.08, 0), (q / 2, .08, r.uniform(.08, .2)), r.choice(("cartan", "mcard", "white", "wbB")), .004); x += q + .02
        elif k < .85:
            for _ in range(r.randint(2, 5)):
                B(M, (x, -.18, -.10), (x + .03, -.02, r.uniform(.08, .14)), r.choice(("mcA", "mcB", "mcF", "mcard", "bakelite")), .002); x += .032
        else:
            x += .1


@up("pictures", "office hotel cinema hall", 1.0, .1, .7, most=2)
def _(M, r):
    put("fancy_picture_frame_01", M @ T((-.22, 0, .05)) @ RY(r.uniform(-4, 3)), wall=True, s=.7), put("hanging_picture_frame_02", M @ T((.24, 0, .12)), wall=True, s=.55), put("hanging_picture_frame_03", M @ T((.22, 0, -.2)) @ RY(r.choice((0, 14))), wall=True, s=.55)


@up("sconce", "office hotel cinema hall", .35, .25, .5, most=2)
def _(M, r):
    I.sconce(M, False)


@up("adposters", "shop hall cinema", 1.1, .06, .85, most=2)
def _(M, r):
    a = r.sample(["ml_fall", "ml_safe", "ml_teddy", "ml_book", "ml_album1", "ml_notice", "ml_film3"], 2)
    PR(M @ T((-.27, 0, 0)), a[0], .40, r.uniform(-3, 3)), PR(M @ T((.27, 0, -.04)), a[1], .42, r.uniform(-6, 2))


@up("missing", "shop hall cinema", .9, .06, .6)
def _(M, r):
    [PR(M @ T((-.30 + (k % 4) * .19 + r.uniform(-.02, .02), 0, .14 - (k // 4) * .27 + r.uniform(-.02, .02))), f"lower_missing{k % 6}", .15, r.uniform(-7, 7)) for k in range(7)]


@up("ventgrille", "clinic office shop hall kitchen store dock work cinema lab", .65, .06, .45, most=2)
def _(M, r):
    B(M, (-.30, -.02, -.20), (.30, 0, .20), "steel", .004), B(M, (-.26, -.024, -.16), (.26, -.018, .16), "hole", 0), [B(M @ T((0, -.024, -.14 + k * .035)) @ RX(35), (-.26, -.012, 0), (.26, .012, .002), "steel", 0) for k in range(9)], quad(M @ T((0, -.012, -.36)), .5, .5, "soot") if 0 else 0


@up("alarm", "clinic office shop hall kitchen store dock work cinema lab police", .4, .12, .5)
def _(M, r):
    B(M, (-.06, -.05, -.18), (.06, 0, -.02), "enamelred", .008), cylinder(M @ T((0, 0, .12)) @ RX(90), .085, .05, MATS["enamelred"], .07, 24), TU(M, [(0, -.01, -.02), (0, -.01, .06)], .008, "steel"), TU(M, [(0, -.01, .2), (0, -.01, .9)], .008, "steel")


@up("camera", "shop hall dock store cinema office police lab clinic", .4, .55, .4)
def _(M, r):
    put("security_camera_01", M @ T((0, -.28, -.1)) @ RZ(r.uniform(-30, 30)))


@up("fusebox", "store dock work boiler kitchen shop office cinema clinic", .5, .18, .6)
def _(M, r):
    put("power_box_01", M, wall=True, s=.95), [TU(M, [(x, -.03, .22), (x, -.03, 1.1)], .010, "steel") for x in (-.06, .0, .07)]


@up("pipes", "store dock work boiler kitchen wc", 1.3, .2, .6)
def _(M, r):
    for z, q, m in ((.12, .035, "rust"), (0, .022, "copper"), (-.1, .022, "steel")):
        TU(M, [(-.65, -.06, z), (.65, -.06, z)], q, m), [B(M, (x - .01, -.10, z - q - .01), (x + .01, 0, z + q + .01), "iron", 0) for x in (-.4, .4)]
    K.valve(M @ T((.12, -.12, .12)) @ RX(90), .07)


@up("lamp", "store dock work boiler", .4, .3, .6, most=2)
def _(M, r):
    put("industrial_wall_lamp", M, wall=True)


@up("hooks", "clinic office kitchen store work hotel cinema shop", .85, .2, .95)
def _(M, r):
    B(M, (-.38, -.02, .28), (.38, 0, .36), "bench", .004), [TU(M, [(x, -.02, .32), (x, -.07, .31), (x, -.08, .35)], .006, "oldbrass") for x in (-.3, -.1, .1, .3)], hung(M @ T((-.27, -.03, .33)), .34, .85, r.choice(("dgown", "dlinen", "mcA", "clothB")), r), hung(M @ T((.12, -.03, .33)), .28, .6, r.choice(("clothD", "clothA", "dgown")), r)


# ---------------------------------------------------------------- ceiling: origin on the ceiling, z up
@ceil("vent", "clinic office shop hall cinema lab kitchen police hotel", .7, .7, .06, most=2)
def _(M, r):
    B(M, (-.30, -.30, -.02), (.30, .30, 0), "mwhite", .004), B(M, (-.26, -.26, -.024), (.26, .26, -.018), "hole", 0), [B(M @ T((0, -.23 + k * .065, -.026)) @ RX(35), (-.26, -.02, 0), (.26, .02, .002), "mwhite", 0) for k in range(8)]


@ceil("smoke", "clinic office shop hall cinema lab kitchen store police hotel", .3, .3, .06, most=2)
def _(M, r):
    L(M, 0, 0, -.05, [(0, 0), (.045, 0), (.065, .03), (.065, .05)], "white", 22), C(M, .03, .02, -.054, .006, .006, "led", n=8)


@ceil("duct", "store dock work boiler kitchen", 2.6, .6, .5)
def _(M, r):
    B(M, (-1.3, -.22, -.42), (1.3, .22, -.08), "steel", .01), [B(M, (x - .02, -.24, -.44), (x + .02, .24, -.06), "stainless", 0) for x in (-1.25, -.45, .45, 1.25)], [TU(M, [(x, y, -.1), (x, y, .0)], .006, "iron") for x in (-.9, .9) for y in (-.2, .2)], B(M, (-.2, -.23, -.34), (.2, -.225, -.16), "hole", 0)


@ceil("track", "clinic", 2.2, .3, .08)
def _(M, r):
    B(M, (-1.1, -.02, -.05), (1.1, .02, 0), "steel", .003), [TU(M, [(x, 0, -.05), (x, 0, -.35), (x + .03, 0, -.42), (x + .05, 0, -.36)], .005, "chrome") for x in (-.7, -.62, .4)], B(M, (.33, -.015, -.66), (.47, .015, -.40), "glassm", .015), TU(M, [(.4, 0, -.66), (.43, .02, -1.0), (.38, 0, -1.25)], .003, "glassm")


@ceil("sprinkler", "shop hall cinema store dock office kitchen", 2.4, .2, .15, most=2)
def _(M, r):
    TU(M, [(-1.2, 0, -.07), (1.2, 0, -.07)], .018, "enamelred"), [C(M, x, 0, -.16, .010, .08, "oldbrass", n=10) for x in (-.8, .8)], [C(M, x, 0, -.165, .025, .006, "oldbrass", n=14) for x in (-.8, .8)], [B(M, (x - .01, -.025, -.09), (x + .01, .025, 0), "iron", 0) for x in (-1.05, 0, 1.05)]


@ceil("cables", "clinic shop hall cinema office store dock lab police", 1.6, .5, 1.0)
def _(M, r):
    for k in range(4):
        x, l = r.uniform(-.6, .6), r.uniform(.3, .85)
        TU(M, [(x, 0, 0), (x + .05, .03, -l * .5), (x + r.uniform(-.1, .15), -.05, -l)], .005, r.choice(("black", "black", "enamelred")))
    TU(M, [(-.8, .1, 0), (-.3, .05, -.25), (.3, .1, -.18), (.8, .1, 0)], .007, "black")


# ---------------------------------------------------------------- small things for table tops: radius, height, themes
def small(name, themes, rad, h, fn):
    SM[name] = (fn, themes.split(), rad, h)


def _m(asset, s=1.0, **k):
    return lambda M, r: put(asset, M @ RZ(r.uniform(-60, 60)), s=s, **k)


for _n, _t, _r, _h, _a in (("thermos", "any", .07, .32, _m("plastic_thermos")), ("keys", "office shop police", .05, .02, lambda M, r: [TU(M @ RZ(a), [(0, 0, .004), (.045, 0, .004)], .003, "oldbrass") for a in (0, 35, 80)]),
                           ("flashlight", "shop store work police hall cinema", .13, .14, _m("vintage_flashlight", .8)), ("tape", "clinic", .03, .03, _m("medical_tape")), ("medbox", "clinic", .27, .11, _m("medical_box", .85)), ("microscope", "lab clinic", .13, .4, _m("vintage_microscope")),
                           ("pencils", "office clinic shop police lab", .08, .16, _m("stationery_supplies", 1, only="_pencilcup")), ("stapler", "office clinic shop police", .1, .1, _m("vintage_stapler")), ("notes", "office clinic shop police lab", .12, .02, _m("office_notepads", .7, only="_yellow_pad")),
                           ("sticky", "office clinic shop", .05, .03, _m("office_notepads", 1, only="_sticky_stack")), ("a4", "office clinic shop police lab", .16, .03, _m("office_notepads", .8, only="_a4_stack")), ("binder", "office clinic police lab", .17, .03, _m("binder_notebook", 1, only="_closed")),
                           ("clip", "clinic office police lab store dock", .18, .04, _m("clipboard")), ("phone", "office shop clinic police cinema hall", .16, .15, None), ("cans", "shop hall cinema kitchen store", .08, .1, _m("russian_food_cans_01", 1, only="_can_fish")),
                           ("beans", "shop hall cinema kitchen store", .06, .15, _m("long_life_food", 1, only="_beans")), ("milk", "shop hall cinema kitchen", .06, .24, _m("long_life_food", 1, only="_milk")), ("cup", "any", .05, .1, None), ("papercups", "clinic office cinema shop hall", .06, .15, None),
                           ("radio", "office shop store hall police cinema", .3, .43, _m("vintage_radio_transceiver", .8)), ("clock2", "office shop clinic hotel", .07, .17, _m("alarm_clock_01")), ("frame", "office shop hotel", .11, .25, _m("standing_picture_frame_01")), ("cigs", "office shop store work dock police cinema", .05, .11, _m("cigarette_pack")),
                           ("ash", "office shop cinema dock police hotel", .08, .05, lambda M, r: I.ashtray(M)), ("bottleset", "clinic lab", .11, .22, None), ("dish", "clinic lab", .13, .05, None), ("gloves", "clinic lab", .14, .1, None), ("swabs", "clinic lab", .06, .15, None),
                           ("tubes", "clinic lab", .12, .13, None), ("cloth", "any", .15, .05, lambda M, r: cloth(M, .24, .2, r.choice(("dlinen", "clothB", "clothD")), r, .05)), ("candle", "shop hall cinema office hotel", .05, .1, None), ("wine", "office cinema hotel kitchen", .06, .33, _m("wine_bottles_01", 1, only="_bordeaux")),
                           ("tin", "work store dock boiler", .1, .21, _m("oil_tin")), ("wrench", "work store dock boiler", .2, .06, lambda M, r: put("pipe_wrench", M @ RZ(r.uniform(0, 360)) @ T((0, -.2, .02)) @ RX(90))), ("spray", "work store shop dock", .08, .23, _m("spray_paint_bottles")), ("bleach", "wc kitchen store clinic", .06, .29, _m("bleach_bottle")),
                           ("mag", "shop cinema office hall hotel clinic", .16, .02, lambda M, r: mag(M, r)), ("mag2", "shop cinema office hall hotel", .16, .02, lambda M, r: [mag(M @ T((0, 0, k * .008)), r) for k in range(3)]), ("lampd", "office police shop lab", .3, .9, _m("desk_lamp_arm_01", .6)), ("box", "any", .22, .2, _m("cardboard_box_01", .5)),
                           ("teacup", "office hotel shop hall", .08, .08, _m("tea_set_01", 1, only=("_cup_small_01", "_saucer_circular_03"))), ("camera", "photo", .08, .14, _m("vintage_video_camera", 1)), ("cassette", "shop office photo cinema", .07, .24, None), ("bandage", "clinic", .08, .06, None)):
    if _a:
        small(_n, _t, _r, _h, _a)


def _phone(M, r):
    G = M @ RZ(r.uniform(-25, 25))
    B(G, (-.10, -.10, 0), (.10, .10, .05), "bakelite", .02), box(G @ T((0, .02, .05)) @ RX(-18), (-.08, -.07, 0), (.08, .07, .03), MATS["bakelite"], .012), cylinder(G @ T((0, -.02, .078)) @ RX(18), .045, .01, MATS["dialwhite"], n=20)
    TU(G, [(-.10, .05, .115), (-.05, .05, .13), (.05, .05, .13), (.10, .05, .115)], .016, "bakelite"), [C(G, x, .05, .07, .026, .045, "bakelite") for x in (-.1, .1)], TU(G, [(-.1, .08, .03), (-.16, .02, .01), (-.13, -.05, .01), (-.18, -.08, .01)], .004, "black")


def _cup(M, r):
    m = r.choice(("porcelain", "enamel", "mcB", "enamelred"))
    L(M, 0, 0, 0, [(0, 0), (.032, 0), (.040, .02), (.040, .085), (.036, .085), (.034, .02), (0, .012)], m, 20), C(M, 0, 0, .06, .034, .001, "black"), TU(M @ RZ(r.uniform(0, 360)), [(.038, 0, .07), (.066, 0, .062), (.064, 0, .035), (.038, 0, .025)], .005, m)


def _tubes(M, r):
    G = M @ RZ(r.uniform(-30, 30))
    B(G, (-.11, -.04, .0), (.11, .04, .012), "white", 0), B(G, (-.11, -.04, .055), (.11, .04, .062), "white", 0), [B(G, (x - .003, -.04, 0), (x + .003, .04, .06), "white", 0) for x in (-.108, .108)]
    [(C(G, -.09 + k * .026, y, .012, .007, .08, r.choice(("blooddrip", "blooddrip", "glassm")) if "blooddrip" in MATS else "blood", n=8), C(G, -.09 + k * .026, y, .092, .008, .014, r.choice(("enamelred", "wbB", "wbY")), n=8)) for k in range(8) for y in (-.018, .018) if r.random() < .75]


small("phone", "office shop clinic police cinema hall", .16, .15, _phone), small("cup", "any", .05, .1, _cup), small("tubes", "clinic lab", .12, .13, _tubes)
small("papercups", "clinic office cinema shop hall", .07, .15, lambda M, r: [C(M @ T((0, 0, k * .012)), 0, 0, 0, .028, .085, "paper", .037, 14) for k in range(6)])
small("bottleset", "clinic lab wc kitchen", .11, .22, lambda M, r: [bottle(M, x, y, 0, r) for x, y in ((-.05, 0), (.04, .04), (.05, -.05))])
small("dish", "clinic lab", .13, .05, lambda M, r: (L(M @ RZ(r.uniform(0, 180)) @ Matrix.Diagonal((1.2, .7, 1, 1)), 0, 0, 0, [(0, 0), (.09, .003), (.115, .035), (.11, .035), (.085, .008), (0, .006)], "stainless", 24), [TU(M, [(-.06, y, .02), (.07, y + .01, .03)], .003, "chrome") for y in (-.02, .01)], cloth(M @ T((.02, .02, .01)), .07, .06, "blood" if r.random() < .5 else "dlinen", r, .02)))
small("gloves", "clinic lab", .14, .1, lambda M, r: (B(M, (-.12, -.06, 0), (.12, .06, .08), r.choice(("wbB", "white")), .004), cloth(M @ T((0, 0, .08)), .10, .08, "dgown", r, .05)))
small("swabs", "clinic lab", .06, .15, lambda M, r: (L(M, 0, 0, 0, [(0, 0), (.045, 0), (.045, .11), (.04, .11)], "glassm", 18), L(M, 0, 0, .002, [(0, 0), (.038, .01), (.036, .07), (0, .08)], "dlinen", 12), L(M, 0, 0, .11, [(.048, 0), (.046, .012), (.01, .02), (.012, .035), (0, .036)], "chrome", 18)))
small("candle", "shop hall cinema office hotel", .05, .1, lambda M, r: (L(M, 0, 0, 0, [(0, 0), (.045, 0), (.05, .012), (.025, .012), (.022, .06 + .03 * r.random()), (0, .06)], "dlinen", 16),))
small("cassette", "shop office photo cinema", .12, .06, lambda M, r: [B(M @ T((0, 0, k * .018)) @ RZ(r.uniform(-20, 20)), (-.055, -.035, 0), (.055, .035, .016), r.choice(("bakelite", "white", "mcB")), .002) for k in range(3)])
small("bandage", "clinic", .09, .06, lambda M, r: [cylinder(M @ T((x, y, 0)), .025, .05, MATS["dlinen"], n=16) for x, y in ((0, 0), (.055, .01), (.02, .05))])
small("bell", "shop hotel cinema", .05, .06, lambda M, r: L(M, 0, 0, 0, [(0, 0), (.042, 0), (.042, .01), (.036, .012), (.025, .035), (.005, .042), (.005, .05), (0, .052)], "mgold", 20))
small("receipts", "shop cinema office", .08, .1, lambda M, r: (cylinder(M, .032, .055, MATS["paper"], n=16), B(M @ RZ(30), (.0, -.03, 0), (.12, .03, .002), "paper", 0), C(M, -.05, .05, 0, .003, .11, "steel", n=6), B(M @ T((-.05, .05, .02)) @ RZ(20), (-.03, -.02, 0), (.03, .02, .03), "paper", 0)))


# ---------------------------------------------------------------- floor marks and mats
def mark_floor(name, M, w, d, r):
    from kit import T as _T
    quad(M @ _T((0, 0, .004)) @ RX(-90), w, d, name)


_f = Path(__file__).with_name("rooms_dress.json")


def plan():
    return json.loads(_f.read_text()) if _f.exists() else {}


def one(p):
    kind, name, x, z, y, rot, seed, *more = p
    M = at(x, z, y, rot)
    r = random.Random(seed)
    if kind == "floor":
        return mark_floor(name, M, more[0], more[1], r)
    (V | ISL | UP | CEIL | SM | SC)[name][0](M, r)


def mats():
    from kit import plain
    plain("dlinen", (.56, .53, .45), .9), plain("dgown", (.30, .44, .42), .9), plain("dgreen", (.03, .10, .05), .12, coat=1.0), plain("mud2", (.035, .022, .014), .75), plain("dwater", (.16, .25, .30), .08, coat=1.0)


def dress(rid, only=None):
    mats()
    for p in plan().get(rid, ()):
        one(p)
