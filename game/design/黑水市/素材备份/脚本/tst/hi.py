import json,sys,urllib.request as u,re
def g(url): return u.urlopen(u.Request(url,headers={'User-Agent':'curl/8'}),timeout=60).read()
i=sys.argv[1]; want={int(x) for x in sys.argv[2:]}
d=json.loads(g(f'https://www.loc.gov/item/{i}/?fo=json'))
for r in d['resources']:
    if 'draw' not in json.dumps({k:v for k,v in r.items() if k!='files'}).lower(): continue
    for n,f in enumerate([[y for y in q if 'url' in y] for q in r['files']],1):
        if n in want:
            pass
            t=[x for x in f if x.get('mimetype')=='image/gif' or 'tiff' in x.get('mimetype','') or x.get('mimetype')=='image/jpeg']; x=max(t,key=lambda x:x.get('width') or 0)
            b=g(x['url']); open(f'real/{i}_{n:02d}_big'+('.tif' if 'tif' in x['url'] else '.jpg'),'wb').write(b); print(len(b))
