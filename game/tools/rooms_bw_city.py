"""Blackwater City: the new names on every sign, room registration for the city areas, and the apartment's second floor and the yard behind Cannery Street."""
import json
import math
import re
import sys
from pathlib import Path

import aftermath as A
import grade
import interiors as I
import kit
import rooms_civic as RC
import rooms_side as RS
import sets as K
from interiors import RX, RY, at, debris, flat, lathe, papers, polished, put, quad, tube, wall_frame, wire
import rooms_bw_zh as ZH
from kit import MATS, RZ, T, box, cylinder, lamp, plain, rnd, textured
from mathutils import Matrix, Vector

OUT = Path(__file__).resolve().parents[1] / "design" / "黑水市" / "房间"
WARM, SODIUM, MOON, COLD, RED = (1, .70, .40), (1, .62, .28), (.45, .62, 1), (.78, .92, 1), (1, .08, .05)

# ---------------------------------------------------------------- the city's names. Signs written by the shared makers are translated here
NAMES = [(r"HOLLIN BAY TRANSIT", "BLACKWATER TRANSIT"), (r"HOLLIN BAY  ·  CAR 17", "BLACKWATER  ·  CAR 3"), (r"HEALTHIER HOLLIN BAY", "HEALTHIER BLACKWATER"), (r"HOLLIN BAY", "BLACKWATER"), (r"HARBOR PRECINCT", "BLACKWATER POLICE"), (r"TO SERVE THE HARBOR", "ON THE AIR SINCE 1951"),
         (r"HARBOR POST", "BLACKWATER POST"), (r"HARBOR MUTUAL", "RIVER MUTUAL"), (r"COLD HARBOR", "NORTH SHORE"), (r"ST\. AGNES HOSPITAL", "CITY HOSPITAL"), (r"ST\. AGNES", "CITY HOSPITAL"), (r"GREENWAY", "KRONOS"), (r"ALDER PARK", "RIVERSIDE PARK"), (r"BAY LAUNDRY", "RIVER LAUNDRY"), (r"I\. VOSS|VOSS", "A. KLEIN")]


def rename(s):
    for a, b in NAMES:
        s = re.sub(a, b, s)
    return s


if not hasattr(kit, "text_raw"):
    kit.text_raw = kit.text

    def _text(F, s, *a, **k):
        return kit.text_raw(F, rename(s), *a, **k)
    for _m in list(sys.modules.values()):
        if getattr(_m, "text", None) is kit.text_raw:
            _m.text = _text
    I.printed_raw = I.printed

    def _printed(name, file, *a, **k):
        return I.printed_raw(name, f"bw_{file}" if (I.PRINTS / f"bw_{file}").exists() else file, *a, **k)
    for _m in list(sys.modules.values()):
        if getattr(_m, "printed", None) is I.printed_raw:
            _m.printed = _printed
    A.mark_raw = A.mark
    A.mark = lambda M, name, *a, **k: A.mark_raw(M, f"bw_{name}" if (I.PRINTS / f"bw_{name}.png").exists() else name, *a, **k)
text = kit.text


def art(name, draw, size, bg="#e8e2d2", **kw):
    """Printed matter of these areas (bwx_<name>.jpg), drawn again whenever this file is newer."""
    from PIL import Image, ImageDraw
    f = I.PRINTS / f"bwx_{name}.jpg"
    if not f.exists() or f.stat().st_mtime < max(Path(m.__file__).stat().st_mtime for m in list(sys.modules.values()) if getattr(m, "__name__", "").startswith(("rooms_bw", "rooms_hosp"))):
        im = Image.new("RGB", size, bg)
        draw(im, ZH.Draw(ImageDraw.Draw(im)))
        im.save(f, quality=90)
    MATS.pop(f"bwx_{name}", None)
    return I.printed(f"bwx_{name}", f.name, **kw)


def font(kind, size):
    from PIL import ImageFont
    if kind == "sans":
        return ImageFont.truetype(kit.FONT, size)
    return ImageFont.truetype(str(next(p for p in (kit.ASSETS.parent / "fonts" / "ttf", kit.ASSETS / "fonts") if p.exists()) / f"{kind}.ttf"), size)


def lines(*rows):
    """draw function for art(): rows of (x, y, text, font kind, size, colour)."""
    def go(im, d):
        for x, y, s, f, z, c in rows:
            d.multiline_text((x, y), s, font=font(f, z), fill=c, anchor="mm", align="center", spacing=int(z * .35))
    return go


# ---------------------------------------------------------------- registration: picture data for the renderer, room data for the game
def reg(rid, name, fn, cams, walk, doors, items=(), examine=(), enemies=(), live=(), floory=None, js="0", weather=None, look=None, py="rooms_bw_city.py"):
    """cams: (position, target, lens[, roll]); doors: (to, x, z, yaw[, width]); yaw is where somebody coming in looks: 0 south, 90 east, 180 north, -90 west."""
    import rooms_bw_look as LK
    fn, cams, look, look2 = LK.apply(rid, fn or (I.ROOMS.get(rid) if rid in LK.LOOK else None), cams, look or grade.LOOKS.get(rid))
    c_ = rid + "_" if rid[-1].isdigit() else rid                             # apt304 -> apt304_1: the renderer finds the room by cutting the number off
    for k in [k for k in I.CAMERAS if k.rstrip("0123456789") == c_]:
        del I.CAMERAS[k]
    for i, c in enumerate(cams):
        I.CAMERAS[f"{c_}{i + 1}"] = tuple(c)
    I.WALK[rid], I.FLOOR_Y[rid] = [list(w) for w in walk], floory or (lambda x, z: 0.0)
    if fn or rid in I.ROOMS:
        I.ROOMS[rid] = ZH.room(fn or I.ROOMS[rid])
    if weather or rid not in I.WEATHER:
        I.WEATHER[rid] = weather or dict(dust=.45, grime=.75, fade=.25)
    if look:
        grade.LOOKS[rid] = grade.LOOKS[c_] = look
    if c_ != rid:
        I.ROOMS[c_], I.WEATHER[c_], I.WALK[c_], I.FLOOR_Y[c_] = I.ROOMS.get(rid), I.WEATHER[rid], I.WALK[rid], I.FLOOR_Y[rid]
    data = dict(id=rid, name=name, walk=I.WALK[rid], floorY=js, doors=[dict(to=d[0], x=d[1], z=d[2], yaw=d[3], w=d[4] if len(d) > 4 else 1.1) for d in doors],
                cams=[dict(id=f"{c_}{i + 1}", pos=list(c[0]), look=list(c[1]), lens=c[2]) for i, c in enumerate(cams)],
                items=[dict(x=a, z=b, h=h, where=w) for a, b, h, w in items], examine=[dict(x=a, z=b, what=w) for a, b, w in examine],
                enemies=[dict(x=a, z=b) for a, b in enemies], live=list(live), py=py)
    if look2:
        data["look2"] = True
    old = OUT / f"{rid}.json"
    if old.exists() and "states" in (o := json.loads(old.read_text())):      # later states are added by the room's own file; keep them so that nothing is written twice
        data["states"] = o["states"]
    s, p = json.dumps(data, ensure_ascii=False, indent=1), OUT / f"{rid}.json"
    if OUT.exists() and (not p.exists() or p.read_text() != s):
        p.write_text(s)


OLD = dict(office=(-3, -2.5, 3, 2.5), storage=(-3.5, -3, 3.5, 3), hotel=(-5.5, -4.5, 5.5, 4.5), subway=(-10.4, -2.45, 10.4, 3.95), train=(-7.2, -1.3, 7.2, 1.3), astair=(-3.2, -3.2, 3.2, 3.2), squad=(-6.2, -4.2, 6.2, 4), tunnel=(-8.5, -1.7, 5.9, 1.5),
           diner=(-5, -3.5, 5, 3.5), kitchen=(-4, -3, 4, 3), drug=(-4, -3.25, 4, 3.25), upper=(-6, -1.2, 6, 1.2), r203a=(-3.2, -2.5, 3.2, 2.5), r206a=(-3.2, -2.5, 3.2, 2.5), chief=(-3.7, -2.9, 3.7, 2.9), pump=(-3.8, -2.8, 3.8, 2.8))


def keep(rid, name, doors, items=(), examine=(), enemies=(), live=(), js="0", py="", walk=None):
    """Data file for a room whose set and cameras stay as they are."""
    n = sorted((k for k in I.CAMERAS if k.rstrip("0123456789") == rid), key=lambda k: int(k[len(rid):]))
    reg(rid, name, None, [I.CAMERAS[k] for k in n], walk or I.WALK.get(rid) or [list(OLD[rid])], doors, items, examine, enemies, live, I.FLOOR_Y.get(rid), js, py=py)


def L(kind, x, y, z, e, col, size=.1, aim=None, **k):
    return lamp(kind, at(x, z, y).translation, e, col, size, aim=at(aim[0], aim[2], aim[1]).translation if aim else None, **k)


def side_mats():
    RS.side_extras(), RC.extras(), RC.street_extras()
    for n, c, e in (("signW", (1, .84, .60), .9), ("skyred", (.20, .055, .03), .5), ("farwin", (1, .60, .28), 1.4), ("fog", (.10, .11, .13), .25)):
        plain(n, c, .4, emit=e)
    plain("bluesteel", (.05, .08, .13), .4, .5), plain("plasticblue", (.03, .10, .30), .35), plain("water", (.32, .38, .40), .05, coat=1.0)


def outdoor():
    """Everything the street kit expects, plus this file's own materials."""
    import rooms_lower
    side_mats(), rooms_lower.street_materials()


def bottles_row(x0, z0, dx, dz, n, y=0.0):
    """Tap water put out in jars and jugs."""
    for i in range(n):
        x, z, h, r = x0 + dx * i + rnd.uniform(-.02, .02), z0 + dz * i + rnd.uniform(-.02, .02), rnd.uniform(.14, .24), rnd.uniform(.045, .06)
        lathe(at(x, z, y), [(0, .002), (r, .002), (r, h * .84), (r * .78, h * .92), (r * .78, h), (r * .72, h)], MATS["shard"], 18)      # preserving jar, tin lid
        cylinder(at(x, z, y + .006), r * .93, h * rnd.uniform(.55, .78), MATS["water"], n=18), cylinder(at(x, z, y + h - .012), r * .84, .022, MATS["steel"], n=18)


# ---------------------------------------------------------------- second floor, the end of the corridor: the caretaker nailed the window shut from inside
def broken_window(F, w, h):
    """Gap from the floor up: sill wall, stone reveal, splintered sash; the boards over it are a live prop."""
    box(F, (-w / 2, 0, 0), (w / 2, .30, .70), MATS["paperolive"]), box(F, (-w / 2 - .06, -.10, .70), (w / 2 + .06, .32, .75), MATS["panelwoodH"], .01)
    for s in (-1, 1):
        box(F, (s * w / 2 - .05, .0, .75), (s * w / 2 + .05, .32, h), MATS["panelwood"], .006), box(F, (s * (w / 2 + .07) - .08, -.04, .10), (s * (w / 2 + .07) + .08, .02, h + .1), MATS["panelwood"], .008)
    box(F, (-w / 2 - .16, -.05, h), (w / 2 + .16, .3, h + .14), MATS["panelwoodH"], .01)
    box(F, (-w / 2, .14, h - .42), (w / 2, .18, h - .36), MATS["panelwood"]), box(F, (-.02, .14, h - .42), (.02, .18, h), MATS["panelwood"])
    for x, a, l in ((-.42, 8, .5), (-.30, -14, .3), (.36, -6, .62), (.46, 12, .35)):                 # what is left of the lower pane
        q = F @ T((x, .16, .75)) @ RY(a)
        I.mesh("shard", [(-.07, 0, 0), (.08, 0, 0), (.01, 0, l)], [(0, 1, 2)], q, MATS["shard"])


def room_a_win():
    side_mats()
    I.DOORS["bw_window"] = broken_window
    H = 2.75                                                                # 图纸的二楼层高是 3.96 米，但抬高后这张基准画面的细节从 4.37 掉到 3.35，
                                                                            # 花纹墙纸和壁灯的读数没了，所以这一间按总监督的意思保留旧层高
    I.floor(-5, -1.15, 5, 1.15, "hallfloor"), I.floor(-5, 1.15, -2.1, 4.6, "hallfloor"), I.runner_strip(-4.6, 0, 4.7, 0, 1.15)
    A.torn_ceiling(-5, -1.15, 5, 1.15, H, "ceilwet", [(.9, -.2, .55, .4)])
    box(at(-3.5, 2.9), (-1.6, -1.7, 5.4), (1.6, 1.75, 5.5), MATS["ceil"])
    N, E, W = at(-5, -1.15), at(5, -1.15, 0, -90), at(-5, 4.6, 0, 90)
    I.wall(N, 10, H, "paperolive", [(2.6, .95, 2.1, "wood", "201", 1), (6.6, .95, 2.1, "wood", "202", -1)], rail=True)
    I.wall(at(5, 1.15, 0, 180), 7.1, H, "paperolive", [(2.7, .95, 2.1, "wood", "203", 1, False, 34)], rail=True)
    I.wall(E, 2.3, H, "paperolive", [(1.15, 1.25, 2.35, "bw_window")], dado=False), I.wall(W, 5.75, 5.4, "paperolive", [(4.6, .95, 2.1, "wood", "204", 1, True)])
    I.wall(at(-2.1, 1.15, 0, -90), 3.45, 5.4, "paperolive"), I.wall(at(-2.1, 4.6, 0, 180), 2.9, 5.4, "paperolive"), box(at(-3.55, 1.15), (-1.45, -.07, H), (1.45, .07, 5.4), MATS["paperolive"]), box(at(-3.55, 1.15), (-1.45, -.10, H - .16), (1.45, .10, H + .05), MATS["panelwood"], .02)
    # stairs up to the third floor along the west wall; the way down is choked with furniture
    RC.flight(at(-4.2, 1.45, 0, 180), 1.45, 13, .19, .25, "floorwood", rail=False)
    for i in range(12):
        I.baluster(at(-3.44, 1.55 + i * .25, .19 * (i + 1)), .85)
    I.newel(-3.44, 1.38) if hasattr(I, "newel") else box(at(-3.44, 1.38), (-.06, -.06, 0), (.06, .06, 1.2), MATS["mahogany"], .01)
    tube([at(-3.44, 1.40, 1.10).translation, at(-3.44, 4.5, 3.45).translation], .035, MATS["mahogany"])
    A.drop("painted_wooden_cabinet", -2.75, 3.1, 80, (0, 82), only="painted_wooden_cabinet", s=.9), A.drop("dining_chair_02", -2.6, 2.1, 40, (88, 0)), put("vintage_day_bed", at(-2.75, 3.4, .75, 90) @ RX(18), s=.8), A.drop("Television_01", -2.55, 1.75, 200, (0, 0), s=.8)
    # the window end: his ladder and nails, and somebody who did not wait for a crowbar
    put("wooden_ladder", at(4.62, -.92, 0, 80) @ RX(-8), s=.85), put("metal_toolbox", (4.35, .84, 0, 200)), put("sledgehammer_01", at(3.95, .98, .04, 60) @ RX(90), s=.8)
    A.planks(E @ T((1.15, -.02, .38)), 1.5, .5, 2) if False else None
    for x, z, a in ((4.2, .35, 20), (3.7, -.35, 74), (4.45, -.25, -38)):
        box(at(x, z, .012, a), (-.62, -.07, 0), (.62, .07, .024), MATS["bench"], .004)
    A.corpse("sit_man", 3.05, -.86, 0, pool=.7), A.mark(E @ T((1.05, -.03, .45)), "hands", .8, 4), A.mark(N @ T((9.1, -.05, 1.3)), "handdrag", .34, 8), A.trace(4.1, -.1, "drag0", .55, 92, .012, 1.9)
    A.glass_bits(4.4, .1, 160, .35), A.mark(N @ T((4.6, -.05, 1.65)), "w_water", .95, -3)
    # tap water left at every door, on the caretaker's word
    bottles_row(-2.9, -.95, .13, 0, 4), bottles_row(1.05, -.98, .13, .01, 5), bottles_row(1.65, .95, .12, 0, 3), put("wooden_bucket_02", (.55, -.88, 0, 10), s=.8)
    A.trace(1.9, .55, "steps", .45, 95, .012), A.shoe(.1, .4), A.shoe(-.15, .85, side=True), flat(1.3, -.6, .010, 1.0, .55, "puddle")
    I.painting(N @ T((4.55, 0, 2.25)), .5, .5, "hanging_picture_frame_02", 7) if False else I.painting(at(5, 1.15, 0, 180) @ T((5.2, 0, 1.75)), .6, .6, "fancy_picture_frame_01", -9), I.radiator(N @ T((8.3, 0, 0)), .8)
    put("ClassicConsole_01", (-.35, .93, 0, 180), s=.75), put("vintage_oil_lamp", (-.45, .93, .66)), L("POINT", -.45, .95, .75, 26, (1, .58, .24), .05), put("vintage_telephone_wall_clock", at(5, 1.15, 0, 180) @ T((4.35, 0, 1.75)), wall=True) if False else None
    A.rubble(.9, -.2, .32, .5, mat="ceilwet"), papers(-1.4, .3, .012, 4, .3, ("doc0", "newspaper")), debris(.9, -.1, 0, 60, .5, "plastergrey", .014)
    I.sconce(N @ T((.75, 0, 1.85)), True, 12), I.sconce(N @ T((4.75, 0, 1.85)), True, 16), I.sconce(at(5, 1.15, 0, 180) @ T((.7, 0, 1.85)), False, 0)
    # outside: rain-wet fire escape against the hotel's neon
    box(at(6.0, 0), (-.55, -1.4, .55), (.55, 1.4, .60), MATS["ironplate"])
    K.rail([(6.5, .6, -1.3), (6.5, .6, 1.3)], 1.0, "rustpaint", .02, .45), K.rail([(5.45, .6, 1.3), (6.5, .6, 1.3)], 1.0, "rustpaint", .02, .5)
    kit.building(at(9.0, -7.5, -3.4, -90), 5, 3, MATS["brickA"], MATS["stone"], .16)
    lamp("SPOT", at(8.6, -1.4, 4.3).translation, 3200, (.45, .62, 1), .12, aim=at(3.2, .2, .1).translation, angle=30, blend=.3), L("AREA", 7.6, 2.3, 1.5, 55, RED, 1.6, (4.6, 1.2, -.4)), L("AREA", 6.9, 3.6, -1.6, 420, MOON, 2.5, (9.0, 1.0, .6)), L("POINT", 6.2, 1.9, .3, 40, MOON, .2)
    L("POINT", -4.2, 4.6, 3.6, 22, WARM, .2), L("POINT", -3.6, 2.2, .3, 26, WARM, .15), L("POINT", .3, 2.45, 0, 16, (1, .72, .45), .3)


reg("a_win", "二楼走廊尽头", room_a_win, [((-4.6, 1.75, -.55), (4.6, .95, .05), 30), ((4.70, 2.40, .35), (-3.2, .45, .15), 25), ((-2.45, 2.35, -.85), (-4.1, .55, 1.5), 23)],
    [[-5, -1.15, 5, 1.15], [-5, 1.15, -2.2, 1.45]], [("astair", -4.2, 1.35, 180, 1.4), ("alley", 4.95, 0, -90, 1.25)],
    [(-.15, .9, .68, "走廊小桌上，油灯旁")], [(4.9, 0, "钉死又被抓过的窗，窗外是消防梯"), (3.05, -.8, "坐在窗下的人，指甲断在木板上"), (1.3, -.95, "每扇门口都摆着接好的自来水"), (4.35, .8, "管理员的工具箱和梯子"), (-2.75, 2.2, "往楼下的路被家具堵死"), (-.4, -1.1, "墙上：是水")],
    [(-3.4, .4)], ["窗上的木板（撬开前封住窗框，撬开后落地）"], weather=dict(dust=.45, grime=.65, fade=.25), look=dict(target=.15, fog=.012, sat=1.05, black=.012, warm=1.15))


# ---------------------------------------------------------------- 304 and 301: the two sets changed places, a policewoman's flat and a family's
def room_apt304():
    """Erin's flat: a policewoman on seven days' suspension, a sofa she sleeps on, and a case she was told to drop."""
    side_mats()
    x0, z0, x1, z1, H = -2.38, -2.31, 2.37, 2.31, 3.10               # 图纸的起居室 15'-7" x 15'-2"，三楼层高 11'-0 7/8"
    I.floor(x0, z0, x1, z1, "floorwood"), I.ceiling(x0, z0, x1, z1, H, "ceilwet")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    I.wall(N, 6.8, H, "paperolive", [(1.7, 1.4, 1.3, "window", .95, .15, "curtain")]), I.wall(S, 6.8, H, "paperolive"), I.wall(W, 5.4, H, "paperolive"), I.wall(E, 5.4, H, "paperolive", [(4.3, .95, 2.1, "wood", "304", 1)])
    RS.moon(-1.7, -3.2, 2.0, -1, .3, 45, 1.0), lamp("POINT", at(1.9, -1.2, 2.3).translation, 12, (1, .72, .45), .25)
    # wall of case notes: the crate on the river bank, and who signed for it
    quad(W @ T((2.9, -.03, 1.65)), 1.5, 1.05, "citymap")
    for i, (x, z, k) in enumerate(((1.85, 1.95, "photo0"), (1.75, 1.45, "photo5"), (3.95, 1.95, "photo1"), (4.05, 1.4, "doc1"), (2.5, 2.25, "photo3"), (3.4, 1.15, "doc3"))):
        A.picture(W @ T((x, -.045, z)), k, .24, rnd.uniform(-7, 7)), wire([(x0 + .06, z, 2.7 - x), (x0 + .06, 1.65 + rnd.uniform(-.2, .2), 2.7 - 2.9 + rnd.uniform(-.4, .4))], .002, "enamelred")
    D = at(-2.85, -.1, 0, 90)
    put("metal_office_desk", D), papers(-2.85, -.1, .77, 10, .2), I.bankers_lamp(D @ T((-.5, .1, .76))), put("vintage_radio_transceiver", D @ T((.5, .08, .76)) @ RZ(-8)), put("modern_arm_chair_01", (-2.05, -.05, 0, -70))
    # table for one, uniform on the chair
    ht = put("round_wooden_table_01", (.75, .35, 0, 0), s=.9)
    for dx, dz in ((-.12, -.18), (.22, .10)):
        cylinder(at(.75 + dx, .35 + dz, ht), .10, .012, MATS["porcelain"], .115, 28)
    put("wine_bottles_01", (.60, .55, ht), only=[I.library("wine_bottles_01")[0][0].name]), put("painted_wooden_chair_02", (.75, -.55, 0, 6), only="painted_wooden_chair"), A.garment(.75, -.55, "clothB", 0, .47, 1.1)
    put("sofa_03", (-.9, 2.15, 0, 180), s=.85), put("CoffeeTable_01", (-.9, 1.15, 0, 0), s=.75), put("cassette_player", (-.75, 1.15, .36, 20)), put("television_02", (-3.0, 2.2, .0, 60), s=.9), put("GothicCommode_01", (2.95, -.55, 0, -90), s=.8), put("standing_picture_frame_01", (2.95, -.75, .78, -80)), None
    A.picture(E @ T((2.9, -.05, 1.7)), "photo2", .3, -4, 0), I.painting(E @ T((2.05, 0, 1.75)), .45, .55, "hanging_picture_frame_02", 5), put("wooden_bookshelf_worn", (.65, -2.45, 0, 0), s=.8), put("life_jacket", (3.0, 2.35, 0, 200)), put("baseball_bat", at(-.1, -2.55, 0, 10) @ RX(-8))
    I.ceiling_lamp(at(.75, .35, H), .55, True, 46), lamp("POINT", at(-2.3, .4, 2.2).translation, 12, (1, .72, .45), .2), I.sconce(S @ T((5.4, 0, 1.75)), True, 9)
    # sofa bed, still warm; wardrobe with the gun box; the machine by the door with one message
    A.garment(-1.1, 2.0, "linen", 8, .42, 2.0), put("throw_pillows_01", (-1.75, 2.15, .42, 170), s=.8), flat(1.75, -1.5, .005, 1.6, 1.2, "rug_blue")
    put("painted_wooden_cabinet", (2.25, -2.38, 0, 0), s=.95, only="painted_wooden_cabinet"), A.garment(1.55, -1.75, "clothA", 40, .01, .9), A.shoe(-.2, 1.6, rot=30), A.shoe(.02, 1.62, rot=12)
    for z_ in (.13, .50, .87, 1.24):
        I.book_row(at(.65, -2.42, z_, 0), -.36, rnd.uniform(.0, .34), lean=True)
    M = at(2.93, -.25, .78, -84)
    box(M, (-.13, -.09, 0), (.13, .09, .055), MATS["bakelite"], .012), box(M, (-.10, -.075, .055), (.02, .055, .060), MATS["pane"]), box(M, (.055, -.07, .052), (.085, -.04, .062), MATS["redglow"], .004), lamp("POINT", M @ Vector((.07, -.12, .12)), 1.6, RED, .02)
    put("vintage_telephone_wall_clock", E @ T((2.35, 0, 1.75)), wall=True) if False else None
    A.picture(E @ T((3.55, -.05, 1.55)), "calendar", .30, 2), A.picture(at(.93, .30, ht + .004, 0) @ RX(-90), "doc1", .19, 12, 0), papers(-2.7, .7, .005, 5, .25, ("doc1", "doc3")), bottles_row(-.2, -2.35, .13, 0, 3)
    L("POINT", -2.55, 1.05, .45, 9, (.55, 1, .75), .04), L("AREA", -1.7, 1.6, -3.0, 60, RED, 1.1, (-1.2, .3, .6))
    I.ceiling_lamp(at(.75, .35, H), .55, True, 46), I.sconce(S @ T((5.4, 0, 1.75)), True, 9)


def room_flat301():
    """301: four people sat down to supper and drank the water. No blood, nothing broken."""
    side_mats()
    x0, z0, x1, z1, H = -4.2, -2.9, 4.2, 2.9, 2.65
    I.floor(x0, z0, .9, z1, "floorwood"), I.floor(.9, z0, x1, z1, "linobrown"), box(at(.9, 0), (-.03, -2.9, 0), (.03, 2.9, .012), MATS["oldbrass"])
    I.ceiling(x0, z0, x1, z1, H, "ceilwet")
    N, S, W, E = (wall_frame(s, x0, z0, x1, z1) for s in "NSWE")
    I.wall(N, 5.1, H, "paperolive", [(1.9, 1.5, 1.3, "window", 1.0, .25, "curtain", 5)], dado=False), K.slab(N @ T((5.1, 0, 0)), 3.3, H, "tilesq", "paintcream", 1.5, [(2.35, .85, 2.05, "wood")])
    I.wall(W, 5.8, H, "paperolive", dado=False), K.slab(E, 5.8, H, "tilesq", "paintcream", 1.5), I.wall(S, 8.4, H, "paperolive", [(5.6, .95, 2.1, "wood", "301", 1)], dado=False)
    # the table laid for four: plates half eaten, every glass empty
    ht = put("wooden_table_02", (-.35, .35, 0, 4), s=1.18)
    for dx, dz, a in ((-.48, .05, 90), (.02, -.30, 0), (.46, .02, -90), (.02, .32, 180)):
        P = at(-.35 + dx, .35 + dz, ht, a)
        cylinder(P, .105, .012, MATS["porcelain"], .115, 32), cylinder(P @ T((0, 0, .012)), .07, .008, MATS["earth"], .05, 20), lathe(P @ T((.15, .07, 0)), [(0, .004), (.030, .004), (.038, .11), (.036, .11), (.028, .010), (0, .010)], MATS["shard"], 20)
        for s in (-.15, .15):
            box(P @ T((s, 0, 0)), (-.006, -.09, 0), (.006, .09, .003), MATS["steel"], .002)
    put("jug_01", (-.35, .35, ht, 30), s=.9), A.candles(-.10, .22, 1, .02, ht, 1.0, 6)
    A.corpse("chair_man", -1.38, .40, 88, y=.02), put("dining_chair_02", (-1.42, .40, 0, 90)), A.corpse("chair_woman", -.33, -.55, 4, y=.02), put("dining_chair_02", (-.33, -.60, 0, 4))
    put("dining_chair_02", (.72, .38, 0, -82)), put("dining_chair_02", (-.28, 1.42, 0, 172))
    # living corner: static on the television, child's drawings
    put("vintage_cabinet_01", (-3.55, -2.45, 0, 20), s=.75), kit.box(at(-3.62, -1.62, 0, 52), (-.36, -.24, 0), (.36, .24, .52), MATS["panelwood"], .01)
    TV = at(-3.62, -1.62, .52, 52)
    put("Television_01", TV), quad(TV @ T((-.055, -.240, .245)), .34, .27, "tv_static"), lamp("AREA", TV @ Vector((-.05, -.34, .26)), 26, (.62, .78, 1.0), .35, aim=TV @ Vector((0, -3, -.6)))
    put("painted_wooden_sofa", (-3.7, 1.25, 0, 90), s=.72), A.garment(-3.55, 1.0, "clothB", 70, .36, 1.8), A.garment(-2.6, -.35, "linen", 30, s=1.6)
    for i, (x, z, w, t) in enumerate(((3.72, 1.62, .34, -4), (4.12, 1.40, .34, 5), (4.50, 1.68, .32, -7), (4.22, 1.86, .34, 3))):
        A.picture(W @ T((x, 0, z)), f"kid{i}", w, t)
    I.painting(W @ T((5.2, 0, 1.75)), .5, .6, "hanging_picture_frame_03", -9), A.picture(S @ T((3.7, 0, 1.6)), "calendar", .30, 3)
    put("football", (-2.35, 1.65)), put("rubber_duck_toy", (-2.7, 1.9, 0, 40), s=.45), A.shoe(-1.9, 2.1, s=.55), A.shoe(-1.72, 2.2, s=.55), put("cassette_player", (-2.1, -1.5, 0, 30))
    for i in range(10):
        box(at(rnd.gauss(-2.3, .35), rnd.gauss(.9, .3), 0, rnd.uniform(0, 90)), (-.035, -.035, 0), (.035, .035, .07), MATS[("enamelred", "clothB", "yellowline", "enamel")[i % 4]], .005)
    put("painted_wooden_cabinet", (.05, 2.45, 0, 172))
    # kitchen
    put("electric_stove", (3.86, -1.0, 0, -90), only=("stovetop", "sheet", "oven", "door", "knob"), skip=("wdg", "hinge")), put("pot_enamel_01", (3.82, -1.05, .87, 40))
    for z in (-.15, .55, 1.25):
        box(at(3.9, z, 0, -90), (-.345, -.30, .08), (.345, .30, .86), MATS["panelwhite"], .008), box(at(3.9, z, 0, -90), (-.31, -.312, .14), (.31, -.295, .66), MATS["panelwhite"], .01), box(at(3.9, z, 0, -90), (-.05, -.33, .72), (.05, -.31, .735), MATS["steel"], .004)
    box(at(3.9, .55, .86, -90), (-1.06, -.32, 0), (1.06, .30, .035), MATS["marbletop"], .006), box(at(3.88, .55, .87, -90), (-.24, -.20, .012), (.24, .20, .03), MATS["stainless"], .01)
    tube([at(4.12, .55, .9).translation, at(4.12, .55, 1.14).translation, at(3.95, .55, 1.16).translation, at(3.92, .55, 1.10).translation], .012, MATS["chrome"])
    for z in (-.15, .55, 1.25):                                              # wall cupboards, one torn open
        C = at(4.02, z, 1.55, -90)
        box(C, (-.345, -.16, 0), (.345, .16, .72), MATS["panelwhite"], .006)
        if z != .55:
            box(C, (-.32, -.175, .03), (.32, -.155, .69), MATS["panelwhite"], .008)
        else:
            box(C, (-.31, -.165, .04), (.31, -.158, .68), MATS["black"]), box(C @ T((-.33, -.16, 0)) @ RZ(-70) @ RY(7), (0, -.012, .02), (.62, .006, .68), MATS["panelwhite"], .008)
    art("program", lines((200, 60, "CONGRATULATIONS!", "sans", 40, "#1c5f9e"), (200, 190, "Your family of FOUR\nhas completed 2 years\nof the Drinking Water\nWellness Programme", "type", 27, "#222222"), (200, 340, "8th free blood test\nbefore October 1", "sans", 28, "#a01818"), (200, 455, "KRONOS PHARMA", "sans", 40, "#1c5f9e"), (200, 500, "we drink with you", "type", 24, "#222222")), (400, 540), rough=.8, dirt=.1)
    F = at(3.80, 2.25, 0, -90)                                                 # refrigerator, door hanging open
    box(F, (-.33, -.30, .06), (.33, .34, 1.62), MATS["enamel"], .04), box(F, (-.28, -.305, .12), (.28, -.298, 1.55), MATS["black"]), box(F, (-.33, -.31, .06), (.33, -.29, 1.62), MATS["enamel"], .01), box(F, (-.29, -.35, .85), (-.25, -.31, 1.15), MATS["chrome"], .006)
    A.picture(F @ T((.06, -.312, 1.25)), "bwx_program", .30, -3, 0), A.picture(F @ T((-.16, -.312, 1.05)), "kid2", .20, 6, 0), A.picture(F @ T((.18, -.312, .85)), "photo2", .11, 9, 0)
    for z in (.0, .13, .26, .39):                                             # four sponsored flasks in a row
        lathe(at(3.86, 1.2 + z, .895), [(0, 0), (.04, 0), (.042, .16), (.03, .18), (.03, .215), (0, .215)], MATS["plasticblue"], 18)
    wire([(2.55, H + .1, -.7), (2.6, 1.9, -.62), (2.5, 1.6, -.6)], .007)
    I.ceiling_lamp(at(-.35, .35, H), .55, True, 40), lamp("POINT", at(-3.0, 1.9, 2.2).translation, 13, (1, .74, .46), .3), lamp("POINT", at(2.2, 1.2, 2.3).translation, 12, (.8, .88, 1), .4), A.shaft((-2.3, 2.0, -2.8), (-1.0, 0, -.4), .5, .85, strength=.10), lamp("SPOT", at(-3.1, -7.0, 4.4).translation, 5200, (.42, .60, 1.0), .06, aim=at(-1.6, -.9, .3).translation, angle=26, blend=.3), I.sky((-3.6, 3.7, .2), (-.8, 3.75, 3.2))
    lamp("SPOT", at(2.6, -.6, H + .38).translation, 130, (.5, .65, 1), .08, aim=at(2.5, -.5, 0).translation, angle=85, blend=.7), lamp("POINT", at(2.7, -1.7, 2.1).translation, 26, (1, .72, .45), .15)


reg("apt304", "艾琳的家（存档）", room_apt304, [((3.05, 1.45, 2.40), (-1.6, .75, -.7), 26), ((-3.05, 2.35, 2.35), (1.6, .55, -.9), 24)], [[-3.4, -2.7, 3.4, 2.7]], [("astair", 3.2, 1.6, -90, 1.0)],
    [(2.25, -1.95, 1.1, "衣柜里的枪盒"), (.75, .35, .78, "圆桌上，停职通知旁"), (-.9, 1.15, .4, "茶几上的录音机"), (-2.6, .3, .8, "书桌上")],
    [(2.95, -.25, "门边斗柜上闪红灯的答录机"), (-.9, 1.15, "磁带录音机（存档）"), (-3.3, -.2, "墙上：河边箱子的照片和红线"), (.95, .3, "停职七天的通知"), (.75, -.55, "椅背上的制服"), (-1.7, -2.6, "窗外的红光和警笛")], [], ["答录机红灯闪烁"],
    weather=dict(dust=.35, grime=.45, fade=.2), look=dict(target=.16, fog=.006, sat=1.04, black=.012, warm=1.2))
reg("flat", "301室", room_flat301, [((3.55, 1.35, .15), (-1.5, .85, .35), 26), ((-3.9, 2.25, 2.35), (1.4, .65, -.3), 25)], [[-4.2, -2.9, 4.2, 2.9]], [("astair", -1.4, 2.65, 180, 1.0)],
    [(3.3, .5, .9, "厨房台面上"), (2.1, 2.1, .6, "木箱上"), (-3.0, -1.5, .4, "电视柜边")], [(-.35, .35, "一家四口的餐桌，四只空水杯，没有血"), (3.4, 2.2, "冰箱上：全民饮水健康计划"), (3.85, 1.3, "四只公司送的保温杯"), (-3.3, -1.4, "没有信号的电视"), (-4.0, 1.6, "孩子的画")],
    [(2.2, -1.6), (.72, .4)], ["坐在桌边、开冰箱后会站起来的一人（第四把椅子空着）"], weather=dict(dust=.45, grime=.5, fade=.25), look=dict(target=.15, fog=.006, sat=.98, black=.012, warm=1.1))


# ---------------------------------------------------------------- the yard behind Cannery Street
def back_door(F, sign, lit=True, mat="greenmetal"):
    I.door_metal(F, 1.0, 2.1, sign, mat), box(F, (-.75, -.95, 2.55), (.75, 0, 2.60), MATS["ironplate"], .005), box(F, (-.8, -.9, -.02), (.8, 0, .09), MATS["concgrey"], .015)
    if lit:
        K.caged_bulb(F @ T((0, -.04, 2.38)) @ RX(90), 60, True, WARM), lamp("SPOT", F @ Vector((0, -.35, 2.45)), 330, WARM, .08, aim=F @ Vector((0, -1.3, 0)), angle=140, blend=.7)


def room_alley():
    outdoor()
    I.floor(-8, -14, 9, 17, "asphalt")
    for x0, z0, x1, z1 in ((-2.6, -13, -2.0, 1), (1.6, -13, 2.2, -2), (-.4, 1, .1, 13)):
        box(at(0, 0), (x0, -z1, 0), (x1, -z0, .10), MATS["pavement"], .015)
    bld = lambda F, c, f, m, lit=.12: (kit.building(F, c, f, MATS[m], MATS["concgrey"], lit, "wall", False, "sparse"), K.D.facade_dressing(F, c, f))
    Ho, Di, N = at(-2.6, 1, 0, 90), at(-.4, 16, 0, 90), at(-4.0, -13)
    bld(Ho, 5, 4, "brickB" if "brickB" in MATS else "brickA", .2), bld(Di, 5, 2, "brickC", .15), bld(N, 3, 4, "brickA", .22)
    bld(at(2.2, -14, 0, -90), 4, 4, "brickC", .06), bld(at(4.4, -2, 0, -90), 6, 3, "brickA", .06)
    box(at(-1.5, 1.0), (-1.2, -.3, 0), (1.2, 0, 9.5), MATS["brickC"]), box(at(3.3, -2.0), (-1.2, 0, 0), (1.2, .3, 12), MATS["brickC"])
    # the apartment's fire escape: the drop ladder reaches the ground
    kit.fire_escape(N @ T((5.6, 0, 0)), 2.6, 3)
    for s in (-.22, .22):
        tube([at(-.1 + s, -12.0, 0).translation, at(-.1 + s, -12.12, 4.0).translation], .018, MATS["rustpaint"])
    for i in range(13):
        tube([at(-.32, -12.0 - i * .009, .25 + i * .29).translation, at(.12, -12.0 - i * .009, .25 + i * .29).translation], .012, MATS["rustpaint"])
    # the hotel's stair, bolted on in the forties: a real flight, one landing up
    F = Ho @ T((7.4, 0, 0))
    for i in range(12):
        box(F, (-3.2 + i * .25, -1.0, .18 + i * .18), (-2.93 + i * .25, -.12, .21 + i * .18), MATS["ironplate"])
    box(F, (-.2, -1.05, 2.34), (1.4, -.05, 2.40), MATS["ironplate"]), box(F, (-3.25, -1.03, .1), (-.15, -.99, .16), MATS["iron"])
    for y in (-1.02, -.12):
        tube([F @ Vector((-3.2, y, 0.1)), F @ Vector((-.2, y, 2.3))], .03, MATS["rustpaint"]), tube([F @ Vector((-3.2, y, 1.1)), F @ Vector((-.2, y, 3.3)), F @ Vector((1.4, y, 3.3))], .02, MATS["rustpaint"]) if y < -.5 else None
    for x in (-3.2, -1.7, -.2, .6, 1.4):
        z = max(0, min(2.34, (x + 3.2) * .73))
        tube([F @ Vector((x, -1.02, 0)), F @ Vector((x, -1.02, z + 1.0))], .02, MATS["rustpaint"])
    I.door_metal(F @ T((.7, .02, 2.40)), .95, 2.0, "2ND FL", "rustpaint"), K.caged_bulb(F @ T((.7, -.03, 4.7)) @ RX(90), 40, True, WARM), lamp("SPOT", F @ Vector((.7, -.4, 4.7)), 260, WARM, .08, aim=F @ Vector((-.6, -1.4, 0)), angle=120, blend=.7)
    # kitchen and pharmacy back doors
    back_door(Di @ T((10.5, 0, 0)), "KITCHEN"), back_door(Di @ T((5.4, 0, 0)), "PHARMACY", False, "bluemetal")
    text(Di @ T((8.0, -.06, 3.0)), "MARLOWE'S", .34, MATS["signW"], depth=.01)
    # kitchen refuse, steam, a man's bed of cartons
    kit.dumpster(at(-1.55, -.05, .10, 3) @ RZ(0), MATS["greenmetal"]), kit.trash_pile(at(.35, 7.2, .1, 90), 6, .35), kit.trash_pile(at(1.65, -4.6, .1, 90), 4, .3), kit.can(at(.1, 2.0, .1)), kit.can(at(.15, 8.4, .1, 200), rust=True)
    for x, z, y, a in ((.05, 3.5, .1, 10), (.05, 3.5, .42, 40), (1.85, -7.6, .1, 20), (1.85, -8.2, .1, 5)):
        put("cardboard_box_01", (x, z, y, a), s=1.05)
    put("plastic_crate_01", (.1, 6.7, .1, 10)), put("plastic_crate_01", (.1, 6.7, .42, 25)), put("wooden_crate_02", (1.75, -9.4, .1, 6), s=.8)
    box(at(1.62, -6.5, .10), (-.36, -.92, 0), (.36, .92, .10), MATS["mattress"], .04), A.garment(1.6, -6.2, "clothB", 10, .21, 1.8), put("wooden_lantern_01", (1.95, -5.6, .1), s=.8), L("POINT", 1.8, .4, -5.6, 26, (1, .55, .2), .05), put("street_rat", (1.2, -6.9, .0, 60)) if False else None
    for x, y in ((4.6, 7.0),):
        put("exterior_aircon_unit", Ho @ T((x + 8, -.28, y - 1)))
    put("power_box_01", Di @ T((12.6, -.02, 1.6)), wall=False) if False else None
    for F_, xs in ((Ho, (3.0, 11.6)), (Di, (1.6, 13.4))):
        for x in xs:
            tube([F_ @ Vector((x, -.09, .1)), F_ @ Vector((x, -.09, 11))], .055, MATS["pole"])
    # car three: nose against the pharmacy's wall, one door open, the seat empty; something was carried to the gate
    C = at(3.05, 9.0, 0, 14)
    K.car(C, MATS["policepaint"], police=True)
    lamp("POINT", at(3.0, 9.0, 1.95).translation, 30, (.12, .30, 1), .1), lamp("SPOT", C @ Vector((0, -2.6, .75)), 1500, (1, .88, .66), .1, aim=C @ Vector((.2, -12, .3)), angle=55, blend=.5)
    L("SPOT", 4.0, 6.5, 2.0, 900, SODIUM, .15, (1.0, 0, 6.0), angle=75, blend=.7), A.trace(1.35, 8.6, "drag0", .8, 170, .006, 2.6), A.trace(1.25, 11.2, "drag1", .8, 178, .006, 2.4), A.casings(1.9, 7.3, 60, .55), A.shoe(1.75, 8.2), A.shoe(1.6, 8.35, side=True), A.glass_bits(2.0, 9.6, 160, .4)
    A.corpse("prone_worker", 1.75, 4.3, 200, pool=1.2), A.trace(1.2, 3.4, "steps", .5, 10, .006), A.corpse("sit_man", 1.9, -10.6, -90, .1, pool=.7)
    A.luggage(-.9, -9.7, 30, 4), A.drop("vintage_suitcase", -1.4, -10.4, 60, (90, 0), only="suitcase_01"), A.mark(Di @ T((8.2, -.06, 1.7)), "w_ran", 1.7, -2) if False else None
    A.mark(at(4.4, -2, 0, -90) @ T((9.4, -.06, 1.75)), "w_nohelp", 1.7, 3), A.bullets(at(4.4, -2, 0, -90), 6.2, 1.5, 11, .5, .35), A.picture(at(2.2, -14, 0, -90) @ T((6.4, -.06, 1.7)), "poster1", .5, -3), A.picture(at(2.2, -14, 0, -90) @ T((7.0, -.06, 1.65)), "poster0", .5, 4)
    # the mouth: iron gate, chained, and the orange street behind it
    G = at(-.4, 13.2)
    RC.bars(G, 0, 4.8, 2.6), box(G, (2.35, -.04, 0), (2.43, .04, 2.7), MATS["iron"], .005), K.chain(G @ Vector((2.1, -.05, 1.15)), G @ Vector((2.7, -.05, 1.2)), .12, .016), text(G @ T((1.2, -.04, 2.0)), "KEEP CLEAR", .16, MATS["signW"], depth=.003)
    kit.building(at(-9, 24), 8, 4, MATS["brickB" if "brickB" in MATS else "brickA"], MATS["stone"], .15), box(at(0, 20), (-20, -7, -.05), (20, 7, 0), MATS["asphalt"]), L("SPOT", 1.6, 6.5, 19.5, 5200, SODIUM, .2, (1.8, 0, 9.0), angle=60, blend=.6), K.car(at(-3.0, 18.5, 0, 80), MATS["cartan"], lights=False)
    for z, h in ((-9, 7), (-3, 8.2), (5, 6.6), (10.5, 7.4)):
        tube([at(-2.8, z, h).translation, at(4.6, z + 1, h + .3).translation], .012, MATS["black"], sag=.3)
    for x, z, w, d in ((.2, -7.5, 2.6, 2.0), (1.6, 1.6, 2.4, 1.8), (1.2, 6.4, 1.8, 2.4), (.4, -2.6, 1.8, 1.6)):
        flat(x, z, .004, w, d, "puddle", rnd.uniform(0, 90))
    K.D.grate(1.9, -2.6, .004, .9, .6) if hasattr(K.D, "grate") else None
    papers(.6, -3.5, .005, 6, .7, ("newspaper", "doc0")), debris(1.4, 3.4, 0, 120, 1.4, "concgrey", .018)
    L("AREA", 0, 12, -6, 620, (.55, .74, 1), 5, (0, 0, -5)), L("AREA", 2, 11, 6, 460, (.50, .78, .95), 5, (2, 0, 6)), L("AREA", -1.9, 3.4, -11.6, 14, RED, 1.0, (0, .5, -8.5)), L("SPOT", .15, 3.0, 10.6, 420, WARM, .06, (.9, 0, 10.6), angle=130, blend=.7), L("SPOT", .15, 3.0, 5.5, 380, WARM, .06, (.9, 0, 5.4), angle=130, blend=.7), L("SPOT", -2.3, 4.2, -9.0, 700, SODIUM, .1, (.2, 0, -10.2), angle=110, blend=.7)
    A.shaft((-.2, 2.45, 5.5), (1.0, 0, 5.5), .12, .8, WARM, .05)


reg("alley", "后巷", room_alley, [((-1.75, 4.4, -11.9), (1.3, .7, 1.5), 27), ((.35, .75, 12.4), (1.55, 1.7, .5), 26), ((3.75, 3.7, -1.5), (.75, .45, 7.4), 27), ((1.7, 2.7, .2), (-1.1, .8, -8.5), 27)],
    [[-2.6, -13, 2.2, .9], [-.4, -1.95, 3.55, 13]], [("a_win", -.1, -11.7, 0, 1.0), ("upper", -1.9, -3.2, 90, 1.0), ("kitchen", -.25, 5.5, 90, 1.1), ("drug", -.25, 10.6, 90, 1.1)],
    [(1.8, -7.5, .75, "铺盖旁的纸箱上"), (3.4, 6.4, .95, "三号车引擎盖上")], [(3.0, 8.0, "三号警车：车门、空枪套，执勤记录在座位上"), (1.3, 10.6, "拖到铁门就断掉的血迹"), (1.7, 8.3, "整齐放着的一双鞋"), (1.7, -6.4, "流浪汉的铺盖和提灯"), (2.0, 13.1, "锁死的巷口铁门，外面是坎纳里街"), (-1.5, .1, "餐馆的垃圾箱")],
    [(1.7, 3.9), (.2, -7.0)], ["警灯闪烁（可选叠加）"], weather=dict(dust=.05, grime=.8, fade=.2), look=dict(target=.17, fog=.014, sat=.80, black=.012, warm=1.15))


# ---------------------------------------------------------------- old rooms that changed: the hall's stairs door and chained front door
def room_hall_bw():
    side_mats()
    lift = I.DOORS["lift"]
    I.DOORS["lift"] = lambda F, w, h: (box(F, (-w / 2, 0, 0), (w / 2, .14, h), MATS["plastergrey"]), I.door_metal(F, .98, h, "STAIRS"))
    try:
        I.room_hall()
    finally:
        I.DOORS["lift"] = lift
    N = at(4.8, -7)
    for k, (a, b) in enumerate((((.55, 1.30), (1.66, .98)), ((.55, .95), (1.66, 1.32)), ((.60, 1.12), (1.62, 1.10)))):      # the caretaker's chain, three times round the push bar
        K.chain(N @ Vector((a[0], -.10 - .01 * k, a[1])), N @ Vector((b[0], -.10 - .01 * k, b[1])), .10, .015)
    box(N, (1.02, -.19, .92), (1.14, -.12, 1.04), MATS["brass"], .012), box(N, (.52, -.12, 1.05), (1.68, -.07, 1.12), MATS["steel"], .01)


I.ROOMS["hall"] = room_hall_bw
_py = "interiors.py / rooms_side.py / rooms_civic.py"
keep("astair", "楼梯间", [("apt304", -2.20, 1.90, 90, 1.0), ("flat", 0.15, -2.40, 0, 1.0), ("hall", -1.40, 2.40, 180, 1.0), ("a_win", 2.25, 0.45, 180, 1.4)], [(1.9, 1.7, .3, "花盆旁")],
     [(-.75, -2.30, "邻居摆的蜡烛和照片"), (.1, -.6, "倒在楼梯口的人"), (1.8, .1, "往二楼的楼梯")], [], walk=[[-2.25, -2.40, 2.25, 2.40]], py="rooms_civic.py")
keep("hall", "一楼走廊", [("astair", -6.8, 0, 90), ("office", -5, .95, 180, 1.0), ("storage", 0, -.95, 0, 1.0), ("street", 5.9, -6.8, 0, 1.05)], [(-2.9, .8, .75, "玄关桌上")], [(5.9, -6.8, "管理员用铁链锁死的正门"), (3.3, .7, "自动售货机"), (-1.45, .86, "掩护邻居的警察"), (3.5, -1.0, "门上写着：别开，里面是死人")], [(1.0, 0), (5.9, -5.8)], walk=[[-7, -1.1, 7, 1.1], [4.8, -7, 7, -1.1]], py="interiors.py + rooms_bw_city.py")
keep("office", "管理员室", [("hall", 2.8, .6, -90, 1.0)], [(-.9, -.9, .8, "书桌上")], [(-.9, -.9, "管理员的本子"), (2.6, -1.4, "钥匙板")], [], py="interiors.py")
keep("storage", "仓库", [("hall", 0, 2.85, 180, 1.0)], [(-.5, -2.4, .9, "工作台上")], [(-.5, -2.5, "挂工具的板，撬棍的位置")], [(1.0, 0)], py="interiors.py")
keep("kitchen", "餐馆后厨", [("diner", -22.90, -10.31, 0, 1.4), ("alley", -19.50, -17.83, 180, 1.1)], [(-21.5, -13.2, .91, "案板上"), (-29.6, -13.0, 1.6, "靠墙架子上")],
     [(-28.6, -16.0, "冷库里挂着的肉"), (-25.5, -15.6, "灶台"), (-19.4, -14.0, "地面排水沟，一路通到后门")], [(-23.0, -13.5)], [],
     walk=[[-29.9, -17.5, -15.95, -10.65], [-27.0, -17.5, -15.95, -10.65]], py="rooms_side.py")
keep("diner", "餐馆", [("street", -22.73, 9.47, 0, 1.3), ("kitchen", -22.90, -10.31, 180, 1.4)], [(-17.0, 0.9, 1.06, "吧台上"), (-22.4, 5.9, .8, "最里面的卡座")],
     [(-16.6, 7.9, "还亮着的点唱机"), (-21.3, 5.9, "最后一个卡座旁的警察"), (-22.5, 8.35, "坐在窗边的女人"), (-20.7, 2.5, "隔墙和两根柱子")], [(-19.6, 6.6), (-20.0, -7.4)], ["杰森"],
     walk=[[-23.2, -4.95, -16.15, 9.1], [-23.75, -9.95, -16.15, -4.95]], py="rooms_side.py")
keep("drug", "药店", [("street", -27.86, 9.64, 0, 1.1), ("alley", -30.25, 4.29, 90, 1.0)], [(-26.6, 4.6, 1.08, "柜台上"), (-26.9, 3.5, 1.2, "柜台后药架"), (-29.7, 9.0, .4, "墙角纸箱")],
     [(-26.0, 3.5, "搬空的退烧药抽屉"), (-27.0, 7.0, "排队时被踩倒的人"), (-25.5, 9.6, "砸碎的橱窗")], [(-28.3, 7.3)], [],
     walk=[[-29.9, 3.55, -23.9, 9.3], [-25.5, 4.2, -23.9, 6.6]], py="rooms_side.py")
keep("hotel", "旅馆大堂（存档）", [("street", 0.03, 9.64, 180, 1.4), ("upper", -3.2, -9.5, 0, 1.2)], [(5.9, -8.3, 1.06, "前台上")],
     [(5.9, -8.5, "前台和钥匙柜"), (0.4, 0.6, "掉下来的吊灯"), (-1.1, -6.9, "停在二楼之间的电梯"), (-4.3, -10.8, "上楼的大理石楼梯")], [(-1.0, 1.0), (6.5, 1.5)], ["磁带录音机（前台上）"],
     walk=[[-5.65, -6.6, 10.05, 3.55], [-1.2, 3.55, 1.25, 9.3], [2.95, -9.95, 10.05, -6.6], [-5.65, -11.35, -2.9, -6.6]], py="interiors.py")
keep("upper", "旅馆二楼", [("hotel", -3.05, -7.71, 0, 1.2), ("r203a", -13.85, -19.08, 180, 1.0), ("r206a", -25.81, -6.90, 90, 1.0), ("alley", -15.59, -20.98, 0, 1.0)],
     [(-3.0, -7.45, .95, "玄关桌上")], [(-15.0, -19.9, "用衣柜堵过的消防门"), (-25.1, -6.0, "坐在墙边的女人"), (-23.9, -8.0, "二〇九：门开着一道缝，光是从那里来的"), (-10.9, -19.9, "走廊尽头：锁着的房门，门缝里有光")],
     [(-8.0, -6.76), (-24.86, -10.0), (-16.0, -20.03)], [],
     walk=[[-4.15, -7.59, 4.21, -5.93], [-11.98, -7.59, -3.95, -5.93], [-11.98, -6.05, -10.32, 5.04], [-25.69, 3.26, -10.32, 5.04], [-25.69, -18.96, -24.03, 3.50], [-25.69, -20.86, -10.48, -18.84]], py="rooms_side.py")
keep("r203a", "203室", [("upper", -13.85, -19.08, 180, 1.0)], [(-14.20, -18.41, .65, "床头柜上"), (-14.60, -17.31, .1, "床底下")],
     [(-14.99, -18.01, "躺在床上的药剂师"), (-11.30, -15.31, "打通的浴室门：可以绕到床那边")], [(-12.40, -16.01)], py="rooms_side.py",
     walk=[[-15.25, -18.81, -10.75, -15.01]])
keep("r206a", "经理室", [("upper", -25.81, -6.90, 90, 1.0)], [],
     [(-28.73, -9.35, "住宿登记簿：最后一页只写了三个名字"), (-28.28, -9.35, "关于停水的投诉信，压在登记簿下面"),
     (-26.43, -10.60, "钥匙板：二〇六的钩子是空的"), (-28.73, -10.00, "拉开的抽屉：回形针、当票、半包烟"), (-29.58, -6.90, "经理的行军床和毯子：街封了以后他没回过家"), (-26.23, -8.30, "敞开的保险柜")], [], py="rooms_side.py",
     walk=[[-29.88, -10.75, -26.08, -5.85]])


# ---------------------------------------------------------------- seen from every street: the old custom house with the transmitter mast on its roof
def mast(M, h=24.0, w=1.5, lit=True):
    """Lattice tower on a flat roof, tapering, with red lamps."""
    n = int(h / 1.5)
    q = lambda k, s, t: M @ Vector((s * w * (1 - .78 * k / n), t * w * (1 - .78 * k / n), k * h / n))
    for s in (-1, 1):
        for t in (-1, 1):
            tube([q(0, s, t), q(n, s, t)], .055, MATS["iron"])
    for k in range(n):
        for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
            tube([q(k, *a), q(k + 1, *b)], .022, MATS["iron"]), tube([q(k + 1, *a), q(k + 1, *b)], .022, MATS["iron"])
    tube([M @ Vector((0, 0, h)), M @ Vector((0, 0, h + 4))], .05, MATS["iron"])
    if lit:
        for z in (h * .5, h + 4):
            cylinder(M @ T((0, 0, z)), .22, .36, MATS["beaconR"], n=14), lamp("POINT", M @ Vector((0, -.6, z)), 900, RED, .3)


def station_roof(M):
    """The TV company's letters and mast for rooms_lower.customs (same frame)."""
    mast(M @ T((-9.5, 4, 10.4)), 21), mast(M @ T((11.8, 5, 10.4)), 8, .8, False)
    for i, ch in enumerate("CHANNEL 6"):
        text(M @ T((-4.4 + i * 1.1, -.35, 13.35)) if False else M @ T((-4.4 + i * 1.1, -1.0, 9.75)), ch, 1.15, MATS["signred"], depth=.06)
    lamp("AREA", M @ Vector((0, -2.6, 9.6)), 260, RED, 4, aim=M @ Vector((0, 0, 7)))


def mall_dock(F):
    """Blind side of the arcade: goods shutter, staff door chained from outside, the shelter's banner. F: wall frame, x 0..6."""
    M = MATS
    box(F, (-9, .3, -1), (6, 9, 12.5), M["brickC"]), box(F, (-9, 0, -1), (0, .3, 12.5), M["brickC"]), box(F, (3.4, 0, -1), (3.75, .3, 3.4), M["brickC"]), box(F, (4.85, 0, -1), (6, .3, 3.4), M["brickC"]), box(F, (3.75, 0, 2.2), (4.85, .3, 3.4), M["brickC"]), box(F, (0, 0, 3.4), (6, .3, 12.5), M["brickC"]), box(F, (0, 0, -1), (.35, .3, 3.4), M["brickC"])
    for z in (3.9, 8.2, 12.3):
        I.moulding(F, -9, 6, z, ((.12, .10), (.10, .2)), "stone")
    kit.place("rollershutter_window_01", F @ T((1.88, .14, -.15)) @ Matrix.Diagonal((1.40, 1, 1.72, 1)), ["rollershutter_window_01"], recentre=False)
    box(F, (.35, .2, -.3), (3.4, .28, 3.4), M["shutter"]), box(F, (.35, -.35, -.4), (3.4, .0, .42), M["concgrey"], .02)
    for x in (.45, 3.3):
        box(F, (x - .09, -.42, -.3), (x + .09, -.34, .42), M["rubber"], .02)
    box(F, (.1, -1.7, 3.42), (5.3, .0, 3.55), M["ironplate"], .01), tube([F @ Vector((.2, -1.6, 3.5)), F @ Vector((.2, -.02, 5.0))], .02, M["iron"]), tube([F @ Vector((5.2, -1.6, 3.5)), F @ Vector((5.2, -.02, 5.0))], .02, M["iron"])
    text(F @ T((2.7, -1.73, 3.70)), "FOUNDERS ARCADE", .30, M["signW"], depth=.02), text(F @ T((1.9, -.03, 3.12)), "DELIVERIES", .22, M["whitepaint"], depth=.004)
    D = F @ T((4.3, .05, 0))
    I.door_metal(D, 1.0, 2.15, "STAFF", "redmetal")
    for k in range(3):
        K.chain(D @ Vector((-.50, -.09, 1.02 + k * .09)), D @ Vector((.52, -.09, 1.10 - k * .05)), .10, .016)
    box(D, (-.08, -.19, .78), (.08, -.10, .95), M["steel"], .012), cylinder(D @ T((0, -.19, .865)) @ RX(90), .045, .006, M["bluesteel"], n=6)
    quad(F @ T((2.0, -.06, 5.6)), 5.2, 1.3, "ml_shelter" if "ml_shelter" in M else "sg_evac"), box(F, (2.0 - 2.65, -.05, 4.9), (2.0 + 2.65, -.01, 6.3), M["linen"])
    for x, e in ((1.9, 520), (4.3, 420)):
        K.caged_bulb(F @ T((x, -.8, 3.38)) @ RX(180), 20, True, COLD if x < 2 else WARM), lamp("SPOT", F @ Vector((x, -.8, 3.3)), e, COLD if x < 2 else WARM, .1, aim=F @ Vector((x, -.7, 0)), angle=130, blend=.7)
    for x in (-6.5, -3.5, 1.0, 4.0):                                          # half the arcade is still lit
        box(F, (x - .8, -.03, 9.0), (x + .8, .02, 11.4), M["farwin" if x < 2 else "hole"]), box(F, (x - .03, -.06, 9.0), (x + .03, .02, 11.4), M["stone"]), box(F, (x - .8, -.06, 10.1), (x + .8, .02, 10.18), M["stone"])
    lamp("AREA", F @ Vector((-2, 5, 15)), 1500, (1, .80, .5), 6, aim=F @ Vector((-2, -6, 24)))


reg("tramhill", "电车坡", None, [I.CAMERAS["tramhill1"], I.CAMERAS["tramhill2"], ((-2.9, 3.15, -5.6), (4.7, 3.55, -13.4), 27), ((4.5, 3.4, 3.4), (-3.2, 1.0, -3.2), 24), ((3.9, 3.3, .3), (8.2, 1.2, -2.0), 22)], [[-4.8, -12.2, 4.8, 12.5], [-1.4, -14, 4.8, -12.2], [4.8, -3.2, 8.6, .6]],
    [("street", -3.4, 12.2, 180, 1.4), ("m_dock", 4.65, -12.7, -90, 1.0)], [(6.6, -2.3, .85, "死胡同里提灯旁的药箱"), (1.6, 10.8, .3, "路中间的箱子旁")],
    [(4.6, -12.7, "从外面缠了三道的新铁链，锁上有公司标志"), (3.9, -15.0, "避难所的横幅：食物、药品、安全"), (.9, -1.5, "脱轨的七路电车"), (7.7, -2.2, "晾着的床单后面躲过的一家人"), (-4.0, 11.4, "堵死来路的公共汽车"), (3, -13.9, "坡顶：老海关和楼顶的发射塔")],
    [(-2.0, 3.0), (2.4, -7.6)], [], lambda x, z: min(2.4, max(0.0, (12.5 - z) * .09)), "Math.min(2.4,Math.max(0,(12.5-z)*0.09))", py="rooms_lower.py + rooms_bw_city.py")


# ---------------------------------------------------------------- the street is rendered by build_street.py; this copy only serves quick looks (cameras bwst1..) and the blind-spot map
def room_bwst():
    import build_street as BS
    import street_story
    BS.ASSETS = Path(kit.ASSETS).resolve()
    BS.MATS.clear(), BS.make_materials(), BS.set_street(), BS.set_alley(), BS.lighting(), street_story.dress(BS.ASSETS)


_src = (Path(__file__).parent / "build_street.py").read_text()
_street = eval("{" + _src.split("CAMERAS = {", 1)[1].split("\n}", 1)[0].split("\n", 1)[1] + "}")
_order = ("street", "alley", "corner", "front", "north", "south", "shopside")
for _i, _n in enumerate(_order):
    (_x, _y, _z), (_a, _b, _c), _l = _street[_n]
    I.CAMERAS[f"bwst{_i + 1}"] = ((_x, _z, -_y), (_a, _c, -_b), _l)
I.ROOMS["bwst"], I.WALK["bwst"], I.FLOOR_Y["bwst"], I.WEATHER["bwst"] = room_bwst, [[-6.3, -21.5, 6.3, 1.6], [-22, -15.4, -6.3, -12.2]], (lambda x, z: .15 if abs(x) > 4 else 0.0), dict(dust=0, grime=0, fade=0)
grade.LOOKS["bwst"] = grade.LOOKS.get("street", grade.LOOKS.get("tramhill", {}))
_d = dict(id="street", name="坎纳里街", walk=I.WALK["bwst"], floorY="Math.abs(x)>4?0.15:0",
          doors=[dict(to=t, x=x, z=z, yaw=y, w=w) for t, x, z, y, w in (("hall", 6.2, -21.6, -90, 1.6), ("hotel", 6.2, -16.6, -90, 1.4), ("diner", 6.2, -8.5, -90, 1.3), ("drug", 6.2, -1.0, -90, 1.2), ("tramhill", -5.3, -21.3, 0, 1.4))],
          cams=[dict(id=n, pos=list(I.CAMERAS[f"bwst{i + 1}"][0]), look=list(I.CAMERAS[f"bwst{i + 1}"][1]), lens=I.CAMERAS[f"bwst{i + 1}"][2]) for i, n in enumerate(_order)],
          items=[dict(x=1.4, z=-9.0, h=.9, where="警车引擎盖上"), dict(x=-15.0, z=-13.0, h=.4, where="死胡同的纸箱里")], examine=[dict(x=1.4, z=-11.0, what="撞停的巡逻车"), dict(x=6.2, z=-21.6, what="公寓正门：铁链在里面"), dict(x=.5, z=-22.4, what="横在路上的公共汽车，左边人行道能过")],
          enemies=[dict(x=-1.0, z=-5.0), dict(x=2.0, z=-14.5), dict(x=-12.0, z=-13.8)], live=[], py="build_street.py")
(OUT / "street.json").write_text(json.dumps(_d, ensure_ascii=False, indent=1)) if OUT.exists() else None
