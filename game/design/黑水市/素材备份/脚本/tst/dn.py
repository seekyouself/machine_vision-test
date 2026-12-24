# same picture: denoised as now / raw samples, to see how much detail the denoiser eats
import sys,runpy; G='/home/user/machine_vision-test/game/tools/'; sys.path.insert(0,G); mode=sys.argv[1]
import bpy, interiors as I
f=I.configure
def conf(*a):
    f(*a); c=bpy.context.scene.cycles; r=bpy.context.scene.render
    r.use_border=r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=0,.42,.25,.75
    if mode=='raw': c.use_denoising=False; c.samples=160
    if mode=='hi': c.samples=24
I.configure=conf
sz='1920x1080' if mode=='hi' else '1280x720'
sys.argv=['x','assets','tst/mt/'+mode,'--cam','a_win1','--size',sz,'--samples','24','--threads','2']; runpy.run_path(G+'render_rooms.py',run_name='__main__')
