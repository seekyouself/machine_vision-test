"""The lowest floor of the laboratory: the tank and service hall, the test arena, the evacuation rail station.
Each room has its own origin in the middle. Layout follows design/黑水市/首领战.md §8-9; machines are stage scenery, not engineering."""
import math

import aftermath as A
import interiors as I
import kit
import labkit as L
import rooms_mall as R1
import sets as K
from interiors import RX, RY, at, flat, lathe, papers, pipe_run, put, quad, tube, wire
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, new_mat, plain, rnd
from mathutils import Matrix, Vector
from rooms_mall import V3, letters, reg, sheet
from rooms_mall2 import dial, glow, spot
from rooms_mall3 import drag

PY = "rooms_lab_low.py"
OWN = {k: (.05, .12, .0) for k in ("zwhite", "zfloor", "zarena", "zsteel", "zred", "zorange", "zgreen", "zblue", "zyellow", "zdark")}
TUNE = {**L.CLEAN, **OWN}
R1.PRINTS.update({
    "zp_bypass": (420, 300, "#caa21c", [("BYPASS", "black", 88, "#141210", .5, .30), ("KEEP CLOSED", "black", 52, "#141210", .5, .66)], [("frame", .04, "#141210")]),
    "zp_tank1": (600, 300, "#e8ecec", [("TANK 1", "black", 110, "#16323a", .5, .36), ("cycle complete   09/27  21:40", "mono", 28, "#16323a", .5, .76)], []),
    "zp_tank2": (600, 300, "#e8ecec", [("TANK 2", "black", 110, "#8a1c12", .5, .36), ("4.0 t   NOT TREATED", "mono", 40, "#8a1c12", .5, .76)], []),
    "zp_log": (520, 700, "#efece0", [("DRAIN LOG", "black", 62, "#16323a", .5, .10), ("27 SEP\n\n21:40  tank 1   ok\n22:10  bypass opened\n       by:  A.V.\n22:50  alarm\n\n28 SEP\n(nobody wrote\n anything)", "mono", 30, "#222", .5, .52)], []),
    "zp_arena": (900, 320, "#e8ecec", [("TEST CELL", "black", 120, "#16323a", .5, .36), ("NO PERSONNEL INSIDE WHILE RED", "bold", 40, "#8a1c12", .5, .76)], []),
    "zp_cool": (420, 200, "#1d5c86", [("COOLING", "black", 78, "#ffffff", .5, .5)], [("frame", .05, "#ffffff")]),
    "zp_vitals": (900, 620, "#04141a", [("SUBJECT  09", "mono", 50, "#5fe0d8", .30, .12), ("PULSE   188\nTEMP    41.6\nMASS   +38 kg", "mono", 56, "#5fe0d8", .36, .48), ("RECOVERY: YES", "mono", 50, "#ff6a4a", .34, .84)], [("frame", .015, "#1c5a5e")]),
    "zp_beam": (900, 300, "#caa21c", [("DISPOSAL BEAM", "black", 100, "#141210", .5, .32), ("CONFIRM THERE ARE NO COLLEAGUES ON THE TRACK", "bold", 32, "#141210", .5, .74)], [("frame", .04, "#141210")]),
    "zp_cap": (460, 220, "#e8ecec", [("CAPACITOR", "black", 66, "#16323a", .5, .34), ("HOLD TWO SECONDS", "bold", 36, "#8a1c12", .5, .74)], []),
    "zp_way": (1400, 260, "#16323a", [("EVACUATION RAIL", "black", 112, "#e8ecec", .5, .38), ("TWO CARS  -  LISTED STAFF ONLY", "bold", 46, "#ffb84a", .5, .80)], []),
    "zp_list": (460, 640, "#efece0", [("BOARDING LIST", "black", 50, "#16323a", .5, .09), ("1  Holm\n2  Price\n3  Lindqvist\n4  Achterberg\n5  - - -\n6  - - -\n\n41  KANE", "mono", 34, "#222", .5, .48), ("DO NOT RECOVER", "black", 44, "#8a1c12", .5, .88)], []),
    "zp_shed": (620, 220, "#e8ecec", [("FREIGHT", "black", 118, "#16323a", .5, .5)], []),
})


def zmats():
    K.materials(), L.materials()
    if "zwhite" in MATS:
        return
    L._panel("zwhite", (.60, .62, .62), .32), L._panel("zsteel", (.50, .52, .53), .22, .1, 1.0), L._panel("zdark", (.04, .045, .05), .35), L._panel("zred", (.50, .035, .025), .3), L._panel("zorange", (.62, .20, .02), .3), L._panel("zgreen", (.04, .30, .12), .3), L._panel("zblue", (.03, .14, .42), .3), L._panel("zyellow", (.62, .42, .02), .35)
    L._resin("zfloor", (.27, .29, .30), (.05, .055, .06), 2.0), L._resin("zarena", (.50, .52, .52), (.10, .11, .115), 1.0), L._resin("zplat", (.20, .21, .215), (.06, .06, .065), 1.5)
    for n, c, e in (("zcyan", L.TEAL, 5), ("zcold", (.35, .72, 1), 6), ("zwarn", (1, .06, .03), 7), ("zamb", L.AMBER, 7), ("zok", (.1, 1, .35), 5)):
        plain(n, c, .4, emit=e)
    plain("zscorch", (.010, .009, .008), .85)
    m, n = new_mat("glass_arena")                                                # thick, a little green, the same from both sides
    f = n.math("ADD", .04, n.math("MULTIPLY", n.math("POWER", n.new("ShaderNodeLayerWeight", {"Blend": .5}).outputs["Facing"], 4.0), .4))
    n.surface(n.new("ShaderNodeMixShader", {0: f, 1: n.new("ShaderNodeBsdfTransparent", {"Color": (.74, .92, .88, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfGlossy", {"Roughness": .05}).outputs[0]}))
    MATS["zglass"] = m


def ring(x, z, r0, r1, y, mat, a0=0, a1=360):
    n = max(6, int(abs(a1 - a0) / 6))
    v = []
    for i in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * i / n)
        v += [(r0 * math.cos(t), r0 * math.sin(t), y), (r1 * math.cos(t), r1 * math.sin(t), y)]
    mesh("ring", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], at(x, z), MATS[mat])


def stripes(x0, z0, x1, z1, y=.004, w=.30):
    """Black and yellow band on the floor, slanted; long side along x or z."""
    along = x1 - x0 >= z1 - z0
    a, b, c, d = (x0, x1, z0, z1) if along else (z0, z1, x0, x1)
    n = max(1, round((b - a) / w))
    s = (b - a) / n
    for i in range(n):
        p = [(a + i * s, c), (a + (i + 1) * s, c), (a + (i + 1) * s, d), (a + i * s, d)]
        p = [(min(b, q[0] + (.10 if k > 1 else 0)), q[1]) for k, q in enumerate(p)]
        mesh("stripe", [((q[0], -q[1], y) if along else (q[1], -q[0], y)) for q in p], [(0, 1, 2, 3)], Matrix(), MATS["zyellow" if i % 2 else "zdark"])


def pipe(pts, r, mat, arrow=None):
    """Coloured line with steel clamps."""
    pipe_run(pts, r, mat)
    for a, b in zip(pts, pts[1:]):
        p, q = V3(*a), V3(*b)
        n = int((q - p).length / 1.6)
        for k in range(n):
            c = p.lerp(q, (k + .5) / n)
            cylinder(T(c) @ (q - p).to_track_quat("Z", "Y").to_matrix().to_4x4() @ T((0, 0, -.03)), r * 1.18, .06, MATS["zsteel"], n=20)


def gantry(pts, y, w=.9, rails=(1, 1)):
    """Straight catwalk between two plan points at height y: grating, toe boards, rails."""
    (xa, za), (xb, zb) = pts
    a = math.degrees(math.atan2(-(zb - za), xb - xa))
    n_ = math.hypot(xb - xa, zb - za)
    M = at(xa, za, y, a)
    box(M, (0, -w / 2, -.04), (n_, w / 2, 0), MATS["zsteel"], .004), box(M, (0, -w / 2, -.16), (n_, -w / 2 + .05, -.02), MATS["zyellow"]), box(M, (0, w / 2 - .05, -.16), (n_, w / 2, -.02), MATS["zyellow"])
    for s, on in ((-1, rails[0]), (1, rails[1])):
        if on:
            for h in (.55, 1.05):
                tube([M @ Vector((0, s * w / 2, h)), M @ Vector((n_, s * w / 2, h))], .02, MATS["zyellow"])
            for k in range(int(n_ / 1.4) + 1):
                tube([M @ Vector((min(n_, k * 1.4), s * w / 2, 0)), M @ Vector((min(n_, k * 1.4), s * w / 2, 1.05))], .018, MATS["zyellow"])


def ladder(x, z, y0, y1, rot=0):
    M = at(x, z, 0, rot)
    for s in (-.22, .22):
        tube([M @ Vector((s, 0, y0)), M @ Vector((s, 0, y1 + .9))], .022, MATS["zyellow"])
    for k in range(int((y1 - y0) / .3)):
        tube([M @ Vector((-.22, 0, y0 + .25 + k * .3)), M @ Vector((.22, 0, y0 + .25 + k * .3))], .014, MATS["zsteel"])


# ================================================================= tank and service hall
def vat(x, z, label, hot=False):
    """Big upright steel vessel: dished top, bands, manhole, level tube, lamp ring."""
    M = at(x, z)
    lathe(M, [(0, .42), (.7, .46), (1.18, .70), (1.30, 1.0), (1.30, 3.05), (1.18, 3.35), (.7, 3.60), (0, 3.68)], MATS["zsteel"], 56)
    for h in (1.05, 2.0, 2.95):
        lathe(M, [(1.30, h - .04), (1.335, h - .04), (1.335, h + .04), (1.30, h + .04)], MATS["zdark"], 56)
    lathe(M, [(1.31, 2.44), (1.325, 2.44), (1.325, 2.50), (1.31, 2.50)], MATS["zwarn" if hot else "zcyan"], 56)
    for a in (45, 135, 225, 315):
        box(M @ RZ(a), (.98, -.10, 0), (1.20, .10, .95), MATS["zdark"], .015), box(M @ RZ(a), (.92, -.18, 0), (1.28, .18, .04), MATS["zdark"], .008)
    D = M @ T((0, -1.30, 1.55))
    cylinder(D @ RX(90), .36, .10, MATS["zsteel"], n=36), cylinder(D @ T((0, -.10, 0)) @ RX(90), .30, .03, MATS["zdark"], n=36)
    for k in range(10):
        a = k * math.pi / 5
        cylinder(D @ T((.33 * math.cos(a), -.10, .33 * math.sin(a))) @ RX(90), .022, .03, MATS["chrome"], n=8)
    tube([D @ Vector((-.16, -.15, 0)), D @ Vector((.16, -.15, 0))], .018, MATS["chrome"])
    sheet(M @ T((.0, -1.345, 2.23)), label, .62), dial(M @ RZ(28) @ T((0, -1.31, 1.75)), .12, 8 if hot else 1, 0, "chrome"), dial(M @ RZ(28) @ T((0, -1.31, 1.42)), .09, 10 if hot else 7, 0, "chrome")
    G = M @ RZ(-34) @ T((0, -1.37, 1.0))
    cylinder(G, .035, 1.9, MATS["zglass"], n=16), cylinder(G, .027, 1.62 if hot else .16, MATS["zwarn" if hot else "zcyan"], n=12)
    for h in (0, 1.9):
        cylinder(G @ T((0, 0, h - .04)), .055, .08, MATS["chrome"], n=14)


def room_waste():
    zmats()
    X, Z, H = 8.0, 4.0, 5.2
    L.floor(-X, -Z, X, Z, "zfloor")
    N, S, W, E = (I.wall_frame(s, -X, -Z, X, Z) for s in "NSWE")
    L.wall(N, 16, H, [(1.05, 1.5, 2.4, "doorshut", "CONTROL", "lamber")], upper="lwhite", lower="lgrey", energy=30), L.wall(S, 16, H, [(X - 3.5 - .75, 1.5, 2.4, "doorshut", "TEST CELL", "lred")], energy=30), L.wall(W, 8, H, energy=26), L.wall(E, 8, H, energy=26)
    L.ceiling(-X, -Z, X, Z, H, bay=2.6, lit=.8, energy=100)
    vat(-3.4, 0, "zp_tank1"), vat(3.4, 0, "zp_tank2", True)
    # four colours of line, each from the ceiling to its place
    for x, k in ((-3.4, 0), (3.4, 1)):
        pipe([(x - .5, 4.9, -.2), (x - .5, 3.55, -.2)], .13, "zred"), pipe([(x + .5, 4.6, .25), (x + .5, 3.5, .25)], .09, "zorange"), pipe([(x, .30, 0), (x, .30, -2.2), (x, .30, -3.6)], .10, "zgreen"), pipe([(x + .2, 3.6, -.5), (x + .2, 4.3, -.5), (x + .2, 4.3, -3.7)], .07, "zblue"), K.valve(at(x + .5, .12, 4.0, 0), .15, "zorange")
    pipe([(-7.7, 4.9, -.2), (7.7, 4.9, -.2)], .16, "zred"), pipe([(-7.7, 4.6, .25), (7.7, 4.6, .25)], .11, "zorange"), pipe([(-7.7, .30, -3.62), (7.2, .30, -3.62)], .13, "zgreen"), pipe([(-7.7, 4.3, -3.7), (7.7, 4.3, -3.7)], .10, "zblue"), pipe([(-7.7, 4.45, 3.7), (7.7, 4.45, 3.7)], .14, "zsteel")
    # the bypass: a yellow line round both tanks straight to the river drain; wheel and lamp are live
    pipe([(-7.62, 4.9, 1.2), (-7.62, .5, 1.2), (-6.7, .5, 1.2), (-6.7, -.1, 1.2)], .15, "zyellow"), box(at(-7.62, 1.2, 1.12), (-.24, -.24, 0), (.24, .24, .42), MATS["zyellow"], .03), cylinder(at(-7.40, 1.2, 1.33, 90) @ RX(90), .045, .18, MATS["chrome"], n=16)
    ring(-6.7, 1.2, .17, .42, .006, "zyellow"), sheet(W @ T((Z - 2.25, 0, 1.62)), "zp_bypass", .62), sheet(W @ T((Z - 3.1, 0, 1.45)), "zp_log", .52, 2), cylinder(at(-7.40, 1.2, 1.72, 90) @ RX(90), .05, .05, MATS["zwarn"], n=16), lamp("SPOT", V3(-5.6, 4.0, 2.2), 150, L.WARM, .08, aim=V3(-7.6, 1.2, 1.2), angle=60, blend=.6), lamp("POINT", V3(-7.2, 1.75, 1.2), 7, L.RED, .05)
    # catwalk along the north, over the pipe rack, with its ladder; pumps and cabinets below
    gantry(((-4.6, -3.2), (7.9, -3.2)), 2.95, .95, (1, 0)), ladder(-4.75, -3.2, 0, 2.95, 90)
    for x in (-4.0, -1.2, 1.6, 4.4, 7.2):
        box(at(x, -2.76), (-.05, -.05, 0), (.05, .05, 2.82), MATS["zsteel"], .006), box(at(x, -3.2, 2.72), (-.05, -.5, 0), (.05, .8, .10), MATS["zsteel"], .006)
    for x in (-1.9, .1, 6.2):
        M = at(x, -3.05)
        box(M, (-.55, -.30, 0), (.55, .30, .12), MATS["zdark"], .02), cylinder(M @ T((-.5, 0, .36)) @ RY(90), .19, .55, MATS["zblue"], .02, 28), cylinder(M @ T((.06, 0, .36)) @ RY(90), .24, .20, MATS["zsteel"], .02, 28), pipe([(x + .16, .55, -3.05), (x + .16, 1.7, -3.05), (x + .16, 1.7, -3.6)], .07, "zgreen")
        for k in range(7):
            box(M, (-.47 + k * .07, -.20, .33), (-.45 + k * .07, .20, .57), MATS["zdark"])
    for k in range(4):                                                           # filter housings on the east wall, ducts up
        q = E @ T((1.0 + k * 1.05, -.04, 0))
        box(q, (-.45, -.62, .15), (.45, 0, 2.25), MATS["zwhite"], .025), box(q, (-.38, -.64, .30), (.38, -.61, 1.15), MATS["lgrey"], .008), box(q, (-.38, -.64, 1.25), (.38, -.61, 2.10), MATS["lgrey"], .008), dial(q @ T((0, -.65, 1.68)), .09, 2 + k, 0, "chrome"), box(q, (-.30, -.655, .36), (-.24, -.64, .40), MATS["zok" if k != 2 else "zwarn"]), box(q, (-.2, -.45, 2.25), (.2, -.10, H), MATS["zsteel"], .01)
    C = at(0, 3.45, 0, 180)                                                      # local panel between the doors: the level chart nobody read
    box(C, (-1.4, -.30, 0), (1.4, .35, .86), MATS["ldark"], .015), mesh("desk", [(-1.4, -.36, .86), (1.4, -.36, .86), (1.4, .15, 1.02), (-1.4, .15, 1.02)], [(0, 1, 2, 3)], C, MATS["zwhite"]), box(C, (-1.4, .15, .86), (1.4, .35, 1.9), MATS["lgrey"], .012)
    for k in range(3):
        L.display(C @ T((-.9 + k * .9, .12, 1.0)), ("screen0", "screen1", "screen2")[k], .72, .44, False, 8)
    for k in range(18):
        box(C @ T((-1.2 + (k % 9) * .3, -.22 + .16 * (k // 9), .92 + .05 * (k // 9))), (-.05, -.04, 0), (.05, .04, .025), MATS[("zok", "lgrey", "zcyan", "lgrey", "zamb", "lgrey")[k % 6]], .006)
    for x, z in ((-3.4, 0), (3.4, 0)):
        ring(x, z, 1.72, 1.80, .004, "zyellow")
    L.path([(-6.2, -3.9), (-6.2, 2.75), (3.5, 2.75), (3.5, 3.9)], .8, "lfloor2", "lline"), L.path([(6.2, 2.75), (6.2, -1.9), (0, -1.9), (0, 2.75)], .8, "lfloor2", "lline")
    for a, b, c, d in ((-1.5, -.18, 1.5, .18), (-7.6, 3.55, -2.4, 3.8), (4.6, 3.55, 7.6, 3.8)):    # floor drains
        box(Matrix(), (a, -d, .001), (c, -b, .010), MATS["zdark"])
        for k in range(int((c - a) / .12)):
            box(Matrix(), (a + .04 + k * .12, -d + .03, .010), (a + .10 + k * .12, -b - .03, .016), MATS["zsteel"])
    # somebody in a suit came down to close it and did not get there
    A.corpse("prone_hazmat", -5.0, 1.75, 95, pool=.8), drag(-3.2, 2.0, "drag0", .6, 82), put("metal_toolbox", (-5.6, .5, 0, 30)), A.garment(1.6, 2.2, "gown"), papers(-1.0, 2.6, .004, 6, .5), A.shoe(.9, -1.3), flat(4.6, -1.6, .004, 2.2, 1.4, "puddle"), flat(-1.2, 1.6, .004, 1.8, 1.0, "puddle"), flat(4.4, 1.7, .004, 1.6, 1.1, "slimestain"), put("industrial_storage_cart", (6.9, 2.9, 0, 0), s=.9), put("medical_box", (6.9, 2.9, .84, 20)), K.beacon(S @ T((X - 3.5, -.02, 2.95)) @ RX(90), 16)


reg("l_waste", "废水灭活和设备层", room_waste,
    [((7.5, 3.9, 3.6), (-1.4, .8, -.6), 20), ((-7.5, 3.9, -3.5), (1.6, .8, .8), 20), ((-7.4, 3.3, 3.5), (1.0, .9, -.8), 20), ((7.3, 2.6, -2.2), (-1.4, 1.0, -.9), 20), ((-4.6, 2.2, 3.0), (-7.4, 1.2, .9), 24)],
    [[-7.4, -3.7, -4.95, 3.75], [-4.95, 1.55, 6.9, 3.0], [-4.95, -2.6, 7.2, -1.55], [-1.85, -1.55, 1.85, 1.55], [4.95, -1.55, 7.2, 3.0]],
    [("control", -6.2, -4, 0, 1.5), ("testroom", 3.5, 4, 180, 1.5)],
    [(6.9, 2.9, .9, "储物车上的药箱"), (-5.6, .5, .3, "工具箱旁"), (0, 3.2, .95, "控制台上")],
    [(-7.4, 1.2, "旁通阀：黄色的管子绕过两只罐，直接进河"), (3.4, 1.4, "二号罐：四吨，没有处理"), (-3.4, 1.4, "一号罐：处理完毕，九月二十七日 21:40"), (-7.9, 2.9, "排放记录：22:10，旁通阀打开，签名 A.V."), (-5.0, 1.75, "穿防护服的人，手伸向黄色的阀")],
    [(0, -1.9), (6.0, 1.0)], ["旁通阀手轮：中心 (-7.40,1.33,1.2)，面朝东，直径 .42", "阀灯 (-7.38,1.72,1.2)：红，关上以后变绿", "测试舱门的锁灯 (3.5,4)"], level=-3, weather=dict(dust=.1, grime=.35, fade=0, tune=TUNE), look=dict(target=.19, fog=.007, sat=1.05, warm=.95), py=PY)


# ================================================================= the test arena
def room_arena():
    zmats()
    X, H = 7.0, 6.4
    box(Matrix(), (-X, -X, -.3), (X, X, 0), MATS["zarena"])
    F = {s: I.wall_frame(s, -X, -X, X, X) for s in "NSWE"}

    def armour(G, gaps):
        """White impact panels in three rows with bolts, dark joints and a lit seam; gaps are (from, to, height0, height1)."""
        for a in range(8):
            for z0, z1 in ((0, .5), (.5, 2.5), (2.5, 4.5), (4.5, H)):
                p, q = a * 1.75, (a + 1) * 1.75
                if any(p < g[1] - .01 and q > g[0] + .01 and z0 < g[3] - .01 and z1 > g[2] + .01 for g in gaps):
                    continue
                box(G, (p + .012, -.05 if z0 else -.02, z0 + .012), (q - .012, .10, z1 - .012), MATS["zwhite" if z0 else "lgrey"], .02)
                if .4 < z0 < 4:
                    for u in (.12, 1.63):
                        for w in (.14, z1 - z0 - .14):
                            cylinder(G @ T((p + u, -.05, z0 + w)) @ RX(90), .030, .014, MATS["zsteel"], n=10)
        box(G, (0, .10, 0), (2 * X, .16, H), MATS["ldark"]) if not gaps else None
        for g in gaps:
            for a, b, lo, hi in ((0, g[0], 0, H), (g[1], 2 * X, 0, H), (g[0], g[1], 0, g[2]), (g[0], g[1], g[3], H)):
                if len(gaps) == 1 and b > a and hi > lo:
                    box(G, (a, .10, lo), (b, .16, hi), MATS["ldark"])
    armour(F["N"], [(10.5, 12.25, 0, 2.5)]), armour(F["W"], []), armour(F["E"], [])
    box(F["N"], (10.5, .0, 2.4), (12.25, .16, 2.5), MATS["ldark"]), L.portal(F["N"], 11.5 - .75 - .125 + 0, 1.5, 2.4, "doorshut", "SERVICE", "lred")
    for a, b in ((10.5, 10.62), (12.14, 12.25)):
        box(F["N"], (a, .02, 0), (b, .12, 2.4), MATS["ldark"])
    # south: the window with the observers' desk behind it, and the way to the rail
    G = F["S"]                                                                   # u runs east to west: u = 7 - x
    armour(G, [(1.75, 8.75, 0, 4.5), (10.5, 12.25, 0, 2.5)])
    for a, b, lo, hi in ((0, 1.75, 0, H), (8.75, 10.5, 0, H), (12.25, 14, 0, H), (1.75, 8.75, 4.5, H), (10.5, 12.25, 2.5, H)):
        box(G, (a, .10, lo), (b, .16, hi), MATS["ldark"])
    for k in range(4):
        box(G, (1.75 + k * 1.75 + .012, -.05, .5), (3.5 + k * 1.75 - .012, .10, 1.45), MATS["zwhite"], .02), box(G, (1.75 + k * 1.75 + .012, -.02, .012), (3.5 + k * 1.75 - .012, .10, .49), MATS["lgrey"], .02)
        mesh("window", [(1.80 + k * 1.75, .06, 1.62), (3.45 + k * 1.75, .06, 1.62), (3.45 + k * 1.75, .06, 4.34), (1.80 + k * 1.75, .06, 4.34)], [(0, 1, 2, 3)], G, MATS["zglass"])
    for k in range(5):
        box(G, (1.75 + k * 1.75 - .07, -.10, 1.45), (1.75 + k * 1.75 + .07, .20, 4.5), MATS["zdark"], .02)
    box(G, (1.7, -.12, 1.44), (8.8, .22, 1.60), MATS["zdark"], .02), box(G, (1.7, -.12, 4.36), (8.8, .22, 4.52), MATS["zdark"], .02), L.portal(G, 11.9 - .75, 1.5, 2.4, "doorshut", "RAIL", "lred"), box(G, (10.5, .02, 0), (11.15 - .02, .12, 2.5), MATS["ldark"])
    O = G @ T((0, 0, 1.0))                                                       # observation room, floor one metre up
    box(O, (1.6, .25, -.1), (8.9, 3.2, 0), MATS["lfloor2"]), box(O, (1.6, 3.2, 0), (8.9, 3.3, 3.4), MATS["lwhite"]), box(O, (1.5, .2, 0), (1.6, 3.3, 3.4), MATS["lwhite"]), box(O, (8.9, .2, 0), (9.0, 3.3, 3.4), MATS["lwhite"]), box(O, (1.6, .2, 3.4), (8.9, 3.3, 3.5), MATS["ldark"]), box(O, (2.0, .50, .72), (8.4, 1.05, .78), MATS["lwhite"], .01), box(O, (2.0, .95, 0), (8.4, 1.0, .72), MATS["lgrey"])
    for k in range(5):
        L.display(O @ T((2.7 + k * 1.25, .80, .78)) @ RZ(180), ("screen0", "screen1", "screen2")[k % 3], .60, .36, True, 5)
    for k in range(3):
        M_ = O @ T((3.0 + k * 1.9, 1.7, 0))
        lathe(M_, [(.24, 0), (.24, .02), (.03, .05), (.025, .50), (.17, .52), (.18, .56), (0, .59)], MATS["lseat"], 24)
    for k in range(2):
        L.rack(O @ T((2.4 + k * .9, 2.75, 0)), 2.1)
    lamp("AREA", O @ Vector((5.2, 1.7, 3.3)), 150, L.WHITE, 3, aim=O @ Vector((5.2, 1.2, 0)))
    # floor: range rings round the column pit, number marks, four nozzle pits
    for r in (3.0, 4.5, 6.0):
        ring(0, 0, r - .02, r + .02, .003, "zdark")
    ring(0, 0, 1.24, 1.62, .004, "zdark"), ring(0, 0, 1.30, 1.34, .006, "lred"), ring(0, 0, 1.52, 1.56, .006, "lred")
    for k in range(24):
        a = math.radians(k * 15)
        box(at(1.43 * math.cos(a), 1.43 * math.sin(a), .004, -k * 15), (-.05, -.03, 0), (.05, .03, .004), MATS["zyellow"])
    for r in (3, 4, 5, 6):
        letters(at(r + .16, .10, .004, 0) @ RX(-90), str(r), .26, "zdark", "black", .002)
    for x, z in ((-3.2, -3.2), (3.2, -3.2), (-3.2, 3.2), (3.2, 3.2)):
        sx, sz = math.copysign(1, x), math.copysign(1, z)
        ring(x, z, .62, .74, .004, "zblue"), ring(x, z, 0, .60, .003, "zdark"), ring(x, z, 1.46, 1.50, .004, "zcold")
        for k in range(7):
            box(at(x, z, .004, 45), (-.52 * math.sqrt(1 - ((k - 3) / 4) ** 2), -.012 + (k - 3) * .14, 0), (.52 * math.sqrt(1 - ((k - 3) / 4) ** 2), .012 + (k - 3) * .14, .014), MATS["zsteel"])
        # arm from the corner: insulated line, nozzle over the pit
        c = (sx * 6.55, sz * 6.55)
        cylinder(at(*c), .30, 4.4, MATS["zwhite"], .02, 28)
        for h in (.4, 1.8, 3.2):
            lathe(at(c[0], c[1], h), [(.30, 0), (.33, 0), (.33, .09), (.30, .09)], MATS["zblue"], 28)
        tube([V3(c[0], 4.4, c[1]), V3(c[0], 4.75, c[1]), V3(sx * 5.6, 4.95, sz * 5.6), V3(x + sx * .2, 4.95, z + sz * .2), V3(x, 4.7, z), V3(x, 4.35, z)], .12, MATS["zwhite"]), lathe(at(x, z, 3.95), [(.05, 0), (.26, -.05), (.28, .02), (.15, .30), (.13, .42), (0, .42)], MATS["zsteel"], 28), lathe(at(x, z, 4.02), [(.27, 0), (.285, .02), (.27, .04)], MATS["zcold"], 28), lamp("SPOT", V3(x, 3.9, z), 70, (.55, .82, 1), .1, aim=V3(x, 0, z), angle=52, blend=.5)
    # three cooling stations; the button caps are live
    for sd, u in (("N", 7), ("E", 7), ("W", 7)):
        B = F[sd] @ T((u, -.05, 0))
        box(B, (-.40, -.22, .55), (.40, 0, 1.75), MATS["zwhite"], .03), box(B, (-.34, -.235, .60), (.34, -.215, 1.30), MATS["zdark"], .01), cylinder(B @ T((0, -.23, 1.02)) @ RX(90), .15, .04, MATS["zyellow"], .008, 32), cylinder(B @ T((0, -.265, 1.02)) @ RX(90), .115, .012, MATS["zdark"], n=28), sheet(B @ T((0, -.235, 1.52)), "zp_cool", .52), box(B, (-.44, -.24, .50), (.44, -.02, .55), MATS["zcold"], .004), pipe_run([tuple((lambda p: (p.x, p.z, -p.y))(B @ Vector(c))) for c in ((.55, -.10, .05), (.55, -.10, 4.6))], .06, "zblue"), lamp("POINT", B @ Vector((0, -.5, 1.0)), 12, (.4, .75, 1), .08), lamp("SPOT", B @ Vector((0, -1.8, 4.2)), 90, L.WHITE, .08, aim=B @ Vector((0, 0, 1.1)), angle=40, blend=.6)
    # vital signs wall (frame only, the numbers are live), camera pods, burners on their ring under the roof
    V = F["W"] @ T((3.4, -.06, 3.45))
    box(V, (-1.35, -.10, -.95), (1.35, .02, .95), MATS["zdark"], .02), sheet(V @ T((0, -.105, 0)), "zp_vitals", 2.5, emit=1.6), lamp("AREA", V @ Vector((0, -.4, 0)), 24, L.TEAL, 1.6, aim=V @ Vector((0, -3, -2)))
    sheet(F["E"] @ T((3.4, -.055, 3.4)), "zp_arena", 2.4), letters(F["N"] @ T((3.4, -.06, 3.1)), "09", 1.5, "zdark", "black", .004)
    ring(0, 0, 2.2, 2.6, 5.35, "zdark"), lathe(at(0, 0, 5.36), [(2.2, 0), (2.6, 0), (2.6, .16), (2.2, .16)], MATS["zdark"], 56)
    for k in range(8):
        a = k * math.pi / 4 + .39
        q = (2.4 * math.cos(a), 2.4 * math.sin(a))
        lathe(at(q[0], q[1], 5.02), [(.05, 0), (.10, 0), (.08, .14), (.06, .34), (0, .34)], MATS["zorange"], 18), tube([V3(q[0], 5.5, q[1]), V3(q[0] * 1.3, 6.1, q[1] * 1.3)], .03, MATS["zorange"])
    for x, z in ((-6.6, -4.6), (6.6, 4.6)):
        cylinder(at(x, z, 5.1), .16, .2, MATS["zdark"], n=20), cylinder(at(x, z, 5.05), .11, .05, MATS["zglass"], n=20), box(at(x, z, 5.06), (-.02, -.02, 0), (.02, .02, .02), MATS["zwarn"])
    # roof: dark, with a ring of flood panels
    box(Matrix(), (-X, -X, H), (X, X, H + .1), MATS["ldark"])
    for k in range(12):
        a = k * math.pi / 6
        M = at(4.6 * math.cos(a), 4.6 * math.sin(a), H - .14, -k * 30)
        box(M, (-.35, -.75, 0), (.35, .75, .12), MATS["zwhite"], .01), box(M, (-.30, -.70, -.012), (.30, .70, .0), MATS["lcove"])
        if k % 2 == 0:
            lamp("AREA", V3(4.6 * math.cos(a), H - .25, 4.6 * math.sin(a)), 150, L.WHITE, 1.2, aim=V3(2.6 * math.cos(a), 0, 2.6 * math.sin(a)))
    lamp("AREA", V3(0, H - .3, 0), 170, L.WHITE, 2.4, aim=V3(0, 0, 0))
    # earlier tests: scorched floor, dented panels, claw furrows, a chain with nothing in it, one long smear someone tried to mop
    for x, z, r in ((-4.6, .3, 1.5), (1.9, 4.6, 1.1), (4.7, -1.8, 1.0)):
        flat(x, z, .005, r * 1.7, r * 1.3, "soot", 50 * x)
    for sd, u, h in (("N", 4.4, 1.3), ("E", 10.6, 1.9), ("W", 9.6, 1.1), ("N", 13.0, 2.9)):
        D = F[sd] @ T((u, -.055, h))
        for k in range(9):
            a = k * .7
            tube([D.translation, D @ Vector((.42 * math.cos(a) * (1 + .3 * (k % 2)), -.004, .42 * math.sin(a) * (1 + .3 * (k % 2))))], .006, MATS["zdark"])
        cylinder(D @ T((0, .004, 0)) @ RX(90), .13, .008, MATS["zscorch"], n=14)
    A.trace(-1.9, -4.6, "claws", 1.4, 30), A.trace(4.9, 3.2, "claws", 1.2, 110), drag(-2.2, 2.3, "drag0", .8, 52), A.mark(F["E"] @ T((11.6, -.06, 1.3)), "spatter1", 1.1), A.mark(F["W"] @ T((10.8, -.06, .95)), "hands", .8)
    for s in (-.25, .25):
        cylinder(F["W"] @ T((12.3 + s, -.06, 2.0)) @ RX(90), .07, .05, MATS["zsteel"], n=16), K.chain(F["W"] @ Vector((12.3 + s, -.12, 2.0)), F["W"] @ Vector((12.3 + s * 1.6, -.25, .35)), .06)
    A.casings(1.6, 2.6, 26, .9)
    papers(3.0, 6.2, .004, 5, .4), A.garment(-5.6, 4.4, "linen"), A.shoe(5.7, 1.0), K.beacon(F["S"] @ T((11.9, -.06, 2.9)) @ RX(90), 16), K.beacon(F["N"] @ T((11.4, -.06, 2.9)) @ RX(90), 16)


reg("testroom", "兵器测试舱（首领）", room_arena,
    [((6.2, 4.3, 5.4), (-1.6, .5, -1.4), 19), ((-6.2, 4.3, -5.4), (1.6, .5, 1.4), 19), ((5.5, 4.2, -6.2), (-1.4, .5, 1.5), 19), ((-5.4, 4.2, 6.2), (1.4, .5, -1.5), 19), ((1.75, 4.05, 7.9), (-.2, .3, -.6), 17)],
    [[-6.2, -6.2, 6.2, -1.7], [-6.2, 1.7, 6.2, 6.2], [-6.2, -1.7, -1.7, 1.7], [1.7, -1.7, 6.2, 1.7]],
    [("l_waste", 4.5, -7, 0, 1.5), ("l_rail", -4.9, 7, 180, 1.5)],
    [(4.6, 6.2, .1, "观察窗下（补给）"), (-6.2, 1.9, .1, "西墙脚"), (2.2, -6.3, .1, "北墙脚")],
    [(0, -6.7, "冷却按钮（北），一直能用"), (6.7, 0, "冷却按钮（东）"), (-6.7, 0, "冷却按钮（西）"), (-3.2, -3.2, "喷口一"), (3.2, -3.2, "喷口二"), (-3.2, 3.2, "喷口三"), (3.2, 3.2, "喷口四"), (1.75, 6.9, "观察窗，杰森在里面的控制台边"), (-6.9, 3.6, "墙上的显示屏：对象 09"), (3.6, -6.9, "墙上的编号：09")],
    [], ["隔离柱：中心 (0,0)，直径 2.4，升起高 3.4，地上的圈已经画好", "三个按钮帽：北 (0,1.02,-6.66)、东 (6.66,1.02,0)、西 (-6.66,1.02,0)，直径 .22，蓝光，坏了变黑", "四个喷口的冷气：从 (±3.2,3.95,±3.2) 向下", "显示屏数字 (-6.85,3.45,3.6)，2.5×1.7", "两扇门的灯圈：战斗时红，打完变绿"], level=-3, weather=dict(dust=.05, grime=.25, fade=0, tune=TUNE), look=dict(target=.21, fog=.006, sat=1.0, warm=.95), py=PY)


# ================================================================= the evacuation station
def beam_device(M):
    """The disposal beam on its flat car, pointing along local +x: stage scenery, three rings round a long barrel."""
    box(M, (-1.7, -.85, .10), (1.5, .85, .34), MATS["zyellow"], .03), box(M, (-1.7, -.88, .30), (1.5, .88, .38), MATS["zdark"], .01)
    for x in (-1.1, .9):
        for s in (-.55, .55):
            cylinder(M @ T((x, s - .05, .02)) @ RX(-90), .20, .10, MATS["zsteel"], n=28)
    for x in (-.7, .6):
        box(M, (x - .14, -.42, .38), (x + .14, .42, .92), MATS["zwhite"], .03)
    B = M @ T((-1.4, 0, 1.18)) @ RY(90)
    lathe(B, [(0, 0), (.44, 0), (.50, .08), (.50, .95), (.40, 1.10), (.30, 1.16), (.30, 2.30), (.24, 2.36), (.24, 2.80), (.33, 2.90), (.33, 3.05), (.17, 3.05), (.13, 2.86), (0, 2.86)], MATS["zwhite"], 40)
    for h, m in ((1.35, "zcyan"), (1.70, "zcyan"), (2.05, "zcyan"), (2.98, "zamb")):
        lathe(B, [(.31, h - .06), (.40, h - .06), (.40, h + .06), (.31, h + .06)], MATS["zdark"], 40), lathe(B, [(.395, h - .015), (.41, h - .015), (.41, h + .015), (.395, h + .015)], MATS[m], 40)
    for k in range(5):
        a = -.9 + k * .45
        tube([B @ Vector((.45 * math.cos(a), .45 * math.sin(a), .1)), B @ Vector((.62 * math.cos(a), .62 * math.sin(a), -.25)), M @ Vector((-1.6, .5 * math.sin(a), .4))], .035, MATS["lrubber" if k % 2 else "zorange"])
    C = M @ T((-1.15, -1.25, 0))                                                 # firing desk on the south side
    box(C, (-.45, -.25, 0), (.45, .25, .92), MATS["zdark"], .02), mesh("top", [(-.45, -.28, .92), (.45, -.28, .92), (.45, .25, 1.10), (-.45, .25, 1.10)], [(0, 1, 2, 3)], C, MATS["zwhite"]), cylinder(C @ T((0, -.05, .99)) @ RX(18), .10, .03, MATS["zyellow"], n=28), cylinder(C @ T((0, -.052, 1.02)) @ RX(18), .07, .02, MATS["zwarn"], n=24), L.display(C @ T((0, .15, 1.0)), "screen1", .5, .3, True, 6, L.AMBER)


def capacitor(M, k):
    """Tall charge cabinet with a glass front; the glow column and lever are live."""
    box(M, (-.55, -.42, 0), (.55, .42, .14), MATS["zdark"], .02), box(M, (-.52, -.38, .14), (.52, .40, 2.35), MATS["zwhite"], .03), box(M, (-.40, -.40, .95), (.40, -.36, 2.15), MATS["zdark"], .01)
    for i in range(3):
        cylinder(M @ T((-.24 + i * .24, -.36, 1.02)), .075, 1.05, MATS["zorange"], n=20)
        for h in (1.15, 1.45, 1.75, 2.0):
            lathe(M @ T((-.24 + i * .24, -.36, h)), [(.075, -.02), (.095, -.02), (.095, .02), (.075, .02)], MATS["porcelain"], 20)
    kit.mesh("pane", [(-.38, -.47, .97), (.38, -.47, .97), (.38, -.47, 2.13), (-.38, -.47, 2.13)], [(0, 1, 2, 3)], M, MATS["zglass"])
    box(M, (-.05, -.43, .45), (.05, -.38, .80), MATS["zdark"], .008), sheet(M @ T((0, -.405, .30)), "zp_cap", .46), letters(M @ T((0, -.40, 2.19)), "ABC"[k], .12, "zdark", "black", .003)
    for s in (-.3, .3):
        tube([M @ Vector((s, .1, 2.35)), M @ Vector((s, .1, 2.9)), M @ Vector((s, .45, 3.3))], .045, MATS["zorange"])
    lamp("POINT", M @ Vector((0, -.8, 1.5)), 14, (.45, .8, 1), .1)


def room_rail():
    zmats()
    X, Z, H, D = 11.0, 4.0, 6.4, -.18
    for a, b in ((-Z, -.95), (.95, Z)):                                          # two platforms and the slot between
        box(Matrix(), (-X, -b, -.4), (X, -a, 0), MATS["zplat"])
    box(Matrix(), (-X, -.95, -.5), (X, .95, D), MATS["zdark"])
    for s in (-1, 1):
        box(Matrix(), (-X, s * .55 - .04, D), (X, s * .55 + .04, D + .09), MATS["zsteel"], .008), box(Matrix(), (-X, min(s * .95, s * 1.0), -.02), (X, max(s * .95, s * 1.0), .012), MATS["zsteel"]), stripes(-X, 1.0 if s > 0 else -1.28, X, 1.28 if s > 0 else -1.0)
        for k in range(14):                                                      # marker lamps (glow is live)
            cylinder(at(-X + .9 + k * 1.58, s * 1.40), .07, .012, MATS["zdark"], n=18), cylinder(at(-X + .9 + k * 1.58, s * 1.40, .010), .045, .008, MATS["zamb"], n=16)
    for k in range(27):
        box(at(-X + .4 + k * .82, 0, D), (-.10, -.80, 0), (.10, .80, .03), MATS["concgrey"], .005)
    for x in (-4.0, 4.6):                                                        # flat plates to cross on
        box(at(x, 0), (-.80, -.95, -.05), (.80, .95, .0), MATS["zsteel"], .006), stripes(x - .8, -.95, x - .68, .95, .004, .2), stripes(x + .68, -.95, x + .8, .95, .004, .2)
    F = {s: I.wall_frame(s, -X, -Z, X, Z) for s in "NSWE"}
    # shuttered concrete below, steel ribs above, cold strips between
    def conc(G, a, b, z0, z1):
        n, m = max(1, round((b - a) / 1.5)), max(1, round((z1 - z0) / 1.5))
        p, q = (b - a) / n, (z1 - z0) / m
        box(G, (a, .05, z0), (b, .3, z1), MATS["black"])
        for i in range(n):
            for j in range(m):
                box(G, (a + i * p + .005, 0, z0 + j * q + .005), (a + (i + 1) * p - .005, .1, z0 + (j + 1) * q - .005), MATS["concgrey"], .008)
                for u in (.2, .8):
                    cylinder(G @ T((a + (i + u) * p, -.002, z0 + (j + .5) * q)) @ RX(90), .025, .006, MATS["hole"], n=10)
    def side(G, gaps):
        x = 0
        for a, b, h in gaps + [(22, 22, 0)]:
            if a > x:
                conc(G, x, a, 0, H)
            if b > a:
                conc(G, a, b, h, H)
            x = b
        for k in range(8):
            u = .35 + k * 3.04
            if not any(a - .3 < u < b + .3 for a, b, h in gaps):
                box(G, (u - .14, -.30, 0), (u + .14, 0, H), MATS["zwhite"], .02), box(G, (u - .03, -.31, .4), (u + .03, -.295, H - 1.0), MATS["zcyan"])
        box(G, (0, -.10, 3.55), (22, 0, 3.75), MATS["zdark"], .01)
        for k in range(7):
            box(G, (.8 + k * 3.04, -.13, 3.60), (2.9 + k * 3.04, -.09, 3.70), MATS["lcove" if k % 3 != 2 else "tubeoff"])
            if k % 3 != 2:
                lamp("AREA", G @ Vector((1.85 + k * 3.04, -.22, 3.6)), 62, L.WHITE, 1.4, aim=G @ Vector((1.85 + k * 3.04, -2.0, 0)))
    side(F["N"], [(1.35, 2.85, 2.4), (15.6, 18.6, 2.9)]), side(F["S"], [])
    L.portal(F["N"], 1.35, 1.5, 2.4, "doorshut", "TEST CELL", "lred")
    # west: the wall behind the device; east: the blast gate's frame and the tunnel (gate and cars are live)
    conc(F["W"], 0, 8, 0, H)
    for a, b, lo, hi in ((0, 2.2, 0, H), (5.8, 8, 0, H), (2.2, 5.8, 3.5, H)):
        conc(F["E"], a, b, lo, hi)
    box(F["E"], (2.0, -.30, 0), (2.3, .3, 3.7), MATS["zyellow"], .02), box(F["E"], (5.7, -.30, 0), (6.0, .3, 3.7), MATS["zyellow"], .02), box(F["E"], (2.0, -.30, 3.45), (6.0, .3, 3.9), MATS["zyellow"], .02), letters(F["E"] @ T((4, -.31, 3.68)), "BLAST GATE", .26, "zdark", "black", .004)
    for a in (2.0, 5.7):
        for k in range(6):
            box(F["E"], (a, -.306, .15 + k * .56), (a + .3, -.299, .40 + k * .56), MATS["zdark"])
    U = F["E"] @ T((4, .3, 0))
    for k in range(7):                                                           # tunnel rings going away
        y = k * 2.4
        for a, b, lo, hi in ((-1.9, -1.7, D, 3.4), (1.7, 1.9, D, 3.4), (-1.9, 1.9, 3.3, 3.5)):
            box(U, (a, y, lo), (b, y + 2.38, hi), MATS["concgrey"], .01)
        box(U, (-1.72, y + 1.0, 2.6), (-1.66, y + 1.6, 2.7), MATS["zamb" if k % 2 else "lcove"]), lamp("POINT", U @ Vector((-1.4, y + 1.3, 2.6)), 16, L.AMBER if k % 2 else L.WHITE, .1)
    box(U, (-1.9, 0, -.5), (1.9, 17, D), MATS["zdark"]), box(U, (-1.9, 17, -.5), (1.9, 17.1, 3.5), MATS["black"])
    for s in (-1, 1):
        box(U, (s * .55 - .04, 0, D), (s * .55 + .04, 17, D + .09), MATS["zsteel"])
    beam_device(at(-9.0, 0, D)), sheet(F["W"] @ T((4, 0, 3.0)), "zp_beam", 2.6), spot((-7.0, 5.6, 2.2), (-9.2, .9, 0), 260, L.WHITE, .1, 60)
    for (x, z, a), k in (((-1.2, -3.45, 0), 0), ((3.0, 3.45, 180), 1), ((9.9, 3.0, -90), 2)):
        capacitor(at(x, z, 0, a), k)
    for a, b in (((-1.2, -3.7), (-9.8, -3.7)), ((3.0, 3.7), (-9.8, 3.7))):       # charge lines back to the device
        pipe([(a[0], 3.3, a[1]), (b[0], 3.3, b[1])], .07, "zorange")
    pipe([(-9.8, 3.3, -3.7), (-9.8, 3.3, 3.7)], .07, "zorange"), pipe([(-9.9, 3.3, 0), (-9.9, .6, 0)], .09, "zorange")
    # freight shed in the north wall: door is live, people waited in here
    G = F["N"] @ T((17.1, 0, 0))
    box(G, (-1.5, 3.4, 0), (1.5, 3.5, 2.9), MATS["lgrey"]), box(G, (-1.55, 0, 0), (-1.5, 3.5, 2.9), MATS["lgrey"]), box(G, (1.5, 0, 0), (1.55, 3.5, 2.9), MATS["lgrey"]), box(G, (-1.5, 0, 2.9), (1.5, 3.5, 2.95), MATS["ldark"]), box(G, (-1.5, 0, -.1), (1.5, 3.5, .001), MATS["zplat"])
    for s in (-1.62, 1.5):
        box(G, (s, -.10, 0), (s + .12, .05, 3.0), MATS["zyellow"], .01)
    box(G, (-1.62, -.34, 2.86), (1.62, .02, 3.30), MATS["zwhite"], .02), sheet(G @ T((0, -.345, 3.08)), "zp_shed", 1.0)
    p = lambda u, y: (lambda q: (q.x, -q.y))(G @ Vector((u, y, 0)))
    for u, y, n in ((-.9, 2.8, "wooden_crate_01"), (.95, 2.9, "wooden_crate_02"), (1.0, 2.0, "plastic_crate_01")):
        q = p(u, y)
        put(n, (q[0], q[1], 0, 20 * u))
    for u, y, m in ((-.6, 1.7, "mblanket"), (.2, 2.3, "clothB"), (.1, 1.2, "linen")):
        q = p(u, y)
        A.garment(q[0], q[1], m if m in MATS else "linen", y=.01, s=1.1)
    lamp("POINT", G @ Vector((0, 1.6, 2.5)), 46, L.WARM, .15), box(G, (-.3, 1.5, 2.82), (.3, 1.6, 2.88), MATS["mbulb"])
    for k in range(12):                                                          # twelve blue bands, cut through
        q = p(rnd.uniform(-.9, .9), rnd.uniform(-1.0, .8))
        ring(q[0], q[1], .028, .040, .006, "wbB", rnd.uniform(0, 90), rnd.uniform(230, 330))
    # overhead: crane rails and trolley (hook and car are live), the shaft he comes down, ribs
    box(Matrix(), (-X, -Z, H), (X, Z, H + .1), MATS["zdark"])
    for z in (-2.6, 2.6):
        box(Matrix(), (-X, -z - .10, H - .62), (X, -z + .10, H - .36), MATS["zyellow"], .015)
    box(at(6.4, 0, H - .98), (-.30, -2.8, 0), (.30, 2.8, .36), MATS["zyellow"], .02), box(at(6.4, 0, H - 1.25), (-.42, -.35, 0), (.42, .35, .34), MATS["zdark"], .02), cylinder(at(6.4, 0, H - 1.22) @ RY(90) @ T((0, 0, -.2)), .16, .4, MATS["zsteel"], n=24), letters(at(6.09, 0, H - .80, -90), "5 t", .24, "zdark", "black", .004)
    for k in range(8):
        box(at(-X + .35 + k * 3.04, 0, H - .30), (-.12, -Z, 0), (.12, Z, .30), MATS["zwhite"], .02)
    box(at(1.6, 0, H - .02), (-1.1, -1.1, 0), (1.1, 1.1, .06), MATS["black"])
    for s in (-1, 1):
        box(at(1.6, s * 1.15, H - .30), (-1.2, -.06, 0), (1.2, .06, .3), MATS["zyellow"], .01), box(at(1.6 + s * 1.15, 0, H - .30), (-.06, -1.2, 0), (.06, 1.2, .3), MATS["zyellow"], .01)
    lamp("SPOT", V3(1.6, H - .2, 0), 260, (.6, .78, 1), .25, aim=V3(1.6, 0, 0), angle=46, blend=.7), A.shaft((1.6, H, 0), (1.6, 0, 0), .8, 1.5, (.6, .78, 1), .035), A.trace(1.7, -2.0, "claws", 1.1, 20)
    for x in (-6.5, -2.2, 6.4, 9.2):
        lamp("AREA", V3(x, H - .4, 0), 95, L.WHITE, 1.6, aim=V3(x, 0, 0)), box(at(x, 0, H - .06), (-.6, -.25, -.04), (.6, .25, 0), MATS["lcove"])
    # platforms: signs, benches, what the staff left when the list was read out
    sheet(F["S"] @ T((13.7, 0, 2.75)), "zp_way", 4.2), sheet(F["S"] @ T((9.75, 0, 1.6)), "zp_list", .62, 1), quad(F["N"] @ T((12.6, -.004, 2.5)), 2.6, 1.3, "screen2"), box(F["N"], (11.25, -.03, 1.80), (13.95, .0, 3.2), MATS["zdark"], .01)
    for x, z in ((-4.8, 3.35), (6.6, 3.35)):                                      # low freight pallets and bench: cover to run round
        L.sofa(at(x, z, 0, 180), 1.9)
    for x, z, a in ((-1.6, 2.1, 20), (-2.1, 2.9, 80), (5.4, 2.4, 10), (-6.6, -2.6, 50), (8.3, -2.9, 5)):
        A.luggage(x, z, a)
    for x, z, n, a in ((-7.6, 3.3, "wooden_crate_01", 8), (3.6, -3.3, "plastic_crate_01", 20), (9.9, -3.3, "wooden_crate_02", 5)):
        put(n, (x, z, 0, a))
    A.corpse("sit_medic", -3.0, -3.55, 0, pool=.6), A.corpse("prone_hazmat", 7.3, 2.0, 110, pool=.9), drag(-5.6, -1.9, "drag0", .7, 85), papers(-1.4, 2.6, .004, 14, 1.2), papers(4.2, -2.4, .004, 8, .8), A.shoe(-3.1, 2.0), A.garment(1.0, 2.6, "gown"), A.garment(-7.0, 1.9, "linen"), flat(8.6, -1.9, .004, 1.8, 1.0, "puddle"), flat(-6.0, 2.6, .004, 1.6, .9, "puddle"), flat(6.8, 0, D + .10, 1.2, .8, "soot")
    K.beacon(F["E"] @ T((1.7, -.02, 3.2)) @ RX(90), 26), K.beacon(F["E"] @ T((6.3, -.02, 3.2)) @ RX(90), 26)


reg("l_rail", "撤离轨道站台（首领）", room_rail,
    [((-10.6, 2.7, .75), (-3.6, 1.0, -.05), 21), ((-3.8, 3.3, 3.75), (1.6, .7, -1.8), 18), ((4.6, 3.3, -3.75), (-1.8, .7, 1.6), 18), ((-2.6, .42, .55), (6.6, 1.35, -.10), 24), ((2.8, 3.2, 3.7), (7.6, .9, -2.4), 20), ((-6.0, 5.1, -3.6), (-8.4, .4, 1.6), 20), ((10.5, 3.6, -3.6), (3.4, .5, 1.4), 20)],
    [[-7.2, -3.0, 10.6, -.95], [-10.6, 1.0, 9.2, 3.0], [-7.2, -.95, 10.6, 1.0], [-10.6, -3.6, -7.2, -1.1]],
    [("testroom", -8.9, -4, 0, 1.5)],
    [(-7.6, 3.1, .6, "西南的箱子上"), (3.6, -3.1, .5, "北墙的箱子上"), (9.9, -3.1, .6, "东北角木箱上"), (-4.8, 3.1, .5, "长椅上"), (6.6, 3.1, .5, "东面长椅上"), (-1.2, -2.7, .1, "电容柜脚边")],
    [(-1.2, -3.2, "电容柜 A（北）"), (3.0, 3.2, "电容柜 B（南）"), (9.7, 3.0, "电容柜 C（东）"), (-10.1, 1.25, "束流台和发射台，射线沿轨道打到东端"), (6.1, -3.6, "货棚：毯子，十二条剪断的蓝腕带"), (1.25, 4, "撤离名单，最后一行：凯恩，不回收"), (1.6, 0, "头顶的井道"), (11, 0, "防爆闸"), (-3.0, -3.3, "没有等到车的研究员")],
    [], ["轨道槽 z -.95…+.95，槽底高 -.18，沿 x；射线从 (-7.35,1.0,0) 到 (11,1.0,0)", "束流台炮口的光 (-7.35,1.0,0) 和三只环的光", "三只电容柜的手柄（柜前 .43，高 .45–.80）和铜柱发光（高 1.02–2.07）", "两排地灯：z=±1.40，x 从 -10.1 起每 1.58 一盏，共 14 盏", "吊机的钩和空车厢：小车在 (6.4,5.2,0)", "防爆闸：(11,0)，宽 3.4 高 3.45", "轨道车两节：从东面隧道进来", "货棚卷门：(6.1,-4)，宽 3.0 高 2.86"],
    floory=lambda x, z: -.18 if abs(z) < .95 and abs(x + 4.0) > .8 and abs(x - 4.6) > .8 else 0,
    js="Math.abs(z)<.95&&Math.abs(x+4)>.8&&Math.abs(x-4.6)>.8?-.18:0", level=-3, weather=dict(dust=.15, grime=.4, fade=0, tune=TUNE), look=dict(target=.18, fog=.012, sat=1.02, warm=.95), py=PY)
