# Sinh shot Tập 41 "Phế tích" (cuối Chương 86 – 87) theo kich-ban/tap-41.md. Chạy: python shot/tap-41/_viet.py
# Bối cảnh: 'phe-tich' (MỚI: thạch châu (−11.5,9.6,−11.8) trên chóp tháp đổ đè hai tượng; cột sáng 'cot' rọi xuống 'cot_vi'; 'han' hàn khí ban đêm) · 'man-hoang' bìa rừng.
# VL đứng ở bìa phế tích (0,·,8) nhìn vào (−z). Chỗ tu: gian nhà sập dọn trống quanh (0,·,0) — "phổ thông ngũ phẩm".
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
def nghi(at, text): return noi('vl4', 'vl', at, text, nghi=True)
VL27 = 'vuong-lam-27t-truc-co'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
PT = lambda gio='may-xam', **bc: dict(boicanh='phe-tich', gio=gio, bc=bc)
COT_VI = [-6, -4]
VLv = lambda *hd, **k: dict(dict(ma=VL27, hd=list(hd) or [dung([0, 8], 180)], cam=CHAU_CO), **k)
THU = lambda ten, duong, lich=None, **k: dict({'loai': 'thu', 'ten': ten, 'vi': duong[0][1:], 'duong': duong, 'lich': lich or [[0, 'di', {}]]}, **k)
CAU = lambda **k: dict({'loai': 'qua-cau', 'r': 0.07, 'mau': [1, 0.25, 0.2]}, **k)
DEM = dict(loc='brightness(1.25) saturate(0.8) hue-rotate(-12deg)')
NHA = [0, 0]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='man-hoang', gio='chieu', bc={}, hu=[dict(loai='qua-cau', duong=[[0, 2, 1.6, 0], [2.0, 14, 1.6, 0]], r=0.07, mau=[0.15, 0.15, 0.15], den=2.0)], nv=dict(vl=VLv(dict(hd='dung-kiem', duong=[[0, -2, 0.3, 0], [2.2, 12, 0.3, 0]], lech=0), dung([12, 0], 90, t0=2.3))),
     may=[dict(t=0, vi=[4, 1.6, 4], nhin=[8, 1.2, 0], fov=50)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Bằng đoạt cơ đại pháp, sau ba năm chôn mình dưới đất, Vương Lâm đã Trúc Cơ. Cậu đi tìm đất cực âm — luồng sáng dẫn đường đen hẳn, rồi tan.')])
shot('s02', dai=2.6, **PT(), may=[dict(t=0, vi=[0, 2, 12], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 41: Phế tích', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — PHẾ TÍCH
shot('s03', dai=3.6, **PT(), nv=dict(vl=VLv(khong_chop=True, bieucam_co=dict(surprised=0.8))), may=[cam(goc=-20, xa=0.7, fov=28)])
shot('s04', dai=6.0, **PT(), nv=dict(vl=VLv()), may=[dict(t=0, vi=[0.6, 2.6, 10], nhin=[0, 2, -20], fov=58, den=dict(vi=[0.8, 6, 16], fov=64))], am=dict(nen=[['gio', 0.4]]))
shot('s05', dai=4.0, **PT(), hu=[THU('soi', [[0, -8, 0, -4], [4, 6, 0, -8]], lich=[[0, 'chay', {}]], dai=0.8), THU('ga', [[0, 4, 0, -2], [4, 2, 0, -3]])], nv={}, may=[dict(t=0, vi=[2, 1.2, 6], nhin=[-1, 0.5, -4], fov=52)], am=dict(sfx=[['chim', 1.6, 0.3]]))
shot('s06', dai=4.0, **PT(), nv={}, may=[dict(t=0, vi=[1.5, 1.2, 3.5], nhin=[0, 0, 0.5], fov=40)])
shot('s07', dai=5.0, **PT(), nv={}, may=[dict(t=0, vi=[-10, 4, 6], nhin=[-12, 3, -20], fov=56, den=dict(nhin=[8, 3, -24]))], thoai=[dan(0.6, 'Một cảnh tận thế — khiến người nhìn kinh hồn.')])
shot('s08', dai=3.0, **PT(), hu=[dict(loai='tho-nap', nv='vl', tu=0.3)], nv=dict(vl=VLv(bieucam=[[0.4, dict(blink=0.5)]])), may=[cam(goc=25, xa=0.8, fov=28)])
COT1 = [[0.6, 4.0]]
shot('s09', dai=4.0, **PT(cot=COT1, cot_vi=COT_VI), nv={}, cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[2, 3, 10], nhin=[-9, 6, -10], fov=56)], hk=dict(va=[[0.6, 0.15]]))
shot('s10', dai=3.6, **PT(cot=[[-5, 4]], cot_vi=COT_VI), nv=dict(vl=VLv(dung([0, 8], 180), dung([0, 8], 90, t0=1.2, tu_huong=180, xoay=0.5), bieucam=[[0.4, dict(surprised=0.4)]])), may=[cam(goc=-25, xa=1.0, fov=30)])
THU_BI = lambda t1=5: THU('soi', [[0, 14, 0, 2], [t1, COT_VI[0], 0, COT_VI[1]]], lich=[[0, 'di', dict(toc=0.5)]], dai=0.7)
shot('s11', dai=5.0, **PT(cot=[[-5, 8]], cot_vi=COT_VI), hu=[THU_BI(), dict(loai='vet-mau', a=[14, 2], b=[COT_VI[0] + 4, COT_VI[1] + 2.6], n=10, z=1)], nv={}, may=[dict(t=0, vi=[10, 1.4, 6], nhin=[6, 0.4, 0], fov=50, den=dict(nhin=[0, 0.4, -2]))])
S[-1]['hu'] = [S[-1]['hu'][0]]
shot('s12', dai=4.6, **PT(cot=[[-5, 4.6]], cot_vi=COT_VI), hu=[THU('soi', [[0, COT_VI[0] + 0.6, 0, COT_VI[1] + 0.4], [4.6, COT_VI[0] + 0.5, 0, COT_VI[1] + 0.3]], lich=[[0, 'rinh', {}], [2.6, 'dung', {}]], dai=0.7), dict(loai='hat-linh', tam=[COT_VI[0] + 0.6, 0.4, COT_VI[1] + 0.4], r=0.5, cao=0.6, n=40, mau='trang')],
     nv={}, cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[COT_VI[0] + 2.6, 1.0, COT_VI[1] + 2.0], nhin=[COT_VI[0] + 0.5, 0.4, COT_VI[1] + 0.3], fov=40)], am=dict(sfx=[['chim', 2.6, 0.3]]))
shot('s13', dai=3.6, **PT(cot=[[-5, 3.6]], cot_vi=COT_VI), hu=[THU('soi', [[0, COT_VI[0] + 0.5, 0, COT_VI[1] + 0.3], [3.6, -20, 0, -10]], lich=[[0, 'chay', {}]], dai=0.7)], nv={}, may=[dict(t=0, vi=[2, 2, 6], nhin=[-6, 1, -5], fov=52)])
shot('s14', dai=3.6, **PT(cot=[[-5, 4]], cot_vi=COT_VI), nv=dict(vl=VLv(dung([0, 8], 200), khong_chop=True, bieucam_co=dict(surprised=0.8))), may=[cam(goc=25, xa=0.7, fov=28)])
shot('s15', dai=4.0, **PT(cot=[[-5, 0.8], [3.0, 5]], cot_vi=COT_VI), hu=[dict(loai='hat-linh', tam=[COT_VI[0], 2, COT_VI[1]], r=1.4, cao=4, n=60, mau='trang')], nv=dict(vl=VLv(dung([0, 8], 200))), may=[dict(t=0, vi=[3, 2.4, 11], nhin=[-6, 2.5, -4], fov=52)])
S[-1]['hu'][0]['den'] = 1.6
BAT = lambda tt0: [THU('ga', [[tt0, -12, 0, 4], [tt0 + 1.5, COT_VI[0], 0, COT_VI[1]], [tt0 + 2.5, COT_VI[0] - 6, 0, COT_VI[1] - 4]], lich=[[0, 'di', {}]])]
shot('s16', dai=5.0, **PT('trua', cot=[[0.4, 1.6], [2.2, 3.4], [4.0, 5.0]], cot_vi=COT_VI), hu=BAT(0) + [THU('soi', [[1.8, 12, 0, 4], [3.2, COT_VI[0], 0, COT_VI[1]], [5, COT_VI[0] - 6, 0, COT_VI[1] + 6]], lich=[[0, 'di', {}]], dai=0.8)], nv={}, may=[dict(t=0, vi=[3, 3, 10], nhin=[-6, 1, -4], fov=52)], hk=dict(loc='sepia(0.15)'),
     thoai=[dan(0.3, 'Cứ thế tuần hoàn mấy lần. Vương Lâm đứng xem cả một ngày — cuối cùng nhìn ra chút manh mối.')])
shot('s17', dai=6.0, **PT('chieu'), nv=dict(vl=VLv(dung([0, 8], 200), bieucam_co=dict(relaxed=0.2))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Cột sáng này hiện ra — chắc chắn liên quan tới ánh mặt trời. Nơi này dù đã thành phế tích — vẫn còn vài thứ giống pháp khí chưa mất tác dụng, hấp thụ nắng mà hiện ra cảnh thần kỳ này.'), dan(None, 'Thú biết chỗ này chữa được thương rất nhiều — chỉ một ngày, Vương Lâm đã thấy không dưới hai mươi con thú bị thương tìm tới.')])
CV2 = [COT_VI[0] + 0.5, COT_VI[1] + 1.0]
shot('s18', dai=4.0, **PT('chieu', cot=[[0.4, 6]], cot_vi=COT_VI), nv=dict(vl=VLv(di([0, 8], CV2, 0, 2.4), tt(CV2, -150, t0=2.6, handR=[-0.1, 1.2, 0.5], fingR='palm'))), may=[dict(t=0, vi=[2, 1.8, 6], nhin=[-4, 1.4, -1], fov=50)])
shot('s19', dai=4.6, **PT('chieu', cot=[[-5, 6]], cot_vi=COT_VI), hu=[dict(loai='hat-linh', tam=[CV2[0] - 0.25, 1.2, CV2[1] - 0.45], r=0.15, cao=0.2, n=30, mau='vang2')], nv=dict(vl=VLv(tt(CV2, -150, handR=[-0.1, 1.2, 0.5], fingR='palm'))), may=[cam(bo='tayP', goc=-30, xa=0.9, fov=32)],
     thoai=[dan(0.6, 'Luồng khí này không phải linh lực — mà là một thứ vật chất Vương Lâm hoàn toàn xa lạ.')])
shot('s20', dai=4.0, **PT('chieu', cot=[[-5, 6]], cot_vi=COT_VI), hu=[dict(loai='loe-diem', vi=[CV2[0] - 0.15, 1.15, CV2[1] - 0.3], tu=0.6, mau='do', co=0.03), dict(loai='hat-linh', tam=[CV2[0] - 0.25, 1.2, CV2[1] - 0.45], r=0.15, cao=0.2, n=30, mau='vang2')],
     nv=dict(vl=VLv(tt(CV2, -150, handR=[-0.1, 1.0, 0.3], handL=[0.1, 1.1, 0.35], fingR='chi', fingL='palm'), tt(CV2, -150, t0=1.6, handL=[0.1, 1.2, 0.5], fingL='palm'), bieucam=[[2.2, dict(surprised=0.4)]])), cham=[[0.6, 3.0, 0.5]], may=[cam(bo='tayT', goc=30, xa=0.9, fov=32)])
shot('s21', dai=3.6, **PT('chieu'), nv=dict(vl=VLv(dict(hd='dung-kiem', duong=[[0, CV2[0], 0.3, CV2[1]], [3.0, -4, 0.3, -11]], lech=0))), may=[dict(t=0, vi=[2, 2, 2], nhin=[-3, 1.4, -6], fov=52, den=dict(nhin=[-4, 2, -11]))])
THAP = [-3, -9]
shot('s22', dai=5.0, **PT('chieu'), nv=dict(vl=VLv(dung(THAP, 180))), may=[dict(t=0, vi=[-2, 1.2, -6], nhin=[0, 6, -26], fov=60, den=dict(nhin=[0, 14, -26]))])
shot('s23', dai=5.0, **PT('chieu'), nv=dict(vl=VLv(dung(THAP, 180))), may=[dict(t=0, vi=[6, 4, 0], nhin=[-2, 6, -16], fov=62)])
shot('s24', dai=5.0, boicanh='mong-canh', gio='sang', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='loe-diem', vi=[0, 30, -20], tu=1.6, mau='trang', co=12), dict(loai='vat-bay', ten='tang-da', duong=[[2.0, 0, 30, -20], [4.6, -10, 6, -14]], co=6)], nv={}, may=[dict(t=0, vi=[0, 6, 20], nhin=[0, 14, -20], fov=60)], hk=VA(loc='sepia(0.3) hue-rotate(160deg) saturate(0.5)'),
     thoai=[dan(0.3, 'Trong đầu Vương Lâm bất giác hiện ra một cảnh tượng……')])
shot('s25', dai=4.0, **PT('chieu', cot=[[1.2, 4]], cot_vi=[THAP[0], THAP[1] + 2]), nv={}, may=[dict(t=0, vi=[-6, 6, -4], nhin=[-11.5, 9.6, -11.8], fov=44, den=dict(fov=41.4))], chu=[dict(text='thạch châu', kieu='goc', tu=0.6, den=3.6)])
shot('s26', dai=5.0, **PT('chieu'), nv=dict(vl=VLv(dung(THAP, -160), nhin=[[0, [-11.5, 9.6, -11.8]]], bieucam_co=dict(sad=0.2, relaxed=0.2))), may=[cam(goc=-30, xa=0.8, fov=28)],
     thoai=[nghi(0.3, 'Thứ này quá lớn — nhìn là biết không mang đi được. Nguyên lý chữa thương của nó ta còn chưa hiểu thấu — cưỡng ép tháo xuống, không biết có mất tác dụng không…')])
shot('s27', dai=4.0, **PT('chieu'), nv=dict(vl=VLv(di(THAP, [4, -4], 0, 4.0), bieucam=[[2.6, dict(surprised=0.3)]])), may=[dict(t=0, vi=[6, 2.2, 2], nhin=[1, 1.4, -6], fov=52, den=dict(nhin=[4, 1.4, -4]))])
TRONG = dict(boicanh='trong-nha', gio='chieu', bc={'cuaSang': '#8a8a88', 'den': False, 'tuongTruoc': True})
DO_SU = [dict(loai='vat', ten=['bat', 'chen', 'bat'][i % 3], vi=[-0.3 + i * 0.25, 0.02, 0.6 + (i % 2) * 0.2]) for i in range(5)] + [dict(loai='vat', ten='bat', vi=[0.4, 0.02, 1.1], co=1.2)]
shot('s28', dai=5.0, **TRONG, hu=DO_SU + [dict(loai='hat-linh', tam=[0.4, 0.05, 1.1], r=0.05, cao=0.02, n=6, mau='xam')], nv={}, may=[dict(t=0, vi=[0.6, 0.6, 2.0], nhin=[0.2, 0.05, 0.8], fov=40)], hk=dict(loc='saturate(0.4) brightness(0.8)'))
shot('s29', dai=4.0, **PT('chang-vang'), nv=dict(vl=VLv(dict(hd='dung-kiem', duong=[[0, 4, 0.3, -4], [3.6, 2, 0.3, 14]], lech=0))), may=[dict(t=0, vi=[8, 2.4, 4], nhin=[2, 1.2, 4], fov=56)], hk=dict(loc='brightness(0.7)'))
NGOAI = [2, 14]
shot('s30', dai=3.6, **PT('dem', han=0.2), nv=dict(vl=VLv(dung(NGOAI, 180), khong_chop=True)), may=[cam(goc=25, xa=1.2, fov=30)], hk=DEM)
shot('s31', dai=7.0, boicanh='trong-nha', gio='chieu', bc={'cuaSang': '#f0d8a8', 'den': False, 'tuongTruoc': True}, hu=[dict(loai='ban', vi=[0.4, 0, 0.6], w=1.2, d=0.7, h=0.72)] + [dict(loai='vat', ten='bat', vi=[0.2 + i * 0.2, 0.75, 0.6]) for i in range(4)] + [dict(loai='loe-diem', vi=[0.4, 1.4, 0.6], tu=4.0, mau='trang', co=4)],
     nv={f'n{i}': dict(ma=['dan-lang-1', 'dan-lang-2', 'dan-lang-3', 'dan-lang-4'][i], hd=[dict(hd='ngoi', ghe=[0.4 + [-0.7, 0.7, 0, 0][i], 0.42, 0.6 + [0, 0, -0.6, 0.6][i]], huong=[90, -90, 0, 180][i], tay='an')], bieucam=[[4.0, dict(surprised=0.6)]]) for i in range(4)},
     may=[dict(t=0, vi=[1.8, 1.5, 2.2], nhin=[0.4, 0.9, 0.6], fov=46)], hk=dict(VA(loc='sepia(0.4) saturate(0.5)'), fade_ra=0.8),
     thoai=[dan(0.3, 'Trong đầu Vương Lâm nảy ra một suy đoán táo bạo: một ngày nọ, rất nhiều người đang ngồi trước mâm cơm — tai hoạ đột ngột ập xuống; không ai hay biết gì — cả toà thành đã thành một phế tích chết lặng.')])
shot('s32', dai=4.6, **PT('dem', han=1.0), nv=dict(vl=VLv(dung(NGOAI, 180))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[6, 4, 20], nhin=[0, 1, -6], fov=58)], hk=DEM, am=dict(nen=[['gio', 0.4]]))
shot('s33', dai=4.0, **PT('dem', han=1.0), nv=dict(vl=VLv(dung(NGOAI, 180), bieucam_co=dict(relaxed=0.2))), may=[cam(goc=-25, xa=0.75, fov=28)], hk=DEM,
     thoai=[nghi(0.3, 'Xem quy mô phế tích này — dân số e không dưới nghìn vạn. Đất chết nghìn vạn người — hẳn là hoàng âm chi địa tốt nhất trong bốn loại thiên địa huyền hoàng rồi.')])
shot('s34', dai=9.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='quang-do', vi=[0, 4.6, -6], r=2.0, tu=0), CAU(vi=[-3, 2, -3], mau=[1, 0.25, 0.2], r=0.4), CAU(vi=[-1, 2, -3], mau=[0.8, 0.85, 0.95], r=0.4), CAU(vi=[1, 2, -3], mau=[0.3, 0.5, 1.0], r=0.4), CAU(vi=[3, 2, -3], mau=[0.7, 0.3, 1.0], r=0.4)],
     nv={}, may=[dict(t=0, vi=[0, 2, 4], nhin=[0, 2.6, -3], fov=52)], hk=VA(loc='brightness(1)'), chu=[dict(text='Thiên âm · Địa âm · Huyền âm · Hoàng âm', kieu='goc', tu=1.0, den=8.6)],
     thoai=[dan(0.3, 'Tư Đồ Nam từng giảng kỹ lúc cậu bế quan: đất cực âm có bốn loại — thiên âm, địa âm, huyền âm, hoàng âm. Hoàng âm đơn giản nhất: nơi chết nhiều sinh linh — chết càng nhiều càng tốt. Huyền âm khó hơn, phần lớn ở nơi cực lạnh. Địa âm càng khó — là khí toả ra từ vực sâu dưới đất, cần cơ duyên cực lớn. Còn thiên âm — gần như không thể có: phải đủ cả địa, huyền, hoàng cùng lúc mới biến hoá được. Phẩm càng cao — càng có lợi cho người tu.')])
CAU_VL = lambda vi, **k: CAU(vi=vi, **k)
shot('s35', dai=4.0, **PT('dem', han=1.0), hu=[dict(loai='hat-linh', tam=[NGOAI[0], 1.2, NGOAI[1] - 0.6], r=0.3, cao=0.3, n=30, mau='do'), CAU(vi=[NGOAI[0], 1.2, NGOAI[1] - 0.6], tu=1.6)], nv=dict(vl=VLv(tt(NGOAI, 180, handR=[-0.1, 1.2, 0.45], handL=[0.1, 1.2, 0.45], fingR='chi', fingL='chi'))), cham=[[0.6, 3.0, 0.5]], may=[cam(goc=-40, xa=1.3, fov=34)], hk=DEM)
shot('s36', dai=8.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[CAU(vi=[-3 + i * 2, 2.2, -3], mau=m, r=0.35) for i, m in enumerate([[0.7, 0.3, 1.0], [0.3, 0.5, 1.0], [0.8, 0.85, 0.95], [1, 0.25, 0.2]])] + [CAU(vi=[-3 + i * 2, 1.2 - j * 0.3, -3], mau=[0.9, 0.9, 0.9], r=0.05) for i in range(4) for j in range(4)],
     nv={}, may=[dict(t=0, vi=[0, 1.8, 4], nhin=[0, 1.6, -3], fov=52)], hk=VA(loc='brightness(1)'),
     thoai=[dan(0.3, 'Phép thử phẩm đất cực âm: cầu sáng có bốn màu — tím, lam, bạc, đỏ — ứng với thiên, địa, huyền, hoàng. Mỗi loại lại chia phổ thông, thượng giai, trầm âm, tuyệt âm — mỗi tầng mười phẩm. Thường thì phổ thông tam phẩm trở lên là tu được Hoàng Tuyền Thăng Khiếu Quyết; bát phẩm trở lên thì tăng tốc tu luyện.')])
CAU_N = [NGOAI[0], 1.2, NGOAI[1] - 0.6]
shot('s37', dai=3.6, **PT('dem', han=1.0), hu=[CAU(vi=CAU_N)] + [dict(loai='loe-diem', vi=CAU_N, tu=0.4 + i * 0.45, mau='do', co=0.25) for i in range(5)], nv={}, may=[dict(t=0, vi=[NGOAI[0] + 0.6, 1.3, NGOAI[1] + 0.2], nhin=CAU_N, fov=36)], hk=DEM, thoai=[dan(2.8, 'Năm lần — phổ thông ngũ phẩm.')])
VAO = [[0, NGOAI[0], NGOAI[1]], [4.6, -1, 4]]
shot('s38', dai=4.6, **PT('dem', han=1.0), hu=[CAU(duong=[[0, NGOAI[0], 1.2, NGOAI[1] - 0.6], [4.6, -1, 1.2, 3.4]])], nv=dict(vl=VLv(di([NGOAI[0], NGOAI[1]], [-1, 4], 0, 4.6), bieucam_co=dict(sad=0.3, angry=0.3))), may=[dict(t=0, vi=[3, 1.8, 10], nhin=[0.5, 1.2, 8], fov=50, den=dict(nhin=[-1, 1.2, 4]))], hk=dict(loc='brightness(1.2) saturate(0.7) hue-rotate(-15deg)'))
shot('s39', dai=2.6, **PT('dem', han=1.0), hu=[CAU(vi=[-1, 1.2, 3.4], r=0.1)] + [dict(loai='loe-diem', vi=[-1, 1.2, 3.4], tu=0.2 + i * 0.25, mau='do', co=0.3) for i in range(8)], nv={}, may=[dict(t=0, vi=[-0.4, 1.3, 4.2], nhin=[-1, 1.2, 3.4], fov=36)], hk=DEM)
TRUOC_THAP = [-5, -6]
shot('s40', dai=4.6, **PT('dem', han=1.0), hu=[CAU(duong=[[0, -1, 1.2, 3.4], [2.0, TRUOC_THAP[0], 1.2, TRUOC_THAP[1] + 0.6]])], nv=dict(vl=VLv(di([-1, 4], TRUOC_THAP, 0, 2.0), tt(TRUOC_THAP, 180, t0=2.2, spine=[0.2, 0, 0], handR=[-0.2, 0.9, 0.2], fingR='fist'), mau=[0.85, 0.9, 1.0], bieucam=[[2.4, dict(sad=0.6, angry=0.5)]])), may=[cam(goc=-30, xa=0.9, fov=30)], hk=dict(loc='brightness(1.15) saturate(0.6) hue-rotate(-20deg)'))
C2 = [TRUOC_THAP[0], 1.2, TRUOC_THAP[1] + 0.6]
shot('s41', dai=3.6, **PT('dem', han=1.0), hu=[CAU(vi=C2, den=0.8), CAU(vi=[C2[0] - 0.15, C2[1], C2[2]], tu=0.8, r=0.05), CAU(vi=[C2[0] + 0.15, C2[1], C2[2]], tu=0.8, r=0.05), dict(loai='loe-diem', vi=C2, tu=1.4, mau='do', co=0.3)], nv={}, may=[dict(t=0, vi=[C2[0] + 0.5, 1.3, C2[2] + 0.8], nhin=C2, fov=36)], hk=dict(DEM, va=[[0.8, 0.12]]),
     thoai=[dan(1.6, 'Tách đôi, chớp một — thượng giai nhất phẩm.')])
shot('s42', dai=5.0, **PT('dem', han=1.0), nv=dict(vl=VLv(dung(TRUOC_THAP, 180), mau=[0.85, 0.9, 1.0])), may=[dict(t=0, vi=[8, 10, 14], nhin=[-4, 2, -10], fov=60)], hk=DEM,
     thoai=[dan(0.3, 'Theo lần dò ban ngày, Vương Lâm biết phế tích này cực lớn — chỗ cậu đứng e chưa tới một phần vạn. Và càng vào sâu — hàn khí càng đặc.'), vl4(None, 'Đây tuyệt đối là — chỗ tu luyện tốt nhất!')])
shot('s43', dai=4.6, **PT('dem', han=1.0), nv=dict(vl=VLv(dung(TRUOC_THAP, 180), di(TRUOC_THAP, NHA, 0.4, 3.6), dung(NHA, 180, t0=3.6))), may=[dict(t=0, vi=[3, 2.2, 4], nhin=[-2, 1.2, -2], fov=52)], hk=DEM,
     thoai=[dan(0.4, 'Vị trí này — phân tích xong, cậu thấy hợp với thân thể mình nhất. Hoàng Tuyền Thăng Khiếu Quyết đòi hỏi đất cực âm phải tuần tự tiệm tiến — điều Tư Đồ Nam dặn đi dặn lại trước khi ngủ say.')])
VLn = lambda **k: VLv(dict(hd='toa-thien', vi=NHA, huong=180), **k)
shot('s44', dai=7.0, **PT('dem', han=1.0), hu=[dict(loai='hat-linh', tam=[0, 1.6, -0.6], r=0.6, cao=0.5, n=30, mau='do')], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[cam(goc=25, xa=1.3, fov=32)], hk=DEM, chu=[dict(text='Hoàng Tuyền Thăng Khiếu Quyết', kieu='goc', tu=1.0, den=4.0)],
     thoai=[dan(0.3, 'Hoàng Tuyền Thăng Khiếu Quyết chia chín tầng — cứ tu xong ba tầng là ngưng trong người một viên hàn đan. Khi đủ chín tầng, ba viên hàn đan hoà vào nhau — có tỉ lệ thẳng lên Kết Đan.')])
shot('s44b', dai=1.6, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[CAU(vi=[0, 0.9 + i * 0.35, 0.15], mau=[0.3, 0.6, 1.0], r=0.06, tu=i * 0.15) for i in range(3)] + [CAU(vi=[0, 1.25, 0.15], mau=[1, 0.85, 0.3], r=0.1, tu=1.0)], nv=dict(vl=dict(ma=VL27, mau=[0.6, 0.75, 1.0], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)])), may=[dict(t=0, vi=[0, 1.3, 2.6], nhin=[0, 1.1, 0], fov=44)], hk=VA(loc='brightness(1)'))
shot('s45', dai=6.0, **PT('dem', han=1.0), nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[cam(goc=-20, xa=0.8, fov=28)], hk=DEM,
     thoai=[dan(0.3, 'Đó là lý do lớn nhất khiến Vương Lâm quyết tu nó — cũng là pháp quyết Tư Đồ Nam biết hợp với cậu nhất, lại khá nhanh. Nhanh hơn thì cũng có — như đoạt đan đại pháp; nhưng bắt sống một Kết Đan với Vương Lâm lúc này — chẳng khác gì tự sát.')])
shot('s46', dai=8.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[CAU(vi=[0, v, 0.15], mau=[0.9, 0.9, 0.9], r=0.05) for v in (0.95, 1.25, 1.65)] + [CAU(vi=[0, v, 0.15], mau=[0.3, 0.6, 1.0], r=0.07, tu=2 + j * 1.5) for j, v in enumerate((0.95, 1.25, 1.65))] + [dict(loai='gan-xanh', nv='vl', tu=5.5, mau=[0.4, 0.7, 1.0])],
     nv=dict(vl=dict(ma=VL27, mau=[0.6, 0.75, 1.0], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)])), may=[dict(t=0, vi=[0, 1.3, 2.6], nhin=[0, 1.2, 0], fov=44)], hk=VA(loc='brightness(1)'),
     thoai=[dan(0.3, 'Hàn đan thành nhờ xung khiếu — quá trình bắt buộc của công pháp này. Có ba huyệt khiếu lớn: đan điền, khí hải, tổ khiếu. Khoảnh khắc phá khiếu — hàn đan ngưng ra; hàn đan hiện thì linh lực trong người lập tức chuyển thành âm hàn chi lực. Còn tỉ lệ xung khiếu thành công — liên quan mật thiết tới phẩm đất cực âm.')])
shot('s47', dai=4.0, **PT('sang-suong', han=0.3), nv=dict(vl=VLn(bieucam=[[1.6, dict(blink=0)]])), may=[dict(t=0, vi=[4, 2.6, 6], nhin=[0, 1, 0], fov=54)])
DON = [dict(loai='vat-bay', ten='tang-da', duong=[[0.6 + i * 0.1, (i % 3 - 1) * 0.8, 0.2, (i // 3 - 0.5) * 0.8], [1.4 + i * 0.1, (i % 3 - 1) * 4, 0.2, (i // 3 - 0.5) * 4]], co=0.4) for i in range(6)]
shot('s48', dai=4.0, **PT('sang'), hu=DON, nv=dict(vl=VLv(dung([1.5, 2.5], -150), tt([1.5, 2.5], -150, t0=0.4, handR=[-0.4, 1.2, 0.5], fingR='palm'))), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[3.6, 2.2, 4.4], nhin=[0, 0.6, 0], fov=50)])
SACH = [['sach', 'rightHand', dict(pos=[0, 0.02, 0.04])]]
shot('s49', dai=4.6, **PT('sang'), nv=dict(vl=VLv(dict(hd='toa-thien', vi=NHA, huong=180, p=dict(handR=[-0.1, 0.95, 0.35], handL=[0.1, 0.95, 0.35], fingR='cam', fingL='cam', head=[0.35, 0, 0])), cam=CHAU_CO + SACH)), may=[cam(bo='tayP', goc=-35, xa=1.1, fov=32)],
     thoai=[dan(0.3, 'Chính là cuốn trận pháp cậu dùng trung phẩm linh thạch đổi được ở Đằng gia thành hai năm trước. Trong sách vẽ tỉ mỉ mấy trận pháp, có trận đồ, cách bày đặt giới thiệu rất đầy đủ.')])
shot('s50', dai=4.6, **PT('trua'), nv=dict(vl=VLv(dict(hd='toa-thien', vi=NHA, huong=180, p=dict(handR=[-0.2, 1.2, 0.45], fingR='chi')), bieucam_co=dict(blink=1))), may=[cam(goc=30, xa=1.1, fov=32)])
shot('s51', dai=6.0, **PT('hoang-hon'), nv=dict(vl=VLn(bieucam_co=dict(sad=0.3))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[vl4(0.5, 'Trận pháp bác đại tinh thâm. Sách này chỉ tả vài trận nhỏ rất đơn giản — mà ta tốn cả một ngày mới miễn cưỡng hiểu được đôi chút. Nhất là mấy phần diễn hoá — đòi sức suy toán; càng về sau càng khó.', to=0.85)])
DA_BAY = [dict(loai='vat-bay', ten='tang-da', duong=[[0.4 + i * 0.35, 6 - i, 0.2, 6 - i], [1.0 + i * 0.35, math.cos(i * 0.8) * 2.2, 0.2, math.sin(i * 0.8) * 2.2], [9, math.cos(i * 0.8) * 2.2, 0.2, math.sin(i * 0.8) * 2.2]], co=0.35) for i in range(8)]
shot('s52', dai=5.0, **PT('hoang-hon'), hu=DA_BAY, nv=dict(vl=VLv(dung([0, 0.6], 180), tt([0, 0.6], 180, t0=0.3, handR=[-0.3, 1.2, 0.5], fingR='palm'))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[3, 3, 5], nhin=[0, 0.4, 0], fov=54)], chu=[dict(text='Tiểu mê tung trận', kieu='goc', tu=2.4, den=4.6)],
     thoai=[dan(0.4, 'Vẽ hồ lô theo mẫu — rốt cuộc cũng bày được một trận tên là tiểu mê tung trận.')])
DA_DAT = [dict(loai='vat', ten='tang-da', vi=[math.cos(i * 0.8) * 2.2, 0.15, math.sin(i * 0.8) * 2.2], co=0.35) for i in range(8)]
shot('s53', dai=4.0, **PT('hoang-hon'), hu=DA_DAT, nv=dict(vl=VLv(dung([0, 0.6], 180), bieucam=[[0.6, dict(happy=0.3, sad=0.3)]])), may=[dict(t=0, vi=[3.5, 2.6, 4.5], nhin=[0, 0.3, 0], fov=54)])
MU = [dict(loai='hoi-nuoc', vi=[0, 0, 0], r=3, tu=1.2), dict(loai='man-sang', vi=[0, 0, 0], r=3.0, tu=1.2, mau=0xb0b8c0)]
shot('s54', dai=4.0, **PT('hoang-hon'), hu=DA_DAT + MU, nv=dict(vl=VLv(tt([0, 0.6], 180, handR=[-0.1, 1.2, 0.5], handL=[0.1, 1.2, 0.5], fingR='chi', fingL='chi'))), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[5, 2.6, 6], nhin=[0, 1, 0], fov=54)])
shot('s55', dai=4.6, **PT('hoang-hon'), hu=DA_DAT + [dict(m, tu=-3) for m in MU], nv=dict(vl=VLv(dung([0, 0.6], 180), bieucam_co=dict(happy=0.2, sad=0.4))), may=[cam(goc=25, xa=0.8, fov=28)],
     thoai=[nghi(0.3, 'Trận này nhốt vài phàm nhân thì thừa sức — nhưng với người tu tiên thì như không có, chẳng hộ pháp được gì.')])
DA_BAY2 = [dict(loai='vat-bay', ten='tang-da', duong=[[0.4 + i * 0.3, 7, 0.2, -5 + i], [1.0 + i * 0.3, math.cos(i * 0.6 + 0.3) * 3.4, 0.2, math.sin(i * 0.6 + 0.3) * 3.4], [9, math.cos(i * 0.6 + 0.3) * 3.4, 0.2, math.sin(i * 0.6 + 0.3) * 3.4]], co=0.3) for i in range(10)]
shot('s56', dai=4.6, **PT('chang-vang'), hu=DA_DAT + DA_BAY2 + [dict(m, tu=-3) for m in MU], nv=dict(vl=VLv(dung([0, 0.6], 180), tt([0, 0.6], 180, t0=1.6, handR=[-0.3, 1.2, 0.5], fingR='palm'))), may=[dict(t=0, vi=[5, 3, 6], nhin=[0, 0.6, 0], fov=56)],
     thoai=[vl4(0.3, 'Một trận không xong — thì bày hai. Không được nữa — thì bày hết mọi trận đồ trong sách theo đúng yêu cầu. Thế nào… ít nhiều cũng có tác dụng chứ.')])
HAN_HUT = dict(loai='hut-tui', nv='vl', tay='nguc', tu_vi=[0, 1.0, 0.2], r=2.5, tu=0.6)
shot('s57', dai=4.0, **PT('dem', han=0.8), hu=DA_DAT, nv=dict(vl=VLv(dict(hd='toa-thien', vi=NHA, huong=180, p=dict(handR=[-0.2, 0.55, 0.3], handL=[0.2, 0.55, 0.3], fingR='palm', fingL='palm')), bieucam_co=dict(blink=1))), may=[cam(goc=-30, xa=1.4, fov=32)], hk=DEM)
shot('s58', dai=6.0, **PT('dem', han=1.0), hu=[HAN_HUT], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[cam(bo='nguc', goc=15, xa=0.9, fov=30)], hk=DEM,
     thoai=[dan(0.3, 'Cậu thổ nạp theo lối nhất trường đoản ngũ: hít thật dài — thở ra chỉ bằng một phần năm lúc hít — để hút hàn khí quanh mình nhanh nhất. Nói cho đúng — đây là lần đầu cậu thổ nạp với bên ngoài kể từ khi đoạt cơ; hai năm dưới đất trước đó, toàn là uống linh dịch, tiêu hoá bên trong.')])
shot('s59a', dai=2.6, boicanh='trong-nha', gio='dem', bc={'cuaSang': '#2a3048', 'den': True, 'tuongTruoc': True}, hu=[dict(loai='tho-nap', nv='vl', tu=0), dict(loai='khien-sang', vi=[-0.9, 1.0, -1.2], huong=90, r=0.8, tu=0)], nv=dict(vl=dict(ma='vuong-lam-15t', hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90)])), may=[cam(goc=25, xa=1.4, fov=34)], hk=VA())
shot('s59', dai=3.4, **PT('dem', han=1.0), hu=[dict(HAN_HUT, r=4, tu=0), dict(loai='hat-linh', tam=[0, 1.2, 0], r=1.6, cao=1.4, n=120, mau='lam2')], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), cham=[[0.3, 3.0, 0.5]], may=[cam(goc=30, xa=1.6, fov=34)], hk=DEM)
shot('s60', dai=6.0, **PT('dem', han=1.0), hu=[dict(HAN_HUT, tu=0)], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[cam(goc=-25, xa=0.7, fov=28)], hk=DEM,
     thoai=[dan(0.3, 'Vương Lâm thoáng nghĩ — có ba lời giải: một, hàn khí khác linh khí, hợp với cậu hơn; hai, Trúc Cơ rồi thổ nạp tự nhiên nhanh hơn Ngưng Khí nhiều; ba — hút được một phần linh căn Đằng Lệ, tư chất đã tăng lên không ít. Lời giải nào đúng — cậu không truy cứu, chỉ chìm vào thổ nạp.')])
shot('s61', dai=5.0, **PT('dem', han=1.0), hu=[dict(HAN_HUT, tu=0)], nv=dict(vl=VLv(dict(hd='toa-thien', vi=NHA, huong=180, p=dict(spine=[0.15, 0, 0])), mau=[0.85, 0.9, 1.0], khong_chop=True, bieucam_co=dict(blink=1, sad=0.6))), may=[cam(goc=20, xa=1.0, fov=30)], hk=dict(DEM, rung=[[0.4, 0.15], [2.0, 0.15]]), am=dict(sfx=[['tim', 0.4, 0.3, 4]]),
     thoai=[dan(1.0, 'Cảm giác trái ngược hẳn hút linh khí: một đằng ấm áp dễ chịu — một đằng như bước vào hầm băng.')])
SUONG_GIA = dict(loai='hat-linh', tam=[0, 1.7, 0], r=0.25, cao=0.15, n=40, mau='trang')
shot('s62', dai=5.0, **PT('dem', han=1.0), hu=[dict(HAN_HUT, tu=0), dict(SUONG_GIA)], nv=dict(vl=VLv(dict(hd='toa-thien', vi=NHA, huong=180), mau=[0.75, 0.82, 0.95], khong_chop=True, bieucam_co=dict(blink=1))), cham=[[0, 5, 0.6]], may=[cam(goc=10, xa=0.55, fov=26)], hk=DEM, am=dict(sfx=[['tim', 0.2, 0.3, 4.6]]))
shot('s63', dai=4.0, **PT('sang-suong'), hu=[dict(SUONG_GIA, n=15), dict(loai='khoi', vi=[0, 1.6, -0.3], cao=0.4, n=6, co=0.05, a=0.3)], nv=dict(vl=VLv(dict(hd='toa-thien', vi=NHA, huong=180), mau=[0.85, 0.9, 1.0], bieucam=[[0.6, dict(blink=0, relaxed=0.4)]])), may=[cam(goc=-20, xa=0.8, fov=28)])
shot('s64', dai=5.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[CAU(vi=[0, 0.95, 0.15], mau=[0.3, 0.6, 1.0], r=0.06, tu=0.4), dict(loai='kim-giao', tam=[0, 0.95, 0.15], r=0.2, toc=0.4), dict(loai='gan-xanh', nv='vl', tu=0, mau=[0.9, 0.9, 0.95])],
     nv=dict(vl=dict(ma=VL27, mau=[0.6, 0.75, 1.0], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)])), may=[dict(t=0, vi=[0, 1.1, 1.8], nhin=[0, 0.95, 0], fov=40, den=dict(fov=37.6))], chu=[dict(text='Tập sau: Quái nhân da lam', kieu='giua', tu=3.8, den=5.0)], hk=dict(VA(loc='brightness(1)'), fade_ra=0.5),
     thoai=[dan(0.3, 'Một đêm thổ nạp — ở bụng dưới đã ẩn hiện một khí đoàn nhỏ, lặng lẽ xoay.')], am=dict(nhac='tram', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-41', tieu_de='Tiên Nghịch — Tập 41: Phế tích', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
