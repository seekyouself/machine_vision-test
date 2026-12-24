import json,urllib.error,urllib.request as u,urllib.parse as p,time
def g(x):
    for i in range(4):
        time.sleep(1+i*4)
        try: return u.urlopen(u.Request(x,headers={'User-Agent':'curl/8'}),timeout=50).read()
        except urllib.error.HTTPError as e:
            if e.code<500 or i==3: raise
M=[]
d=json.loads(g('https://www.loc.gov/item/ca3305/?fo=json'))
for r in d['resources']:
    print(r.get('caption'),r.get('url'),len(r['files']))
n=0
for r in d['resources']:
    for q in r['files']:
        x=[f for f in q if f.get('mimetype')=='image/jpeg' and '/photos/' in (f.get('url') or '')]
        if x:
            f=max(x,key=lambda f:f.get('width') or 0); fn=f'photo/act1/sd_{n:02d}.jpg'; open(fn,'wb').write(g(f['url'])); M.append((fn,f['url'].split('/')[-1],'',f['url'])); n+=1
print('sd photos',n)
for k,q in {'diner':'lunch room interior counter stools','diner2':'soda fountain interior','kitchen':'kitchen hotel interior stoves','corr':'corridor hotel interior'}.items():
    try: r=json.loads(g('https://www.loc.gov/photos/?'+p.urlencode({'q':q,'fo':'json','c':25,'fa':'online-format:image|original-format:photo, print, drawing|access-restricted:false'})))['results']
    except Exception as e: print(k,'FAIL',e); continue
    c=0
    for x in r:
        im=[i for i in x.get('image_url',[]) if '.jpg' in i]
        if not im: continue
        try: b=g(im[-1].split('#')[0])
        except Exception: continue
        f=f'photo/act1/{k}_{c:02d}.jpg'; open(f,'wb').write(b); M.append((f,x.get('title'),x.get('date'),x['id'])); c+=1
        if c==10: break
    time.sleep(2)
json.dump(M,open('photo/act1/m2.json','w'),ensure_ascii=False)
