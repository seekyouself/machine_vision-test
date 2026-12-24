import sys; sys.path[:0]=['tst','/home/user/machine_vision-test/game/tools']
from g2 import *
for n in ('m_beds1','m_beds2'):
    r,d=load(f'tst/pl/{n}.exr'); b=g2(r,d,target=.11); print(n,st(b)); Image.fromarray(b).save(f'tst/pl/{n}.png')
