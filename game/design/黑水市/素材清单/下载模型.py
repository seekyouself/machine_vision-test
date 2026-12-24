"""取回 240 个 Poly Haven 模型（1k，CC0）。用法：python3 -I 下载模型.py <素材目录> <模型.txt>。已有的跳过，断了重跑即可。"""
import json,sys,os,time,urllib.request as u,concurrent.futures as c
A,L=sys.argv[1],open(sys.argv[2]).read().split()
def g(url):
    for i in range(4):
        try: return u.urlopen(u.Request(url,headers={'User-Agent':'curl/8'}),timeout=60).read()
        except Exception as e: err=e; time.sleep(2+3*i)
    raise err
def put(p,url):
    if os.path.exists(p): return
    os.makedirs(os.path.dirname(p),exist_ok=True); b=g(url); open(p+'.part','wb').write(b); os.replace(p+'.part',p)
def one(n):
    try:
        v=json.loads(g(f'https://api.polyhaven.com/files/{n}'))['blend']['1k']['blend']; d=f'{A}/models/{n}/'
        for k,x in v['include'].items(): put(d+k,x['url'])
        put(d+n+'.blend',v['url'])
    except Exception as e: return f'{n}: {e!r}'
bad=[x for x in c.ThreadPoolExecutor(8).map(one,L) if x]; print('模型',len(L)-len(bad),'/',len(L),*bad,sep='\n' if bad else ' '); sys.exit(bool(bad))
