# Royal Bay, deck 15, early in the afternoon: the big pool, teak all round, the pool bar at one end and the funnels over the other
from deck import *
R=dict(sea=-40.5,ps=700.,atlas=2048,blur=.3,vl=VLB,
 dens={'*':.45,'teakd':.85,'pooltl':1.2,'copes':1.6,'white':.25,'stucco':.6,'navyb':.3,'oak':.5,'marble':.9,'oakd':.3,'plank2':.5,'ice':.25,'facade':.2,'funnel':.2,'canopyw':.3},
 grid=dict(o=[-24,-14,.9],d=[2.4,2.4,2.4],n=[21,13,2]),nav=dict(lo=(-26,-16),hi=(28,16),c=.25,layers=[(1.4,-.05)],floors={'teakd','copes'},start=(-17,-9.4),body=.26,k=70.))
use(funnel=('paint','eef0f1',.4),funb=('paint','1f4f9c',.4),funy=('paint','f0b43c',.45),canopyw=('paint','f7f4ec',.8),thatch=('tex','c8a878',.8,dict(t='oak')))
P=smooth_poly([(19,.4),(15,5.2),(7,6.4),(0,4.4),(-6.5,5.9),(-13,5.2),(-16.6,.6),(-13.5,-4.6),(-6,-5.4),(1,-3.6),(8,-5.8),(15.5,-4.7)]); SH=unary_union([Point(-13.4,.2).buffer(4.7),Point(1.5,5.5).buffer(3.6),Point(7.6,-6.4).buffer(3.2)])
DK=box(-26,-15.4,28,15.4); PL=[(-19.6,-7.2,1),(-19.8,7.6,2),(1.0,-7.9,3),(20.6,8.8,4),(-6.0,10.0,5),(12.0,10.6,6),(21.4,-9.6,8)]
LS=[]
def rows():
    """loungers in rows, some taken: x, y, turn"""
    if LS: return LS
    r=np.random.default_rng(4); q=P.buffer(1.35)
    for y0,xs,rot in ((-9.6,np.arange(-15.4,-3,1.12),pi/2),(-9.8,np.arange(4.4,18.6,1.12),pi/2),(-13.0,np.arange(-22,17.5,1.12),pi/2),(9.4,np.arange(-16.4,-8.4,1.12),-pi/2),(9.8,np.arange(-3.4,9.6,1.12),-pi/2),(13.0,np.arange(-22,19,1.12),-pi/2)):
        for i,x in enumerate(xs):
            if i%7==5 or (x<-18.6 and abs(y0)>8.5) or q.contains(Point(x,y0)) or any(math.hypot(x-a,y0-b)<1.0 for a,b,_ in PL): continue
            LS.append((x+r.normal(0,.03),y0+r.normal(0,.05),rot+r.normal(0,.05),int(r.integers(1000))))
    return LS
def build():
    PROPS.clear(); DL.clear(); B=Bag(); r=np.random.default_rng(4)
    pool(B,P,0,1.2,-.05,shelf=SH); plate(B,'teakd',DK.difference(P.buffer(.40)),0,1.6)
    for a in (-13.4,1.5): pass
    # sun shelves: loungers standing in the shallow water, bubblers' stools
    for x,y,t in ((-14.6,1.9,.5),(-13.9,-.2,.05),(-14.3,-2.2,-.4),(1.0,4.0,-1.4),(2.8,4.1,-1.75),(7.0,-4.9,1.5)): 
        k=Bag(); c=spline([(-.95,.06),(-.5,.10),(-.1,.24),(.25,.20),(.62,.36),(.95,.62)],6); n=len(c); V=[]
        for s in (-.33,.33): V+=[(a,s,h) for a,h in c]+[(a,s,h-.10) for a,h in c]
        F=[(i,i+1,2*n+i+1,2*n+i) for i in range(n-1)]+[(n+i,3*n+i,3*n+i+1,n+i+1) for i in range(n-1)]+[(i,n+i,n+i+1,i+1) for i in range(n-1)]+[(2*n+i,2*n+i+1,3*n+i+1,3*n+i) for i in range(n-1)]; F=[f[::-1] for f in F]; k.add('wht',V,F,None,False); at(B,k,x,y,-.30,t+pi)
    for x,y,t,s in rows(): c=['cushw','cushb'][int(x*.9)%2]; lounger(B,x,y,0,t,c,['cushc','cushs','towelb','towelw',None][s%5],back=[.80,.62,.80,.45][s%4],seed=s)
    for i,(x,y) in enumerate(((-14,-11.2),(-8.4,-11.3),(6.6,-11.4),(12.6,-11.3),(-12.6,11.2),(-.6,11.4),(6.2,11.4),(15.6,11.4),(17.4,-11.2))): parasol(B,x,y,0,['canvb','canvas','canvs'][i%3],1.7,2.55)
    for x,y,s in PL: palm(B,x,y,.30,4.2+.35*(s%4),13,s,.5,2.2); lathe(B,'stucco',[(.62,0),(.62,.40),(.52,.44),(.50,.36)],x,y,0,26); lathe(B,'soilp',[(.52,.38),(0,.40)],x,y,0,18); [prop('fern_02',x+.30*math.cos(a),y+.30*math.sin(a),.38,a,.7,i%4) for i,a in enumerate(np.linspace(0,6.28,5)[:-1])]
    # things people leave
    for x,y,t,s in rows()[::3]:
        d=np.array([math.sin(t),-math.cos(t)])*.56; px,py_=x+d[0],y+d[1]; k=s%5; lathe(B,'wht',[(.20,.40),(.20,.42),(0,.42)],px,py_,0,14); post(B,'steel',px,py_,0,.40,.015,6)
        if k<3: glassw(B,px,py_,.42,[1,2,0][k])
        else: rbox(B,['cushc','navy'][k%2],px-.11,px+.11,py_-.08,py_+.08,.42,.445,.008,1)
        if s%4==0: b=Bag(); rbox(b,['straw','cushs','cushb'][s%3],-.24,.24,-.09,.09,0,.32,.05,2); [tube(b,'rope',spline([(-.13,q,.30),(-.08,q,.52),(.08,q,.52),(.13,q,.30)],4),.009,5) for q in (-.07,.07)]; at(B,b,x-d[0]*.95,y-d[1]*.95,0,t+.4)
    # the pool bar: round roof on posts, half of it over the water
    cx,cy=20.4,.3; c=Point(cx,cy).buffer(3.4,quad_segs=16); lathe(B,'canopyw',[(4.9,2.75),(4.9,2.98),(3.0,3.55),(.5,4.05),(0,4.08)],cx,cy,0,48); lathe(B,'thatch',[(0,2.9),(4.75,2.76),(4.9,2.75)][::-1][::-1],cx,cy,0,48); lathe(B,'ledwarm',[(4.6,2.755),(4.7,2.755)],cx,cy,0,48)
    for a in np.linspace(.2,.2+2*pi,9)[:-1]: post(B,'plank2x',cx+4.35*math.cos(a),cy+4.35*math.sin(a),0,2.8,.075,10)
    wall(B,'tealt',c,0,1.05,.3); plate(B,'marble',c.buffer(.22).difference(c.buffer(-.42)),1.12,.6); wall(B,'marble',c.buffer(.22),1.05,1.12,.4); wall(B,'stucco',c.buffer(-.38),0,1.05,.4,flip=True); lathe(B,'oakd',[(1.1,0),(1.1,2.3),(1.0,2.35)],cx,cy,0,24); [G(B,'oak',cx-1.3,cx+1.3,cy-1.3,cy+1.3,z-.03,z) for z in (1.0,1.5,2.0)]
    for z in (1.0,1.5,2.0):
        for s in (-1,1): bottles(B,cx-1.2,cx+1.2,cy+s*1.2,z,1)
    for a in np.linspace(0,2*pi,26)[:-1]: glassw(B,cx+3.35*math.cos(a+.1),cy+3.35*math.sin(a+.1),1.12) if r.random()<.6 else None
    for a in np.linspace(-1.9,1.9,9): prop('bar_chair_round_01',cx+4.0*math.cos(a),cy+4.0*math.sin(a),0,a,1.0)
    for a in np.linspace(2.5,3.8,4): lathe(B,'wht',[(.10,-1.2),(.10,-.42),(.19,-.38),(.19,-.32),(0,-.31)],cx+4.05*math.cos(a),cy+4.05*math.sin(a),0,16)
    text(B,'letter','The Lime and Coconut',(cx-4.93,cy,2.86),.17,pi,F_S,.03) if 0 else None
    for a,s in ((pi,'The Lime and Coconut'),): 
        for i,ch in enumerate(s): q=a+.052*(i-len(s)/2+.5)*-1*-1; text(B,'navyb',ch,(cx+4.93*math.cos(q),cy+4.93*math.sin(q),2.865),.20,q,F_S,.02) if ch!=' ' else None
    # whirlpools raised on their own steps, to see over the rail
    for sd in (1,-1):
        x,y=-22.8,sd*11.2; t=Point(x,y).buffer(1.9,quad_segs=14); wall(B,'stucco',t,0,1.0,.4); plate(B,'copes',t.buffer(.05).difference(t.buffer(-.34)),1.03,.5); wall(B,'copes',t.buffer(.05),.98,1.03,.4); wall(B,'pooltl',t.buffer(-.34),.10,1.03,.4,flip=True); plate(B,'pooltl',t.buffer(-.34),.10,.5); plate(B,'seaw',t.buffer(-.33),.92,.4)
        for k in range(3): arcbox(B,'teakd',(x,y),2.0+.32*k,2.0+.32*(k+1)+.01,0,.75-.25*k,-.42,.42,.3,skip='b')
        for q in (-.44,.44): u=(x+2.75*math.cos(q),y+2.75*math.sin(q)); v=(x+1.75*math.cos(q),y+1.75*math.sin(q)); tube(B,'steel',[(*u,0),(*u,.95),(*v,1.9),(*v,1.03)],.022,8)
    # rails toward the sea; the deck above on slim posts
    for sd in (1,-1):
        rail(B,[(-26,sd*15.2),(28,sd*15.2)][::sd],0,1.15); u=Polygon([(-26,sd*11.7),(-10,sd*12.5),(4,sd*13.4),(16,sd*12.5),(28,sd*11.6),(28,sd*16.2),(-26,sd*16.2)]).buffer(0); plate(B,'white',u,3.55,2.4,up=False); plate(B,'white',u,3.95,3); wall(B,'white',u,3.55,3.95,2); q=np.array([(-26,sd*11.75),(-10,sd*12.55),(4,sd*13.45),(16,sd*12.55),(28,sd*11.65)]); rail(B,spline(q,6)[::sd],3.95,1.1)
        for x in np.arange(-24,28,6.4): post(B,'white',x,sd*14.6,0,3.55,.11,14)
        for x in np.arange(-22.5,27,3.2): lathe(B,'down',[(0,3.545),(.06,3.545)][::-1],x,sd*13.9,0,10)
    # aft: a bar front under the deck, the funnels above it
    G(B,'white',-29,-26.2,-15.4,15.4,3.2,8.4,seg=3); G(B,'navyb',-26.4,-26.16,-15.4,15.4,4.2,7.6,seg=3); shelf_y=[(-13.8,-5.2),(5.2,13.8)]
    b2=Bag(); 
    for y0,y1 in shelf_y: shelfbar(b2,y0,y1,0,1,0,2.5,front='tealt')
    mirror(B,b2,lambda V:np.c_[-26.0-np.asarray(V)[:,1]+.2,np.asarray(V)[:,0],np.asarray(V)[:,2]],False)
    G(B,'white',-29,-28.6,-15.4,15.4,0,3.2,seg=2); G(B,'stucco',-28.8,-26.0,-4.6,4.6,0,3.2,seg=1.2); quad(B,'pane',(-25.98,-3.4,.1),(-25.98,3.4,.1),(-25.98,3.4,2.7),(-25.98,-3.4,2.7)); [G(B,'steel',-26.0,-25.94,y-.03,y+.03,0,2.75) for y in (-3.4,-1.7,0,1.7,3.4)]
    text(B,'letter','Royal Bay',(-26.17,0,5.9),1.7,0,F_S,.10)
    for y in (-8.2,8.2):
        lathe(B,'funnel',[(4.3,8.4),(4.1,14),(3.6,20.4),(3.7,20.8),(3.2,20.8),(3.1,19.8)],-37,y,0,40,sx=1.35,lean=(-.16,0))
        for z in (10.2,11.6,13.0,14.4,15.8,17.2): rr=np.interp(z,[8.4,14,20.4],[4.3,4.1,3.6])+.05; lathe(B,'funb',[(rr,z),(rr-.02,z+.55)],-37-.0,y,0,40,sx=1.35,lean=(-.16,0))
    G(B,'white',-46,-29,-13,13,3.2,8.4,seg=4)
    # forward: steps up to the next deck between planters
    for i in range(12): G(B,'teakd',24.6+i*.30,28.2,-3.0+0,-.4+0,i*.165,(i+1)*.165) if 0 else None
    G(B,'white',28,28.4,-15.4,15.4,0,3.55,seg=2); quad(B,'pane',(27.98,14,.2),(27.98,-14,.2),(27.98,-14,3.0),(27.98,14,3.0)); [G(B,'mull',27.92,27.98,y-.04,y+.04,.1,3.1) for y in np.linspace(-14,14,12)]; G(B,'facade',28,34,-16.2,16.2,3.55,7.6,seg=3); quad(B,'bdark',(27.97,15.4,4.6),(27.97,-15.4,4.6),(27.97,-15.4,7.0),(27.97,15.4,7.0)); [G(B,'mull',27.9,27.97,y-.05,y+.05,4.5,7.1) for y in np.linspace(-15.4,15.4,15)]
    for x,y in ((26.6,-12.6),(26.6,12.6),(-24.8,-4.8),(-24.8,4.8)): pot(B,x,y,0,'pachira_aquatica_01',.42,.62,1.1,v=int(abs(y))%4)
    for x,y in ((-17.6,-4.6),(16.6,6.6)): lathe(B,'steel',[(.10,0),(.10,.02),(.03,.03)],x,y,0,12); tube(B,'steel',[(x,y,0),(x,y,2.1)]+[(x+.18*math.sin(t),y,2.1+.18-.18*math.cos(t)) for t in np.linspace(.3,pi*.75,5)],.028,8); lathe(B,'steel',[(.10,0),(.02,.05)],x+.15,y,2.32,12); G(B,'steel',x-.06,x+.0,y-.06,y+.06,1.0,1.1)
    for x,y,a in ((-9.9,6.6,-1.2),(4.4,-5.0,1.3)):                          # rails into the water
        for d in (-.3,.3): k=Bag(); tube(k,'steel',spline([(.45,d,.05),(.45,d,.80),(.1,d,.92),(-.55,d,.72),(-.95,d,.1),(-.95,d,-.6)],5),.022,8); at(B,k,x,y,0,a)
    return B
use(tealt=('paint','2f8f98',.35),straw=('paint','d7bd8c',.9)); VLB|={'straw'}
def lights():
    world('day',2.2,az=-60); sun(52,-58,7.0,(1,.95,.86),.6); seaplane(R['sea'],(.012,.075,.12))
def who():
    r=np.random.default_rng(9); L=[]
    L+=[['f08','drink',14.9,4.9+1.2,0,-60,'white'],['m01','talk',-17.9,-6.2,0,30,'sky'],['f01','listen',-17.0,-5.8,0,210,'coral'],['m09','text',-9.0,8.0,0,-90,'navy'],['f17','idle',1.6,8.1,0,-90,'sun'],['m14','talk2',2.6,8.3,0,200,'mint'],['f02','text',3.0,-7.3,0,100,'rose'],['m08','idle',-20.6,2.2,0,-10,'white'],['f03','drink',23.8,6.0,0,220,'teal'],['m11','talk',24.4,5.2,0,150,'sand'],['m01','drink',25.0,-4.8,0,120,''],['f08','listen',24.2,-5.5,0,60,'sky'],['f01','idle',-22.4,-6.5,0,10,'sun'],['m09','drink',-23.7,-6.2,0,180,'white'],['f17','talk',-23.8,6.2,0,170,'coral'],['m14','listen',-24.2,7.1,0,300,'navy'],['m08','text',9.2,-8.2,0,60,'sand'],['f03','idle',-3.6,-7.0,0,80,'white']]
    for a in (-1.4,-.95,.0,.95,1.42): i=len(L); L.append([ALL[(i*3)%10],'sit',20.4+4.0*math.cos(a),.3+4.0*math.sin(a),.28,math.degrees(a)+180,CLO[i%10]])
    return L
