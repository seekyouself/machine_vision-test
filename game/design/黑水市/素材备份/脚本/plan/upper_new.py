def room_upper():
    """The hotel's second floor, after HABS CA-2781 sheet 5: one corridor about 79 m long with three corners, wrapping the
    light wells. Numbered doors both sides; only 203 and 206 open. Three places are lit, the rest you feel your way along."""
    side_extras()
    H, W_ = 2.95, .95                                                       # half width: the drawing gives 1.6 m, widened to 1.9
    P = lambda x, z, y=0.0: at(x, z, y).translation
    # centreline: lift lobby, west, south, west, north, east to the dead end
    A = [(4.33, -6.76), (-11.145, -6.76), (-11.145, 4.21), (-24.86, 4.21), (-24.86, -20.03), (-10.36, -20.03)]
    BOX = [(-4.03, -8.00, 4.33, -5.81), (-12.095, -7.71, -4.03, -5.81), (-12.095, -5.81, -10.195, 5.16),
           (-24.86 - W_, 3.26, -10.195, 5.16), (-25.81, -19.08, -23.91, 3.26), (-25.81, -20.98, -10.36, -19.08)]
    for x0, z0, x1, z1 in BOX:
        floor(x0, z0, x1, z1, "hallfloor" if "hallfloor" in MATS else "checker")
        box(Matrix(), (x0, -z1, H), (x1, -z0, H + .13), MATS["ceil"])
    # the runner down the middle, worn white where everyone walked
    for (ax, az), (bx, bz) in zip(A, A[1:]):
        if abs(ax - bx) > .1:
            box(Matrix(), (min(ax, bx), -az - .62, .004), (max(ax, bx), -az + .62, .012), MATS["runner"])
        else:
            box(Matrix(), (ax - .62, -max(az, bz), .004), (ax + .62, -min(az, bz), .012), MATS["runner"])
    # ---------------------------------------------------------------- walls. (side, fixed, from, to, [(where, kind, number)])
    def run(F, a, b, doors=()):
        K.slab(F, b - a, H, "panelwood", "paperolive", 1.10, [(d[0] - a, 1.0, 2.25, d[1], *d[2:]) for d in doors], band="mahogany")
    def numbered(F, x, n, open_=False):
        quad(F @ T((x, -.045, 2.42)), .20, .13, "bw_doc2" if "bw_doc2" in MATS else "doc2")
        text(F @ T((x, -.05, 2.42)), n, .085, MATS["ink"], depth=.0015)
        box(F, (x - .50, -.03, 2.30), (x + .50, 0, 2.62), MATS["dirtyglass"])        # the fanlight over every door
        if open_:
            lamp("AREA", F @ Vector((x, -.55, 1.30)), 42, (1, .78, .46), .9, aim=F @ Vector((x, -3.2, .3)))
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
    SE = wall_frame("S", -4.03, -8.00, 4.33, -5.81)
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
        numbered(NI2, x + 25.81, n)
    EI = wall_frame("E", -12.095, -5.81, -10.195, 5.16)
    run(EI, 0, 10.97, [(z + 5.81, "wood") for z in (0.5, -3.0)])
    for z, n in ((0.5, "220"), (-3.0, "201")):
        numbered(EI, z + 5.81, n)
    box(Matrix(), (-10.36, 20.98, 0), (-10.20, 19.08, H), MATS["paperolive"])        # the dead end
    # short returns at the corners and the ends
    for x0, z0, x1, z1 in ((4.33, -8.00, 4.49, -5.81), (-25.81, -20.98, -25.65, 5.16), (-12.095, -7.71, -11.93, -6.90)):
        box(Matrix(), (x0, -z1, 0), (x1, -z0, H), MATS["paperolive"])
    # ---------------------------------------------------------------- 1 the lift lobby, the one properly lit place
    LF = wall_frame("N", -4.03, -8.00, 4.33, -5.81)
    for x, gap in ((-1.10, .30), (1.60, 0)):
        F = LF @ T((x + 4.03, 0, 0))
        for q in ((-.78, -.72), (.72, .78)):
            box(F, (q[0], -.08, 0), (q[1], .02, 2.50), MATS["oldbrass"], .012)
        box(F, (-.78, -.08, 2.44), (.78, .02, 2.52), MATS["oldbrass"], .012), box(F, (-.72, 0, 0), (.72, .10, 2.44), MATS["black"])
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
        pendant(x, z, H, 2.42, 30 if i % 4 == 0 else 0, i % 4 == 0)
    fill(-25.81, -20.98, 4.49, 5.16, H, 15)
