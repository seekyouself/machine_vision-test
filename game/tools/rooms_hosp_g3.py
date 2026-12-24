"""City hospital, second floor: ward corridor, west ward, pharmacy, the dining room divided into compounding room and laboratory, the X-ray rooms (sheet 9 of HABS NY-6086-G)."""
import math

import aftermath as A
import interiors as I
import rooms_bw_hosp as H0
import rooms_bw_look as LK
import rooms_deep as RD
import rooms_hosp_g as G1
import rooms_hosp_g2 as G2
import rooms_hosp_kit as HK
import sets as K
from interiors import RX, RY, at, flat, lathe, papers, put, quad, tube
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, rnd, text
from mathutils import Vector
from rooms_bw_city import art

L, H2, on, dn, dd, wn, fill = LK.L, 3.60, G1.on, G2.dn, G2.dd, G2.wn, G2.fill
GREEN, CREAM, GLOBE, NIGHT, RED = HK.GREEN, HK.CREAM, HK.GLOBE, HK.NIGHT, (1, .10, .06)


def prints():
    def shadows(im, d):
        for x, y, s, a in ((90, 60, 1.0, 0), (215, 90, .92, 4), (300, 30, 1.08, -3), (430, 75, .97, 2), (530, 50, 1.02, -5), (160, 120, .85, 3)):
            c = "#14140c"
            d.ellipse((x - 24 * s + a, y, x + 24 * s + a, y + 62 * s), fill=c), d.polygon([(x - 62 * s, y + 118 * s), (x - 20 * s, y + 66 * s), (x + 20 * s, y + 66 * s), (x + 62 * s, y + 112 * s), (x + 56 * s, y + 420), (x - 58 * s, y + 420)], fill=c)
        from PIL import ImageFilter
        im.paste(im.filter(ImageFilter.GaussianBlur(9)))
    art("ho_shadows", shadows, (620, 460), "#c9b67e", rough=.9, emit=.75, dirt=.1)
    art("ho_menu", HK.lines((200, 50, "FRIDAY", "sans", 44, "#1d3b3a"), (200, 150, "broth\nbread\ntap water\n(two glasses)", "type", 34, "#333333"), (200, 330, "nil by mouth: 301", "type", 26, "#8c1712")), (400, 400), "#ddd9c4", rough=.8, dirt=.3)


# ---------------------------------------------------------------- ward corridor
def room_h_corr2():
    prints()
    x0, z0, x1, z1 = -23.4, -1.2, 23.4, 1.2
    H = H2
    n, s = (lambda x: x - x0), (lambda x: x1 - x)
    def sealed(F, w, h):                                                    # east ward: chained, light and shapes behind the glass
        HK.double(F, w, h, "ho_ward3", (0, 0), True, False), quad(F @ T((0, .9, 1.55)), 2.6, 2.6, "bwx_ho_shadows"), lamp("AREA", F @ Vector((0, .7, 2.2)), 26, CREAM, .8, aim=F @ Vector((0, -1.5, .4)))
        A.planks(F @ T((0, -.10, 0)), w + .3, 1.0, 1, "floorwood")
    N_ = [(n(-21.0), .82, 2.77, dn("ho_linen")), (n(-19.2), 1.6, 2.82, dd("ho_ward2", ajar=(20, 64), back="htile")), (n(-17.5), .82, 2.77, dn("ho_linen", side=-1)), (n(-14.1), .95, 2.77, dn("ho_pharm", glass=True)), (n(-8.35), .95, 2.77, dn("ho_comp")), (n(-2.75), 1.25, 2.85, lambda F, w, h: HK.liftdoor(F, w, h, "2")),
          (n(0), .95, 2.77, dn("ho_lab", glass=True)), (n(8.1), .95, 2.77, dn("ho_lab", glass=True, side=-1)), (n(14.1), .95, 2.77, dn("ho_staff")), (n(17.5), .82, 2.77, dn("ho_linen", ajar=28)), (n(19.2), 1.6, 2.82, sealed), (n(21.0), .82, 2.77, dn("ho_linen", side=-1))]
    S_ = [(s(-22.3), .8, 2.77, dn("ho_wc")), (s(-19.9), .85, 2.77, dn("ho_bath", side=-1)), (s(-16.0), .95, 2.77, dn("ho_utility")), (s(-12.6), 4.6, 3.1, G1.stairbay()), (s(-9.45), .8, 2.77, dn("ho_bath")), (s(-7.55), .95, 2.77, dn("ho_xray")), (s(-2.6), .85, 2.77, dn(None, number="21", side=-1)), (s(1.0), .85, 2.77, dn(None, number="22")),
          (s(7.65), .95, 2.77, dn("ho_xray", side=-1)), (s(9.45), .8, 2.77, dn("ho_bath")), (s(12.6), 4.6, 3.1, G1.stairbay(True)), (s(16.0), .85, 2.77, dn("ho_staff")), (s(19.9), .85, 2.77, dn("ho_bath", ajar=20)), (s(22.3), .8, 2.77, dn("ho_wc", side=-1))]
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=N_, S=S_, W=[(1.2, 1.12, 3.2, wn(blind=1.0, night=120))], E=[(1.2, 1.6, 2.82, dd(None, chained=True))]))
    N, S, W, E = (Fs[k] for k in "NSWE")
    for x, a in ((-14.95, 1), (-10.28, -1), (10.28, 1), (14.95, -1)):
        HK.portal(x, z0, z1, H, 1.75, (84, 86), a)
    for x in (-20.9, -6.9, -1.7, 3.5, 17.5):
        HK.beam(x, z0, x, z1, H, .22, .26)
    HK.linesfloor(-22.8, 22.9, .30, ("lineG", "lineB")), HK.pipes(N, .1, 46.7, 3.14)
    for a, b in ((.1, 8.3), (13.4, 33.3), (38.6, 46.7)):
        HK.pipes(S, a, b, 3.12, ((0, .045, "iron"), (.14, .03, "hplaster")))
    for i, (x, e) in enumerate(((-21.6, 0), (-18.0, .8), (-12.6, 0), (-8.6, .7), (-4.6, 0), (-.5, 0), (3.4, 1), (6.8, 0), (9.2, 0), (12.6, 0), (17.4, 0), (21.2, 0))):
        HK.globe(x, 0, H, e, .9, 200, broken=i in (0, 5, 8))
    for x in (-19.2, -12.6, -6.5, -.5, 5.5, 12.6, 19.2):
        L("AREA", x, 2.95, 0, 17, GREEN, 2.0, (x, 0, 0))
    HK.patch(-6.0, .2, H, .4, 2), HK.patch(5.0, -.3, H, .35, 5), HK.patch(16.2, .2, H, .45, 8)
    # west: beds pushed out of the full ward, supper trolley of Friday
    A.hospital_bed(on(S, s(-21.1), .50, 0, 90) @ T((0, 0, 0))), HK.ivhook(S, s(-21.0), 1.95), HK.ivhook(S, s(-21.8), 1.95), HK.poster(S, s(-18.6), 2.0, "bwx_ho_quiet", .44, 1), HK.chartcart(on(S, s(-18.4), .30, 0, 180)), A.garment(-20.6, .3, "linen", 40, 0, 1.2)
    M = on(N, n(-16.3), .36, 0, 4)                                          # supper trolley
    HK.castors(M, (-.5, .5), (-.22, .22), .06), [box(M, (-.56, -.27, z), (.56, .27, z + .02), MATS["hsteel"], .004) for z in (.18, .55, .92)], [tube([M @ Vector((x, y, .1)), M @ Vector((x, y, 1.02))], .013, MATS["hsteel"]) for x in (-.55, .55) for y in (-.26, .26)]
    for i in range(12):
        g = M @ T((-.42 + (i % 4) * .28, -.10 + .14 * ((i // 4) % 2), (.94, .57, .20)[i // 4 if i < 12 else 0]))
        lathe(g, [(0, 0), (.06, 0), (.10, .02), (.095, .022), (.055, .008), (0, .008)] if i % 3 else [(0, 0), (.045, 0), (.05, .09), (.045, .09), (.04, .01), (0, .01)], MATS["porcelain"], 22)
    HK.poster(N, n(-16.4), 2.0, "bwx_ho_menu", .36, 2, False), HK.clock(N, n(-22.4), 2.45, 11, 38), HK.firehose(N, n(-22.4), 1.05), HK.oxygen(-15.35, .9, 0, 1), HK.hang(-15.9, 0, "bwx_ho_hang", H, 1.15, 90, 2.52), A.trace(-19.0, .1, "steps", .5, 92), A.trace(-17.2, .1, "drag1", .8, 86, length=2.4)
    HK.notice(N, n(-12.2), 1.95, 4), HK.bench(on(N, n(-12.2), .1), 1.8), quad(N @ T((n(-10.75), -.03, 2.0)), .5, .5, "bwx_h_stairs"), put("potted_plant_02", at(-13.1, -.85), s=.75)
    # middle: laboratory and X-ray waiting; a bed used as a barrier and climbed over
    HK.bench(on(N, n(-6.7), .1), 1.7), HK.bench(on(N, n(-5.0), .1), 1.5), HK.poster(N, n(-7.3), 1.98, "bwx_ho_hands", .42, 0), HK.poster(N, n(-6.0), 2.0, "bwx_ho_vacc", .42, 1), HK.poster(N, n(-4.6), 2.0, "bwx_h_nora", .5, -2, False), HK.gurney(on(S, s(-5.0), .42, 0, 92), up=30), HK.ivhook(S, s(-4.4), 1.95), HK.poster(S, s(-5.6), 2.05, "bwx_ho_fire", .5, 0), I.radiator(on(S, s(-6.4)), .9), HK.basin(S, s(-3.55)), put("vintage_crutches_01", on(S, s(-6.95), .12) @ RX(-10)), A.garment(-6.5, -.8, "clothC", 10, .47, 1.2), HK.hamper(at(-1.45, -.8, 0, 9))
    HK.gurney(at(2.45, -.28, .0, 58), used=False), HK.screenfold(1.75, .55, 20, 2), HK.trolley(on(S, s(3.6), .3, 0, 182)), HK.bench(on(S, s(5.4), .1), 2.0), HK.poster(S, s(5.0), 2.0, "bwx_ho_quiet", .42, 1), HK.poster(S, s(6.0), 2.0, "bw_citymap", .6, 0), HK.cabinet(on(N, n(5.2), .0), .9, 1.9, .36, .4, broken=True), HK.fountain(N, n(3.4)), HK.notice(N, n(6.6), 1.95, 3, .9, .7), HK.oxygen(4.25, -.95, 0, 2), A.glass_bits(5.1, -.4, 60, .35), put("wheelchair_01", at(9.0, -.6, 0, 110)), HK.poster(N, n(9.35), 2.0, "bwx_ho_roster", .4, 2, False)
    A.corpse("sit_medic", .2 - 1.0, .88, 180, pool=.7), A.trace(.6, .2, "drag0", .8, 88, length=2.8), HK.hang(-4.0, 0, "bwx_ho_hang2", H, 1.15, 90, 2.52)
    HK.notice(N, n(12.2), 1.95, 4, 1.2, .8), HK.bench(on(N, n(12.0), .1), 1.7), A.garment(12.3, -.8, "linen", 10, .47, 1.2), HK.hamper(at(13.1, -.8)), A.rubble(12.4, .85, .7, .9, mat="hplaster")
    # east: in front of the sealed ward everything has been pushed against the doors
    HK.bench(at(18.75, -.62, .0, 6), 1.7), HK.bench(at(19.6, -.30, .45, 176) @ RX(-82), 1.8), A.drop("wheelchair_01", 17.6, .35, 30, (0, 82)), HK.poster(S, s(18.0), 2.0, "bwx_ho_vacc", .42, -3), HK.chartcart(on(S, s(21.1), .3, 0, 176)), HK.poster(S, s(21.1), 2.0, "bwx_ho_roster", .4, 2, False), HK.basin(N, n(22.4)), HK.trolley(at(23.0, .8, 0, 80)), A.mark(N @ T((n(16.4), -.012, 1.95)), "w_dontopen", 1.2, 3), A.candles(16.3, -.95, 6, .14, 0, .7, 6), HK.oxygen(15.4, -.9, 0, 1), A.mark(N @ T((n(20.3), -.012, 1.35)), "hands", .5, 5), A.trace(18.4, .5, "steps", .5, 90), A.trace(20.8, .3, "drag0", .8, 95, length=2.6), A.planks(E @ T((1.2, -.10, 0)), 1.9, 2.5, 3, "floorwood")


# ---------------------------------------------------------------- west ward
def nurse_station(x, z, rot=0):
    """Oak counter of the ward sister with lamp, recorder, charts."""
    M = at(x, z, 0, rot)
    box(M, (-1.0, -.34, .08), (1.0, .34, .98), MATS["htrim"], .01), box(M, (-1.06, -.40, .98), (1.06, .40, 1.02), MATS["marblewhite"], .01), box(M, (-.94, -.30, 0), (.94, .30, .09), MATS["black"])
    for i in range(4):
        box(M, (-.94 + i * .48, -.36, .20), (-.52 + i * .48, -.33, .86), MATS["htrim"], .012)
    I.bankers_lamp(M @ T((-.75, .1, 1.02)) @ RZ(12)), papers(x, z, 1.025, 5, .25, ("doc0", "doc1")), HK.kidney(M @ T((.32, -.15, 1.02)) @ RZ(30)), HK.bottle(M @ T((.52, .16, 1.02)), .03, .14), put("office_notepads", M @ T((-.3, .15, 1.02))), put("plastic_thermos", M @ T((.86, .18, 1.02)))
    return M


def room_ward():
    x0, z0, x1, z1 = -23.40, -19.67, -15.27, -2.70
    H = H2
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    def vest(F, a, h):
        HK.jamb(F, a, h, c=.14)
        for q in (-1, 1):
            K.slab(F @ T((q * a / 2, 0 if q < 0 else 1.3, 0)) @ RZ(90 if q < 0 else -90), 1.3, H, "htile", "hplaster", 1.52, base=None)
        box(F, (-a / 2, 0, -.05), (a / 2, 1.4, 0), MATS["hterrazzo"]), box(F, (-a / 2, 0, h), (a / 2, 1.4, h + .1), MATS["hceil"])
        G = F @ T((0, 1.25, 0))
        HK.double(G, 1.6, 2.72, None, (60, 14), False, True, "htile"), lamp("SPOT", G @ Vector((.4, 1.2, 2.5)), 90, CREAM, .15, aim=F @ Vector((-.2, -1.6, .2)), angle=60, blend=.7)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(
        W=[(w(z), 1.12, 3.25, wn(**k)) for z, k in ((-17.5, dict(blind=1.0)), (-14.0, dict(boards=3)), (-10.5, dict(blind=.6, night=70)), (-7.0, dict(blind=1.7)), (-3.7, dict(blind=1.1)))],
        E=[(e(-17.5), 1.12, 3.25, wn(blind=.8)), (e(-14.0), 1.12, 3.25, wn(blind=1.5)), (e(-10.5), 1.12, 3.25, wn(boards=3)), (e(-6.3), .95, 2.77, dn("ho_pharm"))],
        N=[(n(-21.4), 1.12, 3.25, wn(blind=.5, night=60)), (n(-19.25), 1.5, 2.82, dd(None, chained=True)), (n(-17.1), 1.12, 3.25, wn(broken=True, night=60))], S=[(s(-19.2), 1.9, 2.95, vest)]), floor="linobrown")
    N, S, W, E = (Fs[k] for k in "NSWE")
    for z in (-15.75, -12.25, -8.75, -5.25):
        HK.beam(x0, z, x1, z, H, .24, .28)
    # beds: heads to the long walls, one lamp still on over the blue band
    for i, z in enumerate((-16.4, -14.7, -13.0, -10.7, -9.0, -7.5)):
        M = at(x0 + 1.12, z, 0, 90)
        A.hospital_bed(M, bare=i in (1, 5)), put("painted_wooden_nightstand", (x0 + .30, z + .78, 0, 90), s=.72), [HK.bottle, HK.kidney, HK.bottle][i % 3](at(x0 + .32, z + .74, .51)), cylinder(at(x0 + .26, z + .90, .51), .03, .10, MATS["pane"], n=16)
        box(W, (w(z) - .25, -.10, 1.62), (w(z) + .25, 0, 1.68), MATS["hsteel"], .006), box(W, (w(z) - .13, -.02, 1.78), (w(z) + .13, 0, 2.02), MATS["paper"] if i % 2 else MATS["henamel"], .003), text(W @ T((w(z) + .42, -.02, 1.9)), str(i + 1), .12, MATS["ink"], depth=.001)
    for i, z in enumerate((-16.4, -14.0, -12.9 + .0, -10.6, -9.0)):
        if i == 2:
            continue
        A.hospital_bed(at(x1 - 1.12, z, 0, -90), bare=i == 3), put("painted_wooden_nightstand", (x1 - .30, z + .80, 0, -90), s=.72), HK.kidney(at(x1 - .32, z + .8, .51, 40)), box(E, (e(z) - .25, -.10, 1.62), (e(z) + .25, 0, 1.68), MATS["hsteel"], .006), text(E @ T((e(z) - .42, -.02, 1.9)), str(i + 7), .12, MATS["ink"], depth=.001)
    q = at(x0 + .95, -9.0, .64)                                             # bed 5: blue band, card TRANSFER
    tube([q @ Vector((.05 * math.cos(a * .5), .034 * math.sin(a * .5), .02)) for a in range(12)], .010, MATS["bandblue"]), box(at(x0 + 2.18, -9.0, .66, 90) @ RX(-8), (-.16, -.02, 0), (.16, 0, .24), MATS["enamel"], .004), text(at(x0 + 2.18, -9.0, .66, 90) @ RX(-8) @ T((0, -.024, .13)), "TRANSFER", .055, MATS["enamelred"], depth=.001), L("SPOT", x0 + .7, 2.6, -9.3, 130, CREAM, .06, (x0 + 1.2, .6, -9.0), angle=66, blend=.8), A.garment(x0 + 1.5, -9.1, "linen", 20, .62, 1.0)
    # bed 8: strapped in, both wrists
    A.corpse("supine_patient", x1 - 1.12, -14.0, -90, y=.60), [tube([at(x1 - 1.12 + q, -14.52, .58).translation, at(x1 - 1.12 + q, -14.32, .86).translation, at(x1 - 1.12 + q, -13.68, .86).translation, at(x1 - 1.12 + q, -13.48, .58).translation], .016, MATS["clothC"]) for q in (-.3, .4)], A.iv_stand(x1 - 1.9, -13.2, 20), HK.monitor(at(x1 - .45, -12.6, 0, -40), True)
    A.mark(W @ T((w(-15.55), -.014, 1.9)), "tally", .8, 2), A.mark(W @ T((w(-15.55), -.013, 1.35)), "tally", .6, -3)
    for z, a, b in ((-15.55, .0, .55), (-11.9, .1, .8), (-8.2, .3, 1)):
        A.curtain_rail(x0 + .05, z, x0 + 2.4, z, 2.2, "linen", (a, b)), tube([at(x0 + 2.4, z, 2.2).translation, at(x0 + 2.4, z, H).translation], .006, MATS["chrome"])
    for z, a, b in ((-15.2, 0, .9), (-11.8, 0, .4)):
        A.curtain_rail(x1 - .05, z, x1 - 2.4, z, 2.2, "linen", (a, b)), tube([at(x1 - 2.4, z, 2.2).translation, at(x1 - 2.4, z, H).translation], .006, MATS["chrome"])
    # sister's counter and recorder by the entrance; stove corner turned into a sluice
    M = nurse_station(-16.9, -4.25, 178)
    put("cassette_player", M @ T((.1, -.05, 1.02)) @ RZ(8)), put("modern_arm_chair_01", at(-16.8, -3.35, 0, 185), s=.92), HK.notice(S, s(-16.6), 1.95, 4), L("SPOT", -16.4, 2.3, -3.7, 60, CREAM, .06, (-16.9, 1.0, -4.3), angle=100, blend=.8), HK.basin(W, w(-5.3)), HK.cabinet(on(S, s(-21.6), .02), 1.0, 1.95, .42, .7), HK.poster(S, s(-22.6), 2.0, "bwx_ho_hands", .42, 1), HK.chartcart(at(-22.6, -4.4, 0, 88)), HK.clock(S, s(-17.7), 2.6, 11, 38), HK.poster(E, e(-7.4), 2.0, "bwx_ho_quiet", .44, -1), None
    # the aisle: what the night left
    HK.trolley(at(-19.9, -13.4, 0, 20)), put("wheelchair_01", at(-18.3, -8.0, 0, -140)), A.drop("metal_stool_01", -19.8, -6.9, 20, (90, 0), s=.8), HK.hamper(at(-20.6, -16.9, 0, 8)), HK.screenfold(-18.3, -17.0, 100, 2), HK.oxygen(-20.75, -11.95, 0, 1), A.iv_stand(-18.6, -10.2, 40, True), A.garment(-19.4, -9.6, "linen", 60, 0, 1.4), A.garment(-18.9, -15.6, "linen", 10, 0, 1.2), A.corpse("prone_medic", -19.2, -11.6, 170, pool=1.1), A.trace(-19.3, -7.6, "drag0", .8, 5, length=3.0), A.trace(-19.2, -14.6, "steps", .5, 10), papers(-19.0, -5.2, .003, 5, .6, ("doc0", "doc3")), [A.shoe(rnd.uniform(-20.2, -18.2), rnd.uniform(-17, -5), side=rnd.random() < .6) for _ in range(5)], A.planks(N @ T((n(-19.25), -.11, 0)), 1.9, 2.3, 3, "floorwood")
    HK.pipes(W, .1, 16.8, 3.36, ((0, .045, "iron"), (.11, .03, "hplaster")), -.12), HK.patch(-17.3, -11.7, H, .5, 3), A.rubble(-17.2, -11.8, .35, .4, mat="hceil", wood=False), flat(-17.0, -11.9, .004, 1.5, 1.0, "puddle")
    for z, k in ((-4.2, 0), (-7.4, 0), (-11.0, .75), (-14.2, 0), (-17.6, 0)):
        HK.globe(-19.3, z, H, k, .95, 190, broken=z == -7.4)
    fill(x0, z0, x1, z1, H, 28)


# ---------------------------------------------------------------- pharmacy
def drugwall(F, x, L_, keep=(.1, .25, .5, .8, .9, .9)):
    """Built-in oak shelves over drawers, looted from the bottom up."""
    M = on(F, x, .02)
    for q in (-L_ / 2, 0, L_ / 2):
        box(M, (q - .022, -.32, 0), (q + .022, 0, 2.62), MATS["htrim"], .005)
    box(M, (-L_ / 2 - .05, -.37, 2.62), (L_ / 2 + .05, 0, 2.74), MATS["htrim"], .015)
    for k, p in enumerate(keep):
        z = .10 + k * .42
        box(M, (-L_ / 2, -.32, z), (L_ / 2, 0, z + .025), MATS["htrim"], .003), box(M, (-L_ / 2, -.325, z - .012), (L_ / 2, -.315, z + .032), MATS["htrim"], .003)
        u = -L_ / 2 + .10
        while u < L_ / 2 - .08:
            g = M @ T((u, -.15 + rnd.uniform(-.06, .06), z + .025))
            t = rnd.random()
            if t < p * .8:
                HK.bottle(g, rnd.uniform(.026, .05), rnd.uniform(.12, .28), rnd.choice(("brownglass", "brownglass", "oxywhite", "pane", "vial4")))
            elif t < p:
                box(g @ RZ(rnd.uniform(-14, 14)), (-.05, -.05, 0), (.05, .05, rnd.uniform(.06, .17)), MATS[rnd.choice(("henamel", "bench", "tag", "paper", "bandblue"))], .003)
            u += rnd.uniform(.085, .14)


def room_pharm():
    x0, z0, x1, z1 = -14.80, -7.63, -10.30, -1.43
    H = H2
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=[(n(-11.9), 1.6, 3.15, wn(blind=1.4, night=40))], S=[(s(-14.1), .95, 2.77, dn(None, glass=True, side=-1))], W=[(w(-6.3), .95, 2.77, dn("ho_ward2", side=-1))], E=[(e(-6.3), .95, 2.77, dn("ho_comp"))]), floor="hcheck")
    N, S, W, E = (Fs[k] for k in "NSWE")
    drugwall(W, w(-3.8), 3.4), drugwall(S, s(-11.9), 3.0), quad(S @ T((s(-11.9), -.40, 2.95)), 1.5, .40, "sg_pharmacy")
    # dispensing bench: burettes, flasks, note; the lamp is the key
    D = at(-12.55, -4.45, 0, 90)
    box(D, (-1.25, -.42, .08), (1.25, .42, .88), MATS["htrim"], .01), box(D, (-1.32, -.48, .88), (1.32, .48, .93), MATS["marblewhite"], .01), box(D, (-1.18, -.36, 0), (1.18, .36, .09), MATS["black"])
    for sd in (-1, 1):
        for i in range(4):
            box(D, (-1.16 + i * .59, sd * .43 - .012, .16), (-.62 + i * .59, sd * .43 + .012, .58), MATS["htrim"], .01), box(D, (-1.16 + i * .59, sd * .43 - .012, .62), (-.62 + i * .59, sd * .43 + .012, .84), MATS["htrim"], .01), cylinder(D @ T((-.89 + i * .59, sd * .445, .73)) @ RX(90), .016, .03 if sd < 0 else -.03, MATS["oldbrass"], n=12)
    put("chemistry_set", D @ T((-.75, .05, .93)), s=.9), put("bunsen_burner", D @ T((-.22, .1, .93))), put("vintage_microscope", D @ T((1.02, .08, .93)) @ RZ(150)), I.bankers_lamp(D @ T((.0, .28, .93))), papers(-12.5, -4.3, .935, 3, .15), quad(D @ T((.12, -.30, .935)) @ RX(-90) @ RZ(8), .21, .23, "bwx_h_may"), HK.kidney(D @ T((-1.05, -.25, .93)))
    for i, (x, r, h) in enumerate(((.32, .070, .30), (.54, .055, .24), (.72, .042, .18))):
        G = D @ T((x, -.10, .93))
        lathe(G, [(0, .004), (r, .004), (r, h), (r * 1.08, h + .01)], MATS["tankglass"], 24), cylinder(G, r * .94, h * (.72, .35, .12)[i], MATS["serum"], n=20)
    L("SPOT", -12.9, 1.9, -4.6, 130, CREAM, .05, (-12.4, .9, -4.3), angle=110, blend=.85)
    # sedative cabinet with card lock on the north wall
    C = N @ T((n(-13.6), -.02, 1.30))
    box(C, (-.36, -.24, 0), (.36, 0, .68), MATS["enamelred"], .015), box(C, (-.32, -.255, .04), (.32, -.235, .64), MATS["henamel"], .008), cylinder(C @ T((.22, -.255, .33)) @ RX(90), .035, .02, MATS["chrome"], n=16), text(C @ T((-.02, -.26, .50)), "SEDATIVES", .075, MATS["enamelred"], depth=.001), box(C, (.42, -.06, .1), (.54, 0, .36), MATS["bakelite"], .006), cylinder(C @ T((.48, -.06, .30)) @ RX(90), .013, .01, MATS["ledg"], n=10), lamp("POINT", C @ Vector((.48, -.2, .3)), 3, (.3, 1, .5), .03), put("drawer_cabinet", on(N, n(-13.5), .30)), L("SPOT", -13.4, 2.6, -6.6, 40, CREAM, .05, (-13.6, 1.5, -7.6), angle=70, blend=.8)
    # cold cabinet humming on the east wall
    C = on(E, e(-4.4), .02)
    box(C, (-.48, -.62, 0), (.48, 0, .16), MATS["henamel"], .02), box(C, (-.48, -.62, 1.80), (.48, 0, 2.05), MATS["henamel"], .02), box(C, (-.48, -.08, .1), (.48, 0, 1.9), MATS["henamel"]), [box(C, (q - .035, -.62, .1), (q + .035, 0, 1.9), MATS["henamel"], .008) for q in (-.445, .445)], box(C, (-.03, -.63, .16), (.03, -.60, 1.8), MATS["henamel"], .006)
    for k in range(4):
        box(C, (-.42, -.56, .30 + k * .38), (.42, -.08, .312 + k * .38), MATS["chrome"]), [HK.bottle(C @ T((-.33 + i * .11, -.32 + .1 * (i % 2), .312 + k * .38)), .026, .12 + .04 * (i % 3), ("vial1", "vial3", "vial4")[(i + k) % 3]) for i in range(7) if rnd.random() < .75]
    lamp("AREA", C @ Vector((0, -.35, 1.78)), 26, (.72, .92, .95), .6, aim=C @ Vector((0, -.6, .2))), box(C, (-.3, -.35, 1.785), (.3, -.30, 1.80), MATS["coldstrip"])
    A.corpse("sit_medic", -10.75, -2.75, -90, pool=.8), HK.trolley(at(-11.2, -7.0, 0, 6)), put("wooden_ladder", at(-14.35, -2.75, 0, 90) @ RX(-12), s=.85), put("cardboard_box_01", at(-13.6, -2.3, 0, 20), s=.9), put("cardboard_box_01", at(-10.8, -5.55, 0, 30), s=.8), [HK.bottle(at(-13.7 + rnd.gauss(0, .3), -3.6 + rnd.gauss(0, .5), .03, rnd.uniform(0, 360)) @ RX(90), .03, .15) for _ in range(8)], A.glass_bits(-13.7, -3.9, 70, .5), papers(-13.6, -5.4, .003, 5, .4), A.mark(E @ T((e(-3.1), -.014, 1.85)), "w_forgive", .9, 3), HK.poster(E, e(-7.2), 1.9, "bwx_ho_roster", .36, 2, False), put("metal_stool_01", at(-11.75, -4.0, 0, 20), s=.9), HK.clock(E, e(-3.0), 2.6, 11, 38), A.trace(-13.7, -4.6, "steps", .5, 5)
    HK.pipes(E, .1, 6.1, 3.32, ((0, .045, "iron"), (.11, .03, "hplaster")), -.12), HK.globe(-13.5, -4.2, H, 0, .9), HK.globe(-11.3, -4.2, H, .4, .9, 150), fill(x0, z0, x1, z1, H, 24)


# ---------------------------------------------------------------- compounding room: west end of the dining room
def room_h_mix():
    x0, z0, x1, z1 = -10.0, -8.12, -4.70, -1.43
    H = H2
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=[(n(-8.6), 1.3, 3.2, wn(blind=1.2, night=40)), (n(-6.2), 1.3, 3.2, wn(boards=3))], S=[(s(-8.35), .95, 2.77, dn(None, side=-1))], W=[(w(-6.3), .95, 2.77, dn("ho_pharm"))], E=[(e(-6.2), .95, 2.77, dn("ho_lab", glass=True))]), floor="hhex")
    N, S, W, E = (Fs[k] for k in "NSWE")
    # hood bench: three burettes over one measuring glass
    D = at(-7.35, -5.80)
    box(D, (-1.3, -.45, 0), (1.3, .60, .88), MATS["hsteel"], .012), box(D, (-1.34, -.50, .88), (1.34, .62, .93), MATS["hsteel"], .01), box(D, (-1.3, .55, .93), (1.3, .62, 2.1), MATS["htile"]), box(D, (-1.34, -.10, 2.1), (1.34, .62, 2.35), MATS["hsteel"], .02), box(D, (-1.1, .1, 2.085), (1.1, .4, 2.10), MATS["tubelight"]), [box(D, (q - .02, .3, .93), (q + .02, .6, 2.1), MATS["hsteel"], .004) for q in (-1.30, 1.30)], lamp("AREA", D @ Vector((0, .2, 2.05)), 130, (.86, .95, .84), 1.2, aim=D @ Vector((0, -.2, .9)))
    box(D, (-1.3, -.455, .62), (1.3, -.445, .64), MATS["black"]), [box(D, (-1.25 + i * .63, -.47, .10), (-.67 + i * .63, -.45, .60), MATS["hsteel"], .008) for i in range(4)], [tube([D @ Vector((-1.1 + i * .63, -.47, .55)), D @ Vector((-1.1 + i * .63, -.50, .55)), D @ Vector((-.82 + i * .63, -.50, .55)), D @ Vector((-.82 + i * .63, -.47, .55))], .006, MATS["chrome"]) for i in range(4)]
    for i, m in enumerate(("vial3", "vial4", "vial0")):
        q = D @ T((-.45 + i * .45, .18, .93))
        box(q, (-.09, -.07, 0), (.09, .07, .015), MATS["iron"], .004), tube([q @ Vector((0, .05, 0)), q @ Vector((0, .05, .95))], .008, MATS["chrome"]), box(q @ T((0, 0, .72)), (-.02, -.01, 0), (.02, .06, .02), MATS["iron"]), cylinder(q @ T((0, -.01, .32)), .020, .60, MATS["tankglass"], n=16), cylinder(q @ T((0, -.01, .32)), .016, .28 + .1 * i, MATS[m], n=14), cylinder(q @ T((0, -.01, .22)), .006, .10, MATS["tankglass"], n=10), box(q @ T((0, -.01, .29)), (-.03, -.008, 0), (.03, .008, .02), MATS["enamelred"], .003), box(q, (-.05, -.071, .0), (.05, -.069, .09), MATS["enamel"]), text(q @ T((0, -.075, .045)), "ABC"[i], .06, MATS["ink"], depth=.001)
    lathe(D @ T((0, -.22, .93)), [(0, .004), (.05, .004), (.055, .16), (.062, .165)], MATS["tankglass"], 26), put("binder_notebook", D @ T((.95, -.2, .93)) @ RZ(-15)), put("medical_tape", D @ T((-1.05, -.2, .93))), put("bleach_bottle", D @ T((1.15, .2, .93))), [HK.bottle(D @ T((-1.15 + i * .11, .28, .93)), .03, .13 + .02 * i, ("brownglass", "oxywhite")[i % 2]) for i in range(4)], HK.kidney(D @ T((.55, -.3, .93)))
    # whiteboard, shelf, autoclave
    Wb = E @ T((e(-3.9), -.03, 1.95))
    box(Wb, (-.95, -.03, -.58), (.95, 0, .58), MATS["hsteel"], .01), quad(Wb @ T((0, -.034, 0)), 1.82, 1.09, "bwx_h_dose"), box(Wb, (-.6, -.09, -.60), (.6, 0, -.57), MATS["hsteel"], .004), lamp("SPOT", Wb @ Vector((0, -1.0, 1.2)), 90, CREAM, .1, aim=Wb.translation, angle=85, blend=.8)
    drugwall(S, s(-6.3), 2.6, (.1, .2, .3, .4, .55, .6)), drugwall(N, n(-7.4), 1.0, (.6, .5, .8, .8, .7, .5))
    Au = on(W, w(-4.2), .02)
    box(Au, (-.55, -.75, .18), (.55, 0, 1.55), MATS["hsteel"], .05), [box(Au, (q - .04, -.70, 0), (q + .04, -.62, .18), MATS["iron"]) for q in (-.48, .48)], cylinder(Au @ T((0, -.75, .95)) @ RX(90), .36, .07, MATS["hsteel"], n=40), [cylinder(Au @ T((.31 * math.cos(a), -.80, .95 + .31 * math.sin(a))) @ RX(90), .028, .05, MATS["oldbrass"], n=8) for a in (i * math.pi / 4 for i in range(8))], K.valve(Au @ T((0, -.88, .95)), .15, "chrome"), [cylinder(Au @ T((q, -.75, 1.42)) @ RX(90), .06, .03, MATS["dialwhite"], n=22) for q in (-.35, .35)], tube([Au @ Vector(p) for p in ((.2, -.2, 1.5), (.2, -.2, 2.2), (.2, -.05, 2.3), (.2, -.05, 3.3))], .035, MATS["copper"]), tube([Au @ Vector(p) for p in ((-.2, -.3, 1.5), (-.2, -.3, 1.9), (-.2, -.05, 2.0), (-.2, -.05, 3.3))], .025, MATS["iron"])
    HK.basin(W, w(-2.4)), HK.poster(W, w(-5.4), 2.0, "bwx_ho_hands", .4, 1), put("metal_stool_01", at(-7.7, -4.55, 0, 10), s=.95), HK.trolley(at(-5.15, -7.6, 0, 92)), put("cardboard_box_01", at(-9.65, -7.7, 0, 12)), put("medical_box", at(-9.65, -7.7, .30, 30), s=.8), A.corpse("prone_medic", -7.4, -3.5, 100, pool=1.0), A.trace(-6.3, -3.9, "drag1", .6, 80, length=1.6), papers(-7.9, -2.9, .003, 5, .5), A.glass_bits(-6.4, -4.7, 70, .4), HK.hamper(at(-5.1, -2.2)), HK.clock(N, n(-7.4), 2.95, 11, 38), A.trace(-9.1, -5.0, "steps", .5, 5), HK.oxygen(-5.0, -4.9, 90, 1)
    HK.pipes(W, .1, 6.6, 3.32, ((0, .045, "iron"), (.11, .03, "copper")), -.12), HK.globe(-7.4, -4.0, H, 0, .9), HK.globe(-9.1, -3.0, H, .4, .9, 130), HK.patch(-6.3, -2.8, H, .35, 4), fill(x0, z0, x1, z1, H, 22)


# ---------------------------------------------------------------- laboratory: the rest of the dining room, round the elevator shaft
def room_h_chem():
    x0, z0, x1, z1 = -4.55, -8.12, 9.93, -1.43
    H = H2
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=[(n(x), 1.3, 3.2, wn(**k)) for x, k in ((-3.2, dict(blind=.7)), (-.6, dict(blind=1.5, night=50)), (2.0, dict(boards=3)), (4.6, dict(blind=.5, night=60)), (7.0, dict(blind=1.8)))], S=[(s(0), .95, 2.77, dn(None, glass=True, side=-1)), (s(8.1), .95, 2.77, dn(None, glass=True))], W=[(w(-6.2), .95, 2.77, dn("ho_comp", side=-1))]), floor="hcheck")
    N, S, W, E = (Fs[k] for k in "NSWE")
    for x in (-1.7, 1.2, 4.1, 7.0):
        HK.beam(x, z0, x, z1, H, .26, .28)
    # elevator shaft with its open service hatch: a rope of sheets goes up into the dark
    sx0, sx1, sz0 = -3.88, -1.72, -4.0
    HK.dress(I.wall_frame("W", sx1, sz0, sx1 + 9, z1), z1 - sz0, H, cornice=False), HK.dress(at(sx0, sz0, 0, -90), z1 - sz0, H, cornice=False)
    G = at(sx1, sz0, 0, 180)
    HK.dress(G, sx1 - sx0, H, [(1.08, 1.1, 3.0, lambda F, a, h: (box(F, (-a / 2, 0, 0), (a / 2, .16, 1.9), MATS["htile"]), box(F, (-a / 2, 1.2, 1.9), (a / 2, 1.25, h + .5), MATS["black"]), [box(F, (q - .03, -.03, 1.88), (q + .03, .2, h), MATS["iron"], .006) for q in (-a / 2, a / 2)], box(F, (-a / 2, -.03, 1.86), (a / 2, .2, 1.92), MATS["iron"], .006), box(F @ T((-a / 2, -.02, 1.9)) @ RZ(-118), (0, -.02, 0), (a, .02, h - 1.92), MATS["clinicpaint"], .006),
        [tube([F @ Vector((q, .5, h)), F @ Vector((q * .8, .2, 2.3)), F @ Vector((q * .7, -.05, 1.95)), F @ Vector((q * .6, -.10, 1.2))], .020, MATS["linen"]) for q in (-.15, .12)], A.mark(F @ T((0, 0, 1.55)), "hands", .8, 4)))], cornice=False)
    # islands
    H0.lab_bench(at(-.1, -6.1), 5.4), H0.lab_bench(at(6.35, -6.1), 4.0, sink=True)
    q = at(4.62, -5.85, .92, 10)                                            # timer
    cylinder(q @ T((0, .02, .09)) @ RX(90), .085, .05, MATS["enamelred"], n=30), cylinder(q @ T((0, -.032, .09)) @ RX(90), .070, .006, MATS["dialwhite"], n=30), box(q @ T((0, -.04, .09)) @ RY(35), (-.005, -.003, 0), (.005, .003, .06), MATS["black"]), [cylinder(q @ T((k * .05, 0, 0)), .008, .03, MATS["chrome"], n=8) for k in (-1, 1)], [lathe(q @ T((k * .05, 0, .17)), [(0, 0), (.035, 0), (.03, .03), (0, .04)], MATS["chrome"], 16) for k in (-1, 1)]
    q = at(7.93, -6.1, .92)                                                 # tap over the sink
    tube([q @ Vector((.18, .22, 0)), q @ Vector((.18, .22, .34)), q @ Vector((.12, .12, .42)), q @ Vector((.05, .02, .36)), q @ Vector((.05, .02, .26))], .016, MATS["chrome"]), K.valve(q @ T((.18, .16, .16)), .05, "enamelred")
    for x, z in ((-1.8, -5.8), (-.6, -6.35), (.9, -5.85), (1.9, -6.3), (5.4, -6.35), (6.4, -5.85), (-2.3, -6.3)):
        rnd.choice((lambda: put("chemistry_set", at(x, z, .92, rnd.uniform(-20, 20)), s=.8), lambda: HK.kidney(at(x, z, .92, 30)), lambda: put("vintage_microscope", at(x, z, .92, rnd.uniform(-40, 40))), lambda: [HK.bottle(at(x + i * .08, z + .03 * i, .92), .03, .12 + .03 * i) for i in range(3)]))()
    put("bunsen_burner", at(.3, -5.8, .92)), papers(5.9, -5.7, .925, 3, .2), papers(-1.0, -5.75, .925, 4, .25)
    # centrifuge in the north-east corner, spot lamp on it
    C = at(8.75, -7.35)
    lathe(C, [(0, 0), (.50, 0), (.54, .06), (.54, .74), (.60, .80), (.60, .88), (.52, .96), (.30, .99), (0, .99)], MATS["henamel"], 44), lathe(C, [(.545, .30), (.56, .30), (.56, .38), (.545, .38)], MATS["enamelred"], 44), cylinder(C @ T((0, 0, .985)), .24, .02, MATS["tankglass"], n=36), box(C @ T((0, -.50, .62)), (-.30, -.14, -.16), (.30, .05, .16), MATS["steelgrey"], .015), text(C @ T((0, -.645, .72)), "CENTRIFUGE", .055, MATS["enamel"], depth=.001)
    [cylinder(C @ T((-.17 + i * .17, -.64, .60)) @ RX(90), .042, .012, MATS["tubeoff"], n=20) for i in range(3)], L("SPOT", 8.4, 3.0, -6.6, 260, CREAM, .1, (8.75, .7, -7.3), angle=75, blend=.7), HK.poster(E, e(-6.9), 1.85, "bwx_h_spin", .5, -2, False)
    for z in (1.42, 1.82):
        box(E, (e(-5.9) - .55, -.30, z), (e(-5.9) + .55, 0, z + .03), MATS["hsteel"], .004), [HK.bottle(E @ T((e(-5.9) - .45 + i * .12, -.15, z + .03)), .035, .12 + .05 * (i % 3), ("brownglass", "pane", "oxywhite")[i % 3]) for i in range(8)]
    Sw = E @ T((e(-7.75), -.02, 1.55))
    box(Sw, (-.20, -.16, 0), (.20, 0, .62), MATS["steelgrey"], .012), box(Sw, (-.04, -.22, .20), (.04, -.15, .44), MATS["enamelred"], .008), [tube([Sw @ Vector((-.1 + k * .1, -.07, 0)), Sw @ Vector((-.05 + k * .08, -.15, -.8)), Sw @ Vector((0, -.5, -1.45))], .018, MATS["black"]) for k in range(3)], tube([Sw @ Vector((0, -.05, .6)), Sw @ Vector((0, -.05, 2.0))], .03, MATS["iron"])
    # fume cupboard, drug cabinet, desk with the telephone
    Fh = on(E, e(-3.6), .02)
    box(Fh, (-.95, -.75, 0), (.95, 0, .88), MATS["htrim"], .01), box(Fh, (-.95, -.75, .88), (.95, 0, .94), MATS["black"], .008), box(Fh, (-.95, -.10, .94), (.95, 0, 2.4), MATS["htile"]), [box(Fh, (k * .95 - .05, -.75, .94), (k * .95 + .05, 0, 2.4), MATS["htrim"], .01) for k in (-1, 1)], box(Fh, (-1.0, -.78, 2.05), (1.0, 0, 2.7), MATS["htrim"], .01), box(Fh, (-.90, -.74, 1.5), (.90, -.72, 2.05), MATS["tankglass"]), lamp("AREA", Fh @ Vector((0, -.4, 2.0)), 40, (.7, 1, .85), .8, aim=Fh @ Vector((0, -.4, 0))), put("chemistry_set", Fh @ T((-.3, -.35, .94))), put("bunsen_burner", Fh @ T((.45, -.35, .94))), tube([Fh @ Vector((0, -.35, 2.7)), Fh @ Vector((0, -.35, H))], .14, MATS["iron"])
    HK.cabinet(on(S, s(2.5), .02), 1.1, 1.95, .42, .9), HK.cabinet(on(S, s(3.7), .02), 1.1, 1.95, .42, .5, broken=True), HK.notice(S, s(5.2), 1.95, 4, 1.2, .8), put("drawer_cabinet", on(S, s(5.0), .3)), put("drawer_cabinet", on(S, s(5.55), .3)), put("vintage_microscope", on(S, s(5.55), .3, 1.32)), HK.basin(S, s(6.6)), HK.poster(S, s(1.4), 2.0, "bwx_ho_hands", .42, 0)
    D = on(W, w(-4.75), .42)
    h = put("metal_office_desk", D)
    q = D @ T((.42, -.02, h)) @ RZ(-12)
    box(q, (-.12, -.10, 0), (.12, .11, .07), MATS["bakelite"], .025), tube([q @ Vector((-.14, .04, .11)), q @ Vector((-.09, .04, .13)), q @ Vector((.09, .04, .13)), q @ Vector((.14, .04, .11))], .022, MATS["bakelite"]), cylinder(q @ T((0, -.03, .068)) @ RX(14), .055, .012, MATS["enamel"], n=24), K.screen(D @ T((-.45, .1, h)) @ RZ(170), "screen0", .30, .23, 3), papers(-4.1, -4.7, h + .004, 5, .16), I.bankers_lamp(D @ T((-.05, .22, h))), put("modern_arm_chair_01", at(-3.35, -4.9, 0, 80), s=.9), L("SPOT", -3.7, 2.3, -5.3, 90, CREAM, .05, (-4.1, .76, -4.8), angle=85, blend=.8), HK.poster(W, w(-4.6), 2.0, "bwx_ho_roster", .4, 2, False)
    # Friday evening: stools over, glass on the floor (it rings), her tracks
    for x, z, f in ((-1.2, -4.9, 0), (1.0, -5.0, 1), (5.6, -4.9, 0), (2.4, -7.3, 1), (6.6, -7.35, 0)):
        put("metal_stool_01", (x, z, 0, rnd.uniform(0, 90))) if not f else A.drop("metal_stool_01", x, z, rnd.uniform(0, 360), (86, 0))
    HK.gurney(at(4.6, -2.9, 0, 70)), HK.trolley(at(.9, -2.0, 0, 8)), HK.oxygen(9.0, -5.0, 0, 1), A.garment(3.0, -3.8, "linen", 30, 0, 1.4), A.glass_bits(1.4, -4.7, 130, .7), A.glass_bits(-1.0, -4.6, 80, .5), A.corpse("sit_medic", 6.7, -1.95, 180, pool=.9), A.trace(1.5, -4.2, "drag0", .8, 100, length=3.0), A.trace(-2.2, -4.7, "steps", .45, 120), None, papers(3.4, -4.5, .003, 5, .6), flat(-2.4, -4.9, .004, 1.7, 1.1, "puddle"), A.iv_stand(-1.2, -3.0, 30)
    HK.pipes(N, .1, 14.3, 3.30, ((0, .05, "hplaster"), (.12, .028, "copper")), -.14), HK.patch(2.6, -3.4, H, .5, 6), A.rubble(2.6, -3.4, .3, .35, mat="hceil", wood=False)
    for x, z, k in ((-.3, -5.0, .0), (2.65, -4.9, .75), (5.55, -4.9, 0), (8.5, -4.6, 0), (-.3, -2.8, .5)):
        HK.globe(x, z, H, k, .9, 190, broken=x == 5.55)
    fill(x0, z0, x1, z1, H, 24)


# ---------------------------------------------------------------- X-ray: cystoscopy room, X-ray room, X-ray laboratory
def room_h_xray():
    x0, z0, x1, z1 = -8.12, 1.43, 8.12, 5.53
    H = H2
    n, s, w, e = (lambda x: x - x0), (lambda x: x1 - x), (lambda z: z1 - z), (lambda z: z - z0)
    Fs = HK.shell(x0, z0, x1, z1, H, dict(N=[(n(-7.55), .95, 2.77, dn(None)), (n(7.65), .95, 2.77, dn(None, side=-1))], S=[(s(x), 1.12, 3.2, wn(**k)) for x, k in ((-6.6, dict(boards=6, night=0)), (-3.7, dict(blind=2.2, night=0)), (0, dict(boards=6, night=0)), (3.4, dict(blind=2.2, night=0)), (6.2, dict(blind=1.6, night=40)))]), floor="hcheck", lower="htiledark", split=1.52)
    N, S, W, E = (Fs[k] for k in "NSWE")
    G2.arch(-1.83, z0, z1, H, [(3.35, 1.2)], .20, 2.6), G2.arch(1.63, z0, z1, H, [(3.35, 1.2)], .20, 2.6)
    # lead glass in the west partition, console in front of it
    P = at(-1.95, 3.0, 0, -90)                                              # face of the partition towards the west room, x runs south
    box(P, (.35, -.05, 1.10), (1.75, .03, 2.05), MATS["oldbrass"], .008), box(P, (.42, -.058, 1.17), (1.68, .04, 1.98), MATS["leadglass"], .004), box(P, (.35, .22, 1.10), (1.75, .28, 2.05), MATS["oldbrass"], .008)
    C = P @ T((1.05, -.42, 0))
    box(C, (-.75, -.30, 0), (.75, .35, .95), MATS["clinicpaint"], .02), box(C @ T((0, -.05, .97)) @ RX(16), (-.74, -.32, -.03), (.74, .32, .03), MATS["bakelite"], .01)
    for i in range(4):
        q = C @ T((0, -.05, .97)) @ RX(16) @ T((-.52 + i * .34, .12, .03))
        cylinder(q, .085, .03, MATS["hsteel"], n=30), cylinder(q @ T((0, 0, .03)), .075, .003, MATS["dialwhite"], n=30), box(q @ T((0, 0, .034)) @ RZ(40 - i * 25), (-.003, -.01, 0), (.003, .062, .002), MATS["black"]), cylinder(q @ T((0, -.24, 0)), .03, .035, MATS["black"], n=16), cylinder(q @ T((.12, -.24, 0)), .012, .015, MATS["leda" if i % 2 else "ledg"], n=12)
    lamp("POINT", C @ Vector((0, -.3, 1.5)), 20, CREAM, .1), put("metal_stool_01", C @ T((0, -.75, 0)), s=.95)
    # cystoscopy table with stirrups under its lamp, instruments
    M = at(-5.2, 4.05, 0, 90)
    box(M, (-.18, -.25, 0), (.18, .25, .62), MATS["henamel"], .03), box(M, (-.34, -.45, 0), (.34, .45, .07), MATS["iron"], .02), box(M, (-.30, -.70, .74), (.30, .75, .82), MATS["rubbersheet"], .03), box(M, (-.32, -.72, .68), (.32, .77, .74), MATS["hsteel"], .008), box(M @ T((0, .75, .74)) @ RX(24), (-.28, 0, 0), (.28, .5, .07), MATS["rubbersheet"], .03), [tube([M @ Vector((k * .33, -.65, .72)), M @ Vector((k * .38, -.75, 1.12)), M @ Vector((k * .38, -.98, 1.18))], .015, MATS["chrome"]) for k in (-1, 1)]
    HK.oplamp(-5.2, 4.1, H, 0, (0, 0), CREAM, 2.15), HK.trolley(at(-6.6, 4.9, 0, 20)), HK.cabinet(on(W, w(4.4), .02), 1.1, 1.95, .42, .7), HK.basin(N, n(-4.0)), HK.screenfold(-3.9, 2.35 + 2.4, 30, 2), HK.poster(N, n(-5.3), 2.0, "poster1", .46, 1), HK.poster(N, n(-6.4), 2.0, "bwx_ho_hands", .42, 0), HK.oxygen(-7.85, 2.75, 90, 1), A.garment(-5.0, 4.05, "linen", 80, .84, 1.0), put("metal_trash_can", at(-3.1, 1.75), s=.7), A.trace(-4.4, 2.6, "steps", .5, 90), papers(-6.2, 2.6, .003, 4, .4, ("doc0", "doc1"))
    # X-ray room: table, tube stand on ceiling rails, the plates on the light box
    X = at(0, 4.35, 0, 90)
    box(X, (-.32, -.75, 0), (.32, .75, .70), MATS["henamel"], .04), box(X, (-.42, -1.15, .72), (.42, 1.15, .80), MATS["bakelite"], .02), [box(X, (min(q, q * 1.09), -1.15, .70), (max(q, q * 1.09), 1.15, .78), MATS["chrome"], .006) for q in (-.42, .42)]
    for z in (3.7, 5.0):
        box(at(0, z, H - .06), (-1.6, -.04, 0), (1.6, .04, .06), MATS["hsteel"], .005)
    box(at(.2, 4.35, H - .14), (-.3, -.75, 0), (.3, .75, .08), MATS["henamel"], .01), tube([at(.2, 4.35, H - .1).translation, at(.2, 4.35, 2.0).translation], .055, MATS["chrome"]), cylinder(at(-.2, 4.35, 1.88) @ RY(90), .15, .80, MATS["henamel"], n=36), box(at(.2, 4.35, 1.58), (-.17, -.17, 0), (.17, .17, .22), MATS["black"], .02), box(at(.2, 4.35, 1.60), (-.10, -.10, -.03), (.10, .10, .0), MATS["leda"]), L("SPOT", .2, 1.55, 4.35, 90, CREAM, .02, (.2, .8, 4.35), angle=46, blend=.1)
    for k in (0, .08):
        tube([at(-.2, 4.35 + k, 1.95).translation, at(-.8, 4.7 + k, 2.5).translation, at(-1.4, 5.2, 2.9 + k).translation, at(-1.65, 5.35, 2.2).translation], .028, MATS["black"])
    A.corpse("supine_patient", 0, 4.35, 90, y=.80), cylinder(at(-.58, 4.25, .905) @ RY(-90), .088, .44, MATS["cast"], .10, 26)
    B = N @ T((n(0), -.03, 1.72))
    box(B, (-1.12, -.10, -.66), (1.12, .02, .66), MATS["steelgrey"], .015)
    for i in range(3):
        quad(B @ T((-.70 + i * .70, -.105, 0)), .58, 1.2, f"bwx_h_film{i}"), lamp("AREA", B @ Vector((-.70 + i * .70, -.25, 0)), 24, (.80, .92, .92), .5, aim=B @ Vector((-.70 + i * .70, -3, -1)))
    A.trace(.2, 3.0, "drag0", .8, 95, length=2.4), quad(at(.6, 2.9, .006, 30) @ RX(-90), .24, .5, "bwx_h_film2"), quad(at(-.5, 2.6, .007, 110) @ RX(-90), .24, .5, "bwx_h_film0")
    # laboratory: developing tanks, films drying on lines, cassettes, lead aprons, the two who were waiting
    Tk = on(S, s(4.85), .02)
    box(Tk, (-1.1, -.62, .12), (1.1, 0, .86), MATS["hsteel"], .02), box(Tk, (-1.14, -.66, .86), (1.14, .0, .90), MATS["hsteel"], .008), [box(Tk, (-1.04 + i * .70, -.56, .885), (-.42 + i * .70, -.08, .905), MATS["puddle"]) for i in range(3)], [box(Tk, (-1.02 + i * .23, -.50, .60), (-1.01 + i * .23, -.14, .98), MATS["chrome"]) for i in range(9)], K.caged_bulb(S @ T((s(4.85), -.02, 2.3)) @ RX(90), 46, True, (1, .16, .06))
    for z in (2.7, 3.3):
        tube([at(1.8, z, 2.55).translation, at(8.05, z, 2.5).translation], .004, MATS["iron"], .10)
    for i in range(9):
        x = 2.3 + i * .55 + rnd.uniform(-.08, .08)
        if i % 4 != 3:
            quad(at(x, (2.7, 3.3)[i % 2], 2.13, rnd.uniform(-12, 12)), .30, .62, f"bwx_h_film{i % 3}")
    for i in range(6):
        g = on(E, e(4.75) + (-.32 if i % 2 else .32), .0) @ T((0, -.28, (i // 2) * .62))
        box(g, (-.30, -.26, 0), (.30, .28, .60), MATS["clinicpaint"], .01), box(g, (-.27, -.275, .04), (.27, -.255, .56), MATS["clinicpaint"], .008), box(g, (-.10, -.29, .36), (.10, -.27, .40), MATS["chrome"], .004)
    A.corpse("sit_man", 3.0, 5.25, 180, pool=.7), mesh("sling", [(-.20, -.23, .74), (.18, -.25, .70), (.16, -.30, .50), (-.12, -.30, .52), (-.02, -.14, .98)], [(0, 1, 2, 3), (0, 4, 1)], at(3.0, 5.20, 0, 180), MATS["cast"])
    A.corpse("sit_woman", 6.55, 5.25, 180, pool=.7), lathe(at(6.55, 5.14, .70), [(.075, 0), (.10, .0), (.11, .06), (.10, .12), (.075, .12)], MATS["cast"], 28)
    Rk = N @ T((n(3.2), -.03, 1.75))
    box(Rk, (-.8, -.05, 0), (.8, 0, .06), MATS["htrim"], .005), [I.curtain(Rk @ T((-.5 + i * .5, -.10, 0)), .38, -1.15, .0, "clothB" if i % 2 else "clothD", 4, .05) for i in range(3)], HK.bench(on(N, n(5.4), .1), 1.7), HK.poster(N, n(5.0), 2.0, "bwx_ho_quiet", .42, 0), HK.poster(N, n(6.2), 2.0, "bwx_ho_fire", .5, 1), put("wheelchair_01", at(7.3, 3.0, 0, -120)), A.iv_stand(4.0, 3.2, 20), HK.kidney(Tk @ T((1.0, -.3, .90))), HK.bottle(Tk @ T((-1.05, -.05, .90)), .04, .2), HK.bottle(Tk @ T((-.92, -.05, .90)), .04, .24), A.glass_bits(4.6, 3.0, 70, .5), L("SPOT", 6.0, 2.9, 2.6, 70, CREAM, .1, (6.5, .4, 5.0), angle=70, blend=.8)
    HK.pipes(N, .1, 16.1, 3.32, ((0, .045, "iron"), (.11, .03, "hplaster")), -.12), HK.globe(-5.2, 2.4, H, .5, .85, 150), HK.globe(5.0, 3.9, H, 0, .85, broken=True), HK.patch(5.8, 3.0, H, .35, 5)
    fill(x0, z0, x1, z1, H, 18)


CAMS = dict(
    h_corr2=[((-23.0, 1.55, .85), (-17.6, 1.1, -.35), 32), ((-15.4, 2.3, .55), (-19.8, .75, -.25), 34), ((-10.45, 1.45, -.92), (-13.4, 1.2, 1.1), 32), ((-9.0, 1.6, .80), (-4.2, 1.0, -.30), 35), ((-1.0, 1.2, -.85), (-5.8, 1.1, .4), 34), ((-1.9, 2.3, -.75), (3.2, .85, .1), 34), ((9.5, 1.5, .75), (4.6, 1.05, -.35), 34), ((10.5, 1.55, -.95), (13.2, .95, 1.2), 32), ((15.4, 1.35, .75), (19.8, 1.15, -.75), 32), ((23.0, 2.2, .5), (18.2, .8, -.3), 34)],
    ward=[((-18.6, 1.5, -1.8), (-20.2, 1.05, -7.6), 32), ((-15.6, 1.4, -5.6), (-20.6, .95, -4.4), 32), ((-20.6, 2.4, -3.1), (-17.2, .85, -6.6), 33), ((-18.0, 1.2, -6.9), (-22.4, .85, -9.4), 34), ((-20.6, 1.3, -10.6), (-16.4, .9, -14.6), 34), ((-18.0, 2.4, -11.4), (-21.6, .8, -15.4), 34), ((-20.9, 1.5, -19.2), (-18.2, .95, -13.4), 33), ((-15.65, 2.3, -19.2), (-20.8, .7, -16.8), 33)],
    pharm=[((-14.50, 1.60, -1.80), (-12.60, 1.00, -5.40), 32), ((-10.45, 1.10, -7.35), (-13.51, 0.95, -5.07), 30), ((-14.65, 2.39, -7.35), (-12.84, 0.76, -1.75), 28), ((-11.61, 1.03, -2.89), (-15.03, 1.53, -6.90), 34), ((-13.66, 1.02, -6.02), (-11.06, 1.16, -2.96), 32)],
    h_mix=[((-9.85, 1.40, -2.94), (-6.78, 0.97, -4.50), 30), ((-5.45, 2.24, -6.35), (-7.60, 0.76, -3.36), 28), ((-5.66, 1.27, -1.55), (-7.35, 1.05, -3.60), 28), ((-9.50, 0.94, -5.99), (-5.93, 1.30, -3.10), 28), ((-7.39, 1.00, -4.95), (-4.06, 0.99, -8.04), 28)],
    h_chem=[((-3.51, 1.25, -7.85), (2.10, 1.08, -4.05), 30), ((-3.17, 2.48, -5.70), (0.33, 1.09, -6.33), 30), ((-0.77, 1.60, -1.89), (3.13, 1.07, -2.96), 28), ((1.78, 1.06, -4.73), (-2.83, 1.22, -6.65), 28), ((9.63, 1.68, -1.64), (3.60, 1.01, -3.95), 30), ((5.61, 1.02, -7.21), (7.39, 0.94, -6.05), 30), ((9.75, 2.27, -5.32), (5.97, 1.05, -6.21), 30), ((1.51, 1.28, -6.87), (7.80, 0.99, -3.81), 34)],
    h_xray=[((-7.95, 1.84, 3.30), (-5.37, 1.18, 1.27), 28), ((-1.19, 1.10, 1.80), (-7.66, 0.93, 4.04), 28), ((-7.80, 0.99, 1.55), (-1.06, 1.10, 3.27), 30), ((1.15, 1.58, 5.35), (-1.40, 1.26, 2.51), 30), ((-2.85, 1.94, 1.55), (0.99, 0.77, 3.29), 32), ((0.80, 1.74, 1.99), (6.37, 0.86, 3.31), 28), ((7.95, 0.95, 2.11), (3.23, 1.01, 3.97), 28), ((7.95, 2.57, 5.35), (2.28, 0.87, 3.84), 34)])
