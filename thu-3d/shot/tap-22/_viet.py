# Sinh shot Tập 22 "Độc rết" (Chương 43–45) theo kich-ban/tap-22.md. Chạy: python shot/tap-22/_viet.py
# Bối cảnh: 'chinh-vien' (rết nằm PHẢI, đầu (5.2,1.3,-1)) · hồi ức sepia: 'suoi-nui', 'rung' tuyết, 'trong-nha', 'nha-vuong' mưa · 'chinh-vien' chạng vạng (đan phòng (6.6,·,-1), cửa hông)
#           'hnp-khu' đêm = khách phòng Huyền Đạo Tông (B51: sân trước dãy phòng ký danh x 6..16, z −4; đèn lồng; đám đông vây vòng quanh Lý Sơn ở (10, 0))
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
VL, VH, TAM, LS, TH2 = 'vuong-lam-20t-ao-do', 'vuong-hao-20t', 'tam-su-huynh', 'ly-son', 'ton-hao'
DA_NGAY = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
QT = lambda gio='chieu': dict(boicanh='chinh-vien', gio=gio, dienanh=DA_NGAY)
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
RET = dict(loai='ret', duong=[[0, 2.6, 0.6, 1.6], [1, 2.6, 0.6, 1.6]], than=[0.15, 0, 1], co=1.2, dot=48, nam=0)  # rết nằm giữa sân, đầu ở (2.6, ·, 1.6) quay về chính điện, thân kéo ra cổng
RET_DAU = [2.6, 0.9, 1.6]
SEPIA = dict(loc='sepia(0.6) brightness(1.02)', vignette=0.35, fade_vao=0.25, fade_ra=0.25)
BE = lambda **k: dict(ma='vuong-lam-15t-ao-xam', co=0.8, **k)
KP = dict(boicanh='hnp-khu', gio='dem', bc=dict(nhaNam=False))
LS_VI = [10.0, 0.6]
VONG = dict(loai='dam-nguoi', tam=[10.0, 0.9], n=40, r=2.6, dx=1.3, dz=0.9, huong=0)
QC = dict(quan_chung=10, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14], [0.5, 0.2, 0.62]])
DEN = [dict(loai='den-long', vi=[x, 2.3, -2.2]) for x in (7.5, 10.9, 14.3)]
LS0 = lambda **k: dict(ma=LS, hd=[dung(LS_VI, 0, **k)])
VL_KP = [11.6, 2.6]
VLK = lambda **k: dict(ma=VL, hd=[dung(VL_KP, -150, **k)], cam=CU_PHU)

shot('s01', dai=3.0, **QT('trua'), hu=[RET, dict(loai='khi-den', a=[2.6, 0.7, 1.0], b=[1.6, 0.1, 0.2], tu=0.2, den=3, hut=1.6)], may=[dict(t=0, vi=[-1.4, 1.5, -1.4], nhin=[1.8, 0.6, 0.6], fov=46)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Trác đẩy cho Vương Lâm việc cho con rết trăm trượng ăn — cả phái cười nhạo. Con rết phun một sợi khí đen, làm thú sống tan thành máu.')])
shot('s02', dai=2.6, **QT(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 22: Độc rết', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
shot('s03', dai=3.4, **QT(), hu=[RET], nv=dict(vl=dict(ma=VL, hd=[dung([-3.6, 0.7], 80)], cam=CU_PHU, nhin=[[0, RET_DAU]])), may=[cam(goc=-25, xa=0.8, fov=28)], thoai=[nghi(0.3, 'Con rết dài trăm trượng… độc trong người nó — chắc tới mức kinh người.')])
# ---------- hồi ức ----------
shot('s04', dai=4.6, boicanh='suoi-nui', gio='chieu', nv=dict(a=dict(ma='dan-lang-1', co=0.7, hd=[tt([-1.6, 2.6], 180, spine=[0.7, 0, 0], handR=[-0.1, 0.25, 0.4], fingR='cam')], bieucam_co=dict(happy=0.8)), b=dict(ma='dan-lang-2', co=0.7, hd=[dung([-0.8, 2.9], -120)], bieucam_co=dict(happy=0.6))),
     hu=[dict(loai='thu', ten='ga', vi=[-1.2, 0, 3.6], huong=180)], may=[dict(t=0, vi=[-0.2, 1.2, 5.0], nhin=[-1.2, 0.5, 2.6], fov=42)], hk=SEPIA,
     thoai=[dan(0.2, 'Trẻ con trong làng hay lật đá bắt rết con chơi, bắt cho gà ăn. Bị cắn thì sưng đỏ, rửa nước mấy bận, nằm nhà vài hôm — là khỏi.')], am=dict(nen=[['suoi', 0.25]]))
shot('s05', dai=5.0, boicanh='rung', gio='may-xam', bc=dict(tuyet=True), hu=[dict(loai='tuyet', manh=1.0)], nv=dict(cha=dict(ma='cha', co=0.97, hd=[tt([0.4, 0.2], 90, handR=[-0.1, 1.5, 0.3], handL=[0.1, 1.45, 0.3], fingR='fist', fingL='fist'), tt([0.4, 0.2], 90, t0=0.5, handR=[-0.1, 0.8, 0.6], handL=[0.1, 0.8, 0.6]), tt([0.4, 0.2], 90, t0=2.8, spine=[0.5, 0, 0], handR=[-0.05, 1.0, 0.25], fingR='fist')],
     cam=[['riu', 'rightHand', dict(rot=[1.5708, 0, 0], den=2.8)]], bieucam=[[2.8, dict(sad=0.8, aa=0.6)]])), may=[dict(t=0, vi=[-1.6, 1.4, 2.6], nhin=[0.6, 1.0, 0.2], fov=44)], hk=SEPIA, am=dict(nen=[['gio', 0.4]], sfx=[['go-duc', 0.6, 0.3], ['go-duc', 1.6, 0.3]]),
     thoai=[dan(0.2, 'Năm xưa nhà còn nghèo, cha cậu không có tiền mua gỗ, phải tự lên núi đốn. Trên núi hàn khí nặng — cha bị phong hàn nhập thể, suýt mất mạng.')])
BUONG = dict(boicanh='trong-nha', gio='dem', bc={'cuaSang': '#2a3048', 'den': True, 'tuongTruoc': True})
shot('s06', dai=4.0, **BUONG, nv=dict(cha=dict(ma='cha', hd=[dict(hd='nam', vi=[-0.9, -0.35], huong=0, cao=0.48)], bieucam_co=dict(sad=0.7, blink=0.5)), tl=dict(ma='dan-lang-1', hd=[tt([0.2, -0.9], -90, handR=[-0.2, 0.9, 0.35], fingR='chi')], tam=dict(cloth=[0.4, 0.35, 0.3], hair=[0.85, 0.85, 0.85])),
     me=dict(ma='me', hd=[dung([0.3, 0.4], -120, 'chap')], bieucam_co=dict(sad=0.7)), be=BE(hd=[dung([1.2, 1.6], -140)])), hu=[dict(loai='vat', ten='tui', vi=[0.0, 0.52, -0.9])], may=[dict(t=0, vi=[1.6, 1.5, 1.8], nhin=[-0.4, 0.8, -0.6], fov=46)], hk=SEPIA,
     thoai=[noi('gia', 'tl', 0.6, 'Trong thang thuốc — phải có con rết.')])
shot('s07', dai=4.6, boicanh='nha-vuong', gio='may-xam', hu=[dict(loai='mua', tu=0, den=4.6)], nv=dict(cha=dict(ma='cha', hd=[ngoi([0.6, 0.45, -2.2], 180, p=dict(handR=[-0.15, 0.5, 0.25], handL=[0.15, 0.5, 0.25], spine=[0.3, 0, 0]))], cam=[['tau', 'leftHand']], bieucam_co=dict(sad=0.6, angry=0.3))),
     may=[dict(t=0, vi=[1.6, 1.2, 0.2], nhin=[0.6, 0.8, -2.2], fov=40)], hk=SEPIA, am=dict(nen=[['gio', 0.2]]), thoai=[dan(0.2, 'Cha khỏi bệnh, nhưng để lại bệnh căn — mỗi lần trời mưa, đau khắp người. Thầy lang bảo: độc rết làm dịu được.')])
S[-1]['hu'].append(dict(loai='ghe', vi=[0.6, 0, -2.2], huong=180))
shot('s08', dai=4.0, boicanh='nha-vuong', gio='chieu', nv=dict(be=BE(hd=[di([4, 1.5], [1.2, -1.6], 0, 1.8), tt([1.2, -1.6], -140, t0=1.8, handR=[-0.05, 0.75, 0.3], fingR='cam')], cam=[['gay', 'rightHand', dict(scale=0.3)]], bieucam_co=dict(happy=0.8)),
     cha=dict(ma='cha', hd=[ngoi([0.6, 0.45, -2.2], 30), ngoi([0.6, 0.45, -2.2], 30, t0=2.4, p=dict(handR=[0.3, 1.05, 0.5], fingR='palm'))], bieucam=[[2.4, dict(happy=0.8)]])), hu=[dict(loai='ghe', vi=[0.6, 0, -2.2], huong=30)],
     may=[dict(t=0, vi=[3.0, 1.3, 1.0], nhin=[1.0, 0.8, -1.8], fov=44)], hk=SEPIA, thoai=[dan(0.2, 'Vì chuyện ấy, cậu không ít lần đi bắt rết cho cha.')])
shot('s09', dai=3.6, **QT(), hu=[RET], nv=dict(vl=dict(ma=VL, hd=[dung([-3.6, 0.7], 80, p=dict(handR=[-0.05, 1.25, 0.2], fingR='cam'))], cam=CU_PHU, nhin=[[0, RET_DAU]], bieucam=[[1.6, dict(happy=0.4)]])), may=[cam(goc=-25, xa=0.8, fov=28)],
     thoai=[nghi(0.3, 'Rết nhỏ mà độc đã chữa được bệnh… con rết to thế này — độc của nó chắc hiệu nghiệm hơn nhiều. Biết đâu trị dứt được bệnh căn bao năm của cha.')])
shot('s10', dai=3.4, **QT(), hu=[RET], nv=dict(vl=dict(ma=VL, hd=[dung([-3.6, 0.7], 80)], cam=CU_PHU)), may=[dict(t=0, vi=[-7.5, 1.2, 4.6], nhin=[3.0, 2.0, -0.6], fov=54)], thoai=[nghi(0.3, 'Nhưng nó to quá… ta so với nó chẳng đáng là gì. Lấy độc không được — còn bị thương.')])
shot('s11', dai=4.0, boicanh='nha-vuong', gio='chieu', nv=dict(ba=dict(ma='dan-lang-2', hd=[ngoi([-1.0, 0.35, 0.6], 90, p=dict(handR=[-0.05, 0.6, 0.4], handL=[0.05, 0.6, 0.4], spine=[0.4, 0, 0]), dao=dict(handR=[0, 0.08, 0, 2]))], tam=dict(cloth=[0.4, 0.38, 0.35], hair=[0.85, 0.85, 0.85]))),
     hu=[dict(loai='ghe', vi=[-1.0, 0, 0.6], cao=0.35, huong=90), dict(loai='vat', ten='bat', vi=[-0.5, 0.0, 0.6], co=2.0)], may=[dict(t=0, vi=[0.6, 1.0, 1.6], nhin=[-0.7, 0.5, 0.6], fov=40)], hk=SEPIA,
     thoai=[nghi(0.2, 'Phải rồi — ở làng có một bài thuốc dân gian người già truyền lại: nấu mấy vị thảo dược, vo thành viên, cho rết ăn — rết sẽ nhả độc ra.')])
shot('s12', dai=2.6, **QT(), hu=[RET], nv=dict(vl=dict(ma=VL, hd=[dung([-3.6, 0.7], 80), dung([-3.6, 0.7], -100, t0=0.6, tu_huong=80, xoay=0.5), di([-3.6, 0.7], [-7, 1.2], 1.2, 2.6)], cam=CU_PHU)), may=[cam(goc=20, xa=1.2, fov=32)],
     thoai=[nghi(0.2, 'Chỗ đủ thảo dược nhất phái — là đan phòng. Cũng nhân dịp… bốn năm chưa gặp Vương Hạo.')])
# ---------- Vương Hạo ----------
DP = QT('chang-vang')
shot('s13', dai=3.6, **DP, nv=dict(vh=dict(ma=VH, hd=[di([7.6, 1.6], [6.0, 1.9], 0, 1.2), tt([6.0, 1.9], -100, t0=1.2, handR=[-0.02, 1.25, 0.18], fingR='chi', handL=[0.4, 1.1, 0.3], fingL='palm')], bieucam_co=dict(happy=0.4)), vl=dict(ma=VL, hd=[dung([4.0, 2.6], 80)], cam=CU_PHU)),
     may=[dict(t=0, vi=[3.2, 1.6, 4.6], nhin=[6.2, 1.3, 1.2], fov=44)], am=dict(nen=[['lua', 0.15]]))
shot('s14', dai=3.0, **DP, nv=dict(tam=dict(ma=TAM, hd=[tt([9.0, -1.0], -90, handR=[-0.2, 1.0, 0.5], fingR='cam', spine=[0.2, 0, 0]), tt([9.0, -1.0], -90, t0=1.2, handR=[-0.3, 1.1, 0.6], fingR='palm')], bieucam_co=dict(angry=0.3))),
     hu=[dict(loai='vat', ten='lo-suoi', vi=[8.2, 0, -1.0], co=1.4)], may=[dict(t=0, vi=[7.0, 1.6, 0.4], nhin=[8.6, 1.1, -1.0], fov=44)], hk=dict(loc='saturate(0.5) hue-rotate(180deg) brightness(0.8)', vignette=0.4))
shot('s15', dai=3.6, **DP, nv=dict(vh=dict(ma=VH, hd=[di([6.0, 1.9], [-2.0, 3.6], 0.3, 3.0, chuky=0.45)]), vl=dict(ma=VL, hd=[dung([4.0, 2.6], 80), di([4.3, 2.8], [-1.4, 3.9], 0.5, 3.2, chuky=0.45)], cam=CU_PHU)), may=[dict(t=0, vi=[1.5, 1.6, 7.0], nhin=[1.5, 1.2, 3.0], fov=50, den=dict(nhin=[-1.0, 1.2, 3.4]))])
VH0 = lambda **k: dict(ma=VH, hd=[dung([-2.0, 3.6], 80, **k)], nhin=[[0, 'nv:vl']])
VL0 = lambda **k: dict(ma=VL, hd=[dung([-1.2, 3.7], -100, **k)], cam=CU_PHU, nhin=[[0, 'nv:vh']])
shot('s16', dai=4.0, **DP, nv=dict(vh=dict(VH0(), bieucam_co=dict(happy=0.8)), vl=VL0()), may=TD('vh', 'vl', mo='can'), chu=[dict(text='Vương Hạo — bốn năm sau', kieu='goc', tu=0.3, den=3.6)],
     thoai=[noi('vh', 'vh', 0.4, 'Vương Lâm! Nghe nói bốn năm trước anh đi tập huấn — thế nào, giờ Ngưng Khí tầng mấy rồi?')])
shot('s17', dai=2.6, **DP, nv=dict(vl=dict(VL0(), khong_chop=True, bieucam=[[0.9, dict(surprised=0.6)]]), vh=VH0()), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[noi('vl', 'vl', 0.2, 'Tầng ba… ơ?')])
shot('s18', dai=5.6, **DP, nv=dict(vh=dict(VH0(), bieucam_co=dict(happy=0.5))), hu=[dict(loai='kien-bo', nv='vh', tu=0, den=5.6, day=1.0, mau=[0.75, 0.35, 1]), dict(loai='tan-cong', nv='vh', dich=[-2.0, 1.0, 3.6], tu=1.2, den=5.6)], cham=[[1.0, 4.6, 0.5]],
     may=[cam('vh', bo='nguc', goc=10, xa=1.6, fov=34)], hk=dict(loc='saturate(0.6) brightness(0.85)', vignette=0.4), am=dict(sfx=[['huyen-ao', 0.5, 0.2, 4.5]]),
     thoai=[dan(1.2, 'Vương Hạo đã tầng một — nhưng linh khí không chạy theo đường bình thường. Mỗi vòng chạy — nó lại rút một tia tinh khí từ ngũ tạng lục phủ của Vương Hạo.')])
shot('s19', dai=2.6, **DP, nv=dict(vh=dict(VH0(), bieucam_co=dict(happy=0.9))), may=[cam('vh', goc=25, xa=0.8, fov=28)], thoai=[noi('vh', 'vh', 0.3, 'Anh nhìn ra rồi à?')])
shot('s20', dai=2.6, **DP, nv=dict(vl=dict(VL0(), bieucam_co=dict(angry=0.4)), vh=VH0()), may=TD('vl', 'vh', mo='can'), thoai=[noi('vl', 'vl', 0.2, 'Vương Hạo — nói cho ta nghe, rốt cuộc là chuyện gì?')])
shot('s21', dai=4.0, **DP, nv=dict(vh=dict(VH0(p=dict(head=[0, 0.4, 0])), bieucam_co=dict(happy=0.7)), vl=VL0()), may=TD('vh', 'vl', mo='can'),
     thoai=[noi('vh', 'vh', 0.3, 'Công pháp em lén đổi được — hì hì. Đợi em luyện đại thành rồi kể anh nghe kỹ. À — anh Thiết Trụ, anh tìm em có việc gì?')])
shot('s22', dai=3.4, **DP, nv=dict(vl=dict(VL0(), khong_chop=True, bieucam_co=dict(angry=0.3, sad=0.3))), may=[cam(goc=-20, xa=0.7, fov=28)], thoai=[nghi(0.6, 'Tu vi của nó… quá quái dị.')])
shot('s23', dai=4.0, **DP, nv=dict(vl=dict(ma=VL, hd=[tt([-1.2, 3.7], -100, handR=[-0.3, 1.1, 0.45], fingR='palm', handL=[0.3, 1.0, 0.4], fingL='palm')], cam=CU_PHU), vh=dict(ma=VH, hd=[dung([-2.0, 3.6], 80), tt([-2.0, 3.6], 80, t0=1.6, handR=[-0.05, 1.05, 0.15], fingR='fist'), di([-2.0, 3.6], [6.0, 1.9], 3.0, 4.0)], bieucam_co=dict(happy=0.8))),
     may=[dict(t=0, kieu='hai-nguoi', nv='vl', doi='vh')], thoai=[noi('vh', 'vh', 1.6, 'Chuyện nhỏ! Cứ để em! Thuốc gì em cũng kiếm được!', to=1.1)])
# ---------- Lý Sơn rao hàng ----------
shot('s24', dai=3.6, **KP, hu=[VONG] + DEN, **QC, nv=dict(vl=dict(ma=VL, hd=[di([4.0, 3.0], [8.6, 3.0], 0, 2.0), dung([8.6, 3.0], 60, t0=2.0)], cam=CU_PHU)), may=[dict(t=0, vi=[5.0, 1.8, 7.0], nhin=[9.6, 1.2, 0.8], fov=48)], am=dict(nen=[['dam-dong', 0.3]]))
shot('s25', dai=5.6, **KP, hu=[VONG] + DEN + [dict(loai='loe-diem', vi=[10.15, 1.9, 0.9], tu=0.4, mau='lam', co=0.3)], **QC, nv=dict(ls=dict(ma=LS, hd=[tt(LS_VI, 0, handR=[-0.15, 1.7, 0.25], fingR='fist')], cam=[['kiem-tien', 'rightHand']], bieucam_co=dict(happy=0.8))), may=[cam('ls', goc=-20, xa=1.5, fov=34)],
     chu=[dict(text='Lý Sơn — Huyền Đạo Tông', kieu='goc', tu=0.3, den=3.4)], thoai=[noi('tsh', 'ls', 0.3, 'Các sư huynh Hằng Nhạc — thanh phi kiếm này của tiểu đệ, ghê gớm lắm! Là một trong những tuyệt thế trân bảo của Huyền Đạo Tông — Tý Ngọ kim tiền kiếm! Tiểu đệ khó khăn lắm mới trộm ra được!', to=1.1)])
shot('s26', dai=2.6, **KP, hu=[VONG] + DEN, **QC, nv=dict(ls=dict(LS0(), cam=[['kiem-tien', 'rightHand']])), may=[dict(t=0, vi=[10.0, 3.0, 4.6], nhin=[10.0, 1.0, 0.8], fov=50)], am=dict(nen=[['dam-dong', 0.4]]))
shot('s27', dai=4.0, **KP, hu=DEN, nv=dict(d=dict(ma='de-tu-huyen-dao-nam', hd=[dung([11.2, 1.6], -150, p=dict(handR=[-0.05, 1.2, 0.15], fingR='fist'))], bieucam_co=dict(sad=0.4, happy=0.2)), ls=LS0()), may=[cam('d', goc=25, xa=0.9, fov=30)],
     thoai=[noi('kd3', 'd', 0.3, 'Lý Sơn sư đệ nói không sai — Tý Ngọ kim tiền kiếm đúng là trân bảo của tông ta. Nhưng ta buộc phải nói — thanh trên tay Lý Sơn sư đệ… là đồ giả.')])
TRIEU = dict(ma='de-tu-hnp', mau=[0.12, 0.12, 0.14])
shot('s28', dai=3.6, **KP, hu=DEN, nv=dict(tr=dict(TRIEU, hd=[di([9.0, 2.0], [9.6, 1.3], 0, 0.8), tt([9.6, 1.3], 150, t0=0.8, handR=[-0.1, 1.1, 0.4], fingR='cam')], bieucam=[[2.4, dict(happy=0.8)]]), ls=dict(LS0(hd=None) if False else dict(ma=LS, hd=[tt(LS_VI, 0, handR=[-0.1, 1.1, 0.4], fingR='cam')]), bieucam=[[2.4, dict(happy=1)]])), may=TD('tr', 'ls'),
     thoai=[nghi(2.2, 'Người họ Triệu… tầng năm.')])
shot('s29', dai=3.0, **KP, hu=[VONG] + DEN, **QC, nv=dict(nd=dict(ma='de-tu-hnp', hd=[dung([8.8, 2.2], 150, 'khoanh')], bieucam_co=dict(angry=0.4, happy=0.4))), may=[cam('nd', goc=-25, xa=0.9, fov=30)],
     thoai=[noi('kd', 'nd', 0.2, 'Chẳng qua một thanh sắt thường pha thêm ít toái linh kim — thế mà đem ra bán! Huyền Đạo Tông cũng chỉ đến thế!')])
shot('s30', dai=3.6, **KP, hu=DEN, nv=dict(ls=dict(LS0(), bieucam_co=dict(happy=0.7))), may=[cam('ls', goc=20, xa=0.9, fov=30)],
     thoai=[noi('tsh', 'ls', 0.2, 'Sư huynh nói thế là sai — sư đệ ta đã nói rõ là đồ giả rồi, vậy mà Hằng Nhạc các vị vẫn có người mua đấy thôi!')])
shot('s31', dai=3.6, **KP, hu=DEN, nv=dict(tr=dict(TRIEU, hd=[dung([9.6, 1.3], 150)], cam=[['kiem-tien', 'rightHand']], bieucam_co=dict(happy=1, aa=0.4))), may=[cam('tr', goc=-20, xa=0.9, fov=30)],
     thoai=[noi('kd2', 'tr', 0.2, 'Lý sư huynh nói sai rồi! Ta mua cái kiếm nát này đâu phải để sưu tầm — mà về tặng cha ta. Nhà ta mổ lợn — dùng nó vừa khéo!', to=1.1)], am=dict(sfx=[['cuoi-xa', 2.6, 0.4, 1.0]]))
shot('s32', dai=4.0, **KP, hu=DEN, nv=dict(ls=dict(ma=LS, hd=[tt(LS_VI, 0, handR=[-0.15, 1.3, 0.35], fingR='cam')], cam=[['bom-den', 'rightHand']], bieucam_co=dict(happy=0.8))), may=[cam('ls', goc=-20, xa=1.0, fov=30)],
     thoai=[noi('tsh', 'ls', 0.2, 'Dù sao sư huynh mua rồi, dùng làm gì ta không quản! Được — ta còn một bảo bối nữa: Vô địch hắc hôi xú khí thiên phích lịch đạn!', to=1.1)])
BOM_NO = lambda t, vi: [dict(loai='bui-no', vi=vi, tu=t, co=1.0, mau=[0.08, 0.08, 0.08]), dict(loai='khoi', vi=vi, tu=t, mau=[0.5, 0.6, 0.45])]
shot('s33', dai=3.0, **KP, hu=DEN + BOM_NO(0.55, [12.8, 1.0, -2.4]) + [dict(loai='vet-nut', vi=[12.8, 1.0, -2.45], huong=0, dai=0.8, tu=0.55, toc=0.2), dict(loai='vat-bay', ten='bom-den', duong=[[0, 10.2, 1.4, 0.8], [0.55, 12.8, 1.0, -2.3]], cung=0.3, xoay=6)],
     nv=dict(ls=dict(ma=LS, hd=[tt(LS_VI, 30, handR=[-0.3, 1.4, 0.5], fingR='palm')])), cham=[[0.2, 1.2, 0.5]], may=[dict(t=0, vi=[10.6, 1.6, 3.2], nhin=[12.4, 1.1, -1.6], fov=46)], hk=dict(va=[[0.55, 0.4]]), am=dict(sfx=[['no', 0.55, 0.7]]))
S[-1]['hu'][3]['vi'] = [12.8, 0.9, -2.15]
shot('s34', dai=3.0, **KP, hu=DEN + [dict(loai='khoi', vi=[12.8, 1.0, -2.4], tu=-2, mau=[0.5, 0.6, 0.45])], nv=dict(n1=dict(ma='nu-de-tu', hd=[di([11.4, 1.2], [10.8, 2.0], 0.2, 1.0, lui=True), tt([10.8, 2.0], -140, t0=1.0, handR=[-0.02, 1.25, 0.18], fingR='palm')], bieucam_co=dict(sad=0.8, angry=0.4)),
     n2=dict(ma='tu-su-muoi', hd=[tt([12.0, 1.8], -160, handR=[-0.02, 1.25, 0.18], fingR='palm', spine=[-0.2, 0, 0])], bieucam_co=dict(sad=0.7))), may=[dict(t=0, vi=[10.4, 1.5, 4.2], nhin=[11.4, 1.3, 1.6], fov=42)], am=dict(sfx=[['cuoi-xa', 0.4, 0.2, 1.2]]))
shot('s35', dai=5.0, **KP, hu=DEN, nv=dict(ls=dict(LS0(p=dict(spine=[-0.1, 0, 0])), bieucam_co=dict(happy=0.9))), may=[cam('ls', goc=20, xa=1.0, fov=30)],
     thoai=[noi('tsh', 'ls', 0.2, 'Thế nào? Ám khí độc môn của Lý Sơn ta! Uy lực không lớn, nhưng trúng vào người — tro đen này ngay ta cũng không rửa sạch được. Nhất là cái mùi — ba ngày không tan!')])
shot('s36', dai=2.6, **KP, hu=DEN + [dict(loai='than-thuc', nv='vl', tu=0.2, r=3)], nv=dict(vl=dict(VLK(), bieucam=[[1.0, dict(surprised=0.4, happy=0.3)]])), may=[cam(goc=-20, xa=0.75, fov=28)])
shot('s37', dai=4.0, **KP, hu=DEN, nv=dict(a=dict(ma='de-tu-huyen-dao-nam', hd=[dung([11.2, 1.6], -160)], bieucam_co=dict(sad=0.5, happy=0.2)), b=dict(ma='de-tu-huyen-dao-nu', hd=[dung([11.8, 1.0], -120)], bieucam_co=dict(sad=0.4))), may=TD('a', 'b'),
     thoai=[dan(0.2, 'Ở Huyền Đạo Tông, Lý Sơn nổi tiếng chế đủ thứ quái đồ — ít ai dám chọc, vì chẳng ai muốn ăn một quả bom thối.')])
shot('s38', dai=4.0, **KP, hu=DEN, nv=dict(ls=dict(LS0(), bieucam=[[0, dict(angry=0.3)], [2.0, dict(happy=0.8)]])), may=[cam('ls', goc=-15, xa=0.8, fov=28)],
     thoai=[noi('tsh', 'ls', 0.2, 'Lần này ta bỏ vốn lớn — nhưng vẫn câu cũ: các vị tuyệt đối không được dùng ở giao lưu ba ngày tới, không thì ta không bán!'), noi('tsh', 'ls', None, 'Lũ ngốc — ta càng dặn, các ngươi càng dùng. Tới lúc đó có trò hay xem.', nghi=True)])
shot('s39', dai=5.6, **KP, hu=[VONG] + DEN, **QC, nv=dict(ls=dict(ma=LS, hd=[tt(LS_VI, 0, handR=[-0.4, 1.4, 0.4], fingR='palm', handL=[0.4, 1.3, 0.4], fingL='palm'), tt(LS_VI, 20, t0=2.6, handR=[-0.3, 1.5, 0.3], fingR='chi')], bieucam_co=dict(happy=1, aa=0.4))), may=[cam('ls', goc=-25, xa=1.4, fov=34)],
     thoai=[noi('tsh', 'ls', 0.2, 'Các sư huynh Hằng Nhạc — người xưa nói giết người chẳng qua đầu rơi xuống đất. Ta thì nói — giết người sao sướng bằng làm người ta buồn nôn!', to=1.1)])
shot('s40', dai=4.0, **KP, hu=DEN, nv=dict(ls=dict(LS0(), bieucam_co=dict(happy=0.8))), may=[cam('ls', goc=25, xa=1.0, fov=30)],
     thoai=[noi('tsh', 'ls', 0.2, 'Hoặc lúc bỏ chạy — có chiêu này là linh nghiệm! Đối phương người đầy tro đen, hôi rình — ngươi cứ nhắm chỗ đông người mà chạy, hắn còn mặt mũi nào đuổi theo!')])
shot('s41', dai=4.6, **KP, hu=[VONG] + DEN, **QC, nv=dict(ls=dict(ma=LS, hd=[tt(LS_VI, 0, handR=[-0.1, 1.3, 0.35], fingR='chi', spine=[0.15, 0, 0])], bieucam_co=dict(happy=0.9))), may=[cam('ls', goc=-20, xa=0.9, fov=30)],
     thoai=[noi('tsh', 'ls', 0.2, 'Còn nữa — gặp tình địch, chiêu này một đòn định thắng thua! Hì hì — ai dám tranh gái với ngươi, ngươi tung một quả — bảo đảm em gái kia sau này không thèm nhìn hắn!'), dan(None, 'Thứ này — quả thật là sát thủ giản trong giới tình địch.')])
shot('s42', dai=3.4, **KP, hu=DEN, nv=dict(ls=dict(LS0(), nhin=[[0, [8, 1.5, 2]], [1.0, 'nv:vl']], bieucam=[[1.0, dict(happy=0.9)]]), vl=VLK()), may=[cam('ls', goc=25, xa=0.8, fov=28)],
     thoai=[noi('tsh', 'ls', 1.2, 'Phế vật của Hằng Nhạc! Loại này — là khách sộp sẵn sàng khuynh gia bại sản liều một phen.', nghi=True)])
shot('s43', dai=5.0, **KP, hu=DEN, nv=dict(ls=dict(ma=LS, hd=[tt(LS_VI, 40, handR=[-0.3, 1.3, 0.4], fingR='palm')], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.8)), vl=VLK()), may=TD('ls', 'vl', mo='can'),
     thoai=[noi('tsh', 'ls', 0.2, 'Nhất là các sư đệ tu vi thấp — thứ này với các ngươi hiệu quả nhất! Có một quả trong tay — sau này ai dám bắt nạt ngươi?', to=1.1)])
shot('s44', dai=2.6, **KP, hu=DEN, nv=dict(ls=dict(LS0(), bieucam_co=dict(happy=0.9))), may=[cam('ls', goc=-20, xa=0.9, fov=30)], thoai=[noi('tsh', 'ls', 0.2, 'Hôm nay đại hạ giá — mua hai tặng một, coi như làm nhân tình!')])
BOM_DAT = [dict(loai='vat', ten='bom-den', vi=[9.6 + (i % 8) * 0.12, 0, 0.0 + (i // 8) * 0.13]) for i in range(24)]
shot('s45', dai=3.6, **KP, hu=DEN, nv=dict(th2=dict(ma=TH2, hd=[di([8.8, 2.0], [9.4, 1.4], 0, 0.8), dung([9.4, 1.4], 120, 'khoanh', t0=0.8)], bieucam_co=dict(happy=0.3, angry=0.3)), ls=LS0()), may=TD('th2', 'ls', mo='can'),
     thoai=[noi('kd3', 'th2', 0.9, 'Thứ này thật thần thế sao? Ngươi lấy ra mấy quả, để ta chọn một quả thử — nếu thật, ta mua mấy quả chơi.')])
shot('s46', dai=3.6, **KP, hu=DEN + BOM_DAT, nv=dict(ls=dict(ma=LS, hd=[tt(LS_VI, 0, spine=[0.6, 0, 0], handR=[-0.1, 0.35, 0.4], fingR='cam')])), may=[dict(t=0, vi=[10.4, 1.0, 1.8], nhin=[10.0, 0.2, 0.2], fov=42)],
     thoai=[noi('tsh', 'ls', 0.2, 'Bảo bối này nhớ cho kỹ — nhẹ tay cầm, nhẹ tay đặt. Lúc dùng chỉ cần ném ra — gặp vật cản là tự nổ.')])
shot('s47', dai=3.4, **KP, hu=DEN + BOM_DAT, nv=dict(th2=dict(ma=TH2, hd=[tt([9.4, 1.4], 120, handR=[-0.05, 1.1, 0.3], fingR='cam')], cam=[['bom-den', 'rightHand']], nhin=[[0, 'nv:th2:tayP']]), ls=dict(LS0(), bieucam_co=dict(relaxed=0.5))), may=[cam('th2', goc=-25, xa=0.9, fov=30)],
     thoai=[noi('tsh', 'ls', 0.6, 'Ngươi mà nhìn ra? Trừ trưởng lão trong tông — đến đại sư huynh cũng không thấy được bí mật bên trong!', nghi=True)])
shot('s48', dai=2.6, **KP, hu=DEN + [dict(loai='vat-bay', ten='bom-den', duong=[[0.4, 9.2, 1.4, 1.4], [1.6, 11.5, 0.05, 3.4]], cung=1.0, xoay=6)], nv=dict(th2=dict(ma=TH2, hd=[tt([9.4, 1.4], 60, handR=[-0.4, 1.5, 0.3], fingR='palm')])), may=[dict(t=0, vi=[8.0, 1.5, 4.4], nhin=[10.5, 0.8, 2.4], fov=46)])
shot('s49', dai=3.4, **KP, hu=DEN + BOM_NO(1.2, [11.5, 0.1, 3.4]) + [dict(loai='vet-sang', a=[10.0, 1.5, 0.6], b=[11.5, 0.2, 3.4], tu=1.0, den=1.2, mau='lam')], nv=dict(ls=dict(ma=LS, hd=[dung(LS_VI, 40)], khong_chop=True, bieucam=[[1.0, dict(aa=0.3)]])), cham=[[0.6, 2.0, 0.5]],
     may=[cam('ls', goc=25, xa=0.7, fov=28)], hk=dict(va=[[1.2, 0.3]]), am=dict(sfx=[['no', 1.2, 0.6]]))
shot('s50', dai=4.6, **KP, hu=DEN, nv=dict(vl=dict(VLK(), khong_chop=True, bieucam=[[0.8, dict(happy=0.4)]])), may=[cam(goc=-20, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Đúng lúc bom chạm đất — trong người Lý Sơn phát ra một tia dao động linh khí. Lần thử đầu tiên… cũng y như thế. Thì ra là vậy.')])
shot('s51', dai=4.0, **KP, hu=DEN, nv=dict(ls=dict(LS0(), nhin=[[0, 'nv:th2']], bieucam_co=dict(happy=0.9)), th2=dict(ma=TH2, hd=[dung([9.4, 1.4], 120)])), may=TD('ls', 'th2', mo='can'),
     thoai=[noi('tsh', 'ls', 0.2, 'Thế nào, sư huynh — bom của ta lợi hại chứ? Nhưng Lý Sơn ta là người thật thà — nói trước: bảo bối này không phải lần nào cũng nổ!')])
shot('s52', dai=3.4, **KP, hu=DEN, nv=dict(th2=dict(ma=TH2, hd=[tt([9.6, 1.2], 160, handR=[-0.1, 1.0, 0.4], fingR='cam')]), ls=dict(ma=LS, hd=[dung([10.0, 0.8], -20, 'khoanh')], bieucam=[[0, dict(sad=0.4)], [1.8, dict(happy=0.6)]])), may=[dict(t=0, kieu='hai-nguoi', nv='ls', doi='th2')],
     thoai=[noi('tsh', 'ls', 1.6, 'Mua sáu tặng ba… thôi, ngươi là người đầu tiên giao dịch — tặng thêm một.', to=0.7)])
shot('s53', dai=3.6, **KP, hu=[VONG] + DEN + BOM_DAT[:12], **QC, nv=dict(ls=dict(ma=LS, hd=[tt(LS_VI, 0, spine=[0.5, 0, 0], handR=[-0.2, 0.9, 0.5], fingR='cam')])), may=[dict(t=0, vi=[10.0, 2.6, 4.0], nhin=[10.0, 0.8, 0.6], fov=50)], hk=dict(toc=[0, 3.6, 0.6, 0.6]),
     thoai=[noi('tsh', 'ls', 0.2, 'Ném mấy lần không thành, tới chỗ ta — ta chỉ thì thành một hai lần. Dù sao mấy hôm nữa ta đi rồi — có nghi cũng muộn.', nghi=True)])
shot('s54', dai=4.6, **KP, hu=DEN, nv=dict(ls=dict(LS0(), nhin=[[0, [8, 1.5, 2.5]]], bieucam_co=dict(happy=0.5, angry=0.3))), may=[cam('ls', goc=-20, xa=0.8, fov=28)],
     thoai=[noi('tsh', 'ls', 0.2, 'Một lũ ngốc! Dùng rồi — thì có trò hay! Quả bom này hoàn toàn do ta điều khiển — người ngoài lấy dùi đập cũng không nổ!', nghi=True)])
shot('s55', dai=3.0, **KP, hu=DEN, nv=dict(ls=dict(ma=LS, hd=[dung(LS_VI, 30), di(LS_VI, [11.0, 2.0], 1.0, 2.0)], nhin=[[0, 'nv:vl']], bieucam=[[0.4, dict(surprised=0.3)], [1.2, dict(happy=0.8)]]), vl=VLK()), may=TD('ls', 'vl', mo='can'),
     thoai=[noi('tsh', 'ls', 1.2, 'Sư đệ — sao không đổi vài quả chơi? Với tu vi của sư đệ, bom này hợp nhất đấy!')])
LS_G = lambda **k: dict(ma=LS, hd=[dung([11.0, 2.0], 30, **k)], nhin=[[0, 'nv:vl']])
shot('s56', dai=3.0, **KP, hu=DEN, nv=dict(vl=dict(VLK(), nhin=[[0, 'nv:ls']], khong_chop=True, bieucam_co=dict(happy=0.3, angry=0.2)), ls=LS_G()), may=[cam(goc=20, xa=0.7, fov=28)])
shot('s57', dai=4.0, **KP, hu=DEN + [dict(loai='than-thuc', nv='ls', tu=0.8, r=2)], nv=dict(ls=dict(ma=LS, hd=[dung([11.0, 2.0], 30), dung([10.8, 1.8], 30, t0=0.3)], nhin=[[0, 'nv:vl']], bieucam=[[0.2, dict(surprised=0.7)], [2.0, dict(relaxed=0.3)]]), vl=VLK()), may=[cam('ls', goc=-20, xa=0.8, fov=28)],
     thoai=[noi('tsh', 'ls', 0.8, 'Một ánh mắt… mà như bị nhìn thấu bí mật trong lòng?! Rõ ràng là tầng ba… Chắc là ảo giác.', nghi=True)])
shot('s58', dai=5.6, **KP, hu=DEN, nv=dict(vl=dict(ma=VL, hd=[dung(VL_KP, -150), tt(VL_KP, -150, t0=3.2, handR=[-0.05, 1.0, 0.4], fingR='cam'), di(VL_KP, [15, 3.4], 4.4, 5.6)], cam=CU_PHU + [['bom-den', 'rightHand', dict(tu=3.4)]], bieucam_co=dict(happy=0.3)),
     ls=dict(LS_G(), hd=[dung([11.0, 2.0], 30), tt([11.0, 2.0], 30, t0=2.8, handR=[-0.1, 1.0, 0.45], fingR='cam')], cam=[['bom-den', 'rightHand', dict(den=3.2)]])), may=[dict(t=0, kieu='hai-nguoi', nv='vl', doi='ls')],
     thoai=[noi('vl', 'vl', 0.2, 'Được — đổi hai quả. Nhưng ta không có bảo bối gì — chỉ có ít linh phù trong phái.'), noi('tsh', 'ls', None, 'Khác thường thật — chỉ cần trên người ngươi có bom, sau này gặp lại, ta sẽ tìm dịp cho ngươi nhớ suốt đời.', nghi=True)],
     chu=[dict(text='Tập sau: Thiên Nghịch', kieu='giua', tu=4.4, den=5.6)], hk=dict(fade_ra=0.5), am=dict(sfx=[['trong', 4.2, 0.6]], nhac='cang', nhac_to=0.3))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-22', tieu_de='Tiên Nghịch — Tập 22: Độc rết', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
