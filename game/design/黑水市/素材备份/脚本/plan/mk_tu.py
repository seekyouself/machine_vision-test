# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, 'plan')
from PIL import Image, ImageDraw
import sheet as SH
from sheet import f, thumb, INK, DIM, HOT, WARN, BG, W, H, S
Image.MAX_IMAGE_PIXELS = None
SB = '/home/user/machine_vision-test/game/design/黑水市/真实图纸/街区/'
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
d.text((28, 18), '对照页  tramhill / underpass  电车坡和桥洞街　（图上有什么、没有什么）', font=f(38), fill=INK)
d.text((28, 70), '底图：圣迭戈 1921 年桑伯恩火灾保险图第 45 张（海关和邮局、煤气厂、木料场），美国国会图书馆，公有领域', font=f(20), fill=DIM)
d.line([0, 104, W, 104], fill=(70, 68, 64), width=2)
base = Image.open(SB + 'sanborn1921_45_海关和邮局.png').convert('RGB').crop((1300, 1500, 2080, 2450))
k = 1190 / base.width; base = base.resize((1190, int(base.height * k)), Image.LANCZOS)
pan = Image.new('RGB', (1190, 980), (250, 249, 245)); pan.paste(base, (0, 0))
p = ImageDraw.Draw(pan, 'RGBA'); st = dict(stroke_width=4, stroke_fill=(255, 255, 255))
for x, y, t in ((430, 120, '海关兼邮局 723\n（我们的老海关大厅）'), (430, 640, '木料场'), (300, 830, '煤气厂 铸造 蒸馏\n→ 电车坡下面是这种地方'), (250, 560, '汽车货运场')):
    p.text((x, y), t, font=f(21), fill=(150, 30, 20), anchor='mm', align='center', **st)
p.rectangle([0, 0, 1189, 979], outline=(90, 88, 84), width=2)
im.paste(pan, (28, 124)); d.text((28, 1110), '① 图纸：电车坡通到的下城是这一片——木料场、煤气厂、铸造、汽车货运场', font=f(20), fill=DIM)
for i, (n, cap) in enumerate((('tramhill2', 'tramhill2：电车、湿石板路、沿街招牌。这一张不弱，别动'),
                              ('underpass1', 'underpass1：桥洞下，混凝土面偏素'),
                              ('underpass3', 'underpass3：公园门口，天色和地面都平'))):
    thumb(f'{S}/pv/{n}.png', (1250, 124 + i * 330, 530, 262), cap, d, im)
d.text((1250, 1110), '② 现状：九张都过了亮度，underpass 的毛病是表面太素', font=f(20), fill=DIM)
d.text((1800, 118), '③ 图纸给得了的 ／ 给不了的', font=f(20), fill=DIM)
y = 152
for a, b in (('横街宽', '80 英尺 ＝ 24.4 米'), ('联合街宽', '75 英尺 ＝ 22.9 米'), ('街区', '300 英尺 ＝ 91.4 米'),
             ('tramhill 现在', '9.6 米宽 × 24.7 米'), ('underpass 现在', '18.7 × 8.6 米'),
             ('下城的用地', '木料场、煤气厂、铸造、蒸馏、汽车车身厂'), ('运输建筑', '第 46 张：联合长途车站，车库停 80 辆'),
             ('电车线', '！三张图上都没有'), ('高架桥 / 桥洞', '！三张图上都没有'), ('坡道', '！图上是平地，没有坡')):
    d.line([1800, y - 6, W - 20, y - 6], fill=(60, 58, 54))
    c = WARN if b.startswith('！') else DIM
    d.text((1806, y), a, font=f(20), fill=INK), d.text((1806, y + 25), b, font=f(18), fill=c); y += 60
d.line([0, 1140, W, 1140], fill=(70, 68, 64), width=2)
ty = 1156
for l in ['！先说清楚来源：这三张桑伯恩图上没有电车线、没有高架桥、也没有坡。电车坡和桥洞街的“形”不是从图纸来的，',
          '是我们自己的设计。图纸能给的只有三样，我都按这三样核了：街宽、街区尺寸、以及坡底下那一片是什么地方。',
          '',
          '一　宽度。横街 24.4 米、联合街 22.9 米；我们的电车坡 9.6 米、桥洞街 8.6 米。和坎纳里街是同一个问题，',
          '　 而且电车坡直接接着坎纳里街，两条的宽窄必须一致。所以这两间我等街道方案（甲／乙／丙）定了再一起改，',
          '　 您选乙的话，它们的人行道同样从 2.5 加宽到 4.6 米，车行道不动。',
          '二　坡底的去处。图纸第 45 张画得很清楚：木料场、煤气厂（带铸造和蒸馏）、汽车货运场、汽车车身厂。',
          '　 这正是电车坡应该通向的那种下城，现在坡底的招牌和建筑可以照这几样换成中文的“木料场”“煤气厂”“货运场”。',
          '　 这一条不碰尺寸，等您点头我就做。',
          '三　tramhill 这几张本身不弱（电车、湿石板、层层招牌），我不打算动它的光和材质。',
          '　 underpass 的毛病是混凝土面太素、公园门口那张天地都平——这个和图纸无关，是材质和机位，我可以直接做。']:
    d.text((28, ty), l, font=f(21), fill=WARN if l.startswith('！') else INK); ty += 28
im.save(f'{S}/plan/sheet/电车坡桥洞_对照页.png'); print(f'{S}/plan/sheet/电车坡桥洞_对照页.png')
