# parts of the open decks, made to be stood beside. x along the ship, y across, z up from the deck
from rk import *
import rk, sys; sys.path.insert(0,W)
from shops import shopfront, bottles, piano, poly_glass, rg
from shapely.geometry import LineString
from shapely.ops import unary_union
from shapely.prepared import prep
pi=math.pi
use(teakd=('tex','dfe6ea',.5,dict(t='teak',s=1.2)),copes=('tex','e9e1d2',.5,dict(t='cream')),pooltl=('tex','ffffff',.18,dict(t='pool')),paver=('tex','e6d6c4',.6,dict(t='paver')),turf=('tex','ffffff',.95,dict(t='turf')),white=('paint','f1f0ec',.42),facade=('paint','e9e6df',.55),bfloor=('paint','8f7a66',.7),bwall=('paint','cfc7ba',.7),bdark=('paint','1b242b',.12),bcurt=('paint','cfc8bc',.9),lit=('glow','ffd2a0',.5,dict(e=1.3)),
 cushw=('paint','f3efe6',.95),cushb=('paint','2f7f96',.95),cushc=('paint','d2694a',.95),cushs=('paint','e2b04a',.95),cushn=('paint','24405f',.95),towelb=('paint','4aa3c9',.98),towelw=('paint','fbfaf7',.98),rope=('paint','d8c7a4',.9),bark=('paint','7d6650',.9),stem=('paint','6a7a3c',.7),palm=('paint','4f7f36',.55),soilp=('paint','2c2219',.95),bulb=('glow','ffcf8a',.5,dict(e=12)),wire=('paint','22252a',.6),teakt=('tex','e2c7aa',.5,dict(t='teak',s=1.2)),basinw=('water','bfeef2',.02),
 seaw=('water','bfeef2',.02),stucco=('paint','efe9dd',.75),canvas=('paint','f6f2e8',.9),canvb=('paint','2c7d98',.9),canvc=('paint','d86a48',.9),canvs=('paint','e6b650',.9),canvg=('paint','5f9a52',.9),plank2=('tex','cfb79c',.5,dict(t='oak')),ice=('paint','bcd9e6',.4),navyb=('paint','1d3a66',.4),mull=('paint','3a4046',.4),seaglass=('glass','b8d0d8',.0),leafd=('paint','47753a',.6),leafl=('paint','7fa046',.6),flower=('paint','e0587a',.7),flowy=('paint','f0b43c',.7))
VLB={'steel','brass','blk','bronze','cushw','cushb','cushc','cushs','cushn','towelb','towelw','rope','bark','stem','palm','potw','potb','wire','canvas','canvb','canvc','canvs','canvg','mull','leafd','leafl','flower','flowy','bottle1','bottle2','bottle3','leafy','navy','terra','teal','sand','red','blue','yellow','pink','grey','wht','dark','book','amber','mir','cream2x','skin','chrome'}
use(amber=('paint','8a4a18',.15),chrome=('metal','dfe3e6',.1))
G=lambda B,m,x0,x1,y0,y1,z0,z1,**k: extr(B,m,x0,x1,y0,y1,z0,z1,**k)
def at(B,b,x,y,z,rot=0):
    c,s=math.cos(rot),math.sin(rot); B.merge(b,lambda V:np.c_[np.asarray(V)[:,0]*c-np.asarray(V)[:,1]*s+x,np.asarray(V)[:,0]*s+np.asarray(V)[:,1]*c+y,np.asarray(V)[:,2]+z])
def balconies(B,x0,n,y,sd,z0,rows,seed=0,pitch=3.0,H=2.85,axis='x',lit=.25,deep=1.5):
    """cabins with balconies looking at the middle: the front line at y, rooms toward sd"""
    r=np.random.default_rng(seed); b=Bag(); L=n*pitch
    for k in range(rows):
        z=z0+k*H; G(b,'facade',0,L,0,deep,z-.30,z,seg=3); 
        quad(b,'bfloor',(0,0,z+.005),(L,0,z+.005),(L,deep,z+.005),(0,deep,z+.005)); quad(b,'pane',(0,.05,z+.08),(L,.05,z+.08),(L,.05,z+1.02),(0,.05,z+1.02)); G(b,'facade',0,L,.02,.09,z+1.03,z+1.09); quad(b,'bwall',(0,deep,z),(L,deep,z),(L,deep,z+H-.3),(0,deep,z+H-.3),n,1)
        for i in range(n+1): G(b,'facade',i*pitch-.03,i*pitch+.03,.1,deep,z,z+H-.3)
        for i in range(n):
            a=i*pitch+.35; w=2.2; on=r.random()<lit; c=r.uniform(.15,.9); quad(b,'lit' if on else 'bdark',(a,deep-.02,z+.05),(a+w,deep-.02,z+.05),(a+w,deep-.02,z+2.15),(a,deep-.02,z+2.15)); q=a if r.random()<.5 else a+w-c; quad(b,'bcurt',(q,deep-.035,z+.05),(q+c,deep-.035,z+.05),(q+c,deep-.035,z+2.15),(q,deep-.035,z+2.15)); G(b,'facade',a+w/2-.03,a+w/2+.03,deep-.06,deep-.02,z,z+2.2)
            if k<4:
                for d in (.55,1.55):
                    if r.random()<.75: s=a+d; G(b,'mull',s-.24,s+.24,.62,1.08,z+.40,z+.44); G(b,'mull',s-.24,s+.24,1.06,1.10,z+.44,z+.88); [G(b,'mull',s+q-.015,s+q+.015,.64,1.06,z,z+.40) for q in (-.23,.23)]
                if r.random()<.18: G(b,['towelb','cushc','cushs','towelw'][int(r.integers(4))],a+.4,a+1.1,.005,.105,z+.55,z+1.11)
    z=z0+rows*H; G(b,'facade',0,L,0,deep,z-.30,z+.5,seg=3)
    F=[lambda V:np.c_[np.asarray(V)[:,0]+x0,y+sd*np.asarray(V)[:,1],np.asarray(V)[:,2]],lambda V:np.c_[y+sd*np.asarray(V)[:,1],np.asarray(V)[:,0]+x0,np.asarray(V)[:,2]]][axis!='x']; mirror(B,b,F,(sd<0)!=(axis!='x'))
def mirror(B,b,f,flip):
    if flip:
        for d in b.m.values(): d['F']=[q[::-1] for q in d['F']]
    B.merge(b,f)
def lounger(B,x,y,z,rot,c='cushw',towel=None,back=.80,frame='teakt',seed=0):
    b=Bag(); prof=[(-.98,.33),(.15,.33),(.80,back)]
    for (a,ha),(e,he) in zip(prof[:-1],prof[1:]):
        L=math.hypot(e-a,he-ha); t=math.atan2(he-ha,e-a); k=Bag(); 
        n=3 if a<0 else 2
        for i in range(n): rbox(k,c,-L/2+i*L/n+.006,-L/2+(i+1)*L/n-.006,-.30,.30,.012,.095,.03,2)
        for i in range(int(L/.09)): G(k,'plank2x',-L/2+i*.09+.01,-L/2+i*.09+.075,-.33,.33,-.012,.008)
        M=rotm(0,-t,0); b.merge(k,lambda V:np.asarray(V)@M.T+[(a+e)/2,0,(ha+he)/2])
    for t in (-.345,.345): tube(b,'steel',[(-1.0,t,.30),(.15,t,.30),(.84,t,back-.02)],.02,6); [tube(b,'steel',[(u,t,.30),(u,t,0)],.018,6) for u in (-.85,.2)]
    rbox(b,c,.52,.76,-.24,.24,back-.02,back+.07,.04,2)
    if towel: tube(b,towel,[(-.75,-.24,.50),(-.75,.24,.50)],.075,12,cap=True)
    if towel and seed%3==0: G(b,towel,-.55,.10,-.31,.31,.427,.437); G(b,towel,-.55,.10,-.335,-.31,.20,.437)
    at(B,b,x,y,z,rot)
use(plank2x=('paint','a9845c',.6)); VLB.add('plank2x')
def parasol(B,x,y,z,c='canvas',r=1.6,h=2.5,n=8,base=True):
    tube(B,'plank2x',[(x,y,z),(x,y,z+h+.35)],.028,8)
    if base: lathe(B,'steel',[(.28,0),(.28,.05),(.05,.09)],x,y,z,16)
    p=lambda R,a,zz:(x+R*math.cos(a),y+R*math.sin(a),z+zz)
    for k in range(n):
        a0,a1=2*pi*k/n,2*pi*(k+1)/n; V=[]; m=5
        for i in range(m+1):
            t=i/m
            for j in range(5): sg=math.sin(j/4*pi); V.append(p(r*t*(1-.05*sg*t),lerp(a0,a1,j/4),h+.35-.62*t**1.25-.07*sg*t))
        F=[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(m) for j in range(4)]; B.add(c,V,[f[::-1] for f in F],None,True); B.add(c,[(v[0],v[1],v[2]-.012) for v in V],F,None,True)
        tube(B,'plank2x',[p(.05,a0,h+.24),p(r*.97,a0,h-.32)],.009,4); A=[p(r*(1-.05*math.sin(j/4*pi)),lerp(a0,a1,j/4),h-.27-.07*math.sin(j/4*pi)) for j in range(5)]; W_=A+[(q[0],q[1],q[2]-.13) for q in A]; B.add(c,W_,[(j,j+5,j+6,j+1) for j in range(4)]+[(j,j+1,j+6,j+5) for j in range(4)],None,True)
def pool(B,P,z=0,depth=1.15,level=-.06,rim=.42,wat='seaw',tile='pooltl',cop='copes',cell=.8,shelf=None):
    """a pool let into the deck"""
    zf=z-depth; fl=P if shelf is None else P.difference(shelf); plate(B,tile,fl,zf,1.2); wall(B,tile,P,zf,z+.02,.8,flip=True)
    if shelf is not None: s=shelf.intersection(P); plate(B,tile,s,z-.32,1.); wall(B,tile,s,zf,z-.32,.8)
    plate(B,wat,P.buffer(.05),z+level,cell); R=P.buffer(rim).difference(P); plate(B,cop,R,z+.045,1); wall(B,cop,P.buffer(rim),z-.02,z+.045,1); wall(B,cop,P,z-.14,z+.045,1,flip=True)
def rail(B,Q,z,h=1.1,cap='teakt',glass='pane',step=1.5):
    q=np.array(Q,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; m=max(2,int(s[-1]/step)+1); k=np.linspace(0,s[-1],m); q=np.c_[np.interp(k,s,q[:,0]),np.interp(k,s,q[:,1])]; B.add(glass,[(*p,z+.08) for p in q]+[(*p,z+h-.09) for p in q],[(i,i+1,m+i+1,m+i) for i in range(m-1)]); [post(B,'steel',p[0],p[1],z,z+h,.02,6) for p in q]
    d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[-d[:,1],d[:,0]]*.055; A=[q-n,q+n,q+n,q-n]; Z=[h,h,h+.035,h+.035]; V=sum([[(*p,z+zz) for p in a] for a,zz in zip(A,Z)],[]); B.add(cap,V,[(e*m+i,e*m+i+1,(e+1)%4*m+i+1,(e+1)%4*m+i) for e in range(4) for i in range(m-1)],[(v[0]+v[1],v[2]) for v in V])
def bulbs(B,a,b,sag=.7,every=.55,r=.042):
    a,b=np.array(a,float),np.array(b,float); n=max(4,int(np.linalg.norm(b-a)/every)); L=[a+(b-a)*t-[0,0,sag*4*t*(1-t)] for t in np.linspace(0,1,n+1)]; tube(B,'wire',L,.007,4); [(sphere(B,'bulb',l-[0,0,.085],r,8),lathe(B,'wire',[(.018,-.05),(.018,0)],*l,6)) for l in L[1:-1]]; return L
def pot(B,x,y,z,p='pachira_aquatica_01',r=.40,h=.58,s=1.,m='potw',v=0):
    lathe(B,m,[(r*.72,0),(r,h*.9),(r,h),(r*.9,h),(r*.88,h*.88)],x,y,z,20); lathe(B,'soilp',[(r*.88,h*.88),(0,h*.9)],x,y,z,16); prop(p,x,y,z+h*.88,rg.random()*6,s,v=v)
def glassw(B,x,y,z,k=None):
    """something to drink"""
    k=int(rg.integers(4)) if k is None else k
    if k==0: lathe(B,'potw',[(.034,0),(.044,.09),(.038,.09),(.03,.01)],x,y,z,10); lathe(B,'amber',[(.037,.075),(0,.076)],x,y,z,8)
    elif k==1: lathe(B,'yellow',[(.028,0),(.036,.15)],x,y,z,10); lathe(B,'cushc',[(.036,.15),(0,.152)],x,y,z,8); tube(B,'potw',[(x,y,z+.12),(x+.03,y,z+.21)],.004,4)
    elif k==2: lathe(B,'teal',[(.028,0),(.036,.14)],x,y,z,10); sphere(B,'flowy',(x+.034,y,z+.145),.02,6)
    else: lathe(B,'potw',[(.03,0),(.006,.012),(.006,.09),(.035,.14),(.03,.2)],x,y,z,10)
def table(B,x,y,z,n=2,r=.36,seed=0,chair='dining_chair_02',top='oak',cs=1.,d=.64,tint=None):
    q=np.random.default_rng(seed+int(x*7+y*13)%97); lathe(B,top,[(r,0),(r,.03),(0,.03)],x,y,z+.72,20); post(B,'blk',x,y,z,z+.72,.03,8); lathe(B,'blk',[(.24,0),(.24,.015),(0,.02)],x,y,z,16); a0=q.uniform(0,6); out=[]
    for i in range(n): a=a0+2*pi*i/n+q.uniform(-.25,.25); prop(chair,x+d*math.cos(a),y+d*math.sin(a),z,a-pi/2+q.uniform(-.3,.3),cs,tint=tint); glassw(B,x+.2*math.cos(a+.4),y+.2*math.sin(a+.4),z+.75); lathe(B,'potw',[(.09,0),(.11,.012),(0,.012)],x+.19*math.cos(a-.35),y+.19*math.sin(a-.35),z+.75,12); out.append((x+d*math.cos(a),y+d*math.sin(a),math.degrees(a)+180))
    return out
def shelfbar(B,x0,x1,y,dr,z,h=2.3,top='marble',front='oak',depth=.62):
    """a counter seen from outside: people stand at y, the back bar is toward dr"""
    Y=lambda d:y+dr*d; G(B,front,x0,x1,Y(0),Y(depth),z,z+1.06,seg=2); G(B,top,x0-.08,x1+.08,Y(-.10),Y(depth+.08),z+1.06,z+1.115); G(B,'ledwarm',x0,x1,Y(-.012),Y(-.004),z+.10,z+.12)
    for q in (1.0,1.42,1.84): G(B,'oak',x0,x1,Y(2.0),Y(2.32),z+q-.03,z+q); bottles(B,x0+.05,x1-.05,Y(2.15),z+q,-dr)
    G(B,'backlit',x0,x1,Y(2.34),Y(2.36),z+.98,z+2.25); G(B,'oakd',x0-.05,x1+.05,Y(2.36),Y(2.44),z,z+h+.1); G(B,front,x0,x1,Y(1.75),Y(2.34),z,z+.94)
    for x in np.arange(x0+.35,x1-.2,.55): glassw(B,x+rg.uniform(-.1,.1),Y(rg.uniform(.1,.5)),z+1.115)
def grass_edge(B,P,z,dens=9,h=.34,seed=1,mats=('leafd','leafl')):
    """low blades and leaves that hide where soil meets stone"""
    r=np.random.default_rng(seed); x0,y0,x1,y1=P.bounds; pp=prep(P); n=int(P.area*dens); V={m:[] for m in mats}; F={m:[] for m in mats}
    for _ in range(int(n*(x1-x0)*(y1-y0)/max(P.area,.1))):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1)
        if not pp.contains(Point(x,y)): continue
        m=mats[int(r.integers(len(mats)))]
        for _k in range(6):
            a=r.uniform(0,6.28); l=h*r.uniform(.6,1.25); w=.022*r.uniform(.8,1.6); d=np.array([math.cos(a),math.sin(a),0]); s=np.array([-d[1],d[0],0]); p=np.array([x,y,z]); q=p+d*l*.35+[0,0,l*.72]; t=p+d*l*.85+[0,0,l*.8]; k=len(V[m]); V[m]+=[p-s*w*.6,p+s*w*.6,q+s*w,q-s*w,t]; F[m]+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    for m in mats:
        if V[m]: B.add(m,V[m],F[m])
def bench(B,x0,x1,y,z,dr,c='cushb',depth=.62):
    Y=lambda d:y+dr*d; G(B,'stucco',x0,x1,Y(0),Y(depth),z,z+.34); n=max(1,int((x1-x0)/.8)); w=(x1-x0)/n; [rbox(B,c,x0+i*w+.008,x0+(i+1)*w-.008,*sorted((Y(-.01),Y(depth-.06))),z+.34,z+.46,.04,2) for i in range(n)]; [rbox(B,c,x0+i*w+.012,x0+(i+1)*w-.012,*sorted((Y(depth-.16),Y(depth))),z+.46,z+.86,.05,2) for i in range(n)]
CLO=['','sky','coral','white','navy','sun','mint','sand','rose','teal']
ALL=['f01','f02','f03','f08','f17','m01','m08','m09','m11','m14']
