import bpy, sys, os
from collections import Counter
f = sys.argv[sys.argv.index('--')+1]
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
bpy.ops.import_scene.vrm(filepath=f)
for o in bpy.data.objects:
    line = f"{o.type:9} {o.name:30} parent={o.parent.name if o.parent else '-'}"
    if o.type=='MESH':
        me=o.data; c=Counter(p.material_index for p in me.polygons)
        line += f" v={len(me.vertices)} sk={len(me.shape_keys.key_blocks) if me.shape_keys else 0} mats=" + ",".join(f"{o.material_slots[i].material.name}:{n}" for i,n in c.items())
        import mathutils
        ws=[o.matrix_world@v.co for v in me.vertices]; line+=f" z=[{min(w.z for w in ws):.2f},{max(w.z for w in ws):.2f}]"
    if o.type=='ARMATURE': line += f" bones={len(o.data.bones)}"
    print(line)
a=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
print([b.name for b in a.data.bones][:200])
ext=a.data.vrm_addon_extension
print('spec', ext.spec_version)
