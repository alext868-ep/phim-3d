# Nâng khung xương + biểu cảm cho .vrm đã gọn (chạy SAU gon_vrm.py): xương xoay cẳng/cánh tay (VRMC_node_constraint), xương lắc tay áo, 11 biểu cảm riêng.
#   python3 nang_vrm.py nhan-vat/a.vrm …        (cần numpy; tệp đã nâng thì bỏ qua; --ra <thư mục> = ghi ra chỗ khác để thử)
import sys, json, struct, numpy as np
np.seterr(all='ignore')  # Mac: cảnh báo giả của phép nhân ma trận
T = {5126: 'f4', 5123: 'u2', 5125: 'u4', 5121: 'u1'}; K = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
muot = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
# biểu cảm riêng = tổ hợp các khối có sẵn của VRoid + 4 khối mới (Mac_*)
BC = {
    'nhiu-may': {'Mac_BRW_Nhiu': 1, 'Fcl_EYE_Angry': 0.25},
    'nghien-rang': {'Mac_BRW_Nhiu': 0.9, 'Fcl_EYE_Angry': 0.6, 'Fcl_MTH_I': 0.8, 'Fcl_MTH_Angry': 0.6},
    'cuoi-khay': {'Mac_MTH_Nhech': 1, 'Fcl_BRW_Angry': 0.35, 'Fcl_EYE_Close': 0.16},
    'lanh-lung': {'Fcl_EYE_Close': 0.24, 'Fcl_BRW_Angry': 0.22, 'Fcl_MTH_Small': 0.35, 'Fcl_MTH_Sorrow': 0.3},
    'dau-don': {'Mac_BRW_Nhiu': 0.7, 'Fcl_BRW_Sorrow': 0.6, 'Fcl_EYE_Close': 0.55, 'Fcl_MTH_I': 0.9, 'Fcl_MTH_Sorrow': 0.5},
    'tro-mat': {'Fcl_EYE_Surprised': 0.55, 'Fcl_EYE_Spread': 0.9, 'Fcl_BRW_Surprised': 0.9},
    'tho-doc': {'Fcl_BRW_Sorrow': 0.45, 'Fcl_EYE_Close': 0.28, 'Fcl_MTH_A': 0.42},
    'ha-mieng-rong': {'Mac_MTH_Het': 1, 'Mac_BRW_Nhiu': 0.6, 'Fcl_EYE_Angry': 0.4},
    'mim-cuoi-nhe': {'Fcl_MTH_Fun': 0.75, 'Fcl_EYE_Fun': 0.18, 'Fcl_BRW_Fun': 0.3},
    'nhin-xeo': {'Mac_EYE_Xeo': 1, 'Fcl_EYE_Close': 0.2},        # liếc sang TRÁI của nhân vật
    'nhin-xeo-phai': {'Mac_EYE_Xeo': -1, 'Fcl_EYE_Close': 0.2},  # liếc sang PHẢI (khối riêng bên dưới)
}
def nang(f, ra=None):
    d = open(f, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); B = d[28 + n:]; ten = f.replace('\\', '/').split('/')[-1]
    if J['asset'].get('extras', {}).get('nang'): return print(ten, 'đã nâng, bỏ qua')
    if not any(x.get('name') == 'J_Bip_L_Shoulder' for x in J['nodes']): return print(ten, 'khung xương lạ, bỏ qua')
    V = J['bufferViews']; A = J['accessors']; N = J['nodes']; khoi = [bytearray(B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]) for v in V]
    def lay(i):
        a = A[i]; k = K[a['type']]
        if 'bufferView' in a: assert not V[a['bufferView']].get('byteStride'); x = np.frombuffer(bytes(khoi[a['bufferView']]), T[a['componentType']], a['count'] * k, a.get('byteOffset', 0)).reshape(-1, k).copy()
        else: x = np.zeros((a['count'], k), T[a['componentType']])
        if 'sparse' in a:
            s = a['sparse']; ii = np.frombuffer(bytes(khoi[s['indices']['bufferView']]), T[s['indices']['componentType']], s['count'], s['indices'].get('byteOffset', 0)); x[ii] = np.frombuffer(bytes(khoi[s['values']['bufferView']]), T[a['componentType']], s['count'] * k, s['values'].get('byteOffset', 0)).reshape(-1, k)
        return x
    def them(b, **k): V.append(dict(buffer=0, byteLength=len(b), **k)); khoi.append(bytearray(b)); return len(V) - 1
    def acc(x, ct, ty, **k): A.append(dict(bufferView=them(x.tobytes(), **k), componentType=ct, count=len(x), type=ty)); return len(A) - 1
    def thua(x):
        c = np.nonzero((np.abs(x) > 1e-7).any(1))[0]; c = c if len(c) else np.array([0]); A.append(dict(componentType=5126, count=len(x), type='VEC3', min=x.min(0).tolist(), max=x.max(0).tolist(), sparse=dict(count=len(c), indices=dict(bufferView=them(c.astype('<u2').tobytes()), componentType=5123), values=dict(bufferView=them(x[c].astype('<f4').tobytes()))))); return len(A) - 1
    idx = {x.get('name'): i for i, x in enumerate(N)}; cha = {c: i for i, x in enumerate(N) for c in x.get('children', [])}
    def nut(ten, cha_i, t, r=None, ext=None):
        x = dict(name=ten, translation=[float(v) for v in t]); 
        if r: x['rotation'] = r
        if ext: x['extensions'] = ext
        N.append(x); i = len(N) - 1; N[cha_i].setdefault('children', []).append(i); cha[i] = cha_i; idx[ten] = i; return i
    roll = lambda src, w: {'VRMC_node_constraint': {'specVersion': '1.0', 'constraint': {'roll': {'source': src, 'rollAxis': 'X', 'weight': w}}}}
    S0 = J['skins'][0]; jn0 = [N[i]['name'] for i in S0['joints']]; ibm0 = lay(S0['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1).astype(float); IB = {a: m for a, m in zip(jn0, ibm0)}
    def dich(M, t): m = np.eye(4); m[:3, 3] = -np.array(t, float); return m @ M
    moi = {}; sb = J['extensions'].setdefault('VRMC_springBone', dict(specVersion='1.0', springs=[], colliders=[], colliderGroups=[])); TAY = {}
    for b, sg in (('L', 1), ('R', -1)):
        vai, tren, duoi, tay = (idx[f'J_Bip_{b}_{q}'] for q in ('Shoulder', 'UpperArm', 'LowerArm', 'Hand')); L1 = abs(N[duoi]['translation'][0]); L2 = abs(N[tay]['translation'][0])
        iu, il = IB[f'J_Bip_{b}_UpperArm'], IB[f'J_Bip_{b}_LowerArm']
        # cánh tay: đầu vai không xoáy (aim), giữa xoáy nửa (roll 0.5), sát khuỷu theo xương thật
        nut(f'J_Aim_{b}_UpperArm', vai, N[tren]['translation'], N[tren].get('rotation'), {'VRMC_node_constraint': {'specVersion': '1.0', 'constraint': {'aim': {'source': duoi, 'aimAxis': 'PositiveX' if sg > 0 else 'NegativeX', 'weight': 1}}}}); moi[f'J_Aim_{b}_UpperArm'] = iu
        t = [sg * L1 * 0.5, 0, 0]; nut(f'J_Roll_{b}_UpperArm', idx[f'J_Aim_{b}_UpperArm'], t, None, roll(tren, 0.5)); moi[f'J_Roll_{b}_UpperArm'] = dich(iu, t)
        # cẳng tay: giữa xoáy nửa theo bàn tay, sát cổ tay xoáy gần hết
        for q, s, w in (('LowerArm', 0.5, 0.5), ('Wrist', 0.92, 0.9)): t = [sg * L2 * s, 0, 0]; nut(f'J_Roll_{b}_{q}', duoi, t, None, roll(tay, w)); moi[f'J_Roll_{b}_{q}'] = dich(il, t)
        TAY[b] = (sg, L1, L2, iu, il, duoi)
    dem = dict(xoan=0, ao=0)
    for nd in [x for x in N if x.get('name', '').startswith('Body') and 'mesh' in x]:
        sk = J['skins'][nd['skin']]; ten_k = [N[i]['name'] for i in sk['joints']] + list(moi); vt = {a: i for i, a in enumerate(ten_k)}; pr = J['meshes'][nd['mesh']]['primitives']; at = pr[0]['attributes']
        assert all(p['attributes']['POSITION'] == at['POSITION'] for p in pr)
        P = np.c_[lay(at['POSITION']).astype(float), np.ones(A[at['POSITION']]['count'])]; jj = lay(at['JOINTS_0']).astype(int); ww = lay(at['WEIGHTS_0']).astype(float); W = np.zeros((len(P), len(ten_k))); np.add.at(W, (np.arange(len(P))[:, None], jj), ww)
        ao = np.zeros(len(P), bool)
        for p in pr:
            if 'Tops' in J['materials'][p['material']]['name'] or 'Onepiece' in J['materials'][p['material']]['name']: ao[lay(p['indices']).ravel()] = True
        for b, (sg, L1, L2, iu, il, duoi) in TAY.items():
            u = sg * (P @ iu.T)[:, 0] / L1; wu = W[:, vt[f'J_Bip_{b}_UpperArm']].copy(); k = np.clip(u, 0, 1)
            a = np.clip(1 - k * 2, 0, 1); c = np.clip(k * 2 - 1, 0, 1); m = 1 - a - c; W[:, vt[f'J_Aim_{b}_UpperArm']] = wu * a; W[:, vt[f'J_Roll_{b}_UpperArm']] = wu * m; W[:, vt[f'J_Bip_{b}_UpperArm']] = wu * c
            q = P @ il.T; s = sg * q[:, 0] / L2; wl = W[:, vt[f'J_Bip_{b}_LowerArm']].copy(); k = np.clip(s, 0, 1); h = np.where(ao, 0.5, 1.0)  # vải chỉ xoáy một nửa
            r1 = np.interp(k, [0.05, 0.5, 0.92], [0, 1, 0]) * h; r2 = np.interp(k, [0.5, 0.92], [0, 1]) * h; W[:, vt[f'J_Roll_{b}_LowerArm']] = wl * r1; W[:, vt[f'J_Roll_{b}_Wrist']] = wl * r2; W[:, vt[f'J_Bip_{b}_LowerArm']] = wl * (1 - r1 - r2); dem['xoan'] += int((wl > 0).sum())
            # tay áo: phần vải rủ dưới cẳng tay (T-pose: −Y) gắn vào chuỗi 2 đốt, gốc sát cẳng tay
            wt = wl + W[:, vt[f'J_Bip_{b}_Hand']]; r = np.hypot(q[:, 1], q[:, 2]); xa = np.maximum(0, -q[:, 1]); mv = ao & (wt > 0.3) & (s > 0.35); R = xa[mv & (s > 0.7)].max() if (mv & (s > 0.7)).any() else 0
            if '--do' in sys.argv: print(ten, b, 'R', round(R, 3), 'vai', int(ao.sum()), int(mv.sum()))
            if R < 0.046: continue  # tay áo bó: không có gì để lắc
            y0, y1, y2 = -0.025, -(0.025 + (R - 0.025) * 0.55), -(R + 0.015); tt = []
            for nm, par, t, ib in ((f'J_Sec_{b}_Sleeve1_01', duoi, [sg * L2 * 0.84, y0, 0], il), (f'J_Sec_{b}_Sleeve2_end_01', None, [0, y1 - y0, 0], None), (f'J_Sec_{b}_Sleeve2_end_01_end', None, [0, y2 - y1, 0], None)):
                i = nut(nm, par if par is not None else tt[-1], t); tt.append(i); g = ib if ib is not None else ibt; ibt = dich(g, t)
                if not nm.endswith('_end_01_end'): moi[nm] = ibt; W = np.c_[W, np.zeros(len(P))]; vt[nm] = W.shape[1] - 1; ten_k.append(nm)
            k = np.where(mv, muot(0.35, 0.8, s) * muot(0.022, min(0.075, R * 0.95), xa) * 0.9, 0); k2 = muot(-y1 * 0.8, -y2, xa) * 0.7; dem['ao'] += int((k > 0.05).sum())
            W *= (1 - k)[:, None]; W[:, vt[f'J_Sec_{b}_Sleeve1_01']] += k * (1 - k2); W[:, vt[f'J_Sec_{b}_Sleeve2_end_01']] += k * k2
            jt = lambda i: dict(node=i, hitRadius=0.012, stiffness=0.9, gravityPower=0.22, gravityDir=[0, -1, 0], dragForce=0.35)
            co = len(sb.setdefault('colliders', [])); sb['colliders'].append(dict(node=duoi, shape=dict(capsule=dict(offset=[sg * L2 * 0.3, 0, 0], tail=[sg * L2 * 0.95, 0, 0], radius=0.03)))); sb.setdefault('colliderGroups', []).append(dict(name=f'canh-tay-{b}', colliders=[co])); sb['springs'].append(dict(name=f'tay-ao-{b}', joints=[jt(i) for i in tt], colliderGroups=[len(sb['colliderGroups']) - 1]))
        o = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, o, 1); w /= np.maximum(w.sum(1, keepdims=True), 1e-9); o = np.where(w > 0, o, 0)
        ja = acc(o.astype('<u2'), 5123, 'VEC4', target=34962); wa = acc(w.astype('<f4'), 5126, 'VEC4', target=34962)
        for p in pr: p['attributes']['JOINTS_0'] = ja; p['attributes']['WEIGHTS_0'] = wa
        bm = lay(sk['inverseBindMatrices']).reshape(-1, 16); them_ = np.array([moi[a].T.ravel() for a in ten_k[len(bm):]], '<f4'); sk['joints'] = sk['joints'] + [idx[a] for a in ten_k[len(bm):]]; sk['inverseBindMatrices'] = acc(np.r_[bm, them_].astype('<f4'), 5126, 'MAT4')
    # ---- biểu cảm ----
    fi, fn = next((i, x) for i, x in enumerate(N) if x.get('name', '').startswith('Face') and 'mesh' in x); me = J['meshes'][fn['mesh']]; pr = me['primitives']; TN = (me.get('extras') or {}).get('targetNames') or pr[0]['extras']['targetNames']
    dP = {}; P = lay(pr[0]['attributes']['POSITION']).astype(float); cua = lambda s: np.unique(np.concatenate([lay(p['indices']).ravel() for p in pr if s in J['materials'][p['material']]['name']] or [np.array([], int)])).astype(int)
    ng = lambda t: lay(pr[0]['targets'][TN.index(t)]['POSITION']).astype(float)
    may, trong, loe = cua('FaceBrow'), cua('EyeIris'), cua('EyeHighlight'); X = P[:, 0]
    # nhíu: mày giận + kéo đầu mày vào giữa và xuống
    x = ng('Fcl_BRW_Angry') * 0.9; g = 1 - muot(0.012, 0.045, np.abs(X[may])); x[may, 0] -= np.sign(X[may]) * 0.0045 * g; x[may, 1] -= 0.0025 * g; dP['Mac_BRW_Nhiu'] = x
    # cười khẩy: nhếch một bên mép
    x = ng('Fcl_MTH_Fun') * 0.7 + ng('Fcl_MTH_Angry') * 0.45; k = muot(-0.012, 0.016, X)[:, None]; x = x * (0.25 + 0.75 * k); v = np.abs(ng('Fcl_MTH_Fun')).sum(1); x[:, 1] += 0.0035 * k[:, 0] * muot(0, 0.002, v) * muot(0.004, 0.018, X); dP['Mac_MTH_Nhech'] = x
    # hét: há hết cỡ + cằm hạ
    mth = ng('Fcl_MTH_A'); da = cua('Face_00_SKIN'); cy = P[da, 1].min(); mieng = P[np.nonzero(np.abs(mth).sum(1) > 1e-3)[0]]; my = np.median(mieng[:, 1]); x = mth * 1.25 + ng('Fcl_MTH_O') * 0.25; cam = np.zeros(len(P)); cam[da] = (1 - muot(cy + 0.004, my - 0.004, P[da, 1])) * muot(0.0, 0.03, P[da, 2]); x[:, 1] -= 0.007 * cam; dP['Mac_MTH_Het'] = x
    # liếc: tròng + đốm sáng trượt ngang
    for t, h in (('Mac_EYE_Xeo', 1), ('Mac_EYE_Xeo_P', -1)):
        x = np.zeros_like(P); m = np.r_[trong, loe]; x[m, 0] = 0.0068 * h; x[m, 2] = -0.0022 * np.sign(X[m]) * h; dP[t] = x
    so = {}
    for t, x in dP.items():
        i = thua(x); so[t] = len(TN)
        z = thua(np.zeros_like(x)) if 'NORMAL' in pr[0]['targets'][0] else None
        for p in pr: p['targets'].append({'POSITION': i, **({'NORMAL': z} if z is not None else {})})
        TN.append(t)
    for p in pr:
        if 'targetNames' in (p.get('extras') or {}): p['extras']['targetNames'] = list(TN)
    if 'targetNames' in (me.get('extras') or {}): me['extras']['targetNames'] = list(TN)
    if 'weights' in me: me['weights'] += [0] * len(dP)
    cu = J['extensions']['VRMC_vrm']['expressions'].setdefault('custom', {})
    for t, b in BC.items(): cu[t] = dict(isBinary=False, overrideBlink='none', overrideLookAt='none', overrideMouth='none', morphTargetBinds=[dict(node=fi, index=TN.index(k + '_P' if k == 'Mac_EYE_Xeo' and w < 0 else k), weight=abs(w)) for k, w in b.items()])
    J['extensionsUsed'] = sorted(set(J.get('extensionsUsed', [])) | {'VRMC_node_constraint', 'VRMC_springBone'})
    # ---- ghép lại, bỏ khối không dùng ----
    dung = set()
    for m in J['meshes']:
        for p in m['primitives']: dung |= {p['indices'], *p['attributes'].values(), *(i for t in p.get('targets', []) for i in t.values())}
    dung |= {s['inverseBindMatrices'] for s in J['skins']}; doi = {i: k for k, i in enumerate(sorted(dung))}
    for a in {id(p): p for m in J['meshes'] for p in m['primitives']}.values(): a['indices'] = doi[a['indices']]; a['attributes'] = {k: doi[i] for k, i in a['attributes'].items()}; a['targets'] = [{k: doi[i] for k, i in t.items()} for t in a.get('targets', [])] or a.pop('targets', None) or []
    for m in J['meshes']:
        for p in m['primitives']:
            if not p.get('targets'): p.pop('targets', None)
    for s in J['skins']: s['inverseBindMatrices'] = doi[s['inverseBindMatrices']]
    J['accessors'] = [A[i] for i in sorted(dung)]; ds = [x for a in J['accessors'] for x in ([a] if 'bufferView' in a else []) + ([a['sparse']['indices'], a['sparse']['values']] if 'sparse' in a else [])] + J['images']; rb = bytearray(); V2 = []; co = {}
    for x in ds:
        i = x['bufferView']
        if i not in co: rb += b'\0' * (-len(rb) % 4); co[i] = len(V2); V2.append({**{k: q for k, q in V[i].items() if k != 'byteOffset'}, 'byteOffset': len(rb), 'byteLength': len(khoi[i])}); rb += khoi[i]
        x['bufferView'] = co[i]
    rb += b'\0' * (-len(rb) % 4); J['bufferViews'] = V2; J['buffers'] = [dict(byteLength=len(rb))]; J['asset'].setdefault('extras', {})['nang'] = 1
    j = json.dumps(J, ensure_ascii=False, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); g = f if not ra else f'{ra}/{ten}'
    open(g, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(j) + len(rb)) + struct.pack('<I', len(j)) + b'JSON' + j + struct.pack('<I', len(rb)) + b'BIN\0' + rb); print(f"{ten}: {len(d)/1e6:.1f} -> {(28+len(j)+len(rb))/1e6:.1f} MB, {dem}")
if __name__ == '__main__':
    a = sys.argv[1:]; ra = None
    if '--ra' in a: i = a.index('--ra'); ra = a[i + 1]; del a[i:i + 2]
    for f in a:
        if f != '--do': nang(f, ra)
