"""Founders Arcade, the rooms around the atrium: ground floor, second floor, third floor, basement. See rooms_mall.py."""
import math

import aftermath as A
import interiors as I
import sets as K
from interiors import RX, RY, S, at, flat, lathe, papers, pipe_run, put, quad, tube, wire
from kit import MATS, RZ, T, box, cylinder, lamp, mesh, plain, rnd
from mathutils import Matrix, Vector
from rooms_deep import bottles
from rooms_mall import (H2, V3, band, bear, boxes, cart, chairs, cot, counter, crate, d_glass, d_shut, d_steel, fill, flood, globe, gondola, goods, group, hole, letters, lying_mannequin, mannequin, neon, planter,
                        post, pr, rack, reg, rope, sheet, sheeted, shelf, shell, shutter, table, tape, themed)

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
        box(Matrix(), (x, -z1, y - .1), (x + .06, -z0, y + h), MATS["mwhite"])
        for k in range(int((z1 - z0) / .6)):
            box(Matrix(), (x + (.06 if x == x0 else -.03), -(z0 + .5 + k * .6), y), (x + (.09 if x == x0 else 0), -(z0 + .44 + k * .6), y + h), MATS["ironplate"])
    box(Matrix(), (x0, -z1, y + h), (x1, -z0, y + h + .07), MATS["mwhite"]), box(Matrix(), (x0, -z1 - .02, y - .1), (x1, -z1 + .05, y + h), MATS["mwhite"])
    box(Matrix(), (x0 + .1, -z1 + .3, y - .75), (x1 - .1, -z0 - .5, y - .12), MATS["black"])
    for q, k in ((x0, -1), (x1, 1)):                                             # doors latched back along the sides
        G = at(q + k * .05, z0 + w / 4 + .03, y - .02, 90 * k)
        box(G, (-w / 4, -.05, 0), (w / 4, 0, h), MATS["mfoil"], .01), box(G, (-w / 4 + .06, -.056, .06), (w / 4 - .06, -.05, h - .06), MATS["mwhite"], .004)
        for u in (-.18, .18):
            cylinder(G @ T((u, -.075, .08)), .014, h - .16, MATS["steel"], n=10), box(G @ T((u, -.09, 1.0)), (-.02, -.02, -.02), (.16, .015, .03), MATS["steel"], .004)
        for z in (.3, 1.3, 2.3):
            box(G, (-.06 * k - w / 4 * k - .05, -.07, z), (-.06 * k - w / 4 * k + .12, -.05, z + .09), MATS["iron"])
        box(at(q + k * .06, z0 - .02, y - .62), (-.16 if k > 0 else -.02, -.04, 0), (.02 if k > 0 else .16, .03, .34), MATS["black"], .01)
        for u, m in ((.06, "enamelred"), (.17, "bulb"), (.28, "enamelred")):
            cylinder(at(q - k * .07, z0 - .06, y - .60 + u) @ RX(90), .042, .02, MATS[m], n=14)
    for zc in (z0 + 1.55, z0 + 2.5):                                             # rear axles
        for x in (x0 + .02, x1 - .30):
            M = at(x, zc, y - .58) @ RY(90)
            cylinder(M, .42, .28, MATS["rubber"], n=32), cylinder(M @ T((0, 0, -.012)), .24, .304, MATS["ironplate"], n=24), cylinder(M @ T((0, 0, -.03)), .09, .34, MATS["rustpaint"], n=12)
            for q in range(8):
                a = q * math.pi / 4
                cylinder(M @ T((.16 * math.cos(a), .16 * math.sin(a), -.02)), .014, .322, MATS["steel"], n=6)
    for x in (x0, x1 - .04):
        box(Matrix(), (x, -z1 + .2, y - .62), (x + .04, -z0 - 3.1, y - .52), MATS["ironplate"]), box(Matrix(), (x, -z1 + .2, y - .36), (x + .04, -z0 - 3.1, y - .26), MATS["ironplate"])
    box(Matrix(), (x0 + .1, -z0 - .05, y - .02), (x1 - .1, -z0 + 1.35, y + .035), MATS["ironplate"], .006)       # tail lift lowered onto the dock
    for k in range(9):
        box(Matrix(), (x0 + .16, -z0 + .08 + k * .14, y + .035), (x1 - .16, -z0 + .10 + k * .14, y + .041), MATS["steel"])
    box(Matrix(), (x0 + .1, -z0 + 1.24, y + .034), (x1 - .1, -z0 + 1.35, y + .043), MATS["yellowline"])
    # cab: forward control, dark windows, roof fairing
    c0, c1 = z1 + .12, z1 + 1.45
    C = lambda a, b, m, r=.02: box(Matrix(), (a[0], -a[1], a[2]), (b[0], -b[1], b[2]), MATS[m], r)
    C((x0 + .08, c1, y - .62), (x1 - .08, c0, y + 1.75), "wbB", .07), C((x0 + .2, c1 - .1, y + 1.7), (x1 - .2, c0, y + 2.55), "mwhite", .16)
    for x, k in ((x0 + .08, -1), (x1 - .08, 1)):
        a = sorted((x - .01 * k, x + .012 * k))
        C((a[0], c1 - .22, y + .78), (a[1], c0 + .28, y + 1.48), "mblack", .004), C((a[0], c1 - .16, y - .30), (a[1], c1 - .15, y + 1.6), "black", 0), C((a[0], c0 + .20, y - .30), (a[1], c0 + .21, y + 1.6), "black", 0), C((a[0] - .01, c0 + .28, y + .55), (a[1] + .01, c0 + .46, y + .60), "chrome", .004)
        cylinder(at(x - (.27 if k > 0 else .02), (c0 + c1) / 2, y - .56) @ RY(90), .44, .29, MATS["rubber"], n=32), cylinder(at(x - (.28 if k > 0 else .03), (c0 + c1) / 2, y - .56) @ RY(90), .24, .31, MATS["ironplate"], n=20)
        tube([V3(x, y + 1.5, c1 - .14), V3(x + .22 * k, y + 1.55, c1 - .08), V3(x + .22 * k, y + .95, c1 - .08)], .012, MATS["black"]), box(at(x + .22 * k, c1 - .08, y + .95), (-.09, -.02, 0), (.09, .03, .45), MATS["black"], .02)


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
    truck_rear(-3.95, -1.35, .62, 6.92)
    for x, a in ((-1.28, 90), (-4.02, -90)):                                      # the carrier's name down both sides
        G = at(x + (.05 if a < 0 else -.05), 4.40, 0, a)
        box(G, (-2.45, -.012, .85), (2.45, 0, 1.75), MATS["mwhite"]), box(G, (-2.45, -.016, .85), (2.45, 0, .95), MATS["wbB"]), letters(G @ T((0, -.018, 1.34)), "KRONOS PHARMA", .55, "wbB", "black", .003), letters(G @ T((0, -.012, .55)), "COLD CHAIN  -  DO NOT DELAY", .18, "mwhite", "bold", .003)
    # inside the trailer: what came in on September 28, what was to go out
    for i, (x, z) in enumerate(((-3.55, 3.4), (-3.55, 4.1), (-2.9, 6.3), (-1.75, 5.4), (-2.1, 6.4), (-3.5, 5.9))):
        y = crate(x, z, 90 if i % 2 else 0)
        if i % 3 != 1:
            crate(x, z + .03, 90 if i % 2 else 4, y + .012)
    for i in range(3):
        A.body_bag(-1.78, (2.0, 2.05, 4.1)[i], 2 + i * 3, y=(0, .22, 0)[i])
    box(Matrix(), (-3.0, -4.0, 2.60), (-2.3, -3.8, 2.64), MATS["mlampw"]), lamp("AREA", V3(-2.65, 2.5, 3.6), 120, COLD, .8, aim=V3(-2.6, 0, 2.6))
    # rolling door behind the cab, light under it
    shutter(W("S", -2.7) @ T((0, 0, -1.0)), 4.2, 3.6, .96), lamp("AREA", V3(-5.0, -.7, 8.3), 40, (1, .45, .15), 1.0, aim=V3(-5, -1, 3))
    # loading doors, dock lights, sprinkler main, conduits, bumpers
    for F, t in ((W("N", -3.3), "BAY 2"), (W("W", -4.4), "BAY 3")):
        shutter(F @ T((0, -.03, 0)), 2.9, 3.0, 1.0, dent=.05)
        for q in (-1.55, 1.45):
            box(F, (q, -.10, 0), (q + .10, 0, 3.1), MATS["yellowline"], .01)
            for k in range(6):
                box(F, (q - .002, -.103, .15 + k * .5), (q + .102, -.02, .38 + k * .5), MATS["mblack"])
        letters(F @ T((0, -.05, 3.72)), t, .34, "yellowline", "black", .004), box(F, (1.75, -.12, 1.25), (1.99, 0, 1.60), MATS["ironplate"], .01)
        for k, m in enumerate(("mexit", "enamelred")):
            cylinder(F @ T((1.87, -.12, 1.35 + .14 * k)) @ RX(90), .03, .03, MATS[m], n=14)
        tube([F @ Vector((1.87, -.05, 1.6)), F @ Vector((1.87, -.05, 4.2))], .016, MATS["steel"])
        box(F, (-.45, -.32, 3.32), (.45, -.05, 3.40), MATS["ironplate"], .01), box(F, (-.40, -.30, 3.30), (.40, -.08, 3.325), MATS["mlampw"]), lamp("SPOT", F @ Vector((0, -.25, 3.25)), 150, (1, .80, .55), .15, aim=F @ Vector((0, -.9, 0)), angle=115, blend=.8)
    for x in (-4.9, .1, 4.9):
        tube([V3(x, 4.05, -8.2), V3(x, 4.05, 8.2)], .035, MATS["enamelred"])
        for z in range(-7, 9, 3):
            cylinder(at(x, z, 3.93), .018, .12, MATS["brass"], n=8)
    pipe_run([(5.86, .1, -7.9), (5.86, 4.05, -7.9)], .06, "rust"), pipe_run([(-5.86, .1, -7.0), (-5.86, 4.05, -7.0)], .05, "copper"), K.valve(W("W", 6.9, 1.4))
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
    # a queue of loaded trolleys at the tail of the lorry, straps, delivery notes, hoist chain, tyre marks
    for k, (x, z, a) in enumerate(((-2.2, -2.0, 4), (-1.0, -2.4, -14), (.3, -2.1, 10))):
        G = at(x, z, 0, a)
        box(G, (-.42, -.62, .16), (.42, .62, .21), MATS["ironplate"], .01), tube([G @ Vector(p) for p in ((-.38, -.60, .2), (-.38, -.68, 1.0), (.38, -.68, 1.0), (.38, -.60, .2))], .018, MATS["chrome"])
        for u in (-.34, .34):
            for v in (-.5, .5):
                cylinder(G @ T((u - .02, v, .08)) @ RY(90), .08, .04, MATS["rubber"], n=16)
        q = G.translation
        h = crate(q.x, -q.y, a + 90, .21, .66, .54, .46)
        h = crate(q.x, -q.y, a + 88, h, .66, .54, .46) if k != 1 else h
        for u in (-.16, .16):
            box(G, (u - .025, -.345, .21), (u + .025, .345, h + .004), MATS["yellowline"])
        quad(G @ T((0, 0, h + .008)) @ RZ(12) @ RX(-90), .21, .29, "doc1")
    for u in (-2.75, -1.75):                                                # straps over the stack on the pallet
        box(Matrix(), (u - .03, 5.95, .1), (u + .03, 7.22, 1.17), MATS["yellowline"])
    tube([V3(-.4, 4.2, -5.8), V3(4.6, 4.2, -5.8)], .07, MATS["yellowline"]), box(at(1.2, -5.8, 3.7), (-.2, -.16, 0), (.2, .16, .42), MATS["yellowline"], .03), K.chain(V3(1.2, 3.7, -5.8), V3(1.2, 1.9, -5.8), .0, .018), tube([V3(1.2, 1.9, -5.8), V3(1.28, 1.78, -5.8), V3(1.2, 1.68, -5.8), V3(1.1, 1.76, -5.8)], .022, MATS["steel"])
    for x in (-4.9, -5.6):
        box(at(x, 4.6, -.999, 1), (-.10, -3.6, 0), (.10, 3.6, .002), MATS["rubber"])
        for k in range(48):
            box(at(x + (.05 if k % 2 else -.05), 1.1 + k * .147, -.998, 22 if k % 2 else -22), (-.05, -.012, 0), (.05, .012, .002), MATS["mdock"])
    for x, z, a in ((2.4, -2.6, 0), (3.6, -3.6, 8)):
        put("cardboard_box_01", (x, z, 0, a))
    papers(-.8, -3.6, .003, 9, .6, ("doc0", "doc1", "doc3")), sheet(W("N", 2.6, 1.8), "ml_dock", 1.1), sheet(W("N", .9, 1.7), "ml_list", .5, 2), lamp("SPOT", V3(-1.0, 4.2, -4.2), 260, (1, .80, .55), .08, aim=V3(-1.2, .4, -1.6), angle=80, blend=.7)
    A.corpse("sit_worker", 1.35, -5.0, 60, pool=.9), A.trace(.6, -3.6, "drag0", 1.0, 30), A.trace(-1.0, -1.2, "drag1", 1.0, 150), flat(-2.4, .1, .006, 1.4, 1.0, "blood"), A.garment(2.2, .7), A.shoe(1.7, 5.4, side=True), A.shoe(-.6, -2.2), band(1.1, 4.7, "B"), band(3.6, 1.2, "W")
    put("painted_wooden_bench", (.0 + 3.0, 7.9, 0, 180)), put("Barrel_01", (1.3, 7.8)), put("plastic_crate_01", (5.3, 5.0, 0, 5)), put("plastic_crate_02", (5.3, 5.0, .33, 25))
    pipe_run([(-5.8, 4.1, -8.0), (5.8, 4.1, -8.0)], .09), pipe_run([(-.6, 4.25, -8.4), (-.6, 4.25, 8.4)], .13, "ironplate")
    for z in (-6.4, -2.4, 1.6, 5.6):
        box(Matrix(), (-6, -z - .12, 4.2), (6, -z + .12, 4.62), MATS["concbase"])
    for x, z, k in ((3.2, -4.6, 1), (3.2, 4.4, .8), (-3.4, -4.6, .9)):
        I.ceiling_lamp(at(x, z, 4.6), 1.0, bool(k), 130 * k)
    lamp("SPOT", W("W", 5.0, 3.4) @ Vector((0, -.2, 0)), 160, (1, .56, .25), .1, aim=V3(-4.9, -1, 4.2), angle=110, blend=.7), box(W("W", 5.0, 3.3), (-.16, -.2, 0), (.16, 0, .2), MATS["ironplate"], .02)
    A.shaft((3.2, 3.4, -4.6), (3.2, .2, -4.6), .2, 1.9, WARM, .05)


dockY = lambda x, z: -1.0 if (x < -4.45 and z > .5) or (z > .6 and x < -4.0) else (-(z + .9) / 1.4 if x < -4.5 and z > -.9 else 0.0)
reg("m_dock", "卸货区", room_dock,
    [((3.9, 3.2, -5.6), (-2.2, .6, .9), 25), ((-5.5, 3.5, 8.1), (-4.3, -.5, .6), 22), ((-5.5, 2.9, -7.9), (3.0, .5, -1.2), 25), ((-2.6, 1.9, -1.0), (-2.65, .7, 5.4), 25), ((5.5, 3.3, 7.8), (1.8, .4, .6), 24)],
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
    M = at(7.2, 13.1)
    # time clock and card racks by the security door, meters, a loaded trolley, notices, pipes on the west wall
    box(M @ T((0, 0, 1.25)), (-.17, -.20, 0), (.17, 0, .46), MATS["ironplate"], .02), dial(M @ T((0, -.20, 1.53)), .11, 7, 5, "chrome"), box(M @ T((0, -.21, 1.30)), (-.07, -.03, 0), (.07, 0, .05), MATS["black"])
    for q in (-.62, .42):
        box(M @ T((q, 0, 1.05)), (0, -.05, 0), (.30, 0, .95), MATS["bench"], .008)
        for k in range(9):
            box(M @ T((q, -.05, 1.10 + k * .098)), (.04, -.012, 0), (.26, 0, .075), MATS["mcC" if rnd.random() < .7 else "hole"])
    for k, x in enumerate((6.1, 5.65)):
        G = at(x, 16.3, 1.35, 180)
        box(G, (-.17, -.16, 0), (.17, 0, .42), MATS["ironplate"], .02), cylinder(G @ T((0, -.16, .25)) @ RX(90), .11, .03, MATS["mwhite"], n=22), tube([G @ Vector((0, -.08, .42)), G @ Vector((0, -.08, 1.55))], .02, MATS["steel"]), tube([G @ Vector((0, -.08, 0)), G @ Vector((0, -.08, -1.3))], .02, MATS["steel"])
    pipe_run([(5.3, 2.6, 15.9), (13.2, 2.6, 15.9)], .08, "rust"), pipe_run([(5.3, 2.45, 13.3), (13.2, 2.45, 13.3)], .05, "copper"), pipe_run([(5.35, .1, 13.4), (5.35, 2.7, 13.4)], .06, "rust")
    put("industrial_storage_cart", (8.4, 15.75, 0, 92)), put("cardboard_box_01", (8.4, 15.75, .85, 8), s=.8), sheet(at(5.2, 13.7, 1.7, 90), "ml_notice", .5, 2), sheet(at(10.3, 13.1, 1.7), "ml_line", .8, -2), sheet(at(11.4, 13.1, 1.65), "ml_safe", .55), papers(9.6, 14.3, .003, 6, .5), A.garment(7.7, 13.8), put("fire_alarm", at(12.6, 13.1, 1.6), wall=True), I.ceiling_lamp(at(11.6, 14.6, H), .3, True, 30)
    fill(5.4, 13.2, 27.7, 16.2, H, .9), fill(13.6, 10, 47.6, 12.3, H, .9), glow((10.8, .6, 17.6), 16, (1, .12, .06), .05)


reg("m_staff1", "一楼员工通道", room_staff1,
    [((12.9, 2.5, 13.6), (5.4, .8, 15.0), 24), ((13.8, 2.55, 16.0), (22.0, .8, 14.2), 24), ((26.9, 2.5, 13.75), (15.4, .7, 15.2), 26), ((14.0, 2.5, 10.3), (24.5, .7, 11.4), 27), ((28.4, 2.4, 10.3), (39.0, .8, 11.4), 29), ((47.2, 2.3, 10.4), (37.0, .7, 11.3), 29)],
    [[5.4, 13.3, 27.7, 16.1], [13.6, 10.1, 27.7, 13.3], [27.6, 10.1, 47.6, 12.2]],
    [("m_dock", 5.2, 14.6, 90, 1.2), ("m_cctv", 8.9, 13.1, 0), ("m_clock", 18.4, 9.9, 0), ("m_book", 41.5, 9.9, 0), ("m_b1", 11.6, 16.3, 180, 1.8)],
    [(24.6, 15.2, .72, "员工餐桌上"), (22.5, 11.35, .4, "更衣长凳上"), (45.6, 11.9, .95, "塑料箱上"), (17.4, 16.0, 1.0, "敞开的柜子里")],
    [(24.6, 15.2, "吃了一半的员工晚饭"), (21.9, 10.2, "被翻空的员工柜，制服还挂着"), (33.2, 9.9, "墙上的字：别开门"), (6.4, 15.8, "公司的补给箱堆进了员工通道"), (13.7, 14.6, "一条黄腕带"), (11, 16.3, "通往地下室的楼梯，底下是红色应急灯")],
    [(20.2, 14.9), (30.5, 11.0), (43.0, 11.0)], [], weather=dict(dust=.45, grime=.85, fade=.15), look=dict(target=.17, sat=.95), py=PY)


def cam_still(n, src, label):
    """Security camera picture made from a preview of the room itself: grey, dark, coarse, with scan lines."""
    from PIL import Image, ImageDraw, ImageEnhance, ImageFont
    f, p = I.PRINTS / f"ml_still{n}.jpg", I.PRINTS.parent.parent / "pv" / f"{src}.png"
    if not f.exists():
        if not p.exists():
            return "ml_cam1"
        im = Image.open(p).convert("L")
        w, h = im.size
        im = im.crop((int(w * .12), 0, int(w * .12) + int(h * 4 / 3), h)).resize((300, 225)).resize((800, 600), Image.BICUBIC)
        im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.7)).enhance(1.25).convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")
        for y in range(0, 600, 6):
            d.line([0, y, 800, y], fill=(0, 6, 4, 120), width=2)
        d.rectangle([0, 380 + 30 * n % 180, 800, 392 + 30 * n % 180], fill=(210, 230, 220, 60))
        d.text((24, 18), f"{label}   09-29  19:0{n}", font=ImageFont.truetype("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf", 34), fill=(230, 240, 230, 255))
        im.save(f, quality=88)
    return f"ml_still{n}"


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
    stills = {f"still{n}": cam_still(n, *v) for n, v in enumerate((("m_atriumw4", "CAM 02"), ("m_ring2_2", "CAM 05"), ("m_ring3_7", "CAM 09"), ("m_atriume1", "CAM 03"), ("m_dock3", "CAM 07")), 1)}
    for i in range(6):
        c, r = i % 3, i // 3
        monitor(E @ T((-1.38 + c * 1.38, -.36, .95 + (1 - r) * .62)) @ S(1.28), ("still1", "still2", "tv_static", "still3", "still4", "still5")[i], 7) if i == 2 else monitor(E @ T((-1.38 + c * 1.38, -.36, .95 + (1 - r) * .62)) @ S(1.28), stills[("still1", "still2", "", "still3", "still4", "still5")[i]], 7)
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
    [((5.5, 2.7, 5.7), (-1.2, .8, -1.2), 26), ((-5.6, 2.7, 3.0), (1.0, .8, -1.8), 24), ((-1.4, 3.1, -5.8), (3.6, .6, 1.4), 25), ((5.6, 2.3, -4.6), (-3.4, .8, -1.8), 25)],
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
    gondola(at(-1.7, .2, 0, 0), 2.6, 1.45, 4, full=.5, stock=themed("drug")), gondola(at(1.35, -.1, 0, 90) @ RX(0), 2.4, 1.45, 4, full=.6, stock=themed("drug")), gondola(at(-1.7, 1.75, .04, 6) @ RX(-13), 2.4, 1.45, 4, full=.3, stock=themed("drug"))
    for s, z, w in (("E", -1.4, 2.4), ("E", 1.2, 2.4), ("W", -.6, 2.6)):
        shelf(W(s, z), w, .38, 1.9, 6, full=.65, stock=themed("drug"))
    for k in range(46):
        P = at(rnd.gauss(-1.0, .9), rnd.gauss(2.6, .35), .03, rnd.uniform(0, 360)) @ RX(90)
        cylinder(P, rnd.uniform(.014, .03), rnd.uniform(.05, .13), MATS[f"vial{rnd.randrange(5)}"], n=10)
    for x, z, sx, sz, n in ((-1.7, .95, 1.1, .16, 34), (.3, -.1, .30, .9, 40), (2.3, .3, .28, 1.0, 44), (-3.3, -.6, .3, 1.0, 30), (3.5, -.3, .22, 1.3, 40), (-1.4, 2.7, 1.3, .3, 60), (-.4, -1.5, 1.6, .2, 24)):
        for k in range(n):
            c = at(rnd.gauss(x, sx), rnd.gauss(z, sz), 0, rnd.uniform(0, 360))
            q = rnd.random()
            if q < .42:
                m = rnd.choice(("mcB", "mcA", "mteal", "mpink"))
                c = c @ T((0, 0, .029)) @ RX(rnd.choice((0, 90, -90))) @ T((0, 0, -.029))
                box(c, (-.045, -.06, 0), (.045, .06, .058), MATS["mwhite"], .002), box(c, (-.046, -.061, .034), (.046, .061, .059), MATS[m], .002)
            elif q < .72:
                c = c @ T((0, 0, .03)) @ RX(90)
                cylinder(c, .029, .11, MATS[rnd.choice(("vial0", "vial2", "mwhite"))], n=12), cylinder(c @ T((0, 0, .02)), .0298, .06, MATS["paper"], n=12), cylinder(c @ T((0, 0, .11)), .017, .03, MATS["mblack"], n=10)
            elif q < .88:
                c = c @ T((0, 0, .043)) @ RX(90 if k % 2 else 0) @ T((0, 0, -.043 if not k % 2 else -.03))
                cylinder(c, .043, .064, MATS["mwhite"], n=16), cylinder(c @ T((0, 0, .064)), .045, .018, MATS[rnd.choice(("mcB", "mgold"))], n=16)
            else:
                [cylinder(c @ T((rnd.gauss(0, .06), rnd.gauss(0, .06), .001)), .006, .004, MATS["mwhite"], n=8) for _ in range(9)]
    for x, z, a in ((.7, 1.9, 20), (2.4, -2.2, 100), (-3.0, .3, 60)):
        put("cardboard_box_01", (x, z, 0, a), s=.9)
    A.glass_bits(-.6, 2.5, 160, .6), A.glass_bits(2.3, .4, 90, .4), flat(-.5, 2.5, .004, 1.3, .9, "puddle"), A.garment(.8, .9, "linen")
    for x, n in ((-3.2, "ml_blood"), (3.6, "ml_teddy")):
        sheet(W("S", x, 1.8), n, .7)
    for s_, q, t_ in (("E", -1.4, "COUGH & COLD"), ("E", 1.2, "BATH & BABY"), ("W", -.6, "FIRST AID")):
        box(W(s_, q, 2.05), (-.8, -.06, 0), (.8, 0, .28), MATS["mteal"], .01), letters(W(s_, q, 2.19) @ T((0, -.065, 0)), t_, .15, "mwhite", "bold", .003)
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


def pegtools(P, items):
    """Tools hung on a board; "out" and "out2" are chalk outlines of tools that were taken."""
    for x, z, k in items:
        c = P @ T((x, 0, z))
        if k == "saw":
            mesh("saw", [(-.28, -.012, 0), (.20, -.012, -.05), (.20, -.012, .08), (-.28, -.012, .03)], [(0, 1, 2, 3)], c, MATS["steel"]), box(c, (.18, -.03, -.06), (.31, -.005, .09), MATS["mahogany"], .02)
        elif k == "ham":
            box(c, (-.012, -.03, -.16), (.012, -.008, .12), MATS["mahogany"], .006), box(c, (-.07, -.04, .10), (.06, -.004, .14), MATS["iron"], .008)
        elif k == "axe":
            box(c, (-.015, -.035, -.40), (.015, -.008, .35), MATS["mahogany"], .006), mesh("axe", [(-.02, -.03, .22), (-.18, -.03, .16), (-.18, -.03, .38), (-.02, -.03, .33)], [(0, 1, 2, 3)], c, MATS["steel"])
        elif k == "sho":
            box(c, (-.014, -.035, -.45), (.014, -.010, .42), MATS["mahogany"], .006), box(c, (-.09, -.03, -.70), (.09, -.018, -.42), MATS["ironplate"], .03)
        elif k == "wre":
            box(c, (-.012, -.022, -.14), (.012, -.008, .12), MATS["chrome"], .004), lathe(c @ T((0, -.022, .14)) @ RX(-90), [(.014, 0), (.032, 0), (.032, .012), (.014, .012)], MATS["chrome"], 14)
        else:                                                                    # chalk outlines: taken
            q = .35 if k == "out" else .14
            tube([c @ Vector(v) for v in ((-.02, -.006, -q), (.02, -.006, -q), (.02, -.006, q * .6), (.02, -.006, q), (-.17 if k == "out" else -.03, -.006, q * 1.05), (-.17 if k == "out" else -.03, -.006, q * .45), (-.02, -.006, q * .6), (-.02, -.006, -q))], .005, MATS["mwhite"])


def room_tool():
    H = 3.2
    W = shell(-4.9, -4, 4.9, 4, H, "mbrick", "mbrick", 1.2, "hallfloor", {"S": [(-1.45, 1.2, 2.2, d_steel, "ml_staff", "rustgreen")]}, ceil="lath")
    for x in (-3.6, -1.2, 1.2, 3.6):
        box(Matrix(), (x - .09, -4, H - .24), (x + .09, 4, H), MATS["bench"], .01)
    letters(W("N", 0, 2.72), "PIKE & SONS", .42, "mgold", "slab", .02)
    # pegboard wall of tools with chalk outlines where the axes were
    box(W("N", 0, .95), (-2.6, -.03, 0), (2.6, 0, 1.55), MATS["mply"])
    pegtools(W("N", 0, .95) @ T((0, -.035, 0)), ((-2.3, .75, "saw"), (-1.55, .75, "saw"), (-2.2, .35, "ham"), (-1.85, .35, "ham"), (-1.5, .35, "ham"), (-1.1, .9, "axe"), (-.75, .9, "out"), (-.4, .9, "out"), (0, .75, "sho"), (.45, .75, "sho"), (.85, .95, "wre"), (1.1, .95, "wre"), (1.35, .95, "wre"), (.85, .4, "wre"), (1.1, .4, "out2"), (1.35, .4, "wre")))
    spot((-.3, 2.9, -2.2), (-.4, 1.6, -4), 190, (1, .84, .60), .06, 95)
    for x in (-4.3, -4.1, -3.9, -3.75):
        cylinder(W("N", x, 0) @ T((0, -.12, 0)) @ RX(-3), .03, 2.6, MATS["copper" if x < -4 else "ironplate"], n=12)
    for k in range(5):                                                           # rope on hooks from the beams, buckets in stacks, a barrel of handles
        for q in range(4):
            tube([V3(-2.9 + k * .42, 2.62 - .16 * math.cos(a * .5236), .9 + .012 * q) + Vector((.13 * math.sin(a * .5236), 0, 0)) for a in range(13)], .014, MATS[("linen", "yellowline", "linen", "mcA", "linen")[k]])
        tube([V3(-2.9 + k * .42, 2.75, .92), V3(-2.9 + k * .42, 3.2, .92)], .006, MATS["steel"])
    for x, z, n in ((-1.5, 1.9, 5), (-1.1, 2.15, 3)):
        for q in range(n):
            lathe(at(x, z, .05 * q), [(.12, 0), (.16, .27), (.17, .27), (.155, .275), (.11, .01), (0, .01)], MATS["mfoil"], 22)
    put("Barrel_01", (1.6, 2.9), s=.8), [cylinder(at(1.6 + .05 * math.cos(k), 2.9 + .05 * math.sin(k), .4) @ RX(7 * math.cos(k * 2)) @ RY(7 * math.sin(k * 3)), .014, 1.2, MATS["mply"], n=8) for k in range(8)]
    for i, x in enumerate((2.0, 2.35)):
        tube([W("N", x, 1.2) @ Vector(p) for p in ((0, -.034, 0), (0, -.034, .7), (.14, -.034, .78), (.14, -.034, .95), (-.06, -.034, .95), (-.06, -.034, .78), (0, -.034, .7))], .004, MATS["mwhite"])
    counter(at(.2, -2.7), 3.6, .65, .95, "bench", "mahogany"), put("bench_vice_01", at(-1.2, -2.75, .95, 10)), put("metal_toolbox", at(.4, -2.6, .95, 12)), put("CashRegister_01", at(1.5, -2.7, .95, 6), s=.8), desk_lamp(-.5, -2.55, .95, 10, 44), put("drill_press_01", (3.9, -3.3, 0, -30)), put("metal_tool_chest", (2.7, -3.55)), put("tool_cart", (3.9, -1.9, 0, -90))
    # stock aisles
    for x, a in ((-2.6, 90), (2.9, 90)):
        gondola(at(x, .5, 0, a), 3.0, 1.7, 4, "ironplate", .85, stock=themed("tool"))
    gondola(at(.5, .7, 0, 90), 2.4, 1.7, 4, "ironplate", .6, stock=themed("tool"))
    for z in (-1.8, .2, 2.2):
        shelf(W("W", z), 1.9, .45, 2.3, 5, "bench", .9, stock=themed("tool"))
    for z in (.4, 2.4):
        shelf(W("E", z), 1.9, .45, 2.3, 5, "bench", .75, stock=themed("tool"))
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
    [((4.5, 2.6, -.6), (-1.6, .7, .3), 21), ((-4.3, 2.2, -3.4), (1.4, .7, .6), 23), ((-1.5, 1.35, 3.5), (.8, 1.1, -3.4), 25), ((-4.45, 2.75, 3.5), (-2.9, .5, .4), 22), ((4.5, 2.75, 3.5), (2.4, .5, .5), 22)],
    [[-4.75, -3.85, 4.75, 3.85]], [("m_atriumw", -1.45, 4, 180, 1.2)],
    [(3.4, -3.7, 1.4, "保险丝板下的抽屉"), (.4, -2.6, 1.0, "柜台工具箱旁"), (-4.6, .2, 1.0, "西墙货架"), (2.7, -3.5, .95, "红色工具柜上")],
    [(3.4, -4, "保险丝板，工业保险丝在这里"), (2.2, -4, "工具墙上画着轮廓，斧子被拿走了"), (-3.7, 3.0, "锯好的木板：店主替避难所钉门窗"), (0, -4, "派克父子五金，店招"), (1.6, -.9, "倒在货架间的工人")],
    [(-1.0, -1.2)], [], look=dict(target=.22, warm=1.25), off=(24.0, -9.0), py=PY)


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
        shelf(W("N", x), 1.8, .42, 2.05, 4, "mwhite", .92, stock=themed("toy"))
    for s, z in (("W", -1.6), ("W", .4), ("E", .6)):
        shelf(W(s, z), 1.8, .42, 2.05, 4, "mwhite", .8, stock=themed("toy"))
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
    gondola(at(2.7, .7, 0, 0), 2.4, 1.3, 3, "mwhite", .75, stock=themed("toy")), put("football", (1.2, 1.7)), put("rubber_duck_toy", (.7, 1.2, 0, 40)), put("garden_gnome", (4.7, 2.9, 0, -120))
    for i in range(4):
        A.picture(W("S", -1.6 - i * .42, 1.05 + .12 * (i % 2)), f"kid{i}", .30, rnd.uniform(-5, 5))
    A.mark(W("S", -4.0, 1.1), "tally", .8), cot(at(-4.5, 2.5, 0, 90), blanket="clothB"), bear(-3.7, 2.9, 40, .25), A.shoe(-3.5, 2.3, s=.62, mat="mcA"), A.garment(-3.0, 2.8, "clothB", s=.7), band(-3.3, 2.5, "B")
    for k in range(12):                                                           # fallen stock
        c = at(rnd.uniform(-4.3, 4.6), rnd.choice((-2.5, -2.3)) + rnd.uniform(-.1, .5), .02, rnd.uniform(0, 360))
        themed("toy")(c, .4, .3, .34, 1)
    for x, z, r, m in ((-1.2, 2.6, .16, "mcA"), (1.8, -.9, .13, "mcE"), (.2, .4, .11, "mteal")):
        lathe(at(x, z), [(r * math.sin(q), r - r * math.cos(q)) for q in (i * math.pi / 12 for i in range(13))], MATS[m], 24)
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
    table(at(-.1, -.1, 0, 0), 1.5, .8, .72, cloth="mcB"), sheet(at(.95, -.55, 1.0, -20), "ml_book", .6), box(at(.95, -.55, 1.0, -20), (-.31, .004, -.44), (.31, .022, .44), MATS["mcard"], .004), post(.95, -.53, 1.0)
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


# ================================================================= second floor (height 0 = the gallery floor)
def food_stall(F, w, sign, menu, smat, col, lit=True):
    """Counter with a hood, menu board and back kitchen, set into a wall frame at its left end."""
    box(F, (0, -1.5, 0), (w, -.95, 1.02), MATS["mteal" if smat == "ntube_y" else "mcA"], .01), box(F, (-.03, -1.58, 1.02), (w + .03, -.90, 1.07), MATS["stainless"], .008)
    for i in range(int(w / .3)):
        box(F, (.02 + i * .3, -1.51, .12), (.27 + i * .3, -1.495, .9), MATS["mfloorw"])
    box(F, (-.05, -1.55, 2.45), (w + .05, -.6, 2.95), MATS["mblack"], .02), sheet(F @ T((w * .5, -1.55, 2.70)), menu, min(w * .62, 1.7), emit=.9 if lit else 0), box(F, (0, -.012, 0), (w, 0, 2.95), MATS["stainless"])
    neon(F @ T((w / 2, -1.0, 3.22)), sign, .34, smat, col, 34 if lit else 0) if lit else letters(F @ T((w / 2, -1.0, 3.22)), sign, .34, "mwhite", "round", .01)
    box(F, (.1, -.62, 0), (w - .1, 0, .9), MATS["stainless"], .01), box(F, (.4, -.55, 2.0), (w - .4, 0, 2.4), MATS["stainless"], .02)
    for k in range(int(w / .6)):
        put(rnd.choice(("pot_enamel_01", "plastic_container", "vintage_microwave")), F @ T((.45 + k * .6, -.3, .9)) @ RZ(rnd.uniform(-20, 20)), s=.8)
    box(F, (w * .25, -1.52, 1.07), (w * .75, -1.50, 1.45), MATS["glassm"]), put("CashRegister_01", F @ T((w - .4, -1.25, 1.07)), s=.8)
    if lit:
        lamp("AREA", F @ Vector((w / 2, -.8, 2.4)), 46, (1, .80, .55), w * .7, aim=F @ Vector((w / 2, -1.2, 0)))


def meal(x, z, y=.75, n=2):
    """Tray with a dinner nobody finished."""
    for k in range(n):
        a = rnd.uniform(0, 6.28)
        px, pz = x + .26 * math.cos(a + k * 2.6), z + .26 * math.sin(a + k * 2.6)
        M = at(px, pz, y, rnd.uniform(0, 360))
        box(M, (-.19, -.14, 0), (.19, .14, .012), MATS[rnd.choice(("mcA", "mcE", "mteal"))], .006), cylinder(M @ T((-.05, .02, .012)), .085, .012, MATS["porcelain"], .10, 20), cylinder(M @ T((-.05, .02, .022)), .06, .012, MATS[rnd.choice(("g7", "g3", "g2"))], .045, 14), cylinder(M @ T((.12, .05, .012)), .032, .10, MATS[rnd.choice(("mcA", "mwhite"))], .04, 14)


def round_table(x, z, rot=0, fallen=(), y=0.0):
    M = at(x, z, y)
    cylinder(M @ T((0, 0, .71)), .46, .035, MATS["formica"], n=32), cylinder(M, .035, .71, MATS["chrome"], n=14), cylinder(M, .26, .025, MATS["iron"], n=24)
    for k in range(4):
        a = math.radians(rot + 90 * k)
        cx, cz = x + .72 * math.sin(a), z + .72 * math.cos(a)
        if k in fallen:
            A.drop("SchoolChair_01", cx + .15, cz, rnd.uniform(0, 360), (92, 0), y=y)
        else:
            put("SchoolChair_01", (cx, cz, y, rot + 90 * k + 180 + rnd.uniform(-14, 14)))


def room_food():
    H = 3.9
    W = shell(-6, -5.25, 6, 5.25, H, "mfloorw", "mcream", 1.1, "mchk", {"S": [(3.05, 1.2, 2.2, d_steel, "ml_staff"), (-2.3, 1.2, 2.1, K.door_swing, "stainless")]}, band="mteal", ceil="mblack")
    N = W("N", -5.8)
    food_stall(N @ T((0, 0, 0)), 3.6, "BIG LOU'S GRILL", "ml_menu", "ntube_y", (1, .6, .15)), food_stall(N @ T((4.0, 0, 0)), 3.4, "LUCKY WOK", "ml_menu2", "ntube_p", (1, .15, .35), False), food_stall(N @ T((7.8, 0, 0)), 3.7, "SODA TERRACE", "ml_menu", "ntube_t", (.1, .9, .85))
    for x in (-1.9, 1.95):
        scol(x, -.6, H, .22)
    for i in range(5):                                                            # hanging lattice with lamps
        box(Matrix(), (-6, 3.6 - i * 1.6 - .04, H - .55), (6, 3.6 - i * 1.6 + .04, H - .40), MATS["bench"])
    # supper time: soup for the whole hall, then nobody
    for x, z, r, f in ((-4.2, -1.9, 10, ()), (-4.1, .7, 40, (1,)), (.0, -2.0, 25, ()), (.1, .5, 60, (0, 2)), (4.1, -1.7, 15, (3,)), (4.2, .6, 50, ()), (-.4, 3.0, 0, (1,))):
        round_table(x, z, r, f), meal(x, z)
    table(at(-5.35, 3.0, 0, 90), 2.0, .7), put("pot_enamel_01", at(-5.35, 2.5, .73), s=1.7), put("pot_enamel_01", at(-5.35, 3.2, .73), s=1.7), sheet(at(-5.94, 3.0, 1.7, 90), "ml_safe", .7)
    for k in range(9):
        cylinder(at(-5.4 + .13 * (k % 3), 3.7 + .12 * (k // 3), .73), .05, .055, MATS["mwhite"], .065, 14)
    A.corpse("slump_man", 4.25, 1.32, 175, y=.02, pool=.7), A.corpse("prone_woman", 1.9, 2.4, 60, pool=1.1), A.trace(.8, 3.9, "drag1", 1.0, 60), A.trace(3.0, 4.4, "steps", .7, 0), put("metal_trash_can", (5.6, 3.4), only="metal_trash_can_rust"), put("potted_plant_02", (5.5, 4.8), s=.8), put("vintage_suitcase", (-3.2, 3.9, 0, 40), only="suitcase_01")
    A.mark(W("E", 2.0, 1.7), "w_water", 1.5, -2), sheet(W("E", -1.6, 1.7), "ml_fall", .8), put("wheelchair_01", (5.2, 2.0, 0, -70)), band(.2, 2.8, "W", .75), band(3.9, .8, "Y", .75)
    for x, z, k in ((-4.2, -.6, 1), (0, 1.5, 0), (4.1, -.4, 1), (-.2, 3.3, 1)):
        I.ceiling_lamp(at(x, z, H - .4), 1.0, bool(k), 34)
    lamp("AREA", V3(3.05, 1.7, 5.1), 20, MOON, .9, aim=V3(2.6, .3, 0))


reg("m_food", "美食广场", room_food,
    [((5.5, 2.9, 4.7), (-1.4, .7, -1.2), 24), ((-5.5, 1.5, 4.7), (1.6, .9, -1.4), 24), ((-5.5, 2.8, -3.0), (2.6, .5, 2.0), 23), ((.9, 1.2, 4.9), (.6, 1.6, -4.0), 26)],
    [[-5.85, -3.6, 5.85, 5.1]], [("m_ring2", 3.05, 5.25, 180, 1.2), ("m_cook", -2.3, 5.25, 180, 1.2)],
    [(-5.35, 3.2, .8, "汤锅旁的长桌"), (.0, -2.0, .76, "中间餐桌的托盘边"), (-.9, -4.0, 1.1, "幸运锅柜台"), (4.3, .6, .76, "趴着的人面前")],
    [(-4.2, -1.9, "吃了一半的晚饭：每人一份汤，水是从自来水龙头接的"), (6, 2.0, "墙上的字：是水"), (-5.35, 2.6, "两大锅汤，下午六点开饭"), (4.2, 1.0, "趴在桌上的人，像睡着了"), (-3.9, -5.0, "大卢烤肉还亮着灯")],
    [(-2.2, 2.4), (2.6, -.6), (-2.0, -2.8)], [], level=2, look=dict(target=.19, warm=1.2), off=(-1.0, -10.25), py=PY)


def room_cook():
    H = 2.9
    W = shell(-3.4, -4.9, 3.4, 4.9, H, "tilesq", "tilesq", 1.2, "tiledirty", {"E": [(0, 1.1, 2.1, d_steel, "ml_staff")], "N": [(.1, 1.2, 2.1, K.door_swing, "stainless")]}, missing=.08)
    # cooking line along the west wall
    F = W("W", 4.4)
    for i, w in enumerate((1.3, 1.3, 1.1, 1.3)):
        G = F @ T((.1 + sum((1.35, 1.35, 1.15)[:i]) + w / 2, 0, 0))
        box(G, (-w / 2, -.78, .12), (w / 2, 0, .92), MATS["stainless"], .01), box(G, (-w / 2 + .06, -.80, .22), (w / 2 - .06, -.78, .74), MATS["ironplate"], .01), tube([G @ Vector((-w / 2 + .1, -.83, .78)), G @ Vector((w / 2 - .1, -.83, .78))], .012, MATS["chrome"])
        for x in (-.3, .3):
            for y in (-.55, -.22):
                lathe(G @ T((x, y, .92)), [(.05, 0), (.13, .0), (.13, .02), (.05, .02)], MATS["iron"], 16)
        if i != 2:
            put("pot_enamel_01", G @ T((-.3, -.3, .94)) @ RZ(30 * i), s=1.4)
    box(F, (0, -.95, 1.95), (5.3, 0, 2.5), MATS["stainless"], .03), spot((-2.6, 1.95, 2.2), (-2.6, .8, 2.2), 60, (1, .85, .6), .1, 120), spot((-2.6, 1.95, 4.0), (-2.6, .8, 4.0), 60, (1, .85, .6), .1, 120)
    # island with the rack of pans, a meal being plated
    box(at(.35, 1.9), (-.5, -1.5, .85), (.5, 1.5, .90), MATS["stainless"], .008), box(at(.35, 1.9), (-.46, -1.46, .25), (.46, 1.46, .28), MATS["stainless"])
    for x in (-.45, .45):
        for y in (-1.4, 0, 1.4):
            cylinder(at(.35 + x, 1.9 + y), .02, .86, MATS["chrome"], n=10)
    tube([V3(.35, 2.15, .6), V3(.35, 2.15, 3.2)], .015, MATS["chrome"])
    for k in range(6):
        P = at(.35, .75 + k * .45, 1.95 - .05 * (k % 2)) @ RX(90)
        cylinder(P, .11 + .02 * (k % 3), .05, MATS["iron" if k % 2 else "stainless"], n=22), tube([P @ Vector((0, .1, .02)), P @ Vector((0, .28, .02))], .008, MATS["iron"])
    for k in range(5):
        meal(.35, .8 + k * .5, .90, 1)
    # the walk-in freezer in the north-east corner: insulated walls, steel door ajar is live; frost inside
    X0, X1, Z0, Z1 = .9, 3.3, -4.8, -1.35
    box(Matrix(), (X0 - .12, -Z1, 0), (X0, -Z0, H), MATS["stainless"])
    for x0, x1 in ((X0 - .12, 1.45), (2.65, X1 + .1)):
        box(Matrix(), (x0, -Z1 - .12, 0), (x1, -Z1, H), MATS["stainless"])
    box(Matrix(), (1.45, -Z1 - .12, 2.1), (2.65, -Z1, H), MATS["stainless"]), box(Matrix(), (X0, -Z1, 0), (X1 + .1, -Z0 + .1, .012), MATS["mfrost"]), box(Matrix(), (X0, -Z0 - .02, 0), (X1 + .1, -Z0, H), MATS["mfrost"]), box(Matrix(), (X1 - .02, -Z1, 0), (X1, -Z0, H), MATS["mfrost"]), box(Matrix(), (X0, -Z1, 0), (X0 + .02, -Z0, H), MATS["mfrost"])
    for z in (-4.35,):
        shelf(at(2.1, -4.75, 0, 0), 2.2, .45, 2.0, 4, "chrome", .7, size=(.16, .34), back=False)
    for k, x in enumerate((2.35, 2.75, 3.0)):                                       # hanging sides of beef in cloth
        M = at(x, -4.05 + .42 * k, .75)
        lathe(M, [(0, 0), (.12, .05), (.17, .35), (.13, .8), (.16, 1.05), (.05, 1.35), (0, 1.4)], MATS["linen"], 14), tube([M @ Vector((0, 0, 1.38)), M @ Vector((0, 0, 1.95))], .008, MATS["steel"])
    tube([V3(1.0, 2.68, -3.45), V3(3.3, 2.68, -3.45)], .03, MATS["steel"]), A.corpse("sit_man", 2.95, -2.3, -90), lamp("AREA", V3(2.1, 2.75, -2.9), 60, (.55, .82, 1), 1.0, aim=V3(2.1, 0, -2.7)), box(at(2.1, -2.2, 2.78), (-.5, -.08, 0), (.5, .08, .05), MATS["mlampw"])
    P = at(3.02, Z1 + .12, 1.35, 0)                                              # thermostat with three settings beside the freezer door
    box(P, (-.16, -.08, -.20), (.16, 0, .20), MATS["mwhite"], .01), lathe(P @ T((0, -.08, .05)) @ RX(90), [(0, 0), (.07, 0), (.06, .03), (0, .035)], MATS["mblack"], 20)
    for i, m in enumerate(("redglow", "bulb", "cyanled")):
        cylinder(P @ T((-.09 + .09 * i, -.08, -.10)) @ RX(90), .012, .01, MATS[m], n=10)
    # dish side, sink; the shift ended with the lights on
    G = W("E", 3.2)
    box(G, (-1.4, -.62, .80), (1.4, 0, .88), MATS["stainless"], .01), box(G, (-1.35, -.58, .45), (.1, -.05, .82), MATS["stainless"], .02)
    for x in (-1.3, 1.3):
        cylinder(G @ T((x, -.5, 0)), .02, .82, MATS["chrome"], n=10)
    tube([G @ Vector(p) for p in ((-.6, -.05, .88), (-.6, -.05, 1.25), (-.6, -.32, 1.25), (-.6, -.32, 1.15))], .014, MATS["chrome"])
    for k in range(7):
        cylinder(G @ T((.55, -.3, .88 + k * .02)), .13, .016, MATS["porcelain"], .14, 22)
    shelf(W("S", -.4), 2.6, .4, 2.0, 4, "chrome", .6, size=(.12, .3), back=False), put("trashbag", (2.9, 4.4)), put("trashbag", (2.4, 4.5, 0, 60)), put("plastic_crate_01", (-1.6, -4.4, 0, 6)), put("plastic_crate_02", (-1.6, -4.4, .32, -8)), put("cardboard_box_01", (-2.5, -4.3, 0, 10)), put("WetFloorSign_01", (-.6, -1.0, 0, 30)), flat(-.4, -.4, .004, 2.0, 1.4, "puddle"), A.trace(1.6, -.2, "drag0", .9, 0), A.corpse("prone_worker", -1.2, .2, 30, pool=1.0), sheet(W("N", -1.8, 1.6), "ml_staff", .6)
    tubes([(-1.0, -3.2, H, .8, 90), (.6, 4.0, H, .15)]), glow((.0, 2.3, 3.2), 24, WARM, .2)


reg("m_cook", "后厨冷库", room_cook,
    [((2.9, 2.5, 4.5), (-.8, .7, .2), 22), ((-3.0, 2.4, -4.4), (1.2, .7, .8), 22), ((1.75, 1.75, .5), (2.2, .9, -3.4), 25), ((1.15, 2.45, -4.55), (2.55, .5, -1.9), 18)],
    [[-3.25, -4.75, .75, 4.75], [.75, -1.2, 3.25, 4.75], [1.02, -4.65, 3.2, -1.2]], [("m_ring2", 3.4, 0, -90), ("m_food", .1, -4.9, 0, 1.2)],
    [(2.75, -2.1, .35, "冻僵的值班经理手里"), (.35, 1.6, .92, "备餐台上"), (3.0, 2.6, .9, "水槽边"), (-2.5, -4.3, .45, "纸箱上")],
    [(3.0, -1.2, "冷库温控器：快速化霜、慢速化霜、制冷"), (2.95, -2.3, "冷库里冻僵的值班经理，手里攥着东西"), (.35, 1.9, "装到一半的盘子，一字排开"), (-2.8, 2.4, "灶上的锅，水烧干了"), (3.4, 3.2, "水龙头，滴着发黄的水")],
    [(-1.4, 2.8), (1.6, -3.9), (2.6, -3.0), (2.2, -4.2)], ["冷库门 (2.05,-1.29) 宽1.2 高2.1，温控打开前是关着的", "通回廊的门 (3.4,0) 从这边打开"], level=2, look=dict(target=.18, sat=.95, warm=.9), off=(-3.4, 0), py=PY)


def room_dress():
    H = 3.5
    W = shell(-7, -4, 7, 4, H, "mcream", "mcream", 1.0, "mparq", {"S": [(0, 1.2, 2.2, d_glass)]}, band="mgold", ceil="mcream", base="mahogany")
    for x in (-3.3, 3.3):
        scol(x, -.4, H, .22)
    neon(W("N", 0, 2.75), "Rosalind", .75, "ntube_p", (1, .12, .4), 70, font="ital")
    # the crowd: dummies pulled together facing the door, as if they were the ones waiting
    r = __import__("random").Random(3)
    tops, k = ("mcA", "mcB", "mcC", "mcD", "mcE", "mcF"), 0
    for x, z in ((-1.7, -2.6), (-.9, -3.0), (0, -2.5), (.9, -3.0), (1.75, -2.5), (-1.3, -1.7), (1.35, -1.6), (-5.6, -2.9), (-4.6, -3.2), (5.2, -3.2), (6.1, -2.5), (-6.2, 1.6), (6.2, 1.5), (4.6, 2.9), (-4.9, 3.1), (-2.2, 3.2)):
        k += 1
        mannequin(x, z, math.degrees(math.atan2(0 - x, 3.4 - z)) + r.uniform(-12, 12), r.choice(("stand", "stand", "reach", "wave")), r.choice(tops), r.choice(tops), bare=k % 7 == 0, headless=k % 6 == 0)
    lying_mannequin(-.4, .6, 70, top="mcC", low="mcF"), lying_mannequin(2.6, 1.4, 130, top="mcA", low="mcA")
    for k in range(4):                                                            # hands swept into a box
        cylinder(at(3.4 + .1 * k, 3.4 - .06 * k, .32 + .02 * k, 50 * k) @ RX(70), .035, .42, MATS["mplas"], .022, 12)
    put("cardboard_box_01", (3.5, 3.4, 0, 12))
    for x, z, a in ((-5.4, -.6, 90), (-4.2, -.8, 90), (-3.0, 1.6, 0), (3.2, .9, 0), (4.6, -.7, 90), (5.7, -.5, 90)):
        rack(at(x, z, 0, a), 1.6, n=18)
    # fitting rooms along the west wall: three curtains, one pair of feet
    F = W("W", 3.9)
    for i in range(4):
        box(F, (.2 + i * 1.05, -1.0, 0), (.25 + i * 1.05, 0, 2.2), MATS["mahogany"])
    tube([F @ Vector((.2, -1.0, 2.1)), F @ Vector((3.4, -1.0, 2.1))], .014, MATS["mgold"])
    for i, c in enumerate(((0, 1), (0, .42), (0, .95))):
        x0, x1 = .27 + i * 1.05, 1.22 + i * 1.05
        I.curtain(F @ T(((x0 + x1) / 2 - (1 - c[1]) * .47, -1.0, 0)), .95 * c[1], .22, 2.08, "velvetred", 5, .03), box(F, (x0, -.015, .3), (x1, 0, 1.9), MATS["mirror"])
    for q in (-.09, .10):
        A.shoe(-6.25, 3.32 + q, 90, "mcA")
    # triple mirror, tills, a nest under the rails
    for a, x in ((-28, -.72), (0, 0), (28, .72)):
        M = at(6.6, -.0 - x * .9, 0, -90 + a)
        box(M, (-.36, -.03, .1), (.36, 0, 2.0), MATS["mirror"]), box(M, (-.39, 0, .06), (.39, .03, 2.05), MATS["mgold"], .01)
    counter(at(-1.9, .9, 0, 0), 1.7, .55, 1.0, "mahogany"), put("CashRegister_01", at(-1.5, .9, 1.0), s=.8), papers(-2.2, .9, 1.005, 3, .08), A.garment(4.4, 1.9, "clothB", s=1.3), A.garment(5.1, 2.0, "clothA", s=1.2), put("vintage_flashlight", (4.8, 1.6, 0, 40)), put("plastic_thermos", (5.5, 2.2)), band(4.7, 2.3, "W"), band(-.7, 2.6, "B"), A.trace(.3, 2.3, "drag0", 1.0, 5), A.mark(W("E", 2.4, 1.6), "w_theyhear", 1.7, 2), A.corpse("prone_woman", 1.9, 3.1, 80, pool=.9)
    spot((.2, 3.3, .6), (0, 1.1, -2.6), 330, (1, .74, .46), .05, 58), spot((-4.6, 3.3, -1.0), (-5.2, 1.0, -3.2), 110, (1, .7, .42), .05, 50), spot((5.0, 3.3, 1.2), (5.6, .9, -2.6), 90, (.7, .85, 1), .05, 50), lamp("AREA", V3(0, 2.0, 3.8), 70, MOON, 1.6, aim=V3(0, .4, -1)), globe(at(-5.0, 1.9, 2.6), True, 26, .12), tube([V3(-5, 2.7, 1.9), V3(-5, H, 1.9)], .008, MATS["mgold"])


reg("m_dress", "服装店", room_dress,
    [((6.4, 2.7, 3.5), (-1.2, .8, -1.2), 24), ((-1.1, 1.0, 2.2), (.3, 1.25, -2.8), 26), ((-6.4, 2.6, -3.6), (-1.8, .6, 1.6), 23), ((1.9, 2.4, -3.6), (5.8, .7, 1.2), 23)],
    [[-6.85, -3.85, 6.85, 3.85]], [("m_ring2", 0, 4, 180, 1.2)],
    [(-1.6, .9, 1.02, "收银台上"), (4.8, 1.7, .05, "衣架底下的地铺"), (3.5, 3.4, .45, "装断手的纸箱里")],
    [(0, -2.6, "假人都被搬到一起，脸朝着门口"), (-6.3, 2.7, "试衣间，帘子下面有一双红鞋"), (7, 2.4, "墙上的字：它们听得见"), (4.8, 1.9, "衣架后的地铺，躲在这里的人靠假人打掩护"), (-.7, 2.6, "一条剪断的蓝腕带")],
    [(-3.9, -2.6), (3.6, -2.3)], ["收割者会打烂的两个假人：可用实时模型放在 (2.4,-.4) 和 (-2.3,-.6)"], level=2, look=dict(target=.18, warm=1.2), off=(18.45, -9.0), py=PY)


def records(M, w, d, h, full=.8, size=None):
    x, by = -w / 2, {}
    while x < w / 2 - .02:
        c = rnd.choice(("g0", "g1", "g2", "g4", "g5", "g6", "g7", "mcC", "mcF"))
        if rnd.random() < full:
            by.setdefault(c, []).append((x, -d * .4, 0, x + .010, d * .3, min(.30, h)))
        x += .016
    for c, b in by.items():
        boxes(M, b, c)


def bin_(M, w=1.5):
    """Browser bin with record sleeves leaning back."""
    box(M, (-w / 2, -.42, 0), (w / 2, .42, .62), MATS["mwalnut"], .01), box(M, (-w / 2 - .02, -.44, .62), (w / 2 + .02, .44, .80), MATS["bench"], .01), box(M, (-w / 2 + .03, -.40, .64), (w / 2 - .03, .40, .801), MATS["hole"])
    for c in range(int(w / .36)):
        x = -w / 2 + .20 + c * .36
        for k in range(11):
            box(M @ T((x + rnd.uniform(-.006, .006), -.32 + k * .06, .66)) @ RX(-16 + rnd.uniform(-5, 5)), (-.155, -.003, 0), (.155, .003, .31), MATS[rnd.choice(("g0", "g1", "g2", "g3", "g4", "g5", "g6", "g7", "mcF", "mcC"))])
        sheet(M @ T((x, -.36, .84)) @ RX(-16), f"ml_album{1 + c % 3}", .30)


def room_music():
    H = 3.3
    W = shell(-6, -3.3, 6, 3.3, H, "mblack", "mcD", 1.0, "mcarpetb", {"S": [(-1.0, 1.2, 2.2, d_glass)]}, band="mteal", ceil="mblack")
    neon(W("N", -2.6, 2.6), "SPINDLE", .62, "ntube_t", (.1, .9, .85), 34, font="black"), cylinder(W("N", 1.0, 2.35) @ RX(90), .62, .03, MATS["mebony"], n=48), cylinder(W("N", 1.0, 2.35) @ T((0, -.03, 0)) @ RX(90), .20, .012, MATS["mcA"], n=32)
    for k in range(5):
        tube([W("N", 1.0, 2.35) @ Vector(((.28 + k * .07) * math.cos(a * .2618), -.034, (.28 + k * .07) * math.sin(a * .2618))) for a in range(25)], .003, MATS["frame"])
    for x in (-3.9, -1.9, 2.4, 4.4):
        shelf(W("N", x), 1.9, .34, 1.95, 5, "mblack", .85, records)
    for x, z in ((-3.9, -.7), (-3.9, 1.1), (-.9, -.7), (2.3, -.7), (2.3, 1.1), (4.2, .2)):
        bin_(at(x, z, 0, 0 if x < 4 else 90))
    # listening post still playing to a pair of headphones on the floor
    P = W("W", -1.4)
    for i in range(3):
        G = P @ T((i * .9 - .3, 0, 0))
        box(G, (-.3, -.22, .9), (.3, 0, 1.5), MATS["mebony"], .02), box(G, (-.18, -.225, 1.22), (.18, -.22, 1.40), MATS["exitglow" if i == 1 else "mcB"]), sheet(G @ T((0, -.0, 1.85)), f"ml_album{i + 1}", .46)
        lathe(G @ T((0, -.26, 1.05)) @ RY(90) @ T((0, 0, -.09)), [(0, 0), (.045, 0), (.05, .02), (.05, .035), (0, .035)], MATS["mebony"], 16), lathe(G @ T((0, -.26, 1.05)) @ RY(90) @ T((0, 0, .06)), [(0, 0), (.05, 0), (.05, .02), (.045, .035), (0, .035)], MATS["mebony"], 16), tube([G @ Vector((.085 * math.cos(a * .4488), -.26, 1.05 + .11 * math.sin(a * .4488))) for a in range(8)], .008, MATS["mebony"])
    glow((-5.2, 1.3, -.9), 12, (.1, 1, .5), .1)
    # stage corner for the in-store concert: drum riser, amp, boombox, a barricade of speakers
    box(at(4.6, -2.2), (-1.2, -.9, 0), (1.2, .9, .22), MATS["bench"], .02)
    for x, z, h in ((3.9, -2.7, 1.2), (4.6, -2.75, .8), (5.4, -2.6, 1.4)):
        M = at(x, z, .22, rnd.uniform(-10, 10))
        box(M, (-.32, -.22, 0), (.32, .22, h), MATS["mebony"], .02)
        for q in range(int(h / .4)):
            lathe(M @ T((0, -.22, .22 + q * .4)) @ RX(90), [(.16, 0), (.17, .012), (.14, .006), (.05, -.02), (0, .0)], MATS["ironplate"], 22)
    put("boombox", at(4.6, -1.9, .22, 10)), wire([(4.6, .24, -1.9), (4.0, .02, -1.2), (3.2, .01, -1.6), (1.6, .01, -2.9)], .006), put("standing_chalkboard_01", (5.4, -1.0, 0, -50))
    counter(at(-4.6, 2.55, 0, 180), 2.0, .55, 1.02, "mblack", "stainless"), put("CashRegister_01", at(-5.1, 2.55, 1.02, 180), s=.8), put("cassette_player", at(-4.2, 2.55, 1.02, 170)), papers(-4.6, 2.5, 1.025, 3, .08)
    for i, x in enumerate((1.0, 1.9, 2.8, 3.7)):
        sheet(W("S", x, 1.85), f"ml_album{1 + i % 3}", .72, rnd.uniform(-3, 3))
    A.drop("Television_01", 1.0, 2.0, 30, (70, 0)), A.glass_bits(1.0, 1.7, 50, .3), A.corpse("sit_man", 5.5, 2.4, -60, pool=.6), A.corpse("prone_woman", -1.9, 2.0, 100, pool=1.0), A.trace(.2, .6, "drag1", .9, 80)
    for k in range(24):
        flat(rnd.gauss(.5, .7), rnd.gauss(1.0, .4), .004 + k * .0006, .31, .31, pr(f"ml_album{1 + k % 3}") if k % 2 else "g0", rnd.uniform(0, 360))
    spot((-1.8, 3.2, 2.0), (-.9, .7, -.6), 170, (1, .72, .45), .05, 65), spot((3.6, 3.2, .6), (4.6, .8, -2.4), 130, (.55, .5, 1), .05, 55), lamp("AREA", V3(-1.0, 1.9, 3.1), 26, MOON, .9, aim=V3(-.8, .4, 0)), I.ceiling_lamp(at(-4.6, 2.3, H), .7, True, 22)


reg("m_music", "音像店", room_music,
    [((5.4, 2.6, 2.8), (-1.2, .7, -.8), 23), ((-5.5, 1.3, -2.6), (1.4, .9, .8), 23), ((.4, 2.6, -2.8), (-3.6, .5, 1.7), 22)],
    [[-5.85, -3.15, 5.85, 3.15]], [("m_ring2", -1.0, 3.3, 180, 1.2)],
    [(-4.6, 2.55, 1.04, "柜台上"), (4.6, -1.9, .25, "小舞台上的收音机旁"), (2.3, .9, .82, "唱片格里")],
    [(-5.8, -.9, "试听机还在放歌，绿灯亮着"), (4.6, -2.4, "店内演出的小舞台，音箱被推去堵门又搬回来"), (1.0, 2.0, "摔碎的电视"), (2.4, 3.3, "本地乐队的唱片海报")],
    [(.6, .2)], [], level=2, look=dict(target=.18), off=(40.5, -8.3), py=PY)


def room_photo():
    H = 3.0
    W = shell(-4, -3.5, 4, 3.5, H, "mcB", "mcream", 1.0, "hallfloor", {"N": [(.45, 1.2, 2.2, d_glass)], "E": [(2.0, 1.1, 2.1, d_steel, None, "rustpaint")]}, band="mgold", missing=.05)
    # the set: painted backdrop, stool, soft lamps; behind it the mug-shot line used for wristband photographs
    n = 14
    v = [(x, y, z) for x in (-1.5, 1.5) for y, z in [(-.02, 2.6 - .2 * i) for i in range(11)] + [(-.05 - .08 * i * i * .25, .5 - .12 * i) for i in range(1, 5)] + [(-1.9, .006)]]
    m = len(v) // 2
    mesh("backdrop", v, [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], W("W", 1.4) @ T((0, -.10, 0)), MATS["mdusk2"], True), cylinder(W("W", 2.95, 2.62) @ T((0, -.1, 0)) @ RY(90), .04, 3.1, MATS["chrome"], n=14)
    put("metal_stool_02", (-2.6, 1.4)), bear(-2.5, 1.95, 60, .3)
    for x, z, a, e in ((-1.5, -.2, 150, 170), (-1.3, 2.9, 40, 0)):
        M = at(x, z, 0, a)
        for q in range(3):
            tube([M @ Vector((0, 0, .7)), M @ Vector((.42 * math.cos(q * 2.094), .42 * math.sin(q * 2.094), 0))], .01, MATS["mblack"])
        tube([M @ Vector((0, 0, .7)), M @ Vector((0, 0, 1.9))], .012, MATS["mblack"])
        U = M @ T((0, 0, 1.95)) @ RX(-70)
        cylinder(U @ T((0, 0, 0)), .05, .30, MATS["mwhite"], .46, 8), cylinder(U @ T((0, 0, .29)), .44, .01, MATS["mlampw" if e else "mwhite"], n=8)
    spot((-1.5, 1.95, -.05), (-2.7, .9, 1.4), 200, (1, .93, .82), .25, 85)
    C = at(-.1, 1.4)
    for q in range(3):
        tube([C @ Vector((0, 0, 1.0)), C @ Vector((.4 * math.cos(q * 2.094 + .5), .4 * math.sin(q * 2.094 + .5), 0))], .014, MATS["bench"])
    box(C, (-.16, -.13, 1.05), (.16, .13, 1.33), MATS["mahogany"], .015), cylinder(C @ T((-.15, 0, 1.19)) @ RY(-90), .06, .16, MATS["mblack"], .05, 24), I.curtain(C @ T((.18, 0, 0)) @ RZ(90), .32, .75, 1.38, "mblack", 3, .03)
    # wall of family portraits; Site 7's tally under it
    for i, (x, y, w) in enumerate(((-3.2, 1.9, .62), (-2.4, 1.75, .5), (-1.7, 2.0, .56), (-.95, 1.7, .44))):
        F = W("N", x, y)
        box(F, (-w / 2 - .05, -.04, -w * .633 - .05), (w / 2 + .05, 0, w * .633 + .05), MATS["mgold"], .012), sheet(F @ T((0, -.036, 0)), "ml_portrait", w)
    counter(at(2.7, -1.5, 0, -90), 2.2, .55, 1.0, "mahogany", glass=True), put("vintage_video_camera", at(2.7, -1.0, 1.01, -70)), put("CashRegister_01", at(2.7, -2.2, 1.01, -90), s=.8), put("clipboard", at(2.65, -1.55, 1.01, -80)), sheet(W("E", -1.4, 1.75), "ml_safe", .6), shelf(W("S", 2.7), 1.9, .36, 2.0, 5, "mahogany", .7, size=(.08, .16))
    table(at(.6, 2.95, 0, 180), 1.5, .65), papers(.6, 2.95, .735, 8, .2, ("photo0", "photo1", "photo2", "photo3")), crate(1.05, 2.95, 5, .73, .4, .28, .22, lid=False)
    for k in range(12):
        band(.2 + rnd.uniform(-.2, .3), 2.9 + rnd.uniform(-.2, .2), "WWYB"[k % 4], .74 + .004 * k)
    papers(.6, .3, .003, 9, .5, ("photo4", "photo5", "photo1", "photo3")), A.trace(2.6, 1.6, "drag1", .9, 90), A.mark(W("E", 3.0, 1.4), "handdrag", .7, 5), put("folding_wooden_stool", (-3.4, -2.7)), put("ArmChair_01", (-3.2, -2.3, 0, 60)), put("fern_02", (-3.6, -3.1)), I.ceiling_lamp(at(2.2, -1.2, H), .5, True, 24)
    box(W("E", 2.0, 2.24), (-.28, -.16, 0), (.28, 0, .2), MATS["mblack"], .01), letters(W("E", 2.0, 2.34) @ T((0, -.165, 0)), "DARK ROOM", .075, "redglow", "bold", .002), glow((3.5, 2.2, 2.0), 7, (1, .06, .03), .05), lamp("AREA", V3(.45, 1.8, -3.3), 16, MOON, .8, aim=V3(.2, .3, 0))


reg("m_photo", "照相馆", room_photo,
    [((3.5, 2.5, 3.0), (-1.7, .8, .1), 22), ((-3.6, 1.35, -2.9), (1.2, .9, 1.2), 23), ((-1.0, 2.5, -3.0), (2.2, .6, 1.4), 22)],
    [[-3.85, -3.35, 3.85, 3.35]], [("m_ring2", .45, -3.5, 0, 1.2), ("m_dark", 4, 2.0, -90)],
    [(.6, 2.95, .75, "证件照桌上"), (2.7, -1.5, 1.02, "玻璃柜台上（冲洗步骤）"), (-3.2, -2.3, .45, "扶手椅上")],
    [(-2.6, 1.4, "拍证件照的布景：一千四百个人在这张凳子上坐过"), (.6, 2.9, "没发完的腕带，白、黄、蓝混在一起"), (-2.2, -3.4, "全家福，标价三十九块九"), (4, 2.0, "暗房门，红灯亮着，门框上有拖出来的手印"), (2.65, -1.55, "《冲洗步骤》")],
    [], [], level=2, look=dict(target=.17, warm=1.2), off=(13.9, 8.5), py=PY)


def room_dark():
    H = 2.5
    W = shell(-2.2, -2.6, 2.2, 2.6, H, "mblack", "concgrey", 1.1, "linobrown", {"W": [(.7, 1.1, 2.1, d_steel, None, "rustpaint")]}, ceil="concbase")
    red = (1, .045, .02)
    F = W("N", 0)                                                                 # wet bench with the three unlabelled trays
    box(F, (-2.1, -.68, .80), (2.1, 0, .88), MATS["stainless"], .01), box(F, (-2.05, -.62, .1), (2.05, -.02, .14), MATS["bench"])
    for x in (-2.0, 0, 2.0):
        box(F, (x - .03, -.62, 0), (x + .03, -.56, .8), MATS["bench"])
    for i, (x, m) in enumerate(((-1.35, "mcC"), (-.55, "mcE"), (.25, "mcB"))):
        for a, b in (((-.30, -.24), (.30, -.21)), ((-.30, .21), (.30, .24)), ((-.30, -.24), (-.27, .24)), ((.27, -.24), (.30, .24))):
            box(F @ T((x, -.36, .88)), (*a, 0), (*b, .09), MATS["mwhite"], .008)
        box(F @ T((x, -.36, .88)), (-.27, -.21, 0), (.27, .21, .05), MATS["mdevel"]), quad(F @ T((x + .03, -.36, .935)) @ RZ(8 - 9 * i) @ RX(-90), .20, .26, "photo4") if i == 2 else None
        box(F @ T((x, -.68, .84)), (-.05, -.004, -.03), (.05, 0, .03), MATS["paper"])
    bottles(F @ T((1.2, -.2, .88)), .9, 6, .3), put("plastic_jerrycan", F @ T((1.75, -.35, .88)) @ RZ(20), s=.6), put("all_purpose_cleaner", F @ T((.85, -.4, .88)), s=.9)
    for k in range(9):                                                            # drying line, the prints are the crowd at the gate
        x = -1.9 + k * .47
        A.picture(F @ T((x, -.80 + .02 * (k % 2), 1.80 - .05 * math.sin(math.pi * k / 8))), f"photo{k % 6}", .22, rnd.uniform(-5, 5)), box(F @ T((x, -.80, 1.955 - .05 * math.sin(math.pi * k / 8))), (-.012, -.012, 0), (.012, .012, .06), MATS["bench"])
    tube([F @ Vector((-2.2, -.80, 2.0)), F @ Vector((2.2, -.80, 2.0))], .003, MATS["steel"], sag=.05)
    # enlarger on its table: the key hides in its bellows
    E = W("E", .9)
    box(E, (-.75, -.68, 0), (.75, 0, .80), MATS["bench"], .01), box(E, (-.35, -.62, .80), (.35, -.10, .84), MATS["mwhite"], .005), tube([E @ Vector((0, -.12, .84)), E @ Vector((0, -.20, 1.75))], .02, MATS["chrome"])
    for k in range(6):
        cylinder(E @ T((0, -.36, 1.18 + k * .035)), .10 - .006 * (5 - k), .018, MATS["mblack"], .085 - .004 * (5 - k), 16), cylinder(E @ T((0, -.36, 1.198 + k * .035)), .085, .017, MATS["mblack"], .10, 16)
    box(E, (-.13, -.49, 1.39), (.13, -.18, 1.62), MATS["ironplate"], .03), cylinder(E @ T((0, -.36, 1.62)), .09, .12, MATS["ironplate"], .06, 18), cylinder(E @ T((0, -.36, 1.10)), .05, .08, MATS["chrome"], .06, 18), put("alarm_clock_01", E @ T((.55, -.35, .80)) @ RZ(15))
    # the corner where Wayne stood; his jacket, chair, torch; scratches at the light trap
    put("metal_stool_01", (1.75, 2.15)), A.garment(1.3, 2.2, "clothB"), put("vintage_flashlight", (.9, 2.3, 0, 60)), flat(1.2, 1.9, .006, 1.1, .8, "blooddry"), A.trace(-.6, 1.4, "drag0", .8, 70), A.mark(W("S", .9, 1.3), "claws", .7, 10), shelf(W("S", -1.0), 1.6, .32, 2.0, 4, "bench", .6, size=(.09, .22)), papers(-.4, .6, .003, 4, .3, ("photo2", "photo5"))
    for x, y in ((-1.0, 2.12), (1.3, 2.12)):
        box(F @ T((x, -.10, y)), (-.10, -.12, 0), (.10, .10, .16), MATS["mblack"], .01), box(F @ T((x, -.224, y + .02)), (-.08, 0, 0), (.08, .004, .12), MATS["redglow"])
        lamp("SPOT", F @ Vector((x, -.35, y)), 60, red, .08, aim=F @ Vector((x, -.7, .8)), angle=150, blend=.8)
    glow((-.2, 2.0, .2), 9, red, .3), glow((1.7, 1.1, .9), 4, red, .1)


reg("m_dark", "暗房", room_dark,
    [((1.8, 2.2, 2.2), (-.6, .85, -1.4), 21), ((-1.9, 1.9, -.6), (1.4, .8, 1.3), 21)],
    [[-2.05, -2.45, 2.05, 2.45]], [("m_photo", -2.2, .7, 90)],
    [(1.85, .9, 1.25, "放大机的皮腔里（保安钥匙）"), (-1.0, 2.3, 1.0, "南墙架子上"), (1.3, 2.1, .05, "韦恩的外套旁")],
    [(-1.35, -2.2, "左边的盘子：一股醋味"), (-.55, -2.2, "中间的盘子：像刚划过的火柴"), (.25, -2.2, "右边的盘子：没什么味，摸着滑"), (1.85, .9, "放大机"), (0, -1.8, "晾着的照片：第一晚门口的人群"), (1.3, 2.2, "保安制服外套和手电")],
    [(1.35, 1.7)], ["韦恩从墙角 (1.35,1.8) 站起"], level=2, weather=dict(dust=.3, grime=.7, fade=0), look=dict(target=.13, fog=.004, sat=.95, warm=.6), off=(20.2, 9.8), py=PY)


def room_wc():
    H = 2.8
    W = shell(-2.9, -3.2, 2.9, 3.2, H, "tilesq", "tilesq", 1.2, "tiledirty", {"N": [(0, 1.2, 2.2, "wood")]}, missing=.12)
    F = W("E", 3.0)                                                               # basins and the long mirror
    for i in range(4):
        G = F @ T((-.7 - i * .95, 0, 0))
        box(G, (-.32, -.48, .74), (.32, 0, .86), MATS["porcelain"], .04), lathe(G @ T((0, -.27, .862)), [(.20, 0), (.17, -.03), (.05, -.07), (0, -.075)], MATS["mirror"] if i == 1 else MATS["porcelain"], 20), tube([G @ Vector(p) for p in ((0, -.05, .86), (0, -.05, .98), (0, -.17, .98), (0, -.17, .94))], .012, MATS["chrome"]), tube([G @ Vector((0, -.2, .74)), G @ Vector((0, -.2, .5)), G @ Vector((0, 0, .5))], .02, MATS["chrome"])
        if i != 2:
            box(G, (-.42, -.02, 1.10), (.42, 0, 1.95), MATS["mirror"], .003)
    A.mark(F @ T((-1.9, -.03, 1.55)), "w_water", 1.3, 3)
    # cubicles on the west wall
    C = W("W", 3.1)
    for i in range(5):
        box(C, (i * 1.1, -1.5, .18), (i * 1.1 + .03, 0, 2.05), MATS["rustgreen"], .004)
        if i < 4:
            G = C @ T((.56 + i * 1.1, 0, 0))
            lathe(G @ T((0, -.45, 0)), [(.10, 0), (.12, .15), (.19, .34), (.20, .40), (.14, .40), (.08, .30), (0, .28)], MATS["porcelain"], 22), box(G, (-.21, -.20, .42), (.21, -.02, .80), MATS["porcelain"], .03)
            a = (70, 0, -18, 84)[i]
            D = C @ T((.04 + i * 1.1, -1.5, 0)) @ RZ(-abs(a))
            box(D, (0, -.015, .2), (.72, .015, 2.0), MATS["rustgreen"], .004), box(D, (.62, -.03, 1.0), (.68, -.015, 1.08), MATS["chrome"])
            box(C, (.76 + i * 1.1, -1.515, .18), (1.1 + i * 1.1, -1.485, 2.05), MATS["rustgreen"], .004)
    A.corpse("sit_woman", -2.2, .45, 90, pool=.8), A.shoe(-1.0, 1.4), band(-1.0, 1.9, "Y"), sheet(W("S", 1.2, 1.6), "ml_notice", .5), box(W("S", 1.9, 1.2), (-.16, -.22, 0), (.16, 0, .36), MATS["mwhite"], .02), put("metal_trash_can", (2.5, 2.8), only="metal_trash_can_rust"), papers(1.7, 2.4, .003, 7, .35, ("doc0",)), put("wooden_bucket_02", (.4, 2.8)), put("wooden_broom", W("S", .1, 0) @ T((0, -.12, 0)) @ RX(-6)), put("WetFloorSign_01", (.9, -1.4, 0, -30)), flat(1.1, .6, .004, 3.0, 2.2, "puddle"), A.trace(.2, .8, "drag1", .9, 100), A.trace(.5, -1.9, "steps", .7, 0), A.mark(W("N", 1.6, 1.4), "handdrag", .7, -4)
    tubes([(1.3, .2, H, 1, 90), (-.9, -1.0, H, 0, 90, 26), (.4, 2.2, H, .15)]), glow((-2.2, 2.2, 2.6), 8, (.7, .9, 1), .1)


reg("m_wc", "洗手间", room_wc,
    [((2.5, 2.35, 2.9), (-1.0, .6, -.7), 21), ((-.6, 1.2, 2.9), (1.4, .9, -2.2), 22), ((2.4, 2.4, -2.9), (-1.2, .5, 1.4), 21)],
    [[-1.3, -3.05, 2.75, 3.05]], [("m_ring2", 0, -3.2, 0, 1.2)],
    [(2.6, 1.4, .88, "洗手台上"), (2.5, 2.8, .7, "垃圾桶上"), (-1.0, -.6, .05, "第三个隔间门口")],
    [(2.7, .4, "镜子上的字：是水"), (2.6, 1.3, "水龙头流出来的水发黄，盆里有沉渣"), (-2.2, .45, "坐死在隔间里的人"), (-1.0, 1.9, "一条黄腕带，被牙咬断的")],
    [(-.6, 2.2), (1.2, -.4)], [], level=2, weather=dict(dust=.2, grime=1.0, fade=.1), look=dict(target=.17, sat=.9, warm=.9), off=(26.8, 8.2), py=PY)
