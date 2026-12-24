import base64
W,H=2300,2000; o=[];T=[];K={'馆':'#e0564a'}
HUB,COR,RM,SAFE,BOSS='#8a5f1c','#5b5244','#2f5168','#6a4a78','#74352c'; S=1.5
def t(x,y,s,z=22,c='#f6ecd4',a='middle'): T.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" stroke="#0d0b08" stroke-width="6" stroke-linejoin="round" paint-order="stroke">{s}</text>')
class F:
    def __init__(s,x,y,n,sub): s.x,s.y=x,y; t(x,y-52,n,34,'#f0b548','start'); t(x+16+36*len(n),y-52,sub,21,'#cbbd9c','start')
    def p(s,a,b): return s.x+a*S,s.y+b*S
    def poly(s,pts,c,lab='',at=None,z=21):
        q=[s.p(*v) for v in pts]; o.append(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in q)}" fill="{c}" stroke="#0d0b08" stroke-width="5" stroke-linejoin="round"/>')
        if lab:
            at=at or (sum(v[0] for v in pts)/len(pts),sum(v[1] for v in pts)/len(pts)); X,Y=s.p(*at); L=lab.split('/')
            for i,k in enumerate(L): t(X,Y+7+(i-(len(L)-1)/2)*(z+4),k,z if i==0 else z-4)
    def r(s,x,y,x1,y1,l='',c=RM,z=21): s.poly([(x,y),(x1,y),(x1,y1),(x,y1)],c,l,None,z)
    def d(s,x,y,k='o',v=0):
        X,Y=s.p(x,y); w,h=(11,30) if v else (30,11); c={'o':'#e8dcc0','l':'#7ee0a8','x':'#8d2f25'}.get(k) or K[k]
        o.append(f'<rect x="{X-w/2:.1f}" y="{Y-h/2:.1f}" width="{w}" height="{h}" fill="{c}" stroke="#0d0b08" stroke-width="3"/>')
        if k in K: T.append(f'<circle cx="{X}" cy="{Y}" r="13" fill="{c}" stroke="#0d0b08" stroke-width="3"/><text x="{X}" y="{Y+6}" font-size="16" text-anchor="middle" fill="#14110d">{k}</text>')
    def n(s,x,y,i): X,Y=s.p(x,y); T.append(f'<circle cx="{X}" cy="{Y}" r="16" fill="#ffd75a" stroke="#0d0b08" stroke-width="3"/><text x="{X}" y="{Y+7}" font-size="20" text-anchor="middle" fill="#14110d">{i}</text>')
    def st(s,x,y,x1,y1,v=0):
        a,b=s.p(x,y); c,e=s.p(x1,y1); o.append(f'<rect x="{a}" y="{b}" width="{c-a}" height="{e-b}" fill="#d8c9a4" stroke="#0d0b08" stroke-width="3"/>')
        m=6
        for i in range(1,m): 
            if v: Y=b+(e-b)*i/m; o.append(f'<path d="M{a} {Y}H{c}" stroke="#0d0b08" stroke-width="2"/>')
            else: X=a+(c-a)*i/m; o.append(f'<path d="M{X} {b}V{e}" stroke="#0d0b08" stroke-width="2"/>')
    def shut(s,x,y,y1): a,b=s.p(x,y); _,e=s.p(x,y1); o.append(f'<path d="M{a} {b}V{e}" stroke="#7ee0a8" stroke-width="9" stroke-dasharray="12 7"/>')
def ring(f,void=True):
    f.poly([(65,98),(545,98),(545,177),(65,177)],COR)
    a,b=f.p(100,115); w,h=(515-100)*S,45*S; o.append(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="{h/2}" fill="#0c0a08" stroke="#b89a5a" stroke-width="4"/>')
EB=[(545,98),(545,60),(578,75),(588,48),(710,105),(615,312),(545,280)]

S=26.0
f=F(1090,570,'主层','十九世纪的取水站，1991 年改成水族馆。玩家从北面河堤的门廊进来')
f.r(0,0,16,12,'',HUB); X,Y=f.p(8,6.2); t(X,Y-10,'中央展厅（枢纽）',29); t(X,Y+22,'原：蒸汽机房大厅',18,'#e3cd9d')
f.r(-8,0,0,6,'售票和/值班室（存档）',SAFE,21); f.r(-8,6,0,12,'纪念品店'); f.r(16,0,28,8,'触摸池展区'); f.r(16,8,24,15,'兽医室')
f.r(-7,12,2.6,20,'维生控制室/原：水轮机和水泵间'); f.r(3,12,13,30,'',COR)
f.r(3.2,12.3,6.4,26.8,'',"#1f5a5f"); f.r(9.6,12.3,12.8,26.8,'',"#1f5a5f"); X,Y=f.p(8,20); 
for i,k in enumerate('海底玻璃隧道'): t(X,Y-90+i*30,k,24)
f.r(-11.5,20,2.6,32,'',BOSS); a,b=f.p(-4.5,26); o.append(f'<ellipse cx="{a}" cy="{b}" rx="{4.5*S}" ry="{3*S}" fill="#17444c" stroke="#b89a5a" stroke-width="5"/>'); t(a,b-4,'主水箱大厅',27); t(a,b+26,'水池 9×6 米',18,'#e3cd9d')
f.r(-27.5,24.4,-11.5,27.6,'侧门天桥',COR)
for x in (-21.9,-17.1): f.r(x-1.5,25.55,x+1.5,26.45,'','#3d5a34')
f.d(8,0); f.d(0,3,'o',1); f.d(0,9,'o',1); f.d(16,5,'o',1); f.d(8,12); f.d(1.3,12,'馆'); f.d(20,8,'馆'); f.d(20,15); f.d(2.8,28.5,'l',1) if 0 else f.d(2.8,28.5,'x',1); f.d(-3,20,'l'); f.d(-11.5,26,'x',1); f.d(-27.5,26,'o',1); f.d(13,28.5,'l',1)
X,Y=f.p(9.9,-.55); t(X,Y,'↑ 河堤',21,'#c48af0'); X,Y=f.p(-24.5,23.6); t(X,Y,'← 市立医院',21,'#c48af0')
for a,b,i in ((9.6,1.2,1),(-7.2,.9,2),(23.2,9,3),(1.9,19.2,5),(8,28.5,6),(-10.6,21,7),(-19.5,25,8)): f.n(a,b,i)
S=20.0
f=F(1440,1500,'地下层','取水站的水池，在展厅和隧道下面')
f.r(17,0,34,10.8,'',COR); f.r(17,4.4,34,6.6,'','#1f5a5f'); f.r(-.2,1.5,16.8,12.7,'',RM); f.r(4,4.7,13.6,9.1,'','#1f5a5f')
X,Y=f.p(25.5,2.6); t(X,Y,'净水蓄水池',22); X,Y=f.p(8.3,3.6); t(X,Y,'过滤池',22)
f.d(20.6,0); f.d(16.9,8.9,'o',1); f.d(10.6,12.7,'l'); f.n(24,9.4,4)
X,Y=f.p(20.6,-.9); t(X,Y,'↑ 兽医室',19,'#c48af0'); X,Y=f.p(10.6,14.2); t(X,Y,'↑ 隧道南端',19,'#c48af0')
def im(n,x,y,w,cap):
    b=base64.b64encode(open(f'../real/aq/pa0837_{n}.jpg','rb').read()).decode(); o.append(f'<rect x="{x}" y="{y}" width="{w}" height="330" fill="#efe9da"/><image x="{x+6}" y="{y+6}" width="{w-12}" height="318" href="data:image/jpeg;base64,{b}"/>'); t(x+4,y+360,cap,22,'#cbbd9c','start')
t(60,62,'水族馆　真实图纸 → 游戏地图',46,'#f6ecd4','start')
im('06',60,95,520,'真实：地下层，两排展缸、检修走道、水轮机'); im('05',610,95,520,'真实：泳池大厅和隧道'); im('13',1160,95,520,'真实：蒸汽机房大厅，两翼小房间'); im('27',1710,95,520,'真实：临河立面的拱窗')
y=1500
for i,s in enumerate(('1 从河堤进来。所有的缸都亮着，都是空的','2 值班室：存档，馆务钥匙，《排水次序》','3 触摸池看水位尺 → 兽医室：鱼叉枪，《给下一个兽医》','4 蓄水池：绕过爬行者，从维修工身上拿阀门手轮','5 过滤池 → 隧道南端 → 展厅 → 控制室：装手轮，按水位排水','6 水排干，隧道通到主水箱（控制室那扇门从里面开，是捷径）','7 古斯塔夫：三个排水阀在北、东、西，电网开关在南边高台','8 天桥：收割者伏击，之后进医院')): t(60,y+i*46,s,25,'#f6ecd4','start')
x=60; y=640
for c,n in (('#e0564a','馆务钥匙：兽医室、控制室'),('#7ee0a8','从里面打开的捷径'),('#8d2f25','排水以后、打倒古斯塔夫以后才能开'),('#1f5a5f','水')): o.append(f'<rect x="{x}" y="{y-7}" width="30" height="13" fill="{c}"/>'); t(x+42,y+8,n,24,'#f6ecd4','start'); y+=44
t(60,1965,'底图：Fairmount Waterworks，费城，1812–1911，1911 年起改作市立水族馆。Historic American Engineering Record，Library of Congress，PA-51',20,'#8f8268','start')
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="WenQuanYi Zen Hei,sans-serif" font-weight="700"><rect width="{W}" height="{H}" fill="#14110d"/>{"".join(o+T)}</svg>'
open('aq.html','w').write(f'<!doctype html><meta charset=utf-8><style>body{{margin:0}}</style><div id=a style="width:{W}px">{s}</div>')
