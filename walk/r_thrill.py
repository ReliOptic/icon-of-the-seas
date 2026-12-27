# Thrill Island, deck 16, mid-afternoon: the plaza under Category 6, with the surf simulator, the climbing wall and the golf across from it
from deck import *
R=dict(sea=-43.9,ps=600.,atlas=2048,blur=.35,vl=VLB|{'letter','rock','hold1','hold2','hold3'},
 dens={'*':.4,'rubA':.6,'rubB':.6,'rubC':.6,'turf':.6,'pooltl':.9,'copes':1.2,'white':.25,'brown':.35,'sm':.38,'sg':.38,'sb':.38,'sn':.38,'so':.38,'sy':.38,'sl':.38,'wavep':.8,'oak':.4,'marble':.7,'teakd':.6,'pad':.6},
 grid=dict(o=[-32,-22,1.0],d=[2.6,2.6,2.8],n=[25,17,2]),nav=dict(lo=(-33,-9),hi=(33,23),c=.25,layers=[(1.4,-.05)],floors={'rubA','rubB','rubC','turf','teakd'},start=(-13,-1.2),body=.27,k=60.))
use(rubA=('tex','3f93b0',.75,dict(t='rubber')),rubB=('tex','e3c48a',.75,dict(t='rubber')),rubC=('tex','e07a48',.75,dict(t='rubber')),brown=('paint','6b4a36',.55),sm=('paint','c42a78',.22),sg=('paint','3f9e3f',.22),sb=('paint','2a7fc4',.22),sn=('paint','24398c',.22),so=('paint','ea6a24',.22),sy=('paint','f2b61f',.22),sl=('paint','8fc43a',.22),wavep=('tex','6fb6d8',.25,dict(t='rubber')),pad=('paint','1f4f8a',.6),rock=('paint','b98a62',.85),hold1=('paint','e0483a',.5),hold2=('paint','2f8fd0',.5),hold3=('paint','f0b43c',.5),flume=('water','a8dcec',.02),crown=('metal','e2b23c',.25),timer=('film','ffffff',.4,dict(t='mural',e=.01)),flag=('paint','d8412f',.8))
Z0=lambda *p:[(a-68,b,c) for a,b,c in p]
SL=[('sm',1.05,Z0((94,-15,15.2),(84,-17,14.0),(74,-18,12.4),(64,-18,11.0),(58,-15,10.2),(57,-11.5,9.6),(62,-9.9,8.6),(70,-10,7.2),(78,-11.6,5.6),(83,-15,4.2),(79,-19.5,2.8),(70,-20.5,1.5),(63,-20.5,1.15))),
    ('sg',1.05,Z0((94,-11.6,13.0),(85,-10.2,12.0),(79,-10.4,10.6),(74,-13,8.6),(72,-17.6,7.0),(77,-20.6,5.4),(85,-20,4.0),(88,-15.5,2.9),(83,-12.4,1.9),(75,-13.4,1.25),(68,-14.2,1.1))),
    ('sb',.72,Z0((41,-16,16.5),(47,-18,15.2),(52,-16.5,14),(51,-12,12.9),(45,-10.5,11.8),(41,-13.5,10.6),(44,-18.5,9.4),(52,-20,8),(62,-19.5,6.4),(71,-17,5.0),(80,-16.8,3.6),(87,-18.5,2.0),(82,-21.8,1.05),(73,-22.2,.85))),
    ('sn',.72,Z0((41,-11,14.6),(46,-9.6,13.2),(52,-10,11.8),(53,-15,10.4),(48,-19,9.2),(42,-18,8.0),(41,-12.5,6.8),(47,-9.8,5.6),(56,-10.7,4.6),(66,-12.4,3.0),(66.5,-17.0,1.9),(58,-17.6,.85))),
    ('so',.72,Z0((40,-14,10.6),(44,-20,9.2),(52,-21.6,7.6),(60,-20.6,6.0),(62,-15,4.6),(56,-12.2,3.4),(49,-14.5,2.2),(48.6,-19.4,1.2),(56,-21.4,.85))),
    ('sy',.62,Z0((92,-9.6,11.6),(90.4,-9.4,8.4),(88.4,-9.2,4.4),(86,-9.1,1.6),(82,-9.1,.95),(74,-9.1,.8)))]
def slide(B,m,r,P):
    C=np.array(spline(P,7)); tube(B,m,C,r,18); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; at_=lambda s:np.array([np.interp(s,d,C[:,k]) for k in range(3)]); tn=lambda s:np.array([np.interp(s,d,T[:,k]) for k in range(3)])
    for s in np.arange(1.2,d[-1]-.4,2.35):
        p=at_(s); t=tn(s); t/=np.linalg.norm(t); a=np.cross(t,[0,0,1]); a/=np.linalg.norm(a); b=np.cross(a,t); R1=r+.085; V=[];n=18
        for o,rr in ((-.055,r),(-.055,R1),(.055,R1),(.055,r)): V+=[p+t*o+(a*math.cos(q)+b*math.sin(q))*rr for q in np.linspace(0,2*pi,n,endpoint=False)]
        B.add(m,V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)])
    e=C[-1]; t=T[-1]; a=np.cross(t,[0,0,1]); a/=np.linalg.norm(a)                # it opens into a flume that slows you down
    V=[];L=5.2 if abs(t[1])<.6 else 3.4; n=12
    for j in range(7): q=e+t*[1,1,0]*L*j/6; [V.append(q+a*math.cos(w)*r*1.12+np.array([0,0,math.sin(w)*r*(1-.35*j/6)+0*(q[2])])-[0,0,(e[2]-r-.12)*0]) for w in np.linspace(pi,2*pi,n+1)]
    F=[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(6) for i in range(n)]; B.add(m,V,F,None,True); B.add(m,[tuple(np.array(v)-[0,0,.04]) for v in V],[f[::-1] for f in F],None,True); W_=r*.95; z=e[2]-r*.62; B.add('flume',[tuple(e*[1,1,0]+t*[1,1,0]*L*j/6+a*[1,1,0]*s*W_*.80+[0,0,z]) for j in range(7) for s in (-1,1)],[(2*j,2*j+1,2*j+3,2*j+2) for j in range(6)])
    return C,d,at_
def build():
    PROPS.clear(); DL.clear(); B=Bag(); r=np.random.default_rng(5); q5=np.random.default_rng(9)
    # the floor: blue with a sand river through it and orange rims
    D=box(-33,-24.4,33,24.4); golf=smooth_poly([(-30,10),(-20,8.6),(-10,9.6),(-6.5,14),(-9,21),(-20,23),(-30,21.5),(-32,15)]); river=LineString(spline([(-34,-2.0),(-22,1.2),(-10,-1.8),(2,2.6),(12,-.6),(22,2.2),(34,-1)],8)).buffer(1.7); isl=unary_union([Point(a,b).buffer(c) for a,b,c in ((-14,4.6,1.5),(6,-3.9,1.3),(17.6,5.0,1.7),(-26,-4.4,1.4),(27,-4,1.2),(-3,6.2,1.0))]); sand=unary_union([river,isl]); rim=sand.buffer(.32).difference(sand)
    plate(B,'rubB',sand.difference(golf),0,1.3); plate(B,'rubC',rim.difference(golf),0,1.0); plate(B,'rubA',D.difference(golf).difference(sand.buffer(.32)),0,1.8)
    CC=[slide(B,*s) for s in SL]
    # what holds it up: posts with arms reaching for the tubes
    for (m,rr,_),(C,d,at_) in zip(SL,CC):
        for s in np.arange(5,d[-1]-3,9.5):
            p=at_(s)
            if p[2]<2.6 or p[1]>-8.8: continue
            sd=1 if (int(s)%2) else -1; x,y=p[0],p[1]+sd*(rr+.55)
            if y>-8.9 or y<-23.8: y=p[1]-sd*(rr+.55)
            post(B,'brown',x,y,0,p[2]+.5,.17,10); tube(B,'brown',[(x,y,p[2]-rr-.18),(p[0],p[1],p[2]-rr-.18)],.10,8); lathe(B,'brown',[(.34,0),(.34,.05),(.2,.08)],x,y,0,12)
    # the bowl, tilted, its open face to the plaza
    c0=np.array([8,-15.4,9.6]); ax=np.array([-.50,.34,.80]); ax/=np.linalg.norm(ax); u=np.cross(ax,[0,1,0]); u/=np.linalg.norm(u); w=np.cross(ax,u); n=36; prof=[(.9,-2.9),(1.7,-2.4),(2.8,-1.3),(3.7,.2),(4.3,1.9)]; V=[]
    for k in (0,1):
        for rr,h in prof: V+=[c0+ax*(h+(0 if k else -.09))+(rr-(0 if not k else .07))*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*pi,n,endpoint=False)]
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(4) for i in range(n)]; B.add('sl',V[:5*n],F,None,True); B.add('sl',V[5*n:],[f[::-1] for f in F],None,True); tube(B,'brown',[c0+ax*1.9+4.36*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*pi,n,endpoint=False)],.13,8,closed=True)
    for a in (0,1.25,2.5,3.8,5.0): p=c0+ax*1.8+4.3*(math.cos(a)*u+math.sin(a)*w); post(B,'brown',c0[0]+(p[0]-c0[0])*.45,c0[1]+(p[1]-c0[1])*.45,0,p[2],.16,8,x1=p[0],y1=p[1])
    # two towers with stairs
    for x,y,h,w_ in ((28.6,-13.2,13.6,3.0),(-29.2,-13.4,15.2,2.6)):
        for a in (-1,1):
            for b in (-1,1): post(B,'brown',x+a*w_,y+b*w_,0,h+2.8,.24,10)
        for k,zz in enumerate(np.arange(3.2,h+.1,3.2)):
            G(B,'plank2',x-w_-.4,x+w_+.4,y-w_-.4,y+w_+.4,zz-.22,zz,seg=1.6)
            Q=[(x-w_-.35,y-w_-.35),(x+w_+.35,y-w_-.35),(x+w_+.35,y+w_+.35),(x-w_-.35,y+w_+.35),(x-w_-.35,y-w_-.35)]; [tube(B,'brown',[(*p,zz+q) for p in Q],.035,5) for q in (.55,1.1)]
            for (ax_,ay),(bx,by) in zip(Q,Q[1:]): [post(B,'steel',lerp(ax_,bx,t),lerp(ay,by,t),zz,zz+1.1,.012,4) for t in np.linspace(0,1,25)[1:-1]]
        for k in range(int(h/3.2)):
            s=1 if k%2 else -1; yy=y+w_+.55
            for i in range(17): t=i/16; G(B,'plank2',x+s*lerp(-w_,w_,t)-.18,x+s*lerp(-w_,w_,t)+.18,yy,yy+1.3,k*3.2+3.2*t-.07,k*3.2+3.2*t)
            for q in (yy,yy+1.3): tube(B,'brown',[(x-s*w_,q,k*3.2+1.05),(x+s*w_,q,k*3.2+4.25)],.035,6); tube(B,'brown',[(x-s*w_,q,k*3.2-.12),(x+s*w_,q,k*3.2+3.08)],.07,6)
        lathe(B,'canvb',[(w_*1.7,0),(w_*1.75,.10),(w_*1.0,1.0),(.02,1.7)],x,y,h+2.8,24,sy=.95); lathe(B,'canvb',[(.02,1.62),(w_*1.0,.92),(w_*1.7,0)],x,y,h+2.8,24,sy=.95)
    # the sign on its arch
    for x in (-5.2,5.2): post(B,'brown',x,-7.6,0,4.6,.16,12)
    G(B,'navyb',-5.6,5.6,-7.72,-7.50,3.4,4.8); text(B,'letter','Category 6',(0,-7.48,4.10),.92,pi/2,F_B,.06); [G(B,['so','sy','sl','sb','sm'][i%5],-5.6+i*.56,-5.6+(i+1)*.56,-7.74,-7.48,3.28,3.40) for i in range(20)]
    # fence of coloured slats along the slides
    for x in np.arange(-31,31.2,.27):
        if abs(x)<4.9: continue
        h=q5.uniform(.95,1.55); G(B,['sm','so','sy','sb','sn','sg'][int(q5.integers(6))],x,x+.17,-7.65,-7.60,.06,h)
    for z in (.35,.85): [tube(B,'steel',[(a,-7.68,z),(b,-7.68,z)],.022,6) for a,b in ((-31,-4.9),(4.9,31))]
    # the surf simulator
    x0,x1=8.0,24.0; yb=20.6; yf=9.6; pr=[(yf,.55),(yf+2.2,.50),(yf+4.2,.62),(yf+6.2,1.10),(yf+8.0,1.95),(yf+9.6,2.95),(yf+11,3.55)]; pr=spline([(0,a,b) for a,b in pr],5)
    for a,b in ((x0+.9,(x0+x1)/2-.35),((x0+x1)/2+.35,x1-.9)):
        ny=len(pr); nx=8; V=[(lerp(a,b,i/nx),p[1],p[2]) for p in pr for i in range(nx+1)]; F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny-1) for i in range(nx)]; B.add('wavep',V,F,[(v[0],v[1]*1.05) for v in V],True); B.add('flume',[(v[0],v[1],v[2]+.09+.035*math.sin(v[0]*2.1+v[1]*1.3)) for v in V],F,[(v[0],v[1]) for v in V],True)
    for a,b in ((x0,x0+.9),((x0+x1)/2-.35,(x0+x1)/2+.35),(x1-.9,x1)):
        V=[]; [V.extend([(a,p[1],0),(a,p[1],p[2]+.62),(b,p[1],p[2]+.62),(b,p[1],0)]) for p in pr]; k=len(pr); B.add('pad',V,[f for j in range(k-1) for f in ((4*j,4*j+1,4*j+5,4*j+4),(4*j+1,4*j+2,4*j+6,4*j+5),(4*j+2,4*j+3,4*j+7,4*j+6))]+[(0,3,2,1),(4*k-4,4*k-3,4*k-2,4*k-1)])
    G(B,'pad',x0,x1,yf-.55,yf,0,.62,seg=2); G(B,'white',x0,x1,yb+.02,yb+.5,0,4.6,seg=2); text(B,'letter','FlowRider',((x0+x1)/2,yb-.02,4.12),.62,-pi/2,F_S,.05); [B.add('sy',[(x0+1.6+i*.9,yf-.56,.14),(x0+2.0+i*.9,yf-.56,.31),(x0+1.6+i*.9,yf-.56,.48),(x0+1.78+i*.9,yf-.56,.31)],[(0,1,2,3)]) for i in range(15)]
    for i,x in enumerate(np.linspace(x0+.4,x0-1.8,6)): k=Bag(); lathe(k,['so','sb','sy','sg','sm','sn'][i],[(.0,0),(.20,.12),(.26,.45),(.24,.85),(.0,1.12)],0,0,0,20,sy=.10); at(B,k,x-1.4,yf+.6,.03,pi/2+.1*i); 
    G(B,'plank2',x0-3.5,x0-.9,yf+.75,yf+.85,.35,.42)
    # Adrenaline Peak: faces of rock, holds, ropes
    P_=np.random.default_rng(31); cx,cy=1.2,17.4; ring=[(cx+2.7*math.cos(a)*(1+.10*P_.normal()),cy+2.4*math.sin(a)*(1+.10*P_.normal())) for a in np.linspace(0,2*pi,12,endpoint=False)]; lev=[(0,1.0),(2.0,1.05),(4.2,.95),(6.4,1.02),(8.4,.80),(9.6,.45)]; V=[]
    for z,s in lev: V+=[(cx+(x-cx)*s*(1+.07*P_.normal()),cy+(y-cy)*s*(1+.07*P_.normal()),z+P_.normal()*.16*(z>0)) for x,y in ring]
    T=[]; [T.extend([(j*12+i,j*12+(i+1)%12,(j+1)*12+i),(j*12+(i+1)%12,(j+1)*12+(i+1)%12,(j+1)*12+i)]) for j in range(5) for i in range(12)]; T.append(tuple(range(60,72))); 
    for f in T:                                                          # each face broken again, to have grain
        if len(f)>3: B.add('rock',[V[i] for i in f],[tuple(range(len(f)))]); continue
        a,b,c=[np.array(V[i],float) for i in f]; nn=np.cross(b-a,c-a); nn/=np.linalg.norm(nn); S_=5; pts={}
        for i in range(S_+1):
            for j in range(S_+1-i): e=i in(0,) or j in (0,) or i+j==S_; pts[(i,j)]=a+(b-a)*i/S_+(c-a)*j/S_+nn*(0 if e else P_.normal(0,.045))
        id_={k:n for n,k in enumerate(pts)}; B.add('rock',list(pts.values()),[(id_[(i,j)],id_[(i+1,j)],id_[(i,j+1)]) for i in range(S_) for j in range(S_-i)]+[(id_[(i+1,j)],id_[(i+1,j+1)],id_[(i,j+1)]) for i in range(S_-1) for j in range(S_-1-i)])
        if nn[2]>-.5:
            for _ in range(5):
                q=P_.dirichlet((1,1,1)); p=a*q[0]+b*q[1]+c*q[2]
                if p[2]>.4: sphere(B,['hold1','hold2','hold3'][int(abs(math.atan2(p[1]-cy,p[0]-cx))*3)%3],p+nn*.03,P_.uniform(.05,.10),8,.8)
    for a in (-2.2,-1.5,-.8): p=(cx+2.3*math.cos(a),cy+2.0*math.sin(a),9.3); tube(B,'hold1',[(cx+3.2*math.cos(a),cy+3.0*math.sin(a),.2),p],.012,5); tube(B,'hold1',[(cx+3.35*math.cos(a+.05),cy+3.15*math.sin(a+.05),1.1),p],.012,5)
    lathe(B,'pad',[(4.6,0),(4.6,.10),(3.0,.10)],cx,cy,0,40,sy=.95); text(B,'letter','Adrenaline Peak',(cx,cy-4.35,.32),.34,-pi/2,F_S,.05); G(B,'navyb',cx-1.9,cx+1.9,cy-4.33,cy-4.24,.08,.55)
    # Lost Dunes: a green with a curb, holes, flags, things to putt round
    g=golf; ny=0; plate(B,'turf',g,.06,1.1); wall(B,'stucco',g.buffer(.12),0,.14,.5); plate(B,'stucco',g.buffer(.12).difference(g),.14,.5); wall(B,'stucco',g,.06,.14,.5,flip=True)
    for i,(x,y) in enumerate(((-26.5,17.6),(-18.4,12.0),(-11.2,18.6),(-21,20.6),(-28.4,12.6))): lathe(B,'mull',[(.075,.063),(0,.062)][::1],x,y,0,16); post(B,'potw',x,y,.05,1.85,.012,6); fx=.44; B.add('flag',[(x,y,1.84),(x+fx,y+.05,1.70),(x,y,1.56)],[(0,1,2),(2,1,0)]); lathe(B,'potw',[(.0,0),(.022,.02),(0,.043)],x+1.1,y-.5,.062,8)
    for x,y,s in ((-23.4,15.2,1.0),(-14.6,15.6,.8),(-30.2,18.4,.7)): V=[]; n=10; q=P_.uniform(.75,1.2,n); [V.append((x+s*rr*q[i]*math.cos(2*pi*i/n),y+s*rr*q[i]*math.sin(2*pi*i/n),.05+s*h)) for h,rr in ((0,1),(.45,.92),(.8,.55),(.92,.1)) for i in range(n)]; B.add('rock',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)])
    for x,y,s in ((-16.4,21.4,41),(-31.2,15.2,42),(-8.0,12.6,43),(28.4,7.4,44),(27.6,17.6,45),(-3.6,20.8,46)): palm(B,x,y,.05,4.4+.4*(s%3),13,s,.6,2.2)
    text(B,'letter','Lost Dunes',(-15.0,8.62,.62),.40,-pi/2,F_S,.05); G(B,'oakd',-16.6,-13.4,8.64,8.74,.30,.94); [post(B,'oakd',x,8.70,0,.94,.05,8) for x in (-16.4,-13.6)]
    # a snack window, stools, loungers, sunshades
    shelfbar(B,-32.4,-26.6,5.2,1,0,2.6,front='rubC2') if 0 else None
    for x,y in ((-25.6,5.2),(-20.6,4.6),(21.6,4.8),(26.6,3.4),(13.2,5.6)): parasol(B,x,y,0,['canvs','canvc','canvb'][int(abs(x))%3],1.75,2.6); [lounger(B,x+q,y+.1,0,-pi/2+.04*q,['cushw','cushb'][int(q)%2],['cushc','cushs','towelb'][i%3],.74,seed=i) for i,q in enumerate((-1.1,0.0,1.1))]
    for x,y in ((-9.0,3.8),(-6.6,4.6),(2.6,5.8),(9.6,4.2)): table(B,x,y,0,2,seed=7)
    for i in range(9): x=-3.0+.5*(i%3)+rg.uniform(-.05,.05); lathe(B,['so','sy','sb'][i%3],[(.36,0),(.50,.12),(.36,.25),(.22,.12),(.36,0)],-19.4+1.05*(i//3)*0,-6.2,.25*(i%9),24) if i<7 else None
    for i in range(6): lathe(B,['sb','sm','sy'][i%3],[(.36,0),(.50,.12),(.36,.25),(.22,.12),(.36,0)],-18.0,-6.3,.25*i,24)
    # Crown's Edge: over the side, beams, ropes and a crown
    rail(B,[(33,24.0),(-33,24.0)][::-1][::-1],0,1.2); rail(B,[(33,-24),(33,24)],0,1.2); rail(B,[(-33,24),(-33,-24)],0,1.2); rail(B,[(-33,-24),(33,-24)],0,1.2)
    CE=np.array(spline([(-1.5,24.2,3.6),(-6,26.6,4.4),(-13,27.8,4.8),(-20,26.8,4.4),(-25,24.2,3.6)],7)); [tube(B,'white',CE+[0,0,h],q,8) for h,q in ((2.3,.07),(0,.09))]
    for i,p in enumerate(CE): 
        if i%2==0: post(B,'white',p[0],p[1],p[2],p[2]+2.3,.03,6); G(B,'plank2',p[0]-.35,p[0]+.35,p[1]-.22,p[1]+.22,p[2]+.02,p[2]+.08)
        if i%5==0: tube(B,'white',[(p[0],23.9,p[2]-1.6),tuple(p)],.09,8); post(B,'white',p[0],23.7,0,p[2]-1.6,.10,8)
    k=Bag(); n=60; V=[]
    for i in range(n+1): t=i/n; h=1.9+1.0*abs(math.sin(t*pi*5))**.6; V+=[(3.0*(t*2-1),0,.9),(3.0*(t*2-1)*1.12,0,h)]
    k.add('crown',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]+[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]); [sphere(k,'crown',(3.36*(2*(j+.5)/5-1),0,3.05),.16,14) for j in range(5)]; at(B,k,-13,28.2,4.6,0)
    # behind: the funnels' screen and the sports court's net wall
    G(B,'white',33.2,37,-24,24,0,9.6,seg=3); [G(B,['sn','sb','sy','so','sm'][i%5],33.0,33.2,-24+i*3.0,-21+i*3.0,.0,5.0+1.8*math.sin(i*1.1)+1.2,seg=2.4) for i in range(16)]
    for x,y in ((30.8,20.4),(30.6,-5.0),(-31,-5.0),(-31.2,6.8)): pot(B,x,y,0,'pachira_aquatica_01',.42,.62,1.1,v=int(abs(y))%4)
    return B
def lights():
    world('day',2.2,az=130); sun(43,128,6.6,(1,.92,.78),.6); seaplane(R['sea'],(.012,.07,.11))
def who():
    L=[['m14','idle',-6.4,-6.6,0,70,'sun'],['f08','talk',-2.2,-6.2,0,20,'coral'],['m01','listen',-1.2,-5.8,0,200,'sky'],['f01','text',.0,-6.5,0,90,'white'],['m09','idle',1.6,-6.7,0,100,'navy'],['f17','talk2',2.7,-6.3,0,160,'mint'],['f02','idle',12.4,7.9,0,90,'rose'],['m08','talk',14.2,8.2,0,60,'white'],['f03','listen',15.0,8.5,0,190,'teal'],['m11','idle',19.4,8.0,0,95,'sand'],['m01','text',4.6,11.6,0,110,''],['f08','idle',-.4,12.0,0,80,'sun'],['m14','drink',-22.6,6.4,0,-90,'white'],['f01','talk',-17.6,17.0,.06,150,'coral'],['m09','idle',-19.0,17.6,.06,-20,'sky'],['f17','idle',-12.4,12.4,.06,190,'white'],['m08','listen',8.2,-3.2,0,170,'navy'],['f02','talk',7.0,-3.0,0,-10,'mint'],['f03','drink',24.6,-1.4,0,150,'sun'],['m11','text',-28,1.6,0,20,'teal']]
    return L
