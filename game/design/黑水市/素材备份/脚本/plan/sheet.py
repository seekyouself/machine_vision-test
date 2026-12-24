# -*- coding: utf-8 -*-
"""对照页 generator: real-drawing crop (metres) + reference photos + placement list + current frames."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from xform import X, Z, MPX

S   = '/tmp/claude-0/s/546979038065/scratchpad'
G   = '/home/user/machine_vision-test/game'
D   = G + '/design/黑水市'
FT  = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
f   = lambda s: ImageFont.truetype(FT, s)
BG, INK, DIM, HOT, OK, WARN = (22,22,24), (238,233,222), (150,148,142), (226,86,60), (118,186,128), (228,176,72)
W, H = 2400, 1640

def room_json(rid):
    return json.load(open(f'{D}/房间/{rid}.json'))

def crop_plan(shell, doors, pad=2.4, size=(1190, 980), extra=()):
    """shell = (x0,z0,x1,z1) game metres. Returns the real drawing crop with the room marked."""
    base = Image.open(f'{S}/tst/all.png').convert('RGB')
    x0,z0,x1,z1 = shell
    px0,py0,px1,py1 = X(x0)-pad*MPX, Z(z0)-pad*MPX, X(x1)+pad*MPX, Z(z1)+pad*MPX
    c = base.crop((int(px0),int(py0),int(px1),int(py1)))
    k = min(size[0]/c.width, size[1]/c.height)
    c = c.resize((int(c.width*k), int(c.height*k)), Image.LANCZOS)
    im = Image.new('RGB', size, (250,249,245)); im.paste(c, ((size[0]-c.width)//2, (size[1]-c.height)//2))
    ox, oy = (size[0]-c.width)//2 - px0*k, (size[1]-c.height)//2 - py0*k
    P = lambda x,z: (X(x)*k+ox, Z(z)*k+oy)
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([*P(x0,z0), *P(x1,z1)], outline=HOT, width=4)
    d.rectangle([*P(x0,z0), *P(x1,z1)], fill=(226,86,60,28))
    # dimension lines
    a,b = P(x0,z0), P(x1,z1)
    d.line([a[0], b[1]+26, b[0], b[1]+26], fill=HOT, width=3)
    d.text(((a[0]+b[0])/2, b[1]+34), f'墙内 {x1-x0:.1f} 米', font=f(26), fill=(150,30,20), anchor='ma', stroke_width=4, stroke_fill=(255,255,255))
    d.line([b[0]+26, a[1], b[0]+26, b[1]], fill=HOT, width=3)
    d.text((b[0]+34, (a[1]+b[1])/2), f'墙内 {z1-z0:.1f} 米', font=f(26), fill=(150,30,20), anchor='lm', stroke_width=4, stroke_fill=(255,255,255))
    for dr in doors:
        q = P(dr['x'], dr['z']); r = 9
        d.ellipse([q[0]-r,q[1]-r,q[0]+r,q[1]+r], fill=(250,210,60), outline=(90,60,0), width=2)
        d.text((q[0]+13,q[1]-11), f"{dr['to']} {dr.get('w',1.1)}米", font=f(17), fill=(40,40,40), stroke_width=3, stroke_fill=(255,255,255))
    for (ex, ez, lab, col) in extra:                     # columns / beams / level marks
        q = P(ex, ez)
        d.ellipse([q[0]-6,q[1]-6,q[0]+6,q[1]+6], fill=col)
        if lab: d.text((q[0]+10,q[1]+4), lab, font=f(17), fill=(20,20,20), stroke_width=3, stroke_fill=(255,255,255))
    d.rectangle([0,0,size[0]-1,size[1]-1], outline=(90,88,84), width=2)
    # scale bar: 5 m
    bx, by = 24, size[1]-34
    d.rectangle([bx,by,bx+5*MPX*k,by+10], fill=(30,30,30)); d.text((bx, by-26), '5 米', font=f(22), fill=(20,20,20), stroke_width=3, stroke_fill=(255,255,255))
    return im

def thumb(p, box, cap, d, im, fs=19):
    x,y,w,h = box
    try: t = Image.open(p).convert('RGB')
    except Exception:
        d.rectangle([x,y,x+w,y+h], outline=DIM); d.text((x+8,y+8), '缺图 '+os.path.basename(p), font=f(fs), fill=WARN); return
    k = max(w/t.width, h/t.height); t = t.resize((int(t.width*k)+1, int(t.height*k)+1), Image.LANCZOS)
    t = t.crop(((t.width-w)//2, (t.height-h)//2, (t.width-w)//2+w, (t.height-h)//2+h))
    im.paste(t, (x,y)); d.rectangle([x,y,x+w,y+h], outline=(80,78,74))
    for i,l in enumerate(cap.split('\n')):
        d.text((x+6, y+h+4+i*(fs+3)), l, font=f(fs), fill=INK if i==0 else DIM)

def sheet(rid, title, source, photos, rows, notes, verdict, shell=None, extra=(), frames=None, out=None):
    j = room_json(rid)
    shell = shell or (min(b[0] for b in j['walk']), min(b[1] for b in j['walk']), max(b[2] for b in j['walk']), max(b[3] for b in j['walk']))
    im = Image.new('RGB', (W,H), BG); d = ImageDraw.Draw(im)
    d.text((28,20), f'对照页  {rid}  {title}', font=f(40), fill=INK)
    d.text((28,72), source, font=f(21), fill=DIM)
    d.line([0,104,W,104], fill=(70,68,64), width=2)
    # 1 drawing
    pl = crop_plan(shell, j['doors'], extra=extra)
    im.paste(pl, (28,124)); d.text((28,1116), '① 图纸：底图是真实图纸，红框是游戏房间，黄点是门（宽度按 flow 的门表）', font=f(21), fill=DIM)
    # 2 photos
    x = 1250
    for i,(p,cap) in enumerate(photos[:3]):
        thumb(p, (x, 124+i*330, 530, 262), cap, d, im)
    d.text((x, 124+len(photos[:3])*330-14), '② 照片：只照着自己建模，不贴图', font=f(21), fill=DIM)
    # 3 list
    y = 124 + 3*330 + 26
    d.text((1800, 124), '③ 清单：位置（游戏坐标，米）／尺寸／照哪张', font=f(21), fill=DIM)
    yy = 160
    d.line([1800,yy-8,W-28,yy-8], fill=(70,68,64))
    for r in rows:
        for i,(t,c,s) in enumerate(zip(r, (INK, DIM, DIM), (20,18,18))):
            d.text((1806, yy+i*22), t, font=f(s), fill=c)
        yy += 74
        d.line([1800,yy-10,W-28,yy-10], fill=(52,50,48))
        if yy > 1080: break
    # 4 notes + verdict + frames
    d.line([0,1140,W,1140], fill=(70,68,64), width=2)
    ty = 1156
    for l in notes:
        d.text((28,ty), l, font=f(22), fill=INK if not l.startswith('·') else DIM); ty += 30
    d.text((28, ty+8), verdict, font=f(22), fill=WARN)
    if frames:
        fx = 1250
        for i,fr in enumerate(frames[:4]):
            thumb(f'{S}/pv/{fr}.png', (fx+i*288, 1160, 276, 155), fr, d, im, 18)
        d.text((1250, 1350), '④ 现状：当前粗渲（640×360，8 采样）', font=f(20), fill=DIM)
    out = out or f'{S}/plan/sheet/{rid}_对照页.png'
    im.save(out); print(out)
    return out


# ---------------------------------------------------------------- hotel block: base tst/hotel1.png, boxes from tst/ov2.py (1 px = 1/33.7 m at sc 1.03)
HSC, HPPM = 1.03, 33.7
def crop_hotel(box, now, doors, size=(1190, 980), pad=2.6, extra=()):
    """box = overlay rectangle in ov2 coords (what the drawing allows); now = (w,d) of the room as it is built today."""
    base = Image.open(f'{S}/tst/hotel1.png').convert('RGB')
    X0,Y0,X1,Y1 = [v*HSC for v in box]
    cx, cy = (X0+X1)/2, (Y0+Y1)/2
    p = pad*HPPM*HSC
    c = base.crop((int(X0-p),int(Y0-p),int(X1+p),int(Y1+p)))
    k = min(size[0]/c.width, size[1]/c.height); c = c.resize((int(c.width*k), int(c.height*k)), Image.LANCZOS)
    im = Image.new('RGB', size, (250,249,245)); im.paste(c, ((size[0]-c.width)//2, (size[1]-c.height)//2))
    ox, oy = (size[0]-c.width)//2 - (X0-p)*k, (size[1]-c.height)//2 - (Y0-p)*k
    P = lambda x,z: (cx*k+ox + x*HPPM*HSC*k, cy*k+oy + z*HPPM*HSC*k)
    d = ImageDraw.Draw(im, 'RGBA')
    W_, D_ = (X1-X0)/(HPPM*HSC), (Y1-Y0)/(HPPM*HSC)
    d.rectangle([*P(-W_/2,-D_/2), *P(W_/2,D_/2)], outline=(20,120,60), width=4)
    d.rectangle([*P(-W_/2,-D_/2), *P(W_/2,D_/2)], fill=(20,120,60,26))
    d.text(P(0,-D_/2-.45), f'图纸给的地方 {W_:.1f} x {D_:.1f} 米', font=f(25), fill=(10,80,40), anchor='mm', stroke_width=4, stroke_fill=(255,255,255))
    nw, nd = now
    d.rectangle([*P(-nw/2,-nd/2), *P(nw/2,nd/2)], outline=HOT, width=4)
    d.text(P(0, nd/2+.42), f'现在建的 {nw:.1f} x {nd:.1f} 米', font=f(25), fill=(150,30,20), anchor='mm', stroke_width=4, stroke_fill=(255,255,255))
    for dr in doors:
        q = P(dr['x'], dr['z']); r = 9
        d.ellipse([q[0]-r,q[1]-r,q[0]+r,q[1]+r], fill=(250,210,60), outline=(90,60,0), width=2)
        d.text((q[0]+13,q[1]-11), f"{dr['to']} {dr.get('w',1.1)}米", font=f(17), fill=(40,40,40), stroke_width=3, stroke_fill=(255,255,255))
    for (ex,ez,lab,col) in extra:
        q = P(ex,ez); d.ellipse([q[0]-6,q[1]-6,q[0]+6,q[1]+6], fill=col)
        if lab: d.text((q[0]+10,q[1]+4), lab, font=f(18), fill=(20,20,20), stroke_width=3, stroke_fill=(255,255,255))
    bx, by = 24, size[1]-34
    d.rectangle([bx,by,bx+5*HPPM*HSC*k,by+10], fill=(30,30,30)); d.text((bx,by-26), '5 米', font=f(22), fill=(20,20,20), stroke_width=3, stroke_fill=(255,255,255))
    d.rectangle([0,0,size[0]-1,size[1]-1], outline=(90,88,84), width=2)
    return im

def sheet_hotel(rid, title, source, box, now, photos, rows, notes, verdict, extra=(), frames=None):
    j = room_json(rid)
    im = Image.new('RGB', (W,H), BG); d = ImageDraw.Draw(im)
    d.text((28,20), f'对照页  {rid}  {title}', font=f(40), fill=INK)
    d.text((28,72), source, font=f(21), fill=DIM)
    d.line([0,104,W,104], fill=(70,68,64), width=2)
    im.paste(crop_hotel(box, now, j['doors'], extra=extra), (28,124))
    d.text((28,1116), '① 图纸：绿框是图纸给这间房的地方，红框是现在建的；两个框对不上就是要改的地方', font=f(21), fill=DIM)
    x = 1250
    for i,(p,cap) in enumerate(photos[:3]):
        thumb(p, (x, 124+i*330, 530, 262), cap, d, im)
    d.text((x, 124+3*330-14), '② 照片：只照着自己建模，不贴图', font=f(21), fill=DIM)
    d.text((1800,124), '③ 清单：位置（房间本地坐标，米）／尺寸／照哪张', font=f(21), fill=DIM)
    yy = 160; d.line([1800,yy-8,W-28,yy-8], fill=(70,68,64))
    for r in rows:
        for i,(t,c,s_) in enumerate(zip(r, (INK,DIM,DIM), (20,18,18))): d.text((1806, yy+i*22), t, font=f(s_), fill=c)
        yy += 74; d.line([1800,yy-10,W-28,yy-10], fill=(52,50,48))
        if yy > 1080: break
    d.line([0,1140,W,1140], fill=(70,68,64), width=2)
    ty = 1156
    for l in notes:
        d.text((28,ty), l, font=f(22), fill=INK if not l.startswith('·') else DIM); ty += 30
    d.text((28, ty+8), verdict, font=f(22), fill=WARN)
    if frames:
        fx = 1250
        for i,fr in enumerate(frames[:4]): thumb(f'{S}/pv/{fr}.png', (fx+i*288, 1160, 276, 155), fr, d, im, 18)
        d.text((1250,1350), '④ 现状：当前粗渲（640x360，8 采样）', font=f(20), fill=DIM)
    out = f'{S}/plan/sheet/{rid}_对照页.png'; im.save(out); print(out); return out
