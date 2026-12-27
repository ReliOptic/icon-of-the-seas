# an ocean view balcony stateroom, deck 10, at dusk. x toward the sea, y to the left
from kit import *
W2,L0,H=1.52,6.35,2.18
def bev(n,x0,x1,y0,y1,z0,z1,mat,r=.02,seg=4):
    B=Bag(); boxm(B,'a',x0,x1,y0,y1,z0,z1); V=np.concatenate(list(B.m.values())[0]['V']); 
    me=bpy.data.meshes.new(n); c=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]; me.from_pydata(c,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); me.materials.append(mat); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); m=o.modifiers.new('b','BEVEL'); m.width=min(r,(x1-x0)/2.1,(y1-y0)/2.1,(z1-z0)/2.1); m.segments=seg; [setattr(p,'use_smooth',True) for p in me.polygons]
    uv=me.uv_layers.new(name='UVMap'); 
    for p in me.polygons:
        for li in p.loop_indices: v=me.vertices[me.loops[li].vertex_index].co; nz=p.normal; uv.data[li].uv=(v.x,v.y) if abs(nz.z)>.5 else ((v.x,v.z) if abs(nz.y)>.5 else (v.y,v.z))
    me.update(); return o
def pillow(x,y,z,a,b,c,mat,rot=(0,0,0),seed=0):
    r=np.random.default_rng(seed); n,m=40,24; V=[]; sg=lambda v,e:np.sign(v)*abs(v)**e
    for j in range(m+1):
        t=-math.pi/2+math.pi*j/m
        for i in range(n):
            p=2*math.pi*i/n; X=a*sg(math.cos(p),.42)*sg(math.cos(t),.55); Y=b*sg(math.sin(p),.42)*sg(math.cos(t),.55); q=(abs(X)/a)**4+(abs(Y)/b)**4; V.append((X,Y,c*math.sin(t)*(1-.55*min(1,q))+.012*math.sin(X*19+seed)*math.cos(Y*15+seed*2)*math.cos(t)))
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)]; me=bpy.data.meshes.new('pl'); me.from_pydata(V,[],F); me.materials.append(mat); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new('pl',me); o.location=(x,y,z); o.rotation_euler=rot; bpy.context.scene.collection.objects.link(o)
def drape(name,x0,x1,y0,y1,z,drop,mat,sides='xXyY',seed=0,amp=.012,step=.03,lift=0):
    """a cloth laid on a bed: flat on top, folded over the named sides"""
    r=np.random.default_rng(seed); ph=r.uniform(0,6.28,8); U=np.arange(x0-(drop if 'x' in sides else 0),x1+(drop if 'X' in sides else 0)+1e-6,step); Vv=np.arange(y0-(drop if 'y' in sides else 0),y1+(drop if 'Y' in sides else 0)+1e-6,step); R=.05
    def fold(p,a,b):
        d=a-p if p<a else (p-b if p>b else 0); s=-1 if p<a else 1; e=a if p<a else b
        if d<=0: return p,0,0
        if d<R*1.57: th=d/R; return e+s*R*math.sin(th),R*(1-math.cos(th)),d
        return e+s*(R+.03*(d-R*1.57)),R+(d-R*1.57),d
    P=[]
    for v in Vv:
        for u in U:
            X,dx,ex=fold(u,x0,x1); Y,dy,ey=fold(v,y0,y1); w=amp*(math.sin(u*9+ph[0]+2*math.sin(v*4+ph[1]))+.6*math.sin(v*13+ph[2]+1.5*math.sin(u*5+ph[3]))+.5*math.sin((u+v)*17+ph[4])); hang=min(1,(ex+ey)/.25)
            if ey>.06: Y+=(1 if v>y1 else -1)*.028*hang*math.sin(u*21+ph[5]+math.sin(u*6))
            if ex>.06: X+=(1 if u>x1 else -1)*.028*hang*math.sin(v*21+ph[6]+math.sin(v*6))
            P.append((X,Y,z+lift+w*(1-hang)-max(dx,dy)-.35*min(dx,dy)*0))
    n=len(U); m=len(Vv); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m-1) for i in range(n-1)]; me=bpy.data.meshes.new(name); me.from_pydata(P,[],F); me.materials.append(mat); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.022; s2=o.modifiers.new('d','SUBSURF'); s2.levels=1; s2.render_levels=1
def curtain(x,ya,yb,z0,z1,mat,n=9,amp=.045):
    ys=np.linspace(ya,yb,n*14); V=[(x+amp*math.sin((y-ya)/(yb-ya)*2*math.pi*n)*(.7+.3*(1-t))+.01*math.sin(y*9),y+.012*math.sin(t*5),z0+(z1-z0)*t) for t in np.linspace(0,1,8) for y in ys]; k=len(ys); B=Bag(); B.add('c',V,[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(7) for i in range(k-1)],None,True); load(B,'cu',mats=lambda n_:mat)
def carpet():
    m=pbr('carpet',rough=1,sheen=.4); c=coords(m); w=N(m,'ShaderNodeTexWave'); w.inputs['Scale'].default_value=1.1; w.inputs['Distortion'].default_value=5; w.inputs['Detail'].default_value=2; w.inputs['Detail Scale'].default_value=.7; lk(m,c,w.inputs['Vector']); n=noise(m,240,2,c); k=ramp(m,w.outputs['Fac'],S('3f5566'),S('6d8794'),.35,.75); lk(m,k,bsdf(m).inputs['Base Color']); bump(m,n.outputs[0],.8,.006); return m
def art():
    from PIL import ImageDraw,ImageFilter
    r=np.random.default_rng(21); W,H_=1200,520; Y,X=np.mgrid[0:H_,0:W]; im=np.zeros((H_,W,3)); top=np.array([236,205,184.]); 
    im[:]=top; cols=[(214,168,150),(186,150,156),(132,146,166),(84,128,146),(46,102,122),(24,72,96),(14,48,72)]
    for i,c in enumerate(cols):
        b=H_*(.30+.10*i)+18*np.sin(X/W*2*np.pi*(1+.35*i)+i*1.3)+7*np.sin(X/W*2*np.pi*(4+i)+i*2.1); a=np.clip((Y-b)/2.5,0,1)[...,None]; tex=1+.05*np.sin((Y-b)/3.2+4*np.sin(X/90+i))[...,None]; im=im*(1-a)+np.array(c)*tex*a
    Image.fromarray(np.clip(im+r.normal(0,3,im.shape),0,255).astype('uint8')).save(T+'art.png')
def build():
    M=lambda n:XM[n]; r=np.random.default_rng(3)
    wall_=pbr('wallp','e2d9ca',.75); oak=uvwood('oak',(1.25,1.32,1.42),.42); wal=uvwood('walnut',(.56,.50,.46),.38); lin=fabric('linen','f1ece2'); teal=fabric('teal','2f6f7c'); corl=fabric('corl','c2705a'); snd=fabric('sand','cdb99c'); sheer=pbr('sheer','f6f1e8',.9,alpha=.42); drap=fabric('drap','8fa3a8'); blk=pbr('blk','0c0d0f',.12); br=pbr('brass','c79a56',.25,1); wh=pbr('whitec','f0ede7',.45); st=pbr('steel','cfd2d5',.2,1); mir=pbr('mirror',(.92,.92,.92),.0,1); ceil=pbr('ceilc','efece6',.8); led=glow('ledc','ffd09a',4); pane=glassm('pane',(.96,.98,.98)); carpet(); art()
    ar=pbr('art',rough=.6); t=N(ar,'ShaderNodeTexImage'); t.image=img('art.png'); uv=N(ar,'ShaderNodeTexCoord'); lk(ar,uv.outputs['UV'],t.inputs[0]); lk(ar,t.outputs[0],bsdf(ar).inputs['Base Color'])
    B=Bag(); quad(B,'carpet',(0,-W2,0),(L0,-W2,0),(L0,W2,0),(0,W2,0)); quad(B,'ceilc',(0,W2,H),(L0,W2,H),(L0,-W2,H),(0,-W2,H)); quad(B,'wallp',(0,W2,0),(0,-W2,0),(0,-W2,H),(0,W2,H)); quad(B,'wallp',(L0,W2,0),(0,W2,0),(0,W2,H),(L0,W2,H)); quad(B,'wallp',(0,-W2,0),(L0,-W2,0),(L0,-W2,H),(0,-W2,H))
    load(B,'rm',mats=lambda n:XM[n])
    # panelled wall behind the bed, with light along its top
    hx0,hx1=2.35,4.72
    for i,x in enumerate(np.linspace(hx0,hx1,7)[:-1]): bev('hp',x+.006,x+(hx1-hx0)/6-.006,W2-.10,W2,.30,1.18,teal,.03)
    bev('ht',hx0-.02,hx1+.02,W2-.11,W2,1.185,1.215,oak,.006); bev('hl',hx0,hx1,W2-.10,W2-.085,1.217,1.228,led,.002)
    bev('pan',hx0-.02,hx1+.02,W2-.02,W2,1.22,H,oak,.003)
    bev('fr',2.86,4.21,W2-.055,W2-.02,1.38,1.98,br,.004); A=Bag(); quad(A,'art',(4.19,W2-.058,1.40),(2.88,W2-.058,1.40),(2.88,W2-.058,1.96),(4.19,W2-.058,1.96),uv=(1,0,0,1)); load(A,'ar',mats=lambda n:ar)
    # bed: 1.8 by 2.0, head to the left wall
    bx0,bx1,by0,by1=2.64,4.44,-.52,W2-.12
    bev('base',bx0+.03,bx1-.03,by0+.05,by1,.10,.30,wal,.02); bev('matt',bx0,bx1,by0,by1,.30,.58,lin,.07); drape('duvet',bx0,bx1,by0,by1-.52,.585,.36,lin,'xXy',2,.010); drape('throw',bx0-.005,bx1+.005,by0+.10,by0+.62,.622,.30,corl,'xX',5,.006)
    for i,(x,w) in enumerate(((3.09,.37),(3.99,.37))): pillow(x,by1-.20,.76,w,.13,.20,lin,(math.radians(62),0,0),i+1); pillow(x+.01,by1-.40,.735,w*.96,.13,.18,lin,(math.radians(50),0,.03),i+4)
    pillow(3.36,by1-.60,.735,.23,.11,.19,teal,(math.radians(48),0,.12),8); pillow(3.74,by1-.59,.735,.23,.11,.19,snd,(math.radians(48),0,-.08),9)
    for sx in (bx0-.26,bx1+.27): # side tables with their lamps
        bev('nt',sx-.21,sx+.21,W2-.52,W2-.10,.42,.47,wal,.008); bev('nd',sx-.20,sx+.20,W2-.50,W2-.10,.24,.42,oak,.006); tube(C:=Bag(),'brass',[(sx,W2-.16,1.02),(sx,W2-.30,1.02),(sx,W2-.30,.98)],.010,10); lathe(C,'shade',[(.055,.80),(.085,.98)],sx,W2-.30,0,32); sphere(C,'bulbc',(sx,W2-.30,.88),.028,14); load(C,'lp',mats=pick(dict(brass=lambda:br,shade=lambda:pbr('shadec','fff0d8',.8,em='ffc98a',emk=1.6),bulbc=lambda:glow('bulbc','ffd29a',30)))); lamp(sx,W2-.30,.86,7,.04)
    [bev('bk',bx0-.36+q*.008,bx0-.36+.15,W2-.47+q*.006,W2-.26,.47+q*.022,.489+q*.022,[teal,snd,corl][q],.003) for q in range(3)]; put('ceramic_vase_03',bx1+.33,W2-.40,.47,0,.62)
    # sofa by the window
    put('sofa_02',5.52,W2-.46,0,0,.82,mat=snd); pillow(5.18,W2-.42,.60,.20,.09,.18,teal,(math.radians(70),0,.2),11); pillow(5.86,W2-.42,.60,.20,.09,.18,corl,(math.radians(70),0,-.2),12)
    put('coffee_table_round_01',5.50,.05,0,.5,.62)
    # desk, mirror and screen along the right wall
    dy=-W2; bev('top',2.75,5.55,dy,dy+.46,.72,.76,wal,.008); bev('dr1',2.77,3.42,dy,dy+.43,.12,.715,oak,.006); bev('dr2',4.90,5.53,dy,dy+.43,.12,.715,oak,.006)
    for z in (.315,.515): bev('gap',2.76,3.425,dy+.425,dy+.434,z,z+.006,blk,.001); bev('gap',4.89,5.535,dy+.425,dy+.434,z,z+.006,blk,.001)
    for x0 in (2.98,5.10): [bev('hn',x0,x0+.22,dy+.435,dy+.45,z,z+.012,br,.004) for z in (.235,.435,.635)]
    bev('pw',2.75,5.55,dy,dy+.02,.76,H,oak,.003); bev('tv',3.95,5.38,dy+.045,dy+.075,1.02,1.83,blk,.008); bev('tvb',3.99,5.34,dy+.02,dy+.03,1.06,1.79,led,.001)
    Cc=Bag(); lathe(Cc,'mirror',[(.01,0),(.34,0)],0,0,0,64); lathe(Cc,'brass',[(.34,-.01),(.365,-.01),(.365,.02),(.34,.02)],0,0,0,64); T3=lambda V:np.c_[V[:,0]+3.28,dy+.04+V[:,2],V[:,1]+1.42]; Bm=Bag(); Bm.merge(Cc,T3); load(Bm,'mi',mats=pick(dict(mirror=lambda:mir,brass=lambda:br)))
    put('dining_chair_02',4.05,dy+.62,0,math.pi+.35,.92,mat=None); put('ceramic_vase_01',2.95,dy+.22,.76,.2,.8); put('book_encyclopedia_set_01',4.62,dy+.16,.76,0,.0001) if False else None; put('desk_lamp_arm_01',5.28,dy+.20,.76,2.2,.8); put('wooden_bowl_01',3.62,dy+.24,.76,0,.8); [put('food_pears_asian_01',3.62+a,dy+.24+b,.80,a*40,.8) for a,b in ((0,0),(.05,.03),(-.05,.02))]
    # wardrobe, bath and the way in, behind the eye
    for i in range(3): bev('wd',.55+i*.56,.55+i*.56+.55,W2-.58,W2,.02,H-.02,oak,.004); bev('wh',.55+i*.56+(.05 if i%2 else .47),.55+i*.56+(.08 if i%2 else .50),W2-.60,W2-.58,.85,1.25,br,.004)
    bev('bath',.02,2.12,-W2,-.38,0,H,wall_,.01); bev('bd',.85,1.65,-.385,-.36,.02,2.03,oak,.004); bev('bh',1.54,1.58,-.36,-.32,.95,1.12,br,.004); Bm=Bag(); quad(Bm,'mirror',(2.125,-.45,.35),(2.125,-1.42,.35),(2.125,-1.42,2.0),(2.125,-.45,2.0)); load(Bm,'m2',mats=lambda n:mir)
    bev('door',0,.03,-.32,.52,.0,2.05,wal,.004); bev('dh',.03,.07,.38,.42,.95,1.10,br,.004); bev('peep',.031,.04,.08,.12,1.50,1.54,br,.004)
    # ceiling: cove round the edge, downlights
    for a in ((2.3,L0-.12,W2-.16,W2-.145),(2.3,L0-.12,-W2+.145,-W2+.16)): bev('cv',a[0],a[1],a[2],a[3],H-.035,H-.02,led,.002)
    bev('drop',2.25,L0-.1,-W2+.17,W2-.17,H-.05,H-.001,ceil,.01)
    Bd=Bag()
    for x,y in ((.5,.1),(1.3,.1),(2.0,.1),(2.9,-.7),(4.0,-.7),(5.1,-.7),(5.1,.7)): lathe(Bd,'downc',[(.01,0),(.04,0)],x,y,H-.052 if x>2.25 else H-.002,20); lathe(Bd,'brass',[(.04,0),(.055,-.004)],x,y,H-.052 if x>2.25 else H-.002,24); spot((x,y,H-.08),(x,y,0),62,100,(1,.84,.66),.03,.9)
    load(Bd,'dl',mats=pick(dict(downc=lambda:glow('downc','ffdcb0',25),brass=lambda:br)))
    # window wall and balcony
    G=Bag(); fr=.045
    for y in (-W2+.03,-.02,W2-.03): boxm(G,'alu',L0-.03,L0+.03,y-fr/2,y+fr/2,0,H)
    boxm(G,'alu',L0-.03,L0+.03,-W2,W2,0,.05); boxm(G,'alu',L0-.03,L0+.03,-W2,W2,H-.07,H); boxm(G,'pane',L0-.004,L0+.004,-.0,W2-.05,.05,H-.07); boxm(G,'pane',L0+.02,L0+.026,-.10,W2-.55,.05,H-.07) if False else None; tube(G,'steel',[(L0-.07,.06,.85),(L0-.07,.06,1.25)],.012,10)
    bz=1.62; quad(G,'teakb',(L0+.03,-W2,-.02),(L0+bz,-W2,-.02),(L0+bz,W2,-.02),(L0+.03,W2,-.02)); quad(G,'whitec',(L0+.03,W2,H+.05),(L0+bz,W2,H+.05),(L0+bz,-W2,H+.05),(L0+.03,-W2,H+.05))
    for sd in (1,-1): boxm(G,'whitec',L0+.03,L0+bz-.08,*sorted((sd*W2,sd*(W2+.05))),-.02,H+.05)
    boxm(G,'whitec',L0+bz-.02,L0+bz+.06,-30,30,-.36,-.02); boxm(G,'whitec',L0+bz-.02,L0+bz+.06,-30,30,H+.05,H+.40)
    boxm(G,'pane',L0+bz-.05,L0+bz-.038,-W2,W2,.05,1.06); boxm(G,'oakr',L0+bz-.09,L0+bz,-W2,W2,1.07,1.115); [boxm(G,'alu',L0+bz-.07,L0+bz-.03,y-.02,y+.02,-.02,1.07) for y in (-W2+.02,0,W2-.02)]
    load(G,'wn',mats=pick(dict(alu=lambda:pbr('alu','d9dadb',.3,.8),pane=lambda:pane,steel=lambda:st,teakb=lambda:teak('teakb',(.95,.92,.9)),whitec=lambda:wh,oakr=lambda:oak)))
    curtain(L0-.16,.92,W2-.02,.02,H-.06,sheer,6,.035); curtain(L0-.22,1.12,W2-.02,.02,H-.06,drap,5,.05); curtain(L0-.22,-W2+.02,-W2+.40,.02,H-.06,drap,5,.05)
    put('outdoor_table_chair_set_01',L0+.72,-.05,-.02,-math.pi/2-.0,.80); lamp(L0+.8,0,H-.06,5,.05)
EYE=(2.42,-.78,1.48)
if __name__=='__main__':
    w,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; clear(); world('dusk',1.7); build(); seaplane(-29.1); pano_cam(EYE,10); shoot(out,w,spp=spp,noise_=.02 if w>2000 else .06,exp=float(os.environ.get('EXP','.55')),bounces=8)
