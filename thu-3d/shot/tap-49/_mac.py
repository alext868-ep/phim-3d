# Tập 49 — Mac dàn cảnh 02/01/2027 (_viet.py gọi sau cùng)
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
    def MT(vi, goc, cao=1.45, xa=1.5, fov=34, h=0):  # cận máy đứng yên trước mặt người ở vi, mặt quay h
        a = math.radians(h + goc); return canh([round(vi[0] + math.sin(a) * xa, 2), cao, round(vi[1] + math.cos(a) * xa, 2)], [vi[0], cao - 0.06, vi[1]], fov)
    BUONG = dict(handR=[-0.24, 0.84, 0.05], handL=[0.24, 0.84, 0.05], fingR='relax', fingL='relax')
    NOI = dict(handR=[-0.2, 0.96, 0.24], fingR='palm', handL=[0.24, 0.84, 0.05], fingL='relax'); NOI2 = dict(handL=[0.2, 0.95, 0.24], fingL='palm', handR=[-0.24, 0.84, 0.05], fingR='relax')
    CHAP = dict(handR=[-0.04, 0.98, 0.26], handL=[0.04, 0.98, 0.26], fingR='om', fingL='om'); OM = dict(handR=[-0.05, 0.9, 0.24], handL=[0.05, 0.88, 0.25], fingR='om', fingL='om')
    HAT = dict(handR=[-0.22, 1.02, 0.26], handL=[0.22, 1.0, 0.25], fingR='palm', fingL='palm')
    LO = lambda vi, co=0.9, to=0.5, sang=4: dict(loai='vat', ten='lo-suoi', vi=vi, co=co, to=to, sang=sang)
    for x in S:
        h = x.setdefault('hk', {}); x.setdefault('hu', []); h.pop('va', None); h.pop('rung', None); x['cham'] = None
        for n in (x.get('nv') or {}).values():
            for a in n['hd']:
                if a.get('tay') == 'sau': a['tay'] = 'buong'
    RUNG = lambda ma, t, d=0.3, m=0.4: s[ma]['hk'].update(rung=[[t, d]], rung_manh=m)
    AN = dict(hd='dung', vi=[200, 200], huong=0)
    # ---------- A ----------
    s['s01']['hu'] += [LO([-1.25, 0, 1.2]), LO([1.75, 0, -1.75])]; s['s01']['hk']['loc'] = 'sepia(0.3) brightness(1.1)'
    s['s01']['nv']['ls']['hd'] = [dung([0.75, -1.75], -45, cao=0.1)]
    ke('s01', canh([-2.3, 1.2, 3.1], [0.1, 1.0, -0.6], 46, [-1.9, 1.2, 2.8]), canh([0.05, 1.45, 1.25], [0.3, 1.38, -1.3], 42), M('dt', -18, 0.95, 32))
    # ---------- B: đường hang, tu luyện thất ----------
    cat('s03', (0, canh([3.4, 1.7, 0.1], [-0.4, 1.3, 0.1], 50, [12.6, 1.6, 0.1], [9.0, 1.2, 0.1]))); s['s03']['hu'] = []
    s['s04']['nv'] = dict(mn=dict(ma='moc-nhung', hd=[dung([4.2, -0.5], -70), tt([4.2, -0.5], -70, 0.4, spine=[0.15, 0, 0], **NOI)], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.3)), vl=dict(s['s04']['nv']['vl'], hd=[dung([2.9, 0.1], 110)], nhin=[[0, 'nv:mn']]))
    ke('s04', canh([2.0, 1.75, 0.85], [4.1, 1.4, -0.45], 42, [2.15, 1.75, 0.85]), M('mn', 24, 1.05, 33), M('vl', -26, 1.05, 33))
    BG = 'brightness(1.05) saturate(0.8)'
    for m in ('s05', 's06', 's07', 's08', 's09', 's10', 's11', 's12', 's13', 's52'): s[m]['hk']['loc'] = BG; s[m]['hu'].append(LO([-0.9, 0, -1.5], 0.7, 0.5, 9))
    cat('s05', (0, canh([-1.9, 1.3, 1.5], [1.6, 1.0, -0.1], 50, [-1.7, 1.35, 1.3])), (2.8, M('vl', 26, 1.2, 36)))
    VLC = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]; VL = lambda *h, **k: dict(dict(ma='vuong-lam-27t-ao-den', hd=list(h), cam=VLC, bieucam_co={'lanh-lung': 0.5}), **k)
    s['s06']['nv'] = dict(vl=VL(dung([0.6, 0], -60), dict(hd='ngoi-xom', vi=[0.6, 0], huong=-60, t0=0.3, p=dict(handR=[-0.06, 0.2, 0.5], fingR='palm', elbowR=[-0.25, -0.6, -0.1])), nhin=[[0, [0.1, 0.1, 0.3]], [3.4, [-1.5, 1.2, 1]]])); s['s06']['hu'][0]['vi'] = [0.17, 0.1, 0.28]
    cat('s06', (0, canh([-1.0, 0.75, 1.3], [0.5, 0.65, 0.1], 44, [-0.9, 0.75, 1.15])), (ngat('s06', 3.4), M('vl', 28, 1.05, 34)))
    TOA = lambda t0=None, **p: dict(dict(hd='toa-thien', vi=[0, 0], huong=60), **({'t0': t0} if t0 is not None else {}), **(dict(p=p) if p else {})); K1 = dict(handR=[-0.06, 0.95, 0.28], handL=[0.06, 0.93, 0.28], fingR='chi', fingL='chi')
    TR = canh([1.6, 0.9, 1.7], [0.0, 0.8, 0], 42, [1.5, 0.9, 1.55]); NGH = canh([-0.6, 1.1, 1.9], [0.15, 0.8, 0], 42, [-0.4, 1.1, 1.85]); CAOB = canh([1.2, 2.1, 1.5], [0, 0.55, -0.1], 50, [0.9, 2.15, 1.6]); SAULB = canh([-1.6, 1.2, -0.7], [0.5, 0.85, 0.15], 46, [-1.5, 1.2, -0.8])
    s['s07']['nv'] = dict(vl=VL(TOA(**K1))); ke('s07', canh([-1.7, 1.5, 0.9], [1.8, 0.75, -0.05], 48, [-1.5, 1.5, 0.8]), TR)
    VT = lambda *h, **k: VL(*h, **k)
    s['s08']['nv'] = dict(vl=VT(TOA(), TOA(5, head=[0.08, 0.1, 0]), TOA(10, handR=[-0.16, 0.66, 0.26], fingR='palm'), bieucam=[[0, dict(blink=1)], [4.8, {'blink': 0, 'nhiu-may': 0.3}], [11, {'lanh-lung': 0.5}]])); ke('s08', TR, M('vl', -26, 1.05, 33), CAOB, M('vl', 30, 1.15, 34))
    t9 = ngat('s09', 5.0); s['s09']['nv'] = dict(vl=VT(TOA(), TOA(6, head=[0.1, -0.15, 0]), TOA(12, head=[0.05, 0.15, 0]), TOA(18, handR=[-0.14, 0.64, 0.24], fingR='nam'), bieucam=[[0, {'nhiu-may': 0.4}], [8, {'nhiu-may': 0.6}], [18, {'nhiu-may': 0.3, 'angry': 0.3}]], khong_chop=True))
    cat('s09', (0, M('vl', 24, 1.1, 33)), (t9, SAULB), (ngat('s09', 9.0), M('vl', -32, 0.95, 31)), (ngat('s09', 13.2), NGH), (ngat('s09', 17.2), CAOB), (ngat('s09', 20.4), M('vl', 20, 0.95, 31)))
    s['s09b']['nv']['dt']['hd'] = [dung([2.5, -1.15], -68, cao=3.2)]; s['s09b']['hk']['loc'] = 'sepia(0.3) brightness(1.0) saturate(0.7)'; cat('s09b', (0, M('dt', 24, 1.0, 32)))
    s['s10']['nv'] = dict(vl=VT(TOA(0, handR=[-0.02, 1.0, 0.22], fingR='palm'), TOA(5.5), TOA(9.6, **K1), bieucam=[[0, dict(sad=0.3)], [5.5, {'nhiu-may': 0.35}], [9.6, dict(blink=1)]])); ke('s10', M('vl', 26, 1.25, 35), NGH, M('vl', -28, 1.05, 33), TR)
    s['s11']['nv'] = dict(vl=VT(TOA(**K1), bieucam=[[0, dict(blink=1)], [0.8, {'blink': 0, 'nhiu-may': 0.5}], [3, dict(blink=1)]])); cat('s11', (0, CAOB), (2.6, TR)); RUNG('s11', 0.8, 0.6)
    for m in ('s12', 's13', 's52'): s[m]['bc'].pop('khi', None)
    s['s12']['nv'] = dict(vl=VT(TOA(**K1), bieucam=[[0.4, dict(aa=0.5, blink=1)], [2.8, dict(aa=0, blink=1)]])); cat('s12', (0, M('vl', -30, 1.3, 36)))
    CA = [0.34, 0.8, 0.42]; s['s13']['hu'] = [dict(loai='qua-cau', vi=CA, r=0.06, mau=[0.55, 0.75, 1.0], tu=0.8), loe(CA, 1.8, 'lam2', 0.3), LO([-0.9, 0, -1.5], 0.7, 0.5, 9)]
    s['s13']['nv'] = dict(vl=VT(TOA(handR=[-0.12, 0.66, 0.34], handL=[0.12, 0.64, 0.34], fingR='palm', fingL='palm'), nhin=[[0.8, CA]], bieucam=[[0, dict(blink=1)], [1.0, dict(blink=0, surprised=0.4)]])); cat('s13', (0, canh([1.7, 1.15, 0.9], [0.1, 0.9, 0.1], 38, [1.55, 1.15, 0.8])), (2.3, canh([-0.3, 1.0, 1.5], [0.2, 0.88, 0.1], 36)))
    # ---------- C: thất thải thiên uy ----------
    s['s14'].update(boicanh='thuong-tung', bc={}); cat('s14', (0, canh([0, 1.6, 9], [0, 7.5, -12], 58, [0, 2.2, 11])))
    TD = 'brightness(1.02) saturate(0.82)'
    for x in S:
        if x['boicanh'] in ('thong-thien', 'thuong-tung', 'hau-son', 'cho-huyen') and x['ma'] != 's02': x['hk']['loc'] = TD
    A, B = [-1.3, 0.3], [1.3, -0.5]
    s['s15']['nv'] = dict(a=dict(ma='hac-y-nhan', hd=[dung(A, 40), tt(A, 40, 0.7, spine=[-0.1, 0, 0], head=[-0.25, 0, 0], **HAT)], mau=[0.8, 0.68, 0.3], nhin=[[0.6, [0, 9, 4]]], bieucam=[[0.6, dict(surprised=0.9)]]), b=dict(ma='ly-truong-lao', hd=[dung(B, -20), tt(B, -20, 1.4, head=[-0.3, 0, 0], **OM)], nhin=[[1.2, [0, 9, 4]]], bieucam=[[1.4, dict(surprised=0.7)]]))
    s['s15']['hu'] = [s['s15']['hu'][0]]; cat('s15', (0, canh([-0.4, 1.3, 4.0], [0, 1.45, 0], 46, [-0.3, 1.25, 3.6])), (2.0, M('a', 26, 1.5, 36, cao=-0.15)), (3.5, M('b', -26, 1.3, 35, cao=-0.1))); RUNG('s15', 0.6)
    s['s16'].update(boicanh='thuong-tung', gio='sang', bc={}); s['s16']['hk'] = dict(loc=TD); P16 = [[-2.3, 0.3], [0, -0.3], [2.3, 0.1]]
    s['s16']['nv'] = dict(a=dict(ma='de-tu-hnp', hd=[dung(P16[0], 15), tt(P16[0], 15, 0.6, spine=[0.3, 0, 0], head=[0.1, 0, 0], handR=[-0.1, 0.95, 0.24], handL=[0.1, 0.92, 0.25], fingR='nam', fingL='nam')], bieucam=[[0.6, dict(surprised=0.7, sad=0.6)]]), a2=dict(ma='de-tu-hnp', hd=[dict(hd='quy', vi=[-3.5, -0.5], huong=25)], mau=[0.85, 0.88, 0.95], co=0.96, bieucam_co=dict(sad=0.8)), b=dict(ma='trung-nien-huyen-dao', hd=[dict(hd='toa-thien', vi=P16[1], huong=0)], bieucam_co=dict(blink=1)), b2=dict(ma='trung-nien-mat-lanh', hd=[dict(hd='toa-thien', vi=[1.0, -1.1], huong=-5)], bieucam_co=dict(blink=1)), c=dict(ma='ly-truong-lao', hd=[dung(P16[2], -15), tt(P16[2], -15, 1, head=[-0.15, 0, 0], **OM)], nhin=[[8, [0, 9, 5]]], bieucam_co=dict(angry=0.3, surprised=0.4)))
    ke('s16', canh([-0.2, 1.5, 5.4], [0, 1.15, 0], 48, [-0.2, 1.5, 5.0]), M('a', 28, 2.0, 40, -0.25), M('b', 28, 1.7, 40, -0.2), M('c', -26, 1.3, 35, cao=-0.1))
    PN0 = dict(ma='phac-nam-tu-ao-xam'); s['s17'].update(boicanh='thuong-tung', bc={}); s['s17']['nv'] = dict(p=dict(PN0, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0), dict(dung([0, 0], 0), t0=1.6), dict(AN, t0=3.2)], bieucam=[[0, dict(blink=1)], [0.7, dict(blink=0, surprised=0.4)], [1.9, dict(happy=0.7)]], nhin=[[0.8, [0, 9, 6]]]))
    s['s17']['hu'] = [s['s17']['hu'][0], loe([0, 1.1, 0], 3.1, 'trang', 0.35), dict(loai='vet-sang', a=[0, 1.3, 0], b=[18, 22, -40], tu=3.2, den=4.4, mau='trang', co=0.4)]; cat('s17', (0, M('p', -26, 1.6, 38, -0.12)), (1.7, canh([-1.0, 1.5, 3.6], [0.1, 1.55, 0], 46, [-1.0, 1.5, 3.9])))
    DIN = [0, 76, -20]; s['s18'].update(boicanh='thong-thien', bc=dict(may7=True)); s['s18']['hu'] = [dict(loai='vet-sang', a=a, b=[0.5 * i, 8, -14], tu=0.3 + i * 0.35, den=2.2 + i * 0.35, mau=m, co=1.1) for i, (a, m) in enumerate(zip([[-90, 40, -60], [80, 30, -50], [-60, 50, 10], [70, 55, -90], [-110, 25, -30], [50, 45, 5]], ['vang', 'do', 'lam', 'tim', 'trang', 'luc']))]; cat('s18', (0, canh([10, 5, 32], [0, 26, -20], 62, [9, 6, 35])))
    s['s19']['chu'][0].update(tu=8.6, den=11.6)
    # ---------- D: tề tựu ----------
    s['s20']['hu'] = [loe([0, 1.2, -1], 1.0, 'lam2', 0.4), LO([-1.25, 0, 1.2]), LO([1.75, 0, -1.75])]; cat('s20', (0, canh([0.5, 1.35, 1.3], [0, 1.2, -1], 40)), (ngat('s20', 2.4), canh([-2.4, 1.5, 3.2], [0.1, 0.8, -0.8], 48, [-2.0, 1.4, 2.8])), (ngat('s20', 5.8), canh([2.6, 2.4, 2.6], [-0.2, 0.6, -0.6], 48, [2.9, 2.5, 2.8])))
    s['s21']['hu'] = [dict(loai='vat', ten='ngoc-gian', vi=[0.45, 0.75, -0.35], co=1.4, tu=2.2), loe([0, 1.2, 0], 2.9, 'trang', 0.35)]; cat('s21', (0, canh([0.75, 1.25, -1.5], [0, 1.0, 0], 42)), (1.5, canh([1.1, 1.3, -2.6], [0, 1.25, 0], 44)))
    s['s22'].update(boicanh='thuong-tung', gio='sang', bc={}); s['s22']['hk'] = dict(loc=TD); cat('s22', (0, canh([0, 1.5, 6.5], [0, 2.0, -2], 54, [0, 1.6, 7.2])), (ngat('s22', 4.4), canh([-6, 1.2, 5.5], [1.0, 5.0, -4], 56, [-6.3, 1.2, 5.9])))
    for i, n in enumerate(s['s22']['nv'].values()):
        for a in n['hd']: 
            if a.get('t0'): a['t0'] = 1.2 + i * 1.0; a['duong'] = [[1.2 + i * 1.0, -5 + i * 2, 0, -2], [3.0 + i * 1.0, -4 + i * 2, 16, -14]]
    for i, h in enumerate(s['s22']['hu'][1:]): h.update(tu=1.3 + i * 1.0, den=3.2 + i * 1.0, co=0.5, b=[-4 + i * 2, 16, -14])
    ke('s23', canh([6, 1.6, 14], [0, 16, -20], 56, [6, 1.8, 15], [0, 30, -20]), canh([0, 26, 46], [0, 40, -20], 56, [5, 30, 48]), canh([2.6, 1.2, -10.5], [0, 4.5, -17], 56, [2.9, 1.2, -9.8], [0, 7.0, -18]), canh([-16, 12, 24], [0, 34, -20], 60, [-20, 15, 28]))
    # ---------- E: Phác Nam Tử trước tháp ----------
    PN, SG = [-2.2, -10.2], [0.4, -13.3]; HP, HS_ = 140, -40; XP = [200, 200]
    PNd = lambda *h, **k: dict(dict(PN0, hd=list(h) or [dung(PN, HP)], nhin=[[0, 'nv:sg']]), **k); SGd = lambda *h, **k: dict(dict(ma='lam-dich-su-gia', hd=list(h) or [dung(SG, HS_)], bieucam_co=dict(happy=0.3), nhin=[[0, 'nv:p']]), **k)
    DA = [dict(loai='vat', ten='tang-da', vi=[v[0], round(-0.3 * c, 2), v[2]], co=c) for v, c in (([-5.6, 0.2, -13.2], 1.3), ([-4.9, 0.1, -13.9], 0.7), ([5.2, 0.25, -13.6], 1.5), ([6.4, 0.1, -12.6], 0.8), ([-8.5, 0.2, -9.5], 1.6), ([9.2, 0.2, -8.6], 1.7), ([-3.4, 0.05, 0.6], 0.6), ([3.9, 0.1, 1.2], 0.9))]
    for x in S:
        if x['boicanh'] == 'thong-thien' and x['ma'] not in ('s02', 's18', 's23'): x['hu'] += DA
    PL = canh([-4.6, 1.7, -7.3], [-0.9, 1.25, -12.2], 46, [-4.3, 1.7, -7.5]); HAIN = canh([2.2, 1.6, -8.9], [-1.1, 1.2, -12.0], 46, [2.0, 1.6, -9.1]); OSG = canh([1.42, 1.8, -13.75], [-1.7, 1.35, -10.5], 40, [1.36, 1.8, -13.68]); OPN = canh([-2.75, 1.8, -9.1], [0.3, 1.35, -13.2], 40, [-2.65, 1.8, -9.2])
    P24 = dict(PN0, hd=[AN, dict(dung(PN, 40), t0=0.5), dict(di(PN, [PN[0] + 0.9, PN[1] + 1.1], 5.0, 7.0)), dict(dung([PN[0] + 0.9, PN[1] + 1.1], 30), t0=7.0), tt([PN[0] + 0.9, PN[1] + 1.1], 30, 11, **OM)], bieucam_co={'lanh-lung': 0.4}); s['s24']['nv'] = dict(p=P24); s['s24']['hu'][0].update(vi=[PN[0], 1.2, PN[1]], co=0.35)
    ke('s24', canh([1.2, 1.5, -4.6], [-1.8, 2.1, -11], 50, [1.0, 1.5, -4.9]), M('p', 26, 1.3, 35), canh([-4.4, 0.7, -5.4], [-1.0, 1.6, -9.6], 50, [-4.2, 0.7, -5.6]), M('p', -24, 1.2, 34))
    s['s25']['nv'] = dict(p=dict(PN0, hd=[tt(PN, 40, head=[-0.2, 0, 0], **BUONG)], nhin=[[0, [0, 30, 4]]], bieucam_co=dict(sad=0.5, surprised=0.2))); cat('s25', (0, canh([-1.5, 1.2, -8.7], [PN[0], 1.5, PN[1]], 34, [-1.55, 1.2, -8.85])))
    VN = 'sepia(0.72) hue-rotate(-22deg) saturate(1.5) brightness(1.3)'
    for m in ('s26', 's27'): s[m].update(boicanh='phe-tich', gio='dem', bc=dict(han=0.4)); s[m]['hk'] = dict(loc=VN, fade_vao=0.3, fade_ra=0.3)
    LU = [('phac-nam-tu', 0), ('ly-truong-lao', -1.5), ('trung-nien-huyen-dao', 1.5), ('tam-to', -2.9), ('hac-y-nhan', 2.9)]; t26 = [ngat('s26', x) for x in (4.0, 7.6, 11.0)]
    s['s26']['nv'] = {f'n{i}': dict(ma=m, hd=[di([x, -2.4 - 0.5 * (i % 2)], [x * 0.9, 1.2 - 0.5 * (i % 2)], 0, 6.5), dung([x * 0.9, 1.2 - 0.5 * (i % 2)], 0, t0=6.5)] + ([dict(AN, t0=t26[2] - 0.05)] if i else []), bieucam_co={'nhiu-may': 0.5}) for i, (m, x) in enumerate(LU)}
    s['s26']['hu'] = [dict(loai='khoi', vi=[x, 0.1, -3.5], cao=2.2, n=14, co=1.6, a=0.14, gio=0.5, mau=[0.35, 0.16, 0.12]) for x in (-4, 0, 4)] + [loe([-5 + 2.1 * i, 2.5 + (i % 3), -7], 0.8 + i * 0.9, ['do', 'vang', 'do'][i % 3], 0.8) for i in range(12)]
    cat('s26', (0, canh([0.4, 0.8, 5.4], [0, 1.4, -1], 50, [0.3, 0.8, 5.8])), (t26[0], canh([3.4, 1.5, 3.6], [-0.2, 1.3, -0.3], 46, [3.1, 1.5, 3.9])), (t26[1], canh([-0.9, 1.35, 3.0], [0.0, 1.45, 1.0], 38)), (t26[2], canh([0.3, 2.6, 6.2], [0, 0.9, 1.0], 46, [0.4, 3.2, 7.4])))
    T27 = [ngat('s27', x) for x in (4.4, 8.8, 13.0, 16.0)]; PP, AA, BB = [-2.6, 1.6], [0.7, -0.5], [-0.5, -0.5]
    s['s27']['nv'] = dict(p=dict(ma='phac-nam-tu', hd=[dict(hd='quy', vi=PP, huong=125)], nhin=[[0, 'nv:a']], bieucam_co=dict(surprised=0.7, sad=0.7)), a=dict(ma='ly-truong-lao', hd=[dung(AA, -90), tt(AA, -90, 9.0, spine=[-0.15, 0, 0], **HAT), dict(AN, t0=T27[3] + 1.2)], mau=[0.8, 0.75, 0.6], nhin=[[0, 'nv:b']], bieucam=[[0, {'nhiu-may': 0.5}], [9, dict(surprised=0.9)]]), b=dict(ma='trung-nien-mat-lanh', hd=[dung(BB, 90), tt(BB, 90, T27[2], handR=[-0.1, 1.15, 0.42], fingR='palm', handL=[0.24, 0.84, 0.05], fingL='relax')], nhin=[[0, 'nv:a']], bieucam_co={'lanh-lung': 0.7}))
    s['s27']['hu'] = [dict(loai='suong-den', nv='a', tu=T27[2] + 0.6, an=T27[3] + 1.2), dict(loai='phun-khi', tu_vi=[AA[0], 1.1, AA[1]], den_vi=[BB[0] + 0.15, 1.5, BB[1]], tu=T27[3] - 0.5, den=T27[3] + 1.8, mau=[0.7, 0.15, 0.15], day=0.04)] + [loe([-5 + 2.3 * i, 2.5 + (i % 3), -7], 0.5 + i * 1.2, ['do', 'vang'][i % 2], 0.7) for i in range(6)]
    cat('s27', (0, canh([-1.5, 1.0, 3.2], [-2.5, 0.9, 1.5], 40, [-1.6, 1.0, 3.0])), (T27[0], canh([-2.9, 1.7, 3.1], [-0.2, 1.15, -0.4], 46, [-2.8, 1.7, 2.9])), (T27[1], canh([0.6, 1.5, 1.6], [0.0, 1.35, -0.6], 42, [0.5, 1.5, 1.4])), (T27[2], canh([1.0, 1.35, 0.9], [-0.45, 1.45, -0.5], 36)), (T27[3], canh([-2.5, 1.5, 2.9], [0.0, 1.1, -0.4], 42, [-2.4, 1.5, 2.7])))
    tp = G['s28']['thoai'][1]['at']; s['s28']['nv'] = dict(p=dict(PN0, hd=[dung(PN, 40), tt(PN, 40, 3.5, handR=[-0.18, 0.95, 0.24], fingR='nam', handL=[0.24, 0.84, 0.05]), dict(dung(PN, HP), t0=tp - 1.2), tt(PN, HP, tp, spine=[0.3, 0, 0], head=[0.1, 0, 0], **CHAP)], nhin=[[0, [0, 2, 4]], [tp - 1.3, [0.4, 1.3, -15]]], bieucam=[[0, dict(sad=0.4)], [3.5, {'nhiu-may': 0.6}], [tp, dict(happy=0.2)]]))
    cat('s28', (0, M('p', 24, 1.15, 34)), (ngat('s28', 4.2), canh([0.6, 1.0, -7.2], [-2.0, 1.5, -10.6], 46, [0.4, 1.0, -7.4])), (ngat('s28', 8.2), M('p', -26, 0.95, 32)), (tp - 1.3, PL))
    s['s29']['nv'] = dict(p=PNd(tt(PN, HP, spine=[0.25, 0, 0], **CHAP), dict(dung(PN, HP), t0=3.2), nhin=[[0, [0.4, 1.3, -15]]]), sg=SGd(di([0, -15.2], SG, 1.0, 3.0), dict(dung(SG, HS_), t0=3.0))); cat('s29', (0, PL), (2.9, M('sg', 26, 1.25, 35)))
    TUI = [['tui', 'rightHand', dict(pos=[0, 0.03, 0.04])]]; s['s30']['nv'] = dict(p=PNd(dung(PN, HP), tt(PN, HP, 0.4, spine=[0.15, 0, 0], handR=[-0.06, 0.98, 0.34], handL=[0.08, 0.95, 0.33], fingR='palm', fingL='palm'), cam=TUI), sg=SGd()); ke('s30', OSG, M('p', 26, 1.15, 34))
    s['s31']['nv'] = dict(sg=SGd(dung(SG, HS_), tt(SG, HS_, 0.5, **NOI), tt(SG, HS_, 5, **BUONG), tt(SG, HS_, 9.5, handR=[-0.14, 1.05, 0.3], fingR='chi', handL=[0.24, 0.84, 0.05]), tt(SG, HS_, 14, **NOI2), bieucam=[[0, dict(happy=0.7)], [5, dict(happy=0.3)]]), p=PNd(dung(PN, HP), tt(PN, HP, 15.8, spine=[0.25, 0, 0], **CHAP), bieucam=[[0, dict(happy=0.2)], [13, dict(happy=0.5, surprised=0.5)]]))
    ke('s31', M('sg', 26, 1.2, 35), HAIN, OSG, M('sg', -26, 1.1, 34), M('p', 26, 1.1, 34))
    # ---------- F: các Nguyên Anh ----------
    HO_, NG_ = [3.0, -9.3], [4.2, -8.6]; DAM = {k: v for k, v in s['s33']['nv'].items() if k not in ('p', 'sg')}; DAM['ho']['hd'] = [dung(HO_, -150)]; DAM['ng']['hd'] = [dung(NG_, -150)]
    s['s32']['nv'] = dict(p=PNd(), sg=SGd(nhin=[[1, 'nv:ho']]), ho=dict(ma='tran-hoan', hd=[AN, dict(dung(HO_, -150), t0=0.8), tt(HO_, -150, 1.2, spine=[0.25, 0, 0], **CHAP)], nhin=[[0, 'nv:sg']], bieucam_co=dict(happy=0.3)), ng=dict(ma='tran-nghien', hd=[AN, dict(dung(NG_, -150), t0=0.9), tt(NG_, -150, 3.6, spine=[0.25, 0, 0], **CHAP)], nhin=[[0, 'nv:sg']], bieucam_co=dict(happy=0.5)))
    cat('s32', (0, canh([5.6, 1.7, -6.0], [1.6, 1.25, -11.2], 48, [5.3, 1.7, -6.3])), (ngat('s32', 3.0), canh([2.2, 1.45, -11.1], [3.5, 1.35, -9.0], 42, [2.3, 1.45, -10.9])))
    NH = lambda **k: dict(dict(p=PNd(), sg=SGd()), **{a: dict(b) for a, b in DAM.items()}, **k)
    for m in ('s33', 's34', 's35'): s[m]['nv'] = NH()
    s['s33']['nv']['sg'] = SGd(tt(SG, HS_, 0.5, **OM)); ke('s33', M('sg', 28, 1.25, 35), HAIN)
    cat('s34', (0, canh([-9, 3.0, 1.5], [0, 1.0, -9], 52, [-5, 2.8, 1.5])), (2.4, canh([1.4, 2.1, -15.0], [-0.6, 1.0, -7.0], 54, [-0.6, 2.1, -15.0])))
    s['s35']['nv']['sg'] = SGd(nhin=[[0.6, [-12, 12, 20]]], bieucam=[[0.6, dict(surprised=0.3)], [2.0, dict(happy=0.5)]]); cat('s35', (0, M('sg', 24, 1.1, 34)))
    # ---------- G: mở thông đạo ----------
    DTV = [-0.6, -8.0]; DTP = dict(ma='da-tu-tai', hd=[dung(DTV, 175)], bieucam_co={'lanh-lung': 0.5}, nhin=[[0, 'nv:sg']])
    s['s36']['nv'] = NH(dt=DTP); s['s36']['nv']['sg'] = SGd(dung(SG, -10), tt(SG, -10, 0.5, head=[-0.15, 0, 0], handR=[-0.12, 1.0, 0.28], handL=[0.12, 0.98, 0.28], fingR='chi', fingL='chi'), nhin=[[0.6, [0, 30, 10]]], bieucam_co={'nhiu-may': 0.4}); cat('s36', (0, canh([-0.5, 0.9, -11.1], [0.35, 1.35, -13.3], 42, [-0.4, 0.9, -11.4])))
    s['s37']['nv'] = NH(dt=DTP); cat('s37', (0, canh([3.0, 1.0, 0.5], [0, 15, -20], 62, [3.2, 1.0, 0.9])), (3.4, canh([0, 18, 42], [0, 62, -20], 60, [0, 16, 46])))
    cat('s38', (0, canh([0, 30, 55], [0, 82, -20], 60, [0, 28, 60], [0, 108, -20])))
    cat('s39', (0, canh([0, 60, 50], [0, 150, -20], 62, [0, 60, 42])))
    NHO = [(k, v) for k, v in s['s40']['nv'].items()]
    for k, v in NHO: v['nhin'] = [[0, [0, 60, -20]]]
    s['s40']['nv']['p'] = PNd(nhin=[[0, [0, 60, -20]]]); s['s40']['nv']['sg'] = SGd(); s['s40']['nv']['dt'] = dict(DTP)
    cat('s40', (0, canh([1.0, 2.6, -14.8], [-0.4, 1.0, -6.5], 56, [0.8, 2.7, -15.1])), (2.5, canh([-10.5, 1.3, -6.5], [-5.5, 1.1, -4.6], 48, [-10.2, 1.3, -6.5]))); RUNG('s40', 0.6, 0.5)
    DN, LG = [-5.4, -7.2], [6, -7]; SKY = [0, 130, -14]
    BON = lambda sg=None, **k: dict(dict(p=dict(PN0, hd=[dung(PN, 165)], nhin=[[0, SKY]]), dt=dict(DTP, hd=[dung(DTV, 175)], nhin=[[0, SKY]]), d0=dict(ma='dao-nhan-toc-trang', hd=[dung(DN, 150)], nhin=[[0, SKY]]), d1=dict(ma='lao-gay-thien-dao', hd=[dung(LG, -150)], nhin=[[0, SKY]])), **(dict(sg=sg) if sg else {}), **k)
    s['s41']['nv'] = BON(); F4 = lambda v, h, g: MT(v, g, 1.3, 1.7, 36, h)
    cat('s41', (0, F4(PN, 165, 26)), (1.25, F4(DTV, 175, -26)), (2.5, F4(DN, 150, 26)), (3.75, F4(LG, -150, -26))); s['s41']['chu'] = [dict(text=x, kieu='goc', tu=0.1 + i * 1.25, den=1.2 + i * 1.25) for i, x in enumerate(['Phác Nam Tử — Huyền Đạo Tông', 'Dạ Tự Tại — Thi Âm Tông', 'đạo nhân tóc trắng — Phiêu Miểu Tông', 'lão gầy — Thiên Đạo Môn'])]
    ST = [1.6, -12.4]; SGT = lambda *h, **k: SGd(*(h or [tt(ST, 0, None, 6, spine=[0.15, 0, 0], head=[-0.15, 0, 0], **CHAP)]), **dict(dict(nhin=[[0, [0, 60, 0]]], bieucam_co=dict(sad=0.2)), **k))
    s['s42']['nv'] = BON(SGT(dict(hd='dung-kiem', duong=[[0, *[SG[0], 0, SG[1]]], [1.7, ST[0], 6, ST[1]]], lech=-20), tt(ST, 0, 1.7, 6, spine=[0.15, 0, 0], head=[-0.15, 0, 0], **CHAP))); cat('s42', (0, canh([-3.4, 1.4, -4.6], [0.6, 3.6, -13], 54, [-3.4, 1.4, -4.8])), (ngat('s42', 3.0), M('sg', 26, 1.6, 36, cao=-0.25)))
    TROI = canh([0, 50, 34], [0, 138, -12], 52, [0, 52, 30]); TROIX = canh([0, 62, 26], [0, 134, -10], 44, [0, 64, 22]); DUOI = canh([-2.2, 0.9, -2.6], [-0.4, 9.5, -17], 62, [-2.3, 0.9, -2.3]); MATT = canh([0.4, 0.8, -13.4], [-1.4, 1.5, -8.4], 56, [0.2, 0.8, -13.7]); CHOPT = canh([5, 14, 24], [0, 105, -16], 66, [5, 12, 27])
    cat('s43', (0, canh([0, 30, 50], [0, 140, -18], 62, [0, 34, 42])), (3.2, MATT)); RUNG('s43', 0.6, 0.8)
    s['s44']['nv'] = BON(); [v.update(bieucam_co=dict(sad=0.7, surprised=0.6)) for v in s['s44']['nv'].values()]; s['s44']['hu'] = DA + [dict(loai='hao-quang', nv=k, tu=0.3, mau='do') for k in ('p', 'dt', 'd0', 'd1')]; ke('s44', MATT, F4(DN, 150, -24)); RUNG('s44', 0, 5, 0.15)
    s['s45']['nv'] = BON(); s['s45']['nv']['p'].update(bieucam=[[0, dict(surprised=0.5, sad=0.5)], [8, dict(sad=0.6, blink=0.5)]], hd=[dung(PN, 165), tt(PN, 165, 4.5, **OM)]); ke('s45', F4(PN, 165, 26), TROIX, MATT, MT(PN, -24, 1.35, 1.2, 33, 165))
    ke('s46', TROI, F4(DTV, 175, 26), CHOPT); s['s46']['nv'] = BON(SGT()); ke('s47', CHOPT, MATT, TROIX, F4(PN, 165, -26), M('sg', 26, 1.6, 36, cao=-0.25), TROI, F4(LG, -150, 24), DUOI); s['s47']['nv'] = BON(SGT()); s['s47']['chu'][0].update(tu=9.0, den=22.0)
    LBV = [[(i - 3) * 1.0, 0.05, -11.3 + 0.25 * (i % 2)] for i in range(7)]; LBD = [dict(loai='vat', ten='lenh-bai', vi=v, co=2.0) for v in LBV]
    s['s48']['hu'] = DA + [dict(loai='vet-sang', a=[v[0] * 2, 26, -4], b=v, tu=0.1 + i * 0.25, den=0.55 + i * 0.25, mau='vang', co=0.25) for i, v in enumerate(LBV)] + [dict(h, tu=0.55 + i * 0.25) for i, h in enumerate(LBD)] + [loe([v[0], 0.2, v[2]], 0.55 + i * 0.25, 'vang', 0.25) for i, v in enumerate(LBV)]
    s['s48']['nv'] = BON(SGT()); cat('s48', (0, canh([5.2, 1.5, -9.9], [-0.4, 0.5, -11.3], 48, [4.9, 1.45, -10.0])), (2.5, canh([0.6, 0.55, -12.9], [0.0, 0.35, -10.8], 48, [0.5, 0.6, -13.0]))); RUNG('s48', 0.5, 1.6, 0.25)
    for m in ('s49', 's49b', 's50'): s[m]['hu'] = DA + LBD; s[m]['nv'] = BON(SGT())
    cat('s49', (0, TROI), (1.5, MATT)); cat('s49b', (0, TROIX)); ke('s50', TROIX, MATT, CHOPT, F4(DN, 150, 26), TROI, F4(LG, -150, -24), canh([-1.2, 7.3, -9.6], [1.6, 7.2, -12.4], 40, [-1.1, 7.3, -9.7])); s['s50']['hk'].pop('rung', None)
    cat('s51', (0, canh([0, 55, 88], [0, 112, -4], 50, [0, 55, 80])), (3.3, MATT)); s['s51']['nv'] = BON()
    s['s52']['nv'] = dict(vl=VT(TOA(**K1), bieucam_co=dict(blink=1))); s['s52']['hu'].append(loe([0.07, 0.98, 0.12], 2.6, 'luc', 0.12)); ke('s52', M('vl', 24, 1.1, 34), dict(vi=dict(nv='vl', bo='nguc', goc=14, xa=0.55), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.05, 0.05]), fov=32))
    s['s53']['nv'] = BON(SGT(bieucam_co=dict(surprised=0.6, sad=0.4))); cat('s53', (0, canh([0, 34, 52], [0, 112, -18], 58, [0, 34, 48])), (ngat('s53', 4.4), M('sg', -24, 1.6, 36, cao=-0.25)), (ngat('s53', 6.2), CHOPT)); RUNG('s53', 1.4, 0.8)
    s['s54']['nv'] = BON(); cat('s54', (0, canh([4, 10, 30], [0, 84, -18], 64, [4, 9, 34])), (3.0, MATT)); RUNG('s54', 1.4, 0.6)
    # ---------- I: tan ----------
    for v in ('s55', 's56'): s[v]['hu'] = DA + LBD
    N0 = [[0, 'nv:sg'], [2.0, [0, 2, -15]]]; s['s55']['nv'] = BON(SGd(dict(hd='dung-kiem', duong=[[0, ST[0], 4, ST[1]], [1.2, SG[0], 0, SG[1]]], lech=180), dict(dung(SG, 0), t0=1.2), tt(SG, 0, 1.7, **NOI), di(SG, [0, -15.6], ngat('s55', 9.5), ngat('s55', 9.5) + 2.2), dict(AN, t0=ngat('s55', 9.5) + 2.2), nhin=[[1.4, 'nv:dt']], bieucam_co={'nhiu-may': 0.5}), p=dict(PN0, hd=[dung(PN, 150)], nhin=N0), dt=dict(DTP, nhin=N0), d0=dict(ma='dao-nhan-toc-trang', hd=[dung(DN, 145)], nhin=N0), d1=dict(ma='lao-gay-thien-dao', hd=[dung(LG, -140)], nhin=N0))
    s['s55']['thoai'][0]['nv'] = 'sg'; cat('s55', (0, canh([-3.6, 2.0, -5.0], [0.4, 1.6, -13.2], 50, [-3.5, 2.0, -5.3])), (ngat('s55', 3.6), M('sg', 26, 1.25, 35)), (ngat('s55', 6.6), F4(LG, -140, 24)), (ngat('s55', 9.4), canh([3.4, 1.6, -7.6], [-0.2, 1.3, -13.6], 50, [3.3, 1.6, -7.9])))
    for i, (v, h) in enumerate(zip(LBV, s['s56']['hu'][len(DA):])): h['den'] = 1.9
    NG7 = s['s56']['nv']
    for i, n in enumerate(NG7.values()): n.update(hd=[di([LBV[i][0] * 1.3, -8.0], [LBV[i][0], -10.7], 0, 1.3), dict(hd='ngoi-xom', vi=[LBV[i][0], -10.7], huong=180, t0=1.4, p=dict(handR=[-0.06, 0.25, 0.5], fingR='cam', elbowR=[-0.25, -0.6, -0.1])), dict(dung([LBV[i][0], -10.7], 180), t0=2.6), tt([LBV[i][0], -10.7], 180, 2.9, handR=[-0.12, 0.98, 0.25], fingR='cam', handL=[0.24, 0.84, 0.05])], cam=[['lenh-bai', 'rightHand', dict(pos=[0, 0.03, 0.03], tu=1.9)]], nhin=[])
    cat('s56', (0, canh([3.6, 1.6, -13.9], [-0.9, 0.7, -10.4], 52, [3.3, 1.6, -14.0])), (2.6, canh([-1.6, 1.4, -13.6], [0.4, 1.2, -10.7], 46, [-1.3, 1.4, -13.6])))
    s['s57']['hu'] = DA + [dict(loai='vet-sang', a=[-3 + i * 1.5, 1.6, -9], b=[-50 + i * 24, 34, -60], tu=0.3 + i * 0.35, den=2.0 + i * 0.35, mau=m, co=0.7) for i, m in enumerate(['trang', 'do2', 'vang', 'luc', 'trang'])]; cat('s57', (0, canh([4.5, 1.2, 4.0], [-4, 11, -24], 62, [4.8, 1.2, 4.6])))
    g = s['s58']['nv']; g['g'] = dict(g['g'], hd=[dung([6, -7], 30), tt([6, -7], 30, 0.5, **NOI)], nhin=[[0, 'nv:a']]); g['a']['hd'] = [dung([7.2, -5.2], -150)]; g['b']['hd'] = [dung([8.1, -6.0], -110)]; g['c']['hd'] = [dung([6.3, -4.6], 175)]
    for k in 'abc': g[k]['nhin'] = [[0, 'nv:g']]
    cat('s58', (0, canh([4.3, 1.7, -3.2], [6.6, 1.25, -6.2], 48, [4.5, 1.7, -3.4])), (2.0, M('g', -24, 1.1, 33)))
    for x in S:
        if not x.get('nv'): x['nv'] = {}
