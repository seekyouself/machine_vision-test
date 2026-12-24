"""colour plates only, from the raw finals: regrade.py <cam>..."""
import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
from grade import grade,load,look; from PIL import Image
for c in sys.argv[1:]:
    rgb,d=load(f'out/{c}.exr'); Image.fromarray(grade(rgb,d,**look(c))).save(f'/home/user/machine_vision-test/game/web/assets/{c}.webp',quality=84,method=6)
