# Sinh shot Tập 7 "Tiên phù" (Chương 11–12) theo kich-ban/tap-07.md. Chạy: python shot/tap-07/_viet.py
# Bối cảnh: 'trong-nha' (hai giường: VL trái [-0.9,·,-0.8], TH phải [1.4,·,-0.8], bàn + đèn dầu [0.25,·,-2.0]) · 'hnp-khu' (Tạp Vụ Xứ (-6,-4.2), cửa z≈-2.2)
# 'kho-chum' (10 chum khổng lồ, cửa z=5) · 'dong-mon' (cổng x=0, ra ngoài +x) · 'suoi-nui' (đá ngồi (0.6,0.2,-0.6), chỗ múc (-1,1.1), suối qua (0,1.8))
# 'duong-nui' (lối dọc x, khe đá vắng (-3,-0.2,-2)) · 'hoc-giau' (gốc cổ thụ (0.4,·,-2.2), 3 hốc z=-0.9) · 'chinh-vien' (cổng z=9, cây (-5.8,·,2), cành (-4.6,2.48,2.1))
# 'vuon-thuoc' (cổng x=-5 z=3.8, nhà góc (4.5,·,-6.6) cửa sổ nhìn +z, cây héo sát cổng khi bc.heo)
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
from _chung import ten
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
def di(tu, den, t0, t1, **k): return dict(hd='di', tu=tu, den=den, t0=t0, t1=t1, **k)
def cam(nv, bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def dan(at, text, **k): return dict(vai='dan', at=at, text=text, **k)
def nghi(at, text, nv='vl'): return dict(vai='vl', nv=nv, at=at, text=text, nghi=True)
VL, TH, LUU, TON, BY, KD = 'vuong-lam-15t-ao-xam', 'truong-ho', 'hoang-thu-lang', 'ton-dai-tru', 'bach-y-de-tu', 'ky-danh-de-tu'
PHONG = dict(boicanh='trong-nha', gio='dem', bc=dict(hai_giuong=True, cuaSang='#2a3048'))
VL_G = lambda tay='dui', **k: dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.8], 90, tay, **k)])
TH_G = lambda tay='dui', **k: dict(ma=TH, hd=[ngoi([1.4, 0.48, -0.8], -90, tay, **k)])
HK = lambda gio='sang': dict(boicanh='hnp-khu', gio=gio)
DON = [['don-ganh', 'rightShoulder', dict(pos=[0, 0.06, 0])]]
THUNG = [['thung', 'rightHand', dict(pos=[0, -0.02, 0])]]
KHOAI = [['khoai', 'rightHand']]
BUI = dict(loai='bui-nang')

# ---------- A. nhắc tập trước + tiêu đề ----------
shot('s01', dai=3.0, **HK('trua'), nv=dict(luu=dict(ma=LUU, hd=[ngoi([-6.0, 0.42, -1.2], 0, 'dui', p=dict(handR=[-0.2, 1.1, 0.35], fingR='sword'))], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.3, blink=0.4)),
     vl=dict(ma=VL, hd=[dung([-5.8, 0.4], 180, 'om-sach')], cam=[['ao-xam', 'leftHand', dict(pos=[0.05, 0.02, 0.1])]])), hu=[dict(loai='ghe', vi=[-6.0, 0, -1.2], cao=0.42)],
     may=[dict(t=0, vi=[-3.6, 1.5, 2.6], nhin=[-6, 1.0, -0.6], fov=42)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, "Bị loại khỏi khảo hạch, Vương Lâm nhảy vực… được phá lệ nhận làm ký danh đệ tử — kẻ mà cả phái gọi là 'nhờ tự sát mới vào được'.")])
shot('s02', dai=2.6, boicanh='hang', gio='sang', hu=[dict(loai='vat', ten='hat-chau', vi=[-1.0, 0.1, 1.0]), dict(loai='suong', vi=[-1.0, 0.1, 1.0], tu=0)], may=[dict(t=0, vi=[-0.75, 0.3, 1.3], nhin=[-0.95, 0.06, 1.02], fov=28)],
     hk=dict(loc='sepia(0.35)'), thoai=[dan(0.2, 'Cậu giữ một bí mật: hạt châu đá cứu mạng mình.')])
shot('s03', dai=2.8, **PHONG, nv=dict(th=TH_G('trao', p=dict(spine=[0.25, 0, 0])), vl=VL_G('an')), may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)], hk=dict(loc='sepia(0.35)'),
     thoai=[dict(vai='th', nv='th', at=0.2, vong=True, text="…'Hoàng Thử Lang' ở Tạp Vụ Xứ chẳng coi bọn ký danh là người!")])
shot('s04', dai=2.6, **PHONG, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 7: Tiên phù', kieu='tieu-de', tu=0.2, den=2.4)],
     am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nen=[['de', 0.15]], nhac='im'))

# ---------- B. đêm đầu ----------
shot('s05', dai=4.0, **PHONG, nv=dict(vl={**VL_G('an'), 'cam': KHOAI, 'nhin': [[0, 'nv:th']], 'bieucam_co': dict(angry=0.2)}, th={**TH_G('dui'), 'nhin': [[0, 'nv:vl']], 'bieucam': [[1.0, dict(angry=0.6)]]}),
     may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)],
     thoai=[dict(vai='vl', nv='vl', at=0.3, text='Hoàng Thử Lang?'), dict(vai='th', nv='th', text='Cái gã coi việc ký danh đấy! Hắn cũng là ký danh thôi, nhưng được học tiên pháp rồi — mặc áo vàng, mặt như chó sói con. Bọn tôi sau lưng đều gọi thế.')],
     am=dict(nen=[['de', 0.1]]))
shot('s06', dai=3.0, **PHONG, nv=dict(vl={**VL_G('dui'), 'nhin': [[0, 'nv:th']]}, th={**TH_G('dui'), 'bieucam': [[1.4, dict(surprised=0.8, aa=0.5)]]}), may=[cam('vl', goc=40, xa=0.9, fov=32)],
     thoai=[dict(vai='vl', nv='vl', at=0.2, text='Hôm nay gặp rồi. Hắn bảo từ mai mỗi ngày gánh đầy mười chum, không thì khỏi ăn.')])
shot('s07', dai=3.6, **PHONG, nv=dict(th={**TH_G('dui', p=dict(spine=[0.2, 0, 0])), 'nhin': [[0, 'nv:vl']], 'bieucam_co': dict(sad=0.5)}, vl=VL_G('dui')), may=[cam('th', goc=-35, xa=1.0, fov=32)],
     thoai=[dict(vai='th', nv='th', at=0.4, text='Huynh đệ… trước đây huynh có thù với hắn à?'), dict(vai='vl', nv='vl', text='Không. Sao thế?')])
shot('s08', dai=4.2, **PHONG, nv=dict(th={**TH_G('dui'), 'hd': [ngoi([1.4, 0.48, -0.8], -90, 'dui', p=dict(handL=[0.1, 0.9, 0.35], handR=[-0.1, 0.9, 0.35], fingL='om', fingR='om')), ngoi([1.4, 0.48, -0.8], -90, 'dui', t0=1.6, p=dict(handL=[0.75, 1.2, 0.2], handR=[-0.75, 1.2, 0.2], fingL='palm', fingR='palm'))], 'nhin': [[0, 'nv:vl']], 'bieucam': [[1.6, dict(happy=0.3, sad=0.4)]]},
     vl={**VL_G('dui'), 'gat': [[1.0, 0.15]], 'nhin': [[0, 'nv:th']]}), may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)],
     thoai=[dict(vai='th', nv='th', at=0.3, text='Huynh tưởng chum ở đây bằng cái vại nhà mình à? Chum của hắn — to bằng cả cái phòng này. Mười chum!')], am=dict(sfx=[['tach', 3.4, 0.2]]))
shot('s09', dai=4.6, **PHONG, nv=dict(th=dict(ma=TH, hd=[ngoi([1.4, 0.48, -0.8], -90, 'trao', p=dict(spine=[0.3, 0, 0])), dict(hd='nam', t0=2.8, vi=[1.4, -0.3], huong=180, cao=0.48, nghieng=True)], nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.5)), vl=VL_G('dui')),
     hu=[dict(loai='vat', ten='khoai', vi=[0.35, 0.66, -1.9]), dict(loai='vat', ten='khoai', vi=[0.15, 0.66, -2.05], rot=[0, 1, 0])], may=[cam('th', goc=-30, xa=1.5, cao=0.1, fov=38)],
     thoai=[dict(vai='th', nv='th', at=0.2, text='Khoai này tôi không lấy đâu, huynh giữ mà ăn. Tôi đoán huynh bốn năm ngày được một bữa là may. Mấy chỗ có quả dại trong núi bị người cũ chiếm cả rồi… mai tôi ăn quả dại của tôi.')])
shot('s10', dai=3.6, **PHONG, nv=dict(vl={**VL_G('dui'), 'bieucam': [[0, dict(angry=0.8)], [2.0, dict(sad=0.5, angry=0.2)]], 'nhin': [[0, [0.25, 0.7, -2.0]]]}), may=[cam('vl', goc=60, xa=0.7, fov=28)],
     hk=dict(fade_ra=0.5), thoai=[nghi(0.5, 'Nhịn. Vì cha mẹ… nhịn.')], am=dict(sfx=[['vut-nhanh', 3.0, 0.2, 0.3]]))
# ---------- C. ngày gánh nước đầu tiên ----------
shot('s11', dai=3.0, **HK('chang-vang'), nv=dict(vl=dict(ma=VL, hd=[di([-10, 1.2], [-5.6, 0.4], 0, 2.2), dung([-5.6, 0.4], 180, t0=2.2)])), may=[dict(t=0, vi=[-2.5, 1.6, 5], nhin=[-6, 1.0, -1.5], fov=44)],
     chu=[dict(text='Hằng Nhạc Phái — Tạp Vụ Xứ', kieu='goc', tu=0.3, den=3.0)], am=dict(sfx=[['ga-gay', 0.2, 0.3]], nen=[['gio', 0.12]]))
shot('s12', dai=3.4, **HK('chang-vang'), nv=dict(luu=dict(ma=LUU, hd=[di([-6.0, -2.4], [-6.0, -1.1], 0, 0.9), dung([-6.0, -1.1], 180, 'sau', t0=0.9)], nhin=[[0.9, 'nv:vl']], bieucam_co=dict(angry=0.3, blink=0.45)), vl=dict(ma=VL, hd=[dung([-5.6, 0.4], 180)], nhin=[[0, 'nv:luu']])),
     may=[dict(t=0, vi=[-4.2, 1.5, 1.6], nhin=[-6, 1.2, -1.3], fov=38)], thoai=[dict(vai='luu', nv='luu', at=1.0, text='Cũng biết đúng giờ đấy. Vào lấy thùng. Ra Đông Môn, trong núi có mạch suối — gánh ở đó.')], am=dict(sfx=[['go', 0.0, 0.3]]))
ten(S, 's12', "Lưu sư huynh — 'Hoàng Thử Lang'", tu=1.0)
shot('s13', dai=5.6, **HK('sang'), nv=dict(luu=dict(ma=LUU, hd=[dict(hd='toa-thien', vi=[-3.6, 1.0], huong=90)]), vl=dict(ma=VL, hd=[dung([-6.4, 2.6], 70)], cam=THUNG, nhin=[[0, 'nv:luu']])),
     hu=[dict(loai='tho-nap', nv='luu', tu=1.6, den=5.6, manh=0.75), BUI], cham=[[1.6, 4.0, 0.45]], may=[dict(t=0, vi=[-8.6, 1.0, 1.4], nhin=[-3.6, 0.9, 1.0], fov=34)], hk=dict(loc='saturate(1.1) brightness(1.05)'),
     am=dict(sfx=[['gio', 1.6, 0.3, 2.4], ['chuong-cao', 1.8, 0.15, 2.5]]))
shot('s14', dai=2.4, **HK('sang'), nv=dict(vl=dict(ma=VL, hd=[dung([-6.4, 2.6], 70)], cam=THUNG, nhin=[[0, [-3.6, 1.2, 1.0]]], bieucam=[[0, dict(surprised=0.4, aa=0.25)], [1.6, dict(neutral=1)]])), may=[cam('vl', goc=40, xa=0.75, fov=30)],
     thoai=[nghi(0.3, 'Đó… là tu luyện.')])
shot('s15', dai=3.6, boicanh='kho-chum', gio='sang', nv=dict(vl=dict(ma=VL, hd=[dung([-7.0, -0.9], 180, p=dict(head=[-0.35, 0, 0])), dict(hd='tu-the', t0=1.6, vi=[-7.0, -0.9], huong=180, p=dict(handR=[-0.1, 1.2, 0.45], fingR='fist', head=[-0.3, 0, 0]))], bieucam=[[2.2, dict(happy=0.2, sad=0.5)]])),
     may=[dict(t=0, vi=[-4.0, 0.55, -0.7], nhin=[-7.0, 1.7, -2.5], fov=48)], am=dict(sfx=[['go-duc', 1.8, 0.5]]))
shot('s16', dai=3.0, boicanh='dong-mon', gio='sang-suong', nv=dict(vl=dict(ma=VL, hd=[di([-6, 0], [5, 0], 0, 3.0, tay='ganh')], cam=DON)), may=[dict(t=0, vi=[-2.5, 1.5, 6], nhin=[0.5, 1.6, 0], fov=44)], am=dict(sfx=[['go', 0.6, 0.15], ['go', 1.4, 0.15], ['go', 2.2, 0.15]]))
SUOI = dict(boicanh='suoi-nui', gio='sang')
shot('s17', dai=4.4, **SUOI, nv=dict(vl=dict(ma=VL, hd=[di([-7, 4.6], [-1.4, 3.6], 0, 3.0, tay='ganh'), dung([-1.4, 3.6], 100, 'ganh', t0=3.0)], cam=DON)), hu=[BUI], may=[dict(t=0, vi=[2.4, 1.5, 4.8], nhin=[-2.2, 0.6, 1.6], fov=48)],
     thoai=[dan(0.3, 'Mạch suối rất xa. Cảnh đẹp như tiên cảnh… nhưng Vương Lâm không có thời gian ngắm.')], am=dict(nen=[['suoi', 0.25], ['chim', 0.08]]))
shot('s18', dai=2.6, **SUOI, nv=dict(vl=dict(ma=VL, hd=[dict(hd='mu-nuoc', vi=[-1.0, 3.2], huong=180, chuky=1.2), dict(hd='di', t0=1.6, tu=[-1.0, 3.2], den=[-1.6, 3.9], t1=2.6, tay='ganh')], cam=[['don-ganh', 'rightShoulder', dict(pos=[0, 0.06, 0])]])),
     may=[dict(t=0, vi=[0.9, 1.0, 4.8], nhin=[-1.0, 0.6, 3.0], fov=40)], am=dict(sfx=[['nuoc', 0.3, 0.4], ['go', 1.8, 0.2]]))
shot('s19', dai=3.6, boicanh='duong-nui', gio='sang', nv=dict(vl=dict(ma=VL, hd=[di([6, 0.1], [-2, 0.1], 0, 3.6, tay='ganh', chuky=1.5)], cam=DON, bieucam_co=dict(sad=0.4, angry=0.3))), may=[dict(t=0, vi=[-5, 0.6, 3.2], nhin=[2, 1.5, 0], fov=44)])
shot('s20', dai=3.0, boicanh='kho-chum', gio='sang', nv=dict(vl=dict(ma=VL, hd=[dict(hd='tu-the', vi=[-3.5, -0.7], huong=180, p=dict(handL=[0.15, 1.7, 0.45], handR=[-0.15, 1.7, 0.45], fingL='cam', fingR='cam', spine=[-0.1, 0, 0]))], cam=[['thung', 'rightHand', dict(rot=[2.2, 0, 0])]])),
     may=[dict(t=0, vi=[-2.2, 1.9, 0.8], nhin=[-3.5, 1.4, -2.6], fov=40)], am=dict(sfx=[['nuoc', 0.6, 0.5]]))
shot('s21', dai=3.4, boicanh='duong-nui', gio='hoang-hon', nv=dict(vl=dict(ma=VL, hd=[di([4, 0.1], [0.5, 0.1], 0, 2.0, tay='ganh', chuky=1.9), dict(hd='tu-the', t0=2.0, vi=[0.5, 0.1], huong=-90, p=dict(spine=[0.6, 0, 0], handL=[0.15, 0.6, 0.35], handR=[-0.15, 0.6, 0.35]))], cam=DON, bieucam_co=dict(sad=0.6))),
     may=[dict(t=0, vi=[-3.5, 1.2, 3.6], nhin=[1.5, 1.0, 0], fov=42)], chu=[dict(text='Hoàng hôn', kieu='goc', tu=0.3, den=3.4)], thoai=[dan(0.4, 'Tới hoàng hôn, cậu mới đổ đầy được một chum.')])
shot('s22', dai=3.4, boicanh='duong-nui', gio='hoang-hon', nv=dict(vl=dict(ma=VL, hd=[dung([-3.0, -2.0], 0, tu_huong=-90), dict(hd='tu-the', t0=2.2, vi=[-3.0, -2.0], huong=0, p=dict(handR=[-0.05, 1.2, 0.18], fingR='cam'))], nhin=[[0, [-6, 1.3, -2]], [0.8, [0, 1.3, -2]], [1.5, [-3, 1.3, 2]]])),
     hu=[dict(loai='vat', ten='thung', vi=[-2.7, 0, -1.8])], may=[dict(t=0, vi=[-1.2, 1.3, -0.4], nhin=[-3.0, 1.0, -2.0], fov=40)], am=dict(nen=[['gio', 0.15]]))
shot('s23', dai=4.6, boicanh='duong-nui', gio='hoang-hon', hu=[dict(loai='vat', ten='thung', vi=[-2.7, 0, -1.8]), dict(loai='vat', ten='hat-chau-5', vi=[-2.7, 0.18, -1.8]), dict(loai='loe-diem', vi=[-2.7, 0.3, -1.8], tu=0.6, mau='lam', co=0.6), dict(loai='suong', vi=[-2.7, 0.3, -1.8], tu=0.6)],
     may=[dict(t=0, vi=[-2.35, 0.75, -1.45], nhin=[-2.7, 0.2, -1.8], fov=30)], am=dict(sfx=[['chuong-cao', 0.6, 0.2, 1.5], ['nuoc', 1.6, 0.3]]))
shot('s24', dai=4.2, boicanh='duong-nui', gio='hoang-hon', nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[-3.0, -2.0], huong=0, quy=0.01, p=dict(handL=[0.05, 1.35, 0.2], handR=[-0.05, 1.35, 0.2], fingL='cam', fingR='cam')), dict(hd='quy', t0=1.2, vi=[-3.0, -2.0], huong=0, quy=0.01, p=dict(spine=[-0.15, 0, 0])), dict(hd='quy', t0=2.6, vi=[-3.0, -2.0], huong=0, quy=0.01, p=dict(handR=[-0.05, 1.2, 0.18], fingR='palm'))],
     bieucam=[[1.2, dict(relaxed=0.6, blink=0.6)], [2.6, dict(happy=0.5)]])), may=[cam('vl', goc=25, xa=1.0, fov=34)], thoai=[nghi(1.3, 'Không bằng sương… nhưng vẫn là bảo bối!'), nghi(3.0, 'Tuyệt đối không để ai biết.')])
shot('s25', dai=3.0, boicanh='duong-nui', gio='chang-vang', nv=dict(vl=dict(ma=VL, hd=[di([5, 0.1], [-3, 0.1], 0, 3.0, tay='ganh', chuky=0.9)], cam=DON, bieucam_co=dict(happy=0.3))), may=[dict(t=0, vi=[-5, 0.9, 3.6], nhin=[1, 1.0, 0], fov=44)], thoai=[dan(0.3, 'Hôm ấy, cậu đổ đầy một chum rưỡi.')])
shot('s26', dai=3.8, **PHONG, nv=dict(vl=dict(ma=VL, hd=[di([0.4, 1.6], [-0.9, -0.4], 0, 1.4, chuky=1.5, p=dict(spine=[0.35, 0, 0])), dict(hd='nam', t0=1.4, vi=[-0.9, -0.3], huong=180, cao=0.48)], bieucam=[[2.6, dict(happy=0.4)]]),
     th=dict(ma=TH, hd=[di([0.6, 2.0], [0.8, 0.2], 0.8, 2.0), dung([0.8, 0.2], 150, 'trao', t0=2.0)], nhin=[[2.0, 'nv:vl']], bieucam_co=dict(sad=0.4))), may=[dict(t=0, vi=[0.3, 1.5, 2.0], nhin=[0.0, 0.8, -0.8], fov=46)],
     thoai=[dict(vai='th', nv='th', at=2.2, text='Huynh đệ… cho tôi… hai củ thôi.')], am=dict(sfx=[['cop', 1.5, 0.3]]))
# ---------- D. một tháng ----------
shot('s27', dai=2.6, **HK('chieu'), may=[dict(t=0, vi=[0, 1.6, 3.5], nhin=[2, 2.2, -6], fov=44)], chu=[dict(text='Một tháng sau', kieu='goc', tu=0.2, den=2.6)], hu=[dict(loai='la-bay', n=60, tam=[2, 3, -5], r=4, toc=2)], hk=dict(toc=[0, 2.6, 0.5, 0.5]))
shot('s28', dai=4.4, boicanh='rung', gio='sang', nv=dict(th=dict(ma=TH, hd=[dict(hd='tu-the', vi=[0, 0.5], huong=90, p=dict(handL=[0.05, 1.75, 0.15], handR=[-0.05, 1.8, 0.15], fingL='fist', fingR='fist', spine=[-0.2, 0, 0])), dict(hd='tu-the', t0=0.9, vi=[0, 0.5], huong=90, p=dict(handL=[0.05, 0.75, 0.5], handR=[-0.05, 0.8, 0.5], fingL='fist', fingR='fist', spine=[0.5, 0, 0]), tron=0.12),
     dict(hd='tu-the', t0=2.2, vi=[0, 0.5], huong=90, p=dict(handL=[0.05, 1.75, 0.15], handR=[-0.05, 1.8, 0.15], fingL='fist', fingR='fist', spine=[-0.2, 0, 0])), dict(hd='tu-the', t0=3.1, vi=[0, 0.5], huong=90, p=dict(handL=[0.05, 0.75, 0.5], handR=[-0.05, 0.8, 0.5], fingL='fist', fingR='fist', spine=[0.5, 0, 0]), tron=0.12)], cam=[['bua', 'rightHand']])),
     hu=[dict(loai='dong-cui', vi=[1.2, 0, -0.6], huong=20), dict(loai='tia-lua', vi=[0.75, 0.3, 0.5], tu=1.02, mau='vang', n=20, co=0.4), dict(loai='tia-lua', vi=[0.75, 0.3, 0.5], tu=3.22, mau='vang', n=20, co=0.4)],
     may=[dict(t=0, vi=[2.2, 1.3, 3.2], nhin=[0.3, 1.0, 0.4], fov=40)], hk=dict(va=[[1.02, 0.3], [3.22, 0.3]]), thoai=[dan(0.3, 'Trương Hổ chặt củi đã ba năm. Ba năm trước, ba bốn ngày cậu ta mới được một bữa; giờ thì hai ngày.')])
ten(S, 's28', 'Trương Hổ — ký danh, việc chặt củi', tu=0.3)
shot('s29', dai=5.6, **HK('trua'), nv=dict(k1=dict(ma=KD, hd=[di([-8, 1.2], [-2, 1.2], 0, 5.6, tay='ganh')], cam=DON), k2=dict(ma=KD, mau=[0.55, 0.55, 0.55], hd=[di([-9.5, 2.2], [-4, 2.2], 0, 5.6, tay='xach-thung')], cam=THUNG),
     dt=dict(ma='de-tu-hnp', hd=[dict(hd='toa-thien', vi=[2.5, -1.0], huong=180)]), vh=dict(ma='vuong-hao-dong-tu', hd=[dung([5.4, -0.6], -90, 'sau')]), tam=dict(ma='tam-su-huynh', hd=[dung([6.4, -0.8], 180, 'sau')])),
     hu=[dict(loai='tho-nap', nv='dt', tu=0, den=5.6, manh=0.4)], may=[dict(t=0, vi=[0, 2.2, 7.5], nhin=[0, 1.0, 0], fov=50)],
     thoai=[dan(0.2, 'Ký danh đệ tử phải làm tạp vụ mười năm, ngày nào cũng đủ ba bữa, mới được truyền chút tiên pháp. Nội môn đệ tử có sư phụ, có phòng riêng, chỉ lo tu luyện. Còn đồng tử như Vương Hạo — nói trắng ra là đầy tớ.')])
shot('s30', dai=4.4, **PHONG, nv=dict(th={**TH_G('dui', p=dict(handR=[-0.12, 1.55, 0.15], fingR='sword')), 'nhin': [[0, 'nv:vl']]}, vl={**VL_G('dui'), 'nhin': [[0, 'nv:th']], 'bieucam_co': dict(sad=0.4)}), may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)],
     thoai=[dict(vai='th', nv='th', at=0.2, text='Thiên tư là linh căn, ai cũng có ít nhiều. Người linh căn đủ, một phép tu một năm là xong; người thiếu — mười năm, có khi trăm năm. Đời người được mấy trăm năm?')])
shot('s31', dai=3.2, **SUOI, nv=dict(vl=dict(ma=VL, hd=[di([-6, 4.4], [3, 2.7], 0, 3.2, tay='ganh', chuky=0.75)], cam=DON, bieucam_co=dict(happy=0.3))), may=[dict(t=0, vi=[-1, 1.4, 6], nhin=[-1, 1.0, 2], fov=46)],
     hk=dict(toc=[0, 3.2, 0.5, 0.5]), chu=[dict(text='6 ngày', kieu='goc', tu=0.0, den=0.8), dict(text='5 ngày', kieu='goc', tu=0.8, den=1.6), dict(text='4 ngày', kieu='goc', tu=1.6, den=2.4), dict(text='3 ngày', kieu='goc', tu=2.4, den=3.2)],
     am=dict(sfx=[['trong', 0.0, 0.3], ['trong', 0.8, 0.3], ['trong', 1.6, 0.3], ['trong', 2.4, 0.4]]))
shot('s32', dai=4.0, boicanh='duong-nui', gio='dem', nv=dict(vl=dict(ma=VL, hd=[di([-6, 0.1], [-1.5, 0.1], 0, 2.4, tay='ganh', chuky=1.6), dung([-1.5, 0.1], 100, 'ganh', t0=2.4)], cam=DON), kd=dict(ma=KD, hd=[di([3, -0.5], [-4, -0.6], 1.6, 4.0)])),
     may=[dict(t=0, vi=[1.5, 1.2, 4.0], nhin=[-2.5, 1.0, 0], fov=44)], thoai=[dan(0.3, 'Sợ bị nghi, ngày nào cậu cũng ra đi trước khi mặt trời mọc, gánh thong thả. Người ta chỉ nghĩ cậu thức khuya dậy sớm.')])
KD3 = {f'k{i}': dict(ma=KD, mau=m, hd=[dung([x, -1.2], -100 + i * 15, tay)], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.4, happy=0.3)) for i, (x, tay, m) in enumerate([(2.2, 'khoanh', [0.5, 0.5, 0.5]), (3.0, 'chong-hong', [0.45, 0.42, 0.4]), (3.8, 'buong', [0.55, 0.52, 0.5])])}
shot('s33', dai=4.6, **HK('chieu'), nv=dict(vl=dict(ma=VL, hd=[di([5, 0.4], [-2, 0.4], 0, 4.6, tay='ganh')], cam=DON), **KD3), may=[dict(t=0, vi=[1.5, 1.5, 5.2], nhin=[1.5, 1.0, -0.4], fov=46)],
     thoai=[dict(vai='kd', nv='k0', at=0.2, text='Thằng nhờ tự sát mới vào kìa.'), dict(vai='dl2', nv='k1', text='Đồ phế vật, thấp hơn cả bọn ta.'), dan(3.0, 'Bị đè ở đáy suốt bao năm, giờ họ có một kẻ thấp hơn để trút giận.')])
shot('s34', dai=3.4, **HK('chieu'), nv=dict(vl=dict(ma=VL, hd=[di([1, 0.4], [-1, 0.4], 0, 3.4, tay='ganh', chuky=1.4)], cam=DON, nhin=[[0, 'nv:k0'], [1.0, 'nv:k1'], [2.0, 'nv:k2']], bieucam_co=dict(angry=0.5)), **KD3), may=[cam('vl', goc=-40, xa=0.9, fov=30)],
     thoai=[nghi(0.4, 'Các người… ta nhớ hết. Đợi ta có sức.')])
# ---------- E. nghiên cứu hạt châu ----------
KHE = dict(boicanh='duong-nui', gio='sang')
shot('s35', dai=5.2, **KHE, hu=[dict(loai='vat', ten='bat', vi=[-2.7, 0.05, -1.9]), dict(loai='vat', ten='hat-chau-5', vi=[-2.7, 0.1, -1.9]), dict(loai='loe-diem', vi=[-2.7, 0.15, -1.9], tu=0.2, mau='lam', co=0.4),
     dict(loai='loe-diem', vi=[-2.7, 0.15, -1.9], tu=1.5, mau='lam', co=0.9)], may=[dict(t=0, vi=[-2.35, 0.55, -1.55], nhin=[-2.7, 0.1, -1.9], fov=30), dict(t=1.3, vi=[-2.9, 0.5, -1.5], nhin=[-2.7, 0.1, -1.9], fov=28), dict(t=2.6, vi=[-2.4, 0.5, -1.7], nhin=[-2.7, 0.1, -1.9], fov=26), dict(t=3.9, vi=[-2.5, 0.6, -1.5], nhin=[-2.7, 0.1, -1.9], fov=28)],
     thoai=[nghi(0.2, 'Nước suối…'), nghi(1.4, 'Sương…'), nghi(2.7, 'Mồ hôi…'), nghi(4.0, 'Máu…')])
shot('s36', dai=4.6, boicanh='hoc-giau', gio='sang-suong', hu=[dict(loai='vat', ten='hat-chau-5', vi=[0.4, 0.05, -0.6]), dict(loai='suong', vi=[0.4, 0.05, -0.6], tu=0.3), dict(loai='vat', ten='ho-lo', vi=[0.55, 0.0, -0.5], rot=[0, 0, 0.9])],
     may=[dict(t=0, vi=[0.75, 0.35, -0.2], nhin=[0.45, 0.06, -0.6], fov=28)], thoai=[nghi(0.3, 'Sương sớm đọng trên chính hạt châu — tốt nhất. Sương đêm kém hơn. Sương lấy nơi khác — càng kém. Máu với mồ hôi… vô dụng.')])
shot('s37', dai=4.0, boicanh='hoc-giau', gio='sang-suong', nv=dict(vl=dict(ma=VL, hd=[dict(hd='mu-nuoc', vi=[0.4, -0.3], huong=180, chuky=1.0), dung([0.4, -0.2], 160, t0=3.0)], nhin=[[3.0, [-3, 1.4, 2]]])),
     hu=[dict(loai='vat', ten='ho-lo', vi=[-0.2, 0.0, -0.9]), dict(loai='vat', ten='ho-lo', vi=[0.4, 0.0, -0.9]), dict(loai='vat', ten='ho-lo', vi=[1.0, 0.0, -0.9])], may=[dict(t=0, vi=[2.2, 1.3, 1.4], nhin=[0.4, 0.5, -0.8], fov=42)],
     thoai=[dan(0.2, 'Cậu tìm mấy quả hồ lô dại, khoét hết ruột, mỗi quả đựng một loại sương — chôn sâu ở chỗ hẻo lánh nhất mà cậu tìm được. Trên người chỉ mang một hồ lô nước suối.')])
shot('s38', dai=4.6, boicanh='hoc-giau', gio='dem', hu=[dict(loai='vat', ten='hat-chau-5', vi=[0.4, 0.05, -0.6]), dict(loai='suong', vi=[0.4, 0.05, -0.6], tu=0), dict(loai='hut', vi=[0.4, 0.08, -0.6], tu=1.6, den=3.6), dict(loai='loe-diem', vi=[0.4, 0.08, -0.6], tu=3.0, mau='trang', co=0.5),
     dict(loai='vat', ten='ho-lo', vi=[0.55, 0.0, -0.5], rot=[0, 0, 0.9])], may=[dict(t=0, vi=[0.7, 0.3, -0.25], nhin=[0.42, 0.06, -0.6], fov=26)], am=dict(sfx=[['chuong-cao', 3.0, 0.15, 1.5]]))
shot('s39', dai=3.0, boicanh='hoc-giau', gio='dem', nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[0.4, -0.2], huong=180, quy=0.01, p=dict(handR=[-0.05, 1.45, 0.25], fingR='cam'))], bieucam_co=dict(surprised=0.3, angry=0.2))),
     may=[cam('vl', goc=20, xa=0.8, fov=30)], thoai=[nghi(0.3, 'Chín phần mười… biến mất. Chẳng lẽ — nó tự uống sương?')])
# ---------- F. tiên phù ----------
shot('s40', dai=4.4, **HK('hoang-hon'), nv=dict(luu=dict(ma=LUU, hd=[dict(hd='toa-thien', vi=[-4.0, 1.0], huong=180)], bieucam_co=dict(blink=0.6)), vl=dict(ma=VL, hd=[dung([-5.6, 1.6], 110)], nhin=[[0, 'nv:luu']])),
     may=[dict(t=0, vi=[-3.0, 1.4, 4.2], nhin=[-4.8, 1.0, 1.0], fov=40)], thoai=[dict(vai='vl', nv='vl', at=0.3, text='Lưu sư huynh, đệ phải về nhà một chuyến, mai không tới.'), dict(vai='luu', nv='luu', text='Ừm.'), dan(2.6, 'Ký danh mỗi năm được về thăm nhà ba lần. Sắp tới ngày mừng thọ cha cậu.')])
CV = dict(boicanh='chinh-vien', gio='chieu')
shot('s41', dai=4.4, **CV, nv=dict(vl=dict(ma=VL, hd=[dung([0, 12.0], 180)])), may=[dict(t=0, vi=[0.6, 0.9, 15.5], nhin=[0, 2.6, 9], fov=46, den=dict(nhin=[0, 3.2, 9]))], chu=[dict(text='Chính Viện — nơi ở của nội môn đệ tử và trưởng lão', kieu='goc', tu=0.3, den=4.4)],
     thoai=[dict(vai='vl', nv='vl', at=0.4, text='Ký danh đệ tử Vương Lâm — cầu kiến Tôn trưởng lão!'), dan(2.6, 'Hằng Nhạc chia năm phó viện Kim, Mộc, Thuỷ, Hoả, Thổ cho ký danh… và một Chính Viện.')])
shot('s42', dai=3.8, **CV, nv=dict(by=dict(ma=BY, hd=[di([0, 7.5], [0, 9.6], 0, 1.4, chuky=1.6), dung([0, 9.6], 180, 'sau', t0=1.4)], nhin=[[1.4, 'nv:vl']], bieucam_co=dict(blink=0.5, happy=0.2)), vl=dict(ma=VL, hd=[dung([0, 11.2], 0)], nhin=[[0, 'nv:by']], gat=[[2.4, 0.15]])),
     may=[dict(t=0, vi=[0.9, 0.9, 12.6], nhin=[0, 1.7, 9.6], fov=40)], thoai=[dict(vai='by', nv='by', at=1.5, text='Ngươi là Vương Lâm?')])
ten(S, 's42', 'đệ tử áo trắng — nội môn', tu=1.4)
MAU6 = [[0.55, 0.55, 0.55], [0.85, 0.7, 0.25], [0.78, 0.22, 0.2], [0.96, 0.96, 0.98], [0.12, 0.12, 0.14], [0.5, 0.25, 0.6]]
shot('s43', dai=4.0, **CV, nv={f'a{i}': dict(ma='de-tu-hnp', mau=m, hd=[dung([-2.5 + i * 1.0, 4.0], 0)]) for i, m in enumerate(MAU6)}, may=[dict(t=0, vi=[0, 1.3, 8.2], nhin=[0, 1.1, 4.0], fov=42)],
     chu=[dict(text='xám · vàng  |  đỏ · trắng · đen · tím', kieu='nho', y=0.86, tu=0.3, den=4.0)], thoai=[dan(0.2, 'Ký danh: áo xám — chưa được học tiên pháp; áo vàng — đã được học. Nội môn xếp theo thực lực: đỏ, trắng, đen… cao nhất là tím.')])
shot('s44', dai=3.4, **CV, nv=dict(by=dict(ma=BY, hd=[di([0, 8.0], [-3.5, 4.0], 0, 3.4, tay='sau', chuky=1.5)]), vl=dict(ma=VL, hd=[di([0, 9.4], [-2.6, 5.2], 0.3, 3.4)]), p1=dict(ma='de-tu-hnp', mau=[0.78, 0.22, 0.2], hd=[di([4, 2], [1, -3], 0, 3.4)])),
     may=[dict(t=0, vi=[3.0, 1.6, 7.5], nhin=[-1.5, 1.0, 5], fov=46)])
VUON = dict(boicanh='vuon-thuoc', gio='chieu')
shot('s45', dai=3.0, **VUON, nv=dict(by=dict(ma=BY, hd=[dung([-6.0, 3.0], 90, 'sau'), di([-6.0, 3.0], [-9, 2], 2.0, 3.0)], bieucam=[[1.6, dict(happy=0.4, angry=0.2)]]), vl=dict(ma=VL, hd=[dung([-6.2, 4.4], 90)])),
     may=[dict(t=0, vi=[-8.6, 1.5, 6.0], nhin=[-5, 1.3, 3.8], fov=42)], thoai=[dict(vai='by', nv='by', at=0.2, text='Tôn sư thúc, có ký danh tìm.'), dict(vai='ton', text='Ngươi lui đi. Ký danh vào.')])
shot('s46', dai=4.6, **VUON, nv=dict(vl=dict(ma=VL, hd=[di([-6.2, 3.9], [-4.2, 3.9], 0, 1.0), dung([-4.2, 3.9], 90, t0=1.0), dung([-4.2, 3.9], -90, t0=2.0, tu_huong=90), dung([-4.2, 3.9], 60, t0=3.2, tu_huong=-90)], gio_toc=[[0.4, [2, 0.5, 0]], [1.4, [0.3, 0, 0]]], bieucam=[[0.5, dict(surprised=0.6)], [3.2, dict(neutral=1)]])),
     hu=[dict(loai='cuon-gio', tam=[-4.2, 0, 3.9], tu=0.4, den=1.4, r=0.6, cao=1.6)], may=[dict(t=0, vi=[-1.4, 1.5, 6.6], nhin=[-4.2, 1.2, 3.6], fov=44)], thoai=[nghi(3.3, 'Chỉ cách một cánh cửa… mà bên ngoài chẳng ngửi thấy gì?')], am=dict(sfx=[['gio', 0.4, 0.3, 1.2]]))
shot('s47', dai=2.6, **VUON, nv=dict(vl=dict(ma=VL, hd=[dung([-1.0, 2.8], 160)])), may=[dict(t=0, vi=[3.0, 1.6, -3.2], nhin=[4.3, 1.4, -5.1], fov=34)], hk=dict(vignette=0.5),
     thoai=[dict(vai='ton', at=0.3, text='Đứng ngây ra đó làm gì, còn không báo tên?')])
shot('s48', dai=3.4, **VUON, nv=dict(vl=dict(ma=VL, hd=[dung([-1.0, 2.8], 160, 'chap', cui=0.35)])), may=[cam('vl', bo='nguc', goc=-20, xa=1.8, cao=0.2, fov=36)],
     thoai=[dict(vai='vl', nv='vl', at=0.3, text='Đệ tử Vương Lâm bái kiến Tôn trưởng lão. Mai là mừng thọ cha con, đệ tử xin về nhà một chuyến.')])
shot('s49', dai=4.2, **VUON, nv=dict(vl=dict(ma=VL, hd=[dung([-1.0, 2.8], 160, 'chap', cui=0.2)])), may=[dict(t=0, vi=[3.0, 1.6, -3.2], nhin=[4.3, 1.4, -5.1], fov=34)], hk=dict(vignette=0.5),
     thoai=[dict(vai='ton', at=0.3, text='Ngươi là Vương Lâm? Hoá ra là ngươi. Hừ — người tu tiên phải dứt bỏ trần duyên. Ngươi vướng bận trần tục thế này, cả đời đừng mong bước vào tiên môn!')])
shot('s50', dai=3.2, **VUON, nv=dict(vl=dict(ma=VL, hd=[dung([-1.0, 2.8], 160)], nhin=[[0, [4.3, 1.4, -5.1]]], bieucam_co=dict(angry=0.4))), may=[cam('vl', goc=-25, xa=0.85, fov=30)],
     thoai=[dict(vai='vl', nv='vl', at=0.2, text='Đệ tử chưa học một chút tiên pháp nào… sao tính là người tu tiên?')])
shot('s51', dai=4.0, **VUON, nv=dict(vl=dict(ma=VL, hd=[dung([-1.0, 2.8], 160), dict(hd='tu-the', t0=3.0, vi=[-1.0, 2.8], huong=160, p=dict(spine=[0.5, 0, 0], handR=[-0.1, 0.35, 0.4], fingR='cam'))], nhin=[[0, [4.3, 1.4, -5.1]], [1.0, 'nv:vl:chanP']])),
     hu=[dict(loai='thu', ten='ga', vi=[20, 0, 20], an=[[0, True]])], cham=[[1.0, 3.0, 0.5]], may=[dict(t=0, vi=[1.5, 1.6, 5.6], nhin=[1.5, 1.0, -0.8], fov=46)],
     thoai=[dict(vai='ton', at=0.2, text='Ba ngày. Đi nhanh về nhanh. Đây là thiên lý phù, dùng được hai lần — dán vào chân, chạy nhanh gấp bội.')], am=dict(sfx=[['vut', 1.0, 0.15, 2.0]]))
S[-1]['hu'] = [dict(loai='phu-bay', tu=1.0, den=3.0, a=[4.3, 1.5, -5.0], b=[-0.9, 0.02, 3.0])]
shot('s52', dai=4.6, **VUON, hu=[dict(loai='vat', ten='bua-vang', vi=[-0.9, 0.9, 3.0], rot=[1.2, 0.2, 0])], nv=dict(vl=dict(ma=VL, hd=[dict(hd='tu-the', vi=[-1.0, 2.8], huong=160, p=dict(handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='cam', fingL='cam'))], cam=[['bua-vang', 'rightHand', dict(rot=[1.4, 0, 0])]])),
     may=[cam('vl', bo='tayP', goc=10, xa=0.5, cao=0.1, fov=30)], thoai=[dan(0.3, 'Hằng Nhạc phát phù này cho ký danh về quê, để phô tiên thuật, dụ thêm trẻ con tới thi. Phù kém cỏi — nhưng với phàm nhân, đó là phép tiên.')])
S[-1].pop('hu')
shot('s53', dai=3.6, **PHONG, nv=dict(vl=dict(ma=VL, hd=[dung([-0.4, -0.2], 0, 'om-sach')], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]]), th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48), ngoi([1.4, 0.48, -0.8], -90, 'dui', t0=0.6)], nhin=[[0.8, 'nv:vl']])),
     may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)], thoai=[dict(vai='vl', nv='vl', at=0.3, text='Tôi về nhà mấy hôm.'), dict(vai='th', nv='th', text='Đi đêm à? Cẩn thận thú rừng đấy.'), nghi(2.4, 'Không biết phù nhanh tới đâu… đi ngay thì hơn, kẻo lỡ thọ cha.')])
shot('s54', dai=4.0, boicanh='dong-mon', gio='dem', nv=dict(vl=dict(ma=VL, hd=[di([4, 0], [-8, 0], 0, 4.0)], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]])), may=[dict(t=0, vi=[-3, 1.2, 6], nhin=[-1, 2.6, 0], fov=48)], hk=dict(fade_ra=0.6),
     am=dict(nen=[['de', 0.15], ['gio', 0.1]], nhac='buon', nhac_to=0.3))
# ---------- G. móc kết ----------
VUON_T = dict(boicanh='vuon-thuoc', gio='chang-vang', bc=dict(heo=True))
shot('s55', dai=4.4, **VUON_T, nv=dict(ton=dict(ma=TON, hd=[di([4.5, -4.6], [3.2, -3.0], 0, 1.4, tay='sau'), dung([3.2, -3.0], -140, 'sau', t0=1.4)], nhin=[[1.6, [-3.5, 0.2, 2.5]]], bieucam=[[1.6, dict(surprised=0.7, angry=0.3)]])), hu=[dict(loai='den-long', vi=[4.5, 2.0, -4.9])],
     may=[dict(t=0, vi=[0.6, 1.5, -0.2], nhin=[3.6, 1.4, -3.6], fov=38)])
ten(S, 's55', 'Tôn trưởng lão', tu=1.6)
shot('s56', dai=5.0, **VUON_T, nv=dict(ton=dict(ma=TON, hd=[dict(hd='quy', vi=[-3.0, 1.9], huong=0, quy=0.3, p=dict(handR=[-0.05, 0.4, 0.5], fingR='cam'))], bieucam_co=dict(angry=0.5))), may=[dict(t=0, vi=[-3.6, 0.7, 3.0], nhin=[-3.2, 0.2, 2.4], fov=36, den=dict(fov=33))],
     thoai=[dict(vai='ton', nv='ton', at=1.8, text='Chiều nay… chỉ có một đứa tới đây.')], chu=[dict(text='Tập sau: Dị biến', kieu='giua', tu=3.8, den=5.0)], hk=dict(fade_ra=0.6), am=dict(nhac='huyen', nhac_to=0.4))

try:
    from _mac import mac; mac(S)  # Mac sửa sau khi tự xem (nếu có)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-07', tieu_de='Tiên Nghịch — Tập 7: Tiên phù', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
