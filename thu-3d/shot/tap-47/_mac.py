# Tập 47 — Mac dàn cảnh 02/01/2027 (_viet.py gọi sau cùng). Hang chính: VL giữa trận nhìn +x, máy bên +z. Đường hang: tdd bên phải nhìn −x, VL trái nhìn +x. Năm cột: Mộc Nhũng trên cột giữa.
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
    CHAU = ['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]
    BUA = [['bua-vang', 'upperChest', dict(pos=[(i - 4) * 0.045, 0.05 - abs(i - 4) * 0.02, 0.13])] for i in range(9)]
    QUAN = [['quan-tai-nho', 'spine', dict(pos=[0, 0.05, -0.5], scale=0.9)]]
    VLM, DT = 'vuong-lam-27t-truc-co', 'de-tu-thi-am'
    VL = lambda *h, **k: dict(dict(ma=VLM, hd=list(h), cam=[CHAU]), **k)
    QN = lambda *h, bua=False, **k: dict(dict(ma='lam-phu-quai-nhan', hd=list(h), cam=BUA if bua else []), **k)
    LANH = {'lanh-lung': 0.5}; BUONG = dict(handR=[-0.24, 0.84, 0.05], handL=[0.24, 0.84, 0.05], fingR='relax', fingL='relax')
    LOC_H = 'brightness(1.08) saturate(0.84)'
    for x in S:
        h = x.setdefault('hk', {}); x.setdefault('hu', []); h.pop('va', None); h.pop('rung', None); x['cham'] = None
        if x['boicanh'] == 'hang-thi-am': h['loc'] = 'brightness(1.08) saturate(0.68)' if x['bc'].get('kieu') == 'nam-cot' else LOC_H
        for v in (x.get('nv') or {}).values():
            if v['ma'] == 'vuong-lam-27t-ao-den': v['ma'] = VLM
            if v['ma'] == 'lam-phu-quai-nhan': v['cam'] = []
    RUNG = lambda ma, t, d=0.3, m=0.4: s[ma]['hk'].update(rung=[[t, d]], rung_manh=m)
    # ---------- A: ống sao + tên phim ----------
    BAYP = dict(spine=[0.25, 0, 0], handR=[-0.34, 0.95, -0.25], handL=[0.34, 0.95, -0.25], fingR='palm', fingL='palm', footL=[0.1, 0.1, -0.3], footR=[-0.1, 0.18, -0.42], head=[-0.2, 0, 0])
    VET = lambda vi: [dict(loai='chum-sang', a=[vi[0] - 0.4, vi[1] + dy, vi[2] + dz], b=[vi[0] - 22, vi[1] + dy * 0.6, vi[2] + dz * 0.6], tu=-3, r=0.02, sang=0.5) for dy, dz in ((0.5, 0.1), (0.1, -0.2), (-0.4, 0.15), (0.3, -0.25))]
    nv('s01', vl=VL(tt([0, 0], 90, cao=-1.0, **BAYP), khong_chop=True, bieucam_co=LANH), qn=QN(tt([-1.7, 0.45], 90, cao=-0.85, **dict(BAYP, handR=[-0.5, 1.05, -0.05], handL=[0.5, 1.05, -0.05])), bieucam_co=dict(happy=0.5))); hu('s01', *VET([0, 0, 0]), *VET([-1.7, 0.1, 0.45]))
    s['s01']['hk']['loc'] = 'brightness(1.05) saturate(0.8) sepia(0.2)'; ke('s01', canh([-4.6, 0.7, 1.2], [8, 0, 0], 56, [-4.2, 0.6, 1.1]), canh([1.35, 0.5, 0.95], [0.15, 0.3, 0], 38, [1.25, 0.5, 0.85]), canh([0.9, 0.75, 1.6], [-1.2, 0.3, 0.3], 46))
    BE = [[round(math.cos(i / 8 * 2 * math.pi + math.pi / 8) * 9, 2), 4.8, round(math.sin(i / 8 * 2 * math.pi + math.pi / 8) * 9, 2)] for i in range(8)]
    HB = [round(math.degrees(math.atan2(-b[0], -b[2]))) for b in BE]
    MAUG = [None, [0.78, 0.8, 0.95], [0.95, 0.85, 0.85], None, [0.85, 0.95, 0.88], [0.8, 0.8, 0.9], None, [0.95, 0.9, 0.8]]; COG = [1, 0.96, 1.03, 0.98, 1.05, 1, 0.95, 1.02]
    def NGT(i): return dict(hd='toa-thien', vi=[BE[i][0], BE[i][2]], huong=HB[i], cao=BE[i][1])
    def g(i, *h, **k):
        d = dict(ma=DT, hd=list(h) or [NGT(i)], co=COG[i]); d.update(k)
        if MAUG[i]: d['mau'] = MAUG[i]
        return d
    def NGOI8(mo=(), **them):
        d = {f'g{i}': g(i, **(dict(bieucam=[[0, dict(blink=1)], [0.5, dict(blink=0)]], nhin=[[0.5, [0, 3.2, 0]]]) if i in mo else dict(bieucam_co=dict(blink=1)))) for i in range(8)}; d.update(them); return d
    def QUY8(t0, **them):
        d = {f'g{i}': g(i, NGT(i), dict(hd='quy', vi=[BE[i][0], BE[i][2]], huong=HB[i], cao=BE[i][1], t0=round(t0 + 0.07 * ((i * 3) % 8), 2)), bieucam_co=dict(surprised=0.5), nhin=[[0, [0, 2.6, 0]]]) for i in range(8)}; d.update(them); return d
    def DUNG8(**them):
        d = {f'g{i}': g(i, dung([BE[i][0], BE[i][2]], HB[i], cao=BE[i][1]), bieucam_co=dict(surprised=0.35, sad=0.2), nhin=[[0, [0.5, 3.0, 0]]]) for i in range(8)}; d.update(them); return d
    TOAN = canh([-11.5, 7.0, 7.0], [1.5, 2.6, -1.0], 60, [-10.8, 6.4, 7.8])
    TOANB = canh([11.5, 6.2, 8.0], [-1.0, 2.4, -1.5], 60, [11.9, 6.6, 7.0])
    TREN = canh([0.4, 9.2, 5.6], [0, 0, 0], 58, [0.4, 9.6, 4.8])
    nv('s02', **NGOI8()); s['s02']['bc']['vong'] = [[-3, 49]]; cat('s02', (0, TOAN)); s['s02']['hk']['loc'] = 'brightness(0.55) saturate(0.9)'
    # ---------- B: DẪN ----------
    s['s03']['bc']['tu'] = 99; cat('s03', (0, canh([0, 0, 9.4], [0, 0, 0], 50, [0, 0, 8.6])), (ngat('s03', 3.4), canh([1.6, 0.2, 4.6], [0.9, 0.5, 0], 46, [1.3, 0.3, 4.0])), (ngat('s03', 7.0), canh([-3.2, 0.4, 4.2], [-4.2, 0.6, 0], 44, [-4.6, 0.6, 2.8], [-5.1, 0.65, 0])))
    P4 = [[-0.95, 0.3], [0.1, 0.95], [0.95, 0.1]]; H4 = [75, 172, -70]; A4 = ['dan-lang-1', 'vuong-tien-sinh', 'dan-lang-2']
    TAY4 = [dict(handR=[-0.2, 1.2, 0.3], fingR='palm'), dict(handR=[-0.1, 1.05, 0.28], handL=[0.1, 1.03, 0.26], fingR='relax', fingL='relax'), dict(handR=[-0.06, 1.32, 0.2], fingR='chi', spine=[0.14, 0, 0])]
    s['s04']['nv'] = {f'd{i}': dict(ma=A4[i], hd=[dung(P4[i], H4[i])] + [tt(P4[i], H4[i], round(0.6 + i * 0.9 + j * 2.7, 2), **dict(dict(head=[0.05, 0.3 * (-1) ** (i + j), 0]), **(TAY4[(i + j) % 3] if (i + j) % 2 == 0 else {}))) for j in range(4)], bieucam=[[0, dict(surprised=0.3)], [5.5, dict(surprised=0.7, sad=0.2)]]) for i in range(3)}
    s['s04']['quan_chung'] = 0; s['s04']['hk']['loc'] = 'sepia(0.35) brightness(1.05)'
    ke('s04', canh([-2.1, 1.75, -2.6], [0.1, 1.15, 0.5], 44, [-1.8, 1.7, -2.5]), M('d1', -24, 1.3, 34), canh([2.1, 1.6, -1.9], [-0.1, 1.2, 0.5], 44, [1.9, 1.6, -1.9]))
    K5 = dict(ma='thi-khoi-a-moc', hd=[dict(hd='dung', vi=[200, 200], huong=0), dung([0.95, -0.35], -60, t0=ngat('s05', 7.9))], bieucam_co={'lanh-lung': 0.8})
    AN5 = [dung([-1.1, 0.6], 105)] + [tt([-1.1, 0.6], 105, round(0.5 + i * 1.1, 2), handR=[[-0.07, 1.1, 0.28], [-0.2, 1.24, 0.34], [-0.05, 1.0, 0.3]][i % 3], handL=[[0.07, 1.1, 0.28], [0.06, 1.02, 0.3], [0.2, 1.2, 0.3]][i % 3], fingR='chi', fingL='chi') for i in range(10)]
    nv('s05', a=dict(ma=DT, hd=AN5, bieucam_co={'nhiu-may': 0.4}), k=K5); hu('s05', dict(loai='hat-linh', tam=[0, 0.8, 0], r=0.9, cao=1.0, n=40, mau='tim', tu=0.8), loe([0, 1.0, 0], ngat('s05', 7.9) - 0.15, 'tim', 0.5)); s['s05']['hk']['loc'] = 'brightness(1.5) saturate(0.7) sepia(0.2)'
    cat('s05', (0, canh([-3.0, 1.9, 3.2], [-0.3, 0.8, 0.1], 46, [-2.7, 1.8, 3.0])), (ngat('s05', 4.2), M('a', -28, 1.1, 33)), (ngat('s05', 7.9), canh([-0.2, 1.5, 3.1], [-0.05, 1.15, 0], 44, [-0.1, 1.5, 2.8])))
    X6 = ['dan-lang-1', 'thanh-nien-kiem-linh-cac', 'vuong-tien-sinh', 'nu-de-tu', 'dan-lang-2', 'trung-nien-huyen-dao']; T6 = ngat('s06', 11.3)
    nv('s06', a=dict(ma=DT, hd=[dung([0, 0], 0), dict(hd='dung', vi=[200, 200], huong=0, t0=T6 + 1.9)], bieucam_co={'lanh-lung': 0.5}), k=dict(ma='thi-khoi-a-moc', hd=[dung([0.95, -0.7], 0), dict(hd='dung', vi=[200, 200], huong=0, t0=T6 + 1.9)], co=1.28, bieucam_co={'lanh-lung': 0.8}),
       **{f'x{i}': dict(ma=m, hd=[dung([-3.1 + i * 1.25, 4.9 + 0.5 * (i % 2)], 180 + [14, 8, 2, -3, -9, -14][i])], bieucam_co=dict(surprised=0.5 + 0.08 * (i % 3)), nhin=[[0, [0.3, 1.5, 0]]]) for i, m in enumerate(X6)})
    hu('s06', dict(loai='hao-quang', nv='k', tu=0.6, mau='tim', den=T6 + 1.5), *[dict(loai='khoi', vi=[x, 0.1, z], cao=2.2, n=26, co=0.9, a=0.6, gio=0.2, mau=[0.16, 0.12, 0.2], tu=T6 + 0.5, den=T6 + 3.4) for x, z in ((0, 0.1), (0.95, -0.6), (0.5, 0.2))]); s['s06']['hk']['loc'] = 'sepia(0.3) brightness(1.05)'
    cat('s06', (0, canh([-1.9, 1.9, 8.2], [0.2, 1.4, 0], 46, [-1.5, 1.9, 7.8])), (ngat('s06', 4.0), M('a', -24, 1.15, 33)), (ngat('s06', 7.6), canh([-0.5, 0.5, 2.2], [0.75, 1.5, -0.6], 46, [-0.3, 0.5, 2.0])), (T6, canh([3.2, 1.9, 7.9], [0.3, 1.3, 0], 46, [3.0, 1.9, 7.5])), (ngat('s06', 14.9), canh([-1.6, 1.5, 1.4], [0.3, 1.35, 5.0], 48, [-1.2, 1.5, 1.5])), (ngat('s06', 17.9), canh([0, 2.6, 9.5], [0, 1.6, 0], 52, [0, 3.0, 10.5])))
    for m in ('s07', 's08', 's09'): s[m]['hk']['loc'] = 'saturate(0.7) brightness(1.02)'
    KD = [dict(loai='khoi', vi=[(i - 8) * 2.3 + 0.9 * math.sin(i * 2.1), 0.05, -3.5 - (i * 5 % 4) * 3.2], cao=0.7, n=10, co=2.4, a=0.13, gio=0.9, mau=[0.46, 0.32, 0.54]) for i in range(17)]
    hu('s07', *KD, dict(loai='suong', vi=[0, 0.5, -4], tu=-3)); cat('s07', (0, canh([0, 4, 13], [0, 1, -10], 56, [0, 5, 16])), (ngat('s07', 4.6), canh([-3.2, 0.8, 6.5], [4, 1.2, -8], 50, [-2.4, 0.8, 6.3])), (ngat('s07', 8.8), canh([6, 0.7, 2.5], [-2, 0.9, -6], 46, [5.4, 0.7, 2.0])))
    # cấm chế: đánh → vỡ → ùa vào → đào → bỏ đi
    X8 = ['hac-y-nhan', 'dan-lang-1', 'trung-nien-mat-lanh', 'hac-y-nhan', 'trung-nien-mat-vang', 'dan-lang-2']; T8 = ngat('s08', 7.6); T8b = ngat('s08', 19.3); n8 = {}
    for i, m in enumerate(X8):
        a = [-3.4 + i * 1.35, 3.6 + 0.5 * (i % 2)]; b = [-4.4 + i * 1.75, -3.4 - 1.1 * (i % 3)]; h = [170, -150, 110, 200, -120, 160][i]
        n8[f'm{i}'] = dict(ma=m, hd=[dung(a, 180), tt(a, 180, 0.8 + i * 0.25, handR=[-0.12, 1.3, 0.55], fingR='palm', spine=[0.12, 0, 0], handL=[0.24, 0.95, 0.1]), di(a, b, T8 + 1.0 + i * 0.12, T8 + 4.2 + i * 0.12)] + [tt(b, h + 25 * (-1) ** j, round(T8 + 4.5 + i * 0.12 + j * 1.0, 2), spine=[0.5 if j % 2 else 0.12, 0, 0], head=[0.25, 0.3 * (-1) ** j, 0], handR=[-0.2, 0.75 if j % 2 else 1.0, 0.35], fingR='palm') for j in range(7)] + [dict(hd='dung', vi=[200, 200], huong=0, t0=T8b)], bieucam=[[0, dict(angry=0.5)], [T8 + 5, {'angry': 0, 'surprised': 0.5, 'nhiu-may': 0.4}]])
    nv('s08', **n8); TIA = [dict(loai='chum-sang', a=[-3.4 + i * 1.35, 1.35, 3.0], b=[-2 + i * 0.8, 1.9, 0.9], tu=1.3 + i * 0.25, den=T8, r=0.03, sang=0.7) for i in range(6)]
    hu('s08', *KD, dict(loai='man-sang', vi=[0, 0, -6], r=7, tu=-1, vo=T8, mau=0xb0a0c0), *TIA, loe([0, 2.2, 1.0], T8, 'tim', 0.9), *[dict(loai='bui-no', vi=[-4.4 + i * 1.75, 0.2, -3.0 - 1.1 * (i % 3)], tu=T8 + 7.4 + i * 0.5, co=0.5) for i in range(6)])
    cat('s08', (0, canh([3.6, 2.3, 9.2], [-0.4, 1.7, -1], 52, [3.2, 2.2, 8.8])), (ngat('s08', 4.0), M('m0', 24, 1.2, 34)), (T8 - 0.5, canh([4.4, 1.6, 7.6], [-0.4, 2.0, -1.5], 54, [4.6, 1.6, 7.9])), (ngat('s08', 11.7), canh([-6.2, 1.5, -0.8], [0.4, 0.9, -4.2], 48, [-5.8, 1.5, -0.8])), (ngat('s08', 15.6), M('m2', -26, 1.35, 36)), (T8b, canh([0, 3.4, 9.5], [0, 1.0, -8], 54, [0, 4.4, 12])))
    s['s09']['gio'] = 'sang-suong'; s['s09']['hk']['loc'] = 'saturate(0.75) brightness(0.92) hue-rotate(20deg)'
    hu('s09', dict(loai='vat', ten='mat-nuoc', vi=[0, 0.03, 0], co=14, mau=[0.1, 0.2, 0.16]), *[dict(loai='khoi', vi=[(3 + i % 4 * 2.2) * math.cos(i * 1.1), 1.5, (2.5 + i % 4 * 1.8) * math.sin(i * 1.1) - 1], cao=0.5, n=9, co=3.0, a=0.12, gio=0.9, mau=[0.78, 0.84, 0.84]) for i in range(18)]); cat('s09', (0, canh([0, 7, 17], [0, 0.4, -1], 50, [0, 3.0, 9.5])), (3.4, canh([3.2, 1.1, 8.0], [-2, 0.3, -2], 50, [2.6, 1.0, 7.0])))
    TDD = lambda *h, **k: dict(dict(ma=DT, hd=list(h), cam=QUAN), **k)
    nv('s10', a=TDD(di([46, -0.5], [52, -0.5], 9, 17.5)), b=dict(TDD(di([44, 0.55], [50, 0.55], 9, 17.5)), mau=[0.8, 0.8, 0.95])); cat('s10', (0, canh([-7.5, 1.5, 0.2], [12, 1.2, 0], 60, [1.5, 1.4, -0.2], [20, 1.2, 0])), (ngat('s10', 5.8), canh([24, 0.6, 1.0], [31, 1.6, -0.6], 58, [26, 0.7, 0.9], [33, 1.6, -0.6])), (ngat('s10', 11.0), canh([42.2, 1.7, 0.1], [50, 1.1, 0], 50, [43.2, 1.7, 0.1])))
    # ---------- C: trận 49 vòng ----------
    nv('s11', **NGOI8()); cat('s11', (0, TOAN), (3.2, canh([BE[2][0] + 1.6, 5.6, BE[2][2] - 3.2], [BE[2][0], 5.2, BE[2][2]], 46, [BE[2][0] + 1.0, 5.7, BE[2][2] - 3.2])))
    nv('s12', **NGOI8()); s['s12']['bc']['vong'] = [[1.9, 49]]; cat('s12', (0, canh([BE[5][0] * 0.72, 1.6, BE[5][2] * 0.72 + 0.6], [BE[5][0], 2.9, BE[5][2]], 46)), (1.7, canh([0.3, 8.8, 4.6], [0, 0, 0], 62, [0.3, 9.4, 3.2])))
    nv('s13', **NGOI8()); cat('s13', (0, NG('g3', -28, 1.9, 40)), (2.5, NG('g6', 30, 1.9, 40, 0.3)))
    CHAP_T = dict(handR=[-0.04, 0.98, 0.3], handL=[0.04, 0.98, 0.3], fingR='om', fingL='om')  # chắp thấp: nhìn từ dưới lên không che mặt
    LX = [0.4, 0.2]; LD = lambda *h, **k: dict(dict(ma=DT, mau=[0.42, 0.6, 1.0], hd=list(h)), **k); AN = dict(hd='dung', vi=[200, 200], huong=0); CHAP = dict(handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='om', fingL='om')
    nv('s14', **NGOI8(l=LD(AN, dung(LX, 60, t0=0.75)))); hu('s14', loe([LX[0], 1.0, LX[1]], 0.6, 'trang', 0.6), dict(loai='hat-linh', tam=[LX[0], 0.2, LX[1]], r=0.7, cao=1.8, n=50, mau='luc', tu=0.6)); cat('s14', (0, canh([-5.5, 2.6, 5.5], [0, 1.0, 0], 46, [-5.0, 2.4, 5.0])), (2.1, NG('l', -24, 1.9, 40)))
    H0 = [BE[0][0], BE[0][1] + 1.0, BE[0][2]]; HI = lambda: [dung(LX, 68), tt(LX, 68, 0.25, spine=[0.3, 0, 0], **CHAP), tt(LX, 68, 1.3, head=[-0.25, 0, 0], **CHAP)]
    LEN0 = canh([5.0, 3.5, 4.2], [8.1, 5.45, 3.35], 42, [5.2, 3.5, 4.0])  # qua người dưới trận, ngước lên đệ tử trên cây gỗ
    nv('s15', **NGOI8((0,), l=LD(dung(LX, 68), nhin=[[0, H0]]))); hu('s15'); cat('s15', (0, M('g0', -26, 1.15, 33)), (1.9, LEN0))
    nv('s16', **NGOI8((0,), l=LD(*HI(), nhin=[[1.2, H0]]))); hu('s16'); cat('s16', (0, NG('l', -24, 1.7, 38)), (ngat('s16', 2.6), LEN0), (4.75, M('g0', -26, 1.15, 33)))
    nv('s17', **NGOI8((0,), l=LD(dung(LX, 60), di(LX, [6.5, 7.5], 0.5, 4.2)))); cat('s17', (0, canh([-3.4, 1.6, -2.6], [2.6, 1.3, 3.0], 48, [-3.0, 1.6, -2.4])))
    nv('s18', **NGOI8((0, 4))); hu('s18', *[loe([0, 1.0, 0], t, 'trang', c) for t, c in ((0.3, 0.4), (1.8, 0.6), (3.0, 0.7))]); cat('s18', (0, TREN), (2.4, canh([-4.6, 1.2, 4.6], [0, 0.9, 0], 50)))
    nv('s19', **NGOI8((0,))); hu('s19', loe([0, 1.0, 0], 0.5, 'trang', 0.5)); cat('s19', (0, TOANB), (2.0, NG('g7', -26, 1.9, 40)))
    nv('s20', **NGOI8((0, 1))); cat('s20', (0, M('g1', -26, 1.15, 33)))
    nv('s21', **NGOI8((0, 1, 2, 3))); hu('s21', loe([0, 0.6, 0], 0.4, 'luc', 0.6)); cat('s21', (0, canh([-7.2, 5.6, 7.6], [0.6, 0.4, 0], 54)), (1.15, M('g2', 26, 1.15, 33)))
    nv('s22', **NGOI8((0, 1, 2, 3, 4, 5, 6, 7))); hu('s22', dict(loai='hut-tui', vao=[0, 1.2, 0], tu_vi=[0, 4, 0], r=10, tu=0.4), *[loe([0, 0.5, 0], t, 'luc', 0.5) for t in (0.8, 1.6, 2.4, 3.2)]); cat('s22', (0, canh([-7.5, 0.7, 4.5], [0, 0.7, 0], 50, [-6.6, 0.7, 4.0])), (2.35, canh([0.5, 8.6, 5.4], [0, 0, 0], 60, [0.5, 9.4, 4.6]))); RUNG('s22', 0.6, 3.6, 0.25)
    nv('s23', **QUY8(0.3)); cat('s23', (0, TOANB), (1.5, NG('g0', -26, 1.9, 40, 0.2)))
    nv('s24', **QUY8(-3)); hu('s24', loe([0, 0.6, 0], 0.3, 'luc', 0.8)); cat('s24', (0, canh([0.4, 8.8, 5.4], [0, 0, 0], 60, [0.4, 7.6, 4.6])))
    nv('s25', **QUY8(-3)); ke('s25', NG('g1', -28, 2.1, 42, 0.25), canh([-6.4, 5.9, 3.0], [1.0, 2.2, -1.0], 54, [-6.0, 5.6, 3.4]), M('g5', 26, 1.2, 34))
    # ---------- D: Vương Lâm hiện ra ----------
    V, Q = [0, 0], [-1.05, -0.55]; HQ = lambda tu=0.8: [dict(loai='hat-linh', tam=[-0.4, 1.0, -0.2], r=1.4, cao=1.4, n=50, mau='lam2', tu=tu), dict(loai='suong', vi=[0, 0.5, 0], tu=tu)]
    nv('s26', **QUY8(-3, vl=VL(AN, dung(V, 82, t0=0.75), bieucam_co=LANH, khong_chop=True, nhin=[[1.6, [BE[0][0], 5.6, BE[0][2]]]]), qn=QN(AN, dung(Q, 82, t0=1.0), nhin=[[1.4, [-3, 5, 6]], [2.8, [4, 5, 7]]], bieucam_co=dict(surprised=0.4)))); hu('s26', loe([0, 1.1, 0], 0.6, 'trang', 0.9), *HQ()); cat('s26', (0, canh([5.6, 2.4, 5.2], [-0.3, 1.1, -0.1], 42, [5.0, 2.2, 4.6])), (2.1, NG('vl', -26, 2.1, 42, 0.05, 0.02)), (3.6, M('vl', -28, 1.05)))
    nv('s27', **QUY8(-3, vl=VL(dung(V, 82)), qn=QN(dung(Q, 82)))); s['s27']['nv']['g2']['bieucam_co'] = dict(surprised=0.9); cat('s27', (0, M('g2', 24, 1.15, 33)))
    PK = lambda P, **k: dict(dict(loai='phi-kiem-la', duong=P, mau=[[0, 'luc']], co=0.55, sang=0.2), **k); KD0 = [0.62, 1.66, -0.42]; PKD = PK([[0, *KD0], [60, KD0[0] + 0.05, KD0[1], KD0[2]]])
    VQ = lambda vl=None, qn=None, hv=82: dict(vl=VL(dung(V, hv), **(vl or dict(bieucam_co=LANH))), qn=QN(dung(Q, 82), **(qn or {})))
    nv('s28', **DUNG8(**VQ(dict(bieucam=[[0, LANH], [0.45, dict(aa=0.7, angry=0.4)], [1.3, dict(aa=0)]])))); hu('s28', PK([[0.6, 0.3, 1.5, 0.15], [0.8, 1.0, 1.75, 0.6], [1.0, 1.3, 1.9, 0.7], [1.6, 0.3, 2.1, -1.5], [2.2, -1.5, 1.9, 0.3], [2.8, 0.2, 1.7, 1.0], [3.4, *KD0], [5, *KD0]], tu=0.6), loe([0.2, 1.5, 0.1], 0.6, 'luc', 0.15)); cat('s28', (0, M('vl', -28, 1.05)), (1.0, canh([-3.8, 1.3, 3.8], [0, 1.5, 0], 44, [-3.5, 1.3, 3.5])))
    nv('s29', **DUNG8(**VQ(dict(bieucam_co={'lanh-lung': 0.7}, khong_chop=True, nhin=[[0, [BE[0][0], 5.8, BE[0][2]]], [3.4, [BE[7][0], 5.8, BE[7][2]]]])))); hu('s29', PKD, dict(loai='than-thuc', vi=[0, 1.3, 0], r=10, tu=0.4)); ke('s29', M('vl', -28, 1.05), canh([5.6, 5.4, 4.6], [0.2, 0.95, -0.2], 40, [5.3, 5.2, 4.4]), M('g4', 26, 1.15, 33))
    nv('s30', **DUNG8(**VQ(qn=dict(nhin=[[0, [BE[4][0], 5, BE[4][2]]], [2.2, 'nv:vl']], bieucam=[[0, dict(sad=0.4, surprised=0.4)], [2.3, dict(sad=0, relaxed=0.6)]])))); hu('s30', PKD); cat('s30', (0, M('qn', 26, 1.15, 33)), (2.1, canh([-2.9, 1.5, 2.5], [-0.3, 1.25, -0.2], 44)))
    nv('s31', **DUNG8(**VQ())); s['s31']['nv']['g0']['hd'] = [tt([BE[0][0], BE[0][2]], HB[0], cao=BE[0][1], spine=[0.25, 0, 0], **CHAP_T)]; hu('s31', PKD); cat('s31', (0, M('g0', -26, 1.15, 33)), (1.95, LEN0))
    nv('s32', **DUNG8(**VQ(dict(bieucam_co=LANH, nhin=[[0, H0]]), hv=70))); hu('s32', PKD); ke('s32', M('vl', -26, 1.05), canh([5.6, 5.4, 4.6], [0.2, 0.95, -0.2], 38, [5.3, 5.2, 4.4]), NG('vl', -28, 1.9, 40, 0.05, 0.02))
    nv('s33', **DUNG8(**VQ(dict(bieucam_co=LANH, nhin=[[0, H0]]), hv=70))); s['s33']['nv']['g0']['hd'] = [tt([BE[0][0], BE[0][2]], HB[0], cao=BE[0][1], spine=[0.2, 0, 0], **CHAP_T)]; hu('s33', PKD); ke('s33', M('g0', -26, 1.15, 33), LEN0)
    d34 = DUNG8(vl=VL(dung(V, 70), di(V, [5.5, 2.6], 2.0, 4.6), nhin=[[0, 'nv:tdd']], bieucam_co=LANH), qn=QN(dung(Q, 75), di(Q, [4.4, 1.9], 2.2, 4.8), nhin=[[0, 'nv:tdd']]), tdd=TDD(dict(hd='dung-kiem', duong=[[0, BE[0][0], BE[0][1], BE[0][2]], [0.9, 2.9, 0, 1.3]], lech=0), tt([2.9, 1.3], -112, 0.9, spine=[0.25, 0, 0], **CHAP), di([2.9, 1.3], [8, 4], 2.1, 4.6))); d34.pop('g0'); nv('s34', **d34); hu('s34'); cat('s34', (0, canh([-3.2, 1.7, 3.6], [1.8, 1.9, 0.8], 50, [-2.8, 1.7, 3.5])))
    # ---------- E: đường hang ----------
    def DG(t1, x0=0, v=2.4, **b):
        B = lambda x, z: dict(hd='dung-kiem', duong=[[0, x0 + x, 0.12, z], [t1, x0 + x + v * t1, 0.12, z]], lech=0)
        return dict(tdd=TDD(B(0, -0.62), **b.get('tdd', {})), vl=VL(B(-1.0, 0.55), **b.get('vl', dict(bieucam_co=LANH))), qn=QN(B(-2.5, -0.45), **b.get('qn', {})))
    def TR(x, z, y, nx, t1, v=2.4, fov=54): return dict(vi=[x, y, z], nhin=[nx, 1.15, -0.05], fov=fov, den=dict(vi=[round(x + v * t1, 2), y, z], nhin=[round(nx + v * t1, 2), 1.15, -0.05], fov=fov))
    d = G['s35']['dai']; nv('s35', **DG(d)); cat('s35', (0, TR(3.2, 0.35, 1.5, -1, 2.9)), (2.9, dict(NG('vl', -18, 1.9, 42))))
    T_ = [2.5, -0.25]; VH, QH = [0.35, 0.4], [-0.95, -0.4]
    H36 = lambda **k: dict(dict(tdd=TDD(dung(T_, -95)), vl=VL(dung(VH, 88), bieucam_co=LANH, nhin=[[0, 'nv:tdd']]), qn=QN(dung(QH, 84), nhin=[[0, 'nv:tdd']])), **k)
    CQ = [T_[0] - 0.5, 1.3, T_[1]]; nv('s36', tdd=TDD(dung(T_, 90)), vl=VL(dung(VH, 90), nhin=[[0, CQ]], bieucam=[[0, LANH], [2.9, {'nhiu-may': 0.6, 'surprised': 0.3}]]), qn=QN(dung(QH, 84)))
    hu('s36', *[dict(loai='qua-cau', vi=[CQ[0] - 0.27, 1.6, CQ[2] + z], mau=[1, 0.12, 0.08], r=0.022, tu=1.3) for z in (-0.07, 0.07)], dict(loai='khoi', vi=[CQ[0] - 0.1, 0.5, CQ[2]], cao=1.4, n=16, co=0.35, a=0.3, mau=[0.3, 0.2, 0.42]), dict(loai='hat-linh', tam=[CQ[0], 0.9, CQ[2]], r=0.5, cao=1.0, n=26, mau='tim', tu=0.6)); cat('s36', (0, canh([0.75, 1.55, 0.95], [1.95, 1.25, -0.25], 46, [1.0, 1.55, 0.75])), (2.9, M('vl', -26, 1.0)))
    nv('s37', **H36(tdd=TDD(dung(T_, -95), tt(T_, -95, 0.6, handL=[0.36, 1.25, 0.02], fingL='palm', handR=[-0.22, 0.9, 0.12]), tt(T_, -95, 3.0, handR=[-0.14, 1.1, 0.3], fingR='palm', handL=[0.22, 0.88, 0.08]), tt(T_, -95, 6.2, handR=[-0.12, 1.2, 0.2], fingR='fist', handL=[0.2, 0.95, 0.2], spine=[0.1, 0, 0]), bieucam_co=dict(happy=0.5), nhin=[[0, 'nv:vl']]))); QV = canh([-1.1, 1.75, 1.25], [2.3, 1.2, -0.3], 48, [-1.0, 1.75, 1.2])
    ke('s37', M('tdd', 24, 1.1, 34), QV, M('tdd', 16, 1.0, 32)); hu('s37')
    nv('s38', **H36()); cat('s38', (0, M('vl', -26, 1.0)), (2.3, M('tdd', 24, 1.1, 34))); s['s38']['nv']['tdd']['bieucam'] = [[0, dict(happy=0.4)], [2.4, dict(happy=0, surprised=0.8)]]
    nv('s39', **H36(tdd=TDD(dung(T_, -95), tt(T_, -95, 8.2, spine=[0.2, 0, 0], head=[-0.1, 0.2, 0], handR=[-0.1, 1.1, 0.34], fingR='chi'), bieucam=[[0, dict(surprised=0.7)], [5.0, dict(surprised=0.3, happy=0.3)]], nhin=[[0, 'nv:vl'], [7.9, 'nv:qn']]))); cat('s39', (0, M('tdd', 24, 1.1, 34)), (ngat('s39', 4.1), M('vl', -26, 1.0)), (8.0, QV), (9.9, M('qn', 20, 1.1, 33)))
    nv('s40', **H36(tdd=TDD(dung(T_, -95), tt([T_[0] - 0.5, T_[1]], -95, 1.0, spine=[0.25, 0, 0], head=[0, 0.25, 0], handR=[-0.1, 1.15, 0.36], fingR='palm'), bieucam_co=dict(surprised=0.5, happy=0.5), nhin=[[0, 'nv:qn']]))); ke('s40', M('tdd', 22, 1.1, 34), M('qn', 20, 1.1, 33), QV)
    nv('s41', **H36(qn=QN(dung(QH, 84), tt(QH, 84, 0.4, handR=[-0.24, 1.3, 0.45], handL=[0.24, 1.3, 0.45], fingR='palm', fingL='palm', spine=[0.15, 0, 0]), bieucam=[[0.4, dict(angry=0.8, aa=0.7)]], nhin=[[0, 'nv:tdd']]))); cat('s41', (0, NG('qn', 16, 1.5, 42, 0.1, 0.08)), (2.2, M('qn', 18, 0.95, 33)))
    nv('s42', **H36(tdd=TDD(dung(T_, -95), tt([T_[0] + 0.25, T_[1]], -95, 0.25, spine=[-0.15, 0, 0], handR=[-0.3, 1.2, 0.3], handL=[0.3, 1.2, 0.3], fingR='palm', fingL='palm'), bieucam_co=dict(surprised=1)))); cat('s42', (0, NG('tdd', 24, 1.5, 42, 0.1, 0.06)), (1.9, M('tdd', 18, 1.0, 33)))
    d = G['s43']['dai']; nv('s43', **DG(d, v=2.0, tdd=dict(bieucam_co=dict(happy=0.7)), vl=dict(bieucam_co={'nhiu-may': 0.6, 'lanh-lung': 0.3}))); tt_ = [0, ngat('s43', 4.0), ngat('s43', 8.0), 12.0]
    cat('s43', (0, TR(3.2, 0.35, 1.5, -1, tt_[1], 2.0)), (tt_[1], M('tdd', -34, 1.15, 34)), (tt_[2], dict(TR(-4.4 + 2.0 * tt_[2], 0.5, 1.9, 1 + 2.0 * tt_[2], 12.0 - tt_[2], 2.0))), (12.0, M('vl', -24, 1.05)))
    B = lambda P: dict(hd='dung-kiem', duong=P, lech=0); nv('s44', tdd=TDD(B([[0, 11, 0.12, -0.6], [3.2, 14.6, 0.12, -0.6]]), nhin=[[1.2, 'nv:vl']], bieucam_co=dict(surprised=0.8)), vl=VL(B([[0, 9.6, 0.12, 0.55], [0.9, 10.6, 0.12, 0.55], [1.9, 18.5, 0.5, 0.2]])), qn=QN(B([[0, 8.2, 0.12, -0.3], [1.0, 9.2, 0.12, 0.3], [2.1, 18.5, 0.5, 0.0]]))); cat('s44', (0, canh([7.2, 1.7, 0.9], [14, 1.0, -0.2], 52, [8.0, 1.7, 0.9])))
    # ---------- F: Mộc Nhũng ----------
    V5_ = [-2.3, 0.5]; CG, C = [2, -1], 3.2; MN = lambda *h, **k: dict(dict(ma='moc-nhung', hd=list(h) or [dict(hd='toa-thien', vi=CG, huong=-82, cao=C)], nhin=[[0, [V5_[0], 3.95, V5_[1]]]]), **k); MND = lambda *h: dung(CG, -76, cao=C)
    V5, Q5, T5 = [-2.3, 0.5], [-3.3, -0.3], [-1.6, 1.5]; NHM = [[0, 'nv:mn']]
    CAU = [[2 + 4.5 * math.cos(i * 1.5708 + 0.5), 3.7, -1 + 4.5 * math.sin(i * 1.5708 + 0.5)] for i in range(4)]
    KHI = [dict(loai='phun-khi', tu_vi=[c[0], 3.7, c[2]], den_vi=[CG[0], C + 1.35, CG[1]], tu=0.4 + i * 0.25, mau=[0.35, 0.65, 1.0], day=0.02) for i, c in enumerate(CAU)]
    nv('s45', mn=MN(bieucam_co=dict(blink=1), nhin=[])); cat('s45', (0, canh([-7.0, 2.2, 6.2], [2, 2.9, -1], 54, [-5.6, 2.4, 5.2])))
    nv('s46', mn=MN(bieucam_co=dict(blink=1), nhin=[])); hu('s46', *KHI); cat('s46', (0, canh([-2.2, 5.6, 3.2], [2, 3.9, -1], 46, [-1.7, 5.4, 2.8])), (3.0, NG('mn', -24, 1.7, 40)))
    nv('s47', mn=MN(bieucam=[[0, dict(blink=1)], [0.4, dict(blink=0, angry=0.4)]], nhin=[[0.5, [V5[0], 1.4, V5[1]]]]), vl=VL(B([[0, -9, 1, 3], [1.0, V5[0], 0, V5[1]]]), dung(V5, 108, t0=1.0), bieucam_co=LANH, nhin=NHM), qn=QN(B([[0.3, -10.5, 1, 2.2], [1.4, Q5[0], 0, Q5[1]]]), dung(Q5, 100, t0=1.4))); hu('s47'); cat('s47', (0, M('mn', -24, 1.1, 33)), (1.5, canh([4.6, 5.6, -0.2], [-1.4, 1.5, 0.3], 46, [4.5, 5.5, 0.0])))
    def F(mn=None, vl=None, qn=None, tdd=None, co_t=True):
        d = dict(mn=mn or MN(), vl=vl or VL(dung(V5, 108), bieucam_co=LANH, nhin=NHM), qn=qn or QN(dung(Q5, 100), nhin=NHM))
        if co_t: d['tdd'] = tdd or TDD(dung(T5, 124), nhin=NHM)
        return d
    LENM = canh([-4.3, 1.75, 2.5], [0.9, 2.9, -0.6], 48, [-4.1, 1.75, 2.4]); XUONG = canh([3.5, 5.5, -1.9], [-1.4, 1.5, 0.35], 46, [3.4, 5.4, -1.8]); DUNGM = lambda **k: MN(MND(), **k)
    nv('s48', **F(tdd=TDD(dung(T5, 124), tt(T5, 124, 0.2, spine=[0.28, 0, 0], **CHAP), nhin=NHM))); ke('s48', NG('tdd', -26, 1.6, 40), LENM)
    nv('s49', **F(mn=MN(bieucam_co={'nhiu-may': 0.4, 'surprised': 0.2}))); cat('s49', (0, M('mn', -24, 1.1, 33)), (3.45, M('vl', -26, 1.05)))
    nv('s50', **F(mn=MN(dict(hd='toa-thien', vi=CG, huong=-82, cao=C), dung(CG, -76, cao=C, t0=0.45), khong_chop=True, bieucam_co=dict(surprised=0.9)))); cat('s50', (0, NG('mn', -24, 1.9, 42)), (ngat('s50', 3.3), XUONG), (6.7, M('vl', -26, 1.05)))
    nv('s51', **F(mn=DUNGM(bieucam=[[0, dict(surprised=0.6)], [7.0, dict(surprised=0, happy=0.7)]]))); s['s51']['nv']['mn']['hd'] += [tt(CG, -76, 7.2, cao=C, spine=[0.3, 0, 0], **CHAP)]; cat('s51', (0, M('mn', -24, 1.1, 33)), (ngat('s51', 3.8), LENM), (7.1, NG('mn', -24, 1.8, 42)), (ngat('s51', 9.8), XUONG))
    nv('s52', **F(mn=DUNGM(), vl=VL(dung(V5, 108), bieucam_co={'mim-cuoi-nhe': 0.3}, nhin=NHM))); ke('s52', M('vl', -26, 1.05), LENM)
    nv('s53', **F(mn=DUNGM(bieucam=[[0, dict(happy=0.6)], [0.5, dict(happy=0, angry=0.6)], [3.4, dict(angry=0, happy=0.6)]], nhin=[[0, [T5[0], 3.5, T5[1]]], [3.2, [V5[0], 3.95, V5[1]]]]), tdd=TDD(dung(T5, 124), tt(T5, 124, 0.9, spine=[0.3, 0, 0], **CHAP), dung(T5, -70, t0=6.0, tu_huong=124, xoay=0.5), di(T5, [-8.5, 3.6], 6.6, 10.4), bieucam=[[0.8, dict(surprised=0.5)], [5.9, dict(sad=0.7)]]))); cat('s53', (0, M('mn', -24, 1.1, 33)), (ngat('s53', 2.9), XUONG), (5.8, canh([-5.6, 1.6, 4.6], [-2.2, 1.2, 1.4], 46, [-6.2, 1.6, 5.0])))
    VC, MC = [1.42, -0.72], [2.5, -1.15]; HV, HM = 112, -68; VT = lambda *h, **k: VL(*(h or [dung(VC, HV, cao=C)]), **dict(dict(bieucam_co=LANH, nhin=NHM), **k)); MT = lambda *h, **k: MN(*(h or [dung(MC, HM, cao=C)]), **dict(dict(nhin=[[0, 'nv:vl']]), **k))
    K = lambda mn=None, vl=None: dict(mn=mn or MT(), vl=vl or VT(), qn=QN(dung(Q5, 100), nhin=NHM)); HAI = canh([0.9, 4.95, 2.1], [1.95, 4.4, -0.95], 40, [1.0, 4.95, 1.95]); RONG = canh([-3.6, 4.9, 4.6], [2.2, 3.7, -1.0], 48, [-3.2, 4.9, 4.3]); OT = canh([0.35, 5.05, 0.45], [2.4, 4.6, -1.1], 36, [0.4, 5.05, 0.5])
    nv('s54', mn=MT(bieucam_co=dict(happy=0.5)), vl=VL(dung(V5, 108), B([[0.5, V5[0], 0, V5[1]], [1.2, 0.2, 4.1, -0.3], [1.6, VC[0], C, VC[1]]]), dung(VC, HV, cao=C, t0=1.6), nhin=NHM, bieucam_co=LANH), qn=QN(dung(Q5, 100), nhin=NHM)); cat('s54', (0, RONG), (1.95, M('mn', -24, 1.0, 33)), (4.0, HAI))
    nv('s55', **K()); ke('s55', M('vl', 24, 1.0), HAI)
    NOI = lambda n, d: [dung(MC, HM, cao=C)] + [tt(MC, HM, round(0.5 + i * 2.3, 2), cao=C, **[dict(handR=[-0.22, 1.12, 0.28], fingR='palm', handL=[0.22, 0.88, 0.08]), dict(handR=[-0.1, 1.0, 0.24], handL=[0.1, 0.98, 0.24], fingR='relax', fingL='relax', head=[0.05, 0.12, 0]), dict(handL=[0.24, 1.14, 0.28], fingL='palm', handR=[-0.22, 0.88, 0.08], head=[0, -0.1, 0]), dict(handR=[-0.06, 1.2, 0.16], fingR='chi', handL=[0.1, 0.96, 0.22])][(i + n) % 4]) for i in range(int(d / 2.3))]
    nv('s56', **K(MT(*NOI(0, 12.6), bieucam_co=dict(happy=0.4)))); ke('s56', M('mn', -24, 1.0, 33), HAI, M('vl', 24, 1.0), OT)
    NGC = [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03], den=2.6)]]
    nv('s57', **K(MT(dung(MC, HM, cao=C), tt(MC, HM, 0.6, cao=C, handR=[-0.1, 1.3, 0.34], fingR='cam'), tt(MC, HM, 2.5, cao=C, handR=[-0.24, 1.5, 0.45], fingR='palm', head=[-0.2, 0, 0]), cam=NGC))); hu('s57', dict(loai='vat-bay', ten='ngoc-gian', duong=[[2.6, MC[0] - 0.45, C + 1.5, MC[1] + 0.3], [3.4, 5, C + 2.6, -6]], co=1.0), loe([MC[0] - 0.4, C + 1.35, MC[1] + 0.25], 2.2, 'lam2', 0.12)); cat('s57', (0, NG('mn', -26, 1.5, 42, 0.1, 0.05)), (2.45, HAI))
    NC = [[0.2, [CAU[0][0], 4.0, CAU[0][2]]]]; LUA = canh([1.3, 5.2, -2.2], [CAU[0][0], 3.8, CAU[0][2]], 40, [1.6, 5.1, -2.0])
    nv('s58', **K(vl=VT(nhin=NC, bieucam_co=dict(surprised=0.25)))); ke('s58', M('vl', -48, 1.05), canh([1.0, 4.3, 3.0], [CAU[0][0], 3.8, CAU[0][2]], 34, [1.5, 4.3, 2.8]))
    nv('s59', **K(MT(*NOI(1, 16), bieucam_co=dict(happy=0.6)), VT(nhin=NC + [[6.0, 'nv:mn']]))); ke('s59', M('mn', -24, 1.0, 33), LUA, HAI, M('vl', 24, 1.0), OT)
    TAY = [VC[0] + 0.44, C + 1.52, VC[1] - 0.14]; VTY = lambda **k: VT(tt(VC, HV, cao=C, handR=[0.0, 1.1, 0.34], fingR='palm', handL=[0.24, 0.84, 0.05]), **dict(dict(nhin=[[0, TAY]]), **k))
    nv('s60', **K(vl=VTY())); hu('s60', dict(loai='phun-khi', tu_vi=[CAU[1][0], 3.8, CAU[1][2]], den_vi=TAY, tu=0.4, den=1.9, mau=[0.4, 0.65, 1.0], day=0.03), dict(loai='hat-linh', tam=TAY, r=0.12, cao=0.15, n=30, mau='lam', tu=1.3, den=2.7), dict(loai='qua-cau', vi=TAY, mau=[0.55, 0.8, 1.0], r=0.045, tu=2.7), loe(TAY, 2.65, 'lam2', 0.2)); cat('s60', (0, canh([-0.9, 4.7, 1.6], [1.5, 4.3, -0.6], 42, [-0.7, 4.7, 1.5])), (1.9, canh([TAY[0] - 0.2, TAY[1] + 0.3, TAY[2] + 0.85], TAY, 36)), (3.7, M('vl', 30, 1.0)))
    nv('s61', **K(MT(*NOI(2, 9), dung(MC, HM, cao=C, t0=9.4), nhin=[[0, TAY], [1.6, 'nv:vl']], bieucam=[[0, dict(surprised=0.5)], [1.8, dict(surprised=0, happy=0.6)]]), VTY(nhin=[[0, 'nv:mn']]))); hu('s61', dict(loai='qua-cau', vi=TAY, mau=[0.55, 0.8, 1.0], r=0.045)); cat('s61', (0, M('mn', -24, 1.0, 33)), (ngat('s61', 3.9), HAI), (8.1, OT), (ngat('s61', 11.6), RONG), (ngat('s61', 15.0), M('vl', 24, 1.0)), (ngat('s61', 18.3), canh([TAY[0] - 0.2, TAY[1] + 0.3, TAY[2] + 0.85], TAY, 38)))
    # ---------- G: Dạ Tự Tại ----------
    DP = [3.5, -2.0]; BG = [3.5, 5.35, -2.0]; DTT = lambda *h, **k: dict(dict(ma='da-tu-tai', hd=list(h) or [dung(DP, -58, cao=4.3)], mau=[0.45, 0.85, 0.72], nhin=[[0, 'nv:vl']], bieucam_co={'lanh-lung': 0.7}), **k)
    for m in ('s62', 's63', 's64'): s[m]['bc']['bong'] = BG
    NHB = [[0, BG]]; nv('s62', dtt=DTT(AN, dung(DP, -58, cao=4.3, t0=2.3)), **K(MT(dung(MC, 120, cao=C, t0=0, tu_huong=HM, xoay=0.5), bieucam_co=dict(surprised=0.6), nhin=NHB), VT(nhin=NHB, bieucam_co=dict(surprised=0.4)))); hu('s62', loe(BG, 2.25, 'luc', 0.7)); cat('s62', (0, canh([-3.4, 3.6, 5.0], [2.6, 4.2, -1.3], 52, [-3.0, 3.7, 4.6])), (2.2, canh([0.3, 4.6, 1.0], [2.8, 4.9, -1.5], 48, [0.4, 4.6, 0.9]))); RUNG('s62', 2.25, 0.5)
    MQ = MT(dict(hd='quy', vi=MC, huong=130, cao=C), nhin=NHB); nv('s63', dtt=DTT(), **K(MQ, VT(khong_chop=True, nhin=NHB, bieucam_co={'surprised': 0.5, 'nhiu-may': 0.5}))); hu('s63'); cat('s63', (0, canh([5.0, 6.6, -1.4], [1.7, 4.2, -0.9], 46, [4.8, 6.5, -1.3])), (1.9, M('vl', 24, 1.0)))
    nv('s64', dtt=DTT(), **K(MT(dict(hd='quy', vi=MC, huong=130, cao=C), nhin=NHB), VT(nhin=NHB))); hu('s64'); cat('s64', (0, NG('dtt', -24, 1.9, 42)), (2.0, M('dtt', -22, 1.05, 33)))
    for x in S:
        if x['boicanh'] == 'hang-thi-am' and not x.get('nv'): x['nv'] = {}
    for m in ('s36', 's38', 's39'): s[m]['hk']['loc'] = 'brightness(0.92) saturate(0.78)'
    import luot_may; luot_may.luot(S)
