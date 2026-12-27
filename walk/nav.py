# where a person can stand: two layers of quarter-metre cells, read from the geometry itself
import sys,os; from light import *
import shops,numpy as np,json; exec(open(W+'flat_.py').read())
from mathutils.bvhtree import BVHTree; from mathutils import Vector
from collections import deque
OUT=W+'../ship/app/pub/hall/'; C=.25; X0_,Y0_=-38.,-27.; NX,NY=int(76/C),int(40.5/C)
B=shops.build(); G=flat(B); SKIP=('glow',)
V=[];T=[];k=0; F=[]; GL_=[]; FL={'floor','ring','plank','carpet','tread','oak','oakd'}
for m,g in G.items():
    if MT.get(m,{}).get('k')=='glow' : continue
    V.append(g['v']); T.append(g['t']+k); F.append(np.full(len(g['t']),m in FL)); GL_.append(np.full(len(g['t']),MT.get(m,{}).get('k')=='glass')); k+=len(g['v'])
import rk
for (a,v,x,y,z,r,s,tn) in PROPS:
    t=template(a,v); me=t if hasattr(t,'vertices') else t.data; n=len(me.vertices); c=np.empty(n*3,np.float32); me.vertices.foreach_get('co',c); c=c.reshape(-1,3)*s; cs,sn=np.cos(r),np.sin(r); c=np.c_[c[:,0]*cs-c[:,1]*sn+x,c[:,0]*sn+c[:,1]*cs+y,c[:,2]+z]; me.calc_loop_triangles(); q=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',q); V.append(c); T.append(q.reshape(-1,3)+k); F.append(np.zeros(len(q)//3,bool)); GL_.append(np.zeros(len(q)//3,bool)); k+=n
V=np.concatenate(V); T=np.concatenate(T); F=np.concatenate(F); bv=BVHTree.FromPolygons(V.tolist(),T.tolist()); GL=np.concatenate(GL_); bv2=BVHTree.FromPolygons(V.tolist(),T[~GL].tolist()); print('tris',len(T),flush=True)
H=np.full((2,NY,NX),-1.,np.float32); dn=Vector((0,0,-1))
def clear(x,y,z):
    for h in (.45,1.0,1.55):                                     # a body 28 cm round, knee to eye
        if bv.find_nearest(Vector((x,y,z+h)),.27)[0] is not None: return False
    return True
for j in range(NY):
    for i in range(NX):
        x,y=X0_+(i+.5)*C,Y0_+(j+.5)*C
        for l,(top,lo) in enumerate(((1.2,-.1),(D6+1.2,.1))):    # lower deck; upper deck and every stair that leads to it
            o=Vector((x,y,top)); z=top
            for _ in range(4):
                p,n,_i,d=bv.ray_cast(o,dn,top-lo)
                if p is None or p.z<lo: z=None; break
                if n.z>.6 or n.z<-.6:
                    z=p.z if F[_i] or (l and abs(p.z-D6)<.06) else None
                    if z is None: break
                    if l==0 and z>.08: z=None
                    break
                o=p+dn*.01
            if z is not None: z=max(0.,z)
            if z is not None and clear(x,y,z+(.12 if l and z<D6-.05 else 0)): H[l,j,i]=z
np.save(W+'out/H.npy',H)
# keep what can be walked to from the entrance
def cell(x,y): return int((x-X0_)/C),int((y-Y0_)/C)
ok=np.zeros_like(H,bool); s=cell(-6,-12.5); dq=deque([(0,s[1],s[0])]); ok[0,s[1],s[0]]=True; assert H[0,s[1],s[0]]>=0
while dq:
    l,j,i=dq.popleft(); z=H[l,j,i]
    for l2 in (0,1):
        for dj,di in ((0,1),(0,-1),(1,0),(-1,0),(0,0)):
            a,b=j+dj,i+di
            if 0<=a<NY and 0<=b<NX and not ok[l2,a,b] and H[l2,a,b]>=0 and abs(H[l2,a,b]-z)<.36: ok[l2,a,b]=True; dq.append((l2,a,b))
H[~ok]=-1; print('cells',ok.sum(axis=(1,2)),'heights on layer 1',np.histogram(H[1][ok[1]],8)[0]); q=np.where(H<0,0,1+np.round(H*60)).astype(np.uint8)
import gzip; raw=q.tobytes(); r=bytearray(); p=0
while p<len(raw):
    n=1
    while p+n<len(raw) and raw[p+n]==raw[p] and n<255: n+=1
    r+=bytes((n,raw[p])); p+=n
st=json.load(open(W+'../ship/app/src/stops/pearl.json')); ns=len(st); nb=(ns+7)//8; sw,sh=NX//2,NY//2; see=np.zeros((2,sh,sw,nb),np.uint8)
def rle(raw):
    r=bytearray(); p=0
    while p<len(raw):
        n=1
        while p+n<len(raw) and raw[p+n]==raw[p] and n<255: n+=1
        r+=bytes((n,raw[p])); p+=n
    return bytes(r)
for l in (0,1):
    for b in range(sh):
        for a in range(sw):
            q4=[(H[l,2*b+dj,2*a+di],2*b+dj,2*a+di) for dj in (0,1) for di in (0,1) if H[l,2*b+dj,2*a+di]>=0]
            if not q4: continue
            z,j_,i_=q4[0]; e=Vector((X0_+(i_+.5)*C,Y0_+(j_+.5)*C,float(z)+1.62))
            for k,s_ in enumerate(st):
                t=Vector(s_['look']); d=t-e; L=d.length
                if L>34: continue
                # glass lets the eye through
                o=e.copy(); left=L-.55; ok_=True
                while left>0:
                    h=bv2.ray_cast(o,d.normalized(),left)
                    if h[0] is None: break
                    ok_=False; break
                if ok_: see[l,b,a,k>>3]|=1<<(k&7)
R0=rle(raw); R1=rle(see.tobytes()); open(OUT+'pearl_nav.bin','wb').write(np.array([NX,NY,2,ns],np.uint16).tobytes()+np.array([X0_,Y0_,C,60],np.float32).tobytes()+np.array([len(R0)],np.uint32).tobytes()+R0+R1); print('nav',len(R0)//1000,'+',len(R1)//1000,'KB; seen from',[(see[...,k>>3]>>(k&7)&1).sum() for k in range(ns)])
from PIL import Image
a=np.zeros((NY,NX*2+4,3),np.uint8); 
for l in (0,1): a[:,l*(NX+4):l*(NX+4)+NX]=np.where(q[l][...,None]>0,np.array([90,200,120])*(.4+.6*q[l][...,None]/220),[30,30,40])
Image.fromarray(a[::-1]).resize((a.shape[1]*2,a.shape[0]*2),0).save(W+'out/nav.png')

# loopcheck: the passers-by keep to free floor
import re
src=open(W+'../ship/app/src/halls.js').read(); L=json.loads(re.search(r"LOOP=(\[\[.*?\]\]);",src).group(1)); bad=[]
for (a,b),(c,d) in zip(L,L[1:]):
    for t in np.linspace(0,1,40):
        x,y=a+(c-a)*t,b+(d-b)*t; h=H[0,int((y-Y0_)/C),int((x-X0_)/C)]
        if not 0<=h<.2: bad.append((round(x,1),round(y,1)))
print('loop off',len(bad),bad[::5][:14])
for m in re.finditer(r"st\('(\w+)','\w+',(-?[\d.]+),(-?[\d.]+),[-\d.]+(,0,C|\)|,0\))",src[src.index('PEARL='):src.index('];',src.index('PEARL='))]):
    x,y=float(m[2]),float(m[3]); h=H[0,int((y-Y0_)/C),int((x-X0_)/C)]
    if not 0<=h<.2: print('stands in something',m[0])
