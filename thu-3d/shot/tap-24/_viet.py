# Sinh shot Tập 24 "Thương Tùng phong" (Chương 47b–48) theo kich-ban/tap-24.md. Chạy: python shot/tap-24/_viet.py
# Bối cảnh: 'mong-canh' tối (Tư Đồ Nam) · 'thuong-tung' (MỚI B52: thạch đài (0,·,0) cao 0.6 rộng 8, tám bạch ngọc bán kính 10; bc cau: cầu đá vòm x −44…−8; ngoc_sang, may_re)
# Trục: Hằng Nhạc đứng TRÁI đài (x −7…−5), Huyền Đạo Tông PHẢI (x 5…7); trên đài Liễu Phong (x +1.6) đối Triệu Long (x −1.6).
import json, os, sys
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
def nghi(at, text): return noi('vl', 'vl', at, text, nghi=True)
TD = lambda *nv, mo='hai-nguoi', **k: dict(tu_dong='doi-thoai', nv=list(nv), mo=mo, **k)
VL, TON, CM, MA, DH, AD, TCL, TNB, LP, LM, LS, TL, VT, TH2 = ('vuong-lam-20t-ao-do', 'ton-dai-tru', 'chuong-mon', 'ma-truong-lao', 'dao-hu', 'au-duong', 'tan-co-loi', 'trung-nien-huyen-dao', 'nam-thuy-linh-can', 'lieu-mi', 'ly-son', 'trieu-long', 'vuong-trac-21t', 'ton-hao')
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
TT = lambda **bc: dict(boicanh='thuong-tung', gio='sang', bc=bc, dienanh=dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25)))
HN = dict(loai='dam-nguoi', tam=[-6.2, 1.0], n=36, r=2.2, dx=0.8, dz=1.6, huong=90)
HD = dict(loai='dam-nguoi', tam=[6.2, 1.0], n=30, r=2.2, dx=0.8, dz=1.6, huong=-90)
QCH = dict(quan_chung=10, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14], [0.5, 0.2, 0.62]])
VL_V = [-5.2, 3.2]; TON_V = [-5.0, 2.4]; CM_V = [-5.2, -1.6]; MA_V = [-5.4, -0.8]; DH_V = [-5.6, -2.4]; AD_V = [5.2, -1.6]; TCL_V = [5.4, -0.8]; TNB_V = [6.8, 3.0]
LP_D = [1.6, 0.0]; TL_D = [-1.6, 0.0]  # trên đài (cao 0.6)
HNV = lambda **k: dict(vl=dict(ma=VL, hd=[dung(VL_V, 80)], cam=CU_PHU), ton=dict(ma=TON, hd=[dung(TON_V, 80, 'sau')]), **k)
BAN = lambda **k: dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')]), ma=dict(ma=MA, hd=[dung(MA_V, 80, 'sau')]), **k)
KHACH = lambda **k: dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(happy=0.4)), tcl=dict(ma=TCL, hd=[dung(TCL_V, -90, 'sau')]), **k)
LP0 = lambda **k: dict(ma=LP, hd=[dung(LP_D, -90, cao=0.6, **k)])
TL0 = lambda **k: dict(ma=TL, hd=[dung(TL_D, 90, cao=0.6, **k)])
MAY_DAI = [dict(t=0, vi=[0, 2.6, 8.5], nhin=[0, 1.6, 0], fov=46)]

shot('s01', dai=3.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='quang-do', vi=[0, 5, -6], r=3, tu=0)], nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 0)])), may=[dict(t=0, vi=[1.6, 1.0, 3.2], nhin=[0, 2.5, -3], fov=52)], hk=dict(loc='sepia(0.35)'),
     chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)], thoai=[dan(0.2, 'Trong Thiên Nghịch châu có hồn một lão quái — Tư Đồ Nam. Lão cho Vương Lâm biết: thế giới tu chân chia nhiều cấp — Triệu quốc chỉ là cấp ba.')])
shot('s02', dai=2.6, **TT(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 24: Thương Tùng phong', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
shot('s03', dai=4.6, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='quang-do', vi=[0, 4, -4], r=2.5, tu=0, noi=[[0.5, 4.0]])], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(head=[-0.3, 0, 0]))])),
     may=[dict(t=0, vi=[2.0, 1.2, 2.6], nhin=[0, 1.6, -1.5], fov=50)], chu=[dict(text='Ba ngày trước giao lưu', kieu='goc', tu=0.2, den=4.4)], thoai=[dan(0.3, 'Ba ngày ấy, Vương Lâm gần như không bước ra khỏi cửa — phần lớn thời gian ở trong mộng cảnh, trò chuyện với Tư Đồ Nam.')])
shot('s04', dai=5.6, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='quang-do', vi=[0, 3, -6], r=4, tu=0, noi=[[0, 5.6]]), dict(loai='bui-no', vi=[1.2, 2.5, -5], tu=2.0, co=1.5, mau=[1, 0.4, 0.1]), dict(loai='tia-lua', vi=[1.2, 2.5, -5], tu=2.0, mau='do', n=60, co=1.0)],
     may=[dict(t=0, vi=[0, 1.6, 3.0], nhin=[0, 3, -6], fov=50)], hk=dict(loc='saturate(1.2) hue-rotate(-15deg)', vignette=0.4), am=dict(sfx=[['no', 2.0, 0.5], ['gio-manh', 0.2, 0.3, 5.0]]),
     thoai=[dan(0.2, 'Lão là đệ nhất cường giả Chu Tước quốc — tu chân quốc cấp sáu. Tu vi sâu không lường được. Ngang ngược, kiêu căng — hễ chướng mắt là giết.')])
shot('s05', dai=3.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(relaxed=0.3))), may=[cam(goc=20, xa=0.75, fov=28)], thoai=[nghi(0.3, 'Kẻ như thế… phải giữ một khoảng cách.')])
DOAN = {f'p{i}': dict(ma=['chuong-mon', 'ton-dai-tru', 'de-tu-hnp', 'au-duong', 'de-tu-huyen-dao-nam', 'nu-de-tu'][i % 6], hd=[dict(hd='di', tu=[-29.5 + i * 0.7, (i % 2) * 0.8 - 0.4], den=[-24 + i * 0.7, (i % 2) * 0.8 - 0.4], t0=0, t1=6, cao=3.62)]) for i in range(6)}
shot('s06', dai=6.0, **TT(cau=True), nv=dict(**DOAN, vl=dict(ma=VL, hd=[dict(hd='di', tu=[-30.5, 0.3], den=[-25.5, 0.3], t0=0, t1=6, cao=3.62)], cam=CU_PHU)), may=[dict(t=0, vi=[-30, 6, 14], nhin=[-28, 4.2, 0], fov=50, den=dict(nhin=[-24, 4.4, 0]))], chu=[dict(text='Thương Tùng phong', kieu='goc', tu=0.4, den=5.8)],
     thoai=[dan(0.3, 'Giao lưu tổ chức ở Thương Tùng phong — phó phong của Hằng Nhạc. Cây cầu đá vòm nối hai đỉnh — trước đây Vương Lâm chỉ từng nhìn từ xa.')], am=dict(nen=[['gio', 0.35]]))
shot('s07', dai=3.6, **TT(cau=True), nv=dict(ton=dict(ma=TON, hd=[dict(hd='di', tu=[-26.5, -0.3], den=[-24.5, -0.3], t0=0, t1=3.6, cao=3.62)], nhin=[[1.2, 'nv:vl']], bieucam=[[1.6, dict(happy=0.4)]]), vl=dict(ma=VL, hd=[dict(hd='di', tu=[-27.3, 0.4], den=[-25.3, 0.4], t0=0, t1=3.6, cao=3.62)], cam=CU_PHU)),
     may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=-50, xa=3.0, cao=0.2), nhin=dict(nv='vl', bo='nguc'), fov=40)],
     thoai=[dan(0.3, 'Từ khi Vương Lâm lên tầng ba, Tôn Đại Trụ không còn ghét cậu như trước — tuy chưa thể gọi là thích.')])
shot('s08', dai=4.0, **TT(), hu=[HN, HD], **QCH, nv=dict(**BAN(), **KHACH()), may=[dict(t=0, vi=[0, 5.5, 15], nhin=[0, 1.5, 0], fov=52)],
     thoai=[dan(0.3, 'Thương Tùng phong là nơi hai vị sư tổ Kết Đan bế quan quanh năm — linh khí không kém hậu sơn. Tám khối bạch ngọc khắc lại lịch sử huy hoàng của Hằng Nhạc.')])
shot('s09', dai=4.0, **TT(), may=[dict(t=0, vi=[6.2, 3.0, 5.0], nhin=[8.6, 3.2, 4.2], fov=40, den=dict(nhin=[8.9, 3.0, 3.6]))], hk=dict(loc='sepia(0.2)'))
shot('s10', dai=5.0, **TT(ngoc_sang=1.0), hu=[HD], **QCH, nv=dict(**KHACH()), cham=[[1.0, 4.0, 0.55]], may=[dict(t=0, vi=[-3, 3.0, 9], nhin=[3, 1.6, 0], fov=54)], hk=dict(rung=[[1.0, 0.4]], loc='contrast(1.1)'), am=dict(sfx=[['gio-manh', 1.0, 0.5, 3.5], ['trong', 1.2, 0.3]]))
shot('s11', dai=2.6, **TT(ngoc_sang=-2), hu=[HD], **QCH, nv=dict(lm=dict(ma=LM, hd=[tt([6.0, 0.6], -90, spine=[0.3, 0, 0], handR=[-0.05, 1.0, 0.25], fingR='fist')], bieucam_co=dict(angry=0.5, sad=0.4)), d=dict(ma='de-tu-huyen-dao-nam', hd=[dict(hd='quy', vi=[6.6, 1.6], huong=-90, quy=0.3)], bieucam_co=dict(sad=0.8))),
     may=[dict(t=0, vi=[3.6, 1.5, 2.4], nhin=[6.2, 1.1, 1.0], fov=44)])
shot('s12', dai=4.0, **TT(ngoc_sang=-2), hu=[dict(loai='song-khi', vi=[5.2, 0, -1.6], huong=[1, 0, 0], tu=0.5), dict(loai='hao-quang', nv='ad', tu=0.5, den=4, mau='trang', manh=0.5)], nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau'), tt(AD_V, -90, t0=0.3, handR=[-0.6, 1.3, 0.3], fingR='palm')], bieucam_co=dict(relaxed=0.4))), may=[cam('ad', goc=-25, xa=1.2, fov=32)],
     thoai=[noi('bc', 'ad', 1.0, 'Hoàng Long đạo hữu — tám khối bạch ngọc của quý phái, lần nào thấy ta cũng cảm khái khác nhau. Quả không hổ là trọng bảo!')])
shot('s13', dai=4.6, **TT(ngoc_sang=-2), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(relaxed=0.5))), may=[cam('cm', goc=25, xa=1.1, fov=32)],
     thoai=[noi('gia', 'cm', 0.2, 'Âu Dương đạo hữu — đây là bảo vật do sư tổ tệ phái tự tay chế tạo. Ai không phải đệ tử Hằng Nhạc mà ở trong vòng ngọc — sẽ bị sát khí trong ngọc công kích.')])
shot('s14', dai=5.0, **TT(may_re=0.8), nv=dict(cm=dict(ma=CM, hd=[tt(CM_V, 80, handR=[-0.1, 1.3, 0.3], handL=[0.1, 1.3, 0.3], fingR='sword', fingL='sword')])), cham=[[1.0, 4.0, 0.55]], may=[dict(t=0, vi=[-14, 6, 14], nhin=[0, 1, 0], fov=54)], am=dict(nhac='huyen', nhac_to=0.45, sfx=[['chuong', 0.8, 0.3, 3.0]]))
shot('s15', dai=3.0, **TT(), hu=[HN], **QCH, nv=dict(vt=dict(ma=VT, hd=[dung([-6.0, 0.4], 80, p=dict(spine=[-0.1, 0, 0]))], bieucam_co=dict(happy=0.4)), th2=dict(ma=TH2, hd=[dung([-6.6, 1.2], 80, 'khoanh')])), may=[dict(t=0, vi=[-3.6, 1.6, 2.6], nhin=[-6.2, 1.3, 0.6], fov=44)])
shot('s16', dai=3.6, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau'), dung(AD_V, 90, 'sau', t0=0.2, tu_huong=-90, xoay=0.5)], bieucam_co=dict(happy=0.5)), tcl=dict(ma=TCL, hd=[dung(TCL_V, -100, 'sau')])), may=TD('ad', 'tcl', mo='can'),
     thoai=[noi('bc', 'ad', 0.8, 'Vậy theo lệ cũ — trận thứ nhất, Huyền Đạo Tông ta cử người trước. Liễu Phong — ngươi lên!')])
shot('s17', dai=3.0, **TT(), nv=dict(lp=dict(ma=LP, hd=[dict(hd='dung-kiem', duong=[[0, 6.2, 0, 2.0], [0.4, 4.0, 1.6, 1.0], [0.8, 1.6, 0.6, 0.0], [3.0, 1.6, 0.6, 0.0]], lech=-90)])), hu=[dict(loai='vet-sang', a=[6.2, 1.2, 2.0], b=[1.6, 1.4, 0.0], tu=0, den=0.8, mau='lam')],
     may=[dict(t=0, vi=[0, 1.8, 6.5], nhin=[2.6, 1.4, 0.6], fov=46)], hk=dict(va=[[0.8, 0.2]]), am=dict(sfx=[['vut-nhanh', 0.1, 0.5, 0.6]]))
shot('s18', dai=3.0, **TT(), nv=dict(lp=LP0(tay='om-quyen')), may=[cam('lp', goc=-20, xa=1.2, fov=32)], thoai=[noi('tsh', 'lp', 0.3, 'Huyền Đạo Tông Liễu Phong — xin thỉnh giáo Hằng Nhạc!', to=1.1)])
shot('s19', dai=3.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], nhin=[[0, 'nv:lp']], bieucam_co=dict(angry=0.3)), lp=LP0()), may=[cam('cm', goc=-25, xa=1.0, fov=30)],
     thoai=[noi('gia', 'cm', 0.3, 'Triệu Long — ngươi ra!', to=1.1), dan(None, 'Triệu Long — ngày thường ít nói, là một trong số ít người tập huấn lên được tầng sáu.')])
shot('s20', dai=3.6, **TT(), nv=dict(tl=dict(ma=TL, hd=[di([-5.0, 0.0], [-3.6, 0.0], 0, 1.4), di([-3.6, 0.0], TL_D, 1.4, 3.0, cao=0.6), dung(TL_D, 90, cao=0.6, t0=3.0)]), lp=LP0()), may=[dict(t=0, vi=[-2.0, 1.6, 5.2], nhin=[-2.2, 1.2, 0], fov=46)], am=dict(sfx=[['cop', 1.6, 0.3], ['cop', 2.3, 0.3]]))
shot('s21', dai=4.0, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(happy=0.6))), may=[cam('ad', goc=20, xa=1.0, fov=30)], thoai=[noi('bc', 'ad', 0.3, 'Liễu Phong — trận đầu này, ta cho phép ngươi dùng năm thành tu vi!', to=1.2)])
shot('s22', dai=3.0, **TT(), hu=[HN], **QCH, nv=dict(**BAN(), dh=dict(ma=DH, hd=[dung(DH_V, 80, 'sau')], bieucam_co=dict(angry=0.7))), may=[dict(t=0, vi=[-2.6, 1.6, -1.6], nhin=[-5.4, 1.5, -1.4], fov=46)])
S[-1]['nv']['cm']['bieucam_co'] = dict(angry=0.5); S[-1]['nv']['ma']['bieucam_co'] = dict(angry=0.8)
shot('s23', dai=3.4, **TT(), hu=[dict(loai='than-thuc', nv='vl', tu=1.6, r=7)], nv=dict(**HNV()), may=TD('ton', 'vl', mo='can', ong=42), chu=[dict(text='???', kieu='nho', y=0.25, tu=2.0, den=3.4)],
     thoai=[noi('ton', 'ton', 0.2, 'Đồ nhi — xem cho kỹ. Lần này kịch liệt hơn hẳn mọi lần đấy. Lần đầu tiên Huyền Đạo Tông ngông cuồng tới thế!')])
shot('s24', dai=3.6, **TT(), nv=dict(lp=LP0(tay='sau'), tl=TL0()), may=TD('lp', 'tl', mo='can'), thoai=[noi('tsh', 'lp', 0.2, 'Triệu sư huynh — trưởng lão tệ tông đã dặn, trận này ta chỉ dùng năm thành tu vi.')])
shot('s25', dai=2.6, **TT(), nv=dict(tl=TL0(tay='om-quyen'), lp=LP0()), may=TD('tl', 'lp', mo='can'), thoai=[noi('kd3', 'tl', 0.3, 'Liễu sư huynh — mời!')])
shot('s26', dai=5.6, **TT(), hu=[dict(loai='sen-kiem', nv='tl', tu=0.6, n=9), dict(loai='bui-no', vi=[-1.6, 0.6, 0], tu=0.5, co=0.5)], nv=dict(tl=dict(ma=TL, hd=[dung(TL_D, 90, cao=0.6), tt(TL_D, 90, t0=0.4, cao=0.6, handR=[-0.15, 1.2, 0.4], handL=[0.15, 1.2, 0.4], fingR='sword', fingL='sword')]), lp=LP0()),
     cham=[[1.0, 5.0, 0.55]], may=[dict(t=0, vi=[-4.6, 1.6, 4.0], nhin=[-1.4, 1.8, 0], fov=46)], hk=dict(va=[[0.5, 0.2]]), am=dict(sfx=[['chuong-cao', 0.8, 0.3, 4.0]]))
shot('s27', dai=3.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(happy=0.4))), may=[cam('cm', goc=20, xa=1.0, fov=30)], thoai=[noi('gia', 'cm', 0.3, 'Liên hoa kiếm ý của Triệu Long — đã có uy lực trung phẩm. Không tệ.')])
shot('s28', dai=4.6, **TT(), nv=dict(ma=dict(ma=MA, hd=[dung(MA_V, 80, 'vuot-rau')], bieucam_co=dict(happy=0.8))), may=[cam('ma', goc=-25, xa=1.0, fov=30)],
     thoai=[noi('bc', 'ma', 0.2, 'Ha ha! Chưởng môn sư huynh — Triệu Long là đệ tử đắc ý nhất của ta! Thiên tư vốn không tệ, quý hơn là khổ luyện. Môn liên hoa kiếm khí này, nó luyện tới kiếm ý rồi!')])
shot('s29', dai=3.6, **TT(), hu=[HN], **QCH, nv=dict(dh=dict(ma=DH, hd=[dung(DH_V, 60, 'sau')]), vt=dict(ma=VT, hd=[dung([-6.2, -1.8], 80)], bieucam_co=dict(angry=0.3, happy=0.2)), th2=dict(ma=TH2, hd=[dung([-6.6, -1.2], 80)], bieucam_co=dict(angry=0.4))), may=TD('dh', 'vt', mo='can'),
     thoai=[noi('gia', 'dh', 0.2, 'Liên hoa kiếm khí vốn nổi tiếng về công kích — các ngươi xem cho kỹ, học hỏi nhiều vào.'), noi('vt', 'vt', None, 'Liên hoa kiếm khí? Hừ — tiểu gia cũng biết. Đợi ta luyện năm năm — nhất định hơn hắn.', nghi=True)])
shot('s30', dai=2.6, **TT(), hu=[dict(loai='sen-kiem', nv='tl', tu=-5, n=9)], nv=dict(tl=dict(ma=TL, hd=[tt(TL_D, 90, cao=0.6, handR=[-0.15, 1.2, 0.4], handL=[0.15, 1.2, 0.4], fingR='sword', fingL='sword')], bieucam_co=dict(angry=0.7))), may=[cam('tl', goc=-20, xa=1.0, fov=30)],
     thoai=[noi('kd3', 'tl', 0.2, 'Liễu sư đệ — liên hoa kiếm khí của ta uy lực rất lớn, cẩn thận!', to=1.2)])
SEN = lambda **k: dict(loai='sen-kiem', nv='tl', tu=-5, n=9, **k)
shot('s31', dai=4.0, **TT(), hu=[SEN(ban=[0.4, 4.0], dich='lp')], nv=dict(tl=dict(ma=TL, hd=[tt(TL_D, 90, cao=0.6, handR=[-0.1, 1.2, 0.6], handL=[0.1, 1.2, 0.6], fingR='sword', fingL='sword')]), lp=LP0()), cham=[[0.6, 3.2, 0.5]], may=MAY_DAI, hk=dict(va=[[0.8, 0.1], [1.6, 0.1], [2.4, 0.1]]),
     am=dict(sfx=[['vut-nhanh', 0.4, 0.4, 3.4]]))
shot('s32', dai=2.6, **TT(), hu=[SEN(ban=[-1, 2.6], dich='lp')], nv=dict(lp=dict(ma=LP, hd=[di(LP_D, [2.8, 0.0], 0, 0.5, cao=0.6, lui=True), tt([2.8, 0.0], -90, t0=0.5, cao=0.6, handR=[-0.1, 1.2, 0.3], handL=[0.1, 1.2, 0.3], fingR='sword', fingL='sword')])), may=[cam('lp', goc=-25, xa=1.2, fov=32)],
     hk=dict(tan_anh=[[0, 0.5]]), thoai=[noi('tsh', 'lp', 0.9, 'Thuỷ mạc!', to=1.2)])
TM = lambda **k: dict(loai='thuy-mac', nv='lp', huong=[-1, 0], dich='tl', **k)
LPK = lambda: dict(ma=LP, hd=[tt([2.8, 0.0], -90, cao=0.6, handR=[-0.1, 1.2, 0.3], handL=[0.1, 1.2, 0.3], fingR='sword', fingL='sword')])
shot('s33', dai=5.0, **TT(), hu=[TM(tu=0.2)], nv=dict(lp=LPK(), tl=TL0()), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[4.0, 2.2, 6.0], nhin=[1.2, 1.8, 0], fov=50)], hk=dict(loc='brightness(0.85)'), am=dict(sfx=[['chuong-cao', 0.6, 0.3, 3.0], ['nuoc', 0.6, 0.3, 3.0]]))
shot('s34', dai=5.6, **TT(), hu=[HD], **QCH, nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(happy=0.5)), tnb=dict(ma=TNB, hd=[dung(TNB_V, -90)], bieucam_co=dict(angry=0.2, happy=0.3))), may=TD('ad', 'tnb', mo='can'),
     thoai=[noi('bc', 'ad', 0.2, 'Liên hoa kiếm khí của Hằng Nhạc rất khó luyện — nhất là Triệu Long này, đã tới cảnh giới kiếm ý, công kích tuyệt hảo. Sau này các ngươi gặp phải — đừng khinh thường.')])
shot('s35', dai=4.0, **TT(), hu=[TM(tu=-5, hut=[0, 4]), SEN(ban=[0, 3.6], dich=[2.0, 1.6, 0.0])], nv=dict(lp=LPK()), cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[0.6, 1.7, 2.6], nhin=[1.6, 1.6, 0], fov=44)], am=dict(sfx=[['nuoc', 0.2, 0.3, 3.5]]))
shot('s36', dai=2.6, **TT(), hu=[SEN()], nv=dict(tl=dict(ma=TL, hd=[tt(TL_D, 90, cao=0.6, handR=[-0.1, 1.2, 0.6], handL=[0.1, 1.2, 0.6], fingR='sword', fingL='sword')], bieucam_co=dict(angry=0.8, sad=0.3))), may=[cam('tl', goc=25, xa=0.8, fov=28)])
shot('s37', dai=3.6, **TT(), hu=[TM(tu=-5)], nv=dict(lp=dict(LPK(), bieucam_co=dict(happy=0.6))), may=[cam('lp', goc=-30, xa=1.6, fov=32)], thoai=[noi('tsh', 'lp', 0.3, 'Triệu sư huynh — có đi có lại mới toại lòng nhau. Liên hoa kiếm khí này — huynh đỡ thử xem!')])
shot('s38', dai=5.6, **TT(), hu=[TM(tu=-5, phan=[0.6, 5.0])], nv=dict(lp=LPK(), tl=dict(TL0(), bieucam=[[1.2, dict(surprised=0.9)]])), cham=[[0.6, 4.6, 0.5]], may=MAY_DAI, hk=dict(va=[[1.0, 0.1], [2.0, 0.1], [3.0, 0.1]]), am=dict(sfx=[['vut-nhanh', 0.6, 0.4, 4.0]]))
shot('s39', dai=2.6, **TT(), hu=[TM(tu=-5, phan=[-1, 2.6])], nv=dict(tl=dict(ma=TL, hd=[di(TL_D, [-2.8, 0.0], 0, 0.5, cao=0.6, lui=True)], bieucam_co=dict(surprised=1, aa=0.5))), may=[cam('tl', goc=-25, xa=1.2, fov=32)], hk=dict(tan_anh=[[0, 0.5]]))
shot('s40', dai=3.6, **TT(), hu=[TM(tu=-5, phan=[-1, 3.6])] + [dict(loai='vat-bay', ten='bua-vang', duong=[[0.3, -2.8, 1.4, 0], [0.8, -2.0 + i * 0.1, 1.2 + (i % 3) * 0.3, -0.6 + i * 0.12]], cung=0.3, xoay=5, co=1.6) for i in range(10)] + [dict(loai='suong-den', nv='tl', tu=1.0, an=99)],
     nv=dict(tl=dict(ma=TL, hd=[tt([-2.8, 0.0], 90, cao=0.6, handR=[-0.4, 1.4, 0.4], fingR='palm')], bieucam_co=dict(angry=0.9))), may=[cam('tl', goc=-35, xa=1.8, fov=36)], am=dict(sfx=[['tach', 0.8, 0.4], ['no', 1.0, 0.3]]))
shot('s41', dai=3.6, **TT(), hu=[TM(tu=-5, phan=[-1, 2.6]), dict(loai='suong-den', nv='tl', tu=-5, an=99)], nv=dict(tl=dict(ma=TL, hd=[dung([-2.8, 0.0], 90, cao=0.6)])), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[-1.0, 1.8, 4.0], nhin=[-2.6, 1.4, 0], fov=44)])
shot('s42', dai=3.0, **TT(), hu=[dict(loai='vet-sang', a=[-1.0, 1.5, 0.3], b=[-4.0, 1.3, -0.3], tu=0.2, den=0.6, mau='lam'), dict(loai='vet-mau', a=[-2.8, 0.7], b=[-3.6, 0.7], n=3)], nv=dict(tl=dict(ma=TL, hd=[dung([-2.8, 0.0], 90, cao=0.6), tt([-2.8, 0.0], 90, t0=0.4, cao=0.6, spine=[0.4, 0, 0], handR=[-0.05, 1.0, 0.2], fingR='fist')], bieucam=[[0.4, dict(sad=1, aa=0.8)]])),
     may=[dict(t=0, vi=[-1.2, 1.2, -2.0], nhin=[-2.8, 1.3, 0], fov=40)], hk=dict(va=[[0.4, 0.5]], rung=[[0.4, 0.3]]), am=dict(sfx=[['no', 0.4, 0.6]]))
shot('s43', dai=3.6, **TT(), nv=dict(tl=dict(ma=TL, hd=[dict(hd='bi-day', vi=[-2.8, 0.0], huong=90, den=[-4.6, 0.2], bay=1.2, cao=1.6), dict(hd='nga', t0=1.4, vi=[-4.6, 0.2], huong=90, day=99)], bieucam_co=dict(sad=1))), hu=[dict(loai='bui-no', vi=[-4.6, 0, 0.2], tu=1.3, co=0.7)], cham=[[0.4, 2.4, 0.5]],
     may=[dict(t=0, vi=[-2.0, 1.6, 4.4], nhin=[-3.6, 1.0, 0], fov=46)], hk=dict(va=[[1.3, 0.3]]), thoai=[dan(2.0, 'Trên người mấy lỗ xuyên thủng — may không trúng chỗ hiểm, không nguy tới tính mạng.')], am=dict(sfx=[['cop', 1.3, 0.5]]))
shot('s44', dai=3.6, **TT(), nv=dict(lp=dict(ma=LP, hd=[dung([2.8, 0.0], -90, cao=0.6), di([2.8, 0.0], [5.0, -1.0], 1.0, 2.4), dung([5.0, -1.0], -90, 'om-quyen', t0=2.4)], bieucam_co=dict(happy=0.7))), may=[cam('lp', goc=-25, xa=1.4, fov=34)],
     thoai=[noi('tsh', 'lp', 2.4, 'Đệ tử không làm nhục sứ mệnh — chỉ dùng một nửa thuỷ mạc phản xạ.')])
shot('s45', dai=3.0, **TT(), nv=dict(ma=dict(ma=MA, hd=[dict(hd='dung-kiem', duong=[[0, -5.4, 0, -0.8], [0.8, -4.9, 0, 0.6]], lech=90), dict(hd='quy', t0=0.9, vi=[-4.9, 0.6], huong=180, quy=0.4)])), hu=[dict(loai='may-bay', nv='ma', tu=0, den=0.9, co=1.0)], may=[dict(t=0, vi=[-2.4, 1.6, 3.2], nhin=[-4.8, 0.8, 0.2], fov=46)])
S[-1]['hu'][0]['mau'] = 'do'
shot('s46', dai=4.6, **TT(), nv=dict(ma=dict(ma=MA, hd=[dict(hd='quy', vi=[-4.9, 0.6], huong=180, quy=0.4, p=dict(handR=[-0.1, 0.5, 0.5], fingR='palm'))], bieucam_co=dict(angry=0.7, sad=0.4)), tl=dict(ma=TL, hd=[dict(hd='nam', vi=[-4.8, -0.1], huong=90, cao=0)])),
     hu=[dict(loai='loe-diem', vi=[-4.8, 0.3, -0.1], tu=0.6, mau='do', co=0.3), dict(loai='loe-diem', vi=[-4.8, 0.3, -0.1], tu=1.4, mau='do', co=0.3)], may=[dict(t=0, vi=[-3.2, 1.3, 1.6], nhin=[-4.8, 0.5, 0.2], fov=42)],
     thoai=[noi('bc', 'ma', 0.3, 'Hay cho một chiêu thuỷ mạc phản xạ! Không có thực lực tầng tám trở lên — không thể phá nổi. Đệ tử ta học nghệ chưa tinh — trận này Hằng Nhạc nhận thua!')])
shot('s47', dai=3.6, **TT(), hu=[HD], **QCH, nv=dict(d1=dict(ma='de-tu-huyen-dao-nam', hd=[dung([5.6, 1.4], -100)], bieucam_co=dict(happy=0.8)), d2=dict(ma='de-tu-huyen-dao-nu', hd=[dung([6.0, 2.2], -120)], bieucam_co=dict(happy=0.6))), may=TD('d1', 'd2'),
     thoai=[noi('kd', 'd1', 0.2, 'Một tên tầng sáu cỏn con mà đòi đấu với Liễu sư huynh — ta biết ngay, trận đầu này thắng chắc!'), noi('nkd', 'd2', None, 'Phải đấy! Thuỷ mạc của Liễu sư huynh — ai phá nổi!')])
shot('s48', dai=3.6, **TT(), hu=[HD], **QCH, nv=dict(d3=dict(ma='de-tu-huyen-dao-nam', hd=[dung([6.4, 0.4], -100, 'khoanh')], bieucam_co=dict(happy=0.6, angry=0.2))), may=[cam('d3', goc=25, xa=1.0, fov=30)],
     thoai=[noi('kd2', 'd3', 0.2, 'Chứ sao — Hằng Nhạc năm sau kém năm trước. Mấy hôm nay ta quan sát mãi nội môn của họ — chẳng thấy một ai đáng để ta ngại!')])
shot('s49', dai=3.0, **TT(), hu=[HN], **QCH, nv=dict(**HNV()), may=[dict(t=0, vi=[-2.4, 1.6, 4.6], nhin=[-6.0, 1.3, 1.2], fov=46)], thoai=[dan(0.2, 'Nội môn Hằng Nhạc — đều là người vào phái trong hai mươi năm gần đây. Hiếm khi thấy cảnh máu me như vậy.')])
shot('s50', dai=4.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], khong_chop=True, bieucam_co=dict(angry=0.4, sad=0.3))), may=[cam('cm', goc=-20, xa=0.8, fov=28)],
     thoai=[noi('gia', 'cm', 0.3, 'Liễu Phong — ta nhìn một cái đã biết là tầng sáu. Vậy mà hắn có pháp thuật thần kỳ thế — gặp mạnh thì mạnh…', nghi=True)])
shot('s51', dai=3.6, **TT(), nv=dict(ton=dict(ma=TON, hd=[dung(TON_V, 80, 'sau')], bieucam_co=dict(surprised=0.5, sad=0.4))), may=[cam('ton', goc=25, xa=0.9, fov=30)], thoai=[noi('ton', 'ton', 0.3, 'Mẹ nó — một đệ tử mà còn giỏi hơn cả ta… Huyền Đạo Tông thu đồ đệ kiểu gì thế… sao ta không có cái số này!')])
shot('s52', dai=4.6, **TT(), hu=[dict(loai='than-thuc', nv='vl', tu=0.3, r=8)], nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 80)], cam=CU_PHU, nhin=[[0, [5.0, 1.5, -1.0]]], khong_chop=True)), may=[cam(goc=-20, xa=0.75, fov=28)],
     thoai=[nghi(0.4, 'Lúc hắn dùng thuỷ mạc — ta nhìn ra tu vi hắn. Nhưng chưa tự mình giao thủ… chiêu thuỷ mạc này — thật đáng sợ.')])
shot('s53', dai=3.0, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(happy=0.6))), may=[cam('ad', goc=-20, xa=1.0, fov=30)], thoai=[noi('bc', 'ad', 0.3, 'Hoàng Long đạo hữu — trận thứ hai, tới lượt quý phái cử người trước!')])
shot('s54', dai=3.6, **TT(), hu=[HN], **QCH, nv=dict(vt=dict(ma=VT, hd=[dung([-6.2, -1.8], 80, p=dict(head=[0.4, 0, 0]))]), th2=dict(ma=TH2, hd=[dung([-6.6, -1.2], 80, p=dict(head=[0.4, 0, 0]))])), may=[dict(t=0, vi=[-3.6, 1.6, -1.2], nhin=[-6.6, 1.2, 0.6], fov=46, den=dict(nhin=[-6.6, 1.2, 2.4]))],
     thoai=[dan(0.4, 'Ai cũng cầu trời — đừng gọi tên mình.', to=0.7)])
shot('s55', dai=2.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(angry=0.9))), may=[cam('cm', goc=20, xa=0.8, fov=28)])
shot('s56', dai=4.6, **TT(), hu=[HN], **QCH, nv=dict(th2=dict(ma=TH2, hd=[dung([-6.6, -1.2], 80), di([-6.6, -1.2], [-5.6, -0.6], 0.4, 1.4)], cam=[['bom-den', 'leftHand']], bieucam_co=dict(angry=0.7)), ls=dict(ma=LS, hd=[dung([6.4, 1.2], -90)], bieucam=[[2.6, dict(happy=0.6)]])),
     may=[cam('th2', goc=-25, xa=1.2, fov=32, den=dict(fov=30))], chu=[dict(text='Tập sau: Tự bạo', kieu='giua', tu=3.4, den=4.6)], hk=dict(fade_ra=0.5),
     thoai=[noi('kd3', 'th2', 1.4, 'Chưởng môn — đệ tử bất tài — xin ra trận thứ hai!', to=1.2)], am=dict(sfx=[['trong', 3.2, 0.6]], nhac='cang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-24', tieu_de='Tiên Nghịch — Tập 24: Thương Tùng phong', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
