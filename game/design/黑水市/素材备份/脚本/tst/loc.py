import json,sys,urllib.request as u,urllib.parse as p,time
def g(url,b=0):
    for i in range(3):
        try:
            r=u.urlopen(u.Request(url,headers={'User-Agent':'curl/8'}),timeout=45).read(); return r if b else json.loads(r)
        except Exception as e: err=e; time.sleep(3)
    print('ERR',url[:90],err); return {} if not b else b''
if sys.argv[1]=='s':
    for q in sys.argv[2:]:
        d=g('https://www.loc.gov/collections/historic-american-buildings-landscapes-and-engineering-records/?'+p.urlencode(dict(q=q,fo='json',c=60,at='results')))
        print('##',q)
        for r in d.get('results',[]):
            if 'draw' in json.dumps(r.get('resources',[])).lower(): print('  ',r['id'].split('/')[-2],r['title'][:120])
        time.sleep(1.5)
else:
    for i in sys.argv[2:]:
        d=g(f'https://www.loc.gov/item/{i}/?fo=json'); 
        for r in d.get('resources',[]):
            c=r.get('caption','')
            if 'draw' not in json.dumps({k:v for k,v in r.items() if k!='files'}).lower(): continue
            for n,f in enumerate(r.get('files',[])):
                im=[x for x in f if x.get('mimetype')=='image/jpeg']; 
                if im:
                    x=sorted(im,key=lambda x:x.get('width') or 0); x=next((y for y in x if (y.get('width') or 0)>=1000),x[-1]); b=g(x['url'],1); fn=f'real/{i}_{n+1:02d}.jpg'; open(fn,'wb').write(b); print(fn,x.get('width'),len(b)); time.sleep(.4)
