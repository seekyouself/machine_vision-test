import json,sys,urllib.request as u,urllib.parse as p,concurrent.futures as c
def g(q):
    b,q=q
    try: d=json.loads(u.urlopen(u.Request(b+'?'+p.urlencode(dict(q=q,fo='json',c=40,at='results')),headers={'User-Agent':'curl/8'}),timeout=50).read())
    except Exception as e: return q,[repr(e)]
    return q,[r['id'].split('/')[-2]+' '+r['title'][:105] for r in d.get('results',[]) if 'sanborn' in b or 'draw' in json.dumps(r.get('resources',[])).lower()]
H='https://www.loc.gov/collections/historic-american-buildings-landscapes-and-engineering-records/'
Q=[(H,x) for x in ('apartments floor plan','flats building','row tenement','research laboratory','chemistry laboratory','underground command','Launch complex underground','subway','rapid transit station','tunnel station','public square park','bandstand','city park','pier terminal')]+[('https://www.loc.gov/collections/sanborn-maps/','Galveston Texas'),('https://www.loc.gov/collections/sanborn-maps/','Astoria Oregon')]
for q,r in c.ThreadPoolExecutor(3).map(g,Q): print('##',q,*r[:14],sep='\n  ')
