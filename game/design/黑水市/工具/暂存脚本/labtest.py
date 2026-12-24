import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import render_rooms, interiors as I, kit, sets as K, aftermath as A, labkit as L
from interiors import at, wall_frame, quad, flat, papers, put, RX
from kit import MATS, T, RZ, box, lamp, text, tube, cylinder; from vehicles import lathe; import math
I.CAMERAS.update(labtest1=((-4.6,1.05,4.9),(.9,1.45,-2.6),26), labtest2=((4.6,3.9,5.2),(-1.6,.5,-1.6),30))
def room():
    K.materials(), L.materials()
    x0,z0,x1,z1,H=-6,-5,6,6,4.6
    L.floor(x0,z0,x1,z1), L.path([(0,6),(0,1.6)],1.3), L.path([(-6,1.2),(6,1.2)],1.0)
    N,S,W,E=(wall_frame(s,x0,z0,x1,z1) for s in "NSWE")
    L.wall(N,12,H,lit=.0,gaps=[(1.0,2.6,3.0,"glass"),(4.6,2.8,3.0,"open","SHAFT"),(8.4,2.6,3.0,"glass")]), L.wall(S,12,H,lit=.35), L.wall(W,11,H,lit=.25,gaps=[(3.6,1.6,2.4,"door","EAST LABS")]), L.wall(E,11,H,lit=.2,gaps=[(4.6,1.6,2.4,"doorshut","WEST LABS","lred")])
    L.ceiling(x0,z0,x1,z1,H,2.4,.16,85)
    # beyond the glass: the shaft with a glowing column
    box(at(0,-9),(-9,-4,-6),(9,-3.9,9),MATS["lgrey"])
    lathe(at(0,-9,-6),[(1.5,0),(1.5,14)],MATS["lglassT"],48), lathe(at(0,-9,-6),[(.5,0),(.5,14)],MATS["lline"],32)
    for y in (-2,.0,3.0,6): lathe(at(0,-9,y),[(1.55,0),(1.8,.05),(1.8,.3),(1.55,.35)],MATS["lwhite"],48)
    lamp("POINT",at(0,-7,2).translation,900,L.TEAL,.6), lamp("POINT",at(-4,-7.4,3).translation,120,L.WHITE,.5), lamp("POINT",at(4,-7.4,3).translation,120,L.WHITE,.5)
    box(at(0,-6),(-6,-1,-.1),(6,1,0),MATS["lgrey"]), L.balustrade([(-6,-6.9),(6,-6.9)])
    # reception
    L.counter(-.2,-1.2,1.5,2.3,200,340), L.display(at(-1.2,-.1,.74,20)), L.display(at(.6,-.05,.74,-20),"screen1",col=L.AMBER)
    text(at(0,1.105-.0,.62),"",.1,MATS["lcove"])
    for x in (-4.3,4.3): L.sofa(at(x,4.9,0,180)), L.planter(at(x,-4.55))
    for x in (-3.0,3.0): box(at(x,-1.8),(-.28,-.28,0),(.28,.28,H),MATS["lwhite"],.05), box(at(x,-1.8),(-.29,-.05,.1),(.29,.05,2.6),MATS["ldim"])
    lamp("SPOT",at(-1,-1.1,3.9).translation,160,L.WARM,.1,aim=at(-.2,.4,0).translation,angle=70,blend=.8)
    # what happened: one gurney pushed at the door, a drag to the counter
    A.corpse("prone_hazmat",1.9,2.6,40,pool=1.0), A.trace(1.0,2.0,"drag1",.8,60,length=2.6), A.corpse("sit_medic",-2.25,1.75,0,pool=.6), papers(-3.1,2.6,0,6,.5), A.bullets(E,7.6,1.5,9), A.garment(3.4,3.6), I.debris(1.9,2.6,0,30,.8,"lwhite",.012)
    K.beacon(E@T((5.4,-.06,2.85))@RX(90),40)
I.ROOMS["labtest"]=room; I.WEATHER["labtest"]=dict(dust=.15,grime=.4,fade=.1,tune=L.CLEAN)
I.main()
