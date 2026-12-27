# geometry, light and furniture of one room -> room files for the page
from calm import spread
import sys,ctypes,glob,os; import bpy; ctypes.CDLL(sorted(glob.glob(os.path.abspath('../bl/lib/libtbb.so.12.*')))[0],mode=ctypes.RTLD_GLOBAL)
import oidn, pickle, json, numpy as np, struct
from PIL import Image
from scipy.ndimage import distance_transform_edt as EDT
import meshoptimizer as mo, xatlas
sys.argv=[sys.argv[0]]+sys.argv[1:]; NAME=sys.argv[1]; Q=int(sys.argv[2]) if len(sys.argv)>2 else 80
W=os.path.dirname(os.path.abspath(__file__))+'/'; OUT=W+'../ship/app/pub/hall/'; os.makedirs(OUT,exist_ok=True)
sys.path.insert(0,W); import importlib; rm=importlib.import_module('r_'+NAME); from rk import MT,TX,S,TINT,AS; R0=rm.R; BK=W+'bake/'+NAME+'/'

D=pickle.load(open(BK+'geo.pkl','rb')); X=pickle.load(open(BK+'vtx.pkl','rb')); G,lit=D['G'],D['lit']; LMK,LMM=24.,16.
DIM=R0.get('dim',[])            # rooms behind glass, lit too hard by their own lamps: (lo,hi,factor)
def dimk(v):
    k=np.ones(len(v),np.float32)
    for lo,hi,f in DIM: k[np.all((v>np.array(lo))&(v<np.array(hi)),1)]=f
    return k
def calm(m,rad,it):
    """a polished curve shows every speck: its light is shared over a hand's breadth"""
    from scipy.spatial import cKDTree
    v,q,l=G[m]['v'],G[m]['n'],X['R'][m].copy(); d,j=cKDTree(v).query(v,k=28,distance_upper_bound=rad*2.2,workers=-1); ok=np.isfinite(d); j=np.where(ok,j,0); w=ok*np.exp(-(np.where(ok,d,9)/rad)**2)*(np.einsum('ij,ikj->ik',q,q[j]).clip(0,1)**6); w[:,0]=np.maximum(w[:,0],1e-3)
    for _ in range(it): l=(l[j]*w[...,None]).sum(1)/w.sum(1)[:,None]
    X['R'][m]=l.astype(np.float32)
[calm(m,.34,2) for m in X['R'] if m in G and len(G[m]['v'])<400000]
for m in X['R']:
    if DIM and m in G: X['R'][m]=X['R'][m]*dimk(G[m]['v'])[:,None]
enc=lambda x:np.log2(1+np.clip(x,0,LMM)*LMK)/np.log2(1+LMM*LMK)
# ---- the map: noise out, gaps filled from the nearest lit point, then 8 bits on a curve
A=np.load(BK+'lm.npy'); h,w=A.shape[:2]; m=np.zeros((h,w),bool)
from PIL import ImageDraw
im=Image.new('1',(w,h)); dr=ImageDraw.Draw(im)
for k in lit:
    l=G[k]['l']*[w,h]
    for t in G[k]['t']: dr.polygon([tuple(l[i]) for i in t],fill=1)
m=np.asarray(im); raw=A[...,:3].astype(np.float32); have=raw.sum(-1)>0; ok=m&have; idx=EDT(~ok,return_distances=False,return_indices=True); fill=raw[idx[0],idx[1]]
SOFT=R0.get('soft',.55)
def denoise(a):
    d=oidn.NewDevice(); oidn.CommitDevice(d); f=oidn.NewFilter(d,'RTLightmap'); out=np.zeros_like(a); oidn.SetSharedFilterImage(f,'color',a,oidn.FORMAT_FLOAT3,a.shape[1],a.shape[0]); oidn.SetSharedFilterImage(f,'output',out,oidn.FORMAT_FLOAT3,a.shape[1],a.shape[0]); oidn.CommitFilter(f); oidn.ExecuteFilter(f); print('oidn',oidn.GetDeviceError(d)); return out
fill=np.ascontiguousarray(fill); den=denoise(fill); den=spread(den,ok); im2=Image.new('L',(w,h),255); dr2=ImageDraw.Draw(im2); im=Image.new('1',(w,h)); dr=ImageDraw.Draw(im); [dr.polygon([tuple(q) for q in (G[k]['l']*[w,h])[t]],fill=1) for k in lit if MT[k]['k']!='tex' for t in G[k]['t']]; [dr2.polygon([tuple(q) for q in (G[k]['l']*[w,h])[t]],fill=int(255*f)) for k in lit if DIM for f,t in zip(dimk(G[k]['v'][G[k]['t']].mean(1)),G[k]['t']) if f<1]; den=den*(np.asarray(im2)/255.)[...,None].astype(np.float32); den=spread(den,ok&np.asarray(im),n=44,s=SOFT); den=den[idx[0],idx[1]]; print('light p5..99',np.percentile(den[ok].mean(-1),[5,25,50,75,95,99]).round(3))
r=np.random.default_rng(1); e=enc(den); Image.fromarray((np.clip(e*255+.5,0,255)).astype(np.uint8)).save(OUT+NAME+'_l.webp',quality=Q,method=6)
print('map',w,h,os.path.getsize(OUT+NAME+'_l.webp')//1000,'KB')
# ---- buffers
B=[]; J=dict(meshes=[],props=[],k=[LMK,LMM])
def vb(a):
    a=np.ascontiguousarray(a); 
    if a.dtype.itemsize*a.shape[1]%4: raise SystemExit('stride')
    b=mo.encode_vertex_buffer(a,len(a),a.dtype.itemsize*a.shape[1]); B.append(bytes(b)); return [len(B)-1,len(a),a.dtype.itemsize*a.shape[1]]
def ib(t,n): b=mo.encode_index_buffer(t.ravel().astype(np.uint32),t.size,n); B.append(bytes(b)); return [len(B)-1,int(t.size),4]
PS=min(R0.get('ps',600.),3000. if NAME=='cabin' else 360.); J['ps']=PS
qp=lambda v:np.c_[np.round(np.c_[v[:,0],v[:,2],-v[:,1]]*PS),np.zeros(len(v))].astype(np.int16)              # ship axes -> page axes (y up)
qn=lambda n,e=4:np.c_[np.clip(np.round(np.c_[n[:,0],n[:,2],-n[:,1]]*127/e)*e,-127,127),np.zeros(len(n))].astype(np.int8)
q8=lambda c,e=1:np.clip(np.round(c*255/e)*e,0,255).astype(np.uint8)
def order(t,arrs):
    n=len(arrs[0]); t2=np.array(mo.optimize_vertex_cache(np.zeros(t.size,np.uint32),t.ravel().astype(np.uint32),t.size,n)) if 0 else None
    # triangles by place along the room, corners in the order they are used
    c=arrs[0][t].mean(1); key=np.lexsort((c[:,1].round(0),c[:,0].round(0),c[:,2].round(0))); t=t[key]; u,first=np.unique(t.ravel(),return_index=True); o=u[np.argsort(first)]; inv=np.full(n,-1,np.int64); inv[o]=np.arange(len(o)); return inv[t].astype(np.uint32),[a[o] for a in arrs]
def add(kind,names,o):
    v,n,u,l,c,q,t=[],[],[],[],[],[],[]; k=0
    for m in names:
        g=G[m]; s=MT[m]; N=len(g['v']); v.append(g['v']); n.append(g['n']); u.append(g['u']); t.append(g['t']+k); k+=N
        col=np.array(S(s['c'])); c.append(np.tile([*(col**(1/2.2)),s['r']],(N,1))); l.append(g.get('l',np.zeros((N,2),np.float32))); q.append(X['R'][m] if m in X['R'] else np.zeros((N,3),np.float32))
    v,n,u,l,c,q,t=[np.concatenate(a) for a in (v,n,u,l,c,q,t)]; t,(v,n,u,l,c,q)=order(t,[v,n,u,l,c,q]); d=dict(kind=kind,**o); d['p']=vb(qp(v)); d['i']=ib(t,len(v))
    if kind!='glass': d['n']=vb(qn(n,1 if kind in ('pearl','metal') else 4))
    if o.get('uv'): sc=o['uv']; d['u']=vb(np.round(u*(300. if np.abs(u).max()<109 else 200.)).astype(np.int16)); d['us']=300. if np.abs(u).max()<109 else 200.
    if o.get('lm'): d['l']=vb(np.round(l*65535).clip(0,65535).astype(np.uint16))
    else: d['q']=vb(np.c_[q8(enc(q),1 if kind=='pearl' else 2),np.zeros(len(q),np.uint8)])
    if o.get('c'): d['c']=vb(q8(c))
    J['meshes'].append(d); print(kind,o.get('t',''),len(v),'v',len(t),'t')
K=lambda k,L:[m for m in G if MT[m]['k']==k and (m in lit)==L and m!='_t']
for m in K('tex',True): s=MT[m]; add('tex',[m],dict(name=m,t=s['t'],s=TX[s['t']][1],col=[round(x,4) for x in S(s['c'])],r=s['r'],uv=1,lm=1))
[add(k,L,o) for k,L,o in (('paint',K('paint',True),dict(lm=1,c=1)),('metal',K('metal',True),dict(lm=1,c=1)),('paint',K('paint',False)+K('tex',False),dict(c=1)),('metal',K('metal',False),dict(c=1))) if L]; [add(k,K(k,False),dict(c=1)) for k in ('water','glass') if K(k,False)]; [add(MT[m]['k'],[m],dict(name=m,t=MT[m].get('t',''),e=MT[m].get('e',1),uv=1)) for m in G if MT[m]['k'] in ('film','fall')]
# lights that are seen: colour times strength
if 'sign' in R0: MT['letter']=dict(MT['letter'],c=R0['sign'][0],e=R0['sign'][1])
if 'lk' in R0: q_=G['letter']['v']; c_=(q_.min(0)+q_.max(0))/2; G['letter']['v']=((q_-c_)*np.float32([.92,R0['lk'],R0['lk']])+c_).astype(np.float32)
for i_,(hx,e_,x0,x1,y0,y1,z_) in enumerate(R0.get('fill',[])):          # floors of the rooms behind the glass
    MT[f'fill{i_}']=dict(k='glow',c=hx,e=e_,r=.5); G[f'fill{i_}']=dict(v=np.array([(x0,y0,z_),(x1,y0,z_),(x1,y1,z_),(x0,y1,z_)],np.float32),n=np.tile(np.float32([0,0,1]),(4,1)),u=np.zeros((4,2),np.float32),t=np.uint32([[0,1,2],[0,2,3]]))
g_=[m for m in G if MT[m]['k']=='glow']; v=[];c=[];t=[];k=0
for m in g_: g=G[m]; v.append(g['v']); c.append(np.tile(np.r_[enc(np.array(S(MT[m]['c']))*min(MT[m]['e'],14)),0],(len(g['v']),1))); t.append(g['t']+k); k+=len(g['v'])
v,c,t=[np.concatenate(a) for a in (v,c,t)]; t,(v,c)=order(t,[v,c]); J['meshes'].append(dict(kind='glow',p=vb(qp(v)),q=vb(q8(c)),i=ib(t,len(v)))); print('glow',len(v),len(t))
# probes: six colours each
from scipy.spatial import cKDTree
P=X['P']; pr=X['R']['_probe'].reshape(len(P),6,4,3).mean(2); bad=pr.mean((1,2))<.03; tr=cKDTree(P[~bad]); pr[bad]=pr[~bad][tr.query(P[bad])[1]]; print('dark probes',bad.sum(),'of',len(P)); g=R0['grid']; J['probe']=dict(o=g['o'],d=g['d'],n=g['n'],a=vb(np.c_[q8(enc(pr.reshape(-1,3))),np.zeros(len(P)*6,np.uint8)]))
# ---- furniture
AW=R0.get('atlas',2048); NC=AW//512; names=sorted({p[0] for p in X['props']}); at=Image.new('RGBA',(AW,AW),(128,128,128,255)); cell=512; pos={}; slot=0
for (a,v),t in sorted(X['T'].items()):
    for mi,f in enumerate(t['mats']):
        d=[x for x in f if 'diff' in x or 'col' in x.lower()]; 
        if (a,mi) in pos: continue
        if not d: print('no colour',a,mi,f); pos[(a,mi)]=None; continue
        p=d[0].replace('//',''); fn=[y for y in glob.glob(f'{AS}{a}/**/*',recursive=True) if os.path.basename(y)==os.path.basename(p)]; 
        pos[(a,mi)]=(slot%NC,slot//NC); i=Image.open(fn[0]); z=496; i=i.convert('RGBA').resize((z,z),Image.LANCZOS); big=i.resize((512,512)); at.paste(big,(slot%NC*512,slot//NC*512)); at.paste(i,(slot%NC*512+8,slot//NC*512+8)); slot+=1; print(a,mi,os.path.basename(fn[0]),Image.open(fn[0]).mode,'alpha' if np.asarray(i)[...,3].min()<250 else '')
pickle.dump(pos,open(BK+'pos.pkl','wb')); at.save(OUT+NAME+'_p.webp',quality=80,method=5,alpha_quality=60); print('atlas',slot,os.path.getsize(OUT+NAME+'_p.webp')//1000,'KB')
for (a,v),t in sorted(X['T'].items()):
    I=[i for i,p in enumerate(X['props']) if p[0]==a and p[1]==v or (p[0]==a and v==p[1])]
    if not I: continue
    luv=t['luv'][t['lt'].ravel()]; vi=t['t'].ravel(); mi=np.repeat(t['m'],3); uv=np.zeros((len(vi),2)); 
    for k in range(len(t['mats'])):
        s=mi==k
        if not s.any(): continue
        c=pos[(a,k)] or (NC-1,NC-1); u=luv[s]; uo=u-np.floor(u) if (u.min()<-.01 or u.max()>1.01) else u.clip(0,1); uv[s]=(np.array(c)*512+8+np.c_[uo[:,0],1-uo[:,1]]*496)/AW
    key=np.c_[vi,np.round(uv*4096)].astype(np.int64); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); tr=inv.ravel().reshape(-1,3); src=vi[ix]; vv,nn,uu=t['v'][src],t['n'][src],uv[ix]; tr,(vv,nn,uu,src)=order(tr,[vv,nn,uu,src])
    L=np.stack([X['R'][f'P{i:03d}'][src] for i in I]); leaf=any(q in a for q in rm.rk.LEAFY); sh=leaf and len(I)>=4; inst=[]; ext=[[]]*len(I)
    if sh:                                                              # plants of a kind share one pattern of shade; each has its own light at foot and crown
        lum=L.mean(-1); pt=(lum/np.maximum(lum.mean(1,keepdims=True),1e-4)).mean(0).clip(.12,3.9); hh=((vv[:,2]-vv[:,2].min())/max(1e-3,np.ptp(vv[:,2]))); A=np.c_[1-hh,hh]*pt[:,None]; ext=[]
        for l in L: c=np.linalg.lstsq(A,l,rcond=None)[0].clip(.004,30); ext.append([round(float(x),3) for x in c.ravel()])
        wob=np.repeat(pt[:,None],3,1)
    else: wob=L.reshape(-1,3)
    for i in I:
        _,_,x,y,z,rot,s,tn=X['props'][i]; inst.append([round(float(q),4) for q in (x,z,-y,rot,s,*( [min(1,c*1.5) for c in S(TINT[tn])] if tn else (1,1,1)))]+ext[I.index(i)])
    s=8000./max(1,np.abs(vv).max()/4); J['props'].append(dict(a=a,v=v,sc=s,p=vb(np.c_[np.round(np.c_[vv[:,0],vv[:,2],-vv[:,1]]*s),np.zeros(len(vv))].astype(np.int16)),n=vb(qn(nn)),u=vb(np.round(uu*65535).astype(np.uint16)),i=ib(tr,len(vv)),nv=len(vv),inst=inst,q=vb(np.c_[q8(wob/4,3) if sh else q8(enc(wob),3),np.zeros(len(wob),np.uint8)]),leaf=leaf,**(dict(sh=1,h=[round(float(vv[:,2].min()),3),round(float(max(1e-3,np.ptp(vv[:,2]))),3)]) if sh else {}))); print(a,v,len(vv),len(tr),'x',len(I))
off=0; J['b']=[]
for b in B: J['b'].append([off,len(b)]); off+=(len(b)+3)//4*4
js=json.dumps(J,default=float,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
import gzip; open(OUT+NAME+'.bin','wb').write(gzip.compress(struct.pack('<4sI',b'HALL',len(js))+js+b''.join(b+b'\0'*(-len(b)%4) for b in B),9,mtime=0))
print('bin',os.path.getsize(OUT+NAME+'.bin')//1000,'KB; tris drawn',sum(m['i'][1]//3 for m in J['meshes'])+sum(p['i'][1]//3*len(p['inst']) for p in J['props']))
