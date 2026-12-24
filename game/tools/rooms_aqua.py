"""The aquarium in the old waterworks, part one: central hall (the engine house), ticket and night office, gift shop, glass tunnel, life support.
Plan: design/黑水市/水族馆平面.png. One coordinate system for the whole building: x east, z south, the hall is 0..16 by 0..12."""
import math
import random

import bpy

import aftermath as A
import interiors as I
import kit
import labkit as LK
import rooms_mall as R1
import sets as K
from interiors import RX, RY, at, flat, lathe, papers, pipe_run, put, quad, tube, wire
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd
from mathutils import Matrix, Vector
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from rooms_mall import V3, bear, chairs, cot, counter, crate, d_glass, d_steel, fill, hole, letters, neon, reg, rope, sheet, shelf, shell, table
from rooms_mall2 import COLD, MOON, WARM, desk_lamp, dial, glow, lockers, monitor, spot, tubes
from rooms_mall3 import drag, sole

PY = "rooms_aqua.py"
TEAL = (.18, .85, .80)
R1.PRINTS.update({
    "qa_donor": (1000, 700, "#3a2a14", [("一九九一年赠予黑水市全体市民", "serif", 40, "#e8c986", .5, .10), ("克洛诺斯制药", "serif", 92, "#f6dfa4", .5, .27), ("市政第三取水口", "serif", 44, "#d9b978", .5, .45), ("开埠拱廊公司     轮渡码头工会\n哈斯克尔家族     港湾广播\n中城扶轮社     一九九〇届毕业生", "serif", 32, "#c9a968", .5, .68), ("水把我们每个人连在一起", "ital", 38, "#e8c986", .5, .90)], [("frame", .03, "#b98d3c")]),
    "qa_map": (900, 640, "#0f3a44", [("您在这里", "bold", 40, "#ffd75a", .5, .60), ("江厅", "black", 58, "#e8e2cf", .5, .14), ("← 值班室  纪念品", "bold", 40, "#e8e2cf", .26, .36), ("触摸池 →", "bold", 40, "#e8e2cf", .76, .36), ("海底隧道 ↓", "bold", 40, "#e8e2cf", .5, .84)], [("frame", .03, "#e8e2cf")]),
    "qa_gustav": (640, 900, "#12414c", [("认识古斯塔夫", "black", 84, "#f2e6c4", .5, .12), ("我们的江鲟\n十九岁  四点二米\n他很懒。", "round", 46, "#f2e6c4", .5, .80)], [("fish", .5, .45, .36), ("frame", .02, "#f2e6c4")]),
    "qa_touch": (900, 420, "#d9cfb4", [("两根手指，轻轻地", "round", 84, "#1b5a63", .5, .30), ("请先洗手。我们每天早上换水。", "bold", 32, "#1b5a63", .5, .66)], [("waves", .80, "#5aa0a4")]),
    "qa_drain": (560, 760, "#efe9d6", [("排水次序", "black", 72, "#7a1d14", .5, .11), ("水位低的先开。\n自己去读水位尺。", "bold", 34, "#222", .5, .28), ("触摸池   ____ 米\n\n隧道   ____ 米\n\n兽医室地沟   ____ 米", "mono", 34, "#222", .5, .55), ("顺序错了\n水会全涌回来", "ital", 44, "#8a2016", .5, .84)], []),
    "qa_tickets": (820, 300, "#0f3a44", [("售票", "black", 120, "#ffd75a", .5, .34), ("成人 6.00   儿童 3.50   看古斯塔夫免费", "bold", 32, "#e8e2cf", .5, .76)], []),
    "qa_closed": (520, 360, "#efe9d6", [("停展", "black", 110, "#7a1d14", .5, .32), ("水质原因", "ital", 52, "#222", .5, .68)], []),
    "qa_keep": (560, 420, "#caa21c", [("禁止入内", "black", 90, "#141210", .5, .30), ("清池时高压电", "bold", 46, "#141210", .5, .68)], [("frame", .03, "#141210")]),
    "qa_plaque": (900, 260, "#2a2116", [("古斯塔夫，别怕。", "serif", 62, "#d9b978", .5, .5)], [("frame", .06, "#8a6a30")]),
    "qa_reply": (420, 560, "#efe9d6", [("市卫生局", "bold", 28, "#1b3f63", .5, .10), ("萨拉斯医生：\n\n来信收悉，谢谢。\n没有人生病。\n\n此致", "serif", 34, "#222", .5, .45), ("已回复", "black", 70, "#a02018", .5, .84)], []),
    "qa_sluice1": (420, 180, "#e2dcc8", [("一  触摸池", "bold", 48, "#141210", .5, .5)], [("frame", .06, "#141210")]), "qa_sluice2": (420, 180, "#e2dcc8", [("二  兽医室地沟", "bold", 48, "#141210", .5, .5)], [("frame", .06, "#141210")]), "qa_sluice3": (420, 180, "#e2dcc8", [("三  隧道", "bold", 48, "#141210", .5, .5)], [("frame", .06, "#141210")]),
    "qa_banner": (1500, 420, "#0f3a44", [("每条鱼都有名字", "round", 130, "#f2e6c4", .5, .42), ("黑水市立水族馆  一九九一年开馆", "bold", 42, "#8fc9c4", .5, .80)], []),
})
_make = R1.make_print


def make_print(name, out):
    """Adds a fish drawing to the kinds the mall's prints know."""
    if any(e[0] == "fish" for e in R1.PRINTS[name][4]):
        w, h, bg, txt, ex = R1.PRINTS[name]
        R1.PRINTS[name] = (w, h, bg, txt, [e for e in ex if e[0] != "fish"])
        _make(name, out)
        R1.PRINTS[name] = (w, h, bg, txt, ex)
        im = Image.open(out / f"{name}.jpg").convert("RGB")
        sturgeon_ink(ImageDraw.Draw(im), w * .5, h * .45, w * .40)
        im.save(out / f"{name}.jpg", quality=90)
    else:
        _make(name, out)


R1.make_print = make_print


def sturgeon_ink(d, x, y, s, c=(232, 222, 190), dark=(24, 60, 66)):
    """Side view of a sturgeon, nose to the left, s = half its length."""
    up = [(-1, .03), (-.86, -.05), (-.7, -.13), (-.4, -.19), (0, -.18), (.35, -.13), (.50, -.11), (.60, -.24), (.68, -.10), (.80, -.07), (1.0, -.34), (.93, -.05)]
    dn = [(.98, .12), (.80, .05), (.62, .07), (.52, .17), (.46, .10), (.0, .15), (-.35, .16), (-.48, .27), (-.54, .15), (-.76, .10)]
    d.polygon([(x + a * s, y + b * s) for a, b in up + dn], fill=c)
    for i in range(11):
        a = -.60 + i * .115
        b = -.165 - .02 * math.cos((a + .2) * 2)
        d.polygon([(x + (a - .04) * s, y + (b + .035) * s), (x + a * s, y + (b - .02) * s), (x + (a + .05) * s, y + (b + .035) * s)], fill=dark), d.polygon([(x + (a - .03) * s, y - .005 * s), (x + a * s, y - .035 * s), (x + (a + .03) * s, y - .005 * s), (x + a * s, y + .02 * s)], fill=dark)
    d.ellipse([x - .80 * s, y - .035 * s, x - .765 * s, y], fill=dark)
    for i in range(3):
        d.line([x + (-.90 + i * .03) * s, y + .05 * s, x + (-.92 + i * .03) * s, y + .13 * s], fill=c, width=3)


def art():
    """Painted pictures of the aquarium: deep water behind the glass, the intake curve, the mural, the hospital in the fog."""
    P = I.PRINTS
    r = random.Random(3)
    if not (P / "qa_deep.jpg").exists():
        W, H = 1800, 700
        im = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(im)
        for y in range(H):
            t = y / H
            d.line([0, y, W, y], fill=(int(8 + 20 * (1 - t) ** 2), int(26 + 128 * (1 - t) ** 1.7), int(34 + 118 * (1 - t) ** 1.7)))
        s = Image.new("RGB", (W, H))
        e = ImageDraw.Draw(s)
        for _ in range(26):
            x, w = r.uniform(-100, W), r.uniform(14, 70)
            e.polygon([(x, 0), (x + w, 0), (x + w * 2.4 + 130, H), (x + 100, H)], fill=(8, r.randrange(16, 40), r.randrange(18, 42)))
        im = ImageChops.add(im, s.filter(ImageFilter.GaussianBlur(14)))
        d = ImageDraw.Draw(im)
        for depth, c in ((.62, (9, 46, 52)), (.76, (6, 30, 36)), (.88, (4, 17, 21))):
            pts, x = [(0, H)], 0
            while x < W:
                pts.append((x, H * depth + r.uniform(-60, 50))), pts.append((x + 40, H * depth + r.uniform(-20, 60)))
                x += r.uniform(60, 180)
            d.polygon(pts + [(W, H * depth), (W, H)], fill=c)
            for _ in range(16):
                x, h = r.uniform(0, W), r.uniform(120, 380) * depth
                q = [(x + 12 * math.sin(i * .8 + x), H * depth + 40 - h * i / 12) for i in range(13)]
                d.line(q, fill=c, width=int(9 * depth), joint="curve")
                for a, b in q[2::2]:
                    d.ellipse([a, b - 5, a + 26, b + 5], fill=c)
        im.filter(ImageFilter.GaussianBlur(2.2)).save(P / "qa_deep.jpg", quality=90)
    if not (P / "qa_curve.jpg").exists():
        W, H = 1500, 620
        im = Image.new("RGB", (W, H), "#e9e2c8")
        d = ImageDraw.Draw(im)
        f = R1._ft
        for x in range(90, W, 28):
            d.line([x, 70, x, H - 90], fill="#b9cbb0", width=1)
        for y in range(70, H - 89, 22):
            d.line([90, y, W, y], fill="#b9cbb0", width=1)
        X = lambda h: 90 + (h - 18) * 1380 / 16.0                                # 18:00 on the 27th to 10:00 on the 28th
        for h in range(18, 35, 2):
            d.line([X(h), 70, X(h), H - 90], fill="#8fa886", width=3), d.text((X(h), H - 62), f"{h % 24:02}:00", font=f("mono", 28), fill="#333", anchor="mm")
        d.text((X(20), H - 24), "SEPT 27", font=f("bold", 30), fill="#333", anchor="mm"), d.text((X(29), H - 24), "SEPT 28", font=f("bold", 30), fill="#333", anchor="mm"), d.text((100, 34), "RAW WATER INTAKE  -  FOREIGN LOAD", font=f("bold", 34), fill="#1b3f63", anchor="lm")
        y = lambda h: 500 - (0 if h < 22.17 else 360 * math.exp(-((h - 22.17) / 1.6)) if h < 22.83 else 238 * math.exp(-(h - 22.83) / 6) + 150 * math.exp(-((h - 24.6) / 1.2) ** 2) + 90)
        pts = [(X(18 + i * .04), y(18 + i * .04) + r.uniform(-5, 5)) for i in range(400)]
        d.line(pts, fill="#a01a14", width=5)
        d.ellipse([X(22.17) - 34, 106, X(22.17) + 34, 174], outline="#1b3f9a", width=6), d.text((X(22.17) - 50, 112), "22:10", font=f("ital", 52), fill="#1b3f9a", anchor="rm")
        im.save(P / "qa_curve.jpg", quality=92)
    if not (P / "qa_mural.jpg").exists():
        W, H = 2000, 620
        im = Image.new("RGB", (W, H), "#2c7f86")
        d = ImageDraw.Draw(im)
        for j in range(6):
            pts = [(x, 70 + j * 95 + 26 * math.sin(x / 120 + j * 1.4)) for x in range(0, W + 40, 40)]
            d.polygon(pts + [(W, H), (0, H)], fill=("#2f8c90", "#27777f", "#20666f", "#1a5660", "#154852", "#113c45")[j])
        sturgeon_ink(d, 720, 250, 420), sturgeon_ink(d, 1560, 420, 250, (214, 170, 96), (110, 60, 30))
        for x, y, s, c in ((1300, 150, 60, "#d9683c"), (1420, 210, 44, "#e8b04a"), (180, 420, 56, "#d9683c"), (330, 480, 40, "#e8d9a0")):
            d.ellipse([x - s, y - s * .55, x + s, y + s * .55], fill=c), d.polygon([(x + s * .8, y), (x + s * 1.6, y - s * .5), (x + s * 1.6, y + s * .5)], fill=c), d.ellipse([x - s * .6, y - s * .2, x - s * .42, y - s * .02], fill="#111")
        x, y = 1130, 440
        d.ellipse([x - 80, y - 110, x + 80, y + 40], fill="#b0506a")
        for k in range(8):
            a = -70 + k * 20
            d.line([(x + a, y), (x + a * 1.5 + 14 * math.sin(k), y + 70), (x + a * 1.9, y + 130 + 12 * (k % 2))], fill="#b0506a", width=20, joint="curve")
        for a in (-28, 28):
            d.ellipse([x + a - 15, y - 60, x + a + 15, y - 30], fill="#f4ead0"), d.ellipse([x + a - 6, y - 50, x + a + 6, y - 38], fill="#111")
        for _ in range(60):
            x, y, s = r.uniform(0, W), r.uniform(0, H), r.uniform(3, 11)
            d.ellipse([x - s, y - s, x + s, y + s], outline="#9fd4cf", width=2)
        im.save(P / "qa_mural.jpg", quality=90)
    if not (P / "qa_fog.jpg").exists():
        W, H = 2600, 900
        im = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(im)
        for y in range(H):
            t = y / H
            d.line([0, y, W, y], fill=(int(30 + 34 * t), int(38 + 38 * t), int(50 + 38 * t)))
        for lay, (c, lo, hi) in enumerate((((50, 60, 72), 260, 480), ((40, 49, 60), 330, 560))):
            u = -30
            while u < W:
                w, y = r.randrange(90, 260), r.randrange(lo, hi)
                d.rectangle([u, y, u + w, H], fill=c)
                for a in range(u + 14, u + w - 12, 30):
                    for b in range(y + 20, min(H, y + 330), 38):
                        if r.random() < .12:
                            d.rectangle([a, b, a + 12, b + 18], fill=(110, 104, 88))
                u += w + r.randrange(0, 60)
        g = Image.new("RGB", (W, H))
        e = ImageDraw.Draw(g)
        x, y = 1000, 270
        d.rectangle([x - 330, y + 40, x + 520, H], fill=(36, 43, 53))
        for j in range(9):
            for i in range(13):
                if r.random() < .45:
                    d.rectangle([x - 300 + i * 63, y + 90 + j * 60, x - 268 + i * 63, y + 120 + j * 60], fill=(150, 160, 150) if r.random() < .6 else (170, 130, 80))
        for q, c in ((210, (90, 8, 6)), (120, (150, 14, 10))):
            e.ellipse([x - q, y - q, x + q, y + q], fill=c)
        im = ImageChops.screen(im.filter(ImageFilter.GaussianBlur(7)), g.filter(ImageFilter.GaussianBlur(50)))
        k = Image.new("RGB", (W, H))
        e = ImageDraw.Draw(k)
        e.rectangle([x - 18, y - 56, x + 18, y + 56], fill=(255, 60, 44)), e.rectangle([x - 56, y - 18, x + 56, y + 18], fill=(255, 60, 44))
        im = ImageChops.screen(im, k.filter(ImageFilter.GaussianBlur(4)))
        im.save(P / "qa_fog.jpg", quality=90)


def amats():
    """Materials of the aquarium on top of the mall's."""
    art()
    LK.materials()
    if "qwater" not in MATS:
        K.wet("qwater", (.008, .040, .042), .03, .22, 2.2), K.wet("qmurk", (.020, .034, .016), .05, .30, 2.6), plain("qsand", (.34, .29, .19), .95), plain("qrock", (.10, .11, .10), .9), plain("qkelp", (.03, .10, .035), .55), plain("qkelp2", (.12, .10, .02), .55), plain("qbone", (.55, .49, .36), .65), plain("qrope", (.45, .40, .30), .9), plain("qorange", (.62, .13, .02), .5), plain("qsurf", (.25, .75, .75), .3, emit=1.0)
        for name, tint, haze in (("qpane", (.90, .96, .97), .03), ("qpaneT", (.60, .88, .86), .05)):    # one sheet of glass, the same from both sides
            m, n = kit.new_mat(name)
            f = n.math("ADD", haze, n.math("MULTIPLY", n.math("POWER", n.new("ShaderNodeLayerWeight", {"Blend": .5}).outputs["Facing"], 4.0), .45))
            n.surface(n.new("ShaderNodeMixShader", {0: f, 1: n.new("ShaderNodeBsdfTransparent", {"Color": (*tint, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfGlossy", {"Roughness": .05, "Color": (.9, .95, 1, 1)}).outputs[0]}))
        plain("qmist", (.045, .062, .085), .9, emit=1.6)
        plain("qfish", (.15, .19, .18), .38), plain("qled", (.55, .92, 1.0), .3, emit=16), plain("qledw", (1, .96, .86), .3, emit=12), K.wet("qgrip", (.052, .058, .060), .30, .18, 1.4)
        plain("solemud", (.11, .075, .045), .7), plain("qcopper", (.45, .18, .07), .3, 1.0), plain("qgreenlamp", (.1, 1, .4), .4, emit=9), plain("qredlamp", (1, .05, .03), .4, emit=9)
        kit.textured("qbrick", "red_brick_03", 1.8, (.40, .34, .30)), I.polished("qtile", "blue_floor_tiles_01", 1.4, (.50, .66, .68), (.08, .4), .3)
        for n, e in (("qa_deep", .75), ("qa_fog", 2.4)):
            I.printed(n, n + ".jpg", .9, .4, emit=e)
        I.printed("qa_curve", "qa_curve.jpg", .8, .85), I.printed("qa_mural", "qa_mural.jpg", .7, .75), I.printed("qa_deepd", "qa_deep.jpg", .9, .3, emit=.28)


# ---------------------------------------------------------------- parts
def kelp(x, z, y, h, n=5, mat="qkelp"):
    """Clump of ribbon weed standing in the water."""
    for _ in range(n):
        a, b, p, w = x + rnd.gauss(0, .10), z + rnd.gauss(0, .10), rnd.uniform(0, 6), rnd.uniform(.025, .055)
        H = h * rnd.uniform(.6, 1.05)
        v = []
        for i in range(11):
            t = i / 10
            c = Vector((a + .10 * math.sin(t * 5 + p) * (.3 + t), -(b + .08 * math.cos(t * 4 + p) * t), y + H * t))
            q = w * math.sin(math.pi * min(1, .15 + t * .85)) + .004
            v += [c + Vector((-q * math.cos(p), -q * math.sin(p), 0)), c + Vector((q * math.cos(p), q * math.sin(p), 0))]
        mesh("kelp", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(10)], Matrix(), MATS[mat], True)


def rock(x, z, y, s, mat="qrock", sq=.7):
    """One rough boulder."""
    r = random.Random(int((x * 71 + z * 37 + s * 113) * 100))
    n, m, v = 10, 7, []
    for j in range(m + 1):
        t = math.pi * j / m
        for i in range(n):
            a, k = 2 * math.pi * i / n, s * r.uniform(.78, 1.12)
            v.append((k * math.sin(t) * math.cos(a), k * math.sin(t) * math.sin(a), k * sq * math.cos(t)))
    mesh("rock", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m) for i in range(n)], at(x, z, y, r.uniform(0, 360)), MATS[mat])


def wall_tank(F, w, h=1.5, sill=.85, d=.9, lit=1.0, kind=0, label=None):
    """Display tank standing against a wall frame: panelled base, bronze frame, thick glass, lit from above. Always without fish."""
    box(F, (-w / 2 - .12, -d, 0), (w / 2 + .12, 0, sill - .06), MATS["mdark"], .01), box(F, (-w / 2 - .16, -d - .05, sill - .06), (w / 2 + .16, 0, sill), MATS["mcreamst"], .02), box(F, (-w / 2 - .12, -d, sill + h), (w / 2 + .12, 0, sill + h + .45), MATS["mdark"], .01), box(F, (-w / 2 - .16, -d - .05, sill + h), (w / 2 + .16, 0, sill + h + .07), MATS["mgold"], .015)
    for s in (-1, 1):
        a, b = sorted((s * w / 2, s * (w / 2 + .12)))
        box(F, (a, -d, sill), (b, 0, sill + h), MATS["mdark"]), box(F, (a - .01, -d - .03, sill), (b + .01, -d + .05, sill + h), MATS["mgold"], .01)
    quad(F @ T((0, -.03, sill + h / 2)), w, h, "qa_deep" if lit > .3 else "qa_deepd"), box(F, (-w / 2, -d + .02, sill + .004), (w / 2, -.02, sill + .07), MATS["qsand"]), box(F, (-w / 2, -d + .02, sill), (w / 2, -d + .035, sill + h), MATS["qpaneT"])
    r = random.Random(int(w * 100) + kind)
    for i in range(int(w * 2.2)):
        p = F @ Vector((r.uniform(-w / 2 + .15, w / 2 - .15), r.uniform(-d + .22, -.2), 0))
        rock(p.x, -p.y, p.z + sill + .08, r.uniform(.07, .20))
        if r.random() < .75 and kind != 2:
            kelp(p.x + .1, -p.y, p.z + sill + .05, h * r.uniform(.45, .9), 4, "qkelp" if r.random() < .7 else "qkelp2")
    if kind == 1:                                                                # sunken arch for the little ones
        for s in (-.25, .25):
            cylinder(F @ T((s, -.45, sill + .05)), .05, .55, MATS["qbone"], n=12)
        box(F, (-.38, -.55, sill + .6), (.38, -.35, sill + .70), MATS["qbone"], .02)
    if lit > .3:
        box(F, (-w / 2 + .1, -d * .7, sill + h - .02), (w / 2 - .1, -d * .4, sill + h - .005), MATS["qsurf"])
        lamp("AREA", F @ Vector((0, -d * .55, sill + h - .06)), 26 * w * lit, TEAL, min(w, 1.8), aim=F @ Vector((0, -d * .5, sill))), lamp("AREA", F @ Vector((0, -d - .08, sill + h * .55)), 16 * w * lit, TEAL, min(w, 1.6), aim=F @ Vector((0, -d - 2.4, .1)))
    if label:
        box(F, (-.34, -d - .09, sill - .30), (.34, -d - .04, sill - .12), MATS["mgold"], .006), letters(F @ T((0, -d - .092, sill - .21)), label, .085, "mblack", "serif", .002)


def staff_gauge(M, level, top=3.0, w=.16):
    """Enamelled water staff: decimetre ticks and metre figures; a tide line and slime mark the level to read."""
    box(M, (-w / 2, -.03, 0), (w / 2, 0, top), MATS["mwhite"], .004)
    for i in range(int(top * 10) + 1):
        z, q = i * .1, i % 5 == 0
        box(M, (-w / 2, -.034, z - .006), (-w / 2 + (w * .75 if q else w * .38), -.029, z + .006), MATS["mblack"])
        if q and 0 < z < top - .02:
            letters(M @ T((w * .20, -.034, z + .035)), f"{z:.1f}", .050, "enamelred" if i % 10 == 0 else "mblack", "black", .001)
    box(M, (-w * .9, -.05, level - .012), (w * .9, 0, level + .012), MATS["yellowline"], .004)
    mesh("ptr", [(w * .9, -.05, level), (w * 1.9, -.05, level + .07), (w * 1.9, -.05, level - .07)], [(0, 1, 2)], M, MATS["enamelred"])


def fish_bones(M, L=4.4):
    """Skeleton of a great sturgeon: plated skull, vertebrae, ribs, rows of scutes, the lopsided tail. Nose towards -x."""
    prof = lambda t: .36 * math.sin(math.pi * min(1, .10 + t * .86)) ** .8                     # half height of the body along it
    n = 46
    ax = lambda t: Vector((-L / 2 + L * t, .10 * math.sin(t * 5), .10 * math.sin(t * 3.0)))
    tube([M @ ax(.14 + .86 * i / n) for i in range(n + 1)], .022, MATS["qbone"])
    for i in range(n):
        t = .15 + .83 * i / n
        c = M @ T(ax(t)) @ RY(90)
        cylinder(c, .050 * (1.15 - .75 * t), .055, MATS["qbone"], n=10)
        if t < .72:
            for s in (-1, 1):
                R = prof(t)
                tube([M @ (ax(t) + Vector((.04 * q, s * R * .62 * math.sin(q * .62), -R * (1 - math.cos(q * .62)) * .72))) for q in range(5)], .011, MATS["qbone"])
        if i % 3 == 0 and t < .80:
            p = ax(t) + Vector((0, 0, prof(t) * .72))
            mesh("scute", [(p.x - .07, p.y, p.z - .02), (p.x + .08, p.y, p.z - .02), (p.x + .03, p.y, p.z + .09), (p.x, p.y - .05, p.z - .02), (p.x, p.y + .05, p.z - .02)], [(0, 3, 2), (3, 1, 2), (1, 4, 2), (4, 0, 2)], M, MATS["qbone"])
            tube([M @ ax(t), M @ p], .008, MATS["qbone"])
    s0 = -L / 2
    kit.loft(M @ T(ax(0)) @ T((-s0 + s0, 0, 0)) @ RZ(-90), [(-.16, [(0, -.03), (.03, -.02), (.03, .01), (0, .02)]), (.10, [(0, -.07), (.09, -.05), (.08, .04), (0, .07)]), (.42, [(0, -.13), (.17, -.08), (.15, .10), (0, .17)]), (.72, [(0, -.17), (.20, -.10), (.18, .15), (0, .23)])], MATS["qbone"], 1)
    for s in (-1, 1):
        cylinder(M @ T((s0 + .40, s * .155, .05)) @ RX(90), .035, .03, MATS["mblack"], n=14)
    for a, b in ((.38, .15), (-.10, -.16)):                                      # tail lobes
        for k in range(7):
            tube([M @ ax(.98 - k * .012), M @ (ax(1) + Vector((a - .05 * k + .05, 0, b * (2.6 - .3 * k))))], .008, MATS["qbone"])
    for t, h in ((.70, .26), (.24, -.20)):
        for k in range(6):
            p = ax(t + k * .014)
            tube([M @ p, M @ (p + Vector((.06 + .03 * k, 0, h + (.03 * k if h < 0 else -.03 * k))))], .008, MATS["qbone"])


def ring_buoy(M, r=.30):
    n = 24
    for k in range(4):
        tube([M @ Vector((r * math.cos((k + i / 6) * math.pi / 2), -.06, r * math.sin((k + i / 6) * math.pi / 2))) for i in range(7)], .055, MATS["qorange" if k % 2 else "mwhite"])


def plush(M, kind, s=1.0):
    """Stuffed sea animals with button eyes: 0 fish, 1 octopus, 2 sturgeon with a sewn smile."""
    M = M @ Matrix.Scale(s, 4)
    m = ("mcE", "mpink", "g3")[kind % 3]
    if kind == 1:
        lathe(M, [(0, .06), (.10, .07), (.13, .16), (.11, .26), (0, .31)], MATS[m], 16)
        for i in range(8):
            a = i * math.pi / 4
            tube([M @ Vector((q * math.cos(a), q * math.sin(a), z)) for q, z in ((.08, .09), (.15, .05), (.21, .03), (.25, .05))], .026, MATS[m])
        e = [(-.05, -.12, .20), (.05, -.12, .20)]
    else:
        L = .34 if kind == 2 else .2
        kit.loft(M @ T((0, 0, .10)) @ RZ(-90), [(-L, [(0, -.01), (.015, 0), (.012, .01), (0, .015)]), (-L * .55, [(0, -.07), (.06, -.03), (.05, .05), (0, .08)]), (L * .2, [(0, -.08), (.07, -.04), (.06, .06), (0, .10)]), (L * .8, [(0, -.03), (.02, -.02), (.02, .02), (0, .03)])], MATS[m], 1)
        mesh("tail", [(L * .75, 0, .10), (L * 1.2, 0, .24), (L * 1.05, 0, .10), (L * 1.2, 0, -.02)], [(0, 1, 2), (0, 2, 3)], M, MATS[m])
        e = [(-L * .62, -.052, .13), (-L * .62, .052, .13)]
    for p in e:
        cylinder(M @ T(p) @ RX(90), .012, .014, MATS["mblack"], n=10)


def footprints(pts, y=.006, mat="solemud", step=.62, wide=.09):
    """Small even shoe prints along a path."""
    P = [Vector((a, b)) for a, b in pts]
    k, carry = 0, 0.0
    for a, b in zip(P, P[1:]):
        d = (b - a).length
        u = (b - a) / d
        s = carry
        while s < d:
            p = a + u * s
            q = Vector((-u.y, u.x)) * wide * (1 if k % 2 else -1)
            sole(p.x + q.x, p.y + q.y, y, math.degrees(math.atan2(-u.y, u.x)) - 90, k % 2 == 0, mat)
            s, k = s + step, k + 1
        carry = s - d


def pillar(x, z, h, r=.26):
    lathe(at(x, z), [(0, 0), (r * 1.7, 0), (r * 1.7, .12), (r * 1.45, .16), (r * 1.3, .26), (r * 1.05, .30), (r, .5), (r * .88, h - .55), (r * .95, h - .50), (r * .95, h - .44), (r * 1.35, h - .26), (r * 1.35, h - .20), (0, h - .20)], MATS["mcreamst"], 28)
    box(at(x, z, h - .2), (-r * 1.6, -r * 1.6, 0), (r * 1.6, r * 1.6, .2), MATS["mcreamst"], .01)


# ================================================================= central hall
def room_hall():
    amats()
    H = 5.8
    W = shell(-8, -6, 8, 6, H, "mdark", "mcream", 1.15, "mterr", {"N": [(0, 1.9, 2.6, K.door_swing, "mahogany")], "W": [(-3, 1.2, 2.15, d_steel, "ml_staff"), (3, 1.5, 2.3, d_glass)], "E": [(-1, 1.7, 2.4, hole)], "S": [(0, 2.1, 2.5, hole), (-6.7, 1.1, 2.1, d_steel, "ml_staff", "rustgreen")]}, band="mgold", ceil="mcreamst")
    for s, a in (("N", 16), ("S", 16), ("W", 12), ("E", 12)):                    # cornice with dentils
        F = W(s, 0)
        box(F, (-a / 2, -.30, H - .34), (a / 2, 0, H), MATS["mcreamst"], .03), box(F, (-a / 2, -.16, H - .62), (a / 2, 0, H - .34), MATS["mcreamst"], .02)
        for k in range(int(a / .5)):
            box(F, (-a / 2 + .12 + k * .5, -.27, H - .46), (-a / 2 + .32 + k * .5, 0, H - .35), MATS["mcreamst"], .008)
    for x in (-4.6, 4.6):
        box(Matrix(), (x - .2, -6, H - .42), (x + .2, 6, H), MATS["mcreamst"], .02)
        for z in (-3.1, 3.1):
            pillar(x, z, H - .4)
    for z in (-3.1, 3.1):
        box(Matrix(), (-8, -z - .2, H - .36), (8, -z + .2, H), MATS["mcreamst"], .02)
    cylinder(at(0, 0, H - .02), 2.0, .03, MATS["mroofglass"], n=40), lathe(at(0, 0, H - .26), [(2.0, .26), (2.0, .04), (2.25, 0), (2.4, .1), (2.4, .26)], MATS["mcreamst"], 40)
    for k in range(6):
        box(at(0, 0, H - .06, k * 30), (-2.0, -.025, 0), (2.0, .025, .05), MATS["miron"])
    # the round tank in the middle: rocks, weed, light, nothing alive
    lathe(at(0, .3), [(0, 0), (2.05, 0), (2.05, .42), (1.75, .46), (1.75, .74), (1.62, .78), (0, .78)], MATS["mdark"], 48), lathe(at(0, .3), [(1.60, .78), (1.60, 3.30)], MATS["qpaneT"], 48), lathe(at(0, .3), [(0, 3.28), (1.70, 3.28), (1.76, 3.36), (1.70, 3.62), (1.2, 3.74), (0, 3.74)], MATS["mgold"], 48), lathe(at(0, .3), [(1.66, .76), (1.70, .80), (1.66, .84), (1.58, .84)], MATS["mgold"], 48)
    lathe(at(0, .3), [(0, .80), (1.52, .80)], MATS["qsand"], 32), lathe(at(0, .3), [(0, 3.20), (1.5, 3.20)], MATS["qsurf"], 32)
    for k in range(14):
        a, q = rnd.uniform(0, 6.28), rnd.uniform(0, .55)
        rock(q * math.cos(a), .3 + q * math.sin(a), .86 + (k % 5) * .24, rnd.uniform(.20, .42))
    for k in range(11):
        a, q = k * .57, rnd.uniform(.6, 1.25)
        kelp(q * math.cos(a), .3 + q * math.sin(a), .8, rnd.uniform(1.0, 2.2), 5, "qkelp" if k % 3 else "qkelp2")
    lamp("AREA", V3(0, 3.15, .3), 210, TEAL, 2.4, aim=V3(0, .8, .3))
    for a in (0, 90, 180, 270):
        q = math.radians(a + 45)
        lamp("AREA", V3(1.85 * math.cos(q), 2.0, .3 + 1.85 * math.sin(q)), 46, TEAL, 1.4, aim=V3(5 * math.cos(q), .2, .3 + 5 * math.sin(q)))
    # above it hangs the first Gustav
    B = at(0, -.3, 4.72, 14)
    fish_bones(B, 5.0)
    for u in (-1.4, .3, 1.7):
        wire([tuple((lambda p: (p.x, p.z, -p.y))(B @ Vector((u, 0, .05)))), tuple((lambda p: (p.x, H, -p.y))(B @ Vector((u, 0, 0))))], .006, "steel")
    spot((-2.6, 3.9, 2.6), (0, 4.9, -.3), 110, WARM, .1, 90)
    # tanks round the walls, all lit, all empty
    wall_tank(W("N", -4.9), 4.2, 1.6, .85, .95, 1, 0, "河鲈"), wall_tank(W("N", 4.9), 4.2, 1.6, .85, .95, 1, 1, "锦鲤"), wall_tank(W("E", 3.4), 3.6, 1.6, .85, .95, 1, 0, "玻璃鳗"), wall_tank(W("S", 4.9), 4.4, 1.6, .85, .95, 1, 2, "海月水母"), wall_tank(W("E", -4.2), 2.2, 1.6, .85, .95, .1, 0, "刺鱼")
    sheet(W("E", -4.2, 1.6) @ T((0, -.97, 0)), "qa_closed", .55, 4)
    # donors' wall between the doors on the west
    G = W("W", .05, 2.35)
    box(G, (-1.25, -.08, -.95), (1.25, 0, .95), MATS["mahogany"], .02), sheet(G @ T((0, -.085, 0)), "qa_donor", 2.2), spot((-6.3, 4.3, .05), (-8, 2.2, .05), 120, WARM, .08, 80), rope([(-6.9, -1.2), (-6.6, .05), (-6.9, 1.3)])
    # entrance: turnstiles, ticket queue, the desk with the plan
    for x in (-1.25, 1.25):
        box(at(x, -4.15), (-.14, -.42, 0), (.14, .42, 1.0), MATS["stainless"], .03)
        for k in range(3):
            tube([at(x, -4.15, .82).translation, at(x, -4.15, .82, 90 * (x > 0) * 2) @ Vector((.55, 0, 0)) if k == 0 else at(x, -4.15, .82) @ Vector((-math.copysign(.12, x) + (-.35 if x > 0 else .35) * (k == 1), .34 * (k - 1), -.28 * k + .1))], .017, MATS["chrome"])
    rope([(-3.6, -4.0), (-2.4, -4.0), (-2.4, -2.9)]), counter(at(5.9, -1.0 - 1.1, 0, -90), 2.2, .6, 1.02, "mahogany", "mdark"), put("CashRegister_01", at(6.0, -2.7, 1.02, -100), s=.8), papers(5.9, -1.9, 1.025, 6, .16), desk_lamp(5.95, -1.45, 1.02, -90, 26)
    P = at(-2.9, 1.9, 0, 38)
    for s in (-.40, .40):
        tube([P @ Vector((s, 0, 0)), P @ Vector((s, 0, 1.75))], .025, MATS["mgold"])
    sheet(P @ T((0, -.03, 1.45)), "qa_map", .95), sheet(W("S", 1.9, 2.1), "qa_gustav", .8), sheet(W("S", -4.0, 1.9), "qa_gustav", .95, 2), sheet(W("S", 0, 3.35), "qa_banner", 3.4), letters(W("E", -1, 2.72), "触摸池", .24, "ntube_t", "black", .01), letters(W("S", 0, 2.72), "海底隧道", .26, "ntube_t", "black", .01), letters(W("W", 3, 2.62), "纪念品", .24, "mgold", "serif", .012), letters(W("W", -3, 2.45), "值班室", .20, "mgold", "serif", .012), letters(W("N", 0, 3.4), "黑水市立水族馆", .26, "mgold", "serif", .015)
    # the river came in: tide mark, mud, wet things; people sat here and went on
    for x, z, w, d in ((-1.0, -4.8, 3.4, 1.6), (3.2, -1.4, 2.4, 2.0), (-3.6, 3.6, 3.0, 1.8), (.4, 4.8, 2.2, 1.6), (6.0, 1.2, 1.8, 2.4)):
        flat(x, z, .004, w, d, "puddle")
    for x, z, a in ((-4.9, 0, 90), (4.4, .6, 90), (2.9, 4.0, 0)):
        put("painted_wooden_bench", (x, z, 0, a))
    A.garment(4.4, .3, "mblanket", y=.46, s=1.3), A.garment(-4.9, .6, "clothB", y=.46, s=1.0), A.shoe(2.6, 3.4), A.luggage(-5.9, -4.4, 30), put("wicker_basket_01", (3.5, 3.6, 0, 20)), put("trashbag", (-7.3, 5.2)), put("WetFloorSign_01", (1.9, -3.4, 0, 20)), put("fern_02", (7.2, 5.3), s=1.1), put("potted_plant_01", (-7.3, -5.2), s=.9), papers(1.0, -3.0, .003, 8, .9), I.debris(-2.0, 4.2, 0, 60, .8, "mcream", .016)
    footprints([(.4, -5.6), (.2, -4.2), (-1.6, -2.4), (-3.7, -.9), (-5.6, 1.6), (-7.5, 2.9)]), footprints([(-7.4, 3.4), (-5.0, 3.9), (-1.9, 4.4), (-.3, 5.7)])
    A.corpse("prone_man", 3.0, -4.2, 70, pool=1.0), A.corpse("sit_woman", 7.3, 1.0, -90, pool=.5), drag(1.7, -2.9, "drag0", .6, 60)
    A.shaft((0, H - .1, 0), (.6, .1, 1.2), 1.6, 2.2, MOON, .03), lamp("AREA", V3(0, H - .2, 0), 190, MOON, 3.4, aim=V3(0, 0, .4)), fill(-7.6, -5.6, 7.6, 5.6, H - .5, .6)
    for x, z, k in ((-6.9, -1.7, 1), (6.9, -2.7, 1), (-6.4, 4.9, .6)):
        lathe(at(x, z, 3.5), [(0, 0), (.16, .05), (.20, .18), (.12, .30), (0, .32)], MATS["opal"], 20), tube([V3(x, 3.8, z), V3(x, H, z)], .012, MATS["mgold"]), glow((x, 3.3, z), 38 * k, WARM, .2)


reg("q_hall", "中央展厅", room_hall,
    [((7.6, 4.0, .9), (-1.5, .7, .1), 20), ((-7.6, 3.9, 1.7), (1.5, .7, .1), 20), ((2.2, 3.7, -5.6), (-.9, .6, 1.8), 20), ((-2.3, 3.7, 5.6), (.9, .6, -1.8), 20), ((1.9, 1.9, 5.5), (-1.3, 1.9, -3.0), 21), ((.0, 2.5, -5.5), (-.2, 2.0, 4.0), 22)],
    [[-7.7, -5.7, 7.7, 5.7]],
    [("quay", 0, -6, 0, 1.9), ("q_office", -8, -3, 90, 1.2), ("q_shop", -8, 3, 90, 1.5), ("q_touch", 8, -1, -90, 1.7), ("q_tunnel", 0, 6, 180, 2.1), ("q_ctrl", -6.7, 6, 180)],
    [(5.9, -2.3, 1.05, "问讯台收银机旁"), (-4.9, .3, .5, "长椅的毯子边"), (3.5, 3.6, .3, "翻倒的藤篮里"), (-5.9, -4.4, .15, "撑开的行李箱旁")],
    [(-8, 0, "捐赠墙，第一个名字是克洛诺斯；《开馆致辞》"), (0, .3, "圆柱展缸：灯亮着，水草在动，没有鱼"), (0, -.6, "悬在顶上的江鲟骨架，第一条古斯塔夫"), (-2.9, 1.9, "馆内地图"), (-4.0, 6, "海报：认识古斯塔夫，他很懒"), (7.0, -4.2, "贴了“停展：水质”的缸"), (-1.8, -2.4, "一串小而匀的泥鞋印，从大门去了纪念品店，又去了隧道")],
    [(4.8, 4.4), (-4.9, -2.4), (-1.5, 4.2), (5.8, .2)], ["控制室门和兽医室门的锁灯"], level=1, weather=dict(dust=.35, grime=.55, fade=.1), look=dict(target=.19, fog=.012, sat=1.05, warm=1.0), off=(8, 6), py=PY)


# ================================================================= ticket office: the night watchman's room, saving
def room_office():
    amats()
    H = 3.0
    W = shell(-4, -3, 4, 3, H, "panelwood", "mcream", 1.15, "mparq", {"E": [(0, 1.2, 2.15, d_steel, "ml_staff")]}, band="mahogany", ceil="mcreamst", base="mahogany")
    # ticket window to the hall, shutter down, and the counter under it
    G = W("E", -1.9, 1.05)
    box(G, (-.75, -.05, -.05), (.75, .02, 1.15), MATS["mahogany"], .01), R1.shutter(G @ T((0, -.05, 0)), 1.35, 1.05, 1.0), sheet(G @ T((0, -.03, 1.40)), "qa_tickets", 1.2), counter(at(3.55, -1.9, 0, -90), 1.7, .6, 1.0, "panelwood", "mahogany"), put("CashRegister_01", at(3.5, -2.3, 1.0, -80), s=.8), papers(3.5, -1.6, 1.005, 5, .15)
    for k in range(5):                                                           # rolls of tickets
        cylinder(at(3.6, -1.35 + k * .10, 1.0), .045, .05, MATS[("mcA", "mcE", "mteal")[k % 3]], n=18)
    # the desk: recorder, lamp, tea, the drain order; keys on their board
    D = at(-1.2, -2.35, 0, 0)
    box(D, (-1.0, -.40, .72), (1.0, .42, .77), MATS["mahogany"], .012), box(D, (-.96, -.36, 0), (-.42, .38, .72), MATS["panelwood"], .01), box(D, (.42, -.36, 0), (.96, .38, .72), MATS["panelwood"], .01)
    for s in (-.69, .69):
        for q in range(3):
            box(D, (s - .23, -.375, .06 + q * .22), (s + .23, -.355, .25 + q * .22), MATS["mahogany"], .006), cylinder(D @ T((s, -.375, .155 + q * .22)) @ RX(90), .015, .02, MATS["oldbrass"], n=10)
    put("cassette_player", D @ T((.15, -.05, .77)) @ RZ(-8)), I.bankers_lamp(at(-1.85, -2.45, .77)), glow((-1.85, 1.15, -2.3), 30, (1, .78, .42), .06), put("clipboard", D @ T((.62, -.12, .77)) @ RZ(14)), papers(-1.1, -2.2, .775, 5, .16), put("tea_set_01", D @ T((-.25, .22, .77)), s=.8), put("ArmChair_01", (-1.3, -1.35, 0, 200), s=.95), A.garment(-1.3, -1.3, "mblanket", y=.48, s=1.0)
    I.key_cabinet(W("N", -1.2, 1.35) @ T((0, -.02, 0)), 1.5, .8, 6, 3), sheet(W("N", .55, 1.75), "qa_drain", .55, -2), dial(W("N", -2.9, 2.2), .17, 4, 12, "oldbrass"), sheet(W("N", 1.8, 1.7), "qa_gustav", .75, 1)
    # bed made up for a long night, stove, shelf of tins, his radio, what he kept for visitors
    cot(at(-3.35, .9, 0, 0), blanket="clothB"), put("vintage_radio_transceiver", at(-3.45, -1.5, .9, 80), s=.9), counter(at(-3.6, -1.5, 0, 90), 1.4, .5, .9, "panelwood", "mahogany"), put("vintage_electric_kettle", at(-3.5, -1.95, .9, 60)), put("pot_enamel_01", at(-3.5, -1.0, .9))
    shelf(W("S", -1.2), 2.2, .36, 2.0, 5, "panelwood", .75), ring_buoy(W("S", 1.2, 1.85)), ring_buoy(W("S", 2.0, 1.85)), I.curtain(W("S", 3.0, 0) @ T((0, -.12, 0)), .5, .9, 1.9, "yellowline", 5, .05), box(W("S", 2.9, 1.9), (-.6, -.06, 0), (.6, 0, .08), MATS["mahogany"]), put("rubber_boots", (2.8, 2.6, 0, 170)), put("rubber_boots", (3.3, 2.65, 0, 200)), sheet(W("W", -1.3, 1.9), "qa_banner", 1.5), sheet(W("W", 1.0, 1.75), "ml_notice", .5, 2)
    M = at(1.7, 1.2)
    lathe(M, [(0, 0), (.28, 0), (.28, .03), (.04, .06), (.04, .70), (.45, .72), (.45, .75), (0, .75)], MATS["mahogany"], 28), chairs([(1.0, 1.3, 95), (2.4, 1.0, -80)], "painted_wooden_chair_01"), put("vintage_oil_lamp", at(1.75, 1.25, .75)), glow((1.75, 1.05, 1.25), 26, (1, .62, .28), .05)
    for k in range(7):                                                           # towels and a paper bag of sweets, for whoever comes
        box(at(1.45, 1.05, .75 + .025 * k, 4 * (k % 3)), (-.17, -.11, 0), (.17, .11, .024), MATS[("mwhite", "mteal", "linen")[k % 3]], .01)
    # the middle of the room: twelve strangers slept here in turns, round one electric fire
    Q = at(-.35, .55, 0, 200)
    box(Q, (-.30, -.10, .05), (.30, .10, .50), MATS["mteal"], .03), box(Q, (-.25, -.11, .12), (.25, -.095, .44), MATS["mfoil"])
    for k in range(3):
        cylinder(Q @ T((-.23, -.125, .18 + k * .10)) @ RY(90), .012, .46, MATS["mfire"], n=10)
    lamp("AREA", Q @ Vector((0, -.2, .3)), 26, (1, .32, .08), .5, aim=Q @ Vector((0, -2, 0))), wire([(-.3, .1, .75), (-.6, .02, 1.7), (.6, .02, 2.6), (1.4, .3, 2.95)], .008, "rubber")
    for x, z, a, m, c in ((-1.75, .75, 80, "mblanket", "clothB"), (-.95, 1.75, 15, "mteal", "mblanket"), (.35, 1.85, -20, "linen", "mcB")):
        P_ = at(x, z, 0, a)
        kit.loft(P_ @ T((0, 0, .005)), [(y, [(0, 0), (.33, 0), (.34, .05), (.28, .085), (0, .095)]) for y in (-.88, -.86, -.4, .1, .6, .86, .88)], MATS[m], 1), A.garment(x + .05, z + .1, c, y=.09, s=1.05), kit.loft(P_ @ T((0, .62, .09)), [(y, [(0, 0), (.20, 0), (.21, .05), (0, .10)]) for y in (-.13, -.11, .11, .13)], MATS["mwhite"], 1)
    for x, z in ((-1.0, .2), (-.8, 1.05), (.35, .85), (.55, 1.1), (-1.2, 1.15)):
        lathe(at(x, z), [(0, 0), (.036, 0), (.038, .09), (.033, .09), (.031, .01), (0, .01)], MATS[rnd.choice(("mwhite", "mteal", "mcB"))], 16)
    put("russian_food_cans_01", (.15, .35, 0, 60)), papers(-.4, 1.2, .006, 4, .5), box(W("S", .3, 1.75), (-.42, -.03, -.3), (.42, 0, .3), MATS["mblack"], .01)
    for k in range(12):                                                          # his tally of them on the slate: five, five, two
        x = -.32 + (k % 5) * .045 + (k // 5) * .27
        tube([W("S", .3, 1.75) @ Vector((x, -.034, -.10)), W("S", .3, 1.75) @ Vector((x + .012, -.034, .12))], .005, MATS["mwhite"])
    for k in range(2):
        tube([W("S", .3, 1.75) @ Vector((-.35 + k * .27, -.034, -.06)), W("S", .3, 1.75) @ Vector((-.11 + k * .27, -.034, .09))], .005, MATS["mwhite"])
    flat(.6, .4, .004, 3.6, 2.5, "rug_red", 90), A.shoe(-2.6, 1.9), A.shoe(-2.4, 2.0), I.ceiling_lamp(at(.2, .2, H), .5, True, 46), put("drawer_cabinet", W("W", 2.4) @ T((0, -.28, 0))), monitor(at(3.5, 1.9, .98, -90), "ml_cam1", 5), counter(at(3.6, 1.9, 0, -90), .9, .5, .98, "panelwood", "mahogany")


reg("q_office", "售票和值班室（存档）", room_office,
    [((3.5, 2.55, 2.5), (-1.4, .8, -1.0), 21), ((-3.6, 2.5, 2.6), (1.0, .8, -.9), 21), ((1.3, 1.6, .2), (-1.2, .95, -2.6), 26)],
    [[-3.85, -2.85, 3.85, 2.85]], [("q_hall", 4, 0, -90, 1.2)],
    [(-1.2, -2.4, 1.6, "钥匙板上（馆务钥匙）"), (-.6, -2.4, .8, "桌上的写字板（《排水次序》）"), (-1.05, -2.4, .8, "录音机旁的空白磁带"), (1.7, 1.0, .95, "圆桌的毛巾上"), (3.5, -1.6, 1.02, "售票台票卷旁"), (-1.2, 2.7, 1.1, "南墙架子")],
    [(-1.05, -2.4, "录音机（存档）"), (.55, -3, "《排水次序》：水低的先开"), (-1.2, -3, "钥匙板"), (1.7, 1.2, "给后来的人留的毛巾和糖"), (-3.35, .9, "守夜人的床，被子叠好了"), (3.5, 1.9, "监视器，画面还停在隧道")],
    [], [], level=1, weather=dict(dust=.35, grime=.4, fade=.1), look=dict(target=.21, fog=.006, warm=1.35), off=(-4, 3), py=PY)


# ================================================================= gift shop
def room_shop():
    amats()
    H = 3.2
    W = shell(-4, -3, 4, 3, H, "mteal", "mcream", 1.1, "mchk", {"E": [(0, 1.5, 2.3, d_glass)]}, band="mgold", missing=.07)
    neon(W("N", 0, 2.65), "GIFTS FROM THE DEEP", .30, "ntube_t", TEAL, 34)

    def toys(M, w, d, h, full=.8, size=None):
        for i in range(int(w / .42)):
            if rnd.random() < full:
                c = M @ T((-w / 2 + .22 + i * .42, 0, 0)) @ RZ(rnd.uniform(-25, 25))
                plush(c, rnd.randrange(3), .9 if h > .3 else .75)

    def trinkets(M, w, d, h, full=.8, size=None):
        for i in range(int(w / .13)):
            if rnd.random() < full:
                c, k = M @ T((-w / 2 + .08 + i * .13, rnd.uniform(-.05, .05), 0)), rnd.randrange(4)
                if k == 0:                                                       # snow globe with a tiny fish
                    cylinder(c, .04, .025, MATS["mahogany"], n=16), lathe(c @ T((0, 0, .025)), [(.030, 0), (.044, .03), (.036, .065), (0, .082)], MATS["qpaneT"], 16), box(c, (-.015, -.004, .05), (.015, .004, .065), MATS["mcE"], .003)
                elif k == 1:
                    lathe(c, [(0, 0), (.036, 0), (.038, .095), (.033, .095), (.031, .01), (0, .01)], MATS[rnd.choice(("mwhite", "mteal", "mcB"))], 16)
                elif k == 2:
                    box(c @ RX(-12), (-.045, 0, 0), (.045, .004, .13), MATS[rnd.choice(("qa_mural", "mteal", "mcE"))])
                else:
                    lathe(c, [(0, 0), (.02, .0), (.045, .03), (.03, .06), (0, .075)], MATS["qbone"], 10)
    shelf(W("N", -1.9), 3.4, .42, 2.1, 5, "mwhite", .85, stock=toys), shelf(W("N", 1.9), 3.2, .42, 2.1, 5, "mwhite", .7, stock=toys), shelf(W("W", -.6), 3.0, .36, 1.9, 5, "mwhite", .85, stock=trinkets), R1.gondola(at(-1.1, .1, 0, 90), 2.2, 1.35, 3, full=.8, stock=trinkets)
    counter(at(2.6, 2.1 - .2, 0, 180), 2.0, .6, 1.0, "mahogany", "mdark", glass=True), put("CashRegister_01", at(3.2, 1.9, 1.0, 175), s=.8), put("clipboard", at(2.3, 1.85, 1.0, 190)), desk_lamp(1.85, 2.0, 1.0, 180, 40), lathe(at(2.75, 1.85, 1.0), [(0, 0), (.09, 0), (.13, .07), (.12, .07), (.08, .012), (0, .012)], MATS["porcelain"], 24)
    for k in range(22):
        lathe(at(2.75 + rnd.gauss(0, .045), 1.85 + rnd.gauss(0, .045), 1.03 + .012 * (k % 4)), [(0, 0), (.012, .006), (0, .014)], MATS[rnd.choice(("mcA", "mcE", "mpink", "mteal"))], 8)
    R1.rack(at(-3.0, 2.2, 0, 20), 1.3, 1.4, 14, ("mteal", "mcB", "mwhite", "mteal", "mcE"))
    # postcards on a turning stand, the big plush that is taller than a child, one that lies in water
    M = at(.9, -.9)
    cylinder(M, .22, .03, MATS["miron"], n=20), tube([M.translation, M @ Vector((0, 0, 1.7))], .015, MATS["chrome"])
    for k in range(6):
        for j in range(5):
            box(M @ RZ(k * 60) @ T((0, -.17, .45 + j * .25)) @ RX(-10), (-.07, 0, 0), (.07, .004, .19), MATS["qa_mural" if (j + k) % 3 else "mwhite"])
    plush(at(-3.1, -1.9, 0, 50), 1, 3.4), plush(at(.3, 2.2, 0, 160), 2, 2.4), [plush(at(rnd.uniform(-2.6, 3.0), rnd.uniform(-1.6, 1.4), .02, rnd.uniform(0, 360)) @ RX(rnd.choice((0, 80))), k, .9) for k in range(8)]
    # the aid station of the night watchman: towels, blankets, bowls; ten adults and one small coat
    for i, (x, z) in enumerate(((1.6, .4), (1.9, .9), (2.5, .5), (3.0, .1))):
        A.garment(x, z, ("mblanket", "clothB", "linen", "mblanket")[i], s=1.1)
    for k in range(9):
        box(at(3.5, .55, .026 * k, 5 * (k % 3)), (-.2, -.14, 0), (.2, .14, .025), MATS[("mwhite", "mteal", "linen")[k % 3]], .01)
    put("medical_box", (2.2, -.35, 0, 20)), put("wooden_bucket_02", (3.4, -1.2)), put("plastic_thermos", (2.9, .55)), put("russian_food_cans_01", (1.4, 1.1, 0, 20)), papers(2.0, .1, .003, 5, .4), chairs([(3.3, 1.25, -120)], "metal_stool_01"), sheet(W("S", -.8, 1.8), "qa_gustav", .85, -1), sheet(W("S", 1.4, 2.0), "qa_banner", 1.7), sheet(W("E", 1.9, 1.7), "ml_notice", .5, 2)
    footprints([(3.7, .3), (2.6, .9), (2.4, 1.3)]), footprints([(2.6, 1.0), (3.7, -.3)])
    A.corpse("prone_worker", -2.3, 1.6, 40, pool=.8), flat(-1.8, -1.6, .004, 2.4, 1.6, "puddle"), flat(.4, 1.6, .004, 1.6, 1.2, "puddle"), A.glass_bits(3.0, -.6, 70, .4), drag(-.2, 1.0, "drag1", .5, 100)
    tubes([(-1.8, .6, H, .9), (1.8, -1.0, H, .5), (1.9, 1.6, H, .1, 0, 22)]), glow((-3.0, 1.3, -1.0), 10, (.9, .4, .5), .2)


reg("q_shop", "纪念品店", room_shop,
    [((3.6, 2.7, -2.6), (-1.2, .7, .6), 21), ((-3.6, 2.6, 2.6), (1.0, .8, -.6), 21), ((.8, 2.7, 2.8), (-.9, .5, -1.4), 20)],
    [[-3.85, -2.85, 3.85, 2.85]], [("q_hall", 4, 0, -90, 1.5)],
    [(2.3, 1.85, 1.02, "柜台上的登记夹（《守夜人的急救登记》）"), (2.2, -.35, .3, "地上的药箱"), (-3.7, -.6, 1.1, "西墙货架"), (3.0, .1, .1, "叠着的毯子边")],
    [(-3.1, -1.9, "比小孩还高的毛绒章鱼，里面有声音"), (2.75, 1.85, "一碗糖，少了一半"), (3.5, .55, "叠好的毛巾：守夜人一共接待了十二个人"), (2.4, 1.2, "泥鞋印在柜台前停了很久，又回头出去了"), (0, -3, "一整面墙的毛绒鱼，每条都有名字")],
    [(-2.0, .9)], [], level=1, weather=dict(dust=.35, grime=.5, fade=.1), look=dict(target=.19, sat=1.1, warm=1.05), off=(-4, 9), py=PY)


# ================================================================= the glass tunnel under the big tank
def caustic_floor(name, col=(.052, .058, .060), tint=(.10, .62, .58), strength=1.5, scale=1.5):
    """Wet floor with the net of light a water surface throws on it, baked into the surface itself."""
    if name in MATS:
        return MATS[name]
    m, n = kit.new_mat(name)
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    v = n.new("ShaderNodeVectorMath", {0: pos, 1: (scale, scale, scale)}, operation="MULTIPLY").outputs[0]
    vor = n.new("ShaderNodeTexVoronoi", {"Vector": v, "Scale": 1.0}, feature="F2").outputs["Distance"]
    net = n.math("POWER", n.ramp(vor, .0, .42), 2.6)                             # thin bright lines where the ripples focus
    slow = n.ramp(n.noise(v, .35, 3), .25, .85)                                  # the big slow swell, so it is not an even carpet
    k = n.math("MULTIPLY", net, n.math("ADD", .25, slow))
    nor = n.new("ShaderNodeBump", {"Height": n.noise(pos, 2.4, 3), "Strength": .14, "Distance": .04}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {
        "Base Color": (*col, 1), "Roughness": .26, "Normal": nor,
        "Emission Color": (*tint, 1), "Emission Strength": n.math("MULTIPLY", k, strength)}))
    return m


def caustics(loc, aim, energy=300, color=TEAL, angle=120, scale=3.0, seed=0.0, blend=.35):
    """A lamp that throws the net of light a water surface makes. Use it wherever water stands above or beside a surface."""
    o = lamp("SPOT", Vector(loc), energy, color, .35, aim=Vector(aim), angle=angle, blend=blend)
    d = o.data
    d.use_nodes = True
    t = d.node_tree
    t.nodes.clear()
    out = t.nodes.new("ShaderNodeOutputLight")
    mk = lambda kind, **p: t.nodes.new(kind)
    co = t.nodes.new("ShaderNodeTexCoord")
    mul = t.nodes.new("ShaderNodeVectorMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = (scale, scale, scale)
    add = t.nodes.new("ShaderNodeVectorMath"); add.operation = "ADD"; add.inputs[1].default_value = (seed, seed * .7, 0)
    vor = t.nodes.new("ShaderNodeTexVoronoi"); vor.feature = "F2"; vor.inputs["Scale"].default_value = 2.6
    nse = t.nodes.new("ShaderNodeTexNoise"); nse.inputs["Scale"].default_value = 1.7; nse.inputs["Detail"].default_value = 2.0
    rng = t.nodes.new("ShaderNodeMapRange"); rng.inputs["From Min"].default_value = 0.0; rng.inputs["From Max"].default_value = .55
    pw = t.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.2
    nadd = t.nodes.new("ShaderNodeMath"); nadd.operation = "ADD"; nadd.inputs[1].default_value = .45
    m1 = t.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"
    m2 = t.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; m2.inputs[1].default_value = 5.0
    em = t.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*color, 1)
    L = t.links.new
    L(co.outputs["Normal"], mul.inputs[0]), L(mul.outputs[0], add.inputs[0])
    L(add.outputs[0], vor.inputs["Vector"]), L(add.outputs[0], nse.inputs["Vector"])
    L(vor.outputs["Distance"], rng.inputs["Value"]), L(rng.outputs[0], pw.inputs[0])
    L(nse.outputs["Fac"], nadd.inputs[0]), L(pw.outputs[0], m1.inputs[0]), L(nadd.outputs[0], m1.inputs[1])
    L(m1.outputs[0], m2.inputs[0]), L(m2.outputs[0], em.inputs["Strength"]), L(em.outputs[0], out.inputs[0])
    return o


def water_body(x0, z0, x1, z1, y0, y1, density=.16, tint=(.09, .42, .44), murk=0.0):
    """A body of water you look into: everything inside fades towards the tank's own colour with distance.
    Built as a box of scattering volume, so the far wall of a tank goes soft and blue of its own accord."""
    name = f"qvol{int(density * 1000)}_{int(murk * 100)}"
    if name not in MATS:
        m, n = kit.new_mat(name)
        c = tuple(min(1, v * (1 + murk)) for v in tint)
        sc = n.new("ShaderNodeVolumeScatter", {"Color": (*c, 1), "Density": density, "Anisotropy": .3})
        ab = n.new("ShaderNodeVolumeAbsorption", {"Color": (*[v * .5 for v in c], 1), "Density": density * (1.6 + murk)})
        mix = n.new("ShaderNodeAddShader", {0: sc.outputs[0], 1: ab.outputs[0]})
        m.node_tree.links.new(mix.outputs[0], n.out.inputs["Volume"])
    o = box(Matrix(), (x0, -z1, y0), (x1, -z0, y1), MATS[name])
    o.visible_shadow = False
    return o


def fishbody(x, z, y, length, rot=0.0, tilt=0.0, mat="qfish"):
    """A fish seen through the glass: a body and a tail, dark against the lit water."""
    r = random.Random(int((x * 53 + z * 29 + length * 311) * 100))
    n, m, v = 9, 7, []
    for j in range(m + 1):                                                       # a stretched ball, fuller at the head
        t = math.pi * j / m
        g = length * (.52 - .34 * math.cos(t)) / 1.0
        for i in range(n):
            a = 2 * math.pi * i / n
            v.append((length * .5 * -math.cos(t), g * .20 * math.sin(t) * math.sin(a), g * .30 * math.sin(t) * math.cos(a)))
    f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m) for i in range(n)]
    k = len(v)
    v += [(length * .48, 0, 0), (length * .76, 0, length * .20), (length * .80, 0, -length * .17)]   # tail fin
    f += [(k, k + 1, k + 2, k)]
    k = len(v)
    v += [(0, 0, length * .14), (-length * .10, 0, length * .30), (length * .14, 0, length * .16)]   # dorsal fin
    f += [(k, k + 1, k + 2, k)]
    mesh("fish", v, f, at(x, z, y, rot) @ RX(tilt), MATS[mat], True)


def room_tunnel():
    amats()
    R, S, L = 1.62, 1.05, 15.0                                                   # vault radius, springing height, length of the glass part
    prof = [(-R, 0), (-R, S)] + [(-R * math.cos(math.pi * i / 14), S + R * math.sin(math.pi * i / 14)) for i in range(1, 14)] + [(R, S), (R, 0)]
    for k in range(10):
        z0, z1 = k * 1.5, k * 1.5 + 1.5
        n = len(prof)
        o = mesh("vault", [(x, -z, y) for z in (z0, z1) for x, y in prof], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], Matrix(), MATS["qpaneT"], False)
    for k in range(6):                                                           # the acrylic tube: a slim steel ring every three metres, nothing else
        z = min(k * 3.0, L)
        tube([V3(x * .985, y if y else 0, z) for x, y in prof], .028, MATS["chrome"])
        for s in (-1, 1):
            box(at(s * R, z), (-.05, -.05, 0), (.05, .05, .22), MATS["steel"], .008)
    for x, y in (prof[4], prof[-5]):                                             # two thin seams along the crown, not a cage of ribs
        tube([V3(x * .985, y, 0), V3(x * .985, y, L)], .012, MATS["chrome"])
    for s in (-1, 1):
        box(Matrix(), (s * R - .12, -L, 0), (s * R + .12, 0, .14), MATS["mdark"], .01)
        box(Matrix(), (s * (R - .13), -L + .1, .145), (s * (R - .05), -.1, .185), MATS["qled"])       # floor light strip, the public side of the glass
        tube([V3(s * (R - .17), .98, .25), V3(s * (R - .17), .98, L - .25)], .022, MATS["chrome"])    # stainless handrail
        for k in range(6):
            tube([V3(s * (R - .17), .98, .45 + k * 2.9), V3(s * (R - .09), .20, .45 + k * 2.9)], .016, MATS["chrome"])
    caustic_floor("qcaust", (.020, .024, .026), (.10, .70, .64), 1.35, .75)
    I.floor(-R, 0, R, L, "qcaust")
    for k in range(5):                                                           # backlit species plaques on the kerb, the only reading light down there
        z = 1.6 + k * 3.0
        for s in (-1, 1):
            box(Matrix(), (s * (R - .26), -z - .30, .15), (s * (R - .14), -z + .30, .50), MATS["mdark"], .01)
            quad(at(s * (R - .265), z, .34, 90 * s), .54, .30, ("qa_gustav", "qa_touch", "qa_banner", "qa_map", "qa_closed")[k])
    # the water on both sides: sand, drowned scenery, weed, the ones who went in after the fish
    for s in (-1, 1):
        a, b = sorted((s * 1.72, s * 5.0))
        box(Matrix(), (a, -L, -.2), (b, 0, .22), MATS["qsand"]), quad(at(s * 5.0, L / 2, 2.3, -90 * s), L, 4.9, "qa_deep")
        for q in (0.02, L - .02):
            quad(at(s * 3.4, q, 2.3, 0 if q < 1 else 180), 3.4, 4.9, "qa_deepd")
        for k in range(17):
            x, z = s * rnd.uniform(2.1, 4.6), rnd.uniform(.5, L - .5)
            rock(x, z, .25, rnd.uniform(.18, .62) * (1.3 if abs(x) > 3.6 else 1))
        for k in range(15):
            kelp(s * rnd.uniform(2.7, 4.9), rnd.uniform(.4, L - .4), .2, rnd.uniform(1.2, 3.6), 5, "qkelp" if k % 3 else "qkelp2")
        for k in range(10):                                                      # what is left of the stock, hanging in the water
            fishbody(s * rnd.uniform(2.9, 4.8), rnd.uniform(.6, L - .6), rnd.uniform(.9, 3.6), rnd.uniform(.30, .72), rnd.uniform(0, 360), rnd.uniform(-18, 18))
        fishbody(s * 3.2, 6.0 if s > 0 else 10.4, rnd.uniform(2.4, 3.2), 1.9, rnd.uniform(-30, 30) + (0 if s > 0 else 180), -6)   # one big one each side
        water_body(min(s * 1.70, s * 5.40), -.4, max(s * 1.70, s * 5.40), L + .4, .18, 4.60, .20, murk=.15)
    box(Matrix(), (-5, -L, 4.62), (5, 0, 4.66), MATS["qsurf"])
    for x, z, a, y, k in ((-2.35, 4.4, 80, 2.2, "float_man"), (2.45, 8.0, -70, 1.9, "float_man"), (-2.5, 11.6, 110, 2.5, "float_man")):
        A.corpse(k, x, z, a, y=y)
    for x in (2.9, -3.2):                                                        # sunk columns, an amphora, a bench thrown in by the river
        for k in range(3):
            cylinder(at(x + .2 * k, 5.6 + k * 1.3, .2), .20, (1.7, .8, 1.3)[k], MATS["qbone"], n=18)
    put("antique_ceramic_vase_01", at(-2.6, 7.4, .3, 40) @ RX(70), s=1.6), put("painted_wooden_bench", at(2.7, 12.6, .35, 70) @ RX(28)), A.garment(-2.2, 9.0, "clothB", y=.3, s=1.2), put("life_jacket", at(2.3, 2.6, 2.9) @ RX(20))
    for z in (2.0, 5.6, 9.2, 12.8):                                              # all the light comes out of the water
        for s in (-1, 1):
            lamp("AREA", V3(s * 3.2, 4.4, z), 150, TEAL, 1.8, aim=V3(s * 2.6, .4, z + .6))
    for z in (2.4, 5.4, 8.4, 11.4, 13.8):
        A.shaft((2.6, 4.5, z), (3.0, .4, z + .8), .3, .9, TEAL, .07), A.shaft((-3.0, 4.5, z - 1.2), (-2.6, .4, z - .4), .3, .9, TEAL, .07), lamp("AREA", V3(0, 2.45, z), 26, TEAL, 1.2, aim=V3(0, 0, z))
    for z, k in ((4.2, .5), (11.0, .35)):                                        # two emergency lamps left burning in the roof, nothing else
        box(at(0, z, 2.60), (-.14, -.05, 0), (.14, .05, .025), MATS["qledw"]), lamp("SPOT", V3(0, 2.55, z), 26 * k, (1, .93, .82), .07, aim=V3(0, 0, z + .3), angle=110, blend=.8)
    lamp("AREA", V3(0, 2.3, .5), 40, TEAL, 1.2, aim=V3(0, .2, 1.6)), glow((0, 1.9, -.9), 50, (.5, 1, .95), .3)
    # leak: a starred pane, tape over it, water across the floor
    C = at(-R + .02, 8.2, 1.35, 90)
    for k in range(15):
        a = k * .42 + rnd.uniform(-.1, .1)
        tube([C @ Vector((0, -.004, 0)), C @ Vector((.22 * math.cos(a), -.004, .22 * math.sin(a))), C @ Vector((rnd.uniform(.3, .6) * math.cos(a + .1), -.004, rnd.uniform(.3, .6) * math.sin(a + .1)))], .0035, MATS["mwhite"])
    for k in (-30, 25, 70):
        box(C @ RY(k), (-.55, -.012, -.04), (.55, -.006, .04), MATS["yellowline"])
    flat(-.4, 8.4, .004, 2.3, 4.2, "puddle"), flat(.4, 3.2, .004, 1.8, 2.8, "puddle"), flat(.1, 12.6, .004, 2.4, 3.0, "puddle"), flat(-1.2, 8.2, .005, .7, 1.4, "slimestain")
    A.corpse("sit_man", 1.15, 5.0, -90, pool=.6), drag(.1, 6.6, "drag0", .5, 8), A.shoe(-.5, 2.2), A.garment(-.9, 10.8, "mcA", s=.9), papers(.4, 11.4, .004, 4, .4), footprints([(.3, .4), (-.2, 4.0), (.5, 7.4), (-.1, 11.0), (.2, 14.6), (-2.4, 16.3), (-4.6, 16.6)])
    # old brick chamber at the end, between the reservoir stairs and the main tank
    H = 3.1
    P = lambda sd, x0, z0, x1, z1, g=(): K.slab(I.wall_frame(sd, x0, z0, x1, z1), abs(x1 - x0) if sd in "NS" else abs(z1 - z0), H, "qbrick", "mcream", 1.2, g, band="concgrey", base="black")
    I.floor(-5.2, L, 5, 18, "mdock"), I.ceiling(-5.2, L, 5, 18, H, "concbase")
    P("S", -5.2, 18, 5, 18), P("W", -5.2, L, -5.2, 18, [(1.5, 1.3, 2.2, d_steel, "qa_keep", "rustgreen")]), P("E", 5, L, 5, 18, [(1.5, 1.2, 2.15, d_steel, "ml_staff", "rustpaint")]), P("N", -5.2, L, -R - .1, L), P("N", R + .1, L, 5, L)
    box(Matrix(), (-R - .1, -L - .12, 2.72), (R + .1, -L, H), MATS["mcream"])
    staff_gauge(at(-2.35, L + .02, 0), 2.6, 3.0), sheet(at(-3.4, L + .02, 1.7), "qa_sluice3", .6), spot((-2.4, 2.9, 16.7), (-2.4, 1.9, 15.0), 70, WARM, .06, 85)
    pipe_run([(-5.0, 2.7, 17.7), (4.8, 2.7, 17.7)], .12, "rust"), pipe_run([(3.2, .1, 17.6), (3.2, 2.7, 17.6)], .10, "rustpaint"), K.valve(at(3.2, 17.45, 1.2, 180)), put("industrial_storage_cart", (3.9, 15.6, 0, 90), s=.9), put("cardboard_box_01", (-4.4, 17.4, 0, 10)), put("wooden_broom", at(1.9, 17.9, 0, 180) @ T((0, -.1, 0)) @ RX(-6)), sheet(at(.2, 18, 1.8, 180), "qa_gustav", .8, 2), letters(at(-5.18, 16.5, 2.42, 90), "MAIN TANK", .18, "mwhite", "bold", .004), letters(at(4.98, 16.5, 2.38, -90), "RESERVOIR", .18, "mwhite", "bold", .004), flat(1.0, 16.8, .004, 2.8, 1.5, "puddle")
    K.caged_bulb(at(-5.18, 15.5, 2.4, 90) @ RX(90), 14, True, (1, .15, .06)), K.tube_light(at(1.2, 16.5, H), 1.2, .8), glow((-3.4, 2.2, 16.9), 18, WARM, .2)


reg("q_tunnel", "海底玻璃隧道", room_tunnel,
    [((1.05, 1.62, 1.35), (-.55, .95, 7.4), 26), ((-1.1, 1.35, 11.0), (.85, 1.25, 4.0), 23), ((.6, 2.2, 6.15), (-.3, .7, 12.6), 21), ((4.6, 2.7, 15.4), (-1.8, .6, 17.0), 20), ((-4.7, 2.45, 17.1), (.6, .9, 14.4), 20)],
    [[-1.4, .2, 1.4, 15.2], [-4.95, 15.2, 4.8, 17.8]], [("q_hall", 0, 0, 0, 2.1), ("q_tank", -5.2, 16.5, 90, 1.3), ("basin", 5, 16.5, -90, 1.2)],
    [(3.9, 15.6, .85, "储物车上"), (1.15, 5.4, .1, "坐在玻璃边的人手旁"), (-4.4, 17.4, .45, "纸箱上")],
    [(-2.35, 15.0, "水位尺：隧道，2.6 米"), (-1.6, 8.2, "裂开的玻璃，贴着黄胶带，水从缝里渗进来"), (-2.3, 4.4, "水里漂着的人，脸朝着玻璃"), (-5.2, 16.5, "主水箱的门，水压着，打不开"), (.2, 7.4, "泥鞋印一路向南，进了主水箱那扇门")],
    [(-.4, 6.2), (.5, 10.6), (2.2, 16.6)], ["排水以后：两侧水面下降（水面高 4.6 → .3），漂着的三个人落到沙地上", "主水箱门的锁灯 (-5.2,16.5)", "通过滤池的单向门 (5,16.5)"], level=1, weather=dict(dust=.2, grime=.5, fade=.05), look=dict(target=.108, fog=.014, sat=1.18, warm=.78, black=.004), off=(8, 12), py=PY)


# ================================================================= life support, once the turbine house
def turbine(M):
    """Cast-iron water turbine of the old works: spiral case, shaft, belt wheel with six spokes."""
    lathe(M @ T((0, 0, .95)) @ RX(90) @ T((0, 0, -.35)), [(0, 0), (.95, 0), (1.05, .10), (1.05, .60), (.95, .70), (0, .70)], MATS["rustgreen"], 36)
    for k in range(16):
        a = k * math.pi / 8
        lathe(M @ T((.98 * math.cos(a), -.36, .95 + .98 * math.sin(a))) @ RX(90), [(0, .05), (.035, .035), (.04, 0)], MATS["iron"], 8)
    box(M, (-1.0, -.45, 0), (1.0, .45, .30), MATS["concgrey"], .02), box(M, (.2, -.30, 1.2), (1.5, .30, 1.85), MATS["rustgreen"], .06), cylinder(M @ T((0, .3, .95)) @ RX(90), .09, 1.9, MATS["steel"], n=16)
    W = M @ T((0, -1.35, .95)) @ RX(90)
    lathe(W, [(1.10, -.10), (1.18, -.10), (1.18, .10), (1.10, .10), (1.10, -.10)], MATS["miron"], 44), lathe(W, [(0, -.14), (.18, -.14), (.18, .14), (0, .14)], MATS["miron"], 20)
    for k in range(6):
        a = k * math.pi / 3 + .2
        tube([W @ Vector((.16 * math.cos(a), .16 * math.sin(a), 0)), W @ Vector((1.12 * math.cos(a), 1.12 * math.sin(a), 0))], .045, MATS["miron"])
    box(M, (-.25, -1.72, 0), (.25, -1.58, .95), MATS["rustgreen"], .02)


def room_ctrl():
    amats()
    H = 3.7
    W = shell(-4.8, -4, 4.8, 4, H, "qbrick", "mcream", 1.3, "mdock", {"N": [(3.5, 1.1, 2.1, d_steel, "ml_staff", "rustgreen")], "S": [(-.8, 1.2, 2.15, d_steel, "qa_keep", "rustpaint")]}, band="concgrey", ceil="concbase")
    for x in (-3.0, .2, 3.4):
        box(Matrix(), (x - .10, -4, H - .28), (x + .10, 4, H), MATS["rustpaint"], .01)
    turbine(at(-3.2, -2.3, 0, 90)), R1._arch(W("W", 1.9, 1.3), 1.4, 1.0, "mdusk"), letters(W("N", -3.0, 2.75), "BLACKWATER WATER WORKS  1868", .19, "mgold", "serif", .012)
    # the desk with the three sluices: stands and lamps painted here, the wheels are live
    C = at(1.2, -3.1)
    box(C, (-1.9, -.35, 0), (1.9, .55, .80), MATS["ironplate"], .02), mesh("desk", [(-1.9, -.42, .84), (1.9, -.42, .84), (1.9, .25, 1.06), (-1.9, .25, 1.06)], [(0, 1, 2, 3)], C, MATS["rustgreen"]), box(C, (-1.9, .25, .8), (1.9, .55, 1.62), MATS["ironplate"], .02)
    C = at(1.2, -3.1)
    for k, x in enumerate((-1.3, 0, 1.3)):
        dial(C @ T((x, .25, 1.36)), .13, 3 + 2 * k, 10 * k, "chrome"), sheet(C @ T((x, .245, 1.13)), f"qa_sluice{k + 1}", .40), cylinder(C @ T((x, -.12, .92)) @ RX(18), .05, .10, MATS["steel"], n=16), cylinder(C @ T((x + .32, -.12, .93)) @ RX(18), .025, .03, MATS["qredlamp" if k else "qgreenlamp"], n=12)
        pipe_run([(1.2 + x, .1, -3.72), (1.2 + x, 3.0, -3.72)], .07, ("copper", "rust", "rustpaint")[k])
    for k in range(6):                                                           # front: riveted doors, louvres, a kick rail
        a = -1.86 + k * .62
        box(C, (a + .02, -.372, .10), (a + .60, -.35, .74), MATS["rustgreen"], .008), box(C, (a + .50, -.392, .38), (a + .54, -.37, .50), MATS["chrome"], .004)
        for q in range(5):
            box(C, (a + .10, -.380, .16 + q * .035), (a + .44, -.370, .175 + q * .035), MATS["mblack"])
        for u, w in ((.05, .13), (.57, .13), (.05, .71), (.57, .71)):
            cylinder(C @ T((a + u, -.372, w)) @ RX(90), .009, .008, MATS["iron"], n=8)
    slope = lambda x, y: C @ T((x, y, .84 + (y + .42) * .3284)) @ RX(18.2)        # a point on the tilted desk top
    for k, x in enumerate((-1.3, 0, 1.3)):                                       # each sluice: bezel, three levers in slots, switches, two small meters
        for a, b in (((-.60, -.02), (.60, .01)), ((-.60, .60), (.60, .63)), ((-.60, 0), (-.57, .62)), ((.57, 0), (.60, .62))):
            box(slope(x, -.38), (a[0], a[1], 0), (b[0], b[1], .008), MATS["mgold"], .002)
        for q in range(3):
            L = slope(x - .46 + q * .10, -.02)
            box(L, (-.012, -.14, 0), (.012, .14, .004), MATS["mblack"]), tube([L @ Vector((0, 0, 0)), L @ Vector((0, .05 - .05 * ((q + k) % 3), .13))], .008, MATS["chrome"]), cylinder(L @ T((0, .05 - .05 * ((q + k) % 3), .13)), .018, .035, MATS[("enamelred", "mblack", "wbY")[q]], .006, 12)
        for q in range(6):
            G = slope(x + .22 + (q % 3) * .10, .10 - .09 * (q // 3))
            cylinder(G, .014, .006, MATS["chrome"], n=12), tube([G.translation, G @ Vector((0, .012 if q % 2 else -.012, .028))], .004, MATS["chrome"])
        for q in (-.44, .44):
            dial(C @ T((x + q, .25, 1.40)), .075, 1 + k, 30, "chrome"), box(C, (x + q - .10, .235, 1.16), (x + q + .10, .25, 1.24), MATS["mwhite"], .002)
        for q in range(5):
            cylinder(C @ T((x - .16 + q * .08, .25, 1.54)) @ RX(90), .012, .015, MATS[("qgreenlamp", "lamber", "qredlamp", "mblack", "mblack")[(q + k) % 5]], n=10)
    box(C, (-1.9, .22, 1.62), (1.9, .58, 1.66), MATS["mgold"], .008), put("clipboard", slope(-.62, -.24) @ T((0, 0, .012))), papers(1.9, -3.25, .93, 3, .06)
    R = C @ T((2.28, 0, 0))                                                      # strip-chart recorder beside the desk, still drawing the same curve
    box(R, (-.32, -.35, 0), (.32, .55, .95), MATS["rustgreen"], .015), box(R, (-.32, -.18, .95), (.32, .55, 1.62), MATS["ironplate"], .015), box(R, (-.27, -.20, 1.02), (.27, -.17, 1.56), MATS["mblack"]), quad(R @ T((0, -.205, 1.27)), .50, .34, "qa_curve"), tube([R @ Vector((.05, -.21, 1.50)), R @ Vector((-.10, -.22, 1.30))], .004, MATS["enamelred"]), mesh("strip", [(-.22, -.21, 1.10), (.22, -.21, 1.10), (.22, -.40, .96), (-.22, -.40, .96), (.22, -.44, .30), (-.22, -.44, .30), (.22, -.80, .02), (-.22, -.80, .02)], [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6, 7)], R, MATS["paper"]), lamp("POINT", R @ Vector((0, -.35, 1.6)), 5, WARM, .04)
    lamp("SPOT", V3(1.2, 3.3, -1.6), 170, WARM, .08, aim=V3(1.2, 1.0, -3.2), angle=95, blend=.7)
    # the paper recorder: the curve everybody could have read
    B = W("E", -1.2, 1.55)
    box(B, (-1.25, -.16, -.55), (1.25, 0, .60), MATS["mahogany"], .02), quad(B @ T((0, -.17, .04)), 2.2, .91, "qa_curve"), box(B, (-1.12, -.19, -.45), (1.12, -.165, -.42), MATS["mgold"]), spot((2.6, 3.3, -1.2), (4.8, 1.6, -1.2), 95, (1, .92, .8), .06, 80)
    mesh("paper", [(-.9, -.17, -.45), (.9, -.17, -.45), (.9, -.30, -1.0), (-.9, -.30, -1.0), (.9, -.55, -1.5), (-.9, -.55, -1.5), (.9, -1.1, -1.54), (-.9, -1.1, -1.54)], [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6, 7)], B, MATS["paper"])
    # sand filters, pumps, ozone bottles
    for x in (2.2, 3.8):
        M = at(x, 2.7)
        lathe(M, [(0, .30), (.62, .34), (.70, .55), (.70, 2.05), (.62, 2.30), (.2, 2.42), (0, 2.42)], MATS["mteal"], 36)
        for a in (45, 135, 225, 315):
            box(at(x, 2.7, 0, a), (.48, -.05, 0), (.58, .05, .5), MATS["miron"])
        lathe(M @ T((0, 0, 2.42)), [(0, .1), (.12, .1), (.12, 0)], MATS["miron"], 16), pipe_run([(x, 2.5, 2.7), (x, 3.2, 2.7), (x, 3.2, 3.8)], .07, "rustpaint"), dial(M @ T((0, -.70, 1.5)), .08, 2, 20, "chrome"), sheet(M @ T((0, -.71, 1.0)), "ml_bio", .28)
    for x, z in ((-.6, .7), (.7, .7)):
        M = at(x, z, 0, 90)
        box(M, (-.55, -.28, 0), (.55, .28, .16), MATS["concgrey"], .02), cylinder(M @ T((-.50, 0, .42)) @ RY(90), .20, .55, MATS["mcB"], n=24), cylinder(M @ T((.08, 0, .42)) @ RY(90), .25, .22, MATS["rustpaint"], n=24), pipe_run([(x, .42, z - .4), (x, .42, z - .55), (x, 3.3, z - .55)], .07, "rust")
    pipe_run([(-4.6, 3.35, .15), (4.6, 3.35, .15)], .13, "rust"), pipe_run([(-4.6, 3.1, 3.7), (4.6, 3.1, 3.7)], .08, "copper"), K.valve(at(-.6, .1, 1.5, 0)), K.valve(at(.7, .1, 1.5, 0))
    lockers(at(-4.8, 3.6, 0, 90), 4, open_=(2,)), counter(W("S", -3.4) @ T((0, -.05, 0)), 1.9, .6, .9, "bench", "bench"), put("metal_toolbox", at(-3.0, 3.6, .9, 170)), put("vintage_microscope", at(-3.8, 3.6, .9, 190)), put("industrial_storage_cart", (-1.9, 1.9, 0, 95), s=.9)
    for k in range(6):
        cylinder(at(-3.5 + k * .09, 3.45, .9), .022, .16, MATS[("vial0", "vial2", "glassm")[k % 3]], n=12)
    A.corpse("sit_worker", 4.4, 1.2, -90, pool=.7), papers(3.4, -.4, .003, 8, .5), A.garment(-1.0, -1.2, "mcB"), put("rubber_boots", (-4.4, 1.0, 0, 60)), put("oil_tin", (-1.5, -3.5)), flat(-.4, 1.8, .004, 2.8, 1.6, "puddle"), flat(-2.6, .4, .004, 2.0, 1.4, "oilspill"), A.trace(1.6, -.8, "steps", .6, 40), sheet(W("S", 1.0, 1.8), "qa_drain", .6, 2), put("fire_alarm", W("N", 4.4, 1.6), wall=True)
    tubes([(-1.4, -1.6, H, 1), (2.4, 1.0, H, .9), (-2.8, 2.2, H, .1, 0, 22)]), K.beacon(W("S", -.8, 2.5) @ RX(90), 12, (1, .3, .05), "yellowline")


reg("q_ctrl", "维生控制室", room_ctrl,
    [((4.5, 3.2, .7), (-2.0, .6, -.7), 20), ((-4.4, 3.0, 3.4), (1.6, .9, -1.2), 21), ((-1.2, 1.7, -1.1), (2.2, 1.25, -3.3), 24), ((1.6, 1.7, .6), (4.8, 1.5, -1.5), 26), ((-.4, 2.9, -3.4), (-1.6, .6, 2.2), 21)],
    [[-4.65, -3.85, 4.65, 3.85]], [("q_hall", 3.5, -4, 0), ("q_tank", -.8, 4, 180, 1.2)],
    [(-3.0, 3.5, .95, "工作台的工具箱旁"), (-1.9, 1.9, .85, "储物车上"), (3.9, 1.6, .1, "工人手边")],
    [(-.1, -3.2, "一号闸：触摸池"), (1.2, -3.2, "二号闸：兽医室地沟"), (2.5, -3.2, "三号闸：隧道"), (4.8, -1.2, "取水曲线：九月二十七日 22:10，第一个峰"), (-3.2, -2.3, "一八六八年的水轮机"), (-.8, 4, "通主水箱的门，这边打不开")],
    [(.6, -.9)], ["三只闸轮：中心 (-.1,-3.22) (1.2,-3.22) (2.5,-3.22) 高约1.0，手轮直径.34，装在控制台斜面上", "三只水位表指针", "通主水箱的单向门 (-.8,4) 宽1.2 高2.15，从主水箱一侧打开"], level=1, weather=dict(dust=.35, grime=.8, fade=.12), look=dict(target=.18, warm=1.1), off=(-2.2, 16), py=PY)
