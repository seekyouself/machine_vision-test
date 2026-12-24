"""Civic sets: Customs Avenue, the harbour precinct (lobby, detectives' room and cells) and the two stairwells between them."""
import math

import aftermath as A
import interiors as I
import kit
import sets as K
import vehicles as V
from interiors import RX, RY, at, column, flat, floor, lathe, papers, pipe_run, put, quad, tube, wall_frame, wire
from kit import MATS, RZ, T, box, cylinder, lamp, plain, rnd, text, textured
from mathutils import Matrix, Vector

I.CAMERAS.update({
    "avenue1": ((9.4, 4.3, 6.2), (-3.4, 1.0, -2.2), 24), "avenue2": ((-9.6, 3.9, 6.0), (3.6, 1.0, -1.9), 24), "avenue3": ((0.6, 3.9, 5.2), (8.7, 0.9, -2.7), 24),
    "police1": ((6.4, 4.0, 4.5), (-1.7, 0.75, -1.9), 22), "police2": ((-6.4, 3.9, 4.5), (1.9, 0.75, -1.7), 22), "police3": ((0.0, 4.2, -4.6), (0.0, 0.3, 1.6), 19), "police4": ((-4.2, 3.4, 1.7), (-6.3, 0.4, -2.9), 23), "police5": ((3.9, 3.4, 1.9), (6.3, 0.4, -2.6), 23),
    "squad1": ((5.5, 2.55, 3.5), (-1.9, 0.45, -1.0), 21), "squad2": ((-5.5, 2.55, 3.5), (2.0, 0.45, -1.2), 21), "squad3": ((-5.8, 2.60, -3.85), (1.2, 0.3, 0.5), 20), "squad4": ((5.8, 2.60, 1.2), (4.1, 0.3, -2.9), 20),
    "hstair1": ((2.75, 3.3, 3.1), (-0.75, 0.55, -1.0), 19), "hstair2": ((-2.85, 3.2, 3.1), (0.75, 0.50, -1.0), 19), "astair2": ((-2.85, 3.0, 2.9), (0.75, 0.50, -0.9), 19), "astair1": ((2.75, 3.1, 2.9), (-0.65, 0.55, -0.9), 19),
})


def extras():
    K.materials(), K.road_materials()
    textured("asphalt", "asphalt_02", 2.6, wet=1.0, world=True), textured("pavement", "concrete_pavement", 2.0, (.7, .7, .7), wet=.7, world=True)
    textured("brickA", "brick_wall_006", 1.5, (.62, .52, .48)), textured("brickC", "dark_brick_wall", 1.0, (.85, .78, .72)), textured("stone", "concrete_tile_facade", 3.0, (.56, .54, .49))
    textured("mosaic", "old_mosaic_floor", 2.4, (.52, .48, .42), wet=.3, world=True), textured("plastercream", "worn_plaster_wall", 3.0, (.50, .47, .38)), textured("shutter", "painted_metal_shutter", 1.6, (.42, .46, .44))
    plain("blueglobe", (.10, .28, 1.0), .3, emit=7), plain("whitepaint", (.46, .46, .43), .3, coat=.5), plain("burlap", (.17, .14, .09), .95), plain("policeblue", (.02, .035, .09), .35, coat=.4)


def sandbags(M, n, rows=3):
    for r in range(rows):
        for i in range(n - r % 2):
            box(M @ T(((i - (n - r % 2 - 1) / 2) * .52 + rnd.uniform(-.02, .02), rnd.uniform(-.03, .03), r * .15)) @ RZ(rnd.uniform(-6, 6)) @ RY(rnd.uniform(-3, 3)), (-.27, -.16, 0), (.27, .16, .17), MATS["burlap"], .075)


def ambulance(M, doors=True):
    """Box ambulance, nose towards M's -y, rear doors standing open."""
    P = MATS["whitepaint"]
    box(M, (-1.05, -.55, .55), (1.05, 2.75, 2.55), P, .07), box(M, (-1.0, -2.45, .50), (1.0, -.5, 1.22), P, .14), box(M, (-1.0, -.62, .40), (1.0, 2.65, .60), MATS["bumper"], .02)
    kit.mesh("cab", [(-.96, -2.0, 1.18), (.96, -2.0, 1.18), (.96, -.5, 1.18), (-.96, -.5, 1.18), (-.86, -1.35, 1.98), (.86, -1.35, 1.98), (.90, -.5, 2.05), (-.90, -.5, 2.05)], [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 6, 7)], M, MATS["carglass"])
    box(M, (-.88, -1.38, 1.96), (.88, -.5, 2.06), P, .04), box(M, (-1.0, -2.52, .42), (1.0, -2.36, .70), MATS["bumper"], .03)
    for s in (-1, 1):
        box(M, (s * 1.055 - .006, -.54, 1.18), (s * 1.055 + .006, 2.74, 1.42), MATS["enamelred"]), box(M, (s * .62 - .15, -2.47, .78), (s * .62 + .15, -2.42, .98), MATS["headlight" if s > 0 else "lampoff"], .02)
        tube([M @ Vector((s * .97, -2.0, 1.18)), M @ Vector((s * .87, -1.35, 1.98))], .03, P)
        quad(M @ T((s * 1.066, 1.1, 1.86)) @ RZ(90 * s), 1.7, .32, "sg_ambul")
        for y in (-1.75, 1.75):
            V.wheel(M, s * .92, y, s, "steel")
    quad(M @ T((0, -2.462, 1.05)), .9, .17, "sg_ambul")
    box(M, (-.7, -.52, 2.55), (.7, -.22, 2.68), MATS["beaconR"], .03)
    box(M, (-.92, 2.70, .75), (.92, 2.77, 2.42), MATS["hole"])
    for s in (-1, 1):
        G = M @ T((s * .95, 2.78, 0)) @ RZ(s * (112 if s > 0 else 96))
        a, b = (-.92, 0) if s > 0 else (0, .92)
        box(G, (a, -.03, .72), (b, .03, 2.46), P, .02), box(G, (a + .16, -.04, 1.62), (b - .16, .04, 2.2), MATS["carglass"], .01)
    lamp("POINT", M @ Vector((0, 2.2, 2.2)), 16, (.85, .95, 1), .15)


def bars(F, a, b, h, door=None):
    n = int((b - a) / .115)
    for i in range(n + 1):
        x = a + i * (b - a) / n
        if not door or not door[0] < x < door[1]:
            cylinder(F @ T((x, 0, 0)), .011, h, MATS["iron"], n=8)
    for z in (.06, 1.02, h - .05):
        for u, v in ([(a, door[0]), (door[1], b)] if door and z > .1 else [(a, b)]):
            box(F, (u, -.02, z - .022), (v, .02, z + .022), MATS["iron"], .003)


# ---------------------------------------------------------------- Customs Avenue: the last line held on the precinct steps
def street_extras():
    """What kit's facades, lamps and fires expect; the street set makes its own."""
    kit.window_glow(), kit.flame_mat()
    for n, c, r in (("pole", (.06, .07, .065), .45), ("signalbody", (.20, .13, .015), .5), ("lensoff", (.03, .01, .01), .2)):
        plain(n, c, r)
    for n, c, e in (("sodium", (1, .62, .28), 60), ("amber", (1, .42, .03), 22), ("beaconR", (1, .02, .015), 26), ("beaconB", (.03, .10, 1), 34), ("headlight", (1, .85, .62), 3), ("taillight", (.8, .015, .01), 1.2)):
        plain(n, c, .4, emit=e)


def room_avenue():
    extras(), street_extras()
    floor(-16, -4.2, 16, 9, "asphalt"), box(at(0, 0), (-16, 3.4, 0), (16, 6.2, .15), MATS["pavement"], .02)
    for i in range(8):
        flat(2.0 + i * .82, 1.0, .004, .46, 3.0, "roadpaint")
    for x in range(-14, 1, 4):
        flat(x, .9, .004, 2.4, .10, "roadpaint")
    # the precinct: brick over a stone portico, blue lamps, boards on the ground-floor windows
    N = at(-11.2, -5.45)
    kit.building(N, 4, 3, MATS["brickA"], MATS["stone"], .08, "wall")
    P = at(-5.2, -5.40)
    for i in range(3):
        box(P, (-2.7, -1.75 + i * .36, 0), (2.7, .1, .15 * (i + 1)), MATS["stone"], .015)
    box(P, (-2.7, -.95, 0), (2.7, .1, .45), MATS["stone"], .01)
    for x in (-2.25, -1.15, 1.15, 2.25):
        lathe(P @ T((x, -.78, .45)), [(.27, 0), (.27, .10), (.22, .14), (.20, .3), (.165, 2.75), (.21, 2.82), (.25, 2.9), (.25, 3.0)], MATS["stone"], 28)
    box(P, (-2.75, -1.10, 3.45), (2.75, .1, 4.02), MATS["stone"], .02), box(P, (-2.9, -1.22, 4.02), (2.9, .1, 4.16), MATS["stone"], .03), text(P @ T((0, -1.115, 3.73)), "HARBOR PRECINCT", .34, MATS["iron"], depth=.02)
    box(P, (-1.9, -.14, .45), (1.9, .02, 3.45), MATS["stone"], .01), I.DOORS["double"](P @ T((0, -.17, .45)), 1.7, 2.3)
    for s in (-1, 1):
        cylinder(P @ T((s * 2.45, -1.55, .45)), .05, 1.55, MATS["iron"], n=12), lathe(P @ T((s * 2.45, -1.55, 2.0)), [(.05, 0), (.17, .10), (.21, .24), (.17, .38), (0, .45)], MATS["blueglobe" if s < 0 else "opaloff"], 24)
        A.planks(P @ T((s * 4.4, -.10, .9)), 1.6, 1.5, 5)
    lamp("POINT", P @ Vector((-2.45, -1.95, 2.3)), 90, (.25, .45, 1), .2), lamp("POINT", P @ Vector((0, -.8, 3.2)), 60, (1, .72, .42), .15)
    A.mark(P @ T((-3.55, -.03, 2.55)), "w_nohelp", 1.9, -3), A.mark(P @ T((.42, -.24, 1.65)), "hands", .8, 4)
    sandbags(at(-7.3, -2.35, 0, 14), 5), sandbags(at(-3.0, -2.35, 0, -14), 5), sandbags(at(-8.6, -1.35, 0, 62), 3, 2)
    A.corpse("sit_cop", -7.0, -2.78, 6, pool=.9), A.corpse("prone_cop", -4.9, -1.75, 172, pool=1.3), A.corpse("slump_man", -2.9, -1.2, 40, y=-.44), A.casings(-6.5, -2.8, 90, .5), A.casings(-3.4, -2.8, 60, .4), A.trace(-5.0, -3.0, "drag0", .8, 176, length=1.8)
    put("wooden_military_crate", (-6.0, -2.95, 0, 8)), put("flood_lights", (-8.9, -3.2, 0, -30)), put("ammo_box", (-3.7, -2.9, 0, 20))
    # St. Agnes: the front entrance choked from inside
    N2 = at(1.6, -5.45)
    kit.building(N2, 4, 4, MATS["brickC"], MATS["stone"], .10, "wall")
    H = at(7.6, -5.40)
    box(H, (-1.9, -1.5, 2.95), (1.9, .1, 3.20), MATS["concgrey"], .02), box(H, (-1.65, -1.56, 3.22), (1.65, -1.44, 3.80), MATS["iron"], .02), quad(H @ T((0, -1.575, 3.51)), 3.1, .54, "sg_agnes")
    for s in (-1, 1):
        cylinder(H @ T((s * 1.75, -1.35, .15)), .06, 2.8, MATS["iron"], n=14)
    lamp("AREA", H @ Vector((0, -1.75, 3.5)), 70, (.62, 1, .92), 1.6, aim=H @ Vector((0, -5, 0))), lamp("SPOT", H @ Vector((0, -.9, 2.9)), 130, (.8, 1, .92), .1, aim=H @ Vector((0, -1.0, 0)), angle=120, blend=.7)
    box(H, (-1.35, -.06, .15), (1.35, .02, 2.75), MATS["hole"]), K.door_swing(H @ T((0, -.10, .15)), 1.9, 2.25, "rustpaint", True), A.hospital_bed(H @ T((-.7, -.75, .15)) @ RZ(80) @ RY(0), bare=True), put("wheelchair_01", H @ T((.95, -.8, .15)) @ RZ(150)), A.mark(H @ T((1.75, -.04, 1.75)), "w_nobeds", 1.5, 2)
    A.picture(H @ T((-1.72, -.04, 1.7)), "sg_wanted", .42, 3, 0), A.picture(H @ T((-2.25, -.04, 1.65)), "sg_quarantine", .62, -2, 0)
    # the ambulance that got as far as the kerb
    ambulance(at(1.7, -3.35, .06, -84)), A.corpse("prone_medic", 8.9, -1.55, -110, pool=1.2), A.iv_stand(8.2, -2.3, 60, True), A.body_bag(9.0, -3.3, 12, .15), A.body_bag(9.75, -3.25, -4, .15), A.garment(8.0, -1.2, "linen", s=1.7), A.trace(8.3, -2.4, "drag1", .8, 30, length=2.0)
    # traffic: nothing got through
    K.car(at(-1.9, .7, 0, 74), MATS["policepaint"], police=True), K.car(at(1.0, 5.0, 0, 82), MATS["char"], burnt=True, lights=False), kit.flames(at(1.0, 5.0, .75).translation, 1.4, 1.9, 7, 800), flat(1.0, 4.8, .006, 6, 6, "soot")
    K.car(at(-9.6, 3.0, 0, 12), MATS["cartan"], lights=False), kit.place("covered_car", at(9.4, 4.4, 0, 82))
    for x, z, a in ((8.3, .9, 80), (8.5, 2.9, 96)):
        kit.place("concrete_road_barrier", at(x, z, 0, a), ["concrete_road_barrier_LOD0"])
    K.D.sawhorse(at(-10.3, .1, 0, 80)), K.D.cone(at(-3.9, 2.9)), K.D.cone(at(-2.8, 3.3) @ T((0, 0, .16)) @ RX(90)), put("old_tyre", (1.2, 1.8, 0, 0)), A.luggage(-6.6, 1.2, 40, 6), A.luggage(6.6, 1.3, -20, 5), A.drop("wheelchair_01", -4.4, 1.0, 20, (0, 82))
    for _ in range(18):
        A.shoe(rnd.uniform(-9, 8), rnd.uniform(-1.5, 3.4), side=rnd.random() < .5)
    # west end: the car park ramp. East end: the park railings
    W = at(-12.0, 11, 0, 90)
    kit.building(W, 6, 4, MATS["brickC"], MATS["stone"], .06, "wall"), box(W @ T((8.8, 0, 0)), (-1.7, -.16, 0), (1.7, .04, 3.0), MATS["concgrey"], .02), box(W @ T((8.8, 0, 0)), (-1.4, -.17, 0), (1.4, .05, 2.65), MATS["hole"]), quad(W @ T((8.8, -.18, 3.3)), 2.2, .62, "sg_parking"), lamp("POINT", W @ Vector((8.8, -.8, 3.0)), 40, (.6, .8, 1), .15)
    G = W @ T((8.8, -.12, 0))
    bars(G, -1.4, -.45, 2.6), bars(G @ T((-.45, 0, 0)) @ RZ(-70), 0, .9, 2.6), bars(G, 1.05, 1.4, 2.6)
    for z in (-3.0, -1.35, 1.6, 4.5, 7.4):
        box(at(11.2, z), (-.3, -.3, 0), (.3, .3, 2.7), MATS["brickC"], .02), box(at(11.2, z), (-.36, -.36, 2.7), (.36, .36, 2.84), MATS["stone"], .02)
    for a, b in ((-3.0, -1.35), (1.6, 4.5), (4.5, 7.4)):
        E = at(11.2, a, 0, -90)
        for i in range(int((b - a) / .15)):
            cylinder(E @ T((i * .15 + .3, 0, 0)), .011, 2.35, MATS["iron"], n=6)
        for z in (.25, 2.05):
            box(E, (0, -.02, z), (b - a, .02, z + .04), MATS["iron"])
    put("large_iron_gate", at(11.2, .12, 0, -90)), quad(at(10.86, -1.35, 1.95, -90), .56, .23, "sg_park"), quad(at(11.05, 1.0, 1.35, -90), .62, .44, "sg_quarantine")
    for i, (x, z, h) in enumerate(((13.2, -2.0, 9), (14.0, 1.8, 10), (12.8, 5.6, 8), (17, -4, 11), (18, 3, 11))):
        K.bare_tree(x, z, h, i + 31)
    for i in range(9):
        B = at(23 + rnd.uniform(0, 4), -16 + i * 4.2, 0, -90)
        w, h = rnd.uniform(3, 5), rnd.uniform(10, 21)
        box(B, (-w / 2, 0, 0), (w / 2, 4, h), MATS["concgrey"])
        for a in range(int(w / 1.4)):
            for b in range(int(h / 2.6)):
                box(B, (-w / 2 + .4 + a * 1.4, -.05, 1.2 + b * 2.6), (-w / 2 + 1.1 + a * 1.4, .02, 2.5 + b * 2.6), MATS["winlit" if rnd.random() < .05 else "hole"])
    # lamps, wires, glow
    kit.street_light(.6, 3.75, True), kit.street_light(-10.8, 3.7, False), kit.traffic_light(1.1, 3.7), put("fire_hydrant", (-10.0, -3.9, .15), only="fire_hydrant_aged"), put("metal_trash_can", (2.2, -4.6, .15)), put("trashbag", (2.8, -4.5, .15)), put("trashbag", (3.2, -4.75, .15, 60), s=.9)
    for a, b in (((-12, 7.6, -5), (-2, 8.4, 9)), ((1, 8.6, -5.4), (9, 8, 9)), ((-6, 9, -5.4), (4, 9.4, 9))):
        wire([a, tuple((p + q) / 2 - (.7 if i == 1 else 0) for i, (p, q) in enumerate(zip(a, b))), b], .013)
    papers(0, 0, .003, 42, 3.6, ("doc0", "doc1", "newspaper", "newspaper")), A.glass_bits(-1.0, -1.2, 200, .6), A.glass_bits(5.2, -4.2, 160, .5, .15), A.debris(0, 1, 0, 340, 4.2, "concgrey", .02), flat(-6.0, .4, .004, 5, 2.6, "puddle"), flat(4.6, .2, .004, 4, 2.0, "puddle", 20), flat(-5.0, -2.0, .008, 2.2, 1.6, "blood", 10)
    lamp("SPOT", at(-8.7, -3.1, 1.6).translation, 700, (1, .9, .72), .08, aim=at(-3.0, 1.5, 0).translation, angle=66, blend=.6), lamp("AREA", at(0, 10, 13).translation, 620, (.42, .58, .95), 9, aim=at(0, -1, 0).translation), lamp("POINT", at(18, -12, 6).translation, 2600, (1, .32, .08), 1.5)


# ---------------------------------------------------------------- precinct lobby: the clock stopped when the generator did
def clock(M, r=.85, hour=4, minute=17):
    lathe(M @ RX(90), [(r + .16, -.02), (r + .16, .05), (r + .08, .11), (r, .08), (r, .03), (0, .03)], MATS["mahogany"], 64), quad(M @ T((0, -.034, 0)), r * 2 / 1.04 * 1.02, r * 2 / 1.04 * 1.02, "clockface")
    for ang, L, w in (((hour + minute / 60) * 30, r * .50, .032), (minute * 6, r * .78, .021)):
        box(M @ T((0, -.05, 0)) @ RY(ang), (-w, -.006, -.12), (w, .006, L), MATS["black"], .004)
    cylinder(M @ T((0, -.062, 0)) @ RX(90), .045, .02, MATS["oldbrass"], n=20)


def room_police():
    extras()
    x0, z0, x1, z1, H = -7.2, -5, 7.2, 5, 5.0
    floor(x0, z0, x1, z1, "mosaic"), A.torn_ceiling(x0, z0, x1, z1, H, "plastercream", [(3.8, .5, 1.0, .7)])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    lo = "panelwood"
    K.slab(N, 14.4, H, lo, "plastercream", 1.5, [(2.0, 1.0, 2.1, "wood")], band="mahogany"), K.slab(S, 14.4, H, lo, "plastercream", 1.5, [(7.2, 1.9, 2.5, "double")], band="mahogany")
    K.slab(W, 10, H, lo, "plastercream", 1.5, [(6.6, 2.0, 2.4, "open")], band="mahogany"), K.slab(E, 10, H, lo, "plastercream", 1.5, [(3.4, 1.0, 2.1, "wood")], band="mahogany")
    for F, L in ((N, 14.4), (W, 10), (E, 10), (S, 14.4)):
        I.moulding(F, 0, L, H - .3, ((.10, .06), (.10, .14), (.10, .22)), "mahoganyH")
    # half-lowered steel shutter across the way to the detectives
    C = W @ T((6.6, 0, 0))
    box(C, (-1.08, -.10, 0), (-1.0, .04, 2.5), MATS["iron"], .01), box(C, (1.0, -.10, 0), (1.08, .04, 2.5), MATS["iron"], .01), box(C, (-1.15, -.24, 2.35), (1.15, .02, 2.75), MATS["shutter"], .03)
    for i in range(20):
        cylinder(C @ T((-1.0, -.05, .06 + i * .118)) @ RY(90), .061, 2.0, MATS["shutter"], n=10)
    quad(C @ T((0, -.25, 2.95)), 1.35, .34, "sg_records"), box(C @ T((1.40, -.05, 1.2)), (-.12, -.06, -.18), (.12, .06, .18), MATS["ironplate"], .012), box(C @ T((1.40, -.115, 1.26)), (-.05, -.01, -.03), (.05, .01, .03), MATS["redglow"]), box(C @ T((1.40, -.12, 1.12)), (-.045, -.012, -.055), (.045, .012, .055), MATS["oldbrass"], .02)
    lamp("POINT", C @ Vector((1.40, -.35, 1.3)), 4, (1, .1, .05), .05)
    for x in (-4.0, 4.0):
        column(at(x, -2.2), H), column(at(x, 4.86), H)
    clock(N @ T((7.2, -.02, 3.25)))
    box(N, (5.5, -.10, 2.12), (8.9, .02, 2.22), MATS["mahogany"], .01), text(N @ T((7.2, -.03, 1.82)), "TO SERVE THE HARBOR", .17, MATS["oldbrass"], depth=.012)
    lamp("SPOT", at(0, -2.6, 4.75).translation, 210, (1, .80, .52), .12, aim=at(0, -5, 3.1).translation, angle=74, blend=.6)
    # front desk: typewriter, duty roster, last coffee
    D = at(0, -2.55)
    I.reception(D, 4.6, .8, 1.08), I.typewriter(D @ T((-1.25, .05, 1.13)) @ RZ(8)), I.bankers_lamp(D @ T((-.45, .12, 1.13))), put("clipboard", D @ T((.25, 0, 1.13)) @ RZ(24)), put("vintage_radio_transceiver", D @ T((1.45, .1, 1.13)) @ RZ(-10)), papers(.4, -2.6, 1.135, 8, .28), put("plastic_thermos", D @ T((.95, .15, 1.13)))
    A.picture(N @ T((10.1, -.02, 1.05)), "sg_duty", .9, -2, 0), quad(N @ T((10.1, -.02, 2.1)), 1.5, 1.05, "citymap"), A.corpse("sit_cop", .9, -4.05, 14, pool=1.0), put("modern_arm_chair_01", (-.7, -3.6, 0, 160)), A.mark(N @ T((8.15, -.03, 1.25)), "spatter1", 1.0)
    put("wooden_military_crate", (2.9, -4.45, 0, 4), s=1.05)
    for i in range(6):
        A.picture(E @ T((5.0 + (i % 3) * .46, -.02, 1.95 + (i // 3) * .58)), ("sg_wanted", "photo1", "photo3", "photo5", "sg_wanted", "photo0")[i], .34 if i % 4 else .40, rnd.uniform(-5, 5), 0)
    # the ones who made it here: rows of beds on the floor, a pen for the bitten
    for x, z, a in ((-5.8, .2, 90), (-5.8, 1.5, 88), (-5.7, 2.8, 93)):
        box(at(x, z, 0, a), (-.36, -.92, .02), (.36, .92, .13), MATS["mattress"], .05), A.garment(x + .15, z, "linen", a, .13, 1.6)
    A.corpse("curl_woman", -5.8, 1.5, 88, y=.12), A.candles(-4.8, 3.6, 5, .16, 0, .7, 6), A.luggage(-4.7, .7, 30, 5), put("rubber_duck_toy", (-5.0, 2.2, 0, 40), s=.45), A.corpse("sit_man", -6.85, 4.0, 92, pool=.6)
    # the barricade of benches, shoved aside from outside
    for x, z, a in ((-2.35, 4.1, 28), (2.0, 3.95, -34)):
        put("painted_wooden_bench", (x, z, 0, a), s=1.0)
    put("drawer_cabinet", (3.1, 4.6, 0, 188)), A.drop("metal_office_desk", 5.6, 4.1, 14, (0, 0)), A.mark(S @ T((9.2, -.03, 1.9)), "w_hold", 1.5, 3), sandbags(at(5.4, 2.0, 0, 60), 4, 3), sandbags(at(2.7, 2.35, 0, -10), 4, 2)
    A.corpse("prone_cop", 1.0, .55, 150, pool=1.5), A.trace(-.4, .2, "drag0", .85, 100, length=2.6), A.trace(-3.0, -.5, "drag1", .8, 100, length=2.6), A.casings(4.6, 1.4, 120, .6), A.casings(1.9, 2.3, 60, .5), A.bullets(E, 3.8, 1.6, 12, 1.0, .5), A.corpse("prone_man", 4.6, -.4, 60, pool=1.2), A.corpse("prone_woman", 2.2, -1.0, -30, pool=.9)
    quad(at(6.3, -3.2, 0, 0) @ T((0, 0, .9)), .01, .01, "paper"), put("vintage_cabinet_01", (6.75, -3.9, 0, -90), s=.9), put("gothic_statue", (-5.6, -3.9, 0, 40), s=1.0), box(at(-5.6, -3.9), (-.42, -.42, 0), (.42, .42, .02), MATS["marbletop"], .01)
    papers(0, 1, .002, 34, 2.6, ("doc0", "doc1", "doc2", "doc3")), A.rubble(3.8, .6, .7, 1.4), A.glass_bits(5.8, 3.2, 160, .5), A.debris(0, 0, 0, 260, 3.2, "plastergrey", .018), flat(3.6, .7, .004, 2.6, 1.8, "puddle"), A.garment(-2.2, 2.4), A.garment(-3.0, 3.6, "linen", s=1.6), put("vintage_crutches_01", at(-6.95, 2.3, 0, 90) @ RX(-10))
    for _ in range(8):
        A.shoe(rnd.uniform(-5.5, 3), rnd.uniform(-.5, 4), side=rnd.random() < .5)
    # light: one chandelier alive, moon through the roof, a torch dropped on the floor
    put("Chandelier_02", at(-1.2, .6, H - 1.25), s=.9), lamp("POINT", at(-1.2, .6, 3.55).translation, 330, (1, .72, .42), .25), lamp("SPOT", at(3.8, .4, H + .4).translation, 520, (.5, .66, 1), .12, aim=at(3.6, .7, 0).translation, angle=58, blend=.6), A.shaft((3.8, H + .2, .5), (3.6, 0, .7), .7, 1.2, strength=.07)
    put("vintage_flashlight", (-1.5, 1.4, 0, 120)), lamp("SPOT", at(-1.6, 1.45, .09).translation, 90, (1, .88, .64), .03, aim=at(-4.2, 3.0, .1).translation, angle=46, blend=.7), lamp("POINT", at(-5.6, -.6, 3.0).translation, 70, (1, .74, .45), .3), lamp("POINT", at(6.0, -3.0, 2.6).translation, 34, (1, .70, .40), .2), lamp("AREA", at(0, 4.4, 4.4).translation, 190, (.5, .65, 1), 3.2, aim=at(0, 0, 0).translation)


# ---------------------------------------------------------------- detectives' room, evidence locker and the holding cells
def desk(x, z, a, crt=True, seed=0):
    h = put("metal_office_desk", (x, z, 0, a))
    M = at(x, z, h, a)
    if crt:
        K.screen(M @ T((.38, -.05, 0)) @ RZ(180 + rnd.uniform(-20, 20)), "screen1" if seed % 2 else "static", .28, .21, 0 if seed % 2 else 3)
    papers(x, z, h + .001, 7, .20)
    put(("binder_notebook", "vintage_stapler", "cigarette_pack", "alarm_clock_01")[seed % 4], M @ T((-.45, .1, 0)) @ RZ(rnd.uniform(-40, 40)))
    return h


def room_squad():
    extras()
    x0, z0, x1, z1, H = -6.2, -4.2, 6.2, 4.0, 3.0
    floor(x0, z0, x1, z1, "linobrown"), K.tile_ceiling(x0, z0, x1, z1, H, .12, .09)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 12.4, H, "paintcream", None), K.slab(S, 12.4, H, "panelwood", "paintcream", 1.1, band="mahogany"), K.slab(W, 8.2, H, "panelwood", "paintcream", 1.1, [(5.6, 1.0, 2.1, "metal", "EVIDENCE")], band="mahogany"), K.slab(E, 8.2, H, "panelwood", "paintcream", 1.1, [(6.6, 1.3, 2.3, "open")], band="mahogany")
    # three cells; the middle one was opened with a key, the last from inside
    F = at(-1.6, -1.75)
    for i, x in enumerate((-1.6, 1.0, 3.6, 6.2)):
        box(at(x, -3.0), (-.07, -1.25, 0), (.07, 1.25, H), MATS["concgrey"], .01)
        if i < 3:
            bars(at(x + .07, -1.75), 0, 2.46, H - .08, (.85, 1.70)), box(at(x + 1.3, -3.75), (-1.0, -.40, .38), (.9, .40, .46), MATS["ironplate"], .01), A.mark(N @ T((x + 6.2 + 1.0, -.02, 1.6)), ("tally", "w_forgive", "hands")[i], (.7, 1.3, 1.1)[i], 3)
            cylinder(at(x + 2.2, -2.7), .16, .40, MATS["porcelain"], .20, 20)
    bars(at(-.68, -1.75) @ RZ(0), 0, .85, H - .1), box(at(-.32, -1.80), (-.09, -.05, .95), (.09, .05, 1.15), MATS["iron"], .01)
    bars(at(1.92 + .85, -1.75, 0, 0) @ RZ(-100), -.85, 0, H - .1), bars(at(4.55, -1.4, .02, 14) @ RX(-88), 0, .85, H - .2)
    A.corpse("sit_man", -.2, -3.95, 0, pool=.7), A.corpse("curl_patient", 2.4, -3.65, 90, y=.46), A.trace(5.0, -2.6, "claws", .9, 10), A.trace(4.8, -.9, "drag0", .8, 170, length=2.2), A.mark(at(3.68, -3.0, 1.4, 90), "spatter0", 1.0), A.garment(4.6, -3.2, "linen", s=1.6), flat(5.0, -3.0, .006, 1.5, 1.2, "blood")
    text(at(-1.6, -1.70, H - .28) @ T((4.0, -.06, 0)), "HOLDING", .22, MATS["ironplate"], depth=.01)
    # evidence cage: steel lockers with a dial pad
    for i in range(4):
        L = W @ T((1.0 + i * .62, -.23, 0))
        box(L, (-.30, -.22, .06), (.30, .24, 1.95), MATS["ironplate"], .008), box(L, (-.27, -.235, .10), (.27, -.215, 1.91), MATS["rustgreen" if i != 2 else "bluemetal"], .006)
        for k in range(4):
            box(L, (-.14, -.242, 1.66 + k * .04), (.14, -.232, 1.675 + k * .04), MATS["black"])
        text(L @ T((-.16, -.245, 1.52)), "ABCD"[i], .10, MATS["enamel"], depth=.001)
    P = W @ T((2.24, -.46, 1.15))
    box(P, (-.09, -.035, -.13), (.09, .01, .13), MATS["black"], .01), box(P, (-.07, -.04, .06), (.07, -.03, .11), MATS["led"], .002)
    for i in range(12):
        box(P, (-.062 + i % 3 * .045, -.045, .025 - i // 3 * .036), (-.028 + i % 3 * .045, -.03, .050 - i // 3 * .036), MATS["steel"], .004)
    # desks shoved about, one still being worked at
    desk(-3.2, .55, 6, True, 0), desk(-3.1, 2.7, 184, True, 1), desk(-.4, 1.9, 12, False, 2), desk(2.3, 2.5, 176, True, 3)
    A.drop("modern_arm_chair_01", -1.7, .5, 40, (0, 86)), put("modern_arm_chair_01", (-3.1, 1.55, 0, 10)), A.corpse("chair_man", -.35, 2.75, 184, y=.03), put("dining_chair_02", (-.35, 2.78, 0, 180)), A.mark(S @ T((6.6, -.03, 1.45)), "spatter2", 1.1), A.casings(-.2, 3.2, 1, .1), A.drop("service_pistol", .3, 2.9, 60, (0, 90))
    I.corkboard(S @ T((9.0, 0, 1.75)), 1.9, 1.05), A.picture(S @ T((8.5, -.04, 1.85)), "sg_wanted", .30, 4, 0), A.picture(S @ T((9.0, -.04, 1.75)), "photo5", .22, -3, 0), A.picture(S @ T((9.45, -.04, 1.9)), "doc1", .24, 5, 0), quad(S @ T((3.4, -.02, 1.75)), 1.5, 1.05, "citymap"), wire([(-2.0, 1.95, 3.93), (-2.6, 1.8, 3.92), (-3.1, 2.0, 3.93)], .003, "enamelred")
    A.mark(W @ T((7.2, -.03, 1.85)), "w_voss", 1.5, -3), put("standing_chalkboard_01", (4.9, 3.4, 0, 206)), put("drawer_cabinet", (-5.85, -3.55, 0, 90)), put("metal_tool_chest", (-4.4, -3.85, 0, 0)), put("steel_frame_shelves_01", (5.75, -.6, 0, -90), s=.9), put("cardboard_box_01", (5.0, .4, 0, 20)), put("cardboard_box_01", (5.05, .42, .30, 50), s=.9), put("vintage_telephone_wall_clock", S @ T((11.6, 0, 1.6)), wall=True), put("korean_fire_extinguisher_01", (-1.75, -1.3, 0, 30))
    A.corpse("prone_cop", 3.7, .7, -40, pool=1.4), A.corpse("prone_man", -4.4, -1.3, 100, pool=1.0), A.casings(2.6, -.2, 70, .6), A.bullets(N, 10.0, 1.5, 9, .6, .4), papers(-.5, .8, .002, 40, 2.2), A.rubble(1.0, .2, .4, .6, mat="ceil", wood=False), A.debris(0, 0, 0, 180, 2.8, "ceil", .014), A.glass_bits(-3.2, 1.6, 90, .4), flat(1.4, .6, .004, 2.6, 1.6, "puddle")
    K.tube_light(at(-3.4, 1.2, H), 1.2, 1.35), K.tube_light(at(.6, 1.5, H), 1.2, 0, loose=30), K.tube_light(at(3.8, 1.2, H), 1.2, .95), K.tube_light(at(2.3, -3.0, H), 1.1, .30), K.tube_light(at(-.3, -3.0, H), 1.1, .25), K.beacon(at(4.9, -1.70, H - .25) @ RX(90), 26), I.bankers_lamp(at(-2.8, .45, .76)), lamp("POINT", at(-5.2, -.6, 2.3).translation, 20, (1, .74, .45), .2), lamp("AREA", at(6.6, 2.4, 2.0).translation, 40, (1, .74, .45), 1.2, aim=at(3.0, 1.8, 0).translation)


# ---------------------------------------------------------------- stairwells
def flight(M, w, n, rise=.17, run=.27, mat="concgrey", down=False, rail=True):
    """Concrete steps climbing (or sinking) towards +y."""
    s = -1 if down else 1
    for i in range(n):
        z = s * rise * (i + (0 if down else 1)) - (rise if down else 0)
        box(M, (-w / 2, i * run, z - .20 - (0 if down else rise * .2)), (w / 2, (i + 1) * run + .02, z), MATS[mat], .008), box(M, (-w / 2, i * run - .004, z - .035), (w / 2, i * run + .03, z + .004), MATS["yellowline" if i % 4 == 0 else "ironplate"], .003)
    if rail:
        for x in (-w / 2 + .05, w / 2 - .05):
            for h in (.95, .5):
                tube([M @ Vector((x, 0, h)), M @ Vector((x, n * run, h + s * n * rise))], .021, MATS["rustpaint"])
            for i in range(0, n + 1, 3):
                tube([M @ Vector((x, i * run, s * i * rise)), M @ Vector((x, i * run, s * i * rise + .95))], .016, MATS["rustpaint"])


def shell(x0, z0, x1, z1, H, lower, upper, split, fl, hole, gaps, band=None):
    """Tall shaft whose floor is cut away around the descending flight."""
    hx0, hz0, hx1, hz1 = hole
    for a, b, c, d in ((x0, z0, hx0, z1), (hx0, hz1, x1, z1), (hx1, z0, x1, hz1)):
        if c > a + .01 and d > b + .01:
            box(at(0, 0), (a, -d, -.22), (c, -b, 0), MATS[fl])
    Fs = {s: wall_frame(s, x0, z0, x1, z1) for s in "NSWE"}
    for s, F in Fs.items():
        L = x1 - x0 if s in "NS" else z1 - z0
        K.slab(F, L, H, lower, upper, split, gaps.get(s, ()), band=band)
        if s in "NE":
            box(F, (0, 0, -3.2), (L, .16, 0), MATS[upper or lower])
    box(at(0, 0), (hx0 - .1, -hz1 - .02, -3.2), (hx0, -hz0, 0), MATS["concgrey"])
    return Fs["N"], Fs["S"], Fs["W"], Fs["E"]


def room_hstair():
    extras()
    x0, z0, x1, z1, H = -3.2, -3.6, 3.2, 3.4, 6.4
    N, S, W, E = shell(x0, z0, x1, z1, H, "tilewhite", "paintgreen", 1.35, "lino", (1.5, -3.6, 3.2, .3), {"S": [(4.7, 1.5, 2.2, "swing", "rustpaint")], "N": [(3.5, 1.3, 2.2, "lift")]}, "enamel")
    flight(at(-2.35, .35, 0, 0), 1.6, 13), box(at(-2.35, -3.4), (-.84, -.25, 2.1), (.84, .5, 2.25), MATS["concgrey"], .01), box(at(-1.0, -3.4), (-.5, -.25, 2.1), (2.6, .5, 2.25), MATS["concgrey"], .01), K.rail([(-1.5, 2.25, -2.9), (1.5, 2.25, -2.9)])
    flight(at(2.35, .3, 0, 0), 1.6, 13, down=True), K.rail([(1.45, 0, .3), (1.45, 0, -3.5)])
    quad(W @ T((1.35, -.02, 1.9)), .75, 1.0, "sg_floors"), quad(E @ T((4.8, -.02, 2.0)), 1.25, .43, "sg_morgue"), quad(N @ T((1.0, -.02, 3.5)), 1.3, .38, "sg_ward"), A.mark(W @ T((3.6, -.02, 2.2)), "w_quiet", 1.7, -4), A.mark(E @ T((5.6, -.02, 1.35)), "hands", 1.0, 5), A.mark(E @ T((3.2, -.02, .55)), "handdrag", .4, -12)
    # they came down these stairs carrying each other
    A.corpse("prone_medic", -.7, .55, 205, pool=1.3), A.corpse("sit_woman", .75, -3.2, 2, pool=.8), A.hospital_bed(at(1.0, 2.45, 0, 80), bare=True), A.iv_stand(.7, 1.5, 30, True), A.trace(-1.9, 1.2, "drag0", .8, 190, length=2.0), A.trace(1.2, 1.0, "drag1", .75, 60, length=2.0), A.body_bag(.9, -1.4, 20), A.body_bag(.3, -1.6, 12), put("wheelchair_01", at(-2.3, -1.45, 1.36, 160) @ RX(-28)), put("trashbag", (-2.8, 2.9)), put("metal_trash_can", (2.8, 2.9), s=.9), A.garment(-1.7, 2.6, "linen", s=1.5), A.garment(1.0, 2.6, "linen", s=1.2), put("vintage_flashlight", (.4, .5, 0, 220))
    papers(0, 1, .002, 16, 1.0), A.debris(0, .6, 0, 130, 1.5, "ceil", .014), A.glass_bits(-.4, -1.0, 90, .4), flat(.2, .9, .004, 2.6, 1.6, "puddle"), pipe_run([(-3.05, 5.2, 3.2), (-3.05, 5.2, -3.4)], .07), pipe_run([(3.05, 0, -3.4), (3.05, 6.2, -3.4)], .08)
    for _ in range(7):
        A.shoe(rnd.uniform(-1.4, 1.4), rnd.uniform(-2, 2.6), side=rnd.random() < .5)
    K.caged_bulb(at(-.1, -3.58, 4.4) @ RX(90), 70, True, (.85, 1, .88)), K.tube_light(at(-.2, 1.2, 3.35) @ T((0, 0, 0)), 1.2, .85, energy=60, hang=.1), box(at(0, 1.2), (-3.2, -.08, 3.36), (3.2, .08, 3.5), MATS["concgrey"], .01), K.beacon(E @ T((1.2, -.02, -.4)) @ RX(90), 46), lamp("POINT", at(2.3, -2.6, -1.2).translation, 40, (1, .12, .06), .2), lamp("SPOT", at(.35, .45, .09).translation, 60, (1, .88, .64), .03, aim=at(-1.6, -1.8, .4).translation, angle=48, blend=.7), lamp("AREA", at(0, 0, 6.2).translation, 50, (.55, .72, 1), 2, aim=at(0, 0, 0).translation)


def room_astair():
    extras()
    x0, z0, x1, z1, H = -2.40, -2.55, 2.40, 2.55, 6.60             # 图纸的主楼梯间约 4.8 x 5.1 米；两层层高 3.62 + 3.96
    N, S, W, E = shell(x0, z0, x1, z1, H, "panelwood", "paperolive", 1.05, "floorwood", (1.2, -2.55, 2.40, .3), {"N": [(2.55, .95, 2.1, "wood", "301", 1)], "W": [(1.3, .95, 2.1, "wood", "304", 1)], "S": [(4.6, 1.0, 2.1, "metal", "LOBBY")]}, "mahogany")
    flight(at(-1.55, .1, 0, 0), 1.4, 12, mat="floorwood", rail=False), flight(at(1.55, .3, 0, 0), 1.4, 12, mat="floorwood", down=True, rail=False)
    for i in range(13):
        I.baluster(at(-1.68, .1 - i * .255, .16 + i * .17), .85), I.baluster(at(1.62, .2 - i * .27, 0), .9)
    tube([at(-1.68, .2, 1.02).translation, at(-1.68, -3.0, 3.08).translation], .035, MATS["mahogany"]), tube([at(1.62, .3, .93).translation, at(1.62, -3.1, .93).translation], .035, MATS["mahogany"])
    # neighbours
    A.mark(W @ T((2.7, -.03, 1.75)), "w_clear", .75, 2), A.candles(-.75, -2.85, 6, .16, 0, .85, 9), A.picture(at(-.95, -2.95, .16, 8) @ RX(-14), "photo2", .17, 0, 0), A.picture(at(-.52, -3.0, .16, -10) @ RX(-14), "photo4", .15, 0, 0), A.corpse("sit_woman", 1.05, -2.85, 4, pool=.0), A.mark(N @ T((4.6, -.03, 1.9)), "w_forgive", 1.1, -2)
    for i in range(4):
        A.picture(W @ T((3.55 + i * .32, -.03, 1.45 + .2 * (i % 2))), f"kid{i}", .26, rnd.uniform(-8, 8))
    A.luggage(.2, 1.4, 30, 7), put("vintage_suitcase", at(-2.4, -.9, 1.03, 30), only="suitcase_01"), A.drop("painted_wooden_chair_01", -1.0, .9, 50, (0, 86)), put("potted_plant_02", (2.85, 2.85), s=.8), A.drop("wicker_basket_01", .9, 2.2, 0, (0, 70)), A.trace(.3, -1.4, "drag1", .8, 172, length=2.4), A.trace(1.0, .5, "steps", .5, 120), A.corpse("prone_man", 0.1, -.6, 30, pool=1.1), put("football", (-1.3, 2.4), only="deflated"), A.shoe(-.8, 2.0, s=.55), A.shoe(.7, .7), A.shoe(-1.3, 1.6, side=True), I.radiator(S @ T((1.4, 0, 0)), .9)
    papers(0, .8, .002, 18, 1.0, ("newspaper", "doc0", "doc2")), A.debris(0, 0, 0, 120, 1.4, "plastergrey", .016), A.rubble(-1.0, -1.2, .3, .5), flat(.6, .9, .004, 1.8, 1.2, "damp"), A.garment(1.0, 1.5, s=1.3)
    I.ceiling_lamp(at(0, .4, 4.3), .6, True, 90), box(at(0, .4), (-3.2, -.06, 4.3), (3.2, .06, 4.42), MATS["panelwood"], .01), lamp("POINT", at(2.4, -2.4, -1.0).translation, 34, (.6, .8, 1), .25), lamp("AREA", at(0, 0, 5.4).translation, 34, (.5, .66, 1), 2, aim=at(0, 0, 0).translation), lamp("POINT", at(-2.4, -2.2, 3.6).translation, 16, (1, .7, .42), .2)


I.ROOMS.update(avenue=room_avenue, police=room_police, squad=room_squad, hstair=room_hstair, astair=room_astair)
I.WEATHER.update(avenue=dict(dust=.10, grime=.9, fade=.3), police=dict(dust=.55, grime=.7, fade=.32), squad=dict(dust=.5, grime=.7, fade=.32), hstair=dict(dust=.4, grime=.75, fade=.35), astair=dict(dust=.55, grime=.6, fade=.3))
