# what is behind each restaurant's glass: no two kitchens or dining rooms alike
import math, numpy as np
from shops import *
from deck import *
pi=math.pi
use(art=('tex','ffffff',.6,dict(t='art',s=1.)),mural=('tex','ffffff',.55,dict(t='mural',s=1.)),steelb=('metal','c9ccd0',.28),redlac=('paint','8e1f1c',.35),noren=('paint','1e3350',.9),norenw=('paint','f1ece0',.9),lantern=('glow','ff8a5a',.5,dict(e=2.2)),flame=('glow','ffae52',.5,dict(e=9)),globe=('glow','ffe9c8',.5,dict(e=3.2)),velvet=('paint','7a1f2a',.85),gilt=('metal','c9a05a',.3),linenw=('paint','f3efe6',.9),slate=('paint','23262a',.8),chalk=('paint','d9d6cc',.9),tileg=('paint','2f5d50',.25),bread=('paint','c98d4c',.8),greenb=('paint','35583c',.8),salmon=('paint','e8795a',.5),ricew=('paint','f4f1ea',.7),noriz=('paint','1d231f',.7),booth=('paint','5a2320',.6),wine=('paint','2b1418',.2),gold2=('paint','d8b25c',.35),ice=('paint','dfe9ee',.2))
def shell(B,a0,a1,y,z,h,deep,wall_,floor='oakd'):
    extr(B,wall_,a0,a1,y(deep),y(deep+.1),z,z+h,seg=2)
    for x,s in ((a0,1),(a1,-1)): extr(B,wall_,x,x+.06*s,y(.1),y(deep),z,z+h,seg=2)
def lamp(B,x,y,z,top,m='brass',r=.15,g='ledwarm'):
    tube(B,'wire',[(x,y,top),(x,y,z+.2)],.006,4); lathe(B,m,[(.03,.22),(r*.6,.18),(r,.04),(r+.005,0)],x,y,z,14); lathe(B,g,[(r-.01,.01),(0,.01)],x,y,z,12)
def cloth_table(B,x,y,z,r=.42):
    lathe(B,'linenw',[(r+.03,.30),(r+.015,.60),(r,.735),(r-.02,.75),(0,.75)],x,y,z,22); lathe(B,'gilt',[(.05,0),(.05,.01),(.012,.02),(.012,.16)],x,y,z+.75,10); lathe(B,'globe',[(.075,.0),(.045,.09)],x,y,z+.90,12)
    for a in (.8,3.9): lathe(B,'ricew',[(.12,.004),(.12,.012),(0,.008)],x+(r-.16)*math.cos(a),y+(r-.16)*math.sin(a),z+.75,14)
def room(kind,B,a0,a1,yf,dr,z,h):
    r=np.random.default_rng(int(abs(a0*7))+len(kind)); y=lambda d:yf+dr*d; W=a1-a0; c=(a0+a1)/2; D=3.0
    if kind=='steak':                                                          # a wall of wine, booths under low lamps
        shell(B,a0,a1,y,z,h,D,'booth'); n=int((W-.6)/.155); zz=np.arange(z+.95,z+h-.75,.150)
        extr(B,'oakd',a0+.2,a1-.2,y(D-.24),y(D),z+.8,z+h-.6)
        for k,q in enumerate(zz):
            for i in range(n):
                if r.random()<.86: x=a0+.32+i*.155+(k%2)*.07; tube(B,'wine' if r.random()<.75 else 'gold2',[(x,y(D-.27),q),(x,y(D-.24),q)],.042,8,cap=True) if 0 else extr(B,'wine' if r.random()<.72 else 'gold2',x-.036,x+.036,y(D-.275),y(D-.24),q-.036,q+.036)
        extr(B,'ledwarm',a0+.2,a1-.2,y(D-.26),y(D-.25),z+h-.60,z+h-.585)
        for x in np.arange(a0+1.05,a1-.6,2.05):
            extr(B,'velvet',x-.62,x+.62,y(2.42),y(2.62),z,z+1.15); extr(B,'velvet',x-.62,x+.62,y(1.95),y(2.42),z,z+.46); cloth_table(B,x,y(1.42),z); prop('dining_chair_02',x,y(.75),z,(0 if dr>0 else pi)+r.normal(0,.12),.92); lamp(B,x,y(1.42),z+1.55,z+h)
    elif kind=='hibachi':                                                      # steel griddles, a hood and lanterns
        shell(B,a0,a1,y,z,h,D,'slate')
        for x in np.arange(a0+1.7,a1-1.2,3.2):
            extr(B,'oakd',x-1.15,x+1.15,y(1.15),y(2.1),z,z+.78); extr(B,'marble',x-1.35,x+1.35,y(.92),y(2.14),z+.78,z+.83); extr(B,'steelb',x-.78,x+.78,y(1.36),y(2.06),z+.83,z+.855)
            extr(B,'steelb',x-1.0,x+1.0,y(1.1),y(2.2),z+1.95,z+2.08); extr(B,'steelb',x-.45,x+.45,y(1.4),y(2.0),z+2.08,z+h); extr(B,'ledwarm',x-.8,x+.8,y(1.5),y(1.54),z+1.94,z+1.95)
            for i in range(14): q=x-.65+1.3*r.random(); d=1.45+.5*r.random(); m=['salmon','greenb','bread','ricew'][int(r.integers(4))]; extr(B,m,q-.03,q+.03,y(d),y(d+.05),z+.855,z+.875+.01*r.random())
            for i in range(5): f=.05*(1-i/5); sphere(B,'flame',(x+.34+.02*r.normal(),y(1.7+.03*r.normal()),z+.90+i*.055),f+.012,8)
            for q in (-.95,-.32,.32,.95): prop('bar_chair_round_01',x+q,y(.55),z,r.random()*6,.82); lathe(B,'noriz',[(.09,.0),(.10,.02),(0,.012)],x+q,y(1.08),z+.83,14)
        for x in np.arange(a0+.7,a1-.4,1.05): lathe(B,'lantern',[(.06,0),(.15,.06),(.18,.17),(.15,.28),(.06,.34)],x,y(.55),z+2.02,16); lathe(B,'noriz',[(.065,-.02),(.065,.01)],x,y(.55),z+2.02,10); lathe(B,'noriz',[(.065,.33),(.065,.36)],x,y(.55),z+2.02,10); tube(B,'wire',[(x,y(.55),z+2.36),(x,y(.55),z+h)],.004,4)
        extr(B,'redlac',a0+.3,a1-.3,y(D-.05),y(D),z+1.0,z+2.3); [extr(B,'oakd',x-.03,x+.03,y(D-.08),y(D),z+.9,z+2.4) for x in np.arange(a0+.3,a1,.62)]
    elif kind=='sushi':                                                        # a pick-up counter behind short curtains
        shell(B,a0,a1,y,z,h,D,'norenw'); extr(B,'ash',a0+.1,a1-.1,y(.55),y(1.05),z,z+1.02,seg=4); extr(B,'marble',a0+.05,a1-.05,y(.42),y(1.1),z+1.02,z+1.06)
        extr(B,'steelb',c-1.6,c+1.6,y(.70),y(1.05),z+1.06,z+1.12); quad(B,'pane',(c-1.6,y(.70),z+1.12),(c+1.6,y(.70),z+1.12),(c+1.6,y(.78),z+1.36),(c-1.6,y(.78),z+1.36))
        for i in range(24): x=c-1.5+3.0*(i+.5)/24; m=['salmon','redlac','gold2','greenb'][i//3%4]; [ (extr(B,'ricew',x-.035,x+.035,y(d),y(d+.09),z+1.12,z+1.15), extr(B,m,x-.038,x+.038,y(d-.005),y(d+.095),z+1.15,z+1.165)) for d in (.80,.93)]
        k=0
        for x in np.arange(a0+.25,a1-.5,.52): hh=.42+.03*math.sin(k*1.7); extr(B,'noren' if k%5 else 'redlac',x,x+.48,y(.27),y(.285),z+2.1-hh+.28,z+2.38); k+=1
        for i,x in enumerate(np.linspace(a0+.9,a1-.9,4)):
            extr(B,'backlit',x-.62,x+.62,y(D-.05),y(D-.02),z+1.55,z+2.35)
            for a in range(4): [extr(B,'noriz' if q else 'redlac',x-.55+a*.29,x-.55+a*.29+(.2 if q else .22),y(D-.06),y(D-.05),z+(2.20 if not q else 2.13-.06*q),z+(2.30 if not q else 2.15-.06*q)) for q in range(4)]
        extr(B,'steelb',a0+.3,a1-.3,y(D-.75),y(D-.15),z,z+.92); [lathe(B,'noriz',[(.12,0),(.15,.12),(.15,.18),(0,.18)],x,y(D-.45),z+.92,16) for x in np.arange(a0+.8,a1-.6,1.1)]
        for x in np.arange(a0+1.0,a1-.7,1.5): lamp(B,x,y(.85),z+1.72,z+h,'norenw',.17)
    elif kind=='cafe':                                                         # a deli case, chalkboards, cups
        shell(B,a0,a1,y,z,h,D,'tileg'); extr(B,'ash',a0+.15,a1-.15,y(1.35),y(2.0),z,z+.9,seg=4); extr(B,'marble',a0+.1,a1-.1,y(1.3),y(2.05),z+.9,z+.94)
        g0,g1=a0+.6,c+.4; quad(B,'pane',(g0,y(1.32),z+.94),(g1,y(1.32),z+.94),(g1,y(1.40),z+1.38),(g0,y(1.40),z+1.38)); extr(B,'ash',g0,g1,y(1.40),y(1.95),z+1.37,z+1.39); extr(B,'ledwarm',g0,g1,y(1.44),y(1.46),z+1.355,z+1.365)
        for q,d in ((.945,.0),(1.15,.06)):
            if q>1: extr(B,'ash',g0,g1,y(1.5),y(1.92),z+q-.012,z+q)
            for x in np.arange(g0+.14,g1-.1,.21): k=int(r.integers(4)); x_=x+r.normal(0,.01); (sphere(B,'bread',(x_,y(1.66+d),z+q+.045),.062,9) if k==0 else [extr(B,m,x_-.07,x_+.07,y(1.57+d),y(1.80+d),z+q+a,z+q+b) for m,a,b in (('bread',.0,.022),('greenb',.022,.032),('salmon',.032,.046),('bread',.046,.075))] if k<3 else lathe(B,'chalk',[(.075,0),(.08,.05),(0,.055)],x_,y(1.68+d),z+q,14))
        x=c+1.3; extr(B,'steelb',x-.42,x+.42,y(1.5),y(1.95),z+1.02,z+1.42); extr(B,'steelb',x-.46,x+.46,y(1.42),y(1.98),z+.96,z+1.0); [lathe(B,'noriz',[(.03,0),(.03,.05)],x+q,y(1.46),z+1.10,10) for q in (-.2,.2)]; [lathe(B,'chalk',[(.03,0),(.04,.06),(.034,.06),(0,.01)],x+q,y(1.6+w),z+1.42,10) for q in np.arange(-.35,.4,.1) for w in (0,.12,.24)]
        for i,x in enumerate(np.linspace(a0+1.0,a1-1.0,4)):
            extr(B,'oak',x-.80,x+.80,y(D-.03),y(D),z+1.55,z+2.42); extr(B,'slate',x-.76,x+.76,y(D-.04),y(D-.03),z+1.59,z+2.38)
            for q in range(6): extr(B,'gold2' if q==0 else 'chalk',x-.66,x-.66+(.7 if q==0 else r.uniform(.5,.95)),y(D-.045),y(D-.04),z+2.27-q*.115-(.03 if q else 0),z+2.27-q*.115+(.05 if q==0 else -.005)); extr(B,'chalk',x+.5,x+.64,y(D-.045),y(D-.04),z+2.24-q*.115,z+2.265-q*.115) if q else None
        extr(B,'oak',a0+.3,a1-.3,y(D-.24),y(D),z+1.28,z+1.31); [lathe(B,['chalk','bread','tileg'][int(r.integers(3))],[(.032,0),(.043,.08),(.036,.08),(0,.01)],x,y(D-.12),z+1.31,10) for x in np.arange(a0+.4,a1-.35,.14)]
        for x in np.arange(a0+.9,a1-.6,1.35): lamp(B,x,y(1.6),z+1.80,z+h,'gilt',.16)
    elif kind=='champ':                                                        # globes like bubbles, buckets, flutes
        shell(B,a0,a1,y,z,h,D,'tileg'); extr(B,'marble',a0+.2,a1-.2,y(.50),y(1.05),z,z+1.04,seg=4); extr(B,'gilt',a0+.15,a1-.15,y(.44),y(1.1),z+1.04,z+1.08); extr(B,'ledwarm',a0+.2,a1-.2,y(.485),y(.495),z+.06,z+.075)
        for i in range(34): x=r.uniform(a0+.4,a1-.4); d=r.uniform(1.2,2.7); R_=r.choice([.05,.08,.11,.16],p=[.35,.3,.2,.15]); q=z+r.uniform(1.75,2.75); sphere(B,'globe',(x,y(d),q),R_,12); tube(B,'wire',[(x,y(d),q+R_),(x,y(d),z+h)],.003,4)
        for x in np.arange(a0+.9,a1-.6,1.35):
            lathe(B,'steelb',[(.10,0),(.14,.20),(.15,.21),(.13,.20)],x,y(.8),z+1.08,20); lathe(B,'ice',[(.13,.17),(.05,.20),(0,.20)],x,y(.8),z+1.08,14)
            for a,m in ((.4,'tileg'),(2.4,'gold2'),(4.4,'wine')): lathe(B,m,[(.036,.10),(.036,.26),(.013,.34),(.014,.40),(0,.40)],x+.055*math.cos(a),y(.8)+.055*math.sin(a),z+1.08,10)
            for j in range(3):
                for i in range(3-j): lathe(B,'pane',[(.026,0),(.003,.01),(.003,.06),(.024,.12),(.022,.19)],x+.42+(i+j*.5)*.09,y(.75),z+1.08+j*.0,8) if j==0 else None
        extr(B,'gilt',a0+.6,a1-.6,y(D-.03),y(D),z+.95,z+2.4); quad(B,'mirror' if 'mirror' in MT else 'steelb',(a0+.66,y(D-.035),z+1.0),(a1-.66,y(D-.035),z+1.0),(a1-.66,y(D-.035),z+2.35),(a0+.66,y(D-.035),z+2.35)) if dr>0 else quad(B,'steelb',(a1-.66,y(D-.035),z+1.0),(a0+.66,y(D-.035),z+1.0),(a0+.66,y(D-.035),z+2.35),(a1-.66,y(D-.035),z+2.35))
        [extr(B,'gilt',a0+.7,a1-.7,y(D-.2),y(D-.04),z+q-.015,z+q) for q in (1.25,1.7)]; bottles(B,a0+.8,a1-.8,y(D-.12),z+1.25,dr); bottles(B,a0+.8,a1-.8,y(D-.12),z+1.7,dr)
    elif kind=='jazz':                                                         # curtains, two pianos nose to nose, candles
        shell(B,a0,a1,y,z,h,D,'slate'); n=int(W/.11); xs=np.linspace(a0+.1,a1-.1,n*3); P=[(x,y(D-.22)-dr*.07*math.sin((x-a0)*2*pi/.33)) for x in xs]; V=[];F=[]
        for i,p in enumerate(P): V+=[(*p,z+.02),(*p,z+h-.1)]
        F=[(2*i,2*i+2,2*i+3,2*i+1) if dr<0 else (2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)]; B.add('velvet',V,F,None,True)
        extr(B,'oakd',c-3.2,c+3.2,y(1.55),y(2.75),z,z+.22); extr(B,'ledwarm',c-3.2,c+3.2,y(1.535),y(1.545),z+.17,z+.185); piano(B,c-1.25,y(2.1),z+.22,1); piano(B,c+1.25,y(2.1),z+.22,-1)
        for x in np.arange(a0+.9,a1-.5,1.5): lathe(B,'noriz',[(.2,0),(.2,.012),(.02,.03),(.02,.70),(.27,.71),(.27,.735),(0,.735)],x,y(.72),z,18); lathe(B,'lantern',[(.03,0),(.04,.05),(.03,.08)],x,y(.72),z+.735,10); glassw(B,x+.13,y(.66),z+.735); prop('modern_arm_chair_01',x+.62,y(.75),z,r.random()*6,.72,['terra','teal'][int(r.integers(2))]) if (x-a0)%3<1.5 else None
        for x in np.arange(a0+1.2,a1-.8,1.6): lathe(B,'noriz',[(.05,.16),(.06,.0)],x,y(1.2),z+h-.42,10); lathe(B,'ledwarm',[(.055,.005),(0,.005)],x,y(1.2),z+h-.42,10); tube(B,'noriz',[(x,y(1.2),z+h-.26),(x,y(1.2),z+h)],.01,5)
    elif kind=='supper':                                                       # a 1930s dining room: fans of gilt, white cloths, little lamps
        shell(B,a0,a1,y,z,h,D,'navyb' if 'navyb' in MT else 'slate')
        for x in np.arange(a0+1.05,a1-.6,1.75):
            for i in range(9): a=pi*(i+.5)/9; p=(x+.70*math.cos(a),y(D-.03),z+1.35+.95*math.sin(a)); tube(B,'gilt',[(x+.12*math.cos(a),y(D-.03),z+1.35+.12*math.sin(a)),p],.012,5)
            tube(B,'gilt',[(x+.72*math.cos(a),y(D-.03),z+1.35+.97*math.sin(a)) for a in np.linspace(0,pi,20)],.016,5); lathe(B,'globe',[(.0,.0),(.09,.0),(.12,.10),(.09,.2),(0,.2)],x,y(D-.12),z+1.22,14)
            extr(B,'velvet',x-.72,x+.72,y(2.35),y(2.60),z,z+1.18); extr(B,'velvet',x-.72,x+.72,y(1.95),y(2.36),z,z+.46); cloth_table(B,x,y(1.45),z,.46); [prop('dining_chair_02',x+q,y(.82),z,(0 if dr>0 else pi)+q*.8,.9) for q in (-.34,.34)]
        x=c; [lathe(B,'gilt',[(R_,0),(R_,.03),(R_-.02,.03)],x,y(1.5),z+2.35+q,30) for R_,q in ((.62,0),(.42,.18),(.22,.34))]; [sphere(B,'globe',(x+R_*math.cos(a),y(1.5)+R_*math.sin(a),z+2.33+q),.028,7) for R_,q,n in ((.62,0,18),(.42,.18,12),(.22,.34,7)) for a in np.linspace(0,2*pi,n,endpoint=False)]; tube(B,'gilt',[(x,y(1.5),z+2.6),(x,y(1.5),z+h)],.012,6)
    elif kind=='jewel':                                                        # velvet busts in lit cases
        shell(B,a0,a1,y,z,h,D,'linenw')
        for x in np.arange(a0+.7,a1-.4,1.1):
            for d,q in ((1.1,1.0),(D-.35,1.15)): extr(B,'oakd',x-.36,x+.36,y(d-.25),y(d+.25),z,z+q-.08); extr(B,'navyb' if 'navyb' in MT else 'noren',x-.34,x+.34,y(d-.23),y(d+.23),z+q-.08,z+q-.05); extr(B,'ledwarm',x-.34,x+.34,y(d+.21),y(d+.23),z+q+.40,z+q+.415); lathe(B,'linenw',[(.05,0),(.10,.02),(.12,.12),(.05,.2),(.04,.25),(0,.26)],x,y(d),z+q-.05,14); lathe(B,'gilt',[(.108,.14),(.116,.135),(.108,.125)],x,y(d),z+q-.05,18); [sphere(B,'ice',(x+q2,y(d-.15),z+q-.03),.014,6) for q2 in (-.25,-.15,.15,.25)]
    elif kind=='gallery':                                                      # framed pictures under picture lights
        shell(B,a0,a1,y,z,h,D,'linenw'); X_=a0+.5; i=0
        while X_<a1-.9:
            w=float(r.choice([.8,1.15,1.6])); w=min(w,a1-.4-X_); hh=min(1.3,w*.72); q=z+1.62; e=(X_,X_+w); extr(B,'gilt' if i%2 else 'noriz',*e,y(D-.05),y(D),q-hh/2,q+hh/2); u0=.17*i%0.6; P=[(e[0]+.05,y(D-.055),q-hh/2+.05),(e[1]-.05,y(D-.055),q-hh/2+.05),(e[1]-.05,y(D-.055),q+hh/2-.05),(e[0]+.05,y(D-.055),q+hh/2-.05)]; U=[(u0,0),(u0+.4,0),(u0+.4,1),(u0,1)]
            quad(B,'art',*(P if dr>0 else [P[1],P[0],P[3],P[2]]),uv=(u0,0,u0+.4,1)); extr(B,'ledwarm',(e[0]+e[1])/2-.2,(e[0]+e[1])/2+.2,y(D-.2),y(D-.17),q+hh/2+.10,q+hh/2+.115); X_+=w+.35; i+=1
        extr(B,'oak',c-.8,c+.8,y(1.3),y(1.75),z,z+.44)
    elif kind=='perfume':                                                      # glass steps with a bottle for each
        shell(B,a0,a1,y,z,h,D,'velvet')
        for k,(d,q) in enumerate(((D-.25,1.75),(D-.45,1.35),(D-.65,.95))):
            extr(B,'gilt',a0+.4,a1-.4,y(d-.10),y(d+.10),z+q-.02,z+q); extr(B,'ledwarm',a0+.4,a1-.4,y(d-.105),y(d-.10),z+q-.016,z+q-.006)
            for x in np.arange(a0+.5,a1-.45,.17): m=['gold2','salmon','ice','noren','tileg','pane'][int(r.integers(6))]; s=r.uniform(.035,.055); hh=r.uniform(.07,.15); (extr(B,m,x-s,x+s,y(d-.03),y(d+.03),z+q,z+q+hh) if r.random()<.6 else lathe(B,m,[(s,0),(s*1.1,hh*.5),(s*.4,hh),(0,hh)],x,y(d),z+q,12)); lathe(B,'gilt',[(.013,0),(.013,.035),(0,.035)],x,y(d),z+q+hh,8)
        extr(B,'marble',c-1.0,c+1.0,y(1.0),y(1.5),z,z+.9); [lathe(B,['gold2','salmon','ice'][i%3],[(.05,0),(.06,.08),(.02,.13),(0,.13)],c-.8+i*.27,y(1.25),z+.9,14) for i in range(7)]
    elif kind=='eyes':                                                         # a grid of lit squares, a pair in each
        shell(B,a0,a1,y,z,h,D,'linenw')
        for x in np.arange(a0+.35,a1-.4,.46):
            for q in np.arange(.75,2.4,.34): extr(B,'ash',x,x+.40,y(D-.16),y(D),z+q-.012,z+q); extr(B,'backlit',x+.01,x+.39,y(D-.02),y(D-.015),z+q+.02,z+q+.28); m=['noriz','salmon','tileg','gold2'][int(r.integers(4))]; [tube(B,m,[(x+.2+e+.05*math.cos(a),y(D-.10),z+q+.06+.042*math.sin(a)) for a in np.linspace(0,2*pi,11)],.006,4) for e in (-.062,.062)]
        for x in (c-1.4,c+1.4): extr(B,'oak',x-.6,x+.6,y(1.2),y(1.7),z,z+.85); lathe(B,'gilt',[(.08,0),(.08,.01),(.008,.02),(.008,.25),(.13,.26),(.13,.5)],x,y(1.45),z+.85,20)
    elif kind=='buffet':                                                       # steel trays under lamps, families at the glass
        shell(B,a0,a1,y,z,h,D,'coralp' if 'coralp' in MT else 'linenw')
        for d,L in ((1.95,W-1.6),):
            extr(B,'ash',c-L/2,c+L/2,y(d-.45),y(d+.45),z,z+.86,seg=4); extr(B,'marble',c-L/2-.05,c+L/2+.05,y(d-.5),y(d+.5),z+.86,z+.90); extr(B,'steelb',c-L/2+.1,c+L/2-.1,y(d-.03),y(d+.03),z+1.42,z+1.46); quad(B,'pane',(c-L/2+.1,y(d-.40),z+1.18),(c+L/2-.1,y(d-.40),z+1.18),(c+L/2-.1,y(d),z+1.44),(c-L/2+.1,y(d),z+1.44)); extr(B,'ledwarm',c-L/2+.15,c+L/2-.15,y(d-.02),y(d-.01),z+1.41,z+1.42)
            for x in np.arange(c-L/2+.1,c+L/2-.4,.44):
                for q in (-.22,.18): m=['bread','greenb','salmon','gold2','ricew','redlac'][int(r.integers(6))]; extr(B,'steelb',x,x+.40,y(d+q-.15),y(d+q+.15),z+.90,z+.925); [sphere(B,m,(x+.05+.075*i,y(d+q-.08+.08*j),z+.945),.045,6,.7) for i in range(5) for j in range(3)]
        for x in np.arange(a0+.9,a1-.5,1.5): prop('dining_chair_02',x,y(.62),z,r.random()*6,.85)
        for i in range(8): x=a0+.6+(W-1.2)*i/7; lathe(B,['aquap','sunp','limep','pinkp'][i%4] if 'aquap' in MT else 'gilt',[(.03,.22),(.13,.16),(.19,.04),(.195,0)],x,y(1.95),z+2.0,16); lathe(B,'ledwarm',[(.18,.01),(0,.01)],x,y(1.95),z+2.0,14); tube(B,'wire',[(x,y(1.95),z+2.2),(x,y(1.95),z+h)],.005,4)
    elif kind=='arcade':                                                       # rows of cabinets, each with its own screen
        shell(B,a0,a1,y,z,h,D,'slate'); cols=['flame','screenb','screenp','screeng','lantern']
        for d,s in ((D-.45,1),(1.35,-1)):
            for x in np.arange(a0+.55,a1-.4,.92):
                k=int(r.integers(5)); m=['redlac','noren','tileg','velvet','gold2'][k]
                if s<0 and abs(x-c)<1.1: continue
                extr(B,m,x-.34,x+.34,y(d-.30),y(d+.35),z,z+.95); extr(B,m,x-.34,x-.30,y(d-.22),y(d+.35),z+.95,z+1.95); extr(B,m,x+.30,x+.34,y(d-.22),y(d+.35),z+.95,z+1.95); extr(B,'slate',x-.30,x+.30,y(d+.20),y(d+.35),z+.95,z+1.95); extr(B,cols[(k+1)%5],x-.26,x+.26,y(d+.15),y(d+.19),z+1.05,z+1.50); extr(B,cols[k],x-.32,x+.32,y(d-.24),y(d-.22),z+1.68,z+1.90); extr(B,'slate',x-.33,x+.33,y(d-.22),y(d+.2),z+1.62,z+1.95)
                [sphere(B,['redlac','gold2','ricew'][i%3],(x-.18+.12*i,y(d-.18),z+.97),.022,7) for i in range(4)]
        for i,x in enumerate(np.arange(a0+.5,a1-.4,.5)): extr(B,cols[i%5],x,x+.42,y(.6),y(.64),z+h-.10,z+h-.06)
    elif kind=='pier':                                                         # blue booths, rope lamps, a boat on the wall
        shell(B,a0,a1,y,z,h,D,'ricew'); [extr(B,'aquap' if 'aquap' in MT else 'noren',a0+.06,a1-.06,y(D-.03),y(D),z+q,z+q+.12) for q in np.arange(.1,1.2,.24)]
        n=20; P=[(c-1.9+3.8*i/n,(1.75+.30*((2*i/n-1)**2))) for i in range(n+1)]; V=[]; [V.extend([(x,y(D-.10),z+q),(x*.86+c*.14,y(D-.10),z+q-.42)]) for x,q in P]; F=[(2*i,2*i+2,2*i+3,2*i+1) if dr<0 else (2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]; B.add('redlac',V,F); B.add('redlac',V,[f[::-1] for f in F]); tube(B,'ricew',[(x,y(D-.11),z+q) for x,q in P],.03,6)
        for x in np.arange(a0+1.1,a1-.6,1.9): extr(B,'noren',x-.7,x+.7,y(2.35),y(2.58),z,z+1.1); extr(B,'noren',x-.7,x+.7,y(1.95),y(2.36),z,z+.46); extr(B,'oak',x-.5,x+.5,y(1.10),y(1.85),z+.72,z+.76); lathe(B,'steelb',[(.2,0),(.2,.015),(.03,.03),(.03,.72)],x,y(1.5),z,14); [lathe(B,'ricew',[(.12,.004),(.12,.012),(0,.008)],x+q,y(1.62),z+.76,14) for q in (-.26,.26)]; [sphere(B,'bread',(x+q,y(1.62),z+.79),.045,8) for q in (-.26,.26)]; prop('dining_chair_02',x,y(.72),z,(0 if dr>0 else pi)+r.normal(0,.2),.9); lathe(B,'globe',[(.0,.0),(.12,.05),(.15,.15),(.12,.25),(0,.3)],x,y(1.5),z+1.75,14); [tube(B,'rope',[(x,y(1.5),z+2.12)]+[(x+.155*math.cos(a)*math.sin(t),y(1.5)+.155*math.sin(a)*math.sin(t),z+1.90-.155*math.cos(t)*-1) for t in np.linspace(.2,2.9,8)],.007,4) for a in np.linspace(0,2*pi,6,endpoint=False)]; tube(B,'rope',[(x,y(1.5),z+2.1),(x,y(1.5),z+h)],.012,5)
    elif kind=='play':                                                         # nets, a tube slide, blocks
        shell(B,a0,a1,y,z,h,D,'sunp' if 'sunp' in MT else 'gold2'); PC=['coralp','aquap','limep','bluep','pinkp'] if 'aquap' in MT else ['redlac','noren']
        for x in np.arange(a0+.4,a1-.3,1.55): [post(B,PC[int((x-a0)/1.55)%len(PC)],x,y(d),z,2.5,.05,12) for d in (1.2,2.6)]
        for d in (1.2,2.6): [tube(B,'rope',[(a0+.4,y(d),z+q),(a1-.6,y(d),z+q)],.010,4) for q in np.arange(1.05,2.4,.22)]; [tube(B,'rope',[(x,y(d),z+1.05),(x,y(d),z+2.4)],.010,4) for x in np.arange(a0+.4,a1-.5,.22)]
        extr(B,PC[1],a0+.4,a1-.6,y(1.2),y(2.6),z+.95,z+1.03); t=np.linspace(0,1,26); tube(B,PC[0],[(c+.4+.9*math.sin(q*4.4),y(1.1-.35*math.cos(q*4.4)),z+1.75-1.45*q) for q in t],.33,18)
        for i in range(26): sphere(B,PC[i%len(PC)],(r.uniform(a0+.5,a1-.5),y(r.uniform(.45,1.0)),z+.075),.075,9)
        for i in range(7): x=a0+.8+i*.62; s=.36; extr(B,PC[(i*2)%len(PC)],x,x+s,y(.5),y(.5+s),z,z+s)
    elif kind=='pizza':                                                        # an oven mouth with fire in it, a long pass
        shell(B,a0,a1,y,z,h,D,'ricew'); [extr(B,'redlac' if (i+j)%2 else 'ricew',a0+.06+i*.22,a0+.06+(i+1)*.22,y(D-.02),y(D),z+.95+j*.22,z+1.17+j*.22) for i in range(int((W-.12)/.22)) for j in range(6)]
        lathe(B,'terrac' if 'terrac' in MT else 'bread',[(.95,0),(.95,.95),(.80,1.45),(.45,1.80),(0,1.92)],c,y(D-.75),z,30); extr(B,'slate',c-.36,c+.36,y(D-1.71),y(D-1.60),z+.98,z+1.34); [sphere(B,'flame',(c-.2+.1*i,y(D-1.72),z+1.05+.03*(i%2)),.05+.02*(i%3),8) for i in range(5)]
        extr(B,'oak',a0+.2,a1-.2,y(.6),y(1.1),z,z+1.0,seg=4); extr(B,'marble',a0+.15,a1-.15,y(.55),y(1.15),z+1.0,z+1.04)
        for i,x in enumerate(np.arange(a0+.6,a1-.4,.62)): lathe(B,'steelb',[(.19,0),(.2,.012),(0,.008)],x,y(.85),z+1.04,20); lathe(B,'bread',[(.175,.012),(.18,.03),(.15,.028)],x,y(.85),z+1.04,20); lathe(B,'redlac',[(.155,.027),(0,.027)],x,y(.85),z+1.04,20); [sphere(B,'ricew' if j%2 else 'greenb',(x+.10*math.cos(j*1.3)*(.4+.12*j%1),y(.85)+.10*math.sin(j*1.3),z+1.068),.018,5,.5) for j in range(8)]
        for x in np.arange(a0+.9,a1-.5,1.3): lamp(B,x,y(.85),z+1.8,z+h,'redlac',.17)
    elif kind=='swim':                                                         # towels, rings and goggles by the pool
        shell(B,a0,a1,y,z,h,D,'aquap' if 'aquap' in MT else 'noren'); PC=['coralp','sunp','limep','pinkp','ricew'] if 'aquap' in MT else ['redlac','ricew']
        for i,x in enumerate(np.arange(a0+.7,a1-.5,.86)): q=z+1.95-.25*(i%2); tube(B,PC[i%len(PC)],[(x+.28*math.cos(a),y(D-.12),q+.28*math.sin(a)) for a in np.linspace(0,2*pi,25)],.085,12); [tube(B,'ricew',[(x+.28*math.cos(a+w),y(D-.12),q+.28*math.sin(a+w)) for w in (0,.18,.36)],.088,12) for a in (0,pi/2,pi,3*pi/2)]
        for x in np.arange(a0+.4,a1-.9,1.05): extr(B,'oak',x,x+.95,y(D-.45),y(D-.03),z+.05,z+1.25,seg=2); [extr(B,PC[int(r.integers(len(PC)))],x+.06+i*.22,x+.25+i*.22,y(D-.62),y(D-.44),z+.18+q*.36,z+.44+q*.36) for i in range(4) for q in range(3)]
        for x in (c-1.6,c+1.6): extr(B,'ash',x-.7,x+.7,y(1.0),y(1.6),z,z+.8); [extr(B,PC[int(r.integers(len(PC)))],x-.6+i*.31,x-.36+i*.31,y(1.1),y(1.5),z+.8+j*.06,z+.852+j*.06) for i in range(4) for j in range(int(r.integers(2,6)))]
use(screenb=('glow','5ec8ff',.5,dict(e=3)),screenp=('glow','ff6fc0',.5,dict(e=2.6)),screeng=('glow','8dff9a',.5,dict(e=2.4)))
