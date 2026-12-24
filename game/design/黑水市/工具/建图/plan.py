import json,re,subprocess,html
G='/home/user/machine_vision-test/game/'
g=json.load(open(G+'design/graph.json')); R=g['rooms']; spec=open(G+'design/房间规格.md').read()
nums=lambda s:[float(v) for v in re.findall(r'-?\d+(?:\.\d+)?',s)]
bounds,walk,mp,page={}, {}, {}, {}
src=''.join(subprocess.run(['git','show',f'HEAD:game/web/src/{f}.js'],cwd=G,capture_output=True,text=True).stdout for f in ('rooms','rooms_city','rooms_civic','rooms_deep','rooms_side'))
marks=[(m.start(),m.group(1)) for m in re.finditer(r'^  ([a-z0-9]+): \{',src,re.M) if m.group(1) in R]
for i,(p,k) in enumerate(marks):
    b=src[p:marks[i+1][0] if i+1<len(marks) else None]; m=re.search(r'map: \[([^\]]+)',b); q=re.search(r'bounds: \[([^\]]+)',b)
    if m: mp[k]=nums(m.group(1))
    if q: bounds[k]=nums(q.group(1))
P={'下城':2,'上城':3,'三号渠':4,'绿道':5}
for k in R:
    if R[k]['region']=='A' : page[k]=1
for k,p,m in re.findall(r'\| `(\w+)` \| (\S+) \| \[([^\]]+)\] \|',spec): page[k]=P[p]; mp[k]=nums(m)
for b in re.split(r'\n### ',spec)[1:]:
    k=re.match(r'`(\w+)`',b)
    if not k: continue
    k=k.group(1); m=re.search(r'第 (\d) 页（.+?），map \[([^\]]+)',b); page[k]=int(m.group(1)); mp[k]=nums(m.group(2)); bounds[k]=nums(re.search(r'\*\*bounds\*\*：\[([^\]]+)',b).group(1))
    w=re.search(r'可走范围\*\*[^：]*：(.*)',b).group(1); walk[k]=[nums(x) for x in re.findall(r'\[([^\]]+)\]',w)]
short={'police':'警局大厅','hospital':'急诊','apartment':'304 室','flat':'301 室','astair':'老公寓楼梯','garage':'地下停车场','squad':'侦探室','chief':'局长室','pupper':'二楼走廊','pbreak':'休息室','longroom':'报关厅','atrium':'门诊大厅','kids':'二楼儿科','ward':'C 病区','hstair':'楼梯间','basin':'沉淀池','sewer':'三号渠','train':'末班列车','subway':'地铁站','intake':'收货洗消','lounge':'接待厅','voss':'沃斯套间','cold':'低温翼','grow':'温室','control':'总控','hotel':'旅馆大堂','upper':'旅馆二楼','r203a':'203 室','r206a':'经理室','diner':'餐馆','kitchen':'后厨','drug':'药店','pier':'三号码头','street':'坎纳里街','office':'管理员室','hall':'公寓走廊','park':'奥尔德公园','shaft':'中央竖井'}
nm=lambda k:short.get(k,R[k]['name'])
BOSS={'hotel':'叩门者','pyard':'骑警','theatre':'护士长','basin':'沉渠者','testroom':'04 号','pier':'04 号 终形'}
SAVE={'office','r203a','apartment','police','pbreak','atrium','pharm','subway','tunnel','lounge'}
flags={'power':'通电后','side':'击退首领后','shutter':'密码 0417','bell':'钟响后','rider':'打倒骑警后','scale':'三枚官砝','ward':'剪断铁链','band':'琥珀手环','subject':'青色手环','thaw':'解冻后','lights':'四灯全亮','warden':'红色手环','revoked':'三方撤销后','evac':'打倒 04 号后','drain':'放水后','leech':'打倒沉渠者后'}
keys={'boltCutter':'断线钳','staffCard':'职员卡','parkKey':'公园钥匙','pumpKey':'泵房钥匙','key301':'301 钥匙','key203':'203 钥匙','chiefKey':'局长室钥匙','clockKey':'上弦钥匙','recordsKey':'病案室钥匙','liftKey':'电梯钥匙','theatreKey':'手术室钥匙','storageKey':'仓库钥匙','serviceKey':'员工钥匙'}
def locktext(l):
    if not l: return None
    if l.get('bolt'): return '捷径'
    return keys[l['key']] if 'key' in l else flags.get(l.get('flag'),l.get('flag'))
steps={}
for s in g['steps']: steps.setdefault(s['room'],[]).append(s['n'])
T={1:('一　坎纳里街','起点。旧场景，全部保留'),2:('二　下城与海关宫','集齐三枚官砝，打开铜门'),3:('三　上城与圣艾格尼丝医院','歌声停下以前，病人都睡着'),4:('四　高架桥、公园与三号渠','一路往下，接到研究所'),5:('五　绿道研究所','八扇门绕着一棵活的橄榄树')}
W=1500
def panel(p):
    ks=[k for k in mp if page.get(k)==p and k in R and R[k]['status']!='drop']; x0=min(mp[k][0] for k in ks); y0=min(mp[k][1] for k in ks); x1=max(mp[k][0]+mp[k][2] for k in ks); y1=max(mp[k][1]+mp[k][3] for k in ks)
    pad=70; s=(W-2*pad)/(x1-x0); s=min(s,122); ox=(W-s*(x1-x0))/2-x0*s; oy=pad-y0*s; H=s*(y1-y0)+2*pad; o=[]; links=[]; tags=[]
    X=lambda k:(ox+mp[k][0]*s,oy+mp[k][1]*s,mp[k][2]*s,mp[k][3]*s)
    def pt(k,at):
        x,y,w,h=X(k); b=bounds.get(k)
        if not b: return x+w/2,y+h/2
        if k=='shaft': return x+w/2+at[0]/8.4*w*.49,y+h/2+at[1]/8.4*h*.49
        u=min(1,max(0,(at[0]-b[0])/(b[2]-b[0]))); v=min(1,max(0,(at[1]-b[1])/(b[3]-b[1]))); d=[(u,0),(1-u,1),(v,2),(1-v,3)]; m=min(d)[1]
        if m==0:u=0
        if m==1:u=1
        if m==2:v=0
        if m==3:v=1
        return x+u*w,y+v*h
    for k in ks:
        x,y,w,h=X(k); new=R[k]['status']!='keep'; c=('#6b4a17','#e0a43c') if new else ('#1f3442','#6f9bb3')
        if k in BOSS: c=('#5a1c17','#e2604c')
        if k=='shaft':
            cx,cy=x+w/2,y+h/2; import math
            pg=lambda r:' '.join(f'{cx+w/2*r*math.cos(math.radians(22.5+45*i)):.1f},{cy+h/2*r*math.sin(math.radians(22.5+45*i)):.1f}' for i in range(8))
            o.append(f'<polygon points="{pg(1.06)}" fill="{c[0]}" stroke="{c[1]}" stroke-width="3"/><polygon points="{pg(.62)}" fill="#0b1210" stroke="{c[1]}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{w*.17}" fill="#2e5a35"/>')
        elif k in walk and k in bounds and walk[k]:
            b=bounds[k]; q=[(x+(a-b[0])/(b[2]-b[0])*w,y+(c2-b[1])/(b[3]-b[1])*h,(d-a)/(b[2]-b[0])*w,(e-c2)/(b[3]-b[1])*h) for a,c2,d,e in walk[k]]
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c[0]}" opacity=".35"/>')
            o+= [f'<rect x="{a:.1f}" y="{b2:.1f}" width="{c3:.1f}" height="{d:.1f}" fill="{c[1]}" stroke="{c[1]}" stroke-width="5"/>' for a,b2,c3,d in q]+[f'<rect x="{a:.1f}" y="{b2:.1f}" width="{c3:.1f}" height="{d:.1f}" fill="{c[0]}"/>' for a,b2,c3,d in q]
        else: o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c[0]}" stroke="{c[1]}" stroke-width="3"/>')
        n=steps.get(k,[]); fs=min(25,(w-10)/max(3,len(nm(k)))); cx,cy=x+w/2,y+h/2; th=h>=84
        lab=[f'<text x="{cx}" y="{cy+(-6 if n and th else 8)}" font-size="{fs:.0f}" class="n">{nm(k)}</text>']
        if n:
            bw=30; tot=len(n)*(bw+4)-4
            if tot>w: bw=(w-4*len(n))/len(n); tot=w-4
            yy=cy+22 if th else y+3
            for i,v in enumerate(n): a=(cx-tot/2 if th else x+4)+i*(bw+4)+bw/2; lab.append(f'<circle cx="{a}" cy="{yy}" r="{min(15,bw/2+1)}" fill="#f4ead2"/><text x="{a}" y="{yy+6}" font-size="17" class="s">{v}</text>')
        if k in SAVE: lab.append(f'<rect x="{x+w-31}" y="{y+5}" width="26" height="24" rx="3" fill="#3f7d4d"/><text x="{x+w-18}" y="{y+24}" font-size="18" class="n">存</text>')
        if k in BOSS: lab.append(f'<text x="{cx}" y="{y+24}" font-size="17" fill="#ffb3a3" text-anchor="middle">首领 {BOSS[k]}</text>')
        tags+=lab
    for d in g['doors']:
        a,b=d['from'],d['to']; ina,inb=page.get(a)==p,page.get(b)==p; t=locktext(d.get('lock')); col='#8fd6a0' if not t else '#c9a3ff' if t=='捷径' else '#ff8a5c'
        if ina and inb:
            A,B=pt(a,d['at_from']),pt(b,d['at_to']) if d.get('at_to') else (X(b)[0]+X(b)[2]/2,X(b)[1]+X(b)[3]/2); arrow=' marker-end="url(#ar)"' if d.get('oneway') else ''
            if 95<abs(A[0]-B[0])+abs(A[1]-B[1]) and a!='shaft':
                (ax,ay,aw,ah),(bx,by,bw2,bh)=X(a),X(b); near=lambda p0,p1,q0,q1:((max(p0,q0)+min(p1,q1))/2,)*2 if min(p1,q1)>max(p0,q0) else ((p1,q0) if p1<=q0 else (p0,q1))
                xs,ys=near(ax,ax+aw,bx,bx+bw2),near(ay,ay+ah,by,by+bh); C2=(xs[0],ys[0]),(xs[1],ys[1])
                if b!='drug' and abs(xs[0]-xs[1])+abs(ys[0]-ys[1])<330 and (a,b) not in (('atrium','kids'),('police','clockroom')): A,B=C2
            if abs(A[0]-B[0])+abs(A[1]-B[1])>420:
                for q,k,ot in ((A,a,b),(B,b,a)):
                    l=f'通 {nm(ot)}'+(f'（{t}）' if t else ''); wd=len(l)*16+14; x,y,w,h=X(k); mx=min(max(q[0],x+wd/2-4),W-wd/2-6); my=y-16 if k=='kids' else q[1]-20 if q[1]<=y+h/2 else q[1]+20
                    tags.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="7" fill="{col}"/><rect x="{mx-wd/2}" y="{my-13}" width="{wd}" height="25" rx="12" fill="#14100c" stroke="{col}" stroke-width="2"/><text x="{mx}" y="{my+6}" font-size="16" fill="{col}" text-anchor="middle">{l}</text>')
                continue
            links.append(f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]:.1f}" stroke="{col}" stroke-width="5"{" stroke-dasharray=\'9 6\'" if t=="捷径" else ""}{arrow}/>'+''.join(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="7" fill="{col}"/>' for q in (A,B)))
            if t: mx,my=(A[0]+B[0])/2,(A[1]+B[1])/2; wd=len(t)*17+14; tags.append(f'<rect x="{mx-wd/2}" y="{my-13}" width="{wd}" height="25" rx="12" fill="#14100c" stroke="{col}" stroke-width="2"/><text x="{mx}" y="{my+6}" font-size="16" fill="{col}" text-anchor="middle">{t}</text>')
        elif ina or inb:
            k,at,ot=(a,d['at_from'],b) if ina else (b,d.get('at_to'),a); q=pt(k,at) if at else (X(k)[0],X(k)[1]); txt=(('去 ' if ina else '来自 ')+T[page[ot]][0].split('　')[1].split('与')[0].split('、')[0]+'·'+nm(ot)); l=f'{txt}'+(f'（{t}）' if t else ''); wd=len(l)*17+18; mx=min(W-wd/2-8,max(wd/2+8,q[0])); x,y,w,h=X(k); my=q[1]+(30 if q[1]>y+h/2 else -30); my=y+h+22 if k=='morgue' else my
            tags.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="9" fill="#ffe08a"/><rect x="{mx-wd/2}" y="{my-15}" width="{wd}" height="29" rx="4" fill="#ffe08a"/><text x="{mx}" y="{my+6}" font-size="17" fill="#1a130a" text-anchor="middle" font-weight="700">{l}</text>')
    st=[s for s in g['steps'] if page.get(s['room'])==p]
    li=''.join(f'<li><b>{s["n"]}</b><span><i>{nm(s["room"])}</i>　{html.escape(re.sub(r"^"+re.escape(nm(s["room"]))+"[：:]","",s["text"].replace('追猎者','叩门者')))}{"" if s["required"] else "（可跳过）"}</span></li>' for s in st)
    return f'<section id="p{p}"><h2>{T[p][0]}</h2><p>{T[p][1]}</p><svg width="{W}" height="{H:.0f}">{"".join(o)}{"".join(links)}{"".join(tags)}</svg><ol>{li}</ol></section>'
# city overview: metres east, north
C=[('一　坎纳里街',0,0,46,22,1,'keep'),('停车场',52,2,20,16,1,'keep'),('老公寓',38,30,24,14,1,'keep'),('电车坡',68,34,14,30,2,'new'),('海关广场',58,72,34,16,2,'new'),('二　海港分局（海关宫）',48,96,56,30,2,'new'),('圣像街',56,134,40,13,3,'new'),('医院前庭',104,134,28,16,3,'new'),('三　圣艾格尼丝医院',104,158,64,28,3,'mix'),('高架桥下',176,116,16,56,4,'new'),('奥尔德公园',168,72,32,26,4,'keep'),('地铁·隧道（地下）',196,44,40,14,4,'keep'),('四　三号渠·沉淀池（地下）',140,40,48,16,4,'keep'),('五　绿道研究所（海底）',118,6,52,24,5,'new'),('终点　三号码头',62,-26,46,14,5,'keep')]
ctr={n:(x+w/2,y+h/2) for n,x,y,w,h,_,_ in C}; o=lambda x,y:(60+x*5.75,1190-(y+34)*5.1)
path=[c[0] for c in C]; path=['一　坎纳里街','停车场','电车坡','海关广场','二　海港分局（海关宫）','圣像街','医院前庭','三　圣艾格尼丝医院','高架桥下','奥尔德公园','地铁·隧道（地下）','四　三号渠·沉淀池（地下）','五　绿道研究所（海底）','终点　三号码头']
sv='';
for i in range(len(path)-1): a,b=o(*ctr[path[i]]),o(*ctr[path[i+1]]); sv+=f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#ffd36b" stroke-width="9" opacity=".9"/>'
a,b=o(*ctr['停车场']),o(*ctr['老公寓']); sv+=f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#8fd6a0" stroke-width="6" stroke-dasharray="10 7"/>'
a,b=o(*ctr['三　圣艾格尼丝医院']),o(*ctr['四　三号渠·沉淀池（地下）']); sv+=f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#c9a3ff" stroke-width="5" stroke-dasharray="10 7"/><text x="{(a[0]+b[0])/2+10}" y="{(a[1]+b[1])/2+20}" font-size="19" fill="#c9a3ff">捷径：泵房→停尸间</text>'
for n,x,y,w,h,p,k in C:
    X0,Y0=o(x,y+h); c={'keep':('#1f3442','#6f9bb3'),'new':('#6b4a17','#e0a43c'),'mix':('#4a4030','#e0a43c')}[k]; big=n[0] in '一二三四五终'; ww=w*5.75; fs=min(27 if big else 21,(ww-10)/len(n)*1.02); sv+=f'<rect x="{X0}" y="{Y0}" width="{ww}" height="{h*5.1}" rx="4" fill="{c[0]}" stroke="{c[1]}" stroke-width="{4 if big else 2.5}"/>'
    vert=ww<fs*len(n)*.9
    sv+=f'<text x="{X0+ww/2}" y="{Y0+h*2.55+8}" font-size="{max(fs,15):.0f}" class="n">{n}</text>'
ov=f'<section id="p0"><h2>霍林湾　全城路线</h2><p>黄线是主线：从坎纳里街上坡，穿过警局到上城医院，再从地下绕回港口。上方为北。</p><svg width="{W}" height="1210">{sv}</svg></section>'
leg='<div class="leg"><i style="background:#6b4a17;border-color:#e0a43c"></i>新建或重做<i style="background:#1f3442;border-color:#6f9bb3"></i>旧场景保留<i style="background:#5a1c17;border-color:#e2604c"></i>首领房<i style="background:#3f7d4d;border-color:#3f7d4d"></i>存盘点<u style="background:#8fd6a0"></u>直接通<u style="background:#ff8a5c"></u>要钥匙或条件<u style="background:#c9a3ff"></u>捷径，从一侧打开<b>12</b>主线步骤顺序</div>'
css='body{margin:0;background:#0d0b09;color:#efe4cb;font-family:"Noto Serif CJK SC","Noto Sans CJK SC",serif}section{width:1500px;padding:34px 30px 40px;background:#14110d;border-bottom:6px solid #0d0b09}h2{font-size:44px;margin:0}p{font-size:24px;margin:6px 0 14px;color:#c9b994}svg{display:block;font-family:"Noto Sans CJK SC",sans-serif}.n{fill:#fff6e0;text-anchor:middle;font-weight:700;paint-order:stroke;stroke:#0008;stroke-width:4px}.s{fill:#1a130a;text-anchor:middle;font-weight:700}ol{list-style:none;margin:18px 0 0;padding:0;columns:2;column-gap:36px;font:22px/1.45 "Noto Sans CJK SC"}li{display:flex;gap:12px;break-inside:avoid;margin-bottom:9px}li b,.leg b{flex:none;width:34px;height:34px;border-radius:50%;background:#f4ead2;color:#1a130a;text-align:center;line-height:34px;font-size:19px}li i{font-style:normal;color:#ffd36b}.leg{display:flex;align-items:center;gap:10px;font:20px "Noto Sans CJK SC";margin:0 0 6px;color:#c9b994}.leg i{width:26px;height:20px;border:3px solid;margin-left:14px}.leg u{width:34px;height:6px;margin-left:14px}.leg b{margin-left:14px}'
body=(ov+''.join(panel(p) for p in T)).replace('<svg',leg+'<svg')
open('plan.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style><svg width=0 height=0 style="position:absolute"><defs><marker id="ar" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5z" fill="#ff8a5c"/></marker></defs></svg>{body}')
