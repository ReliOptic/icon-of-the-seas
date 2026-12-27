# AquaDome, after the photograph: pool and stage under a faceted dome, wooden terraces round it. x toward the stage and the bow
from kit import *
def build():
    B=Bag(); r=np.random.default_rng(3); pi=math.pi; C=(4.5,0)
    # --- dome: triangles between rings
    rings=[(20.6,2.7,22),(21.3,6.2,22),(18.9,9.7,22)]; roof=[(17.2,11.2,24),(12.6,13.1,24),(8.2,14.4,24),(3.9,15.1,24)]; dc=(1.0,0)
    def pts(R,z,n,off): return np.array([(dc[0]+R*math.cos(2*pi*(k+off)/n),dc[1]+R*math.sin(2*pi*(k+off)/n),z) for k in range(n)])
    def tris(L):
        out=[]
        for j in range(len(L)-1):
            a=pts(*L[j],.5*(j%2)); b=pts(*L[j+1],.5*((j+1)%2)); n=len(a)
            for k in range(n):
                k1=(k+1)%n
                if j%2==0: out+=[(a[k],a[k1],b[k]),(a[k1],b[k1],b[k])]
                else: out+=[(a[k],b[k1],b[k]),(a[k],a[k1],b[k1])]
        return out
    seen=set()
    def beam(p,q,m,w):
        k=tuple(sorted((tuple(np.round(p,2)),tuple(np.round(q,2)))))
        if k in seen: return
        seen.add(k); tube(B,m,[p,q],w,6,smooth=True)
    back=lambda p: p[0]<dc[0]-13.5
    for a,b,c in tris(rings):
        g=(a+b+c)/3; inward=np.array([dc[0]-g[0],dc[1]-g[1],0]); inward/=np.linalg.norm(inward)
        if back(g): B.add('panelwall',[a,b,c],[(0,1,2)]); continue
        B.add('pane',[a,b,c],[(0,1,2)]); 
        for p,q in ((a,b),(b,c),(c,a)): beam(p,q,'white',.085)
        for p,q,s in ((a,b,c),(b,c,a),(c,a,b)): # folded white shades round each node
            e1=p+(q-p)*.40; e2=p+(s-p)*.40; tip=(p+(g-p)*.70)+inward*.75; pi_=p+inward*.18; B.add('shade',[pi_,e1+inward*.12,tip,e2+inward*.12],[(0,1,2),(0,2,3)])
    for a,b,c in tris(roof):
        g=(a+b+c)/3; B.add('roofpan',[a+[0,0,.35],b+[0,0,.35],c+[0,0,.35]],[(0,1,2)])
        for p,q in ((a,b),(b,c),(c,a)): beam(p,q,'white',.11)
    lathe(B,'white',[(3.9,0),(3.9,.7),(3.2,.7),(3.2,-.15),(3.9,0)],dc[0],0,15.1,48); lathe(B,'ledwhite',[(3.18,.15),(3.18,.28)],dc[0],0,15.1,48); lathe(B,'skyl',[(0.01,0),(3.3,0)],dc[0],0,15.75,48)
    lathe(B,'shell',[(18.9,9.7),(18.2,10.2),(17.2,11.2)],dc[0],0,0,48); lathe(B,'white',[(19.4,9.35),(18.4,9.5),(18.3,9.95),(18.9,10.3)],dc[0],0,0,64); lathe(B,'ledwarm',[(18.28,9.7),(18.28,9.78)],dc[0],0,0,96)
    # lighting ring
    for R,z in ((12.3,11.0),(12.9,11.7),(11.7,11.7)): tube(B,'truss',[(dc[0]+R*math.cos(a),R*math.sin(a),z) for a in np.linspace(0,2*pi,73)],.06,6)
    for k in range(72):
        a=2*pi*k/72; f=lambda R,z,d=0:(dc[0]+R*math.cos(a+d),R*math.sin(a+d),z); d=2*pi/72
        for p,q in ((f(12.3,11),f(12.9,11.7,d)),(f(12.3,11),f(11.7,11.7,d)),(f(12.9,11.7),f(11.7,11.7)),(f(12.9,11.7),f(11.7,11.7,d))): tube(B,'truss',[p,q],.03,4)
        if k%2==0:
            p=np.array(f(12.3,10.75)); aim=np.array([C[0]+r.normal(0,3),r.normal(0,3),0.])-p; aim/=np.linalg.norm(aim); tube(B,'black',[p-aim*.2,p+aim*.35],[.15,.17],10,cap=True); q=p+aim*.36; n1=np.cross(aim,[0,0,1]); n1/=np.linalg.norm(n1); n2=np.cross(aim,n1); B.add(['lensb','lensp','lensw'][k//2%3],[q+.14*(math.cos(t)*n1+math.sin(t)*n2) for t in np.linspace(0,2*pi,12,endpoint=False)],[tuple(range(12))])
    # --- floor, terraces
    lathe(B,'floor',[(0.01,0),(19.8,0)],dc[0],0,0,96); W=lambda a:(math.cos(a),math.sin(a))
    aisles=[math.radians(d) for d in(66,102,138,180,222,258,294)]; tiers=7; R0=10.4; dr=1.28; h=.42
    lo,hi=math.radians(58),math.radians(302)
    for t in range(tiers):
        R=R0+t*dr; z=.42*t
        a0,a1=lo+.02*t,hi-.02*t
        arcbox(B,'riser',C,R,R+dr+.02,0 if t==0 else z-.42,z,a0,a1,mats=dict(t='deckw',i='riser'),skip='bo') if t else None
        ed=[a0]+aisles+[a1]
        for i in range(len(ed)-1):
            b0=ed[i]+(.62/R if i else .06); b1=ed[i+1]-(.62/R if i<len(ed)-2 else .06)
            if t==3 and i in(3,4): continue           # the row left open for sofas
            arcbox(B,'bench',C,R+.02,R+.50,z,z+.38,b0,b1,mats=dict(t='bench',i='bench'))
            for s in range(5): arcbox(B,'slat',C,R-.03+s*.112,R-.03+s*.112+.092,z+.385,z+.425,b0-.004,b1+.004,skip='b')
            for s in range(3): arcbox(B,'slat',C,R+.53+s*.012,R+.56+s*.012,z+.52+s*.115,z+.61+s*.115,b0,b1)
            for q in np.linspace(b0+.03,b1-.03,max(2,int((b1-b0)*R/1.3))): p=W(q); tube(B,'dark',[(C[0]+(R+.57)*p[0],C[1]+(R+.57)*p[1],z),(C[0]+(R+.6)*p[0],C[1]+(R+.6)*p[1],z+.86)],.018,5)
            arcbox(B,'ledteal',C,R+.005,R+.018,z+.03,z+.055,b0,b1,skip='bte')
        for q in aisles:
            for s in range(2 if t else 0): arcbox(B,'deckw',C,R-.64+s*.32,R-.32+s*.32,z-.42,z-.42+.14*(s+1),q-.6/R,q+.6/R); arcbox(B,'ledwarm',C,R-.645+s*.32,R-.64+s*.32,z-.42+.14*(s+1)-.03,z-.42+.14*(s+1)-.012,q-.55/R,q+.55/R,skip='bte')
    # rails at the aisles' heads
    top=.42*(tiers-1)
    lathe(B,'deckw',[(R0+tiers*dr,top),(21.5,top)],C[0],0,0,96,a0=lo,a1=hi)
    # --- pool
    def el(k,z,n=96,x0=None): return [(C[0]+6.4*k*math.cos(a)*(1.0 if math.cos(a)<0 else .62),8.2*k*math.sin(a),z) for a in np.linspace(0,2*pi,n+1)]
    def loft(m,L,flip=False,sm=True):
        n=len(L[0]); V=sum(L,[]); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(L)-1) for i in range(n-1)]; B.add(m,V,[f[::-1] for f in F] if flip else F,[(i*.4,j*.5) for j in range(len(L)) for i in range(n)],sm)
    loft('poolside',[el(1.09,0),el(1.09,.62)]); loft('rimtop',[el(1.09,.62),el(1.0,.62)]); loft('mosaic',[el(1.0,.62),el(.99,.36)]); B.add('stagewater',el(.995,.46)[:-1],[tuple(range(96))]); loft('ledteal2',[el(1.093,.52),el(1.093,.57)])
    for a in np.linspace(0,2*pi,64,endpoint=False):
        x,y=C[0]+6.4*1.045*math.cos(a)*(1 if math.cos(a)<0 else .62),8.2*1.045*math.sin(a); B.add('ledwhite',[(x+.07*math.cos(t),y+.07*math.sin(t),.626) for t in np.linspace(0,2*pi,10,endpoint=False)],[tuple(range(10))])
    lathe(B,'panelwall',[(20.55,-.1),(20.6,2.75)],dc[0],0,0,72)
    for sd in (1,-1): # the decks beside the stage
        G=Polygon([(C[0]+10.35*math.cos(a),sd*10.35*math.sin(a)) for a in np.linspace(math.radians(57.5),math.radians(40),8)]+[(12.4,sd*9.55),(21.4,sd*9.55)]+[(dc[0]+20.5*math.cos(a),sd*20.5*math.sin(a)) for a in np.linspace(math.radians(28),math.radians(84),24)]).buffer(0); plate(B,'deckw',G,2.52,2); wall(B,'ribwall',G,0,2.52,1); wall(B,'ledwarm',G.buffer(.02),2.40,2.43,1)
        for q in np.linspace(0,1,9): boxm(B,'plantbox',*sorted((9.2+q*8.5,9.2+q*8.5+.95)),*sorted((sd*(13.2+q*1.2),sd*(13.9+q*1.2))),2.52,3.05)
    # --- stage with its mural
    xs=lambda y:8.75+.045*y*y*.6
    Y=np.linspace(-9.6,9.6,49); n=len(Y); 
    B.add('mural',[(xs(y),y,.0) for y in Y]+[(xs(y),y,2.7) for y in Y],[(i,i+1,n+i+1,n+i) for i in range(n-1)],[((y+9.6)/19.2*4,0) for y in Y]+[((y+9.6)/19.2*4,.56) for y in Y],True)
    B.add('deckw',[(xs(y)-.12,y,2.86) for y in Y]+[(19.6,y,2.86) for y in Y],[(i,n+i,n+i+1,i+1) for i in range(n-1)],[(y,0) for y in Y]+[(y,9) for y in Y])
    B.add('wood',[(xs(y)-.13,y,2.62) for y in Y]+[(xs(y)-.13,y,2.87) for y in Y],[(i,i+1,n+i+1,n+i) for i in range(n-1)],[(y,0) for y in Y]+[(y,.25) for y in Y],True); B.add('ledwarm',[(xs(y)-.135,y,2.59) for y in Y]+[(xs(y)-.135,y,2.625) for y in Y],[(i,i+1,n+i+1,n+i) for i in range(n-1)],None,True)
    for sd in (1,-1):
        # ramps of wood down to the sides
        A=[(xs(9.6)-.1,sd*9.6),(3.5,sd*13.6)]; 
        # the two white columns and their curved screens
        prof=[(.95,2.86),(.72,4.0),(.62,6.5),(.8,8.6),(1.5,10.2),(2.6,11.4)]; lathe(B,'white',prof,14.2,sd*6.4,0,40); lathe(B,'ledblue',[(1.0,2.9),(1.0,2.98)],14.2,sd*6.4,0,40)
        L=[]; 
        for s in np.linspace(0,1,24):
            z=3.1+7.6*s; y=sd*(5.1-1.75*math.sin(s*pi*.62)+.2*s); x=12.6-1.15*math.sin(s*pi*.8); L.append((x,y,z))
        L=np.array(L); w=np.array([.35,sd*-.93,0])*.95
        V=[p-w for p in L]+[p+w for p in L]; m=len(L); B.add('screen',V,[(i,m+i,m+i+1,i+1) if sd<0 else (i,i+1,m+i+1,m+i) for i in range(m-1)],[(0,i/m*3) for i in range(m)]+[(.6,i/m*3) for i in range(m)],True)
        o=np.array([.16,0,0]); B.add('black',[p-w+o for p in L]+[p+w+o for p in L],[(i,m+i,m+i+1,i+1) for i in range(m-1)],None,True)
        for q in (-1,1): tube(B,'black',[p+q*w*1.03+o*.5 for p in L],.09,8); 
        for i in range(0,m,3): tube(B,'truss',[L[i]-w*.9+o,L[i]+w*.9+o*3],.04,5)
        boxm(B,'black',12.3,13.2,*sorted((sd*3.2,sd*4.1)),2.86,4.0); boxm(B,'black',16.2,17.0,*sorted((sd*8.2,sd*9.4)),2.86,4.5)
        # lounge behind the columns
        for k in range(4): boxm(B,'plantbox',10.2+k*2.0,11.9+k*2.0,*sorted((sd*10.9,sd*11.6)),2.86,3.35)
    for y in np.linspace(-9.4,9.4,14): 
        if abs(y)>5.6: tube(B,'steel',[(xs(y)+.15,y,2.86),(xs(y)+.15,y,3.95)],.022,6)
    for sd in (1,-1): tube(B,'steel',[(xs(y)+.15,sd*y,3.95) for y in np.linspace(5.8,9.4,8)],.028,6); V=[(xs(y)+.15,sd*y,z) for z in (2.95,3.85) for y in np.linspace(5.8,9.4,8)]; B.add('pane',V,[(i,i+1,9+i,8+i) for i in range(7)])
    # --- the bar wall behind the audience
    zb=top; xb=-13.2; 
    for y in np.arange(-11,11,1.0): boxm(B,'ribs',xb-.5,xb-.38,y+.04,y+.22,zb,zb+5.2); boxm(B,'ribs',xb-.5,xb-.38,y+.54,y+.72,zb,zb+5.2)
    boxm(B,'panelwall',xb-.8,xb-.5,-13,13,zb,zb+9); boxm(B,'barfront',xb+.9,xb+1.5,-6,6,zb,zb+1.05,mats=dict(t='bartop')); boxm(B,'bartop',xb+.8,xb+1.62,-6.1,6.1,zb+1.05,zb+1.11); boxm(B,'ledwarm',xb+1.505,xb+1.515,-5.9,5.9,zb+.12,zb+.15)
    for z in (1.35,1.85,2.35): boxm(B,'wood',xb-.36,xb-.08,-5.4,5.4,zb+z,zb+z+.04); boxm(B,'ledwarm',xb-.34,xb-.32,-5.4,5.4,zb+z-.02,zb+z-.005)
    for z in (1.39,1.89,2.39):
        for y in np.arange(-5.2,5.2,.17):
            if r.random()<.86: hh=r.uniform(.22,.34); lathe(B,['bot1','bot2','bot3','bot4'][int(r.integers(4))],[(.038,0),(.038,hh*.62),(.014,hh*.78),(.014,hh)],xb-.2+r.normal(0,.02),y,zb+z,10)
    boxm(B,'ledwarm2',xb-.52,xb-.36,-6.2,6.2,zb+5.2,zb+5.24)
    return B
def mats():
    def mural(name,k):
        m=pbr(name,(.012,.05,.075),.25); t=N(m,'ShaderNodeTexImage'); t.image=img('mural.png'); lk(m,t.outputs[0],bsdf(m).inputs['Emission Color']); bsdf(m).inputs['Emission Strength'].default_value=k; return m
    def roofpan():
        m=pbr('roofpan',(.40,.44,.52),.55); return m
    return dict(pane=lambda:glassm('pane',(.80,.86,.92)),white=lambda:pbr('white','ecebe8',.35),shade=lambda:pbr('shade','f2f1ee',.55),roofpan=roofpan,panelwall=lambda:pbr('panelwall','2a3038',.6),ledwhite=lambda:glow('ledwhite','ffffff',7),ledwarm=lambda:glow('ledwarm','ffb060',9),ledwarm2=lambda:glow('ledwarm2','ffb060',5),ledteal=lambda:glow('ledteal','2fd0ff',5),ledteal2=lambda:glow('ledteal2','35d6ff',4),ledblue=lambda:glow('ledblue','3a50ff',12),shell=lambda:pbr('shell','d8d8d8',.5),truss=lambda:pbr('truss','3a3d42',.4,.6),black=lambda:pbr('black','101114',.4),
     lensb=lambda:glow('lensb','5a78ff',16),lensp=lambda:glow('lensp','c45aff',16),lensw=lambda:glow('lensw','fff0d8',18),skyl=lambda:glow('skyl','8fb6e8',1.1),floor=lambda:tiles('floor','2c3a42','26333b','18222a',1.2,.16),deckw=lambda:teak('deckw',(.42,.40,.40),0,.45),riser=lambda:pbr('riser','1d2a33',.4),bench=lambda:pbr('benchb','241d1a',.5),slat=lambda:uvwood('slat',(.62,.52,.48),.42),dark=lambda:pbr('dark','191b1e',.4,.5),
     poolside=lambda:tiles('poolside','1c4c5c','173f4e','0e2c38',.12,.15),rimtop=lambda:tiles('rimtop','9fc3c9','8bb2ba','56808a',.12,.15),mosaic=lambda:tiles('mosaic','2f8296','25707f','154a58',.05,.1),stagewater=stagewater,mural=lambda:mural('mural',1.5),screen=lambda:mural('screen',3.0),wood=lambda:uvwood('woodr',(.95,.8,.66),.35),steel=lambda:pbr('steel','c9ccd0',.22,1),plantbox=lambda:uvwood('plantbox',(.7,.6,.5),.5),ribwall=lambda:uvwood('ribwall',(.62,.48,.38),.4),ribs=lambda:uvwood('ribs',(.75,.58,.45),.4),barfront=lambda:uvwood('barfront',(.55,.4,.32),.3),bartop=lambda:pbr('bartop','e4ddd0',.12),bot1=lambda:pbr('bot1','2f6b3a',.05,trans=.7),bot2=lambda:pbr('bot2','a8641e',.05,trans=.7),bot3=lambda:pbr('bot3','d8e6ea',.03,trans=.85),bot4=lambda:pbr('bot4','6a1f2a',.05,trans=.6))
def stagewater():
    m=pbr('stagewater',(.004,.018,.035),.02,ior=1.33); t=N(m,'ShaderNodeTexImage'); t.image=img('poolspot.png'); t.extension='CLIP'; mp=N(m,'ShaderNodeMapping'); g=N(m,'ShaderNodeNewGeometry'); mp.inputs['Scale'].default_value=(1/18,1/18,1); mp.inputs['Location'].default_value=(.5-4.5/18,.5,0); lk(m,g.outputs['Position'],mp.inputs[0]); lk(m,mp.outputs[0],t.inputs[0]); lk(m,t.outputs[0],bsdf(m).inputs['Emission Color']); bsdf(m).inputs['Emission Strength'].default_value=1.3; n=noise(m,1.6,3,coords(m)); bump(m,n.outputs[0],.22,.05); return m
def textures():
    from PIL import ImageDraw,ImageFilter
    r=np.random.default_rng(8); W,H=2048,1152; im=Image.new('RGB',(W,H),(5,26,40)); d=ImageDraw.Draw(im)   # currents drawn as flowing teal lines
    f=lambda x,y:math.sin(x*.0061)*1.3+math.sin(y*.011+x*.0031)*1.5+math.cos((x-y)*.0047)*1.1
    P2=2*math.pi
    f=lambda x,y:1.7*math.sin(P2*x/W*3+1.2*math.sin(P2*y/H*2))+1.4*math.cos(P2*y/H*2+P2*x/W*2)
    for k in range(900):
        x,y=r.uniform(0,W),r.uniform(0,H); L=int(r.uniform(18,90)); c=[(70,214,226),(36,140,190),(150,235,220),(28,96,160)][int(r.integers(4))]; w=int(r.choice([1,2,2,3,4])); q=[]
        for i in range(L): a=f(x,y); x+=math.cos(a)*6; y+=math.sin(a)*6; q.append((x,y))
        for ox in (-W,0,W):
            for oy in (-H,0,H): d.line([(a+ox,b+oy) for a,b in q],fill=c,width=w)
    im.filter(ImageFilter.GaussianBlur(.6)).save(T+'mural.png')
    im=Image.new('RGB',(1024,1024),(0,3,10)); d=ImageDraw.Draw(im); 
    def leafy(cx,cy,R,c,n=14):
        for k in range(n):
            a=2*math.pi*k/n; pts=[]
            for s in np.linspace(0,1,14): w=R*.13*math.sin(s*math.pi)**.8; pts.append((cx+math.cos(a)*R*s-math.sin(a)*w,cy+math.sin(a)*R*s+math.cos(a)*w))
            for s in np.linspace(1,0,14): w=-R*.13*math.sin(s*math.pi)**.8; pts.append((cx+math.cos(a)*R*s-math.sin(a)*w,cy+math.sin(a)*R*s+math.cos(a)*w))
            d.polygon(pts,fill=c)
    leafy(400,390,150,(120,225,255)); leafy(420,640,120,(150,60,235)); leafy(600,520,90,(40,110,255),11); im.filter(ImageFilter.GaussianBlur(5)).save(T+'poolspot.png')
EYE=(-8.35,-1.15,.42*4+1.62)
if __name__=='__main__':
    w,spp=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]; clear(); 
    if not os.path.exists(T+'mural.png') or len(sys.argv)>4: textures()
    world('dusk',1.0); B=build(); print('tris',B.tris()); load(B,'aq',mats=pick(mats())); o=seaplane(-41)
    r=np.random.default_rng(2)
    for sd in (1,-1):
        for k in range(4):
            for j in range(3): plant(['fern_02','shrub_03','calathea_orbifolia_01'][(k+j)%3],10.45+k*2.0+j*.42,sd*11.25,3.3,None,1.7)
        for q in np.linspace(0,1,9):
            for j in range(3): plant(['shrub_04','fern_02','anthurium_botany_01'][int(q*8+j)%3],9.38+q*8.5+j*.30,sd*(13.55+q*1.2),3.0,None,[2.2,1.5,1.4][int(q*8+j)%3])
        plant('pachira_aquatica_01',17.6,sd*10.6,2.86,None,1.7); 
    # sofas on the open row
    for a in (154,163,172,188,197,206): R=10.4+3*1.28+.45; q=math.radians(a); put('modern_arm_chair_01',4.5+R*math.cos(q),R*math.sin(q),1.26,q+math.pi/2+math.pi,1.0,mat=[fabric('coral','c8543f'),fabric('lagoon','2b8f95'),fabric('sun','d9a441')][a%3])
    for a in (158.5,167.5,192.5,201.5): R=10.4+3*1.28+.3; q=math.radians(a); put('side_table_01',4.5+R*math.cos(q),R*math.sin(q),1.26,q,.8)
    # light: blue washes on the roof, violet at the columns, warm spill at the bar
    for k in range(10): a=2*math.pi*k/10; spot((1+13*math.cos(a),13*math.sin(a),10.4),(1+5*math.cos(a+.4),5*math.sin(a+.4),15),900,95,[(.12,.22,1),(.30,.16,1),(.08,.42,1)][k%3],.3,1)
    for sd in (1,-1): spot((12.0,sd*7.6,3.2),(14.2,sd*6.4,9),900,60,(.28,.12,1),.2,1); lamp(18,sd*9,5.0,260,.4); area(12.5,sd*12.2,7.5,160,3,1.2,(0,0,0))
    spot((1,0,14.6),(4.5,0,0),2600,46,(.55,.75,1),.3,.8); spot((-6,9,11),(14,0,3.6),1500,34,(1,.72,.5),.2); spot((-6,-9,11),(14,0,3.6),1500,34,(1,.6,.85),.2)
    for a in np.linspace(-2.2,2.2,12): spot((1+15.5*math.cos(a),15.5*math.sin(a),9.2),(1+20*math.cos(a),20*math.sin(a),6.5),170,120,(1,.80,.62),.3,1)
    for y in (-8,-3,3,8): spot((-9,y,8.6),(-8,y,2),420,85,(1,.70,.42),.25,1)
    for y in (-4,0,4): lamp(-12.4,y,5.6,60,.12)
    pano_cam(EYE,0); shoot(out,w,spp=spp,noise_=.02 if w>2000 else .08,exp=float(os.environ.get('EXP','0')))
