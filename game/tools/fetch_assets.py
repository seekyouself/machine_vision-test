"""Download the CC0 Poly Haven assets used by the scenes.

    python game/tools/fetch_assets.py <asset_dir>
"""
import concurrent.futures as cf
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

MODELS = """covered_car concrete_road_barrier concrete_road_barrier_02 modular_chainlink_fence
modular_fire_escape modular_urban_apartments_facade modular_electricity_poles street_lamp_01
street_lamp_02 fire_hydrant trashbag metal_trash_can rollershutter_door rollershutter_window_01
rollershutter_window_02 korean_public_payphone_01 utility_box_01 utility_box_02
exterior_aircon_unit water_manhole_cover modular_street_seating cardboard_box_01 Barrel_01
barrel_03 security_light old_tyre power_box_01 wooden_crate_01 plastic_crate_01
industrial_wall_lamp modular_metal_gutter WetFloorSign_01 modular_airduct_rectangular_01
modular_industrial_pipes_01 modular_electric_cables vintage_suitcase wheelchair_01 hand_truck
plastic_monobloc_chair_01 wooden_ladder painted_wooden_bench potted_plant_02 planter_box_01
rusted_wheel_rim_01 wine_bottles_01 CashRegister_01 bar_chair_round_01 Television_01
metal_jerrycan security_camera_01 wooden_crate_02 plastic_crate_02 street_rat baseball_bat
propane_tank Shelf_01 long_life_food russian_food_cans_01 steel_frame_shelves_01 fire_alarm
modular_pipes standing_chalkboard_01 compost_bags book_encyclopedia_set_01 cardboard_box_01
industrial_caged_sconce outdoor_table_chair_set_01 small_lpg_tank""".split()
TEXTURES = {"asphalt_02": "2k", "brick_wall_006": "2k", "red_brick_03": "2k", "dark_brick_wall": "2k",
            "concrete_wall_008": "2k", "concrete_pavement": "2k", "worn_plaster_wall": "2k",
            "painted_metal_shutter": "2k", "rusty_metal_02": "1k", "concrete_tile_facade": "2k", "asphalt_04": "2k", "corrugated_iron_02": "1k",
            "concrete_debris": "1k", "rough_wood": "1k"}
INTERIOR = """metal_office_desk drawer_cabinet vintage_cabinet_01 wooden_bookshelf_worn Sofa_01 sofa_02 sofa_03 ArmChair_01
painted_wooden_chair_01 WoodenChair_01 dining_chair_02 GreenChair_01 desk_lamp_arm_01 vintage_radio_transceiver
vintage_stapler stationery_supplies office_notepads clipboard binder_notebook decorative_book_set_01 wall_clock
hanging_picture_frame_01 hanging_picture_frame_02 hanging_picture_frame_03 fancy_picture_frame_01 fancy_picture_frame_02
throw_pillows_01 medical_box vintage_electric_kettle cassette_player vintage_oil_lamp hanging_industrial_lamp
vintage_flashlight side_table_01 side_table_tall_01 metal_toolbox metal_tool_chest cigarette_pack wooden_broom dustpan
industrial_wall_sconce vintage_telephone_wall_clock korean_fire_extinguisher_01 vintage_grandfather_clock_01
steel_frame_shelves_02 steel_frame_shelves_03 worn_metal_rack bench_vice_01 drill_press_01 mounted_fluorescent_lights
wooden_bucket_02 bleach_bottle all_purpose_cleaner multi_cleaner_5_litre metal_jerrycan_green old_military_crate
wooden_military_crate barrel_stove cement_bag oil_tin can_rusted small_oil_can_01 pipe_wrench hatchet crowbar_01
Chandelier_01 Chandelier_02 Chandelier_03 marble_bust_01 gothic_statue horse_statue_01 ornate_mirror_01 GothicCabinet_01
GothicCommode_01 gothic_coffee_table CoffeeTable_01 mantel_clock_01 brass_candleholders brass_vase_01 brass_vase_03
antique_ceramic_vase_01 ceramic_vase_02 standing_picture_frame_01 standing_picture_frame_02 round_wooden_table_01
modern_arm_chair_01 ClassicConsole_01 ClassicNightstand_01 chinese_screen_panels vintage_crutches_01 ammo_box
WoodenTable_01 WoodenTable_02 wooden_table_02 painted_wooden_nightstand tea_set_01 jug_01 plastic_thermos pot_enamel_01
wicker_basket_01 industrial_storage_cart vintage_suitcase potted_plant_01 boombox alarm_clock_01 rubber_boots""".split()
TEXTURES |= {n: "2k" for n in """decrepit_wallpaper floral_jacquard dark_paneled_wood wooden_panels old_wooden_floor_02 wood_floor_worn
dark_wood walnut_veneer black_walnut_veneer_01 checkered_pavement_tiles marble_01 old_mosaic_floor dirty_carpet
damaged_plaster peeling_painted_wall concrete_floor_worn_001 worn_tile_floor plastered_wall_04 herringbone_parquet""".split()}
TEXTURES |= {n: "1k" for n in "brown_leather leather_red_02 velour_velvet rusty_metal_04 metal_plate_02 blue_metal_plate stained_pine".split()}
CITY = """GothicBed_01 old_bed_frame vintage_day_bed vintage_microscope industrial_microscope chemistry_set bunsen_burner classic_laptop
circuit_board electric_stove painted_wooden_cabinet painted_wooden_table painted_wooden_sofa painted_wooden_chair_02 television_02 dining_table
modular_airduct_circular_01 modular_pipes_plastic_01 old_gas_mask portable_generator portable_searchlight flood_lights tool_cart metal_stool_01
metal_stool_02 dead_tree_trunk dead_tree_trunk_02 jacaranda_tree shrub_01 shrub_02 shrub_03 shrub_04 fern_02 nettle_plant grass_bermuda_01
weed_plant_02 dry_branches_medium_01 wooden_picnic_table large_iron_gate bark_debris_01 rubber_duck_toy football gaming_console vintage_microwave
rock_moss_set_01 caged_hanging_light ceiling_fan modern_ceiling_lamp_01 vintage_video_camera SchoolChair_01 bolt_cutters_01 sledgehammer_01
industrial_pastic_container plastic_jerrycan life_jacket garden_gnome lightbulb_01 old_military_compressor medical_tape plastic_container
tree_stump_01 wooden_lantern_01 rusted_spade_01 spray_paint_bottles pachira_aquatica_01 folding_wooden_stool overhead_crane""".split()
TEXTURES |= {n: "2k" for n in """long_white_tiles square_tiled_wall dirty_tiles old_linoleum_flooring_01 interior_tiles blue_floor_tiles_01 mossy_brick
worn_brick_wall concrete_moss broken_brick_wall leaves_forest_ground park_dirt metal_grate_rusty garage_floor cracked_concrete
damaged_concrete_floor rusty_painted_metal green_metal_rust painted_concrete worn_mossy_plasterwall asphalt_floor concrete_floor_painted
linoleum_brown brown_mud_leaves_01 rubble terrazzo_tiles grey_tiles concrete_wall_004 anti_slip_concrete""".split()}
MODELS = list(dict.fromkeys(MODELS + INTERIOR + CITY + ["service_pistol"]))
RES = {"modular_urban_apartments_facade": "2k", "covered_car": "2k"}
MAPS = ("Diffuse", "Rough", "nor_gl")
HEADERS = {"User-Agent": "game-asset-fetch/1.0"}


def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20) as r:
                return r.read()
        except OSError:
            if attempt == 3:
                raise


def save(job):
    url, md5, dest = job
    if dest.exists() and hashlib.md5(dest.read_bytes()).hexdigest() == md5:
        return 0
    data = get(url)
    if hashlib.md5(data).hexdigest() != md5:
        raise ValueError(f"checksum mismatch: {url}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return len(data)


def jobs_for(item):
    kind, name, res, root = item
    files = json.loads(get(f"https://api.polyhaven.com/files/{name}"))
    if kind == "texture":
        out = []
        for m in MAPS:
            f = files[next(k for k in (m, "coll1") if k in files)][res]["jpg"]
            out.append((f["url"], f["md5"], root / "textures" / f"{name}_{m}.jpg"))
        return out
    base = (root / "models" / name).resolve()
    f = files["blend"][res]["blend"]
    out = [(f["url"], f["md5"], base / f"{name}.blend")]
    for rel, inc in f.get("include", {}).items():
        dest = (base / rel).resolve()
        if base not in dest.parents:
            raise ValueError(f"unsafe path from API: {rel}")
        out.append((inc["url"], inc["md5"], dest))
    return out


def main():
    root = Path(sys.argv[1])
    items = [("model", n, RES.get(n, "1k"), root) for n in MODELS] + [("texture", n, r, root) for n, r in TEXTURES.items()]
    with cf.ThreadPoolExecutor(16) as ex:
        jobs = [j for js in ex.map(jobs_for, items) for j in js]
        total = sum(ex.map(save, jobs))
    print(f"{len(jobs)} files, {total / 1e6:.0f} MB downloaded")


if __name__ == "__main__":
    main()
