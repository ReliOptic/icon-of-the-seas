import sys; from bl import *; import ship,props
import bpy; from mathutils import Matrix
clear(); B=ship.build(); props.extra(B); load(B); I=props.places(); print({k:len(v) for k,v in I.items()},'tris',B.tris())
def inst(I):
    for k,f in props.TEMPL.items():
        T=Bag=__import__('geo').Bag(); f(T); c=bpy.data.collections.new('T_'+k); load(T,'t_'+k,c)
        for p in I[k]:
            e=bpy.data.objects.new(k,None); e.instance_type='COLLECTION'; e.instance_collection=c; e.location=p[:3]; e.rotation_euler=(0,0,p[3]); e.scale=(p[4],)*3; bpy.context.scene.collection.objects.link(e)
        print(k,T.tris())
inst(I); cycles(int(sys.argv[2])); sunsky(32,215,.7,5)
bpy.ops.mesh.primitive_plane_add(size=6000,location=(180,0,0)); p=bpy.context.object; m=bpy.data.materials.new('sea'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.01,.07,.13,1); b.inputs['Roughness'].default_value=.2; p.data.materials.append(m)
V=dict(side=dict(loc=(182,-900,30),look=(182,0,33),fov=24.2,res=(1600,560)),bow=dict(loc=(520,-120,40),look=(318,2,32),fov=30,res=(700,900)),aer=dict(loc=(120,-120,120),look=(165,0,40),fov=52,res=(1300,800)),stern=dict(loc=(-90,-70,80),look=(40,0,36),fov=45,res=(1000,800)),park=dict(loc=(190,0,62),look=(150,0,24),fov=60,res=(1000,800)))
for k in sys.argv[1].split(','): cam(**V[k]); render(os.path.abspath(f'../out/p_{k}.png'))
