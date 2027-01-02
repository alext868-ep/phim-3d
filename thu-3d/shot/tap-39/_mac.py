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
    DL_F, VL_F, VL_XA, TM_G, DL_LUI, DL_CHAY, BEN_DL, VL_TM = [-5.2, 0.5], [5.2, 0.5], [7.5, 3.5], [-3.6, 0.5], [-7.0, -0.5], [-8.3, -1.5], [-7.4, -1.0], [2.6, 0.2]
    THU = dict(handR=[-0.16, 1.05, 0.34], handL=[0.2, 0.85, 0.1], fingR='palm', fingL='relax'); LEN = dict(handL=[0.25, 1.2, 0.45], handR=[-0.2, 0.85, 0.1], fingL='chi', fingR='relax')
    VUOT = dict(spine=[0.35, 0, 0], handR=[-0.2, 1.15, 0.48], handL=[0.2, 1.05, 0.5], fingR='om', fingL='om')
    DONG = dict(spine=[-0.1, 0, 0], handR=[-0.24, 1.1, 0.42], handL=[0.26, 0.95, 0.36], fingR='palm', fingL='palm')
    BG = [0.42, 0.7, 1.0]
    def loe(vi, tu, mau='tim', co=0.5): return dict(loai='loe-diem', vi=vi, tu=tu, mau=mau, co=co)
    def CK(**k): return dict({'loai': 'cu-kiem', 'vi': [-2, 7.4, -4], 'dai': 13, 'tu': -3, 'dich': [VL_F[0] - 1.0, VL_F[1]], 'bien': 6}, **k)
    def CHUONG(**k): return dict({'loai': 'man-sang', 'vi': [DL_F[0], 0, DL_F[1]], 'r': 2.05, 'mau': 0xf0d890, 'tu': -5}, **k)
    LUC = [dict(loai='qua-cau', vi=[1.0, 0.9, -0.6], mau=[0.3, 1, 0.45], r=0.1, roi=2.2)]
    def vong(P, T, r=0.85, w=5.2, h=1.25): # phi kiếm hộ thân: kiếm thật lượn vòng quanh người
        D = []; n = int(T / 0.08) + 1
        for i in range(n): t = i * 0.08; x, z = P(t); D.append([t, x + math.cos(t * w) * r, h + math.sin(t * w * 0.7) * 0.25, z + math.sin(t * w) * r])
        return dict(loai='phi-kiem-la', duong=D, mau=[[0, 'bac']], co=0.6, sang=0.12)
    for x in S:
        if (x.get('hk') or {}).get('loc', '').startswith('saturate(0.75)'): x['hk']['loc'] = 'saturate(1.0) brightness(1.22)'
        if 'va' in (x.get('hk') or {}): x['hk'].pop('va') # khung âm bản trắng xoá quá dày → bỏ, giữ rung + loé
        x['hu'] = [h for h in x.get('hu', [])]
        for h in x['hu']:
            if h['loai'] == 'kim-giao': h['mau'] = [0.35, 0.95, 0.5] if 'tam' in h else [0.75, 0.85, 1.0]
            if h['loai'] == 'cu-kiem' and h.get('dai') == 14: h.update(vi=[-2, 7.4, -4], dai=13)
            if h['loai'] == 'man-sang' and h.get('r') == 1.3: h['r'] = 2.05
            if h['loai'] == 'phi-kiem-la': h['sang'] = 0.22
            if h['loai'] == 'qua-cau': h['roi'] = 2.2
        for n, v in (x.get('nv') or {}).items():
            if v.get('ma') == 'hac-y-nhan': v['ma'] = 'thi-mi'; v.pop('mau', None)
            for h in v.get('hd', []):
                if h['hd'] == 'nga': h.clear(); h.update(hd='nam', vi=[1.0, -0.6], huong=70, cao=0.04)
                if h['hd'] == 'dung-kiem': h['lech'] = -25 if h['duong'][-1][1] >= h['duong'][0][1] else 25; h['p'] = dict(VUOT if n == 'tm' else TAY)
                if h['hd'] == 'toa-thien': h.update(mo_mat=True, p=dict(handR=[-0.06, 0.66, 0.28], handL=[0.06, 0.62, 0.26], fingR='chi', fingL='chi'))
                if h['hd'] == 'ngoi-bet' and n == 'dlt': v.update(mau=BG); h.update(hd='tu-the', vi=h['vi'], p=dict(DONG), huong=40)
    # A–D
    hd('s01', 'dl', di([3.9, 0.2], [5.9, 0.2], 0, 2.8)); may('s01', (0, [8.6, 1.3, 3.2], [5.6, 0.8, 0.1], 46), (3.2, [8.2, 1.2, 3.0], [5.8, 0.8, 0.1], 44))
    may('s04', (0, [5.4, 1.7, 5.8], [5.2, 1.1, 0.5], 50))
    hu('s05', vong(lambda t: (-8 + 6 * min(1, t / 3.6), -0.5 + 0.9 * min(1, t / 3.6)), 5)); may('s05', (0, [-1.2, 1.4, 3.6], [-4.6, 1.15, 0], 44), (4, [0.4, 1.45, 3.2], [-2.0, 1.2, 0.3], 42))
    can('s06', 'dlt', -22, 1.0, 30)
    for m, T in (('s06', 8.5), ('s11', 12), ('s13', 3.2), ('s16', 9)): hu(m, vong(lambda t: (-2.0, 0.4) if m in ('s06', 's11') else (1.8, 0.4) if m == 's16' else (3.4, 0.2), T, 1.0), giu=())
    for m in ('s07', 's08', 's10'): s[m]['hk']['loc'] = 'saturate(0.9) brightness(1.1)'
    s['s09']['hk']['loc'] = 'saturate(0.9) brightness(1.1)'
    hd('s07', 'dl', tt([0.5, 0.2], 60, **THU)); hd('s08', 'dl', tt([0.5, 0.2], 60, **dict(THU, handR=[-0.2, 1.15, 0.42], fingR='chi')))
    hd('s09', 'dl', tt([0.5, 0.2], 60, **dict(THU, handR=[-0.2, 1.15, 0.42])), tt([0.5, 0.2], 60, 0.6, handR=[-0.14, 0.95, 0.14], handL=[0.02, 0.98, 0.24], fingR='relax', fingL='om', spine=[0.15, 0, 0]))
    hu('s09', PK([[0.2, 2.6, 1.5, 1.7], [0.6, 0.75, 1.1, 0.55], [1.1, -1.2, 0.9, -0.8], [3, -6, 1.2, -3]], tu=0.2), loe([0.72, 1.1, 0.5], 0.6, 'do', 0.1)); can('s09', 'dl', -22, 1.3, 34, -0.14)
    can('s11', 'dlt', -25, 1.05); can('s16', 'dlt', -18, 0.95, 30)
    hd('s13', 'dlt', dict(hd='quy', vi=[3.4, 0.2], huong=90, p=dict(handR=[-0.03, 0.97, 0.25], handL=[0.2, 0.6, 0.2], fingR='cam', head=[-0.1, 0, 0]))); may('s13', (0, [4.9, 1.05, 1.4], [3.55, 0.95, 0.2], 40), (3, [4.75, 1.05, 1.3], [3.55, 0.95, 0.2], 40))
    hd('s14', 'dlt', dict(hd='quy', vi=[3.4, 0.2], huong=90, p=dict(handR=[-0.14, 0.72, 0.34], handL=[0.2, 0.6, 0.2], fingR='palm', head=[-0.08, 0, 0])))
    hu('s14', PK([[0.2, 4.6, 1.12, 0.2], [1.6, 4.2, 1.1, 0.2]], tu=0.2, mui=[3.4, 1.08, 0.2], co=0.6), loe([4.5, 1.12, 0.2], 0.2, 'lam2', 0.2)); may('s14', (0, [4.5, 1.25, 2.5], [3.85, 1.0, 0.2], 40), (3, [4.3, 1.2, 2.2], [3.85, 1.0, 0.2], 40))
    s['s15']['hu'] = [h for h in s['s15']['hu'] if h['loai'] == 'phi-kiem-la'] + [loe([3.4, 1.35, 0.15], t, 'vang', 0.3) for t in (0.6, 1.2, 1.8)]
    hd('s15', 'dlt', dict(hd='quy', vi=[3.4, 0.2], huong=90), di([3.4, 0.2], [1.8, 0.4], 0.2, 0.7), tt([1.8, 0.4], 90, 0.7, **LEN)); may('s15', (0, [3.0, 1.5, 3.8], [2.7, 1.2, 0.2], 48))
    hd('s17', 'vl', di([-2.4, 0], [1.2, 0], 0, 1.6), tt([1.2, 0], 90, 1.6, **dict(THU, handR=[-0.08, 1.0, 0.3], head=[0.2, 0, 0]))); hu('s17', loe([1.35, 1.5, 0.05], 0.9, 'do', 0.03), PK([[1.6, 1.5, 1.2, 0.05], [4.6, 1.5, 1.22, 0.05]], tu=1.6, co=0.45, mui=[2.4, 1.3, 0.5]))
    may('s17', (0, [2.5, 1.45, 2.5], [0.2, 1.2, 0], 50), (1.8, [2.5, 1.45, 2.2], [1.25, 1.3, 0], 42))
    # E — thi mị
    may('s18', (0, [-2.6, 1.5, 3.3], [-2.0, 1.2, 0], 48), (2.2, [-1.6, 1.5, 3.1], [-1.0, 1.25, 0], 44))
    can('s19', 'vl', -18, 1.3, 32, -0.2, 0, 8); can('s22', 'vl', 22, 1.3, 32, -0.2, 0, 5); can('s24', 'vl', 24, 1.0)
    may('s21', (0, [2.7, 1.5, 1.7], [1.0, 0.55, -0.5], 42), (4.6, [2.5, 1.35, 1.5], [1.0, 0.55, -0.5], 41)); may('s25', (0, [3.5, 1.3, 2.3], [1.1, 0.5, -0.5], 42), (9, [3.0, 1.2, 2.0], [1.1, 0.5, -0.5], 40))
    may('s26', (0, [3.0, 1.4, 4.6], [3.3, 0.95, 0.1], 48), (3.6, [3.4, 1.4, 4.2], [3.7, 1.0, 0.1], 46))
    hd('s27', 'vl', dung([6.8, 1.2], -90)); can('s27', 'vl', 28, 1.5, 32); may('s29', (0, [9.4, 2.3, 5.4], [3.8, 0.7, 0], 50)); hd('s30', 'vl', dung([8.2, 1.0], -90)); can('s30', 'vl', 22, 1.1, 30, -0.06, 0, 5)
    # F
    hd('s31', 'dlt', di([-14.5, 0.5], [-9.6, 0.5], 0, 3.2), tt([-9.6, 0.5], 90, 3.2, **LEN)); hu('s31', vong(lambda t: (-14.5 + 4.9 * min(1, t / 3.2), 0.5), 4), loe([-12, 1.5, -0.6], 1.4, 'trang', 0.5)); may('s31', (0, [-11.6, 1.5, 5.0], [-13.0, 1.15, 0.4], 46), (3.4, [-8.0, 1.5, 4.0], [-9.4, 1.2, 0.4], 42))
    hd('s32', 'dlt', dung(DL_F, 90)); can('s32', 'dlt', -25, 1.1); hu('s32', vong(lambda t: DL_F, 4, 1.0))
    hd('s33', 'vl', tt(VL_F, -90, **TAY), tt(VL_F, -90, 1.4, handR=[-0.1, 1.05, 0.34], handL=[0.1, 1.02, 0.34], fingR='chi', fingL='chi')); hu('s33', *LUC, PK([[0.4, 4.5, 1.25, 0.9], [2.4, 2.2, 1.5, 0.7]], tu=0.4, mui=[-5, 1.4, 0.5]), dict(loai='ngoc-phu-9', vi=[3.9, 1.95, -0.6], tu=2.0, hang=2.4)); may('s33', (0, [3.0, 1.5, 3.4], [4.7, 1.3, 0.3], 42))
    hd('s34', 'dlt', tt(DL_F, 90, **THU), tt(DL_F, 90, 1.2, handL=[0.3, 1.45, 0.42], handR=[-0.2, 0.85, 0.1], fingL='palm', head=[-0.12, 0, 0])); hu('s34', *LUC, CK(vi=[-6.5, 6.2, -6], dai=10, tu=1.8), loe([-4.8, 1.3, 0.6], 1.0, 'do', 0.2)); may('s34', (0, [-3.2, 1.2, 3.4], [-5.1, 1.5, 0.4], 42), (1.8, [-3.0, 1.0, 4.2], [-5.2, 2.6, 0], 56), (4.6, [-2.8, 0.9, 4.6], [-5.2, 3.0, -0.4], 60))
    may('s35', (0, [0.6, 1.7, 12.5], [0, 4.2, -0.5], 62), (3, [0.3, 1.6, 11.8], [0, 4.2, -0.5], 62))
    for m in ('s36', 's37'):
        for h in s[m]['hu']:
            if h['loai'] == 'phi-kiem-la': h['duong'] = [[d[0], d[1] - (1.25 if d[1] < 0 else 0), d[2], d[3]] for d in h['duong']]; h['mui'] = [-5.2, 1.3, 0.5]
    hd('s36', 'dlt', dung(DL_F, 90), tt(DL_F, 90, 0.8, **THU)); may('s36', (0, [-4.4, 1.6, 5.2], [-5.6, 1.15, 0.4], 48))
    s['s37']['hu'] = [h for h in s['s37']['hu'] if h['loai'] != 'va-cham'] + [loe([-7.25, 1.3, 0.5], 0.3, 'vang', 0.5), loe([-7.25, 1.3, 0.5], 1.3, 'vang', 0.4)]; hd('s37', 'dlt', tt(DL_F, 90, **THU)); s['s37']['nv']['dlt']['nhin'] = [[0.5, [-7.5, 1.4, 0.8]]]; may('s37', (0, [-6.6, 1.6, 4.6], [-6.2, 1.2, 0.4], 44))
    may('s38', (0, [0.5, 1.9, 11.5], [0.2, 2.9, 0], 58)); may('s39', (0, [1.6, 1.7, 10.5], [0, 3.6, -0.6], 60))
    for m in ('s38', 's39'): s[m]['hu'] = [h if h['loai'] != 'va-cham' else loe(h['vi'], h['tu'], 'vang', 0.9) for h in s[m]['hu']]
    may('s40', (0, [5.6, 1.5, 7.2], [2.6, 1.7, -0.3], 54)); s['s41']['may'] = [dict(t=0, vi=[1.5, 1.5, 0.75], nhin=[2.6, 1.42, 0.2], fov=32)]; s['s41']['cuu_khung'] = False; s['s03']['may'] = [dict(s['s03']['may'][0], t=0), dict(t=2.7, vi=[1.6, 1.5, 1.5], nhin=[3.3, 1.45, 0.5], fov=34)]; s['s03']['cuu_khung'] = False; can('s42', 'vl', 22, 1.05)
    # G
    may('s43', (0, [5.0, 2.0, 8.6], [1.8, 1.7, -0.4], 56)); may('s44', (0, [-1.4, 1.5, 6.2], [-1.6, 1.3, 0.2], 54), (3.6, [-2.6, 1.5, 5.6], [-3.6, 1.2, 0.4], 48))
    hd('s45', 'dlt', tt(DL_F, 90, **THU), tt(DL_F, 90, 1.2, **LEN)); can('s45', 'dlt', -25, 1.15)
    for m in ('s46', 's47'): s[m]['hu'] = [h if h['loai'] != 'va-cham' else loe(h['vi'], h['tu'], 'tim', 0.55) for h in s[m]['hu']]; hd(m, 'dlt', tt(DL_F, 90, **LEN)); hd(m, 'tm', tt(TM_G, -90, **VUOT))
    s['s46']['hu'].append(dict(loai='hat-linh', tam=[TM_G[0], 1.1, TM_G[1]], r=0.9, cao=1.4, n=90, mau='tim')); may('s46', (0, [-3.6, 1.45, 4.6], [-4.3, 1.1, 0.4], 46)); can('s47', 'dlt', -28, 1.3, 32); can('s48', 'vl', 22, 1.0)
    hd('s49', 'tm', tt(TM_G, -90, spine=[-0.1, 0, 0], head=[-0.1, 0, 0], handR=[-0.3, 0.8, 0.1], handL=[0.3, 0.8, 0.1], fingR='om', fingL='om')); hu('s49', dict(loai='qua-cau', duong=[[1.2, -3.74, 1.47, 0.52], [3.6, -4.5, 1.55, 0.75]], tu=1.2, mau=[0.3, 1, 0.45], r=0.06, roi=1.2)); can('s49', 'tm', 30, 1.15, 32)
    for h in s['s50']['hu']:
        if h['loai'] == 'man-sang': h['r'] = 8.5
    s['s50']['hu'] = [h if h['loai'] != 'va-cham' else loe(h['vi'], h['tu'], 'xanh', 3) for h in s['s50']['hu']]; hd('s50', 'dlt', tt(DL_F, 90, **THU)); may('s50', (0, [1.0, 2.2, 13.5], [-1.5, 2.2, 0], 60), (4, [1.5, 2.6, 15], [-1.5, 2.4, 0], 62))
    hd('s51', 'dlt', tt(DL_F, 90, **THU)); can('s51', 'dlt', -28, 2.5, 26, -0.14); s['s52']['hu'] = [h if h['loai'] != 'va-cham' else loe(h['vi'], h['tu'], 'vang', 1.4) for h in s['s52']['hu']]; may('s52', (0, [-1.8, 1.5, 4.6], [-5.0, 1.1, 0.5], 44))
    hd('s53', 'dlt', tt(DL_F, 90, **THU)); hd('s54', 'vl', tt(VL_XA, -90, **THU), dung(VL_XA, -90, t0=1.2)); can('s54', 'vl', 24, 1.15)
    # H
    hu('s55', CK(vi=[-5.4, 9, -2], dai=8, dich=[-4.6, -0.2], chem=-3)); hd('s55', 'dlt', tt([-5.6, 0.7], 90, **LEN), di([-5.6, 0.7], DL_LUI, 1.0, 2.2), dung(DL_LUI, 90, t0=2.2)); hd('s55', 'tm', tt(TM_G, -90, **VUOT)); may('s55', (0, [-4.6, 1.6, 6.8], [-4.9, 1.7, 0], 50))
    can('s56', 'dlt', -24, 1.0, 30, -0.06, 0, 11); hd('s57', 'vl', dung(VL_XA, -90), tt(VL_XA, -90, 1.4, **dict(THU, fingR='chi'))); can('s57', 'vl', 24, 1.15)
    hu('s58', PK([[0, -9.2, 1.3, -0.5], [0.3, -7.25, 1.3, -0.5], [0.8, -7.6, 1.3, -0.5], [0.9, -14, 2, -0.5]]), loe([-7.2, 1.3, -0.4], 0.3, 'vang', 0.35)); hd('s58', 'dlt', dung(DL_LUI, 90), tt(DL_LUI, 90, 0.35, spine=[0.3, 0, 0], handR=[-0.1, 1.0, 0.2], handL=[0.2, 0.85, 0.15], fingR='om', fingL='relax')); may('s58', (0, [-6.2, 1.5, 2.6], [-7.3, 1.25, -0.5], 42))
    can('s59', 'vl', 30, 1.45, 34, -0.1); may('s60', (0, [-6.6, 1.5, 3.0], [-9.0, 1.25, -1.5], 46)); s['s60']['hu'][0]['mui'] = [-8.3, 1.3, -1.5]
    for h in s['s60']['hu'] + s['s64']['hu'] + s['s66']['hu']:
        if h['loai'] == 'phi-kiem-la': h['duong'] = [[d[0], d[1], d[2], -1.5 if d[1] < -5 else d[3]] for d in h['duong']]
    hd('s61', 'dlt', dung(DL_CHAY, -90), tt(DL_CHAY, -90, 1.2, handL=[0.28, 0.9, 0.32], handR=[-0.2, 0.85, 0.1], fingL='chi', fingR='relax')); hu('s61'); can('s61', 'dlt', 26, 1.1, 30, -0.06, 0, 12)
    can('s62', 'vl', 20, 1.3, 32, -0.2); can('s63', 'vl', 20, 0.95)
    hd('s64', 'dlt', tt(DL_CHAY, -90, **LEN)); may('s64', (0, [-9.3, 1.45, 1.7], [-8.75, 1.25, -1.5], 42)); hu('s64', dict(loai='khien-sang', vi=[-9.9, 1.3, -1.5], huong=90, r=1.0, tu=-2), PK([[0.5, -9.35, 1.3, -1.45], [3.6, -9.2, 1.3, -1.45]], tu=0.5, mui=[-8.3, 1.25, -1.5]), loe([-9.35, 1.3, -1.45], 0.5, 'lam2', 0.3)); s['s64']['nv']['dlt']['bieucam_co'] = dict(surprised=0.9)
    can('s65', 'vl', 24, 1.05); hd('s66', 'dlt', tt(DL_CHAY, -90, **THU), tt(DL_CHAY, -90, 0.4, spine=[0.3, 0, 0], handR=[-0.05, 1.0, 0.2], handL=[0.2, 0.85, 0.15], fingR='om', fingL='relax')); hu('s66', PK([[0, -9.2, 1.3, -1.45], [0.4, -8.4, 1.28, -1.45], [0.6, -6.5, 1.28, -1.5], [3, -2, 1.6, -1.5]], mui=[40, 1.3, -1.5]), loe([-8.45, 1.28, -1.4], 0.4, 'vang', 0.6), dict(loai='hat-linh', tam=[-8.4, 1.3, -1.4], r=0.35, cao=0.4, n=20, mau='do')); may('s66', (0, [-9.3, 1.45, 1.6], [-8.3, 1.25, -1.5], 42))
    may('s67', (0, [6.2, 1.8, 11], [6.9, 2.6, 2.5], 56))
    # I
    hd('s68', 'dlt', tt(DL_CHAY, 60, **DONG)); s['s68']['nv']['dlt']['mau'] = BG; hd('s68', 'vl', tt(BEN_DL, -115, handR=[-0.1, 1.15, 0.5], handL=[0.2, 0.85, 0.08], fingR='palm')); may('s68', (0, [-7.3, 1.5, 1.7], [-7.85, 1.2, -1.2], 46), (4.6, [-7.4, 1.45, 1.3], [-7.9, 1.25, -1.2], 44))
    can('s69', 'tm', 26, 1.15, 32); hu('s70', CK(vi=[6, 8, 0], dai=10, dich=VL_XA, den=0.6), dict(loai='vat-bay', ten='kiem-bac', duong=[[0.5, 5.6, 6, 2.6], [2.4, 7.0, 0.1, 3.5]], co=1.8, xoay=2), loe([7.0, 0.2, 3.5], 2.4, 'trang', 0.4)); may('s70', (0, [5.6, 1.5, 8.5], [6.4, 2.6, 3], 50), (2.4, [5.8, 1.3, 7.6], [6.8, 0.8, 3.4], 42))
    hd('s71', 'vl', dung(BEN_DL, 70), di(BEN_DL, [-4.6, 0.3], 0.8, 3.6)); hd('s71', 'dlt', dict(hd='dung-kiem', duong=[[0, -8.3, 0.1, -1.5], [0.8, -8.3, 0.25, -1.5], [3.6, -5.6, 0.3, -0.6]], lech=-40, p=dict(DONG))); hu('s71', PK([[0, -7.0, 1.35, -0.7], [0.8, -7.0, 1.35, -0.7], [3.6, -4.2, 1.4, 0.5]])); may('s71', (0, [-5.9, 1.5, 3.2], [-7.4, 1.1, -1.0], 48), (3.6, [-3.6, 1.5, 3.8], [-5.0, 1.1, -0.2], 48))
    hd('s72', 'tm', dung([-4.2, 1.2], 75)); may('s72', (0, [-6.0, 1.65, 3.4], [-1.2, 1.1, 1.4], 48)); hd('s72', 'vl', bay([[0, -1.6, 0.4, -0.6], [3.0, 5.5, 0.5, 0.2]]), dict(hd='dung', vi=[300, 300], huong=0, t0=3.0)); hu('s72', loe([5.5, 1.3, 0.2], 3.0, 'lam2', 0.8))
    TP = [7.0, 3.5]; hd('s73', 'tm', tt(TP, 60, handR=[-0.12, 1.0, 0.34], handL=[0.2, 0.85, 0.1], fingR='cam', fingL='om', head=[0.15, 0, 0]), tt(TP, 60, 1.8, handR=[-0.06, 1.16, 0.3], handL=[0.2, 0.85, 0.1], fingR='cam', fingL='om', head=[-0.15, 0, 0])); can('s73', 'tm', -24, 1.35, 34, -0.12)
    # K — toạ thiền bên tượng băng
    V = [-1, 0.5]
    for m in ('s74', 's75', 's76', 's78'):
        for h in s[m]['nv']['vl']['hd']: h['huong'] = 20 if h['hd'] == 'toa-thien' else h.get('huong')
    hd('s74', 'vl', di([-4.5, 0.5], V, 0, 1.6), tt(V, 75, 1.7, **dict(UONG, handR=[-0.03, 1.21, 0.23])), s['s74']['nv']['vl']['hd'][-1]); hd('s74', 'dlt', tt([0.5, -0.6], 10, **DONG)); may('s74', (0, [-0.6, 1.4, 4.0], [-0.6, 1.0, 0], 46))
    can('s75', 'vl', -14, 1.25, 32, -0.16); can('s76', 'vl', -18, 1.1, 30, -0.06, 0, 20); s['s76']['nv']['vl']['bieucam_co'] = dict(angry=0.25)
    hd('s78', 'dlt', tt([0.5, -0.6], 10, **DONG)); may('s78', (0, [-0.9, 1.15, 3.0], [-0.35, 1.0, 0], 44)); hd('s79', 'dlt', tt([0.5, -0.6], 10, **DONG)); can('s79', 'dlt', 14, 1.0, 30, -0.06, 0, 18)
    loc('s79', 'sepia(0.6) hue-rotate(172deg) saturate(1.7) brightness(1.12)'); s['s79']['nv']['dlt']['mau'] = [0.95, 0.97, 1.0]
    import luot_may; luot_may.luot(S)
