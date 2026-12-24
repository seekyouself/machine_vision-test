import sys; sys.path[:0]=['/home/user/machine_vision-test/game/tools']
from grade import *
for src,out in zip(sys.argv[1::2],sys.argv[2::2]):
    r,d=load(src); Image.fromarray(grade(r,d,target=.16)).resize((1280,720),3).save(out); print(out,r.shape)
