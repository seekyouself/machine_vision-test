"""Shopping mall "Founders Arcade": an iron-and-glass arcade of 1890 with a 1998 mall fitted into it. Kit, atrium and ground floor.

All rooms share one coordinate system (x east, z south, origin at the middle of the west doors), so a door has the same x, z on both of its sides.
Upper-floor shops stand at height 0; the atrium galleries are at their true heights H2 and H3. reg() writes design/黑水市/房间/<id>.json at build time."""
import json
import math
from pathlib import Path

import aftermath as A
import bpy
import grade
import interiors as I
import rooms_look2 as LK
import rooms_dress as DR
import kit
import sets as K
import victims
from interiors import RX, RY, S, at, flat, lathe, papers, pipe_run, put, quad, tube, wall_frame, wire
from kit import MATS, RZ, T, add, box, cylinder, lamp, mesh, new_mat, plain, rnd
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont
from rooms_deep import bottles, ward_extras
from rooms_side import side_extras

OUT = Path(__file__).resolve().parent.parent / "design" / "黑水市" / "房间"
V3 = lambda x, y, z: Vector((x, -z, y))                 # game (x, height, z) -> Blender

# ================================================================= printed matter
_F = {"black": "opentype/inter/InterDisplay-Black.otf", "bold": "opentype/inter/InterDisplay-Bold.otf", "serif": "truetype/liberation/LiberationSerif-Bold.ttf", "ital": "truetype/liberation/LiberationSerif-BoldItalic.ttf",
      "mono": "truetype/jetbrains-mono/JetBrainsMono-Bold.ttf", "slab": "truetype/crosextra/Caladea-Bold.ttf", "round": "truetype/crosextra/Carlito-BoldItalic.ttf"}
_CJK = "truetype/wqy/wqy-zenhei.ttc"                                             # signs are Chinese; the Latin faces have no such glyphs
_han = lambda t: any("\u4e00" <= c <= "\u9fff" or "\uff00" <= c <= "\uffef" or c in "·—→←↓↑〇" for c in t)
_ft = lambda k, s, t="": ImageFont.truetype("/usr/share/fonts/" + (_CJK if _han(t) else _F[k]), s)
# name: (width, height, background, [(text, font, size, colour, x 0..1, y 0..1)], extras)
PRINTS = {
    "ml_shelter": (1800, 420, "#e9e4d2", [("第七号避难所", "black", 170, "#1b3f63", .5, .30), ("食物 · 医药 · 安全        克洛诺斯制药承办", "bold", 54, "#8a1f1a", .5, .68)], [("bar", 0, .82, 1, 1, "#1b3f63"), ("cross", .06, .30, .055, "#8a1f1a"), ("cross", .94, .30, .055, "#8a1f1a")]),
    "ml_safe": (900, 1300, "#16405f", [("这里", "black", 130, "#f1ead6", .5, .52), ("是安全的", "black", 130, "#f1ead6", .5, .63), ("保持冷静，不要走散。", "bold", 46, "#f1ead6", .5, .74), ("待在室内。", "bold", 46, "#f1ead6", .5, .79), ("克洛诺斯制药 ｜ 黑水市", "bold", 28, "#d9b45c", .5, .93)], [("sun", .5, .25, .15, "#d9b45c")]),
    "ml_fall": (700, 1500, "#7a2018", [("秋季", "ital", 230, "#f0dfb4", .5, .30), ("大减价", "ital", 230, "#f0dfb4", .5, .45), ("九月十二日至三十日", "bold", 60, "#e3a542", .5, .60), ("开埠拱廊", "serif", 48, "#f0dfb4", .5, .90)], [("frame", .05, "#e3a542")]),
    "ml_line": (900, 600, "#f2efe4", [("登记", "black", 104, "#111", .5, .20), ("一 姓名    二 住址", "bold", 48, "#111", .5, .44), ("三 验血    四 手环", "bold", 48, "#111", .5, .56), ("没有手环不发食物", "black", 56, "#9a1a14", .5, .82)], [("frame", .03, "#111")]),
    "ml_screen3": (900, 420, "#f2efe4", [("健康筛查", "black", 84, "#fff", .5, .20), ("三楼 →", "black", 120, "#1b3f63", .5, .64)], [("bar", 0, 0, 1, .38, "#1b3f63")]),
    "ml_tags": (900, 640, "#f2efe4", [("你是哪种颜色？", "black", 62, "#111", .5, .10), ("白色   和家人待在一起", "bold", 40, "#111", .58, .30), ("黄色   傍晚六点复查", "bold", 40, "#111", .58, .51), ("蓝色   跟引导员走", "bold", 40, "#111", .58, .72), ("不要取下手环。", "bold", 34, "#9a1a14", .5, .92)], [("bar", .055, .21, .185, .39, "#555"), ("bar", .06, .22, .18, .38, "#ffffff"), ("bar", .06, .43, .18, .59, "#d9a81c"), ("bar", .06, .64, .18, .80, "#1f56a8")]),
    "ml_dir": (700, 1100, "#1d1a16", [("楼层索引", "serif", 84, "#d9b45c", .5, .07), ("3", "serif", 130, "#d9b45c", .12, .25), ("硬币宫游戏厅\n子午线影院\n经理办公室", "bold", 44, "#e9e2cf", .58, .25), ("2", "serif", 130, "#d9b45c", .12, .50), ("露台美食广场\n罗莎琳时装   转轴唱片\n笑匣照相馆\n通往港湾广播的天桥", "bold", 36, "#e9e2cf", .60, .50), ("1", "serif", 130, "#d9b45c", .12, .77), ("哈氏百货   惠福药房\n派克父子五金\n风车玩具   翻页书店\n林氏钟表", "bold", 36, "#e9e2cf", .60, .77)], [("frame", .02, "#d9b45c")]),
    "ml_notice": (620, 800, "#efe9d8", [("通告", "black", 92, "#9a1a14", .5, .10), ("为了您的安全，\n外门已经上锁。\n\n不要拥挤在门口。\n不要在屋顶发信号。\n\n班车明早到达。", "bold", 42, "#1a1a1a", .5, .50), ("避难所管理处", "ital", 38, "#1a1a1a", .5, .90)], []),
    "ml_staff": (600, 300, "#e8e2cf", [("员工专用", "black", 84, "#9a1a14", .5, .36), ("笑一笑，您正在台上。", "round", 44, "#222", .5, .74)], [("frame", .03, "#9a1a14")]),
    "ml_security": (600, 200, "#20303c", [("保安室", "black", 96, "#e8e2cf", .5, .5)], []),
    "ml_dock": (900, 300, "#d8a21a", [("收货口 乙", "black", 120, "#111", .5, .36), ("司机请按喇叭，谢绝步行进入。", "bold", 42, "#111", .5, .76)], [("frame", .02, "#111")]),
    "ml_mission": (1000, 500, "#2a4a34", [("使命玩具", "black", 60, "#fff", .5, .5)], []),
    "ml_teddy": (700, 1000, "#e2b33a", [("赢取", "black", 200, "#a8261c", .5, .16), ("巴纳比熊", "black", 76, "#5b2a13", .5, .80), ("九月三十日开奖！", "bold", 44, "#5b2a13", .5, .89)], [("bear", .5, .48, .20, "#7a4420")]),
    "ml_book": (700, 1000, "#24344d", [("THE", "ital", 70, "#efe6cd", .5, .12), ("静静的", "serif", 150, "#efe6cd", .5, .24), ("河", "serif", 150, "#efe6cd", .5, .38), ("安·科利斯 著", "ital", 48, "#efe6cd", .5, .85), ("九月二十六日下午两点签售", "bold", 46, "#d9b45c", .5, .93)], [("waves", .60, "#87a4b8")]),
    "ml_album1": (600, 600, "#b8431d", [("静电", "black", 130, "#f3e6c6", .5, .30), ("果园", "black", 110, "#241313", .5, .48)], [("sun", .5, .80, .16, "#f3e6c6")]),
    "ml_album2": (600, 600, "#1c1f3a", [("九座桥", "ital", 100, "#d7cfe8", .5, .22), ("煤矿合唱团", "ital", 60, "#d7cfe8", .5, .88)], [("waves", .45, "#6d78c4")]),
    "ml_album3": (600, 600, "#d8d2c0", [("一元", "black", 130, "#111", .5, .40), ("汽车旅馆", "black", 150, "#b1162a", .5, .60)], [("frame", .06, "#111")]),
    "ml_film1": (680, 1000, "#0d1720", [("长", "serif", 100, "#e8dcc0", .5, .66), ("码头", "serif", 170, "#c63a22", .5, .77), ("她随潮水回来了", "bold", 32, "#e8dcc0", .5, .88)], [("sun", .5, .30, .17, "#d8b66a"), ("waves", .42, "#24485c")]),
    "ml_film2": (680, 1000, "#7d1712", [("午夜", "black", 118, "#f6e3b0", .5, .15), ("嘉年华", "black", 118, "#f6e3b0", .5, .26), ("谁也走不了。", "ital", 60, "#f6e3b0", .5, .92)], [("sun", .5, .58, .22, "#f0a22c")]),
    "ml_film3": (680, 1000, "#d6c9a6", [("火箭", "black", 150, "#123c5a", .5, .13), ("夏天", "black", 142, "#c43d1e", .5, .26), ("周日家庭场  老少皆宜", "bold", 34, "#123c5a", .5, .93)], [("sun", .5, .60, .20, "#c43d1e")]),
    "ml_menu": (1500, 420, "#2a1712", [("汉堡 2.49   薯条 1.19   奶昔 1.89", "bold", 66, "#f0dfb4", .5, .30), ("试试露台套餐  4.29", "ital", 80, "#f0b13c", .5, .70)], [("frame", .02, "#f0b13c")]),
    "ml_menu2": (1500, 420, "#123026", [("炒面盒饭 3.49   盖浇饭 2.99", "bold", 66, "#efe6cd", .5, .30), ("晚八点后买一送一", "black", 70, "#e8c14c", .5, .70)], [("frame", .02, "#e8c14c")]),
    "ml_blood": (700, 950, "#f1efe6", [("验血", "black", 100, "#1b3f63", .5, .10), ("一 坐下\n二 卷起袖子\n三 看着海报\n四 拿一块饼干", "bold", 52, "#222", .5, .40), ("一分钟就好！", "round", 58, "#9a1a14", .5, .72), ("克洛诺斯制药 关心您", "bold", 36, "#1b3f63", .5, .92)], [("bar", 0, .96, 1, 1, "#1b3f63")]),
    "ml_bio": (600, 600, "#d8a21a", [("隔离", "black", 96, "#111", .5, .72), ("仅限授权人员", "bold", 48, "#111", .5, .86)], [("tri", .5, .36, .26, "#111")]),
    "ml_power": (600, 420, "#d8a21a", [("危险", "black", 120, "#fff", .5, .22), ("480 伏", "black", 86, "#111", .5, .60), ("商场回路 甲—丁", "bold", 40, "#111", .5, .84)], [("bar", 0, 0, 1, .42, "#9a1a14")]),
    "ml_press": (700, 420, "#e8e2cf", [("压缩机", "black", 100, "#9a1a14", .5, .24), ("手、袖口和小孩\n请远离。", "bold", 48, "#222", .5, .64)], [("frame", .02, "#9a1a14")]),
    "ml_bridge": (1500, 260, "#122838", [("天桥 → 港湾广播", "bold", 72, "#e8e2cf", .5, .5)], [("bar", 0, .92, 1, 1, "#d9b45c")]),
    "ml_list": (620, 900, "#efe9d8", [("转移名单 丙", "black", 58, "#111", .5, .06)], [("rows",)]),
    "ml_graph": (800, 560, "#f1efe6", [("响应率  七号点", "bold", 44, "#1b3f63", .5, .08)], [("graph",)]),
    "ml_portrait": (600, 760, "#54606a", [], [("family",)]),
    "ml_game1": (420, 340, "#04060f", [("星际漂流", "mono", 52, "#5af0ff", .5, .22), ("投币开始", "mono", 36, "#ffd84a", .5, .80)], [("stars",)]),
    "ml_game2": (420, 340, "#120414", [("游戏结束", "mono", 58, "#ff4a4a", .5, .40), ("最高分 E.W. 98200", "mono", 32, "#e8e2cf", .5, .66)], [("stars",)]),
    "ml_cam1": (420, 320, "#20262a", [("2 号机  二楼连廊", "mono", 26, "#cfe0dc", .42, .08)], [("cctv", 1)]), "ml_cam2": (420, 320, "#20262a", [("5 号机  三楼床位", "mono", 26, "#cfe0dc", .40, .08)], [("cctv", 2)]), "ml_cam3": (420, 320, "#20262a", [("9 号机  地下大厅", "mono", 26, "#cfe0dc", .40, .08)], [("cctv", 3)]),
    "ml_crate": (600, 420, "#d8d2c0", [("克洛诺斯制药", "black", 62, "#1b3f63", .5, .20), ("七号点 / 开埠拱廊", "bold", 36, "#222", .5, .42), ("签收  九月二十八日 08:00", "mono", 38, "#9a1a14", .5, .64), ("不得与市府人员一同清点", "bold", 26, "#222", .5, .84)], [("frame", .02, "#1b3f63")]),
    "ml_tv": (1200, 420, "#0f2333", [("港湾广播", "black", 90, "#e8e2cf", .5, .34), ("第九频道", "black", 110, "#d9b45c", .5, .70)], []),
}


def make_print(name, out):
    w, h, bg, txt, ex = PRINTS[name]
    r = __import__("random").Random(name)
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    for e in ex:
        k = e[0]
        if k == "bar":
            d.rectangle([e[1] * w, e[2] * h, e[3] * w, e[4] * h], fill=e[5])
        elif k == "frame":
            b = e[1] * min(w, h)
            d.rectangle([b, b, w - b, h - b], outline=e[2], width=max(4, int(b / 3)))
        elif k == "cross":
            x, y, q = e[1] * w, e[2] * h, e[3] * w
            d.rectangle([x - q / 5, y - q / 2, x + q / 5, y + q / 2], fill=e[4]), d.rectangle([x - q / 2, y - q / 5, x + q / 2, y + q / 5], fill=e[4])
        elif k == "sun":
            x, y, q = e[1] * w, e[2] * h, e[3] * w
            for i in range(24):
                a = i * math.pi / 12
                d.line([x + q * 1.15 * math.cos(a), y + q * 1.15 * math.sin(a), x + q * (1.5 + .2 * (i % 2)) * math.cos(a), y + q * (1.5 + .2 * (i % 2)) * math.sin(a)], fill=e[4], width=max(4, w // 110))
            d.ellipse([x - q, y - q, x + q, y + q], fill=e[4])
        elif k == "waves":
            for j in range(7):
                d.line([(x, (e[1] + j * .035) * h + 10 * math.sin(x / 40 + j)) for x in range(0, w, 8)], fill=e[2], width=8)
        elif k == "tri":
            x, y, q = e[1] * w, e[2] * h, e[3] * w
            d.polygon([(x, y - q), (x + q, y + q * .75), (x - q, y + q * .75)], outline=e[4], width=26), d.ellipse([x - 18, y + q * .38, x + 18, y + q * .38 + 36], fill=e[4]), d.polygon([(x - 20, y - q * .3), (x + 20, y - q * .3), (x + 9, y + q * .28), (x - 9, y + q * .28)], fill=e[4])
        elif k == "bear":
            x, y, q = e[1] * w, e[2] * h, e[3] * w
            for a, b, s in ((-.75, -.8, .38), (.75, -.8, .38), (0, 0, 1)):
                d.ellipse([x + a * q - s * q, y + b * q - s * q, x + a * q + s * q, y + b * q + s * q], fill=e[4])
            d.ellipse([x - q * .4, y, x + q * .4, y + q * .7], fill="#d9b078")
            for a in (-.35, .35):
                d.ellipse([x + a * q - 12, y - q * .25 - 12, x + a * q + 12, y - q * .25 + 12], fill="#100")
        elif k == "rows":
            for i in range(24):
                y = 110 + i * 31
                d.text((40, y), f"{r.randrange(1000, 9999)}-C  " + r.choice("ABCDEFGHJKLMNPRSTW") + ". " + r.choice(("Alder", "Boyle", "Crane", "Dorsey", "Esposito", "Falk", "Grady", "Huang", "Ibsen", "Kowal", "Lund", "Moreno", "Novak", "Ortiz", "Pryor", "Reyes", "Stokes", "Tran", "Voight")), fill="#222", font=_ft("mono", 22))
                q = r.choice(("BLU", "WHT", "YEL", "WHT"))
                d.text((420, y), q, fill={"BLU": "#1f56a8", "YEL": "#a07a10", "WHT": "#555"}[q], font=_ft("mono", 22))
                if q == "BLU":
                    d.line([36, y + 14, 400, y + 14 + r.randrange(-3, 4)], fill="#111", width=3)
        elif k == "graph":
            d.line([90, 90, 90, 480, 740, 480], fill="#333", width=5)
            d.line([(90 + i * 65, 470 - 330 * (i / 10) ** 2.4 - r.random() * 12) for i in range(11)], fill="#a81a16", width=8), d.line([(90 + i * 65, 440 - 9 * i) for i in range(11)], fill="#1b3f63", width=6)
        elif k == "family":
            for i in range(90):
                x, y = r.randrange(-60, w), r.randrange(-60, h)
                d.ellipse([x, y, x + r.randrange(30, 260), y + r.randrange(30, 200)], outline=(80 + i // 3, 90 + i // 3, 100 + i // 3))
            for x, y, q, c in ((200, 300, 62, "#38485c"), (400, 330, 56, "#7a3f38"), (300, 470, 44, "#b98d3c")):
                d.ellipse([x - q * 1.7, y + q * 1.1, x + q * 1.7, y + q * 9], fill=c), d.rectangle([x - q * .4, y + q * .6, x + q * .4, y + q * 1.6], fill="#c79c7c"), d.ellipse([x - q * .8, y - q, x + q * .8, y + q], fill="#d2a785"), d.pieslice([x - q * .92, y - q * 1.2, x + q * .92, y + q * .7], 175, 365, fill="#2a1a12")
        elif k == "stars":
            for _ in range(80):
                x, y = r.randrange(w), r.randrange(h)
                d.rectangle([x, y, x + 3, y + 3], fill=r.choice(("#fff", "#5af", "#fa5", "#8f8")))
        elif k == "cctv":
            for i in range(9):
                d.polygon([(w * .5 - 30 - i * 24, 60 + i * 30), (w * .5 + 30 + i * 24, 60 + i * 30), (w * .5 + 54 + i * 24, 90 + i * 30), (w * .5 - 54 - i * 24, 90 + i * 30)], fill=(46 + 9 * i, 54 + 9 * i, 54 + 9 * i))
            for _ in range((2, 4, 1)[e[1] - 1]):
                x, q = r.randrange(120, 300), r.randrange(16, 30)
                y = 90 + q * 4
                d.ellipse([x - q * .5, y - q * 2.7, x + q * .5, y - q * 1.7], fill="#0c0f10"), d.polygon([(x - q, y - q * 1.6), (x + q, y - q * 1.4), (x + q * .6, y + q * 2.6), (x - q * .6, y + q * 2.6)], fill="#0c0f10")
            for y in range(0, h, 4):
                d.line([0, y, w, y], fill="#1a2022")
    for t, f, s, c, x, y in txt:
        ft = _ft(f, s, t)
        while max(d.textlength(q, font=ft) for q in t.split("\n")) > w * .94 and s > 12:
            s = int(s * .94)
            ft = _ft(f, s, t)
        d.multiline_text((x * w, y * h), t, font=ft, fill=c, anchor="mm", align="center", spacing=int(s * .35))
    im.save(out / f"{name}.jpg", quality=90)


def pr(name, emit=0.0):
    """Material of a printed sheet, drawn on first use."""
    k = name + ("_e" if emit else "")
    if k not in MATS:
        if not (I.PRINTS / f"{name}.jpg").exists():
            make_print(name, I.PRINTS)
        I.printed(k, f"{name}.jpg", .6, .8 if not emit else .5, emit=emit)
    return k


def sheet(M, name, w, tilt=0.0, curl=0.0, emit=0.0):
    """Printed sheet hung on a wall frame, centred on M."""
    k = pr(name, emit)
    if name in PRINTS:
        r = PRINTS[name][1] / PRINTS[name][0]
    else:
        im = bpy.data.images.load(str(I.PRINTS / f"{name}.jpg"), check_existing=True)
        r = im.size[1] / im.size[0]
    return quad(M @ T((0, -.008, 0)) @ RY(tilt), w, w * r, k, seg=6 if curl else 1, bend=curl)


# ================================================================= kit
GOODSC = ((.20, .045, .035), (.045, .08, .14), (.24, .17, .06), (.05, .11, .07), (.27, .25, .20), (.12, .055, .10), (.05, .12, .13), (.20, .13, .08))


def scan(name, tex, size, col, rough=(.3, .7), coat=.0, depth=1.2, keep=.0, axis=None, vary=False):
    """A scanned surface in a colour of its own: the scan gives cracks, joints, wear and relief, `col` the paint; keep = share of the scan's own colour."""
    m, n = new_mat(name)
    vec = n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeTexCoord").outputs["Object"], 1: (1 / size,) * 3}, operation="MULTIPLY").outputs[0]
    if axis:
        vec = n.new("ShaderNodeVectorRotate", {"Vector": vec, "Angle": math.pi / 2}, rotation_type=f"{axis}_AXIS").outputs[0]
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]                     # a second, turned copy in broad patches hides the repeat of the scan
    v2 = n.new("ShaderNodeVectorMath", {0: n.new("ShaderNodeVectorMath", {0: vec, 1: (-.83, -.83, .83)}, operation="MULTIPLY").outputs[0], 1: (.37, .19, .43)}, operation="ADD").outputs[0]
    patch = n.ramp(n.noise(pos, .55, 3), .49, .53)
    tx = lambda k: n.mix(patch, I.surface._tex(n, tex, k, vec), I.surface._tex(n, tex, k, v2)) if vary else I.surface._tex(n, tex, k, vec)
    raw, pos, mean = tx("Diffuse"), n.new("ShaderNodeNewGeometry").outputs["Position"], I.surface._mean(tex)
    lum = n.math("MINIMUM", n.math("POWER", n.math("DIVIDE", n.new("ShaderNodeRGBToBW", {0: raw}).outputs[0], mean), 1.35), 1.9)
    c = n.mix(1.0, (*col, 1), n.new("ShaderNodeCombineColor", {0: lum, 1: lum, 2: lum}).outputs[0], "MULTIPLY")
    if keep:
        c = n.mix(keep, c, n.mix(1.0, raw, (*(min(1, .2126 * col[0] + .7152 * col[1] + .0722 * col[2] + .02) / mean for _ in range(3)), 1), "MULTIPLY"))
    dirt = n.ramp(n.noise(pos, 1.3, 7), .42, .72)
    streak = n.ramp(n.noise(n.new("ShaderNodeVectorMath", {0: pos, 1: (3.1, 3.1, .24)}, operation="MULTIPLY").outputs[0], 1.0, 6), .50, .74)
    c = n.mix(n.math("MULTIPLY", dirt, .38), c, (.020, .016, .010, 1))
    c = n.mix(n.math("MULTIPLY", streak, .34), c, (.026, .020, .012, 1))
    r = n.new("ShaderNodeMix", {0: n.math("ADD", n.math("MULTIPLY", dirt, .7), n.math("MULTIPLY", n.new("ShaderNodeRGBToBW", {0: tx("Rough")}).outputs[0], .3)), 2: rough[0], 3: rough[1]}).outputs[0]
    nor = n.new("ShaderNodeNormalMap", {"Color": tx("nor_gl"), "Strength": depth}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": r, "Normal": nor, "Coat Weight": coat, "Coat Roughness": .2}))
    return m


def mats():
    side_extras()
    if "frame" not in MATS:
        plain("frame", (.045, .045, .05), .35, .8)
    I.polished("mterr", "terrazzo_tiles", 1.8, (.62, .56, .46), (.05, .34), .5), I.polished("mdark", "marble_01", 1.4, (.10, .11, .10), (.05, .3), .6), I.polished("mcreamst", "marble_01", 1.6, (.78, .70, .56), (.12, .45), .3)
    kit.textured("mcream", "plastered_wall_04", 2.4, (.66, .58, .44)), kit.textured("mshut", "painted_metal_shutter", 1.7, (.46, .47, .44)), kit.textured("mcarpet", "dirty_carpet", 1.6, (.50, .22, .20)), kit.textured("mcarpetb", "dirty_carpet", 1.6, (.20, .26, .40))
    kit.textured("mply", "stained_pine", 1.6, (.62, .50, .36)), kit.textured("mbrick", "red_brick_03", 1.8, (.52, .46, .42)), kit.textured("mblock", "concrete_wall_004", 2.4, (.50, .50, .46)), kit.textured("mdock", "concrete_floor_worn_001", 2.6, (.46, .45, .42), wet=.35, world=True)
    I.polished("mparq", "herringbone_parquet", 1.5, (.55, .44, .34), (.12, .5), .4), I.polished("mfloorw", "long_white_tiles", 1.6, (.70, .70, .64), (.12, .5), .2), I.polished("mchk", "checkered_pavement_tiles", 2.0, (.70, .66, .58), (.06, .4), .4)
    plain("mgold", (.55, .36, .12), .28, 1.0), plain("mblack", (.012, .012, .014), .3, coat=.4), plain("mwhite", (.60, .58, .53), .45)
    plain("mteal", (.03, .20, .20), .35, coat=.3), plain("mpink", (.42, .10, .18), .4, coat=.3), plain("mrope", (.22, .02, .03), .75), plain("mfoil", (.30, .30, .30), .25, .9), plain("mcot", (.12, .15, .09), .8), plain("mblanket", (.22, .20, .18), .95)
    # large surfaces get scans: panelled, papered, tiled and boarded walls, painted iron, board, enamelled shelving
    scan("miron", "green_metal_rust", .9, (.016, .042, .034), (.22, .5), .4, 1.6), scan("mcard", "concrete_wall_008", 1.1, (.27, .175, .095), (.7, .95), 0, 1.0)
    plain("mplas", (.52, .47, .40), .30, coat=.35)
    scan("mwallw", "peeling_painted_wall", 1.9, (.46, .47, .42), (.30, .75), .15, 1.8, .35, vary=True), scan("mwallg", "peeling_painted_wall", 1.9, (.27, .37, .30), (.28, .75), .2, 1.8, .3, vary=True), scan("mwallb", "worn_plaster_wall", 2.2, (.36, .32, .25), (.5, .9), 0, 1.2, .5, vary=True)
    scan("mtilew", "long_white_tiles", 1.5, (.44, .46, .43), (.06, .36), .4, 1.6), scan("mtilet", "long_white_tiles", 1.3, (.03, .19, .18), (.05, .32), .6, 1.6), scan("mtileg", "long_white_tiles", 1.3, (.20, .27, .17), (.06, .36), .5, 1.6)
    I.polished("mwalnut", "european_walnut_veneer_05", 1.2, (.46, .33, .22), (.14, .46), .5, "Y"), I.polished("mebony", "black_walnut_veneer_01", 1.2, (.30, .23, .19), (.10, .42), .6, "Y"), I.polished("moakb", "european_walnut_veneer_05", 1.2, (.16, .24, .32), (.16, .5), .4, "Y")
    I.wallpaper("mpapc", "wall_olive.jpg", .30, (1.15, 1.10, 1.0)), I.wallpaper("mpapr", "wall_red.jpg", .30), I.wallpaper("mpapg", "wall_green.jpg", .35, (1.4, 1.35, 1.25)), I.wallpaper("mpapb", "wall_blue.jpg", .30, (.30, .48, .72)), I.wallpaper("mpaps", "wall_sand.jpg", .35, (1.35, 1.30, 1.2))
    for i, c in enumerate(GOODSC):
        plain(f"g{i}", c, .45, coat=.15)
    for n, c, e in (("ntube_w", (1, .80, .50), 9), ("ntube_p", (1, .10, .34), 9), ("ntube_t", (.05, .9, .85), 7), ("ntube_y", (1, .56, .10), 9), ("mbulb", (1, .66, .30), 16), ("mem", (1, .82, .58), 26), ("mexit", (1, .10, .05), 5), ("mlit", (1, .72, .40), 1.1), ("mlit2", (1, .50, .20), .10), ("mdusk", (.16, .24, .40), .55), ("mfire", (1, .34, .08), 1.4), ("mlampw", (.8, .92, 1), 9)):
        plain(n, c, .4, emit=e)
    for n, c in (("wbW", (.62, .62, .60)), ("wbY", (.55, .36, .03)), ("wbB", (.03, .14, .45))):
        plain(n, c, .35, coat=.3)
    for n, c in (("mcA", (.30, .035, .04)), ("mcB", (.05, .10, .22)), ("mcC", (.40, .34, .24)), ("mcD", (.04, .13, .11)), ("mcE", (.34, .20, .05)), ("mcF", (.035, .035, .04))):
        plain(n, c, .92)
    plain("mfrost", (.62, .72, .78), .55, coat=.3), plain("mdevel", (.10, .07, .03), .03, coat=1.0), plain("fltr", (.6, .02, .01), .1, emit=1.5), plain("fltg", (.02, .4, .05), .1, emit=1.0), plain("fltb", (.02, .06, .6), .1, emit=1.5), kit.textured("mdusk2", "plastered_wall_04", 3.0, (.20, .30, .46))
    m, n = new_mat("mroofglass")                                             # sooty roof panes: the night sky glows faintly through them, sun lamps pass
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    g = n.ramp(n.noise(pos, .55, 6), .40, .68)
    lp = n.new("ShaderNodeLightPath").outputs["Is Shadow Ray"]
    em = n.new("ShaderNodeEmission", {"Color": n.mix(g, (.10, .19, .36, 1), (.012, .02, .035, 1)), "Strength": .55})
    n.surface(n.new("ShaderNodeMixShader", {0: lp, 1: em.outputs[0], 2: n.new("ShaderNodeBsdfTransparent", {"Color": (.8, .85, .9, 1)}).outputs[0]}))
    m, n = new_mat("glassm")                                                 # shop windows: mostly clear, dusty, a hint of reflection
    pos = n.new("ShaderNodeNewGeometry").outputs["Position"]
    g = n.math("ADD", .07, n.math("MULTIPLY", n.ramp(n.noise(pos, 2.4, 6), .46, .74), .20))
    n.surface(n.new("ShaderNodeMixShader", {0: g, 1: n.new("ShaderNodeBsdfTransparent", {"Color": (.80, .84, .82, 1)}).outputs[0], 2: n.new("ShaderNodeBsdfGlossy", {"Color": (.5, .5, .5, 1), "Roughness": .12}).outputs[0]}))


def group(fn, *a, **k):
    """Build something once; returns a function that stamps cheap linked copies of it."""
    old = set(bpy.data.objects)
    fn(*a, **k)
    bpy.context.view_layer.update()
    objs = [o for o in bpy.data.objects if o not in old]
    src = [(o, o.matrix_world.copy()) for o in objs]
    for o in objs:
        for c in list(o.users_collection):
            c.objects.unlink(o)

    def stamp(M):
        for o, w in src:
            c = o.copy()
            c.matrix_world = M @ w
            bpy.context.scene.collection.objects.link(c)
    return stamp


def boxes(M, items, mat):
    """Many boxes (x0, y0, z0, x1, y1, z1) as one mesh."""
    v, f = [], []
    for x0, y0, z0, x1, y1, z1 in items:
        i = len(v)
        v += [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
        f += [tuple(i + k for k in q) for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    return mesh("boxes", v, f, M, MATS[mat]) if v else None


def goods(M, w, d, h, full=.8, size=(.05, .16), mats_=None):
    """Shelf stock along x: cartons with printed labels, tins, bottles, folded packs; gaps, leaning and fallen pieces."""
    by = {}
    x = -w / 2 + rnd.uniform(.01, .06)
    names = mats_ or [f"g{i}" for i in range(8)] + ["mcard", "mcard", "mcC", "mwhite"]
    while x < w / 2 - size[0]:
        k, m = rnd.uniform(*size), rnd.choice(names)
        kind = rnd.random()
        if rnd.random() > full:
            x += k * rnd.uniform(1, 2.4)
            continue
        n = rnd.choice((1, 2, 3, 4)) if k < .14 else rnd.choice((1, 1, 2))         # the same article stands in groups
        z = min(h * .93, k * rnd.uniform(.9, 2.1))
        for q in range(n):
            if x + k > w / 2:
                break
            y0 = -d * .42 + rnd.uniform(0, .05)
            if kind < .32 and k < .15:                                              # tins and bottles
                r, zz = min(k * .48, .055), min(h * .9, max(.09, z))
                c = M @ T((x + k / 2, y0 + r, 0))
                if kind < .16:
                    cylinder(c, r, min(zz, .15), MATS[m], n=14), cylinder(c @ T((0, 0, min(zz, .15) * .25)), r + .001, min(zz, .15) * .5, MATS["paper"], n=14)
                else:
                    lathe(c, [(0, 0), (r * .8, 0), (r * .8, zz * .6), (r * .32, zz * .78), (r * .32, zz * .95), (0, zz * .95)], MATS[m], 12), cylinder(c @ T((0, 0, zz * .18)), r * .81, zz * .28, MATS["paper"], n=12)
            elif rnd.random() < .06:                                               # knocked over
                box(M @ T((x + k / 2, y0 + .06, 0)) @ RZ(rnd.uniform(-35, 35)), (-min(z, .2) / 2, -.03, 0), (min(z, .2) / 2, .05, k * .5), MATS[m], .003)
            else:
                b = min(d * .5, k * 1.1)
                by.setdefault(m, []).append((x + .004, y0, 0, x + k - .004, y0 + b, z))
                lab = "paper" if m not in ("mwhite", "mcC") else rnd.choice(("g0", "g1", "g3"))
                by.setdefault(lab, []).append((x + k * .14, y0 - .002, z * .52, x + k * .86, y0, z * .86))
                by.setdefault("mgold" if q % 2 else "ink", []).append((x + k * .14, y0 - .002, z * .16, x + k * .6, y0, z * .21))
            x += k + .006
        x += rnd.uniform(.0, .03)
    for m, b in by.items():
        boxes(M, b, m)


def _paint():
    for x, z, y in ((-.13, 0, 0), (.02, .02, 0), (.15, -.01, 0), (-.06, .01, .17), (.09, 0, .17)):
        c = T((x, z, y))
        m = rnd.choice(("mcA", "mcB", "mcE", "mteal", "mcC"))
        cylinder(c, .065, .155, MATS["mfoil"], n=18), cylinder(c @ T((0, 0, .03)), .066, .10, MATS["paper"], n=18), cylinder(c @ T((0, 0, .055)), .067, .045, MATS[m], n=18), cylinder(c @ T((0, 0, .150)), .058, .010, MATS[m], n=18)
        tube([c @ Vector((.066 * math.cos(a * .5236), -.012 - .066 * abs(math.sin(a * .5236)) * .3, .14 - .07 * math.sin(a * .5236))) for a in range(7)], .0025, MATS["steel"])


def _rope():
    for x, r, m in ((-.10, .10, "linen"), (.12, .085, "yellowline")):
        for k in range(5):
            tube([Vector((x + (r - .004 * (k % 2)) * math.cos(a * .3927), (r - .004 * (k % 2)) * math.sin(a * .3927), .016 + .026 * k)) for a in range(17)], .015, MATS[m])


def _drawers():
    box(Matrix(), (-.21, -.12, 0), (.21, .13, .33), MATS["ironplate"], .005)
    for i in range(4):
        for j in range(4):
            o = .05 if (i, j) in ((2, 1), (0, 3)) else 0
            c = T((-.155 + i * .103, -.12 - o, .015 + j * .079))
            box(c, (-.046, -.004, 0), (.046, .05, .070), MATS["mcC" if (i + j) % 3 else "mcB"], .003), box(c, (-.03, -.006, .035), (.03, -.003, .058), MATS["paper"]), cylinder(c @ T((0, -.004, .018)) @ RX(90), .006, .012, MATS["brass"], n=8)


def _buckets():
    for x, k, m in ((-.10, 3, "mfoil"), (.11, 2, "mcA")):
        for q in range(k):
            lathe(T((x, 0, .035 * q)), [(.065, 0), (.092, .17), (.097, .17), (.097, .178), (.088, .172), (.062, .008), (0, .008)], MATS[m], 20)


def _screws():
    for i in range(6):
        x, h = -.18 + i * .072, .07
        box(T((x, 0, 0)), (-.032, -.11, 0), (.032, .10, h), MATS["mcard"], .002), box(T((x, 0, 0)), (-.026, -.112, .012), (.026, -.110, .058), MATS[("paper", "mcE", "paper", "mcA")[i % 4]])
        for q in range(9 if i % 2 else 0):
            cylinder(T((x + rnd.uniform(-.022, .022), rnd.uniform(-.09, .07), h - .004)) @ RZ(rnd.uniform(0, 180)) @ RY(80), .0035, .035, MATS["brass"], n=6)
    for x in (-.12, .06):
        lathe(T((x, .03, .072)), [(0, 0), (.036, 0), (.036, .075), (.028, .085), (.028, .10), (0, .10)], MATS["glassm"], 14), cylinder(T((x, .03, .075)), .031, .055, MATS["steel"], n=12), cylinder(T((x, .03, .165)), .032, .014, MATS["mcA"], n=14)


def _fittings():
    for i in range(7):
        c = T((-.17 + (i % 4) * .11, -.05 + .12 * (i // 4), .03)) @ RZ(rnd.uniform(-30, 30))
        tube([c @ Vector(p) for p in ((-.05, 0, 0), (.02, 0, 0), (.03, .01, .01), (.03, .02, .06))], .018, MATS["copper" if i % 2 else "iron"]), cylinder(c @ T((-.055, 0, 0)) @ RY(90), .025, .018, MATS["brass"], n=8)


def _bottles():
    for i in range(6):
        x, r, h, m = -.18 + i * .072, .029, (.17, .17, .14, .14, .20, .20)[i], ("vial0", "vial0", "vial2", "vial2", "mwhite", "mwhite")[i]
        lathe(T((x, 0, 0)), [(0, 0), (r, 0), (r, h * .68), (r * .42, h * .80), (r * .42, h * .92), (0, h * .92)], MATS[m], 14), cylinder(T((x, 0, h * .90)), r * .5, h * .12, MATS["mblack" if i < 4 else "mteal"], n=12), cylinder(T((x, 0, h * .14)), r + .001, h * .42, MATS["paper"], n=14), cylinder(T((x, 0, h * .44)), r + .0015, h * .08, MATS["mcA" if i < 2 else "mteal"], n=14)


def _jars():
    for i, (x, y) in enumerate(((-.15, 0), (-.05, .02), (.05, -.01), (.15, .02), (-.10, .0), (.0, 0))):
        z = 0 if i < 4 else .085
        c = T((x, y, z))
        cylinder(c, .043, .064, MATS["mwhite"], n=18), cylinder(c @ T((0, 0, .012)), .0435, .036, MATS[("mcB", "mteal", "mpink")[i % 3]], n=18), cylinder(c @ T((0, 0, .064)), .045, .018, MATS["mgold" if i % 2 else "mcB"], n=18)


def _pills():
    for i in range(8):
        x, z = -.17 + (i % 5) * .084, .062 * (i // 5)
        c = T((x, rnd.uniform(-.02, .02), z)) @ RZ(rnd.uniform(-7, 7))
        m = ("mcB", "mcA", "mteal", "mwhite")[(i // 2) % 4]
        box(c, (-.038, -.06, 0), (.038, .05, .058), MATS["mwhite"], .002), box(c, (-.038, -.0612, .036), (.038, -.060, .058), MATS[m]), box(c, (-.028, -.0612, .012), (.012, -.060, .020), MATS["ink"])


def _tubes():
    box(Matrix(), (-.19, -.10, 0), (.19, .09, .05), MATS["mwhite"], .004), box(Matrix(), (-.19, -.102, .008), (.19, -.10, .042), MATS["mteal"])
    for i in range(9):
        c = T((-.165 + i * .041, 0, .05)) @ RX(rnd.uniform(-8, 12))
        mesh("tube", [(-.004, -.012, .012), (.004, -.012, .012), (.012, 0, .012), (0, .012, .012), (-.012, 0, .012), (-.017, 0, .13), (.017, 0, .13)], [(4, 0, 1, 2, 6, 5), (2, 3, 4, 5, 6)], c, MATS["mwhite" if i % 3 else "mpink"]), cylinder(c, .010, .014, MATS["mcA"], n=8)


def _spill():
    for _ in range(7):
        c = T((rnd.uniform(-.17, .17), rnd.uniform(-.09, .08), .024)) @ RZ(rnd.uniform(0, 360)) @ RY(90)
        cylinder(c, .023, .075, MATS[rnd.choice(("vial0", "mwhite", "vial2"))], n=12), cylinder(c @ T((0, 0, .075)), .020, .018, MATS["mwhite"], n=12)
    for _ in range(26):
        cylinder(T((rnd.uniform(-.2, .2), rnd.uniform(-.12, .1), .001)), .006, .004, MATS["mwhite"], n=8)


def _cars():
    for i, m in enumerate(("mcA", "mcE", "mteal")):
        c = T((-.15 + i * .15, 0, .022)) @ RZ(90 + rnd.uniform(-25, 25))
        box(c, (-.10, -.042, 0), (.10, .042, .042), MATS[m], .012), box(c, (-.05, -.036, .040), (.045, .036, .078), MATS["mblack"], .012), box(c, (-.043, -.034, .074), (.036, .034, .082), MATS[m], .004)
        for x in (-.062, .062):
            for y in (-.045, .033):
                cylinder(c @ T((x, y + .012, 0)) @ RX(90), .022, .014, MATS["rubber"], n=14)
        for y in (-.028, .028):
            cylinder(c @ T((-.10, y, .022)) @ RY(-90), .008, .004, MATS["mgold"], n=8)


def _blocks():
    for i, (x, y, z) in enumerate(((-.16, 0, 0), (-.07, .01, 0), (.02, 0, 0), (.12, .02, 0), (-.115, 0, .08), (-.025, 0, .08), (-.07, 0, .16))):
        c = T((x, y, z)) @ RZ(rnd.uniform(-10, 10))
        box(c, (-.04, -.04, 0), (.04, .04, .078), MATS["mply"], .004), letters(c @ T((0, -.041, .039)), "PLAYHSE"[i], .055, ("mcA", "mteal", "mcB", "mcE")[i % 4], "black", .001)


def _balls():
    for x, r, a, b in ((-.12, .10, "mcA", "mwhite"), (.09, .085, "mcB", "mcE"), (.17, .045, "mpink", "mwhite")):
        pts = lambda k: [(r * math.sin(q), r - r * math.cos(q)) for q in (i * math.pi / 12 for i in range(k, k + 5))]
        for k, m in ((0, a), (4, b), (8, a)):
            lathe(T((x, 0, 0)), pts(k), MATS[m], 22)


def _games():
    z = 0
    for i, (w, h, m) in enumerate(((.40, .055, "mcB"), (.38, .05, "mcA"), (.34, .06, "mcD"), (.30, .04, "mcE"))):
        c = T((rnd.uniform(-.02, .02), 0, z)) @ RZ(rnd.uniform(-7, 7))
        box(c, (-w / 2, -.12, 0), (w / 2, .13, h), MATS[m], .002), letters(c @ T((0, -.121, h / 2)), ("SAFARI RUN", "LIGHTHOUSE", "TREASURE!", "OWL & CO.")[i], h * .62, "mwhite" if i != 3 else "mblack", "round", .001)
        z += h


def _dolls():
    for i, (x, m) in enumerate(((-.13, "mpink"), (.0, "mcE"), (.13, "mteal"))):
        box(T((x, 0, 0)), (-.058, -.02, 0), (.058, .06, .30), MATS[m], .003), box(T((x, 0, 0)), (-.048, -.021, .03), (.048, -.018, .25), MATS["mblack"])
        c = T((x, -.028, .04))
        lathe(c, [(0, 0), (.036, .0), (.014, .10), (.018, .135), (.006, .145), (.006, .152)], MATS[("mcA", "mwhite", "mcB")[i]], 12), lathe(c @ T((0, 0, .150)), [(0, 0), (.017, .010), (.018, .026), (0, .042)], MATS["mplas"], 12), lathe(c @ T((0, .004, .162)), [(.020, 0), (.022, .018), (0, .036)], MATS[("mahogany", "mgold", "mblack")[i]], 12)


def _robots():
    for x, s, m in ((-.10, 1, "mfoil"), (.10, .85, "mcA")):
        c = T((x, 0, 0)) @ Matrix.Diagonal((s, s, s, 1))
        for q in (-.03, .03):
            box(c, (q - .018, -.03, 0), (q + .018, .03, .09), MATS["mblack"], .004), box(c, (q * 2.6 - .012, -.016, .10), (q * 2.6 + .012, .016, .20), MATS["mblack"], .004), cylinder(c @ T((q * .6, -.036, .272)) @ RX(90), .010, .006, MATS["bulb"], n=10)
        box(c, (-.06, -.04, .09), (.06, .04, .21), MATS[m], .008), box(c, (-.035, -.036, .22), (.035, .036, .30), MATS[m], .008), box(c, (-.035, -.043, .12), (.035, -.040, .17), MATS["paper"])


THEMES = {"tool": (_paint, _paint, _rope, _drawers, _buckets, _screws, _fittings, _screws), "drug": (_bottles, _jars, _pills, _tubes, _spill, _bottles, _pills), "toy": (_cars, _blocks, _balls, _games, _dolls, _robots, _games)}
_stamps = {}


def themed(kind):
    """Stock function for shelf(): stamps of 6-8 clusters that tell the trade; about a tenth of the shelf shows ordinary cartons, the rest gaps."""
    def stock(M, w, d, h, full=.8, size=None):
        n = max(1, int(w / .46))
        for i in range(n):
            if rnd.random() > full:
                continue
            f = rnd.choice(THEMES[kind])
            c = M @ T((-w / 2 + (i + .5) * w / n, 0, 0))
            if rnd.random() < .10:
                goods(c, .40, d, h, .9, (.07, .15), ["mcard", "mcC"])
                continue
            k = (f.__name__, rnd.randrange(2))
            if k not in _stamps:
                _stamps[k] = group(f)
            _stamps[k](c @ RZ(rnd.uniform(-5, 5)) @ Matrix.Diagonal((1, 1, min(1, h / .34), 1)))
    return stock


def shelf(M, w=1.8, d=.42, h=1.9, n=4, mat="mwhite", full=.75, stock=goods, size=(.05, .16), back=True):
    """Shop shelving against a wall, front -y."""
    for x in (-w / 2, w / 2 - .03):
        box(M, (x, -d, 0), (x + .03, 0, h), MATS[mat])
    if back:
        box(M, (-w / 2, -.02, 0), (w / 2, 0, h), MATS[mat])
    for i in range(n):
        z = .10 + i * (h - .15) / n
        box(M, (-w / 2, -d, z), (w / 2, 0, z + .025), MATS[mat])
        if stock and full:
            stock(M @ T((0, -d * .45, z + .025)), w - .1, d * .8, (h - .15) / n - .05, full, size)


def gondola(M, w=2.4, h=1.45, n=3, mat="mwhite", full=.7, **k):
    """Free-standing double-sided shelf along x."""
    for r in (0, 180):
        shelf(M @ RZ(r), w, .36, h, n, mat, full, **k)
    for q in (-1, 1):                                                             # end panels with a rounded cap and a steel kick plate
        box(M, (q * w / 2 - .012, -.375, .0), (q * w / 2 + .022, .375, h + .03), MATS[mat], .010), box(M, (q * w / 2 - .016, -.38, 0), (q * w / 2 + .026, .38, .11), MATS["steel"], .004)


def counter(M, w=2.4, d=.6, h=.98, body="panelwood", top="mahogany", kick="black", glass=False):
    """Shop counter, customer side -y."""
    body, top = {"mcA": "mwalnut", "mteal": "moakb", "mwhite": "mtilew"}.get(body, body), {"mteal": "mahogany", "mwhite": "mcreamst"}.get(top, top)
    box(M, (-w / 2 + .03, -d / 2 + .05, 0), (w / 2 - .03, d / 2, .1), MATS[kick])
    if glass:                                                              # lit display case
        box(M, (-w / 2, -d / 2, .1), (w / 2, d / 2, .5), MATS[body], .008), box(M, (-w / 2, d / 2 - .02, .5), (w / 2, d / 2, h), MATS[body])
        for x in (-w / 2, w / 2 - .025):
            for y in (-d / 2, d / 2 - .025):
                box(M, (x, y, .5), (x + .025, y + .025, h), MATS["mgold"])
        box(M, (-w / 2 + .01, -d / 2 + .004, .5), (w / 2 - .01, -d / 2 + .01, h), MATS["glassm"]), box(M, (-w / 2, -d / 2, .72), (w / 2, d / 2 - .03, .73), MATS["glassm"])
        for y in (-d / 2, d / 2 - .03):
            box(M, (-w / 2, y, h - .02), (w / 2, y + .03, h + .015), MATS["mgold"])
        box(M, (-w / 2 + .01, -d / 2 + .02, h - .005), (w / 2 - .01, d / 2 - .02, h + .008), MATS["glassm"])
    else:
        box(M, (-w / 2, -d / 2, .1), (w / 2, d / 2, h - .05), MATS[body], .008)
        n = max(1, round(w / .7))
        for i in range(n):
            x0, x1 = -w / 2 + (i + .08) * w / n, -w / 2 + (i + .92) * w / n
            box(M, (x0, -d / 2 - .015, .2), (x1, -d / 2, h - .15), MATS[body], .01)
        box(M, (-w / 2 - .04, -d / 2 - .05, h - .05), (w / 2 + .04, d / 2 + .02, h), MATS[top], .01)


def neon(M, s, size, mat, col, energy=14, font="round", depth=.03):
    """Tube lettering standing in M's XZ plane, readable from -y."""
    o = letters(M, s, size, mat, font, tubes=True)
    if energy:
        lamp("POINT", M @ Vector((0, -.35, 0)), energy, col, .2)
    return o


def letters(M, s, size, mat, font="serif", depth=.02, tubes=False):
    c = bpy.data.curves.new("text", "FONT")
    c.body, c.size, c.align_x, c.align_y = s, size, "CENTER", "CENTER"
    c.font = bpy.data.fonts.load("/usr/share/fonts/" + (_CJK if _han(s) else _F[font]), check_existing=True)
    c.resolution_u = 4
    if tubes:
        c.fill_mode, c.bevel_depth, c.bevel_resolution = "NONE", .011 + size * .012, 1
    else:
        c.extrude = depth
    return add("text", c, M @ RX(90), MATS[mat])


victims.POSES.update({
    "stand": dict(hip=(0, 0, 0), hips=(0, 0, .02), spine=(.02,), chest=(0, .10, 0), head=(.02, .30, 0), thighL=(-.02, 0, .06), thighR=(.05, 0, -.05), shinR=(.08,), armL=(-.10, 0, .10), foreL=(-.75, .3, 0), armR=(.05, 0, -.10), foreR=(-.18,)),
    "wave": dict(hip=(0, 0, 0), hips=(0, .1, -.03), chest=(-.03, -.12, 0), head=(-.05, -.35, .05), thighL=(-.18, 0, .08), shinL=(.25,), thighR=(.04, 0, -.05), armL=(-.05, 0, .20), foreL=(-1.5, 0, 0), armR=(-1.1, 0, -.25), foreR=(-.9,)),
    "reach": dict(hip=(0, 0, 0), hips=(0, -.1, 0), chest=(.04, .15, 0), head=(.1, .1, 0), thighL=(-.05, 0, .09), thighR=(.10, 0, -.07), shinR=(.10,), armL=(-1.35, 0, .12), foreL=(-.25,), armR=(-.25, 0, -.12), foreR=(-1.3, .5, 0)),
})


def mannequin(x, z, rot=0, pose="stand", top="mcA", low="mcF", y=0.0, bare=False, headless=False, kind="nurse", base=True, tilt=None):
    """Shop dummy: the sculpted figure in cream plastic, wearing plain cloth."""
    import numpy as np
    seed = rnd.randrange(999)
    v0, p = victims.figure(kind)[1][0][0], victims.posed(kind, pose, seed)[0]
    idx = victims.figure(kind)[1][0][4]
    top_ = float(v0[:, 1].max())
    me = bpy.data.meshes.new("mannequin")
    f = idx
    c = v0[idx].mean(1) / top_
    if headless:
        f, c = idx[c[:, 1] < .865], c[c[:, 1] < .865]
    me.from_pydata(p.tolist(), [], f.tolist())
    for m in ("mplas", top, low):
        me.materials.append(MATS[m])
    s = np.zeros(len(f), int)
    if not bare:
        s[(c[:, 1] > .52) & (c[:, 1] < .835) & (abs(c[:, 0]) < .22)] = 1
        s[(c[:, 1] > .09) & (c[:, 1] <= .52) & (abs(c[:, 0]) < .125)] = 2
    me.polygons.foreach_set("material_index", s.astype(np.int32))
    me.polygons.foreach_set("use_smooth", [True] * len(f))
    M = at(x, z, y + (.02 if base else 0), rot) @ (tilt or Matrix())
    o = add("mannequin", me, M)
    if base:
        cylinder(at(x, z, y), .20, .018, MATS["chrome"], n=28)
    return o


def lying_mannequin(x, z, rot=0, y=0.0, **k):
    return mannequin(x, z, rot, k.pop("pose", "stand"), y=y, base=False, tilt=T((0, 0, .13)) @ RX(-90 if rnd.random() < .5 else 90) @ T((0, 0, -.85)), **k)


def rack(M, w=1.4, h=1.35, n=16, mats_=("mcA", "mcB", "mcC", "mcD", "mcE", "mcF"), long=.8):
    """Clothes rail with hanging garments, along x."""
    for x in (-w / 2, w / 2):
        tube([M @ Vector((x, 0, 0)), M @ Vector((x, 0, h))], .014, MATS["chrome"]), tube([M @ Vector((x, -.24, .02)), M @ Vector((x, .24, .02))], .014, MATS["chrome"])
    tube([M @ Vector((-w / 2, 0, h)), M @ Vector((w / 2, 0, h))], .014, MATS["chrome"])
    for i in range(n):
        if rnd.random() < .16:
            continue
        G = M @ T((-w / 2 + (i + .7) * w / (n + .4), 0, h - .06)) @ RZ(rnd.uniform(-9, 9))
        L, k = long * rnd.uniform(.8, 1.1), rnd.uniform(.9, 1.1)
        v, e = [], []
        for z, a, t in ((0, .06, .012), (-.05, .19, .022), (-.10, .23, .03), (-.35, .17, .035), (-L, .21, .05)):
            v += [(-t, -a * k, z), (t, -a * k, z), (t * 1.3, 0, z), (t, a * k, z), (-t, a * k, z), (-t * 1.3, 0, z)]
        for j in range(4):
            e += [(j * 6 + q, j * 6 + (q + 1) % 6, j * 6 + 6 + (q + 1) % 6, j * 6 + 6 + q) for q in range(6)]
        mesh("cloth", v, e, G, MATS[rnd.choice(mats_)], True)
        tube([G @ Vector((0, 0, 0)), G @ Vector((0, 0, .06))], .003, MATS["steel"])


def cot(M, mat="mcot", blanket=None, pillow=True):
    """Folding camp bed, head +y, 0.72 x 1.95."""
    for y in (-.75, 0, .75):
        for s in (-1, 1):
            tube([M @ Vector((-.34 * s, y, 0)), M @ Vector((.34 * s, y, .40))], .012, MATS["tubing"])
    for x in (-.36, .36):
        tube([M @ Vector((x, -.97, .42)), M @ Vector((x, .97, .42))], .016, MATS["tubing"])
    n = 8
    mesh("canvas", [((i / n - .5) * .72, y, .42 - .05 * math.sin(math.pi * i / n)) for i in range(n + 1) for y in (-.95, .95)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], M, MATS[mat], True)
    if pillow:
        box(M @ T((0, .72, .40)) @ RX(6), (-.22, -.14, 0), (.22, .14, .09), MATS["linen"], .04)
    if blanket:
        o = A.garment(0, 0, blanket, 0, s=1.7)
        o.matrix_world = M @ T((rnd.uniform(-.08, .08), -.25, .40)) @ RZ(rnd.uniform(-12, 12) + 90)


def table(M, w=1.8, d=.74, h=.73, cloth=None):
    """Folding table."""
    box(M, (-w / 2, -d / 2, h - .035), (w / 2, d / 2, h), MATS["formica"], .006)
    for s in (-1, 1):
        for y in (-d / 2 + .08, d / 2 - .08):
            tube([M @ Vector((s * (w / 2 - .12), y, 0)), M @ Vector((s * (w / 2 - .12), y, h - .03))], .014, MATS["tubing"])
        tube([M @ Vector((s * (w / 2 - .12), -d / 2 + .08, .12)), M @ Vector((s * (w / 2 - .12), d / 2 - .08, .12))], .012, MATS["tubing"])
    if cloth:
        box(M, (-w / 2 - .01, -d / 2 - .012, .10), (w / 2 + .01, -d / 2 - .004, h + .002), MATS[cloth]), box(M, (-w / 2 - .01, -d / 2 - .01, h), (w / 2 + .01, d / 2 + .01, h + .004), MATS[cloth])


def chairs(pts, name="plastic_monobloc_chair_01"):
    for p in pts:
        if len(p) > 3 and p[3]:
            A.drop(name, p[0], p[1], p[2], (90, 0))
        else:
            put(name, (p[0], p[1], 0, p[2]))


def rope(points, h=.95):
    """Queue barrier: brass posts and red rope through floor points."""
    for x, z in points:
        lathe(at(x, z), [(0, 0), (.16, 0), (.16, .015), (.05, .035), (.022, .05), (.022, h - .06), (.04, h - .04), (.04, h - .01), (0, h + .02)], MATS["mgold"], 16)
    for (a, b), (c, d) in zip(points, points[1:]):
        tube([V3(a, h - .06, b), V3(c, h - .06, d)], .018, MATS["mrope"], sag=.17)


def band(x, z, col="B", y=0.0, rot=None):
    """A cut wristband: W, Y or B."""
    n, r = 14, .032
    v = [(r * math.cos(.5 + 5.6 * i / n) * (1 + .3 * i / n), r * math.sin(.5 + 5.6 * i / n), h) for i in range(n + 1) for h in (.002, .020)]
    mesh("band", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], at(x, z, y, rnd.uniform(0, 360) if rot is None else rot), MATS["wb" + col])


def crate(x, z, rot=0, y=0.0, w=.62, d=.42, h=.38, mat="mwhite", label=True, lid=True):
    """Company supply box, dated the morning before anybody fell ill."""
    M = at(x, z, y, rot)
    box(M, (-w / 2, -d / 2, 0), (w / 2, d / 2, h), MATS[mat], .015)
    if lid:
        box(M, (-w / 2 - .012, -d / 2 - .012, h - .06), (w / 2 + .012, d / 2 + .012, h + .012), MATS["mteal"], .012)
    else:
        box(M, (-w / 2 + .02, -d / 2 + .02, h - .10), (w / 2 - .02, d / 2 - .02, h + .002), MATS["hole"])
    if label:
        for a in (0, 180):
            sheet(M @ RZ(a) @ T((0, -d / 2, h * .46)), "ml_crate", min(w * .8, h * 1.0))
    return y + h


def tape(a, b, h=1.0, mat="yellowline", sag=.05):
    """Barrier tape between two points."""
    n, A_, B_ = 10, V3(a[0], h, a[1]), V3(b[0], h, b[1])
    v = []
    for i in range(n + 1):
        t = i / n
        p = A_.lerp(B_, t) - Vector((0, 0, sag * 4 * t * (1 - t)))
        k = .035 * math.cos(3 * t * math.pi)
        v += [tuple(p + Vector((0, 0, .035))), tuple(p - Vector((.02 * math.sin(9 * t), k * .4, .035)))]
    mesh("tape", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], Matrix(), MATS[mat])


def shutter(F, w, h, down=1.0, mat="mshut", box_=True, dent=0.0):
    """Roller shutter seen from -y; down = how much of the opening it covers."""
    n, z0 = max(1, int(h * down / .09)), h * (1 - down)
    v, f = [], []
    for i in range(n + 1):
        z = h - i * (h - z0) / n
        for y in (0, -.022):
            q = dent * math.exp(-((z - h * .4) / .5) ** 2)
            v += [(-w / 2, y, z), (0, y + q, z), (w / 2, y, z)]
        if i < n:
            v2 = 6 * i
            for k in (0, 1):
                f += [(v2 + k, v2 + k + 1, v2 + 4 + k, v2 + 3 + k), (v2 + 3 + k, v2 + 4 + k, v2 + 7 + k, v2 + 6 + k)]
    mesh("shutter", v, f, F @ T((0, .06, 0)), MATS[mat])
    box(F, (-w / 2, .02, z0 - .02), (w / 2, .08, z0 + .06), MATS["ironplate"])
    for s in (-1, 1):
        box(F, (s * w / 2 - .035, -.02, 0), (s * w / 2 + .035, .10, h), MATS["ironplate"])
    if box_:
        box(F, (-w / 2 - .05, -.10, h), (w / 2 + .05, .14, h + .34), MATS["ironplate"], .02)


def planter(x, z, w=1.8, d=.7, dead=True, rot=0):
    M = at(x, z, 0, rot)
    box(M, (-w / 2, -d / 2, 0), (w / 2, d / 2, .46), MATS["mdark"], .02), box(M, (-w / 2 - .03, -d / 2 - .03, .42), (w / 2 + .03, d / 2 + .03, .50), MATS["mcreamst"], .012), box(M, (-w / 2 + .06, -d / 2 + .06, .46), (w / 2 - .06, d / 2 - .06, .505), MATS["earth"])
    for k in range(int(w / .55)):
        put(rnd.choice(("fern_02", "nettle_plant", "weed_plant_02")) if not dead else rnd.choice(("fern_02", "dry_branches_medium_01")), M @ T((-w / 2 + .3 + k * .55, rnd.uniform(-.1, .1), .5)) @ RZ(rnd.uniform(0, 360)), s=.5)


def globe(M, lit=True, energy=0, r=.11):
    """Opal globe lamp centred on M."""
    lathe(M, [(r * math.sin(a), -r * math.cos(a)) for a in (i * math.pi / 10 for i in range(11))], MATS["opal" if lit else "opaloff"], 16)
    if energy:
        lamp("POINT", M @ Vector((0, 0, -r - .15)), energy, (1, .64, .32), .1)


def flood(x, z, rot=0, aim=None, energy=700, h=1.9, col=(1, .84, .62), y=0.0, angle=95):
    """Work lamp on a tripod, facing -y at rot 0; aim is a game point (x, h, z)."""
    M = at(x, z, y, rot)
    for a in range(3):
        tube([M @ Vector((0, 0, .9)), M @ Vector((.45 * math.cos(a * 2.094), .45 * math.sin(a * 2.094), .02))], .012, MATS["yellowline"])
    tube([M @ Vector((0, 0, .9)), M @ Vector((0, 0, h))], .014, MATS["steel"])
    for s in (-.19, .19):
        G = M @ T((s, -.02, h)) @ RX(-14)
        box(G, (-.15, 0, -.11), (.15, .12, .11), MATS["yellowline"], .01), box(G, (-.13, -.008, -.09), (.13, 0, .09), MATS["mem" if energy else "tubeoff"])
    if energy:
        lamp("SPOT", M @ Vector((0, -.14, h)), energy, col, .10, aim=V3(*aim) if aim else M @ Vector((0, -5, .4)), angle=angle, blend=.55)


def fill(x0, z0, x1, z1, H, k=1.1, col=(.74, .84, 1.0)):
    """Weak overhead light, so that corners keep their shapes."""
    o = lamp("AREA", V3((x0 + x1) / 2, H - .12, (z0 + z1) / 2), k * (x1 - x0) * (z1 - z0), col, (x1 - x0) * .85, aim=V3((x0 + x1) / 2, 0, (z0 + z1) / 2))
    o.data.shape, o.data.size_y = "RECTANGLE", (z1 - z0) * .85
    o.visible_camera = o.visible_glossy = False


def joinery(F, L_, H, gaps, lower, split, base, seed):
    """What keeps a wall from being a plain sheet: skirting, cornice and raised panels in the shops, conduits and bumper rails in the back rooms."""
    r = __import__("random").Random(seed)                                        # own dice: the shared ones place the furniture
    cut, x = [], 0.0
    for g in sorted(gaps, key=lambda g: g[0]):
        cut.append((x, g[0] - g[1] / 2 - .14)), (x := g[0] + g[1] / 2 + .14)
    cut.append((x, L_))
    cut = [(a, b) for a, b in cut if b - a > .3]
    fine = lower in ("panelwood", "mahogany", "mcreamst", "mtilet", "mwalnut", "mebony", "moakb", "mdark")
    if fine:
        m = {"panelwood": "mahogany", "mahogany": "mahogany", "mebony": "mebony", "mwalnut": "mwalnut", "moakb": "moakb", "mtilet": "mahogany"}.get(lower, "mcreamst")
        I.moulding(F, 0, L_, H - .20, ((.05, .03), (.06, .06), (.09, .11)), m)
        for a, b in cut:
            n = max(1, round((b - a) / 1.15))
            w = (b - a) / n
            I.moulding(F, a, b, H - .52, ((.03, .02), (.025, .035)), m), I.moulding(F, a, b, 0, ((.13, .022), (.02, .03)), base if base in MATS else "black"), I.moulding(F, a, b, split - .02, ((.025, .02), (.035, .045), (.02, .03)), m)
            for i in range(n):
                u, v = a + i * w + .09, a + (i + 1) * w - .09
                for z0_, z1_, d in ((split + .14, H - .64, .020), (.24, split - .12, .016))[lower == "mtilet" and 2 or 0:]:
                    if v - u > .25 and z1_ - z0_ > .3:
                        boxes(F, [q for k, dd in ((0, d), (.012, d + .014)) for w_ in ((.045, .018)[k > 0],) for q in ((u + k, -dd, z0_ + k, v - k, 0, z0_ + k + w_), (u + k, -dd, z1_ - k - w_, v - k, 0, z1_ - k), (u + k, -dd, z0_ + k, u + k + w_, 0, z1_ - k), (v - k - w_, -dd, z0_ + k, v - k, 0, z1_ - k))], m)
        return
    for a, b in cut:
        box(F, (a, -.035, .82), (b, 0, .96), MATS["stainless" if lower in ("mtilew", "stainless", "tilesq") else "ironplate"], .008), I.moulding(F, a, b, 0, ((.10, .02), (.03, .035)), "black")
        z = min(H - .35, 2.55)
        for k in range(r.choice((1, 2, 3))):
            tube([F @ Vector((a, -.045, z + k * .055)), F @ Vector((b, -.045, z + k * .055))], .016, MATS[r.choice(("steel", "steel", "rust"))])
        for u in [a + .25 + i * 1.3 for i in range(int((b - a) / 1.3) + 1) if a + .25 + i * 1.3 < b]:
            box(F, (u - .02, -.07, z - .03), (u + .02, 0, z + .16), MATS["steel"], .004)
        if b - a > 1.6:
            u = r.uniform(a + .4, b - .4)
            box(F, (u - .13, -.13, 1.25), (u + .13, 0, 1.62), MATS[r.choice(("ironplate", "bluemetal", "mwhite"))], .012), tube([F @ Vector((u, -.05, 1.62)), F @ Vector((u, -.05, z))], .014, MATS["steel"]), box(F, (u + .05, -.145, 1.38), (u + .09, -.13, 1.50), MATS["black"], .004)


# ---------------------------------------------------------------- the old building: ceilings, floors, inserted rooms
def period_ceiling(x0, z0, x1, z1, h, kind="beam", mat="mcream", seed=0, holes=()):
    """A ceiling of the 1890 arcade, never a modern grid: beams and plaster, plaster coffers, pressed tin, or brick vaults on iron."""
    r = __import__("random").Random(f"{x0}{z1}{kind}{seed}")
    W_, D_ = x1 - x0, z1 - z0
    long_x = W_ >= D_
    I.ceiling(x0, z0, x1, z1, h, mat)
    for s in "NSWE":                                                                  # coving all round
        F = wall_frame(s, x0, z0, x1, z1)
        L_ = (x1 - x0) if s in "NS" else (z1 - z0)
        for q, dy, dz in ((.10, .10, .0), (.07, .055, .10), (.045, .02, .175)):
            box(F, (-.1, dy - q, h - .22 + dz), (L_ + .1, dy, h - .22 + dz + q * .6 + .03), MATS["mcreamst" if kind != "vault" else "concbase"], .012)
    n = max(2, int((W_ if long_x else D_) / 1.9))
    step = (W_ if long_x else D_) / n
    if kind in ("beam", "vault"):
        bm = {"beam": "panelwoodH", "vault": "miron"}[kind]
        dep = .26 if kind == "beam" else .20
        for i in range(n + 1):
            t = (x0 if long_x else z0) + i * step
            A_ = at(t, (z0 + z1) / 2, h - dep) if long_x else at((x0 + x1) / 2, t, h - dep)
            w2 = (D_ if long_x else W_) / 2 + .1
            box(A_, (-.085, -w2, 0), (.085, w2, dep), MATS[bm], .012)
            if kind == "beam":
                box(A_, (-.115, -w2, -.03), (.115, w2, .02), MATS["panelwood"], .01)
                for q in (-w2 + .5, 0, w2 - .5):
                    box(A_ @ T((0, q, .02)), (-.12, -.055, 0), (.12, .055, dep - .04), MATS["miron"], .006)
            else:
                for q in (-w2 + .4, w2 - .4):
                    box(A_ @ T((0, q, .01)), (-.13, -.07, 0), (.13, .07, dep - .02), MATS["ironplate"], .008)
        if kind == "vault":
            for i in range(n):
                t = (x0 if long_x else z0) + (i + .5) * step
                m = 7
                for j in range(m):
                    a0, a1 = math.pi * j / m, math.pi * (j + 1) / m
                    rr, dd = step / 2 - .09, .34
                    p0, p1 = (-math.cos(a0) * rr, dd * math.sin(a0)), (-math.cos(a1) * rr, dd * math.sin(a1))
                    A_ = at(t + p0[0], (z0 + z1) / 2, h - dd + p0[1]) if long_x else at((x0 + x1) / 2, t + p0[0], h - dd + p0[1])
                    ln = math.dist(p0, p1)
                    ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
                    M_ = (A_ @ RY(-ang)) if long_x else (A_ @ RZ(90) @ RY(-ang))
                    w2 = (D_ if long_x else W_) / 2 + .05
                    box(M_, (0, -w2, -.09), (ln, w2, 0), MATS["mbrick"], .008)
    elif kind == "coffer":
        nx, nz = max(2, int(W_ / 1.6)), max(2, int(D_ / 1.6))
        wx, wz = W_ / nx, D_ / nz
        for i in range(nx):
            for j in range(nz):
                C_ = at(x0 + (i + .5) * wx, z0 + (j + .5) * wz, h - .20)
                for q, dz in ((.065, 0), (.04, .07), (.022, .125)):
                    box(C_, (-wx / 2 + q, -wz / 2 + q, dz), (wx / 2 - q, wz / 2 - q, dz + .055), MATS[mat], .014)
                box(C_, (-wx / 2 + .14, -wz / 2 + .14, .185), (wx / 2 - .14, wz / 2 - .14, .20), MATS[mat], .01)
                if r.random() < .3:
                    lathe(C_ @ T((0, 0, .17)), [(0, .03), (.10, .035), (.17, .01), (.19, 0)], MATS[mat], 20)
        for i in range(nx + 1):
            box(at(x0 + i * wx, (z0 + z1) / 2, h - .21), (-.075, -D_ / 2, 0), (.075, D_ / 2, .21), MATS[mat], .012)
        for j in range(nz + 1):
            box(at((x0 + x1) / 2, z0 + j * wz, h - .21), (-W_ / 2, -.075, 0), (W_ / 2, .075, .21), MATS[mat], .012)
    else:
        nx, nz = max(2, round(W_ / .62)), max(2, round(D_ / .62))
        wx, wz = W_ / nx, D_ / nz
        for i in range(nx):
            for j in range(nz):
                C_ = at(x0 + (i + .5) * wx, z0 + (j + .5) * wz, h - .055)
                box(C_, (-wx / 2, -wz / 2, .03), (wx / 2, wz / 2, .055), MATS["miron"], .004)
                box(C_, (-wx / 2 + .07, -wz / 2 + .07, .012), (wx / 2 - .07, wz / 2 - .07, .034), MATS["miron"], .02)
                lathe(C_ @ T((0, 0, .004)), [(0, 0), (.09, .004), (.12, .022), (.115, .03), (.08, .016), (0, .012)], MATS["miron"], 16)
        for i in range(nx + 1):
            box(at(x0 + i * wx, (z0 + z1) / 2, h - .062), (-.022, -D_ / 2, 0), (.022, D_ / 2, .03), MATS["miron"], .005)
        for j in range(nz + 1):
            box(at((x0 + x1) / 2, z0 + j * wz, h - .062), (-W_ / 2, -.022, 0), (W_ / 2, .022, .03), MATS["miron"], .005)
    for _ in range(int(W_ * D_ / 14) + 1):                                            # water came through from the floor above
        flat(r.uniform(x0 + .6, x1 - .6), r.uniform(z0 + .6, z1 - .6), h - (.28 if kind in ("beam", "vault") else .215 if kind == "coffer" else .075), r.uniform(.7, 1.8), r.uniform(.6, 1.6), "damp", r.uniform(0, 90))
    for x, z in holes:
        box(at(x, z, h - .02), (-.55, -.42, 0), (.55, .42, .14), MATS["hole"])
        for k in range(9):
            box(at(x, z, h + .02), (-.55, -.40 + k * .09, 0), (.55, -.36 + k * .09, .02), MATS["bench"], .004)


PERIOD_FLOOR = {"lino": "mchk", "linobrown": "floorwood"}
INSERT_OLD = {"mtilew": "mbrick", "mwhite": "mbrick", "stainless": "mbrick", "mfloorw": "mbrick"}


def insert_rail(F, L_, h, mat="stainless", old="mbrick"):
    """Head of a partition built into the old hall after the flood: capping, a gap above, patched joints."""
    box(F, (-.02, -.035, h - .05), (L_ + .02, .17, h + .02), MATS[mat], .01)
    r = __import__("random").Random(f"{L_}{h}{old}")
    for _ in range(max(2, int(L_ / 2.2))):
        x = r.uniform(.3, max(.4, L_ - .9))
        box(F, (x, -.025, h - r.uniform(.1, .5)), (x + r.uniform(.3, .8), .03, h + r.uniform(.05, .3)), MATS["mply"], .008)


def shell(x0, z0, x1, z1, H, lower, upper=None, split=1.1, fl="lino", gaps=None, band=None, ceil=True, cmat="ceil", missing=.10, base="black", insert=False, kind=None):
    """Plain shop box: floor, ceiling grid and four walls. gaps = {"N": [(x or z of the middle, width, height, kind, ...)]}.
    Returns W(side, x or z, height): a frame on that wall, looking into the room."""
    # shop walls by trade: what was one flat colour is now veneer, tile, paper or peeling oil paint
    d = __import__("random").Random(f"{x0}{z0}{x1}{H}{lower}{fl}")
    if upper in ("mcream", "paintcream", "mcD") and lower not in ("mfloorw", "qbrick", "tilesq"):
        upper = {"mteal": "mpaps", "mcA": "mpapr", "mblack": "mpapg", "mcB": "mpapb", "panelwood": "mpapc", "mcreamst": "mpaps", "mwhite": "mwallg"}.get(lower) or d.choice(("mpapc", "mpaps"))
    elif upper == "mwhite":
        upper = d.choice(("mwallw", "mwallg"))
    elif upper in ("mcream",):
        upper = "mwallb"
    lower = {"mwhite": "mtilew", "mteal": "mtilet", "mblack": "mebony", "mcA": "mwalnut", "mcB": "moakb", "mcream": "mwalnut"}.get(lower, lower)
    F = {s: wall_frame(s, x0, z0, x1, z1) for s in "NSWE"}
    u = {"N": lambda p: p - x0, "S": lambda p: x1 - p, "W": lambda p: z1 - p, "E": lambda p: p - z0}
    G = {s: [(u[s](g[0]), *g[1:]) for g in v] for s, v in (gaps or {}).items()}
    fl = PERIOD_FLOOR.get(fl, fl)                                                 # an 1890 arcade has no sheet vinyl
    PH = min(2.35, H - .55)                                                       # head of a partition built in after the flood
    if insert:
        I.floor(x0, z0, x1, z1, "mchk")                                           # the old floor shows round the new one
        I.floor(x0 + .34, z0 + .34, x1 - .34, z1 - .34, fl)
        upper, split = INSERT_OLD.get(lower, "mbrick"), PH
    else:
        I.floor(x0, z0, x1, z1, fl)
    for s in "NSWE":
        L_ = x1 - x0 if s in "NS" else z1 - z0
        K.slab(F[s], L_, H + (.5 if ceil else 0), lower, upper, split, G.get(s, ()), band=None if insert else band, base=base)
        joinery(F[s], L_, PH if insert else H, G.get(s, ()), lower, split, base, f"{x0}{z0}{H}{s}{lower}")
        if insert:
            insert_rail(F[s], L_, PH, "stainless" if lower in ("mtilew", "mwhite", "mfloorw") else "miron", upper)
    if ceil is True or insert:
        period_ceiling(x0, z0, x1, z1, H, kind or ("beam" if (x1 - x0) * (z1 - z0) > 34 else "coffer"), cmat if cmat != "ceil" else "mcream")
    elif ceil:
        period_ceiling(x0, z0, x1, z1, H, kind or "tin", ceil)
    fill(x0, z0, x1, z1, H)
    return lambda side, p, h=0.0: F[side] @ T((u[side](p), 0, h))


hole = lambda F, w, h: K.door_open(F, w, h, 1.2, "mblack")                    # for live props: the opening only


def d_glass(F, w, h, lit=None, ajar=0):
    """Aluminium shop door, single leaf."""
    for s in (-1, 1):
        box(F, (s * w / 2 - .035, -.02, 0), (s * w / 2 + .035, .10, h), MATS["frame"], .004)
    box(F, (-w / 2, -.02, h), (w / 2, .10, h + .07), MATS["frame"], .004)
    box(F, (-w / 2, 1.0, 0), (w / 2, 1.05, h), MATS[lit or "black"])
    G = F @ T((-w / 2, .04, 0)) @ RZ(ajar) @ T((w / 2, 0, 0))
    for lo, hi in (((-w / 2, 0), (w / 2, .22)), ((-w / 2, h - .1), (w / 2, h)), ((-w / 2, 0), (-w / 2 + .08, h)), ((w / 2 - .08, 0), (w / 2, h)), ((-w / 2, .98), (w / 2, 1.05))):
        box(G, (lo[0], 0, lo[1]), (hi[0], .04, hi[1]), MATS["frame"], .004)
    box(G, (-w / 2, .016, .2), (w / 2, .022, h - .05), MATS["glassm"]), box(G, (-w / 2 + .1, -.05, 1.0), (w / 2 - .1, -.02, 1.035), MATS["chrome"])


def d_steel(F, w, h, sign=None, mat="bluemetal"):
    I.door_metal(F, w, h, None, mat)
    if sign:
        sheet(F @ T((0, 0, 1.58)), sign, .5)


def d_shut(F, w, h):
    shutter(F, w, h, 1.0)


# ================================================================= registration
META, OFF = {}, {}
JS = {}


def reg(rid, name, fn, cams, walk, doors, items=(), examine=(), enemies=(), live=(), floory=None, js="0", weather=None, look=None, off=(0, 0), level=1, py="rooms_mall.py", extra=None):
    """Rooms may be written around their own origin; `off` moves the finished set, its cameras and data into mall coordinates."""
    ox, oz = off
    r2 = lambda v: round(v, 2)
    l2 = LK.L2.get(rid, {})
    cams = l2.get("cams") or cams
    key = rid + ("_" if rid[-1].isdigit() else "")                                # camera names are the room key plus a number
    for i, c in enumerate(cams):
        p, t, lens, *roll = c
        I.CAMERAS[f"{key}{i + 1}"] = ((p[0] + ox, p[1], p[2] + oz), (t[0] + ox, t[1], t[2] + oz), lens, *roll)
    I.WALK[rid] = [[r2(a + ox), r2(b + oz), r2(c + ox), r2(d + oz)] for a, b, c, d in walk]
    if floory:
        I.FLOOR_Y[rid] = (lambda x, z: floory(x - ox, z - oz)) if (ox or oz) else floory
    I.WEATHER[rid] = weather or dict(dust=.45, grime=.55, fade=.15)
    grade.LOOKS[key] = dict(target=.17, fog=.008, sat=1.0, black=.011, warm=1.1) | (look or {}) | l2.get("look", {})
    data = {"id": rid, "name": name, "level": level, "walk": I.WALK[rid], "floorY": js,
            "doors": [dict(to=d[0], x=r2(d[1] + ox), z=r2(d[2] + oz), yaw=d[3], w=d[4] if len(d) > 4 else 1.1) for d in doors],
            "cams": [dict(id=f"{key}{i + 1}", pos=[r2(v) for v in I.CAMERAS[f"{key}{i + 1}"][0]], look=[r2(v) for v in I.CAMERAS[f"{key}{i + 1}"][1]], lens=c[2]) for i, c in enumerate(cams)],
            "items": [dict(x=r2(a + ox), z=r2(b + oz), h=h, where=w) for a, b, h, w in items], "examine": [dict(x=r2(a + ox), z=r2(b + oz), what=w) for a, b, w in examine],
            "enemies": [dict(x=r2(a + ox), z=r2(b + oz)) for a, b in enemies], "live": list(live), "look": grade.LOOKS[key], "py": py}
    if extra:
        data.update(extra)
    if l2.get("done"):
        data["look2"] = True
    META[rid], OFF[rid] = data, off

    def build():
        _stamps.clear()
        mats()
        fn()
        DR.dress(rid)
        LK.rig(rid, V3)
        if ox or oz:                                                              # lamps get their aim after placing: settle first
            bpy.context.view_layer.update()
            for o, w in [(o, o.matrix_world.copy()) for o in bpy.context.scene.collection.all_objects if o.parent is None]:
                o.matrix_world = T(V3(ox, 0, oz)) @ w
        text_ = json.dumps(data, ensure_ascii=False, indent=1)
        p = OUT / f"{rid}.json"
        if not p.exists() or p.read_text() != text_:
            p.write_text(text_)
    I.ROOMS[rid] = I.ROOMS[key] = build
    I.WALK[key], I.WEATHER[key] = I.WALK[rid], I.WEATHER[rid]
    if rid in I.FLOOR_Y:
        I.FLOOR_Y[key] = I.FLOOR_Y[rid]


# ================================================================= the atrium shell, shared by five rooms
L, HW, VW, H2, H3, HR, RIDGE = 50.5, 5.0, 2.5, 4.8, 9.4, 13.6, 17.0
XS = [0, 4.1, 8.2, 12.3, 16.4, 20.5, 24.6, 29.0, 33.2, 37.4, 41.6, 45.8, 50.5]        # column and shopfront bays
VX0, VX1 = 3.6, 46.8                                                                  # the void runs between these, with round ends
MID = lambda i: (XS[i] + XS[i + 1]) / 2
ESC = (10.8, 4.6)                                                                     # escalators: foot and head
STAIR = (38.8, 45.8)                                                                  # grand stair: foot and head
# shopfronts per floor and side: (kind, sign, sign font, sign material)
FRONTS = {
    (1, "N"): [("door", "哈氏百货", "serif", "mgold"), ("glass", "亮工珠宝", "ital", "mgold"), ("shut", "蝴蝶结礼品", "round", "mpink"), ("door", "惠福药房", "black", "ntube_t"), ("glass", "远景眼镜", "bold", "mwhite"), ("doorS", "派克父子五金", "slab", "mgold"), ("shut", "麻花脆饼", "round", "mwhite"),
               ("lift", "货梯", "bold", "mwhite"), ("shut", "热带日光浴", "round", "ntube_p"), ("door", "风车玩具", "black", "ntube_y"), ("glass", "贺卡角", "round", "mwhite"), ("board", "", "serif", "mgold")],
    (1, "S"): [("board", "行李阁", "slab", "mgold"), ("shut", "晓晨美甲", "round", "mpink"), ("sec", "保安室", "bold", "mwhite"), ("glass", "炉火蜡烛", "ital", "mgold"), ("open", "林氏钟表", "serif", "mgold"), ("glass", "茂盛鞋行", "bold", "mwhite"), ("shut", "", "bold", "mwhite"),
               ("shut", "修鞋换底", "slab", "mwhite"), ("glass", "翻页书店", "serif", "mgold"), ("door", "翻页书店", "serif", "mgold"), ("glass", "蕨与盆花店", "ital", "mwhite"), ("board", "", "serif", "mgold")],
    (2, "N"): [("door", "露台美食广场", "round", "ntube_y"), ("shut", "", "bold", "mwhite"), ("glass", "罗莎琳时装", "ital", "mgold"), ("glass", "罗莎琳时装", "ital", "mgold"), ("door", "罗莎琳时装", "ital", "ntube_p"), ("glass", "罗莎琳时装", "ital", "mgold"), ("shut", "银顶针裁缝", "serif", "mwhite"),
               ("lift", "货梯", "bold", "mwhite"), ("glass", "转轴唱片", "black", "mwhite"), ("door", "转轴唱片", "black", "ntube_t"), ("glass", "转轴唱片", "black", "mwhite"), ("board", "", "serif", "mgold")],
    (2, "S"): [("shut", "", "bold", "mwhite"), ("glass", "六月婚纱", "ital", "mwhite"), ("glass", "笑匣照相馆", "round", "mwhite"), ("door", "笑匣照相馆", "round", "ntube_y"), ("shut", "", "bold", "mwhite"), ("board", "伞屋", "slab", "mgold"), ("rest", "RESTROOMS", "bold", "mwhite"),
               ("glass", "佩奇烟斗", "serif", "mgold"), ("shut", "", "bold", "mwhite"), ("staff", "", "bold", "mwhite"), ("glass", "模型铁道社", "slab", "mgold"), ("shut", "", "bold", "mwhite")],
    (3, "N"): [("shut", "", "bold", "mwhite"), ("board", "", "bold", "mwhite"), ("glass", "社区活动室", "serif", "mgold"), ("glass", "社区活动室", "serif", "mgold"), ("door", "避难床位", "black", "mwhite"), ("glass", "社区活动室", "serif", "mgold"), ("board", "", "bold", "mwhite"),
               ("lift", "货梯", "bold", "mwhite"), ("glass", "售票", "black", "mgold"), ("glass", "售票", "black", "mgold"), ("door", "售票", "black", "ntube_y"), ("shut", "", "bold", "mwhite")],
    (3, "S"): [("staff", "MANAGEMENT", "serif", "mgold"), ("shut", "", "bold", "mwhite"), ("plastic", "健康筛查", "bold", "mwhite"), ("medic", "健康筛查", "bold", "mwhite"), ("plastic", "", "bold", "mwhite"), ("shut", "", "bold", "mwhite"), ("iso", "", "bold", "mwhite"),
               ("plastic", "", "bold", "mwhite"), ("board", "舞蹈教室", "ital", "mgold"), ("shut", "", "bold", "mwhite"), ("staff", "", "bold", "mwhite"), ("board", "", "bold", "mwhite")],
}


def _pilaster(h):
    box(Matrix(), (-.24, -.17, 0), (.24, 0, .34), MATS["mdark"], .012), box(Matrix(), (-.20, -.13, .34), (.20, 0, h - .62), MATS["mcreamst"], .012), box(Matrix(), (-.13, -.15, .62), (.13, -.12, h - 1.0), MATS["mcream"], .008)
    for z, r in ((h - .62, .23), (h - .52, .25), (h - .24, .30), (h - .14, .34)):
        box(Matrix(), (-r, -r + .06, z), (r, 0, z + .10), MATS["mgold" if r < .26 else "mcreamst"], .015)
    for s in (-1, 1):
        lathe(T((s * .15, -.20, h - .40)) @ RX(90), [(0, 0), (.075, 0), (.075, .03), (.03, .045), (0, .05)], MATS["mgold"], 14)


def front(F, w, h, spec, lod=0):
    """One shop bay between pilasters: origin bottom left, w wide."""
    kind, sign, font, smat = spec
    a, b, top = .24, w - .24, min(h - 1.35, 2.95)
    fz = top + .62
    c = w / 2
    box(F, (0, 0, fz), (w, .16, h), MATS["mcream"]), box(F, (0, -.05, fz - .02), (w, .02, fz + .07), MATS["mcreamst"], .01), box(F, (0, -.10, h - .20), (w, .02, h - .08), MATS["mcreamst"], .02)
    if h - fz > .5:
        box(F, (a + .15, -.02, fz + .20), (b - .15, .01, h - .32), MATS["mcreamst"], .01)
    box(F, (a, -.08, top), (b, .16, fz), MATS["mblack"], .015)
    for z in (top + .03, fz - .06):
        box(F, (a, -.095, z), (b, -.075, z + .025), MATS["mgold"])
    if sign:
        letters(F @ T((c, -.10, top + .315)), sign, min(.36, 1.72 * (b - a) / max(6, len(sign))), smat, font, .012, tubes=smat.startswith("ntube"))
    dark = MATS["mblack"]
    if kind in ("shut", "board", "plastic", "lift"):
        if kind == "shut":
            shutter(F @ T((c, 0, 0)), b - a, top, 1.0, box_=False, dent=rnd.choice((0, 0, .10)))
        elif kind == "lift":
            hole(F @ T((c, 0, 0)), 1.6, 2.3)
            for s in (-1, 1):
                x0, x1 = sorted((c + s * .8, c + s * (b - a) / 2))
                box(F, (x0, 0, 0), (x1, .16, top), MATS["bluemetal"])
            box(F, (c - .8, 0, 2.3), (c + .8, .16, top), MATS["bluemetal"])
            for k in range(8):
                box(F @ T((a + .1 + k * (b - a - .1) / 8, -.012, 2.42)) @ RY(35), (0, 0, 0), (.09, .012, .40), MATS["yellowline"])
        else:
            box(F, (a, .05, 0), (b, .12, top), MATS["mply" if kind == "board" else "mblack"])
            if kind == "board":
                for k in range(1, 3):
                    box(F, (a + k * (b - a) / 3 - .006, .042, 0), (a + k * (b - a) / 3 + .006, .052, top), dark)
                box(F, (a, .02, 1.5), (b, .06, 1.6), MATS["bench"])
            else:                                                              # translucent sheeting taped over the glass by the screening team
                G = F @ T((c, 0, 0))
                I.curtain(G, b - a, .02, top, "linen", folds=int((b - a) * 3), depth=.03)
                for k in range(3):
                    box(F, (a + k * (b - a) / 2 - .03, -.05, 0), (a + k * (b - a) / 2 + .03, -.03, top), MATS["yellowline" if k == 1 else "mwhite"])
        return
    # a glazed front with a shallow display behind it
    dw = 1.2 if kind != "glass" else 0
    lit = rnd.random() < .27                                                       # a lamp left on inside: a real room 1.2 m deep behind the glass
    box(F, (a, 1.2, 0), (b, 1.25, top), MATS["mcream" if lit else "mcD"]), box(F, (a, 0, top - .05), (b, 1.25, top), dark), box(F, (a, .02, -.05), (b, 1.25, .02), dark), box(F, (a - .03, .16, 0), (a, 1.25, top), dark), box(F, (b, .16, 0), (b + .03, 1.25, top), dark)
    if not lod or lit:
        for k in range(2):
            q = a + (k + .5) * (b - a) / 2
            if rnd.random() < .8:
                shelf(F @ T((q, 1.17, 0)), (b - a) / 2 - .15, .26, 2.1, 4, "mblack", .7, size=(.08, .30), back=False)
        if rnd.random() < .5:
            box(F, (a, .10, top - rnd.uniform(.5, 1.3)), (c, .11, top), MATS["mcC"])  # a roller blind half down
    if lit:
        lamp("POINT", F @ Vector((c + rnd.uniform(-.6, .6), .75, top - .4)), 26, (1, .62, .30), .06)
    for s in ((a, c - dw / 2), (c + dw / 2, b)) if dw else ((a, b),):
        x0, x1 = s
        box(F, (x0, -.03, 0), (x1, .14, .48), MATS["mdark"], .012), box(F, (x0, -.05, .48), (x1, .16, .54), MATS["miron"], .008)
        n = max(1, round((x1 - x0) / 1.1))
        for i in range(n + 1):
            x = x0 + i * (x1 - x0) / n
            box(F, (x - .025, -.02, .5), (x + .025, .06, top), MATS["miron"])
        box(F, (x0, -.02, 2.32), (x1, .06, 2.38), MATS["miron"])
        broken = rnd.random() < .16
        for i in range(n):
            if not (broken and i == 0):
                box(F, (x0 + i * (x1 - x0) / n, .012, .5), (x0 + (i + 1) * (x1 - x0) / n, .018, top), MATS["glassm"])
        if not lod:                                                            # window dressing: steps, boxes, a poster
            box(F, (x0 + .05, .25, .50), (x1 - .05, .80, .58), MATS["mcC"])
            for k in range(int((x1 - x0) / .5)):
                q, hh = x0 + .3 + k * .5, rnd.uniform(.12, .5)
                box(F, (q - .11, .38, .58), (q + .11, .60, .58 + hh), MATS[rnd.choice(("mcC", "mcD", "mcF", "mcA"))])
                if rnd.random() < .7:
                    box(F @ T((q, .49, .58 + hh)) @ RZ(rnd.uniform(-20, 20)), (-.07, -.05, 0), (.07, .05, rnd.uniform(.06, .22)), MATS[f"g{rnd.randrange(8)}"])
            if rnd.random() < .5:
                sheet(F @ T((x0 + .45, .008, 1.55)), rnd.choice(("ml_fall", "ml_safe", "ml_notice")), .42)
    if dw:
        G, hh = F @ T((c, 0, 0)), 2.2
        box(F, (c - dw / 2, 0, hh), (c + dw / 2, .1, hh + .08), MATS["miron"]), box(F, (c - dw / 2, .01, hh + .08), (c + dw / 2, .016, top), MATS["glassm"])
        if kind == "open":
            hole(G, dw, hh)
        elif kind == "doorS":
            d_steel(G, dw, hh, None, "rustgreen"), sheet(G @ T((0, 0, 1.58)), "ml_staff", .34)
        elif kind == "sec":
            d_steel(G, dw, hh, "ml_security")
        elif kind in ("staff", "rest"):
            I.door_wood(G, dw, hh)
            sheet(G @ T((0, 0, 1.66)), "ml_staff", .4) if kind == "staff" else letters(G @ T((0, -.01, 1.66)), "RESTROOMS", .1, "mgold", "bold", .004)
        elif kind == "medic":
            K.door_swing(G, dw, hh, "panelwhite", ajar=12), sheet(F @ T((c + dw / 2 + .42, -.01, 1.5)), "ml_blood", .6)
        elif kind == "iso":
            d_steel(G, dw, hh, "ml_bio", "stainless")
        else:
            d_glass(G, dw, hh, "mlit" if smat.startswith("ntube") else None)


def _column(h, r=.105):
    lathe(Matrix(), [(0, 0), (.21, 0), (.21, .10), (.15, .14), (.17, .22), (.12, .28), (r, .34), (r, 1.15), (r + .03, 1.18), (r + .03, 1.24), (r, 1.27), (r * .84, h - .75), (r * 1.3, h - .72), (r * 1.3, h - .66), (r * .9, h - .62), (r * 2.0, h - .38), (r * 2.1, h - .34), (0, h - .34)], MATS["miron"], 18)
    for z in (1.18, h - .72):
        lathe(T((0, 0, z)), [(r + .033, 0), (r + .045, .03), (r + .033, .06)], MATS["mgold"], 18)
    box(Matrix(), (-.24, -.24, h - .36), (.24, .24, h - .28), MATS["mgold"], .01)


def _spandrel(w, h):
    """Iron arch between two columns under a gallery, in the XZ plane, origin at column centre height h (underside)."""
    n = 14
    pts = [(w * i / n, 0, h - .06 - .62 * (2 * abs(i / n - .5)) ** 3) for i in range(n + 1)]
    tube([Vector(p) for p in pts], .022, MATS["miron"])
    for i in (1, 2, 3, n - 3, n - 2, n - 1):
        tube([Vector(pts[i]), Vector((pts[i][0], 0, h))], .010, MATS["miron"])
    for s in (0, 1):
        x = .30 if s == 0 else w - .30
        tube([Vector((x + .13 * math.cos(q * .5236), 0, h - .19 + .13 * math.sin(q * .5236))) for q in range(13)], .010, MATS["mgold"])


def _rail(w=1.0, h=1.05):
    box(Matrix(), (0, -.035, h - .05), (w, .035, h), MATS["mgold"], .012), box(Matrix(), (0, -.02, .08), (w, .02, .115), MATS["miron"]), box(Matrix(), (0, -.014, h - .24), (w, .014, h - .215), MATS["miron"]), box(Matrix(), (0, -.014, .30), (w, .014, .32), MATS["miron"])
    box(Matrix(), (-.035, -.035, 0), (.035, .035, h + .04), MATS["miron"])
    n = 7
    for i in range(1, n):
        cylinder(T((w * i / n, 0, .10)), .009, h - .32, MATS["miron"], n=6)
    for i in range(4):
        q = w * (i + .5) / 4
        tube([Vector((q + .085 * math.cos(k * .7854), 0, h - .135 + .07 * math.sin(k * .7854))) for k in range(9)], .008, MATS["mgold"])
    for i in range(2):
        q = w * (i + .5) / 2
        lathe(T((q, -.012, .56)) @ RX(90), [(0, 0), (.055, 0), (.045, .012), (0, .02)], MATS["mgold"], 10)


def _void(x0=VX0, x1=VX1, r=VW, n=10):
    """Outline of the void (stadium), counter-clockwise from the south-west, as game (x, z) points."""
    c0, c1 = x0 + r, x1 - r
    p = [(c1 + r * math.sin(math.pi * i / n), r * math.cos(math.pi * i / n)) for i in range(n + 1)]
    return p + [(c0 - r * math.sin(math.pi * i / n), -r * math.cos(math.pi * i / n)) for i in range(n + 1)]


def _slab(y, mat):
    """Gallery floor around the void, with its iron fascia."""
    P = _void()
    Q = []
    for x, z in P:
        cx, cz = min(max(x, VX0 + VW), VX1 - VW), 0
        dx, dz = x - cx, z - cz
        if abs(dx) < 1e-6:
            Q.append((x, HW if z > 0 else -HW))
            continue
        ex = (L if dx > 0 else 0) - cx
        k = min(abs(ex / dx), HW / max(1e-6, abs(dz)))
        Q.append((cx + dx * k, cz + dz * k))
    v, f, n = [], [], len(P)
    for (x, z), (u, w) in zip(P, Q):
        v += [(x, -z, y), (u, -w, y), (x, -z, y - .28), (u, -w, y - .28)]
    for i in range(n):
        j = (i + 1) % n
        f += [(4 * i, 4 * j, 4 * j + 1, 4 * i + 1), (4 * i + 2, 4 * i + 3, 4 * j + 3, 4 * j + 2), (4 * i, 4 * i + 2, 4 * j + 2, 4 * j)]
    mesh("gallery", v, f, Matrix(), MATS[mat])
    for cx, cz in ((0, HW), (0, -HW), (L, HW), (L, -HW)):                          # corners the strip cuts off
        x0, x1 = (0, 6) if cx == 0 else (L - 6, L)
        s = 1 if cz > 0 else -1
        k = [(q, w) for q, w in Q if (x0 <= q <= x1) and w * s > 0]
        e = max((q for q in k if abs(abs(q[1]) - HW) < .01), key=lambda q: -abs(q[0] - cx))
        o = min((q for q in k if abs(q[0] - cx) < .01), key=lambda q: abs(abs(q[1]) - HW), default=(cx, 0))
        mesh("corner", [(cx, -cz, y), (e[0], -e[1], y), (o[0], -o[1], y), (cx, -cz, y - .28), (e[0], -e[1], y - .28), (o[0], -o[1], y - .28)], [(0, 1, 2), (3, 5, 4)], Matrix(), MATS[mat])
    ring = [V3(x, 0, z) for x, z in P + P[:1]]
    for z, r, m in ((y - .30, .05, "mgold"), (y - .04, .035, "miron"), (y - .17, .022, "mgold")):
        tube([p + Vector((0, 0, z)) for p in ring], r, MATS[m])


def _railing(y, gaps, stamp):
    """Panels along the void edge; gaps are (x0, z0, x1, z1) boxes left open."""
    P = _void(n=12)
    P = P + P[:1]
    for (x0, z0), (x1, z1) in zip(P, P[1:]):
        d = math.hypot(x1 - x0, z1 - z0)
        n = max(1, round(d / 1.02))
        for i in range(n):
            a, b = ((x0 + (x1 - x0) * k / n, z0 + (z1 - z0) * k / n) for k in (i, i + 1))
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            if any(g[0] <= m[0] <= g[2] and g[1] <= m[1] <= g[3] for g in gaps):
                continue
            stamp(at(a[0], a[1], y, math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))) @ Matrix.Diagonal((d / n, 1, 1, 1)))


def _stair(M, n, rise, run, w, mat="mcreamst"):
    for i in range(n):
        box(M, (-w / 2, i * run, max(0, i * rise - .30)), (w / 2, (i + 1) * run + .01, (i + 1) * rise - .035), MATS[mat]), box(M, (-w / 2 - .02, i * run - .03, (i + 1) * rise - .035), (w / 2 + .02, (i + 1) * run, (i + 1) * rise), MATS["mcreamst"], .008)


def _roof(sun=6.0):
    """Glass roof on iron arches, as in the survey drawings: steep glazed slopes and a raised lantern along the ridge."""
    arch = [(HW + .05, HR - .2), (HW - .35, HR + .9), (3.7, HR + 1.9), (2.2, HR + 2.65), (1.3, HR + 2.95)]

    def rib():
        for s in (-1, 1):
            tube([Vector((0, s * y, z)) for y, z in arch], .055, MATS["miron"])
            tube([Vector((0, s * (y - .28), z - .30)) for y, z in arch], .030, MATS["miron"])
            for (y0, z0), (y1, z1) in zip(arch, arch[1:]):
                tube([Vector((0, s * y0, z0)), Vector((0, s * (y1 - .28), z1 - .30))], .018, MATS["miron"])
            tube([Vector((0, s * 1.3, HR + 2.95)), Vector((0, s * 1.3, HR + 3.5)), Vector((0, 0, HR + 4.0))], .035, MATS["miron"])
        tube([Vector((0, -1.3, HR + 2.95)), Vector((0, 1.3, HR + 2.95))], .030, MATS["miron"])
        lathe(T((0, 0, HR + 2.55)), [(0, 0), (.06, .06), (.03, .16), (.012, .40)], MATS["mgold"], 10)
    st = group(rib)
    for x in XS[1:-1] + [.15, L - .15]:
        st(at(x, 0))
    bars = []
    for s in (-1, 1):
        prof = [(s * y, z + .06) for y, z in arch] + [(s * 1.3, HR + 3.5), (0, HR + 4.02)]
        v = [(x, y, z) for y, z in prof for x in (0, L)]
        mesh("roofglass", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)], Matrix(), MATS["mroofglass"])
        for (y0, z0), (y1, z1) in zip(prof, prof[1:]):
            tube([Vector((0, y0, z0)), Vector((L, y0, z0))], .028, MATS["miron"])

    def bar():
        for s in (-1, 1):
            tube([Vector((0, s * y, z + .03)) for y, z in arch], .016, MATS["miron"])
    sb = group(bar)
    n = 72
    for i in range(n + 1):
        sb(at(i * L / n, 0))
    d = bpy.data.lights.new("moon", "SUN")
    d.energy, d.color, d.angle = sun, (.42, .60, 1.0), math.radians(1.2)
    o = add("moon", d, T((0, 0, 40)))
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector((.34, .16, -1)).to_track_quat("-Z", "Y")


def _arch(F, w, h, pane="mdusk", bars=3, sill=0.0, keep=True):
    """Round-headed window or blind arch standing on the wall face; origin at the sill, centred. h is the springing height."""
    r, n = w / 2, 18
    pts = [(-r, 0), (-r, h)] + [(-r * math.cos(math.pi * i / n), h + r * math.sin(math.pi * i / n)) for i in range(1, n)] + [(r, h), (r, 0)]
    mesh("pane", [(x, -.015, z) for x, z in pts], [tuple(range(len(pts)))], F, MATS[pane])
    v, f = [], []
    for x, z in pts:
        k = 1 + .13 / r
        q = (x * k, z if z <= h else h + (z - h) * k)
        v += [(x, -.09, z), (q[0], -.09, q[1]), (q[0], 0, q[1]), (x, 0, z)]
    for i in range(len(pts) - 1):
        f += [(4 * i + a, 4 * i + 4 + a, 4 * i + 4 + (a + 1) % 4, 4 * i + (a + 1) % 4) for a in range(4)]
    mesh("archivolt", v, f, F, MATS["mcreamst"])
    box(F, (-.09, -.15, h + r - .02), (.09, 0, h + r + .30), MATS["mcreamst"], .02), box(F, (-r - .20, -.14, h - .06), (-r + .02, 0, h + .06), MATS["mcreamst"], .012), box(F, (r - .02, -.14, h - .06), (r + .20, 0, h + .06), MATS["mcreamst"], .012), box(F, (-r - .22, -.18, -.12), (r + .22, 0, 0), MATS["mcreamst"], .015)
    for i in range(1, bars):
        x = -r + w * i / bars
        tube([F @ Vector((x, -.035, 0)), F @ Vector((x, -.035, h))], .018, MATS["miron"])
    for q in range(1, max(2, int(h / .8)) + 1):
        tube([F @ Vector((-r, -.035, h * q / max(2, int(h / .8)))), F @ Vector((r, -.035, h * q / max(2, int(h / .8))))], .018, MATS["miron"])
    for i in range(1, 6):
        a = math.pi * i / 6
        tube([F @ Vector((0, -.035, h)), F @ Vector((r * math.cos(a), -.035, h + r * math.sin(a)))], .014, MATS["miron"])
    tube([F @ Vector((r * .5 * math.cos(math.pi * i / 12), -.035, h + r * .5 * math.sin(math.pi * i / 12))) for i in range(13)], .014, MATS["miron"])


def end_wall(F, side, z0):
    """Gable of the court in two storeys of arches and pilasters under a great iron fanlight with the clock."""
    dw2, dw3 = (1.1, 1.6) if side == "W" else (1.6, 1.6)
    wall = lambda a, b, lo, hi, m="mcream": box(F, (a, 0, lo), (b, .2, hi), MATS[m])
    top2, front3 = H3 - .28, side == "W"
    wall(0, 5 - dw2 / 2, z0, top2), wall(5 + dw2 / 2, 10, z0, top2), wall(5 - dw2 / 2, 5 + dw2 / 2, H2 + (2.1 if side == "W" else 2.5), top2)
    if side == "W":
        wall(5 - dw2 / 2, 5 + dw2 / 2, z0, H2), d_steel(F @ T((5, 0, H2)), dw2, 2.1, "ml_staff")
    a3 = 3.3 if front3 else dw3 / 2                                                # the coin arcade opens the wall further
    h3 = 2.75 if front3 else 2.3
    wall(0, 5 - a3, top2, HR + .1), wall(5 + a3, 10, top2, HR + .1), wall(5 - a3, 5 + a3, H3 + h3, HR + .1), wall(5 - a3, 5 + a3, top2, H3), wall(0, 10, HR, RIDGE)
    if not front3:
        K.door_swing(F @ T((5, 0, H3)), dw3, h3, "mahogany")
    for y, h in ((H2, H3 - H2 - .28), (H3, HR - H3)):
        for x in (.26, 3.0, 7.0, 9.74) if not (front3 and y == H3) else (.26, 9.74):
            _pil = group(_pilaster, h)
            _pil(F @ T((x, 0, y)))
        box(F, (0, -.10, y + h - .16), (10, 0, y + h - .02), MATS["mcreamst"], .02), box(F, (0, -.05, y + h - .62), (10, 0, y + h - .55), MATS["mcreamst"], .01), box(F, (0, -.03, 0 + y), (5 - (a3 if y == H3 else dw2 / 2) - .15, 0, y + .28), MATS["mdark"], .01), box(F, (5 + (a3 if y == H3 else dw2 / 2) + .15, -.03, y), (10, 0, y + .28), MATS["mdark"], .01)
        for k in range(24):
            box(F, (.35 + k * .4, -.13, y + h - .24), (.45 + k * .4, 0, y + h - .16), MATS["mcreamst"], .008)
    for x in (1.63, 8.37):                                                         # second storey: arched windows to the back rooms
        _arch(F @ T((x, 0, H2 + .85)), 1.55, 1.45, "mdusk" if (side == "E") == (x < 5) else "mblack", 3)
        if side == "E":
            _arch(F @ T((x, 0, H3 + .95)), 1.55, 1.25, "mblack", 3) if x > 9 else None
    # the great fanlight; night sky behind it, the court clock on its transom
    G = F @ T((5, 0, HR + .22))
    _arch(G, 5.6, .02, "mroofglass", 6)
    box(F, (0, -.16, HR - .02), (10, 0, HR + .16), MATS["mcreamst"], .025), box(F, (0, -.18, HR + .16), (10, 0, HR + .20), MATS["mgold"], .01)
    C = F @ T((5, -.06, HR + 1.12))
    cylinder(C @ RX(90), .86, .10, MATS["miron"], n=48), cylinder(C @ T((0, -.10, 0)) @ RX(90), .74, .02, MATS["opal"], n=48)
    for q in range(12):
        a = q * math.pi / 6
        box(C @ T((0, -.125, 0)) @ RY(math.degrees(a)), (-.018 if q % 3 else -.03, 0, .54), (.018 if q % 3 else .03, .006, .69), MATS["mblack"])
    for a, r, w in ((215, .40, .035), (30, .62, .024)):                           # five past seven
        box(C @ T((0, -.135, 0)) @ RY(a), (-w, 0, -.08), (w, .006, r), MATS["mblack"])
    tube([C @ Vector((.80 * math.cos(i * .2618), -.10, .80 * math.sin(i * .2618))) for i in range(25)], .035, MATS["mgold"])
    lamp("SPOT", F @ Vector((5, -2.2, HR - .6)), 70, (1, .74, .45), .15, aim=C @ Vector((0, 0, 0)), angle=70, blend=.9)
    if front3:
        arcade_front(F @ T((5, 0, H3)))


def arcade_front(F):
    """COIN PALACE: black fascia, two show windows with cabinets behind the glass, the neon half torn down."""
    from rooms_mall3 import cabinet_at
    box(F, (-3.3, .2, 0), (3.3, 2.3, .01), MATS["mcarpet"]), box(F, (-3.3, 2.3, 0), (3.3, 2.35, 2.9), MATS["mcB"]), box(F, (-3.3, .2, 2.75), (3.3, 2.35, 2.8), MATS["mblack"])
    for x in (-3.32, 3.30):
        box(F, (x, .0, 0), (x + .02, 2.35, 2.8), MATS["mblack"])
    box(F, (-3.45, -.16, 2.30), (3.45, .06, 3.25), MATS["mblack"], .02)
    for z in (2.34, 3.18):
        box(F, (-3.4, -.18, z), (3.4, -.16, z + .03), MATS["mgold"])
    for x in (-3.38, -.92, .92, 3.38):
        box(F, (x - .09, -.10, 0), (x + .09, .12, 2.32), MATS["mpink" if abs(x) < 1 else "mblack"], .015)
    for s in (-1, 1):
        a, b = sorted((s * 1.0, s * 3.3))
        box(F, (a, -.06, 0), (b, .12, .42), MATS["mcB"], .01), box(F, (a, -.08, .42), (b, .14, .48), MATS["chrome"], .006)
        if s < 0:
            box(F, (a, .02, .48), (b, .03, 2.3), MATS["glassm"])
        else:                                                                  # smashed: teeth left in the frame
            for k in range(9):
                x = a + k * (b - a) / 9
                for z, d in ((.48, 1), (2.3, -1)):
                    mesh("shard", [(x, .02, z), (x + (b - a) / 9, .02, z), (x + (b - a) / 18 + rnd.uniform(-.1, .1), .02, z + d * rnd.uniform(.08, .5))], [(0, 1, 2)], F, MATS["glassm"])
        for k, x in enumerate((1.45, 2.25, 3.0)):
            cabinet_at(F @ T((s * x, 1.55, 0)) @ RZ(rnd.uniform(-6, 6)), k + (3 if s > 0 else 0), k == (1 if s < 0 else 0))
    neon(F @ T((-.6, -.20, 2.80)), "COIN PAL", .50, "ntube_p", (1, .12, .4), 60)
    for x, z, a in ((1.75, 2.62, 18), (2.25, 2.40, -34), (2.85, 2.55, 62)):        # the last letters hang by their cables
        p = F @ Vector((x, -.24, z))
        letters(F @ T((x, -.24, z)) @ RY(a), {1.75: "A", 2.25: "C", 2.85: "E"}[x], .48, "opaloff", "round", .02), wire([tuple((q.x, q.z, -q.y)) for q in (F @ Vector((x - .1, -.17, 2.98)), F @ Vector((x + .06, -.26, 2.86)), p)], .006)
    lamp("POINT", F @ Vector((0, 1.0, 2.3)), 18, (.55, .25, 1), .2)


def atrium(sun=5.0, near=None, bridge_rail=True):
    """The whole hall: near = (x0, x1) limits the full window dressing to what the cameras come close to."""
    near = near or (0, L)
    I.floor(-7, -HW, L + 1.6, HW, "mterr")
    # floor inlay
    for s in (-1, 1):
        for z, w in ((2.35, .20), (2.02, .05), (4.72, .10)):
            box(Matrix(), (0, -(s * z) - w / 2, 0), (L, -(s * z) + w / 2, .003), MATS["mdark"])
    for i in range(12):
        c, w = MID(i), XS[i + 1] - XS[i]
        for r, m, y in ((1.55, "mdark", .003), (1.38, "mterr", .004), (.95, "mdark", .005), (.55, "mcreamst", .006)):
            mesh("lozenge", [(-r, 0, y), (0, -r * .9, y), (r, 0, y), (0, r * .9, y)], [(0, 1, 2, 3)], at(c, 0), MATS[m])
        box(Matrix(), (XS[i] - .03, -2.02, 0), (XS[i] + .03, 2.02, .003), MATS["mgold"])
    # walls and shopfronts
    for lv, y, h in ((1, 0, H2 - .28), (2, H2, H3 - H2 - .28), (3, H3, HR - H3)):
        pil = group(_pilaster, h)
        for side in "NS":
            for i in range(12):
                w = XS[i + 1] - XS[i]
                F = at(XS[i], -HW, y) if side == "N" else at(XS[i + 1], HW, y, 180)
                front(F, w, h, FRONTS[lv, side][i], 0 if near[0] - 2 < MID(i) < near[1] + 2 else 1)
                pil(F)
        for x in (0, L):
            pil(at(x, HW, y, 180) if x else at(x, HW, y, 180))
        # side backing so no light leaks in
        for s in (-1, 1):
            box(Matrix(), (-.3, s * (HW + 1.35) - .1, y), (L + .3, s * (HW + 1.35) + .1, y + h + .3), MATS["mblack"])
    for s in (-1, 1):
        box(Matrix(), (0, s * HW - (0 if s < 0 else .0) - .12, HR - .12), (L, s * HW + .12, HR + .06), MATS["mgold"], .02)
    # galleries, columns, arches, railings
    _slab(H2, "mterr"), _slab(H3, "mterr")
    c1, c2, c3 = group(_column, H2 - .28), group(_column, H3 - H2 - .28, .085), group(_column, HR - H3, .075)
    sp, rl = {}, group(_rail)
    for x in XS[1:-1]:
        for s in (-1, 1):
            c1(at(x, s * (VW + .16))), c2(at(x, s * (VW + .16), H2)), c3(at(x, s * (VW + .16), H3))
            for y, m in ((H2 - .28, 1), (H3 - .28, 1), (HR, 1)):                      # beams back to the wall
                box(Matrix(), (x - .07, min(s * VW, s * HW), y - .16), (x + .07, max(s * VW, s * HW), y), MATS["miron"])
    for i in range(1, 11):
        w = round(XS[i + 1] - XS[i], 2)
        sp.setdefault(w, group(_spandrel, w, H2 - .28))
        for s in (-1, 1):
            for dy in (0, H3 - H2):
                sp[w](at(XS[i], s * (VW + .16), dy))
            sp[w](at(XS[i], s * (VW + .16), HR - H2 + .28))
    _railing(H2, [(ESC[1] - 1.7, -1.45, ESC[1] + .2, 1.45), (45, -2.1, 48, 2.1), (23.7, -3, 25.5, 3)], rl), _railing(H3, [], rl)
    # the bridge on the second floor
    box(Matrix(), (23.7, -VW - .1, H2 - .20), (25.5, VW + .1, H2), MATS["mterr"])
    for x in (23.7, 25.5):
        for k in range(5):
            if bridge_rail or x < 24 or k not in (1, 2, 3):                        # the middle of the east rail breaks in the boss fight
                rl(at(x, VW - .02 - k * .996, H2, 90) @ Matrix.Diagonal((.996, 1, 1, 1)))
        tube([V3(x, H2 - .1 - .5 * (1 - (z / VW) ** 2) * 0 - .75 * (z / VW) ** 2, z) for z in (q * VW / 6 for q in range(-6, 7))], .05, MATS["miron"])
        tube([V3(x, H2 - .12, -VW), V3(x, H2 - .12, VW)], .05, MATS["miron"])
    for z in (-1.8, -.6, .6, 1.8):
        box(Matrix(), (23.7, z - .05, H2 - .32), (25.5, z + .05, H2 - .18), MATS["miron"])
    # escalators in the west: two lanes, stopped
    r, n = H2 / (ESC[0] - ESC[1]), 30

    run = (ESC[0] - ESC[1]) / n
    M = at(ESC[0], 0) @ RZ(90)
    for s in (-1, 1):
        for i in range(n):
            box(M, (s * .70 - .52, i * run, max(0, i * H2 / n - .45)), (s * .70 + .52, (i + 1) * run + .005, (i + 1) * H2 / n), MATS["ironplate"])
            box(M, (s * .70 - .50, i * run - .006, (i + 1) * H2 / n - .012), (s * .70 + .50, i * run + .012, (i + 1) * H2 / n + .003), MATS["yellowline"])
    for x, m in ((-1.36, 1), (0, 0), (1.36, 1)):
        prof = [(-.75, 0), (-.75, .86), (0, .92), (n * run, H2 + .92), (n * run + .75, H2 + .92), (n * run + .75, H2 - .1), (n * run, H2 - .3), (.5, -.0)]
        v = [(x + q, y, z) for q in (-.10, .10) for y, z in prof]
        k = len(prof)
        mesh("balustrade", v, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], M, MATS["stainless"])
        tube([M @ Vector((x, y, z + .045)) for y, z in ((-.70, .55), (-.82, .72), (-.70, .88), (0, .94), (n * run, H2 + .94), (n * run + .70, H2 + .94), (n * run + .82, H2 + .78))], .045, MATS["rubber"])
    box(Matrix(), (ESC[1] - 1.1, -1.45, H2 - .3), (ESC[1] + .02, 1.45, H2), MATS["ironplate"])
    # grand stair in the east
    n = 28
    M = at(STAIR[0], 0) @ RZ(-90)
    _stair(M, n, H2 / n, (STAIR[1] - STAIR[0]) / n, 4.0)
    box(Matrix(), (STAIR[1] - .02, -2.2, H2 - .28), (VX1 + .1, 2.2, H2), MATS["mterr"])
    for s in (-1, 1):
        A_, B_ = V3(STAIR[0] + .15, .98, s * 1.95), V3(STAIR[1], H2 + .98, s * 1.95)
        tube([A_, B_], .045, MATS["mgold"])
        for i in range(n):
            q = STAIR[0] + (i + .5) * (STAIR[1] - STAIR[0]) / n
            cylinder(at(q, s * 1.95, (i + 1) * H2 / n), .013, .84, MATS["miron"], n=6)
        mesh("string", [tuple(V3(x, y, s * 2.03)) for x, y in ((STAIR[0], 0), (STAIR[1], H2 - .28), (STAIR[1], H2 + .06), (STAIR[0], .30))] , [(0, 1, 2, 3)], Matrix(), MATS["mcreamst"])
        P = at(STAIR[0] - .1, s * 1.95)
        box(P, (-.22, -.22, 0), (.22, .22, 1.25), MATS["mcreamst"], .02), box(P, (-.27, -.27, 1.25), (.27, .27, 1.33), MATS["mdark"], .015), box(P, (-.27, -.27, 0), (.27, .27, .18), MATS["mdark"], .015)
        lathe(P @ T((0, 0, 1.33)), [(.12, 0), (.05, .06), (.035, .5), (.06, .55), (.03, .6), (.025, 1.15), (.07, 1.2), (.05, 1.24)], MATS["mgold"], 16)
    # west end: the street doors, an iron lunette above them
    W = at(0, HW, 0, 90)
    end_wall(W, "W", 3.2)
    for a, b in ((0, 1.6), (8.4, 10)):
        box(W, (a, 0, 0), (b, .2, 3.3), MATS["mcreamst"])
    for x in (1.6, 3.3, 5.0, 6.7, 8.4):
        box(W, (x - .11, -.10, 0), (x + .11, .16, 3.3), MATS["miron"], .02)
    box(W, (1.5, -.12, 3.05), (8.5, .2, 3.45), MATS["miron"], .02), letters(W @ T((5, -.14, 3.25)), "FOUNDERS ARCADE  1890", .26, "mgold", "serif", .01)
    # east end
    E = at(L, -HW, 0, -90)
    end_wall(E, "E", H2 - .28)
    for z0, z1, x0, x1 in ((-5, -2.8, L, L + .1), (2.8, 5, L, L + .1)):
        box(Matrix(), (L - .1, -z1, 0), (L + .1, -z0, H2 - .28), MATS["mcream"])
    for s in (-1, 1):                                                             # the apse behind the stair
        mesh("apse", [tuple(V3(x, y, z)) for x, z in ((L, s * 2.8), (L + 1.5, 0)) for y in (0, H2 - .28)], [(0, 1, 3, 2)], Matrix(), MATS["mcreamst"])
    _roof(sun)


def west_doors(lit=True):
    """The street entrance: glazed doors chained from outside, a crowd behind the glass, and what was piled against it."""
    W = at(0, HW, 0, 90)
    for i in range(4):
        G = W @ T((2.45 + i * 1.7, .05, 0))
        for lo, hi in (((-.74, 0), (.74, .30)), ((-.74, 2.42), (.74, 2.55)), ((-.74, 0), (-.62, 3.05)), ((.62, 0), (.74, 3.05)), ((-.05, 0), (.05, 2.5)), ((-.74, 1.0), (.74, 1.08))):
            box(G, (lo[0], 0, lo[1]), (hi[0], .06, hi[1]), MATS["doorwood"], .006)
        box(G, (-.70, .025, .3), (.70, .03, 3.05), MATS["dirtyglass"])
        for x in (-.35, .32):
            A.mark(G @ T((x + rnd.uniform(-.1, .1), .02, rnd.uniform(1.2, 1.7))), rnd.choice(("hand", "hands", "handdrag")), rnd.uniform(.25, .5), rnd.uniform(-20, 20))
        for k in range(2):
            K.chain(G @ Vector((-.22, .10, 1.10 + k * .1)), G @ Vector((.22, .10, 1.14 + k * .08)), .08)
    box(W, (1.6, 2.6, -.1), (8.4, 2.7, 3.2), MATS["mfire" if lit else "black"])
    for x in (1.6, 8.4):
        box(W, (x - .05, .2, 0), (x + .05, 2.6, 3.2), MATS["black"])
    box(W, (1.6, .2, 3.15), (8.4, 2.6, 3.2), MATS["black"])
    for i in range(8):                                                           # the dead outside
        mannequin(-rnd.uniform(.42, 1.3), -3.0 + i * .85 + rnd.uniform(-.2, .2), 90 + rnd.uniform(-25, 25), rnd.choice(("reach", "wave", "reach")), "mblack", "mblack", bare=False, base=False, kind=rnd.choice(("shambler", "nurse")))
    if lit:
        lamp("AREA", W @ Vector((5, 1.9, 1.9)), 420, (1, .36, .10), 5.0, aim=W @ Vector((5, -8, .3)))


def globes(xs, y, lit=(), z=VW - .16, energy=26):
    """Lamp globes on brackets along the gallery edge."""
    for i, x in enumerate(xs):
        for s in (-1, 1):
            on = (i, s) in lit
            tube([V3(x, y - .30, s * VW), V3(x, y - .42, s * (z - .05)), V3(x, y - .34, s * (z - .16))], .012, MATS["mgold"])
            globe(at(x, s * (z - .16), y - .22), on, energy if on else 0)


def hall_light(near):
    """Half of the gallery lamps still burn; a cold sky glow fills the void."""
    a, b = near
    lit = lambda k: {(i, 1 if (i + k) % 2 else -1) for i in range(11) if a - 3 < XS[i + 1] < b + 3 and i not in (4, 9)}
    globes(XS[1:-1], H2 - .28, lit(0), energy=78), globes(XS[1:-1], H3 - .28, lit(1), energy=70)
    globes(XS[1:-1], HR, {(i, -1) for i in range(1, 11, 3)}, energy=40)
    o = lamp("AREA", V3((a + b) / 2, HR + .6, 0), 760, (.40, .58, 1.0), b - a, aim=V3((a + b) / 2, 0, 0))
    o.data.shape, o.data.size_y = "RECTANGLE", 4.0


def fire_line(x=29.0):
    """Frame of the fire shutter that cuts the ground floor in two. The middle leaf is a live prop; the side leaves are down for good."""
    for z in (-HW, -2.5, 2.5, HW):
        box(at(x, z), (-.16, -.16, 0), (.16, .16, H2 - .5), MATS["bluemetal"], .01)
    box(Matrix(), (x - .28, -HW, 3.55), (x + .28, HW, 4.25), MATS["bluemetal"], .02)
    for s in (-1, 1):
        for q in (-90, 90):
            shutter(at(x + (.05 if q > 0 else -.05), s * 3.77, 0, q), 2.2, 3.55, 1.0, box_=False)
    for q in (-90, 90):
        F = at(x + (.285 if q > 0 else -.285), 0, 0, q)
        letters(F @ T((0, 0, 3.90)), "FIRE  SHUTTER  2", .30, "mwhite", "black", .004)
        for k in range(14):
            for e in (-1, 1):
                box(F @ T((e * (2.0 + k * .2), 0, 3.60)) @ RY(30), (0, -.006, 0), (.09, 0, .6), MATS["yellowline"])
    for z in (-2.4, 2.4):
        box(at(x, z), (-.07, -.04, 0), (.07, .04, 3.55), MATS["ironplate"])


escY = lambda x: min(H2, max(0.0, (ESC[0] - x) * H2 / (ESC[0] - ESC[1])))
stairY = lambda x: min(H2, max(0.0, (x - STAIR[0]) * H2 / (STAIR[1] - STAIR[0])))


# ================================================================= atrium props
def cart(M, sign, mat="mteal", smat="mgold"):
    """Mall kiosk on wheels with a striped roof."""
    box(M, (-.75, -.45, .18), (.75, .45, .92), MATS[mat], .02), box(M, (-.82, -.52, .92), (.82, .52, .97), MATS["mahogany"], .012), box(M, (-.75, -.02, .97), (.75, .02, 1.75), MATS["mcC"])
    for x in (-.72, .72):
        for y in (-.42, .42):
            tube([M @ Vector((x, y, .97)), M @ Vector((x, y, 2.05))], .016, MATS["mgold"]), cylinder(M @ T((x * .8, y * 1.05, .12)) @ RX(90), .12, .05, MATS["miron"], n=16)
    for i in range(8):
        a, b = -.85 + i * .2125, -.85 + (i + 1) * .2125
        mesh("roof", [(a, -.62, 2.0), (b, -.62, 2.0), (b, 0, 2.38), (a, 0, 2.38), (b, .62, 2.0), (a, .62, 2.0), (a, -.62, 1.86), (b, -.62, 1.86), (b, .62, 1.86), (a, .62, 1.86)], [(0, 1, 2, 3), (3, 2, 4, 5), (0, 6, 7, 1), (5, 4, 8, 9)], M, MATS["mcA" if i % 2 else "mcC"])
    letters(M @ T((0, -.47, .56)), sign, .13, smat, "round", .004), letters(M @ RZ(180) @ T((0, -.47, .56)), sign, .13, smat, "round", .004)
    for s in (-1, 1):
        R = RZ(0 if s < 0 else 180)
        goods(M @ T((0, s * .26, .97)) @ R, 1.4, .3, .2, .7), goods(M @ T((0, s * .10, 1.345)) @ R, 1.3, .12, .2, .6)
    box(M, (-.7, -.2, 1.32), (.7, .2, 1.345), MATS["mwhite"])


def fountain(x, z):
    """Dry basin and pedestal; wishing coins still in it."""
    M = at(x, z)
    for r1, z0, z1, m in ((1.75, 0, .12, "mdark"), (1.62, .12, .46, "mcreamst"), (1.74, .46, .54, "mdark")):
        v = [(r * math.cos(math.radians(45 * i + 22.5)), r * math.sin(math.radians(45 * i + 22.5)), h) for r, h in ((r1, z0), (r1, z1), (r1 - .30, z1), (r1 - .30, z0)) for i in range(8)]
        mesh("basin", v, [(k * 8 + i, k * 8 + (i + 1) % 8, k * 8 + 8 + (i + 1) % 8, k * 8 + 8 + i) for k in range(3) for i in range(8)], M, MATS[m])
    cylinder(M, 1.5, .16, MATS["bluetile"], n=8), flat(x + .3, z + .5, .165, 1.3, .9, "puddle")
    lathe(M, [(.42, .16), (.42, .34), (.30, .42), (.20, .70), (.26, .86), (.17, .92), (.17, 1.10), (.86, 1.42), (.92, 1.47), (.84, 1.46), (.12, 1.30), (.09, 1.36), (.09, 1.80), (.44, 2.0), (.47, 2.04), (.42, 2.03), (.05, 1.95)], MATS["mcreamst"], 28)
    lathe(M, [(.05, 1.95), (.05, 2.1), (.10, 2.16), (.03, 2.3), (.07, 2.42), (0, 2.6)], MATS["mgold"], 14)
    for _ in range(60):
        a, q = rnd.uniform(0, 6.28), rnd.uniform(.5, 1.38)
        cylinder(at(x + q * math.cos(a), z + q * math.sin(a), .165), .012, .002, MATS["copper" if rnd.random() < .6 else "steel"], n=8)


def bear(x, z, rot=0, s=1.0, y=0.0):
    """Barnaby, the toy shop's bear."""
    M = at(x, z, y, rot) @ S(s)
    if "mfur" not in MATS:
        I.drape("mfur", (.24, .12, .045)), I.drape("mfur2", (.45, .32, .18))

    def ball(p, r, m="mfur", sq=(1, 1, 1)):
        lathe(M @ T(p) @ Matrix.Diagonal((*sq, 1)), [(r * math.sin(a), -r * math.cos(a)) for a in (i * math.pi / 12 for i in range(13))], MATS[m], 20)
    ball((0, 0, .42), .36, sq=(1, .85, 1.1)), ball((0, -.13, .40), .27, "mfur2", (1, .75, 1)), ball((0, -.02, .98), .27), ball((0, -.22, .92), .12, "mfur2"), ball((0, -.33, .95), .035, "mblack")
    for q in (-1, 1):
        ball((q * .21, 0, 1.18), .10), ball((q * .21, -.05, 1.18), .06, "mfur2"), ball((q * .10, -.235, 1.04), .026, "mblack"), ball((q * .38, -.12, .55), .13, sq=(1, 1, 1.9)), ball((q * .24, -.38, .14), .15, sq=(1, 1.6, 1)), ball((q * .24, -.60, .16), .10, "mfur2", (1, .4, 1))


def sheeted(x, z, rot=0, y=0.0):
    I.body(at(x, z, y, rot))


def post(x, z, h=2.1, y=0.0):
    box(at(x, z, y), (-.02, -.02, 0), (.02, .02, h), MATS["steel"]), cylinder(at(x, z, y), .17, .02, MATS["ironplate"], n=20)


def dress_west(lit=True):
    west_doors(lit)
    # what was piled against the street doors
    A.drop("sofa_02", 1.15, 1.3, 95, (12, 0)), A.drop("painted_wooden_bench", 1.0, -.5, 80, (0, 22)), put("vintage_cabinet_01", (.85, -2.0, 0, 88), s=.9), A.drop("wooden_table_02", 1.35, .3, 100, (80, 0), y=.55)
    I.vending_machine(at(1.05, 3.0, 0, 84) @ RX(-7)), put("wooden_crate_01", (1.9, -1.2, 0, 14)), A.drop("plastic_monobloc_chair_01", 1.7, -.2, 40, (100, 10), y=.6)
    A.trace(2.6, .3, "drag0", 1.0, 90), flat(1.9, 1.9, .006, 1.4, 1.0, "blood"), A.corpse("sit_man", 2.15, 2.0, 70, pool=.9)
    # escalators: the right-hand lane is plugged with luggage
    for i, (x, q) in enumerate(((9.9, 20), (9.0, -15), (7.9, 60))):
        A.drop("vintage_suitcase", x, -.70, q, (90 if i % 2 else 0, 0), y=escY(x) + .02, only="suitcase_01")
    put("wheelchair_01", at(11.0, -.72, .0, 100)), post(11.75, -1.25, 1.1), post(11.75, -.15, 1.1), tape((11.75, -1.25), (11.75, -.15), 1.0), sheet(at(11.78, -.72, .92, 90), "ml_notice", .34)
    cart(at(14.0, .1, 0, 90), "KEYS CUT  ·  WATCH STRAPS"), fountain(18.45, 0), bear(18.9, .95, 150, .28, .17)
    chairs([(13.0, 2.0, 200, 1), (15.6, -1.9, 30), (15.1, 2.1, 170)]), A.garment(15.4, .4), A.shoe(12.6, .9)
    # registration: tables across the nave, a queue that never moved on
    for z in (-1.75, .15):
        table(at(26.0, z, 0, -90), 1.7, .74, cloth="mcB")
    put("classic_laptop", at(26.05, -1.4, .74, -80)), papers(25.95, -1.9, .745, 6, .2), put("clipboard", at(25.9, -.1, .74, 60)), put("cardboard_box_01", at(26.1, .55, .74, -80), s=.6), papers(26.0, .1, .745, 5, .16, ("doc0", "doc3")), papers(25.0, -.6, .003, 6, .5)
    chairs([(26.9, -1.8, -90), (27.0, .2, -70, 1)]), rope([(25.0, -2.1), (22.9, -2.1), (22.9, -.9)]), rope([(25.0, 1.15), (23.0, 1.15), (22.2, .5)])
    sheet(at(23.60, 0, 4.42, -90), "ml_shelter", 5.0, .8)
    post(25.3, -2.55), sheet(at(25.27, -2.55, 1.7, -90), "ml_line", .62, -2), sheet(at(24.36, 2.86, 1.62, -90), "ml_tags", .72, 1)
    flood(27.7, 1.75, -90, (22.5, .3, -.6), 900)
    # the shutter: hands on it, belongings left in front
    F = at(28.9, 3.77, 0, -90)
    A.mark(F @ T((-.3, -.06, 1.35)), "handdrag", .9, 6), A.mark(F @ T((.4, -.06, 1.1)), "hands", .8, -8), A.mark(at(28.9, -3.77, 0, -90) @ T((0, -.06, 1.7)), "w_let", 1.7, -3)
    A.luggage(28.1, 3.7, 30, 4), sheeted(27.9, -3.9, 80), A.corpse("prone_woman", 21.0, 1.9, 60, pool=1.0), A.luggage(20.9, -1.8, 70, 3)
    put("painted_wooden_bench", (6.2, 4.35, 0, 180), s=.9), sheet(at(12.3, 2.72, 1.6, 180), "ml_dir", .62), papers(9.6, 3.6, .003, 5, .4), A.shoe(8.6, 3.2, side=True), flat(20.0, -3.7, .006, 1.5, 1.0, "blooddry"), A.trace(18.8, -3.9, "steps", .8, 80)


def dress_east():
    # the stair: candles and missing people at its foot
    A.candles(38.3, 1.15, 9, .16, 0, .7, 16), A.candles(38.5, -1.2, 5, .10, 0, .4, 6)
    for i, n in enumerate(("lower_missing0", "lower_missing2", "lower_missing4", "photo1", "photo3", "lower_missing5", "photo5")):
        A.picture(at(38.46, 1.95, .55 + .30 * (i % 3), -90) @ T((-.12 if i % 2 else .10, -.03, 0)), n, .17, rnd.uniform(-9, 9))
    sheet(at(38.46, -1.95, .85, -90) @ T((0, -.03, 0)), "ml_safe", .36, 2)
    for x, z in ((40.2, -1.2), (42.6, 1.0)):
        A.garment(x, z, y=stairY(x) + .16)
    A.corpse("sit_woman", 43.6, -1.45, -90, y=stairY(43.6) + .1), A.trace(37.6, .2, "drag1", 1.1, 90), flat(36.4, .2, .006, 1.5, 1.1, "blood")
    # screening sign and the last queue
    post(37.2, -.9, 2.3), post(37.2, .9, 2.3), sheet(at(37.18, 0, 1.95, -90), "ml_screen3", 1.8), box(at(37.2, 0), (-.012, -.92, 1.52), (.012, .92, 2.38), MATS["mwhite"])
    rope([(36.6, -1.1), (34.4, -1.1), (32.4, -1.6)]), rope([(36.6, 1.1), (34.6, 1.1)]), A.drop("wheelchair_01", 33.3, 1.5, 40, (0, 78))
    # camp under the south gallery
    for i, x in enumerate((30.6, 32.9, 35.2)):
        cot(at(x, 4.2, 0, 90 if i != 1 else 84), blanket=("mblanket", "clothB", None)[i])
    A.luggage(33.7, 3.1, 10, 3), put("plastic_thermos", (31.9, 3.5)), put("boombox", (36.5, 4.5, 0, 200)), papers(33.4, 3.4, .003, 4, .4), put("russian_food_cans_01", (31.8, 4.6)), A.corpse("curl_man", 35.2, 4.2, 88, y=.42)
    # the signing that never happened, the toy shop bear
    table(at(42.6, 3.75, 0, 200), 1.5, .7, cloth="mcA"), sheet(at(43.7, 4.82, 1.55, 180), "ml_book", .6)
    for i in range(9):
        box(at(42.2 + .16 * (i % 5), 3.8, .74 + .03 * (i // 5), rnd.uniform(-10, 10) + 200), (-.07, -.1, 0), (.07, .1, .03), MATS["mcB"])
    chairs([(42.4, 4.5, 190, 1)]), bear(36.6, -4.2, 25, 1.35), sheet(at(36.0, -4.82, 1.7), "ml_teddy", .6)
    planter(31.1, -.2, 1.0, 1.0), put("hand_truck", (33.2, -4.55, 0, 20)), put("cardboard_box_01", (33.9, -4.4, 0, 10)), put("cardboard_box_01", (33.9, -4.4, .42, 32), s=.8)
    # behind the stair: what the people with blue wristbands left behind
    for i in range(9):
        put("trashbag", (48.4 + rnd.gauss(0, .5), -1.2 + rnd.gauss(0, .5), 0, rnd.uniform(0, 360)), s=1.1)
    for i in range(12):
        A.shoe(47.8 + rnd.gauss(0, .35), .5 + rnd.gauss(0, .3), side=rnd.random() < .4, mat=rnd.choice(("rubber", "panelwood", "mcA")))
    for i, z in enumerate((1.6, 2.2)):
        put("wheelchair_01", (50.2, z, 0, -80 + 20 * i))
    put("plastic_crate_01", (47.4, 1.3, 0, 8)), put("cardboard_box_01", (47.3, -.3, 0, 60)), A.garment(48.9, .3), A.garment(48.2, -.1)
    A.mark(at(50.35, 3.9, 0, -90) @ T((0, -.03, 1.6)), "w_nobeds", 1.6, 2), sheet(at(45.8, -2.72, 1.5), "ml_notice", .42, -2)


def banners():
    """Sale banners hung in the void from the third floor."""
    for x, s in ((11.0, -1), (33.4, 1), (43.0, -1)):
        tube([V3(x - .8, H3 - .05, s * 2.2), V3(x + .8, H3 - .05, s * 2.2)], .02, MATS["mgold"])
        for q in (-.7, .7):
            tube([V3(x + q, H3 - .05, s * 2.2), V3(x + q, H3 - .02, s * 2.72)], .008, MATS["miron"])
        for r in (0, 180):
            quad(at(x, s * 2.2 + (-.01 if r else .01), H3 - 1.65, r), 1.45, 3.1, pr("ml_fall"))


def gallery_shutter(x, s, no, side):
    """Housing, rails and button of a fire shutter across one gallery; the leaf itself is a live prop."""
    z0, z1 = sorted((s * (VW + .12), s * HW))
    box(Matrix(), (x - .22, -z1, H2 + 3.02), (x + .22, -z0, H2 + 3.52), MATS["bluemetal"], .02)
    for z in (z0 + .06, z1 - .06):
        box(at(x, z, H2), (-.09, -.06, 0), (.09, .06, 3.02), MATS["ironplate"], .005)
    for q in (-90, 90):
        F = at(x + (.225 if q > 0 else -.225), s * 3.8, H2 + 3.26, q)
        letters(F, f"{no} 号卷帘", .17, "mwhite", "black", .004)
        for e in (-1, 1):
            for k in range(3):
                box(F @ T((e * (.62 + k * .15), 0, -.18)) @ RY(30), (0, -.006, 0), (.07, 0, .36), MATS["yellowline"])
    B = at(x + side * .62, s * HW, H2 + 1.25, 180 if s > 0 else 0) @ T((0, -.16, 0))
    box(B, (-.09, -.05, -.13), (.09, .05, .13), MATS["yellowline"], .01), cylinder(B @ T((0, -.05, -.02)) @ RX(90), .045, .03, MATS["enamelred"], n=18), cylinder(B @ T((0, -.05, .085)) @ RX(90), .014, .014, MATS["exitglow"], n=10)


def dress_ring2():
    y = H2
    gallery_shutter(12.3, -1, "4", 1), gallery_shutter(37.4, 1, "5", -1)
    E = at(L, 0, y, -90)
    box(E, (-1.4, -.42, 2.62), (1.4, 0, 3.05), MATS["bluemetal"], .02), letters(E @ T((0, -.425, 2.84)), "SHUTTER 6", .17, "mwhite", "black", .004)
    box(E, (1.62, -.10, 1.1), (1.80, 0, 1.36), MATS["yellowline"], .01), cylinder(E @ T((1.71, -.10, 1.2)) @ RX(90), .045, .03, MATS["enamelred"], n=18), cylinder(E @ T((1.71, -.10, 1.31)) @ RX(90), .014, .014, MATS["redglow"], n=10)
    # west landing
    # west landing: the registration post, cots and cases left where the line broke
    lift = lambda fn, *a, **k: _raise(y, fn, *a, **k)
    lift(table, at(.95, 2.0, 0, 90), 1.9, .75, cloth="wbB"), sheet(at(.03, 3.38, y + 1.15, 90), "ml_line", .95), papers(.95, 2.1, y + .74, 6, .18), lift(crate, 1.0, 1.45, 90, .735, .4, .28, .22, lid=False)
    for k, (x, z, a) in enumerate(((.55, -1.5, 80), (.55, -2.15, 95), (.6, -2.8, 88), (.55, -3.4, 100))):
        put("vintage_suitcase", (x, z, y, a), only=None if k % 2 else "suitcase_01")
    lift(cot, at(2.2, -3.9, 0, 80), blanket="mblanket"), lift(cot, at(4.4, -4.35, 0, 90), blanket="clothB"), A.corpse("sit_woman", 1.5, 3.9, 215, y=y, pool=.7), bear(4.3, -3.55, -60, .34, y), A.drop("plastic_monobloc_chair_01", 1.9, 1.5, 40, (90, 0), y=y), put("plastic_monobloc_chair_01", (1.75, 2.5, y, -80)), A.shoe(2.6, -2.9), put("wheelchair_01", (6.6, -4.2, y, 200))
    for k, c in enumerate("WWYWB"):
        band(1.0 + .12 * k, 2.6 - .1 * (k % 2), c, y + .74)
    lamp("SPOT", V3(3.0, y + 3.9, .8), 190, (1, .72, .42), .1, aim=V3(.9, y + .4, 1.4), angle=85, blend=.7), I.ceiling_lamp(at(1.4, -3.6, H3 - .28), .9, True, 60)
    A.trace(1.2, -.2, "drag0", .9, 90, y), flat(1.9, .4, y + .006, 1.2, .8, "blooddry")
    # knotted sheets over the rail
    tube([V3(20.6, y + 1.0, -2.82), V3(20.6, y + 1.09, -2.70), V3(20.65, y - .6, -2.5), V3(20.6, y - 1.6, -2.45), V3(20.75, y - 2.6, -2.5)], .05, MATS["linen"])
    for q in (1.0, -.2, -1.1, -2.0):
        lathe(at(20.64, -2.5 if q < 1 else -2.8, y + q), [(0, -.08), (.08, -.03), (.08, .03), (0, .08)], MATS["linen"], 10)
    # bridge: overturned tables, spent cases
    A.drop("wooden_table_02", 24.15, -1.7, 90, (90, 0), y=y, s=.75), A.casings(24.9, -1.2, 26, .25, y), A.corpse("sit_cop", 24.05, 1.5, 60, y=y, pool=.8)
    # north side: Rosalind's dummies were dragged out as decoys
    mannequin(14.0, -4.35, 20, "reach", "mcA", "mcF", y), mannequin(20.9, -4.45, -15, "stand", "mcC", "mcB", y, headless=True), lying_mannequin(22.6, -3.5, 40, y, top="mcD", low="mcC")
    planter_at(27.0, -4.55, y), A.garment(9.8, -3.7, y=y)
    # south side: queue for the studio's ID photographs, wash line, a wrecked cart
    for i, x in enumerate((10.2, 10.9, 11.6)):
        put("plastic_monobloc_chair_01", (x, 4.55, y, 180 + rnd.uniform(-9, 9)))
    sheet(at(12.6, 4.8, y + 1.5, 180), "ml_tags", .6, 2), tube([V3(16.5, y + 2.05, 2.72), V3(20.4, y + 2.05, 2.72)], .006, MATS["black"], sag=.10)
    for k, (c, w, d) in enumerate((("linen", .62, .80), ("mcC", .34, .55), ("mcE", .30, .50), ("linen", .50, .62), ("mwhite", .26, .42))):   # washing along the rail, out of the way
        I.curtain(at(17.0 + k * .72, 2.72, y, 0), w, 1.95 - d, 1.95, c, 3, .02)
    lamp("SPOT", V3(18.4, y + 3.7, 4.5), 60, (1, .74, .44), .08, aim=V3(18.7, y + 1.3, 2.7), angle=75, blend=.8)
    A.drop("hand_truck", 29.8, 4.4, 30, (80, 0), y=y), papers(33.0, 3.9, y + .003, 5, .4), A.corpse("prone_man", 35.4, 3.8, 80, y=y, pool=1.1), sheeted(43.6, 4.4, 88, y)
    planter_at(37.6, 4.55, y), put("wheelchair_01", (31.3, 4.3, y, 120))
    # east landing: the last checkpoint before the skybridge; whoever held it turned the desk round
    for k in range(5):
        for j in range(3 - (k == 4)):
            box(at(48.1 + .55 * k * .55, 2.35 - .52 * k, y + .17 * j, 100 + rnd.uniform(-8, 8)), (-.30, -.17, 0), (.30, .17, .19), MATS["linen"], .07)
    A.corpse("sit_cop", 49.95, 2.55, -90, y=y, pool=.9), A.corpse("prone_man", 47.9, -2.9, 30, y=y, pool=1.0), A.trace(48.7, -.2, "drag1", 1.0, 90, y), A.casings(48.7, 1.5, 30, .35, y), _raise(y, flood, 47.7, -4.3, 220, V3(49.6, 1.0, .4), 1300, 1.9), A.luggage(45.4, -4.0, 10), lamp("SPOT", V3(49.2, y + 4.1, 0), 450, (.86, .94, 1), .10, aim=V3(49.6, y, 0), angle=105, blend=.6), K.tube_light(at(49.5, 0, H3 - .30, 90), 1.2, 1), box(at(L, -HW, y, -90), (4.60, -.10, 2.36), (5.40, -.02, 2.56), MATS["exitglow"], .01), letters(at(L, -HW, y, -90) @ T((5, -.105, 2.46)), "SKYBRIDGE", .11, "mwhite", "black", .003), glow_(48.9, y + 2.2, .2, 22, (.5, 1, .7)), band(48.4, .4, "B", y), band(48.6, -.7, "B", y)
    sheet(at(L - .12, 0, y + 2.95, -90), "ml_bridge", 3.4), put("metal_office_desk", (49.6, -2.9, y, -88), s=.9), put("clipboard", at(49.5, -2.8, y + .70, 40)), rope_at([(48.2, -1.5), (49.7, -1.5)], y), rope_at([(48.2, 1.5), (49.7, 1.5)], y)
    A.bullets(at(L, -HW, y, -90), 6.6, 1.4, 14, .5, .3), A.mark(at(L, -HW, y, -90) @ T((3.2, -.02, 1.5)), "w_ran", 1.2, -3), A.luggage(47.6, 3.4, 60, 0), put("potted_plant_01", (49.9, 4.4, y))


def glow_(x, y, z, e, col):
    lamp("POINT", V3(x, y, z), e, col, .15)


def _raise(y, fn, *a, **k):
    """Run a floor-level builder and lift everything it made to height y."""
    old = set(bpy.data.objects)
    fn(*a, **k)
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - old:
        if o.users_collection and o.parent is None:
            o.matrix_world = T((0, 0, y)) @ o.matrix_world


def planter_at(x, z, y, w=1.3):
    old = set(bpy.data.objects)
    planter(x, z, w, .5)
    for o in set(bpy.data.objects) - old:
        if o.users_collection:
            o.matrix_world = T((0, 0, y)) @ o.matrix_world


def rope_at(p, y):
    old = set(bpy.data.objects)
    rope(p)
    for o in set(bpy.data.objects) - old:
        o.matrix_world = T((0, 0, y)) @ o.matrix_world


def room_atriumw():
    atrium(near=(0, 30)), fire_line(), banners(), dress_west(), dress_east(), dress_ring2()
    hall_light((0, 30))
    lamp("POINT", V3(18.45, 2.9, -4.2), 40, (1, .5, .25), .3), lamp("POINT", V3(14.3, 2.7, -4.0), 26, (.1, .9, .85), .3)


reg("m_atriumw", "中庭西", room_atriumw,
    [((22.9, 6.9, 1.5), (8.5, 1.4, -.5), 27), ((13.4, .95, 4.1), (3.0, 1.7, .4), 26), ((21.6, 2.3, 4.55), (9.0, .9, 3.5), 30), ((9.6, 2.5, -4.5), (22.5, .9, -3.3), 28), ((16.2, 1.25, 2.4), (28.0, 1.9, -.9), 27), ((8.6, 3.5, -4.4), (1.2, .5, -2.6), 25), ((2.3, 7.3, -2.2), (9.6, 1.5, .9), 26)],
    [[.2, -4.8, 28.7, -1.5], [11.7, -1.5, 28.7, 1.5], [.2, 1.5, 28.7, 4.8], [.2, -1.5, 3.4, 1.5], [3.5, .15, 11.7, 1.25]],
    [("m_dept", 2.05, -5, 0, 1.2), ("m_drug", 14.35, -5, 0, 1.2), ("m_tool", 22.55, -5, 0, 1.2), ("m_cctv", 10.25, 5, 180, 1.2), ("m_clock", 18.45, 5, 180, 1.2), ("m_atriume", 29.0, 0, -90, 4.6), ("m_ring2", 4.2, .7, 90, 1.0)],
    [(26.0, -1.75, .74, "登记桌上，电脑旁"), (18.9, .95, .2, "干涸喷泉池里"), (14.0, 1.0, .97, "配钥匙小车上"), (2.6, 2.3, .1, "堵门的尸体旁"), (28.1, 3.7, .1, "卷帘前摔开的行李")],
    [(.6, 0, "正门从外面用铁链锁死，玻璃后全是死人"), (1.4, .8, "堵门的家具：里面的人先想出去，后来又怕外面进来"), (23.7, 0, "横幅：七号公共避难所，克洛诺斯制药赞助"), (26, -.8, "登记桌：姓名、住址、抽血、手环；没有手环不发饭"), (24.4, 2.7, "手环颜色说明：绿色留下，黄色复查，蓝色跟护卫走"), (28.8, -3.8, "侧面卷帘上的血字：放我们出去"), (18.45, 0, "干涸的喷泉，许愿硬币和一只玩具熊"), (12.3, 2.7, "商场导览牌"), (10.6, -.7, "停摆的扶梯，一条被轮椅和行李塞死")],
    [(20.0, -3.6), (16.0, 3.7), (24.0, .2), (7.5, 3.6), (12.6, -1.8)], ["二号消防卷帘中间一扇 x=29 z=-2.4..2.4 高3.55（升起后通中庭东）", "钟表店门口的小卷帘 (18.45,5) 宽1.2 高2.2，从店里升起", "收割者撞破天窗后落下的玻璃和铁架，落点约 (21,0)"],
    lambda x, z: escY(x) if x < ESC[0] and 0 < z < 1.4 and x > 3.45 else 0.0, "x<10.8&&x>3.45&&z>0&&z<1.4?Math.min(4.8,(10.8-x)*4.8/6.2):0", dict(dust=.40, grime=.65, fade=.12), dict(target=.21, fog=.012, sat=1.05, black=.008))


def room_atriume():
    atrium(near=(28, L)), fire_line(), banners(), dress_east(), dress_west(), dress_ring2()
    hall_light((28, L))
    flood(35.6, -2.0, 60, (41.5, 1.6, .2), 700), lamp("POINT", V3(39.5, 2.7, -4.1), 30, (1, .55, .15), .3), lamp("POINT", V3(47.4, 3.6, -2.2), 95, (.72, .88, 1), .12), K.caged_bulb(at(L, -3.4, 2.3, -90) @ RX(90), 34, True, (1, .12, .05))
    K.tube_light(at(47.6, -2.2, H2 - .3, 90), 1.2, 0), K.tube_light(at(48.4, 1.2, H2 - .3, 90), 1.2, 1)


reg("m_atriume", "中庭东", room_atriume,
    [((30.2, .85, 2.3), (44.0, 3.0, -.6), 25), ((47.8, 7.5, 1.9), (37.4, 1.4, -.4), 27), ((45.2, 2.2, 3.9), (32.5, .8, 3.7), 28), ((45.4, 2.3, -3.9), (32.0, .9, -3.7), 28), ((45.6, 2.5, 4.5), (50.0, .5, -.9), 22), ((29.6, 5.6, -2.4), (36.4, .5, .9), 27)],
    [[29.3, -4.8, 38.5, 4.8], [38.5, -4.8, 47.0, -2.25], [38.5, 2.25, 47.0, 4.8], [47.0, -4.8, 50.3, 4.8], [38.5, -1.8, 46.7, 1.8]],
    [("m_atriumw", 29.0, 0, 90, 4.6), ("m_lift", 31.1, -5, 0, 1.6), ("m_toy", 39.5, -5, 0, 1.2), ("m_book", 39.5, 5, 180, 1.2), ("m_ring2", 46.4, 0, -90, 3.6)],
    [(42.4, 3.5, .78, "签名售书桌，书堆旁"), (48.0, .4, .05, "台阶背后的鞋堆里"), (32.9, 4.2, .45, "行军床上"), (38.3, 1.15, .1, "蜡烛旁"), (33.9, -4.4, .8, "货梯旁的纸箱上")],
    [(38.4, 1.95, "台阶柱脚贴满寻人启事，底下点着蜡烛"), (37.2, 0, "指示牌：健康筛查，三楼"), (48.6, -.6, "台阶背后：没收的行李、成堆的鞋、两把空轮椅。戴蓝腕带上楼的人没有下来"), (50.3, 3.9, "墙上的字：没有床位了"), (42.6, 3.6, "作家签名售书会，九月二十六日"), (36.6, -4.0, "玩具店的大熊巴纳比")],
    [(35.5, .3), (41.5, -3.6), (44.0, 3.2), (49.0, 2.4), (32.0, 1.8)], ["二号消防卷帘中间一扇 x=29 z=-2.4..2.4 高3.55", "货梯门 (31.1,-5) 宽1.6 高2.3"],
    lambda x, z: stairY(x) if STAIR[0] < x < 46.9 and -2.05 < z < 2.05 else 0.0, "x>38.8&&x<46.9&&z>-2.05&&z<2.05?Math.min(4.8,(x-38.8)*4.8/7):0", dict(dust=.40, grime=.65, fade=.12), dict(target=.21, fog=.012, sat=1.05, black=.008))


def room_ring2():
    atrium(sun=6.5, bridge_rail=False), fire_line(), banners(), dress_west(), dress_east(), dress_ring2()
    hall_light((0, L))
    lamp("POINT", V3(18.45, H2 + 2.5, -4.2), 40, (1, .15, .35), .3), lamp("POINT", V3(39.5, H2 + 2.5, -4.2), 34, (.1, .9, .85), .3), lamp("POINT", V3(2.1, H2 + 2.4, -4.2), 30, (1, .6, .15), .3)


reg("m_ring2", "二楼回廊和桥", room_ring2,
    [((9.6, 7.3, -4.5), (1.4, 5.2, .3), 25), ((37.6, 7.9, 1.2), (24.4, 5.5, -.2), 34), ((22.6, 6.9, 4.6), (9.8, 5.4, 3.5), 30), ((25.0, 7.0, -4.6), (11.0, 5.4, -3.6), 30), ((28.0, 7.0, -4.6), (41.0, 5.4, -3.4), 28), ((45.6, 7.1, 4.6), (32.0, 5.4, 3.5), 28), ((43.6, 7.7, -3.5), (50.4, 5.2, .9), 24)],
    [[.2, -4.8, 50.3, -2.75], [.2, 2.75, 50.3, 4.8], [.2, -2.75, 3.4, 2.75], [46.95, -2.75, 50.3, 2.75], [23.85, -2.75, 25.35, 2.75], [3.4, .15, 4.6, 1.25], [45.9, -1.8, 46.95, 1.8]],
    [("m_atriumw", 4.4, .7, -90, 1.0), ("m_atriume", 46.0, 0, 90, 3.6), ("m_food", 2.05, -5, 0, 1.2), ("m_cook", 0, 0, 90, 1.1), ("m_dress", 18.45, -5, 0, 1.2), ("m_lift", 31.1, -5, 0, 1.6), ("m_music", 39.5, -5, 0, 1.2), ("m_photo", 14.35, 5, 180, 1.2), ("m_wc", 26.8, 5, 180, 1.2), ("m_staff2", 39.5, 5, 180, 1.2), ("m_bridge", L, 0, -90, 1.6)],
    [(24.2, 1.6, .1, "桥上警员尸体旁"), (49.6, -2.9, .72, "连廊检查桌上"), (10.9, 4.5, .45, "照相馆外的塑料椅上"), (31.3, 4.3, .5, "轮椅上")],
    [(20.6, -3.0, "拴在栏杆上的床单绳，不够长"), (24.5, 0, "桥上的掀翻桌子和弹壳，警员在这里守到最后"), (14.0, -4.3, "被拖出来当诱饵的假人"), (12.6, 4.7, "照相馆门口排队拍证件照的椅子和手环说明"), (50.4, 0, "指示牌：空中连廊，通往港口广播"), (50.3, -2.0, "墙上的弹孔和血字"), (19.2, 3.9, "晾衣绳：有人在这里住了好几天")],
    [(20.5, -3.8), (24.6, -.3), (33.5, 3.9), (43.0, -3.9), (8.0, 3.9), (48.5, 2.2)], ["货梯门 (31.1,-5)", "后厨的捷径门 (0,0)，从后厨一侧打开", "员工楼梯门 (39.5,5)，从楼梯间一侧打开", "四号卷帘：北廊西段 x=12.3 z=-5..-2.6 高3.0，按钮 (12.9,-4.8)", "五号卷帘：南廊东段 x=37.4 z=2.6..5 高3.0，按钮 (36.8,4.8)", "六号卷帘：连廊大厅门前 x=50.1 z=-1.2..1.2 高2.6，按钮和锁灯 (50.4,1.7)", "桥东侧栏杆中间三格 x=25.5 z=-1.5..1.5 高1.05（冲撞时断开）", "收割者第一次登场：撞破天窗，回廊上碎玻璃一层"],
    lambda x, z: H2, "4.8", dict(dust=.40, grime=.65, fade=.12), dict(target=.21, fog=.012, sat=1.05, black=.008))


def dress_ring3():
    y = H3
    # the screening queue, kept in line by ropes and arrows
    for a in ((8.6, 9.9, 11.2), (16.4, 17.7, 19.0)):
        rope_at([(x, 3.35) for x in a], y)
    for x in (6.6, 9.4, 12.2, 17.0, 20.4, 23.2):
        G = at(x, 3.95, y + .004, 0)
        mesh("arrow", [(-.35, -.05, 0), (.05, -.05, 0), (.05, -.16, 0), (.38, 0, 0), (.05, .16, 0), (.05, .05, 0), (-.35, .05, 0)], [tuple(range(7))], G if x < 14 else G @ RZ(180), MATS["mcA" if x > 14 else "mwhite"])
    for i, x in enumerate((8.6, 9.2, 9.8, 10.4, 11.0)):
        (A.drop("plastic_monobloc_chair_01", x, 4.5, 170, (90, 0), y=y) if i == 3 else put("plastic_monobloc_chair_01", (x, 4.55, y, 180 + rnd.uniform(-8, 8))))
    A.hospital_bed(at(18.6, 4.42, y, 90), "linen"), sheeted(23.2, 4.45, 90, y), sheeted(24.4, 3.6, 70, y)
    A.trace(16.0, 4.0, "drag1", .9, 90, y), flat(20.8, 3.9, y + .006, 1.5, .9, "blood"), sheet(at(12.0, 4.82, y + 1.6, 180), "ml_tags", .8, 1), sheet(at(24.9, 4.82, y + 1.6, 180), "ml_bio", .5)
    # west end: the arcade's neon, a barricade that failed
    A.glass_bits(.5, -2.1, 160, .5, y), put("bar_chair_round_01", (1.0, 1.7, y), s=.9), A.drop("bar_chair_round_01", 1.5, -1.4, 40, (90, 0), y=y, s=.9), bear(.45, 2.3, 100, .42, y), A.trace(1.5, .2, "drag0", 1.0, 90, y)
    A.drop("metal_office_desk", 2.0, -3.4, 60, (90, 0), y=y, s=.85), A.drop("SchoolChair_01", 1.4, -2.0, 100, (90, 0), y=y), put("trashbag", (.7, 2.6, y)), A.drop("painted_wooden_bench", 1.2, 3.7, 95, (90, 0), y=y, s=.8)
    # north: outside the beds, washing bowls and shoes set out in pairs
    for i in range(7):
        A.shoe(15.2 + i * .36, -4.62, 180 + rnd.uniform(-9, 9), mat=rnd.choice(("rubber", "panelwood", "mcA"))), A.shoe(15.32 + i * .36, -4.62, 180 + rnd.uniform(-9, 9), mat="rubber")
    put("wooden_bucket_02", (20.2, -4.5, y)), A.corpse("sit_medic", 22.4, -4.6, 0, y=y, pool=.9), papers(23.1, -3.9, y + .003, 5, .35), put("medical_box", (23.2, -4.4, y, 30))
    put("trashbag", (27.0, -4.4, y)), put("trashbag", (27.5, -4.5, y, 80)), put("cardboard_box_01", (28.2, -4.5, y, 12))
    # east: the cinema front
    E = at(L, -HW, y, -90)
    box(E, (2.6, -.75, 2.65), (7.4, 0, 3.35), MATS["mcA"], .03)
    for q in (2.62, 3.32):
        for k in range(24):
            globe(E @ T((2.7 + k * .2, -.79, q)), k % 5 != 0, 0, .032)
    neon(E @ T((5, -.80, 3.72)), "子午线", .62, "ntube_y", (1, .6, .2), 90), letters(E @ T((5, -.77, 3.10)), "THE LONG WHARF   7:15   9:40", .2, "mblack", "black", .003), letters(E @ T((5, -.77, 2.82)), "SHELTER GUESTS WATCH FREE", .17, "mblack", "black", .003)
    for x, n in ((1.4, "ml_film1"), (3.2, "ml_film2"), (6.8, "ml_film3"), (8.6, "ml_film1")):
        box(E, (x - .44, -.05, .75), (x + .44, 0, 2.05), MATS["mgold"], .01), sheet(E @ T((x, -.05, 1.4)), n, .74, emit=.7 if x < 6 else 0)
    rope_at([(47.9, -2.4), (48.0, -3.6), (46.2, -3.7)], y), A.garment(48.6, 2.6, "mcA", y=y), A.corpse("prone_man", 47.9, 3.7, 20, y=y, pool=1.0), put("ArmChair_01", (49.8, 4.2, y, -130)), A.drop("metal_trash_can", 49.6, -4.4, 10, (90, 0), y=y, only="metal_trash_can_rust")
    # south-east: the staff door, mattresses against the wall
    for i in range(3):
        box(at(39.4 + i * .16, 4.7, y) @ RX(-9), (-.9, -.10, 0), (.9, .04, 1.0), MATS["mattress"], .04)
    put("industrial_storage_cart", (35.2, 4.4, y, 90)), A.body_bag(33.0, 4.4, 92, y), A.body_bag(33.1, 3.75, 88, y)


def room_ring3():
    atrium(sun=7.0), fire_line(), dress_west(), dress_east(), dress_ring2(), dress_ring3(), banners()
    hall_light((0, L))
    lamp("POINT", V3(14.35, H3 + 2.2, 4.0), 40, (.75, .92, 1), .2), lamp("POINT", V3(43.7, H3 + 2.4, -4.2), 30, (1, .6, .15), .3)


reg("m_ring3", "三楼回廊", room_ring3,
    [((9.4, 11.9, -4.5), (.9, 9.9, .6), 25), ((5.4, 11.3, 4.6), (18.5, 10.0, 3.6), 30), ((24.0, 11.0, 1.4), (17.0, 10.3, -4.4), 27), ((30.6, 11.6, 4.6), (20.0, 9.9, 3.7), 30), ((25.4, 11.7, -4.6), (38.8, 10.0, -3.6), 30), ((41.4, 12.2, -3.8), (50.4, 10.4, .8), 24), ((49.9, 11.8, 2.4), (37.5, 9.9, 3.8), 27)],
    [[.2, -4.8, 50.3, -2.75], [.2, 2.75, 50.3, 4.8], [.2, -2.75, 3.4, 2.75], [46.95, -2.75, 50.3, 2.75]],
    [("m_arcade", 0, 0, 90, 1.6), ("m_boss", 2.05, 5, 180, 1.2), ("m_beds", 18.45, -5, 0, 1.2), ("m_lift", 31.1, -5, 0, 1.6), ("m_ticket", 43.7, -5, 0, 1.2), ("m_blood", 14.35, 5, 180, 1.2), ("m_iso", 26.8, 5, 180, 1.2), ("m_staff2", 43.7, 5, 180, 1.2), ("m_cinema", L, 0, -90, 1.6)],
    [(23.2, -4.4, .15, "医护尸体旁的药箱"), (18.6, 4.4, .6, "走廊病床上"), (35.2, 4.4, .8, "推车上"), (49.8, 4.2, .4, "影院门口的扶手椅上")],
    [(14.35, 4.8, "健康筛查入口：排队的椅子、地上的箭头，白箭头进去，红箭头出来只通向隔离间"), (12.0, 4.8, "手环颜色说明"), (24.4, 3.6, "隔离间门外盖着白布的人"), (33.0, 4.1, "推车和装好的尸袋，还没来得及从货梯运走"), (16.5, -4.6, "床位室门口一双双摆整齐的鞋"), (50.4, 0, "影院招牌：避难者免费观影"), (.3, 0, "街机厅的霓虹还亮着，用的是应急电路")],
    [(20.8, 3.9), (29.0, -3.8), (38.0, 3.8), (2.0, 1.5), (47.6, .6)], ["货梯门 (31.1,-5)"],
    lambda x, z: H3, "9.4", dict(dust=.40, grime=.65, fade=.12), dict(target=.21, fog=.012, sat=1.05, black=.008))
