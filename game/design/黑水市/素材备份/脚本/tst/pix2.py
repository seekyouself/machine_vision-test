import json,sys,urllib.request as u,urllib.parse as p,time,os
H={'User-Agent':'curl/8'}
def g(url,b=0):
    for i in range(3):
        try: r=u.urlopen(u.Request(url,headers=H),timeout=45).read(); return r if b else json.loads(r)
        except Exception as e: err=e; time.sleep(3)
    return b'' if b else {}
out, want = 'photo/'+sys.argv[1], int(sys.argv[2]); QS=sys.argv[3:]
os.makedirs(out,exist_ok=True); n=0; seen=set()
for q in QS:
    d=g('https://www.loc.gov/photos/?'+p.urlencode(dict(q=q,fo='json',c=40,at='results')))
    for r in d.get('results',[]):
        t=(r.get('title') or '')
        if r.get('id') in seen: continue
        seen.add(r.get('id'))
        urls=[x for x in (r.get('image_url') or []) if isinstance(x,str)]
        if not urls: continue
        src=urls[-1]; src='https:'+src if src.startswith('//') else src
        b=g(src,1)
        if len(b)<70000: continue
        open(f'{out}/{n+1:02d}.jpg','wb').write(b); print(f'{out}/{n+1:02d}',t[:60]); n+=1; time.sleep(.3)
        if n>=want: break
    if n>=want: break
