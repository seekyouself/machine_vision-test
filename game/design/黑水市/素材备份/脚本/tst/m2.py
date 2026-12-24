import sys,runpy; G='/home/user/machine_vision-test/game/tools/'; sys.path.insert(0,G)
import bpy, interiors as I
f=I.configure; job=sys.argv[1]
B={'a_win1':(0,.42,.25,.75),'m_beds2':(0,.6,0,.5),'hotel1':(.2,.7,.05,.6)}
def conf(*a):
    f(*a); r=bpy.context.scene.render; r.use_border=r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=B[job]
I.configure=conf
sys.argv=['x','assets','tst/mt/n2','--cam',job,'--size','1600x900','--samples','16','--threads','2']; runpy.run_path(G+'render_rooms.py',run_name='__main__')
