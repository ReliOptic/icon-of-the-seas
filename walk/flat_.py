import mapbox_earcut as earcut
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
