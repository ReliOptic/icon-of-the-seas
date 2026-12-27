# what a phone or a laptop sees of a panorama:  persp.py pano out lon lat0 lat1 "w,h,yaw,pitch,vfov" ...
import sys,numpy as np; from PIL import Image
from scipy.ndimage import map_coordinates
P=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float); out=sys.argv[2]; lon,l0,l1=map(float,sys.argv[3:6]); H,W=P.shape[:2]; ims=[]
for a in sys.argv[6:]:
    w,h,y,p,f=map(float,a.split(',')); w,h=int(w),int(h); t=np.tan(np.radians(f/2)); X,Y=np.meshgrid((np.arange(w)+.5)/w*2-1,1-(np.arange(h)+.5)/h*2); d=np.stack([X*t*w/h,Y*t,np.ones_like(X)],-1); d/=np.linalg.norm(d,axis=-1,keepdims=True); p=np.radians(p); y0,z0=d[...,1]*np.cos(p)+d[...,2]*np.sin(p),d[...,2]*np.cos(p)-d[...,1]*np.sin(p)
    la=np.degrees(np.arcsin(np.clip(y0,-1,1))); lo=np.degrees(np.arctan2(d[...,0],z0))+y; lo=(lo+180)%360-180; u=(lo+lon)/(2*lon)*W-.5; v=(l1-la)/(l1-l0)*H-.5; ims.append(np.stack([map_coordinates(P[...,k],[v,u],order=1,mode='wrap' if lon==180 else 'nearest') for k in range(3)],-1))
hm=max(i.shape[0] for i in ims); W_=Image.new('RGB',(sum(i.shape[1]+6 for i in ims),hm)); x=0
for i in ims: W_.paste(Image.fromarray(np.clip(i,0,255).astype('uint8')),(x,0)); x+=i.shape[1]+6
W_.save(out)
