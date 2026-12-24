import json,urllib.request as u,urllib.parse as p,time,sys
g=lambda x:u.urlopen(u.Request(x,headers={'User-Agent':'curl/8'}),timeout=50).read()
Q={'diner':'lunch counter interior restaurant','kitchen':'hotel kitchen interior range','drug':'drugstore interior shelves','room':'hotel bedroom interior','corr':'hotel corridor interior HABS'}
M=[]
for k,q in Q.items():
    try: r=json.loads(g('https://www.loc.gov/photos/?'+p.urlencode(dict(q=q,fo='json',c=14,fa='online-format:image'))))['results']
    except Exception as e: print(k,'FAIL',e); continue
    n=0
    for x in r:
        im=[i for i in x.get('image_url',[]) if i.startswith('http') and '.jpg' in i]
        if not im: continue
        try: b=g(im[-1].split('#')[0])
        except Exception as e: continue
        f=f'photo/act1/{k}_{n:02d}.jpg'; open(f,'wb').write(b); M.append((f,x.get('title'),x.get('date'),x['id'])); n+=1
        if n==8: break
    print(k,n); time.sleep(2)
json.dump(M,open('photo/act1/m.json','w'),ensure_ascii=False)
