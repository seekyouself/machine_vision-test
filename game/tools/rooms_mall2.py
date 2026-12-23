"""Founders Arcade, the rooms around the atrium: ground floor, second floor, third floor, basement. See rooms_mall.py."""
import math

import aftermath as A
import interiors as I
import sets as K
from interiors import RX, RY, S, at, flat, lathe, papers, pipe_run, put, quad, tube, wire
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd
from mathutils import Matrix, Vector
from rooms_deep import bottles
from rooms_mall import (H2, V3, band, bear, boxes, cart, chairs, cot, counter, crate, d_glass, d_shut, d_steel, flood, globe, gondola, goods, group, hole, letters, lying_mannequin, mannequin, neon, planter,
                        post, pr, rack, reg, rope, sheet, sheeted, shelf, shell, shutter, table, tape)

PY = "rooms_mall2.py"
MOON, WARM, COLD, GREEN = (.42, .60, 1.0), (1, .68, .36), (.80, .92, 1.0), (.75, .95, .80)


def spot(p, aim, e, col=WARM, r=.08, angle=80, blend=.6):
    lamp("SPOT", V3(*p), e, col, r, aim=V3(*aim), angle=angle, blend=blend)


def glow(p, e, col=WARM, r=.15):
    lamp("POINT", V3(*p), e, col, r)


def tubes(pts, L=1.2):
    """Fluorescent battens: (x, z, H, brightness[, rot[, loose]])."""
    for x, z, H, k, *o in pts:
        K.tube_light(at(x, z, H, o[0] if o else 0), L, k, loose=o[1] if len(o) > 1 else 0, energy=30)


def desk_lamp(x, z, y, rot=0, e=30):
    put("desk_lamp_arm_01", at(x, z, y, rot))
    p = at(x, z, y, rot) @ Vector((0, -.22, .34))
    lamp("SPOT", p, e * 3, WARM, .04, aim=p + Vector((0, 0, -1)), angle=130, blend=.7), lamp("POINT", p, e * .3, WARM, .05)


# ================================================================= ground floor
def truck_rear(x0, x1, z0, z1, y=0.0, h=2.7):
    """Box trailer backed up to the dock: open doors, lit load bay."""
    w = x1 - x0
    box(Matrix(), (x0, -z1, y - .12), (x1, -z0, y), MATS["mply"])
    for x in (x0, x1 - .06):
        box(Matrix(), (x, -z1, y - .1), (x + .06, -z0, y + h), MATS["stainless"])
        for k in range(int((z1 - z0) / .6)):
            box(Matrix(), (x + (.06 if x == x0 else -.03), -(z0 + .5 + k * .6), y), (x + (.09 if x == x0 else 0), -(z0 + .44 + k * .6), y + h), MATS["ironplate"])
    box(Matrix(), (x0, -z1, y + h), (x1, -z0, y + h + .07), MATS["stainless"]), box(Matrix(), (x0, -z1 - .02, y - .1), (x1, -z1 + .05, y + h), MATS["stainless"])
    box(Matrix(), (x0 + .1, -z1 + .3, y - .75), (x1 - .1, -z0 - .5, y - .12), MATS["black"])
    for q, a in ((x0, -108), (x1, 108)):                                         # doors folded back
        D = at(q, z0, y - .02, 180) @ RZ(a) if q == x1 else at(q, z0, y - .02, 0) @ RZ(180 + a)
        box(D, (-w / 2 if q == x1 else 0, -.03, 0), (0 if q == x1 else w / 2, .03, h), MATS["mwhite"], .01)


def room_dock():
    W = shell(-6, -8.5, 6, 8.5, 4.6, "mblock", "mblock", 1.2, "mdock", {"E": [(1.1, 1.2, 2.15, d_steel, "ml_staff")]}, ceil="concbase")
    # the bay is a metre lower than the platform: replace the floor there
    for o in [o for o in __import__("bpy").data.objects if o.name.startswith("box") and len(o.data.materials) and o.data.materials[0] == MATS["mdock"]]:
        __import__("bpy").data.objects.remove(o)
    box(Matrix(), (-6, .9, -1.1), (6, 8.5, 0), MATS["mdock"]), box(Matrix(), (.6, -8.5, -1.1), (6, .9, 0), MATS["mdock"]), box(Matrix(), (-4.5, -.55, -1.1), (.6, .95, 0), MATS["mdock"]), box(Matrix(), (-6, -8.5, -1.1), (.6, -.5, -1.0), MATS["mdock"])
    for i in range(6):
        box(Matrix(), (-6, .9 - .24 * i - .26, -1.0), (-4.5, .9 - .24 * i + .01, -.167 * (i + 1) + .0), MATS["mdock"])
    box(Matrix(), (-6.2, -8.5, -1.0), (-6, .9, .1), MATS["mblock"]), box(Matrix(), (-6, -8.7, -1.0), (.6, -8.5, .1), MATS["mblock"])
    box(Matrix(), (-4.5, -.62, -.16), (.62, -.5, .02), MATS["yellowline"], .01), box(Matrix(), (.55, -8.5, -.16), (.67, -.5, .02), MATS["yellowline"], .01)
    for x in (-4.3, -1.2):
        box(Matrix(), (x, -.75, -.75), (x + .35, -.55, -.1), MATS["rubber"], .02)
    D = at(-6, 2.8, -1.0, 90)                                                     # the side gate, chain cut
    K.door_swing(D, 1.4, 2.3, "rustpaint", ajar=14), K.chain(D @ Vector((-.2, -.10, 1.1)), D @ Vector((-.35, -.16, .1)), .02), sheet(D @ T((1.25, 0, 1.7)), "ml_dock", .8)
    truck_rear(-3.95, -1.35, .62, 8.45)
    # inside the trailer: what came in on September 28, what was to go out
    for i, (x, z) in enumerate(((-3.55, 4.6), (-3.55, 5.3), (-2.9, 6.4), (-1.75, 6.0), (-2.2, 6.6), (-3.5, 6.2))):
        y = crate(x, z, 90 if i % 2 else 0)
        if i % 3 != 1:
            crate(x, z + .03, 90 if i % 2 else 4, y + .012)
    for i in range(3):
        A.body_bag(-1.78, (2.0, 2.05, 4.1)[i], 2 + i * 3, y=(0, .22, 0)[i])
    box(Matrix(), (-3.0, -4.0, 2.60), (-2.3, -3.8, 2.64), MATS["mlampw"]), lamp("AREA", V3(-2.65, 2.5, 3.6), 120, COLD, .8, aim=V3(-2.6, 0, 2.6))
    # rolling door behind the cab, light under it
    shutter(W("S", -2.7) @ T((0, 0, -1.0)), 4.2, 3.6, .96), lamp("AREA", V3(-5.0, -.7, 8.3), 40, (1, .45, .15), 1.0, aim=V3(-5, -1, 3))
    # platform: cots by the hundred, a desk where nobody counted
    for i in range(4):
        for k in range(5 - i % 2):
            box(at(2.1, -6.9 + i * .55, k * .16) @ RZ(rnd.uniform(-2, 2)), (-.95, -.22, 0), (.95, .22, .14), MATS["mcot"], .02)
    for i in range(3):
        for k in range(3 - (i == 2)):
            crate(4.9, -6.6 + i * .95, 90, k * .50, .8, .62, .48)
    crate(3.6, -7.6, 8, 0, .8, .62, .48, lid=False), put("wooden_military_crate", (.4, -7.6, 0, 6))
    for i in range(6):
        crate(-3.1 + (i % 3) * .72, -6.9 + (i // 3) * .62, 0, .15, .66, .54, .5)
    for i in range(3):
        crate(-2.9 + i * .68, -6.6, 4, .66, .66, .54, .5, lid=i != 1)
    put("metal_office_desk", (4.4, 2.9, 0, -90)), desk_lamp(4.5, 2.4, .75, -90, 40), put("clipboard", at(4.3, 3.1, .75, 70)), papers(4.35, 2.9, .755, 5, .2), put("vintage_telephone_wall_clock", W("E", 3.6, 1.5), wall=True), chairs([(3.4, 3.0, 80)], "metal_stool_01")
    sheet(W("E", 2.2, 1.9), "ml_list", .5, 2), sheet(W("E", -3.6, 1.8), "ml_safe", .8), put("hand_truck", (3.4, -.9, 0, 200)), put("fire_alarm", W("E", .1, 1.6), wall=True)
    put("steel_frame_shelves_01", (5.4, 6.4, 0, -90))
    A.corpse("sit_worker", 1.35, -5.0, 60, pool=.9), A.trace(.6, -3.6, "drag0", 1.0, 30), A.trace(-1.0, -1.2, "drag1", 1.0, 150), flat(-2.4, .1, .006, 1.4, 1.0, "blood"), A.garment(2.2, .7), A.shoe(1.7, 5.4, side=True), A.shoe(-.6, -2.2), band(1.1, 4.7, "B"), band(3.6, 1.2, "W")
    put("painted_wooden_bench", (.0 + 3.0, 7.9, 0, 180)), put("Barrel_01", (1.3, 7.8)), put("plastic_crate_01", (5.3, 5.0, 0, 5)), put("plastic_crate_02", (5.3, 5.0, .33, 25))
    pipe_run([(-5.8, 4.1, -8.0), (5.8, 4.1, -8.0)], .09), pipe_run([(-.6, 4.25, -8.4), (-.6, 4.25, 8.4)], .13, "ironplate")
    for z in (-6.4, -2.4, 1.6, 5.6):
        box(Matrix(), (-6, -z - .12, 4.2), (6, -z + .12, 4.62), MATS["concbase"])
    for x, z, k in ((3.2, -4.6, 1), (3.2, 3.6, 0), (-3.4, -4.6, .9)):
        I.ceiling_lamp(at(x, z, 4.6), 1.0, bool(k), 70 * k)
    A.shaft((3.2, 3.4, -4.6), (3.2, .2, -4.6), .2, 1.9, WARM, .05)


dockY = lambda x, z: -1.0 if (x < -4.45 and z > .5) or (z > .6 and x < -4.0) else (-(z + .9) / 1.4 if x < -4.5 and z > -.9 else 0.0)
reg("m_dock", "卸货区", room_dock,
    [((5.5, 3.3, 7.6), (-1.0, .3, -.8), 26), ((-5.4, 1.0, 7.7), (-3.6, .3, -1.6), 25), ((-5.5, 2.9, -7.9), (3.0, .5, -1.2), 25), ((-2.6, 1.7, -2.6), (-2.65, .7, 5.4), 27)],
    [[-5.8, -8.3, 5.8, -.95], [-4.4, -1.0, 5.8, .55], [.75, .5, 5.8, 8.3], [-5.8, .9, -4.2, 8.2], [-5.8, -.95, -4.65, .95], [-3.8, .5, -1.5, 5.6]],
    [("tramhill", -6, 2.8, 90, 1.4), ("m_staff1", 6, 1.1, -90, 1.2)],
    [(4.4, 2.9, .77, "收货桌上，清单旁"), (-2.2, 5.0, .1, "拖车里的箱子中间"), (3.6, -7.6, .5, "没盖盖子的补给箱"), (1.4, -4.7, .1, "搬运工尸体旁")],
    [(-3.5, -6.7, "成垛的补给箱，封签：九月二十八日八点到货"), (4.4, 2.9, "收货桌：避难所物资单"), (-1.75, 2.2, "拖车里已经装好的裹尸袋：运来的是床，运走的是人"), (2.1, -6.2, "还没拆的行军床，堆得比人高"), (-6, 2.8, "侧门，剪断的新铁链挂在外面"), (1.1, 4.7, "一条剪断的蓝腕带")],
    [(1.8, -2.4), (3.8, 6.6), (-2.8, -4.6)], [], dockY, "(x<-5.25&&z>14)||(z>14.1&&x<-4.8)?-1:x<-5.3&&z>12.6?-(z-12.6)/1.4:0", look=dict(target=.19), off=(-.8, 13.5), py=PY)


def lockers(M, n=6, w=.32, h=1.85, open_=()):
    for i in range(n):
        x = i * w
        box(M, (x + .004, -.46, .08), (x + w - .004, 0, h), MATS["bluemetal"], .006)
        if i in open_:
            box(M, (x + .02, -.462, .12), (x + w - .02, -.30, h - .04), MATS["hole"]), box(M @ T((x, -.46, 0)) @ RZ(-105), (0, -.012, .10), (w, .004, h - .02), MATS["bluemetal"])
        else:
            for k in range(4):
                box(M, (x + .08, -.466, h - .22 - k * .035), (x + w - .08, -.458, h - .21 - k * .035), MATS["black"])
            box(M, (x + w - .06, -.475, .95), (x + w - .04, -.46, 1.05), MATS["steel"])
    box(M, (0, -.44, 0), (n * w, 0, .08), MATS["black"])


def room_staff1():
    """Global coordinates. A wide back room with lockers in the west, a narrow service passage running east behind the shops."""
    H = 2.9
    I.floor(5.2, 9.9, 47.8, 16.3, "mdock")
    P = lambda s, x0, z0, x1, z1, g=(): K.slab(I.wall_frame(s, x0, z0, x1, z1), abs(x1 - x0) if s in "NS" else abs(z1 - z0), H + .1, "paintgreen", "paintcream", 1.3, g, band="yellowline", base="black")
    P("N", 5.2, 13.1, 13.4, 13.1, [(8.9 - 5.2, 1.1, 2.1, d_steel, "ml_security")]), P("N", 13.4, 9.9, 47.8, 9.9, [(18.4 - 13.4, 1.1, 2.1, "wood"), (41.5 - 13.4, 1.1, 2.1, "wood")]), P("W", 5.2, 13.1, 5.2, 16.3, [(16.3 - 14.6, 1.2, 2.15, d_steel, "ml_dock")])
    P("W", 13.4, 9.9, 13.4, 13.1), P("S", 5.2, 16.3, 9.2, 16.3), P("S", 12.8, 16.3, 27.9, 16.3), P("E", 27.9, 12.4, 27.9, 16.3), P("S", 27.9, 12.4, 47.8, 12.4), P("E", 47.8, 9.9, 47.8, 12.4)
    I.ceiling(5.2, 13.0, 13.4, 16.4, H, "concbase"), I.ceiling(13.4, 9.8, 27.9, 16.4, H, "concbase"), I.ceiling(27.9, 9.8, 47.8, 12.5, H, "concbase")
    # stair down to the basement in the south wall
    box(Matrix(), (9.0, -16.45, -.0), (9.2, -16.3, H), MATS["paintcream"]), box(Matrix(), (12.8, -16.45, 0), (13.0, -16.3, H), MATS["paintcream"]), box(Matrix(), (9.2, -16.45, 2.2), (12.8, -16.3, H), MATS["paintcream"])
    box(Matrix(), (9.1, -18.4, -3), (12.9, -18.3, 2.6), MATS["concgrey"]), box(Matrix(), (9.1, -18.4, 2.2), (12.9, -16.3, 2.3), MATS["concbase"]), box(Matrix(), (12.8, -18.4, -3), (12.9, -16.3, 2.4), MATS["concgrey"]), box(Matrix(), (9.1, -18.4, -3), (9.2, -16.3, 2.4), MATS["concgrey"])
    for i in range(12):
        box(Matrix(), (12.6 - (i + 1) * .28, -18.3, -.18 * (i + 1) - .3), (12.6 - i * .28, -16.35, -.18 * i - .02), MATS["concgrey"], .006)
    K.rail([(11.7, 0, 16.4), (9.3, 0, 16.4)]), letters(at(11, 16.29, 2.45, 180), "BASEMENT", .2, "mwhite", "bold", .004)
    wire([(12.7, .9, 18.2), (9.4, -1.3, 18.2)], .02, "rustpaint")
    # a caged store splits the back room into two lanes
    for x0, x1 in ((15.4, 19.2), (21.0, 26.2)):
        for x in [x0 + k * (x1 - x0) / 4 for k in range(5)]:
            for z in (12.35, 13.45):
                box(at(x, z), (-.025, -.025, 0), (.025, .025, 2.3), MATS["ironplate"])
        for z in (12.35, 13.45):
            for q in (.05, 1.15, 2.27):
                box(Matrix(), (x0, -z - .015, q), (x1, -z + .015, q + .03), MATS["ironplate"])
            for k in range(int((x1 - x0) / .10)):
                tube([V3(x0 + k * .10, .05, z), V3(x0 + k * .10, 2.3, z)], .003, MATS["steel"])
        for k in range(int((x1 - x0) / .95)):
            shelf(at(x0 + .6 + k * .95, 13.2, 0), .88, .5, 2.0, 4, "ironplate", .7 if x0 > 20 else .5, size=(.10, .30), back=False)
    lockers(at(21.2, 9.9), 8, open_=(2, 5)), lockers(at(16.8, 16.3, 0, 180), 6, open_=(1,)), put("painted_wooden_bench", (22.5, 11.35, 0, 0), s=.8), A.garment(23.4, 11.0), A.shoe(22.0, 11.1), A.shoe(22.3, 11.0)
    # break corner with an unfinished supper
    put("round_wooden_table_01", (24.6, 15.2), s=.9), chairs([(23.7, 15.5, 60), (25.4, 14.7, -60), (24.9, 16.0, 170, 1)], "SchoolChair_01"), put("pot_enamel_01", at(24.5, 15.2, .70), s=.8), put("plastic_thermos", at(24.9, 15.1, .70)), put("cigarette_pack", at(24.3, 15.4, .70)), put("vintage_microwave", at(26.9, 15.95, .92, 180)), put("ClassicConsole_01", (26.9, 15.95, 0, 180))
    sheet(at(24.4, 16.29, 1.6, 180), "ml_staff", .7), I.corkboard(at(22.2, 16.29, 1.55, 180)), put("wall_clock", at(25.9, 16.29, 2.2, 180), wall=True), I.vending_machine(at(18.6, 15.9, 0, 180)), put("wooden_broom", at(27.7, 13.6, 0, -90), wall=False)
    # west leg: laundry carts the company left
    crate(6.2, 15.8, 0), crate(6.2, 15.8, 0, .39), crate(7.0, 15.9, 12), A.trace(7.6, 14.5, "drag0", .9, 90), A.corpse("prone_woman", 14.6, 14.9, 70, pool=.9), band(13.7, 14.6, "Y")
    # the long passage: pipes, bundled stock, a wheelchair, things pushed under a door
    for y, z, r, m in ((2.65, 12.15, .07, "rust"), (2.48, 12.2, .045, "copper"), (2.7, 10.2, .10, "ironplate")):
        pipe_run([(28.2, y, z), (47.6, y, z)], r, m)
    for x, q in ((30.2, 0), (31.0, 8), (30.6, 4)):
        put("cardboard_box_01", (x, 11.95, .42 if q == 4 else 0, q))
    put("wheelchair_01", (35.4, 11.8, 0, 60)), put("wooden_ladder", at(37.6, 12.32, 0, 180) @ RX(-8)), put("metal_trash_can", (39.2, 12.0), only="metal_trash_can_rust"), put("trashbag", (39.9, 12.0)), put("trashbag", (40.3, 11.9, 0, 70)), put("wooden_bucket_02", (44.0, 10.2)), put("wooden_broom", (44.3, 10.12))
    for i in range(3):
        put("plastic_crate_01", (45.6, 11.9, .31 * i, 6 * i))
    papers(41.4, 10.4, .003, 6, .25), A.mark(at(33.2, 9.9) @ T((0, -.01, 1.5)), "w_dontopen", 1.3, -2), A.trace(43.4, 11.2, "steps", .7, -90), A.trace(32.8, 11.0, "steps", .7, -90), flat(46.4, 11.0, .006, 1.2, .9, "blooddry"), A.corpse("sit_man", 47.2, 11.3, -80, pool=.6), sheet(at(38.4, 9.9, 1.6), "ml_notice", .45, 2)
    tubes([(8.5, 14.7, H, .9), (16.4, 11.1, H, 0), (17.2, 14.9, H, 1), (24.4, 14.9, H, .8), (23.6, 11.1, H, .9), (31.4, 11.1, H, .15), (36.4, 11.1, H, 1), (41.6, 11.1, H, 0, 0, 24), (45.4, 11.1, H, .8)])
    glow((10.8, .6, 17.6), 16, (1, .12, .06), .05)


reg("m_staff1", "一楼员工通道", room_staff1,
    [((12.9, 2.5, 13.6), (5.4, .8, 15.0), 24), ((13.8, 2.55, 16.0), (22.0, .8, 14.2), 24), ((26.9, 2.5, 13.75), (15.4, .7, 15.2), 26), ((14.0, 2.5, 10.3), (24.5, .7, 11.4), 27), ((28.4, 2.4, 10.3), (39.0, .8, 11.4), 29), ((47.2, 2.3, 10.4), (37.0, .7, 11.3), 29)],
    [[5.4, 13.3, 27.7, 16.1], [13.6, 10.1, 27.7, 13.3], [27.6, 10.1, 47.6, 12.2]],
    [("m_dock", 5.2, 14.6, 90, 1.2), ("m_cctv", 8.9, 13.1, 0), ("m_clock", 18.4, 9.9, 0), ("m_book", 41.5, 9.9, 0), ("m_b1", 11.6, 16.3, 180, 1.8)],
    [(24.6, 15.2, .72, "员工餐桌上"), (22.5, 11.35, .4, "更衣长凳上"), (45.6, 11.9, .95, "塑料箱上"), (17.4, 16.0, 1.0, "敞开的柜子里")],
    [(24.6, 15.2, "吃了一半的员工晚饭"), (21.9, 10.2, "被翻空的员工柜，制服还挂着"), (33.2, 9.9, "墙上的字：别开门"), (6.4, 15.8, "公司的补给箱堆进了员工通道"), (13.7, 14.6, "一条黄腕带"), (11, 16.3, "通往地下室的楼梯，底下是红色应急灯")],
    [(20.2, 14.9), (30.5, 11.0), (43.0, 11.0)], [], weather=dict(dust=.45, grime=.85, fade=.15), look=dict(target=.17, sat=.95), py=PY)


def monitor(M, name, e=0.0, col=(.6, .9, 1)):
    if name.startswith("ml_"):
        pr(name, .9)
        name += "_e"
    K.screen(M, name, .38, .29, e, col)


def room_cctv():
    H = 2.6
    W = shell(-3.6, -4.05, 3.6, 4.05, H, "panelwood", "paintcream", 1.0, "linobrown", {"N": [(.65, 1.2, 2.2, d_steel, "ml_security")], "S": [(-.7, 1.1, 2.1, d_steel, "ml_staff")]}, band="mahogany", missing=.05)
    # partition: control desk to the east, bunk and lockers to the west
    E = W("E", -.4)
    box(E, (-2.1, -.62, 0), (2.1, 0, .78), MATS["ironplate"], .01), box(E, (-2.2, -.95, .74), (2.2, 0, .79), MATS["mahogany"], .012), box(E, (-2.15, -.34, .79), (2.15, 0, 2.3), MATS["mblack"], .01)
    for i in range(6):
        c, r = i % 3, i // 3
        monitor(E @ T((-1.38 + c * 1.38, -.36, .95 + (1 - r) * .62)) @ S(1.28), ("ml_cam1", "ml_cam2", "tv_static", "ml_cam3", "ml_cam2", "ml_cam1")[i], 7)
        letters(E @ T((-1.38 + c * 1.38, -.37, .90 + (1 - r) * .62)), f"CAM {(2, 5, 4, 9, 3, 7)[i]:02d}", .05, "mwhite", "mono", .002)
    for i in range(26):
        cylinder(E @ T((-1.9 + (i % 13) * .13, -.72 + .10 * (i // 13), .79)), .018, .014, MATS[rnd.choice(("enamelred", "mwhite", "exitglow", "black", "bulb"))], n=12)
    put("cassette_player", E @ T((1.55, -.68, .79)) @ RZ(8))
    desk_lamp(2.95, 1.35, .79, -60, 42), put("korean_public_payphone_01", W("E", 2.35, 1.25), wall=True), papers(2.75, .2, .795, 5, .2), put("tea_set_01", at(2.7, -1.5, .79, 30), s=.8), I.ashtray(at(2.75, -.7, .79))
    put("GreenChair_01", (2.0, -.3, 0, 110)), A.garment(2.0, -.35, "clothB", y=.48)
    # key cabinet, duty map, the last call
    I.key_cabinet(W("S", 1.8, 1.45), 1.5, .8, 8, 3), sheet(W("N", -1.6, 1.55), "ml_dir", .78), sheet(W("N", 2.3, 1.6), "ml_list", .42, -3), I.corkboard(W("W", -2.4, 1.55)), put("wall_clock", W("S", .5, 2.15), wall=True)
    # store box and the guard's corner
    put("old_military_crate", (-2.9, 3.35, 0, 0)), put("vintage_flashlight", at(-2.8, 3.4, .62, 50)), lockers(W("W", 1.9) @ T((-.8, 0, 0)), 5, open_=(3,)), cot(at(-3.1, -1.1, 0, 0), blanket="mblanket"), put("ClassicNightstand_01", (-3.2, .25, 0, 90), s=.9), put("alarm_clock_01", at(-3.2, .3, .56, 80)), A.picture(at(-3.25, .1, .74, 80), "photo2", .14)
    shelf(W("N", -2.9), 1.1, .4, 1.9, 4, "ironplate", .5, size=(.08, .22)), put("fern_02", (3.1, 3.4), s=.8)
    put("wicker_basket_01", (.2, 3.7)), put("vintage_electric_kettle", at(-3.05, .05, .56, 120), s=.8), papers(1.0, 1.4, .003, 3, .4), flat(1.6, .9, .004, 2.2, 1.6, "rug_red", 8)
    A.candles(-2.4, 3.3, 4, .08, .62, 1, 7), I.ceiling_lamp(at(.2, 1.6, H), .35, True, 34), glow((1.9, 1.5, -.4), 16, (.45, .75, 1), .3)


reg("m_cctv", "监控室（存档）", room_cctv,
    [((-3.0, 2.25, 2.4), (2.6, .9, -.8), 23), ((3.1, 2.3, 3.5), (-2.4, .6, -1.6), 22), ((.4, 1.55, -.3), (3.3, 1.25, -.5), 28)],
    [[-3.45, -3.9, 3.45, 3.9]], [("m_atriumw", .65, -4.05, 0, 1.2), ("m_staff1", -.7, 4.05, 180)],
    [(2.7, .2, .8, "控制台上"), (2.75, 1.15, .8, "录音机（存档点）"), (-2.9, 3.35, .62, "军用木箱（储物箱）"), (-3.2, .25, .57, "床头柜上"), (-2.9, -3.7, 1.0, "铁架上")],
    [(3.2, -.4, "六个监视器：二楼桥、三楼床位、暗房、地下走廊"), (3.5, 2.3, "内线电话，听筒没挂好；旁边是保安韦恩的通话记录"), (1.8, 4.0, "钥匙柜，保安钥匙的钩子空着"), (-1.6, -4.0, "商场导览图"), (-3.1, -1.1, "保安的行军床和闹钟"), (2.3, -4.0, "贴在门边的名单，蓝色的都被划掉")],
    [], ["六个监视器的画面可以由游戏切换（东墙 z=-1.8..1.0 高1.2..2.2）"], weather=dict(dust=.4, grime=.6, fade=.1), look=dict(target=.16, fog=.006, warm=1.25), off=(9.6, 9.05), py=PY)


def bags(M, w, d, h, full=.8, size=(.2, .4)):
    """Handbags and cases on a shelf (a stock function for shelf())."""
    x = -w / 2 + .05
    while x < w / 2 - .25:
        k, t = rnd.uniform(.22, .36), min(h * .7, rnd.uniform(.16, .26))
        if rnd.random() < full:
            m = MATS[rnd.choice(("mahogany", "mcA", "mcF", "mcE", "vinylred", "mcD"))]
            box(M, (x, -.12, 0), (x + k, .06, t), m, .02), tube([M @ Vector((x + k * q, -.03, t + v)) for q, v in ((.25, 0), (.3, .07), (.7, .07), (.75, 0))], .008, m)
        x += k + .06


def books(M, w, d, h, full=.8, size=(.02, .05)):
    """Rows of spines (a stock function for shelf())."""
    by, x = {}, -w / 2
    while x < w / 2 - .06:
        if rnd.random() > full:
            x += rnd.uniform(.08, .3)
            continue
        k, c, hh = rnd.uniform(.015, .045), rnd.choice(("g0", "g1", "g3", "g4", "g5", "g6", "g7", "mcC", "mcB", "mcD", "mcA")), min(h * .95, rnd.uniform(.18, .27))
        by.setdefault(c, []).append((x, -d * .35 + rnd.uniform(0, .02), 0, x + k * .94, d * .15, hh))
        x += k
    for c, b in by.items():
        boxes(M, b, c)


def scol(x, z, H, r=.26, mat="mcreamst"):
    """Square shop column with a mirror band."""
    box(at(x, z), (-r, -r, 0), (r, r, H), MATS[mat], .01), box(at(x, z), (-r - .03, -r - .03, 0), (r + .03, r + .03, .22), MATS["mdark"], .01), box(at(x, z), (-r - .06, -r - .06, H - .25), (r + .06, r + .06, H), MATS["mcream"], .02)
    for a in range(4):
        box(at(x, z, 0, 90 * a), (-r + .05, -r - .012, .9), (r - .05, -r, 2.1), MATS["mirror"])


def room_dept():
    H = 3.6
    W = shell(-6, -6.2, 6, 6.2, H, "mcreamst", "mcream", 1.0, "mchk", {"S": [(3.05, 1.2, 2.2, d_glass)]}, band="mgold", cmat="mcream", missing=.03)
    for x in (-2.6, 2.6):
        for z in (-2.6, 2.4):
            scol(x, z, H)
    for z in (-6, -3.6, -1.2, 1.2, 3.6, 6):                                       # shallow coffers
        box(Matrix(), (-6, -z - .1, H - .28), (6, -z + .1, H), MATS["mcream"], .02)
    letters(W("N", 0, 2.8), "HALVORSEN'S", .62, "mgold", "serif", .05), letters(W("N", 0, 2.32), "SINCE 1911", .16, "mgold", "ital", .01)
    # perfume island in the middle: glass counters round a pillar of light
    for (x, z, a, w) in ((0, .75, 0, 2.4), (0, -.95, 180, 2.4), (1.5, -.1, 90, 1.1), (-1.5, -.1, -90, 1.1)):
        counter(at(x, z, 0, a), w, .5, 1.02, "mcreamst", glass=True)
        for k in range(int(w / .6)):
            bottles(at(x, z, 1.03, a) @ T((-w / 2 + .3 + k * .6, .02, 0)), .5, 5, .16)
            bottles(at(x, z, .74, a) @ T((-w / 2 + .3 + k * .6, .02, 0)), .5, 5, .14)
    box(at(0, -.1), (-.32, -.32, 0), (.32, .32, 2.3), MATS["mirror"], .01), box(at(0, -.1), (-.38, -.38, 2.3), (.38, .38, 2.42), MATS["mgold"], .02), sheet(at(0, .24, 1.75), "ml_fall", .42)
    A.corpse("sit_woman", .55, -.62, 160, pool=.7)
    # luggage counter with the waist packs, straight ahead of the door
    C = at(4.6, -1.6, 0, -90)
    counter(C, 2.6, .6, .95, "mahogany"), shelf(W("E", -1.6), 3.2, .42, 2.3, 4, "mahogany", .85, bags), letters(W("E", -1.6, 2.62), "LUGGAGE", .26, "mgold", "serif", .02)
    put("vintage_suitcase", C @ T((-.8, .05, .95)) @ RZ(10), only="suitcase_01"), box(C @ T((.35, -.02, .95)), (-.15, -.08, 0), (.15, .08, .16), MATS["mcF"], .04), tube([C @ Vector(p) for p in ((.20, 0, 1.03), (.05, -.12, .97), (.35, -.24, .96), (.66, -.12, .97), (.50, 0, 1.03))], .014, MATS["black"])
    spot((3.6, 3.4, -1.6), (4.7, .9, -1.8), 170, WARM, .06, 60)
    # clothing: rails, a stage of dummies, one of them pushed over
    for x, z, a in ((-4.4, 3.6, 0), (-4.4, 4.8, 0), (-.6, 4.6, 90), (.8, 4.3, 84)):
        rack(at(x, z, 0, a), 1.5)
    box(at(-4.4, -4.4), (-1.5, -1.2, 0), (1.5, 1.2, .28), MATS["mcreamst"], .02), box(at(-4.4, -4.4), (-1.5, -1.215, .10), (1.5, -1.2, .16), MATS["mgold"])
    mannequin(-5.2, -4.6, 25, "stand", "mcA", "mcF", .28), mannequin(-4.3, -5.0, 10, "wave", "mcE", "mcC", .28), mannequin(-3.5, -4.4, -15, "reach", "mcC", "mcD", .28), lying_mannequin(-2.4, -3.2, 60, top="mcB", low="mcB")
    spot((-3.2, 3.4, -1.8), (-4.4, 1.2, -4.8), 260, (1, .74, .46), .06, 62)
    # shoe corner: someone sorted singles into rows
    for i in range(3):
        for k in range(6):
            A.shoe(-5.2 + k * .26, -.9 + i * .42, 90 + rnd.uniform(-6, 6), mat=rnd.choice(("rubber", "panelwood", "mcA", "mahogany")))
    sheet(W("W", -.5, 1.7), "ml_notice", .6), put("Sofa_01", (-5.3, 1.4, 0, 90), s=.9), A.mark(W("W", 1.8, 1.9), "w_mom", 1.2, -3)
    # beds department became a family's room behind a clothes rail
    put("vintage_day_bed", (1.6, -5.4, 0, 0)), A.garment(1.6, -5.3, "mblanket", y=.55, s=1.6), put("side_table_01", (.2, -5.5)), put("vintage_oil_lamp", at(.2, -5.5, .56)), glow((.25, .95, -5.2), 14, (1, .55, .2), .06), bear(2.6, -4.6, -30, .3), rack(at(1.6, -4.0, 0, 3), 1.8, mats_=("mcB", "mcC", "mcD")), put("russian_food_cans_01", at(-.3, -5.5, 0, 20)), band(.5, -4.8, "W"), band(.65, -4.7, "W")
    A.garment(3.4, 4.3), A.garment(-2.6, 4.1), A.shoe(2.6, 1.0), papers(3.4, 4.9, .003, 4, .4), A.trace(3.0, 4.6, "steps", .8, 10), A.corpse("prone_man", 4.6, 2.9, 40, pool=1.0), A.glass_bits(2.0, .5, 90, .3)
    counter(at(4.9, 4.9, 0, -90), 1.3, .55, 1.0, "mahogany"), put("CashRegister_01", at(4.9, 4.9, 1.0, -90), s=.85)
    for x, z, on in ((-2.6, 0, 1), (2.6, 4.2, 0), (0, -3.6, 1), (3.0, 4.8, 1)):
        globe(at(x, z, H - .75), on, 34 if on else 0, .16), tube([V3(x, H - .6, z), V3(x, H, z)], .01, MATS["mgold"])
    lamp("AREA", V3(3.05, 1.8, 6.1), 26, (.5, .68, 1), 1.0, aim=V3(3.0, .5, 2))


reg("m_dept", "百货大厅", room_dept,
    [((5.5, 2.7, 5.7), (-1.2, .8, -1.2), 26), ((-5.5, 1.5, 5.6), (1.0, 1.0, -1.6), 25), ((-1.4, 3.1, -5.8), (3.6, .6, 1.4), 25), ((5.6, 2.3, -4.6), (-3.4, .8, -1.8), 25)],
    [[-5.85, -6.05, 5.85, 6.05]], [("m_atriumw", 3.05, 6.2, 180, 1.2)],
    [(4.55, -1.95, 1.0, "箱包柜台上的腰包"), (4.9, 4.9, 1.0, "收银机旁"), (.2, -5.5, .6, "油灯旁的小桌"), (0, .75, 1.05, "香水柜台上")],
    [(4.6, -1.6, "箱包柜台，腰包摆在最前面"), (-4.6, -.5, "按左右脚排好的单只鞋：有人在替失踪的人数数"), (1.6, -5.0, "家具区的床，一家人用衣架围出一间屋子"), (-4.4, -4.5, "假人台，少了一个"), (-6, 1.8, "墙上的留言：妈妈"), (0, 0, "香水柜台，香味盖不住别的味道")],
    [(-3.4, 3.0), (2.0, -2.6)], ["腰包（拿走后消失）：(4.62,-1.95) 高 .95，画面里已画，需要用货架补图盖掉或保留背景的箱包"], look=dict(target=.19), off=(-1.0, -11.2), py=PY)


def room_drug():
    H = 3.0
    W = shell(-4.4, -3.75, 4.4, 3.75, H, "mwhite", "paintcream", 1.0, "mfloorw", {"S": [(0, 1.2, 2.2, d_glass)]}, band="mteal", missing=.07)
    letters(W("N", -1.2, 2.72), "PRESCRIPTIONS", .30, "ntube_t", "black", .01, tubes=True), glow((-1.2, 2.6, -3.0), 26, (.1, .9, .85), .2)
    for i in range(3):
        shelf(W("N", -3.4 + i * 1.75), 1.7, .36, 2.3, 5, full=.9 - .2 * i, stock=lambda M, w, d, h, f, s: [bottles(M @ T((-w / 2 + .3 + k * .55, 0, 0)), .5, 6 if rnd.random() < f else 2, min(.24, h * .8)) for k in range(int(w / .55))])
    counter(at(-1.6, -2.25), 4.4, .55, 1.08, "mwhite", "mteal"), box(at(-3.3, -2.25, 1.08), (-.5, -.02, 0), (.5, .0, .7), MATS["glassm"]), put("CashRegister_01", at(.1, -2.25, 1.08, 4), s=.8), put("medical_box", at(-1.2, -2.2, 1.08, 14), s=.7), papers(-2.2, -2.25, 1.085, 5, .18), desk_lamp(-2.7, -2.1, 1.08, 20, 34)
    put("drawer_cabinet", (1.3, -3.4, 0, 0))
    # aisles: one straight, one pushed into the other
    gondola(at(-1.7, .2, 0, 0), 2.6, 1.45, 3, full=.35), gondola(at(1.35, -.1, 0, 90) @ RX(0), 2.4, 1.45, 3, full=.45), gondola(at(-1.7, 1.75, .04, 6) @ RX(-13), 2.4, 1.45, 3, full=.2)
    for s, z, w in (("E", -1.4, 2.4), ("E", 1.2, 2.4), ("W", -.6, 2.6)):
        shelf(W(s, z), w, .38, 1.9, 5, full=.55)
    for k in range(46):
        P = at(rnd.gauss(-1.0, .9), rnd.gauss(2.6, .35), .03, rnd.uniform(0, 360)) @ RX(90)
        cylinder(P, rnd.uniform(.014, .03), rnd.uniform(.05, .13), MATS[f"vial{rnd.randrange(5)}"], n=10)
    # the company's vaccination table, cards still in their stack
    table(at(3.1, 2.6, 0, 200), 1.4, .7, cloth="mteal"), crate(3.5, 2.5, 200, .74, .42, .30, .26), papers(2.8, 2.65, .75, 6, .12, ("doc0", "doc3")), sheet(W("E", 2.7, 1.7), "ml_blood", .62), chairs([(2.7, 1.7, 10)]), band(2.6, 2.7, "W", .745), band(2.75, 2.5, "Y", .745), band(2.95, 2.75, "B", .745)
    A.corpse("prone_medic", -3.3, 1.4, 20, pool=1.1), A.corpse("sit_man", 3.9, -2.9, -40, pool=.5), A.trace(-2.4, -1.2, "drag0", .9, 90), A.mark(W("W", 2.2, 1.6), "w_nohelp", 1.4, 2), put("potted_plant_01", (-3.9, 3.2), s=.7), put("wicker_basket_01", (.9, 2.9, 0, 30)), A.drop("wicker_basket_01", .2, 1.4, 70, (100, 0))
    tubes([(-1.8, -.9, H, 1), (1.8, -.9, H, .15), (-1.6, 2.2, H, .0, 0, 28), (2.2, 2.4, H, .8)]), lamp("AREA", V3(0, 1.8, 3.6), 22, MOON, .9, aim=V3(0, .4, 0))


reg("m_drug", "药房", room_drug,
    [((3.9, 2.55, 3.35), (-1.8, .5, -1.5), 23), ((-3.95, 2.0, -1.55), (2.6, .7, 2.0), 23), ((3.9, 2.5, -3.3), (-1.8, .5, 1.6), 23)],
    [[-4.25, -3.6, 4.25, 3.6]], [("m_atriumw", 0, 3.75, 180, 1.2)],
    [(-1.2, -2.2, 1.1, "配药柜台上的药箱旁"), (3.4, 2.5, .76, "接种桌上"), (3.9, -1.4, .95, "东墙货架空格"), (-1.7, .55, .6, "中间货架")],
    [(3.1, 2.6, "公司的“免费接种”桌：三种颜色的腕带摆成一排"), (4.4, 2.7, "抽血海报：很快就好"), (-1.2, -3.5, "被搬空的处方药架，止痛片和消炎药先没的"), (-1.7, 1.7, "推倒的货架，药瓶滚了一地"), (-4.4, 2.2, "墙上的字：没人来救")],
    [(-.4, -1.2)], [], look=dict(target=.18, sat=.95), off=(14.35, -8.75), py=PY)


def room_tool():
    H = 3.2
    W = shell(-4.9, -4, 4.9, 4, H, "mbrick", "mbrick", 1.2, "hallfloor", {"S": [(-1.45, 1.2, 2.2, d_steel, "ml_staff", "rustgreen")]}, ceil="lath")
    for x in (-3.6, -1.2, 1.2, 3.6):
        box(Matrix(), (x - .09, -4, H - .24), (x + .09, 4, H), MATS["bench"], .01)
    letters(W("N", 0, 2.72), "PIKE & SONS", .42, "mgold", "slab", .02)
    # pegboard wall of tools with chalk outlines where the axes were
    box(W("N", 0, .95), (-2.6, -.03, 0), (2.6, 0, 1.55), MATS["mply"])
    for x, n, y, a in ((-2.2, "crowbar_01", 1.65, 90), (-1.7, "hatchet", 1.7, 90), (-1.2, "sledgehammer_01", 1.6, 90), (-.6, "pipe_wrench", 1.7, 90), (0, "hatchet", 1.55, 90), (.5, "bolt_cutters_01", 1.6, 90), (1.1, "wooden_ladder", 0, 0), (1.6, "rusted_spade_01", 1.6, 90)):
        if n != "wooden_ladder":
            put(n, W("N", x, y) @ T((0, -.04, 0)) @ RX(90), wall=False)
    for i, x in enumerate((2.0, 2.35)):
        tube([W("N", x, 1.2) @ Vector(p) for p in ((0, -.034, 0), (0, -.034, .7), (.14, -.034, .78), (.14, -.034, .95), (-.06, -.034, .95), (-.06, -.034, .78), (0, -.034, .7))], .004, MATS["mwhite"])
    counter(at(.2, -2.7), 3.6, .65, .95, "bench", "mahogany"), put("bench_vice_01", at(-1.2, -2.75, .95, 10)), put("metal_toolbox", at(.4, -2.6, .95, 12)), put("CashRegister_01", at(1.5, -2.7, .95, 6), s=.8), desk_lamp(-.5, -2.55, .95, 10, 44), put("drill_press_01", (3.9, -3.3, 0, -30)), put("metal_tool_chest", (2.7, -3.55)), put("tool_cart", (3.9, -1.9, 0, -90))
    # stock aisles
    for x, a in ((-2.6, 90), (2.9, 90)):
        gondola(at(x, .5, 0, a), 3.0, 1.7, 4, "ironplate", .75, size=(.10, .26))
    gondola(at(.5, .7, 0, 90), 2.4, 1.7, 4, "ironplate", .5, size=(.10, .3))
    for z in (-1.8, .2, 2.2):
        shelf(W("W", z), 1.9, .45, 2.3, 5, "bench", .8, size=(.08, .24))
    for z in (.4, 2.4):
        shelf(W("E", z), 1.9, .45, 2.3, 5, "bench", .6, size=(.12, .3))
    # fuse board: the drawer that matters stands open and lit
    F = W("N", 3.4, 1.55)
    box(F, (-.5, -.12, -.42), (.5, 0, .42), MATS["ironplate"], .01), letters(F @ T((0, -.125, .33)), "FUSES", .10, "mwhite", "bold", .003)
    for i in range(12):
        cylinder(F @ T((-.36 + (i % 4) * .24, -.13, .12 - (i // 4) * .2)) @ RX(90), .035, .05, MATS["porcelain"], n=14), cylinder(F @ T((-.36 + (i % 4) * .24, -.18, .12 - (i // 4) * .2)) @ RX(90), .028, .012, MATS["copper"], n=14)
    spot((2.6, 2.9, -1.4), (3.4, 1.5, -4), 90, WARM, .05, 45)
    # someone made boards for the doors here; the last man at the bench
    for i in range(7):
        box(at(-3.7, 3.0, .05 + i * .035, 90 + rnd.uniform(-4, 4)), (-.9, -.08, 0), (.9, .08, .03), MATS["bench"], .003)
    put("cement_bag", (4.1, 3.4, 0, 20)), put("cement_bag", (4.2, 3.35, .14, -14)), put("propane_tank", (1.9, 3.6)), put("metal_jerrycan", (2.3, 3.6, 0, 30)), put("wooden_ladder", W("S", 3.4, 0) @ RX(-8)), A.corpse("prone_worker", 1.65, -.9, 160, pool=1.0), A.trace(-1.4, 2.9, "drag1", .9, 0), papers(-.2, 3.2, .003, 3, .3), put("wooden_crate_02", (-.2, 3.4, 0, 8))
    I.ceiling_lamp(at(-2.0, 2.6, H - .2), .5, True, 46), I.ceiling_lamp(at(1.7, .6, H - .2), .5, True, 40), I.ceiling_lamp(at(3.9, 2.6, H - .2), .5, False)


reg("m_tool", "五金店", room_tool,
    [((4.4, 2.75, 3.6), (-1.0, .6, -1.7), 23), ((-4.3, 2.2, -3.4), (1.4, .7, .6), 23), ((-1.5, 1.35, 3.5), (.8, 1.1, -3.4), 25)],
    [[-4.75, -3.85, 4.75, 3.85]], [("m_atriumw", -1.45, 4, 180, 1.2)],
    [(3.4, -3.7, 1.4, "保险丝板下的抽屉"), (.4, -2.6, 1.0, "柜台工具箱旁"), (-4.6, .2, 1.0, "西墙货架"), (2.7, -3.5, .95, "红色工具柜上")],
    [(3.4, -4, "保险丝板，工业保险丝在这里"), (2.2, -4, "工具墙上画着轮廓，斧子被拿走了"), (-3.7, 3.0, "锯好的木板：店主替避难所钉门窗"), (0, -4, "派克父子五金，店招"), (1.6, -.9, "倒在货架间的工人")],
    [(-1.0, -1.2)], [], look=dict(target=.18, warm=1.3), off=(24.0, -9.0), py=PY)


def room_toy():
    H = 3.2
    W = shell(-5.5, -3.4, 5.5, 3.4, H, "mteal", "mcream", 1.0, "mchk", {"S": [(0, 1.2, 2.2, d_glass)]}, band="mgold", missing=.05)
    for i in range(7):                                                            # painted pinwheels along the wall
        c, m = W("N", -4.6 + i * 1.53, 2.62), ("mcA", "mcE", "mpink", "mteal")
        for k in range(8):
            a = k * math.pi / 4
            mesh("pin", [(0, -.012, 0), (.30 * math.cos(a), -.012, .30 * math.sin(a)), (.22 * math.cos(a + .7), -.012, .22 * math.sin(a + .7))], [(0, 1, 2)], c, MATS[m[(k + i) % 4]])
    neon(W("E", -1.6, 2.5), "PLAY!", .55, "ntube_y", (1, .6, .15), 46)
    for x in (-4.2, -2.2, 2.2, 4.2):
        shelf(W("N", x), 1.8, .42, 2.05, 4, "mwhite", .85, size=(.14, .34))
    for s, z in (("W", -1.6), ("W", .4), ("E", .6)):
        shelf(W(s, z), 1.8, .42, 2.05, 4, "mwhite", .7, size=(.14, .34))
    # throne of bears: small ones around the big one
    box(at(0, -2.75), (-1.0, -.6, 0), (1.0, .65, .36), MATS["mcA"], .03), bear(0, -2.75, 0, 1.25, .36)
    for x, z, r, s, y in ((-.75, -2.4, 15, .42, .36), (.78, -2.45, -20, .40, .36), (-1.35, -2.2, 30, .36, 0), (1.3, -2.1, -25, .45, 0), (.5, -2.05, -8, .28, .0)):
        bear(x, z, r, s, y)
    spot((0, 3.0, -.6), (0, 1.0, -2.8), 230, (1, .82, .56), .05, 52), A.candles(-.2, -1.7, 6, .16, 0, .9, 9)
    # model railway table; the train ran till the battery died
    box(at(-2.6, .6), (-1.2, -.7, 0), (1.2, .7, .70), MATS["mcB"], .02), box(at(-2.6, .6), (-1.26, -.76, .70), (1.26, .76, .74), MATS["feltgreen"], .01)
    pts = [V3(-2.6 + .95 * math.cos(q * .2618), .755, .6 + .5 * math.sin(q * .2618)) for q in range(25)]
    for r in (0, .05):
        tube([p + (p - V3(-2.6, .755, .6)).normalized() * r for p in pts], .006, MATS["steel"])
    for k in range(4):
        q = .6 + k * .22
        box(at(-2.6 + .97 * math.cos(q), .6 + .52 * math.sin(q), .76, 90 - math.degrees(q)), (-.09, -.035, 0), (.09, .035, .075), MATS[("mcF", "mcA", "mcE", "mcD")[k]], .01)
    for x, z, h in ((-2.9, .5, .16), (-2.5, .75, .22), (-2.3, .4, .13)):
        box(at(x, z, .74, 12), (-.07, -.06, 0), (.07, .06, h), MATS["mcC"]), box(at(x, z, .74 + h, 12), (-.08, -.07, 0), (.08, .07, .03), MATS["mcA"])
    # toys lined up at child height as an audience; a crayon wall
    gondola(at(2.7, .7, 0, 0), 2.4, 1.3, 3, "mwhite", .7, size=(.12, .3)), put("football", (1.2, 1.7)), put("rubber_duck_toy", (.7, 1.2, 0, 40)), put("garden_gnome", (4.7, 2.9, 0, -120))
    for i in range(4):
        A.picture(W("S", -1.6 - i * .42, 1.05 + .12 * (i % 2)), f"kid{i}", .30, rnd.uniform(-5, 5))
    A.mark(W("S", -4.0, 1.1), "tally", .8), cot(at(-4.5, 2.5, 0, 90), blanket="clothB"), bear(-3.7, 2.9, 40, .25), A.shoe(-3.5, 2.3, s=.62, mat="mcA"), A.garment(-3.0, 2.8, "clothB", s=.7), band(-3.3, 2.5, "B")
    # the barking dog on the counter
    counter(at(3.6, 2.6, 0, 180), 1.9, .6, .95, "mcA", "mwhite"), put("CashRegister_01", at(4.1, 2.6, .95, 180), s=.8)
    D = at(3.1, 2.55, .955, 150)
    box(D, (-.05, -.10, .06), (.05, .10, .14), MATS["linen"], .03), box(D, (-.045, -.17, .12), (.045, -.07, .21), MATS["linen"], .03)
    for x in (-.035, .035):
        for y in (-.07, .07):
            cylinder(D @ T((x, y, 0)), .014, .07, MATS["linen"], n=8)
        box(D, (x - .015, -.12, .19), (x + .015, -.10, .24), MATS["mfur"])
    A.drop("SchoolChair_01", 1.4, 2.7, 30, (90, 0)), papers(.4, 2.4, .003, 4, .3), A.trace(1.9, -.6, "drag0", .8, 60), A.corpse("prone_woman", 4.4, -1.6, 30, pool=.9), flat(-.9, 1.6, .004, 1.7, 1.2, "rug_blue", 10)
    for k in range(14):
        box(at(rnd.gauss(-.9, .45), rnd.gauss(1.6, .3), .01, rnd.uniform(0, 360)), (-.03, -.03, 0), (.03, .03, .06), MATS[f"g{k % 8}"], .004)
    tubes([(-3.0, 1.6, H, .1), (3.0, -.6, H, 0, 0, 20)]), lamp("AREA", V3(0, 1.9, 3.2), 30, MOON, 1.0, aim=V3(-.6, .4, 0)), glow((-2.6, 2.6, .6), 26, (1, .7, .4), .2)


reg("m_toy", "玩具店", room_toy,
    [((4.9, 2.6, 2.4), (-1.2, .7, -1.3), 24), ((-5.0, 1.1, -2.6), (1.8, .8, 1.2), 24), ((-.9, 2.7, -3.0), (2.0, .4, 1.9), 22)],
    [[-5.35, -3.25, 5.35, 3.25]], [("m_atriume", 0, 3.4, 180, 1.2)],
    [(-.4, -1.6, .1, "大熊脚下的蜡烛旁"), (-2.6, 1.2, .76, "火车沙盘边"), (4.1, 2.6, 1.0, "收银台"), (-4.4, 2.5, .45, "小床上")],
    [(0, -2.7, "大熊巴纳比，脚下点着蜡烛：孩子们在这里等大人"), (3.1, 2.55, "还在叫的电动小狗"), (-2.6, .6, "火车沙盘"), (-3.0, 3.4, "贴在墙上的蜡笔画"), (-4.0, 3.4, "墙上划的正字，数到第四天就停了"), (-3.3, 2.5, "小床边一条剪断的蓝腕带")],
    [(3.4, -.7)], ["柜台上会叫会动的玩具狗 (3.1,2.55) 高 .95：画面里已有静止的一只，可用实时模型替换"], look=dict(target=.18, warm=1.25, sat=1.1), off=(39.5, -8.4), py=PY)


def dial(M, r=.16, h=4, m=17, mat="mahogany", hands=True):
    """Wall or shelf clock face on a wall frame."""
    lathe(M @ RX(90), [(0, 0), (r * 1.18, 0), (r * 1.22, .03), (r * 1.08, .05), (r, .035)], MATS[mat], 28)
    n = 28
    o = mesh("face", [(r * math.cos(i * 2 * math.pi / n), -.034, r * math.sin(i * 2 * math.pi / n)) for i in range(n)], [tuple(range(n))], M, MATS["dialwhite"])
    for i in range(12):
        a = i * math.pi / 6
        box(M @ RY(math.degrees(a)), (-r * .02, -.038, r * .78), (r * .02, -.034, r * (.94 if i % 3 else .98)), MATS["ink"])
    for a, q, w in (((h % 12 + m / 60) * 30, .52, .035), (m * 6, .80, .022)):
        box(M @ RY(a), (-r * w, -.043, -r * .1), (r * w, -.040, r * q), MATS["ink"])


def room_clock():
    H = 3.0
    W = shell(-5, -2.45, 5, 2.45, H, "panelwood", "papergreen", 1.0, "mparq", {"N": [(-.55, 1.2, 2.2, hole)], "S": [(-.6, 1.1, 2.1, "wood")]}, band="mahogany", ceil="mcream", base="mahogany")
    # clocks everywhere, each its own time; only one is right
    r = __import__("random").Random(5)
    for side, a, b in (("N", -4.6, -1.6), ("N", .6, 4.6), ("S", .5, 4.6), ("S", -4.6, -1.7), ("E", -2.0, 2.0)):
        x = a
        while x < b:
            for y in (1.45, 1.95, 2.45):
                if r.random() < .82:
                    dial(W(side, x + r.uniform(-.06, .06), y + r.uniform(-.07, .07)), r.uniform(.09, .19), r.randrange(12), r.randrange(60), r.choice(("mahogany", "mgold", "mblack", "oldbrass", "mwhite")))
            x += r.uniform(.42, .56)
    for x, z, a in ((-4.6, -1.0, 90), (-4.6, .1, 90), (4.55, 1.5, -90), (-3.2, 2.05, 180), (1.0, 2.1, 180)):
        put("vintage_grandfather_clock_01", (x, z, 0, a))
    # glass counter and the repairer's bench under its lamp
    counter(at(2.6, -.75), 2.6, .55, 1.0, "mahogany", glass=True), counter(at(.95, -1.4, 0, 90), 1.2, .5, 1.0, "mahogany", glass=True)
    for k in range(9):
        x = 1.5 + k * .27
        put(("mantel_clock_01", "alarm_clock_01")[k % 2], at(x, -.75, .52 if k % 3 else 1.01, r.uniform(-15, 15)), s=.8)
    B = at(-3.6, -1.95)
    counter(B, 1.9, .6, .86, "bench", "mahogany"), desk_lamp(-3.0, -1.95, .86, 20, 60), dial(at(-3.5, -1.95, .885) @ RX(-90), .15, 7, 5, "mgold"), put("WoodenChair_01", (-3.6, -1.1, 0, 190)), papers(-4.1, -1.9, .865, 2, .06)
    for k in range(20):
        cylinder(at(-3.6 + r.gauss(0, .3), -1.9 + r.gauss(0, .1), .862), r.uniform(.008, .03), .004, MATS[r.choice(("brass", "steel", "copper"))], n=12)
    # the clockmaker's bed, made; coat on a hook; a table laid for one
    put("vintage_day_bed", (3.5, 1.95, 0, 180)), box(at(3.5, 1.85, .50), (-.85, -.32, 0), (.85, .32, .06), MATS["mblanket"], .03), put("side_table_01", (2.2, 2.0)), put("vintage_oil_lamp", at(2.2, 2.0, .56)), glow((2.2, .95, 1.75), 12, (1, .55, .22), .05), put("side_table_tall_01", (-2.2, 1.9)), put("tea_set_01", at(-2.2, 1.9, .78, 20), s=.7), A.garment(4.6, -.2, "clothD")
    flat(0, .4, .004, 3.6, 1.7, "rug_red", 90), put("fancy_picture_frame_01", W("W", 1.5, 1.8), wall=True)
    # shutter housing over the door to the atrium (the leaf is live); sky light through it
    box(W("N", -.55, 2.22), (-.72, -.22, 0), (.72, 0, .32), MATS["ironplate"], .02), box(W("N", .28, 1.25), (-.07, -.05, -.10), (.07, 0, .10), MATS["yellowline"], .01), cylinder(W("N", .28, 1.25) @ T((0, -.05, 0)) @ RX(90), .035, .03, MATS["enamelred"], n=16)
    lamp("AREA", V3(-.55, 1.4, -2.6), 20, MOON, .9, aim=V3(-.4, 0, .5)), globe(at(2.7, -.3, 2.35), True, 40, .13), tube([V3(2.7, 2.46, -.3), V3(2.7, H, -.3)], .008, MATS["mgold"]), globe(at(-1.2, 1.2, 2.35), False, 0, .13), tube([V3(-1.2, 2.46, 1.2), V3(-1.2, H, 1.2)], .008, MATS["mgold"])


reg("m_clock", "钟表店", room_clock,
    [((4.5, 2.35, 1.2), (-2.6, .8, -.7), 24), ((-4.5, 2.2, 1.9), (2.2, .8, -.5), 24)],
    [[-4.85, -2.3, 4.85, 2.3]], [("m_atriumw", -.55, -2.45, 0, 1.2), ("m_staff1", -.6, 2.45, 180)],
    [(-4.0, -1.9, .88, "修表台上"), (2.2, 2.0, .6, "床边油灯旁"), (3.4, -.7, 1.02, "玻璃柜台上")],
    [(-3.5, -1.95, "修表台：灯还亮着，拆开的怀表停在七点零五分"), (0, -2.4, "满墙的钟，每一只走得都不一样"), (3.5, 1.9, "叠好的铺盖：老人哪里也没去过，也没登记"), (.28, -2.4, "卷帘按钮")],
    [], ["通中庭的小卷帘 (-.55,-2.45) 宽1.2 高2.2，按钮在门右边"], weather=dict(dust=.45, grime=.55, fade=.1), look=dict(target=.17, fog=.006, warm=1.35), off=(19.0, 7.45), py=PY)


def room_book():
    H = 3.1
    W = shell(-6.2, -2.45, 6.2, 2.45, H, "panelwood", "mcream", 1.0, "hallfloor", {"N": [(-.2, 1.2, 2.2, d_glass)], "S": [(1.8, 1.1, 2.1, "wood")]}, band="mahogany", missing=.04, base="mahogany")
    for side, xs in (("N", (-5.1, -3.2, -1.7, 1.5, 3.4, 5.2)), ("S", (-5.1, -3.2, -1.3, .1, 3.6, 5.3))):
        for x in xs:
            shelf(W(side, x), 1.2 if x in (.1, -1.7) else 1.75, .32, 2.25, 6, "mahogany", rnd.choice((.9, .8, .55)), books)
    for i, n in enumerate(("FICTION", "TRAVEL", "HISTORY", "MYSTERY")):
        x = (-5.1, -3.2, 3.4, 5.2)[i]
        box(W("N", x, 2.30), (-.42, -.34, 0), (.42, -.31, .20), MATS["mcD"], .005), letters(W("N", x, 2.40) @ T((0, -.342, 0)), n, .11, "mgold", "serif", .003)
    # free-standing cases across the room, the third gone over like a domino
    for x, a, t in ((-3.9, 90, 0), (3.6, 90, 0)):
        gondola(at(x, .0, 0, a), 1.9, 1.5, 4, "mahogany", .75, stock=books)
    gondola(at(4.75, -.15, .05, 90) @ RX(-24), 1.7, 1.5, 4, "mahogany", .3, stock=books)
    for k in range(34):
        box(at(rnd.gauss(5.3, .3), rnd.gauss(-.2, .7), rnd.uniform(.0, .10), rnd.uniform(0, 360)) @ RX(rnd.uniform(-18, 18)), (-.09, -.12, 0), (.09, .12, rnd.uniform(.015, .04)), MATS[rnd.choice(("g0", "g1", "g3", "g5", "mcC", "mcB"))])
    # signing display, untouched
    table(at(-.1, -.1, 0, 0), 1.5, .8, .72, cloth="mcB"), sheet(at(.95, -.55, 1.0, -20), "ml_book", .6), post(.95, -.53, 1.0)
    for i in range(18):
        box(at(-.55 + .24 * (i % 4), -.1 + .13 * (i // 12), .725 + .032 * (i // 4), rnd.uniform(-7, 7)), (-.085, -.12, 0), (.085, .12, .03), MATS["mcB"])
    # reading corner: a ring of chairs, a story hour that kept them quiet
    flat(-5.0, .1, .004, 1.7, 1.7, "rug_red"), put("ArmChair_01", (-5.4, .7, 0, 130))
    for x, z, a in ((-4.95, -.9, 20), (-5.6, -.5, 70)):
        put("folding_wooden_stool", (x, z, 0, a))
    A.candles(-4.8, .2, 6, .14, 0, .85, 14), box(at(-5.1, .1, .01, 24), (-.12, -.16, 0), (.12, .16, .03), MATS["mcC"]), bear(-4.7, -.4, 200, .26), put("throw_pillows_01", (-5.7, .1, 0, 60))
    counter(at(2.2, -1.15, 0, 0), 1.7, .55, 1.0, "mahogany"), put("CashRegister_01", at(2.6, -1.15, 1.0, 0), s=.8), I.bankers_lamp(at(1.75, -1.1, 1.0)), glow((1.75, 1.35, -.9), 18, (1, .75, .4), .06), papers(2.1, -1.1, 1.005, 2, .06)
    A.corpse("sit_woman", -2.1, 1.75, 180, pool=.4), A.trace(1.5, .9, "steps", .7, 80), A.corpse("prone_man", 2.6, 1.0, 95, pool=1.0), sheet(W("S", 2.7, 1.55), "ml_staff", .45), papers(-1.4, .9, .003, 4, .3)
    globe(at(-2.4, .3, 2.45), True, 40, .13), globe(at(1.9, .3, 2.45), False, 0, .13), tube([V3(-2.4, 2.55, .3), V3(-2.4, H, .3)], .008, MATS["mgold"]), tube([V3(1.9, 2.55, .3), V3(1.9, H, .3)], .008, MATS["mgold"]), lamp("AREA", V3(-.2, 1.7, -2.3), 22, MOON, .9, aim=V3(0, .2, 1)), spot((4.6, 2.9, 1.7), (5.0, .2, -.4), 60, (.8, .9, 1), .05, 60)


reg("m_book", "书店", room_book,
    [((5.8, 2.5, 1.9), (-.6, .7, -.3), 24), ((-5.7, 1.4, 2.0), (1.2, .8, -.4), 24), ((-1.0, 2.5, -2.0), (4.4, .4, .9), 23)],
    [[-6.05, -2.3, 6.05, 2.3]], [("m_atriume", -.2, -2.45, 0, 1.2), ("m_staff1", 1.8, 2.45, 180)],
    [(1.9, -1.15, 1.02, "收银台银行灯旁"), (-.1, -.1, .85, "签售桌的书堆上"), (-5.4, .7, .45, "读书角的扶手椅"), (3.6, .4, .9, "中间书架")],
    [(-.1, -.1, "《安静的河》签售桌，一本也没动过"), (-5.0, .2, "读书角：一圈小凳子和蜡烛，有人给孩子念书，让他们别出声"), (5.0, -.2, "推倒的书架"), (1.8, 2.45, "通员工通道的后门")],
    [(3.0, .2)], [], weather=dict(dust=.45, grime=.6, fade=.1), look=dict(target=.17, warm=1.3), off=(39.7, 7.45), py=PY)
