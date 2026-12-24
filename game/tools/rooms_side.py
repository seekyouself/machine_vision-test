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
def fill(x0, z0, x1, z1, H, e=26, col=(1, .92, .80)):
    """Weak bounce on a grid so that no corner of a room is a black hole; the key lights still carry the picture."""
    nx, nz = max(1, round((x1 - x0) / 5)), max(1, round((z1 - z0) / 5))
    for i in range(nx):
        for j in range(nz):
            x, z = x0 + (i + .5) * (x1 - x0) / nx, z0 + (j + .5) * (z1 - z0) / nz
            lamp("AREA", at(x, z, H - .55).translation, e, col, 2.6, aim=at(x, z, 0).translation)


def room_diner():
    """Marlowe's, after HABS CA-2781 sheet 3: the long room on the west side of the hotel block, 7.8 x 14.8 m,
    with the servery behind it and two swing doors to the kitchen. Coordinates shared with the rest of the block."""
    side_extras()
    H, HS = 3.60, 3.10
    X0, Z0, X1, Z1 = -23.57, -5.29, -15.77, 9.47                            # the room itself
    SX0, SZ0 = -24.12, -10.31                                               # servery behind it
    P = lambda x, z, y=0.0: at(x, z, y).translation
    floor(X0, Z0, X1, Z1, "checker"), floor(SX0, SZ0, X1, Z0, "checker")
    for z in [-4.6 + i * 1.9 for i in range(8)]:                           # the worn walking line from the door to the counter
        I.flat(-19.3, z, .004, 1.5, 1.6, "runner")
    N, S, W, E = (wall_frame(s, X0, Z0, X1, Z1) for s in "NSWE")
    L_, D_ = X1 - X0, Z1 - Z0
    # pressed tin ceiling on beams, no modern panels
    box(Matrix(), (X0, -Z1, H), (X1, -Z0, H + .14), MATS["ceil"])
    for z in [Z0 + (Z1 - Z0) * i / 6 for i in range(7)]:
        box(Matrix(), (X0, -z - .11, H - .22), (X1, -z + .11, H), MATS["panelwood"], .015)
    # walls: tiled dado to 1.30, cream above, a red band on the join
    K.slab(W, D_, H, "tilesq", "paintcream", 1.30, band="enamelred")
    K.slab(E, D_, H, "tilesq", "paintcream", 1.30, [(D_ - 11.5, 1.1, 2.3, "open")], band="enamelred")
    K.slab(S, L_, H, "tilesq", "paintcream", 1.30, [(L_ - (-22.73 - X0), 1.3, 2.45, "glass")], band="enamelred")
    K.slab(N, L_, H, "tilesq", "paintcream", 1.30, [(2.1, 1.1, 2.35, "open"), (4.9, 1.1, 2.35, "open")], band="enamelred")
    # street front: the window beside the door, neon outside, the women who sat there
    G = S @ T((L_ - (-20.6 - X0), 0, 0))
    box(G, (-1.95, -.03, .95), (1.95, .02, 2.55), MATS["hole"]), box(G, (-1.9, -.035, 1.0), (1.9, -.03, 2.5), MATS["dirtyglass"])
    for x in (-1.95, -.65, .65, 1.95):
        box(G, (x - .045, -.07, .92), (x + .045, 0, 2.58), MATS["chrome"], .006)
    text(G @ T((0, -.08, 1.95)), "马洛快餐", .34, MATS["neonblue"] if "neonblue" in MATS else MATS["opal"], neon=True)
    lamp("AREA", P(-20.6, 9.1, 1.9), 150, (.30, .48, 1), 2.4, aim=P(-20.0, 5.6, .4))
    put("dining_chair_02", (-21.4, 8.1, 0, 36), s=.95), A.corpse("sit_woman", -22.5, 8.35, 24, pool=.7)
    # the long counter against the east wall, stools, back fittings (photograph 21)
    CX = -17.00
    box(at(CX, 2.50), (-.38, -4.50, 0), (.38, 4.50, 1.00), MATS["panelwood"], .012)
    box(at(CX, 2.50), (-.44, -4.56, 1.00), (.44, 4.56, 1.05), MATS["formica"], .015)
    box(at(CX, 2.50), (-.445, -4.56, .985), (.445, -4.55, 1.045), MATS["chrome"])
    for i in range(23):
        box(at(CX, -1.85 + i * .40), (-.40, -.012, .06), (-.385, .012, .94), MATS["chrome"])
    for i in range(12):
        z = -1.60 + i * .72
        s_ = at(CX - .92, z)
        if i in (3, 7, 10):                                                 # three knocked over
            s_ = at(CX - 1.05, z + .22, .18, 24) @ RX(84)
        cylinder(s_, .036, .66, MATS["chrome"], n=14), cylinder(s_, .175, .02, MATS["chrome"], n=22), cylinder(s_ @ T((0, 0, .66)), .19, .09, MATS["vinylred"], n=26)
    BK = wall_frame("W", X1, Z0, X1 + 1, Z1)                                # the fittings on the wall behind the counter
    for z in (1.42, 1.86):
        box(BK, (2.0, -.30, z), (12.4, 0, z + .03), MATS["panelwood"], .005)
        bottles(BK @ T((3.4, -.15, z + .03)), 3.0, 15, .26), bottles(BK @ T((8.6, -.15, z + .03)), 3.2, 16, .26)
    box(BK, (2.0, -.02, 1.90), (12.4, -.01, 2.62), MATS["mirror"]), box(BK, (1.9, -.56, 0), (12.5, 0, .92), MATS["stainless"] if "stainless" in MATS else MATS["steel"], .01)
    quad(BK @ T((5.0, -.03, 2.86)), 1.9, .34, "zh_sg_duty" if "zh_sg_duty" in MATS else "sg_duty")
    put("CashRegister_01", at(CX, 6.35, 1.05, -90), s=.9), put("vintage_electric_kettle", at(X1 - .30, 4.3, .92, -90))
    for i in range(8):
        Q = at(CX + rnd.uniform(-.14, .10), -1.3 + i * .95, 1.05)
        cylinder(Q, .10, .012, MATS["porcelain"], .115, 26), cylinder(Q @ T((.20, .02, 0)), .036, .085, MATS["porcelain"], .042, 18)
    papers(CX - .1, .9, 1.055, 5, .6, ("newspaper", "doc0"))
    # five booths down the west wall
    for i in range(5):
        booth(-22.40, -2.2 + i * 2.05, 90)
    # the two concrete columns the drawing shows, and the low partition between them
    for z in (-5.10 + .55, 5.50):
        box(at(-20.70, z), (-.27, -.27, 0), (.27, .27, H), MATS["concwall"], .02)
        box(at(-20.70, z), (-.33, -.33, 0), (.33, .33, 1.18), MATS["panelwood"], .014)
    box(Matrix(), (-20.84, -0.0, 0), (-20.56, 5.10, 1.05), MATS["panelwood"], .012)
    box(Matrix(), (-20.80, -0.0, 1.05), (-20.60, 5.10, 2.20), MATS["dirtyglass"])
    # the jukebox, still lit: the second light in the room
    J = at(-16.60, 8.20, 0, 180)
    box(J, (-.44, -.28, 0), (.44, .28, 1.15), MATS["panelwood"], .05), lathe(J @ T((0, -.27, 1.05)) @ RX(90), [(0, 0), (.44, 0), (.44, .54), (0, .54)], MATS["panelwood"], 36)
    for s in (-1, 1):
        box(J, (s * .37 - .035, -.31, .18), (s * .37 + .035, -.275, 1.10), MATS["neonred" if "neonred" in MATS else "enamelred"], .015)
    quad(J @ T((0, -.31, .72)), .52, .34, "vending"), lamp("POINT", P(-16.6, 7.6, .9), 26, (1, .35, .15), .2)
    # the servery behind: racks, trolleys, the swing doors to the kitchen
    SN, SS, SW, SE = (wall_frame(s, SX0, SZ0, X1, Z0) for s in "NSWE")
    K.slab(SW, Z0 - SZ0, HS, "tilesq", "paintcream", 1.30, band="enamelred"), K.slab(SE, Z0 - SZ0, HS, "tilesq", "paintcream", 1.30, band="enamelred")
    K.slab(SN, X1 - SX0, HS, "tilesq", "paintcream", 1.30, [(X1 - (-22.90), 1.4, 2.35, "swing", "rustpaint")], band="enamelred")
    box(Matrix(), (SX0, -Z0, HS), (X1, -SZ0, HS + .14), MATS["ceil"])
    for i in range(3):
        x = -23.0 + i * 2.4
        box(at(x, -8.6), (-.52, -.34, .80), (.52, .34, .86), MATS["stainless"] if "stainless" in MATS else MATS["steel"], .01)
        for k in range(3):
            box(at(x, -8.6), (-.50, -.32, .10 + k * .33), (.50, .32, .13 + k * .33), MATS["chrome"], .004)
    put("metal_trolley_01" if "metal_trolley_01" in I.LIB else "wheelchair_01", (-18.2, -7.4, 0, 40)) if 0 else None
    A.rubble(-19.4, -6.4, .35, .5, mat="ceil", wood=False), papers(-20.2, -7.6, .002, 7, .9, ("doc2", "newspaper"))
    # what happened: the police officer in the last booth, the crowd that ran for the street
    A.corpse("prone_cop", -21.30, 5.90, 150, pool=1.4), A.mark(W @ T((Z1 - 6.4, -.03, 1.25)), "spatter1", 1.0), A.casings(-21.6, 5.0, 40, .6)
    A.corpse("prone_man", -19.4, 3.1, 72, pool=1.1), A.garment(-20.3, 1.2), A.shoe(-19.0, 2.2), A.shoe(-18.4, 1.3, side=True)
    A.glass_bits(-20.4, 7.2, 300, .7), A.drop("dining_chair_02", -19.6, 6.2, 30, (88, 0))
    papers(-19.8, 4.0, .002, 16, 1.6, ("doc0", "doc2", "newspaper")), debris(-19.2, 5.4, 0, 70, 1.1)
    A.picture(W @ T((Z1 - 2.6, -.03, 1.95)), "poster1", .45, -3, 0), A.picture(S @ T((L_ - 1.4, -.03, 1.95)), "poster2", .5, 2, 0)
    A.mark(N @ T((3.4, -.12, 1.3)), "hands", .8, 4)
    # light: the window, the jukebox, and two pendants left burning over the counter
    for i, (z, e) in enumerate(((-0.4, 52), (3.0, 64), (6.4, 0))):
        pendant(CX - .75, z, H, 2.25, e, e > 0)
    pendant(-21.2, 1.4, H, 2.25, 34), pendant(-21.2, 6.6, H, 2.25, 0, False)
    lamp("POINT", P(-19.4, -7.2, 2.5), 22, (.85, .82, .70), .12)
    fill(X0, Z0, X1, Z1, H, 30), fill(SX0, SZ0, X1, Z0, HS, 22)
    lamp("AREA", P(-19.6, 2.4, H - .30), 50, (.88, .82, .68), 5.0, aim=P(-19.6, 2.4, 0))       # a breath off the tin ceiling, so it is not a black lid


def room_kitchen():
    """The hotel block's kitchen, after HABS CA-2781 sheet 3: 14.65 x 7.52 m behind the diner, with the cold room in the
    north-west corner, the range against the north wall and the step down to the alley. One burner is still alight."""
    side_extras()
    H = 3.20
    X0, Z0, X1, Z1 = -30.25, -17.83, -15.60, -10.31
    P = lambda x, z, y=0.0: at(x, z, y).translation
    floor(X0, Z0, X1, Z1, "tilesq" if "tilesq" in MATS else "checker")
    N, S, W, E = (wall_frame(s, X0, Z0, X1, Z1) for s in "NSWE")
    L_, D_ = X1 - X0, Z1 - Z0
    box(Matrix(), (X0, -Z1, H), (X1, -Z0, H + .14), MATS["concwall"])
    K.slab(N, L_, H, "tilesq", "paintcream", 1.80, [(L_ - (-19.50 - X0), 1.1, 2.30, "metal")], band="enamelred")
    K.slab(S, L_, H, "tilesq", "paintcream", 1.80, [(X1 - (-22.90), 1.4, 2.35, "swing", "rustpaint")], band="enamelred")
    K.slab(W, D_, H, "tilesq", "paintcream", 1.80, band="enamelred"), K.slab(E, D_, H, "tilesq", "paintcream", 1.80, band="enamelred")
    # the drain channel the whole floor falls to, from the range to the alley door
    box(Matrix(), (-25.6, 10.55, .002), (-19.4, 10.67, .012), MATS["iron"])
    box(Matrix(), (-19.52, -17.6, .002), (-19.40, 10.67, .012), MATS["iron"])
    for x in [-25.4 + i * .42 for i in range(15)]:
        box(Matrix(), (x, 10.56, .012), (x + .22, 10.66, .022), MATS["iron"], .004)
    # the range along the north wall, its hood, and the one burner still lit
    RG = at(-25.50, -15.55)
    box(RG, (-2.40, -.45, 0), (2.40, .45, .14), MATS["iron"], .02), box(RG, (-2.40, -.45, .14), (2.40, .45, .85), MATS["stainless"] if "stainless" in MATS else MATS["steel"], .015)
    for i in range(8):
        q = RG @ T((-2.10 + i * .60, -.18 + (i % 2) * .40, .85))
        lathe(q, [(0, 0), (.17, 0), (.17, .015), (.14, .03), (0, .03)], MATS["iron"], 10)
    box(RG, (-2.60, -.60, 2.00), (2.60, .60, 2.12), MATS["stainless"] if "stainless" in MATS else MATS["steel"], .02)
    for s in (-1, 1):
        box(RG, (s * 2.52, -.60, 2.12), (s * 2.60, .60, H), MATS["iron"], .01)
    lamp("SPOT", P(-24.90, -15.5, 1.00), 190, (1, .50, .16), .10, aim=P(-24.6, -14.2, .2), angle=120, blend=.6)
    lamp("POINT", P(-24.90, -15.5, .92), 55, (1, .42, .12), .06)
    put("CookingPot_01" if "CookingPot_01" in I.LIB else "wooden_bucket_02", RG @ T((.9, -.1, .88)))
    # cold room in the north west: the door ajar, meat on the rail
    CX0, CZ0, CX1, CZ1 = -30.05, -17.60, -27.15, -15.20
    for a, b, c, d in ((CX1 - .12, CZ0, CX1, CZ1), (CX0, CZ1 - .12, CX1 - 1.30, CZ1)):
        box(Matrix(), (a, -d, 0), (b, -c, 2.35), MATS["panelwhite"] if "panelwhite" in MATS else MATS["enamel"])
    box(at(CX1 - .70, CZ1 - .06, 0, 28), (-.62, -.05, 0), (.62, .05, 2.20), MATS["enamel"], .02)      # the door standing open
    tube([at(CX0 + .3, CZ0 + .7, 2.05).translation, at(CX1 - .4, CZ0 + .7, 2.05).translation], .022, MATS["chrome"])
    for i, x in enumerate((-29.5, -28.9, -28.2, -27.6)):
        tube([at(x, CZ0 + .7, 2.03).translation, at(x, CZ0 + .7, 1.52).translation], .008, MATS["chrome"])
        box(at(x, CZ0 + .7, 1.05 - i * .04), (-.17, -.13, 0), (.17, .13, .48), MATS["corpse_hair"] if "corpse_hair" in MATS else MATS["blooddry"], .07)
    lamp("POINT", P(-28.6, -16.3, 2.15), 14, (.80, .86, .92), .07)
    # prep table in the middle, pot rack over it
    PT = at(-21.50, -13.20, 0, 8)
    box(PT, (-1.20, -.45, .78), (1.20, .45, .90), MATS["panelwood"], .015)
    for u in (-1.10, 1.10):
        for v in (-.36, .36):
            box(PT, (u - .04, v - .04, 0), (u + .04, v + .04, .78), MATS["panelwood"], .006)
    tube([at(-22.7, -13.2, 2.30).translation, at(-20.3, -13.2, 2.30).translation], .018, MATS["iron"])
    for i, x in enumerate((-22.4, -21.9, -21.4, -20.9, -20.4)):
        tube([at(x, -13.2, 2.29).translation, at(x, -13.2, 2.05 - (i % 2) * .09).translation], .006, MATS["iron"])
        lathe(at(x, -13.2, 1.84 - (i % 2) * .09), [(0, 0), (.14, .02), (.15, .20), (.13, .21), (.12, .04), (0, .03)], MATS["iron"], 18)
    papers(-21.3, -13.0, .905, 3, .3, ("doc2",)), put("kitchen_knife_01" if "kitchen_knife_01" in I.LIB else "vintage_stapler", PT @ T((.35, .06, .90)) @ RZ(24))
    # the three sinks on the south wall, the pass with its heat lamps, shelving on the west
    SK = at(-27.60, -10.75)
    box(SK, (-1.40, -.36, .0), (1.40, .36, .88), MATS["stainless"] if "stainless" in MATS else MATS["steel"], .012)
    for i in range(3):
        box(SK, (-1.20 + i * .86, -.26, .74), (-.48 + i * .86, .26, .88), MATS["black"], .02)
        tube([SK @ Vector((-.84 + i * .86, .22, .88)), SK @ Vector((-.84 + i * .86, .22, 1.34)), SK @ Vector((-.84 + i * .86, -.02, 1.30))], .013, MATS["chrome"])
    for z in (1.60, 1.98):
        box(S @ T((0, 0, 0)), (L_ - (-29.9 - X0), -.28, z), (L_ - (-26.2 - X0), 0, z + .03), MATS["chrome"], .004)
    PS = at(-18.50, -10.70)
    box(PS, (-1.50, -.34, .92), (1.50, .34, 1.02), MATS["stainless"] if "stainless" in MATS else MATS["steel"], .012)
    for x in (-19.2, -17.8):
        lathe(at(x, -10.72, 1.92), [(0, 0), (.13, .03), (.12, .13), (0, .13)], MATS["enamelred"], 16)
        lamp("SPOT", P(x, -10.72, 1.86), 95, (1, .56, .22), .07, aim=P(x, -10.6, 1.0), angle=90, blend=.6)
    for z in (1.55, 1.95, 2.35):
        box(W, (D_ - (-11.6 - Z0), -.30, z), (D_ - (-16.0 - Z0), 0, z + .035), MATS["panelwood"], .005)
        bottles(W @ T((D_ - (-13.0 - Z0), -.15, z + .035)), 2.6, 11, .24)
    # the two piers the drawing shows
    for x in (-25.90, -20.80):
        box(at(x, -15.90), (-.26, -.26, 0), (.26, .26, H), MATS["concwall"], .02)
        box(at(x, -15.90), (-.30, -.30, 0), (.30, .30, 1.15), MATS["tilesq"] if "tilesq" in MATS else MATS["enamel"], .01)
    # what happened: they were still serving when it started
    A.corpse("prone_man", -23.0, -13.6, 112, pool=1.0), A.garment(-24.2, -12.1, "linen", 30, 0, 1.1)
    A.drop("wooden_bucket_02", -26.4, -12.6, 20, (70, 0)), flat(-26.2, -12.4, .004, 1.8, 1.3, "puddle")
    papers(-22.0, -11.4, .002, 7, 1.0, ("doc0", "newspaper")), debris(-24.6, -14.4, 0, 60, 1.0), A.glass_bits(-26.9, -11.3, 160, .5)
    A.mark(S @ T((L_ - (-21.4 - X0), -.03, 1.35)), "handdrag", .5, 4)
    pendant(-21.50, -13.20, H, 2.35, 44), pendant(-27.60, -12.60, H, 2.35, 30), pendant(-18.60, -14.80, H, 2.35, 0, False)
    lamp("AREA", P(-23.0, -14.0, H - .25), 40, (.86, .84, .72), 6.0, aim=P(-23.0, -14.0, 0))
    WH = wall_frame("N", X0, Z0, X1, Z1) @ T((-23.40 - X0, 0, 1.95))      # caged inspection lamp on its hook: what lights the far end
    tube([WH @ Vector((0, 0, .30)), WH @ Vector((0, -.26, .22)), WH @ Vector((0, -.26, 0))], .009, MATS["black"])
    lathe(WH @ T((0, -.26, -.04)), [(0, 0), (.085, .05), (.085, .13), (0, .14)], MATS["enamel"], 16)
    for k in range(6):
        q = (.07 * math.cos(k * 1.05), -.26 + .07 * math.sin(k * 1.05))
        tube([WH @ Vector((q[0], q[1], -.14)), WH @ Vector((q[0], q[1], -.02))], .004, MATS["chrome"])
    lamp("SPOT", WH @ Vector((0, -.26, .09)), 150, (1, .86, .62), .07, aim=(wall_frame("N", X0, Z0, X1, Z1) @ T((-26.60 - X0, -4.2, .2))).translation, angle=120, blend=.55)
    fill(X0, Z0, X1, Z1, H, 34)



def room_drug():
    """Corvin's, after HABS CA-2781 sheet 3: the corner shop at the west end of the block, 6.68 x 6.41 m, its own back
    room behind an open partition, the street window on Broadway and the back door into the alley."""
    side_extras()
    H = 3.40
    X0, Z0, X1, Z1 = -30.25, 3.23, -23.57, 9.64
    P = lambda x, z, y=0.0: at(x, z, y).translation
    floor(X0, Z0, X1, Z1, "tilesq" if "tilesq" in MATS else "checker")
    N, S, W, E = (wall_frame(s, X0, Z0, X1, Z1) for s in "NSWE")
    L_, D_ = X1 - X0, Z1 - Z0
    box(Matrix(), (X0, -Z1, H), (X1, -Z0, H + .14), MATS["ceil"])
    for x in [X0 + .5 + i * .72 for i in range(9)]:
        box(Matrix(), (x - .07, -Z1, H - .18), (x + .07, -Z0, H), MATS["panelwood"], .012)
    K.slab(N, L_, H, "panelwood", "paintcream", 1.05, band="mahogany"), K.slab(E, D_, H, "panelwood", "paintcream", 1.05, band="mahogany")
    K.slab(W, D_, H, "panelwood", "paintcream", 1.05, [(D_ - (4.29 - Z0), 1.0, 2.25, "wood")], band="mahogany")
    K.slab(S, L_, H, "panelwood", "paintcream", 1.05, [(L_ - (-27.86 - X0), 1.1, 2.45, "glass")], band="mahogany")
    # the smashed street window, green cross outside: the main light
    G = S @ T((L_ - (-25.50 - X0), 0, 0))
    box(G, (-1.55, -.03, .95), (1.55, .02, 2.55), MATS["hole"]), box(G, (-1.5, -.035, 1.0), (-.15, -.03, 2.5), MATS["dirtyglass"])
    for x in (-1.55, 0, 1.55):
        box(G, (x - .045, -.07, .92), (x + .045, 0, 2.58), MATS["chrome"], .006)
    lamp("AREA", P(-25.50, 9.9, 1.9), 210, (.16, 1, .45), 1.5, aim=P(-26.0, 6.6, .3)), A.glass_bits(-25.6, 9.1, 300, .5)
    A.planks(G @ T((.75, -.06, 1.5)), 1.3, 1.0, 3)
    # dispensing counter, the wall of drawers behind it, the emptied fever drawer
    C = at(-26.60, 4.60)
    box(C, (-2.10, -.30, 0), (2.10, .30, 1.02), MATS["panelwood"], .012), box(C, (-2.16, -.36, 1.02), (2.16, .34, 1.07), MATS["mahogany"], .015)
    for i in range(5):
        box(C, (-1.92 + i * .82, -.32, .14), (-1.24 + i * .82, -.30, .88), MATS["mahogany"], .008)
    B = N @ T((1.2, 0, 0))
    box(B, (0, -.32, 0), (5.0, 0, .95), MATS["mahogany"], .01)
    for i in range(13):
        for j in range(3):
            o = .10 if (i * 3 + j) in (7, 19, 20, 21) else 0                # the fever drawers, pulled right out
            box(B, (.06 + i * .375, -.335 - o, .10 + j * .28), (.40 + i * .375, -.31, .35 + j * .28), MATS["panelwood"], .006)
            cylinder(B @ T((.23 + i * .375, -.335 - o, .22 + j * .28)) @ RX(90), .012, .02, MATS["brass"], n=10)
    for z in (1.15, 1.52, 1.90, 2.28):
        box(B, (0, -.24, z), (5.0, 0, z + .025), MATS["mahogany"], .003)
        for k in range(7):
            bottles(B @ T((.4 + k * .70, -.13, z + .025)), .62, 7 if z > 1.2 else 4, .25)
    quad(N @ T((3.0, -.26, 2.84)), 1.9, .42, "zh_sg_pharmacy" if "zh_sg_pharmacy" in MATS else "sg_pharmacy")
    put("CashRegister_01", C @ T((1.5, 0, 1.07)) @ RZ(176), s=.85), I.bankers_lamp(C @ T((-.8, .06, 1.07))), lamp("POINT", P(-27.4, 4.5, 1.32), 62, (1, .74, .40), .06)
    papers(-26.9, 4.6, 1.075, 7, .5), put("vintage_microscope", C @ T((-1.6, .0, 1.07)) @ RZ(30))
    # two gondolas, one pushed over in the rush
    for x, tip in ((-28.50, 0), (-26.90, 1)):
        M = at(x, 6.9, .28 if tip else 0, 0) @ (RX(74) if tip else RX(0))
        box(M, (-1.05, -.02, 0), (1.05, .02, 1.45), MATS["panelwhite"] if "panelwhite" in MATS else MATS["enamel"], .004)
        for z in (.08, .48, .88, 1.25):
            box(M, (-1.05, -.26, z), (1.05, .26, z + .02), MATS["panelwhite"] if "panelwhite" in MATS else MATS["enamel"], .003)
            if not tip:
                for s_ in (-.14, .14):
                    for k in range(3):
                        bottles(M @ T((-.68 + k * .68, s_, z + .02)), .6, 6 if z > .3 else 3, .22)
        for u in (-1.05, 1.05):
            box(M, (u - .012, -.26, 0), (u + .012, .26, 1.45), MATS["panelwhite"] if "panelwhite" in MATS else MATS["enamel"], .003)
    for _ in range(70):
        Q = at(rnd.gauss(-26.4, .8), rnd.gauss(7.4, .8), .02, rnd.uniform(0, 360)) @ RX(90)
        cylinder(Q, rnd.uniform(.014, .03), rnd.uniform(.05, .13), MATS[f"vial{rnd.randrange(5)}"] if "vial0" in MATS else MATS["porcelain"], n=10)
    # the open partition and the back room the drawing shows
    for z0, z1 in ((Z0 + .1, 4.2), (6.6, Z1 - .1)):
        box(Matrix(), (-25.62, -z1, 0), (-25.38, -z0, H), MATS["panelwood"], .014)
    box(Matrix(), (-25.62, -6.6, 2.35), (-25.38, -4.2, H), MATS["panelwood"], .014)
    put("cardboard_box_01", (-29.70, 9.00, 0, 12)), put("cardboard_box_01", (-29.10, 9.05, 0, -20), s=.8), put("wooden_ladder", at(-24.3, 8.4, 0, 70) @ RX(12), s=.8)
    # the queue, and the crush at the door
    A.corpse("prone_woman", -27.0, 7.0, 62, pool=1.2), A.corpse("sit_man", -29.6, 5.3, 92, pool=.8), A.corpse("slump_woman", -24.4, 8.6, 200, y=-.02, pool=.8)
    A.mark(W @ T((D_ - (6.4 - Z0), -.03, 1.95)), "w_nohelp", 1.5, -2)
    papers(-27.0, 7.4, .002, 20, 1.6, ("doc0", "doc2", "doc3")), debris(-27.2, 7.0, 0, 110, 1.6, "ceil", .013)
    flat(-27.4, 6.6, .004, 2.0, 1.2, "puddle"), A.garment(-28.6, 8.4), A.shoe(-26.4, 6.0), A.shoe(-26.0, 5.6, side=True)
    put("folding_wooden_stool", (-29.6, 3.9)), put("potted_plant_01", (-24.1, 3.8), s=.8)
    for x, z, e in ((-27.4, 5.2, 46), (-27.4, 8.0, 30), (-24.6, 6.4, 0)):
        pendant(x, z, H, 2.30, e, e > 0)
    TQ = at(-28.55, 7.80, .035, 24) @ RY(90)                                # the torch somebody dropped when the queue went over
    lathe(TQ, [(0, 0), (.032, 0), (.032, .17), (.042, .19), (.042, .215), (0, .22)], MATS["chrome"], 18)
    cylinder(TQ @ T((0, 0, .218)), .040, .006, MATS["opal"], n=20)
    lamp("SPOT", at(-28.40, 7.86, .045).translation, 130, (1, .90, .70), .05, aim=at(-25.20, 8.70, .12).translation, angle=50, blend=.35)
    fill(X0, Z0, X1, Z1, H, 30)


def room_upper():
    """The hotel's second floor, after HABS CA-2781 sheet 5: one corridor about 79 m long with three corners, wrapping the
    light wells. Numbered doors both sides; only 203 and 206 open. Three places are lit, the rest you feel your way along."""
    side_extras()
    H, W_ = 2.95, .95                                                       # half width: the drawing gives 1.6 m, widened to 1.9
    P = lambda x, z, y=0.0: at(x, z, y).translation
    # centreline: lift lobby, west, south, west, north, east to the dead end
    CL = [(4.33, -6.76), (-11.145, -6.76), (-11.145, 4.21), (-24.86, 4.21), (-24.86, -20.03), (-10.36, -20.03)]
    BOX = [(-4.03, -7.71, 4.33, -5.81), (-12.095, -7.71, -4.03, -5.81), (-12.095, -5.81, -10.195, 5.16),
           (-24.86 - W_, 3.26, -10.195, 5.16), (-25.81, -19.08, -23.91, 3.26), (-25.81, -20.98, -10.36, -19.08)]
    for x0, z0, x1, z1 in BOX:
        floor(x0, z0, x1, z1, "hallfloor" if "hallfloor" in MATS else "checker")
        box(Matrix(), (x0, -z1, H), (x1, -z0, H + .13), MATS["ceil"])
    # the runner down the middle, worn white where everyone walked
    for (ax, az), (bx, bz) in zip(CL, CL[1:]):
        if abs(ax - bx) > .1:
            box(Matrix(), (min(ax, bx), -az - .62, .004), (max(ax, bx), -az + .62, .012), MATS["runner"])
        else:
            box(Matrix(), (ax - .62, -max(az, bz), .004), (ax + .62, -min(az, bz), .012), MATS["runner"])
    # ---------------------------------------------------------------- walls. (side, fixed, from, to, [(where, kind, number)])
    def run(F, a, b, doors=()):
        K.slab(F, b - a, H, "panelwood", "paperolive", 1.10, [(d[0] - a, 1.0, 2.25, d[1], *d[2:]) for d in doors], band="mahogany")
    def numbered(F, x, n, open_=False, glow=0):
        quad(F @ T((x, -.045, 2.42)), .20, .13, "bw_doc2" if "bw_doc2" in MATS else "doc2")
        text(F @ T((x, -.05, 2.42)), n, .085, MATS["ink"], depth=.0015)
        box(F, (x - .50, -.03, 2.30), (x + .50, 0, 2.62), MATS["dirtyglass"])        # the fanlight over every door
        box(F, (x - .52, 0, 2.28), (x + .52, .22, 2.64), MATS["black"])              # the room behind it is dark, not sky
        if open_:
            lamp("AREA", F @ Vector((x, -.55, 1.30)), 42, (1, .78, .46), .9, aim=F @ Vector((x, -3.2, .3)))
        if glow:                                                            # somebody left a lamp on behind a locked door
            box(F, (x - .50, -.028, 2.30), (x + .50, -.024, 2.62), MATS["opal"])
            lamp("AREA", F @ Vector((x, -.30, 2.46)), glow, (1, .80, .50), .8, aim=F @ Vector((x, -2.6, 1.0)))
            box(F, (x - .48, -.10, .004), (x + .48, -.02, .030), MATS["opal"])
            lamp("AREA", F @ Vector((x, -.26, .055)), glow * .5, (1, .78, .46), .5, aim=F @ Vector((x, -2.2, .10)))
    # outer face: the rooms on the street and the alley
    NW = wall_frame("N", -25.81, -20.98, -10.36, -19.08)                    # north leg, outer side
    run(NW, 0, 15.45, [(x + 25.81, "wood", ) for x in (-22.5, -19.5, -16.6, -13.6, -11.2)] + [(-15.59 + 25.81, "metal")])
    for x, n in ((-22.5, "210"), (-19.5, "212"), (-16.6, "214"), (-13.6, "216"), (-11.2, "218")):
        numbered(NW, x + 25.81, n)
    quad(NW @ T((-15.59 + 25.81, -.05, 2.38)), .72, .22, "zh_sg_exit" if "zh_sg_exit" in MATS else "sg_exit")
    lamp("AREA", NW @ Vector((-15.59 + 25.81, -.5, 1.5)), 55, (.52, .64, .92), 1.0, aim=NW @ Vector((-15.59 + 25.81, -3.0, .2)))
    WW = wall_frame("W", -25.81, -19.08, -23.91, 5.16)                      # west leg, outer side
    dz = lambda z: 5.16 - z
    run(WW, 0, 24.24, [(dz(z), "wood") for z in (-16.5, -12.0, -6.90, -2.0, 1.6)])
    for z, n in ((-16.5, "202"), (-12.0, "204"), (-6.90, "206"), (-2.0, "207"), (1.6, "208")):
        numbered(WW, dz(z), n, n == "206")
    run(wall_frame("S", -24.86 - W_, 3.26, -10.195, 5.16), 0, 14.665)       # south face of the west-running leg
    run(wall_frame("S", -12.095, -7.71, -4.03, -5.81), 0, 8.065)            # south face of the corridor east of the corner
    SE = wall_frame("S", -4.03, -7.71, 4.33, -5.81)
    run(SE, 0, 8.36)
    # inner face: the rooms round the light wells, and the dead end
    NI = wall_frame("S", -25.81, -20.98, -10.36, -19.08)
    run(NI, 0, 15.45, [(15.45 - (-13.85 + 25.81), "wood")]), numbered(NI, 15.45 - (-13.85 + 25.81), "203", True)
    WI = wall_frame("E", -25.81, -19.08, -23.91, 5.16)
    run(WI, 0, 24.24, [(z + 19.08, "wood") for z in (-15.0, -8.0, -1.5)])
    for z, n in ((-15.0, "205"), (-8.0, "209"), (-1.5, "211")):
        numbered(WI, z + 19.08, n, n == "209")
    NI2 = wall_frame("N", -24.86 - W_, 3.26, -10.195, 5.16)
    run(NI2, 0, 14.665, [(x + 25.81, "wood") for x in (-20.0, -16.0, -13.0)])
    for x, n in ((-20.0, "215"), (-16.0, "217"), (-13.0, "219")):
        numbered(NI2, x + 25.81, n, glow=24 if n == "217" else 0)
    WS = wall_frame("W", -12.095, -5.81, -10.195, 3.26)                   # outer side of the south leg: this was the hole the sky came through
    run(WS, 0, 9.07)
    EI = wall_frame("E", -12.095, -5.81, -10.195, 5.16)
    run(EI, 0, 10.97, [(z + 5.81, "wood") for z in (0.5, -3.0)])
    for z, n in ((0.5, "220"), (-3.0, "201")):
        numbered(EI, z + 5.81, n, glow=26 if n == "201" else 0)
    XS = EI @ T((9.9, -.06, 2.26))                                          # 安全出口 over the corner, the only sign in the dark legs
    box(XS, (-.33, -.05, -.11), (.33, 0, .11), MATS["enamelred"], .01), quad(XS @ T((0, -.052, 0)), .62, .20, "zh_sg_exit" if "zh_sg_exit" in MATS else "sg_exit")
    lamp("AREA", XS @ Vector((0, -.22, 0)), 34, (1, .52, .26), .5, aim=EI @ Vector((9.9, -2.4, .4)))
    box(Matrix(), (-10.36, 20.98, 0), (-10.20, 19.08, H), MATS["paperolive"])        # the dead end
    # short returns at the corners and the ends
    for x0, z0, x1, z1 in ((4.33, -7.71, 4.49, -5.81), (-25.81, -20.98, -25.65, 5.16), (-12.095, -7.71, -11.93, -6.90)):
        box(Matrix(), (x0, -z1, 0), (x1, -z0, H), MATS["paperolive"])
    # ---------------------------------------------------------------- 1 the lift lobby, the one properly lit place
    LF = wall_frame("N", -4.03, -7.71, 4.33, -5.81)
    K.slab(LF, 8.36, H, "panelwood", "paperolive", 1.10, [(0.98, 1.0, 2.25, "wood"), (2.93, 1.60, 2.55, "open"), (5.63, 1.60, 2.55, "open")], band="mahogany")
    for x, gap in ((-1.10, .30), (1.60, 0)):
        F = LF @ T((x + 4.03, 0, 0))
        for q in ((-.78, -.72), (.72, .78)):
            box(F, (q[0], -.08, 0), (q[1], .02, 2.50), MATS["oldbrass"], .012)
        box(F, (-.78, -.08, 2.44), (.78, .02, 2.52), MATS["oldbrass"], .012), box(F, (-.86, 0, -.05), (.86, .55, 2.60), MATS["black"])
        for s in (-1, 1):
            box(F, (s * gap + (0 if s < 0 else .02), -.10, .02), (s * (.70 + gap), -.03, 2.42), MATS["steel"], .01)
        cylinder(F @ T((0, -.10, 2.72)) @ RX(90), .17, .02, MATS["oldbrass"], n=24)
    lamp("SPOT", P(-1.10, -7.45, 2.05), 120, (.96, .92, .76), .20, aim=P(-1.4, -6.2, .2), angle=95, blend=.6)
    lamp("POINT", P(0.3, -7.0, 2.60), 34, (.92, .88, .72), .1)
    quad(LF @ T((4.03 + 3.05, -.05, 2.40)), .80, .24, "zh_sg_floors" if "zh_sg_floors" in MATS else "sg_floors")
    I.put("side_table_01", (2.9, -6.3, 0, -90), s=.9) if "side_table_01" in I.LIB else None
    papers(2.9, -6.3, .78, 4, .25, ("doc0", "newspaper")), put("potted_plant_02", (3.95, -7.3), s=.95)
    # ---------------------------------------------------------------- 2 the blocked fire door at the north end, and the dead end
    put("GothicCabinet_01", (-15.0, -19.9, 0, 86), s=.95), A.drop("dining_chair_02", -13.4, -20.2, 40, (84, 0))
    A.corpse("slump_woman", -11.2, -19.9, 250, y=.02), papers(-12.6, -19.8, .002, 9, .9, ("doc2", "newspaper"))
    # ---------------------------------------------------------------- 3 the long west leg: only the light from 209's half-open door
    put("vintage_day_bed", (-24.5, -11.4, 0, 90), s=.85), A.garment(-24.4, -10.6, "clothB", 70, .45, 1.6)
    A.luggage(-25.1, -4.6, 20, 3), put("vintage_suitcase", at(-24.3, -3.6, 0, 70), only="suitcase_02")
    A.corpse("sit_man", -25.2, 1.4, 96, pool=.7), A.trace(-24.8, -0.6, "drag1", .8, 4, length=2.4)
    # the woman sitting against the wall outside 206 (kept from the old room)
    A.corpse("sit_woman", -25.1, -6.0, 94, y=.02)
    # hall table by the stair head (kept: the item on it)
    put("ClassicConsole_01", (-3.0, -7.55, 0, 0), s=.92) if "ClassicConsole_01" in I.LIB else put("side_table_01", (-3.0, -7.4, 0, 0))
    papers(-3.0, -7.45, .95, 3, .2, ("doc1",))
    # dressing along the way: carpet rolled at a corner, wallpaper hanging, a trolley
    for x, z, a_ in ((-11.6, 2.4, 20), (-24.4, -17.2, 70), (-17.8, -19.9, 8)):
        A.rubble(x, z, .3, .4, mat="ceil", wood=False)
    A.mark(WI @ T((9.0, -.03, 1.35)), "handdrag", .5, 4), A.mark(NW @ T((7.2, -.12, 1.3)), "hands", .8, 3)
    for x, z in ((-11.145, -1.2), (-18.0, 4.21), (-24.86, -14.0), (-16.0, -20.03)):
        A.shoe(x + .2, z + .3, side=(x > -18))
    # ---------------------------------------------------------------- pendants: one lit in four, so the dark stretches read as dark
    for i, (x, z) in enumerate(((2.0, -6.76), (-2.4, -6.76), (-7.6, -6.76), (-11.145, -1.4), (-11.145, 2.6), (-16.0, 4.21),
                                (-21.0, 4.21), (-24.86, -0.6), (-24.86, -6.2), (-24.86, -12.0), (-24.86, -17.4), (-21.4, -20.03), (-15.0, -20.03))):
        pendant(x, z, H, 2.42, 34 if i % 3 == 0 else 0, i % 3 == 0)
    fill(-25.81, -20.98, 4.49, 5.16, H, 26)


def in_block(fn, dx, dz):
    """Build a room in its own local frame, then move everything into the hotel block's frame (origin: the main entry
    axis x the lobby column line). One frame per building; the room's own code stays readable."""
    import bpy

    def go():
        before = {o.name for o in bpy.data.objects}
        fn()
        for o in bpy.data.objects:
            if o.name not in before:
                o.matrix_world = T(Vector((dx, -dz, 0))) @ o.matrix_world
    return go


def hotel_room(paper, number, bath=True, rect=(-3.2, -2.5, 3.2, 2.5), door=1.3, win=3.0, bathx=5.55, dw="S", ww="N", bathopen=False):
    """One hotel bedroom. rect comes from HABS CA-2781 sheet 5; door and win are measured along the wall from its start."""
    side_extras()
    x0, z0, x1, z1 = rect
    H = 2.95
    floor(x0, z0, x1, z1, "floorwood"), A.torn_ceiling(x0, z0, x1, z1, H, "ceilwet", [(.6, .5, .45, .35)])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    g = {k: [] for k in "NSWE"}
    g[ww].append((win, 1.3, 1.35, "window", .85, .35, "curtain"))
    if bath:
        g["N"].append((bathx, 1.05, 2.25, "open") if bathopen else (bathx, .85, 2.05, "wood", None, 1, False, 40))
    g[dw].append((door, 1.0, 2.25, "wood", number, 1))
    I.wall(N, x1 - x0, H, paper, g["N"]), I.wall(S, x1 - x0, H, paper, g["S"]), I.wall(W, z1 - z0, H, paper, g["W"]), I.wall(E, z1 - z0, H, paper, g["E"])
    I.sky((-1.2, 2.9, .5), (.9, 2.95, 2.7)), moon(-.2, -3.1, 1.9, .2, .6, 120, 1.0)
    return N, S, W, E, H


def room_r203a():
    N, S, W, E, H = hotel_room("papergreen", "203", True, (-2.53, -2.18, 2.52, 2.17), door=1.67, win=2.20, bathx=3.90, dw="N", ww="W", bathopen=True)
    # the pharmacist lay down here and waited
    put("old_bed_frame", (-2.2, -1.15, 0, 0))
    box(at(-2.2, -1.1), (-.42, -.96, .40), (.42, .96, .56), MATS["mattress"], .06), A.garment(-2.1, -.7, "linen", 0, .57, 2.0), A.corpse("supine_man", -2.2, -1.1, 180, y=.56), A.mark(W @ T((3.7, -.05, 1.5)), "spatter0", .8), A.mark(W @ T((2.0, -.05, 1.75)), "w_sorry", 1.2, -3)
    put("ClassicNightstand_01", (-1.2, -2.15, 0, 0), s=.95), put("mantel_clock_01", (-1.2, -2.15, .60), s=.7), bottles(at(-1.05, -2.0, .60), .3, 4, .13)
    D = at(2.05, -.35, 0, -90)
    put("painted_wooden_table", D, only="painted_wooden_table", s=.85), put("painted_wooden_chair_01", (1.30, -.3, 0, 80)), I.bankers_lamp(D @ T((-.35, .1, .66))), papers(2.0, -.35, .665, 7, .16), put("vintage_microscope", D @ T((.35, .1, .66)) @ RZ(20), s=.9), put("medical_box", D @ T((.02, .18, .66)) @ RZ(-8), s=.55)
    put("GothicCabinet_01", (2.08, 1.30, 0, -90), s=.62), A.luggage(.1, 1.25, 30, 7), A.luggage(-1.3, 1.6, -30, 4), put("potted_plant_02", (-2.20, 1.78), s=.7), I.radiator(W @ T((1.2, 0, 0))), painting(W @ T((1.2, 0, 1.75)), .5, .6, "hanging_picture_frame_01", 6), painting(E @ T((2.1, 0, 1.8)), .5, .6, "fancy_picture_frame_01", -4)
    flat(-.2, .4, .005, 2.6, 1.8, "rug_blue"), A.trace(.8, .6, "steps", .5, 30), papers(.3, .7, .010, 12, .9, ("doc2", "doc3", "doc0")), A.glass_bits(-.6, -1.5, 80, .3), A.shoe(-1.2, .2), A.shoe(-1.35, .35, side=True), debris(0, .5, 0, 90, 1.4, "plastergrey", .013), A.rubble(.6, .5, .25, .3, mat="ceilwet"), flat(1.9, -1.9, .004, 1.1, .8, "puddle")
    for i in range(3):
        A.picture(E @ T((1.75 + i * .36, -.05, 1.35)), ("doc3", "photo1", "doc1")[i], .20, rnd.uniform(-6, 6))
    lamp("POINT", at(1.95, -1.2, 1.9).translation, 9, (1, .7, .42), .2), I.sconce(W @ T((3.75, 0, 1.75)), True, 12), lamp("POINT", at(.4, .9, 2.4).translation, 75, (1, .72, .45), .25)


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
    N, S, W, E, H = hotel_room("paperred", "206", False, (-2.165, -2.715, 2.165, 2.715), door=4.11, win=2.70, dw="E", ww="W")
    # the manager's desk: accounts in order, the manager not
    D = at(-.75, -1.05)
    (box(D, (-.95, -.42, 0), (-.40, .42, .74), MATS["mahogany"], .01), box(D, (.40, -.42, 0), (.95, .42, .74), MATS["mahogany"], .01), box(D, (-.95, .34, .1), (.95, .40, .74), MATS["mahogany"], .01), box(D, (-1.02, -.48, .74), (1.02, .48, .79), MATS["mahogany"], .015))
    I.bankers_lamp(D @ T((-.65, .15, .79))), papers(-.8, -1.05, .795, 9, .25), put("binder_notebook", D @ T((.15, -.05, .79)) @ RZ(12)), put("vintage_stapler", D @ T((.55, -.15, .79)) @ RZ(50)), I.ashtray(D @ T((.70, .15, .79))), put("vintage_telephone_wall_clock", N @ T((5.2, 0, 1.6)), wall=True)
    put("ArmChair_01", (-.75, -1.95, 0, 180), s=.8), A.corpse("chair_man", -.75, -1.85, 0, y=.05), A.mark(N @ T((2.0, -.05, 1.5)), "spatter1", .9), A.drop("service_pistol", -.2, -1.9, 40, (0, 90))
    safe(E @ T((1.75, 0, 0))), painting(E @ T((1.75, -.02, 2.05)) @ T((.55, 0, -.1)), .6, .7, "fancy_picture_frame_02", 24)
    put("drawer_cabinet", (-1.88, 1.05, 0, 90)), put("GothicCabinet_01", (-1.85, .2, 0, 90), s=.62), put("Shelf_01", (-1.88, -1.75, 0, 90), s=.9), I.key_cabinet(N @ T((3.15, 0, .95)), 1.3, .7, 5, 3), put("marble_bust_01", (2.75, -2.1, 0, -30), s=1.3), put("side_table_01", (-2.55, 1.85, 0, 90)), put("boombox", (-2.6, 1.85, .55, 100))
    flat(-.4, .55, .005, 3.0, 2.0, "rug_red"), A.drop("dining_chair_02", -.2, .5, 120, (88, 0)), A.trace(.8, 1.2, "drag1", .7, 160, length=1.6), papers(.4, .6, .010, 22, 1.1), A.glass_bits(-1.4, .5, 60, .3), put("wine_bottles_01", (-1.5, .3, 0, 0), only=[I.library("wine_bottles_01")[0][0].name]), debris(0, .5, 0, 80, 1.4, "plastergrey", .013), A.rubble(.6, .5, .22, .25, mat="ceilwet"), A.garment(-1.7, 1.2), A.mark(S @ T((3.6, -.05, 1.6)), "w_ran", 1.1, 2)
    # the manager's own papers: the register, the complaint about the water, the board with one key gone
    RG = at(-.75, -1.05, .795, 6)
    for k in range(2):
        box(RG, (-.21 + k * .005, -.15, k * .018), (.21, .15, .018 + k * .018), MATS["paper"], .003)
    quad(RG @ T((0, 0, .038)), .40, .28, "zh_doc0" if "zh_doc0" in MATS else "doc0")
    quad(at(-.30, -1.05, .800, -14) @ T((0, 0, .002)), .21, .28, "zh_doc2" if "zh_doc2" in MATS else "doc2")
    KB = N @ T((3.15, 0, 1.62))
    for r_ in range(3):
        for c in range(6):
            q = KB @ T((-.52 + c * .21, -.03, .30 - r_ * .22))
            box(q, (-.085, -.012, 0), (.085, 0, .015), MATS["mahogany"], .003)
            if not (r_ == 0 and c == 3):
                for u in (-.03, .03):
                    tube([q @ Vector((u, -.014, 0)), q @ Vector((u, -.016, -.13))], .004, MATS["brass"])
                    cylinder(q @ T((u, -.016, -.15)) @ RX(90), .022, .004, MATS["oldbrass"], n=12)
    I.sconce(W @ T((3.1, 0, 1.75)), True, 12), I.sconce(E @ T((3.6, 0, 1.75)), True, 10), lamp("POINT", at(.6, .8, 2.4).translation, 75, (1, .70, .42), .25), lamp("POINT", at(2.3, .9, 2.2).translation, 18, (1, .8, .55), .15)


# ---------------------------------------------------------------- flat 301: the captain's own front door
def room_flat():
    side_extras()
    x0, z0, x1, z1, H = -2.38, -2.31, 2.37, 2.31, 3.10               # 同 304，图纸的起居室尺寸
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
    painting(E @ T((4.1, 0, 1.9)), .9, 1.1, "fancy_picture_frame_02", -5), painting(W @ T((3.5, 0, 1.85)), .5, .6, "hanging_picture_frame_02", 3), painting(W @ T((4.3, 0, 1.8)), .5, .6, "hanging_picture_frame_03", -3), quad(S @ T((5.6, -.05, 1.75)), 1.5, 1.05, "citymap"), box(N, (3.4, -.03, 1.35), (4.0, 0, 2.15), MATS["oldbrass"], .01), text(N @ T((3.7, -.04, 1.75)), "6", .44, MATS["iron"], depth=.01)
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
    A.mark(E @ T((2.1, -.03, 1.8)), "w_lied", 1.3, -3), A.mark(S @ T((5.2, -.03, 1.7)), "w_notsleep", 1.4, 2), quad(N @ T((6.6, -.03, 2.45)), 1.5, .30, "bwx_h_reg"), A.picture(W @ T((1.7, -.03, 1.85)), "sg_floors", .5, 2, 0), A.mark(at(-.10, -.35, 1.0), "hands", .4, 6)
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


I.ROOMS.update(diner=room_diner, kitchen=room_kitchen, drug=room_drug, upper=room_upper,
               r203a=in_block(room_r203a, -12.995, -16.905), r206a=in_block(room_r206a, -27.975, -8.295), flat=room_flat, chief=room_chief, records=room_records, pump=room_pump, voss=room_voss)
I.WEATHER.update(diner=dict(dust=.45, grime=.75, fade=.32), kitchen=dict(dust=.35, grime=.9, fade=.32), drug=dict(dust=.5, grime=.75, fade=.34), upper=dict(dust=.6, grime=.65, fade=.32), r203a=dict(dust=.6, grime=.65, fade=.34), r206a=dict(dust=.55, grime=.6, fade=.32),
                 flat=dict(dust=.6, grime=.6, fade=.34), chief=dict(dust=.55, grime=.6, fade=.32), records=dict(dust=.55, grime=.7, fade=.36), pump=dict(dust=.2, grime=.95, fade=.3), voss=dict(dust=.3, grime=.6, fade=.28))
