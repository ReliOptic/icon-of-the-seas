# Surfside, deck 7, noon: a street open to the sky with cabins on both sides, the carousel in the middle, the splash pad and the sea at the end. x to the bow; the wake is at -x
from deck import *
import dine
rk.TINT.update(cushc='d2694a',cushb='2f7f96',cushs='e2b04a')
R=dict(fill=[('8a5c3a',.20,-26,31,9.4+.08,9.4+3.0,.006),('8a5c3a',.20,-26,31,-9.4-3.0,-9.4-.08,.006)],sign=('fff3dc',9.),sea=-20.5,ps=700.,atlas=2048,blur=.35,vl=VLB|{'letter','horse','horseb','horsec','mane','gold'},
 dens={'*':.4,'surfA':.7,'surfB':.7,'surfC':.7,'pooltl':1.0,'copes':1.3,'facade':.35,'bwall':.3,'bfloor':.3,'white':.35,'marble':.8,'oak':.5,'deckm':.8,'canop':.5,'canop2':.5,'shw':.5},
 grid=dict(o=[-30,-9.6,1.0],d=[2.4,2.4,2.6],n=[26,9,2]),nav=dict(lo=(-31,-10),hi=(31,10),c=.2,layers=[(1.4,-.05)],floors={'surfA','surfB','surfC','teakd'},start=(12.5,-.4),body=.25,k=60.))
use(surfA=('tex','58b0c4',.7,dict(t='rubber')),surfB=('tex','f0cf8e',.7,dict(t='rubber')),surfC=('tex','e8806a',.7,dict(t='rubber')),canop=('paint','f7f2e6',.7),canop2=('paint','e0633f',.7),horse=('paint','f6f0e4',.25),horseb=('paint','3f8fb8',.25),horsec=('paint','d9574a',.25),mane=('paint','c98a3a',.4),gold=('metal','e8bc5a',.2),deckm=('paint','c79a63',.35),coralp=('paint','e8694a',.3),aquap=('paint','36a6bb',.3),sunp=('paint','f2b838',.3),limep=('paint','8cc152',.3),pinkp=('paint','e88aa8',.3),bluep=('paint','2f6fb8',.3),shw=('paint','f3ead8',.6),jet=('water','dff4fa',.03),aw1=('paint','e8694a',.85),aw2=('paint','2f8fa4',.85),aw3=('paint','f0b43c',.85))
VLB|={'coralp','aquap','sunp','limep','pinkp','bluep','aw1','aw2','aw3','jet'}; R['vl']|=VLB
W2=9.4
def horse(m,mm,seed):
    """a carousel horse caught in mid leap"""
    b=Bag(); r=np.random.default_rng(seed)
    body=spline([(-.52,0,1.02),(-.36,0,1.06),(-.05,0,1.0),(.28,0,1.04),(.46,0,1.16)],4); rad=np.interp(np.linspace(0,1,len(body)),[0,.18,.5,.82,1],[.08,.19,.185,.20,.12]); loft(b,m,body,rad,14,.86)
    neck=spline([(.40,0,1.12),(.58,0,1.40),(.70,0,1.62),(.78,0,1.74)],4); loft(b,m,neck,np.interp(np.linspace(0,1,len(neck)),[0,1],[.155,.085]),12,.72)
    head=spline([(.70,0,1.76),(.84,0,1.72),(.98,0,1.58),(1.05,0,1.50)],3); loft(b,m,head,np.interp(np.linspace(0,1,len(head)),[0,.35,1],[.085,.098,.052]),12,.72)
    for s in (-1,1): lathe(b,m,[(.028,0),(.022,.05),(0,.10)],.73,s*.05,1.80,8)
    for i in range(9): t=i/8; p=np.array(neck[int(t*(len(neck)-1))]); sphere(b,mm,p+[-.09+.02*t,0,.06],.062-.02*t,8)
    tl=spline([(-.52,0,1.06),(-.68,0,1.10),(-.80,0,.92),(-.84,0,.66)],4); loft(b,mm,tl,np.interp(np.linspace(0,1,len(tl)),[0,.5,1],[.04,.075,.02]),8,.7)
    for x,s,k in ((.34,-1,1),(.34,1,.7),(-.40,-1,-1),(-.40,1,-.8)):
        q=[(x,s*.11,.96),(x+.24*k,s*.13,.72),(x+(.10 if k>0 else -.36*abs(k)),s*.13,.50),(x+(.02 if k>0 else -.52*abs(k)),s*.13,.36)]; c=spline(q,4); loft(b,m,c,np.interp(np.linspace(0,1,len(c)),[0,.35,1],[.095,.055,.035]),9); lathe(b,'blk',[(.05,-.05),(.042,.03),(0,.03)],*c[-1],8)
    sc=['coralp','aquap','sunp','bluep'][seed%4]; loft(b,sc,spline([(-.24,0,1.045),(0,0,1.02),(.20,0,1.05)],3),[.203]*len(spline([(-.24,0,1.045),(0,0,1.02),(.20,0,1.05)],3)),14,.90); loft(b,'gold',[(-.22,0,1.16),(-.05,0,1.19),(.12,0,1.17)],[.10,.12,.10],10,.95); loft(b,sc,[(.42,0,1.18),(.45,0,1.21)],[.172,.168],12,.75)
    return b
def loft(B,m,C,rad,n=12,flat=1.):
    C=np.array(C,float); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; V=[]; k=len(C)
    for p,t,r in zip(C,T,rad): a=np.array([0,1.,0]); b=np.cross(t,a); b/=np.linalg.norm(b)+1e-9; V+=[p+r*(flat*math.cos(q)*a+math.sin(q)*b) for q in np.linspace(0,2*pi,n,endpoint=False)]
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]+[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))]; B.add(m,V,F,None,True)
def carousel(B,cx,cy):
    RR=5.2; lathe(B,'deckm',[(RR,0),(RR,.26),(0,.26)],cx,cy,0,56); lathe(B,'gold',[(RR+.02,.20),(RR+.02,.265),(RR-.05,.265)],cx,cy,0,56); lathe(B,'bulb',[(RR+.022,.11),(RR+.022,.14)],cx,cy,0,56)
    lathe(B,'canop',[(1.15,.26),(1.15,3.4)],cx,cy,0,12)
    for i in range(12):
        a=2*pi*(i+.5)/12; k=Bag(); G(k,'gold',1.13,1.17,-.27,.27,.55,.60); G(k,'gold',1.13,1.17,-.27,.27,2.75,2.80); G(k,'mir',1.135,1.15,-.24,.24,.62,2.73); at(B,k,cx,cy,0,a)
    n=16; h0,h1,ap=3.55,4.05,6.0
    for i in range(n):                                                      # the roof in sixteen swagged panels
        a0,a1=2*pi*i/n,2*pi*(i+1)/n; m=['canop','canop2'][i%2]; V=[];q=6;w=5
        for j in range(q+1):
            t=j/q; rr=lerp(RR+.45,.25,t); zz=lerp(h1,ap,t**.82)
            for k in range(w+1): s=k/w; a=lerp(a0,a1,s); V.append((cx+rr*math.cos(a),cy+rr*math.sin(a),zz-.10*math.sin(pi*s)*math.sin(pi*t)))
        F=[(j*(w+1)+k,j*(w+1)+k+1,(j+1)*(w+1)+k+1,(j+1)*(w+1)+k) for j in range(q) for k in range(w)]; B.add(m,V,F,None,True); B.add('canop',[(x,y,z-.02) for x,y,z in V],[f[::-1] for f in F],None,True)
        V=[]                                                               # rounding boards with a scalloped edge
        for k in range(9): s=k/8; a=lerp(a0,a1,s); rr=RR+.46; V+=[(cx+rr*math.cos(a),cy+rr*math.sin(a),h0-.20*math.sin(pi*s)),(cx+rr*math.cos(a),cy+rr*math.sin(a),h1+.03)]
        B.add(['coralp','aquap','sunp','bluep'][i%4],V,[(2*k,2*k+2,2*k+3,2*k+1) for k in range(8)]+[(2*k,2*k+1,2*k+3,2*k+2) for k in range(8)]); a=(a0+a1)/2; lathe(B,'gold',[(.0,-.02),(.2,0),(.22,.02),(.16,.03)],0,0,0,8) if 0 else None; sphere(B,'mir',(cx+(RR+.44)*math.cos(a),cy+(RR+.44)*math.sin(a),h0+.24),.13,10,1.5)
        for s in (.12,.37,.63,.88): a=lerp(a0,a1,s); sphere(B,'bulb',(cx+(RR+.50)*math.cos(a),cy+(RR+.50)*math.sin(a),h1-.04),.036,6)
        for t in (.2,.4,.6,.8): sphere(B,'bulb',(cx+lerp(RR+.45,.25,t)*math.cos(a0),cy+lerp(RR+.45,.25,t)*math.sin(a0),lerp(h1,ap,t**.82)+.02),.03,6)
    lathe(B,'gold',[(.30,ap-.1),(.34,ap+.05),(.10,ap+.2),(.16,ap+.42),(0,ap+.9)],cx,cy,0,16); lathe(B,'canop',[(RR+.4,h0+.05),(1.15,h0+.35)],cx,cy,0,32)
    pal=[('horse','mane'),('horseb','horse'),('horsec','horse'),('horse','horsec')]
    for ring,(rr,m) in enumerate(((2.3,7),(3.35,10),(4.45,14))):
        for i in range(m):
            a=2*pi*(i+.5*ring)/m; dz=.16*math.sin(a*3+ring*2)+.10; x,y=cx+rr*math.cos(a),cy+rr*math.sin(a); post(B,'gold',x,y,.26,h0+.3,.024,8)
            if ring==1 and i in (2,7):                                      # a bench for those who don't ride
                k=Bag(); rbox(k,'coralp',-.5,.5,-.24,.24,.18,.52,.05,2); rbox(k,'coralp',-.5,.5,.20,.30,.50,1.1,.05,2); [lathe(k,'gold',[(.0,0),(.12,.02),(.0,.04)],q,-.25,.35,10) for q in (-.3,.3)]; at(B,k,x,y,.26,a-pi/2); continue
            A,Mn=pal[(i+ring)%4]; at(B,horse(A,Mn,i+ring*3),x,y,.26+dz-.16,a+pi/2)
def build():
    PROPS.clear(); DL.clear(); B=Bag(); r=np.random.default_rng(4)
    D=box(-31,-W2,31,W2); SPL=smooth_poly([(-28.5,-6.6),(-20,-7.4),(-12.6,-6.4),(-11.0,-1.6),(-13.4,2.4),(-20.0,3.6),(-28,2.6),(-29.6,-2)]); INF=box(-31,-3.4,-29.2,3.4)
    path=LineString(spline([(32,-1.2),(20,.8),(9.6,-6.6),(1,-7.0),(-8,-4.0),(-13,4.8),(-22,6.0),(-32,5.4)],9)).buffer(1.5); dots=unary_union([Point(a,b).buffer(c) for a,b,c in ((14,-5.6,1.0),(17.6,5.2,1.3),(24.4,-4.6,1.1),(-3.6,6.6,.9),(9.4,6.2,1.0),(27.4,4.6,.9),(-8.4,1.2,1.1),(12.2,2.6,.5),(20.6,-2.0,.6),(-25.0,7.2,.7))]); S_=path.union(dots).difference(SPL.buffer(.42)); rim=S_.buffer(.26).difference(S_)
    car=Point(2.2,0).buffer(5.1); base=D.difference(SPL.buffer(.40)).difference(car); plate(B,'surfB',S_.difference(car),0,1.2); plate(B,'surfC',rim.difference(car).difference(SPL.buffer(.42)),0,.9); plate(B,'surfA',base.difference(S_.buffer(.26)),0,1.5)
    # splash pad: ankle-deep water over a bright floor, things that pour and spray
    pool(B,SPL,0,.16,-.035,rim=.4); carousel(B,2.2,0)
    def spray(x,y,z,dx,dy,up,n=1,m='jet',L=1.1):
        c=[(x+dx*t*L,y+dy*t*L,z+up*t-4.9*(t*L*.62)**2) for t in np.linspace(0,1,9)]; c=[p for p in c if p[2]>-.05]; tube(B,m,c,np.interp(np.linspace(0,1,len(c)),[0,1],[.018,.05]) if 0 else .024,6)
    for i,(x,y,c1,c2) in enumerate(((-15.6,-3.2,'coralp','sunp'),(-23.8,-3.8,'aquap','limep'))):          # mushrooms with a curtain of water
        lathe(B,c2,[(.16,-.16),(.12,.3),(.12,2.3)],x,y,0,14); lathe(B,c1,[(1.25,2.15),(1.30,2.24),(1.05,2.55),(.5,2.78),(0,2.84)],x,y,0,28); lathe(B,'white',[(0,2.3),(1.25,2.15)],x,y,0,28); [sphere(B,'white',(x+rr*math.cos(a),y+rr*math.sin(a),zz),q,10,.45) for a,rr,zz,q in ((.4,.75,2.68,.19),(1.9,.55,2.75,.14),(3.2,.85,2.63,.21),(4.6,.6,2.74,.16),(5.6,.95,2.58,.13))]
        for a in np.linspace(0,2*pi,44)[:-1]: post(B,'jet',x+1.30*math.cos(a),y+1.30*math.sin(a),-.05,2.2,.012,5,x1=x+1.27*math.cos(a),y1=y+1.27*math.sin(a))
    for x,y,c in ((-19.6,-5.6,'sunp'),(-20.6,1.2,'pinkp'),(-26.6,-.4,'coralp')):                        # loops that spray inward
        A=[(x+.0,y+1.1*math.cos(t),1.0+1.05*math.sin(t)) for t in np.linspace(-.9,pi+.9,22)]; tube(B,c,A,.075,10); [post(B,c,x,y+s*1.1*math.cos(.9),-.16,1.0-1.05*math.sin(.9)+.03,.075,10) for s in (1,-1)]
        for t in np.linspace(.2,pi-.2,8): post(B,'jet',x,y+1.02*math.cos(t),.0,1.0+.97*math.sin(t),.011,5,x1=x,y1=y+1.02*math.cos(t)) if 0 else tube(B,'jet',[(x,y+1.02*math.cos(t)*(1-q*.75),(1.0+.97*math.sin(t))*(1-q**2)-.03*q) for q in np.linspace(0,1,6)],.012,5)
    # a climbing frame with a tipping bucket and two small slides
    fx,fy=-19.6,-2.0
    for a in (-1,1):
        for b_ in (-1,1): post(B,'aquap',fx+a*1.15,fy+b_*1.0,-.16,3.3,.075,10)
    G(B,'sunp',fx-1.25,fx+1.25,fy-1.1,fy+1.1,1.12,1.22); lathe(B,'coralp',[(1.9,3.25),(1.9,3.32),(1.1,3.9),(0,4.35)],fx,fy,0,4,sy=.9); lathe(B,'coralp',[(0,4.3),(1.1,3.85),(1.9,3.25)],fx,fy,0,4,sy=.9)
    for q in (1.45,1.7,1.95): [tube(B,'bluep',[(fx-1.15,fy+s*1.0,q),(fx+1.15,fy+s*1.0,q)],.022,6) for s in (-1,1)]
    for s,c in ((1,'limep'),(-1,'pinkp')):
        P=spline([(fx+s*1.2,fy+.3*s,1.22),(fx+s*2.0,fy+.3*s,.95),(fx+s*2.9,fy+.3*s,.32),(fx+s*3.5,fy+.3*s,.08)],5); V=[]; m=9
        for p in P: V+=[(p[0],p[1]+.34*math.cos(w),p[2]+.0+.26*(1-math.sin(w))) for w in np.linspace(0,pi,m)]
        F=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(len(P)-1) for j in range(m-1)]; B.add(c,V,F,None,True); B.add(c,[(v[0],v[1],v[2]-.03) for v in V],[f[::-1] for f in F],None,True)
    post(B,'aquap',fx+.0,fy-2.4,-.16,3.6,.08,10); k=Bag(); lathe(k,'sunp',[(.30,0),(.50,.75),(.46,.75),(.27,.04)],0,0,0,24); lathe(k,'coralp',[(.505,.68),(.52,.72),(.505,.76)],0,0,0,24); M=rotm(.55,0,0); B.merge(k,lambda V:np.asarray(V)@M.T+[fx+.6,fy-2.4,2.85]); tube(B,'aquap',[(fx,fy-2.4,3.4),(fx+.6,fy-2.4,3.6),(fx+.6,fy-2.4,3.3)],.05,8)
    for x,y in ((-13.4,-.4),(-17.4,.9),(-22.4,-6.2),(-27.4,-4.4)): lathe(B,'white',[(.10,-.02),(.10,.01),(0,.012)],x,y,0,12); [tube(B,'jet',[(x+math.cos(a)*q*.45,y+math.sin(a)*q*.45,1.5*q*(1.25-q)*2.0) for q in np.linspace(0,1.22,9)],.014,5) for a in np.linspace(0,6.28,7)[:-1]]
    for x,y,c in ((-12.2,-5.2,'coralp'),(-25.4,1.6,'sunp')): post(B,c,x,y,0,.9,.07,10); k=Bag(); tube(k,c,[(-.25,0,0),(.42,0,.16)],.075,10,cap=True); at(B,k,x,y,.95,1.6 if y<0 else -1.4); d=1 if y<0 else -1; tube(B,'jet',[(x-.1*q*4,y+d*(.4+q*3.6),1.1+1.1*q*2.0-4.9*(q*.92)**2*1.0) for q in np.linspace(0,.86,10)],.016,5)
    # the street's sides: shops below, cabins above
    H=3.3
    for sd in (1,-1): G(B,'facade',-26.02,31,min(sd*(W2-.05),sd*(W2+1.6)),max(sd*(W2-.05),sd*(W2+1.6)),H,H+.64,seg=3)
    shops_=[(1,19.5,30.0,'Surfside Eatery','aw2',F_B,'buffet'),(1,9.5,18.6,'The Lemon Post','aw3',F_S,'bar'),(1,-1.0,8.6,'Sugar Beach','aw1',F_B,'glass'),(1,-10.4,-1.9,'Challenger\u2019s Arcade','aw2',F_B,'arcade'),(-1,20.6,30.0,'Pier 7','aw1',F_B,'pier'),(-1,11.0,19.7,'Surfside Bites','aw3',F_B,'pizza'),(-1,.6,10.1,'Playscape','aw2',F_B,'play'),(-1,-9.4,-.3,'Splashaway Bay','aw1',F_B,'swim')]
    for sd,a0,a1,nm,aw,f,st in shops_:
        shopfront(B,a0,a1,sd*W2,sd,0,H,['oak','white','navyb','coralp'][int(abs(a0))%4],nm,f,st,.42,room=(lambda *a,k=st: dine.room(k,*a)) if st not in ('glass','bar') else None)
        # striped awning
        n=int((a1-a0)/.42); 
        for i in range(n): x0=a0+i*(a1-a0)/n; x1=a0+(i+1)*(a1-a0)/n; V=[(x0,sd*W2,H-.62),(x1,sd*W2,H-.62),(x1,sd*(W2-1.25),H-1.02),(x0,sd*(W2-1.25),H-1.02),(x1,sd*(W2-1.25),H-1.22),(x0,sd*(W2-1.25),H-1.22)] if 0 else None
    for sd in (1,-1): 
        balconies(B,-26,19,sd*W2,sd,H+.62,9,seed=5+sd,lit=.05)
        for x in np.arange(-25,31,6): G(B,'facade',x-.18,x+.18,min(sd*(W2-.02),sd*(W2+.3)),max(sd*(W2-.02),sd*(W2+.3)),0,H)
        G(B,'facade',-26,-10.6,min(sd*W2,sd*(W2+.3)),max(sd*W2,sd*(W2+.3)),0,H,seg=2); m0,m1=(-25.9,-19.2); [quad(B,'mural',*([(p,sd*(W2-.012),.12),(q,sd*(W2-.012),.12),(q,sd*(W2-.012),H-.08),(p,sd*(W2-.012),H-.08)] if sd>0 else [(q,sd*(W2-.012),.12),(p,sd*(W2-.012),.12),(p,sd*(W2-.012),H-.08),(q,sd*(W2-.012),H-.08)]),uv=(u0,0,u1,1)) for p,q,u0,u1 in ((-25.8,-19.22,0,.5),(-18.78,-13.22,.5,.92),(-12.78,-10.7,.0,.16))]
    # candy in the window of the sweet shop, fruit at the lemon bar
    for i in range(46): x=-.4+8.4*r.random(); z=[.9,1.35,1.8][int(r.integers(3))]; lathe(B,'potw',[(.085,0),(.10,.02),(.10,.20),(.07,.24)],x,W2+.55,z,12) if i%2 else sphere(B,['coralp','sunp','limep','pinkp','aquap'][i%5],(x,W2+.52,z+.10),.085,8)
    for x in np.arange(10.4,18,.32): sphere(B,'yellow',(x,W2-.12+r.uniform(-.05,.05),1.20),.04,8,1.15)
    # forward end: the hall you came from
    G(B,'facade',31,32,-W2-1.6,W2+1.6,H,30,seg=3); quad(B,'pane',(31,W2,.05),(31,-W2,.05),(31,-W2,H),(31,W2,H)); [G(B,'mull',30.95,31.05,y-.05,y+.05,0,H) for y in np.linspace(-W2,W2,9)]; text(B,'letter','Surfside',(30.96,0,H+2.0),1.8,pi,F_B,.08); [G(B,['coralp','aquap','sunp','limep','pinkp','bluep'][i%6],30.9,31.0,-8.4+i*1.4,-8.4+(i+1)*1.4,H+.45,H+.65) for i in range(12)]
    # aft: the edge pool against the wake
    P2=box(-31.4,-6.2,-30.0,6.2) if 0 else None
    rail(B,[(-31,W2),(-31,-W2)],0,1.15); 
    # lines of bulbs and flags over the street
    for i,x in enumerate(np.arange(-24,30,6.0)): bulbs(B,(x,-W2+.1,8.6),(x+2.6,W2-.1,8.6),1.1,.62,.05)
    for i,x in enumerate(np.arange(-21,28,6.0)):
        a,b_=np.array([x,W2-.1,7.4]),np.array([x+2.6,-W2+.1,7.4]); L=[a+(b_-a)*t-[0,0,.9*4*t*(1-t)] for t in np.linspace(0,1,40)]; tube(B,'rope',L,.007,4)
        for j in range(0,39,1): p,q=L[j],L[j+1]; m=(p+q)/2-[0,0,.34]; k=['coralp','sunp','aquap','pinkp','limep'][j%5]; B.add(k,[p,q,m],[(0,1,2)]); B.add(k,[p,q,m],[(2,1,0)])
    # places to sit, buggies, balls
    for x,y,s in ((13.6,6.6,1),(16.6,6.9,2),(22.6,6.4,3),(26.2,6.9,4),(14.4,-7.0,5),(17.6,-6.6,6),(23.4,-6.8,7),(26.8,-6.2,8),(-4.6,7.2,9),(-7.4,6.9,10)): table(B,x,y,0,3,seed=s,chair='outdoor_table_chair_set_01' if 0 else 'dining_chair_02',tint=['cushc','cushb','cushs'][s%3]); parasol(B,x,y,0,['canvc','canvb','canvs','canvas'][s%4],1.65,2.45) if s%2 else None
    for i,(x,y,t) in enumerate(((-9.6,-6.9,1.5),(-10.8,-7.0,1.62),(-14.2,5.0,-1.5),(-15.4,5.1,-1.6),(-17.8,5.6,-1.5),(-19.0,5.6,-1.6),(-22.4,5.2,-1.45),(-23.6,5.1,-1.6),(-29.4,6.6,3.1),(-29.4,-7.6,3.2))): lounger(B,x,y+.6*(1 if y>0 else -1),0,t,['cushw','cushb','cushs'][i%3],['cushc','towelb','cushs'][i%3],.76,seed=i)
    for x,y in ((-12.2,6.6),(-20.7,7.2),(-26.0,6.4)): parasol(B,x,y,0,['canvb','canvs','canvc'][int(abs(x))%3],1.7,2.5)
    for x,y in ((29.4,7.6),(29.4,-7.6),(20.0,8.4),(-11.4,8.2),(10.6,-8.4),(-10.2,-8.5),(19.9,-8.6),(9.0,8.5)): pot(B,x,y,0,'pachira_aquatica_01',.40,.60,1.0,m=['potw','coralp','aquap'][int(abs(x))%3],v=int(abs(y))%4)
    for x,y,t,c in ((11.6,5.0,.4,'aquap'),(24.6,-3.4,2.2,'coralp'),(-5.8,4.8,1.2,'bluep')): buggy(B,x,y,t,c)
    for x,y,c,q in ((8.4,-5.2,'coralp',.14),(-9.6,-2.0,'sunp',.16),(19.2,2.6,'aquap',.13),(-10.4,3.4,'pinkp',.12)): sphere(B,c,(x,y,q),q,16); lathe(B,'white',[(q*1.003,-.02),(q*1.003,.02)],x,y,q,16)
    for x,y in ((-12.6,-7.6),(-12.9,-7.3),(-16.2,4.3),(-22.9,4.2)): [rbox(B,['coralp','bluep','limep'][int(abs(x))%3],x+d-.035,x+d+.035,y-.09,y+.09,0,.02,.01,1) for d in (0,.10)]
    return B
def buggy(B,x,y,t,c):
    b=Bag()
    for s in (-.24,.24):
        for u in (-.32,.34): k=Bag(); lathe(k,'blk',[(0,-.02),(.11,-.02),(.115,0),(.11,.02),(0,.02)],0,0,0,16); M=rotm(pi/2,0,0); b.merge(k,(lambda s,u:lambda V:np.asarray(V)@M.T+[u,s,.115])(s,u))
        tube(b,'steel',[(-.32,s,.12),(.10,s,.52),(-.42,s,1.0)],.012,6); tube(b,'steel',[(.34,s,.12),(-.10,s,.62)],.012,6)
    tube(b,'blk',[(-.42,-.24,1.0),(-.47,0,1.02),(-.42,.24,1.0)],.018,6); rbox(b,c,-.16,.26,-.20,.20,.40,.47,.03,2); k=Bag(); rbox(k,c,-.03,.03,-.20,.20,0,.52,.025,2); M=rotm(0,-.45,0); b.merge(k,lambda V:np.asarray(V)@M.T+[-.14,0,.44])
    V=[(-.30+.36*math.cos(a)*1.0,q,.86+.30*math.sin(a)) for a in np.linspace(.15,2.6,9) for q in (-.23,.23)]; b.add(c,V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)],None,True); b.add(c,V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(8)],None,True); rbox(b,'cushs',-.30,.05,-.17,.17,.16,.30,.05,2); at(B,b,x,y,0,t)
def lights():
    world('day',2.6,az=20); sun(74,-150,7.0,(1,.96,.88),.6); seaplane(R['sea'],(.012,.07,.11))
def who():
    L=[['m09','idle',8.2,-1.6,0,170,'white'],['f08','talk',8.9,1.2,0,200,'coral'],['f01','text',8.6,2.0,0,150,'sun'],['m01','listen',8.1,-2.5,0,150,'sky'],['f17','idle',-.6,-6.1,0,80,'mint'],['m14','drink',-3.8,-3.4,0,30,'sun'],['f02','idle',-10.4,-4.2,0,200,'rose'],['m08','talk',-10.0,-.6,0,190,'white'],['f03','listen',-10.6,.6,0,220,'teal'],['m11','idle',-15.8,4.4,0,-80,'sand'],['f08','drink',-23.2,4.0+.6,0,-100,'white'],['m01','text',-28.0,4.2,0,-60,'navy'],['m14','talk',14.4,8.2,0,70,''],['f17','listen',15.4,8.3,0,130,'coral'],['m09','drink',12.6,8.1,0,80,'mint'],['f01','talk2',13.6,-8.2,0,-90,'white'],['m08','idle',15.0,-8.3,0,-110,'sky'],['f03','text',21.6,2.8,0,190,'sun'],['m11','talk',27.6,-1.8,0,170,'coral'],['f02','drink',26.8,-2.4,0,20,'white'],['m01','idle',2.4,8.0,0,90,'teal'],['f08','idle',3.6,7.9,0,80,'sand']]
    build(); r=np.random.default_rng(7); 
    T=((13.6,6.6,1),(16.6,6.9,2),(22.6,6.4,3),(26.2,6.9,4),(14.4,-7.0,5),(17.6,-6.6,6),(23.4,-6.8,7),(26.8,-6.2,8),(-4.6,7.2,9),(-7.4,6.9,10))
    for x,y,s in T:
        for j,(a,b,d) in enumerate(table(Bag(),x,y,0,3,seed=s)):
            if r.random()<.55: L.append([ALL[int(r.integers(10))],'sit',a,b,0,d,CLO[int(r.integers(10))]])
    return L
