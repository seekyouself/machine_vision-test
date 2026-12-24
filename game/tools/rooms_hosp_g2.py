"""City hospital, ground floor, second part: waiting hall, outpatients' hall, night nurses, records, prayer room, dispensary window, wash rooms, ambulance porch and the west stairs."""
import math

import aftermath as A
import interiors as I
import rooms_bw_hosp as H0
import rooms_bw_look as LK
import rooms_civic as RC
import rooms_hosp_g as G1
import rooms_hosp_kit as HK
import rooms_side as RS
import sets as K
from interiors import RX, RY, at, flat, lathe, papers, put, quad, tube
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, rnd, text
from mathutils import Vector

L, HG, on = LK.L, 3.70, G1.on
GREEN, CREAM, GLOBE, NIGHT, RED = HK.GREEN, HK.CREAM, HK.GLOBE, HK.NIGHT, (1, .10, .06)


def dn(name, **k):
    return lambda F, w, h: HK.door(F, w, h, name, **k)


def dd(name, **k):
    return lambda F, w, h: HK.double(F, w, h, name, **k)


def wn(**k):
    return lambda F, w, h: HK.window(F, w, h, **k)


def fill(x0, z0, x1, z1, H, e=26, col=GREEN):
    """Weak bounce so that doors and paths stay readable."""
    n = max(1, round((x1 - x0) / 6)), max(1, round((z1 - z0) / 6))
    for i in range(n[0]):
        for j in range(n[1]):
            x, z = x0 + (i + .5) * (x1 - x0) / n[0], z0 + (j + .5) * (z1 - z0) / n[1]
            L("AREA", x, H - .6, z, e, col, 2.6, (x, 0, z))


# ---------------------------------------------------------------- waiting hall (east ward)
def bear(M, mat="clothC"):
    for p, r in (((0, 0, .10), .085), ((0, -.01, .235), .065), ((-.05, 0, .295), .024), ((.05, 0, .295), .024), ((-.06, -.09, .05), .034), ((.06, -.09, .05), .034), ((-.10, -.02, .15), .028), ((.10, -.02, .15), .028)):
        lathe(M @ T(p), [(r * math.sin(a * math.pi / 8), -r * math.cos(a * math.pi / 8)) for a in range(9)], MATS[mat], 18)
    for s in (-1, 1):
        lathe(M @ T((s * .022, -.066, .25)), [(0, -.007), (.007, 0), (0, .007)], MATS["black"], 10)


def room_h_wait():
    x0, z0, x1, z1 = 15.2, -19.67, 23.4, -2.63
    H = HG
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    def vest(F, a, h):
        HK.jamb(F, a, h, c=.14)
        for q in (-1, 1):
            K.slab(F @ T((q * a / 2, 0 if q < 0 else 1.3, 0)) @ RZ(90 if q < 0 else -90), 1.3, H, "htile", "hplaster", 1.52, base=None)
        box(F, (-a / 2, 0, -.05), (a / 2, 1.4, 0), MATS["hterrazzo"]), box(F, (-a / 2, 0, h), (a / 2, 1.4, h + .1), MATS["hceil"])
        G = F @ T((0, 1.25, 0))
        HK.double(G, 1.6, 2.72, None, (30, 8), False, True, "htile"), lamp("SPOT", G @ Vector((.4, 1.2, 2.5)), 90, CREAM, .15, aim=F @ Vector((-.2, -1.6, .2)), angle=60, blend=.7)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(
        E=[(e(z), 1.12, 3.35, wn(**k)) for z, k in ((-17.5, dict(blind=.9)), (-14.0, dict(boards=4, night=20)), (-10.5, dict(blind=1.3)), (-7.0, dict(blind=.4, boards=2)), (-3.7, dict(blind=1.8)))],
        W=[(w(-17.5), 1.12, 3.35, wn(blind=.7, night=46)), (w(-14.0), 1.12, 3.35, wn(broken=True, boards=3)), (w(-10.5), 1.12, 3.35, wn(blind=1.6)), (w(-6.25), .95, 2.77, dn("ho_rec", side=-1))],
        N=[(n(17.2), 1.12, 3.35, wn(boards=3)), (n(19.3), 1.5, 2.82, dd(None, chained=True)), (n(21.4), 1.12, 3.35, wn(blind=1.2))], S=[(s(19.25), 1.9, 2.95, vest)]), floor="hcheck")
    N, S, W, E = (Fs[k] for k in "NSWE")
    for z in (-15.75, -12.25, -8.75, -5.25):
        HK.beam(x0, z, x1, z, H, .24, .28)
    HK.pipes(E, .1, 16.9, 3.45, ((0, .045, "iron"), (.11, .03, "hplaster")), -.12), A.planks(N @ T((n(19.3), -.11, 0)), 1.9, 2.4, 3, "floorwood")
    # oak benches in two blocks with an aisle; the last block was pushed together into a fence
    for z, xs in ((-14.6, (17.0, 21.7)), (-11.0, (16.9, 21.8)), (-9.6, (21.75,)), (-8.4, (17.05,))):
        for x in xs:
            HK.bench(at(x, z, 0, rnd.uniform(-4, 4)), 2.3)
    HK.bench(at(19.6, -15.9, .44, 12) @ RX(-84), 2.2), HK.bench(at(17.2, -10.1, 0, 172), 2.0), HK.bench(at(22.8, -5.0, 0, -90), 1.7)
    # number display over the registration table; nobody was called after 301
    D = S @ T((s(21.8), -.03, 2.45))
    box(D, (-.72, -.12, -.30), (.72, 0, .34), MATS["bakelite"], .02), text(D @ T((0, -.125, .22)), "NOW SERVING", .085, MATS["enamel"], depth=.001), text(D @ T((0, -.125, -.06)), "214", .34, MATS["leda"], depth=.002), lamp("POINT", D @ Vector((0, -.6, -.1)), 14, (1, .42, .12), .1)
    M = at(21.6, -4.15, 0, 182)
    h = put("metal_office_desk", M)
    I.bankers_lamp(M @ T((-.5, .1, h)) @ RZ(-20)), papers(21.6, -4.1, h + .004, 7, .3, ("doc0", "doc1", "doc3")), put("office_notepads", M @ T((.45, .05, h))), HK.kidney(M @ T((.05, -.2, h))), box(M, (.18, -.30, h), (.44, -.12, h + .14), MATS["enamelred"], .01), text(M @ T((.31, -.302, h + .08)), "TICKETS", .035, MATS["enamel"], depth=.001), put("dining_chair_02", at(21.9, -3.3, 0, 200)), L("SPOT", 21.2, 2.2, -3.6, 130, CREAM, .06, (20.6, .5, -5.0), angle=95, blend=.8)
    A.trace(20.6, -5.4, "steps", .5, 10), [flat(20.2 + rnd.gauss(0, .5), -5.6 + rnd.gauss(0, .5), .004 + i * .0003, .05, .08, "paper", rnd.uniform(0, 180)) for i in range(26)]
    # rope line, luggage that kept somebody's place
    for i, (x, z) in enumerate(((18.3, -6.0), (18.4, -7.4), (18.35, -8.9), (20.3, -6.1), (20.35, -7.5), (20.3, -8.8))):
        P = at(x, z)
        cylinder(P, .14, .03, MATS["oldbrass"], n=28), cylinder(P @ T((0, 0, .03)), .017, .9, MATS["oldbrass"], n=14), cylinder(P @ T((0, 0, .93)), .035, .03, MATS["oldbrass"], n=18)
        if i % 3:
            tube([at(x, z, .9).translation, at(*((18.3, -6.0), (18.4, -7.4), 0, (20.3, -6.1), (20.35, -7.5))[i - 1 if i < 3 else i - 1], .9).translation], .016, MATS["clothA"], .18)
    A.luggage(19.3, -9.3, 20, 3), put("vintage_suitcase", at(19.0, -8.3, 0, 70)), A.garment(19.6, -7.4, "clothB", 40, 0, 1.2), put("plastic_thermos", at(19.35, -8.0)), put("wicker_basket_01", at(18.95, -10.7, 0, 20)), put("wheelchair_01", at(17.0, -6.9, 0, 60))
    # machines along the east wall
    I.vending_machine(on(E, e(-12.25), .40)), HK.fountain(E, e(-8.75)), put("metal_trash_can", on(E, e(-11.5), .25), s=.8), HK.poster(E, e(-15.75), 2.0, "bwx_ho_vacc", .5, 1), HK.poster(E, e(-8.75), 2.05, "bwx_h_water", .5, -2), put("korean_public_payphone_01", on(W, w(-8.4), 0, 1.35), wall=True), HK.poster(W, w(-8.95), 1.9, "bw_citymap", .6, 1), HK.clock(W, w(-12.25), 2.7, 11, 38), HK.notice(W, w(-15.75), 1.95, 4, 1.2, .8, ("lower_missing0", "lower_missing1", "doc2", "lower_missing3")), HK.poster(W, w(-4.6), 1.95, "bwx_ho_hands", .46, 0), put("korean_fire_extinguisher_01", on(W, w(-3.9), .12, .35)), HK.basin(W, w(-3.2)), HK.oxygen(15.55, -5.0, 90, 1), HK.poster(S, s(16.6), 2.0, "bwx_ho_fire", .56, 0), HK.chartcart(on(S, s(16.7), .32, 0, 4))
    # children's corner: low table, bricks, drawings, a paper chain; empty since Friday
    flat(17.2, -17.9, .006, 2.6, 2.2, "rug_blue", 4) if "rug_blue" in MATS else None
    C = at(17.0, -18.2)
    cylinder(C @ T((0, 0, .42)), .48, .035, MATS["bandyel"], n=40), [tube([C @ Vector((.36 * math.cos(a), .36 * math.sin(a), 0)), C @ Vector((.30 * math.cos(a), .30 * math.sin(a), .42))], .022, MATS["htrim"]) for a in (0.6, 2.2, 3.7, 5.3)]
    for x, z, a in ((16.3, -18.4, 80), (17.55, -17.6, -140)):
        G = at(x, z, 0, a)
        box(G, (-.15, -.15, .24), (.15, .15, .27), MATS["enamelred"], .01), box(G, (-.15, .12, .27), (.15, .15, .55), MATS["enamelred"], .01), [box(G, (i * .12 - .015, j * .12 - .015, 0), (i * .12 + .015, j * .12 + .015, .24), MATS["enamelred"]) for i in (-1, 1) for j in (-1, 1)]
    [box(at(rnd.gauss(17.4, .45), rnd.gauss(-17.3, .35), 0, rnd.uniform(0, 90)), (-.035, -.035, 0), (.035, .035, .07), MATS[("bandblue", "enamelred", "bandyel", "oxygreen")[i % 4]], .005) for i in range(15)], [box(at(16.9 + i * .072, -18.35, .455, 6), (-.033, -.033, 0), (.033, .033, .066), MATS[("bandyel", "bandblue", "enamelred")[i % 3]], .004) for i in range(4)]
    bear(at(17.75, -18.6, .02, 20)), put("rubber_duck_toy", at(17.15, -18.0, .455, 40), s=.7), put("football", at(18.3, -16.9)), [HK.poster(W, w(-18.95 + i * .36), 1.35 + .1 * (i % 2), f"kid{i}", .27, (-4, 5, 2)[i], False) for i in range(3)], HK.poster(N, n(18.15), 2.1, "kid3", .3, 3, False)
    tube([N @ Vector((n(15.4) + i * .16, -.06, 2.75 - .20 * math.sin(math.pi * (i % 12) / 12))) for i in range(26)], .014, MATS["bandyel"]), L("SPOT", 16.2, 2.9, -16.3, 60, CREAM, .1, (17.1, .3, -18.1), angle=60, blend=.8)
    # what happened: they all ran for one door
    A.corpse("chair_woman", 21.4, -14.85 + .0, 0), A.corpse("prone_man", 19.3, -13.2, 160, pool=1.0), A.trace(19.2, -5.0, "drag1", .8, 4, length=2.0), A.mark(S @ T((s(18.0), -.012, 1.3)), "hands", .9, 4), [A.shoe(rnd.uniform(17.8, 20.8), rnd.uniform(-13, -4), side=rnd.random() < .6, s=rnd.choice((1, .9, .7))) for _ in range(8)], A.garment(20.4, -12.9, "clothA", 60, 0, 1.3)
    HK.patch(21.2, -16.9, H, .55, 6), A.rubble(21.2, -16.9, .4, .45, mat="hceil", wood=False), flat(21.6, -17.2, .004, 1.7, 1.2, "puddle"), put("wooden_bucket_02", at(21.0, -17.3))
    for z, k in ((-4.2, 0), (-7.0, 0), (-10.5, .9), (-14.0, 0), (-17.4, 0)):
        HK.globe(19.3, z, H, k, .95, 230, broken=z == -14.0)
    fill(x0, z0, x1, z1, H, 30)


# ---------------------------------------------------------------- outpatients' hall: three rooms joined
def arch(x, z0, z1, H, gaps, d=.34, top=2.95):
    """Bearing wall left standing as piers with segmental arches; gaps: (z centre, width)."""
    F = at(x, z1, 0, 90)
    n, a = z1 - z0, 0.0
    for c, w in [*gaps, (n + 5, 10)]:
        b = min(n, c - w / 2)
        if b - a > .03:
            for s in (-1, 1):
                G = F @ T(((a if s > 0 else b), -s * d / 2, 0)) @ RZ(0 if s > 0 else 180)
                HK.dress(G, b - a, H, (), cornice=False)
            for q in (a, b):
                box(F, (q - .012, -d / 2 - .02, 0), (q + .012, d / 2 + .02, 1.56), MATS["htile"], .006), box(F, (q - .01, -d / 2, 1.5), (q + .01, d / 2, H), MATS["hplaster"])
            box(F, (a - .03, -d / 2 - .035, top - .40), (b + .03, d / 2 + .035, top - .28), MATS["hceil"], .02)
        a = c + w / 2
    for c, w in gaps:
        m = 18
        P = [(c - w / 2 + i * w / m, top - .34 * (2 * i / m - 1) ** 2) for i in range(m + 1)]
        mesh("archring", [(px, y, z) for y in (-d / 2, d / 2) for q in P for px, z in (q, (q[0], H))], [f for i in range(m) for k in (0, 1) for f in ((k * 2 * (m + 1) + 2 * i, k * 2 * (m + 1) + 2 * i + 2, k * 2 * (m + 1) + 2 * i + 3, k * 2 * (m + 1) + 2 * i + 1),)] + [(2 * i, 2 * (m + 1) + 2 * i, 2 * (m + 1) + 2 * i + 2, 2 * i + 2) for i in range(m)], F, MATS["hplaster"])


def room_atrium():
    x0, z0, x1, z1 = -10.06, -8.09, 10.06, -1.35
    H = HG
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    def veranda(F, a, h):                                                   # the way to the aquarium bridge: storm light, wet boards
        HK.double(F, a, h, None, (74, 20), False, False), box(F, (-3, .2, -.06), (3, 2.6, 0), MATS["floorwood"]), box(F, (-4, 2.6, -1), (4, 2.7, 4.5), MATS["nightsky"]), [box(F, (q - .09, 2.2, 0), (q + .09, 2.4, 3.6), MATS["htrim"], .01) for q in (-1.3, 1.2)], tube([F @ Vector((-3, 2.3, 1.0)), F @ Vector((3, 2.3, 1.0))], .03, MATS["htrim"])
        lamp("SPOT", F @ Vector((.5, 2.4, 3.4)), 420, NIGHT, .3, aim=F @ Vector((-.3, -2.2, 0)), angle=60, blend=.6), None
    Fs = HK.shell(x0, z0, x1, z1, H, dict(
        N=[(n(x), 1.3, 3.25, wn(**k)) for x, k in ((-8.3, dict(blind=1.0)), (-5.8, dict(boards=4, night=20)))] + [(n(-2.2), 1.0, 3.25, wn(blind=1.7)), (n(0), 1.4, 2.85, veranda)] + [(n(x), 1.3, 3.25, wn(**k)) for x, k in ((4.3, dict(blind=.6)), (6.5, dict(blind=1.5)), (8.7, dict(boards=3)))],
        S=[(s(7.4), .95, 2.77, dn(None, glass=True, side=-1)), (s(0), 1.5, 2.82, dd(None, ajar=(0, 16), back="htile")), (s(-8.2), .95, 2.77, dn(None, glass=True))], W=[(w(-6.3), .95, 2.77, dn("ho_nurse"))], E=[(e(-6.3), .95, 2.77, dn("ho_rec", side=-1))]), floor="hcheck")
    N, S, W, E = (Fs[k] for k in "NSWE")
    arch(-4.05, z0, z1, H, [(4.9, 2.9)]), arch(2.75, z0, z1, H, [(1.75, 2.1), (4.95, 2.6)])
    # elevator shaft: tiled box in the corner of the middle room, donors' wall on its long face
    sx0, sx1, sz0 = -3.88, -1.72, -3.95
    P = I.wall_frame("W", sx1, sz0, sx1 + 9, z1)
    HK.dress(P, z1 - sz0, H, cornice=False), HK.dress(at(sx1, sz0, 0, 180), sx1 - sx0, H, cornice=False)
    G = P @ T(((z1 - sz0) / 2, -.03, 1.72))
    box(G, (-.98, -.05, -.60), (.98, 0, .60), MATS["bronze"], .015), quad(G @ T((0, -.054, 0)), 1.84, .92, "bwx_h_donor"), [lathe(P @ T((.35 + i * .24, -.02, 2.52)) @ RX(90), [(0, .03), (.05, .025), (.075, 0)], MATS["oldbrass"], 16) for i in range(9)], L("SPOT", -.2, 3.1, -2.6, 90, CREAM, .05, (-1.7, 1.7, -2.65), angle=70, blend=.8), HK.clock(at(sx1, sz0, 0, 180) @ T((0, 0, 0)), 1.08, 2.75, 11, 38), HK.poster(at(sx1, sz0, 0, 180), 1.08, 1.9, "bwx_ho_vacc", .5, 1), HK.bench(at((sx0 + sx1) / 2, sz0 - .06, 0, 180), 1.7)
    # round information desk of oak panels with a marble top
    cx, cz = 5.75, -4.75
    C = at(cx, cz)
    for i in range(20):
        a0, a1 = math.radians(20 + i * 15.6), math.radians(20 + (i + 1) * 15.6)
        ring = lambda r0, r1, za, zb: ([(r * math.cos(a), r * math.sin(a), z) for z in (za, zb) for r, a in ((r1, a0), (r1, a1), (r0, a1), (r0, a0))], [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)])
        for r in ((1.08, 1.45, .1, 1.02), (1.10, 1.40, 0, .1)):
            mesh("desk", *ring(*r), C, MATS["htrim"])
        mesh("desktop", *ring(1.0, 1.54, 1.02, 1.065), C, MATS["marblewhite"]), mesh("deskshelf", *ring(1.42, 1.50, .92, .97), C, MATS["htrim"])
        q = C @ RZ(math.degrees((a0 + a1) / 2) + 90)
        box(q, (-.15, -1.475, .20), (.15, -1.44, .85), MATS["htrim"], .012), box(q, (-.105, -1.49, .26), (.105, -1.46, .79), MATS["htrim"], .012)
    I.bankers_lamp(C @ T((-.95, -.86, 1.065)) @ RZ(-45)), papers(4.6, -4.4, 1.07, 6, .18), K.screen(C @ T((.75, -.98, 1.065)) @ RZ(35), "screen1", .30, .23, 2), put("modern_arm_chair_01", C @ T((.1, .15, 0)) @ RZ(-30)), A.corpse("slump_woman", cx - .15, cz + .55, 10, y=.05), put("office_notepads", C @ T((-1.2, .35, 1.065)) @ RZ(70)), HK.bottle(C @ T((.2, -1.25, 1.065)), .03, .15), HK.kidney(C @ T((-.4, -1.18, 1.065)) @ RZ(30)), put("vintage_stapler", C @ T((1.15, -.45, 1.065)) @ RZ(60)), A.mark(C @ RZ(-20) @ T((0, -1.50, .72)), "handdrag", .32, 5), quad(C @ RZ(-32) @ T((0, -1.56, .97)), .62, .13, "bwx_h_info"), box(C @ RZ(-32) @ T((0, -1.55, .97)), (-.33, 0, -.08), (.33, .03, .08), MATS["oldbrass"], .004)
    L("SPOT", cx - .9, 1.55, cz + .7, 60, CREAM, .05, (cx - .5, .6, cz + 1.4), angle=120, blend=.8)
    None
    # benches, radiators and patients' things in the west room
    HK.bench(on(W, w(-3.4), .10), 2.2), None, HK.bench(at(-7.0, -4.4, 0, 3), 2.3), HK.bench(at(-6.9, -5.75, 0, -2), 2.3), HK.bench(on(S, s(-5.6), .10), 1.9)
    A.luggage(-8.3, -5.0, 40, 4), A.garment(-6.4, -4.75, "clothB", 10, .47, 1.2), put("wheelchair_01", at(-5.1, -6.9, 0, -150)), HK.poster(W, w(-2.0), 1.98, "bwx_h_water", .5, -1), HK.poster(W, w(-3.4), 2.0, "bwx_ho_quiet", .46, 2), HK.poster(S, s(-5.6), 2.0, "bwx_h_dirs", .8, 0), HK.clock(W, w(-4.7), 2.5, 11, 38), HK.poster(W, w(-7.45), 1.95, "bwx_ho_hands", .44, 0), put("side_table_01", at(-9.6, -5.05, 0, 90), s=.9), papers(-9.6, -5.05, .56, 3, .1, ("newspaper",)), A.shoe(-7.9, -3.4), A.shoe(-6.2, -6.9, side=True), HK.oxygen(-9.75, -7.75, 0, 1), HK.screenfold(-9.55, -6.85, 20, 2)
    # east room: registration cabinets, scales, notices
    HK.cabinet(on(E, e(-3.2), .02), 1.0, 1.95, .42, .7), HK.notice(E, e(-4.75), 1.95, 4, 1.2, .8, ("doc2", "bwx_ho_roster", "newspaper", "doc3")), put("drawer_cabinet", on(E, e(-4.4), .30)), put("drawer_cabinet", on(E, e(-4.95), .30)), put("potted_plant_02", at(9.55, -7.6), s=.9), HK.poster(E, e(-2.3), 2.0, "bwx_ho_vacc", .46, 1), HK.basin(S, s(9.3)), HK.bench(on(S, s(5.2), .10), 1.9), HK.poster(S, s(5.2), 2.0, "bw_citymap", .7, -1), put("korean_public_payphone_01", on(S, s(3.4), 0, 1.35), wall=True), HK.trolley(at(3.4, -7.65, 0, 4)), HK.ivhook(S, s(6.4), 2.0)
    Q = at(3.25, -4.8, 0, 90)          # doctor's scale
    box(Q, (-.26, -.30, .02), (.26, .30, .10), MATS["henamel"], .02), box(Q, (-.05, .22, .1), (.05, .28, 1.40), MATS["henamel"], .008), box(Q, (-.28, .23, 1.40), (.20, .26, 1.43), MATS["hsteel"], .003), box(Q, (-.06, .21, 1.38), (-.01, .28, 1.47), MATS["iron"], .004), tube([Q @ Vector((.0, .25, 1.4)), Q @ Vector((.0, .25, 1.95)), Q @ Vector((0, .02, 1.95))], .008, MATS["hsteel"])
    # middle: a trolley left in the way, footsteps from the bridge, the last queue
    HK.gurney(at(.55, -5.0, 0, 62)), A.garment(.4, -3.5, "linen", 30, 0, 1.3), [A.trace(.1 + .10 * (-1) ** i, -7.5 + i * .95, "steps", .5, 178 + 6 * (-1) ** i) for i in range(4)], flat(.0, -7.4, .004, 2.0, 1.2, "puddle"), HK.bench(on(N, n(1.75), .10), 1.6), HK.bench(on(S, s(1.75), .10), 1.5), HK.poster(S, s(1.75), 2.0, "bwx_ho_fire", .6, 1), None, A.drop("wheelchair_01", 1.7, -3.2, 50, (0, 82)), A.trace(1.2, -4.0, "drag0", .8, 30, length=2.6), HK.hamper(at(-1.35, -7.55, 0, 8)), quad(N @ T((n(0), -.08, 3.12)), 1.25, .25, "bwx_h_bridge")
    # islands out on the floor: the hall was cleared for triage and the furniture was pushed into the middle at angles.
    # They stand at staggered depths along the long shots, so the pictures gain layers, and none of them is square to a wall.
    HK.bench(at(-7.55, -2.90, 0, 25), 2.2), HK.bench(at(-7.05, -2.25, 0, 22), 1.8), A.luggage(-5.35, -3.35, 40, 3), put("vintage_suitcase", at(-5.80, -3.75, 0, 110))
    HK.screenfold(-8.60, -2.20, 55, 3, fallen=True), HK.trolley(at(-5.15, -2.55, 0, 62))
    HK.chartcart(at(1.20, -2.80, 0, 55)), HK.bench(at(3.65, -2.50, 0, -35), 2.1), HK.bench(at(4.25, -3.15, 0, -32), 1.7), HK.hamper(at(6.90, -2.35, 0, 48))
    A.drop("dining_chair_02", 6.40, -2.30, 24, (0, 74)), put("dining_chair_02", at(7.55, -3.05, 0, -18))
    HK.gurney(at(-3.05, -7.25, 0, 68)), HK.oxygen(6.25, -7.40, 35, 2), HK.screenfold(2.05, -7.35, 28, 2)
    A.garment(-7.30, -2.55, "clothA", 35, .46, 1.1), A.garment(3.80, -2.60, "linen", -40, .46, 1.0)
    A.shoe(-6.10, -3.05), A.shoe(2.60, -2.95, side=True)
    HK.pipes(N, .1, 20.0, 3.42, ((0, .045, "iron"), (.11, .03, "hplaster")), -.14), HK.patch(-7.6, -3.4, H, .5, 4), A.rubble(-7.7, -3.3, .3, .35, mat="hceil", wood=False), HK.patch(3.9, -3.2, H, .4, 7)
    for x, z, k in ((-8.4, -4.7, 0), (-5.9, -4.7, .85), (.5, -5.6, 0), (4.0, -2.6, 0), (5.75, -4.75, 0), (8.6, -4.7, .8)):
        HK.globe(x, z, H, k, 1.0, 120 if -1 < x < 5 else 220)
    fill(x0, z0, x1, z1, H, 26)


# ---------------------------------------------------------------- night nurses: safe
def room_h_nurse():
    x0, z0, x1, z1 = -14.84, -7.63, -10.25, -1.35
    H = HG
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=[(n(-12.55), 1.75, 3.2, wn(blind=1.9, night=20))], S=[(s(-14.1), .95, 2.77, dn(None, glass=True, side=-1))], W=[(w(-6.25), .95, 2.77, dn("ho_ward1", glass=True))], E=[(e(-6.3), .95, 2.77, dn("ho_out"))]), floor="linobrown", lower="htile", split=1.52)
    N, S, W, E = (Fs[k] for k in "NSWE")
    flat(-12.55, -4.4, .004, 2.2, 1.6, "rug_red", 3)
    # desk in the middle, its lamp the only light: recorder, May's letter, scissors, cut bands
    M = at(-12.45, -4.45, 0, 0)
    h = put("metal_office_desk", M)
    put("cassette_player", M @ T((.48, -.02, h)) @ RZ(-15)), I.bankers_lamp(M @ T((-.58, .12, h))), quad(M @ T((-.12, -.10, h + .004)) @ RX(-90) @ RZ(6), .21, .23, "bwx_h_may"), put("plastic_thermos", M @ T((.18, .24, h))), cylinder(M @ T((.02, .20, h)), .04, .09, MATS["enamel"], n=20), papers(-12.6, -4.6, h + .002, 4, .16, ("doc0", "doc2")), HK.kidney(M @ T((.24, .02, h)) @ RZ(20))
    for i in range(14):
        H0.wband(-12.45 + rnd.uniform(.08, .36), -4.45 + rnd.uniform(.10, .28), ("bandblue", "bandblue", "bandwhite", "bandyel")[i % 4], h + .004)
    HK.tools(M @ T((.12, -.22, h)), 1, .02, .02), put("modern_arm_chair_01", (-12.4, -5.35 + .0, 0, 10), s=.92), L("SPOT", -12.75, 2.25, -4.2, 70, CREAM, .07, (-12.4, .74, -4.5), angle=100, blend=.85), L("POINT", -13.0, 1.25, -4.4, 9, CREAM, .06)
    # east wall: call panel with 301 lit, note on Mrs. Haskell, chart rack
    P = on(E, e(-3.4), .02, 1.62)
    box(P, (-.46, -.05, -.34), (.46, 0, .42), MATS["bakelite"], .01), box(P, (-.50, -.03, -.38), (.50, 0, .46), MATS["htrim"], .01), text(P @ T((0, -.055, .33)), "CALLS", .07, MATS["enamel"], depth=.001)
    for i in range(12):
        q = P @ T((-.32 + (i % 4) * .213, -.055, .17 - (i // 4) * .19))
        cylinder(q @ RX(90), .028, .012, MATS["leda" if i == 0 else "tubeoff"], n=16), text(q @ T((0, 0, -.065)), str(301 + i), .036, MATS["enamel"], depth=.001)
    lamp("POINT", P @ Vector((-.32, -.25, .17)), 9, (1, .4, .1), .03), HK.poster(E, e(-4.45), 1.85, "bwx_h_nora", .5, -2, False), HK.chartcart(on(E, e(-4.6), .28)), HK.poster(E, e(-7.3), 1.85, "bwx_ho_roster", .36, 3, False), put("drawer_cabinet", on(E, e(-2.3), .30)), put("boombox", on(E, e(-2.3), .28, 1.32), s=.8), HK.clock(E, e(-2.4), 2.5, 11, 38)
    # item box, lockers, window side
    put("wooden_military_crate", on(N, n(-14.05), .34), s=.95), None
    Lk = on(N, n(-11.15), .0)
    for i in range(3):
        box(Lk, (-.05 + i * .30 - .36, -.42, 0), (.23 + i * .30 - .36, 0, 1.9), MATS["clinicpaint"], .008), text(Lk @ T((.09 + i * .30 - .36, -.425, 1.62)), ("MAY", "RUTH", "IVY")[i], .06, MATS["ink"], depth=.001), [box(Lk, (.0 + i * .30 - .36, -.425, 1.72 + k * .04), (.18 + i * .30 - .36, -.42, 1.735 + k * .04), MATS["black"]) for k in range(3)]
    A.garment(-13.0, -7.5, "clothD", 0, .80, .8), HK.poster(N, n(-14.2), 1.95, "calendar", .36, 2, False)
    # day bed on the corridor wall, coats, basin, kettle shelf, drug fridge
    put("vintage_day_bed", (-11.95, -1.85, 0, 180), s=.85), A.garment(-11.8, -1.85, "clothB", 95, .45, 1.9), put("throw_pillows_01", (-12.75, -1.75, .45, 15), s=.8), HK.poster(S, s(-12.0), 1.95, "photo1", .26, 3), HK.poster(S, s(-11.4), 2.0, "photo3", .2, -2), HK.poster(S, s(-12.6), 1.9, "bwx_ho_quiet", .34, 1)
    HK.basin(W, w(-4.9)), HK.cabinet(on(W, w(-3.6), .02), .95, 1.95, .40, .8), [tube([W @ Vector((w(-2.45) + i * .16, 0, 1.75)), W @ Vector((w(-2.45) + i * .16, -.09, 1.73)), W @ Vector((w(-2.45) + i * .16, -.10, 1.80))], .008, MATS["oldbrass"]) for i in range(4)]
    for i, m in enumerate(("linen", "clothD")):                             # coats on the hooks
        q = W @ T((w(-2.45) + i * .32, -.10, 0))
        mesh("coat", [(.15 * (1 + .25 * k / 6) * (j / 8 - .5) * 2 * (1.0 if k else .5), -.05 * math.sin(j * 1.4 + k * .3) - .03, 1.74 - k * .17) for k in range(7) for j in range(9)], [(k * 9 + j, k * 9 + j + 1, (k + 1) * 9 + j + 1, (k + 1) * 9 + j) for k in range(6) for j in range(8)], q, MATS[m], True)
    put("vintage_oil_lamp", at(-13.55, -7.35, .50)), L("POINT", -13.55, .85, -7.2, 30, (1, .6, .28), .05), put("metal_stool_01", (-13.45, -4.1, 0, 20), s=.9), A.shoe(-11.6, -2.45), A.shoe(-11.45, -2.5), put("metal_trash_can", (-13.3, -4.95, 0, 0), s=.6), [flat(-11.0 + rnd.gauss(0, .2), -5.0 + rnd.gauss(0, .3), .004, .06, .09, "enamel", i * 40) for i in range(6)]
    HK.pipes(E, .1, 6.2, 3.42, ((0, .045, "iron"), (.11, .03, "hplaster")), -.12), HK.globe(-12.55, -4.5, H, 0, .9), fill(x0, z0, x1, z1, H, 30, CREAM)


# ---------------------------------------------------------------- records
def room_records():
    RS.side_extras()
    x0, z0, x1, z1 = 10.25, -7.63, 14.80, -1.35
    H = HG
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=[(n(12.55), 1.75, 3.2, wn(blind=1.3, night=40))], S=[(s(14.1), .95, 2.77, dn(None, glass=True))], W=[(w(-6.3), .95, 2.77, dn("ho_out"))], E=[(e(-6.25), .95, 2.77, dn("ho_wait", side=-1))]), floor="linobrown")
    N, S, W, E = (Fs[k] for k in "NSWE")
    # two rows of open shelves back to back, letters on their ends
    for x, z, a, L_, lab in ((12.28, -4.45, 90, 1.7, "A-H"), (12.78, -4.45, 90, 1.7, "I-R"), (12.28, -2.62, 90, 1.7, "S-Z"), (12.78, -2.62, 90, 1.7, "S-Z")):
        RS.file_rack(x, z, L_, a), box(at(x, z - L_ / 2 - .03, 0, 180), (-.17, -.02, 1.45), (.17, 0, 1.68), MATS["enamel"]), text(at(x, z - L_ / 2 - .045, 1.565, 180) @ T((0, -.01, 0)), lab, .10, MATS["ink"], depth=.001)
    [put("cardboard_box_01", at(12.3 + .5 * (i % 2), -4.9 + i * .75, 1.96, rnd.uniform(-20, 20)), s=.8) for i in range(4)]
    # blood bank fridge humming in the corner, its light the brightest thing here
    F = on(N, n(14.2), .36)
    box(F, (-.42, -.36, 0), (.42, .34, .76), MATS["enamel"], .03), box(F, (-.42, -.36, 1.60), (.42, .34, 1.76), MATS["enamel"], .03), box(F, (-.42, .25, .7), (.42, .34, 1.7), MATS["enamel"]), [box(F, (q - .035, -.36, .7), (q + .035, .3, 1.7), MATS["enamel"], .01) for q in (-.385, .385)], box(F, (-.30, -.30, 1.58), (.30, -.26, 1.60), MATS["coldstrip"]), [box(F, (-.33, -.32, z), (.33, .2, z + .015), MATS["chrome"]) for z in (1.0, 1.3)], [lathe(F @ T((-.24 + i * .12, -.2, 1.015)), [(0, 0), (.035, 0), (.035, .1), (.015, .13), (.015, .16), (0, .16)], MATS["vial3" if i != 2 else "enamelred"], 14) for i in range(5)], text(F @ T((0, -.365, 1.66)), "BLOOD  BANK", .06, MATS["ink"], depth=.001)
    [box(F @ T((-.25 + i * .12, -.12, 1.32)) @ RX(-10), (-.045, -.015, 0), (.045, .015, .16), MATS["blooddrip"], .012) for i in range(4)], lamp("AREA", F @ Vector((0, -.32, 1.57)), 60, (.72, .92, .95), .5, aim=F @ Vector((0, -1.4, .3))), lamp("POINT", F @ Vector((0, -.05, 1.5)), 6, (.72, .92, .95), .05)
    # clerk's desk by the corridor wall, seven thank-you letters under the lamp
    M = on(S, s(12.5), .42, 0, 0)
    h = put("metal_office_desk", M)
    I.bankers_lamp(M @ T((-.55, .1, h))), K.screen(M @ T((.45, .1, h)) @ RZ(-10), "screen2", .30, .24, 3), [box(M @ T((-.15 + i * .022, -.12 + i * .012, h + .002 + i * .003)) @ RZ(20 + i * 4), (-.11, -.08, 0), (.11, .08, .002), MATS["enamel"]) for i in range(7)], put("vintage_stapler", M @ T((.12, -.24, h))), HK.bottle(M @ T((-.32, .22, h)), .03, .1), put("office_notepads", M @ T((.0, .22, h)) @ RZ(10)), L("SPOT", 12.9, 1.9, -2.2, 60, CREAM, .05, (12.5, .7, -1.9), angle=100, blend=.8)
    # card index and files along the walls
    for i in range(3):
        put("drawer_cabinet", on(W, w(-2.2 - i * .52), .30)), put(("cardboard_box_01", "binder_notebook", "wicker_basket_01")[i], on(W, w(-2.2 - i * .52), .30, 1.32, 20 * i), s=(.8, 1, .8)[i])
    CI = on(W, w(-4.75), .02)
    box(CI, (-.50, -.46, 0), (.50, 0, 1.35), MATS["htrim"], .01)
    for r in range(6):
        for c in range(4):
            q = CI @ T((-.36 + c * .24, -.46 - (.16 if (r, c) in ((1, 2), (3, 0)) else 0), .14 + r * .195))
            box(q, (-.105, -.014, 0), (.105, .15 if (r, c) in ((1, 2), (3, 0)) else .0, .165), MATS["htrim"], .005), box(q, (-.04, -.02, .09), (.04, -.012, .13), MATS["paper"]), cylinder(q @ T((0, -.014, .05)) @ RX(90), .012, .02, MATS["oldbrass"], n=12)
    [RS.file_rack(14.56, -3.2, 2.4, 90)], HK.poster(W, w(-5.4), 2.0, "sg_floors", .4, 2, False), HK.poster(S, s(11.2), 1.95, "bwx_ho_roster", .4, -2, False), HK.clock(S, s(12.9), 2.6, 11, 38), None, A.mark(E @ T((e(-7.2), -.02, 1.75)), "w_lied", .8, -3)
    put("wooden_ladder", at(11.75, -4.1, 0, 90) @ RX(12), s=.8), A.garment(11.2, -5.2, "clothB", 30, 0, 1.0), papers(11.1, -4.4, .002, 6, .5, ("doc0", "doc1", "doc2")), papers(13.8, -4.6, .002, 5, .4, ("doc3", "doc1")), put("cardboard_box_01", at(11.0, -6.95 + .0, 0, 14)), put("metal_stool_01", at(12.2, -6.2, 0, 10), s=.9), A.trace(13.6, -5.9, "steps", .5, 20), None, A.glass_bits(13.9, -6.6, 40, .3)
    HK.pipes(E, .1, 6.2, 3.42, ((0, .045, "iron"), (.11, .03, "hplaster")), -.12), HK.globe(11.4, -4.0, H, .55, .9, 170), HK.globe(13.6, -4.0, H, 0, .9, broken=True), fill(x0, z0, x1, z1, H, 24)


# ---------------------------------------------------------------- prayer room
def room_h_chapel():
    x0, z0, x1, z1 = -8.14, 1.43, -1.86, 5.57
    H = HG
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    def glass(F, a, h):
        HK.window(F, a, h, night=130, rad=False)
        for i, m in enumerate(("bandblue", "oxygreen", "tag", "bandyel") * 6):  # leaded panes of coloured glass behind the sash
            q, r = i % 4, i // 4
            box(F, (-a / 2 + .04 + q * a / 4 * .96, .20, .82 + r * .42), (-a / 2 + .04 + (q + 1) * a / 4 * .96 - .015, .205, .82 + (r + 1) * .42 - .015), MATS["chapelglass%d" % (i % 4)])
    from kit import new_mat
    for i, c in enumerate(((.25, .40, .75), (.35, .65, .40), (.80, .28, .18), (.90, .68, .25))):
        m, k = new_mat(f"chapelglass{i}")
        k.surface(k.new("ShaderNodeMixShader", {0: .18, 1: k.new("ShaderNodeBsdfTransparent", {"Color": (*c, 1)}).outputs[0], 2: k.new("ShaderNodeBsdfGlossy", {"Color": (.5, .5, .5, 1), "Roughness": .25}).outputs[0]}))
    Fs = HK.shell(x0, z0, x1, z1, H, dict(S=[(s(-6.5), 1.12, 3.35, glass), (s(-3.6), 1.12, 3.35, glass)], N=[(n(-7.6), .95, 2.77, dn(None, side=1))]), floor="floorwood", edge=False, lower="htrim", split=1.35)
    N, S, W, E = (Fs[k] for k in "NSWE")
    for F, m in ((N, 6.28), (S, 6.28), (W, 4.14), (E, 4.14)):               # panelled wainscot
        for i in range(int(m / .55)):
            x = .28 + i * .55
            if not (F is N and x < 1.15) and not (F is S and min(abs(x - s(-6.5)), abs(x - s(-3.6))) < .95):
                box(F, (x - .21, -.028, .30), (x + .21, 0, 1.14), MATS["htrim"], .014)
    # altar at the east end: cross, list of names, two candlesticks, flowers three days old
    B = on(E, e(3.5), .02)
    box(B, (-1.3, -1.05, 0), (1.3, 0, .16), MATS["htrim"], .012), box(B, (-.72, -.72, .16), (.72, -.10, 1.02), MATS["htrim"], .012), box(B, (-.80, -.78, 1.02), (.80, -.06, 1.07), MATS["htrim"], .01)
    v = [((i / 14 - .5) * 1.74, -.42 + (j / 8 - .5) * .80, 1.078 - (.30 + .03 * math.sin(j * 1.4)) * max(0, (abs(i / 14 - .5) - .455) / .045) - (.28 + .04 * math.sin(i * 1.7)) * max(0, (abs(j / 8 - .5) - .44) / .06 if j == 0 else 0)) for i in range(15) for j in range(9)]
    mesh("altarcloth", v, [(i * 9 + j, (i + 1) * 9 + j, (i + 1) * 9 + j + 1, i * 9 + j + 1) for i in range(14) for j in range(8)], B, MATS["linen"], True)
    box(B, (-.045, -.07, 1.55), (.045, -.02, 2.75), MATS["oldbrass"], .008), box(B, (-.36, -.07, 2.28), (.36, -.02, 2.37), MATS["oldbrass"], .008), box(B, (-.85, -.04, 1.35), (.85, 0, 3.0), MATS["clothA"], .01)
    [lathe(B @ T((q, -.35, 1.085)), [(0, 0), (.075, 0), (.06, .03), (.018, .06), (.025, .16), (.015, .24), (.045, .27), (0, .27)], MATS["oldbrass"], 22) for q in (-.55, .55)], [cylinder(B @ T((q, -.35, 1.35)), .014, .16 if q < 0 else .05, MATS["wax"], n=14) for q in (-.55, .55)], quad(B @ T((.1, -.50, 1.088)) @ RX(-90) @ RZ(-8), .26, .34, "lower_missing2" if "lower_missing2" in MATS else "doc0"), quad(B @ T((-.18, -.55, 1.087)) @ RX(-90) @ RZ(12), .24, .32, "doc1"), put("brass_vase_01", B @ T((.36, -.25, 1.085)), s=.8), put("dry_branches_medium_01", B @ T((.36, -.25, 1.25)), s=.16)
    xz = (B @ Vector((-.55, -.35, 0)))
    A.candles(-3.05, 4.95, 14, .22, .62, .55, 6), box(at(-3.05, 4.95), (-.34, -.24, 0), (.34, .24, .60), MATS["htrim"], .012), A.candles(xz.x, -xz.y + .35, 6, .10, 1.09, .8, 6), L("SPOT", -2.9, 2.6, 3.0, 85, CREAM, .1, (-2.2, 1.0, 3.6), angle=80, blend=.8)
    # pews in two blocks, blankets and a pram: people slept here
    for x in (-6.95, -6.05, -4.75, -3.9):
        HK.bench(at(x, 3.35 + rnd.uniform(-.05, .05), 0, 90 + rnd.uniform(-3, 3)), 1.45)
    A.garment(-6.05, 3.2, "clothC", 80, .47, 1.5), A.garment(-4.75, 3.7, "clothD", 100, .47, 1.3), put("throw_pillows_01", at(-6.1, 3.85, .47, 40), s=.7), A.luggage(-7.5, 4.9, 30, 3), put("plastic_thermos", at(-5.5, 2.75)), bear(at(-4.8, 3.05, .46, 80)), put("decorative_book_set_01", at(-3.9, 3.7, .47, 90), s=.7), papers(-5.2, 4.6, .003, 3, .3, ("doc3",)), A.corpse("sit_man", -7.75, 3.4, 90, pool=.6), A.mark(N @ T((n(-4.3), -.03, 1.95)), "w_god", 1.5, -2)
    HK.poster(W, w(3.5), 2.05, "bwx_ho_quiet", .46, 1), HK.poster(N, n(-5.9), 2.0, "photo4", .3, 2), HK.poster(N, n(-2.6), 2.0, "bwx_ho_fire", .5, 0), I.radiator(on(N, n(-3.2)), 1.0), I.radiator(on(N, n(-5.4)), 1.0), put("painted_wooden_nightstand", on(W, w(1.95), .30), s=.9), put("jug_01", on(W, w(1.95), .28, .62), s=.7), put("side_table_01", on(E, e(5.1), .28), s=.8), HK.bottle(on(E, e(5.1), .28, .50), .035, .2), HK.beam((x0 + x1) / 2 + .04, z0, (x0 + x1) / 2 + .04, z1, H, .30, .32)
    HK.patch(-6.6, 2.4, H, .35, 3), HK.globe(-6.4, 3.4, H, 0, .9), HK.globe(-3.4, 3.4, H, 0, .9), fill(x0, z0, x1, z1, H, 22, CREAM)


# ---------------------------------------------------------------- behind the dispensary window
def room_h_rx():
    x0, z0, x1, z1 = 1.86, 1.43, 8.07, 5.57
    H = HG
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    def hatch(F, a, h):
        box(F, (-a / 2, 0, 0), (a / 2, .16, 1.05), MATS["htile"]), HK.jamb(F @ T((0, 0, 1.05)), a, h - 1.05), box(F, (-a / 2 - .08, -.1, 1.05), (a / 2 + .08, .3, 1.09), MATS["marblewhite"], .012), [cylinder(F @ T((-a / 2 + .08 + i * (a - .16) / 8, .12, 1.09)), .009, h - 1.12, MATS["oldbrass"], n=10) for i in range(9)], quad(F @ T((0, .05, (h + 1.4) / 2)), a, h - 1.4, "dirtyglass"), box(F, (-a, 2.4, 0), (a, 2.45, H), MATS["hplaster"])
        lamp("SPOT", F @ Vector((-.3, 1.4, 2.7)), 160, CREAM, .15, aim=F @ Vector((.2, -1.2, .6)), angle=70, blend=.6)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(S=[(s(3.6), 1.12, 3.35, wn(boards=4, night=20)), (s(6.5), 1.12, 3.35, wn(blind=1.2))], N=[(n(4.95), 1.5, 2.55, hatch), (n(7.45), .95, 2.77, dn(None))]), floor="hcheck")
    N, S, W, E = (Fs[k] for k in "NSWE")
    # counter under the window: drawers, scale, till roll of numbers, finished paper bags nobody fetched
    C = on(N, n(4.55), .02)
    box(C, (-2.0, -.62, .08), (1.55, 0, .88), MATS["htrim"], .01), box(C, (-2.06, -.68, .88), (1.61, 0, .93), MATS["marblewhite"], .01)
    for i in range(6):
        for k in range(3):
            q = C @ T((-1.70 + i * .59, -.62, .14 + k * .245))
            box(q, (-.265, -.018, 0), (.265, 0, .225), MATS["htrim"], .008), box(q, (-.06, -.026, .10), (.06, -.016, .15), MATS["paper"]), tube([q @ Vector(p) for p in ((-.05, -.018, .06), (-.05, -.045, .055), (.05, -.045, .055), (.05, -.018, .06))], .005, MATS["oldbrass"])
    for i in range(8):
        q = C @ T((-.1 + (i % 4) * .17, -.20 - .16 * (i // 4), .93)) @ RZ(rnd.uniform(-15, 15))
        box(q, (-.055, -.035, 0), (.055, .035, .16), MATS["canvas"], .006), box(q, (-.03, -.037, .06), (.03, -.0355, .11), MATS["paper"])
    box(C, (-1.62, -.48, .93), (-1.22, -.16, .99), MATS["htrim"], .01), tube([C @ Vector((-1.42, -.32, .99)), C @ Vector((-1.42, -.32, 1.30))], .012, MATS["oldbrass"]), tube([C @ Vector((-1.62, -.32, 1.27)), C @ Vector((-1.22, -.32, 1.31))], .007, MATS["oldbrass"]), [lathe(C @ T((q, -.32, z)), [(0, 0), (.07, .008), (.075, .02), (0, .012)], MATS["oldbrass"], 24) for q, z in ((-1.62, 1.03), (-1.22, 1.08))], [tube([C @ Vector((q, -.32, 1.28)), C @ Vector((q + r, -.32, 1.04 if q < -1.4 else 1.09))], .002, MATS["oldbrass"]) for q in (-1.62, -1.22) for r in (-.06, .06)]
    I.bankers_lamp(C @ T((1.1, -.22, .93)) @ RZ(15)), put("CashRegister_01", C @ T((-.75, -.30, .93)), s=.8), HK.kidney(C @ T((.75, -.45, .93))), papers(5.6, 2.0, .935, 4, .15), [HK.bottle(C @ T((-1.02 + .1 * i, -.14, .93)), .03, .12 + .03 * i) for i in range(3)]
    # tall shelves, half emptied, one leaning
    for F, x, L_ in ((W, w(3.4), 2.3), (S, s(5.05), 1.55), (E, e(4.1), 2.2)):
        M = on(F, x, .02)
        for q in (-L_ / 2, L_ / 2):
            box(M, (q - .02, -.32, 0), (q + .02, 0, 2.55), MATS["htrim"], .004)
        for k in range(7):
            box(M, (-L_ / 2, -.32, .10 + k * .37), (L_ / 2, 0, .125 + k * .37), MATS["htrim"], .003)
            u = -L_ / 2 + .10
            while u < L_ / 2 - .08 and k < 6:
                t = rnd.random()
                g = M @ T((u, -.16 + rnd.uniform(-.05, .05), .125 + k * .37))
                if t < (.75 if k > 2 else .35):
                    HK.bottle(g, rnd.uniform(.028, .05), rnd.uniform(.12, .26), rnd.choice(("brownglass", "brownglass", "oxywhite", "pane")))
                elif t < .85:
                    box(g @ RZ(rnd.uniform(-12, 12)), (-.05, -.05, 0), (.05, .05, rnd.uniform(.06, .16)), MATS[rnd.choice(("henamel", "bench", "tag", "paper", "canvas"))], .003)
                u += rnd.uniform(.09, .15)
    HK.trolley(at(3.6, 4.3, 0, 30)), put("metal_stool_01", at(5.4, 2.9, 0, 20)), HK.oxygen(2.15, 5.3, 0, 1), HK.hamper(at(7.75, 5.25), False), A.drop("cardboard_box_01", 5.6, 4.3, 30, (90, 0), s=.9), [HK.bottle(at(5.3 + rnd.gauss(0, .3), 4.6 + rnd.gauss(0, .25), .03, rnd.uniform(0, 360)) @ RX(90), .03, .14) for _ in range(7)], A.glass_bits(6.2, 4.6, 60, .4), A.trace(6.6, 3.4, "steps", .5, 40), HK.poster(N, n(2.4), 2.0, "bwx_ho_roster", .4, 2, False), HK.poster(N, n(6.25), 2.0, "bwx_ho_hands", .4, -1), HK.clock(N, n(4.95), 2.95, 11, 38), A.mark(E @ T((e(2.4), -.02, 1.7)), "tally", .5, 0), A.corpse("sit_medic", 2.45, 5.1, 60, pool=.7)
    HK.pipes(N, .1, 6.1, 3.42, ((0, .045, "iron"),), -.12), HK.globe(3.4, 3.6, H, 0, .9), HK.globe(6.4, 3.6, H, .6, .9, 170), HK.patch(5.6, 4.4, H, .35, 5), fill(x0, z0, x1, z1, H, 24)


# ---------------------------------------------------------------- toilet, bath and dressing room at the west end
def wc(M, seat=True):
    lathe(M @ T((0, -.38, 0)), [(.13, 0), (.10, .12), (.16, .30), (.20, .38), (.17, .40), (.13, .36), (0, .22)], MATS["porcelain"], 28), box(M, (-.10, -.30, 0), (.10, -.02, .34), MATS["porcelain"], .03), box(M, (-.24, -.18, 1.75), (.24, 0, 2.05), MATS["porcelain"], .03), tube([M @ Vector((0, -.09, 1.75)), M @ Vector((0, -.09, .36))], .022, MATS["oldbrass"]), tube([M @ Vector((.18, -.10, 1.8)), M @ Vector((.18, -.12, 1.15))], .004, MATS["oldbrass"])
    if seat:
        lathe(M @ T((0, -.38, .40)), [(.12, 0), (.20, 0), (.20, .025), (.12, .025), (.12, 0)], MATS["htrim"], 28)


def room_h_wash():
    x0, z0, x1, z1 = -23.35, 1.45, -15.15, 6.00
    H = HG
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=[(n(-16.0), .95, 2.77, dn(None, side=-1)), (n(-19.9), .85, 2.77, dn(None)), (n(-22.3), .8, 2.77, dn(None))], S=[(s(-20.0), 1.12, 3.35, wn(blind=.5, night=50)), (s(-16.6), 1.12, 3.35, wn(boards=3)), (s(-22.3), .8, 3.2, wn(broken=True, night=30, rad=False))], W=[(w(3.7), .9, 3.2, wn(blind=1.8, night=20, rad=False))]), floor="hhex", lower="htile", split=1.95)
    N, S, W, E = (Fs[k] for k in "NSWE")
    arch(-20.90, z0, z1, H, [(2.5, 1.25)], .16, 2.5), arch(-17.90, z0, z1, H, [(2.5, 1.35)], .16, 2.5)
    # toilet: two stalls with half doors
    for i, z in enumerate((5.42, 4.55)):
        M = at(x0 + .02, z, 0, 90)
        wc(M), box(M, (-.46, -1.30, .15), (-.43, 0, 1.95), MATS["clinicpaint"], .004), box(M @ T((-.43, -1.30, 0)) @ RZ(-(62 if i else 14)), (0, -.015, .18), (.76, .015, 1.85), MATS["clinicpaint"], .004)
    box(at(x0 + .02, 4.10, 0, 90), (-.02, -1.30, .15), (.01, 0, 1.95), MATS["clinicpaint"], .004), HK.basin(W, w(2.2)), put("metal_trash_can", at(-21.3, 1.85), s=.7), A.mark(W @ T((w(2.95), -.02, 1.6)), "tally", .4, 3), put("wooden_bucket_02", at(-21.25, 5.5)), put("wooden_broom", at(-21.1, 5.75) @ RX(-8)), flat(-22.1, 3.4, .004, 1.4, 1.1, "puddle")
    # bath: enamel tub on feet with a drawn curtain, row of basins and the mirror with writing
    M = at(-20.35, 4.75, 0, 0) @ T((0, 0, 0))
    m = 30
    ring = [(.40 * abs(math.cos(a)) ** .7 * (1 if math.cos(a) > 0 else -1), .82 * abs(math.sin(a)) ** .7 * (1 if math.sin(a) > 0 else -1)) for a in (2 * math.pi * i / m for i in range(m))]
    mesh("tub", [(x * k, y * j, z) for k, j, z in ((.55, .80, .16), (.88, .95, .30), (.97, 1, .58), (1.06, 1.05, .60), (1.04, 1.04, .63), (.93, .97, .60), (.82, .92, .30), (.5, .75, .20)) for x, y in ring], [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(7) for i in range(m)] + [tuple(range(7 * m, 8 * m))], M, MATS["porcelain"], True), [lathe(M @ T((q * .28, r * .55, 0)), [(0, 0), (.05, 0), (.035, .05), (.05, .17), (0, .2)], MATS["oldbrass"], 14) for q in (-1, 1) for r in (-1, 1)]
    mesh("tubwater", [(x * .86, y * .93, .43) for x, y in ring], [tuple(range(m))], M, MATS["waterdark"] if "waterdark" in MATS else MATS["puddle"]), tube([M @ Vector(p) for p in ((0, -.95, 0), (0, -.95, .85), (0, -.80, .87), (0, -.76, .78))], .016, MATS["oldbrass"]), A.curtain_rail(-19.85, 3.75, -19.85, 5.75, 2.1, "linen", (.45, 1)), [tube([at(-19.85, z, 2.1).translation, at(-19.85, z, H).translation], .006, MATS["chrome"]) for z in (3.75, 5.75)]
    # mirror wall faces the bath from the partition
    P = I.wall_frame("E", x0, z0, -17.98, z1)
    for z in (4.72, 5.4):
        HK.basin(P, z - z0, soap=z > 5)
    box(P, (4.45 - z0 - .05, -.03, 1.22), (5.75 - z0, 0, 2.02), MATS["hsteel"], .006), box(P, (4.45 - z0, -.034, 1.26), (5.70 - z0, -.03, 1.98), MATS["mirror"]), A.mark(P @ T((5.08 - z0, -.036, 1.62)), "w_theyhear", 1.05, -2), L("SPOT", -18.9, 2.6, 4.0, 80, CREAM, .08, (-18.1, 1.4, 5.2), angle=70, blend=.8), put("metal_stool_01", at(-18.75, 2.4, 0, 0), s=.9), HK.hamper(at(-20.4, 2.6)), HK.poster(N, n(-18.75), 2.35, "bwx_ho_hands", .42, 1), A.garment(-19.2, 4.4, "linen", 30, 0, 1.2), A.trace(-19.0, 3.7, "drag1", .7, 80, length=2.2)
    # dressing room: steel lockers, bench, gowns on hooks
    for i in range(6):
        q = on(E, e(5.45) - i * .42, .0)
        box(q, (-.20, -.46, .06), (.20, 0, 1.95), MATS["clinicpaint"], .008)
        G = q @ T((-.19, -.465, 0)) @ RZ(-(0, 58, 0, 12, 0, 96)[i])
        box(G, (0, -.012, .09), (.38, .008, 1.92), MATS["clinicpaint"], .004), [box(G, (.08, -.016, 1.70 + k * .04), (.30, -.010, 1.715 + k * .04), MATS["black"]) for k in range(4)], cylinder(G @ T((.33, -.012, 1.0)) @ RX(90), .012, .03, MATS["chrome"], n=12)
        if i in (1, 5):
            box(q, (-.17, -.44, .10), (.17, -.02, 1.90), MATS["black"]), A.garment(-15.45, (5.45 - i * .42), "clothB" if i == 1 else "linen", 10, .12, .5)
    [box(at(-16.6, 3.9, 0, 90), (-.85, -.17, .42), (.85, .17, .455), MATS["htrim"], .01), [box(at(-16.6, 3.9 + q, 0, 90), (-.02, -.14, 0), (.02, .14, .42), MATS["iron"], .004) for q in (-.7, .7)]], A.garment(-16.6, 3.6, "linen", 85, .46, 1.2), A.shoe(-16.9, 4.3), A.shoe(-16.85, 4.45), put("medical_box", at(-16.55, 4.45, .46, 80), s=.7), HK.poster(N, n(-17.2), 2.3, "bwx_ho_roster", .4, 2, False), HK.trolley(at(-17.55, 5.6, 0, 88)), A.mark(S @ T((s(-15.6), -.02, 2.35)), "w_quiet", .7, 1)
    HK.pipes(N, .1, 8.1, 3.38, ((0, .05, "hplaster"), (.13, .028, "copper")), -.12), None, HK.globe(-22.1, 3.0, H, 0, .8), HK.globe(-19.4, 3.0, H, 0, .8, broken=True), HK.globe(-16.6, 3.2, H, .8, .8, 170), HK.patch(-19.3, 2.6, H, .4, 2)
    for x in (-22.1, -19.4, -16.5):
        L("AREA", x, 3.0, 3.7, 16, GREEN, 1.8, (x, 0, 3.7))


# ---------------------------------------------------------------- ambulance porch
def room_h_amb():
    RC.extras(), RC.street_extras()
    H = 3.3
    box(at(0, 0), (-34, -9, -1.12), (-23.4, 9, -1.0), MATS["asphalt"] if "asphalt" in MATS else MATS["concgrey"]), box(at(0, 0), (-26.6, -1.65, -1.05), (-23.9, 1.65, 0), MATS["concgrey"], .02), box(at(0, 0), (-26.66, -1.70, -.10), (-23.9, 1.70, .004), MATS["marblestep"], .012)
    W_ = at(-23.9, -9, 0, -90)                                               # brick front with the door in it
    from kit import textured
    if "hbrick" not in MATS:
        LK.scan("hbrick", "red_brick_03", 1.2, (.105, .058, .040), rough=(.35, .7), chroma=.6, contrast=1.2)
    K.slab(W_ @ T((0, 0, -1.1)), 18, 7.0, "hbrick", None, 1, [(9.0, 1.9, 4.0, lambda F, w, h: (HK.double(F @ T((0, 0, 1.1)), 1.6, 2.75, "ho_amb", (18, 0), False, True, "htile"), box(F, (-w / 2, 0, 0), (w / 2, .16, 1.1), MATS["concgrey"]), [box(F, (s_ * w / 2 - (.15 if s_ > 0 else 0), 0, 0), (s_ * w / 2 + (0 if s_ > 0 else .15), .16, h), MATS["concgrey"]) for s_ in (-1, 1)], box(F, (-w / 2, 0, 3.85), (w / 2, .16, 4.0), MATS["concgrey"])))], base=None)
    box(W_, (0, -.05, -1.1), (18, 0, -.35), MATS["concgrey"], .02), box(W_, (0, -.07, 3.5), (18, 0, 3.75), MATS["concgrey"], .02)
    for x in (4.6, 13.4):
        HK.window(W_ @ T((x, -.36, .3)), 1.12, 2.9, blind=1.0, night=0, rad=False)
    # glazed canopy on iron brackets, lamp over the door
    box(at(0, 0), (-27.0, -2.1, 3.15), (-23.9, 2.1, 3.22), MATS["dirtyglass"]), [box(at(0, 0), (-27.0, y - .025, 3.05), (-23.9, y + .025, 3.17), MATS["iron"], .006) for y in (-2.1, -1.05, 0, 1.05, 2.1)], [box(at(0, 0), (x - .03, -2.1, 3.05), (x + .03, 2.1, 3.20), MATS["iron"], .006) for x in (-27.0, -25.4)], [tube([at(-23.95, z, 2.0).translation, at(-25.0, z, 2.75).translation, at(-26.8, z, 3.05).translation], .025, MATS["iron"]) for z in (-2.05, 2.05)]
    cylinder(at(-24.6, 0, 2.78), .16, .22, MATS["globeon"], n=30), L("SPOT", -24.6, 2.72, 0, 260, CREAM, .1, (-25.2, 0, 0), angle=150, blend=1)
    # iron railing, steps under the ambulance: it was backed up until the bumper broke the marble
    P = lambda x, z, y=0: at(x, z, y).translation
    G1.balustrade([P(-23.95, -1.55), P(-26.55, -1.55)]), G1.balustrade([P(-23.95, 1.55), P(-26.55, 1.55)])
    for i in range(6):
        box(at(0, 0), (-26.66 - (i + 1) * .29, -1.65, -1.1), (-26.66 - i * .29, 1.65, -.17 * (i + 1)), MATS["marblestep"], .012)
    RC.ambulance(at(-29.75, 0, -.72, 90) @ RX(7), True), L("SPOT", -27.6, 1.9, 0, 150, (.9, .95, 1), .2, (-25.4, .2, 0), angle=70, blend=.7), L("POINT", -31.8, 2.7, 0, 160, RED, .2)
    HK.gurney(at(-26.1, .72, 0, 84) @ RX(0), straps=True), A.garment(-25.6, -.2, "linen", 40, .0, 1.3), HK.oxygen(-24.25, -1.25, 0, 2), HK.poster(W_, 7.4, 1.75, "bwx_ho_tags", .3, 0, False), put("korean_fire_extinguisher_01", on(W_, 10.35, .12, .3)), A.trace(-25.2, .1, "drag0", .8, 95, .006, 2.6), A.mark(W_ @ T((7.75, -.012, 1.3)), "hands", .6, 4), put("medical_box", at(-26.2, -1.2, 0, 30), s=.9), HK.tools(at(-26.0, -.85), 4), HK.kidney(at(-25.75, -1.05, .0, 40)), put("trashbag", at(-24.3, 1.2)), A.shoe(-25.0, .9), box(at(-24.2, 0, .0), (-.28, -.75, .005), (.28, .75, .018), MATS["hrubber"], .004)
    RC.sandbags(at(-24.9, -3.4, -1.0, 6), 4, 3), put("metal_trash_can", at(-24.4, 3.2, -1.0)), put("concrete_road_barrier", at(-30.5, 3.6, -1.0, 80)), flat(-27.5, 3.5, -.995, 3.5, 2.5, "puddle"), flat(-28, -3.8, -.995, 3, 2, "puddle"), box(at(0, 0), (-60, -30, -2), (-59.8, 30, 14), MATS["nightsky"]), box(at(0, 0), (-60, -30.2, -2), (-23, -30, 14), MATS["nightsky"]), box(at(0, 0), (-60, 30, -2), (-23, 30.2, 14), MATS["nightsky"])
    L("AREA", -29, 7, 5, 700, NIGHT, 4, (-26, 0, 0)), L("AREA", -30, 7, -6, 400, NIGHT, 4, (-26, 0, 0))


# ---------------------------------------------------------------- west stairs
def stair_hall(base, S, low, high, third=False):
    """One storey of the west stairwell, x -14.9..-10.3, z -1.2..5.1, floor 0 = lower storey."""
    x0, x1, zc, z1, H = -14.90, -10.30, -1.20, 5.05, S + (HK_H3 if third else 3.60)
    F = {k: I.wall_frame(k, x0, zc, x1, z1) for k in "NSWE"}
    up = S
    wx = lambda x: x - x0
    # walls: tile to the dado on both storeys
    def side(k, n, gaps_low=(), gaps_up=()):
        HK.dress(F[k], n, up - .30, gaps_low, cornice=False), HK.dress(F[k] @ T((0, 0, up)), n, H - up, gaps_up), box(F[k], (0, 0, up - .32), (n, .1, up + .02), MATS["hplaster"])
    side("W", 6.25, [(z1 - 0, 1.9, 2.75, lambda f, w, h: HK.portal_dark(f, w, h))], [(z1 - 0, 1.9, 2.75, lambda f, w, h: HK.portal_dark(f, w, h))] if not third else [(z1 - 0, 1.0, 2.55, dn("ho_wc"))])
    side("E", 6.25, [(0 - zc, 1.9, 2.75, lambda f, w, h: HK.portal_dark(f, w, h))], [(0 - zc, 1.9, 2.75, lambda f, w, h: HK.portal_dark(f, w, h, third))])
    side("N", 4.6, low, high)
    HK.dress(F["S"], 4.6, H, [(2.3, 1.15, S / 2 + 3.05, lambda f, w, h: HK.window(f, w, h, S / 2 + .85, night=160, rad=False, broken=third))], split=1.52 + 0)
    box(at(0, 0), (x0, -z1, H), (x1, -zc, H + .1), MATS["hceil"])
    # floors: corridor strip below, slab above with the stairwell cut out
    box(at(0, 0), (x0, -1.0, -.12), (x1, -zc, 0), MATS["hterrazzo"]), box(at(0, 0), (x0, -1.0, up - .30), (x1, -zc, up), MATS["hterrazzo"]), box(at(0, 0), (x0, -1.03, up - .34), (x1, -.96, up + .012), MATS["marblestep"], .008)
    box(at(0, 0), (x0, -z1, -2.5), (x1, -1.0, -2.4), MATS["hterrazzo"])
    A_, B_ = at(-10.97, 1.0, 0, 180), at(-14.03, 1.0, 0, 180)               # both flights run south
    r, n = S / 2 / 12, 12
    G1.flight(A_, 1.25, n, r, .233), box(at(0, 0), (x0, -z1, S / 2 - .14), (x1, -3.8, S / 2), MATS["marblestep"], .01)
    for i in range(n):                                                      # second flight climbs back north
        q = at(-14.03, 3.8, S / 2, 0)
        box(q, (-.625, i * .233 - .03, (i + 1) * r - .04), (.625, (i + 1) * .233, (i + 1) * r), MATS["marblestep"], .008), box(q, (-.625, i * .233, i * r), (.625, i * .233 + .02, (i + 1) * r - .04), MATS["iron"])
    for q in (-.625, .625):
        g = at(-14.03 + q, 3.8, S / 2)
        mesh("string", [(d, y, z) for d in (-.02, .02) for y, z in ((0, -.14), (0, .16), (2.8, S / 2 + .10), (2.8, S / 2 - .24))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], g, MATS["iron"])
    if not base:                                                            # flight going on down below this storey
        G1.flight(B_, 1.25, n, r, .233, True)
    P = lambda x, z, y: at(x, z, y).translation
    G1.balustrade([P(-11.60, 1.0, .05), P(-11.60, 3.8, S / 2 + .02), ]), G1.balustrade([P(-13.40, 3.8, S / 2 + .02), P(-13.40, 1.0, S + .02)]), G1.balustrade([P(-13.40, .96, S), P(-10.32, .96, S)]), G1.balustrade([P(-11.60, 3.84, S / 2), P(-13.40, 3.84, S / 2)]), G1.balustrade([P(-11.60, .97, 0), P(-13.40, .97, 0)])
    [G1.newel(at(*p)) for p in ((-11.60, .98, 0), (-13.40, .98, 0), (-11.60, 3.82, S / 2 - .04), (-13.40, 3.82, S / 2 - .04), (-13.40, .98, S - .02))]
    return F, H


HK_H3 = 2.95


def portal_dark(F, w, h, gate=False):
    """Opening towards the corridor, dark behind."""
    HK.jamb(F, w, h, c=.14)
    for q, r in (((-w / 2 - .3, 1.6, 0), (w / 2 + .3, 1.65, h)), ((-w / 2 - .35, .17, 0), (-w / 2 - .3, 1.6, h)), ((w / 2 + .3, .17, 0), (w / 2 + .35, 1.6, h)), ((-w / 2 - .3, .17, h), (w / 2 + .3, 1.6, h + .05))):
        box(F, q, r, MATS["htile" if q[1] < 1 else "hdoor"])
    box(F, (-w / 2 - .3, 0, -.05), (w / 2 + .3, 1.6, 0), MATS["hterrazzo"])
    if gate:                                                                # iron grille with its lock plate
        n = 11
        for i in range(n):
            x = -w / 2 + .06 + i * (w - .12) / (n - 1)
            box(F, (x - .012, -.03, .02), (x + .012, -.006, h - .05), MATS["iron"])
        for z in (.12, 1.05, h - .18):
            box(F, (-w / 2, -.045, z - .03), (w / 2, .005, z + .03), MATS["iron"], .004)
        box(F, (-.10, -.075, .92), (.10, -.03, 1.20), MATS["iron"], .008), box(F, (-.035, -.12, .78), (.035, -.07, .90), MATS["oldbrass"], .008), K.chain(F @ Vector((-.2, -.05, 1.15)), F @ Vector((.2, -.05, 1.12)), .12), lamp("POINT", F @ Vector((0, 1.0, 1.9)), 30, RED, .1)
    else:
        for s in (-1, 1):
            HK.leaf(F @ T((s * w / 2, .20, 0)) @ RZ(-s * 78) @ T((-s * w / 2, 0, 0)), *((.004, w / 2 - .01) if s > 0 else (-w / 2 + .01, -.004)), 2.15, True)


HK.portal_dark = portal_dark


def sheets(x, z0, y0, n, rise, run, w=.95, sgn=1):
    """Bed sheets laid over the treads to walk without a sound."""
    for i in range(n):
        m = 6
        M = at(x, z0 + sgn * i * run, y0 + (i + 1) * rise, 0 if sgn < 0 else 180)
        mesh("bedsheet", [((a / m - .5) * w + .03 * math.sin(i * 2 + b), b * run / m - .035, .008 + .006 * math.sin(a * 2 + i) + (.0 if b else -.10)) for a in range(m + 1) for b in range(m + 1)], [(a * (m + 1) + b, (a + 1) * (m + 1) + b, (a + 1) * (m + 1) + b + 1, a * (m + 1) + b + 1) for a in range(m) for b in range(m)], M, MATS["linen"], True)


def room_hstair():
    S = 4.15
    F, H = stair_hall(False, S, [(.8, .95, 2.77, dn("ho_nurse", glass=True))], [(.8, .95, 2.77, dn("ho_rx"))])
    N, W, E, So = F["N"], F["W"], F["E"], F["S"]
    sheets(-10.97, 1.0, 0, 11, S / 24, .233), sheets(-14.03, 3.8, S / 2, 9, S / 24, .233, .95, -1)
    A.mark(W @ T((5.05 - 2.6, -.012, S / 2 + 1.75)), "w_quiet", 1.5, 12), HK.poster(So, .8, S / 2 + 1.75, "bwx_ho_quiet", .5, 2), quad(So @ T((3.9, -.03, S / 2 + 1.9)), .7, .7, "bwx_h_stairs"), I.radiator(on(So, 2.3, 0, S / 2), 1.0, .62), put("wooden_bucket_02", at(-14.5, 4.6, S / 2)), A.garment(-12.1, 4.5, "clothC", 30, S / 2, 1.3), put("vintage_suitcase", at(-11.0, 4.6, S / 2, 35)), A.corpse("sit_medic", -13.05, 4.72, 180, y=S / 2, pool=.6), A.trace(-12.2, 4.3, "drag1", .7, 85, S / 2 + .004, 2.0), HK.bottle(at(-12.6, 4.35, S / 2 + .03, 40) @ RX(90), .03, .15)
    HK.poster(N, 2.3, 1.95, "bwx_h_dirs", .8, 0), HK.bench(on(N, 2.9, .1), 1.8), HK.notice(N, 2.9, S + 1.95, 4), HK.oxygen(-11.0, -.95, 0, 1), HK.bench(on(N, 3.0, .1, S), 1.6), HK.hamper(at(-10.75, -.85, S)), put("korean_fire_extinguisher_01", on(E, .35, .12, .35 + S)), HK.pipes(E, .1, 6.2, 3.5, ((0, .045, "iron"), (.11, .03, "hplaster")), -.12), tube([at(-14.78, 4.9, 0).translation, at(-14.78, 4.9, H).translation], .05, MATS["iron"])
    A.candles(-11.4, 4.85, 5, .12, S / 2, .7, 6), HK.globe(-12.6, 0, 3.80, .55, .8, 150), HK.globe(-12.6, .0, H, .8, 1.0, 180), L("AREA", -12.5, H - .4, 3.2, 60, GREEN, 2.4, (-12.5, 0, 3.0)), L("SPOT", -11.0, S / 2 + 2.6, 4.7, 60, NIGHT, .3, (-13.6, S / 2, 3.0), angle=90, blend=.8), L("POINT", -14.0, -1.4, 3.0, 20, RED, .1)


def room_hstairc():
    S = 3.90
    F, H = stair_hall(False, S, [(.8, .95, 2.77, dn("ho_rx"))], [(2.3, 1.0, 2.55, dn(None, glass=True))], True)
    N, W, E, So = F["N"], F["W"], F["E"], F["S"]
    sheets(-10.97, 1.0, 0, 11, S / 24, .233), sheets(-14.03, 3.8, S / 2, 11, S / 24, .233, .95, -1), flat(-12.7, -.2, S + .008, 3.6, .9, "linen", 2)
    quad(N @ T((2.3, -.06, S + 2.72)), .95, .15, "bwx_ho_theatre"), A.mark(N @ T((3.75, -.012, S + 1.6)), "w_theyhear", 1.2, -3), A.mark(E @ T((2.55, -.03, S + 1.5)), "hands", .5, 4), HK.poster(So, .8, S / 2 + 1.75, "bwx_h_nora", .55, 2, False), quad(So @ T((3.9, -.03, S / 2 + 1.9)), .7, .7, "bwx_ho_three"), I.radiator(on(So, 2.3, 0, S / 2), 1.0, .62), put("wheelchair_01", at(-14.2, -.7, S, 60)), None, A.drop("metal_stool_01", -11.9, 4.5, 20, (90, 0), S / 2), A.garment(-13.6, 4.5, "linen", 20, S / 2, 1.5), HK.ivhook(N, 1.2, S + 1.95), HK.poster(W, 5.3, S + 1.7, "bwx_ho_quiet", .42, 1), HK.bench(on(N, 3.0, .1), 1.7), HK.poster(N, 3.0, 2.0, "bwx_ho_vacc", .42, 1)
    A.glass_bits(-12.6, 4.6, 70, .5, S / 2), A.trace(-12.6, -.1, "steps", .5, 60, S + .012), tube([at(-14.78, 4.9, 0).translation, at(-14.78, 4.9, H).translation], .05, MATS["iron"]), A.corpse("sit_man", -10.85, 4.7, 180, y=S / 2, pool=.7)
    HK.globe(-12.6, 0, 3.55, .5, .8, 150), HK.globe(-13.4, -.1, H, .7, .72, 150), L("AREA", -12.5, H - .4, 3.2, 55, GREEN, 2.4, (-12.5, 0, 3.0)), L("SPOT", -11.2, S / 2 + 2.6, 4.7, 60, NIGHT, .3, (-13.6, S / 2, 3.0), angle=90, blend=.8)


CAMS = dict(
    h_wait=[((18.89, 1.91, -1.45), (20.99, 0.97, -6.18), 28), ((15.35, 1.19, -3.05), (21.90, 0.96, -4.26), 28), ((23.25, 2.01, -6.57), (19.95, 0.82, -8.35), 28), ((19.60, 0.67, -5.93), (18.13, 1.10, -11.86), 34), ((23.11, 2.16, -13.58), (19.59, 0.72, -8.95), 32), ((21.15, 1.07, -10.44), (17.54, 0.79, -19.27), 28), ((15.35, 1.85, -13.73), (18.74, 0.75, -16.72), 32), ((15.35, 1.18, -18.94), (18.61, 0.76, -12.94), 28)],
    atrium=[((-9.85, 1.19, -1.51), (-3.21, 0.88, -4.77), 30), ((-9.37, 1.03, -7.85), (7.13, 1.39, -3.08), 30), ((0.08, 1.27, -7.85), (-7.43, 0.89, -5.00), 34), ((-0.26, 2.29, -1.45), (7.54, 0.71, -4.94), 28), ((4.84, 1.35, -6.12), (7.11, 0.98, -4.94), 28), ((7.72, 1.40, -1.45), (3.71, 1.08, -4.27), 28), ((9.85, 2.60, -6.44), (4.30, 0.97, -3.88), 30), ((0.04, 1.05, -1.45), (1.66, 1.10, -5.65), 28)],
    h_nurse=[((-10.45, 2.06, -1.73), (-12.89, 0.86, -4.19), 34), ((-14.65, 2.37, -7.35), (-13.57, 0.74, -3.55), 28), ((-14.65, 1.16, -1.96), (-12.04, 0.96, -5.58), 30), ((-10.45, 1.14, -7.35), (-12.70, 0.85, -3.62), 28)],
    records=[((10.45, 1.20, -7.35), (12.12, 1.02, -0.65), 30), ((13.71, 1.60, -2.15), (14.06, 0.87, -5.40), 28), ((13.75, 2.16, -2.44), (11.46, 0.87, -5.38), 30), ((12.24, 1.65, -6.50), (10.39, 0.83, -1.72), 28), ((10.50, 1.25, -1.71), (14.99, 1.12, -5.98), 34)],
    h_chapel=[((-7.95, 1.24, 5.35), (-4.61, 0.88, 4.53), 30), ((-2.05, 1.11, 4.94), (-7.21, 1.15, 1.58), 28), ((-7.95, 2.32, 1.55), (-3.39, 0.82, 3.41), 28), ((-2.05, 1.03, 2.25), (-4.02, 0.76, 3.05), 28)],
    h_rx=[((2.05, 2.02, 5.35), (6.24, 0.92, 4.39), 30), ((7.85, 1.10, 5.35), (2.80, 0.87, 3.86), 28), ((7.85, 2.06, 1.55), (7.16, 0.75, 3.88), 28)],
    h_wash=[((-15.35, 1.71, 1.58), (-18.23, 0.91, 4.83), 28), ((-16.00, 1.50, 5.75), (-17.40, 1.00, 2.40), 30), ((-17.02, 1.14, 2.12), (-19.02, 0.97, 5.86), 32), ((-20.36, 1.78, 5.75), (-19.48, 0.95, 3.11), 32), ((-22.66, 1.62, 1.73), (-21.70, 1.16, 3.93), 32), ((-18.71, 2.03, 5.08), (-21.25, 0.75, 2.85), 28)],
    h_amb=[((-27.60, 1.90, -3.40), (-24.80, 0.80, 0.40), 32), ((-24.03, 1.68, 1.35), (-26.93, 1.00, -0.52), 32), ((-26.75, 0.85, 1.35), (-24.02, 1.19, -0.88), 28)],
    hstair=[((-14.6, 1.5, -.9), (-11.2, 1.7, 2.6), 28), ((-14.6, 3.75, 4.8), (-11.0, 1.6, 2.0), 27), ((-10.6, 3.5, 4.8), (-14.2, 3.0, 3.2), 27), ((-10.6, 5.8, -.8), (-14.0, 3.7, 2.6), 28)],
    hstairc=[((-14.6, 1.5, -.9), (-11.2, 1.6, 2.6), 28), ((-14.6, 3.6, 4.8), (-11.0, 1.5, 2.0), 27), ((-10.6, 3.35, 4.8), (-14.2, 2.9, 3.2), 27), ((-14.6, 5.9, -.9), (-11.0, 4.7, .2), 27), ((-10.6, 5.9, .75), (-14.2, 4.3, -.6), 27)])
