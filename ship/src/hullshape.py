# the ship's own outline from the side, for the way back
import numpy as np,json,math; from ship import build; from PIL import Image,ImageDraw
B=build(); k=8; W=round(366*k); H=round(78*k); im=Image.new('1',(W,H)); d=ImageDraw.Draw(im)
for (m,s),q in B.m.items():
    V=np.concatenate(q['V'])
    for f in q['F']:
        p=V[list(f)]
        if p[:,2].max()<0: continue
        d.polygon([(x*k,H-max(0,z)*k) for x,_,z in p],fill=1,outline=1)
a=np.asarray(im); im.save('../out/hull.png'); cols=[]
kk=128/366
top=[(x,78-(np.argmax(a[:,min(W-1,round(x*k))])/k if a[:,min(W-1,round(x*k))].any() else 78)) for x in np.arange(0,365.5,2.2)]
bot=[(x,78-(H-1-np.argmax(a[::-1,min(W-1,round(x*k))]))/k if a[:,min(W-1,round(x*k))].any() else 0) for x in np.arange(0,365.5,2.2)]
Y0=29.5; P=lambda x,z:f'{2+x*kk:.1f} {Y0-z*kk:.1f}'
dd='M'+'L'.join(P(*q) for q in top)+'L'+'L'.join(P(x,max(0,z)) for x,z in bot[::-1])+'Z'
json.dump(dict(d=dd,x0=2,y0=Y0,k=round(kk,4)),open('../app/src/hull.json','w')); print(len(dd))
