import bpy, sys
from collections import defaultdict
f = sys.argv[sys.argv.index('--')+1]
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
bpy.ops.import_scene.vrm(filepath=f)
for name in ['wear','hair','head']:
    o=bpy.data.objects[name]; me=o.data; r=defaultdict(lambda:[9,-9,9,-9,9,-9])
    for p in me.polygons:
        m=o.material_slots[p.material_index].material.name
        for vi in p.vertices:
            c=o.matrix_world@me.vertices[vi].co; b=r[m]
            b[0]=min(b[0],c.x);b[1]=max(b[1],c.x);b[2]=min(b[2],c.y);b[3]=max(b[3],c.y);b[4]=min(b[4],c.z);b[5]=max(b[5],c.z)
    for m,b in r.items(): print(name,m,' '.join(f'{x:.2f}' for x in b))
    print(name,'groups',len(o.vertex_groups), [g.name for g in o.vertex_groups][:12])
for m in bpy.data.materials:
    if m.node_tree:
        imgs=[n.image.name+f"{tuple(n.image.size)}" for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image]
        print('MAT',m.name,imgs)
a=bpy.data.objects['Armature']
for bn in ['hips','spine','chest','neck','head 1','upper_arm.L','forearm.L','hand.L','thigh.L','shin.L','foot.L','toe.L','hair_tail_1','hair_tail_6','hair_tail_end']:
    b=a.data.bones[bn]; print('BONE',bn,tuple(round(x,3) for x in b.head_local),tuple(round(x,3) for x in b.tail_local))
