from PIL import Image,ImageDraw,ImageFont
import math
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',s)
im=Image.new('RGB',(1900,1290),(20,22,24)); d=ImageDraw.Draw(im); K=8.5            # px per metre
R,B,G,Y,C,X=(176,70,62),(58,110,160),(70,140,96),(150,124,62),(44,128,128),(74,76,80)
O=(1130,1050); a=math.radians(-32)
def P(u,v): return (O[0]+K*(u*math.cos(a)-v*math.sin(a)), O[1]+K*(u*math.sin(a)+v*math.cos(a)))   # u to the right along the rungs, v down the long drift
def rect(u0,v0,u1,v1,c,new=False):
    q=[P(u0,v0),P(u1,v0),P(u1,v1),P(u0,v1)]; d.polygon(q,fill=c); d.line(q+[q[0]],fill=(236,200,90) if new else (215,215,210),width=4 if new else 2)
def circ(u,v,r,c,new=False): x,y=P(u,v); r*=K; d.ellipse([x-r,y-r,x+r,y+r],fill=c,outline=(236,200,90) if new else (215,215,210),width=4 if new else 2)
def t(u,v,s,z=19,col=(245,243,236),dx=0,dy=0): x,y=P(u,v); d.multiline_text((x+dx,y+dy),s,font=F(z),fill=col,anchor='mm',align='center',stroke_width=2,stroke_fill=(20,22,24),spacing=2)
# tunnels first (new)
rect(-2.2,-62,2.2,-3,Y,1); rect(2.2,-62,62,-58,Y,1); rect(58,-58,62,-14,Y,1)
rect(2.2,-14,58,-10,Y,1)
# rooms
circ(0,3.5,7.5,B); t(0,3.5,'中央竖井\n（岔口）')
rect(8,1,22,8,G); t(15,4.5,'气闸 化学淋浴'); rect(22.5,.5,32,8.5,X); t(27,4.5,'巨型升降梯\n（医院地下）',16)
rect(1,12,13,20,G); t(7,16,'接待厅 食堂'); rect(-9,12,0,18,G); t(-4.5,15,'克莱因\n套间',17)
rect(6,-23,17,-14.6,G); t(11.5,-18.8,'正压服\n更衣室',17)
rect(19,-34,41,-24,R); t(30,-29,'四级负压实验舱'); rect(22,-22,34,-14.6,B); t(28,-18.3,'样本冷库')
rect(43,-26,56,-14.6,B); t(49.5,-20.3,'总控室\n两层穹顶',17)
rect(-9,-78,9,-62.6,R); t(0,-70.3,'培养槽大厅\n18×15 米 高 12 米')
circ(66,-66,8.5,R); t(66,-66,'兵器测试舱\n（首领）')
rect(62.6,-34,74,-22,B); t(68.3,-28,'废水\n设备层',18)
rect(76,-72,104,-65,R); t(90,-68.5,'撤离轨道站台（首领）'); d.line([P(74.5,-67),P(76,-68.5)],fill=(215,215,210),width=8)
circ(-27.5,-18,11,C,1); t(-27,-18,'导弹井\n直径 22 米\n47 米深',18); rect(-16.6,-20,-2.2,-16,Y,1)
t(0,-38,'主巷道\n约 55 米',18,(255,232,150)); t(34,-60,'后巷道：灯坏、积水',18,(255,232,150)); t(60,-42,'东巷道',18,(255,232,150)); t(12,-12,'横巷',17,(255,232,150))
d.text((26,20),'地下实验室新平面（第一稿）',font=F(34),fill=(240,236,225)); d.text((26,64),'骨架照 SNOLAB：加拿大，真实的两公里深地下洁净实验室。红=战斗  蓝=探索  绿=安全  黄框=新增',font=F(19),fill=(180,178,170))
n=['从真实实验室借来的：','1 唯一的入口：脏区 → 淋浴更衣 → 净区','2 一个岔口分三路：生活区、井、实验区','3 实验室排成“梯子”：两排房间，中间横巷相连','4 大厅和圆井放在最远端','5 巷道绕成一圈，走到底能从另一头回来','6 每段之间有风门，一道开一道才关','','游戏需要改的：','· 真实巷道约 67 米，缩到 55 米','· 我们是关住病毒，所以越往里气压越低','· 现有 12 间房都保留，钥匙顺序不变','· 新做：三条巷道、一条横巷、导弹井','· 总控室改成两层穹顶（泰坦基地的做法）']
for i,s in enumerate(n): d.text((26,130+i*31),s,font=F(20),fill=(240,205,120) if s.endswith('：') else (214,211,203))
d.line([(1640,1230),(1640+10*K,1230)],fill='white',width=4); d.text((1640,1200),'10 米',font=F(18),fill='white')
s0=Image.open('tst/sno.png'); s0.thumbnail((470,470)); im.paste(s0,(26,770)); d.text((26,738),'真实平面：SNOLAB（arXiv 2308.12253 图 1，仅供对照）',font=F(17),fill=(180,178,170))
im.save('tst/labplan_cmp.png')
