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
    N = lambda *p, **k: dict(dict(hd='toa-thien', vi=[0, 0.75], huong=180, mo_mat=True, p=dict(p[0]) if p else None), **k)  # Vương Lâm ngồi, mở mắt
    QU = dict(handR=[-0.06, 0.66, 0.28], handL=[0.06, 0.62, 0.26], fingR='chi', fingL='chi'); DAY = dict(handR=[-0.06, 0.8, 0.42], fingR='chi', handL=[0.06, 0.52, 0.22], fingL='chi'); XOE = dict(DAY, fingR='palm')
    UNG = dict(handR=[-0.03, 0.82, 0.2], handL=[0.06, 0.52, 0.22], fingR='cam', fingL='relax', head=[-0.2, 0, 0])
    D0 = [0, -0.65]
    def VLn(*hds, **k): return dict(dict(ma='vuong-lam-24t-toc-dai', hd=list(hds) or [N(QU)], cam=[['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]], khong_chop=True), **k)
    def THAN(mau=(0.62, 0.66, 0.74), **k): return dict(dict(ma='dang-le-tham-hai', mau=list(mau), hd=[dict(hd='toa-thien', vi=D0, huong=0, cao=0.28, p=dict(head=[0.42, 0, 0.12], spine=[0.1, 0, 0], handR=[-0.24, 0.2, 0.1], handL=[0.24, 0.2, 0.1], fingR='relax', fingL='relax'))], bieucam_co=dict(blink=1, sad=0.6)), **k)
    TH1, TH2, TH3 = (0.62, 0.66, 0.74), (0.5, 0.5, 0.54), (0.36, 0.36, 0.4)
    HV = [0, -0.2]; HC = 1.0  # hồn: cao 0,42 người thường, lơ lửng giữa hai người, quay mặt về Vương Lâm
    def HON(*hds, mau=(0.42, 0.62, 1.0), **k): return dict(dict(ma='dang-le-tham-hai', co=0.42, hon=list(mau), hd=list(hds) or [tt(HV, 20, cao=HC, handR=[-0.3, 0.95, 0.2], handL=[0.3, 0.95, 0.2], fingR='om', fingL='om')], khong_chop=True, bieucam_co=dict(angry=0.8)), **k)
    def HBAY(D, h=20, **k): return HON(dict(hd='dung-kiem', duong=D, lech=h, p=dict(handR=[-0.34, 1.1, 0.25], handL=[0.34, 1.1, 0.25], fingR='om', fingL='om')), **k)
    VT = dict(huyet=[0.35, 1.72, -0.62], nhuc=[0.4, 1.86, 0.05], cot=[0.35, 1.7, 0.72], hon=[0, 1.45, -0.1]); MAU = dict(huyet=[0.95, 0.08, 0.1], nhuc=[1.0, 0.42, 0.7], cot=[0.95, 0.9, 0.78], hon=[0.62, 0.35, 1.0])
    def Q(ten, tu=-5, r=0.085, **k): return dict({'loai': 'qua-cau', 'vi': VT[ten], 'mau': MAU[ten], 'r': r, 'tu': tu, 'roi': 0.7}, **k)
    BA = [Q('huyet'), Q('nhuc'), Q('cot')]; BON = BA + [Q('hon')]
    def VU(y=0.95, n=70, tu=0, r=0.32, **k): return dict({'loai': 'hat-linh', 'tam': [0, y, 0.05], 'r': r, 'cao': 0.3, 'n': n, 'mau': 'lam2', 'tu': tu}, **k)  # vũng linh dịch lơ lửng giữa hai người
    def KHI(a, b, tu, den=None, mau=(0.5, 0.8, 1.0), day=0.05, xoan=2): return dict(loai='phun-khi', tu_vi=a, den_vi=b, tu=tu, den=den if den is not None else 99, mau=list(mau), day=day, xoan=xoan)
    TAYV, NGUCV, MIENG = [0, 0.85, 0.38], [0, 0.72, 0.62], [0, 0.93, 0.6]; THANV = [0, 0.85, -0.55]
    def rong(ma, x=-2.35, y=1.3, z=0.25, ny=1.0, nz=0.02, fov=50, den=None):
        may(ma, (0, [x, y, z], [0, ny, nz], fov)); T = s[ma]['dai']
        if den: s[ma]['may'][0]['den'] = dict(vi=[x * den, y * 0.97, z + 0.18], nhin=[0, ny, nz], fov=fov)
    def vai(ma, fov=44, x=-0.85): may(ma, (0, [x, 1.4, 2.0], [0.08, 1.15, -0.45], fov)); s[ma]['may'][0]['den'] = dict(vi=[x * 0.8, 1.38, 1.85], nhin=[0.08, 1.15, -0.45], fov=fov)
    def honc(ma, fov=30, x=-0.42, z=0.62, y=1.66): may(ma, (0, [x, y, z], [0, 1.6, -0.2], fov)); s[ma]['may'][0]['den'] = dict(vi=[x * 0.9, y, z * 0.88], nhin=[0, 1.6, -0.2], fov=fov)
    def tay(ma, fov=36): may(ma, (0, [-0.95, 1.05, -0.15], [0, 0.78, 0.48], fov)); s[ma]['may'][0]['den'] = dict(vi=[-0.8, 1.0, -0.1], nhin=[0, 0.78, 0.48], fov=fov)
    def vlc(ma, goc=26, xa=0.95, fov=30, **k): can(ma, 'vl', goc, xa, fov, **k)
    def nv(ma, **k): s[ma]['nv'] = k
    def loe(vi, tu, mau='do', co=0.3): return dict(loai='loe-diem', vi=vi, tu=tu, mau=mau, co=co)
    for x in S:
        h = x.setdefault('hk', {}); x.setdefault('hu', []); h.pop('va', None)
        if x['boicanh'] == 'hang-da': x.update(boicanh='hoc-cay', bc={}); h['loc'] = 'saturate(1.08) brightness(1.08)' if 'brightness(0)' not in h.get('loc', '') else h['loc']
        if x['boicanh'] == 'dinh-nui' and x['ma'] != 's79b': x['gio'] = 'trang-dem'; h['loc'] = 'saturate(1.15) brightness(1.2)'
        if x['boicanh'] == 'man-hoang' and x['gio'] == 'trang-dem': h['loc'] = 'saturate(1.0) brightness(1.2)'
    # A
    s['s01']['nv']['dlt'].update(mau=[0.95, 0.97, 1.0], hd=[tt([0.6, -0.4], -90, spine=[-0.1, 0, 0], handR=[-0.24, 1.1, 0.42], handL=[0.26, 0.95, 0.36], fingR='palm', fingL='palm')]); can('s01', 'dlt', 16, 1.0, 32); loc('s01', 'sepia(0.6) hue-rotate(172deg) saturate(1.7) brightness(1.12)')
    # B — cây cổ thụ
    CT = [2.6, -3.6, 1.8]; HH = -25; a = math.radians(HH); CUA = [CT[0] + math.sin(a) * 2.2, CT[1] + math.cos(a) * 2.2]
    BANG = dict(ma='dang-le-tham-hai', mau=[0.5, 0.76, 1.0], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.8))
    nv('s03', vl=VLn(dict(hd='toa-thien', vi=[0, 0.5], huong=160), bieucam_co={}), dlt=dict(BANG, hd=[tt([0.9, -0.7], -20, spine=[-0.1, 0, 0], handR=[-0.24, 1.1, 0.42], handL=[0.26, 0.95, 0.36], fingR='palm', fingL='palm')]))
    s['s03']['bc'] = dict(co_thu=CT); may('s03', (0, [-2.6, 1.3, 1.9], [0.5, 1.0, -0.6], 46), (4.4, [-2.1, 1.25, 1.6], [0.5, 1.0, -0.6], 46)); hu('s03', *[loe([0, 0.75, 0.3], t, 'luc', 0.1) for t in (0.6, 2.0, 3.4)]); loc('s03', 'brightness(1.25) saturate(0.95)')
    s['s04']['bc'] = dict(co_thu=CT, hoc=1.9, hoc_huong=HH); s['s04']['hk'].pop('rung', None)
    V4 = [0.4, 0.9]; D = [[0.2, 0.35, 1.3, 0.6], [0.8, CUA[0], 1.9, CUA[1] + 0.3]]
    for i in range(20): w = i * 0.55; D.append([0.95 + i * 0.1, CUA[0] + math.cos(w) * 0.42, 1.3 + math.sin(w) * 0.62, CUA[1] + 0.25])
    hd('s04', 'vl', tt(V4, 155, handR=[-0.1, 1.2, 0.46], handL=[0.2, 0.85, 0.1], fingR='chi', fingL='relax')); s['s04']['hu'] = [PK(D, tu=0.2, co=0.7)] + [dict(loai='bui-no', vi=[CUA[0], 0.9, CUA[1] + 0.3], tu=t, co=0.5) for t in (0.95, 1.9)]
    may('s04', (0, [-1.5, 1.7, 3.4], [1.3, 1.35, -1.6], 50), (3.5, [-1.0, 1.6, 2.7], [1.4, 1.35, -1.6], 50))
    s['s05']['bc'] = dict(co_thu=CT, hoc=0, hoc_huong=HH); hd('s05', 'vl', bay([[0.3, *[V4[0], 0, V4[1]]], [1.3, CUA[0], 0.35, CUA[1] + 0.1], [1.45, CUA[0] + 0.2, 0.35, CUA[1] - 0.5]], 25), dict(hd='dung', vi=[300, 300], huong=0, t0=1.5))
    hu('s05', PK([[0, 0.9, 1.3, 1.2]] + [[1.5 + i * 0.1, CUA[0] + math.cos(i * 0.5) * 1.0, 1.35 + math.sin(i * 0.5) * 0.35, CUA[1] + 0.7 + math.sin(i * 0.5) * 0.3] for i in range(16)], co=0.6)); may('s05', (0, [-1.0, 1.6, 2.7], [1.4, 1.3, -1.6], 50), (2.9, [-0.3, 1.5, 1.6], [1.7, 1.3, -1.7], 50))
    nv('s06', vl=VLn(N(UNG), N(QU, t0=2.2), cam=[['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)], ['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.03])]], bieucam=[[2.2, dict(angry=0.3)]]), dlt=dict(BANG, hd=[dict(hd='toa-thien', vi=D0, huong=0, cao=0.28, mo_mat=True)]))
    vlc('s06', 30, 1.1, 32, t1=2.0); hu('s06')
    # C — huyết
    DLB = lambda **k: dict(BANG, hd=[dict(hd='toa-thien', vi=D0, huong=0, cao=0.28, mo_mat=True)], **k)
    nv('s07', vl=VLn(N(QU), bieucam=[[0.3, dict(aa=0.6)], [1.5, dict(angry=0.3)]]), dlt=DLB()); rong('s07', den=0.9); hu('s07', KHI(MIENG, [0, 1.0, 0.05], 0.5, 2.6), VU(tu=1.0)); s['s07']['cham'] = None
    nv('s08', vl=VLn(), dlt=DLB()); hu('s08', VU(n=130, r=0.36), *[loe([0, 0.95, 0.05], t, 'lam2', 0.22) for t in (0.5, 1.5, 2.5)]); may('s08', (0, [-1.35, 1.35, 0.7], [0, 0.95, 0.0], 40), (3.9, [-1.05, 1.2, 0.45], [0, 0.95, 0.0], 40))
    nv('s09', vl=VLn(), dlt=dict(DLB(), mau=[0.6, 0.72, 0.9])); vai('s09'); hu('s09', VU(n=100), KHI([0, 0.95, 0.0], THANV, 0.8, 3.6, day=0.06), loe(THANV, 1.4, 'lam2', 0.35))
    nv('s10', dlt=THAN(TH1, bieucam_co=dict(blink=1, sad=1)), vl=VLn()); can('s10', 'dlt', -28, 1.15, 34); hu('s10', KHI([0, 0.95, 0.05], THANV, 0.0, 3.4, day=0.05, xoan=1))
    nv('s11', vl=VLn(N(QU), N(DAY, t0=0.6)), dlt=THAN(TH1)); tay('s11'); hu('s11', loe([-0.04, 0.84, 0.3], 0.9, 'do', 0.25), KHI([0, 0.84, 0.28], THANV, 1.0, 3.8, (1, 0.25, 0.2), 0.03)); s['s11']['cham'] = None
    DO = lambda n=80, **k: dict(loai='hat-linh', tam=[0, 1.1, -0.6], r=0.42, cao=0.7, n=n, mau='do', **k)
    nv('s12', vl=VLn(N(DAY)), dlt=THAN((0.75, 0.42, 0.42))); rong('s12', den=0.88); hu('s12', DO(), Q('huyet', tu=1.2, r=0.06), KHI([0, 1.1, -0.6], VT['huyet'], 0.8, 4.6, (1, 0.2, 0.18), 0.04))
    nv('s13', vl=VLn(N(DAY), bieucam_co=dict(angry=0.6)), dlt=THAN(TH2)); vlc('s13', 22, 0.85, 28); hu('s13', DO(40), loe([0, 0.84, 0.28], 1.6, 'do', 0.25))
    nv('s14', vl=VLn(N(DAY)), dlt=THAN(TH2)); vai('s14'); hu('s14', DO(150), Q('huyet', tu=0.3, r=0.24, roi=2), KHI([0, 1.1, -0.6], VT['huyet'], 0.2, 4.6, (1, 0.2, 0.18), 0.05)); s['s14']['cham'] = None
    nv('s15', vl=VLn(bieucam_co=dict(angry=0.5, sad=0.3)), dlt=THAN(TH2)); rong('s15', x=-2.0, den=0.9); hu('s15', Q('huyet', r=0.24, roi=2, co=[[0.6, 0.8], [1.4, 0.75], [2.2, 0.75], [3.0, 0.8]]), *[loe(VT['huyet'], t, 'do', 0.4) for t in (0.6, 1.4, 2.2, 3.0)]); s['s15']['cham'] = None
    HU = [Q('huyet')]
    nv('s16', vl=VLn(bieucam_co=dict(sad=0.5)), dlt=THAN(TH2)); vlc('s16', 34, 1.25, 36); hu('s16', *HU, VU(tu=0.4), KHI([0, 0.95, 0.0], THANV, 1.6, 3.6))
    # D — nhục, cốt
    nv('s17', vl=VLn(), dlt=THAN(TH2, khong_chop=True, bieucam_co=dict(surprised=1, sad=0.9))); s['s17']['nv']['dlt']['hd'][0].update(mo_mat=True, p=dict(head=[-0.1, 0, 0.05], handR=[-0.24, 0.3, 0.2], handL=[0.24, 0.3, 0.2], fingR='om', fingL='om')); can('s17', 'dlt', -22, 0.95, 30); hu('s17', *HU)
    nv('s18', vl=VLn(N(DAY)), dlt=THAN(TH2)); tay('s18'); hu('s18', *HU, loe([0, 0.84, 0.28], 1.2, 'do', 0.25), KHI([0, 0.84, 0.28], THANV, 1.3, 3.9, (1, 0.35, 0.6), 0.03)); s['s18']['cham'] = None
    HONG = lambda n=80: dict(loai='hat-linh', tam=[0, 1.05, -0.6], r=0.38, cao=0.6, n=n, mau='tim2')
    nv('s19', vl=VLn(N(DAY)), dlt=THAN(TH2)); rong('s19', den=0.9); hu('s19', *HU, HONG(), KHI([0, 1.05, -0.6], VT['nhuc'], 1.0, 4.6, (1, 0.45, 0.75), 0.04))
    nv('s20', vl=VLn(), dlt=THAN(TH3)); vai('s20'); hu('s20', *HU, HONG(50), Q('nhuc', tu=0.6, r=0.14, roi=1.5), loe(VT['nhuc'], 0.6, 'tim', 0.7))
    nv('s21', vl=VLn(bieucam_co=dict(angry=0.3))); may('s21', (0, [-0.75, 1.75, 0.3], [0.38, 1.78, -0.15], 36), (3.5, [-0.55, 1.77, 0.2], [0.38, 1.78, -0.12], 36)); hu('s21', *HU, Q('nhuc', r=0.15, co=[[0.8, 0.8], [1.6, 0.75]]), KHI(MIENG, VT['nhuc'], 0.4, 1.8, day=0.03))
    HN = HU + [Q('nhuc')]
    nv('s22', vl=VLn(N(UNG), N(QU, t0=1.6), N(DAY, t0=3.0), cam=s['s06']['nv']['vl']['cam'], bieucam=[[1.6, dict(sad=0.4)], [3.0, dict(angry=0.5)]]), dlt=THAN(TH3)); vlc('s22', 30, 1.15, 34); hu('s22', *HN)
    nv('s23', vl=VLn(N(DAY)), dlt=THAN(TH3)); rong('s23', den=0.9); hu('s23', *HN, dict(loai='hat-linh', tam=[0, 1.0, -0.6], r=0.35, cao=0.5, n=80, mau='xam2'), Q('cot', tu=2.2, r=0.11), KHI([0, 1.0, -0.6], VT['cot'], 1.0, 4.0, (1, 0.95, 0.8), 0.04), loe(VT['cot'], 2.2, 'vang', 0.5)); s['s23']['cham'] = None
    nv('s24', vl=VLn()); may('s24', (0, [-1.1, 1.62, 0.05], [0.38, 1.76, 0.05], 50), (3.9, [-0.85, 1.66, 0.05], [0.38, 1.76, 0.05], 50)); hu('s24', *BA)
    nv('s25', vl=VLn(bieucam_co=dict(sad=0.5)), dlt=THAN(TH3)); vlc('s25', 24, 0.95, 30, t1=2.4); hu('s25', *BA)
    def nghe(ma, goc=20, bc=None): nv(ma, vl=VLn(bieucam_co=bc or {}), dlt=THAN(TH3)); vlc(ma, goc, 1.15, 34, lech=-0.13); s[ma]['may'].append(dict(t=min(3.2, s[ma]['dai'] * 0.5), vi=[-2.2, 1.35, 0.45], nhin=[0, 1.05, 0.05], fov=48))
    nghe('s26', 22); hu('s26', *BA, loe([0, 0.66, 0.6], 0.2, 'luc', 0.12))
    # E — hồn
    KHOI = dict(loai='hat-linh', tam=[0, 1.35, -0.45], r=0.3, cao=0.8, n=90, mau='xam')
    nv('s27', vl=VLn(N(DAY)), dlt=THAN(TH3)); vai('s27'); hu('s27', *BA, KHOI, KHI([0, 1.1, -0.6], [0, 1.7, -0.25], 0.8, 4.6, (0.65, 0.75, 1), 0.05)); s['s27']['cham'] = None
    LD = [tt(HV, 20, cao=HC, head=[0.1, 0, 0], handR=[-0.2, 0.9, 0.1], handL=[0.2, 0.9, 0.1], fingR='relax', fingL='relax')]
    nv('s28', hon=HON(*LD, bieucam_co=dict(relaxed=0.6, blink=0.6)), vl=VLn(), dlt=THAN(TH3)); honc('s28', 34); hu('s28', *BA, KHOI)
    nv('s29', hon=HON(bieucam_co=dict(angry=1, aa=0.8)), vl=VLn(), dlt=THAN(TH3)); honc('s29', 28); hu('s29', *BA)
    nv('s30', vl=VLn(N(DAY), N(XOE, t0=0.4)), dlt=THAN(TH3), hon=HBAY([[0, 0, HC, -0.2], [0.7, 0.1, HC + 0.2, -0.9], [1.3, -0.1, HC, -1.3], [2.0, 0.5, HC + 0.25, -0.6], [2.8, -0.2, HC + 0.1, -1.0], [4, 0, HC + 0.1, -0.5]], bieucam_co=dict(surprised=0.9))); rong('s30', x=-2.45, ny=1.15, nz=-0.2, fov=54); hu('s30', *BA, dict(loai='man-sang', vi=[0, 0, -0.6], r=2.0, tu=0.9, mau=0x8fb0ff, den=4)); s['s30']['cham'] = None
    DAYD = lambda b=(0, 1.35, -0.15), tu=-3, den=None: KHI([0, 0.84, 0.3], list(b), tu, den, (1, 0.3, 0.25), 0.025, 3)
    nv('s31', vl=VLn(N(XOE)), dlt=THAN(TH3), hon=HBAY([[0, 0, HC, -0.9], [0.9, 0, HC, -0.25], [1.2, 0, HC + 0.05, -0.6], [3.6, 0, HC, -0.3]], bieucam_co=dict(angry=1, aa=0.5))); rong('s31', x=-2.1, ny=1.15, den=0.9); hu('s31', *BA, DAYD(tu=0.9), loe([0, 1.3, -0.25], 0.9, 'do', 0.5)); s['s31']['cham'] = None
    KEO = dict(DAY, fingR='fist')
    nv('s32', vl=VLn(N(KEO), bieucam_co=dict(angry=0.6)), dlt=THAN(TH3), hon=HON()); vlc('s32', 24, 0.95, 30); s['s32']['may'].append(dict(t=3.4, vi=[-2.1, 1.35, 0.3], nhin=[0, 1.15, 0], fov=48)); hu('s32', *BA, DAYD())
    nv('s33', vl=VLn(N(KEO)), dlt=THAN(TH3), hon=HBAY([[0, 0, HC, -0.35], [3.6, 0, HC - 0.05, 0.02]], bieucam_co=dict(sad=1, aa=0.6))); may('s33', (0, [-1.3, 1.55, 0.75], [0, 1.4, -0.15], 42), (3.5, [-1.1, 1.5, 0.7], [0, 1.4, 0.0], 42)); hu('s33', *BA, DAYD())
    VG = (1.0, 0.85, 0.45)
    nv('s34', vl=VLn(N(KEO), bieucam=[[0.5, dict(surprised=0.6)]]), dlt=THAN(TH3), hon=HBAY([[0, 0, HC, 0.02], [0.5, 0, HC, 0.02], [1.1, 0, HC + 0.1, -0.45], [3.6, 0, HC + 0.1, -0.45]], mau=VG)); rong('s34', x=-2.1, ny=1.15, den=0.9); hu('s34', *BA, DAYD(den=0.5), loe([0, 1.5, -0.1], 0.5, 'vang', 0.9), dict(loai='hao-quang', nv='hon', tu=0.5, mau='vang')); s['s34']['cham'] = None
    VHQ = dict(loai='hao-quang', nv='hon', tu=-2, mau='vang')
    nv('s35', hon=HON(mau=VG, bieucam_co=dict(surprised=0.3, angry=1)), vl=VLn(), dlt=THAN(TH3)); honc('s35', 30); hu('s35', *BA)
    SOI = lambda tu=-2, day=0.03: KHI(MIENG, [0, 1.35, -0.12], tu, None, (0.6, 0.9, 1.0), day)
    nv('s36', vl=VLn(bieucam=[[0.4, dict(aa=0.6, angry=0.8)]]), dlt=THAN(TH3), hon=HON(mau=VG)); vlc('s36', 34, 1.3, 38); hu('s36', *BA, SOI(0.6)); s['s36']['cham'] = None
    nv('s37', hon=HON(mau=VG, bieucam_co=dict(surprised=1, sad=0.6)), vl=VLn(), dlt=THAN(TH3)); honc('s37', 27, x=0.4); hu('s37', *BA, SOI())
    nv('s38', vl=VLn(N(QU), N(KEO, t0=0.8), bieucam_co=dict(angry=0.7)), dlt=THAN(TH3), hon=HBAY([[0, 0, HC, -0.4], [1.0, 0, HC, -0.4], [2.0, 0, HC, 0.0], [3.6, 0, HC, -0.08]], mau=VG, bieucam_co=dict(surprised=1))); rong('s38', x=-1.9, ny=1.15, den=0.9); hu('s38', *BA, SOI(), loe([0, 1.4, -0.2], 1.0, 'lam2', 0.6)); s['s38']['cham'] = None
    nv('s39', hon=HON(mau=VG, bieucam_co=dict(aa=1, sad=1)), vl=VLn(), dlt=THAN(TH3)); honc('s39', 30); hu('s39', *BA, SOI(), *[loe([0, 1.5, -0.2], t, 'vang', 0.5) for t in (0.4, 1.0)])
    nv('s40', vl=VLn(N(UNG), N(KEO, t0=1.0), cam=s['s06']['nv']['vl']['cam'], bieucam_co=dict(angry=0.6)), dlt=THAN(TH3), hon=HON(mau=VG)); rong('s40', x=-1.9, den=0.9); hu('s40', *BA, SOI(1.0, 0.07)); s['s40']['cham'] = None
    nv('s41', vl=VLn(N(KEO), bieucam_co=dict(angry=0.7)), dlt=THAN(TH3), hon=HBAY([[0, 0, HC, -0.1], [0.6, 0, HC - 0.05, 0.05], [3, 0, HC - 0.05, 0.1]], mau=VG, bieucam_co=dict(sad=1, aa=0.7))); may('s41', (0, [-1.4, 1.5, 0.9], [0, 1.35, 0.05], 42), (2.9, [-1.15, 1.45, 0.8], [0, 1.35, 0.05], 42)); hu('s41', *BA, SOI(-2, 0.06))
    LAO = lambda vi=(0.55, -1.25), h=-20, **k: dict(ma='dang-hoa-nguyen', hon=[0.72, 0.55, 1.0], hon_mo=0.5, hd=[tt(list(vi), h, cao=0.2, handR=[-0.24, 1.0, 0.36], handL=[0.2, 0.85, 0.1], fingR='palm', fingL='relax')], khong_chop=True, bieucam_co=dict(angry=0.7), **k)
    SV = dict(loai='hat-linh', tam=[0.55, 1.2, -1.25], r=0.5, cao=1.6, n=110, mau='tim2')
    nv('s42', vl=VLn(N(KEO), bieucam=[[1.0, dict(surprised=0.5)]]), dlt=THAN(TH3), hon=HON(bieucam_co=dict(sad=0.8)), hu=LAO()); may('s42', (0, [-1.5, 1.5, 1.75], [0.2, 1.3, -0.7], 50), (4.5, [-1.2, 1.45, 1.45], [0.25, 1.35, -0.7], 50)); hu('s42', *BA, SV, loe([0.55, 1.5, -1.25], 0.4, 'tim', 1.0)); s['s42']['cham'] = None
    nv('s43', vl=VLn(N(KEO), bieucam_co=dict(surprised=0.35)), dlt=THAN(TH3), hu=LAO()); vlc('s43', 24, 1.1, 32); s['s43']['may'].append(dict(t=3.4, vi=[-1.1, 1.6, 0.6], nhin=[0.5, 1.6, -1.2], fov=40, den=dict(vi=[-0.8, 1.65, 0.3], nhin=[0.5, 1.65, -1.2], fov=40))); hu('s43', *BA, SV, loe([0, 0.66, 0.6], 0.2, 'luc', 0.12))
    nv('s44', vl=VLn(N(KEO), bieucam_co=dict(angry=0.7)), dlt=THAN(TH3), hon=dict(HON(bieucam_co=dict(sad=1, aa=0.8)))); may('s44', (0, [-1.2, 1.55, 0.95], [0, 1.45, -0.1], 42), (3.5, [-0.95, 1.5, 0.75], [0, 1.45, -0.1], 42)); hu('s44', *BA, SOI(-2, 0.06), loe([0, 1.5, -0.15], 1.3, 'tim', 1.2), Q('hon', tu=1.5, r=0.11, roi=1.6), dict(loai='chay-tan-x')); s['s44']['hu'].pop(); s['s44']['cham'] = None
    s['s44']['nv']['hon']['hd'].append(dict(hd='dung', vi=[300, 300], huong=0, t0=1.5))
    nv('s45', vl=VLn(), dlt=THAN(TH3), hu=LAO((0.35, -1.1), -15, )); s['s45']['nv']['hu']['bieucam_co'] = dict(angry=1); may('s45', (0, [-0.7, 1.7, 0.5], [0.33, 1.62, -1.1], 42), (5.4, [-0.35, 1.72, 0.1], [0.33, 1.66, -1.1], 42)); hu('s45', *BON, dict(SV, tam=[0.35, 1.2, -1.1]))
    # F — nguyền rủa: đỉnh núi trong đêm
    DHN = lambda *hds, **k: dict(dict(ma='dang-hoa-nguyen', hd=list(hds) or [dung([0, 0], -60)], bieucam_co=dict(angry=0.9), khong_chop=True), **k)
    NA = lambda *hds, **k: dict(dict(ma='dang-hoa-nguyen', co=0.32, hon=[0.8, 0.5, 1.0], hon_mo=0.7, hd=list(hds) or [dict(hd='toa-thien', vi=[0, 0], huong=-60, cao=2.3, mo_mat=True, p=dict(QU))], bieucam_co=dict(angry=0.7)), **k)
    KY = [dict(loai='hat-linh', tam=[0, 4, 0], r=6, cao=6, n=150, mau='do')]
    NAM = dict(handR=[-0.24, 0.82, 0.12], handL=[0.24, 0.82, 0.12], fingR='fist', fingL='fist')
    nv('s46', dhn=DHN(tt([0, 0], -60, **NAM))); may('s46', (0, [-5.5, 1.6, 5.5], [0, 1.9, 0], 46), (4.5, [-3.6, 1.4, 3.6], [0, 1.6, 0], 46)); hu('s46')
    nv('s47', dhn=DHN(tt([0, 0], -60, head=[-0.1, 0, 0], **NAM), bieucam_co=dict(angry=0.8, sad=0.5))); can('s47', 'dhn', 20, 1.0, 30)
    nv('s48', dhn=DHN(tt([0, 0], -60, **UONG), tt([0, 0], -60, t0=1.3, handR=[-0.2, 1.15, 0.45], handL=[0.2, 0.85, 0.1], fingR='chi', fingL='fist'))); may('s48', (0, [-2.4, 1.5, 2.6], [0, 1.35, 0], 42), (4.5, [-3.4, 1.3, 3.6], [0, 1.9, 0], 50)); hu('s48', dict(KY[0], tu=1.6), loe([-0.4, 1.2, 0.25], 1.4, 'do', 0.7), KHI([-0.4, 1.2, 0.25], [-0.5, 7, 0], 1.5, 4.6, (1, 0.2, 0.25), 0.16)); s['s48']['cham'] = None
    nv('s49', dhn=DHN(tt([0, 0], -60, head=[-0.1, 0, 0], handR=[-0.06, 0.98, 0.26], handL=[0.06, 0.95, 0.24], fingR='chi', fingL='chi')), na=NA(dict(hd='dung-kiem', duong=[[0, 0, 1.3, 0], [0.4, 0, 1.4, 0], [1.6, 0, 2.3, 0]], lech=-60, p=dict(QU)), dict(hd='toa-thien', vi=[0, 0], huong=-60, cao=2.3, mo_mat=True, t0=1.7, p=dict(QU)))); may('s49', (0, [-2.4, 1.5, 2.6], [0, 1.6, 0], 46), (3.9, [-2.2, 1.7, 2.3], [0, 2.0, 0], 46)); hu('s49', *KY, loe([0, 1.7, 0], 0.4, 'tim', 1.0)); s['s49']['cham'] = None
    nv('s50', na=NA()); may('s50', (0, [-0.75, 2.5, 0.75], [0, 2.52, 0], 36), (3.5, [-0.95, 2.45, 0.95], [0, 2.6, 0], 40)); hu('s50', *KY, *[KHI([0, 2.5, 0], [(i - 2) * 2.2, 8, -2], 0.9 + i * 0.1, None, (0.85, 0.5, 1), 0.03, 0.5) for i in range(5)])
    TR = lambda **k: dict({'loai': 'phap-tran', 'vi': [0, 12, -3], 'co': 13, 'mau': 'do', 'xoay': 0.4, 'sang': 0.3}, **k); DD = lambda: DHN(tt([0, 0], -60, head=[-0.35, 0, 0], handR=[-0.3, 1.3, 0.3], handL=[0.3, 1.3, 0.3], fingR='palm', fingL='palm'))
    XA = ([-6.5, 0.9, 7.5], [0, 5.2, -0.5], 62); XA2 = ([-7.5, 0.8, 8.6], [0, 5.6, -0.5], 62)
    for ma in ('s51', 's52', 's53'): nv(ma, na=NA(), dhn=DD()); may(ma, (0, *XA), (s[ma]['dai'] - 0.1, *XA2)); s[ma]['cham'] = None; s[ma]['hk'].pop('loe', None)
    THOI = lambda **k: dict({'loai': 'qua-cau', 'vi': [0, 8.5, -2], 'hinh': 'thoi', 'r': 1.5, 'mau': [1, 0.12, 0.2]}, **k); SET = lambda n, t0, d: [dict(loai='vet-sang', a=[(i - n // 2) * 4, 14, -5], b=[0, 8.5, -2], tu=t0 + i * d, mau='do') for i in range(n)]
    hu('s51', TR(tu=0.9), *KY); hu('s52', TR(tu=-3, xoay=1.0), THOI(tu=1.4), *SET(5, 0.5, 0.3), *KY); hu('s53', TR(tu=-3, xoay=2.0, den=2.6), THOI(tu=-3, co=[[2.6, 0.7], [3.2, 0.5], [3.8, 0.4]]), KHI([0, 2.5, 0], [0, 8.5, -2], 0.5, 2.2, (0.85, 0.5, 1), 0.2), *SET(7, 0.9, 0.2), *KY)
    nv('s54', na=NA(bieucam=[[1.8, dict(happy=0.4, angry=0.9)]])); may('s54', (0, [-0.85, 2.5, 0.85], [0, 2.6, 0], 36), (4.5, [-0.7, 2.5, 0.7], [0, 2.56, 0], 36)); hu('s54', *KY, dict(loai='qua-cau', duong=[[0, -0.1, 6, 0.1], [1.6, -0.2, 2.62, 0.2], [9, -0.2, 2.62, 0.2]], hinh='thoi', r=0.05, mau=[1, 0.12, 0.2], roi=1))
    # G — linh căn, hình thoi
    SAO = lambda n=90, r=0.4: dict(loai='hat-linh', tam=[0, 1.1, -0.45], r=r, cao=0.6, n=n, mau='trang')
    nv('s55', vl=VLn(N(DAY)), dlt=THAN(TH3)); rong('s55', den=0.9); hu('s55', *BON, SAO(), KHI([0, 1.0, -0.6], [0, 1.25, -0.1], 0.8, 4.6, (1, 1, 1), 0.04)); s['s55']['cham'] = None
    nv('s56', vl=VLn(bieucam=[[1.2, dict(aa=0.6)]]), dlt=THAN(TH3)); vai('s56'); hu('s56', *BON, SAO(140, 0.55), VU(tu=1.0), KHI(MIENG, [0, 1.0, 0.0], 1.0, 2.6)); s['s56']['cham'] = None
    TD = [0, 1.02, 0.56]; TV = lambda tu=-3: dict(loai='qua-cau', vi=TD, hinh='thoi', r=0.035, mau=[1, 0.15, 0.3], tu=tu, roi=0.12)
    nv('s57', vl=VLn(N(dict(QU, head=[0.05, 0, 0])), bieucam=[[0.8, dict(surprised=0.7)]]), dlt=THAN(TH3)); vlc('s57', 16, 1.0, 30); hu('s57', *BON, TV(0.8), loe(TD, 0.8, 'do', 0.5))
    nv('s58', vl=VLn(N(dict(handR=[-0.1, 0.9, 0.2], handL=[0.06, 0.52, 0.22], fingR='palm', fingL='relax')), bieucam_co=dict(surprised=0.5))); vlc('s58', 28, 0.95, 30); hu('s58', *BON, TV())
    nghe('s59', 20, dict(surprised=0.4)); nghe('s61', 24, dict(sad=0.2)); nghe('s62', 18, dict(relaxed=0.2))
    for ma in ('s59', 's61'): hu(ma, *BON, TV(), loe([0, 0.66, 0.6], 0.2, 'luc', 0.12))
    hu('s62', *BON, TV()); nv('s60', vl=VLn(bieucam_co=dict(angry=0.5))); vlc('s60', 26, 0.9, 30); hu('s60', *BON, TV())
    # H — vòng sáng
    O = [0, 1.05, 0.0]
    nv('s63', vl=VLn()); rong('s63', den=0.9); hu('s63', VU(1.0, 110, r=0.4), *[dict(Q(n), vao=[t, *O]) for n, t in (('huyet', 0.6), ('nhuc', 1.6), ('cot', 2.6))], Q('hon'), *[loe(O, t + 0.6, 'vang', 0.4) for t in (0.6, 1.6, 2.6)]); s['s63']['cham'] = None
    VONG = lambda **k: dict(loai='kim-giao', tam=O, r=0.34, toc=1.2, mau=[1, 0.8, 0.35], **k)
    nv('s64', vl=VLn(bieucam_co=dict(angry=0.4))); may('s64', (0, [-1.5, 1.4, 0.9], [0, 1.0, 0.15], 42), (4.5, [-1.25, 1.3, 0.75], [0, 1.0, 0.15], 42)); hu('s64', VONG(), dict(Q('hon'), vao=[1.2, *O]), loe(O, 1.8, 'vang', 0.8)); s['s64']['cham'] = None
    nv('s65', vl=VLn(bieucam=[[1.2, dict(aa=0.8)]])); vlc('s65', 34, 1.35, 40); hu('s65', VONG(), loe(O, 0.8, 'vang2', 0.8), KHI(MIENG, O, 1.3, 2.2, (0.9, 0.1, 0.1), 0.03)); s['s65']['cham'] = None
    BCD = dict(co_thu=CT, hoc=0, hoc_huong=HH)
    for ma in ('s66', 's68', 's69'): s[ma]['bc'] = dict(BCD)
    s['s66']['hu'] = [dict(loai='man-sang', vi=[CT[0], 0, CT[1]], r=4.2, tu=0.6, mau=0xffe0a0), loe([CUA[0], 1.3, CUA[1] + 0.3], 0.6, 'vang2', 1.6)] + [h for h in s['s66']['hu'] if h['loai'] == 'thu']; s['s66']['cham'] = None; s['s66']['hk'].pop('loe', None)
    may('s66', (0, [-4.2, 2.6, 5.5], [1.6, 1.8, -2.4], 54), (4.5, [-5.6, 3.0, 7.2], [1.4, 2.0, -2.2], 54))
    for h in s['s66']['hu']:
        if h['loai'] == 'thu': h['duong'] = [[0, -8, 0, 4], [4.6, -3.2, 0, 1.2]] if h['ten'] == 'ho' else [[0, 9, 0, 5], [4.6, 5.2, 0, 1.6]]
    nv('s67', vl=VLn(N(QU), bieucam=[[1.2, dict(happy=0.4)]])); vlc('s67', 24, 1.25, 38, lech=-0.16); hu('s67', dict(VONG(), doi=[[0.6, 0, 0.72, 0.62]], den=1.3), loe([0, 0.75, 0.6], 1.2, 'vang2', 1.0), dict(loai='hao-quang', nv='vl', tu=1.2, mau='vang')); s['s67']['cham'] = None
    hd('s68', 'vl', bay([[0, CUA[0] + 0.2, 0.3, CUA[1] - 0.5], [0.3, CUA[0], 0.35, CUA[1]], [1.5, -3.4, 1.0, 2.4], [3, -12, 2.2, 6]], -25)); may('s68', (0, [-1.4, 1.5, 3.4], [1.5, 1.3, -1.6], 54), (1.5, [-1.0, 1.5, 3.8], [-3.0, 1.9, 2.0], 54)); hu('s68', loe([CUA[0], 1.3, CUA[1] + 0.2], 0.3, 'vang', 0.8))
    for h in s['s69']['hu']:
        if h['loai'] == 'thu' and h['ten'] == 'ho': h['duong'] = [[0, -4.5, 0, 0.6], [1.6, CUA[0] - 1.4, 0, CUA[1] + 0.8], [3.4, CUA[0] - 1.4, 0, CUA[1] + 0.8], [4.6, -3.5, 0, 1.0]]
        elif h['loai'] == 'thu': h['duong'] = [[1.2, 8, 0, 1.5], [2.6, CUA[0] + 1.6, 0, CUA[1] + 1.0], [4.6, CUA[0] + 1.7, 0, CUA[1] + 1.1]]
    may('s69', (0, [-1.8, 1.6, 4.6], [0.9, 0.9, -1.2], 54), (4.5, [-1.2, 1.5, 4.0], [1.0, 0.9, -1.2], 54))
    hd('s70', 'vl', di([-7.2, 0], [-1, 0], 0, 4.6)); may('s70', (0, [-5.6, 1.4, 3.8], [-6.6, 1.1, 0], 44), (4.5, [0.4, 1.4, 3.6], [-1.4, 1.15, 0], 44)); loc('s70', 'brightness(0.95) saturate(0.9)')
    MO = dict(handR=[-0.3, 0.75, 0.42], handL=[0.3, 0.75, 0.42], fingR='palm', fingL='palm')
    hd('s71', 'vl', dung([0, 0], 10), tt([0, 0], 10, t0=0.5, spine=[0.25, 0, 0], **MO), dict(hd='dung-kiem', duong=[[1.6, 0, 0, 0], [4.4, 0, -1.7, 0.01]], lech=0, t0=1.6, p=dict(MO))); s['s71']['cham'] = None; may('s71', (0, [2.2, 1.9, 3.6], [0, 0.8, 0], 46), (4.5, [2.0, 1.5, 3.2], [0, 0.4, 0], 46))
    s['s72'].update(boicanh='hang-da', bc=dict(cua=1)); loc('s72', 'brightness(1.1) saturate(0.9)'); hd('s72', 'vl', dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(QU))); may('s72', (0, [-1.1, 1.15, 1.7], [0, 0.7, 0], 44), (3.9, [-0.9, 1.05, 1.4], [0, 0.72, 0], 44))
    for ma, l in (('s73a', 'brightness(1.5) saturate(1.1) hue-rotate(12deg)'), ('s73b', 'brightness(1.6) saturate(1.3)'), ('s73c', 'sepia(0.45) brightness(1.55) saturate(1.35)')): s[ma]['bc'] = dict(co_thu=CT); loc(ma, l); may(ma, (0, [-2.4, 1.5, 4.6], [1.2, 1.9, -2.6], 52), (1.6, [-2.1, 1.5, 4.4], [1.3, 1.9, -2.6], 52))
    for ma in ('s74', 's75', 's76', 's77'): loc(ma, 'brightness(1.35) saturate(1.0)')
    hd('s74', 'vl', bay([[0.8, 0, -1.9, 0], [2.6, 0, 0, 0.01], [4.6, 0, 0, 0.02]], 0, dict(handR=[-0.3, 1.0, 0.1], handL=[0.3, 1.0, 0.1], fingR='palm', fingL='palm'))); s['s74']['cham'] = None
    can('s75', 'vl', -18, 0.95, 30)
    for h in s['s76']['hu']:
        if h['loai'] == 'phi-kiem-la': h.update(duong=[[0.4, 0.1, 1.45, 0.2], [1.0, -0.25, 1.35, 0.55], [4.6, -0.28, 1.38, 0.55]], sang=0.25)
        if h['loai'] == 'vat-bay': h.update(duong=[[1.4, 0.3, 0.9, 0.2], [2.4, 0.42, 1.05, 0.5], [4.6, 0.42, 1.08, 0.5]], co=0.9)
    hd('s76', 'vl', dung([0, 0], 0), tt([0, 0], 0, t0=1.4, **TAY)); may('s76', (0, [1.0, 1.5, 2.1], [0, 1.25, 0.2], 40), (4.5, [0.8, 1.45, 1.8], [0, 1.25, 0.2], 40))
    hd('s77', 'vl', tt([0, 0], 0, handR=[-0.03, 1.02, 0.22], handL=[0.2, 0.82, 0.08], fingR='cam', fingL='relax', head=[0.25, 0, 0])); can('s77', 'vl', 24, 1.25, 34, lech=-0.14)
    hd('s78', 'vl', tt([5, 0], -40, cao=-0.5, spine=[0.15, 0, 0], handR=[-0.14, 1.05, 0.3], handL=[0.14, 1.05, 0.3], fingR='om', fingL='om'))
    hd('s80', 'vl', dict(hd='ngoi', ghe=[3.3, 0.5, 0.5], huong=90, tay='dui', p=dict(handR=[-0.06, 0.98, 0.36], fingR='palm'))); can('s80', 'vl', 34, 1.25, 38, lech=-0.14)
    s['s80']['hu'] = [loe([3.66, 1.15, 0.45], 0.6, 'trang', 0.3), dict(loai='qua-cau', duong=[[0.7, 3.66, 1.12, 0.44], [1.8, 3.66, 1.2, 0.44], [4, 12, 3, 4]], r=0.05, mau=[0.6, 0.6, 0.65], tu=0.7), dict(loai='ghe', vi=[3.3, 0, 0.5], cao=0.5)]
    s['s81']['nv']['vl']['hd'][0].update(p=dict(TAY), lech=-25); loc('s81', 'brightness(1.3) saturate(0.95)')
    loc('s79b', 'sepia(0.55) brightness(0.95)')
    for ma in ('s71', 's74'):
        for h in s[ma]['hu']:
            if h['loai'] == 'bui-no': h['gio'] = 0.1
    import luot_may; luot_may.luot(S)
