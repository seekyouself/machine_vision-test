import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import bpy, kit, interiors as I
from pathlib import Path
from mathutils import Vector
kit.ASSETS=Path('assets').resolve(); bpy.ops.wm.read_factory_settings(use_empty=True)
for n in "wheelchair_01 wooden_crate_01 wooden_crate_02 trashbag wicker_basket_01 cement_bag barrel_03 metal_tool_chest hand_truck propane_tank old_tyre potted_plant_01 potted_plant_02 metal_trash_can metal_jerrycan ClassicConsole_01 GothicCommode_01 gothic_coffee_table steel_frame_shelves_03 WoodenTable_01".split():
    p=[w@Vector(c) for o,w in I.library(n) for c in o.bound_box]
    print(n,[round(max(q[i] for q in p)-min(q[i] for q in p),2) for i in range(3)])
