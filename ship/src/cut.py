# a rendered room into the files the page loads:  cut.py id render.png
import sys; from PIL import Image,ImageFilter
for a in sys.argv[1:]:
    k,f=a.split('='); im=Image.open(f).convert('RGB'); W,H=im.size; big=W>2000
    if big: im=im.filter(ImageFilter.UnsharpMask(1.1,55,1))
    h=W//2
    for n,b in (('a',(0,0,h,H)),('b',(h,0,W,H))):
        im.crop(b).save(f'../app/pub/room/{k}_{n}.webp',quality=84 if big else 80,method=6);
    im.resize((1536,round(1536*H/W)),Image.LANCZOS).save(f'../app/pub/room/{k}_s.webp',quality=74,method=6)
    import os
    m=f'../out/m_{k}.png'
    if k!='park' and os.path.exists(m): Image.open(m).convert('RGB').save(f'../app/pub/room/{k}_m.webp',lossless=True,method=6)
    print(k,W,H)
