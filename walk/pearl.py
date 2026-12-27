# The Pearl and the Royal Promenade, decks 5 and 6. x to the bow, y to port, z up, metres from the floor under The Pearl
from rk import *
R,CZ,C=7.9,5.8,7.4; D6=3.6; CG=6.55; HC=8.25; PORT=13.2; STB=-27; X0,X1=-38,38; pi=math.pi
FONT='/usr/share/fonts'; 
import subprocess
def ft(n): return subprocess.run(['fc-list',':','file'],capture_output=True,text=True).stdout.split(n)[0].split('\n')[-1]+n
F_S,F_M,F_R,F_B=ft('InterDisplay-SemiBold.otf'),ft('InterDisplay-Medium.otf'),ft('Caladea-Regular.ttf'),ft('Caladea-Bold.ttf')
M('floor','tex',t='cream',r=.30); M('ring','tex',t='mosaic',r=.34); M('inlay','metal','b89a72',.32); M('carpet','tex',t='carpet',r=.95,n=.6); M('plank','tex','e8d2bd',t='plank',r=.42); M('marble','tex','fff6ea',t='marble',r=.2)
M('oak','tex','e2c3a0',t='oak',r=.45); M('oakd','tex','8a6248',t='oak',r=.42); M('ash','tex','d9c4ac',t='walnut',r=.5); M('green','paint','23382f',.38); M('navy','paint','1f2b3d',.4)
for n,c,r in (('wht','f0ece6',.45),('mauve','5a4a5c',.6),('cream2','e9dfd0',.55),('fascia','f3efe9',.32),('dark','1b1c20',.42),('char','59616b',.8),('stone','cbbfae',.5),('terra','b4583c',.6),('teal','2a6f74',.45),('sand','d4bd98',.75),('red','a8322d',.5),('blue','3c5f86',.55),('yellow','d8a63e',.55),('pink','d79a96',.6),('grey','8d8f93',.5),('leafy','4e6b3a',.7),('potw','ece7df',.35),('potb','33302f',.45),('book','7a5a44',.7),('soil','2c211a',.95)): M(n,'paint',c,r)
M('pearl','pearl','f3eff0',.16); M('lip','pearl','f5f0ee',.24); M('inner','paint','3a1c33',.6); M('tread','paint','f0dcd4',.30); M('riser','glow','ff5c68',e=1.7); M('seam','paint','8d838f',.5)
M('steel','metal','d3d6da',.22); M('bronze','metal','a8794e',.30); M('brass','metal','cda25e',.28); M('blk','metal','2a2a2e',.35)
M('pane','glass'); M('mir','metal','e8ecef',.05)
for n,c,e in (('ledmag','ff2fc4',15),('ledrose','ff6a78',6),('ledwarm','ffc58c',9),('ledpan','6a14ff',1.5),('ledpan2','d01cff',1.5),('ledpan3','2430ff',1.6),('down','ffe2bd',34),('oval','fff0da',4.2),('lbox','fff3df',3.2),('letter','fff6e8',3.0),('bottle1','ffb35c',2.2),('bottle2','c9e6a8',1.5),('bottle3','ff7a4a',1.6),('sc0','ffb98a',1.5),('sc6','fff0cf',2.6),('sc1','e98f7d',1.3),('sc2','a9708a',1.1),('sc3','5c6a93',1.0),('sc4','2f6f8d',.9),('sc5','174a68',.8),('scr1','4fa8ff',1.6),('scr2','2b6f4e',1.2),('scr3','ff9a4a',1.5),('backlit','ffd9a2',2.4),('edge','ffd8b0',5)): M(n,'glow',c,e=e)
FRONT=[(0,7.0),(1.8,6.85),(3.4,6.3),(4.9,5.2),(5.8,3.9),(5.85,2.6),(5.55,1.2),(4.75,.1),(3.8,-1.0),(0,-1.6)]
C1P=[(0,6.55),(1.6,6.4),(3.0,5.85),(4.3,4.85),(5.0,3.6),(4.85,2.3),(4.65,1.1),(4.25,.05),(3.4,-.8),(0,-1.3)]
BACK=[(0,9.4),(1.8,9.1),(3.0,8.2),(3.5,6.7),(3.45,5.2),(3.2,3.7),(2.9,1.5),(0,-.6)]
from scipy.interpolate import splprep,splev
def polar(P,sm):
    """a closed smooth mouth, as distance from the axis by angle"""
    P=np.array(P,float); Q=np.r_[P,(P*[-1,1])[-2:0:-1]]; Q=np.r_[Q,Q[:1]]; tck,_=splprep(Q.T,s=sm,per=True); x,z=splev(np.linspace(0,1,1200),tck); u=np.arctan2(x/R,(z-CZ)/C); s=np.hypot(x/R,(z-CZ)/C); o=np.argsort(np.abs(u)); return np.abs(u)[o],s[o]
fu,fs=polar(FRONT,.10); cu,cs=polar(C1P,.10); bu,bs=polar(BACK,.10); fold=lambda ph:abs((ph+pi)%(2*pi)-pi)
sF=lambda a:np.interp(a,fu,fs); sC=lambda a:np.interp(a,cu,cs); sB=lambda a:np.interp(a,bu,bs)
def E(t,ph,k=1.): return np.array([k*R*math.sin(t)*math.sin(ph),-k*R*math.cos(t),CZ+k*C*math.sin(t)*math.cos(ph)])
def onfront(ph): return math.asin(min(.985,float(sF(fold(ph)))))
def onback(ph): return pi-math.asin(min(.985,float(sB(fold(ph)))))
def c1(ph):
    s=float(sC(fold(ph))); p=E(onfront(ph),ph); return np.array([R*s*math.sin(ph),p[1]+1.35+.5*max(0,-math.cos(ph)),CZ+C*s*math.cos(ph)])
def tunnel(s,ph,k=0):
    a=c1(ph); b=E(onback(ph),ph)-[0,.45,0]; p=a+(b-a)*s; q=np.array([p[0]/R,p[1]/R,(p[2]-CZ)/C]); d=np.array([math.sin(ph),0,math.cos(ph)]); q=q+d*(.17*math.sin(pi*min(1,s*1.02))**.8); n=np.linalg.norm(q); lim=.895
    if n>lim: q[[0,2]]*=math.sqrt(max(0,lim**2-q[1]**2))/max(1e-6,math.hypot(q[0],q[2]))
    q=q-d*k/R; return np.array([q[0]*R,q[1]*R,CZ+q[2]*C])
Y0,Y1,NS=-3.4,4.2,22
hw=lambda y:float(np.interp(y,[Y0,Y0+.8,Y0+1.8,Y0+3.2,Y0+5,Y1],[4.75,4.35,3.85,3.3,2.8,2.35]))
sz=lambda y:float(np.clip((y-Y0)/(Y1-Y0),0,1))*D6
def grid(B,mat,f,nu,nv,flip=False,smooth=True,uv=1.):
    V=[f(i/nu,j/nv) for i in range(nu+1) for j in range(nv+1)]; Fc=[(i*(nv+1)+j,i*(nv+1)+j+1,(i+1)*(nv+1)+j+1,(i+1)*(nv+1)+j) for i in range(nu) for j in range(nv)]; Fc=[q for q in Fc if max(V[k][2] for k in q)>.004]; B.add(mat,V,[q[::-1] for q in Fc] if flip else Fc,[(i/nu*uv,j/nv*uv) for i in range(nu+1) for j in range(nv+1)],smooth)
def cutz(p): p=np.array(p); p[2]=max(p[2],0.); return p
def pearl(B):
    grid(B,'pearl',lambda a,b:cutz(E(lerp(onfront(2*pi*b),onback(2*pi*b),a),2*pi*b)),52,150,flip=False)
    # panel joints: long diagonals round the shell
    for s in (1,-1):
        for k in range(26):
            run=[]
            for q in np.linspace(-.92,1.25,64):
                a=2*pi*k/26+s*q*.80; p=np.array([R*1.0008*math.cos(q)*math.cos(a),R*1.0008*math.cos(q)*math.sin(a),CZ+C*1.0008*math.sin(q)]); ph=math.atan2(p[0]/R,(p[2]-CZ)/C); r_=math.hypot(p[0]/R,(p[2]-CZ)/C); ok=p[2]>.03 and not (r_<(sF(fold(ph)) if p[1]<0 else sB(fold(ph)))+.004)
                if ok: run.append(p)
                if (not ok or q>1.24) and run:
                    if len(run)>3: tube(B,'seam',run,.0075,4)
                    run=[]
    # the lip: shell edge, a lit recess, then the broad inner roll
    def lip(a,b):
        ph=2*pi*b; p=E(onfront(ph),ph); q=c1(ph); d=np.array([math.sin(ph),0,math.cos(ph)]); K=[p,p+[0,-.10,0]-d*.05,p+[0,-.10,0]-d*.17,p+[0,.10,0]-d*.24,p+[0,.42,0]-d*.10]; i=min(3,int(a*4)); return cutz(K[i]+(K[i+1]-K[i])*(a*4-i))
    grid(B,'lip',lip,16,150,flip=True)
    def roll(a,b):
        ph=2*pi*b; p=E(onfront(ph),ph); q=c1(ph); d=np.array([math.sin(ph),0,math.cos(ph)]); g=p+[0,.42,0]-d*.26; s=math.sin(a*pi); return cutz(g+(q-g)*a-np.array([0,.30,0])*s-d*.10*s)
    grid(B,'lip',roll,14,150,flip=True)
    P=[E(onfront(ph),ph)+[0,.30,0]-np.array([math.sin(ph),0,math.cos(ph)])*.19 for ph in np.linspace(.35*pi,.80*pi,60)]; tube(B,'ledmag',P,.045,6); tube(B,'ledmag',[p*[-1,1,1] for p in P],.045,6)
    B_=[E(onback(ph),ph)+[0,.02,0] for ph in np.linspace(-pi,pi,121)]; B_=[p for p in B_ if p[2]>D6+.9]; tube(B,'steel',B_,.05,8)
    grid(B,'inner',lambda a,b:tunnel(a,2*pi*b),30,120,flip=True)
    def bl(a,b):
        ph=2*pi*b; p=E(onback(ph),ph); q=tunnel(1,ph); d=np.array([math.sin(ph),0,math.cos(ph)]); s=math.sin(a*pi); return cutz(q+(p-q)*a-d*.22*s+[0,.12*s,0])
    grid(B,'lip',bl,10,120,flip=True)
    # kinetic tiles
    T=[]; rows,n=46,56; hp=pi/n; q_=np.linspace(0,1,400); run_=np.mean([np.r_[0,np.cumsum(np.linalg.norm(np.diff([tunnel(x,p,.10) for x in q_],axis=0),axis=1))] for p in (pi*.35,pi*.5,pi*.65,0.)],0); ss=np.interp(np.linspace(.012,.985,rows+1)*run_[-1],run_,q_)
    for i in range(rows):
        s=(ss[i]+ss[i+1])/2; hs=ss[i+1]-ss[i]
        for k in range(n):
            ph=2*pi*(k+.5*(i%2))/n; c=tunnel(s,ph,.10)
            if c[2]<.12 or (abs(c[0])<hw(c[1])+.55 and c[2]<sz(c[1])+.85): continue
            ds=tunnel(min(1,s+hs),ph,.10)-tunnel(max(0,s-hs),ph,.10); dp=tunnel(s,ph+hp,.10)-tunnel(s,ph-hp,.10); a,b=np.linalg.norm(ds)/2,np.linalg.norm(dp)/2; ds/=2*a; nr=np.cross(ds,dp); nr/=np.linalg.norm(nr); dp=-np.cross(nr,ds); T.append((*c,*ds,*dp,b*.86,a*.86,s,ph))
    print('tiles',len(T)); np.save(W+'out/tiles.npy',np.array(T,np.float32))
    for t in T:
        c,u,v=np.array(t[:3]),np.array(t[3:6]),np.array(t[6:9]); B.add('_tile',[c-u*t[10],c+v*t[9],c+u*t[10],c-v*t[9]],[(0,1,2,3)])
    # foot: a lit cove in the floor
    lathe(B,'fascia',[(6.35,0),(6.35,.10),(6.15,.14),(5.2,.14)],0,0,0,96,a0=-pi/2+.86,a1=1.5*pi-.86); lathe(B,'edge',[(6.37,.015),(6.37,.045)],0,0,0,96,a0=-pi/2+.86,a1=1.5*pi-.86)
def stair(B):
    for i in range(NS):
        ya,yb=lerp(Y0,Y1,i/NS),lerp(Y0,Y1,(i+1)/NS); z=D6*(i+1)/NS; w=hw(ya); quad(B,'riser',(w,ya+.02,z-D6/NS),(-w,ya+.02,z-D6/NS),(-w,ya+.02,z-.045),(w,ya+.02,z-.045)) if False else quad(B,'riser',(-w,ya+.02,z-D6/NS),(w,ya+.02,z-D6/NS),(w,ya+.02,z-.045),(-w,ya+.02,z-.045))
        boxm(B,'tread',-w,w,ya-.02,yb+.02,z-.045,z,seg=.42); boxm(B,'ledrose',-w+.05,w-.05,ya-.012,ya-.004,z-.062,z-.047)
    boxm(B,'tread',-3.0,3.0,Y1,8.4,D6-.3,D6-.004,seg=.6)
    # the swept side walls, from the floor of the mouth to the landing
    for sd in (1,-1):
        cl=spline([(5.75,-4.75,.78),(5.40,-4.35,.92),(5.02,-3.55,1.16),(4.42,-2.2,1.66),(3.72,-.4,2.42),(3.18,1.6,3.30),(2.80,3.2,4.02),(2.70,4.4,4.5),(2.74,6.2,4.62)],9); n=len(cl); q=9
        V=[]; d0=0; last=np.array(cl[0])
        for p in cl:
            d0+=float(np.linalg.norm(np.array(p)-last)); last=np.array(p); y=p[1]; z0=max(0,sz(y)-.25); f=math.sqrt(min(1,max(.0009,1-(1-min(1,d0/1.0))**2))); w=.30*f; top=p[2]*(.30+.70*f)      # a rounded nose at the foot
            for a in range(q+1):
                t=pi*a/q; V.append((sd*(p[0]+w*math.cos(t)*1.0),y,top-.16+.16*math.sin(t)))
            V+= [(sd*(p[0]-w),y,z0),(sd*(p[0]+w+.26*f*f),y,max(0,z0-.4))]
        m=q+3; Fc=[]
        for i in range(n-1):
            for a in range(q): Fc.append((i*m+a,i*m+a+1,(i+1)*m+a+1,(i+1)*m+a))
            Fc.append((i*m+q,i*m+q+1,(i+1)*m+q+1,(i+1)*m+q)); Fc.append((i*m+q+2,i*m,(i+1)*m,(i+1)*m+q+2))
        B.add('lip',V,[f[::-1] for f in Fc] if sd>0 else Fc,None,True)
        tube(B,'ledrose',[(sd*(p[0]-.285),p[1],p[2]-.30) for p in cl if p[1]>-3.2 and p[1]<4.2],.014,5)
        tube(B,'steel',[(sd*(hw(y)-.10),y,sz(y)+.95) for y in np.linspace(Y0+.1,Y1+.25,20)],.021,8)
    for x in (-.62,.62):
        Y=np.linspace(Y0+.15,Y1+.25,24); tube(B,'blk',[(x,y,sz(y)+.98) for y in Y],.024,8); [post(B,'blk',x,y,sz(y)-.02,sz(y)+.98,.014,6) for y in Y[1::4]]
def arcstair(B,c,r0,r1,a0,a1,z0,z1,n=22):
    for i in range(n):
        a,b=lerp(a0,a1,i/n),lerp(a0,a1,(i+1)/n); z=lerp(z0,z1,(i+1)/n); arcbox(B,'oak',c,r0,r1,z-.05,z,min(a,b),max(a,b)+.004,1.); 
        P=[(c[0]+r*math.cos(a),c[1]+r*math.sin(a),h) for r,h in ((r0,z-(z1-z0)/n),(r1,z-(z1-z0)/n),(r1,z-.05),(r0,z-.05))]; B.add('edge' if i%1 else 'cream2',P,[(0,1,2,3),(3,2,1,0)]); 
    A=np.linspace(a0,a1,30)
    for r,s in ((r0,-1),(r1,1)):
        V=[];q=lambda t:lerp(z0,z1,t)
        for k,a in enumerate(A):
            t=k/29; x,y=c[0]+r*math.cos(a),c[1]+r*math.sin(a); x2,y2=c[0]+(r+s*.10)*math.cos(a),c[1]+(r+s*.10)*math.sin(a); V+=[(x,y,q(t)-.42),(x,y,q(t)+.16),(x2,y2,q(t)+.16),(x2,y2,q(t)-.42)]
        Fc=[(4*k+j,4*k+(j+1)%4,4*k+4+(j+1)%4,4*k+4+j) for k in range(29) for j in range(4)]; B.add('fascia',V,Fc if (s>0)==(a1>a0) else [f[::-1] for f in Fc])
        V=[]; [V.extend([(c[0]+(r+s*.05)*math.cos(a),c[1]+(r+s*.05)*math.sin(a),q(k/29)+.16),(c[0]+(r+s*.05)*math.cos(a),c[1]+(r+s*.05)*math.sin(a),q(k/29)+1.02)]) for k,a in enumerate(A)]; B.add('pane',V,[(2*k,2*k+2,2*k+3,2*k+1) for k in range(29)]); tube(B,'bronze',[(c[0]+(r+s*.05)*math.cos(a),c[1]+(r+s*.05)*math.sin(a),q(k/29)+1.04) for k,a in enumerate(A)],.026,8)
void=smooth_poly([(0,-15.2),(6.5,-14.2),(11.2,-10.6),(12.7,-5.6),(11.6,-.8),(9.2,2.2),(0,2.2),(-9.2,2.2),(-11.6,-.8),(-12.7,-5.6),(-11.2,-10.6),(-6.5,-14.2)],8).union(Point(0,0).buffer(8.12,quad_segs=40)).difference(box(-3.0,4.0,3.0,9))
VF=rrect(17.5,34,-13.5,-4.6,2.2); VA=rrect(-34,-17.5,-13.5,-4.6,2.2)
def shops_show(*a):
    import shops; shops.show(*a)
def keepwall(B,T):
    """a wall without the side that is the window"""
    for (m,sm),d in T.m.items():
        V=np.concatenate(d['V']); B.add(m,V,[f for f in d['F'] if not all(V[k][1]>PORT-.3 for k in f)],np.concatenate(d['UV']),sm)
def shell(B):
    hull=box(X0,STB,X1,PORT); foot=Point(0,0).buffer(5.05,quad_segs=48); r1=Point(0,0).buffer(10.6,quad_segs=64).difference(Point(0,0).buffer(9.3,quad_segs=64)); r2=Point(0,0).buffer(14.3,quad_segs=72).difference(Point(0,0).buffer(13.0,quad_segs=72)); r2=r2.intersection(box(-30,-15.6,30,1.5)); r1=r1.intersection(box(-30,-30,30,3.4))
    bar=rrect(-21.5,-5.4,-26.9,-17.2,.6); seat=rrect(12.2,24.5,3.6,13.1,.8); esc=box(-3.2,-26,3.2,-17.6); rest=box(X0,STB,X1,PORT).difference(r1).difference(r2).difference(bar).difference(seat).difference(esc)
    plate(B,'floor',rest,0,3); plate(B,'ring',r1,0,2); plate(B,'ring',r2,0,2); plate(B,'plank',bar,0,3); plate(B,'plank',seat,0,3)
    for r in (9.3,10.6): lathe(B,'inlay',[(r-.02,.0015),(r+.02,.0015)],0,0,0,140,a0=-pi-.35,a1=.35)
    for r in (13.0,14.3): lathe(B,'inlay',[(r-.02,.0015),(r+.02,.0015)],0,0,0,140,a0=-pi-.1,a1=.1)
    for P in (bar,seat): 
        for G,_ in rings_of(P): tube(B,'inlay',[(*p,.0) for p in G],.012,4)
    # deck 6
    d6=box(X0,STB+.01,X1,PORT-.01).difference(void).difference(VF).difference(VA); cafe=smooth_poly([(9.4,3.6),(12.5,1.6),(18,1.0),(24,2.0),(26.5,7),(25,12.9),(16,13.0),(9.0,13.0),(8.4,9)],6); dark=box(-30,-1.2,-9.2,PORT).difference(void.buffer(.8)); shopf=box(X0,STB,X1,-21.8)
    fl=d6.difference(cafe).difference(dark); plate(B,'floor',fl,D6,3); plate(B,'carpet',cafe.intersection(d6),D6,2); plate(B,'carpet',dark.intersection(d6),D6,2); plate(B,'cream2',d6,D6-.42,3,up=False)
    for V_ in (void,VF,VA):
        for G,ext in rings_of(V_):
            G=np.array(G); keep=[p for p in G]; seg=[]; 
            wall(B,'fascia',Polygon(G),D6-.42,D6+.06,.8,flip=True)
        P=[p for p in np.array(V_.exterior.coords)]
        runs=[]; cur=[]
        for p in P:
            ok=not(abs(p[0])<3.15 and p[1]>3) and not (V_ is VA and p[0]<-31.4 and p[1]<-8.2) and math.hypot(p[0],p[1])>8.3
            if ok: cur.append(p)
            elif cur: runs.append(cur); cur=[]
        if cur: runs.append(cur)
        if V_ is not VA and len(runs)>1 and np.allclose(P[0],P[-1]): runs=[runs[-1]+runs[0][1:]]+runs[1:-1]
        for Q in runs:
            if len(Q)<3: continue
            q=np.array(Q); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; k=np.linspace(0,s[-1],max(3,int(s[-1]/.55))); q=np.c_[np.interp(k,s,q[:,0]),np.interp(k,s,q[:,1])]; d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nn=np.c_[d[:,1],-d[:,0]]; cc=np.array(V_.centroid.coords[0]); sg=np.sign(((q-cc)*nn).sum()); q=q+nn*sg*.10
            m=len(q); B.add('pane',[(*p,D6+.10) for p in q]+[(*p,D6+1.0) for p in q],[(i,i+1,m+i+1,m+i) for i in range(m-1)]); tube(B,'oakd',[(*p,D6+1.06) for p in q],.035,8); [post(B,'steel',p[0],p[1],D6+.05,D6+1.03,.016,6) for p in q[::4]]
        # light under the edge
        for G,_ in rings_of(V_.buffer(.03,quad_segs=6)): 
            G=np.array(G); n=len(G); B.add('ledwarm',[(*p,D6-.43) for p in G]+[(*(p+(p-np.array(V_.centroid.coords[0]))/np.linalg.norm(p-np.array(V_.centroid.coords[0]))*.05),D6-.43) for p in G],[(i+1,i,n+i,n+i+1) for i in range(n-1)])
    # ceilings
    hole=Point(0,0).buffer(8.75,quad_segs=48); up=void.union(Point(0,0).buffer(9.4)).union(box(-6.2,2,6.2,PORT-.02)); g6=box(X0,STB,X1,PORT).difference(up).difference(VF).difference(VA)
    plate(B,'char',g6.intersection(box(-30,-1.5,-9,14)),CG,3,up=False); plate(B,'char',g6.intersection(box(9,-1.5,28,14)),CG,3,up=False); rest=g6.difference(box(-30,-1.5,-9,14)).difference(box(9,-1.5,28,14)); plate(B,'cream2',rest,CG,3,up=False)
    for V_ in (up,VF,VA):
        for G,_ in rings_of(V_):
            T_=Bag(); wall(T_,'fascia',Polygon(G),CG-.12,HC,1.,flip=True); keepwall(B,T_)
    plate(B,'mauve',up.difference(hole),HC,2,up=False); plate(B,'wht',VF,HC,3,up=False); plate(B,'wht',VA,HC,3,up=False); wall(B,'fascia',hole,HC-.25,HC+4,1.2,flip=True); plate(B,'wht',Point(0,0).buffer(8.76),HC+4,3,up=False); lathe(B,'ledpan',[(8.72,HC+.35),(8.72,HC+.55)],0,0,0,96)
    # white ribs from The Pearl outward with violet light between
    n=22
    for k in range(n):
        a=2*pi*(k+.5)/n; u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); ray=LineString([u*8.8,u*40]).intersection(up); 
        L=ray.length if ray.geom_type=='LineString' else max((g.length for g in ray.geoms),default=0)
        if L<1.2: continue
        p0,p1=u*8.8,u*(8.8+L-.05); w0,w1=.34,.55; z=HC-.42
        Q=[p0-v*w0,p1-v*w1,p1+v*w1,p0+v*w0]; B.add('fascia',[(*q,z) for q in Q],[(3,2,1,0)]); B.add('fascia',[(*Q[0],z),(*Q[1],z),(*Q[1],HC),(*Q[0],HC)],[(0,1,2,3)]); B.add('fascia',[(*Q[2],z),(*Q[3],z),(*Q[3],HC),(*Q[2],HC)],[(0,1,2,3)]); B.add('fascia',[(*Q[0],z),(*Q[0],HC),(*Q[3],HC),(*Q[3],z)],[(0,1,2,3)])
        a2=a+pi/n; m=lambda r,s:(r*math.cos(a2+s),r*math.sin(a2+s),HC-.015); rr=8.8+L*.97; t=pi/n
        if u[1]<.75: B.add(['ledpan2','ledpan','ledpan3','ledpan'][k%4],[m(9.1,-t*.45),m(9.1,t*.45),m(rr,t*.55),m(rr,-t*.55)],[(3,2,1,0)])
        for r in (9.6,11.6,14):
            if r<8.8+L-.4: downlights(B,[(r*u[0],r*u[1])],z,.055)
    # warm oval lights in the dark ceilings, round ones elsewhere
    for x,y,rx,ry in ((13,6.2,1.5,.7),(17.5,8.8,1.9,.8),(21.8,5.2,1.4,.7),(13.8,10.9,1.3,.6),(23.6,10.4,1.1,.6),(-13.5,5.5,1.5,.7),(-18.5,8.6,1.7,.8),(-24.5,5.8,1.5,.7),(-13,11,1.1,.55)):
        P=[(x+rx*math.cos(a),y+ry*math.sin(a)) for a in np.linspace(0,2*pi,36,endpoint=False)]; B.add('oval',[(*p,CG-.05) for p in P][::-1],[tuple(range(36))]); wall(B,'cream2',Polygon(P).buffer(.10),CG-.09,CG,.3); plate(B,'cream2',Polygon(P).buffer(.10).difference(Polygon(P)),CG-.09,2,up=False)
    U=[]                                                                     # under deck 6
    for x in np.arange(-36.5,37,2.4):
        for y in (-25.3,-22.9,-20.5,-18.1,-15.7,-1.6,.9,3.4,6.0,8.6,11.2):
            q=Point(x,y); 
            if d6.buffer(-.5).contains(q) and math.hypot(x,y)>9 and not box(-3.6,-26.5,3.6,-17).contains(q): U.append((x,y))
    downlights(B,U,D6-.42); downlights(B,[(x,y) for x in np.arange(-36,37,2.8) for y in (-25,-22.7,-19.4,-16.9,-2.6) if rest.buffer(-.5).contains(Point(x,y))],CG)
    for V_ in (VF,VA):
        x0,y0,x1,y1=V_.bounds
        for x in np.arange(x0+1.6,x1-1,2.6): boxm(B,'fascia',x-.16,x+.16,y0+.1,y1-.1,HC-.34,HC); quad(B,'oval',(x+.7,y0+1.2,HC-.01),(x+.7,y1-1.2,HC-.01),(x+1.7,y1-1.2,HC-.01),(x+1.7,y0+1.2,HC-.01))
    # port side: windows on the sea over both decks
    for x in np.arange(-28.5,28.6,3.0):
        extr(B,'wht',x-.09,x+.09,PORT-.28,PORT,0,CG); 
    for z in (.02,.55,D6-.42,D6-.02,D6+.42,CG-.12): boxm(B,'wht',-28.5,28.5,PORT-.22,PORT,z,z+.10)
    boxm(B,'cream2',-28.5,28.5,PORT-.14,PORT,0,.55); boxm(B,'cream2',-28.5,28.5,PORT-.14,PORT,D6-.42,D6+.42)
    quad(B,'pane',(28.5,PORT-.06,.6),(-28.5,PORT-.06,.6),(-28.5,PORT-.06,D6-.42),(28.5,PORT-.06,D6-.42)); quad(B,'pane',(28.5,PORT-.06,D6+.42),(-28.5,PORT-.06,D6+.42),(-28.5,PORT-.06,CG),(28.5,PORT-.06,CG))
    for a,b in ((X0,-28.5),(28.5,X1)): boxm(B,'cream2',a,b,PORT-.2,PORT,0,CG,skip='bat')
    boxm(B,'cream2',X0,X1,STB,STB+.15,0,CG,skip='bat',seg=4)
    # behind The Pearl the window goes on up to the high ceiling
    quad(B,'pane',(6.2,PORT-.06,CG),(-6.2,PORT-.06,CG),(-6.2,PORT-.06,HC),(6.2,PORT-.06,HC)); [extr(B,'wht',x-.09,x+.09,PORT-.28,PORT,CG,HC) for x in np.arange(-4.5,4.6,3.0)]; boxm(B,'wht',-6.2,6.2,PORT-.22,PORT,HC-.12,HC)
    # ends: elevator lobbies
    for sx,x in ((1,X1),(-1,X0)):
        extr(B,'ash' if sx>0 else 'oakd',x-sx*.2,x,STB,PORT,0,HC,skip='tb',seg=4)
        for y in (-11.4,-9.2,-7.0):
            for z in (0,D6): extr(B,'bronze',x-sx*.24,x-sx*.2,y-.62,y+.62,z,z+2.25); extr(B,'blk',x-sx*.245,x-sx*.235,y-.006,y+.006,z,z+2.25); extr(B,'dark',x-sx*.27,x-sx*.2,y-.72,y-.62,z,z+2.35); extr(B,'dark',x-sx*.27,x-sx*.2,y+.62,y+.72,z,z+2.35); extr(B,'dark',x-sx*.27,x-sx*.2,y-.72,y+.72,z+2.25,z+2.35)
        extr(B,'dark',x-sx*.26,x-sx*.2,-5.66,-4.34,.54,2.66); shops_show(B,(x-sx*.262,-5.0,.6),1.2,2.0,pi if sx>0 else 0,int(9+sx))
def columns(B):
    for x,y,k in ((12.9,-11.4,0),(-12.9,-11.4,1),(13.4,1.0,2),(-13.4,1.0,1),(5.4,-16.6,0),(-5.4,-16.6,0),(17.2,-15.4,0),(-17.2,-15.4,1),(17.2,-2.9,2),(-17.2,-2.9,1),(34.6,-15.0,0),(-34.6,-15,1),(34.6,-3.2,0),(-34.6,-3.2,1),(24.8,2.2,2),(-24.6,1.4,1)):
        m=('fascia','oakd','bronze')[k]
        for z0,z1 in ((0,D6-.42),(D6,CG)): lathe(B,m,[(.30,0),(.30,z1-z0-.5),(.33,z1-z0-.28),(.46,z1-z0-.08),(.56,z1-z0)] if k==0 else [(.27,0),(.27,z1-z0)],x,y,z0,24); lathe(B,'blk' if k else 'steel',[(.33,0),(.33,.14),(.30,.15)],x,y,z0,24); k and lathe(B,'ledwarm',[(.285,z1-z0-.10),(.285,z1-z0-.06)],x,y,z0,24)
        if k==1: [lathe(B,'blk',[(.275,h),(.275,h+.03)],x,y,0,24) for h in (.9,1.9)]
