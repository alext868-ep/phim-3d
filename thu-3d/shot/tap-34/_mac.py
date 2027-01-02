# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
# Vòng xe r=5 có 10 thùng ở góc 0,36,72…: người đứng/đi phải ở trong vòng (r<4.3) hoặc qua khe 18°, 54°, 90°, 198°…
import math, copy
def mac(S):
    s = {x['ma']: x for x in S}; so = lambda m: int(''.join(c for c in m[1:3]))
    DOI = [((-4.6, 8.6), (-3.9, 8.1)), ((-5.6, 8.6), (-4.1, 7.5)), ((-7.6, 8.8), (-6.9, 6.7)), ((-2.8, 8.6), (-2.3, 8.7)), ((-3.6, 8.2), (-3.0, 8.1)), ((2.48, 10.58), (3.7, 10.7)), ((1.98, 9.98), (2.8, 10.0)), ((3.48, 11.78), (4.0, 11.1)), ((.98, 9.38), (2.9, 11.3)),
           ((4.2, 10.6), (4.0, 10.35)), ((4.6, 12.4), (2.6, 12.4)), ((3.7, 11.4), (3.5, 11.6)), ((4.0, 11.8), (2.4, 11.35)), ((7.5, 13.6), (8.6, 11.8))]
    SAU = [((2.48, 10.58), (0.5, 11.8)), ((1.98, 9.98), (1.35, 11.7))] # từ s49 mọi người đứng dạt sang bên, chừa chỗ cho VL đối mặt Trương Hổ
    def doi(p, ds):
        for a, b in ds:
            if abs(p[0] - a[0]) < 0.03 and abs(p[1] - a[1]) < 0.03: return list(b)
        return p
    for x in S:
        n = so(x['ma']); ds = (SAU if n >= 49 else []) + DOI
        for v in x.get('nv', {}).values():
            for h in v['hd']:
                for k in ('vi', 'tu', 'den'):
                    if isinstance(h.get(k), list) and len(h[k]) == 2: h[k] = doi(h[k], ds)
        if n >= 48 and 'vl' in x.get('nv', {}):
            for h in x['nv']['vl']['hd']: h['huong'] = 20 if n >= 61 else 70
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def hd(ma, nv, *L): s[ma]['nv'][nv]['hd'] = list(L)
    def dung(vi, h, **k): return dict(hd='dung', vi=vi, huong=h, tay='buong', **k)
    def tt(vi, h, t0=None, **p): d = dict(hd='tu-the', vi=vi, huong=h, p=p); d.update({'t0': t0} if t0 is not None else {}); return d
    def di(a, b, t0, t1): return dict(hd='di', tu=a, den=b, t0=t0, t1=t1)
    def can(ma, nv, goc, xa=1.0, fov=30, nhin=None, cao=0, lech=-0.05, moc=-1):
        """máy trước mặt người nói + cho người đó nhìn lệch nhẹ về phía máy (không quay hẳn sang bên che mặt)"""
        s[ma]['may'] = [dict(t=0, vi=dict(nv=nv, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo='dau', lech=[0, lech, 0]), fov=fov)]; s[ma]['cuu_khung'] = False
        v = s[ma]['nv'][nv]; h = [q for q in v['hd'] if q.get('vi') or q.get('den')][moc]; p = h.get('vi') or h['den']; a = math.radians(h.get('huong', 0) + goc * 0.35)
        v['nhin'] = [[0, nhin or [p[0] + math.sin(a) * 4, 1.45, p[1] + math.cos(a) * 4]]]
    LT, LT2, VT, LL, DS, VL = [-1.88, 8.32], [-2.3, 8.7], [-1.0, 7.27], [1.0, 7.27], [1.88, 8.32], [1.88, 9.68]
    hd('s03', 'lt', tt(LT, 70, handL=[0.1, 1.05, 0.3], handR=[-0.1, 1.05, 0.3], fingL='palm', fingR='palm')); can('s03', 'lt', -25, 1.15)
    can('s07', 'vts', 25, 1.3, 32, moc=0)
    may('s09', (0, [3.3, 2.3, 15.6], [-0.2, 1.0, 8.8], 50))
    s['s10']['hu'] = [h for h in s['s10']['hu'] if h.get('ten') != 'hon-da'] + [dict(loai='vat-bay', ten='dau-toc', duong=[[0.4, -9, 5.5, 13], [1.6, -0.3, 0.14, 10.6], [2.3, 0.3, 0.13, 10.1]], co=1.1, xoay=4, cung=1.2)]
    may('s10', (0, [-1.9, 0.8, 12.2], [0.3, 0.75, 9.0], 52))
    for h in s['s11']['hu']:
        if h.get('ten') == 'hon-da': h.update(ten='dau-toc', vi=[0.3, 0.13, 10.1])
    may('s13', (0, [1.9, 2.0, 15.6], [-0.2, 1.0, 9.6], 50))
    hd('s14', 'lln', tt(LL, 180, handR=[-0.25, 1.0, 0.3], fingR='fist')); can('s14', 'lln', -20, 1.1)
    may('s15', (0, [3.4, 1.25, 19.2], [0.9, 0.7, 13.5], 52))
    TH = [-3.9, 8.1]; can('s16', 'th', -24, 1.3, 32); can('s18', 'th', 20, 1.05); can('s24', 'th', -20, 1.1); can('s17', 'lt', 20, 1.0, 28); can('s19', 'lt', -20, 1.0, 28)
    hd('s20', 'vts', dung([-2.7, 10.2], 120)); may('s20', (0, [0.9, 1.6, 5.2], [-0.5, 1.45, 8.0], 44))
    hd('s20', 'lt', dung(LT, 175)); s['s20']['nv']['lt']['nhin'] = [[0, [-0.6, 1.4, 5]], [0.8, 'nv:lln']]
    hd('s21', 'lt', di(LT, LT2, 0, 1.0), tt(LT2, -95, 1.0, handR=[-0.25, 0.95, 0.25], fingR='fist')); can('s21', 'lt', -28, 1.3, 32)
    hd('s22', 'lln', di(LL, [3.0, 8.0], 0, 1.3), di([3.0, 8.0], [3.1, 10.5], 1.3, 2.5)); may('s22', (0, [-0.9, 1.6, 10.9], [2.3, 1.25, 9.6], 44))
    hd('s23', 'lln', dung([3.9, 10.8], -130)); hd('s23', 'vts', di(VT, [2.6, 10.9], 0, 0.9), tt([2.9, 10.3], 62, 0.9, handR=[-0.3, 1.0, 0.35], fingR='palm')); can('s23', 'vts', -28, 1.3, 32); may('s23', (0, [3.5, 1.5, 8.6], [3.3, 1.4, 10.5], 46))
    hd('s23', 'vts', di([2.5, 11.4], [2.9, 10.3], 0, 0.9), tt([2.9, 10.3], 62, 0.9, handR=[-0.3, 1.0, 0.35], fingR='palm'))
    may('s25', (0, [-1.3, 1.7, 5.9], [-4.6, 0.75, 8.1], 56))
    may('s26', (0, [4.3, 1.9, 18.4], [-0.3, 0.9, 9.4], 50)); may('s28', (0, [0.9, 1.6, 9.9], [-2.3, 1.0, 12.0], 54)); may('s27', (0, [0.9, 1.5, 10.2], [-2.76, 1.25, 11.3], 48))
    for h in s['s27']['hu']:
        if h['loai'] == 'hoa-cau': h['co'] = 1.3
    hd('s29', 'ds', dung(DS, -75)); can('s29', 'ds', -24, 1.0)
    hd('s30', 'lt', dung(LT2, 20)); can('s30', 'lt', 18, 1.1)
    can('s31', 'lln', -20, 1.0, 28)
    can('s32', 'th', -20, 1.1); s['s32']['nv']['th']['hd'] = [dung([-4.1, 7.5], 70)]
    may('s33', (0, [2.5, 1.9, 13.3], [-1.0, 1.15, 8.6], 52))
    may('s34', (0, [0.5, 1.5, 12.6], [0, 2.3, 7], 46))
    for x in S:
        for h in x.get('hu') or []:
            if h['loai'] == 'hoa-cau':
                if h.get('quanh'): h['quanh'][1] = 1.35; h['quanh'][2] = 1.5; h['co'] = 0.8
                elif not h.get('nem'): h['co'] = 1.5
    hd('s35', 'vl', tt(VL, -110, handR=[-0.22, 0.95, 0.28], fingR='fist')); can('s35', 'vl', -25, 1.0)
    for ma in ('s36', 's37'):
        s[ma]['bc']['cayTo'] = [8.6, 15.2]; s[ma]['nv']['hz']['hd'] = [dict(hd='ngoi', ghe=[7.0, 3.2, 14.58], huong=-140, tay='dui')]
        for h in s[ma]['hu']:
            if h['loai'] == 'than-thuc': h['vi'] = [7.0, 3.2, 14.6]
    may('s36', (0, [3.4, 2.0, 9.9], [7.3, 4.0, 14.6], 42)); s['s36']['hk'] = dict(loc='brightness(1.6)')
    hd('s38', 'vts', dung([2.8, 10.0], -110)); hd('s38', 'vl', dung([1.5, 11.2], -110)); can('s38', 'vts', 25, 1.05)
    hop = [-3.0, 0.06, 8.55]
    hd('s39', 'lt', tt(LT2, -100, handR=[-0.1, 1.05, 0.33], handL=[0.1, 1.05, 0.33], fingL='palm', fingR='palm'), tt(LT2, -100, 1.5, spine=[0.75, 0, 0], handR=[-0.12, 0.42, 0.5], handL=[0.12, 0.42, 0.5], fingL='palm', fingR='palm'))
    s['s39']['hu'] = [h for h in s['s39']['hu'] if h.get('ten') != 'hop-ngoc'] + [dict(loai='vat-bay', ten='hop-ngoc', duong=[[0, -2.66, 1.08, 8.64], [1.5, -2.66, 1.08, 8.64], [2.2, -2.95, 0.45, 8.56], [2.7, *hop], [9, *hop]], co=1.3, xoay=0, cung=0)]
    may('s39', (0, [-4.3, 1.0, 10.4], [-2.6, 0.85, 8.6], 44)); may('s40', (0, [-0.6, 1.5, 12.7], [0, 1.15, 8.9], 48))
    for h in s['s40']['hu']:
        if h.get('ten') == 'hop-ngoc': h['co'] = 1.7; h['duong'][0] = [0.4, *hop]; h['duong'][1] = [0.9, -1.4, 1.9, 9.9]; h['duong'][2] = [1.8, 0.6, 1.7, 10.1]
    hd('s41', 'lt', dung(LT2, -60), dung(LT2, 78, t0=0.2, tu_huong=-60, xoay=0.3)); can('s41', 'lt', -20, 1.0)
    may('s42', (0, [-0.3, 1.65, 10.9], [2.6, 1.25, 9.4], 50))
    s['s43']['nv']['th']['hd'] = [dung([-4.1, 7.5], 60), dict(hd='dung-kiem', t0=0.5, duong=[[0.5, -4.1, 0, 7.5], [1.6, -1.2, 1.3, 9.9], [3.0, 0.7, 0.5, 9.9]], lech=0, p=dict(handR=[-0.2, 1.2, 0.5], fingR='om'))]
    may('s43', (0, [1.0, 1.35, 12.6], [-3.4, 1.4, 8.0], 44), (0.6, [1.0, 1.35, 12.6], [-3.4, 1.4, 8.0], 44), (2.8, [1.0, 1.35, 12.6], [0.2, 1.3, 9.8], 44))
    may('s44', (0, [-1.6, 2.0, 12.4], [2.1, 0.95, 9.6], 48))
    # hộp gấm mở nắp: củ sâm rễ dày, bùa vàng
    hd('s45', 'vl', tt(VL, -110, handR=[-0.15, 0.98, 0.34], handL=[0.15, 0.98, 0.34], fingR='palm', fingL='palm', head=[0.45, 0, 0])); s['s45']['nv']['vl']['cam'] = s['s45']['nv']['vl']['cam'][:1]
    s['s45']['hu'] = s['s45']['hu'] + [dict(loai='vat', ten='hop-sam', vi=[1.5, 1.06, 9.54], rot=[0, math.radians(250), 0], co=1.15)]
    may('s45', (0, [1.02, 1.56, 9.36], [1.5, 1.06, 9.54], 38))
    may('s46', (0, [0.3, 1.55, 12.9], [-0.9, 1.2, 8.6], 50))
    hd('s46', 'th', tt([0.95, 9.5], 78, handR=[-0.2, 1.2, 0.5], fingR='om'), dict(hd='bi-day', t0=0.6, vi=[0.95, 9.5], huong=78, den=[-4.0, 7.4], bay=1.2, cao=1.6))
    may('s47', (0, [3.0, 1.75, 12.9], [-2.0, 0.85, 8.3], 50))
    s['s48']['nv']['vl']['cam'] = s['s48']['nv']['vl']['cam'][:1]; hd('s48', 'vl', dung(VL, 70)); can('s48', 'vl', -24, 1.0, 28, [7.0, 3.4, 14.6])
    hd('s49', 'hz', di([8.8, 11.9], [4.0, 10.35], 0.2, 3.8)); may('s49', (0, [0.5, 1.65, 8.3], [4.6, 1.3, 11.1], 48))
    hz = [4.0, 10.35]
    for x in S:
        v = x.get('nv', {}).get('hz')
        if v and 50 <= so(x['ma']) <= 55 and x['ma'] != 's51b':
            for h in v['hd']: h['huong'] = -108
    may('s50', (0, [0.9, 1.9, 8.0], [5.0, 0.9, 11.9], 56)); can('s51', 'hz', -25, 1.1); can('s53', 'hz', 20, 1.0, 28)
    hd('s52', 'vl', tt(VL, 70, handR=[-0.16, 1.08, 0.38], fingR='cam')); can('s52', 'vl', 26, 1.25, 32, lech=-0.14)
    s['s52']['nv']['vl']['cam'] = s['s52']['nv']['vl']['cam'][:1]; s['s52']['hu'] = s['s52']['hu'] + [dict(loai='vat', ten='bua-vang', vi=[2.37, 1.4, 9.97], rot=[math.pi / 2, 0, -math.radians(96)], co=1.25)]
    can('s54', 'vl', -24, 1.0, 28); s['s54']['nv']['vl']['nhin'] = [[0, [4, 1.5, 10.6]], [1.6, [5, 5.5, 11.6]]]
    tay = [2.3, 1.06, 9.75]
    hd('s55', 'vl', tt(VL, 70, handR=[-0.12, 1.0, 0.35], fingR='cam'), tt(VL, 70, 0.8, handR=[-0.25, 1.15, 0.55], fingR='palm')); may('s55', (0, [2.3, 1.55, 12.9], [3.0, 1.2, 10.0], 46))
    for h in s['s55']['hu']:
        if h.get('ten') == 'khoai': h.update(ten='nhan-sam', co=1.3, duong=[[0.9, *tay], [1.8, 3.65, 1.1, 10.2]], den=1.85)
    hd('s56', 'hz', tt(hz, -108, handR=[-0.15, 1.02, 0.32], fingR='cam'), dung(hz, 60, t0=2.2, tu_huong=-108, xoay=0.6)); can('s56', 'hz', -20, 1.05, 30, lech=-0.12, moc=0)
    s['s56']['nv']['hz']['cam'] = [['nhan-sam', 'rightHand', dict(pos=[0, 0.02, 0.05], scale=1.2)]]
    # Bạch Triển giáng xuống
    BT = [2.6, 12.4]
    for x in S:
        if 57 <= so(x['ma']) <= 60: x['hk']['loc'] = 'brightness(0.95) saturate(0.85)'
        if so(x['ma']) == 64: x['hk']['loc'] = 'brightness(1.3) saturate(0.9)'
    s['s57']['hu'] = s['s57']['hu'][:1] + [dict(loai='may-den', vi=[3, 11, 24], r=11, tu=0, lau=2.6)]; s['s57']['nv'].pop('s3', None); s['s57']['nv'].pop('s4', None)
    may('s57', (0, [-1.8, 1.2, 4.9], [1.4, 3.6, 13], 60))
    s['s58']['hu'] = [dict(loai='may-den', vi=[4.5, 9.5, 21], r=9, tu=-5, lau=1)]
    s['s58']['nv']['bt']['hd'][0].update(duong=[[0, 4.6, 7.2, 17], [2.8, 2.6, 0.05, 12.4], [4, 2.6, 0, 12.4]]); s['s58']['nv']['bt']['hd'][0]['lech'] = 0; s['s58']['nv']['bt']['hd'].append(dung([2.6, 12.4], -165, t0=2.9)); may('s58', (0, [0.9, 1.1, 8.2], [3.9, 5.2, 15], 46), (2.8, [0.9, 1.1, 8.2], [2.6, 1.35, 12.4], 42), (4, [0.9, 1.1, 8.2], [2.6, 1.35, 12.4], 42))
    no = [[-3.1, 10.8], [-1.2, 12.4], [0.6, 12.7]]; x = s['s59']; x['nv'] = {k: v for k, v in x['nv'].items() if k in ('vl', 'bt')}
    for i, p in enumerate(no): x['nv'][f's{i}'] = dict(ma='tieu-su', hd=[dung(p, 170)], an=[[0, False], [0.42 + i * 0.7, True]], bieucam_co=dict(surprised=1))
    diem = [[0.4 + i * 0.7, p[0], 1.1, p[1]] for i, p in enumerate(no)]
    for h in x['hu']:
        if h['loai'] == 'suong-mau': h.update(diem=diem, chau=[2.0, 2.0, 11.7])
    may('s59', (0, [0.6, 1.65, 7.3], [-0.4, 1.35, 12.3], 58))
    for h in s['s60']['hu']:
        if h['loai'] == 'suong-mau': h.update(diem=[[-5, *d[1:]] for d in diem], chau=[2.38, 1.6, 11.75])
    hd('s60', 'bt', dung(BT, -160), tt(BT, -160, 1.6, head=[-0.2, 0, 0]), tt(BT, -160, 2.6, handR=[-0.12, 1.25, 0.25], fingR='relax')); can('s60', 'bt', -22, 1.25, 32)
    for ma in ('s61', 's62', 's63', 's64'): hd(ma, 'bt', dung(BT, -165))
    HZ2, HZ3 = [3.3, 10.9], [2.45, 11.3]
    hd('s61', 'hz', dung(HZ2, -50)); can('s61', 'bt', 22, 1.05); a = s['s61']['may'][0]; s['s61']['may'] = [a, dict(a, t=4.0), dict(t=4.01, vi=dict(nv='hz', bo='dau', goc=-20, xa=1.05, cao=0), nhin=dict(nv='hz', bo='dau', lech=[0, -0.05, 0]), fov=30)]; s['s61']['nv']['hz']['nhin'] = [[0, [1.5, 1.4, 13]]]
    can('s62', 'vl', -24, 1.05)
    hd('s63', 'hz', dung(HZ2, -50), di(HZ2, HZ3, 2.4, 3.0), tt(HZ3, 15, 3.0, tay='om-quyen', spine=[0.25, 0, 0])); may('s63', (0, [0.7, 1.55, 11.0], [2.6, 1.3, 12.0], 46))
    hd('s64', 'hz', tt(HZ3, 15, tay='om-quyen', spine=[0.25, 0, 0]), tt(HZ3, 15, 3.0, spine=[0.3, 0, 0], head=[0.05, 0, 0.1], handL=[0.12, 1.02, 0.2], handR=[-0.1, 0.9, 0.2], fingL='fist', fingR='fist')); hd('s64', 'bt', dung([3.1, 12.7], -165)); can('s64', 'hz', -30, 1.1, 30, moc=0)
    for h in s['s64']['hu']:
        if h['loai'] == 'loe-diem': h['vi'] = [2.5, 1.45, 11.45]
    s['s06']['hk']['loc'] = 'sepia(0.4) saturate(1.7) hue-rotate(-12deg) brightness(1.05)'
    # 02/01/2027: góc phủ tự chèn bị áo người/ xe hàng che kín khung → tự cắt tay; cầu lửa bay quanh người khác không tạt qua mặt Vương Lâm
    def dau(nv, goc, xa, lech=-0.05): return dict(nv=nv, bo='dau', goc=goc, xa=xa, cao=0), dict(nv=nv, bo='dau', lech=[0, lech, 0])
    a, b = dau('lln', -20, 1.0); c, d = dau('lln', 32, 1.7, -0.2); s['s31']['phu_thoai'] = False
    s['s31']['may'] = [dict(t=0, vi=a, nhin=b, fov=28), dict(t=3.4, vi=c, nhin=d, fov=36)]
    a, b = dau('s0', 26, 1.5, -0.1); s['s33']['phu_thoai'] = False
    s['s33']['may'] = s['s33']['may'][:1] + [dict(t=3.6, vi=a, nhin=b, fov=36)]
    s['s52']['hu'] = [h for h in s['s52']['hu'] if h['loai'] != 'hoa-cau']
