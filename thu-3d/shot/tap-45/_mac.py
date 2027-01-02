# Tập 45 — Mac dàn cảnh lại 02/01/2027 (_viet.py gọi sau cùng). Trục: VL trái, quái nhân phải, máy bên +z.
import math
def mac(S):
    s = {x['ma']: x for x in S}
    def dung(vi, h, **k): return dict(hd='dung', vi=vi, huong=h, tay='buong', **k)
    def di(a, b, t0, t1, **k): return dict(hd='di', tu=a, den=b, t0=t0, t1=t1, **k)
    def tt(vi, h, t0=None, cao=None, **p):
        d = dict(hd='tu-the', vi=vi, huong=h, p=p); d.update({'t0': t0} if t0 is not None else {}); d.update({'cao': cao} if cao is not None else {}); return d
    def canh(v, n, fov=48, v2=None, n2=None):
        d = dict(vi=v, nhin=n, fov=fov)
        if v2: d['den'] = dict(vi=v2, nhin=n2 or n, fov=fov)
        return d
    def cat(ma, *L): s[ma]['may'] = [dict(d, t=t) for t, d in L]; s[ma]['cuu_khung'] = False
    def hu(ma, *L): s[ma]['hu'] = list(L)
    def loc(ma, v): s[ma]['hk'] = dict(s[ma].get('hk') or {}, loc=v)
    def nv(ma, **k): s[ma]['nv'] = k
    def loe(vi, tu, mau='lam2', co=0.3): return dict(loai='loe-diem', vi=vi, tu=tu, mau=mau, co=co)
    def bui(vi, tu, co=0.7): return dict(loai='bui-no', vi=vi, tu=tu, co=co)
    def M(n, goc, xa=1.05, fov=31, lech=-0.06, cao=0): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def NG(n, goc, xa=2.3, fov=42, cao=0.1, lech=-0.12): return dict(vi=dict(nv=n, bo='nguc', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='nguc', lech=[0, lech, 0]), fov=fov)
    CHAU = ['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]
    BUA = lambda a=0: [['bua-vang', 'upperChest', dict(pos=[(i - 4) * 0.045, 0.05 - abs(i - 4) * 0.02, 0.13])] for i in range(a, 9)]
    VL = lambda *h, **k: dict(dict(ma='vuong-lam-27t-truc-co', hd=list(h), cam=[CHAU], khong_chop=False, bieucam_co={}), **k)
    QN = lambda *h, n=1, **k: dict(dict(ma='lam-phu-quai-nhan', hd=list(h), cam=BUA(n), bieucam_co=dict(angry=0.25)), **k)
    for x in S:
        h = x.setdefault('hk', {}); x.setdefault('hu', []); h.pop('va', None); h.pop('rung', None); x['cham'] = None; h.pop('loc', None) if x['ma'] not in ('s01', 's02') else None
        g = x.get('gio')
        if x['boicanh'] == 'phe-tich': loc(x['ma'], {'sang-suong': 'brightness(1.04) saturate(1.12) contrast(1.06)', 'sang': 'brightness(1.0) saturate(1.1) contrast(1.05)', 'chieu': 'brightness(1.0) saturate(0.92)'}[g])
        if x['boicanh'] == 'trung-tam': loc(x['ma'], {'chang-vang': 'brightness(1.1) saturate(0.95)', 'dem': 'brightness(1.3) saturate(0.95)', 'sang-suong': 'brightness(1.0) saturate(1.1) contrast(1.05)'}[g])
    RUNG = lambda ma, t, d=0.3: s[ma]['hk'].update(rung=[[t, d]])
    V0, Q0 = [-1.6, 0], [1.6, 0]; QD = [0.6, 0]; V1 = [-4.6, 0]
    BUONG = dict(handR=[-0.24, 0.84, 0.05], handL=[0.24, 0.84, 0.05], fingR='relax', fingL='relax')
    DAM = dict(handR=[-0.1, 1.26, 0.56], fingR='fist', handL=[0.2, 1.02, 0.14], fingL='fist', spine=[0.16, 0, 0])
    THU = dict(handR=[-0.24, 1.0, 0.1], fingR='fist', handL=[0.2, 0.98, 0.24], fingL='fist', spine=[0.08, 0, 0])
    NAMT = dict(handR=[-0.26, 0.86, 0.06], handL=[0.26, 0.86, 0.06], fingR='fist', fingL='fist')
    LUA = lambda n, tam, mau, tu, den=None: [dict(loai='hao-quang', nv=n, tu=tu, mau=mau, den=den or tu + 2), dict(loai='hat-linh', tam=tam, r=0.6, cao=1.5, n=46, mau='lam2' if mau == 'lam' else mau, tu=tu)]
    # ---------- A, B: tập trước + đấu tay ----------
    s['s01']['nv'] = dict(vl=VL(dung([-14, 0], 90, cao=-6)), qn=QN(dict(hd='dung', vi=[60, 60], huong=0), dict(hd='di', tu=[-4, 1.2], den=[-11.5, 0.4], t0=5.2, t1=8.3, cao=-6), n=0, bieucam_co=dict(angry=0.7)))
    cat('s01', (0, canh([-12.0, -4.7, 1.9], [-13.7, -5.0, 0.2], 44, [-12.2, -4.7, 1.7])), (3.0, M('vl', -28, 1.15, 33)), (5.2, canh([-12.9, -5.2, 1.6], [-7.5, -4.9, 0.6], 50, [-13.2, -5.2, 1.7])))
    nv('s03', vl=VL(dung([-5, 0], 90), bieucam=[[0.5, {'cuoi-khay': 0.9}]])); cat('s03', (0, M('vl', -26, 1.05)), (2.3, canh([-7.1, 1.75, 1.0], [1.5, 1.1, -0.3], 44, [-6.9, 1.75, 0.9]))); s['s03']['nv']['qn'] = QN(dung([3.2, 0], -90), n=0)
    nv('s04', vl=VL(di([-7, 0], V0, 0, 1.5), tt(V0, 90, 1.5, **THU)), qn=QN(di([7, 0], Q0, 0, 1.6), tt(Q0, -90, 1.6, **THU), n=0, bieucam_co=dict(angry=0.6)))
    hu('s04', bui([-6, 0.1, 0], 0.1, 0.7), bui([-1.2, 0.05, 0], 1.45, 0.5), bui([1.2, 0.05, 0], 1.55, 0.5)); cat('s04', (0, NG('vl', 150, 2.4, 50, 0.25)), (1.5, canh([-0.6, 0.55, 4.6], [0, 1.0, 0], 46, [-0.2, 0.6, 4.3])))
    nv('s05', vl=VL(dung(V0, 90)), qn=QN(dung(Q0, -90), n=0, bieucam=[[0.3, {'angry': 0.35, 'cuoi-khay': 0.8}]])); cat('s05', (0, M('qn', 26, 1.1)), (2.2, canh([-2.7, 1.72, 0.95], [1.5, 1.3, -0.1], 38, [-2.6, 1.7, 0.9])))
    nv('s06', qn=QN(tt(Q0, -90, handR=[-0.06, 1.14, 0.24], fingR='chi', handL=[0.24, 0.84, 0.05]), tt(Q0, -90, 0.7, handR=[-0.42, 1.0, 0.36], fingR='chi', handL=[0.24, 0.84, 0.05]), tt(Q0, -90, 2.2, handR=[-0.42, 1.02, 0.1], handL=[0.42, 1.02, 0.1], fingR='fist', fingL='fist', spine=[-0.08, 0, 0]), n=1, bieucam=[[0.5, {'nghien-rang': 0.7, 'angry': 0.4}], [2.2, {'nghien-rang': 0, 'angry': 0.8, 'aa': 0.5}]]))
    hu('s06', dict(loai='vat-bay', ten='bua-vang', duong=[[0.0, 1.47, 1.2, 0.05], [0.7, 1.25, 1.05, 0.4], [1.6, 1.0, 0.03, 0.8]], co=1.0), dict(loai='phun-khi', tu_vi=[1.0, 0.1, 0.8], den_vi=[1.55, 1.15, 0.1], tu=0.9, den=2.4, mau=[0.35, 0.9, 0.5], day=0.05, xoan=2), *LUA('qn', [1.6, 1.1, 0], 'luc', 1.6, 4)); cat('s06', (0, NG('qn', 24, 1.5, 40, 0.08, -0.02)), (2.2, NG('qn', 20, 2.1, 46, -0.55, 0.02)))
    nv('s07', qn=QN(tt(Q0, -90, **NAMT), bieucam_co=dict(angry=0.5))); hu('s07', *LUA('qn', [1.6, 1.1, 0], 'luc', -1, 1)); cat('s07', (0, M('qn', 24, 1.0)))
    nv('s08', vl=VL(tt(V0, 90, **BUONG), bieucam=[[0, {'nhiu-may': 0.6}], [10.5, {'nhiu-may': 0.2, 'mim-cuoi-nhe': 0.6}]]), qn=QN(tt(Q0, -90, **BUONG))); hu('s08')
    cat('s08', (0, M('vl', -26, 1.05)), (3.4, NG('qn', 18, 1.35, 36, 0.12, 0.08)), (6.8, M('vl', -48, 1.15, 32)), (10.4, canh([-2.75, 1.7, 0.95], [1.5, 1.25, -0.1], 42, [-2.6, 1.68, 0.9])))
    nv('s09', vl=VL(tt(V0, 90, handR=[-0.34, 1.12, 0.2], handL=[0.34, 1.12, 0.2], fingR='palm', fingL='palm'), tt(V0, 90, 1.3, handR=[-0.24, 0.98, 0.16], handL=[0.24, 0.98, 0.16], fingR='fist', fingL='fist'), bieucam=[[1.2, {'lanh-lung': 0.8, 'angry': 0.35}]]))
    hu('s09', *LUA('vl', [-1.6, 1.1, 0], 'lam', 0.6, 4.6), dict(loai='tay-bang', nv='vl', tay='right', tu=2.3, lan=1.2)); cat('s09', (0, NG('vl', -22, 2.3, 44, -0.5, 0.0)), (2.1, NG('vl', -34, 1.45, 40, 0.0, -0.1)))
    nv('s10', qn=QN(tt(Q0, -90, **NAMT), bieucam=[[0.3, dict(surprised=0.55)], [0.9, dict(surprised=0, angry=0.8)]])); hu('s10'); cat('s10', (0, M('qn', 20, 0.95, 30, -0.04, -0.12)))
    nv('s11', vl=VL(tt(V0, 90, **THU), bieucam_co={'lanh-lung': 0.7}), qn=QN(tt(Q0, -90, handR=[-0.26, 1.06, -0.06], fingR='fist', handL=[0.14, 1.16, 0.34], fingL='palm', spine=[0, -0.25, 0]), di(Q0, [1.0, 0], 1.3, 1.9), tt([1.0, 0], -90, 1.9, **DAM), bieucam_co=dict(angry=0.9)))
    hu('s11', dict(loai='gan-xanh', nv='qn', tu=0.3, mau=[0.75, 0.9, 1.0]), *LUA('qn', [1.6, 1.1, 0], 'lam', 0.4, 2), loe([0.35, 1.3, 0.1], 2.0, 'trang', 0.5)); cat('s11', (0, NG('qn', 30, 1.55, 42, -0.25, 0.02)), (1.4, canh([-0.9, 0.7, 1.5], [1.1, 1.2, 0], 48, [-1.1, 0.7, 1.6])))
    G = [-0.3, 1.3, 0]
    NAM = dict(loai='ban-tay-khi', nv='vl', dich='qn', tu=0.3, lon=1.35, nam=True, giu=True)
    nv('s12', vl=VL(tt(V0, 90, **THU), tt(V0, 90, 0.35, **DAM), bieucam_co={'lanh-lung': 0.6, 'angry': 0.5}), qn=QN(tt([1.0, 0], -90, **DAM), bieucam_co=dict(angry=1, aa=0.4)))
    hu('s12', dict(NAM, tan=2.2), loe([0.25, 1.3, 0.05], 0.85, 'trang', 1.3), loe([0.25, 1.3, 0.05], 1.0, 'lam2', 1.0), bui([0.2, 0.05, 0], 0.9, 0.5), dict(loai='quang-do', vi=[0.25, 1.2, 0], r=0.1, tu=90, den=91)); s['s12']['hu'].pop(); RUNG('s12', 0.9, 0.5)
    cat('s12', (0, canh([-2.9, 1.75, 1.3], [0.9, 1.15, -0.1], 50, [-2.7, 1.7, 1.2])), (1.3, canh([-0.2, 0.45, 4.0], [-0.2, 1.15, 0], 48, [0.1, 0.5, 3.7])), (2.8, M('qn', 28, 1.15, 33)))
    nv('s13', vl=VL(tt(V0, 90, handR=[-0.2, 1.0, 0.3], handL=[0.2, 1.04, 0.28], fingR='palm', fingL='palm', spine=[0.1, 0, 0]), bieucam_co={'nhin-xeo': 0.4, 'nhiu-may': 0.6}), qn=QN(tt(QD, -90, footR=[-0.16, 0.5, 0.16], spine=[0.02, 0, 0.16], handR=[-0.34, 1.34, 0.28], fingR='palm', handL=[0.42, 1.02, 0.06], fingL='palm'), bieucam_co=dict(angry=0.35)))
    hu('s13', dict(loai='xoay-gio', tam=[-0.5, 0, 0], r=2.3, cao=4.8, tu=1.3)); cat('s13', (0, canh([-0.9, 0.5, 2.9], [0.6, 0.95, 0], 46, [-0.7, 0.5, 2.7])), (1.9, canh([2.4, 2.6, 7.6], [-0.5, 1.5, 0], 50, [0.8, 2.4, 7.9])), (3.9, canh([-7.2, 0.8, 4.6], [-0.3, 1.5, 0], 46, [-6.9, 0.8, 4.3])))
    nv('s14', vl=VL(dict(hd='bi-day', vi=V0, huong=90, den=V1, bay=0.5), tt(V1, 90, 0.8, **NAMT), bieucam=[[0, {'nghien-rang': 0.8}], [1.6, {'nghien-rang': 0, 'lanh-lung': 0.7, 'nhiu-may': 0.5}]])); hu('s14', bui([-3.2, 0.05, 0], 0.4, 0.7)); cat('s14', (0, canh([-3.4, 0.6, 4.0], [-3.2, 1.0, 0], 50)), (1.25, M('vl', -26, 1.1)))
    TB = lambda tu=-9, lan=0.01, **k: dict(loai='tay-bang', nv='qn', tay='right', tu=tu, lan=lan, **k); GT = dict(handR=[-0.12, 1.04, 0.38], fingR='palm', handL=[0.22, 0.86, 0.05], fingL='relax', head=[0.25, 0, 0])
    nv('s15', qn=QN(tt(QD, -90, **GT), bieucam_co=dict(surprised=0.5, sad=0.35), khong_chop=True)); hu('s15', dict(loai='gan-xanh', nv='qn', tu=0, mau=[0.8, 0.92, 1.0]), TB(0.3, 2.6), loe([0.3, 1.25, 0.15], 2.9, 'trang', 0.35), loe([0.35, 1.05, 0.18], 3.6, 'trang', 0.3)); cat('s15', (0, NG('qn', 30, 1.5, 40, 0.1, -0.05)), (2.9, NG('qn', 48, 1.25, 38, 0.15, 0.0)))
    nv('s16', qn=QN(tt(QD, -90, **GT), bieucam_co=dict(surprised=0.75, sad=0.3))); hu('s16', TB()); cat('s16', (0, dict(vi=dict(nv='qn', bo='tayP', goc=50, xa=0.75, cao=0.2), nhin=dict(nv='qn', bo='tayP'), fov=40)), (2.1, M('qn', 26, 1.15, 34)))
    nv('s17', vl=VL(dung(V1, 90)), qn=QN(tt(QD, -90, **dict(GT, head=[0, 0, 0])), bieucam=[[0, dict(surprised=0.5, sad=0.4)], [1.5, dict(surprised=0.2, angry=0.4)]])); hu('s17', TB()); cat('s17', (0, M('qn', 24, 1.0)))
    nv('s18', vl=VL(dung(V1, 90), tt(V1, 90, 0.7, head=[0, 0.3, 0], **BUONG), tt(V1, 90, 1.15, head=[0, -0.3, 0], **BUONG), dung(V1, 90, t0=1.7), bieucam_co={'nhiu-may': 0.35})); cat('s18', (0, M('vl', -25, 1.1)))
    nv('s19', qn=QN(tt(QD, -90, handR=[-0.14, 1.0, 0.34], fingR='palm', handL=[0.05, 1.14, 0.24], fingL='chi'), tt(QD, -90, 0.6, handR=[-0.14, 1.0, 0.34], fingR='palm', handL=[0.4, 1.0, 0.34], fingL='chi'), tt(QD, -90, 2.5, handR=[-0.16, 1.06, 0.36], fingR='fist', handL=[0.24, 0.86, 0.05], fingL='relax'), n=2, bieucam=[[0, {'nghien-rang': 0.6}], [2.6, {'nghien-rang': 0, 'angry': 0.5}]]))
    hu('s19', TB(tan=2.0), dict(loai='vat-bay', ten='bua-vang', duong=[[0, 0.42, 1.2, -0.02], [0.6, 0.25, 1.05, -0.38], [1.6, 0.0, 0.03, -0.6]], co=1.0), *LUA('qn', [0.6, 1.1, 0], 'luc', 0.9, 2.2), *LUA('qn', [0.6, 1.1, 0], 'trang', 2.0, 3.4)); cat('s19', (0, NG('qn', 30, 1.5, 40, 0.1, -0.02)), (2.4, NG('qn', 38, 1.6, 42, -0.1, 0.0)))
    nv('s20', vl=VL(dung(V1, 90)), qn=QN(dung(QD, -90), dung(QD, 90, t0=2.5, tu_huong=-90, xoay=0.5), di(QD, [7, 0.8], 3.0, 5.4), n=2, bieucam=[[0.1, dict(angry=0.9)]])); hu('s20'); cat('s20', (0, M('qn', 24, 1.05)), (2.4, canh([-5.7, 1.65, 1.15], [1.5, 1.1, 0.1], 46, [-5.6, 1.65, 1.1])))
    # ---------- C: đặt tên ----------
    N = lambda p=None, mo=False, **k: dict(dict(hd='toa-thien', vi=V1, huong=90, mo_mat=mo, p=p), **k)
    hu('s21'); nv('s21', vl=VL(dung(V1, 90), N(t0=0.9))); cat('s21', (0, canh([-2.2, 1.0, 3.0], [-4.5, 0.75, 0], 44, [-2.5, 0.95, 2.6])))
    W = lambda x=-2.4, y=0.95, z=2.0, fov=38, ny=0.75: canh([x, y, z], [-4.5, ny, 0], fov, [x * 1.06, y, z * 0.9])
    XA_ = canh([-8.6, 1.9, 4.6], [-3.4, 0.9, 0], 46, [-8.2, 1.8, 4.3])
    nv('s22', vl=VL(N())); cat('s22', (0, M('vl', -26, 1.05)), (3.6, XA_), (6.9, M('vl', -50, 1.15, 32)))
    nv('s23', vl=VL(N(None, True), N(dict(handR=[-0.06, 0.78, 0.36], fingR='palm', head=[0.2, 0, 0]), True, t0=2.6), bieucam=[[0, {}], [6, {'mim-cuoi-nhe': 0.5}], [12, {'mim-cuoi-nhe': 0, 'nhiu-may': 0.35}]])); hu('s23', dict(loai='tay-bang', nv='vl', tay='right', tu=3.2, lan=1.2))
    cat('s23', (0, M('vl', -26, 1.1)), (3.2, canh([-3.62, 1.05, 0.72], [-4.3, 0.76, 0.05], 40, [-3.7, 1.03, 0.66])), (7.0, W(-2.6, 1.0, 1.7)), (10.6, M('vl', -46, 1.15, 32)), (14.0, XA_))
    nv('s24', vl=VL(N(None, True), bieucam=[[0.4, {'lanh-lung': 0.5}]])); cat('s24', (0, W(-2.5, 0.85, 1.9, 38)), (3.5, M('vl', -25, 1.05)))
    nv('s25', vl=VL(N(None, True), bieucam_co={'angry': 0.45, 'lanh-lung': 0.5})); cat('s25', (0, M('vl', -22, 0.95, 30, -0.05, -0.05)))
    s['s26'].update(boicanh='phe-tich', gio='dem', bc=dict(han=0.3)); loc('s26', 'brightness(1.15) saturate(0.95)'); s['s26']['chu'] = []; nv('s26', vl=VL(dict(N(None, True), vi=[-4.4, 1.4], huong=140)))
    hu('s26', dict(loai='thang-pham', tam=[0.2, 3.35, -2.5], rong=8.6, moc=dict(phe=9.2, dia=14.5, thien=19.0))); cat('s26', (0, canh([-0.9, 2.3, 4.6], [-0.9, 2.75, -2.5], 44, [-0.8, 2.3, 4.2])), (6.0, M('vl', -28, 1.15, 33)), (8.6, canh([0.1, 2.5, 4.9], [0.1, 2.95, -2.5], 44, [0.1, 2.5, 4.6])), (14.3, canh([-6.0, 1.7, 4.0], [-0.2, 2.9, -2.5], 48, [-5.8, 1.75, 3.8])), (19.2, canh([1.0, 2.7, 4.4], [0.4, 3.1, -2.5], 44, [0.9, 2.7, 4.0])))
    # ---------- D: theo quái nhân ----------
    QK = [-3.1, 0.2]
    nv('s27', vl=VL(N(None, True), bieucam=[[1.0, dict(surprised=0.3)]]), qn=QN(di([5, 0.5], QK, 0, 3.6), n=2)); cat('s27', (0, M('vl', -26, 1.1)), (1.5, canh([-6.0, 1.15, 0.95], [-1.5, 1.05, 0.2], 46, [-5.9, 1.15, 0.9])))
    KH = [tt(QK, -90, handR=[-0.5, 1.15, 0.36], handL=[0.5, 1.15, 0.36], fingR='palm', fingL='palm'), tt(QK, -90, 1.2, spine=[-0.12, 0, 0], handR=[-0.14, 1.12, 0.24], handL=[0.14, 1.12, 0.24], fingR='palm', fingL='palm'), tt(QK, -90, 2.0, head=[0, 0.4, 0], **BUONG), tt(QK, -90, 2.4, head=[0, -0.4, 0], **BUONG), tt(QK, -90, 3.1, handR=[-0.12, 1.06, 0.5], fingR='chi', handL=[0.24, 0.84, 0.05]), tt(QK, -90, 3.9, handR=[-0.08, 1.14, 0.2], fingR='chi', handL=[0.24, 0.84, 0.05]), tt(QK, -90, 4.7, handR=[-0.42, 1.08, 0.3], handL=[0.24, 0.84, 0.05], fingR='palm')]
    nv('s28', qn=QN(*KH, n=2, bieucam_co=dict(happy=0.3)), vl=VL(N(None, True), N(dict(head=[0.28, 0, 0]), True, t0=5.1), N(None, True, t0=5.5), bieucam=[[4.9, {'mim-cuoi-nhe': 0.7}]])); cat('s28', (0, canh([-5.3, 0.95, 1.75], [-3.4, 1.05, 0.15], 48, [-5.2, 0.95, 1.65])), (3.0, NG('qn', 24, 1.9, 42, -0.1, 0.02)), (4.7, M('vl', -26, 1.1)))
    nv('s29', qn=QN(di([-3.2, 0], [7, 0], 0, 4.0), n=2), vl=VL(di([-5.4, 0.5], [4.8, 0.5], 0, 4.0))); hu('s29'); cat('s29', (0, canh([-1.6, 0.5, 4.2], [-2.2, 1.0, 0], 50, [1.6, 0.5, 4.2], [1.0, 1.0, 0])), (2.2, canh([-3.2, 1.9, 2.2], [5.5, 0.9, 0], 48, [-1.0, 1.9, 2.0])))
    nv('s30', vl=VL(di([3.0, 3.2], [5.4, 3.2], 0, 1.4), dung([5.4, 3.2], -128, t0=1.5, tu_huong=90, xoay=0.6), bieucam=[[2.0, dict(surprised=0.45)]]), qn=QN(di([5.4, 3.0], [9.5, 2.4], 0, 2.2), n=2)); hu('s30', dict(loai='xuong-thu', vi=[-4.5, -5.5], n=8, r=7.5)); cat('s30', (0, canh([6.8, 1.6, 6.4], [1.5, 0.8, -1], 54, [6.9, 1.7, 6.6])), (1.9, M('vl', 24, 1.15)), (3.1, canh([3.2, 3.4, 4.6], [-3, 0.3, -4], 56, [2.6, 3.6, 4.0])))
    nv('s31', vl=VL(dung([-2, 2], -130)), qn=QN(dung([-3.4, 1.2], -130), n=2)); cat('s31', (0, canh([0.2, 1.1, 4.6], [-6.5, 4.0, -7], 54, [-0.1, 1.05, 4.3])))
    nv('s32', vl=VL(dung([-2, 2], -130), bieucam_co={'nhiu-may': 0.4}, nhin=[[0, [-11.5, 6, -11.8]]])); cat('s32', (0, M('vl', 26, 1.1)))
    QT, QC = [-8.2, -11.8], 8.6; AN = dict(handR=[-0.05, 1.12, 0.34], handL=[0.05, 1.12, 0.34], fingR='chi', fingL='chi'); TAM = [80, -60]; CHM = lambda tu, den=None: dict(loai='chum-sang', a=[-8.9, 9.6, -13.2], b=[80, 22, -60], tu=tu, r=0.8, **({'den': den} if den else {}))
    BAYQ = dict(handR=[-0.3, 0.9, -0.15], handL=[0.3, 0.9, -0.15], fingR='relax', fingL='relax', spine=[0.1, 0, 0])
    for m in ('s33', 's34', 's35', 's36'): s[m]['bc'] = {k: v for k, v in s[m]['bc'].items() if k not in ('cot', 'cot_vi')}
    nv('s33', qn=QN(dict(hd='dung-kiem', duong=[[0, -3.2, 0, 1.4], [0.8, -6, 5, -6], [1.4, QT[0], QC, QT[1]]], lech=0, p=BAYQ), tt(QT, -60, 1.4, cao=QC, **AN), n=2)); hu('s33', CHM(3.0)); cat('s33', (0, canh([1.5, 1.0, 4.5], [-6, 5, -7], 54)), (1.5, canh([-4.6, 9.6, -8.4], [-8.2, 9.8, -11.9], 46, [-4.9, 9.7, -8.7])), (3.0, canh([-3, 4.5, 6], [2, 11, -22], 62, [-2, 4.5, 6.5])))
    nv('s34', qn=QN(dict(hd='dung-kiem', duong=[[0, -6.0, 5.5, -5.5], [0.7, -3.3, 0, 0.6]], lech=0, p=BAYQ), tt([-3.3, 0.6], 40, 0.7, handR=[-0.5, 1.25, 0.1], fingR='palm', handL=[0.24, 0.84, 0.05]), n=2, bieucam_co=dict(happy=0.3)), vl=VL(dung([-2, 2], -130))); hu('s34', CHM(-3), bui([-3.3, 0.05, 0.6], 0.68, 0.5)); cat('s34', (0, canh([-5.0, 1.2, 4.6], [-2.7, 1.25, 0.6], 46, [-4.8, 1.2, 4.3])))
    nv('s35', qn=QN(tt(QT, -60, cao=QC, **AN), n=2, bieucam_co={'nhiu-may': 0.3})); hu('s35', CHM(0.5)); loc('s35', 'brightness(1.0) saturate(1.0)'); cat('s35', (0, canh([-22, 5, -2], [-6, 9, -14], 54, [-21, 5, -1])), (3.2, canh([-5.4, 10.1, -9.6], [-8.2, 9.95, -11.8], 40)), (6.2, canh([10, 2, 4], [-4, 10, -16], 60, [11, 2, 4])), (9.2, canh([-12, 22, 14], [10, 10, -22], 58, [-11, 23, 15])))
    hu('s36', *[dict(loai='chum-sang', a=[round(80 + math.cos(i * 0.785 + 2.2) * 88, 1), 9 + (i % 3) * 3, round(-60 + math.sin(i * 0.785 + 2.2) * 88, 1)], b=[80, 30, -60], tu=0.3 + i * 0.28, r=1.0) for i in range(8)]); loc('s36', 'brightness(0.92) saturate(1.05) contrast(1.1)'); cat('s36', (0, canh([-20, 26, 26], [60, 12, -50], 58, [-16, 28, 24])))
    # ---------- E: tượng ----------
    DA = lambda: dict(ma='thanh-nien-ao-hoa', da=[0.6, 0.59, 0.55], gan='tuong', co=24, hd=[tt([0, 0], 0, handL=[0.42, 1.1, 0.26], fingL='cam', handR=[-0.24, 0.86, 0.06], fingR='relax', head=[0.12, 0, 0])])
    VC, QC_ = [-22, -9], [-20.5, -10.5]; HT = 108
    nv('s37', qn=QN(di([-6, 0], [4, 0], 0, 4.0), n=2, bieucam_co={'nhiu-may': 0.7, 'sad': 0.2}), vl=VL(di([-8, 0.6], [2, 0.6], 0, 4.0))); cat('s37', (0, NG('qn', -26, 2.0, 42, 0, 0.0)), (2.2, canh([2.8, 0.8, 4.6], [0.2, 1.0, 0.2], 48, [3.6, 0.8, 4.6], [2.0, 1.0, 0.2])))
    s['s38']['bc'].update(dich_y=26, cot8=-3); nv('s38', vl=VL(dung(VC, HT)), qn=QN(dung(QC_, HT), n=2)); cat('s38', (0, canh([-28.5, 1.5, -5.6], [0, 10, -12.5], 56, [-27.8, 1.5, -6.0])))
    s['s39']['bc'].update(dich_y=26); nv('s39', vl=VL(dung(VC, HT)), qn=QN(dict(hd='quy', vi=QC_, huong=HT, lay=0.45), dict(hd='quy', vi=QC_, huong=HT, t0=2.2), n=2, bieucam_co=dict(sad=0.25, relaxed=0.4))); cat('s39', (0, canh([-18.6, 0.7, -8.9], [-20.3, 0.55, -10.5], 44, [-18.8, 0.7, -9.0])), (2.4, M('qn', -28, 1.3, 34, -0.1)))
    for m in ('s40', 's41', 's42', 's43', 's44', 's45', 's46', 's47', 's48', 's49', 's51', 's52', 's53', 's54', 's55', 's57'): s[m].setdefault('nv', {})
    nv('s40', tuong=DA(), vl=VL(dung(VC, HT), bieucam_co=dict(surprised=0.5)), qn=QN(dict(hd='quy', vi=QC_, huong=HT), n=2)); hu('s40', *[bui([-7 + math.cos(i) * 2, 0.2, -12 + math.sin(i * 1.7) * 9], 0.6 + i * 0.5, 2.0) for i in range(8)]); RUNG('s40', 0.6, 3.6); cat('s40', (0, canh([-27.5, 1.3, -5.9], [-4, 7, -12.5], 56, [-28.2, 1.2, -5.5], [-4, 11, -12.5])), (3.0, canh([-16, 1.0, -3], [-1, 13, -12], 62, [-17, 1.0, -2.5])))
    nv('s41', tuong=DA()); cat('s41', (0, canh([-34, 4, 4], [0, 13, -12], 54, [-31, 5, 2])), (2.2, canh([-22, 15.5, -4], [-8, 14.6, -14], 48, [-20.5, 15.6, -6])), (4.3, canh([-20, 17, -20], [0, 22, -12], 52, [-19, 18, -18])))
    s['s42']['bc'].update(mat=0.8, dich_y=29); nv('s42', tuong=DA()); cat('s42', (0, canh([-16, 24.0, -10], [0, 24.0, -12], 42, [-13, 24.0, -10.6])))
    CHI = dict(handR=[-0.34, 1.52, 0.34], fingR='chi', handL=[0.24, 0.84, 0.05])
    nv('s43', tuong=DA(), vl=VL(dung(VC, HT)), qn=QN(dung(QC_, HT), dung(QC_, -42, t0=0.1, tu_huong=HT, xoay=0.5), dung(QC_, HT, t0=1.3, tu_huong=-42, xoay=0.4), tt(QC_, HT, 1.9, **CHI), n=2, bieucam_co={'nhiu-may': 0.5, 'happy': 0.2})); cat('s43', (0, M('qn', 24, 1.3, 36)), (1.5, canh([-22.9, 1.1, -12.3], [-14, 5.6, -12.4], 56, [-23.1, 1.1, -12.3])))
    DV, DC = [-8.9, -14.62], 15.66; DA_V = [DV[0], DC, DV[1]]
    BV = dict(handR=[-0.3, 0.95, -0.12], handL=[0.3, 0.95, -0.12], fingR='relax', fingL='relax', spine=[0.12, 0, 0])
    nv('s44', tuong=DA(), vl=VL(dung(VC, HT), dict(hd='dung-kiem', duong=[[0.5, VC[0], 0, VC[1]], [1.3, -15, 9, -11], [2.3, DV[0], DC + 1.0, DV[1]], [2.6, DV[0], DC, DV[1]]], lech=0, t0=0.5, p=BV), dung(DV, 90, cao=DC, t0=2.6))); hu('s44', bui([-22, 0.05, -9], 0.5, 0.6)); cat('s44', (0, canh([-25, 0.8, -5.5], [-17, 4.5, -11], 56)), (1.35, canh([-20, 18, -7], [-9, 16.2, -14.4], 46, [-18.5, 17.8, -8])))
    nv('s45', tuong=DA(), vl=VL(dung(DV, -90, cao=DC), bieucam_co={'nhiu-may': 0.3})); hu('s45', *[dict(loai='khoi', vi=[DV[0] + dx, DC - 0.1, DV[1] + dz], cao=0.9, n=16, co=0.7, a=0.13, gio=0.2, mau=[0.6, 0.78, 0.95], toc=0.4) for dx, dz in ((-0.7, 0.5), (0.6, 0.6), (-0.3, -0.7))]); cat('s45', (0, canh([DV[0] - 2.0, DC + 0.5, DV[1] + 1.8], [DV[0], DC + 0.45, DV[1]], 44, [DV[0] - 1.9, DC + 0.9, DV[1] + 1.7], [DV[0], DC + 1.0, DV[1]])))
    NR = lambda p=None, mo=False, **k: dict(dict(hd='toa-thien', vi=DV, huong=-90, cao=DC, mo_mat=mo, p=p), **k); VR = lambda *h, **k: dict(tuong=DA(), vl=VL(*(h or [NR()]), **k))
    def R(x, y, z, n=(0, 0.72, 0), fov=40, k=0.92): return canh([DV[0] + x, DC + y, DV[1] + z], [DV[0] + n[0], DC + n[1], DV[1] + n[2]], fov, [DV[0] + x * k, DC + y, DV[1] + z * k])
    CX = lambda i=None: [DV[0] - 0.8, DC + 0.66, DV[1] + (0 if i is None else (i - 1.5) * 0.26)]
    Q_ = lambda vi, **k: dict({'loai': 'qua-cau', 'r': 0.07, 'mau': [1, 0.25, 0.2], 'vi': vi}, **k)
    nv('s46', **VR(NR(None, True), bieucam=[[0.8, dict(surprised=0.35)], [3.0, dict(surprised=0.6)]])); hu('s46', Q_(CX(), den=0.8), *[Q_(CX(i), tu=0.8, den=2.7) for i in range(4)], *[loe(CX(i), 2.7, 'do', 0.3) for i in range(4)]); cat('s46', (0, R(-1.5, 1.05, 1.2, (-0.35, 0.9, 0), 42)), (2.95, M('vl', 24, 1.1)), (5.4, R(-4.6, 1.5, 3.8, (0, 0.9, 0), 46)))
    nv('s47', **VR()); hu('s47', *[dict(loai='phun-khi', tu_vi=[DV[0] + math.cos(i * 1.05) * 4, DC - 0.2 + (i % 2) * 1.4, DV[1] + math.sin(i * 1.05) * 4], den_vi=[DV[0] - 0.1, DC + 0.55, DV[1]], tu=0.1 * i, den=99, mau=[0.55, 0.8, 1.0], day=0.05, xoan=1.5) for i in range(6)]); cat('s47', (0, R(-3.2, 1.0, 2.6, (0, 0.6, 0), 42)), (2.0, canh([-27, 17, -2], [-6, 15, -13.5], 42, [-25.5, 17, -3])))
    nv('s48', **VR()); hu('s48'); cat('s48', (0, canh([-25, 19, -1], [-6, 15.5, -13.5], 46, [-23, 19.3, 2])), (2.3, canh([-20, 13, -21], [-7, 16, -14], 46, [-20.5, 13, -19.5])))
    s['s49']['nv'] = dict(tuong=DA(), qn=QN(dung(QC_, HT), n=99, nhin=[[0.5, [-10, 14, -6]], [3.0, [DV[0], DC, DV[1]]]], bieucam_co={'nhiu-may': 0.8, 'sad': 0.3})); cat('s49', (0, NG('qn', -24, 1.9, 42, -0.1, 0.05)), (2.9, canh([-23.6, 1.25, -8.9], [-14, 5.4, -13.0], 56, [-23.8, 1.25, -8.8])))
    for h in s['s49']['hu']:
        if h.get('ten') == 'bua-vang': h['duong'] = [[t, QC_[0] + (x + 20.5) * 1.15, y, QC_[1] + (z + 10.5) * 1.15] for t, x, y, z in h['duong']]
    TTR = lambda *pha, vi='hong', **k: dict({'loai': 'than-trong', 'nv': 'vl', 'vi': vi, 'pha': [list(p) for p in pha]}, **k)
    s['s50'].update(boicanh='phe-tich', gio='dem', bc=dict(han=0.6)); loc('s50', 'brightness(1.05) saturate(0.95) contrast(1.08)'); nv('s50', vl=dict(ma='vuong-lam-27t-truc-co', hd=[dict(hd='toa-thien', vi=[0, 0], huong=180)], cam=[], hon=[0.3, 0.48, 0.85], hon_mo=0.42)); hu('s50', TTR((0, 'bup', dict(r=0.12, toc=1.5)), (1.4, 'diem', dict(r=0.16)), (2.6, 'xoay', dict(r=0.14, toc=1.4, tay=5)))); cat('s50', (0, canh([0.55, 0.85, -2.3], [0, 0.62, 0], 36, [0.45, 0.82, -2.0])), (2.3, canh([-0.4, 0.66, -1.5], [0, 0.42, -0.02], 36, [-0.32, 0.62, -1.32])))
    nv('s51', **VR(NR(), NR(None, True, t0=1.7), bieucam=[[1.9, {'mim-cuoi-nhe': 0.6}]])); hu('s51'); cat('s51', (0, M('vl', 25, 1.1)), (3.0, R(-3.2, 1.0, 2.4, (0, 0.8, 0), 42)))
    nv('s52', **VR(NR(None, True), bieucam=[[0, {}], [7.5, {'lanh-lung': 0.8}]])); cat('s52', (0, M('vl', 40, 1.2, 33)), (3.8, canh([-20, 15, -5], [-7, 16, -14], 46, [-19, 15, -6])), (7.3, M('vl', 24, 1.0)), (10.4, R(-2.6, 0.5, 2.2, (0, 0.85, 0), 44)))
    nv('s53', **VR(NR(dict(handR=[-0.06, 0.78, 0.36], fingR='palm', head=[0.2, 0, 0]), True))); hu('s53', dict(loai='tay-bang', nv='vl', tay='right', tu=0.4, lan=1.4), dict(loai='hao-quang', nv='vl', tu=2.6, mau='lam')); cat('s53', (0, R(-1.3, 0.95, 0.85, (-0.3, 0.78, 0), 40)), (2.8, M('vl', 26, 1.1)))
    # ---------- G: quan tài giáng ----------
    TOI = 'brightness(1.7) saturate(0.38) contrast(1.05)'; MAY = lambda tu: dict(loai='may-den', vi=[10, 40, -16], r=40, tu=tu)
    for m in ('s55', 's56', 's57', 's58'): loc(m, TOI)
    loc('s54', 'brightness(1.1) saturate(0.75)'); loc('s58', 'brightness(1.35) saturate(0.8)')
    for m in ('s54', 's55', 's56', 's57', 's58'): s[m]['bc'].pop('cot8', None)
    s['s54']['bc'].update(quan_troi=1.4); nv('s54', **VR(NR(None, True), bieucam=[[0.5, dict(surprised=0.5)]])); hu('s54', MAY(0)); cat('s54', (0, M('vl', 25, 1.15)), (1.6, canh([-26, 7, 2], [8, 27, -18], 60, [-25, 7, 1])))
    s['s55']['bc'].update(quan_troi=-0.6); nv('s55', **VR()); hu('s55', MAY(-3)); cat('s55', (0, canh([-8, 22, 6], [21, 40, -23], 52, [-7, 22, 5], [20, 36, -22])), (2.8, canh([12, 33, -6], [20, 36, -22], 50, [12.6, 33.2, -7])))
    QM = 34 + 3.6; TK = lambda **k: dict(dict(ma='thi-khoi-a-moc', hd=[dung([20, -22], -62, cao=QM)], bieucam_co=dict(angry=0.35)), **k)
    nv('s56', tk=TK(hon=[0.45, 0.35, 0.62], hon_mo=0.5)); hu('s56', dict(loai='khoi', vi=[20, QM - 0.2, -22], cao=2.6, n=36, co=1.2, a=0.8, gio=0.1, mau=[0.2, 0.16, 0.27], toc=0.35)); cat('s56', (0, canh([17.3, 41.2, -17.2], [20.1, 38.2, -21.8], 40, [17.7, 40.8, -17.8]))); loc('s56', 'brightness(1.9) saturate(0.5)')
    nv('s57', tuong=DA(), tk=TK(), qn=QN(dung(QC_, HT), n=2)); hu('s57'); cat('s57', (0, M('tk', 24, 1.15, 33)), (2.6, canh([12.5, 43.5, -12.5], [18.6, 37.4, -21.0], 46, [13.0, 43.1, -13.2]))); loc('s57', 'brightness(1.9) saturate(0.5)')
    nv('s58', qn=QN(dung(QC_, HT), n=2, khong_chop=True, bieucam=[[0.25, {'surprised': 0.8, 'tro-mat': 0.3, 'sad': 0.2}]], nhin=[[0, [-12, 7, -12]]])); cat('s58', (0, M('qn', -24, 1.05, 32)))
