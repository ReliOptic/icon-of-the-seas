# an ocean view balcony stateroom on deck 10, early in the morning. x toward the sea, y to the left
from rk import *
import rk
W2,L0,H=1.52,6.35,2.18; BZ=1.62
R=dict(sea=-29.1,ps=3000.,atlas=1024,blur=.12,vl={'steel','bark','brass','blk','pillow','duvet','throw','corl','teal','sand','sheer','drap','towel','paper','red','green','potw','leafy','amber','shade','straw','navy','stem','palm','skin'},
 dens={'*':1.,'wave':1.,'wallc':1.,'ceil':.7,'oak':1.,'walnut':1.,'teakd':.8,'white':1.6,'art':.8,'linenb':1.},
 grid=dict(o=[.4,-1.1,.5],d=[.8,.73,.8],n=[10,4,2]),nav=dict(lo=(0,-2),hi=(8.5,2),c=.125,layers=[(.6,-.2)],floors={'wave','teakd'},start=(1.2,.3),body=.17,k=100.))
M('wallc','paint','e4dccd',.7); M('ceil','paint','efece5',.8); M('wave','tex','ffffff',.95,t='wave'); M('oak','tex','fff0dc',.42,t='oak',s=1.6); M('walnut','tex','b59a84',.38,t='walnut'); M('linenb','tex','fbf8f2',.9,t='linen')
for n,c,r_ in (('pillow','f7f3ec',.95),('duvet','f7f4ee',.95),('throw','c06a50',.95),('corl','c2705a',.95),('teal','2f6f7c',.9),('sand','cdb99c',.95),('sheer','f4f0e8',.95),('drap','8fa3a8',.95),('towel','fbfaf7',.98),('white','efede8',.45),('paper','f4f1ea',.8),('red','c8452e',.5),('green','4f7a45',.6),('potw','f3f0ea',.3),('leafy','4c7a3c',.6),('amber','8a4a18',.15),('straw','d7bd8c',.9),('navy','24344f',.8),('blk','101114',.25)): M(n,'paint',c,r_)
M('teakd','tex','f2ddc6',.5,t='teak',s=1.2); M('art','tex','ffffff',.6,t='art',s=1.); M('steel','metal','cfd2d5',.22); M('brass','metal','c79a56',.25); M('mir','metal','eef0f0',.02); M('pane','glass'); M('led','glow','ffd09a',e=5); M('bulbc','glow','ffd29a',e=16); M('shade','glow','ffc98a',e=1.4); M('down','glow','ffe0b8',e=9); M('tvs','paint','0b0c10',.08); M('wht','paint','efece6',.5)
M('stem','paint','6a7a3c',.7); M('palm','paint','4d7a33',.55); M('grape','paint','8a9a3a',.25); R['vl'].add('grape'); R['vl'].add('tvs')
def build():
    PROPS.clear(); DL.clear(); B=Bag(); r=np.random.default_rng(3); b=lambda m,x0,x1,y0,y1,z0,z1,rr=.01,n=2,**k: rbox(B,m,x0,x1,y0,y1,z0,z1,rr,n,**k)
    # shell
    quad(B,'wave',(0,-W2,0),(L0,-W2,0),(L0,W2,0),(0,W2,0),uv=(0,0,L0,2*W2)); quad(B,'ceil',(0,W2,H),(L0,W2,H),(L0,-W2,H),(0,-W2,H)); quad(B,'wallc',(0,W2,0),(0,-W2,0),(0,-W2,H),(0,W2,H)); quad(B,'wallc',(L0,W2,0),(0,W2,0),(0,W2,H),(L0,W2,H)); quad(B,'wallc',(0,-W2,0),(L0,-W2,0),(L0,-W2,H),(0,-W2,H))
    # the wall behind the bed
    h0,h1=2.35,4.72
    for x in np.linspace(h0,h1,7)[:-1]: b('teal',x+.006,x+(h1-h0)/6-.006,W2-.10,W2,.30,1.18,.03,3)
    extr(B,'oak',h0-.02,h1+.02,W2-.11,W2,1.185,1.215); extr(B,'led',h0,h1,W2-.09,W2-.075,1.217,1.226); extr(B,'oak',h0-.02,h1+.02,W2-.02,W2,1.226,H)
    extr(B,'brass',2.86,4.21,W2-.055,W2-.02,1.38,1.98); quad(B,'art',(4.19,W2-.058,1.40),(2.88,W2-.058,1.40),(2.88,W2-.058,1.96),(4.19,W2-.058,1.96),uv=(1,0,0,1))
    # bed, slept in on one side
    x0,x1,y0,y1=2.64,4.44,-.52,W2-.12
    b('walnut',x0+.03,x1-.03,y0+.05,y1,.10,.30); b('linenb',x0,x1,y0,y1,.30,.555,.07,3); cloth(B,'duvet',x0,x1,y0,y1-.62,.612,.36,'xXy',2,.016); cloth(B,'throw',x0-.034,x1+.034,y0+.06,y0+.60,.66,.30,'xX',2,.016)
    cushion(B,'duvet',x0+.95,y1-.66,.62,.86,.10,.055,(0,0,.03),3,36,10)                                            # the turned edge
    for i,x in enumerate((3.09,3.99)): cushion(B,'pillow',x,y1-.20,.78,.36,.215,.095,(math.radians(64)-0,0,[.02,-.05][i]),i+1); cushion(B,'pillow',x+.01,y1-.38,.74,.35,.20,.085,(math.radians(44),0,[.03,-.08][i]),i+4)
    cushion(B,'teal',3.33,y1-.60,.755,.22,.19,.10,(math.radians(50),0,.14),8); cushion(B,'corl',3.77,y1-.57,.755,.22,.19,.10,(math.radians(50),0,-.10),9)
    swan(B,3.62,-.02,.655)
    for i,sx in enumerate((x0-.26,x1+.27)):
        b('walnut',sx-.21,sx+.21,W2-.52,W2-.10,.42,.47); extr(B,'oak',sx-.20,sx+.20,W2-.50,W2-.10,.24,.42); tube(B,'brass',[(sx,W2-.16,1.02),(sx,W2-.30,1.02),(sx,W2-.30,.98)],.010,8); lathe(B,'shade',[(.055,.80),(.085,.98)],sx,W2-.30,0,24); sphere(B,'bulbc',(sx,W2-.30,.88),.028,10)
    s1=x0-.26; s2=x1+.27; [extr(B,['teal','sand','corl'][q],s1-.13+q*.008,s1+.03+q*.006,W2-.47+q*.006,W2-.26,.47+q*.022,.489+q*.022) for q in range(3)]; lathe(B,'potw',[(.032,0),(.038,.09),(.034,.09),(.03,.01)],s1+.12,W2-.40,.47,16); tube(B,'brass',spline([(s1-.10,W2-.36,.54),(s1-.04,W2-.33,.555),(s1+.0,W2-.40,.54)],4),.003,4)
    lathe(B,'pane',[(.030,0),(.034,.11)],s2-.08,W2-.36,.47,14); b('blk',s2+.02,s2+.09,W2-.42,W2-.27,.47,.478,.004,rot=.2)
    # by the window: sofa, a throw left on it, a low table with breakfast
    sofa(B,5.52,W2-.03,0); cushion(B,'teal',5.18,W2-.36,.63,.20,.18,.09,(math.radians(70),0,.2),11); cushion(B,'corl',5.88,W2-.36,.63,.20,.18,.09,(math.radians(70),0,-.25),12)
    prop('coffee_table_round_01',5.50,.10,0,.5,.62); tz=.262
    lathe(B,'potw',[(.0,.004),(.11,.004),(.13,.016)],5.42,.13,tz,22); lathe(B,'potw',[(.032,0),(.042,.075),(.037,.075),(.03,.01)],5.62,.02,tz,16); lathe(B,'amber',[(.036,.06),(.001,.061)],5.62,.02,tz,12)
    for a,q in ((.2,.05),(1.4,.045)): V=[(5.42+q*math.cos(a)+.045*math.cos(t+a)*1.,.13+q*math.sin(a)+.045*math.sin(t+a),tz+.02+.012*math.sin(t)) for t in np.linspace(-1.9,1.9,9)]; tube(B,'amber' if a<1 else 'straw',V,.017,8,cap=True)
    # desk, mirror, screen
    dy=-W2; b('walnut',2.75,5.55,dy,dy+.46,.72,.76,.006); extr(B,'oak',2.77,3.42,dy,dy+.43,.12,.715); extr(B,'oak',4.90,5.53,dy,dy+.43,.12,.715)
    for z in (.315,.515): extr(B,'blk',2.775,3.415,dy+.43,dy+.432,z,z+.006); extr(B,'blk',4.905,5.525,dy+.43,dy+.432,z,z+.006)
    for q in (2.98,5.10): [b('brass',q,q+.22,dy+.435,dy+.45,z,z+.012,.004) for z in (.235,.435,.635)]
    extr(B,'oak',2.75,5.55,dy,dy+.02,.76,H); b('tvs',3.95,5.38,dy+.045,dy+.075,1.02,1.83,.008); extr(B,'led',3.99,5.34,dy+.02,dy+.03,1.06,1.79)
    C_=Bag(); lathe(C_,'mir',[(.0,0),(.34,0)],0,0,0,48); lathe(C_,'brass',[(.34,-.01),(.365,-.01),(.365,.02),(.34,.02)],0,0,0,48); B.merge(C_,lambda V:np.c_[V[:,0]+3.28,dy+.04+V[:,2],V[:,1]+1.42])
    prop('dining_chair_02',4.12,dy+.31,0,math.pi+.10,.92); lathe(B,'potw',[(.05,0),(.085,.08),(.07,.17),(.035,.22),(.04,.25)],2.95,dy+.20,.76,22)
    for i in range(7): a=i*2.4; leaves(B,'palm',(2.95,dy+.20,1.0),(math.cos(a)*.5,math.sin(a)*.5+.12,1.1),.34,.10,7,.8,.1)
    prop('desk_lamp_arm_01',5.28,dy+.20,.76,2.2,.8); lathe(B,'oak',[(.06,0),(.15,.05),(.145,.055),(.05,.012)],3.68,dy+.24,.76,24); [sphere(B,'grape' if i%3 else 'red',(3.68+.075*math.cos(i*1.9)*(i>0),dy+.24+.075*math.sin(i*1.9)*(i>0),.815+.03*(i==0)),.036,10) for i in range(5)]
    # what a guest leaves on a desk
    b('paper',4.32,4.53,dy+.12,dy+.41,.761,.764,.001,rot=.12); b('paper',4.36,4.58,dy+.10,dy+.38,.764,.767,.001,rot=-.10); [extr(B,'navy',4.38,4.56,dy+.335-i*.03,dy+.345-i*.03+(.02 if i==0 else 0),.7672,.7674) for i in range(6)]
    b('blk',4.66,4.735,dy+.22,dy+.37,.761,.769,.006,rot=-.3); tube(B,'navy',spline([(4.8,dy+.32,.765),(4.86,dy+.24,.766),(4.93,dy+.30,.766),(4.90,dy+.38,.766),(4.82,dy+.40,.766),(4.8,dy+.32,.765)],5),.006,5); b('potw',4.83,4.885,dy+.27,dy+.355,.762,.765,.004,rot=.5)
    for x in (3.92,4.01): lathe(B,'pane',[(.031,0),(.033,.15),(.012,.19),(.012,.21)],x,dy+.14,.76,12); lathe(B,'teal',[(.0125,.21),(.0125,.235),(0,.235)],x,dy+.14,.76,10)
    hat(B,3.98,dy+.33,.762)
    # wardrobe with one door ajar, bath, the way in
    for i in range(3):
        a=.55+i*.56
        if i!=2: extr(B,'oak',a,a+.55,W2-.58,W2-.56,.02,H-.02); b('brass',a+(.05 if i%2 else .47),a+(.08 if i%2 else .50),W2-.60,W2-.58,.85,1.25,.004)
    extr(B,'oak',.55,.57,W2-.58,W2,.02,H-.02); extr(B,'oak',1.65,1.67,W2-.58,W2,.02,H-.02); extr(B,'oak',2.21,2.23,W2-.58,W2,.02,H-.02); extr(B,'walnut',1.67,2.21,W2-.03,W2,.02,H-.02); extr(B,'walnut',1.67,2.21,W2-.56,W2,.40,.42); extr(B,'walnut',1.67,2.21,W2-.56,W2,1.86,1.88); tube(B,'steel',[(1.67,W2-.28,1.72),(2.21,W2-.28,1.72)],.012,8)
    c,s=math.cos(1.15),math.sin(1.15); D=Bag(); extr(D,'oak',0,-.55,-.02,0,.02,H-.02); D.merge(Bag(),lambda V:V); B.merge(D,lambda V:np.c_[2.22+V[:,0]*c-V[:,1]*s,W2-.58+V[:,0]*s*-1*-1*-1+V[:,1]*c,V[:,2]]) if False else None
    for i,(cl,ln) in enumerate((('navy',.72),('pillow',.70),('corl',.95),('teal',.68),('straw',.74),('pillow',.9))): garment(B,cl,1.74+i*.083,W2-.28,1.70,ln,i)
    b('corl',1.72,2.16,W2-.50,W2-.06,.42,.42+.24,.05,3); [extr(B,'blk',1.74+q*.10,1.752+q*.10,W2-.502,W2-.50,.44,.64) for q in range(5)]; [b(['sand','pillow','teal'][q%3],1.72,2.0,W2-.45,W2-.15,1.88+q*.035,1.912+q*.035,.014) for q in range(4)]
    quad(B,'wallc',(2.12,-W2,0),(2.12,-.38,0),(2.12,-.38,H),(2.12,-W2,H)); quad(B,'wallc',(2.12,-.38,0),(0,-.38,0),(0,-.38,H),(2.12,-.38,H)); extr(B,'oak',.85,1.65,-.385,-.36,.02,2.03); b('brass',1.54,1.58,-.36,-.32,.95,1.12,.004); quad(B,'mir',(2.125,-1.42,.35),(2.125,-.45,.35),(2.125,-.45,2.0),(2.125,-1.42,2.0))
    extr(B,'walnut',0,.03,-.32,.52,0,2.05); b('brass',.03,.07,.38,.42,.95,1.10,.004); sphere(B,'brass',(.035,.1,1.52),.012,8); text(B,'brass','10 552',(.034,.10,1.68),.07,0,F_M,.006); extr(B,'paper',.031,.034,.0,.2,1.2,1.42); [b('navy' if q else 'straw',.35+q*.12,.44+q*.12,.62,.87,0,.03,.012,rot=.1*q) for q in (0,1)]; [tube(B,'red',spline([(.36+q*.12,.76,.03),(.395+q*.12,.80,.075),(.43+q*.12,.76,.03)],4),.005,5) for q in (0,1)]
    # ceiling
    for y0_,y1_ in ((W2-.16,W2-.145),(-W2+.145,-W2+.16)): extr(B,'led',2.3,L0-.12,y0_,y1_,H-.035,H-.02)
    extr(B,'ceil',2.25,L0-.1,-W2+.17,W2-.17,H-.05,H-.001); downlights(B,[(.5,.1),(1.3,.1),(2.0,.1)],H-.002,.04,ring='white'); downlights(B,[(2.9,-.7),(4.0,-.7),(5.1,-.7),(5.1,.7)],H-.052,.04,ring='white')
    # window wall, one leaf open, and the balcony
    fr=.045
    for y in (-W2+.03,-.02,W2-.03): extr(B,'white',L0-.03,L0+.03,y-fr/2,y+fr/2,0,H)
    extr(B,'white',L0-.03,L0+.03,-W2,W2,0,.03); extr(B,'white',L0-.03,L0+.03,-W2,W2,H-.07,H); quad(B,'pane',(L0,0,.03),(L0,W2-.05,.03),(L0,W2-.05,H-.07),(L0,0,H-.07)); tube(B,'steel',[(L0-.07,.06,.85),(L0-.07,.06,1.25)],.012,8)
    quad(B,'teakd',(L0+.03,-W2,-.02),(L0+BZ,-W2,-.02),(L0+BZ,W2,-.02),(L0+.03,W2,-.02),uv=(0,0,BZ,2*W2)); quad(B,'white',(L0+.03,W2,H+.05),(L0+BZ,W2,H+.05),(L0+BZ,-W2,H+.05),(L0+.03,-W2,H+.05))
    for sd in (1,-1): extr(B,'white',L0+.03,L0+BZ-.08,sd*W2,sd*(W2+.05),-.02,H+.05)
    extr(B,'white',L0+BZ-.02,L0+BZ+.06,-9,9,-.36,-.02,seg=1); extr(B,'white',L0+BZ-.02,L0+BZ+.06,-9,9,H+.05,H+.40,seg=1); quad(B,'pane',(L0+BZ-.045,-W2,.05),(L0+BZ-.045,W2,.05),(L0+BZ-.045,W2,1.06),(L0+BZ-.045,-W2,1.06)); b('walnut',L0+BZ-.09,L0+BZ,-W2,W2,1.07,1.115,.012); [extr(B,'steel',L0+BZ-.07,L0+BZ-.03,y-.02,y+.02,-.02,1.07) for y in (-W2+.02,0,W2-.02)]
    drapes(B,'sheer',L0-.16,.98,W2-.02,.02,H-.06,7,.035); drapes(B,'drap',L0-.22,1.16,W2-.02,.02,H-.06,5,.05); drapes(B,'drap',L0-.22,-W2+.02,-W2+.36,.02,H-.06,4,.05)
    deckchair(B,L0+.62,.78,-.02,-2.75); deckchair(B,L0+.60,-.95,-.02,2.65); lathe(B,'white',[(.0,.44),(.23,.44),(.235,.455),(0,.455)],L0+.88,-.08,-.02,28); post(B,'steel',L0+.88,-.08,-.02,.42,.02,8); lathe(B,'steel',[(.15,0),(.15,.012),(.02,.03)],L0+.88,-.08,-.02,20); lathe(B,'potw',[(.03,0),(.04,.075),(.036,.075),(.028,.01)],L0+.82,-.02,.436,16); lathe(B,'amber',[(.034,.06),(.001,.061)],L0+.82,-.02,.436,12)
    cloth(B,'towel',L0+BZ-.10,L0+BZ+.01,.55,1.15,1.125,.42,'xX',4,.004,.05); b('sand',L0+.84,L0+1.0,-.20,-.09,.436,.462,.006,rot=.3)
    return B
def sofa(B,x,y,z):
    b=lambda m,a0,a1,b0,b1,z0,z1,r=.05: rbox(B,m,x+a0,x+a1,y-b1,y-b0,z+z0,z+z1,r,3)
    b('sand',-.66,.66,.0,.80,.14,.30,.03); [b('sand',a,a+.65,.17,.84,.29,.45,.06) for a in (-.655,.005)]; b('sand',-.68,.68,0,.20,.28,.84,.07); [b('sand',a,a+.62,.12,.32,.42,.82,.08) for a in (-.63,.01)]; [b('sand',a,a+.13,.0,.82,.14,.60,.05) for a in (-.78,.65)]
    for a in (-.70,.70):
        for q in (.08,.74): post(B,'walnut',x+a,y-q,z,z+.15,.018,8)
def garment(B,mat,x,y,z,ln,seed):
    r=np.random.default_rng(seed); V=[];n=9;m=6
    for j in range(m+1):
        t=j/m; w=lerp(.17,.25,t)+.01*math.sin(j+seed)
        for i in range(n+1): u=-1+2*i/n; V.append((x+.018*math.sin(u*7+seed+t*2)*(.3+t)+.004*seed%.01,y+u*w,z-.05-.09*abs(u)**1.4*(1-t)-t*ln))
    B.add(mat,V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)],None,True); tube(B,'steel',[(x,y,z+.02),(x,y,z-.02),(x,y-.17,z-.08)],.003,4); tube(B,'steel',[(x,y,z-.02),(x,y+.17,z-.08)],.003,4)
def hat(B,x,y,z): lathe(B,'straw',[(.19,.004),(.12,.012),(.092,.014),(.088,.07),(.075,.105),(.03,.112),(0,.11)],x,y,z,28); lathe(B,'navy',[(.0935,.016),(.0915,.045)],x,y,z,28)
def swan(B,x,y,z):
    """a towel folded into a swan, as cabin crew leave it"""
    P=spline([(.02,0,.03),(.11,0,.05),(.17,0,.13),(.13,0,.24),(.06,0,.30),(.05,0,.37),(.11,0,.41),(.18,0,.38)],6); R_=np.interp(np.linspace(0,1,len(P)),[0,.25,.6,.85,1],[.075,.066,.042,.036,.010]); n=12; V=[]
    P=[np.array(p) for p in P]
    for i,p in enumerate(P):
        t=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; t/=np.linalg.norm(t); a=np.array([0,1.,0]); b=np.cross(t,a)
        for k in range(n): q=2*math.pi*k/n; f=1+.09*math.cos(q*4+i*.25); V.append(p+(a*math.cos(q)+b*math.sin(q))*R_[i]*f)
    c,s=math.cos(-2.2),math.sin(-2.2); T=lambda V:np.c_[np.array(V)[:,0]*c-np.array(V)[:,1]*s+x,np.array(V)[:,0]*s+np.array(V)[:,1]*c+y,np.array(V)[:,2]+z]
    B.add('towel',T(V),[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(P)-1) for k in range(n)],None,True)
    for sd in (1,-1):                                                                                          # wings, pleated
        V=[]
        for i in range(8):
            t=i/7
            for k in range(9): u=k/8; fold=.016*(-1)**k*(.3+t); V.append((-.02-.17*u-.05*t*u,sd*(.05+.05*t+.02*u+fold),.02+t*(.17-.06*u)+.03*u))
        F=[(i*9+k,i*9+k+1,(i+1)*9+k+1,(i+1)*9+k) for i in range(7) for k in range(8)]; B.add('towel',T(V),F if sd>0 else [f[::-1] for f in F],None,False)
    cb=Bag(); cushion(cb,'towel',-.04,0,.045,.15,.09,.055,(0,0,0),3,20,10); B.merge(cb,T); sphere(B,'red',T([(.186,0,.378)])[0],.007,6)
def deckchair(B,x,y,z,rot):
    C_=Bag(); w=.27
    for s in (-w,w): tube(C_,'white',[(-.28,s,0),(-.20,s,.40),(.24,s,.44),(.30,s,0)],.014,8); tube(C_,'white',[(-.20,s,.40),(-.38,s,.92)],.014,8); tube(C_,'white',[(-.27,s,.62),(.22,s,.62),(.25,s,.44)],.014,8); extr(C_,'walnut',-.24,.24,s-.025,s+.025,.632,.65)
    for a,b_ in (((-.20,.41),(.24,.45)),((-.215,.45),(-.37,.90))):
        n=12; V=[(lerp(a[0],b_[0],i/n),q,lerp(a[1],b_[1],i/n)-.03*math.sin(math.pi*i/n)*(1-(q/w)**2)) for i in range(n+1) for q in np.linspace(-w,w,7)]; C_.add('teal',V,[(i*7+k,i*7+k+1,(i+1)*7+k+1,(i+1)*7+k) for i in range(n) for k in range(6)],None,True)
    c,s=math.cos(rot),math.sin(rot); B.merge(C_,lambda V:np.c_[V[:,0]*c-V[:,1]*s+x,V[:,0]*s+V[:,1]*c+y,V[:,2]+z])
def lights():
    world('gold',2.6,az=14); sun(15,14,24,(1,.78,.55),1.0); [lamp(x,W2-.30,.90,3.2,.04) for x in (2.38,4.71)]
    for x,y,z in DL: spot((x,y,z-.03),(x,y,0),26,100,(1,.82,.62),.03,.9)
    seaplane(R['sea'],(.03,.08,.11))
