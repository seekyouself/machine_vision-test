import json,urllib.request as u,time,sys
fs=json.load(open(f'real/sb/{sys.argv[1]}.json'))
for a in sys.argv[3:]:
    n=int(a); x=[x['url'] for x in fs[n] if x.get('mimetype')=='image/jpeg'][-1].replace('pct:25',sys.argv[2]); b=u.urlopen(u.Request(x,headers={'User-Agent':'curl/8'}),timeout=60).read(); fn=f'real/sb/{sys.argv[1][-3:]}_{n:03d}.jpg'; open(fn,'wb').write(b); print(fn,len(b),x.split('/full')[0][-28:]); time.sleep(1.5)
