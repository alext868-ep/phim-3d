# Sinh shot Tập 17 "Khẩu quyết" (Chương 33–34) theo kich-ban/tap-17.md. Chạy: python shot/tap-17/_viet.py
# Bối cảnh: 'bai-hoi' (tiếp Tập 16: vòng bóng đen giữa, VL mép TRÁI; Trương Cuồng tới từ đường núi bên PHẢI) · 'rung' đêm tuyết (chạy phải → trái) · 'trong-nha' (phòng bỏ hoang / gian kho)
#           'chinh-vien' (quảng trường tỉ thí + Song Nguyệt Hoàn) · 'vuon-thuoc' (cổng vườn Tôn x=-5, z=3.8) · 'hnp-khu' (lối đi, sân Tạp Vụ Xứ) · 'dai-dien' (kết)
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
VL, VH, TC, TON = 'vuong-lam-15t-ao-do', 'vuong-hao-ao-da', 'truong-cuong', 'ton-dai-tru'
BH = lambda: dict(boicanh='bai-hoi', gio='dem')
TUYET = lambda **k: dict(loai='tuyet', **k)
VONG = [[round(4.2 * math.cos(a), 2), round(-4.2 * math.sin(a) + 0.8, 2)] for a in [0.25 + i * 0.12 for i in range(22)]]
BONG = lambda **k: dict(loai='dam-bong', vi=VONG, **k)
MA_TROI = dict(loai='ma-troi', vi=[[-3, 2.4, -2], [2.5, 2.8, -3], [0.5, 3.2, -5], [-5, 2.2, 1], [4.5, 2.5, 0.5]])
VL_BD = [-4.0, 1.8]; VH_BD = [-4.7, 1.3]; GIUA = [0.0, 0.6]
SD = lambda nv, tu=-5, **k: dict(loai='suong-den', nv=nv, tu=tu, an=tu + 0.9, **k)
BDV = lambda vi=VL_BD, h=60: dict(ma=VL, hd=[dung(vi, h)])
BDH = lambda: dict(ma=VH, hd=[dung(VH_BD, 60)])
KIEU = dict(loai='dam-bong', vi=[[0.5, 0.5, 1.75]])
TC_VI = [3.2, 1.2]
KHO = lambda gio='dem', **bc: dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': '#1a2030', 'den': True, 'tuongTruoc': True, **bc})
TVX = lambda gio='sang': dict(boicanh='hnp-khu', gio=gio, bc=dict(chum=False, nhaNam=False, tuyet=True))
KD_MAU = [[0.52, 0.5, 0.46], [0.6, 0.56, 0.5], [0.45, 0.46, 0.48], [0.58, 0.52, 0.44]]

# ---------- A. mở ----------
shot('s01', dai=3.0, **BH(), hu=[TUYET(manh=0.6), MA_TROI, BONG(), dict(loai='vat', ten='hop-dan', vi=[0.75, 1.3, 0.85]), dict(loai='loe-diem', vi=[0.75, 1.36, 0.85], tu=0, mau='vang', co=0.4), KIEU],
     may=[dict(t=0, vi=[0.5, 1.2, 7.5], nhin=[0, 1.0, 0], fov=50)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Giao dịch hội bí mật của nội môn — ai cũng uống đan hoá thành bóng đen, không ai biết ai. Một viên Tạo Hoá Đan được đem ra đấu giá.')])
shot('s02', dai=2.6, **BH(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 17: Khẩu quyết', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. Tạo Hoá Đan ----------
shot('s03', dai=3.6, **BH(), hu=[TUYET(manh=0.4), BONG(), dict(loai='dam-bong', vi=[[-3.9, 0.9, 1.7]], chom=[0.1, 1.0], rung=[0, 3.6])], may=[dict(t=0, vi=[-2.4, 1.3, 3.0], nhin=[-3.9, 1.2, 0.9], fov=42)],
     thoai=[noi('bdvh', None, 0.2, 'Hai trăm ba mươi viên Đoạt Linh Đan!! Đây là hết mức của ta — hơn nữa thì lão tử không đổi!', to=1.3)])
shot('s04', dai=2.6, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(), KIEU], may=[dict(t=0, vi=[0, 2.4, 6.2], nhin=[0, 1.0, -0.5], fov=50)], am=dict(nen=[['gio', 0.4]]), thoai=[dan(0.3, 'Hai trăm ba mươi viên — đã là giá rất cao.')])
shot('s05', dai=4.6, **BH(), hu=[TUYET(manh=0.4), BONG(), dict(loai='dam-bong', vi=[[0.5, 0.5, 1.75]], rung=[0.2, 1.4]), dict(loai='vat-bay', ten='hop-dan', duong=[[0, 0.75, 1.3, 0.85], [1.5, 0.85, 1.35, 0.85], [3.0, 0.65, 1.3, 0.85], [4.6, 0.8, 1.32, 0.85]], cung=0, xoay=0)],
     may=[dict(t=0, vi=[1.7, 1.3, 2.8], nhin=[0.55, 1.35, 0.6], fov=40)], thoai=[noi('bd3', None, 0.6, 'Hai trăm ba mươi viên mà đòi đổi Tạo Hoá Đan của tiểu gia? Nằm mơ đi! Dưới hai nghìn viên — tiểu gia không đổi!', to=1.1)], am=dict(sfx=[['cuoi-xa', 0.2, 0.3, 1.2]]))
shot('s06', dai=3.0, **BH(), hu=[TUYET(manh=0.4), SD('vl')], nv=dict(vl=BDV()), may=[dict(t=0, vi=[-3.0, 1.6, 3.0], nhin=[-4.0, 1.3, 1.8], fov=38)],
     thoai=[nghi(0.3, 'Giọng điệu này… quen quá. Mười phần tám chín là Vương Trác. Nhưng dáng người, giọng nói, mặt mũi — đều giấu trong sương cả. Không chắc được.')])
shot('s07', dai=2.6, **BH(), hu=[TUYET(manh=0.4), dict(loai='dam-bong', vi=[[-3.9, 0.9, 1.55]])], may=[dict(t=0, vi=[-2.6, 1.4, 2.6], nhin=[-3.9, 1.0, 0.9], fov=40)], am=dict(nen=[['gio', 0.35]]))
shot('s08', dai=3.0, **BH(), hu=[TUYET(manh=0.4), BONG(), dict(loai='dam-bong', vi=[[0.4, 0.2, 1.7]])], may=[dict(t=0, vi=[-1.6, 1.5, 3.4], nhin=[0.4, 1.2, 0.2], fov=42)],
     thoai=[noi('bd', None, 0.3, 'Thôi, Tạo Hoá Đan không ai đổi — cho qua. Tiếp tục.')], am=dict(sfx=[['cop', 0.2, 0.15]]))
# ---------- C. VL ra giá ----------
shot('s09', dai=3.4, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(), SD('vl')], nv=dict(vl=dict(ma=VL, hd=[dung(VL_BD, 60), di(VL_BD, GIUA, 1.2, 3.2)])), may=[dict(t=0, vi=[0, 2.2, 6.2], nhin=[-1.0, 1.0, 0.5], fov=48)], hk=dict(toc=[0, 1.2, 0.5, 0.5]))
shot('s10', dai=4.6, **BH(), hu=[TUYET(manh=0.3), SD('vl'), dict(loai='vat', ten='binh-su', vi=[0.25, 1.2, 0.95]), dict(loai='suong', vi=[0.25, 1.3, 0.95], tu=1.0), dict(loai='ma-troi', vi=[[-1.2, 2.0, 0.5], [1.6, 2.2, 0.3]])],
     nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 20)])), cham=[[1.0, 3.0, 0.5]], may=[dict(t=0, vi=[0.9, 1.35, 2.2], nhin=[0.2, 1.25, 0.9], fov=38)], am=dict(sfx=[['chuong-cao', 1.0, 0.15, 2.5]]),
     thoai=[noi('bdvl', None, 0.4, 'Một giọt bằng một viên Đoạt Linh Đan — chất lỏng thần bí. Trong này khoảng một trăm giọt. Chỉ đổi khẩu quyết Ngưng Khí từ tầng ba trở đi.')])
shot('s11', dai=3.6, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(chom=[0.3, 1.5]), SD('vl')], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 20)])), may=[dict(t=0, vi=[0, 2.6, 6.5], nhin=[0, 1.0, 0], fov=50)],
     thoai=[dan(0.3, 'Đoạt Linh Đan là thuốc đã luyện xong, chỉ để uống. Thứ nước này thì khác — luyện đan, tăng tỉ lệ thành; luyện pháp bảo, phi kiếm — thêm linh tính.')])
BD2 = dict(loai='dam-bong', vi=[[2.2, -1.2, 1.7]]); BD3 = dict(loai='dam-bong', vi=[[-1.8, -1.0, 1.65]])
shot('s12', dai=2.6, **BH(), hu=[TUYET(manh=0.4), BONG(), BD2, SD('vl')], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 60)])), may=[dict(t=0, vi=[-0.8, 1.5, 1.6], nhin=[2.2, 1.2, -1.2], fov=40)],
     thoai=[noi('bd2', None, 0.2, 'Khẩu quyết tầng bốn — ta đổi với ngươi!'), noi('bdvl', None, None, 'Chỉ tầng bốn?')])
shot('s13', dai=2.6, **BH(), hu=[TUYET(manh=0.4), BONG(), BD3], may=[dict(t=0, vi=[0.2, 1.5, 1.2], nhin=[-1.8, 1.2, -1.0], fov=40)], thoai=[noi('bd', None, 0.2, 'Ta đưa tầng bốn, năm, sáu — đổi chất lỏng của ngươi, được không?')])
shot('s14', dai=2.6, **BH(), hu=[TUYET(manh=0.4), SD('vl')], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, -60)])), may=[dict(t=0, vi=[-1.2, 1.5, 2.2], nhin=[0, 1.3, 0.6], fov=40)], thoai=[noi('bdvl', None, 0.2, 'Ta cần từ tầng ba tới tầng mười lăm.')])
shot('s15', dai=5.0, **BH(), hu=[TUYET(manh=0.4), BONG(), dict(loai='dam-bong', vi=[[-1.8, -1.0, 1.65]], rung=[0.2, 1.0])], may=[dict(t=0, vi=[0.2, 1.5, 1.2], nhin=[-1.8, 1.2, -1.0], fov=40)],
     thoai=[noi('bd', None, 0.3, 'Sư đệ à, làm khó nhau rồi. Trong phái, mạnh nhất kỳ tỉ thí năm ngoái — nhị sư huynh Trương Cuồng — cũng mới tầng sáu, chỉ có khẩu quyết bảy, tám, chín. Từ mười tới mười lăm, ngoài mấy vị sư thúc — chẳng ai có!')])
shot('s16', dai=2.6, **BH(), hu=[TUYET(manh=0.4), SD('vl')], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, -30), dung(GIUA, 10, t0=1.0, tu_huong=-30, xoay=0.8)])), may=[dict(t=0, vi=[-1.0, 1.5, 2.4], nhin=[0, 1.3, 0.6], fov=38)], am=dict(nen=[['gio', 0.3]]))
# ---------- D. người áo tím ----------
TC_DI = lambda t1=4.0: dict(ma=TC, hd=[di([9, 1.0], TC_VI, 0, t1, chuky=0.75), dung(TC_VI, -100, 'sau', t0=t1)], bieucam_co=dict(relaxed=0.3, angry=0.15))
LINH_AP = lambda nv='tc', **k: [dict(loai='tuyet', dat=nv, r=1.0, manh=0.5), dict(loai='hao-quang', nv=nv, mau='tim', manh=0.35, **k)]
shot('s17', dai=3.0, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(), SD('vl')], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 20), dung(GIUA, 90, t0=1.0, tu_huong=20, xoay=0.5)])), may=[dict(t=0, vi=[-3.6, 2.0, 5.5], nhin=[1.5, 1.0, 0], fov=48)],
     thoai=[noi('tsh', None, 0.2, 'Nếu chất lỏng này có hai trăm giọt — ta cho ngươi khẩu quyết từ bốn tới chín.')], am=dict(nhac='cang', nhac_to=0.3))
S[-1]['thoai'][0]['vai'] = 'tc'
shot('s18', dai=5.0, **BH(), hu=LINH_AP(tu=0) + [dict(loai='ma-troi', vi=[[6, 2.2, 0.4], [4.2, 2.6, 2.2]]), BONG()], nv=dict(tc=TC_DI(4.2)), may=[dict(t=0, vi=[0.4, 1.0, 4.0], nhin=[5.5, 1.5, 1.0], fov=42, den=dict(nhin=[3.4, 1.6, 1.2]))],
     chu=[dict(text='Trương Cuồng — nhị sư huynh, áo tím', kieu='goc', tu=1.2, den=4.8)], am=dict(nen=[['gio', 0.15]], sfx=[['tim', 0.5, 0.2, 4.0]]))
shot('s19', dai=3.0, **BH(), hu=[TUYET(manh=0.4), BONG(chom=[0.2, 3.0])], may=[dict(t=0, vi=[3.4, 1.4, 3.2], nhin=[-1.0, 1.0, -1.5], fov=48)], thoai=[noi('bd2', None, 0.4, 'Nhị… nhị sư huynh!', to=0.6)])
shot('s20', dai=3.4, **BH(), hu=LINH_AP(), nv=dict(tc=dict(ma=TC, hd=[dung(TC_VI, -100, 'sau')], nhin=[[0, [0, 1.4, 0.6]]], bieucam_co=dict(angry=0.3))), may=[cam('tc', goc=-20, xa=0.9, fov=30)], thoai=[noi('tc', 'tc', 0.4, 'Ngươi — có hai trăm giọt không?')])
shot('s21', dai=3.0, **BH(), hu=[dict(loai='suong-den', nv='vl', tu=-5, an=99)], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 80), dung([-0.15, 0.6], 80, t0=1.2)], khong_chop=True, bieucam_co=dict(surprised=0.7, angry=0.3))), may=[cam(goc=-15, xa=0.65, fov=28)], hk=dict(loc='brightness(0.7) contrast(1.2)'),
     thoai=[nghi(0.5, 'Khí tức này… nguy hiểm hơn bất kỳ ai ta từng gặp ở Hằng Nhạc. Sư phụ Tôn Đại Trụ, Trương sư huynh… không ai sánh nổi.')])
shot('s22', dai=4.0, **BH(), hu=LINH_AP() + [SD('vl')], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 80)]), tc=dict(ma=TC, hd=[dung(TC_VI, -100, 'sau')])), may=[dict(t=0, kieu='ots', nv='tc', doi='vl')],
     thoai=[noi('bdvl', None, 0.3, 'Chất lỏng này tại hạ tình cờ có được. Ngoài một trăm giọt này, còn mấy chục giọt định giữ tự dùng — không có nhiều thế.')])
shot('s23', dai=3.6, **BH(), hu=LINH_AP() + [SD('vl'), dict(loai='vat-bay', ten='ngoc-gian', duong=[[1.8, 3.0, 1.3, 1.2], [2.3, 0.2, 1.3, 0.7]], cung=0.1, xoay=3, hien=1.8)],
     nv=dict(tc=dict(ma=TC, hd=[dung(TC_VI, -100, 'sau'), tt(TC_VI, -100, t0=1.6, handR=[-0.5, 1.25, 0.35], fingR='palm')], bieucam_co=dict(relaxed=0.4)), vl=dict(ma=VL, hd=[dung(GIUA, 80)])), may=[cam('tc', goc=-35, xa=1.4, fov=34)],
     thoai=[noi('tc', 'tc', 0.2, 'Thôi. Đưa hết chỗ còn lại cho ta — khẩu quyết là của ngươi.')], am=dict(sfx=[['vut', 1.8, 0.4]]))
shot('s24', dai=3.6, **BH(), hu=[TUYET(manh=0.3), SD('vl'), dict(loai='vat', ten='ngoc-gian', vi=[0.35, 1.3, 0.75], rot=[0.3, 0.6, 0]), dict(loai='ngoc-gian', nv='vl', tu=0.6, den=2.8)], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 80)])),
     may=[dict(t=0, vi=[1.0, 1.75, 1.4], nhin=[0.1, 1.45, 0.6], fov=38)], chu=[dict(text='四 … 九', kieu='giua', tu=1.2, den=2.6)], thoai=[nghi(2.6, 'Đúng rồi — không sai.')])
shot('s25', dai=4.0, **BH(), hu=LINH_AP() + [SD('vl'), dict(loai='vat', ten='binh-su', vi=[0.55, 0.0, 0.62], tu=1.4), dict(loai='vat', ten='binh-su', vi=[0.6, 0.0, 0.5], tu=2.0)],
     nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 80), tt(GIUA, 80, t0=1.0, spine=[0.8, 0, 0], handR=[-0.05, 0.3, 0.45]), di(GIUA, [-0.5, 0.6], 2.6, 3.4, lui=True)]), tc=dict(ma=TC, hd=[dung(TC_VI, -100, 'sau')])),
     may=[dict(t=0, vi=[1.2, 1.3, 3.6], nhin=[1.6, 0.8, 0.8], fov=46)])
shot('s26', dai=3.4, **BH(), hu=LINH_AP() + [dict(loai='vat-bay', ten='binh-su', duong=[[0.4, 0.55, 0.0, 0.62], [1.2, 3.0, 1.1, 1.45]], cung=0.6, xoay=2), dict(loai='vat-bay', ten='binh-su', duong=[[0.5, 0.6, 0.0, 0.5], [1.3, 3.05, 1.1, 1.35]], cung=0.7, xoay=2)],
     nv=dict(tc=dict(ma=TC, hd=[tt(TC_VI, -100, handR=[-0.45, 1.2, 0.35], fingR='palm'), tt(TC_VI, -100, t0=1.2, handR=[-0.1, 1.0, 0.35], fingR='cam')], nhin=[[0, [0.6, 0.1, 0.6]], [1.3, 'nv:tc:tayP']])), may=[dict(t=0, vi=[1.6, 1.0, 3.4], nhin=[2.0, 0.8, 1.0], fov=46)])
shot('s27', dai=5.6, **BH(), hu=LINH_AP(), nv=dict(tc=dict(ma=TC, hd=[dung(TC_VI, 60, 'sau'), dung(TC_VI, -60, 'sau', t0=0.6, tu_huong=60, xoay=0.6), tt(TC_VI, 80, t0=4.2, handR=[-0.55, 1.2, 0.2], fingR='palm'), di(TC_VI, [9, 1.0], 4.8, 5.6)], bieucam_co=dict(relaxed=0.4, happy=0.15))),
     may=[cam('tc', goc=-30, xa=1.2, fov=32)], thoai=[noi('tc', 'tc', 0.8, 'Nếu còn kiếm được thứ nước này — cứ tới hậu sơn tìm ta. Tạo Hoá Đan, phi kiếm, ngọc phù — cả khẩu quyết từ tầng mười trở lên — ta đều có cách.', to=1.1)])
shot('s28', dai=4.4, **BH(), hu=[dict(loai='suong-den', nv='vl', tu=-5, an=99)], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 80)], khong_chop=True, bieucam_co=dict(angry=0.7))), may=[cam(goc=-15, xa=0.65, fov=28)], hk=dict(loc='brightness(0.7) contrast(1.2)'),
     thoai=[nghi(0.3, 'Câu đó… độc thật. Nghe thì như mời ta — nhưng thực ra là nói cho cả bãi: ai có thứ nước này, tới chỗ ta đổi bất cứ thứ gì. Một câu — đẩy ta tới ngay mép vực.')])
shot('s29', dai=3.4, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(), dict(loai='dam-bong', vi=[[-1.8, -1.0, 1.65], [2.2, -1.2, 1.7], [-3.0, -0.2, 1.7]], chom=[0.4, 1.4]), SD('vl')], nv=dict(vl=dict(ma=VL, hd=[dung(GIUA, 20)])),
     may=[dict(t=0, vi=[0.3, 1.6, 3.4], nhin=[0, 1.2, -0.6], fov=46)], thoai=[nghi(0.5, 'Có người đang để ý ta… như kim đâm sau lưng. Từ lúc quyết mang linh tuyền ra — ta đã tính tới chuyện này.')])
# ---------- E. tẩu thoát ----------
shot('s30', dai=3.0, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(rung=[0.6, 1.6]), dict(loai='dam-bong', vi=[[0.4, 0.2, 1.7]])], may=[dict(t=0, vi=[0, 2.2, 6.5], nhin=[0, 1.0, 0], fov=50)], hk=dict(toc=[0, 1.0, 0.5, 0.5]),
     thoai=[noi('bd', None, 1.2, 'Tan hội.')])
shot('s31', dai=3.4, **BH(), hu=[TUYET(manh=0.3), SD('vl')] + [dict(loai='vat', ten='bua-vang', vi=[-0.62 + (i % 2) * 0.04, 0.2 + i * 0.035, 0.55], rot=[0, 1.5708, 0], co=1.4, tu=0.3 + i * 0.25) for i in range(8)] + [dict(loai='phu-chan', nv='vl', tu=2.0, den=3.4)],
     nv=dict(vl=dict(ma=VL, hd=[tt([-0.6, 0.6], 0, spine=[0.8, 0, 0], handR=[-0.1, 0.35, 0.2], fingR='palm')], an=[[0, False]])), cham=[[2.0, 3.0, 0.5]], may=[dict(t=0, vi=[-0.1, 0.5, 1.3], nhin=[-0.6, 0.3, 0.6], fov=40)],
     am=dict(sfx=[['tach', 0.3 + i * 0.25, 0.3] for i in range(8)] + [['no', 2.0, 0.2]]))
shot('s32', dai=1.8, **BH(), hu=[TUYET(manh=0.5), SD('vl'), dict(loai='phu-chan', nv='vl', tu=0, den=1.8), dict(loai='bui-no', vi=[-0.6, 0, 0.6], tu=0.25, co=1.2, mau=[0.95, 0.96, 1])], nv=dict(vl=dict(ma=VL, hd=[dung([-0.6, 0.6], -90), di([-0.6, 0.6], [-14, 1.5], 0.25, 0.9, chuky=0.25)])),
     cham=[[0.2, 0.8, 0.4]], may=[dict(t=0, vi=[1.5, 1.2, 4.2], nhin=[-2.5, 1.0, 0.6], fov=48)], hk=dict(va=[[0.25, 0.4]], tan_anh=[[0.2, 0.9]]), am=dict(sfx=[['vut-nhanh', 0.25, 0.6, 0.5]]))
shot('s33', dai=2.4, **BH(), hu=[TUYET(manh=0.5), SD('vh'), dict(loai='phu-chan', nv='vh', tu=1.4, den=2.4)], nv=dict(vh=dict(ma=VH, hd=[dung(VH_BD, 60), tt(VH_BD, 60, t0=0.6, spine=[0.8, 0, 0], handR=[-0.1, 0.35, 0.2]), di(VH_BD, [-12, 6], 1.5, 2.2, chuky=0.3)])),
     may=[dict(t=0, vi=[-2.2, 1.4, 4.0], nhin=[-4.7, 1.0, 1.3], fov=44)], thoai=[dan(0.2, 'Vương Hạo vốn lanh lợi — thấy thế là hiểu ngay.', to=0.7)], am=dict(sfx=[['vut-nhanh', 1.5, 0.5, 0.5]]))
shot('s34', dai=3.0, **BH(), hu=[TUYET(manh=0.5), dict(loai='dam-bong', vi=[[-5.5, 1.0], [-5.0, 0.4], [-6.0, 0.2]], chom=[0.2, 1.2], rung=[1.6, 3.0]), dict(loai='vet-sang', a=[-7, 1.0, 1.0], b=[-20, 1.0, 2.0], tu=0, den=1.0)],
     may=[dict(t=0, vi=[-2.0, 1.5, 3.4], nhin=[-7, 1.0, 0.6], fov=46)], thoai=[noi('bd2', None, 1.4, 'Mẹ nó — nhanh thế!', to=1.0)])
shot('s35', dai=3.6, **BH(), hu=[TUYET(manh=0.5), dict(loai='dam-bong', vi=[[2.5, -3.5, 2.0]])], may=[dict(t=0, vi=[0.5, 0.9, 1.5], nhin=[2.5, 1.9, -3.5], fov=42)], hk=dict(loc='sepia(0.25)'),
     thoai=[dan(0.2, 'Kẻ tu vi cao cũng không tiện công khai đuổi theo. Đây là giao dịch hội của nội môn — giết người cướp đồ, sư phụ bên kia mà biết, quyết không dễ bỏ qua.')])
shot('s36', dai=3.4, boicanh='rung', gio='dem', bc=dict(tuyet=True), hu=[TUYET(manh=0.8), SD('vl'), dict(loai='phu-chan', nv='vl', tu=0, den=3.4)], nv=dict(vl=dict(ma=VL, hd=[di([8, 0], [-8, 0.4], 0, 3.4, chuky=0.28)])),
     may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=-70, xa=2.4, cao=0.2), nhin=dict(nv='vl', bo='nguc'), fov=50)], hk=dict(toc=[0, 3.4, 0.7, 0.7]), thoai=[dan(0.3, 'Tốc độ của tiên phù — cộng dồn được.')], am=dict(sfx=[['vut-nhanh', 0, 0.4, 3.4]]))
HOANG = lambda gio='dem', cua='#0e1220': dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': cua, 'den': False, 'tuongTruoc': True})
shot('s37', dai=3.6, **HOANG(), hu=[SD('vl'), dict(loai='vat', ten='thung', vi=[1.8, 0, -1.8], rot=[1.5, 0, 0]), dict(loai='vat', ten='ghe-vat', vi=[-1.5, 0, 1.5], rot=[0, 0.5, 1.6])], nv=dict(vl=dict(ma=VL, hd=[di([0.5, 2.3], [-1.8, -1.6], 0, 1.6), dict(hd='ngoi-bet', t0=1.6, vi=[-1.8, -1.6], huong=45)])),
     may=[dict(t=0, vi=[1.6, 1.5, 1.4], nhin=[-1.0, 0.6, -0.8], fov=48)], thoai=[nghi(1.8, 'Kẻ ta ngại nhất — là gã áo tím. Chưa được về Tạp Vụ Xứ.')])
shot('s38', dai=3.6, **HOANG('sang-suong', '#a8b0c0'), hu=[dict(loai='suong-den', nv='vl', tu=-5, an=0.2), dict(loai='khoi', vi=[-1.8, 0.3, -1.6], tu=0)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-1.8, -1.6], huong=45), dung([-1.6, -1.2], 60, t0=2.0)], nhin=[[2.4, [2.0, 1.4, 1.0]]])),
     may=[dict(t=0, vi=[1.0, 1.4, 1.2], nhin=[-1.5, 0.8, -1.2], fov=44)], thoai=[dan(0.3, 'Tới khi trời sáng, đan hết hiệu lực, lộ mặt thật — cậu mới dám về.')])
S[-1]['hu'] = [h for h in S[-1]['hu'] if h['loai'] != 'suong-den']
KHO_DO = [dict(loai='vat', ten='choi', vi=[-2.2, 0, 1.6], rot=[0, 0, 0.2]), dict(loai='vat', ten='bao-tai', vi=[-1.9, 0, -1.9]), dict(loai='vat', ten='thung', vi=[1.9, 0, -1.9]), dict(loai='vat', ten='bao-tai', vi=[2.0, 0, 0.4])]
VLK = lambda **k: dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0.2, -0.3], huong=90, **k)])
shot('s39', dai=3.0, **KHO(), hu=KHO_DO + [dict(loai='ngoc-gian', nv='vl', tu=0.3, den=2.6)], nv=dict(vl=dict(VLK(p=dict(handR=[-0.02, 0.95, 0.25], fingR='cam')), cam=[['ngoc-gian', 'rightHand']])), may=[cam(goc=30, xa=0.9, fov=32)], thoai=[nghi(0.5, 'Tới tầng chín… đủ rồi.')])
# ---------- F. tập huấn ----------
shot('s40', dai=4.0, **KHO('sang'), hu=KHO_DO + [dict(loai='soi-khi', nv='vl', tu=0, soi=99, tat=1.4, den=3.0)], nv=dict(vl=dict(VLK(), bieucam_co=dict(blink=1))), may=[cam(bo='nguc', goc=35, xa=1.3, fov=34)],
     thoai=[dan(0.3, 'Ẩn nặc thuật — luyện xong. Tâm niệm một cái, linh khí giấu sạch — trông như chưa tới Ngưng Khí tầng một.')])
shot('s41', dai=5.0, boicanh='chinh-vien', gio='sang', hu=[dict(loai='co-phuon', vi=[x, 0, -3.0], mau=0xb02a1a) for x in (-4, 4)] + [dict(loai='vat', ten='song-nguyet', vi=[0, 1.6, -2.5], co=3), dict(loai='loe-diem', vi=[0, 1.6, -2.5], tu=0, mau='vang', co=0.6), dict(loai='dam-nguoi', tam=[0, 3.2], n=30, r=3, huong=180)],
     nv=dict(a=dict(ma='de-tu-hnp', hd=[tt([-2.5, 1.5], 60, handR=[-0.2, 1.3, 0.5], fingR='sword')]), b=dict(ma='nu-de-tu', hd=[tt([2.4, 1.2], -60, handL=[0.2, 1.2, 0.5], fingL='palm')])), quan_chung=8,
     may=[dict(t=0, vi=[5, 2.4, 7.5], nhin=[0, 1.4, -2.0], fov=46)], hk=dict(loc='sepia(0.15)'),
     thoai=[dan(0.2, 'Cả phái căng như dây đàn. Lọt vào mười người mạnh nhất — pháp bảo, đan dược, linh thạch, ngọc phù, thứ gì cũng có. Lần này chưởng môn còn mang ra trọng bảo Song Nguyệt Hoàn — di vật một tiền bối ba trăm năm trước, vừa công vừa thủ.')])
shot('s41b', dai=4.0, boicanh='hnp-khu', gio='chieu', bc=dict(tuyet=True), nv=dict(k1=dict(ma='truong-ho', mau=KD_MAU[0], hd=[dict(hd='ngoi-xom', vi=[3.0, -1.6], huong=180, p=dict(handR=[-0.1, 0.5, 0.4], fingR='cam'))], cam=[['riu', 'rightHand', dict(rot=[1.5708, 0, 0])]]),
     k2=dict(ma='de-tu-hnp', mau=KD_MAU[1], hd=[tt([5.0, -1.9], 0, handR=[-0.1, 1.3, 0.6], fingR='fist'), tt([5.0, -1.9], 0, t0=0.5, handR=[-0.1, 1.2, 0.3], fingR='fist')], dao=None), k3=dict(ma='truong-ho', mau=KD_MAU[2], hd=[dung([4.0, 0.6], -120, 'khoanh')], nhin=[[0, 'nv:k2']], bieucam_co=dict(angry=0.6))),
     may=[dict(t=0, vi=[1.0, 1.6, 3.6], nhin=[4.0, 1.0, -1.0], fov=46)],
     thoai=[dan(0.2, 'Bên ký danh — đại tái ký danh mười năm một lần sắp tới, ba người đứng đầu được làm đồng tử nội môn. Với họ, đây là bước ngoặt cả đời.'), dan(None, 'Tất cả không khí căng thẳng ấy — chẳng liên quan gì tới Vương Lâm.')])
S[-1]['nv']['k2'].pop('dao')
VG = lambda gio='sang': dict(boicanh='vuon-thuoc', gio=gio, bc=dict(tuyet=True))
VL_CONG = lambda **k: dict(ma=VL, hd=[dung([-6.2, 3.8], 90, 'om-quyen', **k)])
shot('s42', dai=3.4, **VG(), nv=dict(vl=VL_CONG()), may=[dict(t=0, vi=[-7.4, 1.5, 6.0], nhin=[-5.0, 1.4, 3.6], fov=42)],
     thoai=[noi('vl', 'vl', 0.2, 'Đệ tử Vương Lâm xin cầu kiến sư phụ.'), noi('ton', None, None, 'Ngươi tới làm gì?', to=1.1)])
shot('s43', dai=3.4, **VG(), nv=dict(vl=VL_CONG(p=dict(spine=[0.3, 0, 0]))), may=[cam(goc=-30, xa=1.0, fov=32)],
     thoai=[noi('vl', 'vl', 0.2, 'Đệ tử tu vi kém cỏi, tự thấy không thể thắng trong kỳ tỉ thí mấy hôm tới, sợ làm sư phụ mất mặt… nên xin không tham gia.')])
shot('s44', dai=4.6, **VG(), nv=dict(vl=dict(VL_CONG(), bieucam_co=dict(relaxed=0.4))), may=[dict(t=0, vi=[-3.6, 1.5, 5.4], nhin=[-5.4, 1.4, 3.8], fov=42)],
     thoai=[noi('ton', None, 0.2, 'Hừ, ngươi còn biết điều. Lần này đệ tử của Đạo Hư sư thúc ngươi là Vương Trác — tuổi nhỏ đã Ngưng Khí tầng một đỉnh. Ngươi có đi cũng vô ích — người ta một ngón tay là bóp chết ngươi.'), noi('vl', 'vl', None, 'Vương Trác từ nhỏ thông minh, linh căn đầy đủ — đệ tử sao sánh được.')])
shot('s45', dai=3.4, **VG(), nv=dict(vl=dict(VL_CONG(), bieucam_co=dict(sad=0.6))), may=[cam(goc=-30, xa=1.0, fov=32)],
     thoai=[noi('ton', None, 0.2, 'Nửa năm nay — tìm được hồ lô nào không?'), noi('vl', 'vl', None, 'Chuyện này lạ lắm ạ — đệ tử ra suối bao nhiêu lần, chẳng thấy cái nào trôi xuống nữa.'), noi('ton', None, None, 'Còn việc gì không? Không thì cút! Thấy ngươi là ta tức!', to=1.1)])
shot('s46', dai=3.4, **VG(), nv=dict(vl=VL_CONG(p=dict(spine=[0.35, 0, 0]))), may=[cam(goc=30, xa=0.9, fov=30)],
     thoai=[noi('vl', 'vl', 0.2, 'Sư phụ, trên núi buồn quá — đệ tử muốn xuống núi một chuyến, qua Tết mới về, có được không ạ?'), nghi(None, 'Tạp Vụ Xứ đông người nhiều mắt — phải tìm chỗ khác tu.')])
shot('s47', dai=5.6, **VG(), nv=dict(vl=dict(VL_CONG(), bieucam_co=dict(sad=0.5))), may=[dict(t=0, vi=[-7.6, 1.6, 5.2], nhin=[-4.6, 1.4, 3.6], fov=44)], chu=[dict(text='Huyền Đạo Tông — tông môn láng giềng', kieu='goc', tu=2.4, den=5.4)],
     thoai=[noi('ton', None, 0.2, 'Xuống núi? Không được! Bốn năm nữa là đại hội giao lưu với Huyền Đạo Tông. Chưởng môn sư bá ngươi đã ra lệnh — qua Tết, phần lớn nội môn đệ tử tập huấn bốn năm. Ngươi cũng đi!', to=1.1)])
shot('s48', dai=5.0, boicanh='chinh-vien', gio='sang', nv=dict(a=dict(ma='de-tu-hnp', hd=[dung([-1.6, 1.0], 90, 'om-quyen', p=dict(spine=[0.3, 0, 0]))], bieucam_co=dict(happy=0.5)), b=dict(ma='de-tu-huyen-dao-nam', hd=[dung([1.6, 1.0], -90, 'om-quyen', p=dict(spine=[0.3, 0, 0]))], bieucam_co=dict(happy=0.5)),
     c=dict(ma='de-tu-hnp', hd=[dung([-2.4, 1.8], 90)]), d=dict(ma='de-tu-huyen-dao-nu', hd=[dung([2.4, 1.8], -90)])), may=[dict(t=0, vi=[0, 1.6, 5.2], nhin=[0, 1.3, 1.0], fov=44)], hk=dict(loc='sepia(0.25)'), chu=[dict(text='20 năm một lần', kieu='goc', tu=0.3, den=4.8)],
     thoai=[noi('ton', None, 0.2, 'Hai mươi năm một lần — ngoài mặt thì hữu hảo, sau lưng tranh hơn thua. Trăm năm nay mấy lần liền — Hằng Nhạc đều thua! Mất mặt! Tập huấn mà không ra gì, bốn năm sau làm ta mất mặt — ta không tha cho ngươi!')])
shot('s49', dai=3.0, **VG(), nv=dict(vl=dict(ma=VL, hd=[dung([-6.2, 3.8], 90, 'om-quyen', p=dict(spine=[0.3, 0, 0])), di([-6.2, 3.8], [-9, 4.2], 1.6, 3.0)], bieucam_co=dict(sad=0.4))), may=[cam(goc=-25, xa=0.9, fov=30)],
     thoai=[nghi(0.2, 'Không xuống núi được… Thôi thì nhân dịp tập huấn — tìm cơ hội tu luyện vậy.')])
shot('s50', dai=3.6, **KHO('sang'), hu=KHO_DO + [dict(loai='kiem-quang', a=[20, 14, -30], b=[-10, 16, -40], tu=0.6, den=1.6)], nv=dict(vl=dict(VLK(), bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[1.6, 1.4, 1.6], nhin=[0.0, 0.6, -0.4], fov=46)],
     thoai=[dan(0.3, 'Hôm sau, tỉ thí bắt đầu. Cậu không đi xem — tranh từng khắc củng cố tầng hai.')], am=dict(sfx=[['cuoi-xa', 0.2, 0.15, 3.0]]))
shot('s51', dai=4.6, **TVX(), nv=dict(k1=dict(ma='truong-ho', mau=KD_MAU[0], hd=[dung([-6.0, 1.0], 60)], cam=[['don-ganh', 'rightShoulder', dict(pos=[0, 0.05, 0], rot=[0, 1.5708, 0])]], nhin=[[0, 'nv:k2']], bieucam_co=dict(happy=0.5)),
     k2=dict(ma='de-tu-hnp', mau=KD_MAU[1], hd=[dung([-5.0, 1.5], -120)], nhin=[[0, 'nv:k1']])), may=TD('k1', 'k2'),
     thoai=[noi('kd', 'k1', 0.2, 'Trương sư huynh đoạt giải nhất! Nhưng nghe nói là vì không có sư huynh áo tím nào dự.'), noi('kd2', 'k2', None, 'Còn Vương Trác — tân nhân vương, không ai ngờ khác! Giờ hắn vênh váo lắm, chẳng coi ai ra gì.')])
# ---------- G. chuông năm tiếng ----------
shot('s52', dai=4.4, boicanh='chinh-vien', gio='sang-suong', bc=dict(tuyet=True), hu=[dict(loai='song-khi', vi=[0, 0, -6], huong=[0, 0, 1], tu=0.3 + i * 0.8) for i in range(5)] + [dict(loai='kiem-quang', a=[-20, 6, 10], b=[0, 4, -6], tu=1.6, den=2.6), dict(loai='kiem-quang', a=[20, 8, 12], b=[0, 5, -6], tu=2.2, den=3.2)],
     may=[dict(t=0, vi=[8, 5, 14], nhin=[0, 3, -4], fov=50)], chu=[dict(text='Một tuần sau', kieu='goc', tu=0.2, den=4.2)], thoai=[dan(1.0, 'Năm tiếng chuông — toàn bộ nội môn đệ tử phải lập tức tập hợp ở đại điện.')],
     am=dict(sfx=[['chuong', 0.3 + i * 0.8, 0.6, 1.5] for i in range(5)]))
shot('s53', dai=2.6, **KHO('sang'), hu=KHO_DO, nv=dict(vl=dict(VLK(), bieucam_co=dict(blink=1))), may=[cam(goc=30, xa=1.1, fov=34)], am=dict(sfx=[['chuong', 0.3, 0.08, 1.5]]))
shot('s54', dai=2.4, **TVX(), hu=[dict(loai='bui-no', vi=[-2.5, 0, -1.0], tu=0.3, co=0.6)], nv=dict(ton=dict(ma=TON, hd=[di([2, -0.6], [-3.2, -1.2], 0.3, 2.4, chuky=0.5)], bieucam_co=dict(angry=1))), may=[dict(t=0, vi=[-6.0, 1.5, 2.0], nhin=[-1.5, 1.3, -0.8], fov=46)],
     hk=dict(va=[[0.3, 0.5]]), am=dict(sfx=[['no', 0.3, 0.7], ['go-duc', 0.3, 0.6]]))
shot('s55', dai=3.6, **KHO('sang'), hu=KHO_DO, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0.2, -0.3], huong=90), dung([0.6, 0.4], 0, t0=1.2)], bieucam=[[0, dict(blink=1)], [0.3, dict(surprised=0.8)], [1.6, dict(relaxed=0.3)]]),
     ton=dict(ma=TON, hd=[tt([0.8, 1.8], 180, t0=1.0, handR=[-0.2, 1.3, 0.5], fingR='chi')], an=[[0, True], [1.0, False]], bieucam_co=dict(angry=1, aa=0.6))), may=[dict(t=0, vi=[-1.2, 1.5, 1.4], nhin=[0.6, 1.2, 0.6], fov=44)], hk=dict(loe=[[0.3, 0.3]]),
     thoai=[noi('ton', 'ton', 1.2, 'Vương Lâm! Ngươi điếc à?! Không nghe thấy chuông à?! Cả phái tập huấn đủ mặt rồi — thiếu mỗi mình ngươi! Ngươi… ngươi muốn tức chết ta!!', to=1.3)])
shot('s56', dai=3.0, **TVX(), nv=dict(ton=dict(ma=TON, hd=[dung([-3.0, -1.0], 0), dict(hd='dung-kiem', t0=0.8, duong=[[0.8, -3.0, 0, -1.0], [3.0, 4, 9, -8]], lech=0)]), vl=dict(ma=VL, hd=[dung([-2.6, -0.6], -120)], an=[[0.8, True]], bieucam=[[0.3, dict(surprised=1)]])),
     hu=[dict(loai='may-bay', nv='ton', tu=0.8, den=3.0, co=1.2)], may=[dict(t=0, vi=[-7.0, 1.4, 3.0], nhin=[-3.0, 1.4, -1.0], fov=44, den=dict(nhin=[0, 5, -5]))], am=dict(sfx=[['vut', 0.8, 0.6, 1.4]]))
DD = dict(boicanh='chinh-vien', gio='sang')
shot('s57', dai=3.6, **DD, nv=dict(ton=dict(ma=TON, hd=[dung([0.4, -1.2], 180), tt([0.4, -1.4], 160, t0=1.2, spine=[0.35, 0, 0], handR=[-0.2, 1.1, 0.4], fingR='chi')], bieucam_co=dict(angry=1)), vl=dict(ma=VL, hd=[dict(hd='nga', vi=[0.2, 0.2], huong=0, day=1.4), tt([0.2, 0.2], 0, t0=2.4, p=dict(handL=[0.1, 1.0, 0.3], handR=[0.05, 1.0, 0.25], fingL='cam'))], bieucam=[[0.4, dict(angry=0.6, sad=0.4)]])),
     hu=[dict(loai='may-bay', nv='ton', tu=0, den=0.5, co=1.2), dict(loai='bui-no', vi=[0.2, 0, 0.2], tu=0.3, co=0.5)], may=[dict(t=0, vi=[2.8, 1.2, 2.6], nhin=[0.3, 0.8, -0.4], fov=44)], hk=dict(va=[[0.3, 0.4]]),
     thoai=[noi('ton', 'ton', 1.2, 'Theo ta vào. Còn dám làm ta mất mặt nữa — ta chịu chưởng môn phạt cũng phải một chưởng đập chết ngươi!'), nghi(None, 'Nếu không phải tầng hai… cú này đã gãy tay.'), noi('vl', 'vl', None, 'Đệ tử tuân lệnh.', to=0.7)])
shot('s58', dai=5.6, boicanh='dai-dien', gio='sang', nv=dict(vl=dict(ma=VL, hd=[di([0, 4.5], [0, 2.2], 0, 3.0)], bieucam_co=dict(relaxed=0.3)), ton=dict(ma=TON, hd=[di([0.6, 4.8], [0.7, 2.6], 0, 3.0)])),
     hu=[dict(loai='dam-nguoi', tam=[0, 1.2], n=30, r=2.8, dx=1.6, huong=0)], quan_chung=10, may=[dict(t=0, vi=[0.5, 1.7, 6.0], nhin=[0, 1.3, 1.5], fov=46, den=dict(fov=42.3))],
     chu=[dict(text='Tập sau: Hậu sơn', kieu='giua', tu=4.4, den=5.6)], hk=dict(fade_ra=0.5), am=dict(sfx=[['trong', 4.2, 0.6]], nhac='cang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-17', tieu_de='Tiên Nghịch — Tập 17: Khẩu quyết', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
