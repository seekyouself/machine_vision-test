"""Below the city: Cannery Street station, the last train, the waterworks channel, Greenway sublevel 4."""
import math

import aftermath as A
import interiors as I
import kit
import sets as K
from interiors import RX, RY, at, body, debris, flat, floor, lathe, papers, pipe_run, put, quad, tube, wall_frame, wire
from kit import MATS, RZ, T, box, cylinder, lamp, rnd, text
from mathutils import Matrix, Vector

I.CAMERAS.update({
    "subway1": ((9.3, 3.00, 3.2), (-0.6, 0.35, -1.1), 24), "subway2": ((-9.3, 2.90, 3.2), (0.8, 0.40, -1.3), 24), "subway3": ((4.7, 3.15, -2.2), (4.9, 0.3, 1.7), 17), "subway4": ((-4.7, 3.15, -2.2), (-4.9, 0.3, 1.7), 17),
    "train1": ((6.75, 1.98, 0.50), (-1.2, 0.62, -0.08), 21, 5.0), "train2": ((-6.75, 1.95, -0.50), (1.2, 0.60, 0.10), 21, -4.0),
    "sewer1": ((7.5, 3.40, 4.7), (-1.6, -0.35, -1.3), 23), "sewer2": ((-7.5, 3.30, 4.7), (1.6, -0.30, -1.5), 23),
    "lab1": ((6.6, 3.00, 4.6), (-1.5, 0.60, -1.7), 22), "lab2": ((-7.0, 2.95, 3.55), (1.7, 0.55, -1.7), 22), "lab3": ((7.0, 3.10, -4.9), (-1.6, 0.40, 1.5), 21),
})


# ---------------------------------------------------------------- station
def carriage_side(M, L, doors, open_door=None, lit=True):
    """Outside of one car: skin, windows, doors; x along the car, platform towards -y, floor level at 0."""
    w = 1.35
    edges = sorted(doors)
    spans, x = [], -L / 2
    for d in edges:
        spans.append((x, d - w / 2)), (x := d + w / 2)
    spans.append((x, L / 2))
    for a, b in spans:
        box(M, (a, 0, -.12), (b, .06, .92), MATS["trainskin"], .01), box(M, (a, 0, 1.78), (b, .06, 2.45), MATS["trainskin"], .01), box(M, (a, -.012, .55), (b, .0, .72), MATS["busstripe"], .003)
        n = max(1, round((b - a) / 1.3))
        for i in range(n):
            u0, u1 = a + i * (b - a) / n, a + (i + 1) * (b - a) / n
            box(M, (u0, 0, .92), (u0 + .10, .06, 1.78), MATS["trainskin"], .008), box(M, (u1 - .10, 0, .92), (u1, .06, 1.78), MATS["trainskin"], .008)
            quad(M @ T(((u0 + u1) / 2, .03, 1.35)), u1 - u0 - .2, .86, "dirtyglass")
    for d in edges:
        gap = .62 if d == open_door else 0
        box(M, (d - w / 2, 0, 2.05), (d + w / 2, .06, 2.45), MATS["trainskin"], .008), box(M, (d - w / 2, -.02, -.12), (d + w / 2, .10, 0), MATS["gridrust"], .005)
        for s in (-1, 1):
            G = M @ T((d + s * gap * .5, .035, 0))
            a, b = sorted((s * .008, s * w / 2 - s * gap * .5 * 0))
            box(G, (a, 0, 0), (b, .035, .95), MATS["stainless"], .006), box(G, (a, 0, 1.75), (b, .035, 2.05), MATS["stainless"], .006)
            box(G, (a, 0, .95), (a + .09, .035, 1.75), MATS["stainless"], .004), box(G, (b - .09, 0, .95), (b, .035, 1.75), MATS["stainless"], .004), quad(G @ T(((a + b) / 2, .015, 1.35)), b - a - .16, .80, "dirtyglass")
    box(M, (-L / 2, .1, 2.40), (L / 2, 2.7, 2.62), MATS["trainskin"], .08), box(M, (-L / 2, .08, -.14), (L / 2, 2.7, -.02), MATS["black"]), box(M, (-L / 2, 2.62, 0), (L / 2, 2.7, 2.4), MATS["concgrey"])
    for x_ in (-L / 2, L / 2):
        box(M, (x_ - .04, .05, -.1), (x_ + .04, 2.7, 2.45), MATS["trainskin"], .02)
    for i in range(int(L / 2.2)):                                            # what can be seen inside
        x_ = -L / 2 + 1.1 + i * 2.2
        box(M, (x_ - .8, 2.05, .05), (x_ + .8, 2.6, .48), MATS["seatblue"], .04), box(M, (x_ - .8, 2.45, .48), (x_ + .8, 2.6, 1.0), MATS["seatblue"], .04), tube([M @ Vector((x_, 1.35, 0)), M @ Vector((x_, 1.35, 2.4))], .017, MATS["chrome"])
        on = lit and i % 3 != 1
        box(M, (x_ - .7, 1.25, 2.33), (x_ + .7, 1.45, 2.36), MATS["tubelight" if on else "tubeoff"])
        if on:
            lamp("AREA", M @ Vector((x_, 1.35, 2.28)), 34, (.86, .96, .80), 1.0, aim=M @ Vector((x_, 1.1, 0)))


def room_subway():
    K.materials()
    x0, x1, H = -10.5, 10.5, 3.9
    box(at(0, .75), (-10.5, -3.25, -1.15), (10.5, 3.25, 0), MATS["platform"]), box(at(0, -2.35), (-10.5, -.02, -.10), (10.5, .22, .0), MATS["concgrey"], .01), box(at(0, -2.18), (-10.5, -.10, -.02), (10.5, .10, .004), MATS["yellowline"])
    box(at(0, 0), (-16, 2.5, -1.2), (16, 7, -1.1), MATS["ballast"])
    for i in range(38):
        box(at(-14 + i * .75, -4.3, -1.10), (-.12, -1.2, 0), (.12, 1.2, .10), MATS["trackwood"], .01)
    for z in (-3.55, -5.0):
        box(at(0, z, -1.0), (-16, -.035, 0), (16, .035, .14), MATS["railsteel"], .01)
    S, W, E = at(x1, 4.0, 0, 180), at(x0, 4.0, 0, 90), at(x1, -7, 0, -90)
    N = at(-16, -6.6)
    K.slab(S, 21, H, "tilesq", None), K.slab(N @ T((0, 0, -1.1)), 32, H + 1.1, "tilesq", None)
    K.slab(W, 6.5, H, "tilesq", None, gaps=[(1.9, 2.4, 2.6, stairs_up)]), K.slab(E, 4.35, H, "tilesq", None)
    box(at(10.5, -1.2 + 5.2 - 2.4), (0, -2.4, 0), (.16, 2.4, H), MATS["tilesq"])
    A.torn_ceiling(-16, -6.6, 16, 4.0, H, "concgrey", [(-1.7, 1.9, 1.0, .6)])
    for z in (1.0, 3.05):                                                     # blue band with the station name
        box(S, (0, -.012, z), (21, .0, z + .06), MATS["enamel"])
    for x in (3.2, 9.9, 16.6):
        quad(S @ T((x, -.02, 2.35)), 3.0, .52, "sg_line")
    quad(N @ T((16, -.02, 1.1)), 3.0, .52, "sg_line"), quad(S @ T((6.6, -.02, 1.75)), 1.75, .98, "sg_ad"), quad(S @ T((13.3, -.02, 1.75)), 1.75, .98, "sg_ad2")
    for x in (6.6, 13.3):
        box(S, (x - .93, -.03, 1.22), (x + .93, -.003, 1.255), MATS["iron"]), box(S, (x - .93, -.03, 2.25), (x + .93, -.003, 2.285), MATS["iron"])
    A.mark(S @ T((13.3, -.04, 1.75)), "w_lied", 1.9, 3)
    for x in (-7.0, -2.4, 2.4, 7.0):                                            # riveted columns
        P = at(x, -.75)
        box(P, (-.20, -.02, 0), (.20, .02, H), MATS["rustgreen"], .006), box(P, (-.22, -.17, 0), (-.18, .17, H), MATS["rustgreen"], .006), box(P, (.18, -.17, 0), (.22, .17, H), MATS["rustgreen"], .006), box(P, (-.28, -.24, 0), (.28, .24, .08), MATS["rustgreen"], .01)
        for i in range(22):
            for sx in (-.225, .225):
                for y in (-.11, .11):
                    cylinder(P @ T((sx, y, .2 + i * .17)) @ RY(90 if sx > 0 else -90), .013, .008, MATS["rustgreen"], n=6)
    for z in (-.75,):
        box(at(0, z, H - .32), (-10.5, -.18, 0), (10.5, .18, .32), MATS["rustgreen"], .01)
    # the last train: it never left
    carriage_side(at(-1.2, -2.72, .02), 17.2, (-6.4, -2.0, 2.6, 7.0), 2.6)
    for x, n, w_, z in ((-4.6, "hands", 1.2, 1.25), (-.2, "handdrag", .42, 1.2), (.55, "hands", 1.05, 1.35), (4.0, "hands", 1.3, 1.3), (6.2, "handdrag", .42, 1.2)):
        A.mark(at(-1.2 + x, -2.72, z), n, w_, rnd.uniform(-6, 6), off=.012)
    A.trace(1.45, -1.55, "drag0", .8, 6, length=2.1), A.trace(1.55, -.35, "drag1", .7, 40, length=1.9), flat(1.35, -2.0, .006, 1.4, .8, "blood")
    # two queues: the healthy and the bitten
    box(at(-3.35, 1.2), (-.05, -2.7, 0), (.05, 2.7, .005), MATS["tag"]), A.mark(S @ T((16.6, -.03, 1.55)), "w_bitten", 2.2, -2), A.picture(at(-3.35, 3.0, 1.35, 38) @ RX(-8), "sg_evac", .60, 0, 0), box(at(-3.35, 3.0, 1.35, 38) @ RX(-8) @ T((0, .012, 0)), (-.32, 0, -.45), (.32, .014, .45), MATS["bench"])
    tube([at(-3.35, 3.2, 0).translation, at(-3.35, 3.05, 1.7).translation], .02, MATS["iron"])
    for x, z, a in ((-4.6, 2.55, 38), (-5.35, 2.7, 33), (-6.1, 2.6, 41), (-6.85, 2.75, 36), (-5.6, 1.1, 78)):
        A.body_bag(x, z, a)
    for x, z, y, a, t, k in ((3.9, 3.35, 0, 20, 0, 1), (4.5, 3.2, 0, -30, 0, 2), (4.15, 3.3, .22, 60, 0, 2), (5.0, 3.45, 0, 90, 90, 1), (3.35, 3.1, 0, 100, 90, 2), (4.8, 2.75, 0, 45, 0, 1), (4.3, 3.45, .46, 12, 0, 1)):
        A.drop("vintage_suitcase", x, z, a, (t, 0), y, only=f"suitcase_0{k}")
    A.luggage(2.9, 1.5, 30, 6), A.luggage(6.1, 1.0, -40, 5), put("wheelchair_01", (6.9, 2.8, 0, 160)), put("rubber_duck_toy", (3.4, 2.3, 0, 60), s=.4), A.corpse("sit_woman", .35, 3.62, 180, pool=.7), A.garment(1.1, 3.35, "clothA", s=.9), A.corpse("prone_man", -1.0, -.1, 65, pool=1.0), A.corpse("sit_cop", -6.95, -.42, 0, pool=.7)
    for i in range(22):
        A.shoe(rnd.uniform(-2.8, 8.5), rnd.uniform(-1.4, 2.9), side=rnd.random() < .5, mat=rnd.choice(("rubber", "panelwood", "clothC")), s=rnd.choice((1, 1, .9, .6)))
    for i in range(6):
        A.picture(S @ T((10.9 + (i % 3) * .19, -.02, 1.55 - (i // 3) * .24)), f"photo{i}", .14, rnd.uniform(-8, 8))
    K.seats(at(8.3, 3.5, 0, 0), 4), K.seats(at(-.2, 2.6, 0, 172) @ T((0, 0, .42)) @ RX(-88), 3), put("metal_trash_can", (6.2, 3.55)), A.casings(-6.4, .5, 30, .5), A.bullets(S, 15.2, 1.4, 12, .8, .35), A.rubble(-1.8, 1.85, .55, 1.2, mat="concgrey", wood=False)
    papers(2, 1, .001, 26, 2.2, ("doc0", "doc3", "newspaper", "doc1")), papers(-5, .5, .001, 10, 1.0), debris(0, 1, 0, 260, 4.0, "concgrey", .013), flat(-1.6, 2.5, .003, 3.0, 1.6, "puddle"), flat(5.2, -.4, .003, 2.6, 1.3, "puddle", 10), flat(8.8, 1.4, .003, 1.6, 2.0, "puddle")
    h = put("wooden_crate_01", (2.25, 3.55, 0, 184))
    I.typewriter(at(2.25, 3.52, h, 176)), put("wooden_military_crate", (-1.75, 3.50, 0, 181), s=1.05)
    B = at(.3, .25, 3.12, 0)                                                    # hanging clock and board
    for s in (-1, 1):
        tube([B @ Vector((s * .8, 0, 0)), B @ Vector((s * .8, 0, .8))], .012, MATS["iron"])
    box(B, (-1.1, -.10, -.22), (1.1, .10, .22), MATS["black"], .02)
    for a in (0, 180):
        text(B @ RZ(a) @ T((0, -.105, 0)), "SERVICE SUSPENDED", .155, MATS["led"], depth=.001)
    pipe_run([(-10.4, 3.55, 3.75), (10.4, 3.55, 3.75)], .08), pipe_run([(-10.4, 3.62, 3.45), (10.4, 3.62, 3.45)], .05)
    K.tube_light(at(-5.0, 1.3, H), 1.5, .85, hang=.35, energy=130), K.tube_light(at(-.6, 1.3, H), 1.5, 0, hang=.35, loose=26), K.tube_light(at(4.6, 1.3, H), 1.5, 1.0, hang=.35, energy=85), K.tube_light(at(8.8, 1.3, H), 1.5, .2, hang=.35, energy=60)
    K.beacon(at(-9.8, -.75, 3.3), 26), lamp("POINT", at(-13.5, -4.4, .8).translation, 90, (1, .12, .06), .3), lamp("SPOT", at(-1.7, 1.9, H + .4).translation, 130, (.5, .65, 1), .1, aim=at(-1.7, 1.9, 0).translation, angle=80, blend=.7), lamp("AREA", at(-11.5, 2.1, 3.0).translation, 60, (.45, .62, 1), 1.0, aim=at(-7, 1.6, 0).translation)


def stairs_up(F, w, h):
    """Stairwell to the park, half choked with what people dropped."""
    for i in range(10):
        box(F, (-w / 2, .1 + i * .28, 0), (w / 2, .1 + (i + 1) * .28 + .01, .165 * (i + 1)), MATS["concgrey"], .01), box(F, (-w / 2, .10 + i * .28, .165 * (i + 1) - .02), (w / 2, .13 + i * .28, .165 * (i + 1) + .002), MATS["yellowline"])
    for x in (-w / 2 - .06, w / 2):
        box(F, (x, 0, 0), (x + .06, 3.2, 4.2), MATS["tilesq"])
    box(F, (-w / 2, 3.1, 0), (w / 2, 3.2, 4.2), MATS["black"]), quad(F @ T((0, -.02, h + .28)), 1.5, .50, "sg_exit")
    for s in (-1, 1):
        tube([F @ Vector((s * (w / 2 - .08), 0, .95)), F @ Vector((s * (w / 2 - .08), 2.9, 2.65))], .022, MATS["railsteel"])


# ---------------------------------------------------------------- inside the train
def room_train():
    K.materials()
    L, W, H = 7.4, 1.38, 2.28
    floor(-L, -W, L, W, "linobrown")
    box(at(0, 0), (-L, -W, H + .16), (L, W, H + .2), MATS["black"])
    doors = (-4.4, 0.0, 4.4)
    for s in (-1, 1):
        F = at(-L, -W) if s < 0 else at(L, W, 0, 180)
        dx = [d + L if s < 0 else L - d for d in doors]
        spans, x = [], 0
        for d in sorted(dx):
            spans.append((x, d - .66))
            x = d + .66
        spans.append((x, 2 * L))
        for a, b in spans:
            box(F, (a, 0, 0), (b, .08, .86), MATS["panelwhite"]), box(F, (a, 0, 1.76), (b, .08, H + .1), MATS["panelwhite"])
            n = max(1, round((b - a) / 1.25))
            for i in range(n):
                u0, u1 = a + i * (b - a) / n, a + (i + 1) * (b - a) / n
                box(F, (u0, 0, .86), (u0 + .07, .08, 1.76), MATS["panelwhite"], .01), box(F, (u1 - .07, 0, .86), (u1, .08, 1.76), MATS["panelwhite"], .01)
                box(F, (u0 + .05, -.012, .84), (u1 - .05, .02, .875), MATS["stainless"], .004), box(F, (u0 + .05, -.012, 1.745), (u1 - .05, .02, 1.78), MATS["stainless"], .004)
                quad(F @ T(((u0 + u1) / 2, .05, 1.31)), u1 - u0 - .14, .88, "dirtyglass")
            # bench with moulded shells
            m = max(1, int((b - a - .15) / .48))
            box(F, (a + .08, -.42, .05), (b - .08, 0, .36), MATS["ironplate"], .02)
            for i in range(m):
                c = (a + b) / 2 + (i - (m - 1) / 2) * .48
                G = F @ T((c, 0, 0))
                torn = rnd.random() < .16
                box(G, (-.225, -.46, .36), (.225, -.02, .44), MATS["seatorange" if (i + int(a)) % 3 else "seatblue"], .035)
                if not torn:
                    box(G @ T((0, -.03, .44)) @ RX(-8), (-.225, -.075, 0), (.225, 0, .40), MATS["seatorange" if (i + int(a)) % 3 else "seatblue"], .03)
            for x_ in (a + .06, b - .06):
                tube([F @ Vector((x_, -.44, 0)), F @ Vector((x_, -.44, H))], .017, MATS["chrome"]), tube([F @ Vector((x_, -.44, .95)), F @ Vector((x_, -.02, .95))], .014, MATS["chrome"])
            K.box(F @ T(((a + b) / 2, -.004, 1.98)), (-(b - a) / 2 + .1, -.012, -.14), ((b - a) / 2 - .1, 0, .14), MATS["stainless"], .004)
            w_ = min(1.05, b - a - .3)
            quad(F @ T((a + .15 + w_ / 2, -.020, 1.98)), w_, .127, "sg_routemap")
        for d in dx:
            for q in (-1, 1):
                a, b = sorted((q * .006, q * .65))
                G = F @ T((d + (q * .22 if d == dx[2 if s < 0 else 0] and s < 0 else 0), .03, 0))
                box(G, (a, 0, 0), (b, .035, .92), MATS["stainless"], .005), box(G, (a, 0, 1.76), (b, .035, 2.05), MATS["stainless"], .005), box(G, (a, 0, .92), (a + .08, .035, 1.76), MATS["stainless"], .004), box(G, (b - .08, 0, .92), (b, .035, 1.76), MATS["stainless"], .004), quad(G @ T(((a + b) / 2, .015, 1.34)), b - a - .14, .84, "dirtyglass")
            box(F, (d - .70, -.05, 2.04), (d + .70, .08, H + .1), MATS["panelwhite"], .02), box(F, (d - .66, -.04, 0), (d + .66, .08, .012), MATS["gridrust"])
        tube([at(x_, s * .92, 1.98).translation for x_ in (-L + .1, L - .1)], .016, MATS["chrome"])
        for i in range(26):                                                        # straps
            x_ = -L + .5 + i * .55
            if rnd.random() < .82:
                sw = rnd.uniform(-10, 10)
                G = at(x_, s * .92, 1.97) @ RX(sw)
                box(G, (-.012, -.004, -.17), (.012, .004, 0), MATS["black"]), tube([G @ Vector((.05 * math.cos(k * .3927), 0, -.225 + .055 * math.sin(k * .3927))) for k in range(17)], .008, MATS["plastic"])
    # ceiling with a torn-out panel
    for i in range(12):
        x_ = -L + (i + .5) * 2 * L / 12
        for s in (-1, 1):
            G = at(x_, s * .86, H)
            if (i, s) == (5, 1):
                G = G @ T((-.6, 0, 0)) @ RY(38) @ T((.6, 0, 0))
            elif (i, s) == (7, -1):
                continue
            box(G, (-.61, -.42, 0), (.61, .42, .02), MATS["panelwhite"], .004)
        on = {1: 1.0, 2: .25, 6: 0.0, 9: .8, 10: 0}.get(i, 0)
        box(at(x_, 0, H - .03), (-.55, -.17, 0), (.55, .17, .05), MATS["tubelight" if on > .5 else "tubedim" if on else "tubeoff"], .012)
        if on:
            lamp("AREA", at(x_, 0, H - .06).translation, 70 * on, (.80, .96, .82), .9, aim=at(x_, 0, 0).translation)
    for x_ in (1.2, 1.5, 2.1, -.5):
        wire([(x_, H + .1, -.8 if x_ > 1 else .8), (x_ + .05, H - .35, -.75 if x_ > 1 else .72), (x_ - .06, H - rnd.uniform(.5, .95), -.7 if x_ > 1 else .7)], .006)
    for s in (-1, 1):                                                             # car ends
        F = at(-L, W, 0, 90) if s < 0 else at(L, -W, 0, -90)
        K.slab(F, 2 * W, H + .1, "panelwhite", None, gaps=[(W, .78, 2.0, "open")], base=None)
        quad(F @ T((.52, -.01, 1.6)), .55, .47, "sg_quarantine") if s < 0 else quad(F @ T((.52, -.01, 1.6)), .42, .58, "sg_evac")
    # they built a wall out of luggage and seat cushions at the far end
    for x, z, y, a, t, k in ((-5.55, -.75, 0, 8, 0, 1), (-5.5, .72, 0, 84, 0, 2), (-5.6, .62, .25, 20, 0, 1), (-5.35, -.62, .25, 95, 0, 2), (-5.55, .78, .48, 70, 0, 2), (-5.45, -.80, .50, 15, 0, 1), (-5.1, .95, 0, 40, 90, 1), (-5.6, -.88, .74, 40, 0, 2)):
        A.drop("vintage_suitcase", x, z, a, (t, 0), y, only=f"suitcase_0{k}")
    for x, z, a, t in ((-4.95, -.95, 20, 70), (-5.0, .55, -30, 62), (-3.9, .2, 60, 4)):
        box(at(x, z, .16, a) @ RX(t), (-.22, -.2, -.04), (.22, .2, .04), MATS["seatorange"], .035)
    A.casings(-4.2, 0, 34, .4), A.mark(at(-L, W, 0, 90) @ T((2.35, -.012, 1.45)), "w_x", .5), A.trace(-3.0, .05, "drag0", .62, 88, length=3.0), A.trace(1.2, -.1, "steps", .5, 92), A.trace(3.3, .1, "drag1", .6, 94, length=2.4)
    # passengers
    A.corpse("slump_woman", 2.05, -1.14, 2, y=-.02), A.corpse("slump_man", -1.95, 1.12, 180, y=-.02), A.corpse("prone_worker", .55, .28, -78, pool=1.1), A.corpse("chair_man", 5.9, 1.10, 178, y=-.02), flat(2.1, -.6, .005, .9, .7, "blood")
    for x, s, n, w_, z in ((1.9, -1, "spatter0", .85, 1.35), (-2.0, 1, "spatter2", .8, 1.3), (-2.6, -1, "hands", 1.0, 1.3), (3.1, 1, "handdrag", .40, 1.15), (2.6, -1, "handdrag", .38, 1.15), (-.0, 1, "hands", .9, 1.3), (6.2, -1, "hands", .9, 1.35), (0, -1, "hand", .18, 1.35)):
        A.mark(at(x, s * W, z, 0 if s < 0 else 180), n, w_, rnd.uniform(-5, 5), off=.014)
    A.garment(3.6, .35), A.garment(-1.1, -.4), A.luggage(4.9, -.25, 20, 4), papers(1.5, 0, 0, 16, 1.2, ("newspaper", "doc0", "doc3")), papers(-3.2, 0, 0, 7, .5), A.glass_bits(-1.5, .7, 110, .3), A.glass_bits(3.2, .6, 80, .3), put("rubber_duck_toy", (2.9, .55, 0, 200), s=.4), put("vintage_crutches_01", at(6.6, -1.2, 0, 10) @ RX(-9))
    for _ in range(9):
        A.shoe(rnd.uniform(-3.5, 6.5), rnd.uniform(-.7, .7), side=rnd.random() < .5, s=rnd.choice((1, 1, .65)))
    flat(4.0, .3, .003, 1.6, 1.0, "puddle"), debris(0, 0, 0, 140, 2.5, "ceil", .012)
    # tunnel wall going by outside, red signal, emergency lamps
    for s in (-1, 1):
        box(at(0, s * 2.6), (-12, -.05, -1), (12, .05, 4), MATS["concgrey"])
    for x_, c, e in ((-6.9, (1, .04, .03), 30), (6.9, (1, .04, .03), 9), (.1, (1, .06, .04), 13)):
        cylinder(at(x_, 0, H - .01) @ RX(180), .06, .07, MATS["redglow"], n=18), lamp("POINT", at(x_, 0, H - .2).translation, e, c, .05)
    lamp("POINT", at(-1.8, 2.2, 1.6).translation, 110, (.45, .62, 1), .2), lamp("POINT", at(3.4, -2.2, 1.6).translation, 90, (1, .5, .2), .2)


# ---------------------------------------------------------------- waterworks: Greenway used channel 3 as a drain
def room_sewer():
    K.materials()
    H = 4.4
    S0, N0 = 1.5, -2.1                                                            # channel edges in game z
    box(at(0, 0), (-8.5, -5.6, -2.2), (8.5, -S0, 0), MATS["sewerfloor"], .02), box(at(0, 0), (-8.5, -N0, -2.2), (8.5, 5.8, 0), MATS["sewerfloor"], .02)
    box(at(0, 0), (-8.5, -S0 - .01, -1.4), (8.5, -N0 + .01, -.62), MATS["watersewer"])
    for z, d in ((S0, -1), (N0, 1)):
        box(at(0, z), (-8.5, -.09, -.10), (8.5, .09, .035), MATS["concgrey"], .012), box(at(0, z), (-8.5, min(0, -d * .02), -.72), (8.5, max(0, -d * .02), -.50), MATS["slime"])
    N, S, W, E = at(-8.5, -5.4), at(8.5, 5.4, 0, 180), at(-8.5, 5.4, 0, 90), at(8.5, -5.4, 0, -90)
    K.slab(N, 17, H, "mossbrick", None, gaps=[(3.6, 1.3, 2.3, "metal", "LIFT")]), K.slab(S, 17, H, "mossbrick", None)
    for F, a in ((W, 5.4 - S0), (E, N0 + 5.4)):
        box(F, (0, 0, -1.4), (a, .3, H), MATS["mossbrick"]), box(F, (a + 3.6, 0, -1.4), (10.8, .3, H), MATS["mossbrick"])
        n = 64                                                                      # arched tunnel mouth
        for i in range(n):
            t0, t1 = math.pi * i / n, math.pi * (i + 1) / n
            c = a + 1.8
            v = [(c + r * math.cos(t), y, .6 + r * math.sin(t)) for r in (1.8, 2.15) for t in (t0, t1) for y in (-.06, .3)]
            kit.mesh("arch", v, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 4, 6, 2), (1, 3, 7, 5), (0, 1, 5, 4), (2, 6, 7, 3)], F, MATS["concmoss"])
            x_a, x_b = sorted((c + 1.8 * math.cos(t0), c + 1.8 * math.cos(t1)))
            box(F, (x_a, .02, .6 + 1.8 * min(math.sin(t0), math.sin(t1))), (x_b, .3, H), MATS["mossbrick"])
        box(F, (a, 3.0, -1.4), (a + 3.6, 3.05, H), MATS["black"])
        for i in range(9):
            if a > 3.5 or i not in (3, 4, 5):
                cylinder(F @ T((a + .2 + i * .4, .5, -1.4)), .022, 1.6 + 1.8 + (0 if i in (3, 4, 5) else -.6), MATS["rust"], n=10)
    A.torn_ceiling(-8.5, -5.4, 8.5, 5.4, H, "concmoss", [(2.7, 3.0, .7, .5)])
    for x in (-5.8, -.6, 5.6):
        for i in range(12):                                                         # shallow ribs
            t0, t1 = math.pi * i / 12, math.pi * (i + 1) / 12
            tube([at(x, 5.3 * math.cos(t), H - 1.3 + 1.25 * math.sin(t)).translation for t in (t0, t1)], .13, MATS["concmoss"])
        for z in (-5.25, 5.25)[:1 if abs(x) > 4 else 2]:
            box(at(x, z), (-.28, -.22, 0), (.28, .22, H - 1.2), MATS["concmoss"], .03)
    # bridge, rails
    G = at(2.1, (S0 + N0) / 2)
    box(G, (-.65, -1.95, .03), (.65, 1.95, .075), MATS["gridrust"], .005)
    for s in (-1, 1):
        box(G, (s * .65 - .035, -1.95, -.08), (s * .65 + .035, 1.95, .09), MATS["rust"], .006), K.rail([(2.1 + s * .65, .05, S0 + .15), (2.1 + s * .65, .05, N0 - .15)], mat="rust")
    K.rail([(-8.4, 0, S0 + .12), (-2.6, 0, S0 + .12)], mat="rust"), K.rail([(2.8, 0, S0 + .12), (8.4, 0, S0 + .12)], mat="rust"), K.rail([(-8.4, 0, N0 - .12), (1.4, 0, N0 - .12)], mat="rust"), K.rail([(4.8, 0, N0 - .12), (8.4, 0, N0 - .12)], mat="rust")
    tube([at(-2.6, S0 + .12, 1.02).translation, at(-1.9, S0 - .25, .5).translation, at(-1.4, S0 - .55, -.35).translation], .021, MATS["rust"])        # torn rail
    # pipes and the sluice
    for z, r, y in ((-5.0, .30, 3.0), (-5.05, .16, 2.35), (5.1, .20, 4.02)):
        pipe_run([(-8.4, y, z), (8.4, y, z)], r, "rust")
        for x in range(-7, 8, 3):
            cylinder(at(x, z, y) @ RY(90), r * 1.3, .07, MATS["rustpaint"], n=24)
    for x in (4.2, 5.6, 7.0):
        pipe_run([(x, 2.35, -5.05), (x, 1.15, -5.05), (x, 1.15, -4.6)], .11, "rustpaint"), cylinder(at(x, -4.6, 1.15) @ RX(90), .17, .05, MATS["rustpaint"], n=20)
        K.valve(at(x, -4.45, 1.15), .19 if x != 5.6 else .24, "enamelred" if x != 5.6 else "yellowline"), pipe_run([(x, 1.15, -5.05), (x, 0, -5.05)], .11, "rustpaint")
    quad(N @ T((14.1, -.03, 1.95)), 1.25, .50, "sg_sewer")
    # leaking drums with the company's name on them
    for x, z, t in ((-5.3, 4.55, 0), (-4.6, 4.75, 0), (-6.0, 4.75, 0), (-4.95, 4.05, 0), (-3.55, 3.7, 90), (-6.4, 3.75, 0), (-2.35, 2.55, 90)):
        A.drop("Barrel_01", x, z, rnd.uniform(0, 360), (t, 0), mat="rustgreen")
        if not t:
            quad(at(x, z - .285 + .57, .50, rnd.uniform(-22, 22)) @ T((0, .0, 0)), .30, .34, "sg_bio", bend=.03, seg=5) if z < 4.2 else None
    box(at(-5.4, 5.34, 2.05, 180), (-1.0, 0, -.30), (1.0, .02, .30), MATS["iron"]), quad(at(-5.4, 5.33, 2.05, 180), 1.9, .52, "sg_greenway"), A.mark(S @ T((10.4, -.02, 1.75)), "w_lied", 2.4, 3)
    flat(-3.3, 3.35, .006, 2.6, 1.8, "slimestain"), flat(-2.2, 2.2, .007, 1.7, 1.5, "slimestain", 40), quad(at(-2.0, S0 - .02, -.25, 0) @ RZ(180), 1.3, .75, "slimestain"), flat(-2.0, .2, -.612, 3.4, 2.2, "slimestain")
    glow = [lamp("POINT", at(-3.2, 3.0, .45).translation, 16, (.45, 1, .12), .3), lamp("POINT", at(-2.0, .2, -.3).translation, 26, (.4, 1, .15), .4), lamp("AREA", at(0, 0, 4.2).translation, 130, (.55, .75, .80), 7, aim=at(0, 0, 0).translation)]
    for o in glow:
        o.visible_glossy = False
    # who worked here last
    A.corpse("prone_hazmat", -.55, 3.1, -60, pool=.9), A.corpse("sit_worker", 3.7, 4.98, 180, pool=.9), A.mark(S @ T((4.75, -.03, 1.15)), "spatter1", 1.0), A.trace(.4, 2.6, "drag1", .7, 100, length=2.2), A.mark(N @ T((3.6, -.02, 1.3)), "hands", 1.1, 3), A.mark(N @ T((5.4, -.03, 1.9)), "w_down", 1.45, -2)
    M = at(-6.9, -.35, -.62)                                                       # something floated down
    body(M @ RZ(70) @ T((0, 0, -.12))), body(at(5.6, .15, -.74, 100)), put("trashbag", (4.4, -.9, -.70)), put("old_tyre", (-3.9, -1.25, -.68, 0)), put("plastic_crate_01", (6.7, -1.1, -.72, 30)), put("vintage_suitcase", at(3.6, .75, -.66, 20) @ RX(82), only="suitcase_01")
    put("metal_toolbox", (2.7, 4.7, 0, 30)), put("vintage_flashlight", (4.6, 4.2, 0, 200)), lamp("SPOT", at(4.5, 4.15, .10).translation, 90, (1, .85, .6), .03, aim=at(2.6, 3.0, .0).translation, angle=50, blend=.7), put("wooden_ladder", at(8.2, 3.4, 0, -90) @ RX(-8)), put("propane_tank", (7.9, 4.9)), put("tool_cart", (7.4, -4.6, 0, 88)), put("wooden_crate_01", (-7.9, 4.5, 0, 10)), put("metal_jerrycan", (-7.8, 3.7, 0, 60)), put("wooden_crate_02", (-7.4, -4.8, 0, 6))
    A.rubble(2.7, 3.1, .45, 1.0, mat="concmoss", wood=False), A.rubble(-1.4, -4.4, .4, .7, mat="mossbrick", wood=False), debris(0, 3.6, 0, 200, 3, "concmoss", .016), papers(1, 3.6, .001, 7, .7), A.shaft((2.7, H + .2, 3.0), (2.6, 0, 3.1), .5, .8, strength=.06)
    for x, z, w, h, r in ((-6.5, 2.7, 2.2, 1.4, 0), (4.6, 3.4, 2.6, 1.6, 20), (-3.6, -3.6, 3.0, 1.6, 0), (4.6, -3.4, 2.4, 1.3, 0)):
        flat(x, z, .003, w, h, "puddle", r)
    for i in range(16):                                                             # roots through the brick
        x = rnd.uniform(-8, 8)
        wire([(x, H, -5.3), (x + rnd.uniform(-.2, .2), H - .7, -5.22), (x + rnd.uniform(-.3, .3), H - rnd.uniform(.9, 2.0), -5.25)], rnd.uniform(.006, .014), "bark")
    for (x, z, y, a), e, on in (((-6.8, -5.36, 2.0, 0), 190, True), ((.6, -5.36, 2.0, 0), 190, True), ((6.4, -5.36, 2.55, 0), 0, False), ((-2.2, 5.36, 2.3, 180), 170, True), ((4.6, 5.36, 2.3, 180), 150, True)):
        K.caged_bulb(at(x, z, y, a) @ RX(90), e, on)
    K.beacon(N @ T((3.6, -.02, 2.62)) @ RX(90), 22), lamp("SPOT", at(2.7, 3.0, H + .4).translation, 260, (.5, .66, 1), .1, aim=at(2.6, 3.1, 0).translation, angle=75, blend=.7), lamp("POINT", at(-10.6, -.3, .9).translation, 260, (.35, .55, .9), .4), lamp("POINT", at(10.6, -.3, .9).translation, 220, (.35, .55, .9), .4)


# ---------------------------------------------------------------- Greenway sublevel 4
def tank(M, occupant=None, broken=False, light=1.0, label="01"):
    """Growth cylinder; M on the floor, label towards -y."""
    r, h0, h1 = .62, .62, 2.55
    lathe(M, [(.86, 0), (.86, .10), (.78, .14), (.78, .50), (.84, .54), (.84, .60), (r + .02, .62), (0, .62)], MATS["stainless"], 40), lathe(M @ T((0, 0, h1)), [(0, 0), (r + .02, 0), (.82, .03), (.82, .22), (.70, .30), (.45, .38), (0, .38)], MATS["stainless"], 40)
    for i in range(12):
        a = i * math.pi / 6
        box(M @ RZ(math.degrees(a)), (.775, -.05, .16), (.80, .05, .48), MATS["ironplate"], .008)
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2
        cylinder(M @ T((.70 * math.cos(a), .70 * math.sin(a), .6)), .022, 1.97, MATS["stainless"], n=12)
    for i in range(3):                                                               # hoses into the ceiling
        a = 1.2 + i * .6
        tube([M @ Vector((.3 * math.cos(a), .3 * math.sin(a), 2.9)), M @ Vector((.35 * math.cos(a), .5 * math.sin(a) + .1, 3.2)), M @ Vector((.5 * math.cos(a), .7, 3.5))], .05, MATS["rubber"])
    cylinder(M @ T((0, 0, .622)), .55, .02, MATS["tankglow" if light else "tubeoff"], n=36)
    n = 48
    v, f = [], []
    r_ = kit.random.Random(int(label))
    for i in range(n):
        a = 2 * math.pi * i / n
        top = h1 if not broken else h0 + .12 + abs(.55 * math.sin(a * 1.5 + .6)) + r_.uniform(0, .28)
        v += [(r * math.cos(a), r * math.sin(a), h0), (r * math.cos(a), r * math.sin(a), top)]
        f.append((2 * i, 2 * ((i + 1) % n), 2 * ((i + 1) % n) + 1, 2 * i + 1))
    kit.mesh("tank", v, f, M, MATS["tankglass"], True)
    quad(M @ T((0, -.80, .33)), .34, .20, "screen2" if broken else "screen0"), text(M @ T((-.50, -.72, .34)) @ RZ(-34), label, .16, MATS["yellowline"], depth=.002)
    if light:
        lamp("POINT", M @ Vector((0, 0, .95)), 34 * light, (.16, 1, .55), .30), lamp("POINT", M @ Vector((0, -.35, 2.30)), 22 * light, (.16, 1, .55), .20)
    if occupant:
        g = M.translation
        A.corpse(occupant, g.x, -g.y, 6 if label != "03" else -14, y=.78)
        for x, y in ((-.05, .2), (.08, .22), (.0, .1)):
            tube([M @ Vector((x, y, 2.5)), M @ Vector((x * 2.2, y - .08, 2.25)), M @ Vector((x * 1.2, .06, 2.0))], .012, MATS["rubber"])


def room_lab():
    K.materials()
    x0, z0, x1, z1, H = -7.4, -5.2, 7.4, 5.2, 3.5
    floor(x0, z0, x1, z1, "labfloor"), box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS["concgrey"])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 14.8, H, "panelwhite", None, base="stainless"), K.slab(S, 14.8, H, "panelwhite", None, gaps=[(8.4, 1.0, 2.1, "metal", "I. VOSS")], base="stainless")
    K.slab(W, 10.4, H, "panelwhite", None, gaps=[(3.4, 1.4, 2.3, "metal", "WATER")], base="stainless"), K.slab(E, 10.4, H, "panelwhite", None, gaps=[(7.0, 1.7, 2.3, "lift")], base="stainless")
    for F, L in ((N, 14.8), (S, 14.8), (W, 10.4), (E, 10.4)):                        # panel seams, hazard stripe
        for i in range(1, int(L / 1.2)):
            box(F, (i * 1.2 - .006, -.004, .12), (i * 1.2 + .006, .002, H), MATS["black"])
        box(F, (0, -.006, 2.42), (L, 0, 2.50), MATS["busstripe"])
    for z in (-3.9, -1.3, 1.3, 3.9):
        box(at(0, z), (-7.4, -.10, H - .20), (7.4, .10, H), MATS["ironplate"], .01)
    # five cylinders; number four opened from the inside
    for i, (x, occ) in enumerate(((-5.6, "float_man"), (-3.35, "float_subject"), (-1.1, None), (1.15, None), (3.4, "float_man"))):
        tank(at(x, -3.95), occ, i == 3, (1, 1.15, .35, .5, .8)[i], f"0{i + 1}")
    quad(N @ T((6.4, -.02, 3.02)), 2.6, .71, "sg_greenway")
    A.glass_bits(1.3, -2.5, 420, .62), flat(1.3, -2.3, .005, 3.6, 2.8, "slimestain"), flat(1.9, -1.0, .006, 2.4, 2.0, "slimestain", 40), A.trace(2.0, -.75, "drag1", .95, -28, length=2.6), A.trace(3.5, 1.3, "steps", .75, -36)
    # console island
    C = at(-.9, .55)
    box(C, (-1.7, -.42, 0), (1.7, .42, .78), MATS["stainless"], .015), box(C @ T((0, -.05, .78)) @ RX(12), (-1.72, -.45, 0), (1.72, .42, .06), MATS["ironplate"], .012)
    for i, n in enumerate(("screen1", "screen2", "screen0")):
        K.screen(C @ T((-1.1 + i * 1.1, -.02, .86)) @ RZ((8, 0, -8)[i]), n, .44, .33, 7, ((1, .5, .15), (1, .12, .08), (.25, 1, .65))[i])
        K.screen(C @ T((-1.1 + i * 1.1, .02, .86)) @ RZ(180), n, .44, .33, 5, ((1, .5, .15), (1, .12, .08), (.25, 1, .65))[i], body=False)
    for i in range(30):
        cylinder(C @ T((-1.55 + (i % 15) * .22, -.36 + (i // 15) * .06, .815 + (i // 15) * .012)), .012, .016, MATS[("redglow", "led", "white", "cyanled", "white")[i * 7 % 5]], n=10)
    A.corpse("slump_medic", -2.9, 1.05, 190, y=.02), put("metal_stool_01", (-2.9, 1.05), s=.58), A.drop("SchoolChair_01", .85, 1.65, 40, (88, 0)), papers(-1.2, 1.5, 0, 14, .7), papers(-.3, .5, .87, 4, .2)
    # wet bench on the east wall, autopsy table
    B = at(6.75, -2.1, 0, -90)
    box(B, (-1.6, -.36, .82), (1.6, .36, .87), MATS["stainless"], .006)
    for x in (-1.1, 0, 1.1):
        box(B, (x - .5, -.33, .08), (x + .5, .34, .82), MATS["panelwhite"], .008)
    put("industrial_microscope", B @ T((-1.15, .02, .87)), s=.95), put("chemistry_set", B @ T((.15, .06, .87)), only=("stand", "tube", "flask", "beaker", "burette", "content")), put("vintage_microscope", B @ T((1.2, -.02, .87)) @ RZ(20)), A.drop("clipboard", 6.6, -2.9, 30, (0, 0), .87), K.box(B @ T((0, .33, 1.7)), (-1.6, -.14, 0), (1.6, .03, .03), MATS["stainless"], .004)
    for i in range(15):
        lathe(B @ T((-1.45 + i * .205, .27, 1.73)), [(.035, 0), (.04, .02), (.04, .12), (.018, .15), (.018, .18), (0, .18)], MATS[("greenglass", "tankglass", "porcelain")[i % 3]], 16)
    U = at(4.3, 1.9, 0, 14)
    box(U, (-.42, -1.05, .84), (.42, 1.05, .89), MATS["stainless"], .02), box(U, (-.16, -.4, 0), (.16, .4, .84), MATS["stainless"], .03)
    for s in (-1, 1):
        box(U, (s * .42 - .015, -1.05, .86), (s * .42 + .015, 1.05, .93), MATS["stainless"], .008)
        for y in (-.55, .5):
            tube([U @ Vector((s * .42, y, .90)), U @ Vector((s * .52, y - .1, .70)), U @ Vector((s * .50, y - .16, .52))], .016, MATS["clothC"])
    flat(4.3, 1.9, .897, .75, 1.6, "blood", 14), flat(4.5, 2.4, .006, 1.6, 1.4, "blooddry", 40), put("tool_cart", (5.7, 2.55, 0, 70), s=.72), lathe(at(4.3, 1.9, 2.45) @ RX(180), [(0, 0), (.10, 0), (.34, .10), (.36, .16), (.33, .16), (.08, .05)], MATS["stainless"], 36), tube([at(4.3, 1.9, 2.45).translation, at(4.3, 1.9, H).translation], .022, MATS["stainless"]), cylinder(at(4.3, 1.9, 2.30), .20, .012, MATS["bulbcold"], n=28), lamp("SPOT", at(4.3, 1.9, 2.26).translation, 62, (.86, .95, 1), .14, aim=at(4.3, 1.9, 0).translation, angle=78, blend=.5)
    # server racks and cells on the west side
    for i, z in enumerate((-3.6, -2.7)):
        R = at(-7.0, z, 0, 90)
        box(R, (-.40, -.34, 0), (.40, .38, 2.05), MATS["black"], .012)
        for j in range(14):
            box(R, (-.36, -.352, .14 + j * .134), (.36, -.335, .245 + j * .134), MATS["ironplate"], .004)
            for k in range(rnd.randrange(1, 5)):
                box(R, (-.30 + k * .055, -.358, .18 + j * .134), (-.28 + k * .055, -.35, .20 + j * .134), MATS[rnd.choice(("led", "tankglow", "redglow", "black"))])
    for x in (-6.3, -5.0, -3.7):                                                      # holding cells along the south-west wall
        G = at(x, 4.55, 0, 180)
        box(G, (-.62, -.62, 0), (-.56, .62, 2.4), MATS["ironplate"], .008), box(G, (.56, -.62, 0), (.62, .62, 2.4), MATS["ironplate"], .008), box(G, (-.62, -.62, 2.32), (.62, .62, 2.4), MATS["ironplate"], .008)
        quad(G @ T((0, -.62, 1.2)), 1.12, 2.3, "dirtyglass"), text(G @ T((0, -.64, 2.36)), f"S-{int(-x * 10)}", .07, MATS["yellowline"], depth=.001)
    A.mark(at(-5.0, 3.90, 1.35, 180), "hands", .9, 4), A.mark(at(-3.7, 3.90, 1.55, 180), "w_let", .95, -3), A.corpse("curl_patient", -5.0, 4.55, 80), A.corpse("sit_man", -6.3, 5.0, 180)
    A.corpse("prone_hazmat", 2.95, .15, 118, pool=1.2), A.corpse("sit_hazmat", 7.02, 4.35, -92, pool=.8), A.mark(E @ T((9.55, -.02, 1.2)), "spatter1", 1.0), A.bullets(E, 5.2, 1.6, 16, .5, .4), A.casings(4.3, .2, 46, .7), A.mark(E @ T((7.0, .02, 1.3)), "hands", 1.2, 2), A.bullets(N, 9.4, 1.8, 10, .5, .4), quad(S @ T((5.4, -.01, 1.75)), .95, 1.08, "sg_bio")
    A.body_bag(6.4, .75, 12), A.drop("plastic_jerrycan", 5.9, -.6, 40, (90, 0)), A.drop("tool_cart", -5.4, 1.6, 30, (0, 88), s=.8), papers(-5.2, .6, 0, 9, .6), A.glass_bits(-5.3, 1.2, 80, .35), debris(0, 2, 0, 200, 3.2, "ceil", .013), A.rubble(-3.6, 2.4, .35, .5, mat="ceil", wood=False)
    flat(-3.6, -1.9, .003, 3.0, 1.8, "puddle"), flat(-.6, 3.2, .003, 3.2, 1.6, "puddle", 12), flat(5.6, -.2, .003, 1.8, 1.5, "puddle")
    # overhead: pipes and torn cable
    pipe_run([(-7.3, 3.2, -4.8), (7.3, 3.2, -4.8)], .09, "rustpaint"), pipe_run([(-7.3, 3.3, -2.9), (7.3, 3.3, -2.9)], .05, "enamelred")
    for x in (-1.6, -.4, 1.5, 2.6, 5.0):
        wire([(x, H, -.6), (x + .1, H - .5, -.5), (x + rnd.uniform(-.3, .3), H - rnd.uniform(.7, 1.5), -.45)], .009)
    for x, z, on, e in ((-4.6, .3, .55, 80), (.4, -.3, 0, 0), (5.4, -2.2, .7, 60), (-1.5, 4.0, .25, 60)):
        K.tube_light(at(x, z, H - .2), 1.3, on, (.75, .92, 1.0), energy=e, loose=22 if on == 0 else 0)
    for F, x, e in ((E, 7.0, 45), (W, 5.4, 30), (S, 9.0, 34)):
        K.beacon(F @ T((x, -.02, 2.78)) @ RX(90), e)


I.ROOMS.update(subway=room_subway, train=room_train, sewer=room_sewer, lab=room_lab)
I.WEATHER.update(subway=dict(dust=.45, grime=.8, fade=.32), train=dict(dust=.4, grime=.75, fade=.25), sewer=dict(dust=.1, grime=.9, fade=.2), lab=dict(dust=.3, grime=.6, fade=.2))
