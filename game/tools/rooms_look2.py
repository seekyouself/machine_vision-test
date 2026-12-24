"""Second picture standard for the mall and the aquarium: longer lenses, hidden viewpoints, one key light per room, wall joinery.

L2[room] = dict(cams=[(pos, look, lens)], dim=(fills, tubes, warm lamps), em=factor for glowing tubes, keys=[...], dress=function, done=True)
Coordinates are the room's own. keys: (kind, pos, aim or None, energy, colour, size[, angle[, blend]])."""
import json
from pathlib import Path

import bpy

import kit

L2 = {}
COLD, MOON, WARM, SODIUM, RED, GREEN = (.80, .90, 1), (.64, .78, 1), (1, .80, .56), (1, .50, .18), (1, .10, .04), (.55, 1, .62)


def rig(rid, V3):
    """Turns the even light of a finished set down and puts the key lights in."""
    s = L2.get(rid)
    if not s:
        return
    fill, tube, warm = s.get("dim", (.10, .30, 1.0))
    fill *= 1.5                                                                   # the furnished rooms swallow light: what stands along the walls must stay readable
    for o in bpy.data.objects:
        if o.type != "LIGHT":
            continue
        c, d = o.data.color, o.data
        if o.get("l2"):
            continue
        o["l2"] = 1
        if d.users > 1:
            d = o.data = d.copy()
        k = warm if c[0] > c[2] * 1.15 else tube if d.type != "AREA" or d.energy > 0 and max(d.size, 0) < 1.6 else fill
        if d.type == "AREA" and d.size > 2.2:
            k = fill
        d.energy *= k
    if "em" in s:
        for m in bpy.data.materials:
            for n in (m.node_tree.nodes if m.use_nodes and m.node_tree else ()):
                if n.type in ("EMISSION", "BSDF_PRINCIPLED"):
                    q = n.inputs.get("Strength") or n.inputs.get("Emission Strength")
                    col = n.inputs.get("Color") if n.type == "EMISSION" else n.inputs.get("Emission Color")
                    if q and not q.is_linked and q.default_value > 3 and col and not col.is_linked and col.default_value[2] > .8 * col.default_value[0]:
                        q.default_value *= s["em"]
    for kind, p, aim, e, col, size, *o in s.get("keys", ()):
        l = kit.lamp(kind, V3(*p), e, col, size, aim=V3(*aim) if aim else None, **dict(zip(("angle", "blend"), o)))
        l["l2"] = 1
    if s.get("dress"):
        s["dress"]()


L2["m_beds"] = dict(cams=[((-5.9, 1.5, 3.7), (-.2, 1.0, -2.2), 36), ((6.5, 2.25, -3.9), (.6, .75, 1.9), 35)], dim=(.10, .30, 4.0),
                    keys=[("SPOT", (.2, 3.1, 4.3), (1.6, 0, -1.2), 900, COLD, .10, 62, .35), ("AREA", (4.7, 3.0, -2.6), (4.7, 0, -2.4), 30, (.72, .92, .9), .9)])

SP = lambda p, a, e, col=WARM, size=.08, ang=70, blend=.45: ("SPOT", p, a, e, col, size, ang, blend)
AR = lambda p, a, e, col=COLD, size=1.0: ("AREA", p, a, e, col, size)


def light(rid, *keys, dim=(.28, .36, 1.0), em=.6, **o):
    L2[rid] = dict(dim=dim, em=em, keys=list(keys), **o)


# first floor
light("m_drug", SP((0, 2.8, 3.6), (-.9, .2, -1.6), 900, COLD, .1, 58))
light("m_tool", SP((1.7, 3.1, .6), (1.2, 0, -.5), 520, WARM, .08, 82), dim=(.28, .3, .8))
light("m_toy", SP((-2.6, 2.75, .9), (-2.2, 0, -.7), 520, (1, .74, .48), .08, 78))
light("m_clock", SP((-3.0, 2.2, -1.5), (-3.2, .6, -2.0), 220, WARM, .06, 105), SP((-.55, 2.5, -2.4), (.6, 0, .8), 520, MOON, .1, 80), dim=(.45, .5, 1.1))
light("m_book", SP((-2.4, 2.7, .3), (-2.2, 0, -.2), 420, WARM, .1, 125), dim=(.6, .5, 1.2))
light("m_cctv", SP((2.95, 1.7, 1.3), (2.6, .7, .9), 60, WARM, .05, 120), AR((1.9, 1.5, -.4), (-.6, .8, .6), 40, (.45, .72, 1), .8))
light("m_dept", SP((3.05, 3.0, 6.0), (.8, 0, -.4), 1300, MOON, .12, 60))
light("m_dock", SP((-1.0, 4.3, -4.2), (-1.4, .2, -.8), 1100, (1, .78, .5), .1, 80), dim=(.28, .25, .7))
light("m_staff1", dim=(.15, .7, 1.3))
# second floor
light("m_food", SP((3.05, 2.9, 5.0), (.6, 0, -.8), 1500, COLD, .12, 62), dim=(.28, .3, .8))
light("m_cook", AR((2.1, 2.7, -2.7), (1.2, 0, -1.4), 160, (.55, .82, 1), .9), dim=(.28, .2, .6))
light("m_dress", SP((.2, 3.3, .6), (0, .8, -2.4), 700, (1, .74, .46), .06, 66), dim=(.28, .25, .5))
light("m_music", SP((-1.0, 3.0, 3.1), (-.6, .2, -.6), 800, MOON, .1, 74), dim=(.5, .5, .9))
light("m_photo", SP((-1.6, 2.6, -.4), (-.2, .8, 2.4), 420, (1, .86, .66), .15, 85), dim=(.28, .3, .8))
light("m_dark", dim=(.3, .5, 1.4), em=1)
light("m_wc", AR((1.3, 2.6, .2), (1.2, 0, .1), 90, (.78, 1, .86), .9), dim=(.28, .2, 1))
# third floor
light("m_arcade", dim=(.15, .6, 1.0), em=1)
light("m_boss", SP((-1.9, 1.5, .85), (-1.8, .5, .7), 160, (1, .74, .40), .05, 140, 1), AR((.2, 2.0, 3.6), (0, .3, -1), 90, (.55, .66, 1), 1.6), dim=(.28, .3, .8))
light("m_blood", AR((-.1, 2.9, 1.9), (0, 0, 1.9), 130, (.74, .95, 1), .9), dim=(.26, .30, 1), em=.4)
light("m_iso", AR((-2.6, 2.2, -3.0), (-1.4, .3, 0), 90, (1, .78, .5), 1.0), dim=(.28, .25, 1))
light("m_ticket", SP((-4.2, 2.0, -1.4), (-3.4, .9, -.6), 180, WARM, .06, 110), SP((1.7, 2.6, 3.1), (.6, 0, -.5), 420, MOON, .1, 60), dim=(.28, .3, .9))
light("m_cinema", dim=(.5, .4, 1.0), em=1)
light("m_proj", dim=(.2, .5, 1.2), em=1)
light("m_beds2", dim=(.1, .3, 4))
light("m_staff2", dim=(.15, .5, 1.2))
light("m_bridge", dim=(.6, .4, .9))
# below and outside
light("m_lift", AR((0, 2.45, -.4), (0, 0, -.2), 60, (.8, 1, .88), .9), dim=(.1, .4, 1))
light("m_b1", dim=(.28, .7, 1.3))
light("m_power", SP((1.9, 2.8, -1.2), (2.0, 1.2, -3.4), 330, (1, .82, .56), .05, 85), dim=(.28, .3, .8))
light("m_tools", SP((0, 2.7, .3), (-.2, 0, -.4), 380, WARM, .06, 105), dim=(.28, .3, .6))
light("m_press", SP((-1.6, 3.5, .6), (-1.6, .6, -1.8), 700, (1, .84, .60), .08, 80), dim=(.28, .25, .8))
light("m_boil", AR((-1.9, 1.0, -.4), (-1.6, .4, 2), 120, (1, .42, .12), .7), dim=(.28, .3, .5))
light("m_cold", AR((1.5, 2.8, .2), (1.4, 0, .8), 160, (.55, .82, 1), 1.2), dim=(.28, .2, .7))
light("skywalk", dim=(.6, .5, 1.2), em=.7)
light("m_atriumw", dim=(.30, .3, .8), em=.7)
light("m_atriume", dim=(.30, .3, .8), em=.7)
light("m_ring2", dim=(.30, .3, .8), em=.7)
light("m_ring3", dim=(.30, .3, .8), em=.7)
del L2["m_beds2"]
L2["m_beds"]["em"] = .6

_f = Path(__file__).with_name("rooms_look2_cams.json")                            # viewpoints chosen from the search: {room: {"cams": [...], "done": true}}
for _k, _v in (json.loads(_f.read_text()) if _f.exists() else {}).items():
    L2.setdefault(_k, {}).update(_v)

# aquarium: the tanks are the light; everything else steps back
for _r, _d, _k in (("q_hall", (.35, .8, .6), ()), ("q_office", (.2, .4, 1.0), ()), ("q_shop", (.25, .45, .9), (SP((2.6, 2.6, 0), (-.6, 0, .4), 420, (.70, .92, .95), .1, 62),)), ("q_tunnel", (.8, .8, .7), ()), ("q_ctrl", (.2, .4, .9), ()),
                   ("q_touch", (.35, .7, .8), ()), ("q_lab", (.25, .35, .9), ()), ("sewer", (.6, .7, .9), ()), ("basin", (.6, .7, .9), ()), ("q_tank", (.6, .8, .7), ()), ("q_sky", (.55, .6, .9), ()),
                   ("l_waste", (.45, .5, 1.0), ()), ("testroom", (.6, .5, 1.0), ()), ("l_rail", (.6, .7, 1.0), ())):
    light(_r, *_k, dim=_d, em=.8)


def _carpet(x0, z0, x1, z1, step, mats):
    """Woven lozenges and a border: a hall carpet, not a grey sheet."""
    from interiors import at
    from kit import MATS, RZ, box
    nx, nz = int((x1 - x0) / step), int((z1 - z0) / step)
    for i in range(nx + 1):
        for j in range(nz + 1):
            G = at(x0 + (x1 - x0) * i / nx, z0 + (z1 - z0) * j / nz, 0, 45)
            q = .17 if (i + j) % 2 else .10
            box(G, (-q, -q, 0), (q, q, .0022), MATS[mats[(i + j) % 2]]), box(G, (-q * .5, -q * .5, 0), (q * .5, q * .5, .0032), MATS["mcarpet"])
    for a, b, c, d in ((x0 - .3, z0 - .3, x1 + .3, z0 - .24), (x0 - .3, z1 + .24, x1 + .3, z1 + .3), (x0 - .3, z0 - .3, x0 - .24, z1 + .3), (x1 + .24, z0 - .3, x1 + .3, z1 + .3)):
        box(at(0, 0), (a, -d, 0), (c, -b, .0022), MATS[mats[0]])


L2["m_ticket"] = {**L2.get("m_ticket", {}), "dress": lambda: _carpet(-5.5, -2.75, 5.5, 2.75, .78, ("mcA", "mcD"))}
# viewpoints set by hand; the search fills in around them
for _k, _v in {"m_cctv": [((-2.4, 1.45, 2.5), (3.4, .95, -.8), 33)]}.items():
    L2[_k]["pre"] = _v
