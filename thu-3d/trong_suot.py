# trong_suot.py <goc.vrm> <ra.vrm> : bản "nguyên anh / hồn" nửa trong suốt: ảnh màu -> lam trắng, ngực gần trong hẳn.
# Chạy: python3 trong_suot.py nhan-vat/tu-do-nam.vrm nhan-vat/nguyen-anh-tu-do-nam.vrm
import json, struct, sys, io
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
THAN, NGUC = 0.66, 0.12   # độ đặc thân / ngực
b = open(sys.argv[1], 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
bv = j['bufferViews']; kho = [B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']] for v in bv]
def doc(i):
    a = j['accessors'][i]; v = bv[a['bufferView']]; t = {5126: 'f4', 5125: 'u4', 5123: 'u2', 5121: 'u1'}[a['componentType']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    w = np.dtype(t).itemsize * k; st = v.get('byteStride', w); o = a.get('byteOffset', 0); d = kho[a['bufferView']]
    return np.stack([np.frombuffer(d, t, k, o + r * st) for r in range(a['count'])]) if st != w else np.frombuffer(d, t, a['count'] * k, o).reshape(-1, k)
anh = {}  # ảnh -> [đặc]
for m in j['meshes']:
    for p in m['primitives']:
        mt = j['materials'][p['material']]; ti = mt['pbrMetallicRoughness'].get('baseColorTexture')
        if not ti: continue
        im = j['textures'][ti['index']]['source']; ten = mt['name']
        A = anh.setdefault(im, Image.new('L', (512, 512), int(255 * THAN)))
        if 'Body' not in ten and 'Tops' not in ten: continue
        P, U, I = doc(p['attributes']['POSITION']), doc(p['attributes']['TEXCOORD_0']), doc(p['indices']).reshape(-1, 3); d = ImageDraw.Draw(A); cao = P[:, 1].max()
        for t in I:
            c = P[t].mean(0)
            r = np.hypot(c[0] / 0.15, (c[1] - 1.17) / 0.17)  # ngực: quanh xương ức
            if r < 1 and abs(c[2]) < 0.3: u = U[t] * 512; d.polygon([tuple(q) for q in u], fill=int(255 * (NGUC + (THAN - NGUC) * r ** 2.5)))
mau = np.array([0.66, 0.86, 1.0])
for im, A in anh.items():
    g = Image.open(io.BytesIO(kho[j['images'][im]['bufferView']])).convert('RGBA'); x = np.asarray(g).astype(float) / 255; l = (x[..., :3] * [0.35, 0.5, 0.15]).sum(-1)
    dac = x[..., 3] > 0.05
    if dac.any(): lo, hi = np.percentile(l[dac], [3, 97]); l = np.clip((l - lo) / max(hi - lo, 0.12), 0, 1)
    l = 0.6 + 0.4 * l; c = np.clip(mau * l[..., None] + 0.12 * l[..., None] ** 3, 0, 1)
    a = x[..., 3] * np.asarray(A.filter(ImageFilter.GaussianBlur(5)).resize(g.size)) / 255
    o = io.BytesIO(); Image.fromarray((np.dstack([c, a]) * 255).astype('u1')).save(o, 'PNG', optimize=True); kho[j['images'][im]['bufferView']] = o.getvalue()
for m in j['materials']:
    e = m['extensions']['VRMC_materials_mtoon']; eye = 'Eye' in m['name'] or 'Brow' in m['name']
    m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None); m['pbrMetallicRoughness']['baseColorFactor'] = [1, 1, 1, 1]; m['emissiveFactor'] = [0.1, 0.17, 0.24]
    e.update(transparentWithZWrite=not eye, shadeColorFactor=[0.62, 0.78, 0.95], outlineWidthMode='none', parametricRimColorFactor=[0.45, 0.75, 1.0], parametricRimFresnelPowerFactor=2.2, parametricRimLiftFactor=0.05)
ra = bytearray()
for v, d in zip(bv, kho): v['byteOffset'] = len(ra); v['byteLength'] = len(d); ra += d; ra += b'\0' * (-len(ra) % 4)
j['buffers'][0]['byteLength'] = len(ra); j['extensions']['VRMC_vrm']['meta']['name'] = sys.argv[2].split('/')[-1][:-4]
J = json.dumps(j, ensure_ascii=False, separators=(',', ':')).encode(); J += b' ' * (-len(J) % 4)
open(sys.argv[2], 'wb').write(struct.pack('<4sII', b'glTF', 2, 28 + len(J) + len(ra)) + struct.pack('<I4s', len(J), b'JSON') + J + struct.pack('<I4s', len(ra), b'BIN\0') + ra)
