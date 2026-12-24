"""Deeper sets: St. Agnes upstairs and below (ward C, dispensary, morgue, theatre), the service tunnel, the settling basin and Pier 3."""
import math

import aftermath as A
import interiors as I
import kit
import sets as K
from interiors import RX, RY, at, debris, flat, floor, lathe, papers, pipe_run, put, quad, tube, wall_frame, wire
from kit import MATS, RZ, T, box, cylinder, lamp, plain, rnd, text
from mathutils import Matrix, Vector
from rooms_city import body
from rooms_civic import extras, street_extras

I.CAMERAS.update({
    "ward1": ((6.1, 2.62, 3.0), (-1.9, 0.55, -0.6), 21), "ward2": ((-6.1, 2.62, 3.0), (1.9, 0.55, -0.6), 21), "ward3": ((6.1, 2.62, -2.9), (-1.8, 0.40, 0.9), 21),
    "pharm1": ((2.75, 2.65, 2.35), (-1.0, 0.72, -0.85), 20), "morgue1": ((3.25, 2.70, 2.75), (-1.1, 0.55, -0.8), 20), "morgue2": ((-3.3, 2.70, 2.75), (1.1, 0.50, -0.7), 20), "pharm2": ((-2.75, 2.65, 2.35), (1.0, 0.65, -0.8), 20),
    "theatre1": ((5.0, 3.7, 4.2), (-1.1, 0.55, -0.9), 21), "theatre2": ((-5.0, 3.7, 4.2), (1.1, 0.55, -0.9), 21),
    "tunnel1": ((6.7, 2.05, 0.35), (-1.5, 0.62, -0.15), 21), "tunnel2": ((-7.9, 2.05, 0.35), (0.6, 0.55, 0.05), 21),
    "basin1": ((7.6, 4.3, 5.1), (-1.6, 0.0, -1.0), 22), "basin2": ((-7.6, 4.3, 5.1), (1.6, 0.0, -1.0), 22),
    "pier1": ((8.6, 4.2, 5.0), (-2.4, 0.7, -1.6), 23), "pier2": ((-8.6, 3.9, 4.8), (2.6, 0.7, -1.7), 23),
})
GLASSY = ((.30, .12, .02), (.05, .14, .06), (.42, .42, .38), (.06, .10, .20), (.34, .28, .16))


def bottles(M, w, n, h=.16):
    for i in range(n):
        x = -w / 2 + (i + .5) * w / n + rnd.uniform(-.01, .01)
        r, k = rnd.uniform(.018, .036), rnd.uniform(.55, 1) * h
        if rnd.random() < .16:
            continue
        lathe(M @ T((x, rnd.uniform(-.05, .05), 0)) @ (RX(90) @ T((0, r, 0)) if rnd.random() < .10 else Matrix()), [(0, 0), (r, 0), (r, k * .7), (r * .45, k * .82), (r * .45, k), (0, k)], MATS[f"vial{rnd.randrange(5)}"], 12)


def ward_extras():
    extras()
    for i, c in enumerate(GLASSY):
        plain(f"vial{i}", c, .12, coat=.8)
    plain("serum", (.10, .75, .55), .2, emit=1.6), plain("oxygen", (.03, .16, .07), .35, .3, coat=.4), plain("gown", (.10, .22, .20), .9)


def oxygen(x, z, a=0, lying=False):
    M = at(x, z, .12 if lying else 0, a) @ (RX(90) if lying else Matrix())
    lathe(M, [(0, 0), (.115, 0), (.115, 1.12), (.09, 1.22), (.035, 1.28), (.035, 1.34), (0, 1.34)], MATS["oxygen"], 24), cylinder(M @ T((0, 0, 1.30)) @ RX(90), .03, .12, MATS["oldbrass"], n=12), cylinder(M @ T((0, 0, .98)), .118, .10, MATS["white"], n=24)


# ---------------------------------------------------------------- ward C: locked from the corridor side
def room_ward():
    ward_extras()
    x0, z0, x1, z1, H = -6.8, -3.4, 6.8, 3.4, 3.0
    floor(x0, z0, x1, z1, "lino"), K.tile_ceiling(x0, z0, x1, z1, H, .12, .0)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 13.6, H, "tilewhite", "paintgreen", 1.35, band="enamel"), K.slab(S, 13.6, H, "tilewhite", "paintgreen", 1.35, band="enamel")
    K.slab(W, 6.8, H, "tilewhite", "paintgreen", 1.35, [(3.4, 1.7, 2.2, "swing", "rustpaint", False, 16)], band="enamel"), K.slab(E, 6.8, H, "tilewhite", "paintgreen", 1.35, [(4.6, 1.0, 2.1, "metal", "LABORATORY")], band="enamel")
    quad(N @ T((8.2, -.03, 1.75)), 1.5, .75, "sg_ward") if False else A.mark(N @ T((7.6, -.03, 1.45)), "hands", 1.3, 4), A.mark(N @ T((5.7, -.03, 1.9)), "w_quiet", 1.35, -4)
    # beds in rows; everyone was tied down
    for i, x in enumerate((-5.4, -3.3, -1.5)):
        A.hospital_bed(at(x, -2.2, 0, rnd.uniform(-4, 4)), bare=i == 1), A.iv_stand(x + .62, -2.9, i * 40), box(N @ T((x + 6.8, -.03, 1.55)), (-.45, -.03, -.10), (.45, 0, .10), MATS["stainless"], .01)
        A.curtain_rail(x + .98, -3.35, x + .98, -1.2, 2.1, "linen", ((0, .5), (0, .95), (.45, 1))[i])
    A.corpse("supine_patient", -5.4, -2.22, 180, y=.60), body(at(-1.5, -2.2, .60, 2)), A.mark(N @ T((3.5, -.03, 1.3)), "tally", .8, 2), A.garment(-3.3, -2.0, "linen", 15, .48, 1.5)
    for x in (3.0, 4.9):
        A.hospital_bed(at(x, -2.2, 0, rnd.uniform(-5, 5)), bare=x > 4), A.iv_stand(x + .62, -2.9, 10)
    A.curtain_rail(3.95, -3.35, 3.95, -1.2, 2.1, "linen", (.1, .75)), A.corpse("curl_patient", 3.0, -2.2, 170, y=.60)
    for i, x in enumerate((-4.6, -2.3)):
        A.hospital_bed(at(x, 2.25, 0, 180 + rnd.uniform(-6, 6)), bare=i == 0)
    A.corpse("supine_hazmat", -2.3, 2.25, 0, y=.60), A.hospital_bed(at(1.0, 2.0, .47, 90) @ RY(84) @ T((0, 0, -.5)), bare=True), A.trace(.2, .9, "drag0", .8, 85, length=3.0), A.trace(3.6, .3, "drag1", .8, 100, length=2.6), A.trace(-3.2, .3, "claws", .8, 80), A.trace(.8, -1.9, "handdrag", .5, 180)
    # nurses' corner: chart rack, monitors, a lullaby box
    D = at(4.2, 2.3, 0, 180)
    box(D, (-1.4, -.35, 0), (1.4, .35, 1.02), MATS["panelwhite"], .01), box(D, (-1.45, -.42, 1.02), (1.45, .42, 1.06), MATS["stainless"], .008)
    K.screen(D @ T((.8, .12, 1.06)) @ RZ(190), "screen0", .30, .23, 3), K.screen(D @ T((.35, .14, 1.06)) @ RZ(175), "static", .30, .23, 2), papers(4.4, 2.3, 1.065, 12, .24), put("clipboard", D @ T((-.8, -.1, 1.06)) @ RZ(18)), put("cassette_player", D @ T((-.35, .05, 1.06)) @ RZ(-12)), put("medical_tape", D @ T((-1.1, .1, 1.06)))
    A.corpse("sit_medic", 2.4, 2.55, 262, pool=1.0), A.picture(S @ T((3.1, -.03, 1.75)), "sg_floors", .55, -2, 0), A.picture(S @ T((4.0, -.03, 1.7)), "photo2", .2, 5, 0), A.picture(S @ T((2.0, -.03, 1.75)), "calendar", .42, 0, 0)
    A.corpse("prone_woman", -.4, -.1, 70, pool=1.2), A.corpse("prone_medic", -5.0, .6, 100, pool=1.0), put("wheelchair_01", (5.6, .1, 0, -70)), A.drop("tool_cart", 1.9, -.6, 40, (0, 88), s=.8), oxygen(6.4, -2.9), oxygen(6.1, -3.0), oxygen(1.6, -1.2, 70, True)
    # restraints and gowns
    for x, z in ((-5.4, -2.2), (3.0, -2.2), (-2.3, 2.25)):
        for y in (-.25, .45):
            tube([at(x - .45, z + y, .62).translation, at(x - .23, z + y, .86).translation, at(x + .23, z + y, .86).translation, at(x + .45, z + y, .62).translation], .016, MATS["clothC"])
    for x, z in ((-4.2, .9), (.6, 1.1), (2.8, -.4)):
        A.garment(x, z, "linen", rnd.uniform(0, 360), 0, 1.4)
    papers(1, .2, .002, 22, 2.0), A.glass_bits(-1, -.6, 120, .7), A.glass_bits(4, .8, 90, .5), A.rubble(-1.2, .8, .35, .5, mat="ceil", wood=False), debris(0, .4, 0, 220, 2.4, "ceil", .014), flat(-3.0, .7, .004, 2.2, 1.3, "puddle"), flat(4.6, .6, .004, 1.8, 1.2, "puddle", 20), flat(-.3, -.2, .006, 1.4, 1.1, "blood")
    for _ in range(8):
        A.shoe(rnd.uniform(-5, 5), rnd.uniform(-.8, 1.4), side=rnd.random() < .5)
    K.tube_light(at(-4.8, .3, H), 1.2, .8), K.tube_light(at(-1.6, .3, H), 1.2, 0, loose=30), K.tube_light(at(1.4, .3, H), 1.2, .9), K.tube_light(at(4.6, .3, H), 1.2, .55), K.beacon(N @ T((9.0, -.02, 2.45)) @ RX(90), 28), lamp("POINT", at(4.2, 1.6, 1.5).translation, 10, (.5, 1, .8), .15), lamp("AREA", at(-6.4, 2.6, 2.4).translation, 60, (.48, .65, 1), 1.5, aim=at(-2, 0, 0).translation)


# ---------------------------------------------------------------- dispensary: where the counter-agent was mixed by hand
def room_pharm():
    ward_extras()
    x0, z0, x1, z1, H = -3.1, -2.6, 3.1, 2.6, 2.9
    floor(x0, z0, x1, z1, "tiledirty"), K.tile_ceiling(x0, z0, x1, z1, H, .06, .0)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 6.2, H, "tilewhite", "paintcream", 1.35, band="enamel"), K.slab(S, 6.2, H, "tilewhite", "paintcream", 1.35, [(1.0, 1.0, 2.1, "metal", "MIXING")], band="enamel"), K.slab(W, 5.2, H, "tilewhite", "paintcream", 1.35, [(1.2, 1.0, 2.1, "metal", "STAIRS")], band="enamel"), K.slab(E, 5.2, H, "tilewhite", "paintcream", 1.35, band="enamel")
    # two walls of drugs, looted from the bottom up
    for F, L, a in ((N, 3.9, .15), (E, 3.4, .1)):
        for z in (.10, .52, .94, 1.36, 1.78, 2.20):
            box(F, (a, -.34, z), (a + L, 0, z + .03), MATS["panelwhite"], .004)
            for k in range(int(L / .65)):
                bottles(F @ T((a + .34 + k * .65, -.19, z + .03)), .58, 7 if z > .9 else 3, .24)
        for x in (a, a + L / 2, a + L):
            box(F, (x - .015, -.34, 0), (x + .015, 0, 2.3), MATS["panelwhite"], .004)
    quad(N @ T((2.1, -.35, 2.48)), 1.5, .40, "sg_pharmacy")
    # the bench: burettes, centrifuge, three measured flasks under a hood
    D = at(.1, -.35)
    box(D, (-1.25, -.42, .0), (1.25, .42, .88), MATS["panelwhite"], .01), box(D, (-1.32, -.48, .88), (1.32, .48, .93), MATS["stainless"], .01)
    put("chemistry_set", D @ T((-.75, .05, .93)), s=.9), put("bunsen_burner", D @ T((-.22, .1, .93))), put("vintage_microscope", D @ T((1.02, .08, .93)) @ RZ(150))
    for i, (x, r, h) in enumerate(((.18, .070, .30), (.42, .055, .24), (.62, .042, .18))):
        G = D @ T((x, -.12, .93))
        lathe(G, [(0, .004), (r, .004), (r, h), (r * 1.08, h + .01)], MATS["tankglass"], 24), cylinder(G, r * .94, h * (.72, .35, .12)[i], MATS["serum"], n=20), text(G @ T((0, -r - .01, h * .5)), "ABC"[i], .06, MATS["ink"], depth=.001)
    papers(-.1, -.4, .935, 6, .2), lamp("POINT", D @ Vector((.42, -.35, 1.25)), 5, (.3, 1, .75), .08), I.bankers_lamp(D @ T((-1.05, .25, .93)))
    # cold cabinet still humming
    C = E @ T((4.45, -.02, 0))
    box(C, (-.45, -.62, 0), (.45, 0, 1.95), MATS["panelwhite"], .02), box(C, (-.40, -.63, .12), (.40, -.60, 1.85), MATS["tankglass"], .01), box(C, (-.38, -.55, .15), (.38, -.05, 1.82), MATS["hole"]), lamp("AREA", C @ Vector((0, -.35, 1.75)), 9, (.6, .85, 1), .4, aim=C @ Vector((0, -.9, .4)))
    A.corpse("sit_medic", -1.75, 2.2, 176, pool=1.0), A.mark(S @ T((4.85, -.03, 1.1)), "spatter1", .9), A.mark(S @ T((2.6, -.03, 1.8)), "w_forgive", 1.4, 3), put("industrial_storage_cart", (-.6, 2.15, 0, 0), s=.8), put("cardboard_box_01", (.9, 2.2, 0, 10)), put("cardboard_box_01", (.95, 2.18, .30, 40), s=.8), put("medical_box", (1.35, 1.9, 0, 30), s=.8), oxygen(-2.8, 2.3)
    papers(-.8, .9, .002, 16, .8), A.glass_bits(-.6, .8, 200, .6), A.glass_bits(1.4, .6, 120, .4), debris(0, .6, 0, 90, 1.2, "ceil", .013), flat(-.4, 1.0, .004, 1.6, 1.1, "puddle"), flat(1.6, .8, .005, .9, .7, "slimestain"), A.trace(-1.6, .5, "steps", .5, 200), A.garment(.5, 1.3, "linen", s=1.4), A.trace(-2.0, .2, "drag1", .6, 170, length=1.8)
    K.tube_light(at(-.4, -.2, H), 1.2, .8), K.tube_light(at(1.6, 1.9, H), 1.2, .25), lamp("AREA", at(-2.6, 2.2, 2.6).translation, 40, (.55, .7, 1), 1, aim=at(0, 0, 0).translation)


# ---------------------------------------------------------------- morgue
def room_morgue():
    ward_extras()
    x0, z0, x1, z1, H = -3.8, -3.1, 3.8, 3.1, 2.9
    floor(x0, z0, x1, z1, "tiledirty"), A.torn_ceiling(x0, z0, x1, z1, H, "concmoss", [(-1.4, .6, .5, .35)])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 7.6, H, "tilesq", None), K.slab(S, 7.6, H, "tilesq", "paintgreen", 1.8, band="enamel"), K.slab(E, 6.2, H, "tilesq", "paintgreen", 1.8, [(3.9, .95, 2.05, "metal", "COLD STORE")], band="enamel"), K.slab(W, 6.2, H, "tilesq", "paintgreen", 1.8, [(1.6, 1.3, 2.2, "swing", "rustpaint")], band="enamel")
    # cold drawers, 6 x 3; some were opened from the inside
    B = N @ T((1.0, -.05, .12))
    box(B, (-.06, -.02, -.12), (5.70, .05, 2.42), MATS["stainless"], .01)
    ajar = {(1, 1): .55, (4, 0): 1.75, (5, 2): .25}
    for c in range(6):
        for r in range(3):
            M = B @ T((c * .94 + .47, 0, r * .78))
            d = ajar.get((c, r), 0)
            if d:
                box(M, (-.42, -.03, .04), (.42, .03, .72), MATS["hole"]), box(M, (-.36, -d, .12), (.36, 0, .15), MATS["stainless"], .005), box(M, (-.36, -d, .12), (-.34, 0, .24), MATS["stainless"]), box(M, (.34, -d, .12), (.36, 0, .24), MATS["stainless"])
                G = M @ T((-.42, -.03, 0)) @ RZ(-112)
            else:
                G = M @ T((-.42, -.03, 0))
            box(G, (0, -.05, .04), (.84, 0, .72), MATS["stainless"], .012), box(G, (.66, -.085, .32), (.74, -.05, .46), MATS["chrome"], .01), box(G, (.10, -.055, .50), (.30, -.05, .60), MATS["white"]), text(G @ T((.20, -.058, .55)), "SEPT 31" if (c, r) == (4, 1) else f"SEPT {11 + r * 6 + c}", .05, MATS["ink"], depth=.001)
    body(at(1.44, -2.28, .30, 0)), A.mark(B @ T((1.41, -.08, 1.2)), "handdrag", .30, 8), A.mark(B @ T((3.2, -.075, 1.3)), "hands", 1.0, -6)
    # two slabs with gutters
    for x, a in ((-1.3, 4), (1.5, -3)):
        F = at(x, .1, 0, a)
        cylinder(F, .16, .80, MATS["tilesq"], .13, 20), box(F, (-.42, -1.05, .80), (.42, 1.05, .86), MATS["stainless"], .02)
        for u, v, p, q in ((-.42, -1.05, -.39, 1.05), (.39, -1.05, .42, 1.05), (-.42, 1.02, .42, 1.05), (-.42, -1.05, .42, -1.02)):
            box(F, (u, v, .86), (p, q, .90), MATS["stainless"])
    body(at(-1.3, .05, .88, 4)), A.garment(1.5, .3, "linen", 0, .87, 1.6), A.trace(1.5, 1.7, "drag0", .8, 175, length=2.0), flat(1.5, .1, .868, .7, .9, "blood"), put("tool_cart", (3.35, -.75, 0, 88), s=.8), A.iv_stand(.35, -1.2, 20)
    for i, (x, z, a) in enumerate(((-3.1, 2.2, 90), (-3.0, 2.75, 86), (-.4, 2.65, 92), (1.7, 2.7, 84))):
        A.body_bag(x + (.6 if i < 2 else 0), z, a, .24 if i == 1 else 0)
    A.corpse("sit_worker", 3.4, 2.4, 250, pool=.8), A.mark(E @ T((5.0, -.03, 1.2)), "spatter2", .9), A.mark(S @ T((2.6, -.03, 2.0)), "w_notsleep", 1.6, -2), quad(E @ T((1.4, -.03, 2.1)), 1.1, .38, "sg_morgue"), A.picture(E @ T((2.7, -.03, 1.6)), "doc1", .24, 3, 0), A.picture(E @ T((3.0, -.03, 1.55)), "doc3", .24, -5, 0), put("metal_office_desk", (3.35, -1.9, 0, -90), s=.85), papers(3.3, -1.9, .68, 6, .16), put("bleach_bottle", (3.3, -1.5, .66))
    lathe(at(0, .8, .003), [(0, .004), (.13, .004), (.14, 0)], MATS["iron"], 24)
    for x, z, w, h in ((0, .9, 2.8, 1.6), (-1.6, .8, 1.4, 1.0)):
        flat(x, z, .004, w, h, "puddle")
    papers(.4, 1.2, .003, 8, .8), A.rubble(-1.4, .9, .3, .5, mat="concmoss", wood=False), A.glass_bits(2.4, 1.2, 80, .4), pipe_run([(-3.7, 2.65, -2.9), (3.7, 2.65, -2.9)], .07, "rust"), pipe_run([(3.65, 2.5, -3.0), (3.65, 2.5, 3.0)], .05, "rust")
    K.tube_light(at(-1.3, .1, H), 1.2, .75), K.tube_light(at(1.5, .1, H), 1.2, .45), K.caged_bulb(W @ T((1.6, -.02, 2.5)) @ RX(90), 26, True), lamp("AREA", at(.6, -2.2, .7).translation, 14, (.55, .8, 1), .5, aim=at(.6, 0, .2).translation), lamp("AREA", at(3.4, 2.8, 2.7).translation, 26, (.5, .68, 1), 1.2, aim=at(0, 0, 0).translation)


# ---------------------------------------------------------------- operating theatre: matron's arena
def room_theatre():
    ward_extras()
    x0, z0, x1, z1, H = -5.6, -4.6, 5.6, 4.6, 4.4
    floor(x0, z0, x1, z1, "bluetile"), box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS["paintgreen"])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    for F, L, g in ((N, 11.2, ()), (S, 11.2, [(5.6, 1.9, 2.25, "swing", "rustpaint")]), (W, 9.2, ()), (E, 9.2, [(8.0, 1.0, 2.1, "metal", "DIRECTOR")])):
        K.slab(F, L, H, "tilesq", "paintgreen", 2.35, g, band="enamel")
    # gallery window: rows of students' chairs behind filthy glass
    box(N, (1.6, -.04, 2.55), (9.6, .02, 4.0), MATS["hole"]), box(N, (1.6, -.05, 2.55), (9.6, -.045, 4.0), MATS["dirtyglass"])
    for x in (1.6, 3.6, 5.6, 7.6, 9.6):
        box(N, (x - .04, -.10, 2.50), (x + .04, 0, 4.05), MATS["rustpaint"], .005)
    box(N, (1.5, -.12, 2.46), (9.7, 0, 2.56), MATS["rustpaint"], .008), box(N, (1.5, -.12, 3.98), (9.7, 0, 4.08), MATS["rustpaint"], .008), A.mark(N @ T((4.6, -.07, 3.2)), "hands", 1.4, 4), A.mark(N @ T((7.0, -.07, 3.15)), "handdrag", .5, -6)
    # table and the great lamp
    F = at(0, -.6, 0, 12)
    cylinder(F, .30, .10, MATS["stainless"], n=28), cylinder(F, .13, .82, MATS["stainless"], n=20), box(F, (-.34, -.95, .82), (.34, .95, .92), MATS["seatblue"], .04)
    for s in (-1, 1):
        box(F @ RZ(s * 6), (s * .62 - .30, .25, .84), (s * .62 + .30, .40, .89), MATS["seatblue"], .02), tube([F @ Vector((s * .75, .33, .89)), F @ Vector((s * .75, .33, .98))], .05, MATS["clothC"])
    flat(0, -.45, .925, .55, 1.0, "blooddry", 12), flat(.3, -.2, .005, 1.7, 1.3, "blooddry", 30), flat(-.35, .55, .006, .8, .6, "blooddry", 70), A.trace(1.6, 1.0, "drag0", .9, 140, length=2.8), A.trace(-1.8, 1.0, "drag1", .85, 215, length=2.8), A.trace(-.6, 2.4, "claws", 1.0, 190)
    L = at(0, -.6, 2.7, 12) @ RX(9)
    tube([at(0, -.6, H).translation, L @ Vector((0, 0, .25))], .045, MATS["stainless"]), lathe(L, [(0, .25), (.25, .24), (.72, .06), (.74, 0), (.70, .0), (0, .10)], MATS["stainless"], 40)
    for i in range(7):
        a = i * math.tau / 6
        r = 0 if i == 6 else .44
        cylinder(L @ T((r * math.cos(a), r * math.sin(a), -.012 + (.05 if r == 0 else .0))), .13, .02, MATS["tubelight" if i not in (1, 4) else "tubeoff"], n=22)
    lamp("SPOT", at(0, -.6, 2.62).translation, 1300, (.90, 1, .93), .35, aim=at(0, -.5, 0).translation, angle=112, blend=.8)
    # instruments and anaesthesia; the oxygen cylinders are live objects in the game
    put("tool_cart", (-1.5, -2.6, 0, 20), s=.9), A.drop("tool_cart", 2.0, 1.9, 60, (0, 88), s=.9), put("industrial_storage_cart", (3.9, -3.9, 0, 0), s=.9), K.screen(at(1.4, -2.5, 1.05, -14), "screen0", .34, .26, 5), box(at(1.4, -2.45), (-.24, -.24, 0), (.24, .24, 1.05), MATS["stainless"], .01)
    for x, z, a in ((-4.9, -1.2, 92), (4.95, -.9, -88)):
        B = at(x, z, 0, a)
        box(B, (-.9, -.25, 0), (.9, .25, .92), MATS["stainless"], .01), lathe(B @ T((-.4, 0, .925)), [(0, 0), (.19, 0), (.21, .03)], MATS["porcelain"], 24), lathe(B @ T((.4, 0, .925)), [(0, 0), (.19, 0), (.21, .03)], MATS["porcelain"], 24), tube([B @ Vector((0, .15, .92)), B @ Vector((0, .15, 1.25)), B @ Vector((0, -.08, 1.25))], .014, MATS["chrome"])
    A.corpse("prone_medic", -2.5, -.4, 40, pool=1.4), A.corpse("sit_medic", 5.2, .9, 268, pool=1.0), A.corpse("supine_medic", 1.9, -3.9, 70, pool=1.2), A.mark(E @ T((5.5, -.03, 1.3)), "spatter1", 1.1), A.mark(W @ T((3.2, -.03, 1.5)), "spatter0", 1.3), A.mark(W @ T((6.2, -.03, 1.75)), "w_theyhear", 1.9, -3), A.mark(E @ T((2.6, -.03, 1.6)), "handdrag", .5, -8)
    for x, z in ((-3.8, 1.4), (3.2, 2.6), (-.9, 3.0), (4.0, -2.0)):
        A.garment(x, z, "gown" if x < 0 else "linen", rnd.uniform(0, 360), 0, 1.4)
    papers(0, 1.2, .003, 12, 1.8), A.glass_bits(-1.4, -3.4, 200, .7), A.glass_bits(2.0, -3.6, 200, .7), debris(0, .6, 0, 160, 2.4, "concgrey", .014), flat(-2.4, 2.0, .004, 2.6, 1.6, "puddle"), flat(3.4, 1.0, .004, 1.8, 1.4, "puddle", 40), A.mark(S @ T((3.3, -.03, 1.7)), "w_let", 1.4, 2), quad(S @ T((5.6, -.03, 2.75)), 1.7, .43, "sg_theatre")
    K.tube_light(at(-3.8, 2.4, H), 1.2, .6), K.tube_light(at(3.8, 2.4, H), 1.2, .8), K.tube_light(at(-3.6, -3.0, H), 1.2, .4), lamp("AREA", at(0, -4.2, 4.2).translation, 90, (1, .72, .45), 3, aim=at(0, -4.7, 2.0).translation), K.beacon(S @ T((7.3, -.02, 2.7)) @ RX(90), 40), lamp("AREA", at(0, 2.6, 4.3).translation, 420, (.62, .82, .95), 4, aim=at(0, 0, 0).translation)


# ---------------------------------------------------------------- service tunnel between the line and the waterworks
def room_tunnel():
    extras()
    x0, z0, x1, z1, H = -8.5, -1.7, 7.4, 1.5, 2.7
    floor(x0, z0, x1, z1, "sewerfloor"), box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS["concmoss"])
    N, S = at(x0, z0), at(x1, z1, 0, 180)
    W, E = at(x0, z1, 0, 90), at(x1, z0, 0, -90)
    K.slab(N, 15.9, H, "mossbrick", None, [(12.7, 1.2, 2.1, "metal", "PLATFORM 2")]), K.slab(S, 15.9, H, "mossbrick", None, [(2.5, 1.0, 2.05, "metal", "DISPATCH"), (8.4, 1.0, 2.05, "metal", "POWER")]), K.slab(W, 3.2, H, "concmoss", None, [(1.5, 1.2, 2.1, "metal", "CELLARS")]), K.slab(E, 3.2, H, "concmoss", None)
    for x in range(-8, 8, 2):
        box(at(x, 0), (-.10, -z1 + -.0, 2.45), (.10, -z0, H), MATS["concmoss"], .01), box(at(x, z0 + .08), (-.12, -.08, 0), (.12, .08, H), MATS["concmoss"], .015), box(at(x, z1 - .08), (-.12, -.08, 0), (.12, .08, H), MATS["concmoss"], .015)
    pipe_run([(-8.4, 2.36, -1.45), (7.3, 2.36, -1.45)], .10, "rust"), pipe_run([(-8.4, 1.85, -1.50), (3.1, 1.85, -1.50), (3.1, 2.62, -1.50)], .08, "rustpaint"), pipe_run([(-8.4, 1.62, -1.52), (2.8, 1.62, -1.52), (2.8, 2.62, -1.52)], .05, "copper")
    pipe_run([(-8.4, 2.25, 1.32), (7.3, 2.25, 1.32)], .10, "rustpaint"), pipe_run([(-8.4, .22, 1.36), (-1.75, .22, 1.36), (-1.75, -.1, 1.36)], .12, "rust"), pipe_run([(-.25, -.1, 1.36), (-.25, .22, 1.36), (4.05, .22, 1.36), (4.05, -.1, 1.36)], .12, "rust"), pipe_run([(5.75, -.1, 1.36), (5.75, .22, 1.36), (7.3, .22, 1.36)], .12, "rust")
    for i in range(6):
        wire([(-8.4, 2.36 - i * .028, 1.44), (-3 + i, 2.30 - i * .03, 1.43), (2, 2.36 - i * .03, 1.44), (7.3, 2.34 - i * .03, 1.44)], .010, "black")
    # narrow rail and a hand trolley that carried the wounded
    for z in (-.35, .35):
        box(at(0, z), (-8.4, -.03, 0), (7.3, .03, .05), MATS["rust"], .004)
    C = at(-3.0, 0)
    box(C, (-.95, -.50, .32), (.95, .50, .38), MATS["bench"], .01)
    for x in (-.7, .7):
        for y in (-.35, .35):
            cylinder(C @ T((x, y - .03, .19)) @ RX(-90), .15, .06, MATS["rust"], n=20)
    body(at(-3.0, 0, .38, 90)), A.garment(-2.3, .1, "linen", 0, .39, 1.0), put("vintage_oil_lamp", (-3.8, .25, .38, 0)), lamp("POINT", at(-3.8, .25, .62).translation, 26, (1, .55, .2), .04)
    A.corpse("sit_worker", 1.0, -1.38, 0, pool=.9), A.corpse("sit_hazmat", -5.8, 1.15, 180, pool=.8), A.corpse("prone_man", 3.2, .5, 80, pool=1.1), A.mark(N @ T((10.7, -.03, 1.15)), "w_water", 1.5, -3), A.mark(S @ T((12.0, -.03, 1.4)), "w_down", 1.3, 2), A.mark(N @ T((9.4, -.03, 1.1)), "spatter2", .9), A.trace(4.5, .2, "drag0", .8, 88, length=3.0), A.trace(-.3, .1, "handdrag", .5, 90)
    put("metal_toolbox", (1.8, -1.2, 0, 20)), put("wooden_crate_01", (-6.8, -1.2, 0, 8), s=.8), put("wooden_crate_02", (3.3, 1.15, 0, 4), s=.8), put("Barrel_01", (5.6, -1.2)), put("rubber_boots", (2.3, 1.1, 0, 60)), put("power_box_01", N @ T((6.6, 0, 1.4)), wall=True), quad(N @ T((7.5, -.03, 1.6)), .36, .43, "sg_volt"), put("wooden_ladder", at(-7.4, 1.2, 0, 180) @ RX(-10)), quad(N @ T((10.6, -.03, 1.95)), .9, .35, "sg_sewer")
    for x, w in ((-5, 2.4), (-.5, 3.0), (3.8, 2.6)):
        flat(x, rnd.uniform(-.4, .4), .004, w, 1.5, "puddle")
    papers(0, 0, .003, 10, 2.4), debris(0, 0, 0, 200, 2.6, "mossbrick", .016), A.rubble(-5.0, .9, .35, .6, mat="mossbrick", wood=False), put("street_rat", (.2, .9, 0, 130)), A.shoe(1.4, .3), A.shoe(-1.6, -.6, side=True), A.shoe(4.0, -.5)
    for x, e in ((-7.0, 150), (-3.0, 110), (1.0, 170), (5.0, 150)):
        K.caged_bulb(at(x, -.5, H - .01) @ RX(180), e, True)
    lamp("POINT", at(-7.8, .3, 1.8).translation, 12, (.5, .7, 1), .2), lamp("AREA", at(7.0, .6, 2.5).translation, 45, (.5, .7, 1), .8, aim=at(2, 0, 0).translation), A.shaft((-.8, H, .2), (-.8, 0, .2), .3, .5, strength=.05), lamp("SPOT", at(-.8, .2, H - .02).translation, 60, (.5, .66, 1), .08, aim=at(-.8, .2, 0).translation, angle=60, blend=.7)


# ---------------------------------------------------------------- settling basin: something large has been eating what comes down
def room_basin():
    extras()
    x0, z0, x1, z1, H = -8.6, -5.6, 8.6, 5.6, 6.2
    px, pn, ps = 4.8, -2.4, 2.0                                               # pool half-width and z edges
    M = MATS["sewerfloor"]
    for a, b, c, d in ((x0, z0, x1, pn), (x0, ps, x1, z1), (x0, pn, -px, ps), (px, pn, x1, ps)):
        box(at(0, 0), (a, -d, -2.4), (c, -b, 0), M, .015)
    box(at(0, 0), (-px - .02, -ps - .02, -1.5), (px + .02, -pn + .02, -.55), MATS["watersewer"])
    for z in (pn, ps):
        box(at(0, z), (-px - .1, -.10, -.10), (px + .1, .10, .05), MATS["yellowline"], .01), box(at(0, z), (-px, -.02, -.72), (px, .02, -.48), MATS["slime"])
    for x in (-px, px):
        box(at(x, (pn + ps) / 2), (-.10, -2.2, -.10), (.10, 2.2, .05), MATS["yellowline"], .01), box(at(x, (pn + ps) / 2), (-.02, -2.2, -.72), (.02, 2.2, -.48), MATS["slime"])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 17.2, H, "tilesq", "mossbrick", 1.6, [(2.6, 1.3, 2.2, "metal", "LIFT")]), K.slab(S, 17.2, H, "mossbrick", None), K.slab(W, 11.2, H, "mossbrick", None), K.slab(E, 11.2, H, "mossbrick", None, [(7.6, 1.3, 2.2, "metal", "CH. 3")])
    box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS["concmoss"])
    for x in (-5.6, 0, 5.6):
        box(at(x, 0), (-.16, -z1, H - .5), (.16, -z0, H), MATS["rust"], .01)
        for z in (z0 + .2, z1 - .2):
            box(at(x, z), (-.3, -.2, 0), (.3, .2, H - .4), MATS["concmoss"], .03)
    # intake pipes over the pool, one torn open
    for x, r in ((-2.6, .55), (2.2, .55)):
        pipe_run([(x, 2.6, z0 + .1), (x, 2.6, -3.4)], r, "rust"), cylinder(at(x, -3.35, 2.6) @ RX(90), r * 1.15, .16, MATS["rustpaint"], n=30), cylinder(at(x, -3.19, 2.6) @ RX(90), r * .86, .02, MATS["hole"], n=30), quad(at(x, -3.3, 1.35), .8, 2.3, "slimestain")
    pipe_run([(-8.4, 4.6, -5.1), (8.4, 4.6, -5.1)], .26, "rustpaint"), pipe_run([(-8.4, 5.2, 5.2), (8.4, 5.2, 5.2)], .2, "rust")
    # switchgear: cables hang from the board straight into the water
    B = N @ T((8.6, -.02, 0))
    box(B, (-1.6, -.42, 0), (1.6, 0, 2.25), MATS["ironplate"], .012)
    for i in range(4):
        G = B @ T((-1.2 + i * .8, -.43, 0))
        box(G, (-.36, -.015, .12), (.36, 0, 2.12), MATS["rustgreen"], .006), lathe(G @ T((0, -.02, 1.75)) @ RX(90), [(0, 0), (.10, 0), (.11, .025), (0, .025)], MATS["white"], 20), box(G, (-.05, -.03, 1.05), (.05, -.01, 1.25), MATS["redglow" if i == 1 else "black"], .003)
    tube([B @ Vector((1.2, -.45, 1.10)), B @ Vector((1.2, -.75, 1.42))], .025, MATS["enamelred"]), quad(B @ T((-.4, -.45, 1.45)), .36, .43, "sg_volt"), lamp("POINT", B @ Vector((-.4, -.7, 1.2)), 8, (1, .1, .05), .06)
    for x in (-.6, .1, .7):
        wire([(x, 2.0, -5.1), (x + .1, 1.0, -4.2), (x - .1, .06, -3.4), (x, .08, -2.5), (x + .06, -.7, -2.15)], .024, "rubber")
    quad(N @ T((12.6, -.03, 2.3)), 1.8, .47, "sg_basin"), A.mark(N @ T((5.2, -.03, 2.4)), "w_water", 2.2, 3), A.mark(S @ T((9.4, -.03, 1.9)), "w_nohelp", 2.0, -3)
    # rails, mostly gone
    K.rail([(-4.7, 0, ps + .15), (-1.9, 0, ps + .15)], mat="rust"), K.rail([(2.6, 0, pn - .15), (4.7, 0, pn - .15)], mat="rust"), K.rail([(-px - .15, 0, pn), (-px - .15, 0, -.4)], mat="rust"), tube([at(-1.9, ps + .15, 1.0).translation, at(-1.1, ps - .1, .4).translation, at(-.7, ps - .5, -.5).translation], .021, MATS["rust"])
    # leftovers of whatever feeds here
    for k, x, z, a in (("float_man", -1.6, .4, 30), ("float_man", 2.4, -.9, 200)):
        A.corpse(k, x, z, a, y=-.78)
    A.corpse("prone_hazmat", -6.4, 3.3, 60, pool=1.2), A.corpse("sit_worker", 7.9, 3.4, 268, pool=1.0), A.corpse("prone_worker", 3.4, 3.5, 110, pool=1.3), A.trace(1.6, 2.9, "drag0", .95, 90, length=3.0), A.trace(-3.4, 3.0, "drag1", .9, 60, length=2.4), A.trace(5.9, -.3, "drag0", .9, 178, length=2.6), A.trace(0, 3.8, "claws", 1.2, 90), flat(-1.0, 2.7, .006, 3.2, 1.2, "slimestain"), flat(5.8, -1.4, .006, 1.4, 2.6, "slimestain"), flat(-5.9, .6, .006, 1.6, 2.4, "slimestain", 12)
    for i in range(16):
        a = rnd.uniform(0, math.tau)
        x, z = 6.0 * math.cos(a), .2 + 3.6 * math.sin(a)
        if abs(x) > px + .3 or z > ps + .4 or z < pn - .4:
            A.shoe(x, z, side=rnd.random() < .5) if i % 2 else A.garment(x, z, "clothC", rnd.uniform(0, 360), 0, 1.0)
    for x, z, t in ((-7.8, 4.7, 0), (-7.2, 5.0, 0), (6.9, 4.8, 0), (7.6, -4.7, 0), (5.6, 4.4, 90)):
        A.drop("Barrel_01", x, z, rnd.uniform(0, 360), (t, 0), mat="rustgreen")
    put("metal_toolbox", (-3.0, 4.9, 0, 15)), put("wooden_crate_01", (-7.9, -4.8, 0, 8)), put("life_jacket", at(4.2, 4.6, .08, 40) @ RX(84)), put("propane_tank", (8.1, 4.9)), papers(0, 3.8, .003, 8, 1.6), debris(0, 3.6, 0, 180, 3.0, "concmoss", .018), A.rubble(-4.6, -4.4, .5, .9, mat="mossbrick", wood=False)
    for x, z, w, h in ((-6.8, -3.6, 2.2, 1.4), (1.0, 4.4, 3.0, 1.4), (6.9, 1.8, 1.6, 2.2), (2.6, -4.2, 2.6, 1.2)):
        flat(x, z, .003, w, h, "puddle")
    for (x, z, y, a), e in (((-6.0, -5.56, 3.0, 0), 220), ((4.6, -5.56, 3.0, 0), 200), ((-3.2, 5.56, 3.0, 180), 180), ((5.0, 5.56, 3.0, 180), 0), ((-8.56, 1.0, 3.0, 90), 140), ((8.56, -.6, 3.0, -90), 160)):
        K.caged_bulb(at(x, z, y, a) @ RX(90), e, bool(e))
    lamp("AREA", at(0, 0, H - .2).translation, 260, (.50, .74, .80), 6, aim=at(0, 0, 0).translation), K.beacon(E @ T((7.6, -.02, 2.75)) @ RX(90), 40)
    for x, z in ((-1.8, .4), (2.2, -.8)):
        o = lamp("POINT", at(x, z, -.25).translation, 18, (.35, 1, .30), .5)
        o.visible_glossy = False


# ---------------------------------------------------------------- Pier 3: the ferry has steam up and nobody aboard
def room_pier():
    extras(), street_extras()
    wet = MATS["waterflood"]
    kit.mesh("sea", [(-60, -12, -1.5), (60, -12, -1.5), (60, 70, -1.5), (-60, 70, -1.5)], [(0, 1, 2, 3)], Matrix(), wet)
    # concrete quay with a timber apron along the edge
    box(at(0, 0), (-14, -9, -2.2), (14, 3.3, 0), MATS["crackfloor"], .02)
    for i in range(70):
        x = -14 + i * .4
        box(at(x, 0), (.01, 1.0 + rnd.uniform(-.02, .02), .0), (.39, 3.45 + rnd.uniform(-.05, .05), .05 + rnd.uniform(0, .012)), MATS["bench"], .008) if i not in (22, 23, 51) else None
    box(at(0, 0), (-14, 3.35, -.16), (14, 3.6, .22), MATS["bench"], .02)
    for x in (-10, -5.6, -.2, 6.2, 10.6):
        lathe(at(x, -3.05, .05), [(0, 0), (.22, 0), (.20, .06), (.13, .10), (.12, .34), (.20, .40), (.20, .46), (0, .50)], MATS["rust"], 24)
    for x in (-12, -8, -4, 0, 4, 8, 12):
        cylinder(at(x, -3.75, -2.2), .19, 2.9, MATS["bench"], n=16)
    # ferry alongside
    Z = -7.4
    hull = MATS["rustpaint"]
    secs = [(-7.0, 0.3), (-6.0, 1.9), (-4.0, 2.6), (0, 2.8), (4.5, 2.8), (7.6, 2.7), (8.2, 2.3)]
    v, f = [], []
    for x, w in secs:
        for s, z, k in ((-1, -2.0, .75), (-1, .85 + max(0, -x - 3) * .10, 1), (1, .85 + max(0, -x - 3) * .10, 1), (1, -2.0, .75)):
            v.append((x - 1.0, -Z + s * w * k, z))
    for i in range(len(secs) - 1):
        for j in range(3):
            a = i * 4 + j
            f.append((a, a + 4, a + 5, a + 1))
    f += [(0, 1, 2, 3), tuple(4 * (len(secs) - 1) + j for j in (3, 2, 1, 0))]
    kit.mesh("hull", v, f, Matrix(), hull)
    D = at(-1.0, Z)
    box(D, (-3.6, -2.0, .85), (6.6, 2.0, 3.1), MATS["whitepaint"], .03), box(D, (-3.9, -2.3, 3.1), (6.9, 2.3, 3.22), MATS["whitepaint"], .02), box(D, (-3.0, -1.5, 3.22), (.4, 1.5, 5.2), MATS["whitepaint"], .04), box(D, (-3.3, -1.8, 5.2), (.7, 1.8, 5.32), MATS["whitepaint"], .02)
    for i in range(8):
        x = -3.0 + i * 1.2
        if i != 3:
            box(D, (x - .38, -2.03, 1.75), (x + .38, -1.98, 2.55), MATS["winlit" if i in (1, 5) else "hole"], .01)
    for i in range(4):
        box(D, (-2.7 + i * .8, -1.53, 4.1), (-2.05 + i * .8, -1.48, 4.85), MATS["winlit" if i == 1 else "hole"], .01)
    box(D, (.15, -2.04, .88), (1.05, -1.98, 2.75), MATS["hole"]), lathe(D @ T((3.4, 0, 3.2)), [(.62, 0), (.62, 1.9), (.70, 1.95), (.70, 2.1), (.55, 2.1)], MATS["enamelred"], 32), lathe(D @ T((3.4, 0, 4.4)), [(.63, 0), (.63, .4)], MATS["black"], 32), box(D, (-3.6, -2.02, 2.72), (6.6, -1.99, 2.92), MATS["busstripe"])
    text(D @ T((4.3, -2.04, 1.35)), "ST. ELMO", .42, MATS["iron"], depth=.01), K.rail([(-5.6, .95, Z + 2.45), (-.6, .95, Z + 2.45)], mat="rust"), K.rail([(.7, .85, Z + 2.55), (6.8, .85, Z + 2.55)], mat="rust")
    for x in (-3.6, 5.8):
        lathe(D @ T((x, -2.08, 2.2)) @ RX(90), [(.20, 0), (.27, .05), (.27, .09), (.20, .12), (.15, .05), (.20, 0)], MATS["orange"], 28)
    G = at(-.42, -4.15, 0, 0)                                                  # gangway
    kit.mesh("gang", [(-.55, -.9, .05), (.55, -.9, .05), (.55, 1.35, .88), (-.55, 1.35, .88)], [(0, 1, 2, 3)], G, MATS["gridrust"])
    for s in (-1, 1):
        tube([G @ Vector((s * .55, -.9, 1.0)), G @ Vector((s * .55, 1.35, 1.83))], .022, MATS["rust"]), [tube([G @ Vector((s * .55, y, .05 + (y + .9) * .37)), G @ Vector((s * .55, y, 1.0 + (y + .9) * .37))], .016, MATS["rust"]) for y in (-.9, -.15, .6, 1.35)]
    for x in (-5.6, 6.2):
        wire([(x, .4, -3.05), (x + (.7 if x < 0 else -.7), .1, -4.0), (x + (1.2 if x < 0 else -1.0), 1.0, -4.9)], .028, "bench")
    # the queue that never boarded
    W_ = at(-11.0, 7, 0, 90)
    kit.building(W_, 4, 2, MATS["brickC"], MATS["stone"], .06, "wall"), box(W_ @ T((8.0, 0, 0)), (-1.0, -.14, 0), (1.0, .04, 2.5), MATS["rustpaint"], .01), I.door_metal(W_ @ T((8.0, -.17, 0)), 1.2, 2.2, "LAB")
    for x in (-6.9, 7.6):
        tube([at(x, -2.7, 0).translation, at(x, -2.7, 4.2).translation], .06, MATS["iron"])
    box(at(-6.9, -2.7), (-1.6, -.06, 2.9), (1.6, .06, 3.75), MATS["iron"], .02), quad(at(-6.9, -2.63, 3.33), 3.0, .78, "sg_pier"), box(at(7.6, -2.7), (-.55, -.05, 2.0), (.55, .05, 3.5), MATS["iron"], .02), quad(at(7.6, -2.64, 2.75), .95, 1.32, "sg_evac")
    K.rail([(3.4, 0, .1), (3.4, 0, 2.8)], mat="rustpaint"), K.rail([(-3.4, 0, 1.6), (-3.4, 0, 4.0)], mat="rustpaint"), K.D.sawhorse(at(2.4, 3.9, 0, 10)), A.luggage(-2.0, .6, 30, 9), A.luggage(4.9, 1.6, 100, 8), A.luggage(-5.4, 2.3, 10, 7), put("wheelchair_01", (1.7, 1.4, 0, 200)), A.garment(-.7, 1.3), A.garment(3.0, -.8), A.garment(-3.9, -.6)
    for k, x, z, a in (("prone_man", 5.2, -.3, 60), ("prone_woman", -4.7, .8, 200), ("prone_cop", 1.7, -1.6, 100), ("curl_woman", 6.9, 2.0, 30), ("sit_man", -7.0, -2.35, 180), ("supine_man", -1.6, 3.2, 20)):
        A.corpse(k, x, z, a, pool=1.1)
    for x, z in ((8.4, .2), (8.9, .9), (8.5, 1.5), (-8.7, 3.4)):
        A.body_bag(x, z, rnd.uniform(60, 110))
    put("wooden_crate_01", (-8.6, -1.6, 0, 12)), put("wooden_crate_02", (-8.0, -.8, 0, 40)), put("wooden_military_crate", (8.9, -1.7, 0, 80)), put("life_jacket", at(.9, -2.2, .14, 60) @ RX(84)), put("life_jacket", at(-1.6, -2.1, .14, 10) @ RX(84)), put("portable_searchlight", (3.0, -2.5, .05, 20))
    A.mark(W_ @ T((5.2, -.03, 1.8)), "w_boat", 2.2, -2), A.mark(W_ @ T((10.4, -.03, 1.9)), "w_god", 2.0, 3), A.trace(2.2, .2, "drag0", .9, 100, length=3.0), A.trace(-2.4, -.6, "claws", 1.2, 80), A.trace(-6.4, .9, "drag1", .9, 95, length=2.6), A.casings(1.4, -.9, 120, .7), flat(0, .6, .006, 4, 2.6, "scorch"), flat(4.4, 2.8, .004, 3.6, 2.0, "puddle"), flat(-5.8, 1.8, .004, 3.2, 1.8, "puddle", 14), flat(.6, 2.6, .004, 2.4, 1.6, "puddle", 60)
    papers(0, .8, .004, 30, 3.0, ("doc0", "newspaper", "doc2")), debris(0, .6, 0, 260, 4.0, "concgrey", .018)
    for _ in range(18):
        A.shoe(rnd.uniform(-8, 8), rnd.uniform(-2.2, 3), side=rnd.random() < .5)
    # lamps, fire on the water, the city going under
    for x, z, on in ((5.6, -2.55, True), (-2.6, -2.7, True)):
        cylinder(at(x, z), .09, .4, MATS["iron"], .06, 14), cylinder(at(x, z, .4), .045, 3.2, MATS["iron"], .035, 14), I.lathe(at(x, z, 3.6), [(.05, 0), (.14, .06), (.19, .30), (.20, .32), (.05, .46), (0, .52)], MATS["opal" if on else "opaloff"], 10)
        if on:
            lamp("POINT", at(x, z, 3.5).translation, 420, (1, .68, .36), .16)
    for x, z, w, h, e in ((14, -13, 1.6, 3.2, 1200), (-13.6, -12, 1.2, 2.4, 800)):
        kit.flames(at(x, z, -1.4).translation, w * 1.6, h, 9, e)
    for i in range(22):
        w, h, x = rnd.uniform(3, 6), rnd.uniform(3, 15), -46 + i * 4.4
        B = at(x, -46 - rnd.uniform(0, 6))
        box(B, (-w / 2, 0, -1.4), (w / 2, 4, h), MATS["concgrey"])
        for a in range(int(w / 1.5)):
            for b in range(int(h / 2.6)):
                if rnd.random() < .10:
                    box(B, (-w / 2 + .45 + a * 1.5, -.05, 1.2 + b * 2.6), (-w / 2 + 1.25 + a * 1.5, .02, 2.3 + b * 2.6), MATS["winlit"])
    for x, r in ((-22, 9000), (4, 6000), (26, 9000)):
        lamp("POINT", at(x, -41, 6).translation, r, (1, .34, .08), 2.0)
    lamp("SUN", at(0, 0, 20).translation, .22, (.50, .60, .95), .03, aim=at(-3, -8, 0).translation), lamp("AREA", at(4, 9, 9).translation, 620, (.45, .55, .85), 7, aim=at(0, -1, 0).translation), lamp("SPOT", at(-.6, Z + 2.2, 5.1).translation, 900, (1, .92, .76), .1, aim=at(.4, .2, 0).translation, angle=52, blend=.6)


I.ROOMS.update(ward=room_ward, pharm=room_pharm, morgue=room_morgue, theatre=room_theatre, tunnel=room_tunnel, basin=room_basin, pier=room_pier)
I.WEATHER.update(ward=dict(dust=.45, grime=.75, fade=.36), pharm=dict(dust=.4, grime=.65, fade=.34), morgue=dict(dust=.25, grime=.85, fade=.38), theatre=dict(dust=.2, grime=.85, fade=.34), tunnel=dict(dust=.2, grime=.95, fade=.34), basin=dict(dust=.1, grime=.95, fade=.34), pier=dict(dust=.08, grime=.9, fade=.32))
