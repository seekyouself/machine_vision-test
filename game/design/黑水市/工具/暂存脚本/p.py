import bpy,sys
for n in ['modular_urban_apartments_facade','modular_fire_escape','street_lamp_02','street_lamp_01','security_light','covered_car','industrial_wall_lamp']:
    with bpy.data.libraries.load(f'{sys.argv[1]}/models/{n}/{n}.blend') as (a,b): b.objects=a.objects
    d={}
    for o in b.objects:
        if o.type=='MESH': d.setdefault(tuple(m.name for m in o.data.materials if m),[]).append((o.name,o.parent and o.parent.name,tuple(round(x,2) for x in o.rotation_euler),tuple(round(x,2) for x in o.scale)))
    for k,v in d.items(): print('#',n,k,len(v),v[:3])
