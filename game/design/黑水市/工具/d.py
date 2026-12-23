import sys,json,subprocess
from l import get
from concurrent.futures import ThreadPoolExecutor as T
def f(i):
    d=get(f'https://www.loc.gov/item/{i}/?fo=json&at=item,resources'); o=[]
    for r in d.get('resources',[]):
        if 'Drawing' in (r.get('caption') or ''):
            for n,fs in enumerate(r.get('files') or []):
                a=[x for x in fs if x.get('mimetype') in('image/jpeg','image/gif')]; a.sort(key=lambda x:x.get('width') or 0)
                g=[x for x in a if (x.get('width') or 0)<=1700] or a
                if g: o.append((n+1,g[-1]['url'],g[-1].get('width')))
    return i,(d.get('item') or {}).get('title','')[:60],(d.get('item') or {}).get('medium'),o
with T(3) as p:
    for i,t,m,o in p.map(f,sys.argv[1:]):
        print(i,t,m,len(o))
        for n,url,w in o[:14]: subprocess.run(['curl','-sL','-m','20','-A','floorplan-study/1.0','-o',f'{i}_{n:02}.jpg',url])
