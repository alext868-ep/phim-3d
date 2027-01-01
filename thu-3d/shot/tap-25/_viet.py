# Sinh shot Tập 25 "Tự bạo" (Chương 49–50) theo kich-ban/tap-25.md. Chạy: python shot/tap-25/_viet.py
# Bối cảnh: 'thuong-tung' (thạch đài (0,·,0) cao 0.6; Hằng Nhạc TRÁI x −7…−5, Huyền Đạo Tông PHẢI x 5…7; trên đài: người Hằng Nhạc x −1.6, khách x +1.6)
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
VL, TON, CM, DH, MA, AD, TNB, LS, HM, TH2, LTU, TC, TYH, VT = ('vuong-lam-20t-ao-do', 'ton-dai-tru', 'chuong-mon', 'dao-hu', 'ma-truong-lao', 'au-duong', 'trung-nien-huyen-dao', 'ly-son', 'hua-moc', 'ton-hao', 'lu-tung', 'truong-cuong', 'tu-y-hnp', 'vuong-trac-21t')
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
DA = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
TT = lambda gio='sang', **bc: dict(boicanh='thuong-tung', gio=gio, bc=bc, dienanh=DA)
HN = dict(loai='dam-nguoi', tam=[-6.2, 1.0], n=36, r=2.2, dx=0.8, dz=1.6, huong=90)
HD = dict(loai='dam-nguoi', tam=[6.2, 1.0], n=30, r=2.2, dx=0.8, dz=1.6, huong=-90)
QC = dict(quan_chung=10, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14], [0.5, 0.2, 0.62]])
VL_V = [-5.2, 3.2]; TON_V = [-5.0, 2.4]; CM_V = [-5.2, -1.6]; MA_V = [-5.4, -0.8]; DH_V = [-5.6, -2.4]; AD_V = [5.2, -1.6]; TNB_V = [6.8, 3.0]; LS_V = [5.8, 1.2]
A_D = [-1.6, 0.0]; B_D = [1.6, 0.0]
TREN = lambda ma, vi, h, **k: dict(ma=ma, hd=[dung(vi, h, cao=0.6, **k)])
BOM_NO = lambda t, vi, co=1.2: [dict(loai='bui-no', vi=vi, tu=t, co=co, mau=[0.06, 0.06, 0.06]), dict(loai='khoi', vi=vi, tu=t, mau=[0.5, 0.6, 0.45])]
MAY_DAI = [dict(t=0, vi=[0, 2.6, 8.5], nhin=[0, 1.6, 0], fov=46)]

shot('s01', dai=3.0, **TT(), nv=dict(th2=dict(ma=TH2, hd=[dung([-5.6, -0.6], 80)], cam=[['bom-den', 'leftHand']], bieucam_co=dict(angry=0.6))), hu=[HN], **QC, may=[cam('th2', goc=-25, xa=1.2, fov=32)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Trận đầu giao lưu — Liễu Phong dùng thuỷ mạc phản xạ, đánh bại Triệu Long tầng sáu. Trận thứ hai, không ai dám lên — chỉ có Tôn Hạo bước ra.')])
shot('s02', dai=2.6, **TT(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 25: Tự bạo', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
shot('s03', dai=3.6, **TT(), nv=dict(dh=dict(ma=DH, hd=[dung(DH_V, 60, 'sau')], nhin=[[0, 'nv:th2']], bieucam_co=dict(angry=0.6)), th2=dict(ma=TH2, hd=[dung([-5.6, -0.6], 80)])), may=TD('dh', 'th2', mo='can'), thoai=[noi('gia', 'dh', 0.2, 'Tôn Hạo — ngươi mới tầng bốn. Không được làm càn!')])
shot('s04', dai=3.4, **TT(), nv=dict(th2=dict(ma=TH2, hd=[dung([-5.6, -0.6], 80, p=dict(spine=[-0.1, 0, 0]))], bieucam_co=dict(angry=0.4, happy=0.3)), dh=dict(ma=DH, hd=[dung(DH_V, 60, 'sau')])), may=TD('th2', 'dh', mo='can'),
     thoai=[noi('kd3', 'th2', 0.2, 'Đệ tử… đệ tử có một pháp thuật mới. Dù không thắng được — cũng làm đối phương buồn nôn một phen!')])
shot('s05', dai=5.0, **TT(), nv=dict(th2=dict(ma=TH2, hd=[dung([-5.6, -0.6], 80, p=dict(handL=[0.2, 1.0, 0.2], fingL='fist'))], nhin=[[0, [6, 1.5, 1]]], bieucam_co=dict(angry=0.5))), may=[cam('th2', goc=25, xa=0.8, fov=28)],
     thoai=[noi('kd3', 'th2', 0.2, 'Giờ chẳng ai dám lên — ta lên, chắc chắn được chưởng môn để mắt! Có bom trong tay, thua cũng giữ được thể diện.', nghi=True), dan(None, 'Mấy hôm nay hắn tự tin đã nắm vững kỹ thuật ném.')])
shot('s06', dai=3.0, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(sad=0.4))), may=[cam('cm', goc=-20, xa=1.0, fov=30)], thoai=[noi('gia', 'cm', 0.6, 'Lên đi. Cho ta xem pháp thuật mới của ngươi.')])
shot('s07', dai=2.6, **TT(), nv=dict(th2=dict(ma=TH2, hd=[dict(hd='dung-kiem', duong=[[0, -5.6, 0, -0.6], [0.5, A_D[0], 0.6, A_D[1]], [2.6, A_D[0], 0.6, A_D[1]]], lech=90), tt(A_D, 90, t0=0.6, cao=0.6, handR=[-0.1, 1.2, 0.35], handL=[0.1, 1.2, 0.35])])), may=[cam('th2', goc=-25, xa=1.5, fov=34)],
     thoai=[noi('kd3', 'th2', 0.8, 'Hằng Nhạc Tôn Hạo — xin thỉnh giáo Huyền Đạo Tông!', to=1.1)])
shot('s08', dai=3.0, **TT(), nv=dict(ls=dict(ma=LS, hd=[dung(LS_V, -90), di(LS_V, [4.6, 0.6], 1.0, 2.0)], bieucam=[[0, dict(happy=0.9, aa=0.3)]])), may=[cam('ls', goc=-20, xa=1.0, fov=30)], thoai=[noi('tsh', 'ls', 0.5, 'Sư thúc — đệ tử Lý Sơn xin lên đài, giao lưu giao lưu với đối phương!')])
shot('s09', dai=3.6, **TT(), nv=dict(ad=dict(ma=AD, hd=[tt(AD_V, -90, handR=[-0.05, 1.55, 0.16], fingR='palm')], bieucam_co=dict(sad=0.4, happy=0.2))), may=[cam('ad', goc=20, xa=1.0, fov=30)],
     thoai=[dan(0.3, 'Âu Dương lão nhân đau đầu nhất với Lý Sơn. Nhưng biết thằng nhóc tinh quái này chẳng bao giờ chịu thiệt — nó đã xin lên, ắt có lý do.')])
shot('s10', dai=3.0, **TT(), nv=dict(ls=dict(ma=LS, hd=[di([4.6, 0.6], B_D, 0, 1.2, cao=0.6), dung(B_D, -90, cao=0.6, t0=1.2)], bieucam_co=dict(happy=0.7)), th2=TREN(TH2, A_D, 90)), may=MAY_DAI,
     thoai=[noi('tsh', 'ls', 1.2, 'Tôn Hạo à Tôn Hạo — tự ngươi chuốc lấy đấy. Lần này cho ngươi mất sạch mặt mũi!', nghi=True)])
shot('s11', dai=3.0, **TT(), nv=dict(th2=dict(TREN(TH2, A_D, 90), bieucam_co=dict(surprised=0.5, sad=0.3)), ls=TREN(LS, B_D, -90)), may=[cam('th2', goc=-20, xa=0.9, fov=30)])
shot('s12', dai=3.6, **TT(), nv=dict(ls=dict(ma=LS, hd=[tt(B_D, -90, cao=0.6, handR=[-0.5, 1.3, 0.2], handL=[0.5, 1.3, 0.2], fingR='palm', fingL='palm')], bieucam_co=dict(happy=0.9)), th2=TREN(TH2, A_D, 90)), may=TD('ls', 'th2', mo='can'),
     thoai=[noi('tsh', 'ls', 0.2, 'Tôn Hạo sư huynh — tới đi! Tung tiên thuật lấp lánh nhất của huynh ra — dốc hết sức mà đánh vào ta!', to=1.1)])
shot('s13', dai=4.6, **TT(), hu=[dict(loai='phi-kiem', duong=[[0.6, -1.6, 1.6, -0.5], [1.4, -0.6, 2.0, 0.8], [2.2, -2.6, 1.8, 0.6], [3.2, 1.2, 1.4, 0.2]], mau='vang', co=0.8)], nv=dict(th2=dict(ma=TH2, hd=[tt(A_D, 90, cao=0.6, handR=[-0.1, 1.3, 0.4], fingR='sword')], bieucam_co=dict(angry=0.7)), ls=TREN(LS, B_D, -90)),
     cham=[[0.6, 2.6, 0.5]], may=[dict(t=0, vi=[-1.0, 1.8, 4.4], nhin=[-0.8, 1.6, 0], fov=46)], thoai=[dan(2.8, 'Hắn đã tới cảnh giới dùng được phi kiếm.', to=0.7)], am=dict(sfx=[['vut', 0.6, 0.4, 2.0]]))
S[-1]['hu'][0]['mau'] = 'do'
shot('s14', dai=3.6, **TT(), nv=dict(th2=dict(ma=TH2, hd=[tt(A_D, 90, cao=0.6, handL=[0.2, 1.7, 0.2], fingL='cam', handR=[-0.1, 1.3, 0.4], fingR='sword')], cam=[['bom-den', 'leftHand'], ['bom-den', 'leftHand', dict(pos=[0.08, 0.04, 0])]], bieucam_co=dict(angry=1, aa=0.6))),
     may=[cam('th2', goc=-30, xa=1.2, fov=32)], thoai=[noi('kd3', 'th2', 0.6, 'Xem tiên thuật của ta!', to=1.3)])
shot('s15', dai=2.6, **TT(), hu=[dict(loai='phi-kiem', duong=[[0, 0.4, 1.5, 0.3], [0.6, 2.6, 1.5, -0.4]], mau='do', co=0.8)], nv=dict(ls=dict(ma=LS, hd=[dung(B_D, -90, cao=0.6, p=dict(spine=[0, 0, 0.35]))], bieucam_co=dict(happy=1, aa=0.4))), may=[cam('ls', goc=-20, xa=0.9, fov=30)],
     thoai=[noi('tsh', 'ls', 1.2, 'Nổ!', nghi=True, to=1.2)])
shot('s16', dai=3.6, **TT(), hu=BOM_NO(0.5, [-1.4, 2.2, 0.0], 1.6) + BOM_NO(0.7, [-1.6, 1.9, 0.2], 1.4) + BOM_NO(0.9, [-1.5, 1.6, -0.2], 1.4), nv=dict(th2=dict(ma=TH2, hd=[tt(A_D, 90, cao=0.6, handL=[0.2, 1.7, 0.2], fingL='cam')], cam=[['bom-den', 'leftHand', dict(den=0.5)]])), cham=[[0.2, 1.6, 0.5]],
     may=MAY_DAI, hk=dict(va=[[0.5, 0.4], [0.7, 0.3], [0.9, 0.3]]), am=dict(sfx=[['no', 0.5, 0.6], ['no', 0.7, 0.5], ['no', 0.9, 0.5], ['cuoi-xa', 1.6, 0.4, 2.0]]))
shot('s17', dai=4.0, **TT(), hu=[dict(loai='khoi', vi=[-1.6, 1.0, 0], tu=-2, mau=[0.5, 0.6, 0.45]), dict(loai='tap-chat', nv='th2', tu=-2, den=4), dict(loai='suong-den', nv='th2', tu=-5, an=99)], nv=dict(th2=dict(ma=TH2, mau=[0.06, 0.06, 0.06], hd=[dung(A_D, 90, cao=0.6)], khong_chop=False, bieucam=[[0, dict(surprised=1)], [1.6, dict(blink=1)], [1.9, dict(surprised=0.8, sad=0.4)]])), may=[cam('th2', goc=-15, xa=0.9, fov=30)],
     thoai=[noi('kd3', 'th2', 0.8, 'Bom… chưa ném mà… sao đã nổ? Chẳng lẽ… ta bóp mạnh tay quá?', nghi=True)])
shot('s18', dai=4.6, **TT(), nv=dict(ls=dict(ma=LS, hd=[dung(B_D, -90, cao=0.6, p=dict(head=[0, 0.3, 0]))], bieucam_co=dict(sad=0.4, happy=0.5)), th2=dict(ma=TH2, mau=[0.06, 0.06, 0.06], hd=[dung(A_D, 90, cao=0.6)])), hu=[dict(loai='tap-chat', nv='th2', tu=-2, den=5)], may=TD('ls', 'th2', mo='can'),
     thoai=[noi('tsh', 'ls', 0.2, 'Chiêu của Tôn Hạo sư huynh lợi hại quá! Đây là chiêu gì thế? Tự bạo đại pháp? Haizz — ta đã dặn rồi mà: phích lịch đạn không phải lần nào cũng nổ đúng lúc!', to=1.1)])
shot('s19', dai=3.0, **TT(), hu=[HD], **QC, nv=dict(d1=dict(ma='de-tu-huyen-dao-nam', hd=[dung([5.6, 1.4], -100, p=dict(spine=[0.3, 0, 0]))], bieucam_co=dict(happy=1, aa=0.8)), d2=dict(ma='de-tu-huyen-dao-nu', hd=[tt([6.0, 2.2], -120, handR=[-0.1, 1.25, 0.2], fingR='palm')], bieucam_co=dict(happy=1))),
     may=[dict(t=0, vi=[3.2, 1.6, 4.4], nhin=[6.0, 1.3, 1.6], fov=46)], am=dict(sfx=[['cuoi-xa', 0, 0.6, 3.0]]))
shot('s20', dai=2.6, **TT(), hu=[HN], **QC, nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 80)], cam=CU_PHU, bieucam_co=dict(happy=0.3)), vt=dict(ma=VT, hd=[dung([-6.2, -1.8], 80)], bieucam_co=dict(happy=0.5, angry=0.3))), may=[dict(t=0, vi=[-2.6, 1.6, 4.6], nhin=[-5.6, 1.4, 1.6], fov=44)])
shot('s21', dai=3.6, **TT(), hu=[dict(loai='cuon-gio', tam=[-1.6, 0.6, 0], tu=0.3, den=1.6, r=2.0, cao=1.0)], nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau'), tt(CM_V, 80, t0=0.2, handR=[-0.6, 1.3, 0.3], fingR='palm')], bieucam_co=dict(angry=0.9)), th2=dict(ma=TH2, mau=[0.06, 0.06, 0.06], hd=[dict(hd='bi-day', t0=0.4, vi=A_D, huong=90, den=[-5.8, 0.2], bay=1.0, cao=1.5)])),
     may=[dict(t=0, vi=[-1.0, 2.2, 6.4], nhin=[-3.2, 1.2, 0], fov=50)], hk=dict(rung=[[0.3, 0.2]]), am=dict(sfx=[['gio-manh', 0.3, 0.6, 1.2], ['cop', 1.4, 0.4]]))
shot('s22', dai=3.6, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], nhin=[[0, 'nv:ls'], [1.0, 'nv:cm']], bieucam_co=dict(happy=0.6))), may=[cam('ad', goc=-20, xa=1.0, fov=30)],
     thoai=[noi('bc', 'ad', 0.3, 'Hoàng Long đạo hữu — Tôn Hạo tự mình dùng pháp không khéo, cũng chưa thấy được thực lực thật. Hay trận này tính hoà?')])
shot('s23', dai=2.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(angry=0.8))), may=[cam('cm', goc=20, xa=0.8, fov=28)], thoai=[noi('gia', 'cm', 0.2, 'Thua là thua. Hoà ở đâu ra! Tiếp!', to=1.2)])
shot('s24', dai=3.0, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(happy=1, aa=0.3))), may=[cam('ad', goc=20, xa=1.0, fov=30)], thoai=[noi('bc', 'ad', 0.2, 'Không hổ là đại phái năm trăm năm trước! Được — Hứa Mộc, ngươi lên!')])
shot('s25', dai=3.0, **TT(), nv=dict(hm=dict(ma=HM, hd=[di([5.0, 0.6], B_D, 0, 1.6, cao=0.6), dung(B_D, -90, 'om-quyen', cao=0.6, t0=1.6)], bieucam_co=dict(relaxed=0.5))), may=[cam('hm', goc=-25, xa=1.5, fov=34)], chu=[dict(text='Hứa Mộc — Huyền Đạo Tông', kieu='goc', tu=0.4, den=2.8)])
shot('s26', dai=3.0, **TT(), nv=dict(cm=dict(ma=CM, hd=[tt(CM_V, 80, handR=[-0.1, 1.1, 0.4], fingR='fist')], cam=[['ngoc-gian', 'rightHand', dict(den=1.6)]])), hu=[dict(loai='tia-lua', vi=[-5.0, 1.1, -1.4], tu=1.6, mau='lam', n=30, co=0.4)], may=[cam('cm', bo='tayP', goc=-30, xa=0.7, fov=30)], am=dict(sfx=[['tach', 1.6, 0.5]]))
shot('s27', dai=5.0, **TT(), hu=[dict(loai='phap-tran', vi=[0, 0.62, 0], co=3.5, mau='lam', tu=0.4), dict(loai='man-sang', vi=[0, 0.6, 0], r=2.5, tu=1.6, khu=3.4)], nv=dict(ltu=dict(ma=LTU, hd=[dung([-1.0, -0.4], 90, 'sau', cao=0.6)], an=[[0, True], [3.4, False]]), tc=dict(ma=TC, hd=[dung([-1.4, 0.6], 80, 'sau', cao=0.6)], an=[[0, True], [3.4, False]]), tyh=dict(ma=TYH, hd=[dung([-1.2, -1.2], 90, cao=0.6)], an=[[0, True], [3.4, False]])),
     cham=[[1.0, 4.0, 0.55]], may=MAY_DAI, hk=dict(rung=[[1.6, 0.3]]), am=dict(sfx=[['chuong-cao', 0.4, 0.3, 4.0], ['no', 1.6, 0.4]]))
shot('s28', dai=2.6, **TT(), hu=[HN], **QC, nv=dict(vt=dict(ma=VT, hd=[dung([-6.2, -1.8], 80, p=dict(spine=[-0.15, 0, 0]))], bieucam_co=dict(surprised=0.5, happy=0.4))), may=[dict(t=0, vi=[-3.0, 1.6, 2.0], nhin=[-6.2, 1.4, 0.4], fov=46)], am=dict(nen=[['dam-dong', 0.3]]))
shot('s29', dai=2.6, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], khong_chop=True, bieucam_co=dict(surprised=0.4, angry=0.3))), may=[cam('ad', goc=-15, xa=0.75, fov=28)])
shot('s30', dai=2.6, **TT(), nv=dict(tnb=dict(ma=TNB, hd=[dung(TNB_V, -90, p=dict(handR=[-0.15, 0.95, 0.15], fingR='fist'))], khong_chop=True, bieucam_co=dict(happy=0.3, angry=0.5))), hu=[dict(loai='loe-dau', nv='tnb', tu=0.6)], may=[cam('tnb', goc=20, xa=0.7, fov=28)])
BA = dict(ltu=TREN(LTU, [-1.0, -0.4], 90, tay='sau'), tc=TREN(TC, [-1.4, 0.6], 80, tay='sau'), tyh=TREN(TYH, [-1.2, -1.2], 90))
shot('s31', dai=4.0, **TT(), nv=dict(**BA), may=[cam('ltu', goc=-20, xa=1.1, fov=30)], chu=[dict(text='Lữ Tung — ngũ sư huynh, hạch tâm đệ tử', kieu='goc', tu=0.3, den=3.6)], thoai=[noi('tc', 'ltu', 0.6, 'Huyền Đạo Tông? Hừ — hai mươi năm trước Lữ mỗ thua. Lần này — tuyệt đối không!')])
shot('s32', dai=3.0, **TT(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 80)], cam=CU_PHU, nhin=[[0, 'nv:tc']], khong_chop=True, bieucam_co=dict(angry=0.3)), **BA), may=[cam(goc=-20, xa=0.75, fov=28)], thoai=[nghi(0.4, 'Ba người… ta chỉ biết một — nhị sư huynh Trương Cuồng.')])
shot('s33', dai=3.0, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')]), ltu=TREN(LTU, [-1.0, -0.4], 90, tay='sau'), tc=dict(ma=TC, hd=[dung([-1.4, 0.6], 80, 'sau', cao=0.6), dict(hd='dung-kiem', t0=1.0, duong=[[1.0, -1.4, 0.6, 0.6], [1.8, -4.6, 0, -1.2]], lech=-90)]),
     tyh=dict(ma=TYH, hd=[dung([-1.2, -1.2], 90, cao=0.6), dict(hd='dung-kiem', t0=1.0, duong=[[1.0, -1.2, 0.6, -1.2], [1.8, -4.6, 0, -2.2]], lech=-90)])), may=[dict(t=0, vi=[-3.0, 2.0, 4.4], nhin=[-2.4, 1.2, -0.8], fov=48)], thoai=[noi('gia', 'cm', 0.2, 'Lữ Tung — trận này ngươi lên.')])
shot('s34', dai=4.6, **TT(), hu=[HN], **QC, nv=dict(d1=dict(ma='de-tu-hnp', hd=[dung([-6.0, 0.4], 80)], bieucam_co=dict(happy=0.9)), vt=dict(ma=VT, hd=[dung([-6.2, -1.8], 80)], nhin=[[0, 'nv:ltu']], bieucam_co=dict(angry=0.4)), ltu=TREN(LTU, [-1.0, -0.4], 90, tay='sau')),
     may=[cam('d1', goc=25, xa=1.1, fov=32)], thoai=[noi('kd', 'd1', 0.2, 'Lữ Tung! Ngũ sư huynh Lữ Tung! Nghe nói hai mươi năm trước huynh ấy đã tầng sáu — huynh ấy ra trận, Hằng Nhạc thắng chắc!', to=1.1)])
shot('s35', dai=3.0, **TT(), hu=[HD], **QC, nv=dict(d1=dict(ma='de-tu-huyen-dao-nam', hd=[dung([5.6, 1.4], -100)], bieucam_co=dict(surprised=0.6, sad=0.3))), may=[dict(t=0, vi=[3.2, 1.6, 4.4], nhin=[6.0, 1.3, 1.6], fov=46)],
     thoai=[dan(0.2, 'Hai mươi năm trước, Lữ Tung từng rực rỡ trong kỳ giao lưu — dù cuối cùng vẫn thua, nhưng để lại ấn tượng rất sâu.')])
shot('s36', dai=3.6, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(angry=0.4))), may=[cam('ad', goc=-20, xa=1.0, fov=30)], thoai=[noi('bc', 'ad', 0.2, 'Hứa Mộc — ta cho phép ngươi giải phong ấn của sư tổ. Lộ thực lực thật của ngươi ra!', to=1.1)])
shot('s37', dai=4.0, **TT(), hu=[dict(loai='hao-quang', nv='hm', tu=1.6, den=4, mau='vang', manh=0.6)], nv=dict(hm=dict(ma=HM, hd=[dung(B_D, -90, cao=0.6), tt(B_D, -90, t0=0.6, cao=0.6, handR=[-0.2, 1.2, 0.3], handL=[0.2, 1.2, 0.3], fingR='cam', fingL='cam')], cam=[['phu-do', 'upperChest', dict(pos=[0, 0.02, 0.14], tu=1.2)]], bieucam_co=dict(angry=0.5))),
     may=[cam('hm', bo='nguc', goc=-15, xa=1.2, fov=32)], am=dict(sfx=[['huyen-ao', 1.2, 0.3, 2.5]]))
shot('s38', dai=3.0, **TT(), nv=dict(**{k2: dict(v, bieucam_co=dict(surprised=1)) for k2, v in dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')]), ma=dict(ma=MA, hd=[dung(MA_V, 80, 'sau')]), dh=dict(ma=DH, hd=[dung(DH_V, 80, 'sau')])).items()}), may=[dict(t=0, vi=[-2.6, 1.6, -1.6], nhin=[-5.4, 1.5, -1.4], fov=46)])
shot('s39', dai=2.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(surprised=0.8, sad=0.3))), may=[cam('cm', goc=20, xa=0.8, fov=28)], thoai=[noi('gia', 'cm', 0.3, 'Âu Dương đạo hữu… lá bùa này…')])
shot('s40', dai=5.0, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(relaxed=0.3, angry=0.2))), may=[cam('ad', goc=-20, xa=1.0, fov=30)],
     thoai=[noi('bc', 'ad', 0.3, 'Hoàng Long chân nhân — nhân dịp này tại hạ nói rõ một việc. Hôm nay giao lưu — nếu Huyền Đạo Tông ta thắng, ngoài những điều đã hẹn, Hằng Nhạc phải giao Thương Tùng phong cho tệ tông.')])
shot('s41', dai=2.6, **TT(), hu=[HN, HD], **QC, may=[dict(t=0, vi=[0, 4, 12], nhin=[0, 1.4, 0], fov=50)])
shot('s42', dai=2.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], khong_chop=True, bieucam_co=dict(angry=0.8))), may=[cam('cm', goc=-20, xa=0.75, fov=28)], thoai=[noi('gia', 'cm', 0.3, 'Âu Dương đạo hữu — ông đang đùa sao?')])
shot('s43', dai=6.0, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(relaxed=0.2, sad=0.2))), may=[cam('ad', goc=-15, xa=1.0, fov=30, den=dict(fov=28.2))],
     thoai=[noi('bc', 'ad', 0.2, 'Hoàng Long đạo hữu — lá bùa này đạo hữu đã thấy. Linh lực trên đó — không phải thuỷ tổ Nguyên Anh thì không chế nổi. Nhưng thuỷ tổ Nguyên Anh của quý phái… đã toạ hoá cả rồi.')])
shot('s44', dai=3.6, **TT('may-xam'), hu=[HN, HD], **QC, may=[dict(t=0, vi=[0, 6, 14], nhin=[0, 1, 0], fov=52)], thoai=[dan(0.3, 'Nội môn Hằng Nhạc nghe chẳng hiểu mấy — nhưng ai cũng thấy một tảng đá đè nặng trong lòng. Bầu trời như tối lại.')])
shot('s45', dai=3.6, **TT('may-xam'), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(angry=0.7, sad=0.3))), may=[cam('cm', goc=20, xa=0.9, fov=30)], thoai=[noi('gia', 'cm', 0.6, 'Âu Dương đạo hữu — đừng nói bậy. Bằng không — đừng trách Hằng Nhạc không nể tình!')])
shot('s46', dai=4.6, **TT('may-xam'), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(happy=0.3))), may=[cam('ad', goc=20, xa=1.0, fov=30)],
     thoai=[noi('bc', 'ad', 0.2, 'Chính vì nể tình xưa — Huyền Đạo Tông ta mới không cưỡng đoạt, mà để lại cho Hằng Nhạc một phần thể diện qua cuộc giao lưu này.')])
shot('s47', dai=3.0, **TT('may-xam'), nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 80, p=dict(handR=[-0.05, 1.05, 0.14], fingR='palm'))], cam=CU_PHU, khong_chop=True, bieucam_co=dict(surprised=0.5))), may=[cam(goc=-20, xa=0.75, fov=28)],
     thoai=[nghi(0.4, 'Lời Tư Đồ Nam — là thật. Giới tu chân… quả thật chia cấp theo quốc gia.')])
shot('s48', dai=5.0, **TT('may-xam'), nv=dict(ton=dict(ma=TON, hd=[dung(TON_V, 80, 'sau')], khong_chop=True, bieucam_co=dict(sad=0.9, surprised=0.4))), may=[cam('ton', goc=25, xa=0.8, fov=28)],
     thoai=[noi('ton', 'ton', 0.3, 'Xong rồi… xong rồi… thuỷ tổ chết cả rồi… Trước kia Hằng Nhạc còn dựa vào chuyện thuỷ tổ đang ở ngoài mà doạ các phái khác…', to=0.7)])
shot('s49', dai=3.6, **TT('may-xam'), hu=[HN], **QC, nv=dict(cm=dict(ma=CM, hd=[tt(CM_V, 80, handR=[-0.5, 1.4, 0.3], fingR='palm')], bieucam_co=dict(angry=0.9))), may=[cam('cm', goc=-25, xa=1.2, fov=32)], hk=dict(rung=[[0.3, 0.15]]),
     thoai=[noi('gia', 'cm', 0.3, 'Môn nhân Hằng Nhạc — đừng hoảng! Chuyện thật giả — tự có trưởng lão Kết Đan trong môn phân định! Lữ Tung — đánh!', to=1.2)])
BTK = lambda **k: dict(loai='ban-tay-khi', nv='ltu', dich='hm', **k)
shot('s50', dai=4.6, **TT('may-xam'), hu=[BTK(tu=0.6, chop=3.0)], nv=dict(ltu=dict(ma=LTU, hd=[tt([-1.0, -0.4], 90, cao=0.6, handR=[-0.1, 1.4, 0.5], fingR='sword')], bieucam_co=dict(angry=0.7)), hm=TREN(HM, B_D, -90)), cham=[[0.6, 3.6, 0.5]], may=MAY_DAI, am=dict(sfx=[['no', 0.6, 0.3]]))
CAU = [dict(loai='loe-diem', vi=[1.2 - i * 0.2, 1.4 + (i % 2) * 0.4, -0.6 + i * 0.25], tu=0.6 + i * 0.1, mau='vang', co=0.3) for i in range(6)]
shot('s51', dai=3.0, **TT('may-xam'), hu=[BTK(tu=-5, chop=-4)] + CAU, nv=dict(hm=dict(ma=HM, hd=[tt(B_D, -90, cao=0.6, handR=[-0.2, 1.0, 0.35], fingR='palm')]), ltu=TREN(LTU, [-1.0, -0.4], 90)), may=[cam('hm', goc=-30, xa=1.6, fov=36)], am=dict(sfx=[['chuong-cao', 0.6, 0.2]]))
shot('s52', dai=3.6, **TT('may-xam'), hu=[BTK(tu=-5, chop=-4), dict(loai='cuon-gio', tam=[0.4, 0.6, 0], tu=0.6, den=2.6, r=2.4, cao=1.6)] + CAU, nv=dict(ltu=dict(ma=LTU, hd=[tt([-1.0, -0.4], 90, cao=0.6, handR=[-0.3, 1.3, 0.2], fingR='palm')], bieucam_co=dict(happy=0.3, angry=0.5)), hm=TREN(HM, B_D, -90)), cham=[[0.4, 2.6, 0.5]], may=MAY_DAI)
shot('s53', dai=3.0, **TT('may-xam'), hu=[dict(loai='va-cham', vi=[0.6, 1.6, 0], mau='vang', co=4, tu=0.4), dict(loai='bui-no', vi=[0.6, 0.6, 0], tu=0.4, co=2.0, mau=[1, 0.85, 0.4])], nv=dict(hm=dict(TREN(HM, B_D, -90), bieucam_co=dict(angry=0.8)), ltu=TREN(LTU, [-1.0, -0.4], 90)), cham=[[0.2, 1.4, 0.5]], may=MAY_DAI, hk=dict(va=[[0.4, 0.6]], loe=[[0.4, 0.4]]),
     thoai=[noi('tsh', 'hm', 0.1, 'Nổ!', to=1.2)], am=dict(sfx=[['no', 0.4, 0.8]]))
shot('s54', dai=3.6, **TT('may-xam'), hu=[BTK(tu=-5, chop=0.8)], nv=dict(ltu=dict(ma=LTU, hd=[tt([-1.0, -0.4], 90, cao=0.6, handR=[-0.1, 1.2, 0.5], fingR='fist')], bieucam_co=dict(angry=0.6, happy=0.3)), hm=dict(ma=HM, hd=[tt(B_D, -90, cao=0.6, spine=[0.3, 0, 0], handR=[-0.2, 1.5, 0.2], handL=[0.2, 1.5, 0.2], fingR='palm', fingL='palm')], bieucam_co=dict(sad=0.8, aa=0.5))),
     cham=[[1.0, 3.0, 0.5]], may=[cam('ltu', goc=-25, xa=1.4, fov=34)], thoai=[noi('tc', 'ltu', 0.2, 'Trò vặt!', to=1.2)])
shot('s55', dai=6.0, **TT('may-xam'), hu=[BTK(tu=-5, chop=-4), dict(loai='rong-tim', tam=[1.6, 3.0, 0.0], r=1.8, tu=1.4, den=6.0, mau=[1, 0.15, 0.1], mau2=[1, 0.5, 0.3], co=0.25), dict(loai='vat', ten='phu-do', vi=[1.6, 1.9, 0.5], tu=0.6)],
     nv=dict(hm=dict(ma=HM, hd=[tt(B_D, -90, cao=0.6, handR=[-0.1, 1.3, 0.45], handL=[0.1, 1.3, 0.45], fingR='sword', fingL='sword')], bieucam_co=dict(angry=1, sad=0.4))), cham=[[0.8, 5.0, 0.5]], may=[dict(t=0, vi=[3.6, 2.0, 3.6], nhin=[1.6, 2.0, 0], fov=46)],
     am=dict(sfx=[['huyen-ao', 0.6, 0.3, 5.0]]))
shot('s56', dai=3.6, **TT('may-xam'), hu=[dict(loai='loe-diem', vi=[1.6, 2.2, 0.5], tu=0.3, mau='trang', co=3.0), dict(loai='va-cham', vi=[0.4, 2.4, 0], mau='trang', co=3, tu=0.6)], nv=dict(hm=TREN(HM, B_D, -90), ltu=TREN(LTU, [-1.0, -0.4], 90)), cham=[[0.4, 2.6, 0.5]], may=MAY_DAI, hk=dict(loe=[[0.3, 1.0]]), am=dict(sfx=[['chuong-cao', 0.3, 0.6, 1.5]]))
shot('s57', dai=3.0, **TT('may-xam'), nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 80, p=dict(handR=[-0.2, 0.9, 0.05], fingR='fist'))], cam=CU_PHU, khong_chop=True, bieucam_co=dict(surprised=0.9))), may=[cam(goc=-15, xa=0.7, fov=28)],
     thoai=[nghi(0.4, 'Tờ phù này — trong túi trữ vật của ta cũng có một tờ!')])
shot('s58', dai=4.0, **TT('may-xam'), hu=[dict(loai='phi-kiem', duong=[[0.6, -1.0, 1.6, -0.4], [1.6, 0, 5, -2], [2.6, 1.6, 1.6, 0]], mau='trang', co=1.6), dict(loai='phi-kiem', duong=[[0.6, -1.0, 1.6, -0.4], [1.6, 0, 5, 2], [2.8, 1.6, 1.6, 0]], mau='trang', co=1.6)],
     nv=dict(ltu=dict(ma=LTU, hd=[tt([-1.0, -0.4], 90, cao=0.6, handR=[-0.6, 1.3, 0.3], fingR='palm')], bieucam_co=dict(angry=0.7))), cham=[[1.0, 3.0, 0.5]], may=[dict(t=0, vi=[-3.0, 2.0, 5.0], nhin=[0, 2.6, 0], fov=52)], thoai=[noi('tc', 'ltu', 0.2, 'Linh bảo!', to=1.1)], am=dict(sfx=[['vut-nhanh', 0.6, 0.5, 2.0]]))
shot('s59', dai=5.6, **TT('may-xam'), hu=[dict(loai='kiem-quang', a=[6.8, 1.6, 3.0], b=[0.4, 2.2, 0], tu=1.0, den=1.8, mau='tim'), dict(loai='va-cham', vi=[0.4, 2.2, 0], mau='tim', co=3, tu=1.8), dict(loai='tia-lua', vi=[0.4, 2.2, 0], tu=1.8, mau='trang', n=60, co=1.0),
     dict(loai='phi-kiem', duong=[[0, 0, 4, -1], [1.8, 0.4, 2.2, 0], [1.81, 0.4, 2.2, 0]], mau='trang', co=1.6, den=1.8)], cham=[[0.6, 4.6, 0.5]], may=[dict(t=0, vi=[2.0, 2.4, 7.0], nhin=[2.0, 2.0, 0], fov=54)], hk=dict(loc='contrast(1.15)', va=[[1.8, 0.5]]),
     am=dict(sfx=[['vut-nhanh', 1.0, 0.5], ['keng', 1.8, 0.7], ['keng', 2.0, 0.4]]))
shot('s60', dai=3.0, **TT('may-xam'), hu=[dict(loai='vet-mau', a=[-1.0, 0.0], b=[-0.6, -0.2], n=2)], nv=dict(ltu=dict(ma=LTU, hd=[dung([-1.0, -0.4], 90, cao=0.6), tt([-1.0, -0.4], 90, t0=0.3, cao=0.6, spine=[0.4, 0, 0], handR=[-0.05, 1.0, 0.2], fingR='fist')], bieucam=[[0.3, dict(surprised=0.9, sad=0.6, aa=0.6)]])), may=[cam('ltu', goc=-25, xa=0.9, fov=30)], hk=dict(va=[[0.3, 0.3]]))
shot('s61', dai=3.6, **TT('may-xam'), hu=[dict(loai='hao-quang', nv='cm', tu=0, den=3.6, mau='tim', manh=0.6)], nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(angry=1)), ma=dict(ma=MA, hd=[tt(MA_V, 80, handR=[-0.2, 1.2, 0.4], fingR='fist')], cam=[['kiem-bac', 'rightHand', dict(scale=3)]], bieucam_co=dict(angry=1))),
     may=[cam('cm', goc=-25, xa=1.2, fov=32)], hk=dict(rung=[[0.2, 0.3]]), thoai=[noi('gia', 'cm', 0.3, 'Huyền Đạo Tông — đừng khinh người quá đáng!', to=1.3)])
shot('s62', dai=3.0, **TT('may-xam'), nv=dict(tc=dict(ma=TC, hd=[dung([-4.6, -1.2], 80, 'sau')], nhin=[[0, 'nv:tnb']], bieucam_co=dict(angry=0.5)), tyh=dict(ma=TYH, hd=[dung([-4.6, -2.2], 80)], nhin=[[0, 'nv:tnb']], bieucam_co=dict(angry=0.4)), tnb=dict(ma=TNB, hd=[dung(TNB_V, -90)])),
     may=[dict(t=0, kieu='ots', nv='tc', doi='tnb')], thoai=[dan(0.4, 'Tiếng hừ vừa rồi — là của hắn.')])
shot('s63', dai=3.6, **TT('may-xam'), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau'), dung(AD_V, 60, 'sau', t0=0.2, tu_huong=-90, xoay=0.4), dung(AD_V, -90, 'sau', t0=1.4, tu_huong=60, xoay=0.4)], bieucam_co=dict(sad=0.4, happy=0.3))), may=[cam('ad', goc=-20, xa=1.0, fov=30)],
     thoai=[noi('bc', 'ad', 1.6, 'Trận thứ ba — Hằng Nhạc thắng. Còn chuyện vừa rồi, lão phu…')])
shot('s64', dai=4.0, **TT('may-xam'), hu=[HD], **QC, nv=dict(tnb=dict(ma=TNB, hd=[di(TNB_V, [4.6, 0.6], 0, 2.4), dung([4.6, 0.6], -90, 'sau', t0=2.4)], bieucam_co=dict(angry=0.3, happy=0.4))), may=[dict(t=0, vi=[3.0, 0.8, -0.6], nhin=[5.4, 1.6, 1.6], fov=44)],
     thoai=[noi('tdn', 'tnb', 2.0, 'Lão già Âu Dương — khỏi nói nhảm. Cái Hằng Nhạc này — chẳng qua cũng chỉ thế!')])
shot('s65', dai=4.6, **TT('may-xam'), hu=[dict(loai='vet-nut', vi=[4.6, 0.61, 0.6], huong=180, dai=16, tu=0.4, toc=1.4), dict(loai='bui-no', vi=[4.6, 0, 0.6], tu=0.4, co=1.4), dict(loai='bui-no', vi=[0, 0.6, 0.4], tu=1.2, co=1.2), dict(loai='bui-no', vi=[-4.0, 0, 0.2], tu=1.8, co=1.2)],
     nv=dict(tnb=dict(ma=TNB, hd=[dung([4.6, 0.6], -90, 'sau', p=dict(footR=[-0.1, 0.3, 0.1]))], bieucam_co=dict(angry=0.5))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[0, 6, 9], nhin=[0, 0.6, 0.4], fov=52)], hk=dict(rung=[[0.4, 0.6]]), am=dict(sfx=[['no', 0.4, 0.7], ['go-duc', 0.5, 0.6, 2.0]]))
shot('s66', dai=5.0, **TT('may-xam'), hu=[HN, HD, dict(loai='vet-nut', vi=[4.6, 0.61, 0.6], huong=180, dai=16, tu=-5, toc=0.1)], **QC, nv=dict(tnb=dict(ma=TNB, hd=[dung([4.6, 0.6], -90, 'sau')]), cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')]), ma=dict(ma=MA, hd=[dung(MA_V, 80)], cam=[['kiem-bac', 'rightHand', dict(scale=3)]])),
     may=[dict(t=0, vi=[0, 5, 12], nhin=[0, 1, 0], fov=50, den=dict(vi=[0, 7, 16], fov=54))], hk=dict(fade_ra=0.6), chu=[dict(text='Hết lô chương 41–50', kieu='giua', tu=3.8, den=5.0)],
     thoai=[dan(0.3, 'Năm trăm năm trước — Hằng Nhạc thống lĩnh giới tu chân Triệu quốc. Hôm nay, có người đứng trên chính đất của họ mà nói: chẳng qua cũng chỉ thế.')], am=dict(sfx=[['trong', 3.6, 0.6]], nhac='cang', nhac_to=0.4))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-25', tieu_de='Tiên Nghịch — Tập 25: Tự bạo', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
