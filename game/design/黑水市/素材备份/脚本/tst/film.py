import sys,glob; import numpy as np; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
from PIL import Image
L=np.array([.2126,.7152,.0722])
def rd(f): return np.asarray(Image.open(f).convert('RGB').resize((1280,720),3),float)/255
def bl(a,s):
    from grade import blur
    return blur(a.astype(np.float32),s)
def m(a,n):
    l=a@L; r=[f'{n[:18]:18s}','p1 %.3f p5 %.3f p50 %.3f p95 %.3f p99 %.3f'%tuple(np.percentile(l,[1,5,50,95,99]))]
    for lo,hi in ((0,.08),(.08,.3),(.3,.7)):
        k=(l>=lo)&(l<hi); c=a[k].mean(0); c=c/(c@L); r.append('%.2f/%.2f/%.2f'%tuple(c))
    b=[l]+[bl(np.repeat(l[...,None],3,2),s)[...,0] for s in (1,2,4,8,16)]; r.append('detail '+' '.join('%.4f'%(b[i]-b[i+1]).std() for i in range(5)))
    f=l<.12; r.append('dark grain %.4f'%((l-b[1])[f].std())); return ' | '.join(r)
def film(a,wash=None,mix=.62,clar=.55,lift=.018):
    """a: graded picture 0..1. One wash of colour over everything, blacks lifted in that colour, more contrast in fine relief, less between large areas."""
    x=a.astype(np.float32); l=(x@L)[...,None]
    if wash is None:
        w=np.clip(l,.03,.6)*np.clip((x.max(2)-x.min(2))[...,None]/np.maximum(l,.05),0,1); c=(x*w).sum((0,1))/w.sum(); c=c/(c@L); warm=c[0]>c[2]
        base=np.array([1.13,.985,.66]) if warm else np.array([.70,1.07,1.02]); wash=.7*base+.3*np.clip(c,.45,1.6); wash=wash/(wash@L)
    # keep a colour's own character where it is strong and lit (fire, blood, signs), pull the rest into the wash
    sat=(x.max(2)-x.min(2))[...,None]/np.maximum(x.max(2)[...,None],.02); keep=np.clip((sat-.55)/.35,0,1)*np.clip((l-.10)/.25,0,1)
    k=mix*(1-.65*keep); x=x*(1-k)+l*wash*k
    # large areas closer together, fine relief stronger
    q=np.sqrt(np.clip(x@L,0,None)); q3=np.repeat(q[...,None],3,2).astype(np.float32); b2,b20,b90=bl(q3,1.2)[...,:1],bl(q3,14)[...,:1],bl(q3,80)[...,:1]
    big=b20+(.30-b20)*.13; t=big+(b2-b20)*(1+clar)+(q[...,None]-b2)*.75
    t=np.clip(t,0,None); hi=t>.74; t=np.where(hi,.74+(1-np.exp(-(t-.74)*2.6))*.17,t)
    x=x*(t**2/np.maximum(q[...,None]**2,1e-4)).clip(0,6)
    x=x+(bl(np.clip(x-.35,0,1),22)*.30+bl(np.clip(x-.35,0,1),6)*.15)
    x=lift*wash+x*(1-lift)
    g=np.random.default_rng(3).normal(0,1,x.shape[:2]).astype(np.float32); g=np.repeat(g[...,None],3,2); g=.6*g+1.1*bl(g,.7)
    l=(x@L)[...,None]; return np.clip(x+g*(.010+.012*np.clip(1-l*2,0,1)),0,1)
if __name__=='__main__':
    for n in ('a_win1','hotel1'):
        for v,kw in (('A',dict(mix=.5,clar=.4)),('B',dict(mix=.72,clar=.7,lift=.022))):
            Image.fromarray((film(rd(f'tst/mt/f_{n}.png'),**kw)*255+.5).astype(np.uint8)).save(f'tst/mt/{v}_{n}.png')
    print(film.__doc__[:20])
    from concurrent.futures import ThreadPoolExecutor
    for f in sorted(glob.glob('ref/steam/304240_0*.jpg'))[:7]+sorted(glob.glob('ref/steam/339340_0*.jpg'))[:7]+['tst/mt/f_a_win1.png','tst/mt/f_hotel1.png','tst/mt/A_a_win1.png','tst/mt/B_a_win1.png','tst/mt/A_hotel1.png','tst/mt/B_hotel1.png']: print(m(rd(f),f.split('/')[-1]))
