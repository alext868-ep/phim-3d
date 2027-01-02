# Sửa của Mac sau khi soát nháp 02/01/2027 (_viet.py gọi sau cùng).
import math
def mac(S):
    s = {x['ma']: x for x in S}
    V, K = [0.3, 0.3], [0.72, 1.1, 0.85]
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def hd(ma, nv, *L): s[ma]['nv'][nv]['hd'] = list(L)
    def dung(vi, h, **k): return dict(hd='dung', vi=vi, huong=h, tay='buong', **k)
    def di(a, b, t0, t1): return dict(hd='di', tu=a, den=b, t0=t0, t1=t1)
    def tt(vi, h, t0=None, **p): d = dict(hd='tu-the', vi=vi, huong=h, p=p); d.update({'t0': t0} if t0 is not None else {}); return d
    def can(ma, nv, goc, xa=1.0, fov=30, lech=-0.05, cao=0, nhin=True):
        s[ma]['may'] = [dict(t=0, vi=dict(nv=nv, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo='dau', lech=[0, lech, 0]), fov=fov)]; s[ma]['cuu_khung'] = False
        if nhin: v = s[ma]['nv'][nv]; h = v['hd'][0]; a = math.radians(h.get('huong', 0) + goc * 0.35); p = h['vi']; v['nhin'] = [[0, [p[0] + math.sin(a) * 4, 1.0 if h['hd'] == 'toa-thien' else 1.4, p[1] + math.cos(a) * 4]]]
    # tay kết ấn khi ngồi thiền (toạ độ cho dáng ngồi), mắt mở
    QUYET = dict(handR=[-0.06, 0.66, 0.28], handL=[0.06, 0.62, 0.26], fingR='chi', fingL='chi'); CHI = dict(handR=[-0.16, 0.8, 0.42], handL=[0.06, 0.55, 0.24], fingR='chi', fingL='chi')
    for x in S:
        so = int(x['ma'][1:3]); x.setdefault('nv', {}); x.setdefault('hu', []); v = x['nv'].get('vl')
        if x['boicanh'] == 'trong-nha':
            x['cuu_khung'] = False; x['hk'] = dict(x.get('hk') or {}); x['hk'].setdefault('loc', 'brightness(1.0)')
            if 'hz' in x['nv'] and so > 40: x['bc'] = dict(x['bc'], hien=True)
        for h in x.get('hu') or []:
            if h['loai'] == 'phi-kiem-la' and x['boicanh'] == 'trong-nha': h['sang'] = 0.22
        if v and v['hd'][0]['hd'] == 'toa-thien':
            v['hd'] = [dict(h, mo_mat=True, p=dict(CHI if (h.get('p') or {}).get('handR', [0, 0, 0])[2] > 0.5 or x['ma'] in ('s23', 's30') else QUYET)) for h in v['hd']]
    def hu(ma, *L, giu=()): s[ma]['hu'] = [h for h in s[ma]['hu'] if h['loai'] in giu or h.get('ten') in giu] + list(L)
    def PK(duong, **k): return dict(dict(loai='phi-kiem-la', duong=duong, co=0.75, sang=0.22), **k)
    KG = lambda **k: dict(dict(loai='kim-giao', nv='vl', r=0.55, toc=0.7), **k)
    def QK(P, tu=-3, **k): return [KG(tu=tu, r=0.45, toc=0.9, doi=[[tu, *P]], **k), KG(tu=tu + 0.2, r=0.45, toc=0.9, pha=3.1, doi=[[tu + 0.2, *P]], **k)]
    # máy trước mặt: Vương Lâm ngồi giữa, kiếm lơ lửng trước-phải; máy trượt nhẹ
    def truoc(ma, x=-0.75, y=1.25, z=2.05, nhin=(0.45, 0.98, 0.5), fov=48, den=3.6, dx=0.25): may(ma, (0, [x, y, z], list(nhin), fov), (den, [x + dx, y, z - 0.08], list(nhin), fov - 1))
    # A, B
    s['s01']['bc'] = dict(r=4.5, dep=True); s['s01']['hu'] = []; KH = [['khoai', 'rightHand', dict(pos=[0, 0.02, 0.05], scale=1.15)]]
    for n, g, h in (('vl', [0, 0.45, 0], 62), ('hz', [0.25, 0.42, 1.3], 118)): s['s01']['nv'][n]['hd'] = [dict(hd='ngoi', ghe=g, huong=h, tay='dui', p=dict(handR=[-0.2, 0.64, 0.28], fingR='cam'))]; s['s01']['nv'][n]['cam'] = [c for c in s['s01']['nv'][n].get('cam', []) if c[0] != 'khoai'] + KH
    may('s01', (0, [3.0, 1.35, 1.9], [0.1, 0.95, 0.65], 40), (8, [2.7, 1.3, 0.4], [0.1, 0.95, 0.65], 40))
    may('s03', (0, [47, 15, -17], [14, 1, 0], 44), (6, [41, 8, -12], [14, 1.5, 0], 44))
    s['s04'].update(boicanh='dinh-nui', gio='hoang-hon', bc=dict(r=4.5), hu=[dict(loai='vet-sang', a=[-40, 22, -30], b=[10, 30, -34], tu=2.2 + i * 1.7, mau=m) for i, m in enumerate(['vang', 'lam2', 'do', 'vang', 'lam2'])]); s['s04']['nv'] = dict(dhs=dict(ma='dang-hoa-nguyen', mau=[0.32, 0.28, 0.34], hd=[dict(hd='toa-thien', vi=[0, 0], huong=20, cao=0.5)])); s['s04']['hk'] = dict(fade_vao=0.25, fade_ra=0.25, loc='brightness(0.95)'); may('s04', (0, [2.3, 0.55, 3.7], [0.15, 1.35, 0], 46), (16, [1.5, 0.5, 4.1], [0.1, 1.45, 0], 46))
    may('s05', (0, [-7.6, 1.75, 0.5], [2, 1.35, 0], 50), (10, [-6.4, 1.75, 0.3], [2, 1.35, 0], 50))
    hd('s06', 'a', tt([-0.9, -0.5], 75, handR=[-0.2, 1.22, 0.5], fingR='chi')); hd('s06', 'b', tt([1.3, 0.5], -105, handR=[-0.2, 1.2, 0.48], fingR='palm')); s['s06']['nv']['ong'] = dict(ma='dang-hoa-nguyen', mau=[0.5, 0.45, 0.5], hd=[dung([5.5, 0], -90, cao=5.2)], an=[[0, True], [3.0, False]]); s['s06']['hu'] = [dict(loai='va-cham', vi=[0.2, 1.35, 0], tu=0.9, co=0.7), dict(loai='loe-diem', vi=[5.5, 6.3, 0], tu=2.8, mau='vang', co=0.9)]
    may('s06', (0, [-2.6, 1.15, 1.25], [0.6, 1.35, 0], 50), (2.4, [-2.7, 1.1, 1.2], [0.6, 1.45, 0], 50), (4.0, [-3.2, 0.95, 0.9], [2.6, 3.5, 0], 54))
    hd('s07', 'x', dung([0, 0], 20, cao=11)); s['s07']['hu'] = [h for h in s['s07']['hu'] if h['loai'] == 'vet-sang'] + [dict(loai='ban-tay-khi', dich='x', troi=14, lon=3.2, tu=1.0, chop=2.2, tan=4.2)]; may('s07', (0, [1.6, 10.9, 5.4], [0, 12.6, 0], 50), (6, [1.2, 10.6, 6.4], [0, 13.0, 0], 52))
    # C
    can('s09', 'hz', -25, 1.15, 30, -0.08); may('s08', (0, [33.5, 1.6, -4.6], [41, 2.6, 0], 56), (3.6, [34.2, 1.6, -4.4], [40, 1.7, 0], 50))
    may('s13', (0, [29.6, 1.35, 1.9], [12, 4.2, -2.5], 56), (1.2, [29.6, 1.35, 1.9], [6, 9, -7], 56), (3.6, [29.4, 1.4, 1.8], [18, 2.6, 0], 54))
    s['s13']['nv']['tcd'] = dict(ma='tu-si-truc-co-dang', hd=[dict(hd='dung-kiem', duong=[[0.6, -14, 20, -14], [2.8, 20.8, 3.6, -0.6], [9, 21, 3, -0.6]], lech=0)])
    can('s14', 'tcd', -22, 1.2, 30, -0.08, nhin=False); may('s15', (0, [33.5, 1.9, -5.6], [26.5, 1.2, 0], 50), (4, [34.2, 1.9, -5.9], [26.8, 1.0, 0], 50))
    may('s16', (0, [25.2, 1.25, -2.6], [27.0, 1.05, 0.2], 50), (3, [25.4, 1.3, -2.3], [27.2, 1.1, 0.3], 48)); can('s18', 'hz', -25, 1.15, 30, -0.08)
    hd('s20', 'vl', di([9.5, -0.45], [3.0, -0.45], 0, 5)); hd('s20', 'hz', di([9.7, 0.45], [3.2, 0.45], 0, 5)); may('s20', (0, [-0.6, 1.35, 0.25], [8, 1.25, 0], 40), (4.6, [-1.4, 1.4, 0.25], [5, 1.2, 0], 42))
    s['s21']['hk'] = dict(loc='brightness(1.15)'); can('s21', 'hz', -25, 1.15, 30, -0.08)
    # E tế luyện
    VK = dict(loai='vat', ten='vo-kiem', vi=[-0.1, 0.62, 0.95], rot=[0.1, 1.2, 0], co=1.0)
    hu('s22', PK([[0, 0.72, 1.05, 1.0]], mau=[[0, 'den']], mui=[-0.9, 1.35, 1.3]), VK); truoc('s22', -0.35, 1.2, 2.2, (0.32, 0.92, 0.5), 40); s['s22']['nv']['vl'].update(cam=[c for c in s['s22']['nv']['vl']['cam'] if c[0] != 'vo-kiem'])
    hu('s23', PK([[0, 0.72, 1.05, 1.0], [0.6, *K], [1.6, *K], [3.6, 1.2, 1.55, 1.3]], mau=[[0, 'den']], run=[[1.0, 1.8]]), dict(loai='loe-diem', vi=K, tu=0.8, mau='vang', co=0.25)); truoc('s23')
    TUONG = [dict(loai='khien-sang', vi=v, huong=h, r=0.45, tu=t, den=t + 0.4) for v, h, t in (([1.5, 1.5, 0.2], -60, 0.6), ([-1.1, 1.4, 0.3], 60, 1.6), ([0.4, 1.95, -0.4], 0, 2.6))]
    hu('s24', *TUONG, PK([[0, 1.0, 1.5, 1.2], [0.6, 1.45, 1.5, 0.25], [1.1, 0.3, 1.6, 0.9], [1.6, -1.0, 1.4, 0.35], [2.1, 0.2, 1.75, 0.5], [2.6, 0.4, 1.9, -0.3], [3.2, 0.7, 1.55, 0.9], [4, *K]], mau=[[0, 'den']])); truoc('s24', -0.5, 1.3, 2.3, (0.3, 1.15, 0.3), 54)
    hu('s25', PK([[0, *K], [1.0, K[0], K[1], 1.35], [3, K[0], K[1], 1.35]], mau=[[0, 'den']], run=[[0, 1.0]], mui=[0.3, 1.0, 0.35]), KG(tu=1.8, doi=[[1.8, K[0], K[1], 1.3]])); truoc('s25', 1.55, 1.35, 2.0, (0.38, 1.0, 0.6), 44, 3, -0.15)
    hu('s26', PK([[0, *K], [1.6, *K], [2.4, 1.0, 1.22, 0.6], [4, 1.0, 1.22, 0.6]], mau=[[0, 'den']]), KG(tu=1.4, doi=[[1.4, 0.3, 1.45, 0.8], [2.6, 1.0, 1.22, 0.6]]), dict(loai='vat', ten='ngoc-phu', vi=[0.3, 1.62, 0.3], co=1.0)); truoc('s26')
    LOAN = [[0, *K], [0.5, -0.5, 1.3, 0.5], [1.0, 1.3, 1.2, 0.5], [1.5, -0.5, 1.1, 0.2], [2.0, 1.1, 1.45, 0.3], [2.5, -0.6, 1.2, 0.7], [3.0, 1.35, 1.4, 0.2], [3.6, 0.6, 1.3, 0.7]]
    hu('s27', PK(LOAN, mau=[[0, 'den']]), KG(tu=0, r=0.8, toc=1.1), KG(tu=0, r=0.7, toc=1.0, pha=2.4)); truoc('s27', -0.3, 1.3, 2.3, (0.3, 1.1, 0.3), 54)
    hu('s28', PK([[0, *K]], mau=[[0, 'den']], run=[[1.2, 3.6]], mui=[0.3, 1.0, 0.35]), KG(tu=0, doi=[[0, *K]]), dict(loai='phun-khi', nv='vl', den_vi=K, tu=0.6, den=2.6, mau=[0.6, 0.9, 1.0], day=0.05)); truoc('s28', -0.9, 1.2, 1.55, (0.45, 1.05, 0.65), 46)
    for m in ('s32', 's34', 's49', 's51', 's52', 's38', 's39', 's42', 's45', 's53', 's56'): can(m, 'vl', {'s32': -18, 's34': 22, 's49': 20, 's51': -22, 's52': 18, 's38': -24, 's39': 22, 's42': -18, 's45': -22, 's53': -28, 's56': 24}[m], {'s53': 1.2, 's56': 1.25}.get(m, 1.05), 30, -0.06)
    for m in ('s33', 's46'): s[m]['may'] = [dict(t=0, vi=dict(nv='vl', bo='nguc', goc=14, xa=0.75, cao=0.05), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0]), fov=30), dict(t=7, vi=dict(nv='vl', bo='nguc', goc=8, xa=0.6, cao=0.05), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0]), fov=30)]
    O = [0.74, 1.1, 0.85]
    hu('s35', PK([[0, 2.2, 1.5, -0.9], [1.6, 2.2, 1.5, -0.9], [2.4, 1.2, 1.5, 0.5], [4, *O]], mau=[[0, 'luc']]), KG(tu=0, doi=[[0, 1.7, 1.5, -0.6], [2.6, *O]]), KG(tu=1.2, r=0.5, pha=3.1, doi=[[1.2, 1.2, 1.5, 0.5], [2.6, *O]])); truoc('s35', -0.9, 1.3, 2.0, (0.9, 1.15, 0.0), 54)
    KIEM = lambda **k: PK([[0, *O]], **dict(dict(mau=[[0, 'luc']], mui=[-1.5, 1.45, 1.3], co=0.7), **k)); BOC = dict(loai='hat-linh', tam=O, r=0.25, cao=0.2, n=40, mau='lam2')
    s['s36']['nv'] = dict(vl=dict(s['s37']['nv']['vl'])); hu('s36', KIEM(), *QK(O)); may('s36', (0, [0.2, 1.35, 2.15], O, 34), (4, [0.45, 1.3, 2.1], O, 34)); s['s36']['hk'] = dict(loc='brightness(1.0) saturate(0.9)')
    hu('s37', KIEM(run=[[0, 5]]), dict(loai='phun-khi', nv='vl', den_vi=O, tu=0.6, den=2.4, mau=[0.6, 0.9, 1.0], day=0.05), *QK(O), BOC); truoc('s37', -0.6)
    hu('s38', KIEM(run=[[0, 4]], sang=0.1), dict(loai='phun-khi', nv='vl', den_vi=[1.3, 1.15, 1.25], tu=2.0, den=3.6, mau=[0.6, 0.9, 1.0], day=0.03))
    hu('s40', KIEM(), dict(loai='phun-khi', tu_vi=[0.3, 0.98, 0.45], den_vi=O, tu=0.2, mau=[0.85, 0.9, 1.0], day=0.02, xoan=1), *QK(O)); truoc('s40', 1.5, 1.3, 2.0, (0.45, 1.05, 0.65), 42, 4, -0.15)
    # cửa phòng nhìn từ sân: dãy hiên
    C = [0.8, 3.15]
    hd('s41', 'hz', dung(C, 180), tt(C, 180, 0.6, handR=[-0.12, 1.3, 0.42], fingR='fist'), dung(C, 180, t0=1.4)); may('s41', (0, [3.3, 1.5, 5.2], [0.6, 1.35, 2.8], 44), (5, [3.0, 1.5, 4.9], [0.7, 1.35, 2.8], 42))
    hd('s43', 'hz', dung(C, 180), dict(hd='toa-thien', vi=[0.8, 3.3], huong=0, t0=2.0)); may('s43', (0, [-1.2, 1.35, 6.2], [0.7, 1.15, 2.9], 42), (4, [-0.9, 1.25, 6.0], [0.7, 1.0, 2.9], 42))
    hd('s57', 'hz', dict(hd='toa-thien', vi=[0.8, 3.3], huong=0), dung(C, 180, t0=1.4)); may('s57', (0, [2.9, 1.2, 5.8], [0.7, 0.95, 2.9], 42), (4, [2.7, 1.35, 5.6], [0.7, 1.2, 2.9], 42))
    hu('s44', KIEM(run=[[0, 5]]), *QK(O), giu=('ho-lo',)); may('s44', (0, [-1.1, 1.1, 2.2], [0.35, 0.75, 0.4], 48), (4.6, [-0.95, 1.05, 2.15], [0.35, 0.78, 0.4], 47))
    # G
    k = s['s47']; k['nv']['ke'].update(mau=[0.75, 0.6, 0.6], hd=[tt([0, -2], 5, handR=[-0.3, 1.02, 0.4], handL=[0.06, 1.0, 0.3], fingR='palm', fingL='fist', head=[-0.1, 0, 0])]); k['hu'] = [dict(loai='quang-do', vi=[0, 3.6, -6], r=2.6, tu=0, noi=[[0.2, 9]]), dict(loai='hao-quang', nv='ke', tu=0.2, mau='vang'), PK([[0, -0.35, 1.45, -1.3]], mau=[[0, 'luc'], [4, 'lam'], [8, 'den']], mui=[1.5, 1.75, -1.3], co=0.9)]; may('s47', (0, [0.5, 1.15, 1.0], [0, 1.45, -2], 50), (14, [0.2, 1.2, 0.5], [0, 1.45, -2], 48))
    truoc('s48', -0.5, 1.05, 1.9, (0.3, 0.85, 0.4), 40, 9, 0.3); truoc('s50', 0.95, 1.1, 1.85, (0.3, 0.88, 0.35), 40, 9, -0.35)
    # H
    SM = lambda t0: dict(loai='phun-khi', nv='vl', den_vi=O, tu=t0, den=t0 + 1.2, mau=[0.6, 0.03, 0.05], mau2=[0.9, 0.15, 0.15], day=0.05, xoan=1)
    hu('s53', SM(1.4), KIEM(sang=0.1), giu=('ho-lo',)); truoc('s53', -0.95, 1.2, 1.6, (0.45, 1.02, 0.6), 44)
    PHU = [dict(loai='loe-diem', vi=[O[0] - 0.35 + 0.1 * i, O[1] + 0.03 * i, O[2] + 0.04 * i], tu=0.8 + i * 0.28, mau='do', co=0.1) for i in range(8)]
    hu('s54', *PHU, KIEM(run=[[2.6, 4]]), giu=('ho-lo',)); s['s54']['nv']['vl']['hd'] = [dict(hd='toa-thien', vi=V, huong=0, mo_mat=True, p=dict(handR=[0.05, 0.85, 0.5], handL=[0.08, 0.6, 0.24], fingR='chi', fingL='chi'))]; truoc('s54', -0.2, 1.3, 2.2, (0.42, 1.08, 0.7), 38, 4.6)
    s['s55']['nv'] = dict(vl=dict(s['s37']['nv']['vl'])); hu('s55', KIEM(run=[[0, 3]]), dict(loai='hat-linh', tam=O, r=0.3, cao=0.3, n=30, mau='do')); may('s55', (0, [-0.15, 1.3, 2.1], O, 32), (3, [0.0, 1.28, 2.1], O, 32))
    hu('s56', SM(0.4), KIEM(sang=0.1), giu=('ho-lo',)); truoc('s56', 1.55, 1.2, 1.8, (0.45, 1.02, 0.6), 42, 5, -0.2)
    # I
    hd('s58', 'vl', dung([0.8, 2.35], 0)); hd('s58', 'hz', dung([0.9, 3.55], 180)); may('s58', (0, [2.7, 1.5, 5.0], [0.75, 1.35, 2.9], 42), (6, [2.5, 1.5, 4.8], [0.75, 1.35, 2.9], 42))
    for h in s['s59']['hu']:
        if h['loai'] == 'phi-kiem-la': h.update(mui=[3.5, 1.9, 5.5], co=0.55)
    may('s59', (0, [-0.1, 1.5, 4.0], [0.85, 1.55, 2.6], 38)); can('s60', 'hz', -22, 1.1, 30, -0.08); can('s61', 'vl', -22, 1.05, 30, -0.06); can('s62', 'hz', 20, 1.1, 30, -0.08)
    hd('s63', 'hz', dung([0.9, 3.4], 180), di([0.9, 3.4], [-2.2, 5.0], 0.8, 2.8), dung([-2.2, 5.0], 60, t0=2.8, tu_huong=-60, xoay=0.5)); may('s63', (0, [-3.9, 1.5, 6.6], [0.2, 1.3, 3.2], 46), (4.5, [-3.9, 1.5, 6.9], [-0.6, 1.3, 3.6], 46))
    VT = dict(loai='vat', ten='vo-kiem', vi=[0.32, 0.66, 0.85], rot=[0.25, 1.35, 0], co=1.0)
    for m in ('s64', 's65'): s[m]['nv']['vl'].update(cam=[c for c in s[m]['nv']['vl']['cam'] if c[0] != 'vo-kiem'], nhin=[[0, [0.32, 0.45, 1.0]]]); hu(m, VT, giu=('hat-linh',))
    for h in s['s65']['hu']:
        if h['loai'] == 'hat-linh': h.update(tam=[0.32, 0.72, 0.85], r=0.4)
    may('s64', (0, [-0.45, 1.25, 2.1], [0.32, 0.88, 0.5], 38), (9, [0.1, 1.2, 1.9], [0.32, 0.86, 0.55], 36)); may('s65', (0, [0.7, 1.2, 1.75], [0.25, 0.85, 0.6], 38), (4, [0.55, 1.18, 1.65], [0.3, 0.83, 0.6], 37)); s['s65']['hk'] = dict(loc='saturate(0.75) brightness(0.95)')
    s['s66']['hu'] = [dict(loai='vat', ten='vo-kiem', vi=[0, 1.45, -1.5], rot=[0.15, 1.35, 0.0], co=2.6)]; may('s66', (0, [0.1, 1.5, 1.2], [0, 1.45, -1.5], 40), (5, [0.0, 1.5, 0.7], [0, 1.45, -1.5], 40))
    # v3 (soát bản nét 02/01/2027): góc tự chèn lọt ra sau tường (đen), ngực không đầu, người bịt mặt che hình
    def C(n, goc, xa=1.15, fov=34, cao=0.03, lech=-0.1): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def W(v, n, fov=42): return dict(vi=v, nhin=n, fov=fov)
    def cat(m, *L): s[m]['may'] = [dict(d, t=t) for t, d in L]; s[m]['cuu_khung'] = False; s[m]['phu_thoai'] = False
    TR, PH, CH = W([0.95, 1.1, 1.85], [0.3, 0.88, 0.35]), W([-0.75, 1.2, 1.75], [0.32, 0.85, 0.3]), C('vl', 12, 1.0, 40, -0.1, -0.28)
    cat('s33', (0, CH), (3.3, C('vl', -26, 1.1)), (6.0, C('vl', 28, 1.2)))
    cat('s46', (0, CH), (3.6, C('vl', 28, 1.15)), (7.2, PH), (10.8, CH), (14.3, C('vl', -22, 1.05)))
    cat('s39', (0, C('vl', 22, 1.05, 30)), (3.9, PH), (7.7, C('vl', -24, 1.1)))
    cat('s50', (0, TR), (4.4, PH), (8.6, CH), (12.4, C('vl', -24, 1.1)), (15.6, TR))
    OVL, OHZ = W([1.3, 1.68, 1.55], [0.78, 1.42, 3.4], 40), W([0.3, 1.68, 4.15], [0.82, 1.42, 2.2], 40)
    cat('s62', (0, C('hz', 20, 1.1, 30)), (3.6, OVL), (7.2, C('vl', -24, 1.1)), (10.8, OHZ))
    cat('s64', (0, W([-0.45, 1.25, 2.1], [0.32, 0.88, 0.5], 38)), (4.2, W([0.75, 1.25, 1.75], [0.28, 0.86, 0.55], 38)), (8.4, W([0.1, 1.2, 1.9], [0.32, 0.86, 0.55], 36)))
    s['s66']['hu'] += [dict(loai='khoi', vi=[x, 0.9, -2.9], cao=1.1, n=16, co=1.3, a=0.2, gio=0.4, mau=[0.34, 0.2, 0.62], tu=-3) for x in (-0.9, -0.3, 0.3, 0.9)] + [dict(loai='hat-linh', tam=[0, 1.45, -1.5], r=0.7, cao=0.6, n=40, mau='tim')]  # vỏ đen nổi trên khói tím
    cat('s05', (0, dict(W([-7.6, 1.75, 0.5], [2, 1.35, 0], 50), den=dict(vi=[-6.9, 1.75, 0.4], nhin=[2, 1.35, 0], fov=50))), (4.2, W([-1.6, 1.6, 2.4], [1.2, 1.2, -0.6], 46)), (7.9, W([8.6, 2.4, 0.9], [0, 1.1, 0], 48)))
    import luot_may; luot_may.luot(S)
