def room_diner():
    """Marlowe's, after HABS CA-2781 sheet 3: the long room on the west side of the hotel block, 7.8 x 14.8 m,
    with the servery behind it and two swing doors to the kitchen. Coordinates shared with the rest of the block."""
    side_extras()
    H, HS = 3.60, 3.10
    X0, Z0, X1, Z1 = -23.57, -5.29, -15.77, 9.47                            # the room itself
    SX0, SZ0 = -24.12, -10.31                                               # servery behind it
    P = lambda x, z, y=0.0: at(x, z, y).translation
    floor(X0, Z0, X1, Z1, "checker"), floor(SX0, SZ0, X1, Z0, "checker")
    I.flat(-19.6, 2.0, .005, 6.4, 13.0, "runner") if "runner" in MATS else None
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
    box(at(CX, 2.50), (-.44, -4.56, 1.00), (.44, 4.56, 1.05), MATS["marbletop"], .015)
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
    box(BK, (2.0, -.02, 1.90), (12.4, -.01, 2.62), MATS["mirror"]), box(BK, (1.9, -.56, 0), (12.5, 0, .92), MATS["stainless"] if "stainless" in MATS else "steel", .01)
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
        lathe(at(-20.70, z), [(.30, 0), (.30, 1.18), (.34, 1.22), (.30, 1.26), (.28, H)], MATS["concwall"], 4)
        box(at(-20.70, z), (-.33, -.33, 0), (.33, .33, 1.20), MATS["panelwood"], .012)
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
        box(at(x, -8.6), (-.52, -.34, .80), (.52, .34, .86), MATS["stainless"] if "stainless" in MATS else "steel", .01)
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
    lamp("POINT", P(-19.4, -7.2, 2.5), 8, (.85, .82, .70), .12)
