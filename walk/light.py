# the light of The Pearl by day: the sea window, warm downlights, coral on the stair, magenta in the lip, violet overhead
from shops import *
def lights():
    world('day',5.5); bg=[n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'][0]
    for z0,z1 in ((.6,D6-.45),(D6+.5,CG-.1)): area(0,PORT+.25,(z0+z1)/2,5200*(z1-z0)/3,56,z1-z0,(math.radians(90),0,pi),(.90,.96,1.))   # looks to starboard
    area(0,PORT+.25,(CG+HC)/2,1500,12,1.5,(math.radians(90),0,pi),(.90,.96,1.))
    for x,y,z in DL:
        l=spot((x,y,z-.05),(x,y,0),135 if z>7 else 88,105,(1,.78,.58),.06,.7)
    for a in np.linspace(0,2*pi,10,endpoint=False): area(10.6*math.cos(a),10.6*math.sin(a)*1.0-1.0,HC-.5,170,1.6,1.6,(0,0,0),(1,.86,.74)) if 10.6*math.sin(a)<3 else None
    for sd in (1,-1):
        spot((sd*4.6,-13.5,CG),(sd*4.8,-4.5,4.2),520,70,(1,.26,.74),.3,1); lamp(sd*3.6,-1.2,3.0,190,.25,(1,.24,.60)); lamp(sd*3.2,2.6,5.6,240,.3,(1,.30,.52)); lamp(sd*2.4,-3.6,5.6,170,.3,(.95,.25,.9))
    for x,y,p,c in ((0,-10.6,1100,(1,.12,.78)),(-8.2,-7.0,650,(.70,.14,1)),(8.2,-7.0,650,(.70,.14,1)),(0,-4.4,420,(.50,.16,1))): area(x,y,CG-.35,p,5,3,(0,0,0),c)
    lamp(0,1.0,7.6,260,.4,(1,.42,.55)); area(0,-1.2,.35,120,5,1.2,(math.radians(180),0,0),(1,.45,.36))
    for V_ in (VF,VA):
        x0,y0,x1,y1=V_.bounds
        for x in np.arange(x0+2.5,x1-1,4.2): area(x,(y0+y1)/2,HC-.4,420,1.2,6,(0,0,0),(1,.90,.78))
    for x in np.arange(-19,-8,2.6): area(x,-26.0,2.7,60,2,.2,(math.radians(-30),0,0),(1,.72,.42))
def sea(): seaplane(-12.6,(.02,.10,.15))
def scene(nobump=False,people=False):
    clear(); NOBUMP[0]=nobump; B=build(); T=B.m.pop(('_tile',False)); M('_t','paint','f2c6cf',.22); B.m[('_t',False)]=T; obs=load(B,'s',mats=cyc); pr=furnish(); lights(); sea(); return B,obs,pr
VIEWS=dict(piano=((7.7,-18.0,5.2),(7.7,-24,4.4),75),ref=((0.6,-15.6,5.35),(.2,0,3.75),66),ent=((-11.5,-13.4,1.62),(0,0,3.6),74),mid=((0,-.2,3.05),(-3.2,-9.5,3.2),82),top=((13.5,5.0,5.2),(-3,-10,4.0),78),fwd=((9,-10.8,1.62),(30,-8.8,2.6),70),aft=((-8,-9.6,1.62),(-30,-9.8,2.8),70),bar=((-9.4,-17.6,1.6),(-16,-24.6,1.4),70),cafe=((12.2,8.4,5.2),(26,8,4.6),72))
if __name__=='__main__':
    V=sys.argv[1].split(','); w=int(sys.argv[2]); spp=int(sys.argv[3]); scene(); sc=bpy.context.scene
    for v in V:
        p,l,f=VIEWS[v]; cam(p,l,f,res=(w,int(w*.75))); cycles(spp); sc.cycles.max_bounces=5; sc.cycles.transparent_max_bounces=24; sc.cycles.adaptive_threshold=.08; sc.cycles.sample_clamp_indirect=6; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False; sc.cycles.use_light_tree=True; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(os.environ.get('EXP','0'))
        import time; t=time.time(); render(W+f'out/c_{v}.png'); print('shot',v,round(time.time()-t),flush=True)
