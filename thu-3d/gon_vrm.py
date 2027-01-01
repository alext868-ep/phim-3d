# Gọn .vrm sau khi xuất từ VRoid: thu hẹp tay áo loe, texture <= 1024, biểu cảm dạng sparse, gộp ảnh trùng. Giữ nguyên giấy phép/ xương/ biểu cảm.
#   python3 gon_vrm.py nhan-vat/*.vrm        (cần numpy + Pillow; chạy lại lên tệp đã gọn thì bỏ qua)
import sys, json, struct, io, hashlib, numpy as np
from PIL import Image
T = {5126: 'f4', 5123: 'u2', 5125: 'u4', 5121: 'u1'}; K = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
COT = dict(thuong=(0.085, 0.085), bao=(0.09, 0.115))  # bán kính tay áo (m) ở khuỷu, ở cổ tay
BAO = 'truong-su-huynh-ao-den ton-dai-tru chuong-mon au-duong tan-co-loi dao-hu tong-su-thuc truong-cuong bac-ca cam-bao-lao ly-truong-lao ma-truong-lao tam-to tam-su-huynh trung-nien-mat-lanh trung-nien-mat-vang truong-su-huynh thanh-nien-kiem-linh-cac'.split()
def gon(f):
    d = open(f, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); B = d[28 + n:]
    if J['asset'].get('extras', {}).get('gon'): return print(f, 'đã gọn, bỏ qua')
    V = J['bufferViews']; A = J['accessors']; N = J['nodes']; khoi = [bytearray(B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]) for v in V]
    def lay(i): a = A[i]; assert not V[a['bufferView']].get('byteStride'); return np.frombuffer(khoi[a['bufferView']], T[a['componentType']], a['count'] * K[a['type']], a.get('byteOffset', 0)).reshape(-1, K[a['type']])
    def ghi(i, x): a = A[i]; o = a.get('byteOffset', 0); b = x.astype('<f4').tobytes(); khoi[a['bufferView']][o:o + len(b)] = b
    cha = {c: i for i, x in enumerate(N) for c in x.get('children', [])}
    def tg(ten):
        i = next(i for i, x in enumerate(N) if x.get('name') == ten); p = np.zeros(3)
        while i is not None: p += N[i].get('translation', [0, 0, 0]); i = cha.get(i)
        return p
    # 1. tay áo: phần cách trục cánh tay hơn 5 cm được nén lại; nửa trên sát tay giữ nguyên
    ten = f.replace('\\', '/').split('/')[-1][:-4]; R1, R2 = COT['bao' if ten in BAO else 'thuong']; dem = 0
    for nd in N:
        if nd.get('name') != 'Body' or 'mesh' not in nd: continue
        jn = [N[i]['name'] for i in J['skins'][nd['skin']]['joints']]; pr = J['meshes'][nd['mesh']]['primitives']; at = pr[0]['attributes']
        ao = [lay(p['indices']).ravel() for p in pr if 'Tops' in J['materials'][p['material']]['name']]; P = lay(at['POSITION']).astype(float); NM = lay(at['NORMAL']).astype(float); W = lay(at['WEIGHTS_0']).astype(float); Q = lay(at['JOINTS_0']); dung = np.zeros(len(P), bool); dung[np.concatenate(ao)] = True
        doi = np.zeros(len(P), bool); P0 = P.copy()
        for b in 'LR':
            a0, a2 = tg(f'J_Bip_{b}_UpperArm'), tg(f'J_Bip_{b}_Hand'); tay = np.array([any(f'_{b}_{q}' in x for q in ('UpperArm', 'LowerArm', 'Hand', 'Thumb', 'Index', 'Middle', 'Ring', 'Little')) for x in jn]); w = (W * tay[Q]).sum(1) / np.maximum(W.sum(1), 1e-9)
            s = (np.abs(P0[:, 0]) - abs(a0[0])) / (abs(a2[0]) - abs(a0[0])); y, z = P0[:, 1] - a0[1], P0[:, 2] - a0[2]; r = np.hypot(y, z); m = dung & (w > 0.3) & (s > 0.2)
            if not m.any(): continue
            luoi = np.linspace(0.2, 1.2, 21); rm = np.array([r[m & (np.abs(s - g) < 0.08)].max() if (m & (np.abs(s - g) < 0.08)).any() else 0.05 for g in luoi]); rm = np.maximum.accumulate(rm)
            dich = np.interp(s, [0.2, 0.55, 1.0], [0.11, R1, R2]); k = np.clip((dich - 0.05) / np.maximum(np.interp(s, luoi, rm) - 0.05, 1e-3), 0, 1); moi = np.where(r > 0.05, 0.05 + (r - 0.05) * k, r)
            t = np.clip((s - 0.2) / 0.25, 0, 1) * np.clip((w - 0.3) / 0.4, 0, 1); f2 = np.where(m, 1 + (moi / np.maximum(r, 1e-6) - 1) * t, 1); P[:, 1] = np.where(m, a0[1] + y * f2, P[:, 1]); P[:, 2] = np.where(m, a0[2] + z * f2, P[:, 2]); doi |= m
        # pháp tuyến: tính lại cho đỉnh đã dời (hàn theo vị trí gốc + hướng cũ)
        nm = np.zeros_like(P)
        for I in ao:
            I = I.reshape(-1, 3); c = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
            for q in range(3): np.add.at(nm, I[:, q], c)
        _, g = np.unique(np.round(np.hstack([P0, NM]), 4), axis=0, return_inverse=True); g = g.ravel(); tong = np.zeros((g.max() + 1, 3)); np.add.at(tong, g, nm); nm = tong[g]; L = np.linalg.norm(nm, axis=1); ok = doi & (L > 1e-12)
        NM[ok] = nm[ok] / L[ok, None]; ghi(at['POSITION'], P); ghi(at['NORMAL'], NM); A[at['POSITION']]['min'] = P.astype('f4').min(0).tolist(); A[at['POSITION']]['max'] = P.astype('f4').max(0).tolist(); dem = int(doi.sum())
    # 2. texture
    for i, im in enumerate(J['images']):
        x = Image.open(io.BytesIO(bytes(khoi[im['bufferView']]))); M = 512 if im.get('name') == 'Thumbnail' else 1024
        if max(x.size) > M:
            sz = tuple(max(1, round(c * M / max(x.size))) for c in x.size)
            if x.mode not in ('RGB', 'RGBA', 'L'): x = x.convert('RGBA')
            x = Image.merge(x.mode, [c.resize(sz, Image.LANCZOS) for c in x.split()]) if len(x.mode) > 1 else x.resize(sz, Image.LANCZOS)  # từng kênh riêng: không mất màu viền ở chỗ trong suốt
        if x.mode == 'RGBA' and x.getextrema()[3][0] == 255: x = x.convert('RGB')
        o = io.BytesIO(); x.save(o, 'PNG', optimize=True); b = o.getvalue()
        if len(b) < len(khoi[im['bufferView']]): khoi[im['bufferView']] = bytearray(b); im['mimeType'] = 'image/png'
    # 3. biểu cảm → sparse (chỉ lưu đỉnh có dời, không mất gì)
    def them(b, **k): V.append(dict(buffer=0, byteLength=len(b), **k)); khoi.append(bytearray(b)); return len(V) - 1
    xong = set()
    for me in J['meshes']:
        for p in me['primitives']:
            for t in p.get('targets', []):
                for i in t.values():
                    if i in xong: continue
                    xong.add(i); x = lay(i); c = np.nonzero((x != 0).any(1))[0]; a = A[i]
                    if not len(c): c = np.array([0])
                    if len(c) * 14 + 200 < len(x) * 12: a.pop('bufferView'); a.pop('byteOffset', None); a['sparse'] = dict(count=len(c), indices=dict(bufferView=them(c.astype('<u2' if len(x) < 65536 else '<u4').tobytes()), componentType=5123 if len(x) < 65536 else 5125), values=dict(bufferView=them(x[c].astype('<f4').tobytes())))
    # 4. ghép lại: bỏ khối không dùng, khối trùng dùng chung
    ds = []
    for a in A:
        if 'bufferView' in a: ds.append(a)
        if 'sparse' in a: ds += [a['sparse']['indices'], a['sparse']['values']]
    ds += [im for im in J['images']]; ra = bytearray(); V2 = []; co = {}
    for x in ds:
        i = x['bufferView']; v = {k: q for k, q in V[i].items() if k not in ('byteOffset', 'byteLength')}; key = (hashlib.md5(khoi[i]).digest(), json.dumps(v, sort_keys=True))
        if key not in co: ra += b'\0' * (-len(ra) % 4); co[key] = len(V2); V2.append(dict(v, byteOffset=len(ra), byteLength=len(khoi[i]))); ra += khoi[i]
        x['bufferView'] = co[key]
    ra += b'\0' * (-len(ra) % 4); J['bufferViews'] = V2; J['buffers'] = [dict(byteLength=len(ra))]; J['asset'].setdefault('extras', {})['gon'] = 1
    j = json.dumps(J, ensure_ascii=False, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    open(f, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(j) + len(ra)) + struct.pack('<I', len(j)) + b'JSON' + j + struct.pack('<I', len(ra)) + b'BIN\0' + ra)
    print(f"{ten}: {len(d)/1e6:.1f} -> {(28+len(j)+len(ra))/1e6:.1f} MB, {dem} đỉnh tay áo")
if __name__ == '__main__':
    for f in sys.argv[1:]: gon(f)
