import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import render_rooms, interiors as I, kit, sets as K, aftermath as A, labkit as L
from interiors import at, flat; from kit import MATS, box, lamp
I.CAMERAS.update(vtest1=((0,3.3,6.2),(0,.1,.3),30))
def room():
    K.materials(), L.materials(); L.floor(-6,-5,6,6)
    ks="sit_man sit_cop sit_worker sit_medic prone_man prone_cop prone_hazmat supine_patient curl_woman supine_worker slump_woman chair_man".split()
    for i,k in enumerate(ks):
        x,z=-3.6+(i%6)*1.45,-1.6+(i//6)*2.4
        if k.startswith(("slump","chair")): box(at(x,z-.05),(-.25,-.2,0),(.25,.25,.45),MATS["lgrey"],.02)
        A.corpse(k,x,z,0 if not k.startswith(("prone","supine")) else 25,pool=.7 if i in (1,5) else 0)
    lamp("AREA",at(-3,4,4).translation,260,L.WARM,1.5,aim=at(0,0,0).translation), lamp("AREA",at(5,-2,3).translation,160,L.WHITE,1,aim=at(0,0,0).translation)
I.ROOMS["vtest"]=room; I.WEATHER["vtest"]=dict(dust=.15,grime=.4,fade=.1,tune=L.CLEAN); I.main()
