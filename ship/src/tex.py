import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter
r=np.random.default_rng(3)
def tn(n,s,seed=0,ax=(1,1)): 
    g=np.random.default_rng(seed).normal(size=(n,n)); g=gaussian_filter(g,(s*ax[0],s*ax[1]),mode='wrap'); return (g-g.mean())/g.std()
# teak planks: 16 boards over 2.4 m
n=1024; b=16; w=n//b; T=np.zeros((n,n,3)); base=np.array([186,146,103.])
for i in range(b):
    v=r.normal(0,1); g=tn(n,1.2,i,(1,60))[:w]*5+tn(n,.8,i+50,(1.4,18))[:w]*4; c=base*(1+.055*v)+np.array([4,0,-5])*r.normal()
    T[i*w:(i+1)*w]=c+g[...,None]*[1,.95,.85]; j=int(r.integers(n)); T[i*w:(i+1)*w,j:j+3]*=.55; T[i*w:i*w+3]=[52,44,38]
Image.fromarray(np.clip(T,0,255).astype('uint8')).resize((512,512),1).save('../tex/teak.jpg',quality=88)
# sea: sum of real wave trains (JONSWAP-like, tileable), slope map
n=512; L=64.0; k=np.fft.fftfreq(n,1/n)*2*np.pi/L; kx,ky=np.meshgrid(k,k); K=np.hypot(kx,ky); K[0,0]=1; wd=np.array([.86,.5]); c=(kx*wd[0]+ky*wd[1])/K
kp=2*np.pi/9.0; P=np.exp(-1.25*(kp/K)**2)/K**3.6*(np.abs(c)**3*.8+.2); P[0,0]=0; P*=np.exp(-(K*.06)**2)
h=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*np.sqrt(P)).real; h/=h.std(); H=np.fft.fft2(h); sx=np.fft.ifft2(1j*kx*H).real; sy=np.fft.ifft2(1j*ky*H).real; s=max(sx.std(),sy.std())*3.2
N=np.stack([sx/s*.5+.5,sy/s*.5+.5,np.clip(h/6+.5,0,1)],-1); Image.fromarray(np.clip(N*255,0,255).astype('uint8')).save('../tex/sea.png')
# leaves, 2x2 clusters with alpha
A=Image.new('RGBA',(512,512),(70,110,50,0)); 
for q in range(4):
    im=Image.new('RGBA',(1024,1024),(64,104,44,0)); d=ImageDraw.Draw(im)
    for _ in range(150):
        a=r.uniform(0,6.28); rr=460*np.sqrt(r.uniform(0,.82)); cx,cy=512+rr*np.cos(a)*.88,512+rr*np.sin(a)*.88; L_=r.uniform(70,120); th=r.uniform(0,6.28); t=np.linspace(0,1,12); wv=np.sin(t*np.pi)**.8*L_*.24; ux,uy=np.cos(th),np.sin(th); g=r.uniform(.6,1.25)
        pts=[(cx+ux*L_*(s-.5)-uy*v,cy+uy*L_*(s-.5)+ux*v) for s,v in zip(t,wv)]+[(cx+ux*L_*(s-.5)+uy*v,cy+uy*L_*(s-.5)-ux*v) for s,v in zip(t[::-1],wv[::-1])]
        d.polygon(pts,fill=(int(66*g+12),int(112*g),int(46*g),255)); d.line([pts[0],pts[11]],fill=(int(96*g+20),int(140*g),int(70*g),255),width=3)
    A.paste(im.resize((256,256),1),((q%2)*256,(q//2)*256))
A.save('../tex/leaf.png')
