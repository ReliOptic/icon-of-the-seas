# floors, carpet and printed things, drawn by code from noise and scanned grain (Poly Haven, CC0)
import numpy as np, sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G
from scipy.spatial import cKDTree
M='../mats/'; r=np.random.default_rng(3)
def fbm(n,seed,octs=(64,32,16,8,4,2),fall=.6):
    q=np.random.default_rng(seed); o=0; a=1
    for s in octs: o=o+a*(lambda z:(z-z.mean())/z.std())(G(q.normal(size=(n,n)),s,mode='wrap')); a*=fall
    return o/np.abs(o).max()
def save(name,alb,h,rough,k=2.0):
    Image.fromarray((np.clip(alb,0,1)*255).astype(np.uint8)).save(f'tex/{name}_d.png')
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    Image.fromarray(((n*.5+.5)*255).astype(np.uint8)).save(f'tex/{name}_n.png'); Image.fromarray((np.clip(rough,0,1)*255).astype(np.uint8)).save(f'tex/{name}_r.png')
# cream stone, 4x4 tiles of 45 cm
n=1024; st=np.asarray(Image.open(M+'marble_01_d.jpg').convert('RGB').resize((n,n)),float)/255; st=st/st.mean((0,1)); f=fbm(n,1); g=fbm(n,2,(6,3,1.5,.8)); T=n//4; y,x=np.mgrid[:n,:n]; tx,ty=x//T,y//T; tone=r.normal(0,.022,(4,4))[ty,tx]; hue=r.normal(0,.008,(4,4))[ty,tx]
d=np.minimum(np.minimum(x%T,T-1-x%T),np.minimum(y%T,T-1-y%T)); gr=np.clip((d-1.2)/1.6,0,1); fl=np.stack([np.roll(f,(i*97,i*53),(0,1)) for i in range(16)])[(ty*4+tx),y,x]
a=np.array([.80,.735,.655])*(1+tone[...,None]+.055*fl[...,None]+.05*g[...,None]); a[...,0]*=1+hue; a[...,2]*=1-hue; a=a*gr[...,None]+np.array([.50,.45,.40])*(1-gr[...,None]); save('cream',a,G(gr*.5+.02*g,.6),.26+.10*fl+.06*g+.45*(1-gr))
# broken-stone mosaic: greys in pale grout
P=r.random((900,2))*n
for _ in range(2):
    pass
Q=np.concatenate([P+[i*n,j*n] for i in(-1,0,1) for j in(-1,0,1)]); t=cKDTree(Q); D,I=t.query(np.stack([x+6*G(r.normal(size=(n,n)),9,mode='wrap')*9,y+6*G(r.normal(size=(n,n)),9,mode='wrap')*9],-1).reshape(-1,2),k=2); D=D.reshape(n,n,2); I=(I[:,0]%900).reshape(n,n)
e=np.clip((D[...,1]-D[...,0]-3.2)/2.2,0,1); v=r.choice([.10,.16,.24,.36,.55],900,p=[.2,.25,.25,.18,.12])[I]; w=r.normal(0,.006,(900,3))[I]; a=(v[...,None]*np.array([1.02,.98,.95])+w*v[...,None]*3)*(1+.12*g[...,None]); a=a*e[...,None]+np.array([.60,.55,.50])*(1-e[...,None]); save('mosaic',a,G(e*.6+.03*g,.8),.30+.5*(1-e)+.05*g)
# the café carpet: brushed bands of ink, sand and brass
y2=np.linspace(0,1,n)[:,None]; x2=np.linspace(0,1,n)[None]; b=fbm(n,8,(70,40,20)); s=fbm(n,9,(24,3,2)); q=np.sin(2*np.pi*(2*x2+y2*1+.55*b))+.5*np.sin(2*np.pi*(5*x2-2*y2+.8*b))+.55*r.normal(size=(n,n)).cumsum(0)*0
q=q+.7*G(r.normal(size=(n,n)),(14,1.2),mode='wrap')*8; a=np.zeros((n,n,3))+[.045,.06,.10]; A=lambda c,m:a*(1-m[...,None])+np.array(c)*m[...,None]; a=A([.17,.20,.26],np.clip(q+.2,0,1)); a=A([.42,.37,.30],np.clip((q-.55)*1.6,0,1)); a=A([.40,.25,.09],np.clip((np.abs(q+.62)<.10)*1.,0,1)); fz=r.normal(size=(n,n)); a*=1+.22*G(fz,.7)[...,None]; save('carpet',a,G(fz,.8)*.8,.93+0*fz)
# spun fabric for chairs
w1=np.sin(x*2*np.pi/8)*np.sin(y*2*np.pi/8+np.pi*(x//8)); a=np.ones((n,n,3))*(1+.12*w1[...,None]+.10*G(fz,1.)[...,None])*.62; save('weave',a,w1*.35+G(fz,1)*.4,.92+0*w1)
print('ok')
