# where a person can stand: two layers of quarter-metre cells, read from the geometry itself
import sys,os,importlib; from rk import *
import numpy as np,json; exec(open(W+'flat_.py').read())
from mathutils.bvhtree import BVHTree; from mathutils import Vector
from collections import deque
NAME=sys.argv[1]; rm=importlib.import_module('r_'+NAME); R0=rm.R; nv=R0['nav']
OUT=W+'../ship/app/pub/hall/'; C=nv.get('c',.25); X0_,Y0_=nv['lo']; NX,NY=int((nv['hi'][0]-X0_)/C)//2*2,int((nv['hi'][1]-Y0_)/C)//2*2; LAY=nv['layers']; NL=len(LAY); KH=nv.get('k',60.)
clear(); B=rm.build(); G=flat(B); FL_=nv['floors']
V=[];T=[];k=0; F=[]; GL_=[]; FL=FL_
for m,g in G.items():
    if MT.get(m,{}).get('k') in ('glow','fall') : continue
    V.append(g['v']); T.append(g['t']+k); F.append(np.full(len(g['t']),m in FL)); GL_.append(np.full(len(g['t']),MT.get(m,{}).get('k')=='glass')); k+=len(g['v'])
import rk
for (a,v,x,y,z,r,s,tn) in PROPS:
    t=template(a,v); me=t if hasattr(t,'vertices') else t.data; n=len(me.vertices); c=np.empty(n*3,np.float32); me.vertices.foreach_get('co',c); c=c.reshape(-1,3)*s; cs,sn=np.cos(r),np.sin(r); c=np.c_[c[:,0]*cs-c[:,1]*sn+x,c[:,0]*sn+c[:,1]*cs+y,c[:,2]+z]; me.calc_loop_triangles(); q=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',q); V.append(c); T.append(q.reshape(-1,3)+k); F.append(np.zeros(len(q)//3,bool)); GL_.append(np.zeros(len(q)//3,bool)); k+=n
V=np.concatenate(V); T=np.concatenate(T); F=np.concatenate(F); bv=BVHTree.FromPolygons(V.tolist(),T.tolist()); GL=np.concatenate(GL_); bv2=BVHTree.FromPolygons(V.tolist(),T[~GL].tolist()); print('tris',len(T),flush=True)
H=np.full((NL,NY,NX),-1.,np.float32); dn=Vector((0,0,-1))
BODY=nv.get('body',.27)
def clear(x,y,z):
    for h in (.45,1.0,1.55):                                     # a body 28 cm round, knee to eye
        if bv.find_nearest(Vector((x,y,z+h)),BODY)[0] is not None: return False
    return True
for j in range(NY):
    for i in range(NX):
        x,y=X0_+(i+.5)*C,Y0_+(j+.5)*C
        for l,(top,lo) in enumerate(LAY):    # lower deck; upper deck and every stair that leads to it
            o=Vector((x,y,top)); z=top
            for _ in range(4):
                p,n,_i,d=bv.ray_cast(o,dn,top-lo)
                if p is None or p.z<lo: z=None; break
                if n.z>.6 or n.z<-.6:
                    z=p.z if F[_i] else None
                    if z is None: break
                    break
                o=p+dn*.01
            if z is not None: z=max(0.,z)
            if z is not None and clear(x,y,z+(.12 if l or NL==1 and nv.get('steps') else 0)): H[l,j,i]=z
np.save(W+'out/H_'+NAME+'.npy',H)
# keep what can be walked to from the entrance
def cell(x,y): return int((x-X0_)/C),int((y-Y0_)/C)
ok=np.zeros_like(H,bool); s=cell(*nv['start']); dq=deque([(0,s[1],s[0])]); ok[0,s[1],s[0]]=True; assert H[0,s[1],s[0]]>=0,'start blocked'
while dq:
    l,j,i=dq.popleft(); z=H[l,j,i]
    for l2 in range(NL):
        for dj,di in ((0,1),(0,-1),(1,0),(-1,0),(0,0)):
            a,b=j+dj,i+di
            if 0<=a<NY and 0<=b<NX and not ok[l2,a,b] and H[l2,a,b]>=0 and abs(H[l2,a,b]-z)<.36: ok[l2,a,b]=True; dq.append((l2,a,b))
H[~ok]=-1; np.save(W+'out/H_'+NAME+'.npy',H); print('cells',ok.sum(axis=(1,2)),'heights',H.max()); q=np.where(H<0,0,1+np.round(H*KH)).astype(np.uint8)
import gzip; raw=q.tobytes(); r=bytearray(); p=0
while p<len(raw):
    n=1
    while p+n<len(raw) and raw[p+n]==raw[p] and n<255: n+=1
    r+=bytes((n,raw[p])); p+=n
st=json.load(open(W+'../ship/app/src/stops/'+NAME+'.json')); ns=len(st); nb=(ns+7)//8; sw,sh=NX//2,NY//2; see=np.zeros((NL,sh,sw,nb),np.uint8)
def rle(raw):
    r=bytearray(); p=0
    while p<len(raw):
        n=1
        while p+n<len(raw) and raw[p+n]==raw[p] and n<255: n+=1
        r+=bytes((n,raw[p])); p+=n
    return bytes(r)
for l in range(NL):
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
R0=rle(raw); R1=rle(see.tobytes()); open(OUT+NAME+'_nav.bin','wb').write(np.array([NX,NY,NL,ns],np.uint16).tobytes()+np.array([X0_,Y0_,C,KH],np.float32).tobytes()+np.array([len(R0)],np.uint32).tobytes()+R0+R1); print('nav',len(R0)//1000,'+',len(R1)//1000,'KB; seen from',[(see[...,k>>3]>>(k&7)&1).sum() for k in range(ns)])
from PIL import Image
a=np.zeros((NY,(NX+4)*NL,3),np.uint8)
for l in range(NL): a[:,l*(NX+4):l*(NX+4)+NX]=np.where(q[l][...,None]>0,np.array([90,200,120])*(.4+.6*q[l][...,None]/220),[30,30,40])
Image.fromarray(a[::-1]).resize((a.shape[1]*2,a.shape[0]*2),0).save(W+'out/nav_'+NAME+'.png')
# each stop: can the thing be seen from where the words send you; if not, the nearest place that can (at least 2.5 m off)
for k,s_ in enumerate(st):
    P=[]
    for l,b,a in zip(*np.nonzero(see[...,k>>3]>>(k&7)&1)):
        hs=H[l,2*b:2*b+2,2*a:2*a+2]; P.append((X0_+(2*a+1)*C,Y0_+(2*b+1)*C,float(hs.max())))
    if not P: print('  NONE sees',s_['n']); continue
    P=np.array(P); d=np.linalg.norm(P-np.array(s_['at']),axis=1); far=np.linalg.norm(P[:,:2]-np.array(s_['look'][:2]),axis=1); D0=np.linalg.norm(np.array(s_['at'][:2])-np.array(s_['look'][:2]))
    if d.min()>2*C*1.5: j=np.argmin(np.where(far>2.5,d,99)); near_=np.argsort(np.where(far>2.5,far,99))[:1]; print('  MOVE',s_['n'],s_['at'],'->',P[j].round(2).tolist(),round(float(far[j]),1),'m off; closest',P[near_].round(2).tolist())
import os
if os.environ.get('OBL'):                                       # shop fronts seen from the side, over their tables: far enough to hold the front, each from its own angle
    for k,s_ in enumerate(st):
        if abs(abs(s_['look'][1])-8.2)>1.3: continue
        P=np.array([(X0_+(2*a+1)*C,Y0_+(2*b+1)*C,0.) for l,b,a in zip(*np.nonzero(see[...,k>>3]>>(k&7)&1))]); lx,ly,_=s_['look']; dy=np.abs(P[:,1]-ly); dx=P[:,0]-lx; d=np.hypot(dx,dy); an=np.degrees(np.arctan2(dx,dy))
        for sg in (-1,1):
            c=np.abs(d-5.2)+.05*np.abs(an-sg*28); j=np.argmin(c); print('  OBL',s_['n'],P[j].round(1).tolist(),'d',round(float(d[j]),1),'angle',round(float(an[j])))
