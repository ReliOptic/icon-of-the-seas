# one table of materials for the baked light (Cycles) and for the page (three.js), and the parts every room shares
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.abspath(HERE+'/../ship/src')); os.chdir(os.path.abspath(HERE+'/../ship/src'))
from kit import *
from mathutils import Matrix,Vector
W=HERE+'/'
# class: tex (scanned or drawn, tiled) paint (one colour) metal glow glass pearl print
MT={}
def M(nm_,k,c='ffffff',r=.5,**o): MT[nm_]=dict(k=k,c=c,r=r,**o)
TX=dict(cream=(W+'tex/cream',1.8),mosaic=(W+'tex/mosaic',1.5),carpet=(W+'tex/carpet',3.4),weave=(W+'tex/weave',.5),oak=(W+'../mats/oak_veneer_01',1.6),plank=(W+'../mats/laminate_floor_02',2.4),marble=(W+'../mats/marble_01',2.6),walnut=(W+'../mats/white_oak_veneer',1.6),teak=(W+'tex/teak',1.2),pool=(W+'tex/pool',.8),paver=(W+'tex/paver',1.6),turf=(W+'tex/turf',1.5),wave=(W+'tex/wave',2.4),rubber=(W+'tex/rubber',1.0),art=(W+'tex/art',1.),mural=(W+'tex/mural',1.),linen=(W+'tex/linen',.6))
def txf(t,s):
    b=TX[t][0]; return b+'_'+s+('.png' if '/tex/' in b else '.jpg')
NOBUMP=[False]
def cyc(n):
    """the Cycles side of a material"""
    if 'k_'+n in XM: return XM['k_'+n]
    s=MT[n]; k=s['k']
    if k=='film':
        m=pbr('k_'+n,(0,0,0),.4); t=N(m,'ShaderNodeTexImage'); t.image=img(s['t']+'.png'); lk(m,t.outputs[0],bsdf(m).inputs['Emission Color']); bsdf(m).inputs['Emission Strength'].default_value=s['e']; return m
    if k=='fall':
        m=glassm('k_'+n,(.86,.93,.96)); return m
    if k=='water': m=glassm('k_'+n,tuple(S(s['c']))); return m
    if k=='glass': m=glassm('k_'+n,tuple(S(s['c'])) if s['c']!='ffffff' else (.95,.97,.97)); return m
    if k=='glow': m=pbr('k_'+n,(0,0,0),.5,em=s['c'],emk=s['e']); return m
    m=pbr('k_'+n,s['c'],s['r'],1 if k=='metal' else 0,coat=.8 if k=='pearl' else 0); b=bsdf(m)
    if k=='tex':
        t,sc=TX[s['t']]; sc=s.get('s',sc); uv=N(m,'ShaderNodeTexCoord'); mp=N(m,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/sc,1/sc,1); mp.inputs['Rotation'].default_value=(0,0,s.get('rot',0)); lk(m,uv.outputs['UV'],mp.inputs[0])
        im=N(m,'ShaderNodeTexImage'); im.image=img(txf(s['t'],'d')); lk(m,mp.outputs[0],im.inputs[0]); mx=N(m,'ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; lk(m,im.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*S(s['c']),1); lk(m,mx.outputs[2],b.inputs['Base Color'])
        if not NOBUMP[0]:
            r=N(m,'ShaderNodeTexImage'); r.image=img(txf(s['t'],'r'),'Non-Color'); lk(m,mp.outputs[0],r.inputs[0]); ml=N(m,'ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=s['r']*2; lk(m,r.outputs[0],ml.inputs[0]); lk(m,ml.outputs[0],b.inputs['Roughness'])
            nn=N(m,'ShaderNodeTexImage'); nn.image=img(txf(s['t'],'n'),'Non-Color'); lk(m,mp.outputs[0],nn.inputs[0]); nm=N(m,'ShaderNodeNormalMap'); nm.inputs[0].default_value=s.get('n',1); lk(m,nn.outputs[0],nm.inputs[1]); lk(m,nm.outputs[0],b.inputs['Normal'])
    return m
def text(B,mat,s,at,h,face,font,depth=.03,align='CENTER'):
    """raised letters. at: middle of the line, face: azimuth they look toward"""
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=1; c.font=bpy.data.fonts.load(font,check_existing=True); c.extrude=depth/2/h; c.resolution_u=2; c.align_x=align; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); V=np.array([v.co[:] for v in me.vertices])*h; F=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o)
    n=np.array([math.cos(face),math.sin(face),0]); u=np.array([-n[1],n[0],0]); P=np.array(at)+V[:,:1]*u+(V[:,1:2]-h*.35)*[0,0,1]+V[:,2:]*n; B.add(mat,P,F)
def extr(B,mat,x0,x1,y0,y1,z0,z1,**k): boxm(B,mat,*sorted((x0,x1)),*sorted((y0,y1)),z0,z1,**k)
DL=[]
def downlights(B,P,z,r=.07,g='down',ring='wht'):
    for x,y in P:
        DL.append((x,y,z))
        B.add(g,[(x+r*math.cos(a),y+r*math.sin(a),z-.012) for a in np.linspace(0,2*math.pi,10,endpoint=False)][::-1],[tuple(range(10))])
        lathe(B,ring,[(r*1.02,-.012),(r*1.35,-.016),(r*1.42,0)],x,y,z,14)
LEAFY=('pachira','calathea','fern','island_tree','shrub','anthurium','periwinkle','searsia','jacaranda','potted_plant','grass_medium','tree_small','pine_sapling')
PROPS=[]
def prop(a,x,y,z,rot=0,s=1.,v=0,tint=None): PROPS.append((a,v,x,y,z,rot,s,tint))

# furniture: thinned once, tinted by name
AST=dict(modern_arm_chair_01=.32,mid_century_lounge_chair=.42,bar_chair_round_01=.12,coffee_table_round_01=.3,sofa_03=.32,sofa_02=.8,side_table_tall_01=.13,dining_chair_02=.10,modern_coffee_table_01=.28,Ottoman_01=.25,pachira_aquatica_01=.28,calathea_orbifolia_01=.30,fern_02=.55)
TINT=dict(teal='4f9296',terra='c4705a',sand='e0cfb2',blue='5b7fa8',grey='a9abb0',plum='8a4f72')
TPL={}; TRIS=dict(desk_lamp_arm_01=1800,island_tree_01=5200,island_tree_02=5200,shrub_02=1400,shrub_03=900,shrub_04=900,searsia_lucida=2200,anthurium_botany_01=900,periwinkle_plant=700,outdoor_table_chair_set_01=3200)
def template(a,v):
    """one variant as one mesh standing at the origin"""
    if (a,v) in TPL: return TPL[(a,v)]
    if os.path.exists(f'{AS}{a}/twigs.npz'): return twigs(a,v)
    L=lib(a); key=lambda n:(re.search(r'_([a-h])(?:_LOD0)?(?:\.\d+)?$',n) or re.search(r'_(0\d)(?:_LOD0)?(?:\.\d+)?$',n) or [0,n])[1]
    plantish=any(q in a for q in LEAFY) and not a.startswith('potted')
    if plantish: ks=sorted({key(n) for n,_,_ in L}); L=[q for q in L if key(q[0])==ks[v%len(ks)]]; o0=L[0][2].translation.copy()
    obs=[]
    for n,me,MM in L:
        me=me.copy(); MM=MM.copy(); 
        if plantish: MM.translation=MM.translation-o0
        me.transform(MM); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); obs.append(o)
    c=bpy.context; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in obs]; c.view_layer.objects.active=obs[0]
    if len(obs)>1: bpy.ops.object.join()
    o=c.view_layer.objects.active; m=o.modifiers.new('d','DECIMATE'); m.ratio=AST.get(a) or min(1,TRIS.get(a,2600)/sum(len(p.vertices)-2 for p in o.data.polygons)); me=bpy.data.meshes.new_from_object(o.evaluated_get(c.evaluated_depsgraph_get())); mats=list(o.data.materials); me.materials.clear(); [me.materials.append(x) for x in mats]
    for at in list(me.color_attributes): me.color_attributes.remove(at)
    bpy.data.objects.remove(o); me.name=f'T_{a}_{v}'; TPL[(a,v)]=me; return me
def twigs(a,v):
    """a tree as trunk and painted twigs (foliage.py)"""
    Z=np.load(f'{AS}{a}/twigs.npz'); g=1.18; cv=Z['cv'].reshape(-1,4,3); cv=(cv.mean(1,keepdims=True)+(cv-cv.mean(1,keepdims=True))*g).reshape(-1,3); V=np.r_[Z['tv'],cv]; F=np.r_[Z['tf'],Z['cf']+len(Z['tv'])]; U=np.r_[Z['tuv'],Z['cu']]; M=Z['M']; V=V@M[:3,:3].T; V-=[0,0,V[:,2].min()]; b=V[V[:,2]<.15]; V-=[*b[:,:2].mean(0),0] if len(b) else 0
    me=bpy.data.meshes.new(f'T_{a}_{v}'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(len(F))*3); me.polygons.foreach_set('loop_total',np.full(len(F),3)); u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',U.astype(np.float32).ravel()); k=len(Z['tf']); me.polygons.foreach_set('material_index',(np.arange(len(F))>=k).astype(np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True)
    # leaves take the light of the crown they sit on, not of the card they are painted on
    N0=np.array([x.vector[:] for x in me.vertex_normals]); mid=V[len(Z['tv']):].mean(0); o=V-mid; o/=np.linalg.norm(o,axis=1)[:,None]+1e-9; N1=N0.copy(); c=slice(len(Z['tv']),None); sg=np.sign((N0[c]*o[c]).sum(1))[:,None]; n=N0[c]*sg*.35+o[c]*.9+[0,0,.25]; N1[c]=n/np.linalg.norm(n,axis=1)[:,None]; me.normals_split_custom_set_from_vertices(N1.tolist())
    L=lib(a); bark=[m for m in L[0][1].materials if 'leaves' not in m.name][0]; me.materials.append(bark); m=bpy.data.materials.get('tw_'+a)
    if not m:
        m=pbr('tw_'+a,rough=.55); t=N(m,'ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{AS}{a}/textures/twigs_diff.png'); b=bsdf(m); lk(m,t.outputs[0],b.inputs['Base Color']); o_=[x for x in m.node_tree.nodes if x.type=='OUTPUT_MATERIAL'][0]; tr=N(m,'ShaderNodeBsdfTransparent'); mx=N(m,'ShaderNodeMixShader'); tl=N(m,'ShaderNodeBsdfTranslucent'); lk(m,t.outputs[0],tl.inputs[0]); m2=N(m,'ShaderNodeMixShader'); m2.inputs[0].default_value=.35; lk(m,b.outputs[0],m2.inputs[1]); lk(m,tl.outputs[0],m2.inputs[2]); gt=N(m,'ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.4; lk(m,t.outputs[1],gt.inputs[0]); lk(m,gt.outputs[0],mx.inputs[0]); lk(m,tr.outputs[0],mx.inputs[1]); lk(m,m2.outputs[0],mx.inputs[2]); lk(m,mx.outputs[0],o_.inputs[0])
    me.materials.append(m); TPL[(a,v)]=me; return me
TM={}
def tinted(m,t):
    if t is None or m is None: return m
    k=(m.name,t)
    if k in TM: return TM[k]
    q=m.copy(); b=q.node_tree.nodes.get('Principled BSDF'); s=b.inputs['Base Color']; mx=N(q,'ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*[min(1,x*1.5) for x in S(TINT[t])],1)
    if s.is_linked: lk(q,s.links[0].from_socket,mx.inputs[6])
    else: mx.inputs[6].default_value=s.default_value
    lk(q,mx.outputs[2],s); TM[k]=q; return q
def furnish():
    obs=[]
    for i,(a,v,x,y,z,rot,s,t) in enumerate(PROPS):
        me=template(a,v).copy()
        if t: 
            for j,m in enumerate(list(me.materials)): me.materials[j]=tinted(m,t)
        o=bpy.data.objects.new(f'P{i:03d}',me); bpy.context.scene.collection.objects.link(o); o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')@Matrix.Scale(s,4); obs.append(o)
    return obs

# soft things and rounded boxes, as plain geometry
def rbox(B,mat,x0,x1,y0,y1,z0,z1,r=.02,n=3,rot=0,c=None):
    """a box with round edges"""
    h=np.array([x1-x0,y1-y0,z1-z0])/2; o=np.array([x0+x1,y0+y1,z0+z1])/2; r=min(r,*(h*.98)); V=[];F=[];UV=[]
    t=[math.tan(math.radians(a)) for a in np.linspace(0,45,n+1)]; 
    for ax in range(3):
        for s in (1,-1):
            a,b=(ax+1)%3,(ax+2)%3; g=lambda H: np.r_[-H-r*0,[ -H+r-r*q for q in t[::-1][:0]],[]]
            la=np.r_[[-(h[a]-r)-r*q for q in t[::-1]],[(h[a]-r)+r*q for q in t]]; lb=np.r_[[-(h[b]-r)-r*q for q in t[::-1]],[(h[b]-r)+r*q for q in t]]; k=len(V); m=len(lb)
            for u in la:
                for v in lb:
                    p=np.zeros(3); p[a]=u; p[b]=v; p[ax]=s*h[ax]; q=np.clip(p,-(h-r),h-r); d=p-q; d/=np.linalg.norm(d)+1e-12; w=q+d*r; V.append(w); UV.append((w[a],w[b]) if ax!=0 else (w[1],w[2]))
            for i in range(len(la)-1):
                for j in range(m-1): f=(k+i*m+j,k+(i+1)*m+j,k+(i+1)*m+j+1,k+i*m+j+1); F.append(f if s>0 else f[::-1])
    V=np.array(V)
    if rot: c_,s_=math.cos(rot),math.sin(rot); V=np.c_[V[:,0]*c_-V[:,1]*s_,V[:,0]*s_+V[:,1]*c_,V[:,2]]
    B.add(mat,V+o,F,UV,True)
def rotm(rx=0,ry=0,rz=0): return np.array((Matrix.Rotation(rz,3,'Z')@Matrix.Rotation(ry,3,'Y')@Matrix.Rotation(rx,3,'X')))
def cushion(B,mat,x,y,z,a,b,c,rot=(0,0,0),seed=0,n=28,m=16):
    V=[]; sg=lambda v,e:np.sign(v)*abs(v)**e
    for j in range(m+1):
        t=-math.pi/2+math.pi*j/m
        for i in range(n):
            p=2*math.pi*i/n; X=a*sg(math.cos(p),.42)*sg(math.cos(t),.55); Y=b*sg(math.sin(p),.42)*sg(math.cos(t),.55); q=(abs(X)/a)**4+(abs(Y)/b)**4; V.append((X,Y,c*math.sin(t)*(1-.55*min(1,q))+.012*math.sin(X*19+seed)*math.cos(Y*15+seed*2)*math.cos(t)))
    V=np.array(V)@rotm(*rot).T+[x,y,z]; B.add(mat,V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)],None,True)
def cloth(B,mat,x0,x1,y0,y1,z,drop,sides='xXyY',seed=0,amp=.012,step=.045,th=.018):
    """a cloth laid on a bed: flat on top, folded over the named sides"""
    r=np.random.default_rng(seed); ph=r.uniform(0,6.28,8); U=np.arange(x0-(drop if 'x' in sides else 0),x1+(drop if 'X' in sides else 0)+1e-6,step); Vv=np.arange(y0-(drop if 'y' in sides else 0),y1+(drop if 'Y' in sides else 0)+1e-6,step); R=.05
    def fold(p,a,b):
        d=a-p if p<a else (p-b if p>b else 0); s=-1 if p<a else 1; e=a if p<a else b
        if d<=0: return p,0,0
        if d<R*1.57: t=d/R; return e+s*R*math.sin(t),R*(1-math.cos(t)),d
        return e+s*(R+.03*(d-R*1.57)),R+(d-R*1.57),d
    P=[]
    for v in Vv:
        for u in U:
            X,dx,ex=fold(u,x0,x1); Y,dy,ey=fold(v,y0,y1); w=amp*(math.sin(u*9+ph[0]+2*math.sin(v*4+ph[1]))+.6*math.sin(v*13+ph[2]+1.5*math.sin(u*5+ph[3]))+.5*math.sin((u+v)*17+ph[4])); hang=min(1,(ex+ey)/.25)
            if ey>.06: Y+=(1 if v>y1 else -1)*.028*hang*math.sin(u*21+ph[5]+math.sin(u*6))
            if ex>.06: X+=(1 if u>x1 else -1)*.028*hang*math.sin(v*21+ph[6]+math.sin(v*6))
            P.append((X,Y,z+w*(1-hang)-max(dx,dy)))
    n=len(U); m=len(Vv); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m-1) for i in range(n-1)]; UV=[(u,v) for v in Vv for u in U]; B.add(mat,P,F,UV,True)
def drapes(B,mat,x,ya,yb,z0,z1,n=9,amp=.045,axis='x'):
    ys=np.linspace(ya,yb,n*10); T=np.linspace(0,1,7); V=[(x+amp*math.sin((y-ya)/(yb-ya)*2*math.pi*n)*(.7+.3*(1-t))+.01*math.sin(y*9),y+.012*math.sin(t*5),z0+(z1-z0)*t) for t in T for y in ys]; k=len(ys); V=np.array(V)
    if axis=='y': V=V[:,[1,0,2]]
    B.add(mat,V,[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(6) for i in range(k-1)],[(y*1.4,t*(z1-z0)) for t in T for y in ys],True)
def leaves(B,mat,p,d,L,w,n=9,bend=.9,fold=.35):
    """one palm frond: a rib with leaflets hanging to both sides"""
    d=np.array(d,float); d/=np.linalg.norm(d); up=np.array([0,0,1.]); side=np.cross(d,up); side/=np.linalg.norm(side)+1e-9; P=[]; q=np.array(p,float); v=d.copy()
    for i in range(n+1): P.append(q.copy()); v=v-up*bend/n*(.5+i/n); v/=np.linalg.norm(v); q=q+v*L/n
    V=[];F=[]
    for i in range(1,n+1):
        for s in (1,-1):
            for h in (0,.5):
                if i==n and h: continue
                a=P[i]+(P[min(n,i+1)]-P[i])*h; t=(P[min(n,i+1)]-P[max(0,i-1)]); t/=np.linalg.norm(t); f=(i+h)/n; l=w*math.sin(math.pi*min(1,.12+f*.86))**.7; out=side*s*.86+t*.62-up*fold; out/=np.linalg.norm(out); wd=t*.028*(1.2-f*.4); k=len(V); mid=a+out*l*.55; tip=a+out*l-up*l*.22; V+=[a-wd,a+wd,mid+wd*1.1,mid-wd*1.1,tip]; F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    B.add(mat,V,F); tube(B,'stem',P,.016,4)
def palm(B,x,y,z,h=4.2,n=13,seed=0,lean=.25,L=2.1,trunk='bark',mat='palm'):
    r=np.random.default_rng(seed); a=r.random()*6.28; P=[(x+lean*math.cos(a)*(t**2),y+lean*math.sin(a)*(t**2),z+h*t) for t in np.linspace(0,1,9)]; tube(B,trunk,P,.11,9); top=np.array(P[-1])
    for i,t in enumerate(np.linspace(.08,.96,16)): p=np.array([np.interp(t,np.linspace(0,1,9),[q[k] for q in P]) for k in range(3)]); lathe(B,trunk,[(.12-.02*t,-.05),(.145-.03*t,.03),(.11-.02*t,.05)],p[0],p[1],p[2],9)
    lathe(B,'stem',[(.10,-.25),(.13,0),(.05,.35),(0,.5)],top[0],top[1],top[2],9)
    for i in range(n): b=2*math.pi*i/n*1.0+r.normal(0,.12); e=[.95,.55,.15][i%3]+r.normal(0,.08); leaves(B,mat,top+[0,0,.12],(math.cos(b),math.sin(b),e),L*r.uniform(.9,1.1),.52,11,1.0+.25*(i%3==2))

import subprocess
def ft(n): return subprocess.run(['fc-list',':','file'],capture_output=True,text=True).stdout.split(n)[0].split('\n')[-1]+n
F_S,F_M,F_R,F_B=ft('InterDisplay-SemiBold.otf'),ft('InterDisplay-Medium.otf'),ft('Caladea-Regular.ttf'),ft('Caladea-Bold.ttf')

NOLIT=('glow','glass','water','film','fall')
def use(**k):
    for n,(kd,c,r,*o) in k.items(): M(n,kd,c,r,**(o[0] if o else {}))
