import json,subprocess,urllib.parse as u,sys
from concurrent.futures import ThreadPoolExecutor as T
def get(url):
    r=subprocess.run(['curl','-sL','-m','25','-A','floorplan-study/1.0',url],capture_output=True).stdout
    try: return json.loads(r)
    except Exception: return {}
B='https://www.loc.gov/collections/historic-american-buildings-landscapes-and-engineering-records/?'
def s(q): return [(r.get('id','').rstrip('/').split('/')[-1],r.get('title','')[:90]) for r in get(B+u.urlencode(dict(q=q,fo='json',c=15,at='results'))).get('results',[])]
def it(i):
    d=get(f'https://www.loc.gov/item/{i}/?fo=json&at=item,resources'); m=(d.get('item') or {}).get('medium'); return i,(d.get('item') or {}).get('title','')[:80],m,[(r.get('caption'),r.get('files') and len(r['files'])) for r in d.get('resources',[])]
if __name__=='__main__':
    with T(2) as p:
        for q,r in zip(('Cleveland Arcade','shopping arcade','hospital','aquarium','apartment house','broadcasting','subway station'),p.map(s,('Cleveland Arcade','shopping arcade','hospital','aquarium','apartment house','broadcasting','subway station'))): print('##',q,r)
        for r in p.map(it,('oh1928','ga0713','wi0166','il0067','fl0738')): print(r)
