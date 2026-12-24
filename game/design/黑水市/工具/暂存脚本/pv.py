"""Small preview helper: scene with three-point light, orbiting cameras, EEVEE-free (Cycles low samples)."""
import bpy, math
from mathutils import Vector
def stage(res=(900,900), samples=24):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=samples; s.cycles.use_denoising=True; s.render.resolution_x,s.render.resolution_y=res; s.render.threads_mode='FIXED'; s.render.threads=4
    s.view_settings.view_transform='AgX'; s.render.image_settings.file_format='JPEG'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.11,.13,1)
    for p,e,sz,c in [((-2.0,-2.5,3.0),120,.9,(1,.93,.85)),((2.6,-1.6,1.8),35,1.5,(.75,.85,1)),((1.2,2.5,3),110,.7,(.9,.95,1))]:
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new('l',l); s.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector((0,0,1.2))-Vector(p)).to_track_quat('-Z','Y').to_euler()
def shot(path,target,dist,yaw=0,pitch=0,fov=24):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.angle=math.radians(fov); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); t=Vector(target)
    y,p=math.radians(yaw),math.radians(pitch); o.location=t+Vector((math.sin(y)*math.cos(p),-math.cos(y)*math.cos(p),math.sin(p)))*dist; o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); s.camera=o; s.render.filepath=path; bpy.ops.render.render(write_still=True)
def mesh(name,v,f,mat=None,smooth=True):
    """v in game space (x right, y up, z front) -> blender (x,-z,y)"""
    import numpy as np
    v=np.asarray(v); m=bpy.data.meshes.new(name); m.from_pydata(np.c_[v[:,0],-v[:,2],v[:,1]].tolist(),[],[list(map(int,q)) for q in f]); 
    if smooth: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    o=bpy.data.objects.new(name,m); bpy.context.scene.collection.objects.link(o)
    if mat: m.materials.append(mat)
    return o
def mat(name,c,r=.5,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r
    for a,x in k.items(): b.inputs[a].default_value=x
    return m
