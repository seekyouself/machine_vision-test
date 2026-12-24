"""game (x,z) metres -> pixel in tst/all.png (the stitched HABS sheets), fitted on three rooms."""
import numpy as np
# (game x0,z0,x1,z1) -> (T x0,y0,x1,y1) from tst/ov.py, T coords; all.png = T * 2000/1750
PAIRS = [((-10.06,-8.09,10.06,-1.35),(300,362,610,467)),
         ((15.2,-19.67,23.4,-2.63),(690,187,815,448)),
         ((-14.84,-7.63,-10.25,-1.35),(228,370,297,467))]
gx=[];px=[];gz=[];py=[]
for (a,b,c,d),(e,f,g,h) in PAIRS:
    gx+= [a,c]; px+=[e,g]; gz+=[b,d]; py+=[f,h]
kx,ox = np.polyfit(gx,px,1); kz,oz = np.polyfit(gz,py,1)
S = 2000/1750
def X(x): return (kx*x+ox)*S
def Z(z): return (kz*z+oz)*S
MPX = kx*S          # pixels per metre in all.png
if __name__=='__main__':
    print(f"kx={kx:.3f} ox={ox:.2f} kz={kz:.3f} oz={oz:.2f}  px/m={MPX:.2f}")
    for (a,b,c,d),t in PAIRS: print([round(v,1) for v in (X(a),Z(b),X(c),Z(d))], [round(v*S,1) for v in t])
