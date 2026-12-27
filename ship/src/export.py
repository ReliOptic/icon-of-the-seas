# Bag + bakes -> ship.glb (few primitives, everything the shader needs on the vertices) and props.json
import json, struct, sys, os; from geo import *; import ship, props
from scipy.spatial import cKDTree
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bl.py')).read(); i=src.index('MAT=dict('); ns={}; exec(src[i:src.index('GLASS=')],ns); MAT=ns['MAT']
B=ship.build(); props.extra(B); I=props.places()
def bk(n,d):
    p=f'../out/bk_{n}.npy'; return np.load(p) if os.path.exists(p) else None
nv=sum(d['n'] for d in B.m.values()); K={n:bk(n,0) for n in('sky','warm','blue')}
for n in K:
    if K[n] is None or len(K[n])!=nv: print('no bake',n,None if K[n] is None else len(K[n]),nv); K[n]=np.full(nv,.6 if n=='sky' else 0.,np.float32)
WM,BM=6.0,6.0
enc=lambda v,m:np.sqrt(np.clip(v/m,0,1))
hexc=lambda h:[int(h[i:i+2],16) for i in(0,2,4)]
GROUP={**{k:'teak' for k in('teak','teakpale','balcfloor','promfloor')},**{k:'win' for k in('cabin','cabinglass')},'name':'name',**{k:'pool' for k in('pool','flow')},**{k:'glass' for k in('railglass','pearlglass')},'domeglass':'dome','leaf':'leaf'}
EM={'promwin':1.0,'shopfront':.95,'globe':1.0,'lobbyglass':.22,'hullwin':.16,'bridgeglass':.05,'roofwin':.12}
def expand(d,sm):
    V=np.concatenate(d['V']); UV=np.concatenate(d['UV']); tri=[];fi=[]
    for a,f in enumerate(d['F']):
        for k in range(1,len(f)-1): tri.append((f[0],f[k],f[k+1])); fi.append(a)
    T=np.array(tri); fi=np.array(fi); fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); ln=np.linalg.norm(fn,axis=1); ok=ln>1e-9; T,fi,fn=T[ok],fi[ok],fn[ok]
    if sm:
        # weld by position for normals only
        key=np.unique(np.round(V,3),axis=0,return_inverse=True)[1].ravel(); N=np.zeros((key.max()+1,3))
        for k in range(3): np.add.at(N,key[T[:,k]],fn)
        N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); return V,N[key],UV,T,np.arange(len(V))
    # flat: one normal per polygon; keep a vertex shared only between coplanar faces
    F=np.zeros((fi.max()+1,3)); np.add.at(F,fi,fn); F/=np.maximum(np.linalg.norm(F,axis=1,keepdims=True),1e-9); q=np.round(F*50).astype(np.int64); nk=(q[:,0]+60)*40000+(q[:,1]+60)*200+(q[:,2]+60)
    c=np.stack([T.ravel(),nk[np.repeat(fi,3)]],1); u,ix,inv=np.unique(c,axis=0,return_index=True,return_inverse=True); vi=u[:,0]; return V[vi],F[np.repeat(fi,3)[ix]],UV[vi],inv.reshape(-1,3),vi
def pack(items):
    """items: list of (mat,V,N,UV,T,bake(n,3)) -> merged arrays in three.js axes"""
    P=[];Ns=[];C=[];BK=[];U=[];X=[];n=0
    for mat,V,N,UV,T,b in items:
        c,r,mt=MAT[mat]; m=len(V); P.append(V); Ns.append(N); C.append(np.tile([*hexc(c),int(r*255)],(m,1))); e=EM.get(mat,0)
        BK.append(np.concatenate([b*255,np.full((m,1),e*255)],1)); U.append(UV); X.append(T+n); n+=m
    P=np.concatenate(P); P=np.stack([P[:,0]-182,P[:,2],-P[:,1]],1); N=np.concatenate(Ns); N=np.stack([N[:,0],N[:,2],-N[:,1]],1)
    return P.astype(np.float32),N.astype(np.float32),np.concatenate(C).astype(np.uint8),np.clip(np.concatenate(BK),0,255).astype(np.uint8),np.concatenate(U).astype(np.float32),np.concatenate(X).astype(np.uint32)
groups={}; off=0; sky_pts=[];
for (mat,sm),d in B.m.items():
    n=d['n']; b=np.stack([np.clip(K['sky'][off:off+n],0,1),enc(K['warm'][off:off+n],WM),enc(K['blue'][off:off+n],BM)],1); off+=n
    V,N,UV,T,src=expand(d,sm); b=b[src]
    if N.shape[0]==len(b):
        up=N[:,2]>.8; sky_pts.append(np.c_[V[up],b[up]])
    groups.setdefault(GROUP.get(mat,'paint'),[]).append((mat,V,N,UV,T,b))
SP=np.concatenate(sky_pts); kd=cKDTree(SP[:,:3])
# writer
bin_=b''; acc=[];bv=[];mesh=[];nodes=[]
def put(a,typ,ct,norm=False,target=34962):
    global bin_
    while len(bin_)%4: bin_+=b'\0'
    o=len(bin_); bin_+=a.tobytes(); bv.append(dict(buffer=0,byteOffset=o,byteLength=a.nbytes,target=target)); e=dict(bufferView=len(bv)-1,componentType=ct,count=len(a) if typ!='SCALAR' else a.size,type=typ)
    if norm: e['normalized']=True
    if typ=='VEC3' and ct==5126: e['min']=a.min(0).tolist(); e['max']=a.max(0).tolist()
    acc.append(e); return len(acc)-1
def emit(name,items,uv):
    P,N,C,BK,U,X=pack(items); at=dict(POSITION=put(P,'VEC3',5126),NORMAL=put(N,'VEC3',5126),COLOR_0=put(C,'VEC4',5121,True),_BAKE=put(BK,'VEC4',5121,True))
    if uv: at['TEXCOORD_0']=put(U,'VEC2',5126)
    mesh.append(dict(name=name,primitives=[dict(attributes=at,indices=put(X.ravel(),'SCALAR',5125,target=34963))])); nodes.append(dict(name=name,mesh=len(mesh)-1)); print(name,len(P),'v',len(X),'t')
rr=np.random.default_rng(4)
for g,it in groups.items():
    if g=='win': # alpha of the bake = this window's own brightness, the same for its whole quad
        P=[]
        for mat,V,N,UV,T,b in it:
            k=np.unique(np.c_[np.floor(UV[:,0]*8.),np.floor(UV[:,1]*4.),np.round((V[:,0]+V[:,1]*.31)/3.1),np.round(V[:,2]/2.6)],axis=0,return_inverse=True)[1].ravel(); 
            P.append((mat,V,N,UV,T,b))
        it=P
    emit(g,it,g in('win','name','leaf'))
inst={}
for name,fn in props.TEMPL.items():
    b=Bag(); fn(b); items={}
    for (mat,sm),d in b.m.items():
        V,N,UV,T,src=expand(d,sm); zmax=max(V[:,2].max(),.1); ao=np.clip(.55+.45*V[:,2:3]/max(V[:,2].max(),.5),0,1); 
        if mat in('leaf','frond'): N=V-[0,0,V[:,2].mean()*.8]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-6
        items.setdefault('leaf' if mat=='leaf' else 'paint',[]).append((mat,V,N,UV,T,np.c_[ao,np.zeros((len(V),2))]))
    for g,it in items.items():
        n0=len(mesh); P=[(m,V+[182,0,0],N,U,T,b) for m,V,N,U,T,b in it]; emit(f'i_{name}_{g}',P,g=='leaf')
    L=I[name]; A=np.array([p[:3] for p in L]); dist,ix=kd.query(A+[0,0,.05],k=6); lb=SP[ix][:,:,3:].mean(1)
    inst[name]=[[round(p[0]-182,2),round(p[2],2),round(-p[1],2),round(p[3],2),round(p[4],2),int(p[5]),*[int(v*255) for v in l]] for p,l in zip(L,lb)]; print(name,len(L))
js=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=mesh,accessors=acc,bufferViews=bv,buffers=[dict(byteLength=len(bin_))])
while len(bin_)%4: bin_+=b'\0'
js['buffers'][0]['byteLength']=len(bin_); j=json.dumps(js,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
open('../out/ship_raw.glb','wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(bin_))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(bin_),b'BIN\0')+bin_)
json.dump(inst,open('../out/props.json','w'),separators=(',',':')); print(os.path.getsize('../out/ship_raw.glb')/1e6,'MB')
