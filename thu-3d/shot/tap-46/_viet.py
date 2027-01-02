# Sinh shot Tập 46 "Ngô Vũ" (Chương 93 – đầu 94) theo kich-ban/tap-46.md. Chạy: python shot/tap-46/_viet.py
# Bối cảnh: 'trung-tam' (ngoài tượng: TK trên quan tài ở (20, 35.8, −22)) · 'trong-tuong' (mới — hư không tím, thạch nhân đen (0,2.2,−2), màn sáng phải sau; man/nut/rung/vo) · 'ong-sao' (mới — ống truyền tống dọc +x; sang t).
# Trục trong tượng: VL trái (−x), A Ngốc + Ngô Vũ phải (+x), thạch nhân giữa trên, màn sáng phải sau.
import json, os, sys, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def di(tu, den, t0, t1, **k): return dict(hd='di', tu=tu, den=den, t0=t0, t1=t1, **k)
def tt(vi, huong, t0=None, **p):
    d = dict(hd='tu-the', vi=vi, huong=huong, p=p)
    if t0 is not None: d['t0'] = t0
    return d
def bay(duong, t0=None, lech=0):
    d = dict(hd='dung-kiem', duong=duong, lech=lech)
    if t0 is not None: d['t0'] = t0
    return d
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def nghi(at, text): return noi('vl4', 'vl', at, text, nghi=True)
def qn(at, text, **k): return noi('qn', 'qn', at, text, **k)
def nv_(at, text, **k): return noi('nvu', 'nv', at, text, **k)
VL27, QN, TK, TM, NVU = 'vuong-lam-27t-truc-co', 'lam-phu-quai-nhan', 'thi-khoi-a-moc', 'thi-mi', 'ngo-vu'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
BUA = [['bua-vang', 'upperChest', dict(pos=[(i - 4) * 0.045, 0.05 - abs(i - 4) * 0.02, 0.13])] for i in range(7)]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
NGOAI = lambda **bc: dict(boicanh='trung-tam', gio='dem', bc=dict(dict(cot8=-3, quan_troi=-9), **bc))
TOI = dict(loc='brightness(0.75) saturate(0.6)')
TRONG = lambda **bc: dict(boicanh='trong-tuong', gio='dem', bc=bc)
VLd = lambda *hd, **k: dict(dict(ma=VL27, hd=list(hd), cam=CHAU_CO), **k)
QNd = lambda *hd, **k: dict(dict(ma=QN, hd=list(hd), cam=BUA), **k)
NVd = lambda *hd, **k: dict(dict(ma=NVU, co=NV_CO, hd=list(hd)), **k)
TKd = lambda *hd, **k: dict(dict(ma=TK, hd=list(hd) or [dung(Q_TREN, -120, 'sau', cao=Q_C)]), **k)
Q_TREN = [20, -22]; Q_C = 35.8
DV = [-5.5, -13.5]; DC = 17.5       # đầu rồng (tập 45)
QNc = [-20.5, -10.5]; VAC = [-6.6, -12]   # chân tượng, vách phía −x
VL_T, QN_T = [-1.5, 0.6], [1.3, 0.5]      # trong tượng
NV_V = [1.0, 0.3]; NV_C = 1.1; NV_CO = 0.3   # tiểu nhân ~1 thước             # Ngô Vũ lơ lửng
VAI = [QN_T[0], QN_T[1]]                  # Ngô Vũ ngồi vai A Ngốc
TN = [0, 2.2, -2]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **NGOAI(), nv=dict(tk=TKd()), may=[dict(t=0, vi=[-26, 3, 2], nhin=[10, 26, -16], fov=62)], hk=dict(VA(), loc='sepia(0.5) brightness(0.8)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Quái nhân da lam đưa Vương Lâm tới pho tượng trăm trượng ở trung tâm phế tích. Vương Lâm tu xong tầng năm — thì thi khôi Nguyên Anh đứng trên cỗ quan tài mây đen tìm tới.')])
shot('s02', dai=2.6, **TRONG(), may=[dict(t=0, vi=[0, 2, 6], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 46: Ngô Vũ', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — CHUI VÀO TƯỢNG
CHIN = [dict(loai='hat-linh', tam=[QNc[0], 1.2, QNc[1]], r=0.8, cao=1.6, n=30, mau=m, tu=0.6) for m in ['do', 'vang', 'luc', 'lam', 'tim', 'trang', 'do2', 'tim2', 'lam2']] + [dict(loai='hao-quang', nv='qn', tu=0.6, mau='vang')]
shot('s03', dai=4.0, **NGOAI(), hu=CHIN + [dict(loai='vat-bay', ten='bua-vang', duong=[[0.4, QNc[0] + (i - 4) * 0.05, 1.35, QNc[1] + 0.15], [1.2, QNc[0] + (i - 4) * 0.4, 0.02, QNc[1] + 0.8]], co=1.0) for i in range(9)],
     nv=dict(qn=dict(ma=QN, hd=[tt(QNc, 110, handR=[-0.1, 1.35, 0.2], fingR='cam', handL=[0.1, 1.35, 0.2], fingL='cam'), tt(QNc, 110, t0=0.6, handR=[-0.5, 1.2, 0.3], handL=[0.5, 1.2, 0.3], fingR='palm', fingL='palm')], khong_chop=True, bieucam=[[0.2, dict(surprised=0.9, angry=0.8)]])),
     cham=[[0.4, 3.0, 0.5]], may=[cam('qn', goc=-30, xa=1.1, fov=30)], hk=dict(TOI, va=[[0.6, 0.2]]), am=dict(sfx=[['huyen-ao', 0.6, 0.6, 3]]))
QNB = lambda *hd: dict(ma=QN, hd=list(hd))
shot('s04', dai=4.0, **NGOAI(vong_do=[-3, 1.4]), hu=[dict(loai='hao-quang', nv='qn', tu=-1, mau='vang'), dict(loai='va-cham', vi=[DV[0], DC + 1, DV[1]], tu=1.4, co=1.2, mau='do')], nv=dict(qn=QNB(bay([[0, QNc[0], 0, QNc[1]], [1.4, DV[0] - 0.4, DC, DV[1]], [1.8, DV[0] - 0.4, DC, DV[1]], [3.6, VAC[0] - 1.2, 0, VAC[1] + 0.4]])),
     vl=VLd(dict(hd='toa-thien', vi=DV, huong=90, cao=DC), bay([[1.8, DV[0], DC, DV[1]], [3.6, VAC[0] - 1.6, 0, VAC[1] + 0.8]], t0=1.8))), cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[-28, 4, 2], nhin=[-8, 10, -12], fov=58, den=dict(nhin=[-8, 6, -12]))], hk=dict(TOI, va=[[1.4, 0.2]]))
shot('s05', dai=3.6, **NGOAI(), nv=dict(vl=VLd(dung([VAC[0] - 1.6, VAC[1] + 0.8], 90), khong_chop=True, bieucam=[[0.2, dict(surprised=0.5)], [1.6, dict(angry=0.4)]], nhin=[[0, 'nv:qn'], [1.2, [0, 40, 0]]]), qn=QNB(dung([VAC[0] - 1.2, VAC[1] + 0.4], 60))), may=[cam(goc=-30, xa=0.75, fov=28)], hk=TOI)
XOAY_DEN = dict(loai='trieu-han', tam=[VAC[0] - 0.3, 1.2, VAC[1]], r=1.2, toc=3, n=300, cao=1.6, co=0.08, mau=[0.05, 0.03, 0.08], tu=0.8)
shot('s06', dai=4.0, **NGOAI(), hu=[XOAY_DEN, dict(loai='quang-do', vi=[VAC[0] - 0.3, 1.2, VAC[1]], r=0.9, tu=0.8, mau=[0.1, 0.05, 0.15])],
     nv=dict(qn=QNB(tt([VAC[0] - 1.2, VAC[1] + 0.4], 60, handR=[-0.1, 1.3, 0.6], handL=[0.1, 1.3, 0.6], fingR='palm', fingL='palm'), di([VAC[0] - 1.2, VAC[1] + 0.4], [VAC[0] - 0.2, VAC[1]], 2.4, 3.2), dict(hd='dung', vi=[200, 200], huong=0, t0=3.2)),
             vl=VLd(dung([VAC[0] - 1.6, VAC[1] + 0.8], 60), di([VAC[0] - 1.6, VAC[1] + 0.8], [VAC[0] - 0.2, VAC[1]], 2.6, 3.4), dict(hd='dung', vi=[200, 200], huong=0, t0=3.4))), cham=[[0.6, 3.0, 0.5]],
     may=[dict(t=0, vi=[VAC[0] - 5, 1.6, VAC[1] + 3.5], nhin=[VAC[0] - 0.6, 1.2, VAC[1]], fov=48)], hk=TOI)
shot('s07', dai=3.6, **NGOAI(len=[3.6, 0.0]), nv={}, may=[dict(t=0, vi=[-34, 6, 4], nhin=[0, 12, -12], fov=60)], hk=TOI, am=dict(sfx=[['go-duc', 0.2, 0.6, 3.2]]))
shot('s08', dai=4.6, **NGOAI(), hu=[dict(loai='khoi', vi=[Q_TREN[0] + 1.5, Q_C + 0.2, Q_TREN[1]], cao=2, n=14, co=0.5, a=0.5, mau=[0.3, 0.32, 0.22])], nv=dict(tk=TKd(bieucam_co=dict(angry=0.2)), tm=dict(ma=TM, hd=[dung([Q_TREN[0] + 1.4, Q_TREN[1] + 0.6], -120, cao=Q_C)], bieucam_co=dict(happy=0.5, angry=0.3))),
     may=[dict(t=0, vi=dict(nv='tk', bo='nguc', goc=-35, xa=3.4, cao=-0.6), nhin=[Q_TREN[0] + 0.7, Q_C + 1.2, Q_TREN[1] + 0.3], fov=40)], hk=TOI)
shot('s09', dai=4.0, **NGOAI(), hu=[dict(loai='than-thuc', vi=[Q_TREN[0], Q_C, Q_TREN[1]], r=90, tu=0.6)], nv=dict(tk=TKd(nhin=[[2.6, [0, 10, -12]]])), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[40, 60, 30], nhin=[0, 0, -12], fov=60)], hk=TOI)
# ĐOẠN C — TRONG TƯỢNG
TRONG_HAI = lambda **k: dict(dict(vl=VLd(dung(VL_T, 80)), qn=QNd(dung(QN_T, -100), bieucam_co=dict(sad=0.5, angry=0.4))), **k)
shot('s10', dai=5.0, **TRONG(), nv=dict(vl=VLd(dung(VL_T, 60), nhin=[[0.6, [4, 3, -4]], [2.4, [-4, 3, -3]], [3.8, TN]], khong_chop=True, bieucam=[[1.0, dict(surprised=0.6)]]), qn=QNd(dung(QN_T, -100))), may=[dict(t=0, vi=[-3.5, 2.2, 4.5], nhin=[0, 1.8, -1], fov=58, den=dict(vi=[-4.2, 2.6, 5.4]))])
shot('s11', dai=5.0, **TRONG(), nv={}, may=[dict(t=0, vi=[0.8, 2.6, 0.6], nhin=[0, 2.6, -2], fov=40, den=dict(fov=36))])
shot('s12', dai=4.0, **TRONG(man=[0.4, 99]), nv=TRONG_HAI(), may=[dict(t=0, vi=[-1.4, 1.8, 2.4], nhin=[3.2, 1.9, -3.4], fov=46)])
MAN = dict(man=[-3, 99])
shot('s13', dai=3.6, **TRONG(**MAN), nv=dict(qn=QNd(dung(QN_T, -60), khong_chop=True, bieucam_co=dict(sad=0.6, angry=1), nhin=[[0, [3.2, 1.9, -3.4]]])), may=[cam('qn', goc=-50, xa=0.8, fov=28)], hk=dict(rung=[[0, 3.6]]))
shot('s14', dai=4.6, **NGOAI(), nv=dict(tk=TKd(nhin=[[0, [0, 22, -12]]])), may=[cam('tk', goc=-40, xa=1.2, fov=30)], hk=dict(loc='brightness(0.8) saturate(0.5) hue-rotate(20deg) contrast(1.1)'),
     thoai=[noi('tk', 'tk', 0.4, 'Chủ nhân — trăm năm thoáng qua. Lần này — ngươi không chạy được đâu.')])
shot('s15', dai=3.6, **TRONG(**MAN), nv=TRONG_HAI(vl=VLd(dung(VL_T, 80), khong_chop=True, bieucam_co=dict(angry=0.4), nhin=[[0, 'nv:qn']])), may=[cam(goc=-35, xa=0.8, fov=28)], thoai=[vl4(0.6, 'Ngươi là chủ nhân của hắn?', to=0.9)])
PK = lambda duong, **k: dict({'loai': 'phi-kiem-la', 'duong': duong, 'mau': [[0, 'luc']], 'co': 0.7}, **k)
NGUC_VL = [VL_T[0] + 0.15, 1.45, VL_T[1]]
shot('s16', dai=3.6, **TRONG(**MAN), hu=[PK([[0.6, *NGUC_VL], [1.4, TN[0], TN[1] + 0.4, TN[2] + 0.2]]), dict(loai='loe-diem', vi=NGUC_VL, tu=0.6, mau='luc', co=0.2)], nv=TRONG_HAI(vl=VLd(dung(VL_T, 80), bieucam=[[0.5, dict(aa=0.6, angry=0.6)]], nhin=[[0.4, TN]])), cham=[[0.4, 2.6, 0.5]],
     may=[dict(t=0, vi=[-3, 1.4, 3.2], nhin=[-0.5, 2.0, -1], fov=54)], hk=dict(va=[[0.6, 0.1]]))
KHI_TIM = [dict(loai='hat-linh', tam=[TN[0], TN[1] + 0.4, TN[2]], r=0.6, cao=0.8, n=60, mau='tim', tu=0.4), dict(loai='va-cham', vi=[TN[0], TN[1] + 0.4, TN[2] + 0.2], tu=1.2, co=0.8, mau='tim')]
shot('s17', dai=4.0, **TRONG(**MAN), hu=KHI_TIM + [PK([[0, TN[0] - 1.6, TN[1], TN[2] + 1.4], [0.8, TN[0] - 0.6, TN[1] + 0.3, TN[2] + 0.6], [0.9, TN[0] - 0.2, TN[1] + 0.4, TN[2] + 0.3], [1.2, TN[0], TN[1] + 0.4, TN[2] + 0.1]]), dict(loai='loe-diem', vi=[TN[0] - 0.6, TN[1] + 0.3, TN[2] + 0.6], tu=0.85, mau='luc', co=0.3)],
     nv={}, cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[1.4, 2.8, 0.2], nhin=TN, fov=42)], hk=dict(va=[[1.2, 0.3]]), am=dict(sfx=[['no', 1.2, 0.7]]))
CAU_S = lambda tu=0, den=None, duong=None: dict({'loai': 'qua-cau', 'duong': duong or [[0, TN[0], TN[1] + 0.5, TN[2]], [2.4, NV_V[0] + 0.5, NV_C + 0.6, NV_V[1] - 0.6], [3.6, NV_V[0], NV_C + 0.3, NV_V[1]]], 'mau': [1, 0.9, 0.6], 'r': 0.09, 'tu': tu}, **({'den': den} if den is not None else {}))
PK_DUOI = PK([[0, TN[0], TN[1] + 0.4, TN[2] + 0.1], [0.4, TN[0], TN[1] + 0.4, TN[2] + 0.1], [2.6, NV_V[0] + 0.2, NV_C + 0.7, NV_V[1] - 0.3], [3.6, NV_V[0] + 0.5, NV_C + 0.5, NV_V[1] + 0.2]])
shot('s18', dai=3.6, **TRONG(**MAN), hu=[CAU_S(0.2), PK_DUOI], nv=TRONG_HAI(vl=VLd(tt(VL_T, 80, t0=0.8, handR=[-0.1, 1.3, 0.6], fingR='chi'), nhin=[[0.2, TN], [1.6, [NV_V[0], NV_C, NV_V[1]]]])), may=[dict(t=0, vi=[-3, 1.8, 3.6], nhin=[0, 1.8, -1], fov=56)])
shot('s19', dai=3.6, **TRONG(**MAN), nv=dict(qn=QNd(dung(QN_T, -100), tt(QN_T, -100, t0=0.8, handR=[-0.1, 1.5, 0.6], fingR='chi'), bieucam=[[0.4, dict(angry=1, aa=0.7)]], nhin=[[0, 'nv:vl']])), may=[cam('qn', goc=-25, xa=0.9, fov=30)], thoai=[qn(0.8, 'Oa! Oa… ka… nê!', to=1.2)])
CAU_DUNG = [NV_V[0], NV_C + 0.3, NV_V[1]]
shot('s20', dai=4.0, **TRONG(**MAN), hu=[dict(loai='qua-cau', vi=CAU_DUNG, mau=[1, 0.9, 0.6], r=0.09), PK([[0, NV_V[0] + 0.6, NV_C + 0.5, NV_V[1] + 0.3], [4, NV_V[0] + 0.4, NV_C + 0.6, NV_V[1] + 0.4]])], nv={}, may=[dict(t=0, vi=[NV_V[0] - 0.9, NV_C + 0.5, NV_V[1] + 1.4], nhin=CAU_DUNG, fov=38)],
     thoai=[nv_(0.4, 'Tiểu hữu chớ xúc động — lão phu không có ác ý! Ta mới là chủ nhân của gã bên ngoài kia……', to=1.1)])
TU = [dict(loai='hut-tui', vao=CAU_DUNG, tu_vi=[NV_V[0], 2.5, NV_V[1] - 2], r=4, tu=0.2, den=2.2), dict(loai='qua-cau', vi=CAU_DUNG, mau=[1, 0.9, 0.6], r=0.09, den=2.0), dict(loai='loe-diem', vi=CAU_DUNG, tu=2.0, mau='vang2', co=0.4)]
NV_BAY = lambda t0=0: NVd(bay([[t0, NV_V[0], NV_C, NV_V[1]], [t0 + 1.0, NV_V[0] + 0.3, NV_C + 0.2, NV_V[1] - 0.2], [t0 + 2.0, NV_V[0] - 0.2, NV_C, NV_V[1] + 0.1], [t0 + 3.0, NV_V[0], NV_C, NV_V[1]]], lech=-90), mau=[0.8, 0.75, 0.6])
shot('s21', dai=5.0, **TRONG(**MAN), hu=TU + [PK([[0, NV_V[0] + 0.6, NV_C + 0.5, NV_V[1] + 0.3], [2.6, NV_V[0] + 0.6, NV_C + 0.5, NV_V[1] + 0.3], [3.2, NV_V[0] + 0.1, NV_C + 0.5, NV_V[1] - 0.4], [5, NV_V[0] - 0.4, NV_C + 0.6, NV_V[1] + 0.5]])],
     nv=dict(nv=dict(NVd(dict(hd='dung', vi=[200, 200], huong=0), dict(hd='tu-the', vi=NV_V, huong=-90, cao=NV_C, t0=2.0, p=dict(handR=[-0.05, 0.9, 0.2], handL=[0.05, 0.9, 0.2], fingR='om', fingL='om', spine=[0.35, 0, 0])), dict(hd='tu-the', vi=NV_V, huong=-90, cao=NV_C, t0=3.0, p=dict(spine=[0, 0, 0]))), bieucam_co=dict(sad=0.6, surprised=0.4), mau=[0.82, 0.78, 0.7])),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[NV_V[0] - 1.2, NV_C + 0.6, NV_V[1] + 1.8], nhin=[NV_V[0], NV_C + 0.3, NV_V[1]], fov=42)])
NVs = lambda **k: dict(dict(ma=NVU, co=NV_CO, hd=[dung(NV_V, -90, 'chap', cao=NV_C)], mau=[0.82, 0.78, 0.7]), **k)
shot('s22', dai=3.0, **TRONG(**MAN), hu=[PK([[0, NV_V[0] - 0.4, NV_C + 0.6, NV_V[1] + 0.5]])], nv=dict(qn=QNd(dung(QN_T, -100), di(QN_T, [NV_V[0] + 0.3, NV_V[1] + 0.2], 0.4, 1.2), dung([NV_V[0] + 0.3, NV_V[1] + 0.2], -100, t0=1.2), bieucam=[[0.2, dict(angry=1, aa=0.8)]]), nv=NVs()), may=[dict(t=0, vi=[-1, 1.6, 3.4], nhin=[1, 1.2, 0.3], fov=50)], am=dict(sfx=[['gam', 0.2, 0.6]]))
VL_L = [VL_T[0] - 1.0, VL_T[1] + 0.4]
PK_QUANH = PK([[0, VL_L[0] + 0.4, 1.7, VL_L[1] + 0.2], [9, VL_L[0] + 0.4, 1.7, VL_L[1] + 0.2]])
shot('s23', dai=3.6, **TRONG(**MAN), hu=[PK([[0, NV_V[0] - 0.4, NV_C + 0.6, NV_V[1] + 0.5], [1.4, VL_L[0] + 0.4, 1.7, VL_L[1] + 0.2]])], nv=dict(vl=VLd(di(VL_T, VL_L, 0, 0.8), tt(VL_L, 80, t0=0.8, handR=[-0.3, 1.2, 0.3], fingR='chi'), bieucam_co=dict(angry=0.5))), may=[cam(bo='nguc', goc=-30, xa=1.6, fov=34)])
QN_B = [NV_V[0] + 0.3, NV_V[1] + 0.2]
HAI_B = lambda **k: dict(dict(vl=VLd(dung(VL_L, 80), bieucam_co=dict(angry=0.3)), qn=QNd(dung(QN_B, -100)), nv=NVs()), **k)
shot('s24', dai=4.0, **TRONG(**MAN), hu=[PK_QUANH], nv=HAI_B(qn=QNd(dung(QN_B, -100), bieucam=[[0.4, dict(angry=0.8)], [2.6, dict(sad=0.7)]], nhin=[[0, 'nv:vl']])), may=[dict(t=0, vi=[-0.2, 1.5, 2.6], nhin=[QN_B[0], 1.3, QN_B[1]], fov=44)], thoai=[qn(0.4, 'Oa… oa… ka… ra… nê… u…', to=1.0)])
VAI_V = [QN_B[0] + 0.02, QN_B[1] - 0.2]; VAI_C = 1.38; DAU_NV = [VAI_V[0], VAI_C + 0.3, VAI_V[1]]
NV_VAI = lambda t0=None: dict(dict(hd='tu-the', vi=VAI_V, huong=-100, cao=VAI_C, p=dict(hip=[0, 0, 0], footL=[0.12, 0.2, 0.25], footR=[-0.12, 0.2, 0.25], kneeL=[0.6, 0, 0.6], kneeR=[-0.6, 0, 0.6])), **({'t0': t0} if t0 is not None else {}))
NVv = lambda **k: dict(dict(ma=NVU, co=NV_CO, hd=[NV_VAI()], mau=[0.82, 0.78, 0.7]), **k)
shot('s25', dai=5.0, **TRONG(**MAN), hu=[PK_QUANH], nv=HAI_B(nv=dict(NVs(), hd=[dung(NV_V, -90, 'chap', cao=NV_C), bay([[0.6, NV_V[0], NV_C, NV_V[1]], [1.4, VAI_V[0], VAI_C, VAI_V[1]]], t0=0.6), NV_VAI(1.4)]), qn=QNd(dung(QN_B, -100), bieucam=[[2.4, dict(relaxed=0.5)]])),
     may=[dict(t=0, vi=[QN_B[0] - 1.6, 1.6, QN_B[1] + 2.0], nhin=[QN_B[0], 1.5, QN_B[1]], fov=44)], chu=[dict(text='A Ngốc', kieu='goc', tu=2.2, den=4.6)], thoai=[nv_(1.8, 'A Ngốc — không được vô lễ với khách.')])
# ĐOẠN D — TƯỢNG CHỐNG ĐỠ
HAI_V = lambda **k: dict(dict(vl=VLd(dung(VL_L, 80), bieucam_co=dict(angry=0.3)), qn=QNd(dung(QN_B, -100)), nv=NVv()), **k)
CAN_NV = lambda goc=-25, xa=0.6: dict(t=0, vi=[round(DAU_NV[0] - xa * 1.2 * math.cos(math.radians(goc)), 2), DAU_NV[1] + 0.02, round(DAU_NV[2] - xa * 1.2 * math.sin(math.radians(goc)), 2)], nhin=DAU_NV, fov=30)  # tiểu nhân trên vai A Ngốc: máy đặt tuyệt đối trước mặt (phía −x)
shot('s26', dai=4.0, **TRONG(**MAN), hu=[PK_QUANH], nv=HAI_V(), may=[CAN_NV()], thoai=[nv_(0.4, 'Tiểu hữu chớ ra tay, lão phu……')])
shot('s27', dai=3.6, **NGOAI(), hu=[dict(loai='man-sang', vi=[Q_TREN[0], Q_C, Q_TREN[1]], r=3, tu=0.5, khu=1.5, mau=0x8060a0)], nv=dict(tk=TKd(bieucam=[[0.4, dict(aa=0.8)]])), may=[cam('tk', goc=-30, xa=1.2, fov=30)], hk=dict(TOI, va=[[0.6, 0.15]]), am=dict(sfx=[['huyen-ao', 0.5, 0.6, 1.6], ['go-duc', 0.8, 0.5, 1.2]]))
shot('s28', dai=4.0, **TRONG(rung=[[0, 1.2, 0.6]], **MAN), hu=[PK_QUANH, dict(loai='phun-khi', nv='nv', den_vi=[QN_B[0] + 2.5, 2.5, QN_B[1] - 3], tu=0.8, den=2.4, mau=[0.75, 0.4, 1.0], day=0.03)], nv=HAI_V(nv=dict(NVv(), hd=[NV_VAI(), dict(NV_VAI(0.4), p=dict(NV_VAI()['p'], handR=[-0.1, 0.55, 0.15], handL=[0.1, 0.55, 0.15], fingR='chi', fingL='chi'))], bieucam_co=dict(angry=0.5))),
     cham=[[0.6, 3.0, 0.5]], may=[CAN_NV(-40, 0.9)])
shot('s29', dai=4.0, **NGOAI(), nv=dict(tk=TKd(dung(Q_TREN, -120, cao=Q_C), tt(Q_TREN, -120, t0=0.4, cao=Q_C, handR=[-0.2, 1.4, 0.6], fingR='palm'), tt(Q_TREN, -120, t0=1.6, cao=Q_C, handR=[-0.1, 1.3, 0.4], handL=[0.1, 1.3, 0.4], fingR='chi', fingL='chi'), tt(Q_TREN, -120, t0=2.6, cao=Q_C, handR=[-0.3, 1.5, 0.3], handL=[0.3, 1.1, 0.4], fingR='palm', fingL='chi'))),
     may=[cam('tk', bo='nguc', goc=-40, xa=1.8, fov=34)], hk=dict(TOI, va=[[0.6, 0.12], [1.6, 0.08], [2.6, 0.08]]), am=dict(sfx=[['go-duc', 0.6, 0.6, 3.2]]))
shot('s30', dai=4.0, **TRONG(rung=[[0, 4, 0.3]], **MAN), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.6, blink=0.4))), may=[CAN_NV(-25, 0.55)], chu=[dict(text='A Mộc — thi khôi', kieu='goc', tu=2.0, den=3.8)],
     thoai=[nv_(0.3, 'Pho tượng này dưới đòn của A Mộc trụ được nửa canh giờ — đủ để ta kể tiểu hữu nghe đầu đuôi.')])
# ĐOẠN E — NGÔ VŨ KỂ
R = lambda *a: TRONG(rung=[list(x) for x in a], **MAN)
VLc = lambda **k: dict(HAI_V(vl=VLd(dung(VL_L, 80), khong_chop=True, **k)))
shot('s31', dai=4.0, **R(), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.5))), may=[CAN_NV(-25, 0.6)], chu=[dict(text='Ngô Vũ', kieu='goc', tu=0.8, den=3.6)],
     thoai=[nv_(0.3, 'Lão phu Ngô Vũ. Không biết tiểu hữu có từng nghe tới Thi Âm Tông?')])
S[-1]['nv']['vl'] = VLd(dung(VL_L, 80), tt(VL_L, 80, t0=2.6, head=[0, 0.3, 0]), tt(VL_L, 80, t0=3.0, head=[0, -0.3, 0]), dung(VL_L, 80, t0=3.4))
shot('s32', dai=6.0, **R(), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.4, happy=0.2))), may=[CAN_NV(-15, 0.7)],
     thoai=[nv_(0.3, 'Tiểu hữu không cần đề phòng thế. Lão phu giờ là nguyên anh xuất thể, lại mấy trăm năm không ngừng hao nguyên anh chi khí — đã yếu ớt không chịu nổi, không uy hiếp được ngươi. Ngược lại — thanh phi kiếm ngươi vừa rồi, suýt nữa lấy mạng lão phu.')])
shot('s33', dai=3.0, **R(), hu=[PK_QUANH], nv=VLc(bieucam_co=dict(angry=0.3)), may=[cam(goc=-35, xa=0.75, fov=28)], thoai=[vl4(0.3, 'Kẻ bên ngoài là ai? Ngươi là chủ nhân hắn?')])
shot('s34', dai=7.0, **R(), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.7))), may=[CAN_NV(-30, 0.75)], chu=[dict(text='Thi khôi', kieu='goc', tu=3.0, den=6.0)],
     thoai=[nv_(0.3, 'Nó là thi khôi của lão phu. Haizz — lão phu vốn là một trong các thuỷ tổ của Thi Âm Tông. Thi Âm Tông có một cách tu riêng: mọi đệ tử nhập môn đều phải tìm một cỗ thi thể, tế luyện thành thi khôi của mình. Tu vi bản thân tăng lên — thi khôi cũng mạnh lên theo.')])
shot('s34b', dai=2.4, boicanh='phe-tich', gio='dem', bc=dict(han=0.6, quan_tai=dict(vi=[0, 0], mo=-3, tay=-3)), hu=[dict(loai='hao-quang', nv='a', tu=0.8, mau='tim'), dict(loai='quang-do', vi=[0.3, 1.0, 1.0], r=0.8, tu=0.8, mau=[0.55, 0.3, 0.9])],
     nv=dict(a=dict(ma='hac-y-nhan', hd=[dung([-1.2, 0.8], 90, 'chap')])), may=[dict(t=0, vi=[-0.6, 1.6, 3.4], nhin=[-0.2, 0.8, 0.4], fov=46)], hk=VA())
shot('s35', dai=2.6, **R(), hu=[PK_QUANH], nv=VLc(bieucam_co=dict(angry=0.5, blink=0.3)), may=[cam(goc=-30, xa=0.7, fov=26)], thoai=[vl4(0.3, 'Thi khôi của ngươi — phản rồi.')])
shot('s36', dai=8.0, **R(), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.8))), may=[CAN_NV(-20, 0.7)],
     thoai=[nv_(0.3, 'Đúng vậy. Vốn có công pháp dẫn dắt, thi khôi cả đời không phản. Tiếc là 300 năm trước, lão phu mang nó tới đây, định mượn hàn khí nơi này đột phá Nguyên Anh sơ kỳ — không ngờ công khuy nhất quỹ; thi khôi lại nhân cơ hội ấy trọng thương ta; lúc ta tâm thần chấn động — nó thoát khỏi khống chế.')])
HOI = dict(loc='sepia(0.35) hue-rotate(190deg) saturate(0.6) brightness(0.85)', fade_vao=0.25, fade_ra=0.25)
shot('s36b', dai=2.6, boicanh='phe-tich', gio='dem', bc=dict(han=1.0), hu=[dict(loai='va-cham', vi=[0, 0.9, -0.1], tu=1.2, co=0.5, mau='tim')], nv=dict(a=dict(ma=TM, hd=[dict(hd='toa-thien', vi=[0, 0], huong=90)], mau=[0.7, 0.6, 0.85], bieucam_co=dict(blink=1)), tk=dict(ma=TK, hd=[dung([-0.7, 0], 90), tt([-0.55, 0], 90, t0=1.0, handR=[-0.1, 0.9, 0.55], fingR='palm', spine=[0.2, 0, 0])])),
     may=[dict(t=0, vi=[1.6, 1.3, 2.6], nhin=[-0.2, 0.9, 0], fov=44)], hk=HOI)
shot('s37', dai=3.6, **R([0, 3.6, 0.4]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(surprised=0.5, sad=0.5), nhin=[[0, [3.2, 1.9, -3.4]]])), may=[dict(t=0, vi=[-1, 1.8, 2.8], nhin=[2.6, 1.8, -2.6], fov=48)], hk=dict(rung=[[0.4, 0.3]]))
shot('s38', dai=9.0, **R([0, 9, 0.3]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.6, angry=0.3))), may=[CAN_NV(-25, 0.6)],
     thoai=[nv_(0.3, 'Lúc ấy ta phải bế quan chữa thương, không có lòng đuổi theo. Trăm năm sau thương đỡ chút, ra ngoài tìm thi khôi — nó không biết được cơ duyên gì, lại sinh ra thần trí; còn tới Nguyên Anh trung kỳ trước ta một bước. Ta không địch nổi, nguyên anh ly thể, may mà chạy thoát — nguyên anh bị trọng thương; từ đó trốn trong pho tượng này, không dám ra.', to=1.05)])
shot('s38b', dai=2.6, boicanh='trung-tam', gio='dem', bc=dict(len=[90, 99]), hu=[dict(loai='ban-tay-khi', nv='tk', dich='a', tu=0.2, chop=1.0, lon=2.5), dict(loai='qua-cau', duong=[[1.0, -9, 1.2, -8], [2.4, 0, 2, -12]], mau=[1, 0.9, 0.6], r=0.12, tu=1.0)],
     nv=dict(a=dict(ma=TM, hd=[dung([-9, -8], 60)], mau=[0.7, 0.6, 0.85]), tk=dict(ma=TK, hd=[dung([-14, -4], 120)])), may=[dict(t=0, vi=[-18, 3, 2], nhin=[-6, 2, -10], fov=56)], hk=HOI)
shot('s39', dai=5.0, **R([0, 5, 0.3]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.8))), may=[CAN_NV(20, 0.7)], chu=[dict(text='Khô Mang tùng lâm', kieu='goc', tu=2.6, den=4.6)],
     thoai=[nv_(0.3, 'Cái thi mị bên ngoài — chính là nhục thân của ta năm xưa. Không ngờ trong hàn khí của Khô Mang tùng lâm, nó cũng tu ra được thần trí… haizz.')])
shot('s40', dai=4.6, **R([0, 4.6, 0.3]), hu=[PK_QUANH], nv=VLc(bieucam=[[0.3, dict(happy=0.2, angry=0.5)]]), may=[cam(goc=-30, xa=0.75, fov=28)], thoai=[vl4(0.3, 'Nói bậy. Thi khôi ấy nếu như lời ngươi — đã có thần trí — sao không bỏ đi, lại cứ mãi tìm ngươi?')])
shot('s41', dai=9.0, **R([0, 9, 0.3]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam=[[0, dict(sad=0.7)], [1.2, dict(sad=0.4)]])), may=[CAN_NV(-30, 0.65)],
     thoai=[nv_(0.6, 'Thôi được — tiểu hữu không biết: chuyện này dính tới bí mật của Thi Âm Tông. Thi khôi dù thoát khỏi ta — nhưng dù sao ta tế luyện nó mấy trăm năm, tâm thần đã nối liền. Nó mà rời ta quá trăm dặm — lập tức tan thành mây khói. Cách duy nhất — là nuốt nguyên anh của ta, phong ấn ta trong người nó. Như thế, nó mới thật sự thoát khỏi ràng buộc.')])
shot('s42', dai=3.0, **R([0, 3, 0.3]), hu=[PK_QUANH], nv=VLc(bieucam_co=dict(angry=0.3)), may=[cam(goc=-35, xa=0.75, fov=28)], thoai=[vl4(0.3, 'Mấy trăm năm — nó vẫn không tìm ra ngươi?')])
shot('s43', dai=8.0, **R([0, 8, 0.4]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), hd=[NV_VAI(), dict(NV_VAI(0.6), p=dict(NV_VAI()['p'], handR=[-0.35, 0.8, 0.0], fingR='palm'))], bieucam_co=dict(sad=0.5))), may=[CAN_NV(25, 0.8)],
     thoai=[nv_(0.3, 'Lúc chạy trốn, ta vô tình vào được pho tượng này. Trên tượng có một sức mạnh thần kỳ — che được khí tức của ta. Nhờ tượng giúp, ta mới sống sót tới nay. Hơn nữa — thi khôi từ khi vào Nguyên Anh trung kỳ, không rõ vì sao, cứ hoạt động một thời gian là phải ngủ dài một lần — mỗi lần trăm năm. Đó cũng là một lý do ta chưa bị nuốt.')])
shot('s44', dai=3.0, **R([0, 3, 0.4]), hu=[PK_QUANH], nv=VLc(bieucam_co=dict(relaxed=0.3)), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[vl4(0.3, 'Ồ? Vậy sao không nhân lúc nó ngủ mà trốn đi?')])
shot('s45', dai=9.0, **R([0, 9, 0.4]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.8))), may=[CAN_NV(-20, 0.65)],
     thoai=[nv_(0.3, 'Ta đã trốn vô số lần. Nhưng Khô Mang tùng lâm bị một màn sương bao lấy — sương ấy với thân nguyên anh có hại cực lớn; chạm một chút thôi ta cũng không chịu nổi. Vốn nó không tìm ra ta — tiếc là lần này không ngờ nhục thân ta lại có thần trí; dựa vào cảm ứng giữa nhục thân và ta — nó mới tìm tới đây.')])
shot('s46', dai=6.0, **R([0, 6, 0.4]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.6, happy=0.2), nhin=[[0, 'nv:vl']])), may=[CAN_NV(-30, 0.55)],
     thoai=[nv_(0.3, 'Lại thêm A Ngốc tự ý — vì ngươi mà mở pho tượng; thế là dẫn nó tới… haizz — đây là kiếp số, không trách ai được.')])
shot('s47', dai=8.0, **R([0, 8, 0.4]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.3))), may=[dict(t=0, vi=[QN_B[0] - 2.2, 1.7, QN_B[1] + 1.6], nhin=[QN_B[0] - 0.6, 1.5, QN_B[1]], fov=46)],
     thoai=[nv_(0.3, 'Tiểu hữu — chuyện ngươi với A Ngốc quen nhau, nó đã kể ta từ lâu. Nếu 300 năm trước, lúc ta vừa bị kẹt ở đây mà thấy ngươi — nhất định ta sẽ tìm mọi cách đoạt nhục thân ngươi. Nhưng giờ — ta đã phí cơ hội đoạt xá lên A Ngốc; trừ khi tới Nguyên Anh trung kỳ, không thể đoạt xá lần nữa.')])
shot('s48', dai=4.0, **R([0, 4, 0.4]), hu=[PK_QUANH], nv=VLc(nhin=[[0.6, 'nv:qn'], [2.0, 'nv:nv']]), may=[cam(goc=-30, xa=0.75, fov=28)], thoai=[vl4(1.4, 'Nó tên là A Ngốc?')])
shot('s49', dai=9.0, **R([0, 9, 0.4]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.4))), may=[CAN_NV(20, 0.65)],
     thoai=[nv_(0.3, 'Tiểu hữu — A Ngốc là ta phát hiện trong pho tượng này; khi ấy nó đang ngủ say ở đây. Ta vào, vốn định đoạt xá — tiếc là trong người nó có một sức mạnh huỷ thiên diệt địa; đoạt xá thất bại, để lại trong người nó quá nửa nguyên anh chi khí của ta, hiểm càng thêm hiểm mới thoát ra được. Nhưng cũng vì thế — A Ngốc tỉnh dậy từ giấc ngủ, lại có với ta một cảm giác khó nói, nương tựa nhau mà sống.')])
shot('s49b', dai=2.6, **TRONG(), hu=[dict(loai='qua-cau', duong=[[0.2, -2, 1.5, 1.2], [1.0, 0.6, 0.5, 0.2], [1.4, 0.2, 0.6, 0.4], [2.6, -3, 2.2, 1.8]], mau=[1, 0.9, 0.6], r=0.09), dict(loai='va-cham', vi=[0.5, 0.5, 0.2], tu=1.0, co=0.6, mau='trang')],
     nv=dict(qn=dict(ma=QN, hd=[dict(hd='nam', vi=[0.6, 0.2], huong=90, cao=0.05)], bieucam=[[0, dict(blink=1)], [1.6, dict(blink=0, surprised=0.5)]])), may=[dict(t=0, vi=[-1.4, 1.4, 2.6], nhin=[0.4, 0.5, 0.2], fov=46)], hk=HOI)
shot('s50', dai=5.0, **R([0, 5, 0.4]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam=[[0, dict(sad=0.7)], [3.0, dict(happy=0.6, surprised=0.3)]])), may=[CAN_NV(-25, 0.55)],
     thoai=[nv_(0.3, 'Từ đó ta biết — đời này e không còn cơ hội rời khỏi đây. Cho tới khi A Ngốc kể ta nghe — nó gặp được ngươi.')])
shot('s51', dai=3.6, **R([0, 3.6, 0.5]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=1, surprised=0.2))), may=[CAN_NV(-15, 0.5)], thoai=[nv_(0.6, 'Lão phu cầu xin tiểu hữu — giúp ta một lần……')])
# ĐOẠN F — LỜI CẦU
VAI_LAY = lambda: [NV_VAI()] + [dict(NV_VAI(0.8 + i * 1.0), p=dict(NV_VAI()['p'], spine=[0.45 if i % 2 == 0 else 0.05, 0, 0], handR=[-0.05, 0.7, 0.2], handL=[0.05, 0.7, 0.2], fingR='om', fingL='om')) for i in range(4)]
shot('s52', dai=5.0, **R([0, 5, 0.5]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), hd=VAI_LAY(), bieucam_co=dict(sad=0.9))), may=[CAN_NV(-30, 0.75)], chu=[dict(text='Dạ Tự Tại', kieu='goc', tu=2.4, den=4.6)],
     thoai=[nv_(0.3, 'Ta không rời được nơi này. Cầu xin tiểu hữu tới Thi Âm Tông một chuyến — tìm sư huynh ta, Dạ Tự Tại, tới cứu ta.')])
shot('s53', dai=3.0, **R([0, 3, 0.5]), hu=[PK_QUANH], nv=VLc(bieucam_co=dict(angry=0.2)), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[vl4(0.3, 'Ngươi có cách cho ta tránh thi khôi, rời khỏi đây?')])
shot('s54', dai=5.0, **R([0, 5, 0.5]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(happy=0.4, sad=0.4))), may=[CAN_NV(20, 0.6)], thoai=[nv_(0.3, 'Ta liều chút nguyên anh chi khí cuối cùng, dùng bí pháp mở cho ngươi một truyền tống trận thông tới Thi Âm Tông — ngươi có thể tới thẳng tổng bộ.')])
shot('s55', dai=3.0, **R([0, 3, 0.5]), hu=[PK_QUANH], nv=VLc(bieucam_co=dict(happy=0.2, angry=0.3)), may=[cam(goc=-30, xa=0.7, fov=26)], thoai=[vl4(0.3, 'Ồ? Đã mở được truyền tống trận — sao không tự mình về?')])
shot('s56', dai=7.0, **R([0, 7, 0.5]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.8))), may=[CAN_NV(-25, 0.7)],
     thoai=[nv_(0.3, 'Thi khôi không được rời ta quá trăm dặm — ta cũng vậy. Hai chúng ta mà xa nhau quá trăm dặm — nó chết ngay; còn ta, nếu nhục thân còn thì tâm thần tổn hại nặng; giờ là thân nguyên anh — kết cục chỉ có nguyên tán anh tiêu. Ta không muốn chết — không tới bất đắc dĩ, lại càng không muốn đồng quy vu tận với nó.')])
shot('s57', dai=3.6, **R([0, 3.6, 1.0]), hu=[PK_QUANH], nv=HAI_V(), may=[dict(t=0, vi=[-1.2, 1.8, 3.0], nhin=[2.6, 1.8, -2.8], fov=52)], hk=dict(rung=[[0.3, 0.6]]), am=dict(sfx=[['go-duc', 0.2, 0.6, 3]]))
shot('s58', dai=9.0, **R([0, 9, 0.6]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam=[[0, dict(angry=0.6, sad=0.5)], [4.0, dict(sad=0.8)]])), may=[CAN_NV(-20, 0.55)],
     thoai=[nv_(0.3, 'Ngô Vũ ta lấy nguyên anh thề — nếu nói với tiểu hữu nửa câu sai sự thật, tất bị thi khôi ăn thịt! Tiểu hữu — giúp lão phu một lần đi! A Ngốc — ta tặng ngươi. Chín lá bùa trên người nó — có từ khi ta phát hiện ra nó, mang sức mạnh khó lường.', to=1.1)])
shot('s59', dai=9.0, **R([0, 9, 0.6]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(happy=0.3, sad=0.3))), may=[CAN_NV(25, 0.7)],
     thoai=[nv_(0.3, 'Hơn nữa — ta cảm thấy linh lực ngươi thiên về âm hàn; công pháp Thi Âm Tông ta cũng là âm hàn. Ngươi tới được Khô Mang tùng lâm — hẳn là mượn hàn khí nơi này tu luyện. Hàn khí phế tích này thuộc hoàng âm trong thiên địa huyền hoàng. Ngươi mà tới Thi Âm Tông — lợi lớn: vì trong tông có một chỗ bế quan — hàn khí phẩm địa âm.')])
shot('s60', dai=4.0, **R([0, 4, 0.6]), hu=[PK_QUANH], nv=VLc(bieucam_co=dict(angry=0.4, blink=0.35)), may=[cam(goc=-30, xa=0.7, fov=26)], thoai=[vl4(0.3, 'Tổng bộ Thi Âm Tông đã có hàn khí phẩm địa âm — sao ngươi còn phải tới đây đột phá?')])
shot('s61', dai=7.0, **R([0, 7, 0.6]), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(sad=0.6))), may=[CAN_NV(-25, 0.7)],
     thoai=[dan(0.3, 'Thiếu niên này — trong mắt Ngô Vũ — cực kỳ cẩn thận: mặc lão nói gì, đối phương vẫn một vẻ ung dung bất bách.'), nv_(None, 'Tiểu hữu — ta đã lấy nguyên anh thề rồi… Haizz — thi khôi khác người sống: thực lực mỗi khi tới một mức nhất định, bắt buộc phải hút một lần hàn khí phẩm hoàng âm. Vì thế ta mới mang nó tới đây.')])
shot('s62', dai=4.0, **TRONG(nut=0.4, rung=[[0.4, 4, 1.2]], **MAN), hu=[PK_QUANH], nv=HAI_V(), cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[-3.2, 2.2, 4.2], nhin=[0, 2.4, -2], fov=60)], hk=dict(va=[[0.4, 0.2]], rung=[[0.4, 1.0]]), am=dict(sfx=[['tach', 0.4, 0.6], ['tach', 1.2, 0.5], ['go-duc', 0.5, 0.6, 3]]))
NUT = lambda **k: TRONG(**dict(dict(nut=-3, rung=[[0, 99, 0.8]], **MAN), **k))
shot('s63', dai=6.0, **NUT(), hu=[PK_QUANH], nv=HAI_V(nv=dict(NVv(), bieucam_co=dict(surprised=0.6, sad=0.6))), may=[CAN_NV(-30, 0.6)],
     thoai=[nv_(0.3, 'Tiểu hữu — nếu ngươi muốn mượn Thi Âm Tông tu luyện — cứ nói là đệ tử của ta. Ta dùng bí thuật riêng đưa ngươi qua — Thi Âm Tông sẽ không nghi. Tiểu hữu — không kịp nữa rồi, ngươi tự quyết!', to=1.1)])
shot('s64', dai=3.6, **NUT(rung=[[0, 99, 1.4]]), hu=[PK_QUANH, dict(loai='bui-no', vi=[-3, 3, -4], tu=0.6, co=1.2), dict(loai='bui-no', vi=[4, 2.5, -3], tu=1.0, co=1.0)], nv=HAI_V(), may=[dict(t=0, vi=[-3, 1.8, 4], nhin=[0, 2.4, -2], fov=60)], hk=dict(va=[[0.6, 0.2]], rung=[[0.6, 0.8]]), am=dict(sfx=[['go-duc', 0.3, 0.8, 3]]))
shot('s65', dai=5.0, **NUT(), hu=[PK_QUANH], nv=VLc(bieucam=[[0, dict(angry=0.5)], [3.6, dict(angry=0.3)]]), may=[cam(goc=-25, xa=0.7, fov=26)],
     thoai=[nghi(0.3, 'Không rời khỏi đây — đợi thi khôi kia vào, ta ắt gặp nguy. Kẻ đó — nhìn là biết khát máu giết chóc.')])
S[-1]['nv']['vl'] = VLd(dung(VL_L, 80), tt(VL_L, 80, t0=3.8, head=[0.3, 0, 0]), dung(VL_L, 80, t0=4.3), khong_chop=True)
# ĐOẠN G — TRẬN (năm góc bảy sắc trước mặt Ngô Vũ, ở (0.2, ·, 1.4))
TRAN_V = [0.2, 0.02, 1.4]
TRAN = lambda tu=0: [dict(loai='phap-tran', vi=TRAN_V, co=1.2 - i * 0.12, mau=m, tu=tu + i * 0.12, xoay=0.5 + i * 0.15) for i, m in enumerate(['do', 'vang', 'luc', 'lam', 'tim', 'trang', 'lam2'])] + \
       [dict(loai='loe-diem', vi=[TRAN_V[0] + math.cos(i * 1.2566) * 1.15, 0.05, TRAN_V[2] + math.sin(i * 1.2566) * 1.15], tu=tu + 0.6 + i * 0.15, mau='trang', co=0.15) for i in range(5)]
shot('s66', dai=5.0, **NUT(), hu=[PK_QUANH] + TRAN(0.8), nv=HAI_V(nv=dict(NVv(), hd=[NV_VAI()] + [dict(NV_VAI(0.4 + i * 0.7), p=dict(NV_VAI()['p'], handR=[-0.1 - 0.1 * (i % 2), 0.6, 0.2], handL=[0.1 + 0.1 * (i % 2), 0.6, 0.2], fingR='chi', fingL='chi')) for i in range(5)], bieucam_co=dict(angry=0.5))),
     cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-2.2, 2.6, 3.8], nhin=[TRAN_V[0], 0.3, TRAN_V[2]], fov=50)], chu=[dict(text='Truyền tống trận', kieu='goc', tu=2.0, den=4.6)])
VO = lambda **k: TRONG(**dict(dict(vo=-3, man=[-3, -2]), **k))
shot('s67', dai=3.6, **TRONG(nut=-3, vo=1.4, rung=[[0, 1.4, 1.6]], **MAN), hu=[PK_QUANH] + TRAN(-3) + [dict(loai='bui-no', vi=[x, 2.5, z], tu=1.4, co=2) for x, z in [(-4, -3), (3, -4), (0, -6), (-3, 3)]], nv=HAI_V(),
     cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[-3, 2, 4.5], nhin=[0, 2.4, -2], fov=62)], hk=dict(va=[[0.6, 0.15], [1.0, 0.2], [1.4, 0.3]], rung=[[0.2, 1.4]]), am=dict(sfx=[['no', 1.4, 0.9], ['go-duc', 0.2, 0.7, 1.4]]))
shot('s68', dai=3.6, **NGOAI(), hu=[dict(loai='bui-no', vi=[-6, 2, -12], tu=0, co=3)], nv=dict(tk=TKd(bieucam_co=dict(happy=0.3, angry=0.5), nhin=[[0, [-6, 2, -12]]])), may=[cam('tk', goc=-35, xa=0.9, fov=28)], hk=TOI, thoai=[noi('tk', 'tk', 0.4, 'Chủ nhân — lần này xem ngươi chạy đi đâu.')])
shot('s69', dai=4.6, **VO(), hu=TRAN(-3), nv=HAI_V(nv=dict(NVv(), hd=[NV_VAI(), bay([[2.6, VAI_V[0], VAI_C, VAI_V[1]], [3.4, TN[0], TN[1], TN[2]]], t0=2.6), dict(hd='dung', vi=[200, 200], huong=0, t0=3.4)], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.6))),
     cham=[[0.4, 3.0, 0.5]], may=[CAN_NV(-25, 0.6)], thoai=[nv_(0.3, 'Tiểu hữu — đi mau! Lão phu thoát được hay không — nhờ cả vào ngươi!', to=1.2)])
VO2 = VO()
shot('s70', dai=3.6, **VO2, hu=TRAN(-3) + [dict(loai='loe-diem', vi=[TRAN_V[0], 1, TRAN_V[2]], tu=1.4, mau='trang', co=0.8)], nv=dict(vl=VLd(dung(VL_L, 80), di(VL_L, [TRAN_V[0], TRAN_V[2]], 0.4, 1.4), dict(hd='dung', vi=[200, 200], huong=0, t0=1.4)), qn=QNd(dung(QN_B, -100))), cham=[[0.4, 2.4, 0.5]],
     may=[dict(t=0, vi=[-2, 1.4, 4], nhin=[0, 0.8, 1], fov=54)], hk=dict(va=[[1.4, 0.15]], rung=[[0, 3.6]]), am=dict(sfx=[['vut-nhanh', 1.0, 0.6]]))
shot('s71', dai=3.0, **VO2, hu=TRAN(-3), nv=dict(qn=QNd(dung(QN_B, -100), nhin=[[0, TN], [0.8, TRAN_V]], bieucam=[[0, dict(sad=0.7)], [1.4, dict(angry=0.5)]]), ), may=[cam('qn', goc=-30, xa=0.8, fov=28)])
S[-1]['nv']['qn']['hd'] += [di(QN_B, [TRAN_V[0], TRAN_V[2]], 1.6, 2.6), dict(hd='dung', vi=[200, 200], huong=0, t0=2.6)]
shot('s72', dai=4.6, **NGOAI(), hu=[dict(loai='bui-no', vi=[-6, 2, -12], tu=0, co=3), dict(loai='quang-do', vi=[-6, 1, -12], r=3, tu=1.4, mau=[0.8, 0.6, 1.0])], nv=dict(tk=TKd(bieucam=[[0, dict(happy=0.4, angry=0.4)], [1.6, dict(surprised=0.6, angry=0.8)], [3.0, dict(sad=0.4, angry=0.9)]], nhin=[[0, [-6, 1, -12]]])),
     may=[cam('tk', goc=-20, xa=0.7, fov=26)], hk=TOI)
# ống truyền tống (bay dọc +x; người đứng yên, ống cuộn)
ONG = lambda **bc: dict(boicanh='ong-sao', gio='dem', bc=bc)
OV, OA = [0, 0], [-1.6, 0.4]
shot('s73', dai=5.0, **ONG(), nv=dict(vl=VLd(bay([[0, 0, -0.9, 0], [9, 0, -0.9, 0]], lech=90), khong_chop=True, bieucam_co=dict(surprised=0.5))), cham=[[0, 5, 0.6]], may=[dict(t=0, vi=[-3, 0.2, 2.2], nhin=[1, -0.2, 0], fov=60)], hk=dict(rung=[[0, 5]]), am=dict(sfx=[['vut', 0.2, 0.6], ['gio', 0.2, 0.5, 4.6]]))
shot('s74', dai=4.6, **ONG(), nv=dict(vl=VLd(bay([[0, 0, -0.9, 0], [9, 0, -0.9, 0]], lech=90), tt([0, 0], 90, t0=0.6, cao=-0.9, head=[0, -0.7, 0])), qn=QNd(bay([[0, OA[0], -0.8, OA[1]], [9, OA[0], -0.8, OA[1]]], lech=90), bieucam=[[0, dict(surprised=0.8)], [2.6, dict(happy=0.6)], [3.6, dict(relaxed=0.6, blink=0.3)]], nhin=[[0, [0, 1, -3]], [1.0, [0, 1, 3]], [2.2, 'nv:vl']])),
     may=[dict(t=0, vi=[-0.2, 0.1, 1.6], nhin=[OA[0], 0.0, OA[1]], fov=44)])
shot('s75', dai=5.0, **ONG(sang=0.4), nv=dict(vl=VLd(bay([[0, 0, -0.9, 0], [9, 0, -0.9, 0]], lech=90)), qn=QNd(bay([[0, OA[0], -0.8, OA[1]], [9, OA[0], -0.8, OA[1]]], lech=90))), may=[dict(t=0, vi=[-4, 0.2, 0.4], nhin=[10, 0, 0], fov=56, den=dict(fov=48))], hk=dict(fade_ra=0.6), chu=[dict(text='Tập sau: Thi Âm Tông', kieu='giua', tu=3.6, den=5.0)], am=dict(sfx=[['vut-nhanh', 2.4, 0.7]]))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-46', tieu_de='Tiên Nghịch — Tập 46: Ngô Vũ', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
