# the places along the promenade: each side and each end has its own
from pearl import *
G_=['terra','teal','sand','red','blue','yellow','pink','grey','wht','navy','leafy']
rg=np.random.default_rng(11)
def goods(B,x0,x1,yb,z,face,axis='x',hmax=.34,p=.86):
    """a shelf of things to buy, folded, boxed and stood up"""
    a=x0+.05
    while a<x1-.12:
        w=rg.uniform(.09,.30); c=G_[int(rg.integers(len(G_)))]; h=rg.uniform(.08,hmax)
        if rg.random()<p:
            if w>.2:                                                    # folded stack
                k=int(rg.integers(2,6))
                for i in range(k): q=rg.uniform(-.01,.01); Bx(B,c if i%2 else G_[int(rg.integers(len(G_)))] if rg.random()<.15 else c,a+q,a+w-.02+q,yb,yb+face*.24,z+i*.045,z+i*.045+.04,axis)
            else: Bx(B,c,a,a+w-.03,yb+face*.04,yb+face*(.04+min(.18,w)),z,z+h,axis)
        a+=w
def Bx(B,m,a0,a1,b0,b1,z0,z1,axis='x',**k):
    if axis=='x': extr(B,m,a0,a1,b0,b1,z0,z1,**k)
    else: extr(B,m,b0,b1,a0,a1,z0,z1,**k)
def shopfront(B,a0,a1,yf,dir,z,h,frame,sign,font=F_M,style='glass',size=.34,door=True,back='cream2',deep=3.2,room=None,open_=False):
    """front line at y=yf, the shop goes back along dir"""
    y=lambda d:yf+dir*d; W_=a1-a0; hd=h-.62
    extr(B,frame,a0,a1,y(0),y(.22),z+hd,z+h); extr(B,'edge',a0+.05,a1-.05,y(.02),y(.05),z+hd-.02,z+hd-.004)
    text(B,'letter',sign,((a0+a1)/2,y(-.02),z+hd+.31),size,-dir*pi/2,font,.05)
    dw=1.7 if door else 0; dx=a0+W_*.5
    n=max(2,int(W_/1.6)); X=np.linspace(a0,a1,n+1)
    for x in X: extr(B,frame,x-.05,x+.05,y(0),y(.16),z,z+hd)
    for x,x2 in zip(X,X[1:]):
        if door and x<dx<x2+1e-6: continue
        if open_: continue
        extr(B,frame,x,x2,y(.02),y(.14),z,z+.32); quad(B,'pane',(x,y(.08),z+.32),(x2,y(.08),z+.32),(x2,y(.08),z+hd),(x,y(.08),z+hd))
    downlights(B,[(x,y(d)) for x in np.arange(a0+.7,a1-.3,1.3) for d in (1.0,2.3)],z+h-.02); quad(B,'wht',(a0,y(.1),z+h-.01),(a1,y(.1),z+h-.01),(a1,y(deep),z+h-.01),(a0,y(deep),z+h-.01))
    if room: return room(B,a0,a1,yf,dir,z,h)
    extr(B,back,a0,a1,y(deep),y(deep+.1),z,z+h,seg=2); [extr(B,back,x,x+.06*s,y(.1),y(deep),z,z+h,seg=2) for x,s in ((a0,1),(a1,-1))]; 
    for x in np.arange(a0+.25,a1-1.2,1.35):
        x2=min(x+1.25,a1-.2); extr(B,'ash',x,x2,y(deep-.02),y(deep-.06),z+.2,z+hd-.05)
        if style!='glass': extr(B,'backlit',x+.04,x2-.04,y(deep-.07),y(deep-.075),z+.95,z+hd-.25)
        for q in (.35,.80,1.25,1.70,2.12) if style=='glass' else (1.0,1.42,1.84):
            if z+q>z+hd-.3: break
            extr(B,'ash',x,x2,y(deep-.34),y(deep),z+q-.03,z+q); extr(B,'edge',x+.03,x2-.03,y(deep-.325),y(deep-.31),z+q-.036,z+q-.031); goods(B,x,x2,y(deep-.32),z+q,dir) if style=='glass' else bottles(B,x+.05,x2-.05,y(deep-.17),z+q,dir)
    if style!='glass': extr(B,'oakd',a0+.5,a1-.5,y(deep-.95),y(deep-1.4),z,z+1.02,seg=3); extr(B,'marble',a0+.45,a1-.45,y(deep-.9),y(deep-1.5),z+1.02,z+1.06); extr(B,'ledwarm',a0+.5,a1-.5,y(deep-1.41),y(deep-1.42),z+.98,z+1.0)
    if style=='piano': piano(B,a0+W_*.27,y(1.05),z,1); piano(B,a0+W_*.73,y(1.05),z,-1)
    for x in (a0+W_*.24,a0+W_*.76) if style=='glass' else (): 
        extr(B,'oak',x-.65,x+.65,y(1.15),y(2.0),z+.72,z+.77); extr(B,'ash',x-.5,x+.5,y(1.3),y(1.85),z,z+.72)
        for i in range(5): c=G_[int(rg.integers(len(G_)))]; [extr(B,c,x-.6+i*.25,x-.4+i*.25,y(1.25),y(1.5),z+.77+j*.04,z+.805+j*.04) for j in range(int(rg.integers(2,6)))]; extr(B,G_[int(rg.integers(len(G_)))],x-.56+i*.25,x-.46+i*.25,y(1.65),y(1.78),z+.77,z+.77+rg.uniform(.1,.24))
def piano(B,x,y,z,s):
    """a grand piano, keys toward -s"""
    c=[(-.72,-.74),(-.72,.74),(.25,.74),(.55,.60),(.72,.28),(.98,.02),(1.22,-.22),(1.24,-.52),(1.05,-.72)]; from shapely.geometry import Polygon as Pg
    pl=Pg([(x+s*a,y+b) for a,b in c]).buffer(-.05).buffer(.05); wall(B,'blk',pl,z+.62,z+.98,.3); plate(B,'blk',pl,z+.62,2,up=False); plate(B,'brass',pl.buffer(-.03),z+.93,2); V=[(x+s*a,y+b) for a,b in c]
    L=[(px,py+(1-math.cos(.75))*0+(py-(y-.74))*(math.cos(.75)-1),z+.99+(py-(y-.74))*math.sin(.75)) for px,py in V]; B.add('blk',L,[tuple(range(len(L))),tuple(range(len(L)))[::-1]])
    extr(B,'wht',min(x-s*.98,x-s*.72),max(x-s*.98,x-s*.72),y-.62,y+.62,z+.70,z+.73); extr(B,'blk',min(x-s*1.0,x-s*.70),max(x-s*1.0,x-s*.70),y-.74,y+.74,z+.60,z+.69); [extr(B,'blk',min(x-s*.86,x-s*.73),max(x-s*.86,x-s*.73),y-.6+i*.085,y-.565+i*.085,z+.73,z+.745) for i in range(14) if i%7 not in (2,6)]
    for a,b in ((-.55,-.6),(-.55,.6),(.95,-.4)): post(B,'blk',x+s*a,y+b,z,z+.62,.04,8)
    extr(B,'blk',min(x-s*1.62,x-s*1.28),max(x-s*1.62,x-s*1.28),y-.36,y+.36,z+.44,z+.50); [post(B,'blk',x-s*a,y+b,z,z+.45,.02,6) for a in (1.56,1.34) for b in (-.3,.3)]
def bottles(B,x0,x1,y,z,dir,p=.95):
    a=x0+.06
    while a<x1-.05:
        if rg.random()<p:
            r=rg.uniform(.032,.042); h=rg.uniform(.24,.33); m=['bottle1','bottle2','bottle3','leafy','navy','potw'][int(rg.choice(6,p=[.32,.16,.16,.12,.12,.12]))]; lathe(B,m,[(r,0),(r,h*.58),(r*.38,h*.76),(r*.36,h)],a,y,z,8)
        a+=rg.uniform(.085,.115)
def bar(B):                                                                     # 1400 Lobby Bar, starboard, aft of the escalators
    x0,x1,yb=-20.6,-7.2,-26.6
    extr(B,'oakd',x0-.4,x1+.4,yb-.2,yb,0,D6-.42,seg=3)
    for k,x in enumerate(np.arange(x0,x1-1.0,1.68)):
        extr(B,'backlit',x+.05,x+1.58,yb+.005,yb+.02,1.0,2.72); extr(B,'bronze',x-.03,x+.03,yb,yb+.34,.9,2.85)
        for z in (1.0,1.45,1.9,2.32): extr(B,'pane' if 0 else 'oak',x+.03,x+1.62,yb+.02,yb+.30,z-.025,z); bottles(B,x+.05,x+1.6,yb+.17,z,1)
    extr(B,'oakd',x0,x1,yb,yb+.55,0,.9); extr(B,'marble',x0,x1,yb,yb+.60,.9,.94); extr(B,'bronze',x0-.1,x1+.1,yb,yb+.36,2.85,2.95)
    c=rrect(x0+1.0,x1-1.0,-23.9,-22.9,.45); wall(B,'teal',c,0,1.06,.25,nz=1); wall(B,'ledwarm',c.buffer(.09),1.0,1.02,.4); plate(B,'marble',c.buffer(.16),1.12,2); wall(B,'marble',c.buffer(.16),1.06,1.12,.4); plate(B,'marble',c.buffer(.16),1.06,2,up=False)
    for a in np.arange(0,c.exterior.length,.16): p=c.exterior.interpolate(a); lathe(B,'teal',[(.05,.08),(.05,1.0)],p.x,p.y,0,6)
    tube(B,'brass',[(p[0],p[1],.2) for p in c.buffer(.22).exterior.coords],.022,6)
    for i,x in enumerate(np.arange(x0+1.7,x1-1.4,.92)): prop('bar_chair_round_01',x+rg.uniform(-.08,.08),-22.28+rg.uniform(-.05,.08),0,rg.random()*6,1.0)
    for x in np.arange(x0+1.6,x1-1,1.55): post(B,'blk',x,-23.4,2.15,D6-.42,.008,5); lathe(B,'brass',[(.03,.30),(.10,.24),(.17,.08),(.18,0)],x,-23.4,1.95,18); lathe(B,'oval',[(.165,.012),(.001,.012)],x,-23.4,1.95,14)
    for x in np.arange(x0+1.5,x1-1,.63):                                        # what stands on the counter
        k=int(rg.integers(4)); y=-23.4+rg.uniform(-.32,.40)
        if k==0: lathe(B,'potw',[(.03,0),(.006,.012),(.006,.09),(.04,.13),(.045,.2)],x,y,1.12,10)
        elif k==1: lathe(B,'bottle1',[(.032,0),(.038,.10)],x,y,1.12,10)
        elif k==2: lathe(B,'potw',[(.055,0),(.09,.012)],x,y,1.12,12)
    text(B,'letter','1400 Lobby Bar',(-13.9,-17.05,D6-.21),.30,pi/2,F_R,.04)
    for x,y in ((-19.4,-19.4),(-15.8,-19.0),(-11.6,-19.5),(-8.0,-18.9)): 
        prop('coffee_table_round_01',x,y,0,rg.random()*6,.72); lathe(B,'potb',[(.05,0),(.06,.07)],x+.1,y,.355,10); lathe(B,'oval',[(.045,.065),(.001,.066)],x+.1,y,.355,8)
        for a in (rg.uniform(.2,.7),rg.uniform(2,2.6),rg.uniform(4,4.6)): prop('modern_arm_chair_01',x+1.18*math.cos(a),y+1.1*math.sin(a),0,a+pi/2+pi+rg.uniform(-.25,.25),.95,tint=['teal','terra','sand'][int(rg.integers(3))])
def escalators(B):
    for x in (-1.75,0,1.75):
        P=[(-17.6,0),(-18.9,0),(-24.6,-3.3)]; 
        for s in (-.52,.52):
            V=[]; [V.extend([(x+s,y,z+.02),(x+s,y,z+.92)]) for y,z in P]; B.add('pane',V,[(0,2,3,1),(2,4,5,3)]); tube(B,'dark',spline([(x+s,y,z+.96) for y,z in P],5),.04,6); extr(B,'steel',x+s-.10,x+s+.10,-18.9,-17.55,0,.03); B.add('steel',[(x+s-.1,-18.9,.03),(x+s+.1,-18.9,.03),(x+s+.1,-24.6,-3.27),(x+s-.1,-24.6,-3.27)],[(0,3,2,1),(0,1,2,3)])
        extr(B,'steel',x-.42,x+.42,-18.9,-17.6,-.05,.004)
        for i in range(17): y=-18.9-i*.335; z=-i*.194; extr(B,'blk',x-.42,x+.42,y-.36,y,z-.22,z-.02); extr(B,'yellow',x-.42,x+.42,y-.03,y,z-.02,z-.016)
    for a,b in (((-3.2,-26),(-3.2,-17.6)),((3.2,-17.6),(3.2,-26))): B.add('cream2',[(*a,-4),(*b,-4),(*b,0),(*a,0)],[(0,1,2,3),(3,2,1,0)]); poly_glass(B,[a,b],0)
    plate(B,'floor',box(-3.2,-26,3.2,-17.6),-4,3); B.add('cream2',[(-3.2,-26,-4),(3.2,-26,-4),(3.2,-26,0),(-3.2,-26,0)],[(3,2,1,0),(0,1,2,3)])
    extr(B,'ash',-3.6,3.6,-26.95,-26.7,0,D6-.42); show(B,(0,-26.68,.9),3.0,1.7,pi/2,3); text(B,'letter','Decks 2 and 4',(0,-17.0,D6-.21),.24,pi/2,F_M,.04)
def poly_glass(B,Q,z):
    q=np.array(Q,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; k=np.linspace(0,s[-1],max(2,int(s[-1]/1.2)+1)); q=np.c_[np.interp(k,s,q[:,0]),np.interp(k,s,q[:,1])]; m=len(q); B.add('pane',[(*p,z+.06) for p in q]+[(*p,z+1.0) for p in q],[(i,i+1,m+i+1,m+i) for i in range(m-1)]); tube(B,'steel',[(*p,z+1.04) for p in q],.026,8); [post(B,'steel',p[0],p[1],z,z+1.03,.016,6) for p in q]
def coffee(B):                                                                  # starboard, forward
    x0,x1=6.2,18.4; yb=-26.6
    extr(B,'long' if 0 else 'marble',x0,x1,yb-.1,yb,0,D6-.42,seg=2)
    for i,x in enumerate((7.4,9.9,12.4)): extr(B,'dark',x,x+2.3,yb,yb+.08,2.0,2.9); [extr(B,'letter',x+.15,x+.15+rg.uniform(.7,1.4),yb+.082,yb+.086,2.78-j*.105,2.80-j*.105) for j in range(7)]; [extr(B,'letter',x+1.85,x+2.1,yb+.082,yb+.086,2.78-j*.105,2.80-j*.105) for j in range(7)]
    extr(B,'oak',x0+.6,x1-2.2,-24.6,-23.8,0,1.02,seg=2); extr(B,'marble',x0+.5,x1-2.1,-24.7,-23.7,1.02,1.07); extr(B,'edge',x0+.6,x1-2.2,-23.75,-23.73,1.0,1.015)
    extr(B,'pane',10.4,13.2,-24.5,-23.8,1.07,1.52); 
    for z in (1.10,1.30):
        extr(B,'steel',10.45,13.15,-24.45,-23.86,z-.01,z)
        for x in np.arange(10.6,13.1,.17): 
            c=['terra','sand','yellow','book','pink'][int(rg.integers(5))]; lathe(B,c,[(.055,0),(.062,.03),(.03,.06),(.001,.065)],x,-24.05+rg.uniform(-.08,.08),z,8)
    for x in (7.6,8.6,14.4): extr(B,'steel',x,x+.62,-26.0,-25.5,1.0,1.42); extr(B,'blk',x+.08,x+.54,-25.5,-25.46,1.12,1.3)
    extr(B,'ash',x0,x1-1,yb,yb+.75,0,.98); extr(B,'marble',x0,x1-1,yb,yb+.8,.98,1.02)
    for x in np.arange(7.2,16.5,.36): 
        if rg.random()<.7: lathe(B,'potw',[(.034,0),(.044,.11)],x,-26.2+rg.uniform(-.1,.1),1.02,8)
    for x in (7.8,9.6,11.4,13.2,15): post(B,'blk',x,-24.1,2.1,D6-.42,.007,5); lathe(B,'potw',[(.03,.26),(.06,.22),(.16,.02),(.165,0)],x,-24.1,1.9,16); lathe(B,'oval',[(.15,.01),(.001,.01)],x,-24.1,1.9,12)
    text(B,'letter','Coffee',(12.0,-17.05,D6-.21),.30,pi/2,F_S,.04)
    for x,y in ((8.0,-20.3),(10.8,-19.2),(13.8,-20.6),(16.6,-19.3)): 
        lathe(B,'oak',[(.36,0),(.36,.03),(.0,.03)],x,y,.72,20); post(B,'blk',x,y,0,.72,.03,8); lathe(B,'blk',[(.22,0),(.22,.015),(0,.02)],x,y,0,16)
        for a in (rg.uniform(0,1),rg.uniform(3,3.8)): prop('dining_chair_02',x+.62*math.cos(a),y+.62*math.sin(a),0,a-pi/2+rg.uniform(-.3,.3),1)
        lathe(B,'potw',[(.034,0),(.044,.11)],x+.1,y+.08,.75,8)
def pub(B):                                                                     # starboard, aft: dark green, small panes, gold letters
    x0,x1,y=-36.5,-22.2,-19.4
    extr(B,'green',x0,x1,y-.25,y,0,.8,seg=2); extr(B,'green',x0,x1,y-.3,y+.12,2.52,3.18); text(B,'letter','Point & Feather',((x0+x1)/2,y+.13,2.86),.42,pi/2,F_B,.04)
    for x in np.arange(x0,x1+.1,1.43): extr(B,'green',x-.11,x+.11,y-.25,y+.05,0,2.6)
    for i,x in enumerate(np.arange(x0,x1-.2,1.43)):
        if i in (4,5): extr(B,'oakd',x+.11,x+1.32,y-1.2,y-1.12,0,2.5); continue
        extr(B,'green',x+.2,x+1.22,y,y+.03,.14,.66); quad(B,'pane',(x+.11,y-.1,.8),(x+1.32,y-.1,.8),(x+1.32,y-.1,2.52),(x+.11,y-.1,2.52))
        for q in (1,2,3): extr(B,'green',x+.11+q*.3-.012,x+.11+q*.3+.012,y-.12,y-.08,.8,2.52)
        for q in (1.37,1.94): extr(B,'green',x+.11,x+1.32,y-.12,y-.08,q-.012,q+.012)
    extr(B,'oakd',x0,x1,y-5.0,y-4.9,0,3.18,seg=2); 
    for x in np.arange(x0+.3,x1-1,1.7): 
        extr(B,'backlit',x+.1,x+1.4,y-4.88,y-4.86,1.2,2.5); [bottles(B,x+.1,x+1.4,y-4.72,z,1) for z in (1.2,1.65,2.1)]; [extr(B,'oakd',x,x+1.5,y-4.9,y-4.6,z-.03,z) for z in (1.2,1.65,2.1,2.52)]
    extr(B,'oakd',x0+1,x1-1,y-3.6,y-3.0,0,1.08,seg=2); extr(B,'oak',x0+.9,x1-.9,y-3.7,y-2.9,1.08,1.13)
    for x in np.arange(x0+1.6,x1-1.2,1.05): prop('bar_chair_round_01',x,y-2.45,0,rg.random()*6,1)
    for x in (x0+.75,x0+4.9,x1-4.9,x1-.75): lathe(B,'brass',[(.02,.0),(.09,.05),(.09,.28),(.02,.34)],x,y+.16,2.05,10); lathe(B,'oval',[(.075,.07),(.075,.26)],x,y+.16,2.05,10)
    for x,yy in ((-34.6,-17.6),(-31.4,-17.2),(-25.6,-17.5)): 
        lathe(B,'oakd',[(.40,0),(.40,.035),(0,.035)],x,yy,.72,20); post(B,'blk',x,yy,0,.72,.035,8); lathe(B,'blk',[(.26,0),(.26,.015),(0,.02)],x,yy,0,16); [prop('dining_chair_02',x+.66*math.cos(a),yy+.66*math.sin(a),0,a-pi/2+rg.uniform(-.3,.3),1) for a in (rg.uniform(-.4,.6),rg.uniform(2.6,3.6))]; lathe(B,'bottle1',[(.036,0),(.042,.15)],x+.12,yy,.755,10)
def guest(B):                                                                   # port, aft: a long curved counter
    c=(-24,17.5); arcbox(B,'ash',c,10.6,11.2,0,1.05,pi+.62,2*pi-.62,.4,skip='b'); arcbox(B,'marble',c,10.4,11.35,1.05,1.10,pi+.60,2*pi-.60,.4); arcbox(B,'edge',c,11.2,11.22,.10,.13,pi+.62,2*pi-.62,.4,skip='tbie')
    for a in np.linspace(pi+.66,2*pi-.66,70): post(B,'oakd',c[0]+11.22*math.cos(a),c[1]+11.22*math.sin(a),.16,1.0,.018,5)
    arcbox(B,'cream2',c,5.2,5.4,0,D6-.42,pi+.15,2*pi-.15,.5,skip='tb'); 
    for k,a in enumerate(np.linspace(pi+.5,2*pi-.5,7)): x,y=c[0]+10.8*math.cos(a),c[1]+10.8*math.sin(a); B0=Bag(); extr(B0,'dark',-.28,.28,-.01,.01,.12,.44); extr(B0,'dark',-.03,.03,-.02,.02,0,.14); extr(B0,'dark',-.12,.12,-.08,.08,0,.012); extr(B0,'scr1',-.26,.26,.011,.013,.14,.42); ca,sa=math.cos(a+pi/2),math.sin(a+pi/2); B.merge(B0,lambda V:np.c_[V[:,0]*ca-V[:,1]*sa+x,V[:,0]*sa+V[:,1]*ca+y,V[:,2]+1.1])
    text(B,'letter','Guest Services',(-24,12.0,2.3),.42,-pi/2,F_M,.05); extr(B,'oakd',-28.5,-19.5,12.03,12.12,.0,3.18,seg=2)
    for x,y in ((-29.5,1.2),(-19.6,1.5)): prop('sofa_03',x,y,0,pi if x<-25 else pi+.1,1,tint='blue'); prop('modern_coffee_table_01',x,y-1.25,0,pi/2,1)
def pizza(B):                                                                   # port, forward: Sorrento's
    x0,x1,y=28.2,37.4,5.2
    extr(B,'red',x0,x1,y,y+.25,2.45,3.18); text(B,'letter',"Sorrento's",((x0+x1)/2,y-.02,2.83),.46,-pi/2,F_B,.05)
    extr(B,'wht',x0,x1,PORT-.4,PORT-.2,0,3.18,seg=2); B.add('terra',[(x0+3.2+1.5*math.cos(a),PORT-.42,1.0+1.25*math.sin(a)) for a in np.linspace(0,pi,20)],[tuple(range(20))[::-1]]); B.add('bottle1',[(x0+3.2+.62*math.cos(a),PORT-.44,1.05+.42*math.sin(a)) for a in np.linspace(0,pi,14)],[tuple(range(14))[::-1]])
    extr(B,'terra',x0+.4,x1-.6,y+.5,y+1.2,0,.98,seg=2); extr(B,'marble',x0+.3,x1-.5,y+.4,y+1.3,.98,1.03); extr(B,'pane',x0+1,x1-2,y+.45,y+.47,1.03,1.45)
    for x in np.arange(x0+1.3,x1-2.2,.46): lathe(B,'sand',[(.18,0),(.19,.018),(.165,.02),(.001,.02)],x,y+.85,1.04,16); lathe(B,'terra',[(.16,.021),(.001,.022)],x,y+.85,1.04,14); [lathe(B,['red','leafy','wht'][int(rg.integers(3))],[(.018,.024),(.001,.026)],x+rg.uniform(-.1,.1),y+.85+rg.uniform(-.1,.1),1.04,6) for _ in range(6)]
    for i in range(3): extr(B,'dark',x0+5.6+i*1.1,x0+6.55+i*1.1,PORT-.46,PORT-.42,1.7,2.8); [extr(B,'letter',x0+5.7+i*1.1,x0+5.7+i*1.1+rg.uniform(.35,.7),PORT-.465,PORT-.461,2.66-j*.12,2.685-j*.12) for j in range(7)]
    for x in (x0,x1): extr(B,'red',x-.12,x+.12,y,y+.25,0,3.18)
    for x in np.arange(x0+1.2,x1-.6,1.9): post(B,'blk',x,y+.9,2.0,3.18,.007,5); lathe(B,'red',[(.03,.24),(.07,.2),(.19,.02),(.195,0)],x,y+.9,1.8,16); lathe(B,'oval',[(.18,.01),(.001,.01)],x,y+.9,1.8,12)
    for x,yy in ((30,2.4),(33.2,2.0),(36,2.9)): 
        lathe(B,'marble',[(.42,0),(.42,.03),(0,.03)],x,yy,.72,20); post(B,'blk',x,yy,0,.72,.035,8); lathe(B,'blk',[(.26,0),(.26,.015),(0,.02)],x,yy,0,16); [prop('dining_chair_02',x+.7*math.cos(a),yy+.7*math.sin(a),0,a-pi/2+rg.uniform(-.3,.3),1) for a in (rg.uniform(-.5,.5),rg.uniform(1.4,2.2),rg.uniform(3,3.8))]; lathe(B,'potw',[(.13,0),(.15,.012),(0,.012)],x+.1,yy,.75,16); lathe(B,'terra',[(.11,.014),(0,.02)],x+.1,yy,.75,12)
def shops(B):
    shopfront(B,20.6,27.6,-20.6,-1,0,3.18,'navy','Perfume',F_R,size=.36); shopfront(B,28.6,36.6,-20.6,-1,0,3.18,'dark','Spotlight Karaoke',F_S,size=.32,back='navy')
    # the free-standing island forward
    c=rrect(22.4,29.4,-11.2,-7.2,1.0); plate(B,'ash',c,.12,2); wall(B,'ash',c,0,.12,.5); plate(B,'fascia',c,2.75,2); plate(B,'fascia',c,2.5,2,up=False); wall(B,'fascia',c,2.5,2.75,.4); wall(B,'edge',c.buffer(-.04),2.49,2.5,.4); text(B,'letter','Gifts',(25.9,-11.24,2.62),.17,-pi/2,F_S,.03); text(B,'letter','Gifts',(25.9,-7.16,2.62),.17,pi/2,F_S,.03)
    for x in (23.4,25.9,28.4):
        post(B,'steel',x,-9.2,.12,2.5,.05,10)
        for z in (.5,.95,1.4,1.85): extr(B,'oak',x-.85,x+.85,-9.75,-8.65,z-.03,z); goods(B,x-.8,x+.8,-9.7,z,1); goods(B,x-.8,x+.8,-8.7,z,-1)
    # deck 6, starboard: four fronts behind the gallery
    for i,(a,b,f,s,ff,st) in enumerate(((-30,-21,'dark','Schooner Bar',F_R,'bar'),(-20,-10.4,'cream2','Jewelry',F_R,'glass'),(-9.4,1.4,'teal','Swimwear',F_S,'glass'),(2.4,13,'dark','Dueling Pianos',F_R,'piano'),(14,25,'navy','Boleros',F_S,'bar'))): shopfront(B,a,b,-22.3,-1,D6,CG-D6,f,s,ff,style=st,size=.30,back=['oakd','cream2','ash','oakd','cream2'][i])
def cafe(B):                                                                    # Pearl Café, deck 6, port forward, on the window
    z=D6
    for i,x in enumerate(np.arange(10.6,25.5,2.15)): 
        k=.12*math.sin(i*1.7); prop('mid_century_lounge_chair',x,11.0+k,z,pi+rg.uniform(-.35,.35),.92,tint='grey'); prop('Ottoman_01',x+.05,12.15+k*.5,z,rg.uniform(-.2,.2),.72,tint='grey')
        if i%2==0: prop('side_table_tall_01',x+1.02,11.2,z,0,.75); lathe(B,'potw',[(.034,0),(.044,.10)],x+1.02,11.2,z+.575,8)
    for x,y in ((13.2,7.6),(17.0,6.4),(20.6,8.0)): 
        prop('coffee_table_round_01',x,y,z,rg.random()*6,.62); lathe(B,'potw',[(.034,0),(.044,.10)],x+.12,y+.1,z+.305,8); lathe(B,'potw',[(.09,0),(.11,.012),(0,.012)],x-.12,y-.05,z+.305,12)
        for a in (rg.uniform(0,.6),rg.uniform(2,2.7),rg.uniform(4,4.8)): prop('modern_arm_chair_01',x+1.08*math.cos(a),y+1.08*math.sin(a),z,a+pi/2+pi+rg.uniform(-.25,.25),.92,tint=['sand','grey','blue'][int(rg.integers(3))])
    # slatted wall, the wavy lit band, the sign, the counter
    extr(B,'oakd',28.0,28.2,1.5,PORT,z,CG,seg=2); [extr(B,'oak',27.93,28.0,y,y+.06,z,CG-.1) for y in np.arange(1.6,PORT-.1,.14)]
    P=[(27.86,y,z+2.25+.13*math.sin(y*1.1)) for y in np.linspace(1.6,PORT-.2,40)]; tube(B,'cream2',P,.09,8); tube(B,'ledwarm',[(p[0]-.02,p[1],p[2]-.10) for p in P],.018,5); text(B,'letter','Pearl Café',(27.85,7.4,z+1.75),.42,pi,F_M,.05)
    extr(B,'ash',25.7,26.4,4.4,10.6,z,z+1.0,seg=2); extr(B,'marble',25.6,26.5,4.3,10.7,z+1.0,z+1.05); extr(B,'pane',25.7,26.2,6.2,8.8,z+1.05,z+1.42); extr(B,'steel',27.2,27.8,5,5.8,z+1.0,z+1.5); extr(B,'ash',27.1,27.92,3.6,11.4,z,z+1.0)
    for y in np.arange(6.4,8.7,.19): lathe(B,['terra','sand','yellow','pink'][int(rg.integers(4))],[(.055,0),(.06,.03),(.03,.055),(0,.06)],25.95,y,z+1.06,8)
    # a school of polished discs in the air
    r=np.random.default_rng(4)
    for i in range(230):
        t=r.random(); a=t*7+r.normal(0,.35); rad=1.0+1.5*t+r.normal(0,.28); c=np.array([15.2+rad*math.cos(a)*1.5,3.9+rad*math.sin(a)*.8,z+2.0+.75*math.sin(t*5)+r.normal(0,.12)]); s=r.uniform(.035,.085); n=np.array([math.cos(a+1.4),math.sin(a+1.4),r.normal(0,.5)]); n/=np.linalg.norm(n); u=np.cross(n,[0,0,1]); u/=np.linalg.norm(u); v=np.cross(n,u); B.add('mir' if i%3 else 'bronze',[c+u*s*math.cos(q)+v*s*math.sin(q) for q in np.linspace(0,2*pi,10,endpoint=False)],[tuple(range(10)),tuple(range(10))[::-1]])
def lounge(B):                                                                  # deck 6, port aft: dark, with the game on
    z=D6; extr(B,'oakd',-30.2,-30.0,-1.2,PORT,z,CG,seg=2); [extr(B,'oak',-30.0,-29.94,y,y+.06,z,CG-.1) for y in np.arange(-1.1,PORT-.1,.16)]
    for y in (1.6,5.4,9.2): extr(B,'dark',-29.94,-29.86,y,y+3.2,z+1.0,z+2.85); show(B,(-29.85,y+1.6,z+1.05),3.1,1.75,0,int(y*10))
    extr(B,'dark',-12.6,-12.45,8.4,12.4,z,z+2.9); show(B,(-12.62,10.4,z+1.0),3.6,1.7,pi,5)
    for x,y,a in ((-26.4,3.2,-pi/2),(-26.4,7.6,-pi/2),(-22.0,5.4,-pi/2),(-21.6,10.4,-pi/2)): prop('sofa_03',x,y,z,a+pi,1,tint='teal' if x<-24 else 'terra'); prop('modern_coffee_table_01',x-1.35,y,z,0,1)
    for x,y in ((-17.2,2.4),(-16.6,7.2)): 
        prop('coffee_table_round_01',x,y,z,0,.62); [prop('modern_arm_chair_01',x+1.1*math.cos(a),y+1.1*math.sin(a),z,a+pi/2+pi,.92,tint='terra') for a in (.4,2.6,4.6)]
def gallery(B):                                                                 # deck 6 along the rail, starboard
    z=D6
    for x,y,a in ((-8.4,-17.4,0),(7.6,-17.6,0),(16.4,-18.6,0),(-17.6,-18.4,0)): prop('sofa_02',x,y,z,a+pi,1,tint='sand' if x>0 else 'blue'); prop('modern_coffee_table_01',x,y+1.15,z,pi/2,.8)
def pots(B):
    def pot(x,y,z,r,h,m,p,s,v=0): lathe(B,m,[(r*.72,0),(r,h*.9),(r,h),(r*.9,h),(r*.88,h*.88)],x,y,z,20); lathe(B,'soil',[(r*.88,h*.88),(0,h*.9)],x,y,z,16); prop(p,x,y,z+h*.88,rg.random()*6,s,v=v)
    for x,y,z,r,h,m,p,s,v in ((9.6,5.4,0,.42,.62,'potw','pachira_aquatica_01',1.0,0),(10.9,6.6,0,.34,.5,'potw','calathea_orbifolia_01',1.1,1),(-9.9,4.2,0,.40,.7,'potb','pachira_aquatica_01',1.0,1),(12.6,-13.2,0,.42,.62,'potw','pachira_aquatica_01',1.05,2),(-12.4,-13.4,0,.36,.55,'potb','calathea_orbifolia_01',1.25,2),(19.4,-2.0,0,.42,.62,'potw','pachira_aquatica_01',1.0,3),(-19.2,-2.2,0,.42,.62,'potb','calathea_orbifolia_01',1.3,0),(24.2,12.2,0,.4,.6,'potw','pachira_aquatica_01',1.05,1),(14.2,12.3,0,.4,.6,'potw','pachira_aquatica_01',.95,0),(9.7,12.3,D6,.38,.55,'potb','pachira_aquatica_01',.85,2),(26.9,2.4,D6,.38,.55,'potb','pachira_aquatica_01',.85,3),(-10.2,11.9,D6,.38,.55,'potw','calathea_orbifolia_01',1.3,3),(-28.9,-.4,D6,.38,.55,'potb','pachira_aquatica_01',.85,0),(1.6,-18.4,D6,.38,.55,'potw','calathea_orbifolia_01',1.3,1),(-14.0,-16.9,D6,.36,.5,'potb','pachira_aquatica_01',.8,1),(33.6,-15.8,0,.42,.62,'potw','pachira_aquatica_01',1.0,2),(-33.2,-3.8,0,.42,.62,'potb','pachira_aquatica_01',1.0,3)): pot(x,y,z,r,h,m,p,s,v)
    # low planted troughs round the foot of the shell: long forward, short aft
    for a0,a1,m in ((-.42,.95,'potb'),(pi-.55,pi+.22,'potb')):
        arcbox(B,m,(0,0),7.25,7.95,0,.46,a0,a1,.3,skip='b'); arcbox(B,'soil',(0,0),7.31,7.89,.38,.42,a0+.01,a1-.01,.4,skip='boie')
        for a in np.arange(a0+.06,a1-.04,.072): prop(['calathea_orbifolia_01','fern_02','calathea_orbifolia_01'][int(rg.integers(3))],7.6*math.cos(a)+rg.uniform(-.1,.1),7.6*math.sin(a)+rg.uniform(-.1,.1),.40,rg.random()*6,rg.uniform(.62,.95),v=int(rg.integers(4)))
    # seats by the deck 5 window, forward
    for x,y,a in ((15.6,5.4,0),(20.8,5.8,0)): prop('sofa_03',x,y,0,a+pi,1,tint='sand'); prop('modern_coffee_table_01',x,y+1.5,0,pi/2,1); prop('modern_arm_chair_01',x-1.2,y+2.9,0,.2,.95,tint='teal'); prop('modern_arm_chair_01',x+1.1,y+2.8,0,-.3,.95,tint='teal')
    # deck plans, queue posts, bins
    guide(B,-10.6,-15.4,.5); guide(B,18.6,-14.8,-2.6)
    for x in (-21.5,-22.9,-24.3,-25.7): lathe(B,'brass',[(.15,0),(.15,.02),(.025,.03),(.025,.92),(.04,.95),(0,.98)],x,4.3,0,14)
    for a in (-21.5,-22.9,-24.3): tube(B,'navy',[(a-1.4*t,4.3,.88-.16*math.sin(pi*t)) for t in np.linspace(0,1,9)],.022,6)
    for x,y in ((11.6,-15.9),(-22.6,-2.0)): lathe(B,'blk',[(.19,0),(.19,.78),(.17,.8),(.09,.8)],x,y,0,18)
def show(B,at,w,h,face,seed=0):
    """a screen with the sea on it: bands of water in the evening, drawn"""
    c,s=math.cos(face),math.sin(face); P=lambda a,z,d:(at[0]-s*a+c*d,at[1]+c*a+s*d,at[2]+z); r=np.random.default_rng(seed); cols=['sc0','sc1','sc2','sc3','sc4','sc5']
    B.add('sc0',[P(-w/2,0,.002),P(w/2,0,.002),P(w/2,h,.002),P(-w/2,h,.002)],[(0,1,2,3)]); R_=min(w,h)*.13; B.add('sc6',[P(w*.16+R_*math.cos(a),h*.70+R_*math.sin(a),.004) for a in np.linspace(0,2*pi,28,endpoint=False)],[tuple(range(28))])
    for k in range(1,6):
        X=np.linspace(-w/2,w/2,25); top=h*(.64-.115*k)+h*.035*np.sin(X*(5.2/w)*(1+.22*k)+r.uniform(0,6))+h*.012*np.sin(X*(13/w)+k*2); B.add(cols[k],[P(x,0,.004+k*.002) for x in X]+[P(x,z,.004+k*.002) for x,z in zip(X,top)],[(i,i+1,26+i,25+i) for i in range(24)])
def guide(B,x,y,a,z=0):
    """a standing plan of the two decks, with what is where"""
    f=a+pi/2; B0=Bag(); extr(B0,'dark',-.42,.42,-.05,.05,0,2.02); B.merge(B0,lambda V:np.c_[V[:,0]*math.cos(a)-V[:,1]*math.sin(a)+x,V[:,0]*math.sin(a)+V[:,1]*math.cos(a)+y,V[:,2]+z]); n=np.array([math.cos(f),math.sin(f)])
    for sg in (1,-1):
        q=(x+n[0]*.053*sg,y+n[1]*.053*sg,z+1.42); show(B,q,.76,.52,f+(0 if sg>0 else pi),7+int(sg)); ff=f+(0 if sg>0 else pi)
        for i,(t,h) in enumerate((('6',.13),('Pearl Café',.066),('Dueling Pianos',.066),('Schooner Bar',.066),('5',.13),('1400 Lobby Bar',.066),('Point & Feather',.066),("Sorrento's",.066))): text(B,'letter',t,(x+n[0]*.056*sg,y+n[1]*.056*sg,z+(1.24,1.09,.98,.87,.68,.53,.42,.31)[i]),h,ff,F_M,.006)
def island(B,x,y,m,seed=0):
    """a round bench with a garden in the middle"""
    r=np.random.default_rng(seed); lathe(B,'oakd',[(1.40,0),(1.40,.13)],x,y,0,48); lathe(B,m,[(1.40,.13),(1.52,.15),(1.56,.22),(1.56,.38),(1.50,.445),(1.36,.46),(1.10,.45)],x,y,0,48); lathe(B,m,[(1.10,.45),(1.14,.52),(1.09,.82),(1.02,.88),(.95,.84),(.95,.4)],x,y,0,48); lathe(B,'soil',[(.95,.76),(0,.80)],x,y,0,24); lathe(B,'ledwarm',[(1.405,.03),(1.405,.05)],x,y,0,48)
    prop('pachira_aquatica_01',x,y,.74,r.random()*6,1.25,v=int(r.integers(4)))
    for a in np.arange(0,2*pi,.62): q=r.uniform(.5,.76); prop(['calathea_orbifolia_01','fern_02'][int(r.integers(2))],x+q*math.cos(a),y+q*math.sin(a),.76,r.random()*6,r.uniform(.7,1.0),v=int(r.integers(4)))
def plaza(B):
    island(B,16.9,-6.4,'teal',1); island(B,34.2,-9.2,'sand',2); island(B,-20.6,-9.2,'terra',3); island(B,-20.4,-4.0,'sand',4)
    for x,y,a,t in ((30.2,-2.0,.3,'teal'),(24.6,-1.8,2.9,'sand')): prop('modern_coffee_table_01',x,y,0,a,1); [prop('modern_arm_chair_01',x+1.15*math.cos(b),y+1.15*math.sin(b),0,b+pi/2+pi,.95,tint=t) for b in (a+.5,a+1.8,a+3.6,a+4.9)]
    for x,y,a,t in ((-26.4,-2.2,.4,'blue'),(-31.8,-1.4,1.4,'sand')): prop('coffee_table_round_01',x,y,0,a,.7); [prop('modern_arm_chair_01',x+1.15*math.cos(b),y+1.15*math.sin(b),0,b+pi/2+pi,.95,tint=t) for b in (a,a+2.1,a+4.2)]
    for x,y,p,s in ((36.2,-13.2,'pachira_aquatica_01',1.1),(36.2,-5.2,'pachira_aquatica_01',1.0),(-35.9,-3.4,'pachira_aquatica_01',1.1),(-15.6,-5.0,'pachira_aquatica_01',1.0)): lathe(B,'potw',[(.34,0),(.46,.52),(.46,.62),(.40,.62),(.39,.5)],x,y,0,24); lathe(B,'soil',[(.39,.54),(0,.55)],x,y,0,16); prop(p,x,y,.54,x,s,v=int(abs(x))%4)
def build(): 
    B=Bag(); pearl(B); stair(B); shell(B); columns(B); arcstair(B,(-29.6,-9.05),2.6,4.3,-.55,-.55+3.5,0,D6); bar(B); escalators(B); coffee(B); pub(B); guest(B); pizza(B); shops(B); cafe(B); lounge(B); gallery(B); pots(B); plaza(B); return B
if __name__=='__main__':
    clear(); B=build(); print('tris',B.tris(),'props',len(PROPS)); D={}
    for (m,s),d in B.m.items(): D[m]=D.get(m,0)+sum(len(f)-2 for f in d['F'])
    print(sorted(D.items(),key=lambda q:-q[1])[:40])
