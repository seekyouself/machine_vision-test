import sys; sys.path.insert(0,'tst')
import numpy as np
from concurrent.futures import ProcessPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
import gradeL as G
V=[('1 原色，不加统一色',0,0),('2 很淡',.15,.12),('3 淡',.30,.28)]
S=[('a_win1','公寓走廊'),('alley2','后巷'),('police1','老海关'),('h_wait2','候诊大厅'),('shaft1','中央竖井')]
def one(a):
    c,m,k=a; G.DARK=k; return Image.fromarray(G.grade(*G.load(f'pv/{c}.exr'),mix=m,clar=.35)).resize((520,292),1)
if __name__=='__main__':
    f=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',22); s=Image.new('RGB',(3*526,len(S)*324+34),(18,18,18)); d=ImageDraw.Draw(s)
    J=[(c,m,k) for c,_ in S for _,m,k in V]
    with X(3) as e:
        for i,im in enumerate(e.map(one,J)): s.paste(im,(i%3*526,34+i//3*324)); d.text((i%3*526+4,34+i//3*324+295),S[i//3][1],font=f,fill='white')
    for i,(t,_,_) in enumerate(V): d.text((i*526+6,4),t,font=f,fill=(240,200,120))
    s.save('tst/lev.jpg',quality=91)
