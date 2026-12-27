# the wall painting by the splash pools: one long sea, in flat colours
from PIL import Image, ImageDraw
import math, random
W,H=3072,1024; im=Image.new('RGB',(W,H),'#ffd98a'); d=ImageDraw.Draw(im); R=random.Random(4)
sun=(640,300); [d.ellipse([sun[0]-r,sun[1]-r,sun[0]+r,sun[1]+r],fill=c) for r,c in ((250,'#ffc75e'),(190,'#ffa94f'),(130,'#ff7f50'))]
for x,y,s in ((1500,150,1),(2300,210,1.3),(150,170,.8)): [d.ellipse([x+dx*s,y+dy*s,x+(dx+w)*s,y+(dy+h)*s],fill='#fff6e4') for dx,dy,w,h in ((0,30,170,70),(60,0,140,110),(150,35,160,65))]
def wave(y,a,l,ph,c,foam=None):
    P=[(x,y+a*math.sin(x/l+ph)+a*.4*math.sin(x/l*2.3+ph*2)) for x in range(0,W+8,8)]; d.polygon(P+[(W,H),(0,H)],fill=c)
    if foam: d.line(P,fill=foam,width=12)
wave(400,26,150,0,'#7fd3d0','#eafaf6'); 
# a boat on the far wave
d.polygon([(1830,395),(2070,395),(2030,455),(1870,455)],fill='#d8482f'); d.rectangle([1945,190,1955,395],fill='#5a3a28'); d.polygon([(1960,195),(1960,380),(2070,380)],fill='#fffaf0'); d.polygon([(1938,225),(1938,380),(1850,380)],fill='#ff9f6b')
wave(470,30,190,1.3,'#3fb3c0','#d5f4f2'); wave(560,34,230,2.4,'#1f8fae'); wave(680,30,260,.6,'#17719a'); wave(820,24,210,3.0,'#125a83')
def whale(x,y,s,c,b):
    d.pieslice([x-300*s,y-170*s,x+300*s,y+190*s],0,360,fill=c); d.polygon([(x+230*s,y-20*s),(x+470*s,y-150*s),(x+400*s,y-10*s)],fill=c); d.polygon([(x+400*s,y-60*s),(x+560*s,y-190*s),(x+500*s,y-70*s),(x+600*s,y-20*s),(x+430*s,y-10*s)],fill=c)
    d.chord([x-290*s,y-130*s,x+250*s,y+188*s],25,165,fill=b); [d.line([(x-200*s+i*52*s,y+100*s+8*math.sin(i)*s),(x-190*s+i*50*s,y+176*s)],fill=c,width=max(2,int(6*s))) for i in range(7)]
    d.ellipse([x-216*s,y-22*s,x-176*s,y+18*s],fill='#fffaf0'); d.ellipse([x-206*s,y-14*s,x-184*s,y+8*s],fill='#1c2b3a'); d.arc([x-300*s,y+0*s,x-150*s,y+80*s],20,120,fill='#1c2b3a',width=max(2,int(7*s)))
whale(1040,700,1.0,'#24507a','#cfe9ee')
def fish(x,y,s,c,k,f=1):
    X=lambda q:x+f*q*s; d.polygon([(X(70),y),(X(150),y-60*s),(X(130),y),(X(150),y+60*s)],fill=k); d.ellipse([min(X(-100),X(90)),y-58*s,max(X(-100),X(90)),y+58*s],fill=c); [d.polygon([(X(q),y-56*s*(1-abs(q)/140)),(X(q+24),y-52*s*(1-abs(q)/140)),(X(q+24),y+52*s*(1-abs(q)/140)),(X(q),y+56*s*(1-abs(q)/140))],fill=k) for q in (-38,18)]; d.polygon([(X(-20),y-54*s),(X(30),y-96*s),(X(40),y-46*s)],fill=k); d.ellipse([X(-70)-12*s,y-24*s,X(-70)+12*s,y],fill='#fffaf0'); d.ellipse([X(-71)-6*s,y-18*s,X(-71)+6*s,y-6*s],fill='#1c2b3a')
for a in ((2150,690,1.1,'#ff7f50','#fff1dc',1),(2480,600,.8,'#ffd23f','#2a6f97',-1),(2700,760,1.0,'#f2557b','#ffd98a',1),(330,700,.9,'#ffd23f','#ff7f50',-1),(1650,800,.8,'#ff9f6b','#d8482f',1),(150,840,.6,'#f2557b','#fff1dc',1),(2920,640,.6,'#ff7f50','#fff1dc',-1)): fish(*a[:5],a[5])
for i in range(14): x=2330+R.uniform(-150,150); y=850+R.uniform(-60,60); s=.17; fish(x,y,s*1.6,'#9fe0dc','#e9fbf8',1)
# an octopus and the garden at the foot of the wall
ox,oy=1980,870; [d.line([(ox+q*22+math.sin(t*3+q)*26*t*1.2+q*46*t,oy+30+150*t) for t in [j/14 for j in range(15)]],fill='#e2583e',width=34,joint='curve') for q in (-3,-2,-1,0,1,2,3)]; d.ellipse([ox-120,oy-150,ox+120,oy+60],fill='#e2583e'); [ (d.ellipse([ox+q-26,oy-60,ox+q+26,oy-8],fill='#fffaf0'),d.ellipse([ox+q-12,oy-46,ox+q+12,oy-20],fill='#1c2b3a')) for q in (-44,44)]
def coral(x,s,c,a=-math.pi/2,L=84,w=30,y=H):
    if w<8: return
    x2,y2=x+math.cos(a)*L*s,y+math.sin(a)*L*s; d.line([(x,y),(x2,y2)],fill=c,width=int(w*s)); d.ellipse([x2-w*s/2,y2-w*s/2,x2+w*s/2,y2+w*s/2],fill=c); [coral(x2,s,c,a+q+R.uniform(-.1,.1),L*.72,w*.72,y2) for q in (-.5,.45)]
for x,s,c in ((80,1.2,'#f2557b'),(560,.9,'#ff9f6b'),(640,.8,'#ffd23f'),(1380,1.0,'#f2557b'),(1560,.8,'#ff7f50'),(2300,1.1,'#ffd23f'),(2600,1.2,'#ff7f50'),(2860,1.0,'#f2557b')): coral(x,s,c)
for x in list(range(220,480,44))+list(range(1180,1330,40))+list(range(2420,2560,40))+list(range(2960,3070,38)): h=R.uniform(170,330); d.line([(x+22*math.sin(t*5+x),H-h*t) for t in [j/12 for j in range(13)]],fill=R.choice(['#1f8f6b','#2fae7f','#157a63']),width=26,joint='curve')
for _ in range(46): x,y,r=R.uniform(0,W),R.uniform(560,980),R.uniform(6,18); d.ellipse([x-r,y-r,x+r,y+r],outline='#c9f0f0',width=4)
a=im.resize((1536,512),Image.LANCZOS); a.save('tex/mural_d.png'); Image.new('RGB',(64,64),(128,128,255)).save('tex/mural_n.png'); Image.new('L',(64,64),140).save('tex/mural_r.png')
o='../ship/app/pub/hall/'; a.transpose(Image.FLIP_TOP_BOTTOM).save(o+'tx_mural_d.webp',quality=84,method=6)
b=Image.open(o+'tx_art_n.webp').convert('RGB'); import numpy as np; m=np.asarray(b).reshape(-1,3).mean(0); print('n mean',m); Image.new('RGB',(16,16),(128,128,140)).save(o+'tx_mural_n.webp',lossless=True)
