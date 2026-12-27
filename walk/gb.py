# bake the light of one room: gb.py ROOM map|vtx|both ATLAS MAPSPP VTXSPP
import sys,ctypes,time,json,importlib,os; from rk import *
import face, rk, pickle, xatlas, meshoptimizer as mo
NAME=sys.argv[1]; MODE=sys.argv[2]; SZ=int(sys.argv[3]); SPP=int(sys.argv[4]); SPV=int(sys.argv[5]) if len(sys.argv)>5 else SPP
rm=importlib.import_module('r_'+NAME); R0=rm.R; OUTD=W+'bake/'+NAME+'/'; os.makedirs(OUTD,exist_ok=True)
DENS=R0['dens']
VL=R0['vl']
def flat(B):
    """per material: triangles with uv and normals"""
    G={}
    for (m,sm),d in B.m.items():
        V=np.concatenate(d['V']).astype(np.float32); UV=np.concatenate(d['UV']).astype(np.float32); T=[]
        for f in d['F']:
            if len(f)<=4: T+= [(f[0],f[i],f[i+1]) for i in range(1,len(f)-1)]
            else:                                                       # letters have holes only as faces: fan is wrong, so ear-cut
                P=V[list(f)]; n=np.zeros(3); 
                for a,b in zip(P,np.roll(P,-1,0)): n+=np.cross(a,b)
                ax=np.argsort(-np.abs(n)); k=ax[0]; q=P[:,[i for i in range(3) if i!=k]]; t=earcut.triangulate_float64(q.astype(float),np.array([len(q)],np.uint32)).reshape(-1,3)
                for a in t:
                    c=np.cross(P[a[1]]-P[a[0]],P[a[2]]-P[a[0]]); a=a if c@n>0 else a[::-1]; T.append(tuple(f[i] for i in a))
        T=np.array(T,np.int64); a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]; fn=np.cross(b-a,c-a); ar=np.linalg.norm(fn,axis=1); ok=ar>1e-9; T,fn,ar=T[ok],fn[ok],ar[ok]
        if sm:
            key=np.unique(np.round(V,4),axis=0,return_inverse=True)[1].ravel(); N0=np.zeros((key.max()+1,3)); [np.add.at(N0,key[T[:,i]],fn) for i in range(3)]; N0=N0[key]; N0/=np.linalg.norm(N0,axis=1,keepdims=True)+1e-12; VV,NN,UU,TT=V,N0,UV,T
        else:
            u=fn/ar[:,None]; idx=T.ravel(); nn=np.repeat(u,3,0); key=np.c_[idx,np.round(nn*50)].astype(np.int64); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); VV,NN,UU,TT=V[idx[ix]],nn[ix],UV[idx[ix]],inv.ravel().reshape(-1,3)
        g=G.setdefault(m,dict(v=[],n=[],u=[],t=[],k=0)); g['v'].append(VV); g['n'].append(NN); g['u'].append(UU); g['t'].append(TT+g['k']); g['k']+=len(VV)
    return {m:dict(v=np.concatenate(g['v']).astype(np.float32),n=np.concatenate(g['n']).astype(np.float32),u=np.concatenate(g['u']).astype(np.float32),t=np.concatenate(g['t']).astype(np.uint32)) for m,g in G.items()}
def unwrap(G,names,size):
    at=xatlas.Atlas(); 
    for m in names: at.add_mesh(G[m]['v']*DENS.get(m,DENS.get('*',.4)),G[m]['t'],G[m]['n'])
    co=xatlas.ChartOptions(); co.max_iterations=1; co.normal_deviation_weight=4; po=xatlas.PackOptions(); po.resolution=size; po.padding=2; po.bilinear=True; po.create_image=False; po.bruteForce=False
    lo,hi=4.,60.; best=None
    t=time.time(); po.texels_per_unit=0; at.generate(co,po); print('atlas',at.width,at.height,'util',round(at.utilization,2),'tpu',round(at.texels_per_unit,1),'charts',at.chart_count,round(time.time()-t,1),'s',flush=True)
    for i,m in enumerate(names):
        vm,idx,uv=at[i]; g=G[m]; g.update(v=g['v'][vm],n=g['n'][vm],u=g['u'][vm],t=idx.astype(np.uint32),l=(uv*[1,1]).astype(np.float32))
    return at.width,at.height
def mesh(name,g,mat):
    me=bpy.data.meshes.new(name); t=g['t']; me.vertices.add(len(g['v'])); me.vertices.foreach_set('co',g['v'].ravel()); me.loops.add(t.size); me.loops.foreach_set('vertex_index',t.ravel().astype(np.int32)); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start',np.arange(0,t.size,3,dtype=np.int32)); u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',g['u'][t.ravel()].ravel())
    if 'l' in g: u=me.uv_layers.new(name='LM'); u.data.foreach_set('uv',g['l'][t.ravel()].ravel())
    me.update(calc_edges=True); me.normals_split_custom_set(g['n'][t.ravel()]); me.materials.append(mat); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def diffused(m):
    """for the bake: metal takes light like grey paint, so that it knows how much reaches it"""
    b=m.node_tree.nodes.get('Principled BSDF')
    if b and b.inputs['Metallic'].default_value>.5: b.inputs['Metallic'].default_value=0; b.inputs['Base Color'].default_value=(.45,.45,.45,1)
    return m
def setbake(spp):
    sc=bpy.context.scene; cycles(spp); sc.cycles.use_denoising=False; sc.cycles.max_bounces=6; sc.cycles.diffuse_bounces=5; sc.cycles.glossy_bounces=1; sc.cycles.transparent_max_bounces=16; sc.cycles.sample_clamp_indirect=8; sc.cycles.use_adaptive_sampling=False; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False; sc.cycles.use_light_tree=True; b=sc.render.bake; b.use_pass_direct=True; b.use_pass_indirect=True; b.use_pass_color=False; b.margin=0; return sc
def probes():
    """little open boxes that remember the light from six sides"""
    g=R0['grid']; P=[(g['o'][0]+i*g['d'][0],g['o'][1]+j*g['d'][1],g['o'][2]+k*g['d'][2]) for k in range(g['n'][2]) for j in range(g['n'][1]) for i in range(g['n'][0])]; P=np.array(P,np.float32); s=.05; D=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float); V=[];N_=[];T=[]
    for p in P:
        for d in D:
            a=np.cross(d,[0,0,1.] if abs(d[2])<.5 else [1.,0,0]); b=np.cross(d,a); k=len(V); c=p+d*s; V+=[c-a*s-b*s,c+a*s-b*s,c+a*s+b*s,c-a*s+b*s]; N_+=[d]*4; q=[(0,1,2),(0,2,3)]; q=q if np.cross(V[k+1]-V[k],V[k+2]-V[k])@d>0 else [(0,2,1),(0,3,2)]; T+=[(k+x,k+y,k+z) for x,y,z in q]
    V=np.array(V,np.float32); return P,dict(v=V,n=np.array(N_,np.float32),u=np.zeros((len(V),2),np.float32),t=np.array(T,np.uint32))
def make():
    clear(); rk.NOBUMP[0]=True; B=rm.build(); G=flat(B); tt=time.time(); rep=face.turn(G,face.eyes(NAME,R0),[m for m in G if MT[m]['k'] in ('glass','water','fall')]); print('turned',sum(x[0] for x in rep.values()),round(time.time()-tt),'s',flush=True); pr=furnish(); rm.lights()
    lit=[m for m in G if MT[m]['k'] not in NOLIT and m not in VL]; w,h=unwrap(G,lit,SZ) if lit else (4,4); O={m:mesh(m,g,diffused(cyc(m))) for m,g in G.items()}; return G,lit,O,pr,(w,h)
t0=time.time(); G,lit,O,pr,(w,h)=make(); print('scene',round(time.time()-t0),'s; mapped',sum(len(G[m]['t']) for m in lit),'tris',flush=True)
for o in pr: [diffused(m) for m in o.data.materials if m]
import pickle
if MODE in ('map','both'):
    im=bpy.data.images.new('LM',w,h,float_buffer=True,alpha=True); im.colorspace_settings.name='Non-Color'; bpy.ops.object.select_all(action='DESELECT')
    for m in lit:
        o=O[m]; o.select_set(True); o.data.uv_layers['LM'].active=True; o.data.uv_layers['UVMap'].active_render=True; mt=o.data.materials[0]; n=N(mt,'ShaderNodeTexImage'); n.image=im; mt.node_tree.nodes.active=n
        for x in list(mt.node_tree.nodes):                              # the drawn textures keep their own uv
            if x.type=='TEX_COORD': u=N(mt,'ShaderNodeUVMap'); u.uv_map='UVMap'; [lk(mt,u.outputs[0],l.to_socket) for l in list(x.outputs['UV'].links)]
    bpy.context.view_layer.objects.active=O[lit[0]]; sc=setbake(SPP); sc.render.bake.target='IMAGE_TEXTURES'; t=time.time(); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='IMAGE_TEXTURES',use_clear=True,margin=0); print('map',w,h,SPP,round(time.time()-t),'s',flush=True)
    A=np.empty(w*h*4,np.float32); im.pixels.foreach_get(A); np.save(OUTD+'lm.npy',A.reshape(h,w,4)); pickle.dump(dict(G=G,lit=lit,wh=(w,h)),open(OUTD+'geo.pkl','wb'))
if MODE in ('vtx','both'):
    if MODE=='both':
        for m in lit:
            for x in O[m].data.materials[0].node_tree.nodes: x.select=False
    SPP=SPV
    def hide(o): o.visible_diffuse=o.visible_shadow=o.visible_glossy=o.visible_transmission=False
    P,pg=probes(); O['_probe']=mesh('_probe',pg,pbr('probe',(.5,.5,.5),1)); hide(O['_probe'])
    pickle.dump(dict(G=G,lit=lit,wh=(w,h)),open(OUTD+'geo.pkl','wb'))
    # every corner gets a small tile of its own, a hair above the surface, that no ray can see: a ray that starts on a shared corner would meet its neighbours at once
    names=[m for m in G if m in VL and MT[m]['k'] not in NOLIT]; Vs=[G[m]['v'] for m in names]; Ns=[G[m]['n'] for m in names]
    for o in pr:
        me=o.data; n=len(me.vertices); c=np.empty(n*3,np.float32); me.vertices.foreach_get('co',c); q=np.empty(n*3,np.float32); me.vertices.foreach_get('normal',q); Mw=np.array(o.matrix_world); c=c.reshape(-1,3)@Mw[:3,:3].T+Mw[:3,3]; q=q.reshape(-1,3)@np.linalg.inv(Mw[:3,:3]); Vs.append(c); Ns.append(q/np.maximum(np.linalg.norm(q,axis=1),1e-9)[:,None])
    tag=names+[p.name for p in pr]; size=[len(v) for v in Vs]; V=np.concatenate(Vs).astype(np.float64); Q=np.concatenate(Ns).astype(np.float64); Q[~np.isfinite(Q).all(1)|(np.linalg.norm(Q,axis=1)<.5)]=[0,0,1]; key=np.c_[np.round(V*400),np.round(Q*12)].astype(np.int64); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); v,q=V[ix],Q[ix]; print('corners',len(V),'->',len(v),flush=True)
    a_=np.cross(q,np.where(np.abs(q[:,2:])<.8,[[0,0,1.]],[[1.,0,0]])); a_/=np.linalg.norm(a_,axis=1)[:,None]; b_=np.cross(q,a_); c=v+q*.004; e=.0015; tri=np.stack([c+a_*e,c-a_*e*.5+b_*e*.87,c-a_*e*.5-b_*e*.87],1).reshape(-1,3); smp=mesh('_s',dict(v=tri.astype(np.float32),n=np.repeat(q,3,0).astype(np.float32),u=np.zeros((len(tri),2),np.float32),t=np.arange(len(tri),dtype=np.uint32).reshape(-1,3)),pbr('smp',(.5,.5,.5),1)); hide(smp)
    R_={}; sc=setbake(SPP); sc.render.bake.target='VERTEX_COLORS'
    def bake(o,sp):
        me=o.data; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; c=me.color_attributes.new('bk','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=me.color_attributes['bk']; sc.cycles.samples=sp; t=time.time(); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS',use_clear=True); print('baked',len(me.loops),sp,round(time.time()-t),'s',flush=True)
        n=len(me.loops); C_=np.empty(n*4,np.float32); me.color_attributes['bk'].data.foreach_get('color',C_); vi=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',vi); nv=len(me.vertices); acc=np.zeros((nv,3)); k=np.zeros(nv); np.add.at(acc,vi,C_.reshape(-1,4)[:,:3]); np.add.at(k,vi,1); return (acc/np.maximum(k,1)[:,None]).astype(np.float32)
    sl=bake(smp,SPP).reshape(-1,3,3).mean(1)
    # neighbours that look the same way share their light
    from scipy.spatial import cKDTree
    d,j=cKDTree(v).query(v,k=9,distance_upper_bound=R0.get('blur',.35),workers=-1); ok=np.isfinite(d); j=np.where(ok,j,0); w=ok*np.exp(-(np.where(ok,d,9)/(R0.get('blur',.35)*.4))**2)*(np.einsum('ij,ikj->ik',q,q[j]).clip(0,1)**12); w[:,0]=np.maximum(w[:,0],1e-3)
    for _ in range(2): sl=(sl[j]*w[...,None]).sum(1)/w.sum(1)[:,None]
    sl=sl[inv]; k=0
    for m,n in zip(tag,size): R_[m]=sl[k:k+n].astype(np.float32); k+=n
    R_['_probe']=bake(O['_probe'],max(96,SPP*4))
    T={}
    for (a,v),me in TPL.items():
        me.calc_loop_triangles(); T[(a,v)]=dict(v=np.array([x.co[:] for x in me.vertices],np.float32),n=np.array([x.vector[:] for x in me.vertex_normals],np.float32),t=np.array([t.vertices[:] for t in me.loop_triangles],np.uint32),m=np.array([t.material_index for t in me.loop_triangles]),luv=np.array([x.uv[:] for x in me.uv_layers[0].data],np.float32),lt=np.array([t.loops[:] for t in me.loop_triangles],np.uint32),mats=[[ (n.image.filepath_raw or n.image.name) for n in m.node_tree.nodes if n.type=='TEX_IMAGE'] for m in me.materials])
    pickle.dump(dict(R=R_,P=P,T=T,props=PROPS,names=names),open(OUTD+'vtx.pkl','wb'))
