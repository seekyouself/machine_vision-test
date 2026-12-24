"""Upper floor of the Kronos laboratory: airlock, central well, canteen, Klein's rooms, control, suit room, cold store, tank hall, negative-pressure laboratory.
Zones follow the entry order of a suit laboratory as printed in the CDC/NIH book "Biosafety in Microbiological and Biomedical Laboratories": changing, positive-pressure suit, chemical shower, laboratory,
the air going inwards at each door. No drawing of a real building was used. Plan picture: design/黑水市/病毒实验室平面.png. The floor below is in rooms_lab_low.py."""
import math

import aftermath as A
import interiors as I
import kit
import labkit as LK
import rooms_bw_city as BW
import rooms_lab_a as LA
import sets as K
from interiors import RX, RY, at, flat, lathe, papers, put, quad, tube, wall_frame
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, new_mat, plain, rnd, text
from mathutils import Matrix, Vector
from rooms_bw_city import L, RED, WARM, art, font, reg
from rooms_lab_a import V, clad, ftext, gate

WHITE, TEAL = (.86, .95, 1), (.25, .9, .85)
WEAR = dict(dust=.08, grime=.22, fade=.0, tune=LA.TUNE)
LOOK = dict(target=.15, fog=.006, sat=.95, black=.010)


# ---------------------------------------------------------------- paper and screens
def rows(*r, line=None):
    def go(im, d):
        for x, y, s, f, z, c, *an in r:
            d.multiline_text((x, y), s, font=font(f, z), fill=c, anchor=an[0] if an else "mm", align="left" if an else "center", spacing=int(z * .35))
        if line:
            line(im, d)
    return go


def river(im, d, ink="#0b3a3c", red="#d8321e", bg=None, seconds=False):
    """Level against the hour, 18:00 to 24:00; the first peak stands one sixth of the way from 22 to 23."""
    w, h = im.size
    x0, x1, y0, y1 = w * .09, w * .95, h * .80, h * .26
    X = lambda t: x0 + (x1 - x0) * (t - 18) / 6
    for i in range(7):
        d.line((X(18 + i), y0, X(18 + i), y1), fill=ink + "55" if im.mode == "RGBA" else ink, width=1), d.text((X(18 + i), y0 + h * .05), f"{18 + i}", font=font("sans", int(h * .055)), fill=ink, anchor="mm")
        for k in range(1, 6):
            if i < 6:
                d.line((X(18 + i + k / 6), y0, X(18 + i + k / 6), y0 - h * .015), fill=ink, width=2)
    p = []
    for k in range(361):
        t = 18 + k / 60
        v = .05 + .012 * math.sin(k * .9) + .010 * math.sin(k * 2.3)
        v += .62 * math.exp(-((t - 22.1667) / .10) ** 2) + (.90 * (1 - math.exp(-(t - 22.75) / .30)) if t > 22.75 else 0)
        p.append((X(t), y0 + (y1 - y0) * min(v, 1.02)))
    d.line(p, fill=red, width=max(3, w // 250), joint="curve")
    return X, y0, y1


def prints():
    G, W, R_, Y = "#7fe9dc", "#e8fbf8", "#ff5a42", "#ffc24a"
    def scr(name, size, *r, line=None, e=2.2):
        art(name, rows(*r, line=line), size, "#04100f", rough=.12, emit=e, dirt=0)
    scr("l_river", (1200, 620), (60, 60, "OUTFALL 3     RIVER READING", "sans", 50, G, "lm"), (60, 115, "27 SEP 1998", "type", 34, G, "lm"), (1140, 62, "ALARM  23:12", "sans", 58, R_, "rm"), (600, 590, "INTAKE GATE:  OPEN        CALL WATERWORKS  Y / N", "type", 30, Y), line=lambda im, d: river(im, d, "#2f8f88", "#ff5a42") and None)
    scr("l_evac", (700, 900), (350, 60, "EVACUATION LIST", "sans", 54, W), (350, 115, "RAIL CAR   05:40", "type", 34, G), (50, 460, "HALE, M.      SEAT 1\nBOARD         SEAT 2\nBOARD         SEAT 3\nDATA CASES    SEAT 4-9\nK-0 STOCK     SEAT 10\n\nKLEIN, A.     NO\nLAB STAFF 72  NO", "type", 40, G, "lm"),
        (350, 790, "KANE     CLEAN-UP TEAM", "sans", 40, W), (350, 845, "NOT TO BE COLLECTED", "sans", 40, R_), line=lambda im, d: d.rectangle((30, 755, 670, 880), outline=R_, width=5))
    for i, t in enumerate(("SHAFT", "TANK HALL", "SUITS", "COLD STORE", "LOBBY", "TANK 2")):
        def cam(im, d, i=i, t=t):
            import random
            r = random.Random(i + 40)
            w, h = im.size
            d.polygon([(0, h), (w * .28, h * .46), (w * .72, h * .46), (w, h)], fill="#23413f"), d.polygon([(0, 0), (w * .28, h * .16), (w * .28, h * .46), (0, h)], fill="#16302e"), d.polygon([(w, 0), (w * .72, h * .16), (w * .72, h * .46), (w, h)], fill="#132927"), d.rectangle((w * .28, h * .16, w * .72, h * .46), fill="#1c3a37")
            for k in range(5):
                x, y = r.uniform(.1, .9) * w, r.uniform(.5, .85) * h
                d.rectangle((x, y - r.uniform(20, 70), x + r.uniform(20, 70), y), fill="#0c1c1b")
            if i in (1, 3):
                x = w * r.uniform(.4, .6)
                d.ellipse((x - 9, h * .40, x + 9, h * .47), fill="#040b0a"), d.polygon([(x - 20, h * .75), (x - 16, h * .48), (x + 16, h * .48), (x + 20, h * .75)], fill="#040b0a")
            for y in range(0, h, 4):
                d.line((0, y, w, y), fill="#071413")
            d.text((14, 12), f"{i + 1:02d}  {t}", font=font("sans", 26), fill=W), d.text((w - 14, h - 34), "28 SEP 98  05:12", font=font("type", 20), fill=W, anchor="ra")
        art(f"l_cam{i}", cam, (480, 320), "#0a1a19", rough=.15, emit=1.6, dirt=0)
    scr("l_press", (900, 420), (450, 60, "AIR PRESSURE   Pa", "sans", 52, W), (180, 180, "CORRIDOR", "sans", 38, G), (450, 180, "ANTEROOM", "sans", 38, G), (720, 180, "CHAMBER", "sans", 38, G), (180, 280, "- - -", "type", 90, Y), (450, 280, "- - -", "type", 90, Y), (720, 280, "- - -", "type", 90, Y), (450, 380, "INNER DOOR LOCKED", "sans", 36, R_))
    scr("l_anal", (640, 460), (320, 60, "K-SERIES ANALYSER", "sans", 44, W), (320, 200, "INSERT ORIGINAL STOCK", "sans", 42, Y), (320, 290, "verifier on file:\nWALKER, E.  /  410", "type", 34, G), (320, 410, "GOLD CARD WILL BE ISSUED", "sans", 32, G))
    scr("l_rack", (640, 420), (320, 55, "STOCK  K", "sans", 50, W), (320, 200, "9/20    9/28    9/29", "sans", 58, G), (320, 320, "all batches after the accident\nof the 27th are diluted", "type", 32, Y))
    scr("l_login", (640, 460), (320, 70, "KRONOS   RESEARCH", "sans", 46, W), (320, 200, "KLEIN, ARTHUR", "type", 50, G), (320, 290, "PASSWORD:  _ _ _ _", "type", 48, Y), (320, 400, "FOUR DIGITS", "sans", 30, G))
    scr("l_suitair", (640, 420), (320, 60, "SUIT AIR", "sans", 54, W), (320, 200, "LINE 1  2  3  4    OK\nLINE 5  IN USE\nLINE 6  IN USE", "type", 40, G), (320, 360, "2 PEOPLE STILL INSIDE", "sans", 40, R_))
    scr("l_lamps", (420, 420), (210, 70, "SECTION", "sans", 48, W), (210, 210, "LAMP\nON = SLEEP", "sans", 54, G), (210, 350, "neighbours change too", "type", 28, Y), e=1.6)
    def outfall(im, d):
        X, y0, y1 = river(im, d, "#4a5a60", "#23304a")
        x, w, h = X(22.1667), *im.size
        for k in range(4):
            d.ellipse((x - 62 - k * 3, y1 + 40 - k * 5, x + 62 + k * 4, y1 + 200 + k * 4), outline="#c81e14", width=7)
        d.text((60, 46), "OUTFALL 3    27 SEPTEMBER 1998", font=font("sans", 44), fill="#23304a", anchor="lm"), d.text((60, 96), "peak 1:   " , font=font("type", 34), fill="#23304a", anchor="lm"), d.ellipse((240, 76, 400, 118), fill="#5a6a80")
        d.text((60, 150), "THIS HOUR. THE PASSWORD.", font=font("type", 44), fill="#c81e14", anchor="lm"), d.text((60, 200), "so I see it every time.", font=font("type", 36), fill="#c81e14", anchor="lm")
        for y in range(8, h, 26):
            d.ellipse((8, y, 18, y + 10), fill="#c8c6bc"), d.ellipse((w - 18, y, w - 8, y + 10), fill="#c8c6bc")
    art("l_outfall", outfall, (1300, 720), "#eef0e6", rough=.8)
    art("l_welcome", rows((350, 70, "WELCOME TO KRONOS", "sans", 48, "#0f4a4c"), (350, 145, "AIRLOCK", "sans", 40, "#0f4a4c"), (350, 400, "1   CLOSE\n2   SHOWER\n3   DRAIN\n4   OPEN", "sans", 70, "#16302e"), (350, 680, "Miss one and the door will not know you.", "sans", 30, "#444"), (350, 800, "If a colleague could not finish the shower,\nplease do not open for them.", "sans", 30, "#8c1712")), (700, 900), "#eef3f0", rough=.45, dirt=.05)
    for i, t in enumerate(("CLOSE", "SHOWER", "DRAIN", "OPEN")):
        art(f"l_b{i}", rows((200, 50, t, "sans", 62, "#0d1c1d")), (400, 100), "#dfe8e6", rough=.4, dirt=.05)
    art("l_book", rows((500, 60, "CANTEEN   -   YOUR OPINION", "sans", 46, "#0f4a4c"), (60, 210, "The coffee is bad.\n        We changed the beans.", "type", 36, "#222", "lm"), (60, 380, "Why does Dr. Klein bring his own water?\n        Personal habit.", "type", 36, "#222", "lm"), (60, 560, "Why does everybody bring\ntheir own water now?", "type", 36, "#222", "lm")), (1000, 700), "#f1eee2", rough=.8)
    art("l_409", rows((250, 90, "409", "sans", 170, "#8c1712"), (250, 220, "SHAW, L.", "type", 46, "#222"), (250, 290, "NEWSPAPER", "type", 34, "#222"), (250, 370, "effects on table 2", "type", 30, "#444")), (500, 420), "#eef0ea", rough=.5)
    art("l_pass", rows((250, 60, "PRESS", "sans", 84, "#f3ead0"), (330, 180, "LYDIA SHAW\nBLACKWATER POST", "sans", 32, "#1b1b1b")), (500, 300), "#b98a2e", rough=.4)
    art("l_neg", rows((350, 70, "AIR GOES IN, NEVER OUT", "sans", 46, "#0f4a4c"), (350, 250, "corridor  >  anteroom  >  chamber", "type", 32, "#222"), (350, 360, "every door:  25 lower", "type", 40, "#222"), (350, 460, "the corridor starts at 25", "type", 40, "#8c1712")), (700, 560), "#eef3f0", rough=.5)
    art("l_fax", rows((60, 70, "HEAD OFFICE                 28 SEP 98", "type", 28, "#222", "lm"), (60, 190, "23:12  over the limit.\n       shall we tell the waterworks?", "type", 30, "#222", "lm"), (60, 330, "23:31  DO NOT TELL.\n       data of this size cannot be\n       had twice.  watch 72 hours.", "type", 30, "#8c1712", "lm"), (60, 520, "23:33  can the families leave first?", "type", 30, "#222", "lm"), (60, 620, "23:58  WHICH FAMILIES?", "type", 30, "#8c1712", "lm")), (700, 760), "#f2f0e8", rough=.8)
    for k, s, c in (("l_suits", "SUIT ROOM", "#0f4a4c"), ("l_shower", "CHEMICAL SHOWER   7 MINUTES", "#caa21c"), ("l_bsl", "HIGH CONTAINMENT", "#8c1712"), ("l_cham", "CHAMBER   -75", "#8c1712"), ("l_ante", "ANTEROOM   -50", "#caa21c"), ("l_ctl", "CONTROL", "#0f4a4c"), ("l_tankh", "TANK HALL", "#0f4a4c")):
        art(k, rows((600, 80, s, "sans", 84, "#f4f8f6" if c != "#caa21c" else "#141210")), (1200, 160), c, rough=.35, dirt=.05)
    for k in ("A", "B", "C", "D"):
        art(f"l_sec{k}", rows((150, 150, k, "sans", 250, "#dff6f2")), (300, 300), "#0f4a4c", rough=.35, dirt=.05)
    art("l_photo", _valley, (1800, 900), "#87a0a8", rough=.3, emit=1.3, dirt=0)


def _valley(im, d):
    """Backlit picture on the canteen wall: the river before the factory."""
    from PIL import Image, ImageDraw, ImageFilter
    import random
    r = random.Random(8)
    w, h = im.size
    for y in range(h):
        t = y / h
        d.line((0, y, w, y), fill=(int(196 - 50 * t), int(206 - 20 * t), int(196 - 10 * t)))
    for k, (y, c) in enumerate(((.34, (128, 150, 146)), (.44, (92, 122, 112)), (.54, (58, 92, 76)), (.62, (34, 62, 48)))):
        p, v = [(0, h)], 0
        for x in range(0, w + 1, 6):
            v = v * .98 + r.uniform(-1, 1) * (3 + k)
            p.append((x, y * h + v * 3 + 40 * math.sin(x * .004 + k * 1.7) + (r.uniform(-16, 0) if k > 1 else 0)))
        d.polygon(p + [(w, h)], fill=c)
    d.polygon([(w * .40, h * .62), (w * .46, h * .62), (w * .60, h * .74), (w * .95, h), (w * .05, h), (w * .36, h * .76)], fill=(156, 176, 172))
    for i in range(500):
        y = r.uniform(.66, 1) * h
        x = w * .48 + r.gauss(0, .16) * w * (y / h - .5) * 2
        d.line((x, y, x + r.uniform(20, 120), y), fill=r.choice(((190, 206, 200), (120, 146, 144), (98, 126, 122))), width=2)
    for i in range(420):
        s = r.choice((-1, 1))
        x, y = w * .5 + s * w * r.uniform(.14, .52), h * r.uniform(.66, 1.02)
        z = 40 + 150 * (y / h - .6)
        for q in range(7):
            d.polygon([(x - z * .28 * (1 - q / 8), y - z * q * .15), (x + z * .28 * (1 - q / 8), y - z * q * .15), (x, y - z * (q * .15 + .34))], fill=(18 + q * 3, 40 + q * 4, 30 + q * 3))
    im.paste(im.filter(ImageFilter.GaussianBlur(1.2)))


# ---------------------------------------------------------------- parts
def mats():
    LA.materials(), LA.extra(), LA.cold_materials(), LA.prints(), BW.side_mats(), prints()
    plain("suitw", (.62, .63, .58), .46, coat=.25), plain("suity", (.62, .44, .06), .42, coat=.3), plain("hosered", (.42, .035, .02), .40, coat=.3), plain("epoxy", (.020, .024, .026), .16, coat=.6), plain("lbasin", (.07, .16, .17), .2), plain("bottlecap", (.03, .16, .42), .4), plain("gold", (.80, .52, .12), .25, 1.0)
    if "bottlew" not in MATS:
        m, n = new_mat("glass_bottlew")
        MATS["bottlew"] = m
        n.surface(n.new("ShaderNodeMixShader", {0: .30, 1: n.new("ShaderNodeBsdfTransparent", {"Color": (.80, .92, .97, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfGlossy", {"Roughness": .08, "Color": (.55, .75, .85, 1)}).outputs[0]}))


def room(x0, z0, x1, z1, H, gaps, floor="lfloor", lit=.8, bay=2.4, e=80, dado=.95, line="lline", seams=True):
    """Shell of white enamel panels over a rubber bumper; returns the four wall frames N S W E."""
    LK.floor(x0, z0, x1, z1, floor)
    F = [wall_frame(s, x0, z0, x1, z1) for s in "NSWE"]
    for s, f in zip("NSWE", F):
        n = x1 - x0 if s in "NS" else z1 - z0
        g = gaps.get(s, [])
        LK.wall(f, n, H, [q[:4] for q in g if len(q) > 3 and q[3] == "glass"] + [(q[0], q[1], q[2], "open") for q in g if len(q) > 3 and q[3] == "void"] + [(q[0] - .95, 1.9, 2.62, "hole") for q in g if len(q) == 3] if False else [q for q in g if q[3] == "glass"], dado=dado, line=line, lit=lit, energy=22)
        xs = sorted((q[0], q[0] + q[1]) for q in g if q[3] == "glass")
        t = .0
        for a, b in xs + [(n, n)]:                                             # stainless crash rail with rubber caps
            if a - t > .4:
                box(f, (t + .05, -.075, .56), (a - .05, -.045, .70), MATS["lsteel"], .012), box(f, (t + .05, -.05, .60), (a - .05, -.0, .66), MATS["lrubber"])
            t = b
    LK.ceiling(x0, z0, x1, z1, H, bay=bay, lit=lit, energy=e)
    return F


def door(F, x, col="lline", label=None, sub=None, leaf="lsteel", glow=0):
    """Powered steel door standing proud of the wall panels, on frame F at x."""
    M = F @ T((x, -.30, 0))
    box(M, (-1.02, .10, 0), (1.02, .32, 2.68), MATS["lwhite"], .02)
    return gate(M, col=col, label=label, sub=sub, leaf=leaf, glow=glow)


def sign(M, name, w):
    a = MATS[f"bwx_{name}"]
    im = next(q.image for q in a.node_tree.nodes if q.type == "TEX_IMAGE")
    h = w * im.size[1] / im.size[0]
    box(M, (-w / 2 - .012, -.018, -h / 2 - .012), (w / 2 + .012, 0, h / 2 + .012), MATS["lsteel"], .004), quad(M @ T((0, -.021, 0)), w, h, f"bwx_{name}")
    return h


def screen(M, name, w, e=5, col=TEAL):
    a = MATS[f"bwx_{name}"]
    im = next(q.image for q in a.node_tree.nodes if q.type == "TEX_IMAGE")
    h = w * im.size[1] / im.size[0]
    box(M, (-w / 2 - .03, -.03, -h / 2 - .03), (w / 2 + .03, .05, h / 2 + .03), MATS["ldark"], .012), quad(M @ T((0, -.034, 0)), w, h, f"bwx_{name}")
    if e:
        lamp("AREA", M @ Vector((0, -.12, 0)), e, col, w * .7, aim=M @ Vector((0, -2, -.5)))


def crt(M, name):
    """Bulky data terminal of the time with keyboard; M on the table top."""
    box(M, (-.21, -.06, .05), (.21, .10, .40), MATS["lgrey"], .02), box(M, (-.16, .08, .08), (.16, .34, .34), MATS["lgrey"], .05), box(M, (-.12, -.02, 0), (.12, .20, .05), MATS["ldark"], .01)
    quad(M @ T((0, -.063, .235)), .33, .24, f"bwx_{name}"), lamp("POINT", M @ Vector((0, -.25, .25)), 3, TEAL, .10)
    box(M @ T((0, -.27, 0)) @ RX(4), (-.22, -.08, 0), (.22, .08, .028), MATS["lgrey"], .008)
    for r in range(4):
        for c in range(13):
            box(M @ T((0, -.27, .028)) @ RX(4), (-.20 + c * .031, -.062 + r * .032, 0), (-.174 + c * .031, -.036 + r * .032, .010), MATS["lwhite" if c not in (0, 12) else "ldark"], .003)


def suit(M, mat="suitw", tag=1, flat_=False):
    """Positive-pressure suit hanging from its rail: round clear hood, fat sleeves, boots welded on, valve at the hip."""
    body = [(0, .16, .10), (.10, .24, .16), (.30, .27, .18), (.55, .26, .17), (.78, .28, .18), (.95, .30, .19), (1.08, .25, .16)]
    v, n = [], 24
    for z, a, b in body:
        v += [(a * math.cos(2 * math.pi * e / n) * (1 + .03 * math.sin(5 * e + z * 20)), b * math.sin(2 * math.pi * e / n) * (1 + .05 * math.sin(3 * e + z * 13)), z + .62) for e in range(n)]
    o = mesh("suit", v, [(j * n + e, j * n + (e + 1) % n, (j + 1) * n + (e + 1) % n, (j + 1) * n + e) for j in range(len(body) - 1) for e in range(n)], M, MATS[mat], True)
    o.modifiers.new("s", "SUBSURF").render_levels = 1
    lathe(M @ T((0, 0, 1.66)), [(.20, 0), (.225, .06), (.225, .20), (.17, .32), (.08, .37), (0, .38)], MATS[mat], 28)
    kit.mesh("visor", [(.232 * math.sin(a), -.232 * math.cos(a), z) for z in (1.72, 1.93) for a in [-1.1 + i * .22 for i in range(11)]], [(i, i + 1, i + 12, i + 11) for i in range(10)], M, MATS["lglassT"], True)
    lathe(M @ T((0, 0, 1.655)), [(.23, 0), (.24, .015), (.23, .03)], MATS["ldark"], 28)
    for s in (-1, 1):
        K.tapered([M @ Vector(p) for p in ((s * .24, 0, 1.58), (s * .36, -.02, 1.35), (s * .39, -.05, 1.08), (s * .37, -.10, .86))], .115, .075, mat), K.tapered([M @ Vector(p) for p in ((s * .37, -.10, .88), (s * .365, -.12, .78), (s * .35, -.15, .68))], .055, .035, "lrubber")
        K.tapered([M @ Vector(p) for p in ((s * .13, 0, .74), (s * .14, 0, .48), (s * .13, -.01, .22))], .14, .10, mat), box(M, (s * .13 - .065, -.20, .05), (s * .13 + .065, .10, .24), MATS["lrubber"], .04)
        tube([M @ Vector((s * .20, 0, 1.68)), M @ Vector((s * .14, 0, 2.12))], .008, MATS["lrubber"])
    cylinder(M @ T((.26, -.10, .92)) @ RY(90), .035, .06, MATS["lsteel"], n=18), text(M @ T((0, -.205, 1.38)), str(tag), .13, MATS["ldark"], depth=.001)
    tube([M @ Vector((-.22, 0, 2.12)), M @ Vector((.22, 0, 2.12))], .014, MATS["lsteel"]), tube([M @ Vector((0, 0, 2.12)), M @ Vector((0, 0, 2.30))], .008, MATS["lsteel"])


def coil(x, z, top, y0=1.0, r=.09, turns=9, mat="hosered"):
    """Red air hose hanging from the ceiling in a spring."""
    p = [at(x, z, top).translation] + [at(x + r * math.cos(a), z + r * math.sin(a), top - .15 - (top - .15 - y0) * i / (turns * 10)).translation for i, a in enumerate(k * 2 * math.pi / 10 for k in range(turns * 10 + 1))]
    tube(p, .014, MATS[mat]), cylinder(at(x + r, z, y0 - .10), .022, .11, MATS["lsteel"], n=14)


def water(M, nx=5, ny=3, nz=1, crate_=True):
    """Crates of one-litre water bottles."""
    for k in range(nz):
        z = k * .30
        if crate_:
            for a, b in (((-.24, -.16, 0), (.24, .16, .015)), ((-.24, -.16, 0), (-.228, .16, .15)), ((.228, -.16, 0), (.24, .16, .15)), ((-.24, -.16, 0), (.24, -.148, .15)), ((-.24, .148, 0), (.24, .16, .15))):
                box(M @ T((0, 0, z)), a, b, MATS["bottlecap"], .004)
        for i in range(nx):
            for j in range(ny):
                q = M @ T(((i + .5) / nx * .45 - .225, (j + .5) / ny * .29 - .145, z + .015))
                if kit.random.Random(i * 7 + j * 3 + k).random() < .93:
                    kit.add("bottle", BOTTLE[0], q @ RZ(rnd.uniform(0, 360)))


BOTTLE = [None]


def bottle():
    """One shared mesh with four materials: clear body, water inside, label, cap."""
    import bpy
    n, v, f, mi = 14, [], [], []
    def turn(p, m):
        k = len(v)
        for r, z in p:
            v.extend((r * math.cos(2 * math.pi * e / n), r * math.sin(2 * math.pi * e / n), z) for e in range(n))
        for j in range(len(p) - 1):
            for e in range(n):
                f.append((k + j * n + e, k + j * n + (e + 1) % n, k + (j + 1) * n + (e + 1) % n, k + (j + 1) * n + e)), mi.append(m)
    turn([(0, .001), (.036, .002), (.038, .02), (.038, .17), (.030, .21), (.013, .235), (.013, .262)], 0), turn([(.0383, .08), (.0383, .145)], 1), turn([(.0145, .245), (.0145, .270), (0, .270)], 2)
    me = bpy.data.meshes.new("bottle")
    me.from_pydata(v, [], f), me.shade_smooth()
    for m in ("bottlew", "lwhite", "bottlecap"):
        me.materials.append(MATS[m])
    me.polygons.foreach_set("material_index", mi)
    BOTTLE[0] = me


def knob(M, r=.11, deg=0):
    """Big pressure dial with a pointer."""
    lathe(M @ RX(90), [(r * 1.5, 0), (r * 1.5, .012), (r * 1.42, .022), (r * 1.40, .014), (0, .014)], MATS["lsteel"], 48), lathe(M @ RX(90), [(r * 1.38, .016), (0, .016)], MATS["lwhite"], 48)
    for i in range(11):
        box(M @ RY(-120 + i * 24) @ T((0, -.018, r * 1.22)), (-.003, -.001, -.012), (.003, .001, .014), MATS["ldark"])
    for i, s in enumerate(("0", "-25", "-50", "-75", "-100")):
        a = math.radians(-120 + i * 60)
        text(M @ T((math.sin(a) * r * 1.02, -.019, math.cos(a) * r * 1.02 - .008)), s, .026, MATS["ldark"], depth=.0005)
    lathe(M @ T((0, -.016, 0)) @ RX(90), [(r * .62, 0), (r * .60, .05), (r * .50, .06), (0, .06)], MATS["lrubber"], 24), box(M @ RY(deg) @ T((0, -.080, 0)), (-.010, 0, .0), (.010, .006, r * .55), MATS["lamb"])


def cabinet(M, w=1.5):
    """Safety cabinet: enamel hood, slanting glass sash, lit work space, steel tray."""
    box(M, (-w / 2, -.36, 0), (w / 2, .38, .74), MATS["lgrey"], .012), box(M, (-w / 2, -.40, .74), (w / 2, .38, .80), MATS["lsteel"], .01), box(M, (-w / 2, .30, .80), (w / 2, .38, 1.50), MATS["lsteel"])
    for s in (-1, 1):
        box(M, (s * w / 2 - (.05 if s > 0 else 0), -.36, .80), (s * w / 2 + (0 if s > 0 else .05), .38, 1.50), MATS["lwhite"], .01)
    box(M, (-w / 2, -.30, 1.50), (w / 2, .38, 2.12), MATS["lwhite"], .02), box(M, (-w / 2 + .1, -.31, 1.62), (w / 2 - .1, -.295, 1.72), MATS["ldark"]), box(M, (-w / 2 + .08, -.18, 1.47), (w / 2 - .08, .1, 1.495), MATS["lcove"])
    mesh("pane", [(-w / 2 + .05, -.38, 1.02), (w / 2 - .05, -.38, 1.02), (w / 2 - .05, -.28, 1.52), (-w / 2 + .05, -.28, 1.52)], [(0, 1, 2, 3)], M, MATS["lglass"]), box(M, (-w / 2 + .04, -.40, .995), (w / 2 - .04, -.37, 1.025), MATS["lsteel"])
    lamp("AREA", M @ Vector((0, -.04, 1.45)), 26, WHITE, w * .6, aim=M @ Vector((0, 0, .8))), put("chemistry_set", M @ T((-.3, .02, .80)), s=.8)
    for i in range(6):
        lathe(M @ T((.12 + i * .07, .06 + .05 * (i % 2), .80)), [(.022, 0), (.026, .015), (.026, .07), (.010, .10), (.010, .12), (0, .12)], MATS[("lglassT", "lfluid", "lglass")[i % 3]], 14)
    text(M @ T((-w / 2 + .22, -.302, 1.86)), "CLASS III", .05, MATS["lteal"], depth=.001)


def freezer(M, h=2.0):
    box(M, (-.42, -.38, .08), (.42, .40, h), MATS["lwhite"], .03), box(M, (-.40, -.41, .30), (.40, -.37, h - .04), MATS["lwhite"], .02), box(M, (.26, -.46, .9), (.30, -.40, 1.5), MATS["lsteel"], .012), box(M, (-.30, -.418, h - .28), (.10, -.408, h - .14), MATS["black"]), text(M @ T((-.10, -.42, h - .235)), "-80", .08, MATS["lline"], depth=.001)
    for s in (-1, 1):
        for y in (-.3, .3):
            cylinder(M @ T((s * .34, y, 0)), .03, .08, MATS["lrubber"], n=12)


# ---------------------------------------------------------------- the five rooms that were there already
class swap:
    """Names of a drawing module replaced while one of its rooms is built."""
    def __init__(s, **k):
        s.k = k

    def __enter__(s):
        s.old = {n: getattr(LA, n) for n in s.k}
        for n, f in s.k.items():
            setattr(LA, n, f)

    def __exit__(s, *a):
        for n, f in s.old.items():
            setattr(LA, n, f)


WORDS = {"ATRIUM": "SHAFT", "EXIT TO ATRIUM": "SHAFT", "NO EXIT": "SERVICE", "FEEL LIKE YOURSELF AGAIN.": "WE GO HOME HEALTHY.", "VOLUNTARY REGISTRATION": "STAFF CANTEEN", "YOUR NAME IS ENOUGH": "WATER IS FREE", "THE FIRST CONSENT WAS TYPED ON THIS MACHINE": "KRONOS PHARMACEUTICALS   1991", "GOODS INTAKE": "AIRLOCK", "RECEPTION": "CANTEEN", "SPECIMEN HALL": "CONTROL", "GLASSHOUSE": "ARCHIVE", "PIER LIFT": "STAFF LIFT",
         "PROJECT LIAISON": "DR. KLEIN", "CRYO": "COLD STORE", "SPECIMENS": "CONTROL", "WARD": "SUITS", "SUBJECTS ONLY": "PATIENTS ONLY", "GREENWAY  B4": "KRONOS  B2", "S U B M A R I N E": ""}


def words(fn=text):
    return lambda M, s, *a, **k: fn(M, WORDS.get(s, s), *a, **k)


def room_shaft():
    raw, n = LA.gate, [0]

    def g(F, *a, label=None, col="lamb", **k):
        if label == "CRYO WING":
            n[0] += 1
            label, col = (("COLD STORE", "lline"), ("SUIT ROOM", "lblue"))[n[0] - 1]
            k["ice"] = n[0] == 1
        elif label == "GOODS INTAKE":
            col = "lblue"
        return raw(F, *a, label=WORDS.get(label, label), col=col, **k)
    mats()
    def ft(x, z, s, *a, **k):
        return ftext(x, z, {"CRYO WING": "COLD STORE" if z > -3 else "SUIT ROOM"}.get(s, WORDS.get(s, s)), *a, **k)
    with swap(gate=g, ftext=ft, text=words()):
        LA.room_shaft()


def room_intake():
    mats()
    with swap(text=words(), gate=lambda F, *a, label=None, **k: gate(F, *a, label="SHAFT", **{**k, "col": "lblue"})):
        LA.room_intake()
    F = wall_frame("N", -4, -9, 4, -1)                                         # the lock's own board beside the inner door: four buttons in the wrong order
    M = F @ T((6.05, -.10, 1.25))
    box(M, (-.46, -.05, -.30), (.46, .06, .34), MATS["lsteel"], .02), box(M, (-.43, -.058, -.27), (.43, -.045, .31), MATS["ldark"], .01)
    for i, k in enumerate((2, 0, 3, 1)):
        q = M @ T((-.30 + i * .20, -.055, .02))
        lathe(q @ RX(90), [(.070, 0), (.070, .012), (.055, .016), (.055, .012), (0, .012)], MATS["lsteel"], 32), quad(q @ T((0, -.005, -.13)), .16, .04, f"bwx_l_b{k}")
    sign(F @ T((1.95, -.05, 1.75)), "l_welcome", .52), lamp("SPOT", F @ Vector((6.05, -1.3, 2.9)), 60, WHITE, .06, aim=F @ Vector((6.05, 0, 1.2)), angle=50, blend=.7), lamp("SPOT", F @ Vector((1.95, -1.3, 2.9)), 40, WHITE, .06, aim=F @ Vector((1.95, 0, 1.7)), angle=40, blend=.7)
    box(F @ T((3.99, -.02, 2.98)), (-.9, -.03, -.13), (.9, .02, .13), MATS["ldark"], .01), text(F @ T((3.99, -.055, 2.94)), "DAYS WITHOUT ACCIDENT    0", .11, MATS["lred"], depth=.001)


def room_cold():
    mats()
    def g(F, *a, label=None, **k):
        if label == "NO EXIT":                                                # the second door does not exist any more: panel over it
            clad(F, -.98, .98, 0, 2.62, "lwhiteC", 2)
            return
        gate(F, *a, label=WORDS.get(label, label), **k)
    with swap(text=words(), gate=g):
        LA.room_cold()
    N = wall_frame("N", -7.8, -3.9, 7.8, 3.9)
    door(N, 7.8, "lred", "TANK HALL")
    # stock table at the west end: the arm waits over three racks
    M = at(-5.55, .0, 0, 90)
    box(M, (-1.05, -.40, 0), (1.05, .40, .86), MATS["lwhiteC"], .02), box(M, (-1.08, -.43, .86), (1.08, .43, .90), MATS["lsteel"], .01), box(M, (-1.0, -.41, .30), (1.0, -.395, .315), MATS["lv1"])
    for i, (b, m) in enumerate((("9/20", "gold"), ("9/28", "lfluid"), ("9/29", "lfluid"))):
        q = M @ T((-.62 + i * .55, -.12, .90))
        for z in (.03, .12):
            box(q, (-.20, -.06, z), (.20, .06, z + .012), MATS["lsteel"], .003)
        for s in (-1, 1):
            box(q, (s * .20 - .006, -.06, 0), (s * .20 + .006, .06, .13), MATS["lsteel"], .003)
        for j in range(7):
            for k in (-.025, .025):
                lathe(q @ T((-.165 + j * .055, k, .02)), [(.004, 0), (.011, .010), (.011, .16), (.013, .16), (.013, .165), (0, .165)], MATS["lglassT"], 12), cylinder(q @ T((-.165 + j * .055, k, .03)), .0095, .09 if i else .07, MATS["liquid_" + "k"] if "liquid_k" in MATS else MATS["lamb" if i == 0 else "lfluid"], n=12)
        box(q, (-.10, -.078, .02), (.10, -.066, .075), MATS["lwhite"], .002), text(q @ T((0, -.080, .035)), b, .036, MATS["ldark"], depth=.0005)
    R = M @ T((.10, .24, .90))                                                # arm: base, shoulder, elbow, wrist, two fingers
    cylinder(R, .12, .10, MATS["lsteel"], .01, 32), box(R, (-.07, -.07, .10), (.07, .07, .26), MATS["lwhite"], .03), cylinder(R @ T((-.09, 0, .28)) @ RY(90), .075, .18, MATS["lteal"], .01, 28)
    J = [Vector((0, 0, .28)), Vector((-.12, .06, .74)), Vector((-.42, -.24, .84)), Vector((-.50, -.33, .56))]
    for a, b, r in zip(J, J[1:], (.058, .048, .034)):
        K.tapered([R @ a, R @ b], r, r * .85, "lwhite")
    for p, r in ((J[1], .07), (J[2], .055), (J[3], .042)):
        lathe(R @ T(p), [(0, -r), (r * .7, -r * .7), (r, 0), (r * .7, r * .7), (0, r)], MATS["lteal"], 24)
    for s in (-1, 1):
        box(R @ T(J[3]), (s * .022 - .006, -.012, -.15), (s * .022 + .006, .012, -.02), MATS["lsteel"], .003)
    for y in (.0,):
        screen(M @ T((.72, .30, 1.34)), "l_rack", .52, 6)
    box(M, (.70, .30, .90), (.74, .34, 1.16), MATS["lsteel"], .004), lamp("SPOT", M @ Vector((-.2, -.3, 2.85)), 260, WHITE, .06, aim=M @ Vector((-.15, -.1, .9)), angle=52, blend=.6)
    q = at(-6.95, -2.2, 0, 90)                                                 # the file somebody read standing up
    put("clipboard", at(-5.60, .92, .905, 70)), papers(-7.0, -1.2, .004, 5, .4, ("doc1", "doc3"))


def room_lounge():
    mats(), bottle()
    def sea(F, w, z0, z1, depth=5.0):
        quad(F @ T((w / 2, .55, (z0 + z1) / 2)), w + .3, z1 - z0 + .3, "bwx_l_photo")
    keep = A.corpse
    A.corpse = lambda k, *a, **q: None if k == "float_man" else keep(k, *a, **q)
    try:
        with swap(text=words(), sea=sea, big_chain=lambda *a, **k: None, gate=lambda F, *a, label=None, **k: gate(F, *a, label="SHAFT", **k)):
            LA.room_lounge()
    finally:
        A.corpse = keep
    for o in list(kit.bpy.data.objects):                                       # the green light of the old window becomes daylight from a picture; no water on the ceiling
        if o.type == "LIGHT" and o.data.color[1] > .9 and o.data.color[0] < .5 and o.location.x < -4:
            o.data.color, o.data.energy = (.80, .92, 1.0), o.data.energy * .7
        if o.type == "MESH" and any(m and m.name.startswith("lcaust") for m in o.data.materials):
            kit.bpy.data.objects.remove(o)
    for x, z, r, n in ((1.55, 3.45, 4, 5), (2.10, 3.42, -3, 4), (2.68, 3.46, 2, 5), (.98, 3.44, 90, 3), (3.15, 3.50, 5, 2), (-5.2, -2.75, 88, 4), (-5.2, -2.25, 92, 3)):
        water(at(x, z, 0, r), nz=n)
    for i in range(14):
        q = kit.random.Random(i)
        kit.add("bottle", BOTTLE[0], at(-3.6 + q.random() * 4.2, .15 + q.random() * .9, .757, q.random() * 360) if i < 9 else at(-3.5 + q.random() * 5, 1.9 + q.random() * .8, .04, q.random() * 360) @ RX(90))
    M = at(-1.15, -3.42, 1.032, 8)
    quad(M @ RX(-90) @ T((0, 0, 0)), .44, .31, "bwx_l_book") if False else flat(-1.15, -3.42, 1.036, .44, .31, "bwx_l_book", 8)
    A.corpse("sit_medic", -5.3, -.55, 80, pool=.5) if False else None


# ---------------------------------------------------------------- Klein's rooms: office, narrow bed, a wall of bottled water
def room_voss():
    mats(), bottle()
    H, x0, z0, x1, z1 = 2.9, -3.9, -2.9, 3.9, 2.9
    LK.floor(x0, z0, x1, z1, "lfloor2") if False else I.floor(x0, z0, x1, z1, "lwalnutT")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    for F, n, m in ((N, 7.8, "lwalnut"), (S, 7.8, "lwhite"), (E, 5.8, "lwhite")):
        clad(F, 0, n, .1, .98, "lwalnut", round(n / .65)), box(F, (0, -.03, .98), (n, .06, 1.02), MATS["lcopper"], .006), clad(F, 0, n, 1.02, H, m, round(n / 1.3)), box(F, (0, -.02, 0), (n, .1, .1), MATS["ldark"])
    g = 1.7
    for a, b in ((0, g - .99), (g + .99, 5.8)):
        clad(W, a, b, .1, H, "lwalnut", max(1, round((b - a) / .65)))
    clad(W, g - .99, g + .99, 2.64, H, "lwhite", 1), gate(W @ T((g, 0, 0)), col="lamb", label="SHAFT", glow=.45, reader=False)
    box(at(0, 0), (x0, -z1, H + .2), (x1, -z0, H + .3), MATS["ldark"])
    for i in range(7):
        box(at(x0 + i * 1.3, 0), (-.06, z0, H), (.06, z1, H + .2), MATS["lwhite"], .01)
    box(at(-.6, .1), (-1.2, -.10, H), (1.2, .10, H + .05), MATS["tubeoff"])
    I.flat(.2, .25, .004, 3.2, 2.1, "rug_blue") if "rug_blue" in MATS else I.rug(.2, .25, 3.2, 2.1, "rug_blue") if hasattr(I, "rug") else None
    # north wall: shelves from floor to ceiling, nothing on them but water
    R = N @ T((2.35, 0, 0))
    for z in (.10, .47, .84, 1.21, 1.58, 1.95, 2.32):
        box(R, (-1.95, -.34, z), (1.95, 0, z + .025), MATS["lwalnutT"], .004)
        if z < 2.3:
            for i in range(41):
                for j in range(3):
                    if rnd.random() < (.96 if z > .5 else .72):
                        kit.add("bottle", BOTTLE[0], R @ T((-1.88 + i * .094, -.29 + j * .10, z + .026)) @ RZ(rnd.uniform(0, 360)))
    for x in (-1.96, -.66, .64, 1.94):
        box(R, (x - .015, -.35, .1), (x + .015, 0, 2.62), MATS["lwalnut"], .004)
    box(R, (-1.95, -.05, 2.60), (1.95, -.02, 2.62), MATS["lwarm"]), lamp("AREA", R @ Vector((0, -.42, 2.55)), 30, (.85, .93, 1), 2.6, aim=R @ Vector((0, -.12, .8)))
    # east wall: desk under the curve; terminal, printer, recorder
    M = E @ T((2.35, -.46, 0))
    box(M, (-1.5, -.42, .72), (1.5, .42, .765), MATS["lwalnutT"], .012), box(M, (.75, -.36, 0), (1.42, .38, .72), MATS["lwalnut"], .012), box(M, (-1.44, -.36, 0), (-1.38, .38, .72), MATS["lwalnut"], .006), box(M, (-1.38, .34, .3), (.75, .38, .72), MATS["lwalnut"], .006)
    for z in (.08, .30, .52):
        box(M, (.79, -.385, z), (1.38, -.36, z + .19), MATS["lwalnut"], .008), box(M, (1.0, -.40, z + .13), (1.17, -.385, z + .145), MATS["lcopper"], .004)
    crt(M @ T((-.25, .06, .765)) @ RZ(6), "l_login")
    P = M @ T((-1.05, .06, .765)) @ RZ(-6)                                    # printer: the card slot is lit
    box(P, (-.25, -.20, 0), (.25, .22, .16), MATS["lgrey"], .02), box(P, (-.21, -.10, .16), (.21, .16, .20), MATS["ldark"], .01), box(P, (-.10, -.206, .05), (.10, -.195, .075), MATS["black"]), box(P, (-.11, -.208, .080), (.11, -.198, .086), MATS["lred"]), quad(P @ T((0, .02, .27)) @ RX(-24), .22, .20, "doc2")
    put("cassette_player", M @ T((1.05, .05, .765)) @ RZ(-14)), I.bankers_lamp(M @ T((.42, .14, .765)) @ RZ(8)), papers(0, 0, -9, 1, .1) if False else None
    for i, a in enumerate((8, -5, 14)):
        q = M @ Vector((.52 + i * .05, -.22 + i * .03, 0))
        flat(q.x, -q.y, .768 + i * .002, .21, .297, f"doc{i + 1}", -90 + a)
    box(M @ T((.12, -.26, .768)) @ RZ(12), (-.05, -.08, 0), (.05, .08, .018), MATS["ldark"], .006), box(M @ T((.12, -.26, .768)) @ RZ(12), (-.040, .035, .018), (.040, .070, .020), MATS["lgrey"])   # his calculator
    for r in range(4):
        for c in range(4):
            box(M @ T((.12, -.26, .786)) @ RZ(12), (-.040 + c * .021, -.070 + r * .024, 0), (-.024 + c * .021, -.054 + r * .024, .004), MATS["lwhite"], .001)
    kit.add("bottle", BOTTLE[0], M @ T((.22, .20, .765))), lathe(M @ T((.02, -.05, .765)), [(.028, 0), (.034, .09), (.031, .09), (.026, .006), (0, .006)], MATS["lglass"], 20)
    B = E @ T((2.55, -.02, 1.62))
    box(B, (-1.05, -.02, -.46), (1.05, 0, .46), MATS["cork"], .004)
    for a, b in (((-1.09, -.50), (1.09, -.46)), ((-1.09, .46), (1.09, .50)), ((-1.09, -.5), (-1.05, .5)), ((1.05, -.5), (1.09, .5))):
        box(B, (a[0], -.035, a[1]), (b[0], .0, b[1]), MATS["lwalnut"], .005)
    quad(B @ T((-.25, -.024, .0)) @ RY(-1.5), 1.22, .675, "bwx_l_outfall"), A.picture(B @ T((.70, -.024, .20)), "photo1", .24, 5), A.picture(B @ T((.78, -.024, -.18)), "doc3", .22, -4)
    lamp("SPOT", E @ Vector((2.5, -1.1, 2.75)), 120, (1, .84, .64), .05, aim=E @ Vector((2.5, 0, 1.45)), angle=62, blend=.6)
    C = E @ T((2.2, -1.30, 0)) @ RZ(205)                                       # chair pushed back
    lathe(C, [(.27, .05), (.27, .07), (.03, .10), (.03, .42), (.05, .43), (0, .43)], MATS["lsteel"], 5), box(C, (-.24, -.23, .43), (.24, .23, .50), MATS["lleather"], .035), box(C @ T((0, .22, .50)) @ RX(-8), (-.23, -.04, 0), (.23, .04, .56), MATS["lleather"], .035)
    # south: the bed he slept in, made like a hospital bed; coat, shoes, one suitcase never closed
    M = at(1.9, 2.35, 0, 90)
    box(M, (-.45, -1.0, .16), (.45, 1.0, .30), MATS["lwalnut"], .02), box(M, (-.44, -.98, .30), (.44, .98, .48), MATS["linen"], .05), box(M, (-.46, -1.02, .30), (.46, .42, .51), MATS["caban"] if "caban" in MATS else MATS["clothB"], .05), box(M @ T((0, .72, .48)) @ RX(8), (-.32, -.18, 0), (.32, .18, .12), MATS["linen"], .05)
    M = S @ T((6.35, -.30, 0))
    box(M, (-.62, -.27, 0), (.62, .30, 2.15), MATS["lwalnut"], .015), box(M, (-.004, -.285, .1), (.004, -.26, 2.1), MATS["black"]), tube([M @ Vector((.05, -.30, 1.0)), M @ Vector((.05, -.30, 1.25))], .010, MATS["lcopper"]), tube([M @ Vector((-.05, -.30, 1.0)), M @ Vector((-.05, -.30, 1.25))], .010, MATS["lcopper"])
    put("vintage_suitcase", at(-2.2, 2.45, 0, 172)), A.shoe(.55, 2.3, 92, "lleather"), A.shoe(.55, 2.45, 88, "lleather"), I.painting(S @ T((3.9, 0, 1.7)), .9, .62, "fancy_picture_frame_02", 1), put("potted_plant_01", (-3.45, -2.35), s=1.0)
    water(at(-3.35, .10, 0, 90), nz=4), water(at(-3.35, -.45, 0, 88), nz=2), water(at(-2.75, -.1, 0, 20), nz=1)
    put("metal_trash_can", (3.45, -1.55), s=.8) if False else None
    for i in range(9):
        q = kit.random.Random(i + 3)
        kit.add("bottle", BOTTLE[0], at(2.6 + q.random() * .9, -2.0 + q.random() * .7, .04, q.random() * 360) @ RX(90))
    I.bankers_lamp(at(.85, 2.45, .46)) if False else L("POINT", -1.9, 2.35, 1.7, 14, WARM, .15)


# ---------------------------------------------------------------- suit room
def room_suit():
    mats()
    H = 3.2
    N, S, W, E = room(-3.6, -3.7, 3.6, 3.7, H, {}, floor="lfloor", lit=.55, e=60)
    door(S, 1.0, "lblue", "SHAFT"), door(W, 3.7, "lline", "TANK HALL")
    sign(N @ T((2.3, -.03, 2.55)), "l_suits", 1.5)
    box(at(0, -3.15), (-3.4, -.03, 2.42), (1.3, .03, 2.47), MATS["lsteel"], .006)
    for x in (-3.2, -1.1, 1.1):
        tube([at(x, -3.15, 2.45).translation, at(x, -3.15, H).translation], .012, MATS["lsteel"])
    for i in range(6):
        x = -3.05 + i * .78
        if i in (3, 5):                                                        # two hooks are empty
            tube([at(x, -3.15, 2.45).translation, at(x + .02, -3.15, 2.30).translation], .010, MATS["lsteel"]), box(at(x, -3.68, 1.9), (-.10, -.012, -.05), (.10, 0, .05), MATS["lred"], .004)
            continue
        suit(at(x, -3.15, .12, rnd.uniform(-10, 10)), "suitw" if i % 2 else "suity", i + 1)
        coil(x + .30, -3.0, H - .1, 1.45 + .1 * (i % 3))
    coil(1.6, -2.2, H - .05, .95), coil(-.7, -1.4, H - .05, .55)
    for z in (-3.0, -1.4):
        tube([at(-3.6, z, H - .08).translation, at(3.6, z, H - .08).translation], .035, MATS["hosered"])
    # shower booth in the corner, glass on two sides
    F = at(1.75, -1.5, 0, 90)
    LK.glazing(at(1.75, -1.55), 0, 1.85, .10, 2.55, bay=.92), LK.glazing(F, 0, 2.2, .10, 2.55, bay=1.1), box(at(0, 0), (1.72, 1.5, 2.55), (3.6, 3.7, 2.70), MATS["lwhite"], .01)
    box(at(0, 0), (1.80, 1.62, 0), (3.6, 3.7, .012), MATS["ldark"])
    for k in range(20):
        box(at(0, 0), (1.85 + k * .085, 1.65, .012), (1.90 + k * .085, 3.6, .022), MATS["lsteel"])
    for z in (.6, 1.2, 1.8, 2.3):
        for q in (0, 1):
            M = at(3.55, -3.2 + q * 1.1, z, -90)
            lathe(M @ RX(90), [(.05, 0), (.05, .012), (.022, .02), (.022, .05), (.034, .06), (.028, .085), (0, .085)], MATS["lsteel"], 18)
    sign(at(2.68, -1.52, 2.62), "l_shower", 1.5), lamp("AREA", at(2.7, -2.6, 2.5).translation, 60, (.70, .95, 1), 1.2, aim=at(2.7, -2.6, 0).translation), flat(2.6, -2.5, .024, 1.4, 1.6, "lfilm", 10), flat(1.0, -.9, .004, 1.3, 1.0, "lfilm", 60)
    # lockers with the clothes of those who went in, bench between, boots
    for i in range(6):
        M = E @ T((3.0 + i * .52, -.04, 0))
        op = i in (1, 4)
        for a, b in (((-.25, -.42, .1), (-.235, 0, 2.0)), ((.235, -.42, .1), (.25, 0, 2.0)), ((-.25, -.42, 1.985), (.25, 0, 2.0)), ((-.25, -.42, .1), (.25, 0, .115)), ((-.25, -.02, .1), (.25, 0, 2.0))):
            box(M, a, b, MATS["lgrey"], .003)
        D = M @ T((-.245, -.43, .1)) @ RZ(-105 if op else 0)
        box(D, (0, -.012, 0), (.49, .012, 1.9), MATS["lwhite"], .008), box(D, (.40, -.03, .9), (.43, -.01, 1.05), MATS["lsteel"], .004), box(D, (.12, -.016, 1.62), (.37, -.010, 1.72), MATS["lteal"], .002)
        for k in range(5):
            box(D, (.12, -.016, .12 + k * .05), (.37, -.011, .14 + k * .05), MATS["ldark"])
        if op:
            q = M @ Vector((0, -.2, 0))
            A.garment(q.x, -q.y, "clothB" if i == 1 else "sheet", 80, 1.0, .5), box(M, (-.2, -.36, 1.55), (.2, -.03, 1.57), MATS["lgrey"]), box(M, (-.12, -.28, 1.57), (.10, -.08, 1.69), MATS[("lteal", "suity")[i // 4]], .02)
    M = at(1.75, 1.15, 0, 90)
    box(M, (-1.3, -.19, .42), (1.3, .19, .47), MATS["lwalnutT"], .012)
    for x in (-1.1, 1.1):
        box(M, (x - .03, -.15, 0), (x + .03, .15, .42), MATS["lsteel"], .006)
    A.garment(1.75, .5, "sheet", 90, .47, .7), put("rubber_boots", (1.35, 1.9, 0, 80)), put("rubber_boots", (1.30, 2.35, 0, 95)), put("plastic_thermos", at(1.72, 1.55, .47))
    # air board by the grow door
    screen(W @ T((5.7, -.06, 1.55)), "l_suitair", .80, 14)
    for i in range(6):
        q = W @ T((5.33 + i * .15, -.05, 1.05))
        lathe(q @ RX(90), [(.05, 0), (.05, .015), (.042, .02), (0, .018)], MATS["lsteel"], 20), box(q @ RY(-60 + i * 25), (-.002, -.024, 0), (.002, -.020, .036), MATS["enamelred"])
    A.mark(E @ T((2.0, -.02, 1.4)), "handdrag", .4), A.trace(.2, .6, "steps", .5, 60, .006), flat(-2.4, 2.6, .003, .9, .9, "lfilm", 20)
    M = at(-2.7, 2.85, 0, 180)                                                 # bin of used gloves, spare hose reel
    box(M, (-.35, -.25, 0), (.35, .25, .72), MATS["suity"], .03), text(M @ T((0, -.253, .36)), "USED GLOVES", .07, MATS["ldark"], depth=.001)
    A.torn = None


# ---------------------------------------------------------------- control room
def room_control():
    mats()
    H = 3.1
    N, S, W, E = room(-6.9, -2.4, 6.9, 2.4, H, {}, floor="lfloor2", lit=.35, e=45, bay=2.3)
    door(N, 6.3, "lline", "LABORATORY"), door(S, 6.9 + 2.4, "lred", "SHAFT")
    # wall of pictures at the west half of the north wall
    P = N @ T((2.75, -.10, 0))
    box(P, (-2.45, -.10, .95), (2.45, .10, 2.80), MATS["ldark"], .02)
    screen(P @ T((0, -.14, 2.02)), "l_river", 2.05, 60, (1, .45, .32))
    for i, (x, z) in enumerate(((-1.80, 2.40), (-1.80, 1.80), (1.80, 2.40), (1.80, 1.80), (-1.80, 1.22), (1.80, 1.22))):
        screen(P @ T((x, -.13, z)), f"l_cam{i}", .74, 5)
    for i in range(3):
        LK.display(P @ T((-.72 + i * .72, -.12, .98)), "screen0", .5, .20, False, 0)
    # long desk with two consoles, chairs, cold coffee
    M = at(-4.15, -.55)
    mesh("desk", [(-2.3, -.45, .74), (2.3, -.45, .74), (2.3, .15, .86), (-2.3, .15, .86)], [(0, 1, 2, 3)], M, MATS["epoxy"]), box(M, (-2.3, -.43, .10), (2.3, .15, .74), MATS["lgrey"], .012), box(M, (-2.33, -.48, .70), (2.33, -.44, .75), MATS["lsteel"], .012), box(M, (-2.3, -.44, .20), (2.3, -.425, .22), MATS["lline"]), box(M, (-2.34, -.46, 0), (-2.30, .18, .90), MATS["lwhite"], .01), box(M, (2.30, -.46, 0), (2.34, .18, .90), MATS["lwhite"], .01)
    M2 = M @ RX(0)
    for k in range(3):
        LK.display(M @ T((-1.55 + k * 1.55, .02, .70)) @ RZ((8, 0, -8)[k]), ("screen0", "screen2", "screen1")[k], .56, .34, False, 5)
    for k in range(44):
        q = M @ T((-2.15 + (k % 22) * .205, -.36 + .11 * (k // 22), .757 + .022 * (k // 22))) @ RX(11)
        box(q, (-.030, -.026, 0), (.030, .026, .016), MATS[("lwhite", "lline", "lgrey", "lwhite", "lamb", "lgrey", "lred")[(k * 5) % 7]], .004)
    for x, a in ((-5.4, 10), (-3.0, -40)):
        C = at(x, .42, 0, a)
        lathe(C, [(.29, .05), (.29, .07), (.03, .10), (.03, .44), (.05, .45), (0, .45)], MATS["lsteel"], 5), box(C, (-.25, -.24, .45), (.25, .24, .53), MATS["lseat"], .035), box(C @ T((0, .23, .53)) @ RX(-8), (-.24, -.045, 0), (.24, .045, .60), MATS["lseat"], .04)
        for s in (-1, 1):
            box(C, (s * .28 - .025, -.18, .66), (s * .28 + .025, .16, .69), MATS["lrubber"], .012)
    lathe(M @ T((.75, -.1, .80)), [(.034, 0), (.040, .09), (.037, .09), (.030, .006), (0, .006)], MATS["porcelain"], 20), A.garment(-3.0, .62, "sheet", 40, .55, .5)
    # south wall: list, fax, racks
    screen(S @ T((8.0 - 2.9 - 1.9, -.06, 1.62)), "l_evac", .86, 26), box(S @ T((3.2, -.03, .92)), (-.5, -.12, 0), (.5, .0, .03), MATS["lsteel"], .004)
    M = S @ T((5.35, -.36, 0))                                                 # fax table between list and door
    box(M, (-.45, -.30, .70), (.45, .32, .735), MATS["lwhite"], .01), box(M, (-.42, -.27, .0), (.42, .30, .70), MATS["lgrey"], .012), box(M, (-.22, -.16, .735), (.22, .18, .86), MATS["ldark"], .02), box(M, (-.20, -.17, .79), (.20, -.155, .81), MATS["lline"]), quad(M @ T((0, .10, .98)) @ RX(-28), .21, .23, "bwx_l_fax")
    q = M @ Vector((-.02, -.32, 0))
    flat(q.x + .1, -q.y + .3, .004, .21, .23, "bwx_l_fax", 14), flat(q.x - .1, -q.y - .02, .738, .21, .23, "bwx_l_fax", -8)
    for i in range(4):
        LK.rack(S @ T((11.1 + i * .84, -.44, 0)), busy=.7)
    # the glass across the room and the other side of it
    F = at(3.55, -2.4, 0, -90)
    LK.glazing(F, .0, 2.35, .42, 2.62, bay=1.18), box(F, (0, .03, 0), (2.35, .13, .42), MATS["lwhite"], .008), box(F, (0, .0, 2.62), (4.8, .16, H), MATS["lwhite"], .01), box(F, (4.60, 0, 0), (4.8, .16, 2.62), MATS["lwhite"], .01)
    G = F @ T((3.45, -.06, 0))
    gate(G, col="lamb", label="LEVEL 3   -   GOLD CARD", leaf="lsteel", glow=0)
    for s in (-1, 1):
        box(F, (3.45 + s * 1.07 - .10, 0, 0), (3.45 + s * 1.07 + .10, .16, 2.62), MATS["lwhite"], .006)
    lamp("SPOT", at(5.2, -1.2, 3.0).translation, 160, (.95, .30, .22), .10, aim=at(5.2, -1.2, 0).translation, angle=95, blend=.6)
    K.rail([(5.9, 0, -2.2), (5.9, 0, 2.2)], 1.05, "lsteel", .02, .6) if hasattr(K, "rail") else None
    box(at(0, 0), (5.95, -2.4, -.01), (6.9, 2.4, .02), MATS["black"]), sign(E @ T((2.4, -.03, 2.0)), "l_bsl", 1.6)
    A.casings(2.2, .9, 8, .35), A.mark(F @ T((1.2, .02, 1.45)), "hands", .5, 3), papers(1.2, 1.0, .004, 9, .7, ("doc1", "doc2", "doc3")), A.corpse("prone_medic", 1.6, -1.35, 75, pool=.8)
    M = N @ T((9.3, -.42, 0))                                                  # cabinets east of the laboratory door
    for i in range(2):
        box(M @ T((i * .96, 0, 0)), (-.46, -.30, .06), (.46, .38, 1.35), MATS["lgrey"], .012), box(M @ T((i * .96, 0, 0)), (-.44, -.32, .10), (-.005, -.295, 1.31), MATS["lwhite"], .008), box(M @ T((i * .96, 0, 0)), (.005, -.32, .10), (.44, -.295, 1.31), MATS["lwhite"], .008)
    box(M, (-.5, -.33, 1.35), (1.46, .40, 1.385), MATS["lsteel"], .008), put("fire_alarm", N @ T((10.9, 0, 1.7)), wall=True) if False else None
    flat(8, 8, -5, .1, .1, "doc1") if False else None


# ---------------------------------------------------------------- tank hall
def pillar(x, z, k):
    """Switch pillar of one section: letter, notice, big rocker (the rocker and its lamp are live)."""
    M = at(x, z)
    box(M, (-.26, -.22, 0), (.26, .22, .10), MATS["ldark"], .02), box(M, (-.22, -.18, .10), (.22, .18, 1.42), MATS["lwhite"], .03), box(M, (-.225, -.185, .92), (.225, .185, .94), MATS["lline"])
    quad(M @ T((0, -.184, 1.24)), .26, .26, f"bwx_l_sec{k}"), box(M, (-.12, -.20, .50), (.12, -.17, .82), MATS["ldark"], .012), quad(M @ RZ(180) @ T((0, -.184, 1.15)), .30, .30, "bwx_l_lamps"), quad(M @ T((0, -.184, .32)), .22, .22, "bwx_l_lamps")
    lamp("POINT", M @ Vector((0, -.45, 1.0)), 4, TEAL, .1)


def tank(M, no, who=None, lit=1.0, broken=False):
    LK.pod(M, None, r=.62, h=2.45, lit=lit * .8, broken=broken, label=no)
    if who:                                                                    # a sleeper hangs in the harness
        g = M.translation
        A.corpse(who, g.x, -g.y, rnd.uniform(-15, 15) + (90 if g.x < 0 else -90), y=1.55 if who.startswith("float") else .75, seed=int(no))
    q = M @ T((0, 0, 3.0))
    tube([q @ Vector((.2, 0, 0)), q @ Vector((.2, 0, 2.6))], .05, MATS["lrubber"]), tube([q @ Vector((-.2, .1, 0)), q @ Vector((-.2, .1, 2.6))], .035, MATS["lsteel"])


def room_grow():
    mats()
    H, G = 5.6, 1.6
    N, S, W, E = room(-5.9, -8.9, 5.9, 8.9, H, {}, floor="lfloor", lit=.30, e=130, bay=2.95)
    door(S, 5.9 - 2.0, "lred", "COLD STORE"), door(E, 7.5, "lline", "SUIT ROOM")
    # gallery along the north end with a stair; the laboratory door is up there
    box(at(0, 0), (-5.9, 6.2, G - .22), (5.9, 8.9, G), MATS["lwhite"], .01), LK.floor(-5.9, -8.9, 5.9, -6.2) if False else box(at(0, 0), (-5.9, 6.2, G), (5.9, 8.9, G + .004), MATS["lfloor2"]), box(at(0, 0), (-5.9, 6.17, G - .16), (5.9, 6.20, G - .13), MATS["lline"])
    clad(at(-5.9, -6.2), 0, 11.8, 0, G - .22, "lgrey", 9), door(E @ T((0, 0, G)), 8.9 + 7.4, "lred", "LABORATORY")
    n = 9
    for i in range(n):
        box(at(0, 0), (-1.0, 6.2 - (i + 1) * .27, 0), (1.0, 6.2 - i * .27, G - (i + 1) * G / (n + 1)), MATS["lwhite"], .006), box(at(0, 0), (-1.0, 6.2 - (i + 1) * .27 - .012, G - (i + 1) * G / (n + 1) - .028), (1.0, 6.2 - (i + 1) * .27 + .04, G - (i + 1) * G / (n + 1) + .004), MATS["lrubber"])
    LK.balustrade([(-5.8, -6.25), (-1.05, -6.25)], 1.05, G), LK.balustrade([(1.05, -6.25), (5.8, -6.25)], 1.05, G)
    for s in (-1, 1):
        tube([at(s * 1.03, -6.25, G + 1.05).translation, at(s * 1.03, -3.8, 1.1).translation, at(s * 1.03, -3.7, 0).translation], .024, MATS["lsteel"])
    who = ["float_man", None, "float_man", None, None, "float_man", None, "float_man"]
    for i in range(8):
        s, r = (-1, 1)[i % 2], i // 2
        z = -3.3 + r * 2.75 + (.35 if s > 0 and r == 1 else 0) + (0 if s < 0 else .0)
        if s > 0 and r == 1:
            z = .45
        tank(at(s * 3.75, z, 0, 90 * -s), f"{402 + i + (1 if i >= 7 else 0):d}" if i != 7 else "409", who[i], 1.0 if i in (0, 2, 5, 3) else .25, broken=i == 7)
    for k, (x, z) in zip("ABCD", ((0, -2.6), (0, .2), (0, 3.0), (0, 5.8))):
        pillar(x, z, k)
    # section lamps over the tanks: strips on arms; which of them burn is live
    for i, z in enumerate((-3.3, -.55, 2.2, 4.95)):
        for s in (-1, 1):
            box(at(s * 2.9, z), (-.10, -1.0, 3.75), (.10, 1.0, 3.85), MATS["lsteel"], .012), box(at(s * 2.9, z), (-.07, -.95, 3.735), (.07, .95, 3.752), MATS["lcove" if i in (0, 2) else "tubeoff"]), tube([at(s * 2.9, z, 3.85).translation, at(s * 2.9, z, H).translation], .014, MATS["lsteel"])
            if i in (0, 2):
                lamp("AREA", at(s * 2.9, z, 3.7).translation, 90, WHITE, 1.2, aim=at(s * 3.2, z, 0).translation)
    # table with what she carried, under one lamp by the south-west door
    M = at(-4.95, 7.6, 0, 90)
    box(M, (-.75, -.35, .84), (.75, .35, .88), MATS["lsteel"], .01)
    for x in (-.7, .7):
        for y in (-.3, .3):
            tube([M @ Vector((x, y, 0)), M @ Vector((x, y, .85))], .016, MATS["lsteel"])
    box(M, (-.7, -.3, .25), (.7, .3, .27), MATS["lsteel"], .004), box(M, (-.42, -.22, .88), (.42, .22, .90), MATS["ldark"], .01)
    quad(M @ T((-.22, -.05, .908)) @ RX(-88), .15, .09, "bwx_l_pass"), box(M @ T((.05, 0, .90)) @ RZ(12), (-.09, -.13, 0), (.09, .13, .022), MATS["lleather"], .006), cylinder(M @ T((.28, .02, .90)), .015, .055, MATS["ldark"], .003, 18), cylinder(M @ T((.28, .02, .955)), .010, .008, MATS["lsteel"], n=14)
    q = M @ Vector((-.35, .1, 0))
    A.shoe(q.x, -q.y, 60, "lleather", 1.0) if False else None
    quad(M @ T((.0, .33, 1.18)) @ RX(8), .42, .35, "bwx_l_409"), box(M, (-.02, .32, .88), (.02, .34, 1.02), MATS["lsteel"]), lamp("SPOT", M @ Vector((0, -.5, 2.8)), 170, (1, .92, .80), .06, aim=M @ Vector((0, 0, .9)), angle=46, blend=.6)
    A.shoe(-4.3, 7.05, 20, "lleather"), A.shoe(-4.42, 7.32, 75, "lleather", side=True)
    flat(2.9, 5.2, .004, 2.4, 2.2, "lfilm", 15), A.glass_bits(3.0, 5.2, 140, .7), A.trace(1.4, 6.6, "steps", .5, 200, .006)
    LK.path([(0, -3.7), (0, 8.6)], .9) if False else LK.path([(-1.7, 8.0), (-1.7, -3.4)], .5), LK.path([(1.7, 8.0), (1.7, -3.4)], .5)
    for x in (-4.4, -3.4, 3.2, 4.2):
        LK.rack(at(x, -5.72, 0, 180) if False else at(x, -5.75), 1.25, .8)
    for y, r, m in ((4.6, .16, "lsteel"), (4.95, .09, "hosered"), (4.3, .07, "lteal")):
        for s in (-1, 1):
            tube([at(s * (5.45 - r), -8.8, y).translation, at(s * (5.45 - r), 8.8, y).translation], r, MATS[m])
            for i in range(6):
                cylinder(at(s * (5.45 - r), -7.5 + i * 3 , y) @ RX(90), r + .03, .05, MATS["ldark"], n=20)


# ---------------------------------------------------------------- the negative-pressure laboratory
def room_lab():
    mats()
    H = 3.4
    N, S, W, E = room(-9.9, -5.4, 9.9, 5.4, H, {}, floor="lfloor", lit=.45, e=75, bay=2.5)
    door(W, 5.4 - 4.1 if False else 1.3, "lred", "TANK HALL"), door(S, 9.9 - 4.5, "lline", "CONTROL")
    # anteroom and chamber: a box of glass inside the room, x -3.4..6.2, z -5.3..-.5
    zf, xa, xb, xc = -.5, -3.4, .2, 6.2
    F = at(xa, zf)
    LK.glazing(F, 0, 1.15, .55, 2.6, bay=1.15), LK.glazing(F, 2.45, 9.6, .55, 2.6, bay=1.19)
    for a, b in ((0, 1.15), (2.45, 9.6)):
        box(F, (a, 0, 0), (b, .16, .55), MATS["lwhite"], .008), box(F, (a, -.012, .50), (b, .0, .53), MATS["lsteel"])
    box(F, (0, 0, 2.6), (9.6, .16, H), MATS["lwhite"], .008), LK.portal(F, 1.2, 1.2, 2.3, "open", None, "lamb"), sign(F @ T((1.8, -.10, 2.78)), "l_ante", 1.5), sign(F @ T((6.4, -.02, 2.98)), "l_cham", 2.4)
    for x in (xa, xc):
        Q = at(x, zf, 0, 90)
        LK.glazing(Q, 0, 4.8, .55, 2.6, bay=1.2), box(Q, (0, 0, 0), (4.8, .16, .55), MATS["lwhite"], .008), box(Q, (0, 0, 2.6), (4.8, .16, H), MATS["lwhite"], .008)
    Q = at(xb, zf, 0, 90)                                                      # wall between anteroom and chamber with the round-cornered inner door (its leaf is live)
    LK.glazing(Q, 0, 1.6, .55, 2.6, bay=1.6), LK.glazing(Q, 3.2, 4.8, .55, 2.6, bay=1.6)
    for a, b in ((0, 1.6), (3.2, 4.8)):
        box(Q, (a, 0, 0), (b, .16, .55), MATS["lwhite"], .008)
    box(Q, (0, 0, 2.6), (4.8, .16, H), MATS["lwhite"], .008), LK.portal(Q, 1.8, 1.2, 2.2, "open", None, "lred")
    for a, b in ((1.60, 1.66), (3.14, 3.2)):
        box(Q, (a, -.02, 0), (b, .2, 2.6), MATS["lwhite"], .006)
    box(Q, (1.6, 0, 2.36), (3.2, .16, 2.6), MATS["lwhite"], .006)
    # three dials on the outside of the anteroom: corridor, anteroom, chamber
    P = at(-6.0, -4.95)
    P = at(-4.9, -5.36) @ T((0, -.10, 0)) if False else F @ T((-1.15, .05, 0))
    box(P, (-1.05, 0, 0), (1.05, .22, 2.45), MATS["lsteel"], .02), box(P, (-1.0, -.012, .92), (1.0, .02, 1.42), MATS["ldark"], .012), box(P, (-1.0, -.012, .12), (1.0, .02, .86), MATS["lwhite"], .010)
    screen(P @ T((0, -.03, 1.92)), "l_press", 1.55, 26)
    for i, (t, a) in enumerate((("CORRIDOR", -120), ("ANTEROOM", -120), ("CHAMBER", -120))):
        knob(P @ T((-.64 + i * .64, -.02, 1.19)), .105, a), text(P @ T((-.64 + i * .64, -.022, .955)), t, .042, MATS["lcove"], depth=.001)
    sign(P @ T((0, -.02, .49)), "l_neg", .62)
    # chamber: analyser with its card slot, two safety cabinets, stools, hoses for suits
    M = at(5.15, -4.75)
    box(M, (-.70, -.42, 0), (.70, .42, .88), MATS["lwhite"], .02), box(M, (-.72, -.44, .88), (.72, .44, .92), MATS["lsteel"], .008), box(M, (-.66, -.20, .92), (.66, .40, 1.95), MATS["lwhite"], .04), box(M, (-.68, -.21, 1.42), (.68, -.19, 1.44), MATS["lred"])
    screen(M @ T((-.22, -.24, 1.70)), "l_anal", .62, 12), cylinder(M @ T((.40, -.215, 1.68)) @ RX(90), .085, .04, MATS["lsteel"], .006, 32), cylinder(M @ T((.40, -.25, 1.68)) @ RX(90), .055, .01, MATS["black"], n=28), box(M, (.27, -.235, 1.22), (.53, -.19, 1.30), MATS["gold"], .006), box(M, (.30, -.240, 1.25), (.50, -.23, 1.265), MATS["black"])
    text(M @ T((.40, -.20, 1.56)), "STOCK", .045, MATS["ldark"], depth=.001), text(M @ T((.40, -.20, 1.33)), "CARD", .045, MATS["ldark"], depth=.001), lamp("SPOT", M @ Vector((.1, -1.6, 3.2)), 260, WHITE, .06, aim=M @ Vector((0, -.1, 1.2)), angle=50, blend=.6)
    cabinet(at(1.25, -4.95), 1.6), cabinet(at(3.05, -4.95), 1.6), LK.stool(1.3, -4.1), LK.stool(3.4, -3.9, True), coil(1.9, -3.4, H - .1, 1.1), coil(4.0, -2.6, H - .1, .9), coil(2.8, -1.4, H - .1, 1.3)
    LK.bench(at(3.2, -1.05, 0, 180), 3.6, .7, shelves=False), put("industrial_microscope", at(2.2, -1.05, .90, 190)), put("vintage_microscope", at(3.9, -1.0, .90, 160)) if False else None
    for i in range(5):
        lathe(at(2.9 + i * .16, -1.0 + .05 * (i % 2), .90), [(.03, 0), (.036, .02), (.036, .10), (.014, .14), (.014, .165), (0, .165)], MATS[("lfluid", "lglassT", "lamb")[i % 3]], 16)
    suit(at(-2.75, -4.7, .12, 12), "suity", 5), suit(at(-1.95, -4.75, .12, -8), "suitw", 6), box(at(0, 0), (-3.2, 4.72, 2.42), (-.5, 4.78, 2.47), MATS["lsteel"], .006)
    # west part: freezers, benches; east part: autoclave, sinks, trolley
    for i in range(3):
        freezer(at(-8.9 + i * .95, -4.95))
    LK.bench(at(-7.0, -.6), 3.0, .8), LK.bench(at(-7.0, .22, 0, 180), 3.0, .8, sink=True), LK.stool(-6.2, -1.6), LK.stool(-7.9, 1.3), LK.stool(-6.9, 1.6, True)
    put("industrial_microscope", at(-7.7, -.72, .90)), put("classic_laptop", at(-6.4, .30, .90, 170)), papers(-5.9, .35, .905, 3, .1, ("doc1", "doc2"))
    A.corpse("slump_medic", -7.15, 1.05, 180, pool=.4) if False else A.corpse("sit_medic", -9.4, .2, 90, pool=.8)
    M = E @ T((3.0, -.52, 0))
    box(M, (-.85, -.45, 0), (.85, .50, 2.2), MATS["lsteel"], .03), lathe(M @ T((0, -.45, 1.15)) @ RX(90), [(.55, 0), (.55, .06), (.50, .10), (.18, .15), (0, .15)], MATS["lwhite"], 48), box(M, (-.62, -.52, 1.92), (.62, -.45, 2.08), MATS["ldark"], .01)
    for i in range(8):
        cylinder(M @ T((.52 * math.cos(i * .785), -.56, 1.15 + .52 * math.sin(i * .785))) @ RX(90), .03, .06, MATS["lsteel"], n=12)
    text(M @ T((0, -.61, 1.12)), "STEAM", .11, MATS["ldark"], depth=.001), box(M, (-.55, -.525, 1.96), (-.35, -.518, 2.04), MATS["lamb"])
    LK.bench(E @ T((6.6, -.40, 0)), 3.0, .75, sink=True), put("tool_cart", (7.4, 1.0, 0, 40)) if False else None
    M = at(7.3, .6, 0, 25)
    for z in (.30, .80):
        box(M, (-.45, -.28, z), (.45, .28, z + .02), MATS["lsteel"], .006)
    for x in (-.42, .42):
        for y in (-.25, .25):
            tube([M @ Vector((x, y, .06)), M @ Vector((x, y, .92))], .012, MATS["lsteel"]), cylinder(M @ T((x, y, 0)), .03, .05, MATS["lrubber"], n=12)
    for i in range(8):
        lathe(M @ T((-.32 + i * .09, .05 * (i % 2), .82)), [(.02, 0), (.025, .015), (.025, .08), (.01, .11), (.01, .13), (0, .13)], MATS[("lglassT", "lfluid")[i % 2]], 14)
    LK.path([(-9.7, 4.1), (4.5, 4.1)], .7) if False else LK.path([(-9.0, 4.1), (4.4, 4.1)], .6)
    M = S @ T((13.2, -.40, 0))
    LK.bench(S @ T((14.6, -.42, 0)), 3.6, .78), sign(S @ T((9.4, -.03, 2.2)), "l_bsl", 2.2), LK.rack(S @ T((1.2, -.44, 0)), 2.0, .7), LK.rack(S @ T((2.06, -.44, 0)), 2.0, .7)
    A.garment(3.4, 2.3, "sheet", 30, .01, .8), papers(1.0, 2.6, .004, 7, .8, ("doc1", "doc2", "doc3")), A.trace(6.0, 2.4, "drag0", .6, 60, .006, 1.8), A.mark(F @ T((5.0, .02, 1.5)), "hands", .6, -4), A.glass_bits(-5.6, 1.7, 60, .3)
    for k, z in ((.12, 3.12), (.09, 3.2)):
        tube([at(-9.8, 5.1 - k, z).translation, at(9.8, 5.1 - k, z).translation], k * .8, MATS["lsteel" if k > .1 else "lteal"])


# ---------------------------------------------------------------- registration
def add(rid, name, fn, cams, walk, doors, items=(), examine=(), enemies=(), live=(), weather=WEAR, look=LOOK, floory=None, js="0"):
    reg(rid, name, fn, cams, walk, doors, items, examine, enemies, live, floory, js, weather, look, "rooms_bw_lab.py")


add("intake", "气闸和化学淋浴", room_intake, [((.55, 1.30, 8.75), (-.25, 1.15, 2.0), 34), ((-3.4, 1.6, -1.4), (.4, .95, -6.0), 32), ((.6, .8, -.6), (-.1, 1.05, 4.2), 34), ((3.5, 2.1, -8.6), (-1.4, .8, -3.4), 32), ((-3.1, 1.2, 8.7), (2.6, .9, 5.0), 32), ((-.6, 1.5, -5.9), (2.2, 1.2, -9.0), 38)],
    [[-1.4, 4.2, 2.3, 9], [-1.2, -1, 1.2, 4.2], [-3.9, -8.9, 3.9, -6.2], [-3.0, -6.2, -1.5, -1], [1.5, -6.2, 3.0, -1], [-3.0, -3.9, 3.0, -1]], [("h_cold", 0, 9, 180, 2.4), ("shaft", 0, -9, 0, 1.5)],
    [(2.0, 4.8, .0, "传送辊旁地上"), (3.4, -2.2, .47, "长凳上")], [(2.05, -8.8, "四个按钮：排净、关门、开门、冲淋，位置是乱的"), (-2.05, -8.8, "《入职须知》"), (-3.1, -3.4, "三十四双鞋，等着主人出来"), (0, -4.2, "前台：安全事故牌，零天")], [],
    ["四只按钮的亮圈：N 墙 x=1.75 1.95 2.15 2.35，y=1.27，z=-8.95", "淋浴水雾：x±1.2 z -1..4.2"], I.WEATHER["intake"], dict(LOOK, target=.14))
add("shaft", "中央竖井", room_shaft, [((1.75, 1.0, 8.05), (.9, 2.0, -2), 28), ((-2.6, 2.6, 7.4), (-7.2, .9, 1.0), 32), ((4.6, 2.4, -5.9), (7.6, .9, 1.4), 32), ((7.1, 1.65, -3.25), (.2, 1.15, -7.6), 32), ((-7.3, .9, -2.6), (-3.2, 1.1, -7.2), 34), ((-4.6, 1.5, -6.9), (-7.4, 1.0, -.6), 34), ((6.9, .9, 3.6), (2.2, 1.1, 7.6), 34)],
    LA._ring(), [("intake", 0, 8.2, 180, 1.5), ("lounge", -5.8, 5.8, 135, 1.5), ("cold", -8.2, 0, 90, 1.5), ("l_suit", -5.8, -5.8, 45, 1.5), ("control", 0, -8.2, 0, 1.5), ("voss", 5.8, 5.8, -135, 1.5)],
    [(7.2, -1.4, .93, "推床上")], [(0, 5.4, "竖井往下五层，中间是一棵十二年的橄榄树"), (4.2, -4.2, "栏杆断口：床单拧成的绳子，垂下去"), (8.0, 1.2, "员工电梯：门上的抓痕"), (-7.9, 1.8, "一排拖鞋：病人只进不出")], [(-3.0, -7.0), (6.8, 2.8)], ["防火闸 E/W（见 web/plan.js 的 rot 157.5 / 22.5）", "各门的读卡灯"], I.WEATHER["shaft"], dict(LOOK, target=.14))
add("lounge", "接待厅和餐厅", room_lounge, [((5.55, 1.05, 3.05), (-1.4, 1.0, .75), 32), ((-5.5, 1.9, 3.4), (-.8, .8, -1.6), 32), ((2.2, 1.2, -3.5), (-3.6, .95, -1.2), 34), ((-5.1, 1.7, -3.0), (-.6, 1.0, 1.6), 34), ((1.2, 1.6, 3.6), (5.4, 1.0, .6), 34)],
    I.WALK.get("lounge") or [[-5.6, -3.6, 5.6, 3.6]], [("shaft", 5.7, 1.6, -90, 1.5)], [(4.6, 3.3, .80, "餐具柜上"), (-3.0, .6, .77, "长桌上"), (-1.5, -3.2, 1.04, "登记台上"), (2.2, -2.6, .95, "咖啡台上")],
    [(-1.15, -3.2, "《餐厅意见簿》"), (2.0, 3.2, "整箱的瓶装水，一直堆到墙角"), (-5.5, .9, "灯箱照片：没有工厂以前的河"), (2.1, -2.9, "咖啡豆：星期二的归运输组")], [(-3.8, -1.6), (1.0, 2.4)], [], I.WEATHER["lounge"], dict(LOOK, target=.14, sat=.95))
add("voss", "阿瑟·克莱因的套间（存档）", room_voss, [((-3.55, 1.45, 2.55), (1.2, 1.05, -.8), 32), ((-1.6, 1.2, -2.2), (3.6, 1.1, -.2), 34), ((3.5, 2.0, 2.4), (-1.6, .8, -1.4), 32), ((1.2, 1.55, .5), (3.7, 1.35, -.55), 34), ((2.5, 1.65, -1.7), (-2.4, 1.0, 1.4), 34)],
    [[-3.0, -.7, 2.9, 1.7], [-2.4, -2.4, 2.4, -.7], [-3.0, .4, -1.0, 2.0]], [("shaft", -3.7, 1.2, 90, 1.5)], [(3.3, .75, .77, "桌上，台灯旁"), (1.5, 2.2, .5, "床上"), (-2.2, 2.2, .35, "没合上的箱子")],
    [(3.2, -.7, "终端：四位密码"), (3.7, -.3, "排放口曲线，红圈"), (3.3, .55, "录音机（存档）"), (3.2, -1.6, "打印机：红卡从这里出来"), (-1.5, -2.6, "一整面墙的瓶装水"), (3.1, .1, "他的计算器")], [], ["终端屏幕（登录后换图）", "打印机口的红卡"], I.WEATHER["voss"], dict(LOOK, target=.13, sat=.95))
add("cold", "样本冷库", room_cold, [((-7.55, 1.62, 3.45), (-1.0, .85, 1.2), 34), ((7.45, 1.45, -3.62), (-1.0, 1.0, -2.5), 34), ((-7.5, 1.1, -3.4), (-4.9, 1.05, .4), 34), ((7.5, 1.2, 3.5), (1.4, 1.0, 2.4), 34), ((-3.4, 1.7, -1.9), (-6.6, 1.0, .5), 34), ((1.6, .8, 3.5), (6.8, 1.1, 1.8), 36)],
    [[-7.4, -3.4, 7.5, -1.6], [-7.4, 1.6, 7.5, 3.3], [-7.2, -1.6, -6.1, 1.6], [-5.0, 1.45, 7.4, 1.7]], [("grow", 0, -3.6, 180, 1.5), ("shaft", 7.6, -2.6, -90, 1.5)], [(5.3, 3.3, .47, "长凳上"), (-6.9, 1.8, .92, "记录桌上")],
    [(-6.1, 0, "机械臂前的三排试管：9/20、9/28、9/29"), (-6.1, -.75, "屏幕：27 日事故后各批均为稀释液"), (-5.7, .95, "《R-1 入编记录》"), (.8, 1.6, "一只还亮着的抽屉：04"), (-7.6, 1.0, "温度盘：先清空走廊")], [(-2.0, -2.6), (4.0, -2.4), (2.0, 2.4)], ["机械臂夹取的试管", "三排试管（选 9/20）"], I.WEATHER["cold"], dict(LOOK, target=.14, sat=.9))
add("l_suit", "正压服更衣室", room_suit, [((-3.3, 1.2, 3.4), (.3, 1.0, -1.6), 32), ((3.3, 2.1, 3.4), (-1.0, .9, -1.2), 32), ((-3.3, 1.7, -2.4), (.9, .95, 1.4), 32), ((1.4, .8, -1.2), (-2.6, 1.15, -2.6), 34), ((-1.4, 1.5, -2.5), (-2.4, 1.05, 3.2), 34)],
    [[-3.3, -2.6, 1.6, 3.3], [1.6, -1.3, 2.8, .0], [1.6, 2.5, 3.0, 3.4]], [("shaft", 2.6, 3.5, 180, 1.5), ("grow", -3.4, 0, 90, 1.5)], [(1.75, .9, .48, "长凳上"), (2.9, 1.25, .5, "开着的柜子里")],
    [(-1.6, -2.7, "一排正压服，两个挂钩空着"), (-3.4, -2.0, "供气屏：两个人还在里面"), (2.6, -1.4, "化学淋浴：七分钟"), (2.9, .3, "便服、饭盒，等主人出来")], [(-1.8, -1.0), (-.4, 1.8)], ["正压服里的病人两名（会动）", "晃动的红色气管"])
add("control", "总控监控室", room_control, [((-6.2, 1.75, 1.35), (-2.0, 1.15, -1.3), 32), ((3.2, 2.0, -2.0), (-1.8, .95, .9), 34), ((-1.4, 1.0, 2.0), (4.4, 1.15, -.6), 34), ((-6.6, 1.9, -1.8), (-.4, .9, 1.4), 32), ((1.8, 1.5, -.4), (3.4, 1.15, 2.2), 32), ((.6, .8, -1.9), (-3.4, 1.0, 1.9), 34)],
    [[-6.5, .1, 3.1, 1.6], [-6.5, -1.4, -6.4, .1], [-1.7, -2.0, 3.3, 1.6], [-3.2, 1.6, -1.6, 2.2], [1.0, 1.6, 3.4, 1.8]], [("shaft", -2.4, 2.2, 180, 1.5), ("lab", -.6, -2.2, 0, 1.5), ("l_waste", 3.4, 1.05, 90, 1.5)], [(-3.4, -.2, .86, "控制台上")],
    [(-4.15, -.9, "河水读数：23:12 报警，取水闸开着"), (3.4, 1.9, "撤离名单：凯恩，不回收"), (1.5, 1.9, "《总部回电》，传真机"), (3.3, -1.2, "玻璃，对面站过一个人"), (1.6, -1.3, "没来得及走的操作员")], [], ["凯恩站在玻璃后面：(5.2,-1.2)，面朝西", "金卡门的灯"], look=dict(LOOK, target=.13))
add("grow", "培养槽大厅", room_grow, [((-1.9, 1.0, 8.5), (.9, 1.6, -1.0), 30), ((5.5, 2.2, 8.5), (-1.0, .9, 2.6), 32), ((-5.5, 3.1, -6.7), (.2, .8, .4), 32), ((1.5, .8, -3.5), (-1.0, 1.2, 4.2), 32), ((-1.4, 1.5, -2.6), (4.9, 1.0, -1.2), 32), ((-3.0, 1.7, 8.6), (-4.6, .9, 5.9), 34), ((-5.4, 2.9, -8.6), (3.6, 2.4, -7.4), 32), ((5.5, 1.1, 1.9), (-.6, 1.05, -2.6), 34)],
    [[-2.7, -3.7, 2.7, 8.6], [2.7, -2.2, 5.6, -.7], [-5.6, 6.4, 5.6, 8.6], [-1.0, -6.3, 1.0, -3.7], [-5.6, -8.6, 5.6, -6.4]], [("cold", 2.0, 8.7, 180, 1.5), ("l_suit", 5.7, -1.4, -90, 1.5), ("lab", 5.7, -7.4, -90, 1.5)], [(-3.8, -5.4, 0, "机柜旁地上"), (4.6, -8.2, 1.6, "平台上")],
    [(0, -2.4, "开关柱 A"), (0, .4, "开关柱 B"), (0, 3.2, "开关柱 C"), (0, 6.0, "开关柱 D"), (-4.6, 7.5, "409 号随身物品：记者证、采访本、胶卷"), (3.0, 4.95, "409 号槽：从里面打碎的")], [(-2.0, -.5), (2.0, 2.2), (-2.0, 4.4), (2.0, 6.6)],
    ["开关柱 A-D 的摇杆：(0,.66,-2.6/.2/3.0/5.8) 朝南", "四区的灯条：z=-3.3 -.55 2.2 4.95，x=±2.9，y=3.74", "槽里的液面和气泡"],
    floory=lambda x, z: 1.6 if z < -6.2 else max(0, min(1.6, 1.6 * (-3.77 - z) / 2.43)) if abs(x) < 1.05 and z < -3.77 else 0.0, js="z<-6.2?1.6:(Math.abs(x)<1.05&&z<-3.77?Math.max(0,Math.min(1.6,1.6*(-3.77-z)/2.43)):0)", look=dict(LOOK, target=.13))
add("lab", "四级负压实验舱", room_lab, [((-9.1, 1.75, 4.55), (-4.2, .95, .6), 32), ((-3.4, 1.2, 4.9), (-5.2, 1.2, -.9), 34), ((2.0, 1.0, 4.9), (-2.4, 1.2, -2.6), 32), ((9.5, 2.1, 5.1), (3.6, .95, 1.0), 32), ((-2.9, 1.5, -.8), (1.4, 1.1, -3.4), 30), ((.5, 1.7, -1.0), (5.0, 1.05, -4.4), 32), ((9.4, .9, -1.2), (3.6, 1.1, 3.6), 32), ((-9.5, 1.0, -1.9), (-4.4, 1.1, -3.2), 34)],
    [[-9.5, 1.8, 9.4, 4.9], [-9.4, -4.3, -8.7, 1.8], [-5.3, -4.9, -3.6, 1.8], [-8.7, -4.3, -5.3, -2.0], [-3.6, -.4, 9.0, 1.8], [6.5, -4.9, 8.3, -.4], [-3.1, -4.2, 0.0, -.6], [-2.2, -.6, -1.0, -.4], [.4, -4.3, 5.9, -1.6], [0.0, -3.4, .4, -2.4]],
    [("grow", -9.7, 4.1, 90, 1.5), ("control", 4.5, 5.2, 180, 1.5)], [(-6.6, .3, .92, "实验台上"), (3.4, -1.1, .92, "内舱的台子上"), (9.3, -1.2, .92, "水槽边")],
    [(-4.55, -.3, "三只旋钮：走廊、前室、内舱"), (-4.55, -.3, "《负压舱值班表》"), (5.15, -4.1, "分析仪：放入原液，吐出金卡"), (.2, -2.9, "内舱门"), (1.3, -4.4, "安全柜，灯还亮着")], [(-6.5, 3.2), (7.4, 2.6)], ["三只旋钮：(-5.19/-4.55/-3.91, 1.19, -.5) 朝南", "内舱门扇：x=.2 z -3.5..-2.3，滑动", "分析仪吐出的金卡 (5.55,1.26,-4.98)"])
