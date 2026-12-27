# 32 real little rooms, path traced, for the windows
from bl import *; from geo import *; import bpy
from PIL import Image
clear(); cycles(40); sc=bpy.context.scene; W,H=2.9,2.45; r=np.random.default_rng(5)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.4,.55,1); w.node_tree.nodes['Background'].inputs[1].default_value=.25
MATS={}
def mt(name,hexc,rough=.7,em=0):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*S(hexc),1); b.inputs['Roughness'].default_value=rough
    if em: b.inputs['Emission Color'].default_value=(*S(hexc),1); b.inputs['Emission Strength'].default_value=em
    MATS[name]=m; return m
P=dict(wallw=('d9c7ab',.8),wood=('9a6a42',.5),wooddk=('5b3a26',.5),floor=('8c7a66',.9),carpet=('4c6a86',.95),sheet=('f3efe6',.8),throwb=('2b6a8c',.9),throwo=('c96f3a',.9),throwg=('6f7f5a',.9),head=('b79a78',.7),fr=('e8e8e4',.4),curt=('f0cf9c',.9),curt2=('d8b98c',.9),art1=('2a7f9e',.6),art2=('d98b4a',.6),art3=('c94f6d',.6),plant=('4b7a3a',.7),ceil=('efe6d6',.8))
lamp=mt('lamp','ffcf8a',.5,9); cove=mt('cove','ffd9a4',.5,5); tv=mt('tv','6fa8d8',.3,2.2)
for k,(c,ro) in P.items(): mt(k,c,ro,{'curt':.42,'curt2':.3}.get(k,0))
out=Image.new('RGB',(8*192,4*162))
def room(i):
    B=Bag(); D=4.2; x0,x1=-W/2,W/2; acc=['throwb','throwo','throwg'][i%3]; wall_=['wallw','wood','wallw','wooddk'][i%4]
    quad(B,'floor' if i%2 else 'carpet',(x0,0,0),(x1,0,0),(x1,D,0),(x0,D,0)); quad(B,'ceil',(x0,D,H),(x1,D,H),(x1,0,H),(x0,0,H)); quad(B,wall_,(x0,D,0),(x1,D,0),(x1,D,H),(x0,D,H)); quad(B,'wallw',(x0,0,0),(x0,D,0),(x0,D,H),(x0,0,H)); quad(B,'wallw' if i%3 else 'wood',(x1,D,0),(x1,0,0),(x1,0,H),(x1,D,H))
    fl=1 if i%2 else -1; bx=.35*fl
    boxm(B,'sheet',bx-.8,bx+.8,1.3,3.3,.28,.62); boxm(B,acc,bx-.82,bx+.82,1.28,1.9,.3,.645); boxm(B,'head',bx-.95,bx+.95,3.3,3.42,0,1.25)
    for dx in (-.4,.4): boxm(B,'sheet',bx+dx-.32,bx+dx+.32,2.85,3.25,.62,.84)
    for sx in (-1,1):
        lx=bx+sx*1.15
        if abs(lx)<W/2-.1: boxm(B,'wooddk',lx-.2,lx+.2,3.0,3.4,0,.5); lathe(B,'lamp',[(.14,.62),(.10,.9)],lx,3.2,0,12); post(B,'fr',lx,3.2,.5,.65,.02)
    a='art%d'%(1+i%3); boxm(B,a,bx-.5,bx+.5,D-.05,D-.02,1.45,2.0); boxm(B,'cove',x0+.1,x1-.1,D-.12,D-.08,H-.08,H-.04)
    sx=-fl; boxm(B,'head',sx*(W/2-.62)-.3,sx*(W/2-.62)+.3,.5,1.25,0,.42); boxm(B,'head',sx*(W/2-.62)-.3,sx*(W/2-.62)+.3,1.1,1.25,.42,.85)
    if i%5==2: boxm(B,'tv',sx*(W/2)-sx*.03-.02,sx*(W/2)-sx*.03+.02,1.6,2.7,1.0,1.65)
    if i%4==1: sphere(B,'plant',(sx*(W/2-.35),1.9,.9),.3,10); post(B,'wooddk',sx*(W/2-.35),1.9,0,.6,.15,10)
    # drapes
    mode=i%8; col='curt' if i%3 else 'curt2'
    def drape(a,b):
        n=max(4,int((b-a)/.05)); xs=np.linspace(a,b,n); V=[(x,.12+.035*math.sin(x*40),z) for z in (.03,H-.05) for x in xs]; B.add(col,V,[(j,j+1,n+j+1,n+j) for j in range(n-1)],None,True)
    if mode in (0,3,4,6): drape(x0,x0+.42); drape(x1-.42,x1)
    elif mode in (1,5): drape(x0,x0+1.3); drape(x1-.3,x1)
    elif mode==7: drape(x0,x1)
    else: drape(x1-.75,x1)
    for a,b,c,d in ((x0,x1,0,.07),(x0,x1,H-.07,H),(x0,x0+.07,0,H),(x1-.07,x1,0,H),(-.04,.04,0,H)): boxm(B,'fr',a,b,-.04,.04,c,d)
    return B
cam((0,-11,1.35),(0,0,H/2),res=(192,162)); sc.camera.data.lens_unit='FOV'; sc.camera.data.angle=2*math.atan(W/2/11)*1.0; sc.view_settings.view_transform='Standard'
for i in range(32):
    for o in list(sc.objects):
        if o.type=='MESH': bpy.data.objects.remove(o)
    load(room(i),'r',mats=lambda n:MATS[n]); p='../out/cab.png'; render(os.path.abspath(p)); im=Image.open(p).convert('RGB'); out.paste(im,((i%8)*192,(3-i//8)*162))
out.save('../tex/cabins.png')
