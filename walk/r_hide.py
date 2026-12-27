# The Hideaway at sundown, deck 15 over the wake: the suspended pool, beds in rising curves round it, the bar behind. x to the bow; the sun is aft
from deck import *
R=dict(lk=.80,sign=('2c7f80',.55),sea=-40.5,ps=900.,atlas=2048,blur=.3,vl=VLB|{'letter'},
 dens={'*':.45,'teakd':.95,'pooltl':1.1,'copes':1.6,'stucco':.7,'white':.4,'oak':.5,'marble':.9,'oakd':.4,'arch':.5,'bdark':.3},
 grid=dict(o=[-16,-15,1.0],d=[2.4,2.4,2.0],n=[16,14,3]),nav=dict(lo=(-17,-17),hi=(22,17),c=.2,layers=[(1.4,-.05),(3.4,1.42)],floors={'teakd','copes'},start=(1.6,0),body=.25,k=80.,steps=1))
use(arch=('paint','efe7da',.7),lite=('glow','ffb870',.5,dict(e=5)),sheer=('paint','fbf5ea',.95),tank=('paint','e9e4da',.5),vinyl=('paint','0c0d10',.2),ring2=('glow','ffb56a',.5,dict(e=3)))
VLB2={'sheer','vinyl'}; R['vl']|=VLB2
P=smooth_poly([(-2.2,5.4),(-1.4,0),(-2.2,-5.4),(-7.2,-7.0),(-11.6,-6.2),(-14.2,-3.4),(-14.9,0),(-14.2,3.4),(-11.6,6.2),(-7.2,7.0)]); SH=unary_union([Point(-3.4,4.0).buffer(2.4),Point(-3.4,-4.0).buffer(2.4)])
TI=[(6.6,.0),(9.8,.5),(13.0,1.0),(16.2,1.5)]; C0=(-3.0,0)                       # rings of the terraces: inner radius, height
A0,A1=-1.12,1.12
def build():
    PROPS.clear(); DL.clear(); B=Bag(); r=np.random.default_rng(4)
    edge=smooth_poly([(-15.4,-3.6),(-16.1,0),(-15.4,3.6),(-12.6,7.6),(-7.4,10.6),(-4,16),(22,16),(22,-16),(-4,-16),(-7.4,-10.6),(-12.6,-7.6)]).buffer(0)
    pool(B,P,0,1.25,-.02,shelf=SH); deckp=edge.difference(P.buffer(.40)); ring=Polygon([(C0[0]+TI[1][0]*math.cos(a),TI[1][0]*math.sin(a)) for a in np.linspace(A0,A1,60)]+[(22,TI[3][0]*math.sin(A1)),(22,-TI[3][0]*math.sin(A1))]).buffer(0); plate(B,'teakd',deckp.difference(ring),0,1.4)
    # past the infinity edge: the water runs over a lip into a gutter, then the open sea
    lip=[(-14.2-.42,-3.4),(-14.9-.45,0),(-14.2-.42,3.4)]
    rail(B,spline([(-4,15.6),(-7.8,10.3),(-12.8,7.2),(-15.2,3.6),(-15.8,0),(-15.2,-3.6),(-12.8,-7.2),(-7.8,-10.3),(-4,-15.6)],8),0,1.12)
    for sd in (1,-1): rail(B,[(-4,sd*15.6),(22,sd*15.6)][::-sd],0,1.12)
    # terraces
    for i in (1,2,3):
        R0,h=TI[i]; R1=TI[i+1][0] if i<3 else 20.5
        arcbox(B,'stucco',C0,R0,R1+.02,h-.5,h,A0,A1,.45,mats=dict(t='teakd'),skip='bo'); arcbox(B,'lite',C0,R0-.012,R0-.002,h-.06,h-.035,A0,A1,.45,skip='tbeo')
        for q in (-.62,0,.62):
            for s in range(2): arcbox(B,'teakd',C0,R0-.34*(2-s),R0-.34*(1-s)+.01,h-.5,h-.5+.1667*(s+1),q-.75/R0,q+.75/R0,.4,skip='b'); arcbox(B,'lite',C0,R0-.34*(2-s)-.006,R0-.34*(2-s)-.001,h-.5+.1667*(s+1)-.03,h-.5+.1667*(s+1)-.012,q-.7/R0,q+.7/R0,.4,skip='tbeo')
    # beds: a deep pad with a curved back, cushions, a lamp between
    global BEDS; BEDS=[]
    for i,n in ((1,8),(2,10),(3,10)):
        R0,h=TI[i]; h=h; 
        for a in np.linspace(A0+.10,A1-.10,n):
            if min(abs(a-q) for q in (-.62,0,.62))<1.75/(R0+1.6): continue
            bed(B,C0[0]+(R0+1.75)*math.cos(a),C0[1]+(R0+1.75)*math.sin(a),h,a,int(r.integers(99))); BEDS.append((C0[0]+(R0+1.75)*math.cos(a),(R0+1.75)*math.sin(a),h,a))
    for a,s in ((-1.0,0),(-.52,1),(.52,2),(1.0,3)): daybed(B,C0[0]+8.3*math.cos(a),8.3*math.sin(a),0,a,s) if abs(a)>.2 else None
    # DJ on the axis, between the pool and the beds
    x=4.9; extr(B,'arch',x,x+.10,-1.5,1.5,0,1.12,seg=.6); extr(B,'arch',x,x+.85,-1.5,-1.4,0,1.12); extr(B,'arch',x,x+.85,1.4,1.5,0,1.12); extr(B,'marble',x-.05,x+.85,-1.55,1.55,1.12,1.17); [arcbox(B,'ring2',(0,0),.30+.13*k,.335+.13*k,0,.004,0,2*pi,.12) if 0 else None for k in range(3)]
    for k in range(4): R_=.18+.14*k; V=[(x-.004,(R_+d)*math.cos(t),.56+(R_+d)*math.sin(t)*.9) for t in np.linspace(0,2*pi,41) for d in (0,.03)]; B.add('ring2',V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(40)]+[(2*j,2*j+2,2*j+3,2*j+1) for j in range(40)])
    for y in (-.62,.62): rbox(B,'vinyl',x+.25,x+.62,y-.24,y+.24,1.17,1.24,.015,2); lathe(B,'vinyl',[(.155,0),(.155,.012),(0,.013)],x+.43,y,1.245,28); lathe(B,'cushc',[(.05,.014),(0,.015)],x+.43,y,1.245,16)
    rbox(B,'vinyl',x+.25,x+.62,-.30,.30,1.17,1.26,.012,2); [lathe(B,'chrome',[(.016,0),(.014,.025),(0,.027)],x+.31+.08*(q%4),-.22+.11*(q//4),1.26,8) for q in range(20)]
    for y in (-2.5,2.5): rbox(B,'vinyl',x+.1,x+.66,y-.34,y+.34,0,.62,.03,2); rbox(B,'vinyl',x+.12,x+.60,y-.26,y+.26,.62,1.45,.03,2); lathe(B,'mull',[(0,0),(.17,.02),(.19,.0)],0,0,0,8) if 0 else None
    # the bar: a long curve under a white roof with arches
    bx=17.6; arcbox(B,'arch',C0,20.6,20.8,1.5,5.0,A0-.02,A1+.02,.5,skip='be'); rf=Polygon([(C0[0]+19.0*math.cos(a),19.0*math.sin(a)) for a in np.linspace(A0-.05,A1+.05,60)]+[(C0[0]+25.5*math.cos(a),25.5*math.sin(a)) for a in np.linspace(A1+.05,A0-.05,60)]); plate(B,'arch',rf,4.95,2,up=False); plate(B,'white',rf,5.35,3); wall(B,'arch',rf,4.95,5.35,.6); wall(B,'lite',rf.buffer(-.05),4.93,4.945,.6)
    for a in np.linspace(A0,A1,12): x_,y_=C0[0]+19.6*math.cos(a),19.6*math.sin(a); lathe(B,'arch',[(.24,1.5),(.20,1.62),(.18,4.4),(.30,4.95)],x_,y_,0,20)
    AR=np.linspace(A0,A1,12)
    for a0,a1 in zip(AR,AR[1:]):                                           # arches between the columns
        V=[];n=14
        for j in range(n+1): t=j/n; a=lerp(a0+.010,a1-.010,t); z=4.95-1.0*(abs(2*t-1)**2.6); [V.extend([(C0[0]+q*math.cos(a),q*math.sin(a),z),(C0[0]+q*math.cos(a),q*math.sin(a),4.96)]) for q in (19.48,19.72)]
        B.add('arch',V,[f for j in range(n) for f in ((4*j,4*j+4,4*j+5,4*j+1),(4*j+2,4*j+3,4*j+7,4*j+6),(4*j,4*j+2,4*j+6,4*j+4))])
    c=(C0[0],0); arcbox(B,'oak',c,18.05,18.7,1.5,2.56,-.52,.52,.3,skip='b') if 0 else None
    for y0,y1 in ((-7.2,-1.6),(1.6,7.2)):
        b2=Bag(); shelfbar(b2,y0,y1,0,1,0,2.4,front='tealh'); mirror(B,b2,lambda V:np.c_[15.1+np.asarray(V)[:,1],np.asarray(V)[:,0],np.asarray(V)[:,2]+1.5],True)
        for y in np.arange(y0+.5,y1-.2,.95): prop('bar_chair_round_01',14.62,y,1.5,r.random()*6,1.0)
        for y in np.arange(y0+.7,y1,1.4): post(B,'wire',15.4,y,3.85,4.95,.006,5); lathe(B,'rope',[(.03,.40),(.16,.30),(.24,.10),(.22,0)],15.4,y,3.45,18); sphere(B,'lite',(15.4,y,3.57),.06,10)
    text(B,'letter','The Hideaway',(17.5,0,3.7),.70,pi,F_R,.05)
    # two round tubs with raised rims
    for sd in (1,-1):
        x,y=-6.6,sd*10.4; 
    for sd in (1,-1):
        x,y=1.6,sd*11.4; t=Point(x,y).buffer(1.75,quad_segs=14); wall(B,'stucco',t,0,.55,.4); plate(B,'copes',t.buffer(.05).difference(t.buffer(-.32)),.58,.5); wall(B,'copes',t.buffer(.05),.53,.58,.4); wall(B,'pooltl',t.buffer(-.32),-.25,.58,.4,flip=True); plate(B,'pooltl',t.buffer(-.32),-.25,.5); plate(B,'seaw',t.buffer(-.31),.46,.4); [arcbox(B,'teakd',(x,y),2.0,2.42,0,.28,a-.35,a+.35,.3,skip='b') for a in (-sd*pi/2,)]
    for x,y,s in ((-9.6,8.4,1),(-9.6,-8.4,2),(4.2,13.8,3),(4.2,-13.8,4),(9.8,13.9,5),(9.8,-13.9,6)): palm(B,x,y,.36,3.5+.3*(s%3),12,s+20,.45,1.95); lathe(B,'potw',[(.42,0),(.55,.5),(.55,.56),(.47,.56),(.46,.44)],x,y,0,24); lathe(B,'soilp',[(.48,.46),(0,.47)],x,y,0,16)
    for x,y in ((6.6,14.4),(6.6,-14.4),(-5.4,12.0),(-5.4,-12.0),(12.4,12.9),(12.4,-12.9)): pot(B,x,y,0,'calathea_orbifolia_01',.40,.56,1.7,v=int(abs(x))%4)
    for i,(x,y,t) in enumerate(((-8.6,9.6,2.6),(-8.6,-9.6,-2.6),(-5.6,13.9,pi+.1),(-5.6,-13.9,pi-.1),(-2.6,14.2,pi),(-2.6,-14.2,pi))): lounger(B,x+.3,y,0,t+0,'cushw',['cushc','cushs','towelb'][i%3],.72,seed=i)
    for x,y in ((-1.0,13.0),(-1.0,-13.0),(7.6,12.2),(7.6,-12.2)): parasol(B,x,y,0,'canvas',1.7,2.5)
    for a in np.linspace(-1.05,1.05,9): lantern(B,C0[0]+7.0*math.cos(a),7.0*math.sin(a),0,.8+.25*(int(a*10)%3))
    return B
use(tealh=('paint','2b6f7c',.35)); BEDS=[]
def lantern(B,x,y,z,s): b=Bag(); [G(b,'blk',a*.11-.008,a*.11+.008,c*.11-.008,c*.11+.008,0,.34) for a in (-1,1) for c in (-1,1)]; G(b,'blk',-.125,.125,-.125,.125,0,.015); G(b,'blk',-.125,.125,-.125,.125,.34,.355); lathe(b,'potw',[(.035,.015),(.035,.13),(0,.13)],0,0,0,12); sphere(b,'lite',(0,0,.155),.014,6,1.8); B.merge(b,lambda V:np.asarray(V)*s+[x,y,z])
def bed(B,x,y,z,a,seed):
    r=np.random.default_rng(seed); b=Bag(); rbox(b,'stucco',-.95,1.05,-1.12,1.12,0,.26,.05,2); [rbox(b,'cushw',-.92,.72,s*.56-.545,s*.56+.545,.26,.46,.06,3) for s in (-1,1)]
    for t in np.linspace(-1,1,5)[:-1]: rbox(b,'cushw',.70,.98,t*1.08+.012,(t+.5)*1.08-.012,.40,.92,.08,3)
    cs=['cushc','cushs','cushb','cushw','terra']; [cushion(b,cs[int(r.integers(5))],.50,q+r.normal(0,.05),.62,.22,.20,.09,(0,-1.1,r.normal(0,.25)),seed+i) for i,q in enumerate((-.72,-.25,.42,.82))]
    if seed%3==0: cloth(b,'towelb',-.60,.05,-.86,-.22,.485,.0,'',seed,.01)
    lathe(b,'oak',[(.20,.0),(.20,.03),(0,.03)],-.55,1.36,.40,18); post(b,'blk',-.55,1.36,0,.40,.02,6); glassw(b,-.60,1.34,.43); glassw(b,-.46,1.42,.43)
    B.merge(b,(lambda c,s:lambda V:np.c_[np.asarray(V)[:,0]*c-np.asarray(V)[:,1]*s+x,np.asarray(V)[:,0]*s+np.asarray(V)[:,1]*c+y,np.asarray(V)[:,2]+z])(math.cos(a),math.sin(a)))
def daybed(B,x,y,z,a,seed):
    b=Bag(); G(b,'oak',-1.05,1.05,-1.0,1.0,.02,.26,seg=1); rbox(b,'cushw',-1.0,1.0,-.95,.95,.26,.46,.07,3)
    for p in (-1,1):
        for q in (-1,1): G(b,'oak',p*1.03-.04,p*1.03+.04,q*.97-.04,q*.97+.04,0,2.2)
    for q in (-.97,.97): G(b,'oak',-1.07,1.07,q-.04,q+.04,2.12,2.2)
    for t in np.linspace(-1,1,13): G(b,'oak',t-.025,t+.025,-1.05,1.05,2.2,2.26)
    drapes(b,'sheer',1.02,-.93,-.62,.27,2.12,3,.04); drapes(b,'sheer',1.02,.62,.93,.27,2.12,3,.04); drapes(b,'sheer',-.98,.62,.93,.05,2.12,3,.04)
    cs=['cushc','cushs','cushb','terra']; [cushion(b,cs[(seed+i)%4],.70,q,.66,.24,.22,.10,(0,-1.1,.15*(-1)**i),seed+i) for i,q in enumerate((-.62,-.1,.5))]; lathe(b,'oak',[(.24,.46),(.25,.485),(.23,.485),(0,.475)],-.2,.1,0,20); glassw(b,-.25,.14,.48); glassw(b,-.12,.05,.48); at(B,b,x,y,z,a)
def lights():
    world('gold',1.9,az=180); sun(6.5,180,5.0,(1,.60,.32),.8)
    for y in (-6.2,-4.8,-3.4,-2.0,2.0,3.4,4.8,6.2): lamp(15.4,y,3.35,26,.1,(1,.68,.38))
    for a in np.linspace(A0+.1,A1-.1,9): spot((C0[0]+19.0*math.cos(a),19.0*math.sin(a),4.85),(C0[0]+17.6*math.cos(a),17.6*math.sin(a),1.5),70,80,(1,.70,.42),.1,.9)
    for x,y in ((-4.4,3.4),(-4.4,-3.4),(-8.6,4.6),(-8.6,-4.6),(-11.8,0),(-6.4,0)): lamp(x,y,-.55,20,.12,(.45,.92,1))
    for sd in (1,-1): lamp(1.6,sd*11.4,.12,16,.1,(.45,.92,1))
    seaplane(R['sea'],(.03,.07,.10))
def who():
    r=np.random.default_rng(3); build(); L=[]; 
    for i,(x,y,z,a) in enumerate(BEDS):
        if r.random()<.42: q=-.62; s=(-1)**i*.45; L.append([ALL[(i*3+1)%10],'sit',x+(-.70)*math.cos(a)-s*math.sin(a),y-.70*math.sin(a)+s*math.cos(a),z+.02,math.degrees(a)+180,CLO[int(r.integers(10))]])
    L+=[['m14','idle',5.55,.1,0,180,'white'],['f08','talk',2.9,3.4,0,140,'coral'],['m01','listen',2.2,4.0,0,-40,'white'],['f01','drink',2.7,4.5,0,-110,'sun'],['f17','text',2.6,-3.6,0,170,'rose'],['m09','drink',1.1,-7.6,0,120,'navy'],['f02','talk2',.6,-6.6,0,-70,'white'],['m08','idle',-3.6,9.4,0,190,'sky'],['f03','idle',-9.9,-8.6,0,170,'teal'],['m11','talk',13.8,2.2,1.5,20,'sand'],['f08','listen',13.7,3.2,1.5,-60,'white'],['m01','drink',13.8,-4.6,1.5,10,'mint']]
    return L
