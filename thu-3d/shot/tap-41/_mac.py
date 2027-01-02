# Sửa của Mac sau khi soát nháp 02/01/2027 (_viet.py gọi sau cùng).
import math
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def hd(ma, nv, *L): s[ma]['nv'][nv]['hd'] = list(L)
    def dung(vi, h, **k): return dict(hd='dung', vi=vi, huong=h, tay='buong', **k)
    def di(a, b, t0, t1): return dict(hd='di', tu=a, den=b, t0=t0, t1=t1)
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
        if x['boicanh'] == 'phe-tich' and x.get('gio') == 'dem': h['loc'] = DEM
    O, COT = [0, 8], [-6, -4]
    # A
    s['s01']['hu'] = [CAU((0.1, 0.1, 0.12), 0.09, duong=[[0, -0.4, 1.5, 0.1], [9, 12.6, 1.5, 0.1]], den=6.5)]; nv('s01', vl=VL(bay([[0, -2, 0.3, 0], [9.6, 12, 0.3, 0]], -20))); cat('s01', (0, mat(-32, 2.5, 40, -0.25))); loc('s01', 'sepia(0.3) brightness(1.3)')
    # B — phế tích
    nv('s03', vl=VL(dung(O, 180), bieucam_co=dict(surprised=0.35))); cat('s03', (0, mat(-22, 0.95, 28)))
    cat('s04', (0, canh([1.6, 2.3, 13.5], [-2, 4.2, -12], 56, [2.6, 4.4, 17])))
    hu('s05', THU('soi', [[0, -6, 0, -3], [3.9, 4.5, 0, -2]], 'chay', 1.0), THU('soi', [[0, 2.6, 0, -0.6], [4, 1.3, 0, -0.1]], 'di', 0.6, toc=0.6), THU('soi', [[0, -2.0, 0, 0.0], [30, -1.6, 0, 0.3]], 'dung', 0.75)); cat('s05', (0, canh([0.4, 0.75, 3.4], [-0.6, 0.65, -3], 48, [0.1, 0.72, 3.0])))
    hu('s06', dict(loai='vat', ten='bat', vi=[0.35, 0.03, 3.3]), THU('soi', [[0, -1.9, 0, 0.9], [4, -0.7, 0, 1.6]], 'rinh', 0.6)); cat('s06', (0, canh([1.3, 0.6, 4.9], [0.0, 0.12, 2.8], 42, [1.0, 0.5, 4.5])))
    nv('s08', vl=VL(dung(O, 180), bieucam=[[0.4, dict(blink=0.5)]])); hu('s08'); cat('s08', (0, mat(25, 0.95, 28)))
    nv('s09', vl=VL(dung(O, 180), nhin=[[1.2, [-8, 5, -8]]])); cat('s09', (0, canh([2.3, 1.9, 12.2], [-4.6, 4.4, -8], 54))); s['s09']['cham'] = None
    nv('s10', vl=VL(dung(O, -150), bieucam=[[0.4, dict(surprised=0.3)]])); cat('s10', (0, mat(25, 1.05, 30)))
    hu('s11', THU('soi', [[0, 5.2, 0, 2.2], [5.2, -2.4, 0, -1.8]], 'di', 0.9, toc=0.6)); cat('s11', (0, canh([1.6, 0.85, 5.2], [4.0, 0.45, 1.6], 46, [1.0, 0.85, 4.4], [-2.2, 0.9, -2.0])))
    SOIN = lambda: THU('soi', [[0, -5.4, 0, -3.6], [4.6, -5.5, 0, -3.7]], [[0, 'rinh', {}], [2.6, 'dung', {}]], 0.9)
    hu('s12', SOIN(), *[loe([-5.5, 0.5, -3.6], t, 'vang', 0.3) for t in (1.2, 2.2, 3.0)]); cat('s12', (0, canh([-8.4, 0.95, -1.6], [-5.5, 0.55, -3.7], 42, [-7.9, 0.85, -2.0]))); s['s12']['cham'] = None
    hu('s13', THU('soi', [[0, -5.4, 0, -3.6], [3.6, 2.4, 0, 3.0]], 'chay', 0.9)); cat('s13', (0, canh([1.0, 0.8, 5.4], [-3.4, 1.2, -2], 50)))
    nv('s14', vl=VL(dung(O, -150), bieucam_co=dict(surprised=0.35))); cat('s14', (0, mat(-24, 0.9, 28)))
    nv('s15', vl=VL(dung(O, -150))); hu('s15', dict(loai='hat-linh', tam=[-6, 2, -4], r=1.4, cao=4, n=60, mau='vang2', den=1.6)); cat('s15', (0, canh([2.2, 1.9, 11.8], [-4.4, 3.4, -6], 52, [1.7, 1.8, 11.0])))
    hu('s16', THU('soi', [[0, -9.5, 0, -1], [1.3, -6.4, 0, -3.4], [2.1, -6.3, 0, -3.5], [3.4, -2.4, 0, -1.2]], 'di', 0.6), THU('soi', [[1.6, -1.2, 0, 0.6], [3.4, -5.0, 0, -3.2], [5, -5.1, 0, -3.3]])); cat('s16', (0, canh([-2.2, 1.2, 2.6], [-6, 1.6, -4.4], 52, [-2.6, 1.2, 2.0])))
    nv('s17', vl=VL(dung(O, -150))); s['s17']['bc'] = dict(cot=[[4.8, 19]], cot_vi=COT); hu('s17', THU('soi', [[0, -5.3, 0, -3.5], [30, -5.5, 0, -3.7]], 'dung'), THU('soi', [[0, -6.9, 0, -2.6], [30, -6.6, 0, -3.1]], 'dung', 0.6), THU('soi', [[10, -2.4, 0, -0.4], [17, -5, 0, -2.4]], 'di', 1.05), THU('soi', [[10, 1.0, 0, -1.6], [17, -3.6, 0, -3.2]], 'di', 0.75))
    cat('s17', (0, mat(-25, 0.95, 28)), (5.0, canh([1.8, 1.8, 11.4], [-4.4, 3.0, -6], 50, [1.3, 1.7, 10.6])), (9.0, mat(24, 1.05, 30)), (12.2, canh([-1.8, 1.0, 2.4], [-5.2, 1.2, -4], 50, [-2.3, 1.0, 1.8])))
    V2 = [-5.5, -3.0]; H2 = -150; TS = dict(handR=[-0.1, 1.2, 0.46], handL=[0.2, 0.82, 0.08], fingR='palm', fingL='relax')
    nv('s18', vl=VL(di([-2.6, 2.6], V2, 0, 3.0), tt(V2, H2, t0=3.0, **TS))); cat('s18', (0, canh([-8.8, 1.5, 1.2], [-4.9, 1.3, -1.6], 48, [-8.6, 1.5, 0.6], [-5.5, 1.35, -3.0])))
    VG = lambda n=40: dict(loai='hat-linh', tam=W(V2, H2, -0.1, 1.25, 0.46), r=0.16, cao=0.3, n=n, mau='vang')
    nv('s19', vl=VL(tt(V2, H2, **TS), bieucam_co=dict(surprised=0.15))); hu('s19', VG()); cat('s19', (0, mat(26, 1.25, 34, -0.16)))
    P2 = dict(handR=[-0.03, 1.13, 0.32], handL=[0.09, 1.04, 0.32], fingR='chi', fingL='palm'); H20 = W(V2, H2, 0.04, 1.08, 0.33)
    nv('s20', vl=VL(tt(V2, H2, head=[0.2, 0, 0], **P2), tt(V2, H2, t0=1.9, handR=[-0.2, 0.82, 0.08], handL=[0.08, 1.16, 0.4], fingR='relax', fingL='palm', head=[0.1, 0, 0]), bieucam=[[2.4, dict(surprised=0.4)]])); hu('s20', loe(H20, 0.6, 'do', 0.12), loe(W(V2, H2, 0.08, 1.2, 0.4), 2.2, 'vang', 0.3), VG(25)); s['s20']['cham'] = None
    cat('s20', (0, dict(vi=W(V2, H2, -0.55, 1.35, 0.85), nhin=H20, fov=32)), (1.9, mat(-26, 1.2, 34, -0.16)))
    nv('s21', vl=VL(bay([[0, -5.5, 0.3, -2.6], [3.7, -3.4, 0.3, -11]], 20))); cat('s21', (0, canh([-1.6, 1.5, -0.4], [-4.9, 1.3, -4.5], 50, [-1.6, 1.5, -1.2], [-3.9, 2.4, -10])))
    TH = [-3, -9]
    nv('s22', vl=VL(dung(TH, 180), nhin=[[0.5, [-1, 12, -24]]])); cat('s22', (0, canh([-1.8, 1.0, -5.0], [-2.2, 3.0, -20], 60, None))); s['s22']['may'][0]['den'] = dict(vi=[-1.8, 0.8, -4.4], nhin=[-1.6, 7.6, -22], fov=60)
    s['s24'].update(boicanh='phe-tich', gio='chang-vang', bc={}); hu('s24', dict(loai='vat-bay', ten='tang-da', duong=[[0.2, 34, 46, -70], [2.6, 1, 20, -26], [5, -14, 2, -16]], co=6), loe([1, 19.5, -25], 2.6, 'vang', 14), loe([1, 19.5, -25], 2.75, 'do', 9)); cat('s24', (0, canh([-1, 1.6, 9], [1, 13, -24], 62, [-1, 1.5, 9.6]))); s['s24']['hk'].update(loc='sepia(0.35) contrast(1.08) brightness(1.05)', rung=[[2.6, 0.5], [3.0, 0.3]])
    nv('s26', vl=VL(dung(TH, -115), nhin=[[0, [-11, 6, -10]]], bieucam_co=dict(sad=0.15))); cat('s26', (0, mat(28, 1.0, 30, -0.04)), (4.6, canh([-0.9, 1.2, -6.6], [-7.6, 5.6, -11.6], 62, [-1.2, 1.15, -6.8])))
    nv('s27', vl=VL(di(TH, [3.6, -4.2], 0, 4.2), bieucam=[[2.6, dict(surprised=0.25)]])); cat('s27', (0, canh([6.0, 1.45, -1.6], [0.4, 1.25, -6.6], 44, [6.0, 1.45, -1.9], [3.0, 1.3, -4.8])))
    cat('s28', (0, canh([1.0, 0.62, 1.9], [0.15, 0.03, 0.75], 42, [0.7, 0.5, 1.7]))); loc('s28', 'saturate(0.55) brightness(1.5)')
    nv('s29', vl=VL(bay([[0, 3.6, 0.3, -3], [3.9, 2.2, 0.3, 9.5]], 25))); cat('s29', (0, canh([5.4, 1.6, 8.4], [3.4, 1.3, 0], 50, [5.4, 1.6, 8.2], [2.4, 1.2, 7.0]))); loc('s29', 'brightness(1.08)')
    NG = [2, 14]; nv('s30', vl=VL(dung(NG, 180), bieucam=[[1.4, dict(surprised=0.25)]])); cat('s30', (0, mat(25, 1.15, 31)))
    s['s31']['may'] = [dict(canh([1.9, 1.5, 2.3], [0.4, 0.9, 0.6], 46, [1.7, 1.45, 2.1]), t=0), dict(canh([-1.15, 1.3, 2.1], [0.45, 0.85, 0.55], 44, [-1.0, 1.28, 1.95]), t=4.6)]
    for h in s['s31']['hu']:
        if h['loai'] == 'loe-diem': h['tu'] = 7.4
    for n in s['s31']['nv'].values(): n['bieucam'] = [[7.3, dict(surprised=0.6)]]
    loc('s31', 'sepia(0.35) saturate(0.8) brightness(1.15)')
    nv('s32', vl=VL(dung(NG, 180))); cat('s32', (0, canh([3.4, 2.0, 18.4], [-0.6, 2.6, -6], 54, [3.0, 1.9, 17.6]))); s['s32']['cham'] = None
    nv('s33', vl=VL(dung(NG, 180))); cat('s33', (0, mat(-24, 0.95, 28)), (4.6, canh([3.6, 1.8, 17.2], [0.2, 2.6, -6], 50, [3.2, 1.8, 16.6])))
    # C — bốn loại cực âm: bốn quả cầu hiện dần trước mặt Vương Lâm
    BON = [((1, 0.25, 0.2), 'hoàng'), ((0.8, 0.85, 0.95), 'huyền'), ((0.3, 0.5, 1.0), 'địa'), ((0.7, 0.3, 1.0), 'thiên')]; PX = [3.05, 2.35, 1.65, 0.95]; CHO = ((7.6, 0), (13.0, 1), (17.4, 2), (21.4, 3))
    s['s34'].update(boicanh='phe-tich', gio='dem', bc=dict(han=1.0)); s['s34']['hk'] = dict(loc=DEM); nv('s34', vl=VL(tt(NG, 180, **TAY)))
    hu('s34', *[CAU(BON[i][0], 0.13, vi=[PX[i], 1.42, 12.75], tu=t, roi=0.9) for t, i in CHO]); cat('s34', (0, mat(26, 1.15, 31)), (4.0, canh([3.4, 1.8, 16.8], [0.6, 2.2, -4], 50, [3.1, 1.8, 16.3])),
        *[(t - 0.3, canh([PX[i] - 0.55, 1.5, 11.6], [PX[i] + 0.1, 1.42, 12.9], 40, [PX[i] - 0.45, 1.48, 11.75])) for t, i in CHO], (25.6, canh([2.0, 1.6, 10.4], [2.0, 1.35, 13.4], 46, [2.0, 1.55, 10.8])))
    s['s34']['chu'] = [dict(text=x, kieu='goc', tu=t, den=t + 3.8) for x, (t, _) in zip(('Hoàng âm', 'Huyền âm', 'Địa âm', 'Thiên âm'), CHO)]
    CN = [NG[0], 1.2, NG[1] - 0.5]; GIU = dict(handR=[-0.15, 1.04, 0.3], handL=[0.15, 1.04, 0.3], fingR='palm', fingL='palm')
    nv('s35', vl=VL(tt(NG, 180, **GIU))); hu('s35', dict(loai='hat-linh', tam=CN, r=0.25, cao=0.3, n=40, mau='do'), CAU(vi=CN, tu=1.6, roi=1)); cat('s35', (0, mat(24, 1.35, 36, -0.2))); s['s35']['cham'] = None
    s['s36'].update(boicanh='phe-tich', gio='dem', bc=dict(han=1.0)); s['s36']['hk'] = dict(loc=DEM); nv('s36', vl=VL(tt(NG, 180, **TAY)))
    hu('s36', *[CAU(BON[3 - i][0], 0.13, vi=[1.1 + i * 0.6, 1.55, 12.5], tu=1.5 + i * 0.8, roi=0.8) for i in range(4)], *[CAU((0.9, 0.95, 1.0), 0.028, vi=[1.1 + i * 0.6, 1.32 - j * 0.12, 12.5], tu=8.0 + j * 0.5, roi=0) for i in range(4) for j in range(4)])
    cat('s36', (0, canh([3.0, 1.75, 15.4], [1.8, 1.45, 12.4], 46, [2.7, 1.7, 15.0])), (7.4, canh([2.0, 1.4, 10.7], [2.0, 1.3, 12.8], 44, [1.9, 1.38, 11.0])), (13.2, mat(-26, 1.1, 31)), (16.4, canh([0.7, 1.5, 14.6], [2.1, 1.3, 12.3], 46, [0.9, 1.45, 14.3])))
    nv('s37', vl=VL(tt(NG, 180, **GIU))); cat('s37', (0, canh([2.6, 1.4, 12.2], [1.97, 1.27, 13.6], 42, [2.5, 1.38, 12.4]))); hu('s37', CAU(vi=CN, roi=1), *[loe(CN, 0.4 + i * 0.45, 'do', 0.25) for i in range(5)])
    nv('s38', vl=VL(di(NG, [-1, 4], 0, 5.2), bieucam_co=dict(sad=0.15))); hu('s38', CAU(duong=[[0, 1.8, 1.25, 13.3], [5.2, -1.2, 1.25, 3.3]], roi=1)); cat('s38', (0, mat(28, 1.8, 38, -0.22))); loc('s38', DEM)
    V4 = [-1, 4]; C4 = [-1, 1.2, 3.5]; nv('s39', vl=VL(tt(V4, 180, **GIU))); hu('s39', CAU(vi=C4, r=0.085, roi=1.2), *[loe(C4, 0.2 + i * 0.25, 'do', 0.3) for i in range(8)]); cat('s39', (0, canh([-1.7, 1.4, 2.1], [-0.97, 1.27, 3.6], 42)))
    T4 = [-5, -6]; H4 = -155; C2 = [-5, 1.2, -6.5]
    nv('s40', vl=VL(di([-3.0, -1.8], T4, 0, 2.4), tt(T4, 180, t0=2.4, spine=[0.12, 0, 0], handR=[-0.2, 0.95, 0.22], handL=[0.2, 0.82, 0.1], fingR='fist', fingL='relax'), bieucam=[[2.4, dict(sad=0.5, angry=0.4)]])); hu('s40', CAU(duong=[[0, -3.25, 1.2, -2.35], [2.4, *C2]], roi=1)); cat('s40', (0, mat(-26, 1.25, 34, -0.1))); loc('s40', DEM)
    nv('s41', vl=VL(tt(T4, 180, **GIU))); hu('s41', CAU(vi=C2, den=0.8, roi=1), CAU(duong=[[0.8, *C2], [1.3, C2[0] - 0.14, 1.2, C2[2]], [9, C2[0] - 0.14, 1.2, C2[2]]], tu=0.8, r=0.055, roi=0.6), CAU(duong=[[0.8, *C2], [1.3, C2[0] + 0.14, 1.2, C2[2]], [9, C2[0] + 0.14, 1.2, C2[2]]], tu=0.8, r=0.055, roi=0.6), loe(C2, 1.5, 'do', 0.35)); cat('s41', (0, canh([-4.4, 1.4, -7.9], [-5, 1.27, -6.4], 42)))
    nv('s42', vl=VL(dung(T4, 180), bieucam=[[7.6, dict(happy=0.15)]])); cat('s42', (0, canh([5, 5.5, 6], [-4, 2.5, -10], 56, [4.2, 5.0, 5])), (4.6, canh([-3.4, 1.7, -2.6], [-5.0, 3.0, -14], 54)), (7.4, mat(25, 0.95, 29)))
    nv('s43', vl=VL(di([-3.6, -3.6], [0, 0], 0.2, 3.8), dung([0, 0], 180, t0=3.8))); cat('s43', (0, canh([2.8, 1.6, 3.2], [-1.8, 1.2, -2], 48, [2.6, 1.6, 3.0], [-0.2, 1.2, -0.4])), (4.6, mat(24, 1.05, 30)))
    # D — toạ thiền
    N = lambda p=None, mo=False, **k: dict(dict(hd='toa-thien', vi=[0, 0], huong=180, mo_mat=mo, p=p), **k)
    NV = lambda *h, **k: VL(*(h or [N()]), **dict(dict(bieucam_co={}), **k)); DUOI = [0, 0.4, -0.36]
    def truoc(x=-1.7, y=1.0, z=-2.3, fov=40, ny=0.72): return canh([x, y, z], [0, ny, -0.05], fov, [x * 0.9, y, z * 0.9])
    def xa_(x=3.0, y=1.5, z=-3.8, fov=46): return canh([x, y, z], [0, 1.0, 0.6], fov, [x * 0.92, y, z * 0.92])
    HK = lambda tu=0.3, n=5: [KHI([math.cos(i * 1.256 + 0.4) * 2.6, 0.25, math.sin(i * 1.256 + 0.4) * 2.6], DUOI, tu + i * 0.15, None, (0.55, 0.8, 1.0), 0.035, 1.5) for i in range(n)]
    nv('s44', vl=NV()); hu('s44', dict(loai='hat-linh', tam=[0, 1.0, -0.5], r=0.6, cao=0.5, n=30, mau='do')); cat('s44', (0, mat(25, 1.3, 34, -0.12)), (4.6, truoc()))
    def _m(ma): s[ma].update(boicanh='phe-tich', gio='dem', bc=dict(han=1.0)); s[ma]['hk'] = dict(loc=DEM)
    for ma in ('s44b', 's46', 's64'): _m(ma)
    LAM = (0.3, 0.6, 1.0); G3 = [0, 0.72, -0.62]
    nv('s44b', vl=NV()); hu('s44b', *[CAU(LAM, 0.06, duong=[[0, (i - 1) * 0.42, 0.72 + (i == 1) * 0.3, -0.55], [0.7, (i - 1) * 0.42, 0.72 + (i == 1) * 0.3, -0.55], [1.05, *G3], [9, *G3]], den=1.1) for i in range(3)], CAU((1, 0.85, 0.3), 0.11, vi=G3, tu=1.05, roi=1.5), loe(G3, 1.05, 'vang', 0.6)); cat('s44b', (0, truoc(-0.5, 0.95, -2.3, 38, 0.72)))
    nv('s45', vl=NV()); hu('s45'); cat('s45', (0, mat(-22, 1.0, 29)), (4.6, xa_(-3.0)), (8.8, mat(27, 1.05, 30)))
    KH = ([0, 0.37, -0.34], [0, 0.57, -0.22], [0, 0.93, -0.19])
    nv('s46', vl=NV()); hu('s46', *[CAU(LAM, 0.04, vi=v, tu=4.2 + j * 0.9, roi=0.15) for j, v in enumerate(KH)], *[loe(v, 4.2 + j * 0.9, 'lam2', 0.25) for j, v in enumerate(KH)], *HK(11.0)); cat('s46', (0, xa_(2.8, 1.3, -3.4)), (3.8, truoc(-0.55, 0.85, -1.9, 38, 0.66)), (8.4, mat(24, 1.1, 31)), (11.6, truoc(1.7, 0.95, -2.2)), (15.4, mat(-24, 1.05, 30)))
    nv('s47', vl=NV(N(), bieucam_co={}, bieucam=[[1.6, dict(blink=0, relaxed=0)]])); hu('s47'); cat('s47', (0, mat(-28, 1.5, 36, -0.14)))
    nv('s48', vl=VL(tt([1.5, 2.5], -150, handR=[-0.24, 1.15, 0.45], handL=[0.2, 0.82, 0.08], fingR='palm', fingL='relax'))); cat('s48', (0, canh([-2.3, 1.45, -2.2], [0.9, 0.95, 1.4], 48))); s['s48']['cham'] = None
    DOC = dict(handR=[-0.1, 0.74, 0.32], handL=[0.1, 0.74, 0.32], fingR='cam', fingL='cam', head=[0.3, 0, 0]); SACH = ['sach', 'rightHand', {}]
    nv('s49', vl=NV(N(DOC, True), cam=[CHAU, SACH], bieucam_co=dict(blink=0.3))); hu('s49'); cat('s49', (0, mat(28, 1.35, 40, -0.26)), (4.4, canh([-0.75, 1.15, -1.15], [0, 0.62, -0.2], 38, [-0.65, 1.1, -1.05])))
    nv('s50', vl=NV(N(dict(handR=[-0.1, 0.86, 0.4], handL=[0.06, 0.52, 0.22], fingR='chi', fingL='relax'), True), bieucam_co=dict(blink=0.35))); hu('s50', dict(loai='hat-linh', tam=[0.1, 0.9, -0.5], r=0.25, cao=0.25, n=14, mau='lam2')); cat('s50', (0, mat(26, 1.2, 33, -0.12)))
    nv('s51', vl=NV(N(DOC, True), cam=[CHAU, SACH], bieucam_co=dict(sad=0.25))); cat('s51', (0, mat(-26, 1.3, 38, -0.24)), (4.4, xa_(1.9, 1.1, -2.2, 42)), (8.8, mat(26, 1.05, 30)))
    VB = [0, 0.6]; RA = dict(handR=[-0.24, 1.15, 0.45], handL=[0.2, 0.82, 0.08], fingR='palm', fingL='relax')
    nv('s52', vl=VL(tt(VB, 180, **RA))); cat('s52', (0, canh([-2.9, 1.9, -4.0], [0.1, 0.65, 0.1], 50, [-2.6, 1.8, -3.7]))); s['s52']['cham'] = None
    nv('s53', vl=VL(dung(VB, 180), bieucam=[[0.6, dict(happy=0.2)]])); cat('s53', (0, canh([2.7, 1.7, -3.4], [0, 0.85, 0.3], 46, [2.5, 1.65, -3.1])))
    def bo_hoi(ma): s[ma]['hu'] = [h for h in s[ma]['hu'] if h['loai'] != 'hoi-nuoc']
    SU = lambda tu: dict(loai='hat-linh', tam=[0, 0.8, 0], r=2.3, cao=1.4, n=70, mau='xam2', tu=tu)
    for ma, tu in (('s54', 1.2), ('s55', -3), ('s56', -3)): bo_hoi(ma); s[ma]['hu'].append(SU(tu))
    nv('s54', vl=VL(tt(VB, 180, handR=[-0.05, 1.02, 0.34], handL=[0.05, 1.0, 0.33], fingR='chi', fingL='chi'))); cat('s54', (0, canh([-3.9, 1.9, -4.8], [0, 1.0, 0], 50, [-4.3, 2.0, -5.3]))); s['s54']['cham'] = None
    nv('s55', vl=VL(dung(VB, 180), bieucam_co=dict(sad=0.3))); cat('s55', (0, mat(25, 1.0, 30)))
    nv('s56', vl=VL(dung(VB, 180), tt(VB, 180, t0=1.6, **RA))); cat('s56', (0, canh([4.3, 2.3, -5.0], [0, 0.9, 0], 50, [4.0, 2.2, -4.7])), (3.8, mat(-24, 1.05, 30)), (7.0, canh([-4.3, 2.0, -5.0], [0, 0.9, 0], 50, [-4.7, 2.1, -5.4])))
    # E — thổ nạp hàn khí
    nv('s57', vl=NV(N(dict(handR=[-0.2, 0.55, 0.3], handL=[0.2, 0.55, 0.3], fingR='palm', fingL='palm')))); cat('s57', (0, mat(-28, 1.45, 36, -0.16)))
    nv('s58', vl=NV()); hu('s58', *HK()); cat('s58', (0, truoc(-1.7, 0.95, -2.2)), (4.8, mat(24, 1.0, 30)), (9.6, xa_(-2.9, 1.2, -3.5)))
    hu('s59a', KHI([0.8, 1.4, -0.9], [-0.55, 1.35, -1.2], 0.1, None, (0.9, 0.95, 1), 0.02, 1)); cat('s59a', (0, mat(-26, 1.3, 36, -0.1))); loc('s59a', 'sepia(0.5) brightness(0.95)')
    nv('s59', vl=NV()); hu('s59', *HK(0, 9), dict(loai='hat-linh', tam=[0, 0.9, 0], r=1.6, cao=1.4, n=120, mau='lam2')); cat('s59', (0, xa_(2.7, 1.25, -3.3))); s['s59']['cham'] = None; s['s59']['hk']['loc'] = DEM
    nv('s60', vl=NV()); hu('s60', *HK(0)); cat('s60', (0, mat(-24, 1.0, 30)), (5.2, xa_(-2.9, 1.2, -3.3)), (10.6, mat(25, 1.05, 30)))
    nv('s61', vl=NV(N(dict(spine=[0.15, 0, 0])), mau=[0.88, 0.94, 1.0], bieucam_co=dict(sad=0.5))); hu('s61', *HK(0)); cat('s61', (0, mat(22, 1.05, 31))); s['s61']['hk']['loc'] = DEM
    SG = lambda n=40: dict(loai='hat-linh', tam=[0, 1.12, -0.1], r=0.25, cao=0.2, n=n, mau='trang')
    nv('s62', vl=NV(N(), mau=[0.8, 0.88, 1.0])); hu('s62', *HK(0), SG()); cat('s62', (0, mat(-18, 0.8, 28))); s['s62']['cham'] = None
    nv('s63', vl=NV(N(), mau=[0.9, 0.95, 1.0], bieucam=[[0.6, dict(blink=0, relaxed=0.1)]])); hu('s63', SG(15)); cat('s63', (0, mat(-22, 0.95, 30)))
    nv('s64', vl=NV()); hu('s64', CAU(LAM, 0.05, vi=DUOI, tu=0.4, roi=1.2), dict(loai='hat-linh', tam=DUOI, r=0.22, cao=0.1, n=40, mau='lam2'), *HK(0.2)); cat('s64', (0, canh([-0.6, 0.85, -1.8], [0, 0.62, -0.1], 38, [-0.5, 0.8, -1.55]))); s['s64']['hk']['fade_ra'] = 0.5
    import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import luot_may; luot_may.luot(S)
