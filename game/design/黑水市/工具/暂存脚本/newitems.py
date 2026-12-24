# ---------------------------------------------------------------- Blackwater: medicine, tools, cards, tapes
def ring_(r_, w, mat, M=I4, squash=1.0):
    return tube([M @ Vector((r_ * math.cos(t), 0, r_ * squash * math.sin(t))) for t in (math.pi * 2 * i / 48 for i in range(49))], w, MATS[mat])


def colour(name, c, rough=.45, emit=0, coat=.3):
    plain(name, c, rough, emit=emit) if emit else plain(name, c, rough, coat=coat)
    return name


def decal(name, w, h, draw, R, z0, z1, M=I4, half=62):
    """Label bent round an upright bottle of radius R."""
    lab, n = label(name, w, h, draw, .4), 28
    o = mesh("band", [(R * math.sin(a), -R * math.cos(a), z) for a in (math.radians(-half + 2 * half * i / n) for i in range(n + 1)) for z in (z0, z1)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], M, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = ((lp.vertex_index // 2) / n, lp.vertex_index % 2)


def gauze_roll(M=I4, mat="gauze", R=3.0, h=6.0, tail=7.0):
    """Roll of bandage standing on end, its loose end lying in front."""
    prof = [(.7, 0), (R, 0), (R + .06, .15), (R + .06, h - .15), (R, h), (.7, h), (.7, 0)]
    turned(M, prof, mat, 56)
    pts = [Vector(((.75 + (R - .75) * t / 130) * math.cos(t * .27), (.75 + (R - .75) * t / 130) * math.sin(t * .27), h + .03)) for t in range(131)]
    tube([M @ p for p in pts], .045, MATS["gauzedark"])
    for k in range(9):
        ring = [M @ Vector(((R + .07) * math.cos(a), (R + .07) * math.sin(a), .4 + k * (h - .8) / 8)) for a in (i * math.pi / 24 for i in range(49))]
        tube(ring, .018, MATS["gauzedark"])
    n = 18
    v = []
    for i in range(n + 1):
        t = i / n
        x, y = (R * math.sin(t * 5) , -R * math.cos(t * 5)) if t < .18 else (R * math.sin(.9) + tail * (t - .18), -R * math.cos(.9) - 2.4 * math.sin((t - .18) * 2.2))
        v += [(x, y, .1 + .5 * math.sin(t * 9) * t), (x + .2 * t, y - .5 * t, h * (1 - .25 * t) + .2 * math.sin(t * 7))]
    mesh("tail", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], M, MATS[mat], True)


def cross(d, x, y, s, fill):
    d.rectangle([x - s, y - s // 3, x + s, y + s // 3], fill=fill), d.rectangle([x - s // 3, y - s, x + s // 3, y + s], fill=fill)


def bandage():
    gauze_roll()
    for x in (-1.2, .6):
        box(T((x, -3.1, 3.0)), (-.5, -.12, -.25), (.5, .05, .25), MATS["nickel"], .05)


def antiseptic(M=I4):
    turned(M, [(0, 0), (2.9, 0), (3.1, .3), (3.1, 8.2), (2.8, 9.2), (1.3, 10.4), (1.25, 11.2), (0, 11.2)], "amberglass", 48), turned(M, [(0, .3), (2.8, .3), (2.8, 6.8), (0, 6.8)], "amberfluid", 40), turned(M @ T((0, 0, 11.0)), [(0, 0), (1.65, 0), (1.65, 2.0), (1.5, 2.2), (0, 2.2)], "white", 32)
    for i in range(18):
        a = i * math.pi / 9
        box(M @ T((1.65 * math.cos(a), 1.65 * math.sin(a), 11.2)) @ RZ(i * 20), (-.05, -.09, 0), (.08, .09, 1.7), MATS["white"])
    def art(d):
        d.rectangle([0, 0, 640, 400], fill=(228, 222, 204)), d.rectangle([0, 0, 640, 74], fill=(150, 34, 24)), cross(d, 92, 200, 52, (150, 34, 24)), d.text((400, 190), "消毒药水", font=F("serif_sc", 92), fill=(44, 34, 28), anchor="mm"), d.text((400, 286), "FOR WOUNDS ONLY", font=F("type", 38), fill=(44, 34, 28), anchor="mm"), d.text((320, 352), "CITY HEALTH STORES", font=F("type", 28), fill=(110, 80, 60), anchor="mm")
    decal("antiseptic", 640, 400, art, 3.14, 1.4, 6.9, M)


def tablets(M=I4):
    """Foil strip of ten, three already pressed out, in front of its carton."""
    def art(d):
        d.rectangle([0, 0, 640, 360], fill=(222, 226, 214)), d.rectangle([0, 0, 640, 70], fill=(38, 84, 150)), d.text((330, 170), "解毒片", font=F("serif_sc", 108), fill=(30, 40, 60), anchor="mm"), d.text((320, 268), "10 TABLETS", font=F("type", 44), fill=(38, 84, 150), anchor="mm")
    lab = label("tabletbox", 640, 360, art)
    C = M @ T((0, 2.4, 0)) @ RZ(6)
    box(C, (-5.2, -1.1, 0), (5.2, 1.1, 5.9), MATS["paperw"], .08), quad(C @ T((0, -1.12, 2.95)), 10.3, 5.8, lab)
    S = M @ T((-.4, -1.2, .4)) @ RZ(-9) @ RX(-24)
    box(S, (-4.6, -.05, 0), (4.6, .05, 3.9), MATS["foil"], .03)
    for i in range(10):
        P = S @ T((-3.6 + (i % 5) * 1.8, -.05, 1.05 + 1.8 * (i // 5))) @ RX(90)
        if i in (2, 3, 8):
            cylinder(P, .56, .03, MATS["black"], n=20)
        else:
            turned(P, [(.68, 0), (.62, .28), (.4, .42), (0, .46)], "bluepill", 24)


def kit_box(name, col, cn, extra):
    """Open tin with its contents standing in it: what two or three things become when combined."""
    M = I4
    c = colour("kit" + name, tuple((v / 255) ** 2.2 for v in col), .4)
    for lo, hi in (((-6, -3.6, 0), (6, 3.6, .3)), ((-6, -3.6, 0), (6, -3.3, 4.2)), ((-6, 3.3, 0), (6, 3.6, 4.2)), ((-6, -3.6, 0), (-5.7, 3.6, 4.2)), ((5.7, -3.6, 0), (6, 3.6, 4.2))):
        box(M, lo, hi, MATS[c], .08)
    L_ = T((0, 3.6, 4.2)) @ RX(14)
    box(L_, (-6, 0, 0), (6, .3, 7.0), MATS[c], .08)
    def art(d):
        d.rectangle([0, 0, 640, 230], fill=(232, 228, 212)), cross(d, 90, 115, 60, (168, 30, 22)), d.text((390, 88), cn, font=F("serif_sc", 84), fill=(40, 36, 32), anchor="mm"), d.text((390, 176), "FIELD DRESSING", font=F("type", 36), fill=(90, 70, 56), anchor="mm")
    quad(M @ T((0, -3.62, 2.1)), 10.6, 3.7, label("kitlab" + name, 640, 230, art))
    def art2(d):
        d.rectangle([0, 0, 640, 360], fill=col), cross(d, 320, 180, 120, (232, 228, 212))
    quad(L_ @ T((0, -.02, 3.5)), 11, 6.2, label("kitlid" + name, 640, 360, art2))
    extra()


def pressure():
    gauze_roll(T((-2.6, .6, 0)), R=2.7, h=5.6, tail=4), gauze_roll(T((3.2, 1.2, 0)) @ RZ(20), R=2.5, h=5.0, tail=2.5)
    P = T((.4, -3.6, .1)) @ RZ(8)
    box(P, (-3.6, -1.8, 0), (3.6, 1.8, 1.1), MATS["gauze"], .45), box(P, (-4.8, -.7, .35), (4.8, .7, .75), MATS["straptan"], .1), box(P, (-.8, -.9, .7), (.8, .9, 1.35), MATS["nickel"], .1)


def woundkit():
    kit_box("GR", (128, 30, 24), "清创包", lambda: (gauze_roll(T((-3.2, .4, .3)), R=2.1, h=5.6, tail=.5), antiseptic(T((2.6, .3, .3)) @ Matrix.Scale(.62, 4)), tube([Vector((.0, -1.6, .4)), Vector((.3, -1.4, 6.4))], .14, MATS["nickel"]), tube([Vector((.5, -1.6, .4)), Vector((.45, -1.4, 6.4))], .14, MATS["nickel"])))


def antidote_wrap():
    gauze_roll(T((-1.6, .9, 0)), R=2.8, h=6.0, tail=5), tablets(T((2.2, -2.6, 0)) @ Matrix.Scale(.62, 4))


def fullkit():
    kit_box("GRB", (34, 92, 66), "全效包", lambda: (gauze_roll(T((-3.6, .5, .3)), R=1.9, h=5.4, tail=.4), antiseptic(T((.4, .4, .3)) @ Matrix.Scale(.56, 4)), tablets(T((3.6, .8, .6)) @ Matrix.Scale(.42, 4)), tube([Vector((2.0, -1.8, .4)), Vector((2.4, -1.5, 6.0))], .3, MATS["vial"])))


def injector():
    """Spring-loaded first aid pen, cap at the right."""
    A_ = T((-8, 0, 0)) @ RY(90)
    turned(A_, [(0, 0), (1.15, 0), (1.25, .2), (1.25, 1.0), (1.05, 1.1), (1.05, 1.5), (1.5, 1.6), (1.6, 1.9), (1.6, 11.2), (1.45, 11.5), (0, 11.5)], "penwhite", 48), turned(A_, [(1.62, 2.6), (1.68, 2.7), (1.68, 3.3), (1.62, 3.4)], "enamelred", 48), turned(A_ @ T((0, 0, 11.4)), [(1.3, 0), (1.45, .2), (1.35, 3.6), (1.0, 4.4), (0, 4.6)], "enamelred", 40), turned(A_, [(0, -.5), (.7, -.5), (.8, -.3), (.8, 0), (0, 0)], "enamelred", 32)
    box(T((2.0, -1.58, 0)), (-1.4, -.06, -.45), (1.4, .1, .45), MATS["amberfluid"], .1)
    def art(d):
        d.rectangle([0, 0, 640, 260], fill=(232, 230, 220)), cross(d, 80, 130, 56, (168, 30, 22)), d.text((380, 98), "急救针", font=F("serif_sc", 104), fill=(40, 36, 34), anchor="mm"), d.text((380, 200), "PRESS TO THIGH  10 s", font=F("type", 34), fill=(120, 40, 30), anchor="mm")
    lab, n = label("pen", 640, 260, art, .3), 20
    o = mesh("band", [(x, -1.64 * math.cos(a), 1.64 * math.sin(a)) for a in (math.radians(-58 + 116 * i / n) for i in range(n + 1)) for x in (-4.3, .4)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], I4, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = (lp.vertex_index % 2, (lp.vertex_index // 2) / n)
    box(T((-1.0, 0, 1.6)), (-2.6, -.3, 0), (2.4, .3, .22), MATS["nickel"], .06)


def cassette(M=I4, cn="空白", en="C-60", col=(214, 204, 176), ink=(40, 34, 30), shell="gundark"):
    box(M, (-5.0, -.45, -3.2), (5.0, .45, 3.2), MATS[shell], .18), box(M, (-3.6, -.62, -3.2), (3.6, .62, -1.9), MATS[shell], .12)
    def art(d):
        d.rectangle([0, 0, 640, 360], fill=col), d.rectangle([0, 0, 640, 40], fill=(168, 44, 30)), d.rectangle([0, 48, 640, 60], fill=(206, 140, 40)), d.text((320, 116), cn, font=F("serif_sc", 74), fill=ink, anchor="mm"), d.text((320, 322), en, font=F("type", 40), fill=ink, anchor="mm")
        for y in (176,):
            d.line([60, y, 580, y], fill=(120, 110, 96), width=2)
    quad(M @ T((0, -.47, .75)), 8.8, 4.2, label("cas" + en.replace(" ", "")[:8], 640, 360, art))
    box(M, (-2.4, -.52, -.45), (2.4, -.46, .75), MATS["black"], .06)
    for x in (-1.6, 1.6):
        turned(M @ T((x, -.50, .15)) @ RX(90), [(.42, 0), (.62, 0), (.62, .06), (.42, .06)], "white", 24)
        for i in range(6):
            box(M @ T((x, -.52, .15)) @ RY(i * 60), (-.05, -.05, .26), (.05, .02, .44), MATS["white"])
    for x in (-4.6, 4.6):
        for z in (-2.8, 2.8):
            cylinder(M @ T((x, -.45, z)) @ RX(90), .2, .05, MATS["nickel"], n=12)


def video(cn, en, col=(222, 214, 190), pencil=None):
    M = I4
    box(M, (-9.4, -1.25, -5.1), (9.4, 1.25, 5.1), MATS["gundark"], .2)
    for x in (-4.4, 4.4):
        cylinder(M @ T((x, -1.22, .3)) @ RX(90), 2.3, .06, MATS["black"], n=40), turned(M @ T((x, -1.26, .3)) @ RX(90), [(.8, 0), (1.25, 0), (1.25, .1), (.8, .1)], "white", 28), cylinder(M @ T((x, -1.24, .3)) @ RX(90), 1.9 if x < 0 else 1.5, .04, MATS["inkribbon"], n=36)
    def art(d):
        d.rectangle([0, 0, 720, 300], fill=col), d.rectangle([0, 0, 720, 36], fill=(30, 74, 120)), d.text((360, 128), cn, font=F("serif_sc", 82 if len(cn) < 8 else 62), fill=(34, 30, 28), anchor="mm"), d.text((360, 232), en, font=F("type", 48), fill=(34, 30, 28), anchor="mm")
        if pencil:
            d.text((650, 276), pencil, font=F("type", 30), fill=(120, 116, 110), anchor="mm")
    quad(M @ T((0, -1.36, .3)), 8.2, 4.0, label("vid" + "".join(c for c in en if c.isalnum()), 720, 300, art)), box(M, (-9.4, -1.32, 3.9), (9.4, -1.2, 5.1), MATS["gun"], .06)


def card(cn, en, band, no, person=True, stain=False):
    """Access card: colour band, portrait, chip; `stain` eats into the print."""
    def art(d):
        d.rectangle([0, 0, 640, 400], fill=(214, 216, 208)), d.rectangle([0, 0, 640, 92], fill=band), d.text((26, 46), cn, font=F("serif_sc", 58), fill=(240, 238, 226), anchor="lm"), d.text((614, 48), en, font=F("type", 32), fill=(240, 238, 226), anchor="rm")
        if person:
            d.rectangle([34, 122, 204, 340], fill=(126, 132, 130)), d.ellipse([84, 156, 154, 238], fill=(58, 54, 52)), d.pieslice([54, 242, 184, 430], 180, 360, fill=(40, 44, 50)), d.rectangle([34, 341, 204, 400], fill=(214, 216, 208))
        d.rectangle([250, 130, 330, 192], fill=(196, 160, 74)), d.line([290, 130, 290, 192], fill=(120, 90, 30), width=3), d.line([250, 161, 330, 161], fill=(120, 90, 30), width=3), d.text((250, 236), no, font=F("type", 42), fill=(40, 42, 44), anchor="lm")
        q = random.Random(no)
        x = 250
        while x < 600:
            w = q.randrange(2, 9)
            d.rectangle([x, 280, x + w, 350], fill=(30, 30, 32))
            x += w + q.randrange(3, 9)
        if stain:
            for _ in range(60):
                x, y, s = q.gauss(170, 110), q.gauss(230, 80), q.uniform(10, 46)
                d.ellipse([x - s, y - s * .8, x + s, y + s * .8], fill=q.choice(((168, 150, 96), (196, 182, 136), (150, 128, 84))))
    def back(d):
        d.rectangle([0, 0, 640, 400], fill=(196, 198, 190)), d.rectangle([0, 46, 640, 136], fill=(20, 18, 18)), d.rectangle([0, 340, 640, 400], fill=band)
    front, rear = label("card" + no.replace(" ", ""), 640, 400, art, .25), label("cardb" + no.replace(" ", ""), 640, 400, back, .25)
    box(I4, (-8.1, -.12, -5.1), (8.1, .12, 5.1), MATS["wax"], .10), quad(T((0, -.13, 0)), 16.0, 10.0, front), quad(RZ(180) @ T((0, -.13, 0)), 16.0, 10.0, rear)


def word_card():
    """Folded word list: three columns too small to read, one line underlined."""
    def art(d):
        d.rectangle([0, 0, 480, 640], fill=(222, 212, 180)), d.text((240, 44), "译 码 卡", font=F("serif_sc", 46), fill=(60, 24, 18), anchor="mm"), d.line([30, 78, 450, 78], fill=(60, 24, 18), width=4)
        q = random.Random(2)
        for i in range(15):
            for x, k in ((36, i + 1), (252, i + 16)):
                d.text((x, 108 + i * 34), f"{k:02}  " + "".join(q.choice("ABCDEFGHIKLMNORST") for _ in range(q.randrange(4, 8))) if k != 30 else "30  HEARTH", font=F("type", 25), fill=(50, 40, 34), anchor="lm")
        d.line([248, 600, 440, 600], fill=(170, 30, 20), width=4)
    lab = label("wordcard", 480, 640, art, .8)
    n = 12
    f = lambda x: -.9 * math.sin((x + 6) / 12 * math.pi) * .6 + .25 * math.sin(x * 1.3)
    for s in (0, .1):
        o = mesh("sheet", [(x, f(x) + s, z) for x in (-6 + 12 * i / n for i in range(n + 1)) for z in (-8, 8)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], I4, MATS[lab if not s else "wax"], True)
        uv = o.data.uv_layers.new(name="UVMap")
        for lp in o.data.loops:
            uv.data[lp.index].uv = ((lp.vertex_index // 2) / n, lp.vertex_index % 2)
    box(T((0, -.6, 7.6)), (-1.0, -.3, -.9), (1.0, .8, 1.2), MATS["nickel"], .15)


def smg():
    extrude([(-11, -1.6), (14, -1.6), (14, 1.9), (13, 2.5), (-10, 2.5), (-11, 1.8)], 3.4, "gun", bevel=.35), extrude([(-5.6, -1.6), (-1.6, -1.6), (-2.8, -9.8), (-7.0, -9.4)], 2.8, "gundark", bevel=.5)
    extrude([(4.0, -1.4), (7.0, -1.4), (6.7, -8.0), (6.0, -15.6), (3.2, -15.2), (4.0, -8.0)], 2.0, "gun", bevel=.2)
    for i in range(5):
        box(T((5.0 - .1 * i, 0, -5 - i * 2)), (-1.4, -1.06, -.12), (1.5, 1.06, .12), MATS["gundark"])
    turned(T((14, 0, .6)) @ RY(90), [(0, 0), (1.5, 0), (1.5, 4.4), (1.2, 4.6), (.75, 4.6), (.75, 9.6), (.95, 9.7), (.95, 11.2), (.45, 11.2), (.45, 9), (0, 9)], "gundark", 32)
    for i in range(5):
        for a in (0, 60, 120, 180, 240, 300):
            cylinder(T((15 + i * .75, 0, .6)) @ RX(a) @ T((0, 0, 1.45)), .2, .12, MATS["black"], n=10)
    for z in (1.6, -.8):
        tube([Vector((-11, 0, z)), Vector((-22, 0, z - .8))], .32, MATS["steelw"])
    box(T((-22.4, 0, -.8)), (-.6, -1.3, -4.6), (.4, 1.3, 2.6), MATS["rubber"], .3), box(I4, (-8, -.5, 2.4), (-6.6, .5, 3.7), MATS["gundark"], .1), box(I4, (11.4, -.3, 2.4), (12.2, .3, 4.0), MATS["gundark"], .08), box(I4, (-1, -1.75, .1), (5, -1.6, 1.4), MATS["black"], .1), cylinder(T((1.5, -1.6, 1.8)) @ RX(90), .45, 1.2, MATS["steelw"], n=20)
    tube([Vector(p) for p in ((-1.6, 0, -1.6), (-1.0, 0, -4.4), (1.8, 0, -4.8), (3.6, 0, -1.7))], .28, MATS["gun"]), extrude([(.2, -1.6), (1.0, -1.6), (.7, -3.8), (.2, -3.9)], .5, "steelw", bevel=.08)


def harpoon(M=I4, L=30.0):
    turned(M @ RY(90), [(0, 0), (.42, 0), (.42, L), (.6, L + .1), (.6, L + 1.2), (.35, L + 3.0), (0, L + 4.6)], "steelclean", 24)
    for a in (0, 180):
        extrude([(L + 1.0, .5), (L - 3.4, 2.0), (L - 3.0, 1.4), (L + .2, .3)], .3, "steelw", M @ RX(a), .05)
    for i in range(6):
        turned(M @ T((1.2 + i * .5, 0, 0)) @ RY(90), [(.44, 0), (.5, .1), (.44, .2)], "gundark", 20)


def spear():
    tube([Vector((-24, 0, .6)), Vector((22, 0, .6))], 1.1, MATS["enamelyel"]), harpoon(T((-8, 0, 2.3)), 34), extrude([(-22, -.6), (-14, -.6), (-12.5, -2.2), (-15.4, -10), (-19.6, -9.4), (-18.2, -2.6), (-22, -2.4)], 2.8, "gundark", bevel=.6)
    tube([Vector(p) for p in ((-13.4, 0, -1.6), (-12.8, 0, -5), (-9.2, 0, -5.2), (-8.4, 0, -.4))], .3, MATS["gun"]), extrude([(-11.8, -.6), (-11.0, -.6), (-11.4, -3.8), (-12.0, -3.8)], .5, "steelw", bevel=.06)
    box(T((21, 0, .6)), (-1.6, -1.7, -1.7), (1.2, 1.7, 2.8), MATS["gundark"], .4)
    for s in (-1, 1):
        tube([Vector((21, s * 1.4, 1.6)), Vector((8, s * 1.9, 2.3)), Vector((-6.8, s * .4, 2.6))], .38, MATS["rubber"])
    extrude([(-34, -2.6), (-32.8, 2.4), (-24, 1.7), (-24, -.6), (-31.2, -3.0)], 2.4, "gundark", bevel=.5), turned(T((4, 0, -2.4)) @ RX(90) @ T((0, 0, -1.6)), [(0, 0), (2.2, 0), (2.2, .4), (1.1, .5), (1.1, 2.7), (2.2, 2.8), (2.2, 3.2), (0, 3.2)], "gun", 32), turned(T((4, 0, -2.4)) @ RX(90) @ T((0, 0, -1.0)), [(1.1, 0), (1.8, 0), (1.8, 2), (1.1, 2)], "white", 32)


def spears():
    for i, (x, z, a) in enumerate(((0, 0, 8), (.6, 1.5, 3), (-1.0, 3.0, 12), (.3, 4.4, 6))):
        harpoon(T((x - 14, i * .7, z - 2)) @ RY(-a), 26)
    for x in (-8, 2):
        box(T((x, .9, .7)) @ RY(-7), (-.7, -1.7, -3.1), (.7, 2.2, 3.4), MATS["straptan"], .5)


def flash():
    turned(I4, [(0, 0), (2.3, 0), (2.5, .2), (2.5, .9), (2.2, 1.0), (2.2, 9.6), (2.5, 9.7), (2.5, 10.4), (2.3, 10.6), (1.2, 10.7), (1.2, 11.6), (0, 11.6)], "gun", 48)
    for z in (2.2, 4.0, 5.8, 7.6):
        for a in range(6):
            cylinder(RZ(a * 60 + (z > 4) * 30) @ T((0, -2.18, z + .4)) @ RX(90), .48, .06, MATS["black"], n=18)
    turned(I4, [(2.22, 8.9), (2.26, 8.9), (2.26, 9.4), (2.22, 9.4)], "bluepill", 48), box(T((0, 0, 11.4)), (-1.0, -.9, 0), (1.4, .9, 1.4), MATS["steelw"], .2), tube([Vector((1.0, 0, 12.6)), Vector((2.6, 0, 12.2)), Vector((3.2, 0, 10.6)), Vector((3.2, 0, 4.4))], .3, MATS["steelw"]), ring_(1.3, .14, "nickel", T((-2.3, 0, 12.0))), tube([Vector((-1.1, 0, 12.0)), Vector((.8, 0, 12.0))], .13, MATS["nickel"])


def pouch():
    box(I4, (-7, -2.6, 0), (7, 2.6, 8.4), MATS["canvas"], 1.3), box(I4, (-7.1, -3.0, 4.2), (7.1, 2.7, 9.0), MATS["canvas"], 1.1), box(I4, (-5, -3.6, .9), (5, -2.4, 4.9), MATS["canvasd"], .7)
    for z in (5.0,):
        tube([Vector((-5.6 + i * 1.12, -3.08, z + .1 * math.sin(i))) for i in range(11)], .13, MATS["nickel"])
    for s in (-1, 1):
        box(T((s * 7, 0, 5.4)), (-.2, -.5, -1.6), (.5, .7, 1.6), MATS["nickel"], .2), tube([Vector((s * 7, .4, 5.4)), Vector((s * 10, 2.4, 6.0)), Vector((s * 9.4, 6.2, 6.6)), Vector((s * 3, 8.4, 6.9)), Vector((0, 8.6, 6.9))], .55, MATS["canvasd"])
    box(I4, (-1.3, -3.7, 5.0), (1.3, -3.0, 7.0), MATS["gundark"], .25)


def crowbar():
    pts = [(-17, 0, 1.4), (-15.2, 0, .3), (-12, 0, 0), (0, 0, 0), (10, 0, 0), (13.6, 0, .3), (16.0, 0, 1.9), (16.8, 0, 4.4), (15.6, 0, 6.8), (13.2, 0, 7.8)]
    tube([Vector(p) for p in pts], .85, MATS["crowred"], 14) if False else tube([Vector(p) for p in pts], .85, MATS["crowred"])
    extrude([(-20.2, 3.4), (-17.0, .5), (-16.0, 1.6), (-20.0, 3.7)], 2.0, "steelw", bevel=.12)
    for s in (-1, 1):
        extrude([(13.6, 7.0), (13.4, 8.7), (9.8, 8.6), (9.4, 8.2)], .65, "steelw", T((0, s * .62, 0)), .1)
    for i in range(12):
        turned(T((-7 + i * .85, 0, 0)) @ RY(90 + (4 if i % 2 else -4)), [(.86, 0), (1.0, .1), (1.0, .7), (.86, .8)], "wax", 20)


def wire_cutter():
    for s in (-1, 1):
        tube([Vector((3, 0, s * .4)), Vector((-1, 0, s * 1.4)), Vector((-6, 0, s * 2.6)), Vector((-13, 0, s * 2.2))], .95, MATS["enamelyel"]), extrude([(2.0, s * .1), (2.6, s * 1.7), (6.2, s * 1.4), (9.6, s * .25), (9.0, s * .05)], .8, "gun", bevel=.1), extrude([(4.2, s * .06), (4.8, s * .55), (9.0, s * .16), (9.5, s * .04)], .5, "edge", bevel=.03)
        for i in range(5):
            turned(T((-6 - i * 1.2, 0, s * (2.6 - .07 * i))) @ RY(90), [(.96, 0), (1.12, .15), (1.12, .5), (.96, .65)], "gundark", 20)
    cylinder(T((3.0, .7, 0)) @ RX(90), 1.1, 1.4, MATS["nickel"], .1, 28), cylinder(T((3.0, -.7, 0)) @ RX(90), .5, .15, MATS["gundark"], n=6)


def chip(letter, col):
    """Moulded key block with gold contacts and a big letter."""
    m = colour("chip" + letter, col, .4)
    box(I4, (-3.6, -1.1, -2.6), (3.6, 1.1, 5.0), MATS[m], .45), box(I4, (-2.8, -.35, -6.0), (2.8, .35, -2.4), MATS["chipgreen"], .08)
    for i in range(7):
        box(I4, (-2.45 + i * .72, -.40, -5.8), (-2.05 + i * .72, .40, -3.0), MATS["brass"], .03)
    box(I4, (-2.6, -1.2, -1.6), (2.6, -1.0, 2.6), MATS["gundark"], .15), text(T((0, -1.24, .55)), letter, 3.4, MATS["white"], depth=.06), box(I4, (-2.4, -1.2, 3.3), (-1.4, -1.05, 3.9), MATS["ledred"], .05), text(T((.9, -1.14, 3.6)), "BRIDGE", .7, MATS["white"], depth=.03)
    ring_(1.0, .16, "nickel", T((0, 0, 5.7)))


def bottle(name, cn, en, glass, fluid, cap, lab, level=.7, h=8.0):
    turned(I4, [(0, 0), (2.3, 0), (2.5, .25), (2.5, h - 1.6), (2.2, h - .8), (1.2, h), (1.2, h + .9), (0, h + .9)], glass, 48), turned(I4, [(0, .3), (2.25, .3), (2.25, .3 + (h - 2) * level), (0, .3 + (h - 2) * level)], fluid, 40), turned(T((0, 0, h + .5)), [(0, 0), (1.55, 0), (1.55, 1.3), (1.4, 1.5), (0, 1.5)], cap, 32)
    def art(d):
        d.rectangle([0, 0, 640, 380], fill=(230, 226, 210)), d.rectangle([0, 0, 640, 70], fill=lab), d.text((320, 180), cn, font=F("serif_sc", 112 if len(cn) < 4 else 88), fill=(36, 32, 30), anchor="mm"), d.text((320, 306), en, font=F("type", 42), fill=lab, anchor="mm")
    decal("btl" + name, 640, 380, art, 2.54, 1.2, 5.3)


def vial(name, cn, en, fluid, cap, lab, fill=.62):
    """Slim stoppered tube standing in a small steel clip."""
    turned(I4, [(0, 0), (.9, .15), (1.35, .8), (1.35, 11.0), (1.5, 11.2), (1.5, 11.7), (1.2, 11.7)], "vial", 40), turned(I4, [(0, .3), (.8, .4), (1.2, .95), (1.2, .5 + 10 * fill), (0, .5 + 10 * fill)], fluid, 36), turned(T((0, 0, 11.0)), [(0, 0), (1.25, 0), (1.3, .7), (1.75, .75), (1.75, 2.3), (1.5, 2.6), (0, 2.6)], cap, 32)
    def art(d):
        d.rectangle([0, 0, 420, 520], fill=(232, 228, 214)), d.rectangle([0, 0, 420, 80], fill=lab), d.text((210, 210), cn, font=F("serif_sc", 120 if len(cn) < 3 else 92 if len(cn) < 4 else 72), fill=(36, 32, 30), anchor="mm"), d.text((210, 340), en, font=F("type", 52), fill=(60, 50, 44), anchor="mm")
        for i in range(12):
            d.rectangle([60 + i * 26, 410, 66 + i * 26 + (i * 7) % 11, 480], fill=(40, 36, 34))
    decal("vial" + name, 420, 520, art, 1.38, 4.4, 9.4, half=80)
    turned(I4, [(1.40, 2.4), (1.62, 2.4), (1.62, 3.2), (1.40, 3.2)], "nickel", 36), turned(T((0, 0, -.5)), [(0, 0), (2.3, 0), (2.4, .2), (2.4, .7), (1.2, 1.0), (0, 1.0)], "steelclean", 40)
    for a in (40, 160, 280):
        tube([RZ(a) @ Vector((1.6, 0, 2.8)), RZ(a) @ Vector((2.1, 0, 1.6)), RZ(a) @ Vector((2.0, 0, .2))], .13, MATS["nickel"])


def ampoule():
    """Sedative: one brown snap ampoule in its foam bed."""
    box(T((0, 0, -1.1)), (-6.6, -2.6, -1.4), (6.6, 2.6, 0), MATS["foamgrey"], .3)
    M = T((-5.0, 0, 0)) @ RY(90)
    turned(M, [(0, 0), (1.1, .1), (1.3, .4), (1.3, 6.4), (.95, 7.1), (.55, 7.4), (.6, 7.9), (.8, 8.6), (.5, 9.8), (.2, 10.4), (0, 10.5)], "amberglass", 40), turned(M, [(0, .3), (1.05, .4), (1.05, 5.4), (0, 5.4)], "amberfluid", 32), turned(M, [(.58, 7.35), (.63, 7.45), (.58, 7.55)], "white", 30)
    def art(d):
        d.rectangle([0, 0, 640, 300], fill=(226, 224, 210)), d.text((320, 110), "镇静剂", font=F("serif_sc", 120), fill=(60, 30, 80), anchor="mm"), d.text((320, 232), "WARD 3  -  N. HASKELL", font=F("type", 42), fill=(60, 30, 80), anchor="mm")
    lab, n = label("amp", 640, 300, art, .3), 20
    o = mesh("band", [(x, -1.33 * math.cos(a), 1.33 * math.sin(a)) for a in (math.radians(-20 + 100 * i / n) for i in range(n + 1)) for x in (-4.3, 1.0)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], I4, MATS[lab], True)
    uv = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops:
        uv.data[lp.index].uv = (lp.vertex_index % 2, (lp.vertex_index // 2) / n)


def wedding_ring():
    turned(RX(78), [(.92, -.28), (1.10, -.28), (1.16, -.14), (1.18, 0), (1.16, .14), (1.10, .28), (.92, .28), (.90, 0), (.92, -.28)], "ringgold", 96)
    text(T((0, -.02, -1.02)), "", .1, MATS["black"]) if False else None
    for i in range(9):
        a = math.radians(60 + i * 7.5)
        box(RX(78) @ RZ(math.degrees(a)) @ T((.905, 0, 0)), (-.012, -.02, -.10 + .04 * (i % 2)), (.01, .02, .10), MATS["keybrass"])


def canister():
    """K stock in its cold flask: steel jacket, frosted window, carrying loop, two latches."""
    turned(I4, [(0, 0), (4.0, 0), (4.3, .3), (4.3, 1.3), (3.9, 1.5), (3.9, 13.0), (4.3, 13.2), (4.3, 14.4), (4.0, 14.8), (1.4, 15.0), (0, 15.0)], "steelclean", 56), turned(I4, [(3.92, 11.4), (3.98, 11.4), (3.98, 12.3), (3.92, 12.3)], "kviolet", 56)
    box(T((0, -3.72, 7.2)), (-1.2, -.35, -3.2), (1.2, .1, 3.2), MATS["gundark"], .4), box(T((0, -3.95, 7.2)), (-.7, -.2, -2.7), (.7, .05, 2.7), MATS["kviolet"], .3)
    for s in (-1, 1):
        box(T((s * 4.1, 0, 13.0)), (-.35, -.8, -1.3), (.35, .8, 1.5), MATS["nickel"], .15)
        tube([Vector((s * 3.0, 0, 14.6)), Vector((s * 3.0, 0, 17.2)), Vector((s * 1.8, 0, 18.2)), Vector((0, 0, 18.4))], .45, MATS["rubber"])
    def art(d):
        d.rectangle([0, 0, 300, 420], fill=(228, 226, 214)), d.text((150, 150), "K", font=F("serif", 210), fill=(90, 20, 90), anchor="mm"), d.text((150, 310), "09 / 20", font=F("type", 52), fill=(40, 36, 40), anchor="mm"), d.rectangle([0, 366, 300, 420], fill=(170, 34, 24))
    decal("kstock", 300, 420, art, 3.94, 3.6, 9.4, RZ(48), 26)


def film_roll():
    turned(I4, [(0, 0), (2.2, 0), (2.35, .15), (2.35, .5), (2.15, .6), (2.15, 7.0), (2.35, 7.1), (2.35, 7.5), (2.2, 7.6), (1.0, 7.6), (1.0, 8.6), (.6, 8.6), (.6, 7.8), (0, 7.8)], "gundark", 48)
    def art(d):
        d.rectangle([0, 0, 640, 300], fill=(204, 150, 34)), d.rectangle([0, 200, 640, 300], fill=(30, 28, 28)), d.text((320, 98), "TRI  400", font=F("serif", 100), fill=(30, 28, 28), anchor="mm"), d.text((320, 250), "谁都行，带出去", font=F("serif_sc", 52), fill=(226, 214, 186), anchor="mm")
    decal("film", 640, 300, art, 2.18, .9, 6.7, half=80)
    n = 16
    v = []
    for i in range(n + 1):
        t = i / n
        v += [(2.1 + 9 * t, -.6 - 2.6 * math.sin(t * 2.4), .9 + .3 * t), (2.1 + 9 * t, -.6 - 2.6 * math.sin(t * 2.4), 6.7 + .3 * t)]
    mesh("strip", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], I4, MATS["inkribbon"], True)
    for i in range(14):
        t = (i + .6) / 15
        for z in (1.15, 6.05):
            box(T((2.1 + 9 * t, -.6 - 2.6 * math.sin(t * 2.4), z + .3 * t)) @ RZ(-math.degrees(math.atan2(2.6 * 2.4 * math.cos(t * 2.4), 9))), (-.13, -.04, 0), (.13, .04, .4), MATS["gauze"])


def recorder():
    """Portable cassette recorder with a tape in the well."""
    box(I4, (-7, -2.2, 0), (7, 2.2, 21), MATS["gundark"], .7), box(I4, (-6.2, -2.5, 8.6), (6.2, -2.0, 18.4), MATS["gun"], .3), cassette(T((0, -2.55, 13.2)))
    for i in range(6):
        box(I4, (-5.9 + i * 2.0, -2.6, 5.9), (-4.1 + i * 2.0, -1.8, 7.7), MATS["enamelred" if i == 0 else "steelclean"], .18)
    for i in range(9):
        for j in range(4):
            cylinder(T((-5 + i * .75, -2.2, 1.4 + j * .95)) @ RX(90), .24, .05, MATS["black"], n=10)
    turned(T((4.2, -2.2, 3.0)) @ RX(90), [(0, .5), (1.0, .5), (1.1, .3), (1.1, 0)], "steelclean", 30), tube([Vector((-6.6, 0, 20.4)), Vector((-6.6, 0, 24)), Vector((6.6, 0, 24)), Vector((6.6, 0, 20.4))], .5, MATS["steelw"]), text(T((-2.6, -2.25, 19.6)), "VOICE MASTER", .9, MATS["white"], depth=.03)


def paint_new():
    for n, c, r_ in (("gauze", (.62, .58, .48), .95), ("gauzedark", (.34, .31, .25), .95), ("paperw", (.60, .60, .54), .7), ("straptan", (.30, .21, .12), .9), ("canvas", (.10, .11, .065), .95), ("canvasd", (.055, .06, .036), .95), ("foamgrey", (.10, .10, .11), .95)):
        plain(n, c, r_)
    for n, c in (("bluepill", (.05, .16, .52)), ("penwhite", (.62, .62, .58)), ("crowred", (.36, .035, .02)), ("chipgreen", (.02, .13, .05)), ("enamelyel", (.42, .24, .025))):
        plain(n, c, .4, coat=.35)
    plain("foil", (.55, .55, .56), .22, 1.0), plain("ringgold", (.66, .42, .14), .14, 1.0), plain("ledred", (1, .06, .03), .4, emit=5), plain("kviolet", (.55, .05, .70), .3, emit=1.6), plain("amberfluid", (.42, .10, .012), .2, emit=.10), plain("palegold", (.72, .56, .16), .2, emit=.15), plain("clearblue", (.32, .55, .66), .2, emit=.12), plain("nine", (.62, .22, .38), .2, emit=.14), plain("greenvac", (.12, .62, .34), .2, emit=.18), plain("brownfluid", (.10, .035, .010), .2)
    m, n = new_mat("amberglass")
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": (.78, .34, .07, 1), "Roughness": .05, "Transmission Weight": .92, "IOR": 1.18}))


NEW = {"herbG": (14, 26, bandage), "herbR": (12, 14, antiseptic), "herbB": (14, 24, tablets), "herbGG": (14, 30, pressure), "herbGR": (22, 28, woundkit), "herbGB": (14, 26, antidote_wrap), "herbGRB": (22, 28, fullkit),
       "spray": (12, 14, injector), "ribbon": (16, 12, cassette), "recorder": (20, 14, recorder), "flash": (16, 14, flash), "pouch": (18, 22, pouch), "smg": (12, 8, smg), "spear": (12, 10, spear), "spears": (14, 12, spears), "crowbar": (10, 10, crowbar), "wireCutter": (12, 12, wire_cutter), "valve": (18, 10, lambda: valveWheel()),
       "landlord": (14, 12, lambda: keyring("keybrass", "住户", "301 / STORE", (176, 164, 130), (50, 34, 24))), "hotelKey": (14, 12, lambda: keyring("keybrass", "旅馆", "203 / OFFICE", (112, 34, 28), (236, 214, 164))), "guardKey": (14, 12, lambda: keyring("nickel", "保安", "W. BRIGGS", (38, 40, 38), (226, 206, 150))), "pressKey": (14, 12, lambda: keyring("nickel", "采访部", "NEWSROOM", (34, 54, 92), (228, 214, 170))),
       "towerKey": (14, 12, lambda: keyring("gun", "塔楼", "CLOCK / ROOF", (196, 176, 128), (50, 34, 24))), "gardenKey": (14, 12, lambda: keyring("keybrass", "花园", "GREENHOUSE", (62, 104, 60), (236, 230, 200))), "aquaKey": (14, 12, lambda: keyring("steelclean", "馆务", "AQUARIUM", (20, 84, 96), (236, 226, 186))),
       "staffCard": (14, 8, lambda: card("员工卡", "MIDTOWN MALL", (44, 82, 58), "M 0042")), "medCard": (14, 8, lambda: card("医院门禁", "CITY HOSPITAL", (30, 78, 140), "H 0917", stain=True)), "blue": (14, 8, lambda: card("蓝卡", "LEVEL 1", (24, 78, 168), "KL 0004")), "red": (14, 8, lambda: card("红卡", "LEVEL 2", (172, 30, 24), "KL 0002")), "gold": (14, 8, lambda: card("金卡", "LEVEL 3", (176, 128, 30), "KL 0001")), "codeCard": (14, 10, word_card),
       "chipA": (18, 12, lambda: chip("A", (.42, .05, .03))), "chipB": (18, 12, lambda: chip("B", (.03, .10, .36))), "tape": (16, 14, lambda: video("九月二十四日", "WEATHER", pencil="A.K.")), "gateTape": (16, 14, lambda: video("正门素材", "19:20", (206, 196, 160))), "film": (14, 18, film_roll), "ring": (24, 20, wedding_ring),
       "reagentA": (12, 12, lambda: bottle("A", "底液", "BASE  -  KEEP COOL", "vial", "palegold", "nickel", (150, 116, 30))), "reagentB": (12, 12, lambda: bottle("B", "稳定剂", "STABILISER", "amberglass", "brownfluid", "gundark", (96, 54, 30), .6, 7.0)), "reagentC": (14, 12, lambda: vial("C", "抗体", "0372", "clearblue", "bluepill", (40, 96, 160))), "mixed": (14, 12, lambda: vial("M", "混合液", "9 : 9", "nine", "gundark", (120, 46, 84), .72)), "vaccine2": (14, 12, lambda: vial("V", "疫苗", "ONE DOSE", "greenvac", "enamelred", (28, 116, 74), .5)),
       "sedative": (14, 22, ampoule), "kstock": (16, 12, canister)}
