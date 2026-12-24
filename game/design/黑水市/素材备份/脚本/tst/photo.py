import json,sys,urllib.request as u,time,os
def g(url,b=0):
    for i in range(3):
        try: return (lambda r: r if b else json.loads(r))(u.urlopen(u.Request(url,headers={'User-Agent':'curl/8'}),timeout=50).read())
        except Exception as e: err=e; time.sleep(4)
    print('ERR',url[:80],err); return b'' if b else {}
item=sys.argv[1]; want=int(sys.argv[2]) if len(sys.argv)>2 else 14
skip=int(sys.argv[3]) if len(sys.argv)>3 else 0
os.makedirs(f'photo/{item}',exist_ok=True); n=0
d=g(f'https://www.loc.gov/item/{item}/?fo=json')
for r in d.get('resources',[]):
    meta=json.dumps({k:v for k,v in r.items() if k!='files'}).lower()
    if 'photo' not in meta and 'photo' not in str(r.get('caption','')).lower(): continue
    for f in r.get('files',[]):
        im=[x for x in f if x.get('mimetype')=='image/jpeg' and (x.get('width') or 0)>=800]
        if not im: continue
        x=sorted(im,key=lambda y:y.get('width') or 0)[-1]
        n+=0
        if n<skip:
            n+=1; continue
        fn=f'photo/{item}/{n+1:02d}.jpg'; b=g(x['url'],1)
        if b: open(fn,'wb').write(b); print(fn,x.get('width'))
        n+=1
        if n>=want+skip: sys.exit()
        time.sleep(.5)
print('共',n)
