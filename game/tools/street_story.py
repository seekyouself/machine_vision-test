"""What the last night left on Cannery Street: laid over the finished street scene before it is weathered."""
from pathlib import Path

import bpy
from mathutils import Vector

import aftermath as A
import decay
import interiors as I
import kit
import sets as K
from interiors import at, debris, flat, papers, put
from kit import rnd

ROAD, WALK, LANE = 0.0, 0.15, 0.10


def wall(x, z, h, dx, dz, name, w, tilt=0.0, jpg=False):
    """Project a mark along (dx, dz) from (x, z) at height h onto whatever stands there."""
    hit, p, n, *_ = bpy.context.scene.ray_cast(bpy.context.view_layer.depsgraph, Vector((x, -z, h)), Vector((dx, -dz, 0)), distance=12)
    if not hit:
        return print("no wall for", name)
    rot = {(1, 0): -90, (-1, 0): 90, (0, -1): 0, (0, 1): 180}[(dx, dz)]
    M = at(p.x - dx * .012, -p.y - dz * .012, h, rot)
    A.picture(M, name, w, tilt, 0) if jpg else A.mark(M, name, w, tilt, off=.012)


def dress(assets):
    kit.MATS.clear(), kit.LIB.clear(), I.LIB.clear(), rnd.seed(23)
    I.palette(assets, Path(assets) / "prints")
    A.materials(), A.extras(), K.materials()
    bpy.context.view_layer.update()
    # writing goes on first, while the rays still see bare walls
    for a in ((-4.2, -8.3, 1.75, -1, 0, "w_dontopen", 2.4, -2), (-4.2, -10.6, 1.45, -1, 0, "hands", 1.3, 4), (-4.2, -9.6, 1.3, -1, 0, "handdrag", .42, -4), (4.4, -11.6, 1.5, 1, 0, "hands", 1.2, 3), (4.4, -9.2, 1.35, 1, 0, "handdrag", .40, 5), (4.4, -16.6, 1.9, 1, 0, "w_nobeds", 2.2, 2),
              (4.4, -13.0, 1.5, 1, 0, "spatter0", .9, 0), (-11.2, -13.8, 1.75, 0, 1, "w_theyhear", 1.9, 2), (-13.6, -13.8, 1.6, 0, -1, "w_ran", 1.8, -3), (-15.6, -13.8, 1.35, 0, -1, "hands", 1.1, 5), (-9.4, -13.8, 1.3, 0, -1, "spatter1", 1.0, 0)):
        wall(*a)
    for a in ((4.4, -14.7, 1.75, 1, 0, "sg_evac.jpg", .62, 3), (4.4, -8.2, 1.7, 1, 0, "sg_quarantine.jpg", .85, -2), (-12.4, -13.8, 1.7, 0, -1, "sg_evac.jpg", .5, 5), (-4.2, -6.7, 1.7, -1, 0, "sg_quarantine.jpg", .85, 3)):
        wall(*a[:5], Path(a[5]).stem, *a[6:], jpg=True)
    # an evacuation that ran out of road: everything dropped between the crossing and the bus
    A.luggage(-1.9, -8.7, 30, 6), A.luggage(.4, -15.2, -40, 5), A.luggage(-2.9, -14.6, 80, 4), A.luggage(5.35, -10.6, 10, 5)
    for x, z, y, a, t, k in ((-2.3, -9.2, 0, 40, 90, 1), (5.7, -10.3, WALK, 80, 0, 2), (.9, -15.7, 0, 15, 0, 1), (-3.3, -15.1, 0, 70, 90, 2)):
        A.drop("vintage_suitcase", x, z, a, (t, 0), y, only=f"suitcase_0{k}")
    A.drop("wheelchair_01", -3.1, -11.9, 50, (0, 82)), put("rubber_duck_toy", (-1.35, -8.4, 0, 30), s=.45), put("football", (-3.2, -7.1), only="deflated")
    for i in range(26):
        A.shoe(rnd.uniform(-3.7, 3.7), rnd.uniform(-16.5, -5.5), side=rnd.random() < .5, s=rnd.choice((1, 1, .9, .6)))
    for x, z in ((-3.0, -9.8), (1.9, -7.2), (.3, -9.1), (3.2, -15.4)):
        A.garment(x, z, rnd.choice(("clothA", "clothB", "clothC", "linen")), s=1.3)
    # people
    A.corpse("prone_cop", 3.15, -9.45, 28, pool=1.4), A.trace(2.6, -10.55, "drag0", .8, 152, length=2.2), A.casings(2.3, -9.9, 60, .8)
    A.corpse("prone_woman", -2.75, -7.75, -70, pool=1.2), A.trace(-1.0, -7.4, "drag1", .8, 96, length=2.6), A.corpse("sit_man", 6.05, -9.0, -90, WALK, pool=.9)
    A.corpse("sit_woman", -6.15, -8.9, 90, WALK, pool=.9), A.corpse("prone_man", -.9, -17.2, 160, pool=1.3)
    for z, r in ((-6.35, 86), (-7.05, 94), (-7.8, 88)):
        A.body_bag(-5.55, z, r, WALK)
    A.body_bag(5.4, -15.9, 4, WALK), A.body_bag(5.9, -16.0, -5, WALK)
    A.trace(-.6, -12.0, "steps", .55, 80), A.trace(-3.6, -13.6, "drag0", .8, 92, 0, 2.4), A.trace(.6, -6.6, "steps", .55, 200)
    A.corpse("sit_worker", -12.35, -15.2, 180, LANE, pool=1.0), A.corpse("prone_worker", -10.2, -13.1, 70, LANE, pool=1.1), A.trace(-9.0, -13.5, "drag1", .8, 95, LANE, 2.6), A.body_bag(-17.0, -15.1, 80, LANE)
    # flowers and candles by the lamp, for somebody
    A.candles(4.95, -14.15, 7, .22, WALK, .8, 0), A.picture(at(4.78, -14.35, .32, -60) @ I.RX(-14), "photo2", .17, 0, 0), A.picture(at(4.80, -13.95, .30, -80) @ I.RX(-16), "photo4", .15, 4, 0)
    kit.lamp("POINT", at(4.8, -14.15, .45).translation, 14, (1, .52, .2), .08)
    # broken glass, burnt road, blown paper
    for x, z, y, n in ((5.7, -9.6, WALK, 240), (5.5, -12.2, WALK, 180), (1.1, -10.1, 0, 140), (-5.9, -9.9, WALK, 160), (-13.0, -14.6, LANE, 120)):
        A.glass_bits(x, z, n, .5, y)
    flat(2.9, -18.9, .006, 6.5, 7.0, "soot"), flat(-1.8, -20.8, .007, 7.5, 4.5, "soot"), A.rubble(-3.0, -17.4, .7, 1.2, mat="concgrey"), A.rubble(3.3, -12.9, .4, .6, mat="wornbrick"), A.rubble(-7.6, -12.7, .5, .9, LANE, mat="wornbrick")
    papers(0, -10, .002, 46, 3.4, ("doc0", "doc1", "doc3", "newspaper")), papers(5.4, -10, WALK + .002, 16, .9, ("newspaper", "doc2")), papers(-13, -13.8, LANE + .002, 18, 1.4), debris(0, -12, 0, 420, 4.0, "concgrey", .02)
    decay.weather(dust=.10, grime=.85, fade=.30)
