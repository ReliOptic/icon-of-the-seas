# Central Park, deck 8, in the late morning: a garden walk between two walls of balconies, restaurants open on both sides
from deck import *
import dine
W2=8.3; XA,XB=-27,27; pi=math.pi
py=lambda x:2.1*math.sin(x/7.6)+.5*math.sin(x/3.1+1)
R=dict(fill=[('8a5c3a',.16,XA,XB,W2+.08,W2+3.0,.006),('8a5c3a',.16,XA,XB,-W2-3.0,-W2-.08,.006)],dim=[((-28,W2+.12,-.1),(28,14,3.3),.34),((-28,-14,-.1),(28,-W2-.12,3.3),.34)],sea=-23.4,ps=1100.,atlas=2048,blur=.3,vl=VLB|{'letter'},
 dens={'*':.45,'paver':1.1,'stucco':.7,'facade':.18,'bwall':.12,'bfloor':.12,'bcurt':.1,'bdark':.08,'teakd':.7,'cream2':.3,'oak':.4,'oakd':.3,'ash':.3,'marble':.5,'soilb':.45,'trell':.6,'white':.4,'green':.5,'wht':.2,'copes':1.},
 grid=dict(o=[-26,-8,.9],d=[2.,2.,2.2],n=[27,9,2]),nav=dict(lo=(-28,-10),hi=(28,10),c=.2,layers=[(1.2,-.1)],floors={'paver','teakd'},start=(-20,py(-20)),body=.24,k=80.))
use(soilb=('paint','35291e',.95),trell=('tex','caa27c',.5,dict(t='oak')),olive=('paint','4c5a3c',.4),oxblood=('paint','6a2a2a',.4),ink=('paint','23282c',.4),linen=('paint','d9cfbd',.45),fascia=('paint','e6dfd2',.5),cream2=('paint','e9dfcd',.6),lawn=('tex','cfe0b8',.95,dict(t='turf')))
R['dens'].update(olive=.4,oxblood=.4,ink=.4,linen=.4,navy=.4,lawn=.4)
path=LineString([(x,py(x)) for x in np.linspace(XA-1,XB+1,140)])
SQ=[(-9.4,0,4.6),(11.6,0,4.8)]                                                  # two places where the walk opens
walk=unary_union([path.buffer(1.55)]+[Point(x,py(x)).buffer(r) for x,_,r in SQ]).buffer(.6).buffer(-.6)
FL=box(XA,-W2,XB,W2); side=[box(XA,-W2,XB,-W2+2.7),box(XA,W2-2.7,XB,W2)]
cross=[LineString([(x,-W2),(x+.6,W2)]).buffer(1.05) for x in (-17.4,1.4,20.6)]
free=unary_union([walk]+side+cross); beds=FL.difference(free).buffer(-.25).buffer(.25)
beds=unary_union([b for b in beds.geoms if b.area>1.6])
def build():
    PROPS.clear(); DL.clear(); B=Bag(); r=np.random.default_rng(12)
    plate(B,'paver',box(XA,-W2-.2,XB,W2+.2).difference(beds),0,1.2)
    inner=beds.buffer(-.20); wall(B,'stucco',beds,0,.44,.6); plate(B,'copes',beds.buffer(.03).difference(inner),.47,.8); wall(B,'copes',beds.buffer(.03),.42,.47,.6); wall(B,'stucco',inner,.30,.47,.8,flip=True); plate(B,'soilb',inner,.36,.8)
    grass_edge(B,inner.buffer(-.03).difference(inner.buffer(-.55)),.36,dens=7,h=.30,seed=2); grass_edge(B,inner.buffer(-.5),.36,dens=2.2,h=.46,seed=3)
    # plants: low by the stone, tall in the middle
    def pts(P,n,dmin,seed,avoid=()):
        q=np.random.default_rng(seed); x0,y0,x1,y1=P.bounds; pp=prep(P); L=[]; t=0
        while len(L)<n and t<20000:
            t+=1; p=(q.uniform(x0,x1),q.uniform(y0,y1))
            if pp.contains(Point(p)) and all((p[0]-a)**2+(p[1]-b)**2>dmin**2 for a,b in L) and all((p[0]-a)**2+(p[1]-b)**2>d*d for a,b,d in avoid): L.append(p)
        return L
    TR=pts(inner.buffer(-.75),15,3.1,5)
    for i,(x,y) in enumerate(TR): prop(['island_tree_01','island_tree_02'][i%2],x,y,.34,r.random()*6,[r.uniform(.95,1.25),r.uniform(1.1,1.5)][i%2],0)
    mid=pts(inner.buffer(-.55),46,1.15,6,[(x,y,.8) for x,y in TR])
    for i,(x,y) in enumerate(mid): a=['pachira_aquatica_01','shrub_02','searsia_lucida','calathea_orbifolia_01'][i%4]; prop(a,x,y,.34,r.random()*6,dict(pachira_aquatica_01=1.0,shrub_02=.95,searsia_lucida=.75,calathea_orbifolia_01=1.9)[a]*r.uniform(.85,1.2),int(r.integers(4)))
    low=pts(inner.buffer(-.22),150,.56,7,[(x,y,.35) for x,y in mid])
    for i,(x,y) in enumerate(low): a=['calathea_orbifolia_01','fern_02','anthurium_botany_01','shrub_03','fern_02','periwinkle_plant'][int(r.integers(6))]; prop(a,x,y,.34,r.random()*6,dict(calathea_orbifolia_01=1.35,fern_02=1.35,anthurium_botany_01=1.5,shrub_03=1.4,periwinkle_plant=1.5)[a]*r.uniform(.8,1.2),int(r.integers(4)))
    # the living walls: climbers on the pillars between the fronts
    for sd in (1,-1):
        for x in (-22.4,-10.2,-1.8,7.0,17.6):
            G(B,'stucco',x-.45,x+.45,sd*(W2-.10),sd*(W2+.5),0,3.3); V=[];F=[]
            for _ in range(420): px=x+r.uniform(-.43,.43); pz=r.uniform(.05,3.25); s=r.uniform(.05,.10); a=r.uniform(0,6.28); n=np.array([r.normal(0,.35),-sd,r.uniform(.1,.7)]); n/=np.linalg.norm(n); u=np.cross(n,[0,0,1]); u/=np.linalg.norm(u); v=np.cross(n,u); c=np.array([px,sd*(W2-.10)-sd*r.uniform(.0,.13),pz]); d=u*math.cos(a)+v*math.sin(a); e=np.cross(n,d); k=len(V); V+=[c-d*s,c+e*s*.55,c+d*s,c-e*s*.55]; F.append((k,k+1,k+2,k+3) if sd else 0)
            h=len(F)//2; B.add('leafd',V[:h*4],F[:h]); B.add('leafl',[tuple(p) for p in V[h*4:]],[tuple(i-h*4 for i in f) for f in F[h:]])
    # the places to eat, port (+) and starboard (-)
    S1=[(-27,-22.85,'ink','Chops Grille',F_R,'steak'),(-21.95,-10.65,'oxblood','Chops Grille',F_R,'steak'),(-9.75,-2.25,'linen','Park Café',F_S,'cafe'),(-1.35,6.55,'olive','Bubbles',F_R,'champ'),(7.45,17.15,'ink',"Lou’s Jazz ’n Blues",F_R,'jazz'),(18.05,27,'navy','Empire Supper Club',F_B,'supper')]
    S2=[(-27,-22.85,'linen','Jewelry',F_R,'jewel'),(-21.95,-10.65,'navy','Izumi Hibachi',F_S,'hibachi'),(-9.75,-2.25,'ink','Izumi in the Park',F_S,'sushi'),(-1.35,6.55,'linen','Eyewear',F_R,'eyes'),(7.45,17.15,'olive','Art',F_R,'gallery'),(18.05,27,'oxblood','Perfume',F_R,'perfume')]
    for S_,sd in ((S1,1),(S2,-1)):
        for i,(a,b,c,s,f,st_) in enumerate(S_): shopfront(B,a,b,sd*W2,sd,0,3.2,c,s,f,size=.34,deep=3.0,room=lambda *a,k=st_: dine.room(k,*a),open_=st_ in ('sushi','champ')); awning(B,a+.25,b-.25,sd*(W2-.02),-sd,3.04,['canvas','canvg','canvc','canvb'][(i*2+(sd>0))%4]) if st_ not in ('jewel','eyes','gallery','perfume') else None
        balconies(B,XA,18,sd*W2,sd,3.5,9,seed=5+sd)
        G(B,'facade',XA,XB,sd*W2,sd*(W2+1.6),3.2,3.5,seg=3)
        for x in np.arange(XA+1.5,XB,3.0): lathe(B,'down',[(.0,0),(.05,0)],x,sd*(W2-.5),3.19,10) if 0 else None
    # ends: glass and balconies closing the view, with the decks bridged above
    for x,s in ((XA,-1),(XB,1)):
        G(B,'white',x,x+s*.3,-W2,W2,3.0,3.5); quad(B,'pane',(x,-W2,0),(x,W2,0),(x,W2,3.0),(x,-W2,3.0)); [G(B,'mull',x-.04,x+.04,y-.04,y+.04,0,3.0) for y in np.linspace(-W2,W2,10)]; G(B,'cream2',x+s*3.4,x+s*3.5,-W2,W2,0,3.4); quad(B,'teakd',(min(x,x+s*3.4),-W2,-.002),(max(x,x+s*3.4),-W2,-.002),(max(x,x+s*3.4),W2,-.002),(min(x,x+s*3.4),W2,-.002)); balconies(B,-7.5,5,x+s*.3,s,3.5,9,seed=9+s,axis='y'); G(B,'backlit',x+s*3.39,x+s*3.38,-6,6,1.0,2.4)
        G(B,'facade',x+s*.3,x+s*1.8,-W2,-7.5,3.5,29.5); G(B,'facade',x+s*.3,x+s*1.8,7.5,W2,3.5,29.5)
    for x in (-13.5,13.5): G(B,'white',x-3.2,x+3.2,-W2,W2,26.4,27.0,seg=3)
    # Trellis Bar: slats over twelve seats in the first square
    tx,ty=-9.4,py(-9.4)+.2
    for a in (-2.3,2.3):
        for b in (-1.5,1.5): G(B,'trell',tx+a-.07,tx+a+.07,ty+b-.07,ty+b+.07,0,2.75)
    for b in (-1.5,1.5): G(B,'trell',tx-2.8,tx+2.8,ty+b-.05,ty+b+.05,2.62,2.80)
    for a in np.arange(-2.7,2.75,.27): G(B,'trell',tx+a-.03,tx+a+.03,ty-2.0,ty+2.0,2.80,2.92)
    c=rrect(tx-1.95,tx+1.95,ty-1.05,ty+1.05,.35); c2=c.buffer(-.62); wall(B,'trell',c,0,1.05,.4); wall(B,'trell',c2,0,1.05,.4,flip=True); plate(B,'marble',c.buffer(.12).difference(c2.buffer(-.03)),1.11,1); wall(B,'marble',c.buffer(.12),1.05,1.11,.4); wall(B,'ledwarm',c.buffer(.03),.98,1.0,.5); G(B,'steel',tx-.6,tx+.6,ty-.12,ty+.12,1.12,1.42); bottles(B,tx-.58,tx+.58,ty,1.42,1)
    for q in np.linspace(0,c.exterior.length,13)[:-1]: p=c.exterior.interpolate(q); n=np.array([p.x-tx,p.y-ty]); e=c.buffer(.42).exterior; p2=e.interpolate(e.project(Point(tx+n[0]*1.5,ty+n[1]*1.8))); prop('bar_chair_round_01',p2.x,p2.y,0,r.random()*6,1.0); glassw(B,tx+n[0]*.90,ty+n[1]*.84,1.115) if r.random()<.75 else None
    for a in (-1.4,0,1.4): tube(B,'wire',[(tx+a,ty,2.8),(tx+a,ty,2.2)],.006,4); lathe(B,'brass',[(.03,.22),(.09,.18),(.15,.05),(.155,0)],tx+a,ty,2.0,16); lathe(B,'ledwarm',[(.14,.01),(0,.01)],tx+a,ty,2.0,12)
    text(B,'letter','Trellis Bar',(tx,ty-1.57,2.71),.17,-pi/2,F_S,.03); text(B,'letter','Trellis Bar',(tx,ty+1.57,2.71),.17,pi/2,F_S,.03)
    # tables along the fronts and in the second square, benches on the walk
    global SEATS; SEATS=[]
    for x,y,n in ((-20.4,7.0,2),(-18.0,7.2,2),(-14.6,7.1,3),(-12.2,6.9,2),(-7.9,7.1,2),(-4.6,7.0,2),(9.0,7.1,2),(12.0,6.9,3),(15.0,7.1,2),(-20.0,-7.1,2),(-14.2,-7.0,2),(-8.0,-7.0,2),(-4.8,-7.1,2)): SEATS+=table(B,x,y,0,n,seed=3)
    for a in np.linspace(.3,5.9,6): SEATS+=table(B,11.6+3.1*math.cos(a),py(11.6)+3.1*math.sin(a),0,2,r=.33,seed=5)
    lathe(B,'stucco',[(1.25,0),(1.25,.42),(1.12,.47),(1.02,.47),(1.02,.36)],11.6,py(11.6),0,40); lathe(B,'soilb',[(1.02,.38),(0,.40)],11.6,py(11.6),0,30); prop('island_tree_01',11.6,py(11.6),.36,2,1.15,0); [prop('fern_02',11.6+.72*math.cos(a),py(11.6)+.72*math.sin(a),.38,a,1.0,i%4) for i,a in enumerate(np.linspace(0,6.28,8)[:-1])]
    for x,s in ((-15.2,1),(5.2,-1),(-2.6,1)): y=py(x)+s*1.28; t=math.atan2(py(x+.5)-py(x-.5),1); k=Bag(); [rbox(k,'plank2x',-.85,.85,q-.045,q+.045,.42,.455,.01,1) for q in (-.2,-.09,.02,.13)]; [rbox(k,'plank2x',-.85,.85,.19+q*.03,.215+q*.03,.52+q*.12,.61+q*.12,.01,1) for q in range(3)]; [tube(k,'blk',[(a,-.2,0),(a,-.2,.42),(a,.19,.42),(a,.28,.88)],.018,6) for a in (-.7,.7)]; at(B,k,x,y,0,t+(0 if s>0 else pi))
    # lamps by the walk, strings of bulbs between the fronts, a chalkboard, signs
    for x,s in ((-23.5,1),(-18.6,-1),(-4.6,-1),(0.0,1),(4.0,1),(17.4,-1),(23.0,1)): y=py(x)+s*1.85; lathe(B,'blk',[(.09,0),(.09,.1),(.035,.16),(.03,2.7),(.05,2.74)],x,y,0,10); sphere(B,'ledwarm2x',(x,y,2.92),.16,14); LAMPS.append((x,y,2.92))
    for i,x in enumerate(np.arange(-25,25,5.2)): bulbs(B,(x,-W2+.1,3.9),(x+2.6,W2-.1,3.9)); bulbs(B,(x+2.6,W2-.1,3.9),(x+5.2,-W2+.1,3.9))
    for x,y,a in ((-11.6,5.75,.3),(-7.0,-5.9,2.9),(8.2,5.7,-.2)): k=Bag(); [G(k,'blk',-.3,.3,q*.18-.012,q*.18+.012,0,.95) for q in (-1,1)]; [G(k,'letter',-.22,-.22+rg.uniform(.2,.42),-.196,-.193,.80-j*.10,.825-j*.10) for j in range(6)]; at(B,k,x,y,0,a)
    return B
LAMPS=[]
use(ledwarm2x=('glow','ffe0b0',.5,dict(e=3)))
def awning(B,x0,x1,y,dr,z,c,out=1.15,drop=.45):
    n=max(4,int((x1-x0)/.32)); w=(x1-x0)/n
    for k in range(n):
        m='canvas' if k%2 else c; u0,u1=x0+k*w,x0+(k+1)*w; P=[(u0,y,z+drop),(u1,y,z+drop),(u1,y+dr*out,z),(u0,y+dr*out,z)]; B.add(m,P,[(0,1,2,3),(3,2,1,0)]); B.add(m,[(u0,y+dr*out,z),(u1,y+dr*out,z),(u1,y+dr*out,z-.17),((u0+u1)/2,y+dr*out,z-.22),(u0,y+dr*out,z-.17)],[(0,1,2,3,4),(4,3,2,1,0)])
def lights():
    world('day',6.2,az=30); sun(64,34,13,(1,.94,.84),.8)
    for x,y,z in DL[::3]: spot((x,y,z-.03),(x,y,0),62,110,(1,.80,.56),.05,.9)
    for x,y,z in LAMPS: lamp(x,y,z,26,.16)
    for x in (-10.8,-9.4,-8.0): lamp(x,py(-9.4)+.2,1.95,16,.08)
def who():
    r=np.random.default_rng(8); build(); L=[]; i=0
    for x,y,a in SEATS:
        if r.random()<.62: L.append([ALL[(i*7+3)%10],'sit',x,y,0,a,CLO[int(r.integers(10))]]); i+=1
    y0=py(-9.4)+.2
    L+=[['f08','talk',-7.0,y0-2.1,0,120,'coral'],['m01','drink',-7.6,y0-1.6,0,300,'white'],['m09','text',-12.2,y0+1.0,0,200,'navy'],['f01','idle',-15.6,py(-15.6)-.6,0,20,'sun'],['m14','listen',-14.9,py(-14.9)-.4,0,200,'sand'],['f17','talk2',1.6,5.6,0,80,'white'],['f02','listen',2.4,6.0,0,220,'teal'],['m08','drink',1.0,6.3,0,0,'sky'],['m11','idle',20.8,-4.2,0,90,''],['f03','text',6.2,py(6.2)+.5,0,150,'rose'],['m14','talk',17.2,py(17.2)+.6,0,200,'mint'],['f08','listen',16.4,py(16.4)+.2,0,20,'']]
    return L
