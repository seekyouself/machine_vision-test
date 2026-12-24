"""取回 84 种 Poly Haven 贴图（2k，CC0）。用法：python3 -I 下载贴图.py <素材目录> <贴图_polyhaven.txt>"""
import json,sys,urllib.request as u,concurrent.futures as c,os
A=sys.argv[1]; D=A+'/textures/'; os.makedirs(D,exist_ok=True); L=open(sys.argv[2]).read().split()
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
r=list(c.ThreadPoolExecutor(6).map(one,L)); bad=[x for x in r if 'FAILED' in x]; print('贴图',len(r)-len(bad),'/',len(r),*bad); sys.exit(bool(bad))
