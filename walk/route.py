# where the passers-by walk: a loop through named points, kept away from things
import sys,json,math,heapq,importlib; import numpy as np; from scipy.ndimage import distance_transform_edt as EDT
import os; W=os.path.dirname(os.path.abspath(__file__))+'/'; NAV=json.load(open(W+'out/navs.json'))
PTS=dict(park=[[(-23,0),(-13,2),(-3,1),(5,4.5),(14,3),(23,1),(23,-3),(13,-3.5),(4,-4.5),(-4,-3),(-13,-2),(-23,-2.5)]],
 bay=[[(-17,-8),(-6,-7.2),(4,-7.4),(17,-7.6),(25,-3),(25,5),(15,7.5),(7,7.8),(-4,7.6),(-15,7.6),(-21,3),(-21,-4)]],
 surf=[[(27,-1),(20,1),(12,4),(3,6.5),(-7,4),(-14,5),(-26,4.6),(-14,3.9),(-8,1),(-6,-5),(2,-6.6),(10,-4),(19,-2.4)]],
 thrill=[[(-28,-2),(-14,0),(-2,-3),(8,2),(22,2),(29,-1),(22,-5),(6,-5.6),(-8,-5),(-20,-5)],[(-5,20),(-5,12),(-6,6),(2,4),(5.4,12),(5.4,21),(-1,23)]],
 hide=[[(-1,5),(3,0),(-1,-5),(-4,-9),(-9,-8.2),(-4,-9.4),(0,-8),(3,-3),(3,4),(-1,8),(-8,9),(-3,8.6)]])
def route(r):
    n=NAV[r]; H=np.load(W+f'out/H_{r}.npy')[0]; X0,Y0=n['lo']; C=n['c']; ok=H>-.5; D=EDT(ok)*C; NY,NX=ok.shape; cell=lambda p:(int((p[1]-Y0)/C),int((p[0]-X0)/C)); out=[]
    def near(p):
        j,i=cell(p); J,I=np.where(D>.35); k=np.argmin((J-j)**2+(I-i)**2); return int(J[k]),int(I[k])
    for loop in PTS[r]:
        Q=[near(p) for p in loop]; path=[]
        for a,b in zip(Q,Q[1:]+Q[:1]):
            pq=[(0,a)]; g={a:0}; pr={}
            while pq:
                _,c=heapq.heappop(pq)
                if c==b: break
                for dj in (-1,0,1):
                    for di in (-1,0,1):
                        q=(c[0]+dj,c[1]+di)
                        if (dj or di) and 0<=q[0]<NY and 0<=q[1]<NX and ok[q] and abs(H[q]-H[c])<.26:
                            w=math.hypot(dj,di)*(1+2.5*max(0,.8-D[q])**2*4); v=g[c]+w
                            if v<g.get(q,1e9): g[q]=v; pr[q]=c; heapq.heappush(pq,(v+math.hypot(q[0]-b[0],q[1]-b[1]),q))
            if b not in g: print(r,'cut',a,b); continue
            s=[b]
            while s[-1]!=a: s.append(pr[s[-1]])
            path+=s[::-1][:-1]
        P=np.array([(X0+(i+.5)*C,Y0+(j+.5)*C) for j,i in path]); k=np.ones(9)/9; S=np.c_[[np.convolve(np.r_[P[-4:,q],P[:,q],P[:4,q]],k,'valid') for q in (0,1)]].T; S=S[::6]; L=np.linalg.norm(np.diff(S,axis=0),axis=1).sum(); bad=sum(not ok[cell(p)] for p in S); print(r,len(S),'points',round(L),'m; off',bad); out.append([[round(float(a),2),round(float(b),2)] for a,b in np.r_[S,S[:1]]])
    json.dump(out,open(W+f'../ship/app/src/ways/{r}.json','w'))
for r in sys.argv[1:]: route(r)
