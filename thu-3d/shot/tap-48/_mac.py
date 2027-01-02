# Tập 48 — Mac dàn cảnh 02/01/2027 (_viet.py gọi sau cùng). Cột giữa: VL trái nhìn +x, Dạ Tự Tại/ Mộc Nhũng phải nhìn −x, máy bên +z. Hang sâu: DT ngồi giường đá (0,−1) nhìn +z, La Sát lơ lửng bên phải, A Ngốc trái.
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
    CHAU = ['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]; QUAN = [['quan-tai-nho', 'spine', dict(pos=[0, 0.05, -0.5], scale=0.9)]]
    NGOC = lambda **k: ['ngoc-gian', 'rightHand', dict(dict(pos=[0, 0.03, 0.03]), **k)]
    VLM, DT = 'vuong-lam-27t-truc-co', 'de-tu-thi-am'; LANH = {'lanh-lung': 0.5}; AN = dict(hd='dung', vi=[200, 200], huong=0)
    BUONG = dict(handR=[-0.24, 0.84, 0.05], handL=[0.24, 0.84, 0.05], fingR='relax', fingL='relax')
    for x in S:
        h = x.setdefault('hk', {}); x.setdefault('hu', []); h.pop('va', None); h.pop('rung', None); x['cham'] = None
        if x['boicanh'] == 'hang-thi-am': h['loc'] = {'nam-cot': 'brightness(1.08) saturate(0.68)', 'duong': 'brightness(1.08) saturate(0.84)', 'sau': 'brightness(1.1) saturate(0.74)'}[x['bc'].get('kieu')]
    RUNG = lambda ma, t, d=0.3, m=0.4: s[ma]['hk'].update(rung=[[t, d]], rung_manh=m)
    # ---------- A: trên cột giữa ----------
    CG, C = [2, -1], 3.2; VC, MC = [1.42, -0.72], [2.5, -1.15]; HV, HM = 112, -68; Q5 = [-3.3, -0.3]; DP = [3.5, -2.0]; BG = [3.5, 5.35, -2.0]
    VL = lambda *h, **k: dict(dict(ma=VLM, hd=list(h) or [dung(VC, HV, cao=C)], cam=[CHAU], bieucam_co=LANH, nhin=[[0, 'nv:dt']]), **k)
    DTT = lambda *h, **k: dict(dict(ma='da-tu-tai', hd=list(h) or [dung(MC, HM, cao=C)], nhin=[[0, 'nv:vl']], bieucam_co={'lanh-lung': 0.4}), **k)
    BONG = lambda *h, **k: DTT(*(h or [dung(DP, -58, cao=4.3)]), **dict(dict(mau=[0.45, 0.85, 0.72]), **k))
    QN = lambda *h, **k: dict(dict(ma='lam-phu-quai-nhan', hd=list(h) or [dung(Q5, 100)], cam=[], nhin=[[0, [1.9, 4.6, -1]]]), **k)
    MN = lambda *h, **k: dict(dict(ma='moc-nhung', hd=list(h) or [dung(MC, HM, cao=C)], nhin=[[0, 'nv:vl']]), **k)
    TAYN = [dict(handR=[-0.2, 0.96, 0.24], fingR='palm', handL=[0.24, 0.84, 0.05], fingL='relax'), BUONG, dict(handR=[-0.1, 1.0, 0.28], handL=[0.1, 0.98, 0.26], fingR='relax', fingL='relax'), dict(handL=[0.2, 0.95, 0.24], fingL='palm', handR=[-0.24, 0.84, 0.05], fingR='relax')]
    def noi(vi, h, dai, cao=None, nhip=2.6, dau=0.06): return [tt(vi, h, round(0.3 + i * nhip, 2) if i else None, cao, head=[dau * (i % 2), 0.1 * (-1) ** i, 0], **TAYN[i % 4]) for i in range(max(1, int(dai / nhip)))]
    DG = lambda ma: G[ma]['dai']
    HAI = canh([0.9, 4.95, 2.1], [1.95, 4.4, -0.95], 40, [1.0, 4.95, 1.95]); RONG = canh([-3.6, 4.9, 4.6], [2.2, 3.7, -1.0], 48, [-3.2, 4.9, 4.3]); RONGB = canh([-5.4, 1.5, 3.6], [1.2, 3.4, -0.9], 50, [-5.0, 1.5, 3.3])
    OT = canh([0.35, 5.05, 0.45], [2.4, 4.6, -1.1], 36, [0.4, 5.05, 0.5]); OTV = canh([3.72, 5.0, -0.45], [1.55, 4.55, -0.72], 36, [3.66, 5.0, -0.42]); THAP = canh([0.9, 3.5, 1.5], [2.05, 4.55, -0.95], 46, [1.05, 3.5, 1.4])
    dt = lambda g=28, xa=1.1: M('dt', g, xa, 32); vl = lambda g=-28, xa=1.05: M('vl', g, xa, 32); mn = lambda g=28, xa=1.1: M('mn', g, xa, 32)
    K = lambda **k: dict(dict(vl=VL(), dt=DTT(), qn=QN()), **k)
    for m in ('s01', 's03', 's04', 's05'): s[m]['bc']['bong'] = BG
    KMC = [2.15, -0.35]; MQ = lambda: MN(dict(hd='quy', vi=MC, huong=130, cao=C), nhin=[[0, BG]])
    nv('s01', dt=BONG(), vl=VL(nhin=[[0, BG]]), mn=MQ()); cat('s01', (0, canh([-3.4, 3.6, 5.0], [2.6, 4.2, -1.3], 52, [-3.0, 3.7, 4.6])), (ngat('s01', 3.6), NG('dt', -24, 1.9, 42)))
    s['s01']['hk']['loc'] = 'sepia(0.35) brightness(1.0) saturate(0.7)'
    cat('s02', (0, canh([-2.2, 1.2, 3.4], [0.2, 0.9, -1], 52, [-1.6, 1.2, 3.0])))
    nv('s03', dt=BONG(), vl=VL(nhin=[[0, BG]], bieucam_co=dict(surprised=0.4)), mn=MQ(), qn=QN()); cat('s03', (0, RONGB), (2.0, canh([5.0, 6.6, -1.4], [1.7, 4.2, -0.9], 46, [4.8, 6.5, -1.3]))); RUNG('s03', 0.3, 0.4)
    CHAP = dict(handR=[-0.04, 0.98, 0.26], handL=[0.04, 0.98, 0.26], fingR='om', fingL='om')
    nv('s04', dt=BONG(), mn=MQ(), vl=VL(dung(VC, HV, cao=C), tt(VC, HV, 0.2, C, spine=[0.22, 0, 0], head=[0.1, 0, 0], **CHAP), nhin=[[0, BG]])); cat('s04', (0, NG('vl', -30, 1.7, 40)))
    XV = [2.55, -1.2]; nv('s05', dt=BONG(dict(hd='dung', vi=DP, huong=-58, tay='buong', cao=4.3), dict(hd='dung-kiem', duong=[[0.5, DP[0], 4.3, DP[1]], [2.2, XV[0], C, XV[1]]], t0=0.5, lech=-64), dung(XV, HM, cao=C, t0=2.2)), vl=VL(), mn=MN(dict(hd='quy', vi=KMC, huong=150, cao=C), nhin=[[0, 'nv:dt']]))
    hu('s05', loe([XV[0], C + 1, XV[1]], 2.15, 'luc', 0.25)); cat('s05', (0, canh([0.2, 4.4, 2.2], [2.9, 4.9, -1.5], 50, [0.4, 4.6, 2.0])), (2.5, M('dt', 26, 1.15, 33)))
    nv('s06', **K(mn=MN(dict(hd='quy', vi=KMC, huong=150, cao=C), dung(KMC, 150, cao=C, t0=1.1), dict(hd='dung-kiem', duong=[[1.5, KMC[0], C, KMC[1]], [3.0, -7, 1.0, 3]], t0=1.5, lech=-60), nhin=[[0, 'nv:dt']]))); cat('s06', (0, M('dt', 26, 1.15, 33)), (1.3, RONG))
    nv('s07', **K(dt=DTT(dung(MC, HM, cao=C), tt(MC, HM, 0.4, C, handR=[-0.34, 1.3, 0.28], fingR='palm', handL=[0.24, 0.84, 0.05]), dung(MC, HM, cao=C, t0=2.2)))); hu('s07', dict(loai='man-sang', vi=[CG[0], C, CG[1]], r=2.4, tu=0.8, den=3.9, mau=0x80a8c8)); cat('s07', (0, THAP), (1.5, RONG))
    nv('s08', **K(dt=DTT(*noi(MC, HM, DG('s08'), C), bieucam_co=dict(sad=0.25)))); hu('s08'); ke('s08', OT, dt(), vl(), HAI)
    nv('s09', **K(vl=VL(khong_chop=True, bieucam=[[0, {'nhiu-may': 0.4}], [5, LANH]]))); hu('s09'); ke('s09', vl(-26, 1.0), OTV)
    KE = [tt(VC, HV, round(0.5 + i * 1.3, 2), C, **p) for i, p in enumerate([TAYN[0], TAYN[3], TAYN[0]])]
    nv('s10', **K(vl=VL(dung(VC, HV, cao=C), *KE), dt=DTT(bieucam_co=dict(sad=0.3, surprised=0.2)))); hu('s10', *[dict(loai='qua-cau', duong=[[0.3 + i * 0.5, VC[0] + 0.3, C + 1.3, VC[1] + 0.3], [4.8, CG[0] - 0.7 + i * 0.35, C + 2.1 + 0.25 * (i % 2), CG[1] + 0.1]], r=0.05, mau=m, tu=0.3 + i * 0.5) for i, m in enumerate([[0.4, 0.7, 1], [0.95, 0.8, 0.4], [0.7, 0.5, 1], [0.4, 0.9, 0.7]])]); cat('s10', (0, HAI), (2.6, OTV))
    NHAM = lambda **k: DTT(**dict(dict(bieucam=[[0, dict(blink=1, sad=0.35)], [6.5, dict(blink=0, sad=0.35)], [14, dict(blink=1, sad=0.45)], [18.5, {'blink': 0, 'nhiu-may': 0.5}]]), **k))
    nv('s11', **K(dt=NHAM(hd=[dung(MC, HM, cao=C)] + [tt(MC, HM, t, C, **p) for t, p in ((6.4, dict(head=[0.12, 0, 0], **BUONG)), (11.5, dict(head=[-0.12, 0.15, 0], **BUONG)), (17.5, dict(head=[0.05, -0.1, 0], **BUONG)))]))); hu('s11')
    ke('s11', dt(26, 1.05), HAI, OTV, dt(40, 1.2), THAP, dt(20, 0.95))
    nv('s12', **K(dt=DTT(nhin=[[0, 'nv:vl']], bieucam=[[0, dict(surprised=0.3)], [8.5, dict(happy=0.35)]]), vl=VL(khong_chop=True))); hu('s12', dict(loai='than-thuc', vi=[VC[0], C + 1.2, VC[1]], r=0.9, tu=0.3)); ke('s12', OTV, dt(24, 1.05), HAI, dt(36, 1.15))
    nv('s13', **K(dt=DTT(nhin=[[0, 'nv:qn']]))); hu('s13', dict(loai='than-thuc', vi=[Q5[0], 1.2, Q5[1]], r=0.9, tu=0.3)); cat('s13', (0, canh([3.4, 5.7, -2.7], [-2.6, 1.3, -0.2], 46, [3.2, 5.6, -2.6])), (2.4, NG('qn', 24, 1.7, 40)))
    nv('s14', **K(dt=DTT(nhin=[[0, 'nv:qn'], [2.6, 'nv:vl']]))); hu('s14'); cat('s14', (0, dt(28)), (ngat('s14', 2.4), NG('qn', -24, 1.8, 42)))
    nv('s15', **K(dt=DTT(*noi(MC, HM, DG('s15'), C)))); hu('s15'); ke('s15', HAI, dt(), vl(), OT)
    nv('s16', **K(vl=VL(dung(VC, HV, cao=C), tt(VC, HV, 0.3, C, spine=[0.25, 0, 0], head=[0.1, 0, 0], **CHAP)))); hu('s16'); cat('s16', (0, M('vl', -30, 1.5, 36, -0.16)))
    nv('s17', **K(dt=DTT(*noi(MC, HM, DG('s17'), C), bieucam_co=dict(happy=0.25)))); hu('s17'); ke('s17', dt(26), OTV, THAP); s['s17']['chu'][0].update(tu=8.0, den=10.2)
    nv('s18', **K(dt=DTT(tt(MC, HM, None, C, handR=[-0.3, 1.18, 0.42], fingR='chi', handL=[0.24, 0.84, 0.05], fingL='relax'), *noi(MC, HM, 7.5, C)[1:], nhin=[[0, 'nv:qn'], [2.0, 'nv:vl']], bieucam=[[2, dict(happy=0.35)]]), vl=VL(bieucam=[[1.4, dict(sad=0.25)]]))); hu('s18'); ke('s18', RONG, dt(28), vl())
    TAYV = [VC[0] + 0.3, C + 1.15, VC[1] + 0.05]; VN = dict(handR=[-0.06, 0.98, 0.24], fingR='cam', handL=[0.24, 0.84, 0.05], fingL='relax')
    nv('s19', vl=VL(dung(VC, HV, cao=C), tt(VC, HV, 1.0, C, **VN), cam=[CHAU, NGOC(tu=1.3)], nhin=[[0, 'nv:dt'], [2.4, [Q5[0], 1.2, Q5[1]]]], bieucam=[[2.4, dict(surprised=0.5, sad=0.2)]]), dt=DTT(dung(MC, HM, cao=C), tt(MC, HM, 0.2, C, handR=[-0.2, 1.2, 0.45], fingR='palm'), dict(hd='dung-kiem', duong=[[1.9, MC[0], C, MC[1]], [2.3, Q5[0] + 0.6, 0.1, Q5[1] + 0.2]], t0=1.9, lech=-90), dict(AN, t0=2.9)), qn=QN(dung(Q5, 100), dict(AN, t0=2.9), bieucam=[[1.4, dict(surprised=0.9, aa=0.7)]]))
    hu('s19', dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.6, MC[0] - 0.35, C + 1.25, MC[1] + 0.2], [1.3, *TAYV]], co=1.0, mau=[0.15, 0.3, 0.75], den=1.3), loe([Q5[0] + 0.3, 1.1, Q5[1]], 2.85, 'lam2', 0.6)); cat('s19', (0, HAI), (1.5, canh([-6.4, 2.3, 3.6], [-0.9, 2.5, -0.6], 54, [-6.1, 2.3, 3.4])))
    DOC = tt(VC, HV, None, C, head=[0.14, 0, 0], **VN); VLN = lambda *h, **k: VL(*(h or [DOC]), **dict(dict(cam=[CHAU, NGOC()], nhin=[[0, 'nv:mn']]), **k))
    nv('s20', vl=VLN(nhin=[[4.2, [3.5, 4.3, -1.5]]], bieucam=[[0, {'nhiu-may': 0.35}], [5.7, dict(happy=0.25)]])); hu('s20', dict(loai='hat-linh', tam=TAYV, r=0.18, cao=0.2, n=14, mau='lam')); ke('s20', canh([2.6, 4.7, 0.9], [1.55, 4.4, -0.72], 38, [2.5, 4.7, 0.75]), M('vl', 4, 1.0, 32, cao=-0.08))
    nv('s21', vl=VLN(nhin=[[0.8, 'nv:mn']]), mn=MN(dict(hd='dung-kiem', duong=[[0, -5, 1.2, 4], [1.2, MC[0], C, MC[1]]], lech=-120), dung(MC, HM, cao=C, t0=1.2), dict(hd='quy', vi=MC, huong=HM, cao=C, t0=2.4, lay=2.9), bieucam=[[1.6, dict(surprised=0.8)]])); cat('s21', (0, RONG), (1.5, mn(26, 1.25)), (2.6, HAI))
    nv('s22', vl=VLN(tt(VC, HV, None, C, spine=[0.15, 0, 0], handL=[0.16, 0.95, 0.28], fingL='palm', handR=[-0.1, 0.95, 0.22], fingR='cam'), bieucam_co=dict(happy=0.25)), mn=MN(dict(hd='quy', vi=MC, huong=HM, cao=C), dung(MC, HM, cao=C, t0=1.6))); ke('s22', HAI, vl(-28))
    MNN = lambda *h, **k: MN(*(h or [dung(MC, HM, cao=C), tt(MC, HM, 8.2, C, handR=[-0.08, 1.0, 0.25], fingR='cam', handL=[0.24, 0.84, 0.05], fingL='relax', head=[0.15, 0, 0])]), **dict(dict(cam=[['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03], tu=8.2)]], bieucam_co=dict(happy=0.2, sad=0.2)), **k))
    nv('s23', vl=VLN(tt(VC, HV, None, C, **BUONG), cam=[CHAU], khong_chop=True), mn=MNN()); hu('s23'); ke('s23', mn(28), OT, vl(-28), canh([1.3, 4.75, 0.9], [2.35, 4.4, -1.05], 38, [1.4, 4.75, 0.75]), mn(38, 1.2), HAI)
    for c in s['s23'].get('chu', []): c.update(tu=14.5, den=20.8)
    hu('s23b', *[dict(loai='vat', ten='ngoc-gian', vi=[-0.9 + i * 0.6, 1.42, 0], co=3.2, mau=m, rot=[0, 0.3, 0.12]) for i, m in enumerate([[0.25, 0.85, 0.45], [0.12, 0.25, 0.8], [0.5, 0.78, 1.0], [0.95, 0.95, 0.92]])], *[dict(loai='hat-linh', tam=[-0.9 + i * 0.6, 1.5, 0], r=0.18, cao=0.3, n=12, mau=m) for i, m in enumerate(['luc', 'lam', 'lam2', 'trang'])]); cat('s23b', (0, canh([0.25, 1.55, 2.3], [0, 1.5, 0], 44, [0.0, 1.55, 2.0])))
    DINH = [CG[0] + 0.3, C + 2.3, CG[1] + 0.5]
    nv('s24', vl=VL(nhin=[[0.4, DINH]]), mn=MN(nhin=[[0.4, DINH]], bieucam_co=dict(surprised=0.2))); cat('s24', (0, canh([-3.6, 3.6, 5.4], [2, 4.2, -1], 54, [-3.3, 3.7, 5.0])), (2.0, HAI))
    for h in s['s24']['hu']:
        if 'den_vi' in h: h['den_vi'] = DINH
        if 'tam' in h: h['tam'] = DINH
    TM = [MC[0] - 0.5, C + 1.3, MC[1] + 0.3]
    nv('s25', vl=VL(nhin=[[0, 'nv:mn']]), mn=MN(dung(MC, HM, cao=C), tt(MC, HM, 0.3, C, handR=[-0.22, 1.2, 0.42], fingR='chi', handL=[0.24, 0.84, 0.05]), nhin=[[0, DINH]], bieucam=[[2.2, dict(blink=1)]])); hu('s25', dict(loai='phun-khi', tu_vi=DINH, den_vi=TM, tu=0.6, den=2.4, mau=[0.3, 0.9, 0.6], day=0.025), dict(loai='hat-linh', tam=TM, r=0.15, cao=0.15, n=20, mau='luc', tu=1.6)); cat('s25', (0, HAI), (1.8, mn(30, 1.15)))
    nv('s26', vl=VL(nhin=[[0, 'nv:mn']]), mn=MN(tt(MC, HM, None, C, **BUONG), tt(MC, HM, 1.4, C, spine=[0.12, 0, 0], **TAYN[2]), tt(MC, HM, 5.4, C, spine=[0.1, 0, 0], handR=[-0.5, 1.1, 0.2], fingR='palm', handL=[0.24, 0.84, 0.05]), bieucam=[[0, dict(blink=1)], [1.2, dict(blink=0, happy=0.4)]])); ke('s26', mn(28), OT, HAI)
    # ---------- B: đường hang + chế độ ----------
    BAYN = lambda x0, x1, z, t1, lech=90: dict(hd='dung-kiem', duong=[[0, x0, 0.35, z], [t1, x1, 0.35, z]], lech=lech)
    nv('s27', mn=MN(BAYN(0, 11, -0.45, 7.2), nhin=[[1, 'nv:vl'], [4, [30, 1.5, 0]]]), vl=VL(BAYN(-0.5, 10.5, 0.5, 7.2), nhin=[[0, 'nv:mn']])); t7 = ngat('s27', 3.5); X7 = 11 * t7 / 7.2
    cat('s27', (0, canh([3.2, 1.75, 0.1], [-0.3, 1.3, 0], 50, [3.0 + X7, 1.75, 0.1], [-0.3 + X7, 1.3, 0])), (t7, canh([X7 - 2.6, 2.1, 0.7], [X7 + 1.5, 1.2, 0], 52, [8.0, 2.1, 0.7], [12.4, 1.2, 0])))
    PH = lambda i: dict(ma=DT, hd=[dict(hd='toa-thien', vi=[i * 2.5, -0.95], huong=0)], cam=QUAN, bieucam_co=dict(blink=1), co=[1, 0.95, 1.04, 0.97, 1.02][i], **({} if i in (0, 3) else dict(mau=[[1, 1, 1], [0.78, 0.8, 0.95], [0.95, 0.85, 0.85], [1, 1, 1], [0.85, 0.95, 0.88]][i])))
    nv('s28', **{f'd{i}': PH(i) for i in range(5)}); MHL = 'sepia(0.35) brightness(1.05) saturate(0.85)'; s['s28']['hk']['loc'] = MHL; ke('s28', canh([-2.2, 1.5, 0.9], [5, 0.8, -0.8], 52, [-0.8, 1.5, 0.9]), M('d1', 24, 1.3, 36), canh([11.6, 0.6, 0.8], [4, 0.9, -0.9], 50, [10.8, 0.6, 0.8]))
    # ba tông ma đạo + Thi Âm: bốn góc sân phế tích thay nền đen
    a29 = G['s29a']; T29 = [ngat('s29a', x) for x in (3.6, 6.0, 7.6, 9.6)]
    s['s29a'].update(boicanh='phe-tich', gio='dem', bc=dict(han=0.3)); P29 = [[0, 0], [14, 0], [-14, 0], [0, 9]]
    nv('s29a', a=dict(ma='su-huynh-thien-dao', hd=[dung([-0.5, 0], 10), tt([-0.5, 0], 10, 0.8, handR=[-0.4, 1.35, 0.3], fingR='palm', handL=[0.4, 1.35, 0.3], fingL='palm')], bieucam_co=dict(angry=0.6)), b=dict(ma='nu-de-tu-hop-hoan', hd=[tt([14.4, 0], -12, None, head=[0.05, 0.2, 0.1], handR=[-0.1, 1.28, 0.2], fingR='relax', handL=[0.22, 0.95, 0.12])], bieucam_co=dict(happy=0.5)), c=dict(ma='de-tu-vo-phong', hd=[tt([-14.3, 0], 14, None, spine=[0.1, 0.2, 0], footR=[-0.3, 0.02, -0.2], footL=[0.25, 0.02, 0.25], handR=[-0.45, 1.25, 0.35], handL=[0.3, 1.0, 0.2])], cam=[['phi-kiem', 'rightHand', dict(pos=[0, 0.02, 0.02])]], bieucam_co=dict(angry=0.8)), d=dict(ma=DT, hd=[dict(hd='toa-thien', vi=[0.5, 9], huong=0)], cam=QUAN, bieucam_co=dict(blink=1)), e=dict(ma=DT, hd=[dict(hd='toa-thien', vi=[-1.4, 7.6], huong=0)], cam=QUAN, mau=[0.8, 0.82, 0.95], bieucam_co=dict(blink=1)), f=dict(ma=DT, hd=[dict(hd='toa-thien', vi=[2.3, 7.7], huong=0)], cam=QUAN, mau=[0.9, 0.85, 0.85], bieucam_co=dict(blink=1)))
    hu('s29a', dict(loai='hao-quang', nv='a', tu=0.6, mau='do'), dict(loai='hat-linh', tam=[-0.5, 1.2, 0], r=1.2, cao=2.2, n=70, mau='do'), dict(loai='hat-linh', tam=[14.4, 1.2, 0], r=1.3, cao=2, n=60, mau='tim'), dict(loai='khoi', vi=[14.4, 0.3, -0.8], cao=1.6, n=14, co=1.4, a=0.12, gio=0.5, mau=[0.75, 0.35, 0.55]), *[dict(loai='kiem-khi', a=[-16.3, 1.5 + 0.4 * i, 0.5], b=[-12.3, 1.9 - 0.4 * i, 0.5], tu=T29[2] + 0.3 + i * 0.5, mau='trang') for i in range(3)])
    s['s29a']['hk']['loc'] = 'brightness(1.3) saturate(0.78) sepia(0.2)'; cat('s29a', (0, canh([-2.9, 1.3, 11.3], [0.5, 0.85, 8.3], 48, [-2.5, 1.3, 11.5])), (T29[0], NG('a', -18, 2.3, 42)), (T29[1], NG('b', 22, 2.2, 42)), (T29[2], NG('c', -24, 2.3, 42)), (T29[3], canh([1.0, 1.2, 12.6], [0.2, 0.9, 8.4], 46, [0.8, 1.2, 12.0])))
    s['s29a']['cat'] = None; s['s29a'].pop('cat'); s['s29a']['chu'] = [dict(text=x, kieu='goc', tu=T29[i] + 0.1, den=T29[i + 1] - 0.1) for i, x in enumerate(['Thiên Đạo Môn', 'Hợp Hoan Tông', 'Vô Phong Cốc'])]
    S[:] = [x for x in S if x['ma'] not in ('s29b', 's29c')]
    # lễ luyện thi khôi: quan tài mở, người bị luyện quỳ, đồng môn xem
    HX = [[-3.3 + i * 1.3, 3.4 + 0.5 * (i % 2)] for i in range(6)]; MX = [None, [0.78, 0.8, 0.95], [0.95, 0.85, 0.85], None, [0.85, 0.95, 0.88], [0.8, 0.8, 0.9]]
    XEM = lambda nh: {f'x{i}': dict(ma=DT, hd=[dung(HX[i], 180 + [16, 9, 3, -3, -9, -15][i])], co=[1, 0.96, 1.03, 0.98, 1.04, 0.95][i], nhin=[[0, nh]], bieucam_co=[dict(sad=0.5, surprised=0.3), dict(surprised=0.6), {'nhiu-may': 0.5}][i % 3], **(dict(mau=MX[i]) if MX[i] else {})) for i in range(6)}
    s['s30']['bc'] = dict(han=0.5, quan_tai=dict(vi=[0, -1.4], mo=-3)); nv('s30', bi=dict(ma=DT, hd=[dict(hd='quy', vi=[0, 0.3], huong=0)], bieucam_co=dict(sad=0.9, surprised=0.3)), k1=dict(ma='thi-khoi-a-moc', hd=[dung([-1.3, -0.3], 30)], bieucam_co={'lanh-lung': 0.8}), k2=dict(ma='thi-khoi-long-den', hd=[dung([1.35, -0.3], -30)], bieucam_co={'lanh-lung': 0.8}), **XEM([0, 0.9, 0.2])); hu('s30', dict(loai='hat-linh', tam=[0, 0.8, 0.1], r=1.0, cao=1.2, n=40, mau='tim'))
    MHD = 'brightness(1.28) saturate(0.78) sepia(0.22)'; s['s30']['hk']['loc'] = MHD; ke('s30', canh([-2.6, 2.3, 6.6], [0.2, 0.9, 0], 48, [-2.1, 2.2, 6.2]), M('bi', -24, 1.15, 34), canh([2.3, 0.7, 2.6], [-0.2, 1.1, -0.4], 48, [2.0, 0.7, 2.5]), canh([-2.4, 1.5, 1.3], [0.9, 1.35, 3.9], 46, [-1.9, 1.5, 1.2]), M('x3', 24, 1.1, 34), canh([0.2, 3.6, 7.2], [0, 0.7, 0], 50, [0.2, 4.1, 7.8]))
    for i, c in enumerate(s['s30']['chu']): c.update(tu=[4.6, 6.8, 9.0][i], den=[6.6, 8.8, 11.0][i])
    nv('s31', a=dict(ma=DT, hd=[di([-3.2, 1.3], [-0.75, 0.5], 0, 2.4), dung([-0.75, 0.5], 92, t0=2.4), tt([-0.75, 0.5], 92, 4.2, handR=[-0.1, 1.05, 0.5], fingR='nam', spine=[0.15, 0, 0])], bieucam_co={'lanh-lung': 0.6}), b=dict(ma='dan-lang-1', hd=[dung([0.45, 0.45], -88), tt([0.45, 0.45], -88, 4.4, spine=[-0.15, 0, 0], handR=[-0.25, 1.15, 0.3], handL=[0.25, 1.15, 0.3], fingR='palm', fingL='palm')], co=0.85, nhin=[[0, 'nv:a']], bieucam=[[2.6, dict(surprised=0.8, sad=0.2)]])); s['s31']['hk']['loc'] = 'brightness(1.5) saturate(0.7) sepia(0.25)'; ke('s31', canh([-0.1, 1.5, 4.2], [-0.5, 1.05, 0.4], 44, [-0.1, 1.5, 3.6]), M('b', 30, 1.15, 34))
    # hồn phách phong trong ngọc giản
    NG32 = [[2.2 + i * 0.35, 0.95 + i * 0.3, -0.5] for i in range(4)]; M32 = [[0.95, 0.95, 0.92], [0.5, 0.78, 1.0], [0.12, 0.25, 0.8], [0.25, 0.85, 0.45]]; T32 = ngat('s32', 5.8)
    nv('s32', a=dict(ma=DT, hd=[dict(hd='quy', vi=[0, 0], huong=60)], nhin=[[0, [0.8, 1.2, 0.4]]], bieucam_co=dict(sad=0.6, surprised=0.2))); hu('s32', dict(loai='phun-khi', tu_vi=[0.08, 1.15, 0.05], den_vi=[0.75, 1.15, 0.42], tu=0.8, den=4.6, mau=[0.9, 0.95, 1], day=0.015), dict(loai='vat', ten='ngoc-gian', vi=[0.75, 1.15, 0.42], co=1.6, mau=[0.95, 0.95, 0.92]), *[dict(loai='vat', ten='ngoc-gian', vi=p, co=2.4, mau=m) for p, m in zip(NG32, M32)], *[dict(loai='hat-linh', tam=p, r=0.14, cao=0.2, n=10, mau=m) for p, m in zip(NG32, ['trang', 'lam2', 'lam', 'luc'])])
    s['s32']['hk']['loc'] = MHL; ke('s32', canh([1.3, 1.25, 1.5], [0.25, 0.95, 0.1], 42, [1.2, 1.25, 1.3]), M('a', -26, 1.0, 34), canh([2.4, 1.3, 1.5], [2.75, 1.42, -0.5], 42, [2.6, 1.5, 1.2]), canh([4.4, 1.5, 0.9], [0.8, 1.0, -0.1], 50, [4.1, 1.5, 0.9]))
    V3, M3 = [0.35, 0.35], [1.75, -0.15]; nv('s33', mn=MN(*noi(M3, -75, 12)), vl=VL(dung(V3, 108), nhin=[[0, 'nv:mn']], khong_chop=True)); ke('s33', canh([0.2, 1.65, 1.35], [1.25, 1.35, 0], 50, [0.35, 1.65, 1.3]), M('mn', 24, 1.05, 34), M('vl', -26, 1.0, 34), canh([-0.75, 1.75, 0.95], [1.75, 1.4, -0.15], 40, [-0.65, 1.75, 0.9]))
    nv('s34', vl=VLN(tt(V3, 108, None, None, head=[0.05, 0, 0], **VN), nhin=[[0, [3.0, 1.5, 1.2]]], khong_chop=True, bieucam_co={'nhiu-may': 0.5})); ke('s34', NG('vl', -26, 1.35, 42), M('vl', 20, 0.95, 32))
    # ---------- C: hang sâu nhất ----------
    GI, GC = [0, -1], 0.55; QS = [-1.6, 0.25]; LP, LC, LH = [1.3, -0.15], 0.35, -124
    NGOI = dict(hd='toa-thien', vi=GI, huong=0, cao=GC)
    DG_ = lambda *h, **k: dict(dict(ma='da-tu-tai', hd=list(h) or [NGOI], nhin=[[0, 'nv:ls']], bieucam_co={'lanh-lung': 0.5}), **k)
    LSD = lambda *h, **k: dict(dict(ma='hac-y-nhan', hd=list(h) or [dung(LP, LH, cao=LC)], mau=[0.42, 0.42, 0.46], hon=[0.62, 0.62, 0.68], hon_mo=0.5, nhin=[[0, 'nv:dt']]), **k)
    QD = lambda *h, **k: dict(dict(ma='lam-phu-quai-nhan', hd=list(h) or [dung(QS, 40)], cam=[], bieucam_co=dict(blink=0.95)), **k)
    KL = lambda vi=None, tu=0: dict(loai='khoi', vi=vi or [LP[0], LC + 0.2, LP[1]], cao=1.4, n=12, co=0.7, a=0.1, gio=0.35, mau=[0.4, 0.4, 0.48], tu=tu)
    LT = [dict(handR=[-0.26, 0.98, 0.22], fingR='palm', handL=[0.25, 0.84, 0.05], fingL='relax'), dict(handR=[-0.25, 0.84, 0.05], handL=[0.25, 0.84, 0.05], fingR='relax', fingL='relax', head=[0.12, 0, 0]), dict(handL=[0.26, 0.98, 0.22], fingL='palm', handR=[-0.25, 0.84, 0.05], fingR='relax'), dict(handR=[-0.14, 1.02, 0.28], fingR='chi', handL=[0.25, 0.84, 0.05], fingL='relax')]
    LN = lambda dai: [tt(LP, LH, round(0.3 + i * 2.8, 2) if i else None, LC + 0.05 * (i % 2), **LT[i % 4]) for i in range(max(1, int(dai / 2.8)))]
    R1 = canh([-2.6, 1.9, 3.1], [0.1, 1.0, -0.6], 48, [-2.2, 1.85, 2.9]); R2 = canh([2.9, 2.7, 2.7], [-0.2, 0.9, -0.5], 48, [2.6, 2.6, 2.6]); R3 = canh([0.3, 0.4, 2.7], [0.25, 1.25, -0.8], 50, [0.2, 0.4, 2.45])
    OL = canh([2.0, 2.0, 0.95], [0.05, 1.3, -0.95], 40, [1.95, 2.0, 0.9]); OD = canh([-0.25, 1.8, -2.05], [1.15, 1.6, -0.2], 42, [-0.2, 1.8, -2.0])
    dg = lambda g=-25, xa=1.05: M('dt', g, xa, 33); lg = lambda g=34, xa=1.2: M('ls', g, xa, 35, cao=-0.05); HS = lambda **k: dict(dict(dt=DG_(), ls=LSD(), qn=QD()), **k)
    DUNGS = [0.35, 1.3]; nv('s35', dt=DG_(dung(DUNGS, 180), nhin=[]), qn=QD()); hu('s35'); ke('s35', canh([-0.5, 2.1, 5.0], [0, 0.95, -0.5], 48, [-0.4, 1.9, 4.2]), M('dt', 28, 1.1, 34))
    nv('s36', dt=DG_(dung(DUNGS, 180), nhin=[], bieucam=[[0, {'lanh-lung': 0.5}], [0.5, {'nhiu-may': 0.6}]], khong_chop=True), qn=QD()); hu('s36'); cat('s36', (0, M('dt', -24, 1.0, 32)))
    QT = [QS[0] + 0.62, QS[1] + 0.25]; nv('s37', qn=QD(bieucam=[[0, dict(blink=0.3)], [1.0, dict(blink=1)]]), dt=DG_(dung(DUNGS, 180), di(DUNGS, QT, 0.1, 0.9), tt(QT, -110, 0.9, handR=[-0.05, 1.5, 0.42], fingR='chi', handL=[0.24, 0.84, 0.05]), di(QT, [0, -0.25], 1.9, 2.9), dict(NGOI, t0=3.0), nhin=[])); hu('s37', loe([QS[0] + 0.1, 1.62, QS[1] + 0.1], 1.2, 'lam2', 0.18)); cat('s37', (0, R1))
    BAYL = dict(hd='dung-kiem', duong=[[1.3, 0, GC + 0.2, -1.05], [3.2, LP[0], LC, LP[1]]], t0=1.3, lech=-60)
    nv('s38', dt=DG_(NGOI, bieucam=[[0.5, {'nhiu-may': 0.7, 'sad': 0.3}], [3.4, {'lanh-lung': 0.5}]], nhin=[[2.2, 'nv:ls']]), ls=LSD(dict(AN), BAYL, dung(LP, LH, cao=LC, t0=3.2)), qn=QD()); hu('s38', KL([0, 1.0, -1.0], 0.9), KL(None, 3.0), loe([0, 1.35, -0.85], 1.2, 'trang', 0.25)); cat('s38', (0, dg(-22, 1.15)), (1.25, canh([-1.5, 1.7, 2.5], [0.5, 1.3, -0.7], 48, [-1.2, 1.7, 2.3]))); RUNG('s38', 1.0, 0.6, 0.3)
    LQ = [QS[0] + 0.85, QS[1] + 0.35]; nv('s39', **HS(ls=LSD(dung(LP, LH, cao=LC), dict(hd='dung-kiem', duong=[[0.6, LP[0], LC, LP[1]], [2.3, LQ[0], 0.3, LQ[1]]], t0=0.6, lech=-100), dung(LQ, -112, cao=0.3, t0=2.3), nhin=[[0, 'nv:qn']]))); hu('s39', KL(None)); cat('s39', (0, R2), (2.2, canh([-1.9, 1.75, 1.75], [-1.0, 1.55, 0.3], 44, [-1.85, 1.75, 1.65])))
    LD = [LQ[0] + 1.1, LQ[1] + 0.05]; DIEM = [QS[0] + 0.45, 1.55, QS[1] + 0.2]
    nv('s40', **HS(dt=DG_(NGOI, dict(NGOI, t0=0.7, p=dict(handR=[-0.15, 1.1, 0.5], fingR='chi')), bieucam=[[0.5, dict(angry=0.7)]]), ls=LSD(dung(LQ, -112, cao=0.3), tt(LQ, -112, 0.3, 0.3, handL=[0.15, 1.35, 0.45], fingL='palm', handR=[-0.25, 0.84, 0.05]), dict(hd='bi-day', vi=LQ, huong=-112, den=LD, bay=0.3, t0=1.4, cao=0.3), dung(LD, -112, cao=0.3, t0=2.2), nhin=[[0, 'nv:qn'], [2.0, 'nv:dt']]))); hu('s40', dict(loai='chum-sang', a=[0.0, 1.3, -0.5], b=DIEM, tu=1.1, den=1.7, r=0.05, sang=0.8), loe(DIEM, 1.4, 'lam2', 0.6)); cat('s40', (0, canh([-1.9, 1.75, 1.75], [-1.0, 1.55, 0.3], 44)), (0.9, R1)); RUNG('s40', 1.4)
    nv('s41', **HS(dt=DG_(bieucam_co=dict(angry=0.5)))); hu('s41', KL()); ke('s41', dg(26), OL)
    nv('s42', **HS(ls=LSD(*LN(DG('s42'))), dt=DG_(bieucam=[[0, {'lanh-lung': 0.5}], [12, {'nhiu-may': 0.6}]]))); hu('s42', KL()); ke('s42', lg(), R1, OD, dg(28), lg(-30), R2, lg(30, 1.1)); s['s42']['chu'][0].update(tu=3.4, den=6.4)
    nv('s43', **HS(dt=DG_(bieucam=[[0, dict(angry=0.45)], [7, dict(angry=0.55, happy=0.15)]]))); hu('s43', KL()); ke('s43', dg(30, 1.15), OL, R3, dg(22))
    nv('s44', **HS(ls=LSD(*LN(DG('s44'))), dt=DG_(bieucam=[[0, {'nhiu-may': 0.35}], [14, dict(sad=0.4)]]))); hu('s44', KL()); ke('s44', OD, lg(32), R3, dg(26), lg(-28), canh([0.9, 2.1, 1.7], [-1.3, 1.3, 0.1], 44, [0.75, 2.05, 1.65])); s['s44']['chu'][0].update(tu=4.6, den=8.0)
    nv('s45', **HS(dt=DG_(bieucam=[[0, dict(blink=1, sad=0.4)], [6, dict(blink=0, sad=0.5)], [11, dict(blink=1, sad=0.5)]], nhin=[]))); hu('s45', KL()); ke('s45', dg(-20), R2, dg(30, 1.1), OL)
    nv('s45b', a=dict(ma='da-tu-tai', hd=[dict(hd='toa-thien', vi=[-0.6, 0], huong=60)], bieucam_co=dict(blink=1, sad=0.3)), k=dict(ma='hac-y-nhan', hd=[dung([0.75, -0.55], -50)], mau=[0.42, 0.42, 0.46], hon=[0.62, 0.62, 0.68], hon_mo=0.5)); hu('s45b', dict(loai='khoi', vi=[0.7, 0.3, -0.5], cao=1.4, n=12, co=0.7, a=0.12, gio=0.3, mau=[0.4, 0.4, 0.48])); s['s45b']['bc']['quan_tai'] = dict(vi=[1.5, -1.0], mo=-3); s['s45b']['hk']['loc'] = MHD; cat('s45b', (0, canh([-0.9, 1.5, 3.1], [0.2, 0.95, -0.2], 44, [-0.7, 1.5, 2.8])))
    # ---------- D: bí mật ----------
    TH = [['Cấp 5', 0.5, 0.14, 2], ['Cấp 4', 0.36, 0.34, 1], ['Cấp 4', 0.64, 0.34, 1], ['Cấp 3', 0.24, 0.54, 1], ['Cấp 3', 0.5, 0.54, 1], ['Cấp 3', 0.76, 0.54, 1], ['Cấp 2', 0.13, 0.74, 1], ['Cấp 2', 0.38, 0.74, 1], ['Triệu quốc', 0.63, 0.74, 1], ['Cấp 2', 0.87, 0.74, 1]]
    s['s46'].update(boicanh='ban-do', gio='sang', bc=dict(diem=TH, tu=99)); hu('s46'); nv('s46'); s['s46']['chu'] = []; DO2 = 'sepia(0.35) saturate(0.9) brightness(0.85) contrast(1.05)'; s['s46']['hk']['loc'] = DO2
    bd = lambda x, y, z, x2, y2, z2: dict(vi=[x, y, z], nhin=[x, y, 0], fov=50, den=dict(vi=[x2, y2, z2], nhin=[x2, y2, 0], fov=50))
    ke('s46', bd(0, 2.9, 3.4, 0, 2.6, 4.2), bd(0, 2.2, 4.4, 0, 0.0, 6.0), bd(0, 0, 9.2, 0, 0, 8.6), bd(1.2, -2.0, 4.6, 2.1, -2.4, 3.2))
    s['s49']['bc'] = dict(diem=[['Hoàng Tuyền Đạo', 0.5, 0.2, 2], ['Thi Âm Tông Triệu quốc', 0.5, 0.72, 2], ['Thiên Ma Lĩnh', 0.24, 0.38, 1], ['Huyết Hà', 0.78, 0.38, 1], ['nhánh', 0.2, 0.72, 1], ['nhánh', 0.82, 0.72, 1]], tu=99)
    for d in s['s49']['bc']['diem'][2:4]: d[0] = 'phái cấp 4'
    hu('s49'); nv('s49'); s['s49']['hk']['loc'] = DO2; s['s49']['chu'] = []; ke('s49', bd(0, 0, 9.2, 0, 0, 8.4), bd(-3.0, 0.6, 5.0, 3.0, 0.6, 5.0), bd(-3.0, -2.0, 4.8, 3.2, -2.0, 4.8), bd(0, -2.0, 4.0, 0, -2.2, 3.2), bd(0, 2.0, 5.2, 0, 2.4, 3.0))
    T47 = ngat('s47', 5.5); s['s47']['bc'] = dict(han=0.5, quan_tai=dict(vi=[0, -1.9], mo=-3)); nv('s47', a=dict(ma=DT, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam=[[0, dict(blink=1)], [T47 + 3.2, dict(blink=0, surprised=0.5)]]), k=dict(ma='thi-khoi-long-den', hd=[dung([0.95, -0.85], -15)], bieucam_co={'lanh-lung': 0.8}), **XEM([0, 1.0, 0]))
    hu('s47', dict(loai='hat-linh', tam=[0, 0.7, 0], r=1.3, cao=1.2, n=60, mau='do'), dict(loai='hao-quang', nv='a', tu=0.3, mau='do'), dict(loai='qua-cau', duong=[[T47, -4, 6, -5], [T47 + 2.0, -0.4, 2.3, -1.6], [T47 + 3.2, 0.95, 1.2, -0.85]], r=0.07, mau=[0.9, 0.95, 1], tu=T47, den=T47 + 3.2), dict(loai='hat-linh', tam=[0.95, 1.2, -0.85], r=0.4, cao=0.8, n=24, mau='trang', tu=T47 + 3.1)); s['s47']['hk']['loc'] = MHD
    ke('s47', canh([-3.0, 2.6, 6.4], [0.1, 0.9, 0], 48, [-2.5, 2.5, 6.0]), canh([1.9, 1.6, 2.4], [0.2, 1.05, -0.4], 46, [1.7, 1.6, 2.2]), canh([-1.2, 1.0, 1.7], [0.6, 1.5, -1.0], 48, [-1.0, 1.0, 1.6]))
    # chợ nhục thân: đấu pháp → nguyên anh thoát → hàng người chờ đoạt xá
    TA, TB = ngat('s48', 7.2), ngat('s48', 14.5); s['s48'].update(boicanh='phe-tich', gio='dem', bc=dict(han=0.3)); HB = [[9 + i * 1.1, 0.3 * (i % 2)] for i in range(5)]
    nv('s48', p=dict(ma='trung-nien-huyen-dao', hd=[tt([-2.2, 0], 90, None, 0.9, spine=[0.1, 0, 0], handR=[-0.15, 1.3, 0.5], fingR='palm', handL=[0.25, 1.1, 0.35], fingL='palm', footR=[-0.12, 0.1, -0.25], footL=[0.1, 0.05, 0.1]), dict(hd='nam-ngat', vi=[-2.2, 0], huong=90, t0=TB - 5.2)], bieucam_co=dict(angry=0.7)), q=dict(ma='su-huynh-thien-dao', hd=[tt([2.2, 0], -90, None, 0.9, spine=[0.1, 0, 0], handR=[-0.15, 1.3, 0.5], fingR='palm', handL=[0.25, 1.1, 0.35], fingL='palm', footR=[-0.12, 0.1, -0.25], footL=[0.1, 0.05, 0.1])], bieucam_co=dict(angry=0.7)),
       **{f'n{i}': dict(ma=DT, hd=[dung(HB[i], 0)], co=[1, 0.95, 1.04, 0.97, 1.02][i], bieucam=[[0, dict(blink=1)]] + ([[TB + 6.0, dict(blink=0, surprised=0.4)]] if i == 2 else []), **(dict(mau=MX[i]) if MX[i] else {})) for i in range(5)})
    NA = [HB[2][0], 1.35, HB[2][1] + 0.12]
    hu('s48', *[dict(loai='chum-sang', a=[-1.6 * d, 2.15, 0], b=[0, 2.15, 0], tu=0.8 + k * 2.2, den=2.2 + k * 2.2, r=0.06, sang=0.6, mau=c) for k in range(3) for d, c in ((1, 'lam'), (-1, 'do'))], *[loe([0, 2.15, 0], 1.0 + k * 2.2, ['vang', 'tim', 'do'][k], 0.6) for k in range(3)], loe([-2.2, 1.9, 0], TB - 5.3, 'do', 0.8), dict(loai='qua-cau', duong=[[TB - 4.2, -2.2, 0.6, 0], [TB - 2.6, -2.4, 2.6, 0.3], [TB - 0.1, -8, 5, 3]], r=0.07, mau=[1, 0.85, 0.45], tu=TB - 4.2, den=TB), dict(loai='qua-cau', duong=[[TB + 1, 7.5, 3.4, 2.4], [TB + 4, 10.4, 2.1, 1.4], [TB + 5.8, *NA]], r=0.07, mau=[1, 0.85, 0.45], tu=TB + 1, den=TB + 5.8), dict(loai='hat-linh', tam=[NA[0], 1.2, NA[2] - 0.1], r=0.45, cao=1.2, n=30, mau='vang', tu=TB + 5.6))
    s['s48']['hk']['loc'] = MHD; cat('s48', (0, canh([-0.6, 1.1, 6.6], [0, 1.9, 0], 48, [0.3, 1.1, 6.2])), (ngat('s48', 3.8), NG('q', 30, 1.9, 42)), (TA, canh([-4.4, 1.2, 3.2], [-1.4, 1.5, 0], 48, [-4.1, 1.3, 3.2])), (ngat('s48', 11.0), canh([-0.6, 1.5, 2.9], [-2.3, 0.9, 0], 50, [-0.8, 1.7, 3.0])), (TB, canh([7.4, 1.7, 3.8], [11, 1.15, 0], 48, [8.0, 1.7, 3.6])), (ngat('s48', TB + 5.0), M('n2', -24, 1.15, 34)), (ngat('s48', TB + 8.4), canh([14.8, 1.9, 4.4], [10.8, 1.1, 0], 48, [14.9, 2.1, 5.0])))
    nv('s50', **HS(dt=DG_(bieucam=[[0, dict(sad=0.5)], [6.5, dict(blink=1, sad=0.5)]], nhin=[]))); hu('s50', KL()); ke('s50', R3, dg(-22), OL, dg(28, 1.15))
    # lối đi của kẻ bị nuốt: Dạ Tự Tại → đổi thân → hai kết cục
    T5 = [ngat('s51', x) for x in (9.4, 12.6, 17.4, 20.4, 24.2, 27.7)]; s['s51'].update(boicanh='phe-tich', gio='dem', bc=dict(han=0.3)); XV_, XK = [14, 0], [-14, 0]
    BIA = lambda x, z, h: dict(ma=DT, hd=[tt([x, z], h, None, None, spine=[0.25, 0, 0], handR=[-0.2, 1.25, 0.45], fingR='palm', footR=[-0.25, 0.02, -0.25], footL=[0.2, 0.02, 0.25])], bieucam_co=dict(surprised=0.6, sad=0.4))
    nv('s51', a=dict(ma='da-tu-tai', hd=[dict(hd='toa-thien', vi=[-0.9, 0], huong=35)], bieucam=[[0, dict(sad=0.4)], [T5[0], dict(blink=1)]]), k=dict(ma='hac-y-nhan', hd=[dung([-1.5, -0.9], 30)], mau=[0.42, 0.42, 0.46], hon=[0.62, 0.62, 0.68], hon_mo=0.5), b=dict(ma=DT, hd=[dict(hd='toa-thien', vi=[1.3, 0], huong=-20)], bieucam=[[0, dict(blink=1)], [T5[1] + 1.6, dict(blink=0, surprised=0.4)]]), v=dict(ma='da-tu-tai', hd=[tt(XV_, 10, None, 0.3, **BUONG)], bieucam_co={'lanh-lung': 0.5}), k0=BIA(-14.6, 0, 20), k1=BIA(-13.2, -0.9, 5))
    hu('s51', dict(loai='khoi', vi=[-1.4, 0.3, -0.8], cao=1.4, n=12, co=0.7, a=0.12, gio=0.3, mau=[0.4, 0.4, 0.48]), dict(loai='qua-cau', duong=[[T5[0] + 0.3, -0.9, 1.25, 0.1], [T5[0] + 2, 0.2, 2.1, 0.5], [T5[1] + 1.4, 1.3, 1.15, 0.15]], r=0.07, mau=[0.9, 0.95, 1], tu=T5[0] + 0.3, den=T5[1] + 1.4), dict(loai='hat-linh', tam=[1.3, 0.9, 0], r=0.5, cao=1.0, n=26, mau='trang', tu=T5[1] + 1.2), dict(loai='hao-quang', nv='v', tu=0, mau='vang'), *[loe([-14 + 1.6 * math.sin(i * 2.1), 1.4 + 0.5 * (i % 3), 1.0], T5[2] + 0.3 + i * 0.7, ['do', 'vang', 'do'][i % 3], 0.6) for i in range(22)], dict(loai='khoi', vi=[-14, 0.2, -2], cao=1.5, n=14, co=1.4, a=0.14, gio=0.6, mau=[0.4, 0.2, 0.16]))
    s['s51']['hk']['loc'] = MHD; XA = canh([-15.6, 1.2, 3.6], [-13.8, 1.3, -0.4], 48, [-15.0, 1.2, 3.4]); cat('s51', (0, canh([-0.9, 1.6, 3.2], [-0.4, 0.95, -0.2], 46, [-0.5, 1.6, 3.0])), (ngat('s51', 2.9), M('a', -24, 1.1, 34)), (ngat('s51', 6.2), canh([-2.9, 1.5, 1.7], [-0.7, 0.95, -0.3], 46, [-2.7, 1.5, 1.6])), (T5[0], canh([0.3, 1.3, 3.6], [0.2, 1.1, 0], 46, [0.5, 1.3, 3.4])), (T5[1] + 0.9, M('b', 26, 1.1, 34)), (T5[2], M('k0', -26, 1.35, 38)), (T5[3], XA), (T5[4] + 0.2, NG('v', 22, 2.5, 42, -0.3)), (T5[5], canh([-12.0, 0.7, 3.0], [-14.0, 1.3, -0.4], 48, [-12.3, 0.7, 2.9])))
    s['s51']['chu'] = [dict(text='không phá được → vực ngoại chiến trường', kieu='goc', tu=T5[2] + 0.4, den=T5[4] - 0.2), dict(text='Hoá Thần → trưởng lão nước cấp bốn', kieu='goc', tu=T5[4] + 0.5, den=T5[5] - 0.2)]
    # ---------- E: lời thề, đường lui ----------
    L2 = G['s52']['thoai'][1]['at']; nv('s52', **HS(dt=DG_(NGOI, dict(hd='dung', vi=[0, -0.15], huong=40, tay='buong', t0=L2 - 0.5), tt([0, -0.15], 40, L2, handR=[-0.35, 1.0, 0.3], fingR='nam', handL=[0.3, 0.9, 0.1], fingL='nam', spine=[0.1, 0, 0]), bieucam=[[0, dict(angry=0.35, sad=0.2)], [L2 - 0.3, dict(angry=0.8)]], khong_chop=True))); hu('s52', KL(), dict(loai='hao-quang', nv='dt', tu=L2 - 0.2, mau='lam')); cat('s52', (0, dg(30, 1.15)), (ngat('s52', 3.6), canh([0.9, 2.1, 1.7], [-1.3, 1.3, 0.1], 44, [0.75, 2.05, 1.65])), (ngat('s52', 6.8), dg(24, 1.1)), (L2 - 0.6, R3), (L2 + 1.8, M('dt', 20, 1.0, 32))); RUNG('s52', L2, 0.6, 0.4)
    nv('s53', **HS(ls=LSD(*LN(DG('s53')), nhin=[[0, 'nv:qn'], [5, 'nv:dt']]), dt=DG_(nhin=[[0, 'nv:qn']]))); hu('s53', KL()); ke('s53', lg(30), NG('qn', 26, 1.8, 42), OD)
    nv('s54', **HS(dt=DG_(nhin=[[0, 'nv:qn']], bieucam_co={'nhiu-may': 0.35}))); hu('s54', KL()); ke('s54', dg(-28), canh([0.5, 1.95, -1.5], [-1.5, 1.35, 0.2], 42, [0.45, 1.95, -1.45]))
    nv('s55', **HS(ls=LSD(*LN(DG('s55'))))); hu('s55', KL()); ke('s55', OD, lg(32), R1, lg(-28), OL)
    nv('s56', **HS(dt=DG_(bieucam=[[0, {'lanh-lung': 0.5}], [9, {'nhiu-may': 0.35}], [22.6, dict(blink=1, sad=0.35)]]))); hu('s56', KL()); ke('s56', dg(22), R2, dg(32, 1.15), lg(32), OL, canh([0.9, 2.1, 1.7], [-1.3, 1.3, 0.1], 44, [0.75, 2.05, 1.65]), dg(-20, 1.0), R3)
    nv('s57', **HS(dt=DG_(bieucam=[[0, dict(blink=1)], [0.7, {'blink': 0, 'lanh-lung': 0.5}]]))); hu('s57', KL()); ke('s57', dg(24), R1)
    nv('s58', **HS(ls=LSD(*LN(DG('s58'))), dt=DG_(bieucam=[[0, {'nhiu-may': 0.3}], [12, dict(sad=0.4)]]))); hu('s58', KL()); ke('s58', lg(30), OL, R2, lg(-28), dg(26), OD)
    nv('s59', **HS(dt=DG_(bieucam=[[0, dict(sad=0.35)], [5, dict(blink=1, sad=0.45)]], nhin=[]))); hu('s59', KL()); ke('s59', R1, dg(-24, 1.1), dict(R3, den=dict(vi=[0.3, 0.9, 3.9], nhin=[0.1, 1.15, -0.8], fov=50)))
    # ---------- vòng 11: điểm ấm (lò lửa) + dàn lại thoại dài: đổi cỡ cảnh, người nói đi lại, người nghe phản ứng ----------
    LO = lambda vi, co=0.9, to=0.5, sang=4: dict(loai='vat', ten='lo-suoi', vi=vi, co=co, to=to, sang=sang)
    LOA = [2.62, C, -0.42]; F1, F2 = [-1.25, 0, 1.75], [1.75, 0, -1.75]; P1, DN = [-0.35, 1.25], [0, -0.15]; LP2, LH2 = [0.75, -1.75], -45; QT2 = [-0.8, 0.75]
    SAU = [m for m in s if s[m]['boicanh'] == 'hang-thi-am' and s[m]['bc'].get('kieu') == 'sau']; COT = [m for m in s if s[m]['boicanh'] == 'hang-thi-am' and s[m]['bc'].get('kieu') == 'nam-cot']
    HA_ = lambda p: {k: ([v[0], round(v[1] - 0.13, 3), round(v[2] * 0.88, 3)] if k in ('handR', 'handL') else v) for k, v in p.items()}  # Dạ Tự Tại thấp người → hạ tay
    DD = lambda vi, h, t0=None, **p: tt(vi, h, t0, None, **HA_(dict(BUONG, **p)))  # Dạ Tự Tại đứng
    CHAPLUNG = dict(handR=[-0.05, 0.96, 0.24], handL=[0.05, 0.94, 0.25], fingR='om', fingL='om')
    LUOT = lambda a, b, t0, t1, ca=LC, cb=LC, lech=0: dict(hd='dung-kiem', duong=[[t0, a[0], ca, a[1]], [t1, b[0], cb, b[1]]], t0=t0, lech=lech)
    LSAU = lambda t0=None: dict(dung(LP2, LH2, cao=0.1), **({'t0': t0} if t0 is not None else {}))
    VAI = canh([0.05, 1.45, 1.25], [0.3, 1.38, -1.3], 42, [0.1, 1.45, 1.05])  # La Sát ghé sau vai Dạ Tự Tại
    SAUL = canh([-0.05, 1.5, 3.1], [0.25, 1.35, 0.3], 42, [0.0, 1.5, 2.9])  # Dạ Tự Tại quay lưng, La Sát phía sau
    QUALUA = canh([-2.3, 0.75, 3.1], [0.0, 1.1, 0.1], 46, [-2.0, 0.8, 3.0]); TULS = canh([2.0, 1.9, -1.0], [-0.35, 1.25, 1.1], 42, [1.9, 1.9, -0.9])
    CAO = canh([1.9, 3.0, 3.3], [-0.2, 0.8, 0], 48, [1.4, 3.0, 3.4]); LTH = canh([0.55, 0.7, 1.3], [1.25, 1.65, -0.15], 46, [0.6, 0.7, 1.15])
    NGT = lambda t0=None, **p: dict(NGOI, p=p, **({'t0': t0} if t0 is not None else {}))
    nv('s41', **HS(dt=DG_(NGT(), NGT(3.4, handR=[-0.1, 1.05, 0.45], fingR='chi'), bieucam_co=dict(angry=0.5)))); ke('s41', NG('dt', 30, 1.7, 38), OL)
    nv('s42', **HS(ls=LSD(*LN(9.5), LUOT(LP, LP2, 10.0, 12.2, LC, 0.1, -60), LSAU(12.2), tt(LP2, LH2, 14, 0.1, **LT[0]), tt(LP2, LH2, 17.5, 0.1, **LT[3]), tt(LP2, LH2, 20.5, 0.1, **LT[1])), dt=DG_(NGT(), NGT(7, head=[0.12, -0.25, 0]), NGT(12.5, head=[0.05, -0.3, 0.05], handR=[-0.15, 0.95, 0.3], fingR='nam'), bieucam=[[0, {'lanh-lung': 0.5}], [7, dict(blink=1, sad=0.3)], [12.5, {'blink': 0, 'nhiu-may': 0.7}]], nhin=[[0, 'nv:ls']])))
    cat('s42', (0, NG('ls', 30, 2.0, 40)), (ngat('s42', 3.4), R1), (ngat('s42', 6.8), dg(-14, 1.2)), (ngat('s42', 10.0), CAO), (ngat('s42', 13.0), VAI), (ngat('s42', 17.0), M('ls', 20, 1.0, 34)), (ngat('s42', 20.2), M('dt', -18, 0.85, 32)))
    U = ngat('s43', 4.2); nv('s43', **HS(ls=LSD(LSAU(), nhin=[[0, 'nv:dt']]), dt=DG_(NGT(), dict(hd='dung', vi=DN, huong=10, tay='buong', t0=U - 0.5), di(DN, P1, U, U + 2.2), DD(P1, 15, U + 2.2), DD(P1, 15, U + 4.6, handR=[-0.22, 0.96, 0.26], fingR='palm', head=[0, -0.1, 0]), DD(P1, 15, U + 7.2, **CHAPLUNG), nhin=[], bieucam=[[0, dict(angry=0.5)], [U + 4, dict(angry=0.35, happy=0.2)]])))
    cat('s43', (0, VAI), (U - 0.3, SAUL), (ngat('s43', 8.0), NG('dt', 26, 1.7, 42, lech=0)), (ngat('s43', 11.0), QUALUA))
    nv('s44', **HS(ls=LSD(LSAU(), LUOT(LP2, LP, 1.2, 3.4, 0.1, LC, 60), dung(LP, -55, cao=LC, t0=3.4), *[tt(LP, -55, 4.6 + i * 2.9, LC + 0.05 * (i % 2), **LT[i % 4]) for i in range(6)], nhin=[[0, 'nv:dt'], [18.2, 'nv:qn']]), dt=DG_(DD(P1, 15, **CHAPLUNG), DD(P1, 15, 9.0, head=[0.12, 0.1, 0], **CHAPLUNG), DD(P1, -60, 18.8, **CHAPLUNG), nhin=[], bieucam=[[0, {'nhiu-may': 0.35}], [9, dict(blink=1, sad=0.4)], [13, dict(blink=0, sad=0.45)]])))
    cat('s44', (0, SAUL), (ngat('s44', 4.0), LTH), (ngat('s44', 7.8), M('dt', -25, 1.1, 33)), (ngat('s44', 11.0), TULS), (ngat('s44', 14.6), NG('ls', 28, 1.9, 40)), (ngat('s44', 18.4), NG('qn', -14, 1.8, 42)), (ngat('s44', 20.6), M('dt', 30, 1.2, 34)))
    nv('s45', **HS(ls=LSD(dung(LP, -55, cao=LC)), dt=DG_(DD(P1, -40, head=[0.14, 0, 0], **CHAPLUNG), DD(P1, -40, 7.5, head=[0.1, 0, 0], handR=[-0.12, 1.15, 0.3], fingR='palm'), nhin=[], bieucam=[[0, dict(sad=0.45)], [6, {'sad': 0.35, 'nhiu-may': 0.5}], [11.5, dict(blink=1, sad=0.5)]])))
    cat('s45', (0, QUALUA), (ngat('s45', 4.0), M('dt', 26, 1.05, 33)), (ngat('s45', 8.0), canh([-1.9, 1.75, 2.4], [0.3, 1.45, 0.4], 42, [-1.8, 1.75, 2.3])), (ngat('s45', 12.0), TULS))
    nv('s50', **HS(dt=DG_(NGT(head=[0.1, 0, 0]), NGT(6.5, head=[0.16, 0.1, 0], handR=[-0.12, 1.0, 0.3], handL=[0.12, 0.95, 0.28], fingR='nam', fingL='relax'), bieucam=[[0, dict(sad=0.5)], [6.5, dict(blink=1, sad=0.5)]], nhin=[]))); cat('s50', (0, R3), (ngat('s50', 3.6), NG('dt', -32, 1.6, 38)), (ngat('s50', 7.0), CAO), (ngat('s50', 10.0), M('dt', 42, 1.1, 33)))
    cat('s52', (0, NG('dt', 34, 1.7, 38)), (ngat('s52', 3.6), NG('qn', 24, 1.9, 42)), (ngat('s52', 6.8), LTH), (L2 - 0.6, R1), (L2 + 1.8, M('dt', 20, 0.95, 32)))
    LQ2 = [QS[0] + 0.95, QS[1] - 0.55]; nv('s53', **HS(ls=LSD(dung(LP, LH, cao=LC), LUOT(LP, LQ2, 0.8, 3.2, LC, 0.15, -80), dung(LQ2, -50, cao=0.15, t0=3.2), tt(LQ2, -50, 4.2, 0.15, **LT[2]), nhin=[[0, 'nv:qn'], [6.4, 'nv:dt']]), dt=DG_(DD([0.55, 0.35], -75), DD([0.55, 0.35], -75, 5.8, handR=[-0.1, 1.0, 0.25], fingR='nam'), nhin=[[0, 'nv:qn']], bieucam_co={'nhiu-may': 0.5})))
    cat('s53', (0, NG('ls', 40, 2.2, 42)), (ngat('s53', 3.2), canh([-1.9, 1.75, 2.3], [-1.1, 1.45, 0], 42, [-1.8, 1.75, 2.1])), (ngat('s53', 6.4), M('dt', 30, 1.1, 34)))
    nv('s54', **HS(ls=LSD(dung(LQ2, -50, cao=0.15), LUOT(LQ2, LP, 0.5, 2.6, 0.15, LC, 80), dung(LP, -65, cao=LC, t0=2.6)), dt=DG_(di([0.55, 0.35], QT2, 0.2, 2.2), DD(QT2, -115, 2.2), DD(QT2, -115, 3.2, handR=[-0.1, 1.25, 0.42], fingR='palm'), nhin=[[0, 'nv:qn']], bieucam=[[0, {'nhiu-may': 0.35}], [3, dict(sad=0.45)]])))
    cat('s54', (0, canh([-0.5, 1.8, 3.2], [-0.7, 1.25, 0.3], 44, [-0.7, 1.75, 2.9])), (ngat('s54', 3.2), canh([-1.75, 1.7, 1.75], [-1.0, 1.5, 0.5], 42, [-1.72, 1.7, 1.6])))
    nv('s55', **HS(ls=LSD(dung(LP, -65, cao=LC), *[tt(LP, -65, 0.4 + i * 2.9, LC + 0.05 * (i % 2), **LT[(i + 1) % 4]) for i in range(5)]), dt=DG_(DD(QT2, -115), DD(QT2, 20, 6.2, **CHAPLUNG), nhin=[[0, 'nv:qn'], [6, [0.5, 1.2, 4]]], bieucam=[[0, {'lanh-lung': 0.5}], [6.4, {'nhiu-may': 0.45}]])))
    cat('s55', (0, canh([-1.2, 1.6, 2.7], [0.0, 1.4, 0.2], 46, [-1.05, 1.6, 2.5])), (ngat('s55', 3.4), M('ls', -22, 1.25, 35)), (ngat('s55', 6.6), M('dt', -24, 1.15, 34)), (ngat('s55', 9.6), NG('ls', 26, 1.8, 40)), (ngat('s55', 12.8), CAO))
    E2 = G['s56']['thoai'][1]['at'] if len(G['s56']['thoai']) > 1 else 21.3
    nv('s56', **HS(ls=LSD(dung(LP, -60, cao=LC)), dt=DG_(DD(QT2, 20, **CHAPLUNG), DD(QT2, 75, 1.0, handR=[-0.25, 1.05, 0.3], fingR='palm'), DD(QT2, 75, 4.0), di(QT2, P1, 7.2, 8.8), DD(P1, 30, 8.8), DD(P1, 30, 11.0, handR=[-0.15, 1.05, 0.3], fingR='palm', handL=[0.2, 0.95, 0.24], fingL='relax'), DD(P1, 75, 15.0, handR=[-0.15, 1.05, 0.4], fingR='chi'), DD(P1, 30, 18.4, **CHAPLUNG), DD(P1, -40, E2, head=[0.12, 0, 0], **CHAPLUNG), nhin=[[0, 'nv:ls'], [E2, F1[:1] + [0.6] + F1[2:]]], bieucam=[[0, {'lanh-lung': 0.5}], [9, {'nhiu-may': 0.35}], [E2, dict(sad=0.4)], [E2 + 4, dict(blink=1, sad=0.45)]])))
    cat('s56', (0, M('dt', 26, 1.5, 36, -0.14)), (ngat('s56', 3.6), R1), (ngat('s56', 7.0), canh([0.6, 1.5, 3.9], [-0.4, 1.2, 0.8], 44, [0.5, 1.5, 3.6])), (ngat('s56', 10.6), lg(32, 1.3)), (ngat('s56', 14.2), TULS), (ngat('s56', 17.8), M('dt', 28, 1.1, 33)), (E2 - 0.1, QUALUA), (ngat('s56', E2 + 4.0), M('dt', -35, 1.0, 32)))
    nv('s57', **HS(ls=LSD(dung(LP, -55, cao=LC)), dt=DG_(DD(P1, -40, head=[0.1, 0, 0], **CHAPLUNG), DD(P1, 60, 1.0, **BUONG), DD(P1, 60, 4.2, handR=[-0.15, 1.05, 0.32], fingR='palm'), nhin=[[0.8, 'nv:ls']], bieucam=[[0, dict(blink=1)], [0.7, {'blink': 0, 'lanh-lung': 0.5}]]))); cat('s57', (0, M('dt', 24, 1.4, 36, -0.12)), (ngat('s57', 4.0), SAUL))
    LV = [0.25, 0.55]; nv('s58', **HS(ls=LSD(dung(LP, -55, cao=LC), *[tt(LP, -55, 0.4 + i * 2.7, LC, **LT[i % 4]) for i in range(3)], LUOT(LP, LV, 8.6, 10.6, LC, 0.1, -30), dung(LV, -40, cao=0.1, t0=10.6), tt(LV, -40, 11.6, 0.1, **LT[2]), tt(LV, -40, 15.2, 0.1, **LT[0]), tt(LV, -40, 18.4, 0.1, **LT[1])), dt=DG_(DD(P1, 60), DD(P1, 10, 7.0, **CHAPLUNG), DD(P1, 10, 13.5, head=[0.14, -0.1, 0], **CHAPLUNG), nhin=[[0, 'nv:ls'], [6.8, [0, 1.2, 5]]], bieucam=[[0, {'nhiu-may': 0.3}], [12, dict(sad=0.45)], [17.5, dict(blink=1, sad=0.5)]])))
    cat('s58', (0, LTH), (ngat('s58', 3.6), canh([-1.0, 1.7, 3.0], [0.45, 1.4, 0.4], 42, [-0.9, 1.7, 2.9])), (ngat('s58', 7.0), M('ls', 30, 1.15, 34)), (ngat('s58', 10.2), SAUL), (ngat('s58', 14.0), M('dt', -22, 1.0, 33)), (ngat('s58', 17.8), CAO))
    nv('s59', **HS(ls=LSD(dung(LV, -40, cao=0.1), LUOT(LV, LP, 0.6, 2.6, 0.1, LC, 120), dung(LP, -55, cao=LC, t0=2.6)), dt=DG_(DD(P1, 10, head=[0.1, 0, 0], **CHAPLUNG), DD(P1, -40, 3.6, head=[0.14, 0, 0], **CHAPLUNG), nhin=[], bieucam=[[0, dict(sad=0.35)], [5, dict(blink=1, sad=0.45)]]))); cat('s59', (0, SAUL), (ngat('s59', 4.0), M('dt', 30, 1.1, 33)), (ngat('s59', 7.2), canh([-2.3, 0.75, 3.1], [0.0, 1.1, 0.1], 46, [-2.6, 1.6, 4.3])))
    # trên cột: Dạ Tự Tại quay mặt ra máy nghĩ, Vương Lâm phía sau
    TRUOC = canh([3.15, 4.85, 1.0], [2.05, 4.55, -1.0], 36, [3.05, 4.85, 0.9]); NUA = lambda n, g, xa=1.8: NG(n, g, xa, 38); COTC = canh([0.2, 6.3, 1.6], [2.1, 3.9, -1.0], 44, [0.5, 6.3, 1.7])
    DQ = lambda t0=None, h=8, **p: tt(MC, h, t0, C, **HA_(dict(BUONG, **p)))
    ke('s08', OT, NUA('dt', 30), vl(-34, 1.15), HAI)
    nv('s11', **K(dt=NHAM(hd=[dung(MC, HM, cao=C), DQ(3.6, **CHAPLUNG), DQ(9.5, head=[0.12, 0.1, 0], **CHAPLUNG), DQ(14.5, head=[-0.08, 0.15, 0], handR=[-0.12, 1.12, 0.28], fingR='relax'), DQ(18.8, h=-50, head=[0.05, -0.1, 0])], nhin=[[0, 'nv:vl'], [3.4, [3.2, 4.4, 4]], [18.6, 'nv:vl']]))); ke('s11', NUA('dt', 30), TRUOC, vl(-30, 1.15), M('dt', -30, 1.05, 32), COTC, THAP)
    ke('s12', OTV, TRUOC, COTC, M('dt', 40, 1.2, 33)); nv('s12', **K(dt=DTT(dung(MC, HM, cao=C), tt(MC, HM, 0.6, C, **TAYN[0]), DQ(3.2, h=-10, **CHAPLUNG), tt(MC, HM, 9.6, C, **BUONG), nhin=[[0, 'nv:vl'], [3.0, [3, 4.5, 4]], [9.4, 'nv:vl']], bieucam=[[0, dict(surprised=0.3)], [8.5, dict(happy=0.35)]]), vl=VL(khong_chop=True)))
    ke('s15', NUA('dt', 32), COTC, M('vl', -36, 1.2, 33), OT); ke('s17', THAP, NUA('dt', 28, 1.6), HAI); ke('s18', RONG, NUA('dt', 30), vl(-32, 1.15))
    for m in COT:
        if m not in ('s01',): s[m]['hu'].append(LO(LOA, 0.62, 0.5, 11)); s[m]['hk']['loc'] = 'brightness(1.02) saturate(0.9)'
    for m in SAU: s[m]['hu'] += [LO(F1), LO(F2, 0.9, 0.5, 4)]; s[m]['hk']['loc'] = 'brightness(1.04) saturate(0.95)'
    for x in S:
        if not x.get('nv'): x['nv'] = {}
    import luot_may; luot_may.luot(S)
