# the tiled surfaces, as the page loads them: colour; and slope + roughness in one
import sys; from rk import *
from PIL import Image
D=W+'../ship/app/pub/hall/'; os.makedirs(D,exist_ok=True); tot=0
for t in TX:
    z={'cream':1024,'mosaic':1024,'carpet':1024,'weave':256}.get(t,768); a=Image.open(txf(t,'d')).convert('RGB').resize((z,z),Image.LANCZOS).transpose(Image.FLIP_TOP_BOTTOM); n=np.asarray(Image.open(txf(t,'n')).convert('RGB').resize((z,z),Image.LANCZOS)); r=np.asarray(Image.open(txf(t,'r')).convert('L').resize((z,z),Image.LANCZOS)); a.save(f'{D}tx_{t}_d.webp',quality=82,method=6); Image.fromarray(np.dstack([n[...,0],n[...,1],r])[::-1].copy()).resize((512,512) if z>512 else (z,z),Image.LANCZOS).save(f'{D}tx_{t}_n.webp',quality=84,method=6); s=[os.path.getsize(f'{D}tx_{t}_{k}.webp')//1000 for k in 'dn']; tot+=sum(s); print(t,z,s)
print('KB',tot)
