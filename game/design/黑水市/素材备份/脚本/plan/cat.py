import sys,random,json; G='/home/user/machine_vision-test/game/tools/'; sys.path.insert(0,G); S='/tmp/claude-0/s/546979038065/scratchpad/'
import bpy,interiors as I,rooms_mall as R1,rooms_dress as D,kit,grade
from interiors import at
from PIL import Image
which=sys.argv[2:]; V3=R1.V3
SHEETS={}
def pages(n,items,width):
    row,x,k=[],0,0
    for it in items:
        w=it[1][2]+.35
        if x+w>width: SHEETS[f'{n}{k}']=row; row,x,k=[],0,k+1
        row.append((it[0],it[1],x+w/2)); x+=w
    SHEETS[f'{n}{k}']=row
pages('V',list(D.V.items()),9.6); pages('I',list(D.ISL.items()),9.6); pages('U',list(D.UP.items()),7.2)
sm=[(k,(v[0],v[1],v[2]*2,.3)) for k,v in D.SM.items()]; pages('S',sm,8)
tm={}
def build(sh):
    kit.MATS.clear(),I.LIB.clear(),kit.LIB.clear(); I.setup(sys.argv[1],sys.argv[1]+'/prints'); import aftermath as A; A.materials(),A.extras(); R1._stamps.clear(); R1.mats(); D.mats(); I.floor(-1,-6,11,2,'mfloorw'); K=__import__('sets'); K.slab(at(-1,-2,0),12,3.4,'mwallw'); W=lambda x,z=0: at(x,-2,z)
    for n,v,x in SHEETS[sh]:
        r=random.Random(n)
        try:
            if sh[0]=='V': v[0](W(x),r)
            if sh[0]=='I': v[0](at(x,-1.0),r)
            if sh[0]=='U': v[0](W(x,1.2),r)
            if sh[0]=='S': kit.box(at(x,-1.7),(-v[2]/2-.17,-.25,0),(v[2]/2+.17,.3,.8),kit.MATS['mwhite']); v[0](at(x,-1.75,.8),r)
        except Exception as e: print('ERR',n,type(e).__name__,e,flush=True)
        R1.letters(at(x,-1.98 if sh[0]!='I' else -1.95,2.3),n,.13,'mblack','black',.003)
    kit.lamp('AREA',V3(3,3.2,3),260,(1,.95,.9),2,aim=V3(4.5,.6,-1.5)); kit.lamp('AREA',V3(8,3,1),120,(.9,.95,1),2,aim=V3(6,.6,-1.5))
for sh in (SHEETS if which==['all'] else which):
    import importlib
    I.CAMERAS['cat']=((4.7,2.3 if sh[0]!='S' else 2.2,5.4 if sh[0] in 'VI' else 2.6 if sh[0]=='U' else 3.2),(4.7 if sh[0] in 'VI' else 3.5 if sh[0]=='U' else 3.9,1.0,-1.6),30 if sh[0] in 'VI' else 24)
    build(sh); print(sh,[n for n,_,_ in SHEETS[sh]],flush=True); import surface; surface.apply(); I.configure([1400,560],8,2); I.camera('cat'); bpy.context.scene.render.filepath=S+f'pv/cat_{sh}.exr'; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True)
    Image.fromarray(grade.grade(*grade.load(S+f'pv/cat_{sh}.exr'),target=.4,sat=1.0)).save(S+f'pv/cat_{sh}.png')
