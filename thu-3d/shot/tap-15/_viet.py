# Sinh shot Tập 15 "Hắc Tâm Vương" (Chương 29–30) theo kich-ban/tap-15.md. Chạy: python shot/tap-15/_viet.py
# Bối cảnh: 'hnp-khu' sân Tạp Vụ Xứ (hiên nhà (-6,·,-4.2) cao 0.25, mép hiên z≈-1.8; bc chum=False; bc tuyet=True mùa đông) · 'trong-nha' (gian kho tạp vật / nhà VL hồi ức)
#           'mong-canh' · 'suoi-nui' rạng sáng · 'chinh-vien' (minh hoạ tỉ thí) · 'phong-luu' (phòng VL ở Tạp Vụ Xứ)
# Trục: VL trên hiên (PHẢI-sau, cao), ký danh dưới sân (TRÁI-trước); kẻ bị giao việc nặng bị đẩy ra trái, kẻ dâng lễ bước lên phải.
import json, os, sys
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
VL, VH = 'vuong-lam-15t-ao-do', 'vuong-hao-ao-da'
KD_MAU = [[0.52, 0.5, 0.46], [0.6, 0.56, 0.5], [0.45, 0.46, 0.48], [0.58, 0.52, 0.44]]
TVX = lambda gio='trua', **bc: dict(boicanh='hnp-khu', gio=gio, bc=dict(chum=False, nhaNam=False, **bc))
GHE = dict(loai='ghe', vi=[-5.0, 0.25, -2.05], huong=0)
VL_GHE = lambda **k: dict(ma=VL, hd=[ngoi([-5.0, 0.7, -2.05], 0, **k)])
DAM = lambda n=60, hd=None, **k: dict(loai='dam-nguoi', tam=k.pop('tam', [-7.0, 3.6]), n=n, r=k.pop('r', 3.2), dx=1.5, dz=0.9, huong=k.pop('huong', 180), **({'hd': hd} if hd else {}), **k)
QC = dict(quan_chung=12, quan_chung_mau=KD_MAU)
KD = lambda ma='truong-ho', i=0, **k: dict(ma=ma, mau=KD_MAU[i % 4], **k)
TN2 = dict(ma='truong-ho', mau=[0.5, 0.42, 0.34]); TN3 = dict(ma='truong-ho', mau=[0.44, 0.4, 0.36])
NHIN_VL = [[0, [-5.0, 1.2, -2.05]]]
KHO = lambda **bc: dict(boicanh='trong-nha', gio='dem', bc={'cuaSang': '#1a2030', 'den': True, 'tuongTruoc': True, **bc})
KHO_DO = [dict(loai='vat', ten='choi', vi=[-2.2, 0, 1.6], rot=[0, 0, 0.2]), dict(loai='vat', ten='bao-tai', vi=[-1.9, 0, -1.9]), dict(loai='vat', ten='bao-tai', vi=[-1.4, 0, -2.1], rot=[0, 1, 0]), dict(loai='vat', ten='thung', vi=[1.9, 0, -1.9]),
          dict(loai='vat', ten='thung', vi=[2.1, 0, -1.4], rot=[1.5, 0, 0]), dict(loai='vat', ten='ghe-vat', vi=[1.8, 0, 1.2], rot=[0, 0.6, 0.3]), dict(loai='vat', ten='bao-tai', vi=[2.0, 0, 0.4])]
VLK = lambda **k: dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0.2, -0.3], huong=90, **k)])
MC = lambda **bc: dict(boicanh='mong-canh', gio='dem', bc=bc)
TUYET = lambda **k: dict(loai='tuyet', **k)
DONG = lambda gio='may-xam': TVX(gio, tuyet=True)

# ---------- A. mở ----------
shot('s01', dai=3.0, **TVX(), hu=[GHE, DAM(80, hd='quy')], nv=dict(vl=dict(ma=VL, hd=[dung([-5.3, -1.95], 0, 'sau', cao=0.25)], bieucam_co=dict(happy=0.4, angry=0.3))), **QC,
     may=[dict(t=0, vi=[-10.0, 2.6, 6.0], nhin=[-5.5, 1.0, -0.5], fov=46)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Bị ép quản Tạp Vụ Xứ, Vương Lâm quyết làm cho nơi này hỏng bét — để bị đổi đi, yên tâm tu luyện. Và tiện thể… báo thù.')])
shot('s02', dai=2.6, **TVX(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 15: Hắc Tâm Vương', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. đấu tố nhau ----------
shot('s03', dai=3.6, **TVX(), hu=[DAM(40, tam=[-8, 4.5])], nv=dict(tn3=dict(TN3, hd=[tt([-6.6, 1.2], 90, handR=[-0.1, 1.2, 0.5], fingR='chi', handL=[0.2, 1.0, 0.3], fingL='fist')], nhin=[[0, 'nv:tn2'], [2.2, [-5.0, 1.2, -2.05]]], bieucam_co=dict(angry=0.9)),
     tn2=dict(TN2, hd=[dung([-5.9, 1.3], -90)], nhin=[[0, 'nv:tn3']], bieucam_co=dict(surprised=0.7))), **QC, may=TD('tn3', 'tn2'), chu=[dict(text='Triệu Tiểu Nhị · Triệu Tiểu Tam — hai anh em', kieu='goc', tu=0.4, den=3.4)],
     thoai=[noi('kd2', 'tn3', 0.2, 'Triệu Tiểu Nhị! Hồi đó chửi hăng nhất là mày! Vương sư huynh, người đừng nghe hắn — hắn chửi khó nghe hơn ai hết!', to=1.1)])
shot('s04', dai=3.4, **TVX(), nv=dict(tn2=dict(TN2, hd=[tt([-5.9, 1.3], -90, handR=[-0.05, 1.3, 0.35], handL=[0.05, 1.3, 0.35], fingR='fist', fingL='fist')], nhin=[[0, 'nv:tn3']], bieucam_co=dict(angry=1, aa=0.4)), tn3=dict(TN3, hd=[dung([-6.5, 1.25], 90)], bieucam_co=dict(surprised=0.6))),
     may=TD('tn2', 'tn3', mo='can'), thoai=[noi('kd', 'tn2', 0.2, 'Triệu Tiểu Tam! Tao là anh mày đấy! Đồ ăn cây táo rào cây sung — về phòng rồi xem tao đánh mày thế nào!', to=1.1)])
shot('s05', dai=3.0, **TVX(), nv=dict(tn3=dict(TN3, hd=[dung([-6.5, 1.25], 30, 'chap', p=dict(spine=[-0.15, 0, 0]))], nhin=NHIN_VL, bieucam_co=dict(happy=0.9)), tn2=dict(TN2, hd=[dung([-5.9, 1.3], -90)])), may=[dict(t=0, kieu='can', nv='tn3', doi='tn2')],
     thoai=[noi('kd2', 'tn3', 0.2, 'Đệ đây là đại nghĩa diệt thân! Vương sư huynh, người phát lòng từ bi, cho đệ việc gì nhẹ nhẹ nhé.')])
shot('s06', dai=3.4, **TVX(), hu=[DAM(30, tam=[-8, 4.5])], nv=dict(g=KD('de-tu-hnp', 2, hd=[di([-7.4, 2.2], [-6.2, 0.6], 0, 0.9), dung([-6.2, 0.6], 20, 'om-quyen', t0=0.9)], nhin=NHIN_VL, bieucam_co=dict(happy=0.5))), **QC, may=[dict(t=0, kieu='can', nv='g', doi='vl')],
     thoai=[noi('kd3', 'g', 0.9, 'Sư huynh đừng nghe hai anh em nhà đó — chúng giỏi nhất là tung hứng. Thật ra đệ mới là người từ đầu tới cuối chưa nói xấu người câu nào!')])
S[-1]['may'] = [cam('g', goc=25, xa=1.0, fov=32)]
shot('s07', dai=4.0, **TVX(), nv=dict(n1=dict(ma='nu-ky-danh', hd=[di([-7.0, 1.4], [-6.0, 0.4], 0, 1.0, chuky=0.7), dung([-6.0, 0.4], 20, p=dict(handR=[-0.02, 1.02, 0.28], fingR='palm', head=[0.1, 0, 0.15]))], nhin=NHIN_VL, bieucam_co=dict(sad=0.5, happy=0.3))),
     may=[cam('n1', goc=30, xa=1.0, fov=30)], chu=[dict(text='ký danh nữ', kieu='goc', tu=0.4, den=3.6)],
     thoai=[noi('nkd', 'n1', 1.0, 'Vương sư huynh… muội từ nhỏ thân thể yếu ớt, không làm nổi việc nặng. Hay là… tối nào muội cũng tới đấm lưng bóp vai cho sư huynh, được không ạ?', to=0.8)])
shot('s08', dai=3.6, boicanh='hnp-khu', gio='chieu', hu=[DAM(40, tam=[4, 2.5], r=3.5, huong=0)], nv=dict(n1=dict(ma='nu-ky-danh', hd=[dung([4.0, 1.0], 160)], bieucam_co=dict(happy=0.7)), a=KD('truong-ho', 1, hd=[dung([4.6, 1.5], -120, p=dict(handR=[-0.1, 1.05, 0.45], fingR='cam'))], cam=[['hoa-vang', 'rightHand']], nhin=[[0, 'nv:n1']], bieucam_co=dict(happy=0.8))),
     **QC, may=[dict(t=0, vi=[7.0, 1.7, 4.2], nhin=[4.2, 1.2, 1.2], fov=44)], hk=dict(loc='sepia(0.2)'),
     thoai=[dan(0.2, 'Ký danh nữ chưa tới một phần mười. Ít người, nên được cưng như trứng; có người còn dựa nhan sắc mà lọt vào mắt xanh của nội môn.')])
shot('s09', dai=4.0, **TVX(), nv=dict(n2=dict(ma='nu-ky-danh', mau=[0.7, 0.45, 0.55], hd=[dung([-6.1, 0.5], 15, p=dict(spine=[0, 0, 0.12], head=[0.1, 0, -0.15], handL=[0.2, 0.95, 0.1]), dao=dict(spine=[0, 0, 0.06, 1.2]))], nhin=NHIN_VL, bieucam=[[0.5, dict(happy=0.8, blink=1)], [0.9, dict(happy=0.8)]])),
     may=[cam('n2', goc=-25, xa=1.0, fov=30)], thoai=[noi('nkd', 'n2', 0.3, 'Sư huynh… trước kia Lưu sư huynh đâu có bắt bọn muội làm việc nặng, chỉ cần tối tối tới hầu hạ một chút thôi. Tối nay muội rủ các chị em cùng tới nhé?')])
shot('s10', dai=3.0, **TVX(), hu=[DAM(60, tam=[-7, 3.6])], nv=dict(tn2=dict(TN2, hd=[tt([-6.0, 1.3], 0, handR=[-0.1, 1.5, 0.3], fingR='palm')], bieucam_co=dict(aa=0.7)), tn3=dict(TN3, hd=[tt([-6.6, 1.5], 10, handR=[-0.1, 1.3, 0.5], fingR='chi')], bieucam_co=dict(angry=0.6, aa=0.6)),
     n1=dict(ma='nu-ky-danh', hd=[dung([-7.2, 1.0], 20, p=dict(handR=[-0.02, 1.02, 0.28], fingR='palm'))], bieucam_co=dict(aa=0.5))), **QC, may=[dict(t=0, vi=[-3.6, 1.6, 3.8], nhin=[-6.6, 1.2, 1.0], fov=46)], am=dict(nen=[['dam-dong', 0.55]]))
shot('s11', dai=2.4, **TVX(), hu=[GHE, dict(loai='song-khi', vi=[-5.0, 0, -1.6], huong=[0, 0, 1], tu=0.35)], nv=dict(vl=dict(VL_GHE(p=dict(spine=[0.15, 0, 0])), bieucam_co=dict(angry=1, aa=0.7))), may=[cam(goc=-15, xa=0.8, fov=30)],
     hk=dict(rung=[[0.35, 0.15]]), thoai=[noi('vl', 'vl', 0.3, 'Câm hết cho ta! Lộn xộn cái gì!', to=1.3)], am=dict(nen=[['dam-dong', 0.5]], sfx=[['gio-manh', 0.35, 0.3]]))
# ---------- C. chia việc trả thù ----------
CHI = lambda **k: dict(VL_GHE(p=dict(handR=[-0.2, 1.05, 0.5], fingR='chi')), bieucam_co=dict(angry=0.6), **k)
shot('s12', dai=3.4, **TVX(), hu=[GHE], nv=dict(vl=CHI(nhin=[[0, 'nv:a']]), a=KD('truong-ho', 0, hd=[dung([-6.3, 0.9], 160)], nhin=NHIN_VL, bieucam_co=dict(surprised=0.6))), may=[dict(t=0, kieu='ots', nv='vl', doi='a')],
     thoai=[noi('vl', 'vl', 0.3, 'Ngươi — gánh nước, mỗi ngày hai mươi chum! Không phục — đi tìm trưởng lão!')])
shot('s13', dai=2.6, **TVX(), nv=dict(a=KD('truong-ho', 0, hd=[dung([-6.3, 0.9], 160), dung([-6.3, 0.9], 160, t0=1.2, p=dict(head=[0.3, 0, 0]), dao=dict(head=[0.2, 0, 0, 3]))], nhin=NHIN_VL, bieucam=[[0, dict(sad=0.8, aa=0.5)], [1.2, dict(happy=0.6, sad=0.4)]])),
     may=[cam('a', goc=20, xa=0.9, fov=30)])
shot('s14', dai=3.6, **TVX(), nv=dict(b=KD('de-tu-hnp', 1, hd=[dung([-6.9, 1.1], 170), tt([-6.9, 1.1], 170, t0=2.0, spine=[-0.2, 0, 0.1], head=[-0.2, 0, 0])], nhin=NHIN_VL, bieucam=[[0.6, dict(surprised=1)], [2.0, dict(sad=1, blink=0.6)]])),
     may=[cam('b', goc=25, xa=1.1, fov=32)], thoai=[noi('vl', None, 0.1, 'Ngươi — giặt áo, mỗi ngày năm trăm cân. Nhớ: không phục — đi tìm trưởng lão!'), noi('kd3', 'b', None, 'Năm trăm cân… là áo cả phái cộng lại…', to=0.6)])
shot('s15', dai=2.4, **TVX(), nv=dict(c=KD('truong-ho', 2, hd=[dung([-7.2, 0.8], 170), dung([-7.2, 0.8], 10, t0=1.0, tu_huong=170, xoay=0.5)], nhin=[[1.0, [20, 5, 30]]], bieucam=[[0.2, dict(surprised=0.8)], [1.2, dict(sad=1)]])),
     may=[dict(t=0, vi=[-8.6, 1.6, -1.0], nhin=[-6.5, 1.4, 3.0], fov=44)], thoai=[noi('vl', None, 0.1, 'Ngươi — quét dọn. Cả Hằng Nhạc giao cho ngươi!')])
shot('s16', dai=3.4, **TVX(), hu=[GHE, DAM(40, tam=[-7.5, 4.2])], nv=dict(vl=CHI(nhin=[[0, 'nv:d']]), d=KD('de-tu-hnp', 3, hd=[dung([-6.5, 1.3], 160), tt([-6.5, 1.3], 160, t0=1.8, spine=[0.6, 0, 0], handR=[-0.05, 1.0, 0.25], fingR='palm')], bieucam=[[1.8, dict(sad=1, aa=1)]])),
     **QC, may=[dict(t=0, vi=[-3.4, 1.5, 2.4], nhin=[-5.8, 1.1, -0.2], fov=44)], thoai=[noi('vl', 'vl', 0.2, 'Ngươi — dọn nhà xí. Để ta thấy một con ruồi trong đó — thì ngươi ở luôn trong đó.')])
shot('s17', dai=4.0, **TVX(), nv=dict(e=KD('truong-ho', 1, hd=[dung([-6.6, 1.0], 160), dict(hd='nga', t0=2.6, vi=[-6.6, 1.0], huong=160, day=99)], nhin=NHIN_VL, bieucam=[[0.5, dict(surprised=0.8)], [2.2, dict(blink=1, aa=0.6)]]),
     f=KD('de-tu-hnp', 2, hd=[dung([-7.3, 1.3], 120), tt([-7.2, 1.2], 120, t0=2.8, spine=[0.4, 0, 0], handR=[-0.2, 0.8, 0.5], handL=[0.2, 0.8, 0.5])], bieucam=[[2.8, dict(surprised=1)]])),
     may=[dict(t=0, vi=[-4.6, 1.4, 3.2], nhin=[-6.8, 1.0, 1.0], fov=42)], hk=dict(va=[[3.0, 0.3]]), am=dict(sfx=[['cop', 3.0, 0.5]]),
     thoai=[noi('vl', None, 0.1, 'Ngươi — hái thuốc, mỗi ngày năm trăm cân. Dám lấy cỏ dại lừa ta — đánh gãy chân, đuổi khỏi phái! Nghe rõ cả chưa — không phục, đi tìm trưởng lão!')])
shot('s18', dai=3.4, **TVX(), hu=[DAM(50, tam=[-7.5, 4.2])], nv=dict(e=KD('truong-ho', 1, hd=[dict(hd='nam', vi=[-6.6, 1.5], huong=0, cao=0)]), f=KD('de-tu-hnp', 2, hd=[tt([-7.1, 1.1], 120, spine=[0.3, 0, 0])], nhin=[[0, 'nv:e']], bieucam_co=dict(sad=0.7))), **QC,
     may=[dict(t=0, vi=[-4.8, 1.6, 3.6], nhin=[-6.8, 0.6, 1.4], fov=44)], thoai=[dan(0.3, 'Năm trăm cân thảo dược — e là cả rừng núi Hằng Nhạc cũng không có ngần ấy.')])
shot('s19', dai=4.6, **TVX(), hu=[GHE, DAM(70, tam=[-7, 3.6])], nv=dict(vl=dict(VL_GHE(p=dict(handR=[-0.2, 1.05, 0.5], fingR='chi')), hd=[ngoi([-5.0, 0.7, -2.05], 0, p=dict(handR=[-0.3, 1.05, 0.5], fingR='chi')), ngoi([-5.0, 0.7, -2.05], -20, t0=0.9, p=dict(handR=[-0.1, 1.05, 0.55], fingR='chi')),
     ngoi([-5.0, 0.7, -2.05], 15, t0=1.8, p=dict(handR=[-0.35, 1.05, 0.45], fingR='chi')), ngoi([-5.0, 0.7, -2.05], -30, t0=2.7, p=dict(handR=[-0.05, 1.0, 0.55], fingR='chi')), ngoi([-5.0, 0.7, -2.05], 5, t0=3.6, p=dict(handR=[-0.25, 1.05, 0.5], fingR='chi'))], bieucam_co=dict(angry=0.6))), **QC,
     may=[dict(t=0, vi=[-3.6, 1.35, -0.3], nhin=[-5.6, 1.2, -1.6], fov=42)], thoai=[dan(0.3, 'Theo đúng trí nhớ, cậu chỉ từng khuôn mặt từng chế giễu mình.')])
# ---------- D. công khai đòi hối lộ ----------
shot('s20', dai=3.6, **TVX(), hu=[GHE], nv=dict(vl=dict(VL_GHE(p=dict(handR=[-0.05, 0.92, 0.3], fingR='cam')), bieucam_co=dict(angry=0.3), nhin=[[0, [0, 3, 4]]])), may=[cam(goc=-25, xa=0.8, fov=30)],
     thoai=[nghi(0.3, 'Việc này chúng làm không xong — ngoài đi tìm trưởng lão chẳng còn đường nào. Nhưng nếu trên kia vẫn không động tĩnh… Phải làm cho to hơn nữa — để cả phái biết, Vương Lâm ta nhận hối lộ!')])
shot('s21', dai=4.4, **TVX(), hu=[GHE], nv=dict(vl=CHI(nhin=[[0, 'nv:tl']]), tl=KD('de-tu-hnp', 0, hd=[dung([-5.6, 0.2], 170), dict(hd='quy', t0=3.2, vi=[-5.6, 0.2], huong=170, quy=0.01, p=dict(spine=[0.7, 0, 0]))], nhin=NHIN_VL, bieucam=[[0.5, dict(surprised=0.6)], [3.0, dict(happy=1)]])),
     may=TD('vl', 'tl'), thoai=[noi('vl', 'vl', 0.2, 'Ngươi số may. Việc đơn giản: thu lễ cho ta. Ghi sổ cho rõ — ai, ngày nào tháng nào, tặng ta thứ gì, mỗi tháng mang tới cho ta một lần. Tham một đồng — đuổi khỏi phái!'), noi('kd', 'tl', None, 'Đệ nhất định ghi không sai một chữ!', to=1.1)])
shot('s22', dai=3.0, **TVX(), hu=[DAM(70, tam=[-7, 3.6])], nv=dict(tn2=dict(TN2, hd=[dung([-6.0, 1.3], 10)], bieucam_co=dict(surprised=1, aa=1)), tn3=dict(TN3, hd=[dung([-6.6, 1.5], 10)], bieucam_co=dict(surprised=1, aa=0.9))), **QC,
     may=[dict(t=0, vi=[-4.0, 1.6, 4.4], nhin=[-6.8, 1.2, 1.2], fov=46)], thoai=[dan(0.2, 'Ngày trước họ Lưu còn giấu giếm chuyện này. Vương Lâm — thì công khai đòi hối lộ.')])
shot('s23', dai=3.6, **TVX(), hu=[GHE], nv=dict(a=KD('truong-ho', 0, hd=[di([-6.3, 0.9], [-5.3, -0.9], 0, 1.0), tt([-5.3, -0.9], 10, t0=1.0, spine=[0.4, 0, 0], handL=[0.1, 1.2, 0.4], handR=[-0.1, 1.2, 0.4], fingL='cam', fingR='cam')], cam=[['bua-vang', 'rightHand']], nhin=NHIN_VL, bieucam_co=dict(happy=0.9)), vl=dict(VL_GHE())),
     may=[dict(t=0, kieu='ots', nv='a', doi='vl')], thoai=[noi('kd', 'a', 1.0, 'Vương sư huynh — đây là chút lòng hiếu kính của tiểu nhân với lão nhân gia!', to=1.1)])
shot('s24', dai=3.0, **TVX(), hu=[GHE], nv=dict(vl=dict(VL_GHE(p=dict(handR=[-0.1, 0.9, 0.4], fingR='cam')), cam=[['bua-vang', 'rightHand', dict(den=1.2)]], bieucam_co=dict(relaxed=0.5)), a=KD('truong-ho', 0, hd=[dung([-5.3, -0.9], 10, 'chap')], bieucam=[[2.2, dict(happy=1, aa=0.5)]])),
     may=TD('vl', 'a'), thoai=[noi('vl', 'vl', 0.3, 'Vừa rồi giao ngươi việc gì?'), noi('kd', 'a', None, 'Gánh nước, mỗi ngày hai mươi chum ạ!'), noi('vl', 'vl', None, 'Mỗi ngày năm chum.')])
shot('s25', dai=3.0, **TVX(), hu=[DAM(70, tam=[-6.6, 2.6], r=2.8)], nv={f'x{i}': KD(['truong-ho', 'de-tu-hnp'][i % 2], i, hd=[tt([-7.2 + i * 0.6, 1.6 - (i % 2) * 0.4], 20, spine=[0.35, 0, 0], handR=[-0.05, 1.0, 0.25], handL=[0.05, 1.0, 0.25], fingR='cam', fingL='cam')], bieucam_co=dict(happy=0.5)) for i in range(4)},
     **QC, may=[dict(t=0, vi=[-4.2, 1.8, -0.6], nhin=[-6.6, 1.0, 2.2], fov=46)], am=dict(nen=[['dam-dong', 0.5]]))
shot('s26', dai=4.4, **TVX(), hu=[GHE, DAM(60, tam=[-7, 3.6])], nv=dict(vl=dict(ma=VL, hd=[ngoi([-5.0, 0.7, -2.05], 0), dung([-5.0, -1.95], 0, 'sau', t0=0.8, cao=0.25), tt([-5.0, -1.95], 0, t0=1.4, cao=0.25, handR=[-0.5, 1.2, 0.2], fingR='palm'), di([-5.0, -1.95], [-6.0, -2.5], 3.4, 4.2, cao=0.25)],
     bieucam_co=dict(angry=0.4))), **QC, may=[dict(t=0, vi=[-3.4, 1.0, 1.6], nhin=[-5.4, 1.5, -2.0], fov=44)], hk=dict(va=[[4.2, 0.2]]), am=dict(sfx=[['go-duc', 4.2, 0.5]]),
     thoai=[noi('vl', 'vl', 1.0, 'Giải tán. Muốn tặng lễ thì theo quy củ: ghi việc của mình và việc muốn đổi ra giấy, nộp cho người ta chỉ định. Mười ngày một lượt!')])
shot('s27', dai=3.4, **TVX(), hu=[DAM(40, tam=[-6, 3.6], r=3.6)], nv={f'y{i}': KD(['truong-ho', 'de-tu-hnp', 'nu-ky-danh'][i % 3], i, hd=[di([-7.5 + i * 0.7, 1.0 + (i % 2) * 0.6], [-2 + i * 0.9, 4.5], 0.3 * i, 3.4, chuky=0.7, p=dict(spine=[0.25, 0, 0]))], bieucam_co=dict(angry=0.6, sad=0.4)) for i in range(5)},
     **QC, may=[dict(t=0, vi=[-9.5, 1.8, 5.0], nhin=[-4.5, 1.0, 1.5], fov=46)], am=dict(nen=[['dam-dong', 0.25]]))
# ---------- E. tu luyện trong kho ----------
shot('s28', dai=4.0, boicanh='hnp-khu', gio='chieu', bc=dict(chum=False, nhaNam=False), nv=dict(vl=dict(ma=VL, hd=[di([-3.5, -1.6], [-8.5, -1.7], 0, 3.2), tt([-8.6, -1.9], 180, t0=3.2, handR=[-0.1, 1.1, 0.4], fingR='palm')])),
     may=[dict(t=0, vi=[-2.0, 1.6, 3.6], nhin=[-7.0, 1.2, -2.0], fov=44)], am=dict(sfx=[['go', 3.4, 0.3], ['go', 3.7, 0.3]]))
shot('s29', dai=3.6, **KHO(), hu=KHO_DO + [dict(loai='day-treo', a=[2.45, 1.0, 2.2], b=[0.35, 0.9, -0.3])], nv=dict(vl=dict(VLK(p=dict(handR=[-0.05, 0.82, 0.32], fingR='cam')), cam=[['hat-chau-so', 'rightHand', dict(pos=[0, 0.03, 0.02])]], nhin=[[0, 'nv:vl:tayP']], bieucam=[[2.4, dict(blink=1)]])),
     may=[dict(t=0, vi=[1.6, 1.4, 1.6], nhin=[0.0, 0.6, -0.4], fov=46)], hk=dict(fade_ra=0.4))
shot('s30', dai=4.4, **MC(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=4.4, tu_vung=[-5, 5, -5, 5], mau=[0.75, 0.85, 1])],
     may=[cam(goc=30, xa=1.6, cao=0.2, fov=38)], hk=dict(fade_vao=0.3), chu=[dict(text='Hai tháng', kieu='goc', tu=0.2, den=4.4)],
     thoai=[dan(0.2, 'Hai tháng làm quản sự — trừ mấy ngày đầu, cậu dồn hết vào tu luyện. Ai không xong việc, chỉ cần hừ mấy tiếng — tự khắc ngoan ngoãn dâng tiên phù.')])
shot('s30b', dai=2.4, **TVX(), hu=[GHE], nv=dict(vl=dict(ma=VL, hd=[dung([-5.3, -1.95], 0, 'sau', cao=0.25)], bieucam_co=dict(angry=0.6)), a=KD('truong-ho', 2, hd=[tt([-5.4, -0.9], 180 - 180, spine=[0.45, 0, 0], handL=[0.1, 1.1, 0.4], handR=[-0.1, 1.1, 0.4], fingL='cam', fingR='cam')], cam=[['bua-vang', 'rightHand']], bieucam_co=dict(sad=0.6))),
     may=[dict(t=0, vi=[-3.2, 1.4, 0.6], nhin=[-5.3, 1.3, -1.5], fov=42)], thoai=[noi('vl', 'vl', 0.3, 'Hừ!', to=1.0)])
shot('s31', dai=3.4, **KHO(), hu=KHO_DO, nv=dict(vl=dict(VLK(), bieucam=[[0, dict(blink=1)], [0.6, dict(blink=0, angry=0.3, sad=0.3)]])), may=[cam(goc=20, xa=0.8, fov=30)],
     thoai=[nghi(0.6, 'Đã tới mức này rồi… sao các sư bá trưởng lão vẫn chưa đổi người? Chẳng lẽ… phải quá đáng hơn nữa?')])
shot('s32', dai=5.0, boicanh='hnp-khu', gio='chieu', nv=dict(k1=KD('truong-ho', 0, hd=[di([2, 0.4], [8, 0.3], 0, 5.0, chuky=0.75)], cam=[['don-ganh', 'rightShoulder', dict(pos=[0, 0.05, 0], rot=[0, 1.5708, 0])]], nhin=[[0, 'nv:k2']]),
     k2=KD('de-tu-hnp', 1, hd=[di([1.2, -0.3], [7.2, -0.4], 0, 5.0, chuky=0.75)], nhin=[[0, 'nv:k1'], [2.5, [-6, 1.5, -3]]])), may=[dict(t=0, vi=[3.0, 1.5, 3.4], nhin=dict(nv='k1', bo='dau'), fov=40)],
     thoai=[noi('kd', 'k1', 0.3, 'Phế vật, vô sỉ…', to=0.6), noi('kd2', 'k2', None, 'Giờ còn có tên mới — Hắc Tâm Vương!', to=0.6), dan(None, 'So với Hoàng Thử Lang của họ Lưu — cảnh giới cao hơn hẳn một bậc.')])
# ---------- F. Ngưng Khí tầng hai ----------
shot('s33', dai=3.6, **MC(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), hu=[dict(loai='soi-khi', nv='vl', tu=0, soi=99, den=3.6), dict(loai='tho-nap', nv='vl', tu=0, den=3.6)],
     may=[cam(bo='nguc', goc=35, xa=1.4, fov=34)], thoai=[dan(0.2, 'Một năm trong mộng cảnh — linh khí gấp mấy lần trước. Tầng một đã tới cực hạn.')])
shot('s34', dai=3.6, **KHO(), hu=KHO_DO + [dict(loai='soi-khi', nv='vl', tu=0, soi=0.5, tat=1.6, den=2.4), dict(loai='soi-khi', nv='vl', tu=2.4, soi=2.6, den=3.6)], nv=dict(vl=dict(VLK(), bieucam=[[0, dict(blink=1, angry=0.5)], [1.8, dict(blink=1, sad=0.6)]])),
     may=[cam(goc=35, xa=1.2, fov=34)], hk=dict(toc=[0, 3.6, 0.5, 0.5]))
shot('s35', dai=5.6, **KHO(), hu=KHO_DO + [dict(loai='soi-khi', nv='vl', tu=0, soi=0.2, pha=2.2, den=5.6), dict(loai='tap-chat', nv='vl', tu=3.6, den=5.6)], nv=dict(vl=dict(VLK(), bieucam_co=dict(blink=1, angry=0.6))),
     cham=[[1.0, 4.6, 0.45]], may=[cam(bo='nguc', goc=40, xa=1.3, fov=34)], hk=dict(loe=[[2.2, 0.5]]), am=dict(sfx=[['tim', 0.2, 0.3, 2.0], ['keng', 2.2, 0.4], ['chuong-cao', 2.3, 0.4, 3.0]], nhac='huyen', nhac_to=0.4))
shot('s36', dai=3.0, **KHO(), hu=KHO_DO + [dict(loai='tap-chat', nv='vl', tu=0, den=3.0)], nv=dict(vl=dict(VLK(), mau=[0.35, 0.12, 0.1], khong_chop=True, bieucam=[[0, dict(blink=1)], [0.8, dict(blink=0, happy=0.6)]])), may=[cam(goc=20, xa=0.75, fov=30)],
     thoai=[nghi(1.2, 'Tầng hai!')])
shot('s37', dai=4.0, boicanh='suoi-nui', gio='sang-suong', nv=dict(vl=dict(ma=VL, hd=[dict(hd='mu-nuoc', vi=[-1.0, 3.2], huong=180, chuky=1.2)], bieucam_co=dict(relaxed=0.4))), hu=[dict(loai='loe-dau', nv='vl', tu=1.8, dai=0.6)],
     may=[dict(t=0, vi=[-0.4, 0.6, 2.3], nhin=[-1.0, 0.6, 3.0], fov=40)], thoai=[noi('vl', 'vl', 2.2, '…như người khác hẳn.', to=0.6)], am=dict(nen=[['suoi', 0.3], ['chim', 0.15]]))
shot('s38', dai=4.6, boicanh='suoi-nui', gio='sang-suong', nv=dict(vl=dict(ma=VL, hd=[dung([-0.6, 2.6], 120, p=dict(handR=[-0.05, 1.2, 0.2], fingR='cam', head=[0.1, 0, 0]))], bieucam_co=dict(angry=0.4, sad=0.3))), may=[cam(goc=-25, xa=1.0, fov=32)],
     thoai=[nghi(0.3, 'Trong sách chỉ còn khẩu quyết tầng ba. Muốn xin phần sau, phải tới Tôn Đại Trụ. Lão mà biết ta đã lên tầng hai — thế nào cũng hỏi vì sao. Giải thích không xong — rước hoạ vào thân.')])
LAN9 = [[i * 0.4 + 0.1, i * 0.4 + 0.35] for i in range(9)]
shot('s39', dai=3.6, **MC(), nv=dict(vl=dict(ma=VL, hd=[tt([0, 0], 0, handR=[-0.1, 1.25, 0.5], fingR='sword')], nhin=[[0, [0, 0.4, 1.5]]])), hu=[dict(loai='dan-luc', vat='ho-lo', vi=[0, 0, 1.5], lan=LAN9, cao=0.4)],
     may=[dict(t=0, vi=[2.3, 1.4, 1.8], nhin=[0, 0.8, 0.8], fov=42)], chu=[dict(text='9/10', kieu='goc', tu=0.2, den=3.6)], thoai=[dan(0.2, 'Một năm rưỡi trong mộng — dẫn lực thuật giờ mười lần đã thành tám chín.')])
shot('s40', dai=5.6, **TVX(), hu=[dict(loai='dan-luc', vat='tang-da', vi=[-3.0, 0, 1.2], tu=0.6, len=1.6, cao=0.35, roi=4.3), dict(loai='bui-no', vi=[-3.0, 0, 1.2], tu=4.5, co=1.0), dict(loai='bui-no', vi=[-3.0, 0, 1.2], tu=1.2, co=0.4), dict(loai='ban-tay-khi', nv='vl', dich='da', tu=0.5, chop=1.0, tan=4.5)],
     nv=dict(vl=dict(ma=VL, hd=[dung([-6.4, 0.6], 60), tt([-6.4, 0.6], 60, t0=0.4, handR=[-0.1, 1.3, 0.55], fingR='sword', handL=[0.2, 0.95, 0.1], fingL='fist')], nhin=[[0, [-3.0, 0.6, 1.2]]], bieucam=[[0.6, dict(angry=0.7)], [3.0, dict(angry=1, aa=0.4)]])),
     cham=[[1.6, 4.6, 0.5]], may=[dict(t=0, vi=[-0.2, 1.3, 3.8], nhin=[-4.2, 0.8, 0.8], fov=46)], hk=dict(va=[[4.5, 0.5]], rung=[[4.5, 0.25]]), am=dict(sfx=[['go-duc', 1.2, 0.4], ['no', 4.5, 0.7]]))
S[-1]['hu'] = [h for h in S[-1]['hu'] if h['loai'] != 'ban-tay-khi']
# ---------- G. tuyết ----------
shot('s41', dai=4.0, boicanh='chinh-vien', gio='sang', hu=[dict(loai='co-phuon', vi=[x, 0, -3.0], mau=0xb02a1a) for x in (-4, 4)] + [DAM(40, tam=[0, 3.0], r=3)], **QC, may=[dict(t=0, vi=[8, 3.5, 9], nhin=[0, 1, -2], fov=48)], hk=dict(loc='sepia(0.2)'),
     chu=[dict(text='Mùa đông', kieu='goc', tu=0.2, den=4.0)], thoai=[dan(0.2, 'Vào đông, cả phái lo chuẩn bị tỉ thí nội môn cuối năm. Năm nay lại đúng dịp đại tái ký danh mười năm một lần — ba người đứng đầu được làm đồng tử nội môn.')])
shot('s42', dai=3.0, **DONG(), hu=[TUYET(manh=0.6)], nv=dict(vl=dict(ma=VL, hd=[dung([-5.3, -1.95], 0, 'sau', cao=0.25), dung([-5.3, -1.95], 0, 'sau', t0=1.6, cao=0.25, p=dict(head=[0, 0.3, 0.1]))], bieucam_co=dict(sad=0.4))), may=[cam(goc=-20, xa=0.8, fov=30)],
     thoai=[nghi(0.3, 'Tỉ thí nội môn… ta không đi. Có thời gian đó, vào mộng cảnh tu luyện còn hơn.')])
shot('s43', dai=5.0, **DONG(), hu=[TUYET(manh=1.2)], may=[dict(t=0, vi=[-1.0, 9.0, 8.0], nhin=[-4.0, 7.0, -6.0], fov=50, den=dict(vi=[-0.5, 3.0, 4.0], nhin=[-5.0, 1.0, -1.0]), em='mem')], thoai=[dan(1.0, 'Nghìn dặm băng phong, vạn dặm tuyết bay.', to=0.8)], am=dict(nen=[['gio', 0.35]]))
shot('s44', dai=6.0, **DONG(), hu=[TUYET(manh=1.2, dat='vl', r=1.3)], nv=dict(vl=dict(ma=VL, hd=[dung([-4.5, 1.6], 30, p=dict(head=[-0.45, 0, 0]))], bieucam_co=dict(relaxed=0.6))), cham=[[1.0, 5.0, 0.5]],
     may=[dict(t=0, vi=[-0.6, 1.15, 4.0], nhin=[-4.5, 1.3, 1.6], fov=42)], thoai=[dan(3.6, 'Dẫn lực thuật — giờ đã tuỳ tâm mà động.')], am=dict(nen=[['gio', 0.25]], sfx=[['chuong-cao', 1.0, 0.1, 4.0]], nhac='huyen', nhac_to=0.35))
shot('s45', dai=3.4, **DONG(), hu=[TUYET(manh=1.0, dat='vl', r=1.3)], nv=dict(vl=dict(ma=VL, hd=[dung([-4.5, 1.6], 30), dung([-4.5, 1.6], -60, t0=0.8, tu_huong=30, xoay=0.8)], nhin=[[0.8, [-40, 3, -10]]], bieucam=[[1.6, dict(sad=0.5, relaxed=0.3)]])), may=[cam(goc=-40, xa=0.85, fov=30)],
     thoai=[nghi(1.2, 'Mùa này năm nào… ở nhà cũng đã nhóm lò sưởi.')])
NHA = dict(boicanh='trong-nha', gio='chieu', bc={'cuaSang': '#e8eef8', 'den': True, 'tuongTruoc': True})
shot('s46', dai=5.6, **NHA, hu=[dict(loai='vat', ten='lo-suoi', vi=[0.3, 0, 0.4]), dict(loai='ghe', vi=[1.0, 0, 0.8], huong=-90, cao=0.3), dict(loai='chum', vi=[2.0, 0, -1.9], co=0.5)],
     nv=dict(be=dict(ma='vuong-lam-15t-ao-xam', co=0.82, hd=[ngoi([-0.5, 0.3, 0.9], 90, p=dict(handR=[-0.1, 0.62, 0.3], handL=[0.1, 0.62, 0.3], fingR='cam', fingL='cam')), di([-0.5, 0.9], [0.6, 1.2], 2.2, 3.2), ngoi([0.6, 0.3, 1.25], 60, t0=3.2, p=dict(handR=[-0.1, 0.55, 0.3], fingR='cam'))],
     cam=[['sach', 'leftHand', dict(den=2.2)]], nhin=[[0, 'nv:be:tayT'], [2.2, 'nv:cha:tayP']], bieucam_co=dict(happy=0.6)),
     cha=dict(ma='cha', hd=[ngoi([1.0, 0.3, 0.8], -90, p=dict(handR=[-0.1, 0.55, 0.35], handL=[0.1, 0.55, 0.3], fingR='cam', fingL='cam', spine=[0.35, 0, 0]))], cam=[['tuong-go', 'leftHand', dict(scale=0.4)]], nhin=[[0, 'nv:cha:tayT'], [3.4, 'nv:be']], bieucam=[[3.4, dict(happy=0.9)]]),
     me=dict(ma='me', hd=[dung([1.8, -1.5], 150, p=dict(spine=[0.35, 0, 0], handR=[-0.1, 0.8, 0.4], handL=[0.1, 0.8, 0.4]))], nhin=[[0, [2.0, 0.3, -1.9]], [4.2, 'nv:be']], bieucam=[[4.2, dict(happy=0.8)]])),
     may=[dict(t=0, vi=[-1.4, 1.5, 2.2], nhin=[0.5, 0.7, 0.4], fov=46)], hk=dict(loc='sepia(0.3) saturate(1.2) brightness(1.05)', vignette=0.3, fade_vao=0.4), am=dict(nhac='em', nhac_to=0.35, sfx=[['tach', 0.5, 0.15], ['tach', 2.0, 0.12], ['tach', 4.0, 0.15]]))
shot('s47', dai=3.0, **NHA, hu=[dict(loai='vat', ten='lo-suoi', vi=[0.3, 0, 0.4])] + [dict(loai='vat', ten='quay-go', vi=[-0.75 + i * 0.12, 0, -0.55 + (i % 2) * 0.08]) for i in range(3)], nv=dict(be=dict(ma='vuong-lam-15t-ao-xam', co=0.82, hd=[dict(hd='quy', vi=[-0.8, -0.2], huong=180, quy=0.3, p=dict(spine=[0.6, 0, 0], handR=[-0.05, 0.3, 0.45], fingR='cam'))], bieucam_co=dict(happy=1))),
     may=[dict(t=0, vi=[-0.2, 0.7, 0.4], nhin=[-0.75, 0.15, -0.55], fov=40)], hk=dict(loc='sepia(0.3) saturate(1.2)', vignette=0.3), am=dict(sfx=[['cuoi-xa', 0.5, 0.2, 2.0]]))
shot('s48', dai=4.0, **DONG(), hu=[TUYET(manh=1.0, dat='vl', r=1.3)], nv=dict(vl=dict(ma=VL, hd=[dung([-4.5, 1.6], -60)], khong_chop=True, bieucam=[[0, dict(sad=0.4)], [0.8, dict(blink=1)], [1.8, dict(blink=0, relaxed=0.5)]])), may=[cam(goc=-20, xa=0.75, fov=30)],
     thoai=[nghi(1.8, 'Người tu tiên phải chặt đứt trần duyên… Ta không vô tình được. Không chặt được. Vậy thì — giấu thật sâu trong lòng.')])
# ---------- H. kết: Vương Hạo ----------
shot('s49', dai=3.0, **DONG(), hu=[TUYET(manh=0.8, dat='vl', r=1.3), dict(loai='than-thuc', nv='vl', tu=0.3)], nv=dict(vl=dict(ma=VL, hd=[dung([-4.5, 1.6], 60, p=dict(head=[0, 0, 0.2]))]), vh=dict(ma=VH, hd=[di([9, 0.4], [5, 0.4], 0, 3.0, chuky=0.6)])),
     may=[dict(t=0, vi=[-6.5, 2.2, 4.6], nhin=[0, 1.0, 0.5], fov=48)], thoai=[dan(0.3, 'Tới tầng hai, cậu có thần thức — bản năng của tiên nhân.'), nghi(None, 'Vương Hạo?')])
shot('s50', dai=3.6, **DONG(), hu=[TUYET(manh=0.8)], nv=dict(vh=dict(ma=VH, hd=[di([0.5, 0.6], [-3.0, 1.2], 0, 1.6, chuky=0.55), tt([-3.0, 1.2], -100, t0=1.6, handR=[-0.05, 1.02, 0.3], handL=[0.05, 1.02, 0.3], fingR='palm', fingL='palm')], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.6, happy=0.3)), vl=dict(ma=VL, hd=[dung([-4.5, 1.6], 60)])),
     may=[dict(t=0, kieu='can', nv='vh', doi='vl')], thoai=[noi('vh', 'vh', 1.4, 'Anh Thiết Trụ, anh không lạnh à? Mặc phong phanh thế còn đứng giữa trời tuyết!')])
VH0 = lambda **k: dict(ma=VH, hd=[dung([-3.0, 1.2], -100, **k)], nhin=[[0, 'nv:vl']]); VL0 = lambda **k: dict(ma=VL, hd=[dung([-4.5, 1.6], 70, **k)], nhin=[[0, 'nv:vh']])
shot('s51', dai=3.4, **DONG(), hu=[TUYET(manh=0.7)], nv=dict(vl=dict(VL0(), bieucam_co=dict(happy=0.6)), vh=VH0()), may=TD('vl', 'vh'),
     thoai=[noi('vl', 'vl', 0.2, 'Ta bấm đốt ngón tay tính ra ngươi sắp tới — nên chịu lạnh ra đón đấy.'), dan(None, 'Cậu không thấy lạnh thật. Từ khi lên tầng hai, thân thể mạnh hơn trước rất nhiều.', to=0.7)])
shot('s52', dai=3.6, **DONG(), hu=[TUYET(manh=0.7)], nv=dict(vh=dict(VH0(), bieucam_co=dict(happy=0.8)), vl=VL0()), may=TD('vh', 'vl', mo='can'), thoai=[noi('vh', 'vh', 0.3, 'Anh Thiết Trụ… sao em thấy anh khác mấy tháng trước thế nhỉ?')])
shot('s53', dai=3.4, **DONG(), hu=[TUYET(manh=0.7)], nv=dict(vl=dict(VL0(), bieucam_co=dict(happy=0.7)), vh=VH0()), may=TD('vl', 'vh'), thoai=[noi('vl', 'vl', 0.2, 'Đương nhiên. Giờ ta Ngưng Khí tầng hai rồi — là tiên nhân đấy!')])
shot('s54', dai=3.6, **DONG(), hu=[TUYET(manh=0.7)], nv=dict(vh=dict(ma=VH, hd=[tt([-3.0, 1.2], -100, handR=[-0.35, 1.2, 0.3], fingR='palm'), di([-3.0, 1.2], [-6.0, -1.4], 1.6, 3.6)], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.3, happy=0.5)), vl=VL0()), may=[dict(t=0, kieu='hai-nguoi', nv='vh', doi='vl')],
     thoai=[noi('vh', 'vh', 0.2, 'Thôi đi! Tư chất hai ta ngang nhau — em có Đoạt Linh Đan đỡ còn chưa tới tầng một. Anh á? Thôi!')])
shot('s55', dai=3.0, **DONG(), hu=[TUYET(manh=0.7)], nv=dict(vl=dict(ma=VL, hd=[dung([-4.5, 1.6], -40)], nhin=[[0, [-6.0, 1.4, -1.4]]], bieucam_co=dict(happy=0.5))), may=[cam(goc=-25, xa=0.8, fov=30)],
     thoai=[nghi(0.3, 'Nói thật — người ta lại không tin. Nói dối che đậy — có khi lại bị nghi. Ta với Vương Hạo… chưa thân tới mức đó.')])
PV = lambda **bc: dict(boicanh='phong-luu', gio='chieu', bc={'cuaMo': False, 'riu': False, **bc})
BAT = [dict(loai='vat', ten='bat', vi=[0.15, 0.79, -1.4]), dict(loai='vat', ten='bat', vi=[0.55, 0.79, -1.35]), dict(loai='vat', ten='lo-suoi', vi=[1.6, 0, -1.6], co=0.5), dict(loai='suong', vi=[0.15, 0.82, -1.4], tu=0)]
shot('s56', dai=3.6, **PV(), hu=BAT, nv=dict(vl=dict(ma=VL, hd=[ngoi([0.2, 0.45, -0.75], 180, p=dict(handR=[-0.05, 0.85, 0.35], fingR='cam'))], nhin=[[0, 'nv:vh']]), vh=dict(ma=VH, hd=[ngoi([0.6, 0.45, -0.75], 180, p=dict(handR=[-0.05, 0.98, 0.17], fingR='cam'))], bieucam_co=dict(happy=0.5))),
     may=TD('vl', 'vh'), thoai=[noi('vl', 'vl', 0.3, 'Hôm nay sao rảnh tới chỗ ta? Đan phòng hết bận rồi à?')])
shot('s57', dai=3.6, **PV(), hu=BAT + [dict(loai='vat', ten='tui', vi=[0.4, 0.8, -1.3], tu=1.2)], nv=dict(vh=dict(ma=VH, hd=[ngoi([0.6, 0.45, -0.75], 180, p=dict(handR=[-0.1, 0.85, 0.45], fingR='cam', spine=[0.2, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.5)),
     vl=dict(ma=VL, hd=[ngoi([0.2, 0.45, -0.75], 180)], nhin=[[0, 'nv:vh']], bieucam_co=dict(happy=0.4))), may=TD('vh', 'vl', mo='can'),
     thoai=[noi('vh', 'vh', 0.2, 'Mấy tháng nay anh không lên đan phòng lĩnh đồ. Phần của anh em giữ hết — hôm nay mang tới.')])
shot('s58', dai=5.6, **PV(), hu=BAT + [dict(loai='vat', ten='tui', vi=[0.4, 0.8, -1.3])], nv=dict(vh=dict(ma=VH, hd=[ngoi([0.6, 0.45, -0.75], 180), ngoi([0.5, 0.45, -0.75], 200, t0=1.5, p=dict(spine=[0.15, 0, 0.15], handR=[-0.05, 0.98, 0.3], fingR='palm'))], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.6)], [1.5, dict(happy=0.4, sad=0.3)]]),
     vl=dict(ma=VL, hd=[ngoi([0.2, 0.45, -0.75], 180, p=dict(handR=[-0.05, 0.98, 0.17], fingR='cam'))], cam=[['bat', 'rightHand']], nhin=[[0, 'nv:vh']], bieucam=[[4.6, dict(surprised=0.5, happy=0.3)]])),
     may=[dict(t=0, vi=[0.4, 1.35, 0.6], nhin=[0.4, 1.15, -0.75], fov=36, den=dict(fov=33.8))], chu=[dict(text='Tập sau: Tuyết thuỷ', kieu='giua', tu=4.6, den=5.6)], hk=dict(fade_ra=0.4),
     thoai=[noi('vh', 'vh', 0.2, 'Anh Thiết Trụ… nghe nói mấy tháng nay anh ở Tạp Vụ Xứ sung sướng lắm?'), noi('vl', 'vl', None, 'Vương Hạo, có gì cứ nói thẳng. Giúp được — ta nhất định giúp.'),
            noi('vh', 'vh', None, 'Em biết chỗ anh có nhiều tiên phù thăm nhà lắm — anh… cho em mượn ít được không?', to=0.8)], am=dict(sfx=[['trong', 5.0, 0.5]]))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-15', tieu_de='Tiên Nghịch — Tập 15: Hắc Tâm Vương', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
