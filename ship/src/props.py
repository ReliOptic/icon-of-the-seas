# instanced things: one template each, many places
from geo import *
import ship
from ship import *
def lounger(B,m='lounge',f='loungeframe'):
    P=[(-.95,.34),(.12,.34),(.72,.72)]; w=.31
    for (x0,z0),(x1,z1) in zip(P[:-1],P[1:]):
        quad(B,m,(x0,-w,z0),(x1,-w,z1),(x1,w,z1),(x0,w,z0)); quad(B,f,(x0,w,z0-.06),(x1,w,z1-.06),(x1,-w,z1-.06),(x0,-w,z0-.06))
    V=[(-.95,-w,.28),(.12,-w,.28),(.72,-w,.66),(.72,-w,.72),(.12,-w,.34),(-.95,-w,.34)]; B.add(f,V,[(0,1,4,5),(1,2,3,4)]); B.add(f,[(a,-b,c) for a,b,c in V],[(5,4,1,0),(4,3,2,1)]); quad(B,f,(-.95,w,.28),(-.95,-w,.28),(-.95,-w,.34),(-.95,w,.34))
    for x in (-.8,.25):
        for y in (-.27,.27): post(B,f,x,y,0,.3,.025)
def umbrella(B,m='umbrella'):
    n=8; post(B,'white',0,0,0,2.6,.035,5); lathe(B,m,[(1.45,2.15),(.75,2.42),(.02,2.65)],0,0,0,n,smooth=False); lathe(B,m,[(1.45,2.15),(1.45,2.0)][::-1],0,0,0,n,smooth=False)
def chair(B):
    boxm(B,'loungeframe',-.28,.28,-.3,.3,.36,.46,skip=''); boxm(B,'loungeframe',-.30,-.22,-.3,.3,.46,.95,skip='b')
    for x in (-.24,.24):
        for y in (-.26,.26): post(B,'loungeframe',x,y,0,.36,.02)
def palm(B,h=5.6,seed=1):
    r=np.random.default_rng(seed); C=[(0,0,0),(.10,.03,h*.35),(.28,.02,h*.7),(.55,0,h)]; tube(B,'trunk',spline(C,3),[.19-.09*t for t in np.linspace(0,1,10)],7)
    top=np.array(C[-1]); n=17
    for k in range(n):
        a=2*math.pi*k/n+r.normal(0,.12); el=r.uniform(.15,1.0); L=r.uniform(2.2,2.9); m=6; V=[];T=[]
        d=np.array([math.cos(a),math.sin(a),0]); s=np.array([-d[1],d[0],0])
        for i in range(m+1):
            t=i/m; p=top+d*L*t*math.cos(el*.6*(1-t*.4))+np.array([0,0,L*(math.sin(el)*t-1.05*t*t)]); w=.36*math.sin(min(1,t*1.25+.12)*math.pi*.92)+.02
            V+=[p-s*w-[0,0,w*.35],p,p+s*w-[0,0,w*.35]]; T+=[(0,t),(.5,t),(1,t)]
        F=[]
        for i in range(m): F+=[(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]
        B.add('frond',V,F,T,True)
def tree(B,seed=1,h=5.0):
    """trunk and leaf cards round a few boughs"""
    r=np.random.default_rng(seed); tube(B,'trunk',spline([(0,0,0),(.05,.05,h*.3),(-.05,.1,h*.62)],3),[.13]*3+[.1]*3+[.06],6)
    cs=[(0,0,h*.78,1.35),(.9,.3,h*.62,.95),(-.8,.5,h*.66,1.0),(.1,-.95,h*.64,.95),(-.2,.3,h*.95,.85)]
    for cx,cy,cz,R in cs:
        for _ in range(34):
            v=r.normal(size=3); v/=np.linalg.norm(v); p=np.array([cx,cy,cz])+v*R*r.uniform(.72,1.0)*[1,1,.82]; nrm=v+r.normal(size=3)*.45; nrm/=np.linalg.norm(nrm)
            a=np.cross(nrm,r.normal(size=3)); a/=np.linalg.norm(a); b=np.cross(nrm,a); s=r.uniform(.42,.66); k=int(r.integers(4)); u0,v0=(k%2)*.5,(k//2)*.5
            B.add('leaf',[p-a*s-b*s,p+a*s-b*s,p+a*s+b*s,p-a*s+b*s],[(0,1,2,3)],[(u0,v0),(u0+.5,v0),(u0+.5,v0+.5),(u0,v0+.5)])
def shrub(B,seed=1):
    r=np.random.default_rng(seed)
    for _ in range(26):
        v=r.normal(size=3); v[2]=abs(v[2]); v/=np.linalg.norm(v); p=v*[.75,.75,.6]*r.uniform(.6,1)+[0,0,.15]; nrm=v+r.normal(size=3)*.5; nrm/=np.linalg.norm(nrm); a=np.cross(nrm,r.normal(size=3)); a/=np.linalg.norm(a); b=np.cross(nrm,a); s=r.uniform(.3,.46); k=int(r.integers(4)); u0,v0=(k%2)*.5,(k//2)*.5
        B.add('leaf',[p-a*s-b*s,p+a*s-b*s,p+a*s+b*s,p-a*s+b*s],[(0,1,2,3)],[(u0,v0),(u0+.5,v0),(u0+.5,v0+.5),(u0,v0+.5)])
def lamp(B):
    post(B,'dark',0,0,0,3.1,.045,6); sphere(B,'globe',(0,0,3.3),.24,10)
TEMPL=dict(lounger=lounger,umbrella=umbrella,chair=chair,palm=palm,tree=tree,shrub=shrub,lamp=lamp)
def park():
    """Central Park: a winding path between planted beds (deck 8, 128..241 m)"""
    xs=np.linspace(130,240,70); mid=[2.6*math.sin((x-130)/110*math.pi*3.1) for x in xs]
    path=Polygon([(x,m-1.9) for x,m in zip(xs,mid)]+[(x,m+1.9) for x,m in zip(xs[::-1],mid[::-1])]).buffer(0); hall=box(129,-7.9,241,7.9); shop=box(129,-7.9,241,-6.4).union(box(129,6.4,241,7.9))
    beds=hall.difference(path.buffer(.3)).difference(shop.buffer(.6)); return path,beds
def places():
    r=np.random.default_rng(11); I={k:[] for k in TEMPL}; Z=DZ[15]
    d15=D15.union(AFT).buffer(0).difference(PARK.buffer(1.2)).difference(SURF.buffer(1.2))
    pool_r=smooth_poly([(185,-13.5),(178,-11.6),(163.5,-11.0),(149,-11.6),(142,-13.5),(146,-18.3),(163.5,-20.2),(181,-18.3)]); cove=smooth_poly([(188,24.0),(186,19.6),(178.5,16.8),(171,19.6),(169,24.0),(178.5,25.2)])
    ob=[pool_r.buffer(2.0),cove.buffer(2.0),Point(206,4).buffer(9.5),box(218,-9,228,9)]+[Point(x,y).buffer(3.2) for x,y in ((186.5,-17.5),(140.5,-17.5),(206,20.5),(147,20.5))]
    A=d15.intersection(box(118,-30,222,30)).buffer(-1.3)
    for o in ob: A=A.difference(o)
    def rows(A,z,angf,dx=.92,dy=2.55,p=.93,m='lounger',tint=0,x0=0,x1=370,y0=-26,y1=26,gap=11):
        pa=prep(A.buffer(-.55))
        for y in np.arange(y0,y1,dy):
            for i,x in enumerate(np.arange(x0,x1,dx)):
                if i%gap<2 or not pa.contains(Point(x,y)) or r.random()>p: continue
                I[m].append((x+r.normal(0,.03),y+r.normal(0,.05),z,angf(x,y)+r.normal(0,.04),1,tint))
    rows(A,Z,lambda x,y:(math.pi/2 if y>0 else -math.pi/2)+math.pi,x0=118,x1=222)
    c17=Polygon([(x,-(sidebulge(x)+.9)) for x in np.linspace(120,180,40)]+[(x,-(15.2+2.4*math.sin((x-118)/109*math.pi*2.5)**2)) for x in np.linspace(180,120,40)]).buffer(-.9); rows(c17,DZ[17]+.02,lambda x,y:math.pi/2,x0=120,x1=182,tint=1)
    c17=Polygon([(x,-17.6) for x in np.linspace(184,224,10)]+[(x,-16.0) for x in np.linspace(224,184,10)]).buffer(.2); rows(c17,DZ[17]+.02,lambda x,y:math.pi/2,x0=184,x1=224,tint=1,y0=-16.8,y1=-16)
    rib=Polygon([(x,sidebulge(x)-.3) for x in np.linspace(136,212,40)]+[(x,19.6-3.4*math.sin((x-134)/80*math.pi*3)**2) for x in np.linspace(212,136,40)]).buffer(0); rows(rib,DZ[16]+.02,lambda x,y:-math.pi/2,x0=136,x1=212,y0=17,y1=25,tint=1)
    h=box(4,8.4,38,23).difference(Point(33,17).buffer(3)).difference(Point(33,21).buffer(3)); rows(h,Z,lambda x,y:0,x0=5,x1=38,y0=9.6,y1=23,dx=2.4,dy=.95,gap=99,tint=2)
    h=box(3,-22,11,-8.6); rows(h,Z,lambda x,y:0,x0=3.6,x1=11,y0=-21,y1=-9,dx=2.4,dy=.95,gap=99,tint=2)
    lim=box(10,-23,100,-21.2); rows(box(42,-23.2,100,-22.0).buffer(.8),DZ[16]+.02,lambda x,y:-math.pi/2,x0=30,x1=44,y0=-21,y1=-19,tint=3)
    rows(box(76,8.4,104,23).buffer(0),DZ[16]+.02,lambda x,y:math.pi/2,x0=101,x1=106,y0=9,y1=23,tint=3); rows(box(29,-23.5,41,-10.5),DZ[16]+.02,lambda x,y:-math.pi/2,x0=29,x1=32.2,tint=3)
    for x,y,t in ((170,-15,3),(157,-15,3),(178.5,21,3)): I['umbrella'].append((x,y,Z-.5,0,2.0,t))
    L=[p for p in I['lounger'] if p[2]<DZ[15]+.1]
    for p in L[::7]:
        if r.random()<.55: I['umbrella'].append((p[0]+.45,p[1]+(1.1 if p[1]<0 else -1.1),p[2],r.random(),1.0,int(r.integers(0,3))))
    for x,y in ((190,-13),(189,-20),(138,-13),(137.5,-20),(164,-22.6),(150,-22),(178,-22),(191,17.5),(166,17.5),(178.5,14.8),(196,14),(197,-10),(133,14),(133,-14),(128,8.5),(128,-8.5),(215,21),(214,-21),(170,8.6),(156,8.6),(170,-8.8),(156,-8.8),(184,8.8),(144,8.8)): I['palm'].append((x,y,Z,r.random()*6.28,r.uniform(.8,1.15),0))
    for x,y in ((30,9.4),(30,23),(12,9.6),(36,12),(8,-9.4),(8,-22)): I['palm'].append((x,y,Z,r.random()*6.28,r.uniform(.65,.85),0))
    for x in (47,58,69,81,92,100): I['palm'].append((x,-7.9,DZ[16],r.random()*6.28,r.uniform(.7,.9),0))
    path,beds=park(); pb=prep(beds.buffer(-.35)); n=0
    while n<74:
        x,y=r.uniform(130,240),r.uniform(-7,7)
        if pb.contains(Point(x,y)) and all((x-a[0])**2+(y-a[1])**2>5.2 for a in I['tree']): I['tree'].append((x,y,DZ[8]+.1,r.random()*6.28,r.uniform(.7,1.5),0)); n+=1
    n=0
    while n<420:
        x,y=r.uniform(130,240),r.uniform(-7.2,7.2)
        if pb.contains(Point(x,y)): I['shrub'].append((x,y,DZ[8]+.1,r.random()*6.28,r.uniform(.6,1.25),0)); n+=1
    for x in np.arange(134,240,7.5): m=2.6*math.sin((x-130)/110*math.pi*3.1); I['lamp'].append((x,m+(2.5 if int(x)%2 else -2.5),DZ[8]+.1,0,1,0))
    for x in (187,140,212,195,130): I['lamp'].append((x,-22,Z,0,1.1,0)); I['lamp'].append((x,22,Z,0,1.1,0))
    for c in ship.CHAIRS: I['chair'].append((*c,1,0))
    return I
def surfside(B):
    """carousel and splash bay on deck 7"""
    z=DZ[7]+.06; lathe(B,'white',[(5.4,0),(5.4,.35),(0.02,.36)],63,0,z,32); post(B,'s_yellow',63,0,z,z+5.4,.55,10,smooth=True)
    n=16
    for k in range(n):
        a0,a1=2*math.pi*k/n,2*math.pi*(k+1)/n; p=lambda r,a,h:(63+r*math.cos(a),r*math.sin(a),z+h); m='white' if k%2 else 's_blue'
        B.add(m,[p(5.8,a0,4.4),p(5.8,a1,4.4),p(.2,a1,6.6),p(.2,a0,6.6)],[(0,1,2,3)]); B.add(m,[p(5.8,a0,3.7),p(5.8,a1,3.7),p(5.8,a1,4.4),p(5.8,a0,4.4)],[(0,1,2,3)]); post(B,'s_yellow',*p(4.4,a0,0)[:2],z+.35,z+4.2,.05,6)
        c=np.array(p(4.4,a0,1.5+.35*math.sin(k*2.1))); col=['s_magenta','s_orange','white','s_navy'][k%4]; t=np.array([-math.sin(a0),math.cos(a0),0]); tube(B,col,[c-t*.75,c-t*.3,c+t*.35,c+t*.7+[0,0,.45],c+t*1.0+[0,0,.5]],[.16,.3,.27,.16,.07],8,cap=True)
    for x,y,h,m in ((22,-3,5.2,'s_orange'),(26,3,6.2,'s_magenta'),(30,-2,4.6,'s_blue'),(18,3.5,3.8,'s_yellow'),(35,3.8,5.0,'s_green')):
        post(B,'white',x,y,z,z+h,.14,8); lathe(B,m,[(1.5,0),(1.1,.55),(.02,.8)],x,y,z+h,18)
        for k in range(3): tube(B,m,[(x+1.1*math.cos(a)*(1+k*.5),y+1.1*math.sin(a)*(1+k*.5),z+.3) for a in np.linspace(0,math.pi,9)],.04,5) if False else None
    for k in range(5):
        x=40+k*2.6; tube(B,['s_magenta','s_yellow','s_blue','s_green','s_orange'][k],[(x,-4+4*math.cos(a)+0,z+3.1*math.sin(a)) for a in np.linspace(0,math.pi,17)],.13,8)
    P=smooth_poly([(8,-5),(8,5),(13,6),(14.5,0),(13,-6)]); plate(B,'pool',P,z+.45,1.2); wall(B,'poolrim',P.buffer(.4),z,z+.5,1.5); plate(B,'poolrim',P.buffer(.4).difference(P),z+.5,2)
    boxm(B,'s_yellow',84,98,-7.8,-5.5,z,z+3,seg=2); boxm(B,'s_blue',72,82,5.6,7.8,z,z+3,seg=2)
def extra(B):
    path,beds=park(); plate(B,'bed',beds,DZ[8]+.32,1.4); wall(B,'stone',beds,DZ[8]+.05,DZ[8]+.42,2); plate(B,'paver',path.buffer(.3),DZ[8]+.09,1.4); surfside(B)
    for sd in (1,-1): # shopfronts of the park
        for x in np.arange(130,240,5.5): boxm(B,'shopfront',x,x+4.9,*sorted((sd*8.25,sd*7.9)),DZ[8]+.1,DZ[8]+2.5,skip='tb'); boxm(B,['s_navy','limebar','brown','bluegrey'][int(x)%4],x,x+4.9,*sorted((sd*7.9,sd*6.9)),DZ[8]+2.5,DZ[8]+2.62)
