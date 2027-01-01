# Sinh shot Tập 20 "Cự Phú" (Chương 39–40) theo kich-ban/tap-20.md. Chạy: python shot/tap-20/_viet.py
# Bối cảnh: 'vuon-thuoc' (cổng x=-5, z=3.8) · 'kiem-linh-cac' (B17: căn nhà PHẢI, cửa x=5.9; vạch 10/5/3 trượng ở x=-3.1/1.4/3.2; VL đi trái → phải dọc x)
#           'trong-nha' (trong Kiếm Linh Các: giá kiếm ánh lam) · 'chinh-vien' (quảng trường trước đại điện (0,·,-6.5); Hằng Nhạc TRÁI (x<0), Huyền Đạo Tông PHẢI; rết tới từ phải-trên)
import json, os, sys, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
def di(tu, den, t0, t1, **k): return dict(hd='di', tu=tu, den=den, t0=t0, t1=t1, **k)
def tt(vi, huong, t0=None, **p):
    d = dict(hd='tu-the', vi=vi, huong=huong, p=p)
    if t0 is not None: d['t0'] = t0
    return d
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def nghi(at, text): return noi('vl', 'vl', at, text, nghi=True)
TD = lambda *nv, mo='hai-nguoi', **k: dict(tu_dong='doi-thoai', nv=list(nv), mo=mo, **k)
VL, TON, BEO, CM, MA, SUTHUC, DH, TONG, AD, TCL, LM, NTL, TNB = ('vuong-lam-20t-ao-do', 'ton-dai-tru', 'beo-kiem-linh-cac', 'chuong-mon', 'ma-truong-lao', 'cam-bao-lao', 'dao-hu', 'tong-su-thuc', 'au-duong', 'tan-co-loi', 'lieu-mi', 'nam-thuy-linh-can', 'trung-nien-huyen-dao')
DA_NGAY = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
VG = lambda gio='chieu': dict(boicanh='vuon-thuoc', gio=gio, dienanh=DA_NGAY)
KL = dict(boicanh='kiem-linh-cac', gio='may-xam')
BEO0 = lambda **k: dict(ma=BEO, hd=[dict(hd='toa-thien', vi=[1.6, -2.0], huong=-60)], **k)
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]  # đeo sau lưng
QT = dict(boicanh='chinh-vien', gio='sang', dienanh=DA_NGAY)
HN = dict(loai='dam-nguoi', tam=[-3.5, 0.5], n=40, r=2.6, dx=1.0, dz=1.3, huong=60)
HDT = dict(loai='dam-nguoi', tam=[3.8, 1.0], n=30, r=2.4, dx=1.0, dz=1.2, huong=-70)
QCH = dict(quan_chung=10, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14]])
QCT = dict(quan_chung=10, quan_chung_mau=[[0.5, 0.2, 0.62], [0.45, 0.18, 0.55]])
VL_QT = [-2.0, -1.6]; TON_QT = [-2.8, -1.9]; CM_QT = [-0.4, -3.6]; MA_QT = [-1.2, -3.4]; ST_QT = [0.6, -3.4]
BAN = lambda **k: dict(cm=dict(ma=CM, hd=[dung(CM_QT, 80, 'sau')]), ma=dict(ma=MA, hd=[dung(MA_QT, 70, 'sau')]), **k)
KHACH = lambda **k: dict(ad=dict(ma=AD, hd=[dung([2.6, -2.8], -100, 'sau')], bieucam_co=dict(happy=0.5)), tcl=dict(ma=TCL, hd=[dung([3.2, -2.0], -100, 'sau')]), **k)
RET_BAY = dict(loai='ret', duong=[[0, 70, 38, -60], [6, 10, 26, -30]], co=1.6, dot=48)
TROI = lambda **k: dict(loai='may-xam', **k)

# ---------- A. mở ----------
shot('s01', dai=3.0, boicanh='hau-son', gio='trua', bc=dict(sap=-5), may=[dict(t=0, vi=[-4.0, 4.0, 14.0], nhin=[7.5, 9, -2], fov=58)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Bốn năm tập huấn — Vương Lâm hai mươi tuổi, tầng ba, nhưng tu khác hẳn mọi người. Tôn Đại Trụ bắt cậu tới Kiếm Linh Các chọn một thanh phi kiếm… để đeo cho oai.')])
shot('s02', dai=2.6, **KL, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 20: Cự Phú', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. Kiếm Linh Các ----------
shot('s02b', dai=4.0, **VG(), nv=dict(ton=dict(ma=TON, hd=[dung([-2.2, 3.7], -80, 'vuot-rau')], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.3)), vl=dict(ma=VL, hd=[dung([-3.6, 4.0], 100)], cam=[['lenh-bai', 'rightHand']])), may=TD('ton', 'vl', mo='can'),
     thoai=[noi('ton', 'ton', 0.2, 'Tấm lệnh bài này ngươi giữ luôn — ra vào vườn thuốc tuỳ ý. Nhưng nhớ: không có lệnh ta, thảo dược trong vườn không được đụng vào một cọng, nghe chưa!'), nghi(None, 'Lão vẫn không ưa ta… chỉ vì thấy ta lên tầng ba, nên mới ít nhiều nhận ta là đồ đệ.')])
shot('s03', dai=4.0, **KL, nv=dict(vl=dict(ma=VL, hd=[di([-9, 0], [-5, 0], 0, 2.2), dung([-5, 0], 90, t0=2.2)], nhin=[[2.2, [5.9, 1.2, 0]]]), beo=BEO0()), may=[dict(t=0, vi=[-1, 2.2, 10], nhin=[1.5, 1.2, 0], fov=44)], am=dict(nen=[['gio', 0.15]]),
     thoai=[nghi(2.4, 'Chốn cũ…')])
shot('s04', dai=3.6, **KL, nv=dict(beo=dict(BEO0(), nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.4)), vl=dict(ma=VL, hd=[dung([-0.2, -0.6], 40)])), may=[cam('beo', goc=-25, xa=1.1, fov=32)], chu=[dict(text='đệ tử coi Kiếm Linh Các', kieu='goc', tu=0.3, den=3.4)],
     thoai=[noi('kd', 'beo', 0.3, 'Sư đệ mới tầng ba — tới đây làm gì? Chỗ này phải tầng bốn mới được tới đấy.')])
shot('s05', dai=2.6, **KL, nv=dict(vl=dict(ma=VL, hd=[dung([-0.2, -0.6], 40), tt([-0.2, -0.6], 40, t0=0.4, handR=[-0.35, 1.3, 0.4], fingR='palm')]), beo=dict(BEO0(), bieucam=[[1.2, dict(surprised=0.4)]])),
     hu=[dict(loai='vat-bay', ten='lenh-bai', duong=[[0.5, -0.1, 1.2, -0.5], [1.1, 1.3, 0.85, -1.7]], cung=0.3, xoay=6, hien=0.5)], may=[dict(t=0, vi=[-1.8, 1.4, 1.6], nhin=[0.8, 1.0, -1.2], fov=44)])
shot('s06', dai=4.0, **KL, nv=dict(beo=dict(ma=BEO, hd=[dict(hd='toa-thien', vi=[1.6, -2.0], huong=-60), tt([1.6, -2.0], -60, t0=2.0, spine=[0.45, 0, 0], handL=[0.15, 0.7, 0.3], handR=[-0.15, 0.7, 0.3])], cam=[['lenh-bai', 'rightHand', dict(den=1.9)]],
     bieucam=[[0.6, dict(happy=0.4, angry=0.3)], [1.6, dict(happy=1, aa=0.8)]])), may=[cam('beo', goc=-20, xa=0.9, fov=30)], am=dict(sfx=[['cuoi-xa', 1.6, 0.5, 2.4]]),
     thoai=[noi('kd', 'beo', 1.8, 'À — hoá ra là truyền thống của mạch Tôn sư thúc! Mạch Tôn sư thúc có cái lệ: mỗi lần giao lưu với phái khác, đều phải đeo phi kiếm cho có bề thế! Ha ha ha!')])
shot('s07', dai=2.6, **KL, nv=dict(vl=dict(ma=VL, hd=[dung([-0.2, -0.6], 40, 'gai-dau')], bieucam_co=dict(happy=0.4, sad=0.5))), may=[cam(goc=25, xa=0.75, fov=30)], thoai=[nghi(0.3, 'Nghĩ tới bộ mặt nghiêm túc của sư phụ lúc nãy…')])
S[-1]['nv']['vl']['hd'] = [dict(hd='gai-dau', vi=[-0.2, -0.6], huong=40)]
shot('s08', dai=4.0, **KL, nv=dict(beo=dict(ma=BEO, hd=[dict(hd='toa-thien', vi=[1.6, -2.0], huong=-60, p=dict(handR=[-0.4, 1.05, 0.4], fingR='chi'))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.7)), vl=dict(ma=VL, hd=[dung([-0.2, -0.6], 40)])), may=TD('beo', 'vl', mo='can'),
     thoai=[noi('kd', 'beo', 0.2, 'Sư đệ vào đi. Ta khuyên — chọn thanh thứ ba bên phải. Thanh đó — ghê gớm lắm! Lần đầu ta tới, còn tưởng gặp phải phi kiếm mạnh nhất giới tu chân Triệu quốc!')])
shot('s09', dai=3.0, **KL, nv=dict(vl=dict(ma=VL, hd=[dung([-0.2, -0.6], 40, 'om-quyen'), di([-0.2, -0.6], [0.4, 0], 0.8, 1.6), di([0.4, 0], [0.9, 0], 1.6, 3.0)]), beo=BEO0()), may=[dict(t=0, vi=[-1, 2.0, 8], nhin=[2.0, 1.0, 0], fov=44)])
shot('s10', dai=3.6, **KL, nv=dict(vl=dict(ma=VL, hd=[dung([0.9, 0], 90)], bieucam=[[0.8, dict(surprised=0.4, angry=0.2)]])), hu=[dict(loai='than-thuc', nv='vl', tu=0.3, r=4), dict(loai='cam-che', vi=[5.9, 1.2, 0], r=4.5, tu=1.0)], may=[cam(goc=-30, xa=0.8, fov=30)], thoai=[nghi(1.6, 'Cấm chế…')])
shot('s11', dai=2.6, **KL, nv=dict(beo=dict(ma=BEO, hd=[dict(hd='toa-thien', vi=[1.6, -2.0], huong=-60), tt([1.6, -2.0], -30, t0=0.6, handR=[-0.1, 1.45, 0.2], fingR='palm', handL=[0.3, 1.1, 0.5], fingL='palm')], bieucam=[[0.6, dict(surprised=1, aa=0.6)]])), may=[cam('beo', goc=-25, xa=1.0, fov=32)],
     thoai=[noi('kd', 'beo', 1.2, 'Sư đệ, chờ đã…', to=0.9)])
shot('s12', dai=3.4, **KL, nv=dict(vl=dict(ma=VL, hd=[dung([0.9, 0], 90)], khong_chop=True, bieucam=[[1.2, dict(angry=0.6)]])), may=[cam(goc=-15, xa=0.7, fov=28)], hk=dict(loc='contrast(1.1)'), thoai=[nghi(0.3, 'Năm xưa — chính chỗ này, ta bị hất văng hơn mười trượng.')])
shot('s13', dai=6.0, **KL, nv=dict(vl=dict(ma=VL, hd=[di([0.9, 0], [5.7, 0], 0.3, 5.4, chuky=0.9), dung([5.7, 0], 90, t0=5.4)], bieucam_co=dict(angry=0.4))), hu=[dict(loai='song-cam-che', nv='vl', tam=[5.9, 0, 0], tu=0.3, den=5.4), dict(loai='cam-che', vi=[5.9, 1.2, 0], r=4.5, tu=0.3)],
     cham=[[1.0, 5.0, 0.6]], may=[dict(t=0, vi=[3.0, 1.3, 7.5], nhin=[3.2, 1.2, 0], fov=46)], chu=[dict(text=x, kieu='goc', tu=0.5 + i * 1.0, den=1.4 + i * 1.0) for i, x in enumerate(['5 trượng', '4', '3', '2', '1'])],
     am=dict(sfx=[['no', 0.6 + i * 1.0, 0.15 + i * 0.1] for i in range(5)], nen=[['gio-manh', 0.2]]))
S[-1]['am']['nen'] = [['gio', 0.3]]
shot('s14', dai=3.0, **KL, nv=dict(beo=dict(ma=BEO, hd=[tt([1.6, -2.0], -30, handR=[-0.1, 1.45, 0.2], fingR='palm', handL=[0.3, 1.1, 0.5], fingL='palm')], khong_chop=True, bieucam_co=dict(surprised=1, aa=1))), may=[cam('beo', goc=-15, xa=0.75, fov=28)])
shot('s15', dai=3.6, **KL, nv=dict(beo=dict(ma=BEO, hd=[dict(hd='toa-thien', vi=[1.6, -2.0], huong=-60), dung([1.6, -2.0], 60, t0=0.6)], nhin=[[0.6, [5.9, 1.2, 0]]], bieucam_co=dict(surprised=0.9, sad=0.4))), may=[cam('beo', goc=30, xa=1.1, fov=32)],
     thoai=[noi('kd', 'beo', 0.8, 'Trận pháp này… cách tuyệt mọi thần thức! Ta từng thấy mấy vị sư bá cũng không cưỡng vào được… nội môn thì càng khỏi nói.', nghi=True)])
shot('s16', dai=4.4, **KL, nv=dict(beo=dict(ma=BEO, hd=[di([1.6, -2.0], [1.4, -0.4], 0, 0.8), dict(hd='bi-day', t0=0.9, vi=[1.4, -0.4], huong=90, den=[-6.5, -0.6], bay=1.3, cao=2.2)], bieucam=[[0.9, dict(surprised=1, aa=1)]])),
     hu=[dict(loai='song-khi', vi=[5.9, 0, 0], huong=[-1, 0, 0], tu=0.9), dict(loai='bui-no', vi=[-6.5, 0, -0.6], tu=2.2, co=0.7)], cham=[[0.6, 2.0, 0.5]], may=[dict(t=0, vi=[-1, 1.6, 8], nhin=[-1, 1.5, 0], fov=48)], hk=dict(va=[[0.9, 0.4], [2.2, 0.3]]),
     am=dict(sfx=[['no', 0.9, 0.7], ['cop', 2.2, 0.5]]))
shot('s17', dai=2.6, **KL, nv=dict(beo=dict(ma=BEO, hd=[dict(hd='ngoi-bet', vi=[-6.5, -0.6], huong=90, p=dict(handR=[-0.3, 0.3, -0.2]))], bieucam_co=dict(surprised=0.9, sad=0.6))), may=[cam('beo', goc=20, xa=1.0, fov=32)], thoai=[noi('kd', 'beo', 0.6, 'Hắn… hắn là ai vậy?!', to=1.1)])
KIEM_TRONG = [dict(loai='vat', ten='kiem-bac', vi=[-2.35, 0.9 + (i % 2) * 0.1, -1.6 + i * 0.32], rot=[0, 0, 0.0], co=4.5) for i in range(10)] + [dict(loai='vat', ten='kiem-bac', vi=[-1.6 + i * 0.35, 0.95, -2.35], rot=[0, 1.5708, 0], co=4.5) for i in range(9)] + \
             [dict(loai='loe-diem', vi=[-2.2, 1.3, -1.6 + i * 0.8], tu=0, mau='lam', co=0.5) for i in range(4)]
TRONG = dict(boicanh='trong-nha', gio='may-xam', bc={'cuaSang': '#5a6070', 'den': False, 'tuongTruoc': True})
shot('s18', dai=4.0, **TRONG, hu=KIEM_TRONG + [dict(loai='than-thuc', nv='vl', tu=0.6, r=3)], nv=dict(vl=dict(ma=VL, hd=[dung([0.4, 0.6], -120)])), may=[dict(t=0, vi=[1.8, 1.6, 2.0], nhin=[-0.8, 1.1, -0.8], fov=50)],
     thoai=[nghi(1.6, 'Căn nhà này lạ… thần thức bị giới hạn trong ba trượng.')], am=dict(sfx=[['chuong-cao', 0.2, 0.1, 3.0]]))
shot('s19', dai=3.4, **TRONG, hu=KIEM_TRONG, nv=dict(vl=dict(ma=VL, hd=[dung([0.4, 0.6], -120)], nhin=[[0, [-2.3, 1.2, -1.6]], [0.8, [-2.3, 1.2, -0.6]], [1.6, [-2.3, 1.2, 0.4]], [2.4, [-2.3, 1.1, 1.3]]])), may=[cam(goc=-40, xa=1.1, fov=34)])
CP = [dict(loai='vat', ten='cu-phu', vi=[-2.25, 0.95, 1.3], rot=[0, 1.5708, 0]), dict(loai='loe-diem', vi=[-2.2, 1.6, 1.3], tu=0.6, mau='vang', co=0.6)]
shot('s20', dai=5.0, **TRONG, hu=KIEM_TRONG + CP, may=[dict(t=0, vi=[-1.4, 0.9, 1.3], nhin=[-2.25, 0.95, 1.3], fov=40, den=dict(nhin=[-2.25, 1.55, 1.3]))], cham=[[0.4, 2.4, 0.7]], am=dict(sfx=[['chuong-cao', 2.2, 0.4, 1.5]], nhac='em', nhac_to=0.35),
     thoai=[dan(2.4, 'Phi kiếm mạnh nhất Triệu quốc — quả không sai. Nó vốn chẳng phải phi kiếm, nguyên một tấm ván cửa.')])
shot('s21', dai=4.0, **TRONG, hu=KIEM_TRONG + CP, nv=dict(vl=dict(ma=VL, hd=[tt([-1.6, 1.3], -90, handR=[-0.1, 1.2, 0.5], fingR='chi')])), may=[dict(t=0, vi=[-1.5, 1.35, 0.7], nhin=[-2.2, 1.3, 1.3], fov=36)],
     thoai=[dan(0.3, 'Nó vàng vì được mạ vàng thật. Dưới lớp vàng chỉ là sắt thô bình thường.')], am=dict(sfx=[['tach', 0.6, 0.2]]))
shot('s22', dai=3.0, **TRONG, hu=KIEM_TRONG + CP, nv=dict(vl=dict(ma=VL, hd=[tt([-1.4, 1.2], -90, handR=[-0.05, 1.4, 0.2], fingR='cam')], bieucam=[[1.0, dict(happy=0.6)]])), may=[cam(goc=-30, xa=0.75, fov=30)],
     thoai=[nghi(0.5, 'Nói thì nói… ta lại thích nó. Không vì gì khác — sau này thiếu tiền, đem bán cũng được khối tiền.')])
shot('s23', dai=5.0, **TRONG, hu=KIEM_TRONG + CP, nv=dict(vl=dict(ma=VL, hd=[tt([-1.4, 1.2], -90, handR=[-0.05, 1.0, 0.35], fingR='cam')], cam=[['the-go', 'rightHand']], nhin=[[0, 'nv:vl:tayP']])), may=[cam(bo='tayP', goc=30, xa=0.55, cao=0.1, fov=32)],
     thoai=[dan(0.3, 'Kiếm này tên Cự Phú, do một vị sư tổ năm trăm năm trước bỏ nhiều tiền đúc nên — nghe đồn uy lực quỷ thần khó lường. Thực ra kiếm đã gãy mấy lần, lần nào cũng nối lại bằng vàng.', to=0.9)])
shot('s24', dai=3.6, **TRONG, hu=KIEM_TRONG + [dict(loai='loe-diem', vi=[-1.5, 1.3, 1.2], tu=2.8, mau='xam', co=0.3)], nv=dict(vl=dict(ma=VL, hd=[tt([-1.4, 1.2], -90, handR=[-0.2, 1.4, 0.4], fingR='fist')], cam=[['cu-phu', 'rightHand', dict(rot=[0, 0, 0], den=2.8)]], bieucam_co=dict(happy=0.9, aa=0.3))),
     may=[cam(goc=-35, xa=1.4, fov=34)], thoai=[noi('vl', 'vl', 0.3, 'Chọn ngươi đấy! Nhưng Vương mỗ là kẻ nghèo — ngươi mà gãy, đừng mong ta nối lại cho!')])
shot('s25', dai=3.6, **KL, nv=dict(beo=dict(ma=BEO, hd=[dung([4.6, -1.6], 60, 'om-quyen', p=dict(spine=[0.4, 0, 0]))], bieucam_co=dict(sad=0.7, surprised=0.4)), vl=dict(ma=VL, hd=[di([5.6, 0], [3.0, 0.4], 0.4, 2.6)])), may=[dict(t=0, vi=[1.6, 1.5, 2.8], nhin=[4.6, 1.1, -0.8], fov=44)],
     thoai=[noi('kd', 'beo', 0.3, 'Sư… sư huynh đi thong thả…', to=0.6), nghi(None, 'Lúc nãy thì cười, giờ lại thế này?')])
# ---------- C. Tôn thấy Cự Phú ----------
shot('s26', dai=3.6, **VG(), nv=dict(vl=dict(ma=VL, hd=[tt([-3.6, 4.0], 100, handR=[-0.2, 1.3, 0.5], fingR='fist')], cam=[['cu-phu', 'rightHand']]), ton=dict(ma=TON, hd=[dung([-2.2, 3.7], -80, 'sau')], nhin=[[0, 'nv:vl:tayP']], bieucam=[[0.6, dict(surprised=1, aa=1)]])),
     hu=[dict(loai='loe-diem', vi=[-3.3, 1.9, 4.0], tu=0.3, mau='vang', co=0.8)], may=[cam('ton', goc=30, xa=1.2, fov=32)], am=dict(sfx=[['chuong-cao', 0.3, 0.3, 1.2]]))
shot('s27', dai=4.6, **VG(), nv=dict(ton=dict(ma=TON, hd=[dung([-2.2, 3.7], -80, 'vuot-rau'), tt([-3.0, 3.8], -80, t0=2.2, handR=[-0.1, 1.45, 0.2], fingR='palm')], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.7)), vl=dict(ma=VL, hd=[dung([-3.6, 4.0], 100)], cam=CU_PHU, bieucam_co=dict(sad=0.4, happy=0.3))), may=TD('ton', 'vl', mo='can'),
     thoai=[noi('ton', 'ton', 0.3, 'Năm xưa ta thấy thanh Cự Phú này — thật chẳng đủ gan vác nó ra ngoài. Thằng nhóc ngươi có gan! Tốt! Ba ngày nữa — ngươi vác nó ra cho Huyền Đạo Tông và đám sư bá ngươi xem!')])
# ---------- D. Huyền Đạo Tông tới ----------
HANG_HN = dict(vl=dict(ma=VL, hd=[dung(VL_QT, 60)], cam=CU_PHU), ton=dict(ma=TON, hd=[dung(TON_QT, 60, 'sau')]))
shot('s28', dai=4.0, **QT, hu=[HN] + [dict(loai='song-khi', vi=[0, 0, -6], huong=[0, 0, 1], tu=0.3 + i * 0.4) for i in range(9)], **QCH, nv=dict(**BAN(), **HANG_HN), may=[dict(t=0, vi=[-6.5, 2.0, 5.5], nhin=[-1.0, 1.2, -2.0], fov=50)],
     chu=[dict(text='Ba ngày sau', kieu='goc', tu=0.2, den=3.8)], am=dict(sfx=[['chuong', 0.3 + i * 0.4, 0.5, 1.2] for i in range(9)]))
shot('s29', dai=3.0, **QT, hu=[dict(loai='ret', duong=[[0, 160, 60, -200], [3, 130, 52, -170]], co=1.6, dot=48)], may=[dict(t=0, vi=[-4, 1.6, 6], nhin=[60, 30, -80], fov=40)], am=dict(sfx=[['go-duc', 0.5, 0.2, 2.5]]))
shot('s30', dai=6.0, **QT, hu=[dict(loai='ret', duong=[[0, 90, 45, -110], [6, 20, 28, -40]], co=1.6, dot=48)], cham=[[1.0, 5.0, 0.6]], may=[dict(t=0, vi=[-3, 1.4, 6], nhin=[40, 30, -60], fov=52, den=dict(nhin=[15, 26, -35], fov=60))], hk=dict(loe=[[1.2, 0.2], [3.0, 0.2], [4.4, 0.2]]),
     am=dict(sfx=[['no', 1.2, 0.5], ['go-duc', 0.5, 0.4, 5.0], ['no', 3.0, 0.5], ['no', 4.4, 0.5]], nhac='cang', nhac_to=0.4))
shot('s31', dai=3.0, **QT, hu=[HN], **QCH, nv=dict(n1=dict(ma='nu-de-tu', hd=[tt([-2.4, -0.2], 60, spine=[-0.15, 0, 0], handR=[-0.3, 1.3, 0.2], fingR='palm')], bieucam_co=dict(surprised=0.9, sad=0.5)), d1=dict(ma='de-tu-hnp', hd=[di([-1.8, 0.2], [-2.2, 0.5], 0.2, 1.0, lui=True)], bieucam_co=dict(surprised=0.8))),
     may=[dict(t=0, vi=[-0.6, 1.5, 2.4], nhin=[-2.6, 1.3, 0.0], fov=44)])
shot('s32', dai=3.6, **QT, nv=dict(ma=dict(ma=MA, hd=[tt(MA_QT, 60, handR=[-0.3, 1.5, 0.3], fingR='chi')], bieucam_co=dict(angry=0.9, aa=0.5))), may=[cam('ma', goc=-25, xa=1.1, fov=32)],
     thoai=[noi('bc', 'ma', 0.2, 'Làm gì mà nhớn nhác! Con rết nghìn chân này trông thì doạ người — mỗi đứa các ngươi lên đâm một kiếm, nó chết chắc!', to=1.2)])
shot('s33', dai=3.4, **QT, nv=dict(st=dict(ma=SUTHUC, hd=[dung(ST_QT, 60, 'sau')], nhin=[[0, [30, 25, -40]]], bieucam_co=dict(angry=0.6))), may=[cam('st', goc=25, xa=1.1, fov=32)],
     thoai=[noi('gia', 'st', 0.2, 'Hừ — Huyền Đạo Tông lần nào cũng ra oai, bắt nạt Hằng Nhạc ta không có hộ sơn linh thú! Mẹ nó — có dịp phải giết con linh thú này, xem chúng còn khoe được nữa không!', to=0.8)])
shot('s34', dai=2.6, **QT, nv=dict(cm=dict(ma=CM, hd=[dung(CM_QT, 60, 'sau')], nhin=[[0, [25, 25, -35]]], khong_chop=True, bieucam_co=dict(angry=0.5))), hu=[dict(loai='loe-dau', nv='cm', tu=1.4, mau='tim')], may=[cam('cm', goc=-15, xa=0.75, fov=28)], am=dict(sfx=[['tach', 1.4, 0.2]]))
shot('s35', dai=3.0, **QT, nv=dict(cm=dict(ma=CM, hd=[dung(CM_QT, 60, 'sau'), tt(CM_QT, 60, t0=0.3, handR=[-0.4, 1.6, 0.3], fingR='sword')])), hu=[dict(loai='kiem-quang', a=[-0.4, 1.8, -3.6], b=[0, 30, -20], tu=0.4, den=1.2, mau='tim'), dict(loai='song-khi', vi=[0, 28, -20], huong=[0, 0, 1], tu=1.2, co=3)],
     cham=[[0.4, 1.2, 0.5]], may=[dict(t=0, vi=[-3.0, 1.0, 1.5], nhin=[-0.2, 6, -8], fov=56)], hk=dict(rung=[[1.2, 0.3]]), am=dict(sfx=[['vut-nhanh', 0.4, 0.5, 0.8], ['keng', 1.2, 0.7]]))
shot('s36', dai=6.0, **QT, hu=[dict(loai='rong-tim', tam=[0, 30, -25], r=28, tu=0, den=6, gam=3.6), dict(loai='ret', duong=[[0, 22, 28, -42], [6, 20, 28, -40]], co=1.6, dot=48)], cham=[[0.8, 5.0, 0.55]],
     may=[dict(t=0, vi=[-6, 1.4, 8], nhin=[0, 24, -25], fov=62)], am=dict(sfx=[['gio-manh', 0.3, 0.5, 4.0], ['no', 3.6, 0.8]], nhac='huyen', nhac_to=0.5))
shot('s37', dai=2.6, **QT, hu=[dict(loai='ret', duong=[[0, 21, 28, -41], [2.6, 20.5, 28, -40.5]], co=1.6, dot=48), dict(loai='rong-tim', tam=[0, 30, -25], r=28, tu=-6)], may=[dict(t=0, vi=[8, 6, 0], nhin=[20, 27, -40], fov=44)])
shot('s38', dai=5.0, **QT, hu=[dict(loai='ret', duong=[[0, 20.5, 28, -40.5], [5, 20, 28, -40]], co=1.6, dot=48), dict(loai='rong-tim', tam=[0, 30, -25], r=28, tu=-6)], may=[dict(t=0, vi=[-2, 1.6, 4], nhin=[18, 26, -38], fov=46)],
     thoai=[noi('gia', None, 0.3, 'Thanh Tử Nhạc tiên kiếm của Hoàng Long đạo hữu — đồn rằng trong có long hồn, giờ xem quả không sai! Đạo hữu — hạn hai mươi năm lại tới. Lần này Huyền Đạo Tông ta mà thắng — lời hứa xưa, đạo hữu đừng quên!')], am=dict(sfx=[['cuoi-xa', 0.2, 0.4, 2.0]]))
shot('s39', dai=4.6, **QT, nv=dict(cm=dict(ma=CM, hd=[dung(CM_QT, 60, 'sau')], nhin=[[0, [20, 26, -38]]], bieucam_co=dict(relaxed=0.4))), may=[cam('cm', goc=-25, xa=1.2, fov=32)], chu=[dict(text='Hoàng Long chân nhân', kieu='goc', tu=0.3, den=4.4)],
     thoai=[noi('gia', 'cm', 0.3, 'Âu Dương đạo hữu — lần này Huyền Đạo Tông nếu thắng, lời hứa xưa tự nhiên làm theo. Nhưng nếu thua — công pháp điều khiển linh thú của quý tông, đừng có tiếc!')])
shot('s40', dai=3.6, **QT, hu=[dict(loai='rong-tim', tam=[0, 30, -25], r=28, tu=-6, thu=0.2, ve=[-0.2, 2.0, -3.4], den=1.6), dict(loai='ret', duong=[[0, 20, 28, -40], [1.8, 10, 18, -20], [3.6, 6, 0.6, -1]], co=1.6, dot=48)], may=[dict(t=0, vi=[-6, 2, 8], nhin=[6, 12, -15], fov=58)])
shot('s41', dai=3.4, **QT, hu=[HN, dict(loai='ret', duong=[[0, 8, 4, -6], [1.2, 6, 0.6, -1], [3.4, 6, 0.6, -1]], co=1.6, dot=48, nam=1.2), dict(loai='bui-no', vi=[6, 0, -1], tu=1.2, co=2.5)], **QCH, nv=dict(**BAN(), **HANG_HN), may=[dict(t=0, vi=[-7, 3.0, 7], nhin=[2, 1.0, -2], fov=54)],
     hk=dict(rung=[[1.2, 0.3]], va=[[1.2, 0.4]]), thoai=[dan(1.8, 'Các sư thúc ai nấy nhíu mày, trừng mắt nhìn đệ tử — mất mặt.')], am=dict(sfx=[['no', 1.2, 0.7]]))
# ---------- E. khách ----------
RET_NAM = dict(loai='ret', duong=[[0, 8, 0.6, -1], [1, 6, 0.6, -1]], co=1.6, dot=48, nam=0)
KHACH_T = dict(lm=dict(ma=LM, hd=[dung([3.0, 0.2], -100)]), ntl=dict(ma=NTL, hd=[dung([3.4, -0.6], -100)]), tnb=dict(ma=TNB, hd=[dung([5.2, 1.6], -100)]))
shot('s42', dai=5.0, **QT, hu=[RET_NAM, HDT], **QCT, nv=dict(**KHACH(), lm=dict(ma=LM, hd=[dict(hd='nhay-xuong', vi=[3.0, 0.2], huong=-100, tu_cao=2.0)]), ntl=dict(ma=NTL, hd=[dict(hd='nhay-xuong', vi=[3.4, -0.6], huong=-100, tu_cao=2.0)])),
     may=[dict(t=0, vi=[-2.0, 1.6, 4.5], nhin=[3.6, 1.6, -0.5], fov=48)], thoai=[dan(0.6, 'Đệ tử Huyền Đạo Tông — toàn bộ mặc áo tím. Như cố ý chọc tức Hằng Nhạc vốn hiếm đệ tử áo tím.')])
shot('s43', dai=4.6, **QT, hu=[RET_NAM], nv=dict(ntl=dict(ma=NTL, hd=[di([4.0, -0.6], [3.2, -0.6], 0, 3.0)], bieucam_co=dict(relaxed=0.4))), cham=[[1.0, 3.0, 0.5]], may=[cam('ntl', goc=-25, xa=1.5, fov=34)], hk=dict(loc='saturate(1.1)'))
S[-1]['gio_manh'] = 1.6
shot('s44', dai=5.0, **QT, hu=[RET_NAM, dict(loai='hao-quang', nv='lm', tu=0, den=5, mau='tim', manh=0.4)], nv=dict(lm=dict(ma=LM, hd=[dung([3.0, 0.2], -100)], nhin=[[0, [-3, 1.5, 0.5]], [2.0, [-2, 1.5, -1]]], bieucam_co=dict(happy=0.4))), cham=[[0.6, 3.6, 0.5]],
     may=[cam('lm', goc=-20, xa=1.0, fov=30)], am=dict(sfx=[['chuong-cao', 0.6, 0.2, 2.5]]))
shot('s45', dai=2.6, **QT, nv=dict(vl=dict(ma=VL, hd=[dung(VL_QT, 70)], cam=CU_PHU, nhin=[[0, 'nv:lm']], bieucam=[[0, dict(relaxed=0.6, surprised=0.2)], [1.2, dict(blink=1)], [1.6, dict(angry=0.3)]]), lm=dict(ma=LM, hd=[dung([3.0, 0.2], -100)])), may=[cam(goc=-15, xa=0.75, fov=28)],
     thoai=[nghi(1.6, '…Có gì đó không ổn.')])
shot('s46', dai=3.6, **QT, hu=[HN], **QCH, nv=dict(d1=dict(ma='de-tu-hnp', hd=[di([-2.6, 0.2], [-2.2, 0.2], 1.0, 1.8)], nhin=[[0, [3, 1.5, 0]]], bieucam_co=dict(relaxed=0.8, aa=0.4)), d2=dict(ma='nu-de-tu', hd=[dung([-3.0, 0.8], 80)], nhin=[[0, [3, 1.5, 0]]], bieucam_co=dict(relaxed=0.8, aa=0.3))),
     may=[dict(t=0, vi=[-0.6, 1.5, 2.4], nhin=[-2.8, 1.4, 0.4], fov=44)])
shot('s47', dai=3.4, **QT, nv=dict(dh=dict(ma=DH, hd=[tt([-1.8, -2.6], 60, handR=[-0.5, 1.2, 0.3], fingR='palm')], bieucam_co=dict(angry=0.9))), hu=[dict(loai='song-khi', vi=[-1.8, 0, -2.6], huong=[1, 0, 1], tu=0.5, co=0.6)], may=[cam('dh', goc=-20, xa=1.1, fov=32)], hk=dict(rung=[[0.5, 0.15]]),
     chu=[dict(text='Đạo Hư chân nhân — sư phụ Vương Trác', kieu='goc', tu=0.3, den=3.2)], thoai=[noi('gia', 'dh', 0.5, 'Huyền Đạo Tông từ bao giờ lại luyện thứ mị thuật hạ cửu lưu này — hạ tiện quá!', to=1.2)])
shot('s48', dai=5.6, **QT, nv=dict(tcl=dict(ma=TCL, hd=[dung([3.2, -2.0], -110, 'vuot-rau')], nhin=[[0, 'nv:dh']], bieucam_co=dict(happy=0.7)), dh=dict(ma=DH, hd=[dung([-1.8, -2.6], 70, 'sau')])), may=TD('tcl', 'dh', mo='can'), chu=[dict(text='Tần Cổ Lôi — Huyền Đạo Tông', kieu='goc', tu=0.3, den=3.0)],
     thoai=[noi('bc', 'tcl', 0.3, 'Vị này là Đạo Hư chân nhân phải không? Lão phu Tần Cổ Lôi. Đạo hữu nhìn cho kỹ — hai đệ tử của ta không luyện mị thuật gì cả, mà là trời sinh đơn thuỷ linh căn. Ta xem đệ tử quý phái, chẳng ai có linh căn như thế!')])
shot('s49', dai=3.0, **QT, nv=dict(dh=dict(ma=DH, hd=[dung([-1.8, -2.6], 70, 'sau')], bieucam_co=dict(angry=1, aa=0.2)), ma=dict(ma=MA, hd=[dung(MA_QT, 70, 'sau')], bieucam_co=dict(angry=0.6))), may=[dict(t=0, vi=[0.2, 1.6, -0.6], nhin=[-1.5, 1.5, -3.0], fov=42)])
shot('s50', dai=4.0, **QT, nv=dict(cm=dict(ma=CM, hd=[dung(CM_QT, 60, 'sau')]), ad=dict(ma=AD, hd=[dung([2.6, -2.8], -100, 'om-quyen')], bieucam_co=dict(happy=0.8))), may=TD('cm', 'ad'),
     thoai=[noi('gia', 'cm', 0.2, 'Chư vị đạo hữu Huyền Đạo Tông — cứ nghỉ ngơi ở tệ phái. Ba ngày sau chính thức giao lưu, được chăng?'), noi('bc', 'ad', None, 'Rất tốt! Hai phái giao hảo bao năm — giao lưu tuy có đặt cược, nhưng đừng vì thế mà mất hoà khí!')])
shot('s51', dai=4.0, **QT, nv=dict(tong=dict(ma=TONG, hd=[di([-1.0, -3.2], [1.4, -3.0], 0, 2.2), dung([1.4, -3.0], 80, t0=2.2)], cam=[['ho-lo', 'hips', dict(pos=[0.18, 0, 0.08])]], bieucam_co=dict(relaxed=0.6, happy=0.3)), ad=dict(ma=AD, hd=[dung([2.6, -2.8], -100, 'sau')])),
     may=[dict(t=0, vi=[0.6, 1.5, 0.6], nhin=[1.0, 1.3, -3.0], fov=44)], chu=[dict(text='Tống sư thúc', kieu='goc', tu=0.6, den=3.8)], thoai=[noi('gia', 'tong', 2.2, 'Âu Dương đạo hữu — hai mươi năm không gặp, còn nhớ bạn cũ chứ?')])
shot('s52', dai=4.6, **QT, nv=dict(ad=dict(ma=AD, hd=[tt([2.3, -2.9], -100, handR=[-0.3, 1.45, 0.45], fingR='palm')], bieucam_co=dict(happy=1, aa=0.4)), tong=dict(ma=TONG, hd=[dung([1.4, -3.0], 80)], bieucam_co=dict(happy=0.5))), may=TD('ad', 'tong'),
     thoai=[noi('bc', 'ad', 0.2, 'Thấy lão già nhà ngươi từ nãy! Tống đạo hữu — lần này nói gì cũng phải uống lại rượu ngon ngươi ủ! Lần trước ta uống chưa đã — ngươi keo quá, mang ra có một vò!'), noi('gia', 'tong', None, 'Không phải ta keo — rượu đó hai mươi năm mới ủ được một vò!')])
shot('s53', dai=5.6, **QT, hu=[HN, HDT], **QCH, nv=dict(**BAN(), **KHACH()), may=[dict(t=0, vi=[0, 2.4, 6.5], nhin=[0, 1.2, -2.5], fov=50)], hk=dict(loc='sepia(0.45) saturate(1.2)', vignette=0.35),
     chu=[dict(text='Vô Phong Cốc · Phiêu Miểu Tông · Thiên Đạo Môn · Hợp Hoan Tông · thọ yến Vô Vi chân nhân', kieu='nho', y=0.2, tu=0.4, den=5.4)],
     thoai=[dan(0.2, 'Các lão nhân trò chuyện như quên chuyện vừa rồi — kể đủ chuyện lạ giới tu chân Triệu quốc. Nghe một hồi, Vương Lâm dần có hình dung mơ hồ về thế giới tu chân bên ngoài.')])
# ---------- F. kết ----------
shot('s54', dai=3.4, **QT, nv=dict(vl=dict(ma=VL, hd=[dung(VL_QT, 70), dung(VL_QT, 100, t0=1.6, tu_huong=70, xoay=0.5)], cam=CU_PHU, nhin=[[1.6, 'nv:lm']])), may=[cam(goc=-25, xa=0.85, fov=30)])
shot('s55', dai=3.6, **QT, hu=[dict(loai='hao-quang', nv='lm', tu=0, den=3.6, mau='tim', manh=0.35)], nv=dict(lm=dict(ma=LM, hd=[dung([3.0, 0.2], -100)], nhin=[[0, 'nv:vl']], bieucam=[[0.8, dict(happy=0.7)]]), vl=dict(ma=VL, hd=[dung(VL_QT, 100)], cam=CU_PHU)), may=[dict(t=0, kieu='can', nv='lm', doi='vl')])
shot('s56', dai=3.0, **QT, nv=dict(vl=dict(ma=VL, hd=[dung(VL_QT, 100, p=dict(head=[0.15, 0, 0])), dung(VL_QT, 80, t0=1.2)], cam=CU_PHU, khong_chop=True, bieucam=[[1.2, dict(relaxed=0.2, angry=0.3)]])), may=[cam(goc=-20, xa=0.75, fov=28)],
     thoai=[nghi(1.0, 'Ta đâu có sức hút lớn tới mức khiến người ta chú ý giữa bao nhiêu đệ tử thế này.')])
shot('s57', dai=5.0, **QT, hu=[dict(loai='hao-quang', nv='lm', tu=0, den=5, mau='tim', manh=0.25)], nv=dict(lm=dict(ma=LM, hd=[dung([3.0, 0.2], -100)], nhin=[[0, [0, 1.5, 0.5]], [2.2, 'nv:vl']], bieucam_co=dict(surprised=0.4, angry=0.2))), may=[cam('lm', goc=25, xa=0.8, fov=28)],
     chu=[dict(text='Liễu Mi — Huyền Đạo Tông, đơn thuỷ linh căn', kieu='goc', tu=0.3, den=3.6)], thoai=[noi('nkd', 'lm', 0.4, 'Mị thuật trời sinh của ta — đồng môn hiếm người chống nổi. Vậy mà gã trông tầm thường kia lại là người đầu tiên tỉnh lại… Nhìn thế nào — cũng chỉ là Ngưng Khí tầng ba.', nghi=True)])
shot('s58', dai=4.0, **QT, hu=[HDT, dict(loai='than-thuc', nv='vl', tu=0.3)], **QCT, nv=dict(**KHACH_T, vl=dict(ma=VL, hd=[dung(VL_QT, 80)], cam=CU_PHU)), may=[dict(t=0, vi=[-1.0, 1.7, 0.6], nhin=[3.8, 1.3, 0.2], fov=44)],
     chu=[dict(text='???', kieu='nho', y=0.3, tu=1.2, den=3.8)], thoai=[nghi(0.6, 'Đệ tử Huyền Đạo Tông — phần lớn không nhìn ra tu vi, như có lớp sương vô hình che phủ… Cao minh hơn ẩn nặc thuật của ta nhiều.')])
shot('s59', dai=4.6, **QT, hu=[HDT], **QCT, nv=dict(**KHACH_T), may=[dict(t=0, vi=[1.0, 1.6, 3.4], nhin=[5.2, 1.4, 1.6], fov=42)],
     thoai=[dan(0.3, 'Các đệ tử Huyền Đạo Tông thỉnh thoảng liếc về cùng một hướng — ánh mắt kính sợ. Cuối đoàn: một người trung niên áo xám, lặng lẽ, mặt bình thường dễ quên.')])
shot('s60', dai=5.0, **QT, nv=dict(tnb=dict(ma=TNB, hd=[dung([5.2, 1.6], -100)], nhin=[[0, [5, 1, 5]], [1.8, 'nv:vl']], khong_chop=True), vl=dict(ma=VL, hd=[dung(VL_QT, 80)], cam=CU_PHU)), may=[cam('tnb', goc=-15, xa=0.9, fov=28, den=dict(fov=25.8))],
     chu=[dict(text='Tập sau: Ngô công', kieu='giua', tu=3.6, den=5.0)], hk=dict(fade_ra=0.5), am=dict(sfx=[['trong', 3.4, 0.6]], nhac='cang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-20', tieu_de='Tiên Nghịch — Tập 20: Cự Phú', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
