import sys, traceback, time; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import bpy, interiors as I
for m in ('rooms_city','rooms_under'):
    try: __import__(m)
    except ModuleNotFoundError as e: print('@missing', e)
from pathlib import Path
for r in (sys.argv[1:] or I.ROOMS):
    t=time.time()
    try: I.build(r, Path('assets')); print('@ok', r, len(bpy.context.scene.objects), sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH' and o.users_scene), f'{time.time()-t:.0f}s')
    except Exception as e:
        tb=traceback.extract_tb(e.__traceback__); print('@FAIL', r, repr(e)[:300], [f'{x.filename.split("/")[-1]}:{x.lineno}' for x in tb][-4:])
