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
    for x in S: x['hu'] = [h for h in x['hu'] if h['loai'] not in ('hoi-nuoc', 'suong-den', 'may-den')]; x['cham'] = None; x['hk'].pop('rung', None)
    for x in S:
        if 'tuong' in x['bc']: x['bc']['tuong'] = []
    DA = lambda: [dict(loai='vat', ten='tang-da', vi=[round(math.cos(i * 0.8) * 2.2, 2), 0.1, round(math.sin(i * 0.8) * 2.2, 2)], co=0.35) for i in range(8)]
    TTR = lambda *pha, vi='hong', **k: dict({'loai': 'than-trong', 'nv': 'vl', 'vi': vi, 'pha': [list(p) for p in pha]}, **k)
    # nhìn xuyên thân: người hoá trong mờ xanh, nền tối, nội công sáng bên trong
    SO = lambda *h, **k: VL(*(h or [N()]), **dict(dict(cam=[], hon=[0.3, 0.48, 0.85], hon_mo=0.42, bieucam_co={}), **k))
    S1 = lambda x=0.55, z=-2.3: canh([x, 0.85, z], [0, 0.62, 0], 36, [x * 0.85, 0.82, z * 0.9])
    S2 = lambda x=-0.4, y=0.42: canh([x, 0.66, -1.5], [0, y, -0.02], 36, [x * 0.8, 0.62, -1.32])
    LT = 'brightness(1.05) saturate(0.95) contrast(1.08)'
    def soi(ma, tia, *cam, hd=None, **k): nv(ma, vl=SO(*(hd or []), **k)); hu(ma, *tia); cat(ma, *cam); loc(ma, LT); s[ma].update(boicanh='phe-tich', gio='dem', bc=dict(han=0.6)); s[ma].pop('dienanh', None)
    DP = dict(angry=0.45, sad=0.35); GAP = lambda sp=0.14: N(dict(spine=[sp, 0, 0], handR=[-0.06, 0.52, 0.2], handL=[0.06, 0.52, 0.2], fingR='fist', fingL='fist', head=[0.12, 0, 0]))
    RUNG = lambda ma, t=0.3: s[ma]['hk'].update(rung=[[t, 0.35]])
    # A
    cat('s01', (0, canh([2.8, 1.0, 5.6], [0, 1.75, -1.2], 50, [2.6, 1.0, 5.2])))
    soi('s03', [TTR((0, 'doan', dict(r=0.085, mau=[0.25, 0.5, 1])))], (0, xa_(2.8, 1.2, -3.4)), (3.6, S1()), (6.6, S2()))
    nv('s03', vl=SO())
    KH = [TTR((0, 'doan', dict(r=0.05, mau=[0.5, 0.8, 1])), vi='dau'), TTR((0, 'doan', dict(r=0.06, mau=[0.5, 0.8, 1])), vi='nguc'), TTR((0, 'doan', dict(r=0.06)), (6.0, 'diem', dict(r=0.08)), (8.5, 'doan', dict(r=0.07)), (11.0, 'diem', dict(r=0.08)), (13.5, 'doan', dict(r=0.08)), (15.5, 'diem', dict(r=0.09)), (17.5, 'tinh-the', dict(r=0.1)))]
    soi('s04', KH, (0, S1(0.2, -2.4)), (5.6, S2(-0.45)), (10.4, S1(-0.9, -2.2)), (15.0, S2(0.4)))
    nv('s05', vl=NV(N())); hu('s05', *DA()); cat('s05', (0, mat(-25, 1.05, 30)))
    nv('s06', vl=NV(GAP(), bieucam_co=DP)); hu('s06', *DA()); cat('s06', (0, mat(22, 1.05, 30)), (4.6, truoc(1.5, 0.9, -2.2)), (8.8, mat(-26, 1.1, 31)))
    soi('s07', [TTR((0, 'xoay', dict(r=0.1, toc=3)))], (0, S2()), hd=[GAP()], bieucam_co=DP)
    soi('s08', [TTR((0, 'xoay', dict(r=0.1, toc=4)), (1.0, 'ho-den', dict(r=0.1)))], (0, S1(-0.5, -2.0)), hd=[GAP()], bieucam_co=DP); RUNG('s08', 1.0)
    soi('s09', [TTR((0, 'ho-den', dict(r=0.1, trang=True, hut=1.6)))], (0, S2(0.45)), hd=[GAP()], bieucam_co=DP)
    soi('s10', [TTR((0, 'hoa', dict(r=0.13, toc=4)))], (0, S2(-0.3)), (2.6, S1(0.6, -2.1)))
    VAY = lambda: [TTR((0, 'ho-den', dict(r=0.09, hut=-0.6)))] + HK(0.2)
    soi('s11', VAY(), (0, xa_(-2.8, 1.25, -3.3)))
    soi('s12', VAY(), (0, S1(-0.6, -2.1)), (4.0, S2(0.4)), hd=[GAP()], bieucam_co=DP)
    soi('s13', [TTR((0, 'ho-den', dict(r=0.1)), (1.6, 'diem', dict(r=0.14))), loe([0, 0.5, -0.15], 1.6, 'lam2', 1.0)], (0, S1(0.5, -2.0)), hd=[GAP()], bieucam_co=DP); RUNG('s13', 1.6)
    nv('s14', vl=NV(GAP(0.25), bieucam_co=dict(angry=0.5, sad=0.4, aa=0.25))); hu('s14', *DA()); cat('s14', (0, mat(-24, 1.05, 31))); RUNG('s14', 0.2)
    nv('s15', vl=NV(N(None, True), bieucam_co=dict(angry=0.45))); hu('s15', *DA()); cat('s15', (0, mat(25, 1.05, 30)))
    soi('s16', [TTR((0, 'xoay', dict(r=0.09, r2=0.18, toc=6, tay=4)))], (0, S1(-0.4, -2.0)), hd=[GAP()], bieucam_co=DP)
    # B — đêm
    nv('s17', vl=NV(N())); cat('s17', (0, canh([3.2, 1.6, -4.4], [0, 0.8, 0.4], 48, [2.9, 1.5, -4.0]))); loc('s17', 'brightness(1.02)'); s['s17']['hu'] += DA()
    soi('s18', [TTR((0, 'xoay', dict(r=0.18, toc=0.9, tay=5)))], (0, S2(0.35)))
    nv('s19', vl=NV(N())); s['s19']['hu'] = [h for h in s['s19']['hu'] if h['loai'] == 'trieu-han'] + DA() + [loe([0, 0.45, -0.2], 0.3, 'lam2', 0.5)]; cat('s19', (0, canh([4.2, 2.4, -6.0], [0, 0.8, 0.6], 50, [3.9, 2.3, -5.5])))
    soi('s20', [TTR((0, 'xoay', dict(r=0.18, r2=0.34, toc=1.2, tay=5)))] + HK(0), (0, S1(0.5, -2.3)), hd=[GAP()], bieucam_co=DP)
    nv('s21', vl=NV(N(None, True), bieucam=[[0.3, dict(surprised=0.35)], [2.0, dict(sad=0.4, surprised=0.15)]])); hu('s21', *DA()); cat('s21', (0, mat(-25, 1.05, 30)))
    nv('s22', vl=NV(N(), bieucam_co=dict(sad=0.2))); hu('s22', *DA(), *HK(0)); cat('s22', (0, mat(24, 1.1, 31)), (4.6, xa_(-2.9, 1.3, -3.5)), (8.8, canh([0.25, 0.78, -0.95], [0, 0.62, -0.1], 30, [0.2, 0.76, -0.8])), (11.4, mat(-25, 1.05, 30))); loc('s22', DEM)
    nv('s23', vl=NV(N())); nv('s24', vl=NV(N())); nv('s26', vl=NV(N())); nv('s27', vl=NV(N())); nv('s43', vl=NV(N()))
    cat('s23', (0, canh([5, 4.2, -8.5], [0, 0.5, 1], 52, [8, 7.5, -14])))
    cat('s24', (0, canh([20, 18, 34], [0, 0, -4], 56, [18, 16.5, 31])))
    soi('s25', [TTR((0, 'xoay', dict(r=0.34, toc=1.5, tay=5)), (1.4, 'ho-den', dict(r=0.17, hut=2))), loe([0, 0.5, -0.15], 1.4, 'lam2', 1.6)], (0, S1(-0.35, -2.3)), hd=[GAP()], bieucam_co=dict(DP, aa=0.5)); RUNG('s25', 1.4)
    cat('s26', (0, canh([6.5, 5, -11], [0, 0.5, 0], 52, [7, 5.4, -12]))); cat('s27', (0, canh([14, 14, 27], [0, 0, 0], 56, [24, 24, 46])))
    # C — quái nhân phát hiện
    XA_H = lambda: dict(loai='trieu-han', tam=[-9, 0.8, 20], r=12, toc=1.6, n=900, cao=5)
    SOIC = lambda: dict(loai='thu', ten='soi', vi=[0.15, 0, -0.75], huong=80, lich=[[0, 'nam', {}]], dai=0.95)
    nv('s29', qn=QNd(dict(hd='quy', vi=[0, 0], huong=180, p=dict(spine=[0.35, 0, 0], handR=[-0.12, 0.45, 0.42], handL=[0.12, 0.45, 0.42], fingR='om', fingL='om')))); hu('s29', SOIC()); cat('s29', (0, canh([1.5, 0.95, -2.5], [0, 0.6, -0.3], 42, [1.35, 0.9, -2.2]))); loc('s29', DEM)
    nv('s30', qn=QNd(dung([0, 0], 180), dung([0, 0], -25, t0=1.2, tu_huong=180, xoay=0.5), bieucam=[[0.3, dict(surprised=0.5, sad=0.2)]])); hu('s30', XA_H()); cat('s30', (0, matq(-23, 1.1, 31)), (1.2, canh([-2.0, 1.5, 3.0], [0, 1.2, 0], 44, [-1.9, 1.45, 2.7])))
    nv('s31', qn=QNd(di([0, 0], [-3.4, 7], 0, 2.6), dung([-3.4, 7], -25, t0=2.6), bieucam_co=dict(surprised=0.4))); hu('s31', XA_H()); cat('s31', (0, canh([2.2, 1.9, -3.0], [-3.6, 1.2, 9], 50, [1.6, 1.85, -1.0])))
    nv('s32', qn=QNd(dung([-3.4, 7], -25), bieucam_co=dict(surprised=0.45, sad=0.45))); hu('s32', XA_H()); cat('s32', (0, matq(-24, 1.05, 31)))
    # D — xung khiếu lần ba, bốn
    soi('s33', [TTR((0, 'ho-den', dict(r=0.15, trang=True, hut=1.2)), (2.4, 'xoay', dict(r=0.16, toc=1.0, tay=4)))] + HK(0), (0, S1(0.55, -2.2)))
    nv('s34', vl=NV(N(None, True), bieucam=[[0.2, dict(angry=0.6)]])); hu('s34', *DA()); cat('s34', (0, mat(-24, 1.05, 30)), (4.2, truoc(1.5, 0.9, -2.2)), (6.6, mat(24, 1.0, 29)))
    soi('s35', [TTR((0, 'xoay', dict(r=0.16, toc=1.5, tay=4)), (1.0, 'diem', dict(r=0.16))), loe([0, 0.5, -0.15], 1.0, 'lam2', 0.9)], (0, S2(0.35)), hd=[GAP()], bieucam_co=DP); RUNG('s35', 1.0)
    soi('s36', [TTR((0, 'tinh-the', dict(r=0.19)))], (0, S1(0.4, -2.1)), (3.4, canh([-0.3, 0.6, -1.25], [0, 0.48, -0.02], 34, [-0.22, 0.56, -1.0])))
    soi('s37', [TTR((0, 'xuc-tu', dict(r=0.16)))], (0, S1(-0.5, -2.1)))
    soi('s38', [TTR((0, 'nut', dict(r=0.18, mau=[0.3, 0.6, 1])))] + HK(0), (0, S2(-0.3)), hd=[GAP()], bieucam_co=dict(DP, aa=0.3)); RUNG('s38', 0.6)
    nv('s39', vl=NV(GAP(), bieucam_co=dict(angry=0.6, sad=0.2))); hu('s39', *DA()); cat('s39', (0, mat(25, 1.0, 30)))
    THANG = [loe([0.62, 0.3 + i * 0.1, -0.1], 0.5 + i * 0.5, 'do' if i in (0, 3, 6) else 'lam2', 0.12 if i in (0, 3, 6) else 0.07) for i in range(9)]
    for h in THANG: h['den'] = 30
    soi('s40', [TTR((0, 'tinh-the', dict(r=0.1)))], (0, S1(-0.5, -2.3)), (5.4, canh([0.9, 0.9, -2.0], [0.1, 0.66, 0], 36, [0.8, 0.86, -1.85])), (10.2, xa_(-2.9, 1.3, -3.4)), (15.4, S2(0.35)))
    soi('s41', [TTR((0, 'tinh-the', dict(r=0.13))), TTR((0, 'doan', dict(r=0.05)), (2.0, 'xoay', dict(r=0.12, toc=5, tay=4)), vi='nguc', tu=1.2)], (0, S1(0.45, -2.1)), hd=[GAP()], bieucam_co=DP)
    soi('s42', [TTR((0, 'bup', dict(r=0.15, toc=1)), vi='nguc'), TTR((0, 'xuc-tu', dict(r=0.09)))], (0, S2(-0.4, 0.55)), (2.6, S1(0.5, -2.0)), hd=[GAP()], bieucam_co=DP)
    cat('s43', (0, canh([5.5, 3.6, -9], [0, 0.6, 2], 50, [4.4, 2.8, -7])))
    # E — sáng hôm sau
    nv('s44', vl=NV(N(None, True), mau=[0.9, 0.93, 0.97], bieucam_co=dict(sad=0.35))); hu('s44', *DA()); cat('s44', (0, mat(-25, 1.05, 30)), (4.6, xa_(2.9, 1.3, -3.5)))
    soi('s45', [TTR((0, 'tinh-the', dict(r=0.14)))] + HK(0), (0, S1(-0.5, -2.2)))
    soi('s46', [TTR((0, 'xuc-tu', dict(r=0.14)))], (0, S1(0.5, -2.2)), (5.6, S2(-0.35)))
    nv('s47', vl=NV(N(None, False), N(None, True, t0=0.8), bieucam=[[0.8, dict(surprised=0.15)], [2.4, dict(happy=0.12)]])); hu('s47', *DA()); cat('s47', (0, mat(23, 1.05, 30)), (5.0, truoc(-1.5, 0.95, -2.2)), (9.8, mat(-25, 1.05, 30)), (14.6, xa_(2.8, 1.25, -3.3)))
    G = [0, 0.3]
    nv('s48', vl=VL(dung(G, 180), dung(G, -160, t0=5.2, tu_huong=180, xoay=0.5))); hu('s48', *DA()); cat('s48', (0, mat(-25, 1.1, 31)), (4.6, canh([1.9, 1.45, -2.6], [0, 1.1, 0.3], 42, [1.7, 1.42, -2.3])), (8.6, mat(24, 1.05, 30)))
    nv('s49', vl=VL(dung([-0.4, 0.3], 180))); cat('s49', (0, canh([1.5, 1.5, 3.9], [0.4, 3.2, -20], 50, [1.3, 1.5, 3.3])))
    # F — Đằng Hoá Nguyên ngoài bìa rừng (+x), nhìn vào rừng (−x)
    DV = [9, 0]; H = 6.0
    matd = lambda goc, xa=1.1, fov=31, lech=-0.06: dict(vi=dict(nv='dh', bo='dau', goc=goc, xa=xa, cao=0), nhin=dict(nv='dh', bo='dau', lech=[0, lech, 0]), fov=fov)
    DUNGD = lambda **k: dict(hd='dung', vi=DV, huong=-90, tay='sau', cao=H, **k); DH = lambda *h, **k: dict(dict(ma='dang-hoa-nguyen', hd=list(h) or [DUNGD()], bieucam_co=dict(angry=0.5)), **k)
    KD = lambda: [dict(loai='hat-linh', tam=[9, H + 1, 0], r=0.9, cao=1.8, n=40, mau='tim')]; RONG = lambda: canh([14.5, 7.3, 4.6], [3, 6.0, -1.5], 50, [13.9, 7.2, 4.1])
    for ma in ('s50', 's51', 's52', 's53', 's54'): loc(ma, 'brightness(1.12) saturate(0.85)')
    nv('s50', dh=DH(dict(hd='dung-kiem', duong=[[0, 40, 30, 14], [0.9, 24, 16, 6], [1.3, 9, H, 0], [4, 9, H, 0]], lech=0, p=dict(handR=[-0.15, 1.0, -0.15], handL=[0.15, 1.0, -0.15])), DUNGD(t0=1.6))); hu('s50', KHI([26, 18, 7], [9, H + 1, 0], 0.6, 1.8, (0.6, 0.3, 0.9), 0.08, 2), loe([9, H + 1, 0], 1.3, 'tim', 1.4)); cat('s50', (0, canh([13.5, 5.2, 5.6], [7.5, 6.8, -0.5], 48, [12.8, 5.4, 4.8])))
    nv('s51', dh=DH(bieucam_co=dict(angry=0.5, sad=0.3))); hu('s51', *KD()); cat('s51', (0, matd(24)))
    nv('s52', dh=DH(tt(DV, -90, cao=H, **TAY))); hu('s52', *KD(), KHI([8.6, H + 1.0, 0], [-3, 4, -4], 0.6, None, (0.6, 0.3, 0.9), 0.06, 2)); cat('s52', (0, RONG()), (4.4, matd(-25)), (8.6, canh([1.5, 8.2, 5.5], [9, 6.9, 0], 44, [2.2, 8.0, 4.9])))
    nv('s53', dh=DH(bieucam=[[0, dict(angry=0.35)], [9.0, dict(sad=0.35, angry=0.45)]])); hu('s53', *KD()); cat('s53', (0, matd(24)), (4.8, RONG()), (9.4, matd(-24, 1.05)), (14.6, canh([4.6, 6.5, 2.8], [9, 6.95, 0], 40, [5.0, 6.55, 2.5])))
    nv('s54', dh=DH(DUNGD(), dict(hd='dung-kiem', t0=1.4, duong=[[1.4, 9, H, 0], [2.3, -22, 3.5, -7], [3.6, -40, 3, -12]], lech=0, p=dict(handR=[-0.15, 1.0, -0.15], handL=[0.15, 1.0, -0.15])), bieucam=[[0.8, dict(angry=0.6)]])); hu('s54', *KD(), KHI([8, H + 1, -0.3], [-22, 4, -7], 1.4, 3.0, (0.6, 0.3, 0.9), 0.08, 2)); cat('s54', (0, RONG()))
    # G — quan tài
    QCAM = canh([2.1, 1.35, 1.7], [0.35, 0.75, 0.5], 42, [1.9, 1.3, 1.55]); LOI = lambda tu: [CAU((0.6, 0.25, 1.0), 0.05, vi=[0.74, 1.07, 0.55], tu=tu), loe([0.74, 1.07, 0.55], tu, 'tim', 0.4)]
    for ma in ('s55', 's56', 's57', 's58', 's59'): loc(ma, 'brightness(1.05) saturate(0.85) contrast(1.08)')
    hu('s55'); cat('s55', (0, canh([3.2, 1.9, 4.8], [0, 0.45, 0], 46, [2.7, 1.6, 4.0]))); cat('s56', (0, canh([1.9, 1.1, 2.2], [0.1, 0.7, 0.2], 42, [1.75, 1.05, 2.0]))); cat('s57', (0, QCAM))
    hu('s58', *LOI(0.8)); cat('s58', (0, canh([1.75, 1.3, 1.45], [0.6, 0.98, 0.55], 38, [1.65, 1.28, 1.35])))
    hu('s59', *LOI(-3)); cat('s59', (0, canh([2.9, 1.5, 3.6], [0.1, 0.65, 0.2], 44, [2.6, 1.4, 3.2])), (5.0, QCAM), (8.8, canh([-2.4, 1.3, 3.2], [0.2, 0.7, 0.2], 44, [-2.1, 1.25, 2.9])))
    for c in s['s59']['chu']: c.update(tu=10.4, den=12.8)
    import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import luot_may; luot_may.luot(S)
