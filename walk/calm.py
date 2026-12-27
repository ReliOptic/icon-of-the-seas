import numpy as np
def spread(den,m,n=26,k=.2,s=.16):
    """light flows between neighbours on the same sheet, never over a gap between sheets or across a shadow's edge"""
    L=np.log(np.maximum(den,1e-4)).astype(np.float32); my=m[1:]&m[:-1]; mx=m[:,1:]&m[:,:-1]
    for _ in range(n):
        dy=L[1:]-L[:-1]; dx=L[:,1:]-L[:,:-1]; gy=dy.mean(-1); gx=dx.mean(-1); fy=dy*(my*k*np.exp(-(gy/s)**2))[...,None]; fx=dx*(mx*k*np.exp(-(gx/s)**2))[...,None]
        L[:-1]+=fy; L[1:]-=fy; L[:,:-1]+=fx; L[:,1:]-=fx
    return np.exp(L)
