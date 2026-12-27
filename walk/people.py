# walkers and talkers: Microsoft Rocketbox avatars (MIT, (c) 2020 Microsoft) -> small skinned meshes and short loops
import bpy,sys,os,json,glob,numpy as np
from mathutils import Matrix,Quaternion
from PIL import Image
R='../people/rb/Assets/'; OUT='people/'; os.makedirs(OUT,exist_ok=True)
F='Bip01 '; KEEP=[F+k for k in ('Pelvis','Spine','Spine1','Spine2','Neck','Head')]
for s in 'LR': KEEP+=[F+s+' '+k for k in ('Clavicle','UpperArm','Forearm','Hand','Finger0','Finger1','Finger2','Finger3','Finger4','Thigh','Calf','Foot','Toe0')]
K={k:i for i,k in enumerate(KEEP)}
def parent(n):
    k=n[6:]; T=dict(Spine='Pelvis',Spine1='Spine',Spine2='Spine1',Neck='Spine2',Head='Neck')
    if k=='Pelvis': return -1
    if k in T: return K[F+T[k]]
    s,q=k.split(' '); U=dict(UpperArm='Clavicle',Forearm='UpperArm',Hand='Forearm',Calf='Thigh',Foot='Calf',Toe0='Foot'); 
    if q=='Clavicle': return K[F+'Spine2']      # the rig hangs it on the neck; the spine is steadier
    if q=='Thigh': return K[F+'Pelvis']
    return K[F+s+' '+(U.get(q) or 'Hand')]
PAR=[parent(k) for k in KEEP]
def near(n,ar):
    b=ar.data.bones[n]
    while b.name not in K: b=b.parent
    return K[b.name]
def fresh(p):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=p,ignore_leaf_bones=False); return [o for o in bpy.data.objects if o.type=='ARMATURE'][0]
def avatar(name):
    ar=fresh(f'{R}Avatars/Adults/{name}/Export/{name}.fbx'); W=ar.matrix_world; ob=[o for o in bpy.data.objects if o.type=='MESH'][0]; me=ob.data
    rest=np.array([np.array(W@ar.data.bones[k].matrix_local) for k in KEEP]); rest[:,:3,:3]/=np.linalg.norm(rest[:,:3,:3],axis=1,keepdims=True)
    # atlas: body | head over hair
    tx=f'{R}Avatars/Adults/{name}/Textures/'; g=lambda s:Image.open(glob.glob(tx+'*_'+s+'.tga')[0]); at=Image.new('RGBA',(1536,1024),(0,0,0,255)); 
    for s,p,z in (('body_color',(0,0),1024),('head_color',(1024,0),512),('opacity_color',(1024,512),512)):
        try: at.paste(g(s).convert('RGBA').resize((z,z),Image.LANCZOS) if s=='opacity_color' else Image.merge('RGBA',(*g(s).convert('RGB').resize((z,z),Image.LANCZOS).split(),Image.new('L',(z,z),255))),p)
        except IndexError: print(name,'no',s)
    slot=[0 if 'body' in m.name else 1 if 'head' in m.name else 2 for m in me.materials]; RECT=[(0,0,2/3,1),(2/3,0,1/3,.5),(2/3,.5,1/3,.5)]
    gi=[near(g.name,ar) if g.name in ar.data.bones else 0 for g in ob.vertex_groups]; res={}
    for lod,ratio in (('a',.72),('b',.2)):
        c=ob.copy(); c.data=me.copy(); bpy.context.scene.collection.objects.link(c); c.modifiers.clear(); m=c.modifiers.new('d','DECIMATE'); m.ratio=ratio; dg=bpy.context.evaluated_depsgraph_get(); e=c.evaluated_get(dg); q=bpy.data.meshes.new_from_object(e); q.calc_loop_triangles(); MW=np.array(ob.matrix_world)
        co=np.empty(len(q.vertices)*3,np.float32); q.vertices.foreach_get('co',co); co=co.reshape(-1,3)@MW[:3,:3].T+MW[:3,3]; uv=np.empty(len(q.loops)*2,np.float32); q.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
        nr=np.array([v.vector for v in q.corner_normals],np.float32)@np.linalg.inv(MW[:3,:3]); nr/=np.linalg.norm(nr,axis=1,keepdims=True); W8=np.zeros((len(co),len(KEEP)),np.float32)
        for v in q.vertices:
            for x in v.groups: W8[v.index,gi[x.group]]+=x.weight
        L=np.array([t.loops for t in q.loop_triangles]); mi=np.array([slot[t.material_index] for t in q.loop_triangles]); vi=np.array([l.vertex_index for l in q.loops]); lm=np.zeros(len(vi),int); lm[L.ravel()]=np.repeat(mi,3)
        r=np.array(RECT)[lm]; u=np.c_[r[:,0]+np.clip(uv[:,0]%1.0001,0,1)*r[:,2],r[:,1]+np.clip(1-uv[:,1]%1.0001,0,1)*r[:,3]]
        key=np.c_[vi,np.round(u*4096),np.round(nr*24)].astype(np.int64); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel()
        ws=W8[vi[ix]]; top=np.argsort(-ws,1)[:,:4]; w=np.take_along_axis(ws,top,1); w/=w.sum(1,keepdims=True)+1e-9; T=inv[L]; order=np.argsort(mi==2,kind='stable'); T=T[order]
        res[lod]=dict(p=co[vi[ix]],n=nr[ix],u=u[ix],j=top.astype(np.uint8),w=w,i=T.astype(np.uint32),cut=int((mi!=2).sum()*3))
    np.savez(OUT+name+'.npz',rest=rest,**{f'{l}_{k}':v for l,d in res.items() for k,v in d.items()}); at.save(OUT+name+'.webp',quality=78,method=5,alpha_quality=70)
    print(name,{l:(len(d['p']),len(d['i']),d['cut']//3) for l,d in res.items()},'h',res['a']['p'][:,2].max().round(2),os.path.getsize(OUT+name+'.webp')//1000,'KB',flush=True)
def clip(tag,path,step=3,want=(4.5,8.0),walk=False):
    ar=fresh(R+'Animations/'+path); sc=bpy.context.scene; a,b=[int(x) for x in ar.animation_data.action.frame_range]; fr=list(range(a,b+1,step)); Q=np.empty((len(fr),len(KEEP),3,3)); P=np.empty((len(fr),3)); W=ar.matrix_world
    for i,f in enumerate(fr):
        sc.frame_set(f); W=np.array(ar.matrix_world)
        for k,n in enumerate(KEEP):
            m=W@np.array(ar.pose.bones[n].matrix); q=m[:3,:3]; Q[i,k]=q/np.linalg.norm(q,axis=0); 
            if k==0: P[i]=m[:3,3]
    dt=step/30; v=None
    if walk:
        d=P[-1]-P[0]; speed=np.linalg.norm(d[:2])/((len(fr)-1)*dt); ang=np.arctan2(d[1],d[0]); t=np.arange(len(fr))*dt; P=P-np.outer(t,[d[0],d[1],0])/((len(fr)-1)*dt); want=(.8,3.2); v=float(speed); 
    # the span whose end meets its start
    best=(9e9,0,0); lo,hi=int(want[0]/dt),int(want[1]/dt); D=lambda i,j:((Q[i]-Q[j])**2).sum()+4*((P[i]-P[j])**2).sum()
    for i in range(0,max(1,len(fr)-lo-1)):
        for j in range(i+lo,min(i+hi,len(fr)-1)):
            e=D(i,j)+D(i+1,j+1 if j+1<len(fr) else j)
            if e<best[0]: best=(e,i,j)
    if walk: best=(D(0,len(fr)-1),0,len(fr)-1)
    e,i,j=best; n=j-i; Q2=Q[i:j].copy(); P2=P[i:j].copy(); w=min(6,n//4) 
    for q in range(0 if walk else w):                                                 # ease the last frames into the first
        s=(q+1)/(w+1); z=n-w+q; k0=i-(w-q)
        if k0>=0: Q2[z]=Q2[z]*(1-s)+Q[k0]*s; P2[z]=P2[z]*(1-s)+P[k0]*s
    U,_,Vt=np.linalg.svd(Q2); Q2=U@Vt; qs=np.array([[Matrix(m).to_quaternion()[:] for m in f] for f in Q2]); 
    for f in range(1,len(qs)): qs[f][(qs[f]*qs[f-1]).sum(1)<0]*=-1
    np.savez(OUT+'clip_'+tag+'.npz',q=qs,p=P2,dt=dt); print('clip',tag,'frames',len(fr),'->',n,'err',round(float(e),3),'z',P2[:,2].mean().round(2),'v',v and round(v,2),'ang',walk and round(float(np.degrees(ang))),flush=True); return dict(tag=tag,n=n,dt=dt,v=v)
if __name__=='__main__':
    if sys.argv[1]=='av': [avatar(n) for n in sys.argv[2:]]
    else:
        X='all_animations_max_motextr_static/'; Y='all_animations_max_motextr_xy/'
        for g in sys.argv[2]:
            for t,p,w in (('idle',X+'%s_idle_neutral_01',0),('talk',X+'%s_gestic_talk_relaxed_01',0),('talk2',X+'%s_gestic_talk_neutral_02',0),('listen',X+'%s_gestic_listen_relaxed_01',0),('sit',X+'%s_sit_chair_idle_relaxed_01',0),('sitt',X+'%s_sit_table_idle_relaxed_01',0),('text',X+'%s_cell_phone_textmessage',0),('drink',X+'%s_drink_idle',0),('walk',Y+'%s_walk_neutral_02',1),('stroll',Y+'%s_walk_stroll_01',1)): clip(g+'_'+t,p%g+'.max.fbx',walk=bool(w),step=2 if w else 3)
