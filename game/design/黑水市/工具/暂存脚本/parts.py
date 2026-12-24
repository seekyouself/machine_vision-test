import bpy,sys,os
for k in sys.argv[1:]:
    with bpy.data.libraries.load(f'assets/models/{k}/{k}.blend') as (a,b): b.objects=a.objects
    out=[]
    for o in b.objects:
        if o and o.type=='MESH': out.append(f'{o.name}[{len(o.data.polygons)}] '+'x'.join(f'{d:.2f}' for d in o.dimensions))
    print('@',k,out[:9],len(out))
