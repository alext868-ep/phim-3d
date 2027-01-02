# Sinh shot Tập 39 "Thi mị" (Chương 83 – giữa 84) theo kich-ban/tap-39.md. Chạy: python shot/tap-39/_viet.py
# Bối cảnh: 'man-hoang' (song=True: suối dọc z ở x=5; trong=True: khoảng trống cây nhổ gốc r≈8 quanh (0,·,0), thi mị nằm giữa)
# Trục: VL chạy trái→phải (+x); khoảng trống thi mị ở PHẢI. Đối mặt: VL PHẢI (+x), Đằng Lệ TRÁI (−x), thi mị giữa-phải dưới đất. Máy phía +z nhìn −z (+x là phải).
# Thi mị: tạm dùng hac-y-nhan nhuộm xám xanh thối rữa (chờ mẫu riêng của Mac). Chuông: man-sang nhỏ; băng: gan-xanh lam + tô màu băng.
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
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
def dl(at, text, nv='dl', **k): return noi('dl', nv, at, text, **k)
VL4, DL, DLT, HYN = 'vuong-lam-24t-toc-dai', 'dang-le', 'dang-le-tham-hai', 'hac-y-nhan'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
HOLO = [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.03])]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
SONG = dict(boicanh='man-hoang', gio='chieu', bc=dict(song=True))
HOI = dict(boicanh='man-hoang', gio='chieu', bc={})
DEM = dict(boicanh='man-hoang', gio='trang-dem', bc=dict(trong=True))
LANH = dict(loc='saturate(0.75) hue-rotate(-10deg) brightness(1.35)')
VLv = lambda *hd, **k: dict(dict(ma=VL4, hd=list(hd), cam=CHAU_CO), **k)
DLTd = lambda *hd, **k: dict(dict(ma=DLT, hd=list(hd), bieucam_co=dict(angry=0.8, sad=0.3)), **k)
KIEM_HO = lambda nv='dlt', **k: dict({'loai': 'kim-giao', 'nv': nv, 'r': 0.9, 'toc': 0.8}, **k)   # phi kiếm hộ thân lượn quanh (vệt sáng bạc)
PK = lambda duong, **k: dict({'loai': 'phi-kiem-la', 'duong': duong, 'mau': [[0, 'luc']], 'co': 0.7}, **k)
TM_V = [1.0, -0.6]
TMd = lambda *hd, **k: dict(dict(ma=HYN, mau=[0.28, 0.34, 0.24], hd=list(hd) or [dict(hd='nga', vi=TM_V, huong=30, day=99)], bieucam_co=dict(blink=0.6, sad=0.4)), **k)
LUC_DAN = lambda **k: dict({'loai': 'qua-cau', 'vi': [TM_V[0], 0.9, TM_V[1]], 'mau': [0.3, 1, 0.45], 'r': 0.09}, **k)
XOAY = lambda **k: [dict(loai='kim-giao', tam=[TM_V[0], 0.9, TM_V[1]], r=0.5 + i * 0.25, toc=1.2 - i * 0.3, pha=i * 2, **k) for i in range(3)]
VL_F = [5.2, 0.5]; DL_F = [-5.2, 0.5]   # đối mặt quanh khoảng trống

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **HOI, hu=[dict(loai='day-lam', diem=[[0.6, 0.05, 0.6], [1.4, 0.05, 0.2], [2.4, 0.05, 0.4], [6.4, 0.05, 0.1]], sang=0.4)], nv=dict(dl=dict(ma=DL, mau=[1.0, 0.86, 0.45], hd=[dict(hd='dung-kiem', duong=[[0, 7.6, 0.3, 0.2], [3.2, 5.4, 0.3, 0.2]], lech=-90)])),
     may=[dict(t=0, vi=[6.6, 0.6, 1.8], nhin=[5.8, 0.2, 0.2], fov=44)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Thiếu chủ Đằng gia — Đằng Lệ, Trúc Cơ hậu kỳ — đuổi giết Vương Lâm vào Man Hoang tùng lâm. Vương Lâm để lại một cái bẫy: lam tuyến đằng.')])
shot('s02', dai=2.6, **HOI, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 39: Thi mị', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — BỜ SÔNG
BS = [3.3, 0.5]
shot('s03', dai=4.0, **SONG, nv=dict(vl=VLv(tt(BS, 90, spine=[0.6, 0, 0], handR=[-0.05, 0.5, 0.5], fingR='cam'), dung(BS, 90, t0=2.4), tt(BS, -90, t0=2.8, head=[0, 0.5, 0]), cam=CHAU_CO + HOLO, bieucam=[[2.8, dict(angry=0.5)]])),
     may=[cam(goc=-40, xa=1.6, fov=34)], am=dict(nen=[['suoi', 0.4]]), thoai=[dan(0.3, 'Hai ngày sau.'), vl4(None, 'Đúng là âm hồn bất tán.', to=0.85)])
shot('s04', dai=3.0, **SONG, hu=[KIEM_HO('vl', tu=0.2, r=0.7)], nv=dict(vl=VLv(dung(BS, 90), dict(hd='nhay-xuong', t0=0.8, tu_cao=0.9, vi=[7.2, 0.6], huong=90), di([7.2, 0.6], [12, 1.5], 1.6, 3.0))), may=[dict(t=0, vi=[5, 2.4, 8], nhin=[6, 1.0, 0.5], fov=52)], am=dict(nen=[['suoi', 0.4]]))
S[-1]['nv']['vl']['hd'] = [dung(BS, 90), dict(hd='dung-kiem', t0=0.6, duong=[[0.6, BS[0], 0, BS[1]], [1.2, 5, 1.2, 0.5], [1.8, 7.2, 0, 0.6]], lech=0), di([7.2, 0.6], [12, 1.5], 1.9, 3.0)]
DLT_B = [-2.0, 0.4]
shot('s05', dai=5.0, **SONG, hu=[KIEM_HO(tu=0)], nv=dict(dlt=DLTd(di([-8, -0.5], DLT_B, 0, 3.6, p=None), dung(DLT_B, 90, t0=3.6))), may=[dict(t=0, vi=[0.8, 1.5, 3.6], nhin=[-2.4, 1.2, 0.2], fov=42)], am=dict(nen=[['suoi', 0.3]]))
S[-1]['nv']['dlt']['hd'][0].pop('p', None)
shot('s06', dai=4.0, **SONG, hu=[KIEM_HO(tu=-2)], nv=dict(dlt=DLTd(dung(DLT_B, 90), khong_chop=True, bieucam_co=dict(angry=1.0))), may=[cam('dlt', goc=-20, xa=0.7, fov=28)],
     thoai=[dan(0.3, 'Lòng hận Vương Lâm của y đã vượt trên tất cả. Từ nhỏ đến lớn — là thiên chi kiêu tử — y chưa bao giờ nhục nhã, thảm hại đến thế. Tất cả — là nhờ Vương Lâm ban cho.')])
# ĐOẠN C — HỒI ỨC DÂY LEO
HU_DAY = lambda t_quat=-5: [dict(loai='day-lam', diem=[[-1.5 + j, 0.05, 0.2 + (j % 2) * 0.4], [0 + j, 0.05, -0.3], [1.5 + j, 0.05, 0.5]], quat=t_quat + j * 0.2) for j in range(3)]
DLh = lambda *hd, **k: dict(dict(ma=DL, mau=[1.0, 0.86, 0.45], hd=list(hd)), **k)
shot('s07', dai=4.0, **HOI, hu=HU_DAY(0.2) + [dict(loai='khoi', vi=[0.5, 0.6, 0.2], cao=1.2, n=12, co=0.05, a=0.35), dict(loai='loe-diem', vi=[0.5, 0.8, 0.2], tu=0.8, mau='lam2', co=0.3)], nv=dict(dl=DLh(dung([0.5, 0.2], -90), bieucam=[[0.6, dict(surprised=0.9)]])), cham=[[0.4, 3.0, 0.5]],
     may=[dict(t=0, vi=[2.8, 1.4, 3.2], nhin=[0.5, 0.6, 0.2], fov=46)], hk=dict(VA(loc='saturate(0.6) hue-rotate(-15deg)'), va=[[0.4, 0.15]]))
shot('s08', dai=4.0, **HOI, hu=HU_DAY(-1) + [dict(loai='phi-kiem-la', duong=[[0, 1.5, 1.2, 0], [0.8, -0.5, 0.8, 0.6], [1.6, 1.0, 0.6, -0.4], [4, 0.4, 1.0, 0.3]], mau=[[0, 'den']], co=1.0), dict(loai='va-cham', vi=[0.6, 0.4, 0.4], tu=1.6, co=0.5, mau='tim')],
     nv=dict(dl=DLh(tt([0.5, 0.2], -90, handR=[-0.3, 1.5, 0.4], fingR='cam'))), cham=[[0.6, 3.2, 0.5]], may=[dict(t=0, vi=[3.0, 2.0, 3.6], nhin=[0.5, 0.6, 0.2], fov=50)], hk=dict(VA(loc='saturate(0.6) hue-rotate(-15deg)'), va=[[0.8, 0.12], [1.6, 0.15]]))
shot('s09', dai=3.0, **HOI, hu=[PK([[0.3, 2.0, 1.4, 1.0], [0.6, 0.55, 1.35, 0.35], [1.2, 0.9, 1.6, 1.6]], tu=0.3), dict(loai='loe-diem', vi=[0.45, 1.3, 0.3], tu=0.6, mau='do', co=0.08)], nv=dict(dl=DLh(tt([0.5, 0.2], -90, handR=[-0.3, 1.5, 0.4], fingR='cam'), tt([0.5, 0.2], -90, t0=0.6, handR=[-0.15, 1.0, 0.1], fingR='relax'), bieucam=[[0.6, dict(aa=0.8, angry=0.8)]])),
     may=[cam('dl', bo='nguc', goc=-50, xa=1.3, fov=34)], hk=dict(VA(loc='saturate(0.6) hue-rotate(-15deg)'), va=[[0.6, 0.2]]))
shot('s10', dai=5.0, **HOI, hu=HU_DAY(-1) + [dict(loai='vat-bay', ten='hop-dan', duong=[[0.4, 0.6, 1.3, 0.3], [1.0, 0.5, 3.0, 0.2], [5, 0.5, 3.0, 0.2]], co=1.6), dict(loai='loe-diem', vi=[0.5, 3.0, 0.2], tu=1.2, mau='vang2', co=3), dict(loai='va-cham', vi=[0.5, 0.4, 0.2], tu=1.3, co=1.6, mau='vang')],
     nv=dict(dl=DLh(tt([0.5, 0.2], -90, handL=[0.2, 1.5, 0.4], fingL='palm'), dict(hd='dung-kiem', t0=2.8, duong=[[2.8, 0.5, 0, 0.2], [4.6, -10, 2, 0]], lech=-90))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[3.4, 2.4, 4.6], nhin=[0.5, 1.4, 0.2], fov=54)],
     hk=dict(VA(loc='saturate(0.6) hue-rotate(-15deg)'), loe=[[1.2, 0.35]]), chu=[dict(text='Nguyên bảo', kieu='goc', tu=0.8, den=2.6)],
     thoai=[dan(1.6, 'Pháp bảo bảo mệnh lão thái gia Đằng gia cho — chỉ đánh được một lần. Từ ngày có nó, y chưa từng gặp nguy tới mức phải dùng. Hai ngày trước — nếu không dùng, mạng đã mất.')])
shot('s11', dai=4.6, **SONG, hu=[KIEM_HO(tu=-2)], nv=dict(dlt=DLTd(dung(DLT_B, 90), bieucam_co=dict(sad=0.6, surprised=0.4))), may=[cam('dlt', goc=25, xa=1.0, fov=30)],
     thoai=[dan(0.3, 'Vương Lâm lại không bao giờ đánh chính diện — chỉ đánh lén; thanh kiếm quỷ dị kia phòng không xuể. Bất đắc dĩ, y liều tốn linh lực — thả phi kiếm lượn quanh người cả ngày để phòng thân.')])
# ĐOẠN D — UỐNG NƯỚC
DLT_S = [3.4, 0.2]
shot('s12', dai=4.0, **SONG, hu=[KIEM_HO(tu=-2)], nv=dict(dlt=DLTd(di(DLT_B, DLT_S, 0, 1.6), dict(hd='ngoi-xom', vi=DLT_S, huong=90, t0=1.8, p=dict(handL=[0.1, 0.5, 0.5], fingL='cam')))), may=[dict(t=0, vi=[5.8, 1.3, 3.0], nhin=[3.6, 0.7, 0.2], fov=44)], am=dict(nen=[['suoi', 0.4]]),
     thoai=[dan(1.8, 'Năm sáu ngày đuổi liên tục — miệng khô lưỡi đắng.')])
shot('s13', dai=3.0, **SONG, hu=[KIEM_HO(tu=-2)], nv=dict(dlt=DLTd(dict(hd='ngoi-xom', vi=DLT_S, huong=90, p=dict(handL=[0.05, 1.3, 0.2], fingL='cam', head=[-0.1, 0, 0])), bieucam=[[0.6, dict(relaxed=0.5)]])), may=[cam('dlt', goc=-30, xa=0.8, fov=28)], am=dict(nen=[['suoi', 0.4]]))
PK_TRUOC = [DLT_S[0] + 0.5, 1.2, DLT_S[1]]
shot('s14', dai=3.0, **SONG, hu=[KIEM_HO(tu=-2), PK([[0.2, PK_TRUOC[0] + 0.4, PK_TRUOC[1], PK_TRUOC[2]], [1.6, PK_TRUOC[0], PK_TRUOC[1], PK_TRUOC[2]]], tu=0.2), dict(loai='loe-diem', vi=PK_TRUOC, tu=0.2, mau='lam2', co=0.2)],
     nv=dict(dlt=DLTd(dict(hd='ngoi-xom', vi=DLT_S, huong=90, p=dict(handL=[0.05, 1.3, 0.2], fingL='cam')), khong_chop=True, bieucam=[[0.2, dict(surprised=1)]])), cham=[[0.2, 1.8, 0.45]], may=[dict(t=0, vi=[DLT_S[0] + 0.3, 1.3, DLT_S[1] + 1.3], nhin=[DLT_S[0] + 0.3, 1.15, DLT_S[1]], fov=36)], hk=dict(va=[[0.2, 0.2]]))
shot('s15', dai=4.0, **SONG, hu=[dict(loai='phi-kiem-la', duong=[[0, DLT_S[0] - 0.3, 1.5, 0.5], [0.6, PK_TRUOC[0] - 0.6, 1.3, 0.2], [1.2, PK_TRUOC[0] - 0.5, 1.4, 0.0], [1.8, PK_TRUOC[0] - 0.6, 1.3, 0.3], [4, DLT_S[0] - 0.3, 1.5, 0.6]], mau=[[0, 'den']], co=1.0),
     PK([[0, *PK_TRUOC], [0.6, PK_TRUOC[0] - 0.4, 1.3, 0.2], [1.2, PK_TRUOC[0] - 0.4, 1.4, 0.0], [1.8, PK_TRUOC[0] - 0.4, 1.3, 0.3], [2.4, PK_TRUOC[0] - 0.4, 1.3, 0.3], [2.4, 40, 2, 0]], run=[[0.6, 2.4]]), dict(loai='va-cham', vi=[PK_TRUOC[0] - 0.5, 1.35, 0.2], tu=0.6, co=0.3), dict(loai='va-cham', vi=[PK_TRUOC[0] - 0.5, 1.35, 0.1], tu=1.2, co=0.3), dict(loai='va-cham', vi=[PK_TRUOC[0] - 0.5, 1.35, 0.3], tu=1.8, co=0.3)],
     nv=dict(dlt=DLTd(dict(hd='ngoi-xom', vi=DLT_S, huong=90), di(DLT_S, [1.8, 0.4], 0.2, 0.7), dung([1.8, 0.4], 90, t0=0.7))), cham=[[0.6, 3.2, 0.5]], may=[dict(t=0, vi=[3.0, 1.6, 3.4], nhin=[2.8, 1.3, 0.2], fov=46)], hk=dict(va=[[0.6, 0.12], [1.2, 0.12], [1.8, 0.12]]), am=dict(sfx=[['keng', 0.6, 0.5], ['keng', 1.2, 0.5], ['keng', 1.8, 0.5]]))
shot('s16', dai=5.0, **SONG, hu=[KIEM_HO(tu=-2), dict(loai='hat-linh', tam=[1.8, 1.7, 0.6], r=0.2, cao=0.6, n=8, mau='xam')], nv=dict(dlt=DLTd(dung([1.8, 0.4], 90), khong_chop=True, bieucam_co=dict(angry=1.0, aa=0.6))), cham=[[0, 1.2, 0.4]], may=[cam('dlt', goc=-15, xa=0.6, fov=26)],
     thoai=[dl(1.2, 'Chết tiệt! Để ta bắt được ngươi — ta sẽ cho ngươi nếm hết cực hình thế gian, rồi rút hồn phách ngươi luyện sống! Đằng Lệ ta thề ở đây!', nv='dlt', to=1.2)])
shot('s17', dai=4.6, **HOI, hu=[dict(loai='loe-diem', vi=[0.1, 1.55, 0.1], tu=0.6, mau='do', co=0.03), PK([[1.6, 0.35, 1.2, 0.35]], tu=1.6, co=0.6)], nv=dict(vl=VLv(di([-6, 0], [2, 0], 0, 1.6), tt([2, 0], 90, t0=1.6, handR=[-0.05, 1.2, 0.35], fingR='chi', head=[0.3, 0, 0]), di([2, 0], [8, 0], 3.4, 4.6), bieucam=[[0.6, dict(sad=0.4, angry=0.5)]])),
     may=[dict(t=0, vi=[-2, 1.6, 3.4], nhin=[0, 1.3, 0], fov=44, den=dict(vi=[3, 1.6, 3.4], nhin=[3, 1.3, 0]))], thoai=[dan(2.0, 'Phi kiếm huyết luyện — kiếm tổn, chủ cũng bị liên luỵ.')])
# ĐOẠN E — THI MỊ (đêm trăng, khoảng trống)
shot('s18', dai=3.6, boicanh='man-hoang', gio='trang-dem', bc={}, nv=dict(vl=VLv(di([-6, 0], [-1, 0], 0, 2.0), dung([-1, 0], 90, t0=2.0))), may=[dict(t=0, vi=[-3, 1.6, 4], nhin=[-1, 1.3, 0], fov=46)], hk=LANH, thoai=[dan(0.4, 'Năm ngày sau, giữa đêm — một chạy một đuổi, đã vào tới sâu trong rừng.')])
shot('s19', dai=4.6, boicanh='man-hoang', gio='trang-dem', bc={}, hu=[dict(loai='loe-diem', vi=[-1, 1.18, 0.1], tu=0.2, mau='do', co=0.06)], nv=dict(vl=VLv(dung([-1, 0], 60))), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)], hk=LANH,
     thoai=[tdn(0.2, 'Tiểu tử — cảm thấy không? Hướng tây bắc có dao động linh lực dày đặc — đi xem.'), dan(None, 'Những ngày qua, Tư Đồ Nam ngày nào cũng căng đủ mười hai phần tinh thần — nhờ kiến thức của lão mà Vương Lâm tránh được hết hiểm nguy này tới hiểm nguy khác trong rừng.')])
VL_MEP = [5.5, 0.8]
HU_TM = lambda **k: [LUC_DAN()] + XOAY(**k)
shot('s20', dai=5.0, **DEM, hu=HU_TM(), nv=dict(vl=VLv(di([11, 1.5], VL_MEP, 0, 1.8), dung(VL_MEP, -90, t0=1.8), bieucam=[[2.0, dict(surprised=0.7)]]), tm=TMd()), may=[dict(t=0, vi=[7.6, 1.9, 2.2], nhin=[2.6, 0.6, -0.5], fov=56)], hk=LANH)
shot('s21', dai=4.6, **DEM, hu=HU_TM(), nv=dict(tm=TMd()), may=[dict(t=0, vi=[TM_V[0] + 1.2, 1.3, TM_V[1] + 1.2], nhin=[TM_V[0], 0.9, TM_V[1]], fov=38, den=dict(fov=35.7))], hk=LANH)
shot('s22', dai=5.0, **DEM, hu=HU_TM() + [dict(loai='loe-diem', vi=[VL_MEP[0], 1.18, VL_MEP[1] + 0.1], tu=0.2, mau='do', co=0.06)], nv=dict(vl=VLv(dung(VL_MEP, -90))), may=[cam(bo='nguc', goc=-20, xa=0.7, fov=30)], hk=LANH,
     thoai=[tdn(0.2, 'Lục đan? Không ngờ trong tu chân quốc cấp ba lại có kẻ tu lục đan đại pháp của ma đạo cấp bốn!', to=1.1), vl4(None, 'Lục đan là gì?')])
shot('s23', dai=9.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='hat-linh', tam=[0, 2, -3], r=4, cao=3, n=200, mau='xanh'), dict(loai='quang-do', vi=[0, 3, -6], r=2.4, tu=0, noi=[[0.2, 9]]), dict(loai='loe-diem', vi=[0, 2.5, -3], tu=7.6, mau='trang', co=6)],
     nv=dict(a=dict(ma='tam-to', mau=[0.3, 0.35, 0.3], hd=[dung([0, -3], 0)]), b=dict(ma='phac-nam-tu', mau=[0.3, 0.3, 0.35], co=1.3, hd=[dung([4, -7], -30), di([4, -7], [6, -10], 3, 5)])), may=[dict(t=0, vi=[0, 2.0, 5], nhin=[0, 2.2, -3], fov=56)], hk=VA(loc='sepia(0.3) brightness(0.9)'), chu=[dict(text='Lục đan (tạc đan)', kieu='goc', tu=0.6, den=3.6)],
     thoai=[tdn(0.2, 'Cách kết đan riêng của ma đạo nước cấp bốn — còn gọi là tạc đan. Nó khác kim đan chính thống: kim đan chỉ có một, còn lục đan không giới hạn số lượng. Ta nhớ có một tên điên ở nước cấp bốn có mấy vạn viên — tuy chỉ là Kết Đan, mà ngay Anh biến nước cấp năm cũng không muốn chọc. Lục đan ngoài tăng tu vi — tác dụng lớn nhất là tự bạo. Vạn viên cùng nổ — hắc hắc, uy lực ấy không phải chuyện đùa.')])
shot('s24', dai=2.6, **DEM, hu=HU_TM(), nv=dict(vl=VLv(dung(VL_MEP, -90), bieucam=[[0.4, dict(angry=0.3)]])), may=[cam(goc=-25, xa=0.65, fov=26)], hk=LANH, thoai=[vl4(0.4, 'Kẻ trước mặt có mấy viên — ông cảm được không?')])
shot('s25', dai=6.0, **DEM, hu=HU_TM() + [dict(loai='loe-diem', vi=[VL_MEP[0], 1.18, VL_MEP[1] + 0.1], tu=0.2, mau='do', co=0.06)], nv=dict(vl=VLv(dung(VL_MEP, -90)), tm=TMd()), may=[dict(t=0, vi=[5, 1.4, 3], nhin=[TM_V[0], 0.5, TM_V[1]], fov=42)], hk=LANH, chu=[dict(text='Thi mị', kieu='goc', tu=1.6, den=4.6)],
     thoai=[tdn(0.2, 'Nó? Một viên là may rồi. Mà rõ ràng nó không phải người sống — là một thi mị mới có chút trí tuệ. Chắc sinh thời là người ma đạo nước cấp bốn, khoảnh khắc trước khi chết thi triển bí pháp hoá thành thi mị.')])
TRAN = [VL_MEP[0] - 0.05, 1.62, VL_MEP[1] + 0.1]
shot('s26', dai=3.6, **DEM, hu=HU_TM() + [dict(loai='phun-khi', tu_vi=[TM_V[0] + 0.5, 0.35, TM_V[1] + 0.3], den_vi=TRAN, tu=0.4, den=1.2, mau=[0.3, 1, 0.45], day=0.03, xoan=0.5)],
     nv=dict(tm=TMd(dict(hd='nga', vi=TM_V, huong=30, day=99, p=None)), vl=VLv(dung(VL_MEP, -90))), cham=[[0.4, 2.4, 0.5]], may=[dict(t=0, vi=[TM_V[0] + 1.0, 0.6, TM_V[1] + 1.6], nhin=[TM_V[0] + 0.5, 0.4, TM_V[1]], fov=40)], hk=dict(LANH, va=[[0.5, 0.15]]))
S[-1]['nv']['tm']['hd'][0].pop('p', None)
VL_LUI = [6.8, 1.2]
shot('s27', dai=2.4, **DEM, hu=HU_TM(), nv=dict(vl=VLv(di(VL_MEP, VL_LUI, 0, 0.4), dung(VL_LUI, -90, t0=0.4), bieucam_co=dict(surprised=0.5))), may=[cam(goc=-40, xa=1.6, fov=36)], hk=LANH)
BONG = [dict(loai='hat-linh', tam=[VL_LUI[0] - 1.6, 1.3, VL_LUI[1]], r=0.35, cao=1.4, n=80, mau='xanh')]
shot('s28', dai=5.0, **DEM, hu=HU_TM() + BONG + [dict(loai='suong-den', nv='bong', tu=-5, an=99)], nv=dict(vl=VLv(dung(VL_LUI, -90)), bong=dict(ma=HYN, hd=[dung([VL_LUI[0] - 1.6, VL_LUI[1]], 90)])), cham=[[0.6, 3.6, 0.5]],
     may=[dict(t=0, vi=[VL_LUI[0] + 0.4, 1.6, VL_LUI[1] + 2.4], nhin=[VL_LUI[0] - 1.0, 1.4, VL_LUI[1]], fov=44)], hk=LANH, thoai=[noi('tm', None, 0.8, 'Cút…… chỗ này…… ngươi…… chết……', to=0.9)])
shot('s29', dai=3.6, **DEM, hu=HU_TM(den=0.6) + [dict(loai='hat-linh', tam=[VL_LUI[0] - 1.6, 1.3, VL_LUI[1]], r=3, cao=2, n=80, mau='xanh')], nv=dict(vl=VLv(dung(VL_LUI, -90)), tm=TMd()), may=[dict(t=0, vi=[12, 3.4, 6], nhin=[3, 0.8, 0], fov=54)], hk=LANH)
VL_CHO = [8.2, 1.0]
shot('s30', dai=5.0, **DEM, hu=[LUC_DAN()], nv=dict(vl=VLv(di(VL_LUI, VL_CHO, 0, 1.6), dung(VL_CHO, -90, t0=1.6), bieucam=[[2.0, dict(angry=0.6)]])), may=[cam(goc=-25, xa=0.9, fov=30)], hk=LANH, am=dict(nhac='cang', nhac_to=0.3))
# ĐOẠN F — DỤ VÀO (VL đứng phải ở VL_F; Đằng Lệ tới từ trái, dừng DL_F)
HU_F = lambda **k: [LUC_DAN()] + k.get('them', [])
shot('s31', dai=4.0, **DEM, hu=[KIEM_HO(tu=0), dict(loai='va-cham', vi=[-14, 1.5, 0.5], tu=1.0, co=0.5)], nv=dict(dlt=DLTd(di([-18, 0.5], [-12, 0.5], 0, 3.6), tt([-12, 0.5], 90, t0=3.0, handL=[0.2, 1.4, 0.5], fingL='chi'), bieucam=[[3.0, dict(happy=0.5, angry=0.7)]])),
     may=[dict(t=0, vi=[-16, 1.8, 5], nhin=[-14, 1.3, 0.5], fov=46, den=dict(nhin=[-11, 1.3, 0.5]))], hk=LANH)
shot('s32', dai=4.0, **DEM, hu=[KIEM_HO(tu=-2), LUC_DAN()], nv=dict(dlt=DLTd(di([-12, 0.5], DL_F, 0, 2.0), dung(DL_F, 90, t0=2.0), nhin=[[0, 'nv:vl'], [1.0, [0, 1, -3]], [2.2, 'nv:vl']]), vl=VLv(dung(VL_F, -90))), may=[cam('dlt', goc=-25, xa=1.1, fov=30)], hk=LANH,
     thoai=[dl(2.4, 'Sao không chạy nữa?', nv='dlt')])
HAI = lambda vl_k=None, dl_k=None: dict(vl=VLv(*([dung(VL_F, -90)] if not (vl_k or {}).get('hd') else (vl_k or {})['hd']), **{k: v for k, v in (vl_k or {}).items() if k != 'hd'}), dlt=DLTd(*([dung(DL_F, 90)] if not (dl_k or {}).get('hd') else (dl_k or {})['hd']), **{k: v for k, v in (dl_k or {}).items() if k != 'hd'}))
NG4_V = [VL_F[0] - 0.8, 1.9, VL_F[1]]
shot('s33', dai=4.0, **DEM, hu=HU_F() + [PK([[0.4, VL_F[0] - 0.5, 1.3, VL_F[1]], [2.4, VL_F[0] - 2.5, 1.4, VL_F[1]]], tu=0.4), dict(loai='ngoc-phu-9', vi=NG4_V, tu=2.0, hang=2.4)], nv=HAI(vl_k=dict(hd=[tt(VL_F, -90, handR=[-0.1, 1.4, 0.5], fingR='chi'), tt(VL_F, -90, t0=1.4, handR=[-0.1, 1.35, 0.4], handL=[0.1, 1.35, 0.4], fingR='chi', fingL='chi')])),
     cham=[[0.6, 3.0, 0.5]], may=[cam(goc=-40, xa=1.5, fov=34)], hk=LANH)
CK_V = [DL_F[0] + 1.5, 9, DL_F[1] - 3]
CK = lambda **k: dict({'loai': 'cu-kiem', 'vi': CK_V, 'dai': 14, 'dich': [VL_F[0] - 1.0, VL_F[1]], 'bien': 6}, **k)
shot('s34', dai=4.6, **DEM, hu=HU_F() + [CK(tu=1.8), dict(loai='loe-diem', vi=[DL_F[0] + 0.3, 1.3, DL_F[1]], tu=1.2, mau='do', co=0.2)], nv=HAI(dl_k=dict(hd=[tt(DL_F, 90, handL=[0.1, 1.5, 0.2], fingL='cam', head=[0.3, 0, 0]), tt(DL_F, 90, t0=1.2, handL=[0.2, 1.4, 0.5], fingL='palm')], bieucam_co=dict(angry=0.8, happy=0.3))),
     cham=[[0.6, 3.6, 0.5]], may=[cam('dlt', goc=-35, xa=1.4, fov=40)], hk=LANH)
shot('s35', dai=3.0, **DEM, hu=HU_F() + [CK(tu=-3)], nv=HAI(dl_k=dict(hd=[tt(DL_F, 90, handL=[0.4, 1.6, 0.3], fingL='palm')])), may=[dict(t=0, vi=[0, 3, 12], nhin=[0, 5, 0], fov=60)], hk=LANH)
SAU_DL = [DL_F[0] - 0.6, 1.3, DL_F[1]]
CHUONG = lambda **k: dict({'loai': 'man-sang', 'vi': [DL_F[0], 0, DL_F[1]], 'r': 1.3, 'mau': 0xf0d890}, **k)
shot('s36', dai=3.6, **DEM, hu=HU_F() + [CK(tu=-3), PK([[0, VL_F[0] - 2.5, 1.4, VL_F[1]], [0.6, VL_F[0] - 2.5, 1.4, VL_F[1]], [0.6, SAU_DL[0] - 0.4, SAU_DL[1], SAU_DL[2]], [1.4, SAU_DL[0] - 0.3, SAU_DL[1], SAU_DL[2]], [3.6, SAU_DL[0] - 0.3, SAU_DL[1], SAU_DL[2]]]), CHUONG(tu=1.0)],
     nv=HAI(dl_k=dict(hd=[dung(DL_F, 90), tt(DL_F, 90, t0=0.8, handR=[-0.15, 1.0, 0.3], fingR='palm')], bieucam=[[0.6, dict(surprised=0.6)]])), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[DL_F[0] - 1.6, 1.6, DL_F[1] + 3.4], nhin=[DL_F[0], 1.2, DL_F[1]], fov=44)], hk=LANH, am=dict(sfx=[['chuong', 1.0, 0.4]]))
shot('s37', dai=2.6, **DEM, hu=[CHUONG(tu=-5), PK([[0, SAU_DL[0] - 0.3, SAU_DL[1], SAU_DL[2]], [2.6, SAU_DL[0] - 0.25, SAU_DL[1], SAU_DL[2]]], run=[[0, 2.6]]), dict(loai='va-cham', vi=[DL_F[0] - 1.25, 1.2, DL_F[1]], tu=0.3, co=0.3, mau='vang')], nv=HAI(), may=[dict(t=0, vi=[DL_F[0] - 2.6, 1.5, DL_F[1] + 1.2], nhin=[DL_F[0] - 1.2, 1.2, DL_F[1]], fov=40)], hk=LANH, am=dict(sfx=[['keng', 0.3, 0.4]]))
VL_TM = [TM_V[0] + 1.6, TM_V[1] + 0.8]
shot('s38', dai=3.6, **DEM, hu=HU_F() + [CK(tu=-3, chem=0.8), CHUONG(tu=-5), dict(loai='ngoc-phu-9', vi=NG4_V, tu=-3, hang=-2, ban=[0.3, 'x'], cham_t=[9, 9, 9])], nv=dict(HAI(vl_k=dict(hd=[dung(VL_F, -90), di(VL_F, VL_TM, 0.8, 1.6), dung(VL_TM, -90, t0=1.6)])), x=dict(ma=HYN, hd=[dung([2, -3], 0, cao=7)]), tm=TMd()),
     may=[dict(t=0, vi=[2, 3, 14], nhin=[1, 3, 0], fov=60)], hk=LANH)
S[-1]['hu'] = [h for h in S[-1]['hu'] if h['loai'] != 'ngoc-phu-9'] + [dict(loai='va-cham', vi=[0.5 + i * 0.6, 3.5 + i * 0.6, -1.5], tu=0.9 + i * 0.35, co=0.6, mau='vang') for i in range(4)]
S[-1]['nv'].pop('x')
shot('s39', dai=4.0, **DEM, hu=HU_F() + [CK(tu=-3, chem=2.6), CHUONG(tu=-5)] + [dict(loai='va-cham', vi=[0.5 + i * 0.6, 3.5 + i * 0.6, -1.5], tu=0.4 + i * 0.45, co=0.8, mau='vang') for i in range(4)], nv=dict(HAI(vl_k=dict(hd=[dung(VL_TM, -90)])), tm=TMd()),
     cham=[[0.6, 3.4, 0.5]], may=[dict(t=0, vi=[4, 2.4, 12], nhin=[0, 4, -1], fov=60)], hk=dict(LANH, va=[[0.4, 0.1], [0.85, 0.1], [1.3, 0.1], [1.75, 0.1]]), am=dict(sfx=[['no', 0.4, 0.4], ['no', 0.85, 0.4], ['no', 1.3, 0.4], ['no', 1.75, 0.4]]))
shot('s40', dai=3.0, **DEM, hu=HU_F() + [CK(tu=-3, chem=-0.5), dict(loai='vet-nut', vi=[TM_V[0] + 1, 0.02, TM_V[1]], huong=30, dai=8, tu=0, toc=0.1)], nv=dict(tm=TMd()), may=[dict(t=0, vi=[8, 2, 8], nhin=[1, 1.5, -1], fov=56)], hk=dict(LANH, rung=[[0, 0.6]]), am=dict(sfx=[['go-duc', 0.2, 0.6, 2.6]]))
TINH = lambda tu: dict(loai='gan-xanh', nv='vl', tu=tu, mau=[0.4, 0.7, 1.0])
shot('s41', dai=3.6, **DEM, hu=HU_F() + [CK(tu=-3), TINH(0.6), dict(loai='hao-quang', nv='vl', tu=0.8, mau='lam')], nv=dict(vl=VLv(dung(VL_TM, -90), dict(hd='dung', vi=[300, 300], huong=0, t0=1.6), khong_chop=True, bieucam_co=dict(angry=0.7))), cham=[[0.4, 2.6, 0.5]], may=[cam(goc=-30, xa=0.8, fov=30)], hk=LANH)
VL_XA = [7.5, 3.5]
shot('s42', dai=3.0, **DEM, hu=[dict(loai='loe-diem', vi=[VL_XA[0], 1.3, VL_XA[1]], tu=0.1, mau='lam2', co=0.8), dict(loai='loe-diem', vi=[VL_XA[0], 1.75, VL_XA[1] + 0.08], tu=0.6, mau='do', co=0.03)], nv=dict(vl=VLv(dung(VL_XA, -90), bieucam_co=dict(angry=0.5, sad=0.3))), may=[cam(goc=-20, xa=0.9, fov=30)], hk=LANH)
# ĐOẠN G — THI MỊ NỔI DẬY
shot('s43', dai=3.6, **DEM, hu=HU_F() + [CK(tu=-3, chem=0.2), dict(loai='bui-no', vi=[TM_V[0], 0, TM_V[1]], tu=0.5, co=2)], nv=dict(tm=TMd()), may=[dict(t=0, vi=[8, 3, 10], nhin=[1, 1.2, -0.5], fov=58)], hk=dict(LANH, rung=[[0.5, 0.8]], va=[[0.5, 0.2]]), am=dict(sfx=[['no', 0.5, 0.8], ['gam', 1.0, 0.7]]))
TM_LAO = [dict(hd='dung-kiem', duong=[[0, TM_V[0], 0, TM_V[1]], [0.6, TM_V[0] - 2, 1.5, TM_V[1]], [2.4, DL_F[0] + 1.6, 0.2, DL_F[1]], [3.6, DL_F[0] + 1.6, 0, DL_F[1]]], lech=-90)]
shot('s44', dai=3.6, **DEM, hu=HU_F() + [CK(tu=-3), dict(loai='khoi', vi=[TM_V[0], 0.6, TM_V[1]], cao=1.6, n=14, co=0.1, a=0.4)], nv=dict(tm=TMd(*TM_LAO, bieucam_co=dict(angry=1, aa=0.9)), dlt=DLTd(dung(DL_F, 90)), ), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[-1, 2, 8], nhin=[-3, 1.2, 0.3], fov=58)], hk=LANH, am=dict(sfx=[['gam', 0.2, 0.6]]))
TM_G = [DL_F[0] + 1.6, DL_F[1]]
TMg = lambda *hd, **k: TMd(*(hd or [tt(TM_G, -90, spine=[0.4, 0, 0], handR=[-0.2, 1.2, 0.5], handL=[0.2, 1.2, 0.5], fingR='om', fingL='om')]), **k)
shot('s45', dai=3.6, **DEM, hu=[CK(tu=-3)], nv=dict(dlt=DLTd(dung(DL_F, 90), tt(DL_F, 90, t0=1.2, handL=[0.2, 1.5, 0.55], fingL='chi'), bieucam=[[0.2, dict(surprised=0.9)], [1.2, dict(angry=0.8)]]), tm=TMg()), may=[cam('dlt', goc=-25, xa=0.8, fov=28)], hk=LANH)
LOI = lambda t0, n=6: [dict(loai='va-cham', vi=[TM_G[0] + (hash2(i) - 0.5) * 1.2, 0.6 + hash2(i + 3) * 1.2, TM_G[1] + (hash2(i + 7) - 0.5) * 1.2], tu=t0 + i * 0.4, co=0.7, mau='tim') for i in range(n)]
def hash2(i): return (math.sin(i * 12.9898) * 43758.5453) % 1
THIT = lambda t0: [dict(loai='hat-linh', tam=[TM_G[0], 1.0, TM_G[1]], r=1.2, cao=1.2, n=30, mau='xam')]
shot('s46', dai=4.6, **DEM, hu=[CK(tu=-3)] + LOI(0.6) + THIT(0.6), nv=dict(tm=TMg(bieucam_co=dict(aa=1, sad=1)), dlt=DLTd(tt(DL_F, 90, handL=[0.2, 1.5, 0.55], fingL='chi'))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[DL_F[0] + 4, 1.8, DL_F[1] + 4], nhin=[TM_G[0], 1.0, TM_G[1]], fov=50)], hk=dict(LANH, va=[[0.6 + i * 0.4, 0.1] for i in range(5)]),
     thoai=[dan(2.4, 'Lôi cầu uy lực cực lớn — trời sinh khắc chế mọi tử vật.')], am=dict(sfx=[['no', 0.6 + i * 0.4, 0.5] for i in range(5)] + [['gam', 1.0, 0.6]]))
S[-1]['nv']['tm']['mau'] = [0.18, 0.2, 0.16]
shot('s47', dai=3.0, **DEM, hu=[CK(tu=-3, chem=1.4)] + LOI(0.4, 10), nv=dict(dlt=DLTd(tt(DL_F, 90, handL=[0.3, 1.7, 0.5], fingL='chi'), bieucam_co=dict(happy=0.5, angry=0.7)), tm=TMg(mau=[0.18, 0.2, 0.16])), may=[cam('dlt', goc=25, xa=1.2, fov=32)], hk=LANH)
shot('s48', dai=2.6, **DEM, nv=dict(vl=VLv(dung(VL_XA, -90), bieucam=[[0.6, dict(surprised=0.5, angry=0.4)]])), may=[cam(goc=-25, xa=0.65, fov=26)], hk=LANH)
DAN_RA = [TM_G[0], 1.55, TM_G[1] - 0.15]
shot('s49', dai=3.6, **DEM, hu=[dict(loai='qua-cau', vi=DAN_RA, tu=1.2, mau=[0.3, 1, 0.45], r=0.09), dict(loai='loe-diem', vi=DAN_RA, tu=1.2, mau='xanh', co=0.4)], nv=dict(tm=TMg(tt(TM_G, -90, spine=[-0.2, 0, 0], head=[-0.3, 0, 0]), mau=[0.18, 0.2, 0.16], bieucam_co=dict(aa=1, angry=1))), cham=[[0.4, 2.6, 0.5]], may=[cam('tm', goc=-30, xa=0.9, fov=30)], hk=LANH, am=dict(sfx=[['gam', 0.2, 0.8]]))
SONG_NO = lambda t0: [dict(loai='man-sang', vi=[TM_G[0], 0, TM_G[1]], r=14, tu=t0, mau=0x9affb0, khu=t0 + 1.6), dict(loai='va-cham', vi=[TM_G[0], 1.2, TM_G[1]], tu=t0, co=4, mau='trang'), dict(loai='hat-linh', tam=[TM_G[0], 2, TM_G[1]], r=10, cao=6, n=120, mau='xam')]
shot('s50', dai=4.6, **DEM, hu=SONG_NO(0.4), nv=dict(dlt=DLTd(tt(DL_F, 90, handL=[0.3, 1.4, 0.2], fingL='palm')), vl=VLv(dung(VL_XA, -90))), cham=[[0.4, 3.4, 0.5]], may=[dict(t=0, vi=[10, 5, 22], nhin=[-2, 2, 0], fov=64)], hk=dict(LANH, rung=[[0.4, 1.2]], va=[[0.4, 0.3]], loe=[[0.4, 0.4]]), am=dict(sfx=[['no', 0.4, 1.0], ['no', 0.6, 0.8]]))
shot('s51', dai=4.0, **DEM, hu=[CHUONG(tu=-5), dict(loai='phun-khi', nv='dlt', den_vi=[DL_F[0], 1.2, DL_F[1] + 0.6], tu=0.6, den=1.6, mau=[0.8, 0.1, 0.1], day=0.05), dict(loai='loe-diem', vi=[DL_F[0], 1.3, DL_F[1]], tu=1.6, mau='vang', co=1.2)],
     nv=dict(dlt=DLTd(bieucam=[[0.4, dict(angry=1, aa=0.8)]], hd=[dung(DL_F, 90)])), cham=[[0.4, 2.8, 0.5]], may=[cam('dlt', goc=-30, xa=1.6, fov=34)], hk=LANH)
shot('s52', dai=3.6, **DEM, hu=[CHUONG(tu=-5, khu=1.4, bay_sac=[[0.2, 1.4]]), dict(loai='va-cham', vi=[DL_F[0] + 1.2, 1.2, DL_F[1]], tu=1.4, co=1.2, mau='vang')], nv=dict(dlt=DLTd(dung(DL_F, 90), bieucam_co=dict(surprised=0.8, sad=0.5))), may=[dict(t=0, vi=[DL_F[0] + 3.5, 1.6, DL_F[1] + 2.6], nhin=[DL_F[0], 1.2, DL_F[1]], fov=44)], hk=dict(LANH, va=[[1.4, 0.2]]), am=dict(sfx=[['keng', 1.4, 0.6]]))
LOP = [dict(loai='khien-sang', vi=[DL_F[0] + 0.9 + i * 0.15, 1.3, DL_F[1]], huong=90, r=1.1 + i * 0.15, tu=0.3 + i * 0.2, den=1.2 + i * 0.55, nut=0.9 + i * 0.55) for i in range(5)]
shot('s53', dai=4.6, **DEM, hu=LOP + [dict(loai='vat-bay', ten='ngoc-phu', duong=[[0.1 + i * 0.2, DL_F[0], 1.2, DL_F[1]], [0.4 + i * 0.2, DL_F[0] + 0.9 + i * 0.15, 1.3, DL_F[1]]], co=1.2) for i in range(3)],
     nv=dict(dlt=DLTd(tt(DL_F, 90, handR=[-0.2, 1.3, 0.5], fingR='palm'), bieucam_co=dict(angry=0.8, sad=0.6))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[DL_F[0] + 4, 1.8, DL_F[1] + 3], nhin=[DL_F[0] + 0.8, 1.3, DL_F[1]], fov=46)], hk=dict(LANH, va=[[0.9 + i * 0.55, 0.1] for i in range(5)]))
KHI_VANG = [dict(loai='hao-quang', nv='vl', tu=0.8, mau='vang'), dict(loai='man-sang', vi=[VL_XA[0], 0, VL_XA[1]], r=1.3, tu=0.8, mau=0xffd870)]
shot('s54', dai=4.0, **DEM, hu=KHI_VANG + [dict(loai='vat-bay', ten='ngoc-phu', duong=[[0.2, VL_XA[0] - 0.2, 1.3, VL_XA[1]], [0.6, VL_XA[0] - 0.3, 2.2, VL_XA[1]]], co=1.2)], nv=dict(vl=VLv(tt(VL_XA, -90, handR=[-0.1, 1.5, 0.4], fingR='palm'), dung(VL_XA, -90, t0=1.2), nhin=[[1.4, 'nv:dlt']], khong_chop=True, bieucam_co=dict(angry=0.6)), dlt=DLTd(dung(DL_F, 90))),
     may=[cam(goc=-20, xa=1.0, fov=30)], hk=LANH)
# ĐOẠN H — CƯỢC
DL_LUI = [DL_F[0] - 1.8, DL_F[1] - 1]
shot('s55', dai=4.0, **DEM, hu=[CK(tu=-3, vi=[TM_G[0] - 0.5, 4, TM_G[1] + 0.8], dai=12)], nv=dict(dlt=DLTd(tt(DL_F, 90, handL=[0.2, 1.5, 0.55], fingL='chi'), di(DL_F, DL_LUI, 1.0, 2.2), dung(DL_LUI, 90, t0=2.2)), tm=TMg(mau=[0.18, 0.2, 0.16])), may=[dict(t=0, vi=[-4, 2.6, 12], nhin=[-6, 2, 0], fov=60)], hk=LANH)
shot('s56', dai=6.0, **DEM, nv=dict(dlt=DLTd(dung(DL_LUI, 90), bieucam_co=dict(sad=0.8, surprised=0.5))), may=[cam('dlt', goc=-25, xa=0.8, fov=28)], hk=LANH,
     thoai=[dan(0.2, 'Lục đan của thi mị tự bạo — tuy không bằng một đòn toàn lực của Kết Đan, cũng có một nửa uy lực ấy. Nếu không có vô số pháp bảo, đổi người khác đã mất mạng tại chỗ.'), dl(None, 'Lỡ cái xác thối kia ném thêm một viên nữa… hôm nay ta chết ở đây.', nv='dlt', nghi=True)])
shot('s57', dai=3.0, **DEM, hu=KHI_VANG, nv=dict(vl=VLv(dung(VL_XA, -90), tt(VL_XA, -90, t0=1.4, handR=[-0.3, 1.35, 0.5], fingR='chi'), bieucam=[[0.4, dict(happy=0.3, angry=0.6)]])), may=[cam(goc=-30, xa=0.9, fov=30)], hk=LANH)
SAU_TIM = [DL_LUI[0] - 0.25, 1.35, DL_LUI[1]]
DL_CHAY = [DL_LUI[0] - 1.3, DL_LUI[1] - 0.5]
shot('s58', dai=3.0, **DEM, hu=[PK([[0, SAU_TIM[0] - 1.0, SAU_TIM[1], SAU_TIM[2]], [0.3, *SAU_TIM], [0.8, SAU_TIM[0] - 0.2, SAU_TIM[1], SAU_TIM[2]], [0.8, 40, 3, 0]]), dict(loai='va-cham', vi=SAU_TIM, tu=0.3, co=0.3, mau='vang')], nv=dict(dlt=DLTd(dung(DL_LUI, 90), di(DL_LUI, DL_CHAY, 0.4, 3.0), bieucam=[[0.3, dict(aa=0.6, sad=0.8)]])), may=[cam('dlt', goc=-50, xa=1.6, fov=36)], hk=dict(LANH, va=[[0.3, 0.2]]))
shot('s59', dai=3.6, **DEM, hu=KHI_VANG + [dict(loai='phun-khi', nv='vl', den_vi=[VL_XA[0] - 0.9, 1.5, VL_XA[1]], tu=0.9, den=2.0, mau=[0.75, 0.05, 0.08], day=0.08), PK([[1.6, VL_XA[0] - 0.9, 1.5, VL_XA[1]], [3.6, VL_XA[0] - 0.95, 1.5, VL_XA[1]]], tu=1.6, run=[[1.6, 3.6]])],
     nv=dict(vl=VLv(dung(VL_XA, -90), bieucam=[[0.4, dict(angry=0.6)], [0.8, dict(aa=0.8, angry=0.8)]])), cham=[[0.4, 2.6, 0.5]], may=[cam(goc=-40, xa=1.3, fov=32)], hk=LANH, am=dict(sfx=[['keng', 2.0, 0.6, 1.2]]))
shot('s60', dai=3.0, **DEM, hu=[PK([[0, VL_XA[0] - 0.95, 1.5, VL_XA[1]], [0.5, VL_XA[0] - 8, 2, VL_XA[1]], [0.5, DL_CHAY[0] - 2, 1.4, DL_CHAY[1]], [3, DL_CHAY[0] - 1.6, 1.4, DL_CHAY[1]]])], nv=dict(dlt=DLTd(dung(DL_CHAY, 90))), may=[dict(t=0, vi=[DL_CHAY[0] + 6, 2.4, DL_CHAY[1] + 8], nhin=[DL_CHAY[0], 1.4, DL_CHAY[1]], fov=54)], hk=LANH)
CK_VL = lambda **k: CK(**dict(dict(vi=[VL_XA[0] - 4, 12, VL_XA[1] - 4], dai=16, dich=[VL_XA[0], VL_XA[1]], bien=6), **k))
LOP2 = [dict(loai='khien-sang', vi=[DL_CHAY[0] - 0.9 - i * 0.2, 1.3, DL_CHAY[1]], huong=90, r=1.0 + i * 0.15, tu=0.5 + i * 0.2) for i in range(3)]
shot('s61', dai=6.0, **DEM, hu=LOP2 + [CK_VL(tu=1.6)], nv=dict(dlt=DLTd(dung(DL_CHAY, 90), dung(DL_CHAY, -90, t0=0.2, tu_huong=90, xoay=0.3), tt(DL_CHAY, -90, t0=1.2, handL=[0.2, 1.6, 0.55], fingL='chi'), bieucam_co=dict(angry=1.0))), cham=[[0.4, 3.0, 0.5]], may=[cam('dlt', goc=25, xa=1.2, fov=32)], hk=LANH,
     thoai=[dl(0.4, 'Cược! Xem kiếm ngươi đâm trúng ta trước — hay cự kiếm ta chém trúng ngươi trước! Ngươi mà thuấn di — lúc ấy không điều khiển nổi kiếm — ta nhân cơ chạy!', nv='dlt', nghi=True), dan(None, 'Y đã gần như dầu cạn đèn tắt — ở lại thêm là tự tìm đường chết.')])
shot('s62', dai=3.0, **DEM, hu=[CK_VL(tu=-3), dict(loai='loe-diem', vi=[VL_XA[0], 1.2, VL_XA[1] + 0.1], tu=1.6, mau='lam2', co=0.2)], nv=dict(vl=VLv(dung(VL_XA, -90))), may=[cam(bo='nguc', goc=20, xa=0.8, fov=30)], hk=LANH, thoai=[tdn(0.2, 'Điên rồi — thằng nhóc này điên thật rồi!', to=1.2)])
shot('s63', dai=2.4, **DEM, hu=[CK_VL(tu=-3)], nv=dict(vl=VLv(dung(VL_XA, -90), khong_chop=True, bieucam_co=dict(angry=0.9))), may=[cam(goc=-20, xa=0.6, fov=26)], hk=LANH, thoai=[vl4(0.2, 'Chưa tới lúc thuấn di — dừng!', to=1.15)])
TRUOC_DL = [DL_CHAY[0] - 0.6, 1.4, DL_CHAY[1]]
shot('s64', dai=3.6, **DEM, hu=LOP2 + [CK_VL(tu=-3), PK([[0, DL_CHAY[0] + 2, 1.4, DL_CHAY[1]], [0.6, DL_CHAY[0] + 2, 1.4, DL_CHAY[1]], [0.6, *TRUOC_DL], [3.6, *TRUOC_DL]])], nv=dict(dlt=DLTd(tt(DL_CHAY, -90, handL=[0.2, 1.6, 0.55], fingL='chi'))), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[DL_CHAY[0] - 3, 1.7, DL_CHAY[1] + 2.4], nhin=[DL_CHAY[0] - 0.4, 1.4, DL_CHAY[1]], fov=44)], hk=LANH)
shot('s65', dai=3.6, **DEM, hu=[CK_VL(tu=-3, vi=[VL_XA[0] - 0.5, 4.5, VL_XA[1]], dai=10), dict(loai='loe-diem', vi=[VL_XA[0] - 0.05, 1.8, VL_XA[1] + 0.1], tu=0.4, mau='do', co=0.04)], nv=dict(vl=VLv(dung(VL_XA, -90), khong_chop=True, bieucam_co=dict(angry=1.0, happy=0.4))), cham=[[0, 3.6, 0.55]],
     may=[cam(goc=-25, xa=0.9, fov=32)], hk=LANH, thoai=[vl4(1.6, 'Chết đi!', to=0.9)])
shot('s66', dai=3.0, **DEM, hu=[PK([[0, *TRUOC_DL], [0.4, TRUOC_DL[0] + 0.7, 1.35, TRUOC_DL[2]], [0.8, TRUOC_DL[0] + 1.6, 1.35, TRUOC_DL[2]], [3, TRUOC_DL[0] + 1.7, 1.35, TRUOC_DL[2]]]), dict(loai='hat-linh', tam=[DL_CHAY[0] + 0.4, 1.35, DL_CHAY[1]], r=0.3, cao=0.3, n=20, mau='do'), dict(loai='va-cham', vi=[DL_CHAY[0], 1.35, DL_CHAY[1]], tu=0.4, co=0.4, mau='vang')],
     nv=dict(dlt=DLTd(tt(DL_CHAY, -90, spine=[0.4, 0, 0], head=[0.2, 0, 0]), bieucam=[[0.4, dict(surprised=1, aa=0.8)]])), cham=[[0.4, 2.0, 0.5]], may=[cam('dlt', bo='nguc', goc=-60, xa=1.6, fov=34)], hk=dict(LANH, va=[[0.4, 0.25]]))
BEN_DL = [DL_CHAY[0] + 0.9, DL_CHAY[1] + 0.4]
shot('s67', dai=3.6, **DEM, hu=[CK_VL(tu=-3, chem=0.3), TINH(0), dict(loai='loe-diem', vi=[BEN_DL[0], 1.3, BEN_DL[1]], tu=0.35, mau='lam2', co=0.8), dict(loai='vet-nut', vi=[VL_XA[0], 0.02, VL_XA[1]], huong=60, dai=14, tu=0.5, toc=0.1)],
     nv=dict(vl=VLv(dung(VL_XA, -90), dict(hd='dung', vi=BEN_DL, huong=-90, t0=0.3)), dlt=DLTd(tt(DL_CHAY, -90, spine=[0.4, 0, 0]))), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[6, 4, 16], nhin=[10, 2, 1], fov=64)], hk=dict(LANH, rung=[[0.5, 0.8]], va=[[0.5, 0.2]]), am=dict(sfx=[['no', 0.5, 0.9]]))
# ĐOẠN I — BĂNG
BANG = [0.62, 0.82, 1.0]
shot('s68', dai=4.6, **DEM, hu=[dict(loai='gan-xanh', nv='dlt', tu=0.8, mau=[0.5, 0.8, 1.0]), dict(loai='hao-quang', nv='dlt', tu=1.4, mau='lam'), dict(loai='loe-diem', vi=[BEN_DL[0] - 0.4, 1.2, BEN_DL[1] - 0.2], tu=0.6, mau='lam2', co=0.3)],
     nv=dict(vl=VLv(dict(hd='quy', vi=BEN_DL, huong=-90, p=dict(handR=[-0.1, 0.9, 0.5], fingR='palm'))), dlt=DLTd(dict(hd='ngoi-bet', vi=DL_CHAY, huong=90), khong_chop=True, bieucam_co=dict(surprised=1, sad=0.8))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[DL_CHAY[0] + 0.4, 1.3, DL_CHAY[1] + 1.8], nhin=[DL_CHAY[0] + 0.4, 0.8, DL_CHAY[1]], fov=40)], hk=LANH)
TUONG = lambda: dict(ma=DLT, mau=BANG, hd=[dict(hd='ngoi-bet', vi=DL_CHAY, huong=90)], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.8))
shot('s69', dai=3.6, **DEM, nv=dict(tm=TMd(dung(TM_G, -90), mau=[0.18, 0.2, 0.16], nhin=[[0, [DL_CHAY[0], 1, DL_CHAY[1]]], [1.6, [BEN_DL[0], 1.5, BEN_DL[1]]]], bieucam=[[0.6, dict(surprised=0.6)], [1.6, dict(angry=0.8)]])), may=[cam('tm', goc=-25, xa=1.0, fov=30)], hk=LANH)
KIEM_BAC = [dict(loai='vat-bay', ten='kiem-bac', duong=[[0.4, VL_XA[0] - 2, 8, VL_XA[1] - 2], [2.4, VL_XA[0] - 0.5, 0.0, VL_XA[1]]], co=1.2, xoay=2)]
shot('s70', dai=4.0, **DEM, hu=[CK_VL(tu=-3, den=0.5)] + KIEM_BAC, nv={}, may=[dict(t=0, vi=[VL_XA[0] - 8, 3, VL_XA[1] + 10], nhin=[VL_XA[0] - 1, 3, VL_XA[1]], fov=56)], hk=LANH)
shot('s71', dai=3.6, **DEM, hu=[PK([[0, BEN_DL[0] + 0.5, 1.4, BEN_DL[1] + 0.4]], tu=0)], nv=dict(vl=VLv(tt(BEN_DL, -90, handL=[0.35, 1.0, 0.3], fingL='cam'), di(BEN_DL, [BEN_DL[0] + 3, BEN_DL[1] + 1.5], 0.8, 3.6)), dlt=dict(TUONG(), hd=[dict(hd='ngoi-bet', vi=DL_CHAY, huong=90), dict(hd='dung-kiem', t0=0.8, duong=[[0.8, DL_CHAY[0] + 0.4, 0.2, DL_CHAY[1] + 0.2], [3.6, BEN_DL[0] + 3.4, 0.2, BEN_DL[1] + 1.7]], lech=90)])),
     may=[cam(goc=-40, xa=1.6, fov=36)], hk=LANH)
shot('s72', dai=4.0, **DEM, hu=[dict(loai='loe-diem', vi=[BEN_DL[0] + 14, 1.3, BEN_DL[1] + 5], tu=3.0, mau='lam2', co=0.8)], nv=dict(tm=TMd(dung(TM_G, 90), di(TM_G, [TM_G[0] + 2, TM_G[1]], 0.4, 1.0), dung([TM_G[0] + 2, TM_G[1]], 60, t0=1.0), nhin=[[1.4, [VL_XA[0] - 0.5, 0, VL_XA[1]]], [2.2, [BEN_DL[0] + 14, 1.5, BEN_DL[1] + 5]]], mau=[0.18, 0.2, 0.16], bieucam_co=dict(angry=0.9, aa=0.6)),
     vl=VLv(dict(hd='dung-kiem', duong=[[0, BEN_DL[0] + 6, 0.3, BEN_DL[1] + 2], [3.0, BEN_DL[0] + 14, 0.3, BEN_DL[1] + 5]], lech=0), dict(hd='dung', vi=[300, 300], huong=0, t0=3.0))), may=[dict(t=0, vi=[TM_G[0] - 4, 2.4, TM_G[1] + 8], nhin=[TM_G[0] + 6, 1.2, TM_G[1] + 2], fov=60)], hk=LANH)
shot('s73', dai=4.0, **DEM, nv=dict(tm=TMd(dict(hd='nhay-xuong', tu_cao=-1, vi=[VL_XA[0] - 0.5, VL_XA[1]], huong=60), tt([VL_XA[0] - 0.5, VL_XA[1]], 60, t0=1.6, handR=[-0.05, 1.5, 0.2], fingR='cam', head=[-0.3, 0, 0]), cam=[['kiem-bac', 'rightHand', dict(pos=[0, 0, 0.05], den=3.2)]], mau=[0.18, 0.2, 0.16], bieucam=[[1.6, dict(happy=0.9)], [2.8, dict(aa=1)]])),
     may=[cam('tm', goc=-30, xa=1.2, fov=32)], hk=LANH, am=dict(sfx=[['gam', 0.3, 0.6]]))
# ĐOẠN K — ĐÁNG (rừng đêm khác, xa)
YEN = dict(boicanh='man-hoang', gio='trang-dem', bc={})
shot('s74', dai=4.6, **YEN, nv=dict(vl=VLv(di([-6, 0.5], [-1, 0.5], 0, 1.6), tt([-1, 0.5], 90, t0=1.8, handR=[-0.05, 1.5, 0.15], fingR='cam', head=[-0.35, 0, 0]), dict(hd='toa-thien', vi=[-1, 0.5], huong=60, t0=3.2), cam=CHAU_CO + HOLO, mau=[0.9, 0.9, 0.95]), dlt=dict(TUONG(), hd=[dict(hd='ngoi-bet', vi=[0.6, -0.4], huong=-90)])),
     may=[dict(t=0, vi=[-2.4, 1.6, 3.4], nhin=[-0.4, 0.9, 0], fov=46)], hk=LANH)
shot('s75', dai=3.0, **YEN, hu=[dict(loai='loe-diem', vi=[-1, 0.95, 0.55], tu=0.6, mau='do', co=0.06)], nv=dict(vl=VLv(dict(hd='toa-thien', vi=[-1, 0.5], huong=60), bieucam=[[0.4, dict(blink=1)], [1.2, dict(relaxed=0.3)]])), may=[cam(bo='nguc', goc=15, xa=0.8, fov=30)], hk=LANH,
     thoai=[tdn(1.0, 'Tiểu tử — lúc nãy ngươi điên à? Lão tử mà chậm một bước — mạng nhỏ ngươi đi đời rồi.')])
shot('s76', dai=8.0, **YEN, nv=dict(vl=VLv(dict(hd='toa-thien', vi=[-1, 0.5], huong=60), khong_chop=True, bieucam_co=dict(angry=0.3, relaxed=0.2))), may=[cam(goc=-25, xa=0.7, fov=28)], hk=LANH,
     thoai=[vl4(0.3, 'Cơ hội giết Đằng Lệ chỉ có một lần. Lỡ lúc ấy — linh lực hắn hồi lại thì không còn cơ hội nữa. Người này đuổi giết ta nhiều ngày — để hắn đi, sau này ắt là đại hoạ. Chi bằng cược một lần. Hơn nữa — tốc độ cự kiếm chém xuống tuỳ linh lực trong người hắn; lúc ấy hắn đã dầu cạn đèn tắt — nhất định không nhanh bằng phi kiếm của ta.')])
shot('s77', dai=7.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='quang-do', vi=[0, 4.6, -6], r=2.6, tu=0, noi=[[2.4, 7]])], nv={}, may=[dict(t=0, vi=[0.6, 2.0, 0.5], nhin=[0, 4.6, -6], fov=44)],
     thoai=[dan(0.3, 'Tư Đồ Nam im lặng — như lần đầu quen biết Vương Lâm.'), tdn(None, 'Ngươi đã đạt rồi. Tâm thái thế này — đủ đứng vững ở giới tu chân.', to=0.85), dan(None, 'Với Vương Lâm — lần đầu tiên, lão kính phục. Lão tự hỏi: nếu là mình — lúc ấy nhất định không dám cược.')])
shot('s78', dai=3.6, **YEN, nv=dict(vl=VLv(dict(hd='toa-thien', vi=[-1, 0.5], huong=60), nhin=[[0, 'nv:dlt']]), dlt=dict(TUONG(), hd=[dict(hd='ngoi-bet', vi=[0.6, -0.4], huong=-90)])), may=[cam(goc=25, xa=1.0, fov=30)], hk=LANH,
     thoai=[vl4(0.6, 'Dùng hắn làm đoạt cơ đại pháp — được chứ?')])
shot('s79', dai=8.0, **YEN, hu=[dict(loai='hat-linh', tam=[0.6, 1.0, -0.4], r=0.6, cao=1.0, n=20, mau='lam2')], nv=dict(dlt=dict(TUONG(), hd=[dict(hd='ngoi-bet', vi=[0.6, -0.4], huong=-90)])), may=[cam('dlt', goc=10, xa=0.7, fov=28, den=dict(fov=26.3))], hk=dict(LANH, fade_ra=0.5),
     chu=[dict(text='Tập sau: Lời nguyền', kieu='giua', tu=6.6, den=8.0)], thoai=[tdn(0.2, 'Hoàn toàn được. Hắn là Trúc Cơ hậu kỳ — dùng làm lô đỉnh cho đoạt cơ đại pháp, ngươi thành công rồi thì tu trong cảnh giới Trúc Cơ nhanh hơn người khác; lại ít nhiều lấy được một phần linh căn của hắn — thế thì tư chất ngươi cũng đổi. Thằng nhóc này trẻ thế mà tu vi thế — tư chất ắt kinh người. Ha ha — Vương Lâm, lần này ngươi cược mạng đổi về — đáng!')],
     am=dict(nhac='tram', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-39', tieu_de='Tiên Nghịch — Tập 39: Thi mị', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
