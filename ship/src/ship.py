# Icon of the Seas, exterior. Every X/Z below is measured from one broadside photograph
# (889 px bow to stern = 364.75 m) and the published deck plans.
from geo import *
DZ={5:12.6,6:16.5,7:20.5,8:23.4,9:26.25,10:29.1,11:31.95,12:34.8,14:37.65,15:40.5,16:43.9,17:47.2,18:50.4,19:53.4,20:56.4}
HW=24.2; PITCH=2.9
def stem(z): return interp(z,[-2,0,10,18.5,21,22.6,24],[364.5,364.7,364.6,364.0,363.4,362.4,360.8])
def stern(z): return interp(z,[-2,0,1.2,6.2,9,13.3,20.5],[0.6,0,1.0,7.7,6.6,4.1,4.4])
def hull_row(z,nb=44,ns=60,na=16):
    """half outline at height z from stern centre round to the stem: list of (x,y>=0)"""
    s=max(0,min(1,z/22.0))**1.35; Le=lerp(98,56,s); p=lerp(1.75,2.7,s); q=lerp(1.08,0.60,s)
    xs=stem(z); xt=stern(z); pts=[]
    R=13.0; nexp=3.2
    for k in range(na): # stern corner superellipse, from centre line outwards
        a=k/(na-1)*math.pi/2; c,sn=math.cos(a),math.sin(a)
        pts.append((xt+R*(1-abs(c)**(2/nexp)), HW*abs(sn)**(2/nexp)))
    xa=xt+R; xb=xs-Le
    for k in range(1,ns): pts.append((lerp(xa,xb,k/ns),HW))
    for k in range(nb+1):
        u=math.sin(k/nb*math.pi/2); u=lerp(k/nb,u,0.75)
        pts.append((xb+u*Le, HW*max(0,1-u**p)**q))
    return np.array(pts)
def hull_y(x,z):
    r=hull_row(z); k=np.argmax(r[:,1]>=HW-1e-6)
    return float(np.interp(x,r[k:,0],r[k:,1])) if x>20 else float(np.interp(x,r[:k+1,0],r[:k+1,1]))
def bound(x): # where the ice-blue hull paint meets the white
    t=np.clip((x-292)/18.5,0,1); s=t*t*(3-2*t); return 12.6+s*8.1+max(0,(x-310))/54*1.2
def sheer(x): return interp(x,[292,306,313,325,340,355,362,365],[20.5,26.6,27.2,26.5,25.6,24.0,22.7,22.3])
def hull(B):
    Zs=[-2,0,0.35,1.2,2.5,4.4,6.2,8,9.5,11,12.6]; rows=[hull_row(z) for z in Zs]; n=len(rows[0])
    for side in (1,-1):
        def grid(mat,R,Z):
            V=[];T=[]
            for r,zz in zip(R,Z):
                for i,(x,y) in enumerate(r): V.append((x,side*y,zz[i] if np.ndim(zz) else zz)); T.append((x,zz[i] if np.ndim(zz) else zz))
            m=len(R); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m-1) for i in range(n-1)]
            if side>0: F=[f[::-1] for f in F]
            return V,F,T
        k=Zs.index(0.35); V,F,T=grid('boot',rows[:k+1],Zs[:k+1]); B.add('boot',V,F,T,True)
        V,F,T=grid('hull',rows[k:],Zs[k:]); B.add('hull',V,F,T,True)
        # bow above the promenade line: rows follow the paint line, then the sheer
        nbx=70
        def bow(zf,mat,m=6):
            V=[];T=[]
            for j in range(m+1):
                for i in range(nbx+1):
                    u=i/nbx; 
                    # x runs to the stem of its own height
                    z0=12.6; x=lerp(292,364.7,1-(1-u)**1.8); z=zf(x,j/m)
                    z=min(z,24.5+0*x) if x>361 else z
                    xs=stem(z); Le=xs-292; x=292+Le*(1-(1-u)**1.8); z=zf(min(x,364),j/m); x=min(x,stem(z)); 
                    y=0 if i==nbx else bow_y(x,z)
                    V.append((x,side*y,z)); T.append((x,z))
            F=[(j*(nbx+1)+i,j*(nbx+1)+i+1,(j+1)*(nbx+1)+i+1,(j+1)*(nbx+1)+i) for j in range(m) for i in range(nbx)]
            if side>0: F=[f[::-1] for f in F]
            B.add(mat,V,F,T,True)
        bow(lambda x,t: lerp(12.6,max(12.601,min(bound(x),sheer(x)-0.05)),t),'hull',7)
        bow(lambda x,t: lerp(min(bound(x),sheer(x)-0.05),sheer(x),t),'white',5)
        # stern quarter above the promenade line
        rs=[hull_row(z)[:26] for z in (12.6,16,20.5)]; V=[];T=[]
        for r,z in zip(rs,(12.6,16,20.5)):
            r=r.copy(); xx=np.linspace(0,1,26); 
            for (x,y),i in zip(r,range(26)): V.append((min(x,33),side*y,z)); T.append((x,z))
        F=[(j*26+i,j*26+i+1,(j+1)*26+i+1,(j+1)*26+i) for j in range(2) for i in range(25)]
        if side>0: F=[f[::-1] for f in F]
        B.add('white',V,F,T,True)
def bow_y(x,z):
    s=max(0,min(1,z/22.0))**1.35; Le=lerp(98,56,s); p=lerp(1.75,2.7,s); q=lerp(1.08,0.60,s); u=(x-(stem(z)-Le))/Le
    return HW if u<=0 else HW*max(0,1-min(u,1)**p)**q
def on_hull(B,mat,x0,x1,z0,z1,off=0.03,nx=1,nz=1,uv=(0,0,1,1),sides=(1,-1),round_=False):
    for sd in sides:
        V=[];T=[]
        if round_:
            cx,cz=(x0+x1)/2,(z0+z1)/2; rx,rz=(x1-x0)/2,(z1-z0)/2
            P=[(cx+rx*math.cos(a),cz+rz*math.sin(a)) for a in np.linspace(0,2*math.pi,14,endpoint=False)]
            V=[(x,sd*(bow_y(x,z)+off),z) for x,z in P]; f=tuple(range(len(P))); B.add(mat,V,[f if sd<0 else f[::-1]],[(.5,.5)]*len(P)); continue
        for j in range(nz+1):
            for i in range(nx+1):
                x=lerp(x0,x1,i/nx); z=lerp(z0,z1,j/nz); V.append((x,sd*(bow_y(x,z)+off),z)); 
                u=lerp(uv[0],uv[2],i/nx); T.append((u if sd<0 else uv[0]+uv[2]-u,lerp(uv[1],uv[3],j/nz)))
        F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
        if sd>0: F=[f[::-1] for f in F]
        B.add(mat,V,F,T)
def hull_details(B):
    for x in np.arange(118,234,PITCH): on_hull(B,'hullwin',x,x+1.5,10.3,11.7)
    for x in np.arange(118,236,PITCH*1.35): on_hull(B,'hullwin',x,x+1.1,7.2,8.2)
    for x in np.arange(56,116,PITCH*0.9): on_hull(B,'hullwin',x,x+1.9,10.1,11.8); on_hull(B,'hullwin',x,x+1.9,6.9,8.4)
    for x in np.linspace(304,327,9): on_hull(B,'hullwin',x-.75,x+.75,15.2,16.7,round_=True)
    for x in np.linspace(309,334,8): on_hull(B,'hullwin',x-.35,x+.35,19.5,20.2,round_=True)
    for x in np.linspace(326,335,4): on_hull(B,'hullwin',x-.7,x+.7,22.9,24.3,round_=True,off=.05)
    for x in list(np.arange(312,352,2.6)): on_hull(B,'hullwin',x-.22,x+.22,10.4,10.85,round_=True)
    on_hull(B,'dark',314.4,319.4,2.1,7.4,nx=3,nz=2); 
    # ship's name, broadside both sides (measured 240..311 m, 0.6..12.2 m)
    on_hull(B,'name',240.0,311.5,0.75,12.35,off=0.05,nx=48,nz=6)
    # navy sweep at the quarter
    def sy(x,z):
        r=hull_row(z,na=40); return float(np.interp(x,r[:60,0],r[:60,1])) if x<24 else HW
    for sd in (1,-1):
        V=[];T=[];nx=60;nz=6
        for i in range(nx+1):
            x=lerp(0,1,(i/nx)**1.5)
            for j in range(nz+1):
                xx=lerp(11.5,96,x); top=interp(xx,[9,28,33,38,46,60,96],[12.4,12.4,11.6,9.6,7.4,6.6,6.35]); z=lerp(6.1,top,j/nz); xs=xx+max(0,(1-x*4))*(12.4-z)*.35*0
                V.append((xx,sd*(sy(xx,z)+.10),z)); T.append((xx,z))
        F=[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)]
        if sd>0: F=[f[::-1] for f in F]
        B.add('navy',V,F,T,True)
    # transom: two rows of windows, open mooring deck, name
    def tr(y,z,o=.08):
        r=hull_row(z,na=40)[:40]; return (float(np.interp(abs(y),r[:,1],r[:,0]))-o,y,z)
    for z0,z1,ys,w in ((14.2,16.0,np.arange(-19,19.1,3.1),2.2),(17.4,19.2,np.arange(-19,19.1,3.1),2.2),(9.6,11.4,np.arange(-15,15.1,5),3.4)):
        for y in ys: B.add('hullwin',[tr(y+w/2,z0),tr(y-w/2,z0),tr(y-w/2,z1),tr(y+w/2,z1)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)])
# ---------- cabin fronts
def frame(p0,d,n):
    p0=np.array(p0,float); d=np.array(d,float); n=np.array(n,float)
    return lambda s,o,z:(p0[0]+d[0]*s+n[0]*o,p0[1]+d[1]*s+n[1]*o,z)
def atlas(k=None,rows=4,cols=8,r=None):
    k=int(rng.integers(0,rows*cols)) if k is None else k; i,j=k%cols,k//cols; e=.004
    return (i/cols+e,j/rows+e,(i+1)/cols-e,(j+1)/rows-e)
CHAIRS=[]
def balcony_row(B,p0,d,n,cnt,z,H=2.85,depth=1.55,pitch=PITCH,furn=True,mat='cabin'):
    f=frame(p0,d,n); L=cnt*pitch; q=lambda m,a,b,c,e,nu=1,nv=1,uv=None: quad(B,m,f(*a),f(*b),f(*c),f(*e),nu,nv,uv)
    # slab nose, floor, ceiling
    q('white',(0,0,z-.34),(L,0,z-.34),(L,0,z+.06),(0,0,z+.06),cnt); 
    q('balcfloor',(0,0,z+.06),(L,0,z+.06),(L,-depth,z+.06),(0,-depth,z+.06),cnt*2,2)
    q('white',(0,-depth,z+H-.34),(L,-depth,z+H-.34),(L,0,z+H-.34),(0,0,z+H-.34),cnt*2,2)
    for i in range(cnt):
        s=i*pitch
        q(mat,(s,-depth,z+.06),(s+pitch,-depth,z+.06),(s+pitch,-depth,z+H-.34),(s,-depth,z+H-.34),2,2,uv=atlas())
        # partition
        t=.05
        q('white',(s-t,-depth,z+.06),(s-t,-.12,z+.06),(s-t,-.12,z+H-.34),(s-t,-depth,z+H-.34),2,2)
        q('white',(s+t,-.12,z+.06),(s+t,-depth,z+.06),(s+t,-depth,z+H-.34),(s+t,-.12,z+H-.34),2,2)
        q('white',(s-t,-.12,z+.06),(s+t,-.12,z+.06),(s+t,-.12,z+H-.34),(s-t,-.12,z+H-.34))
        if furn:
            for ds in (.75,2.1):
                if rng.random()<.8:
                    c=f(s+ds+rng.normal(0,.1),-.8+rng.normal(0,.08),z+.06); CHAIRS.append((*c,math.atan2(n[1],n[0])+rng.normal(0,.35)))
    q('railglass',(0,-.05,z+.1),(L,-.05,z+.1),(L,-.05,z+1.1),(0,-.05,z+1.1),cnt)
    for a,b in (((0,-.02,z+1.1),(L,-.02,z+1.17)),): 
        q('white',(0,-.02,z+1.1),(L,-.02,z+1.1),(L,-.02,z+1.18),(0,-.02,z+1.18)); q('white',(0,-.02,z+1.18),(L,-.02,z+1.18),(L,-.1,z+1.18),(0,-.1,z+1.18))
def glass_row(B,p0,d,n,cnt,z,H=2.85,pitch=PITCH):
    f=frame(p0,d,n); L=cnt*pitch; q=lambda m,a,b,c,e,nu=1,nv=1,uv=None: quad(B,m,f(*a),f(*b),f(*c),f(*e),nu,nv,uv)
    q('mull',(0,0,z-.2),(L,0,z-.2),(L,0,z+.18),(0,0,z+.18),cnt)
    for i in range(cnt):
        s=i*pitch
        q('cabinglass',(s,-.06,z+.18),(s+pitch,-.06,z+.18),(s+pitch,-.06,z+H-.2),(s,-.06,z+H-.2),1,1,uv=atlas())
        for u,w in ((0,.1),(pitch*.5,.05)): q('mull',(s+u-w/2,0,z+.18),(s+u+w/2,0,z+.18),(s+u+w/2,0,z+H-.2),(s+u-w/2,0,z+H-.2))
        q('mull',(s,.0,z+1.25),(s+pitch,.0,z+1.25),(s+pitch,.0,z+1.31),(s,.0,z+1.31))
BAL=[7,8,9,10,11,12,14]
def superstructure(B):
    x0=13.6; n=101; x1=x0+n*PITCH      # 306.5 m
    ga,gb=7,80                         # glazed middle: 34..246 m on decks 9-11
    for dk in BAL:
        z=DZ[dk]
        for sd in (1,-1):
            nd={7:97,8:99}.get(dk,n)
            def run(a,b,fn,y=HW):
                if b<=a: return
                if sd<0: fn(B,(x0+a*PITCH,-y),(1,0),(0,-1),b-a,z)
                else: fn(B,(x0+b*PITCH,y),(-1,0),(0,1),b-a,z)
            # The Pearl's window takes deck 7 and 8 on the port side
            if dk in (9,10,11): run(0,ga,balcony_row); run(ga,gb,glass_row); run(gb,n,balcony_row)
            elif dk in (7,8) and sd>0: run(0,48,balcony_row); run(59,nd,balcony_row)
            else: run(0,nd,balcony_row)
            xe=x0+nd*PITCH; boxm(B,'white',xe-.1,xe+.12,*sorted((sd*HW,sd*(HW-1.7))),z-.34,z+2.51)
            boxm(B,'white',x0-.12,x0+.1,*sorted((sd*HW,sd*(HW-1.7))),z-.34,z+2.51)
            if dk in (9,10,11):
                for g in (ga,gb): boxm(B,'white',x0+g*PITCH-.1,x0+g*PITCH+.1,*sorted((sd*HW,sd*(HW-1.7))),z-.34,z+2.51)
        # inner fronts: Central Park (deck 8 up) and Surfside (deck 7 up)
        for sd in (1,-1):
            y=8.3
            def inn(xa,cnt):
                if sd>0: balcony_row(B,(xa,y),(1,0),(0,-1),cnt,z,furn=False)
                else: balcony_row(B,(xa+cnt*PITCH,-y),(-1,0),(0,1),cnt,z,furn=False)
            if dk>=9: inn(128.5,39)
            if dk>=7: inn(13.4,31)
        # aft fronts of the two towers
        for sd in (1,-1):
            a,b=(8.3,8.3+5*PITCH)
            if sd>0: balcony_row(B,(x0-1.2,b),(0,-1),(-1,0),5,z,furn=True)
            else: balcony_row(B,(x0-1.2,-a),(0,-1),(-1,0),5,z,furn=True)
            # rounded quarter
            P=[(x0-1.2,sd*b),(x0-1.0,sd*23.6),(x0,sd*HW)]
            for (p,q_) in zip(P[:-1],P[1:]):
                aa,bb=(p,q_) if sd<0 else (q_,p)
                aa,bb=(bb,aa) if sd<0 else (aa,bb)
                quad(B,'white',(*aa,z-.34),(*bb,z-.34),(*bb,z+2.52),(*aa,z+2.52)) 
    # canyon floors and ends
    plate(B,'teak',box(128.5,-8.3,241.6,8.3),DZ[8]+.06,2); plate(B,'sprayground',box(6,-8.3,108,8.3).union(Polygon([(12.6,-23.4),(9,-21.5),(6.2,-17),(5.2,-8),(5.2,8),(6.2,17),(9,21.5),(12.6,23.4)])),DZ[7]+.06,1.6)
    rail(B,Polygon([(12.6,-23.4),(9,-21.5),(6.2,-17),(5.2,-8),(5.2,8),(6.2,17),(9,21.5),(12.6,23.4)]),DZ[7]+.06)
    for xa,s in ((128.5,1),(241.6,-1)):
        for dk in BAL[1:]:
            z=DZ[dk]; a,b=((xa,8.3),(xa,-8.3)) if s>0 else ((xa,-8.3),(xa,8.3))
            quad(B,'lobbyglass',(*a,z+.3),(*b,z+.3),(*b,z+2.5),(*a,z+2.5),6); quad(B,'white',(*a,z-.4),(*b,z-.4),(*b,z+.3),(*a,z+.3),6)
    for dk in BAL:
        z=DZ[dk]; quad(B,'lobbyglass',(104.1,-8.3,z+.3),(104.1,8.3,z+.3),(104.1,8.3,z+2.5),(104.1,-8.3,z+2.5),6) if False else None
        quad(B,'lobbyglass',(104.1,8.3,z+.3),(104.1,-8.3,z+.3),(104.1,-8.3,z+2.5),(104.1,8.3,z+2.5),6); quad(B,'white',(104.1,8.3,z-.4),(104.1,-8.3,z-.4),(104.1,-8.3,z+.3),(104.1,8.3,z+.3),6)
    # solid cores between outer and inner cabins keep light from leaking
    for a,b in ((14.2,104.1),(128.5,241.6)):
        for sd in (1,-1): pass
    # underside over the lifeboats
    plate(B,'white',box(33,-HW,293,HW),DZ[7]-.34,3,up=False)
def promenade(B):
    P=box(33,-HW,293,HW)
    for sd in (1,-1):
        ya,yb=17.6,HW
        a,b=(33,293)
        quad(B,'promfloor',(a,sd*ya if sd>0 else -yb,12.62),(b,sd*ya if sd>0 else -yb,12.62),(b,yb if sd>0 else -ya,12.62),(a,yb if sd>0 else -ya,12.62),110,3)
        p,q_=((b,sd*ya),(a,sd*ya)) if sd>0 else ((a,sd*ya),(b,sd*ya))
        quad(B,'promwall',(*p,12.62),(*q_,12.62),(*q_,20.16),(*p,20.16),110,4)
        for x in np.arange(36,290,3.4): # promenade windows
            pp,qq=((x+2.2,sd*(ya+.04)),(x,sd*(ya+.04))) if sd>0 else ((x,sd*(ya+.04)),(x+2.2,sd*(ya+.04)))
            quad(B,'promwin',(*pp,13.2),(*qq,13.2),(*qq,15.7),(*pp,15.7)); quad(B,'promwin',(*pp,16.9),(*qq,16.9),(*qq,19.2),(*pp,19.2))
        # curb and rail
        boxm(B,'white',33,293,*sorted((sd*HW,sd*(HW-.35))),12.25,13.05,seg=6)
        # the big window in front of The Pearl
        x0,x1=153.5,183; y=sd*(HW+.35); yi=sd*(HW-1.2)
        for (xa,xb,za,zb) in ((x0-1,x1+1,12.1,13.0),(x0-1,x1+1,20.0,21.0) if sd<0 else (x0-1,x1+1,25.4,26.2),(x0-1,x0,13,26 if sd>0 else 20.2),(x1,x1+1,13,26 if sd>0 else 20.2)): boxm(B,'white',xa,xb,*sorted((y,yi)),za,zb)
        top=25.4 if sd>0 else 20.0
        a_,b_=((x1,y-sd*.25),(x0,y-sd*.25)) if sd>0 else ((x0,y-sd*.25),(x1,y-sd*.25)); quad(B,'pearlglass',(*a_,13),(*b_,13),(*b_,top),(*a_,top),10,3)
        for x in np.linspace(x0,x1,11)[1:-1]: boxm(B,'mull',x-.07,x+.07,*sorted((y-sd*.35,y)),13,top)
        for zz in (16.6,20.4)[:2 if sd>0 else 1]: boxm(B,'mull',x0,x1,*sorted((y-sd*.35,y)),zz-.07,zz+.07)
    boxm(B,'white',32.6,33,-HW,HW,12.6,20.16); boxm(B,'white',292.6,293,-HW,HW,12.6,20.16)
BOATS=[43,63,82.6,102,194.5,215,235.5,256.5,277]
def boat(B):
    L=15.4; W=5.0
    st=np.linspace(-1,1,23)
    def half(u,p=2.6): return max(0,1-abs(u)**p)**.6
    prof=[(-1.7,.10),(-1.35,.55),(-.7,.86),(0,1.0),(.35,1.0)]
    V=[];T=[]
    for z,w in prof:
        for u in st: V.append((u*L/2*(.93+.07*(z+1.7)/2.05),-W/2*w*half(u),z))
    n=len(st); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n-1)]
    V=np.array(V); B.add('boatwhite',V,F,None,True); W2=V*[1,-1,1]; B.add('boatwhite',W2,[f[::-1] for f in F],None,True)
    prof=[(.35,1.0),(.5,1.02),(.95,.95),(1.5,.78),(1.85,.45),(1.95,0)]
    V=np.array([(u*L/2*(1-.05*max(0,z-.5)),-W/2*w*half(u,3.2),z) for z,w in prof for u in st]); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n-1)]
    B.add('boatorange',V,F,None,True); B.add('boatorange',V*[1,-1,1],[f[::-1] for f in F],None,True)
    for sd in (1,-1):
        for u in np.linspace(-.62,.62,8):
            y=sd*W/2*half(u,3.2)*.9; x=u*L/2
            a=[(x-.35,y*1.03,1.0),(x+.35,y*1.03,1.0),(x+.35,y*.9,1.42),(x-.35,y*.9,1.42)]
            B.add('dark',a,[(0,1,2,3)] if sd<0 else [(3,2,1,0)])
def lifeboats(B):
    b=Bag(); boat(b)
    for x in BOATS:
        for sd in (1,-1):
            B.merge(b,lambda V:V+np.array([x,sd*21.9,15.6]))
            for dx in (-8.9,8.9): # davit frames
                xx=x+dx
                boxm(B,'davit',xx-.35,xx+.35,*sorted((sd*24.0,sd*23.1)),12.7,20.1); boxm(B,'davit',xx-.35,xx+.35,*sorted((sd*23.1,sd*18)),18.9,20.1)
                quad(B,'davit',(xx-.9,sd*24.25,12.6),(xx+.9,sd*24.25,12.6),(xx+.25,sd*24.25,10.7),(xx-.25,sd*24.25,10.7))
                quad(B,'davit',(xx-.25,sd*24.25,10.7),(xx+.25,sd*24.25,10.7),(xx+.9,sd*24.25,12.6),(xx-.9,sd*24.25,12.6))
            for dx in (-5,5): post(B,'davit',x+dx,sd*21.9,17.2,20.1,.07)
# ---------- bow
def loftface(B,mat,f0,zs,fs,hw,p=2.2,q=.55,n=48,uvs=False,smooth=True):
    V=[];T=[]
    for z,f,h in zip(zs,fs,hw):
        for k in range(n+1):
            a=lerp(-math.pi/2,math.pi/2,k/n); c=abs(math.cos(a)); s=math.sin(a)
            V.append((f0+(f-f0)*c**(2/p*1.0) if c>1e-9 else f0,h*np.sign(s)*abs(s)**(2/2.35),z)); T.append((k/n*60,z))
    F=[(j*(n+1)+k,j*(n+1)+k+1,(j+1)*(n+1)+k+1,(j+1)*(n+1)+k) for j in range(len(zs)-1) for k in range(n)]
    B.add(mat,V,F,T,smooth); return np.array(V).reshape(len(zs),n+1,3)
def bowworks(B):
    # foredeck
    xs=np.linspace(300,359.5,40); L=[(x,bow_y(x,sheer(x)-1.1)-.35) for x in xs]
    P=Polygon(L+[(361.3,0)]+[(x,-y) for x,y in L[::-1]]).buffer(0)
    V=[];
    plate(B,'foredeck',P,0,2.0); d=B.m[('foredeck',False)]; d['V'][-1][:,2]=[sheer(x)-1.25 for x in d['V'][-1][:,0]]
    # inner face of the bulwark
    for sd in (1,-1):
        x=np.linspace(306,362,40); V=[(a,sd*(bow_y(a,sheer(a))-.3 if a<361.5 else .4),sheer(a)+dz) for dz in (-1.3,0) for a in x]; n=40
        F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; B.add('white',V,F if sd>0 else [f[::-1] for f in F],None,True)
        V=[(a,sd*(bow_y(a,sheer(a))-o if a<361.5 else .4),sheer(a)) for o in (.3,0) for a in x]; B.add('white',V,F if sd>0 else [f[::-1] for f in F])
    # gear on the foredeck, helipad ring
    for x,y,w,l,h in ((338,0,7,5,1.6),(343,7,1.6,1.6,1.3),(343,-7,1.6,1.6,1.3),(348,3.6,1.4,2.6,1.2),(348,-3.6,1.4,2.6,1.2),(352,0,1.8,1.8,1.0)): boxm(B,'white',x-l/2,x+l/2,y-w/2,y+w/2,24,sheer(x)-1.25+h)
    post(B,'white',357.5,0,22.8,29.5,.16,8)
    # white face, then the black bridge band
    zs=[24.8,26,27.7,30.5,33.4]; loftface(B,'white',303,zs,[335.5,334.4,332.6,330.2,328.0],[23.6,23.6,23.6,23.8,24.0])
    zs2=[33.4,35.2,37.2,39.4,40.1]; band=loftface(B,'bridgeglass',303,zs2,[328.0,329.4,330.0,329.9,329.7],[24.0,24.2,24.4,24.6,24.6])
    loftface(B,'white',303,[40.1,40.55],[330.6,330.6],[25.2,25.2]); 
    # white brow that sweeps down over the band at the wings
    n=60; V=[]
    for t in (0,1):
        for k in range(n+1):
            a=lerp(-math.pi/2,math.pi/2,k/n); c=abs(math.cos(a)); s=math.sin(a); 
            rise=33.0+ (1-abs(s)**3.0)*0.2+ (abs(s)**5)*1.5
            z=rise+(0 if t==0 else .95+.4*math.sin(abs(s)*math.pi)); V.append((303+(329.9-303)*c**(2/2.2) if c>1e-9 else 303,24.35*np.sign(s)*abs(s)**(2/2.35),z))
    B.add('white',V,[(k,k+1,n+1+k+1,n+1+k) for k in range(n)],None,True)
    # two rows of windows in the white face
    def fp(z,a):
        f=np.interp(z,[24.8,26,27.7,30.5,33.4],[335.5,334.4,332.6,330.2,328.0]); c=abs(math.cos(a)); s=math.sin(a)
        return (303+(f-303)*c**(2/2.2)+.06, np.interp(z,[27.7,33.4],[23.6,24.0])*1.004*np.sign(s)*abs(s)**(2/2.35),z)
    for z0,z1,m,amax in ((28.0,29.5,18,.70),(30.6,32.1,16,.62)):
        for k in range(m):
            a=lerp(-amax,amax,(k+.5)/m); da=amax/m*.62; V=[fp(z0,a-da),fp(z0,a+da),fp(z1,a+da),fp(z1,a-da)]; B.add('hullwin',V,[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)])
    # bridge mullions and console light
    for j in range(0,49):
        b=band[:,j]; tube(B,'dark',[b[1]+[.05,0,0],b[2]+[.05,0,0],b[3]+[.05,0,0]],.05,4,smooth=False)
    # wings
    for sd in (1,-1):
        A=[(299,HW-1),(299.5,30.5),(302,32.6),(307.5,32.9),(311,30.5),(313.5,25.5),(314,22)]
        W=smooth_poly([(x,sd*y) for x,y in A],5); 
        wall(B,'bridgeglass',W,36.6,39.2,1.5); plate(B,'white',W.buffer(.25),36.6,3,up=False); wall(B,'white',W.buffer(.25),36.0,36.7,1.5)
        # sculpted roof
        prev=None
        for z,o in ((39.2,.45),(39.9,.35),(40.5,-.6),(40.95,-2.2)):
            R=W.buffer(o); 
            if prev is not None:
                pr,pz=prev; a=np.array(pr.exterior.coords); 
                ra=np.linspace(0,1,50); A1=np.array([pr.exterior.interpolate(t,normalized=True).coords[0] for t in ra]); B1=np.array([R.exterior.interpolate(R.exterior.project(Point(p))).coords[0] for p in A1])
                V=[(*p,pz) for p in A1]+[(*p,z) for p in B1]; F=[(i,i+1,51+i-1+1,50+i) for i in range(49)]
                if not pr.exterior.is_ccw: F=[f[::-1] for f in F]
                B.add('white',V,F,None,True)
            prev=(R,z)
        plate(B,'white',prev[0],prev[1],3)
DOMEZ=[39.6,41,43,45,47.4,49.5,51.6,53.6,55.4,56.9,58.1,58.9]
DOMER=[33.0,32.9,32.2,30.9,28.5,25.6,22.0,18.0,13.9,10.0,6.6,4.2]
def dome_pt(a,z,o=0):
    r=np.interp(z,DOMEZ,DOMER)+o; back=.90
    c,s=math.cos(a),math.sin(a); 
    return np.array([297+r*(c if c>0 else c*back), r*.765*s*(1+0.02*abs(s)), z])
def dome(B,shell=True):
    N=72; zg=[40.4,42.6,44.8,47.0,49.2,51.4]; zr=[51.4,53.6,55.4,56.9,58.1,58.9]
    def tri_ring(z0,z1,o,mat,fr,fr_r,skip=None):
        for k in range(N):
            a=lambda i:2*math.pi*i/N
            sh=.5*o; p0,p1=dome_pt(a(k+sh),z0),dome_pt(a(k+1+sh),z0); q0,q1=dome_pt(a(k+sh+.5),z1),dome_pt(a(k+1+sh+.5),z1)
            for tri,t in ((np.array([p0,p1,q0]),0),(np.array([p1,q1,q0]),1)):
                m=mat
                if skip and skip(k,t): m='roofwin'
                # facets catch the sky each at its own tilt
                B.add(m,tri,[(0,1,2)],[(0,0),(1,0),(.5,1)])
            if fr:
                for e in ((p0,q0),(p1,q0),(p0,p1)): tube(B,fr,[e[0],e[1]],fr_r,4,smooth=False)
    for j in range(5): tri_ring(zg[j],zg[j+1],j%2,'domeglass','domeframe',.05)
    for j in range(5): tri_ring(zr[j],zr[j+1],(j+5)%2,'roofpanel','roofline' if j<3 else None,.03,skip=(lambda k,t: t==0 and k%4==0) if j==0 else None)
    for z,r in ((51.4,.22),(40.4,.3)): tube(B,'white',[dome_pt(a,z) for a in np.linspace(0,2*math.pi,96,endpoint=False)],r,6,closed=True)
    lathe(B,'bluegrey',[(4.3,0),(4.5,.3),(4.3,1.0),(3.2,1.3),(3.0,2.0),(0.01,2.1)],297,0,58.7,32,sy=.8); 
    for k in range(3): post(B,'white',297+(k-1)*1.7,0,60.5,63.5+k%2*2,.07)
def deckhouse_fwd(B):
    """suite block behind the dome, decks 15 to 19, and the mast"""
    x0,n=227.0,17
    P=box(226.5,-23.6,279,23.6)
    for sd in (1,-1): # deck 15 dark band
        y=sd*23.7; a,b=((279.5,y),(226.6,y)) if sd>0 else ((226.6,y),(279.5,y)); quad(B,'lobbyglass',(*a,DZ[15]+.35),(*b,DZ[15]+.35),(*b,DZ[16]-.4),(*a,DZ[16]-.4),18)
        for x in np.arange(226.6,280,PITCH): boxm(B,'mull',x-.06,x+.06,*sorted((y,y+sd*.08)),DZ[15]+.35,DZ[16]-.4)
        for dk in (16,17):
            if sd<0: balcony_row(B,(x0,-23.9),(1,0),(0,-1),n,DZ[dk],H=3.2,depth=2.0)
            else: balcony_row(B,(x0+n*PITCH,23.9),(-1,0),(0,1),n,DZ[dk],H=3.2,depth=2.0)
        # tall glazed suite corner
        a,b=((247.5,sd*22.6),(227,sd*22.6)) if sd>0 else ((227,sd*22.6),(247.5,sd*22.6)); quad(B,'cabinglass',(*a,DZ[18]+.2),(*b,DZ[18]+.2),(*b,DZ[19]+2.6),(*a,DZ[19]+2.6),8,2,uv=(0,0,1,.5))
        for x in np.arange(227,248,2.56): boxm(B,'white',x-.12,x+.12,*sorted((sd*22.6,sd*22.9)),DZ[18],DZ[19]+2.7)
    slab(B,box(226.5,-24.2,277,24.2),DZ[16],.5,'teak'); slab(B,box(226.5,-24.0,276,24.0),DZ[18],.4,'teak')
    boxm(B,'white',226.6,227,-23.9,23.9,DZ[15],DZ[18],seg=3); 
    for dk in (15,16,17): quad(B,'lobbyglass',(226.5,22,DZ[dk]+.4),(226.5,-22,DZ[dk]+.4),(226.5,-22,DZ[dk]+2.7),(226.5,22,DZ[dk]+2.7),14)
    boxm(B,'white',227,247.5,-22.5,22.5,DZ[18]+.05,DZ[19]+2.8,seg=4,skip='sp',mats=dict(a='lobbyglass'))
    slab(B,box(225.6,-23.2,262,23.2),DZ[19]+3.1,.45,'greydeck'); rail(B,box(248.5,-23.6,275.5,23.6),DZ[18]+.02); rail(B,box(226,-22.8,261.6,22.8),DZ[19]+3.1)
    boxm(B,'white',248,266,-11,11,DZ[18],DZ[19]+2.6,seg=4,mats=dict(f='lobbyglass'))
    boxm(B,'bluegrey',247,262,-7.5,7.5,56.4,60.4,seg=4); boxm(B,'white',249,260.5,-5.5,5.5,60.4,62.6,seg=4)
    B2=[(3.2,0),(2.6,1.2),(1.1,1.6),(.75,4.6),(.45,5.0),(.3,7.6),(0.02,7.7)]; lathe(B,'white',B2,255.2,0,62.4,12)
    for z,w in ((65.2,2.8),(67.2,1.9)): boxm(B,'white',254.9,255.5,-w,w,z,z+.18)
    for c,r,m in (((259.2,9,59.6),2.1,'radome'),((259.2,-9,59.6),2.1,'radome'),((268.6,9.5,56.6),2.0,'bluegrey'),((268.6,-9.5,56.6),2.0,'bluegrey'),((241.5,-9,59.3),1.3,'radome'),((241.5,9,59.3),1.3,'radome')):
        sphere(B,m,c,r); post(B,'white',c[0],c[1],c[2]-r-2.6,c[2]-r+.3,.45,8)
# ---------- top decks
def sidebulge(x,base=HW): return base+1.6*math.exp(-((x-163)/30)**2)
D15=Polygon([(x,-sidebulge(x)) for x in np.linspace(40,281,90)]+[(x,sidebulge(x)) for x in np.linspace(281,40,90)])
AFT=Polygon([(40,HW),(40,-HW),(9,-HW),(4,-23),(2.2,-20),(2.0,-9),(6,-7.6),(12,-7.2),(12,7.2),(6,7.6),(2.0,9),(2.2,20),(4,23),(9,HW)])
PARK=rrect(137,194,-6.4,6.4,6.3); SURF=rrect(45,93,-6.4,6.4,6.0); FWDO=rrect(214,235,-6.2,6.2,6)
def topdecks(B):
    Z=DZ[15]; d15=D15.union(AFT).buffer(0).difference(PARK).difference(SURF)
    pool_r=smooth_poly([(185,-13.5),(178,-11.6),(163.5,-11.0),(149,-11.6),(142,-13.5),(146,-18.3),(163.5,-20.2),(181,-18.3)]); 
    cove=smooth_poly([(188,24.0),(186,19.6),(178.5,16.8),(171,19.6),(169,24.0),(178.5,25.2)])
    holes=pool_r.union(cove); hide=smooth_poly([(26.5,5.8),(27.5,0),(26.5,-5.8),(18,-6.9),(14.5,-5.4),(13.2,0),(14.5,5.4),(18,6.9)])
    mid=box(116,-30,227,30)
    body=d15.difference(holes)
    plate(B,'teak',body.intersection(mid),Z,1.6); plate(B,'greydeck',body.intersection(box(227,-30,300,30)),Z,3); plate(B,'greydeck',body.intersection(box(40,-30,116,30)),Z,3)
    aft=body.intersection(box(0,-30,40,30)).union(box(11.5,-7.6,30,7.6)).difference(hide); plate(B,'teakpale',aft,Z,1.5); plate(B,'white',aft,Z-1.1,3,up=False)
    wall(B,'white',d15,Z-.45,Z,2.4); wall(B,'white',aft.intersection(box(0,-9,13.4,9)),Z-2.2,Z-.45,2)
    rail(B,D15.union(AFT).buffer(0).intersection(box(0,-40,41,40)),Z); 
    for sd in (1,-1): poly_rail(B,[(x,sd*(sidebulge(x)-.15)) for x in np.linspace(117,226,70)][::-1 if sd>0 else 1],Z)
    for O in (PARK,): 
        c=np.array(O.buffer(.25).exterior.coords)[::-1]; poly_rail(B,c,Z)
    # pools
    def pool(P,z,depth=1.3,mat='pool',rim=.45,rmat='poolrim'):
        plate(B,'pooltile',P,z-depth,1.6); wall(B,'pooltile',P,z-depth,z,1.6,flip=True); plate(B,mat,P,z-.10,1.2); R=P.buffer(rim).difference(P); plate(B,rmat,R,z+.06,2); wall(B,rmat,P.buffer(rim),z,z+.06,1.6)
    pool(pool_r,Z); pool(cove,Z); pool(hide,Z,1.4)
    for x,y,r in ((186.5,-17.5,2.0),(140.5,-17.5,2.0),(206,20.5,2.1),(147,20.5,2.1),(33,17,1.8),(33,21,1.8)):
        c=Point(x,y).buffer(r,quad_segs=10); lathe(B,'poolrim',[(r+.35,0),(r+.35,.55),(r,.55),(r,.3)],x,y,Z,24); plate(B,'pool',c,Z+.45,1)
    # Lime & Coconut bar drum, stairs, deck 16 island
    d16f=smooth_poly([(227,23.5),(214,24.2),(203,23),(197,17),(195,8),(199,0),(197,-9),(200,-16),(207,-19),(216,-17),(227,-16)]).union(box(222,-23,227,23.5))
    slab(B,d16f,DZ[16],.45,'teak'); rail(B,d16f,DZ[16]); lathe(B,'limebar',[(8,0),(8,3.0)],206,4,Z,40)
    sw=smooth_poly([(224,9),(224,17),(216,19),(211,15),(213,9),(218,7)]); lathe(B,'poolrim',[(0.01,.5)],0,0,0,3) if False else None
    plate(B,'pool',sw,DZ[16]+.42,1.2); wall(B,'poolrim',sw.buffer(.4),DZ[16],DZ[16]+.5,1.5); plate(B,'poolrim',sw.buffer(.4).difference(sw),DZ[16]+.5,2)
    # port side ribbon of deck 16 (Chill Island) and starboard ribbon of deck 17 (Cloud 17)
    rib=Polygon([(x,sidebulge(x)+.6) for x in np.linspace(134,214,40)]+[(x,19.0-3.4*math.sin((x-134)/80*math.pi*3)**2) for x in np.linspace(214,134,40)]).buffer(0)
    slab(B,rib,DZ[16],.45,'teak'); rail(B,rib,DZ[16])
    c17=Polygon([(x,-(sidebulge(x)+.9)) for x in np.linspace(118,227,60)]+[(x,-(15.2+2.4*math.sin((x-118)/109*math.pi*2.5)**2)) for x in np.linspace(227,118,60)]).buffer(0)
    c17p=smooth_poly([(212,-22.8),(210,-18.4),(196,-18.6),(184,-19.8),(182,-22.4),(190,-24.2),(204,-24.0)])
    plate(B,'teak',c17.difference(c17p),DZ[17],1.6); plate(B,'white',c17,DZ[17]-.5,3,up=False); wall(B,'white',c17,DZ[17]-.5,DZ[17],2.4); rail(B,c17,DZ[17]); plate(B,'pool',c17p,DZ[17]-.08,1.2); 
    plate(B,'poolrim',c17p.buffer(.4).difference(c17p),DZ[17]+.05,2)
    for x in np.arange(121,226,5.2):
        post(B,'white',x,-(sidebulge(x)-.2),Z,DZ[17]-.5,.13,6); 
        if 136<x<212: post(B,'white',x,sidebulge(x)-.2,Z,DZ[16]-.45,.13,6)
    # aft house: Windjammer glass band and Thrill Island deck above it
    d16a=box(9,-24.6,116,24.6).union(smooth_poly([(116,24.6),(126,22),(134,16),(133,10),(124,8),(116,8)])).union(smooth_poly([(116,-24.6),(126,-22),(134,-16),(133,-10),(124,-8),(116,-8)])).buffer(0).difference(rrect(42,85,-6.6,6.6,6)).difference(box(0,-9,13,30))
    d16a=d16a.difference(box(0,-9.5,40,24.7).buffer(.01)) .union(box(9,-24.6,40,-9.5)).buffer(0)
    zone=[('turflime',box(0,-30,70,-9.6)),('turfblue',box(70,-30,101,-6.6)),('golf',box(40,6.6,76,30)),('turflime',box(76,6.6,101,30))]
    rest=d16a
    for m,P in zone: plate(B,m,d16a.intersection(P).intersection(rest),DZ[16],1.6); rest=rest.difference(P)
    plate(B,'greydeck',rest,DZ[16],2.4); plate(B,'white',d16a,DZ[16]-.5,3,up=False); wall(B,'white',d16a,DZ[16]-.55,DZ[16]+.25,2.4); rail(B,d16a,DZ[16]+.2,1.3)
    for sd in (1,-1):
        xa=40 if sd>0 else 15; y=sd*24.3; a,b=((116,y),(xa,y)) if sd>0 else ((xa,y),(116,y)); quad(B,'lobbyglass',(*a,Z+.3),(*b,Z+.3),(*b,DZ[16]-.5),(*a,DZ[16]-.5),36)
        for x in np.arange(xa,116.5,3.6): boxm(B,'mull',x-.07,x+.07,*sorted((y,y+sd*.1)),Z+.3,DZ[16]-.5)
    quad(B,'lobbyglass',(40,24,Z+.2),(40,-24,Z+.2),(40,-24,DZ[16]-.5),(40,24,DZ[16]-.5),20) ; quad(B,'lobbyglass',(116,-24,Z+.2),(116,24,Z+.2),(116,24,DZ[16]-.5),(116,-24,DZ[16]-.5),20)
    # FlowRider, starboard quarter
    boxm(B,'white',9.5,28,-24.2,-10.5,DZ[16],DZ[16]+1.6,seg=3); V=[]; m=14
    for i in range(m+1):
        t=i/m; x=lerp(11,26.5,t); h=1.62+2.3*(max(0,.55-t)/.55)**2
        V+=[(x,-23.2,DZ[16]+h),(x,-11.5,DZ[16]+h)]
    B.add('flow',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(m)],[(v[0],v[1]) for v in V],True)
    # sports court, port quarter
    boxm(B,'white',9,40,9.4,24.4,DZ[16]-.1,DZ[17]-.02,seg=4,mats=dict(p='lobbyglass')); plate(B,'court',box(11,10.4,38,23.4),DZ[17],2); 
    for x in np.arange(11,38.1,3): post(B,'mull',x,10.2,DZ[17],DZ[17]+4.2,.05); post(B,'mull',x,23.8,DZ[17],DZ[17]+4.2,.05)
    rail(B,box(9.2,9.6,40,24.2),DZ[17])
    # golf greens
    for _ in range(9):
        c=(rng.uniform(44,72),rng.uniform(10,22)); g=smooth_poly([(c[0]+math.cos(a)*rng.uniform(1.6,3.2),c[1]+math.sin(a)*rng.uniform(1.0,1.9)) for a in np.linspace(0,2*math.pi,7,endpoint=False)]); plate(B,'green',g,DZ[16]+.05,1.6)
def funnels(B):
    boxm(B,'white',106,145,-20,20,DZ[16],DZ[18]-.15,seg=4,skip='tb',mats=dict(f='lobbyglass')); slab(B,box(104,-21,147,21),DZ[18]+.4,.5,'greydeck'); rail(B,box(104,-21,147,21),DZ[18]+.4)
    boxm(B,'murala',101.5,106,-19,19,DZ[16],DZ[18]+3,seg=4)
    for sd in (1,-1):
        cy=sd*11.2; cx=125.5; zb=51.0
        lathe(B,'white',[(16.8,0),(17.2,.9),(16.0,2.2),(13.6,3.4)],cx+.4,cy,zb,40,sy=.55)
        H=12.0; n=15
        for k in range(n):
            t0=k/n; t1=(k+.62)/n; r=lambda t:lerp(13.4,9.6,t**.85); lean=-.10
            lathe(B,'louvre',[(r(t0)-.35,0),(r(t0),.02),(r(t1),H/n*.62),(r(t1)-.35,H/n*.64)],cx+lean*H*t0,cy,zb+3.4+H*t0,44,sy=.52,lean=(lean,0))
        lathe(B,'dark',[(12.6,0),(8.9,H)],cx,cy,zb+3.4,32,sy=.50,lean=(-.10,0))
        lathe(B,'white',[(9.9,0),(10.2,.35),(10.0,.8),(9.2,.9),(0.02,.9)],cx-1.2,cy,zb+3.4+H,44,sy=.55)
        # the white swoosh that folds back on itself
        for ys in (1,-1):
            pts=[]
            for t in np.linspace(0,1,40):
                x=np.interp(t,[0,.45,.55,.62,1],[-11,7.6,8.6,7.6,-8.6]); h=np.interp(t,[0,.4,.55,.62,1],[1.6,1.9,3.2,4.6,10.4]); r=lerp(13.4,9.6,(h/H)**.85); xr=x/r
                y=.52*r*math.sqrt(max(0.02,1-min(.98,xr*xr))); pts.append((cx-.1*h+x,cy+ys*(y+.12),zb+3.4+h))
            P=spline(pts[::3],4); 
            V=[];w=.95
            for i,p in enumerate(P):
                V+= [(p[0],p[1],p[2]-w*.8),(p[0],p[1]-ys*.12,p[2]+w*.8)]
            F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(P)-1)]; B.add('white',V,F+[f[::-1] for f in F],None,True)
        for x,y,r in ((-6.2,1.9,1.05),(-6.2,-1.9,1.05),(-3.0,1.9,1.05),(-3.0,-1.9,1.05),(.4,1.9,1.05),(.4,-1.9,1.05),(4.0,1.5,.9),(4.0,-1.5,.9),(6.6,0,.8)):
            tube(B,'pipe',[(cx-1.2+x,cy+y,zb+3.4+H),(cx-2.1+x,cy+y,zb+3.4+H+5.4)],r,14); lathe(B,'dark',[(.01,0),(r,0)],cx-2.1+x,cy+y,zb+3.4+H+5.35,14)
    for x,y,r in ((104.5,-15,1.9),(104.5,15,1.9),(146,-19.5,1.9),(146,19.5,1.9)): sphere(B,'radome',(x,y,57.2 if x<120 else 52.8),r); post(B,'white',x,y,DZ[18]+.4 if x<120 else DZ[16],(57.2 if x<120 else 52.8)-r+.2,.5,8)
def canopy(B):
    """the tent and its leaning cone over the pool bar"""
    c=np.array([199.5,2.0]); n=22; zt=60.2
    rim=[]
    for k in range(n):
        a=2*math.pi*k/n; rx=24.0 if math.cos(a)>0 else 37.0; rim.append((c[0]+rx*math.cos(a),c[1]+17.5*math.sin(a),52.9-.6*(k%2)))
    rows=9; V=[];T=[]
    sub=4; m=n*sub
    for j in range(rows+1):
        t=j/rows
        for i in range(m+1):
            k=i/sub; k0=int(k)%n; k1=(k0+1)%n; f=k-int(k); p=np.array(rim[k0])*(1-f)+np.array(rim[k1])*f
            r=(1-t); x=c[0]+(p[0]-c[0])*lerp(1,.105,t); y=c[1]+(p[1]-c[1])*lerp(1,.145,t)
            sag=(math.sin(f*math.pi)*.9)*(1-t)*(0.4+t); z=lerp(p[2],zt,t**1.55)-sag; V.append((x,y,z)); T.append((i/sub,t*8))
    F=[(j*(m+1)+i,j*(m+1)+i+1,(j+1)*(m+1)+i+1,(j+1)*(m+1)+i) for j in range(rows) for i in range(m)]; B.add('tent',V,F,T,True)
    lathe(B,'tentcone',[(3.6,0),(3.2,1.2),(2.75,8.6),(2.9,8.8),(2.4,8.8)],c[0]-.2,c[1],zt-.7,28,lean=(-.22,0)); lathe(B,'dark',[(.01,0),(2.5,0)],c[0]-.2-.22*8.6,c[1],zt+7.7,28)
    for k,p in enumerate(rim): post(B,'white',p[0],p[1],DZ[16] if p[0]>196 else DZ[15],p[2],.13,6)
    lathe(B,'limebar',[(11.5,0),(11.8,.2),(11.8,2.2),(11.2,2.4)],204,2,50.2,48,sy=.9); lathe(B,'white',[(.01,2.5),(12.4,2.4),(12.4,2.0),(11.4,1.9)][::-1],204,2,50.4,48,sy=.9); lathe(B,'teak',[(11.6,0),(.01,.01)],204,2,50.2,48,sy=.9)
    for k in range(10): a=k*.628; post(B,'white',204+9*math.cos(a),2+8*math.sin(a),DZ[16],50.2,.2,8)
SLIDES={}
def slides(B):
    z=DZ[16]; D=lambda *p:[(a,b,z+c) for a,b,c in p]
    T1=(96,-13); T2=(39,-13)  # towers: Adrenaline Peak side and the aft one
    SL=[('s_magenta',1.45,D((92,-15,15.2),(84,-17,14.0),(74,-18,12.4),(64,-18,11.0),(58,-15,10.2),(57,-10.5,9.6),(62,-8.5,8.6),(70,-9,7.2),(78,-11,5.6),(83,-15,4.2),(79,-19.5,2.8),(70,-20.5,1.4),(64,-20.5,.9))),
        ('s_green',1.45,D((92,-11,13.6),(85,-9.5,12.4),(79,-10,10.8),(74,-13,8.6),(72,-17.6,7.0),(77,-20.6,5.4),(85,-20,4.0),(88,-15.5,2.9),(83,-12,1.8),(74,-13.5,1.0),(68,-14.5,.9))),
        ('s_blue',1.0,D((41,-16,16.5),(47,-18,15.2),(52,-16.5,14),(51,-12,12.9),(45,-10.5,11.8),(41,-13.5,10.6),(44,-18.5,9.4),(52,-20,8),(62,-19.5,6.4),(72,-17,5.0),(80,-16.8,3.4),(86,-18.5,1.8),(81,-21.4,.9),(72,-21.8,.8))),
        ('s_navy',1.0,D((41,-11,14.6),(46,-9,13.2),(52,-10,11.8),(53,-15,10.4),(48,-19,9.2),(42,-18,8.0),(41,-12.5,6.8),(47,-9.6,5.6),(56,-10.5,4.6),(66,-12,3.4),(74,-15,2.0),(78,-17.8,.9))),
        ('s_orange',1.0,D((40,-14,10.6),(44,-20,9.2),(52,-21.6,7.6),(60,-20,6.0),(62,-15,4.6),(56,-12.2,3.4),(49,-14.5,2.2),(51,-19,1.2),(60,-21.5,.8))),
        ('s_yellow',.9,D((94,-9.8,10.4),(90,-8.2,7.0),(86,-8.0,3.4),(82,-8.1,1.3),(74,-8.6,.7)))]
    for m,r,P in SL:
        C=spline(P,9); SLIDES[m]=(C,r); tube(B,m,C,r,14)
        for i in range(0,len(C)-1,5): # flange rings
            t=C[min(i+1,len(C)-1)]-C[i]; t/=np.linalg.norm(t); tube(B,m,[C[i]-t*.09,C[i]+t*.09],r+.13,14,smooth=False)
        for i in range(4,len(C),13):
            p=C[i]; 
            if p[2]-z>2.2 and -23.6<p[1]<-6.9: post(B,'brown',p[0],p[1],z,p[2]-r*.8,.28,8); boxm(B,'brown',p[0]-.25,p[0]+.25,p[1]-r*1.0,p[1]+r*1.0,p[2]-r-.35,p[2]-r-.05)
    # the green bowl
    C=np.array([76,-15.4,z+9.3]); V=[]; 
    ax=np.array([-.62,-.10,.78]); ax/=np.linalg.norm(ax); u=np.cross(ax,[0,1,0]); u/=np.linalg.norm(u); w=np.cross(ax,u); n=28
    prof=[(1.3,-3.6),(2.3,-2.8),(3.5,-1.3),(4.5,.6),(5.1,2.4)]
    for r,h in prof:
        for k in range(n+1): a=2*math.pi*k/n; V.append(C+ax*h+r*(math.cos(a)*u+math.sin(a)*w))
    F=[(j*(n+1)+k,j*(n+1)+k+1,(j+1)*(n+1)+k+1,(j+1)*(n+1)+k) for j in range(len(prof)-1) for k in range(n)]; B.add('s_lime',V,F,None,True)
    tube(B,'brown',[C+ax*2.4+5.15*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*math.pi,28,endpoint=False)],.2,6,closed=True)
    for a in (0,1.6,3.1,4.7): p=C+ax*2.2+5.1*(math.cos(a)*u+math.sin(a)*w); post(B,'brown',C[0]+(p[0]-C[0])*.25,C[1]+(p[1]-C[1])*.25,z,p[2],.24,8,x1=p[0],y1=p[1])
    # towers
    def tower(x,y,h,w,roof):
        for a in (-1,1):
            for b in (-1,1): post(B,'brown',x+a*w,y+b*w,z,z+h+2.6,.36,8)
        for k,zz in enumerate(np.arange(3.2,h+.1,3.2)):
            boxm(B,'woodslat',x-w-.4,x+w+.4,y-w-.4,y+w+.4,z+zz-.25,z+zz); rail(B,box(x-w-.4,y-w-.4,x+w+.4,y+w+.4),z+zz,1.1,'slatrail','brown')
        for k in range(int(h/3.2)): # stairs
            sx=1 if k%2 else -1; V=[]
            for s in range(11): t=s/10; boxm(B,'woodslat',x+sx*lerp(-w,w,t)-.18,x+sx*lerp(-w,w,t)+.18,y-w-1.9,y-w-.5,z+k*3.2+3.2*t-.09,z+k*3.2+3.2*t)
        lathe(B,roof,[(w*1.75,0),(w*1.85,.25),(w*1.2,1.15),(.02,1.55)],x,y,z+h+2.6,20,sy=.9)
    tower(*T1,13.6,3.1,'brown'); tower(T2[0],T2[1],15.2,2.7,'brown'); boxm(B,'muralb',32.6,35.2,-17.6,-9.4,z,z+18.6,seg=3)
    for x in np.arange(44,100,5.6): 
        for y in (-23.3,): post(B,'brown',x,y,z,z+rng.uniform(4.6,6.6),.42,8)
    # coloured slat fence and climbing course
    cols=['s_magenta','s_orange','s_yellow','s_blue','s_navy','s_green']
    for i,x in enumerate(np.arange(42,101,.34)): h=rng.uniform(1.4,2.3); boxm(B,cols[int(rng.integers(6))],x,x+.2,-7.7,-7.55,z,z+h,skip='tb')
    for x in np.arange(80,101,5): post(B,'brown',x,12,z,z+8.4,.3,8); post(B,'brown',x,20,z,z+8.4,.3,8)
    for zz in (4.4,8.2):
        for y in (12,20): tube(B,'brown',[(80,y,z+zz),(100,y,z+zz)],.16,6)
        for x in np.arange(80,101,5): tube(B,'brown',[(x,12,z+zz),(x,20,z+zz)],.16,6)
        for x in np.arange(80.6,100,1.3): boxm(B,cols[int(rng.integers(6))],x,x+.55,12,20,z+zz-.05,z+zz+.03) if rng.random()<.5 else None
    # Crown's Edge, port side skywalk
    pts=[(133,24.8,z+3.6),(127,27.6,z+4.6),(119,28.6,z+5.0),(111,27.8,z+4.6),(105,25.2,z+3.6)]; C=spline(pts,6); tube(B,'s_yellow',C,.22,8); tube(B,'white',C+[0,0,1.6],.08,6)
    for p in C[::3]: tube(B,'white',[(p[0],24.0,p[2]-1.2),tuple(p)],.1,6); post(B,'white',p[0],p[1],p[2],p[2]+1.6,.05)
def build():
    B=Bag(); hull(B); hull_details(B); superstructure(B); promenade(B); lifeboats(B); bowworks(B); dome(B); deckhouse_fwd(B); topdecks(B); funnels(B); canopy(B); slides(B); return B
if __name__=='__main__':
    import time; t=time.time(); B=build(); print('tris',B.tris(),'mats',len(B.m),'chairs',len(CHAIRS),round(time.time()-t,1),'s')
    for (m,s),d in sorted(B.m.items(),key=lambda k:-sum(len(f)-2 for f in k[1]['F'])): print(m,s,sum(len(f)-2 for f in d['F']),end='; ')
