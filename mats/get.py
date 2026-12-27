import json,sys,os,subprocess,concurrent.futures as cf
def go(a):
    f=f'{a}.json'
    if not os.path.exists(f): subprocess.run(['curl','-s','-m','30',f'https://api.polyhaven.com/files/{a}','-o',f])
    d=json.load(open(f)); o=[]
    for k,n in (('Diffuse','d'),('nor_gl','n'),('Rough','r')):
        if k not in d: o.append('no '+k); continue
        p=f'{a}_{n}.jpg'; u=d[k]['1k']['jpg']
        if not os.path.exists(p) or os.path.getsize(p)!=u['size']: subprocess.run(['curl','-s','-m','40',u['url'],'-o',p])
    return a,o
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(go,sys.argv[1:]): print(*r)
