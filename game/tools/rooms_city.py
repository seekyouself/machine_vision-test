"""City sets: St. Agnes hospital, car park P2, flat 304, Alder Park. Each one is staged around what happened there."""
import math

import aftermath as A
import interiors as I
import kit
import sets as K
from interiors import RX, RY, at, body, book_row, casing, debris, flat, floor, painting, papers, put, quad, radiator, sky, tube, wall_frame, wire
from kit import MATS, RZ, T, box, cylinder, lamp, plain, rnd, text
from mathutils import Matrix, Vector

I.CAMERAS.update({
    "hospital1": ((5.55, 2.55, 2.75), (-2.2, 0.35, -1.0), 22), "hospital2": ((-5.6, 2.50, 2.75), (2.6, 0.45, -1.35), 22), "hospital3": ((5.6, 2.50, -2.85), (-1.4, 0.40, 0.9), 21),
    "garage1": ((7.2, 2.50, 4.8), (-1.4, -0.30, -1.5), 23), "garage2": ((-7.2, 2.45, 4.7), (2.0, -0.30, -1.8), 23), "garage3": ((-7.5, 2.55, -5.1), (1.6, -0.2, 0.7), 21), "garage4": ((7.5, 2.55, -5.1), (-1.6, -0.2, 0.7), 21),
    "apartment1": ((3.75, 2.40, 2.50), (-1.7, 0.45, -0.85), 21), "apartment2": ((-3.75, 2.35, 2.50), (1.9, 0.55, -1.0), 21),
    "park1": ((-8.6, 3.30, 5.9), (0.4, 0.55, -1.6), 24), "park2": ((8.3, 3.10, 5.4), (1.7, 0.70, -2.9), 23), "park3": ((8.2, 3.50, -7.3), (-0.4, 0.4, -1.2), 22),
})


# ---------------------------------------------------------------- hospital: triage failed, ward C was chained shut from outside
def room_hospital():
    K.materials()
    x0, z0, x1, z1, H = -6, -3.2, 6, 3.2, 2.9
    floor(x0, z0, x1, z1, "lino")
    K.tile_ceiling(x0, z0, x1, z1, H, .13, .08)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 12, H, "tilewhite", "paintgreen", 1.35, [(4.62, .95, 2.1, "wood")], band="enamel"), K.slab(S, 12, H, "tilewhite", "paintgreen", 1.35, [(10.0, 1.7, 2.2, "swing", "rustpaint", False, 24)], band="enamel")
    K.slab(W, 6.4, H, "tilewhite", "paintgreen", 1.35, band="enamel"), K.slab(E, 6.4, H, "tilewhite", "paintgreen", 1.35, [(4.4, 1.9, 2.25, "swing", "rustpaint", True)], band="enamel")
    for F, a, L in ((N, 0, 4.0), (N, 5.24, 12), (S, 0, 9.0), (W, 0, 6.4)):                               # bed bumpers
        box(F, (a, -.05, .84), (L, 0, .98), MATS["bench"], .012)
    quad(N @ T((4.62, -.03, 2.42)), 1.1, .30, "sg_records")
    # triage desk
    D = at(-4.35, -1.75)
    box(D, (-1.3, -.35, 0), (1.3, .35, 1.02), MATS["panelwhite"], .01), box(D, (-1.36, -.42, 1.02), (1.36, .42, 1.06), MATS["stainless"], .008), box(D, (-1.3, -.36, .08), (1.3, -.345, .22), MATS["stainless"])
    K.screen(D @ T((-.75, .12, 1.06)) @ RZ(172), "screen1", energy=0), papers(-4.1, -1.75, 1.065, 12, .22), put("clipboard", (-3.5, -1.8, 1.06, 20)), put("korean_public_payphone_01", N @ T((3.3, 0, 1.45)), wall=True)
    A.drop("medical_box", -3.4, -1.55, 100, (0, 0), 1.06, .6), A.corpse("sit_medic", -2.80, -1.70, 82, pool=1.0), A.mark(at(-3.02, -1.72, .62, 90), "spatter1", .5), put("metal_stool_01", (-4.6, -2.45), s=.58)
    A.picture(at(-5.95, -.6, 1.75, 90), "sg_triage", .74, 0, 0), A.mark(N @ T((1.75, -.01, 2.12)), "w_nobeds", 2.1, -2), A.picture(N @ T((3.95, 0, 1.75)), "poster0", .26, 4)
    quad(at(0.215, .2, 2.52, 90), 1.9, .38, "sg_emergency"), quad(at(0.2, .2, 2.52, -90), 1.9, .38, "sg_emergency")
    for z in (-.5, .9):
        tube([at(.2, z, 2.7).translation, at(.2, z, H).translation], .004, MATS["iron"])
    quad(E @ T((4.4, -.02, 2.55)), 1.5, .43, "sg_ward")
    # three bays behind curtains
    for i, x in enumerate((.35, 2.35, 4.3)):
        if i != 1:
            K.box(N @ T((x + 6, -.02, 1.55)), (-.45, -.03, -.10), (.45, 0, .10), MATS["stainless"], .01)
        A.curtain_rail(x + 1.0, -3.15, x + 1.0, -1.0, 2.1, "linen", (.0, .55) if i != 1 else (0, .95))
        A.curtain_rail(x - .95, -1.0, x + 1.0, -1.0, 2.1, "linen", ((.62, 1), (0, .30), (.7, 1))[i])
    A.hospital_bed(at(.35, -2.1)), A.corpse("supine_patient", .35, -2.12, 180, y=.60), A.mark(N @ T((6.35, -.03, 1.35)), "spatter0", .8)
    for y in (-.25, .45):                                                    # restraints
        tube([at(-.1, -2.1 + y, .62).translation, at(.12, -2.1 + y, .86).translation, at(.58, -2.1 + y, .86).translation, at(.80, -2.1 + y, .62).translation], .016, MATS["clothC"])
    A.iv_stand(-.42, -2.75, 10), A.hospital_bed(at(2.35, -2.1), bare=True), A.garment(2.35, -2.0, "linen", 15, .48, 1.5), A.iv_stand(3.05, -2.7)
    K.screen(at(3.0, -2.95, 1.05, 0), "screen0", .30, .23, 3), box(at(3.0, -2.9), (-.22, -.22, 0), (.22, .22, 1.05), MATS["stainless"], .01)
    # the last barricade in front of ward C
    A.hospital_bed(at(5.35, -.85, .47, 6) @ RY(84) @ T((0, 0, -.5)), bare=True), A.iv_stand(4.55, .1, -60, True), A.drop("tool_cart", 4.75, -2.45, 40, (0, 88), s=.8)
    A.mark(E @ T((2.35, -.02, 1.75)), "w_dontopen", 1.3, 3), A.mark(E @ T((4.4, -.02, 1.25)), "hands", 1.25, 4), A.mark(E @ T((5.75, -.02, 1.3)), "handdrag", .36, -5)
    A.trace(3.95, -.15, "drag0", .75, 98, length=3.0), A.trace(1.55, .30, "drag1", .7, 80, length=2.2), flat(5.1, .15, .006, 1.3, 1.0, "blood")
    # corridor used as a ward, then as a morgue
    A.hospital_bed(at(-1.9, .15, 0, 74)), body(at(-1.9, .15, .60, 74)), A.iv_stand(-2.95, .65, 30)
    for i in range(4):
        A.body_bag(-.35 + i * .68, 2.45 + rnd.uniform(-.06, .06), rnd.uniform(-5, 5))
    A.body_bag(2.6, 2.25, 82), A.body_bag(2.7, 2.62, 95, .24)
    K.seats(at(-5.72, 1.1, 0, 90), 3), A.drop("wheelchair_01", -3.3, 1.75, 40, (0, 82)), put("wheelchair_01", (4.9, 2.35, 0, -150))
    put("vintage_crutches_01", at(-5.72, 2.45, 0, 90) @ RX(-10)), put("trashbag", (-5.5, -.35)), A.drop("metal_trash_can", -2.75, -1.35, 30, (90, 0), s=.55)
    A.picture(W @ T((4.0, -.055, 1.62)), "sg_ad", 1.15, 0, 0), K.box(at(-5.99, -.85 + 0, 1.62, 90), (-.60, 0, -.35), (.60, .02, .35), MATS["ironplate"])
    papers(-2.9, .9, 0, 16, .7, ("doc0", "doc1", "doc2", "doc3")), papers(1.3, .9, 0, 8, .6), A.garment(-4.2, .7), A.garment(1.0, 1.35, "linen", s=1.3), A.garment(3.5, 1.3, "linen", s=1.2), A.glass_bits(-3.0, -1.0, 90, .4), A.glass_bits(3.0, -1.0, 70, .35)
    for _ in range(9):
        A.shoe(rnd.uniform(-4.5, 3.8), rnd.uniform(.4, 1.7), side=rnd.random() < .6)
    A.rubble(-.6, -.55, .35, .5, mat="ceil", wood=False), A.rubble(3.2, .9, .3, .4, mat="ceil", wood=False), debris(-2, 1.4, 0, 160, 1.6, "ceil", .014)
    flat(-3.6, 1.2, .004, 1.8, 1.3, "puddle"), flat(1.8, .6, .004, 1.5, 1.0, "puddle", 30)
    A.trace(-1.0, .95, "steps", .5, 250), A.trace(-3.4, 1.9, "steps", .5, 200)
    # light
    K.tube_light(at(-4.2, .4, H), 1.2, 1.0), K.tube_light(at(-1.4, .4, H), 1.2, 0, loose=34), K.tube_light(at(1.9, .4, H), 1.2, .55), K.tube_light(at(4.6, .6, H), 1.2, .12), K.tube_light(at(1.3, -2.1, H), 1.2, .16)
    K.beacon(E @ T((3.15, -.02, 2.45)) @ RX(90), 30), lamp("POINT", at(-4.4, -2.1, 2.25).translation, 34, (1, .72, .42), .1), lamp("AREA", at(-4.0, 4.6, 1.5).translation, 60, (.45, .62, 1.0), 1.4, aim=at(-3.4, 1.0, 0).translation)


# ---------------------------------------------------------------- car park: everyone tried to leave through one ramp
def pillar(x, z, H, no=""):
    F = at(x, z)
    box(F, (-.26, -.26, 0), (.26, .26, H), MATS["concgrey"], .02), box(F, (-.27, -.27, 0), (.27, .27, 1.05), MATS["rustpaint"], .02), box(F, (-.45, -.45, H - .25), (.45, .45, H), MATS["concgrey"], .02)
    for i in range(3):
        box(F, (-.275, -.275, .16 + i * .30), (.275, .275, .30 + i * .30), MATS["yellowline"], .02)
    for a in range(4):
        text(F @ RZ(a * 90) @ T((0, -.268, 1.65)), no, .34, MATS["yellowline"], depth=.001)


def room_garage():
    K.materials(), K.road_materials()
    x0, z0, x1, z1, H = -8, -5.6, 8, 5.2, 2.95
    floor(x0, z0, x1, z1, "garagefloor")
    A.torn_ceiling(x0, z0, x1, z1, H, "concgrey", [(-.9, .3, .9, .55)])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 16, H, "concgrey", None, gaps=[(2.6, 1.05, 2.1, "metal", "STAIRS B")]), K.slab(S, 16, H, "concgrey", None), K.slab(W, 10.8, H, "concgrey", None, gaps=[(6.4, 1.05, 2.1, "metal", "HOTEL")]), K.slab(E, 10.8, H, "concgrey", None, gaps=[(2.2, 1.6, 2.3, "grille"), (8.0, 1.7, 2.2, "swing", "rustpaint")])
    for x in (-4.6, 0.0, 4.6):
        pillar(x, -.9, H, "ABC"[int((x + 4.6) / 4.6)]), box(at(x, 0), (-.20, -5.2, H - .22), (.20, 5.6, H), MATS["concgrey"], .015)
    for x in (-7.0, -4.6, -2.3, 0, 2.3, 4.6, 6.9):
        K.parking_line(x, -5.4, x, -2.2)
    quad(S @ T((3.4, -.01, 1.75)), 1.1, 1.3, "sg_level"), quad(N @ T((8.0, -.01, 1.95)), .85, 1.0, "sg_level"), quad(E @ T((8.0, -.02, 2.52)), 1.6, .32, "sg_emergency"), quad(E @ T((2.2, -.02, 2.55)), 1.2, .48, "sg_park")
    # the family car: doors open, boot emptied, a message for someone who never came back
    K.car(at(-3.45, -3.55, 0, 184), MATS["cartan"]), A.mark(N @ T((4.75, -.01, 1.85)), "w_mom", 2.3, -2)
    A.luggage(-2.0, -2.0, 30, 5), put("football", (-1.55, -1.55), only="deflated"), put("rubber_duck_toy", (-2.45, -1.60, 0, 30), s=.45), A.shoe(-1.7, -2.4, s=.55), A.shoe(-2.9, -1.35, s=.55, side=True), A.trace(-2.9, -.5, "steps", .34, 70)
    # a driver who did not make the turn: car into pillar B, lights still on
    K.car(at(1.15, .35, 0, 208), MATS["carred"]), A.corpse("prone_man", 3.05, -.10, 112, pool=1.2), A.glass_bits(.35, -.5, 220, .45), debris(.1, -.75, 0, 90, .35, "concgrey", .05), flat(.6, .6, .004, 2.2, 1.6, "oilspill", 20), A.trace(3.55, .95, "drag1", .7, 150, length=1.6)
    A.rubble(-.9, .35, .5, 1.1, mat="concgrey", wood=False)
    for x in (-1.5, -1.15, -.55, -.25):
        wire([(x, H + .1, .1), (x + .05, H - .35, .2), (x + .18, H - .55, .35)], .009, "rust")
    lamp("SPOT", at(.52, -.95, .72).translation, 260, (1, .80, .55), .05, aim=at(-1.6, -4.6, .4).translation, angle=62, blend=.6), lamp("SPOT", at(-.55, -.15, .72).translation, 120, (1, .80, .55), .05, aim=at(-3.6, -2.4, .2).translation, angle=58, blend=.6)
    A.shaft((.35, .68, -1.0), (-1.3, .5, -5.2), .10, 1.1, (1, .82, .6), .22)
    put("covered_car", (5.75, -3.65, 0, 4)), K.car(at(2.45, -3.75, 0, 176), MATS["char"], burnt=True, lights=False), flat(2.4, -3.7, .004, 4.6, 5.4, "soot"), quad(N @ T((10.4, -.02, 1.8)), 3.4, 2.6, "soot")
    # police point at the lift lobby
    A.corpse("sit_cop", -7.68, 1.05, 92, pool=.9), A.mark(W @ T((4.15, -.02, 1.15)), "spatter2", .9), A.casings(-6.9, .9, 34, .4), A.bullets(W, 5.1, 1.5, 7, .25, .3)
    K.D.sawhorse(at(-5.7, 3.0, 0, 62)), K.D.sawhorse(at(-4.3, 3.9, 0, 15)), K.D.cone(at(-5.0, 2.1)), K.D.cone(at(-3.6, 3.2) @ T((0, 0, .16)) @ RX(90)), A.mark(S @ T((10.5, -.01, 1.75)), "w_bitten", 2.0, 2), quad(S @ T((13.0, -.01, 1.7)), .85, .60, "sg_quarantine")
    for x, z, a in ((4.35, 3.3, 50), (5.05, 3.75, 46), (3.6, 2.95, 55)):
        A.body_bag(x, z, a)
    A.mark(E @ T((6.35, -.01, 1.55)), "hands", 1.1, -3), put("portable_generator", (-7.3, 4.45, 0, 120)), put("Barrel_01", (7.45, 4.6)), put("old_tyre", (-7.3, -4.9)), put("old_tyre", (-7.25, -4.85, .2, 40)), put("metal_jerrycan", (3.95, -2.4, 0, 50)), put("korean_fire_extinguisher_01", (.45, -.9, 0, 30)), put("trashbag", (7.3, -5.1)), put("cardboard_box_01", (6.95, 2.4, 0, 20))
    papers(-2.6, 1.9, 0, 9, 1.0, ("newspaper", "doc0", "doc3")), papers(3.8, 1.2, 0, 7, .9), debris(0, 2.6, 0, 200, 3.2, "concgrey", .014), A.garment(4.6, 1.8), A.garment(-1.0, 3.4)
    flat(-1.8, 2.7, .003, 3.6, 2.2, "puddle"), flat(4.9, 1.0, .003, 2.6, 1.8, "puddle", 40), flat(6.4, -1.4, .0035, 1.6, 1.4, "oilspill")
    I.pipe_run([(-7.9, 2.62, 1.9), (7.9, 2.62, 1.9)], .07), I.pipe_run([(-7.9, 2.66, 2.25), (7.9, 2.66, 2.25)], .045, "enamelred"), I.pipe_run([(-2.35, 2.55, -5.4), (-2.35, 2.55, 5.0)], .06)
    for x in (-5, -1, 3, 7):
        cylinder(at(x, 2.25, 2.54), .012, .08, MATS["brass"], n=8)
    # lights
    K.tube_light(at(-5.6, .9, H), 1.3, 1.0, hang=.25, energy=105), K.tube_light(at(-.2, 3.3, H), 1.3, 0, hang=.25, loose=28), K.tube_light(at(4.9, 1.2, H), 1.3, .75, hang=.25, energy=105), K.tube_light(at(-3.4, -3.4, H), 1.3, .30, hang=.25, energy=70), K.tube_light(at(5.6, -4.0, H), 1.3, 0, hang=.25)
    lamp("AREA", at(9.0, -3.4 + .2, 2.2).translation, 90, (.45, .62, 1.0), 1.2, aim=at(5.0, -2.0, 0).translation), lamp("POINT", at(-7.2, -.9, 2.5).translation, 9, (1, .15, .1), .1), lamp("SPOT", at(-.9, .3, H + .4).translation, 120, (.5, .65, 1), .1, aim=at(-.9, .4, 0).translation, angle=80, blend=.7)


# ---------------------------------------------------------------- flat 304: dinner on the table, bathroom nailed shut from outside
def room_apartment():
    K.materials()
    x0, z0, x1, z1, H = -4.2, -2.9, 4.2, 2.9, 2.65
    floor(x0, z0, .9, z1, "floorwood"), floor(.9, z0, x1, z1, "linobrown"), box(at(.9, 0), (-.03, -2.9, 0), (.03, 2.9, .012), MATS["oldbrass"])
    A.torn_ceiling(x0, z0, x1, z1, H, "ceilwet", [(2.6, -.6, .65, .45)])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    I.wall(N, 5.1, H, "paperolive", [(1.9, 1.5, 1.3, "window", 1.0, .25, "curtain", 5)], dado=False), K.slab(N @ T((5.1, 0, 0)), 3.3, H, "tilesq", "paintcream", 1.5, [(2.35, .85, 2.05, "wood")])
    I.wall(W, 5.8, H, "paperolive", dado=False), K.slab(E, 5.8, H, "tilesq", "paintcream", 1.5), I.wall(S, 8.4, H, "paperolive", [(5.6, .95, 2.1, "wood", "304", 1)], dado=False)
    # bathroom door: boards, wardrobe pushed across, marks around the handle
    B = N @ T((7.45, 0, 0))
    for z, a in ((.55, 6), (1.05, -8), (1.5, 5), (1.9, -4)):
        box(B @ T((0, -.075, z)) @ RY(a), (-.72, -.014, -.075), (.72, .014, .075), MATS["bench"], .004)
    A.mark(B @ T((.02, -.10, 1.25)), "hands", .62, 5), A.trace(3.28, -2.25, "drag1", .5, 184, length=1.0), A.mark(N @ T((6.35, -.02, 1.95)), "w_let", 1.05, -4), flat(3.25, -2.55, .006, .9, .5, "blood")
    # the table is still laid for three
    ht = put("wooden_table_02", (-.35, .35, 0, 4), s=1.18)
    for i, (dx, dz, a) in enumerate(((-.48, .05, 90), (.02, -.30, 0), (.46, .02, -90))):
        P = at(-.35 + dx, .35 + dz, ht, a)
        cylinder(P, .105, .012, MATS["porcelain"], .115, 32), cylinder(P @ T((0, 0, .012)), .07, .008, MATS["earth"], .05, 20)
        for s in (-.15, .15):
            box(P @ T((s, 0, 0)), (-.006, -.09, 0), (.006, .09, .003), MATS["steel"], .002)
    A.drop("jug_01", -.10, .42, 30, (0, 88), ht), flat(.08, .48, ht + .002, .4, .26, "damp", 20), A.candles(-.42, .30, 3, .05, ht, 1.0, 8), put("wine_bottles_01", (-.62, .55, ht), only=[I.library("wine_bottles_01")[0][0].name])
    A.corpse("chair_man", -1.38, .40, 88, y=.02), put("dining_chair_02", (-1.42, .40, 0, 90)), A.mark(W @ T((2.5, -.02, 1.35)), "spatter1", 1.0), A.casings(-1.2, .9, 2, .1), A.mark(W @ T((1.15, -.02, 1.75)), "w_sorry", 1.15, 3)
    put("dining_chair_02", (-.30, -.42, 0, 8)), A.drop("dining_chair_02", .75, .75, -50, (-88, 0)), flat(-1.45, .5, .006, 1.1, .9, "blood")
    # living corner: static on the television, child's drawings
    put("vintage_cabinet_01", (-3.55, -2.45, 0, 20), s=.75), kit.box(at(-3.62, -1.62, 0, 52), (-.36, -.24, 0), (.36, .24, .52), MATS["panelwood"], .01)
    TV = at(-3.62, -1.62, .52, 52)
    put("Television_01", TV), quad(TV @ T((-.055, -.240, .245)), .34, .27, "tv_static"), lamp("AREA", TV @ Vector((-.05, -.34, .26)), 26, (.62, .78, 1.0), .35, aim=TV @ Vector((0, -3, -.6)))
    put("painted_wooden_sofa", (-3.7, 1.25, 0, 90), s=.72), A.garment(-3.55, 1.0, "clothB", 70, .36, 1.8), A.garment(-2.6, -.35, "linen", 30, s=1.6)
    for i, (x, z, w, t) in enumerate(((3.72, 1.62, .34, -4), (4.12, 1.40, .34, 5), (4.50, 1.68, .32, -7), (4.22, 1.86, .34, 3))):
        A.picture(W @ T((x, 0, z)), f"kid{i}", w, t)
    painting(W @ T((5.2, 0, 1.75)), .5, .6, "hanging_picture_frame_03", -9), A.mark(S @ T((4.4, -.01, 1.55)), "tally", .6, 2), A.picture(S @ T((3.7, 0, 1.6)), "calendar", .30, 3)
    put("football", (-2.35, 1.65)), put("rubber_duck_toy", (-2.7, 1.9, 0, 40), s=.45), A.shoe(-1.9, 2.1, s=.55), A.shoe(-1.72, 2.2, s=.55), put("cassette_player", (-2.1, -1.5, 0, 30))
    for i in range(10):
        box(at(rnd.gauss(-2.3, .35), rnd.gauss(.9, .3), 0, rnd.uniform(0, 90)), (-.035, -.035, 0), (.035, .035, .07), MATS[("enamelred", "clothB", "yellowline", "enamel")[i % 4]], .005)
    # wardrobe dragged to the front door and shoved away again
    put("painted_wooden_cabinet", (.05, 2.45, 0, 172)), A.trace(-.7, 2.25, "claws", .9, 90)
    # kitchen
    put("electric_stove", (3.86, -1.0, 0, -90), only=("stovetop", "sheet", "oven", "door", "knob"), skip=("wdg", "hinge")), put("pot_enamel_01", (3.82, -1.05, .87, 40))
    for z in (-.15, .55, 1.25):
        box(at(3.9, z, 0, -90), (-.345, -.30, .08), (.345, .30, .86), MATS["panelwhite"], .008), box(at(3.9, z, 0, -90), (-.31, -.312, .14), (.31, -.295, .66), MATS["panelwhite"], .01), box(at(3.9, z, 0, -90), (-.05, -.33, .72), (.05, -.31, .735), MATS["steel"], .004)
    box(at(3.9, .55, .86, -90), (-1.06, -.32, 0), (1.06, .30, .035), MATS["marbletop"], .006), box(at(3.88, .55, .87, -90), (-.24, -.20, .012), (.24, .20, .03), MATS["stainless"], .01)
    tube([at(4.12, .55, .9).translation, at(4.12, .55, 1.14).translation, at(3.95, .55, 1.16).translation, at(3.92, .55, 1.10).translation], .012, MATS["chrome"])
    for z in (-.15, .55, 1.25):                                              # wall cupboards, one torn open
        C = at(4.02, z, 1.55, -90)
        box(C, (-.345, -.16, 0), (.345, .16, .72), MATS["panelwhite"], .006)
        if z != .55:
            box(C, (-.32, -.175, .03), (.32, -.155, .69), MATS["panelwhite"], .008)
        else:
            box(C, (-.31, -.165, .04), (.31, -.158, .68), MATS["black"]), box(C @ T((-.33, -.16, 0)) @ RZ(-70) @ RY(7), (0, -.012, .02), (.62, .006, .68), MATS["panelwhite"], .008)
    F = at(3.80, 2.25, 0, -90)                                                 # refrigerator, door hanging open
    box(F, (-.33, -.30, .06), (.33, .34, 1.62), MATS["enamel"], .04), box(F, (-.28, -.305, .12), (.28, -.298, 1.55), MATS["black"]), box(F @ T((.33, -.30, 0)) @ RZ(-62), (-.66, -.07, .06), (0, 0, 1.62), MATS["enamel"], .035)
    for i in range(8):
        A.drop(*(("can_rusted", "russian_food_cans_01", "oil_tin", "bleach_bottle")[i % 4],), rnd.gauss(2.6, .5), rnd.gauss(.8, .5), rnd.uniform(0, 360), (90, 0), only=None if i % 4 != 1 else [I.library("russian_food_cans_01")[1][0].name])
    I.typewriter(at(3.84, 1.30, .895, -84)), put("wooden_military_crate", (2.10, 2.52, 0, 178), s=1.05)   # someone wrote here for as long as they could
    A.glass_bits(3.0, .3, 120, .4), A.rubble(2.5, -.55, .42, .9), papers(1.6, 1.2, 0, 8, .6, ("newspaper", "doc0", "doc1")), papers(-2.0, .4, 0, 6, .6), debris(0, 0, 0, 160, 2.2, size=.013), put("trashbag", (1.25, -2.5), s=.8), put("cardboard_box_01", (1.95, -2.55, 0, 14))
    wire([(2.55, H + .1, -.7), (2.6, 1.9, -.62), (2.5, 1.6, -.6)], .007)
    I.ceiling_lamp(at(-.35, .35, H), .55, True, 40), lamp("POINT", at(-3.0, 1.9, 2.2).translation, 13, (1, .74, .46), .3), lamp("POINT", at(2.2, 1.2, 2.3).translation, 12, (.8, .88, 1), .4), A.shaft((-2.3, 2.0, -2.8), (-1.0, 0, -.4), .5, .85, strength=.10), lamp("SPOT", at(-3.1, -7.0, 4.4).translation, 5200, (.42, .60, 1.0), .06, aim=at(-1.6, -.9, .3).translation, angle=26, blend=.3), sky((-3.6, 3.7, .2), (-.8, 3.75, 3.2))
    lamp("SPOT", at(2.6, -.6, H + .38).translation, 130, (.5, .65, 1), .08, aim=at(2.5, -.5, 0).translation, angle=85, blend=.7), lamp("POINT", F @ Vector((0, -.45, 1.2)), 5, (.7, .9, 1), .1), lamp("POINT", at(2.7, -1.7, 2.1).translation, 26, (1, .72, .45), .15)


# ---------------------------------------------------------------- park: the dead were buried here until there was nobody left to dig
def cross(x, z, rot, h=.85, lean=0, name=None):
    M = at(x, z, -.05, rot) @ RY(lean) @ RX(rnd.uniform(-6, 6))
    box(M, (-.035, -.018, 0), (.035, .018, h), MATS["bench"], .004), box(M @ T((0, -.03, h * .72)) @ RY(rnd.uniform(-7, 7)), (-.24, -.012, -.035), (.24, .012, .035), MATS["bench"], .004)
    if name:
        text(M @ T((0, -.045, h * .72)), name, .062, MATS["ink"], depth=.001)


def mound(x, z, rot=0, l=1.9, w=.8, h=.24, hollow=False):
    n, k = 34, 20
    v = []
    for i in range(n + 1):
        for j in range(k + 1):
            a, b = i / n * 2 - 1, j / k * 2 - 1
            e = max(0, 1 - abs(a) ** 3) * max(0, 1 - abs(b) ** 2.4)
            hh = h * e if not hollow else h * 1.5 * max(0, 1 - ((abs(b) - .78) / .30) ** 2) * (1 - abs(a) ** 5)
            v.append((b * w * .72, a * l * .56, hh + (.045 * math.sin(9 * a + 5 * b + x) * math.sin(11 * b - 4 * a) + .02 * math.sin(31 * a + 17 * b)) * min(1, e * 3) - .01))
    o = kit.mesh("mound", v, [(i * (k + 1) + j, i * (k + 1) + j + 1, (i + 1) * (k + 1) + j + 1, (i + 1) * (k + 1) + j) for i in range(n) for j in range(k)], at(x, z, 0, rot), MATS["mud"], True)
    o.modifiers.new("s", "SUBSURF").render_levels = 1
    if hollow:
        flat(x, z, .012, w * .62, l * .92, "hole", rot)
    debris(x, z, 0, 90, w * .7, "earth", .035)


def fence(x0, z0, x1, z1, h=1.7, gaps=()):
    L, a = math.hypot(x1 - x0, z1 - z0), -math.degrees(math.atan2(z1 - z0, x1 - x0))
    F, n = at(x0, z0, 0, a), int(L / .16)
    for z in (.18, h - .28):
        box(F, (0, -.015, z), (L, .015, z + .035), MATS["iron"])
    for i in range(n + 1):
        x = i * L / n
        if any(abs(x - g) < w for g, w in gaps):
            continue
        cylinder(F @ T((x, 0, 0)), .010, h, MATS["iron"], n=6), cylinder(F @ T((x, 0, h)), .018, .07, MATS["iron"], .001, 6)
    for i in range(int(L / 2.6) + 1):
        box(F @ T((min(L, i * 2.6), 0, 0)), (-.05, -.05, 0), (.05, .05, h + .15), MATS["iron"], .008)


def subway_entrance(M, w=2.2):
    """Stairs going down inside a tiled parapet; the opening faces M's -y."""
    for s in (-1, 1):
        box(M, (s * (w / 2 + .12) - .12, 0, 0), (s * (w / 2 + .12) + .12, 3.0, .95), MATS["tilesq"], .01), box(M, (s * (w / 2 + .12) - .15, -.04, .95), (s * (w / 2 + .12) + .15, 3.05, 1.02), MATS["concgrey"], .01)
        box(M, (s * (w / 2 + .12) - .06, -.06, 0), (s * (w / 2 + .12) + .06, .06, 2.75), MATS["iron"], .01)
    box(M, (-w / 2 - .24, 3.0, 0), (w / 2 + .24, 3.2, .95), MATS["tilesq"], .01), box(M, (-w / 2, .02, .004), (w / 2, 3.0, .02), MATS["hole"])
    for i in range(3):                                                        # first steps, then darkness
        box(M, (-w / 2, .02 + i * .28, .02 - i * .0), (w / 2, .05 + i * .28, .026), MATS["concgrey"])
    box(M, (-w / 2 - .30, -.10, 2.35), (w / 2 + .30, .10, 3.02), MATS["iron"], .02), quad(M @ T((0, -.115, 2.68)), w + .45, .56, "sg_subway_lit")
    for s in (-1, 1):
        cylinder(M @ T((s * (w / 2 + .12), 0, 2.75)), .02, .35, MATS["iron"], n=10), I.lathe(M @ T((s * (w / 2 + .12), 0, 3.05)), [(0, .34), (.10, .30), (.15, .17), (.12, .05), (.05, 0)], MATS["opal" if s < 0 else "opaloff"], 24)
    lamp("POINT", M @ Vector((-w / 2 - .12, -.35, 3.1)), 46, (1, .72, .42), .14), lamp("AREA", M @ Vector((0, -.4, 2.6)), 26, (.75, .85, 1), .9, aim=M @ Vector((0, -2.2, 0)))


def room_park():
    K.materials(), K.road_materials()
    x0, z0, x1, z1 = -10, -8, 10, 8
    floor(-26, -26, 26, 12, "leafground")
    flat(-3.4, 1.35, .010, 13.0, 2.2, "crackfloor", 6), flat(4.2, -2.3, .012, 7.2, 2.2, "crackfloor", 52), flat(0, -.8, .014, 5.4, 5.4, "crackfloor")
    # basin with the angel: names, photographs, candles
    P = at(0, -.9)
    I.lathe(P, [(1.55, 0), (1.55, .34), (1.62, .36), (1.62, .44), (1.30, .44), (1.28, .16), (0, .16)], MATS["stonecarved"], 48), cylinder(P, 1.29, .27, MATS["waterflood"], n=48)
    I.lathe(P, [(.42, .2), (.40, .75), (.50, .80), (.50, .88), (0, .88)], MATS["stonecarved"], 32), put("gothic_statue", P @ T((0, 0, .88)) @ RZ(0), s=.95)
    for i in range(34):
        a, q = rnd.uniform(2.9, 6.5), rnd.uniform(1.75, 2.35)
        x, z = q * math.cos(a), -.9 - q * math.sin(a)
        k = i % 5
        if k < 2:
            quad(at(x, z, .10, -math.degrees(-a) + 90 + rnd.uniform(-20, 20)) @ RX(-28), .17, .215, f"photo{i % 6}")
        elif k == 2:
            A.candles(x, z, 3, .06, 0, .75, 0)
        elif k == 3:
            for j in range(6):
                b = at(x, z, .05, rnd.uniform(0, 360)) @ RX(80)
                tube([b.translation, b @ Vector((0, 0, .26))], .003, MATS["wreath"]), I.lathe(b @ T((0, 0, .24)), [(0, 0), (.022, .012), (.026, .035), (0, .045)], MATS["petalR" if i % 2 else "petalW"], 9)
        else:
            put("wooden_lantern_01", (x, z, 0, rnd.uniform(0, 90)), s=.8)
    for a in (3.5, 4.4, 5.4, 6.1):
        lamp("POINT", at(2.0 * math.cos(a), -.9 - 2.0 * math.sin(a), .30).translation, 16, (1, .50, .17), .06)
    # graves, dug faster and faster; one was opened from below
    names = ("ELLEN", "R. MOSS", "TOM", "JUNE", "?", "?", "", "", "")
    for i in range(9):
        x, z = -5.9 + (i % 5) * 1.32 + rnd.uniform(-.1, .1), -4.1 - (i // 5) * 2.35 + rnd.uniform(-.12, .12)
        op = i == 2
        mound(x, z, rnd.uniform(-7, 7), hollow=op)
        if not op:
            cross(x, z - 1.05, rnd.uniform(-10, 10), rnd.uniform(.7, .95), rnd.uniform(-9, 9), names[i])
        else:
            cross(x + .75, z - .5, 70, .8, 82, names[i]), A.trace(x + .1, z + 1.75, "drag0", .75, 176, length=1.9), A.garment(x + .15, z + .9, "linen", s=1.6), A.trace(x + .2, z + 2.6, "steps", .5, 200)
    mound(1.15, -5.0, 20, 1.7, .9, .55), put("rusted_spade_01", at(1.05, -4.85, .30) @ RX(-16)), A.corpse("sit_worker", 1.75, -4.25, -28, pool=.8), body(at(2.95, -5.2, 0, 68)), body(at(3.6, -5.9, 0, 80)), A.body_bag(3.0, -6.4, 75), A.body_bag(2.4, -6.0, 60)
    # quarantine line across the lawn
    for x, z, r in ((.8, 4.45, 12), (2.7, 4.75, -8)):
        K.D.sawhorse(at(x, z, 0, r))
    quad(at(.35, 4.35, 1.05, -48), .76, .54, "sg_quarantine"), K.D.bench(at(-3.6, 3.0, 0, 176)), A.corpse("slump_woman", -3.75, 3.02, 176, y=.02), K.D.bench(at(3.05, 1.35, 0, 30)), A.luggage(-2.2, 2.55, 20, 4), A.garment(-4.9, 1.0), A.shoe(-1.5, 1.6), A.shoe(-.9, 2.1, side=True)
    # swings
    G = at(6.6, -.6, 0, 18)
    for s in (-1, 1):
        for y in (-.75, .75):
            tube([G @ Vector((s * 1.6, y, 0)), G @ Vector((s * 1.45, 0, 2.25))], .035, MATS["rustpaint"])
    tube([G @ Vector((-1.5, 0, 2.25)), G @ Vector((1.5, 0, 2.25))], .035, MATS["rustpaint"])
    for x, sw in ((-.65, -.55), (.65, 0)):
        for dx in (-.2, .2):
            K.chain(G @ Vector((x + dx, 0, 2.22)), G @ Vector((x + dx, sw, .50 + abs(sw) * .12)), 0, .012)
        if sw:
            box(G @ T((x, sw, .48 + abs(sw) * .12)) @ RX(-14), (-.24, -.09, 0), (.24, .09, .025), MATS["bench"], .005)
    subway_entrance(at(6.6, -4.7, 0, -8))
    # gate and fence
    fence(-10, -8.6, 10, -8.6, 1.9, [(6, .5), (13.4, .4)]), fence(-10, 7.6, -10, -8.6, 1.9, [(6.2, 1.7)]), fence(10, -8.6, 10, 7.6, 1.9)
    for z in (-.35, 3.2):
        box(at(-10, z), (-.28, -.28, 0), (.28, .28, 2.5), MATS["wornbrick"], .02), box(at(-10, z), (-.34, -.34, 2.5), (.34, .34, 2.64), MATS["concgrey"], .02)
    put("large_iron_gate", at(-9.0, .3, 0, 60), only="left_door"), A.drop("large_iron_gate", -8.0, 2.7, 80, (88, 0), only="right_door")
    # vegetation
    for i, (x, z, h) in enumerate(((-7.6, -2.0, 7.5), (-4.6, -9.6, 9), (4.4, -8.0, 8.5), (8.9, 1.6, 7.5), (-9.4, 9.2, 7), (1.0, -11, 10), (-9.6, -11.5, 9), (9.0, -10.5, 10), (-1.5, 6.6, 7))):
        K.bare_tree(x, z, h, i + 3)
    for i in range(20):
        a = rnd.uniform(0, 6.283)
        x, z = 9.1 * math.cos(a), -1.5 + 6.4 * math.sin(a)
        if -9 < x < 9.5 and not (4.5 < x < 9 and -8 < z < -2.5) and not (x < -6 and -1 < z < 4) and not (z > 3.4 and abs(x) > 5):
            put("shrub_02", (x, z, 0, rnd.uniform(0, 360)), only=f"_{'abcd'[i % 4]}_LOD0", s=rnd.uniform(.5, .9), mat="bark" if i % 3 else None)
    for i in range(26):
        x, z = rnd.uniform(-8.5, 8.5), rnd.uniform(-7.5, 5)
        put("dry_branches_medium_01", (x, z, 0, rnd.uniform(0, 360)), only=f"_{'abc'[i % 3]}", s=rnd.uniform(.5, .9))
    papers(-.6, 1.4, .016, 12, 1.4, ("doc0", "doc2", "newspaper")), debris(0, 0, 0, 260, 5.0, "earth", .02), put("trashbag", (-6.9, 3.3)), put("metal_trash_can", (-2.35, 3.1), s=.9)
    # lamps: one works
    for x, z, on in ((-6.35, .35, True), (3.6, 2.6, False), (3.4, -3.6, False)):
        cylinder(at(x, z), .09, .5, MATS["iron"], .06, 14), cylinder(at(x, z, .5), .045, 2.5, MATS["iron"], .035, 14), I.lathe(at(x, z, 3.0), [(.05, 0), (.13, .06), (.17, .30), (.19, .32), (.05, .46), (0, .52)], MATS["opal" if on else "opaloff"], 8)
        if on:
            lamp("POINT", at(x, z, 2.9).translation, 330, (1, .66, .34), .16)
    # city beyond the fence, burning
    for i in range(15):
        w, h, x = rnd.uniform(4, 7), rnd.uniform(9, 20), -30 + i * 4.3
        B = at(x, -24 - rnd.uniform(0, 5))
        box(B, (-w / 2, 0, 0), (w / 2, 4, h), MATS["wornbrick" if i % 2 else "concgrey"])
        for a in range(int(w / 1.5)):
            for b in range(int(h / 2.6)):
                q = rnd.random()
                box(B, (-w / 2 + .45 + a * 1.5, -.05, 1.2 + b * 2.6), (-w / 2 + 1.25 + a * 1.5, .02, 2.6 + b * 2.6), MATS["winlit" if q < .03 else "hole"])
    for x, z, r in ((-14, -21, 2600), (15, -22, 1500)):
        lamp("POINT", at(x, z, 5).translation, r, (1, .32, .08), 1.2)
    lamp("SUN", at(0, 0, 20).translation, .16, (.48, .62, 1.0), .02, aim=at(5, -7, 0).translation), lamp("AREA", at(-6, 9, 9).translation, 520, (.42, .56, .85), 7, aim=at(0, -2, 0).translation)


I.ROOMS.update(hospital=room_hospital, garage=room_garage, apartment=room_apartment, park=room_park)
I.WEATHER.update(hospital=dict(dust=.45, grime=.7, fade=.38), garage=dict(dust=.5, grime=.95, fade=.3), apartment=dict(dust=.6, grime=.65, fade=.38), park=dict(dust=.05, grime=.9, fade=.35))
