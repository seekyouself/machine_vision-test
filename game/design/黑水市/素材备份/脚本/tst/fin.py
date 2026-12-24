import sys; sys.path[:0]=['tst','/home/user/machine_vision-test/game/tools']
from grade import *; from film import m
f=sys.argv[1]; n=f.split('/')[-1][:-4]; r,d=load(f); a=grade(r,d,**look(n)); im=Image.fromarray(a).resize((1280,720),3); im.save(f'tst/mt/z_{n}.png'); print(m(np.asarray(im)/255.,n))
