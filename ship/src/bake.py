# sky light, warm lamp light and blue flood light, path traced once and kept on the vertices
import sys, pickle, time; from bl import *; from geo import *; import ship, props, bpy
which=sys.argv[1]; spp=int(sys.argv[2]); clear(); B=ship.build(); props.extra(B); I=props.places(); cycles(spp); sc=bpy.context.scene; sc.cycles.use_denoising=False; sc.cycles.max_bounces=4; sc.cycles.use_adaptive_sampling=False
keys=list(B.m.keys()); Vs=[];Fs=[];mi=[];n=0; HIDE={'name','hullwin','navy','railglass','pearlglass','domeglass','slatrail','domeframe','roofline'}
vis=Bag()
off={}
for i,k in enumerate(keys):
    d=B.m[k]; V=np.concatenate(d['V']); off[k]=(n,len(V)); Vs.append(V); Fs+= [tuple(a+n for a in f) for f in d['F']]; mi+=[i]*len(d['F']); n+=len(V)
V=np.concatenate(Vs); me=bpy.data.meshes.new('all'); lt=np.array([len(f) for f in Fs],np.int32); li=np.fromiter((i for f in Fs for i in f),np.int32)
me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(li)); me.loops.foreach_set('vertex_index',li); me.polygons.add(len(Fs)); me.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(lt)[:-1]].astype(np.int32)); me.polygons.foreach_set('material_index',np.array(mi,np.int32)); me.update(calc_edges=True)
def mk(name,alb,em=0,ecol=(1,.72,.42),transp=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); d=nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(alb,alb,alb,1); s=d.outputs[0]
    if em: 
        a=nt.nodes.new('ShaderNodeAddShader'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*ecol,1); e.inputs[1].default_value=em; nt.links.new(d.outputs[0],a.inputs[0]); nt.links.new(e.outputs[0],a.inputs[1]); s=a.outputs[0]
    if transp:
        x=nt.nodes.new('ShaderNodeMixShader'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); x.inputs[0].default_value=transp; nt.links.new(s,x.inputs[1]); nt.links.new(t.outputs[0],x.inputs[2]); s=x.outputs[0]
    nt.links.new(s,o.inputs[0]); return m
WARM=dict(cabin=.55,cabinglass=.35,promwin=2.2,shopfront=2.5,lobbyglass=.35,pearlglass=.8)
for (m,s) in keys:
    em=WARM.get(m,0) if which=='warm' else 0
    if which=='blue' and m=='pool': em=1.6
    dark=m in('dark','navy','boot','hullwin','bridgeglass','lobbyglass')
    me.materials.append(mk(m,.08 if dark else .5,em,transp=.96 if m in HIDE else 0))
at=me.color_attributes.new('bk','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=at; ob=bpy.data.objects.new('all',me); sc.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; ob.select_set(True)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
def light(x,y,z,e,r=.3,col=(1,1,1),kind='POINT',rot=None):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='POINT': l.shadow_soft_size=r
    else: l.size=r
    o=bpy.data.objects.new('l',l); o.location=(x,y,z); o.rotation_euler=rot or (0,0,0); sc.collection.objects.link(o)
if which=='sky':
    g=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.05; mr.inputs[2].default_value=.05; mr.inputs[3].default_value=.22; mr.inputs[4].default_value=1
    nt.links.new(g.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],bg.inputs[1]); bg.inputs[0].default_value=(1,1,1,1)
else: bg.inputs[1].default_value=0
Z=ship.DZ
if which=='warm':
    for x in np.arange(37,292,6.5):
        for y in (-20.8,20.8): light(x,y,19.4,130)
    for p in I['lamp']: light(p[0],p[1],p[2]+3.3,170 if p[2]<30 else 260)
    for x in np.arange(122,226,6.5): light(x,-20,Z[17]-.9,90); 
    for x in np.arange(138,212,7): light(x,21.5,Z[16]-.9,90)
    for a in np.linspace(0,6.28,9): light(204+7*math.cos(a),2+6*math.sin(a),51.4,260); light(196+13*math.cos(a),2+9*math.sin(a),49.8,200)
    for x in np.arange(12,38,6): light(x,13,Z[15]+2.8,120); 
    for x in (6,9): light(x,-16,Z[15]+2.8,140)
    for x in np.arange(14,104,9): light(x,0,Z[7]+4,420)
    for x in np.arange(46,104,8): light(x,-21,Z[16]+4.2,240); light(x,16,Z[16]+4.2,240)
    for y in (-14,14): light(300,y*1.9,41.5,200); light(318,y,27.8,420)
    for x in (326,340,352): light(x,0,29.5,300); 
    for sd in (1,-1):
        for x in (333,341,349,356): light(x,sd*(ship.bow_y(x,22)+3.4),25.5,900)   # the bow floods of the night photograph
        for x in np.arange(244,312,8): light(x,sd*30.5,13.5,620)                       # on the name
        light(106,sd*11,Z[18]+3,500); light(147,sd*11,Z[18]+3,700)
    for x in (230,240): light(x,0,Z[19]+5,300)
if which=='blue':
    for sd in (1,-1):
        for x in (104,112,139,147): light(x,sd*21,Z[18]+3,1500); light(x,0,Z[18]+4,1000)
        for x in (252,262): light(x,sd*13,57.5,700)
        for z in (24,30,36): light(1,sd*16,z,900)
    for x in np.arange(46,100,9): light(x,-15,Z[16]+1.4,320)
    light(199,2,62,900)
sc.render.engine='CYCLES'; b=sc.render.bake; b.use_pass_direct=True; b.use_pass_indirect=True; b.use_pass_color=False; b.target='VERTEX_COLORS'; b.margin=0
t=time.time(); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS',use_clear=True); print('bake',which,round(time.time()-t,1),'s',len(li),'corners')
at=me.color_attributes['bk']; C=np.empty(len(li)*4,np.float32); at.data.foreach_get('color',C); C=C.reshape(-1,4)[:,:3].mean(1)
acc=np.zeros(len(V)); cnt=np.zeros(len(V)); np.add.at(acc,li,C); np.add.at(cnt,li,1); np.save(f'../out/bk_{which}.npy',(acc/np.maximum(cnt,1)).astype(np.float32))
print(which,np.percentile(acc/np.maximum(cnt,1),[5,25,50,75,95,99]))
