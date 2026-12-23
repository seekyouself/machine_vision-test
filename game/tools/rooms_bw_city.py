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
text = kit.text


def art(name, draw, size, bg="#e8e2d2", **kw):
    """Printed matter of these areas (bwx_<name>.jpg), drawn again whenever this file is newer."""
    from PIL import Image, ImageDraw
    f = I.PRINTS / f"bwx_{name}.jpg"
    if not f.exists() or f.stat().st_mtime < max(Path(m.__file__).stat().st_mtime for m in list(sys.modules.values()) if getattr(m, "__name__", "").startswith("rooms_bw")):
        im = Image.new("RGB", size, bg)
        draw(im, ImageDraw.Draw(im))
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
    for k in [k for k in I.CAMERAS if k.rstrip("0123456789") == rid]:
        del I.CAMERAS[k]
    for i, c in enumerate(cams):
        I.CAMERAS[f"{rid}{i + 1}"] = tuple(c)
    I.WALK[rid], I.FLOOR_Y[rid] = [list(w) for w in walk], floory or (lambda x, z: 0.0)
    if fn:
        I.ROOMS[rid] = fn
    if weather or rid not in I.WEATHER:
        I.WEATHER[rid] = weather or dict(dust=.45, grime=.75, fade=.25)
    if look:
        grade.LOOKS[rid] = look
    data = dict(id=rid, name=name, walk=I.WALK[rid], floorY=js, doors=[dict(to=d[0], x=d[1], z=d[2], yaw=d[3], w=d[4] if len(d) > 4 else 1.1) for d in doors],
                cams=[dict(id=f"{rid}{i + 1}", pos=list(c[0]), look=list(c[1]), lens=c[2]) for i, c in enumerate(cams)],
                items=[dict(x=a, z=b, h=h, where=w) for a, b, h, w in items], examine=[dict(x=a, z=b, what=w) for a, b, w in examine],
                enemies=[dict(x=a, z=b) for a, b in enemies], live=list(live), py=py)
    s, p = json.dumps(data, ensure_ascii=False, indent=1), OUT / f"{rid}.json"
    if OUT.exists() and (not p.exists() or p.read_text() != s):
        p.write_text(s)


def keep(rid, name, doors, items=(), examine=(), enemies=(), live=(), js="0", py="", walk=None):
    """Data file for a room whose set and cameras stay as they are."""
    n = sorted((k for k in I.CAMERAS if k.rstrip("0123456789") == rid), key=lambda k: int(k[len(rid):]))
    reg(rid, name, None, [I.CAMERAS[k] for k in n], walk or I.WALK[rid], doors, items, examine, enemies, live, I.FLOOR_Y.get(rid), js, py=py)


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
        x, z, h, r = x0 + dx * i + rnd.uniform(-.02, .02), z0 + dz * i + rnd.uniform(-.02, .02), rnd.uniform(.16, .30), rnd.uniform(.04, .06)
        lathe(at(x, z, y), [(0, 0), (r, .005), (r, h * .7), (r * .45, h * .9), (r * .45, h), (0, h)], MATS["water"], 14)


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
    H = 2.75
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
    I.sconce(N @ T((.75, 0, 1.85)), True, 12), I.sconce(N @ T((4.75, 0, 1.85)), False, 0), I.sconce(at(5, 1.15, 0, 180) @ T((.7, 0, 1.85)), False, 0)
    # outside: rain-wet fire escape against the hotel's neon
    box(at(6.0, 0), (-.55, -1.4, .55), (.55, 1.4, .60), MATS["ironplate"])
    K.rail([(6.5, .6, -1.3), (6.5, .6, 1.3)], 1.0, "rustpaint", .02, .45), K.rail([(5.45, .6, 1.3), (6.5, .6, 1.3)], 1.0, "rustpaint", .02, .5)
    kit.building(at(9.0, -7.5, -3.4, -90), 5, 3, MATS["brickA"], MATS["stone"], .16)
    lamp("SPOT", at(8.6, -1.4, 4.3).translation, 1500, (.45, .62, 1), .12, aim=at(3.2, .2, .1).translation, angle=30, blend=.3), L("AREA", 7.6, 2.3, 1.5, 120, RED, 1.6, (4.6, 1.2, -.4))
    L("POINT", -4.2, 4.6, 3.6, 22, WARM, .2), L("POINT", -3.6, 2.2, .3, 7, WARM, .15)


reg("a_win", "二楼走廊尽头", room_a_win, [((-2.9, .85, -.88), (4.6, 1.15, .15), 26), ((4.72, 2.35, .92), (-2.6, .55, -.1), 26)],
    [[-5, -1.15, 5, 1.15], [-5, 1.15, -2.2, 1.45]], [("astair", -4.2, 1.35, 180, 1.4), ("alley", 4.95, 0, -90, 1.25)],
    [(-.15, .9, .68, "走廊小桌上，油灯旁")], [(4.9, 0, "钉死又被抓过的窗，窗外是消防梯"), (3.05, -.8, "坐在窗下的人，指甲断在木板上"), (1.3, -.95, "每扇门口都摆着接好的自来水"), (4.35, .8, "管理员的工具箱和梯子"), (-2.75, 2.2, "往楼下的路被家具堵死"), (-.4, -1.1, "墙上：是水")],
    [(-3.4, .4)], ["窗上的木板（撬开前封住窗框，撬开后落地）"], weather=dict(dust=.45, grime=.65, fade=.25), look=dict(target=.15, fog=.012, sat=1.05, black=.012, warm=1.15))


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
    flat(1.55, -6.5, .115, 1.9, .8, "sheet", 90), A.garment(1.6, -6.2, "clothB", 10, .12, 1.8), put("wooden_lantern_01", (1.95, -5.6, .1), s=.8), L("POINT", 1.8, .4, -5.6, 26, (1, .55, .2), .05), put("street_rat", (1.2, -6.9, .0, 60)) if False else None
    for x, y in ((1.8, 6.2), (4.6, 7.0)):
        put("exterior_aircon_unit", Ho @ T((x + 8, -.28, y - 1)))
    put("power_box_01", Di @ T((12.6, -.02, 1.6)), wall=False) if False else None
    for F_, xs in ((Ho, (3.0, 11.6)), (Di, (1.6, 13.4))):
        for x in xs:
            tube([F_ @ Vector((x, -.09, .1)), F_ @ Vector((x, -.09, 11))], .055, MATS["pole"])
    # car three: nose against the pharmacy's wall, one door open, the seat empty; something was carried to the gate
    C = at(3.05, 9.0, 0, 14)
    K.car(C, MATS["policepaint"], police=True)
    lamp("POINT", at(3.0, 9.0, 1.95).translation, 260, (.10, .22, 1), .1), lamp("POINT", at(3.35, 9.3, 1.95).translation, 130, (1, .05, .03), .1), lamp("SPOT", C @ Vector((0, -2.6, .75)), 1500, (1, .88, .66), .1, aim=C @ Vector((.2, -12, .3)), angle=55, blend=.5)
    A.trace(1.35, 8.6, "drag0", .8, 170, .006, 2.6), A.trace(1.25, 11.2, "drag1", .8, 178, .006, 2.4), A.casings(1.9, 7.3, 60, .55), A.shoe(1.75, 8.2), A.shoe(1.6, 8.35, side=True), A.glass_bits(2.0, 9.6, 160, .4)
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
    L("AREA", 0, 12, -6, 500, (.45, .62, 1), 5, (0, 0, -5)), L("AREA", 2, 11, 6, 380, (.45, .62, 1), 5, (2, 0, 6)), L("AREA", -1.9, 3.4, -11.6, 26, RED, 1.0, (0, .5, -8.5))
    A.shaft((-.2, 2.45, 5.5), (1.0, 0, 5.5), .12, .8, WARM, .05)


reg("alley", "后巷", room_alley, [((-1.75, 4.4, -11.9), (1.3, .7, 1.5), 27), ((.35, .75, 12.4), (1.55, 1.7, .5), 26), ((3.75, 3.7, -1.5), (.75, .45, 7.4), 27), ((1.7, 2.7, .2), (-1.1, .8, -8.5), 27)],
    [[-2.6, -13, 2.2, .9], [-.4, -1.95, 4.4, 13]], [("a_win", -.1, -11.7, 0, 1.0), ("upper", -1.9, -3.2, 90, 1.0), ("kitchen", -.25, 5.5, 90, 1.1), ("drug", -.25, 10.6, 90, 1.1)],
    [(1.8, -7.5, .75, "铺盖旁的纸箱上"), (3.4, 6.4, .95, "三号车引擎盖上")], [(3.0, 8.0, "三号警车：车门、空枪套，执勤记录在座位上"), (1.3, 10.6, "拖到铁门就断掉的血迹"), (1.7, 8.3, "整齐放着的一双鞋"), (1.7, -6.4, "流浪汉的铺盖和提灯"), (2.0, 13.1, "锁死的巷口铁门，外面是坎纳里街"), (-1.5, .1, "餐馆的垃圾箱")],
    [(1.7, 3.9), (.2, -7.0)], ["警灯闪烁（可选叠加）"], weather=dict(dust=.05, grime=.8, fade=.2), look=dict(target=.17, fog=.014, sat=1.08, black=.012, warm=1.15))
