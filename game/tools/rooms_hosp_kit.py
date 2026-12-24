"""Building parts and equipment of the city hospital. Doors, sashes and heights follow sheets 20 and 22 of HABS NY-6086-G:
doors 2'10" x 9'1" with a three-light transom and five panels, double doors 5'2" x 9'3", windows 3'8" x 8'10" with a flat arch and a transom sash."""
import math

import aftermath as A
import interiors as I
import kit
import rooms_bw_hosp as H0
import rooms_bw_look as LK
import sets as K
from interiors import RX, RY, at, flat, lathe, put, quad, tube, wall_frame
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd, text
from mathutils import Matrix, Vector
from rooms_bw_city import art, font

lines = H0.lines
GREEN, CREAM, GLOBE, NIGHT = (.72, .92, .74), (1, .86, .58), (1, .90, .66), (.62, .78, .92)


def prints():
    d = "#1d3b3a"
    for k, s, c in (("ho_ward1", "WARD 1   EMERGENCY", "#8c1712"), ("ho_wait", "WAITING HALL", d), ("ho_nurse", "NURSES", d), ("ho_rec", "RECORDS", d), ("ho_out", "OUTPATIENTS", d), ("ho_chap", "CHAPEL", "#3a2c1c"), ("ho_rx", "DISPENSARY", d), ("ho_lift", "ELEVATOR", d), ("ho_linen", "LINEN", "#3b3d38"),
                    ("ho_bath", "BATH", "#3b3d38"), ("ho_staff", "STAFF", "#3b3d38"), ("ho_wc", "TOILET", "#3b3d38"), ("ho_amb", "AMBULANCES", "#8c1712"), ("ho_utility", "SOILED UTILITY", "#3b3d38"), ("ho_resus", "RESUSCITATION", "#8c1712"), ("ho_theatre", "OPERATING THEATRE", "#8c1712"), ("ho_ward2", "WARD 2", d), ("ho_ward3", "WARD 3   CLOSED", "#8c1712"), ("ho_pharm", "PHARMACY", d), ("ho_comp", "COMPOUNDING", d), ("ho_lab", "LABORATORY", d), ("ho_xray", "X-RAY", d), ("ho_steri", "STERILIZING", d), ("ho_iso", "ISOLATION", "#8c1712"), ("ho_dir", "DIRECTOR", "#3a2c1c"), ("ho_morgue", "MORGUE", "#20262a"), ("ho_store", "STORES", "#3b3d38"), ("ho_cold", "COLD ROOM", "#20262a"), ("ho_goods", "GOODS LIFT", "#20262a"), ("ho_elec", "SWITCH ROOM", "#8c1712")):
        art(k, lines((400, 62, s, "sans", 62, "#eee6cc"),), (800, 124), c, rough=.35, dirt=.25)
    art("ho_hang", lines((40, 70, "<  EMERGENCY", "sans", 56, "#eee6cc", "lm"), (40, 160, "<  STAIR A    WARDS", "sans", 56, "#eee6cc", "lm"), (40, 250, "OUTPATIENTS  >", "sans", 56, "#eee6cc", "lm")), (760, 320), d, rough=.35, dirt=.25)
    art("ho_hang2", lines((40, 70, "OUTPATIENTS  >", "sans", 56, "#eee6cc", "lm"), (40, 160, "WAITING HALL  <", "sans", 56, "#eee6cc", "lm"), (40, 250, "STAIR B    CLOSED", "sans", 56, "#d9574a", "lm")), (760, 320), d, rough=.35, dirt=.25)
    art("ho_quiet", lines((250, 120, "QUIET", "serif", 130, "#1d3b3a"), (250, 250, "THE PATIENT IN THE\nNEXT ROOM IS\nLISTENING", "sans", 38, "#1d3b3a"), (250, 560, "Blackwater City Hospital", "serif", 30, "#8a6a2c")), (500, 640), "#d8d5bd", rough=.7, dirt=.35)
    art("ho_hands", lambda im, q: (q.rectangle((0, 0, 500, 130), fill="#8c1712"), q.text((250, 66), "WASH  YOUR  HANDS", font=font("sans", 48), fill="#eee6cc", anchor="mm"), [q.ellipse((90 + i * 34, 190 + abs(3 - i) * 14, 116 + i * 34, 330), fill="#c9a88a") for i in range(4)], q.ellipse((80, 280, 250, 440), fill="#c9a88a"),
        [q.ellipse((270 + (i * 53) % 170, 190 + (i * 71) % 230, 300 + (i * 53) % 170, 220 + (i * 71) % 230), outline="#4d7c8a", width=5) for i in range(9)], q.text((250, 520), "30 SECONDS.  EVERY PATIENT.", font=font("sans", 32), fill="#333333", anchor="mm")), (500, 600), "#dcdac6", rough=.7, dirt=.35)
    art("ho_vacc", lambda im, q: (q.rectangle((0, 0, 520, 420), fill="#234a55"), q.ellipse((150, 60, 370, 280), fill="#d6b78e"), q.polygon([(110, 420), (180, 270), (340, 270), (410, 420)], fill="#c8cbbd"), q.rectangle((195, 40, 325, 92), fill="#dfe1d2"), q.rectangle((250, 48, 270, 84), fill="#8c1712"), q.rectangle((240, 58, 280, 74), fill="#8c1712"),
        q.text((260, 480), "ASK FOR YOUR FREE", font=font("sans", 38), fill="#1d3b3a", anchor="mm"), q.text((260, 540), "AUTUMN  SHOT", font=font("serif", 62), fill="#8c1712", anchor="mm"), q.text((260, 620), "KRONOS PHARMACEUTICALS", font=font("sans", 27), fill="#1d3b3a", anchor="mm")), (520, 670), "#d8d5bd", rough=.6, dirt=.3)
    art("ho_fire", lambda im, q: (q.text((400, 40), "IN CASE OF FIRE", font=font("sans", 44), fill="#8c1712", anchor="mm"), [q.rectangle(b, outline="#333333", width=4) for b in ((40, 90, 180, 330), (620, 90, 760, 330), (180, 230, 620, 330), (40, 330, 760, 370), (40, 370, 180, 450), (240, 370, 560, 450), (620, 370, 760, 450), (180, 370, 240, 450), (560, 370, 620, 450))],
        q.line((400, 350, 210, 350, 210, 430), fill="#8c1712", width=8), q.text((560, 500), "you are here", font=font("type", 26), fill="#8c1712", anchor="mm"), q.ellipse((392, 342, 408, 358), fill="#8c1712")), (800, 540), "#dfdcc8", rough=.7, dirt=.3)
    art("ho_roster", lambda im, q: ([q.line((30, 100 + i * 46, 570, 100 + i * 46), fill="#8a8a80", width=2) for i in range(12)], q.text((300, 50), "NIGHT DUTY   27 SEP", font=font("sans", 40), fill="#222222", anchor="mm"), [q.text((40, 122 + i * 46), s, font=font("type", 26), fill="#1d2a4a", anchor="lm") for i, s in enumerate(("Ward 1    May, Ruth", "Ward 2    Ivy", "Ward 3    Joan  - sick", "Theatre   Dr. Lind", "X-ray     closed", "Records   nobody", "Stair B   KEEP SHUT", "Bodies    corridor E"))],
        [q.line((40, 122 + i * 46, 420, 122 + i * 46), fill="#8c1712", width=4) for i in (1, 2, 3)]), (600, 680), "#e0dcc6", rough=.8, dirt=.25)
    art("ho_tags", lines((150, 60, "TRIAGE", "sans", 40, "#222222"), (150, 130, "GREEN  walk", "sans", 26, "#2c5a35"), (150, 180, "YELLOW  wait", "sans", 26, "#94701a"), (150, 230, "RED  now", "sans", 26, "#8c1712"), (150, 280, "BLUE  call Kronos", "sans", 26, "#1c3f8a")), (300, 340), "#ded9c2", rough=.8, dirt=.2)
    art("ho_board", lambda im, q: (q.text((450, 46), "EMERGENCY   27 SEP", font=font("sans", 44), fill="#dfe6df", anchor="mm"), [q.text((40, 110 + i * 56), s, font=font("type", 32), fill=c, anchor="lm") for i, (s, c) in enumerate((("1  Linden     bitten  arm", "#dfe6df"), ("2  no name   fever 42", "#dfe6df"), ("3  Okafor     BLUE - collected", "#8fb6e8"), ("4  Ruth       bitten  23:10", "#e8a08f"), ("5  -----", "#dfe6df"), ("   morgue full, use corridor E", "#e8a08f"), ("   no ambulances after 02:00", "#dfe6df")))],
        q.rectangle((640, 430, 880, 540), outline="#e8a08f", width=4), q.text((760, 486), "WHO IS LEFT?", font=font("type", 30), fill="#e8a08f", anchor="mm")), (920, 560), "#16211d", rough=.5, dirt=.3)
    art("ho_three", lines((200, 200, "3", "sans", 330, "#2c4a46"),), (400, 400), "#8a9688", rough=.8, dirt=.3)
    for i, n in enumerate(("1", "2", "3", "4", "5")):
        art(f"ho_bay{i + 1}", lines((60, 62, n, "sans", 90, "#eee6cc"),), (120, 120), d, rough=.35, dirt=.2)


def mats():
    H0.mats(), prints()
    plain("hsteel", (.36, .38, .36), .32, .9), plain("henamel", (.42, .44, .38), .25, coat=.5), plain("hrubber", (.045, .028, .020), .55), plain("oxygreen", (.03, .13, .075), .35, coat=.4), plain("oxywhite", (.50, .50, .45), .35, coat=.4), plain("bakelite", (.022, .016, .013), .3, coat=.5)
    plain("globeon", (1, .90, .66), .3, emit=5), plain("globeoff", (.40, .40, .34), .22, coat=.6), plain("monitor", (.25, 1, .45), .4, emit=2.5), plain("lineR", (.22, .025, .02), .45), plain("lineG", (.03, .14, .08), .45), plain("lineB", (.03, .08, .18), .45), plain("brownglass", (.050, .018, .004), .22, coat=.4), plain("canvas", (.22, .20, .14), .9), plain("rubbersheet", (.11, .045, .025), .4), plain("nightsky", (.010, .016, .022), .9, emit=1.2)
    I.drape("linen", (.27, .26, .205))
    LK.scan("henamel", "rusty_painted_metal", 1.15, (.42, .44, .38), rough=(.14, .45), coat=.45, chroma=.10, contrast=1.3, bump=1.1, drips=.25)
    LK.scan("hsteel", "metal_plate", 1.3, (.34, .36, .34), rough=(.22, .55), chroma=.15, contrast=1.2, bump=1.0, drips=.2)
    LK.scan("porcelain", "marble_01", 1.1, (.56, .55, .50), rough=(.08, .3), coat=.55, chroma=.10, contrast=1.15, bump=.7, drips=.3)
    LK.scan("marblewhite", "marble_01", 1.25, (.40, .39, .35), rough=(.10, .34), coat=.5, chroma=.25, contrast=1.3, bump=.8, drips=.2) if "marblewhite" in MATS else None
    LK.scan("clinicpaint", "peeling_painted_wall", 1.4, (.26, .31, .27), rough=(.22, .55), coat=.2, chroma=.15, contrast=1.4, bump=1.3, drips=.3)
    LK.scan("hrubber", "asphalt_02", .9, (.045, .028, .020), rough=(.45, .75), chroma=.05, contrast=1.2, bump=.9, drips=0)
    LK.scan("canvas", "hessian_230", .55, (.22, .20, .14), rough=(.7, .95), chroma=.3, contrast=1.2, bump=1.2, drips=.2)
    LK.scan("hdoor", "green_metal_rust", 1.5, (.085, .125, .095), rough=(.22, .5), coat=.35, chroma=.15, spread=False, drips=.22, bump=1.5, contrast=1.3), LK.scan("hplaster", "worn_plaster_wall", 1.7, (.27, .255, .195), rough=(.45, .85), chroma=.3, drips=.62, bump=1.9, contrast=1.45), LK.scan("htrim", "stained_pine", .85, (.10, .062, .034), rough=(.2, .55), coat=.35, chroma=.6, drips=0, bump=1.6, contrast=1.3)
    LK.scan("hterrazzo", "terrazzo_tiles", 1.5, (.155, .15, .118), rough=(.10, .48), coat=.45, chroma=.45, contrast=1.5, spread=False, drips=.12, bump=1.5), LK.scan("hedge", "marble_01", 1.6, (.035, .050, .042), rough=(.12, .4), coat=.4, chroma=.2, spread=False, drips=0)
    LK.scan("htile", "long_white_tiles", 1.05, (.30, .33, .265), rough=(.10, .42), coat=.5, spread=False, contrast=2.0, chroma=.35, bump=2.1, drips=.45), LK.scan("htiledark", "long_white_tiles", 1.2, (.028, .062, .046), rough=(.08, .35), coat=.6, spread=False, contrast=2.0, chroma=0, bump=1.6)
    LK.scan("hceil", "worn_plaster_wall", 2.3, (.20, .19, .15), rough=(.6, .92), chroma=.3, contrast=1.5, drips=.25, bump=1.8), LK.scan("hhex", "old_linoleum_flooring_01", 1.25, (.20, .19, .145), rough=(.10, .48), coat=.45, spread=False, chroma=.12, contrast=2.6, drips=.18, bump=1.5), LK.scan("hcheck", "checkered_pavement_tiles", 1.7, (.13, .125, .10), rough=(.10, .48), coat=.45, spread=False, chroma=.25, contrast=1.45, drips=.15, bump=1.6)


# ---------------------------------------------------------------- walls
def shell(x0, z0, x1, z1, H, gaps, floor="hterrazzo", lower="htile", upper="hplaster", split=1.52, edge=True, ceil="hceil", cornice=True, skip=""):
    """Terrazzo with a dark border, glazed tile up to the dado rail, plaster and a cove above. Returns the wall frames by side."""
    I.floor(x0, z0, x1, z1, floor)
    if edge:
        for a, b, c, d in ((x0, z0, x1, z0 + .22), (x0, z1 - .22, x1, z1), (x0, z0, x0 + .22, z1), (x1 - .22, z0, x1, z1)):
            box(at(0, 0), (a, -d, 0), (c, -b, .003), MATS["hedge"])
    if floor == "hterrazzo":                                               # brass strips between the fields, 1.2 m apart
        nx, nz = max(1, round((x1 - x0) / 1.2)), max(1, round((z1 - z0) / 1.2))
        for i in range(1, nx):
            x = x0 + i * (x1 - x0) / nx
            box(at(0, 0), (x - .004, -z1 + .22, 0), (x + .004, -z0 - .22, .0022), MATS["oldbrass"])
        for i in range(1, nz):
            z = z0 + i * (z1 - z0) / nz
            box(at(0, 0), (x0 + .22, -z - .004, 0), (x1 - .22, -z + .004, .0022), MATS["oldbrass"])
    if ceil:
        box(at(0, 0), (x0, -z1, H), (x1, -z0, H + .1), MATS[ceil])
    Fs = {}
    for s in "NSWE":
        if s in skip:
            continue
        F = Fs[s] = wall_frame(s, x0, z0, x1, z1)
        n = x1 - x0 if s in "NS" else z1 - z0
        dress(F, n, H, gaps.get(s, ()), lower, upper, split, cornice)
    return Fs


def dress(F, n, H, gaps=(), lower="htile", upper="hplaster", split=1.52, cornice=True):
    K.slab(F, n, H, lower, upper, split, gaps, base=None)
    x = 0.0
    for g in [*sorted(gaps, key=lambda q: q[0]), (n + 9, 18)]:
        b = min(n, g[0] - g[1] / 2)
        if b - x > .08:
            box(F, (x, -.022, 0), (b, 0, .16), MATS["htiledark"], .006), box(F, (x, -.012, split - .16), (b, 0, split - .03), MATS["htiledark"], .003), box(F, (x, -.030, split - .02), (b, 0, split + .045), MATS["htile"], .012)
            box(F, (x, -.018, 2.88), (b, .012, 2.93), MATS["htrim"], .006)
        x = g[0] + g[1] / 2
    if cornice:
        box(F, (0, -.09, H - .10), (n, 0, H), MATS["hceil"], .03), box(F, (0, -.045, H - .20), (n, 0, H - .10), MATS["hceil"], .02)


def jamb(F, w, h, mat="htrim", c=.12, d=.17):
    for s in (-1, 1):
        a = s * (w / 2 + c / 2)
        box(F, (a - c / 2, -.035, 0), (a + c / 2, .0, h + .02), MATS[mat], .008), box(F, (a - c / 2 - .012, -.045, 0), (a + c / 2 + .012, 0, .24), MATS[mat], .008), box(F, (s * w / 2 - .02, -.02, 0), (s * w / 2 + .02, d, h), MATS[mat], .004)
    box(F, (-w / 2 - c - .02, -.045, h), (w / 2 + c + .02, 0, h + .13), MATS[mat], .008), box(F, (-w / 2 - c - .05, -.07, h + .13), (w / 2 + c + .05, 0, h + .17), MATS[mat], .01), box(F, (-w / 2, 0, h - .02), (w / 2, d, h + .02), MATS[mat])


def transom(F, w, z0, z1, n=3, lit=None):
    box(F, (-w / 2, -.01, z0 - .07), (w / 2, .12, z0), MATS["htrim"], .006)
    quad(F @ T((0, .06, (z0 + z1) / 2)), w, z1 - z0, lit or "dirtyglass")
    for i in range(n + 1):
        x = -w / 2 + i * w / n
        box(F, (x - .022, .035, z0), (x + .022, .085, z1), MATS["htrim"], .004)


def leaf(G, a, b, h, glass=False, mat="hdoor", kick=True):
    """One leaf between a and b in its own frame: five panels, or a wired glass light over two panels."""
    box(G, (a, 0, .012), (b, .045, h), MATS[mat] if not glass else MATS[mat]) if not glass else [box(G, q, r, MATS[mat], .004) for q, r in (((a, 0, .012), (b, .045, 1.02)), ((a, 0, h - .13), (b, .045, h)), ((a, 0, 1.02), (a + .11, .045, h - .13)), ((b - .11, 0, 1.02), (b, .045, h - .13)))]
    rows = ((.30, .60), (.66, .96)) if glass else ((.26, .52), (.60, .86), (.98, 1.24), (1.32, 1.58), (1.66, h - .13))
    for z0, z1 in rows:
        for y0, y1 in ((-.008, .0), (.045, .053)):
            c, d, e = a + .11, b - .11, .022
            for q, r in (((c, y0, z0), (d, y1, z0 + e)), ((c, y0, z1 - e), (d, y1, z1)), ((c, y0, z0), (c + e, y1, z1)), ((d - e, y0, z0), (d, y1, z1))):
                box(G, q, r, MATS[mat], .003)
            box(G, (c + .05, y0 + (.003 if y0 < 0 else -.0), z0 + .05), (d - .05, y1 + (0 if y0 < 0 else -.003), z1 - .05), MATS[mat], .008)
    if glass:
        quad(G @ T(((a + b) / 2, .022, (1.02 + h - .13) / 2)), b - a - .2, h - 1.15, "dirtyglass")
    if kick:
        box(G, (a + .03, -.006, .03), (b - .03, .051, .24), MATS["oldbrass"], .002)


def handle(G, x, z=1.02):
    for y, s in ((0, -1), (.045, 1)):
        box(G, (x - .028, min(y, y + s * .006), z - .12), (x + .028, max(y, y + s * .006), z + .10), MATS["oldbrass"], .003)
        cylinder(G @ T((x, y, z)) @ RX(90 if s < 0 else -90), .009, .05, MATS["oldbrass"], n=12), lathe(G @ T((x, y + s * .045, z)) @ RX(90 if s < 0 else -90), [(0, 0), (.02, .0), (.030, .012), (.026, .026), (0, .032)], MATS["oldbrass"], 18)


def closer(G, a, h):
    box(G, (a + .06, -.06, h - .10), (a + .30, 0, h - .03), MATS["bakelite"], .012)


def door(F, w, h, name=None, side=1, ajar=0, glass=False, lit=None, behind="hplaster", dark=True, number=None):
    """Callable for slab gaps. ajar opens the leaf inwards."""
    t = 2.12
    jamb(F, w, h), transom(F, w, t + .07, h, 3, lit)
    G = F @ T((-side * w / 2, .05, 0)) @ RZ(side * ajar) @ T((side * w / 2, 0, 0))
    leaf(G, -w / 2 + .006, w / 2 - .006, t, glass), handle(G, side * (w / 2 - .075)), closer(G, -w / 2 if side > 0 else w / 2 - .36, t) if not ajar else None
    if dark:
        d = 1.6 if ajar else .7
        for q, r in (((-w / 2 - .4, d, 0), (w / 2 + .4, d + .05, h)), ((-w / 2 - .45, .17, 0), (-w / 2 - .4, d, h)), ((w / 2 + .4, .17, 0), (w / 2 + .45, d, h)), ((-w / 2 - .4, .17, h), (w / 2 + .4, d, h + .05))):
            box(F, q, r, MATS[behind if ajar else "black"])
        box(F, (-w / 2 - .4, .0, -.03), (w / 2 + .4, d, 0.0), MATS["hterrazzo"])
    if name:
        plate(F, 0, name)
    if number:
        cylinder(F @ T((0, .046, 1.80)) @ RX(90), .055, .008, MATS["henamel"], n=24), text(F @ T((0, .036, 1.80)), number, .055, MATS["black"], depth=.001)


def plate(F, x, name, w=.86, z=None, y=-.05):
    z = z or 2.86
    G = F @ T((x, y, z)) @ RX(-4)
    box(G, (-w / 2 - .02, 0, -w * .0775 - .02), (w / 2 + .02, .02, w * .0775 + .02), MATS["oldbrass"], .004), quad(G @ T((0, -.003, 0)), w, w * .155, f"bwx_{name}")


def double(F, w, h, name=None, ajar=(0, 0), chained=False, dark=True, back=None, deep=1.4):
    """Pair of half glazed swing doors under a transom."""
    t = 2.15
    jamb(F, w, h, c=.14), transom(F, w, t + .07, h, 4)
    for s, a in ((-1, ajar[0]), (1, ajar[1])):
        G = F @ T((s * w / 2, .05, 0)) @ RZ(-s * a) @ T((-s * w / 2, 0, 0))
        q = (.004, w / 2 - .006) if s > 0 else (-w / 2 + .006, -.004)
        leaf(G, *q, t, True)
        box(G, (q[0] + .12, -.05, 1.0), (q[1] - .12, -.02, 1.07), MATS["oldbrass"], .008), [box(G, (e - .015, -.03, 1.01), (e + .015, 0, 1.06), MATS["oldbrass"]) for e in (q[0] + .16, q[1] - .16)]
    if dark:
        for q, r in (((-w / 2 - .5, deep, 0), (w / 2 + .5, deep + .05, h)), ((-w / 2 - .55, .17, 0), (-w / 2 - .5, deep, h)), ((w / 2 + .5, .17, 0), (w / 2 + .55, deep, h)), ((-w / 2 - .5, .17, h), (w / 2 + .5, deep, h + .05))):
            box(F, q, r, MATS[back or "black"])
        box(F, (-w / 2 - .5, 0, -.03), (w / 2 + .5, deep, 0), MATS["hterrazzo"])
    if chained:
        for k in range(3):
            K.chain(F @ Vector((-.16, -.05, 1.0 + k * .05)), F @ Vector((.16, -.05, 1.02 + k * .05)), .08)
        box(F, (-.04, -.11, .84), (.04, -.06, .93), MATS["oldbrass"], .008)
    if name:
        plate(F, 0, name, 1.25)


def portal(x, z0, z1, H, w=1.75, fold=(86, 84), away=1):
    """The swing doors across a corridor at x, both leaves open against the piers: fixed side lights, transom, exit lamp."""
    F, L = at(x, (z0 + z1) / 2, 0, 90), z1 - z0
    h = 2.72
    for s in (-1, 1):
        box(F, (s * L / 2 if s < 0 else w / 2 + .10, -.08, 0), (-w / 2 - .10 if s < 0 else L / 2, .08, h), MATS["htrim"], .01)
        box(F, (s * (w / 2 + .05) - .05, -.10, 0), (s * (w / 2 + .05) + .05, .10, h), MATS["htrim"], .01)
        G = F @ T((s * w / 2, 0, 0)) @ RZ((-s if away > 0 else s) * fold[(s + 1) // 2]) @ T((-s * w / 2, 0, 0))
        leaf(G, *((.004, w / 2 - .01) if s > 0 else (-w / 2 + .01, -.004)), 2.15, True)
        box(G, (.14 if s > 0 else -w / 2 + .14, -.05, 1.0), (w / 2 - .14 if s > 0 else -.14, -.02, 1.07), MATS["oldbrass"], .008)
    transom(F, w, 2.24, h, 4), box(F, (-L / 2, -.10, h), (L / 2, .10, h + .14), MATS["htrim"], .012), box(F, (-L / 2, -.07, h + .14), (L / 2, .07, H), MATS["hplaster"])
    return F


def window(F, w, h, sill=.78, boards=0, blind=0, night=26, rad=True, broken=False):
    """Sash with transom under a flat arch, splayed plaster reveal, marble sill, radiator below."""
    t = h - .72
    box(F, (-w / 2, 0, 0), (w / 2, .16, sill), MATS["htile"]), box(F, (-w / 2, -.022, 0), (w / 2, 0, .16), MATS["htiledark"], .006), box(F, (-w / 2 - .09, -.12, sill - .045), (w / 2 + .09, .30, sill), MATS["marblewhite"], .012)
    for s in (-1, 1):
        box(F, (s * w / 2 - .02, -.03, sill), (s * w / 2 + .02, .34, h), MATS["hplaster"]), box(F, (s * (w / 2 + .055) - .055, -.035, sill), (s * (w / 2 + .055) + .055, 0, h + .05), MATS["htrim"], .008), box(F, (s * (w / 2 - .035) - .035, .24, sill), (s * (w / 2 - .035) + .035, .31, h), MATS["htrim"], .006)
    n = 14                                                                 # arch: filler between the straight gap and the curve
    c = [(-w / 2 + i * w / n, h - .16 * (2 * i / n - 1) ** 2) for i in range(n + 1)]
    v = [(x, y, z) for y in (-.012, .34) for q in c for x, z in (q, (q[0], h + .001))]
    m = 2 * (n + 1)
    mesh("arch", v, [f for i in range(n) for f in ((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1), (2 * i, m + 2 * i, m + 2 * i + 2, 2 * i + 2))], F, MATS["hplaster"])
    tube([F @ Vector((x, -.018, z + .02)) for x, z in c], .032, MATS["htrim"])
    for z, e in ((sill + .04, .05), ((sill + t) / 2, .03), (t, .05)):
        box(F, (-w / 2, .235, z - e), (w / 2, .30, z + e), MATS["htrim"], .006)
    for a, b in ((sill, t), (t, h)):
        box(F, (-.016, .25, a), (.016, .29, b), MATS["htrim"], .004)
    for i, (x, a, b) in enumerate((q, a, b) for q in (-w / 4, w / 4) for a, b in ((sill, (sill + t) / 2), ((sill + t) / 2, t), (t, h))):
        if not (broken and i in (1, 3)):
            quad(F @ T((x, .27, (a + b) / 2)), w / 2, b - a, "dirtyglass")
        else:
            for k in range(5):
                s, zz = rnd.choice((-1, 1)), rnd.uniform(a, b)
                mesh("shard", [(x + s * w / 4, .27, zz - .12), (x + s * w / 4, .27, zz + .12), (x + s * (w / 4 - rnd.uniform(.08, .2)), .27, zz + rnd.uniform(-.1, .1))], [(0, 1, 2)], F, MATS["dirtyglass"])
    if blind:
        cylinder(F @ T((-w / 2 + .06, .19, h - .2)) @ RY(90), .028, w - .12, MATS["canvas"], n=14)
        z = h - .2 - blind
        mesh("rollerblind", [(-w / 2 + .07 + i * (w - .14) / 10, .19 + .012 * math.sin(i * 1.3) * k, h - .2 - blind * k / 4 + (.05 * i / 10 if k == 4 else 0)) for i in range(11) for k in range(5)], [(i * 5 + k, i * 5 + 5 + k, i * 5 + 6 + k, i * 5 + 1 + k) for i in range(10) for k in range(4)], F, MATS["canvas"], True)
        tube([F @ Vector((0, .18, z + .03)), F @ Vector((.01, .16, z - .22))], .003, MATS["canvas"]), cylinder(F @ T((.01, .16, z - .25)), .014, .03, MATS["htrim"], n=12)
    for i in range(boards):
        B = F @ T((0, -.05, sill + .22 + (h - sill - .3) * (i + .4) / boards)) @ RY(rnd.uniform(-9, 9))
        box(B, (-w / 2 - .14, -.016, -.085), (w / 2 + .14, .012, .085), MATS["floorwood"], .004), [cylinder(B @ T((s * (w / 2 + .08), -.016, q)) @ RX(90), .008, .004, MATS["iron"], n=8) for s in (-1, 1) for q in (-.04, .04)]
    box(F, (-w * 1.5, 2.6, -1), (w * 1.5, 2.7, h + 1.5), MATS["nightsky"])
    if night:
        lamp("AREA", F @ Vector((.5, 1.3, h + .3)), night, NIGHT, .9, aim=F @ Vector((-.5, -2.4, 0)))
    if rad:
        I.radiator(F @ T((0, -.01, 0)), min(1.0, w - .1), sill - .12)


# ---------------------------------------------------------------- ceilings
def globe(x, z, H, on=1.0, drop=.95, e=120, col=GLOBE, broken=False):
    """Schoolhouse globe on a brass stem. The lamp hangs under the glass so the ceiling stays dark."""
    lathe(at(x, z, H - .05), [(0, 0), (.09, 0), (.07, .05), (0, .05)], MATS["oldbrass"], 24), tube([at(x, z, H - .04).translation, at(x, z, H - drop + .22).translation], .010, MATS["oldbrass"]), lathe(at(x, z, H - drop + .12), [(.075, 0), (.085, .05), (.05, .10), (0, .11)], MATS["oldbrass"], 24)
    if not broken:
        lathe(at(x, z, H - drop - .20), [(0, 0), (.09, .012), (.165, .07), (.19, .15), (.17, .23), (.11, .30), (.075, .33)], MATS["globeon" if on else "globeoff"], 32)
    else:
        lathe(at(x, z, H - drop - .02), [(.186, .0), (.17, .05), (.11, .12), (.075, .15)], MATS["globeoff"], 32), lathe(at(x, z, H - drop - .0), [(0, 0), (.028, .02), (.03, .05), (.013, .10)], MATS["globeoff"], 16)
    if on:
        lamp("SPOT", at(x, z, H - drop - .26).translation, e * on, col, .12, aim=at(x, z, 0).translation, angle=150, blend=1.0), lamp("POINT", at(x, z, H - drop + .1).translation, e * on * .22, col, .25)


def beam(x0, z0, x1, z1, H, d=.28, w=.30):
    box(at(0, 0), (min(x0, x1) - (w / 2 if x0 == x1 else 0), -max(z0, z1) - (w / 2 if z0 == z1 else 0), H - d), (max(x0, x1) + (w / 2 if x0 == x1 else 0), -min(z0, z1) + (w / 2 if z0 == z1 else 0), H), MATS["hceil"], .02)


def patch(x, z, H, r=.6, seed=0):
    """Fallen plaster: laths, ragged lips, and the pieces on the floor under it."""
    n, C = 26, at(x, z, H)
    P = [(r * (1 + .22 * math.sin(i * 1.7 + seed) + .12 * math.sin(i * 3.1 + seed * 2)) * math.cos(2 * math.pi * i / n) * 1.3, r * (1 + .22 * math.sin(i * 1.7 + seed) + .12 * math.sin(i * 3.1 + seed * 2)) * math.sin(2 * math.pi * i / n)) for i in range(n)]
    mesh("hole", [(a, b, -.012) for a, b in P], [tuple(range(n))[::-1]], C, MATS["black"])
    mesh("lip", [(a * k, b * k, z_) for k, z_ in ((1, -.013), (1.07, -.030), (1.12, -.001)) for a, b in P], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)], C, MATS["hceil"])
    for i in range(int(r * 2 / .055)):
        y = -r + .03 + i * .055
        w = 1.3 * math.sqrt(max(0, r * r - y * y)) * .95
        if w > .1:
            box(C, (-w, y - .017, -.022), (w * (1 if rnd.random() > .15 else .3), y + .017, -.014), MATS["lath"])


# ---------------------------------------------------------------- equipment
def castors(M, xs, ys, r=.045):
    for x in xs:
        for y in ys:
            cylinder(M @ T((x - .012, y, r)) @ RY(90), r, .024, MATS["rubber"], n=16), tube([M @ Vector((x, y, r)), M @ Vector((x, y, r + .07))], .010, MATS["hsteel"])


def gurney(M, sheet="linen", used=True, straps=True, up=0):
    """Ambulance trolley: X frame, thin pad, rails, head towards +y."""
    castors(M, (-.24, .24), (-.75, .75), .075)
    P = lambda *p: M @ Vector(p)
    for x in (-.27, .27):
        tube([P(x, -.98, .74), P(x, .98, .74)], .018, MATS["chrome"]), tube([P(x, -.75, .16), P(x, .55, .72)], .013, MATS["chrome"]), tube([P(x, .75, .16), P(x, -.55, .72)], .013, MATS["chrome"]), tube([P(x * 1.1, -.4, .76), P(x * 1.1, -.35, .98), P(x * 1.1, .35, .98), P(x * 1.1, .4, .76)], .010, MATS["chrome"])
    for y in (-.98, .98):
        tube([P(-.27, y, .74), P(-.2, y * 1.07, .82), P(.2, y * 1.07, .82), P(.27, y, .74)], .014, MATS["chrome"])
    box(M, (-.27, -.95, .755), (.27, .35, .83), MATS["rubbersheet"], .03), box(M @ T((0, .35, .755)) @ RX(up), (-.27, 0, 0), (.27, .60, .075), MATS["rubbersheet"], .03)
    if used:
        n = 16
        mesh("bedsheet", [((i / n - .5) * .74, -.88 + j / n * 1.1, .838 + .014 * math.sin(9 * i / n + 7 * j / n) - (.9 * max(0, abs(i / n - .5) * .74 - .28))) for i in range(n + 1) for j in range(n + 1)], [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], M, MATS[sheet], True), box(M @ T((0, .35, .755)) @ RX(up), (-.20, .24, .068), (.20, .50, .15), MATS["linen"], .04)
    if straps:
        for y in (-.5, .05):
            tube([P(-.28, y, .78), P(-.27, y, .856), P(.27, y + .03, .856), P(.29, y + .03, .70), P(.30, y + .02, .42)], .012, MATS["clothC"])


def oxygen(x, z, rot=0, n=1, cart=True):
    for i in range(n):
        M = at(x, z, .06 if cart else 0, rot) @ T((i * .26, 0, 0))
        m = MATS["oxygreen" if (i + n) % 2 else "oxywhite"]
        lathe(M, [(0, 0), (.095, 0), (.105, .03), (.105, 1.02), (.085, 1.12), (.035, 1.19), (.035, 1.24)], m, 28), cylinder(M @ T((0, 0, 1.24)), .022, .07, MATS["oldbrass"], n=14), cylinder(M @ T((-.05, 0, 1.285)) @ RY(90), .010, .1, MATS["oldbrass"], n=10), cylinder(M @ T((.05, -.03, 1.285)) @ RX(90), .034, .022, MATS["henamel"], n=20), cylinder(M @ T((0, 0, 1.315)), .030, .012, MATS["enamelred"], n=8)
        None
        tube([M @ Vector(p) for p in ((.05, -.05, 1.26), (.12, -.12, 1.05), (.10, -.13, .70), (.16, -.10, .42))], .006, MATS["hrubber"])
    if cart:
        M = at(x, z, 0, rot)
        box(M, (-.14, -.13, .035), (.14 + (n - 1) * .26, .13, .06), MATS["iron"], .004), [cylinder(M @ T((s, .15, .08)) @ RY(90), .08, .03, MATS["rubber"], n=20) for s in (-.17, .14 + (n - 1) * .26)]
        for q in (-.13, .13 + (n - 1) * .26):
            tube([M @ Vector((q, .13, .05)), M @ Vector((q, .14, 1.0)), M @ Vector((q, .26, 1.12))], .011, MATS["iron"])
        tube([M @ Vector((-.13, .13, .72)), M @ Vector((-.13, -.115, .72)), M @ Vector((.13 + (n - 1) * .26, -.115, .72)), M @ Vector((.13 + (n - 1) * .26, .13, .72))], .006, MATS["chainsteel" if "chainsteel" in MATS else "iron"])


def chartcart(M, n=9):
    """Steel cart with patients' charts hanging in a row, some pulled out."""
    castors(M, (-.38, .38), (-.18, .18))
    for x in (-.40, .40):
        for y in (-.2, .2):
            tube([M @ Vector((x, y, .10)), M @ Vector((x, y, .98))], .012, MATS["hsteel"])
    for z in (.18, .60):
        box(M, (-.41, -.21, z), (.41, .21, z + .015), MATS["hsteel"], .004)
    box(M, (-.43, -.23, .98), (.43, .23, 1.0), MATS["hsteel"], .006), tube([M @ Vector((.43, -.18, .9)), M @ Vector((.52, -.18, .95)), M @ Vector((.52, .18, .95)), M @ Vector((.43, .18, .9))], .010, MATS["hsteel"])
    for i in range(n):
        x = -.36 + i * .72 / n + rnd.uniform(-.01, .01)
        box(M @ T((x, rnd.choice((0, 0, -.05)), .62)) @ RY(rnd.uniform(-6, 9)), (0, -.13, 0), (.022, .13, .32), MATS[("henamel", "hsteel", "tag")[i % 3]], .003), box(M, (x + .003, -.12, .70), (x + .018, .12, .955), MATS["paper"])
    for i in range(4):
        box(M @ T((-.28 + i * .02, 0, .195 + i * .03)) @ RZ(rnd.uniform(-8, 8)), (-.12, -.16, 0), (.14, .16, .025), MATS["bench" if i % 2 else "paper"], .002)


def basin(F, x, z=.84, mirror=True, soap=True):
    """Porcelain wash basin with elbow taps, trap and mirror."""
    G = F @ T((x, 0, z))
    n = 28
    v = [(r * 1.18 * math.cos(2 * math.pi * i / n), -.25 + r * .92 * math.sin(2 * math.pi * i / n), q) for r, q in ((.10, -.20), (.23, -.12), (.27, .0), (.24, .02), (.21, 0), (.17, -.09), (.05, -.13), (.0, -.13)) for i in range(n)]
    mesh("basin", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(7) for i in range(n)], G, MATS["porcelain"], True), box(G, (-.31, -.10, -.06), (.31, 0, .16), MATS["porcelain"], .02)
    for s in (-1, 1):
        tube([G @ Vector(p) for p in ((s * .13, -.02, .10), (s * .13, -.09, .10), (s * .13, -.09, .17), (s * .20, -.16, .18))], .010, MATS["chrome"])
    tube([G @ Vector(p) for p in ((0, 0, .11), (0, -.10, .13), (0, -.20, .12), (0, -.21, .07))], .012, MATS["chrome"]), tube([G @ Vector(p) for p in ((0, -.25, -.18), (0, -.25, -.34), (0, -.20, -.40), (0, -.12, -.36), (0, 0, -.36))], .018, MATS["chrome"])
    if mirror:
        box(G, (-.25, -.025, .38), (.25, 0, 1.02), MATS["hsteel"], .006), box(G, (-.23, -.028, .40), (.23, -.024, 1.0), MATS["mirror"]), box(G, (-.27, -.13, .30), (.27, 0, .315), MATS["pane" if "pane" in MATS else "hsteel"])
    if soap:
        lathe(G @ T((.36, -.06, .32)), [(0, 0), (.035, .01), (.045, .05), (.035, .11), (.012, .13), (0, .13)], MATS["brownglass"], 18), box(G, (.30, -.10, .29), (.42, 0, .32), MATS["chrome"], .004), box(G, (-.52, -.11, .22), (-.36, 0, .50), MATS["henamel"], .012), quad(G @ T((-.44, -.09, .17)) @ RX(8), .13, .13, "paperplain" if "paperplain" in MATS else "enamel")


def screenfold(x, z, rot=0, n=3, mat="linen", fallen=False):
    """Folding ward screen: tube frames on castors with laced cloth."""
    M = at(x, z, 0, rot) @ (RX(84) @ T((0, 0, .1)) if fallen else Matrix())
    for i in range(n):
        G = M @ T((sum(.62 * math.cos(math.radians(24 * (-1) ** k)) for k in range(i)), sum(.62 * math.sin(math.radians(24 * (-1) ** k)) for k in range(i)), 0)) @ RZ(24 * (-1) ** i)
        P = lambda *p: G @ Vector(p)
        tube([P(.02, 0, .08), P(.02, 0, 1.70), P(.60, 0, 1.70), P(.60, 0, .08)], .012, MATS["hsteel"]), tube([P(.02, 0, .26), P(.60, 0, .26)], .008, MATS["hsteel"])
        [cylinder(G @ T((q - .01, 0, .04)) @ RY(90), .038, .02, MATS["rubber"], n=14) for q in (.03, .59)]
        a = 14
        mesh("wardcurtain", [(.05 + .52 * j / a, .022 * math.sin(j * 1.5) * (1 if k % 2 else .7), .30 + k * .34) for j in range(a + 1) for k in range(5)], [(j * 5 + k, j * 5 + 5 + k, j * 5 + 6 + k, j * 5 + 1 + k) for j in range(a) for k in range(4)], G, MATS[mat], True)


def cabinet(M, w=.95, h=1.95, d=.42, full=.8, seed=0, broken=False):
    """Enamelled instrument cabinet with glass doors and glass shelves."""
    for q, r in (((-w / 2, -d, .12), (w / 2, 0, .60)), ((-w / 2, -.02, .60), (w / 2, 0, h)), ((-w / 2, -d, h - .06), (w / 2, 0, h)), ((-w / 2, -d, .6), (-w / 2 + .03, 0, h)), ((w / 2 - .03, -d, .6), (w / 2, 0, h))):
        box(M, q, r, MATS["henamel"], .006)
    for x in (-w / 2 + .04, w / 2 - .04):
        for y in (-d + .04, -.04):
            tube([M @ Vector((x, y, 0)), M @ Vector((x, y, .13))], .015, MATS["hsteel"])
    for s in (-1, 1):
        a, b = (0.004, w / 2) if s > 0 else (-w / 2, -.004)
        box(M, (a + .01, -d - .015, .15), (b - .01, -d, .57), MATS["henamel"], .008)
        for q, r in (((a, -d - .015, .62), (a + .035, -d, h - .07)), ((b - .035, -d - .015, .62), (b, -d, h - .07)), ((a, -d - .015, .62), (b, -d, .66)), ((a, -d - .015, h - .11), (b, -d, h - .07))):
            box(M, q, r, MATS["henamel"], .004)
        if not broken:
            quad(M @ T(((a + b) / 2, -d - .006, (h + .55) / 2)), w / 2 - .07, h - .77, "dirtyglass")
        cylinder(M @ T((s * .035, -d - .012, 1.12)) @ RX(90), .012, .02, MATS["chrome"], n=12)
    for k in range(4):
        z = .62 + k * (h - .75) / 4
        box(M, (-w / 2 + .03, -d + .03, z), (w / 2 - .03, -.03, z + .008), MATS["pane" if "pane" in MATS else "hsteel"])
        x = -w / 2 + .08
        while x < w / 2 - .1:
            t = rnd.random()
            if t < full:
                G = M @ T((x, rnd.uniform(-d + .1, -.12), z + .008))
                if t < full * .4:
                    bottle(G, rnd.uniform(.022, .04), rnd.uniform(.09, .2), rnd.choice(("brownglass", "brownglass", "pane", "oxywhite")))
                elif t < full * .6:
                    box(G @ RZ(rnd.uniform(-15, 15)), (-.045, -.04, 0), (.045, .04, rnd.uniform(.05, .13)), MATS[rnd.choice(("henamel", "bench", "tag", "bandblue", "paper"))], .003)
                elif t < full * .8:
                    lathe(G, [(0, 0), (.05, 0), (.065, .05), (.058, .05), (.045, .008), (0, .008)], MATS["hsteel"], 20)
                else:
                    [cylinder(G @ T((rnd.uniform(-.03, .03), rnd.uniform(-.05, .05), .02 + q * .025)) @ RY(90), .018, .07, MATS["linen"], n=12) for q in range(3)]
            x += rnd.uniform(.08, .15)


def bottle(M, r=.03, h=.14, mat="brownglass", label=True):
    lathe(M, [(0, 0), (r, 0), (r, h * .68), (r * .45, h * .82), (r * .42, h * .92), (r * .55, h * .93), (r * .55, h), (0, h)], MATS[mat], 18)
    if label:
        lathe(M @ T((0, 0, h * .15)), [(r * 1.02, 0), (r * 1.02, h * .4)], MATS["paper"], 18)


def kidney(M, s=1.0):
    n = 24
    P = [((.11 + .018 * math.cos(2 * a)) * math.cos(a) * s, (.055 + (.02 * math.cos(a) ** 2 if math.sin(a) > 0 else -.012 * math.cos(a * 3) ** 2)) * math.sin(a) * s) for a in (2 * math.pi * i / n for i in range(n))]
    mesh("kidney", [(x * k, y * k, z) for k, z in ((.8, 0), (1, .038 * s), (.94, .038 * s), (.75, .006)) for x, y in P], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)] + [tuple(range(3 * n, 4 * n))], M, MATS["hsteel"], True)


def tools(M, n=5, w=.3, d=.18):
    """Instruments left lying: scissors, forceps, scalpels."""
    for i in range(n):
        G = M @ T((rnd.uniform(-w / 2, w / 2), rnd.uniform(-d / 2, d / 2), .004 + i * .0015)) @ RZ(rnd.uniform(0, 180))
        P = lambda *p: G @ Vector(p)
        if i % 3 == 2:
            box(G, (-.07, -.004, 0), (.03, .004, .004), MATS["chrome"], .001), box(G, (.03, -.005, 0), (.065, .003, .0015), MATS["chrome"])
        else:
            for s in (-1, 1):
                tube([P(-.075, s * .004, 0), P(-.01, s * .002, 0), P(.055, s * .022, 0)], .0026, MATS["chrome"]), tube([P(.068 + .014 * math.cos(a * .9), s * .026 + .012 * math.sin(a * .9), 0) for a in range(8)], .0022, MATS["chrome"])


def trolley(M, w=.62, d=.42, items=9, blood=False):
    """Two shelf dressing trolley with a mixed load."""
    castors(M, (-w / 2, w / 2), (-d / 2, d / 2))
    for x in (-w / 2, w / 2):
        for y in (-d / 2, d / 2):
            tube([M @ Vector((x, y, .11)), M @ Vector((x, y, .92))], .011, MATS["hsteel"])
    for z in (.32, .84):
        box(M, (-w / 2, -d / 2, z), (w / 2, d / 2, z + .012), MATS["hsteel"], .003), tube([M @ Vector(p) for p in ((-w / 2, -d / 2, z + .06), (w / 2, -d / 2, z + .06), (w / 2, d / 2, z + .06), (-w / 2, d / 2, z + .06), (-w / 2, -d / 2, z + .06))], .006, MATS["hsteel"])
    kidney(M @ T((-w * .22, -.05, .853)) @ RZ(20)), tools(M @ T((w * .16, -d * .2, .853)), 5, .22, .12)
    for i in range(items):
        G = M @ T((rnd.uniform(-w / 2 + .06, w / 2 - .06), rnd.uniform(.02, d / 2 - .05), .853 if i % 2 else .333))
        [lambda: bottle(G, rnd.uniform(.022, .038), rnd.uniform(.10, .2), rnd.choice(("brownglass", "oxywhite", "pane"))), lambda: cylinder(G @ T((0, 0, .02)) @ RY(90), .022, .08, MATS["linen"], n=14), lambda: box(G @ RZ(rnd.uniform(0, 40)), (-.05, -.035, 0), (.05, .035, .06), MATS[rnd.choice(("tag", "henamel", "bench"))], .004), lambda: lathe(G, [(0, 0), (.045, 0), (.05, .11), (.045, .11), (0, .1)], MATS["hsteel"], 20)][i % 4]()
    None


def hamper(M, full=True, mat="canvas"):
    """Canvas laundry bag in a wheeled frame, sheets hanging over the rim."""
    castors(M, (-.22, .22), (-.22, .22), .035)
    for x in (-.24, .24):
        for y in (-.24, .24):
            tube([M @ Vector((x, y, .09)), M @ Vector((x, y, .92))], .010, MATS["hsteel"])
    n = 28
    f = lambda i, r: (r * (.93 + .05 * math.sin(i * 2.3)) * max(-.8, min(.8, 1.15 * math.cos(2 * math.pi * i / n))) * 1.2, r * (.93 + .05 * math.cos(i * 1.9)) * max(-.8, min(.8, 1.15 * math.sin(2 * math.pi * i / n))) * 1.2)
    mesh("hamper", [(*f(i, r), z) for r, z in ((.20, .13), (.25, .35), (.235, .65), (.245, .92), (.26, .86)) for i in range(n)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(4) for i in range(n)], M, MATS[mat], True)
    if full:
        m = 12
        mesh("bedsheet", [((i / m - .5) * .62, (j / m - .5) * .62, .90 + .13 * math.exp(-6 * ((i / m - .5) ** 2 + (j / m - .5) ** 2)) + .035 * math.sin(i * 1.7 + j) * math.cos(j * 1.3) - (1.6 * max(0, abs(i / m - .5) - .40) + 2.4 * max(0, abs(j / m - .5) - .40)) * (1.4 if i > m / 2 else .5)) for i in range(m + 1) for j in range(m + 1)], [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(m) for j in range(m)], M, MATS["linen"], True)


def bench(M, n=1.9, mat="htrim"):
    """Slatted oak waiting bench with curved cast iron ends."""
    for i in range(5):
        box(M, (-n / 2, -.44 + i * .085, .43), (n / 2, -.44 + i * .085 + .07, .455), MATS[mat], .006)
    for i in range(4):
        box(M @ T((0, -.02 + i * .028, .56 + i * .095)) @ RX(-15), (-n / 2, -.012, 0), (n / 2, .012, .075), MATS[mat], .006)
    for x in (-n / 2 + .06, 0, n / 2 - .06):
        P = lambda *p: M @ Vector((x, *p))
        tube([P(-.44, 0), P(-.40, .20), P(-.42, .42), P(0, .42), P(.10, .95)], .018, MATS["iron"]), tube([P(.02, 0), P(-.04, .22), P(-.02, .42)], .018, MATS["iron"])
        if x:
            tube([P(-.42, .43), P(-.43, .64), P(-.30, .67), P(.03, .66)], .015, MATS["iron"])


def fountain(F, x):
    G = F @ T((x, 0, 0))
    box(G, (-.17, -.30, .10), (.17, 0, .86), MATS["porcelain"], .05), lathe(G @ T((0, -.20, .84)), [(0, .02), (.12, .03), (.19, .07), (.21, .10), (.18, .10), (.10, .05), (0, .04)], MATS["porcelain"], 28), tube([G @ Vector(p) for p in ((.10, -.16, .92), (.10, -.18, .99), (.05, -.20, 1.0))], .009, MATS["chrome"])


def firehose(F, x, z=1.05):
    G = F @ T((x, 0, z))
    box(G, (-.36, -.16, -.36), (.36, 0, .42), MATS["enamelred"], .012), box(G, (-.31, -.165, -.31), (.31, -.155, .37), MATS["black"])
    for r in (.24, .19, .14, .09):
        tube([G @ Vector((r * math.cos(a * .42), -.18, .03 + r * math.sin(a * .42))) for a in range(16)], .020, MATS["canvas"])
    cylinder(G @ T((0, -.21, .03)) @ RX(-90), .05, .05, MATS["oldbrass"], n=18), tube([G @ Vector(p) for p in ((.24, -.19, .03), (.28, -.2, -.25), (.20, -.22, -.33))], .018, MATS["canvas"]), quad(G @ T((0, -.17, .30)), .5, .12, "dirtyglass")


def notice(F, x, z=1.95, n=4, w=1.1, h=.78, papers=("doc0", "doc1", "bwx_ho_roster", "doc2")):
    G = F @ T((x, -.02, z))
    box(G, (-w / 2 - .05, -.03, -h / 2 - .05), (w / 2 + .05, .02, h / 2 + .05), MATS["htrim"], .008), box(G, (-w / 2, -.034, -h / 2), (w / 2, -.02, h / 2), MATS["cork"])
    for i in range(n):
        A.picture(G @ T((-w / 2 + (i + .5) * w / n, -.034, rnd.uniform(-.1, .12))), papers[i % len(papers)], min(.30, w / n * .85), rnd.uniform(-6, 6))


def clock(F, x, z=2.35, h=2, m=17):
    G = F @ T((x, -.02, z)) @ RX(90)
    cylinder(G, .20, .06, MATS["htrim"], n=36), cylinder(G @ T((0, 0, .06)), .175, .004, MATS["enamel"], n=36)
    g = F @ T((x, -.088, z))
    for i in range(12):
        box(g @ RY(i * 30), (-.004, 0, .135), (.004, .003, .162), MATS["black"])
    box(g @ RY(30 * h + m / 2), (-.007, -.003, -.02), (.007, 0, .10), MATS["black"]), box(g @ RY(m * 6), (-.005, -.006, -.03), (.005, -.003, .145), MATS["black"])


def poster(F, x, z, name, w=.46, tilt=0.0, frame=True):
    if frame:
        import bpy
        im = bpy.data.images.load(str(I.PRINTS / f"{name}.jpg"), check_existing=True)
        h = w * im.size[1] / im.size[0]
        box(F @ T((x, 0, z)) @ RY(tilt), (-w / 2 - .035, -.025, -h / 2 - .035), (w / 2 + .035, 0, h / 2 + .035), MATS["htrim"], .006), quad(F @ T((x, -.028, z)) @ RY(tilt), w, h, name)
    else:
        A.picture(F @ T((x, -.01, z)), name, w, tilt)


def ivhook(F, x, z=1.95, bag=True):
    tube([F @ Vector(p) for p in ((x, 0, z), (x, -.16, z), (x, -.18, z + .04))], .007, MATS["hsteel"])
    if bag:
        G = F @ T((x, -.16, z))
        box(G, (-.055, -.016, -.26), (.055, .016, -.03), MATS["plastic"], .014), box(G, (-.045, -.019, -.255), (.045, .010, -.17), MATS["blooddrip"], .01), tube([G @ Vector(p) for p in ((0, 0, -.26), (.02, -.03, -.6), (-.04, -.06, -.95), (.05, -.12, -1.25))], .003, MATS["plastic"])


def pipes(F, a, b, z, spec=((0, .055, "hplaster"), (.17, .032, "iron"), (.27, .022, "copper")), y=-.16):
    """Service run under the ceiling: lagged heating pipe, water, gas; on hangers."""
    for dz, r, m in spec:
        tube([F @ Vector((a, y, z + dz)), F @ Vector((b, y, z + dz))], r, MATS[m])
        n = int((b - a) / 2.2)
        for i in range(n + 1):
            x = a + .3 + i * (b - a - .6) / max(1, n)
            cylinder(F @ T((x - .02, y, z + dz)) @ RY(90), r + .012, .04, MATS["iron"], n=18), box(F, (x - .012, y, z + dz - .012), (x + .012, 0, z + dz + .012), MATS["iron"])


def hang(x, z, name, H, w=1.25, rot=90, y=2.62):
    M = at(x, z, y, rot)
    h = w * .42
    box(M, (-w / 2 - .03, -.03, -h / 2 - .03), (w / 2 + .03, .03, h / 2 + .03), MATS["htrim"], .008)
    for s in (0, 180):
        quad(M @ RZ(s) @ T((0, -.033, 0)), w, h, name)
    for s in (-1, 1):
        tube([M @ Vector((s * w * .4, 0, h / 2)), M @ Vector((s * w * .4, 0, H - y))], .006, MATS["iron"])


def monitor(M, on=True):
    """Bedside heart monitor of the time on a small stand."""
    castors(M, (-.17, .17), (-.17, .17), .035), box(M, (-.2, -.2, .10), (.2, .2, .14), MATS["hsteel"], .01), tube([M @ Vector((0, 0, .14)), M @ Vector((0, 0, 1.02))], .022, MATS["hsteel"]), box(M, (-.20, -.17, 1.02), (.20, .17, 1.34), MATS["henamel"], .02), box(M, (-.17, -.178, 1.10), (.05, -.168, 1.31), MATS["black"], .006)
    for i in range(3):
        cylinder(M @ T((.12, -.17, 1.27 - i * .075)) @ RX(90), .018, .02, MATS["bakelite"], n=16)
    if on:
        tube([M @ Vector((-.155 + i * .0135, -.181, 1.20 + (.07 if i % 7 == 3 else -.03 if i % 7 == 4 else 0))) for i in range(15)], .0022, MATS["monitor"]), lamp("POINT", M @ Vector((-.06, -.32, 1.2)), 3.2, (.35, 1, .5), .08)
    else:
        tube([M @ Vector((-.155, -.181, 1.20)), M @ Vector((.034, -.181, 1.20))], .0022, MATS["monitor"])
    tube([M @ Vector(p) for p in ((-.1, -.17, 1.06), (-.18, -.34, .9), (-.25, -.45, .55), (-.3, -.5, .2))], .005, MATS["black"])


def oplamp(x, z, H, e=420, aim=(0, 0), col=GLOBE, y=2.05):
    """Seven eyed operating lamp on a counterweighted arm."""
    lathe(at(x, z, H - .09), [(0, 0), (.16, 0), (.18, .05), (.14, .09)], MATS["henamel"], 30), tube([at(x, z, H - .05).translation, at(x, z, y + .45).translation], .030, MATS["hsteel"])
    P = at(x + aim[0] * .4, z + aim[1] * .4, y)
    tube([at(x, z, y + .45).translation, at(x + aim[0] * .55, z + aim[1] * .55, y + .42).translation, P.translation + Vector((0, 0, .14))], .022, MATS["hsteel"])
    d = (at(x + aim[0], z + aim[1], .8).translation - P.translation).normalized()
    R = P @ d.to_track_quat("-Z", "Y").to_matrix().to_4x4()
    lathe(R, [(0, .15), (.18, .14), (.34, .07), (.37, -.02), (.35, -.02), (.33, .02), (0, .05)], MATS["henamel"], 40)
    for i in range(7):
        a = i * math.pi / 3
        q = R @ T((0, 0, 0) if i == 6 else (.215 * math.cos(a), .215 * math.sin(a), 0))
        cylinder(q @ T((0, 0, -.005)), .085, .03, MATS["hsteel"], n=26), cylinder(q @ T((0, 0, -.012)), .072, .006, MATS["globeon" if e and i not in (2, 4) else "globeoff"], n=26)
    if e:
        lamp("SPOT", R @ Vector((0, 0, -.06)), e, col, .30, aim=at(x + aim[0], z + aim[1], .8).translation, angle=78, blend=.75)


def liftdoor(F, w, h, floor="1"):
    """Bronze folding gate in front of the shaft, dial above."""
    jamb(F, w, h - .25, "hsteel", .10), box(F, (-w / 2, 1.5, 0), (w / 2, 1.55, h), MATS["black"]), box(F, (-w / 2, .12, h - .25), (w / 2, .16, h), MATS["hplaster"])
    for s in (-1, 1):
        box(F, (s * w / 2 if s < 0 else w / 2 - .05, .1, 0), (s * w / 2 + .05 if s < 0 else w / 2, 1.5, h), MATS["iron"])
    n = 9
    for i in range(n + 1):
        x = -w / 2 + .03 + i * (w - .06) / n
        box(F, (x - .008, .05, .02), (x + .008, .075, h - .28), MATS["oldbrass"])
        if i < n:
            for k in range(6):
                a, b, c = .15 + k * .38, .53 + k * .38, x + (w - .06) / n
                tube([F @ Vector((x, .062, a)), F @ Vector((c, .062, b))], .005, MATS["oldbrass"]), tube([F @ Vector((x, .062, b)), F @ Vector((c, .062, a))], .005, MATS["oldbrass"])
    G = F @ T((0, -.05, h + .06))
    cylinder(G @ RX(90), .20, .03, MATS["oldbrass"], n=36), cylinder(G @ T((0, -.03, 0)) @ RX(90), .17, .004, MATS["henamel"], n=36), box(G @ T((0, -.04, 0)) @ RY(-60), (-.006, 0, 0), (.006, .004, .14), MATS["black"]), [text(G @ T((.125 * math.cos(math.radians(150 - i * 40)), -.038, .125 * math.sin(math.radians(150 - i * 40)))), s, .05, MATS["black"], depth=.001) for i, s in enumerate("B123")]
    box(F, (w / 2 + .20, -.02, 1.05), (w / 2 + .32, 0, 1.30), MATS["oldbrass"], .006), [cylinder(F @ T((w / 2 + .26, -.02, q)) @ RX(90), .02, .012, MATS["bakelite"], n=16) for q in (1.13, 1.22)]


def linesfloor(x0, x1, z=.0, cols=("lineR", "lineG", "lineB"), gap=.13):
    """Way finding stripes let into the floor, worn through where people walk."""
    for i, c in enumerate(cols):
        x = x0
        while x < x1:
            n = rnd.uniform(.8, 2.6)
            box(at(0, 0), (x, -(z + i * gap) - .028, .001), (min(x1, x + n), -(z + i * gap) + .028, .0042), MATS[c])
            x += n + (rnd.uniform(.05, .5) if rnd.random() < .5 else .01)


# ---------------------------------------------------------------- what stands close to the lens
def near_props(rect, cams, kinds=(), off=.60, dist=1.25):
    """One thing within about 1.3 m of each camera, at the edge of its frame, so that every picture has a near layer.
    kinds: one entry per camera, "-" leaves a camera alone; default cycles through the list below."""
    import aftermath as A
    x0, z0, x1, z1 = rect[:4]
    for i, c in enumerate(cams):
        k = kinds[i] if i < len(kinds) else ("stand", "cable", "screen", "hook", "stand", "rail", "cable", "screen")[i % 8]
        if k == "-":
            continue
        (px, py, pz), (tx, ty, tz) = c[0], c[1]
        dx, dz = tx - px, tz - pz
        n = math.hypot(dx, dz) or 1
        dx, dz = dx / n, dz / n
        side = 1 if i % 2 else -1
        x, z = px + dx * dist - dz * side * off, pz + dz * dist + dx * side * off
        if not (x0 + .32 < x < x1 - .32 and z0 + .32 < z < z1 - .32):
            x, z = px + dx * dist + dz * side * off, pz + dz * dist - dx * side * off
        if not (x0 + .32 < x < x1 - .32 and z0 + .32 < z < z1 - .32):
            continue
        rot = math.degrees(math.atan2(-dx, -dz)) + rnd.uniform(-20, 20)
        H = rect[4] or 3.4
        if k == "stand":
            A.iv_stand(x, z, rot)
        elif k == "cable":                                                  # flex and a bare holder hanging out of the ceiling rose
            lathe(at(x, z, H - .04), [(0, 0), (.07, 0), (.055, .04), (0, .04)], MATS["hplaster"], 18)
            y = py + rnd.uniform(.25, .55)
            tube([at(x, z, H - .03).translation, at(x + .04, z + .03, (H + y) / 2).translation, at(x, z, y + .09).translation], .008, MATS["black"])
            lathe(at(x, z, y), [(0, 0), (.035, .01), (.035, .09), (.022, .09)], MATS["oldbrass"], 16), lathe(at(x, z, y - .085), [(0, 0), (.045, .03), (.035, .08), (0, .09)], MATS["globeoff"], 18)
        elif k == "screen":
            screenfold(x, z, rot + 90, 2)
        elif k == "hook":                                                   # drip bag on a ceiling hook, tube hanging down
            tube([at(x, z, H - .02).translation, at(x, z, py + .62).translation], .007, MATS["hsteel"])
            box(at(x, z, py + .30), (-.055, -.012, 0), (.055, .012, .30), MATS["vial3" if "vial3" in MATS else "pane"], .01)
            tube([at(x, z, py + .30).translation, at(x + .05, z + .04, py - .15).translation, at(x - .02, z + .02, py - .55).translation], .005, MATS["hrubber"])
        elif k == "rail":                                                   # sheet hanging from a rail
            A.curtain_rail(x - .5, z, x + .5, z, min(H - .5, 2.25), "linen", (0, .8))
            for q in (-.5, .5):
                tube([at(x + q, z, min(H - .5, 2.25)).translation, at(x + q, z, H).translation], .006, MATS["chrome"])
        elif k == "trolley":
            trolley(at(x, z, 0, rot))
        elif k == "oxy":
            oxygen(x, z, rot, 2)
