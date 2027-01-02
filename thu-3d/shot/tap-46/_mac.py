# Tập 46 — Mac dàn cảnh 02/01/2027 (_viet.py gọi sau cùng). Trong tượng: VL trái (−x, nhìn +x), A Ngốc + Ngô Vũ phải (nhìn −x), máy luôn bên +z; thạch nhân giữa sau, màn sáng phải sau.
import json, math, os
D = os.path.dirname(os.path.abspath(__file__))
def mac(S):
    s = {x['ma']: x for x in S}; G = json.load(open(os.path.join(D, 'giong.json')))
    def dung(vi, h, **k): return dict(hd='dung', vi=vi, huong=h, tay='buong', **k)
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
    def bui(vi, tu, co=0.7): return dict(loai='bui-no', vi=vi, tu=tu, co=co)
    def M(n, goc, xa=1.05, fov=31, lech=-0.06, cao=0): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def NG(n, goc, xa=2.3, fov=42, cao=0.1, lech=-0.12): return dict(vi=dict(nv=n, bo='nguc', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='nguc', lech=[0, lech, 0]), fov=fov)
    def bu2(vi, tu, co=0.7): return dict(loai='khoi', vi=vi, cao=0.9 * co + 0.4, n=12, co=0.55 * co + 0.2, a=0.3, gio=0.2, tu=tu, mau=[0.3, 0.27, 0.4])
    CHAU = ['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]
    BUA = [['bua-vang', 'upperChest', dict(pos=[(i - 4) * 0.045, 0.05 - abs(i - 4) * 0.02, 0.13])] for i in range(9)]
    VL = lambda *h, **k: dict(dict(ma='vuong-lam-27t-truc-co', hd=list(h), cam=[CHAU]), **k)
    QN = lambda *h, bua=False, **k: dict(dict(ma='lam-phu-quai-nhan', hd=list(h), cam=BUA if bua else []), **k)
    TK = lambda *h, **k: dict(dict(ma='thi-khoi-a-moc', hd=list(h), bieucam_co=dict(angry=0.35)), **k)
    DA = lambda: dict(ma='thanh-nien-ao-hoa', da=[0.6, 0.59, 0.55], gan='tuong', co=24, hd=[tt([0, 0], 0, handL=[0.42, 1.1, 0.26], fingL='cam', handR=[-0.24, 0.86, 0.06], fingR='relax', head=[0.12, 0, 0])])
    TN = lambda: dict(ma='thanh-nien-ao-hoa', da=[0.27, 0.25, 0.33], hd=[dict(hd='toa-thien', vi=[0, -2], huong=0, cao=2.34)], khong_chop=True)
    BUONG = dict(handR=[-0.24, 0.84, 0.05], handL=[0.24, 0.84, 0.05], fingR='relax', fingL='relax')
    LOC_T = 'brightness(1.14) saturate(0.88) contrast(1.03)'; LOC_N = 'brightness(1.5) saturate(0.7) contrast(1.05)'
    for x in S:
        h = x.setdefault('hk', {}); x.setdefault('hu', []); h.pop('va', None); h.pop('rung', None); x['cham'] = None
        if x['boicanh'] == 'trong-tuong': h['loc'] = LOC_T; x['bc']['tn'] = 1
        if x['boicanh'] == 'trung-tam' and x['ma'] != 's38b': h['loc'] = LOC_N; x['bc'].update(quan_troi=-9); x['bc'].pop('cot8', None)
        if x['boicanh'] == 'ong-sao': h['loc'] = 'brightness(1.12) saturate(1.05)'
    RUNG = lambda ma, t, d=0.3: s[ma]['hk'].update(rung=[[t, d]])
    QC = [-20.5, -10.5]; HT = 108; VC = [-21.3, -9.2]; DV = [-8.79, -14.62]; DC = 15.69; QM = 37.6; TKV = [20, -22]
    # ---------- A, B: ngoài tượng ----------
    nv('s01', tuong=DA(), tk=TK(dung(TKV, -62, cao=QM)), vl=VL(dict(hd='toa-thien', vi=DV, huong=-90, cao=DC)), qn=QN(dung(QC, HT), bua=True))
    cat('s01', (0, canh([-34, 4, 4], [0, 13, -12], 54, [-31, 5, 2])), (3.2, canh([-12.2, 16.9, -12.2], [DV[0], 16.5, DV[1]], 40, [-11.9, 16.9, -12.5])), (6.0, canh([14.5, 38.6, -12.5], [20, 37.6, -22], 48, [15.0, 38.6, -13.4])))
    CHIN = ['do', 'vang', 'luc', 'lam', 'tim', 'trang', 'do2', 'tim2', 'lam2']
    XE = dict(handR=[-0.1, 1.2, 0.24], fingR='fist', handL=[0.1, 1.16, 0.24], fingL='fist', spine=[0.14, 0, 0]); TUNG = dict(handR=[-0.55, 1.02, 0.2], handL=[0.55, 1.02, 0.2], fingR='palm', fingL='palm', spine=[-0.14, 0, 0], head=[-0.12, 0, 0])
    q3 = QN(tt(QC, HT, **XE), tt(QC, HT, 0.9, **TUNG), khong_chop=True, bieucam=[[0.1, {'tro-mat': 0.5, 'nghien-rang': 0.6}], [0.9, {'nghien-rang': 0, 'angry': 0.7, 'aa': 0.7}]]); nv('s03', qn=q3)
    hu('s03', *[dict(loai='hat-linh', tam=[QC[0] + 0.5 * math.cos(i * .7), 1.0, QC[1] + 0.5 * math.sin(i * .7)], r=0.5, cao=1.9, n=22, mau=m, tu=0.95 + i * 0.05) for i, m in enumerate(CHIN)], dict(loai='hao-quang', nv='qn', tu=1.0, mau='vang'),
       *[dict(loai='vat-bay', ten='bua-vang', duong=[[0.9, QC[0] + 0.15, 1.3, QC[1] + 0.02 * i], [1.5, QC[0] + 0.9 * math.cos(i * .8), 1.9, QC[1] + 0.9 * math.sin(i * .8)], [3.6, QC[0] + 1.6 * math.cos(i * .8 + .6), 0.1, QC[1] + 1.6 * math.sin(i * .8 + .6)]], co=1.0) for i in range(9)])
    cat('s03', (0, M('qn', -24, 1.05)), (0.9, NG('qn', -20, 2.9, 46, -0.35, 0.05))); RUNG('s03', 0.95, 0.3)
    BV = dict(handR=[-0.2, 1.05, 0.3], handL=[0.25, 0.86, -0.1], fingR='fist', fingL='relax', spine=[0.2, 0, 0])
    Q0 = [DV[0] - 0.9, DV[1] + 0.25]
    nv('s04', tuong=DA(), qn=QN(dict(hd='dung-kiem', duong=[[0, QC[0], 0, QC[1]], [1.3, Q0[0] - 0.6, DC + 0.9, Q0[1]], [1.6, Q0[0], DC, Q0[1]]], lech=0, p=BV), tt(Q0, 90, 1.6, cao=DC, handR=[-0.1, 1.05, 0.45], handL=[0.12, 1.0, 0.45], fingR='palm', fingL='palm', spine=[0.25, 0, 0]), dict(hd='dung-kiem', duong=[[2.7, Q0[0], DC, Q0[1]], [4.0, VC[0] + 0.9, 0, VC[1] - 0.5]], lech=0, t0=2.7, p=BV), bieucam_co=dict(angry=0.6)),
       vl=VL(dict(hd='toa-thien', vi=DV, huong=-90, cao=DC), dict(hd='dung-kiem', duong=[[2.7, DV[0], DC, DV[1]], [4.0, VC[0], 0, VC[1]]], lech=0, t0=2.7, p=dict(handR=[-0.24, 0.9, 0.1], handL=[0.24, 0.9, 0.1], fingR='relax', fingL='relax', spine=[-0.1, 0, 0]))))
    s['s04']['bc']['vong_do'] = [-3, 1.5]; hu('s04', loe([DV[0], DC + 1, DV[1]], 1.45, 'do', 0.5), *[dict(loai='hat-linh', tam=[DV[0], DC + 0.4, DV[1]], r=1.6, cao=1.5, n=30, mau='do', tu=1.5, den=2.6)], bui([VC[0], 0.1, VC[1]], 3.95, 0.8))
    cat('s04', (0, canh([-27, 1.4, -5.5], [-13, 9, -12.5], 60)), (1.3, canh([-13.2, 17.2, -11.2], [-9.2, 16.5, -14.4], 48, [-12.9, 17.1, -11.5])), (2.75, canh([-26, 1.2, -6], [-14, 7.5, -12], 58, [-26, 1.2, -6], [-20.5, 1.6, -9.5])))
    V5, Q5 = VC, [-20.4, -9.9]
    nv('s05', tuong=DA(), vl=VL(dung(V5, 130), khong_chop=True, bieucam=[[0, {'surprised': 0.5}], [1.7, {'surprised': 0, 'nhiu-may': 0.6, 'lanh-lung': 0.3}]], nhin=[[0, 'nv:qn'], [1.5, [-14, 9, -4]]]), qn=QN(dung(Q5, -50), khong_chop=True, bieucam_co={'sad': 0.5, 'surprised': 0.5, 'nhiu-may': 0.4}, nhin=[[0, 'nv:vl']]))
    cat('s05', (0, M('vl', -26, 1.05)), (1.9, M('qn', 24, 1.1)))
    KV = [-16.55, 1.25, -11.9]  # mặt vách phía −x của chân tượng
    nv('s06', qn=QN(tt([-18.0, -11.6], 95, handR=[-0.08, 1.16, 0.3], handL=[0.08, 1.16, 0.3], fingR='chi', fingL='chi'), tt([-18.0, -11.6], 95, 0.7, handR=[-0.1, 1.2, 0.58], handL=[0.1, 1.2, 0.58], fingR='palm', fingL='palm', spine=[0.14, 0, 0]), di([-18.0, -11.6], [-16.1, -11.9], 2.5, 3.1), dict(hd='dung', vi=[200, 200], huong=0, t0=3.1)),
       vl=VL(dung([-18.6, -10.7], 110), di([-18.6, -10.7], [-16.1, -11.8], 2.7, 3.5), dict(hd='dung', vi=[200, 200], huong=0, t0=3.5), nhin=[[0, 'nv:qn']]))
    hu('s06', dict(loai='xoay-den', vi=KV, huong=-90, r=1.45, tu=0.9, den=3.9), *[dict(loai='hat-linh', tam=[KV[0] - 0.3, 0.6, KV[2]], r=1.0, cao=1.4, n=26, mau='tim', tu=1.0)])
    cat('s06', (0, NG('qn', -40, 1.9, 42, 0.1, 0)), (1.5, canh([-21.4, 1.6, -9.3], [-16.6, 1.2, -11.9], 46, [-20.9, 1.55, -9.6])))
    s['s07']['bc'] = dict(quan_troi=-9, len=[3.9, -0.3], cot8=-3, cot_sang=0.5); nv('s07', tuong=DA()); hu('s07', dict(loai='khoi', vi=[0, 0.2, -12], cao=9, n=46, co=4.5, a=0.42, gio=0.4, mau=[0.3, 0.3, 0.36]), dict(loai='khoi', vi=[-10, 0.2, -6], cao=5, n=30, co=3.2, a=0.4, gio=0.5, mau=[0.33, 0.32, 0.38])); cat('s07', (0, canh([-34, 5, 5], [0, 12, -12], 58, [-34, 5, 5], [0, 9, -12]))); RUNG('s07', 0.2, 3.2)
    TM = lambda vi, h, cao: dict(ma='thi-mi', hd=[tt(vi, h, cao=cao, handR=[-0.1, 1.0, 0.3], handL=[0.1, 1.02, 0.3], fingR='cam', fingL='cam', spine=[0.25, 0, 0])], bieucam_co={'cuoi-khay': 0.8, 'angry': 0.2})
    nv('s08', tk=TK(dung(TKV, -62, cao=QM), bieucam_co={'lanh-lung': 0.8}), tm=TM([21.3, -20.9], -75, QM)); hu('s08', dict(loai='khoi', vi=[21.3, QM + 0.2, -20.9], cao=1.8, n=14, co=0.45, a=0.28, mau=[0.34, 0.38, 0.22]))
    cat('s08', (0, canh([17.6, 41.0, -17.4], [20.5, 38.2, -21.6], 42, [17.9, 40.8, -17.8])), (2.4, M('tm', 24, 1.1)), )
    hu('s09', dict(loai='than-thuc', vi=[20, 1, -22], r=90, tu=1.9)); nv('s09', tuong=DA(), tk=TK(dung(TKV, -62, cao=QM), nhin=[[0, [-14, 8, 0]]], khong_chop=True, bieucam_co={'lanh-lung': 0.8})); cat('s09', (0, M('tk', 24, 1.1, 32)), (1.8, canh([34, 52, 26], [0, 6, -12], 56, [30, 50, 24])))
    # ---------- C: trong tượng ----------
    V, Q = [-1.45, 0.7], [1.15, 0.45]; VP = [V[0] - 0.55, V[1] + 0.15]
    VAI = [0.2, 1.17, 0.0]  # Ngô Vũ ngồi vai trái A Ngốc (phía máy)
    NVU = lambda *h, **k: dict(dict(ma='ngo-vu', co=0.3, hd=list(h)), **k)
    def NGOI(t0=None, **p): return tt([0, 0], 0, t0, **dict(dict(footL=[0.1, 0.42, 0.34], footR=[-0.1, 0.42, 0.34], kneeL=[0.1, 0, 1], kneeR=[-0.1, 0, 1], drop=0.0, handL=[0.14, 0.86, 0.2], handR=[-0.14, 0.86, 0.2], fingL='relax', fingR='relax'), **p))
    NVV = lambda *h, **k: NVU(*(h or [NGOI()]), theo_nv=dict(nv='qn', lech=VAI), **k)
    PK = lambda P, tu=0, **k: dict(dict(loai='phi-kiem-la', duong=P, mau=[[0, 'luc']], co=0.55, sang=0.2, tu=tu), **k)
    KV0 = [VP[0] + 0.55, 1.62, VP[1] - 0.45]; PKD = PK([[0, *KV0], [60, KV0[0] + 0.05, KV0[1], KV0[2]]])
    TNC = [0, 2.95, -2]
    CAUV = [0.55, 1.45, 0.55]; CAU = dict(loai='qua-cau', vi=CAUV, mau=[1, 0.9, 0.6], r=0.085)
    TKM = lambda *h, **k: TK(*(h or [dung([60, 0.1], -28, cao=3.6)]), **k); TMM = lambda: TM([61.2, 0.5], -35, 3.6)
    def man(ma, **k): s[ma]['bc'].update(man=k.pop('man', [-3, 99]), song=1); s[ma]['nv'].update(tk=TKM(**k), tm=TMM())
    nv('s10', vl=VL(di([-3.6, 1.6], [-2.1, 1.0], 0, 1.3), dung([-2.1, 1.0], 100, t0=1.3), nhin=[[0.6, [4, 3, -4]], [2.3, [2, 3.6, 3]], [3.9, [2, 3.2, 0]]], bieucam=[[1.0, dict(surprised=0.5)]]), qn=QN(dung(Q, -30), nhin=[[0, TNC]]), tn=TN())
    cat('s10', (0, canh([-3.9, 2.0, 5.2], [0.1, 1.9, -1.2], 58, [-4.1, 2.4, 5.7])), (2.5, M('vl', -28, 1.15, 33)))
    nv('s11', tn=TN()); cat('s11', (0, canh([1.3, 1.7, 1.6], [0, 2.9, -2], 46, [1.0, 1.9, 1.2])), (2.6, canh([0.55, 3.35, -0.5], [0, 3.28, -2], 34, [0.45, 3.35, -0.7])))
    nv('s12', vl=VL(dung(V, 110), nhin=[[0, [3.2, 1.9, -3.4]]]), qn=QN(dung(Q, 150), nhin=[[0, [3.2, 1.9, -3.4]]])); man('s12', man=[0.4, 99]); cat('s12', (0, canh([-2.6, 1.75, 2.7], [2.0, 1.7, -2.4], 50, [-2.5, 1.75, 2.5])), (2.2, canh([2.35, 1.9, -0.9], [3.2, 1.9, -3.4], 48, [2.4, 1.9, -1.1])))
    nv('s13', qn=QN(tt(Q, 60, handR=[-0.1, 1.0, 0.24], handL=[0.1, 1.0, 0.24], fingR='fist', fingL='fist', spine=[0.12, 0, 0]), khong_chop=True, bieucam_co={'nghien-rang': 0.7, 'angry': 0.6, 'sad': 0.3}, nhin=[[0, [4.0, 1.7, 1.6]]])); cat('s13', (0, M('qn', -26, 1.05))); s['s13']['hk']['rung'] = [[0.2, 3.2]]; s['s13']['hk']['rung_manh'] = 0.3
    nv('s14', tk=TK(dung(TKV, -62, cao=QM), nhin=[[0, [-6, 14, -6]]], bieucam_co={'lanh-lung': 0.6}), tm=TM([21.3, -20.9], -75, QM)); cat('s14', (0, canh([17.9, 40.8, -17.6], [20.5, 38.2, -21.6], 40, [18.1, 40.6, -17.9])), (2.7, M('tk', 24, 1.05)))
    nv('s15', vl=VL(dung(V, 60), dung(V, 96, t0=0.2, tu_huong=60, xoay=0.5), nhin=[[0.2, 'nv:qn']], bieucam_co={'lanh-lung': 0.5, 'nhiu-may': 0.3}), qn=QN(dung(Q, -95), khong_chop=True, bieucam_co={'surprised': 0.5, 'sad': 0.2}, nhin=[[0, 'nv:vl']])); hu('s15'); cat('s15', (0, M('vl', -26, 1.05)), (2.2, M('qn', 26, 1.1)))
    nv('s16', vl=VL(dung(V, 96), tt(V, 130, 0.35, head=[-0.3, 0, 0], **BUONG), nhin=[[0.2, TNC]], bieucam=[[0.45, dict(aa=0.7, angry=0.5)], [1.6, dict(aa=0)]]), qn=QN(dung(Q, -95)), tn=TN())
    hu('s16', PK([[0.7, V[0] + 0.12, 1.5, V[1] - 0.1], [1.25, -0.7, 2.2, -0.7], [1.5, TNC[0] - 0.3, TNC[1], TNC[2] + 0.5]], 0.7), loe([V[0] + 0.14, 1.5, V[1] - 0.1], 0.68, 'luc', 0.16)); cat('s16', (0, M('vl', -30, 0.95)), (0.85, canh([1.5, 1.35, 2.7], [-0.75, 1.95, -0.5], 52)))
    nv('s17', tn=TN()); hu('s17', PK([[0, -1.3, 2.5, 0.0], [0.5, -0.7, 2.8, -0.9], [0.75, -0.6, 2.85, -1.0], [0.85, -0.25, 2.9, -1.6], [1.15, -0.08, 2.92, -1.8]], 0, den=1.3), loe([-0.6, 2.85, -1.0], 0.72, 'luc', 0.2), loe([-0.25, 2.9, -1.6], 0.86, 'luc', 0.2), loe(TNC, 1.15, 'tim', 0.55), dict(loai='hao-quang', nv='tn', tu=0.3, mau='tim'), dict(loai='khoi', vi=[0, 2.5, -1.7], cao=1.2, n=26, co=0.5, a=0.4, gio=0.3, mau=[0.5, 0.3, 0.85]), dict(loai='hat-linh', tam=[0, 2.4, -1.8], r=0.9, cao=1.4, n=60, mau='tim', tu=1.15))
    cat('s17', (0, canh([-1.9, 2.6, 0.9], [-0.2, 2.9, -1.7], 44)), (1.1, canh([0.9, 2.7, 0.2], [0, 2.95, -2], 46, [1.0, 2.7, 0.4]))); RUNG('s17', 1.15, 0.4)
    nv('s18', vl=VL(dung(V, 120), tt(V, 100, 0.9, handR=[-0.14, 1.28, 0.5], fingR='chi', handL=[0.24, 0.84, 0.05]), nhin=[[0, TNC], [1.5, CAUV]], bieucam_co={'nhiu-may': 0.5}), qn=QN(dung(Q, -40), nhin=[[0, TNC], [1.5, CAUV]], bieucam_co=dict(surprised=0.5)), tn=TN())
    hu('s18', dict(loai='qua-cau', duong=[[0.2, *TNC], [1.2, 1.4, 2.6, -1.0], [2.2, 0.2, 2.2, 0.2], [3.3, *CAUV]], mau=[1, 0.9, 0.6], r=0.085, tu=0.2), PK([[0.5, 0, 2.9, -1.7], [1.5, 1.3, 2.7, -1.0], [2.5, 0.0, 2.3, 0.0], [3.6, CAUV[0] - 0.55, CAUV[1] + 0.1, CAUV[2]]], 0.5)); cat('s18', (0, canh([-2.9, 1.7, 3.6], [0.1, 2.0, -0.8], 54)), (2.2, canh([-2.3, 1.75, 1.9], [0.7, 1.5, 0.3], 44)))
    nv('s19', qn=QN(dung(Q, -95), tt(Q, -95, 0.8, handR=[-0.12, 1.2, 0.55], fingR='chi', handL=[0.26, 0.95, 0.12], fingL='fist', spine=[0.1, 0, 0]), bieucam=[[0.3, {'nghien-rang': 0.5, 'angry': 0.7}]], nhin=[[0, 'nv:vl']])); cat('s19', (0, NG('qn', 24, 1.45, 42, 0.12, 0.05)), (2.4, M('qn', 26, 1.0)))
    nv('s20', vl=VL(dung(V, 92), nhin=[[0, CAUV]], bieucam_co=dict(surprised=0.35)), qn=QN(dung(Q, -95), nhin=[[0, CAUV]])); KEP = PK([[0, CAUV[0] - 0.55, CAUV[1] + 0.1, CAUV[2]], [60, CAUV[0] - 0.5, CAUV[1] + 0.1, CAUV[2]]]); hu('s20', CAU, KEP)
    cat('s20', (0, canh([CAUV[0] - 0.55, 1.6, CAUV[2] + 1.15], [CAUV[0] - 0.05, 1.46, CAUV[2]], 40)), (2.6, M('vl', -26, 1.05)), (4.6, canh([-0.4, 1.5, 3.2], [0.1, 1.35, 0.5], 46)))
    NB = [CAUV[0], CAUV[2]]; NBC = 1.22
    VAY = dict(handR=[-0.05, 1.0, 0.22], handL=[0.05, 1.0, 0.22], fingR='om', fingL='om')
    nv('s21', nv=NVU(dict(hd='dung', vi=[200, 200], huong=0), tt(NB, -90, 1.9, cao=NBC, spine=[0.1, 0, 0], **VAY), *[tt([NB[0] + 0.1 * (-1) ** i, NB[1] + 0.05 * i], -90, 2.5 + i * 0.45, cao=NBC + 0.06 * (i % 2), spine=[0.5 if i % 2 == 0 else 0.0, 0, 0], **VAY) for i in range(6)], bieucam_co={'sad': 0.5, 'surprised': 0.4}, khong_chop=True))
    hu('s21', dict(loai='hut-tui', vao=CAUV, tu_vi=[CAUV[0], 2.5, CAUV[2] - 2], r=3.5, tu=0.1, den=2.0), dict(CAU, den=2.0), dict(loai='hat-linh', tam=[NB[0], NBC, NB[1]], r=0.35, cao=0.6, n=70, mau='vang', tu=0.6, den=2.8), loe(CAUV, 1.85, 'vang2', 0.35), PK([[0, CAUV[0] - 0.55, 1.55, CAUV[2]], [2.6, CAUV[0] - 0.5, 1.55, CAUV[2]], [3.2, CAUV[0] - 0.15, 1.75, CAUV[2] - 0.3], [3.9, CAUV[0] + 0.35, 1.5, CAUV[2] - 0.2], [5, CAUV[0] - 0.4, 1.6, CAUV[2] + 0.1]], co=0.4))
    cat('s21', (0, canh([-0.5, 1.6, 2.3], [CAUV[0], 1.5, CAUV[2]], 44, [-0.3, 1.58, 2.0])), (2.45, canh([-0.35, 1.5, 1.35], [NB[0], 1.42, NB[1]], 36)))
    NVD = lambda **k: NVU(tt(NB, -90, cao=NBC, spine=[0.1, 0, 0], **VAY), **dict(dict(bieucam_co={'sad': 0.5}), **k)); QB = [0.95, 0.15]
    nv('s22', qn=QN(dung(Q, -95), di(Q, QB, 0.3, 0.9), tt(QB, -95, 0.9, handR=[-0.3, 1.08, 0.4], fingR='palm', handL=[0.34, 1.0, 0.3], fingL='fist', spine=[0.16, 0, 0]), bieucam=[[0.2, {'angry': 0.8, 'aa': 0.8}]]), nv=NVD(), vl=VL(dung(V, 92))); hu('s22', PK([[0, CAUV[0] - 0.55, 1.62, CAUV[2]], [60, CAUV[0] - 0.5, 1.62, CAUV[2]]])); cat('s22', (0, canh([-1.5, 1.6, 2.3], [0.75, 1.3, 0.3], 42, [-1.3, 1.6, 2.1])))
    nv('s23', vl=VL(dict(hd='di', tu=V, den=VP, t0=0, t1=0.9, lui=True), tt(VP, 92, 0.9, handR=[-0.24, 1.04, 0.3], fingR='chi', handL=[0.24, 0.84, 0.05]), bieucam_co={'lanh-lung': 0.5, 'nhiu-may': 0.4}, nhin=[[0, CAUV]])); hu('s23', PK([[0, 0.3, 1.6, 0.4], [1.3, KV0[0] + 0.1, 1.62, KV0[2] + 0.1], [1.5, *KV0], [1.7, KV0[0] + 0.03, KV0[1], KV0[2]], [60, KV0[0] + 0.06, KV0[1], KV0[2]]])); cat('s23', (0, NG('vl', -30, 2.4, 44, 0.1, 0)), (1.9, M('vl', -28, 1.1)))
    BD = lambda vl=None, qn=None, nvu=None: dict(vl=VL(dung(VP, 92), **(vl or dict(bieucam_co={'lanh-lung': 0.5}))), qn=QN(dung(Q, -95), **(qn or {})), nv=NVV(**(nvu or {})))
    nv('s24', vl=VL(dung(VP, 92)), nv=NVD(), qn=QN(dung(Q, -95), bieucam=[[0.3, {'angry': 0.7, 'nhiu-may': 0.5}], [2.3, {'angry': 0, 'sad': 0.8}]], nhin=[[0, 'nv:vl']])); hu('s24', PKD); cat('s24', (0, canh([-0.7, 1.55, 2.5], [0.8, 1.4, 0.45], 42)), (2.1, M('qn', 26, 1.05)))
    nv('s25', vl=VL(dung(VP, 92)), qn=QN(dung(Q, -95), bieucam=[[0, {'angry': 0.5}], [2.6, {'angry': 0, 'relaxed': 0.5}]], nhin=[[0, 'nv:vl'], [2.4, 'nv:nv'], [4.2, 'nv:vl']]), nv=NVU(tt(NB, -90, cao=NBC, **VAY), dict(hd='dung-kiem', t0=0.5, duong=[[0.5, NB[0], NBC, NB[1]], [1.0, 0.95, 1.6, 0.7], [1.5, Q[0], VAI[1], Q[1] + 0.2]], lech=0, p=VAY), tt([Q[0], Q[1] + 0.2], -95, 1.5, cao=VAI[1], **{k: v for k, v in NGOI()['p'].items()}), bieucam_co={'mim-cuoi-nhe': 0.5, 'sad': 0.3}))
    hu('s25'); cat('s25', (0, canh([-0.8, 1.6, 2.6], [0.9, 1.45, 0.5], 42)), (1.7, canh([-0.1, 1.66, 1.75], [Q[0] - 0.02, 1.55, Q[1] + 0.12], 36)))
    # ---------- D, E: góc dùng chung cho đoạn kể ----------
    def NV1(goc=22, xa=0.62, fov=30, lech=-0.03): return M('nv', goc - 14, xa * 0.8, 31, lech)  # gần chính diện để đầu A Ngốc ra ngoài khung
    HAI = canh([-0.15, 1.62, 1.6], [1.05, 1.5, 0.52], 38, [-0.05, 1.62, 1.5])        # Ngô Vũ + mặt A Ngốc
    OTS = canh([-2.75, 1.72, 1.55], [0.9, 1.42, 0.35], 38, [-2.65, 1.72, 1.5])       # qua vai Vương Lâm
    DOI = canh([-0.5, 1.45, 4.0], [-0.35, 1.3, 0.2], 46, [-0.3, 1.45, 3.9])          # hai bên đối diện
    TOANC = canh([-3.6, 2.5, 5.0], [0, 1.7, -1.0], 56, [-3.3, 2.5, 4.7])             # toàn cảnh có thạch nhân + màn sáng
    THAP = canh([-0.5, 0.75, 2.3], [1.0, 1.5, 0.45], 46, [-0.4, 0.75, 2.2])          # góc thấp A Ngốc + Ngô Vũ
    VLG = M('vl', -26, 1.05); VLN = M('vl', -38, 1.5, 36, -0.16); QNG = M('qn', 26, 1.05); OTN = canh([1.75, 1.78, 1.35], [-1.9, 1.5, 0.75], 36)  # qua vai A Ngốc nhìn Vương Lâm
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
    def ke(ma, *goc):  # chia đều shot dài cho các góc, cắt ở chỗ lặng
        dai = G[ma]['dai']; n = len(goc); cat(ma, *[(0 if i == 0 else ngat(ma, dai * i / n), g) for i, g in enumerate(goc)])
        coTN = any(g in (TOANC,) for g in goc)
        if coTN: s[ma]['nv']['tn'] = TN(); man(ma)
    TAYK = [dict(handR=[-0.24, 1.02, 0.28], fingR='palm'), dict(handR=[-0.14, 0.86, 0.2]), dict(handL=[0.24, 1.0, 0.26], fingL='palm'), dict(handR=[-0.1, 1.05, 0.26], handL=[0.1, 1.03, 0.26], fingR='relax', fingL='relax')]
    def NOI(ma, bc, lay=False):  # Ngô Vũ kể: đổi tay, nghiêng đầu theo nhịp
        d = G[ma]['dai']; H = [NGOI()] + [NGOI(round(0.8 + i * 2.6, 2), head=[0.06 * math.sin(i * 2.1), 0.14 * math.sin(i * 1.3), 0.08 * math.cos(i * 1.7)], spine=[0.06 + 0.05 * math.sin(i), 0, 0], **TAYK[(i + len(ma)) % 4]) for i in range(int(d / 2.6) + 1)]
        return NVV(*H, bieucam=bc if isinstance(bc, list) else [[0, bc]])
    NH = [[0, 'nv:vl']]
    def ban(ma, bc, vl=None, qn=None): s[ma]['nv'] = dict(vl=VL(dung(VP, 92), nhin=[[0, 'nv:nv']], **(vl or dict(bieucam_co={'lanh-lung': 0.5}))), qn=QN(dung(Q, -95), **(qn or dict(nhin=NH))), nv=dict(NOI(ma, bc), nhin=NH)); hu(ma)
    def hoi(ma, bc, *goc):  # Vương Lâm hỏi
        s[ma]['nv'] = dict(vl=VL(dung(VP, 92), nhin=[[0, 'nv:nv']], bieucam=bc if isinstance(bc, list) else [[0, bc]]), qn=QN(dung(Q, -95), nhin=NH), nv=NVV(nhin=NH, bieucam_co=dict(sad=0.4))); hu(ma); ke(ma, *goc)
    ban('s26', {'mim-cuoi-nhe': 0.3, 'sad': 0.3}); ke('s26', HAI)
    nv('s27', tk=TK(dung(TKV, -62, cao=QM), nhin=[[0, [-6, 12, -6]]], bieucam=[[0.3, dict(aa=0.8, angry=0.5)], [1.6, dict(aa=0.2)]]), tuong=DA()); hu('s27', dict(loai='man-sang', vi=[20, QM + 1, -22], r=3, tu=0.4, khu=1.5, mau=0x8060a0)); cat('s27', (0, M('tk', 24, 1.05)), (1.5, canh([-30, 6, 6], [2, 15, -12], 58, [-29.5, 6, 5.6]))); RUNG('s27', 1.6, 0.9)
    KHI = dict(handR=[-0.07, 1.0, 0.24], handL=[0.07, 1.0, 0.24], fingR='chi', fingL='chi')
    s['s28']['nv'] = dict(vl=VL(dung(VP, 92)), qn=QN(dung(Q, -95)), nv=NVV(NGOI(), NGOI(0.3, **KHI), bieucam=[[0, {'nhiu-may': 0.6}], [0.8, dict(aa=0.6, angry=0.3)], [2.3, dict(aa=0)]], nhin=[[0, 'nv:vl'], [0.5, [-0.6, 3.4, 3.0]]])); hu('s28', dict(loai='phun-khi', nv='nv', den_vi=[-1.2, 3.6, 2.6], tu=0.8, den=2.3, mau=[0.6, 0.3, 1.0], day=0.025, xoan=2), dict(loai='hat-linh', tam=[-1.0, 2.6, -2.5], r=3.2, cao=3, n=90, mau='tim', tu=1.6)); cat('s28', (0, NV1(26, 0.7, 34)), (2.0, TOANC)); s['s28']['nv']['tn'] = TN(); man('s28')
    nv('s29', tuong=DA(), tk=TK(dung(TKV, -62, cao=QM), tt(TKV, -62, 0.4, cao=QM, handR=[-0.2, 1.24, 0.55], fingR='cam', handL=[0.24, 0.84, 0.05]), tt(TKV, -62, 1.5, cao=QM, handR=[-0.08, 1.14, 0.34], handL=[0.08, 1.14, 0.34], fingR='chi', fingL='chi'), tt(TKV, -62, 2.1, cao=QM, handR=[-0.22, 1.16, 0.3], handL=[0.12, 1.02, 0.34], fingR='palm', fingL='chi'), tt(TKV, -62, 2.7, cao=QM, handR=[-0.1, 1.05, 0.34], handL=[0.24, 1.18, 0.3], fingR='chi', fingL='palm'), bieucam_co={'nghien-rang': 0.4, 'angry': 0.5})); hu('s29', loe([19.3, QM + 1.2, -21.3], 1.5, 'tim', 0.2), loe([19.3, QM + 1.2, -21.3], 2.1, 'tim', 0.2), loe([19.3, QM + 1.2, -21.3], 2.7, 'tim', 0.2)); cat('s29', (0, NG('tk', 26, 2.0, 42, 0.05, 0.02)), (2.9, canh([-30, 6, 6], [2, 15, -12], 58, [-29.5, 6, 5.6]))); RUNG('s29', 2.9, 1.0)
    ban('s30', [[0, {'tho-doc': 0.6, 'sad': 0.4}]]); ke('s30', NV1(), HAI)
    ban('s31', {'sad': 0.35}); ke('s31', NV1(18, 0.66, 32), VLN); s['s31']['nv']['vl'] = VL(dung(VP, 92), tt(VP, 92, 3.0, head=[0, 0.32, 0], **BUONG), tt(VP, 92, 3.5, head=[0, -0.3, 0], **BUONG), tt(VP, 92, 4.0, head=[0, 0.1, 0], **BUONG), bieucam_co={'lanh-lung': 0.5})
    ban('s32', [[0, {'sad': 0.4}], [10, {'mim-cuoi-nhe': 0.5, 'sad': 0.2}]]); hu('s32', PKD); ke('s32', HAI, OTS, NV1(24, 0.6), DOI)
    VLC = M('vl', -62, 1.15, 31); VLT = M('vl', -34, 1.25, 34, -0.02, -0.38); VLR = M('vl', -12, 1.7, 38, -0.2)  # nghiêng mặt / góc thấp / lệch rộng — đổi góc cận Vương Lâm, không lặp một góc suốt tập
    hoi('s33', {'nhiu-may': 0.5, 'lanh-lung': 0.3}, VLG, OTN)
    ban('s34', [[0, {'sad': 0.7}], [6, {'sad': 0.3, 'nhiu-may': 0.3}]]); ke('s34', NV1(20, 0.64), VLN, HAI, DOI)
    HAC = lambda vi, h: dict(ma='hac-y-nhan', hd=[tt(vi, h, handR=[-0.08, 1.14, 0.3], handL=[0.08, 1.14, 0.3], fingR='chi', fingL='chi')])
    s['s34b']['nv'] = dict(a=HAC([-1.5, 0.5], 75), b=dict(ma='thi-khoi-a-moc', hd=[tt([0.35, 0.1], -75, handR=[-0.2, 0.84, 0.05], handL=[0.2, 0.84, 0.05], head=[0.25, 0, 0])], bieucam_co=dict(blink=1))); s['s34b']['bc'] = dict(han=0.6); hu('s34b', dict(loai='hao-quang', nv='b', tu=0.6, mau='tim'), dict(loai='phun-khi', tu_vi=[-1.2, 1.15, 0.45], den_vi=[0.25, 1.3, 0.12], tu=0.4, den=2.3, mau=[0.6, 0.35, 1.0], day=0.03, xoan=2)); cat('s34b', (0, canh([-0.9, 1.5, 3.2], [-0.5, 1.15, 0.2], 42, [-0.7, 1.5, 3.0])))
    hoi('s35', {'lanh-lung': 0.8}, VLC)
    ban('s36', [[0, {'sad': 0.6}], [8, {'sad': 0.3, 'nghien-rang': 0.4}], [15, {'nghien-rang': 0, 'sad': 0.9}]]); ke('s36', NV1(24, 0.62), HAI, VLG, THAP)
    s['s36b']['nv'] = dict(a=dict(ma='thi-mi', hd=[dict(hd='toa-thien', vi=[0.2, 0], huong=70)], mau=[0.72, 0.64, 0.86], bieucam=[[0, dict(blink=1)], [1.25, {'blink': 0, 'dau-don': 0.9}]]), tk=TK(dung([-0.95, -0.2], 82), tt([-0.55, -0.1], 82, 1.0, handR=[-0.1, 0.92, 0.55], fingR='palm', spine=[0.24, 0, 0]))); hu('s36b', loe([-0.05, 0.85, 0], 1.15, 'tim', 0.4)); cat('s36b', (0, canh([1.5, 1.1, 2.3], [-0.2, 0.9, -0.05], 44)))
    nv('s37', vl=VL(dung(VP, 92), nhin=[[0, [3.2, 1.9, -3.4]]]), qn=QN(dung(Q, 150), nhin=[[0, [3.2, 1.9, -3.4]]]), nv=NVV(nhin=[[0, [3.2, 1.9, -3.4]]], bieucam_co={'sad': 0.4, 'surprised': 0.4}), tn=TN()); man('s37'); hu('s37'); cat('s37', (0, canh([2.3, 1.9, -0.8], [3.2, 1.9, -3.4], 50)), (1.9, TOANC)); RUNG('s37', 1.9, 0.5)
    ban('s38', [[0, {'sad': 0.6}], [7, {'sad': 0.2, 'nghien-rang': 0.4, 'angry': 0.3}], [14, {'nghien-rang': 0, 'angry': 0, 'sad': 0.8}]]); ke('s38', HAI, NV1(20, 0.6), OTS, VLG, DOI)
    s['s38b']['bc'] = dict(); s['s38b']['boicanh'] = 'phe-tich'; s['s38b']['nv'] = dict(a=dict(ma='thi-mi', hd=[dict(hd='nga', vi=[0.6, 0.3], huong=-60, day=0.6, t0=0.2)], mau=[0.72, 0.64, 0.86]), tk=TK(tt([-1.3, -0.3], 75, handR=[-0.16, 1.24, 0.5], fingR='cam', handL=[0.24, 0.86, 0.05]), bieucam_co={'cuoi-khay': 0.7})); hu('s38b', dict(loai='qua-cau', duong=[[0.9, 0.6, 0.5, 0.3], [1.5, 1.2, 1.6, 0.1], [2.6, 4.6, 3.4, -1.6]], mau=[1, 0.9, 0.6], r=0.1, tu=0.9), loe([0.6, 0.5, 0.3], 0.9, 'vang2', 0.35)); cat('s38b', (0, canh([-0.4, 1.3, 3.6], [0.3, 1.0, 0], 48))); s['s38b']['hk']['loc'] = s['s36b']['hk'].get('loc')
    ban('s39', {'sad': 0.8}); s['s39']['nv']['nv']['nhin'] = [[0, 'nv:vl'], [0.6, [3.2, 1.9, -3.4]], [5.5, 'nv:vl']]; man('s39'); ke('s39', NV1(22, 0.62), canh([2.55, 1.95, -1.3], [3.35, 1.95, -3.4], 42), HAI)
    hoi('s40', [[0, {'cuoi-khay': 0.5, 'lanh-lung': 0.3}]], VLG, OTN)
    ban('s41', [[0, {'tho-doc': 0.6, 'sad': 0.5}], [7, {'tho-doc': 0, 'sad': 0.3, 'nhiu-may': 0.4}]]); hu('s41', PKD); ke('s41', NV1(24, 0.64), HAI, VLN, THAP, OTS)
    hoi('s42', {'nhiu-may': 0.4, 'lanh-lung': 0.3}, VLT)
    ban('s43', {'sad': 0.4}); ke('s43', HAI, NV1(20, 0.6), DOI, VLG, QNG); s['s43']['nv']['tn'] = TN()
    hoi('s44', {'nhiu-may': 0.3, 'nhin-xeo': 0.3}, OTN)
    ban('s45', [[0, {'sad': 0.8}]]); ke('s45', NV1(22, 0.6), HAI, VLN, THAP)
    ban('s46', {'mim-cuoi-nhe': 0.3, 'sad': 0.6}, qn=dict(nhin=[[0, 'nv:vl'], [1.5, [0.2, 0.3, 1.2]]], bieucam_co={'sad': 0.7})); ke('s46', HAI, QNG)
    ban('s47', {'sad': 0.3, 'nhiu-may': 0.2}); hu('s47', PKD); ke('s47', OTS, NV1(24, 0.62), VLG, HAI)
    hoi('s48', {'lanh-lung': 0.4}, VLG, QNG); s['s48']['nv']['vl']['nhin'] = [[0, 'nv:nv'], [0.9, 'nv:qn']]
    ban('s49', [[0, {'sad': 0.4}], [10, {'dau-don': 0.5}], [15, {'dau-don': 0, 'mim-cuoi-nhe': 0.5}]], qn=dict(nhin=[[0, 'nv:vl'], [16, 'nv:nv']], bieucam=[[0, {}], [16, {'relaxed': 0.6}]])); ke('s49', HAI, QNG, NV1(20, 0.6), DOI, THAP)
    s['s49b']['bc']['tn'] = 1; s['s49b']['hk']['loc'] = s['s36b']['hk'].get('loc'); nv('s49b', qn=QN(dict(hd='nam', vi=[0.6, 0.2], huong=90, cao=0.05), bieucam=[[0, dict(blink=1)], [1.6, dict(blink=0, surprised=0.5)]])); hu('s49b', dict(loai='qua-cau', duong=[[0.1, -1.6, 1.5, 1.2], [0.9, 0.6, 0.5, 0.2], [1.3, 0.2, 0.6, 0.4], [2.6, -1.8, 1.8, 1.4]], mau=[1, 0.9, 0.6], r=0.085), loe([0.5, 0.5, 0.2], 0.95, 'vang2', 0.35)); cat('s49b', (0, canh([-1.0, 1.3, 2.4], [0.3, 0.4, 0.2], 44)))
    ban('s50', [[0, {'sad': 0.7}], [4.5, {'sad': 0.1, 'mim-cuoi-nhe': 0.8}]]); ke('s50', NV1(22, 0.6), OTS)
    ban('s51', {'sad': 0.9}); ke('s51', NV1(18, 0.56, 28))
    # ---------- F: lời cầu ----------
    LAY = [NGOI()] + [NGOI(0.5 + i * 0.9, spine=[0.42 if i % 2 == 0 else 0.05, 0, 0], handR=[-0.05, 1.0, 0.22], handL=[0.05, 1.0, 0.22], fingR='om', fingL='om') for i in range(8)]
    ban('s52', {'sad': 0.8}); s['s52']['nv']['nv'] = NVV(*LAY, nhin=NH, bieucam_co={'sad': 0.8}); ke('s52', HAI, VLC)
    hoi('s53', {'nhiu-may': 0.4, 'lanh-lung': 0.2}, VLR)
    ban('s54', {'mim-cuoi-nhe': 0.3, 'sad': 0.3}); ke('s54', NV1(22, 0.62), DOI)
    hoi('s55', {'nhin-xeo': 0.4, 'cuoi-khay': 0.3}, M('vl', -24, 0.95))
    ban('s56', [[0, {'sad': 0.8}], [11, {'sad': 0.4, 'nghien-rang': 0.4}]]); ke('s56', HAI, NV1(24, 0.6), VLN, THAP)
    nv('s57', vl=VL(dung(VP, 92), nhin=[[0, [3.2, 1.9, -3.4]]]), qn=QN(dung(Q, -95), nhin=[[0, [0, 5, -2]]], bieucam_co={'sad': 0.5, 'surprised': 0.4}), nv=NVV(nhin=[[0, [0, 5, -2]]], bieucam_co={'sad': 0.4, 'surprised': 0.5}), tn=TN()); man('s57'); hu('s57', *[bu2([x, 4.6, z], 0.3 + i * 0.5, 0.5) for i, (x, z) in enumerate([(-3, -3), (2.5, -4), (-1, -5), (3.5, 1)])]); cat('s57', (0, TOANC), (2.1, HAI)); RUNG('s57', 0.2, 3.2)
    THE = [NGOI()] + [NGOI(0.3, handR=[-0.2, 1.3, 0.22], fingR='chi', handL=[0.12, 1.0, 0.22]), NGOI(5.6, handR=[-0.1, 1.05, 0.26], handL=[0.1, 1.03, 0.26], fingR='om', fingL='om', spine=[0.25, 0, 0]), NGOI(8.6, handL=[0.1, 0.86, 0.2], handR=[-0.26, 0.98, 0.12], fingR='palm')]
    ban('s58', [[0, {'nghien-rang': 0.6, 'angry': 0.2}], [5.5, {'nghien-rang': 0, 'angry': 0, 'sad': 0.9}]]); s['s58']['nv']['nv'] = NVV(*THE, nhin=NH, bieucam=[[0, {'nghien-rang': 0.5, 'angry': 0.3}], [5.5, {'nghien-rang': 0, 'angry': 0, 'sad': 0.9}]]); ke('s58', NV1(20, 0.62, 32), HAI, QNG, VLG)
    ban('s59', {'mim-cuoi-nhe': 0.3, 'sad': 0.2}); hu('s59', PKD); ke('s59', OTS, NV1(24, 0.62), VLN, DOI, HAI)
    hoi('s60', {'ha-mieng-rong': 0, 'nhiu-may': 0.5, 'nhin-xeo': 0.3}, VLT)
    ban('s61', [[0, {'nhiu-may': 0.4}], [6, {'nhiu-may': 0, 'sad': 0.6, 'mim-cuoi-nhe': 0.3}]]); ke('s61', VLN, HAI, NV1(22, 0.6), THAP)
    def nut(ma, **k): s[ma]['bc'] = dict(tn=1, nut=k.get('nut', -3), rung=k.get('rung', [[0, 99, 0.8]]))
    nut('s62', nut=0.4, rung=[[0.4, 4, 1.4]]); ban('s62', {'surprised': 0.6}); s['s62']['nv']['tn'] = TN(); s['s62']['nv']['vl']['nhin'] = [[0.4, [-4, 4, -4]]]; s['s62']['nv']['qn']['nhin'] = [[0.4, [4, 4, -4]]]; man('s62'); hu('s62', *[bu2([x, 4.4, z], 0.5 + i * 0.5, 0.6) for i, (x, z) in enumerate([(-3, -4), (2, -5), (4, -2)])]); cat('s62', (0, TOANC), (2.2, canh([-1.5, 1.2, 1.5], [-3.5, 3.6, -5.5], 50))); RUNG('s62', 0.4, 1.2)
    nut('s63'); ban('s63', {'surprised': 0.5, 'nhiu-may': 0.5}); ke('s63', NV1(20, 0.58), DOI, HAI)
    nut('s64', rung=[[0, 99, 1.4]]); ban('s64', {'surprised': 0.7}); s['s64']['nv']['tn'] = TN(); hu('s64', *[bu2([x, 3.6, z], 0.2 + i * 0.4, 0.9) for i, (x, z) in enumerate([(-3, -4), (4, -3), (0, -5), (-4, 0), (2, -5)])]); cat('s64', (0, canh([3.0, 1.0, 4.6], [-0.6, 2.4, -2.5], 56))); RUNG('s64', 0.2, 2.6)
    nut('s65'); s['s65']['nv'] = dict(vl=VL(dung(VP, 92), tt(VP, 92, 6.7, head=[0.35, 0, 0], **BUONG), tt(VP, 92, 7.1, **BUONG), khong_chop=True, nhin=[[0, [3.2, 1.9, -3.4]], [5.8, 'nv:nv']], bieucam=[[0, {'nhiu-may': 0.7}], [6, {'nhiu-may': 0.2, 'lanh-lung': 0.6}]]), qn=QN(dung(Q, -95)), nv=NVV(nhin=NH)); man('s65'); hu('s65'); ke('s65', M('vl', -26, 0.95), canh([2.55, 1.95, -1.3], [3.35, 1.95, -3.4], 42), OTN)
    # ---------- G: trận ----------
    TV = [-0.55, 0.0, 0.75]; TRAN = lambda tu=0, **k: dict(dict(loai='tran-ngu-giac', vi=TV, co=1.05, tu=tu), **k)
    AN = [NGOI()] + [NGOI(0.3 + i * 0.5, handR=[[-0.07, 1.06, 0.26], [-0.24, 1.2, 0.22], [-0.1, 1.0, 0.3]][i % 3], handL=[[0.07, 1.06, 0.26], [0.1, 1.0, 0.3], [0.24, 1.2, 0.22]][i % 3], fingR='chi', fingL='chi') for i in range(9)]
    nut('s66'); nv('s66', vl=VL(dung(VP, 92), nhin=[[0, 'nv:nv'], [1.6, [TV[0], 0.3, TV[2]]]]), qn=QN(dung(Q, -95), nhin=[[1.4, [TV[0], 0.3, TV[2]]]]), nv=NVV(*AN, bieucam_co={'nghien-rang': 0.4, 'nhiu-may': 0.4})); hu('s66', TRAN(1.2, mo=1.6)); cat('s66', (0, NV1(22, 0.7, 34)), (1.5, canh([-0.9, 2.5, 3.9], [-0.3, 0.6, 0.5], 50, [-0.7, 2.3, 3.6])), (3.6, canh([-0.5, 0.45, 2.9], [-0.45, 0.9, 0.4], 50)))
    s['s67']['bc'] = dict(tn=1, nut=-3, vo=1.2, rung=[[0, 1.2, 1.6]]); nv('s67', vl=VL(dung(VP, 92), tt(VP, 92, 1.1, handL=[0.1, 1.3, 0.24], handR=[-0.24, 0.9, 0.1], spine=[0.2, 0, 0])), qn=QN(dung(Q, -95)), nv=NVV(bieucam_co=dict(surprised=0.8)), tn=TN()); hu('s67', TRAN(-3), *[bu2([x, 1.5, z], 1.2 + 0.08 * i, 1.8) for i, (x, z) in enumerate([(-5, -4), (4, -5), (0, -7), (-6, 1), (6, -1)])]); cat('s67', (0, canh([-3.3, 1.5, 4.8], [0.1, 2.2, -1.5], 60, [-3.3, 1.5, 4.9]))); RUNG('s67', 0.2, 1.8)
    nv('s68', tk=TK(dung(TKV, -62, cao=QM), nhin=[[0, [-6, 10, -6]]], bieucam_co={'cuoi-khay': 0.7, 'angry': 0.2})); hu('s68'); cat('s68', (0, canh([17.6, 37.9, -18.0], [20, 38.9, -22], 42, [17.8, 37.9, -18.4])), (1.6, M('tk', 24, 1.0)))
    nut('s69'); s['s69']['bc'] = dict(tn=1, vo=-5); nv('s69', vl=VL(dung(VP, 92)), qn=QN(dung(Q, -95), nhin=[[0, 'nv:vl'], [5.0, TNC]]), nv=NVU(tt([Q[0], Q[1] + 0.2], -95, cao=VAI[1], **dict(NGOI()['p'], handR=[-0.22, 1.14, 0.3], fingR='palm')), dict(hd='dung-kiem', t0=4.95, duong=[[4.95, Q[0], VAI[1], Q[1] + 0.2], [5.6, 0.1, 2.7, -1.8]], lech=0), dict(hd='dung', vi=[200, 200], huong=0, t0=5.6), khong_chop=True, bieucam_co={'surprised': 0.7, 'sad': 0.5}), tn=TN()); hu('s69', TRAN(-3), loe([0, 2.9, -1.7], 5.55, 'tim', 0.3)); cat('s69', (0, NV1(20, 0.6, 32)), (2.4, HAI), (4.7, canh([-1.6, 1.7, 3.6], [0.4, 2.0, -0.9], 50)))
    s['s70']['bc'] = dict(tn=1, vo=-5); nv('s70', vl=VL(dung([VP[0] - 0.5, VP[1]], 92), dict(hd='di', tu=[VP[0] - 0.5, VP[1]], den=[TV[0], TV[2]], t0=0.3, t1=1.15), dict(hd='dung', vi=[200, 200], huong=0, t0=1.25), bieucam_co={'nhiu-may': 0.5}), qn=QN(dung(Q, -95), nhin=[[0, 'nv:vl']]), tn=TN()); hu('s70', TRAN(-3, yeu=[1.2, 9]), loe([TV[0], 1.0, TV[2]], 1.2, 'trang', 0.5), dict(loai='hat-linh', tam=[TV[0], 0.2, TV[2]], r=0.9, cao=2.2, n=70, mau='trang', tu=1.2)); cat('s70', (0, canh([-0.6, 1.1, 4.1], [-0.8, 1.0, 0.6], 48)), (1.9, M('qn', 26, 1.2, 34)))
    s['s71']['bc'] = dict(tn=1, vo=-5); nv('s71', qn=QN(dung(Q, -95), dict(hd='di', tu=Q, den=[TV[0], TV[2]], t0=1.7, t1=2.4), dict(hd='dung', vi=[200, 200], huong=0, t0=2.5), nhin=[[0, TNC], [0.9, [TV[0], 0.4, TV[2]]]], bieucam=[[0, dict(sad=0.7)], [1.2, {'sad': 0, 'nghien-rang': 0.5}]]), tn=TN()); hu('s71', TRAN(-3, yeu=[0, 9]), loe([TV[0], 1.0, TV[2]], 2.45, 'trang', 0.5)); cat('s71', (0, M('qn', 26, 1.1)), (1.6, canh([0.6, 1.1, 4.0], [0.2, 1.0, 0.5], 48)))
    nv('s72', tk=TK(dung(TKV, -62, cao=QM), khong_chop=True, nhin=[[0, [-6, 2, -12]]], bieucam=[[0, {'cuoi-khay': 0.7}], [1.7, {'cuoi-khay': 0, 'tro-mat': 0.6, 'surprised': 0.3}], [3.2, {'tro-mat': 0.1, 'surprised': 0, 'nghien-rang': 0.7, 'angry': 0.5}]])); hu('s72', dict(loai='khoi', vi=[-2, 0, -12], cao=16, n=50, co=6, a=0.5, mau=[0.4, 0.37, 0.45])); cat('s72', (0, canh([27, 42, -30], [4, 6, -12], 52, [26.5, 41.6, -29.6])), (1.6, M('tk', 22, 0.95)))
    # ---------- H: ống sao ----------
    BAYP = dict(spine=[0.25, 0, 0], handR=[-0.34, 0.95, -0.25], handL=[0.34, 0.95, -0.25], fingR='palm', fingL='palm', footL=[0.1, 0.1, -0.3], footR=[-0.1, 0.18, -0.42], head=[-0.2, 0, 0])
    OVL = lambda **k: VL(tt([0, 0], 90, cao=-1.0, **BAYP), khong_chop=True, **k); OQN = lambda **k: QN(tt([-1.7, 0.45], 90, cao=-0.85, **dict(BAYP, handR=[-0.5, 1.05, -0.05], handL=[0.5, 1.05, -0.05])), **k)
    VET = lambda vi: [dict(loai='chum-sang', a=[vi[0] - 0.4, vi[1] + dy, vi[2] + dz], b=[vi[0] - 22, vi[1] + dy * 0.6, vi[2] + dz * 0.6], tu=-3, r=0.02, sang=0.5) for dy, dz in ((0.5, 0.1), (0.1, -0.2), (-0.4, 0.15), (0.3, -0.25))]
    nv('s73', vl=OVL(bieucam_co=dict(surprised=0.4))); hu('s73', *VET([0, 0, 0])); cat('s73', (0, canh([-3.6, 0.6, 1.4], [6, 0.0, 0], 62, [-3.2, 0.5, 1.3])), (2.6, canh([1.9, 0.5, 1.5], [0, 0.15, 0], 42)))
    nv('s74', vl=OVL(nhin=[[0.4, 'nv:qn']]), qn=OQN(bieucam=[[0, dict(surprised=0.7)], [2.4, {'surprised': 0, 'happy': 0.7}], [3.6, dict(happy=0.2, relaxed=0.6)]], nhin=[[0, [0, 1, -4]], [0.9, [0, 1, 5]], [2.0, 'nv:vl']])); hu('s74', *VET([0, 0, 0]), *VET([-1.7, 0.1, 0.45])); cat('s74', (0, canh([0.9, 0.75, 1.6], [-1.2, 0.3, 0.3], 46)), (1.9, M('qn', -26, 1.1, 34)))
    nv('s75', vl=OVL(), qn=OQN()); hu('s75', *VET([0, 0, 0]), *VET([-1.7, 0.1, 0.45])); cat('s75', (0, canh([-4.6, 0.7, 1.2], [8, 0, 0], 56, [-4.2, 0.6, 1.1])))
    # từ s12 màn sáng luôn chiếu cảnh thật, thạch nhân luôn có mặt (trừ cảnh vách vỡ)
    bat = False
    for x in S:
        if x['ma'] == 's12': bat = True
        if x['boicanh'] != 'trong-tuong' or not x.get('nv'): continue
        x['nv'].setdefault('tn', TN())
        if bat and x['bc'].get('vo') is None: x['bc'].setdefault('man', [-3, 99]); x['bc']['song'] = 1; x['nv'].setdefault('tk', TKM()); x['nv'].setdefault('tm', TMM())
    for ma in ('s08', 's14', 's68', 's72', 's29', 's27'): s[ma]['hk']['loc'] = 'brightness(1.3) saturate(0.7) contrast(0.98)'  # Thi Khôi áo đen trên trời đêm
    s['s01']['hk']['loc'] = 'brightness(1.7) saturate(0.6)'; s['s05']['hk']['loc'] = s['s03']['hk']['loc'] = 'brightness(1.2) saturate(0.85)'
    s['s38b'].setdefault('hk', {})['loc'] = 'brightness(1.9) saturate(0.7) contrast(1.02)'
    s['s36b']['bc'] = dict(s['s36b'].get('bc') or {}, han=0.3); s['s36b']['hk'] = dict(s['s36b']['hk'], loc='brightness(1.45) saturate(0.75) contrast(1.02)')  # băng trắng + lọc sáng → đất loá
