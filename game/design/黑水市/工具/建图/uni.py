import sys,os; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import numpy as np
from concurrent.futures import ProcessPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
import grade as G
def one(c):
    im=Image.fromarray(G.grade(*G.load(f'pv/{c}.exr'))).resize((520,292),1); a=np.asarray(im)/255.; l=a@[.2126,.7152,.0722]
    return c,im,a.mean((0,1))[0]/a.mean((0,1))[2],np.median(l),(l<.05).mean()
if __name__=='__main__':
    N=dict(a_win1='公寓走廊（基准）',alley2='后巷',tramhill1='电车坡',hotel1='旅馆大堂',m_atriumw1='商场中庭',m_iso1='临时诊室',police1='老海关大厅',squad1='新闻部',h_wait2='候诊大厅',h_chem2='化验室',h_cold2='冷库',train1='车厢',subway1='地铁',q_tunnel1='海底隧道',q_tank1='主水箱',shaft1='中央竖井',cold1='样本冷库',l_waste1='废水层')
    f=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',19); s=Image.new('RGB',(3*526,6*322),(18,18,18)); d=ImageDraw.Draw(s)
    with X(2) as e:
        for i,(c,im,r,m,b) in enumerate(e.map(one,[c for c in N if os.path.exists(f'pv/{c}.exr')])):
            x,y=i%3*526,i//3*322; s.paste(im,(x,y)); d.text((x+4,y+296),N[c],font=f,fill='white'); print(c,round(r,2),round(m,3),round(b,2))
    s.save('tst/uni.jpg',quality=90)
