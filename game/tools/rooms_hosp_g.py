"""City hospital, ground floor: main corridor and the emergency ward (west ward of the plan)."""
import math

import aftermath as A
import interiors as I
import rooms_bw_look as LK
import rooms_hosp_kit as HK
import sets as K
from interiors import RX, RY, at, flat, papers, put, quad, tube, wall_frame
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, rnd, text
from mathutils import Matrix, Vector

L, HG = LK.L, 3.70
GREEN, CREAM, GLOBE, NIGHT, RED = HK.GREEN, HK.CREAM, HK.GLOBE, HK.NIGHT, (1, .10, .06)


def on(F, x, d=0.0, z=0.0, rot=0):
    """place against a wall: x along it, d metres into the room"""
    return F @ T((x, -d, z)) @ RZ(rot)


def balustrade(P, h=.95, gap=.13):
    """Square iron bars, moulded oak rail; P in Blender space."""
    tube([p + Vector((0, 0, h)) for p in P], .034, MATS["htrim"]), tube([p + Vector((0, 0, .10)) for p in P], .013, MATS["iron"])
    for a, b in zip(P, P[1:]):
        m = max(1, int((b - a).length / gap))
        for i in range(m + 1):
            p = a.lerp(b, i / m)
            tube([p + Vector((0, 0, .02)), p + Vector((0, 0, h))], .009, MATS["iron"])


def newel(M, h=1.15):
    box(M, (-.06, -.06, 0), (.06, .06, h), MATS["htrim"], .01), box(M, (-.08, -.08, h), (.08, .08, h + .05), MATS["htrim"], .012), box(M, (-.075, -.075, 0), (.075, .075, .18), MATS["htrim"], .01)


def flight(M, w, n, rise, run, down=False):
    """Marble treads on iron strings; rises (or sinks) towards +y."""
    s = -1 if down else 1
    for i in range(n):
        z = s * (i + 1) * rise
        box(M, (-w / 2, i * run - .03, z - .04), (w / 2, (i + 1) * run, z), MATS["marblestep"], .008), box(M, (-w / 2, i * run if not down else (i) * run - .02, z - (rise if not down else 0) + (0 if not down else 0)), (w / 2, i * run + .02, z - .04 if not down else z + rise), MATS["iron"])
    for x in (-w / 2, w / 2):
        mesh("string", [(x + d, y, z) for d in (-.02, .02) for y, z in ((0, -.12), (0, .20 if not down else .06), (n * run, s * n * rise + (.12 if not down else .06)), (n * run, s * n * rise - .22))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M, MATS["iron"])


def stairbay(ruin=False):
    """Stairwell behind the corridor (15'x20'8" on the plan): flight up on the inner side, down on the outer, open well, window over the landing."""
    def go(F, w, h):
        q = 1 if not ruin else -1                                         # the east stair is the mirror image
        box(F, (-w / 2, 0, h), (w / 2, .30, h + .5), MATS["hceil"], .02)
        for s in (-1, 1):
            box(F, (s * w / 2 - (.12 if s > 0 else 0), -.05, 0), (s * w / 2 + (.12 if s < 0 else 0), .30, h), MATS["htile"], .012)
            G = F @ T((s * w / 2, .3 if s < 0 else 4.8, 0)) @ RZ(90 if s < 0 else -90)
            K.slab(G, 4.5, HG + 1.2, "htile", "hplaster", 1.52, base=None), box(G, (0, -.03, 1.50), (4.5, 0, 1.565), MATS["htile"], .01)
            K.slab(G @ T((0, 0, -2.4)), 4.5, 2.4, "htiledark", None, 1, base=None)
        B = F @ T((-w / 2, 4.8, 0))
        K.slab(B, w, HG + 1.2, "htile", "hplaster", 1.52, [(w / 2, 1.15, 4.2, lambda a, b, c: HK.window(a, b, c, 2.75, night=70, rad=False))], base=None), K.slab(B @ T((0, 0, -2.4)), w, 2.4, "htiledark", None, 1, base=None)
        box(F, (-w / 2, 0, HG + 1.2), (w / 2, 4.9, HG + 1.3), MATS["hceil"]), box(F, (-w / 2, .1, -2.5), (w / 2, 4.9, -2.4), MATS["hterrazzo"])
        U, D = F @ T((-q * 1.63, .10, 0)), F @ T((q * 1.63, .10, 0))
        box(F, (-1.0, -.02, -.25), (1.0, .10, .0), MATS["marblestep"], .01)
        if not ruin:
            flight(U, 1.25, 12, .173, .28), box(F, (-w / 2, 3.46, 1.95), (w / 2, 4.8, 2.076), MATS["marblestep"], .01)
            flight(D, 1.25, 12, .173, .26, True)
            P = lambda x, y, z: F @ Vector((x, y, z))
            balustrade([P(-q * 1.0, .10, .10), P(-q * 1.0, 3.45, 2.09)]), balustrade([P(q * 1.0, .10, -.02), P(q * 1.0, 3.2, -2.0)]), balustrade([P(-q * 1.0, .06, 0), P(q * 1.0, .06, 0)]), balustrade([P(-q * 1.0, 3.5, 2.08), P(q * 2.25, 3.5, 2.08)])
            [newel(F @ T((s * 1.0, .04, 0))) for s in (-1, 1)], newel(F @ T((-q * 1.0, 3.5, 2.05)))
            for i in range(9):                                              # sheets laid on the steps
                n = 6
                mesh("bedsheet", [((a / n - .5) * .95 + .03 * math.sin(i * 2 + b), i * .28 + b * .28 / n - .02, (i + 1) * .173 + .006 + .006 * math.sin(a * 2 + i) - (0 if b < n else .15)) for a in range(n + 1) for b in range(n + 1)], [(a * (n + 1) + b, (a + 1) * (n + 1) + b, (a + 1) * (n + 1) + b + 1, a * (n + 1) + b + 1) for a in range(n) for b in range(n)], U, MATS["linen"], True)
            lamp("SPOT", F @ Vector((0, 4.2, 4.3)), 240, NIGHT, .5, aim=F @ Vector((-q * .9, 0, .6)), angle=80, blend=.8), lamp("POINT", F @ Vector((q * 1.6, 2.6, -1.0)), 16, RED, .1)
        else:                                                              # flights broken off: strings, treads and half the wall in the well
            for i in range(9):
                R = F @ T((rnd.uniform(-1.6, 1.6), rnd.uniform(.5, 3.0), .25 + i * .16)) @ RZ(rnd.uniform(-60, 60)) @ RX(rnd.uniform(-35, 35)) @ RY(rnd.uniform(-25, 25))
                box(R, (-.62, -.15, -.02), (.62, .15, .025), MATS["marblestep"], .006)
            for i in range(4):
                R = F @ T((-1.5 + i * .95, 1.5, .4)) @ RX(-48 + i * 9) @ RZ(rnd.uniform(-18, 18))
                box(R, (-.03, -1.7, -.11), (.03, 1.7, .11), MATS["iron"], .004)
            for i in range(26):
                R = F @ T((rnd.gauss(0, 1.1), rnd.uniform(.3, 3.2), rnd.uniform(.05, 1.0))) @ RZ(rnd.uniform(0, 180)) @ RX(rnd.uniform(-40, 40))
                s = rnd.uniform(.12, .42)
                box(R, (-s, -s * .7, -s * .35), (s, s * .7, s * .35), MATS[rnd.choice(("hplaster", "concgrey", "htile", "hceil"))], .03)
            H_ = lambda x, y: max(-.02, 1.05 * math.exp(-((x / 2.1) ** 2)) * min(1, y / 1.4))
            mesh("rubbleheap", [(x * .115 + rnd.uniform(-.03, .03), y * .115 + .05, H_(x * .115, y * .115) + rnd.uniform(-.06, .06)) for x in range(-20, 21) for y in range(36)], [(a * 36 + b, (a + 1) * 36 + b, (a + 1) * 36 + b + 1, a * 36 + b + 1) for a in range(40) for b in range(35)], F, MATS["concgrey"])
            for i in range(190):                                            # bricks, tile shards, plaster
                x, y = rnd.uniform(-2.1, 2.1), rnd.uniform(.12, 2.8)
                R = F @ T((x, y, H_(x, y) + .02)) @ RZ(rnd.uniform(0, 180)) @ RX(rnd.uniform(-50, 50)) @ RY(rnd.uniform(-40, 40))
                box(R, *(((-.10, -.048, -.032), (.10, .048, .032)) if i % 3 else ((-.07 * (1 + i % 2), -.06, -.012), (.07, .06, .012))), MATS["wornbrick" if i % 3 else ("htile", "hplaster")[i % 2]], .004)
            for x in (-1.9, -.4, 1.2):
                tube([F @ Vector((x, 1.2, .3)), F @ Vector((x + .3, 1.0, 1.4)), F @ Vector((x + .9, .7, 1.7))], .011, MATS["rust"])
            lamp("SPOT", F @ Vector((.6, 3.6, 4.5)), 330, NIGHT, .4, aim=F @ Vector((-.3, .4, .3)), angle=70, blend=.7), LK.beam(F @ Vector((.6, 3.6, 4.6)), F @ Vector((-.3, .4, .2)), .25, .9, NIGHT, .05)
            for s in (-1, 1):                                               # sawhorses with tape
                K_ = F @ T((s * 1.05, -.18, 0)) @ RZ(rnd.uniform(-8, 8))
                box(K_, (-.75, -.02, .82), (.75, .02, .98), MATS["enamel"], .004), [box(K_ @ T((q, 0, .45)) @ RX(a), (-.03, -.02, -.45), (.03, .02, .45), MATS["floorwood"], .003) for q in (-.6, .6) for a in (-16, 16)], [box(K_ @ T((-.6 + k * .3, -.024, .9)) @ RY(35), (-.05, 0, -.09), (.05, .002, .09), MATS["enamelred"]) for k in range(5)]
    return go


def room_h_corr():
    x0, z0, x1, z1 = -23.4, -1.2, 23.4, 1.2
    D = HK.door
    n, s = (lambda x: x - x0), (lambda x: x1 - x)
    dn = lambda name, **k: (lambda F, w, h: D(F, w, h, name, **k))
    dd = lambda name, **k: (lambda F, w, h: HK.double(F, w, h, name, **k))

    def foyer(F, w, h):                                                     # main entrance: foyer, inner doors, everything with legs piled against them
        HK.jamb(F, w, h, c=.14)
        for q in (-1, 1):
            K.slab(F @ T((q * w / 2, 0 if q < 0 else 3.2, 0)) @ RZ(90 if q < 0 else -90), 3.2, HG, "htile", "hplaster", 1.52, base=None)
        box(F, (-w / 2, 0, -.05), (w / 2, 3.3, 0), MATS["hhex"]), box(F, (-w / 2, 0, HG - .3), (w / 2, 3.3, HG), MATS["hceil"])
        G = F @ T((0, 3.0, 0))
        HK.double(G, 1.7, 2.9, None, (4, 0), True, False)
        for q in (-1, 1):
            box(G, (q * .85 if q > 0 else -w / 2, 0, 0), (w / 2 if q > 0 else -.85, .16, HG), MATS["hplaster"])
        box(G, (-w / 2, 0, 2.9), (w / 2, .16, HG), MATS["hplaster"]), box(G, (-3, 2.4, -1), (3, 2.5, 4), MATS["nightsky"])
        lamp("AREA", G @ Vector((.2, 1.3, 1.9)), 260, (1, .30, .16), .7, aim=F @ Vector((-.2, .2, .4))), LK.beam(G @ Vector((.2, .5, 1.9)), F @ Vector((-.1, .3, .2)), .35, .7, (1, .42, .25), .035)
        HK.bench(F @ T((-.1, 2.3, .45)) @ RY(9) @ RX(-70), 1.7), HK.bench(F @ T((.15, 1.75, 0)) @ RZ(186), 1.6), HK.gurney(F @ T((-.2, 1.25, .95)) @ RZ(82) @ RY(28), used=False), A.drop("drawer_cabinet", 9, 9) if False else None
        put("wheelchair_01", F @ T((.55, .95, 0)) @ RZ(35)), HK.screenfold(*(lambda p: (p.x, -p.y))((F @ T((-.75, .55, 0))).translation), 160, 2)
    def hatch(F, w, h):                                                     # dispensary counter: sash down, bars, marble shelf
        box(F, (-w / 2, 0, 0), (w / 2, .16, 1.05), MATS["htile"]), HK.jamb(F @ T((0, 0, 1.05)), w, h - 1.05), box(F, (-w / 2 - .08, -.30, 1.05), (w / 2 + .08, .2, 1.09), MATS["marblewhite"], .012)
        for i in range(9):
            cylinder(F @ T((-w / 2 + .08 + i * (w - .16) / 8, .05, 1.09)), .009, h - 1.12, MATS["oldbrass"], n=10)
        box(F, (-w / 2, .035, 1.36), (w / 2, .065, 1.385), MATS["oldbrass"]), quad(F @ T((0, .12, (h + 1.4) / 2)), w, h - 1.4, "dirtyglass"), box(F, (-w / 2 - .3, 1.6, 0), (w / 2 + .3, 1.65, h + .2), MATS["black"])
        for i in range(8):
            HK.bottle(F @ T((-.6 + i * .17, .62 + .05 * (i % 3), 1.45)), .035, .16 + .04 * (i % 2), ("brownglass", "oxywhite")[i % 3 == 1])
        box(F, (-w / 2, .5, 1.42), (w / 2, .78, 1.45), MATS["htrim"]), HK.plate(F, 0, "ho_rx", 1.1), text(F @ T((0, -.31, 1.0)), "TAKE A NUMBER", .05, MATS["oldbrass"], depth=.001)
        lamp("POINT", F @ Vector((.4, .9, 2.0)), 34, CREAM, .1), papers(*(lambda p: (p.x, -p.y))((F @ T((.1, -.16, 0))).translation), 1.093, 4, .22)
    N_ = [(n(-21.0), .82, 2.77, dn("ho_linen")), (n(-19.25), 1.6, 2.82, dd("ho_ward1", ajar=(68, 14), back="htile")), (n(-17.5), .82, 2.77, dn("ho_linen", ajar=34)), (n(-14.1), .95, 2.77, dn("ho_nurse", glass=True, lit=None)),
          (n(-8.2), .95, 2.77, dn("ho_out")), (n(-2.75), 1.25, 2.85, HK.liftdoor), (n(0), 1.5, 2.82, dd("ho_out")), (n(7.4), .95, 2.77, dn("ho_out")), (n(14.1), .95, 2.77, dn("ho_rec", side=-1)), (n(17.5), .82, 2.77, dn("ho_linen")), (n(19.25), 1.6, 2.82, dd("ho_wait", ajar=(10, 30), back="htile")), (n(21.0), .82, 2.77, dn("ho_linen", side=-1))]
    S_ = [(s(-22.3), .8, 2.77, dn("ho_wc")), (s(-19.9), .85, 2.77, dn("ho_bath", side=-1)), (s(-16.0), .95, 2.77, dn("ho_staff")), (s(-12.6), 4.6, 3.2, stairbay()), (s(-9.45), .8, 2.77, dn("ho_bath")), (s(-7.6), .95, 2.77, dn("ho_chap")), (s(-3.0), .85, 2.77, dn(None, number="12", side=-1)), (s(0), 1.9, 3.0, foyer),
          (s(2.7), .85, 2.77, dn(None, number="14")), (s(4.95), 1.5, 2.55, hatch), (s(7.45), .95, 2.77, dn("ho_staff", side=-1)), (s(9.45), .8, 2.77, dn("ho_bath")), (s(12.6), 4.6, 3.2, stairbay(True)), (s(16.0), .85, 2.77, dn("ho_utility", ajar=22)), (s(19.9), .85, 2.77, dn("ho_bath")), (s(22.3), .8, 2.77, dn("ho_wc", side=-1))]
    Fs = HK.shell(x0, z0, x1, z1, HG, dict(N=N_, S=S_, W=[(1.2, 1.6, 2.82, dd("ho_amb", dark=False))], E=[(1.2, 1.6, 2.82, dd(None, chained=True))]))
    N, S, W, E = (Fs[k] for k in "NSWE")
    for x, a in ((-14.95, 1), (-10.28, -1), (10.28, 1), (14.95, -1)):
        HK.portal(x, z0, z1, HG, 1.75, (86, 81 if x > 0 else 85), a)
    for x in (-19.2, -5.2, 0.0, 5.2, 19.2):
        HK.beam(x - 1.7, z0, x - 1.7, z1, HG, .22, .26)
    # inlaid way lines: red to emergency, green to the dispensary, blue to the outpatients
    HK.linesfloor(-22.8, 22.9, .30)
    # services under the ceiling
    HK.pipes(N, .1, 46.7, 3.24), HK.pipes(S, .1, 8.3, 3.22, ((0, .045, "iron"), (.14, .03, "hplaster"))), HK.pipes(S, 13.4, 33.3, 3.22, ((0, .045, "iron"), (.14, .03, "hplaster"))), HK.pipes(S, 38.6, 46.7, 3.22, ((0, .045, "iron"), (.14, .03, "hplaster")))
    # globes: every 3.6 m, few still burn
    for i, (x, e) in enumerate(((-21.3, .45), (-17.6, 1), (-12.6, 0), (-8.6, 0), (-5.0, 1), (-1.3, 0), (2.2, 0), (5.9, .8), (9.2, 0), (12.6, 0), (17.0, 0), (20.9, .7))):
        HK.globe(x, 0, HG, e, .92, 210, broken=i in (2, 5, 10))
    HK.patch(-15.9, .25, HG, .38, 2), HK.patch(1.0, -.2, HG, .42, 5), HK.patch(10.0 - .9, .3, HG, .3, 1), HK.patch(15.9, 0, HG, .5, 4)
    for x in (-19.2, -12.6, -6.5, -.5, 5.5, 12.6, 19.2):                    # what little the walls throw back
        L("AREA", x, 3.05, 0, 17, GREEN, 2.0, (x, 0, 0))
    # headlamps of the ambulance through the west doors
    box(W, (-2, 3.0, -1), (4.4, 3.1, 4.5), MATS["nightsky"]), lamp("SPOT", W @ Vector((1.0, 2.6, 1.7)), 420, CREAM, .12, aim=W @ Vector((1.5, -5.5, .2)), angle=46, blend=.5), LK.beam(W @ Vector((1.0, .3, 1.75)), W @ Vector((1.4, -5.2, .1)), .45, .95, CREAM, .035)

    # ---- west part, in front of the emergency ward
    HK.firehose(N, n(-22.55)), put("korean_fire_extinguisher_01", on(N, n(-21.75), .12, .35)), HK.poster(N, n(-21.85), 2.05, "bwx_ho_fire", .56, 1), HK.clock(N, n(-18.3), 2.45), HK.poster(N, n(-16.6), 1.98, "bwx_ho_vacc", .42, -1)
    HK.gurney(on(N, n(-16.2), .40, 0, 88), up=28), HK.ivhook(N, n(-16.9), 1.98), HK.oxygen(-15.3, -.92, 0, 1), HK.hamper(at(-22.9, -.72, 0, 12))
    HK.gurney(on(S, s(-21.1), .42, 0, 92), used=False), HK.ivhook(S, s(-21.2), 1.98), HK.poster(S, s(-21.1), 2.12, "bwx_ho_hands", .42, 0), HK.basin(S, s(-18.6)), HK.chartcart(on(S, s(-17.4), .30, 0, 184)), HK.poster(S, s(-17.4), 2.05, "bwx_ho_quiet", .42, 2), put("metal_trash_can", on(S, s(-19.25), .25), s=.8), I.radiator(on(S, s(-15.25)), .5)
    A.garment(-20.2, .55, "linen", 40, .0, 1.2), A.trace(-19.0, .1, "drag0", .8, 86, length=3.2), A.trace(-17.2, -.1, "steps", .5, 92), A.mark(N @ T((n(-19.9) - .45, -.012, 1.25)), "hands", .55, 5), papers(-17.6, .4, 0, 4, .35, ("doc0", "doc2")), HK.tools(at(-20.6, -.2), 3)
    HK.hang(-16.0, 0, "bwx_ho_hang", HG)
    L("SPOT", -19.6, 2.5, -2.3, 70, GREEN, .2, (-19.0, .1, .5), angle=70, blend=.8)
    # ---- west stairwell
    HK.notice(N, n(-12.3), 1.95, 4), HK.bench(on(N, n(-12.3), .10), 1.8), put("wicker_basket_01", at(-11.1, -.85), s=.9) if False else None, A.garment(-12.7, -.75, "clothB", 20, .47, 1.1), put("plastic_thermos", at(-11.75, -.8, .46)), HK.poster(N, n(-10.75), 2.0, "bwx_h_nora", .5, -2, False), quad(N @ T((n(-13.25), -.03, 1.95)), .62, .28, "bwx_h_dirs"), A.shoe(-12.0, .2), A.shoe(-11.8, .35, side=True)
    # ---- middle: chapel, elevator, main entrance
    HK.bench(on(N, n(-6.3), .10), 1.9), HK.bench(on(N, n(-4.45), .10), 1.5), HK.poster(N, n(-6.9), 2.0, "bwx_h_water", .46, 1), HK.poster(N, n(-5.6), 2.05, "bwx_ho_vacc", .42, 0), HK.poster(N, n(-4.5), 2.0, "bw_citymap", .6, -1), HK.fountain(N, n(-9.55)), A.luggage(-6.9, -.55, 15, 3), A.garment(-4.6, -.8, "clothA", 15, .47, 1.2)
    I.radiator(on(S, s(-6.2)), 1.0), HK.poster(S, s(-6.2), 1.98, "bwx_ho_quiet", .44, 1), HK.gurney(on(S, s(-4.7), .42, 0, 90), sheet="linen"), A.corpse("supine_patient", -4.75, .80, 90, y=.86), HK.ivhook(S, s(-5.4), 2.0), HK.poster(S, s(-4.3), 2.15, "bwx_ho_tags", .26, -4, False), HK.basin(S, s(-1.75), mirror=True)
    put("wheelchair_01", at(-3.75, .55, 0, -125)), A.trace(-2.7, -.6, "drag1", .8, 10, length=1.5), A.mark(N @ T((n(-2.75), -.02, 1.35)), "handdrag", .38, 6), HK.firehose(N, n(-1.45)), papers(-1.2, .3, 0, 4, .4, ("doc1", "doc3")), HK.clock(S, s(-1.75), 2.6)
    # ---- dispensary window with its queue
    for x, z in ((3.7, .35), (5.0, .22), (6.2, .35)):                      # brass posts and a rope
        M = at(x, z)
        cylinder(M, .14, .03, MATS["oldbrass"], n=28), cylinder(M @ T((0, 0, .03)), .017, .9, MATS["oldbrass"], n=14), cylinder(M @ T((0, 0, .93)), .035, .03, MATS["oldbrass"], n=18)
    tube([at(3.7, .35, .90).translation, at(5.0, .22, .90).translation], .016, MATS["clothA"], .16), tube([at(5.0, .22, .90).translation, at(6.2, .35, .90).translation], .016, MATS["clothA"], .22)
    HK.bench(on(N, n(2.6), .10), 1.9), HK.bench(on(N, n(5.0), .10), 1.9), HK.poster(N, n(2.2), 2.0, "bwx_h_water", .46, -2), HK.notice(N, n(4.0), 1.95, 3, .9, .7, ("lower_missing0", "lower_missing2", "doc0")), HK.poster(N, n(5.6), 2.0, "bwx_ho_hands", .42, 1), A.corpse("sit_man", 5.35, -.50, 180, pool=.7) if False else A.corpse("chair_woman", 5.5, -.90, 180, y=.0), A.luggage(3.4, -.5, 60, 4), A.garment(2.3, -.75, "clothD", 0, .47, 1.1)
    HK.basin(S, s(6.35), mirror=False), put("vintage_crutches_01", on(N, n(6.4), .12) @ RX(-10)), [A.shoe(rnd.uniform(3.2, 6.6), rnd.uniform(-.3, .3), side=rnd.random() < .6) for _ in range(4)], HK.poster(S, s(8.4), 1.95, "bwx_ho_fire", .5, 0), HK.trolley(on(S, s(8.45), .30, 0, 180)), HK.oxygen(9.0, -.92, 0, 2), I.radiator(on(N, n(8.5)), .5), HK.poster(N, n(8.7), 2.0, "bwx_h_nora", .5, 0, False)
    HK.hang(-4.1, 0, "bwx_ho_hang", HG), HK.hang(8.9, 0, "bwx_ho_hang2", HG)
    # ---- east stairwell: dust, a caged work lamp left burning on the floor
    HK.notice(N, n(12.0), 1.95, 4, 1.2, .8, ("doc2", "bwx_ho_roster", "newspaper", "doc3")), put("wheelchair_01", at(11.0, -.72, 0, 20)), A.drop("metal_stool_01", 12.9, -.5, 30, (90, 0), s=.8), HK.hamper(at(13.05, -.80, 0, 5), True)
    A.rubble(12.4, .85, .7, 1.0, mat="hplaster"), A.rubble(11.3, .6, .4, .5, mat="hceil", wood=False)
    # ---- east part: the dead of ward 1 wait in front of the waiting hall
    for i, (x, a) in enumerate(((16.2, 88), (17.9, 93))):
        HK.gurney(on(N, n(x if i else 16.2), .42, 0, a), used=False), A.body_bag(x, z0 + .42, 90 + (a - 90), .84)
    for i, x in enumerate((17.8, 21.2)):
        A.body_bag(x, .80 + .03 * i, 88 + i * 5)
    HK.basin(S, s(18.4)) if False else HK.poster(S, s(18.0), 2.0, "bwx_ho_vacc", .42, -3), HK.ivhook(S, s(18.9), 1.98), HK.chartcart(on(S, s(21.0), 9)) if False else None, I.radiator(on(S, s(17.6)), .01) if False else None, HK.poster(S, s(21.1), 2.05, "bwx_ho_roster", .42, 2, False), HK.poster(N, n(22.5), 2.0, "bwx_ho_quiet", .44, 1), HK.basin(N, n(22.4), mirror=False), HK.oxygen(15.35, .85, 0, 2), HK.trolley(at(23.0, .85, 0, 80), blood=True)
    A.candles(20.0, -.95 + .05, 5, .12, .0, .6, 5), HK.clock(N, n(18.2), 2.55, 11, 38), A.mark(E @ T((1.2, -.06, 1.5)), "w_dontopen", 1.3, 2), A.trace(19.3, 0, "drag0", .8, 95, length=3.4), A.trace(21.8, .1, "steps", .5, 80)
    L("SPOT", 19.6, 2.55, -2.4, 90, CREAM, .2, (19.3, .1, .6), angle=66, blend=.8), HK.planks_e(E) if hasattr(HK, "planks_e") else A.planks(E @ T((1.2, -.10, 0)), 1.9, 2.5, 4, "floorwood")


# ---------------------------------------------------------------- emergency ward
def bay(F, x, no, head=True):
    """Fittings over a bed: oxygen and suction outlets, sphygmomanometer, reading lamp, number."""
    box(F, (x - .60, -.05, 1.60), (x + .60, 0, 1.74), MATS["hsteel"], .008)
    for i, m in enumerate(("oxygreen", "oxywhite", "bakelite")):
        cylinder(F @ T((x - .42 + i * .16, -.05, 1.67)) @ RX(90), .030, .03, MATS[m], n=18), cylinder(F @ T((x - .42 + i * .16, -.08, 1.67)) @ RX(90), .014, .03, MATS["chrome"], n=12)
    tube([F @ Vector(p) for p in ((x - .42, -.10, 1.67), (x - .46, -.16, 1.4), (x - .36, -.2, 1.15), (x - .3, -.35, .95))], .006, MATS["hrubber"])
    lathe_ = HK.lathe(F @ T((x - .26, -.09, 1.52)), [(0, -.13), (.045, -.13), (.05, .0), (.02, .02), (0, .02)], MATS["dirtyglass"], 20)
    box(F, (x + .10, -.09, 1.62), (x + .30, -.05, 1.86), MATS["henamel"], .01), quad(F @ T((x + .20, -.092, 1.76)), .14, .14, "clockface"), quad(F @ T((x + .50, -.03, 1.92)), .22, .22, f"bwx_ho_bay{no}")


def room_hospital():
    x0, z0, x1, z1 = -23.37, -19.67, -15.17, -2.63
    H, D = HG, HK.door
    wn = lambda **k: (lambda F, w, h: HK.window(F, w, h, **k))

    def vest(F, w, h):                                                      # between the linen closets
        HK.jamb(F, w, h, c=.14)
        for q in (-1, 1):
            G = F @ T((q * w / 2, 0 if q < 0 else 1.3, 0)) @ RZ(90 if q < 0 else -90)
            K.slab(G, 1.3, H, "htile", "hplaster", 1.52, base=None), box(G, (0, -.03, 1.50), (1.3, 0, 1.565), MATS["htile"], .01)
        box(F, (-w / 2, 0, -.05), (w / 2, 1.4, 0), MATS["hterrazzo"]), box(F, (-w / 2, 0, h), (w / 2, 1.4, h + .1), MATS["hceil"])
        G = F @ T((0, 1.25, 0))
        HK.double(G, 1.6, 2.72, None, (12, 60), False, True, "htile"), HK.plate(F, 0, "ho_resus", 1.0) if False else None
        lamp("SPOT", G @ Vector((-.4, 1.2, 2.5)), 120, CREAM, .15, aim=F @ Vector((.2, -1.6, .2)), angle=60, blend=.7)
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(
        W=[(w(z), 1.12, 3.35, wn(**k)) for z, k in ((-17.5, dict(boards=4, night=30, rad=False)), (-14.0, dict(blind=1.1)), (-10.5, dict(blind=.5, boards=2)), (-7.0, dict(blind=1.7)), (-3.7, dict(boards=5, night=20)))],
        E=[(e(-17.5), 1.12, 3.35, wn(boards=3)), (e(-14.0), 1.12, 3.35, wn(blind=.8)), (e(-10.5), 1.12, 3.35, wn(blind=1.5)), (e(-6.25), .95, 2.77, lambda F, a, b: D(F, a, b, "ho_nurse", glass=True))],
        N=[(n(-21.4), 1.12, 3.35, wn(broken=True, boards=3, night=60)), (n(-19.2), 1.5, 2.82, lambda F, a, b: HK.double(F, a, b, None, chained=True)), (n(-17.0), 1.12, 3.35, wn(boards=2, night=60))],
        S=[(s(-19.25), 1.9, 2.95, vest)]), floor="hhex")
    N, S, W, E = (Fs[k] for k in "NSWE")
    for z in (-15.75, -12.25, -8.75, -5.25):
        HK.beam(x0, z, x1, z, H, .24, .28)
    HK.pipes(W, .1, 16.9, 3.45, ((0, .045, "iron"), (.11, .03, "hplaster")), -.12), HK.pipes(E, .1, 16.9, 3.45, ((0, .045, "iron"), (.11, .025, "copper")), -.12)
    HK.linesfloor(x0 + 9, x0 + 9.01) if False else [box(at(0, 0), (x - .03, 3.0, .001), (x + .03, 19.0, .0042), MATS["lineR"]) for x in (-20.75, -17.85)]
    A.planks(N @ T((n(-19.2), -.11, 0)), 1.9, 2.3, 4, "floorwood")
    # five cubicles
    from kit import cylinder as cy
    for i, z in enumerate((-14.0, -10.5, -7.0)):
        bay(W, w(z) + .95 if False else w(z), i + 1) if False else bay(W, w(z) + 1.2, i + 1)
        M = at(x0 + 1.18, z + .15, 0, 90)
        A.hospital_bed(M, "linen", bare=i == 1), HK.monitor(at(x0 + .55, z + 1.12, 0, 60), i == 0), put("painted_wooden_nightstand", (x0 + .32, z - .95, 0, 90), s=.8)
        q = (x0 + .32, z - .95)
        HK.kidney(at(q[0], q[1] + .08, .56, 20)), HK.bottle(at(q[0] - .1, q[1] - .12, .56), .03, .16), cylinder(at(q[0] + .10, q[1] - .1, .56), .03, .10, MATS["pane"], n=16)
    for i, z in enumerate((-14.0, -10.5)):
        bay(E, e(z) + 1.2, i + 4), A.hospital_bed(at(x1 - 1.18, z + .15, 0, -90), "linen"), HK.monitor(at(x1 - .5, z - 1.1, 0, -60), False), HK.trolley(at(x1 - .42, z + 1.25, 0, -90))
    for z, a, b in ((-15.75, 0, .55), (-12.25, .1, .95), (-8.75, 0, .6), (-5.35, .3, 1)):
        A.curtain_rail(x0 + .05, z, -20.95, z, 2.25, "linen", (a, b))
    for z, a, b in ((-15.75, 0, .8), (-12.25, 0, .5), (-8.75, .05, 1)):
        A.curtain_rail(x1 - .05, z, -17.65, z, 2.25, "linen", (a, b))
    for x, z, a, b in ((-20.95, -14.0, .0, .28), (-20.95, -10.5, .55, 1), (-20.95, -7.0, .72, 1), (-17.65, -14.0, .66, 1), (-17.65, -10.5, 0, .35)):
        A.curtain_rail(x, z - 1.72, x, z + 1.72, 2.25, "linen", (a, b))
        [tube([at(x, z + q, 2.25).translation, at(x, z + q, H).translation], .006, MATS["chrome"]) for q in (-1.72, 0, 1.72)]
    # bed 1: still strapped in; 2: stripped, wrist band left on the slats; 3: blue tag, taken away; 4: bitten nurse; 5: empty and turned over
    A.corpse("supine_patient", x0 + 1.18, -13.85, 90, y=.60), A.iv_stand(x0 + 1.7, -14.75, 20), [tube([at(x0 + 1.18 + q, -14.36, .60).translation, at(x0 + 1.18 + q, -14.18, .86).translation, at(x0 + 1.18 + q, -13.55, .86).translation, at(x0 + 1.18 + q, -13.34, .60).translation], .015, MATS["clothC"]) for q in (-.3, .35)]
    A.mark(W @ T((w(-12.75), -.02, 1.75)), "tally", .55, 3), A.garment(x0 + 1.5, -9.4, "linen", 20, .0, 1.4), tube([at(x0 + .9 + .035 * math.cos(a), -10.4 + .035 * math.sin(a), .49).translation for a in range(7)], .006, MATS["bandblue"]), A.iv_stand(x0 + 2.0, -11.6, -40, True)
    A.picture(W @ T((w(-5.9), -.03, 1.35)), "bwx_ho_tags", .24, 4), box(at(x0 + 2.24, -6.85, .72, 90), (-.16, -.02, 0), (.16, 0, .22), MATS["bandblue"], .004), put("wheelchair_01", at(-20.6, -5.95, 0, 150))
    A.corpse("supine_nurse" if False else "supine_woman", x1 - 1.18, -13.85, -90, y=.60), A.mark(E @ T((e(-13.4), -.02, 1.2)), "spatter1", .7), A.trace(-17.9, -13.2, "drag1", .8, 60, length=2.4)
    A.garment(x1 - 1.3, -10.2, "linen", 60, .52, 1.4), A.iv_stand(x1 - 2.0, -9.6, 40)
    # resuscitation: table under the operating lamp, everything pulled up to it
    R = at(-18.25, -17.95)
    HK.gurney(R @ RZ(8), used=False), HK.oplamp(-18.9, -17.1, H, 520, (.65, -.8), HK.GLOBE, 2.2), HK.trolley(at(-17.35, -18.6, 0, -75)), HK.trolley(at(-19.35, -18.75, 0, 40)), HK.monitor(at(-17.6, -17.15, 0, -50)), HK.oxygen(-17.0, -19.3, 0, 2), A.iv_stand(-19.15, -17.3, 10), HK.kidney(at(-18.25, -18.0, .835, 40)), A.garment(-18.3, -17.5, "linen", 10, .80, 1.1)
    P = at(-16.05, -18.9, 0, -35)                                          # ventilator with bellows, defibrillator on top
    HK.castors(P, (-.24, .24), (-.2, .2)), box(P, (-.28, -.24, .12), (.28, .24, .95), MATS["henamel"], .02), box(P, (-.22, -.25, .55), (.22, -.24, .88), MATS["hsteel"], .006), [cy(P @ T((-.13 + i * .13, -.25, .78)) @ RX(90), .042, .012, MATS["black"], n=22) for i in range(3)], [cy(P @ T((-.15 + i * .1, -.25, .63)) @ RX(90), .016, .03, MATS["bakelite"], n=14) for i in range(4)]
    cy(P @ T((.1, .02, .96)), .11, .34, MATS["pane"], n=26), [HK.lathe(P @ T((.1, .02, .98 + i * .045)), [(.06, 0), (.09, .022), (.06, .045)], MATS["hrubber"], 22) for i in range(6)], tube([P @ Vector(p) for p in ((-.1, -.1, .96), (-.2, -.3, 1.25), (-.5, -.6, 1.2), (-.9, -.75, 1.0))], .018, MATS["hrubber"])
    A.trace(-18.6, -16.7, "drag0", .8, 10, length=2.6), flat(-18.2, -17.4, .006, 1.3, 1.0, "blood"), HK.tools(at(-18.8, -16.95), 4), [A.garment(-19.1 + i * .5, -16.8 + .3 * (i % 2), "linen", 60 * i, 0, .55) for i in range(3)]
    Lb = N @ T((n(-18.2) - .0, 0, 1.55))                                   # light box with chest plates between door and window
    HK.plate(N, n(-19.2), "ho_resus", 1.15, 3.12)
    HK.cabinet(on(W, w(-19.0), .02), 1.0, 1.95, .42, .8), HK.oxygen(-22.9, -16.35, 90, 1), HK.screenfold(-22.6, -16.75, -15, 2)
    # stores and scrub sink along the nurses' wall
    HK.cabinet(on(E, e(-8.0), .02), 1.0, 1.95, .42, .55, broken=True), HK.bottle(at(x1 - .7, -7.7, .0), .03, .14), HK.basin(E, e(-5.0)), HK.poster(E, e(-4.2), 1.95, "bwx_ho_hands", .42, 1), HK.hamper(at(-15.55, -4.0, 0, 10)), I.glass_bits(-15.9, -7.9, 40, .3) if hasattr(I, "glass_bits") else A.glass_bits(-15.95, -7.9, 40, .3)
    # Jason's place under the list of names: blanket against the wall, dressings, the floor beside it free
    B = S @ T((s(-16.75), -.02, 2.0))
    box(B, (-.98, -.03, -.62), (.98, .0, .62), MATS["htrim"], .01), quad(B @ T((0, -.034, 0)), 1.86, 1.13, "bwx_ho_board"), box(B, (-.9, -.09, -.66), (.9, -.03, -.63), MATS["htrim"], .004)
    A.garment(-16.7, -2.95, "clothC", 10, .0, 1.5), A.mark(S @ T((s(-16.7), -.012, .85)), "handdrag", .32, 4), HK.kidney(at(-16.1, -3.0, .01, 30)), [cy(at(-16.0 + i * .09, -3.22 + .05 * i, .025, 30 * i) @ RY(90), .024, .07, MATS["linen"], n=14) for i in range(3)], HK.bottle(at(-15.85, -2.95, 0), .035, .17)
    # triage desk and its lamp
    M = at(-21.45, -4.35, 0, 200)
    h = put("metal_office_desk", M)
    I.bankers_lamp(M @ T((-.55, .12, h)) @ RZ(10)), K.screen(M @ T((.45, .12, h)) @ RZ(-14), "screen1", .32, .24, 2), put("vintage_stapler", M @ T((-.12, .22, h)), s=1), papers(-21.4, -4.35, h + .004, 6, .28, ("doc0", "doc1", "doc2")), A.picture(M @ T((.12, -.385, .5)), "sg_triage", .5, 0, 0), HK.kidney(M @ T((-.1, -.2, h)) @ RZ(50)), put("clipboard", M @ T((.12, -.12, h + .01)) @ RZ(20))
    put("metal_stool_01", (-21.7, -3.55, 0, 20), s=.9), [box(M @ T((-.32 + i * .045, -.24, h)) @ RZ(rnd.uniform(-20, 20)), (-.02, -.035, 0), (.02, .035, .003), MATS[("bandblue", "tag", "bandyel", "oxygreen")[i % 4]]) for i in range(7)]
    HK.chartcart(at(-22.75, -5.0, 0, 80)) if False else HK.chartcart(at(-20.65, -3.15, 0, 178)), HK.notice(S, s(-21.9), 2.0, 4), L("SPOT", -21.0, 2.0, -4.0, 46, CREAM, .06, (-21.5, .7, -4.6), angle=95, blend=.8)
    # bags on the floor of the aisle's end
    A.body_bag(-16.0, -12.35 + .2, 86) if False else None, A.body_bag(-18.45, -9.3, 4), A.body_bag(-17.95 - .02, -11.7, 8) if False else None
    A.corpse("sit_medic", -20.85, -16.0, 120, pool=.9), A.trace(-19.4, -9.6, "steps", .5, 12), A.trace(-19.8, -6.0, "steps", .5, 170), papers(-19.6, -7.6, 0, 5, .7, ("doc0", "doc2")), flat(-17.0, -9.7, .004, 1.6, 1.1, "puddle")
    # what was pushed through the aisle and left there
    HK.gurney(at(-19.95, -12.35, 0, 24), up=35), HK.trolley(at(-18.45, -6.55, .24, 35) @ RX(88) @ T((0, 0, -.35)), items=0), HK.kidney(at(-18.9, -7.3, .01, 70)), HK.tools(at(-19.0, -7.1), 6, .5, .4), [HK.bottle(at(-18.75 + i * .19, -7.55 + .13 * (i % 2), .03, 60 * i) @ RX(90), .028, .15) for i in range(3)]
    K.seats(on(S, s(-15.75) if False else s(-17.9), .32, 0, 0), 1) if False else put("metal_stool_02", (-17.55, -9.35, 0, 40), s=.9), A.drop("metal_stool_01", -20.3, -9.0, 20, (90, 0), s=.8), [A.shoe(rnd.uniform(-20, -18), rnd.uniform(-14.5, -5), side=rnd.random() < .6) for _ in range(5)], A.garment(-19.0, -10.4, "linen", 70, .0, 1.3), HK.chartcart(at(-18.2, -15.35, 0, 95))
    HK.patch(-17.2, -9.9, H, .55, 3), A.rubble(-17.3, -9.9, .4, .45, mat="hceil", wood=False), HK.hang(-19.25, -5.5, "bwx_ho_hang", H, 1.2, 0, 2.7) if False else None
    for z, k in ((-4.0, 0), (-7.0, .55), (-10.5, 0), (-14.0, 0)):
        HK.globe(-19.3, z, H, k, .95, 200, broken=z == -10.5)
    for z in (-5.5, -12.0, -17.5):
        L("AREA", -19.3, 3.0, z, 34, GREEN, 3.2, (-19.3, 0, z))
    L("POINT", x0 + .8, 1.5, -12.9, 10, (.45, 1, .6), .1)


CAMS = dict(
    h_corr=[((-23.05, 1.25, .80), (-17.4, 1.15, -.35), 32), ((-15.35, 2.35, .55), (-19.8, .75, -.25), 34), ((-10.45, 1.45, -.92), (-13.4, 1.20, 1.1), 32), ((-9.0, 1.60, .80), (-4.2, 1.0, -.30), 35), ((3.2, .95, -.80), (-1.9, 1.25, .35), 34), ((1.3, 2.35, -.85), (5.7, .95, .40), 35), ((10.5, 1.55, -.95), (13.2, .95, 1.2), 32), ((16.6, 1.20, .60), (20.4, 1.10, -.45), 32), ((23.0, 2.35, .30), (17.8, .75, -.25), 34)],
    hospital=[((-18.65, 1.55, -1.75), (-20.2, 1.10, -7.6), 32), ((-15.6, 1.35, -5.9), (-20.7, .95, -4.1), 32), ((-20.45, 2.45, -3.2), (-17.2, .70, -8.2), 33), ((-17.95, .85, -8.95), (-20.9, 1.15, -14.4), 34), ((-20.7, 1.30, -11.6), (-17.8, 1.05, -17.9), 34), ((-22.9, 2.30, -15.95), (-18.1, .90, -18.2), 34), ((-17.9, 2.45, -16.1), (-20.7, .75, -10.9), 33), ((-20.55, 1.45, -8.1), (-16.9, 1.10, -2.9), 33)])
