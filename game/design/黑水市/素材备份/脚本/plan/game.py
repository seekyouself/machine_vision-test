import random
random.seed(4); o=[]; W,H=1500,1960
def r(x,y,w,h,f,s='none',sw=3,x2=''): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{s}" stroke-width="{sw}" {x2}/>')
def t(x,y,s,z=26,c='#fff3d6',a='middle'): o.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}">{s}</text>')
def l(p,c,w=10,d=''): o.append(f'<polyline points="{" ".join(f"{a},{b}" for a,b in p)}" fill="none" stroke="#14110d" stroke-width="{w+7}" stroke-linejoin="round"/><polyline points="{" ".join(f"{a},{b}" for a,b in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {"stroke-dasharray=%r"%d if d else ""}/>')
r(0,0,W,H,'#2b2620'); r(0,1640,W,320,'#16313d')
xs=[0,215,480,790,1010,1270,1500]; ys=[0,70,300,400,540,640,860,1040,1200,1400,1560]
for i in range(len(xs)-1):
    for k in range(len(ys)-1):
        X,Y,w,h=xs[i]+16,ys[k]+14,xs[i+1]-xs[i]-32,ys[k+1]-ys[k]-28
        if ys[k]==400: continue
        n=max(1,w//90)
        for q in range(n):
            g=random.choice(['#40382e','#453c31','#3b342b']); r(X+q*w/n+2,Y,w/n-4,h,g,'#5b4f40',1.5)
r(0,418,W,104,'#77706a'); 
for y in (440,462,484,504): o.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#a39b92" stroke-width="2" stroke-dasharray="26 20"/>')
t(200,480,'高速公路（堵死的车流）',26)
r(0,1572,W,58,'#5b5450'); 
for x in range(-20,W,54): o.append(f'<line x1="{x}" y1="1630" x2="{x+40}" y2="1572" stroke="#c0392b" stroke-width="15"/>')
t(1230,1555,'炸塌的高架桥：海边封死',25,'#ff9a8c')
A,B,C=('#22485e','#8fc4e0'),('#7a5316','#f0b548'),('#1d4536','#6fe0b0')
def room(x,y,w,h,s,c,z=25,sub=''):
    r(x,y,w,h,c[0],c[1],4); t(x+w/2,y+h/2+(9 if not sub else -2),s,z); sub and t(x+w/2,y+h/2+26,sub,19,'#d9caa6')
# streets that can be played
def st(x,y,w,h,s,c,v=False):
    r(x,y,w,h,c[0],c[1],4); t(x+w/2,y+h/2+9,s,24) if not v else [t(x+w/2,y+h/2-(len(s)-1)*14+i*28+9,k,24) for i,k in enumerate(s)]
st(230,1408,560,66,'坎纳里街',A); room(240,1482,150,70,'公寓',A); room(410,1482,150,70,'餐馆',A); room(580,1482,150,70,'药店',A)
room(300,1262,240,130,'奥尔德旅馆',A); room(500,1052,250,110,'地下停车场',A); room(270,1052,200,110,'老公寓',A)
room(520,1176,240,66,'旧城地下街',B)
st(800,945,66,250,'电车坡',B,True); room(650,848,300,90,'海关广场',B); room(620,646,330,192,'海港分局',B,34,'10 个房间　大厅是枢纽')
st(756,325,70,312,'桥洞街',B,True); st(560,300,390,64,'圣像街　教堂',B); room(956,296,220,78,'医院前庭',B); room(840,80,440,208,'圣艾格尼丝医院',B,34,'9 个房间　门诊大厅是枢纽')
st(1300,240,76,560,'跨线桥检查站',B,True); room(980,820,300,170,'奥尔德公园',A)
room(1010,1050,240,64,'地铁站',C); room(1010,1130,240,56,'末班列车',C,23); room(1010,1202,240,56,'检修隧道',C,23); room(850,1290,300,80,'三号渠',C); room(620,1300,190,62,'泵房',C,23); room(900,1392,240,76,'沉淀池',C)
room(800,1660,440,180,'绿道研究所',B,34,'9 个房间　竖井是枢纽（海底）'); room(420,1690,300,110,'三号码头　渡轮',A)
Y='#ffcf4a';O='#ff8f4a';G='#6fe0b0'; P='#c9a3ff'
l([(420,1410),(420,1388)],Y); l([(480,1266),(530,1230)],Y); l([(630,1180),(630,1158)],Y); l([(750,1110),(833,1130),(833,1195)],Y); l([(833,945),(833,925)],Y); l([(800,848),(800,832)],Y); l([(790,650),(790,630)],Y); l([(945,335),(965,335)],Y); l([(1060,296),(1060,282)],Y)
l([(1275,190),(1338,190),(1338,250)],O); l([(1338,795),(1338,900),(1275,900)],O)
l([(1130,985),(1130,1055)],G); l([(1130,1110),(1130,1135)],G); l([(1130,1184),(1130,1205)],G); l([(1080,1256),(1050,1295)],G); l([(1020,1368),(1020,1395)],G); l([(1020,1466),(1020,1665)],G,10,'20 10'); l([(805,1745),(716,1745)],G)
l([(855,1330),(806,1330)],G,8); l([(700,1304),(700,1238)],P,8,'14 8'); l([(945,893),(985,893)],P,8,'14 8')
l([(465,1105),(505,1105)],'#8fd6a0',8)
for n,x,y in ((1,300,1441),(2,322,1284),(3,542,1198),(4,520,1072),(5,833,965),(6,672,868),(7,648,674),(8,791,606),(9,582,332),(10,866,106),(11,1338,262),(12,1005,845),(13,1035,1072),(14,876,1312),(15,830,1688),(16,446,1712)):
    o.append(f'<circle cx="{x}" cy="{y}" r="19" fill="#f6ecd4" stroke="#14110d" stroke-width="3"/>'); t(x,y+8,n,22,'#14110d')
t(716,1278,'捷径：爬井口',20,P,'start'); t(965,876,'捷径',20,P)
t(60,1700,'海',44,'#5d8fa6'); t(1420,60,'山上',34,'#d9caa6'); o.append('<path d="M1420 74l-12 22h24z" fill="#d9caa6" transform="rotate(0 1420 85)"/>')
key='<div class="k"><i style="background:#ffcf4a"></i>上山<i style="background:#ff8f4a"></i>下山<i style="background:#6fe0b0"></i>地下<i style="background:#c9a3ff"></i>捷径，打开后整座城连成环<b style="background:#7a5316;border-color:#f0b548"></b>新建<b style="background:#22485e;border-color:#8fc4e0"></b>旧场景<b style="background:#1d4536;border-color:#6fe0b0"></b>地下旧场景</div>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Noto Sans CJK SC,WenQuanYi Zen Hei,sans-serif" font-weight="700" style="paint-order:stroke">{"".join(o)}</svg>'
open('/home/user/machine_vision-test/game/design/城市地图.svg','w').write(svg)
open('plan2.html','w').write(f'<!doctype html><meta charset=utf-8><style>body{{margin:0;background:#14110d;color:#f3e8cf;font-family:"Noto Sans CJK SC","WenQuanYi Zen Hei"}}#a{{width:{W}px;padding:26px 30px}}h1{{font-size:46px;margin:0 0 10px}}.k{{display:flex;align-items:center;gap:10px;font-size:22px;color:#d9caa6;margin-bottom:16px}}.k i{{width:44px;height:9px;margin-left:16px}}.k b{{width:28px;height:20px;border:3px solid;margin-left:16px}}</style><div id=a><h1>霍林湾　游戏版城市地图</h1>{key}{svg}</div>')
