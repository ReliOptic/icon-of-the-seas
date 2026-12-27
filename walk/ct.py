import sys,json,re,numpy as np; from PIL import Image
NAME=sys.argv[1]
def L(c): c=np.asarray(c,float)/255; c=np.where(c<=.03928,c/12.92,((c+.055)/1.055)**2.4); return c@[.2126,.7152,.0722]
R=json.load(open(f'out/{NAME}.json')); R.sort(key=lambda r:(r['h'],r['pi']))
for r in R:
    A=np.asarray(Image.open(f"out/{NAME}_{r['h']}_{r['pi']}.png").convert('RGB')); o=[]
    for n,x,y,w,h,c in r['names']:
        b=L(A[int(y+8):int(y+h-8),max(0,int(x)):int(x+w)].reshape(-1,3).mean(0)); f=lambda q:(max(q,b)+.05)/(min(q,b)+.05); t=L([int(v) for v in re.findall(r'\d+',c)[:3]]); o.append((round(f(t),1),round(f(L([246,238,224])),1),round(f(L([20,26,38])),1),int(y)))
    print(NAME,r['h'],r['pi'],'min now',min([q[0] for q in o],default=None))
