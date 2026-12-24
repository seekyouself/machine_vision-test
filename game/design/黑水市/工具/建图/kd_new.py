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
    box(RG, (-2.40, -.45, 0), (2.40, .45, .14), MATS["iron"], .02), box(RG, (-2.40, -.45, .14), (2.40, .45, .85), MATS["stainless"] if "stainless" in MATS else "steel", .015)
    for i in range(8):
        q = RG @ T((-2.10 + i * .60, -.18 + (i % 2) * .40, .85))
        lathe(q, [(0, 0), (.17, 0), (.17, .015), (.14, .03), (0, .03)], MATS["iron"], 10)
    box(RG, (-2.60, -.60, 2.00), (2.60, .60, 2.12), MATS["stainless"] if "stainless" in MATS else "steel", .02)
    for s in (-1, 1):
        box(RG, (s * 2.52, -.60, 2.12), (s * 2.60, .60, H), MATS["iron"], .01)
    lamp("SPOT", P(-24.90, -15.5, 1.00), 95, (1, .50, .16), .10, aim=P(-24.6, -14.2, .2), angle=120, blend=.6)
    lamp("POINT", P(-24.90, -15.5, .92), 22, (1, .42, .12), .06)
    put("CookingPot_01" if "CookingPot_01" in I.LIB else "wooden_bucket_02", RG @ T((.9, -.1, .88)))
    # cold room in the north west: the door ajar, meat on the rail
    CX0, CZ0, CX1, CZ1 = -30.05, -17.60, -27.15, -15.20
    for a, b, c, d in ((CX1 - .12, CZ0, CX1, CZ1), (CX0, CZ1 - .12, CX1 - 1.30, CZ1)):
        box(Matrix(), (a, -d, 0), (b, -c, 2.35), MATS["panelwhite"] if "panelwhite" in MATS else "enamel")
    box(at(CX1 - .70, CZ1 - .06, 0, 28), (-.62, -.05, 0), (.62, .05, 2.20), MATS["enamel"], .02)      # the door standing open
    tube([at(CX0 + .3, CZ0 + .7, 2.05).translation, at(CX1 - .4, CZ0 + .7, 2.05).translation], .022, MATS["chrome"])
    for i, x in enumerate((-29.5, -28.9, -28.2, -27.6)):
        tube([at(x, CZ0 + .7, 2.03).translation, at(x, CZ0 + .7, 1.52).translation], .008, MATS["chrome"])
        box(at(x, CZ0 + .7, 1.05 - i * .04), (-.17, -.13, 0), (.17, .13, .48), MATS["corpse"] if "corpse" in MATS else "blooddry", .07)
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
    box(SK, (-1.40, -.36, .0), (1.40, .36, .88), MATS["stainless"] if "stainless" in MATS else "steel", .012)
    for i in range(3):
        box(SK, (-1.20 + i * .86, -.26, .74), (-.48 + i * .86, .26, .88), MATS["black"], .02)
        tube([SK @ Vector((-.84 + i * .86, .22, .88)), SK @ Vector((-.84 + i * .86, .22, 1.34)), SK @ Vector((-.84 + i * .86, -.02, 1.30))], .013, MATS["chrome"])
    for z in (1.60, 1.98):
        box(S @ T((0, 0, 0)), (L_ - (-29.9 - X0), -.28, z), (L_ - (-26.2 - X0), 0, z + .03), MATS["chrome"], .004)
    PS = at(-18.50, -10.70)
    box(PS, (-1.50, -.34, .92), (1.50, .34, 1.02), MATS["stainless"] if "stainless" in MATS else "steel", .012)
    for x in (-19.2, -17.8):
        lathe(at(x, -10.72, 1.92), [(0, 0), (.13, .03), (.12, .13), (0, .13)], MATS["enamelred"], 16)
        lamp("SPOT", P(x, -10.72, 1.86), 30, (1, .56, .22), .07, aim=P(x, -10.6, 1.0), angle=90, blend=.6)
    for z in (1.55, 1.95, 2.35):
        box(W, (D_ - (-11.6 - Z0), -.30, z), (D_ - (-16.0 - Z0), 0, z + .035), MATS["panelwood"], .005)
        bottles(W @ T((D_ - (-13.0 - Z0), -.15, z + .035)), 2.6, 11, .24)
    # the two piers the drawing shows
    for x in (-25.90, -20.80):
        box(at(x, -15.90), (-.26, -.26, 0), (.26, .26, H), MATS["concwall"], .02)
        box(at(x, -15.90), (-.30, -.30, 0), (.30, .30, 1.15), MATS["tilesq"] if "tilesq" in MATS else "enamel", .01)
    # what happened: they were still serving when it started
    A.corpse("prone_man", -23.0, -13.6, 112, pool=1.0), A.garment(-24.2, -12.1, "linen", 30, 0, 1.1)
    A.drop("wooden_bucket_02", -26.4, -12.6, 20, (70, 0)), flat(-26.2, -12.4, .004, 1.8, 1.3, "puddle")
    papers(-22.0, -11.4, .002, 7, 1.0, ("doc0", "newspaper")), debris(-24.6, -14.4, 0, 60, 1.0), A.glass_bits(-26.9, -11.3, 160, .5)
    A.mark(S @ T((L_ - (-21.4 - X0), -.03, 1.35)), "handdrag", .5, 4)
    lamp("POINT", P(-22.4, -14.6, 2.9), 12, (.86, .84, .72), .1), lamp("POINT", P(-27.6, -12.6, 2.9), 9, (.86, .84, .72), .1)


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
    lamp("AREA", P(-25.50, 9.9, 1.9), 85, (.16, 1, .45), 1.5, aim=P(-26.0, 6.6, .3)), A.glass_bits(-25.6, 9.1, 300, .5)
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
    put("CashRegister_01", C @ T((1.5, 0, 1.07)) @ RZ(176), s=.85), I.bankers_lamp(C @ T((-.8, .06, 1.07))), lamp("POINT", P(-27.4, 4.5, 1.32), 24, (1, .74, .40), .06)
    papers(-26.9, 4.6, 1.075, 7, .5), put("vintage_microscope", C @ T((-1.6, .0, 1.07)) @ RZ(30))
    # two gondolas, one pushed over in the rush
    for x, tip in ((-28.50, 0), (-25.50, 1)):
        M = at(x, 6.9, .28 if tip else 0, 0) @ (RX(74) if tip else RX(0))
        box(M, (-1.05, -.02, 0), (1.05, .02, 1.45), MATS["panelwhite"] if "panelwhite" in MATS else "enamel", .004)
        for z in (.08, .48, .88, 1.25):
            box(M, (-1.05, -.26, z), (1.05, .26, z + .02), MATS["panelwhite"] if "panelwhite" in MATS else "enamel", .003)
            if not tip:
                for s_ in (-.14, .14):
                    for k in range(3):
                        bottles(M @ T((-.68 + k * .68, s_, z + .02)), .6, 6 if z > .3 else 3, .22)
        for u in (-1.05, 1.05):
            box(M, (u - .012, -.26, 0), (u + .012, .26, 1.45), MATS["panelwhite"] if "panelwhite" in MATS else "enamel", .003)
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
    for x, z, e in ((-27.4, 5.2, 24), (-27.4, 8.0, 0), (-24.6, 6.4, 0)):
        pendant(x, z, H, 2.30, e, e > 0)
