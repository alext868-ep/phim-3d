# Tập 50 — Mac dàn cảnh 02/01/2027 (_viet.py gọi sau cùng). Tu luyện thất: VL ở (0,0) nhìn 60°, lò lửa (−0,9, −1,5), vỏ kiếm VKV; hang xác: bc sau + rong + cay.
import json, math, os
D = os.path.dirname(os.path.abspath(__file__))
def mac(S):
    s = {x['ma']: x for x in S}; G = json.load(open(os.path.join(D, 'giong.json')))
    def dung(vi, h, **k): return dict(dict(hd='dung', vi=vi, huong=h, tay='buong'), **k)
    def di(a, b, t0, t1, **k): return dict(hd='di', tu=a, den=b, t0=t0, t1=t1, **k)
    def tt(vi, h, t0=None, cao=None, **p):
        d = dict(hd='tu-the', vi=vi, huong=h, p=p); d.update({'t0': t0} if t0 is not None else {}); d.update({'cao': cao} if cao is not None else {}); return d
    def canh(v, n, fov=48, v2=None, n2=None):
        d = dict(vi=v, nhin=n, fov=fov)
        if v2: d['den'] = dict(vi=v2, nhin=n2 or n, fov=fov)
        return d
    def cat(ma, *L): s[ma]['may'] = [dict(d, t=t) for t, d in L]; s[ma]['cuu_khung'] = False; s[ma]['phu_thoai'] = False
    def hu(ma, *L): s[ma]['hu'] = list(L)
    def nv(ma, **k): s[ma]['nv'] = k
    def loe(vi, tu, mau='lam2', co=0.3): return dict(loai='loe-diem', vi=vi, tu=tu, mau=mau, co=co)
    def M(n, goc, xa=1.05, fov=31, lech=-0.06, cao=0): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def NG(n, goc, xa=2.3, fov=42, cao=0.1, lech=-0.12): return dict(vi=dict(nv=n, bo='nguc', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='nguc', lech=[0, lech, 0]), fov=fov)
    def ngat(ma, t):  # mốc cắt rơi vào chỗ lặng của câu nói gần t nhất
        best, bt = 9, t
        for l in G[ma].get('thoai', []):
            e = l['env']
            for i in range(2, len(e) - 2):
                T = l['at'] + i / 24
                if abs(T - t) < 1.1:
                    v = (e[i - 1] + e[i] + e[i + 1]) / 3 + 0.12 * abs(T - t)
                    if v < best: best, bt = v, T
        return round(bt, 2)
    def ke(ma, *goc): dai = G[ma]['dai']; n = len(goc); cat(ma, *[(0 if i == 0 else ngat(ma, dai * i / n), g) for i, g in enumerate(goc)])
    LO = lambda vi, co=0.9, to=0.5, sang=4: dict(loai='vat', ten='lo-suoi', vi=vi, co=co, to=to, sang=sang)
    RUNG = lambda ma, t, d=0.3, m=0.4: s[ma]['hk'].update(rung=[[t, d]], rung_manh=m)
    for x in S: x.setdefault('hk', {}); x.setdefault('hu', []); x['hk'].pop('va', None); x['hk'].pop('rung', None); x['cham'] = None
    A = 'vuong-lam-27t-ao-den'; LANH = {'lanh-lung': 0.5}; F = (0.866, 0.5)
    CHAU = ['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]
    VL = lambda *h, **k: dict(dict(ma=A, hd=list(h) or [TOA()], cam=[CHAU], deo=['tui'], bieucam_co=LANH), **k)
    TOA = lambda t0=None, **p: dict(dict(hd='toa-thien', vi=[0, 0], huong=60), **({'t0': t0} if t0 is not None else {}), **(dict(p=p) if p else {}))
    BUONG = dict(handR=[-0.24, 0.84, 0.05], handL=[0.24, 0.84, 0.05], fingR='relax', fingL='relax'); CHAP = dict(handR=[-0.05, 0.96, 0.24], handL=[0.05, 0.94, 0.25], fingR='om', fingL='om')
    EL = [-0.25, -0.8, -0.05]; NGHI = dict(elbowR=EL, handR=[-0.06, 1.16, 0.2], fingR='relax', handL=[0.04, 0.94, 0.22], fingL='relax'); NOI = dict(handR=[-0.2, 0.96, 0.24], fingR='palm', handL=[0.24, 0.84, 0.05], fingL='relax')
    K1 = dict(handR=[-0.06, 0.95, 0.28], handL=[0.06, 0.93, 0.28], fingR='chi', fingL='chi')
    TR = canh([1.6, 0.9, 1.7], [0.0, 0.8, 0], 42, [1.5, 0.9, 1.55]); NGH = canh([-0.6, 1.1, 1.9], [0.15, 0.8, 0], 42, [-0.4, 1.1, 1.85]); CAOB = canh([1.2, 2.1, 1.5], [0, 0.55, -0.1], 50, [0.9, 2.15, 1.6]); SAULB = canh([-1.6, 1.2, -0.7], [0.5, 0.85, 0.15], 46, [-1.5, 1.2, -0.8])
    RONG = canh([-1.7, 1.5, 0.9], [1.8, 0.75, -0.05], 50, [-1.5, 1.5, 0.8]); THAP = canh([1.9, 0.5, 0.6], [0.0, 0.85, 0.05], 44, [1.75, 0.5, 0.65]); vl = lambda g=24, xa=1.1, fov=33: M('vl', g, xa, fov)
    BANG = [m for m in s if s[m]['boicanh'] == 'hang-thi-am' and s[m]['bc'].get('kieu') == 'bang']; DUONG = [m for m in s if s[m]['boicanh'] == 'hang-thi-am' and s[m]['bc'].get('kieu') == 'duong']
    # ---------- A, B ----------
    cat('s02', (0, RONG))
    nv('s03', vl=VL(TOA(**K1), TOA(1.0), khong_chop=True, bieucam=[[0, dict(blink=1)], [0.4, {'blink': 0, 'nhiu-may': 0.5}], [3, {'nhiu-may': 0.3, 'angry': 0.3}]])); ke('s03', vl(26, 1.15), TR)
    nv('s04', vl=VL(TOA(), TOA(3, head=[0.1, -0.15, 0]), bieucam=[[0, {'lanh-lung': 0.5}], [3, {'nhiu-may': 0.4}]])); ke('s04', SAULB, vl(-28, 1.05))
    nv('s05', vl=VL(TOA(**K1), bieucam_co=dict(blink=1))); hu('s05', dict(loai='than-thuc', vi=[0, 1.0, 0], r=2.7, tu=0.6)); cat('s05', (0, CAOB), (2.4, vl(26, 1.3, 36)))
    HAN = lambda tu=0.6, n=260: dict(loai='trieu-han', tam=[0, 0.7, 0], r=1.9, toc=2.2, n=n, cao=1.5, co=0.05, tu=tu, mau=[0.6, 0.78, 1.0])
    s['s06']['may'] = [dict(t=0, **canh([-1, 1.0, 0.6], [12, 0.7, 0], 58, [7, 0.9, 0.4], [18, 0.6, 0]))]
    nv('s07', vl=VL(TOA(**K1), bieucam=[[0, dict(blink=1)]])); hu('s07', HAN(), dict(loai='hao-quang', nv='vl', tu=0.6, mau='lam')); cat('s07', (0, CAOB), (2.6, TR))
    for i in range(4): s['s08']['nv'][f'd{i}'].update(hd=[dict(hd='toa-thien', vi=[i * 2.5, -0.75], huong=35)], nhin=[[1.4, [i * 2.5 + 1.2, 1.6, 1.0]]], khong_chop=True)
    hu('s08'); cat('s08', (0, canh([-1.6, 1.4, 1.25], [4, 0.75, -0.6], 50, [-1.1, 1.4, 1.2])), (ngat('s08', 3.3), NG('d0', 22, 1.5, 38)), (ngat('s08', 6.3), M('d2', -24, 1.25, 34)))
    nv('s09', vl=VL(TOA(**K1), TOA(1.4), khong_chop=True, bieucam=[[0, dict(blink=1)], [0.8, {'blink': 0, 'nhiu-may': 0.4}]])); hu('s09'); cat('s09', (0, TR), (1.7, vl(-26, 1.0)))
    # ---------- C: châu trong tay phải ----------
    TC = dict(elbowR=EL, handR=[-0.08, 0.74, 0.3], fingR='palm', handL=[0.1, 0.66, 0.24], fingL='relax', head=[0.14, 0, 0]); CV = [0.4, 0.95, 0.24]
    CT = []; HCV = lambda **k: dict(dict(loai='vat', ten='hat-chau-la', vi=[CV[0], CV[1] - 0.03, CV[2]], rot=[0, -1.92, 0], co=0.95), **k); VC = lambda *h, **k: VL(*(h or [TOA(**TC)]), **dict(dict(cam=CT, nhin=[[0, CV]]), **k))
    LA = lambda n, tu=-3: [dict(loai='qua-cau', vi=[CV[0] + 0.035 * math.sin(i * 2.1 + 0.6), CV[1] + 0.05 + 0.012 * i, CV[2] + 0.035 * math.cos(i * 2.1 + 0.6)], r=0.007, mau=[0.35, 1.0, 0.45], tu=tu) for i in range(n)]
    GIOT = lambda tu=0, n=10, **k: dict(dict(loai='hat-linh', tam=CV, r=0.05, cao=0.04, n=n, mau='lam2', tu=tu), **k)
    CC = canh([0.2, 1.02, 0.78], CV, 26, [0.24, 1.0, 0.7]); CCN = canh([0.95, 1.1, 0.75], [0.25, 0.97, 0.16], 34, [0.88, 1.08, 0.7]); QUAVAI = canh([-0.42, 1.28, 0.28], [0.5, 0.78, 0.24], 42, [-0.36, 1.26, 0.3])
    nv('s10', vl=VL(TOA(), TOA(1.0, handR=[-0.03, 0.98, 0.18], fingR='palm'), TOA(1.9, **TC), cam=[['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6, den=1.5)]], nhin=[[0.4, [0.2, 0.95, 0.12]], [1.9, CV]], bieucam=[[0.4, dict(surprised=0.35)]])); hu('s10', dict(loai='vat-bay', ten='hat-chau-la', duong=[[1.5, 0.14, 1.0, 0.08], [2.1, CV[0], CV[1] - 0.03, CV[2]]], co=0.95, cung=0.05, tu=1.5), loe([0.13, 1.0, 0.08], 0.4, 'lam2', 0.12)); cat('s10', (0, NG('vl', 24, 1.35, 38, 0.15, 0.06)), (2.1, TR))
    nv('s11', vl=VC()); hu('s11', GIOT(), *LA(1)); cat('s11', (0, CC), (2.3, vl(-24, 1.0)))
    nv('s13', vl=VC(TOA(**TC), TOA(4.6, **dict(TC, handL=[0.08, 0.76, 0.34], fingL='cam')), cam=CT + [['ho-lo', 'leftHand', dict(pos=[0, 0.03, 0.04], tu=4.6, scale=0.7)]], bieucam=[[0, {'nhiu-may': 0.35}], [5, dict(happy=0.25)]])); hu('s13', GIOT(), *LA(1)); ke('s13', QUAVAI, vl(26, 1.1), CC)
    nv('s14', vl=VC()); hu('s14', dict(loai='phun-khi', tu_vi=[-1.9, 1.3, 1.1], den_vi=CV, tu=0.5, den=4.7, mau=[0.55, 0.78, 1.0], day=0.008), GIOT(2.0), *LA(1)); cat('s14', (0, NGH), (2.5, CC))
    nv('s15', vl=VC(TOA(**dict(TC, fingR='cam')), cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.03, 0.04], scale=0.8)]], bieucam=[[1.0, dict(surprised=0.25)]])); hu('s15', dict(loai='suong', vi=CV, tu=0.6)); cat('s15', (0, CC), (2.3, TR), (4.2, vl(30, 1.05)))
    nv('s16', vl=VC(bieucam=[[1.6, dict(surprised=0.5)]], khong_chop=True)); hu('s16', GIOT(), *LA(1), *LA(2, 1.5)[1:], loe([CV[0], CV[1] + 0.05, CV[2]], 1.45, 'luc', 0.06)); cat('s16', (0, CC), (2.7, vl(24, 1.0)))
    MVL = lambda *h, **k: dict(dict(ma='vuong-lam-24t-toc-dai', hd=list(h)), **k)
    T12 = lambda t0=None, **p: dict(hd='toa-thien', vi=[0, 0], huong=40, p=p, **({'t0': t0} if t0 is not None else {}))
    nv('s12', vl=MVL(T12(handR=[-0.05, 0.82, 0.3], fingR='cam'), T12(3, handR=[-0.02, 1.16, 0.2], fingR='cam', head=[-0.15, 0, 0]), T12(6.4, handR=[-0.05, 0.8, 0.3], fingR='cam', head=[0.1, 0, 0]), T12(13, handR=[-0.05, 0.84, 0.3], fingR='cam', head=[0.05, 0.1, 0]), cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.03, 0.04], scale=0.8)]], bieucam=[[0, dict(happy=0.35)], [6.4, dict(sad=0.25)], [13, {'nhiu-may': 0.3}]]))
    ke('s12', canh([1.5, 1.2, 2.6], [0.1, 0.8, 0], 44, [1.3, 1.15, 2.3]), vl(24, 1.15), canh([-1.3, 0.5, 2.1], [0, 0.85, 0], 44, [-1.1, 0.5, 2.05]), canh([-1.5, 1.6, -1.6], [0.4, 0.8, 0.3], 46, [-1.3, 1.6, -1.7]), vl(-28, 1.1)); s['s12']['hk']['loc'] = 'sepia(0.25) brightness(0.84) saturate(0.85)'
    N5 = [[0.95, 0.85, 0.4], [0.35, 0.9, 0.45], [0.35, 0.6, 1.0], [1.0, 0.35, 0.25], [0.7, 0.55, 0.35]]
    hu('s17', *[dict(loai='qua-cau', vi=[-1.6 + i * 0.8, 2.15 + 0.25 * math.sin(i / 4 * 3.14), -1.5], r=0.17, mau=m, tu=0.4 + i * 0.5) for i, m in enumerate(N5)], dict(loai='hat-linh', tam=[0, 2.25, -1.5], r=1.9, cao=0.7, n=50, mau='trang'), dict(loai='hat-linh', tam=[-0.8, 2.3, -1.5], r=0.35, cao=0.3, n=40, mau='luc', tu=11.5), dict(loai='hao-quang', nv='td', tu=0, mau='luc'))
    D17 = lambda t0=None, **p: tt([0.75, 0.2], -150, t0, None, **dict(BUONG, **p)); TD17 = lambda t0=None, **p: tt([-0.8, 0.1], 110, t0, 0.12, **dict(BUONG, **p))
    nv('s17', vl=MVL(D17(), D17(6, head=[-0.08, 0.1, 0]), D17(13, **NGHI), D17(20, head=[0.14, 0, 0], **CHAP), nhin=[[0, [0, 2.2, -1.5]], [5, 'nv:td'], [10, [-0.8, 2.3, -1.5]], [19, []]] and [[0, [0, 2.2, -1.5]], [5, 'nv:td'], [10, [-0.8, 2.3, -1.5]]], bieucam=[[0, dict(surprised=0.25)], [12, {'nhiu-may': 0.35}], [21, dict(sad=0.3)]]), td=dict(ma='nguyen-anh-tu-do-nam', hd=[TD17(), TD17(1.5, **NOI), TD17(5, handR=[-0.15, 1.05, 0.35], fingR='chi'), TD17(9), TD17(12, **NOI)], nhin=[[0, 'nv:vl']]))
    ke('s17', canh([0.1, 1.5, 3.6], [0, 1.7, -1.2], 48, [0.1, 1.55, 3.1]), M('td', 26, 1.2, 34), canh([0.2, 1.9, 1.2], [0, 2.25, -1.5], 52, [-0.3, 1.95, 1.0]), canh([1.5, 1.5, -1.2], [0.6, 1.45, 0.3], 40, [1.4, 1.5, -1.15]), canh([0.05, 1.95, 0.4], [-0.75, 2.28, -1.5], 36, [-0.1, 2.0, 0.1]), canh([2.1, 1.6, 2.4], [0.0, 1.45, -0.4], 46, [1.8, 1.6, 2.5]), canh([-0.35, 1.35, -1.3], [0.75, 1.4, 0.25], 38, [-0.25, 1.35, -1.15])); s['s17']['hk']['loc'] = 'sepia(0.2) brightness(0.88) saturate(0.9)'
    nv('s18', vl=VC(TOA(**TC), TOA(3.2, **dict(TC, head=[0.05, -0.1, 0])), TOA(7.4, **dict(TC, handR=[-0.04, 0.74, 0.28], fingR='nam', head=[0.02, 0.1, 0])), khong_chop=True, nhin=[[0, CV], [3.2, [2, 1.1, 1.6]]], bieucam=[[0, dict(surprised=0.25)], [3.2, {'nhiu-may': 0.45}], [8, LANH]])); hu('s18', *[dict(x, den=7.3) for x in LA(2)]); ke('s18', CCN, vl(26, 1.05), SAULB, vl(-26, 1.05))
    # ---------- D: thử lối ----------
    nv('s19', vl=VL(dict(hd='dung', vi=[-0.3, 0], huong=90, tay='buong'), tt([-0.3, 0], 90, 0.3, handR=[-0.12, 1.25, 0.45], fingR='chi', handL=[0.24, 0.84, 0.05], fingL='relax'), dung([-0.3, 0], 90, t0=2.2), bieucam_co={'nhiu-may': 0.4})); hu('s19', dict(loai='phun-khi', tu_vi=[0.2, 1.25, 0.1], den_vi=[2.8, 0.9, 0], tu=0.5, den=1.2, mau=[0.4, 0.7, 1.0], day=0.02), loe([2.7, 0.95, 0], 1.0, 'lam2', 0.35)); cat('s19', (0, canh([-1.9, 1.5, 1.1], [2.0, 1.05, 0], 50, [-1.7, 1.5, 1.0])), (2.0, vl(28, 1.3, 36)))
    nv('s20', vl=VL(di([-2, 0], [6, 0], 0, 4.8))); cat('s20', (0, canh([-4.4, 1.6, 0.4], [1, 1.1, 0], 46, [-2.4, 1.6, 0.4], [4, 1.1, 0])), (1.9, canh([5.2, 1.2, 0.75], [1.5, 1.25, 0], 46, [6.4, 1.2, 0.75], [3.6, 1.25, 0])))
    MV, VV = [-1.3, 0.2], [-3.3, 0.4]; MN = lambda *h, **k: dict(dict(ma='moc-nhung', hd=list(h), nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.2), khong_chop=True), **k)
    nv('s21', mn=MN(dict(hd='toa-thien', vi=MV, huong=-90), dung(MV, -88, t0=1.6), tt(MV, -88, 2.4, **CHAP), tt(MV, -88, 5.6, **NOI), tt(MV, -88, 8.2, head=[0.12, 0, 0], **CHAP)), vl=VL(di([-6, 0.4], VV, 0, 1.6), dung(VV, 92, t0=1.6), nhin=[[0, 'nv:mn']], bieucam=[[1.0, dict(surprised=0.3)], [5, LANH]]))
    cat('s21', (0, canh([-5.0, 1.7, 2.6], [-2.2, 1.0, 0.2], 46, [-4.6, 1.65, 2.5])), (ngat('s21', 2.8), M('mn', 26, 1.15, 33)), (ngat('s21', 5.4), canh([-3.95, 1.65, 0.95], [-1.3, 1.4, 0.2], 38, [-3.85, 1.65, 0.95])), (ngat('s21', 7.6), M('vl', -28, 1.15, 33)))
    nv('s22', mn=MN(tt(MV, -88, **CHAP), dict(hd='toa-thien', vi=MV, huong=-90, t0=6.5)), vl=VL(tt(VV, 92, head=[0.1, 0, 0], **BUONG), di(VV, [-6.2, 1.2], 1.4, 4.2), tt([-6.2, 1.2], -60, 4.2, **BUONG), tt([-6.2, 1.2], -40, 8.5, head=[0.05, 0.15, 0], **NGHI), nhin=[[0, 'nv:mn'], [1.2, [-9, 1.3, 3]], [7.5, 'nv:mn'], [10, [-9, 1.3, 3.5]]], khong_chop=True, bieucam_co={'nhiu-may': 0.45}))
    ke('s22', canh([-5.3, 1.7, 2.4], [-2.6, 1.15, 0.2], 46, [-5.6, 1.7, 2.6]), canh([-7.7, 1.55, 2.2], [-4.6, 1.3, 0.6], 44, [-7.6, 1.55, 2.2]), M('vl', 26, 1.1, 33), canh([-3.6, 1.6, 2.9], [-5.9, 1.25, 1.0], 42, [-3.8, 1.6, 3.0]), M('vl', -28, 1.05, 33))
    for m in ('s21', 's22'): s[m]['hu'] = [LO([-3.3, 0, -1.6], 0.9, 0.5, 9)]; s[m]['hk']['loc'] = 'brightness(1.04) saturate(0.9)'
    Q = lambda v, h=-80, ma='de-tu-thi-am', **k: dict(dict(ma=ma, hd=[dict(hd='toa-thien', vi=v, huong=h)], deo=['quan-tai-nho'], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(blink=0, angry=0.3)]], khong_chop=True), **k)
    nv('s23', a=Q([3, -0.3]), vl=VL(di([-2.4, 0.35], [1.1, 0.35], 0, 2.2), dung([1.1, 0.35], 100, t0=2.2), nhin=[[1.4, 'nv:a']], bieucam=[[2.0, dict(surprised=0.35)]])); hu('s23'); cat('s23', (0, canh([4.1, 1.3, 0.9], [1.4, 1.0, 0], 50, [3.9, 1.3, 0.95])), (2.5, M('a', 26, 1.15, 34)))
    nv('s24', a=Q([3, -0.3]), vl=VL(dung([1.1, 0.35], 100), di([1.1, 0.35], [-3, 0.35], 1.9, 4.2), khong_chop=True, nhin=[[0, 'nv:a'], [1.8, [-5, 1.2, 0.3]]], bieucam_co={'nhiu-may': 0.45})); cat('s24', (0, M('vl', -26, 1.05, 33)), (1.9, canh([3.9, 1.5, 0.7], [0, 1.1, 0.2], 46)))
    nv('s25', a=Q([3, -0.55]), b=Q([3.5, 0.5], -95, 'ma-truong-lao', bieucam=[[0, dict(blink=0, angry=0.5)]]), vl=VL(dung([0.9, 0.75], 100), tt([0.9, 0.75], 100, 5, head=[0.08, 0, 0], **BUONG), nhin=[[0, 'nv:a'], [5.5, 'nv:b']])); cat('s25', (0, canh([-0.9, 1.75, -0.6], [3.0, 0.9, 0.15], 46, [-0.6, 1.7, -0.6])), (ngat('s25', 3.6), M('a', -24, 1.2, 34)), (ngat('s25', 6.4), M('b', 24, 1.15, 34)), (ngat('s25', 8.4), M('vl', -26, 1.1, 33)))
    nv('s26', vl=VL(di([2.4, 0], [0.75, 0.6], 0, 1.8), tt([0.75, 0.6], -60, 1.9, **BUONG), tt([0.75, 0.6], 30, 4.2, head=[0.08, 0.1, 0], **NGHI), TOA(8.0), bieucam=[[0, {'nhiu-may': 0.35}], [5, {'nhiu-may': 0.5, 'angry': 0.2}]])); s['s26']['bc'] = dict(kieu='bang', mo=-3, dong=2.2); ke('s26', RONG, canh([-0.5, 1.5, 1.9], [0.7, 1.25, 0.6], 42, [-0.35, 1.5, 1.85]), M('vl', -26, 1.1, 33), TR)
    DB = lambda v, h, t0=None, **p: tt(v, h, t0, None, **dict(BUONG, **p)); P2 = [-0.7, 0.7]
    nv('s27', vl=VL(TOA(), TOA(4.5, head=[0.08, -0.12, 0]), dict(hd='dung', vi=[0, 0], huong=60, tay='buong', t0=8.2), di([0, 0], P2, 9.0, 10.4), DB(P2, 80, 10.4), DB(P2, 60, 13.5, **NGHI), DB(P2, 110, 17, head=[0.14, 0, 0]), bieucam=[[0, {'lanh-lung': 0.5}], [5, {'nhiu-may': 0.4}], [15, {'nhiu-may': 0.5, 'angry': 0.25}]]))
    ke('s27', vl(26, 1.1), SAULB, canh([1.9, 1.35, 1.3], [-0.2, 1.05, 0.3], 44, [1.75, 1.35, 1.25]), M('vl', -26, 1.05, 33), canh([0.8, 0.6, 1.9], [-0.6, 1.3, 0.6], 44, [0.7, 0.6, 1.85]), M('vl', 28, 1.1, 33))
    s['s27b']['hu'] = [dict(loai='qua-cau', vi=[-1.4 + 0.4 * (i % 8), 0.85 + 0.5 * (i // 8), -2], tu=0.05 + i * 0.03, mau=[1.0, 0.3, 0.2], r=0.07) for i in range(32)]
    nv('s28', vl=VL(DB(P2, 110, head=[0.1, 0, 0]), DB(P2, 60, 2.6, elbowR=EL, handR=[-0.05, 1.05, 0.2], fingR='palm', handL=[0.24, 0.84, 0.05]), di(P2, [0, 0], 5.4, 6.8), TOA(7.2, **K1), bieucam=[[0, {'nhiu-may': 0.3, 'sad': 0.3}], [7.4, dict(blink=1)]])); cat('s28', (0, M('vl', 26, 1.15, 34)), (3.2, canh([1.5, 1.5, 1.6], [-0.3, 1.15, 0.35], 46, [1.4, 1.5, 1.7])), (ngat('s28', 7.2), NGH))
    # ---------- E: dò đất ----------
    nv('s29', vl=VL(TOA(**K1), bieucam_co=dict(blink=1))); hu('s29', dict(loai='hao-quang', nv='vl', tu=0.4, mau='lam'), dict(loai='phun-khi', tu_vi=[0, 1.25, 0], den_vi=[-2.6, 1.2, 0.4], tu=2.0, den=4.8, mau=[1, 1, 1], day=0.005)); cat('s29', (0, vl(26, 1.2, 35)), (2.1, canh([1.5, 1.4, 1.5], [-1.0, 1.0, 0.1], 52, [1.3, 1.4, 1.5])))
    for m in ('s34', 's37', 's38', 's43', 's47', 's48', 's50', 's51', 's52', 's29', 's14', 's09'): s[m]['bc'].pop('khi', None)
    nv('s34', vl=VL(TOA(**K1), khong_chop=True, bieucam=[[0, {'blink': 1, 'nhiu-may': 0.6}], [1.6, dict(blink=0, surprised=0.6)]])); cat('s34', (0, TR), (1.5, vl(24, 0.95)))
    for i, m in enumerate(('s31', 's33', 's40', 's46', 's46a', 's49')): s[m]['hk']['loc'] = 'brightness(0.95) saturate(0.75) contrast(1.1)'
    QV = [0, 0, -1]; QUAN = lambda: [dict(loai='vat', ten='quan-tai-nho', vi=[0, 0.42, -1], rot=[-1.5708, 0, 0], co=1.6)] + [dict(loai='phun-khi', tu_vi=[0, 0.75, -1], den_vi=[round(math.cos(i) * 5.5, 2), 1.4 + (i % 3) * 0.6, round(math.sin(i) * 5.5 - 0.5, 2)], tu=0.2 * i - 0.5, mau=[0.55, 0.72, 0.95], day=0.014) for i in range(7)]
    SL = 'brightness(1.25) saturate(0.8)'
    hu('s35', *QUAN()); cat('s35', (0, canh([-3.6, 2.0, 2.8], [0, 0.7, -1], 50, [-4.2, 2.3, 3.4]))); hu('s36', *QUAN(), loe([0, 1.0, -1], 1.2, 'lam2', 0.3)); cat('s36', (0, canh([2.3, 1.7, 2.0], [0, 0.5, -1], 42, [1.8, 1.8, 1.5])), (2.8, canh([-1.8, 1.2, 1.3], [0.1, 0.6, -1], 40, [-1.5, 1.15, 1.0])))
    hu('s39', *QUAN(), dict(loai='qua-cau', duong=[[0, 0, 2.2, -0.2], [2.4, 0, 1.0, -0.95], [5, 0, -1, -1]], r=0.05, mau=[1, 1, 1])); cat('s39', (0, canh([2.0, 2.6, 1.9], [0, 0.8, -0.8], 44, [1.5, 2.7, 1.4])))
    for m in ('s35', 's36', 's39'): s[m]['hk']['loc'] = 'brightness(1.0) saturate(0.85)'; s[m]['bc'] = dict(kieu='sau', rong=1.5)
    UONG = lambda t0, t1: [TOA(), TOA(t0, handR=[-0.1, 0.8, 0.3], fingR='cam'), TOA(t0 + 0.8, elbowR=EL, handR=[-0.02, 1.13, 0.18], fingR='cam', head=[-0.16, 0, 0]), TOA(t1, handR=[-0.1, 0.78, 0.3], fingR='cam')]; HL = lambda tu=0.0: [CHAU, ['ho-lo', 'rightHand', dict(pos=[0, 0.03, 0.04], scale=0.75, tu=tu)]]
    nv('s37', vl=VL(*UONG(0.6, 3.6), cam=HL(0.6), bieucam=[[0.2, {'nhiu-may': 0.5}]])); cat('s37', (0, TR), (1.9, vl(-34, 1.15, 34)))
    nv('s38', vl=VL(TOA(**K1), mau=[0.85, 0.92, 1.0], bieucam_co={'blink': 1, 'nhiu-may': 0.6})); hu('s38', dict(loai='suong-gia', nv='vl', tu=0.4)); cat('s38', (0, vl(26, 1.0)), (2.1, THAP)); RUNG('s38', 0.2, 0.8, 0.25)
    # hang xác khổng lồ: hang rộng ×3, xác nằm, cây tím xanh mọc trên xác
    CAYB = [[-4.2, 0.9, -2.2, 4.2], [-1.5, 1.5, -1.8, 5.2], [1.4, 1.4, -2.3, 4.6], [3.8, 0.9, -1.7, 3.6], [-7.5, 0, -7, 4.5], [7.5, 0, -6, 5]]
    for m in ('s41', 's42', 's44', 's45'):
        s[m]['bc'] = dict(kieu='sau', rong=3, cay=CAYB); s[m]['hk']['loc'] = 'brightness(0.95) saturate(0.95) contrast(1.06)'
        nv(m, x=dict(ma='dan-lang-2', hd=[dict(hd='nam', vi=[5.5, -2], huong=90, cao=0.2)], co=8, mau=[0.62, 0.66, 0.72], bieucam_co=dict(blink=1)))
        hu(m, *[dict(loai='hat-linh', tam=[-5 + i * 3.4, 2.6, -2], r=2.2, cao=2.0, n=36, mau=['tim2', 'lam2'][i % 2]) for i in range(4)], *([dict(loai='qua-cau', vi=[5, 1.8, 5], r=0.07, mau=[0.8, 0.95, 1.0])] if m == 's41' else []))
    cat('s41', (0, canh([3.5, 1.9, 9.5], [-0.5, 2.2, -2], 54, [5.5, 4.6, 12.5])), (3.4, canh([-10.5, 2.6, 2.2], [-1, 1.8, -2], 50, [-10, 3.0, 3.0]))); cat('s42', (0, canh([2.8, 3.6, 3.2], [0.3, 1.8, -2], 46, [1.8, 3.4, 2.6])), (3.2, canh([0.3, 5.6, 2.4], [-1.3, 2.6, -2], 46, [-0.2, 6.0, 2.0])))
    cat('s44', (0, canh([11, 4.5, 8], [0, 2.4, -2], 52, [10.2, 4.3, 7.4]))); cat('s45', (0, canh([7, 1.2, 6.5], [-2, 2.8, -3], 56, [6.4, 1.2, 6.0])))
    nv('s43', vl=VL(TOA(**K1), TOA(3.2), TOA(6.5, head=[0.1, -0.12, 0]), TOA(10.6, handR=[-0.03, 0.98, 0.18], fingR='palm'), khong_chop=True, bieucam=[[0, dict(surprised=0.45)], [4, {'nhiu-may': 0.45}], [10.6, {'nhiu-may': 0.3}]])); ke('s43', vl(24, 1.05), CAOB, vl(-28, 1.1), NG('vl', 26, 1.4, 38, 0.15, 0.06), SAULB)
    # ---------- F ----------
    nv('s47', vl=VL(*UONG(0.1, 3.2), cam=HL(0.1), khong_chop=True, bieucam=[[0, {'angry': 0.5, 'nhiu-may': 0.5}]])); cat('s47', (0, NG('vl', -30, 1.4, 38, 0.15, 0.06)), (2.0, THAP))
    BN = lambda d=0, n=5: [dict(loai='vat-bay', ten='ngoc-gian', duong=[[1.0 - d + i * 0.1, 0.1, 1.15, 0.06 + 0.02 * i], [1.6 - d + i * 0.1, 0.5 + 0.06 * i, 0.03, 0.3 + 0.1 * (i - 2)]], co=0.25, mau=[0.6, 0.85, 1.0]) for i in range(n)]
    nv('s48', vl=VL(TOA(**K1), TOA(0.8, spine=[0.3, 0, 0], handR=[-0.04, 0.9, 0.2], fingR='palm', handL=[0.1, 0.5, 0.35], fingL='palm'), mau=[0.9, 0.93, 1.0], khong_chop=True, bieucam=[[0.6, dict(sad=0.6, aa=0.5)], [2.4, dict(sad=0.5, aa=0.1)]])); hu('s48', *BN()); cat('s48', (0, THAP), (2.3, vl(34, 1.05))); RUNG('s48', 0.9, 0.35)
    nv('s50', vl=VL(TOA(spine=[0.26, 0, 0], handR=[-0.04, 0.9, 0.2], fingR='palm', handL=[0.1, 0.5, 0.35], fingL='palm'), TOA(2.2, handR=[-0.04, 0.98, 0.16], fingR='palm'), mau=[0.9, 0.93, 1.0], khong_chop=True, bieucam=[[0, dict(surprised=0.5, sad=0.4)]])); hu('s50', *BN(0.5, 3)); cat('s50', (0, CAOB), (1.9, vl(-26, 1.0)))
    nv('s51', vl=VL(TOA(**K1), TOA(3.2), bieucam=[[0, dict(blink=1)], [3.4, {'blink': 0, 'nhiu-may': 0.35}]], nhin=[[3.6, [0.6, 1.3, 2.6]]])); cat('s51', (0, RONG), (2.9, vl(-28, 1.1)))
    # ---------- G ----------
    nv('s52', vl=VC()); hu('s52', GIOT()); cat('s52', *[(0.0 if i == 0 else round(0.1 + i * 2.1, 2), c) for i, c in enumerate([TR, SAULB, CC, NGH])]); s['s52']['chu'] = [dict(text=f'ngày {i + 1}', kieu='goc', tu=0.2 + i * 2.1, den=2.1 + i * 2.1) for i in range(4)]
    nv('s53', vl=VC(bieucam_co=dict(happy=0.2))); hu('s53', *LA(3)); cat('s53', (0, CC), (2.2, vl(26, 1.05)))
    nv('s54', vl=VC(TOA(**TC), TOA(4.5, **dict(TC, head=[0.04, 0.1, 0])), TOA(9.5, **dict(TC, handR=[-0.04, 0.74, 0.28], head=[0.1, -0.08, 0])), nhin=[[0, CV], [4.5, [2, 1.1, 1.6]], [9.5, CV]], bieucam=[[0, LANH], [8, dict(sad=0.3)]])); hu('s54', *LA(3)); ke('s54', QUAVAI, vl(-26, 1.05), CAOB, vl(28, 1.05))
    nv('s55', vl=VL(DB([0.7, -0.6], 30, **NGHI), di([0.7, -0.6], P2, 2.6, 4.4), DB(P2, 95, 4.4, head=[0.1, 0, 0]), DB(P2, 60, 6.6, handR=[-0.15, 1.02, 0.3], fingR='nam'), bieucam=[[0, dict(sad=0.25)], [3.5, {'nhiu-may': 0.4}], [6.6, {'angry': 0.3, 'happy': 0.2}]])); ke('s55', canh([1.5, 1.3, 1.3], [0.6, 1.15, -0.6], 42, [1.4, 1.3, 1.25]), canh([1.5, 1.6, 1.5], [-0.4, 1.15, 0.4], 46, [1.35, 1.6, 1.6]), M('vl', 26, 1.05, 33), M('vl', -28, 1.15, 34))
    nv('s56', vl=VL(DB(P2, 60), DB(P2, 120, 1.0, head=[0.12, 0, 0]), di(P2, [0, 0], 4.2, 5.6), TOA(6.2), bieucam=[[0, {'nhiu-may': 0.4}], [5, dict(sad=0.35)], [8, dict(blink=1)]])); ke('s56', M('vl', -26, 1.05, 33), canh([1.4, 1.5, 1.7], [-0.3, 1.1, 0.35], 46, [1.3, 1.5, 1.8]), TR)
    # ---------- H: vỏ kiếm ----------
    KV = [0.72, 0.7, 0.42]; VKR = [0, 1.05, 1.5708]; VK = lambda **k: dict({'loai': 'vat', 'ten': 'vo-kiem', 'vi': KV, 'rot': [0, 0, 1.5708], 'co': 0.9}, **k)
    CK = canh([1.5, 1.15, 1.3], [0.6, 0.78, 0.36], 38, [1.38, 1.1, 1.18]); CKN = canh([-0.35, 1.25, 1.35], [0.45, 0.82, 0.25], 42, [-0.25, 1.25, 1.3]); HK = canh([1.75, 1.05, 1.35], [0.2, 0.88, 0.1], 42, [1.6, 1.05, 1.25]); QV2 = canh([-0.5, 1.35, 0.15], [0.7, 0.88, 0.36], 44, [-0.44, 1.32, 0.18])
    N_ = [[0, KV]]; HAT = dict(elbowR=EL, elbowL=[0.25, -0.8, -0.05], handR=[-0.14, 0.7, 0.3], handL=[0.14, 0.68, 0.3], fingR='palm', fingL='palm'); KET = dict(elbowR=EL, elbowL=[0.25, -0.8, -0.05], handR=[-0.05, 0.92, 0.26], handL=[0.05, 0.9, 0.26], fingR='chi', fingL='chi')
    nv('s57', vl=VL(TOA(), TOA(0.3, handR=[-0.1, 0.64, 0.22], fingR='palm'), TOA(1.4, **HAT), nhin=[[0.6, KV]])); hu('s57', dict(loai='vat-bay', ten='vo-kiem', duong=[[0.5, 0.15, 0.7, 0.15], [1.4, *KV]], co=0.9, den=1.4, cung=0.15), VK(tu=1.4)); cat('s57', (0, HK), (2.0, CK))
    nv('s58', vl=VL(TOA(**HAT), TOA(6, **dict(HAT, head=[0.1, 0.08, 0])), TOA(12, handR=[-0.06, 0.98, 0.2], fingR='relax'), nhin=N_, bieucam=[[0, LANH], [12, {'nhiu-may': 0.35}]])); hu('s58', VK()); ke('s58', CK, vl(26, 1.1), QV2, HK, vl(-28, 1.1), CKN)
    nv('s59', vl=VL(TOA(), TOA(5, head=[0.1, -0.1, 0]), TOA(11, handR=[-0.14, 0.7, 0.28], fingR='palm'), TOA(17, head=[0.04, 0.12, 0]), TOA(21.5, head=[0.14, 0, 0]), nhin=[[0, KV], [5, [2, 1.0, 2]], [11, KV], [17, [2, 1.1, 0.5]], [21.5, KV]], bieucam=[[0, LANH], [5, {'nhiu-may': 0.35}], [15, dict(happy=0.15)], [21.5, dict(sad=0.3)]])); hu('s59', VK()); ke('s59', HK, vl(-26, 1.05), CAOB, vl(28, 1.15), QV2, SAULB, vl(24, 1.0))
    TTT = lambda *pha, vi='hong', **k: dict({'loai': 'than-trong', 'nv': 'vl', 'vi': vi, 'pha': [list(p) for p in pha]}, **k)
    nv('s60', vl=VL(TOA(), TOA(6.5, handR=[0.0, 0.72, 0.2], fingR='palm'), TOA(13, head=[0.08, 0.1, 0]), TOA(20, **KET), nhin=[[0, KV], [6, [2, 1, 1.3]], [20, KV]], bieucam=[[0, LANH], [6.5, {'nhiu-may': 0.35}], [20, {'angry': 0.3}]])); hu('s60', VK()); ke('s60', vl(26, 1.1), NGH, NG('vl', 20, 1.45, 40, 0.1, -0.02), vl(-28, 1.05), CAOB, HK, vl(30, 1.05))
    XV = [dict(loai='vat-bay', ten='vo-kiem', duong=[[0, *KV], [5, *KV]], co=0.9, cung=0), dict(loai='hat-linh', tam=KV, r=0.35, cao=0.15, n=30, mau='lam2')]
    nv('s61', vl=VL(TOA(), TOA(0.4, head=[-0.08, 0, 0], **KET), nhin=N_, bieucam=[[0.5, dict(aa=0.5)], [1.8, dict(aa=0)]])); hu('s61', VK(), dict(loai='phun-khi', nv='vl', den_vi=KV, tu=0.6, den=1.7, mau=[0.4, 0.7, 1.0], day=0.025), dict(loai='suong', vi=KV, tu=1.4), dict(loai='hat-linh', tam=KV, r=0.3, cao=0.12, n=30, mau='lam2', tu=1.4)); cat('s61', (0, vl(-32, 1.2, 35)), (1.9, CK))
    nv('s62', vl=VL(TOA(**dict(KET, handL=[0.2, 0.66, 0.2], fingL='relax')), nhin=N_)); hu('s62', *XV, dict(loai='kim-giao', tam=KV, r=0.4, toc=0.5, mau=[0.45, 0.75, 1.0])); cat('s62', (0, CK), (2.6, HK))
    nv('s63', vl=VL(TOA(**KET), *[TOA(0.6 + i * 0.7, **dict(KET, handR=[-0.08, 0.92 + 0.05 * (i % 2), 0.38 - 0.06 * (i % 2)])) for i in range(6)], nhin=N_, bieucam_co={'angry': 0.3, 'nhiu-may': 0.4})); hu('s63', *XV, *[dict(loai='phun-khi', tu_vi=[0.28, 0.93, 0.17 + 0.05 * ((i % 3) - 1)], den_vi=KV, tu=0.3 + i * 0.3, den=0.55 + i * 0.3, mau=[0.45, 0.75, 1.0], day=0.006) for i in range(15)], *[loe(KV, 0.5 + i * 0.6, 'lam2', 0.06) for i in range(7)]); cat('s63', (0, HK), (1.8, QV2), (3.4, vl(-28, 1.05)))
    nv('s64', vl=VL(*UONG(0.5, 3.4), cam=HL(0.5), nhin=[], bieucam_co={'nhiu-may': 0.5, 'sad': 0.3})); hu('s64', *XV[:1], dict(loai='hat-linh', tam=[0.1, 1.15, 0.06], r=0.1, cao=0.25, n=10, mau='trang')); cat('s64', (0, TR), (1.7, vl(30, 1.15)))
    PT = lambda tu=1.0: dict(loai='phap-tran', vi=KV, co=0.2, mau='lam', tu=tu, dung=[0.87, 0.5], xoay=0.3, sang=0.35)
    nv('s65', vl=VL(TOA(**KET), nhin=N_, bieucam=[[1.4, dict(surprised=0.35)]])); hu('s65', *XV, PT()); cat('s65', (0, CK), (2.8, HK))
    nv('s66', vl=VL(TOA(**HAT), TOA(6), TOA(12, handR=[-0.14, 0.7, 0.28], fingR='palm'), TOA(18, head=[0.1, 0.08, 0]), nhin=N_, bieucam=[[0, dict(happy=0.25)], [7, LANH], [14, {'nhiu-may': 0.35}]])); hu('s66', VK(), PT(-3)); ke('s66', QV2, vl(26, 1.1), CK, vl(-28, 1.05), CAOB, HK); s['s66']['chu'] = [dict(text='5000 đạo → 1000 đạo', kieu='goc', tu=6.0, den=12.5)]
    nv('s67', vl=VL(TOA(handR=[0.02, 0.7, 0.2], fingR='chi'), TOA(1.6, handR=[0.02, 0.96, 0.2], fingR='chi'), mau=[0.88, 0.93, 1.0], nhin=[], bieucam=[[0.6, {'sad': 0.5, 'nhiu-may': 0.6}]])); hu('s67', VK(), PT(-3), TTT((0, 'tinh-the', dict(r=0.09))), TTT((2.0, 'xuc-tu', dict(r=0.08)), vi='nguc', tu=2.0)); cat('s67', (0, NG('vl', 14, 1.6, 42, 0.1, -0.02)), (2.8, vl(-28, 1.05)))
    HV = [0.3, 0.98, 0.18]
    nv('s68', vl=VL(TOA(**HAT), mau=[0.92, 0.94, 0.98], nhin=[[0.8, HV]], bieucam=[[0.4, dict(aa=0.7)], [1.8, dict(aa=0.1, sad=0.3)]])); hu('s68', VK(), PT(-3), dict(loai='qua-cau', duong=[[0.6, 0.09, 1.13, 0.05], [1.6, *HV]], r=0.035, mau=[0.3, 0.75, 1.0], tu=0.6), dict(loai='hat-linh', tam=HV, r=0.08, cao=0.05, n=14, mau='lam2', tu=1.4)); cat('s68', (0, vl(-50, 1.1, 34)), (2.0, HK))
    nv('s69', vl=VL(TOA(handR=[-0.05, 0.98, 0.26], fingR='chi'), mau=[0.9, 0.92, 0.96], nhin=[[0, HV]], bieucam_co={'sad': 0.4, 'nhiu-may': 0.5})); hu('s69', VK(), PT(-3), dict(loai='qua-cau', vi=HV, r=0.035, mau=[0.3, 0.75, 1.0], den=2.2), dict(loai='hat-linh', tam=HV, r=0.07, cao=0.05, n=24, mau='lam', tu=2.0)); cat('s69', (0, vl(-32, 1.1, 34)), (2.4, CKN))
    nv('s70', vl=VL(TOA(handR=[-0.05, 0.95, 0.34], fingR='chi'), mau=[0.9, 0.92, 0.96], nhin=N_, bieucam_co={'angry': 0.3, 'nhiu-may': 0.4})); hu('s70', VK(), PT(-3), dict(loai='phun-khi', tu_vi=HV, den_vi=KV, tu=0.2, den=4.8, mau=[0.3, 0.7, 1.0], day=0.01), dict(loai='hat-linh', tam=KV, r=0.3, cao=0.15, n=40, mau='lam2', tu=1.2)); cat('s70', (0, CK), (2.3, HK))
    for m in ('s11', 's13', 's14', 's16', 's18', 's52', 's53', 's54'): s[m]['hu'].append(HCV())
    for m in DUONG:
        for h in s[m]['hu']:
            if h['loai'] == 'khoi': h.update(mau=[0.42, 0.5, 0.62], a=round(h.get('a', 0.4) * 0.45, 2))
    s['s01']['bc'] = dict(may7=True, dau=[-9, 4.3], ho=-9, hinh_chau=[4.3, 99]); cat('s01', (0, canh([5, 14, 24], [0, 105, -16], 66, [5, 12, 27])), (4.4, canh([0, 50, 34], [0, 138, -12], 52, [0, 52, 30])))
    for m in BANG: s[m]['hk']['loc'] = 'brightness(1.05) saturate(0.8)' if m != 's02' else 'brightness(0)'; s[m]['hu'] = s[m]['hu'] + [LO([-0.9, 0, -1.5], 0.7, 0.5, 9)]
    s['s30']['hk']['loc'] = 'brightness(0.95) saturate(0.7) contrast(1.1)'
