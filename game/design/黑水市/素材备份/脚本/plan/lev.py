import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools/')
import bpy,interiors as I,collections
I.setup('assets','assets/prints')
for n in ('steel_frame_shelves_01','wooden_bookshelf_worn','Shelf_01','worn_metal_rack','steel_frame_shelves_03'):
    c=collections.Counter()
    for o,w in I.library(n):
        for p in o.data.polygons:
            if (w.to_3x3()@p.normal).z>.95: c[round((w@p.center).z,2)]+=p.area
    print(n,[(z,round(a,2)) for z,a in sorted(c.items()) if a>.08])
