# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, 'plan')
from PIL import Image, ImageDraw
import sheet as SH
from sheet import f, thumb, INK, DIM, HOT, WARN, BG, W, H, S
Image.MAX_IMAGE_PIXELS = None
SB = '/home/user/machine_vision-test/game/design/黑水市/真实图纸/街区/sanborn1921_27_旅馆街区.png'
K = 1.995 / 0.3048                                       # px per metre on the atlas, from the hotel block's 200 ft frontage
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
d.text((28, 18), '对照页  street / alley  坎纳里街和后巷　（先给您看数，再动手）', font=f(40), fill=INK)
d.text((28, 72), '底图：圣迭戈 1921 年桑伯恩火灾保险图第 27 张，美国国会图书馆，公有领域　｜　比例由旅馆街区 200 英尺临街面定出：1 米 = 6.55 像素', font=f(20), fill=DIM)
d.line([0, 104, W, 104], fill=(70, 68, 64), width=2)
# ---- the atlas crop: Broadway and the hotel block
base = Image.open(SB).convert('RGB').crop((1330, 1480, 2080, 2000))
sc = 1190 / base.width
base = base.resize((1190, int(base.height * sc)), Image.LANCZOS)
pan = Image.new('RGB', (1190, 980), (250, 249, 245)); pan.paste(base, (0, 40))
p = ImageDraw.Draw(pan, 'RGBA')
Y0, Y1 = 40 + (1778 - 1480) * sc, 40 + (1529 - 1480) * sc
p.rectangle([0, Y1, 1190, Y0], fill=(226, 86, 60, 30))
p.line([30, Y1, 30, Y0], fill=HOT, width=4), p.line([18, Y1, 42, Y1], fill=HOT, width=4), p.line([18, Y0, 42, Y0], fill=HOT, width=4)
st = dict(stroke_width=4, stroke_fill=(255, 255, 255))
p.text((48, (Y0 + Y1) / 2), '百老汇大街 125 英尺 ＝ 38.1 米', font=f(27), fill=(150, 30, 20), anchor='lm', **st)
p.text((48, (Y0 + Y1) / 2 + 34), '我们的坎纳里街现在只有 13.0 米', font=f(24), fill=(150, 30, 20), anchor='lm', **st)
g = 40 + (1778 - 1480) * sc
p.line([(1444 - 1330) * sc, g + 8, (1843 - 1330) * sc, g + 8], fill=(20, 110, 60), width=4)
p.text((((1444 + 1843) / 2 - 1330) * sc, g + 16), '旅馆街区临街 200 英尺 ＝ 61.0 米（我们 23.1 米）', font=f(25), fill=(10, 80, 40), anchor='ma', **st)
for x, lab in ((1456, '汽车行\n→ 公寓门'), (1560, '旅馆门厅\n→ hotel'), (1640, '餐馆\n→ diner'), (1700, '船具\n→ drug'), (1762, '油漆'), (1820, '机油')):
    u = (x - 1330) * sc
    p.line([u, g, u, g - 26], fill=(40, 90, 170), width=3)
    p.text((u, g - 30), lab, font=f(19), fill=(20, 40, 90), anchor='md', align='center', **st)
p.rectangle([24, 942, 24 + 5 * K * sc, 952], fill=(20, 20, 20)), p.text((24, 916), '5 米', font=f(22), fill=(20, 20, 20), **st)
p.rectangle([0, 0, 1189, 979], outline=(90, 88, 84), width=2)
im.paste(pan, (28, 124)); d.text((28, 1110), '① 图纸：红＝百老汇大街的真实宽度，绿＝旅馆街区的临街长度，蓝＝沿街店面的次序（和我们的门一一对上）', font=f(20), fill=DIM)
# ---- the two benchmark frames
for i, (n, cap) in enumerate((('alley2', 'alley2（总监督定的基准）：湿沥青、砖的泛碱、层层纵深'),
                              ('street', 'street：13 米的街谷，对面的霓虹和火光照得到近处的地面'),
                              ('corner', 'corner：三层纵深——前景车、中景路障、背景招牌'))):
    thumb(f'{S}/pv/{n}.png', (1250, 124 + i * 330, 530, 262), cap, d, im)
d.text((1250, 1110), '② 现状：这两张是全局的画面基准，不能做坏', font=f(20), fill=DIM)
# ---- the numbers
d.text((1800, 120), '③ 量出来的差距（图纸 ／ 现在）', font=f(20), fill=DIM)
y = 158
for a, b in (('百老汇大街 总宽', '38.1 米 ／ 13.0 米'), ('　人行道', '4.6 米 ／ 2.5 米'), ('　车行道', '29.0 米 ／ 8.0 米'),
             ('街区临街长', '61.0 米 ／ 23.1 米'), ('街区进深', '91.4 米 ／ 做了一段'), ('中间小巷', '6.1 米 ／ 4.8 米（最接近）'),
             ('沿街店面数', '6 间 ／ 4 间'), ('店面次序', '完全一致：汽车行·旅馆·餐馆·船具'), ('四扇门对位', '全部落在自己的店面里')):
    d.line([1800, y - 6, W - 20, y - 6], fill=(60, 58, 54))
    d.text((1806, y), a, font=f(21), fill=INK), d.text((1806, y + 26), b, font=f(19), fill=DIM); y += 62
d.line([0, 1140, W, 1140], fill=(70, 68, 64), width=2)
ty = 1156
for l in ['！这一页先不动手，请您定。把街做成图纸的 38.1 米，等于把街谷拆成一条大马路：',
          '对面的霓虹和火光会退到三倍远，湿地面接不到对面的光，alley2 和 street 这两张基准画面会明显变平。',
          '这正是您说的“重建会把它做平就保留旧的”那一种情况，所以我先停下来报数。',
          '',
          '三个办法，我推荐第二个：',
          '甲 照图纸做足 38.1 米。最忠实，但基准画面肯定变平，路上的公共汽车、路障、车祸会浮在空地里。',
          '乙 车行道不动（8 米），人行道按图纸从 2.5 米加宽到 4.6 米，总宽 13.0 → 17.2 米。',
          '　 玩家走的就是人行道，这条最有感觉；街谷还在，基准画面基本不变。店面次序和门位全部不动。',
          '丙 全部不动，只在文档里写明“坎纳里街是百老汇大街的压缩版”。',
          '另外一处可以顺手改对的：店面宽度的比例。图纸上旅馆门厅和汽车行各占两个门牌、餐馆和船具各占一个；',
          '我们现在是餐馆 9 米最宽、旅馆 7 米。按图纸应当是公寓和旅馆宽、餐馆和药店窄。这个改动不碰街的尺寸。']:
    d.text((28, ty), l, font=f(21), fill=WARN if l.startswith('！') else INK); ty += 29
im.save(f'{S}/plan/sheet/street_对照页.png'); print(f'{S}/plan/sheet/street_对照页.png')
