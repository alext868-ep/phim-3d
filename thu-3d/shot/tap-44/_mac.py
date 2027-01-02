# Tập 44 — Mac dàn cảnh lại 02/01/2027 (_viet.py gọi sau cùng).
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
    DP = dict(angry=0.45, sad=0.35); FX = lambda ma, **k: s[ma].update(k)
    def M(n, goc, xa=1.05, fov=31, lech=-0.06, cao=0): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def NG(n, goc, xa=2.3, fov=42, cao=0.1, lech=-0.12): return dict(vi=dict(nv=n, bo='nguc', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='nguc', lech=[0, lech, 0]), fov=fov)
    RUNG = lambda ma, t=0.3: s[ma]['hk'].update(rung=[[t, 0.35]])
    def sach(*ma):
        for m in ma: s[m]['hk'].pop('rung', None); s[m].pop('dienanh', None)
    # ---------- A, B: rừng Man Hoang — Đằng Hoá Nguyên bị đuổi ----------
    R_ = 'brightness(1.08) saturate(1.3) contrast(1.07)'; DHN = lambda *h, **k: dict(dict(ma='dang-hoa-nguyen', hd=list(h)), **k); TK = lambda *h, **k: dict(dict(ma='thi-khoi-a-moc', hd=list(h)), **k); TM = lambda *h, **k: dict(dict(ma='thi-mi', hd=list(h)), **k); D_ = dung
    SUONG = lambda vi, den=None, n=26: [dict({'loai': 'khoi', 'vi': [vi[0] + dx, vi[1], vi[2] + dz], 'cao': 2.8, 'n': n + 16, 'co': 1.3, 'a': 1.0, 'gio': 0.1, 'mau': [0.045, 0.035, 0.06], 'toc': 0.3}, **({'den': den} if den is not None else {})) for dx, dz in ((0, 0), (0.7, 0.3), (-0.5, -0.4))]
    TAYK = lambda **k: dict({'loai': 'ban-tay-khi', 'mau': 'tim-den', 'dich': 'dh'}, **k); AN = dict(loai='suong-den', nv='tk', tu=-3, an=-3)
    for m in range(3, 25): loc('s%02d' % m, R_)
    cat('s01', (0, canh([3, 30, 40], [0, 0, -2], 52, [2, 26, 35])), (3.4, canh([16, 15, 22], [0, 0, -2], 48, [14, 13, 19])), (6.6, canh([-9, 7, 15], [0, 1, -3], 50, [-7.5, 6, 12.5])))
    nv('s03', dh=DHN(di([-3.2, 0.5], [0, 0.5], 0, 3.6), D_([0, 0.5], 90, t0=3.6))); cat('s03', (0, canh([0.6, 1.0, 3.6], [-1.9, 1.15, 0.5], 46, [1.5, 1.05, 3.4])))
    nv('s04', dh=DHN(D_([0, 0.5], 90), bieucam=[[0, dict(surprised=0.2)], [0.9, dict(happy=0.55)]])); cat('s04', (0, M('dh', -24)))
    nv('s05', dh=DHN(D_([0, 0.5], 90), bieucam_co=dict(surprised=0.35))); hu('s05', dict(loai='la-bay', tam=[0.5, 0.2, 0.4], r=5, n=70, toc=5, cao=3)); cat('s05', (0, canh([-2.9, 1.0, 3.4], [0.9, 1.35, 0], 50, [-2.6, 1.0, 3.1])))
    nv('s06', dh=DHN(D_([0, 0.5], 90), di([0, 0.5], [-1.5, 0.8], 0.5, 1.5, lui=True, huong_co=90), D_([-1.5, 0.8], 90, t0=1.5), bieucam=[[0.1, dict(surprised=0.6)]])); hu('s06', dict(loai='la-bay', tam=[0, 0.2, 0.4], r=5, n=50, toc=4, cao=3)); cat('s06', (0, M('dh', 24, 1.15)), (1.1, canh([1.7, 1.1, 3.0], [-0.9, 1.2, 0.7], 42)))
    nv('s07', dh=DHN(D_([-1.5, 0.8], 90), bieucam_co=dict(surprised=0.5)), tk=TK(dict(hd='dung-kiem', duong=[[0, 6.5, 0.5, -0.3], [3.4, 3.6, 0.5, 0.1]], lech=-90))); hu('s07', AN, *SUONG([4.6, 0, -0.1]), dict(loai='ban-tay-khi', mau='tim-den', nv='tk', dich_vi=[-0.35, 1.3, 0.7], tu=1.5, lon=0.85)); cat('s07', (0, canh([-3.4, 1.75, 2.5], [2.6, 1.2, 0.2], 46, [-3.1, 1.7, 2.3])), (2.3, canh([1.2, 0.95, 3.3], [0.2, 1.25, 0.5], 46, [0.9, 1.0, 3.0])))
    nv('s08', dh=DHN(D_([-1.5, 0.8], 90), bieucam=[[0, dict(surprised=0.4)], [0.6, dict(surprised=0.75, sad=0.35)]])); cat('s08', (0, M('dh', -22, 1.0)))
    nv('s09', dh=DHN(D_([-2.6, 1.0], 90), bieucam_co=dict(surprised=0.7)), tk=TK(dict(hd='dung-kiem', duong=[[0, 3.6, 0.5, 0.1], [1, 3.6, 0.5, 0.1]], lech=-90))); hu('s09', AN, *SUONG([3.8, 0, 0]), TAYK(nv='tk', tu=0.3, chop=1.9, lon=2.3)); cat('s09', (0, canh([-4.9, 0.7, 3.3], [0.1, 1.9, 0.4], 54, [-4.5, 0.75, 3.1])), (2.0, canh([0.6, 2.9, 3.6], [-2.3, 1.2, 0.9], 48)))
    nv('s10', dh=DHN(D_([-2.6, 1.0], 90), D_([-2.6, 1.0], -90, t0=2.2, tu_huong=90, xoay=0.4), di([-2.6, 1.0], [-8.6, 1.8], 2.7, 5.6), D_([-8.6, 1.8], -90, t0=5.6), bieucam=[[0.3, dict(happy=0.25, sad=0.75)], [2.4, dict(surprised=0.4, sad=0.4)]])); hu('s10', *SUONG([3.4, 0, 0])); cat('s10', (0, M('dh', 23)), (2.3, canh([-10.2, 1.1, 3.4], [-4.4, 1.25, 0.8], 46, [-11.2, 1.15, 3.5])), (5.6, M('dh', -25, 1.1)))
    nv('s11', dh=DHN(D_([-2.6, 1.0], -90), dict(hd='dung', vi=[200, 200], huong=0, t0=0.6)), tk=TK(dict(hd='dung-kiem', duong=[[0, 3.6, 0.5, 0.1], [1, 3.6, 0.5, 0.1]], lech=-90))); hu('s11', AN, *SUONG([3.8, 0, 0]), loe([-2.6, 1.2, 1.0], 0.5, 'vang', 0.7), dict(loai='ban-tay-khi', mau='tim-den', nv='tk', dich_vi=[-2.6, 1.3, 1.0], tu=-2, chop=-0.2, tan=1.5, lon=2.0)); cat('s11', (0, canh([-5.2, 1.3, 4.0], [-0.4, 1.5, 0.4], 50, [-5.0, 1.3, 3.8])))
    # ngoài bìa rừng (+x là đất trống), Đằng Hoá Nguyên lơ lửng cao H, chạy ra xa (+x)
    DV = [9, 0]; H = 6.0; NG_ = 'brightness(1.1) saturate(0.9) contrast(1.04)'
    for m in ('s12', 's13', 's14', 's15'): s[m].update(boicanh='man-hoang', gio='chang-vang', bc=dict(ngoai=True)); s[m].pop('dienanh', None); loc(m, 'brightness(1.1) saturate(0.85)')
    BAY_ = dict(handR=[-0.22, 0.84, -0.1], handL=[0.22, 0.84, -0.1], fingR='relax', fingL='relax', spine=[0.12, 0, 0])
    nv('s12', dh=DHN(D_(DV, 90, cao=H), bieucam=[[0, dict(sad=0.3)], [1.2, dict(surprised=0.85)]])); hu('s12', loe([9, H + 1.1, 0], 0, 'vang', 0.9), dict(loai='ban-tay-khi', mau='tim-den', dich='dh', troi=5, tu=0.9, chop=2.5, lon=2.2)); cat('s12', (0, canh([13.6, 6.6, -4.4], [8.4, 7.5, 0.2], 48, [13.0, 6.6, -4.0])), (2.3, canh([11.8, 5.4, -2.6], [8.8, 7.5, 0], 52)))
    nv('s13', dh=DHN(tt(DV, 90, cao=H, handR=[-0.08, 1.24, 0.42], handL=[0.18, 0.95, 0.12], fingR='chi'), dict(hd='dung-kiem', duong=[[2.0, 9, H, 0], [3.0, 38, 8.5, -4]], lech=0, t0=2.0, p=BAY_), bieucam_co=dict(angry=0.5, surprised=0.2)))
    hu('s13', dict(loai='vat-bay', ten='da-thu', duong=[[0.3, 9.25, 6.9, -0.25], [1.0, 10.0, 7.9, -1.1], [1.7, 9.15, 7.0, 0]], co=1.0, xoay=1.4, cung=0.1, hien=0.3, den=1.8), loe([10.0, 7.9, -1.1], 0.9, 'vang', 0.6), dict(loai='hao-quang', nv='dh', tu=1.6, mau='vang'), dict(loai='quang-do', vi=[9, H + 1.1, 0], r=1.1, tu=1.6, den=2.1), dict(loai='vet-sang', a=[9, H + 1, 0], b=[38, 9.5, -4], tu=2.0, mau='vang'), dict(loai='ban-tay-khi', mau='tim-den', dich_vi=[9, H + 1.2, 0], troi=5, tu=1.1, chop=2.1, tan=3.2, lon=2.2)); cat('s13', (0, canh([12.1, 7.35, -2.3], [9.3, 7.25, -0.05], 42)), (1.9, canh([7.2, 8.0, -7.2], [13.5, 7.0, 0], 52)))
    nv('s14', dh=DHN(dict(hd='dung-kiem', duong=[[0, 9, H + 1, 0], [3.6, 20, H + 2, -1]], lech=0, p=BAY_), bieucam=[[0, dict(angry=0.3)], [0.6, dict(surprised=0.5, sad=0.6, aa=0.35)]])); hu('s14', dict(loai='hao-quang', nv='dh', tu=0, mau='vang'), dict(loai='suong-mau', nv='dh', tu=0.8)); cat('s14', (0, M('dh', -26, 1.2, 33)), (2.0, NG('dh', 32, 2.6, 44)))
    # ---------- C: thi khôi, thi mị ----------
    nv('s15', tk=TK(D_(DV, 90, cao=H), D_(DV, -90, cao=H, t0=3.8, tu_huong=90, xoay=0.8))); hu('s15', *[dict(h, a=0.9) for h in SUONG([9, H - 0.3, 0], 1.0, 40)], dict(loai='hat-linh', tam=[9, H + 1, 0], r=0.7, cao=1.8, n=30, mau='tim')); cat('s15', (0, canh([13.0, 6.7, -3.0], [9, 7.0, 0], 44, [12.5, 6.7, -2.7])), (2.6, M('tk', 24, 1.1)), (4.0, canh([12.4, 7.0, 2.8], [8.6, 6.9, 0], 42)))
    nv('s16', tk=TK(dict(hd='dung-kiem', duong=[[0, -6.5, 1.1, 2.4], [2.3, 0.5, 0.3, 0], [2.5, 0.5, 0, 0]], lech=0, p=BAY_), tt([0.5, 0], 0, 2.5, handR=[-0.2, 0.84, 0.02], handL=[0.2, 0.84, 0.02], head=[0.4, 0, 0]))); cat('s16', (0, canh([3.4, 1.6, 5.4], [-2.6, 1.5, 1.2], 50, [3.0, 1.5, 4.8])), (2.5, canh([1.3, 0.75, 1.9], [0.45, 1.35, 0], 40)))
    KHE = lambda tu: dict(loai='vet-nut', vi=[0.5, 0.02, 0.7], huong=-90, dai=7, tu=tu, toc=1.6, rong=1.8); K0 = [0.5, 0]
    nv('s17', tk=TK(tt(K0, 0, handR=[-0.36, 1.5, 0.28], handL=[0.36, 1.5, 0.28], fingR='fist', fingL='fist'), tt(K0, 0, 0.55, handR=[-0.5, 0.95, 0.42], handL=[0.5, 0.95, 0.42], fingR='palm', fingL='palm', spine=[0.15, 0, 0]), bieucam_co=dict(angry=0.35))); hu('s17', KHE(0.7), dict(loai='bui-no', vi=[0.5, 0.1, 2.6], tu=0.75, co=0.7, mau=[0.3, 0.26, 0.2]), dict(loai='bui-no', vi=[0.6, 0.1, 5.0], tu=1.5, co=0.6, mau=[0.3, 0.26, 0.2])); cat('s17', (0, NG('tk', 20, 2.2, 44, -0.25, 0)), (0.75, canh([3.6, 2.9, 7.6], [0.3, 0.5, 2.2], 52, [3.4, 2.8, 7.2]))); s['s17']['hk'].update(rung=[[0.7, 0.5]])
    nv('s18', tk=TK(D_(K0, 0)), tm=TM(dict(hd='dung-kiem', duong=[[0.3, 0.6, -1.7, 2.9], [0.8, 0.7, 0.9, 2.9], [1.15, 1.0, 0, 3.1]], lech=0, p=dict(handR=[-0.3, 1.5, 0.3], handL=[0.3, 1.5, 0.3], fingR='claw', fingL='claw')), di([1.0, 3.1], [3.6, 5.2], 1.25, 2.8), D_([3.6, 5.2], 50, t0=2.8))); hu('s18', KHE(-5), dict(loai='bui-no', vi=[0.6, 0.1, 2.9], tu=0.35, co=0.6, mau=[0.3, 0.26, 0.2])); cat('s18', (0, canh([-2.2, 0.9, 6.3], [0.8, 1.0, 2.4], 50, [-1.9, 0.95, 6.1])))
    LONG = lambda tu=-3, **k: dict(loai='man-sang', vi=[0.5, 0, 0], r=6, tu=tu, mau=0x8a50c8, **k); TV = [3.1, 2.9]
    nv('s19', tk=TK(tt(K0, 35, handR=[-0.2, 1.3, 0.38], handL=[0.2, 0.84, 0.02], fingR='palm')), tm=TM(di([2.4, 3.6], [4.1, 4.1], 0, 1.5), dict(hd='bi-day', vi=[4.1, 4.1], huong=40, den=TV, bay=0.5, t0=1.5))); hu('s19', KHE(-5), LONG(0.3), loe([4.5, 1.2, 4.5], 1.5, 'tim', 0.9)); cat('s19', (0, canh([-5.2, 3.2, 9.6], [1.6, 1.4, 1.2], 54, [-4.9, 3.1, 9.0])), (1.4, canh([6.2, 1.2, 1.7], [3.7, 1.0, 3.9], 48)))
    QUY = lambda lay=0, **k: dict(hd='quy', vi=TV, huong=-143, **(dict(lay=lay) if lay else {}), **k)
    nv('s20', tm=TM(QUY(0.5), bieucam_co=dict(sad=0.6))); hu('s20', KHE(-5), LONG()); cat('s20', (0, canh([1.5, 0.75, 3.9], [3.0, 0.6, 2.85], 44, [1.65, 0.75, 3.75])))
    def DOI(ma, tkh=None, tmh=None, long=True, bk=None, bm=None, khu=None): nv(ma, tk=TK(*(tkh or [D_(K0, 37)]), bieucam=bk or [[0, {}]]), tm=TM(*(tmh or [QUY()]), bieucam=bm or [[0, dict(sad=0.5, surprised=0.3)]])); hu(ma, KHE(-5), *([LONG(**({'khu': khu} if khu else {}))] if long else []))
    OTS = canh([4.5, 1.55, 4.0], [0.9, 1.15, 0.3], 42, [4.3, 1.5, 3.8]); HAI = canh([-1.6, 1.3, 4.6], [1.8, 0.85, 1.4], 46, [-1.4, 1.3, 4.2])
    DOI('s21', [tt(K0, 37, handR=[-0.2, 0.84, 0.03], handL=[0.2, 0.84, 0.03]), tt(K0, 37, 9.6, handR=[-0.14, 1.16, 0.32], handL=[0.2, 0.84, 0.03], fingR='chi')]); cat('s21', (0, M('tk', -24, 1.1)), (4.2, OTS), (8.4, M('tm', 24, 1.15)), (11.2, M('tk', 24, 1.05)), (15.2, HAI), (18.2, M('tk', -23, 1.0)))
    DOI('s22', None, [QUY()], bm=[[0, dict(surprised=0.75, sad=0.5)]]); cat('s22', (0, M('tm', -24, 1.05)))
    DOI('s23', [tt(K0, 37, handR=[-0.4, 1.3, 0.35], handL=[0.2, 0.84, 0.03], fingR='palm'), D_(K0, 37, t0=0.9)], khu=0.5, bm=[[0, dict(sad=0.4)], [9.0, dict(happy=0.5, surprised=0.3)]]); cat('s23', (0, HAI), (2.6, M('tk', 24, 1.05)), (6.0, OTS), (9.2, M('tm', 24, 1.1)), (11.0, M('tk', -24, 1.0)))
    DOI('s24', [D_(K0, 37), di(K0, [4.6, 1.6], 1.9, 3.7)], [QUY(), D_(TV, -143, t0=0.5), di(TV, [9.2, 4.0], 1.2, 3.7)], long=False, bm=[[0, dict(happy=0.7)]]); cat('s24', (0, M('tm', -24, 1.25, 34)), (1.1, canh([-2.2, 1.5, 5.6], [3.0, 0.95, 1.9], 50, [-1.8, 1.5, 5.3])))
    # ---------- D, E: phế tích ----------
    X_ = 'brightness(1.02) saturate(0.95) contrast(1.05)'
    nv('s25', qn=QNd(D_([0, 0], -60), bieucam_co=dict(sad=0.4, surprised=0.15))); s['s25']['bc'] = dict(han=0.3); sach('s25'); loc('s25', 'brightness(0.82) saturate(0.8) contrast(1.08)'); cat('s25', (0, matq(-24, 1.3, 33)))
    for m in ('s26', 's29', 's30', 's32', 's33', 's34', 's35'): loc(m, X_)
    nv('s26', vl=VL(D_([0, 0], 90), bieucam=[[0, {}], [12.0, dict(angry=0.35)]])); cat('s26', (0, mat(-25, 1.1, 31)), (4.4, canh([3.2, 1.25, 2.6], [-0.1, 1.05, 0], 42, [2.9, 1.22, 2.4])), (8.6, mat(24, 1.05, 30)), (12.4, canh([-2.1, 1.75, 1.3], [5, 1.35, -0.6], 46, [-1.9, 1.72, 1.15])), (15.8, mat(-24, 1.0, 29)))
    CD = lambda x, y, z, n, **k: [CAU(vi=[x + dx, y + dy, z], **k) for dx, dy in {1: [(0, 0)], 2: [(-0.13, 0), (0.13, 0.03)], 3: [(-0.22, 0), (0, 0.06), (0.22, -0.02)]}[n]]
    nv('s27', vl=VL(tt([0, 0], 90, handR=[-0.1, 1.3, 0.42], handL=[0.18, 0.9, 0.08], fingR='chi'), di([0, 0], [1.2, 0], 0.5, 1.5), D_([1.2, 0], 90, t0=1.5))); hu('s27', *CD(1.95, 1.72, 0.12, 1, den=1.7), *CD(1.95, 1.72, 0.12, 2, tu=1.7), loe([1.95, 1.74, 0.12], 1.7, 'do', 0.35)); cat('s27', (0, canh([3.5, 1.45, 2.2], [1.3, 1.45, 0], 42, [3.3, 1.45, 2.05])), (2.9, mat(-24, 1.05, 30))); loc('s27', DEM)
    DB = lambda a, b, t1: [dict(CAU(), duong=[[0, a[0] + d, 1.78, a[1]], [t1, b[0] + d, 1.78, b[1]]]) for d in (0.55, 0.8)]
    nv('s28', vl=VL(di([0, 0], [5.6, 0], 0, 4))); hu('s28', *DB([0, 0.1], [5.6, 0.1], 4)); cat('s28', (0, dict(vi=dict(nv='vl', bo='nguc', goc=42, xa=2.7, cao=0.05), nhin=dict(nv='vl', bo='nguc', lech=[0.2, 0.05, 0]), fov=44))); loc('s28', DEM)
    DAL = [dict(loai='vat', ten='tang-da', vi=[x, 0.25, z], co=c) for x, z, c in ((3.5, 3.4, 1.2), (7, -3.4, 1.6), (11, 3.8, 2.1), (15, -3.6, 1.5), (19, 3.9, 2.0), (5.5, -4.0, 1.9), (9, 4.6, 1.4))]
    nv('s29', vl=VL(D_([0, 0], 90), bieucam_co=dict(surprised=0.2))); hu('s29', *DAL); cat('s29', (0, canh([-2.5, 1.9, 1.3], [9, 1.3, -0.3], 52, [-2.2, 1.85, 1.1])), (3.4, mat(24, 1.1, 31)))
    nv('s30', vl=VL(D_([0, 0], 90), di([0, 0], [1.5, 0], 2.3, 3.7), bieucam_co=dict(angry=0.3))); hu('s30', *DAL); cat('s30', (0, mat(-25, 1.05, 30)))
    nv('s31', vl=VL(D_([0, 0], 90))); hu('s31', *CD(0.72, 1.72, 0.2, 2)); cat('s31', (0, canh([2.0, 1.5, 1.7], [0.3, 1.5, 0.05], 42, [1.85, 1.5, 1.55]))); loc('s31', DEM)
    nv('s32', vl=VL(di([-6, 0], [6.5, 0], 0, 11))); hu('s32'); s['s32']['hk'].pop('va', None); cat('s32', (0, canh([-1, 2.4, 9.5], [-3.5, 1.1, 0], 50, [0, 2.4, 9.5])), (3.8, dict(vi=dict(nv='vl', bo='nguc', goc=30, xa=2.8, cao=0), nhin=dict(nv='vl', bo='nguc', lech=[0, -0.05, 0]), fov=42)), (7.6, canh([2.2, 1.7, -1.4], [9, 1.2, 0.3], 50)))
    nv('s33', vl=VL(di([-1.5, 0], [0, 0], 0, 0.9), dict(hd='bi-day', vi=[0, 0], huong=70, den=[-0.7, -0.35], bay=0.5, t0=1.15), D_([-0.7, -0.35], 70, t0=1.9), bieucam=[[1.0, dict(surprised=0.5)], [2.2, dict(angry=0.4)]])); cat('s33', (0, canh([-1.5, 1.05, 3.5], [0.9, 0.95, 0.3], 50, [-1.3, 1.05, 3.3])), (2.3, mat(-24, 1.1, 31)))
    for h in s['s33']['hu']:
        if h['loai'] == 'ran-nuoc': h.update(mau=[0.16, 0.34, 0.2], dai=2.1)
    s['s34']['hu'] = DAL[1:5]; nv('s34', vl=VL(D_([0, 0], 90))); cat('s34', (0, canh([-2.5, 1.95, 1.3], [7, 0.9, -1.0], 54, [-2.3, 1.9, 1.15])))
    nv('s35', vl=VL(di([-0.6, 0], [0.3, 0], 0, 0.6), dict(hd='bi-day', vi=[0.3, 0], huong=90, den=[-0.8, 0], bay=0.5, t0=0.7), D_([-0.8, 0], 90, t0=1.5), bieucam=[[0.6, dict(surprised=0.5)], [2.2, dict(angry=0.45)]])); cat('s35', (0, canh([-1.2, 0.95, 3.3], [0.7, 0.7, 0], 50, [-1.1, 0.95, 3.1])), (3.0, mat(-24, 1.05, 30)), (5.6, canh([2.6, 1.0, 2.0], [-0.7, 1.05, 0], 42, [2.4, 1.0, 1.9])))
    nv('s36', vl=VL(D_([0, 0], 90), bieucam_co=dict(sad=0.2))); hu('s36', *CD(0.72, 1.66, 0.2, 2)); cat('s36', (0, canh([1.35, 1.66, 1.0], [0.5, 1.6, 0.1], 38, [1.25, 1.66, 0.9])), (3.2, mat(24, 1.05, 30))); loc('s36', DEM)
    # ---------- F: hố tổ ong ----------
    B0 = [-23.6, 0]; HO = dict(r=22, sau=6, han=0.6); NGAY = ('s44', 's45', 's46', 's63', 's64', 's65', 's66', 's71', 's72', 's73')
    for x in S:
        if x['boicanh'] == 'ho-to-ong': x['bc'] = dict(x['bc'], han=0.12 if x['ma'] in NGAY else 0.45); loc(x['ma'], X_ if x['ma'] in NGAY else 'saturate(0.95) brightness(1.3)')
    nv('s37', vl=VL(di([-33, 0], [-28.5, 0], 0, 3.4), D_([-28.5, 0], 90, t0=3.4))); cat('s37', (0, canh([-36.5, 2.4, -2.2], [-14, 1.0, 1.5], 54, [-34.5, 2.3, -1.9])))
    nv('s38', vl=VL(D_(B0, 90))); cat('s38', (0, canh([-26.2, 2.3, 1.7], [-4, -4.2, -2], 56, [-28.5, 8.5, 3.2])))
    nv('s39', vl=VL(D_(B0, 90), bieucam_co=dict(surprised=0.2, sad=0.1))); cat('s39', (0, mat(-25, 1.05, 30)), (3.2, canh([-25.4, 1.9, -1.1], [-12, -5.0, 1.5], 50, [-25.1, 1.9, -0.95])))
    nv('s40', vl=VL(D_(B0, 90))); s['s40']['bc'] = dict(HO, khi=[[0, 9, 0.9]]); cat('s40', (0, canh([-21.8, 1.2, 1.2], [-10, -6, -1], 50, [-21.0, 0.2, 1.0])))
    nv('s41', vl=VL(tt(B0, 90, spine=[0.22, 0, 0], head=[0.1, 0, 0], handR=[-0.2, 0.86, 0.06], handL=[0.2, 0.86, 0.06]), bieucam=[[0, {}], [1.5, dict(surprised=0.55)]])); hu('s41', *CD(-22.75, 1.52, 0.2, 2, den=1.4), *CD(-22.75, 1.52, 0.2, 3, tu=1.4), loe([-22.75, 1.56, 0.2], 1.3, 'do', 0.6)); cat('s41', (0, canh([-21.8, 1.45, 1.35], [-23.1, 1.42, 0.1], 42, [-21.95, 1.45, 1.25])), (3.1, mat(58, 1.1, 31)))
    V_ = lambda a, r=23.6: [round(-math.cos(math.radians(a)) * r, 2), round(math.sin(math.radians(a)) * r, 2)]
    VG = [(i * 30, i * 0.8) for i in range(7)]; CU = V_(180)
    nv('s42', vl=VL(*[di(V_(a), V_(b), t, t2) for (a, t), (b, t2) in zip(VG, VG[1:])], D_(CU, -90, t0=4.8), bieucam=[[4.6, dict(surprised=0.25)], [5.6, dict(happy=0.3)]])); BAQ = lambda d, den: dict(CAU(), duong=[[t, V_(a + 2, 23.5)[0] + d, 1.78, V_(a + 2, 23.5)[1]] for a, t in VG], den=den); CX = [CU[0] - 0.75, CU[1] + 0.2]
    hu('s42', *[BAQ(d, 4.6) for d in (-0.2, 0, 0.2)], *CD(CX[0], 1.74, CX[1], 2, tu=4.6), loe([CX[0], 1.76, CX[1]], 4.6, 'do', 0.35)); cat('s42', (0, canh([-6, 12, 31], [-6, -1, 4], 54, [4, 11, 31])), (2.5, dict(vi=dict(nv='vl', bo='nguc', goc=55, xa=2.8, cao=0.1), nhin=dict(nv='vl', bo='nguc', lech=[0, 0, 0]), fov=44)), (4.5, canh([CU[0] - 1.9, 1.5, CU[1] + 1.5], [CU[0] - 0.3, 1.5, CU[1]], 42)), (6.4, mat(-24, 1.05, 30)))
    nv('s43', vl=VL(dict(hd='toa-thien', vi=B0, huong=90), bieucam_co=dict(sad=0.1))); cat('s43', (0, canh([-21.3, 0.95, 1.9], [-23.6, 0.7, 0], 42, [-21.5, 0.92, 1.75])))
    DY = -6.0; P0 = [-14, 0]; C_ = lambda x, y, z: (lambda p: [round(p[0], 3), round(p[1], 3), round(p[2], 3)])(W(P0, 90, x, y + DY, z)); CC = lambda v, n, fov=40, v2=None, n2=None: canh(C_(*v), C_(*n), fov, C_(*v2) if v2 else None, C_(*n2) if n2 else None); DUO = lambda *h, **k: VL(*h, **k); DD = lambda **k: D_(P0, 90, cao=DY, **k); T_ = lambda t0=None, **p: tt(P0, 90, t0, DY, **p); NN = lambda p=None, mo=False, **k: dict(dict(hd='toa-thien', vi=P0, huong=90, cao=DY, mo_mat=mo, p=p), **k)
    nv('s44', vl=VL(D_(B0, 90), dict(hd='dung-kiem', duong=[[0.5, -23.6, 0, 0], [0.9, -21.5, 0.3, 0], [1.8, -14, DY, 0]], lech=0, t0=0.5, p=dict(handR=[-0.34, 1.15, 0.05], handL=[0.34, 1.15, 0.05])), DD(t0=1.8))); hu('s44', PKL([[2.0, *C_(-1.2, 1.7, 0.2)], [2.4, *C_(-0.72, 1.2, 0.35)], [4, *C_(-0.7, 1.24, 0.4)]], 'luc', tu=2.0, co=0.42), dict(loai='bui-no', vi=C_(0, 0, 0), tu=1.8, co=0.4)); cat('s44', (0, canh([-15.5, -5.2, 3.2], [-20.5, -1.6, 0], 52)), (1.7, CC((-1.5, 0.95, 2.6), (-0.15, 1.0, 0), 44, (-1.35, 0.98, 2.4))))
    nv('s45', vl=VL(T_(head=[-0.5, 0, 0], handR=[-0.2, 0.84, 0.02], handL=[0.2, 0.84, 0.02]), dict(hd='ngoi-xom', vi=P0, huong=90, cao=DY, t0=2.1))); cat('s45', (0, CC((0.9, 0.45, 1.5), (0, 1.35, 0), 44)), (2.1, CC((-1.7, 0.75, 2.0), (0, 0.6, 0.2), 42, (-1.55, 0.72, 1.85))), (5.4, CC((0.75, 1.5, -0.9), (-0.1, 0.05, 1.3), 46)), (8.2, mat(-24, 1.05, 30)))
    nv('s46', vl=VL(NN())); cat('s46', (0, CC((1.7, 0.95, 2.4), (0, 0.6, 0), 42, (1.55, 0.92, 2.2))))
    nv('s47', vl=VL(NN())); cat('s47', (0, canh([12, 8, 23], [-6, -1.5, -2], 54, [10.5, 7.4, 21])))
    CX2 = lambda n, **k: CD(C_(0, 0, 0.72)[0], C_(0, 1.12, 0)[1], 0.18, n, **k)
    nv('s48', vl=VL(NN(None, True), bieucam=[[3.8, dict(surprised=0.3)]])); s['s48']['bc'] = dict(HO, khi=[[0, 9, 0.5]]); LB = [C_(-0.18, 1.14, 0.72)]
    hu('s48', *CX2(1, den=1.9), *CX2(2, tu=1.9, den=3.9), *CX2(3, tu=3.9), loe(LB[0], 1.9, 'do', 0.3), loe(LB[0], 3.9, 'do', 0.5)); cat('s48', (0, CC((-1.35, 1.08, 1.5), (-0.05, 1.0, 0.25), 42, (-1.15, 1.06, 1.3))))
    nv('s49', vl=VL(NN(None, True), bieucam_co=dict(happy=0.4, surprised=0.2))); hu('s49', *CX2(3)); cat('s49', (0, mat(24, 1.05, 30)))
    nv('s50', vl=VL(NN(None, True))); s['s50']['bc'] = dict(HO, khi=[[-1, 9, 1.3]]); hu('s50', *CX2(3)); cat('s50', (0, CC((3.2, 1.3, 5.2), (-0.8, 0.35, 0.6), 48, (2.9, 1.2, 4.7))))
    nv('s51', vl=VL(NN(None, True), bieucam_co=dict(happy=0.25))); s['s51']['bc'] = dict(HO, khi=[[-1, 9, 0.8]]); hu('s51', *CX2(3), loe(LB[0], 1.0, 'do', 0.4), loe(LB[0], 2.5, 'do', 0.6)); cat('s51', (0, CC((1.0, 1.16, 1.75), (-0.02, 1.02, 0.3), 40, (0.85, 1.14, 1.55))))
    # ---------- G, H: nhìn xuyên thân ----------
    DU2 = C_(0, 0.42, 0.34); NG2 = C_(0, 0.72, 0.3)
    HK2 = lambda tu=0.2, n=6, r=2.6, d=0.035: [KHI(C_(math.cos(i * 6.283 / n + 0.4) * r, 0.1, math.sin(i * 6.283 / n + 0.4) * r), NG2, tu + i * 0.12, None, (0.5, 0.75, 1.0), d, 1.5) for i in range(n)]
    GP = lambda sp=0.14: NN(dict(spine=[sp, 0, 0], handR=[-0.06, 0.52, 0.2], handL=[0.06, 0.52, 0.2], fingR='fist', fingL='fist', head=[0.12, 0, 0]))
    A1 = lambda x=0.55, z=2.2: CC((x, 0.9, z), (0, 0.64, 0), 36, (x * 0.85, 0.87, z * 0.9)); A2 = lambda x=-0.4, y=0.62: CC((x, 0.78, 1.45), (0, y, 0.02), 34, (x * 0.8, 0.75, 1.28)); AX = lambda x=2.6, z=3.3: CC((x, 1.25, z), (0, 0.7, 0), 44, (x * 0.92, 1.2, z * 0.92))
    def soi2(ma, tia, *cam, hd=None, khi=0.5, **k): nv(ma, vl=SO(*(hd or [NN()]), **k)); hu(ma, *tia); cat(ma, *cam); loc(ma, LT); s[ma]['bc'] = dict(HO, han=0.3, khi=[[-1, 30, khi]]); s[ma].pop('dienanh', None)
    TN = lambda *pha, **k: TTR(*pha, **dict(dict(vi='nguc'), **k)); XANH = [0.3, 0.6, 1]
    nv('s52', vl=VL(NN())); s['s52']['bc'] = dict(HO, khi=[[-1, 9, 1.0]]); hu('s52', *HK2(0.3)); cat('s52', (0, AX()), (2.2, mat(-24, 1.1, 31)))
    soi2('s53', [TN((0, 'doan', dict(r=0.05, mau=[0.25, 0.5, 1])), (3.0, 'doan', dict(r=0.085, mau=[0.3, 0.55, 1])))] + HK2(0), (0, A1(-0.5)), (3.8, A2(0.35)))
    soi2('s54', [TN((0, 'xoay', dict(r=0.09, r2=0.17, toc=3.5, tay=4)))] + HK2(0), (0, A2(-0.35)))
    nv('s55', vl=VL(NN())); s['s55']['bc'] = dict(HO, khi=[[-1, 9, 1.0]]); hu('s55', *HK2(0, 8, 3.4, 0.06), dict(loai='trieu-han', tam=C_(0, 0.5, 0), r=14, rong=[[0, 6], [4.6, 20]], toc=2.2, n=1000, cao=2.5)); cat('s55', (0, CC((3.0, 1.9, 5.5), (0, 0.6, 0), 48, (4.6, 3.6, 8.5))), (2.6, canh([2, 5, 21], [-12, -5, 0], 52, [5, 8.5, 27])))
    cat('s56', (0, canh([8, 34, 52], [-8, -2, 0], 54, [14, 58, 78])))
    nv('s57', vl=VL(GP(0.18), bieucam=[[0, dict(sad=0.45, angry=0.3)], [2.0, dict(angry=0.7)]])); hu('s57', *HK2(0, 6, 1.9)); loc('s57', 'brightness(1.0) saturate(0.95)'); cat('s57', (0, mat(-24, 1.05, 31)), (2.1, mat(23, 1.0, 30)))
    soi2('s58', [TN((0, 'bup', dict(r=0.14, toc=1.3, mau=XANH)), (2.6, 'nut', dict(r=0.16, mau=XANH)))] + HK2(0), (0, A1(0.5, 2.1)), (2.6, A2(-0.3)), hd=[GP()], bieucam_co=DP)
    for i, t in enumerate((0.3, 1.05, 1.8, 2.55, 3.3, 4.05)): s['s58']['hu'].append(loe(C_(0, 0.76, 0.12), t, 'lam2', 0.1 + i * 0.04))
    soi2('s59', [TN((0, 'nut', dict(r=0.16, mau=XANH)), (1.4, 'diem', dict(r=0.2))), loe(C_(0, 0.78, 0.12), 1.4, 'lam2', 1.5)], (0, A2(0.35)), (1.9, A1(-0.55, 2.3)), hd=[GP(0.2)], bieucam_co=dict(DP, aa=0.4)); RUNG('s59', 1.4)
    soi2('s60', [TN((0, 'hoa', dict(r=0.15, toc=4, mau=XANH))), KHI(C_(0, 0.5, 0.1), C_(0, 2.5, 0.05), 0.4, 3.4, (1, 0.95, 0.85), 0.1, 2)] + [KHI(C_(0, 0.72, 0.12), C_(math.cos(i * 1.256) * 1.3, 1.2, math.sin(i * 1.256) * 1.3), 0.8 + i * 0.1, 4.6, (0.5, 0.8, 1), 0.03, 2) for i in range(5)], (0, CC((-0.7, 1.0, 2.9), (0, 0.95, 0), 42, (-0.6, 1.0, 2.6))), (2.8, A2(0.35)), hd=[GP()], bieucam_co=DP)
    soi2('s61', [TN((0, 'ho-den', dict(r=0.11, trang=True, hut=1.8))), TTR((0, 'xoay', dict(r=0.13, toc=2, tay=3, mau=[0.9, 0.95, 1])))], (0, A1(0.5, 2.1)), (2.6, A2(-0.35, 0.56)))
    soi2('s62', [TN((0, 'xoay', dict(r=0.17, r2=0.22, toc=0.6, tay=5, mau=[0.25, 0.75, 1])))] + [KHI(C_(0, 0.74, 0.1), C_(x, y, 0.05), 0.5, None, (0.35, 0.8, 1), 0.022, 2) for x, y in ((0.42, 0.55), (-0.42, 0.55), (0, 1.2), (0.3, 0.15), (-0.3, 0.15))], (0, A1(-0.45, 2.1)))
    # ---------- I: băng thạch ----------
    DV_ = C_(-0.3, 0.06, 0.8); BANG = [0.4, 0.72, 1.0]
    nv('s63', vl=VL(DD(), T_(0.2, spine=[0.55, 0, 0], head=[0.15, 0, 0], handR=[-0.28, 0.62, 0.62], handL=[0.2, 0.8, 0.05], fingR='chi'))); hu('s63', dict(loai='vat', ten='tang-da', vi=DV_, co=0.42, den=0.7), dict(loai='vat', ten='tang-da', vi=DV_, co=0.43, tu=0.7, mau=BANG), loe(C_(-0.3, 0.5, 0.72), 0.6, 'lam2', 0.35)); cat('s63', (0, CC((-1.6, 0.95, 2.3), (-0.12, 0.7, 0.35), 42)), (1.9, CC((-0.95, 0.6, 1.9), (-0.28, 0.35, 0.72), 38, (-0.88, 0.58, 1.75))))
    nv('s64', vl=VL(DD(), T_(0.5, footR=[-0.12, 0.28, -0.25], handR=[-0.34, 1.0, 0.12], handL=[0.34, 1.0, 0.12], spine=[-0.05, 0, 0]), T_(0.8, footR=[-0.22, 0.34, 0.6], handR=[-0.36, 1.0, 0.0], handL=[0.34, 1.0, 0.2], spine=[-0.12, 0, 0]), DD(t0=1.3))); MANH = [(0.9, 0.5), (1.5, 0.1), (1.35, -0.5), (1.0, -1.0), (1.8, 0.6), (1.9, -0.9), (0.7, 0.95), (2.2, -0.2)]
    hu('s64', dict(loai='vat', ten='tang-da', vi=DV_, co=0.43, mau=BANG, den=0.9), loe(C_(-0.3, 0.3, 0.8), 0.9, 'lam2', 0.5), *[dict(loai='vat-bay', ten='tang-da', duong=[[0.9, *DV_], [1.5 + i * 0.05, *C_(x, 0.05, z)]], co=0.1 + (i % 3) * 0.03, mau=BANG, hien=0.9, cung=0.35) for i, (z, x) in enumerate(MANH)]); cat('s64', (0, CC((1.9, 0.9, 2.1), (-0.05, 0.75, 0.4), 46)))
    nv('s65', vl=VL(dict(hd='ngoi-xom', vi=P0, huong=90, cao=DY), bieucam=[[0.5, dict(surprised=0.45)]])); hu('s65', *[dict(loai='vat', ten='tang-da', vi=C_(x, 0.05, 0.75 + z * 0.25), co=0.1 + (i % 3) * 0.03, mau=BANG, rot=[i, i * 2, 0]) for i, (z, x) in enumerate(MANH)], *[loe(C_(x, 0.12, 0.75 + z * 0.25), 0.6 + i * 0.5, 'trang', 0.05) for i, (z, x) in enumerate(MANH)]); cat('s65', (0, CC((-0.5, 0.55, 2.0), (0.05, 0.1, 1.05), 36, (-0.4, 0.45, 1.8))), (3.0, mat(24, 1.1, 31)), (5.6, CC((1.5, 0.95, 2.4), (0, 0.4, 0.5), 42)))
    nv('s66', vl=VL(DD())); cat('s66', (0, mat(-25, 1.05, 30)), (3.2, CC((1.5, 1.1, 2.6), (0, 1.05, 0), 42, (1.35, 1.1, 2.4))), (6.3, mat(24, 1.05, 30)))
    # ---------- K: cực · đạo · thuỷ (tranh cổ) ----------
    TC = 'sepia(0.35) brightness(0.9) contrast(1.04)'
    for m in ('s67', 's68', 's69'): loc(m, TC)
    loc('s70', 'sepia(0.6) brightness(0.95) saturate(0.7)'); G = 'ao-anh-lao-gia'; LG = lambda *h, **k: dict(dict(ma=G, hd=list(h), mau=[0.3, 0.27, 0.22]), **k); CU3 = lambda **k: [dict(loai='qua-cau', vi=v, r=r, mau=m, **k) for v, r, m in (([-2.2, 3.2, -4], 0.5, [0.4, 0.75, 1.0]), ([0, 3.6, -4], 0.55, [1.0, 0.82, 0.35]), ([2.2, 3.2, -4], 0.5, [0.4, 1.0, 0.5]))]
    nv('s67', a=LG(D_([-1.5, -1], 20, cao=0.6)), b=LG(D_([1.6, -1.5], -20, cao=1.0))); cat('s67', (0, canh([0, 1.9, 6.4], [0, 2.3, -3], 52, [0, 2.0, 5.8])), (4.6, canh([-0.9, 1.5, 1.6], [-0.4, 2.9, -4], 50, [-0.7, 1.5, 1.2])), (8.6, M('a', 24, 1.3, 33)), (12.0, canh([3.6, 2.6, 2.6], [-0.6, 2.4, -3], 48, [3.2, 2.6, 2.3])), (15.6, canh([0, 1.2, 4.4], [0, 2.6, -3], 54, [0, 1.3, 5.6])))
    a68 = tt([0, -1], 0, handR=[-0.34, 1.12, 0.42], handL=[0.2, 0.84, 0.03], fingR='chi'); s['s68']['nv']['a'] = LG(a68)
    s['s68']['hu'] = [h for h in s['s68']['hu'] if h['loai'] != 'va-cham'] + [loe([1.1, 1.3, -0.9], 5.2, 'do', 0.5), loe([0.3, 1.9, -0.6], 6.0, 'luc', 0.5), loe([-0.9, 1.4, -0.9], 6.8, 'vang', 0.5)]
    cat('s68', (0, canh([0, 1.9, 5.4], [0, 1.7, -1.5], 50, [0, 1.9, 4.9])), (4.8, M('a', -24, 1.35, 36)), (9.0, canh([-0.5, 0.95, 0.75], [0.15, 2.7, -2.6], 56, [-0.42, 0.95, 0.6])), (13.6, canh([3.4, 2.4, 3.3], [0, 0.95, -0.4], 46, [3.1, 2.3, 3.0])), (18.0, M('a', 24, 1.25, 34)), (21.4, canh([0, 3.4, 5.8], [0, 1.1, -0.8], 48, [0, 3.0, 5.2])))
    cat('s69', (0, canh([-3.0, 1.2, 3.2], [-1.3, 1.7, -1.2], 48, [-2.8, 1.25, 3.0])), (3.6, M('a', 24, 1.3, 34)), (7.2, canh([0, 1.5, 5.6], [0.3, 2.3, -2.2], 50, [0, 1.7, 5.2])), (10.8, M('b', -24, 1.3, 34)), (13.8, canh([-0.4, 1.3, 2.4], [1.5, 3.4, -3], 50, [-0.3, 1.3, 2.1])))
    s['s69']['nv']['a']['hd'] = [D_([-1.6, -1], 20), dict(hd='dung-kiem', duong=[[1.2, -1.6, 0, -1], [3.4, -1.6, 1.5, -1.6]], lech=20, t0=1.2, p=dict(handR=[-0.2, 0.84, 0.03], handL=[0.2, 0.84, 0.03], fingR='relax'))]
    for h in s['s70']['hu']:
        if h.get('den') == 2.0: h['den'] = 3.4
        if h['loai'] == 'hat-linh': h['tu'] = 3.0
    nv('s70', a=LG(D_([0, -1], 0), bieucam_co=dict(sad=0.3))); cat('s70', (0, canh([0, 1.4, 5.0], [0, 2.6, -3], 54, [0, 1.5, 5.5])), (4.2, M('a', -24, 1.25, 34)), (8.4, canh([-2.2, 1.3, 2.6], [0, 1.25, -1], 42, [-2.5, 1.3, 2.9])))
    NT = T_(handR=[-0.13, 1.02, 0.36], handL=[0.2, 0.84, 0.03], fingR='sword', wristR=[0, 0, 0.5], head=[0.28, 0, 0]); TAYC = lambda goc, xa=0.55, fov=32: dict(vi=dict(nv='vl', bo='tayP', goc=goc, xa=xa, cao=0.1), nhin=dict(nv='vl', bo='tayP', lech=[0, 0.04, 0]), fov=fov)
    DOM = lambda: [dict(loai='dau-ngon', nv='vl', co=0.085)]
    nv('s71', vl=VL(NT, bieucam_co=dict(surprised=0.15))); hu('s71', *DOM()); cat('s71', (0, CC((0.5, 1.4, 1.35), (-0.12, 1.33, 0.3), 32, (0.42, 1.38, 1.2))), (4.0, mat(24, 1.1, 31)), (8.0, CC((-1.5, 1.25, 2.3), (0, 1.15, 0.1), 42, (-1.35, 1.24, 2.1))), (12.0, CC((0.5, 1.36, 1.3), (0, 1.3, 0.1), 34, (0.42, 1.35, 1.15))), (15.8, mat(-24, 1.05, 30)))
    nv('s72', vl=VL(NT, DD(t0=1.3), bieucam=[[0.2, {}], [1.2, dict(surprised=0.45)]])); hu('s72', *[dict(h, den=1.3) for h in DOM()]); cat('s72', (0, mat(-24, 1.05, 30)))
    nv('s73', vl=VL(DD(), dict(hd='dung-kiem', duong=[[0.3, -14, DY, 0], [1.0, -20, 0.6, 0], [1.3, -23.6, 0, 0]], lech=180, t0=0.3, p=dict(handR=[-0.3, 1.1, 0.0], handL=[0.3, 1.1, 0.0])), D_(B0, 90, t0=1.3), bieucam=[[1.4, dict(angry=0.5, surprised=0.25)]]), qn=QNd(dict(hd='dung-kiem', duong=[[1.5, 26, 1.2, 5], [3.7, -15, 0.9, 0.6]], lech=0, p=dict(spine=[0.5, 0, 0], handR=[-0.25, 1.2, 0.45], handL=[0.25, 1.2, 0.45], fingR='claw', fingL='claw'))))
    hu('s73', dict(loai='vet-sang', a=[26, 2.2, 5], b=[-15, 1.9, 0.6], tu=1.5, mau='lam'), dict(loai='hao-quang', nv='qn', tu=1.5, mau='lam')); cat('s73', (0, canh(C_(-1.6, 1.0, 3.4), C_(0, 1.1, 0), 50, C_(-1.6, 1.6, 2.6), [-19, 0.2, 0])), (1.3, canh([-26.0, 1.75, 1.3], [-12, 0.9, 0.4], 48, [-25.7, 1.7, 1.15])))
    for x in S:  # mọi mốc là cú cắt; góc đứng yên được đẩy vào rất nhẹ cho khỏi chết hình
        for c in x['may']:
            if 'den' in c or 'kieu' in c or not isinstance(c.get('vi'), dict) or 'xa' not in c['vi']: continue
            c['den'] = dict(vi=dict(c['vi'], xa=round(c['vi']['xa'] * 0.94, 3)), nhin=c['nhin'], fov=c['fov'])
