"""City hospital, third floor under the roof (operating room with its skylight, sterilizing room, isolation rooms, director) after sheet 12 of HABS NY-6086-G, and the basement (stores, morgue, refrigerated room, great lift) after sheet 3."""
import math

import aftermath as A
import interiors as I
import rooms_bw_hosp as H0
import rooms_bw_look as LK
import rooms_hosp_g as G1
import rooms_hosp_g2 as G2
import rooms_hosp_g3 as G3
import rooms_hosp_kit as HK
import sets as K
from interiors import RX, RY, at, flat, lathe, papers, put, quad, tube
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd, text
from mathutils import Vector

L, on, dn, dd, wn, fill = LK.L, G1.on, G2.dn, G2.dd, G2.wn, G2.fill
GREEN, CREAM, GLOBE, NIGHT, RED = HK.GREEN, HK.CREAM, HK.GLOBE, HK.NIGHT, (1, .10, .06)
H3, HB = 2.95, 2.60


def extra():
    plain("frost", (.50, .56, .57), .55), plain("hwarn", (.42, .27, .035), .5), plain("glow", (1, .16, .06), .4, emit=4)
    LK.scan("hconc", "worn_plaster_wall", 2.8, (.105, .108, .098), rough=(.45, .85), chroma=.15, contrast=1.3, drips=.4), LK.scan("hslab", "concrete_floor_worn_001", 2.4, (.085, .088, .080), rough=(.10, .5), coat=.4, chroma=.15, contrast=1.3, spread=False, drips=0)


def way(name=None, ang=78, side=1, glass=True, mat="hdoor"):
    """Doorway one can walk through: frame, leaf standing open into the room behind (+y)."""
    def go(F, w, h):
        HK.jamb(F, w, h, c=.10)
        if ang is not None:
            G = F @ T((side * (-w / 2 + .01), .13, 0)) @ RZ(side * ang)
            HK.leaf(G, *((0, w - .03) if side > 0 else (-w + .03, 0)), min(2.12, h - .02), glass, mat), HK.handle(G, side * (w - .12))
        if name:
            HK.plate(F, 0, name, .72, h + .16)
        box(F, (-w / 2, -.01, -.01), (w / 2, .19, .012), MATS["marblestep"])
    return go


def wall2(x0, z0, x1, z1, H, gaps=(), lower="htile", upper="hplaster", split=1.52, t=.16):
    """Partition with two finished faces; gaps (metres from x0/z0, width, height, callable) are cut through both, the callable is used on the south or west face."""
    along = x1 - x0 > z1 - z0
    n = x1 - x0 if along else z1 - z0
    a = at(x0, (z0 + z1) / 2 + t / 2, 0, 0) if along else at((x0 + x1) / 2 - t / 2, z0, 0, -90)
    b = a @ T((n, t, 0)) @ RZ(180)
    HK.dress(a, n, H, gaps, lower, upper, split, False), HK.dress(b, n, H, [(n - g[0], g[1], g[2], lambda F, w, h: None) for g in gaps], lower, upper, split, False)
    return a, b


def bags(M, n):
    """Numbered body bag on a shelf or trolley, head to +y."""
    p = M.translation
    A.body_bag(p.x, -p.y, math.degrees(math.atan2(M[1][0], M[0][0])), p.z, False)
    box(M, (-.10, -.98, .10), (.10, -.96, .22), MATS["enamel"]), text(M @ T((0, -.985, .16)), str(n), .07, MATS["ink"], depth=.001)


# ---------------------------------------------------------------- operating room
def room_theatre():
    extra()
    x0, z0, x1, z1, H = -14.80, -7.70, -10.35, -1.43, 4.40
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    def gallery(F, a, h):                                                   # opened attic: rail, one bench, rafters; nobody sits there
        HK.jamb(F, a, h, "htrim", .12), box(F, (-a / 2, 0, 0), (a / 2, .18, .95), MATS["htile"]), box(F, (-a / 2 - .03, -.05, .95), (a / 2 + .03, .24, .99), MATS["marblestep"], .008)
        tube([F @ Vector((-a / 2, .02, 1.22)), F @ Vector((a / 2, .02, 1.22))], .022, MATS["oldbrass"]), [tube([F @ Vector((q, .02, .98)), F @ Vector((q, .02, 1.22))], .014, MATS["oldbrass"]) for q in (-a / 2 + .1, 0, a / 2 - .1)]
        box(F, (-1.8, .18, .30), (1.8, 3.6, .40), MATS["floorwood"]), box(F, (-1.8, 1.7, .40), (1.8, 3.6, .75), MATS["floorwood"]), box(F, (-2, 3.6, 0), (2, 3.7, 3.6), MATS["floorwood"])
        for q in (-1.4, -.5, .4, 1.3):
            tube([F @ Vector((q, .2, 3.3)), F @ Vector((q, 3.6, 1.4))], .07, MATS["htrim"])
        HK.bench(F @ T((0, 1.35, .40)), 2.0), HK.bench(F @ T((.1, 2.5, .75)), 1.9), lamp("SPOT", F @ Vector((.9, 2.6, 2.4)), 34, NIGHT, .2, aim=F @ Vector((-.3, 1.3, .6)), angle=80, blend=.8)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(S=[(s(-12.6), 1.0, 2.55, dn(None, glass=True))], W=[(w(-3.7), 1.0, 2.55, dn("ho_steri", glass=True)), (w(-6.35), 2.1, 2.55, gallery)], N=[(n(-13.55), .85, 3.3, wn(blind=1.6)), (n(-11.55), .85, 3.3, wn(blind=.8, night=50))]), floor="hhex", lower="htile", split=2.15, ceil=None)
    N, S, W, E = (Fs[k] for k in "NSWE")
    # ceiling with the great skylight over the table: iron bars, one pane broken by what climbs over the roof
    kx0, kx1, kz0, kz1 = -13.9, -11.3, -5.7, -2.7
    for a, b, c, d in ((x0, z0, x1, kz0), (x0, kz1, x1, z1), (x0, kz0, kx0, kz1), (kx1, kz0, x1, kz1)):
        box(at(0, 0), (a, -d, H), (c, -b, H + .12), MATS["hceil"])
    for a, b, c, d in ((kx0 - .05, kz0 - .05, kx1 + .05, kz0), (kx0 - .05, kz1, kx1 + .05, kz1 + .05), (kx0 - .05, kz0, kx0, kz1), (kx1, kz0, kx1 + .05, kz1)):
        box(at(0, 0), (a, -d, H - .04), (c, -b, H + .75), MATS["hplaster"])
    for i in range(6):
        x = kx0 + i * (kx1 - kx0) / 5
        box(at(x, 0), (-.025, -kz1, H + .62), (.025, -kz0, H + .70), MATS["iron"])
        for j in range(4):
            if i < 5 and (i, j) not in ((1, 1), (2, 1)):
                quad(at(x + .26, kz0 + (j + .5) * .75, H + .68) @ RX(-90), .50, .74, "dirtyglass")
    for j in range(5):
        box(at(0, kz0 + j * .75), (kx0, -.02, H + .62), (kx1, .02, H + .68), MATS["iron"])
    box(at(0, 0), (kx0 - 2, -kz1 - 2, H + 3), (kx1 + 2, -kz0 + 2, H + 3.1), MATS["nightsky"]), L("AREA", -12.3, H + 2.4, -4.4, 420, NIGHT, 2.2, (-12.7, 0, -4.1)), A.glass_bits(-12.7, -4.9, 90, .5), flat(-12.9, -5.5, .004, 1.6, 1.0, "puddle")
    # table under the lamp: the last operation was never finished
    M = at(-12.6, -4.1)
    box(M, (-.34, -.45, 0), (.34, .45, .07), MATS["iron"], .02), box(M, (-.16, -.22, 0), (.16, .22, .72), MATS["hsteel"], .03), cylinder(M @ T((0, 0, .40)), .22, .10, MATS["henamel"], n=30), box(M, (-.27, -.95, .78), (.27, .45, .83), MATS["hsteel"], .01), box(M, (-.25, -.93, .83), (.25, .43, .88), MATS["rubbersheet"], .02), box(M @ T((0, .47, .80)) @ RX(12), (-.20, 0, 0), (.20, .42, .07), MATS["rubbersheet"], .02), [K.valve(M @ T((.30, y, .60)) @ RZ(90), .09, "chrome") for y in (-.2, .2)]
    A.garment(-12.6, -3.75, "linen", 8, .89, 1.5), flat(-12.65, -4.3, .893, .5, .6, "blood"), flat(-12.8, -3.5, .006, 1.3, 1.0, "blood"), HK.oplamp(-12.6, -4.1, H + .6, 420, (0, 0), CREAM, 2.2), box(at(-12.6, -4.1), (-.07, -1.5, H + .52), (.07, 1.5, H + .60), MATS["iron"])
    HK.trolley(at(-11.2, -3.4, 0, 90), blood=True), HK.trolley(at(-13.95, -4.6, 0, 88), blood=True), HK.oxygen(-11.0, -6.0, 0, 2), HK.monitor(at(-13.6, -5.7, 0, 150), True), A.iv_stand(-13.4, -3.3, 30), put("metal_stool_01", at(-12.6, -5.55, 0, 10), s=.9), HK.kidney(at(-11.1, -3.55, .88, 20))
    Q = on(E, e(-6.8), .02)                                                 # gas machine
    HK.cabinet(on(E, e(-2.6), .02), 1.0, 1.95, .42, .8), HK.cabinet(on(N, n(-12.55), .02), .95, 1.95, .40, .6, broken=True), HK.basin(S, s(-14.1)), HK.basin(S, s(-13.4)), HK.clock(E, e(-4.2), 3.2, 11, 38), A.mark(E @ T((e(-5.0), -.02, 2.75)), "w_theyhear", 1.7, 2), HK.hamper(on(S, s(-11.3), .45)), HK.poster(S, s(-11.4), 2.45, "bwx_ho_hands", .42, 1)
    HK.castors(Q @ T((0, -.3, 0)), (-.25, .25), (-.2, .2), .05), box(Q, (-.30, -.52, .12), (.30, -.06, .86), MATS["henamel"], .02), box(Q, (-.32, -.54, .86), (.32, -.04, .89), MATS["hsteel"], .005), [cylinder(Q @ T((-.2 + i * .13, -.10, .90)), .028, .34, MATS["pane"], n=14) for i in range(4)], lathe(Q @ T((.18, -.38, .90)), [(0, 0), (.09, 0), (.10, .10), (.09, .2), (.05, .24), (0, .24)], MATS["black"], 24), tube([Q @ Vector(p) for p in ((.18, -.38, 1.14), (.3, -.6, 1.3), (.2, -.9, 1.0), (0, -1.1, .9))], .02, MATS["hrubber"])
    A.corpse("sit_medic", -10.75, -4.75, -90, pool=.9), A.trace(-13.9, -4.0, "steps", .5, 5), A.trace(-13.7, -6.6, "drag0", .8, 70, length=2.0), A.mark(W @ T((w(-5.0), -.02, 1.35)), "handdrag", .42, 6), papers(-11.6, -6.8, .003, 4, .4), HK.pipes(E, .1, 6.1, 3.95, ((0, .045, "iron"), (.11, .03, "copper")), -.12)
    fill(x0, z0, x1, z1, 3.8, 26)


# ---------------------------------------------------------------- sterilizing room
def boiler_drum(M, r=.34, n=.95):
    """Horizontal steam sterilizer with a spoked wheel door."""
    [box(M, (q - .03, -.85, 0), (q + .03, -.79, .75), MATS["iron"], .004) for q in (-.28, .28)], [box(M, (q - .03, -.15, 0), (q + .03, -.09, .75), MATS["iron"], .004) for q in (-.28, .28)], cylinder(M @ T((0, -.02, 1.05)) @ RX(90), r, n, MATS["hsteel"], n=44), cylinder(M @ T((0, -n, 1.05)) @ RX(90), r + .05, .07, MATS["oldbrass"], n=44), [tube([M @ Vector((0, -n - .10, 1.05)), M @ Vector(((r + .04) * math.cos(a), -n - .08, 1.05 + (r + .04) * math.sin(a)))], .014, MATS["iron"]) for a in (i * math.pi / 4 for i in range(8))], K.valve(M @ T((0, -n - .14, 1.05)), .12, "enamelred"), cylinder(M @ T((.12, -.5, 1.05 + r)), .02, .16, MATS["oldbrass"], n=12), cylinder(M @ T((.12, -.53, 1.30 + r)) @ RX(90), .07, .03, MATS["dialwhite"], n=24)


def room_h_prep():
    extra()
    x0, z0, x1, z1, H = -19.10, -4.55, -15.0, -.75, H3
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(E=[(e(-3.7), 1.0, 2.55, dn("ho_theatre", glass=True))], N=[(n(-18.4), .95, 2.6, wn(blind=.9, night=60, rad=False, sill=1.35))]), floor="hhex", lower="htile", split=2.05)
    N, S, W, E = (Fs[k] for k in "NSWE")
    boiler_drum(on(W, w(-1.55), .02)), boiler_drum(on(W, w(-2.75), .02), .28, .8), [tube([on(W, w(z), .3, 1.4).translation, on(W, w(z), .3, H).translation], .035, MATS["copper"]) for z in (-1.75, -2.9)]
    # scrub sinks: long trough with three knee taps, brushes
    G = N @ T((n(-17.75), 0, 0))
    box(G, (-1.2, -.52, .62), (1.2, -.02, .92), MATS["porcelain"], .04), box(G, (-1.14, -.47, .90), (1.14, -.08, .925), MATS["black"]), [tube([G @ Vector(p) for p in ((q, -.02, 1.25), (q, -.22, 1.32), (q, -.27, 1.18))], .014, MATS["chrome"]) for q in (-.8, 0, .8)], [tube([G @ Vector((q, -.2, .62)), G @ Vector((q, -.2, .0))], .03, MATS["oldbrass"]) for q in (-.6, .6)], HK.bottle(G @ T((-1.0, -.06, .92)), .03, .14), HK.kidney(G @ T((-.62, -.10, .925)))
    HK.cabinet(on(S, s(-16.0), .02), 1.0, 1.95, .42, .8), HK.trolley(at(-16.9, -1.25, 0, 0)), HK.trolley(at(-15.35, -1.6, 0, 90)), HK.hamper(at(-18.75, -3.6)), HK.poster(E, e(-2.4), 2.35, "bwx_ho_hands", .42, 1), HK.poster(S, s(-17.5), 2.35, "bwx_ho_quiet", .40, 0), HK.clock(E, e(-1.3), 2.45, 11, 38)
    D = at(-17.2, -2.5)                                                     # drum table: linen packs and steel drums
    box(D, (-.6, -.32, .82), (.6, .32, .85), MATS["hsteel"], .006), [tube([D @ Vector((a, b, 0)), D @ Vector((a, b, .82))], .014, MATS["hsteel"]) for a in (-.56, .56) for b in (-.28, .28)], [cylinder(D @ T((-.38 + i * .34, .05, .85)), .14, .16 if i else .20, MATS["hsteel"], n=30) for i in range(2)], [box(D @ T((.38, -.05, .85 + i * .075)) @ RZ(6 * i), (-.15, -.12, 0), (.15, .12, .07), MATS["linen"], .02) for i in range(3)], HK.tools(D @ T((0, -.2, .85)), 5)
    [tube([S @ Vector((s(-18.3) + i * .2, 0, 1.75)), S @ Vector((s(-18.3) + i * .2, -.09, 1.74))], .008, MATS["oldbrass"]) for i in range(4)], [I.curtain(S @ T((s(-18.25) + i * .4, -.09, 1.75)), .34, -1.2, 0, "linen", 4, .05) for i in range(2)], A.garment(-16.3, -3.1, "linen", 20, 0, 1.2), A.trace(-15.9, -3.5, "steps", .5, 80), flat(-17.6, -3.6, .004, 1.6, .9, "puddle"), [flat(-16 + rnd.gauss(0, .5), -2 + rnd.gauss(0, .4), .004 + .0003 * i, .10, .20, "enamel", i * 37) for i in range(4)], HK.pipes(N, .1, 4.0, 2.72, ((0, .045, "copper"), (.10, .03, "iron")), -.12)
    HK.globe(-17.0, -2.6, H, .8, .62, 170), L("SPOT", -18.0, 2.6, -3.2, 50, CREAM, .1, (-18.6, 1.0, -1.8), angle=80, blend=.8), fill(x0, z0, x1, z1, H, 24)


# ---------------------------------------------------------------- isolation corridor with its six rooms
def room_h_iso():
    extra()
    X0, X1, H = -10.20, 10.27, H3
    Z0, Zn, Zs = -8.10, -1.28, 1.20
    I.floor(X0, Z0, X1, 5.60, "linobrown"), box(at(0, 0), (X0, -5.6, H), (X1, -Z0, H + .1), MATS["hceil"])
    [box(at(0, 0), (X0, -z - .11, 0), (X1, -z + .11, .003), MATS["hedge"]) for z in (-1.05, 1.05)]
    xs = (X0, -6.90, -3.70, -.85, .85, 3.95, 7.0, X1)
    doors = ((-9.0, "306"), (-6.0, "305"), (-2.2, "301"), (2.4, "302"), (5.4, "303"), (9.2, "304"))
    def cell(num, side, ang):
        def go(F, w, h):
            way(None, ang, side)(F, w, h), HK.plate(F, 0, "ho_iso", .5, h + .12) if num == "303" else box(F, (-.17, -.03, h + .06), (.17, 0, h + .26), MATS["enamel"], .004), text(F @ T((0, -.035, h + .16)), num, .15, MATS["ink"], depth=.001) if num != "303" else None
        return go
    a, _ = wall2(X0, Zn - .08, X1, Zn + .08, H, [(c - X0, 1.0, 2.15, cell(num, 1 if i % 2 else -1, (82, 70, 88, 76, 84, 60)[i])) for i, (c, num) in enumerate(doors)] + [(-X0, 1.3, 2.4, way(None, None))])
    for i, (c, num) in enumerate(doors):                                   # observation lights of wired glass beside each door
        q = c + (1.05 if i in (0, 1, 3, 4) else -1.0 if i == 5 else .85)
        if xs[0] < q < xs[-1] and i not in (2,):
            F = a @ T((q - X0, 0, 0))
            box(F, (-.36, -.02, 1.1), (.36, .18, 1.95), MATS["hdoor"], .006), quad(F @ T((0, -.024, 1.52)), .60, .72, "dirtyglass")
    HK.dress(I.wall_frame("S", X0, 0, -1.5, Zs), -1.5 - X0, H), HK.dress(I.wall_frame("S", 1.5, 0, X1, Zs), X1 - 1.5, H)
    W, E = I.wall_frame("W", X0, Z0, X1, Zs), I.wall_frame("E", X0, Z0, X1, Zs)
    HK.dress(W, Zs - Z0, H, [(Zs + .2, 1.6, 2.5, lambda F, w, h: HK.portal_dark(F, w, h, True))]), HK.dress(E, Zs - Z0, H, [(-Z0, 1.6, 2.5, dd("ho_dir", ajar=(0, 22), back="htile"))])
    N = I.wall_frame("N", X0, Z0, X1, Zs)
    n = lambda x: x - X0
    HK.dress(N, X1 - X0, H, [(n(x), 1.0, 2.5, wn(sill=.85, **k)) for x, k in ((-8.5, dict(blind=.8, night=50)), (-5.3, dict(boards=3)), (-2.5, dict(blind=0, night=70)), (0, dict(broken=True, night=60)), (2.4, dict(blind=1.2)), (8.6, dict(blind=.6, night=50)))])
    for x in xs[1:-1]:                                                      # walls between the rooms
        wall2(x - .08, Z0, x + .08, Zn - .09, H)
    # 306 (west): empty bed, sheets twisted to a rope that is gone from the window
    A.hospital_bed(at(-7.75, -6.9), bare=True), put("painted_wooden_nightstand", (-8.6, -7.6, 0, 0), s=.8), HK.bottle(at(-8.7, -7.55, .57)), HK.basin(I.wall_frame("W", X0, Z0, 0, Zn - .17), 1.6), A.garment(-8.9, -5.2, "linen", 40, 0, 1.4), put("metal_stool_01", (-9.6, -7.3, 0, 0), s=.9), HK.oxygen(-7.3, -4.9, 0, 1), HK.globe(-8.6, -4.6, H, 0, .62), HK.poster(I.wall_frame("E", 0, Z0, -7.0, 0), 4.0, 1.9, "bwx_ho_quiet", .4, 2)
    # 305: somebody strapped in and never fetched
    A.hospital_bed(at(-4.55, -6.9)), A.corpse("supine_patient", -4.55, -6.9, 0, y=.60), [tube([at(-5.0, z, .62).translation, at(-4.78, z, .87).translation, at(-4.32, z, .87).translation, at(-4.1, z, .62).translation], .016, MATS["clothC"]) for z in (-7.2, -6.5)], A.iv_stand(-5.4, -7.4, 20), HK.monitor(at(-5.5, -6.4, 0, 60), False), HK.globe(-5.2, -4.6, H, .5, .62, 120), HK.kidney(at(-6.2, -7.6, .0)), A.shoe(-5.6, -4.4), HK.hamper(at(-6.35, -7.6))
    # 301: ten months of somebody's life; the only lamp is the one he brought
    A.hospital_bed(at(-3.05, -6.9)), A.garment(-3.05, -6.75, "clothB", 0, .62, 1.7), put("painted_wooden_nightstand", (-2.35, -7.55, 0, 0), s=.85), put("standing_picture_frame_01", (-2.45, -7.5, .48, 10)), lathe(at(-2.2, -7.5, .48), [(0, 0), (.05, 0), (.06, .12), (.035, .2), (.045, .22), (0, .22)], MATS["enamelred"], 18), [tube([at(-2.2, -7.5, .68).translation, at(-2.2 + .1 * math.cos(q), -7.5 + .06 * math.sin(q), .95).translation], .004, MATS["wreath"]) for q in (0, 1.6, 3.2, 4.8)], put("GreenChair_01", (-1.55, -5.6, 0, -100), s=.9), put("boombox", (-1.35, -7.5, 0, -20), s=.8), HK.poster(I.wall_frame("E", 0, Z0, -.94, 0), 1.05, 1.75, "bwx_h_weeks", .55, 0, False), HK.poster(I.wall_frame("W", -3.62, Z0, 0, Zn - .17), 1.6, 1.75, "photo3", .36, -1)
    I.bankers_lamp(at(-1.25, -6.7, .52)), put("side_table_01", (-1.25, -6.7, 0, -90), s=.85), L("SPOT", -1.4, 1.9, -6.5, 60, CREAM, .06, (-2.4, .5, -6.4), angle=110, blend=.9), [cylinder(at(-1.25 + i * .10, -6.95, .52), .035, .09, MATS["enamel"], n=16) for i in range(2)], A.mark(I.wall_frame("W", -3.62, Z0, 0, Zn - .17) @ T((3.3, -.02, 1.5)), "tally", .7, 2), A.trace(-2.2, -4.6, "steps", .45, 180)
    HT = at(-2.4, -4.6, H)                                                  # hatch: she leaves by it
    box(HT, (-.42, -.42, -.03), (.42, .42, .12), MATS["black"]), [box(HT @ RZ(q), (-.48, -.48, -.05), (.48, -.42, .01), MATS["htrim"], .006) for q in (0, 90, 180, 270)], box(HT @ T((-.42, 0, -.03)) @ RY(74), (0, -.42, -.015), (.84, .42, .015), MATS["htrim"], .006), [tube([HT @ Vector((q, .2, .05)), HT @ Vector((q * 1.2, .22, -.7)), HT @ Vector((q * .8, .2, -1.15))], .018, MATS["linen"]) for q in (-.12, .14)], A.mark(at(-3.61, -4.6, 2.3, 90), "hands", .7, 8)
    # landing: broken dormer window, rain, ladder
    put("wooden_ladder", at(.55, -6.9, 0, -90) @ RX(12), s=.95), flat(0, -7.3, .005, 1.2, 1.5, "puddle"), A.glass_bits(0, -7.4, 80, .3), HK.firehose(I.wall_frame("W", -.76, Z0, 0, Zn - .17), 3.0), A.garment(.1, -5.5, "clothC", 10, 0, 1.2), HK.oxygen(-.45, -4.2, 0, 1)
    # 302: tent torn; 303: padded; 304: rows of cut wrist bands
    A.hospital_bed(at(3.2, -6.9)), [I.curtain(at(3.2 + q * .55, -6.9, 0, 90), 1.5, .7, 1.9, "tankglass", 6, .05) for q in (-1, 1)], HK.oxygen(3.5, -5.0, 0, 2), HK.basin(I.wall_frame("W", .94, Z0, 0, Zn - .17), 1.5), HK.trolley(at(1.5, -7.6, 0, 0)), HK.globe(2.2, -4.6, H, 0, .62, broken=True), A.corpse("sit_medic", 1.3, -5.0, 90, pool=.7)
    for F, a_, b_ in ((I.wall_frame("N", 4.04, Z0, 6.92, 0), .02, 2.86), (I.wall_frame("W", 4.03, Z0, 0, Zn - .17), .02, 6.6), (I.wall_frame("E", 0, Z0, 6.92, 0), .02, 6.6)):
        k = int((b_ - a_) / .62)
        for i in range(k):
            for z in (.05, .88, 1.71):
                box(F @ T((a_ + (i + .5) * (b_ - a_) / k, 0, z)), (-(b_ - a_) / k / 2 + .012, -.08, 0), ((b_ - a_) / k / 2 - .012, 0, .80), MATS["canvas"], .05), lathe(F @ T((a_ + (i + .5) * (b_ - a_) / k, -.08, z + .4)) @ RX(90), [(0, .012), (.02, .006), (.024, 0)], MATS["oldbrass"], 10)
    F = I.wall_frame("N", 4.04, Z0, 6.92, 0)
    A.mark(F @ T((1.45, -.10, 1.55)), "claws", 1.0, 4), A.mark(I.wall_frame("E", 0, Z0, 6.92, 0) @ T((3.6, -.10, 1.6)), "w_let", 1.5, -3), RLm(5.2, -6.7), A.garment(5.9, -5.0, "clothC", 30, 0, 1.0), HK.globe(5.4, -4.8, H, .45, .62, 110)
    A.hospital_bed(at(9.45, -6.9)), put("painted_wooden_nightstand", (8.6, -7.55, 0, 0), s=.85), [H0.wband(8.6 + rnd.uniform(-.14, .14), -7.5 + rnd.uniform(-.1, .1), ("bandblue", "bandwhite")[i % 2], .49) for i in range(5)], HK.basin(I.wall_frame("W", 7.09, Z0, 0, Zn - .17), 1.5), A.iv_stand(8.8, -5.6, 30, True), HK.screenfold(7.9, -4.0, 60, 2), HK.poster(I.wall_frame("E", 0, Z0, X1, 0), 4.6, 1.85, "bwx_ho_vacc", .4, 1), HK.globe(8.6, -4.6, H, 0, .62)
    # day corner on the south side
    HK.dress(I.wall_frame("W", -1.5, Zs, 1.5, 5.5), 4.3, H), HK.dress(I.wall_frame("E", -1.5, Zs, 1.5, 5.5), 4.3, H), HK.dress(I.wall_frame("S", -1.5, 0, 1.5, 5.5), 3.0, H, [(1.5, 1.5, 2.5, wn(sill=.85, night=80))])
    put("GreenChair_01", (-.95, 4.3, 0, 60), s=.9), put("ArmChair_01", (.95, 4.4, 0, -60), s=.9), put("side_table_01", (0, 5.0, 0, 0), s=.8), put("vintage_oil_lamp", (0, 5.0, .47, 0), s=.7), HK.poster(I.wall_frame("W", -1.5, Zs, 1.5, 5.5), 2.0, 1.85, "bwx_ho_fire", .55, 1), HK.notice(I.wall_frame("E", -1.5, Zs, 1.5, 5.5), 1.8, 1.8, 4), put("potted_plant_02", at(-1.15, 5.1), s=.8), A.garment(.2, 3.0, "linen", 60, 0, 1.3)
    # corridor: blankets against footsteps, a tipped trolley, her listening place
    for i in range(12):
        A.garment(-9.0 + i * 1.6, .05 + rnd.uniform(-.12, .12), ("linen", "linen", "clothC")[i % 3], 90 + rnd.uniform(-12, 12), .004, 1.6)
    Sw = I.wall_frame("S", X0, 0, X1, Zs)
    s = lambda x: X1 - x
    HK.bench(on(Sw, s(-7.2), .1), 1.7), HK.chartcart(on(Sw, s(-5.2), .3)), HK.poster(Sw, s(-6.3), 1.95, "bwx_ho_three", .42, 0), HK.poster(Sw, s(-8.1), 1.9, "bwx_ho_quiet", .42, 1), HK.basin(Sw, s(-3.6)), HK.gurney(on(Sw, s(3.9), .42, 0, 92), up=25), A.corpse("sit_medic", 6.6, .92, 180, pool=.8), HK.screenfold(7.8, .85, 6, 2), HK.poster(Sw, s(5.4), 1.95, "bwx_ho_roster", .38, -2, False), HK.oxygen(8.9, .92, 0, 2), HK.trolley(at(2.0, .85, 0, 0)), put("wheelchair_01", at(-2.6, .55, 0, -110)), A.mark(Sw @ T((s(-9.3), -.02, 1.95)), "w_quiet", .95, -2), HK.poster(Sw, s(6.4), 1.98, "bwx_h_nora", .5, 2, False), I.radiator(on(Sw, s(2.9)), .8), A.trace(-7.6, -.1, "drag1", .7, 92, .02, 2.4)
    HK.pipes(Sw, .1, 8.6, 2.66, ((0, .04, "iron"), (.10, .028, "copper")), -.12), HK.pipes(Sw, 11.9, 20.3, 2.66, ((0, .04, "iron"), (.10, .028, "copper")), -.12), HK.patch(-4.4, .2, H, .35, 4), HK.patch(6.9, -.1, H, .4, 7)
    for x, k in ((-8.0, .7), (-4.2, 0), (0, .55), (4.0, 0), (8.0, .8)):
        HK.globe(x, 0, H, k, .60, 150, broken=x == -4.2)
    for x in (-8.5, -4.2, 0, 4.2, 8.5):
        L("AREA", x, 2.55, 0, 12, GREEN, 1.8, (x, 0, 0))
    for x in (-8.6, -5.3, -2.3, 0, 2.4, 5.4, 8.6):
        L("AREA", x, 2.55, -5.0, 14, GREEN if x != -2.3 else CREAM, 1.6, (x, 0, -5.0))
    L("AREA", 0, 2.5, 3.6, 12, GREEN, 1.6, (0, 0, 3.6))


def RLm(x, z):
    import rooms_lower as RL
    RL.mattress(x, z, 80, 0, "linen")


# ---------------------------------------------------------------- director: laboratory and X-ray corner of the drawing, turned into his office
def model(Mt):
    """The hospital in wood on its table, four floors, a brass button for each."""
    box(Mt, (-.90, -1.05, .70), (.90, 1.05, .78), MATS["mahogany"], .015), [lathe(Mt @ T((a, b, 0)), [(0, 0), (.05, 0), (.06, .06), (.035, .12), (.05, .35), (.035, .6), (.05, .70), (0, .70)], MATS["mahogany"], 18) for a in (-.78, .78) for b in (-.92, .92)], box(Mt, (-.84, -.98, .78), (.84, .98, .80), MATS["feltgreen"], .004), quad(Mt @ T((0, -1.055, .74)), .5, .0625, "bwx_h_model")
    G = Mt @ RZ(90)
    for f in range(4):
        z = .80 + f * .125
        for a, b, c, d in ((-.62, -.16, .62, .16), (-.86, -.46, -.58, .46), (.58, -.46, .86, .46)):
            box(G, (a, b, z + .008), (c, d, z + .118), MATS["modelwhite"], .003), box(G, (a - .012, b - .012, z), (c + .012, d + .012, z + .010), MATS["marblewhite"], .002)
        for sd in (-1, 1):
            for i in range(11):
                box(G, (-.52 + i * .10, min(sd * .158, sd * .164), z + .035), (-.48 + i * .10, max(sd * .158, sd * .164), z + .085), MATS["hole"])
        cylinder(Mt @ T((-.24 + f * .16, -.90, .80)), .026, .012, MATS["oldbrass"], n=20), text(Mt @ T((-.24 + f * .16, -.95, .803)) @ RX(-90), ("B", "1", "2", "3")[f], .035, MATS["enamel"], depth=.0005)
    box(G, (-.10, -.20, 1.30), (.10, .0, 1.36), MATS["modelwhite"], .003), [lathe(G @ T((x, y, .80)), [(0, 0), (.006, 0), (.006, .03), (.035, .045), (.028, .09), (0, .12)], MATS["feltgreen"], 9) for x, y in ((-.4, -.36), (-.28, -.42), (.3, -.38), (.42, -.33), (.2, .42), (-.2, .4))]


def room_h_dir():
    extra()
    x0, z0, x1, z1, H = 10.34, -7.70, 19.10, -1.43, H3
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(S=[(s(12.5), 1.0, 2.5, dn("ho_iso"))], N=[(n(11.6), 1.0, 2.5, wn(sill=.85, night=60)), (n(16.0), 1.0, 2.5, wn(sill=.85, night=70)), (n(18.1), 1.0, 2.5, wn(sill=.85, blind=.7, night=40))], E=[(e(-6.4), 1.0, 2.5, wn(sill=.85, blind=1.2, night=30))]), floor="floorwood", lower="panelwood", upper="paperolive", split=1.40, edge=False)
    N, S, W, E = (Fs[k] for k in "NSWE")
    wall2(14.78, z0, 14.94, z1, H, [(e(-4.0), 1.3, 2.4, way(None, None))], "panelwood", "paperolive", 1.40)
    for F, a in ((N, 8.7), (S, 8.7), (W, 6.2), (E, 6.2)):
        LK.moulding(F, 0, a, H - .16, "mahogany", .12, .07)
    for x in (12.5, 17.0):
        HK.beam(x, z0, x, z1, H, .20, .18)
    [I.curtain(F @ T((x, -.10, 0)), .42, .1, 2.6, "clothA", 5, .06) for F, x in ((N, n(10.95)), (N, n(12.25)), (N, n(15.35)), (N, n(16.65)), (N, n(17.45)), (N, n(18.75)))]
    # west: model on its table under one lamp, safe, bookcase, small bench of the old laboratory
    model(at(12.45, -4.45, 0, 180)), L("SPOT", 12.45, 2.75, -4.45, 190, CREAM, .06, (12.45, .9, -4.45), angle=66, blend=.7), HK.globe(12.45, -4.45, H, .5, .62, 60), flat(12.5, -4.45, .004, 3.4, 3.0, "rug_red")
    Sa = on(W, w(-4.45), .02)
    box(Sa, (-.42, -.52, 0), (.42, 0, 1.15), MATS["bakelite"], .02), box(Sa, (-.36, -.53, .06), (.36, -.50, 1.09), MATS["black"]), box(Sa @ T((-.42, -.52, .04)) @ RZ(-72), (0, -.07, 0), (.82, 0, 1.07), MATS["bakelite"], .012), cylinder(Sa @ T((-.42, -.52, .04)) @ RZ(-72) @ T((.42, -.07, .6)) @ RX(90), .09, .05, MATS["oldbrass"], n=28), box(Sa, (-.34, -.48, .55), (.34, -.04, .57), MATS["hsteel"]), papers(10.95, -4.35, .006, 7, .35), put("marble_bust_01", Sa @ T((0, -.25, 1.15)), s=.55)
    Bc = on(S, s(14.0) - .05, .0)
    bookcase(on(S, s(13.9), .02), 1.5), bookcase(on(W, w(-2.45), .02), 1.7), bookcase(on(W, w(-6.4), .02), 1.7)
    Lb = on(N, n(13.85), .02)
    box(Lb, (-.85, -.55, .08), (.85, 0, .86), MATS["mahogany"], .01), box(Lb, (-.90, -.60, .86), (.90, 0, .90), MATS["black"], .008), put("vintage_microscope", Lb @ T((-.4, -.28, .90)) @ RZ(20)), [HK.bottle(Lb @ T((-.05 + i * .11, -.15, .90)), .035, .12 + .04 * (i % 3), ("brownglass", "pane", "vial4")[i % 3]) for i in range(5)], HK.kidney(Lb @ T((.55, -.35, .90))), HK.poster(N, n(13.85), 1.95, "photo4", .6, 0)
    A.picture(I.wall_frame("E", x0, z0, 14.78, z1) @ T((e(-6.2), -.05, 1.95)), "photo3", .55, 0, 0), HK.poster(I.wall_frame("E", x0, z0, 14.78, z1), e(-2.3), 1.95, "bwx_h_water", .5, 0)
    # east: desk with the recorder, the stub, the list
    D = at(17.1, -5.65)
    box(D, (-1.05, -.45, .74), (1.05, .45, .80), MATS["mahogany"], .015), [box(D, (a, -.40, 0), (b, .40, .74), MATS["mahogany"], .01) for a, b in ((-1.0, -.50), (.50, 1.0))], [box(D, (a + .04, -.415, .08 + k * .22), (b - .04, -.395, .27 + k * .22), MATS["mahogany"], .008) for a, b in ((-1.0, -.50), (.50, 1.0)) for k in range(3)], box(D, (-.62, -.32, .80), (.62, .30, .806), MATS["feltgreen"], .002)
    I.bankers_lamp(D @ T((-.86, .15, .80))), put("cassette_player", D @ T((-.42, -.08, .806)) @ RZ(8)), quad(D @ T((.12, -.14, .81)) @ RX(-90) @ RZ(8), .25, .20, "bwx_h_leave"), [box(D @ T((.45, -.1, .806 + i * .002)) @ RZ(4 * i - 5), (-.10, -.14, 0), (.10, .14, .002), MATS["enamel"]) for i in range(4)], put("office_notepads", D @ T((.78, .1, .80))), put("modern_arm_chair_01", (17.1, -6.45, 0, 0)), A.corpse("slump_man", 17.1, -6.40, 0, y=.02), A.mark(N @ T((n(17.05), -.02, 1.55)), "spatter1", .8, 0), L("SPOT", 16.4, 2.4, -4.9, 140, CREAM, .05, (17.1, .8, -5.6), angle=85, blend=.8), L("POINT", 16.25, 1.2, -5.4, 14, CREAM, .05)
    # row of bottled water: he never drank from the tap
    Sb = on(E, e(-3.4), .02)
    box(Sb, (-1.2, -.42, 0), (1.2, 0, .82), MATS["mahogany"], .015), [box(Sb, (-1.15 + i * .58, -.435, .10), (-.62 + i * .58, -.415, .74), MATS["mahogany"], .012) for i in range(4)], [lathe(Sb @ T((-.95 + i * .13, -.18 - .06 * (i % 2), .82)), [(0, 0), (.038, 0), (.038, .16), (.012, .21), (.012, .24), (0, .24)], MATS["pane"], 16) for i in range(9)], put("mantel_clock_01", Sb @ T((.55, -.2, .82))), HK.bottle(Sb @ T((.95, -.2, .82)), .04, .22), HK.poster(E, e(-3.4), 1.95, "photo4", .62, 0), HK.poster(E, e(-2.0), 1.95, "photo1", .36, 1)
    lathe(at(18.6, -7.15), [(0, 0), (.22, 0), (.24, .03), (.03, .06), (.03, .55), (.2, .62), (.2, .64), (0, .64)], MATS["mahogany"], 26), lathe(at(18.6, -7.15, .60), [(.30 * math.sin(math.pi * i / 16), .30 - .30 * math.cos(math.pi * i / 16)) for i in range(17)], MATS["rustgreen"], 32)
    put("ArmChair_01", (15.7, -2.2, 0, 150), s=.95), put("ArmChair_01", (17.4, -2.1, 0, 200), s=.95), put("side_table_01", (16.55, -1.95, 0, 0), s=.85), HK.bottle(at(16.5, -1.95, .50), .035, .22, "pane"), HK.poster(S, s(16.55), 1.95, "poster1", .55, 0), I.radiator(on(N, n(17.05)), .5), flat(17.0, -3.9, .004, 3.0, 2.0, "rug_red", 2), A.luggage(15.9, -3.9, 30, 5), A.garment(17.2, -3.3, "clothB", 20), papers(16.6, -4.3, .006, 6, .6, ("doc0", "doc1", "doc2")), A.trace(14.4, -4.0, "steps", .5, 90, .006), A.garment(13.7, -2.4, "linen", 80), HK.globe(17.0, -3.8, H, 0, .62), put("drawer_cabinet", on(I.wall_frame("W", 14.94, z0, x1, z1), w(-6.5), .30)), put("drawer_cabinet", on(I.wall_frame("W", 14.94, z0, x1, z1), w(-7.05), .30)), put("potted_plant_02", at(15.3, -5.7), s=.8)
    fill(x0, z0, x1, z1, H, 20, CREAM)


def bookcase(Bc, L_=1.6, H=2.15):
    box(Bc, (-L_ / 2, -.32, 0), (L_ / 2, 0, H), MATS["mahogany"], .012)
    k = 0
    for z in (.12, .52, .92, 1.32, 1.72):
        box(Bc, (-L_ / 2 + .05, -.335, z), (L_ / 2 - .05, -.30, z + .34), MATS["hole"]), box(Bc, (-L_ / 2, -.39, z - .03), (L_ / 2, -.30, z), MATS["mahogany"], .004)
        x = -L_ / 2 + .08
        while x < L_ / 2 - .12:
            b = rnd.uniform(.025, .06)
            if rnd.random() < .86:
                box(Bc, (x, -.375, z), (x + b, -.32, z + rnd.uniform(.20, .32)), MATS[rnd.choice(("clothA", "clothB", "feltgreen", "canvas", "clothD", "hrubber"))], .003)
            x += b + .004


# ---------------------------------------------------------------- basement: long storage hall
def pallet_rack(M, n=2.4, H=2.1, load=1.0):
    """Slotted iron shelving, three boards, mixed hospital stores."""
    for a in (-n / 2, n / 2):
        for b in (-.40, 0):
            box(M, (a - .025, b - .025, 0), (a + .025, b + .025, H), MATS["iron"])
    for k, z in enumerate((.18, .85, 1.5)):
        box(M, (-n / 2, -.44, z), (n / 2, .02, z + .03), MATS["floorwood"], .004)
        u = -n / 2 + .22
        while u < n / 2 - .15:
            r, g = rnd.random(), M @ T((u, -.21 + rnd.uniform(-.05, .05), z + .03)) @ RZ(rnd.uniform(-9, 9))
            if r < .28 * load:
                put("cardboard_box_01", g, s=rnd.uniform(.65, .85)), None
                u += .16
            elif r < .45 * load:
                [box(g @ T((0, 0, i * .07)), (-.17, -.13, 0), (.17, .13, .065), MATS["linen"], .02) for i in range(rnd.randrange(2, 6))]
                u += .12
            elif r < .60 * load:
                [HK.bottle(g @ T((-.10 + .1 * i, .02 * i, 0)), .042, .22 + .03 * i) for i in range(3)]
            elif r < .72 * load:
                cylinder(g, .12, .24, MATS["henamel"], n=24), cylinder(g @ T((0, 0, .24)), .125, .02, MATS["hsteel"], n=24)
            elif r < .84 * load:
                HK.kidney(g), HK.kidney(g @ T((.02, .01, .035)) @ RZ(14))
            u += .28


def room_h_store():
    extra()
    x0, z0, x1, z1, H = -14.90, -1.05, 10.40, 5.60, HB
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=[(n(-1.4), .95, 2.25, dn("ho_elec", glass=False)), (n(6.1), 1.0, 2.25, dn("ho_cold")), (n(-7.6), .95, 2.25, dn("ho_store"))], W=[(w(-.1), 1.6, 2.3, dd("ho_morgue", ajar=(0, 24)))], E=[(e(.1), 1.8, 2.35, dd("ho_goods", chained=True))], S=[(s(x), .9, 2.35, wn(sill=1.55, boards=k, night=36, rad=False)) for x, k in ((-7.8, 0), (-1.6, 2), (4.6, 0), (8.8, 3))]), floor="hslab", lower="hconc", upper="hplaster", split=1.45, edge=False, ceil=None, cornice=False)
    N, S, W, E = (Fs[k] for k in "NSWE")
    box(at(0, 0), (-12.95, -z1, H), (x1, -z0, H + .1), MATS["hceil"]), box(at(0, 0), (x0, -.80, H), (-12.95, -z0, H + .1), MATS["hceil"]), box(at(0, 0), (x0, -z1, H + 2.2), (-12.9, -.8, H + 2.3), MATS["hceil"])
    for F, a, b in ((I.wall_frame("W", x0, .8, x1, z1), 0, 4.8), (I.wall_frame("S", x0, z0, -12.95, z1), 0, 1.95)):
        box(F, (a, 0, H - .02), (b, .1, H + 2.3), MATS["hplaster"])
    box(at(0, 0), (-12.95, -z1, H), (-12.90, -.8, H + 2.3), MATS["hplaster"]), box(at(0, 0), (x0, -.85, H), (-12.9, -.75, H + 2.3), MATS["hplaster"])
    # stairs up to the corridor: short run west, landing, flight north
    for i in range(5):
        box(at(0, 0), (-12.30 - (i + 1) * .20, -5.55, 0), (-12.30 - i * .20, -3.95, (i + 1) * .18), MATS["marblestep"], .008)
    box(at(0, 0), (x0, -5.55, 0), (-13.30, -3.90, .90), MATS["marblestep"], .008)
    for i in range(11):
        box(at(0, 0), (-14.68, -3.90 + i * .264, 0 if i < 3 else .9 + (i - 2) * .173), (-13.38, -3.90 + (i + 1) * .264, .90 + (i + 1) * .173), MATS["marblestep"], .008)
    P = lambda x, z, y: at(x, z, y).translation
    G1.balustrade([P(-13.36, 3.88, .90), P(-13.36, 1.0, SBt)]), G1.balustrade([P(-12.32, 3.93, .10), P(-13.30, 3.93, .92)]), L("AREA", -14.0, 4.4, 1.6, 60, GREEN, 1.0, (-14.0, 1.6, 3.6))
    # round piers down the middle, vault ribs, pipes everywhere
    for x in (-9.8, -4.5, .0, 4.3, 8.9):
        for z in (1.15,):
            lathe(at(x, z), [(0, 0), (.26, 0), (.26, .12), (.19, .16), (.19, 2.15), (.30, 2.32), (.30, 2.40), (0, 2.40)], MATS["hconc"], 36), cylinder(at(x, z, .4), .196, .30, MATS["hwarn"], n=36)
        HK.beam(x, z0, x, z1, H, .26, .20)
    HK.pipes(N, 2.7, 25.2, 2.28, ((0, .07, "hplaster"), (.17, .045, "iron"), (.27, .025, "copper")), -.18), HK.pipes(S, .1, 22.9, 2.42, ((0, .05, "iron"),), -.16), [tube([at(x, -.85, 2.3).translation, at(x, 5.4, 2.36).translation], .04, MATS["hplaster"]) for x in (-6.4, 1.8, 7.2)], [K.valve(N @ T((n(x), -.32, 2.27)), .11, "enamelred") for x in (-5.6, 2.8)]
    # three islands of shelving
    for x, z, a, q in ((-9.0, 1.75, 0, 1), (-6.6, 1.75, 0, .9), (-9.0, 2.1, 180, 1), (-6.6, 2.1, 180, .9), (-2.5, 1.75, 0, 1), (.8, 1.75, 0, .7), (-2.5, 2.1, 180, .6), (.8, 2.1, 180, 1), (6.4, 1.75, 0, 1), (6.4, 2.1, 180, .8)):
        pallet_rack(at(x, z, 0, a), 2.3, load=q)
    for x, z, m, a in ((-8.4, 3.3, "wooden_crate_01", 6), (-7.2, 3.2, "wooden_crate_02", -8), (-2.0, 3.35, "old_military_crate", 4), (.6, 3.2, "wooden_crate_01", 14), (7.6, 3.3, "plastic_crate_01", 8), (8.6, 3.0, "barrel_03", 0), (9.2, 3.4, "barrel_03", 30), (2.6, 3.3, "wooden_crate_02", -5)):
        put(m, at(x, z, 0, a))
    # taken down beds along the south wall, wheelchairs, mattresses, christmas things
    for i in range(5):
        F = S @ T((s(-8.0) + (i - 2) * .16, -.24 - .05 * i, 0)) @ RX(9 + i)
        [tube([F @ Vector((q, 0, 0)), F @ Vector((q, 0, 1.15))], .018, MATS["henamel"]) for q in (-.45, .45)], [tube([F @ Vector((-.45, 0, z)), F @ Vector((.45, 0, z))], .012, MATS["henamel"]) for z in (.35, .75, 1.15)], [tube([F @ Vector((q, 0, .35)), F @ Vector((q, 0, 1.15))], .007, MATS["henamel"]) for q in (-.25, 0, .25)]
    [box(S @ T((s(-5.6), -.30 - .20 * i, 0)) @ RX(8), (-.42, -.07, .02), (.42, .07, 1.85), MATS["canvas"], .05) for i in range(2)], put("wheelchair_01", at(-10.6, 4.9, 0, 30)), A.drop("wheelchair_01", -3.6, 5.0, 100, (0, 84)), put("old_military_crate", at(-2.0, 4.95, 0, 4)), HK.gurney(at(1.6, 5.05, 0, 92), used=False), pallet_rack(on(S, s(8.4), .06), 2.2), HK.screenfold(3.4, 5.2, 4, 3), put("vintage_crutches_01", on(S, s(6.3), .14) @ RX(-10))
    Swb = on(N, n(-.3), .02, 1.2)
    HK.trolley(at(-11.0, -.75, 0, 4)), HK.hamper(at(-9.9, -.7)), HK.hamper(at(-9.3, -.72, 0, 14)), HK.oxygen(-3.6, -.8, 0, 4), HK.oxygen(1.0, -.8, 0, 3), HK.firehose(N, n(3.6), 1.05), HK.poster(N, n(-4.7), 1.85, "bwx_ho_fire", .55, 1), HK.poster(N, n(7.3), 1.85, "bwx_ho_roster", .4, 2, False), HK.cabinet(on(N, n(8.6), .02), .95, 1.9, .40, .5), put("metal_trash_can", at(9.7, -.65), s=.8), box(Swb, (-.35, -.16, 0), (.35, 0, .85), MATS["clinicpaint"], .012), quad(Swb @ T((0, -.165, .55)), .26, .31, "sg_volt"), [tube([Swb @ Vector((-.2 + i * .13, -.06, .85)), Swb @ Vector((-.2 + i * .13, -.06, 1.35))], .018, MATS["iron"]) for i in range(4)], HK.poster(W, w(3.0), 1.9, "bwx_h_dirs", .7, 0)
    A.corpse("sit_worker", 3.0, -.72, 0, pool=.8), A.corpse("prone_medic", -6.2, .1, 80, pool=1.0), A.trace(-3.2, .2, "drag0", .8, 92, length=3.0), A.trace(7.0, .2, "steps", .5, 88), flat(-1.2, .3, .004, 2.6, 1.2, "puddle"), flat(5.2, 4.7, .004, 2.2, 1.0, "puddle"), papers(-4.4, 2.7, .003, 5, .5), A.garment(-1.0, 4.4, "linen", 70, 0, 1.4), A.rubble(9.4, 1.9, .5, .5, mat="hplaster"), A.mark(N @ T((n(-6.0), -.02, 1.75)), "w_nobeds", 1.2, 2), linesb(), flat(-12.2, .2, .004, 1.4, 1.0, "blood")
    for x, z, k in ((-11.6, .1, .8), (-6.6, 0, 0), (-1.9, .1, .9), (3.0, .1, 0), (8.0, .1, .8), (-4.5, 4.6, .7), (3.2, 4.5, .55), (-10.6, 4.4, 0)):
        lathe(at(x, z, 2.18), [(.03, .10), (.17, .04), (.18, 0), (.03, .06)], MATS["henamel"], 26), tube([at(x, z, 2.25).translation, at(x, z, H).translation], .012, MATS["iron"]), lathe(at(x, z, 2.12), [(0, 0), (.035, .03), (.02, .09), (0, .09)], MATS["globeon" if k else "globeoff"], 14)
        if k:
            L("SPOT", x, 2.10, z, 150 * k, CREAM, .07, (x, 0, z), angle=150, blend=.9)
    for x in (-11, -5.5, 0, 5.5, 9.0):
        for z in (0, 4.0):
            L("AREA", x, 2.2, z, 13, GREEN, 1.8, (x, 0, z))


SBt = 2.78


def linesb():
    box(at(0, 0), (-12.4, -.02, .001), (10.0, .05, .004), MATS["lineR"])


# ---------------------------------------------------------------- morgue: the west wing cellar
def drawers(F, x0, n=8, rows=3, open_=()):
    """Bank of white enamelled doors with strap hinges and date cards; open_ pulls (column, row) out."""
    W_, H_ = .78, .66
    box(F, (x0 - .06, -.10, .10), (x0 + n * W_ + .06, .0, .18 + rows * H_ + .08), MATS["hsteel"], .008)
    for i in range(n):
        for k in range(rows):
            G = F @ T((x0 + i * W_, -.10, .16 + k * H_))
            if (i, k) in open_:
                box(G, (.03, -.01, .02), (W_ - .03, .02, H_ - .02), MATS["hole"]), box(G, (.08, -1.55, .10), (W_ - .08, 0, .13), MATS["hsteel"], .006), [box(G, (q - .012, -1.55, .10), (q + .012, 0, .17), MATS["hsteel"]) for q in (.08, W_ - .08)]
                box(G @ T((.02, 0, 0)) @ RZ(-104), (0, -.05, .02), (W_ - .04, 0, H_ - .02), MATS["henamel"], .015)
                continue
            box(G, (.02, -.05, .02), (W_ - .02, 0, H_ - .02), MATS["henamel"], .015), [box(G, (.03, -.062, z), (.30, -.048, z + .04), MATS["chrome"], .004) for z in (.10, H_ - .16)], box(G, (W_ - .20, -.09, H_ / 2 - .02), (W_ - .06, -.05, H_ / 2 + .02), MATS["chrome"], .006), box(G, (W_ / 2 - .08, -.056, H_ - .20), (W_ / 2 + .08, -.049, H_ - .10), MATS["paper"], .002), text(G @ T((W_ / 2, -.058, H_ - .15)), "9.31" if (i, k) == (6, 1) else f"9.{rnd.randrange(24, 29)}", .055, MATS["enamelred" if (i, k) == (6, 1) else "ink"], depth=.0005)


def slab_table(M, body=None):
    """Porcelain autopsy table on a pedestal with rim and drain, tap, scale on a hook."""
    lathe(M, [(0, 0), (.32, 0), (.30, .05), (.16, .12), (.14, .55), (.24, .74), (0, .74)], MATS["porcelain"], 32), box(M, (-.40, -1.05, .74), (.40, 1.05, .82), MATS["porcelain"], .03), box(M, (-.34, -.98, .818), (.34, .98, .824), MATS["hsteel"]), [box(M, a, b, MATS["porcelain"], .015) for a, b in (((-.42, -1.07, .80), (-.35, 1.07, .87)), ((.35, -1.07, .80), (.42, 1.07, .87)), ((-.42, -1.07, .80), (.42, -1.0, .87)), ((-.42, 1.0, .80), (.42, 1.07, .87)))], tube([M @ Vector(p) for p in ((.30, .95, .84), (.30, .95, 1.15), (.22, .8, 1.2), (.15, .7, 1.12))], .014, MATS["oldbrass"])
    if body:
        p = M.translation
        A.corpse(body, p.x, -p.y, 0, y=.83)


def room_morgue():
    extra()
    x0, z0, x1, z1, H = -23.40, -19.60, -15.20, -1.30, HB + .25
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(S=[(s(-19.2), 1.6, 2.35, dd("ho_store", ajar=(0, 0)))], E=[(e(z), .9, 2.55, wn(sill=1.65, boards=k, night=44, rad=False)) for z, k in ((-17.2, 0), (-13.2, 2), (-8.0, 0), (-5.2, 3))], W=[(w(-3.6), .9, 2.55, wn(sill=1.65, night=40, rad=False)), (w(-18.0), .9, 2.55, wn(sill=1.65, night=40, rad=False))], N=[(n(-19.3), .9, 2.55, wn(sill=1.65, night=60, rad=False))]), floor="hhex", lower="htile", split=1.95, edge=False, cornice=False)
    N, S, W, E = (Fs[k] for k in "NSWE")
    for z in (-15.8, -12.0, -8.2, -4.6):
        HK.beam(x0, z, x1, z, H, .24, .22)
        lathe(at(-21.35, z), [(0, 0), (.2, 0), (.2, .1), (.13, .14), (.13, H - .45), (.22, H - .28), (0, H - .28)], MATS["hconc"], 30)
    drawers(W, w(-6.0) - 6.3 + 6.3, 8, 3, ((2, 0), (5, 1))), A.corpse("supine_patient", -22.45, -8.05 - .0, 90, y=.30)
    # autopsy tables east of the aisle, scale, blackboard, hoses
    slab_table(at(-16.95, -7.0, 0, 90)), slab_table(at(-16.95, -11.6, 0, 90)), A.garment(-16.9, -11.6, "linen", 90, .88, 1.8), HK.oplamp(-16.95, -11.6, H, 260, (0, 0), CREAM, 1.95), flat(-16.9, -7.05, .875, .5, .9, "blood", 90), flat(-17.4, -8.0, .005, 1.4, 1.0, "blood"), [tube([at(-15.45, z, 1.0).translation, at(-15.8, z + .2, .2).translation, at(-16.4, z + .5, .02).translation, at(-16.9, z + .2, .02).translation], .016, MATS["hrubber"]) for z in (-9.0, -13.2)]
    HK.gurney(at(-18.45, -14.1, 0, 8)), A.garment(-18.45, -14.1, "linen", 8, .86, 2.1), L("SPOT", -19.4, 2.4, -13.0, 80, CREAM, .1, (-18.5, .7, -14.1), angle=70, blend=.8)
    for i, (x, z, a) in enumerate(((-22.4, -13.9, 90), (-22.4, -14.8, 88), (-22.35, -15.7, 92), (-21.0, -18.9, 90), (-16.6, -16.6, 86), (-16.6, -15.8, 90))):
        A.body_bag(x, z, a, 0, False)
    # desk with the register, trolley, specimen shelf, sinks
    M = on(E, e(-4.45), .42)
    h = put("metal_office_desk", M)
    I.bankers_lamp(M @ T((-.55, .1, h))), put("binder_notebook", M @ T((0, -.05, h)) @ RZ(8)), papers(-15.7, -4.3, h + .003, 4, .2), HK.bottle(M @ T((.5, .1, h)), .035, .2), put("plastic_thermos", M @ T((.35, .2, h))), put("dining_chair_02", at(-16.6, -4.4, 0, 80)), L("SPOT", -16.2, 2.1, -4.9, 70, CREAM, .06, (-15.8, .8, -4.4), angle=95, blend=.8), HK.trolley(at(-15.65, -14.4, 0, 90), blood=True), HK.trolley(at(-15.75, -9.4, 0, 88), blood=True), HK.cabinet(on(E, e(-10.6), .02), 1.0, 1.95, .42, .95), HK.cabinet(on(E, e(-6.6) - .25, .02), .9, 1.95, .42, .8), HK.basin(E, e(-12.2)), HK.basin(E, e(-16.0)), HK.clock(S, s(-17.4), 2.3, 11, 38), HK.notice(S, s(-16.4), 1.75, 4), HK.poster(S, s(-22.0), 1.75, "bwx_ho_tags", .45, -2, False), HK.bench(on(S, s(-21.9), .1), 1.7)
    [tube([S @ Vector((s(-20.9) + i * .2, 0, 1.7)), S @ Vector((s(-20.9) + i * .2, -.09, 1.69))], .008, MATS["oldbrass"]) for i in range(3)], I.curtain(S @ T((s(-20.7), -.09, 1.7)), .40, -1.3, 0, "hrubber", 4, .05), HK.hamper(at(-22.9, -4.4)), HK.oxygen(-16.0, -18.9, 0, 1), put("vintage_oil_lamp", at(-22.9, -16.6, 0)), put("wooden_bucket_02", at(-17.9, -9.2)), HK.gurney(at(-19.0, -18.6, 0, 88), used=False), HK.gurney(at(-20.05, -5.4, 0, 4), up=0)
    A.corpse("sit_worker", -22.95, -16.9, 90, pool=.8), A.trace(-19.3, -9.0, "drag0", .8, 4, length=3.2), A.trace(-19.0, -5.2, "steps", .5, 5), A.trace(-19.5, -12.4, "steps", .5, 185), A.mark(N @ T((n(-21.4), -.02, 1.55)), "w_notsleep", 1.4, 2), papers(-17.3, -3.4, .003, 4, .4), flat(-19.6, -11.4, .004, 2.0, 1.5, "puddle"), [H0.wband(-17.0 + rnd.gauss(0, .3), -5.0 + rnd.gauss(0, .2), ("bandblue", "bandwhite")[i % 2], .006) for i in range(7)]
    HK.pipes(E, .1, 18.2, 2.48, ((0, .06, "hplaster"), (.13, .035, "iron")), -.16), HK.pipes(W, .1, 18.2, 2.52, ((0, .045, "iron"), (.11, .028, "copper")), -.14), [lathe(at(x, z, .0), [(0, .003), (.09, .003), (.10, 0)], MATS["iron"], 24) for x, z in ((-17.6, -7.0), (-17.6, -11.6), (-19.3, -10.0))]
    for x, z, k in ((-19.3, -3.6, .7), (-19.3, -7.0, 0), (-21.6, -9.6, .8), (-19.3, -12.0, 0), (-17.2, -7.0, .75), (-19.3, -16.6, .7), (-21.6, -13.4, 0)):
        HK.globe(x, z, H, k, .52, 150, broken=(x, z) == (-19.3, -7.0))
    fill(x0, z0, x1, z1, H, 20)


# ---------------------------------------------------------------- refrigerated room
def panels(F, a, b, H, mat="frost"):
    """Insulated boards with cover strips and frost along the floor."""
    k = max(1, round((b - a) / 1.15))
    d = (b - a) / k
    for i in range(k):
        box(F, (a + i * d + .012, -.05, .10), (a + (i + 1) * d - .012, 0, H - .05), MATS[mat], .015), box(F, (a + i * d - .02, -.062, .10), (a + i * d + .02, -.045, H - .05), MATS["hsteel"], .003)
    box(F, (a, -.07, 0), (b, 0, .11), MATS["hsteel"], .01)


def cooler(M, w=1.7):
    """Evaporator under the ceiling: two fans, icicles."""
    box(M, (-w / 2, -.70, 0), (w / 2, 0, .55), MATS["hsteel"], .02)
    for q in (-w / 4, w / 4):
        cylinder(M @ T((q, -.70, .28)) @ RX(90), .23, .03, MATS["black"], n=30), [tube([M @ T((q, -.735, .28)) @ Vector((r * math.cos(a * .35), 0, r * math.sin(a * .35))) for a in range(19)], .005, MATS["hsteel"]) for r in (.08, .15, .22)], [box(M @ T((q, -.715, .28)) @ RY(a), (-.035, -.004, .02), (.035, .004, .2), MATS["hsteel"]) for a in (20, 140, 260)]
    [tube([M @ Vector((-w / 2 + .05 + k * .1, -.66, 0)), M @ Vector((-w / 2 + .05 + k * .1, -.66, -rnd.uniform(.04, .28)))], .009, MATS["frost"]) for k in range(int(w / .1))]


def room_h_frig():
    extra()
    x0, z0, x1, z1, H = 2.0, -8.0, 14.70, -1.30, HB + .1
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(S=[(s(6.1), 1.0, 2.25, dn("ho_store"))], E=[(e(-2.3), 1.0, 2.25, dn("ho_cold"))]), floor="hslab", lower="frost", upper="frost", split=1.4, edge=False, cornice=False)
    N, S, W, E = (Fs[k] for k in "NSWE")
    panels(N, 0, 12.7, H), panels(W, 0, 6.7, H), panels(S, 0, s(6.1) - .62, H), panels(S, s(6.1) + .62, 12.7, H), panels(E, 0, e(-2.3) - .62, H)
    for F, x in ((N, n(5.2)), (N, n(11.0)), (W, w(-5.4))):
        cooler(F @ T((x, -.05, H - .62)))
    # walk-in cold box standing in the room, its thick door open
    bx0, bx1, bz0, bz1, BH = 9.35, 12.05, -6.35, -3.3, 2.35
    for F, a in ((at(bx1, bz1 + .0, 0, 0) @ T((-(bx1 - bx0), 0, 0)), bx1 - bx0), (at(bx0, bz0, 0, -90), bz1 - bz0), (at(bx1, bz1, 0, 90), bz1 - bz0)):
        panels(F, 0, a, BH, "henamel"), box(F, (0, 0, 0), (a, .10, BH), MATS["hsteel"])
    F = at(bx1, bz0, 0, 180)
    for a, b in ((0, .80), (1.86, bx1 - bx0)):
        panels(F, a, b, BH, "henamel"), box(F, (a, 0, 0), (b, .10, BH), MATS["hsteel"])
    box(F, (0, -.05, 2.05), (bx1 - bx0, .10, BH), MATS["henamel"], .01), box(at(0, 0), (bx0, -bz1, BH), (bx1, -bz0, BH + .08), MATS["hsteel"]), box(F @ T((.80, -.06, 0)) @ RZ(-104), (0, -.12, .04), (1.04, 0, 2.03), MATS["henamel"], .03), [box(F @ T((.80, -.06, 0)) @ RZ(-104), (0, -.14, z), (.34, -.11, z + .06), MATS["chrome"], .005) for z in (.35, 1.6)], box(F @ T((.80, -.06, 0)) @ RZ(-104), (.84, -.20, .95), (.90, -.11, 1.15), MATS["chrome"], .01), text(F @ T((1.33, -.055, 2.2)), "BLOOD  BANK", .13, MATS["enamelred"], depth=.002)
    for z in (-5.6, -4.1):
        for k in range(4):
            box(at(0, 0), (11.55, -z - .55, .35 + k * .45), (11.95, -z + .55, .37 + k * .45), MATS["chrome"]), [HK.bottle(at(11.75 + rnd.uniform(-.08, .08), z - .42 + i * .15, .37 + k * .45), .035, .16, ("vial3", "enamelred", "pane")[i % 3]) for i in range(6) if rnd.random() < .6]
    [box(at(9.85, -4.1 - .5 * i, .02 + .0 * i, 4 * i), (-.28, -.20, 0), (.28, .20, .36), MATS["henamel"], .02) for i in range(3)], L("AREA", 10.7, 2.2, -4.9, 40, (.82, .95, 1), .9, (10.7, 0, -4.9)), box(at(10.7, -4.9, 2.27), (-.5, -.05, 0), (.5, .05, .05), MATS["coldstrip"]), None
    # meat rails and racks with numbered bags, kitchen side with churns and crates
    k = 300
    for x, z, a in ((5.1, -6.1, 0), (5.1, -4.0, 180), (8.25, -5.0, 90)):
        M = at(x, z, 0, a)
        [box(M, (p - .035, q - .035, 0), (p + .035, q + .035, 2.2), MATS["hsteel"], .004) for p in (-1.12, 1.12) for q in (-.40, .40)]
        for j, y in enumerate((.25, .95, 1.65)):
            box(M, (-1.16, -.44, y), (1.16, .44, y + .04), MATS["hsteel"], .005)
            if (x, j) not in ((5.1, 2),):
                k += 7
                bags(M @ T((0, 0, y + .04)) @ RZ(90), k)
    M = on(W, w(-7.1), .02)
    pallet_rack(on(N, n(3.2), .08), 1.6, 1.95, .7), pallet_rack(on(S, s(10.6), .08), 2.4, 1.95, .8), put("wooden_crate_01", at(9.4, -2.2, 0, 10)), put("plastic_crate_02", at(9.35, -2.25, .5, 30)), HK.gurney(at(13.4, -5.2, 0, 4)), A.body_bag(13.4, -5.2, 4, .88, False), HK.trolley(at(2.45, -4.6, 0, 90)), HK.hamper(at(8.4, -2.0)), [lathe(at(x, z), [(0, 0), (.17, 0), (.18, .04), (.18, .42), (.10, .52), (.11, .60), (0, .60)], MATS["hsteel"], 28) for x, z in ((2.5, -2.2), (2.5, -2.65), (2.95, -2.05))], HK.poster(S, s(3.6), 1.75, "bwx_ho_roster", .4, 2, False)
    # number pad and its label beside the door to the lift hall
    q = E @ T((e(-3.4), -.06, 1.35))
    box(q, (-.11, -.05, -.17), (.11, 0, .17), MATS["bakelite"], .008), [box(q, (-.075 + (i % 3) * .055, -.062, -.13 + (i // 3) * .05), (-.035 + (i % 3) * .055, -.05, -.095 + (i // 3) * .05), MATS["enamel"], .004) for i in range(12)], quad(q @ T((0, -.052, .115)), .18, .063, "bwx_h_code"), lamp("POINT", q @ Vector((0, -.25, .12)), 5, (1, .3, .2), .03), L("SPOT", 13.6, 2.3, -4.6, 70, (.85, .95, 1), .1, (14.6, 1.3, -3.0), angle=70, blend=.8)
    A.corpse("prone_hazmat", 7.0, -4.9, 5, pool=.9), A.trace(3.1, -5.6, "drag0", .8, 5, length=2.8), A.trace(12.9, -3.2, "steps", .5, 10), A.mark(E @ T((e(-5.4), -.07, 1.4)), "handdrag", .42, 5), A.mark(N @ T((n(8.2), -.07, 1.6)), "hands", .9, 3), flat(6.8, -2.3, .004, 2.2, 1.1, "puddle"), flat(3.1, -6.6, .004, 1.6, 1.4, "puddle"), papers(4.2, -2.4, .003, 4, .5), A.garment(12.9, -7.2, "linen", 80, 0, 1.4), I.curtain(at(6.1, -1.75, 0, 0) @ T((0, 0, 0)), 1.1, .15, 2.2, "tankglass", 9, .02)
    HK.pipes(S, .1, 5.2, 2.42, ((0, .06, "frost"), (.12, .035, "copper")), -.18)
    for x, z, k in ((3.2, -2.4, .7), (7.0, -2.4, .9), (7.0, -7.2, .7), (13.3, -7.1, 0), (13.3, -2.8, .5), (3.1, -7.1, 0)):
        lathe(at(x, z, H - .16), [(.05, .16), (.15, .12), (.16, .05), (.11, .0), (0, -.03)], MATS["globeon" if k else "globeoff"], 26)
        if k:
            L("SPOT", x, H - .22, z, 130 * k, (.88, .96, 1), .1, (x, 0, z), angle=150, blend=.9)
    fill(x0, z0, x1, z1, H, 26, (.80, .92, .95))


# ---------------------------------------------------------------- lift hall: the east wing cellar, where the hospital ends
def room_h_cold():
    import rooms_bw_hosp as B
    extra(), B.LK_.materials()
    x0, z0, x1, z1, H = 15.20, -19.60, 23.40, 6.10, 3.60
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Z = -10.95                                                              # the lift begins here
    Fs = {k: I.wall_frame(k, x0, Z, x1, z1) for k in "NSWE"}
    I.floor(x0, Z, x1, z1, "hslab"), box(at(0, 0), (x0, -z1, H), (x1, -Z, H + .15), MATS["hconc"])
    S, W, E = Fs["S"], Fs["W"], Fs["E"]
    def shutter(F, a, h):                                                   # ramp to the yard: rolling shutter half down, cars burned behind it
        HK.jamb(F, a, h, "iron", .16), [box(F, (-a / 2, .12, 1.0 + i * .10), (a / 2, .15, 1.09 + i * .10), MATS["hsteel"], .012) for i in range(int((h - 1.0) / .10))], box(F, (-a / 2 - .1, .1, h - .35), (a / 2 + .1, .6, h), MATS["iron"], .02)
        mesh("ramp", [(-a / 2, .1, 0), (a / 2, .1, 0), (a / 2, 6, 1.1), (-a / 2, 6, 1.1)], [(0, 1, 2, 3)], F, MATS["hslab"]), box(F, (-4, 6, 0), (4, 6.1, 5), MATS["nightsky"]), lamp("SPOT", F @ Vector((.8, 4.8, 2.6)), 320, NIGHT, .3, aim=F @ Vector((-.5, 0, 0)), angle=50, blend=.6)
    HK.dress(W, z1 - Z, H, [(z1 - 0, 1.8, 2.4, dd("ho_store")), (z1 + 2.3, 1.0, 2.25, dn("ho_cold"))], "hconc", "hplaster", 1.5, False), HK.dress(E, z1 - Z, H, [(z - Z, .9, 3.1, wn(sill=2.1, night=36, rad=False, boards=k)) for z, k in ((-7.4, 0), (-3.4, 2), (.8, 0))], "hconc", "hplaster", 1.5, False), HK.dress(S, x1 - x0, H, [(s(19.3), 3.0, 2.9, shutter)], "hconc", "hplaster", 1.5, False)
    for z in (-7.6, -3.9, .3, 3.6):
        HK.beam(x0, z, x1, z, H, .30, .34)
        for x in (17.45 if z != -3.9 else 21.9, 21.55 if z != -3.9 else 21.9):
            lathe(at(x, z + (.0 if z != -3.9 else .0)), [(0, 0), (.24, 0), (.24, .12), (.17, .16), (.17, H - .55), (.28, H - .36), (0, H - .36)], MATS["hconc"], 32), cylinder(at(x, z, .35), .176, .45, MATS["hwarn"], n=32), [box(at(x, z, .35 + .15 * i) @ RZ(q * 45), (-.02, -.182, 0), (.02, -.17, .13), MATS["black"]) for i in range(3) for q in range(8) if (i + q) % 2]
    # racks: 38 came by train; white bags numbered, half the shelves already empty
    k = 361
    for x, z, a, f in ((22.75, -6.6, -90, (1, 1, 1)), (22.75, -9.05 + 5.0, -90, (1, 0, 1)), (15.85, -6.6, 90, (1, 1, 0)), (22.75, 3.3, -90, (0, 1, 0))):
        M = at(x, z, 0, a)
        [box(M, (p - .035, q - .035, 0), (p + .035, q + .035, 2.35), MATS["steelgrey"], .004) for p in (-1.12, 1.12) for q in (-.40, .40)]
        for j, y in enumerate((.25, 1.0, 1.75)):
            box(M, (-1.16, -.44, y), (1.16, .44, y + .05), MATS["hsteel"], .005)
            if f[j]:
                k += 5
                bags(M @ T((0, 0, y + .05)) @ RZ(90), k)
    for F, x in ((W, z1 + 5.0), (E, -5.6 - Z), (E, 2.4 - Z)):
        cooler(F @ T((x, 0, 2.75)))
    # the lift: platform 5.6 x 7.6 m, toothed columns, open shaft above, laboratory door in the back wall
    X0, X1, Z1, HT = 16.5, 22.1, -18.75, 7.2
    for F, a in ((I.wall_frame("W", x0, z0, x1, Z), Z - z0), (I.wall_frame("E", x0, z0, x1, Z), Z - z0)):
        K.slab(F, a, HT, "hconc", None, base=None), [box(F, (0, -.05, y), (a, 0, y + .16), MATS["iron"], .01) for y in (3.4, 5.6)]
    N = I.wall_frame("N", x0, z0, x1, Z)
    B.LK_.wall(N @ T((1.2, -.05, 0)), 5.8, 4.4, [(2.9, 2.8, 2.9, "doorshut", "LEVEL  -60", "lline")], lit=1.0, energy=40), K.slab(N @ T((0, .1, 0)), 8.2, HT, "hconc", None, base=None), quad(N @ T((4.1, -.16, 3.72)), 3.0, .6, "bwx_h_lift")
    box(at(0, 0), (x0, -Z - .01, H), (x1, -Z + .2, HT), MATS["hconc"]), box(at(0, 0), (x0, -Z, HT), (x1, -z0, HT + .1), MATS["hconc"]), box(at(0, 0), (x0, -Z, -.4), (x1, -z0, -.3), MATS["black"]), box(at(0, 0), (x0, -Z, -.3), (X0 - .08, -z0, 0), MATS["hslab"]), box(at(0, 0), (X1 + .08, -Z, -.3), (x1, -z0, 0), MATS["hslab"]), box(at(0, 0), (X0, 11.05, -.25), (X1, -z0 - .15, .02), MATS["steelgrey"], .01)
    for i in range(13):
        for j in range(18):
            if (i + j) % 2:
                box(at(X0 + .28 + i * .42, Z - .35 - j * .42), (-.12, -.015, .02), (.12, .015, .027), MATS["railsteel"])
    for a, b, c, d in ((X0 - .14, Z - .30, X1 + .14, Z - .10), (X0 - .20, z0 + .2, X0, Z - .3), (X1, z0 + .2, X1 + .20, Z - .3)):
        m = int(max(c - a, d - b) / .4)
        for i in range(m):
            q = (a + (c - a) * i / m, b, a + (c - a) * (i + 1) / m, d) if c - a > d - b else (a, b + (d - b) * i / m, c, b + (d - b) * (i + 1) / m)
            box(at(0, 0), (q[0], -q[3], .0), (q[2], -q[1], .026), MATS["hwarn" if i % 2 else "black"])
    for x, sd in ((X0 - .42, 1), (X1 + .42, -1)):
        for z in (-12.2, -17.6):
            P = at(x, z)
            box(P, (-.18, -.22, 0), (.18, .22, HT), MATS["steelgrey"], .02), box(P, (min(sd * .18, sd * .24), -.08, 0), (max(sd * .18, sd * .24), .08, HT), MATS["railsteel"]), [box(P, (min(sd * .24, sd * .27), -.08, i * .12), (max(sd * .24, sd * .27), .08, i * .12 + .06), MATS["railsteel"]) for i in range(int(HT / .12))]
        box(at(0, 0), (x - .1, 12.2, 5.9), (x + .1, 17.6, 6.2), MATS["iron"], .01)
    [lathe(at(19.3 + q, -14.9, 6.35) @ RX(90), [(0, -.08), (.42, -.08), (.45, -.05), (.38, 0), (.45, .05), (.42, .08), (0, .08)], MATS["iron"], 36) for q in (-1.4, 1.4)], [tube([at(19.3 + q, -14.9, 6.35).translation, at(19.3 + q * 1.9, -14.9, .02).translation], .018, MATS["hsteel"]) for q in (-1.4, 1.4)]
    # yellow gate raised, control post with the card reader, beacons
    Gt = at(19.3, Z - .02, 2.75)
    box(Gt, (-2.9, -.05, 0), (2.9, .05, .10), MATS["hwarn"], .01), [box(Gt, (-2.85 + i * .30, -.03, .10), (-2.81 + i * .30, .03, .75), MATS["hwarn"]) for i in range(20)], box(Gt, (-2.9, -.05, .72), (2.9, .05, .82), MATS["hwarn"], .01)
    Cp = at(16.95, -10.45, 0, 10)
    box(Cp, (-.20, -.14, 0), (.20, .14, 1.10), MATS["hwarn"], .02), box(Cp @ T((0, -.02, 1.10)) @ RX(25), (-.22, -.18, 0), (.22, .18, .06), MATS["bakelite"], .01), box(Cp @ T((.06, -.05, 1.14)) @ RX(25), (-.03, -.08, .02), (.03, .08, .035), MATS["bandblue"]), [cylinder(Cp @ T((-.10, -.08 + i * .11, 1.13 + i * .05)) @ RX(25), .028, .04, MATS[("enamelred", "rustgreen")[i]], n=16) for i in range(2)]
    [K.beacon(at(x, Z + .05, 3.1), 46, (1, .50, .08), "leda") for x in (16.0, 22.6)]
    Ct = on(E, 5.0 - Z, .05)
    box(Ct, (-.6, -.5, 0), (.6, 0, .80), MATS["steelgrey"], .015), box(Ct @ T((0, -.28, .82)) @ RX(14), (-.6, -.26, -.03), (.6, .26, .03), MATS["bakelite"], .01), [cylinder(Ct @ T((-.4 + i * .2, -.3, .85)) @ RX(14), .03, .04, MATS[("enamelred", "rustgreen", "hwarn")[i % 3]], n=14) for i in range(5)]
    # what they left: strapped trolleys in a row, the man in the suit, crates of Kronos
    for i, (z, a) in enumerate(((1.0, 92), (1.9, 88), (2.35 + .45, 90))):
        if i < 2:
            HK.gurney(at(22.0, z, 0, a), straps=True)
    A.corpse("sit_hazmat", 15.65, -9.6, 90, pool=.9), [put(m, at(x, z, y, a)) for m, x, z, y, a in (("wooden_crate_01", 15.9, 2.6, 0, 4), ("wooden_crate_02", 15.95, 3.6, 0, -6), ("plastic_crate_01", 15.9, 2.6, .5, 16), ("old_military_crate", 16.2, 5.6, 0, 88))], HK.oxygen(15.6, -4.0, 90, 3), HK.gurney(at(20.95, -13.6, 0, 12), straps=True), HK.poster(W, z1 + 1.35, 1.95, "sg_bio", .5, 0), HK.poster(E, -1.6 - Z, 1.9, "bwx_ho_fire", .5, 1), HK.firehose(W, z1 - 1.9, 1.05), HK.trolley(at(15.7, 1.7, 0, 90)), put("industrial_storage_cart", (22.7, -1.5, 0, 90), s=.85), box(at(22.7, -1.5, .0), (-.01, -.01, 0), (.01, .01, .01), MATS["black"])
    A.trace(19.4, -4.0, "drag0", .9, 3, length=3.2), A.trace(19.0, -8.0, "drag1", .8, 6, length=2.6), A.trace(19.6, 2.6, "steps", .5, 5), A.trace(18.9, -13.0, "steps", .5, 185, .03), flat(19.0, .1, .004, 2.8, 1.4, "puddle"), flat(20.4, -6.4, .004, 1.8, 2.4, "puddle"), A.garment(20.6, -1.2, "linen", 30, 0, 1.5), papers(17.0, -5.0, .003, 5, .5), A.mark(S @ T((s(16.6), -.02, 1.9)), "w_water", 1.2, 2), [H0.wband(20.8 + rnd.gauss(0, .3), 1.5 + rnd.gauss(0, .4), "bandblue", .006) for _ in range(8)]
    HK.pipes(W, .1, 16.8, 3.2, ((0, .09, "frost"), (.2, .05, "iron"), (.32, .03, "copper")), -.22), HK.pipes(E, .1, 16.8, 3.3, ((0, .06, "iron"),), -.2)
    for x, z, k_ in ((19.4, 2.0, .9), (19.4, -1.8, 0), (19.4, -5.8, .9), (16.4, -1.8, .7), (19.4, -9.3, .8)):
        lathe(at(x, z, 2.95), [(.04, .20), (.09, .16), (.24, .03), (.25, 0), (.04, .12)], MATS["henamel"], 30), tube([at(x, z, 3.1).translation, at(x, z, H).translation], .012, MATS["iron"]), lathe(at(x, z, 2.92), [(0, 0), (.06, .05), (.03, .12), (0, .12)], MATS["globeon" if k_ else "globeoff"], 16)
        if k_:
            L("SPOT", x, 2.90, z, 300 * k_, (.95, .96, .88), .1, (x, 0, z), angle=130, blend=.9)
    [L("AREA", x, 3.1, z, 26, (.78, .92, .95), 2.2, (x, 0, z)) for x in (17.4, 21.4) for z in (3.0, -2.0, -7.0)], L("AREA", 19.3, 6.8, -14.8, 190, (.86, .95, 1), 2.6, (19.3, 0, -14.8)), L("SPOT", 19.3, 3.3, -18.6, 160, (.86, .97, 1), .5, (19.3, 0, -12.5), angle=100, blend=.8)


CAMS = dict(
    theatre=[((-10.55, 1.25, -1.55), (-12.69, 1.01, -3.43), 32), ((-14.55, 2.60, -7.43), (-13.78, 1.09, -1.74), 30), ((-12.09, 1.35, -6.97), (-15.70, 1.14, -2.66), 28), ((-14.28, 1.15, -1.85), (-12.79, 1.19, -4.18), 28)],
    h_prep=[((-15.23, 1.68, -0.95), (-17.14, 0.99, -4.85), 28), ((-16.09, 1.94, -4.35), (-16.80, 0.78, -2.07), 30)],
    h_iso=[((-9.8, 1.5, .85), (-4.6, 1.0, -.6), 32), ((-4.0, 2.2, .85), (-8.8, .8, -.4), 34), ((-7.3, 1.5, -1.8), (-9.2, .85, -6.6), 28), ((-4.1, 2.2, -1.8), (-5.4, .75, -6.8), 28), ((-1.15, 1.55, -1.8), (-2.6, .95, -6.6), 28), ((-3.35, 2.2, -7.7), (-1.6, .9, -4.2), 28), ((-.55, 1.4, -1.6), (.25, 1.1, -7.4), 30), ((1.3, 2.2, 1.0), (-.2, .9, 4.6), 28), ((-1.2, 1.3, .9), (4.4, 1.05, -.5), 33), ((1.15, 1.5, -1.8), (2.8, .85, -6.6), 28), ((4.35, 1.5, -1.8), (5.8, .95, -6.6), 28), ((7.4, 2.2, -1.8), (8.9, .75, -6.6), 28), ((9.9, 1.5, .85), (4.8, 1.0, -.5), 33)],
    h_dir=[((11.71, 1.86, -2.31), (14.01, 1.08, -4.41), 28), ((14.43, 1.90, -7.45), (12.60, 0.80, -3.26), 28), ((10.89, 1.16, -7.45), (11.89, 0.93, -4.53), 28), ((13.54, 1.30, -2.52), (17.19, 1.10, -6.58), 28), ((18.85, 1.85, -5.52), (15.58, 0.66, -4.01), 28), ((15.3, 1.35, -5.1), (18.6, 1.0, -3.0), 32)],
    h_store=[((-11.0, 1.5, 5.2), (-13.8, 1.1, 2.2), 28), ((-14.5, 2.2, -.7), (-9.4, .8, .8), 32), ((-7.2, 1.3, .75), (-12.6, 1.0, -.2), 34), ((-6.0, 1.4, -.7), (-1.0, 1.0, .5), 34), ((2.6, 2.1, .7), (-2.6, .8, -.1), 34), ((2.2, 1.35, -.7), (7.6, 1.0, .5), 34), ((10.0, 1.7, .75), (5.4, .9, -.2), 34), ((-4.9, 1.5, .5), (-4.3, .95, 4.8), 30), ((-10.2, 2.1, 5.3), (-6.0, .8, 4.3), 33), ((3.0, 1.3, 5.3), (-2.4, .9, 4.4), 34), ((3.9, 1.5, .6), (4.6, .95, 4.8), 30), ((4.0, 1.9, 5.3), (8.8, .85, 4.2), 33)],
    morgue=[((-19.79, 1.44, -3.03), (-18.76, 0.95, -6.77), 30), ((-21.22, 1.71, -2.06), (-20.01, 1.05, -5.22), 28), ((-16.81, 1.06, -6.71), (-22.27, 0.85, -10.34), 30), ((-22.67, 1.86, -7.66), (-18.03, 0.71, -12.16), 32), ((-21.40, 0.95, -11.22), (-19.30, 1.00, -14.68), 30), ((-17.52, 1.10, -19.35), (-20.08, 0.96, -13.78), 28), ((-15.45, 1.90, -19.35), (-19.20, 0.74, -15.35), 28)],
    h_frig=[((2.25, 1.34, -1.55), (6.66, 1.00, -3.21), 30), ((10.28, 1.61, -2.06), (2.99, 1.05, -3.82), 28), ((2.52, 1.55, -1.55), (2.08, 0.80, -6.87), 30), ((3.01, 1.46, -6.88), (6.03, 0.81, -8.13), 28), ((9.06, 1.41, -6.96), (5.70, 1.11, -3.56), 28), ((6.96, 1.18, -7.44), (13.52, 1.06, -7.98), 32), ((14.45, 1.55, -7.29), (13.03, 0.91, -3.43), 28), ((13.69, 1.30, -1.55), (14.56, 1.05, -4.65), 28), ((9.88, 2.29, -3.74), (9.73, 0.78, -6.23), 28)],
    h_cold=[((15.6, 1.5, 1.0), (20.0, 1.05, -1.6), 32), ((22.6, 1.7, -.6), (17.2, .95, -1.8), 32), ((16.0, 2.3, 5.4), (20.4, .8, 2.6), 32), ((20.6, 1.3, 5.6), (19.2, 1.1, -.6), 33), ((18.3, 1.35, .6), (20.2, 1.05, -6.0), 34), ((20.4, 2.4, -4.0), (18.2, .85, -9.4), 33), ((22.6, 1.4, -9.0), (17.0, 1.1, -10.4), 32), ((19.3, 1.2, -8.6), (19.3, 1.7, -15.4), 30), ((16.8, 2.6, -11.4), (20.6, .8, -16.4), 32), ((21.8, 1.4, -18.2), (18.4, 1.0, -12.0), 33)])
