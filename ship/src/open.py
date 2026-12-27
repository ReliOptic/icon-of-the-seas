# the open decks, stood on: the ship itself with what is near the eye made finely
from kit import *
Z=ship.DZ
def path_y(x): return 2.6*math.sin((x-130)/110*math.pi*3.1)
def cut(B,mat,keep):
    """drop faces of one material whose centre fails keep(x,y,z)"""
    for k in [k for k in B.m if k[0]==mat]:
        d=B.m[k]; V=np.concatenate(d['V']); d['F']=[f for f in d['F'] if keep(*V[list(f)].mean(0))]; d['V']=[V]; d['UV']=[np.concatenate(d['UV'])]
        if not d['F']: B.m.pop(k)
def nopost(B,mat,x0,x1,y0,y1):
    """take out upright posts of a material standing in a box"""
    for k in [k for k in B.m if k[0]==mat]:
        d=B.m[k]; V=np.concatenate(d['V']); f_=[]
        for f in d['F']:
            q=V[list(f)]; c=q.mean(0); e=np.ptp(q,axis=0)
            if not(x0<c[0]<x1 and y0<c[1]<y1 and e[2]>2.5 and max(e[0],e[1])<.6): f_.append(f)
        d['F']=f_; d['V']=[V]; d['UV']=[np.concatenate(d['UV'])]
def lounge(B,x,y,z,rot,c='cream',towel=None):
    """a deck lounger with slats, cushion and a rolled towel"""
    b=Bag(); prof=[(-.98,.33),(.15,.33),(.80,.80)]
    for (a,ha),(e,he) in zip(prof[:-1],prof[1:]):
        L=math.hypot(e-a,he-ha); n=np.array([-(he-ha),0,e-a])/L
        P=lambda s,t,h:(a+(e-a)*s+n[0]*h,t,ha+(he-ha)*s+n[2]*h); th=.10; w=.31
        q=[P(0,-w,0),P(1,-w,0),P(1,w,0),P(0,w,0),P(0,-w,th),P(1,-w,th),P(1,w,th),P(0,w,th)]; b.add(c,q,[(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7),(3,2,1,0)],None,False)
    for t in (-.34,.34): tube(b,'steel',[(-1.0,t,.30),(.15,t,.30),(.84,t,.79)],.022,8); [tube(b,'steel',[(u,t,.30),(u,t,0)],.02,8) for u in (-.85,.2)]
    if towel: tube(b,towel,[(-.75,-.24,.50),(-.75,.24,.50)],.075,14,cap=True)
    c_,s_=math.cos(rot),math.sin(rot); B.merge(b,lambda V:np.c_[V[:,0]*c_-V[:,1]*s_+x,V[:,0]*s_+V[:,1]*c_+y,V[:,2]+z])
def parasol(B,x,y,z,c='cream',r=1.6,h=2.5):
    n=8; tube(B,'woodp',[(x,y,z),(x,y,z+h+.35)],.03,10); lathe(B,'steel',[(.28,0),(.28,.05),(.05,.09)],x,y,z,20)
    for k in range(n):
        a0,a1=2*math.pi*k/n,2*math.pi*(k+1)/n; p=lambda R,a,zz:(x+R*math.cos(a),y+R*math.sin(a),z+zz); V=[];m=6
        for i in range(m+1):
            t=i/m
            for j in range(5): a=lerp(a0,a1,j/4); sag=.07*math.sin(j/4*math.pi)*t; V.append(p(r*t*(1-.05*math.sin(j/4*math.pi)*t),a,h+.35-.62*t**1.25-sag))
        B.add(c,V,[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(m) for j in range(4)],None,True); tube(B,'woodp',[p(.05,a0,h+.28),p(r*.97,a0,h-.30)],.010,5); A=[p(r*(1-.05*math.sin(j/4*math.pi)),lerp(a0,a1,j/4),h-.27-.07*math.sin(j/4*math.pi)) for j in range(5)]; B.add(c,A+[(q[0],q[1],q[2]-.12) for q in A],[(j,j+1,j+6,j+5) for j in range(4)],None,True)
MT=dict(cream=lambda:fabric('cream','efe9dc'),lagoon=lambda:fabric('lagoon','2b8f95'),coral=lambda:fabric('coral','d8613f'),sun=lambda:fabric('sun','e2b04a'),lime=lambda:fabric('limef','a7c44a'),sky=lambda:fabric('skyf','4aa3c9'),steel=lambda:pbr('steel','d2d5d8',.25,1),woodp=lambda:uvwood('woodp',(1,.85,.7),.4),white=lambda:pbr('whitep','efeeea',.4),stoneb=lambda:tiles('stoneb','b9ae9c','aa9f8d','8a8172',.4,.6),bulb=lambda:glow('bulb','ffcf8a',22),dark=lambda:pbr('darkp','1c1e21',.4),brass=lambda:pbr('brass','c89a52',.25,1),pane=lambda:glassm('pane',(.95,.97,.97)),ledwarm=lambda:glow('ledwarm','ffb060',6),paver=lambda:tiles('paverb','a79a88','8f8373','5d554a',.22,.45,gap=.008,bmp=.5),soil=lambda:pbr('soil','33281e',.95))
def scatter(names,pts,s=(1,1.4),z=0,r=np.random.default_rng(6)):
    for x,y in pts: plant(names[int(r.integers(len(names)))],x,y,z,r.random()*6.28,r.uniform(*s))
def park():
    X=170; ex=(X,path_y(X)-.25,Z[8]+1.72); world('dusk',1.5); near=lambda x:148<x<198
    def edit(B): cut(B,'shopfront',lambda x,y,z:not near(x)); [cut(B,m,lambda x,y,z:not(near(x) and abs(y)<8.0 and z<Z[8]+3)) for m in ('s_navy','limebar','brown','bluegrey')]; cut(B,'bed',lambda x,y,z:False); cut(B,'paver',lambda x,y,z:False); cut(B,'stone',lambda x,y,z:True)
    theship((X,0),75,edit=edit,skip=('shrub','lounger','umbrella','tree'),lamps=False); B=Bag(); r=np.random.default_rng(12); path,beds=props.park(); plate(B,'soil',beds,Z[8]+.30,1.5); plate(B,'paver',box(129,-8,241,8).difference(beds.buffer(-.02)),Z[8]+.095,2)
    # fronts of the restaurants, near the eye
    cols=['navyp','olive','oxblood','ink','linen']; names=[]
    for sd in (1,-1):
        for i,x in enumerate(np.arange(150,196,5.6)):
            c=cols[(i*2+(sd>0))%5]; y0=sd*7.75; f=lambda a,b,ya,yb,za,zb,m: boxm(B,m,x+a,x+b,*sorted((y0+sd*ya,y0+sd*yb)),Z[8]+.1+za,Z[8]+.1+zb)
            f(0,5.4,-.05,.25,0,.55,c); f(0,5.4,-.06,.25,2.55,3.05,c); f(.3,5.1,-.10,-.06,2.66,2.92,'ledpan')
            for q in (0,1.72,3.5,5.2): f(q,q+.2,-.06,.22,.55,2.55,c)
            quad(B,'pane',(x+.2,y0+sd*.1,Z[8]+.65),(x+5.2,y0+sd*.1,Z[8]+.65),(x+5.2,y0+sd*.1,Z[8]+2.65),(x+.2,y0+sd*.1,Z[8]+2.65)); f(0,5.4,2.9,3.0,0,3.05,'inwall'); f(0,5.4,.25,3,-.02,0,'infloor'); f(0,.06,.25,3,0,3.05,'inwall'); f(0,5.4,.25,3,3.0,3.05,'inwall')
            f(.4,5,2.7,2.88,1.2,1.24,'woodp'); f(.4,5,2.7,2.88,1.7,1.74,'woodp'); f(.4,5,2.72,2.74,1.16,1.18,'ledwarm'); f(.4,5,2.72,2.74,1.66,1.68,'ledwarm'); f(.5,4.9,2.0,2.4,0,1.05,'woodp')
            for zz in (1.24,1.74):
                for q in np.arange(.5,4.9,.15):
                    if r.random()<.8: lathe(B,['bot1','bot2','bot3'][int(r.integers(3))],[(.035,0),(.035,.2),(.013,.26),(.013,.33)],x+q,y0+sd*2.8,Z[8]+.1+zz,8)
            for q in (1.2,2.7,4.2): tube(B,'dark',[(x+q,y0+sd*1.3,Z[8]+3.1),(x+q,y0+sd*1.3,Z[8]+2.45)],.008,5); sphere(B,'bulbs',(x+q,y0+sd*1.3,Z[8]+2.36),.09,12); lamp(x+q,y0+sd*1.3,Z[8]+2.2,16,.1)
            # striped awning
            for k in range(18):
                u0,u1=x+.05+k*.294,x+.05+(k+1)*.294; m='cream' if k%2 else c; za,zb=Z[8]+3.12,Z[8]+2.72; B.add(m,[(u0,y0-sd*.05,za),(u1,y0-sd*.05,za),(u1,y0-sd*1.15,zb),(u0,y0-sd*1.15,zb)],[(0,1,2,3)]); B.add(m,[(u0,y0-sd*1.15,zb),(u1,y0-sd*1.15,zb),(u1,y0-sd*1.15,zb-.18),((u0+u1)/2,y0-sd*1.15,zb-.23),(u0,y0-sd*1.15,zb-.18)],[(0,1,2,3,4)])
    # strings of bulbs over the path
    for x in np.arange(146,200,4.2):
        a=np.array([x,-7.6,Z[8]+4.6]); b=np.array([x+2.1,7.6,Z[8]+4.6]); c_=np.array([x+4.2,-7.6,Z[8]+4.6])
        for p,q in ((a,b),(b,c_)):
            L=[p+(q-p)*t-[0,0,.75*4*t*(1-t)] for t in np.linspace(0,1,25)]; tube(B,'dark',L,.007,4); [ (sphere(B,'bulb',l-[0,0,.07],.045,8)) for l in L[1::2]]
    load(B,'pk',mats=pick({**MT,'navyp':lambda:pbr('navyp','22364f',.35),'olive':lambda:pbr('olive','4c5a3c',.35),'oxblood':lambda:pbr('oxblood','6a2a2a',.35),'ink':lambda:pbr('ink','23282c',.35),'linen':lambda:pbr('linen','d9cfbd',.4),'ledpan':lambda:glow('ledpan','ffd9a6',2.2),'inwall':lambda:pbr('inwall','b98f68',.7),'infloor':lambda:teak('infl',(.7,.6,.5),0,.35),'bulbs':lambda:glow('bulbs','ffd29a',14),'bot1':lambda:pbr('bot1','2f6b3a',.05,trans=.7),'bot2':lambda:pbr('bot2','a8641e',.05,trans=.7),'bot3':lambda:pbr('bot3','d8e6ea',.03,trans=.85)}))
    pb=prep(beds.buffer(-.28)); pin=prep(beds.buffer(-1.0)); zz=Z[8]+.28
    def pts(n,x0,x1,p,dmin):
        L=[]; t=0
        while len(L)<n and t<9000:
            t+=1; x,y=r.uniform(x0,x1),r.uniform(-7.4,7.4)
            if p.contains(Point(x,y)) and all((x-a)**2+(y-b)**2>dmin**2 for a,b in L) and math.dist((x,y),ex[:2])>1.3: L.append((x,y))
        return L
    scatter(['calathea_orbifolia_01','anthurium_botany_01','fern_02','shrub_03','periwinkle_plant','shrub_04'],pts(520,152,192,pb,.40),(1.2,2.1),zz); scatter(['shrub_02','searsia_lucida','shrub_02','fern_02'],pts(150,132,240,pb,.9),(.7,1.25),zz); scatter(['fern_02','calathea_orbifolia_01','shrub_03','anthurium_botany_01'],pts(420,152,190,pb,.34),(1.6,2.6),zz); T_=[p for p in pts(200,134,206,pin,3.1) if math.dist(p,ex[:2])>3.9]; [plant('island_tree_01' if i%2 else 'island_tree_02',x,y,zz-.05,None,r.uniform(.85,1.2) if i%2 else r.uniform(1.0,1.45)) for i,(x,y) in enumerate(T_[:24])]; scatter(['pachira_aquatica_01','searsia_lucida'],[p for p in pts(60,148,196,pb,1.5) if math.dist(p,ex[:2])>3.2],(.8,1.25),zz)
    for x in np.arange(153,195,7.0):
        for sd in (1,-1):
            y=path_y(x+1.5)+sd*1.25
            if abs(y)<6 : put('modular_street_seating',x,y,Z[8]+.1,0,1) if False else None
    for x in np.arange(134,240,7.5): m=path_y(x); y=m+(2.5 if int(x)%2 else -2.5); lamp(x,y,Z[8]+3.4,420,.24)
    for x in np.arange(150,198,6): lamp(x,0,Z[8]+4.3,190,.3)
    for x in np.arange(152,196,2.9): sd=1 if int(x)%2 else -1; spot((x,path_y(x)+sd*2.7,Z[8]+.4),(x+.6,path_y(x)+sd*4.4,Z[8]+3.2),420,90,(1,.88,.68),.05,1)
    return ex,8,'dusk'
def hide():
    ex=(29.1,1.6,Z[15]+1.66); world('gold',1.0,az=192); sun(7.5,192,3.2,(1,.62,.32),.8); NIGHT[0]=.35
    theship((20,0),60,skip=('lounger',),lamps=False,edit=lambda B:[cut(B,'pool',lambda x,y,z:not(12<x<28 and abs(y)<7.5)),cut(B,'poolrim',lambda x,y,z:not(12<x<28 and abs(y)<7.8 and z<41.5))])
    B=Bag(); r=np.random.default_rng(4); P=smooth_poly([(26.5,5.8),(27.5,0),(26.5,-5.8),(18,-6.9),(14.5,-5.4),(13.2,0),(14.5,5.4),(18,6.9)]); z=Z[15]
    plate(B,'surf',P.buffer(.10),z+.015,.6); plate(B,'mosaic',P,z-1.25,1.2); wall(B,'mosaic',P,z-1.25,z+.02,1,flip=True); R=P.buffer(.55).difference(P); plate(B,'stoneb',R,z+.05,1); wall(B,'stoneb',P.buffer(.55),z,z+.05,1); wall(B,'stoneb',P,z-.2,z+.05,1,flip=True)
    # shelf seats inside the edge, a glass lip on the ocean side
    W=[(13.2+.02+1.3*(abs(y)/5.4)**2.2,y) for y in np.linspace(-5.3,5.3,26)]; V=[(x-.55,y,zz) for zz in (z-.1,z+.42) for x,y in W]; B.add('pane',V,[(i,i+1,27+i,26+i) for i in range(25)]); tube(B,'steel',[(x-.55,y,z+.43) for x,y in W],.02,8)
    for i,(y,c,t) in enumerate(((-7.9,'cream','coral'),(-8.9,'cream','sun'),(9.2,'cream','lagoon'),(8.2,'cream','coral'))): lounge(B,25.3+(i%2)*.1,y+(.3 if y>0 else -.3),z,math.pi+r.normal(0,.05),c,t); 
    for x in (22.6,19.8,17.0):
        for sd in (1,-1): lounge(B,x,sd*(8.75+(22-x)*.02),z,-sd*math.pi/2+math.pi*0+r.normal(0,.05),'cream',['coral','sun','lagoon','sky'][int(r.integers(4))])
    for x,sd in ((21.2,1),(18.4,-1),(24.0,-1)): parasol(B,x,sd*9.7,z,'cream',1.6)
    # daybeds near the eye
    for x,y in ((31.2,-3.4),(31.2,5.4)):
        boxm(B,'woodp',x-1.1,x+1.1,y-1.0,y+1.0,z,z+.26); 
        b=rrect(x-1.02,x+1.02,y-.94,y+.94,.12); plate(B,'cream',b,z+.44,.3); wall(B,'cream',b,z+.26,z+.44,.2)
        for a in (-1,1):
            for c in (-1,1): boxm(B,'woodp',x+a*1.03-.04,x+a*1.03+.04,y+c*.95-.04,y+c*.95+.04,z,z+2.25)
        for q in np.linspace(-1.05,1.05,12): boxm(B,'woodp',x+q-.03,x+q+.03,y-1.05,y+1.05,z+2.25,z+2.31)
    load(B,'hd',mats=pick({**MT,'surf':surfwater,'mosaic':lambda:tiles('mosa','3fb3c4','2f9fb5','a7dbe0',.10,.2,gap=.004)}))
    for x,y in ((31.2,-3.4),(31.2,5.4)): put('throw_pillows_01',x+.55,y,z+.44,math.pi/2,1.0)
    for x,y in ((28.9,-6.6),(28.9,7.6),(16.4,-8.4),(16.4,8.4)): put('potted_plant_02',x,y,z,r.random()*6,1.7)
    for x,y in ((30.2,1.2),(24.2,-8.6),(24.2,8.7)): put('side_table_01',x,y,z,.3,.75)
    for y in np.linspace(-5,5,6): lamp(20.5+abs(y)*.4,y,z-1.0,16,.12,(.55,.95,1))
    return ex,180,'gold'
def surfwater():
    m=bpy.data.materials.new('x_surf'); m.use_nodes=True; b=bsdf(m); b.inputs['Base Color'].default_value=(.80,.97,.98,1); b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=0.0; b.inputs['IOR'].default_value=1.33; c=coords(m); a=noise(m,1.5,3,c); w=noise(m,5,2,c); s=N(m,'ShaderNodeMath'); s.operation='MULTIPLY_ADD'; lk(m,w.outputs[0],s.inputs[0]); s.inputs[1].default_value=.25; lk(m,a.outputs[0],s.inputs[2]); bump(m,s.outputs[0],.35,.10)
    o=[n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL'][0]; mx=N(m,'ShaderNodeMixShader'); lp=N(m,'ShaderNodeLightPath'); t=N(m,'ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.75,.95,.97,1); lk(m,lp.outputs['Is Shadow Ray'],mx.inputs[0]); lk(m,b.outputs[0],mx.inputs[1]); lk(m,t.outputs[0],mx.inputs[2]); lk(m,mx.outputs[0],o.inputs[0]); return m
def thrill():
    ex=(91.5,2.6,Z[16]+1.70); world('day',1.15,az=75); sun(47,75,4.6,(1,.95,.86)); NIGHT[0]=.0
    pbr('golf','8fae5a',.95); m=XM['golf']; q=noise(m,.35,2,coords(m)); lk(m,ramp(m,q.outputs[0],S('7ea24c'),S('d8c492'),.47,.52),bsdf(m).inputs['Base Color']); q2=noise(m,90,3,coords(m)); bump(m,q2.outputs[0],.6,.02)
    pbr('greydeck','88aaaa',.7); m=XM['greydeck']; q=noise(m,.16,1.2,coords(m)); K=N(m,'ShaderNodeValToRGB'); K.color_ramp.interpolation='CONSTANT'; e=K.color_ramp.elements; e[0].position=0; e[0].color=(*S('2f93b4'),1); e[1].position=.44; e[1].color=(*S('66bccb'),1); [setattr(e.new(p),'color',(*S(c),1)) for p,c in ((.50,'e0cfa4'),(.57,'e88f4a'),(.60,'e0cfa4'))]; lk(m,q.outputs[0],K.inputs[0]); lk(m,K.outputs[0],bsdf(m).inputs['Base Color']); q2=noise(m,120,3,coords(m)); bump(m,q2.outputs[0],.5,.01)
    for nm,cs in (('murala',('20306e','2c5fb0','30a7c4','f0d06a','e8743c','c22f73')),('muralb',('e8743c','f0a24a','c22f73','30a7c4','20306e','2c5fb0'))):
        pbr(nm,'20306e',.55); m=XM[nm]; w=N(m,'ShaderNodeTexWave'); w.inputs['Scale'].default_value=.055; w.inputs['Distortion'].default_value=7; w.inputs['Detail'].default_value=.6; w.inputs['Detail Scale'].default_value=.35; lk(m,coords(m),w.inputs['Vector']); K=N(m,'ShaderNodeValToRGB'); K.color_ramp.interpolation='CONSTANT'; e=K.color_ramp.elements; e[0].position=0; e[0].color=(*S(cs[0]),1); e[1].position=.2; e[1].color=(*S(cs[1]),1); [setattr(e.new(.2+.15*(n+1)),'color',(*S(c),1)) for n,c in enumerate(cs[2:])]; lk(m,w.outputs['Fac'],K.inputs[0]); lk(m,K.outputs[0],bsdf(m).inputs['Base Color'])
    theship((72,-4),80,lamps=False,skip=('umbrella',)); B=Bag(); r=np.random.default_rng(4); z=Z[16]
    for i,x in enumerate(np.arange(88.2,99,1.05)): lounge(B,x,-5.6,z,math.pi/2+r.normal(0,.04),['lime','sky','sun'][i%3],['coral','cream','lagoon'][i%3])
    for i,x in enumerate(np.arange(52,59,1.05)): lounge(B,x,8.6,z,-math.pi/2+r.normal(0,.04),['lime','sky','sun'][i%3],['coral','cream','lagoon'][i%3])
    for x,y in ((89.8,-4.3),(94.1,-4.3),(98.3,-4.3),(53.0,9.9),(56.8,9.9)): parasol(B,x,y,z,['coral','cream','sky'][int(x)%3],1.55)
    # the holes and flags of the golf course, water jets of the splash bay
    for x,y in ((63.2,14.2),(71.2,12.4),(58.6,17.5)): 
        plate(B,'putt',Point(x,y).buffer(1.9,quad_segs=10),z+.03,.8); lathe(B,'white',[(.075,.032),(.06,.032)],x,y,z,20); tube(B,'steel',[(x,y,z),(x,y,z+1.5)],.012,8); B.add('coral',[(x,y,z+1.5),(x+.42,y+.04,z+1.38),(x,y,z+1.24)],[(0,1,2)])
    for x,y in ((64.9,12.6),(70.4,11.3)): sphere(B,'white',(x,y,z+.055),.022,12)
    load(B,'th',mats=pick({**MT,'putt':lambda:shipmat('green')}))
    for x,y in ((61.6,8.2),(73.6,8.0),(86.9,-5.4),(86.6,7.4),(100.6,-5.2)): put('potted_plant_02',x,y,z,r.random()*6,1.9)
    return ex,247,'day'
def bay():
    ex=(187.6,-13.6,Z[15]+1.66); world('day',1.9,az=-80); sun(23,-80,5.4,(1,.90,.76)); NIGHT[0]=.0
    theship((168,-10),70,lamps=False,skip=('umbrella',),edit=lambda B:[cut(B,'pool',lambda x,y,z:not(141<x<186 and -21<y<-10.5 and z<41)),cut(B,'poolrim',lambda x,y,z:not(141<x<186 and -21<y<-10.5 and z<40.62)),nopost(B,'white',170,192,-22,-9)]); B=Bag(); r=np.random.default_rng(4); z=Z[15]
    P=smooth_poly([(185,-13.5),(178,-11.6),(163.5,-11.0),(149,-11.6),(142,-13.5),(146,-18.3),(163.5,-20.2),(181,-18.3)]); plate(B,'surf',P.buffer(.1),z+.01,.8); plate(B,'mosaic',P,z-1.1,1.2); wall(B,'mosaic',P,z-1.1,z+.02,1,flip=True); R=P.buffer(.5).difference(P); plate(B,'stoneb',R,z+.05,1); wall(B,'stoneb',P,z-.2,z+.05,1,flip=True)
    for i in range(7): lounge(B,181.6-i*1.0,-9.3+.02*i,z,-math.pi/2+r.normal(0,.04),['cream','sky'][i%2],['coral','sun','lagoon'][i%3])
    for x in (180.6,177.4,184.4): parasol(B,x,-8.2,z,['sky','cream','sun'][int(x)%3],1.6)
    for x,y in ((179.8,-15.2),(177.6,-16.6),(182,-16.4)): lounge(B,x,y,z-.36,r.uniform(2.6,3.6),'cream')
    load(B,'by',mats=pick({**MT,'surf':surfwater,'mosaic':lambda:tiles('mosa','5fdcea','49cbe0','d2f6f6',.12,.2,gap=.004)}))
    for x,y in ((187.6,-8.4),(190.4,-13.4),(186.2,-20.6)): put('potted_plant_02',x,y,z,r.random()*6,1.9)
    for x in np.arange(148,182,5): o=lamp(x,-15.6,Z[15]-.8,60,.2,(.7,.97,1)); o.visible_transmission=o.visible_glossy=o.visible_camera=False
    return ex,181,'day'
def surf():
    ex=(44.5,1.2,Z[7]+1.72); world('dusk',1.5); z=Z[7]+.06
    pbr('surffl','2f93b4',.32,coat=.0); m=XM['surffl']; q=noise(m,.20,1.0,coords(m)); K=N(m,'ShaderNodeValToRGB'); K.color_ramp.interpolation='CONSTANT'; e=K.color_ramp.elements; e[0].position=0; e[0].color=(*S('237f9c'),1); e[1].position=.42; e[1].color=(*S('4fb0be'),1); [setattr(e.new(p),'color',(*S(c),1)) for p,c in ((.50,'e2c98f'),(.565,'e0783c'),(.60,'e2c98f'),(.66,'4fb0be'))]; lk(m,q.outputs[0],K.inputs[0]); lk(m,K.outputs[0],bsdf(m).inputs['Base Color']); w=noise(m,.8,2,coords(m)); lk(m,ramp(m,w.outputs[0],(.06,)*3,(.42,)*3,.42,.58),bsdf(m).inputs['Roughness'])
    theship((58,0),60,skip=('lounger','umbrella'),lamps=False); B=Bag(); r=np.random.default_rng(3)
    P=box(6,-9.2,100,9.2); plate(B,'surffl',P,z+.012,2)
    # bulbs: round the carousel's edge and up its roof, over the arches, along the balconies
    for k in range(48): a=2*math.pi*k/48; sphere(B,'bulb',(63+5.86*math.cos(a),5.86*math.sin(a),z+3.66),.055,8)
    for k in range(16):
        a=2*math.pi*k/16
        for q in np.linspace(.12,.95,9): sphere(B,'bulb',(63+lerp(5.8,.3,q)*math.cos(a),lerp(5.8,.3,q)*math.sin(a),z+lerp(4.44,6.64,q)),.035,8)
    for k in range(5):
        x=40+k*2.6
        for a in np.linspace(.12,math.pi-.12,13): sphere(B,'bulb',(x-.15,-4+4*math.cos(a),z+3.1*math.sin(a)),.04,8)
    for x in np.arange(30,96,6.5): 
        a=np.array([x,-8.6,z+9.4]); b=np.array([x+3.2,8.6,z+9.4]); L=[a+(b-a)*t-[0,0,1.1*4*t*(1-t)] for t in np.linspace(0,1,27)]; tube(B,'dark',L,.008,4); [sphere(B,'bulb',l-[0,0,.08],.06,8) for l in L[1::2]]
    for x,y,c in ((52.5,5.9,'coral'),(56.5,-6.2,'sun'),(70.8,6.1,'lagoon'),(50.0,-6.4,'sky')): parasol(B,x,y,z,c,1.5)
    for x,y,c in ((49.2,6.5,'coral'),(50.6,6.7,'sun')): lounge(B,x,y,z,-1.4+r.normal(0,.1),c,'cream')
    load(B,'sf',mats=pick({**MT,'surffl':lambda:XM['surffl']}))
    for x,y in ((52.6,5.0),(56.4,-5.4)): put('outdoor_table_chair_set_01',x,y,z,r.random()*6,1)
    for x,y in ((47.6,-6.9),(54.6,7.0),(71,-6.8)): put('potted_plant_02',x,y,z,r.random()*6,2.0)
    for k in range(8): a=k*math.pi/4; lamp(63+3.4*math.cos(a),3.4*math.sin(a),z+3.5,70,.12)
    for x in np.arange(36,96,8): lamp(x,0,z+7.6,210,.4,(1,.86,.7))
    for k in range(5): lamp(40.6+k*2.6,-4,z+2.8,34,.15,(1,.86,.7))
    return ex,0,'dusk'
if __name__=='__main__':
    k,w,spp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; clear(); p,h,_=globals()[k](); pano_cam(p,h); shoot(out,w,spp=spp,noise_=.02 if w>2000 else .08,exp=float(os.environ.get('EXP','0')),bounces=8)
