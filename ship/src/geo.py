# mesh accumulator: everything is numpy, grouped by material. X forward, Y port, Z up, metres.
import numpy as np, math
from shapely.geometry import Polygon, box, MultiPolygon, Point, LineString
from shapely.prepared import prep
from shapely import affinity
import mapbox_earcut as earcut
rng=np.random.default_rng(7)
class Bag:
    def __init__(s): s.m={}
    def add(s,mat,V,F,UV=None,smooth=False):
        k=(mat,smooth); d=s.m.setdefault(k,dict(V=[],F=[],UV=[],n=0))
        V=np.asarray(V,float).reshape(-1,3); UV=np.zeros((len(V),2)) if UV is None else np.asarray(UV,float).reshape(-1,2)
        d['V'].append(V); d['UV'].append(UV)
        for f in F: d['F'].append(tuple(int(i)+d['n'] for i in f))
        d['n']+=len(V)
    def merge(s,o,T=None):
        for (mat,sm),d in o.m.items():
            V=np.concatenate(d['V']); 
            if T is not None: V=T(V)
            s.add(mat,V,d['F'],np.concatenate(d['UV']),sm)
    def tris(s): return sum(sum(len(f)-2 for f in d['F']) for d in s.m.values())
def lerp(a,b,t): return a+(b-a)*t
def interp(x,xs,ys): return float(np.interp(x,xs,ys))
def quad(B,mat,a,b,c,d,nu=1,nv=1,uv=None,smooth=False):
    """a-b along u, d-c opposite; counter-clockwise seen from outside"""
    a,b,c,d=[np.asarray(p,float) for p in (a,b,c,d)]
    us=np.linspace(0,1,nu+1); vs=np.linspace(0,1,nv+1)
    V=[];T=[]
    lu=np.linalg.norm(b-a); lv=np.linalg.norm(d-a)
    for v in vs:
        for u in us:
            V.append((a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v)
            if uv is None: T.append((u*lu,v*lv))
            else: T.append((lerp(uv[0],uv[2],u),lerp(uv[1],uv[3],v)))
    n=nu+1
    B.add(mat,V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(nv) for i in range(nu)],T,smooth)
def boxm(B,mat,x0,x1,y0,y1,z0,z1,seg=0,skip='',mats=None):
    """axis box; seg = target cell size for subdivision"""
    def s(l): return max(1,int(round(l/seg))) if seg else 1
    nx,ny,nz=s(x1-x0),s(y1-y0),s(z1-z0); m=lambda k:(mats or {}).get(k,mat)
    if 't' not in skip: quad(B,m('t'),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),nx,ny)
    if 'b' not in skip: quad(B,m('b'),(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0),nx,ny)
    if 's' not in skip: quad(B,m('s'),(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),nx,nz)
    if 'p' not in skip: quad(B,m('p'),(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1),nx,nz)
    if 'f' not in skip: quad(B,m('f'),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1),ny,nz)
    if 'a' not in skip: quad(B,m('a'),(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),ny,nz)
def tri_poly(P):
    P=Polygon(P.exterior.simplify(0.001) if False else P.exterior,[r for r in P.interiors])
    rings=[np.array(P.exterior.coords)[:-1]]+[np.array(r.coords)[:-1] for r in P.interiors]
    V=np.concatenate(rings); ends=np.cumsum([len(r) for r in rings]).astype(np.uint32)
    t=earcut.triangulate_float64(V,ends).reshape(-1,3)
    # make ccw
    a,b,c=V[t[:,0]],V[t[:,1]],V[t[:,2]]; cr=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0])
    t[cr<0]=t[cr<0][:,::-1]; return V,t
def plate(B,mat,P,z,cell=2.0,up=True):
    """horizontal polygon with grid tessellation so baked light has vertices to live on"""
    if P.is_empty: return
    for G in (P.geoms if hasattr(P,'geoms') else [P]):
        if G.geom_type!='Polygon' or G.area<0.02: continue
        x0,y0,x1,y1=G.bounds; pg=prep(G); idx={}; V=[];F=[]
        def vid(x,y):
            k=(round(x,3),round(y,3))
            if k not in idx: idx[k]=len(V); V.append((x,y,z))
            return idx[k]
        gx=np.arange(math.floor(x0/cell),math.ceil(x1/cell)+1)*cell; gy=np.arange(math.floor(y0/cell),math.ceil(y1/cell)+1)*cell
        for i in range(len(gx)-1):
            for j in range(len(gy)-1):
                c=box(gx[i],gy[j],gx[i+1],gy[j+1])
                if pg.contains(c):
                    f=[vid(gx[i],gy[j]),vid(gx[i+1],gy[j]),vid(gx[i+1],gy[j+1]),vid(gx[i],gy[j+1])]; F.append(f if up else f[::-1])
                elif pg.intersects(c):
                    I=G.intersection(c)
                    for g in (I.geoms if hasattr(I,'geoms') else [I]):
                        if g.geom_type=='Polygon' and g.area>1e-4:
                            v,t=tri_poly(g)
                            for q in t:
                                f=[vid(*v[k]) for k in q]
                                if len(set(f))==3: F.append(f if up else f[::-1])
        B.add(mat,V,F,[(v[0],v[1]) for v in V])
def rings_of(P):
    for G in (P.geoms if hasattr(P,'geoms') else [P]):
        if G.geom_type!='Polygon': continue
        yield np.array(G.exterior.coords)[::(1 if G.exterior.is_ccw else -1)],True
        for r in G.interiors: yield np.array(r.coords)[::(-1 if r.is_ccw else 1)],False
def wall(B,mat,P,z0,z1,seg=2.0,smooth=True,nz=1,flip=False,both=False):
    """vertical wall along each ring (outward normal: away from the polygon's inside)"""
    for R,ext in rings_of(P):
        pts=[R[0]]
        for a,b in zip(R[:-1],R[1:]):
            n=max(1,int(np.linalg.norm(b-a)/seg)) if seg else 1
            for k in range(1,n+1): pts.append(a+(b-a)*k/n)
        pts=np.array(pts); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; n=len(pts)
        V=[];T=[]
        for j in range(nz+1):
            z=lerp(z0,z1,j/nz)
            for p,q in zip(pts,s): V.append((p[0],p[1],z)); T.append((q,z-z0))
        F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(nz) for i in range(n-1)]
        if flip: F=[f[::-1] for f in F]
        B.add(mat,V,F,T,smooth)
def slab(B,P,z,t=0.35,top='teak',edge='white',bot='white',cell=2.0):
    plate(B,top,P,z,cell); plate(B,bot,P,z-t,cell*2,up=False); wall(B,edge,P,z-t,z,3)
def rail(B,P,z,h=1.1,glass='railglass',hand='white',inset=0.15,cap=True):
    Q=P.buffer(-inset,join_style=1)
    for R,ext in rings_of(Q):
        poly_rail(B,R,z,h,glass,hand)
def poly_rail(B,R,z,h=1.1,glass='railglass',hand='white',seg=3.0):
    R=np.asarray(R,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R,axis=0),axis=1))]
    n=max(2,int(s[-1]/seg)+1); keep=np.linspace(0,s[-1],n); P=np.c_[np.interp(keep,s,R[:,0]),np.interp(keep,s,R[:,1])]
    # keep curvature: use original points when they are dense
    if len(R)>n: P=R[::max(1,len(R)//n)]; P=np.r_[P,[R[-1]]]
    m=len(P); V=[(p[0],p[1],z+0.08) for p in P]+[(p[0],p[1],z+h) for p in P]
    B.add(glass,V,[(i,i+1,m+i+1,m+i) for i in range(m-1)])
    d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; nrm=np.c_[d[:,1],-d[:,0]]*0.045
    V=[];
    for zz,sgn in ((h,1),(h,-1),(h+0.07,-1),(h+0.07,1)): V+= [(p[0]+sgn*q[0],p[1]+sgn*q[1],z+zz) for p,q in zip(P,nrm)]
    F=[]
    for a,b in ((0,3),(3,2),(2,1),(1,0)): F+=[(a*m+i,a*m+i+1,b*m+i+1,b*m+i) for i in range(m-1)]
    B.add(hand,V,F)
    for p in P[::1]: post(B,hand,p[0],p[1],z,z+h,0.035)
def post(B,mat,x,y,z0,z1,r,n=4,x1=None,y1=None,r1=None,smooth=False,cap=False):
    tube(B,mat,[(x,y,z0),(x if x1 is None else x1,y if y1 is None else y1,z1)],[r,r if r1 is None else r1],n,smooth=smooth,cap=cap)
def tube(B,mat,pts,r,n=12,smooth=True,cap=False,uvs=1.0,closed=False):
    P=np.asarray(pts,float); m=len(P); r=np.full(m,r) if np.isscalar(r) else np.asarray(r,float)
    T=np.gradient(P,axis=0) if m>2 else np.repeat((P[1:]-P[:1]),2,0); 
    if closed: T=np.roll(P,-1,0)-np.roll(P,1,0)
    T/=np.linalg.norm(T,axis=1)[:,None]+1e-12
    up=np.array([0,0,1.]) if abs(T[0][2])<0.9 else np.array([1.,0,0]); N=np.cross(up,T[0]); N/=np.linalg.norm(N)
    V=[];UV=[];s=0
    for i in range(m):
        if i: s+=np.linalg.norm(P[i]-P[i-1])
        N=N-T[i]*np.dot(N,T[i]); N/=np.linalg.norm(N)+1e-12; Bn=np.cross(T[i],N)
        for k in range(n+1):
            a=2*math.pi*k/n; V.append(P[i]+r[i]*(math.cos(a)*N+math.sin(a)*Bn)); UV.append((s*uvs,k/n))
    F=[(i*(n+1)+k,i*(n+1)+k+1,(i+1)*(n+1)+k+1,(i+1)*(n+1)+k) for i in range(m-1) for k in range(n)]
    if closed: F+=[((m-1)*(n+1)+k,(m-1)*(n+1)+k+1,k+1,k) for k in range(n)]
    B.add(mat,V,F,UV,smooth)
    if cap:
        for i,fl in ((0,True),(m-1,False)):
            c=[tuple(V[i*(n+1)+k]) for k in range(n)]; B.add(mat,c,[tuple(range(n))[::-1] if fl else tuple(range(n))])
def lathe(B,mat,prof,cx=0,cy=0,z=0,n=24,sx=1,sy=1,smooth=True,lean=(0,0),a0=0,a1=2*math.pi):
    """prof: [(r,z)] bottom to top"""
    V=[];UV=[]
    for r,h in prof:
        for k in range(n+1):
            a=a0+(a1-a0)*k/n; V.append((cx+lean[0]*h+r*sx*math.cos(a),cy+lean[1]*h+r*sy*math.sin(a),z+h)); UV.append((a*r,h))
    m=len(prof); F=[(j*(n+1)+k,j*(n+1)+k+1,(j+1)*(n+1)+k+1,(j+1)*(n+1)+k) for j in range(m-1) for k in range(n)]
    B.add(mat,V,F,UV,smooth)
def sphere(B,mat,c,r,n=20,sz=1):
    lathe(B,mat,[(r*math.sin(t),-r*sz*math.cos(t)) for t in np.linspace(0.0,math.pi,n//2+1)],c[0],c[1],c[2],n)
def spline(P,n=10,closed=False):
    P=np.asarray(P,float); 
    Q=np.r_[P[-1:],P,P[:2]] if closed else np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]
    out=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,d=Q[i-1:i+3]; out.append(0.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    if not closed: out.append(P[-1])
    return np.array(out)
def smooth_poly(pts,n=8): return Polygon(spline(pts,n,closed=True)).buffer(0)
def rrect(x0,x1,y0,y1,r): return box(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=8)
