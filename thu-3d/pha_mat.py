# Pha mặt mới cho .vrm (không cần VRoid): mọi mẫu Mac dùng chung lưới mặt 3.989 đỉnh → trộn hình mặt + biểu cảm của nhiều mẫu, chỉnh hàm/má, phóng tỉ lệ người.
#   pha(tep, {'<mã mẫu>': tỉ lệ, …}, ham=0, ma=0, ti_le=1)   toc<1 tóc râu đậm lại; ham>0 hàm vuông ra, <0 mặt dài gầy; ma>0 má phính, <0 má hóp. Phần còn lại (1−tổng) giữ mặt sẵn có.
import json, struct, os, numpy as np
np.seterr(all='ignore'); T = {5126: 'f4', 5123: 'u2', 5125: 'u4', 5121: 'u1'}; K = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
muot = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
class Vrm:
    def __init__(s, f):
        d = open(f, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; s.J = json.loads(d[20:20 + n]); B = d[28 + n:]; s.V = s.J['bufferViews']; s.A = s.J['accessors']; s.N = s.J['nodes']; s.khoi = [bytearray(B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]) for v in s.V]
        s.cha = {c: i for i, x in enumerate(s.N) for c in x.get('children', [])}; s.mat = next(m for m in s.J['meshes'] if m['name'].startswith('Face'))['primitives']
        i = next(k for k, x in enumerate(s.N) if x.get('name') == 'J_Bip_C_Head'); s.dau = np.zeros(3)
        while i is not None: s.dau += s.N[i].get('translation', [0, 0, 0]); i = s.cha.get(i)
    def lay(s, i):
        a = s.A[i]; k = K[a['type']]; t = T[a['componentType']]; x = np.zeros((a['count'], k), t)
        if 'bufferView' in a: x = np.frombuffer(bytes(s.khoi[a['bufferView']]), t, a['count'] * k, a.get('byteOffset', 0)).reshape(-1, k).copy()
        if 'sparse' in a: q = a['sparse']; x[np.frombuffer(bytes(s.khoi[q['indices']['bufferView']]), T[q['indices']['componentType']], q['count'])] = np.frombuffer(bytes(s.khoi[q['values']['bufferView']]), t, q['count'] * k).reshape(-1, k)
        return x
    def them(s, b): s.V.append(dict(buffer=0, byteLength=len(b))); s.khoi.append(bytearray(b)); return len(s.V) - 1
    def dat(s, i, x):
        a = s.A[i]; x = x.astype('<f4')
        if 'sparse' in a or 'bufferView' not in a:
            c = np.nonzero((np.abs(x) > 1e-7).any(1))[0]; c = c if len(c) else np.array([0]); a.pop('bufferView', None); a.pop('byteOffset', None); a['sparse'] = dict(count=len(c), indices=dict(bufferView=s.them(c.astype('<u2').tobytes()), componentType=5123), values=dict(bufferView=s.them(x[c].tobytes())))
        else: o = a.get('byteOffset', 0); b = x.tobytes(); s.khoi[a['bufferView']][o:o + len(b)] = b
        if 'min' in a and x.shape[1] == 3: a['min'] = x.min(0).tolist(); a['max'] = x.max(0).tolist()
    def ghi(s, f):
        ds = [y for a in s.A for y in ([a] if 'bufferView' in a else []) + ([a['sparse']['indices'], a['sparse']['values']] if 'sparse' in a else [])] + s.J['images']; rb = bytearray(); V2 = []; co = {}
        for x in ds:
            i = x['bufferView']
            if i not in co: rb += b'\0' * (-len(rb) % 4); co[i] = len(V2); V2.append({**{k: q for k, q in s.V[i].items() if k != 'byteOffset'}, 'byteOffset': len(rb), 'byteLength': len(s.khoi[i])}); rb += s.khoi[i]
            x['bufferView'] = co[i]
        rb += b'\0' * (-len(rb) % 4); s.J['bufferViews'] = V2; s.J['buffers'] = [dict(byteLength=len(rb))]; j = json.dumps(s.J, ensure_ascii=False, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
        open(f, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(j) + len(rb)) + struct.pack('<I', len(j)) + b'JSON' + j + struct.pack('<I', len(rb)) + b'BIN\0' + rb)
def pha(f, tron, ham=0, ma=0, ti_le=1, toc=1, kho='nhan-vat'):
    g = Vrm(f); p0 = g.mat[0]; iP, iN = p0['attributes']['POSITION'], p0['attributes']['NORMAL']; P0 = g.lay(iP).astype(float); N0 = g.lay(iN).astype(float); P, Nn = P0.copy(), N0.copy()
    # giữ nguyên đường nối cổ: đỉnh mặt trùng đỉnh thân đứng yên, xa dần 2,5 cm mới đổi hết
    body = next(m for m in g.J['meshes'] if m['name'].startswith('Body'))['primitives'][0]['attributes']['POSITION']; Q = g.lay(body).astype(float); Q = Q[Q[:, 1] > P0[:, 1].min() - 0.01]; D = np.concatenate([np.sqrt(((c[:, None] - Q[None]) ** 2).sum(-1)).min(1) for c in np.array_split(P0, 16)])
    noi = P0[D < 2e-4]; w = np.ones(len(P0)) if not len(noi) else muot(0, 0.025, np.concatenate([np.sqrt(((c[:, None] - noi[None]) ** 2).sum(-1)).min(1) for c in np.array_split(P0, 16)])); w = w[:, None]
    nt = len(p0['targets']); M0 = [{k: g.lay(i).astype(float) for k, i in t.items()} for t in p0['targets']]; M = [{k: x.copy() for k, x in t.items()} for t in M0]
    for m, k in tron.items():
        h = Vrm(f'{kho}/{m}.vrm'); q = h.mat[0]; assert h.A[q['attributes']['POSITION']]['count'] == len(P0), m
        P += k * w * (h.lay(q['attributes']['POSITION']) - h.dau + g.dau - P0); Nn += k * w * (h.lay(q['attributes']['NORMAL']) - N0)
        for a, a0, t in zip(M, M0, q['targets']):
            for c in a: a[c] += k * w * (h.lay(t[c]) - a0[c])
    R = P - g.dau; y = R[:, 1]; duoi = (1 - muot(0.0, 0.075, y))[:, None] * w; gz = muot(-0.02, 0.03, R[:, 2])[:, None]
    if ham: P[:, :1] += (P[:, :1]) * 0.16 * ham * duoi * gz; P[:, 1:2] -= 0.006 * max(-ham, 0) * duoi * gz
    if ma: b = np.exp(-((y - 0.035) / 0.03) ** 2)[:, None] * w * gz; P[:, :1] += P[:, :1] * 0.22 * ma * b; P[:, 2:] += 0.003 * ma * b
    Nn /= np.maximum(np.linalg.norm(Nn, axis=1, keepdims=True), 1e-9); g.dat(iP, P); g.dat(iN, Nn); xong = set()
    for a, t in zip(M, p0['targets']):
        for c, i in t.items():
            if i not in xong: xong.add(i); g.dat(i, a[c])
    if toc != 1:  # làm đậm tóc râu bạc
        for m in g.J['materials']:
            if 'HAIR' in m['name'].upper():
                m['pbrMetallicRoughness']['baseColorFactor'] = [v * toc for v in m['pbrMetallicRoughness'].get('baseColorFactor', [1, 1, 1, 1])[:3]] + [1]; q = m.get('extensions', {}).get('VRMC_materials_mtoon', {}); q['shadeColorFactor'] = [v * toc for v in q.get('shadeColorFactor', [1, 1, 1])]
    if ti_le != 1:
        da = set()
        for m in g.J['meshes']:
            for p in m['primitives']:
                for i in [p['attributes']['POSITION']] + [t['POSITION'] for t in p.get('targets', [])]:
                    if i not in da: da.add(i); g.dat(i, g.lay(i) * ti_le)
        for x in g.N:
            if 'translation' in x: x['translation'] = [v * ti_le for v in x['translation']]
        for i in {(g.A[k['inverseBindMatrices']]['bufferView'], g.A[k['inverseBindMatrices']].get('byteOffset', 0)): k['inverseBindMatrices'] for k in g.J['skins']}.values(): x = g.lay(i).copy(); x[:, 12:15] *= ti_le; g.khoi[g.A[i]['bufferView']][g.A[i].get('byteOffset', 0):g.A[i].get('byteOffset', 0) + x.nbytes] = x.astype('<f4').tobytes()
        sb = g.J['extensions'].get('VRMC_springBone', {})
        for c in sb.get('colliders', []):
            for s in c['shape'].values():
                for k in s: s[k] = [v * ti_le for v in s[k]] if isinstance(s[k], list) else s[k] * ti_le
        for s in sb.get('springs', []):
            for j in s['joints']: j['hitRadius'] = j.get('hitRadius', 0) * ti_le
    g.ghi(f); print('pha mặt', os.path.basename(f), round(float(np.abs(P - P0).max()) * 1000, 1), 'mm')
