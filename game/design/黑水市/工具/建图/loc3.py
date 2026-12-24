exec(open('plan/loc2.py').read().split("M=[]")[0]); M=[]
for k,q in {'ka':'hotel kitchen cooks ranges copper pots','kb':'"interior view of kitchen" restaurant range hood','kc':'kitchen of hotel Detroit Publishing'}.items():
    try: r=json.loads(g('https://www.loc.gov/pictures/search/?'+p.urlencode({'q':q,'fo':'json','c':12})))['results']
    except Exception as e: print(k,'FAIL',e); continue
    for c,x in enumerate(r[:8]):
        im=x.get('image',{}); s=im.get('full') or im.get('thumb')
        if not s: continue
        s='https:'+s if s.startswith('//') else s
        try: b=g(s)
        except Exception as e: continue
        f=f'photo/act1/{k}_{c:02d}.jpg'; open(f,'wb').write(b); M.append((f,x.get('title'),x.get('created_published_date'),x.get('links',{}).get('item')))
json.dump(M,open('photo/act1/m2k.json','w'),ensure_ascii=False); print(len(M))
