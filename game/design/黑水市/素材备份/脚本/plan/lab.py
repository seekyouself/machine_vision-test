import base64
W,H=2300,2050; o=[];T=[];K={'蓝':'#5aa9e6','红':'#e0564a','金':'#f0b548'}
HUB,COR,RM,SAFE,BOSS='#8a5f1c','#5b5244','#2f5168','#6a4a78','#74352c'; S=27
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
import math
f=F(720,1090,'','')
o.clear(); T.clear()
t(60,70,'病毒实验室　分区图',46,'#f6ecd4','start'); t(60,112,'四级负压实验室的做法：人只能一道一道往里走，气压一道比一道低，废水往下一层走',24,'#cbbd9c','start')
def ln(a,b,c='#5b5244',w=62): X,Y=f.p(*a); P,Q=f.p(*b); o.append(f'<path d="M{X} {Y}L{P} {Q}" stroke="#0d0b08" stroke-width="{w+10}"/><path d="M{X} {Y}L{P} {Q}" stroke="{c}" stroke-width="{w}"/>')
k=math.tan(math.pi/8)*8.4
ln((0,8),(0,10)); ln((-5.5,5.5),(-9.5,9.6)); ln((5.5,5.5),(9.6,8.2)); ln((-8,0),(-10,0)); ln((-5.6,-5.6),(-7.2,-9)); ln((0,-8),(0,-9)); ln((1.8,-13.3),(1.8,-17)); ln((-12.9,-18),(-12.4,-18)); 
f.poly([(-k,-8.4),(k,-8.4),(8.4,-k),(8.4,k),(k,8.4),(-k,8.4),(-8.4,k),(-8.4,-k)],HUB)
X,Y=f.p(0,0); o.append(f'<circle cx="{X}" cy="{Y}" r="{5.4*S}" fill="#0c0a08" stroke="#b89a5a" stroke-width="4"/>'); t(X,Y-4,'中央竖井（枢纽）',28); t(X,Y+26,'往下五层',20,'#a89a7c')
f.r(-3.6,21.8,3.6,26.6,'升降梯/卸货口',COR); f.r(-1.6,16.6,1.6,21.8,'化学/淋浴',COR,19); f.r(-4,9.2,4,16.6,'气闸大厅/四个按钮')
f.r(-21.2,7.4,-9.4,15.2,'接待厅和餐厅/瓶装水 · 意见簿'); f.r(9.4,4.4,17.2,11.8,'克莱因套间/存档 · 红卡',SAFE)
f.r(-24.8,-1.3,-9.2,6.5,'样本冷库/三排试管 · K 原液'); f.r(-24.9,-19.5,-13.1,-1.5,'培养槽大厅/四根灯柱 · 409 号')
f.r(-12.8,-16.2,-5.6,-8.8,'正压服/更衣室'); f.r(-4.5,-13.5,9.3,-8.7,'总控监控室/23:12 报警 · 撤离名单'); f.r(-12.6,-27.5,7.2,-16.7,'四级负压实验舱/三只旋钮 · 分析仪 · 金卡')
f.r(-3,-26.4,3.5,-22.6,'内舱 −75',BOSS,19)
f.st(9.6,-12.6,13.4,-9.8); a=f.p(11.5,-13.4); t(a[0],a[1],'下到负三层',20,'#c48af0')
f.d(0,26.6,'o'); f.d(0,16.6); f.d(0,8.7,'蓝'); f.d(-9.4,9.6,'o',1); f.d(9.4,8,'o',1); f.d(-9.1,0,'l',1); f.d(-6.5,-8.8,'蓝'); f.d(0,-8.6,'红'); f.d(-12.95,-12,'o',1); f.d(-17,-1.4,'红'); f.d(-12.85,-18,'红',1); f.d(1.8,-13.5,'l'); f.d(9.45,-11,'金',1)
# lower floor
S=22
g=F(1500,1130,'',''); t(1500,1035,'负三层',34,'#f0b548','start'); t(1624,1035,'废水和首领。实际在上一层的正下方',21,'#cbbd9c','start')
g.r(0,0,16,8,'废水灭活罐/旁通阀 · 排放记录'); g.r(4.5,8.4,18.5,21.4,'兵器测试舱/首领：凯恩',BOSS) ; g.r(-6.5,21.8,16,29.6-1,'撤离轨道站台/首领 · 出口',BOSS)
g.st(.3,-2.7,3.3,-.2); g.d(1.8,-.05); g.d(11.5,8.2,'o'); g.d(6.6,21.6,'l')

y=250
for s in ('1 坐升降梯下来，走过化学淋浴','2 按四个按钮：关门、冲淋、排净、开门','3 竖井是枢纽，蓝卡先开更衣室','4 克莱因套间存档，输 2210，拿红卡','5 更衣室 → 培养槽 → 冷库，拿 K 原液','6 冷库从里面开门，回到竖井（捷径）','7 培养槽 → 负压舱，调三只旋钮，拿金卡','8 从负压舱直接进总控，见到凯恩','9 金卡开门，下到负三层'): t(1500,y,s,25,'#f6ecd4','start'); y+=44
y+=14
for q,n in (('蓝','蓝卡'),('红','红卡'),('金','金卡')): T.append(f'<circle cx="1514" cy="{y}" r="14" fill="{K[q]}" stroke="#0d0b08" stroke-width="3"/>'); t(1542,y+8,n,24,'#f6ecd4','start'); y+=42
o.append(f'<rect x="1500" y="{y-7}" width="30" height="13" fill="#7ee0a8"/>'); t(1542,y+8,'从里面打开的捷径',24,'#f6ecd4','start')
t(60,2015,'依据：美国 CDC / NIH《微生物和生物医学实验室生物安全》里正压服四级实验室的进入次序（更衣 → 正压服 → 化学淋浴 → 实验舱）。没有用任何一栋真实建筑的图纸。',20,'#8f8268','start')
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="WenQuanYi Zen Hei,sans-serif" font-weight="700"><rect width="{W}" height="{H}" fill="#14110d"/>{"".join(o+T)}</svg>'
open('plan_lab.html','w').write(f'<!doctype html><meta charset=utf-8><style>body{{margin:0}}</style><div id=a style="width:{W}px">{s}</div>')
