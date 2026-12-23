"""Side rooms: the places off the main road that have to be searched. Marlowe's diner and its kitchen, Corvin's pharmacy, the
hotel's second floor (corridor, 203, manager), flat 301, the captain's office, hospital records, the pump room and Voss's office."""
import math

import aftermath as A
import interiors as I
import kit
import sets as K
from interiors import RX, RY, at, body, book_row, debris, flat, floor, lathe, painting, papers, pipe_run, put, quad, tube, wall_frame, wire
from kit import MATS, RZ, T, box, cylinder, lamp, plain, rnd, text
from mathutils import Matrix, Vector
from rooms_civic import extras
from rooms_deep import bottles, oxygen, ward_extras

I.CAMERAS.update({
    "diner1": ((4.6, 2.75, 3.1), (-1.6, 0.55, -0.7), 21), "diner2": ((-4.6, 2.75, 3.1), (1.6, 0.55, -0.7), 21), "diner3": ((4.75, 2.75, -3.2), (0.6, 0.45, -0.1), 19),
    "kitchen1": ((3.6, 2.65, 2.6), (-1.0, 0.5, -0.9), 20), "kitchen2": ((-3.6, 2.65, 2.6), (0.8, 0.5, -0.9), 20), "kitchen3": ((-1.35, 2.25, -2.85), (-3.3, 0.35, -1.5), 16),
    "drug1": ((3.6, 2.70, 2.9), (-1.2, 0.5, -0.8), 20), "drug2": ((-3.6, 2.70, 2.9), (1.0, 0.5, -0.8), 20),
    "upper1": ((4.9, 2.40, 0.80), (-1.5, 0.50, -0.15), 20), "upper3": ((-1.2, 2.40, 0.85), (4.6, 0.45, -0.2), 20), "upper2": ((-5.6, 2.35, 0.85), (1.5, 0.55, -0.10), 21),
    "r203a1": ((2.85, 2.35, 2.15), (-1.0, 0.5, -0.8), 19), "r203a2": ((-2.85, 2.35, 2.15), (0.9, 0.5, -0.8), 19),
    "r206a1": ((2.85, 2.35, 2.15), (-1.0, 0.5, -0.8), 19), "r206a2": ((-2.85, 2.35, 2.15), (0.9, 0.5, -0.8), 19),
    "flat1": ((3.05, 2.35, 2.35), (-1.0, 0.5, -0.8), 19), "flat2": ((-3.05, 2.35, 2.35), (0.9, 0.5, -0.8), 19),
    "chief1": ((3.35, 2.75, 2.55), (-1.1, 0.5, -0.8), 20), "chief2": ((-3.35, 2.75, 2.55), (1.0, 0.5, -0.8), 20),
    "records1": ((3.6, 2.55, 2.6), (-1.2, 0.5, -0.8), 20), "records2": ((-3.6, 2.55, 2.6), (1.0, 0.5, -0.8), 20), "records3": ((-1.95, 2.72, -2.88), (-1.6, 0.35, 0.2), 16),
    "pump1": ((3.4, 2.80, 2.4), (-1.1, 0.4, -0.7), 20), "pump2": ((-3.4, 2.80, 2.4), (1.1, 0.4, -0.7), 20),
    "voss1": ((2.65, 2.50, 2.05), (-0.9, 0.5, -0.7), 19), "voss2": ((-2.65, 2.50, 2.05), (0.9, 0.5, -0.7), 19),
})


def side_extras():
    ward_extras()
    for n, c, e in (("neonred", (1, .06, .05), 9), ("neonblue", (.08, .35, 1), 9), ("neongreen", (.08, 1, .4), 7), ("sodium", (1, .62, .28), 30)):
        plain(n, c, .4, emit=e)
    plain("vinylred", (.20, .015, .012), .28, coat=.5), plain("formica", (.44, .40, .30), .25, coat=.4), plain("feltgreen", (.025, .09, .05), .9), plain("safesteel", (.09, .10, .09), .38, .8, coat=.2), plain("dialwhite", (.62, .60, .54), .4)


def moon(x, z, y, tx, tz, e=90, size=1.0):
    lamp("AREA", at(x, z, y).translation, e, (.45, .62, 1.0), size, aim=at(tx, tz, 0).translation)


def pendant(x, z, H, y=2.05, e=60, lit=True, col=(1, .70, .40)):
    M = at(x, z, y)
    tube([at(x, z, H).translation, at(x, z, y + .16).translation], .006, MATS["black"]), lathe(M, [(.03, .18), (.05, .15), (.20, 0), (.21, -.01), (.19, 0), (.04, .13)], MATS["enamelred"], 28), cylinder(M @ T((0, 0, .02)), .045, .05, MATS["bulb" if lit else "opaloff"], n=14)
    if lit:
        lamp("SPOT", at(x, z, y - .02).translation, e * 2.2, col, .06, aim=at(x, z, 0).translation, angle=135, blend=.7), lamp("POINT", at(x, z, y + .22).translation, e * .16, col, .12)


def booth(x, z, rot=0):
    """Table between two benches; the benches face each other along local x."""
    M = at(x, z, 0, rot)
    box(M, (-.36, -.52, .70), (.36, .52, .745), MATS["formica"], .012), box(M, (-.365, -.525, .695), (.365, .525, .705), MATS["chrome"]), cylinder(M, .045, .70, MATS["chrome"], n=16), cylinder(M, .22, .02, MATS["chrome"], n=22)
    for s in (-1, 1):
        box(M, (s * .78 - .24, -.55, 0), (s * .78 + .24, .55, .30), MATS["panelwood"], .01), box(M, (s * .78 - .25, -.55, .30), (s * .78 + .25, .55, .46), MATS["vinylred"], .05), box(M, (s * 1.0 - .06, -.55, .40), (s * 1.0 + .06, .55, 1.02), MATS["vinylred"], .05)


# ---------------------------------------------------------------- Marlowe's diner: the last hot meal on Cannery Street
def room_diner():
    side_extras()
    x0, z0, x1, z1, H = -5, -3.5, 5, 3.5, 3.1
    floor(x0, z0, x1, z1, "checker"), A.torn_ceiling(x0, z0, x1, z1, H, "ceil", [(1.9, .2, .55, .4)])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 10, H, "tilesq", "paintcream", 1.3, [(8.9, .95, 2.1, "swing", "rustpaint")], band="enamelred"), K.slab(S, 10, H, "tilesq", "paintcream", 1.3, band="enamelred"), K.slab(E, 7, H, "tilesq", "paintcream", 1.3, [(1.5, .85, 2.05, "wood")], band="enamelred")
    K.slab(W, 7, H, "tilesq", "paintcream", 1.0, [(2.0, 1.2, 2.2, "glass")], band="enamelred")
    # street window beside the door: neon from outside bleeds in
    G = W @ T((4.6, 0, 0))
    box(G, (-1.35, -.03, 1.0), (1.35, .02, 2.45), MATS["hole"]), box(G, (-1.3, -.035, 1.05), (1.3, -.03, 2.4), MATS["dirtyglass"])
    for x in (-1.35, 0, 1.35):
        box(G, (x - .04, -.06, .98), (x + .04, 0, 2.47), MATS["chrome"], .005)
    text(G @ T((0, -.07, 1.95)), "SRH 42 NEPO", .30, MATS["neonblue"], neon=True), lamp("AREA", G @ Vector((0, -.25, 1.8)), 34, (.25, .45, 1), 1.6, aim=G @ Vector((0, -3, .3)))
    # counter: a long L, stools, back shelf with a mirror
    C = at(-1.1, -1.55)
    box(C, (-2.9, -.30, 0), (2.9, .30, 1.0), MATS["stainless"], .01), box(C, (-2.96, -.38, 1.0), (2.96, .36, 1.05), MATS["formica"], .015), box(C, (-2.96, -.385, .985), (2.96, -.37, 1.045), MATS["chrome"], .004)
    for i in range(15):
        box(C, (-2.85 + i * .40, -.315, .06), (-2.83 + i * .40, -.30, .94), MATS["chrome"])
    for i in range(7):
        if i == 4:
            continue
        s = at(-3.6 + i * .80, -.78)
        cylinder(s, .035, .66, MATS["chrome"], n=14), cylinder(s, .17, .02, MATS["chrome"], n=22), cylinder(s @ T((0, 0, .66)), .185, .09, MATS["vinylred"], n=26)
    for z in (1.42, 1.82):
        box(N, (.5, -.28, z), (7.4, 0, z + .03), MATS["panelwood"], .004), bottles(N @ T((2.3, -.14, z + .03)), 3.2, 17, .27), bottles(N @ T((5.8, -.14, z + .03)), 2.8, 13, .27)
    box(N, (.5, -.02, 1.86), (7.4, -.01, 2.5), MATS["mirror"]), box(N, (.4, -.55, 0), (7.5, 0, .92), MATS["stainless"], .01), quad(N @ T((3.9, -.03, 2.78)), 1.6, .30, "sg_duty")
    put("CashRegister_01", C @ T((2.45, .0, 1.05)) @ RZ(170), s=.9), put("vintage_microwave", N @ T((6.6, -.28, .92))), put("vintage_electric_kettle", N @ T((1.2, -.28, .92))), put("tea_set_01", N @ T((3.4, -.28, .92)), s=.8)
    for i in range(6):
        P = C @ T((-2.4 + i * .8, -.12 + rnd.uniform(-.05, .05), 1.05))
        cylinder(P, .10, .012, MATS["porcelain"], .115, 28), cylinder(P @ T((.18, 0, 0)), .036, .085, MATS["porcelain"], .042, 20)
        if i in (1, 4):
            cylinder(P @ T((0, 0, .012)), .06, .02, MATS["earth"], .045, 16)
    papers(-1.0, -1.6, 1.055, 5, .5, ("newspaper", "doc0"))
    # booths along the south wall; the officer in the last one
    for x in (-2.7, -.2, 2.35):
        booth(x, 2.85)
    A.corpse("prone_cop", 3.75, .35, 150, pool=1.4), A.mark(E @ T((4.4, -.03, 1.25)), "spatter1", 1.0), A.casings(3.4, 1.0, 40, .5), A.bullets(E, 4.6, 1.5, 9, .4, .3), A.trace(2.6, .0, "drag0", .8, 100, length=2.2)
    A.corpse("sit_woman", -4.35, -2.95, 20, pool=.8), A.corpse("prone_man", -1.7, .55, 72, pool=1.1), A.garment(-3.0, .5), A.shoe(-.4, .9), A.shoe(.6, .3, side=True)
    # jukebox still lit
    J = at(4.62, 2.45, 0, -90)
    box(J, (-.42, -.28, 0), (.42, .28, 1.15), MATS["panelwood"], .05), lathe(J @ T((0, -.27, 1.05)) @ RX(90), [(0, 0), (.42, 0), (.42, .54), (0, .54)], MATS["panelwood"], 36), box(J, (-.30, -.30, .30), (.30, -.27, .95), MATS["black"], .01)
    for s in (-1, 1):
        box(J, (s * .36 - .035, -.31, .18), (s * .36 + .035, -.275, 1.10), MATS["neonred" if s < 0 else "sodium"], .015)
    quad(J @ T((0, -.31, .72)), .5, .32, "vending"), lamp("POINT", J @ Vector((0, -.6, .8)), 9, (1, .35, .15), .2)
    A.picture(E @ T((3.3, -.03, 1.9)), "poster1", .42, -3, 0), A.mark(N @ T((9.0, -.12, 1.3)), "hands", .8, 4), A.picture(S @ T((5.0, -.03, 1.95)), "poster2", .5, 2, 0)
    A.glass_bits(-3.9, 1.2, 260, .5), A.glass_bits(-1.6, -.2, 120, .5), A.drop("dining_chair_02", 1.35, .7, 30, (88, 0)), A.rubble(1.9, .2, .30, .45, mat="ceil", wood=False), papers(0, .8, .002, 22, 1.9, ("newspaper", "doc0", "doc1")), debris(0, .4, 0, 180, 2.2, "ceil", .013), flat(1.7, .5, .004, 2.0, 1.2, "puddle"), flat(-3.6, 1.6, .004, 1.8, 1.2, "puddle", 30)
    pendant(-2.9, -1.4, H, 2.15, 70), pendant(-.6, -1.4, H, 2.15, 60), pendant(1.4, -1.4, H, 1.9, 0, False), pendant(2.35, 2.75, H, 2.0, 50), pendant(-2.7, 2.75, H, 2.0, 34)
    K.tube_light(at(3.7, -.4, H), 1.2, .55), moon(-4.2, 2.6, 2.8, 0, 0, 40)


# ---------------------------------------------------------------- the diner's kitchen and its cold room
def room_kitchen():
    side_extras()
    x0, z0, x1, z1, H = -4, -3, 4, 3, 2.9
    floor(x0, z0, x1, z1, "tiledirty"), K.tile_ceiling(x0, z0, x1, z1, H, .10, .0)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 8, H, "tilewhite", "paintcream", 1.9), K.slab(S, 8, H, "tilewhite", "paintcream", 1.9, [(1.5, .95, 2.1, "swing", "rustpaint")]), K.slab(W, 6, H, "tilewhite", "paintcream", 1.9), K.slab(E, 6, H, "tilewhite", "paintcream", 1.9, [(1.0, .95, 2.05, "metal", "YARD")])
    # cold room: insulated panels, the door hangs open
    box(at(-1.15, -1.75), (-.07, -1.10, 0), (.07, 1.25, 2.45), MATS["panelwhite"], .01), box(at(-3.55, -.60), (-.45, -.07, 0), (.45, .07, 2.45), MATS["panelwhite"], .01), box(at(-1.55, -.60), (-.42, -.07, 0), (.42, .07, 2.45), MATS["panelwhite"], .01), box(at(-2.6, -.60), (-.55, -.07, 2.1), (.65, .07, 2.45), MATS["panelwhite"], .01)
    D = at(-3.08, -.52, 0, -100)
    box(D, (0, -.06, .02), (1.08, .06, 2.08), MATS["stainless"], .02), box(D, (.90, -.12, .95), (1.0, -.05, 1.25), MATS["chrome"], .02)
    tube([at(-3.9, -1.9, 2.25).translation, at(-1.25, -1.9, 2.25).translation], .02, MATS["chrome"])
    for x, h in ((-3.4, .95), (-2.6, 1.1), (-1.75, .8)):
        tube([at(x, -1.9, 2.25).translation, at(x, -1.9, 1.95).translation], .008, MATS["chrome"]), lathe(at(x, -1.9, 1.95 - h), [(0, 0), (.10, .05), (.17, h * .35), (.15, h * .7), (.06, h * .95), (0, h)], MATS["clothC"], 20), flat(x, -1.9, .005, .7, .5, "blood")
    lamp("AREA", at(-2.6, -2.0, 2.4).translation, 26, (.6, .85, 1), .8, aim=at(-2.6, -1.6, 0).translation), A.mark(at(-1.22, -1.9, 1.2, -90), "hands", 1.0, 4), A.body_bag(-3.35, -2.6, 88)
    # range, hood and fryers along the north wall
    R = N @ T((5.35, -.36, 0))
    box(R, (-1.1, -.34, .10), (1.1, .34, .90), MATS["ironplate"], .01), box(R, (-1.12, -.36, .90), (1.12, .34, .94), MATS["black"], .006), box(R @ T((0, .05, 1.85)), (-1.25, -.42, 0), (1.25, .31, .5), MATS["stainless"], .02)
    for i in range(3):
        for j in range(2):
            cylinder(R @ T((-.72 + i * .72, -.16 + j * .32, .94)), .12, .018, MATS["iron"], n=22)
        box(R, (-1.02 + i * .70, -.36, .22), (-.40 + i * .70, -.335, .72), MATS["stainless"], .01)
    put("pot_enamel_01", R @ T((-.72, .14, .96))), put("vintage_electric_kettle", R @ T((.70, .14, .96))), cylinder(R @ T((0, -.14, .958)), .17, .05, MATS["iron"], .19, 26), flat(1.35, -2.8, .97, .4, .3, "blood"), box(E @ T((4.2, -.30, 0)), (-.8, -.30, .82), (.8, .30, .88), MATS["stainless"], .01)
    for s in (-.72, .72):
        for y in (-.25, .25):
            box(E @ T((4.2 + s, -.30 + y, 0)), (-.02, -.02, 0), (.02, .02, .82), MATS["stainless"])
    lathe(E @ T((3.85, -.30, .885)), [(0, 0), (.20, 0), (.22, .03)], MATS["stainless"], 24), tube([E @ Vector((3.85, -.06, .9)), E @ Vector((3.85, -.06, 1.25)), E @ Vector((3.85, -.28, 1.27))], .014, MATS["chrome"])
    # prep table
    P = at(1.1, -.35)
    box(P, (-1.0, -.42, .84), (1.0, .42, .89), MATS["stainless"], .01), box(P, (-.95, -.38, .22), (.95, .38, .25), MATS["stainless"], .004)
    for x in (-.94, .94):
        for y in (-.36, .36):
            box(P, (x - .022, y - .022, 0), (x + .022, y + .022, .84), MATS["stainless"])
    box(P @ RZ(12), (-.52, -.16, .89), (.02, .16, .925), MATS["bench"], .01), box(P @ RZ(20) @ T((-.2, 0, .925)), (-.02, -.02, 0), (.24, .02, .012), MATS["steel"], .004), flat(.85, -.35, .928, .3, .2, "blood"), put("plastic_crate_01", P @ T((.55, 0, .89)) @ RZ(8), s=.7), put("multi_cleaner_5_litre", at(.6, -.3, .25)), put("pot_enamel_01", at(1.5, -.35, .25), s=.9)
    put("steel_frame_shelves_01", (-3.6, 1.2, 0, 90), s=.9), put("russian_food_cans_01", (-3.55, .85, .95, 90)), put("plastic_crate_02", (-3.4, 2.4, 0, 12)), put("plastic_crate_01", (-3.4, 2.4, .32, 30)), put("cardboard_box_01", (-1.0, 2.55, 0, 8)), put("cardboard_box_01", (-.35, 2.6, 0, -10), s=.9), put("cardboard_box_01", (-.9, 2.55, .30, 30), s=.8), put("metal_trash_can", (3.6, 2.5), s=.9), put("trashbag", (3.4, -2.55, 0, 40)), put("small_lpg_tank", (3.65, -1.95))
    A.corpse("sit_worker", .15, -2.55, 6, pool=.9), A.corpse("prone_worker", -1.6, 1.4, 105, pool=1.2), A.trace(-2.4, .5, "drag0", .8, 170, length=2.2), A.mark(N @ T((3.6, -.03, 1.3)), "spatter0", .9), A.mark(E @ T((2.5, -.03, 1.6)), "w_quiet", 1.2, -3), A.drop("tool_cart", 2.7, 1.2, 60, (0, 88), s=.8)
    for _ in range(9):
        P2 = at(rnd.gauss(.6, .8), rnd.gauss(1.1, .5), .004, rnd.uniform(0, 360))
        cylinder(P2, .10, .010, MATS["porcelain"], .115, 24)
    A.glass_bits(.6, 1.0, 180, .7), papers(0, 1.6, .002, 8, 1.0), flat(.8, 1.1, .004, 2.2, 1.2, "puddle"), flat(-2.6, -1.4, .004, 1.6, 1.0, "puddle"), debris(0, .8, 0, 80, 1.6, "ceil", .012), put("street_rat", (2.1, -1.6, 0, 40))
    K.tube_light(at(1.2, .3, H), 1.2, .95), K.tube_light(at(-2.4, 1.4, H), 1.2, .30, loose=16), lamp("POINT", R @ Vector((0, -.1, 1.7)), 22, (1, .72, .42), .15), moon(3.6, -1.6, 2.5, 1, 0, 26, .6)


# ---------------------------------------------------------------- Corvin's pharmacy, shopfront side
def room_drug():
    side_extras()
    x0, z0, x1, z1, H = -4, -3.25, 4, 3.25, 3.0
    floor(x0, z0, x1, z1, "linobrown"), K.tile_ceiling(x0, z0, x1, z1, H, .14, .0)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 8, H, "panelwood", "paintcream", 1.0, [(6.9, .9, 2.05, "wood")], band="mahogany"), K.slab(S, 8, H, "panelwood", "paintcream", 1.0, band="mahogany"), K.slab(W, 6.5, H, "panelwood", "paintcream", 1.0, [(3.55, .95, 2.05, "metal", "YARD")], band="mahogany"), K.slab(E, 6.5, H, "panelwood", "paintcream", 1.0, [(4.85, 1.1, 2.1, "glass")], band="mahogany")
    # broken street window, green neon behind it
    G = E @ T((2.35, 0, 0))
    box(G, (-1.45, -.03, .9), (1.45, .02, 2.5), MATS["hole"]), box(G, (-1.4, -.035, .95), (-.1, -.03, 2.45), MATS["dirtyglass"])
    for x in (-1.45, 0, 1.45):
        box(G, (x - .04, -.06, .88), (x + .04, 0, 2.52), MATS["frame"] if "frame" in MATS else MATS["iron"], .005)
    lamp("AREA", G @ Vector((.7, .0, 1.9)), 60, (.15, 1, .45), 1.3, aim=G @ Vector((0, -3, 0))), A.glass_bits(3.4, -.4, 300, .4), A.planks(G @ T((.75, -.06, 1.5)), 1.3, 1.0, 3)
    # dispensing counter and the wall of drawers behind it
    C = at(-1.25, -1.55)
    box(C, (-2.75, -.30, 0), (2.3, .30, 1.02), MATS["panelwood"], .012), box(C, (-2.75, -.36, 1.02), (2.36, .34, 1.07), MATS["mahogany"], .015)
    for i in range(6):
        box(C, (-2.6 + i * .82, -.32, .14), (-1.92 + i * .82, -.30, .88), MATS["mahogany"], .008)
    B = N @ T((.2, 0, 0))
    box(B, (0, -.32, 0), (5.7, 0, .95), MATS["mahogany"], .01)
    for i in range(15):
        for j in range(3):
            o = .10 if rnd.random() < .16 else 0
            box(B, (.06 + i * .375, -.335 - o, .10 + j * .28), (.40 + i * .375, -.31, .35 + j * .28), MATS["panelwood"], .006), cylinder(B @ T((.23 + i * .375, -.335 - o, .22 + j * .28)) @ RX(90), .012, .02, MATS["brass"], n=10)
    for z in (1.15, 1.52, 1.90, 2.28):
        box(B, (0, -.24, z), (5.7, 0, z + .025), MATS["mahogany"], .003)
        for k in range(8):
            bottles(B @ T((.4 + k * .70, -.13, z + .025)), .62, 7 if z > 1.2 else 4, .25)
    quad(N @ T((3.0, -.26, 2.72)), 1.9, .42, "sg_pharmacy")
    put("CashRegister_01", C @ T((1.7, 0, 1.07)) @ RZ(176), s=.85), put("vintage_microscope", C @ T((-2.2, .0, 1.07)) @ RZ(30)), I.bankers_lamp(C @ T((-.9, .06, 1.07))), papers(-1.7, -1.55, 1.075, 9, .3), put("medical_box", C @ T((.6, 0, 1.07)) @ RZ(12), s=.7), lathe(C @ T((-1.55, -.05, 1.07)), [(0, 0), (.05, 0), (.04, .03), (.085, .10), (.09, .13), (.075, .13), (0, .06)], MATS["porcelain"], 22)
    # gondolas
    for x, tip in ((-1.35, 0), (1.25, 1)):
        if tip:
            M = at(x + .15, .95, .28, 90) @ RX(74)
        else:
            M = at(x, .95, 0, 90)
        box(M, (-1.05, -.02, 0), (1.05, .02, 1.45), MATS["panelwhite"], .004)
        for z in (.08, .48, .88, 1.25):
            box(M, (-1.05, -.26, z), (1.05, .26, z + .02), MATS["panelwhite"], .003)
            if not tip:
                for s in (-.14, .14):
                    for k in range(3):
                        bottles(M @ T((-.68 + k * .68, s, z + .02)), .6, 6 if z > .3 else 3, .22)
        for u in (-1.05, 1.05):
            box(M, (u - .012, -.26, 0), (u + .012, .26, 1.45), MATS["panelwhite"], .003)
    for _ in range(60):
        P = at(rnd.gauss(1.5, .7), rnd.gauss(1.5, .7), .02, rnd.uniform(0, 360)) @ RX(90)
        cylinder(P, rnd.uniform(.014, .03), rnd.uniform(.05, .13), MATS[f"vial{rnd.randrange(5)}"], n=10)
    # what happened: a queue, then a crush
    A.corpse("prone_woman", .1, 1.9, 62, pool=1.2), A.corpse("sit_man", -3.55, 1.85, 92, pool=.8), A.corpse("slump_woman", 2.45, -.75, 200, y=-.02, pool=.8), A.mark(W @ T((1.9, -.03, 1.95)), "w_nohelp", 1.5, -2), A.mark(S @ T((3.2, -.03, 1.6)), "w_help", 1.2, 3), A.mark(E @ T((6.0, -.03, 1.2)), "hands", .8, 4), A.picture(W @ T((5.0, -.03, 1.75)), "poster0", .5, 3, 0), A.picture(W @ T((1.2, -.03, 1.7)), "sg_quarantine", .7, -2, 0), A.trace(.6, .2, "drag1", .8, 60, length=2.2), A.trace(-.2, -.7, "steps", .5, 95)
    put("folding_wooden_stool", (-3.4, -2.35)), put("potted_plant_01", (-3.6, 2.75), s=.8), put("cardboard_box_01", (-2.7, 2.85, 0, 12)), put("cardboard_box_01", (-2.1, 2.9, 0, -20), s=.8), A.drop("metal_trash_can", 2.9, 2.6, 30, (90, 0), s=.6), put("vintage_telephone_wall_clock", S @ T((6.4, 0, 1.7)), wall=True)
    papers(0, .6, .002, 24, 1.8, ("doc0", "doc2", "doc3")), debris(0, .6, 0, 150, 2.0, "ceil", .013), flat(-.2, .4, .004, 2.0, 1.2, "puddle"), flat(3.0, .8, .004, 1.5, 1.1, "puddle", 20), A.garment(-.5, 2.5), A.shoe(.7, .6), A.shoe(-.4, .2, side=True)
    K.tube_light(at(-2.1, .2, H), 1.2, .9), K.tube_light(at(1.3, .4, H), 1.2, 0, loose=30), K.tube_light(at(-1.0, -2.4, H), 1.2, .5), moon(3.7, 2.0, 2.6, 0, 1, 30, .8)


# ---------------------------------------------------------------- Hotel Alder, second floor
def room_upper():
    side_extras()
    x0, z0, x1, z1, H = -6, -1.2, 6, 1.2, 2.75
    floor(x0, z0, x1, z1, "hallfloor"), A.torn_ceiling(x0, z0, x1, z1, H, "ceilwet", [(-2.9, .1, .55, .4), (2.3, -.2, .4, .3)]), I.runner_strip(x0 + .3, 0, x1 - .3, 0, 1.15)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    I.wall(N, 12, H, "paperred", [(2.0, .95, 2.1, "wood", "201", 1), (4.9, .95, 2.1, "wood", "203", 1), (9.6, .95, 2.1, "wood", "206", 1)]), I.wall(S, 12, H, "paperred", [(2.4, .95, 2.1, "wood", "207", 1, True), (6.2, .95, 2.1, "wood", "204", 1, False, 22), (9.8, .95, 2.1, "wood", "202", 1)])
    I.wall(W, 2.4, H, "paperred", [(1.2, 1.15, 2.1, "lift")], dado=False), I.wall(E, 2.4, H, "paperred", [(1.2, 1.0, 2.1, "metal", "FIRE EXIT")])
    # the stairhead: every wardrobe on the floor went into this barricade
    put("painted_wooden_cabinet", (5.35, .72, 0, -96), s=.8, only="painted_wooden_cabinet"), A.drop("painted_wooden_chair_01", 5.0, -.85, 40, (0, 86)), put("vintage_suitcase", (4.65, .92, 0, 30), only="suitcase_01"), A.drop("ClassicNightstand_01", 4.2, -.90, 10, (0, 88))
    A.corpse("prone_worker", -.3, .15, 95, pool=1.2), A.trace(-1.8, .2, "drag0", .75, 92, length=2.6), A.trace(1.5, .1, "drag1", .7, 85, length=2.2), A.corpse("sit_woman", 1.45, .92, 184, pool=.7), A.mark(N @ T((3.45, -.05, 1.55)), "w_theyhear", 1.2, -2), A.mark(N @ T((7.3, -.05, 1.25)), "handdrag", .34, 6), A.mark(S @ T((4.4, -.05, 1.35)), "hands", .9, 3), A.mark(N @ T((4.9, .0, 1.35)), "hand", .16, 8), A.mark(N @ T((8.2, -.05, 1.45)), "spatter2", .7)
    put("ClassicConsole_01", (-3.0, -.95, 0, 0), s=.8), put("antique_ceramic_vase_01", (-3.0, -.95, .70)), put("potted_plant_02", (-5.55, .85), s=.75), A.drop("industrial_storage_cart", 3.2, .55, 20, (0, 86), s=.75), painting(N @ T((7.35, 0, 1.9)), .45, .55, "hanging_picture_frame_02", 9), painting(S @ T((8.0, 0, 1.75)), .5, .6, "hanging_picture_frame_03", -7), put("wine_bottles_01", (3.5, .2, 0, 60), only=[I.library("wine_bottles_01")[0][0].name])
    for a, x, k in ((N, 3.4, 1), (N, 8.0, 0), (S, 4.3, 1), (S, 8.1, 1), (N, 10.9, 1)):
        I.sconce(a @ T((x, 0, 1.75)), bool(k), 13)
    A.rubble(-2.9, .1, .35, .5, mat="ceilwet"), A.rubble(2.3, -.2, .28, .4, mat="ceilwet"), papers(0, 0, .010, 16, 2.4), debris(0, 0, 0, 150, 2.6, "plastergrey", .013), A.garment(-4.4, .3, "linen", s=1.5), A.garment(3.9, -.5, "linen", s=1.4), A.shoe(-3.8, -.4), A.shoe(.7, -.5, side=True), A.candles(-5.55, -.85, 5, .10, 0, .9, 9), flat(-2.7, .3, .009, 1.5, .9, "puddle")
    lamp("SPOT", at(-2.9, .1, H + .5).translation, 170, (.5, .66, 1), .1, aim=at(-2.9, .1, 0).translation, angle=62, blend=.6), A.shaft((-2.9, H + .1, .1), (-2.9, 0, .1), .35, .6, strength=.06), moon(5.6, 0, 1.7, 2, 0, 46, .8), lamp("POINT", at(-4.8, 0, 2.3).translation, 12, (1, .7, .42), .2), lamp("POINT", at(1.0, 0, 2.4).translation, 12, (1, .7, .42), .2)


def hotel_room(paper, number, bath=True):
    side_extras()
    x0, z0, x1, z1, H = -3.2, -2.5, 3.2, 2.5, 2.7
    floor(x0, z0, x1, z1, "floorwood"), A.torn_ceiling(x0, z0, x1, z1, H, "ceilwet", [(.6, .5, .45, .35)])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    I.wall(N, 6.4, H, paper, [(3.0, 1.3, 1.35, "window", .85, .35, "curtain")] + ([(5.55, .85, 2.05, "wood", None, 1, False, 40)] if bath else [])), I.wall(S, 6.4, H, paper, [(1.3, .95, 2.1, "wood", number, 1)]), I.wall(W, 5, H, paper), I.wall(E, 5, H, paper)
    I.sky((-1.2, 2.9, .5), (.9, 2.95, 2.7)), moon(-.2, -3.1, 1.9, .2, .6, 120, 1.0)
    return N, S, W, E, H


def room_r203a():
    N, S, W, E, H = hotel_room("papergreen", "203")
    # the pharmacist lay down here and waited
    put("old_bed_frame", (-2.2, -1.15, 0, 0))
    box(at(-2.2, -1.1), (-.42, -.96, .40), (.42, .96, .56), MATS["mattress"], .06), A.garment(-2.1, -.7, "linen", 0, .57, 2.0), A.corpse("supine_man", -2.2, -1.1, 180, y=.56), A.mark(W @ T((3.7, -.05, 1.5)), "spatter0", .8), A.mark(W @ T((2.0, -.05, 1.75)), "w_sorry", 1.2, -3)
    put("ClassicNightstand_01", (-1.2, -2.15, 0, 0), s=.95), put("mantel_clock_01", (-1.2, -2.15, .60), s=.7), bottles(at(-1.05, -2.0, .60), .3, 4, .13)
    D = at(2.75, -.35, 0, -90)
    put("painted_wooden_table", D, only="painted_wooden_table", s=.85), put("painted_wooden_chair_01", (1.95, -.3, 0, 80)), I.bankers_lamp(D @ T((-.35, .1, .66))), papers(2.7, -.35, .665, 7, .16), put("vintage_microscope", D @ T((.35, .1, .66)) @ RZ(20), s=.9), put("medical_box", D @ T((.02, .18, .66)) @ RZ(-8), s=.55)
    put("GothicCabinet_01", (2.7, 1.35, 0, -90), s=.62), A.luggage(.1, 1.25, 30, 7), A.luggage(-1.3, 1.6, -30, 4), put("potted_plant_02", (-2.8, 2.05), s=.7), I.radiator(W @ T((1.2, 0, 0))), painting(W @ T((1.2, 0, 1.75)), .5, .6, "hanging_picture_frame_01", 6), painting(E @ T((2.1, 0, 1.8)), .5, .6, "fancy_picture_frame_01", -4)
    flat(-.2, .4, .005, 2.6, 1.8, "rug_blue"), A.trace(.8, .6, "steps", .5, 30), papers(.3, .7, .010, 12, .9, ("doc2", "doc3", "doc0")), A.glass_bits(-.6, -1.5, 80, .3), A.shoe(-1.2, .2), A.shoe(-1.35, .35, side=True), debris(0, .5, 0, 90, 1.4, "plastergrey", .013), A.rubble(.6, .5, .25, .3, mat="ceilwet"), flat(1.9, -1.9, .004, 1.1, .8, "puddle")
    for i in range(3):
        A.picture(E @ T((1.75 + i * .36, -.05, 1.35)), ("doc3", "photo1", "doc1")[i], .20, rnd.uniform(-6, 6))
    lamp("POINT", at(2.45, -1.2, 1.9).translation, 9, (1, .7, .42), .2), I.sconce(W @ T((4.6, 0, 1.75)), True, 12), lamp("POINT", at(.4, .9, 2.4).translation, 75, (1, .72, .45), .25)


def safe(F):
    """Wall safe with a dial, F on the wall at floor level."""
    box(F, (-.42, -.10, .72), (.42, .04, 1.52), MATS["ironplate"], .012), box(F, (-.35, -.16, .79), (.35, -.09, 1.45), MATS["safesteel"], .02), cylinder(F @ T((-.10, -.16, 1.16)) @ RX(90), .095, .035, MATS["dialwhite"], .085, 40), cylinder(F @ T((-.10, -.195, 1.16)) @ RX(90), .045, .03, MATS["chrome"], .04, 26)
    for i in range(40):
        a = i / 40 * math.tau
        box(F @ T((-.10, -.197, 1.16)) @ RY(math.degrees(a)), (-.0015, 0, .062), (.0015, .004, .088 if i % 5 == 0 else .076), MATS["ink"])
    for a in (0, 120, 240):
        tube([F @ T((.17, -.20, 1.10)) @ RY(a) @ Vector((0, 0, 0)), F @ T((.17, -.20, 1.10)) @ RY(a) @ Vector((0, 0, .11))], .012, MATS["chrome"])
    cylinder(F @ T((.17, -.16, 1.10)) @ RX(90), .03, .05, MATS["chrome"], n=20)
    for z in (.92, 1.32):
        cylinder(F @ T((-.355, -.14, z - .06)), .02, .12, MATS["ironplate"], n=12)


def room_r206a():
    N, S, W, E, H = hotel_room("paperred", "206", False)
    # the manager's desk: accounts in order, the manager not
    D = at(-.75, -1.05)
    (box(D, (-.95, -.42, 0), (-.40, .42, .74), MATS["mahogany"], .01), box(D, (.40, -.42, 0), (.95, .42, .74), MATS["mahogany"], .01), box(D, (-.95, .34, .1), (.95, .40, .74), MATS["mahogany"], .01), box(D, (-1.02, -.48, .74), (1.02, .48, .79), MATS["mahogany"], .015))
    I.bankers_lamp(D @ T((-.65, .15, .79))), papers(-.8, -1.05, .795, 9, .25), put("binder_notebook", D @ T((.15, -.05, .79)) @ RZ(12)), put("vintage_stapler", D @ T((.55, -.15, .79)) @ RZ(50)), I.ashtray(D @ T((.70, .15, .79))), put("vintage_telephone_wall_clock", N @ T((5.2, 0, 1.6)), wall=True)
    put("ArmChair_01", (-.75, -1.95, 0, 180), s=.8), A.corpse("chair_man", -.75, -1.85, 0, y=.05), A.mark(N @ T((2.0, -.05, 1.5)), "spatter1", .9), A.drop("service_pistol", -.2, -1.9, 40, (0, 90))
    safe(E @ T((1.75, 0, 0))), painting(E @ T((1.75, -.02, 2.05)) @ T((.55, 0, -.1)), .6, .7, "fancy_picture_frame_02", 24)
    put("drawer_cabinet", (-2.8, 1.05, 0, 90)), put("GothicCabinet_01", (-2.75, .2, 0, 90), s=.62), put("Shelf_01", (-2.85, -1.75, 0, 90), s=.9), I.key_cabinet(N @ T((5.2, 0, .95)), 1.3, .7, 5, 3), put("marble_bust_01", (2.75, -2.1, 0, -30), s=1.3), put("side_table_01", (-2.55, 1.85, 0, 90)), put("boombox", (-2.6, 1.85, .55, 100))
    flat(-.4, .55, .005, 3.0, 2.0, "rug_red"), A.drop("dining_chair_02", -.2, .5, 120, (88, 0)), A.trace(.8, 1.2, "drag1", .7, 160, length=1.6), papers(.4, .6, .010, 22, 1.1), A.glass_bits(-1.4, .5, 60, .3), put("wine_bottles_01", (-1.5, .3, 0, 0), only=[I.library("wine_bottles_01")[0][0].name]), debris(0, .5, 0, 80, 1.4, "plastergrey", .013), A.rubble(.6, .5, .22, .25, mat="ceilwet"), A.garment(-1.7, 1.2), A.mark(S @ T((3.6, -.05, 1.6)), "w_ran", 1.1, 2)
    I.sconce(W @ T((3.1, 0, 1.75)), True, 12), I.sconce(E @ T((3.6, 0, 1.75)), True, 10), lamp("POINT", at(.6, .8, 2.4).translation, 75, (1, .70, .42), .25), lamp("POINT", at(2.3, .9, 2.2).translation, 18, (1, .8, .55), .15)


# ---------------------------------------------------------------- flat 301: the captain's own front door
def room_flat():
    side_extras()
    x0, z0, x1, z1, H = -3.4, -2.7, 3.4, 2.7, 2.7
    floor(x0, z0, x1, z1, "floorwood"), A.torn_ceiling(x0, z0, x1, z1, H, "ceilwet", [(-.4, .7, .5, .35)])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    I.wall(N, 6.8, H, "paperolive", [(1.7, 1.4, 1.3, "window", .95, .2, "curtain", 4), (5.6, .85, 2.05, "wood")]), I.wall(S, 6.8, H, "paperolive"), I.wall(W, 5.4, H, "paperolive"), I.wall(E, 5.4, H, "paperolive", [(4.3, .95, 2.1, "wood", "301", 1)])
    moon(-1.7, -3.2, 2.0, -1, .3, 45, 1.0), lamp("POINT", at(1.9, -1.2, 2.3).translation, 40, (1, .72, .45), .25), lamp("POINT", at(-1.3, 1.0, 2.3).translation, 26, (1, .72, .45), .25)
    # wall of case notes: he was still working on it at home
    quad(W @ T((2.9, -.03, 1.65)), 1.5, 1.05, "citymap")
    for i, (x, z, k) in enumerate(((1.85, 1.95, "photo0"), (1.75, 1.45, "photo5"), (3.95, 1.95, "sg_wanted"), (4.05, 1.4, "doc1"), (2.5, 2.25, "photo3"), (3.4, 1.15, "doc3"))):
        A.picture(W @ T((x, -.045, z)), k, .24, rnd.uniform(-7, 7)), wire([(x0 + .06, z, 2.7 - x), (x0 + .06, 1.65 + rnd.uniform(-.2, .2), 2.7 - 2.9 + rnd.uniform(-.4, .4))], .002, "enamelred")
    D = at(-2.85, -.1, 0, 90)
    put("metal_office_desk", D), papers(-2.85, -.1, .77, 10, .2), I.bankers_lamp(D @ T((-.5, .1, .76))), put("vintage_radio_transceiver", D @ T((.5, .08, .76)) @ RZ(-8)), put("modern_arm_chair_01", (-2.05, -.05, 0, -70))
    # table for one, uniform on the chair, a dog bowl
    ht = put("round_wooden_table_01", (.75, .35, 0, 0), s=.9)
    for dx, dz in ((-.12, -.18), (.22, .10)):
        cylinder(at(.75 + dx, .35 + dz, ht), .10, .012, MATS["porcelain"], .115, 28)
    put("wine_bottles_01", (.60, .55, ht), only=[I.library("wine_bottles_01")[0][0].name]), put("painted_wooden_chair_02", (.75, -.55, 0, 6), only="painted_wooden_chair"), A.garment(.75, -.55, "clothB", 0, .47, 1.1), A.drop("painted_wooden_chair_02", 2.2, -.2, -40, (88, 0), only="painted_wooden_chair")
    put("sofa_03", (-.9, 2.15, 0, 180), s=.85), put("CoffeeTable_01", (-.9, 1.15, 0, 0), s=.75), put("cassette_player", (-.75, 1.15, .36, 20)), put("television_02", (-3.0, 2.2, .0, 60), s=.9), put("GothicCommode_01", (2.95, -.55, 0, -90), s=.8), put("standing_picture_frame_01", (2.95, -.75, .78, -80)), put("brass_vase_01", (2.95, -.25, .78), s=.7)
    A.picture(E @ T((2.9, -.05, 1.7)), "photo2", .3, -4, 0), painting(E @ T((2.05, 0, 1.75)), .45, .55, "hanging_picture_frame_02", 5), put("wooden_bookshelf_worn", (.65, -2.45, 0, 0), s=.8), put("life_jacket", (3.0, 2.35, 0, 200)), put("baseball_bat", at(-.1, -2.55, 0, 10) @ RX(-8)), lathe(at(2.4, 2.3), [(0, .01), (.10, .01), (.13, .07), (.15, .07), (.14, 0), (0, 0)], MATS["enamelred"], 26)
    A.trace(1.9, 1.8, "claws", .8, 90), A.mark(E @ T((4.3, .0, 1.1)), "hands", .8, 3), A.trace(.2, 1.6, "drag0", .7, 100, length=2.2), flat(1.75, -1.5, .005, 1.6, 1.2, "rug_blue"), papers(-.6, .3, .003, 18, 1.4, ("newspaper", "doc1", "doc0")), debris(0, .4, 0, 90, 1.6, "plastergrey", .013), A.rubble(-.4, .7, .25, .3, mat="ceilwet"), A.glass_bits(-1.6, -1.8, 120, .4), A.shoe(2.6, 1.0), A.shoe(2.45, .85)
    I.ceiling_lamp(at(.75, .35, H), .55, True, 46), lamp("POINT", at(-2.3, .4, 2.2).translation, 12, (1, .72, .45), .2), I.sconce(S @ T((5.4, 0, 1.75)), True, 9)


# ---------------------------------------------------------------- the captain's office
def room_chief():
    side_extras()
    x0, z0, x1, z1, H = -3.7, -2.9, 3.7, 2.9, 3.2
    floor(x0, z0, x1, z1, "hallfloor"), I.ceiling(x0, z0, x1, z1, H, "ceil")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    I.wall(N, 7.4, H, "papergreen", [(2.0, 1.2, 1.6, "window", .9, .6, "velvetred"), (5.4, 1.2, 1.6, "window", .9, .3, "velvetred", 3)]), I.wall(S, 7.4, H, "papergreen"), I.wall(W, 5.8, H, "papergreen", [(1.5, .95, 2.1, "wood")]), I.wall(E, 5.8, H, "papergreen")
    moon(-1.7, -3.3, 2.2, -1, .5, 100, 1.0), moon(1.7, -3.3, 2.2, 1, .8, 70, 1.0)
    # desk of a man who meant to stay to the end
    D = at(.25, -1.1)
    box(D, (-1.05, -.45, 0), (-.45, .45, .75), MATS["mahogany"], .012), box(D, (.45, -.45, 0), (1.05, .45, .75), MATS["mahogany"], .012), box(D, (-1.05, .36, .08), (1.05, .43, .75), MATS["mahogany"], .012), box(D, (-1.13, -.52, .75), (1.13, .52, .80), MATS["mahogany"], .018), box(D, (-.55, -.40, .80), (.55, .30, .806), MATS["feltgreen"], .002)
    I.bankers_lamp(D @ T((-.78, .18, .80))), papers(.2, -1.1, .808, 9, .22), put("vintage_radio_transceiver", D @ T((.78, .1, .80)) @ RZ(-14)), put("clipboard", D @ T((.45, -.2, .806)) @ RZ(18)), I.ashtray(D @ T((-.50, -.22, .806)))
    put("ArmChair_01", (.3, -2.1, 0, 170), s=.85), A.drop("dining_chair_02", 1.15, .25, 40, (88, 0)), put("dining_chair_02", (-.55, .15, 0, 165))
    # trophies: the cabinet of a small proud harbour
    put("GothicCabinet_01", (3.25, -1.6, 0, -90), s=.72), put("wooden_bookshelf_worn", (3.45, .1, 0, -90), s=.85), put("horse_statue_01", (-3.2, -2.35, 0, 30), s=1.1), put("vintage_grandfather_clock_01", (3.3, 2.35, 0, -120), s=.95), put("sofa_02", (.9, 2.35, 0, 180), s=.85), put("gothic_coffee_table", (.9, 1.35, 0, 90), s=.7), put("potted_plant_01", (-3.25, -.75), s=.9), put("standing_chalkboard_01", (-1.75, 2.4, 0, 196), s=.9)
    painting(E @ T((4.1, 0, 1.9)), .9, 1.1, "fancy_picture_frame_02", -5), painting(W @ T((3.5, 0, 1.85)), .5, .6, "hanging_picture_frame_01", 3), painting(W @ T((4.3, 0, 1.8)), .5, .6, "hanging_picture_frame_03", -3), quad(S @ T((5.6, -.05, 1.75)), 1.5, 1.05, "citymap"), box(N, (3.4, -.03, 1.35), (4.0, 0, 2.15), MATS["oldbrass"], .01), text(N @ T((3.7, -.04, 1.75)), "17", .34, MATS["iron"], depth=.01)
    flat(.1, .35, .005, 3.4, 2.3, "rug_red")
    # locked from inside; whoever did it is still here
    A.trace(-2.6, 1.3, "claws", .8, 90), A.mark(W @ T((1.5, -.03, 1.1)), "hands", .8, 3), A.corpse("prone_cop", -1.9, -1.35, 60, pool=1.3), A.mark(N @ T((.8, -.05, 1.3)), "spatter1", .9), A.casings(-1.2, -.6, 24, .4), A.trace(-1.2, .5, "drag0", .8, 130, length=2.0), A.bullets(W, 2.2, 1.4, 6, .3, .3), A.mark(S @ T((3.3, -.05, 1.8)), "w_forgive", 1.3, 2)
    papers(0, .3, .010, 24, 1.6), debris(0, 0, 0, 80, 2.0, "plastergrey", .012), A.glass_bits(1.8, -2.3, 160, .4), A.drop("ceramic_vase_02", 2.4, .9, 40, (90, 0), s=.8), put("vintage_flashlight", (-2.5, .3, 0, 120)), lamp("SPOT", at(-2.4, .25, .09).translation, 60, (1, .88, .64), .03, aim=at(.2, -.9, .3).translation, angle=46, blend=.7)
    I.sconce(E @ T((2.0, 0, 1.8)), True, 12), I.sconce(W @ T((2.6, 0, 1.8)), True, 12), lamp("POINT", at(.6, 1.0, 2.7).translation, 95, (1, .72, .45), .25), lamp("POINT", at(-2.4, .4, 2.6).translation, 45, (1, .72, .45), .25), lamp("POINT", at(.2, -1.0, 1.9).translation, 26, (1, .80, .55), .2)


# ---------------------------------------------------------------- hospital records
def file_rack(x, z, L, rot=90, fallen=0):
    M = at(x, z, 0, rot) if not fallen else at(x, z, .34, rot) @ RX(fallen)
    for u in (-L / 2, 0, L / 2):
        for y in (-.20, .20):
            box(M, (u - .018, y - .018, 0), (u + .018, y + .018, 2.05), MATS["ironplate"])
    for k in range(6):
        z0 = .08 + k * .37
        box(M, (-L / 2, -.21, z0), (L / 2, .21, z0 + .02), MATS["ironplate"], .003)
        if k == 5:
            continue
        for s in (-1, 1):
            u = -L / 2 + .04
            while u < L / 2 - .06:
                w = rnd.uniform(.02, .055)
                if rnd.random() < (.50 if fallen else .86):
                    h = rnd.uniform(.24, .30)
                    box(M @ T((u, s * .10, z0 + .02)) @ RY(rnd.uniform(-2, 7) if rnd.random() < .2 else 0), (0, -.085, 0), (w, .085, h), MATS[rnd.choice(("doc0", "bench", "clothC", "white", "clothA", "bench"))], .002)
                u += w + .003
    return M


def room_records():
    side_extras()
    x0, z0, x1, z1, H = -4, -3, 4, 3, 2.8
    floor(x0, z0, x1, z1, "lino"), K.tile_ceiling(x0, z0, x1, z1, H, .14, .0)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    for F, L, g in ((N, 8, ()), (S, 8, ()), (W, 6, ()), (E, 6, [(4.5, .95, 2.1, "metal", "E.R.")])):
        K.slab(F, L, H, "tilewhite", "paintgreen", 1.35, g, band="enamel")
    file_rack(-3.74, -1.55, 2.3), file_rack(-1.95, -1.55, 2.3), file_rack(-.10, -1.55, 2.3), file_rack(2.6, -2.72, 2.2, 0)
    for i, x in enumerate((-3.74, -1.95, -.10)):
        box(at(x, -.36), (-.17, -.02, 1.45), (.17, .0, 1.68), MATS["white"]), text(at(x, -.335, 1.565), ("A-H", "J-R", "S-Z")[i], .10, MATS["ink"], depth=.001)
    # clerk's desk and microfiche reader
    D = at(2.75, -.55, 0, -60)
    put("metal_office_desk", D), K.screen(D @ T((.25, .05, .76)) @ RZ(180), "screen2", .30, .24, 4), papers(2.7, -.5, .77, 9, .2), I.bankers_lamp(D @ T((-.5, .1, .76))), put("modern_arm_chair_01", (2.0, .1, 0, 130)), A.corpse("prone_medic", -1.7, .75, 80, pool=1.2), A.trace(-.2, .8, "drag0", .8, 95, length=2.2)
    put("drawer_cabinet", (-3.65, 1.4, 0, 90)), put("drawer_cabinet", (-3.65, 2.1, 0, 90)), put("metal_tool_chest", (-3.55, .45, 0, 90), s=.9), put("cardboard_box_01", (-.6, 2.6, 0, 8)), put("cardboard_box_01", (.05, 2.62, 0, -12)), put("cardboard_box_01", (-.5, 2.6, .30, 40), s=.9), put("cardboard_box_01", (1.0, 1.6, 0, 40), s=.8), put("hand_truck", (1.75, 2.55, 0, 170)), put("wooden_ladder", at(-3.75, -.3, 0, 90) @ RX(-9), s=.8), put("vintage_telephone_wall_clock", E @ T((3.2, 0, 1.65)), wall=True), put("korean_fire_extinguisher_01", (3.75, .9, 0, -90))
    A.mark(E @ T((2.1, -.03, 1.8)), "w_lied", 1.3, -3), A.mark(S @ T((5.2, -.03, 1.7)), "w_notsleep", 1.4, 2), quad(N @ T((6.6, -.03, 2.45)), 1.4, .38, "sg_records"), A.picture(W @ T((1.7, -.03, 1.85)), "sg_floors", .5, 2, 0), A.mark(at(-.10, -.35, 1.0), "hands", .4, 6)
    papers(-.2, .9, .002, 90, 1.6), papers(1.6, .8, .003, 30, .8), papers(-2.8, -1.3, .002, 14, .4), debris(0, .8, 0, 90, 2.0, "ceil", .013), flat(-2.9, 1.0, .004, 1.4, 1.0, "puddle"), A.glass_bits(2.4, .3, 90, .4), A.shoe(-.6, 1.2), A.shoe(.3, .3, side=True), A.garment(1.2, .1, "linen", s=1.4)
    K.tube_light(at(-1.9, .5, H), 1.2, .9), K.tube_light(at(1.7, .7, H), 1.2, .55), K.tube_light(at(-2.85, -1.2, H), 1.2, .40), K.tube_light(at(-1.0, -1.2, H), 1.2, .22), moon(3.4, 2.5, 2.6, 0, 0, 22, .8)


# ---------------------------------------------------------------- pump room under St. Agnes
def pump_set(x, z, rot=0):
    M = at(x, z, 0, rot)
    box(M, (-.55, -.40, 0), (.55, .40, .22), MATS["concgrey"], .02), cylinder(M @ T((-.42, 0, .62)) @ RY(90), .27, .55, MATS["rustpaint"], n=30), lathe(M @ T((.36, .16, .62)) @ RX(90), [(0, 0), (.36, 0), (.40, .06), (.40, .26), (.34, .32), (0, .32)], MATS["rustgreen"], 34), cylinder(M @ T((.36, 0, .9)), .13, .55, MATS["rustgreen"], n=24), cylinder(M @ T((.36, 0, 1.40)), .20, .05, MATS["rust"], n=24)
    for i in range(9):
        cylinder(M @ T((-.38 + i * .055, 0, .62)) @ RY(90), .285, .012, MATS["rustpaint"], n=30)
    return M


def room_pump():
    side_extras()
    x0, z0, x1, z1, H = -3.8, -2.8, 3.8, 2.8, 3.3
    floor(x0, z0, x1, z1, "sewerfloor"), box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS["concmoss"])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 7.6, H, "mossbrick", None, [(1.5, 1.1, 2.1, "metal", "LINE H")]), K.slab(S, 7.6, H, "mossbrick", None), K.slab(W, 5.6, H, "concmoss", None), K.slab(E, 5.6, H, "concmoss", None, [(1.5, 1.0, 2.1, "metal", "ST. AGNES")])
    pump_set(-.1, -1.55, 0), pump_set(1.7, -1.55, 0), pump_set(-1.9, .75, 90)
    for x in (.26, 2.06):
        pipe_run([(x, 1.4, -1.55), (x, 2.55, -1.55), (x, 2.55, -2.65)], .11, "rust")
    pipe_run([(-3.7, 2.55, -2.55), (3.7, 2.55, -2.55)], .16, "rustpaint"), pipe_run([(-1.9, 1.4, .39), (-1.9, 2.8, .39), (-3.7, 2.8, .39)], .10, "rust"), pipe_run([(3.6, 0, 2.6), (3.6, 3.2, 2.6)], .10, "rust"), pipe_run([(-3.6, .3, 2.6), (3.4, .3, 2.6)], .13, "rust")
    # valve bench: spare wheels on hooks, one missing
    B = W @ T((1.5, -.30, 0))
    box(B, (-.9, -.30, .80), (.9, .28, .86), MATS["bench"], .01)
    for x in (-.82, .82):
        for y in (-.24, .22):
            box(B, (x - .035, y - .035, 0), (x + .035, y + .035, .80), MATS["bench"])
    put("bench_vice_01", B @ T((-.6, -.05, .86)) @ RZ(10)), put("metal_toolbox", B @ T((.55, .02, .86)) @ RZ(-12)), put("pipe_wrench", B @ T((.05, -.12, .86)) @ RZ(70)), put("small_oil_can_01", B @ T((-.15, .15, .86)))
    box(W, (.7, -.05, 1.45), (2.3, 0, 1.55), MATS["bench"], .006)
    for i, m in enumerate(("enamelred", None, "enamel")):
        cylinder(W @ T((1.0 + i * .5, -.05, 1.50)) @ RX(90), .012, .09, MATS["iron"], n=10)
        if m:
            K.valve(W @ T((1.0 + i * .5, -.12, 1.40)), .15, m)
    # control board
    P = N @ T((5.9, 0, 0))
    box(P, (-.75, -.28, .2), (.75, 0, 1.95), MATS["rustgreen"], .015)
    for i in range(3):
        cylinder(P @ T((-.45 + i * .45, -.28, 1.6)) @ RX(90), .11, .03, MATS["dialwhite"], n=30), box(P @ T((-.45 + i * .45, -.315, 1.6)) @ RY((-50, 30, -80)[i]), (-.006, 0, -.01), (.006, .006, .09), MATS["enamelred"]), cylinder(P @ T((-.45 + i * .45, -.28, 1.25)) @ RX(90), .03, .025, MATS[("redglow", "tubeoff", "led")[i]], n=16)
    quad(P @ T((0, -.29, .75)), .40, .48, "sg_volt"), put("power_box_01", N @ T((3.0, 0, 1.4)), wall=True)
    # trench with water and gratings
    box(at(1.55, .75), (-1.6, -.42, .0), (1.6, .42, .012), MATS["gridrust"], .003), flat(1.55, .75, .014, 2.9, .7, "puddle")
    A.corpse("sit_worker", 3.35, .35, 262, pool=.9), A.corpse("prone_hazmat", .4, 1.6, 100, pool=1.1), A.mark(E @ T((3.4, -.03, 1.5)), "w_down", 1.2, 3), A.mark(S @ T((2.4, -.03, 1.6)), "w_water", 1.4, -2), A.trace(1.9, 1.7, "drag1", .8, 95, length=2.0), put("Barrel_01", (3.3, 1.9)), put("barrel_03", (2.65, 2.3)), put("rubber_boots", (-3.2, 2.35, 0, 60)), put("wooden_crate_02", (-1.0, 2.3, 0, 6), s=.8), put("wooden_ladder", at(3.7, -.4, 0, -90) @ RX(-8), s=.85), put("wooden_bucket_02", (-3.3, -2.3)), put("old_gas_mask", (-1.0, 2.3, .52, 160))
    flat(-.6, .6, .004, 2.4, 1.6, "puddle"), flat(2.4, -.4, .004, 1.8, 1.0, "puddle", 20), papers(0, .4, .003, 10, 1.4), debris(0, .3, 0, 140, 2.0, "mossbrick", .015), A.rubble(-3.2, -1.0, .3, .5, mat="mossbrick", wood=False), put("street_rat", (.9, .2, 0, 200))
    K.caged_bulb(at(-.9, .2, H - .01) @ RX(180), 190, True), K.caged_bulb(at(2.2, .2, H - .01) @ RX(180), 150, True), K.caged_bulb(E @ T((1.5, -.02, 2.5)) @ RX(90), 24, True), K.beacon(N @ T((3.6, -.02, 2.2)) @ RX(90), 14), lamp("AREA", at(-3.4, 2.4, 2.9).translation, 30, (.5, .7, 1), .9, aim=at(0, 0, 0).translation)


# ---------------------------------------------------------------- Irene Voss, medical liaison
def room_voss():
    side_extras()
    x0, z0, x1, z1, H = -3, -2.4, 3, 2.4, 2.8
    floor(x0, z0, x1, z1, "labfloor"), box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS["concgrey"])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    for F, L, g in ((N, 6, ()), (S, 6, [(3.9, 1.0, 2.1, "metal", "LAB")]), (W, 4.8, ()), (E, 4.8, ())):
        K.slab(F, L, H, "panelwhite", None, gaps=g, base="stainless"), box(F, (0, -.006, 2.12), (L, 0, 2.20), MATS["busstripe"])
        for i in range(1, int(L / 1.2) + 1):
            box(F, (i * 1.2 - .006, -.004, .12), (i * 1.2 + .006, .002, H), MATS["black"])
    # desk with the terminal that still asks for a name
    D = at(-.4, -1.55)
    box(D, (-1.15, -.38, .70), (1.15, .38, .75), MATS["stainless"], .01), box(D, (-1.12, -.34, 0), (-.62, .34, .70), MATS["panelwhite"], .01), box(D, (.62, -.34, 0), (1.12, .34, .70), MATS["panelwhite"], .01), box(D, (-.62, .28, .1), (.62, .32, .70), MATS["panelwhite"], .006)
    K.screen(D @ T((-.35, .08, .75)) @ RZ(6), "screen0", .42, .32, 9), K.screen(D @ T((.25, .10, .75)) @ RZ(-8), "screen2", .36, .28, 6), I.bankers_lamp(D @ T((.85, .12, .75))), papers(-.1, -1.45, .755, 8, .22), put("classic_laptop", D @ T((-.85, -.02, .75)) @ RZ(14)), A.picture(D @ T((.62, -.16, .84)) @ RX(-14), "photo2", .16, 0, 0), put("modern_arm_chair_01", (-.35, -.65, 0, 172))
    # a boy's bed in a laboratory
    A.hospital_bed(at(2.35, -.95, 0, 4)), A.iv_stand(1.65, -1.8, 20), A.garment(2.35, -.8, "linen", 10, .60, 1.7), put("football", (1.55, -.35)), put("rubber_duck_toy", (2.75, .35, 0, 200), s=.5)
    for i, (x, z) in enumerate(((1.0, 1.55), (1.45, 1.35), (1.85, 1.65), (1.35, 1.85))):
        A.picture(E @ T((x, -.02, z)), f"kid{i}", .27, rnd.uniform(-7, 7))
    I.corkboard(W @ T((2.6, 0, 1.55)), 1.5, .95), A.picture(W @ T((2.3, -.05, 1.6)), "photo5", .2, 4, 0), put("steel_frame_shelves_02", (-2.7, -1.75, 0, 90), s=.85), put("industrial_storage_cart", (-2.55, 1.6, 0, 80), s=.8), K.box(N @ T((4.9, -.18, 1.55)), (-.6, -.16, 0), (.6, .16, .03), MATS["stainless"], .004), bottles(N @ T((4.9, -.2, 1.58)), 1.1, 9, .2)
    A.corpse("sit_medic", 1.0, 2.05, 186, pool=1.1), A.mark(S @ T((2.0, -.02, 1.2)), "spatter0", .8), A.mark(S @ T((1.0, -.02, 1.75)), "w_voss", 1.1, -3), A.mark(W @ T((4.0, -.02, 1.7)), "w_forgive", .9, 2), A.trace(-.1, .7, "steps", .6, 190), A.trace(.9, .9, "drag1", .7, 200, length=1.6)
    papers(-.2, .3, .003, 26, 1.0), A.glass_bits(1.2, .2, 100, .4), flat(-.9, .8, .004, 1.6, 1.0, "puddle"), flat(1.0, 1.5, .005, .9, .7, "blood"), debris(0, .3, 0, 50, 1.4, "concgrey", .012), A.garment(-1.6, .9, "linen", s=1.3), put("cardboard_box_01", (-1.4, 2.0, 0, 14), s=.9), oxygen(2.75, -2.1)
    K.tube_light(at(-.6, .3, H), 1.2, .85), K.tube_light(at(1.9, .3, H), 1.2, .3), K.beacon(S @ T((5.0, -.02, 2.3)) @ RX(90), 12), lamp("AREA", at(2.6, 2.0, 2.5).translation, 22, (.4, 1, .65), .8, aim=at(0, 0, 0).translation), lamp("POINT", at(2.2, -1.2, 1.9).translation, 8, (1, .72, .45), .15)


I.ROOMS.update(diner=room_diner, kitchen=room_kitchen, drug=room_drug, upper=room_upper, r203a=room_r203a, r206a=room_r206a, flat=room_flat, chief=room_chief, records=room_records, pump=room_pump, voss=room_voss)
I.WEATHER.update(diner=dict(dust=.45, grime=.75, fade=.32), kitchen=dict(dust=.35, grime=.9, fade=.32), drug=dict(dust=.5, grime=.75, fade=.34), upper=dict(dust=.6, grime=.65, fade=.32), r203a=dict(dust=.6, grime=.65, fade=.34), r206a=dict(dust=.55, grime=.6, fade=.32),
                 flat=dict(dust=.6, grime=.6, fade=.34), chief=dict(dust=.55, grime=.6, fade=.32), records=dict(dust=.55, grime=.7, fade=.36), pump=dict(dust=.2, grime=.95, fade=.3), voss=dict(dust=.3, grime=.6, fade=.28))
