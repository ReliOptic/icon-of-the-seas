import json,sys,os,subprocess,concurrent.futures as cf
def go(a):
    os.makedirs(a,exist_ok=True); f=f'{a}/files.json'
    if not os.path.exists(f): subprocess.run(['curl','-s','-m','40',f'https://api.polyhaven.com/files/{a}','-o',f])
    d=json.load(open(f))
    if 'gltf' not in d: return a,'none',0
    g=d['gltf']['1k']['gltf']; L=[(g['url'],f'{a}/{a}.gltf',g['size'])]+[(v['url'],f'{a}/{k}',v['size']) for k,v in g['include'].items()]
    tot=sum(x[2] for x in L)
    if tot>70e6: return a,'BIG',tot//1000000
    for u,p,s in L:
        os.makedirs(os.path.dirname(p),exist_ok=True)
        if not os.path.exists(p) or os.path.getsize(p)!=s: subprocess.run(['curl','-s','-m','90',u,'-o',p])
    return a,'ok',tot//1000000
A=sys.argv[1:]
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(go,A): print(*r)
