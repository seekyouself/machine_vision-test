import json,sys,urllib.request as u,concurrent.futures as c,os
D='assets/textures/'
def g(url): return u.urlopen(u.Request(url,headers={'User-Agent':'curl/8'}),timeout=50).read()
def one(n):
    try:
        f=json.loads(g(f'https://api.polyhaven.com/files/{n}')); r=[]
        for k in ('Diffuse','Rough','nor_gl'):
            p=D+f'{n}_{k}.jpg'
            if not os.path.exists(p):
                b=g(f[k]['2k']['jpg']['url']); assert b[:2]==b'\xff\xd8'; open(p,'wb').write(b)
        return n
    except Exception as e: return f'{n} FAILED {e!r}'
print(list(c.ThreadPoolExecutor(6).map(one,sys.argv[1:])))
