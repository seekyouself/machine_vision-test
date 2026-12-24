# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, 'plan')
from PIL import Image, ImageDraw
import sheet as SH
from sheet import f, thumb, INK, DIM, HOT, WARN, BG, W, H, S
Image.MAX_IMAGE_PIXELS = None
D = '/home/user/machine_vision-test/game/design/黑水市/真实图纸/公寓/'
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
d.text((28, 18), '对照页  公寓  a_win / apt304 / flat / hall / astair　（量完了，两处要您定）', font=f(38), fill=INK)
d.text((28, 70), 'HABS NY-435 斯泰弗森特公寓（纽约东十八街 142 号），第 1 张一楼平面、第 2 张北立面、第 6 张剖面，美国国会图书馆，公有领域', font=f(20), fill=DIM)
d.line([0, 104, W, 104], fill=(70, 68, 64), width=2)
pl = Image.open(D + 'ny0432_01_一楼平面.png').convert('RGB').crop((520, 120, 3900, 2640))
k = 1190 / pl.width; pl = pl.resize((1190, int(pl.height * k)), Image.LANCZOS)
pan = Image.new('RGB', (1190, 980), (250, 249, 245)); pan.paste(pl, (0, (980 - pl.height) // 2))
p = ImageDraw.Draw(pan, 'RGBA'); st = dict(stroke_width=4, stroke_fill=(255, 255, 255))
for x, y, t in ((470, 690, '门厅 9.7×5.1 米\n→ 我们的 hall'), (300, 640, '主楼梯\n→ astair'), (860, 870, '起居室 4.8×4.6\n→ apt304 / flat'), (1010, 560, '卧室 3.1×4.7'), (980, 690, '餐厅 4.7×3.7'), (690, 330, '天井')):
    p.text((x, y), t, font=f(20), fill=(150, 30, 20), anchor='mm', align='center', **st)
p.rectangle([0, 0, 1189, 979], outline=(90, 88, 84), width=2)
im.paste(pan, (28, 124)); d.text((28, 1110), '① 图纸：一楼平面，尺寸是图上标注的英尺换算', font=f(20), fill=DIM)
for i, (n, cap) in enumerate((('a_win1', 'a_win1（总监督定的另一张基准）：走廊 2.3 米宽，层高 2.75 米'),
                              ('apt304_1', 'apt304 艾琳的家：6.8×5.4 米，层高 2.70 米'),
                              ('astair1', 'astair 楼梯间：6.4×6.4 米'))):
    thumb(f'{S}/pv/{n}.png', (1250, 124 + i * 330, 530, 262), cap, d, im)
d.text((1250, 1110), '② 现状', font=f(20), fill=DIM)
d.text((1800, 118), '③ 图纸 ／ 我们建的', font=f(20), fill=DIM)
y = 152
for a, b in (('层高 一楼到二楼', '3.62 米 ／ 2.70 米'), ('层高 二楼到三楼', '3.96 米 ／ 2.75 米'), ('门厅', '9.7×5.1 米 ／ hall 14.0×2.2'),
             ('走廊净宽', '约 1.5 米 ／ a_win 2.3 米'), ('起居室', '4.75×4.62 ／ apt304 6.8×5.4'), ('卧室', '3.12×4.67 ／ —'),
             ('餐厅', '4.67×3.66 ／ —'), ('图书室', '3.07×4.62 ／ —'), ('楼梯间', '约 4.8×5.1 ／ astair 6.4×6.4'),
             ('外墙', '砖墙、石腰线、石檐口、铜檐沟、石板芒萨屋顶'), ('天井', '三个，最深 16.7 米')):
    d.line([1800, y - 6, W - 20, y - 6], fill=(60, 58, 54))
    d.text((1806, y), a, font=f(20), fill=INK), d.text((1806, y + 25), b, font=f(18), fill=DIM); y += 58
d.line([0, 1140, W, 1140], fill=(70, 68, 64), width=2)
ty = 1156
for l in ['这套图原来只存了一张北立面（文件名写的是“一楼”，其实是立面，我已改名）。我把这份测绘的六张全取回来了，',
          '第 1 张就是真的一楼平面，有全套英尺标注，所以公寓第一次有了可以照着量的底图。新存进 真实图纸/公寓/：',
          '　ny0432_01_一楼平面.png　ny0432_02_北立面.png（原文件改名）　ny0432_06_剖面和天井立面.png',
          '',
          '！两处要您定，我都先不动：',
          '一　层高。图纸一楼到二楼 3.62 米、二楼到三楼 3.96 米；我们整栋是 2.70–2.75 米，矮了将近一米。',
          '　 改成净高 3.35 米，整栋会一下子像 1880 年代的纽约公寓，而不是现代单元房。但 a_win1 是基准画面，',
          '　 走廊变高，这张一定会变。要不要改？改的话 a_win 要不要跟着改，还是整栋改、只有 a_win 保持 2.75？',
          '二　走廊宽。图纸的公共走廊只有约 1.5 米，我们的 a_win 是 2.3 米。按图纸收窄会更压抑，',
          '　 但会破掉基准画面，而且低于我们自己定的“走廊净宽不低于 1.8 米”。我的意见是保留 2.3 米，这一条就照我们的规矩。',
          '',
          '不用您定、我接着做的：apt304 和 flat 收到图纸的起居室尺寸一带（4.75×4.62 米，现在 6.8×5.4），',
          'hall 的门厅按图纸做成一头宽一头窄（现在是一条等宽的走廊），astair 收到 4.8×5.1 米。这三间都不是基准。']:
    d.text((28, ty), l, font=f(21), fill=WARN if l.startswith('！') else INK); ty += 28
im.save(f'{S}/plan/sheet/公寓_对照页.png'); print(f'{S}/plan/sheet/公寓_对照页.png')
