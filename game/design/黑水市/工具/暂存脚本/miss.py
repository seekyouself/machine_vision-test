import bpy,sys
from pathlib import Path
for n in sys.argv[1:]:
    f=f"assets/models/{n}/{n}.blend"
    if not Path(f).exists(): print("NOFILE",n); continue
    bpy.ops.wm.open_mainfile(filepath=str(Path(f).resolve()))
    bad=[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).exists()]
    if bad: print("MISSING",n,bad)
    print(n,[ (o.name,[round(v,2) for v in o.dimensions]) for o in bpy.data.objects if o.type=='MESH'][:5])
