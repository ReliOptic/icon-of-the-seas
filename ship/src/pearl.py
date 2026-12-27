# Royal Promenade, deck 5: the stair climbs through The Pearl to deck 6. x toward the sphere (forward)
from kit import *
R,CZ=7.95,5.75
def build():
    B=Bag(); r=np.random.default_rng(5); pi=math.pi; D6=4.0
    def P(t,ph,rad): return np.array([-rad*math.cos(t),rad*math.sin(t)*math.sin(ph),CZ+rad*math.sin(t)*math.cos(ph)*1.0])   # t from the front axis, ph from straight up
    t0=lambda ph:math.radians(33+4*math.sin(ph)**2+(17 if math.cos(ph)<0 else 0)*math.cos(ph)**2); t1=lambda ph:math.radians(33)
    m,n=26,96
    def shell(mat,rad,flip,a0=0,a1=1,m=m,n=n):
        V=[];U=[]
        for i in range(m+1):
            for k in range(n+1):
                ph=2*pi*k/n; t=lerp(t0(ph),pi-t1(ph),lerp(a0,a1,i/m)); V.append(P(t,ph,rad)); U.append((ph*6,t*6))
        F=[(i*(n+1)+k,i*(n+1)+k+1,(i+1)*(n+1)+k+1,(i+1)*(n+1)+k) for i in range(m) for k in range(n)]; B.add(mat,V,[f[::-1] for f in F] if flip else F,U,True)
    shell('pearl',R,False); shell('inner',R-.75,True)
    # seams: long diagonals wrapped round the shell
    for s in (1,-1):
        for k in range(12):
            pts=[]
            for q in np.linspace(0,1,40): ph=2*pi*k/12+s*q*1.15; t=lerp(t0(ph),pi-t1(ph),q); pts.append(P(t,ph,R+.004))
            tube(B,'seam',pts,.016,4)
    # lips of the two mouths
    for f in (0,1):
        L=[]
        for k in range(97):
            ph=2*pi*k/96; t=t0(ph) if f==0 else pi-t1(ph); L.append([P(t,ph,q) for q in (R,R+.10,R-.10,R-.42,R-.75)])
        L=np.array(L); d=-1 if f==0 else 1
        for j,(x0,x1) in enumerate(((0,-.28),(-.28,-.34),(-.34,-.18),(-.18,0))):
            A=L[:,[0,2,3,4][j]]+[d*abs(x0),0,0]; C_=L[:,[2,3,4,4][j]]+[d*abs(x1),0,0]; V=np.r_[A,C_]; B.add('pearl',V,[(i,i+1,98+i,97+i) for i in range(96)],None,True)
        tube(B,'ledmag',[p+[d*.36,0,0] for p in (L[:,3]+L[:,2])/2],.035,6)
    # kinetic tiles: diamonds, each turned a little by a travelling wave
    rows=26; cnt=0
    for i in range(rows):
        q=(i+.5)/rows
        tm=lerp(.85,pi-.6,q); N_=int(2*pi*math.sin(tm)*(R-.8)/.50)
        for k in range(N_):
            ph=2*pi*(k+.5*(i%2))/N_; t=lerp(t0(ph)+.05,pi-t1(ph)-.05,q); c=P(t,ph,R-.95)
            if c[2]<.3: continue
            nrm=np.array([0,0,CZ])-c; nrm/=np.linalg.norm(nrm); u=np.cross(nrm,[1,0,0]); u/=np.linalg.norm(u); v=np.cross(nrm,u); w=.75*math.sin(ph*3+q*7)+.35*math.sin(ph*7-q*11); v2=v*math.cos(w)+nrm*math.sin(w); s=.235; B.add('tileA' if (math.sin(ph*3+q*7)>-.2) else 'tileB',[c+u*s,c+v2*s*1.25,c-u*s,c-v2*s*1.25],[(0,1,2,3)]); cnt+=1
    print('tiles',cnt)
    # stair
    ns=25; x0,x1=-6.7,2.8; w=lambda x:3.1+.5*max(0,(-x-3)/3.7)
    for i in range(ns):
        xa,xb=lerp(x0,x1,i/ns),lerp(x0,x1,(i+1)/ns); z=D6*(i+1)/ns; ww=w(xa); boxm(B,'step',xa,x1+.3,-ww,ww,z-D6/ns,z-.02,skip='bfps'); boxm(B,'tread',xa-.03,xb+.02,-ww,ww,z-.035,z,skip='b'); boxm(B,'ledrose',xa-.012,xa-.004,-ww+.05,ww-.05,z-.062,z-.042)
    boxm(B,'tread',x1,15,-3.1,3.1,D6-.3,D6)
    for sd in (1,-1):
        X=np.linspace(x0-.6,x1+.4,30); z=lambda x:max(0,min(D6,(x-x0)/(x1-x0)*D6)); V=[];
        for x in X: a=w(x); V+=[(x,sd*a,z(x)-.3),(x,sd*(a+.02),z(x)+1.05),(x,sd*(a+.34),z(x)+1.12),(x,sd*(a+.9),max(0,z(x)-.5))]
        F=[];[F.extend([(4*i+j,4*i+4+j,4*i+5+j,4*i+1+j)]) for i in range(29) for j in range(3)]; B.add('pearl',V,F if sd<0 else [f[::-1] for f in F],None,True); tube(B,'ledmag',[(x,sd*(w(x)-.015),z(x)+.16) for x in X],.018,5); tube(B,'steel',[(x,sd*(w(x)-.12),z(x)+.98) for x in X],.026,8)
    for y in (0,): tube(B,'steel',[(x,y,z(x)+.98) for x in X],.026,8); [tube(B,'steel',[(x,y,z(x)),(x,y,z(x)+.98)],.018,6) for x in X[2::4]]
    # floors
    lathe(B,'fpale',[(.01,0),(10.6,0)],0,0,0,96); lathe(B,'fdark',[(10.6,0),(12.2,0)],0,0,0,96); lathe(B,'fwood',[(12.2,0),(13.3,0)],0,0,0,96); lathe(B,'brass',[(10.58,.002),(10.63,.002)],0,0,0,96); lathe(B,'brass',[(12.18,.002),(12.23,.002)],0,0,0,96)
    plate(B,'fpale2',box(-70,-21,24,21).difference(Point(0,0).buffer(13.28,quad_segs=48)),0,3)
    # sides: deck 6 galleries, the tall windows, columns
    H=12.6
    for sd in (1,-1):
        G=box(-24,13.2,24,20.8).difference(Point(0,0).buffer(13.9)); G=affinity.scale(G,1,sd,origin=(0,0)); plate(B,'fwood2',G,D6,2); plate(B,'white',G,D6-.45,3,up=False); wall(B,'white',G,D6-.45,D6+.02,1); wall(B,'ledmag2',G.buffer(.015),D6-.4,D6-.37,1)
        e=np.array([p for p in G.exterior.coords if abs(p[1])<20.6]); e=e[np.argsort(e[:,0])]; poly_rail(B,[(p[0],p[1]+sd*.12) for p in e],D6,1.1,'pane','steel',1.6)
        for x in np.arange(-24,24.1,3.0): boxm(B,'mullw',x-.09,x+.09,*sorted((sd*20.65,sd*20.9)),0,H)
        for z in (0,D6-.4,D6,8.1): boxm(B,'mullw',-24,24,*sorted((sd*20.7,sd*20.86)),z,z+.14)
        quad(B,'pane',(-24,sd*20.8,0),(24,sd*20.8,0),(24,sd*20.8,H),(-24,sd*20.8,H),16,4)
        for x in (-19,-9.5,9.5,19): 
            y=sd*(13.9 if abs(x)>11 else 14.6); lathe(B,'pearlcol',[(.42,0),(.42,H-1.8),(.62,H-.9),(1.3,H)],x,y,0,28); lathe(B,'ledwarm',[(.47,D6-.6),(.47,D6-.55)],x,y,0,28)
        # below the gallery: bar and shop, warm
        for x in np.arange(-23,23,4.2):
            if abs(x+2)<8: continue
            boxm(B,'wood',x,x+.35,*sorted((sd*17.4,sd*17.8)),0,D6-.45)
        # chairs and tables on the gallery are placed below
    # ceiling: beams from the sphere outward, coloured light between
    plate(B,'ceil',box(-24,-21,24,21).difference(Point(0,0).buffer(9.6)),H+.9,3,up=False); lathe(B,'pearlcol',[(9.6,H+.9),(9.6,H-.1),(9.0,H-.35),(8.6,H-.1),(8.6,H+2.6)],0,0,0,96); lathe(B,'ledmag',[(8.98,H-.38),(8.9,H-.38)],0,0,0,96); lathe(B,'ceil',[(8.6,H+2.6),(.01,H+2.6)],0,0,0,48)
    for k in range(28):
        a=2*pi*(k+.5)/28; u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]])*.17; L=min(26,20.8/max(.01,abs(u[1])),24/max(.01,abs(u[0]))); p0,p1=u*9.5,u*L; zz=(H-.02,H+.9)
        for a_,b_ in ((p0-v,p1-v),(p1+v,p0+v)): B.add('white',[(*a_,zz[0]),(*b_,zz[0]),(*b_,zz[1]),(*a_,zz[1])],[(0,1,2,3)])
        B.add('white',[(*(p0-v),zz[0]),(*(p0+v),zz[0]),(*(p1+v),zz[0]),(*(p1-v),zz[0])],[(0,1,2,3)])
        c=u*(9.5+(L-9.5)*.5); t=2*pi/28; q=lambda R_,s:(R_*math.cos(a+s),R_*math.sin(a+s),H+.86)
        B.add('ledpanM' if k%4<2 else 'ledpanB',[q(10.5,t*.25),q(10.5,t*.75),q(min(L-1,16),t*.72),q(min(L-1,16),t*.28)],[(0,1,2,3)])
        for R_ in (11.5,14.5): 
            if R_<L-1: x,y=R_*math.cos(a),R_*math.sin(a); post(B,'steel',x,y,H-.5,H,.07,10); B.add('downl',[(x+.065*math.cos(s),y+.065*math.sin(s),H-.505) for s in np.linspace(0,2*pi,12,endpoint=False)][::-1],[tuple(range(12))])
    # beyond the far mouth: deck 6 lounge and its window
    boxm(B,'white',23.6,24,-21,21,0,1.0); quad(B,'pane',(23.8,-21,1),(23.8,21,1),(23.8,21,H),(23.8,-21,H),14,4)
    for y in np.arange(-21,21.1,3): boxm(B,'mullw',23.7,23.9,y-.08,y+.08,0,H)
    plate(B,'fwood2',box(9,-9,23.6,9).difference(Point(0,0).buffer(8.9)),D6+.001,2)
    # the promenade behind: two storeys of lit fronts
    for sd in (1,-1):
        for i,x in enumerate(np.arange(-66,-25,5.2)):
            y0=sd*9.5; boxm(B,'front%d'%(i%4),x,x+5.0,*sorted((y0,y0+sd*.4)),0,.45); boxm(B,'front%d'%(i%4),x,x+5.0,*sorted((y0,y0+sd*.4)),3.2,4.0)
            for q in (0,2.42,4.8): boxm(B,'front%d'%(i%4),x+q,x+q+.2,*sorted((y0,y0+sd*.35)),.45,3.2)
            quad(B,'pane',(x,y0+sd*.2,.45),(x+5,y0+sd*.2,.45),(x+5,y0+sd*.2,3.2),(x,y0+sd*.2,3.2)); boxm(B,'shopin',x,x+5,*sorted((y0+sd*3.4,y0+sd*3.5)),0,3.4); boxm(B,'ledshop',x+.3,x+4.7,*sorted((y0+sd*3.3,y0+sd*3.38)),2.85,2.9)
            for zz in (.8,1.3,1.8,2.3):
                boxm(B,'wood',x+.4,x+4.6,*sorted((y0+sd*3.0,y0+sd*3.38)),zz,zz+.03)
                for xx in np.arange(x+.5,x+4.5,.24):
                    if r.random()<.8: boxm(B,['g1','g2','g3','g4','white'][int(r.integers(5))],xx,xx+r.uniform(.08,.2),*sorted((y0+sd*3.05,y0+sd*3.25)),zz+.03,zz+.03+r.uniform(.1,.36))
            boxm(B,'awn%d'%(i%4),x+.1,x+4.9,*sorted((y0-sd*1.0,y0)),3.05,3.12)
        boxm(B,'white',-66,-24,*sorted((sd*8.2,sd*21)),4.0,4.35); poly_rail(B,[(x,sd*8.35) for x in np.arange(-66,-23,1.6)],4.35,1.1,'pane','steel',1.6); boxm(B,'wallup',-66,-24,*sorted((sd*12.4,sd*12.6)),4.35,9); boxm(B,'ledmag2',-66,-24,*sorted((sd*8.18,sd*8.2)),4.08,4.12)
        for x in np.arange(-64,-25,2.6): quad(B,'cabwarm',(x,sd*12.38,4.6),(x+1.9,sd*12.38,4.6),(x+1.9,sd*12.38,7.4),(x,sd*12.38,7.4))
    boxm(B,'white',-66,-24,-13,13,9,9.2); boxm(B,'white',-24.2,-24,-21,21,9,H+1)
    for sd in (1,-1): boxm(B,'white',-24.2,-24,*sorted((sd*12.5,sd*21)),4,H+1)
    for x in np.arange(-64,-25,4): boxm(B,'ledrib',x,x+.18,-8,8,8.96,8.99)
    boxm(B,'shopin',-66.4,-66,-13,13,0,9)
    return B
def mats():
    def pearl():
        m=pbr('pearl','efe9ea',.22,coat=.7); n=noise(m,1.2,2,coords(m)); lk(m,ramp(m,n.outputs[0],S('e4dde4'),S('f5f0ec'),.35,.65),bsdf(m).inputs['Base Color']); bsdf(m).inputs['Coat Roughness'].default_value=.06; return m
    g=lambda n,c,k:(lambda:glow(n,c,k)); p=lambda n,c,r_=.5,mt=0,**k:(lambda:pbr(n,c,r_,mt,**k))
    return dict(pearl=pearl,pearlcol=p('pearlcol','efeae6',.3),inner=p('inner','4a2440',.5),seam=p('seam','a99aa8',.4),tileA=p('tileA','f0dfe9',.16,.25),tileB=p('tileB','d9a9cf',.16,.5),step=p('step','d8b4bf',.4),tread=p('tread','f1e7e2',.25),ledmag=g('ledmag','ff3fc4',9),ledmag2=g('ledmag2','ff5ac8',5),ledrose=g('ledrose','ff6f8e',4),ledwarm=g('ledwarm','ffb060',8),ledpanM=g('ledpanM','e04bff',2.6),ledpanB=g('ledpanB','4d5bff',2.8),ledrib=g('ledrib','ffd6a8',9),ledshop=g('ledshop','ffc890',14),downl=g('downl','ffe0b8',30),steel=p('steel','cfd2d6',.2,1),brass=p('brass','c89a52',.25,1),pane=lambda:glassm('pane',(.93,.96,.97)),white=p('white','efece8',.45),mullw=p('mullw','e9e7e4',.4),ceil=p('ceil','8c8896',.7),
      fpale=lambda:tiles('fpale','d9cdc2','cfc2b7','a89a8e',.3,.14),fpale2=lambda:tiles('fpale2','d9cdc2','cfc2b7','a89a8e',.6,.16),fdark=lambda:tiles('fdark','54474a','4a3e42','2f2729',.15,.14),fwood=lambda:teak('fwood',(.95,.85,.75),0,.3),fwood2=lambda:teak('fwood2',(.8,.7,.62),0,.35),wood=lambda:uvwood('woodp',(.85,.68,.55),.35),shopin=p('shopin','c9a684',.7),wallup=p('wallup','b7a48f',.7),cabwarm=g('cabwarm','ffb870',1.4),
      front0=p('front0','23404a',.35),front1=p('front1','6a3b2a',.35),front2=p('front2','e6ddcf',.35),front3=p('front3','39332f',.35),awn0=p('awn0','e4e0d6',.8),awn1=p('awn1','c0563f',.8),awn2=p('awn2','2b6f78',.8),awn3=p('awn3','d9a441',.8),g1=p('g1','c94f3d',.4),g2=p('g2','2f8f9a',.4),g3=p('g3','e0b24c',.4),g4=p('g4','3d4a6b',.4))
EYE=(-14.6,-2.2,1.66)
if __name__=='__main__':
    w,spp=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]; clear(); world('dusk',1.0); B=build(); print('tris',B.tris()); load(B,'pl',mats=pick(mats())); seaplane(-12.6); r=np.random.default_rng(2)
    for sd in (1,-1):
        for x in (-21,-16.5,-12.5,12.5,16.5,20.5): 
            put('coffee_table_round_01',x,sd*17.4,4.0,0,1); 
            for a in (.6,2.2,3.9): put('modern_arm_chair_01',x+1.25*math.cos(a),sd*17.4+1.25*math.sin(a),4.0,a+math.pi/2,1,mat=[fabric('plum','7b3a63'),fabric('sand','cdb79a'),fabric('lagoon','2b7f8a')][int(r.integers(3))])
        for x in (-22,-13.5,13.5,22): lib('potted_plant_01'); put('potted_plant_01',x,sd*19.6,4.0,r.random()*6,1.5)
        for x in (-21,-17,-13,13,17,21): plant('pachira_aquatica_01',x,sd*19.4,0,None,1.7); put('sofa_03',x+1.7,sd*18.6,0,0 if sd>0 else math.pi,1,mat=fabric('sand','cdb79a')); put('modern_coffee_table_01',x+1.7,sd*17.2,0,0,1)
        for x in np.arange(-22,-8,3.5): lamp(x,sd*16.5,3.3,90,.15); lamp(-x,sd*16.5,3.3,90,.15)
        for x in np.arange(-63,-25,5.2): lamp(x+2.5,sd*11.3,2.9,55,.2,(1,.8,.58))
        spot((-13,sd*8,12),(-6.5,sd*2,5),1500,60,(1,.42,.80),.4,1); spot((-2,sd*13,12),(-1,sd*7.5,7),2000,70,(.75,.42,1),.4,1); spot((-11,sd*8,12.2),(-12,sd*7,0),800,80,(1,.82,.66),.3,1)
        lamp(-3.0,sd*3.4,7.4,300,.25,(1,.24,.75)); lamp(2,sd*3.0,8.6,300,.25,(.75,.25,1))
    lamp(12,0,8,420,.3,(1,.75,.5)); spot((-17,0,12.4),(-13,0,0),900,80,(1,.80,.62),.3,1)
    for x in np.arange(-62,-25,8): area(x,0,8.8,260,2,12)
    pano_cam(EYE,8); shoot(out,w,spp=spp,noise_=.02 if w>2000 else .08,exp=float(os.environ.get('EXP','0')))
