# Tạo Vương Lâm 15 tuổi (.vrm) từ Seed-san bằng Blender chạy ngầm.
#   blender -b --python blender/tao_vuong_lam.py -- tai-ve/Seed-san.vrm nhan-vat/vuong-lam-15t-blender.vrm
import bpy, bmesh, sys, math
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

SRC, DST = sys.argv[sys.argv.index('--') + 1: sys.argv.index('--') + 3]
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
bpy.ops.import_scene.vrm(filepath=SRC)
ARM = bpy.data.objects['Armature']
WEAR, HAIR, TAIL, HEAD = (bpy.data.objects[n] for n in ('wear', 'hair', 'hair_tail', 'head'))

def active(o):
    for x in bpy.context.view_layer.objects: x.select_set(False)
    bpy.context.view_layer.objects.active = o; o.select_set(True)

# ---------- 1. bỏ đồ robot ----------
bpy.data.objects.remove(bpy.data.objects['robo_arm'])
BO = {'wear_metal', 'armgear_plastic', 'robo_face', 'glass', 'backpack_metal', 'green_emit', 'backpack_nm', 'backpack_plastic', 'anim_logo'}
def mat_of(o, p): return o.material_slots[p.material_index].material.name
bm = bmesh.new(); bm.from_mesh(WEAR.data)
dele = [f for f in bm.faces if WEAR.material_slots[f.material_index].material.name in BO]
# găng tay hở ngón (body_nm quá cổ tay) cũng bỏ
bmesh.ops.delete(bm, geom=list(set(dele)), context='FACES')
bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
bm.to_mesh(WEAR.data); bm.free()

# ---------- 2. nhuộm texture ----------
def img_np(img):
    a = np.empty(img.size[0] * img.size[1] * 4, np.float32); img.pixels.foreach_get(a); return a.reshape(img.size[1], img.size[0], 4)
def img_set(img, a): img.pixels.foreach_set(a.ravel()); img.update(); img.pack()
def srgb(c): return np.array(c, np.float32)  # texture Blender lưu tuyến tính -> nhân trực tiếp đủ dùng
def uv_mask(o, mat_names, size, zmax=None, zmin=None, box=None, xabs=None):
    """Mặt nạ điểm ảnh phủ bởi UV của các mặt thuộc vật liệu cho trước (lọc theo độ cao nếu cần)."""
    W, H = size; m = np.zeros((H, W), bool); me = o.data; uv = me.uv_layers.active.data
    for p in me.polygons:
        if mat_of(o, p) not in mat_names: continue
        zc = sum((o.matrix_world @ me.vertices[v].co).z for v in p.vertices) / len(p.vertices)
        if zmax is not None and zc > zmax: continue
        if zmin is not None and zc < zmin: continue
        cc = sum(((o.matrix_world @ me.vertices[v].co) for v in p.vertices), Vector()) / len(p.vertices)
        if box and not (box[0] <= cc.x <= box[1] and box[2] <= cc.y <= box[3] and box[4] <= cc.z <= box[5]): continue
        if xabs and not (xabs[0] <= abs(cc.x) <= xabs[1]): continue
        pts = [uv[li].uv for li in p.loop_indices]
        for k in range(1, len(pts) - 1):
            tri = np.array([pts[0], pts[k], pts[k + 1]]) * [W, H]
            x0, y0 = np.floor(tri.min(0)).astype(int); x1, y1 = np.ceil(tri.max(0)).astype(int)
            x0, y0 = max(x0 - 1, 0), max(y0 - 1, 0); x1, y1 = min(x1 + 1, W - 1), min(y1 + 1, H - 1)
            if x1 < x0 or y1 < y0: continue
            X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
            (ax, ay), (bx, by), (cx, cy) = tri
            d = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(d) < 1e-9: continue
            l1 = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / d; l2 = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / d
            ins = (l1 >= -0.02) & (l2 >= -0.02) & (1 - l1 - l2 >= -0.02)
            m[y0:y1 + 1, x0:x1 + 1] |= ins
    return m
def lum(a): return 0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]
def images_of(mat): return {n.image.name: n.image for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image}

ROBE = srgb([0.36, 0.31, 0.25]); PANTS = srgb([0.22, 0.19, 0.16])
# áo (wear.png): xám nâu, viền xanh -> viền sẫm; quần sẫm hơn
wimg = bpy.data.images['wear']; a = img_np(wimg); L = lum(a[..., :3]); L = L / max(1e-3, np.percentile(L, 97))
mp = uv_mask(WEAR, {'huku_bake'}, wimg.size, zmax=0.7)
col = ROBE[None, None] * (0.55 + 0.5 * L[..., None])
colp = PANTS[None, None] * (0.6 + 0.5 * L[..., None])
a[..., :3] = np.where(mp[..., None], colp, col)
logo = uv_mask(WEAR, {'huku_bake'}, wimg.size, box=(-0.02, 0.2, -0.3, 0.02, 0.98, 1.26))  # xoá hình lục giác trên ngực
a[..., :3] = np.where(logo[..., None], ROBE[None, None] * 1.0, a[..., :3]); img_set(wimg, a)
nimg = bpy.data.images['nm_wear']; n = img_np(nimg)
if n.shape[:2] == logo.shape: n[..., :3] = np.where(logo[..., None], np.array([0.5, 0.5, 1.0], np.float32)[None, None], n[..., :3]); img_set(nimg, n)
# tay áo dài (body_nm dùng chung body.png với da): tô vùng UV của nó thành vải
bimg = bpy.data.images['body']; a = img_np(bimg)
ms = uv_mask(WEAR, {'body_nm'}, bimg.size); L = lum(a[..., :3])
a[..., :3] = np.where(ms[..., None], ROBE[None, None] * (0.9 + 0.6 * (L[..., None] - L[ms].mean())), a[..., :3])
SKIN = srgb([0.98, 0.80, 0.70])
hand = uv_mask(WEAR, {'body_nm', 'body_bake'}, bimg.size, xabs=(0.585, 1.0))  # bàn tay (găng cũ + ngón xanh) -> da
a[..., :3] = np.where(hand[..., None], SKIN[None, None] * (0.75 + 0.35 * L[..., None] / max(1e-3, L[hand].max())), a[..., :3])
torso = uv_mask(WEAR, {'body_bake'}, bimg.size, zmin=0.95, zmax=1.283, xabs=(0.0, 0.2))  # áo lót che ngực/vai hở
a[..., :3] = np.where(torso[..., None], srgb([0.55, 0.51, 0.44])[None, None], a[..., :3]); img_set(bimg, a)
# tóc đen ánh lam
himg = bpy.data.images['hair']; a = img_np(himg); a[..., :3] = a[..., :3] * [0.42, 0.42, 0.5]; img_set(himg, a)
# mắt: tròng nâu -> đen nâu sâu
fimg = bpy.data.images['faceparts']; a = img_np(fimg); c = a[..., :3]
mx, mn = c.max(-1), c.min(-1); sat = (mx - mn) / np.maximum(mx, 1e-3)
k = (sat > 0.25)[..., None]; g = lum(c)[..., None]
a[..., :3] = np.where(k, np.concatenate([g * .42, g * .36, g * .34], -1), c); img_set(fimg, a)

# ---------- 3. vật liệu mới (copy MToon của áo, thay ảnh màu trơn) ----------
HUKU = bpy.data.materials['huku_bake']
def solid_img(name, rgb, noise=0.06):
    im = bpy.data.images.new(name, 64, 64); r = np.random.default_rng(len(name))
    a = np.ones((64, 64, 4), np.float32); a[..., :3] = np.array(rgb) * (1 + noise * r.standard_normal((64, 64, 1))); img_set(im, np.clip(a, 0, 1)); return im
def mtoon_mat(name, rgb, shade=0.55):
    m = HUKU.copy(); m.name = name; im = solid_img('tex_' + name, rgb)
    e = m.vrm_addon_extension.mtoon1
    e.pbr_metallic_roughness.base_color_texture.index.source = im
    e.extensions.vrmc_materials_mtoon.shade_multiply_texture.index.source = im
    e.pbr_metallic_roughness.base_color_factor = (1, 1, 1, 1)
    e.extensions.vrmc_materials_mtoon.shade_color_factor = (shade, shade * 0.95, shade * 0.95)
    try: e.normal_texture.index.source = None
    except Exception: pass
    return m
M_SASH = mtoon_mat('that_lung', (0.16, 0.10, 0.065))
M_COLLAR = mtoon_mat('co_ao_trong', (0.62, 0.58, 0.50))
M_TRIM = mtoon_mat('vien_co', (0.24, 0.20, 0.16))
M_SHOE = mtoon_mat('giay_vai', (0.10, 0.085, 0.075))
M_TIE = mtoon_mat('day_buoc_toc', (0.30, 0.17, 0.09))

# ---------- 4. tay áo rộng kiểu hanfu: nới body_nm theo trục tay ----------
me = WEAR.data
sleeve_v = set()
for p in me.polygons:
    if mat_of(WEAR, p) == 'body_nm': sleeve_v.update(p.vertices)
def ss(x, a, b): x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
for vi in sleeve_v:
    v = me.vertices[vi]; x = abs(v.co.x)
    if x < 0.2 or x > 0.585: continue
    ax = Vector((v.co.x, 0.013, 1.234)); d = v.co - ax; d.x = 0
    f = 1 + 0.75 * ss(x, 0.3, 0.56)
    d = Vector((0, d.y * f, d.z * f))
    if d.z < 0: d.z *= 1 + 0.7 * ss(x, 0.32, 0.56)  # vạt tay áo rủ xuống
    v.co = ax + d

# ---------- 5. mesh vải dựng bằng code ----------
wbvh = BVHTree.FromObject(WEAR, bpy.context.evaluated_depsgraph_get())
def surf(x, z, off=0.006, front=True):
    o = Vector((x, -0.6 if front else 0.6, z)); d = Vector((0, 1 if front else -1, 0))
    hit = wbvh.ray_cast(o, d)
    if hit[0] is None: return None
    return hit[0] + hit[1] * off
def new_obj(name, verts, faces, mat):
    m = bpy.data.meshes.new(name); m.from_pydata(verts, [], faces); m.update()
    m.uv_layers.new(name='UVMap'); [setattr(l, 'uv', (0.5, 0.5)) for l in m.uv_layers[0].data]
    o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(mat); o.parent = ARM
    return o
def strip(path, width, off, name, mat):
    """Dải vải bám mặt trước áo theo đường (x,z)."""
    vs, fs = [], []
    pts = [surf(x, z, off) for x, z in path]
    pts = [p for p in pts if p]
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        n = Vector((0, -1, 0)); s = t.cross(n).normalized()
        vs += [p - s * width / 2, p + s * width / 2]
        if i: fs.append((2 * i - 2, 2 * i - 1, 2 * i + 1, 2 * i))
    return new_obj(name, vs, fs, mat)
def lerp_path(a, b, n=14): return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
# cổ chéo: vạt trái đè vạt phải (tờ mẫu: từ vai phải nhân vật chéo xuống hông trái)
strip(lerp_path((-0.065, 1.275), (0.11, 0.93), 20), 0.045, 0.008, 'co_cheo_ngoai', M_TRIM)
strip(lerp_path((0.065, 1.275), (0.0, 1.13), 10), 0.04, 0.007, 'co_cheo_trong', M_TRIM)
strip(lerp_path((-0.04, 1.285), (0.015, 1.2), 6), 0.028, 0.005, 'co_lot', M_COLLAR)
# thắt lưng vải: vòng quanh eo bám theo thân
def ring(zc, h, off, n=56):
    vs, fs = [], []
    for j, z in enumerate((zc - h / 2, zc + h / 2)):
        for i in range(n):
            a = 2 * math.pi * i / n; d = Vector((math.sin(a), -math.cos(a), 0))
            c = Vector((0, 0.03, z)); hit = wbvh.ray_cast(c + d * 0.5, -d)
            p = (hit[0] if hit[0] else c + d * 0.15) + d * off
            vs.append(p)
    for i in range(n): fs.append((i, (i + 1) % n, n + (i + 1) % n, n + i))
    return vs, fs
vs, fs = ring(0.905, 0.085, 0.012); sash = new_obj('that_lung', vs, fs, M_SASH)
# nút thắt + hai dải buông phía trước lệch trái
def tail_strip(x0, w, z0, z1, off, name):
    path = [(x0 + 0.012 * math.sin(i * 0.7), z0 - (z0 - z1) * i / 10) for i in range(11)]
    return strip(path, w, off, name, M_SASH)
tail_strip(0.05, 0.05, 0.9, 0.62, 0.022, 'dai_lung_1'); tail_strip(0.1, 0.045, 0.89, 0.66, 0.02, 'dai_lung_2')
kn = []; kf = []
for i in range(10):
    a = 2 * math.pi * i / 10; kn.append(Vector((0.075 + 0.035 * math.cos(a), 0, 0.905 + 0.03 * math.sin(a))))
p0 = surf(0.075, 0.905, 0.03); kn = [Vector((v.x, p0.y, v.z)) for v in kn] + [p0 + Vector((0, -0.012, 0))]
kf = [(i, (i + 1) % 10, 10) for i in range(10)]
new_obj('nut_that', kn, kf, M_SASH)

def transfer_weights(o, src=WEAR):
    active(o)
    md = o.modifiers.new('dt', 'DATA_TRANSFER'); md.object = src; md.use_vert_data = True
    md.data_types_verts = {'VGROUP_WEIGHTS'}; md.vert_mapping = 'POLYINTERP_NEAREST'
    md.layers_vgroup_select_src = 'ALL'; md.layers_vgroup_select_dst = 'NAME'
    bpy.ops.object.datalayout_transfer(modifier='dt'); bpy.ops.object.modifier_apply(modifier='dt')
    am = o.modifiers.new('Armature', 'ARMATURE'); am.object = ARM

# ---------- 6. giày vải: nhân bản da bàn chân, phồng ra ----------
active(WEAR); bpy.ops.object.mode_set(mode='EDIT')
bm = bmesh.from_edit_mesh(WEAR.data)
for f in bm.faces:
    f.select = (WEAR.material_slots[f.material_index].material.name == 'body_bake' and max(v.co.z for v in f.verts) < 0.085)
bmesh.update_edit_mesh(WEAR.data)
bpy.ops.mesh.duplicate(); bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
shoe = [o for o in bpy.context.selected_objects if o != WEAR][0]; shoe.name = 'giay'
for v in shoe.data.vertices: v.co += v.normal * 0.005
shoe.data.materials.clear(); shoe.data.materials.append(M_SHOE)

for o in bpy.data.objects:
    if o.type == 'MESH' and o.name in ('co_cheo_ngoai', 'co_cheo_trong', 'co_lot', 'that_lung', 'dai_lung_1', 'dai_lung_2', 'nut_that'):
        transfer_weights(o)

# ---------- 7. đuôi tóc: dài + dày hơn, rủ xuống lưng, buộc dây vải nâu ----------
active(ARM); bpy.ops.object.mode_set(mode='POSE')
pb = ARM.pose.bones['hair_tail_1']
root = ARM.data.bones['hair_tail_1'].head_local; end = ARM.data.bones['hair_tail_end'].tail_local
cur = (end - root).normalized(); want = Vector((0.0, 0.42, -1)).normalized()
rq = cur.rotation_difference(want)
bm_ = ARM.data.bones['hair_tail_1'].matrix_local.to_3x3()
pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (bm_.inverted() @ rq.to_matrix() @ bm_).to_quaternion()
pb.scale = (1.55, 1.55, 1.55)
bpy.ops.object.mode_set(mode='OBJECT')
# nướng dáng mới vào lưới đuôi tóc rồi áp tư thế thành tư thế gốc
active(TAIL); mod = [m for m in TAIL.modifiers if m.type == 'ARMATURE'][0]; bpy.ops.object.modifier_apply(modifier=mod.name)
am = TAIL.modifiers.new('Armature', 'ARMATURE'); am.object = ARM
active(ARM); bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.select_all(action='SELECT'); bpy.ops.pose.armature_apply(selected=False); bpy.ops.object.mode_set(mode='OBJECT')
# dây buộc
hb = ARM.data.bones['hair_tail_1']; c = hb.head_local + (hb.tail_local - hb.head_local) * 0.15; ax = (hb.tail_local - hb.head_local).normalized()
bpy.ops.mesh.primitive_torus_add(major_radius=0.02, minor_radius=0.008, location=c)
tie = bpy.context.active_object; tie.name = 'day_buoc'; tie.rotation_mode = 'QUATERNION'; tie.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(ax)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
tie.data.materials.append(M_TIE); tie.parent = ARM
vg = tie.vertex_groups.new(name='hair_tail_1'); vg.add(list(range(len(tie.data.vertices))), 1.0, 'REPLACE')
am = tie.modifiers.new('Armature', 'ARMATURE'); am.object = ARM

# ---------- 8. meta ----------
meta = ARM.data.vrm_addon_extension.vrm1.meta
meta.vrm_name = 'Vuong Lam 15t'
meta.version = '0.1'
try:
    meta.copyright_information = 'Based on Seed-san model by VirtualCast, Inc. (VRM Public License 1.0). Modified for phim Tien Nghich.'
except Exception as ex: print('meta', ex)

bpy.ops.export_scene.vrm(filepath=DST)
print('XONG', DST)
