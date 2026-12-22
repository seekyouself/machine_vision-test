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
            f = files[m][res]["jpg"]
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
