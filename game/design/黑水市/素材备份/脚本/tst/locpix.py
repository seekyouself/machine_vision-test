import json,sys,urllib.request as u,urllib.parse as p,time,os
H={'User-Agent':'curl/8'}
def g(url,b=0):
    for i in range(3):
        try: r=u.urlopen(u.Request(url,headers=H),timeout=45).read(); return r if b else json.loads(r)
        except Exception as e: err=e; time.sleep(4)
    print('ERR',str(err)[:60]); return b'' if b else {}
q=sys.argv[1]; want=int(sys.argv[2]) if len(sys.argv)>2 else 8; out='photo/'+sys.argv[3]
os.makedirs(out,exist_ok=True)
d=g('https://www.loc.gov/photos/?'+p.urlencode(dict(q=q,fo='json',c=40,at='results')))
n=0
for r in d.get('results',[]):
    url=r.get('image_url') or []
    big=[x for x in url if isinstance(x,str) and x.startswith('http')]
    if not big: continue
    src=big[-1]
    if src.startswith('//'): src='https:'+src
    b=g(src,1)
    if len(b)<40000: continue
    fn=f'{out}/{n+1:02d}.jpg'; open(fn,'wb').write(b)
    print(fn, (r.get('title') or '')[:70])
    n+=1; time.sleep(.4)
    if n>=want: break
