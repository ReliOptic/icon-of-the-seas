# furniture and plants (Poly Haven, CC0) and parts the rooms share
from pano import *
AS=os.path.abspath('../../assets')+'/'
LIB={}
def lib(name):
    """import once, keep the meshes as a hidden template: list of (mesh, matrix)"""
    if name in LIB: return LIB[name]
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{AS}{name}/{name}.gltf'); new=[o for o in bpy.data.objects if o not in before]; bpy.context.view_layer.update()
    L=[(o.name,o.data,o.matrix_world.copy()) for o in new if o.type=='MESH']
    for o in new: bpy.data.objects.remove(o)
    LIB[name]=L; return L
def dims(name,part=None):
    import mathutils; P=[]
    for n,me,M in lib(name):
        if part and part not in n: continue
        P+= [M@mathutils.Vector(v.co) for v in me.vertices]
    P=np.array(P); return P.min(0).round(2),P.max(0).round(2),[n for n,_,_ in lib(name)]
def put(name,x,y,z,rot=0,s=1,part=None,centre=False,tilt=0,mat=None):
    from mathutils import Matrix
    T=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')@Matrix.Rotation(tilt,4,'X')@Matrix.Scale(s,4)
    for n,me,M in lib(name):
        if part is not None and not n.startswith(part) : continue
        if mat is not None:
            k=me.name+mat.name; me=bpy.data.meshes.get(k) or me.copy(); me.name=k; me.materials.clear(); me.materials.append(mat)
        o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o)
        if centre: M=M.copy(); M.translation.x=0; M.translation.y=0
        o.matrix_world=T@M
def uvwood(name='wood',col=(1,1,1),rough=.45,scale=2.4,coat=0):
    if name in XM: return XM[name]
    m=pbr(name,rough=rough,coat=coat); uv=N(m,'ShaderNodeTexCoord'); mp=N(m,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/scale,1/scale,1); lk(m,uv.outputs['UV'],mp.inputs[0]); t=N(m,'ShaderNodeTexImage'); t.image=img('teak.jpg'); lk(m,mp.outputs[0],t.inputs[0]); mx=N(m,'ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; lk(m,t.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*col,1); lk(m,mx.outputs[2],bsdf(m).inputs['Base Color']); bump(m,t.outputs[0],.2,.003); return m
def tiles(name,a='cdc6b8',b='bdb4a4',grout='8d8578',size=.6,rough=.18,vec=None,gap=.006,bmp=.15):
    if name in XM: return XM[name]
    m=pbr(name,rough=rough); k=N(m,'ShaderNodeTexBrick'); k.offset=.5; lk(m,coords(m) if vec is None else vec(m),k.inputs['Vector']); k.inputs['Color1'].default_value=(*S(a),1); k.inputs['Color2'].default_value=(*S(b),1); k.inputs['Mortar'].default_value=(*S(grout),1); k.inputs['Scale'].default_value=1; k.inputs['Mortar Size'].default_value=gap; k.inputs['Brick Width'].default_value=size; k.inputs['Row Height'].default_value=size/2 if size<.5 else size
    lk(m,k.outputs[0],bsdf(m).inputs['Base Color']); bump(m,k.outputs['Fac'],-bmp,.004); n=noise(m,3); lk(m,ramp(m,n.outputs[0],(rough*.6,)*3,(rough*1.5,)*3,.35,.65),bsdf(m).inputs['Roughness']); return m
def fabric(name,col,rough=.95):
    if name in XM: return XM[name]
    m=pbr(name,col,rough,sheen=.3); w=noise(m,420,2,coords(m)); bump(m,w.outputs[0],.35,.002); return m
def glow(name,col,k): return pbr(name,(0,0,0),.5,em=col,emk=k)
def arcbox(B,mat,c,r0,r1,z0,z1,a0,a1,seg=.5,mats=None,skip=''):
    n=max(2,int(abs(a1-a0)*r1/seg)); A=np.linspace(a0,a1,n+1); P=lambda r,z:[(c[0]+r*math.cos(a),c[1]+r*math.sin(a),z) for a in A]; F=[(i,i+1,n+2+i,n+1+i) for i in range(n)]; m=lambda k:(mats or {}).get(k,mat); f=[q[::-1] for q in F]
    s0=[(a-a0)*r0 for a in A]; s1=[(a-a0)*r1 for a in A]
    if 't' not in skip: B.add(m('t'),P(r0,z1)+P(r1,z1),f,[(s,0) for s in s1]+[(s,r1-r0) for s in s1])
    if 'b' not in skip: B.add(m('b'),P(r0,z0)+P(r1,z0),F)
    if 'o' not in skip: B.add(m('o'),P(r1,z0)+P(r1,z1),F,[(s,0) for s in s1]+[(s,z1-z0) for s in s1])
    if 'i' not in skip: B.add(m('i'),P(r0,z0)+P(r0,z1),f,[(s,0) for s in s0]+[(s,z1-z0) for s in s0])
    if 'e' not in skip:
        for a,fl in ((A[0],0),(A[-1],1)):
            q=[(c[0]+r*math.cos(a),c[1]+r*math.sin(a),z) for r,z in ((r0,z0),(r1,z0),(r1,z1),(r0,z1))]; B.add(m('e'),q[::-1] if fl else q,[(0,1,2,3)],[(0,0),(r1-r0,0),(r1-r0,z1-z0),(0,z1-z0)])
def pick(table):
    return lambda n: table[n]() if callable(table[n]) else table[n]
import re
PR=np.random.default_rng(77)
def plant(name,x,y,z,rot=None,s=1,k=None,mat=None):
    """one variant of a plant sheet, standing on its own foot"""
    from mathutils import Matrix
    key=lambda n:(re.search(r'_([a-h])(?:_LOD0)?(?:\.\d+)?$',n) or re.search(r'_(0\d)(?:_LOD0)?(?:\.\d+)?$',n) or [0,n])[1]
    L=lib(name); ks=sorted({key(n) for n,_,_ in L}); v=ks[int(PR.integers(len(ks))) if k is None else k]; rot=PR.random()*6.28 if rot is None else rot; T=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')@Matrix.Scale(s,4); base=None
    for n,me,M in L:
        if key(n)!=v: continue
        M=M.copy(); base=base or M.translation.copy(); M.translation=M.translation-base; o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); o.matrix_world=T@M
