# Sửa của Mac sau khi soát nháp 02/01/2027 (_viet.py gọi sau cùng).
import math
Q = math.sqrt(0.5)
def mac(S):
    s = {x['ma']: x for x in S}
    A, B, MID, A2 = [-1.2, 8.0], [1.6, 10.8], [0.2, 9.4], [-2.1, 7.1]; B2, B3 = [2.1, 11.3], [2.5, 11.7]; HAB, HBA = 45, -135
    def doc(p, d, ng=0): return [p[0] + Q * d - Q * ng, p[1] + Q * d + Q * ng]          # d: dọc trục VL→BT, ng: ngang về phía máy
    def P3(p, y): return [round(p[0], 3), y, round(p[1], 3)]
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def ngang(ma, tam, xa, cao, y, fov, lech=0, t1=None, xa1=None, lech1=None):
        """máy vuông góc trục, trượt/đẩy nhẹ nếu có t1"""
        def k(x, l): p = doc(tam, l, x); return P3(p, cao)
        L = [(0, k(xa, lech), P3(tam, y), fov)]
        if t1: L.append((t1, k(xa1 or xa, lech if lech1 is None else lech1), P3(tam, y), fov))
        may(ma, *L)
    def hd(ma, nv, *L): s[ma]['nv'][nv]['hd'] = list(L)
    def dung(vi, h, **k): return dict(hd='dung', vi=vi, huong=h, tay='buong', **k)
    def tt(vi, h, t0=None, **p): d = dict(hd='tu-the', vi=vi, huong=h, p=p); d.update({'t0': t0} if t0 is not None else {}); return d
    def can(ma, nv, goc, xa=1.0, fov=30, lech=-0.05, cao=0, nhin=True):
        s[ma]['may'] = [dict(t=0, vi=dict(nv=nv, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo='dau', lech=[0, lech, 0]), fov=fov)]; s[ma]['cuu_khung'] = False
        if nhin: v = s[ma]['nv'][nv]; h = v['hd'][0]; a = math.radians(h.get('huong', 0) + goc * 0.35); p = h['vi']; v['nhin'] = [[0, [p[0] + math.sin(a) * 4, 1.4, p[1] + math.cos(a) * 4]]]
    SANG = dict(loc='brightness(1.0) saturate(0.95)'); CHI = dict(handR=[-0.2, 1.22, 0.5], fingR='chi'); QUYET = dict(handR=[-0.07, 1.08, 0.36], handL=[0.07, 1.04, 0.34], fingR='chi', fingL='chi'); ROI = dict(handR=[-0.24, 1.08, 0.42], fingR='cam')
    TRAI = lambda x: x['boicanh'] == 'quan-dao'
    LUA = dict(loai='vat', ten='lo-suoi', vi=[-1.1, 0, 10.7], co=0.6)
    for x in S:
        hk = x.get('hk')
        if TRAI(x) and x['ma'] != 's02': x['hk'] = dict(hk or {}, **SANG)
        x['hu'] = [dict(h) for h in x.get('hu') or [] if h.get('ten') != 'lo-suoi'] + ([LUA] if TRAI(x) and x['ma'] != 's02' else [])
    # --- vỏ kiếm + kiếm tra vỏ: miệng vỏ ở phía VL, trục vỏ dọc VL→BT
    VK = P3(doc(MID, 1.35), 1.6); XOAY = [0, math.radians(HAB), 0]
    def trong(f): # gốc kiếm khi chìm f phần vào vỏ
        d = 0.31 * 1.2 + 0.62 * 1.15 * (1 - f); return [round(VK[0] - Q * d, 3), VK[1], round(VK[2] - Q * d, 3)]
    MUI = [VK[0] + Q * 3, VK[1], VK[2] + Q * 3]
    def vo(**k): return dict(dict(loai='vat', ten='vo-kiem', vi=VK, rot=XOAY, co=1.2), **k)
    def PK(duong, **k): return dict(dict(loai='phi-kiem-la', duong=duong), **k)
    def dat(ma, *L, giu=()): s[ma]['hu'] = [h for h in s[ma]['hu'] if h['loai'] in giu or h.get('ten') == 'lo-suoi'] + list(L)
    DUNG_A, DUNG_B = P3(A, 1.35), P3(doc(B, -0.35), 1.5)
    GIU = P3(doc(MID, 0.15), 1.5)
    # A
    hd('s01', 'hz', tt([0.9, 10.0], -120, spine=[0.55, 0, 0], head=[0.3, 0, 0], handL=[0.14, 1.12, 0.2], handR=[-0.14, 1.12, 0.2], fingL='palm', fingR='palm')); may('s01', (0, [-0.9, 1.45, 9.5], [1.35, 1.2, 10.55], 40), (6, [-0.7, 1.45, 9.6], [1.35, 1.2, 10.55], 38)); s['s01']['hk']['loc'] = 'sepia(0.3) brightness(0.95)'
    # B
    can('s03', 'vl', -22, 0.95, 28)
    hd('s04', 'vl', dung(A, HAB), tt(A, HAB, 0.2, handR=[-0.2, 1.25, 0.55], fingR='palm')); may('s04', (0, P3(doc(A, -1.3, 1.5), 0.85), P3(doc(MID, 0.2), 1.35), 50), (3.6, P3(doc(A, -0.9, 1.7), 0.9), P3(doc(MID, 0.4), 1.35), 48))
    dat('s05', PK([[0, *DUNG_B], [1.5, *P3(doc(B, -0.28), 1.36)], [2.1, *P3(doc(B, -1.5), 1.45)], [4, *P3(doc(B, -4), 1.5)]], tu=1.5, co=0.8), dict(loai='phun-khi', nv='bt', den_vi=P3(doc(B, -1.8), 1.42), tu=1.25, den=2.4, mau=[0.25, 1, 0.4], mau2=[0.8, 1, 0.8], day=0.05)); can('s05', 'bt', 32, 1.3, 32)
    TAY_KHI = lambda **k: dict(dict(loai='ban-tay-khi', nv='vl', dich_vi=GIU, lon=0.75), **k); CHUP = dict(handR=[-0.2, 1.25, 0.55], fingR='palm')
    hd('s06', 'vl', tt(A, HAB, **CHUP)); dat('s06', TAY_KHI(tu=-3), PK([[0, *DUNG_B], [0.55, *P3(doc(MID, 0.62), 1.62)], [0.8, *P3(doc(MID, 0.5), 1.52)], [3, *P3(doc(MID, 0.46), 1.5)]], run=[[0.6, 3]]), dict(loai='loe-diem', vi=P3(doc(MID, 0.25), 1.52), tu=0.5, mau='trang', co=0.5)); ngang('s06', doc(MID, 0.1), 2.5, 1.15, 1.35, 46, -0.5, 3, 2.3, 0)
    hd('s07', 'vl', tt(A, HAB, handR=[-0.24, 1.25, 0.5], handL=[0.24, 1.2, 0.48], fingR='palm', fingL='fist')); HB, HS = [1.0, 10.1], [-2.3, 7.7]
    hd('s07', 'hz', dung(HB, 60), dict(hd='bi-day', t0=1.2, vi=HB, huong=HBA, den=HS, bay=1.5, cao=0.35)); dat('s07', TAY_KHI(tu=-3, chop=0.5), dict(loai='ban-tay-khi', nv='vl', dich='hz', tu=0.5, chop=1.0, tan=2.9), PK([[0, *GIU]], mui=P3(A, 1.5), run=[[0.6, 5]])); ngang('s07', MID, 3.9, 1.5, 1.2, 54, 0.3, 4, 3.6, -0.3)
    dat('s08', TAY_KHI(tu=-3, chop=-2, lon=0.8, chap=0.2), PK([[0, *GIU]], mui=P3(A, 1.5), run=[[0, 9]])); ngang('s08', doc(MID, -0.05), 1.55, 1.62, 1.5, 40, 0.5); s['s08']['nv'] = {}
    hd('s09', 'bt', dung(B, HBA), tt(B, HBA, 0.6, handR=[-0.24, 1.15, 0.45], fingR='palm'), tt(B, HBA, 1.8, **QUYET)); dat('s09', dict(loai='vat-bay', ten='vo-kiem', duong=[[0.7, *P3(doc(B, -0.35, 0.2), 1.15)], [1.5, *P3(doc(B, -0.9, -0.55), 1.62)], [4, *P3(doc(B, -0.9, -0.55), 1.66)]], co=1.0, xoay=0.25, cung=0.1), *[dict(loai='loe-diem', vi=P3(doc(B, -0.5 - 0.1 * i, 0.1), 1.2 + 0.1 * i), tu=1.9 + 0.5 * i, mau='do', co=0.22) for i in range(3)]); can('s09', 'bt', 30, 1.7, 36, -0.14)
    hd('s10', 'vl', tt(A, HAB, **CHUP)); hd('s10', 'hz', dict(hd='ngoi-bet', vi=HS, huong=60)); dat('s10', vo(), TAY_KHI(tu=-3, chop=-2, tan=0.85), PK([[0, *GIU], [0.8, *GIU], [0.8, *P3(doc(MID, 0.45), 2.0)], [1.3, *P3(doc(MID, 0.3), 1.85)], [1.9, *trong(0)], [2.3, *trong(0.2)]], run=[[0, 0.8]])); s['s10']['hu'][-1]['mui'] = MUI; ngang('s10', doc(MID, 0.35), 2.7, 1.3, 1.4, 48, -0.6, 3.6, 2.5, 0.2); s['s10']['hk']['va'] = [[0.8, 0.2]]
    can('s11', 'vl', 20, 0.95, 28)
    # C
    hd('s12', 'vl', tt(A, HAB, 0.2, **ROI)); dat('s12', dict(loai='tien-xa', nv='vl', duong=[[0, *P3(doc(A, 1.0, 0.1), 1.75)], [3.6, *P3(doc(A, 1.15, 0.1), 1.85)]], tu=0.5, ghep=[0.6, 2.6], n=16)); may('s12', (0, P3(doc(A, 1.3, 2.1), 1.1), P3(doc(A, 0.5), 1.38), 42), (3.6, P3(doc(A, 1.5, 1.8), 1.1), P3(doc(A, 0.55), 1.4), 42))
    hd('s13', 'vl', tt(A, HAB, **ROI)); X = lambda d, y, n=0: P3(doc(A, d, n), y); dat('s13', vo(), PK([[0, *trong(0.2)]], mui=MUI), dict(loai='tien-xa', nv='vl', duong=[[0, *X(0.9, 1.7)], [0.3, *X(0.9, 1.7)], [1.3, *X(2.5, 1.5, 0.3)], [2.6, *X(2.7, 1.5, 0.3)]])); ngang('s13', doc(MID, -0.1), 2.5, 0.8, 1.25, 52, -1.0, 2.6, 2.4, 0.3)
    can('s14', 'vl', 15, 1.3, 30, -0.26, -0.1)
    dat('s15', vo(), PK([[0, *trong(0)], [0.5, *trong(0.2)]], mui=MUI, mau=[[0, 'luc'], [2.4, 'lam']], run=[[0.5, 2.5]]), dict(loai='loe-diem', vi=trong(1.0), tu=2.3, mau='lam', co=0.4)); VT = [VK[0] - Q * 0.35, VK[1], VK[2] - Q * 0.35]; may('s15', (0, [VT[0] - Q * 1.5 - 0.3, 1.72, VT[2] + Q * 1.5 - 0.3], VT, 40), (4, [VT[0] - Q * 1.3 - 0.25, 1.7, VT[2] + Q * 1.3 - 0.25], VT, 38)); s['s15']['nv'] = {}
    GAP = X(2.1, 1.5, 0.15); hd('s16', 'vl', tt(A, HAB, **ROI)); dat('s16', vo(), PK([[0, *trong(0.2)], [0.25, *trong(-0.3)], [0.6, *X(2.2, 1.6, 0.1)], [1.1, *X(1.6, 2.1, 0.1)], [3, *X(1.9, 2.2, 0.1)]], mau=[[0, 'lam']]), dict(loai='tien-xa', nv='vl', duong=[[0, *GAP], [0.6, *GAP], [0.9, *X(1.8, 1.15, 0.3)], [3, *X(2.0, 1.25, 0.3)]]), dict(loai='loe-diem', vi=GAP, tu=0.45, mau='lam', co=0.6)); ngang('s16', doc(MID, -0.1), 2.5, 1.25, 1.4, 50, 0.6); s['s16']['hk']['va'] = [[0.6, 0.2]]
    HANG = dict(loc='sepia(0.35) brightness(0.9)', fade_vao=0.25, fade_ra=0.25); DO = dict(loai='quang-do', vi=[-1.3, 1.5, -0.9], r=0.3, tu=0)
    s['s17']['hk'] = HANG; s['s17']['hu'] = [DO] + [dict(loai='vat', ten='gay', vi=[0.45 + i * 0.13, 0.05, 0.75 - i * 0.1], rot=[0, 0.5 + i * 0.25, 1.57], co=0.35) for i in range(6)]; s['s17']['nv']['vl']['hd'][0].update(huong=40, mo_mat=True, p=dict(handR=[-0.18, 0.62, 0.32], fingR='palm', head=[0.3, 0, 0])); may('s17', (0, [1.9, 1.25, 2.4], [0.1, 0.62, 0.35], 38))
    hd('s18', 'vl', tt(A, HAB, **ROI)); dat('s18', PK([[0, *X(1.9, 2.1, 0)], [0.6, *X(1.9, 2.1, 0)], [1.0, *X(1.6, 1.3, 0)], [3, *X(1.7, 1.9, -0.2)]], mau=[[0, 'lam']]), dict(loai='tien-xa', nv='vl', n=24, duong=[[0, *X(1.6, 1.3, 0.2)], [0.8, *X(2.1, 1.0, 1.0)], [1.8, *X(2.9, 1.45, 0.7)], [3, *X(3.25, 1.5, 0.15)]])); ngang('s18', doc(MID, 0.1), 2.8, 1.1, 1.25, 54, 0.8, 3, 2.5, 0.2)
    hd('s19', 'bt', dung(B, HBA), tt(B, HBA, 0.6, handR=[-0.2, 1.1, 0.4], fingR='chi')); dat('s19'); can('s19', 'bt', -24, 1.1)
    TB = P3(doc(B, -0.75, 0.1), 1.75); hd('s20', 'vl', tt(A, HAB, **ROI)); hd('s20', 'bt', tt(B, HBA, **CHI)); dat('s20', PK([[0, *X(1.7, 1.9, -0.2)], [0.6, *X(1.7, 1.9, -0.2)], [0.6, *TB], [0.8, *TB], [1.1, *P3(doc(B, -1.0, 0.1), 1.45)], [3, *P3(doc(B, -0.95, 0.1), 1.5)]], mau=[[0, 'lam']]), dict(loai='tien-xa', nv='vl', n=24, duong=[[0, *X(3.1, 1.5, 0.15)], [1.05, *X(3.2, 1.5, 0.15)], [1.4, *X(2.4, 1.3, 0.3)], [3, *X(2.5, 1.35, 0.3)]]), dict(loai='loe-diem', vi=P3(doc(B, -1.1, 0.1), 1.45), tu=0.95, mau='lam', co=0.5)); ngang('s20', doc(MID, 0.6), 2.5, 1.0, 1.35, 48, -0.4); s['s20']['hk']['va'] = [[1.1, 0.2]]
    KB = P3(doc(B, -0.95, 0.25), 1.5); MA = P3(A, 1.5); hd('s21', 'bt', dung(B, HBA)); dat('s21', PK([[0, *KB]], mui=MA, mau=[[0, 'lam']], diem_vang=None), dict(loai='phun-khi', nv='bt', den_vi=[KB[0] - Q * 0.3, KB[1], KB[2] - Q * 0.3], tu=0.8, den=3.0, mau=[1, 0.78, 0.25], mau2=[1, 0.95, 0.6], day=0.025, xoan=5)); may('s21', (0, P3(doc(B, -1.0, 1.9), 1.5), P3(doc(B, -0.6, 0.05), 1.46), 36))
    hd('s22', 'vl', tt(A, HAB, handR=[-0.24, 1.0, 0.35], fingR='cam')); dat('s22'); can('s22', 'vl', -22, 1.0)
    NO = X(2.0, 1.4, 0.15); hd('s23', 'vl', tt(A, HAB, **ROI)); dat('s23', PK([[0, *KB]], mui=NO, mau=[[0, 'lam']], hu_anh=[[0.45, 0.75]], hu_toi=X(1.5, 1.35, 0.15)), dict(loai='tien-xa', nv='vl', duong=[[0, *X(2.3, 1.45, 0.3)]], dut=0.68), dict(loai='loe-diem', vi=NO, tu=0.55, mau='do', co=0.6)); ngang('s23', doc(MID, 0), 2.5, 1.0, 1.15, 52, -0.3); s['s23']['hk']['va'] = [[0.68, 0.25]]
    # D
    QUE = [dict(loai='vat', ten='gay', vi=P3(doc(A, 0.9 + i * 0.25, (i % 3 - 1) * 0.35), 0.03), rot=[0, i * 0.9, 1.57], co=0.25) for i in range(8)]
    hd('s24', 'bt', dung(B, HBA), tt(B, HBA, 0.6, handR=[-0.28, 1.05, 0.4], fingR='palm'), tt(B, HBA, 1.4, handR=[-0.22, 1.12, 0.46], fingR='chi')); dat('s24', *QUE, PK([[0, *KB], [1.7, *KB], [2.6, *P3(doc(B, -2.0, 0.5), 1.5)], [4, *P3(doc(B, -3.4, 0.8), 1.5)]], mui=MA, mau=[[0, 'lam']]), dict(loai='loe-diem', vi=P3(doc(B, -0.5, 0.1), 1.15), tu=0.8, mau='do', co=0.3)); may('s24', (0, P3(doc(B, -2.3, 0.95), 1.35), P3(doc(B, -0.3, 0.1), 1.4), 40))
    H0, H1 = P3(doc(A, 0.1, 0.55), 0), [-2.75, 6.75]; hd('s25', 'vl', tt(A, HAB, handL=[0.25, 1.0, 0.25], fingL='fist', handR=[-0.24, 1.0, 0.3], fingR='palm'), dict(hd='di', tu=A, den=A2, t0=0.8, t1=1.5), dung(A2, HAB, t0=1.5)); hd('s25', 'hz', dict(hd='ngoi-bet', vi=[-1.75, 8.2], huong=60), dict(hd='bi-day', t0=0.35, vi=[-1.75, 8.2], huong=60, den=H1, bay=0.8, cao=0.35)); dat('s25', PK([[0, *P3(doc(A, 2.2, -0.3), 1.6)], [3, *P3(doc(A, 1.2, -0.3), 1.55)]], mui=P3(A2, 1.4), mau=[[0, 'lam']])); may('s25', (0, P3(doc(A, 1.9, 0.7), 1.3), P3(doc(A, -0.8, 0), 1.1), 50))
    N1 = P3(doc(A2, 0.32), 1.35); K0 = P3(doc(A2, 2.3), 1.55)
    hd('s26', 'hz', dict(hd='ngoi-bet', vi=H1, huong=60)); dat('s26', PK([[0, *K0]], mui=N1, mau=[[0, 'lam']], hu_anh=[[0.5, 0.85]], hu_toi=P3(doc(A2, 0.55), 1.4), run=[[0.1, 0.5]])); ngang('s26', doc(A2, 1.6), 2.5, 1.05, 1.3, 52, 1.0); s['s26']['hk']['va'] = [[0.85, 0.2]]
    KV = P3(doc(A2, 0.85), 1.3); KH = lambda **k: dict(dict(loai='khien-sang', vi=KV, huong=HAB, r=0.85), **k); DAY = dict(handR=[-0.22, 1.15, 0.48], fingR='palm')
    hd('s27', 'vl', dung(A2, HAB), tt(A2, HAB, 0.3, **DAY)); dat('s27', KH(tu=0.85), dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.4, *P3(doc(A2, 0.45, 0.1), 1.2)], [0.85, *KV], [5, *KV]], co=1.6, xoay=0, cung=0.1)); may('s27', (0, P3(doc(A2, 2.5, 1.7), 1.25), P3(doc(A2, 0.45), 1.32), 42))
    s['s28']['nv'] = dict(vl=dict(s['s27']['nv']['vl'], hd=[tt(A2, HAB, **DAY)])); KS = P3(doc(A2, 1.75), 1.5); dat('s28', KH(tu=-3, nut=0.45), PK([[0, *P3(doc(A2, 2.1), 1.6)]], mui=KV, mau=[[0, 'lam']], hu_anh=[[0.15, 0.45], [0.95, 1.2], [1.7, 1.95]], hu_toi=P3(doc(A2, 1.1), 1.35)), dict(loai='loe-diem', vi=KV, tu=0.35, mau='do', co=0.5)); may('s28', (0, P3(doc(A2, 2.2, 1.25), 1.5), P3(doc(A2, 0.8), 1.3), 42)); s['s28']['hk']['va'] = [[0.45, 0.2]]
    hd('s29', 'vl', tt(A2, HAB, **DAY)); dat('s29', KH(tu=-3, nut=-3, va=1.2), dict(loai='phun-khi', nv='vl', den_vi=KV, tu=0.7, den=2.3, mau=[0.45, 0.9, 0.65], day=0.05)); may('s29', (0, P3(doc(A2, 1.9, 1.6), 1.4), P3(doc(A2, 0.45), 1.36), 38))
    dat('s30', dict(loai='vat', ten='ngoc-gian', vi=[KV[0], 1.3, KV[2]], rot=[0, math.radians(-25), 0.12], co=1.8, tu=-1), dict(loai='vat', ten='ngoc-gian-nut', vi=[KV[0], 1.3, KV[2]], rot=[0, math.radians(-25), 0.12], co=1.81, tu=0.7), dict(loai='loe-diem', vi=[KV[0] - 0.05, 1.32, KV[2] + 0.05], tu=0.55, mau='trang', co=0.06), dict(loai='anh-sang', vi=[KV[0] - 0.4, 1.6, KV[2] + 0.7], mau=0x9fe0ff, manh=2.5, xa=3)); may('s30', (0, [KV[0] - 0.33, 1.38, KV[2] + 0.72], [KV[0], 1.3, KV[2]], 30))
    dat('s31'); can('s31', 'bt', 22, 1.05)
    hd('s32', 'bt', tt(B, HBA, **CHI)); dat('s32', vo(), PK([[0, *P3(doc(MID, -0.2), 1.75)], [0.9, *trong(0)], [1.4, *trong(0.4)], [3.0, *trong(0.4)], [3.4, *trong(-0.5)], [4.6, *P3(doc(MID, 0.1), 1.85)]], mui=MUI, mau=[[0, 'lam'], [2.5, 'den']], run=[[1.4, 3.0]]), dict(loai='loe-diem', vi=trong(1.0), tu=2.4, mau='tim', co=0.45)); may('s32', (0, [VT[0] - Q * 2.0 - 0.45, 1.7, VT[2] + Q * 2.0 - 0.45], [VT[0] + 0.1, 1.55, VT[2] + 0.1], 40), (4.6, [VT[0] - Q * 1.6 - 0.35, 1.68, VT[2] + Q * 1.6 - 0.35], [VT[0], 1.58, VT[2]], 40))
    # E
    can('s33', 'vl', -20, 0.95, 28); dat('s33')
    NV = doc(A2, 0.95); NPv = P3(NV, 1.45); LONG = P3(doc(MID, -0.15), 1.5)
    def NP(**k): return dict(dict(loai='ngoc-phu-9', vi=NPv, tu=-3, ngang=HAB, cach=0.34), **k)
    hd('s34', 'vl', tt(A2, HAB, 0.3, handR=[-0.22, 1.0, 0.32], fingR='palm')); dat('s34', NP(tu=1.3)); may('s34', (0, P3(doc(A2, 2.2, 2.0), 1.05), P3(doc(A2, 0.45), 1.35), 42), (4, P3(doc(A2, 2.0, 1.6), 1.05), P3(doc(A2, 0.5), 1.38), 40))
    s['s35']['hk'] = HANG; s['s35']['hu'] = [DO, dict(loai='ngoc-phu-9', vi=[0.5, 1.0, -0.3], tu=0.6)]; s['s35']['nv']['vl']['hd'][0].update(huong=30, mo_mat=True, p=dict(handR=[-0.1, 0.66, 0.34], handL=[0.1, 0.62, 0.32], fingR='chi', fingL='chi')); may('s35', (0, [2.3, 1.15, 2.2], [0.15, 0.78, 0.45], 38))
    hd('s36', 'vl', tt(A2, HAB, 0.9, **QUYET)); dat('s36', NP(tu=0.7), dict(loai='phun-khi', nv='vl', den_vi=NPv, tu=0.2, den=1.1, mau=[0.6, 0.9, 1.0], day=0.04)); may('s36', (0, P3(doc(A2, 1.9, 1.5), 1.35), P3(doc(A2, 0.45), 1.38), 38))
    hd('s37', 'bt', dung(B, HBA)); KD = P3(doc(B, -0.9, 0.2), 1.6); dat('s37', PK([[0, *KD]], mui=MA, mau=[[0, 'den']]), dict(loai='phun-khi', nv='bt', den_vi=[KD[0] - Q * 0.3, KD[1], KD[2] - Q * 0.3], tu=1.2, den=3.2, mau=[1, 0.78, 0.25], mau2=[1, 0.95, 0.6], day=0.035, xoan=5)); may('s37', (0, P3(doc(B, -1.1, 1.8), 1.5), P3(doc(B, -0.5, 0.05), 1.48), 36))
    hd('s38', 'vl', tt(A2, HAB, **QUYET)); R = lambda a, r=0.9, c=doc(MID, 0.9): [c[0] + Q * r * math.cos(a), 1.9 + r * 0.55 * math.sin(a), c[1] + Q * r * math.cos(a)]
    dat('s38', NP(), PK([[0, *KD]] + [[round(0.4 + i * 0.12, 2), *[round(v, 3) for v in R(-0.4 + i * 0.55)]] for i in range(13)] + [[2.9, *P3(doc(MID, 0.5), 1.8)], [4, *P3(doc(MID, -0.2), 1.55)]], mau=[[0, 'den']], diem_vang=0, co=1.25)); ngang('s38', doc(MID, 0.1), 3.1, 1.0, 1.45, 54, 0.8, 4, 2.9, 0.2)
    hd('s39', 'vl', tt(A2, HAB, handR=[-0.2, 1.15, 0.45], fingR='chi')); dat('s39', NP(hang=0.5)); may('s39', (0, P3(doc(NV, 0.0, 2.9), 1.35), P3(doc(NV, 0.15), 1.58), 46))
    hd('s40', 'vl', tt(A2, HAB, handR=[-0.2, 1.15, 0.45], fingR='chi')); dat('s40', NP(hang=-3, long=[0.7, *LONG]), PK([[0, *P3(doc(MID, 1.3), 1.7)], [0.8, *P3(doc(MID, 0.0), 1.52)], [1.1, *P3(doc(MID, -0.15), 1.5)], [5, *P3(doc(MID, -0.15), 1.5)]], mui=NPv, mau=[[0, 'den']], diem_vang=0, run=[[0.9, 5]])); ngang('s40', doc(MID, -0.4), 2.9, 1.2, 1.5, 52, 0.5)
    L0 = doc(MID, -0.15); VA_L = [[0, -0.2, 0], [0.5, 0.22, 0.12], [1.0, -0.2, -0.16], [1.5, 0.2, -0.1], [2.0, -0.22, 0.12], [2.5, 0.2, 0.0], [3.1, -0.08, 0], [9, -0.08, 0]]
    KL = lambda f=1: PK([[t * f, *P3(doc(L0, d - 0.15), round(1.5 + y, 2))] for t, d, y in VA_L], mau=[[0, 'den']], diem_vang=-5 if f == 1 else None)
    LG = lambda **k: NP(**dict(dict(hang=-3, long=[-1, *LONG]), **k))
    dat('s41', LG(), KL()); may('s41', (0, P3(doc(L0, 0.5, 2.0), 1.5), LONG, 46), (4, P3(doc(L0, 0.1, 1.8), 1.5), LONG, 46))
    hd('s42', 'bt', dung(B, HBA)); dat('s42'); can('s42', 'bt', 20, 1.0, 28)
    hd('s43', 'bt', tt(B, HBA, handR=[-0.24, 1.12, 0.48], fingR='palm'), dict(hd='di', tu=B, den=B2, t0=1.0, t1=2.2)); s['s43']['nv']['bt']['cam'] = [['vo-kiem', 'rightHand', dict(pos=[0, 0, 0.1], scale=1.1)]]; s['s43']['nv']['bt'].pop('cam'); dat('s43', LG(), KL(), dict(loai='vat-bay', ten='vo-kiem', duong=[[0.3, *P3(doc(B, -1.2, 0.1), 1.55)], [0.8, *P3(doc(B, -0.5, 0.15), 1.15)], [1.0, *P3(doc(B, -0.5, 0.15), 1.12)], [2.2, *P3(doc(B2, -0.45, 0.15), 1.12)]], co=1.1, xoay=0, cung=0)); may('s43', (0, P3(doc(B, -2.0, 1.1), 1.35), P3(doc(B, 0.1), 1.35), 40))
    hd('s44', 'vl', tt(A2, HAB, handR=[-0.14, 0.9, 0.26], handL=[0.14, 0.88, 0.25], fingR='chi', fingL='chi')); dat('s44'); can('s44', 'vl', -22, 1.1)
    hd('s45', 'vl', tt(A2, HAB, **CHI)); hd('s45', 'bt', dung(B2, HBA)); dat('s45', LG(ban=[0.6, 'bt'], cham_t=[1.9, 9, 9]), KL()); s['s45']['hu'][-2]['cham_t'] = [2.6, 2.9, 3.2]; ngang('s45', doc(MID, 0.1), 3.2, 1.0, 1.4, 56, -0.9, 3.6, 3.0, 0.6)
    hd('s46', 'bt', dict(hd='di', tu=B2, den=B3, t0=0, t1=3.6, huong=HBA), tt(B2, HBA, 0.2, handR=[-0.26, 1.15, 0.45], handL=[0.26, 1.1, 0.42], fingR='palm', fingL='palm')); hd('s46', 'bt', tt(B2, HBA, handR=[-0.26, 1.15, 0.45], handL=[0.26, 1.1, 0.42], fingR='palm', fingL='palm'), dict(hd='di', tu=B2, den=B3, t0=2.9, t1=4.0))
    NN = [P3(doc(B2, -1.0, 0.35 - 0.35 * i), 1.35 + 0.15 * (i % 2)) for i in range(3)]; dat('s46', *[dict(loai='vat-bay', ten='ngoc-phu', duong=[[0.2 + i * 0.9, *P3(doc(B2, -0.4, 0.1), 1.15)], [0.6 + i * 0.9, *NN[i]]], co=2.2, den=0.62 + i * 0.9) for i in range(3)], *[dict(loai='loe-diem', vi=NN[i], tu=0.5 + i * 0.9, mau='vang', co=0.55) for i in range(3)], *[dict(loai='loe-diem', vi=NN[i], tu=0.58 + i * 0.9, mau='trang', co=0.25) for i in range(3)], NP(vi=P3(doc(B2, -2.4, 0), 1.2), tu=9, hang=-3)); s['s46']['hu'].pop(); may('s46', (0, P3(doc(B2, -2.6, 1.3), 1.15), P3(doc(B2, -0.35, 0), 1.3), 42)); s['s46']['hk']['va'] = [[0.6, 0.15], [1.5, 0.15], [2.4, 0.15]]
    for ma in ('s47', 's48', 's49', 's50'): hd(ma, 'bt', dung(B3, HBA))
    dat('s47'); can('s47', 'bt', -20, 1.0, 28)
    TD = lambda *c: LG(ban=[-3, 'bt'], cham_t=list(c)); hd('s48', 'bt', dung(B3, HBA), tt(B3, HBA, 0.42, spine=[0.4, 0, 0], head=[0.2, 0, 0], handL=[0.2, 1.0, 0.2], handR=[-0.24, 1.0, 0.25])); dat('s48', LG(ban=[-0.2, 'bt'], cham_t=[0.4, 9, 9])); may('s48', (0, P3(doc(B3, -1.9, 1.1), 1.3), P3(doc(B3, 0), 1.3), 36))
    YEU = dict(spine=[0.28, 0, 0], handL=[0.22, 0.95, 0.18], handR=[-0.24, 0.95, 0.2]); hd('s49', 'bt', tt(B3, HBA, **YEU)); dat('s49', TD(-2, 0.25, 9), dict(loai='anh-sang', vi=P3(doc(B3, -0.35), 1.25), mau=0xffc850, manh=2.5, xa=2)); may('s49', (0, P3(doc(B3, -1.6, 0.55), 1.3), P3(doc(B3, 0), 1.38), 34))
    hd('s50', 'bt', tt(B3, HBA, **YEU)); VD = P3(doc(B3, -0.35, 0.2), 0.05); dat('s50', TD(-3, -2, 0.5), dict(loai='vat-bay', ten='vo-kiem', duong=[[0.5, *P3(doc(B3, -0.25, 0.15), 1.1)], [1.2, *VD], [9, *VD]], co=1.2, xoay=0, cung=0.15)); may('s50', (0, P3(doc(B3, -2.8, 1.5), 0.95), P3(doc(B3, 0), 1.0), 46), (3.6, P3(doc(B3, -2.5, 1.3), 0.9), P3(doc(B3, 0), 0.78), 48)); s['s50']['hk'].update(rung=[[0.5, 0.4]], loe=[[0.5, 0.2]])
    # F
    hd('s51', 'vl', tt(A2, HAB, **CHI)); dat('s51', LG(ban=[-3, 'x'], ve=0.6)); s['s51']['hu'][-1]['ban'] = [-3, 'moc']; s['s51']['nv']['moc'] = dict(ma='tieu-su', hd=[dung(B3, HBA)], an=[[0, True]]); s['s51']['hu'][-1]['cham_t'] = [-2.9, -2.8, 99]; may('s51', (0, P3(doc(A2, 2.3, 1.9), 1.2), P3(doc(A2, 0.55), 1.45), 42))
    del s['s51']['nv']['moc']; s['s51']['hu'][-1].pop('ban'); s['s51']['hu'][-1].pop('cham_t'); s['s51']['hu'][-1]['ve3'] = 0.6
    CL = PK([[0, *P3(doc(L0, -0.32), 1.5)], [0.5, *P3(doc(L0, 0.02), 1.55)], [1.1, *P3(doc(L0, -0.25), 1.47)], [1.8, *P3(doc(L0, -0.16), 1.5)], [9, *P3(doc(L0, -0.16), 1.5)]], mui=NPv, mau=[[0, 'den']], sang=0.6)
    dat('s52', LG(con=3), CL); ngang('s52', L0, 1.9, 1.5, 1.5, 44, 0.3)
    KRoi = P3(doc(L0, 0.1), 0.04); dat('s53', LG(con=3, thu=0.9), PK([[0, *P3(doc(L0, -0.16), 1.5)], [1.5, *P3(doc(L0, -0.16), 1.5)], [1.95, *KRoi], [9, *KRoi]], mui=[KRoi[0] - 2, 0.04, KRoi[2] - 1], mau=[[0, 'den']], sang=0.5)); s['s53']['nv'] = dict(vl=dict(s['s51']['nv']['vl'], hd=[tt(A2, HAB, **DAY)])); ngang('s53', doc(A2, 1.55), 2.7, 1.3, 1.25, 50, 0.3)
    hd('s54', 'vl', tt(A2, HAB, handR=[-0.12, 1.02, 0.34], handL=[0.1, 0.98, 0.32], fingR='palm', fingL='palm', head=[0.4, 0, 0])); dat('s54', dict(loai='ngoc-phu-9', vi=P3(doc(A2, 0.4), 1.16), tu=-3, con=0)); may('s54', (0, P3(doc(A2, 1.35, 0.75), 1.45), P3(doc(A2, 0.12), 1.33), 38)); s['s54']['nv']['vl'].pop('nhin', None)
    can('s55', 'vl', 20, 1.0)
    V0, V1 = VD, P3(doc(A2, 0.45, 0.12), 1.05); hd('s56', 'vl', tt(A2, HAB, 0.3, **DAY), tt(A2, HAB, 2.1, handR=[-0.15, 0.98, 0.34], handL=[0.15, 0.98, 0.34], fingR='palm', fingL='palm', head=[0.35, 0, 0])); dat('s56', dict(loai='vat-bay', ten='vo-kiem', duong=[[0, *VD], [0.6, *VD], [2.0, *V1], [5, *V1]], co=1.1, xoay=0, cung=0.5), PK([[0, *KRoi], [0.6, *KRoi], [1.2, *P3(doc(A2, 1.3), 1.3)], [2.0, *P3(doc(A2, 0.5, -0.1), 1.22)], [5, *P3(doc(A2, 0.5, -0.1), 1.22)]], mui=P3(doc(A2, 0.5, 3), 1.22), mau=[[0, 'den'], [2.0, 'luc']], co=0.85, sang=0.6)); s['s56']['hu'][-2]['rot'] = [0, math.radians(135), 0]; may('s56', (0, P3(doc(A2, 2.7, 1.5), 1.25), P3(doc(A2, 0.6), 1.15), 46))
    CAMVO = dict(handR=[-0.17, 1.0, 0.34], handL=[0.17, 1.0, 0.34], fingR='palm', fingL='palm', head=[0.35, 0, 0]); VO_T = P3(doc(A2, 0.37), 1.04)
    for ma in ('s57', 's58'):
        hd(ma, 'vl', tt(A2, HAB, **CAMVO)); s[ma]['nv']['vl']['cam'] = s['s55']['nv']['vl']['cam']
    VOT = dict(loai='vat', ten='vo-kiem', vi=VO_T, rot=[0, math.radians(135), 0], co=1.0); KT = PK([[0, *P3(doc(A2, 0.5, -0.3), 1.2)]], mui=P3(doc(A2, 0.5, 3), 1.2), mau=[[0, 'luc']], co=0.8, sang=0.5)
    dat('s57', VOT, KT, dict(loai='loe-diem', vi=P3(doc(A2, 0.12), 1.2), tu=0.2, mau='do', co=0.08)); may('s57', (0, P3(doc(A2, 1.9, 0.5), 1.45), P3(doc(A2, 0.1), 1.14), 40))
    dat('s58', VOT, dict(loai='hat-linh', tam=VO_T, r=0.35, cao=0.25, n=16, mau='tim'), dict(loai='loe-diem', vi=[VO_T[0], 1.06, VO_T[2]], tu=3.2, mau='do', co=0.16)); may('s58', (0, P3(doc(A2, 1.1, 0.12), 1.5), VO_T, 42), (8, P3(doc(A2, 0.95, 0.1), 1.45), VO_T, 38))
    for x in S:
        v = (x.get('nv') or {}).get('bt')
        if v and v.get('cam') and x['ma'] in ('s45', 's46', 's47', 's48', 's49'): v['cam'] = [['vo-kiem', 'hips', dict(pos=[0.19, 0.02, -0.02], rot=[1.15, 0, 0], scale=0.95)]]
    for h in s['s49']['hu']:  # đèn vàng 2.5 làm bệt mặt Bạch Triển
        if h.get('loai') == 'anh-sang': h['manh'] = 1.0
    import luot_may; luot_may.luot(S)
