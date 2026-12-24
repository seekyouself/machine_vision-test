import sys,runpy; G='/home/user/machine_vision-test/game/tools/'; sys.path.insert(0,G)
import interiors as I, kit, bpy, rooms_mall3; from mathutils import Vector
ox,oz=18.45,-9.5; f=I.ROOMS['m_beds']
def room():
    f(); 
    for o in bpy.data.objects:
        if o.type=='LIGHT':
            c=o.data.color; e=o.data.energy
            o.data.energy*= .10 if c[1]>.9 else (.30 if c[2]>c[0] else 4.0)
    V=lambda x,y,z: Vector((x+ox,-(z+oz),y))
    kit.lamp('SPOT',V(.2,3.1,4.3),900,(.72,.86,1),.10,aim=V(1.6,0,-1.2),angle=62,blend=.35)          # the corridor's light through the open door
    kit.lamp('AREA',V(4.7,3.0,-2.6),30,(.72,.92,.9),.9,aim=V(4.7,0,-2.4))
I.ROOMS['m_beds']=room
C={'m_beds1':((-5.9,1.5,3.7),(-.2,1.0,-2.2),36),'m_beds2':((6.5,2.25,-3.9),(.6,.75,1.9),35)}
for k,(p,t,l) in C.items(): I.CAMERAS[k]=((p[0]+ox,p[1],p[2]+oz),(t[0]+ox,t[1],t[2]+oz),l)
sys.argv=['render_rooms.py','assets','tst/pl','--cam',*C,'--size','1280x720','--samples','16','--threads','3']; runpy.run_path(G+'render_rooms.py',run_name='__main__')
