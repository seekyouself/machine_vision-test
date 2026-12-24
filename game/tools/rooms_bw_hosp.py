"""Blackwater City Hospital: hall, night nurses, X-ray, stair hall, laboratory, compounding, isolation, director, cold store; the seven old rooms get the doors of the new plan.
Layout after the measured drawings of the main hospital, Jefferson Barracks, St. Louis (HABS MO-1943): entrance hall with a round information desk in the middle, one long corridor, wards at the ends, theatre on top, cold rooms below."""
import math

import aftermath as A
import interiors as I
import kit
import labkit as LK_
import rooms_bw_city as BW
import rooms_bw_park as PK
import rooms_civic as RC
import rooms_deep as RD
import rooms_lower as RL
import sets as K
from interiors import RX, RY, at, debris, flat, lathe, papers, pipe_run, put, quad, tube, wall_frame
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd, text
from mathutils import Matrix, Vector
from rooms_bw_city import COLD, L, MOON, RED, SODIUM, WARM, art, font, reg

CLINIC = (.80, .96, .90)


def lines(*rows):
    """draw function for art(): (x, y, text, font, size, colour[, anchor])."""
    def go(im, d):
        for x, y, s, f, z, c, *an in rows:
            d.multiline_text((x, y), s, font=font(f, z), fill=c, anchor=an[0] if an else "mm", align="left" if an else "center", spacing=int(z * .35))
    return go


def film(kind):
    """X-ray plate built up like the real thing: soft tissue, then every bone as a dense shell round a paler core, all of it blurred and grained.
    0 broken right forearm; 1 square shadow in the throat, two pins in the left shin; 2 neck from the side."""
    def draw(im, d):
        from PIL import Image, ImageChops, ImageDraw, ImageFilter
        import random
        r, W, H = random.Random(kind), *im.size
        acc = Image.new("L", im.size, 6)
        def add(fn, v, blur):
            nonlocal acc
            m = Image.new("L", im.size, 0)
            fn(ImageDraw.Draw(m), v), None
            acc = ImageChops.screen(acc, m.filter(ImageFilter.GaussianBlur(blur)))
        def limb(p, w):
            def go(q, v):
                for (x0, y0, a), (x1, y1, b) in zip(p, p[1:]):
                    for i in range(41):
                        t = i / 40
                        x, y, k = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, (a + (b - a) * t) * w
                        q.ellipse((x - k, y - k, x + k, y + k), fill=v)
            return go
        def bone(p, v=70):                                                  # (x, y, half width) along the shaft
            add(limb(p, 1), v, 2.2)
            m1, m2 = Image.new("L", im.size, 0), Image.new("L", im.size, 0)
            limb(p, 1)(ImageDraw.Draw(m1), v), limb(p, .62)(ImageDraw.Draw(m2), v)
            nonlocal acc
            acc = ImageChops.screen(acc, ImageChops.subtract(m1, m2).filter(ImageFilter.GaussianBlur(1.6)))
        def flesh(p, v=34):
            add(limb(p, 1), v, 13), add(limb(p, .72), v // 2, 18)
        def oval(box_, v, blur, inner=0):
            def go(q, k):
                q.ellipse(box_, fill=k)
                if inner:
                    q.ellipse((box_[0] + inner, box_[1] + inner, box_[2] - inner, box_[3] - inner), fill=k // 3)
            add(go, v, blur)
        if kind == 0:                                                       # elbow above, hand below, both bones snapped and stepped
            flesh([(120, 0, 95), (190, 250, 85), (235, 560, 62), (275, 740, 60), (300, 930, 72)])
            bone([(95, -10, 26), (135, 120, 25), (168, 205, 38), (178, 235, 46)]), bone([(205, 262, 36), (212, 300, 19), (232, 420, 15), (246, 505, 16)]), bone([(222, 520, 15), (246, 610, 16), (262, 720, 27)])
            bone([(160, 235, 30), (166, 300, 24), (180, 420, 16), (190, 470, 15)]), bone([(216, 492, 14), (230, 600, 12), (232, 712, 15)])
            for i in range(8):
                oval((226 + (i % 4) * 22, 742 + (i // 4) * 24, 252 + (i % 4) * 22, 768 + (i // 4) * 24), 95, 2.5, 6)
            for i in range(5):
                bone([(228 + i * 21, 800, 10), (218 + i * 32, 868, 7), (214 + i * 37, 890, 10)], 62), bone([(212 + i * 38, 904, 9), (208 + i * 42, 940, 6)], 58)
            for i in range(5):                                              # splinters
                oval((206 + i * 9, 486 + i * 7, 214 + i * 9, 497 + i * 7), 90, 1.4)
        elif kind == 1:                                                     # whole man, laid on the long plate
            flesh([(225, 60, 62), (225, 170, 40)]), flesh([(225, 235, 122), (225, 400, 100), (225, 500, 104)], 40), flesh([(180, 540, 54), (172, 720, 36), (170, 900, 26)]), flesh([(270, 540, 54), (278, 720, 36), (280, 900, 26)]), flesh([(105, 220, 30), (72, 400, 24), (60, 540, 18)], 26), flesh([(345, 220, 30), (378, 400, 24), (390, 540, 18)], 26)
            oval((168, 6, 282, 132), 105, 3, 9), oval((186, 70, 264, 150), 70, 4, 10), [oval((x, 74, x + 26, 96), 26, 4) for x in (192, 232)]
            for i in range(17):
                y = 156 + i * 20
                bone([(216 - i * .3, y, 7), (234 + i * .3, y, 7)], 52)
            for i in range(10):                                             # ribs: two soft arcs each side
                y, w = 206 + i * 19, 62 + 34 * math.sin(math.pi * (i + 2) / 13)
                for sg in (-1, 1):
                    pts = [(225 + sg * (12 + w * math.sin(t * math.pi / 2 * 1.25)), y + 40 * t * t + 6 * t) for t in [k / 14 for k in range(15)]]
                    add(lambda q, v, pts=pts: q.line(pts, fill=v, width=8, joint="curve"), 46, 2.2)
            for sg in (-1, 1):
                bone([(225 + sg * 14, 196, 6), (225 + sg * 105, 180, 7)], 54), bone([(225 + sg * 118, 196, 16), (225 + sg * 142, 330, 10), (225 + sg * 150, 368, 14)], 52), bone([(225 + sg * 152, 380, 10), (225 + sg * 164, 520, 8)], 46)
                oval((225 + sg * 52 - 50, 470, 225 + sg * 52 + 50, 560), 62, 5, 14), bone([(225 + sg * 62, 556, 19), (225 + sg * 50, 600, 14), (225 + sg * 50, 690, 13), (225 + sg * 50, 716, 21)], 66), bone([(225 + sg * 50, 738, 20), (225 + sg * 53, 780, 11), (225 + sg * 54, 900, 11)], 66), bone([(225 + sg * 68, 748, 7), (225 + sg * 70, 896, 6)], 44)
            add(lambda q, v: q.ellipse((186, 330, 262, 430), fill=v), 20, 14)
            add(lambda q, v: q.rectangle((204, 158, 250, 188), fill=v), 235, .8)    # the card
            for y in (786, 832):                                            # pins through the shin
                add(lambda q, v, y=y: (q.line((258, y + 4, 306, y - 4), fill=v, width=6), q.rectangle((300, y - 9, 308, y + 1), fill=v)), 250, .7)
            add(lambda q, v: q.line((262, 806, 298, 816), fill=v, width=2), 70, 1.2)
        else:                                                               # skull base and seven vertebrae in profile
            flesh([(250, 120, 175), (240, 260, 120)], 36), flesh([(235, 380, 92), (225, 560, 96), (200, 760, 190), (200, 920, 230)], 36)
            oval((95, -120, 430, 235), 92, 5, 16), oval((150, 150, 330, 250), 50, 9), bone([(330, 150, 26), (352, 240, 21), (300, 292, 18), (228, 318, 20)], 62)
            for i in range(9):
                add(lambda q, v, i=i: q.rounded_rectangle((280 + (i % 5) * 13, 226 + (i // 5) * 20, 291 + (i % 5) * 13, 244 + (i // 5) * 20), 3, fill=v), 80, 1.6)
            for i in range(8):
                x, y = 262 - 26 * math.sin(i * .42), 268 + i * 55
                P = [(x - 31, y - 17), (x + 31, y - 23), (x + 33, y + 17), (x - 29, y + 21)]
                add(lambda q, v, P=P: q.polygon(P, fill=v), 74, 2.6), add(lambda q, v, P=P: q.line(P + [P[0]], fill=v, width=5), 66, 1.6)
                bone([(x - 44, y + 6, 9), (x - 82, y + 24, 9), (x - 98, y + 34, 12)], 48)
            bone([(60, 742, 11), (190, 700, 11), (330, 736, 12), (440, 720, 12)], 56), [add(lambda q, v, i=i: q.line([(230, 760 + i * 46), (330, 748 + i * 46), (430, 800 + i * 46)], fill=v, width=16, joint="curve"), 34, 4) for i in range(4)]
        noise = Image.effect_noise(im.size, 26).filter(ImageFilter.GaussianBlur(.7))
        acc = ImageChops.add(acc, noise, 1, -128).filter(ImageFilter.GaussianBlur(.6))
        im.paste(Image.merge("RGB", [acc.point([min(255, int(k * c)) for k in range(256)]) for c in (.80, .93, 1.0)]))
        q = ImageDraw.Draw(im)
        q.text((52, 40), ("R", "L", "C")[kind], font=font("sans", 38), fill="#f4fbff", anchor="mm"), q.text((W - 14, H - 14), ("OKAFOR  27 SEP 98", "NO NAME  27 SEP 98", "LINDEN  27 SEP 98")[kind], font=font("type", 19), fill="#b9cbd4", anchor="rs")
        for i in range(4):                                                  # scratches of the developer rack
            x = r.randrange(20, W - 20)
            q.line((x, r.randrange(H // 2), x + r.randrange(-6, 7), H - r.randrange(H // 3)), fill="#1c2a33", width=1)
    return draw


def prints():
    art("h_name", lines((800, 95, "BLACKWATER CITY HOSPITAL", "serif", 104, "#e8d9ae"),), (1600, 190), "#16302e", rough=.4, dirt=.2)
    art("h_donor", lines((500, 90, "BUILT WITH THE GENEROSITY OF", "serif", 42, "#2a2114"), (500, 200, "KRONOS", "serif", 150, "#2a2114"), (500, 300, "PHARMACEUTICALS  -  1991", "serif", 46, "#2a2114"), (500, 420, "HEALTHY WATER   HEALTHY CITY", "serif", 42, "#2a2114")), (1000, 500), "#a98a4c", rough=.35, dirt=.2)
    art("h_dirs", lines((60, 80, "3   ISOLATION   THEATRE   DIRECTOR", "sans", 42, "#eee6cc", "lm"), (60, 170, "2   WARDS   LABORATORY   DISPENSARY", "sans", 42, "#eee6cc", "lm"), (60, 260, "1   EMERGENCY   RECORDS   X-RAY", "sans", 42, "#eee6cc", "lm"), (60, 350, "B   MORGUE   COLD STORE", "sans", 42, "#eee6cc", "lm")), (960, 430), "#1d3b3a", rough=.4, dirt=.2)
    for k, s, c in (("h_er", "EMERGENCY", "#8c1712"), ("h_xr", "X-RAY", "#1d3b3a"), ("h_wards", "2   WARDS", "#1d3b3a"), ("h_disp", "2   DISPENSARY", "#1d3b3a"), ("h_iso3", "3   ISOLATION", "#8c1712"), ("h_dir3", "3   DIRECTOR", "#1d3b3a"), ("h_mo", "B   MORGUE", "#20262a"), ("h_lab", "LABORATORY", "#1d3b3a"), ("h_mixs", "COMPOUNDING", "#1d3b3a"), ("h_cs", "COLD STORE", "#20262a"), ("h_bridge", "TO AQUARIUM", "#1d3b3a"), ("h_info", "INFORMATION", "#1d3b3a"), ("h_reg", "REGISTRATION", "#1d3b3a"), ("h_nurses", "NIGHT NURSES", "#1d3b3a")):
        art(k, lines((400, 80, s, "sans", 82, "#f1ead2"),), (800, 160), c, rough=.4, dirt=.25)
    for i in range(3):
        art(f"h_film{i}", film(i), (450, 930), "#05090c", rough=.3, emit=1.5, dirt=0)
    art("h_water", lines((350, 110, "FREE HEALTH CHECK", "sans", 58, "#1d3b3a"), (350, 200, "DRINK TWO GLASSES\nBEFORE YOU COME", "sans", 48, "#1d3b3a"), (350, 420, "BLOOD TEST:  FREE", "sans", 44, "#8c1712"), (350, 560, "KRONOS CARES", "serif", 60, "#8a6a2c"), (350, 830, "every Saturday", "type", 34, "#333333")), (700, 940), "#dfe6d6", rough=.6, dirt=.2)
    art("h_spin", lines((250, 60, "SPINNING", "sans", 60, "#8c1712"), (250, 170, "8 minutes.\nIt sings on E flat.\nWhen it stops,\nSO  DO  YOU.", "type", 36, "#1b1b1b"), (250, 330, "she is above us  - May", "type", 28, "#1d2a4a")), (500, 380), "#e9e2cc", rough=.7, dirt=.15)
    art("h_dose", lines((60, 80, "FOR THE CURE", "type", 54, "#16314c", "lm"), (60, 190, "all three together:  9 drops", "type", 46, "#16314c", "lm"), (60, 290, "base is ALWAYS the smallest", "type", 46, "#16314c", "lm"), (60, 390, "stabiliser  =  base  +  ?", "type", 46, "#8c1712", "lm"), (60, 490, "antibody  =  the rest", "type", 46, "#8c1712", "lm")), (1000, 600), "#e8ebe6", rough=.25, dirt=.06)
    art("h_may", lines((230, 60, "To whoever comes next", "type", 28, "#1d2a4a"), (230, 130, "you have hours, not minutes.", "type", 24, "#1d2a4a"), (230, 200, "base   -  records, cold box\nstabiliser  -  dispensary\nantibody  -  the wards", "type", 24, "#1d2a4a"), (230, 330, "3rd floor hears a pin drop.\nWalk.  Don't run.", "type", 24, "#8c1712"), (230, 440, "- May", "type", 34, "#1d2a4a")), (460, 500), "#e9e2cc", rough=.8, dirt=.06)
    art("h_nora", lines((300, 70, "MRS. HASKELL   301", "sans", 46, "#1d3b3a"), (300, 140, "blind.  hears everything.", "type", 30, "#8c1712"), (300, 190, "soft shoes only after 9 pm", "type", 30, "#1d2a4a"), (300, 240, "husband visits every night 10:15", "type", 30, "#1d2a4a")), (600, 300), "#e9e2cc", rough=.8, dirt=.1)
    art("h_weeks", lambda im, d: ([d.text((30 + (i % 7) * 82, 40 + (i // 7) * 78), str(i + 1), font=font("type", 30), fill="#333333") for i in range(52)], [d.line((24 + (i % 7) * 82, 74 + (i // 7) * 78, 84 + (i % 7) * 82, 34 + (i // 7) * 78), fill="#a01c14", width=6) for i in range(41)]), (610, 660), "#e4dfcc", rough=.8, dirt=.1)
    art("h_model", lines((400, 50, "CITY HOSPITAL   1991", "serif", 44, "#2a2114"),), (800, 100), "#a98a4c", rough=.3, dirt=.1)
    art("h_code", lines((200, 40, "COLD STORE", "sans", 36, "#e8e0c8"), (200, 95, "----", "type", 60, "#ff5a3a")), (400, 140), "#0c0e0f", rough=.3, emit=.8, dirt=.05)
    art("h_lift", lines((600, 80, "GOODS LIFT   20 T", "sans", 92, "#1b1b1b"), (600, 180, "KRONOS STAFF ONLY   -   BLUE CARD", "sans", 52, "#1b1b1b")), (1200, 240), "#d6a81c", rough=.5, dirt=.3)
    art("h_leave", lines((250, 60, "SUSPENSION", "sans", 48, "#1b1b1b"), (250, 140, "Officer  E. WALKER", "type", 32, "#1b1b1b"), (250, 220, "Reason:", "type", 30, "#1b1b1b"), (250, 270, "make her leave town", "type", 30, "#1d2a4a"), (250, 320, "disobeyed orders", "type", 30, "#1d2a4a")), (500, 400), "#e0d8bc", rough=.8, dirt=.1)
    art("h_stairs", lambda im, d: [d.text((200, 200), s, font=font("sans", 330), fill="#2c4a46", anchor="mm") for s in ("2",)], (400, 400), "#8a9688", rough=.8, dirt=.3)


def mats():
    RL.hall_materials(), RD.ward_extras(), BW.side_mats(), prints()
    plain("clinicpaint", (.30, .37, .33), .55), plain("bandblue", (.03, .16, .62), .4), plain("bandwhite", (.62, .62, .58), .4), plain("bandyel", (.60, .42, .04), .4), plain("ledg", (.1, 1, .3), .4, emit=4), plain("leda", (1, .5, .05), .4, emit=4), plain("cast", (.62, .60, .54), .9), plain("frostwhite", (.62, .70, .74), .55), plain("lampglow", (1, .82, .55), .3, emit=14), plain("coldstrip", (.55, .8, 1), .3, emit=7), plain("modelwhite", (.62, .60, .53), .5), plain("steelgrey", (.13, .15, .14), .42, .3), plain("leadglass", (.16, .20, .12), .08), plain("ceramic", (.32, .20, .13), .2, coat=.5)
    MATS.setdefault("lampoff", MATS["tubeoff"])


def walls(x0, z0, x1, z1, H, gaps, lower="tilewhite", upper="paintgreen", split=1.35, band="enamel", floor="lino", ceil=.10):
    I.floor(x0, z0, x1, z1, floor)
    if ceil is not None:
        K.tile_ceiling(x0, z0, x1, z1, H, ceil, ceil * .5)
    Fs = {s: wall_frame(s, x0, z0, x1, z1) for s in "NSWE"}
    for s, F in Fs.items():
        n = x1 - x0 if s in "NS" else z1 - z0
        K.slab(F, n, H, lower, upper, split, gaps.get(s, ()), band=band)
        x = 0
        for g in [*sorted(gaps.get(s, ()), key=lambda q: q[0]), (n + 9, 18)]:
            b = min(n, g[0] - g[1] / 2) - .1
            if b - x > .4:
                box(F, (x + .1, -.05, .84), (b, 0, .96), MATS["bench"], .012)
            x = g[0] + g[1] / 2 + .1
    return [Fs[s] for s in "NSWE"]


def sign(F, x, name, w=1.1, z=2.42, y=-.03):
    quad(F @ T((x, y, z)), w, w * .2, f"bwx_{name}")


def wband(x, z, mat, y):
    M, r = at(x, z, y, rnd.uniform(0, 360)), .032
    tube([M @ Vector((r * math.cos(a * .5) * 1.5, r * math.sin(a * .5), .006)) for a in range(11)], .006, MATS[mat])


def win(F, w, h, sill=.95):
    """Tall sash window on the night."""
    box(F, (-w / 2, 0, 0), (w / 2, .16, sill), MATS["tilewhite"]), box(F, (-w / 2 - .06, -.10, sill - .04), (w / 2 + .06, .1, sill), MATS["marblewhite"], .008)
    for i in range(3):
        x = -w / 2 + i * w / 2
        box(F, (x - .025, .03, sill), (x + .025, .08, h), MATS["whitepaint"], .004)
    for z in (sill + .02, (sill + h) / 2, h - .02):
        box(F, (-w / 2, .03, z - .025), (w / 2, .08, z + .025), MATS["whitepaint"], .004)
    quad(F @ T((0, .06, (sill + h) / 2)), w, h - sill, "dirtyglass"), box(F, (-w * 2, 5, -2), (w * 2, 5.1, h + 2), MATS["night2" if "night2" in MATS else "black"]), lamp("AREA", F @ Vector((.3, .5, h - .2)), 46, MOON, 1.0, aim=F @ Vector((-.3, -2.4, 0)))


# ---------------------------------------------------------------- entrance hall: two storeys, the bridge comes in on the gallery
GY, SX0, SX1, SZ0, SZ1 = 3.3, -7.0, -5.4, -4.4, .9


def atrium_y(x, z):
    return GY if z < SZ0 else (SZ1 - z) / (SZ1 - SZ0) * GY if x < SX1 and z < SZ1 else 0.0


def room_atrium():
    mats()
    x0, z0, x1, z1, H = -7, -6.5, 7, 6.5, 6.6
    I.floor(x0, z0, x1, z1, "chequer")
    def front(F, w, h):                                                     # main doors: barred from inside with everything that has legs, blue light of the last ambulance outside
        for i in range(5):
            box(F, (-w / 2 + i * w / 4 - .05, .0, 0), (-w / 2 + i * w / 4 + .05, .12, h), MATS["bronzedark"], .01)
        for z in (2.3, h - .05):
            box(F, (-w / 2, 0, z), (w / 2, .12, z + .1), MATS["bronzedark"], .01)
        for i in range(4):
            quad(F @ T((-w / 2 + (i + .5) * w / 4, .06, 1.15)), w / 4 - .1, 2.2, "dirtyglass"), quad(F @ T((-w / 2 + (i + .5) * w / 4, .06, 2.4 + (h - 2.4) / 2)), w / 4 - .1, h - 2.5, "dirtyglass")
        box(F, (-9, .2, -.2), (9, 9, -.1), MATS["asphalt"] if "asphalt" in MATS else MATS["black"]), box(F, (-9, 9, -1), (9, 9.1, 7), MATS["black"]), RC.ambulance(F @ T((1.4, 4.2, -.1)) @ RZ(75), False)
        lamp("AREA", F @ Vector((-1.5, 2.5, 3.2)), 420, (.35, .5, 1), 1.4, aim=F @ Vector((0, -2.4, 0))), lamp("POINT", F @ Vector((1.6, 2.2, 2.6)), 220, RED, .2)
    Fs = {s: wall_frame(s, x0, z0, x1, z1) for s in "NSWE"}
    N, S, W, E = (Fs[s] for s in "NSWE")
    marb = "marblewhite"
    def bridge(F, w, h):
        K.door_open(F, w, h, 4.0, "bronzedark"), lamp("AREA", F @ Vector((0, 1.6, h - .1)), 60, (.4, .8, 1), .9, aim=F @ Vector((0, -1.4, 0)))
        for s in (-1, 1):
            G = F @ T((s * w / 2, .02, 0)) @ RZ(-s * 74)
            a, b = (-w / 2, 0) if s > 0 else (0, w / 2)
            for q in (a, b - .07):
                box(G, (q, -.02, .02), (q + .07, .02, h - .03), MATS["bronzedark"], .005)
            quad(G @ T(((a + b) / 2, 0, h / 2)), w / 2 - .1, h - .1, "dirtyglass")
    K.slab(N, 14, H, marb, "hallplaster", 2.6, [(12.0, 0.01, .01, "open")] if False else ()), K.slab(S, 14, H, marb, "hallplaster", 2.6, [(7.0, 4.4, 3.2, front)])
    K.slab(W, 13, H, marb, "hallplaster", 2.6, [(3.1, 1.15, 2.15, "metal", "X-RAY")]), K.slab(E, 13, GY, marb, None, 2.6, [(8.2, 1.9, 2.3, "swing", "rustpaint", False, 26)]), K.slab(E @ T((0, 0, GY)), 13, H - GY, "hallplaster", None, 1, [(1.05, 1.5, 2.3, bridge)], base="bench")
    sign(E, 8.2, "h_er", 1.7, 2.62), sign(W, 3.1, "h_xr", 1.2, 2.45), sign(E @ T((0, 0, GY)), 1.05, "h_bridge", 1.3, 2.52)
    for F, n in ((N, 14), (S, 14), (W, 13), (E, 13)):
        box(F, (0, -.05, 2.56), (n, .02, 2.66), MATS["bronze"], .01), box(F, (0, -.14, H - .28), (n, 0, H - .06), MATS["cofferdeep"], .03)
    # coffered ceiling with a round skylight
    box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS["coffer"])
    for i in range(1, 5):
        box(at(x0 + i * 2.8, 0), (-.12, -z1, H - .26), (.12, -z0, H), MATS["coffer"], .02), box(at(0, z0 + i * 2.6), (x0, -.12, H - .26), (x1, .12, H), MATS["coffer"], .02)
    # gallery: slab on four square columns, stair along the west wall, iron balustrade
    box(at(0, 0), (x0, -SZ0, GY - .32), (x1, -z0, GY), MATS["marblestep"], .02), box(at(0, SZ0), (x0, -.10, GY - .42), (x1, .06, GY + .03), MATS["bronze"], .01)
    for x in (-4.6, -1.5, 1.7, 5.0):
        P = at(x, SZ0 + .1)
        box(P, (-.24, -.24, 0), (.24, .24, GY - .3), MATS["marbledark"], .03), box(P, (-.32, -.32, 0), (.32, .32, .3), MATS[marb], .03), box(P, (-.34, -.34, GY - .62), (.34, .34, GY - .36), MATS["bronze"], .03)
    n = 19
    for i in range(n):
        z, y = SZ1 - i * (SZ1 - SZ0) / n, (i + 1) * GY / n
        box(at(SX0, z), (0, 0, 0), (SX1 - SX0, (SZ1 - SZ0) / n + .02, y), MATS["marblestep"], .008)
    def balus(pts):
        P = [at(x, z, y).translation for x, y, z in pts]
        for h, r in ((.98, .035), (.12, .014)):
            tube([p + Vector((0, 0, h)) for p in P], r, MATS["rail" if h > .5 else "bronzedark"])
        for a, b in zip(P, P[1:]):
            m = int((b - a).length / .16)
            for i in range(m + 1):
                p = a.lerp(b, i / max(1, m))
                tube([p, p + Vector((0, 0, .97))], .010, MATS["bronzedark"])
    balus([(SX1, .1, SZ1 - .1), (SX1, GY, SZ0)]), balus([(SX1, GY, SZ0 + .02), (x1, GY, SZ0 + .02)])
    box(at(SX1, SZ1 + .02), (-.16, -.16, 0), (.16, .16, 1.15), MATS["marbledark"], .02), lathe(at(SX1, SZ1 + .02, 1.15), [(0, 0), (.09, .0), (.14, .12), (.13, .24), (0, .34)], MATS["opalbig"], 26), L("POINT", SX1 + .1, 1.7, SZ1 + .3, 60, WARM, .15)
    # the round information desk of the plan, its lamp still on; behind it the donors' wall under the gallery
    C = at(1.6, -.4)
    for i in range(20):
        a0, a1 = math.radians(-30 + i * 14.7), math.radians(-30 + (i + 1) * 14.7)
        v = [(r * math.cos(a), r * math.sin(a), z) for z in (0, 1.02) for r, a in ((1.75, a0), (1.75, a1), (1.30, a1), (1.30, a0))]
        mesh("desk", v, [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)], C, MATS["rail"]), mesh("desktop", [((r) * math.cos(a), r * math.sin(a), z) for z in (1.02, 1.07) for r, a in ((1.85, a0), (1.85, a1), (1.22, a1), (1.22, a0))], [(4, 5, 6, 7), (0, 1, 5, 4), (3, 2, 6, 7)], C, MATS[marb])
    for a in (-90, -40, 200):
        q = C @ RZ(a + 90)
        quad(q @ T((0, -1.765, .62)), 1.1, .22, "bwx_h_info") if a == -90 else None
    I.bankers_lamp(C @ T((-.6, -1.42, 1.07)) @ RZ(15)), papers(1.4, 1.1, 1.075, 9, .25), put("vintage_telephone_wall_clock", C @ T((9, 9, 0))) if False else None, K.screen(C @ T((1.35, -.55, 1.07)) @ RZ(65), "screen1", .32, .24, 3), put("modern_arm_chair_01", C @ T((.2, .2, 0)) @ RZ(30)), A.corpse("slump_woman", 1.5, -.35, 20, y=.02), A.mark(C @ T((.5, -1.79, .7)) @ RZ(17), "handdrag", .35, 4)
    quad(N @ T((8.6, -.04, 1.55)), 2.5, 1.25, "bwx_h_donor"), [box(N, (8.6 + s * 1.3 - .04, -.08, .85), (8.6 + s * 1.3 + .04, 0, 2.25), MATS["bronze"], .01) for s in (-1, 1)], box(N, (7.26, -.08, 2.2), (9.94, 0, 2.28), MATS["bronze"], .01), L("SPOT", 1.6, 2.8, -5.0, 90, WARM, .05, (1.6, 1.4, -6.5), angle=95, blend=.8)
    for i in range(24):                                                     # brass drops, one for each donor
        x = 10.6 + (i % 6) * .28
        lathe(N @ T((x, -.02, 1.0 + (i // 6) * .32)) @ RX(90), [(0, .03), (.05, .025), (.075, 0)], MATS["oldbrass"], 16)
    # dead lifts, registration shutter, plan of the house
    for x in (2.0, 4.4):
        box(N, (x - .75, -.05, 0), (x + .75, .02, 2.3), MATS["bronzedark"], .01), box(N, (x - .62, -.07, 0), (x - .01, -.04, 2.18), MATS["bronze"], .006), box(N, (x + .01, -.07, 0), (x + .62, -.04, 2.18), MATS["bronze"], .006), box(N, (x - .22, -.08, 2.36), (x + .22, -.03, 2.5), MATS["black"], .01)
    A.mark(N @ T((4.4, -.09, 1.2)), "hands", .9, 4), quad(N @ T((6.2, -.03, 1.65)), 1.3, .58, "bwx_h_dirs"), quad(S @ T((1.8, -.03, 1.75)), .9, 1.2, "bwx_h_water"), quad(S @ T((12.2, -.03, 1.75)), .9, 1.2, "bwx_h_water"), quad(N @ T((7.0, -.04, GY + 2.2)), 5.2, .62, "bwx_h_name")
    # the big clock over the gallery
    K_ = N @ T((7.0, -.05, GY + 1.25))
    cylinder(K_ @ RX(90), .48, .05, MATS["bronze"], n=48), cylinder(K_ @ T((0, -.05, 0)) @ RX(90), .43, .01, MATS["dialwhite"], n=48), box(K_ @ T((0, -.066, 0)) @ RY(142), (-.015, 0, -.05), (.015, .006, .25), MATS["black"]), box(K_ @ T((0, -.070, 0)) @ RY(250), (-.010, 0, -.05), (.010, .006, .38), MATS["black"])
    # what is left of Sunday: rows of seats, numbers, buckets, the door blocked
    for x, z, a in ((-2.6, 2.2, 0), (-2.6, 3.6, 0), (4.6, 3.8, 90)):
        K.seats(at(x, z, 0, a), 4)
    K.seats(at(-3.9, 5.0, .42, 70) @ RX(-88), 4)
    A.hospital_bed(at(-.6, 5.75, .0, 90), bare=True), A.hospital_bed(at(1.5, 5.5, .47, 82) @ RY(84) @ T((0, 0, -.5)), bare=True), put("metal_office_desk", (.4, 5.95, .62, 4)) if False else None, A.drop("drawer_cabinet", 2.7, 5.7, 20, (0, 86)), RC.sandbags(at(-1.8, 5.9, 0, 6), 4, 3), A.drop("wheelchair_01", 3.4, 4.9, 60, (0, 82)), put("wheelchair_01", (-4.4, 1.6, 0, 130)), A.luggage(-.6, 3.0, 30, 5), A.luggage(5.7, 1.0, 70, 3)
    A.corpse("sit_man", 6.6, -1.6, -90, pool=.8), A.corpse("prone_medic", -.7, .9, 60, pool=1.2), A.trace(.4, 2.6, "drag0", .85, 120, .006, 3.0), A.trace(4.4, .8, "drag1", .8, 80, .006, 2.6), A.trace(3.4, 1.6, "steps", .5, 95), A.trace(-2.5, .4, "steps", .5, 200), A.mark(W @ T((5.1, -.03, 1.4)), "hands", 1.0, 5), A.mark(E @ T((11.2, -.03, 1.7)), "w_nobeds", 1.8, -2)
    for i in range(12):
        A.shoe(rnd.uniform(-4, 5.5), rnd.uniform(1.2, 5), side=rnd.random() < .5, mat=rnd.choice(("rubber", "panelwood", "clothC")), s=rnd.choice((1, .9, .65)))
    for i in range(6):
        A.trace(6.0 - i * 2.2, -5.4, "steps", .5, 268, GY + .006)           # May's people came over the bridge
    put("potted_plant_02", (-4.0, -5.9, GY), s=1.0) if False else None, put("street_lamp_01", (9, 9, 0)) if False else None
    for x, z in ((-4.6, 5.9), (6.4, 5.9)):
        lathe(at(x, z), [(0, 0), (.26, 0), (.33, .5), (.36, .52), (.30, .52), (.27, .45), (0, .45)], MATS["marbledark"], 30), put("shrub_03", (x, z, .42), s=.8, mat="bark")
    papers(0, 2.6, .003, 40, 2.6, ("doc0", "doc1", "doc2", "newspaper")), A.garment(2.7, 2.6, "linen", s=1.5), A.garment(-1.6, 4.4, "clothA"), debris(0, 1.5, 0, 220, 3.5, "plastergrey", .016), A.rubble(4.2, -2.6, .5, .7, mat="plastergrey"), flat(-1.6, .2, .004, 2.8, 1.6, "puddle"), flat(4.0, 2.2, .004, 2.0, 1.4, "puddle", 20)
    # light: two of the bowl pendants, cool sky from above, red from emergency
    for x, z, on in ((-2.8, 1.6, True), (2.8, 1.6, False), (-2.8, -2.0, False), (4.6, -2.2, True)):
        tube([at(x, z, H - .1).translation, at(x, z, 4.3).translation], .015, MATS["bronzedark"]), lathe(at(x, z, 3.95), [(0, 0), (.22, .05), (.36, .20), (.40, .34), (.36, .36), (0, .30)], MATS["opalbig" if on else "opaloff"], 32)
        if on:
            L("POINT", x, 3.8, z, 260, WARM, .2)
    L("AREA", 0, H - .4, 1.0, 260, (.55, .72, 1), 4.0, (0, 0, 1)), L("POINT", 6.3, 2.5, 1.7, 30, RED, .1), L("AREA", 0, 5.8, -5.4, 50, (.6, .8, 1), 1.5, (0, GY, -5.4)), K.caged_bulb(W @ T((3.9, -.02, 2.4)) @ RX(90), 24, True), L("AREA", 0, GY - .5, -5.4, 40, WARM, 2.5, (0, 0, -5.4))


# ---------------------------------------------------------------- night nurses: safe
def room_h_nurse():
    mats()
    x0, z0, x1, z1, H = -2.9, -2.3, 2.9, 2.3, 2.7
    def blind(F, w, h):
        box(F, (-w / 2, 0, 0), (w / 2, .16, 1.0), MATS["tilewhite"]), box(F, (-w / 2 - .05, -.08, .97), (w / 2 + .05, .1, 1.02), MATS["bench"]), quad(F @ T((0, .1, (1 + h) / 2)), w, h - 1, "dirtyglass"), box(F, (-w * 1.4, 2.4, 0), (w * 1.4, 2.5, h + .4), MATS["paintgreen"]), lamp("AREA", F @ Vector((0, 1.4, h - .1)), 60, CLINIC, .8, aim=F @ Vector((0, -1.4, .4)))
        for i in range(int((h - 1.0) / .06)):
            box(F @ T((0, .03, 1.03 + i * .06)) @ RX(24) @ RY(2 if i > 14 else 0), (-w / 2, -.022, 0), (w / 2, .022, .002), MATS["enamel"])
    N, S, W, E = walls(x0, z0, x1, z1, H, dict(E=[(1.2, .95, 2.1, "wood"), (3.2, 1.8, 2.3, blind)]), "panelgreen" if "panelgreen" in MATS else "tilewhite", "paintcream", 1.2, floor="linobrown", ceil=.05)
    # desk with the recorder, May's letter, scissors and the three colours of cut bands
    D = at(-.4, -1.75)
    h = put("metal_office_desk", D)
    put("cassette_player", D @ T((.52, .02, h)) @ RZ(-15)), I.bankers_lamp(D @ T((-.62, .10, h))), quad(D @ T((-.12, -.08, h + .004)) @ RX(-90) @ RZ(6), .21, .23, "bwx_h_may"), put("plastic_thermos", D @ T((.22, .22, h))), cylinder(D @ T((.06, .2, h)), .04, .09, MATS["enamel"], n=20)
    for i in range(14):
        wband(-.4 + rnd.uniform(.12, .44), -1.75 + rnd.uniform(.05, .27), ("bandblue", "bandblue", "bandwhite", "bandyel")[i % 4], h + .004)
    for s in (-1, 1):
        tube([D @ T((.30, -.20, h + .012)) @ RZ(35) @ Vector((s * .015, -.09, 0)), D @ T((.30, -.20, h + .012)) @ RZ(35) @ Vector((-s * .02, .07, 0))], .005, MATS["chrome"]), tube([D @ T((.30, -.20, h + .012)) @ RZ(35) @ Vector((s * .025 + .02 * math.cos(a), -.11 + .02 * math.sin(a), 0)) for a in range(7)], .004, MATS["black"])
    put("modern_arm_chair_01", (-.3, -.85, 0, 200), s=.92), L("SPOT", -.4, 2.3, -1.2, 110, WARM, .05, (-.3, .76, -1.8), angle=80, blend=.8)
    # chart rack, call panel (301 still lit), key hooks, notice about Mrs. Haskell
    R = N @ T((4.6, -.02, 1.0))
    box(R, (-.75, -.16, 0), (.75, 0, 1.15), MATS["bench"], .01)
    for i in range(20):
        x = -.64 + (i % 5) * .32
        box(R @ T((x, -.17, .08 + (i // 5) * .28)) @ RX(-8), (-.13, -.02, 0), (.13, .01, .20), MATS["stainless" if i % 3 else "enamel"], .004)
    P = N @ T((1.0, -.02, 1.55))
    box(P, (-.42, -.05, -.30), (.42, 0, .36), MATS["black"], .01), text(P @ T((0, -.055, .27)), "CALLS", .07, MATS["enamel"], depth=.001)
    for i in range(12):
        q = P @ T((-.30 + (i % 4) * .20, -.055, .13 - (i // 4) * .17))
        cylinder(q @ RX(90), .028, .012, MATS["leda" if i == 0 else "tubeoff"], n=16), text(q @ T((0, 0, -.06)), str(301 + i), .035, MATS["enamel"], depth=.001)
    lamp("POINT", P @ Vector((-.3, -.2, .13)), 4, SODIUM, .03), A.picture(N @ T((2.05, -.03, 1.75)), "bwx_h_nora", .52, -2, 0), A.picture(W @ T((3.6, -.03, 1.75)), "calendar", .36, 2, 0)
    # cot, lockers, coats, kettle, medicine fridge, radio; a card game stopped
    put("vintage_day_bed", (-1.9, 1.75, 0, 180), s=.85), A.garment(-1.7, 1.7, "clothB", 95, .45, 2.0), put("throw_pillows_01", (-2.55, 1.85, .45, 15), s=.8)
    Lk = S @ T((1.3, 0, 0))
    for i in range(4):
        box(Lk, (-1.0 + i * .46, -.45, 0), (-1.0 + (i + 1) * .46 - .01, 0, 1.9), MATS["clinicpaint"], .008), text(Lk @ T((-.77 + i * .46, -.455, 1.62)), ("MAY", "RUTH", "IVY", "JOAN")[i], .07, MATS["ink"], depth=.001), [box(Lk, (-.88 + i * .46, -.455, 1.72 + k * .04), (-.66 + i * .46, -.45, 1.735 + k * .04), MATS["black"]) for k in range(3)]
    Fr = W @ T((1.5, 0, 0))
    box(Fr, (-.36, -.6, 0), (.36, 0, 1.35), MATS["enamel"], .04), box(Fr, (.26, -.64, .55), (.30, -.6, .95), MATS["chrome"], .01), A.picture(Fr @ T((-.05, -.605, 1.0)), "photo1", .16, 4, 0), put("boombox", Fr @ T((0, -.3, 1.35)), s=.8)
    T_ = at(1.35, .55, 0)
    cylinder(T_, .03, .7, MATS["iron"], n=12), cylinder(T_ @ T((0, 0, .70)), .42, .03, MATS["bench"], n=40), [box(T_ @ T((.25 * math.cos(i * 1.1), .25 * math.sin(i * 1.1), .732 + i * .0006)) @ RZ(i * 67), (-.03, -.045, 0), (.03, .045, .001), MATS["enamel"]) for i in range(9)], cylinder(T_ @ T((.1, -.2, .73)), .04, .09, MATS["enamelred"], n=18), put("metal_stool_01", (.75, .75, 0, 0)), A.drop("metal_stool_01", 1.6, 1.15, 40, (85, 0)), put("medical_box", (-2.55, -.3, 0, 90)), put("korean_fire_extinguisher_01", (2.7, -1.35, 0, -90)) if False else None, flat(.1, .3, .004, 2.6, 1.7, "rug_blue"), papers(.4, .2, .008, 5, .6), A.garment(-.95, -1.9 + 3.9, "linen", s=.8)
    I.radiator(W @ T((2.9, 0, 0)), .9), K.tube_light(at(.9, .2, H), 1.2, .28), L("POINT", -2.4, 1.4, -.6, 26, WARM, .15), put("vintage_oil_lamp", (-.75, 2.0, .0)), L("POINT", -.75, .45, 1.9, 22, (1, .6, .28), .05)


# ---------------------------------------------------------------- X-ray
def room_h_xray():
    mats()
    x0, z0, x1, z1, H = -4.0, -2.9, 4.0, 2.9, 3.0
    N, S, W, E = walls(x0, z0, x1, z1, H, dict(E=[(2.4, 1.15, 2.15, "metal", "HALL")]), "tilegreen", "paintcream", 1.5, floor="bluetile", ceil=.08)
    # three plates on the light box, north wall
    B = N @ T((4.7, -.03, 1.72))
    box(B, (-1.12, -.10, -.66), (1.12, .02, .66), MATS["steelgrey"], .015)
    for i in range(3):
        quad(B @ T((-.70 + i * .70, -.105, 0)), .58, 1.2, f"bwx_h_film{i}"), lamp("AREA", B @ Vector((-.70 + i * .70, -.25, 0)), 16, (.75, .9, 1), .5, aim=B @ Vector((-.70 + i * .70, -3, -1)))
    text(B @ T((0, -.105, -.62)), "FRI 27 SEPT", .06, MATS["enamel"], depth=.001) if False else None
    # table on its rails, tube on the ceiling carriage, spare cassettes
    X = at(-.5, .15, 0, 90)
    box(X, (-.32, -.75, 0), (.32, .75, .70), MATS["enamel"], .04), box(X, (-.42, -1.15, .72), (.42, 1.15, .80), MATS["black"], .02), box(X, (-.46, -1.15, .70), (-.42, 1.15, .78), MATS["chrome"], .006), box(X, (.42, -1.15, .70), (.46, 1.15, .78), MATS["chrome"], .006)
    for z in (-.7, 1.0):
        box(at(0, z, H - .06), (-3.4, -.04, 0), (3.4, .04, .06), MATS["stainless"], .005)
    box(at(-.35, .15, H - .14), (-.3, -.95, 0), (.3, .95, .08), MATS["enamel"], .01), tube([at(-.35, .15, H - .1).translation, at(-.35, .15, 2.0).translation], .055, MATS["chrome"]), cylinder(at(-.75, .15, 1.88) @ RY(90), .15, .80, MATS["enamel"], n=36), box(at(-.35, .15, 1.58), (-.17, -.17, 0), (.17, .17, .22), MATS["black"], .02), box(at(-.35, .15, 1.60), (-.10, -.10, -.03), (.10, .10, .0), MATS["leda"]), L("SPOT", -.35, 1.55, .15, 70, (1, .9, .6), .02, (-.35, .8, .15), angle=44, blend=.1)
    tube([at(-.75, .15, 1.95).translation, at(-1.6, .1, 2.2).translation, at(-2.6, -.5, 2.0).translation, at(-3.2, -1.6, 1.2).translation], .03, MATS["black"]), tube([at(-.75, .2, 1.95).translation, at(-1.5, .3, 2.35).translation, at(-2.5, -.3, 2.1).translation, at(-3.2, -1.7, 1.2).translation], .03, MATS["black"])
    # the three who were waiting: arm in a sling, leg in plaster, collar
    A.corpse("supine_patient", -.5, .15, 90, y=.80), cylinder(at(-1.08, .05, .905) @ RY(-90), .088, .44, MATS["cast"], .10, 26)
    A.corpse("sit_man", 3.6, 1.6, -90, pool=.7), mesh("sling", [(-.20, -.23, .74), (.18, -.25, .70), (.16, -.30, .50), (-.12, -.30, .52), (-.02, -.14, .98)], [(0, 1, 2, 3), (0, 4, 1)], at(3.55, 1.6, 0, -90), MATS["cast"])
    A.corpse("sit_woman", -2.9, 2.55, 180, pool=.7), lathe(at(-2.9, 2.44, .70), [(.075, 0), (.10, .0), (.11, .06), (.10, .12), (.075, .12)], MATS["cast"], 28)
    # operator's booth: lead wall with thick glass, console
    C = at(-3.05, -1.85)
    box(at(-2.1, -2.15), (-.05, -.75, 0), (.05, .75, 2.2), MATS["clinicpaint"], .01), box(at(-2.1, -2.0), (-.06, -.34, 1.15), (.06, .34, 1.75), MATS["leadglass"], .004), [box(at(-2.1, -2.0), (-.07, a - .03, 1.12), (.07, a + .03, 1.78), MATS["oldbrass"], .004) for a in (-.36, .36)]
    box(C, (-.75, -.30, 0), (.75, .35, 1.0), MATS["steelgrey"], .02), box(C @ T((0, -.05, 1.0)) @ RX(-20), (-.72, -.30, -.02), (.72, .30, .03), MATS["enamel"], .01)
    for i in range(4):
        cylinder(C @ T((-.5 + i * .33, -.02, 1.03)) @ RX(-20), .075, .03, MATS["dialwhite"], n=24), cylinder(C @ T((-.5 + i * .33, -.24, .955)) @ RX(-20), .03, .04, MATS["black"], n=14)
    lamp("POINT", C @ Vector((0, -.3, 1.5)), 14, SODIUM, .1), A.picture(W @ T((4.6, -.03, 1.7)), "sg_volt" if False else "poster1", .4, 3, 0)
    # lead aprons, film cabinet, bucket of developer, wheelchair queue at the door
    Rk = S @ T((3.4, -.05, 1.5))
    box(Rk, (-.8, -.03, 0), (.8, 0, .05), MATS["bench"], .005)
    for i in range(3):
        I.curtain(Rk @ T((-.5 + i * .5, -.08, 0)), .36, -1.15, .0, "clothB" if i % 2 else "clothD", 4, .05)
    put("drawer_cabinet", (1.55, -2.55, 0, 0)) if False else None
    for i in range(4):
        box(S @ T((5.6 + (i % 2) * .62, -.27, (i // 2) * .70)), (-.30, -.26, 0), (.30, .26, .68), MATS["steelgrey"], .01), box(S @ T((5.6 + (i % 2) * .62, -.55, (i // 2) * .70 + .40)), (-.10, -.02, 0), (.10, 0, .04), MATS["chrome"], .004)
    put("wheelchair_01", (2.6, -2.2, 0, 30)), A.iv_stand(-1.7, 1.4, 20), A.iv_stand(1.9, 1.9, 60, True), A.drop("metal_trash_can", 1.4, 2.4, 20, (88, 0), s=.6), A.trace(1.3, -.8, "drag0", .8, 95, length=2.6), A.trace(2.6, .4, "steps", .5, 80), A.mark(E @ T((3.7, -.03, 1.3)), "hands", .8, 4)
    for i in range(16):                                                     # old plates on the floor
        quad(at(rnd.uniform(-1.6, 3), rnd.uniform(-2.2, 2.2), .006 + i * .0006, rnd.uniform(0, 360)) @ RX(-90), .24, .5, f"bwx_h_film{i % 3 if i % 3 != 1 else 0}") if i < 6 else None
    papers(1.0, .9, .003, 12, 1.4, ("doc0", "doc1", "doc3")), A.glass_bits(.8, -1.6, 100, .5), debris(0, 0, 0, 120, 2.4, "ceil", .013), flat(1.6, 1.0, .004, 2.0, 1.2, "puddle")
    K.tube_light(at(2.2, .3, H), 1.2, .35), K.tube_light(at(-2.6, 1.2, H), 1.2, 0, loose=20), K.beacon(E @ T((2.4, -.02, 2.5)) @ RX(90), 22)


# ---------------------------------------------------------------- stair hall: B1 to 3 round one well
def hstair_y(x, z):
    if x > 3.2:
        return 4.5 if z > 1.1 else 2.25 if z < -2.7 else 2.25 + (z + 2.7) / 3.8 * 2.25
    if z < -2.7:
        return 2.25
    if x < -3.2 and z < 1.1:
        return (1.1 - z) / 3.8 * 2.25
    if abs(x) < .95 and z < 1.7:
        return -2.2 if z < -1.2 else (z - 1.7) / 2.9 * 2.2
    return 0.0


def room_hstair():
    mats()
    x0, z0, x1, z1, H = -4.7, -3.9, 4.7, 3.9, 7.6
    for a, b, c, d in ((x0, z0, -.95, z1), (.95, z0, x1, z1), (-.95, 1.7, .95, z1)):
        box(at(0, 0), (a, -d, -.22), (c, -b, 0), MATS["lino"])
    Fs = {s: wall_frame(s, x0, z0, x1, z1) for s in "NSWE"}
    N, S, W, E = (Fs[s] for s in "NSWE")
    for s, F in Fs.items():
        n = 9.4 if s in "NS" else 7.8
        K.slab(F, n, H, "tilewhite", "paintgreen", 1.35, dict(S=[(3.1 + 4.7 - 0.0, 1.7, 2.2, "swing", "rustpaint", False, 18)]).get(s, ()), band="enamel")
    tall = lambda F, x, y, w=1.05, h=2.1, lab="": I.door_metal(F @ T((x, -.02, y)), w, h, lab)
    # doors on the landings
    tall(N, 2.2, 2.25, lab="WARDS"), tall(N, 6.1, 2.25, lab="DISPENSARY"), tall(E, 4.0 + 1.0 + 1.35, 4.5, lab="DIRECTOR")
    sign(N, 2.2, "h_wards", 1.3, 4.65), sign(N, 6.1, "h_disp", 1.4, 4.65), sign(E, 6.35, "h_dir3", 1.2, 6.9)
    # third floor west side of the upper landing: iron gate of isolation, set in the south wall
    G = S @ T((.75, -.02, 4.5))
    box(G, (-.62, -.02, 0), (.62, .0, 2.3), MATS["black"]), [tube([G @ Vector((-.60 + i * .12, -.05, 0)), G @ Vector((-.60 + i * .12, -.05, 2.25))], .013, MATS["iron"]) for i in range(11)], [box(G, (-.62, -.08, z), (.62, -.03, z + .06), MATS["iron"], .004) for z in (.05, 1.0, 1.2, 2.22)], box(G, (.32, -.12, .98), (.52, -.05, 1.26), MATS["brass"], .01), sign(S, .75, "h_iso3", 1.25, 6.98)
    # landings and flights
    fl = "marblestep"
    def slabt(a, b, c, d, y):
        box(at(0, 0), (a, -d, y - .22), (c, -b, y), MATS[fl], .01)
    slabt(x0, z0, x1, -2.7, 2.25), slabt(3.2, 1.1, x1, z1, 4.5)
    def stairs(M, n, w, rise, run, y0):
        for i in range(n):
            y = y0 + rise * (i + 1)
            box(M, (0, i * run, y - .20), (w, (i + 1) * run + .02, y), MATS[fl], .008), box(M, (0, i * run - .004, y - .035), (w, i * run + .03, y + .004), MATS["yellowline" if i % 4 == 0 else "ironplate"], .003)
    stairs(at(x0, 1.1), 14, 1.5, 2.25 / 14, 3.8 / 14, 0), stairs(at(x1, -2.7, 0, 180), 14, 1.5, 2.25 / 14, 3.8 / 14, 2.25)
    stairs(at(.95, -1.2, 0, 180), 13, 1.9, 2.2 / 13, 2.9 / 13, -2.2)
    box(at(0, 0), (-.95, 1.2, -2.42), (.95, 2.7, -2.2), MATS[fl]), box(at(-1.0, 0), (-.08, -1.7, -2.4), (.05, 2.7, -.2), MATS["tilesq"]), box(at(1.0, 0), (-.05, -1.7, -2.4), (.08, 2.7, -.2), MATS["tilesq"]), box(at(0, -2.7), (-1, 0, -2.4), (1, .1, 2.05), MATS["tilesq"])
    M_ = at(0, -2.7, -2.2)
    K.door_swing(M_ @ T((0, -.12, 0)), 1.5, 2.1, "rustpaint", False, 14), quad(M_ @ T((0, -.04, 2.55)), 1.3, .26, "bwx_h_mo"), lamp("POINT", at(.6, -1.7, -.3).translation, 60, RED, .1), K.caged_bulb(M_ @ T((-.8, -.02, 2.4)) @ RX(90), 12, True, (1, .2, .1))
    r_ = "rustpaint"
    K.rail([(-3.2, 0, 1.1), (-3.2, 2.25, -2.7)], 1.0, r_), K.rail([(-3.2, 2.25, -2.7), (3.2, 2.25, -2.7)], 1.0, r_), K.rail([(3.2, 2.25, -2.7), (3.2, 4.5, 1.1)], 1.0, r_), K.rail([(3.2, 4.5, 1.1), (3.2, 4.5, 3.9)], 1.0, r_), K.rail([(-1.0, 0, 1.7), (-1.0, 0, -2.6)], 1.0, r_), K.rail([(1.0, 0, 1.7), (1.0, 0, -2.6)], 1.0, r_)
    for x in (-3.1, 3.1):
        box(at(x, -2.8), (-.14, -.14, 0), (.14, .14, 2.05), MATS["tilewhite"], .02)
    # numbers of the floors, directory
    text(N @ T((4.15, -.02, 3.9)), "2", .8, MATS["cofferdeep"], depth=.002), text(E @ T((4.6, -.02, 5.9)), "3", .8, MATS["cofferdeep"], depth=.002), text(W @ T((1.0, -.02, 2.2)), "1", .8, MATS["cofferdeep"], depth=.002), quad(S @ T((4.4, -.03, 1.8)), 1.3, .58, "bwx_h_dirs")
    A.mark(W @ T((5.2, -.02, 3.4)), "w_quiet", 1.8, -26), A.mark(E @ T((2.3, -.02, 3.9)), "hands", 1.0, 22), A.mark(E @ T((3.6, -.02, 4.6)), "handdrag", .45, 30)
    # they came down carrying each other; pillow-cases over the steps to deaden them
    A.corpse("prone_medic", 1.9, 2.4, 205, pool=1.3), A.corpse("sit_woman", 2.65, -2.5, 0, pool=.8), A.hospital_bed(at(-1.95, 2.9, 0, 84), bare=True), A.iv_stand(-.4, 2.3, 30, True), A.trace(-2.0, .8, "drag0", .8, 185, length=2.4), A.trace(1.9, .6, "drag1", .75, 175, length=2.2), A.body_bag(-2.2, -.9, 4), A.body_bag(-1.55, -1.1, -6), put("wheelchair_01", at(4.0, -.9, 3.3, 170) @ RX(26)), put("trashbag", (4.2, 3.2)) if False else None, put("trashbag", (-4.2, 3.4)), A.garment(2.4, 3.2, "linen", s=1.5), A.garment(-4.0, 2.4, "linen", s=1.2)
    for i in range(5):
        A.garment(3.95, -2.2 + i * .75, "linen", 90, 2.25 + (.5 + i * .75) / 3.8 * 2.25 + .05, .8)
    papers(.4, 2.6, .002, 18, 1.4), papers(0, -3.3, 2.252, 10, 1.6), debris(0, 2, 0, 140, 1.8, "ceil", .014), A.glass_bits(-2, .4, 90, .4), flat(1.8, 1.9, .004, 2.0, 1.4, "puddle")
    for _ in range(7):
        A.shoe(rnd.uniform(-2.6, 2.8), rnd.uniform(1.9, 3.4), side=rnd.random() < .5)
    # window on the half landing with the moon, tubes under the landings
    Wd = N @ T((8.1, -.01, 3.3))
    box(Wd, (-.62, -.03, 0), (.62, .0, 3.4), MATS["moonglass"]), [box(Wd, (-.62 + i * .41 - .02, -.06, 0), (-.62 + i * .41 + .02, -.02, 3.4), MATS["whitepaint"]) for i in range(4)], [box(Wd, (-.65, -.06, z), (.65, -.02, z + .04), MATS["whitepaint"]) for z in (0, .85, 1.7, 2.55, 3.38)]
    L("AREA", 3.4, 5.4, -3.4, 90, MOON, 1.2, (1.0, 0, .6)), K.tube_light(at(0, -3.3, 2.03), 1.3, .7, energy=50), K.tube_light(at(-3.9, 2.9, 3.6) @ RZ(90), 1.3, .5, energy=60, hang=.1), box(at(-3.9, 2.9), (-.06, -1.0, 3.6), (.06, 1.0, 3.72), MATS["concgrey"]), K.caged_bulb(E @ T((6.35, -.02, 6.75)) @ RX(90), 34, True), K.caged_bulb(N @ T((4.15, -.02, 4.75)) @ RX(90), 40, True, (.85, 1, .88)), L("AREA", 0, 7.4, 0, 170, (.55, .72, 1), 3, (0, 0, 1.0)), box(at(0, 0, H), (x0, -z1, 0), (x1, -z0, .1), MATS["paintgreen"]), pipe_run([(-4.55, 0, 3.75), (-4.55, 7.4, 3.75)], .07), pipe_run([(2.95, 0, 3.8), (2.95, 7.4, 3.8)], .05)


# ---------------------------------------------------------------- laboratory: Nora's hunting ground
def lab_bench(M, w=3.8, d=1.15, sink=None, busy=1):
    """Double-sided island with reagent shelves down the middle; 0.92 high."""
    box(M, (-w / 2 + .05, -d / 2 + .06, .08), (w / 2 - .05, d / 2 - .06, .86), MATS["clinicpaint"], .01), box(M, (-w / 2, -d / 2, .86), (w / 2, d / 2, .92), MATS["black"], .012), box(M, (-w / 2 + .08, -d / 2 + .10, 0), (w / 2 - .08, d / 2 - .10, .09), MATS["black"])
    n = int((w - .1) / .62)
    for s in (-1, 1):
        for i in range(n):
            x = -w / 2 + .1 + (i + .5) * (w - .2) / n
            box(M, (x - .28, s * (d / 2 - .055) - .012, .14), (x + .28, s * (d / 2 - .055) + .012, .60), MATS["clinicpaint"], .006), box(M, (x - .28, s * (d / 2 - .055) - .012, .63), (x + .28, s * (d / 2 - .055) + .012, .83), MATS["clinicpaint"], .006), box(M, (x - .06, s * (d / 2 - .03) - .012, .72), (x + .06, s * (d / 2 - .03) + .012, .74), MATS["chrome"], .004)
    for x in (-w / 2 + .35, w / 2 - .35 if not sink else w / 2 - 1.0):
        for y in (-.1, .1):
            tube([M @ Vector((x, y, .92)), M @ Vector((x, y, 1.75))], .014, MATS["chrome"])
    b = w / 2 - .30 if not sink else w / 2 - .95
    for z in (1.28, 1.66):
        box(M, (-w / 2 + .3, -.14, z), (b, .14, z + .025), MATS["tankglass"], .003)
        for k in range(int((b + w / 2 - .3) / .6)):
            RD.bottles(M @ T((-w / 2 + .62 + k * .6, 0, z + .025)), .55, 6, .22)
    if sink:
        q = M @ T((w / 2 - .42, 0, .92))
        box(q, (-.28, -.32, -.02), (.28, .32, .004), MATS["stainless"], .01), box(q, (-.24, -.28, -.01), (.24, .28, .006), MATS["black"])


def room_h_chem():
    mats()
    x0, z0, x1, z1, H = -5.5, -4.1, 5.5, 4.1, 3.3
    N, S, W, E = walls(x0, z0, x1, z1, H, dict(W=[(4.1, 1.5, 2.2, "swing", "rustpaint", False, 14)], S=[(2.0, 1.05, 2.1, "metal", "COMPOUNDING")], N=[(3.0, 1.5, 2.6, win), (8.0, 1.5, 2.6, win)]), floor="tiledirty", ceil=None)
    K.tile_ceiling(x0, z0, x1, z1, H, .10, .05, "ceil")
    # hatch in the ceiling over the east aisle: open, its lid hanging, something heavy has gone through
    Ht = at(3.55, .2, H)
    box(Ht, (-.55, -.55, -.03), (.55, .55, .14), MATS["black"]), [box(Ht @ RZ(a), (-.62, -.62, -.06), (.62, -.54, .02), MATS["rustpaint"], .008) for a in (0, 90, 180, 270)], box(Ht @ T((-.54, 0, -.03)) @ RY(74), (0, -.52, -.02), (1.04, .52, .02), MATS["clinicpaint"], .008), tube([Ht @ Vector((.3, .4, 0)), Ht @ Vector((.25, .3, -.6)), Ht @ Vector((.35, .28, -.95))], .012, MATS["linen"]), tube([Ht @ Vector((.1, -.4, 0)), Ht @ Vector((.12, -.34, -.8))], .016, MATS["linen"])
    lab_bench(at(-.6, -1.15), 5.0), lab_bench(at(-.6, 1.45), 5.0, sink=True)
    # the centrifuge: end of the northern island towards the east, on its own plinth
    C = at(3.55, -2.9)
    lathe(C, [(0, 0), (.50, 0), (.54, .06), (.54, .74), (.60, .80), (.60, .88), (.52, .96), (.30, .99), (0, .99)], MATS["enamel"], 44), lathe(C, [(.545, .30), (.56, .30), (.56, .38), (.545, .38)], MATS["enamelred"], 44), cylinder(C @ T((0, 0, .985)), .24, .02, MATS["tankglass"], n=36), box(C @ T((0, -.50, .62)), (-.30, -.14, -.16), (.30, .05, .16), MATS["steelgrey"], .015), text(C @ T((0, -.645, .72)), "CENTRIFUGE", .055, MATS["enamel"], depth=.001)
    for i in range(3):
        cylinder(C @ T((-.17 + i * .17, -.64, .60)) @ RX(90), .042, .012, MATS["tubeoff"], n=20)
    L("SPOT", 3.55, 3.1, -2.4, 260, CLINIC, .1, (3.55, .7, -2.9), angle=75, blend=.7)
    # its corner: racks of rotor heads and spare tubes, trunking and thick cables to the switch, warnings, a caged lamp, gas bottles
    for z in (1.42, 1.82):
        box(E @ T((1.9, 0, 0)), (-.95, -.30, z), (.95, 0, z + .03), MATS["stainless"], .004), [tube([E @ Vector((1.9 + q, 0, z - .22)), E @ Vector((1.9 + q, -.26, z))], .010, MATS["chrome"]) for q in (-.8, .8)]
    for i in range(4):
        lathe(E @ T((1.2 + i * .40, -.15, 1.45)), [(0, 0), (.09, 0), (.13, .05), (.13, .10), (.05, .16), (0, .16)], MATS["stainless" if i % 2 else "steelgrey"], 24)
    RD.bottles(E @ T((1.55, -.15, 1.85)), .8, 9, .22), box(E @ T((2.5, -.15, 1.85)), (-.16, -.11, 0), (.16, .11, .20), MATS["enamelred"], .01), box(E @ T((2.18, -.15, 1.85)), (-.10, -.11, 0), (.12, .11, .14), MATS["enamel"], .008)
    for i, z in enumerate((2.45, 2.56)):
        box(N, (8.95, -.07, z), (11.0, 0, z + .07), MATS["steel"], .004), box(E, (0, -.07, z), (3.6, 0, z + .07), MATS["steel"], .004)
    Sw = N @ T((10.35, -.02, 1.35))
    box(Sw, (-.22, -.16, 0), (.22, 0, .62), MATS["steelgrey"], .012), box(Sw, (-.04, -.22, .20), (.04, -.15, .44), MATS["enamelred"], .008), quad(Sw @ T((0, -.165, .53)), .26, .10, "sg_volt"), box(Sw, (-.03, -.08, .6), (.03, 0, 1.12), MATS["steel"], .004)
    for k in range(3):
        tube([Sw @ Vector((-.1 + k * .1, -.07, 0)), Sw @ Vector((-.12 + k * .09, -.09, -.7)), Sw @ Vector((-.3 + k * .08, -.18, -1.30)), C @ Vector((.25 + k * .08, .44, .05))], .018, MATS["black"])
    A.picture(E @ T((3.25, -.03, 1.75)), "bwx_h_spin", .5, -2, 0), K.caged_bulb(E @ T((.75, -.02, 2.2)) @ RX(90), 34, True), RD.oxygen(5.15, -1.35), RD.oxygen(5.15, -1.05)
    A.trace(3.6, -1.7, "steps", .5, 178), papers(4.4, -2.0, .003, 5, .35), put("metal_trash_can", (5.1, -3.75, 0, 0), s=.55)
    # telephone on the west desk, timer on the southern island, tap at its sink
    D = at(-4.75, -2.9, 0, 90)
    h = put("metal_office_desk", D)
    q = D @ T((.42, -.02, h)) @ RZ(-12)
    box(q, (-.12, -.10, 0), (.12, .11, .07), MATS["black"], .025), tube([q @ Vector((-.14, .04, .11)), q @ Vector((-.09, .04, .13)), q @ Vector((.09, .04, .13)), q @ Vector((.14, .04, .11))], .022, MATS["black"]), cylinder(q @ T((0, -.03, .068)) @ RX(14), .055, .012, MATS["enamel"], n=24), K.screen(D @ T((-.45, .1, h)) @ RZ(170), "screen0", .30, .23, 4), papers(-4.75, -2.7, h + .004, 6, .16), put("modern_arm_chair_01", (-4.0, -2.8, 0, 100), s=.9), L("SPOT", -4.4, 2.6, -3.1, 90, WARM, .05, (-4.75, .76, -3.2), angle=70, blend=.8)
    q = at(-1.9, 1.05, .92, 10)
    cylinder(q @ T((0, .02, .09)) @ RX(90), .085, .05, MATS["enamelred"], n=30), cylinder(q @ T((0, -.032, .09)) @ RX(90), .070, .006, MATS["dialwhite"], n=30), box(q @ T((0, -.04, .09)) @ RY(35), (-.005, -.003, 0), (.005, .003, .06), MATS["black"]), [cylinder(q @ T((s * .05, 0, 0)), .008, .03, MATS["chrome"], n=8) for s in (-1, 1)], [lathe(q @ T((s * .05, 0, .17)), [(0, 0), (.035, 0), (.03, .03), (0, .04)], MATS["chrome"], 16) for s in (-1, 1)]
    q = at(1.48, 1.45, .92)
    tube([q @ Vector((.18, .22, 0)), q @ Vector((.18, .22, .34)), q @ Vector((.12, .12, .42)), q @ Vector((.05, .02, .36)), q @ Vector((.05, .02, .26))], .016, MATS["chrome"]), K.valve(q @ T((.18, .16, .16)), .05, "enamelred")
    # wall benches, fume cupboard, drug cabinet, fridge
    Fh = E @ T((6.6, 0, 0))
    box(Fh, (-.95, -.75, 0), (.95, 0, .88), MATS["clinicpaint"], .01), box(Fh, (-.95, -.75, .88), (.95, 0, .94), MATS["black"], .008), box(Fh, (-.95, -.10, .94), (.95, 0, 2.4), MATS["enamel"]), [box(Fh, (s * .95 - .05, -.75, .94), (s * .95 + .05, 0, 2.4), MATS["enamel"], .01) for s in (-1, 1)], box(Fh, (-1.0, -.78, 2.05), (1.0, 0, 2.7), MATS["enamel"], .01), box(Fh, (-.90, -.74, 1.5), (.90, -.72, 2.05), MATS["tankglass"]), lamp("AREA", Fh @ Vector((0, -.4, 2.0)), 40, (.7, 1, .85), .8, aim=Fh @ Vector((0, -.4, 0))), put("chemistry_set", Fh @ T((-.3, -.35, .94))), put("bunsen_burner", Fh @ T((.45, -.35, .94)))
    Cb = S @ T((7.0, 0, 0))
    box(Cb, (-1.1, -.42, 0), (1.1, 0, .94), MATS["stainless"], .015), box(Cb, (-1.1, -.05, .94), (1.1, 0, 2.1), MATS["enamel"]), box(Cb, (-1.1, -.42, 2.02), (1.1, 0, 2.1), MATS["stainless"], .01), [box(Cb, (q - .03, -.42, .94), (q + .03, 0, 2.02), MATS["stainless"], .005) for q in (-1.07, 0, 1.07)], [box(Cb, (-1.04, -.38, q - .012), (1.04, -.05, q), MATS["chrome"]) for q in (1.35, 1.7)], box(Cb, (-1.02, -.43, .95), (1.02, -.41, 2.02), MATS["tankglass"]), box(Cb, (-1.02, -.422, 1.99), (1.02, -.10, 2.02), MATS["tubelight"])
    for z in (1.0, 1.35, 1.7):
        for k in range(3):
            RD.bottles(Cb @ T((-.66 + k * .66, -.25, z)), .6, 7, .24)
    lamp("AREA", Cb @ Vector((0, -.5, 1.98)), 26, (.6, .85, 1), .8, aim=Cb @ Vector((0, .1, 1.2)))
    Bw = N @ T((5.5, 0, 0))
    box(Bw, (-1.1, -.5, 0), (1.1, 0, .86), MATS["clinicpaint"], .01), box(Bw, (-1.1, -.55, .86), (1.1, 0, .92), MATS["black"], .008), put("industrial_microscope", Bw @ T((-.5, -.28, .92)), s=.8), put("vintage_microscope", Bw @ T((.2, -.28, .92))), [lathe(Bw @ T((.6 + .11 * i, -.2, .92)), [(0, 0), (.03, 0), (.03, .14), (.012, .18), (.012, .22), (0, .22)], MATS["vial4" if i % 2 else "vial1"], 14) for i in range(4)]
    # nobody has worked here since Friday: stools, broken glass everywhere (it rings), her drip stand's wheel marks, slippers
    for x, z, f in ((-2.6, .1, 0), (.4, .2, 1), (-1.4, 2.7, 0), (1.2, 2.75, 1), (1.6, -2.4, 0)):
        put("metal_stool_01", (x, z, 0, rnd.uniform(0, 90))) if not f else A.drop("metal_stool_01", x, z, rnd.uniform(0, 360), (86, 0))
    A.glass_bits(-.3, .2, 260, .8), A.glass_bits(3.0, 1.7, 180, .5), A.glass_bits(-3.6, 1.0, 120, .4), A.corpse("sit_medic", -5.15, 1.9, 90, pool=.9), A.corpse("prone_medic", 4.3, 2.1, 20, pool=1.1), A.trace(3.6, .5, "drag0", .8, 178, length=2.6), A.trace(-3.8, -.6, "steps", .45, 185), A.mark(E @ T((2.6, -.03, 1.25)), "handdrag", .45, 4), A.mark(E @ T((3.4, -.03, 1.35)), "hands", 1.3, 4), A.mark(S @ T((4.0, -.03, 1.8)), "w_quiet", 1.5, -3)
    papers(-2.0, .2, .003, 14, 1.2), papers(.8, 3.2, .003, 10, .8), debris(0, 0, 0, 160, 3.4, "ceil", .014), flat(1.6, 2.4, .004, 2.2, 1.0, "puddle"), flat(-3.2, -.2, .004, 1.8, 1.4, "puddle"), A.rubble(3.5, .3, .35, .5, mat="ceil", wood=False)
    K.tube_light(at(-2.4, -.0, H), 1.3, .75), K.tube_light(at(1.2, .1, H), 1.3, .25), K.tube_light(at(-.4, 3.0, H), 1.3, 0, loose=26), K.tube_light(at(4.3, 1.8, H), 1.3, .5), L("AREA", 3.55, 3.2, .2, 1.2, (1, .5, .35), .5, (3.55, 0, .2))


# ---------------------------------------------------------------- compounding room
def room_h_mix():
    mats()
    x0, z0, x1, z1, H = -2.8, -2.4, 2.8, 2.4, 2.8
    N, S, W, E = walls(x0, z0, x1, z1, H, dict(N=[(1.1, 1.05, 2.1, "metal", "LABORATORY")], W=[(1.3, 1.0, 2.1, "metal", "DISPENSARY")]), "tilewhite", "paintcream", 1.6, floor="tiledirty", ceil=.05)
    # the bench under a hood: three burettes over one measuring glass (glass, drops live)
    D = at(.75, -1.75)
    box(D, (-1.3, -.45, 0), (1.3, .60, .88), MATS["stainless"], .012), box(D, (-1.34, -.50, .88), (1.34, .62, .93), MATS["stainless"], .01), box(D, (-1.3, .55, .93), (1.3, .62, 2.1), MATS["tilewhite"]), box(D, (-1.34, -.10, 2.1), (1.34, .62, 2.35), MATS["stainless"], .02), box(D, (-1.1, .1, 2.085), (1.1, .4, 2.10), MATS["tubelight"]), lamp("AREA", D @ Vector((0, .2, 2.05)), 60, CLINIC, 1.2, aim=D @ Vector((0, -.1, .9)))
    for i, m in enumerate(("vial3", "vial4", "vial0")):
        x = -.45 + i * .45
        q = D @ T((x, .18, .93))
        box(q, (-.09, -.07, 0), (.09, .07, .015), MATS["iron"], .004), tube([q @ Vector((0, .05, 0)), q @ Vector((0, .05, .95))], .008, MATS["chrome"]), box(q @ T((0, 0, .72)), (-.02, -.01, 0), (.02, .06, .02), MATS["iron"]), cylinder(q @ T((0, -.01, .32)), .020, .60, MATS["tankglass"], n=16), cylinder(q @ T((0, -.01, .32)), .016, .28 + .1 * i, MATS[m], n=14), cylinder(q @ T((0, -.01, .22)), .006, .10, MATS["tankglass"], n=10), box(q @ T((0, -.01, .29)), (-.03, -.008, 0), (.03, .008, .02), MATS["enamelred"], .003), text(q @ T((0, -.075, .02)), "ABC"[i], .06, MATS["ink"], depth=.001)
        box(q, (-.05, -.071, .0), (.05, -.069, .09), MATS["enamel"])
    lathe(D @ T((0, -.22, .93)), [(0, .004), (.05, .004), (.055, .16), (.062, .165)], MATS["tankglass"], 26), put("binder_notebook", D @ T((.95, -.2, .93)) @ RZ(-15)), put("medical_tape", D @ T((-1.05, -.2, .93))), put("bleach_bottle", D @ T((1.15, .2, .93)))
    # whiteboard, scales, shelves of empty jars, autoclave, sink
    Wb = E @ T((2.6, -.03, 1.65))
    box(Wb, (-.95, -.03, -.58), (.95, 0, .58), MATS["stainless"], .01), quad(Wb @ T((0, -.034, 0)), 1.82, 1.09, "bwx_h_dose"), box(Wb, (-.6, -.09, -.60), (.6, 0, -.57), MATS["stainless"], .004), lamp("SPOT", Wb @ Vector((0, -1.0, 1.0)), 70, CLINIC, .1, aim=Wb @ Vector((0, 0, 0)), angle=85, blend=.8)
    Sf = S @ T((2.6, 0, 0))
    for z in (.10, .55, 1.0, 1.45, 1.9):
        box(Sf, (-1.9, -.36, z), (1.3, 0, z + .03), MATS["panelwhite"], .004)
        for k in range(5):
            RD.bottles(Sf @ T((-1.58 + k * .64, -.19, z + .03)), .58, 6 if z > .5 else 3, .28)
    for x in (-1.9, -.3, 1.3):
        box(Sf, (x - .015, -.36, 0), (x + .015, 0, 2.2), MATS["panelwhite"], .004)
    Au = S @ T((4.95, 0, 0))
    box(Au, (-.45, -.7, 0), (.45, 0, 1.6), MATS["stainless"], .03), cylinder(Au @ T((0, -.70, 1.0)) @ RX(90), .30, .06, MATS["steelgrey"], n=36), K.valve(Au @ T((0, -.80, 1.0)), .13, "chrome"), cylinder(Au @ T((.28, -.70, 1.45)) @ RX(90), .05, .02, MATS["dialwhite"], n=20)
    put("metal_stool_01", (.6, -.65, 0, 10)), put("industrial_storage_cart", (-2.15, .75, 0, 90), s=.8), put("cardboard_box_01", (-2.2, 1.65, 0, 12)), put("medical_box", (-2.15, .75, .82, 100), s=.8), A.corpse("prone_medic", .5, .75, 100, pool=1.0), A.trace(-.7, -.6, "steps", .5, 160), A.mark(N @ T((2.35, -.03, 1.35)), "hands", .6, 5) if False else None, papers(-.6, .3, .003, 9, .8), A.glass_bits(1.3, .3, 160, .5), debris(0, 0, 0, 70, 1.5, "ceil", .012), flat(-.9, .9, .004, 1.8, 1.1, "puddle"), A.picture(W @ T((3.6, -.03, 1.75)), "poster1", .42, 2, 0)
    K.tube_light(at(-.6, .6, H), 1.2, .40), L("POINT", -2.2, 2.2, -1.6, 14, WARM, .2)


# ---------------------------------------------------------------- isolation, third floor: Mrs. Haskell's room
def room_h_iso():
    mats()
    x0, z0, x1, z1, H = -5.0, -3.6, 5.0, 3.6, 2.9
    def gate(F, w, h):
        K.door_open(F, w, h, 1.6), [tube([F @ T((-w / 2, 0, 0)) @ RZ(-62) @ Vector((.03 + i * .12, 0, .02)), F @ T((-w / 2, 0, 0)) @ RZ(-62) @ Vector((.03 + i * .12, 0, h - .05))], .013, MATS["iron"]) for i in range(int(w / .12) + 1)], [box(F @ T((-w / 2, 0, 0)) @ RZ(-62), (0, -.02, z), (w, .02, z + .05), MATS["iron"], .004) for z in (.05, 1.05, h - .1)]
    N, S, W, E = walls(x0, z0, x1, z1, H, dict(W=[(3.6, 1.2, 2.2, gate)], E=[(3.6, 1.6, 2.2, "swing", "rustpaint", False, 16)], N=[(1.7, 1.3, 2.4, win), (5.0, 1.3, 2.4, win), (8.3, 1.3, 2.4, win)]), "tilewhite", "paintgreen", 1.35, ceil=.08)
    # partitions: three glazed rooms to the north, two padded cells to the south; corridor 2 m wide
    def part(x_a, x_b, z, door, glass="dirtyglass", face=0):
        M = at(x_a, z, 0, 0)
        n = x_b - x_a
        for a, b in ((0, door - .5), (door + .5, n)):
            if b - a > .05:
                box(M, (a, -.05, 0), (b, .05, 1.0), MATS["tilewhite"]), box(M, (a, -.05, 2.25), (b, .05, H), MATS["paintgreen"]), quad(M @ T(((a + b) / 2, 0, 1.62)), b - a, 1.25, glass)
                for k in range(int((b - a) / .85) + 2):
                    x = min(b, a + k * .85)
                    box(M, (x - .03, -.05, 1.0), (x + .03, .05, 2.25), MATS["whitepaint"], .004)
                box(M, (a, -.07, .98), (b, .07, 1.03), MATS["bench"], .006)
        box(M, (door - .5, -.05, 2.15), (door + .5, .05, H), MATS["paintgreen"])
    part(-5, -1.7, -1.1, 2.4), part(-1.7, 1.7, -1.1, .9), part(1.7, 5, -1.1, 2.4)
    for x in (-1.7, 1.7):
        box(at(x, 0), (-.05, 1.1, 0), (.05, 3.6, H), MATS["paintgreen"])
    part(-5, 0, 1.2, 1.2), part(0, 5, 1.2, 3.8), box(at(0, 0), (-.05, -3.6, 0), (.05, -1.2, H), MATS["paintgreen"])
    # 301, the middle one: ten months of somebody's life. No light of its own, she never needed one
    P = at(-.55, -2.55, 0, 0)
    A.hospital_bed(P), A.garment(-.55, -2.4, "clothB", 0, .62, 1.7), put("GreenChair_01", (1.05, -2.0, 0, -120), s=.9), put("vintage_radio_transceiver", (1.3, -3.2, .62, -20)) if False else None, put("painted_wooden_nightstand", (.45, -3.25, 0, 0), s=.9), put("standing_picture_frame_01", (.35, -3.2, .55, 10)), put("boombox", (1.25, -3.25, .0, -20), s=.8), lathe(at(.62, -3.25, .55), [(0, 0), (.05, 0), (.06, .12), (.035, .2), (.045, .22), (0, .22)], MATS["enamelred"], 18), [tube([at(.62, -3.25, .75).translation, at(.62 + .1 * math.cos(a), -3.25 + .06 * math.sin(a), 1.02).translation], .004, MATS["wreath"]) for a in (0, 1.6, 3.2, 4.8)]
    quad(N @ T((6.35, -.03, 1.75)) if False else at(1.64, -2.9, 1.7, -90), .62, .67, "bwx_h_weeks"), quad(at(.72, -1.04, 1.7), .5, .25, "bwx_h_nora") if False else A.picture(at(-1.3, -1.02, 1.65), "bwx_h_nora", .5, 1, 0), text(at(-.8, -1.03, 2.45), "301", .22, MATS["ink"], depth=.002), text(at(-2.6 - 0, -1.03, 2.45), "302", .22, MATS["ink"], depth=.002), text(at(4.1, -1.03, 2.45), "303", .22, MATS["ink"], depth=.002)
    for i in range(3):
        cylinder(at(.2 + i * .12, -3.05 + .05 * i, .55 if i < 1 else 0), .04, .09, MATS["enamel"], n=18)
    A.trace(-.4, -1.6, "steps", .45, 180), A.mark(at(-1.6, -2.2, 1.0, 90), "tally", .7, 2)
    # hatch to the crawl space above her bed: she leaves by it
    box(at(.9, -2.7, H - .05), (-.4, -.4, 0), (.4, .4, .06), MATS["black"]), box(at(.9, -2.7, H - .05) @ T((-.4, 0, 0)) @ RY(66), (0, -.4, -.015), (.8, .4, .015), MATS["rustpaint"], .006)
    # 302 bed with straps; 303 oxygen tent torn
    A.hospital_bed(at(-3.9, -2.5), bare=True), A.iv_stand(-3.2, -3.1, 20), A.corpse("supine_patient", -3.9, -2.5, 180, y=.60), A.hospital_bed(at(3.2, -2.55), bare=False), A.iv_stand(3.95, -3.0, 50), RD.oxygen(4.6, -3.2), RD.oxygen(4.3, -3.25)
    for s in (-1, 1):
        I.curtain(at(3.2 + s * .55, -2.5, 0, 90), 1.5, .7, 1.9, "tankglass", 6, .05)
    for y in (-.25, .45):
        tube([at(-4.35, -2.5 + y, .62).translation, at(-4.12, -2.5 + y, .86).translation, at(-3.68, -2.5 + y, .86).translation, at(-3.45, -2.5 + y, .62).translation], .016, MATS["clothC"])
    # south cells: padded
    for a, b in ((-4.9, -.1), (.1, 4.9)):
        for i in range(int((b - a) / .6)):
            for z in (.05, .85):
                box(S @ T((5 - (a + .3 + i * .6), 0, z)), (-.29, -.07, 0), (.29, 0, .78), MATS["mattress"], .05)
    RL.mattress(-3.8, 2.7, 80, 0, "linen"), RL.mattress(1.4, 2.8, 95, 0, "linen"), A.corpse("curl_patient", 1.4, 2.75, 100, y=.18), A.mark(S @ T((7.9, -.09, 1.2)), "claws", .9, 4), A.mark(S @ T((2.2, -.09, 1.3)), "w_theyhear", 1.7, -3)
    # corridor: blankets laid down against footsteps, tipped cart
    for i in range(6):
        A.garment(-4.0 + i * 1.6, .05 + rnd.uniform(-.1, .1), "linen", 90 + rnd.uniform(-12, 12), .004, 1.5)
    A.corpse("sit_medic", 2.7, .95, 180, pool=.9), A.drop("tool_cart", -2.9, .75, 70, (0, 88), s=.8), put("wheelchair_01", (4.3, .75, 0, -110)), A.trace(.6, 0, "drag1", .7, 92, .02, 2.6), papers(-1.6, .1, .02, 10, 1.0), A.glass_bits(2.0, -.7, 160, .4), debris(0, 0, 0, 120, 3.4, "ceil", .013), flat(3.2, .1, .02, 1.8, .9, "puddle")
    sign(E, 3.6, "h_iso3", .01) if False else quad(E @ T((3.6, -.03, 2.45)), 1.4, .36, "sg_theatre")
    K.tube_light(at(-3.4, .05, H), 1.2, .55), K.tube_light(at(.6, .05, H), 1.2, 0, loose=22), K.tube_light(at(3.4, .05, H), 1.2, .30), K.caged_bulb(W @ T((3.6, -.02, 2.45)) @ RX(90), 20, True), L("SPOT", .3, 2.6, -1.6, 40, WARM, .1, (.4, .5, -3.0), angle=80, blend=.8), L("POINT", -2.4, 2.2, 2.4, 18, COLD, .2), L("POINT", 3.4, 2.2, 2.4, 18, COLD, .2)


# ---------------------------------------------------------------- the director
def room_h_dir():
    mats()
    x0, z0, x1, z1, H = -4.2, -3.2, 4.2, 3.2, 3.2
    N, S, W, E = walls(x0, z0, x1, z1, H, dict(W=[(2.0, 1.0, 2.1, "wood")], S=[(1.7, 1.0, 2.1, "wood")], N=[(2.5, 1.4, 2.7, win), (6.0, 1.4, 2.7, win)]), "panelwood", "paperolive", 1.5, "mahogany", "floorwood", None)
    box(at(0, 0, H), (x0, -z1, 0), (x1, -z0, .1), MATS["coffer"]), [box(at(x0 + i * 2.1, 0), (-.08, -z1, H - .16), (.08, -z0, H), MATS["mahogany"], .01) for i in range(1, 4)], flat(.4, .2, .004, 4.6, 3.2, "rug_red")
    for F, x in ((N, .85), (N, 4.25), (N, 7.65)):
        I.curtain(F @ T((x, -.10, 0)), .7, .1, 2.8, "clothA", 6, .07)
    # the model of the hospital on its table: H of three wings, four floors as separate slabs with windows (lights live), brass buttons
    Mt = at(.3, .55)
    box(Mt, (-1.15, -.75, .70), (1.15, .75, .78), MATS["mahogany"], .015), [box(Mt, (a - .05, b - .05, 0), (a + .05, b + .05, .70), MATS["mahogany"], .01) for a in (-1.0, 1.0) for b in (-.62, .62)], box(Mt, (-1.0, -.60, .78), (1.0, .60, .80), MATS["feltgreen"], .004), quad(Mt @ T((0, -.755, .74)), .5, .0625, "bwx_h_model")
    for f in range(4):
        z = .80 + f * .125
        for a, b, c, d in ((-.62, -.16, .62, .16), (-.86, -.46, -.58, .46), (.58, -.46, .86, .46)):
            box(Mt, (a, b, z + .008), (c, d, z + .118), MATS["modelwhite"], .003), box(Mt, (a - .012, b - .012, z), (c + .012, d + .012, z + .010), MATS["marblewhite"], .002)
        for i in range(11):
            box(Mt, (-.52 + i * .10, -.164, z + .035), (-.48 + i * .10, -.158, z + .085), MATS["hole"])
        for s in (-.72, .72):
            for i in range(3):
                box(Mt, (s - .09 + i * .075, -.464, z + .035), (s - .05 + i * .075, -.458, z + .085), MATS["hole"])
        cylinder(Mt @ T((-.24 + f * .16, -.52, .80)), .026, .012, MATS["oldbrass"], n=20), text(Mt @ T((-.24 + f * .16, -.565, .803)) @ RX(-90), ("B", "1", "2", "3")[f], .035, MATS["enamel"], depth=.0005)
    box(Mt, (-.10, -.20, 1.30), (.10, .0, 1.36), MATS["modelwhite"], .003), [lathe(Mt @ T((x, y, .80)), [(0, 0), (.006, 0), (.006, .03), (.035, .045), (.028, .09), (0, .12)], MATS["feltgreen"], 9) for x, y in ((-.4, -.36), (-.28, -.42), (.3, -.38), (.42, -.33), (-.95, .3), (.95, -.1), (.2, .42), (-.2, .4))], L("SPOT", .3, 2.9, .9, 170, WARM, .06, (.3, .9, .55), angle=62, blend=.7)
    # his desk before the windows; second tape, the stub of the suspension, a list of names
    D = at(1.9, -1.7, 0, 180)
    box(D, (-1.05, -.45, .74), (1.05, .45, .80), MATS["mahogany"], .015), box(D, (-1.0, -.40, 0), (-.50, .40, .74), MATS["mahogany"], .01), box(D, (.50, -.40, 0), (1.0, .40, .74), MATS["mahogany"], .01), box(D, (-.5, -.38, .1), (.5, -.35, .74), MATS["mahogany"]), box(D, (-.62, -.32, .80), (.62, .30, .806), MATS["feltgreen"], .002)
    I.bankers_lamp(D @ T((-.70, .1, .80))), put("cassette_player", D @ T((.45, .02, .806)) @ RZ(200)), quad(D @ T((-.10, .02, .81)) @ RX(-90) @ RZ(8), .25, .20, "bwx_h_leave"), papers(2.0, -1.75, .808, 5, .16), put("ArmChair_01", (1.9, -2.55, 0, 180), s=.95) if False else put("modern_arm_chair_01", (1.8, -2.5, 0, 190)), L("SPOT", 1.9, 2.5, -1.2, 120, WARM, .05, (1.9, .8, -1.75), angle=80, blend=.8)
    A.corpse("slump_man", 1.8, -2.45, 190, y=.02), A.mark(D @ T((.2, .0, .815)) @ RX(-90), "spatter1", .35) if False else None
    # portraits, bookcase, safe, globe, drinks: bottled water only
    for i, (x, w_) in enumerate(((2.0, .7), (3.4, .62), (4.8, .62))):
        A.picture(E @ T((x, -.05, 1.95)), ("bwx_h_water", "photo3", "photo4")[i], w_ * .75, 0, 0), box(E @ T((x, -.02, 1.95)), (-w_ * .46, 0, -w_ * .58), (w_ * .46, .02, w_ * .58), MATS["gilt"] if "gilt" in MATS else MATS["oldbrass"], .01)
    Bc = S @ T((5.6, 0, 0))
    box(Bc, (-1.4, -.32, 0), (1.4, 0, 2.2), MATS["mahogany"], .015)
    for z in (.12, .52, .92, 1.32, 1.72):
        box(Bc, (-1.34, -.335, z), (1.34, -.30, z + .34), MATS["hole"]), box(Bc, (-1.4, -.39, z - .03), (1.4, -.30, z), MATS["mahogany"], .004)
        x = -1.30
        while x < 1.25:
            w_ = rnd.uniform(.025, .06)
            if rnd.random() < .9:
                box(Bc, (x, -.375, z), (x + w_, -.32, z + rnd.uniform(.22, .32)), MATS[rnd.choice(("clothA", "clothB", "feltgreen", "leather" if "leather" in MATS else "bench", "burlap"))], .003)
            x += w_ + .004
    Sb = E @ T((3.4, 0, 0))
    box(Sb, (-1.2, -.42, 0), (1.2, 0, .82), MATS["mahogany"], .015), [lathe(Sb @ T((-.9 + i * .13, -.2, .82)), [(0, 0), (.035, 0), (.035, .16), (.012, .21), (.012, .24), (0, .24)], MATS["tankglass"], 16) for i in range(6)], put("mantel_clock_01", Sb @ T((.5, -.2, .82))), put("marble_bust_01", Sb @ T((1.0, -.2, .82)), s=.6)
    lathe(at(-3.6, 2.4), [(0, 0), (.22, 0), (.24, .03), (.03, .06), (.03, .55), (.2, .62), (.2, .64), (0, .64)], MATS["mahogany"], 26), lathe(at(-3.6, 2.4, .60), [(.30 * math.sin(math.pi * i / 16), .30 - .30 * math.cos(math.pi * i / 16)) for i in range(17)], MATS["rustgreen"], 32)
    Sa = W @ T((4.9, 0, 0))
    box(Sa, (-.45, -.55, 0), (.45, 0, .95), MATS["steelgrey"], .02), cylinder(Sa @ T((-.1, -.56, .55)) @ RX(90), .09, .04, MATS["chrome"], n=26), box(Sa @ T((-.45, -.55, .05)) @ RZ(-70), (0, -.05, 0), (.86, 0, .85), MATS["steelgrey"], .01), papers(-3.3, .2, .006, 8, .4)
    put("Sofa_01", (-1.5, 2.55, 0, 180), s=.9) if False else put("ArmChair_01", (-1.9, 1.2, 0, 60)), A.drop("vintage_suitcase", -1.0, -1.7, 30, (0, 0), 0, only="suitcase_01"), A.garment(-1.4, -1.2, "clothB", 20), A.garment(-.4, -2.0, "linen", 80), papers(-.8, -1.0, .006, 14, .9, ("doc0", "doc1", "doc2")), A.trace(3.2, -.2, "steps", .5, 170, .006), I.radiator(N @ T((6.0, -.0, 0)), 1.1)
    L("AREA", 0, 3.0, 0, 26, WARM, 3.0, (0, 0, 0)), L("POINT", -3.4, 2.0, -2.2, 16, WARM, .2), L("AREA", 1.4, 2.9, 1.6, 26, WARM, .7, (1.4, 1.0, 3.2)), L("SPOT", 3.2, 2.9, .2, 60, WARM, .05, (4.2, 1.9, .2), angle=80, blend=.8)


# ---------------------------------------------------------------- cold store and the giant lift: the hospital ends here
def room_h_cold():
    mats(), LK_.materials(), PK.plain("aqualight", (.10, .55, .72), .4, emit=1.8)
    x0, z0, x1, z1, H = -6.5, -4.2, 6.5, 4.2, 5.4
    I.floor(x0, z0, x1, z1, "concgrey"), box(at(0, 0, H), (x0, -z1, 0), (x1, -z0, .1), MATS["concgrey"])
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    K.slab(W, 8.4, H, "tilesq", "frostwhite", 2.4, [(3.0, 1.2, 2.2, "metal", "MORGUE")]), K.slab(N, 13, H, "frostwhite", "concgrey", 3.0), K.slab(S, 13, H, "frostwhite", "concgrey", 3.0)
    for F in (N, S):                                                        # insulated panels, evaporators high up breathing frost
        for i in range(6):
            box(F, (i * 1.18 + .02, -.05, .12), (i * 1.18 + 1.16, 0, 2.95), MATS["frostwhite"], .02)
        for x in (1.8, 4.8):
            q = F @ T((x, 0, 3.3))
            box(q, (-.95, -.75, 0), (.95, 0, .75), MATS["steel"], .02), [cylinder(q @ T((s * .45, -.75, .37)) @ RX(90), .30, .03, MATS["black"], n=30) for s in (-1, 1)], [tube([q @ T((s * .45, -.79, .37)) @ Vector((r * math.cos(a * .35), 0, r * math.sin(a * .35))) for a in range(19)], .006, MATS["steel"]) for s in (-1, 1) for r in (.1, .2, .29)], [tube([q @ Vector((-.9 + k * .12, -.70, 0)), q @ Vector((-.9 + k * .12, -.70, -rnd.uniform(.05, .32)))], .010, MATS["frostwhite"]) for k in range(16)]
    # racks: 38 came by train; white bags numbered, half the shelves already empty
    def rack(x, z, a, n=2, fill=(1, 1, 0)):
        M = at(x, z, 0, a)
        for px in (-1.15, 1.15):
            for py in (-.42, .42):
                box(M, (px - .04, py - .04, 0), (px + .04, py + .04, 2.55), MATS["bluelamp"] if False else MATS["steelgrey"], .005)
        for k, y in enumerate((.25, 1.05, 1.85)):
            box(M, (-1.2, -.46, y), (1.2, .46, y + .05), MATS["steel"], .006)
            if fill[k]:
                P = M @ T((0, 0, y + .05)) @ RZ(90)
                o = A.body_bag(P.translation.x, -P.translation.y, a + 90, P.translation.z, False)
                box(M, (.78, -.30, y + .14), (.98, -.28, y + .26), MATS["enamel"]), text(M @ T((.88, -.305, y + .20)), str(rnd.randrange(300, 412)), .07, MATS["ink"], depth=.001)
    rack(-4.4, -3.45, 0, fill=(1, 1, 1)), rack(-1.8, -3.45, 0, fill=(1, 0, 1)), rack(-3.6, 3.45, 180, fill=(0, 1, 0)), rack(-1.0, 3.45, 180, fill=(1, 0, 0)), rack(-3.0, .35, 0, fill=(1, 1, 0))
    # east half: the lift. Platform 5 x 5 m flush with the floor, four toothed columns, yellow gates up, shaft in the concrete going down white
    X0 = 1.2
    box(at(0, 0), (X0, -2.7, -.02), (x1 - .2, 2.7, .02), MATS["steel"], .01)
    for i in range(12):
        for j in range(12):
            if (i + j) % 2:
                box(at(X0 + .25 + i * .42, -2.45 + j * .44), (-.12, -.015, .02), (.12, .015, .027), MATS["railsteel"])
    for a, b, c, d in ((X0, -2.85, x1, -2.65), (X0, 2.65, x1, 2.85), (X0 - .2, -2.85, X0, 2.85)):
        n = int(max(c - a, d - b) / .4)
        for i in range(n):
            q = (a + (c - a) * i / n, b, a + (c - a) * (i + 1) / n, d) if c - a > d - b else (a, b + (d - b) * i / n, c, b + (d - b) * (i + 1) / n)
            box(at(0, 0), (q[0], -q[3], .0), (q[2], -q[1], .024), MATS["yellowline" if i % 2 else "black"])
    for x in (X0 + .1, x1 - .35):
        for z in (-2.95, 2.95):
            P = at(x, z)
            box(P, (-.22, -.18, 0), (.22, .18, H), MATS["steelgrey"], .02), box(P, (-.08, -.24 if z > 0 else .18, 0), (.08, -.18 if z > 0 else .24, H), MATS["railsteel"])
            for i in range(int(H / .12)):
                box(P, (-.08, -.27 if z < 0 else .24, i * .12) if False else (-.08, .24 if z < 0 else -.27, i * .12), (.08, .27 if z < 0 else -.24, i * .12 + .06), MATS["railsteel"])
    # east wall: the laboratory's own door panel behind the platform, white and clean, light seams, Kronos mark
    LK_.wall(E @ T((1.3, -.05, 0)), 5.8, 4.4, [(1.5, 2.8, 2.9, "doorshut", "LEVEL  -60", "lline")], lit=1.0, energy=40), K.slab(E @ T((0, .1, 0)), 8.4, H, "concgrey", None), quad(E @ T((4.2, -.16, 3.72)), 3.0, .6, "bwx_h_lift")
    # control pillar with the card reader (light live), klaxon, chain hoist
    Cp = at(.55, -2.2, 0, -90)
    box(Cp, (-.20, -.14, 0), (.20, .14, 1.15), MATS["yellowline"], .02), box(Cp @ T((0, -.05, 1.15)) @ RX(-25), (-.22, -.18, 0), (.22, .18, .06), MATS["black"], .01), box(Cp @ T((.05, -.06, 1.21)) @ RX(-25), (-.03, -.08, 0), (.03, .08, .008), MATS["bandblue"]), [cylinder(Cp @ T((-.12, -.10 + i * .1, 1.19 + i * .045)) @ RX(-25), .025, .03, MATS[("enamelred", "rustgreen")[i]], n=16) for i in range(2)], K.beacon(at(X0 + .1, -2.95, H - .9) @ T((0, .3, 0)), 40, (1, .55, .08), "leda"), K.beacon(at(X0 + .1, 2.95, H - .9) @ T((0, -.3, 0)), 30, (1, .55, .08), "leda")
    # loading: hand trolleys with crates of the pharmacy firm, stretcher with straps, guard with the blue card
    put("hand_truck", (-.5, 1.4, 0, 140)), put("industrial_storage_cart", (3.0, 1.7, .02, 5)), A.hospital_bed(at(4.3, -1.2, .02, 72), bare=True), A.iv_stand(3.4, -1.9, 20)
    for i, (x, z, a, y) in enumerate(((-5.9, 2.2, 5, 0), (-5.9, 2.9, -4, 0), (-5.85, 2.5, 8, .62), (2.0, 2.1, 10, .02))):
        q = at(x, z, y, a)
        box(q, (-.35, -.30, 0), (.35, .30, .60), MATS["frostwhite"], .02), box(q, (-.36, -.31, .26), (.36, .31, .34), MATS["bandblue"], .004), text(q @ T((0, -.312, .46)), "KRONOS", .11, MATS["ink"], depth=.001), box(q, (-.36, -.31, .56), (.36, .31, .61), MATS["steel"], .01)
    A.corpse("sit_hazmat", .15, -3.4, 10, pool=.9), A.corpse("prone_cop", -.9, -1.3, 110, pool=1.2), A.trace(.9, .5, "drag0", .8, 92, .028, 3.0), A.trace(-5.2, .8, "steps", .5, 95), A.trace(-1.0, 1.9, "drag1", .7, 80, length=2.2), A.casings(-.2, -.8, 50, .5), A.mark(W @ T((5.0, -.03, 1.5)), "w_mom" if False else "hands", .9, 4), papers(-1.2, 1.6, .003, 9, .8, ("doc0", "doc2"))
    debris(-2, 0, 0, 140, 2.6, "frostwhite", .012), flat(-1.9, 1.6, .004, 2.4, 1.3, "puddle"), flat(.4, 1.0, .004, 1.6, 1.8, "puddle", 20)
    pipe_run([(-6.3, 4.6, -4.0), (6.3, 4.6, -4.0)], .10, "frostwhite"), pipe_run([(-6.3, 4.3, 4.0), (1.0, 4.3, 4.0)], .08, "frostwhite")
    for x, z in ((-4.4, -2.4), (-1.6, -2.4), (-4.0, 2.4), (-1.0, 2.4)):
        box(at(x, z, 3.0), (-.7, -.05, 0), (.7, .05, .06), MATS["steel"], .005), box(at(x, z, 2.985), (-.65, -.03, 0), (.65, .03, .015), MATS["coldstrip" if (x + z) != -4 else "tubeoff"]), [tube([at(x + s, z, 3.05).translation, at(x + s, z, H).translation], .006, MATS["iron"]) for s in (-.6, .6)]
        L("AREA", x, 2.95, z, 60, (.50, .74, 1), 1.0, (x, 0, z * .7))
    L("AREA", 4.4, 5.0, 0, 330, (.80, .92, 1), 3.2, (4.0, 0, 0)), A.shaft((4.4, 5.2, -.6), (4.2, .2, -.4), 1.4, 2.0, (.7, .85, 1), .025)


# ---------------------------------------------------------------- old rooms, new doors (their files hold the walls)
def patch(name, extra):
    old = I.ROOMS[name]
    def build():
        mats(), old(), extra()
    I.ROOMS[name] = build


def _records():
    F = at(.96, -2.62)
    box(F, (-.42, -.36, 0), (.42, .34, .76), MATS["enamel"], .03), box(F, (-.42, -.36, 1.60), (.42, .34, 1.76), MATS["enamel"], .03), box(F, (-.42, .25, .7), (.42, .34, 1.7), MATS["enamel"]), [box(F, (q - .035, -.36, .7), (q + .035, .3, 1.7), MATS["enamel"], .01) for q in (-.385, .385)], box(F, (-.30, -.30, 1.58), (.30, -.26, 1.60), MATS["coldstrip"]), [box(F, (-.33, -.32, z), (.33, .2, z + .015), MATS["chrome"]) for z in (1.0, 1.3)], [lathe(F @ T((-.24 + i * .12, -.2, 1.015)), [(0, 0), (.035, 0), (.035, .1), (.015, .13), (.015, .16), (0, .16)], MATS["vial3" if i != 2 else "enamelred"], 14) for i in range(5)], lamp("AREA", F @ Vector((0, -.32, 1.57)), 22, (.55, .82, 1), .5, aim=F @ Vector((0, -1.2, .6))), text(F @ T((0, -.365, 1.66)), "BLOOD  BANK", .06, MATS["ink"], depth=.001)
    for i in range(7):                                                      # seven thank-you letters on the clerk's desk
        box(at(2.45 + i * .02, -.95 + i * .012, .772 + i * .003, 30 + i * 4), (-.11, -.08, 0), (.11, .08, .002), MATS["enamel"])


def _ward():
    M = at(4.9, -2.2, .72)
    tube([M @ Vector((.05 * math.cos(a * .5), .034 * math.sin(a * .5), .02)) for a in range(12)], .010, MATS["bandblue"]), box(at(4.9, -1.13, .62) @ RX(-8), (-.16, -.02, 0), (.16, 0, .22), MATS["enamel"], .004), text(at(4.9, -1.13, .62) @ RX(-8) @ T((0, -.024, .12)), "TRANSFER", .055, MATS["enamelred"], depth=.001), lamp("SPOT", at(4.9, -1.6, 2.7).translation, 60, CLINIC, .06, aim=at(4.9, -2.0, .7).translation, angle=50, blend=.8), sign(wall_frame("E", -6.8, -3.4, 6.8, 3.4), 4.6, "h_lab", 1.2, 2.45)


def _pharm():
    N = wall_frame("N", -3.1, -2.6, 3.1, 2.6) @ T((5.1, -.02, 1.35))
    box(N, (-.30, -.22, 0), (.30, 0, .55), MATS["enamelred"], .015), box(N, (-.27, -.235, .03), (.27, -.21, .52), MATS["enamel"], .008), cylinder(N @ T((.18, -.235, .28)) @ RX(90), .03, .02, MATS["chrome"], n=16), text(N @ T((-.02, -.24, .40)), "SEDATIVES", .06, MATS["enamelred"], depth=.001), box(N, (.34, -.05, .1), (.44, 0, .3), MATS["black"], .006), cylinder(N @ T((.39, -.05, .25)) @ RX(90), .012, .01, MATS["ledg"], n=10), sign(wall_frame("S", -3.1, -2.6, 3.1, 2.6), 1.0, "h_mixs", 1.1, 2.4), lamp("POINT", N @ Vector((0, -.6, .9)), 10, WARM, .1)


def _theatre():
    sign(wall_frame("E", -5.6, -4.6, 5.6, 4.6), 8.0, "h_dir3", 1.2, 2.45)


def _morgue():
    E = wall_frame("E", -3.8, -3.1, 3.8, 3.1)
    sign(E, 3.9, "h_cs", 1.2, 2.4), quad(E @ T((4.62, -.04, 1.35)), .24, .085, "bwx_h_code"), box(E, (4.52, -.035, 1.12), (4.72, 0, 1.30), MATS["black"], .006), [box(E, (4.545 + (k % 3) * .055, -.045, 1.255 - (k // 3) * .04), (4.585 + (k % 3) * .055, -.034, 1.285 - (k // 3) * .04), MATS["enamel"], .003) for k in range(12)], lamp("POINT", E @ Vector((4.6, -.3, 1.5)), 6, (1, .4, .25), .05)


for _n, _f in (("records", _records), ("ward", _ward), ("pharm", _pharm), ("theatre", _theatre), ("morgue", _morgue)):
    patch(_n, _f)
_oh = I.ROOMS["hospital"]
I.ROOMS["hospital"] = lambda: (mats(), _oh(), sign(wall_frame("W", -6, -3.2, 6, 3.2), 3.9, "h_nurses", 1.2, 2.42), None)

# ---------------------------------------------------------------- registration
WX = dict(dust=.4, grime=.65, fade=.22)
HL = dict(target=.17, fog=.010, sat=.95, black=.012, warm=1.05)
P_ = "rooms_bw_hosp.py"
reg("atrium", "门诊大厅", room_atrium, [((6.4, 3.0, 5.9), (-1.8, .7, -.6), 23), ((-2.6, 5.5, -5.9), (1.6, .8, 1.8), 23), ((6.5, 5.3, -6.0), (-4.6, 3.7, -5.2), 23), ((-6.5, 2.5, 5.9), (-3.4, 1.7, -2.4), 22), ((-3.9, 2.4, -5.9), (4.6, .8, -3.4), 23)],
    [[-6.9, .9, 6.9, 5.2], [-5.3, -4.3, 6.9, .9], [-6.9, -4.4, -5.5, .9], [-6.9, -6.4, 6.9, -4.5]], [("q_sky", 6.9, -5.45, -90, 1.5), ("hospital", 6.9, 1.7, -90, 1.9), ("h_xray", -6.9, 3.4, 90, 1.1)], [(1.0, .95, 1.07, "问询台上"), (-.6, 3.0, .4, "散开的行李里"), (5.7, 1.0, .4, "座椅旁的包里")],
    [(1.6, -4.7, "捐赠墙：克洛诺斯制药，1991"), (0, 5.4, "从里面堵死的正门，外面停着救护车"), (1.6, 1.4, "圆形问询台后面的人"), (-3.6, 4.9, "免费体检海报：来之前先喝两杯水"), (0, -5.6, "天桥来的脚印，十来个人")], [(-2.6, .6), (4.6, .4), (-3.6, 4.4)], [], atrium_y,
    f"z<{SZ0}?{GY}:(x<{SX1}&&z<{SZ1})?({SZ1}-z)/{SZ1 - SZ0:.2f}*{GY}:0", WX, HL, P_)
reg("h_nurse", "值班护士站（存档）", room_h_nurse, [((2.6, 2.3, 2.0), (-1.0, .75, -1.0), 21), ((-2.6, 2.25, -1.9), (1.3, .7, .8), 21)], [[-2.9, -2.3, 2.9, 2.3]], [("hospital", 2.8, -1.1, -90, 1.0)], [(1.35, .55, .75, "小圆桌的牌旁"), (-2.5, -.3, .3, "急救箱里"), (-2.5, .8, 1.4, "冰箱上")],
    [(-.5, -1.3, "梅留的信"), (0, -1.3, "剪刀和剪断的腕带：白、黄、蓝"), (.2, -1.3, "磁带录音机（存档）"), (-1.9, -2.0, "呼叫板：301 还亮着"), (-.85, -2.0, "关于哈斯克尔太太的纸条"), (-1.7, 1.4, "值班床")], [], ["301 呼叫灯"], weather=dict(dust=.2, grime=.35, fade=.1), look=dict(target=.17, fog=.003, sat=1.0, black=.012, warm=1.12), py=P_)
reg("h_xray", "X光室", room_h_xray, [((3.6, 2.5, 2.6), (-.9, .8, -.8), 21), ((-3.7, 2.55, 2.6), (1.4, .7, -.6), 21), ((.7, 1.9, 1.5), (.7, 1.5, -2.8), 24)], [[-4, -2.9, 4, 2.9]], [("atrium", 3.9, -.5, -90, 1.1)], [(-3.0, -1.7, 1.05, "操作台上"), (2.6, -2.0, .5, "轮椅上")],
    [(.7, -2.4, "灯箱上三张片子"), (3.3, 1.6, "右臂吊着的人"), (-.5, .7, "台上左小腿打石膏的人"), (-2.9, 2.2, "戴颈托的人"), (-2.4, -2.0, "铅玻璃和操作台")], [(1.6, .8)], ["三具尸体里选错的一具会坐起来（位置同上）"], weather=dict(dust=.3, grime=.6, fade=.15), look=dict(target=.15, fog=.008, sat=.95, black=.012, warm=.98), py=P_)
reg("hstair", "楼梯间", room_hstair, [((2.7, 3.6, 3.5), (-1.9, .9, -1.4), 20), ((-4.3, 4.4, 3.5), (1.4, 1.9, -2.6), 20), ((-2.6, 6.4, -3.5), (3.3, 3.9, .9), 21), ((.6, 1.5, 3.6), (-.1, -1.5, -2.0), 21), ((2.7, 5.9, 3.5), (.2, 2.3, -3.4), 24)],
    [[-4.7, 1.1, 3.1, 3.9], [-3.1, -2.6, -1.1, 1.1], [1.1, -2.6, 3.1, 1.1], [-.9, -2.6, .9, 1.7], [-4.7, -2.7, -3.3, 1.1], [-4.7, -3.9, 4.7, -2.8], [3.3, -2.8, 4.7, 3.9]], [("hospital", -3.1, 3.8, 180, 1.7), ("ward", -2.5, -3.8, 0, 1.05), ("pharm", 1.4, -3.8, 0, 1.05), ("h_dir", 4.6, 2.45, -90, 1.05), ("h_iso", 3.95, 3.8, 180, 1.2), ("morgue", 0, -2.5, 0, 1.5)],
    [(2.2, 3.1, .1, "床单下"), (-4.1, 3.2, .3, "垃圾袋旁")], [(3.95, 3.5, "三楼的铁栅"), (3.95, -.5, "台阶上铺的床单，是为了走路没声音"), (-4.4, -1.0, "墙上：安静，她在听"), (.3, 3.6, "楼层牌"), (0, -1.8, "往停尸房的门")], [(2.0, 1.6), (0, -3.3)], [], hstair_y,
    "x>3.2?(z>1.1?4.5:z<-2.7?2.25:2.25+(z+2.7)/3.8*2.25):z<-2.7?2.25:(x<-3.2&&z<1.1)?(1.1-z)/3.8*2.25:(Math.abs(x)<0.95&&z<1.7)?(z<-1.2?-2.2:(z-1.7)/2.9*2.2):0", WX, HL, P_)
reg("h_chem", "化验室", room_h_chem, [((4.45, 3.05, 3.85), (-1.5, .4, -1.0), 21), ((1.2, 2.1, -.2), (3.75, .8, -3.2), 24), ((-5.1, 2.8, 3.7), (.8, .6, -.4), 22), ((-5.1, 2.7, -3.7), (1.2, .6, .5), 22), ((5.1, 2.7, -3.7), (.6, .6, 2.6), 22)], [[-5.5, -4.1, 5.5, 4.1]],
    [("ward", -5.4, 0, 90, 1.5), ("h_mix", 3.5, 4.0, 180, 1.05)], [(-4.75, -2.5, .78, "办公桌上"), (0, -3.6, .95, "靠窗的台面上")], [(3.55, -2.9, "离心机：三盏进度灯"), (-4.75, -3.3, "台式电话"), (-1.9, 1.05, "定时器"), (1.5, 1.45, "水槽和龙头"), (-1.5, 3.7, "药柜"), (3.55, .2, "天花板上开着的检修口")], [(4.0, .8)],
    ["离心机的三盏灯（3.38/3.55/3.72, 0.60, -2.26）和转动声", "电话响铃灯", "定时器指针", "龙头水流（1.53, 1.1, 1.43）", "玻璃器皿碎裂"], weather=dict(dust=.25, grime=.55, fade=.12), look=HL, py=P_)
reg("h_mix", "配药间", room_h_mix, [((-2.5, 2.4, 2.1), (.8, .8, -.9), 21), ((2.5, 2.35, .3), (-1.2, .7, -.3), 21), ((-.4, 1.75, -.3), (1.2, 1.15, -1.9), 25)], [[-2.8, -2.4, 2.8, 2.4]], [("h_chem", -1.7, -2.3, 0, 1.05), ("pharm", -2.7, 1.1, 90, 1.0)], [(-2.1, .75, .85, "推车上"), (1.7, -1.6, .95, "台面右端")],
    [(.75, -1.4, "三支滴定管和一只量杯：合计九滴"), (2.6, -.2, "白板"), (0, 2.0, "空了大半的药架"), (2.15, 1.7, "高压锅消毒柜")], [], ["量杯里的液面", "滴定管的液滴"], weather=dict(dust=.2, grime=.45, fade=.1), look=dict(target=.18, fog=.004, sat=1.0, black=.012, warm=1.0), py=P_)
reg("h_iso", "隔离病房", room_h_iso, [((4.75, 2.45, .12), (-1.2, .6, 0), 24), ((-4.75, 2.45, -.05), (1.2, .6, .05), 24), ((-1.45, 2.5, -3.4), (.75, .55, -1.75), 19), ((-2.0, 2.5, -1.4), (-4.0, .6, -3.0), 21), ((2.0, 2.5, -1.4), (4.0, .6, -3.0), 21), ((-.3, 2.5, 1.5), (-3.6, .4, 2.9), 21), ((4.7, 2.5, 1.5), (1.2, .4, 2.9), 21)],
    [[-5, -1.0, 5, 1.1], [-1.6, -3.5, 1.6, -1.2], [-4.9, -3.5, -1.8, -1.2], [1.8, -3.5, 4.9, -1.2], [-4.9, 1.3, -.1, 3.5], [.1, 1.3, 4.9, 3.5], [-1.2, -1.2, -.4, -1.0], [-3.0, -1.2, -2.2, -1.0], [3.7, -1.2, 4.5, -1.0], [-4.2, 1.1, -3.4, 1.3], [3.4, 1.1, 4.2, 1.3]], [("hstair", -4.9, 0, 90, 1.2), ("theatre", 4.9, 0, -90, 1.6)], [(.4, -2.9, .6, "301 的床头柜上"), (4.3, 2.6, .1, "软包病房的角落"), (-3.0, .7, .3, "翻倒的推车旁")],
    [(.35, -2.8, "他们的结婚照"), (1.3, -2.8, "画掉四十一个星期的表"), (1.0, -2.1, "访客椅，坐垫磨出了人形"), (.9, -2.6, "天花板上的检修口：她从这里出去"), (0, 0, "走廊里铺了一路的毯子"), (2.2, 3.1, "软包墙上的抓痕")], [(-2.0, .2), (2.2, 2.2)], [], weather=WX, look=dict(target=.16, fog=.008, sat=.95, black=.012, warm=1.02), py=P_)
reg("h_dir", "院长办公室", room_h_dir, [((3.9, 2.7, 2.8), (-.6, .8, -.8), 21), ((-3.9, 2.7, 2.9), (1.4, .8, -.6), 21), ((.35, 2.0, 2.3), (.3, .9, .3), 24), ((-1.6, 2.5, -2.9), (.9, .6, 1.6), 21)], [[-4.2, -3.2, 4.2, 3.2]], [("theatre", -4.1, 1.2 - 0.0, 90, 1.0), ("hstair", 2.5, 3.1, 180, 1.0)], [(3.8, -1.0 + .8, .9, "矮柜的瓶装水旁"), (-1.0, -1.4, .2, "没合上的行李箱里")],
    [(.3, 1.6, "医院模型：四层，每层一个灯钮"), (1.45, -1.0, "录音机：第二盘带子放这里"), (2.0, -1.0, "停职单存根"), (1.6, -1.1, "耐受者名单，第四页"), (-3.5, -1.5, "敞开的保险柜，里面只剩纸"), (3.8, .4, "一排瓶装水")], [], ["模型四层的灯和灯钮（x 0.06/0.22/0.38/0.54, z 1.07, 高 0.81）", "模型底座弹开的抽屉（0.3, 0.74, 1.31）"], weather=dict(dust=.25, grime=.35, fade=.1), look=dict(target=.17, fog=.004, sat=1.0, black=.012, warm=1.14), py=P_)
reg("h_cold", "冷库和巨型升降梯", room_h_cold, [((-6.1, 3.5, 1.9), (1.6, .7, -.9), 23), ((6.0, 3.6, 2.5), (-2.4, .6, -.6), 23), ((-1.0, 2.6, .9), (6.4, 1.8, -.2), 23), ((-6.0, 3.0, -2.4), (-1.0, .6, 2.0), 22)], [[-6.5, -4.2, 6.3, 4.2]], [("morgue", -6.4, 1.2, 90, 1.2), ("intake", 6.2, 0, -90, 2.8)], [(3.0, 1.7, .85, "升降台的推车上"), (-5.6, 2.2, .65, "公司的保温箱旁"), (-.4, 1.4, .3, "手推车旁")],
    [(.2, -3.0, "穿防护服的人，胸前是蓝卡"), (-4.4, -2.8, "架上的尸袋，编号三百多"), (.55, -2.2, "刷卡柱"), (5.8, 0, "升降梯：负六十米"), (4.3, -1.2, "带绑带的推床")], [(-3.2, 2.0), (2.6, -.4)], ["刷卡柱指示灯", "黄色警灯旋转", "升降台下降（整个平台 x 1.2..6.3, z -2.7..2.7）", "冷气贴片"], weather=dict(dust=.15, grime=.55, fade=.1), look=dict(target=.17, fog=.012, sat=.95, black=.012, warm=.95), py=P_)

# old rooms: doors of the new plan; two cameras moved out from behind the curtains
I.CAMERAS["hospital3"], I.CAMERAS["ward3"] = ((5.75, 2.55, -.7), (-1.4, .4, .6), 21), ((6.5, 2.62, -.85), (-1.8, .4, .7), 21)
BW.keep("hospital", "急诊大厅", [("atrium", -4.0, 3.1, 180, 1.7), ("h_nurse", -5.9, -.7, 90, .95), ("records", -1.38, -3.1, 0, .95), ("hstair", 5.9, 1.2, -90, 1.9)], [(-3.6, -1.2, 1.06, "分诊台上"), (3.0, -2.4, 1.05, "监护仪旁"), (4.9, 2.0, .5, "轮椅上")], [(-4.4, -1.2, "分诊台"), (-.3, 2.0, "走廊里的尸袋"), (5.2, -.7, "推倒的床，最后一道路障")], [(-.8, 1.2), (3.4, 0)], py="rooms_city.py + " + P_, walk=[[-6, -3.2, 6, 3.2]])
BW.keep("records", "挂号和病案室", [("hospital", 3.9, 1.5, -90, .95)], [(1.0, 1.6, .3, "纸箱上"), (2.6, -.5, .78, "办公桌上")], [(.96, -1.9, "血库冷柜：底液"), (2.5, -.2, "七封感谢信"), (-.1, -.2, "S-Z 架：沃克"), (-1.95, -.2, "H 架：诺拉·哈斯克尔")], [(-.8, .4)], py="rooms_side.py + " + P_, walk=[[-4, -3, 4, 3]])
BW.keep("ward", "住院部", [("hstair", -6.7, 0, 90, 1.7), ("h_chem", 6.7, 1.2, -90, 1.0)], [(4.6, 2.0, 1.06, "护士台上"), (-3.3, -1.0, .5, "床边"), (1.6, -.9, .2, "氧气瓶旁")], [(4.9, -1.1, "蓝腕带的床，床卡写着：转院"), (3.6, 1.8, "护士台和录音机"), (-5.4, -1.1, "绑在床上的人"), (-3.3, -2.9, "墙上的正字")], [(-3.0, .3), (1.2, .2), (3.4, .4)], py="rooms_deep.py + " + P_, walk=[[-6.8, -3.4, 6.8, 3.4]])
BW.keep("pharm", "药房", [("hstair", -3.0, 1.4, 90, 1.0), ("h_mix", 2.1, 2.5, 180, 1.0)], [(.6, .2, .95, "配药台上"), (1.35, 1.7, .3, "急救箱旁")], [(2.0, -2.2, "上锁的镇静剂小柜，要刷卡"), (2.7, -1.6, "还在响的冷柜：稳定剂"), (-.7, .2, "配药台上的便笺"), (-1.1, -2.2, "从下往上搬空的药架")], [(-.8, 1.2)], py="rooms_deep.py + " + P_, walk=[[-3.1, -2.6, 3.1, 2.6]])
BW.keep("theatre", "手术室", [("h_iso", 0, 4.5, 180, 1.9), ("h_dir", 5.5, 3.4, -90, 1.0)], [(-1.5, -2.2, .85, "器械车上"), (4.6, -.9, .95, "洗手台上")], [(0, .3, "无影灯下的手术台"), (0, -4.3, "看台的玻璃后面没有人"), (-5.2, 1.6, "墙上：它们听得见")], [(-2.4, 1.6), (3.0, .6)], py="rooms_deep.py + " + P_, walk=[[-5.6, -4.6, 5.6, 4.6]])
BW.keep("morgue", "停尸房", [("hstair", -3.7, 1.5, 90, 1.3), ("h_cold", 3.7, .8, -90, .95)], [(3.3, -1.9, .7, "办公桌上"), (3.3, -.75, .85, "器械车上")], [(-2.8 + .94 * 4, -2.6, "抽屉的日期标签：有一张写着 9 月 31 日"), (-1.3, 1.4, "盖着的人"), (3.5, .1, "冷库门的四位密码盘")], [(-2.2, .8), (.4, 1.6)], ["18 只抽屉的开合（x -2.7..2.7 每 0.94 一列，三层）"], py="rooms_deep.py + " + P_, walk=[[-3.8, -3.1, 3.8, 3.1]])
