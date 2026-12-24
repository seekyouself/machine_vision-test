"""Blackwater City: Cannery Street station and what hangs on it.
Two side platforms with the booking hall straight behind the platform, one flight below the street: the ordinary shallow station of about 1905."""
import json
import math

import aftermath as A
import interiors as I
import kit
import rooms_bw_city as BW
import rooms_bw_tv as TV
import rooms_civic as RC
import rooms_lower as RL
import rooms_side as RS
import rooms_under as RU
import sets as K
from interiors import RX, RY, at, debris, flat, lathe, papers, pipe_run, put, quad, tube, wall_frame, wire
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd, text
from mathutils import Matrix, Vector
from rooms_bw_city import COLD, L, MOON, RED, SODIUM, WARM, art, font, lines, reg

GREEN = (.35, 1, .55)


def prints():
    art("line2", lambda im, d: (im.paste("#e6e0cc", (0, 0, 1000, 180)), d.rectangle((0, 0, 1000, 22), fill="#1d4f8c"), d.rectangle((0, 158, 1000, 180), fill="#1d4f8c"), d.text((500, 92), "CANNERY STREET", font=font("sans", 92), fill="#16202c", anchor="mm")), (1000, 180), rough=.25, dirt=.35)
    art("exitpark", lines((300, 60, "TO RIVERSIDE PARK", "sans", 48, "#f4ead2"), (300, 122, "NO ENTRY  -  STAIRS CLOSED", "sans", 32, "#e8b030")), (600, 170), "#16202c", rough=.4, dirt=.3)
    art("turnout", lines((330, 44, "TURNOUTS", "sans", 44, "#1b1b1b"), (330, 120, "A   LEFT  STABLING TRACK     RIGHT  MAIN", "type", 25, "#1b1b1b"), (330, 180, "B   LEFT  PLATFORM 1          RIGHT  PLATFORM 2", "type", 25, "#1b1b1b"), (330, 240, "C   LEFT  END WALL              RIGHT  LOOP", "type", 25, "#1b1b1b"), (330, 320, "platform 1 is GONE.  car won't stop by itself!", "type", 25, "#a01410")), (660, 380), "#d8cfa8", rough=.8, dirt=.15)
    art("third", lines((250, 60, "THIRD RAIL", "sans", 60, "#f4ead2"), (250, 130, "750 V", "sans", 74, "#ffd24a"), (250, 205, "10 s ON  -  15 s OFF", "sans", 34, "#f4ead2")), (500, 250), "#8c1712", rough=.5, dirt=.3)
    def board(im, d):
        d.rectangle((0, 0, 1200, 420), fill="#0d1714")
        for y in (120, 230):
            d.line((40, y, 1160, y), fill="#c8c1a8", width=9)
        d.line((250, 120, 360, 230), fill="#c8c1a8", width=9), d.line((620, 230, 730, 120), fill="#c8c1a8", width=9), d.line((930, 230, 1040, 330), fill="#c8c1a8", width=9), d.line((1040, 330, 1120, 330), fill="#c8c1a8", width=9), d.rectangle((1112, 300, 1130, 360), fill="#c23318")
        for x, y, c in ((120, 120, "#38c060"), (300, 175, "#e0a020"), (520, 230, "#c23318"), (675, 175, "#e0a020"), (860, 120, "#38c060"), (985, 280, "#e0a020"), (1080, 230, "#38c060")):
            d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=c)
        for x, s in ((300, "A"), (675, "B"), (985, "C")):
            d.text((x + 42, 178 if s != "C" else 270), s, font=font("sans", 50), fill="#e8e0c8", anchor="mm")
        d.text((600, 40), "CANNERY STREET  -  LINE 2", font=font("sans", 40), fill="#e8e0c8", anchor="mm"), d.text((820, 384), "STABLING", font=font("sans", 30), fill="#e8e0c8", anchor="mm")
    art("board", board, (1200, 420), rough=.35, emit=.35, dirt=.15)
    art("mural", lambda im, d: ([d.rectangle((0, i * 40, 1600, i * 40 + 40), fill=c) for i, c in enumerate(("#27506b", "#2d6078", "#357184", "#40808c", "#56918f", "#7ba291", "#a9b28f", "#cfb97e", "#d8a25d", "#c97f4a"))], [d.ellipse((x - r, 300 - r // 2, x + r, 300 + r // 2), fill="#1a3444") for x, r in ((260, 150), (900, 210), (1380, 120))], d.text((800, 120), "THE RIVER FEEDS US", font=font("sans", 120), fill="#f0e2bc", anchor="mm")), (1600, 400), rough=.8, dirt=.45)


def mats():
    BW.side_mats(), prints()
    plain("signred", (1, .10, .05), .4, emit=3.2), plain("ledg", (.1, 1, .3), .4, emit=4), plain("leda", (1, .5, .05), .4, emit=4), plain("steelgrey", (.13, .15, .14), .42, .3), plain("dialwhite", (.62, .60, .54), .4), plain("bandblue", (.03, .16, .62), .4), plain("bandwhite", (.62, .62, .58), .4), plain("ceramic", (.32, .20, .13), .2, coat=.5), plain("busbar", (.50, .22, .09), .3, 1.0)
    for i, c in enumerate(((.5, .04, .03), (.45, .30, .03), (.04, .25, .08), (.03, .10, .40))):
        plain(f"cable{i}", c, .5)


def band(x, z, mat="bandblue", y=.012):
    """A cut hospital wristband: an open strip, curled."""
    M, r = at(x, z, y, rnd.uniform(0, 360)), rnd.uniform(.028, .04)
    tube([M @ Vector((r * math.cos(a * .5) * 1.5, r * math.sin(a * .5), .004 * a % .01)) for a in range(11)], .006, MATS[mat])


def rivet_column(x, z, H, y=0.0):
    P = at(x, z, y)
    box(P, (-.02, -.18, 0), (.02, .18, H), MATS["rustgreen"], .006), box(P, (-.15, -.20, 0), (.15, -.16, H), MATS["rustgreen"], .006), box(P, (-.15, .16, 0), (.15, .20, H), MATS["rustgreen"], .006), box(P, (-.24, -.27, 0), (.24, .27, .09), MATS["rustgreen"], .01), box(P, (-.22, -.25, H - .16), (.22, .25, H), MATS["rustgreen"], .01)
    for i in range(int(H / .17)):
        for s in (-1, 1):
            cylinder(P @ T((s * .09, -.205, .15 + i * .17)) @ RX(90), .013, .008, MATS["rustgreen"], n=6)


def rock(x, z, r, y, n=9, mat="concgrey"):
    """Heap of broken slab: tilted plates and bars."""
    for i in range(n):
        q = r * rnd.uniform(.1, 1)
        a = rnd.uniform(0, 6.28)
        s = rnd.uniform(.25, .75) * (1.2 - q / r * .5)
        P = at(x + q * math.cos(a), z + q * .7 * math.sin(a), y + (r - q) * .35 * rnd.uniform(.5, 1.2), rnd.uniform(0, 360)) @ RX(rnd.uniform(-45, 45)) @ RY(rnd.uniform(-30, 30))
        box(P, (-s, -s * .7, -.11), (s, s * .7, .11), MATS[mat], .03)
        if i % 3 == 0:
            for k in range(3):
                tube([P @ Vector((s - .02, -s * .4 + k * s * .4, 0)), P @ Vector((s + .25, -s * .4 + k * s * .4, .05)), P @ Vector((s + .42, -s * .35 + k * s * .4, -.10))], .010, MATS["rust"])
    A.rubble(x, z, r * .8, 1.4, y, mat=mat, wood=False), debris(x, z, y, 160, r * .8, mat, .03)


class _All:
    def __eq__(self, other):
        return True
    __hash__ = None


# ---------------------------------------------------------------- the platforms. state 0: no car; 1: car at platform two; 2: car run into the end wall
CAR_X, CAR_L = -1.4, 8.4


def subway(state=0):
    mats()
    H, X = 3.8, 10.4
    S0, PIT = 3.2, -1.0
    # platform two, booking hall, pit, platform one
    box(at(0, 0), (-X, -S0, -1.3), (X, 0, 0), MATS["platform"]), box(at(0, 0), (-5.2, -6.6, -.2), (2.7, -S0, 0), MATS["tilefloor" if "tilefloor" in MATS else "platform"])
    box(at(0, 0), (-X, -.10, -.02), (X, .10, .004), MATS["concgrey"], .01), box(at(0, .32), (-X, -.12, 0), (X, .12, .005), MATS["yellowline"])
    box(at(0, 0), (-16, 0, PIT - .1), (16, 6.0, PIT), MATS["ballast"]), box(at(0, 0), (-X, 6.0, -1.3), (X, 8.4, 0), MATS["platform"])
    for i in range(40):
        for z in (-1.5, -4.45):
            box(at(-15 + i * .75, z, PIT), (-.12, -1.15, 0), (.12, 1.15, .06), MATS["trackwood"], .01)
    for z in (-.78, -2.22, -3.73, -5.17):
        box(at(0, z, PIT + .06), (-16, -.035, 0), (16, .035, .13), MATS["railsteel"], .01)
    for z in (-2.95,):                                                      # third rail under its timber board
        box(at(0, z, PIT + .18), (-16, -.04, 0), (16, .04, .08), MATS["rust"], .006), box(at(0, z, PIT + .36), (-9.8, -.12, 0), (9.8, .12, .035), MATS["yellowline"], .004)
        for i in range(14):
            x = -9.4 + i * 1.45
            cylinder(at(x, z, PIT), .06, .18, MATS["ceramic"], n=14), box(at(x, z - .10, PIT + .1), (-.02, -.02, 0), (.02, .02, .27), MATS["iron"])
    # three sets of steps down into the pit
    for x in (-8.6, 4.2, 9.2):
        for i in range(4):
            box(at(x, 0), (-.55, .02 + i * .28, PIT), (.55, .02 + (i + 1) * .28, -.2 * (i + 1) - .0), MATS["concgrey"], .012), box(at(x, 0), (-.55, .02 + i * .28, -.2 * (i + 1)), (.55, .07 + i * .28, -.2 * (i + 1) + .004), MATS["yellowline"])
        for s in (-.55, .55):
            tube([at(x + s, .02, .95).translation, at(x + s, -.05, .95).translation, at(x + s, -1.1, .05).translation, at(x + s, -1.12, PIT).translation], .02, MATS["railsteel"]), tube([at(x + s, .02, 0).translation, at(x + s, .02, .95).translation], .02, MATS["railsteel"])
    # walls
    tq = "tilesq"
    Sa, Sb = at(-5.2, S0, 0, 180), at(X, S0, 0, 180)
    K.slab(Sa, X - 5.2, H, tq, None)
    def dispatch(F, w, h):                                                   # the dispatcher's bay window over the platform
        box(F, (-w / 2, 0, 0), (w / 2, .16, 1.0), MATS[tq]), box(F, (-w / 2 - .05, -.10, .96), (w / 2 + .05, .16, 1.04), MATS["enamel"], .01), box(F, (-w / 2, 2.4, 0), (w / 2, 2.5, 3.2), MATS["panelolive" if "panelolive" in MATS else "paintcream"])
        for i in range(5):
            x = -w / 2 + i * w / 4
            box(F, (x - .03, -.02, 1.04), (x + .03, .08, h), MATS["rustgreen"], .006)
        for i in (0, 1, 3):
            quad(F @ T((-w / 2 + (i + .5) * w / 4, .03, 1.04 + (h - 1.04) / 2)), w / 4 - .06, h - 1.06, "dirtyglass")
        lamp("AREA", F @ Vector((0, 1.4, 2.6)), 45, WARM, 1.2, aim=F @ Vector((0, -1.2, .4))), lamp("POINT", F @ Vector((.8, 1.2, 1.7)), 20, GREEN, .2)
        text(F @ T((0, -.03, h + .16)), "DISPATCHER", .14, MATS["enamel"], depth=.004)
    K.slab(Sb, X - 2.7, H, tq, None, [(1.8, .95, 2.1, "metal", "STAFF"), (4.5, 2.7, 2.35, dispatch)])
    HW, HE, HS = at(-5.2, 6.6, 0, 90), at(2.7, S0, 0, -90), at(2.7, 6.6, 0, 180)
    K.slab(HW, 3.4, H, tq, None), K.slab(HE, 3.4, H, tq, None)
    def closed_stairs(F, w, h):
        RU.stairs_up(F, w, h), quad(F @ T((0, -.035, h + .28)), 1.9, .54, "bwx_exitpark")
        for i in range(int(w / .13)):
            x = -w / 2 + .06 + i * .13
            tube([F @ Vector((x, .04, 0)), F @ Vector((x, .04, h))], .012, MATS["iron"])
        for z in (.1, 1.2, h - .1):
            box(F, (-w / 2, .02, z), (w / 2, .06, z + .05), MATS["iron"], .004)
        K.chain(F @ Vector((-.2, -.03, 1.15)), F @ Vector((.25, -.03, 1.1)), .14, .016)
    K.slab(HS, 7.9, H, tq, None, [(2.0, 2.4, 2.6, closed_stairs)])
    K.slab(at(X, -9, 0, -90), 9, H, tq, None, [(4.55, 6.2, 3.3, lambda F, w, h: box(F, (-w / 2, 5, -1.2), (w / 2, 5.1, h), MATS["black"]))]) if False else None
    K.slab(at(X, 0, 0, -90), 3.2, H, tq, None, [(1.7, 1.05, 2.1, "metal", "TUNNEL")]), K.slab(at(-X, 3.2, 0, 90), 3.2, H, tq, None)
    N = at(-X, -8.4)
    K.slab(N, 2 * X, H, tq, None)
    for s in (-1, 1):                                                       # tunnel mouths
        box(at(s * X, -3.0), (-.1 if s < 0 else 0, -3.1, H - .7), (0 if s < 0 else .1, 3.0, H), MATS["concgrey"]), box(at(s * 16, -3.0), (-.1, -3.2, -1.2), (.1, 3.2, H), MATS["black"]), box(at(s * 13.2, 0), (-2.9, 0, -1.2), (2.9, .1, H), MATS["concgrey"]), box(at(s * 13.2, -6), (-2.9, 0, -1.2), (2.9, .1, H), MATS["concgrey"]), box(at(s * 13.2, -3), (-2.9, -3.1, H - .75), (2.9, 3.1, H - .7), MATS["concgrey"])
        box(at(s * X, -7.2), (-.1, -1.2, 0), (.1, 1.2, H), MATS[tq])
    ceil = [(1.8, -6.9, 1.4, .9), (-3.2, -6.6, .8, .6)]
    A.torn_ceiling(-16, -8.4, 16, 0.0, H, "concgrey", ceil), box(at(0, 0), (-X, -S0, H), (X, 0, H + .1), MATS["concgrey"]), box(at(0, 0), (-5.2, -6.6, H - .5), (2.7, -S0, H - .4), MATS["concgrey"]), box(at(0, S0), (-5.2, -.02, H - .5), (2.7, .14, H), MATS[tq])
    for z in (.95, 3.0):
        for F, n in ((Sa, X - 5.2), (N, 2 * X)):
            box(F, (0, -.012, z), (n, 0, z + .07), MATS["bandblue"])
    quad(Sa @ T((2.6, -.02, 2.35)), 2.6, .47, "bwx_line2"), quad(N @ T((14.6, -.02, 2.35)), 3.2, .58, "bwx_line2"), quad(N @ T((3.4, -.02, 2.35)), 3.2, .58, "bwx_line2"), quad(N @ T((18.0, -.02, 1.75)), 1.75, .98, "sg_ad"), quad(Sa @ T((4.4, -.02, 1.6)), 1.3, .73, "sg_ad2")
    for x in (-7.6, -5.2, 2.7, 7.3):
        rivet_column(x, 2.92 if x not in (-5.2, 2.7) else 3.1, H)
    for x in (-8, -4, 0, 4, 8):
        rivet_column(x, -6.35, H)
        box(at(x, -3), (-.12, -3.1, H - .3), (.12, 3.4, H), MATS["rustgreen"], .01)
    # end wall of track two: concrete block, sleepers and the striped buffer; signal above
    B = at(-X + .1, -1.5)
    box(B, (-.6, -1.4, PIT), (.5, 1.4, .55), MATS["concgrey"], .03), box(B, (.5, -1.2, -.55), (.62, 1.2, -.05), MATS["trackwood"], .02)
    for i in range(8):
        box(B @ T((.51, -1.2 + i * .33, .08)) @ RX(35), (0, -.05, -.22), (.02, .05, .22), MATS["yellowline"])
    for y in (-.7, .7):
        cylinder(B @ T((.6, y, -.28)) @ RY(90), .15, .28, MATS["enamelred"], n=22)
    # platform one came down with the street above it
    rock(1.6, -7.0, 1.9, 0, 16), rock(2.6, -5.6, 1.2, PIT, 8), rock(-3.4, -7.3, 1.0, 0, 7), L("SPOT", 2.0, H + .6, -7.0, 420, SODIUM, .15, (1.8, 0, -6.8), angle=70, blend=.6), A.shaft((2.0, H + .3, -7.0), (1.7, .4, -6.8), .6, 1.1, (1, .7, .4), .07)
    for x in (.8, 1.5, 2.4):
        tube([at(x, -6.9, H + .2).translation, at(x + rnd.uniform(-.3, .3), -6.6, H - 1.0).translation], .012, MATS["rust"])
    # furniture of the platform: benches (one of them hides eleven cut blue bands), board, breaker bracket, remote bracket
    K.seats(at(-6.6, 2.72, 0, 0), 3), K.seats(at(-8.9, 2.72, 0, 0), 2), K.seats(at(6.0, 1.9, 0, 0) @ T((0, 0, .42)) @ RX(-88), 3)
    for i in range(11):
        band(-7.1 + rnd.uniform(-.35, .75), 2.45 + rnd.uniform(-.25, .28))
    for i in range(3):
        band(-5.9 + rnd.uniform(-.2, .2), 2.2 + rnd.uniform(-.2, .2), "bandwhite")
    Br = at(3.55, 3.04)                                                      # plate of the main breaker, cables, warning; the lever and lamp are live
    box(Br, (-.42, -.10, .75), (.42, .10, 2.05), MATS["steelgrey"], .012), box(Br, (-.32, -.115, .95), (.32, -.10, 1.62), MATS["black"], .005), quad(Br @ T((0, -.112, 1.84)), .60, .30, "bwx_third")
    for x in (-.25, 0, .25):
        pipe_run([(3.55 + x, 2.05, 3.02), (3.55 + x, 3.7, 3.02)], .03, "iron")
    L("SPOT", 3.55, 3.3, 1.9, 110, WARM, .05, (3.55, 1.3, 3.0), angle=70, blend=.7)
    Rb = at(-7.6, 2.60)                                                      # box for the car's remote on the first column, seen from the pit too
    box(Rb, (-.17, -.10, 1.05), (.17, .02, 1.55), MATS["yellowline"], .01), box(Rb, (-.12, -.108, 1.12), (.12, -.10, 1.40), MATS["black"], .004), text(Rb @ T((0, -.11, 1.47)), "CAR", .07, MATS["ink"], depth=.002), L("SPOT", -7.6, 3.2, 1.6, 70, WARM, .05, (-7.6, 1.2, 2.6), angle=70, blend=.7)
    # booking hall: turnstiles, booth, clocks
    for i in range(5):
        x = -4.35 + i * .95
        P = at(x, 3.95)
        box(P, (-.12, -.45, 0), (.12, .45, .98), MATS["stainless"], .02), box(P, (-.13, -.46, .98), (.13, .46, 1.02), MATS["steelgrey"], .006)
        if i < 4:
            for a in (90, 210, 330):
                tube([P @ Vector((.12, 0, .82)), P @ Vector((.12 + (.42 if a == 90 else .12), 0, .82 + (.0 if a == 90 else -.30 if a == 210 else .28)))], .018, MATS["chrome"])
    Bo = at(1.55, 5.55, 0, 0)
    box(Bo, (-1.05, -.85, 0), (1.05, .95, 1.05), MATS["rustgreen"], .02), box(Bo, (-1.10, -.92, 1.05), (1.10, 1.0, 1.10), MATS["bench"], .01), box(Bo, (-1.1, -.9, 2.45), (1.1, 1.0, 2.75), MATS["rustgreen"], .02), text(Bo @ T((0, -.91, 2.6)), "TICKETS", .20, MATS["signW"], depth=.01)
    for x in (-1.02, -.35, .35, 1.02):
        box(Bo, (x - .03, -.86, 1.1), (x + .03, -.80, 2.45), MATS["rustgreen"], .005)
    quad(Bo @ T((-.68, -.83, 1.78)), .6, 1.3, "dirtyglass"), quad(Bo @ T((.68, -.83, 1.78)), .6, 1.3, "dirtyglass"), lamp("POINT", Bo @ Vector((0, 0, 2.2)), 34, WARM, .15), put("CashRegister_01", Bo @ T((.4, -.3, 1.1)) @ RZ(170), s=.9), A.mark(Bo @ T((-.68, -.85, 1.7)), "hands", .5, 4)
    quad(HW @ T((1.7, -.02, 1.8)), 1.35, .95, "sg_routemap") if False else quad(HW @ T((1.7, -.02, 1.8)), 1.3, .9, "citymap")
    # who waited, who was collected
    A.luggage(-1.6, 1.9, 30, 5), A.luggage(1.0, 2.3, -40, 4), put("wheelchair_01", (6.9, 2.3, 0, 150)), A.corpse("prone_man", -3.4, 1.4, 65, pool=1.1), A.corpse("sit_woman", -9.6, 1.2, 90, pool=.7), A.corpse("sit_cop", 8.0, 2.95, 180, pool=.8), A.corpse("slump_man", -2.2, 5.9, 180, y=-.02) if False else A.corpse("sit_man", -4.85, 5.4, 90, pool=.7)
    for i in range(16):
        A.shoe(rnd.uniform(-4, 9), rnd.uniform(.5, 2.6), side=rnd.random() < .5, mat=rnd.choice(("rubber", "panelwood", "clothC")), s=rnd.choice((1, 1, .9, .6)))
    A.trace(-2.6, 1.0, "drag0", .8, 95, .006, 2.6), A.trace(5.4, 1.0, "drag1", .7, 85, .006, 2.4), A.trace(8.6, 1.2, "steps", .5, 88, .006), A.trace(6.8, .9, "steps", .5, 95, .006), A.mark(Sa @ T((.9, -.03, 1.5)), "w_bitten", 1.5, -2), A.bullets(Sb, 6.9, 1.5, 9, .5, .3), A.casings(7.2, 1.8, 40, .5), A.garment(.2, 1.1, "clothA"), A.garment(3.2, -4.1, "clothB", y=PIT + .06)
    put("cardboard_box_01", (9.7, 2.7, 0, 15)), put("wooden_military_crate", (-9.7, 2.72, 0, 90)) if False else None, put("metal_trash_can", (4.9, 2.8)), A.drop("vintage_suitcase", -1.0, -4.4, 40, (90, 0), PIT + .06, only="suitcase_01")
    papers(1, 1.4, .003, 26, 2.6, ("doc0", "doc3", "newspaper")), papers(-1.4, 4.9, .003, 14, 1.0, ("doc0", "newspaper")), debris(0, 1.4, 0, 240, 4.5, "concgrey", .014), debris(0, -3, PIT, 260, 5, "concgrey", .03), flat(-1.2, 2.0, .004, 2.8, 1.4, "puddle"), flat(7.6, 1.0, .004, 2.2, 1.2, "puddle", 10), flat(-4.0, -4.4, PIT + .01, 5.0, 1.4, "puddle", 3), flat(5.6, -1.5, PIT + .01, 3.6, 1.0, "puddle", 3)
    Bd = at(.4, 1.0, 3.0)                                                    # hanging board
    for s in (-1, 1):
        tube([Bd @ Vector((s * .8, 0, 0)), Bd @ Vector((s * .8, 0, .8))], .012, MATS["iron"])
    box(Bd @ RZ(90), (-.95, -.10, -.20), (.95, .10, .20), MATS["black"], .02) if False else box(Bd, (-.10, -.95, -.20), (.10, .95, .20), MATS["black"], .02)
    for a in (90, -90):
        text(Bd @ RZ(a) @ T((0, -.105, 0)), "NOT IN SERVICE", .15, MATS["led"], depth=.001)
    for z in (3.0,):
        pipe_run([(-X, 3.45, z), (-5.3, 3.45, z)], .06), pipe_run([(2.8, 3.45, z), (X, 3.45, z)], .06)
    if state:
        cx = CAR_X - (3.6 if state == 2 else 0)
        Cw = at(cx, -.16, .02, 0)
        RU.carriage_side(Cw, CAR_L, (-2.8, 2.8), _All(), state == 1)
        for i in range(6):                                                  # track side and tail of the car
            x = cx - 3.5 + i * 1.4
            box(at(x, -2.87, .02), (-.56, 0, .92), (.56, .02, 1.78), MATS["black"], .01), quad(at(x, -2.895, 1.37, 180), 1.04, .80, "dirtyglass" if i % 3 else "pane"), box(at(x, -2.87, .02), (.60, 0, -.12), (.70, .035, 2.42), MATS["trainskin"], .008)
        box(at(cx, -2.87, .02), (-4.2, 0, .55), (4.2, .03, .72), MATS["busstripe"], .004), box(at(cx, -2.87, .02), (-4.2, 0, .86), (4.2, .04, .90), MATS["stainless"], .004)
        G = at(cx + CAR_L / 2 + .04, -1.5, .02, 90)
        box(G, (-.42, -.05, 0), (.42, 0, 2.05), MATS["stainless"], .01), box(G, (-.32, -.06, 1.0), (.32, -.045, 1.85), MATS["black"], .01), quad(G @ T((-.85, -.02, 1.4)), .6, .75, "dirtyglass"), quad(G @ T((.85, -.02, 1.4)), .6, .75, "dirtyglass"), box(G, (-1.3, -.03, .55), (1.3, 0, .72), MATS["busstripe"], .004)
        for x in (-1.05, 1.05):
            cylinder(G @ T((x, -.02, .36)) @ RX(90), .08, .03, MATS["redglow"], n=18)
        lamp("POINT", G @ Vector((0, -.7, .5)), 14, RED, .1)
        for s in (-2.35, -.7, .7, 2.35):                                    # bogies in the pit
            for z in (-.75, -2.2):
                cylinder(at(cx + s * 1.2, z, PIT + .55) @ RX(90), .40, .12, MATS["railsteel"], n=26)
        box(at(cx, -1.5, PIT + .35), (-3.6, -.9, 0), (3.6, .9, .45), MATS["black"], .02)
        E_ = at(cx - CAR_L / 2, -1.5, 0, -90) if False else at(cx - CAR_L / 2, -1.5, 0, 90) @ RZ(180)
        F = at(cx - CAR_L / 2, -1.5, .02, -90)                                # front of the car, looking west
        for x in (-.85, .85):
            cylinder(F @ T((x, -.04, .55)) @ RX(90), .11, .04, MATS["signW" if state == 1 else "tubeoff"], n=24)
        quad(F @ T((0, -.05, 1.45)), 1.5, .8, "dirtyglass"), box(F, (-1.3, -.045, .25), (1.3, -.02, .42), MATS["bandblue"]), text(F @ T((0, -.05, 2.15)), "NO PASSENGERS", .16, MATS["led"], depth=.002)
        if state == 1:
            lamp("SPOT", F @ Vector((0, -.3, .55)), 900, (1, .9, .7), .1, aim=F @ Vector((0, -6, -.6)), angle=60, blend=.6)
        else:
            A.glass_bits(cx - 4.5, -.2, 160, .4), rock(-9.4, -1.6, .9, PIT + .3, 6), L("POINT", -9.2, .2, -1.5, 60, (.6, .75, 1), .1)
        L("AREA", cx + 1, 3.5, 1.0, 60, COLD, 2.0, (cx, 1.0, -.2)), L("AREA", cx, 3.5, -4.4, 90, (.6, .8, 1), 2.5, (cx, .8, -2.9)), A.mark(at(cx + 1.2, -.15, 1.25, 0), "hands", 1.1, 3, off=.02), A.mark(at(cx - .6, -.15, 1.2, 0), "handdrag", .42, -4, off=.02)
    # light: a cold pair of tubes at each end, a warm hall, red in the tunnel
    K.tube_light(at(7.6, 1.5, H), 1.5, 1.0, hang=.35, energy=110), K.tube_light(at(1.6, 1.5, H), 1.5, 0, hang=.35, loose=24), K.tube_light(at(-3.6, 1.5, H), 1.5, .85, hang=.35, energy=110), K.tube_light(at(-8.8, 1.5, H), 1.5, .15, hang=.35, energy=60), K.tube_light(at(-1.4, 5.2, H - .5), 1.4, .7, energy=70)
    L("POINT", 13.6, .2, -1.5, 90, RED, .3), L("POINT", -13.6, .4, -4.4, 90, COLD, .3), L("AREA", -1.0, 3.4, -4.4, 110, (.6, .8, 1), 3.0, (0, -1, -4.0)), L("AREA", 6.8, 3.4, -3.6, 95, (.6, .8, 1), 2.4, (6.8, -1, -3.2)), K.beacon(at(-9.9, -4.4, 2.4, 90) @ RX(90), 22)


SUBCAMS = [((9.9, 2.75, 1.55), (-4.6, .15, .55), 27), ((7.4, 1.9, -6.7), (.4, .25, .9), 24), ((-9.3, -.42, -4.9), (3.6, .25, -1.9), 25), ((2.3, 3.0, 3.35), (-3.6, .3, 4.3), 22), ((-9.9, 2.75, 1.6), (4.6, .1, .5), 27), ((-3.4, 2.9, -7.9), (4.6, -.8, -2.2), 24)]


# ---------------------------------------------------------------- the dispatcher's office: safe room
def room_s_disp():
    mats()
    x0, z0, x1, z1, H = -3.2, -2.5, 3.2, 2.5, 2.8
    I.floor(x0, z0, x1, z1, "linobrown"), K.tile_ceiling(x0, z0, x1, z1, H, .08, .05)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    def bay(F, w, h):
        box(F, (-w / 2, 0, 0), (w / 2, .16, .98), MATS["paintcream"]), box(F, (-w / 2 - .04, -.14, .96), (w / 2 + .04, .16, 1.0), MATS["bench"], .008)
        for i in range(5):
            x = -w / 2 + i * w / 4
            box(F, (x - .03, -.02, 1.0), (x + .03, .08, h), MATS["rustgreen"], .006)
        box(F, (-7, .3, -.1), (7, 3.4, 0), MATS["platform"]), box(F, (-7, 3.0, 0), (7, 3.25, .006), MATS["yellowline"]), box(F, (-7, 3.4, -1.1), (7, 9.4, -1.0), MATS["ballast"]), box(F, (-7, 11.4, -1), (7, 11.5, 3.8), MATS["tilesq"]), box(F, (-7, 9.4, -1.1), (7, 11.4, 0), MATS["platform"]), box(F, (-7, .3, 3.7), (7, 11.4, 3.8), MATS["concgrey"])
        for z in (4.18, 5.62, 7.13, 8.57):
            box(F, (-7, z - .035, -.95), (7, z + .035, -.8), MATS["railsteel"])
        for x in (-4.0, 1.4, 5.6):
            box(F, (x - .15, .42, 0), (x + .15, .8, 3.7), MATS["rustgreen"], .01)
        quad(F @ T((1.0, 11.38, 2.3)), 3.2, .58, "bwx_line2"), lamp("AREA", F @ Vector((-2.4, 1.8, 3.4)), 160, COLD, 1.2, aim=F @ Vector((-2.4, 1.8, 0))), lamp("AREA", F @ Vector((2.6, 6.8, 3.4)), 220, COLD, 2.0, aim=F @ Vector((2.4, 7.2, -1))), lamp("POINT", F @ Vector((6.4, 6.0, .4)), 90, RED, .3)
    K.slab(N, 6.4, H, "panelwood", "paintcream", 1.1, [(5.35, .95, 2.1, "metal", "PLATFORM"), (2.6, 3.4, 2.4, bay)], band="mahogany"), K.slab(S, 6.4, H, "panelwood", "paintcream", 1.1, band="mahogany"), K.slab(W, 5, H, "panelwood", "paintcream", 1.1, band="mahogany"), K.slab(E, 5, H, "panelwood", "paintcream", 1.1, [(3.6, .95, 2.1, "metal", "TUNNEL")], band="mahogany")
    # lever frame under the window: three big levers' quadrant (levers live), brass plates A B C
    F = at(-.6, -1.95)
    box(F, (-1.5, -.24, 0), (1.5, .34, .62), MATS["rustgreen"], .02), box(F, (-1.55, -.28, .62), (1.55, .38, .66), MATS["iron"], .01)
    for i in range(7):
        x = -1.2 + i * .4
        box(F, (x - .05, -.20, .66), (x + .05, .22, .70), MATS["steelgrey"], .006)
        if i not in (1, 3, 5):                                              # dead levers of closed tracks
            tube([F @ Vector((x, 0, .68)), F @ Vector((x, .14, 1.28))], .018, MATS["iron"]), cylinder(F @ T((x, .14, 1.27)), .026, .13, MATS["black"], n=14)
        else:
            cylinder(F @ T((x, -.27, .45)) @ RX(90), .085, .015, MATS["oldbrass"], n=26), text(F @ T((x, -.29, .45)), "ABC"[i // 2], .11, MATS["ink"], depth=.002)
    # track diagram on the west wall, turnout card, two phones
    D = W @ T((3.1, -.04, 1.85))
    box(D, (-1.25, -.04, -.48), (1.25, .04, .48), MATS["mahogany"], .012), quad(D @ T((0, -.045, 0)), 2.36, .82, "bwx_board"), lamp("AREA", D @ Vector((0, -.7, .1)), 14, GREEN, 1.4, aim=D @ Vector((0, -3, -1)))
    A.picture(N @ T((.5, -.03, 1.75)), "bwx_turnout", .62, -2, 0)
    h = put("metal_office_desk", (-2.45, .35, 0, 90))
    K_ = at(-2.45, .35, h, 90)
    put("vintage_telephone_wall_clock", K_ @ T((.45, .05, 0)), s=.8), put("cassette_player", K_ @ T((-.05, .0, 0)) @ RZ(12)), I.bankers_lamp(K_ @ T((-.55, .12, 0))), papers(-2.4, .5, h + .002, 6, .16), put("plastic_thermos", K_ @ T((.18, .16, 0))), put("binder_notebook", K_ @ T((.2, -.15, 0)) @ RZ(-10)), put("modern_arm_chair_01", (-1.6, .35, 0, -80), s=.92), L("SPOT", -2.2, 2.4, .8, 90, WARM, .05, (-2.4, .7, .8), angle=80, blend=.8)
    # nineteen years of night shifts: cot, coats, photo of a brother, kettle
    put("vintage_day_bed", (-1.9, 2.0, 0, 180), s=.85), A.garment(-1.8, 1.95, "clothB", 95, .45, 2.0), put("throw_pillows_01", (-2.7, 2.1, .42, 20), s=.8), put("painted_wooden_nightstand", (-.55, 2.2, 0, 180), s=.9), put("standing_picture_frame_01", (-.5, 2.15, .55, 190)), put("vintage_oil_lamp", (-.72, 2.2, .55)), L("POINT", -.7, .95, 2.1, 24, (1, .6, .28), .05)
    Lk = S @ T((1.1, 0, 0))
    for i in range(3):
        box(Lk, (-.95 + i * .48, -.45, 0), (-.95 + (i + 1) * .48 - .01, 0, 1.85), MATS["rustgreen"], .008), text(Lk @ T((-.71 + i * .48, -.455, 1.6)), ("LOIS", "EDDIE", "SAM")[i], .07, MATS["enamel"], depth=.001)
    put("wooden_military_crate", (2.7, -.45, 0, -90), s=.95), put("small_oil_can_01", (2.75, .3, 0, 0)), put("vintage_electric_kettle", (.62, 2.2, 0, 20)) if False else None, I.radiator(E @ T((1.6, 0, 0)), .9), A.picture(E @ T((1.6, -.02, 1.75)), "sg_duty", .5, 2, 0), A.picture(S @ T((3.1, -.02, 1.75)), "calendar", .3, -3), put("wall_clock", E @ T((2.7, -.01, 2.2)), wall=True, s=.8), flat(.4, .5, .004, 2.4, 1.6, "rug_blue"), papers(.6, .4, .008, 4, .5)
    K.tube_light(at(.9, .6, H), 1.2, .32), L("POINT", 2.4, 2.2, 1.4, 14, WARM, .25), L("AREA", -.6, 2.3, -3.2, 45, COLD, 1.8, (-.4, .4, .5))


# ---------------------------------------------------------------- substation
def transformer(M, h=1.7):
    box(M, (-.62, -.45, .12), (.62, .45, h), MATS["rustgreen"], .03), box(M, (-.72, -.55, 0), (.72, .55, .12), MATS["concgrey"], .01), box(M, (-.68, -.51, h), (.68, .51, h + .06), MATS["rustgreen"], .01)
    for i in range(11):
        x = -.58 + i * .116
        box(M, (x - .012, -.58, .28), (x + .012, -.45, h - .15), MATS["rustgreen"], .006)
    for x in (-.38, 0, .38):
        lathe(M @ T((x, 0, h + .06)), [(.05, 0)] + [(r, .05 + i * .035) for i, r in enumerate((.075, .045, .072, .045, .068, .045, .062, .04))] + [(.02, .34), (.02, .42), (0, .42)], MATS["ceramic"], 18)


def room_pump():
    mats()
    x0, z0, x1, z1, H = -3.8, -2.8, 3.8, 2.8, 3.4
    I.floor(x0, z0, x1, z1, "concgrey"), box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS["concgrey"])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 7.6, H, "tilesq", None, [(1.5, 1.1, 2.1, "metal", "TUNNEL")]), K.slab(S, 7.6, H, "tilesq", None), K.slab(W, 5.6, H, "tilesq", None), K.slab(E, 5.6, H, "tilesq", None)
    # three transformers, bus bars overhead on porcelain
    for i, x in enumerate((-.2, 1.45, 3.05)):
        M = at(x, 2.05, 0, 180)
        transformer(M) if i != 1 else transformer(M, 1.7), text(M @ T((0, -.60, .6)), "123"[i], .3, MATS["enamel"], depth=.004)
    for i in range(3):
        y, z = 2.62 + i * .16, 2.05 - .38 + i * .38
        tube([at(-3.7, z, y).translation, at(3.7, z, y).translation], .022, MATS["busbar"])
        for x in (-2.4, .6, 2.4):
            tube([at(x, z, y).translation, at(x, z, H).translation], .012, MATS["iron"]), lathe(at(x, z, y + .02), [(.02, 0), (.05, .03), (.03, .06), (.05, .09), (.02, .13)], MATS["ceramic"], 16)
    # switchboard: marble panel with three big gauges (needles live), six open knife switches, breaker recess in the middle
    P = E @ T((2.5, -.45, 0))
    box(P, (-1.75, -.04, .15), (1.75, .04, 2.35), MATS["marbletop"], .01), box(P, (-1.80, -.06, .05), (1.80, .06, .15), MATS["iron"], .008), [box(P, (s * 1.78 - .03, -.05, .05), (s * 1.78 + .03, .05, 2.4), MATS["iron"], .005) for s in (-1, 1)]
    for i in range(3):
        G = P @ T((-1.05 + i * 1.05, -.05, 1.80))
        lathe(G @ RX(90), [(.30, 0), (.31, .06), (.27, .08), (.26, .05)], MATS["oldbrass"], 40), cylinder(G @ RX(90), .27, .045, MATS["dialwhite"], n=40)
        for k in range(11):
            a = math.radians(-120 + k * 24)
            box(G @ RY(math.degrees(a)), (-.006, -.050, .19), (.006, -.046, .245), MATS["black"])
        for k in range(6):
            box(G @ RY(24 + k * 9), (-.018, -.050, .15), (.018, -.046, .18), MATS["ledg"])
        text(G @ T((0, -.05, -.13)), f"BANK {i + 1}", .06, MATS["ink"], depth=.001), lamp("POINT", G @ Vector((0, -.4, .3)), 7, WARM, .05)
    for i, (x, s) in enumerate(((-1.35, "A"), (-1.05, "B"), (-.75, "C"))):    # three charging buttons
        box(P, (x - .10, -.07, 1.02), (x + .10, -.04, 1.26), MATS["black"], .006), cylinder(P @ T((x, -.07, 1.17)) @ RX(90), .040, .03, MATS["enamelred"], n=20), text(P @ T((x, -.075, 1.06)), s, .06, MATS["enamel"], depth=.001)
    box(P, (-.34, -.12, .55), (.34, -.04, 1.35), MATS["black"], .01), text(P @ T((0, -.125, 1.42)), "TRACTION", .10, MATS["ink"], depth=.002)
    for i in range(4):
        x = .62 + i * .28
        for z in (.62, 1.0):
            box(P, (x - .05, -.10, z), (x + .05, -.04, z + .06), MATS["busbar"], .004)
        box(P @ T((x, -.09, .66)) @ RX(28 if i in (1, 3) else 2), (-.02, -.012, 0), (.02, .012, .40), MATS["busbar"], .003), cylinder(P @ T((x, -.09, .66)) @ RX(28 if i in (1, 3) else 2) @ T((0, -.02, .36)) @ RX(90), .022, .11, MATS["black"], n=12)
    quad(P @ T((1.45, -.05, 1.25)) if False else W @ T((1.4, -.03, 1.8)), .7, .35, "bwx_third")
    # clerk's table with the charter sheet, tools, rubber mats
    box(at(-3.15, 1.0), (-.38, -.62, .74), (.38, .62, .78), MATS["bench"], .008), [box(at(-3.15, 1.0), (sx - .03, sy - .03, 0), (sx + .03, sy + .03, .74), MATS["bench"]) for sx in (-.33, .33) for sy in (-.56, .56)]
    I.bankers_lamp(at(-3.35, .6, .78, 90)), papers(-3.1, 1.05, .785, 5, .12), put("clipboard", at(-3.05, 1.2, .79, 20)), put("metal_stool_01", (-2.5, 1.1, 0, 0)), put("metal_toolbox", (-2.9, -.3, 0, 80)), box(at(2.35, -.3), (-.45, -1.7, 0), (.45, 1.7, .015), MATS["rubber"], .004), put("wooden_ladder", at(-3.65, 2.2, 0, 90) @ RX(-8), s=.95), put("old_gas_mask", (-3.2, .75, .78, 120))
    A.corpse("sit_worker", -.9, -2.55, 0, pool=.7), A.corpse("prone_hazmat", .5, .1, 110, pool=1.2), A.trace(-1.2, -.6, "drag1", .8, 150, length=2.0), A.mark(N @ T((3.6, -.03, 1.55)), "w_down", 1.2, 3), flat(-1.5, .6, .004, 2.4, 1.4, "puddle"), papers(-.6, -.4, .003, 8, 1.0), debris(0, 0, 0, 120, 2.0, "concgrey", .014), A.rubble(-1.4, 2.3, .3, .5, mat="concgrey", wood=False)
    for p in ([(3.35, .2, .3), (2.6, .02, .4), (.6, .02, .9), (-.2, .02, 1.4)], [(3.35, .2, -.6), (1.6, .02, -.7), (-.8, .02, -1.0), (-2.2, .02, -2.7)]):
        tube([at(x, z, y).translation for x, y, z in p], .028, MATS["black"])
    K.caged_bulb(at(-1.4, -.4, H - .01) @ RX(180), 26, True), L("SPOT", -1.4, 3.2, -.4, 300, WARM, .06, (-1.3, 0, -.4), angle=135, blend=.8), K.tube_light(at(1.9, -.3, H), 1.2, .6), K.beacon(at(3.7, 2.4, 2.9, -90) @ RX(90), 18), L("POINT", 1.0, 1.0, 2.6, 26, (1, .5, .15), .1)


# ---------------------------------------------------------------- the emergency shaft: sixteen metres of iron stair round four walls
def shaft_floor(x, z):
    a = 1.75
    if x < -a and z > -a:
        return max(0.0, min(1.4, (a + .2 - z) / (2 * a) * 1.4))
    if z < -a and x < a:
        return 1.4 + max(0.0, min(1.4, (x + a) / (2 * a) * 1.4))
    if x > a and z < a:
        return 2.8 + max(0.0, min(1.4, (z + a) / (2 * a) * 1.4))
    return 4.2 if x > a else 0.0


def drips():
    """Water running down a wall from a ledge: many thin streaks, dense above, gone below."""
    for name, col, k in (("drip", (.012, .014, .010, 1), .92), ("driprust", (.11, .040, .014, 1), .75)):
        m, n = kit.new_mat(name)
        uv = n.new("ShaderNodeTexCoord").outputs["UV"]
        sx = n.new("ShaderNodeSeparateXYZ", {0: uv})
        st = n.noise(n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeNewGeometry").outputs["Position"], 1: (1, 1, .06)}, operation="MULTIPLY").outputs[0], 9, 5)
        edge = n.math("MULTIPLY", n.ramp(sx.outputs[0], 0, .25), n.ramp(n.math("SUBTRACT", 1.0, sx.outputs[0]), 0, .25))
        a = n.math("MULTIPLY", n.math("MULTIPLY", n.ramp(n.math("ADD", st, n.math("MULTIPLY", n.math("SUBTRACT", sx.outputs[1], .5), .30)), .50, .64), edge), k)
        n.surface(n.new("ShaderNodeMixShader", {0: a, 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .12 if name == "drip" else .7}).outputs[0]}))


def ladder(M, h, cage=True):
    """Iron rung ladder up M's z, rungs along x, climber stands at -y."""
    for sx in (-.22, .22):
        box(M, (sx - .025, -.01, 0), (sx + .025, .01, h), MATS["rustpaint"])
    for i in range(int(h / .3)):
        cylinder(M @ T((-.22, 0, .2 + i * .3)) @ RY(90), .013, .44, MATS["rustpaint"], n=8)
    if cage:
        k = 0
        while 2.3 + k * .75 < h:
            z = 2.3 + k * .75
            tube([M @ Vector((.36 * math.cos(math.pi + a * math.pi / 10), -.02 + .72 * math.sin(math.pi + a * math.pi / 10), z)) for a in range(11)], .016, MATS["rustpaint"]), tube([M @ Vector((-.36, -.02, z)), M @ Vector((-.22, 0, z))], .014, MATS["rustpaint"]), tube([M @ Vector((.36, -.02, z)), M @ Vector((.22, 0, z))], .014, MATS["rustpaint"])
            k += 1
        for a in (1, 3, 5, 7, 9):
            t = math.pi + a * math.pi / 10
            tube([M @ Vector((.36 * math.cos(t), -.02 + .72 * math.sin(t), 2.3)), M @ Vector((.36 * math.cos(t), -.02 + .72 * math.sin(t), 2.3 + (k - 1) * .75))], .010, MATS["rustpaint"])


def room_s_shaft():
    mats()
    R, a, H = 2.95, 1.75, 11.0
    for x_, z_, x2, z2 in ((-R, -R, R, -.85), (-R, .85, R, R), (-R, -.85, -.65, .85), (1.05, -.85, R, .85)):
        box(at(0, 0), (x_, -z2, -.25), (x2, -z_, 0), MATS["concgrey"])
    # the shaft goes on down: the pump well under the floor, ladder and lamps until there is nothing more to see
    for F_, n_ in ((at(-.65, -.85, -16), 1.7), (at(-.65, .85, -16, 90), 1.7), (at(1.05, -.85, -16, -90), 1.7), (at(1.05, .85, -16, 180), 1.7)):
        box(F_, (-.05, 0, 0), (n_ + .05, .2, 15.8), MATS["concmoss"])
    for y in range(2, 15, 3):
        for q in (at(-.65, -.85, -y), at(-.65, .85, -y, 90), at(1.05, -.85, -y, -90), at(1.05, .85, -y, 180)):
            box(q, (0, -.05, 0), (1.7, 0, .14), MATS["rust"])
        lamp("POINT", at(.9, -.6, -y + .4).translation, 26 if y < 9 else 34, RED if y > 8 else (1, .55, .2), .05), cylinder(at(1.0, -.6, -y + .4) @ RY(-90), .05, .09, MATS["redglow" if y > 8 else "bulb"], n=14)
    box(at(.2, 0, -15.6), (-.9, -.9, 0), (.9, .9, .05), MATS["water"]), ladder(at(.2, -.80, -15.5), 15.5, False)
    K.rail([(-.70, 0, -.90), (1.10, 0, -.90), (1.10, 0, .90), (.55, 0, .90)], 1.0, "yellowline", .022, .9), K.rail([(-.70, 0, -.90), (-.70, 0, .90), (-.2, 0, .90)], 1.0, "yellowline", .022, .9)
    box(at(.2, -.85, .005) @ RX(0), (-.8, -.02, 0), (.8, .05, .06), MATS["yellowline"])
    Fs = {s: wall_frame(s, -R, -R, R, R) for s in "NSWE"}
    for s, F in Fs.items():
        K.slab(F, 2 * R, H, "mossbrick" if s in "NE" else "concmoss", None, dict(S=[(3.0, 1.1, 2.1, "open")]).get(s, ()))
        for z in (3.2, 6.4, 9.6):
            box(F, (0, -.08, z), (2 * R, 0, z + .22), MATS["concgrey"], .02)
    def run(M, n=8, rise=.175, run_=.4375, y0=0.0):                          # stair climbing towards M's +x along the wall, tread depth 1.15
        for i in range(n):
            box(M, (i * run_, -.57, y0 + rise * (i + 1) - .03), ((i + 1) * run_ + .03, .57, y0 + rise * (i + 1)), MATS["ironplate"], .004)
        for y in (-.57, .57):
            P0, P1 = M @ Vector((0, y, y0 + .02)), M @ Vector((n * run_, y, y0 + rise * n))
            tube([P0, P1], .035, MATS["iron"])
        for h in (.95, .5):
            tube([M @ Vector((0, .57, y0 + h)), M @ Vector((n * run_, .57, y0 + rise * n + h))], .02, MATS["rustpaint"])
        for i in range(0, n + 1, 2):
            tube([M @ Vector((i * run_, .57, y0 + rise * i)), M @ Vector((i * run_, .57, y0 + rise * i + .95))], .016, MATS["rustpaint"])
    def land(x, z, y):
        box(at(x, z, y), (-.60, -.60, -.05), (.60, .60, 0), MATS["ironplate"], .005)
    q = 2.35
    # local +y must point to the open middle: W flight runs north, N flight runs east, E flight runs south
    run(at(-q, a, 0, 90) @ Matrix.Scale(-1, 4, (0, 1, 0)), y0=0), land(-q, -q, 1.4), run(at(-a, -q, 0, 0) @ Matrix.Scale(-1, 4, (0, 1, 0)), y0=1.4), land(q, -q, 2.8), run(at(q, -a, 0, -90) @ Matrix.Scale(-1, 4, (0, 1, 0)), y0=2.8), land(q, q, 4.2)
    for x, z, y in ((-q, -q, 1.4), (q, -q, 2.8), (q, q, 4.2)):
        for h in (.5, .95):
            if y == 4.2:
                tube([at(q - .57, q - .6, y + h).translation, at(q - .57, q + .57, y + h).translation], .02, MATS["rustpaint"])
    # upper door, its lamp; dead flights further up; light from the grating in the street
    I.door_metal(Fs["E"] @ T((2 * R - .62, -.02, 4.2)), .98, 2.05, "STREET"), lamp("SPOT", at(2.2, 2.3, 6.9).translation, 160, WARM, .06, aim=at(2.3, 2.3, 4.2).translation, angle=110, blend=.8), K.caged_bulb(Fs["E"] @ T((2 * R - .62, -.02, 6.7)) @ RX(90), 20, True)
    box(at(0, 0, H), (-R, -R, 0), (R, R, .1), MATS["black"])
    for i in range(12):
        box(at(-1.1 + i * .2, 0, H - .06), (-.02, -1.2, 0), (.02, 1.2, .05), MATS["iron"])
    L("AREA", 0, H - .15, 0, 900, (.55, .72, 1), 2.0, (0, 0, 0)), A.shaft((0, H - .2, 0), (.1, 0, .1), .9, 1.5, strength=.05)
    for x in (-.5, .5):
        tube([at(x, -R + .10, 0).translation, at(x, -R + .10, H).translation], .06, MATS["rust"]) if x > 0 else tube([at(x, -R + .10, 0).translation, at(x, -R + .10, H).translation], .045, MATS["rustpaint"])
    # what a service shaft carries: caged ladder on, cable trays with sagging bundles, a wet main, a lamp at every landing, streaks under every ledge
    ladder(at(q + .55, .6, 4.2, -90), 6.6), ladder(at(-1.0, R - .12, 0, 180), 10.8)
    for X_, F in ((4.7, Fs["W"]), (.9, Fs["N"])):
        for s_ in (-.22, .22):
            box(F, (X_ + s_ - .015, -.12, 0), (X_ + s_ + .015, -.05, H), MATS["steel"])
        for i in range(24):
            box(F, (X_ - .22, -.08, .3 + i * .45), (X_ + .22, -.06, .33 + i * .45), MATS["steel"])
        for i in range(7):
            x = X_ - .17 + i * .055
            tube([F @ Vector((x + .02 * math.sin(k * 1.3 + i), -.12 - .02 * (i % 2) - (.35 * max(0, 1 - abs(k - 9) / 2.5) if i in (2, 5) else 0), k * .75)) for k in range(int(H / .75) + 1)], .016 + .006 * (i % 3), MATS[("black", "cable0", "black", "cable1", "black", "cable3", "black")[i]])
    drips()
    import random
    r_ = random.Random(4)
    for F in Fs.values():
        for z in (3.2, 6.4, 9.6):
            for i in range(3):
                w_, l_ = r_.uniform(1.0, 2.2), r_.uniform(1.6, 3.0)
                o = quad(F @ T((r_.uniform(w_ / 2, 2 * R - w_ / 2), -.012 - .002 * i, z - l_ / 2)), w_, l_, "drip" if i else "driprust")
                o.visible_shadow = False
    for F, x, z in ((Fs["W"], .7, 3.0), (Fs["N"], 5.2, 4.7), (Fs["E"], 1.2, 7.8), (Fs["S"], 1.4, 2.7), (Fs["S"], 4.6, 6.0)):
        K.caged_bulb(F @ T((x, -.02, z)) @ RX(90), 34 if z < 7 else 14, z != 6.0, (1, .62, .26))
    text(Fs["N"] @ T((2.2, -.02, 7.4)), "EXIT  16 M", .5, MATS["whitepaint"], depth=.003), quad(Fs["W"] @ T((4.6, -.03, 1.9)), .75, .4, "sg_exit") if False else None
    # floor: her badge book fell here first; rain, rucksacks of the ones who climbed, a child's glove
    flat(-.9, 1.3, .004, 1.6, 1.4, "puddle"), A.luggage(1.3, 1.45, 40, 3), put("wooden_crate_01", (1.9, -.6, 0, 10)), put("medical_box", (1.9, -.6, .42, 30)), put("vintage_oil_lamp", (1.45, -1.5, 0)), L("POINT", 1.45, .35, -1.5, 34, (1, .58, .25), .05), A.garment(-.6, .9, "clothC", 40), A.shoe(-.4, -.9, s=.6), A.trace(-.9, 1.5, "steps", .5, 200, .006), A.corpse("sit_worker", .1, -2.2 + .1, 0, pool=.6) if False else None, A.mark(Fs["W"] @ T((3.9, -.03, 1.35)), "hands", .8, 4), A.mark(Fs["S"] @ T((4.75, -.03, 1.6)), "w_hold", 1.1, -3), debris(0, 0, 0, 120, 1.5, "mossbrick", .02), papers(-1.2, 1.2, .006, 6, .4)
    for i in range(2):
        band(1.4 + i * .1, .2, "bandblue")
    L("AREA", -.6, 2.2, 2.6, 26, COLD, .9, (-.4, .5, 0)), L("POINT", -2.0, 2.9, -2.0, 18, WARM, .2)


# ---------------------------------------------------------------- the street under the viaduct
def room_underpass():
    BW.outdoor(), prints()
    plain("bandwhite", (.62, .62, .58), .4), plain("opalbig", (1, .66, .34), .4, emit=3.2)
    x0, z0, x1, z1 = -9.5, -4.0, 9.5, 4.0
    I.floor(-24, -12, 30, 12, "asphalt")
    for z in (-3.6, 3.6):
        box(at(0, z), (-14, -.9, 0), (14, .9, .14), MATS["pavement"], .015)
    for i in range(9):
        box(at(-8 + i * 2.1, 0), (-.55, -.06, 0), (.55, .06, .004), MATS["roadpaint"])
    # three stone-and-steel bays: piers left and right, riveted girders and the deck of the railway
    for x in (-7.2, -1.2, 4.8):
        for s in (-1, 1):
            P = at(x, s * 4.1)
            box(P, (-.75, -.55, 0), (.75, .55, 4.6), MATS["limedark"], .04), box(P, (-.90, -.70, 0), (.90, .70, .7), MATS["limedark"], .05), box(P, (-.92, -.72, 4.3), (.92, .72, 4.65), MATS["limedark"], .04)
            for j in range(7):
                box(P, (-.765, -.565, .7 + j * .55), (.765, .565, .72 + j * .55), MATS["night2" if "night2" in MATS else "black"])
        box(at(x, 0, 4.65), (-.35, -5, 0), (.35, 5, .75), MATS["rustpaint"], .02)
        for k in range(20):
            for s in (-1, 1):
                cylinder(at(x + s * .355, -4.6 + k * .48, 4.8) @ RY(90 * s), .03, .015, MATS["rustpaint"], n=6), cylinder(at(x + s * .355, -4.6 + k * .48, 5.25) @ RY(90 * s), .03, .015, MATS["rustpaint"], n=6)
    box(at(0, 0, 5.4), (-9.6, -5, 0), (6.6, 5, .5), MATS["concgrey"])
    for z in (-3.4, -1.1, 1.1, 3.4):
        box(at(-1.5, z, 5.1), (-8, -.09, 0), (8, .09, .32), MATS["rustpaint"], .01)
    # walls behind the piers: the mural (north), closed arches with a pawnbroker's lock-up (south)
    K.slab(at(-9.6, -5.0), 16.2, 5.4, "brickC", None, base="concbase"), K.slab(at(6.6, 5.0, 0, 180), 16.2, 5.4, "brickC", None, [(4.6, 3.0, 2.8, lambda F, w, h: (box(F, (-w / 2, .1, 0), (w / 2, .14, h), MATS["shutter"]), [box(F, (-w / 2, .085, i * .11), (w / 2, .10, i * .11 + .05), MATS["shutter"], .01) for i in range(int(h / .11))], text(F @ T((0, .06, 1.6)), "R. HADDAD  -  RADIO REPAIR", .16, MATS["whitepaint"], depth=.002)))], base="concbase")
    for x in (-4.2, 1.8):
        quad(at(x, -4.985, 2.0), 4.1, 1.9, "bwx_mural", rep=(1, 1)) if x < 0 else A.mark(at(x, -4.98, 1.9), "w_water", 2.6, -2)
    # west end: the kiosk of the emergency shaft with its open steel door
    Kk = at(-9.6, .2, 0, 90)
    box(Kk, (-4.0, 0, 0), (-1.0, 2.4, 4.4), MATS["brickC"]), box(Kk, (1.0, 0, 0), (4.6, 2.4, 4.4), MATS["brickC"]), box(Kk, (-1.0, 0, 2.5), (1.0, 2.4, 4.4), MATS["brickC"]), K.door_open(Kk, 2.0, 2.5, 1.6), box(Kk @ T((-1.0, -.02, .02)) @ RZ(-110), (0, -.03, 0), (1.05, .03, 2.35), MATS["rustgreen"], .01), text(Kk @ T((0, -.04, 2.85)), "EMERGENCY EXIT", .22, MATS["enamel"], depth=.01), lamp("AREA", Kk @ Vector((0, 1.4, 2.2)), 34, (.55, .72, 1), 1.0, aim=Kk @ Vector((0, -3, 0)))
    # east end: open sky, the park wall and its gate over the road
    for s, a_, b_ in ((-1, -12, -1.6), (1, 1.6, 12)):
        W_ = at(11.6, 0, 0, -90)
        box(W_, (a_, 0, 0), (b_, .35, 1.0), MATS["limedark"], .02), box(W_, (a_, -.05, 1.0), (b_, .40, 1.12), MATS["limedark"], .02)
        for i in range(int((b_ - a_) / .16)):
            tube([W_ @ Vector((a_ + i * .16, .17, 1.1)), W_ @ Vector((a_ + i * .16, .17, 2.6))], .012, MATS["iron"])
        for z in (1.35, 2.45):
            box(W_, (a_, .14, z), (b_, .20, z + .05), MATS["iron"])
        box(W_, (s * 1.6 - .38, -.1, 0), (s * 1.6 + .38, .55, 3.2), MATS["limedark"], .03), lathe(W_ @ T((s * 1.6, .22, 3.2)), [(.30, 0), (.30, .1), (.12, .16), (.30, .42), (.26, .62), (0, .74)], MATS["limedark"], 20)
    text(at(11.6, 0, 0, -90) @ T((0, .1, 3.75)), "RIVERSIDE PARK", .42, MATS["iron"], depth=.05), tube([at(11.75, -1.6, 3.4).translation, at(11.75, -.8, 3.55).translation, at(11.75, 0, 3.6).translation, at(11.75, .8, 3.55).translation, at(11.75, 1.6, 3.4).translation], .04, MATS["iron"])
    for x, z, h, sd in ((14.5, -4, 7, 1), (16, 2.6, 8, 2), (14, 6, 7, 3), (19, -1, 9, 4)):
        K.bare_tree(x, z, h, sd)
    # what the night left: taxi nose against a pier, a shopping cart camp, tents of the ones who lived here
    K.car(at(2.6, -1.9, 0, 72), MATS["cartan"], lights=False), put("covered_car", (-4.6, 2.35, 0, 92)) if False else None
    for x, z, a_, m in ((-3.4, 3.4, 8, "clothD"), (-5.4, 3.35, -6, "clothB")):
        M = at(x, z, .14, a_)
        v = [(-.95, -.8, 0), (.95, -.8, 0), (.95, .7, 0), (-.95, .7, 0), (-.9, -.05, 1.15), (.9, -.05, 1.15)]
        mesh("tent", v, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (0, 3, 4)], M, MATS[m]), tube([M @ Vector((-.9, -.05, 0)), M @ Vector((-.9, -.05, 1.2))], .02, MATS["bench"]), tube([M @ Vector((.9, -.05, 0)), M @ Vector((.9, -.05, 1.2))], .02, MATS["bench"])
    Bb = at(-1.9, 2.4)
    put("barrel_03", Bb), kit.flames((Bb @ T((0, 0, .85))).translation, .5, .9, 4, 260), L("POINT", -1.9, 1.5, 2.4, 170, (1, .46, .14), .2)
    for x, z, a_ in ((-1.0, 3.2, 200), (-2.6, 1.7, 30), (-2.9, 2.9, 90)):
        put("plastic_crate_01", (x, z, .02 if z < 2.7 else .14, a_))
    RL.mattress(.4, 3.6, 90, .14, "clothC"), put("hand_truck", (1.6, 3.6, .14, 30)), put("cardboard_box_01", (1.1, 3.9, .14, 20)), put("cardboard_box_01", (5.9, -3.6, .14, 50)), put("trashbag", (6.2, -3.2, .14)), kit.trash_pile(at(-7.0, -3.3, .14, 0), 5, .4)
    A.corpse("prone_man", .6, .4, 40, pool=1.3), A.corpse("sit_man", 5.3, 3.05, 180, .14, pool=.7), A.garment(-.9, -1.1, "clothA", 20), A.trace(-2.8, -.4, "drag0", .8, 92, .006, 2.8), A.casings(4.0, .3, 34, .5), A.glass_bits(3.6, -.7, 180, .5)
    for i in range(6):                                                      # the nurse's group went this way: small and large prints, one lane
        A.trace(-7.6 + i * 2.6, .9 - i * .12, "steps", .5, 92 + (i % 2) * 5, .007)
    band(8.0, .5, "bandwhite")
    K.D.sawhorse(at(8.2, -2.4, 0, 80)), kit.place("concrete_road_barrier", at(8.6, 2.6, 0, 86), ["concrete_road_barrier_LOD0"])
    for x, z, w, d in ((-5.5, -.8, 3.2, 1.6), (2.2, 1.6, 2.6, 1.6), (7.4, 0, 2.8, 2.2)):
        flat(x, z, .005, w, d, "puddle", rnd.uniform(-20, 20))
    papers(0, 0, .006, 12, 2.4, ("newspaper", "doc0")), debris(0, 0, 0, 220, 4.5, "concgrey", .022)
    # light: sodium under the first girder, moon beyond the bridge, a dying tube on the mural
    for x, z, e, on in ((-4.2, -2.6, 900, True), (1.8, 2.6, 520, False)):
        box(at(x, z, 5.0), (-.25, -.12, 0), (.25, .12, .12), MATS["iron"]), L("SPOT", x, 4.95, z, e, SODIUM, .12, (x, 0, z * .7), angle=115, blend=.7)
    L("SPOT", 10.8, 9.5, -7.0, 5200, MOON, .4, (8.6, 0, .4), angle=55, blend=.6), L("AREA", 16, 9, 0, 700, MOON, 6, (14, 0, 0)), L("POINT", -14, 3, 6, 260, (1, .4, .12), 1), kit.building(at(-20, -11), 8, 4, MATS["brickC"], MATS["stone"], .14), kit.building(at(20, 12, 0, 180), 9, 3, MATS["brickC"], MATS["stone"], .12), RL.lamp_post(9.9, 3.9, .14, True, 620, 1)


# ---------------------------------------------------------------- registration
LK = dict(target=.175, fog=.012, sat=.98, black=.012, warm=1.05)
grade_ = __import__("grade")
_f0 = lambda x, z: 0.0 if z >= 0 else -1.0 if z <= -1.12 else z / 1.12
_js0 = "z>=0?0:z<=-1.12?-1:z/1.12"
_plat = [[-10.1, .05, 10.1, 3.1], [-5.0, 3.1, 2.5, 6.4]]
_steps = [[x - .5, -1.12, x + .5, .05] for x in (-8.6, 4.2, 9.2)]
reg("subway", "站台和检票大厅", lambda: subway(0), SUBCAMS, _plat + _steps + [[-9.2, -5.7, 10.2, -1.12]],
    [("tunnel", 10.2, 1.7, -90, 1.05), ("s_disp", 8.6, 3.05, 180, 1.0), ("train", 2.75, -1.5, 0, 1.0)], [(6.9, 2.3, .6, "轮椅旁"), (-9.6, 1.6, .3, "站台尽头"), (-2.6, 4.9, .3, "检票口里")],
    [(3.55, 2.9, "总闸：第三轨送电"), (-7.6, 2.5, "车厢遥控箱"), (0, -2.95, "带第三轨的轨道（z -5.7 到 -1.1，低 1 米）"), (-7.0, 2.6, "座椅下剪断的十一条蓝腕带"), (5.9, 3.1, "调度室的窗"), (.7, 6.5, "锁死的出口，通公园的楼梯塌了"), (1.6, -6.9, "塌掉的一站台")],
    [(-1.0, 1.2), (-6.0, 1.4), (4.6, 1.6)], ["总闸手柄和指示灯（3.55, 1.25, 2.92）", "遥控箱按钮（-7.6, 1.26, 2.48）", "第三轨电弧（沿 z -2.95，y -0.8）", "站台灯闪烁"], _f0, _js0, dict(dust=.15, grime=.7, fade=.10), LK, "rooms_bw_sub.py")
for _id, _s in (("subwayb", 1), ("subwayc", 2)):                              # same station with the car: at platform two / against the end wall
    I.ROOMS[_id], I.WEATHER[_id], grade_.LOOKS[_id] = (lambda s=_s: subway(s)), I.WEATHER["subway"], LK
    _cx = CAR_X - (3.6 if _s == 2 else 0)
    _a, _b = _cx - 4.1, _cx + 4.1
    I.WALK[_id] = _plat + _steps + [[-8.3, -5.7, 10.2, -3.05], [_b + .3, -3.05, 10.2, -1.12]] + ([[-9.2, -3.05, _a - .3, -1.12]] if _s == 1 else []) + [[_a, -2.55, _b, -.3]] + [[_cx + d - .5, -.35, _cx + d + .5, .1] for d in (-2.8, 2.8)]
    I.FLOOR_Y[_id] = lambda x, z, a=_a, b=_b: 0.0 if a - .1 < x < b + .1 and z > -2.9 else _f0(x, z)
    for _i, _c in enumerate(SUBCAMS + [((_a + .15, 1.95, -2.2), (_b, .55, -1.0), 22)]):
        I.CAMERAS[f"{_id}{_i + 1}"] = _c
_p = BW.OUT / "subway.json"
if _p.exists():                                                            # the two later states travel with the room
    _d = json.loads(_p.read_text())
    _d["states"] = {"moved": dict(cams="subwayb1..7（7 在车厢内）", walk=I.WALK["subwayb"], floorY=f"({_js0})，车厢内（x {CAR_X - 4.2:.1f}..{CAR_X + 4.2:.1f}, z>-2.9）为 0", car=dict(x=[CAR_X - 4.2, CAR_X + 4.2], z=[-2.85, -.16], doors_x=[CAR_X - 2.8, CAR_X + 2.8])),
                    "reaper2": dict(cams="subwayc1..7", walk=I.WALK["subwayc"], car=dict(x=[CAR_X - 7.8, CAR_X + .6], z=[-2.85, -.16]), note="车厢向西滑 3.6 米，顶在尽头挡墙上")}
    if _p.read_text() != json.dumps(_d, ensure_ascii=False, indent=1):
        _p.write_text(json.dumps(_d, ensure_ascii=False, indent=1))
reg("s_disp", "站长调度室（存档）", room_s_disp, [((2.95, 2.4, 2.2), (-1.5, .75, -1.0), 23), ((-2.95, 2.4, -1.6), (1.7, .65, 1.0), 23)], [[-3.2, -2.5, 3.2, 2.5]],
    [("subway", 2.15, -2.4, 0, 1.0), ("tunnel", 3.1, 1.1, -90, 1.0)], [(-2.4, -.1, .8, "办公桌上"), (2.7, -.45, .6, "木箱上"), (-.55, 2.2, .6, "床头柜上")],
    [(-.6, -1.9, "道岔手柄：甲、乙、丙"), (-3.1, -.6, "线路盘"), (-2.7, -2.4, "道岔说明"), (-2.4, .8, "内线电话"), (-2.4, .3, "磁带录音机（存档）"), (-.5, 2.2, "韦恩的照片")], [], ["三根道岔手柄（x -1.4, -0.6, 0.2；z -1.95）", "电话指示灯"], weather=dict(dust=.2, grime=.35, fade=.1), look=dict(target=.17, fog=.004, sat=1.0, black=.012, warm=1.15))
reg("pump", "变电室", room_pump, [((-3.5, 2.75, 2.4), (1.6, .75, -.6), 23), ((3.0, 2.8, -2.5), (-1.4, .5, 1.0), 23), ((-1.6, 1.7, -1.6), (3.4, 1.35, -.2), 25)], [[-3.8, -2.8, 3.8, 2.8]],
    [("tunnel", -2.3, -2.7, 0, 1.1)], [(-3.1, 1.2, .82, "值班桌上"), (-2.9, -.3, .4, "工具箱旁")], [(3.3, -.3, "主闸：三块电容表都进绿区再合"), (3.3, -1.35, "三个加压按钮：甲、乙、丙"), (-3.1, 1.0, "包车运行单"), (.5, .1, "穿防护服的人")], [(-1.0, 1.0), (1.2, .4)], ["三块表的指针（x 3.30, y 1.80, z -1.35/-0.30/0.75）", "主闸手柄（3.27, 0.95, -0.30）"], weather=dict(dust=.2, grime=.7, fade=.1), look=LK)
reg("s_shaft", "城东紧急竖井", room_s_shaft, [((1.25, 8.6, 1.9), (.15, -2.0, -.15), 22), ((-2.6, 1.7, 2.6), (1.3, 2.3, -1.9), 22), ((-2.5, 5.4, -2.5), (2.2, 3.5, 1.9), 22)], [[-1.7, -1.7, 1.7, 2.8], [-2.9, -2.9, -1.8, 2.0], [-1.8, -2.9, 1.8, -1.8], [1.8, -2.9, 2.9, 2.9]],
    [("train", 0, 2.8, 180, 1.1), ("underpass", 2.8, 2.35, -90, 1.0)], [(1.9, -.6, .6, "木箱上的急救盒旁"), (1.2, 1.3, .2, "散开的行李里")], [(-2.35, 1.6, "绕着四面墙往上的铁梯"), (2.8, 2.35, "通街面的铁门"), (-2.9, -1.0, "墙上的手印"), (.2, 0, "栏杆中间的井，灯一盏一盏往下，看不到底")], [], [], shaft_floor,
    "(x<-1.75&&z>-1.75)?Math.max(0,Math.min(1.4,(1.95-z)*0.4)):(z<-1.75&&x<1.75)?1.4+Math.max(0,Math.min(1.4,(x+1.75)*0.4)):(x>1.75&&z<1.75)?2.8+Math.max(0,Math.min(1.4,(z+1.75)*0.4)):x>1.75?4.2:0", dict(dust=.15, grime=.8, fade=.1), LK, "rooms_bw_sub.py")
reg("underpass", "桥洞街", room_underpass, [((-8.7, 3.3, -3.0), (1.6, .6, .8), 26), ((8.6, 3.4, 3.2), (-2.6, .6, -.4), 26), ((-.6, 1.5, 1.2), (9.6, 1.5, .1), 26), ((3.2, 2.8, 2.6), (-7.6, .8, .6), 26)], [[-9.3, -4.3, 9.4, 4.3]],
    [("s_shaft", -9.3, -.1, 90, 1.8), ("pk_gate", 9.3, 0, -90, 2.4)], [(.4, 3.4, .35, "床垫边"), (2.6, -.6, .4, "出租车旁")], [(-4.2, -4.8, "褪色的壁画：河水养活我们"), (-3.4, 3.2, "住在桥下的人的帐篷"), (3.6, .6, "十来个人的脚印，往公园去了"), (-1.9, 2.4, "还烧着的油桶")], [(-5.0, .6), (5.6, .9), (1.0, 2.0)], ["油桶火焰（可选叠加）"], weather=dict(dust=.05, grime=.7, fade=.2), look=dict(target=.17, fog=.012, sat=.95, black=.012, warm=1.1))

# tunnel and train keep their old sets (signs changed, one more door)
BW.keep("tunnel", "检修隧道", [("tv_b1", -8.3, 0, 90, 1.2), ("subway", 4.2, -1.55, 0, 1.2), ("pump", -1.0, 1.35, 180, 1.0), ("s_disp", 4.9, 1.35, 180, 1.0)], [(1.8, -1.0, .3, "工具箱旁"), (-6.8, -1.0, .5, "木箱上")], [(-3.0, 0, "手推轨道车上盖着的人"), (-1.0, -1.6, "带电作业须知"), (2.2, -1.6, "墙上：是水")], [(-5.0, .3), (2.4, -.3)], py="rooms_deep.py")
_wt = I.ROOMS["train"]


def room_train():
    _wt(), mats()
    for i in range(11):
        band(3.0 + rnd.uniform(-.5, .5), -.55 + rnd.uniform(-.12, .16)) if i < 4 else None
    for i in range(5):
        A.trace(-1.0 + i * 1.5, .28 - .06 * i, "steps", .42, 92, .010)


I.ROOMS["train"] = room_train
BW.keep("train", "故障车厢", [("subway", -7.2, 0, 90, .8), ("s_shaft", 7.2, 0, -90, .8)], [(2.1, -.7, .5, "座位上"), (-3.0, .7, .5, "座位上")], [(-5.4, 0, "用行李堆的路障，被推开了"), (3.0, -.5, "座位下剪断的蓝腕带"), (2.05, -1.0, "睡着一样的乘客")], [(-1.6, 0), (4.4, .1)], py="rooms_under.py + rooms_bw_sub.py")
