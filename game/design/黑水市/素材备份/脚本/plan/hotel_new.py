def room_hotel():
    """Hotel lobby, after HABS CA-2781 sheet 3 (plan), sheet 13 (section B) and sheet 14 (lobby ceiling and column).
    16.44 x 10.86 m and two storeys high, with the entry on Broadway, the lift and stair hall on the north west,
    the desk alcove on the north east, and a mezzanine gallery over both. Three lit places, the rest dark."""
    H, HM, MZ, SOF = 5.80, 3.40, 3.76, 3.40                                 # lobby, alcoves, mezzanine floor top, its soffit
    X0, Z0, X1, Z1 = -6.02, -6.96, 10.42, 3.90                              # the lobby itself
    EX0, EX1, EZ1 = -1.56, 1.62, 9.64                                       # entry from the street
    RX0, RZ0 = 2.62, -10.31                                                 # desk alcove
    FX1, FZ0 = -2.56, -11.70                                                # lift and stair hall
    P = lambda x, z, y=0.0: at(x, z, y).translation
    def slab(x0, z0, x1, z1, y, t, mat="ceil"):
        box(Matrix(), (x0, -z1, y), (x1, -z0, y + t), MATS[mat])
    # ---------------------------------------------------------------- floors
    floor(X0, Z0, X1, Z1, "checker"), floor(EX0, Z1, EX1, EZ1, "marbletop"), floor(RX0, RZ0, X1, Z0, "checker"), floor(X0, FZ0, FX1, Z0, "checker")
    for a, b in ((X0 + .5, X1 - .5),):                                      # mosaic border round the open floor, worn through the carpet
        for z in (Z0 + .5, Z1 - .5):
            box(Matrix(), (a, -z - .30, 0), (b, -z + .30, .006), MATS["runner"])
    for z in (Z0 + .5, Z1 - .5):
        for x in (X0 + .5, X1 - .5):
            box(Matrix(), (x - .30, -z - .30, 0), (x + .30, -z + .30, .006), MATS["runner"])
    for x in (X0 + .5, X1 - .5):
        box(Matrix(), (x - .30, -(Z1 - .5), 0), (x + .30, -(Z0 + .5), .006), MATS["runner"])
    flat(2.6, -1.4, .008, 4.6, 5.2, "rug_red"), flat(-3.4, -3.2, .007, 2.6, 2.2, "rug_blue", 90)
    # ---------------------------------------------------------------- walls of the two storey room
    N, S, W, E = (wall_frame(s, X0, Z0, X1, Z1) for s in "NSWE")
    L_, D_ = X1 - X0, Z1 - Z0
    wall(W, D_, H, "paperred", [(D_ - 7.3, 1.5, 3.1, "window", 1.15, 0.0, "velvetred", 2)], rail=True, base="panelwood")
    wall(E, D_, H, "paperred", [(2.6, 1.5, 3.1, "window", 1.15, 0.0, "velvetred", 3), (7.4, 1.1, 2.3, "wood")], rail=True, base="panelwood")
    # south: the entry breaks the wall; a tall window each side
    for a, b in ((0.0, EX0 - X0), (EX1 - X0, L_)):
        wall(S @ T((L_ - b, 0, 0)), b - a, H, "paperred", [(1.9, 1.6, 3.2, "window", 1.10, 0.0, "velvetred", 1)] if b - a > 4 else (), rail=True, base="panelwood")
    box(S, (L_ - (EX1 - X0), 0, 3.15), (L_ - (EX0 - X0), .14, H), MATS["paperred"]), casing(S @ T((L_ - (EX1 + EX0) / 2 + X0, 0, 0)), EX1 - EX0, 3.15, "panelwood", .16)
    # north: lift piers in the middle, the two alcoves open at 3.40
    wall(N @ T((FX1 - X0, 0, 0)), RX0 - FX1, H, "paperred", [(1.46, 1.3, 2.42, "lift"), (3.72, 1.3, 2.42, "lift")], rail=True, base="panelwood")
    for a, b in ((0.0, FX1 - X0), (RX0 - X0, L_)):
        box(N, (a, 0, SOF), (b, .14, H), MATS["paperred"]), moulding(N @ T((0, 0, 0)), a, b, SOF - .16, ((.05, .03), (.06, .06)), "panelwoodH")
    # ---------------------------------------------------------------- entry hall, lower and lighter
    EN, ES, EW, EE = (wall_frame(s, EX0, Z1, EX1, EZ1) for s in "NSWE")
    el, ed = EX1 - EX0, EZ1 - Z1
    wall(EW, ed, 3.60, "paperred", (), rail=True, base="panelwood"), wall(EE, ed, 3.60, "paperred", (), rail=True, base="panelwood")
    wall(ES, el, 3.60, "paperred", [(el / 2, 1.5, 2.85, "glass")], rail=True, base="panelwood")
    slab(EX0, Z1, EX1, EZ1, 3.60, .14)
    quad(ES @ T((el / 2, -.08, 3.0)), 1.9, .5, "zh_sg_ad" if "zh_sg_ad" in MATS else "sg_ad")
    # fanlight over the street door, boarded on the outside
    box(ES, (el / 2 - .95, -.06, 2.95), (el / 2 + .95, -.02, 3.42), MATS["pane"]), box(ES, (el / 2 - .99, -.09, 2.91), (el / 2 + .99, -.05, 2.99), MATS["panelwood"], .01)
    # ---------------------------------------------------------------- alcoves under the mezzanine
    for x0, z0, x1, z1, side in ((RX0, RZ0, X1, Z0, "R"), (X0, FZ0, FX1, Z0, "F")):
        A_, B_, C_, D2 = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
        wall(A_, x1 - x0, HM, "paperred", (), rail=False, base="panelwood")
        wall(C_, z1 - z0, HM, "paperred", (), rail=False, base="panelwood"), wall(D2, z1 - z0, HM, "paperred", (), rail=False, base="panelwood")
        slab(x0, z0, x1, z1, HM, .36)
    # mezzanine floor over the alcoves and 1.86 m out over the lobby, and its rail
    slab(X0, FZ0, X1, -5.10, SOF, MZ - SOF)
    for x in [X0 + .18 + i * .92 for i in range(int((X1 - X0) / .92))]:
        box(at(x, -5.10, MZ), (-.028, -.028, 0), (.028, .028, .92), MATS["oldbrass"], .004)
    for y, r in ((.92, .034), (.46, .020)):
        box(Matrix(), (X0, 5.10 - r, MZ + y), (X1, 5.10 + r, MZ + y + 2 * r), MATS["oldbrass"], r * .5)
    box(Matrix(), (X0, 5.10 - .09, MZ - .04), (X1, 5.10 + .09, MZ + .02), MATS["mahogany"], .01)
    # ---------------------------------------------------------------- coffered ceiling (sheet 14: 0.42 m beams, octagon over each column)
    slab(X0, -5.10, X1, Z1, H, .14)
    bw, bd = .42, .34
    xs = [X0 + (X1 - X0) * i / 4 for i in range(5)]
    zs = [-5.10 + (Z1 + 5.10) * j / 2 for j in range(3)]
    for x in xs:
        box(Matrix(), (x - bw / 2, -Z1, H - bd), (x + bw / 2, 5.10, H), MATS["ceil"], .02), box(Matrix(), (x - bw / 2 + .07, -Z1, H - bd + .10), (x + bw / 2 - .07, 5.10, H - bd + .17), MATS["ceil"], .015)
    for z in zs:
        box(Matrix(), (X0, -z - bw / 2, H - bd), (X1, -z + bw / 2, H), MATS["ceil"], .02), box(Matrix(), (X0, -z - bw / 2 + .07, H - bd + .10), (X1, -z + bw / 2 - .07, H - bd + .17), MATS["ceil"], .015)
    for x in xs:
        for z in zs:
            lathe(at(x, z, H - bd - .11), [(0, 0), (.30, 0), (.32, .05), (.26, .11), (0, .11)], MATS["ceil"], 8)
    moulding(N @ T((0, 0, 0)), 0, L_, H - .46, ((.08, .05), (.09, .10), (.10, .17)), "panelwoodH")
    for F, n_ in ((S, L_), (W, D_), (E, D_)):
        moulding(F, 0, n_, H - .46, ((.08, .05), (.09, .10), (.10, .17)), "panelwoodH")
    # ---------------------------------------------------------------- the two columns (sheet 14: octagonal, moulded cap 0.41)
    for x in (-2.28, 2.28):
        lathe(at(x, 0), [(.52, 0), (.52, .10), (.44, .19), (.40, .26), (.375, .30), (.375, 5.05), (.40, 5.12), (.44, 5.21), (.50, 5.31), (.54, 5.39), (.50, 5.46), (.46, 5.80)], MATS["marbletop"], 8)
        lathe(at(x, 0, .44), [(0, 0), (.95, 0), (.95, -.44)], MATS["velvetred"], 8)                       # the ring of seating round the foot
        lathe(at(x, 0, .44), [(.52, 0), (.95, .02), (.98, -.04)], MATS["bench"], 8)
    for x in (X0 + .07, X1 - .07):                                           # pilasters answering the columns
        for z in (0, -3.4):
            box(at(x, z), (-.07 if x > 0 else -.0, -.34, 0), (.0 if x > 0 else .07, .34, H - .46), MATS["panelwood"], .012)
    # ---------------------------------------------------------------- 1 the way in: street light through the glass, the brightest thing
    lamp("AREA", P(0.03, EZ1 - .25, 2.5), 160, (1, .80, .50), 1.6, aim=P(0.1, 2.0, 1.0))
    lamp("SPOT", P(0.03, 7.6, 3.3), 60, (1, .86, .60), .25, aim=P(0.1, 4.4, .4), angle=80, blend=.7)
    put("potted_plant_01", (EX0 + .45, 8.6, 0, 20), s=1.1), put("potted_plant_02", (EX1 - .45, 8.5, 0, -30), s=1.0)
    A.trace(0.1, 6.4, "steps", .6, 2), A.trace(0.3, 4.9, "steps", .6, -4), flat(0.2, 5.6, .004, 1.6, 2.4, "puddle")
    # ---------------------------------------------------------------- 2 the lifts: one car stopped between floors, its light still on
    for x, open_ in ((-1.10, .28), (1.16, 0)):
        F = N @ T((x - X0, 0, 0))
        box(F, (-.78, -.08, 0), (.78, .02, 2.62), MATS["oldbrass"], .012), moulding(F, -.84, .84, 2.62, ((.05, .04), (.05, .08)), "panelwoodH")
        for s in (-1, 1):
            box(F, (s * open_ + (0 if s < 0 else .02), -.10, .02), (s * (.74 + open_), -.03, 2.54), MATS["bluemetal"] if "bluemetal" in MATS else MATS["steel"], .01)
        cylinder(F @ T((0, -.10, 2.80)) @ RX(90), .19, .02, MATS["oldbrass"], n=24), text(F @ T((0, -.13, 2.80)), "2", .16, MATS["black"], depth=.002)
    lamp("SPOT", P(-1.10, -6.55, 2.2), 45, (.95, .92, .78), .22, aim=P(-1.3, -4.6, .2), angle=90, blend=.6)
    lamp("POINT", P(0.0, -6.2, 2.9), 14, (.9, .88, .74), .1)
    A.drop("vintage_suitcase", -1.9, -5.9, 40, (0, 70), only="suitcase_01"), A.garment(-.4, -5.4, "clothB", 20, 0, 1.1), A.shoe(.9, -5.0, side=True)
    # ---------------------------------------------------------------- 3 the desk: the save corner, the one place that reads as safe
    DK = at(5.90, -8.30, 0, 180)
    reception(DK, 4.5, .70, 1.05), key_cabinet(wall_frame("N", RX0, RZ0, X1, Z0) @ T((5.90 - RX0, 0, 1.80)), 3.0, 1.25, 9, 4)
    bankers_lamp(DK @ T((-1.30, -.22, 1.05))), lamp("POINT", P(4.70, -8.05, 1.35), 26, (1, .72, .38), .07)
    lamp("SPOT", P(5.90, -7.30, 3.15), 34, (1, .80, .52), .18, aim=P(5.9, -8.6, 1.0), angle=70, blend=.75)
    put("cassette_player", DK @ T((.55, -.20, 1.05)) @ RZ(8)), papers(6.6, -8.1, 1.055, 5, .5, ("doc0", "doc2", "newspaper"))
    for i, (dx, t) in enumerate(((-.62, "zh_doc1"), (.05, "zh_doc3"))):
        quad(DK @ T((dx, -.02, 1.057)) @ RX(-90) @ RZ(6 - i * 11), .22, .28, t if t in MATS else "doc1")
    put("vintage_telephone_wall_clock", DK @ T((1.55, -.18, 1.05)) @ RZ(-14), s=.8), put("office_notepads", DK @ T((-.05, .18, 1.05)))
    put("modern_arm_chair_01", (7.9, -9.3, 0, 150), s=.95), put("drawer_cabinet", (9.6, -9.5, 0, 180), s=.95)
    quad(wall_frame("N", RX0, RZ0, X1, Z0) @ T((3.3, -.06, 2.34)), 1.5, .34, "zh_sg_duty" if "zh_sg_duty" in MATS else "sg_duty")
    # ---------------------------------------------------------------- the stair and lift hall, dark but readable
    staircase(at(-4.30, -11.25, 0, 180), 1.30, 9)
    box(at(-4.30, -9.40), (-.95, -.06, 0), (.95, .06, 1.05), MATS["oldbrass"], .01)
    put("vintage_grandfather_clock_01", (-5.55, -8.0, 0, 90), s=1.05), put("GothicCommode_01", (-3.1, -10.6, 0, -90), s=.95)
    lamp("POINT", P(-4.3, -10.1, 2.9), 7, (.9, .72, .45), .09)
    # ---------------------------------------------------------------- what happened here
    A.drop("Chandelier_03", 0.4, 0.6, 20, (24, 14), s=1.5, sink=.12), A.rubble(0.4, 0.5, .65, 1.9), A.glass_bits(0.4, 0.6, 300, .85)
    box(Matrix(), (-1.4, -2.0, H - .16), (2.2, 1.0, H), MATS["lath"] if "lath" in MATS else MATS["ceil"])
    put("sofa_02", (8.3, 1.9, 0, -112), s=1.06), put("ArmChair_01", (6.5, 3.0, 0, 160), mat=None), put("ArmChair_01", (9.3, -1.0, 0, -140), mat=None)
    ht = put("gothic_coffee_table", (7.6, 0.9, 0, 6), s=.82)
    papers(7.5, .8, ht, 3, .1, ("newspaper", "doc1")), put("ceramic_vase_02", (7.95, 1.25, ht), s=.7)
    put("sofa_02", (-4.6, 1.4, 0, 72), s=1.0), put("vintage_suitcase", (-3.4, 2.6, 0, 24), only="suitcase_01"), A.luggage(-4.9, -1.2, 30, 3)
    put("potted_plant_01", (-5.4, 3.3), s=1.15), put("potted_plant_02", (10.0, 3.3), s=1.2)
    A.corpse("slump_woman", -5.3, -4.2, 64, y=.02), A.corpse("prone_man", 3.2, -4.6, 150, pool=1.1)
    flat(3.2, -4.4, .009, 2.0, 1.3, "blood", 25), flat(1.4, -2.2, .008, 2.4, .8, "blooddry", 28), quad(E @ T((3.0, -.05, 1.3)), .8, 1.6, "bloodwall")
    A.mark(S @ T((L_ - (EX0 - X0) + .7, -.012, 1.25)), "hands", .9, 3)
    papers(1.2, 1.8, .002, 8, 1.4, ("doc0", "doc2", "newspaper")), papers(-2.4, -5.6, .002, 5, .7, ("newspaper", "doc3")), debris(1.0, .4, 0, 90, 1.2)
    for F, x, z, w, n_, t in ((W, 4.2, 2.2, 1.1, "fancy_picture_frame_02", 0), (W, 7.6, 2.1, .75, "fancy_picture_frame_01", 3), (E, 5.4, 2.2, 1.0, "fancy_picture_frame_02", -3), (S, 3.2, 2.1, .9, "fancy_picture_frame_02", 2)):
        painting(F @ T((x, 0, z)), w, w, n_, t)
