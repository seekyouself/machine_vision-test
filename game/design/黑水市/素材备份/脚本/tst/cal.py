import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import numpy as np, grade as G
from PIL import Image
r,d=G.load('pv/a_win1.exr'); L=np.array([.2126,.7152,.0722])
B=np.asarray(Image.open('pv/a_win1.png').convert('RGB'))/255.
def prof(a):
    l=a@L; return [np.round(a[(l>lo)&(l<=hi)].mean(0)/ (a[(l>lo)&(l<=hi)].mean(0)@L),3) for lo,hi in ((0,.08),(.08,.25),(.25,.8))],round(float(np.median(l)),3)
print('B',prof(B)); print('now',prof(G.grade(r,d)/255.))
G.OWN=.16
for H in ((1.24,.955,.72),(1.26,.955,.67)):
    G.HOUSE=np.array(H); print(H,prof(G.grade(r,d)/255.))
