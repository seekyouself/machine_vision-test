import json,glob,os,numpy as np
from concurrent.futures import ProcessPoolExecutor as X
from PIL import Image
R='/home/user/machine_vision-test/game/design/黑水市/房间/'
A='/home/user/machine_vision-test/game/web/assets/'
def one(c):
    p='pv/'+c
    if not os.path.exists(p+'.json') or json.load(open(p+'.json'))['size'][0]<640: return c,'小图'
    try: import OpenEXR; h=OpenEXR.File(p+'.exr',separate_channels=True)
    except Exception as e: return c,'坏图'
    d=next(ch.pixels for part in h.parts for n,ch in part.channels.items() if 'Depth' in n)[::4,::4]
    q=[x for x in (A+c+'.webp',p+'.png') if os.path.exists(x)]; a=np.asarray(Image.open(q[0]).convert('L'),float)/255 if q else np.ones(9)
    n=(d<.8).mean(); 
    return c,(f'挡住{n:.0%}' if n>.45 or np.median(d)<1.0 else f'全黑' if np.percentile(a,90)<.12 else '')
if __name__=='__main__':
    C=[c['id'] for f in glob.glob(R+'*.json') for c in json.load(open(f))['cams']]
    with X(2) as e: r=[x for x in e.map(one,C,chunksize=20) if x[1]]
    print(len(C),len(r)); print(' '.join(a+':'+b for a,b in sorted(r)))
