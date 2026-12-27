# more floors and cloths drawn by code
import numpy as np; exec(open('maketex.py').read().split('# cream stone')[0]); n=1024
rd=lambda f,s=n:np.asarray(Image.open(M+f).convert('RGB').resize((s,s),Image.LANCZOS),float)/255
y,x=np.mgrid[:n,:n]; g=fbm(n,12,(6,3,1.5,.8)); fz=np.random.default_rng(5).normal(size=(n,n))
# teak deck: 12 boards over 1.2 m, black caulk between, butt joints here and there
wd=rd('white_oak_veneer_d.jpg'); wd=wd/wd.mean((0,1)); q=np.random.default_rng(7); w=n/12; k=(y/w).astype(int); off=q.integers(0,n,12); a=np.zeros((n,n,3)); 
for i in range(12): m=k==i; s=np.roll(wd,(int(off[i]),int(i*83)),(1,0)); a[m]=(s*np.array([.60,.415,.265])*(1+q.normal(0,.09)))[m]
d=np.minimum(y%w,w-1-y%w); j=np.zeros((n,n)); 
for i in range(12): m=k==i; j[m]=np.minimum(np.abs(x-off[i]),n-np.abs(x-off[i]))[m]<1.6
c=np.clip((d-1.7)/1.2,0,1)*(1-j); a=a*(1+.10*g[...,None]); a=a*c[...,None]+np.array([.05,.045,.04])*(1-c[...,None]); save('teak',a,G(c*.5+.05*(wd.mean(-1)-1),.7),.52+.10*g+.2*(1-c))
# pool tiles 2.5 cm
t=n//32; q=np.random.default_rng(8); v=q.random((32,32)); pal=np.array([[.12,.52,.62],[.20,.64,.72],[.32,.75,.80],[.10,.42,.56],[.55,.86,.88]]); id_=np.digitize(v,[.28,.62,.84,.95]); col=pal[id_]*(1+q.normal(0,.05,(32,32,1))); a=col[y//t,x//t]; d=np.minimum(np.minimum(x%t,t-1-x%t),np.minimum(y%t,t-1-y%t)); c=np.clip((d-1.2)/1.4,0,1); a=a*c[...,None]+np.array([.62,.74,.74])*(1-c[...,None]); save('pool',a,G(c*.6,.8),.16+.4*(1-c))
# pavers 20x10 cm in running bond
bh=n//16; bw=n//8; ry=y//bh; xx=(x+(ry%2)*bw//2)%n; rx=xx//bw; q=np.random.default_rng(9); tone=q.normal(0,.10,(16,8))[ry,rx]; hue=q.normal(0,.025,(16,8))[ry,rx]; d=np.minimum(np.minimum(xx%bw,bw-1-xx%bw),np.minimum(y%bh,bh-1-y%bh)); c=np.clip((d-1.8)/2.6,0,1); f=fbm(n,20,(20,8,3,1.2)); a=np.array([.56,.485,.41])*(1+tone[...,None]+.16*f[...,None]); a[...,0]*=1+hue; a[...,2]*=1-hue; a=a*c[...,None]+np.array([.25,.22,.19])*(1-c[...,None]); save('paver',a,G(c*.9+.10*f,.9),.62+.14*f+.2*(1-c))
# short green turf
f=fbm(n,21,(80,40,3,1.2,.7),.8); b=G(fz,(2.6,.6),mode='wrap')*2.2+G(np.roll(fz,99),(.6,2.6),mode='wrap')*2.2; a=np.array([.27,.42,.13])*(1+.45*b[...,None]+.18*f[...,None]); save('turf',a,b*1.2,.92+0*b)
# the stateroom carpet: long waves in blue and sand
b=fbm(n,22,(90,50,24)); u=np.sin(2*np.pi*(3*y/n+.55*b+.10*np.sin(4*np.pi*x/n))); v=np.sin(2*np.pi*(7*y/n+.9*b)); a=np.array([.185,.275,.345])*(1+0*u[...,None]); m=np.clip(u*1.6-.2,0,1)[...,None]; a=a*(1-m)+np.array([.33,.42,.47])*m; m=np.clip((v-.72)*5,0,1)[...,None]*.75; a=a*(1-m)+np.array([.56,.54,.47])*m; a*=1+.20*G(fz,.8)[...,None]; save('wave',a,G(fz,.8)*.9,.95+0*u)
# rubber crumb, tinted where it is laid
P=np.random.default_rng(23).random((7000,2))*n; Qp=np.concatenate([P+[i*n,jj*n] for i in(-1,0,1) for jj in(-1,0,1)]); D,I=cKDTree(Qp).query(np.stack([x,y],-1).reshape(-1,2),k=2,workers=2); D=D.reshape(n,n,2); I=(I[:,0]%7000).reshape(n,n); e=np.clip((D[...,1]-D[...,0])/3.,0,1); v=np.random.default_rng(24).normal(0,.10,7000)[I]; a=np.ones((n,n,3))*(.80*(1+v)*(.72+.28*e))[...,None]; save('rubber',a,G(e*.7,.7),.68+.12*(1-e))
# linen weave, nearly white
w1=np.sin(x*2*np.pi/6)*np.sin(y*2*np.pi/6+np.pi*(x//6)); a=np.ones((n,n,3))*(.90*(1+.035*w1+.05*G(fz,(1,7),mode='wrap')*4*.3+.05*G(np.roll(fz,9),(7,1),mode='wrap')*4*.3))[...,None]; save('linen',a,w1*.25+G(fz,2)*.6,.9+0*w1,1.2)
# a print for the wall: the sea in seven bands
W_,H_=1024,448; r=np.random.default_rng(21); Y,X=np.mgrid[0:H_,0:W_]; im=np.zeros((H_,W_,3))+[236,205,184.]
for i,c in enumerate([(214,168,150),(186,150,156),(132,146,166),(84,128,146),(46,102,122),(24,72,96),(14,48,72)]): b=H_*(.30+.10*i)+18*np.sin(X/W_*2*np.pi*(1+.35*i)+i*1.3)+7*np.sin(X/W_*2*np.pi*(4+i)+i*2.1); m=np.clip((Y-b)/2.5,0,1)[...,None]; tx=1+.05*np.sin((Y-b)/3.2+4*np.sin(X/90+i))[...,None]; im=im*(1-m)+np.array(c)*tx*m
im=np.clip(im+r.normal(0,3,im.shape),0,255).astype('uint8'); Image.fromarray(im).save('tex/art_d.png'); Image.fromarray(np.full((64,64,3),(128,128,255),np.uint8)).save('tex/art_n.png'); Image.fromarray(np.full((64,64),200,np.uint8)).save('tex/art_r.png'); print('ok2')
