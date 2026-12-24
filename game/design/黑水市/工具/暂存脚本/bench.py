import bpy,sys,time,math
T=sys.argv[1];O=sys.argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
def mat(name,col=(.5,.5,.5,1),rough=.6,tex=False,scale=1,emit=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=col;b.inputs['Roughness'].default_value=rough
    if emit:
        b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=emit
    if tex:
        c=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,)*3
        n.links.new(c.outputs['Object'],mp.inputs[0])
        def im(f,nc):
            t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{T}/p_{f}.jpg');t.projection='BOX';t.projection_blend=.1
            if nc:t.image.colorspace_settings.name='Non-Color'
            n.links.new(mp.outputs[0],t.inputs[0]);return t
        n.links.new(im('Diffuse',0).outputs[0],b.inputs['Base Color']);n.links.new(im('Rough',1).outputs[0],b.inputs['Roughness'])
        nm=n.nodes.new('ShaderNodeNormalMap');n.links.new(im('nor_gl',1).outputs[0],nm.inputs['Color']);n.links.new(nm.outputs[0],b.inputs['Normal'])
    return m
W=mat('wood',tex=True,scale=.6);P=mat('wall',(.16,.05,.035,1),.7);C=mat('ceil',(.3,.27,.22,1),.8);G=mat('brass',(.6,.4,.15,1),.3);R=mat('rug',(.22,.015,.02,1),.95);F=mat('flame',(1,.5,.18,1),emit=40)
def box(l,s,m,bev=.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
L=14
box((0,L/2,-.05),(3,L,.1),W);box((0,L/2,.005),(1.3,L,.012),R)
for x in(-1,1):
    for y0,y1 in((0,3),(4.2,8),(9.2,L)) if x>0 else((0,L),):
        box((x*1.55,(y0+y1)/2,1.7),(.1,y1-y0,3.4),P)
    if x>0:
        for y in(3.6,8.6):
            box((1.55,y,.45),(.1,1.2,.9),P);box((1.55,y,3.1),(.1,1.2,.6),P)
            for d in(-.3,0,.3):box((1.55,y+d,1.85),(.05,.05,1.9),W)
            for z in(1.4,2,2.5):box((1.55,y,z),(.05,1.2,.05),W)
    box((x*1.48,L/2,.5),(.05,L,1),W);box((x*1.45,L/2,1.02),(.1,L,.07),W,.02);box((x*1.45,L/2,3.3),(.12,L,.16),W,.03)
    for i in range(6):box((x*1.42,1+i*2.4,1.7),(.16,.3,3.4),W,.02)
box((0,L/2,3.45),(3.2,L,.1),C);box((0,L,1.7),(3.2,.1,3.4),P);box((0,L-.08,1.1),(1.1,.08,2.2),W,.02)
box((-1.15,5.6,.75),(.5,1.3,.06),W,.015)
for a in(-.2,.2):
    for b in(-.55,.55):box((-1.15+a,5.6+b,.37),(.06,.06,.74),W)
def light(l,e,c,r):
    d=bpy.data.lights.new('l','POINT');d.energy=e;d.color=c;d.shadow_soft_size=r;o=bpy.data.objects.new('l',d);o.location=l;S.collection.objects.link(o)
def candle(x,y,z):
    bpy.ops.mesh.primitive_cylinder_add(radius=.02,depth=.2,location=(x,y,z));bpy.context.object.data.materials.append(C)
    bpy.ops.mesh.primitive_cone_add(radius1=.012,depth=.05,location=(x,y,z+.13));bpy.context.object.data.materials.append(F)
    bpy.ops.mesh.primitive_cylinder_add(radius=.05,depth=.02,location=(x,y,z-.1));bpy.context.object.data.materials.append(G)
    light((x,y,z+.2),22,(1,.55,.25),.03)
candle(-1.15,5.6,.9);candle(-1.3,1.6,1.9);candle(-1.3,10.6,1.9);candle(1.3,11.5,1.9)
for y in(3.6,8.6):
    d=bpy.data.lights.new('m','AREA');d.energy=170;d.color=(.4,.58,1);d.size=1.2;o=bpy.data.objects.new('m',d);o.location=(3.4,y,3.6);o.rotation_euler=(0,math.radians(50),0);S.collection.objects.link(o)
cam=bpy.data.cameras.new('c');cam.lens=22;o=bpy.data.objects.new('c',cam);S.collection.objects.link(o);o.location=(1.15,.35,3.0);o.rotation_euler=(math.radians(66),0,math.radians(9));S.camera=o
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True
for n in w.node_tree.nodes:
    if n.type=='BACKGROUND':n.inputs[0].default_value=(.01,.015,.03,1);n.inputs[1].default_value=.4
r=S.render;r.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_adaptive_sampling=False;c.max_bounces=8
r.resolution_x=1920;r.resolution_y=1080;S.view_settings.view_transform='AgX';S.view_settings.exposure=.6
def go(n,dn):
    c.samples=n;c.use_denoising=dn;r.filepath=f'{O}/bench_{n}_{int(dn)}.png';t=time.time();bpy.ops.render.render(write_still=True);t=time.time()-t;print(f'RESULT spp={n} denoise={dn} {t:.1f}s',flush=True);return t
a=go(2,False);b=go(8,False);p=(b-a)/6
print(f'RESULT per_sample={p:.2f}s fixed={a-2*p:.1f}s',flush=True)
n=max(8,min(48,int(35/p)));go(n,True)
print('RESULT est 256spp %.1f min'%((a-2*p+256*p)/60))
