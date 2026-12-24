"""The aquarium, part two: touch pools, the vet's room, the two old cisterns below, the main tank with its walkway, the glass bridge to the hospital."""
import math
import random

import bpy

import aftermath as A
import interiors as I
import kit
import rooms_deep
import rooms_mall as R1
import rooms_under
import sets as K
from interiors import RX, RY, at, flat, lathe, papers, pipe_run, put, quad, tube, wire
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd
from mathutils import Matrix, Vector
from rooms_aqua import TEAL, amats, fishbody, footprints, kelp, ring_buoy, rock, staff_gauge, wall_tank, water_body
from rooms_mall import V3, counter, d_glass, d_steel, fill, hole, letters, reg, rope, sheet, shelf, shell
from rooms_mall2 import MOON, WARM, desk_lamp, dial, glow, lockers, spot, tubes
from rooms_mall3 import city, drag

PY = "rooms_aqua2.py"
R1.PRINTS.update({
    "qb_xray": (900, 520, "#0a1a22", [("古斯塔夫 9/28", "mono", 28, "#9fc4cc", .80, .92)], [("fish", .5, .48, .4)]),
    "qb_volt": (420, 420, "#caa21c", [("电网", "black", 110, "#141210", .5, .32), ("先站到走道上", "bold", 40, "#141210", .5, .68)], [("frame", .04, "#141210")]),
    "qb_feed": (520, 300, "#efe9d6", [("投喂", "black", 110, "#1b5a63", .5, .34), ("鲱鱼  06:00  18:00", "bold", 36, "#222", .5, .74)], []),
    "qb_spear": (520, 220, "#efe9d6", [("仅限急用", "black", 52, "#7a1d14", .5, .35), ("取用请登记 —— 萨拉斯", "ital", 40, "#222", .5, .70)], []),
    "qb_hosp": (900, 260, "#e8ece8", [("市立医院", "black", 88, "#a02018", .5, .38), ("西门", "bold", 46, "#223", .5, .76)], []),
    "qb_pump": (700, 240, "#e2dcc8", [("净水池", "black", 62, "#1b3f63", .5, .36), ("市自来水厂  第三取水口", "bold", 34, "#222", .5, .72)], [("frame", .04, "#1b3f63")]),
    "qb_filter": (700, 240, "#e2dcc8", [("过滤池", "black", 80, "#1b3f63", .5, .38), ("九月二十七日起不要饮用", "bold", 38, "#a02018", .5, .74)], [("frame", .04, "#1b3f63")]),
    "qb_aqua": (420, 160, "#0f3a44", [("水族馆", "black", 66, "#ffd75a", .5, .5)], []), "qb_pool": (420, 160, "#0f3a44", [("BASIN", "black", 80, "#ffd75a", .5, .5)], []),
})


def oval(x, z, a, b, prof, mat, n=44):
    """Lathe squashed to an oval: prof = [(outset from the rim, height)]."""
    v, f, m = [], [], len(prof)
    for i in range(n):
        t = 2 * math.pi * i / n
        v += [((a + o) * math.cos(t), (b + o) * math.sin(t), h) for o, h in prof]
    f = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + j + 1, i * m + j + 1) for i in range(n) for j in range(m - 1)]
    return mesh("oval", v, f, at(x, z), MATS[mat], True)


def disc(x, z, a, b, y, mat, n=44):
    mesh("disc", [(a * math.cos(2 * math.pi * i / n), b * math.sin(2 * math.pi * i / n), y) for i in range(n)], [tuple(range(n))], at(x, z), MATS[mat])


def ringpath(a, b, r=.45, n=96):
    """Points round a rectangle 2a x 2b with rounded corners: the pool of the drawing, not an oval."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s_ = math.cos(t), math.sin(t)
        k = min((a - r) / abs(c) if abs(c) > 1e-9 else 1e9, (b - r) / abs(s_) if abs(s_) > 1e-9 else 1e9)
        x, z = (a - r) * (1 if c > 0 else -1) if abs(c) * k >= a - r - 1e-6 else k * c, (b - r) * (1 if s_ > 0 else -1) if abs(s_) * k >= b - r - 1e-6 else k * s_
        x, z = max(-(a - r), min(a - r, k * c)), max(-(b - r), min(b - r, k * s_))
        d = math.hypot(k * c - x, k * s_ - z)
        pts.append((x + (r * (k * c - x) / d if d > 1e-9 else 0), z + (r * (k * s_ - z) / d if d > 1e-9 else 0)))
    return pts


def ring(x, z, a, b, prof, mat, n=96):
    """oval() for a rounded rectangle: prof = [(outset from the rim, height)]."""
    pts = ringpath(a, b, .45, n)
    m = len(prof)
    v = []
    for px, pz in pts:
        q = math.hypot(px, pz) or 1
        nx, nz = px / max(abs(px), 1e-9) if abs(px) > abs(pz) else 0, pz / max(abs(pz), 1e-9) if abs(pz) >= abs(px) else 0
        v += [(px + o * nx, pz + o * nz, h) for o, h in prof]
    f = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + j + 1, i * m + j + 1) for i in range(n) for j in range(m - 1)]
    return mesh("ring", v, f, at(x, z), MATS[mat], True)


def pan(x, z, a, b, y, mat):
    mesh("pan", [(a, b, y), (-a, b, y), (-a, -b, y), (a, -b, y)], [(0, 1, 2, 3)], at(x, z), MATS[mat])


def star(x, z, y, r=.07, mat="mcE"):
    v = [(0, 0, .02)] + [((r if i % 2 == 0 else r * .4) * math.cos(i * math.pi / 5), (r if i % 2 == 0 else r * .4) * math.sin(i * math.pi / 5), 0) for i in range(10)]
    mesh("star", v, [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)], at(x, z, y, rnd.uniform(0, 72)), MATS[mat])


# ================================================================= touch pools
def room_touch():
    amats()
    H = 3.9
    W = shell(-6, -4, 6, 4, H, "mteal", "mcream", 1.0, "qtile", {"W": [(1, 1.7, 2.4, hole)], "S": [(-2, 1.2, 2.15, d_steel, "ml_staff", "rustgreen")]}, band="mgold", ceil="mcreamst")
    quad(W("N", -.4, 2.15) @ T((0, -.03, 0)), 7.2, 2.2, "qa_mural"), box(W("N", -.4, 1.0), (-3.7, -.06, 0), (3.7, 0, .05), MATS["mgold"], .01), box(W("N", -.4, 3.25), (-3.7, -.06, 0), (3.7, 0, .05), MATS["mgold"], .01)
    for z in (-2.0, 1.4):
        R1._arch(W("E", z, 1.1), 1.7, 1.3, "mdusk", 3)
        lamp("AREA", V3(5.7, 2.2, z), 46, MOON, 1.4, aim=V3(1.5, 0, z + .4))
    # two pools at child height with a tiled rim and a step to stand on; the gauge stands in the round one
    for x, z, a, b in ((-.6, -1.3, 2.3, 1.05), (3.2, 1.3, 1.35, 1.2)):
        oval(x, z, a, b, [(.42, 0), (.42, .22), (.14, .22), (.14, .84), (.20, .86), (.20, .95), (0, .95), (-.02, .20)], "mdark"), oval(x, z, a, b, [(.21, .945), (.20, .965), (.0, .965), (-.01, .945)], "mgold"), disc(x, z, a, b, .30, "qsand"), oval(x, z, a, b, [(-.012, .22), (-.012, .94)], "mteal")
        for k in range(18):
            t, q = rnd.uniform(0, 6.28), rnd.uniform(0, .85)
            rock(x + a * q * math.cos(t), z + b * q * math.sin(t), .32, rnd.uniform(.07, .24))
        for k in range(9):
            t, q = rnd.uniform(0, 6.28), rnd.uniform(.2, .8)
            star(x + a * q * math.cos(t), z + b * q * math.sin(t), .50, rnd.uniform(.06, .1), rnd.choice(("mcE", "mpink", "mcA"))), kelp(x + a * q * math.sin(t), z + b * q * math.cos(t), .3, .5, 3)
        disc(x, z, a - .01, b - .01, .80, "lfluid"), lamp("AREA", V3(x, 3.0, z), 95, (.55, 1, .95), 1.0, aim=V3(x, .3, z)), lamp("POINT", V3(x, .62, z), 34, TEAL, .3)
        lathe(at(x, z, 2.95), [(0, .5), (.05, .48), (.10, .32), (.42, .05), (.44, 0), (.40, .02), (.0, .26)], MATS["mteal"], 28), tube([V3(x, 3.4, z), V3(x, H, z)], .012, MATS["miron"])
    staff_gauge(at(3.2, .22, 0, 0) @ T((0, -.06, 0)), .8, 2.0, .20), box(at(3.2, .10), (-.12, -.05, 0), (.12, .03, 2.1), MATS["miron"], .01), sheet(at(3.2, .15, 2.28), "qa_sluice1", .55), spot((3.2, 3.5, 2.4), (3.2, 1.3, .2), 60, WARM, .05, 60)
    # hands to wash, stools, coats; paper fish the school classes made
    G = W("S", 1.4)
    box(G, (-1.5, -.5, 0), (1.5, 0, .58), MATS["mwhite"], .02)
    for x in (-1.0, 0, 1.0):
        lathe(G @ T((x, -.26, .582)), [(0, -.0), (.10, .0), (.19, .03), (.21, .035), (.21, .0)], MATS["porcelain"], 24), tube([G @ Vector((x, -.03, .72)), G @ Vector((x, -.16, .76)), G @ Vector((x, -.18, .68))], .014, MATS["chrome"])
    sheet(W("S", 1.4, 1.35), "qa_touch", 1.5), sheet(W("S", 4.4, 1.7), "qa_gustav", .85, -2), sheet(W("W", -1.6, 1.8), "qa_gustav", .9, 1)
    F = W("W", 3.0)
    box(F, (-.8, -.03, 1.0), (.8, 0, 1.1), MATS["mahogany"], .01)
    for k, m in enumerate(("mcE", "mcB", "mcA")):
        A.garment(-5.6, 3.5 - .45 * k, m, y=.03, s=.75) if k == 2 else I.curtain(F @ T((-.5 + k * .45, -.09, .42)), .28, .34, .62, "yellowline" if k else "mcA", 5, .04)
    for k in range(26):
        x, z, h, a = rnd.uniform(-5, 5), rnd.uniform(-3, 3), rnd.uniform(2.5, 3.3), rnd.uniform(0, 360)
        c, s = MATS[rnd.choice(("g0", "g1", "g2", "g3", "g4", "g5", "mwhite"))], rnd.uniform(.10, .19)
        mesh("fish", [(-s, 0, 0), (0, .01, s * .55), (s * .7, 0, .02), (s * 1.3, 0, s * .5), (s * 1.3, 0, -s * .45), (0, -.01, -s * .5)], [(0, 1, 2, 5), (2, 3, 4)], at(x, z, h, a), c), wire([(x, h, z), (x, H, z)], .002, "white")
    C = at(1.6, 2.4 - .1, 0, 15)                                                 # keeper's stand with the feeding card
    tube([C @ Vector((0, 0, 0)), C @ Vector((0, 0, 1.0))], .025, MATS["mgold"]), cylinder(C, .2, .03, MATS["miron"], n=24), box(C @ T((0, 0, 1.0)) @ RX(35), (-.24, -.17, 0), (.24, .17, .02), MATS["mahogany"], .005), put("clipboard", C @ T((0, 0, 1.03)) @ RX(35))
    for x, z in ((-3.8, .2), (.2, .6), (5.3, 2.9)):
        cylinder(at(x, z), .17, .32, MATS[rnd.choice(("g0", "g2", "mteal"))], n=24)
    put("wooden_bucket_02", (-3.2, -2.9)), put("medical_box", (4.9, -1.3, 0, 40)), put("WetFloorSign_01", (-4.2, 2.9, 0, 30)), put("fern_02", (5.4, -3.4), s=1.1), put("painted_wooden_bench", (-4.6, -3.5, 0, 0)), A.garment(-4.3, -3.5, "clothB", y=.46), put("trashbag", (5.5, 3.6))
    # what came over the rim
    drag(-.3, .8, "drag0", .8, 25), flat(1.8, -.2, .004, 2.4, 2.0, "puddle"), flat(-2.6, .6, .004, 2.8, 1.5, "puddle"), flat(-1.6, .2, .005, 1.8, 1.0, "slimestain"), flat(4.6, 2.9, .005, 1.2, .9, "slimestain"), flat(-1.0, 3.0, .004, 2.2, 1.2, "puddle"), A.glass_bits(5.3, -1.8, 40, .4)
    A.corpse("slump_man", 5.0, .2, -90, pool=.7), A.shoe(.6, 1.6), A.shoe(-1.8, 2.7), footprints([(-5.8, 1.2), (-4.2, .8), (-3.4, 1.6), (-5.6, .8)])
    fill(-5.6, -3.6, 5.6, 3.6, H - .5, .8), tubes([(-3.6, 1.8, H, .9), (0, 3.0, H, .1, 0, 22)]), spot((-.4, 3.7, 1.0), (-.4, 2.0, -4), 90, WARM, .1, 110)


reg("q_touch", "触摸池展区", room_touch,
    [((5.6, 3.2, 3.6), (-1.0, .6, -.8), 21), ((-5.6, 3.2, -3.6), (1.0, .6, .6), 21), ((-5.5, 3.0, 3.6), (1.2, .7, -.8), 21)],
    [[-5.85, -3.85, 5.85, 3.85]], [("q_hall", -6, 1, 90, 1.7), ("q_lab", -2, 4, 180, 1.2)],
    [(-4.6, -3.5, .5, "长椅的大衣边"), (4.9, -1.3, .3, "地上的药箱"), (2.4, 3.7, .65, "矮洗手台上")],
    [(3.2, .2, "水位尺：触摸池，0.8 米"), (1.6, 2.3, "《古斯塔夫的饲养卡》"), (-.6, -1.3, "池里只剩海星，一动不动"), (-.4, -4, "壁画：江底的章鱼在挥手"), (0, 0, "学校孩子做的纸鱼，每条背面写着名字")],
    [(.8, .8), (4.6, 2.9)], ["爬行者从 (-.6,-1.3) 和 (3.2,1.3) 两个池里翻出来", "兽医室门的锁灯 (-2,4)"], level=1, weather=dict(dust=.3, grime=.55, fade=.1), look=dict(target=.19, sat=1.08, fog=.008), off=(22, 4), py=PY)


# ================================================================= the vet
def room_lab():
    amats()
    rooms_deep.ward_extras()
    H = 3.1
    W = shell(-4, -3.5, 4, 3.5, H, "tilesq", "mcream", 1.5, "lino", {"N": [(0, 1.2, 2.15, d_steel, "ml_staff", "rustgreen")], "S": [(0, 1.2, 2.15, d_steel, "qb_pump", "rustpaint")]}, band="mteal", ceil="concbase")
    # holding pen where the floor trench ends: curb, murky water, the staff on the wall
    for a, b in (((-4, -.7), (-2.0, -.55)), ((-4, 1.35), (-2.0, 1.5)), ((-2.15, -.7), (-2.0, 1.5))):
        box(Matrix(), (a[0], -b[1], 0), (b[0], -a[1], .60), MATS["tilewhite"], .02), box(Matrix(), (a[0] - .02, -b[1] - .02, .60), (b[0] + .02, -a[1] + .02, .65), MATS["concgrey"], .015)
    box(Matrix(), (-4, -1.4, 0), (-2.1, .6, .20), MATS["qmurk"]), staff_gauge(at(-3.98, .4, -1.2, 90), 1.4, 3.0, .2), sheet(W("W", 1.05, 1.45), "qa_sluice2", .5), spot((-2.2, 2.9, .4), (-4, .8, .4), 60, WARM, .05, 75)
    for k in range(13):                                                          # grating over the trench
        box(at(-1.9 + k * .45, .4), (-.20, -.36, .0), (.20, .36, .012), MATS["gridrust"])
    for s in (-.38, .38):
        box(at(1.0, .4 + s), (-3.0, -.02, 0), (3.0, .02, .016), MATS["rust"])
    pipe_run([(-3.9, .1, 1.7), (-3.9, 2.6, 1.7), (-3.9, 2.6, 3.3)], .07, "rustpaint"), K.valve(at(-3.78, 1.7, 1.2, 90))
    # operating table for something long, its lamp, instruments
    D = at(1.3, -1.3, 0, 8)
    box(D, (-1.25, -.42, .80), (1.25, .42, .88), MATS["stainless"], .02), box(D, (-.5, -.22, 0), (.5, .22, .80), MATS["lgrey"], .03), box(D, (-1.25, -.42, .88), (-1.2, .42, .93), MATS["stainless"]), box(D, (1.2, -.42, .88), (1.25, .42, .93), MATS["stainless"])
    prof = lambda w, h: [(0, 0), (w, 0), (w * 1.02, h * .35), (w * .7, h * .85), (0, h)]
    kit.loft(D @ T((0, 0, .885)) @ RZ(90), [(y, prof(w, h)) for y, w, h in ((-1.05, .05, .04), (-.8, .16, .13), (-.3, .26, .26), (.3, .27, .28), (.75, .17, .19), (1.0, .10, .13), (1.12, .04, .05))], MATS["linen"])
    lathe(at(1.3, -1.3, 2.05), [(0, .26), (.10, .25), (.40, .08), (.42, 0), (.38, .02), (0, .10)], MATS["lwhite"], 32), tube([V3(1.3, 2.3, -1.3), V3(1.3, 2.75, -1.3), V3(1.6, H, -1.6)], .03, MATS["lwhite"]), lamp("SPOT", V3(1.3, 2.05, -1.3), 260, (.95, 1, .95), .15, aim=V3(1.3, .8, -1.3), angle=95, blend=.6)
    for k in range(6):
        cylinder(at(1.3 + .22 * math.cos(k * 1.047), -1.3 + .22 * math.sin(k * 1.047), 2.06), .055, .015, MATS["lcove"], n=16)
    A.iv_stand(-.25, -1.9), counter(W("N", 2.6) @ T((0, -.05, 0)), 2.4, .55, .9, "mwhite", "stainless"), rooms_deep.bottles(W("N", 2.9, .9) @ T((0, -.28, 0)), 1.4, 16), put("vintage_microscope", W("N", 1.75, .9) @ T((0, -.28, 0)))
    # light box with the last picture of Gustav; harpoon pegs; the letters
    B = W("N", 2.5, 1.75)
    box(B, (-.72, -.08, -.42), (.72, 0, .42), MATS["lgrey"], .01), sheet(B @ T((0, -.085, 0)), "qb_xray", 1.32, emit=1.6), lamp("AREA", B @ Vector((0, -.4, 0)), 9, (.6, .85, 1), .8, aim=B @ Vector((0, -2, -.6)))
    Q = W("E", 1.0, 1.55)
    box(Q, (-.95, -.04, -.55), (.95, 0, .45), MATS["mahogany"], .015), sheet(Q @ T((0, -.05, .60)), "qb_spear", .62)
    for x in (-.45, .45):                                                        # empty brackets: the gun is a live prop
        box(Q, (x - .03, -.16, .08), (x + .03, -.04, .12), MATS["mgold"], .006), box(Q, (x - .03, -.18, .08), (x + .03, -.15, .20), MATS["mgold"], .006)
    for k in range(5):
        tube([Q @ Vector((-.75 + k * .10, -.08, -.50)), Q @ Vector((-.75 + k * .10, -.08, .36))], .009, MATS["steel"]) if k in (0, 3) else None
        box(Q, (-.78 + k * .10, -.11, -.12), (-.72 + k * .10, -.04, -.09), MATS["mgold"], .003)
    spot((2.3, 2.9, 1.0), (4, 1.6, 1.0), 80, WARM, .06, 80)
    G = W("S", 2.5)
    counter(G @ T((0, -.10, 0)), 2.4, .65, .78, "panelwood", "mahogany"), papers(2.4, 3.1, .785, 12, .5), desk_lamp(3.2, 3.15, .78, 160, 34), put("clipboard", at(1.9, 3.0, .79, 190)), put("metal_stool_01", (2.2, 2.3))
    for k in range(7):
        sheet(G @ T((-.95 + k * .315, 0, 1.55 + .03 * (k % 3))), "qa_reply", .27, (k % 3 - 1) * 3)
    # quarantine tanks along the west, the serum fridge, lockers
    for z, l in ((-2.35, .12),):
        wall_tank(W("W", z), 1.9, .9, .85, .6, l, 2)
    box(at(-2.2, 3.15), (-.42, -.33, 0), (.42, .33, 1.75), MATS["lwhite"], .03), box(at(-2.2, 3.15), (-.40, -.36, .62), (.40, -.33, 1.72), MATS["lwhite"], .015), sheet(at(-2.2, 2.78, 1.25), "ml_bio", .3), tube([at(-2.2, 3.15) @ Vector((.33, -.40, .8)), at(-2.2, 3.15) @ Vector((.33, -.40, 1.3))], .012, MATS["chrome"]), put("medical_box", (3.5, -.4, 0, 60))
    ring_buoy(W("S", -3.2, 1.9)), sheet(W("W", 2.6, 1.7), "qa_gustav", .8, 1)
    A.corpse("prone_worker", -.9, 2.1, 130, pool=.9), drag(.2, -2.3, "drag1", .6, 10), papers(1.2, 2.0, .004, 7, .7), A.trace(1.0, .4, "steps", .6, 100), flat(-1.1, .4, .02, 1.6, 1.6, "puddle"), flat(1.6, -.3, .004, 1.8, .9, "puddle"), A.glass_bits(2.9, -1.8, 60, .4), put("wooden_bucket_02", (-1.5, -1.6))
    tubes([(-1.6, -1.2, H, .8), (.4, 2.0, H, .6)]), fill(-3.6, -3.1, 3.6, 3.1, H - .4, .7)


reg("q_lab", "兽医室", room_lab,
    [((3.6, 2.7, 3.1), (-1.2, .7, -.8), 21), ((-3.6, 2.7, -3.1), (1.2, .8, .8), 21), ((-3.5, 2.6, 3.1), (1.6, .8, -.9), 21)],
    [[-3.85, -3.35, 3.85, 3.35]], [("q_touch", 0, -3.5, 0, 1.2), ("sewer", 0, 3.5, 180, 1.2)],
    [(4, 1.0, 1.65, "墙上木板的两个铜托（鱼叉枪，横放）"), (4, .35, 1.4, "枪托下的鱼叉架（鱼叉）"), (1.9, 3.0, .82, "写字台（《给下一个兽医》）"), (3.0, -3.2, .95, "药瓶台面")],
    [(-3.95, .4, "水位尺：兽医室地沟，1.4 米"), (2.5, 3.5, "七封回信，每封都盖了“已回复”"), (2.5, -3.5, "古斯塔夫的最后一张 X 光"), (1.3, -1.3, "手术台，布下面是只海豹"), (-2.2, 2.9, "血清冰箱，空的")],
    [(1.6, .6)], ["鱼叉枪和鱼叉（拿走后托架空着）"], level=1, weather=dict(dust=.3, grime=.6, fade=.12), look=dict(target=.2, sat=1.0, warm=.98), off=(20, 11.5), py=PY)


# ================================================================= the two cisterns below: the old sets, dressed for this town
def sweep(x0, z0, x1, z1, y0=.002, y1=3.0):
    """Remove small loose things that stand wholly inside the rectangle (to free a doorway)."""
    bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o.type == "MESH"]:
        p = [o.matrix_world @ Vector(c) for c in o.bound_box]
        if all(x0 < q.x < x1 and z0 < -q.y < z1 and y0 < q.z < y1 for q in p):
            bpy.data.objects.remove(o)


def room_cistern():
    rooms_under.room_sewer()
    amats()
    sweep(-8.6, 2.7, -7.0, 5.35)
    F = at(-8.5, 3.5, 0, 90) @ T((0, -.10, 0))
    d_steel(F, 1.2, 2.15, "qb_pool", "rustgreen"), K.caged_bulb(at(-8.42, 3.5, 2.55, 90) @ RX(90), 60, True), sheet(at(-4.9, -5.28, 1.62), "qb_aqua", .55), sheet(at(5.55, -5.28, 1.95), "qb_pump", 1.45), sheet(at(-5.4, 5.24, 2.05, 180), "qb_filter", 2.05)
    # one pipe worn bright by knocking, a wrench on its string; the tools of the one across the water
    pipe_run([(-1.6, .05, -4.7), (-1.6, 1.5, -4.7), (-1.6, 1.5, -5.3)], .13, "qcopper"), wire([(-1.45, 1.35, -4.62), (-1.42, 1.0, -4.55), (-1.44, .62, -4.55)], .006, "rubber"), box(at(-1.44, -4.55, .40), (-.03, -.012, 0), (.03, .012, .26), MATS["chrome"], .008), spot((-1.0, 3.2, -3.2), (-1.6, 1.0, -4.8), 60, WARM, .06, 60)
    A.garment(4.3, 4.5, "mcE", y=.01), ring_buoy(at(1.1, -5.32, 1.7)), staff_gauge(at(.9, -2.12, -1.4), 1.6 - .8, 2.4), rope([(-7.4, -2.6), (-6.2, -2.6)]), papers(3.2, 4.3, .004, 6, .4)
    glow((-6.6, 1.8, 3.4), 40, WARM, .2), glow((3.2, 1.8, 3.8), 36, WARM, .2), glow((-5.2, 2.2, -3.6), 26, (.6, .85, .8), .3)


reg("sewer", "净水蓄水池", room_cistern,
    [((7.5, 3.4, 4.7), (-1.6, -.35, -1.3), 23), ((-7.5, 3.3, 4.7), (1.6, -.3, -1.5), 23), ((-7.9, 3.1, -3.9), (1.6, -.2, 1.0), 22), ((-1.2, 2.3, 4.9), (4.4, .3, 2.6), 22)],
    [[-8.3, -5.2, 8.3, -2.2], [1.5, -2.2, 2.7, 1.6], [-8.3, 1.6, 8.3, 5.2]], [("q_lab", -4.9, -5.4, 0, 1.3), ("basin", -8.5, 3.5, 90, 1.2)],
    [(3.6, 4.6, .3, "对岸靠墙的维修工身上（阀门手轮）"), (2.7, 4.6, .4, "工具箱旁"), (7.4, -4.5, .9, "工具车上"), (-7.4, -4.8, .6, "西北角木箱上")],
    [(-1.6, -4.7, "被敲亮的水管：敲它，水里的东西就朝那边去"), (3.7, 4.9, "维修工，手里还攥着手轮"), (-3.5, 3.6, "漏了的桶，绿色的东西流进蓄水池"), (.9, -2.1, "水位尺"), (5.5, -5.4, "牌子：净水池，第三取水口")],
    [(-3.5, -.3), (4.6, -.3), (-5.6, 3.0)], ["阀门手轮（在维修工 (3.7,4.98) 膝上，拿走后没有）", "水里的爬行者：沟渠 z -2.1..1.5，水面高 -.62", "敲管子时管身 (-1.6,1.0,-4.7) 震动"], level=-1, weather=dict(dust=.1, grime=.9, fade=.2), look=dict(target=.18, fog=.012, sat=1.0), off=(24.9, 20.4), py=PY)


def room_filter():
    rooms_deep.room_basin()
    amats()
    sweep(2.0, 4.0, 5.9, 5.55)
    F = at(3.0, 5.6, 0, 180) @ T((0, -.10, 0))
    d_steel(F, 1.2, 2.15, "qb_aqua", "rustgreen"), K.caged_bulb(at(3.0, 5.5, 2.55, 180) @ RX(90), 70, True), sheet(at(-6.0, -5.50, 1.62), "qa_keep", .5), sheet(at(8.50, 2.0, 1.62, -90), "qb_pool", .5), sheet(at(4.0, -5.48, 2.3), "qb_filter", 2.0)
    box(at(-6.0, -5.40), (-.8, -.02, .9), (.8, .0, 1.0), MATS["rust"]), box(at(-6.0, -5.40), (-.8, -.02, 1.5), (.8, .0, 1.6), MATS["rust"])   # the former lift is barred
    for x in (-3.4, -1.2):                                                       # sand rakes and a skimmer net on the wall
        tube([at(x, 5.45).translation, at(x + .3, 5.52, 2.4).translation], .02, MATS["mply"])
    ring_buoy(at(-4.6, 5.52, 1.7, 180)), staff_gauge(at(-4.72, 0, -1.5, 90), 1.0, 2.6), kelp(-3.6, 1.2, -1.2, 1.2, 6), kelp(3.6, -1.4, -1.2, 1.1, 6)
    glow((3.0, 2.0, 4.4), 44, WARM, .2), glow((7.2, 2.0, 2.0), 40, WARM, .2), glow((-6.4, 2.2, 3.4), 30, (.6, .85, .8), .3)


reg("basin", "过滤池", room_filter,
    [((7.6, 4.3, 5.1), (-1.6, 0, -1.0), 22), ((-7.6, 4.3, 5.1), (1.6, 0, -1.0), 22), ((-7.9, 3.7, -2.0), (2.4, -.1, 1.7), 22)],
    [[-8.4, 2.1, 8.4, 5.4], [-8.4, -5.4, 8.4, -2.5], [-8.4, -5.4, -4.95, 5.4], [4.95, -5.4, 8.4, 5.4]], [("sewer", 8.6, 2.0, -90, 1.3), ("q_tunnel", 3.0, 5.6, 180, 1.2)],
    [(-2.95, 4.8, .4, "工具箱里"), (-7.9, -4.7, .6, "木箱上"), (7.6, 3.4, .1, "坐着的工人身旁")],
    [(0, -5.2, "配电柜，电缆一直拖进水里"), (0, 0, "漂着的人，水面上一层绿"), (4.0, -5.5, "牌子：九月二十七日起不要饮用"), (-4.7, 0, "水位尺")],
    [(-2.6, 3.6)], ["通隧道南端的单向门 (3.0,5.6)，从这边打开"], level=-1, weather=dict(dust=.2, grime=.9, fade=.2), look=dict(target=.18, fog=.012), off=(7.6, 21.9), py=PY)


# ================================================================= the main tank
PX, PZ, PD = 11.25, 5.6, 2.8                                                   # pool half sizes (22.5 x 12.5 m on the drawing) and depth                                                       # pool half axes and depth


def view_window(M, w, h, *_):
    """The public window into the next tank: a low kerb, one sheet of acrylic in a dark frame, a handrail in front of it."""
    box(M, (-w / 2 - .22, -.10, 0), (w / 2 + .22, .18, .46), MATS["mdark"], .02)                 # kerb
    box(M, (-w / 2 - .22, -.10, h - .30), (w / 2 + .22, .18, h), MATS["mdark"], .02)             # head
    for s in (-1, 1):
        a, b = sorted((s * w / 2, s * (w / 2 + .22)))
        box(M, (a, -.10, .46), (b, .18, h - .30), MATS["mdark"], .02)
    for k in range(1, 3):                                                                        # two slim mullions: the pane is in three sheets
        box(M, (-w / 2 + k * w / 3 - .05, -.08, .46), (-w / 2 + k * w / 3 + .05, .16, h - .30), MATS["steel"], .01)
    box(M, (-w / 2, .02, .46), (w / 2, .08, h - .30), MATS["qpaneT"])
    box(M, (-w / 2 - .22, -.12, .44), (w / 2 + .22, -.06, .50), MATS["qled"])                    # light strip along the kerb
    for k in range(int(w / 2.2) + 1):                                                            # handrail a step back, so the player cannot touch the glass
        tube([M @ Vector((-w / 2 + .6 + k * 2.2, -.75, 0)), M @ Vector((-w / 2 + .6 + k * 2.2, -.75, .98))], .022, MATS["chrome"])
    tube([M @ Vector((-w / 2 + .6, -.75, .98)), M @ Vector((w / 2 - .6, -.75, .98))], .026, MATS["chrome"])


def room_tank():
    amats()
    if "qvolT" not in MATS:
        m, nd = kit.new_mat("qvolT")
        sc = nd.new("ShaderNodeVolumeScatter", {"Color": (.10, .46, .50, 1), "Density": .14, "Anisotropy": .3})
        ab = nd.new("ShaderNodeVolumeAbsorption", {"Color": (.05, .22, .26, 1), "Density": .22})
        m.node_tree.links.new(nd.new("ShaderNodeAddShader", {0: sc.outputs[0], 1: ab.outputs[0]}).outputs[0], nd.out.inputs["Volume"])
    H, n = 6.4, 96
    X, Z = 14.3, 7.45                                                            # hall 28.6 x 14.9 m, as sheet 5 of HAER PA-51
    E_, RIM = ringpath(PX, PZ, .45, n), []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        k = min(X / abs(c) if abs(c) > 1e-6 else 1e9, Z / abs(s) if abs(s) > 1e-6 else 1e9)
        RIM.append((k * c, k * s))
    v = [(x, -z, 0) for x, z in E_] + [(x, -z, 0) for x, z in RIM]
    mesh("deck", v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], Matrix(), MATS["mdock"]), box(Matrix(), (-X, -Z, -.3), (-X + 1.6, -Z + 1.4, -.002), MATS["mdock"]), box(Matrix(), (X - 1.6, -Z, -.3), (X, -Z + 1.4, -.002), MATS["mdock"]), box(Matrix(), (-X, Z - 1.4, -.3), (-X + 1.6, Z, -.002), MATS["mdock"]), box(Matrix(), (X - 1.6, Z - 1.4, -.3), (X, Z, -.002), MATS["mdock"])
    F = {s: I.wall_frame(s, -X, -Z, X, Z) for s in "NSWE"}
    K.slab(F["N"], 2 * X, H, "tilesq", "mdusk", 2.2, [(1.45 + X, 1.2, 2.15, d_steel, "ml_staff", "rustgreen"), (8.0, 11.0, 4.60, view_window)], band="mteal")
    # behind that window: the next tank, still full. Everything in the hall is lit by it.
    wx0, wx1, wz0, wz1 = -X + 2.5 - .22, -X + 13.5 + .22, -Z - 8.0, -Z - .02
    o = box(Matrix(), (wx0, -wz1, .10), (wx1, -wz0, 5.40), MATS["qvolT"])
    o.visible_shadow = False
    box(Matrix(), (wx0, -wz1, 0), (wx1, -wz0, .12), MATS["qsand"])
    K.slab(I.wall_frame("N", wx0, wz0, wx1, wz1), wx1 - wx0, 5.6, "qrock", None, 2.2)
    for k in range(22):
        rock(rnd.uniform(wx0 + .6, wx1 - .6), rnd.uniform(wz0 + .8, wz1 - .6), .14, rnd.uniform(.25, 1.15))
    for k in range(26):
        kelp(rnd.uniform(wx0 + .5, wx1 - .5), rnd.uniform(wz0 + .6, wz1 - .35), .14, rnd.uniform(1.4, 4.4), 5, "qkelp" if k % 3 else "qkelp2")
    for k in range(11):
        fishbody(rnd.uniform(wx0 + 1.0, wx1 - 1.0), rnd.uniform(wz0 + 1.0, wz1 - 1.4), rnd.uniform(.9, 4.2), rnd.uniform(.28, .80), rnd.uniform(0, 360), rnd.uniform(-16, 16))
    for x, zz, sc in ((-X + 3.4, wz1 - .9, 1.5), (-X + 6.6, wz1 - 1.3, 1.1), (-X + 10.4, wz1 - .8, 1.7), (-X + 12.6, wz1 - 1.5, .9)):
        rock(x, zz, .12, sc, sq=.85)
        for k in range(4):
            kelp(x + rnd.uniform(-.7, .7), zz + rnd.uniform(-.4, .4), .12, rnd.uniform(2.0, 4.2), 5, "qkelp")
    fishbody(-X + 7.0, wz0 + 3.4, 3.1, 2.6, 24, -5)                          # the big one still swimming, far back
    box(Matrix(), (wx0, -wz1, 5.36), (wx1, -wz0, 5.42), MATS["qsurf"])           # the surface, lit from the plant room above
    for x in (-X + 4.2, -X + 8.0, -X + 11.8):
        lamp("AREA", V3(x, 5.1, wz0 + 3.2), 620, TEAL, 2.6, aim=V3(x, .3, wz0 + 3.6))
        A.shaft((x, 5.2, wz0 + 3.0), (x + .4, .3, wz0 + 3.8), .5, 1.5, TEAL, .05)
    K.slab(F["S"], 2 * X, H, "tilesq", "mcream", 2.2, band="mteal"), K.slab(F["W"], 2 * Z, H, "tilesq", "mcream", 2.2, [(Z - 0, 1.4, 2.3, d_steel, None, "rustpaint")], band="mteal"), K.slab(F["E"], 2 * Z, H, "tilesq", "mcream", 2.2, [(2.5 + Z, 1.3, 2.2, d_steel, "qa_keep", "rustgreen")], band="mteal")
    I.ceiling(-X, -Z, X, Z, H, "concbase")
    # the pool, dry: tiled wall with scum lines, silted floor, drains, copper grid, the plaque under everything
    ring(0, 0, PX, PZ, [(0, 0), (-.02, -PD)], "tilesq", 96), pan(0, 0, PX, PZ, -PD, "tiledirty"), ring(0, 0, PX, PZ, [(.34, .0), (.34, .16), (.30, .20), (.02, .20), (-.02, .16), (-.02, -.10)], "concgrey", 96), ring(0, 0, PX, PZ, [(.345, .03), (.345, .13)], "yellowline", 96)
    for y, w in ((-.35, .10), (-1.2, .07), (-2.05, .07)):                         # three marks where the water stands
        ring(0, 0, PX, PZ, [(-.012, y), (-.03, y - .02), (-.03, y - w), (-.012, y - w - .02)], "slime", 96)
    for x, z, a, b in ((-1.2, .5, 3.4, 2.0), (1.9, -.6, 3.0, 2.2), (.2, 1.4, 3.6, 1.6)):
        flat(x, z, -PD + .006, a, b, "puddle", 20 * x), flat(x * .9, z - .4, -PD + .008, a * .7, b * .6, "slimestain", 40 * z)
    for x in (-3.2, 0, 3.2):
        cylinder(at(x, 0 if x else -.9, -PD + .01), .30, .015, MATS["gridrust"], n=28)
    for k in range(-4, 5):                                                       # maintenance grid: copper bars on insulators
        x = k * .95
        x *= 2.3
        h = PZ - .5
        if abs(x) < PX - .5:
            tube([V3(x, -PD + .07, -h), V3(x, -PD + .07, h)], .016, MATS["qcopper"])
    for z in (-3.4, 0, 3.4):
        h = PX - .5
        tube([V3(-h, -PD + .09, z), V3(h, -PD + .09, z)], .016, MATS["qcopper"])
    P = at(.7, .55, -PD + .10, -8)
    box(P @ RX(-62), (-.85, -.04, -.27), (.85, 0, .27), MATS["mgold"], .01), sheet(P @ RX(-62) @ T((0, -.045, 0)), "qa_plaque", 1.6)
    for k in range(16):
        t, q = rnd.uniform(0, 6.28), rnd.uniform(.45, .9)
        rock(PX * q * math.cos(t), PZ * q * math.sin(t), -PD, rnd.uniform(.14, .44))
    for k in range(12):
        t = rnd.uniform(0, 6.28)
        flat(PX * .75 * math.cos(t), PZ * .75 * math.sin(t), -PD + .012, .9, .22, "slimestain", rnd.uniform(0, 180))
    for x, z, a in ((-2.4, .9, 40), (2.6, 1.2, 110)):                            # bones of what it ate instead of fish; nothing to recognise
        for k in range(6):
            tube([at(x + k * .07, z, -PD + .02, a) @ Vector((0, .13 * math.cos(q), .13 * math.sin(q))) for q in (0, .6, 1.2, 1.9, 2.5)], .009, MATS["qbone"])
    A.garment(-2.0, 1.3, "clothB", y=-PD + .02), A.shoe(2.2, .9), put("rubber_boots", (1.6, -1.2, -PD + .02, 40))
    # glass parapet on the four diagonals; N, S, E, W are open
    for m in range(4):
        a0 = math.radians(45 + 90 * m)
        pts = [(math.cos(a0 + d) * (PX + .16), math.sin(a0 + d) * (PZ + .16)) for d in (-.46, -.23, 0, .23, .46)]
        for a, b in zip(pts, pts[1:]):
            mesh("glass", [(a[0], -a[1], .2), (b[0], -b[1], .2), (b[0], -b[1], 1.05), (a[0], -a[1], 1.05)], [(0, 1, 2, 3)], Matrix(), MATS["qpaneT"])
        for x, z in pts:
            tube([V3(x, .15, z), V3(x, 1.08, z)], .024, MATS["chrome"])
        tube([V3(x, 1.08, z) for x, z in pts], .024, MATS["mgold"])
    # painted walking line, tread plate at the crossings
    ring(0, 0, PX + 1.75, PZ + 1.72, [(0, .004), (.07, .004)], "wbY", 96)
    # drain valves: stand, pipe down, dial, lamp box (the lamp's colour and the wheel are live)
    for (x, z, a), t in (((-2.6, -5.45, 0), "1"), ((6.5, -2.2, -90), "2"), ((-6.5, 3.2, 90), "3")):
        M = at(x, z, 0, a)
        box(M, (-.34, -.02, 0), (.34, .50, .10), MATS["concgrey"], .02), cylinder(M @ T((0, .20, 0)), .13, .95, MATS["mteal"], n=24), cylinder(M @ T((0, .20, .60)) @ RX(90), .11, .36, MATS["mteal"], n=24), cylinder(M @ T((0, -.16, .60)) @ RX(90), .028, .10, MATS["steel"], n=14), box(M, (-.22, .34, 1.1), (.22, .52, 1.85), MATS["ironplate"], .02), dial(M @ T((0, .33, 1.35)), .12, 7, 10, "chrome"), cylinder(M @ T((0, .32, 1.68)) @ RX(90), .06, .05, MATS["mgold"], n=20), cylinder(M @ T((0, .285, 1.68)) @ RX(90), .045, .03, MATS["lamber"], n=20)
        letters(M @ T((0, .33, 1.95)), f"DRAIN {t}", .13, "wbY", "black", .004)
        pipe_run([tuple((lambda p: (p.x, p.z, -p.y))(M @ Vector(c))) for c in ((0, .36, .6), (0, .36, H - .8))], .10, "mteal"), lamp("SPOT", M @ Vector((0, -.9, 3.2)), 120, (1, .72, .36), .06, aim=M @ Vector((0, .2, .8)), angle=62, blend=.6), lamp("POINT", M @ Vector((0, .12, 1.68)), 7, (1, .5, .1), .04)
    # south platform with the grid switch
    box(Matrix(), (-1.5, -Z, 0), (1.5, -4.75, .60), MATS["concgrey"], .015), box(Matrix(), (-1.52, -4.80, .56), (1.52, -4.72, .62), MATS["wbY"], .01)
    for s in (-1, 1):
        mesh("ramp", [(s * 1.5, 4.75 * -1, .60), (s * 1.5, -Z, .60), (s * 2.95, -Z, .0), (s * 2.95, -4.75, 0), (s * 1.5, -4.75, 0)], [(0, 1, 2, 3), (0, 3, 4)], Matrix(), MATS["gridrust"]), K.rail([(s * 1.5, .60, 4.80), (s * .65, .60, 4.80)], mat="wbY")
    S = F["S"] @ T((X, 0, .60))
    box(S, (-.62, -.30, .55), (.62, 0, 2.05), MATS["ironplate"], .02), box(S, (-.56, -.32, .60), (.56, -.29, 2.0), MATS["rustgreen"], .008), box(S, (-.10, -.36, .85), (.10, -.31, 1.45), MATS["mblack"], .01), sheet(S @ T((-.33, -.33, 1.35)), "qb_volt", .36), dial(S @ T((.33, -.33, 1.55)), .10, 1, 0, "chrome"), cylinder(S @ T((.33, -.33, 1.10)) @ RX(90), .04, .03, MATS["qredlamp"], n=16), lamp("SPOT", S @ Vector((0, -1.1, 2.9)), 130, WARM, .06, aim=S @ Vector((0, -.2, 1.2)), angle=70, blend=.6)
    for x in (-.45, -.30, .30, .45):
        wire([(x, .62 + .6, 5.8), (x * 1.3, .66, 5.4), (x * 1.4, .64, 4.8), (x * 1.5, .05, 4.6), (x * 1.6, .05, 3.5), (x * 1.6, .24, 3.15), (x * 1.6, -.6, 2.94), (x * 1.6, -PD + .1, 2.7)], .022, "rubber")
    # feeding crane: rail across the ceiling, trolley; chain and hook are live
    box(Matrix(), (-.10, -Z, H - .75), (.10, Z, H - .50), MATS["wbY"], .01), box(at(0, .0, H - 1.0), (-.28, -.22, 0), (.28, .22, .30), MATS["rustpaint"], .02), cylinder(at(0, 0, H - 1.05) @ RY(90) @ T((0, 0, -.12)), .13, .24, MATS["steel"], n=20)
    for z in (-4.0, 4.0):
        box(at(0, z, H - .5), (-.05, -.05, 0), (.05, .05, .5), MATS["rustpaint"])
    # feed locker, buckets, nets, hoses: a place of daily work; big windows, posters for the public gallery
    C = at(6.55, 5.0, 0, -90)
    box(C, (-.55, -.12, 0), (.55, .45, 1.9), MATS["stainless"], .02), sheet(C @ T((0, -.13, 1.35)), "qb_feed", .6), tube([C @ Vector((.42, -.17, .8)), C @ Vector((.42, -.17, 1.2))], .012, MATS["mblack"])
    for x, z in ((5.4, 5.4), (5.0, 5.6), (-5.6, -5.4)):
        put("wooden_bucket_02", (x, z, 0, 40 * x))
    ring_buoy(F["W"] @ T((3.2, 0, 1.6))), tube([at(-5.4, 5.8).translation, at(-5.1, 5.9, 2.9).translation], .022, MATS["chrome"])
    for k in range(5):
        tube([V3(-4.4 + (.30 + .012 * k) * math.cos(q * .4), .03 + .045 * k, 5.45 + (.30 + .012 * k) * math.sin(q * .4)) for q in range(17)], .022, MATS["mteal"])
    for sd, xs in (("N", (4.0, 9.6 + 2.2)), ("S", (3.2, 10.9))):
        for x in xs:
            R1._arch(F[sd] @ T((x, 0, 2.75)), 1.9, 1.35, "mdusk", 3)
            p, q = F[sd] @ Vector((x, -.4, 3.9)), F[sd] @ Vector((x, -4.5, -.5))
            lamp("AREA", p, 80, MOON, 1.6, aim=q)
    quad(F["E"] @ T((3.2, -.03, 3.7)), 4.4, 1.36, "qa_mural"), sheet(F["W"] @ T((6.0, 0, 3.6)), "qa_banner", 3.8), letters(F["W"] @ T((6.0, -.02, 2.52)), "SKY BRIDGE - CITY HOSPITAL", .19, "ntube_y", "black", .01), sheet(F["N"] @ T((X + 3.4, 0, 1.4)), "qa_gustav", .85)
    pipe_run([(-6.9, 5.1, -5.7), (6.9, 5.1, -5.7)], .15, "mteal"), pipe_run([(-6.8, 4.8, 5.7), (6.8, 4.8, 5.7)], .10, "rust")
    # what happened here
    A.corpse("sit_worker", 4.6, -5.6, 0, pool=.7), drag(-4.4, 4.0, "drag0", .9, 128), drag(3.9, 3.7, "drag1", .8, 240), A.shoe(-4.7, 4.2), put("life_jacket", at(5.6, .6, .08, 40) @ RX(84)), A.glass_bits(3.7, 3.4, 80, .5)
    for x, z, w, d in ((-5.4, -2.6, 2.2, 2.6), (5.6, 2.2, 1.6, 2.4), (.4, -4.2, 4.4, 1.4), (-3.2, 4.4, 2.6, 1.2), (5.0, -3.8, 2.0, 1.4)):
        flat(x, z, .004, w, d, "puddle")
    # light: work lamps over the pool, green bounce from the wet tiles
    for x, z, k in ((-3.0, -1.6, 1), (3.0, -1.6, .9), (0, 2.2, .8)):
        lathe(at(x, z, 4.35), [(0, .34), (.07, .33), (.34, .06), (.36, 0), (.32, .02), (0, .2)], MATS["mteal"], 28), tube([V3(x, 4.65, z), V3(x, H, z)], .014, MATS["miron"]), cylinder(at(x, z, 4.40), .09, .04, MATS["mlampw"], n=16), lamp("SPOT", V3(x, 4.35, z), 300 * k, (.86, 1, .92), .12, aim=V3(x, -PD, z * .6), angle=118, blend=.6)
    lamp("AREA", V3(0, -1.2, 0), 60, TEAL, 3.0, aim=V3(0, -PD, 0)), fill(-6.6, -5.6, 6.6, 5.6, H - .6, .7)


reg("q_tank", "主水箱大厅（首领）", room_tank,
    [((-6.2, -.9, 2.6), (-6.4, 1.8, -7.0), 36), ((13.6, 2.3, 6.6), (2.0, .4, -1.0), 30), ((13.4, 1.4, -6.9), (6.0, .9, -1.0), 32), ((-13.7, 2.4, 6.7), (-3.0, .5, -1.2), 30), ((-13.5, 2.6, -7.0), (-2.0, .6, .6), 32), ((-1.0, 1.1, 6.9), (-9.0, -1.4, 1.0), 34), ((8.0, -1.4, -3.0), (-4.0, -2.2, 1.0), 30), ((-7.4, 2.4, -7.0), (4.0, .4, 2.0), 34)],
    [[-14.05, -7.2, 14.05, -6.05], [-14.05, 5.7, 14.05, 7.2], [-14.05, -7.2, -11.6, 7.2], [11.6, -7.2, 14.05, 7.2],
     [-11.2, -5.55, 11.2, 5.55], [11.1, -3.4, 11.9, -2.1], [-11.9, 2.1, -11.1, 3.4]],
    [("q_tunnel", 14.4, 2.55, -90, 1.5), ("q_ctrl", 14.4, -5.95, -90, 1.2), ("q_sky", -14.4, 2.35, 90, 1.3)],
    [(13.9, 6.15, 1.2, "喂食柜里"), (13.9, 5.95, .9, "喂食柜下层"), (6.7, 7.05, .1, "工人身边"), (-1.3, -3.05, -2.75, "池底（可选）")],
    [(-1.6, 7.5, "排水阀一（南，窗下）"), (14.2, -4.45, "排水阀二（东）"), (-14.3, -3.95, "排水阀三（西）"), (10.15, -.55, "电网开关（东北水缸间的窗口，看得见整个水池）"), (-1.3, -2.95, "水池"), (14.2, 6.05, "喂食柜"), (-2.6, -3.05, "池底的牌子：古斯塔夫，别怕"), (-1.3, -3.05, "喂食吊车")],
    [], ["水面：矩形 arena.basin，三档高 -.35 / -1.2 / -2.05，再到池底 -2.8", "三只阀轮：南、东、西三处阀台上，高约 .95，手轮直径 .42；每只上方高 1.68 的阀灯换颜色",
         "电网开关：东北水缸间窗口 (10.15,-.55)，手柄高 1.1–1.6", "喂食吊钩：从 (0,4.75,0) 垂链", "两道下池的梯步：东南 (11.3,-2.8) 向西下、西北 (-11.3,2.8) 向东下", "电网通电时铜条发光（池底 -2.72）"],
    floory=lambda x, z: 0 if abs(x) > PX or abs(z) > PZ else -PD,
    js="(Math.abs(x+61.9)>11.25||Math.abs(z+2.55)>5.6)?0:-2.8", level=1, weather=dict(dust=.2, grime=.7, fade=.1), look=dict(target=.19, fog=.01, sat=1.08, warm=.95), off=(-61.9, -2.55), py=PY,
    extra={"arena": {"basin": {"x0": -73.15, "z0": -8.15, "x1": -50.65, "z1": 3.05, "top": -.35, "bed": -2.8},
                     "stairs": [[-50.8, -5.35, -47.6, -4.05], [-73.0, -.45, -69.8, .85]],
                     "cover": [[-66.0, -5.3, 1.6, .9], [-57.5, -1.0, 1.4, .8], [-63.5, 1.2, 1.3, .8]]}})


# ================================================================= the glass bridge
def hospital_front(x, y0):
    """East front of the City Hospital: white tile, long window bands, half of them on emergency light, the red cross on the parapet."""
    F = I.wall_frame("W", x - .02, -34, 20, 24)                                   # faces east; u runs south to north
    top, mid = 15.0, 24.0
    for a, b, lo, hi in ((0, mid - 2.9, y0, top), (mid + 2.9, 58, y0, top), (mid - 2.9, mid + 2.9, 4.3, top), (mid - 2.9, mid + 2.9, y0, -.3)):
        box(F, (a, 0, lo), (b, 6, hi), MATS["hfront"])
    box(F, (0, -.5, top), (58, 6, top + .5), MATS["concgrey"], .04)
    r = random.Random(8)
    for j, z in enumerate((-5.6, -2.2, 1.2, 4.8, 8.2, 11.6)):
        box(F, (0, -.16, z - .34), (mid - 3.2, 0, z - .16), MATS["concgrey"], .01), box(F, (mid + 3.2, -.16, z - .34), (58, 0, z - .16), MATS["concgrey"], .01)
        for k in range(24):
            u = 1.4 + k * 2.4
            if abs(u - mid) < 4.2 and z < 4.6:
                continue
            q = r.random()
            m = "hwin" if q < .30 else "hwin2" if q < .42 else "mdusk2" if q < .5 else "mblack"
            box(F, (u - .82, -.03, z), (u + .82, .0, z + 1.75), MATS[m]), box(F, (u - .90, -.10, z - .08), (u + .90, .0, z), MATS["mwhite"], .01), box(F, (u - .025, -.07, z), (u + .025, -.03, z + 1.75), MATS["mwhite"]), box(F, (u - .82, -.07, z + 1.1), (u + .82, -.03, z + 1.15), MATS["mwhite"])
            if q < .10:                                                          # a curtain, and in one window hands left on the glass
                box(F, (u - .8, -.045, z), (u - .2, -.035, z + 1.75), MATS["linen"])
            if m == "mblack" and r.random() < .22:
                flat_ = F @ T((u, -.02, z + 2.5))
                quad(flat_, 2.2, 2.2, "soot")
    C = F @ T((mid + 6.4, -.9, 7.2))                                             # the cross, on brackets
    box(C, (-.42, 0, -1.5), (.42, .4, 1.5), MATS["hcross"], .03), box(C, (-1.5, 0, -.42), (1.5, .4, .42), MATS["hcross"], .03)
    lamp("AREA", C @ Vector((0, -.5, 0)), 420, (1, .05, .03), 1.8, aim=C @ Vector((-3, -6, -6)))
    lamp("AREA", F @ Vector((mid + 9, -10, -5)), 900, (.62, .78, .9), 6, aim=F @ Vector((mid + 8, 0, 4)))


def room_sky():
    amats()
    if "hfront" not in MATS:
        kit.textured("hfront", "long_white_tiles", 3.0, (.40, .42, .40)), plain("hwin", (.72, .90, .80), .5, emit=1.1), plain("hwin2", (1, .55, .24), .5, emit=1.2), plain("hcross", (1, .05, .03), .4, emit=7)
    X, Z, H = 8.0, 1.6, 2.75
    panes = (-5.0, 0.0, 5.0)                                                     # three glass floor panes are live: only the beams are painted
    e = [-X] + [q for p in panes for q in (p - .75, p + .75)] + [X]
    for a, b in zip(e[::2], e[1::2]):
        box(Matrix(), (a, -Z, -.14), (b, Z, 0), MATS["mdock"], .01), box(Matrix(), (a, -Z, .001), (a + .06, Z, .012), MATS["wbY"]), box(Matrix(), (b - .06, -Z, .001), (b, Z, .012), MATS["wbY"])
    for p in panes:
        for z in (-1.1, 0, 1.1):
            box(at(p, z), (-.78, -.06, -.36), (.78, .06, -.05), MATS["miron"], .01)
        box(at(p, 0), (-.05, -Z, -.30), (.05, Z, -.06), MATS["miron"], .01)
    for z in (-Z, Z):
        box(at(0, z), (-X, -.10, -.55), (X, .10, .10), MATS["miron"], .02), box(at(0, z), (-X, -.03, .10), (X, .03, .16), MATS["mgold"], .01)
        quad(at(0, z, H / 2 + .08, 0 if z < 0 else 180), 2 * X, H - .16, "qpane"), tube([V3(-X, 1.0, z * .95), V3(X, 1.0, z * .95)], .025, MATS["mgold"]), tube([V3(-X, H, z), V3(X, H, z)], .05, MATS["miron"])
    prof = [(-Z, H), (-Z * .7, H + .42), (0, H + .62), (Z * .7, H + .42), (Z, H)]
    mesh("roof", [(x, -z, y) for x in (-X, X) for z, y in prof], [(i, i + 1, 6 + i, 5 + i) for i in range(4)], Matrix(), MATS["qpane"])
    for k in range(9):
        x = -X + 2 * k
        tube([V3(x, 0, -Z)] + [V3(x, y, z) for z, y in prof] + [V3(x, 0, Z)], .05, MATS["miron"])
        for z in (-Z, Z):
            tube([V3(x, 1.0, z * .95), V3(x, .95, z)], .014, MATS["mgold"])
    for z, y in prof[1:4]:
        tube([V3(-X, y, z), V3(X, y, z)], .025, MATS["miron"])
    # ends: brick of the waterworks, white tile of the hospital
    hosp = I.wall_frame("W", -X, -Z - 1.2, X, Z + 1.2)
    aqua = I.wall_frame("E", -X, -Z - 1.2, X, Z + 1.2)
    K.slab(hosp, 2 * Z + 2.4, H + 1.6, "tilewhite", None, gaps=[(Z + 1.2, 1.7, 2.35, K.door_swing, "bluemetal")]), K.slab(aqua, 2 * Z + 2.4, H + 1.6, "qbrick", None, gaps=[(Z + 1.2, 1.4, 2.3, d_steel, None, "rustpaint")]), sheet(hosp @ T((Z + 1.2, 0, 2.72)), "qb_hosp", 1.7), sheet(aqua @ T((Z + 1.2, 0, 2.66)), "qb_aqua", 1.2)
    # the two great planters that split the bridge into a loop
    for x in (-2.4, 2.4):
        M = at(x, 0)
        box(M, (-1.35, -.46, 0), (1.35, .46, .56), MATS["mcreamst"], .03), box(M, (-1.42, -.53, .54), (1.42, .53, .64), MATS["mcreamst"], .03), box(M, (-1.28, -.40, .60), (1.28, .40, .66), MATS["earth"]), box(M, (-1.38, -.49, .10), (1.38, .49, .16), MATS["mgold"], .01)
        for k in range(9):
            put("fern_02", (x + rnd.uniform(-1.05, 1.05), rnd.uniform(-.22, .22), .62, rnd.uniform(0, 360)), s=rnd.uniform(.7, 1.15))
        for k in range(12):
            flat(x + rnd.uniform(-1.6, 1.6), rnd.choice((-1, 1)) * rnd.uniform(.6, 1.2), .004, .3, .2, "puddle", rnd.uniform(0, 180))
    # stretchers that got this far, luggage, the last of the queue
    put("medical_box", (-6.9, 1.2, 0, 20)), A.luggage(3.9, -1.15, 20), A.garment(-3.9, 1.1, "mblanket"), A.shoe(1.2, -1.1), papers(-6.2, .4, .004, 10, .7), A.corpse("sit_woman", -.1 + 1.25, 1.38, 180, pool=.5), drag(-6.6, -.5, "drag0", .6, 90), A.iv_stand(-7.4, -1.2), A.glass_bits(6.6, .8, 50, .4), put("painted_wooden_bench", (6.9, -1.2, 0, 0), s=.8), footprints([(7.6, .3), (4.4, 1.05), (1.0, .95), (-2.0, 1.1), (-7.6, .2)])
    # fog, the hospital's red cross, moon
    Y = -7.5                                                                     # the river under the bridge, the burning city on its north bank, dark houses south
    city(-26, 30, -8, Y, 11)
    o = quad(at(0, 70, Y + 22, 180), 210, 58, "ml_skyline")
    o.visible_diffuse = o.visible_shadow = False
    box(Matrix(), (-70, -80, Y - .6), (80, 24, Y - .5), MATS["qwater"]), box(Matrix(), (-60, 22.6, Y - .5), (70, 24, Y + .9), MATS["concgrey"], .02)
    for k in range(9):                                                           # lamps along the quay wall
        x = -30 + k * 7.5
        tube([V3(x, Y + .9, -22.5), V3(x, Y + 3.9, -22.5)], .06, MATS["miron"]), cylinder(at(x, -22.5, Y + 3.9), .20, .30, MATS["mbulb" if k % 4 != 2 else "opaloff"], n=12)
        if k % 4 != 2:
            lamp("POINT", V3(x, Y + 3.6, -21.9), 260, (1, .62, .28), .3)
    hospital_front(-8.0, Y)
    E = I.wall_frame("E", -20, -30, 8.02, 20)                                     # the waterworks' own wall, arches down to the water
    for a, b in ((0, 27.2), (32.8, 50)):
        box(E, (a, -.02, Y), (b, 3, 6.5), MATS["qbrick"])
    box(E, (27.2, -.02, 4.35), (32.8, 3, 6.5), MATS["qbrick"]), box(E, (27.2, -.02, Y), (32.8, 3, 0), MATS["qbrick"]), box(E, (0, -.35, 6.4), (50, 3, 7.0), MATS["mcreamst"], .03)
    for u in (9, 14, 19, 24, 36, 41):
        R1._arch(E @ T((u, -.02, -.4)), 1.9, 1.6, "mblack" if u != 19 else "mlit", 3)
    lamp("AREA", V3(-4, 6.5, -7), 1100, MOON, 6, aim=V3(0, 0, 0)), lamp("AREA", V3(2, 5.5, 8), 700, (.5, .62, .8), 6, aim=V3(0, .5, 0)), lamp("SPOT", V3(-9.5, 5.6, -7.5), 900, (1, .07, .04), .3, aim=V3(-3, .4, 0), angle=70, blend=.8)
    for x, k in ((-6.4, 1), (-1.0, .35), (6.2, .8)):
        box(at(x, 0, H + .50), (-.5, -.07, 0), (.5, .07, .06), MATS["mlampw" if k > .5 else "tubedim"], .01), lamp("AREA", V3(x, H + .45, 0), 110 * k, (.85, .95, 1), .9, aim=V3(x, 0, 0))
    for z in (-1.35, 1.35):
        for x in (-6, -3, 3, 6):
            glow((x, .25, z), 5, WARM, .04)
            box(at(x, z * 1.12, .2), (-.06, -.03, 0), (.06, .03, .08), MATS["ntube_y"], .005)


reg("q_sky", "侧门天桥", room_sky,
    [((7.5, 2.75, .9), (-1.6, .75, -.2), 21), ((3.4, 2.5, 4.4), (-2.0, 1.35, -1.0), 19), ((-7.5, 2.75, -.9), (1.6, .75, .2), 21)],
    [[-7.8, -1.35, 7.8, -.55], [-7.8, .55, 7.8, 1.35], [-7.8, -1.35, -3.9, 1.35], [-.95, -1.35, .95, 1.35], [3.9, -1.35, 7.8, 1.35]],
    [("q_tank", 8, 0, -90, 1.4), ("atrium", -8, 0, 90, 1.7)], [(-6.9, 1.2, .3, "医院门口的药箱（可选）")],
    [(-8, 0, "医院西门，从里面顶住了"), (0, -1.6, "玻璃外面：河，对岸烧着的城，医院外墙上的红十字"), (-2.4, 0, "花坛，蕨类还活着"), (1.2, 1.4, "排队的人里最后一个")],
    [], ["地面玻璃三块：中心 x=-5、0、5，各 1.5×3.2，高 0；碎后露出已画好的钢梁", "雾（两侧玻璃外 z=±1.6 以外，和碎玻璃下面）", "收割者左臂针管的光", "医院门 (-8,0) 双开，过场时被撞开"], level=1, weather=dict(dust=.1, grime=.4, fade=.05), look=dict(target=.17, fog=.014, sat=1.05, warm=.95), off=(-19.5, 26), py=PY)
