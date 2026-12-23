"""Blackwater City: Harbor Broadcasting, Channel 6, in the former custom house.
Plan after the custom house at 28 Wall Street, New York (HABS NY-470): a hall through both floors, a corridor along each long side,
offices off the corridors, vaults underneath."""
import json
import math
from pathlib import Path

import aftermath as A
import interiors as I
import kit
import rooms_bw_city as BW
import rooms_civic as RC
import rooms_lower as RL
import rooms_side as RS
import rooms_under as RU
import sets as K
from interiors import RX, RY, at, debris, flat, lathe, papers, put, quad, tube, wall_frame, wire
from kit import MATS, RZ, T, box, cylinder, lamp, plain, rnd, text
from mathutils import Matrix, Vector
from rooms_bw_city import COLD, L, MOON, RED, SODIUM, WARM, art, font, lines, reg

WHITE = (1, .93, .82)


# ---------------------------------------------------------------- printed matter
def logo(d, x, y, r, col="#c23318", ink="#f4ead2"):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col), d.text((x, y - r * .04), "6", font=font("sans", int(r * 1.7)), fill=ink, anchor="mm")


def prints():
    def star(im, d):
        from PIL import Image
        im.paste("#12283f", (0, 0, 520, 700))
        ph = Image.open(I.PRINTS / "photo1.jpg").convert("RGB").resize((420, 420))
        im.paste(ph, (50, 40)), logo(d, 430, 110, 60)
        for y, s, z in ((510, "LYDIA SHAW", 62), (575, "SHE ASKS.", 44), (640, "WEEKNIGHTS AT 6 AND 11", 30)):
            d.text((260, y), s, font=font("sans", z), fill="#f0e6cc", anchor="mm")
    art("star", star, (520, 700), rough=.4, dirt=.2)
    def weather(im, d):
        im.paste("#20302c", (0, 0, 1000, 640)), d.text((500, 50), "SEPTEMBER  /  RECORD", font=font("sans", 52), fill="#d8dccb", anchor="mm")
        for i, (n, s) in enumerate(((19, "SUN"), (20, "SUN"), (21, "RAIN"), (22, "RAIN"), (23, "CLOUD"), (24, "RAIN"), (25, "SUN"))):
            x, y = 130 + i % 4 * 245, 200 + i // 4 * 240
            d.text((x, y - 52), str(n), font=font("sans", 74), fill="#efe6c8", anchor="mm"), d.text((x, y + 74), s, font=font("type", 40), fill="#9fc3bb", anchor="mm")
            if s == "SUN":
                d.ellipse((x - 26, y - 4, x + 26, y + 48), fill="#d9a83a")
            else:
                [d.ellipse((x + q - 24, y - 6 + abs(q) // 4, x + q + 24, y + 34 + abs(q) // 4), fill="#aab4b4") for q in (-26, 0, 26)]
                if s == "RAIN":
                    [d.line((x + q, y + 34, x + q - 8, y + 54), fill="#6fa8d8", width=5) for q in (-28, -8, 12, 32)]
        d.text((870, 470), "26  27\n?", font=font("type", 60), fill="#c9543c", anchor="mm", align="center")
    art("weather", weather, (1000, 640), rough=.6, dirt=.2)
    def rundown(im, d):
        d.text((260, 50), "RUNDOWN - LATE NEWS", font=font("sans", 38), fill="#1b1b1b", anchor="mm")
        for i, s in enumerate(("1  FEVER: CITY SAYS CALM", "2  PLANT INSPECTION OK", "3  SHELTER AT THE ARCADE", "4  SHAW TAPE  (4 MIN)", "5  WEATHER", "6  SPONSOR: KRONOS")):
            d.text((40, 110 + i * 62), s, font=font("type", 32), fill="#22241f")
        d.line((30, 316, 490, 322), fill="#b01712", width=9), d.text((300, 520), "NO!  - H.M.", font=font("type", 60), fill="#b01712", anchor="mm")
    art("rundown", rundown, (520, 600), rough=.8, dirt=.1)
    art("patch", lines((210, 50, "PATCH CARD", "sans", 42, "#1b1b1b"), (210, 135, "LINES: 1 LIGHTS", "type", 34, "#1b1b1b"), (210, 185, "2 ANCHOR DESK", "type", 34, "#1b1b1b"), (210, 235, "3 TAPE MACHINE", "type", 34, "#1b1b1b"), (210, 325, "3 takes the bottom row.\nLIGHTS NEVER NEXT TO IT.", "type", 28, "#a01410")), (420, 390), "#d9cf9e", rough=.8, dirt=.1)
    for i, (day, s) in enumerate(((19, "SUN"), (20, "SUN"), (21, "RAIN"), (23, "CLOUD"), (24, "SUN"), (25, "SUN"))):
        art(f"tape{i}", lambda im, d, day=day, s=s: (d.rectangle((0, 0, 300, 60), fill="#c23318"), d.text((150, 32), "WEATHER", font=font("sans", 44), fill="#f4ead2", anchor="mm"), d.text((150, 130), f"SEPT {day}", font=font("sans", 60), fill="#161616", anchor="mm"), d.text((150, 205), s, font=font("type", 56), fill="#161616", anchor="mm")), (300, 250), rough=.6, dirt=.1)
    def news(im, d):
        im.paste("#0b2a4a", (0, 0, 800, 600))
        for i in range(9):
            d.line((0, 60 * i + 20, 800, 60 * i + 60), fill="#123a62", width=8)
        logo(d, 640, 150, 90), d.rectangle((0, 430, 800, 540), fill="#b7281a"), d.text((400, 485), "PLEASE STAND BY", font=font("sans", 76), fill="#f6ecd6", anchor="mm")
    art("standby", news, (800, 600), rough=.4, emit=1.6, dirt=.05), art("standbyoff", news, (800, 600), rough=.4, emit=.12, dirt=.2)
    def cam(im, d):
        im.paste("#10202a", (0, 0, 640, 480)), d.rectangle((0, 330, 640, 480), fill="#1c3038"), d.rectangle((180, 250, 460, 380), fill="#2c4852"), d.ellipse((300, 170, 350, 225), fill="#060a0c"), d.rectangle((285, 220, 365, 330), fill="#060a0c")
        [d.line((0, y, 640, y), fill="#0b161c", width=2) for y in range(0, 480, 8)], d.text((30, 20), "CAM 2", font=font("type", 44), fill="#9fe0d0")
    art("cam", cam, (640, 480), rough=.4, emit=1.3, dirt=.05)
    def bars(im, d):
        for i, c in enumerate(("#b8b8b8", "#b8b400", "#00b4b4", "#00b000", "#b000b0", "#b00000", "#0000b0")):
            d.rectangle((i * 92, 0, i * 92 + 92, 480), fill=c)
        d.rectangle((160, 190, 480, 290), fill="#0a0a0a"), d.text((320, 240), "NO SIGNAL", font=font("sans", 50), fill="#dddddd", anchor="mm")
    art("bars", bars, (640, 480), rough=.4, emit=.9, dirt=.1)
    art("prompt", lines((320, 110, "...YOUR WATER IS SAFE.", "sans", 46, "#dff4ff"), (320, 210, "STAY HOME.  STAY CALM.", "sans", 46, "#dff4ff"), (320, 310, "HELP IS ON THE WAY.", "sans", 46, "#dff4ff"), (320, 410, "...YOUR WATER IS SAFE.", "sans", 46, "#5b7788")), (640, 480), "#05090c", rough=.3, emit=1.5, dirt=0)
    art("onair", lines((250, 80, "ON AIR", "sans", 110, "#ffe9d8"),), (500, 160), "#a3120a", rough=.4, emit=2.4, dirt=.05)
    art("book", lines((230, 60, "FRONT DESK  /  HANDOVER", "sans", 32, "#222222"), (230, 150, "Shutter code: the minute\nthe big clock stopped.", "type", 30, "#1d2a4a"), (230, 280, "Do not let them wind it\nagain, I will forget.", "type", 30, "#1d2a4a"), (230, 400, "- Doris", "type", 36, "#1d2a4a")), (460, 480), rough=.8, dirt=.05)
    art("quiet", lines((300, 60, "QUIET PLEASE", "sans", 62, "#f4ead2"), (300, 130, "RED LIGHT = LIVE", "sans", 40, "#f4ead2")), (600, 180), "#12283f", rough=.5, dirt=.2)
    art("map6", lambda im, d: (im.paste("#2b6c8c", (0, 0, 900, 640)), d.polygon([(0, 640), (0, 260), (180, 200), (330, 330), (420, 290), (560, 420), (520, 640)], fill="#6f8f4e"), d.polygon([(900, 0), (620, 0), (560, 150), (690, 260), (760, 480), (900, 520)], fill="#6f8f4e"), [d.ellipse((x - 34, y - 34, x + 34, y + 34), fill="#e7b53b") for x, y in ((210, 430), (780, 150))], [d.text((x, y + 62), t, font=font("sans", 40), fill="#ffffff", anchor="mm") for x, y, t in ((210, 430, "71"), (780, 150, "68"))], d.text((450, 60), "BLACKWATER  TONIGHT", font=font("sans", 46), fill="#ffffff", anchor="mm")), (900, 640), rough=.5, dirt=.15)
    art("tower", lines((260, 60, "TOWER", "sans", 60, "#f4ead2"), (260, 130, "AUTHORIZED STAFF", "sans", 38, "#f4ead2")), (520, 180), "#7c1a10", rough=.5, dirt=.3)


def mats():
    """Hall materials + the station's own."""
    BW.side_mats(), RL.hall_materials(), prints()
    plain("bluescreen", (.012, .075, .42), .75), plain("studiofloor", (.055, .058, .062), .22, coat=.4), plain("acoustic", (.035, .034, .032), .95), plain("lampglow", (1, .82, .55), .3, emit=16), plain("lampoff", (.10, .09, .07), .2), plain("tapeA", (.04, .04, .045), .5), plain("tapeB", (.10, .12, .16), .5), plain("tapeC", (.16, .05, .03), .5), plain("tapeD", (.20, .18, .13), .5)
    plain("signred", (1, .10, .05), .4, emit=3.2), plain("ledg", (.1, 1, .3), .4, emit=4), plain("leda", (1, .5, .05), .4, emit=4), plain("skinwall", (.36, .30, .22), .7), plain("foam", (.022, .022, .024), 1.0)
    for i, c in enumerate(((.5, .04, .03), (.45, .30, .03), (.04, .25, .08), (.03, .10, .40))):
        plain(f"cable{i}", c, .5)


# ---------------------------------------------------------------- the station's things
def tv_set(M, name="bwx_standby", w=.42, e=9, col=(.55, .72, 1)):
    K.screen(M, name, w, w * .75, e, col)


def fresnel(M, lit=False, aim=None, e=900, col=WHITE, r=.13):
    """Studio lamp hanging from the grid: M at the pipe, light goes to `aim` (x, y, z)."""
    p = M.translation
    tube([p, p + Vector((0, 0, -.35))], .016, MATS["iron"])
    c = p + Vector((0, 0, -.50))
    d = (at(aim[0], aim[2], aim[1]).translation - c).normalized() if aim else Vector((.3, .3, -1)).normalized()
    Q = T(c) @ d.to_track_quat("-Y", "Z").to_matrix().to_4x4()
    box(Q, (-r, -.14, -r), (r, .20, r), MATS["black"], .03), cylinder(Q @ T((0, -.14, 0)) @ RX(90), r * .92, .02, MATS["lampglow" if lit else "lampoff"], n=28)
    for s in (-1, 1):
        box(Q @ T((s * r, -.15, 0)) @ RZ(-s * 35), (-.004, -.18, -r), (.004, 0, r), MATS["iron"]), box(Q @ T((0, -.15, s * r)) @ RX(s * 35), (-r, -.18, -.004), (r, 0, .004), MATS["iron"])
    if lit:
        lamp("SPOT", c + d * .2, e, col, .10, aim=c + d * 6, angle=48, blend=.45)


def studio_cam(x, z, aim, h=1.32, live=False):
    """Television camera on a rolling pedestal, lens towards `aim` (x, z); 0.8 m of cover."""
    P = at(x, z, 0, math.degrees(math.atan2(-(aim[1] - z), aim[0] - x)) + 90)
    lathe(P, [(0, .10), (.17, .10), (.17, .34), (.11, .38), (.11, h - .25), (.075, h - .22), (.075, h - .06), (.15, h - .04), (.15, h), (0, h)], MATS["steelgrey"], 28), tube([P @ Vector((.44 * math.cos(i * .2618), .44 * math.sin(i * .2618), h - .30)) for i in range(25)], .016, MATS["black"])
    for a in (90, 210, 330):
        q = P @ RZ(a)
        tube([q @ Vector((.13, 0, h - .30)), q @ Vector((.44, 0, h - .30))], .012, MATS["black"]), box(q, (.05, -.09, .08), (.46, .09, .17), MATS["bluesteel"], .02), box(q, (.36, -.12, .012), (.50, .12, .15), MATS["black"], .02), cylinder(q @ T((.43, .045, .055)) @ RX(90), .055, .09, MATS["rubber"], n=18)
    C = P @ T((0, 0, h + .02)) @ RX(-3)
    box(C, (-.17, -.38, .02), (.17, .36, .40), MATS["steelgrey"], .03), box(C, (-.175, -.20, .10), (.175, .18, .20), MATS["bluesteel"], .004), box(C, (-.13, -.66, .07), (.13, -.36, .34), MATS["black"], .03), cylinder(C @ T((0, -.66, .205)) @ RX(90), .115, .10, MATS["black"], n=30), cylinder(C @ T((0, -.755, .205)) @ RX(90), .095, .008, MATS["shard"], n=30)
    box(C, (-.13, .10, .42), (.13, .46, .64), MATS["black"], .02), quad(C @ T((0, .465, .53)) @ RZ(180), .20, .15, "bwx_cam"), box(C, (-.05, -.12, .40), (.05, .02, .47), MATS["redglow" if live else "black"], .01), text(C @ T((-.178, .0, .30)) @ RZ(-90), "6", .12, MATS["enamel"], depth=.002)
    for s in (-1, 1):
        tube([C @ Vector((s * .10, .30, .05)), C @ Vector((s * .24, .72, -.10)), C @ Vector((s * .24, .84, -.10))], .013, MATS["black"])
    tube([P @ Vector((0, .2, .3)), P @ Vector((.1, .7, .02)), P @ Vector((-.3, 1.5, .02))], .016, MATS["black"])


def grid(x0, z0, x1, z1, y, nx=5, nz=5):
    for i in range(nx):
        x = x0 + (x1 - x0) * (i + .5) / nx
        tube([at(x, z0, y).translation, at(x, z1, y).translation], .026, MATS["iron"])
    for i in range(nz):
        z = z0 + (z1 - z0) * (i + .5) / nz
        tube([at(x0, z, y + .05).translation, at(x1, z, y + .05).translation], .026, MATS["iron"])


def rack(M, h=1.9, rows=7, seed=0):
    """19-inch rack: meters, lamps, tape machines."""
    box(M, (-.30, -.02, 0), (.30, .55, h), MATS["black"], .01)
    z, i = .12, seed
    while z < h - .2:
        k, i = i % 4, i + 1
        dz = (.22, .14, .26, .10)[k]
        box(M, (-.27, -.04, z), (.27, 0, z + dz - .015), MATS[("steelgrey", "plastic", "bluesteel", "black")[k]], .004)
        if k == 0:
            for s in (-.12, .12):
                box(M, (s - .07, -.045, z + .06), (s + .07, -.038, z + .16), MATS["dialwhite"]), tube([M @ Vector((s, -.048, z + .07)), M @ Vector((s + rnd.uniform(-.05, .05), -.048, z + .14))], .003, MATS["black"])
        elif k == 2:
            for s in (-.12, .12):
                cylinder(M @ T((s, -.042, z + .13)) @ RX(90), .085, .02, MATS["steel"], n=28), cylinder(M @ T((s, -.063, z + .13)) @ RX(90), .03, .01, MATS["black"], n=16)
        else:
            for q in range(9):
                box(M, (-.22 + q * .05, -.05, z + .03), (-.20 + q * .05, -.038, z + .055), MATS[rnd.choice(("ledg", "leda", "black", "black", "redglow"))])
        z += dz


def console(M, w=2.4, faders=22):
    """Sloped mixing desk facing M's -y side (the operator sits at -y)."""
    box(M, (-w / 2, -.35, 0), (w / 2, .35, .10), MATS["black"], .01), box(M, (-w / 2 + .05, -.20, .1), (w / 2 - .05, .33, .72), MATS["panelwood"], .01)
    S = M @ T((0, -.40, .74)) @ RX(10)
    box(S, (-w / 2, 0, -.05), (w / 2, .80, .02), MATS["steelgrey"], .012)
    for i in range(faders):
        x = -w / 2 + .10 + i * (w - .2) / (faders - 1)
        box(S, (x - .004, .08, .021), (x + .004, .30, .024), MATS["black"]), box(S, (x - .012, .08 + rnd.uniform(0, .18), .022), (x + .012, .12 + rnd.uniform(0, .18), .045), MATS["enamel" if i % 5 else "enamelred"], .003)
        for y in (.38, .46, .54):
            cylinder(S @ T((x, y, .02)), .011, .018, MATS[("cable0", "cable1", "enamel", "cable3")[(i // 4) % 4]], n=10)
        if i % 3 == 0:
            box(S, (x - .012, .64, .02), (x + .012, .67, .03), MATS[rnd.choice(("ledg", "leda", "redglow", "black"))])


def tapes(M, w, z0, rows=5, dz=.36, full=.9, d=.34):
    """Open steel shelf full of video cassettes. M: ground, centre, front towards -y."""
    for s in (-1, 1):
        box(M, (s * w / 2 - .02, 0, 0), (s * w / 2 + .02, d, z0 + rows * dz + .04), MATS["steelgrey"], .003)
    for r in range(rows + 1):
        box(M, (-w / 2, 0, z0 + r * dz - .02), (w / 2, d, z0 + r * dz), MATS["steelgrey"], .003)
        if r == rows:
            break
        x = -w / 2 + .04
        while x < w / 2 - .06:
            t = rnd.uniform(.028, .045)
            if rnd.random() < full:
                h = rnd.choice((.235, .235, .24, .26))
                Q = M @ T((x + t / 2, .02 + rnd.uniform(0, .05), z0 + r * dz)) @ RY(rnd.uniform(-2, 2) if rnd.random() < .85 else rnd.uniform(8, 16))
                box(Q, (-t / 2, 0, 0), (t / 2, .22, h), MATS["tape" + rnd.choice("AABCD")], .002), box(Q, (-t / 2 + .006, -.001, h * .3), (t / 2 - .006, 0, h * .8), MATS["paper"])
            else:
                x += rnd.uniform(.05, .22)
            x += t + .003


def spill(x, z, n, r, y=0.0):
    for _ in range(n):
        box(at(x + rnd.gauss(0, r), z + rnd.gauss(0, r), y + rnd.uniform(.0, .03), rnd.uniform(0, 360)) @ RX(rnd.choice((0, 0, 90))), (-.09, -.055, 0), (.09, .055, .026), MATS["tape" + rnd.choice("AABCD")], .002)


def reelribbon(x, z, a, l):
    p = [at(x + math.cos(a) * l * t + .14 * math.sin(t * 17), z + math.sin(a) * l * t + .14 * math.cos(t * 13), .006 + .03 * abs(math.sin(t * 21))).translation for t in [i / 40 for i in range(41)]]
    tube(p, .0045, MATS["black"])


def teleprompter(M, on=True):
    tube([M @ Vector((0, 0, .05)), M @ Vector((0, 0, 1.15))], .03, MATS["iron"])
    for a in (90, 210, 330):
        tube([M @ Vector((0, 0, .45)), M @ RZ(a) @ Vector((.42, 0, .03))], .018, MATS["iron"])
    box(M, (-.30, -.05, 1.15), (.30, .30, 1.20), MATS["black"], .006), K.screen(M @ T((0, -.02, 1.20)) @ RX(-12), "bwx_prompt" if on else "bwx_standbyoff", .46, .34, 12 if on else 0, (.65, .85, 1))


def studio_door(F, w, h, sign="STUDIO 1", lit=True):
    """Heavy padded double door with a lamp box over it."""
    for s in (-1, 1):
        a, b = sorted((s * .005, s * w / 2))
        box(F, (a, .0, .01), (b, .07, h), MATS["bluesteel"], .02), box(F, (s * .10 - .02, -.05, .95), (s * .10 + .02, 0, 1.30), MATS["steel"], .008), box(F, (a + .07 if s > 0 else a + .07, -.012, 1.45), (b - .07, .0, 1.85), MATS["pane"], .004)
        for i in range(3):
            for k in range(5):
                cylinder(F @ T((a + .10 + i * (b - a - .2) / 2, -.004, .2 + k * .25)) @ RX(90), .010, .008, MATS["brass"], n=8)
        box(F, (s * (w / 2 + .05) - .05, -.05, 0), (s * (w / 2 + .05) + .05, .1, h + .08), MATS["iron"], .008)
    box(F, (-w / 2 - .1, -.05, h), (w / 2 + .1, .1, h + .08), MATS["iron"], .008), box(F, (-.34, -.16, h + .14), (.34, .02, h + .38), MATS["black"], .01), quad(F @ T((0, -.165, h + .26)), .62, .20, "bwx_onair" if lit else "bwx_quiet")
    if lit:
        lamp("POINT", F @ Vector((0, -.5, h + .2)), 9, RED, .15)
    text(F @ T((0, -.012, 2.0)), sign, .10, MATS["enamel"], depth=.002) if h > 2.15 else None


def stair_out(F, w, h, n=11, dark=False):
    """Stone stair going up behind an arch (from the ground floor to the gallery)."""
    for i in range(n):
        box(F, (-w / 2, .1 + i * .28, 0), (w / 2, .1 + (i + 1) * .28 + .01, .175 * (i + 1)), MATS["marblestep"], .01), box(F, (-w * .32, .085 + i * .28, .175 * (i + 1) - .17), (w * .32, .10 + (i + 1) * .28, .175 * (i + 1) + .006), MATS["carpet"])
    for x in (-w / 2 - .06, w / 2):
        box(F, (x, 0, 0), (x + .06, 3.4, 4.6), MATS["hallplaster"])
    box(F, (-w / 2, 3.3, 0), (w / 2, 3.4, 4.6), MATS["hallplaster"]), box(F, (-w / 2, 0, 4.5), (w / 2, 3.4, 4.6), MATS["hallplaster"])
    for s in (-1, 1):
        tube([F @ Vector((s * (w / 2 - .07), 0, .95)), F @ Vector((s * (w / 2 - .07), 3.1, 2.9))], .024, MATS["oldbrass"])
        box(F, (s * (w / 2 + .10) - .10, -.08, 0), (s * (w / 2 + .10) + .10, .05, h), MATS["marblewhite"], .012)
    box(F, (-w / 2 - .22, -.10, h), (w / 2 + .22, .05, h + .22), MATS["marblewhite"], .015)
    if not dark:
        lamp("POINT", F @ Vector((0, 2.2, 3.4)), 60, WARM, .2)


def stair_down(F, w, h, n=8):
    """The same stair seen from above."""
    for i in range(n):
        box(F, (-w / 2, .1 + i * .28, -.175 * (i + 1) - .3), (w / 2, .1 + (i + 1) * .28, -.175 * (i + 1)), MATS["marblestep"], .01)
    for x in (-w / 2 - .06, w / 2):
        box(F, (x, 0, -2), (x + .06, 3.0, h + .3), MATS["hallplaster"])
    box(F, (-w / 2, 2.9, -2), (w / 2, 3.0, h + .3), MATS["hallplaster"]), box(F, (-w / 2, 0, h + .2), (w / 2, 3.0, h + .3), MATS["hallplaster"])
    for s in (-1, 1):
        tube([F @ Vector((s * (w / 2 - .07), .05, .95)), F @ Vector((s * (w / 2 - .07), 2.6, -.65))], .024, MATS["oldbrass"]), box(F, (s * (w / 2 + .10) - .10, -.08, 0), (s * (w / 2 + .10) + .10, .05, h), MATS["marblewhite"], .012)
    box(F, (-w / 2 - .22, -.10, h), (w / 2 + .22, .05, h + .22), MATS["marblewhite"], .015), lamp("POINT", F @ Vector((0, 1.8, 1.4)), 30, WARM, .2)


def hall_shutter(F, w, h, sign=None):
    """Frame, box and rails of the roller shutter; the curtain is a live prop."""
    for s in (-1, 1):
        box(F, (s * (w / 2 + .04) - .05, -.09, 0), (s * (w / 2 + .04) + .05, .08, h), MATS["iron"], .008), box(F, (s * (w / 2 + .18) - .10, -.06, 0), (s * (w / 2 + .18) + .10, .05, h + .3), MATS["marblewhite"], .012)
    box(F, (-w / 2 - .08, -.16, h - .02), (w / 2 + .08, .10, h + .36), MATS["shutter"], .03)
    K.door_open(F, w, h, 1.6)
    lamp("AREA", F @ Vector((0, 1.4, h - .3)), 26, WARM, 1.0, aim=F @ Vector((0, -2, 0)))


def corridor(x0, z0, x1, z1, H, gaps, floor="chequer", dado="tilegreen", ceil="hallplaster"):
    """Service corridor of the custom house: glazed tile dado, bronze rail, plaster beams."""
    I.floor(x0, z0, x1, z1, floor), I.ceiling(x0, z0, x1, z1, H, ceil)
    F = {s: wall_frame(s, x0, z0, x1, z1) for s in "NSWE"}
    for s, f in F.items():
        n = x1 - x0 if s in "NS" else z1 - z0
        K.slab(f, n, H, dado, "hallplaster", 1.35, gaps.get(s, ()), band="bronze", base="marbledark")
        I.moulding(f, 0, n, H - .22, ((.05, .05), (.08, .04), (.05, .10), (.04, .16)), "hallstone")
    long_ns = z1 - z0 > x1 - x0
    for i in range(1, 4):
        t = i / 4
        (box(at((x0 + x1) / 2, z0 + (z1 - z0) * t, H - .20), (-(x1 - x0) / 2, -.12, 0), ((x1 - x0) / 2, .12, .22), MATS["coffer"], .02) if long_ns else box(at(x0 + (x1 - x0) * t, (z0 + z1) / 2, H - .20), (-.12, -(z1 - z0) / 2, 0), (.12, (z1 - z0) / 2, .22), MATS["coffer"], .02))
    return F["N"], F["S"], F["W"], F["E"]


def globe(x, z, H, e=190, lit=True):
    q = at(x, z, H - .75)
    tube([q.translation, at(x, z, H).translation], .010, MATS["brass"]), lathe(q, [(.05, .02), (.08, 0), (.05, -.04)], MATS["brass"], 18), lathe(q, [(.06, -.03), (.14, -.10), (.15, -.17), (.10, -.26), (0, -.28)], MATS["opalbig" if lit else "lampoff"], 22)
    if lit:
        lamp("SPOT", q @ Vector((0, 0, -.32)), e, WARM, .10, aim=q @ Vector((0, 0, -3)), angle=130, blend=.9), lamp("POINT", q @ Vector((0, 0, -.36)), e * .09, WARM, .15)


def lobby():
    """What the television people put into the old hall: the teleprompter still running, a couch of extras, a camera case."""
    plain("dialwhite", (.62, .60, .54), .4)
    teleprompter(at(-1.95, 4.05, 0, -28)), quad(at(-3.95, 4.02, 1.108) @ RX(-90) @ RZ(180), .30, .31, "bwx_book")
    A.trace(-1.0, 3.6, "steps", .5, 150), put("vintage_video_camera", (4.95, 3.35, .0, 40)) if False else None
    for i in range(4):                                                     # glass of water in front of everybody who waited
        lathe(at(-4.95 + i * .09, 4.55, 1.10), [(0, .003), (.028, .003), (.035, .10), (.033, .10), (.026, .008), (0, .008)], MATS["shard"], 16)


# ---------------------------------------------------------------- ground floor corridors
def room_whall():
    mats()
    H = 3.7
    N, S, W, E = corridor(-1.5, -7, 1.5, 7, H, dict(N=[(1.5, 1.7, 2.7, stair_out)], S=[(1.5, 1.0, 2.1, "metal", "BOILER")], W=[(3.6, .95, 2.1, "wood"), (11.0, 1.1, 2.2, "double")], E=[(7.5, 1.72, 2.35, hall_shutter), (11.6, .95, 2.1, "wood")]))
    text(W @ T((11.0, -.04, 2.55)), "NEWSROOM", .15, MATS["bronzebright"], depth=.012), text(W @ T((3.6, -.04, 2.40)), "WARDROBE", .09, MATS["bronzebright"], depth=.01), text(E @ T((11.6, -.04, 2.40)), "MAIL", .09, MATS["bronzebright"], depth=.01)
    # wall of faces: everyone who ever read the news here; somebody turned one round
    for i in range(5):
        F = W @ T((5.0 + i * .82, 0, 1.95))
        box(F, (-.30, -.03, -.36), (.30, 0, .36), MATS["mahogany"], .008)
        quad(F @ T((0, -.034, 0)), .50, .62, "bwx_star" if i == 3 else f"photo{(0, 2, 3, 0, 4)[i]}") if i != 1 else box(F, (-.25, -.036, -.31), (.25, -.03, .31), MATS["paper"])
    # barricade that was meant for the shutter: a rack of coats, a camera pedestal's box, chairs
    A.drop("dining_chair_02", .75, 2.05, 30, (88, 0)), put("wooden_military_crate", (.95, -1.75, 0, 86)), put("modern_arm_chair_01", (.85, 2.9, 0, -110)), RL.filing(at(-1.18, 1.55, 0, 90), 4, 2)
    R = at(-.85, 5.3, 0, 82)                                                 # clothes rail of the wardrobe department
    for s in (-.8, .8):
        tube([R @ Vector((s, 0, .05)), R @ Vector((s, 0, 1.75))], .018, MATS["steel"]), tube([R @ Vector((s, -.25, .05)), R @ Vector((s, .25, .05))], .018, MATS["steel"])
    tube([R @ Vector((-.8, 0, 1.75)), R @ Vector((.8, 0, 1.75))], .018, MATS["steel"])
    for i in range(11):
        I.curtain(R @ T((-.72 + i * .135, 0, 0)) @ RZ(82 + rnd.uniform(-8, 8)), .42, .55 + rnd.uniform(0, .25), 1.70, ("clothA", "clothB", "clothC", "clothD", "linen")[i % 5], 3, .03)
    A.garment(-.2, 4.2, "clothC", 40), A.garment(.4, 5.1, "clothA", 110)
    # somebody sat against the shutter side and wrote the time
    A.corpse("sit_man", 1.22, -2.95, 270, pool=.9), A.mark(E @ T((4.05, -.02, 1.75)), "tally", .5, 2), A.corpse("prone_worker", .1, -4.3, 20, pool=1.2), A.trace(.1, -1.6, "drag0", .8, 176, length=2.6), A.trace(-.5, 1.0, "steps", .5, 5)
    for i in range(3):
        lathe(at(1.28, -2.2 + i * .1, 0), [(0, .003), (.028, .003), (.035, .10), (.033, .10), (.026, .008), (0, .008)], MATS["shard"], 16)
    I.radiator(W @ T((9.4, 0, 0)), .9), put("korean_fire_extinguisher_01", (-1.3, -.2, 0, 90)), papers(-.2, -.2, .002, 16, 1.0, ("doc0", "doc1", "newspaper")), papers(.2, 3.8, .002, 10, .7), debris(0, 0, 0, 120, 1.6, "hallplaster", .016), A.rubble(-.6, -2.3, .35, .5, mat="hallplaster", wood=False), A.bullets(W, 8.6, 1.5, 8, .5, .3), A.casings(-.4, .2, 18, .4), quad(S @ T((2.45, -.03, 1.8)), .5, .67, "bwx_star")
    globe(0, 2.1, H, 150), globe(0, -1.9, H, 0, False), I.sconce(E @ T((4.9, -.02, 2.2)), True, 16), I.sconce(W @ T((9.75, -.02, 2.2)), True, 14), L("AREA", .9, 2.3, .5, 60, WARM, 1.0, (-1.5, 1.0, .8)), L("SPOT", 0, 3.3, 3.4, 260, WARM, .1, (-.4, 0, 4.4), angle=120, blend=.8)
    L("SPOT", 0, 3.3, 5.6, 160, COLD, .1, (-.3, 0, 4.4), angle=110, blend=.8), L("AREA", 0, 3.4, -4.8, 26, MOON, 1.5, (0, 0, -4.4))


def room_ehall():
    mats()
    H = 3.7
    N, S, W, E = corridor(-1.5, -7, 1.5, 7, H, dict(N=[(1.5, 1.7, 2.7, stair_out)], S=[(1.5, 1.1, 2.15, "metal", "CELLAR")], W=[(6.5, 1.46, 2.25, "double"), (12.0, .95, 2.1, "wood")], E=[(4.0, 1.9, 2.4, studio_door)]))
    text(W @ T((6.5, -.04, 2.62)), "FRONT HALL", .13, MATS["bronzebright"], depth=.012), text(W @ T((12.0, -.04, 2.40)), "PROPS", .09, MATS["bronzebright"], depth=.01)
    quad(E @ T((6.1, -.03, 1.9)), 1.1, .33, "bwx_quiet")
    # line of the studio audience: seats, a rope, coats left behind
    K.seats(E @ T((9.0, -.42, 0)), 4, "seatblue"), K.seats(E @ T((11.6, -.42, 0)), 3, "seatblue"), A.corpse("sit_woman", 1.05, 3.75, 270, y=.0, pool=.8)
    RL.stanchion(.35, -1.2), RL.stanchion(.35, .3), A.garment(.55, 2.5, "clothB", 20), A.garment(1.0, 4.7, "clothA", 80, .42)
    # riot shield and the policeman it did not help
    A.corpse("prone_cop", -.45, .9, 160, pool=1.4), box(at(-.95, -.65, .03, 34) @ RX(-82), (-.28, -.01, 0), (.28, .01, .95), MATS["dirtyglass" if "dirtyglass" in MATS else "pane"], .01), A.casings(-.4, -.2, 46, .5), A.bullets(S, 2.4, 1.5, 9, .3, .4), A.trace(-.1, 3.2, "drag1", .8, 185, length=2.4), A.mark(S @ T((.45, -.02, 1.45)), "w_down", .7, 4)
    # flight cases, cable drums on the way to the studio
    for x, z, y, a, w in ((-1.05, -4.6, 0, 88, .55), (-1.05, -4.55, .52, 95, .5), (-1.1, -5.6, 0, 92, .5)):
        C = at(x, z, y, a)
        box(C, (-w, -.30, 0), (w, .30, .50), MATS["black"], .012)
        for zz in (.02, .24, .48):
            box(C, (-w - .006, -.306, zz - .012), (w + .006, .306, zz + .012), MATS["steel"], .003)
        text(C @ T((0, -.31, .36)), "CH 6", .12, MATS["enamel"], depth=.002)
    for x, z in ((-1.0, 2.6), (-.95, 3.25)):
        D = at(x, z, .30, 90) @ RX(90)
        for q in (-.16, .16):
            cylinder(D @ T((0, 0, q)), .29, .02, MATS["bench"], n=28)
        cylinder(D @ T((0, 0, -.16)), .19, .32, MATS["black"], n=24)
    tube([at(-.9, 2.4, .02).translation, at(-.2, .6, .015).translation, at(.4, -1.4, .015).translation, at(1.3, -2.8, .015).translation], .014, MATS["black"], sag=0)
    A.picture(W @ T((9.2, -.03, 1.95)), "bwx_star", .6, -5, 0), I.corkboard(W @ T((4.3, -.02, 1.8)), 1.2, .8), A.picture(W @ T((4.3, -.05, 1.8)), "bwx_rundown", .32, 3, 0)
    papers(.1, .4, .002, 14, 1.0), debris(0, 0, 0, 110, 1.6, "hallplaster", .016), flat(.2, 5.4, .004, 1.6, 1.4, "puddle"), A.shoe(.2, 1.9), A.shoe(-.1, 2.3, side=True)
    globe(0, -1.9, H, 0, False), globe(0, 2.1, H, 60), I.sconce(W @ T((5.2, -.02, 2.2)), True, 16), I.sconce(E @ T((13.2, -.02, 2.2)), True, 12), L("AREA", 0, 3.3, -3.6, 11, RED, 1.0, (0, 0, -2.8)), L("SPOT", 0, 3.4, 6.2, 60, COLD, .1, (0, 0, 5.0), angle=120, blend=.8)


# ---------------------------------------------------------------- newsroom (the old detectives' set gave way): two rows of desks, a wall of dead screens, the assignment board
def room_squad():
    mats()
    x0, z0, x1, z1, H = -6.2, -4.2, 6.2, 4.0, 3.3
    I.floor(x0, z0, x1, z1, "linobrown"), K.tile_ceiling(x0, z0, x1, z1, H, .14, .09)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 12.4, H, "panelwood", "paintcream", 1.1, [(3.1, 1.5, 1.7, "bwwin"), (6.2, 1.5, 1.7, "bwwin"), (9.3, 1.5, 1.7, "bwwin")] if False else (), band="mahogany"), K.slab(S, 12.4, H, "panelwood", "paintcream", 1.1, band="mahogany"), K.slab(W, 8.2, H, "panelwood", "paintcream", 1.1, [(5.6, 1.0, 2.1, "metal", "TAPES")], band="mahogany"), K.slab(E, 8.2, H, "panelwood", "paintcream", 1.1, [(6.6, 1.3, 2.3, "double")], band="mahogany")
    for x in (2.6, 9.8):
        RL.tall_window(N @ T((x, -.01, 0)), 1.3, 2.1, .95, "moonglass", (4, 5))
    # monitor wall between the windows: four channels, one of them still ours
    B = N @ T((6.2, -.05, 1.15))
    box(B, (-1.35, -.30, -.10), (1.35, .05, 1.55), MATS["black"], .01)
    for i in range(6):
        M = B @ T((-.88 + i % 3 * .88, -.34, .02 + (1 - i // 3) * .74))
        K.screen(M, ("bwx_standby", "static", "bwx_standbyoff", "bwx_standbyoff", "bwx_bars", "static")[i], .62, .47, (22, 6, 0, 0, 14, 5)[i], (.55, .72, 1), False)
    text(B @ T((0, -.31, 1.68)), "6", .5, MATS["signred"], depth=.04), box(B, (-1.4, -.62, -.16), (1.4, 0, -.10), MATS["panelwood"], .01)
    # clocks of four towns, all but one still going
    for i, s in enumerate(("HERE", "CAPITAL", "COAST", "LONDON")):
        put("wall_clock", S @ T((3.6 + i * .8, -.01, 2.35)), wall=True, s=.8), text(S @ T((3.6 + i * .8, -.02, 1.98)), s, .09, MATS["ink"], depth=.002)
    # desks: two islands of three
    for i, (x, z, a, crt) in enumerate(((-3.3, -1.0, 0, True), (-1.6, -1.0, 4, False), (.1, -1.0, -3, True), (-3.3, .25, 180, False), (-1.6, .25, 184, True), (.1, .25, 176, True))):
        h = RC.desk(x, z, a, crt, i)
        I.typewriter(at(x, z, h, a) @ T((-.05, -.05, 0))) if not crt else None
    for x, z, a in ((-3.2, -1.9, 170), (.3, -1.85, 200), (-1.5, 1.15, 12), (-3.6, 1.2, -30)):
        put("modern_arm_chair_01", (x, z, 0, a), s=.9)
    A.drop("modern_arm_chair_01", 1.3, 1.1, 70, (0, 88), s=.9), A.corpse("chair_woman", -1.6, 1.12, 180, y=.03), I.bankers_lamp(at(-1.05, .30, .76)), I.bankers_lamp(at(-3.75, -.95, .76))
    # Lydia's desk by the window: her coat on the hook, tapes, half a sandwich, a map of the park
    h = RC.desk(4.2, -2.7, -6, True, 3)
    put("modern_arm_chair_01", (4.3, -3.5, 0, 160), s=.9), I.bankers_lamp(at(3.65, -2.6, h)), spill(4.6, -2.6, 5, .08, h), A.picture(E @ T((1.6, -.03, 1.75)), "bwx_star", .5, -2, 0), A.picture(E @ T((2.3, -.03, 1.85)), "sg_park", .4, 4, 0), A.picture(E @ T((2.35, -.03, 1.4)), "photo5", .24, -5, 0), A.picture(E @ T((1.05, -.03, 1.5)), "photo3", .24, 6, 0)
    Hk = E @ T((3.3, 0, 0))
    tube([Hk @ Vector((-.4, -.05, 1.75)), Hk @ Vector((.4, -.05, 1.75))], .014, MATS["brass"]), I.curtain(Hk @ T((-.05, -.10, 0)), .5, .75, 1.72, "clothA", 4, .05)
    # September's weather, and what the city should cover next
    Wb = W @ T((3.3, -.04, 1.85))
    box(Wb, (-1.06, -.02, -.70), (1.06, .02, .70), MATS["mahogany"], .01), quad(Wb @ T((0, -.026, 0)), 2.0, 1.28, "bwx_weather"), L("SPOT", -5.0, 3.1, .7, 160, WARM, .05, (-6.2, 1.8, .7), angle=80, blend=.7)
    I.corkboard(S @ T((9.4, -.01, 1.75)), 1.9, 1.05), A.picture(S @ T((9.0, -.05, 1.85)), "bwx_rundown", .42, -3, 0), A.picture(S @ T((9.7, -.05, 1.8)), "doc1", .25, 5, 0), A.picture(S @ T((10.0, -.05, 1.5)), "photo0", .2, 5, 0), quad(S @ T((1.7, -.02, 1.85)), 1.4, 1.0, "citymap"), wire([(4.3, 2.1, 3.94), (4.7, 1.8, 3.94), (5.0, 2.0, 3.94)], .004, "enamelred")
    # fridge with her yoghurt, kitchenette
    F = at(5.75, 3.35, 0, -90)
    box(F, (-.32, -.30, .05), (.32, .32, 1.35), MATS["enamel"], .04), box(F, (-.28, -.335, .55), (-.24, -.30, .85), MATS["chrome"], .005), put("vintage_electric_kettle", (5.75, 3.45, 1.35, 30)), put("vintage_microwave", (5.75, 3.15, 1.35, -90), s=.7) if False else None
    put("steel_frame_shelves_01", (-5.75, 3.2, 0, 90), s=.85), put("standing_chalkboard_01", (2.6, 3.35, 0, 200)), put("cardboard_box_01", (-5.4, -3.6, 0, 20)), put("cardboard_box_01", (-5.45, -3.55, .3, 50), s=.9), RL.filing(at(-4.6, -3.85), 4, 1), RL.filing(at(-4.1, -3.85), 4), RL.filing(at(-3.6 + .02, -3.85), 3) if False else None
    A.corpse("prone_man", 2.9, .5, -40, pool=1.3), A.corpse("sit_worker", 5.95, .85, 270, pool=.8), A.casings(2.4, 1.7, 30, .5), A.bullets(N, 11.2, 1.6, 7, .4, .4), A.trace(3.8, 1.7, "drag0", .8, 60, length=2.2)
    papers(-.8, .4, .002, 44, 2.4, ("doc0", "doc1", "doc3", "newspaper")), A.rubble(1.8, -1.6, .4, .5, mat="ceil", wood=False), debris(0, 0, 0, 180, 2.8, "ceil", .014), spill(2.2, -2.9, 9, .3), reelribbon(1.8, -2.6, .6, 2.2), flat(1.6, -1.4, .004, 2.4, 1.6, "puddle"), A.mark(S @ T((6.6, -.02, 1.35)), "w_lied", 1.4, -3)
    K.tube_light(at(-3.3, -.4, H), 1.2, .8), K.tube_light(at(.1, -.4, H), 1.2, 0, loose=28), K.tube_light(at(3.6, 1.4, H), 1.2, .45), L("AREA", -3.6, 2.6, -5.2, 160, MOON, 1.3, (-2.6, 0, -.5)), L("AREA", 3.6, 2.6, -5.2, 120, MOON, 1.3, (3.0, 0, -.5)), L("POINT", -5.2, 2.3, 2.6, 30, WARM, .2), L("SPOT", 5.2, 3.1, 2.4, 260, WARM, .1, (5.3, .6, 2.2), angle=120, blend=.8), L("AREA", .5, 3.1, 3.0, 45, WARM, 1.6, (.5, 1.0, 4.0)), L("AREA", 2.6, 3.1, -1.2, 40, (.62, .75, 1), 2.0, (2.6, 0, -.6))


# ---------------------------------------------------------------- tape library: the strongroom of the custom house, aisles of cassettes
def room_tv_arch():
    mats()
    x0, z0, x1, z1, H = -4.2, -3.6, 4.2, 3.6, 3.3
    I.floor(x0, z0, x1, z1, "chequer"), I.ceiling(x0, z0, x1, z1, H, "hallplaster")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    for F, n, g in ((N, 8.4, ()), (S, 8.4, ()), (W, 7.2, ()), (E, 7.2, [(5.2, 1.0, 2.1, "metal", "NEWS")])):
        K.slab(F, n, H, "brickvault" if "brickvault" in MATS else "hallplaster", "hallplaster", 1.2, g, band="bronze", base="marbledark")
    for x in (-2.8, 0, 2.8):                                                 # iron ribs of the strongroom
        box(at(x, 0, H - .24), (-.09, -3.6, 0), (.09, 3.6, .24), MATS["ironplate"], .01)
    # wall shelves, two aisles, one of them pushed over
    for i in range(4):
        tapes(N @ T((1.05 + i * 2.05, -.36, 0)), 1.95, .12, 6, .42, .92)
    for z0_, a in ((1.4, 0),):
        pass
    for x, full in ((-2.55, .9), (-.55, .8)):
        tapes(at(x, -.55, 0), 1.9, .12, 5, .40, full), tapes(at(x, -.53, 0, 180), 1.9, .12, 5, .40, full)
    F = at(1.55, 1.1, .0, 6) @ T((0, 0, .02)) @ RX(-68)
    tapes(F, 1.9, .12, 5, .40, .35), spill(1.6, 1.0, 40, .5), spill(-1.0, 1.3, 16, .5), spill(3.0, -1.4, 14, .4), reelribbon(.4, .6, .5, 2.6), reelribbon(-1.6, 1.8, -.3, 2.2), reelribbon(2.6, 1.7, 2.5, 2.0)
    for i in range(2):
        tapes(W @ T((1.3 + i * 2.05, -.36, 0)), 1.95, .12, 6, .42, .85)
    # the archivist's table: six boxes of weather under a lamp
    h = put("metal_office_desk", (-2.9, 2.85, 0, 180), s=1.0) if False else .78
    D = at(2.85, 2.85, 0, 180)
    box(D, (-1.15, -.40, .74), (1.15, .40, .78), MATS["bench"], .008)
    for sx in (-1.08, 1.08):
        for sy in (-.34, .34):
            box(D, (sx - .03, sy - .03, 0), (sx + .03, sy + .03, .74), MATS["bench"], .004)
    for i in range(6):
        C = D @ T((-.78 + i * .30, -.12, .78)) @ RZ(rnd.uniform(-5, 5))
        box(C, (-.125, -.02, 0), (.125, .02, .21), MATS["tapeB"], .003), quad(C @ T((0, -.022, .105)), .235, .196, f"bwx_tape{i}")
    I.bankers_lamp(D @ T((.98, .15, .78))), L("SPOT", 2.7, 2.6, 2.2, 130, WARM, .05, (2.8, .78, 2.9), angle=85, blend=.8), put("metal_stool_01", (2.7, 2.0, 0, 20)), put("binder_notebook", D @ T((-1.0, .12, .78)) @ RZ(20))
    put("wooden_ladder", at(-3.35, -1.75, 0, 100) @ RX(-10), s=.95), put("tool_cart", (3.6, -.4, 0, 80)), A.corpse("curl_woman", -3.45, 2.7, 60, pool=.8), A.mark(S @ T((7.0, -.02, 1.5)), "w_quiet", 1.3, 2), A.trace(-2.2, 2.4, "drag1", .7, 80, length=1.8), A.shoe(-2.0, 2.0), put("cardboard_box_01", (.9, -2.4, 0, 30)), papers(1.0, 2.2, .003, 10, .8), debris(0, 0, 0, 100, 2.0, "hallplaster", .014)
    K.caged_bulb(at(-1.55, 1.2, H - .1) @ RX(180), 30, True, WARM), L("SPOT", -1.55, 3.0, 1.2, 260, WARM, .06, (-1.5, 0, 1.0), angle=130, blend=.8), K.tube_light(at(1.6, -1.9, H - .1), 1.2, .55), L("POINT", -3.6, 2.6, -2.2, 14, COLD, .2)


# ---------------------------------------------------------------- the studio: news desk, a kitchen that never cooked, a blue wall; three ways round
def newsdesk(M):
    """Curved desk; presenters sit at +y, cameras at -y."""
    for i in range(9):
        a = -48 + i * 12
        Q = M @ T((0, 1.55, 0)) @ RZ(a) @ T((0, -1.75, 0))
        box(Q, (-.20, 0, 0), (.20, .06, .92), MATS["bluesteel" if i % 2 else "panelwood"], .008), box(Q, (-.205, -.10, .92 - .002 * (i % 2)), (.205, .52, .98 - .003 * (i % 2)), MATS["formica"]), box(Q, (-.20, -.012, .10), (.20, 0, .16), MATS["oldbrass"], .003)
    cylinder(M @ T((0, -.215, .55)) @ RX(90), .27, .03, MATS["signred"], n=36), text(M @ T((0, -.26, .55)), "6", .40, MATS["enamel"], depth=.02)


def room_tv_stud():
    mats()
    x0, z0, x1, z1, H = -7, -5.5, 7, 5.5, 6.4
    I.floor(x0, z0, x1, z1, "studiofloor"), I.ceiling(x0, z0, x1, z1, H, "acoustic")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(N, 14, H, "acoustic", "acoustic", 2.6, [(12.2, .95, 2.1, "metal", "CONTROL")], base="concbase"), K.slab(S, 14, H, "acoustic", "acoustic", 2.6), K.slab(E, 11, H, "acoustic", "acoustic", 2.6), K.slab(W, 11, H, "acoustic", "acoustic", 2.6, [(6.0, 1.9, 2.4, lambda F, w, h: studio_door(F, w, h, "EXIT", True))])
    for F, n in ((N, 14), (S, 14), (W, 11), (E, 11)):                        # quilted absorber panels
        for i in range(int(n / 1.4)):
            for z in (2.75, 4.2):
                box(F, (i * 1.4 + .06, -.05, z), (i * 1.4 + 1.34, 0, z + 1.36), MATS["foam"], .04)
    # control room window on the upper level, with its iron walk
    C = N @ T((9.0, 0, 3.0))
    box(C, (-2.2, -.10, 0), (2.2, .02, 1.55), MATS["iron"], .02), quad(C @ T((0, -.105, .78)), 4.1, 1.30, "ctrlglow" if "ctrlglow" in MATS else "dimglass")
    for x in (-1.0, .35):
        box(C, (x - .03, -.13, .08), (x + .03, -.10, 1.48), MATS["iron"])
    box(C @ T((.9, -.11, 0)), (-.10, -.005, .35), (.10, .005, .95), MATS["black"], .05), cylinder(C @ T((.9, -.11, 1.05)) @ RX(90), .10, .01, MATS["black"], n=20) if False else None
    lamp("AREA", C @ Vector((0, -.35, .8)), 34, (.55, .75, 1), 2.0, aim=C @ Vector((0, -5, -3)))
    grid(x0 + .2, z0 + .2, x1 - .2, z1 - .2, 5.0, 6, 5)
    # --- news set, centre
    newsdesk(at(0, .15, .14)), cylinder(at(0, -.55), 2.35, .14, MATS["panelwood"], n=64), lathe(at(0, -.55), [(2.35, 0), (2.38, .02), (2.38, .13), (2.35, .15)], MATS["oldbrass"], 64)
    for x, a in ((-.55, 8), (.62, -160)):
        put("modern_arm_chair_01", (x, -1.35, .14, a), s=.95) if x < 0 else A.drop("modern_arm_chair_01", x + .4, -1.5, 60, (0, 86), .14, s=.95)
    B = at(0, -2.45)                                                        # backdrop behind the presenters, both sides painted
    box(B, (-2.0, -.05, .0), (2.0, .05, 2.75), MATS["bluesteel"], .01), quad(B @ T((0, -.056, 1.65)), 2.1, 1.55, "bwx_standbyoff"), [box(B, (s * 1.55 - .28, -.07, .3), (s * 1.55 + .28, -.05, 2.5), MATS["panelwood"], .01) for s in (-1, 1)], quad(B @ RZ(180) @ T((0, -.056, 1.4)), 3.8, 2.6, "bench")
    for s in (-1.5, 0, 1.5):
        tube([B @ Vector((s, .06, 2.4)), B @ Vector((s, .75, .03))], .022, MATS["bench"])
    lathe(at(.35, .02, 1.12), [(0, .003), (.028, .003), (.035, .11), (.033, .11), (.026, .008), (0, .008)], MATS["shard"], 18), cylinder(at(.35, .02, 1.125), .027, .055, MATS["water"], n=16)
    tube([at(-.35, -.02, 1.12).translation, at(-.35, .02, 1.36).translation, at(-.35, .08, 1.44).translation], .008, MATS["black"]), cylinder(at(-.35, .07, 1.42) @ RX(60), .028, .09, MATS["foam"], n=14), cylinder(at(-.35, -.02, 1.12), .06, .02, MATS["iron"], n=20)
    papers(.05, .0, 1.125, 5, .12), quad(at(.72, .1, 1.127, 15) @ RX(-90), .26, .30, "bwx_rundown")
    # --- kitchen set, west: three flats, a counter island, plaster cakes
    Kt = at(-4.7, -4.55)
    box(Kt, (-1.9, .0, 0), (1.9, .06, 2.5), MATS["skinwall"]), box(Kt @ T((-1.9, 0, 0)) @ RZ(-72), (0, 0, 0), (1.5, .06, 2.5), MATS["skinwall"]) if False else None
    for i in range(3):
        box(Kt, (-1.75 + i * .8, -.60, .08), (-.98 + i * .8, 0, .88), MATS["panelwhite"], .008), box(Kt, (-1.70 + i * .8, -.62, .18), (-1.03 + i * .8, -.60, .80), MATS["feltgreen"], .008)
    box(Kt, (-1.8, -.64, .88), (.68, 0, .93), MATS["formica"], .008), put("electric_stove", Kt @ T((1.12, -.30, 0)), only=("stovetop", "sheet", "oven", "door", "knob"), skip=("wdg", "hinge")), put("pot_enamel_01", Kt @ T((1.05, -.3, .87)))
    for i in range(2):
        box(Kt, (-1.7 + i * 1.1, -.30, 1.55), (-.8 + i * 1.1, 0, 2.2), MATS["feltgreen"], .01)
    quad(Kt @ T((1.0, -.005, 1.7)), .8, .8, "farwin" if "farwin" in MATS else "paper"), I.curtain(Kt @ T((1.0, -.05, 0)), 1.0, 1.35, 2.15, "linen", 6, .04)
    Is = at(-4.55, -2.2, 0, 4)                                               # its island: what one hides behind
    box(Is, (-1.05, -.38, 0), (1.05, .38, .86), MATS["feltgreen"], .01), box(Is, (-1.15, -.46, .86), (1.15, .46, .92), MATS["marbletop"], .01)
    lathe(Is @ T((-.4, 0, .92)), [(.05, 0), (.05, .08), (.17, .09), (.17, .10), (0, .10)], MATS["porcelain"], 26), lathe(Is @ T((-.4, 0, 1.02)), [(0, 0), (.13, 0), (.13, .10), (.11, .12), (0, .12)], MATS["enamelred"], 26), put("jug_01", Is @ T((.35, .1, .92))), put("tea_set_01", Is @ T((.7, -.1, .92))) if False else None
    # --- weather wall, east
    Bl = at(6.55, .9, 0, -90)
    box(Bl, (-2.5, -.02, .0), (2.5, .05, 3.3), MATS["bluescreen"], .01), box(at(5.55, .9), (-1.0, -2.5, 0), (1.05, 2.5, .012), MATS["bluescreen"])
    Mp = at(4.0, 3.55, 0, -152)
    box(Mp, (-.80, -.03, .75), (.80, .03, 2.0), MATS["mahogany"], .01), quad(Mp @ T((0, -.036, 1.38)), 1.5, 1.07, "bwx_map6"), [tube([Mp @ Vector((s * .7, 0, .75)), Mp @ Vector((s * .85, y, 0))], .02, MATS["iron"]) for s in (-1, 1) for y in (-.3, .3)]
    Ds = at(4.15, -.9, 0, -84)                                              # the weatherman's podium and a rack of maps: second island
    box(Ds, (-.65, -.30, 0), (.65, .30, 1.0), MATS["panelwood"], .012), box(Ds, (-.72, -.36, 1.0), (.72, .36, 1.05), MATS["formica"], .01), text(Ds @ T((0, -.31, .6)), "WEATHER", .17, MATS["oldbrass"], depth=.01), RL.filing(at(4.35, .35, 0, 95), 3, None, "bluesteel")
    # --- floor: cables, marks, flats leaning, audience risers at the south wall
    for i in range(2):
        box(at(-3.6, 4.35 + i * .62, 0), (-2.6, -.31, 0), (2.6, .31, .22 + .24 * i), MATS["black"], .01)
        K.seats(at(-4.7, 4.38 + i * .62, .22 + .24 * i), 4, "seatblue"), K.seats(at(-2.35, 4.38 + i * .62, .22 + .24 * i), 4 if i else 3, "seatblue")
    for p in (((-6.6, -3.0), (-3.0, 1.2), (-.5, 2.4), (1.8, 2.6)), ((1.8, 2.6), (3.2, 1.7), (5.0, -3.4), (6.6, -4.8)), ((-1.8, 2.9), (.2, 3.4), (3.0, 4.9))):
        tube([at(x, z, .014).translation for x, z in p], .013, MATS["black"]), tube([at(x + .05, z + .06, .014).translation for x, z in p], .010, MATS["cable0"])
    for x, z, a in ((0, 2.35, 0), (-2.6, 1.8, 40), (2.7, 1.9, -40)):         # tape crosses where the cameras stand
        for r in (45, -45):
            box(at(x, z, .001, a + r), (-.22, -.02, 0), (.22, .02, .003), MATS["yellowline"])
    for k in range(3):
        box(at(6.35, -3.3 + k * .16, 0, -84 - k * 3) @ RX(-7), (-1.1, -.02, 0), (1.1, .02, 2.9), MATS[("skinwall", "bench", "bluesteel")[k]], .006)
    # lift for scenery: frame of the shaft and rails, the platform itself is live
    Lf = at(4.9, 4.55)
    for sx in (-1.0, 1.0):
        for sy in (-.75, .75):
            box(Lf, (sx - .05, sy - .05, 0), (sx + .05, sy + .05, 3.0), MATS["yellowline"], .006)
    box(Lf, (-1.05, -.80, 2.95), (1.05, .80, 3.05), MATS["iron"], .01), box(Lf, (-1.12, -.88, 0), (1.12, .88, .012), MATS["ironplate"])
    for i in range(12):
        box(Lf, (-1.12 + i * .19, .80, .012), (-1.03 + i * .19, .88, .016), MATS["yellowline"])
    text(Lf @ T((0, -.81, 3.0)), "SCENE LIFT  -  2 TONS", .08, MATS["enamel"], depth=.003), box(Lf @ T((-1.0, -.86, 1.1)), (-.09, -.05, 0), (.09, .02, .26), MATS["yellowline"], .008), cylinder(Lf @ T((-1.0, -.91, 1.18)) @ RX(90), .032, .02, MATS["redglow"], n=16), cylinder(Lf @ T((-1.0, -.91, 1.28 - .02)) @ RX(90), .032, .02, MATS["ledg"], n=16)
    # stand of the lighting console (console itself is live) and the three loudspeakers' brackets
    box(at(1.9, 4.75), (-.65, -.32, 0), (.65, .32, .74), MATS["black"], .01), box(at(1.9, 4.75), (-.70, -.36, .74), (.70, .36, .78), MATS["steelgrey"], .008)
    for x, z, a in ((-6.6, -1.0, 90), (6.6, -1.9, -90), (-6.6, 3.4, 90)):
        box(at(x, z, 3.0, a), (-.05, -.35, 0), (.05, .15, .05), MATS["iron"], .004)
    # what happened: they broadcast to the end; the crew was made to line up by the backdrop
    A.corpse("prone_worker", -1.6, 2.6, 130, pool=1.3), A.corpse("sit_man", 2.35, -2.85, 200, pool=.9), A.mark(B @ T((1.5, -.075, 1.4)), "spatter1", 1.0), A.casings(.2, 1.2, 46, .7), A.trace(1.2, 3.4, "drag0", .8, 70, length=2.6), A.garment(-3.0, .4, "clothB", 30), A.glass_bits(-1.2, 1.2, 140, .5), A.shoe(.9, 2.2), papers(.2, 1.7, .003, 18, 1.3, ("bwx_rundown", "doc0", "doc1")), debris(0, .5, 0, 120, 3.0, "iron", .010), put("metal_stool_01", (-2.6, 3.0, 0, 20)), A.drop("folding_wooden_stool", 2.9, 3.2, 40, (88, 0)), K.D.sawhorse(at(2.6, -4.7, 0, 0)) if False else None
    studio_cam(1.45, 2.55, (.1, -.6), live=True), studio_cam(-2.75, 1.75, (-.3, -.6)), studio_cam(3.15, 1.75, (6.4, .6), 1.15)
    for x, y, e in ((-3.2, -.2, 90), (2.8, -.4, 90), (0, 3.6, 70)):           # work light up in the grid, so that pipes and lamps read against the dark
        lamp("AREA", at(x, y, 5.9).translation, e, (.62, .74, 1), 2.4, aim=at(x, y, 0).translation), lamp("AREA", at(x, y, 3.9).translation, e * .55, (.62, .74, 1), 2.2, aim=at(x, y, 9).translation)
    # light: three areas (news / kitchen / weather) from the grid
    fresnel(at(-1.4, 2.3, 5.0), True, (-.2, 1.0, -.6), 2200), fresnel(at(1.6, 2.3, 5.0), True, (.4, .9, -.7), 800), fresnel(at(-.3, -3.6, 5.0), True, (0, 1.2, .3), 420, (.6, .78, 1))
    fresnel(at(-4.0, .4, 5.0), True, (-4.6, .9, -3.0), 2200, WARM), fresnel(at(-6.0, .3, 5.0)), fresnel(at(3.3, .9, 5.0), True, (6.5, 1.4, .9), 1800, (.55, .72, 1)), fresnel(at(3.1, -1.6, 5.0)), fresnel(at(-2.6, 3.6, 5.0)), fresnel(at(4.6, -3.4, 5.0)), fresnel(at(1.2, 4.2, 5.0))
    L("SPOT", 4.9, 4.9, 4.2, 260, SODIUM, .1, (4.9, 0, 4.5), angle=70, blend=.7), L("SPOT", -3.4, 5.0, 3.0, 120, WARM, .2, (-3.6, 0, 4.4), angle=70, blend=.8), L("AREA", 0, 5.8, 0, 135, (.62, .74, 1), 7, (0, 0, 0)), L("SPOT", 1.6, 4.7, -4.9, 700, (.7, .82, 1), .12, (-.4, .2, -3.6), angle=75, blend=.6), L("SPOT", -5.4, 4.7, 2.2, 420, WARM, .12, (-5.2, 0, 1.0), angle=80, blend=.7), L("SPOT", 5.9, 4.6, -3.8, 120, COLD, .1, (5.2, 0, -4.8), angle=80, blend=.8)
    A.shaft((-1.4, 4.5, 2.3), (-.3, 1.0, -.4), .12, 1.0, (1, .9, .75), .035)


# ---------------------------------------------------------------- control room over the studio
def room_tv_ctrl():
    mats()
    x0, z0, x1, z1, H = -4.2, -2.6, 4.2, 2.6, 2.7
    I.floor(x0, z0, x1, z1, "carpet"), K.tile_ceiling(x0, z0, x1, z1, H, .10, .06)
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    def view(F, w, h):                                                       # the big window: the news set far below
        box(F, (-w / 2, -.02, 0), (w / 2, .16, .95), MATS["acoustic"]), box(F, (-w / 2, -.06, .95), (w / 2, .16, 1.0), MATS["steel"], .005)
        for x in (-w / 2 + .03, -.7, .7, w / 2 - .03):
            box(F, (x - .03, -.02, 1.0), (x + .03, .10, h), MATS["iron"], .005)
        box(F, (-3.6, 6.8, -3.2), (3.6, 6.9, 2.8), MATS["acoustic"]), box(F, (-4, .2, -3.3), (4, 6.9, -3.2), MATS["studiofloor"]), box(F @ T((0, 4.6, -3.2)), (-1.6, -.05, 0), (1.6, .05, 2.2), MATS["bluesteel"]), quad(F @ T((0, 4.54, -2.0)), 1.9, 1.3, "bwx_standbyoff"), newsdesk(F @ T((0, 2.6, -3.2)))
        for i in range(4):
            tube([F @ Vector((-3.5, 1.0 + i * 1.4, 1.5)), F @ Vector((3.5, 1.0 + i * 1.4, 1.5))], .026, MATS["iron"])
        lamp("SPOT", F @ Vector((1.2, 1.2, 1.3)), 5200, WHITE, .1, aim=F @ Vector((0, 3.4, -2.8)), angle=50, blend=.5), lamp("AREA", F @ Vector((0, 3.0, 2.4)), 420, (.6, .75, 1), 3, aim=F @ Vector((0, 3.4, -3)))
    K.slab(S, 8.4, H, "acoustic", "acoustic", 1.2, [(3.9, 4.4, 2.15, view)]), K.slab(N, 8.4, H, "acoustic", "acoustic", 1.2), K.slab(W, 5.2, H, "acoustic", "acoustic", 1.2), K.slab(E, 5.2, H, "acoustic", "acoustic", 1.2, [(1.2, .95, 2.1, "metal", "STUDIO")])
    # desk under the window with two rows of monitors
    console(at(.3, 1.45, 0, 180), 3.6, 34)
    for i in range(7):
        K.screen(at(-1.35 + i * .52, 2.32, 1.02, 0), ("static", "bwx_cam", "bwx_standby", "bwx_standbyoff", "bwx_cam", "bwx_bars", "static")[i], .34, .26, (4, 8, 12, 0, 7, 6, 3)[i], (.55, .8, 1)) if False else None
    Mw = N @ T((3.6, -.02, 1.15))                                            # monitor wall opposite, so that the light falls on the operator
    box(Mw, (-1.9, -.34, -.05), (1.9, 0, 1.35), MATS["black"], .01)
    for i in range(10):
        K.screen(Mw @ T((-1.5 + i % 5 * .75, -.36, .0 + (1 - i // 5) * .64)), ("bwx_cam", "static", "bwx_standby", "bwx_cam", "bwx_standbyoff", "bwx_bars", "bwx_standbyoff", "bwx_cam", "static", "bwx_standbyoff")[i], .56, .42, (9, 4, 16, 8, 0, 10, 0, 8, 4, 0)[i], (.55, .8, 1), False)
    box(Mw, (-1.95, -.62, -.42), (1.95, 0, -.36), MATS["panelwood"], .01), [box(Mw, (s * 1.8 - .04, -.58, -1.15), (s * 1.8 + .04, 0, -.42), MATS["panelwood"]) for s in (-1, 1)]
    # patch bay: three rows of sockets with numbered ends hanging loose (the plugs are live)
    P = W @ T((3.55, -.02, .75))
    box(P, (-.62, -.10, -.2), (.62, .02, 1.30), MATS["steelgrey"], .01)
    for r in range(3):
        z = 1.02 - r * .40
        box(P, (-.55, -.112, z - .13), (.55, -.10, z + .13), MATS["black"], .004), text(P @ T((-.47, -.114, z)), str(r + 1) if False else ("TOP", "MID", "LOW")[r], .07, MATS["enamel"], depth=.002)
        for i in range(12):
            for q in (-.05, .05):
                cylinder(P @ T((-.33 + i * .072, -.114, z + q)) @ RX(90), .016, .006, MATS["oldbrass"], n=12), cylinder(P @ T((-.33 + i * .072, -.120, z + q)) @ RX(90), .009, .004, MATS["black"], n=10)
        box(P, (.50, -.118, z - .02), (.53, -.112, z + .01), MATS["redglow"])
    for i in range(7):
        a, b, s = -.33 + rnd.randrange(12) * .072, -.33 + rnd.randrange(12) * .072, rnd.choice((.10, .16, .22))
        z = 1.02 - rnd.randrange(3) * .40 - .05
        tube([P @ Vector((a, -.12, z)), P @ Vector((a, -.20, z - .02)), P @ Vector(((a + b) / 2, -.21, z - s)), P @ Vector((b, -.20, z - .02)), P @ Vector((b, -.12, z))], .009, MATS[f"cable{i % 4}"])
    quad(P @ T((.95, -.0, .55)), .30, .28, "bwx_patch"), lamp("SPOT", P @ Vector((0, -.9, 1.8)), 90, WARM, .05, aim=P @ Vector((0, 0, .5)), angle=80, blend=.8)
    # tape machines
    for i in range(3):
        rack(at(-3.75, -1.75 + i * .0, 0, 90) @ T((-.0 + i * .64 - .3, 0, 0)), 1.95, seed=i) if False else None
    for i in range(3):
        rack(E @ T((2.6 + i * .64, -.58, 0)), 1.95, seed=i + 1)
    put("modern_arm_chair_01", (.9, .55, 0, 10), s=.95), A.corpse("chair_man", -.6, .62, 0, y=.03), put("modern_arm_chair_01", (-.6, .60, 0, 0), s=.95), A.trace(1.7, -.3, "drag1", .7, 70, length=1.8), put("binder_notebook", at(1.6, 1.3, .86, 20)), I.ashtray(at(-1.35, 1.25, .87)), papers(.4, .1, .003, 14, .9, ("bwx_rundown", "doc0", "doc1")), spill(-2.2, .9, 7, .2), reelribbon(-2.4, .6, .3, 1.8), A.glass_bits(2.0, 1.6, 60, .3), A.garment(2.4, -1.7, "clothB"), put("cardboard_box_01", (3.8, 2.2, 0, 10))
    A.mark(N @ T((7.2, -.02, 1.6)), "w_lied", .9, 3)
    K.tube_light(at(2.7, -.6, H), 1.2, .28), L("POINT", -2.0, 2.2, .3, 10, WARM, .15), L("AREA", .0, 2.45, 2.2, 30, WHITE, 1.6, (0, .4, -.4))


# ---------------------------------------------------------------- upper corridors: offices east, artists west
def upper(gaps, dado="panelwood"):
    H = 3.3
    N, S, W, E = corridor(-7, -1.3, 7, 1.3, H, gaps, "floorwood", dado)
    box(at(0, 0), (-6.8, -.62, 0), (6.8, .62, .008), MATS["carpet"], .003), [box(at(0, 0), (-6.8, s * .60 - .015, 0), (6.8, s * .60 + .015, .010), MATS["oldbrass"]) for s in (-1, 1)]
    return N, S, W, E, H


def room_eupper():
    mats()
    N, S, W, E, H = upper(dict(W=[(1.3, 1.12, 2.2, "double")], S=[(3.6, 1.5, 2.5, stair_down)], N=[(3.2, .95, 2.1, "wood"), (6.6, .95, 2.1, "wood")], E=[(1.3, 1.2, 2.25, "double")]))
    text(E @ T((1.3, -.04, 2.55)), "H. MOSER  -  STATION MANAGER", .10, MATS["bronzebright"], depth=.01), text(N @ T((3.2, -.04, 2.38)), "SALES", .09, MATS["bronzebright"], depth=.01), text(N @ T((6.6, -.04, 2.38)), "LEGAL", .09, MATS["bronzebright"], depth=.01), text(W @ T((1.3, -.04, 2.5)), "GALLERY", .10, MATS["bronzebright"], depth=.01)
    # awards case and the sponsor's plaque
    C = N @ T((10.6, -.02, 0))
    box(C, (-1.2, -.38, 0), (1.2, 0, .75), MATS["mahogany"], .012), box(C, (-1.2, -.04, .75), (1.2, 0, 2.0), MATS["velvetred"]), box(C, (-1.24, -.40, 2.0), (1.24, 0, 2.08), MATS["mahogany"], .012)
    for x in (-1.2, 0, 1.2):
        box(C, (x - .02, -.38, .75), (x + .02, -.34, 2.0), MATS["mahogany"], .004)
    for i, x in enumerate((-.95, -.6, -.25, .3, .62, .95)):
        lathe(C @ T((x, -.19, .76 if i % 2 else .78)), [(.07, 0), (.07, .03), (.02, .05), (.015, .16), (.06, .22), (.075, .32), (.06, .34)], MATS["bronzebright"], 18)
    lamp("POINT", C @ Vector((0, -.25, 1.85)), 14, WARM, .1), A.glass_bits(3.9, -.7, 180, .35)
    Pq = S @ T((8.6, -.02, 1.85))
    box(Pq, (-.55, -.03, -.36), (.55, 0, .36), MATS["oldbrass"], .008), text(Pq @ T((0, -.034, .15)), "THIS STATION IS", .10, MATS["ink"], depth=.002), text(Pq @ T((0, -.034, -.02)), "BROUGHT TO YOU BY", .10, MATS["ink"], depth=.002), text(Pq @ T((0, -.034, -.20)), "KRONOS", .17, MATS["ink"], depth=.002)
    put("painted_wooden_bench", (1.2, 1.02, 0, 180)), A.corpse("sit_man", -.75, .98, 180, pool=.8), RL.bust(at(-6.3, .95, 0, 160)), RL.bust(at(6.35, -.95, 0, -20)), A.drop("potted_plant_02", 4.4, .8, 40, (84, 0), s=.8), A.drop("GothicCabinet_01", -2.2, -.72, 88, (0, 84), s=.62) if False else None
    A.corpse("prone_man", 5.2, .15, 100, pool=1.2), A.trace(3.1, .1, "drag0", .8, 92, .012, 2.6), RL.filing(at(-5.3, -.98), 4, 1), papers(-4.8, -.1, .014, 22, .9, ("doc0", "doc1", "doc3")), papers(1.8, .1, .014, 10, .8), debris(0, 0, 0, 90, 1.8, "hallplaster", .014), I.painting(S @ T((6.6, 0, 1.9)), .7, .8, "fancy_picture_frame_02", 6), put("water_cooler", (0, 0)) if False else None
    Wc = at(-2.55, -.98)                                                     # water cooler, half full, nobody touches it
    box(Wc, (-.17, -.17, 0), (.17, .17, .95), MATS["panelwhite"], .02), lathe(Wc @ T((0, 0, .97)), [(.05, 0), (.13, .07), (.135, .20), (.14, .21), (.135, .22), (.135, .40), (.10, .44), (0, .44)], MATS["pane"], 28), cylinder(Wc @ T((0, 0, 1.04)), .127, .19, MATS["plasticblue"], n=28), box(Wc, (-.05, -.21, .72), (.05, -.17, .78), MATS["plasticblue"], .01), text(Wc @ T((0, -.175, .45)), "KRONOS", .06, MATS["plasticblue"], depth=.002)
    globe(-3.6, 0, H, 110), globe(1.6, 0, H, 0, False), I.sconce(N @ T((8.6, -.02, 1.95)), True, 14), I.sconce(S @ T((1.6, -.02, 1.95)), True, 12), L("AREA", 6.2, 2.9, .2, 18, MOON, 1.0, (4.6, 0, 0))


def room_pupper():
    mats()
    N, S, W, E, H = upper(dict(E=[(1.3, 1.12, 2.2, "double")], S=[(3.6, 1.5, 2.5, stair_down)], N=[(4.0, .95, 2.1, "wood"), (9.4, .95, 2.1, "wood")], W=[(1.3, 1.6, 2.3, "glass")]), "tilegreen")
    text(N @ T((4.0, -.04, 2.38)), "MAKE-UP", .10, MATS["bronzebright"], depth=.01), text(N @ T((9.4, -.04, 2.38)), "GREEN ROOM", .09, MATS["bronzebright"], depth=.01), text(E @ T((1.3, -.04, 2.5)), "GALLERY", .10, MATS["bronzebright"], depth=.01), text(W @ T((1.3, -.04, 2.6)), "SKYWALK TO ARCADE", .11, MATS["signW"], depth=.01)
    G = S @ T((3.6, -.13, 0))                                               # folding grille at the stair, bolted on this side; the grille is live, its box stays
    box(G, (-.98, -.06, 0), (-.88, .02, 2.45), MATS["iron"], .006), box(G, (.88, -.06, 0), (.98, .02, 2.45), MATS["iron"], .006)
    # guests who came over the bridge: trolleys, blankets, numbered chairs
    K.seats(N @ T((6.7, -.42, 0)), 4, "seatblue"), A.corpse("sit_woman", 2.2, -1.02, 0, pool=.7), A.luggage(-4.6, .75, 30, 3), put("wheelchair_01", (5.6, .55, 0, 120)), A.garment(.3, .4, "clothC", 60, .012), A.garment(-1.2, -.5, "linen", 20, .012, 1.6), put("hand_truck", (-6.4, -.95, 0, 20)), put("wooden_crate_01", (-5.8, -.85, 0, 10)), put("wooden_crate_02", (4.0, .9, 0, 4), s=.9)
    A.corpse("prone_patient", -2.6, .1, 80, pool=1.2), A.trace(-4.3, -.1, "drag0", .8, 90, .012, 2.6), A.trace(3.6, .1, "steps", .5, 90, .012), A.mark(S @ T((9.4, -.02, 1.75)), "w_hold", 1.2, 2), A.mark(N @ T((11.6, -.02, 1.45)), "hands", .8, 5), A.bullets(E, .4, 1.6, 5, .2, .3)
    for i, x in enumerate((6.4, 7.6, 11.4)):
        box(S @ T((x, 0, 1.95)), (-.27, -.03, -.35), (.27, 0, .35), MATS["mahogany"], .008), quad(S @ T((x, -.034, 1.95)), .46, .60, ("photo2", "bwx_star", "photo4")[i])
    papers(-.4, .1, .014, 12, 1.2, ("doc0", "newspaper", "doc2")), debris(0, 0, 0, 100, 2.0, "hallplaster", .015), A.glass_bits(-6.0, .3, 160, .35), flat(-5.6, 0, .012, 1.8, 1.4, "puddle"), A.shoe(1.1, .5), A.shoe(1.3, .2, side=True)
    globe(3.4, 0, H, 100), globe(-1.8, 0, H, 0, False), I.sconce(N @ T((2.6, -.02, 1.95)), True, 13), L("SPOT", 5.2, 3.0, 0, 200, WARM, .1, (5.0, 0, .1), angle=130, blend=.8), L("SPOT", .0, 3.0, -.2, 150, WARM, .1, (-.2, 0, -.5), angle=130, blend=.8), L("AREA", -7.9, 2.2, 0, 150, MOON, 1.4, (-4.5, 0, 0)), L("POINT", -1.8, 2.3, .1, 9, WARM, .3)


# ---------------------------------------------------------------- make-up: the safe room
def room_pbreak():
    mats()
    x0, z0, x1, z1, H = -3.2, -2.5, 3.2, 2.5, 2.8
    I.floor(x0, z0, x1, z1, "linobrown"), I.ceiling(x0, z0, x1, z1, H, "ceil")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    I.wall(N, 6.4, H, "paperred"), I.wall(S, 6.4, H, "paperred", [(4.6, .95, 2.1, "wood")]), I.wall(W, 5, H, "paperred"), I.wall(E, 5, H, "paperred")
    plain("mirrorglass", (.75, .78, .78), .02, 1.0)
    box(N, (.35, -.55, .72), (4.75, 0, .78), MATS["formica"], .01), [box(N, (x - .03, -.5, 0), (x + .03, 0, .72), MATS["panelwhite"], .006) for x in (.4, 1.8, 3.25, 4.7)]
    for i in range(3):                                                      # three mirrors framed with bulbs, one bulb in four alive
        F = N @ T((1.1 + i * 1.45, -.02, 1.45))
        box(F, (-.60, -.04, -.48), (.60, 0, .52), MATS["panelwhite"], .01), quad(F @ T((0, -.043, .02)), .92, .74, "mirrorglass")
        pts = [(-.53, -.36 + k * .19) for k in range(5)] + [(.53, -.36 + k * .19) for k in range(5)] + [(-.36 + k * .24, .46) for k in range(4)]
        for k, (x, z) in enumerate(pts):
            on = (k * 7 + i) % 4 != 3 if i == 1 else (k + i) % 5 == 0
            lathe(F @ T((x, -.045, z)) @ RX(90), [(.014, 0), (.018, .015), (.032, .045), (.026, .07), (0, .08)], MATS["lampglow" if on else "opaloff" if "opaloff" in MATS else "lampoff"], 14)
        if i == 1:
            lamp("AREA", F @ Vector((0, -.35, .1)), 60, WARM, .9, aim=F @ Vector((0, -2.5, -.8)))
        else:
            lamp("POINT", F @ Vector((0, -.3, .1)), 7, WARM, .2)
    for i, a in enumerate((8, -20, 160)):
        put("modern_arm_chair_01", (-2.1 + i * 1.45, -1.45, 0, a), s=.9)
    for i in range(16):                                                     # powder, brushes, bottles
        x = rnd.uniform(.5, 4.6)
        cylinder(N @ T((x, -rnd.uniform(.12, .42), .78)), rnd.uniform(.015, .04), rnd.uniform(.03, .14), MATS[rnd.choice(("porcelain", "enamelred", "clothC", "bottleB" if "bottleB" in MATS else "brass", "black"))], n=14)
    put("cassette_player", N @ T((3.95, -.28, .78)) @ RZ(-12)), put("vintage_oil_lamp", N @ T((4.55, -.25, .78)), s=.8) if False else None
    # wig stand, wardrobe rail, sofa where somebody slept with her shoes on the floor
    for i in range(2):
        W_ = at(2.75, -1.95 + i * .5)
        tube([W_.translation, W_ @ Vector((0, 0, 1.35))], .014, MATS["steel"]), lathe(W_ @ T((0, 0, 1.35)), [(.05, 0), (.045, .06), (.085, .14), (.095, .22), (.07, .30), (0, .33)], MATS["linen"], 22), cylinder(W_, .13, .02, MATS["iron"], n=20)
        lathe(W_ @ T((0, .01, 1.50)), [(.10, -.10), (.115, .02), (.105, .12), (.07, .19), (0, .21)], MATS["bench" if i else "black"], 18)
    put("sofa_02", (-2.5, 1.35, 0, 90), s=.85), A.garment(-2.4, 1.2, "linen", 85, .45, 2.0), put("throw_pillows_01", (-2.5, 2.0, .45, 80), s=.8), A.shoe(-1.7, 1.2, rot=80), A.shoe(-1.68, 1.42, rot=84), put("CoffeeTable_01", (-1.0, 1.55, 0, 90), s=.6) if False else None
    R = at(1.9, 2.1, 0, 0)
    for s in (-.95, .95):
        tube([R @ Vector((s, 0, 0)), R @ Vector((s, 0, 1.75))], .018, MATS["steel"])
    tube([R @ Vector((-.95, 0, 1.75)), R @ Vector((.95, 0, 1.75))], .018, MATS["steel"])
    for i in range(12):
        I.curtain(R @ T((-.85 + i * .15, 0, 0)) @ RZ(84 + rnd.uniform(-9, 9)), .44, .45 + rnd.uniform(0, .3), 1.70, ("clothA", "clothB", "clothC", "clothD", "linen", "velvetred")[i % 6], 3, .03)
    put("wooden_military_crate", (2.75, .55, 0, -90), s=.95), put("life_jacket", (2.9, 1.3, 0, 200)) if False else None, put("side_table_01", (-2.75, .15, 0, 90)), put("vintage_oil_lamp", (-2.75, .15, .56)), L("POINT", -2.65, .95, .15, 26, (1, .6, .28), .05)
    A.picture(E @ T((3.2, -.02, 1.7)), "bwx_star", .55, -2, 0), A.picture(W @ T((3.9, -.02, 1.7)), "bwx_rundown", .32, 3, 0), A.picture(E @ T((1.2, -.02, 1.6)), "calendar", .3, 2), put("wall_clock", S @ T((3.2, -.01, 2.1)), wall=True, s=.8), papers(.2, .3, .003, 5, .5), flat(-.2, .3, .004, 2.6, 1.7, "rug_red")
    I.sconce(S @ T((1.6, 0, 1.8)), True, 10), L("POINT", 1.6, 2.2, 1.0, 12, WARM, .25)


# ---------------------------------------------------------------- behind the hall's clock
def gear(M, r, n, t=.06, mat="brass", spokes=5):
    lathe(M, [(r * .82, 0), (r * .97, 0), (r * .97, t), (r * .82, t), (r * .82, 0)], MATS[mat], max(24, n))
    for i in range(n):
        a = 2 * math.pi * i / n
        box(M @ RZ(math.degrees(a)), (r * .95, -math.pi * r / n * .48, 0), (r * 1.06, math.pi * r / n * .48, t), MATS[mat])
    for i in range(spokes):
        box(M @ RZ(360 / spokes * i), (0, -r * .05, t * .2), (r * .86, r * .05, t * .8), MATS[mat], .003)
    cylinder(M, r * .14, t * 1.5, MATS["iron"], n=18)


def room_clockroom():
    mats()
    x0, z0, x1, z1, H = -3.0, -3.0, 3.0, 3.0, 4.6
    I.floor(x0, z0, x1, z1, "floorwood")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    for F, g in ((N, ()), (S, [(1.0, .95, 2.1, "wood")]), (E, ()), (W, ())):
        K.slab(F, 6, H, "brickold" if "brickold" in MATS else "hallplaster", "hallplaster", 1.0, g, base="bench")
    for i in range(5):                                                      # beams and boards of the tower floor
        box(at(-2.4 + i * 1.2, 0, H - .22), (-.10, -3, 0), (.10, 3, .24), MATS["bench"], .01)
    box(at(0, 0), (-3, -3, H), (3, 3, H + .08), MATS["bench"])
    # back of the great dial in the south wall, lit from the hall
    D = S @ T((3.9, -.03, 2.35))
    cylinder(D @ RX(90), 1.05, .03, MATS["iron"], n=56), plain("dialback", (1, .74, .42), .5, emit=.75), cylinder(D @ T((0, -.031, 0)) @ RX(90), .86, .006, MATS["dialback"], n=64)
    lathe(D @ RX(90), [(.84, .03), (.84, .10), (1.05, .10), (1.05, .03)], MATS["bronzebright"], 56)
    for ang, l_, w_ in ((-128.5, .46, .05), (-102, .72, .035)):               # the hands from behind: the shadow of 4:17, the wrong way round
        box(D @ RY(ang), (-w_, -.046, -.10), (w_, -.040, l_), MATS["black"])
    for a in range(12):
        box(D @ RY(30 * a), (-.022, -.046, .70), (.022, -.040, .82), MATS["black"])
    for a in range(12):
        box(D @ RY(30 * a), (-.012, -.05, .2), (.012, -.036, .98), MATS["iron"])
    lamp("AREA", D @ Vector((0, -.25, 0)), 55, (1, .80, .50), 1.4, aim=D @ Vector((0, -4, -1.6)))
    # movement on its iron bed: the shaft to the dial, weights in the corner, stopped at 4:17 by a hand
    M = at(-.9, 1.05, 0)
    for sx in (-.75, .75):
        for sy in (-.38, .38):
            box(M, (sx - .05, sy - .05, 0), (sx + .05, sy + .05, 1.0), MATS["iron"], .01)
    box(M, (-.88, -.46, 1.0), (.88, .46, 1.10), MATS["bronzedark"], .015)
    for y in (-.36, .30):
        box(M, (-.80, y - .03, 1.1), (-.70, y + .03, 1.95), MATS["bronzedark"], .01), box(M, (.70, y - .03, 1.1), (.80, y + .03, 1.95), MATS["bronzedark"], .01), box(M, (-.80, y - .03, 1.9), (.80, y + .03, 1.98), MATS["bronzedark"], .01)
    for x, z, r, n, y in ((-.36, 1.52, .36, 36, -.18), (.20, 1.42, .22, 22, -.10), (.50, 1.62, .15, 16, -.18), (-.05, 1.72, .12, 12, .02), (.38, 1.36, .28, 30, .12)):
        gear(M @ T((x, y, z)) @ RX(90), r, n, .04)
    cylinder(M @ T((-.45, .16, 1.30)) @ RY(90), .12, .7, MATS["bench"], n=24), tube([M @ Vector((0, -.45, 1.6)), S @ Vector((3.9, -.06, 2.35))], .022, MATS["steel"])
    tube([M @ Vector((-.2, .16, 1.3)), at(-2.5, -.2, 3.9).translation, at(-2.5, -.6, 3.9).translation, at(-2.5, -.6, 1.2).translation], .008, MATS["iron"]), cylinder(at(-2.5, -.6, .35), .16, .85, MATS["iron"], n=20)
    tube([M @ Vector((.62, -.40, 1.85)), M @ Vector((.62, -.42, .35))], .010, MATS["steel"]), lathe(M @ T((.62, -.42, .30)) @ RX(90), [(0, -.03), (.15, -.02), (.15, .02), (0, .03)], MATS["bronzebright"], 28)
    box(M @ T((-.36, -.24, 1.76)) @ RY(38), (-.02, -.03, -.30), (.02, .03, .34), MATS["enamelred"], .008)          # the wrench that stopped it
    A.corpse("sit_worker", 1.5, 2.72, 180, pool=.8), A.mark(S @ T((2.35, -.02, 1.4)), "w_notsleep", .8, 2) if False else None
    # iron stair to the roof hatch on the north side
    F = at(1.35, -.35, 0)
    for i in range(10):
        box(F, (-.45, i * .25, .27 * (i + 1) - .03), (.45, (i + 1) * .25 + .02, .27 * (i + 1)), MATS["ironplate"], .004)
    for s in (-.45, .45):
        tube([F @ Vector((s, 0, 0)), F @ Vector((s, 2.5, 2.7))], .03, MATS["iron"]), tube([F @ Vector((s, 0, .95)), F @ Vector((s, 2.5, 3.65))], .02, MATS["iron"]), tube([F @ Vector((s, 0, 0)), F @ Vector((s, 0, .95))], .02, MATS["iron"])
    box(at(1.35, -2.95, 2.7), (-.6, -.02, 0), (.6, .10, 1.85), MATS["ironplate"], .01), quad(at(1.35, -2.93, 0) @ T((-1.2, 0, 2.2)), .8, .28, "bwx_tower"), lamp("AREA", at(1.35, -2.6, 4.3).translation, 26, MOON, .8, aim=at(1.35, -.5, .8).translation)
    # nest of the man who kept the lights of the mast burning
    RL.mattress(-2.45, -2.0, 4, blanket="clothD"), put("wooden_crate_01", (-1.6, -2.6, 0, 10)), put("vintage_oil_lamp", (-1.6, -2.6, .48) if False else (-1.55, -2.55, .42)), L("POINT", -1.55, .85, -2.5, 30, (1, .58, .26), .05), put("russian_food_cans_01", (-2.0, -1.0, 0, 30)), put("metal_toolbox", (.2, 2.4, 0, 160)), put("small_oil_can_01", (-.2, .3, 0, 20)), put("wooden_ladder", at(-2.7, 1.9, 0, 80) @ RX(-8), s=1.0), papers(-1.4, -1.4, .003, 6, .4), debris(0, 0, 0, 110, 1.8, "bench", .014), A.trace(.9, 1.7, "drag1", .6, 40, length=1.4)
    wire([(2.9, 4.2, 2.9), (2.92, 1.4, 2.5), (2.9, 1.0, 0), (2.9, 3.4, -2.8)], .012), rack(at(2.45, .95, 0, -90) @ T((0, 0, 0)), 1.5, seed=2)
    L("POINT", .4, 3.4, .2, 10, MOON, .4), A.shaft((.9, 2.35, 2.9), (-.8, .3, -.8), .8, 1.3, (1, .8, .5), .03)


# ---------------------------------------------------------------- the roof: the mast, the whole city below
def room_tv_roof():
    BW.outdoor(), prints()
    plain("signred", (1, .10, .05), .4, emit=3.2), plain("steelgrey", (.13, .15, .14), .42, .3), plain("ledg", (.1, 1, .3), .4, emit=4), plain("leda", (1, .5, .05), .4, emit=4), plain("dialwhite", (.62, .60, .54), .4)
    x0, z0, x1, z1 = -7, -5, 7, 5
    I.floor(x0, z0, x1, z1, "asphalt")
    for s, n in (("N", 14), ("S", 14), ("W", 10), ("E", 10)):                # parapet with coping
        F = wall_frame(s, x0, z0, x1, z1)
        box(F, (-.2, 0, -9), (n + .2, .35, .85), MATS["limestone"]), box(F, (-.3, -.08, .85), (n + .3, .42, 1.0), MATS["limestone"], .02), I.moulding(F, 0, n, 0, ((.18, .04),), "limestone")
    # clock turret with the door we came through
    C = at(4.9, 3.3)
    box(C, (-1.6, -1.5, 0), (2.4, 2.0, 5.6), MATS["limestone"]), box(C, (-1.75, -1.65, 5.6), (2.5, 2.1, 5.85), MATS["limestone"], .02), I.door_metal(at(3.28, 3.0, 0, 90) @ T((0, -.03, 0)), .95, 2.05, "CLOCK"), K.caged_bulb(at(3.22, 3.0, 2.45, 90) @ RX(90), 20, True, WARM), L("SPOT", 3.0, 2.4, 3.0, 120, WARM, .06, (1.8, 0, 2.6), angle=120, blend=.8)
    # the mast on its concrete feet, three dishes of the relay on the ring; ladder; feeder cables
    BW.mast(at(-2.2, -1.3, .45), 22, 1.25, False), [(cylinder(at(-2.2, -1.3, z), .20, .34, MATS["beaconR"], n=14), L("POINT", -2.2, z, -.6, 260, RED, .3)) for z in (11.4, 26.4)]
    for s in (-1, 1):
        for t in (-1, 1):
            box(at(-2.2, -1.3), (s * 1.25 - .28, t * 1.25 - .28, 0), (s * 1.25 + .28, t * 1.25 + .28, .45), MATS["concgrey"], .03)
    # rotor head: post with a wheel and a compass plate with W / N / E (the arm is live)
    R = at(.95, -2.0)
    cylinder(R, .22, .10, MATS["concgrey"], n=24), cylinder(R, .055, 1.05, MATS["rustpaint"], n=18), cylinder(R @ T((0, 0, 1.05)), .30, .03, MATS["enamel"], n=40)
    for a, s in ((90, "W"), (0, "N"), (-90, "E")):
        text(R @ RZ(a) @ T((0, .21, 1.083)) @ RX(-90), s, .10, MATS["ink"], depth=.002)
    tube([R @ Vector((.05, 0, .5)), at(-.2, -1.6, .03).translation, at(-1.0, -1.3, .5).translation], .02, MATS["black"])
    # transmitter hut and generator with its fuel gauge; the radio desk under a tarpaulin roof
    H_ = at(-5.3, 3.3, 0)
    box(H_, (-1.5, -1.2, 0), (1.5, 1.4, 2.4), MATS["concgrey"], .02), box(H_, (-1.65, -1.35, 2.4), (1.65, 1.5, 2.52), MATS["ironplate"], .02), I.door_metal(H_ @ T((-.6, 1.2 + .22, 0)) @ RZ(180), .9, 2.0, "TX") if False else I.door_metal(H_ @ T((.5, -1.24, 0)), .9, 2.0, "TX") if False else None
    I.door_metal(at(-5.6, 2.05 - .17, 0, 180), .9, 2.0, "TX") if False else I.door_metal(at(-5.6, 1.86, 0, 180) @ RZ(180), .9, 2.0, "TX")
    put("portable_generator", (-3.0, 3.6, 0, 200), s=1.0), put("metal_jerrycan", (-2.3, 4.0, 0, 30)), A.drop("metal_jerrycan", -2.0, 3.3, 80, (88, 0)), L("POINT", -3.0, 1.0, 3.0, 22, (1, .5, .15), .05), tube([at(-3.3, 3.3, .2).translation, at(-1.6, 1.4, .02).translation, at(1.8, .4, .02).translation], .016, MATS["black"])
    Tb = at(2.9, -.2, 0, -96)
    box(Tb, (-.75, -.35, .70), (.75, .35, .74), MATS["bench"], .008), [box(Tb, (sx - .03, sy - .03, 0), (sx + .03, sy + .03, .70), MATS["bench"]) for sx in (-.68, .68) for sy in (-.28, .28)]
    put("vintage_radio_transceiver", Tb @ T((-.2, .05, .74)), s=1.3), put("vintage_oil_lamp", Tb @ T((.55, .1, .74))), L("POINT", 2.9, 1.15, .25, 30, WARM, .05), papers(2.9, -.35, .745, 3, .08), put("metal_stool_01", (2.1, -.25, 0, 0))
    # who waited here for a helicopter: painted letters, blankets, bucket of burnt flares
    text(at(1.0, 2.6, .004, 12) @ RX(-90), "HELP", 1.7, MATS["whitepaint"], depth=.001) if False else None
    for i, ch in enumerate("SOS"):
        text(at(-1.2 + i * 1.5, 2.2, .006) @ RX(-90), ch, 1.7, MATS["whitepaint"], depth=.001)
    A.corpse("curl_woman", 5.9, -3.9, 30, pool=.6), A.garment(5.2, -4.2, "linen", 10, .0, 2.0), A.luggage(4.6, -4.1, 40, 3), put("wooden_bucket_02", (3.6, -4.2, 0, 0), s=.8), A.shoe(6.2, -3.1, rot=0), A.shoe(6.4, -3.1, rot=4)
    put("exterior_aircon_unit", (-5.4, -3.8, 0, 20)), put("exterior_aircon_unit", (-6.2, -1.9, 0, 80)), kit.lamp("AREA", at(0, 2, 13).translation, 380, (.50, .66, 1), 9, aim=at(0, 0, 0).translation), flat(1.4, 1.0, .005, 3.0, 2.2, "puddle", 20), flat(-4.4, .3, .005, 2.4, 1.6, "puddle", 60), papers(1.6, -1.2, .006, 6, 1.0), debris(0, 0, 0, 140, 4, "concgrey", .02)
    BW.station_letters(at(0, -4.85, .6)) if hasattr(BW, "station_letters") else None
    for i, ch in enumerate("CHANNEL 6"):                                      # back of the great letters on their frame, facing the square (south)
        text(at(-4.2 + i * 1.05, 5.55, 2.0) , ch, 1.05, MATS["iron"], depth=.08) if False else None
    # the city below: roofs in the smoke, fires, the hospital's cross, the river with the broken bridge
    r = __import__("random").Random(11)
    for ring, (d, n) in enumerate(((22, 13), (38, 17), (58, 21))):
        for i in range(n):
            a = 2 * math.pi * i / n + ring * .2
            x, z = math.cos(a) * d + r.uniform(-3, 3), math.sin(a) * d * .9 + r.uniform(-3, 3)
            RL.block(x, z, r.uniform(8, 13), r.uniform(8, 12), r.uniform(6, 13) + ring * 1.0, r.uniform(-20, 20), .13, r.choice(("brickC", "limedark", "limedark")), y=-14, step=(2.0, 3.0))
    for x, z, e in ((-16, -26, 5200), (26, -14, 5200), (12, 34, 4200), (-34, 12, 4200)):
        L("POINT", x, -5, z, e, (1, .36, .10), 1.5), kit.flames(at(x, z, -8).translation, 3.0, 4.5, 6, 700)
    RC_ = at(24, -46, 4)
    box(RC_, (-7, 0, -18), (7, 8, 4), MATS["limedark"]), box(RC_, (-.5, -.2, .2), (.5, 0, 3.4), MATS["signred"]), box(RC_, (-1.6, -.2, 1.3), (1.6, 0, 2.3), MATS["signred"]), L("POINT", 24, 6, -44, 800, RED, 1)
    box(at(0, -120, -15), (-300, -60, 0), (300, 60, .2), MATS["night2" if "night2" in MATS else "black"])


# ---------------------------------------------------------------- cellar vault under the studio: the lift's pit and the hatch into the tunnel
def room_tv_b1():
    mats()
    K.road_materials() if hasattr(K, "road_materials") else None
    x0, z0, x1, z1, H = -5.2, -2.8, 5.2, 2.8, 3.1
    I.floor(x0, z0, x1, z1, "concgrey")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    BR = "brickC" if "brickC" in MATS else "hallplaster"
    kit.textured("brickC", "dark_brick_wall", 1.0, (.95, .88, .82)) if "brickC" not in MATS else None
    BR = "brickC"
    K.slab(N, 10.4, H, BR, None, 1.2, [(8.6, 1.1, 2.1, "metal", "HALL")], base="concbase"), K.slab(S, 10.4, H, BR, None, 1.2, base="concbase"), K.slab(E, 5.6, H, BR, None, base="concbase"), K.slab(W, 5.6, H, BR, None, 1.2, [(2.8, 1.3, 1.9, "open")], base="concbase")
    n = 14                                                                  # three groined bays: segmental barrel vaults on stone piers
    for b in range(3):
        cx = -3.45 + b * 3.45
        v = []
        for i in range(n + 1):
            a = math.pi * i / n
            for z in (-2.8, 2.8):
                v.append((1.73 * math.cos(a), z, 2.05 + 1.02 * math.sin(a)))
        kit.mesh("vault", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], at(cx, 0), MATS[BR])
    for x in (-1.72, 1.72):
        for z in (-2.45, 2.45):
            box(at(x, z), (-.26, -.40, 0), (.26, .40, 2.1), MATS["limestone" if "limestone" in MATS else "hallstone"], .03), box(at(x, z), (-.33, -.46, 1.95), (.33, .46, 2.12), MATS["limestone" if "limestone" in MATS else "hallstone"], .02)
    # hatch: ring of brick knocked through, ladder rungs, warm mains, cable tray to the tunnel
    F = W @ T((2.8, 0, 0))
    lathe(F @ T((0, -.03, .98)) @ RX(90), [(.86, 0), (1.06, 0), (1.06, .08), (.86, .08)], MATS["iron"], 40), text(F @ T((0, -.05, 2.25)), "TUNNEL  -  SIGNAL DEPT", .11, MATS["enamel"], depth=.004), lamp("AREA", F @ Vector((0, 1.6, 1.2)), 60, (.5, .85, .7), 1.2, aim=F @ Vector((0, -2.5, 0)))
    box(F @ T((-1.0, -.35, 0)) @ RZ(-25), (-.62, -.03, .05), (.62, .03, 1.85), MATS["rustgreen" if "rustgreen" in MATS else "rustpaint"], .01)
    # lift pit: guides, buffer springs, the pump and the button; platform is live
    Lf = at(3.7, 1.35)
    box(Lf, (-1.12, -.88, 0), (1.12, .88, .015), MATS["ironplate"])
    for sx in (-1.0, 1.0):
        for sy in (-.75, .75):
            box(Lf, (sx - .05, sy - .05, 0), (sx + .05, sy + .05, H), MATS["yellowline"], .006)
    box(at(3.7, 1.35, H - .02), (-1.0, -.75, 0), (1.0, .75, .04), MATS["black"]), L("SPOT", 3.7, 3.0, 1.35, 260, WHITE, .3, (3.6, 0, 1.2), angle=70, blend=.6), cylinder(Lf @ T((0, .2, 0)), .11, .5, MATS["steel"], n=20)
    for i, y in enumerate((2.35, 2.55, 2.75)):
        tube([at(-5.1, -2.62, y).translation, at(5.1, -2.62, y).translation], .045, MATS[("rust", "copper" if "copper" in MATS else "rust", "iron")[i]])
    # scenery from forty years of television: palm tree, cardboard moon, a giant tooth, Christmas
    Mo = at(-.6, 2.35, 0, 172) @ RX(-10)
    cylinder(Mo @ T((0, .06, .85)) @ RX(90), .80, .05, MATS["dialwhite"], n=48), [cylinder(Mo @ T((x, .005, z)) @ RX(90), r, .01, MATS["paintcream"], n=20) for x, z, r in ((-.3, 1.1, .14), (.25, .6, .2), (.1, 1.25, .08))]
    for k, (m, a) in enumerate((("skinwall", 6), ("bluesteel", 2), ("bluescreen", -3))):
        box(at(-3.7, 2.45 - k * .14, 0, 180 + a) @ RX(-8), (-1.0, -.02, 0), (1.0, .02, 1.9), MATS[m], .005)
    for x, z, y, a in ((.3, -2.15, 0, 8), (.95, -2.2, 0, -10), (.6, -2.2, .42, 20)):
        put("wooden_crate_01", (x, z, y, a))
    put("wooden_military_crate", (-.6, -2.1, 0, 3)), put("gothic_statue", (-1.0, 1.55, 0, 200), s=.8) if False else None, put("horse_statue_01", (.75, 2.2, 0, 160), s=1.8), box(at(4.7, -.9), (-.35, -.5, 0), (.35, .5, 1.25), MATS["bluemetal" if "bluemetal" in MATS else "bluesteel"], .01), rack(at(4.7, -1.75, 0, -90), 1.7, seed=3)
    A.corpse("prone_worker", 1.4, .5, 60, pool=1.2), A.trace(-.6, .4, "drag0", .8, 95, length=3.0), A.trace(-3.1, .1, "steps", .5, 90), A.corpse("sit_cop", -4.75, -1.9, 60, pool=.7), A.casings(-3.6, -1.2, 24, .4), flat(-2.4, .3, .004, 2.8, 1.8, "puddle"), flat(2.0, -.8, .004, 1.8, 1.2, "puddle", 40), debris(0, 0, 0, 160, 2.6, "brickC", .02), papers(1.0, -.9, .004, 6, .5), wire([(5.0, 2.9, -2.3), (1.6, 2.3, -2.4), (-1.6, 2.35, -2.4), (-5.1, 2.0, -.7)], .014), K.beacon(at(-5.0, 1.0, 2.35, 90) @ RX(90), 14)
    K.caged_bulb(at(0, -.3, 2.95) @ RX(180), 24, True, WARM), L("SPOT", 0, 2.85, -.3, 230, WARM, .06, (0, 0, -.2), angle=140, blend=.8), L("POINT", 3.2, 2.2, -1.8, 12, WARM, .1)


# ---------------------------------------------------------------- the manager's office
def room_chief():
    I.printed("citymap", "citymap.jpg", .7) if "citymap" not in MATS else None
    BASE["chief"]()
    prints()
    K_ = at(.25, -1.1)
    for i, x in enumerate((-.25, -.12, .02, .16)):                          # bottled water, none from the tap; one glass half full
        lathe(K_ @ T((x + rnd.uniform(-.02, .02), .22, .806)), [(0, 0), (.034, 0), (.034, .15), (.014, .19), (.014, .21)], MATS["pane"], 16), cylinder(K_ @ T((x, .22, .81)), .0, .0, MATS["water"]) if False else None
    lathe(K_ @ T((.18, -.12, .806)), [(0, .003), (.028, .003), (.035, .11), (.033, .11), (.026, .008), (0, .008)], MATS["shard"], 18)
    box(at(-3.0, 1.95), (-.42, -.28, 0), (.42, .28, .55), MATS["mahogany"], .01), K.screen(at(-3.0, 1.95, .55, 60), "bwx_standby", .46, .35, 26, (.55, .72, 1))
    F = wall_frame("S", -3.7, -2.9, 3.7, 2.9)
    A.picture(wall_frame("N", -3.7, -2.9, 3.7, 2.9) @ T((3.0, -.03, 2.55)), "bwx_star", .01, 0, 0) if False else A.picture(F @ T((2.0, -.04, 1.75)), "bwx_star", .55, 2, 0)


BASE = dict(chief=I.ROOMS["chief"], police=I.ROOMS["police"])

# ---------------------------------------------------------------- registration
LOOK = dict(target=.16, fog=.010, sat=1.0, black=.012, warm=1.1)
reg("whall", "西侧走廊", room_whall, [((1.15, 2.55, 6.3), (-.5, .95, -2.0), 27), ((-1.15, 2.6, -5.9), (.6, .8, 2.6), 27), ((-1.2, 1.05, .75), (.9, 1.25, -4.6), 26)], [[-1.5, -7, 1.5, 7]],
    [("police", 1.4, .5, -90, 1.7), ("squad", -1.4, -4.0, 90, 1.1), ("pupper", 0, -6.8, 0, 1.6)], [(.95, -1.75, .6, "木箱上"), (-1.18, 1.55, 1.4, "文件柜上")], [(-1.3, -.7, "历任主播的照片，有一张被翻了过去"), (1.2, -2.95, "坐在墙边的人，旁边三只空水杯"), (-.85, 5.3, "服装间的衣架")], [(.2, 3.6), (-.3, -5.2)], ["大厅卷帘（1.72×2.35）"], weather=dict(dust=.35, grime=.55, fade=.15), look=LOOK)
reg("ehall", "东侧走廊", room_ehall, [((1.15, 2.6, 6.3), (-.5, .9, -2.0), 27), ((-1.1, 2.6, -6.0), (.6, .8, 2.4), 27), ((-1.2, 1.2, -1.2), (1.2, 1.35, -3.9), 24)], [[-1.5, -7, 1.5, 7]],
    [("police", -1.4, .5, 90, 1.5), ("tv_stud", 1.4, -3.0, -90, 1.9), ("eupper", 0, -6.8, 0, 1.6), ("tv_b1", 0, 6.85, 180, 1.1)], [(-1.05, -4.6, 1.05, "器材箱上"), (1.0, 2.0, .45, "候场座椅上")], [(1.3, -3.0, "演播厅的门，直播灯还亮着"), (-.45, .9, "防暴警察和裂开的盾牌"), (-1.3, 2.7, "值播表：第四条被红笔划掉")], [(.2, 2.6), (-.2, -4.8)], [], weather=dict(dust=.35, grime=.55, fade=.15), look=LOOK)
reg("squad", "新闻部", room_squad, [((5.6, 2.75, 3.4), (-2.2, .55, -1.0), 24), ((-5.6, 2.75, 3.3), (2.2, .6, -1.6), 24), ((-5.6, 2.6, -3.5), (3.6, .6, .6), 24), ((1.5, 1.5, -3.6), (5.6, 1.1, -1.4), 24)], [[-6.2, -4.2, 6.2, 4]],
    [("whall", 6.1, 2.4, -90, 1.3), ("tv_arch", -6.1, -1.6, 90, 1.0)], [(4.2, -2.7, .8, "莉迪亚的桌上"), (-1.6, -1.0, .8, "编辑桌上"), (-5.75, 3.2, .9, "铁架上")], [(6.0, -.9, "莉迪亚的外套（钥匙）"), (-6.1, .7, "九月天气记录板"), (5.7, 3.35, "冰箱：她的酸奶还在"), (0, -4.0, "监视器墙：请稍候"), (-4.0, 3.9, "节目表")], [(-4.6, 2.2), (2.6, -.4)], ["外套口袋里的钥匙"], weather=dict(dust=.35, grime=.5, fade=.15), look=LOOK)
reg("tv_arch", "录像带资料库", room_tv_arch, [((3.75, 2.7, .1), (-1.6, .7, 2.0), 23), ((-3.6, 2.75, 3.1), (1.8, .5, .2), 23), ((3.6, 2.7, -2.9), (-2.4, .5, -1.6), 24), ((-3.4, 2.6, -.9), (.6, .5, -1.9), 23)], [[-4.2, -3.6, 4.2, 3.6]],
    [("squad", 4.1, 1.6, -90, 1.0)], [(3.6, -.4, .9, "推车上"), (.9, -2.4, .3, "过道里的纸箱")], [(2.8, 2.9, "六盒天气预报：九月二十四日，晴"), (1.55, 1.0, "被推倒的架子，散了一地的带子"), (-3.45, 2.7, "躲在这里的资料员")], [(-3.2, -1.9)], ["六盒带子（可单独拿起）"], weather=dict(dust=.45, grime=.45, fade=.15), look=LOOK)
reg("tv_stud", "演播厅", room_tv_stud, [((6.55, 4.55, 2.3), (-1.8, .2, -.5), 24), ((-1.9, 1.9, 4.0), (.7, .85, -1.3), 28), ((-6.5, 2.9, 1.5), (-1.6, .6, -2.0), 23), ((2.6, 2.2, 4.4), (5.9, .8, -1.2), 24), ((6.5, 3.9, -4.9), (-1.6, .5, -.9), 25), ((-6.5, 3.6, 4.9), (.8, .3, .8), 24), ((-.4, 2.5, 5.2), (5.4, .5, 3.1), 25)], [[-7, -5.5, 7, 5.5]],
    [("ehall", -6.9, -.5, 90, 1.9), ("tv_ctrl", 5.2, -5.4, 0, 1.0)], [(-4.6, -2.2, .95, "假厨房的台面上"), (4.15, -.9, 1.08, "天气播报台上")], [(1.9, 4.75, "灯光总控台：三区开关"), (-.35, .0, "主播台上的话筒"), (4.9, 4.55, "布景升降台"), (.35, 0, "半杯水，没人喝完"), (3.0, -5.3, "二楼导播室的窗")], [(-1.0, 3.4), (-4.4, -3.4), (4.6, 2.0)],
    ["灯光总控台面板（1.9, 4.75，高 0.78）", "三处喇叭（-6.6,-1.0）（6.6,-1.9）（-6.6,3.4），高 3.0", "三台演播摄像机已画在图里，当掩体，不推动：（1.45,2.55）（-2.75,1.75）（3.15,1.75）", "升降台平台（中心 4.9, 4.55，2.0×1.5）", "监视器实时画面"], weather=dict(dust=.25, grime=.45, fade=.10), look=dict(target=.16, fog=.014, sat=1.05, black=.012, warm=1.0))
reg("tv_ctrl", "导播室", room_tv_ctrl, [((3.8, 2.3, 2.2), (-1.6, .8, -.7), 23), ((-3.8, 2.35, -2.2), (1.6, .85, 1.5), 23), ((.9, 1.75, -1.0), (-4.1, 1.2, -.9), 26)], [[-4.2, -2.6, 4.2, 2.6]],
    [("tv_stud", 4.1, -1.4, -90, 1.0)], [(-1.9, 1.4, .9, "调音台左端"), (-.6, -2.1, .75, "监视器下的长桌")], [(-4.1, -.95, "接线盘：三排插孔"), (4.0, .6, "录像机"), (.3, 2.5, "窗下是空的演播厅"), (-4.1, -1.9, "接线卡"), (-.6, .6, "戴着耳机的导播")], [], ["三根带号码的插头", "录像机带仓", "监视器画面"], weather=dict(dust=.25, grime=.4, fade=.1), look=dict(target=.15, fog=.006, sat=1.05, black=.012, warm=1.0))
reg("eupper", "东侧二楼走廊", room_eupper, [((6.6, 2.7, -.95), (-1.8, .6, .15), 27), ((-6.6, 2.7, -.9), (1.8, .6, .15), 27), ((-1.2, 1.3, -1.05), (5.4, 1.0, .1), 26)], [[-7, -1.3, 7, 1.3]],
    [("police", -6.9, 0, 90, 1.1), ("ehall", 3.4, 1.2, 180, 1.5), ("chief", 6.9, 0, -90, 1.2)], [(1.2, 1.0, .5, "长椅上"), (-5.3, -.98, 1.45, "文件柜上")], [(3.6, -1.1, "奖杯柜，玻璃碎了"), (-1.6, 1.2, "铜牌：本台由克洛诺斯赞助"), (-2.55, -1.0, "半满的饮水机")], [(-3.6, .2), (2.6, .1)], [], weather=dict(dust=.35, grime=.5, fade=.2), look=LOOK)
reg("pupper", "西侧二楼走廊", room_pupper, [((6.6, 2.7, .95), (-1.8, .6, -.15), 27), ((-6.5, 2.7, .95), (1.8, .6, -.15), 27)], [[-7, -1.3, 7, 1.3]],
    [("skywalk", -6.9, 0, 90, 1.6), ("pbreak", -3.0, -1.2, 0, 1.0), ("police", 6.9, 0, -90, 1.1), ("whall", 3.4, 1.2, 180, 1.5)], [(4.0, .9, .6, "木箱上")], [(3.4, 1.2, "从这一侧闩住的折叠铁门"), (-6.8, 0, "通往商场连廊的玻璃门"), (5.6, .55, "空轮椅"), (-3.0, -1.2, "化妆间")], [(-1.0, .2), (4.8, -.2)], ["楼梯口的折叠铁门（1.7×2.4）"], weather=dict(dust=.4, grime=.55, fade=.2), look=LOOK)
reg("pbreak", "化妆间（存档）", room_pbreak, [((2.95, 2.35, 1.6), (-1.4, .75, -1.1), 23), ((-2.9, 2.35, -.9), (1.3, .65, 1.2), 23)], [[-3.2, -2.5, 3.2, 2.5]],
    [("pupper", -1.4, 2.4, 180, 1.0)], [(-.7, -2.2, .85, "化妆台上"), (-2.75, .15, .6, "沙发边小桌"), (2.75, .55, .6, "木箱上")], [(.75, -2.2, "磁带录音机（存档）"), (-.65, -2.4, "还亮着的化妆镜"), (1.9, 2.1, "戏服架"), (-2.5, 1.3, "有人睡过的沙发")], [], [], weather=dict(dust=.2, grime=.3, fade=.1), look=dict(target=.18, fog=.004, sat=1.05, black=.012, warm=1.3))
reg("clockroom", "钟室", room_clockroom, [((2.7, 3.5, -2.6), (-.7, .8, 1.2), 23), ((-2.7, 3.2, 2.6), (1.0, 1.0, -1.0), 23), ((.2, 3.3, -2.7), (-1.9, .4, 2.0), 23)], [[-3, -3, 3, 1.9], [-.9, 1.9, 3, 3]],
    [("police", 2.0, 2.9, 180, 1.0), ("tv_roof", 1.35, -.2, 0, 1.0)], [(-1.55, -2.6, .5, "木箱上"), (.2, 2.4, .3, "工具箱旁")], [(-.9, 1.0, "大钟的机芯，齿轮里卡着一把红扳手"), (-.9, 2.8, "从背面看的钟面：四点十七分"), (-2.45, -2.0, "守塔人的床铺"), (1.35, -2.0, "通屋顶的铁梯")], [], [], weather=dict(dust=.5, grime=.55, fade=.15), look=dict(target=.16, fog=.016, sat=1.0, black=.012, warm=1.15))
reg("tv_roof", "屋顶信号塔", room_tv_roof, [((6.4, 4.4, .6), (-2.2, .6, -.9), 24), ((-6.2, 3.8, -4.2), (2.8, .6, 1.4), 24), ((1.9, .75, 3.6), (-1.6, 3.6, -1.6), 22), ((1.6, 2.6, 4.4), (1.2, .5, -3.4), 26)], [[-6.8, -4.9, 6.8, 1.2], [-3.7, 1.2, 3.2, 4.9]],
    [("clockroom", 3.1, 3.0, 90, 1.0)], [(2.9, -.4, .8, "电台桌上"), (3.6, -4.2, .5, "装烟火筒的桶边")], [(.95, -2.0, "天线转盘：西、北、东"), (2.9, -.2, "电台"), (-3.0, 3.6, "快没油的发电机"), (.3, 2.2, "地上刷的 SOS"), (5.9, -3.9, "等直升机的人，鞋放得整整齐齐"), (0, -4.9, "下面的城市：医院的红十字、断桥")], [], ["天线转盘的指针", "发电机油表灯"], weather=dict(dust=.05, grime=.6, fade=.15), look=dict(target=.18, fog=.004, sat=.85, black=.012, warm=1.15))
reg("tv_b1", "地下室检修口", room_tv_b1, [((4.75, 2.3, -2.2), (-2.0, .6, .8), 23), ((-4.7, 2.0, 2.2), (2.2, .7, -.6), 23), ((-1.2, 1.3, -1.6), (3.9, .9, 1.4), 25)], [[-5.1, -2.05, 5.1, 2.6], [.2, -2.3, 5.1, -2.05], [2.8, -2.75, 4.0, -2.3]],
    [("ehall", 3.4, -2.7, 0, 1.1), ("tunnel", -5.1, 0, 90, 1.3)], [(-.6, -2.1, .6, "道具箱上"), (.95, -2.2, .5, "木箱上")], [(3.7, 1.35, "布景升降台的底坑"), (-5.0, 0, "通往地铁隧道的检修口"), (-.6, 2.3, "纸板月亮：四十年的旧布景")], [(-1.2, .8)], ["升降台平台（中心 3.7, 1.35）"], weather=dict(dust=.2, grime=.8, fade=.1), look=dict(target=.15, fog=.014, sat=.95, black=.012, warm=1.05))
I.ROOMS["chief"] = room_chief
BW.keep("chief", "台长办公室", [("eupper", -3.6, 1.4, 90, 1.0)], [(3.25, -1.6, .8, "高柜里"), (.9, 1.35, .5, "茶几上")], [(.25, -1.1, "台长的书桌：备忘、四瓶瓶装水、半杯水"), (.8, -.8, "上锁的抽屉（塔楼钥匙）"), (-3.0, 1.95, "还开着的电视"), (-1.9, -1.35, "没走成的保安")], [(1.6, .4)], ["抽屉"], py="rooms_side.py + rooms_bw_tv.py")
BW.keep("police", "老海关大厅", [("tramhill", 0, 6.8, 180, 2.4), ("whall", -5.65, .5, 90, 1.7), ("ehall", 5.65, .5, -90, 1.5), ("eupper", 8.3, 1.5, -90, 1.1), ("pupper", -8.3, 1.5, 90, 1.1), ("clockroom", 7.3, -6.65, 0, 1.1)], [(-4.3, 4.3, 1.15, "前台上"), (3.6, -2.6, .95, "轮船模型柜旁"), (8.1, 2.95, 4.2, "东回廊的行李箱旁")],
        [(-3.95, 4.05, "前台交接本：密码是大钟停的那一刻"), (0, -6.9, "停在四点十七分的大钟"), (-1.95, 4.05, "还在滚动的提词器"), (0, 2.2, "海关的大天平"), (-5.8, 1.7, "卷帘门的密码盘"), (3.6, 5.2, "被收留的一家人的床铺")], [(2.2, 4.4), (-2.4, -.8)], ["卷帘", "提词器文字"], js="Math.abs(x)>6?4.2:(z<-5.4&&Math.abs(x)>2)?2.1+(Math.abs(x)-2)/4*2.1:(Math.abs(x)<=2&&z<-4.6)?2.1:(Math.abs(x)<=2&&z<=-1.6)?(-1.6-z)/3*2.1:0", py="rooms_lower.py + rooms_bw_tv.py")
