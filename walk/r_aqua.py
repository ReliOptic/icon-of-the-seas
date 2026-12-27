# AquaDome on an evening of the show: the pool and its terraces under the glass, 55 feet of water falling behind the stage
from rk import *
import rk, types
_s=open(HERE+'/../ship/src/aqua.py').read()                                     # the benches stand at the back of each step, so that feet have a floor
for a_,b_ in (("arcbox(B,'bench',C,R+.02,R+.50,","arcbox(B,'bench',C,R+.66,R+1.12,"),("arcbox(B,'slat',C,R-.03+s*.112,R-.03+s*.112+.092,","arcbox(B,'slat',C,R+.62+s*.105,R+.62+s*.105+.088,"),("arcbox(B,'slat',C,R+.53+s*.012,R+.56+s*.012,","arcbox(B,'slat',C,R+1.16+s*.012,R+1.19+s*.012,"),("(C[0]+(R+.57)*p[0],C[1]+(R+.57)*p[1],z),(C[0]+(R+.6)*p[0],C[1]+(R+.6)*p[1],z+.86)","(C[0]+(R+1.19)*p[0],C[1]+(R+1.19)*p[1],z),(C[0]+(R+1.23)*p[0],C[1]+(R+1.23)*p[1],z+.86)"),("arcbox(B,'ledteal',C,R+.005,R+.018,z+.03,z+.055,b0,b1,skip='bte')","arcbox(B,'ledteal',C,R+.65,R+.659,z+.03,z+.055,b0,b1,skip='bte')")): assert a_ in _s,a_; _s=_s.replace(a_,b_)
aqua=types.ModuleType('aqua'); exec(_s.split("if __name__=='__main__'")[0],aqua.__dict__)
pi=math.pi; C0=(4.5,0); DC=1.0; TOP=.42*6
use(pane=('glass','d8e4ee',.0),white=('paint','ecebe8',.35),shade=('paint','f2f1ee',.55),roofpan=('paint','66707f',.55),panelwall=('paint','2a3038',.6),ledwhite=('glow','ffffff',.5,dict(e=7)),ledwarm=('glow','ffb060',.5,dict(e=7)),ledwarm2=('glow','ffb060',.5,dict(e=5)),ledteal=('glow','2fd0ff',.5,dict(e=5)),ledteal2=('glow','35d6ff',.5,dict(e=4)),ledblue=('glow','3a50ff',.5,dict(e=10)),shell=('paint','d8d8d8',.5),truss=('metal','4a4d52',.4),black=('paint','101114',.4),
 lensb=('glow','6a86ff',.5,dict(e=14)),lensp=('glow','c86aff',.5,dict(e=14)),lensw=('glow','fff0d8',.5,dict(e=14)),skyl=('glow','5a78a8',.5,dict(e=.7)),floor=('tex','4a5a63',.20,dict(t='cream')),deckw=('tex','a08c80',.45,dict(t='teak')),riser=('paint','1d2a33',.4),bench=('paint','241d1a',.5),slat=('tex','b08a6e',.42,dict(t='oak')),dark=('paint','191b1e',.4),poolside=('tex','5a8a9a',.15,dict(t='pool')),rimtop=('tex','c8d8d8',.18,dict(t='pool')),mosaic=('tex','5a9aa8',.15,dict(t='pool')),stagewater=('water','7fb8c8',.02),
 mural=('film','ffffff',.3,dict(t='mural',e=1.3)),screen=('film','ffffff',.3,dict(t='mural',e=2.2)),wood=('tex','e8c4a0',.35,dict(t='oak')),steel=('metal','c9ccd0',.22),plantbox=('tex','a88868',.5,dict(t='oak')),ribwall=('tex','9c7455',.4,dict(t='oak')),ribs=('tex','b88c66',.4,dict(t='oak')),barfront=('tex','8a5c42',.3,dict(t='oak')),bartop=('tex','ffffff',.12,dict(t='marble')),bot1=('paint','2f6b3a',.08),bot2=('paint','a8641e',.08),bot3=('paint','b8c6ca',.08),bot4=('paint','6a1f2a',.08),
 fall=('fall','cfe6f0',.05),basin=('tex','3a6a78',.2,dict(t='pool')),basinw=('water','6fb0c4',.02),podsh=('paint','efece6',.45),podin=('paint','2b6f7c',.9),cush=('paint','c86a4c',.95),cush2=('paint','e0b45a',.95),letter=('glow','fff0dc',.5,dict(e=5)),backlit=('glow','ffb870',.5,dict(e=1.5)),brass=('metal','c79a56',.25),potw=('paint','f3f0ea',.3),amber=('paint','7a3f16',.2),soil=('paint','2a2018',.95),rock=('paint','3a4a55',.5),chrome=('metal','dfe3e6',.08),wht=('paint','efece6',.5))
R=dict(sea=-41.,ps=1200.,atlas=1536,blur=.35,vl={'truss','dark','black','bot1','bot2','bot3','bot4','steel','brass','podsh','podin','cush','cush2','potw','amber','chrome','soil','wht'},
 dens={'*':.45,'floor':.8,'deckw':.7,'riser':.35,'bench':.3,'slat':.45,'panelwall':.3,'white':.35,'shade':.35,'roofpan':.3,'poolside':1.2,'rimtop':1.6,'mosaic':1.,'wood':.6,'ribs':.5,'barfront':1.,'bartop':1.,'plantbox':.5,'ribwall':.5,'shell':.3,'rock':.6,'basin':.6},
 grid=dict(o=[-18,-20,1.0],d=[2.,2.,2.5],n=[20,21,3]),nav=dict(lo=(-21,-22),hi=(23,22),c=.25,layers=[(2.2,-.1),(5.0,2.3)],floors={'floor','deckw'},start=(-6.8,0),body=.22,k=60.,steps=1))
def seats():
    """where people sit on the terraces: azimuth, ring"""
    r=np.random.default_rng(12); L=[]; ais=[66,102,138,180,222,258,294]
    for t in range(0,7):
        for a in np.arange(64,296,1.0):
            if min(abs(a-q) for q in ais)<5.5+(7-t)*.35 or t==3 and 146<a<214: continue
            if r.random()<[.15,.2,.17,.15,.12,.09,.06][t] and all(abs(a-b)>4.4 or t!=u for b,u in L): L.append((a,t))
    return L
def build():
    PROPS.clear(); DL.clear(); B=aqua.build(); r=np.random.default_rng(5)
    for k in [k for k in B.m if k[0] in ('stagewater',)]: B.m.pop(k)
    el=lambda k,z,n=72: [(C0[0]+6.4*k*math.cos(a)*(1.0 if math.cos(a)<0 else .62),8.2*k*math.sin(a),z) for a in np.linspace(0,2*pi,n,endpoint=False)]
    def disc(m,k,z,c):
        """a pool sheet cut in rings, so that light and waves have corners to live on"""
        ks=np.linspace(0.02,k,7); V=sum([el(q,z) for q in ks],[]); n=72; B.add(m,V,[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(6) for i in range(n)],[(p[0],p[1]) for p in V],True)
    disc('stagewater',.995,.50,0); disc('mosaic',1.0,.08,0)
    # the falling water: a curved sheet from a steel lip under the roof into a basin behind the stage
    n=40; ys=np.linspace(-3.3,3.3,n+1); xf=lambda y:18.0-.05*y*y; zt=12.2; zb=2.95
    for dx,s in ((0,0),(.22,.37)): V=[(xf(y)+dx-.0*z,y,z) for z in np.linspace(zb,zt,9) for y in ys]; B.add('fall',V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(8) for i in range(n)],[(y+s*3,z+s*5) for z in np.linspace(zb,zt,9) for y in ys],True)
    lip=[(xf(y),y) for y in np.linspace(-3.45,3.45,25)]; wall(B,'chrome',Polygon(lip+[(x+.55,y) for x,y in lip[::-1]]),zt-.05,zt+.42,.5); plate(B,'chrome',Polygon(lip+[(x+.55,y) for x,y in lip[::-1]]),zt+.42,1); [tube(B,'truss',[(18.0,y,zt+.4),(16.6,y*.8,14.0)],.05,6) for y in (-3,-1,1,3)]
    bs=Polygon([(xf(y)-1.0,y*1.12) for y in np.linspace(-3.7,3.7,21)]+[(19.3,4.1),(19.3,-4.1)]); wall(B,'basin',bs,2.86,3.24,.5); plate(B,'basin',bs.buffer(-.12),3.0,.6); wall(B,'basin',bs.buffer(-.12),3.0,3.24,.5,flip=True); plate(B,'rimtop',bs.difference(bs.buffer(-.12)),3.24,.5); plate(B,'basinw',bs.buffer(-.10),3.14,.5)
    V=[];m=22                                                                       # the dark wall it falls in front of
    for i in range(m+1): y=-4.4+8.8*i/m; V+=[(18.95-.05*y*y,y,2.86),(18.95-.05*y*y,y,9.3)]
    B.add('rock',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(m)],[(v[1],v[2]) for v in V],True)
    # names of places
    text(B,'letter','Rye & Bean',(-13.28,0,TOP+4.35),.52,0,F_R,.05); extr(B,'backlit',-13.60,-13.585,-5.4,5.4,TOP+1.35,TOP+2.85)
    # overlook pods on the decks beside the stage
    for sd in (1,-1):
        for k,(x,y,q) in enumerate(((11.6,12.0,.5),(14.4,12.5,.35),(17.0,11.4,.15))): pod(B,x,sd*y,2.52,(math.atan2(sd*y,x-1.0)),k)
    for sd in (1,-1):
        for k in range(4):
            for j in range(3): prop(['fern_02','calathea_orbifolia_01'][(k+j)%2],10.45+k*2.0+j*.42,sd*11.25,3.3,r.random()*6,1.7,int(r.integers(3)))
        for q in np.linspace(0,1,9):
            for j in range(2): prop(['calathea_orbifolia_01','fern_02'][int(q*8+j)%2],9.42+q*8.5+j*.42,sd*(13.55+q*1.2),3.0,r.random()*6,[1.4,1.6][j],int(r.integers(3)))
        prop('pachira_aquatica_01',17.2,sd*8.0,2.86,sd,1.7); lathe(B,'potw',[(.24,0),(.32,.35),(.30,.5),(.26,.5),(.26,.44),(0,.44)],17.2,sd*8.0,2.86,20)
    # the open row: armchairs in twos, glasses on low tables
    for i,a in enumerate((152,158,167,173,187,193,202,208)): q=math.radians(a); Rr=10.4+3*1.28+.62; prop('modern_arm_chair_01',4.5+Rr*math.cos(q),Rr*math.sin(q),1.26,q+pi/2+pi+r.normal(0,.1),.95,tint=['terra','teal','sand'][i%3])
    for a in (155,170,190,205):
        q=math.radians(a); Rr=10.4+3*1.28+.55; x,y=4.5+Rr*math.cos(q),Rr*math.sin(q); lathe(B,'brass',[(.16,0),(.16,.01),(.015,.02),(.015,.47),(.19,.48),(.19,.50),(0,.50)],x,y,1.26,20)
        for d in (-.07,.08): lathe(B,'amber',[(.028,0),(.034,.10)],x+d,y+d*.6,1.76,10)
    # stools and people's things at the bar
    for y in np.arange(-5.2,5.4,1.15): prop('bar_chair_round_01',-11.2+r.uniform(-.06,.06),y,TOP,r.random()*6,1.0)
    for y in np.arange(-5.3,5.4,.62):
        k=int(r.integers(4)); x=-11.95+r.uniform(-.2,.2)
        if k==0: lathe(B,'potw',[(.034,0),(.044,.085),(.038,.085),(.03,.01)],x,y,TOP+1.11,12); lathe(B,'amber',[(.036,.07),(.001,.071)],x,y,TOP+1.11,10)
        elif k==1: lathe(B,'amber',[(.030,0),(.036,.11)],x,y,TOP+1.11,10)
        elif k==2: lathe(B,'potw',[(.055,0),(.09,.012)],x,y,TOP+1.11,14)
    extr(B,'chrome',-12.35,-11.95,-3.6,-2.7,TOP+1.11,TOP+1.62); extr(B,'black',-12.36,-11.94,-3.55,-2.75,TOP+1.20,TOP+1.30)
    for y in (-4,-2,0,2,4): tube(B,'black',[(-12.0,y,TOP+5.0),(-12.0,y,TOP+2.55)],.008,5); lathe(B,'brass',[(.03,.30),(.10,.24),(.17,.08),(.18,0)],-12.0,y,TOP+2.3,18); lathe(B,'ledwarm2',[(.165,.012),(.001,.012)],-12.0,y,TOP+2.3,14)
    return B
def pod(B,x,y,z,az,k):
    """a round shell to lie in, open to the sea"""
    b=Bag(); n=26; m=10; V=[];
    for i in range(n+1):
        a=-2.3+4.6*i/n
        for j in range(m+1): t=j/m; e=-.55+t*1.75; h=max(0,math.cos(a*.60)); e=min(e,-.55+1.75*t*(.35+.65*h)); V.append((-1.05*math.cos(a)*math.cos(e),1.05*math.sin(a)*math.cos(e),.95+.95*math.sin(e)))
    F=[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)]; b.add('podsh',V,F,None,True); Vi=[(v[0]*.94,v[1]*.94,.95+(v[2]-.95)*.94) for v in V]; b.add('podin',Vi,[f[::-1] for f in F],None,True)
    lathe(b,'podin',[(1.0,.30),(1.0,.46),(.94,.52),(0,.53)],0,0,0,32); lathe(b,'podsh',[(.62,0),(.70,.05),(1.02,.30)],0,0,0,32); cushion(b,'cush' if k%2 else 'cush2',-.52,.25,.80,.24,.22,.09,(0,-1.0,.3),k); cushion(b,'cush2' if k%2 else 'cush',-.55,-.30,.80,.24,.22,.09,(0,-1.0,-.3),k+5)
    c,s=math.cos(az),math.sin(az); B.merge(b,lambda V:np.c_[V[:,0]*c-V[:,1]*s+x,V[:,0]*s+V[:,1]*c+y,V[:,2]+z])
def lights():
    world('dusk',1.6)
    for k in range(10): a=2*pi*k/10; spot((1+13*math.cos(a),13*math.sin(a),10.4),(1+5*math.cos(a+.4),5*math.sin(a+.4),15),900,95,[(.12,.22,1),(.30,.16,1),(.08,.42,1)][k%3],.3,1)
    for sd in (1,-1): spot((12.0,sd*7.6,3.2),(14.2,sd*6.4,9),900,60,(.28,.12,1),.2,1); lamp(18,sd*9,5.0,260,.4); area(12.5,sd*12.2,7.5,320,3,1.2,(0,0,0)); spot((16.4,sd*2.6,3.4),(18.2,sd*1.2,11),700,50,(.55,.80,1),.2,.8)
    for a in np.linspace(0,2*pi,12,endpoint=False): lamp(4.5+5.2*math.cos(a)*(1 if math.cos(a)<0 else .62),6.8*math.sin(a),.34,22,.05,(.25,.80,1))
    spot((1,0,14.6),(4.5,0,0),3400,46,(.55,.75,1),.3,.8); spot((-6,9,11),(14,0,3.6),1900,34,(1,.72,.5),.2); spot((-6,-9,11),(14,0,3.6),1900,34,(1,.6,.85),.2)
    for a in np.linspace(-2.2,2.2,12): spot((1+15.5*math.cos(a),15.5*math.sin(a),9.2),(1+20*math.cos(a),20*math.sin(a),6.5),170,120,(1,.80,.62),.3,1)
    for a in np.linspace(math.radians(64),math.radians(296),13): spot((1+12.4*math.cos(a),12.4*math.sin(a),11),(4.5+13.6*math.cos(a),13.6*math.sin(a),1.),520,58,(1,.74,.50),.25,.9)
    for y in (-8,-3,3,8): spot((-9,y,8.6),(-8,y,2),480,85,(1,.70,.42),.25,1)
    for y in (-4,-2,0,2,4): lamp(-12.0,y,TOP+2.2,26,.08)
    seaplane(R['sea'])

def who():
    """the audience and the people about, as [who, clip, x, y, z, facing, tint]"""
    r=np.random.default_rng(3); F=['f01','f02','f03','f08','f17','m01','m08','m09','m11','m14']; TT=['','sky','coral','white','navy','sun','mint','sand','rose','teal']; L=[]
    for a,t in seats(): q=math.radians(a); Rr=10.4+1.28*t+.90; L.append([F[int(r.integers(10))],'sit',4.5+Rr*math.cos(q),Rr*math.sin(q),.42*t,(a+180+r.normal(0,7))%360,TT[int(r.integers(10))]])
    for a,f in ((152,'f03'),(158,'m09'),(173,'m01'),(193,'f08'),(202,'f17'),(208,'m14')): q=math.radians(a); Rr=10.4+3*1.28+.62; L.append([f,'sit',4.5+Rr*math.cos(q),Rr*math.sin(q),1.26,a+180,TT[a%10]])
    L+=[['m11','drink',-10.6,-1.9,TOP,200,'white'],['f01','talk',-10.4,-3.0,TOP,60,'coral'],['m08','listen',-9.8,-2.3,TOP,230,''],['f02','text',-10.5,2.6,TOP,170,'teal'],['m14','idle',-10.3,4.2,TOP,150,'sand'],['f08','drink',12.9,10.6,2.52,40,'white'],['m09','talk2',13.6,11.0,2.52,215,'navy'],['f17','idle',15.7,-10.4,2.52,-50,'sun'],['m01','text',10.2,-10.2,2.52,190,'mint']]
    return L
