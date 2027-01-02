# Sửa của Mac sau khi soát nháp 02/01/2027 (_viet.py gọi sau cùng).
import math
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def hd(ma, nv, *L): s[ma]['nv'][nv]['hd'] = list(L)
    def dung(vi, h, **k): return dict(hd='dung', vi=vi, huong=h, tay='buong', **k)
    def di(a, b, t0, t1, **k): return dict(hd='di', tu=a, den=b, t0=t0, t1=t1, **k)
    def tt(vi, h, t0=None, cao=None, **p):
        d = dict(hd='tu-the', vi=vi, huong=h, p=p); d.update({'t0': t0} if t0 is not None else {}); d.update({'cao': cao} if cao is not None else {}); return d
    TAY = dict(handR=[-0.06, 0.98, 0.3], handL=[0.2, 0.8, 0.08], fingR='chi', fingL='relax'); UONG = dict(handR=[-0.03, 1.14, 0.25], handL=[0.2, 0.8, 0.08], fingR='cam', head=[-0.12, 0, 0])
    def bay(D, lech=-25, p=TAY): return dict(hd='dung-kiem', duong=D, lech=lech, p=dict(p))
    def huong(h): # hướng mặt của hành động (độ)
        if h['hd'] != 'dung-kiem': return h.get('huong', 0), h.get('vi') or [h['ghe'][0], h['ghe'][2]], h.get('cao', 0) or 0
        D = h['duong']; a = next(((q, r) for q, r in zip(D, D[1:]) if abs(q[1] - r[1]) + abs(q[3] - r[3]) > 0.05), (D[0], D[-1])); m = [(D[0][i] + D[-1][i]) / 2 for i in (1, 2, 3)]
        return math.degrees(math.atan2(a[1][1] - a[0][1], a[1][3] - a[0][3])) + h.get('lech', 0), [m[0], m[2]], m[1]
    def can(ma, nv, goc, xa=1.05, fov=30, lech=-0.06, cao=0, t1=None):
        L = lambda x: (dict(nv=nv, bo='dau', goc=goc, xa=x, cao=cao), dict(nv=nv, bo='dau', lech=[0, lech, 0])); v, n = L(xa); may(ma, (0, v, n, fov))
        if t1: v, n = L(xa * 0.88); s[ma]['may'].append(dict(t=t1, vi=v, nhin=n, fov=fov))
        o = s[ma]['nv'][nv]; h = o['hd'][0]; g, p, c = huong(h); a = math.radians(g + goc * 0.4); o['nhin'] = [[0, [p[0] + math.sin(a) * 9, c + (1.1 if h['hd'] in ('ngoi', 'toa-thien') else 1.42), p[1] + math.cos(a) * 9]]]
    def hu(ma, *L, giu=()): s[ma]['hu'] = [h for h in s[ma].get('hu', []) if h['loai'] in giu] + list(L)
    def PK(duong, **k): return dict(dict(loai='phi-kiem-la', duong=duong, mau=[[0, 'luc']], sang=0.25), **k)
    def loc(ma, v): s[ma]['hk'] = dict(s[ma].get('hk') or {}, loc=v)
    def bo_cam(ma, nv, *ten): s[ma]['nv'][nv]['cam'] = [c for c in s[ma]['nv'][nv].get('cam', []) if c[0] not in ten]
    def nv(ma, **k): s[ma]['nv'] = k
    def loe(vi, tu, mau='do', co=0.3): return dict(loai='loe-diem', vi=vi, tu=tu, mau=mau, co=co)
    def KHI(a, b, tu, den=None, mau=(0.5, 0.8, 1.0), day=0.05, xoan=2): return dict(loai='phun-khi', tu_vi=a, den_vi=b, tu=tu, den=den if den is not None else 99, mau=list(mau), day=day, xoan=xoan)
    def W(vi, h, x, y, z): a = math.radians(h); return [vi[0] + x * math.cos(a) + z * math.sin(a), y, vi[1] - x * math.sin(a) + z * math.cos(a)]  # điểm theo hệ người (x: bên trái người, z: trước mặt)
    def mat(goc, xa=1.0, fov=30, lech=-0.06, cao=0): return dict(vi=dict(nv='vl', bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv='vl', bo='dau', lech=[0, lech, 0]), fov=fov)
    def canh(v, n, fov=48, v2=None, n2=None):
        d = dict(vi=v, nhin=n, fov=fov)
        if v2: d['den'] = dict(vi=v2, nhin=n2 or n, fov=fov)
        return d
    def cat(ma, *L): s[ma]['may'] = [dict(d, t=t) for t, d in L]; s[ma]['cuu_khung'] = False
    VL27 = 'vuong-lam-27t-truc-co'; CHAU = ['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]
    def VL(*h, **k): return dict(dict(ma=VL27, hd=list(h), cam=[CHAU], khong_chop=False), **k)
    def THU(ten, duong, lich='di', dai=0.9, **p): return dict(loai='thu', ten=ten, vi=duong[0][1:], duong=duong, lich=lich if isinstance(lich, list) else [[0, lich, p]], dai=dai)
    def CAU(mau=(1, 0.25, 0.2), r=0.07, **k): return dict({'loai': 'qua-cau', 'r': r, 'mau': list(mau), 'roi': 0.6}, **k)
    DEM = 'saturate(0.95) brightness(1.14)'
    for x in S:
        h = x.setdefault('hk', {}); x.setdefault('hu', []); h.pop('va', None)
        if x['boicanh'] == 'phe-tich' and x.get('gio') in ('dem', 'trang-dem'): h['loc'] = DEM
    # D — toạ thiền
    N = lambda p=None, mo=False, **k: dict(dict(hd='toa-thien', vi=[0, 0], huong=180, mo_mat=mo, p=p), **k)
    NV = lambda *h, **k: VL(*(h or [N()]), **dict(dict(bieucam_co={}), **k)); DUOI = [0, 0.4, -0.36]
    def truoc(x=-1.7, y=1.0, z=-2.3, fov=40, ny=0.72): return canh([x, y, z], [0, ny, -0.05], fov, [x * 0.9, y, z * 0.9])
    def xa_(x=3.0, y=1.5, z=-3.8, fov=46): return canh([x, y, z], [0, 1.0, 0.6], fov, [x * 0.92, y, z * 0.92])
    HK = lambda tu=0.3, n=5: [KHI([math.cos(i * 1.256 + 0.4) * 2.6, 0.25, math.sin(i * 1.256 + 0.4) * 2.6], DUOI, tu + i * 0.15, None, (0.55, 0.8, 1.0), 0.035, 1.5) for i in range(n)]
    def matq(goc, xa=1.1, fov=31, lech=-0.06, cao=0): return dict(vi=dict(nv='qn', bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv='qn', bo='dau', lech=[0, lech, 0]), fov=fov)
    QNd = lambda *h, **k: dict(dict(ma='lam-phu-quai-nhan', hd=list(h), bieucam_co=dict(angry=0.5)), **k)
    KY = lambda tu=0, den=None, mau=(0.75, 0.9, 1.0): [dict(loai='gan-xanh', nv='qn', tu=tu, mau=list(mau), **({'den': den} if den else {})), dict(loai='hao-quang', nv='qn', tu=tu, mau='lam', den=den or tu + 0.6)]
    PKL = lambda duong, mau='luc', **k: dict(dict(loai='phi-kiem-la', duong=duong, mau=mau if isinstance(mau, list) else [[0, mau]], co=0.7, sang=0.2), **k)
    for x in S: x['hu'] = [h for h in x['hu'] if h['loai'] not in ('hoi-nuoc', 'suong-den')]
    DA = lambda: [dict(loai='vat', ten='tang-da', vi=[round(math.cos(i * 0.8) * 2.2, 2), 0.1, round(math.sin(i * 0.8) * 2.2, 2)], co=0.35) for i in range(8)]
    MU = lambda tu=-5, **k: dict(dict(loai='man-sang', vi=[0, 0, 0], r=3.0, tu=tu, mau=0xb0b8c0), **k)
    BINH = ['binh-su', 'rightHand', {}]; UNGB = dict(handR=[-0.03, 0.88, 0.19], handL=[0.06, 0.52, 0.22], fingR='cam', fingL='relax', head=[-0.2, 0, 0]); QU = dict(handR=[-0.06, 0.66, 0.28], handL=[0.06, 0.62, 0.26], fingR='chi', fingL='chi')
    XAC = [[0.6, 4.4], [-0.5, 4.8]]; XACH = lambda: [dict(loai='thu', ten='soi', vi=[x, 0, z], huong=40, lich=[[0, 'rinh', dict(toc=0)]], dai=0.9) for x, z in XAC]
    SUONG = lambda: dict(loai='hat-linh', tam=[0, 0.95, -0.1], r=0.25, cao=0.2, n=30, mau='trang')
    TREN = lambda x, y, z, fov=50, ny=0.8: canh([x, y, z], [0, ny, 0], fov, [x * 0.94, y * 0.98, z * 0.94])
    # A, B
    nv('s01', vl=NV(N())); cat('s01', (0, mat(24, 1.05, 30))); loc('s01', 'sepia(0.3) brightness(1.15)')
    nv('s03', vl=NV(N(dict(handR=[-0.05, 0.76, 0.34], handL=[0.06, 0.52, 0.22], fingR='palm', fingL='relax', head=[0.2, 0, 0]), True))); cat('s03', (0, mat(-24, 1.2, 33, -0.14)))
    s['s04'].update(boicanh='phe-tich', gio='dem', bc=dict(han=1.0)); s['s04']['hk'] = dict(loc=DEM); HONV = dict(ma=VL27, hon=[0.5, 0.75, 1.0], hon_mo=0.55, hd=[dict(hd='dung', vi=[300, 300], huong=180), dict(hd='toa-thien', vi=[0, 0.25], huong=180, cao=0.5, t0=6.6)])
    nv('s04', vl=NV(N(), mau=[0.82, 0.88, 1.0]), h=HONV); hu('s04', *DA(), *HK(0.3), SUONG(), loe([0, 1.0, 0.1], 6.6, 'lam2', 0.9)); cat('s04', (0, xa_(-2.8, 1.25, -3.4)), (4.0, mat(24, 1.0, 30)), (6.4, truoc(1.5, 1.05, -2.9, 44, 0.95)))
    nv('s05', vl=NV(N(None, True))); cat('s05', (0, mat(-25, 1.0, 30)), (5.0, xa_(2.8, 1.3, -3.4)), (9.8, mat(25, 1.05, 30)))
    # C
    for ma, v in (('s06a', (3.9, 2.1, -4.6)), ('s06b', (-4.4, 2.7, -3.6)), ('s06c', (0.9, 1.4, -5.0)), ('s10b', (-3.6, 1.7, -4.4))): hu(ma, *DA(), MU()); nv(ma, vl=NV(N())); cat(ma, (0, TREN(*v)))
    GIOT = [0.06, 0.52, -0.34]; CHT = ['hat-chau-la', 'rightHand', {}]
    nv('s07', vl=NV(N(dict(handR=[-0.06, 0.68, 0.34], handL=[0.06, 0.52, 0.22], fingR='palm', fingL='relax', head=[0.3, 0, 0]), True), cam=[CHT], bieucam_co=dict(blink=0.3))); hu('s07', *DA(), dict(loai='suong', vi=GIOT, tu=0.6)); cat('s07', (0, mat(-26, 1.3, 36, -0.2)), (2.4, canh([-0.45, 0.95, -1.2], [0.05, 0.56, -0.28], 34, [-0.38, 0.9, -1.1])))
    nv('s08', vl=NV(N(dict(handR=[-0.02, 0.8, 0.34], handL=[0.04, 0.6, 0.34], fingR='om', fingL='cam', head=[0.3, 0, 0]), True), cam=[CHT, ['binh-su', 'leftHand', {}]], bieucam_co=dict(blink=0.3))); hu('s08', *DA(), dict(loai='hat-linh', tam=[0.0, 0.48, -0.34], r=0.05, cao=0.1, n=14, mau='lam2')); cat('s08', (0, canh([-0.8, 1.0, -1.5], [0, 0.62, -0.2], 40, [-0.7, 0.95, -1.4])), (4.0, xa_(2.8, 1.3, -3.4)))
    nv('s09', vl=NV(N(UNGB, True), N(QU, t0=2.8), cam=[CHAU, BINH])); cat('s09', (0, mat(-28, 1.15, 33, -0.1)), (3.8, truoc(1.6, 1.0, -2.3)), (7.6, mat(25, 1.05, 30)))
    nv('s10a', vl=NV(N(UNGB, True, huong=0), cam=[CHAU, BINH])); cat('s10a', (0, canh([1.5, 1.1, 2.6], [0, 0.75, 0], 42, [1.35, 1.05, 2.35])), (3.8, mat(-24, 1.15, 33, -0.1)))
    nv('s11', vl=NV(N(), mau=[0.8, 0.88, 1.0])); hu('s11', *DA(), *HK(0), SUONG()); cat('s11', (0, mat(20, 1.0, 30)), (2.8, truoc(-1.5, 0.95, -2.1)))
    # D
    nv('s12', vl=NV(N(), bieucam=[[0.4, dict(blink=0, relaxed=0)]])); cat('s12', (0, mat(-25, 1.05, 30)))
    nv('s13', vl=NV(N(None, True), nhin=[[0.4, [2.6, 0.5, -2.6]]], bieucam_co=dict(surprised=0.25))); cat('s13', (0, mat(24, 1.05, 30)))
    hu('s14', *DA(), MU(-5, khu=0.6)); nv('s14', vl=VL(tt([0, 0.5], 0, **dict(TAY, handR=[-0.24, 1.15, 0.42], fingR='palm')), di([0, 0.5], [0, 3.6], 1.0, 3.2))); cat('s14', (0, canh([2.6, 1.6, 6.4], [0, 1.0, 1.4], 48, [2.4, 1.55, 6.9], [0, 1.0, 2.6])))
    VET = [dict(loai='vet-nut', vi=[0.5 - i * 0.5, 0.02, 3.0], huong=180 - 4 * i, dai=9, tu=-5, toc=1) for i in range(3)]
    hu('s15', *VET); nv('s15', vl=VL(dung([0.9, 3.4], -165), nhin=[[0, [-0.3, 0, 0]]])); cat('s15', (0, canh([2.6, 1.6, 6.2], [0, 0.7, 0.2], 48, [2.3, 1.5, 5.8])), (4.4, canh([-1.4, 0.6, 3.4], [0.0, 0.1, -2.5], 50, [-1.3, 0.6, 2.4])))
    nv('s16', vl=VL(dung([0, 3.6], 180), bieucam_co=dict(surprised=0.25, angry=0.25))); cat('s16', (0, mat(-25, 0.95, 29)))
    cat('s17', (0, canh([3.4, 1.9, 4.6], [0, 0.85, 0], 50, [3.1, 1.8, 4.2])))
    nv('s18', vl=VL(bay([[0, 0, 0.5, 13], [2.6, 0, 0.3, 5.9], [4, 0, 0.3, 5.9]], 15))); hu('s18', *DA(), *[THU('soi', [[0, x, 1.1, z + 8.2], [2.6, x, 0.55, z + 0.6], [3.1, x, 0, z]], [[0, 'rinh', dict(toc=0)]], 0.9) for x, z in XAC]); cat('s18', (0, canh([2.7, 1.3, 1.9], [0, 1.2, 8], 50, [2.5, 1.25, 2.2], [0, 0.8, 5])))
    hu('s19', *DA(), *XACH(), MU(0.7), loe([0.05, 1.2, 1.05], 0.6, 'lam2', 0.3)); nv('s19', vl=VL(tt([0, 0.6], 0, **TAY))); cat('s19', (0, canh([4.2, 1.8, 6.6], [0, 0.95, 1.2], 50, [4.5, 1.9, 7.0]))); s['s19']['cham'] = None
    HD = lambda: DA() + [MU()] + XACH()
    nv('s20', vl=NV(N(UNGB, True), N(QU, True, t0=2.4), cam=[CHAU, BINH], bieucam_co=dict(angry=0.3))); hu('s20', *DA(), MU()); cat('s20', (0, mat(-28, 1.15, 33, -0.1))); loc('s20', 'brightness(1.05)')
    # E — rình: Vương Lâm ngồi quay về phía mồi (+z)
    nv('s21', vl=NV(N(None, True, huong=0))); hu('s21', *HD(), dict(loai='than-thuc', vi=[0, 0.9, 0], r=8, tu=0.4)); cat('s21', (0, canh([-1.5, 1.5, -2.3], [0.2, 0.6, 4], 48, [-1.4, 1.45, -2.0])))
    hu('s22', *DA(), *XACH(), dict(loai='hat-linh', tam=[0, 0.3, 4.6], r=0.8, cao=0.3, n=30, mau='trang')); cat('s22', (0, canh([1.9, 0.75, 7.2], [0, 0.35, 4.5], 42, [1.7, 0.7, 6.9])))
    cat('s23', (0, canh([2.2, 1.5, 7], [-0.5, 2.2, -4], 52, [1.4, 1.5, 5.6]))); loc('s23', 'brightness(1.5) saturate(1.05)')
    nv('s24', vl=NV(N(None, False, huong=0), bieucam=[[1.6, dict(blink=0, relaxed=0, angry=0.4, happy=0.1)]])); hu('s24', *DA(), MU()); cat('s24', (0, mat(-24, 1.05, 30)))
    AN = dict(hd='dung', vi=[300, 300], huong=0)
    nv('s25', qn=QNd(dict(hd='dung-kiem', duong=[[0.5, -6, 0, 10], [1.0, 0, 0, 5.3], [1.3, 0.3, 0, 5.1], [1.9, 7, 0, 9]], lech=0, p=dict(spine=[0.3, 0, 0], handR=[-0.3, 0.8, 0.4], handL=[0.3, 0.8, 0.4], fingR='om', fingL='om')), dict(AN, t0=1.9)))
    hu('s25', *DA(), *[THU('soi', [[0, x, 0, z], [1.25, x, 0, z], [1.9, 7, 0.8, 9], [1.91, 300, 0, 300]], [[0, 'rinh', dict(toc=0)]], 0.9) for x, z in XAC], KHI([-4, 0.8, 8], [0, 0.8, 5], 0.6, 1.4, day=0.05, xoan=1), KHI([0, 0.8, 5], [6, 0.9, 8.6], 1.2, 2.0, day=0.05, xoan=1)); cat('s25', (0, canh([2.3, 1.2, 9.6], [0, 0.8, 4.4], 48, [2.2, 1.15, 9.3])))
    nv('s26', qn=QNd(tt([0, 4.6], 180, spine=[0.25, 0, 0], handR=[-0.26, 0.86, 0.34], handL=[0.26, 0.86, 0.34], fingR='om', fingL='om'), khong_chop=True)); cat('s26', (0, matq(-24, 1.75, 38, -0.28)), (3.6, matq(22, 1.0, 30))); loc('s26', DEM)
    hu('s27', *DA(), MU()); nv('s27', qn=QNd(dung([0, 4.4], 180), dict(hd='dung-kiem', t0=1.4, duong=[[1.4, 0, 0, 4.4], [2.1, 3.9, 0, 1.5], [2.7, 2.6, 0, -3.3], [3.4, -3.4, 0, -2.4], [4.0, -3.6, 0, 2.2]], lech=0, p=dict(spine=[0.25, 0, 0])), bieucam_co=dict(surprised=0.3)), vl=NV(N(None, True, huong=0))); cat('s27', (0, canh([4.4, 2.0, 8.2], [0, 0.9, 1.4], 52, [4.2, 1.95, 7.8])))
    nv('s28', qn=QNd(dung([0, 4.4], 180), bieucam=[[0.4, dict(happy=0.2, surprised=0.35)]])); cat('s28', (0, matq(-23, 1.05, 31)))
    # F — giao chiến
    F1, F2 = [0, 1.6], [0, 3.0]
    nv('s29', vl=VL(dung(F1, 180), tt(F1, 180, t0=0.3, **TAY), bieucam_co=dict(angry=0.4))); hu('s29', *DA(), MU(), loe([0.06, 1.0, 1.28], 0.7, 'lam2', 0.3)); cat('s29', (0, mat(26, 1.3, 35, -0.16))); s['s29']['cham'] = None
    DAM = lambda h, t0, b: tt([0, 0.2], h, t0=t0, spine=[0.15, 0, 0], handR=[-0.1, 1.15, 0.6] if b else [-0.22, 0.95, 0.15], handL=[0.1, 1.15, 0.6] if not b else [0.22, 0.95, 0.15], fingR='fist', fingL='fist')
    BAYDA = [dict(loai='vat-bay', ten='tang-da', co=0.35, duong=[[0.5 + i * 0.4, math.cos(i * 0.8) * 2.2, 0.1, math.sin(i * 0.8) * 2.2], [0.85 + i * 0.4, math.cos(i * 0.8) * 4, 1.0, math.sin(i * 0.8) * 4], [1.2 + i * 0.4, math.cos(i * 0.8) * 5.5, 0.1, math.sin(i * 0.8) * 5.5]]) for i in range(8)]
    hu('s30', MU(), *BAYDA, *[loe([math.cos(i * 0.8) * 2.2, 0.4, math.sin(i * 0.8) * 2.2], 0.5 + i * 0.4, 'lam2', 0.5) for i in range(8)]); nv('s30', qn=QNd(*[DAM(90 - i * 92, i * 0.8, i % 2 == 0) for i in range(5)], bieucam_co=dict(angry=1, aa=0.5))); cat('s30', (0, canh([3.4, 1.6, -4.4], [0, 0.85, 0], 50, [3.1, 1.5, -4.0]))); s['s30']['hk'].pop('va', None)
    nv('s31', vl=VL(dung(F1, 180), tt(F1, 180, t0=0.4, **TAY), bieucam=[[0.4, dict(aa=0.5, angry=0.5)]])); hu('s31', PKL([[0.6, 0, 1.45, 1.35], [1.0, 0.2, 1.35, 0.6], [3.0, 0.35, 1.3, 0.3]], tu=0.6), loe([0, 1.45, 1.38], 0.6, 'luc', 0.25)); cat('s31', (0, mat(-28, 1.3, 36, -0.1)))
    nv('s32', qn=QNd(tt([0, 0.2], 180, spine=[0.1, 0, 0], handR=[-0.16, 1.05, 0.28], handL=[0.16, 1.05, 0.28], fingR='fist', fingL='fist'), tt([0, 0.2], 180, t0=0.6, spine=[-0.18, 0, 0], handR=[-0.55, 1.15, 0.15], handL=[0.55, 1.15, 0.15], fingR='palm', fingL='palm'), bieucam_co=dict(angry=1, aa=0.9)))
    hu('s32', MU(-5, khu=0.9), *KY(0.5, 3.5), loe([0, 1.1, 0.1], 0.7, 'lam2', 2.4), *[dict(loai='bui-no', vi=[math.cos(i * 1.57) * 2.6, 0.3, math.sin(i * 1.57) * 2.6], tu=0.9, co=0.7) for i in range(4)]); cat('s32', (0, canh([1.9, 1.25, -3.4], [0, 1.15, 0.2], 46, [2.4, 1.3, -4.3]))); s['s32']['hk'] = dict(loc=DEM, rung=[[0.7, 0.5]])
    nv('s33', qn=QNd(dung([0, 0.4], 0), bieucam_co=dict(angry=0.9, happy=0.2)), vl=VL(dung(F2, 180))); cat('s33', (0, matq(-24, 1.15, 32)), (2.0, canh([-2.6, 1.5, 4.9], [0.1, 1.15, 1.2], 46, [-2.4, 1.45, 4.6])))
    SQ = [0, 1.2]; NG = [0, 1.28, 1.42]
    nv('s34', vl=VL(tt(F2, 180, **TAY), bieucam_co=dict(angry=0.5)), qn=QNd(di([0, 0.0], SQ, 0, 0.9), tt(SQ, 0, t0=0.9, spine=[0.25, 0, 0], handR=[-0.2, 1.05, 0.25], handL=[0.2, 1.05, 0.25], fingR='om', fingL='om'), bieucam=[[0.9, dict(aa=0.8, sad=0.6)]])); hu('s34', PKL([[0, 0.25, 1.4, 2.6], [0.5, 0.25, 1.4, 2.5], [0.9, 0, 1.28, 1.65], [3.6, 0, 1.28, 1.72]]), *KY(0.9, 2.4), loe(NG, 0.9, 'luc', 0.8), dict(loai='hat-linh', tam=NG, r=0.25, cao=0.25, n=30, mau='lam2')); cat('s34', (0, canh([2.7, 1.45, 2.1], [0, 1.15, 2.0], 50, [2.5, 1.4, 2.0]))); s['s34']['cham'] = [[0.9, 1.9, 0.5]]; s['s34']['hk'] = dict(loc=DEM, rung=[[0.9, 0.25]])
    hu('s35', *[dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.2 + i * 0.25, (i - 1) * 0.12, 0.9, 1.9], [0.75 + i * 0.25, (i - 1) * 0.28, 0.03, 2.1]], co=1.1) for i in range(3)], *[loe([(i - 1) * 0.28, 0.05, 2.1], 0.75 + i * 0.25, 'luc', 0.12) for i in range(3)]); cat('s35', (0, canh([-0.45, 0.42, 3.05], [0, 0.1, 2.0], 38, [-0.4, 0.38, 2.9])))
    nv('s36', qn=QNd(di(SQ, [0, 0.4], 0.2, 1.1, lui=True), dung([0, 0.4], 0, t0=1.1), bieucam_co=dict(surprised=0.6, sad=0.5))); hu('s36'); cat('s36', (0, matq(24, 1.1, 31)))
    VO = lambda v, **k: dict(loai='vat', ten='vo-kiem', vi=v, rot=[0, 0, 0.3], **k); AX = [0.955, 0.296]; doc = lambda v, r: [v[0] + AX[0] * r, v[1] + AX[1] * r, v[2]]
    nv('s37', vl=VL(dung(F2, 180), tt(F2, 180, t0=0.8, handR=[-0.3, 1.1, 0.35], handL=[0.2, 0.82, 0.08], fingR='palm', fingL='relax'), bieucam_co=dict(angry=0.6))); hu('s37', dict(loai='vat-bay', ten='vo-kiem', duong=[[1.0, 0.45, 0.9, 2.9], [1.7, 0.55, 1.3, 2.45], [4, 0.55, 1.34, 2.45]], co=0.8), loe([0.45, 0.95, 2.85], 1.0, 'vang', 0.35)); cat('s37', (0, mat(-27, 1.45, 38, -0.14)))
    V8 = [0.3, 1.45, 2.3]; nv('s38', vl=VL(tt(F2, 180, **TAY), bieucam_co=dict(angry=0.6))); hu('s38', VO(V8), PKL([[0, *doc(V8, 1.5)], [0.9, *doc(V8, 0.15)], [2.6, *doc(V8, 0.12)], [3.1, *doc(V8, -1.0)], [4.6, *doc(V8, -1.15)]], [[0, 'luc'], [1.4, 'lam'], [2.1, 'den']], run=[[0.9, 2.6]]), loe(V8, 1.5, 'tim', 0.5), loe(V8, 2.3, 'tim', 0.7)); cat('s38', (0, canh([0.75, 1.55, 0.9], [0.1, 1.45, 2.5], 44, [0.55, 1.52, 1.0]))); s['s38']['cham'] = None
    VG = [0, -3.4]; NQ = [0, 1.25, 0.62]
    hu('s39', PKL([[0, 0.3, 1.45, 2.4], [0.5, *NQ], [1.6, VG[0], 0.9, VG[1] + 0.45], [3.6, VG[0], 0.85, VG[1] + 0.4]], 'den'), *[loe(NQ, t, 'tim', c) for t, c in ((0.5, 1.2), (0.68, 0.9), (0.86, 0.9))], *KY(0.5, 2.5), dict(loai='bui-no', vi=[VG[0], 0.2, VG[1]], tu=1.8, co=0.9)); cat('s39', (0, canh([3.0, 1.45, 1.7], [0, 1.05, -0.9], 52, [3.0, 1.45, 0.9], [0, 0.85, -2.6]))); s['s39']['hk'] = dict(loc=DEM, rung=[[0.5, 0.4], [1.8, 0.25]]); s['s39']['cham'] = [[0.5, 1.5, 0.5]]
    KD_ = lambda m='den': PKL([[0, VG[0], 0.9, VG[1] + 0.4]], m, run=[[0, 9]]); QQ = lambda **k: QNd(dict(hd='quy', vi=VG, huong=0), **k); LINH = lambda: dict(loai='hat-linh', tam=[VG[0], 0.95, VG[1] + 0.35], r=0.2, cao=0.2, n=24, mau='lam2')
    nv('s40', qn=QQ(bieucam_co=dict(sad=0.7, angry=0.6))); hu('s40', KD_(), LINH()); cat('s40', (0, canh([-1.5, 1.2, -1.5], [0, 0.95, -3.3], 40, [-1.35, 1.15, -1.7])))
    nv('s41', vl=VL(tt(F2, 180, **TAY), bieucam_co=dict(surprised=0.25, angry=0.5)), qn=QQ()); hu('s41', KD_(), *KY(3.9, 7.4)); cat('s41', (0, mat(-25, 1.05, 31)), (3.8, canh([1.4, 1.25, -1.3], [0, 0.98, -3.4], 40, [1.2, 1.2, -1.5])))
    BUA = lambda **k: ['bua-vang', 'rightHand', dict(k)]
    nv('s42', vl=VL(tt(F2, 180, handR=[-0.12, 1.12, 0.36], handL=[0.2, 0.82, 0.08], fingR='cam', fingL='relax'), di(F2, [0, 0.9], 1.5, 3.0), cam=[CHAU, BUA()], bieucam_co=dict(angry=0.5))); cat('s42', (0, mat(27, 1.3, 35, -0.16)))
    nv('s43', qn=QQ(bieucam_co=dict(angry=1, aa=0.6))); hu('s43', KD_(), LINH(), *KY(0.4, 4.4)); cat('s43', (0, canh([1.5, 1.15, -1.5], [0, 0.95, -3.35], 42, [1.3, 1.1, -1.7]))); s['s43']['cham'] = None
    G = [0, 0.6]; TB = [0.1, 1.15, 0.16]
    nv('s44', vl=VL(tt(G, 180, handR=[-0.1, 1.15, 0.46], handL=[0.2, 0.82, 0.08], fingR='cam', fingL='relax'), cam=[CHAU, BUA(den=0.9)], bieucam=[[0.3, dict(aa=0.5, angry=0.6)]])); hu('s44', loe(TB, 0.9, 'do', 0.7), KHI(TB, [0, 1.0, -3.0], 1.0, 2.4, (1, 0.35, 0.15), 0.07, 2)); cat('s44', (0, canh([1.9, 1.45, -1.3], [0.05, 1.25, 0.3], 42, [1.7, 1.4, -1.1]))); s['s44']['cham'] = None; s['s44']['hk'] = dict(loc=DEM, rung=[[1.0, 0.2]])
    nv('s45', qn=QQ(bieucam_co=dict(aa=1, sad=1))); hu('s45', KD_(), KHI([0, 1.1, 0], [0, 1.0, -3.05], 0, 0.7, (1, 0.35, 0.15), 0.07, 2), loe([0, 1.0, -3.0], 0.3, 'do', 1.6), loe([0, 1.0, -3.0], 0.45, 'vang', 1.0), dict(loai='bui-no', vi=[0, 0.3, -3.5], tu=0.4, co=1.0), LINH()); cat('s45', (0, canh([-1.9, 1.3, -1.0], [0, 0.95, -3.3], 46, [-2.1, 1.35, -0.7]))); s['s45']['hk'] = dict(loc=DEM, rung=[[0.3, 0.4]])
    nv('s46', vl=VL(dung(G, 180), bieucam_co=dict(angry=0.5, surprised=0.15))); hu('s46', PKL([[0, 0.1, 1.0, -2.6], [1.2, 0.45, 1.5, 0.1], [3, 0.45, 1.52, 0.15]], 'den')); cat('s46', (0, mat(-25, 1.05, 31)))
    nv('s47', qn=QNd(dict(hd='quy', vi=VG, huong=0), tt(VG, 0, t0=0.7, handR=[-0.12, 1.12, 0.34], handL=[0.2, 0.85, 0.1], fingR='cam', fingL='relax'), cam=[BUA(tu=0.7, den=1.5)], bieucam=[[0, dict(sad=0.6)], [1.6, dict(angry=0.8)]])); hu('s47', dict(loai='vat-bay', ten='bua-vang', duong=[[1.5, -0.12, 1.15, -3.0], [3.0, -0.35, 0.05, -2.7]], co=1.1, tu=1.5), dict(loai='hat-linh', tam=[0, 1.0, -3.4], r=0.7, cao=1.5, n=80, mau='xanh', tu=1.5), loe([-0.12, 1.15, -3.05], 1.5, 'luc', 0.2)); cat('s47', (0, matq(-24, 1.45, 36, -0.16))); s['s47']['cham'] = None
    V9 = [0.45, 1.45, 0.05]; KD = [-0.75, 1.85, 0.7]
    nv('s48', vl=VL(tt(G, 180, **TAY), bieucam_co=dict(angry=0.6))); hu('s48', VO(V9), PKL([[0, *doc(V9, 1.4)], [0.9, *doc(V9, 0.1)], [3.4, *doc(V9, 0.06)], [4.0, *doc(V9, -1.0)], [6, *KD], [20, *KD]], [[0, 'den'], [2.2, 'do']], run=[[0.9, 3.4]]), loe(V9, 2.2, 'do', 0.8), loe(V9, 3.0, 'do', 0.6)); cat('s48', (0, canh([0.95, 1.55, -1.45], [0.2, 1.42, 0.2], 44, [0.7, 1.52, -1.3])), (4.6, mat(-24, 1.1, 31)), (8.4, canh([-1.9, 1.5, -1.7], [-0.15, 1.35, 0.6], 44, [-1.7, 1.45, -1.5]))); s['s48']['cham'] = None
    KDO = lambda: PKL([[0, *KD]], 'do'); D = [0, -1.4]
    nv('s49', qn=QNd(di(VG, D, 0.4, 2.4), dung(D, 0, t0=2.4))); hu('s49', dict(loai='hat-linh', tam=[0, 1.0, -2], r=0.7, cao=1.5, n=50, mau='xanh')); cat('s49', (0, matq(-24, 1.6, 37, -0.22)))
    nv('s50', qn=QNd(dung(D, 0), nhin=[[2.0, KD]], bieucam=[[0, dict(angry=0.8)], [2.0, dict(surprised=0.5, sad=0.4)]]), vl=VL(dung(G, 180))); cat('s50', (0, matq(24, 1.05, 31)))
    HAI = lambda a=None, b=None: dict(vl=VL(dung(G, 180), **(a or {})), qn=QNd(dung(D, 0), **(b or {}))); DOI = lambda: canh([-2.4, 1.6, 2.5], [0.15, 1.15, -0.5], 46, [-2.2, 1.55, 2.3])
    nv('s51', **HAI(dict(bieucam_co=dict(angry=0.6)))); cat('s51', (0, mat(-25, 1.0, 30)), (2.0, DOI()), (5.6, mat(24, 1.05, 30)))
    nv('s52', **HAI(dict(bieucam_co=dict(angry=0.4)))); cat('s52', (0, mat(-26, 1.1, 31)), (4.0, DOI()), (7.6, mat(24, 1.05, 30)))
    for ma in ('s51', 's52', 's53'): hu(ma, KDO())
    nv('s53', **HAI(None, dict(bieucam_co=dict(surprised=0.35, sad=0.3)))); cat('s53', (0, matq(-24, 1.1, 31)))
    # G — vẽ lên vách
    T1 = [2.6, -0.2]; XW = 2.41; VT = [1.95, -0.45]; DR = lambda a, b, tu, mau=(0.55, 0.9, 1.0): KHI([XW, a[1], a[0] + 0.5], [XW, b[1], b[0] + 0.5], tu, None, mau, 0.012, 0)
    VOM = [(-0.75 + 0.42 * math.cos(a), 1.05 + 0.5 * math.sin(a)) for a in [math.pi * i / 6 for i in range(7)]]
    HV = lambda t0=-3, b=0.25: [DR(VOM[i], VOM[i + 1], t0 + i * b) for i in range(6)] + [DR(VOM[6], VOM[0], t0 + 6 * b), DR((-0.75, 1.3), (-0.75, 1.07), t0 + 7 * b), DR((-0.85, 1.07), (-0.65, 1.07), t0 + 8 * b)]
    HN = lambda t0=-3, b=0.3: [DR((0.1, 1.45), (0.1, 1.2), t0), DR((0.1, 1.2), (0.02, 1.02), t0 + b), DR((0.1, 1.2), (0.18, 1.02), t0 + 2 * b), DR((-0.02, 1.35), (0.22, 1.35), t0 + 3 * b), DR((0.0, 1.25), (-0.28, 1.25), t0 + 4 * b)]
    GX = lambda t0: [DR((-0.1, 1.5), (0.3, 1.0), t0, (1, 0.2, 0.15)), DR((0.3, 1.5), (-0.1, 1.0), t0 + 0.3, (1, 0.2, 0.15))]
    VETAY = lambda y=1.25: tt(VT, 90, handR=[-0.05, y, 0.42], handL=[0.2, 0.82, 0.08], fingR='chi', fingL='relax'); NGH = canh([0.55, 1.5, 2.1], [2.3, 1.22, -0.1], 42, [0.7, 1.48, 1.95])
    cat('s54', (0, canh([-2.0, 1.6, 3.4], [1.0, 1.0, -0.6], 50, [-1.8, 1.55, 3.2]))); nv('s54', vl=VL(di(G, VT, 0.4, 2.0), dung(VT, 90, t0=2.0)), qn=QNd(dung(D, 30)))
    nv('s55', vl=VL(VETAY()), qn=QNd(dung([0.3, -1.3], 60), bieucam=[[2.0, dict(surprised=0.35)]])); hu('s55', *HV(0.3)); cat('s55', (0, NGH))
    nv('s56', vl=VL(VETAY(1.2), tt(VT, 90, t0=3.0, handR=[-0.2, 1.15, 0.4], handL=[0.2, 0.82, 0.08], fingR='palm', fingL='relax'))); hu('s56', *HV(), *HN(0.5)); cat('s56', (0, canh([0.9, 1.45, 1.7], [2.4, 1.2, 0.05], 42, [1.0, 1.4, 1.6])))
    nv('s57', vl=VL(VETAY(), dung(VT, -125, t0=1.3), bieucam_co=dict(angry=0.7))); hu('s57', *HV(), *HN(), *GX(0.3)); cat('s57', (0, canh([0.9, 1.45, 1.7], [2.4, 1.2, 0.05], 42)), (1.5, mat(-24, 1.05, 31)))
    nv('s58', qn=QNd(dung(D, 60), tt(D, 60, t0=1.0, handR=[-0.1, 1.2, 0.3], handL=[0.2, 0.85, 0.1], fingR='palm', fingL='relax'), bieucam=[[0, dict(surprised=0.35)], [1.0, dict(sad=0.5)]])); hu('s58'); cat('s58', (0, matq(-23, 1.25, 34, -0.12)))
    cat('s59', (0, canh([1.1, 1.5, 2.2], [-1.5, 1.1, -1.4], 48, [1.0, 1.45, 2.0]))); s['s59']['cham'] = None; s['s59']['hk'] = dict(rung=[[3.2, 0.35]])
    Q2 = [-1.9, -1.6]
    cat('s60', (0, canh([-0.5, 1.1, 0.4], [-1.85, 0.75, -1.5], 46, [-0.65, 1.05, 0.2])))
    M2 = lambda tu=2.0: dict(loai='man-sang', vi=[Q2[0], 0, Q2[1]], r=1.4, tu=tu, mau=0xb0b8c0)
    s['s61']['hu'] = [h for h in s['s61']['hu'] if h['loai'] != 'man-sang'] + [M2()]; nv('s61', vl=VL(tt([0.3, 0.3], -130, handR=[-0.24, 1.15, 0.42], handL=[0.2, 0.82, 0.08], fingR='palm', fingL='relax'), tt([0.3, 0.3], -130, t0=1.6, **TAY)), qn=QNd(dung([-0.3, -2.6], -60))); cat('s61', (0, canh([-3.0, 1.6, 2.3], [-0.8, 0.85, -1.1], 50, [-2.8, 1.55, 2.1]))); s['s61']['cham'] = None
    hu('s62', M2(-3), *KY(2.6, 4.4)); cat('s62', (0, matq(-25, 1.6, 37, -0.2)))
    nv('s65', vl=VL(dung(G, -150))); cat('s65', (0, mat(-25, 1.0, 30)), (3.8, canh([-2.3, 1.4, -1.9], [0.0, 1.2, 0.5], 44, [-2.1, 1.38, -1.7])), (7.4, mat(24, 1.05, 30)))
    # H — hạt châu ảo thuật
    nv('s66', vl=VL(dung(G, -150), dung(G, 180, t0=0.4, tu_huong=-150, xoay=0.4), bieucam=[[0.4, dict(angry=0.8)]])); cat('s66', (0, mat(23, 1.0, 30))); hu('s66', KDO())
    HC = lambda **k: ['hat-chau', 'rightHand', dict(dict(scale=0.5), **k)]
    nv('s67', qn=QNd(di([0, -5], [0, -1.8], 0, 1.6), tt([0, -1.8], 0, t0=1.6, handR=[-0.1, 1.12, 0.4], handL=[0.2, 0.85, 0.1], fingR='palm', fingL='relax'), tt([0, -1.8], 0, t0=3.0, handR=[-0.1, 1.2, 0.55], handL=[0.2, 0.85, 0.1], fingR='palm', fingL='relax'), cam=[HC(den=3.1)], bieucam=[[1.2, dict(sad=0.3, happy=0.2)]])); cat('s67', (0, matq(-24, 1.5, 37, -0.18)))
    nv('s68', vl=VL(dung(G, 180), di(G, [0, 1.5], 0.2, 1.0, lui=True), dung([0, 1.5], 180, t0=1.0)), qn=QNd(dung([0, -1.8], 0), dict(hd='cuoi-lon', vi=[0, -1.8], huong=0, t0=1.2), di([0, -1.8], [0, -8], 2.4, 4.0))); cat('s68', (0, canh([-2.5, 1.5, 3.0], [0.1, 0.95, -0.7], 48, [-2.3, 1.45, 2.8])))
    XOM = lambda t0=None: dict(dict(hd='ngoi-xom', vi=[0.3, 0.45], huong=180), **({'t0': t0} if t0 else {}))
    nv('s69', vl=VL(dung([0.2, 1.5], 180), di([0.2, 1.5], [0.3, 0.45], 0.8, 2.0), XOM(2.0))); cat('s69', (0, canh([-0.9, 0.45, -1.25], [0.25, 0.35, 0.0], 44, [-0.8, 0.42, -1.1])))
    nv('s70', vl=VL(XOM(), bieucam=[[1.4, dict(surprised=0.35)]])); cat('s70', (0, canh([-0.55, 0.7, -1.3], [0.28, 0.55, 0.2], 42, [-0.45, 0.66, -1.15])))
    C3 = [0.35, 1.12, 0.06]
    nv('s71', vl=VL(tt([0.3, 0.45], 180, handR=[-0.1, 1.08, 0.4], handL=[0.2, 0.82, 0.08], fingR='palm', fingL='relax', head=[0.1, 0, 0]), cam=[CHAU, HC(tu=1.0)])); cat('s71', (0, mat(-27, 1.35, 37, -0.2)))
    CB = dict(handR=[-0.05, 1.12, 0.34], handL=[0.2, 0.82, 0.08], fingR='palm', fingL='relax'); VLc = lambda *h, **k: VL(*(h or [tt([0.3, 1.4], 180, **CB)]), **dict(dict(cam=[CHAU, HC()]), **k)); AL = [0.3, -1.4]
    ALG = lambda *h, **k: dict(dict(ma='ao-anh-lao-gia', hd=list(h) or [dung(AL, 0, tay2=0)], bieucam_co=dict(angry=0.5)), **k)
    def _d(h): h.pop('tay2', None); return h
    ALD = lambda cao=0, t0=None: dict(hd='dung', vi=AL, huong=0, tay='sau', cao=cao, **({'t0': t0} if t0 else {}))
    nv('s72', vl=VLc(tt([0.3, 0.6], 180, **CB)), alg=ALG(dict(AN), ALD(0, 0.8))); s['s72']['hu'].append(loe([0.3, 1.0, -1.4], 0.8, 'trang', 1.0)); cat('s72', (0, canh([-0.95, 1.6, 2.7], [0.35, 1.2, -1.2], 46, [-0.85, 1.58, 2.4])))
    nv('s73', vl=VLc(tt([0.3, 0.6], 180, **CB), di([0.3, 0.6], [0.3, 1.4], 0.2, 1.0, lui=True), tt([0.3, 1.4], 180, t0=1.0, **CB), bieucam=[[0.2, dict(surprised=0.35)], [2.4, dict(happy=0.15)]]), alg=ALG(ALD())); cat('s73', (0, mat(-25, 1.1, 31)))
    nv('s74', vl=VLc(), alg=ALG(ALD(), dict(hd='dung-kiem', t0=0.6, duong=[[0.6, AL[0], 0, AL[1]], [1.6, AL[0], 0.6, AL[1]], [5, AL[0], 0.6, AL[1]]], lech=0, p=dict(handR=[-0.15, 1.0, -0.15], handL=[0.15, 1.0, -0.15])))); cat('s74', (0, canh([-1.1, 1.2, 1.5], [0.3, 1.75, -1.4], 46, [-0.95, 1.2, 1.2])))
    nv('s75', vl=VLc(bieucam_co=dict(surprised=0.4))); cat('s75', (0, mat(23, 1.0, 30)))
    nv('s76', vl=VLc(), alg=ALG(ALD(0.6), ALD(1.2, 1.6), bieucam=[[0, dict(angry=0.7)], [3.6, dict(relaxed=0.3, sad=0.2)]])); cat('s76', (0, canh([-1.5, 1.2, 2.6], [0.3, 1.75, -1.4], 50, [-1.3, 1.2, 2.3])), (4.4, canh([-0.35, 2.55, 0.1], [0.3, 2.68, -1.4], 38, [-0.3, 2.55, -0.05])))
    nv('s77', vl=VLc(bieucam_co=dict(surprised=0.25))); hu('s77', loe([0.35, 1.18, 1.05], 1.2, 'trang', 0.3), dict(loai='hat-linh', tam=[0.35, 1.3, 0.6], r=0.4, cao=0.6, n=40, mau='trang', den=1.6)); cat('s77', (0, mat(-27, 1.35, 37, -0.2)))
    nv('s78', vl=VLc(bieucam=[[0, dict(surprised=0.25)], [3.0, dict(happy=0.25)]])); cat('s78', (0, mat(-25, 1.05, 31)), (4.8, canh([-1.7, 1.4, -0.8], [0.3, 1.2, 1.35], 42, [-1.5, 1.38, -0.6])), (9.6, mat(25, 1.05, 30)), (14.6, mat(-20, 1.35, 36, -0.18)))
    nv('s79', vl=VLc(bieucam_co=dict(happy=0.15))); cat('s79', (0, canh([-0.35, 1.42, 0.35], [0.34, 1.17, 1.05], 34, [-0.25, 1.4, 0.42])), (4.4, mat(25, 1.1, 31)), (8.0, canh([1.6, 1.4, -0.9], [0.3, 1.2, 1.35], 42, [1.45, 1.38, -0.7])))
    nv('s80', vl=VLc(bieucam_co=dict(happy=0.2))); cat('s80', (0, mat(25, 1.1, 31)), (4.6, canh([-2.2, 1.45, -0.9], [0.3, 1.15, 1.3], 44, [-2.0, 1.4, -0.7])), (9.2, mat(-24, 1.05, 30)))
    for c in s['s81']['chu']: c.update(tu=8.6, den=11.0)
    import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import luot_may; luot_may.luot(S)
    # v3 (soát nháp 02/01/2027): uống sương quay từ phía tay trái (tay áo hết che mặt), cầm hạt châu thấp và sát ngực, hết khung trống / tay lơ lửng
    def doi(ma, k, **p):
        for h in s[ma]['nv'][k]['hd']:
            if 'p' in h: h['p'].update(p)
    for m, g in (('s09', 30), ('s20', 30), ('s10a', 28)):
        for c in s[m]['may']:
            if isinstance(c['vi'], dict) and c['vi']['goc'] < 0: c['vi']['goc'] = g
    s['s09']['may'][2]['vi']['goc'] = -22
    for m in ('s71', 's72', 's73', 's74', 's75', 's76', 's77', 's78', 's79', 's80'): doi(m, 'vl', handR=[-0.15, 0.98, 0.25])
    doi('s47', 'qn', handR=[-0.24, 1.0, 0.28]); doi('s67', 'qn', handR=[-0.24, 1.02, 0.3]); s['s67']['nv']['qn']['hd'][-1]['p']['handR'] = [-0.2, 1.14, 0.46]
    for m in ('s47', 's67'): s[m]['may'][0]['vi']['goc'] = 26; s[m]['cuu_khung'] = False; s[m]['phu_thoai'] = False
    s['s73']['may'] = [dict(vi=[-0.75, 1.5, -0.55], nhin=[0.3, 1.36, 1.1], fov=42, den=dict(vi=[-0.6, 1.5, -0.35], nhin=[0.3, 1.36, 1.3], fov=40), t=0)]; s['s73']['phu_thoai'] = False
    s['s74']['may'] = [dict(vi=[-0.9, 1.3, 1.35], nhin=[0.3, 1.55, -1.4], fov=44, den=dict(vi=[-0.75, 1.25, 0.9], nhin=[0.3, 1.85, -1.4], fov=44), t=0)]; s['s74']['phu_thoai'] = False
    for m in ('s69', 's70'):
        h = s[m]['nv']['vl']['hd'][-1]; h['p'] = dict(handR=[-0.06, 0.62, 0.36], handL=[0.16, 0.56, 0.3], fingR='palm', fingL='relax')
    for m in ('s69', 's70'): s[m]['nv']['vl']['hd'][-1]['p'].update(elbowL=[0.25, -0.6, -0.1], elbowR=[-0.25, -0.6, -0.1])
    for m in ('s47', 's67'):
        for h in s[m]['nv']['qn']['hd']:
            if 'p' in h: h['p']['elbowR'] = [-0.2, -0.7, -0.1]
    s['s67']['hu'][0]['tu'] = 3.2
    s['s74']['nv']['alg']['hd'] = [dict(hd='dung', vi=[0.3, -1.4], huong=0, tay='sau', cao=0), dict(hd='dung', vi=[0.3, -1.4], huong=0, tay='sau', cao=0.6, t0=0.7)]
    s['s69']['nv']['vl']['hd'][-1]['p'].update(handR=[-0.06, 0.2, 0.5], handL=[0.18, 0.4, 0.34]); s['s70']['nv']['vl']['hd'][-1]['p'].update(handR=[-0.06, 0.34, 0.5], handL=[0.18, 0.4, 0.34])
