# the people, once, for every hall
import numpy as np,json,struct,glob,os,shutil,meshoptimizer as mo
W=os.path.dirname(os.path.abspath(__file__))+'/'; OUT=W+'../ship/app/pub/hall/'; B=[]; J=dict(a={},c={})
def vb(a): a=np.ascontiguousarray(a); s=a.dtype.itemsize*(a.shape[1] if a.ndim>1 else 1); assert s%4==0; B.append(bytes(mo.encode_vertex_buffer(a,len(a),s))); return [len(B)-1,len(a),s]
def ib(t,n): t=np.ascontiguousarray(t.astype(np.uint32).ravel()); B.append(bytes(mo.encode_index_buffer(t,t.size,n))); return [len(B)-1,int(t.size),4]
ax=lambda v:np.c_[v[:,0],v[:,2],-v[:,1]]
for f in sorted(glob.glob(W+'people/*Adult*.npz')):
    n=os.path.basename(f)[:-4]; k=n[0].lower()+n.split('_')[-1]; z=np.load(f); d=dict(rest=[round(float(x),5) for x in z['rest'].reshape(32,16)[:,:12].ravel()])
    for l in 'ab':
        i=z[l+'_i'].astype(np.int64); u,first=np.unique(i.ravel(),return_index=True); o=u[np.argsort(first)]; inv=np.zeros(len(z[l+'_p']),np.int64); inv[o]=np.arange(len(o)); i=inv[i]; g=lambda x:z[l+'_'+x][o]
        w=np.round(g('w')*255).astype(int); w[np.arange(len(w)),w.argmax(1)]+=255-w.sum(1); p=np.round(np.c_[g('p'),np.zeros(len(o))]*8000).astype(np.int16); uv=np.round(np.clip(g('u'),0,1)*65535).astype(np.uint16)
        d[l]=dict(p=vb(p),n=vb(np.round(np.c_[g('n'),np.zeros(len(o))]*127).astype(np.int8)),u=vb(uv),j=vb(g('j').astype(np.uint8)),w=vb(w.clip(0,255).astype(np.uint8)),i=ib(i,len(o)))
    J['a'][k]=d; shutil.copy(W+'people/'+n+'.webp',OUT+'p_'+k+'.webp')
for f in sorted(glob.glob(W+'people/clip_*.npz')):
    z=np.load(f); 
    if len(z['q'])<8: continue
    q=z['q']; J['c'][os.path.basename(f)[5:-4]]=dict(n=len(q),dt=round(float(z['dt']),5),q=vb(np.round(q.reshape(-1,4)*32000).astype(np.int16)),p=[round(float(x),4) for x in z['p'].ravel()])
import people as PP; J['par']=PP.PAR
off=0; J['b']=[]
for b in B: J['b'].append([off,len(b)]); off+=(len(b)+3)//4*4
js=json.dumps(J,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
with open(OUT+'people.bin','wb') as f:
    f.write(struct.pack('<4sI',b'HALL',len(js))+js); [f.write(b+b'\0'*(-len(b)%4)) for b in B]
print('people.bin',os.path.getsize(OUT+'people.bin')//1000,'KB',list(J['a']),list(J['c']))
