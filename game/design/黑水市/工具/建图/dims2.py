import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools/')
import bpy,interiors as I
I.setup('assets','assets/prints')
for n in "metal_trash_can medical_box vintage_suitcase wooden_broom wooden_ladder wooden_crate_01 wooden_crate_02 tea_set_01 russian_food_cans_01 potted_plant_01 potted_plant_02 old_military_crate industrial_pastic_container office_notepads stationery_supplies rubber_boots modular_industrial_pipes_01 modular_airduct_rectangular_01 throw_pillows_01 vintage_crutches_01 chemistry_set wall_clock mounted_fluorescent_lights security_light vintage_cabinet_01 pachira_aquatica_01 wooden_bucket_02 long_life_food wine_bottles_01 decorative_book_set_01 steel_frame_shelves_03 compost_bags wooden_military_crate binder_notebook fancy_picture_frame_02 vintage_microscope bunsen_burner desk_lamp_arm_01 painted_wooden_table industrial_caged_sconce brass_candleholders hanging_picture_frame_03 power_box_01 medical_tape shrub_03 planter_box_01 fern_02".split():
    print(n,[o.name.replace(n,'~') for o,_ in I.library(n)][:12])
import rooms_mall as R1
R1.mats(); print(' '.join(sorted(I.MATS)))
