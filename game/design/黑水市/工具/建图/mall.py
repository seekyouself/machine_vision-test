import base64
W,H=2300,2050; o=[];T=[];K={'保':'#e0564a','员':'#5aa9e6','密':'#c48af0'}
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
# 1F
f=F(60,560,'一楼','下层街。玩家从左下的卸货区进来')
f.r(0,0,115,98,'百货大厅'); f.r(0,98,65,177,'正门/堵死',COR); f.r(0,177,115,310,'卸货区',COR)
f.r(135,15,245,98,'药房'); f.r(245,15,355,98,'五金店'); f.r(355,45,382,98,'货/梯',COR,18); f.r(382,45,520,98,'玩具店')
f.poly([(65,98),(520,98),(548,115),(560,137),(548,160),(520,177),(65,177)],HUB,'中庭（枢纽）',(265,137),30)
f.r(115,177,190,240,'监控室/存档',SAFE,19); f.r(190,177,340,215,'钟表店'); f.r(340,177,518,215,'书店')
f.poly([(115,240),(190,240),(190,215),(518,215),(518,240),(330,240),(330,265),(115,265)],COR,'员工通道',(250,241))
f.st(440,118,505,157); f.st(85,122,115,154); f.shut(340,98,177); f.st(150,244,180,262)
f.d(0,265,'o',1); f.d(115,252,'o',1); f.d(150,240); f.d(150,177); f.d(450,215); f.d(450,177); f.d(90,98); f.d(190,98); f.d(300,98,'保'); f.d(368,98); f.d(450,98); f.d(240,215); f.d(240,177,'l'); f.d(65,137,'x',1)
f.n(-2,290,1); f.n(178,228,2); f.n(505,203,3); f.n(340,56,5)
# 2F
f=F(1190,560,'二楼','上层街。回廊绕中庭一圈，中间有桥')
f.r(0,0,115,98,'美食广场'); f.r(0,98,65,177,'后厨/冷库',RM,18); f.r(0,177,115,310,'餐厅包间','#211d18',18)
f.r(135,15,355,98,'服装店（假人）'); f.r(355,45,382,98,'货/梯',COR,18); f.r(382,45,545,98,'音像店')
ring(f); a=f.p(300,137); f.r(290,98,304,177,'',COR); t(a[0]-120,a[1]+8,'中庭上空',20,'#a89a7c')
f.r(135,177,235,265,'照相馆'); f.r(235,177,290,265,'暗房',RM,19); f.r(290,177,350,240,'洗手间',RM,18); f.r(350,177,545,240,'员工通道/楼梯间',COR)
f.poly(EB,HUB,'连廊大厅/上层街大门',(615,180),22); f.st(440,120,500,155); f.st(110,122,135,153); f.st(500,205,535,232)
f.d(90,98,'员'); f.d(35,98); f.d(65,137,'l',1); f.d(240,98); f.d(368,98); f.d(460,98); f.d(185,177); f.d(235,220,'o',1); f.d(320,177); f.d(450,177,'l'); f.d(545,137,'o',1); f.d(662,210,'x',1); f.d(650,77,'密')
X,Y=f.p(635,38); t(X,Y,'空中连廊→电视台',21,'#c48af0'); f.n(400,137,4); f.n(277,190,5); f.n(12,110,8); f.n(630,95,9)
# 3F
f=F(60,1200,'三楼','避难所和影院。整层是一个大环')
f.poly([(0,0),(115,0),(115,98),(65,98),(65,177),(0,177)],RM,'街机厅',(52,55)); f.r(0,177,115,310,'经理办公室')
f.r(135,15,355,98,'避难所床位'); f.r(355,45,382,98,'货/梯',COR,18); f.r(382,45,545,98,'大厅售票处')
ring(f); a=f.p(300,137); t(a[0],a[1]+8,'中庭上空',20,'#a89a7c')
f.r(135,177,290,265,'抽血站（公司）',BOSS); f.r(290,177,370,240,'隔离间',RM,19); f.r(370,177,545,240,'员工通道/楼梯间',COR)
f.poly(EB,RM,'影院',(640,170),30); f.poly([(545,240),(545,280),(615,312),(645,247),(580,217)],RM,'放映室',(596,262),19); f.st(500,205,535,232)
f.d(90,177); f.d(115,120,'o',1) if 0 else None; f.d(65,137,'o',1) if 0 else None
f.d(65,137,'o',1); f.d(90,177,'保'); f.d(240,98); f.d(368,98); f.d(460,98); f.d(210,177); f.d(290,215,'l',1); f.d(330,177,'员') ; f.d(450,177); f.d(545,137,'o',1); f.d(545,225,'员',1); f.d(612,232,'l')
f.n(15,195,7); f.n(560,285,7)
# B1
f=F(1190,1200,'地下一层','后勤区。没有灯，恢复供电前要摸黑走')
f.r(115,177,190,265,'楼梯间',COR,18); f.r(190,177,545,215,'后勤走廊',COR); f.r(135,60,290,177,'配电室'); f.r(290,60,355,177,'工具间',RM,19); f.r(355,60,400,177,'货梯',COR,18); f.r(400,60,545,177,'垃圾压缩站'); f.r(290,215,420,290,'锅炉房'); f.r(420,215,545,290,'冷冻仓库')
f.st(140,235,175,258); f.d(190,196,'o',1); f.d(240,177); f.d(320,177,'保'); f.d(377,177); f.d(470,177,'员'); f.d(350,215); f.d(480,215); f.d(420,255,'l',1); f.n(160,85,6)
# strips
def im(n,x,y,w,cap):
    b=base64.b64encode(open(f'../real/s{n}.png','rb').read()).decode(); o.append(f'<rect x="{x}" y="{y}" width="{w}" height="250" fill="#efe9da"/><image x="{x+8}" y="{y+6}" width="{w-16}" height="238" href="data:image/png;base64,{b}"/>'); t(x+4,y+282,cap,22,'#cbbd9c','start')
t(60,62,'购物中心　真实图纸 → 游戏地图',46,'#f6ecd4','start')
im(1,60,95,520,'真实：下层街面'); im(2,610,95,520,'真实：上层街面'); im(3,1160,95,520,'真实：二楼'); im(4,1710,95,520,'真实：三、四楼')
y=1755
for i,s in enumerate(('1 剪开铁链，从卸货区进来','2 监控室：存档，从监视器看到各层的怪物','3 员工通道绕到书店背后，升起卷帘，中庭打通','4 走大台阶上二楼，过桥，发现连廊要两把密钥','5 暗房找到保安钥匙，开五金店拿保险丝','6 地下配电室恢复供电，货梯可用','7 坐货梯上三楼：经理室拿员工卡，放映室拿第一把密钥','8 刷卡进美食广场，后厨冷库拿第二把密钥','9 收割者撞破天窗落进中庭，沿捷径逃到连廊')): t(60+(i//5)*600,y+(i%5)*44,s,25,'#f6ecd4','start')
x=1400; y=1745
for k,n in (('保','保安钥匙：五金店、经理办公室、地下工具间'),('员','员工卡：美食广场、隔离间、放映室、压缩站'),('密','两把电子密钥：空中连廊')): T.append(f'<circle cx="{x+14}" cy="{y}" r="15" fill="{K[k]}"/><text x="{x+14}" y="{y+6}" font-size="17" text-anchor="middle" fill="#14110d">{k}</text>'); t(x+42,y+8,n,24,'#f6ecd4','start'); y+=44
for c,n in (('#7ee0a8','从里面打开的捷径、卷帘'),('#8d2f25','从外面锁死的大门'),('#d8c9a4','楼梯')): o.append(f'<rect x="{x}" y="{y-7}" width="30" height="13" fill="{c}"/>'); t(x+42,y+8,n,24,'#f6ecd4','start'); y+=44
t(60,2015,'底图：The Cleveland Arcade（1890），Historic American Buildings Survey，Library of Congress，OH-2119',20,'#8f8268','start')
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="WenQuanYi Zen Hei,sans-serif" font-weight="700"><rect width="{W}" height="{H}" fill="#14110d"/>{"".join(o+T)}</svg>'
open('plan2.html','w').write(f'<!doctype html><meta charset=utf-8><style>body{{margin:0}}</style><div id=a style="width:{W}px">{s}</div>')
