# common ground of the rooms: the dusk of the outside view, better materials, an all-round camera
from bl import *; from geo import *; import bpy, ship, props
from PIL import Image
T=os.path.abspath('../tex')+'/'
def inv(y):
    y=np.minimum(y,.985); a=y*2.43-2.51; b=y*.59-.03; c=y*.14; return (-b-np.sqrt(b*b-4*a*c))/(2*a)
PAL=dict(dusk=dict(hor=('e9ae9f','f3b79f'),low=('e8bcb0','f0bba9'),mid=('a7a9b8','b0a9b4'),zen=('6c788c','707b8f'),az=-118),
 day=dict(hor=('cfe2ea','dcebee'),low=('a9cde4','b9d8e8'),mid=('6fa8d6','79aedb'),zen=('2e6db2','326fb4'),az=-38),
 gold=dict(hor=('eec9a0','ffd99b'),low=('d8bda6','f6c890'),mid=('9fabc0','b9b4ba'),zen=('56749f','5c78a2'),az=-62))
def skyimg(p,w=1024,h=512,az=None):
    P=dict(PAL[p]); P['az']=P['az'] if az is None else az; L=lambda k:[inv(np.array(S(c))) for c in P[k]]; sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    lon=(np.arange(w)+.5)/w*2*np.pi-np.pi; lat=(np.arange(h)+.5)/h*np.pi-np.pi/2; lo,la=np.meshgrid(lon,lat); hh=np.maximum(np.sin(la),0)
    az=math.radians(P['az']); g=np.power(np.clip(.5+.5*np.cos(lo-az),0,1),1.5)[...,None]; mix=lambda a,b,t:a+(b-a)*t; c=mix(mix(*L('hor'),g),mix(*L('low'),g),sm(0,.05,hh)[...,None]); c=mix(c,mix(*L('mid'),g),sm(.03,.21,hh)[...,None]); c=mix(c,mix(*L('zen'),g),sm(.17,.62,hh)[...,None])
    im=bpy.data.images.new('sky_'+p,w,h,float_buffer=True); a=np.ones((h,w,4),np.float32); a[...,:3]=c; im.pixels.foreach_set(a.ravel()); im.pack() if False else None; return im
def world(p='dusk',k=1.0,az=None):
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; t=nt.nodes.new('ShaderNodeTexEnvironment'); t.image=skyimg(p,az=az); nt.links.new(t.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=k
def N(m,t): return m.node_tree.nodes.new(t)
def lk(m,a,b): m.node_tree.links.new(a,b)
IM={}
def img(f,cs='sRGB'):
    if f not in IM: IM[f]=bpy.data.images.load(T+f if '/' not in f else f); IM[f].colorspace_settings.name=cs
    return IM[f]
def coords(m,sc=(1,1,1),rot=0,obj=False):
    g=N(m,'ShaderNodeNewGeometry'); mp=N(m,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=sc; mp.inputs['Rotation'].default_value=(0,0,rot); lk(m,g.outputs['Position'],mp.inputs[0]); return mp.outputs[0]
XM={}
def pbr(name,col=(.8,.8,.8),rough=.5,metal=0,em=None,emk=0,trans=0,ior=1.45,coat=0,alpha=1,sheen=0):
    if name in XM: return XM[name]
    m=bpy.data.materials.new('x_'+name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; col=S(col) if isinstance(col,str) else col
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['IOR'].default_value=ior; b.inputs['Transmission Weight'].default_value=trans; b.inputs['Coat Weight'].default_value=coat; b.inputs['Alpha'].default_value=alpha; b.inputs['Sheen Weight'].default_value=sheen
    if em: b.inputs['Emission Color'].default_value=(*(S(em) if isinstance(em,str) else em),1); b.inputs['Emission Strength'].default_value=emk
    XM[name]=m; return m
def bsdf(m): return m.node_tree.nodes['Principled BSDF']
def bump(m,h,strength=.3,dist=.02):
    b=N(m,'ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist; lk(m,h,b.inputs['Height']); lk(m,b.outputs[0],bsdf(m).inputs['Normal'])
def noise(m,scale,detail=3,vec=None,rough=.5):
    n=N(m,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough
    if vec is not None: lk(m,vec,n.inputs['Vector'])
    return n
def ramp(m,fac,a,b,p0=0,p1=1):
    r=N(m,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=p0; e[1].position=p1; e[0].color=(*a,1); e[1].color=(*b,1); lk(m,fac,r.inputs[0]); return r.outputs[0]
def teak(name='teak',tint=(1,1,1),rot=0,rough=.5):
    if name in XM: return XM[name]
    m=pbr(name,rough=rough); t=N(m,'ShaderNodeTexImage'); t.image=img('teak.jpg'); lk(m,coords(m,(1/2.4,1/2.4,1),rot),t.inputs[0]); mx=N(m,'ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; lk(m,t.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*tint,1); lk(m,mx.outputs[2],bsdf(m).inputs['Base Color'])
    n=noise(m,.7); lk(m,ramp(m,n.outputs[0],(rough*.55,)*3,(min(1,rough*1.3),)*3,.35,.65),bsdf(m).inputs['Roughness']); bump(m,t.outputs[0],.25,.004); return m
def water(name='pool',col='5fd0dc',scale=2.2,strength=.25,em=None,emk=0):
    """thin water over a lit tiled bottom: glossy top, tinted glow under it"""
    if name in XM: return XM[name]
    m=pbr(name,col,.02,ior=1.33); c=coords(m); a=noise(m,scale,2,c); w=N(m,'ShaderNodeTexVoronoi'); w.feature='SMOOTH_F1'; w.inputs['Scale'].default_value=scale*.9; lk(m,c,w.inputs['Vector']); bump(m,a.outputs[0],strength,.12)
    k=ramp(m,w.outputs['Distance'],S(col),tuple(min(1,x*1.9+.05) for x in S(col)),.25,.75); lk(m,k,bsdf(m).inputs['Base Color'])
    if em: lk(m,k,bsdf(m).inputs['Emission Color']); bsdf(m).inputs['Emission Strength'].default_value=emk
    return m
def seaplane(z=0,col=(.010,.034,.062)):
    m=pbr('ocean',col,.20,ior=1.33); t=N(m,'ShaderNodeTexImage'); t.image=img('seah.png','Non-Color'); lk(m,coords(m,(1/64,1/64,1)),t.inputs[0]); t2=N(m,'ShaderNodeTexImage'); t2.image=img('seah.png','Non-Color'); lk(m,coords(m,(1/211,1/211,1),1.1),t2.inputs[0]); a=N(m,'ShaderNodeMath'); a.operation='MULTIPLY_ADD'; lk(m,t2.outputs[0],a.inputs[0]); a.inputs[1].default_value=2.2; lk(m,t.outputs[0],a.inputs[2]); bump(m,a.outputs[0],1,2.6)
    B=Bag(); R=9000; quad(B,'o',(-R,-R,z),(R,-R,z),(R,R,z),(-R,R,z)); return load(B,'sea',mats=lambda n:m)
def glassm(name='pane',tint=(.92,.97,.98),rough=0):
    """architectural pane: see through, reflect at the edge"""
    if name in XM: return XM[name]
    m=bpy.data.materials.new('x_'+name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=N(m,'ShaderNodeOutputMaterial'); mx=N(m,'ShaderNodeMixShader'); tr=N(m,'ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*tint,1); gl=N(m,'ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=rough; fr=N(m,'ShaderNodeFresnel'); fr.inputs[0].default_value=1.45
    lk(m,fr.outputs[0],mx.inputs[0]); lk(m,tr.outputs[0],mx.inputs[1]); lk(m,gl.outputs[0],mx.inputs[2]); lk(m,mx.outputs[0],o.inputs[0]); XM[name]=m; return m
def leafm(name='leaf',f='leaf.png',tint=(1,1,1)):
    if name in XM: return XM[name]
    m=bpy.data.materials.new('x_'+name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=N(m,'ShaderNodeOutputMaterial'); t=N(m,'ShaderNodeTexImage'); t.image=img(f); mu=N(m,'ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; lk(m,t.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(*tint,1)
    d=N(m,'ShaderNodeBsdfDiffuse'); tl=N(m,'ShaderNodeBsdfTranslucent'); lk(m,mu.outputs[2],d.inputs[0]); lk(m,mu.outputs[2],tl.inputs[0]); a=N(m,'ShaderNodeMixShader'); a.inputs[0].default_value=.4; lk(m,d.outputs[0],a.inputs[1]); lk(m,tl.outputs[0],a.inputs[2]); tr=N(m,'ShaderNodeBsdfTransparent'); b=N(m,'ShaderNodeMixShader'); lk(m,t.outputs[1],b.inputs[0]); lk(m,tr.outputs[0],b.inputs[1]); lk(m,a.outputs[0],b.inputs[2]); lk(m,b.outputs[0],o.inputs[0]); XM[name]=m; return m
def cabwin(name='cabwin',k=1.6):
    if name in XM: return XM[name]
    m=pbr(name,(.02,.02,.02),.06); t=N(m,'ShaderNodeTexImage'); t.image=img('cabins.png'); lk(m,t.outputs[0],bsdf(m).inputs['Emission Color']); bsdf(m).inputs['Emission Strength'].default_value=k; return m
def lamp(x,y,z,e,r=.12,col=(1,.72,.42)):
    l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); o.location=(x,y,z); bpy.context.scene.collection.objects.link(o); return o
def area(x,y,z,e,sx,sy,rot=(0,0,0),col=(1,.8,.58)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=col; l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; o=bpy.data.objects.new('a',l); o.location=(x,y,z); o.rotation_euler=rot; o.visible_camera=False; bpy.context.scene.collection.objects.link(o); return o
def spot(p,look,e,ang=40,col=(1,.8,.6),r=.1,blend=.5):
    from mathutils import Vector
    l=bpy.data.lights.new('s','SPOT'); l.energy=e; l.color=col; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new('s',l); o.location=p; o.rotation_euler=(Vector(look)-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def sun(el,az,e,col=(1,.93,.82),ang=.6):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=col; l.angle=math.radians(ang); o=bpy.data.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(math.radians(90-el),0,math.radians(az+90)); return o
def pano_cam(p,heading=0,lon=180,lat=(-70,70)):
    """heading: ship azimuth in degrees (0 = toward the bow, 90 = to port) at the middle of the picture"""
    sc=bpy.context.scene; c=bpy.data.cameras.new('p'); o=bpy.data.objects.new('p',c); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(math.radians(90),0,math.radians(heading-90)); c.type='PANO'; t=c if hasattr(c,'panorama_type') else c.cycles; t.panorama_type='EQUIRECTANGULAR'; t.longitude_min=math.radians(-lon); t.longitude_max=math.radians(lon); t.latitude_min=math.radians(lat[0]); t.latitude_max=math.radians(lat[1]); c.clip_end=12000; c.clip_start=.02; sc.camera=o; return o
def maskmode():
    """everything black but what moves: water in red, tiles and screens in green; glass and leaves let through"""
    names=set(); W=bpy.context.scene.world.node_tree
    for n in W.nodes:
        if n.type=='BACKGROUND': n.inputs[1].default_value=0
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=True
    for m in bpy.data.materials:
        if not m.users: continue
        k=m.name.lower(); k=k[2:] if k.startswith('x_') else k; names.add(k); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial')
        if any(q in k for q in ('pane','glass','leaf','rail')): b=nt.nodes.new('ShaderNodeBsdfTransparent')
        else:
            b=nt.nodes.new('ShaderNodeEmission'); red=any(q in k for q in ('ocean','surf','pool','water','sea')) and not any(q in k for q in ('rim','side','deck','fl','whirl')); green=any(q in k for q in ('tilea','tileb','screen','ledwall')); b.inputs[0].default_value=(1.*red,1.*green,0,1); b.inputs[1].default_value=1
        nt.links.new(b.outputs[0],o.inputs[0])
    print('names',sorted(names),flush=True)
def shoot(path,w,lon=180,lat=(-70,70),spp=32,noise_=.03,exp=0,bounces=6):
    sc=bpy.context.scene; cycles(spp); sc.cycles.max_bounces=bounces; sc.cycles.transparent_max_bounces=24; sc.cycles.adaptive_threshold=noise_; sc.cycles.sample_clamp_indirect=6; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False; sc.cycles.use_light_tree=True
    sc.render.resolution_x=w; sc.render.resolution_y=round(w*(lat[1]-lat[0])/(2*lon)); sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=exp; sc.render.image_settings.file_format='PNG'; sc.render.use_persistent_data=False
    if os.environ.get('MASK'): maskmode(); sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.view_settings.exposure=0; sc.cycles.use_denoising=False; sc.cycles.adaptive_threshold=.1
    import time; t=time.time(); render(os.path.abspath(path)); print('shot',path,sc.render.resolution_x,sc.render.resolution_y,round(time.time()-t),'s',flush=True)
# the ship itself, dressed for a close look
NIGHT=[1.0]
def shipmat(n):
    if n in('teak','promfloor'): return teak()
    if n=='teakpale': return teak('teakpale',(1.1,1.05,.98))
    if n=='balcfloor': return teak('balc',(.8,.78,.74))
    if n=='pool': return water('pool','43c3d6',2.0,.22,True,.9*max(.12,NIGHT[0]))
    if n=='flow': return water('flow','4fb9e0',3.0,.3,True,.35)
    if n in('cabin','cabinglass'): return cabwin(k=1.6*NIGHT[0]+.02)
    if n in('railglass','pearlglass'): return glassm()
    if n=='domeglass': return pbr('domeg',(.012,.03,.06),.03)
    if n in('promwin','shopfront'): return pbr(n,(.05,.04,.03),.1,em='ffb060',emk=.9*NIGHT[0])
    if n=='globe': return pbr('globe',(1,1,1),.3,em='ffd9a0',emk=9*NIGHT[0]+.05)
    if n=='leaf': return leafm()
    if n=='turflime' or n=='green' or n=='turfblue':
        if n in XM: return XM[n]
        m=pbr(n,MAT[n][0],.95); q=noise(m,60,3,coords(m)); c=S(MAT[n][0]); lk(m,ramp(m,q.outputs[0],tuple(v*.55 for v in c),tuple(min(1,v*1.3) for v in c),.3,.7),bsdf(m).inputs['Base Color']); bump(m,q.outputs[0],.5,.03); return m
    c,r,mt=MAT[n]; return pbr(n,c,r,mt,coat=.35 if n.startswith('s_') else 0)
def place(name,B,L,mats=shipmat,tints=None):
    """instances of one small mesh"""
    base=load(B,'t_'+name,mats=mats); sc=bpy.context.scene
    for x,y,z,rot,s,*t in L:
        for o in base:
            q=o.copy(); q.location=(x,y,z); q.rotation_euler=(0,0,rot); q.scale=(s,s,s); sc.collection.objects.link(q)
    for o in base: bpy.data.objects.remove(o)
def theship(near=None,r=90,pal='dusk',lamps=True,drop=(),skip=(),edit=None):
    B=ship.build(); props.extra(B); [B.m.pop(k) for k in list(B.m) if k[0] in drop]; edit and edit(B); I=props.places(); load(B,'ship',mats=shipmat); seaplane()
    for k,f in props.TEMPL.items():
        if k in skip: continue
        b=Bag(); f(b); L=[p for p in I[k] if near is None or math.dist(p[:2],near)<r]; place(k,b,L)
    if lamps:
        for p in I['lamp']:
            if near is None or math.dist(p[:2],near)<r: lamp(p[0],p[1],p[2]+3.3*p[4],90,.24)
    return I
