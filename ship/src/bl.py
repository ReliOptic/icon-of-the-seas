import bpy, numpy as np, math, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
S=lambda h:tuple(((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)/255<=.04045 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in (0,2,4))
# name: (srgb, rough, metal, extra)
MAT=dict(hull=('d3e3ea',.28,0),boot=('1d2c4a',.4,0),white=('f1f0ec',.42,0),navy=('1c2a52',.35,0),hullwin=('10181f',.08,0),dark=('14181c',.35,0),name=('1c2a52',.35,0),
 balcfloor=('9a8a78',.7,0),cabin=('b9a58c',.4,0),cabinglass=('9fb8b4',.12,0),railglass=('a9c6cc',.05,0),mull=('e6e9e8',.4,0),lobbyglass=('31495a',.08,0),promwall=('e9dfcd',.6,0),promfloor=('a98d6e',.65,0),promwin=('ffd9a0',.3,0),pearlglass=('8fb0b8',.06,0),
 davit=('b9d0dc',.4,0),boatwhite=('f3f3f0',.3,0),boatorange=('f0920f',.35,0),foredeck=('7c97a6',.7,0),bridgeglass=('0d1319',.08,0),domeglass=('1d3c52',.06,.2),domeframe=('d9e6ec',.35,0),roofpanel=('b7d2dd',.35,0),roofline=('8fb2c2',.4,0),roofwin=('152330',.08,0),bluegrey=('8fb0c2',.4,0),radome=('f4f4f1',.35,0),
 teak=('b58a5e',.62,0),teakpale=('c9a67c',.62,0),greydeck=('a9b3b6',.8,0),turflime=('86b437',.9,0),turfblue=('2f86a8',.85,0),golf=('e2cfa0',.95,0),green=('3f8f45',.95,0),sprayground=('4fb3c9',.6,0),court=('2a8db0',.7,0),
 pool=('2fb6cf',.04,0),pooltile=('7fd3dd',.35,0),poolrim=('eef2f0',.4,0),flow=('39a9d6',.1,0),limebar=('a9c23a',.4,0),tent=('f2f1ee',.65,0),tentcone=('a9d3e6',.4,0),
 louvre=('88a9bd',.35,.1),pipe=('6d6259',.4,.7),murala=('5a3f8f',.6,0),muralb=('ef9a62',.6,0),
 s_magenta=('d0206e',.22,0),s_green=('2fae3c',.22,0),s_blue=('2293cf',.22,0),s_navy=('1e3fa8',.22,0),s_orange=('f0671f',.22,0),s_yellow=('f4c21b',.25,0),s_lime=('b7d94a',.25,0),brown=('7d4f35',.55,0),woodslat=('a87247',.6,0),slatrail=('cf6a3a',.5,0),
 lounge=('f2f0ea',.7,0),loungeframe=('d8d2c6',.5,0),umbrella=('f0ece0',.7,0),trunk=('7a6248',.8,0),frond=('4c7d34',.55,0),leaf=('4a7a35',.6,0),globe=('fff1d0',.3,0),bed=('3c5a2a',.95,0),stone=('cfc6b6',.7,0),paver=('cbbfa9',.65,0),shopfront=('ffd9a0',.2,0))
GLASS={'railglass','pearlglass','domeglass'}
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def material(name):
    m=bpy.data.materials.get(name)
    if m: return m
    c,r,mt=MAT[name]; m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*S(c),1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=mt
    if name in ('railglass','pearlglass'): b.inputs['Alpha'].default_value=.25
    return m
def load(B,prefix='ship',coll=None,mats=None):
    obs=[]
    for (mat,sm),d in B.m.items():
        V=np.concatenate(d['V']); F=d['F']; UV=np.concatenate(d['UV'])
        me=bpy.data.meshes.new(f'{prefix}_{mat}_{int(sm)}'); 
        lt=np.array([len(f) for f in F],np.int32); li=np.fromiter((i for f in F for i in f),np.int32)
        me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(li)); me.loops.foreach_set('vertex_index',li)
        me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(lt)[:-1]].astype(np.int32)); 
        me.polygons.foreach_set('use_smooth',np.full(len(F),sm))
        uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',UV[li].astype(np.float32).ravel())
        me.update(calc_edges=True); me.validate()
        o=bpy.data.objects.new(me.name,me); me.materials.append((mats or material)(mat)); (coll or bpy.context.scene.collection).objects.link(o); obs.append(o)
    return obs
def cam(loc,look,fov=None,ortho=None,res=(1600,900),lens=None):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=loc
    from mathutils import Vector
    o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.clip_end=5000
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    elif fov: c.angle=math.radians(fov)
    sc.camera=o; sc.render.resolution_x,sc.render.resolution_y=res; return o
def cycles(spp=32):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.use_adaptive_sampling=True; sc.cycles.max_bounces=5; sc.render.threads_mode='AUTO'; sc.view_settings.view_transform='AgX'
def sunsky(elev=25,rot=120,strength=.6,sun=4.0,col=(1,.93,.82)):
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.52,.66,.85,1); w.node_tree.nodes['Background'].inputs[1].default_value=strength
    l=bpy.data.lights.new('s','SUN'); l.energy=sun; l.color=col; l.angle=.01; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(math.radians(90-elev),0,math.radians(rot)); return o
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
