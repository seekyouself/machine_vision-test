"""Puts every rough picture that fits its room's present cameras into the game (web/assets). Finished pictures of the same view are only replaced when the raw render is newer."""
import json,glob,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
G='/home/user/machine_vision-test/game/'; A=G+'web/assets/'; todo=[]; part=[]
for f in sorted(glob.glob(G+'design/黑水市/房间/*.json')):
    j=json.load(open(f)); good=[]
    for c in j['cams']:
        p='pv/'+c['id']
        try: q=json.load(open(p+'.json')); m=q['matrix_world']; w=q['size'][0]
        except Exception: continue
        if os.path.exists(p+'.exr') and w>=640 and abs(m[0][3]-c['pos'][0])+abs(m[2][3]-c['pos'][1])+abs(-m[1][3]-c['pos'][2])<.09: good.append(c['id'])
    (todo.extend(good) if len(good)==len(j['cams']) else part.append(f"{j['id']} {len(good)}/{len(j['cams'])}"))
new=[c for c in todo if not os.path.exists(A+c+'.webp') or os.path.getmtime('pv/'+c+'.exr')>os.path.getmtime(A+c+'.webp') or '--all' in sys.argv]
print('齐全可装',len(todo),'要更新',len(new),'缺图的房间',len(part),' '.join(part))
if '--go' in sys.argv:
    env=dict(os.environ,PYTHONPATH=':'.join(os.path.abspath('deps/'+d) for d in('numpy','requests','img')))
    run=lambda b: subprocess.run(['nice','venv/bin/python',G+'tools/make_plates.py','pv',A,*b],env=env,capture_output=True,text=True)
    with T(2) as e:
        for r in e.map(run,[new[i:i+20] for i in range(0,len(new),20)]):
            if r.returncode: print(r.stderr[-300:])
