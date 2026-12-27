# every surface turned to face the people who can see it: light is worked out on that side only
import numpy as np, json, os
from mathutils.bvhtree import BVHTree; from mathutils import Vector
import os; W=os.path.dirname(os.path.abspath(__file__))+'/'
def eyes(room,R,n=44):
    H=np.load(W+f'out/H_{room}.npy'); X0,Y0=R['nav']['lo']; C=R['nav'].get('c',.25); P=[]
    for h in H: j,i=np.where(h>-.5); P.append(np.c_[X0+(i+.5)*C,Y0+(j+.5)*C,h[j,i]+1.6])
    P=np.concatenate(P); r=np.random.default_rng(1); P=P[r.permutation(len(P))[:6000]]; k=[0]; d=np.linalg.norm(P-P[0],axis=1)
    while len(k)<min(n,len(P)): i=int(np.argmax(d)); k.append(i); d=np.minimum(d,np.linalg.norm(P-P[i],axis=1))
    return P[k]
BAR=[(.8,.1,.1),(.1,.8,.1),(.1,.1,.8),(.46,.46,.08),(.08,.46,.46),(.46,.08,.46)]
def turn(G,E,skip,open_=()):
    V=[];T=[];k=0
    for m,g in G.items():
        if m in skip: continue
        V.append(g['v']); T.append(g['t'].astype(np.int64)+k); k+=len(g['v'])
    V=np.concatenate(V); T=np.concatenate(T); bv=BVHTree.FromPolygons(V.tolist(),T.tolist()); EV=[Vector(e) for e in E]; rep={}
    for m,g in G.items():
        if m in skip or m in open_: continue
        t=g['t'].astype(np.int64); a,b,c=[g['v'][t[:,i]].astype(float) for i in range(3)]; fn=np.cross(b-a,c-a); ar=np.linalg.norm(fn,axis=1); fn/=ar[:,None]+1e-12; ce=(a+b+c)/3; D=ce[:,None]-E[None]; L=np.linalg.norm(D,axis=2); cs=-(D*fn[:,None]).sum(2)/L; O=np.argsort(L,axis=1); bad=np.zeros(len(t),bool); one=(cs>.03).any(1)&(cs<-.03).any(1); 
        # seen from one side only by any eye: no need to look for what stands between
        allneg=~(cs>.03).any(1)&(cs<-.03).any(1)
        for i in np.where(one|allneg)[0]:
            v=0;n=0
            for e in O[i]:
                q=cs[i,e]
                if abs(q)<.03: continue
                l=L[i,e]; p,_,_,d=bv.ray_cast(EV[e],Vector(D[i,e]/l),l)
                if p is None or d>l-.004-.0006*l: v+=1 if q>0 else -1; n+=1
                if n==5: break
            if n==0 and ar[i]>.04:                                      # its middle is behind something: try elsewhere on it
                for w in BAR:
                    p0=a[i]*w[0]+b[i]*w[1]+c[i]*w[2]
                    for e in O[i][:14]:
                        dv=p0-E[e]; l=np.linalg.norm(dv); q=-(dv@fn[i])/l
                        if abs(q)<.03: continue
                        p,_,_,d=bv.ray_cast(EV[e],Vector(dv/l),l)
                        if p is None or d>l-.004-.0006*l: v+=1 if q>0 else -1; n+=1
                        if n==5: break
                    if n>=3: break
            bad[i]=v<0 or n==0 and allneg[i]
        if bad.any():
            s=t[bad]; n0=len(g['v']); g['v']=np.concatenate([g['v'],g['v'][s.ravel()]]); g['n']=np.concatenate([g['n'],-g['n'][s.ravel()]]); g['u']=np.concatenate([g['u'],g['u'][s.ravel()]]); q=np.arange(n0,n0+3*len(s)).reshape(-1,3)[:,[0,2,1]]; g['t']=np.concatenate([t[~bad],q]).astype(np.uint32); rep[m]=(int(bad.sum()),round(float(ar[bad].sum()/2),1),round(float(ar.sum()/2),1))
    return rep
