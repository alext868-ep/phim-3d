# Sinh shot Tập 10 "Hồ lô" (Chương 18–20) theo kich-ban/tap-10.md. Chạy: python shot/tap-10/_viet.py
# Bối cảnh: 'hnp-khu' (lối ký danh; Hoả viện = cùng khu, ánh hoàng hôn), 'suoi-nui' (đá ngồi (0.6,0.2,-0.6), cành rình (3.2,2.32,-2.65)), 'vuon-thuoc', 'trong-nha' (phòng nhỏ 1 giường),
# 'rung' + giàn hồ lô, 'chinh-vien' (đan phòng (6.6,·,-1), cây BY (-5.8,·,2)), 'hoc-giau', 'bai-khao-hach' (núi chính — minh hoạ 5 cảnh giới)
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
from _chung import ten
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
def di(tu, den, t0, t1, **k): return dict(hd='di', tu=tu, den=den, t0=t0, t1=t1, **k)
def tt(vi, huong, t0=None, **p):
    d = dict(hd='tu-the', vi=vi, huong=huong, p=p)
    if t0 is not None: d['t0'] = t0
    return d
def cam(nv, bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def dan(at, text, **k): return dict(vai='dan', at=at, text=text, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, nv=nv, text=text, **k); d.update({'at': at} if at is not None else {}); return d
def nghi(at, text, vai='vl', nv='vl'): return noi(vai, nv, at, text, nghi=True)
VL, TON, BY, VT, TU, CHU, MN, KD = 'vuong-lam-15t-ao-do', 'ton-dai-tru', 'bach-y-de-tu', 'vuong-trac-ao-do', 'tu-su-muoi', 'chu-su-ty', 'mat-ngua', 'ky-danh-de-tu'
SUOI = lambda gio='sang': dict(boicanh='suoi-nui', gio=gio)
VUON = lambda gio='chieu': dict(boicanh='vuon-thuoc', gio=gio)
NHO = lambda gio='trua', **bc: dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': '#f0e0b0', **bc})
VLT = lambda vi=[0.6, -0.6], cao=0.2, h=200, **k: dict(ma=VL, hd=[dict(hd='toa-thien', vi=vi, cao=cao, huong=h)], **k)
TON_CAY = lambda **k: dict(ma=TON, hd=[dict(hd='ngoi-xom', vi=[3.2, -2.65], cao=2.32, huong=-120, **k)], nhin=[[0, 'nv:vl']])
KDS = lambda n=6: {f'k{i}': dict(ma=KD, mau=[0.52 - (i % 3) * 0.04] * 3, hd=[di([x, z], [x + dx, z], 0, 4.0, tay=['ganh', 'xach-thung', 'buong'][i % 3])], cam=([['don-ganh', 'rightShoulder', dict(pos=[0, 0.06, 0])]] if i % 3 == 0 else [['thung', 'rightHand']] if i % 3 == 1 else []))
                   for i, (x, z, dx) in enumerate([(-6, -1.0, 3), (4, 1.4, -3), (-2, 2.2, 2), (7, -0.8, -2), (1, -1.6, 2.5), (-4, 1.6, -1.5)][:n])}

# ---------- A ----------
shot('s01', dai=3.0, **VUON('chieu'), nv=dict(ton=dict(ma=TON, hd=[tt([-3.4, 3.2], 100, handR=[-0.3, 1.5, 0.2], fingR='relax')])), hu=[dict(loai='cam-che', vi=[-5, 0, 3.8], r=1.5, tu=0.4, huong=90)],
     may=[dict(t=0, vi=[-1.2, 1.5, 6.8], nhin=[-4.2, 1.2, 3.4], fov=44)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)], thoai=[dan(0.2, 'Tôn trưởng lão nhận Vương Lâm làm đệ tử — chỉ vì muốn moi thêm những hồ lô đầy linh khí.')])
shot('s02', dai=2.6, **VUON(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 10: Hồ lô', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. áo đỏ giữa đám áo xám ----------
HK = dict(boicanh='hnp-khu', gio='sang')
shot('s03', dai=4.0, **HK, nv=dict(vl=dict(ma=VL, hd=[di([-3, 0.2], [4, 0.2], 0, 4.0)]), **{k: dict(v, nhin=[[0.6 + i * 0.2, 'nv:vl']], bieucam=[[0.6 + i * 0.2, dict(surprised=0.4, happy=0.3)], [1.6 + i * 0.2, dict(angry=0.5)]]) for i, (k, v) in enumerate(KDS().items())}),
     may=[dict(t=0, vi=[0.5, 2.0, 7], nhin=[0.5, 1.0, 0], fov=50)])
KD2 = lambda a, b, ta='khoanh', tb='chong-hong': {'a': dict(ma=KD, mau=[0.5, 0.5, 0.5], hd=[dung([a, -1.2], -10, ta)], nhin=[[0, [2, 1.4, 0.3]]], bieucam_co=dict(angry=0.5, happy=0.3)), 'b': dict(ma=KD, mau=[0.45, 0.43, 0.42], hd=[dung([b, -1.4], -30, tb)], nhin=[[0, [2, 1.4, 0.3]]], bieucam_co=dict(angry=0.4, happy=0.5))}
shot('s04', dai=3.4, **HK, nv=KD2(1.2, 1.9), may=[dict(t=0, vi=[2.2, 1.5, 1.4], nhin=[1.5, 1.3, -1.3], fov=40)],
     thoai=[noi('kd', 'a', 0.2, 'Nội môn đệ tử chưởng môn mới công bố — là nó?! Nhờ tự sát vào làm ký danh, giờ không biết nhờ trò gì lại vào được nội môn!'), noi('dl2', 'b', None, 'Còn gì nữa — chắc liếm chân trưởng lão, làm đủ trò hạ tiện!')])
shot('s05', dai=3.2, **HK, nv=dict(KD2(4.2, 5.0, 'buong', 'khoanh'), c=dict(ma=KD, mau=[0.55, 0.55, 0.53], hd=[ngoi([5.8, 0.42, -1.6], -40, 'dui')], nhin=[[0, [3, 1.4, 0.3]]], bieucam_co=dict(angry=0.3))), hu=[dict(loai='ghe', vi=[5.8, 0, -1.6], cao=0.42)],
     may=[dict(t=0, vi=[4.6, 1.5, 1.6], nhin=[5.0, 1.2, -1.4], fov=42)], thoai=[noi('kd', 'a', 0.2, 'Phế vật đi tới đâu cũng là phế vật!'), noi('dl2', 'b', None, 'Tao làm ký danh bốn năm rồi! Nó hơn tao chỗ nào?!'), noi('gia', 'c', None, 'Mày mới bốn năm, tao mười hai năm… Chờ đấy, nội môn hay tỉ thí lắm — rồi xem trò cười.')])
shot('s06', dai=2.6, **HK, nv=dict(vl=dict(ma=VL, hd=[di([1, 0.2], [3, 0.2], 0, 2.6)], nhin=[[0, [1.2, 1.5, -1.2]], [0.8, [1.9, 1.5, -1.4]], [1.6, [4.6, 1.5, -1.2]]], bieucam_co=dict(angry=0.4))), may=[cam('vl', goc=-35, xa=0.85, fov=30)],
     thoai=[nghi(0.4, 'Giờ ta chưa đủ sức. Đợi một ngày — từng người một.')])
# ---------- C. mèo vờn chuột ----------
shot('s07', dai=3.6, **SUOI(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='mu-nuoc', vi=[-1.0, 3.2], huong=180, chuky=0.8), di([-1.0, 3.2], [0.6, -0.2], 1.6, 2.6), dict(hd='toa-thien', t0=2.6, vi=[0.6, -0.6], cao=0.2, huong=200)])),
     hu=[dict(loai='suong', vi=[-1.0, 0.9, 3.0], tu=0.4)], cham=[[0.4, 1.2, 0.5]], may=[dict(t=0, vi=[1.8, 1.2, 4.6], nhin=[-0.4, 0.6, 1.6], fov=42)], am=dict(sfx=[['nuoc', 0.4, 0.4]], nen=[['suoi', 0.25], ['chim', 0.08]]))
shot('s08', dai=4.0, **SUOI(), nv=dict(ton={**TON_CAY(), 'bieucam_co': dict(angry=0.6)}, vl=VLT()), hu=[dict(loai='thu', ten='chim', duong=[[0, 6, 4.5, -5], [2.2, 3.3, 2.95, -2.6]], lich=[[0, 'bay', {}]], an=[[2.2, True]])],
     may=[dict(t=0, vi=[0.2, 0.6, 1.4], nhin=[2.8, 2.2, -2.4], fov=46)], thoai=[noi('ton', 'ton', 0.3, 'Thằng ranh! Bảo đi tìm hồ lô — nó ngồi chờ hồ lô trôi xuống thật!', to=0.7)], am=dict(sfx=[['chim', 2.0, 0.3, 0.6]]))
shot('s09', dai=4.4, **SUOI(), nv=dict(vl=VLT()), hu=[dict(loai='to-linh-khi', nv='vl', tu=0.5, den=4.4, tu_vung=[-3, 3, -3, 2])], may=[cam('vl', goc=25, xa=0.9, fov=30)],
     thoai=[nghi(0.2, 'Linh khí ở đây đậm hơn trong phòng. Ngưng Khí — nói trắng ra là tích linh khí vào người. Tư chất ta kém, mỗi lần hút được ít… thì ta bù bằng thời gian.'), dan(None, 'Cậu đoán không sai. Ngưng Khí kỳ — đúng là như thế.')])
S[-1]['thoai'][1].pop('at')
shot('s10', dai=3.6, **SUOI('trua'), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0.6, -0.6], cao=0.2, huong=200), dung([0.4, 0.2], 200, t0=1.0), di([0.4, 0.2], [-4, 2.2], 2.4, 3.6)], nhin=[[1.4, [3.2, 2.4, -2.6]]], bieucam=[[1.4, dict(happy=0.4)]])),
     may=[dict(t=0, vi=[-1.6, 1.4, 3.2], nhin=[0.6, 1.0, -0.4], fov=42)], chu=[dict(text='Trưa', kieu='goc', tu=0.2, den=3.6)], thoai=[nghi(1.2, 'Lão già không tự dưng cho ta ra ngoài… chắc đang núp đâu đây.')])
shot('s11', dai=3.0, **SUOI('trua'), nv=dict(ton=dict(ma=TON, hd=[dict(hd='ngoi-xom', vi=[3.2, -2.65], cao=2.32, huong=-120), tt([3.2, -2.65], -120, t0=0.5, handR=[-0.35, 1.6, 0.2], fingR='cam', spine=[-0.2, 0, 0.3]), dict(hd='dung-kiem', t0=2.2, duong=[[2.2, 3.2, 2.3, -2.65], [3.0, -8, 4, 3]], lech=0)], bieucam_co=dict(angry=1))),
     hu=[dict(loai='la-bay', n=30, tam=[3.2, 2.6, -2.6], r=1, toc=2)], may=[dict(t=0, vi=[1.2, 1.6, 0.4], nhin=[3.0, 2.6, -2.5], fov=40)], hk=dict(tan_anh=[[2.2, 3.0]]),
     thoai=[noi('ton', 'ton', 0.6, 'Lão phu ngồi ngây trên cây cả buổi sáng cùng với nó! Được — ta cùng ngươi lì! Một ngày không xong thì một tháng, một tháng không xong thì một năm!')])
S[-1]['nv']['ton']['hd'][1]['cao'] = 2.32
VR = VUON('trua')
shot('s12', dai=3.6, **VR, nv=dict(ton=dict(ma=TON, hd=[dung([-2.0, 3.7], -76, 'sau')], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.4, sad=0.2)), vl=dict(ma=VL, hd=[di([-6.2, 4.2], [-3.6, 4.1], 0, 1.2), dung([-3.6, 4.1], 104, t0=1.2)], nhin=[[1.2, 'nv:ton']])),
     may=[dict(t=0, vi=[-1.4, 1.5, 6.2], nhin=[-2.8, 1.3, 3.9], fov=40)], thoai=[noi('ton', 'ton', 1.2, 'Đồ nhi, sáng nay tìm được hồ lô chưa?'), noi('vl', 'vl', None, 'Sư phụ, sáng nay con ngồi chờ bên suối suốt, chẳng thấy cái hồ lô nào. Chiều con đi xem tiếp, biết đâu may.'),
     nghi(None, 'Ngươi nhắm mắt ngồi cả buổi — hồ lô có trôi ngay trước mặt ngươi cũng chẳng thấy!', vai='ton', nv='ton')])
BAN = [dict(loai='ban', vi=[0.6, 0, -0.5], w=1.0, d=0.6, h=0.72), dict(loai='vat', ten='bat', vi=[0.45, 0.78, -0.5]), dict(loai='vat', ten='bat', vi=[0.75, 0.78, -0.55]), dict(loai='vat', ten='bat', vi=[0.6, 0.78, -0.35]), dict(loai='vat', ten='bat', vi=[0.35, 0.78, -0.65]),
       dict(loai='vat', ten='bat', vi=[0.85, 0.78, -0.35], co=1.3), dict(loai='khoi', vi=[0.6, 0.82, -0.5], cao=0.6, n=10, co=0.08, a=0.25)]
shot('s13', dai=3.6, **NHO(), hu=BAN, nv=dict(vl=dict(ma=VL, hd=[di([0.6, 1.8], [0.6, 0.4], 0, 0.8), dung([0.6, 0.4], 180, t0=0.8, p=dict(head=[0.2, 0, 0])), dict(hd='nam', t0=2.6, vi=[-0.9, -0.5], huong=180, cao=0.48)])),
     may=[dict(t=0, vi=[1.8, 1.5, 1.6], nhin=[0.2, 0.8, -0.6], fov=44)])
shot('s14', dai=5.0, **NHO(), hu=BAN, nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.9, -0.5], huong=180, cao=0.48)]), ton=dict(ma=TON, hd=[tt([1.2, -0.5], -90, handR=[-0.05, 1.2, 0.3], fingR='cam')], cam=[['dua', 'rightHand']], an=[[0, True], [0.6, False]], nhin=[[0, 'nv:ton:tayP']], bieucam_co=dict(angry=0.5, happy=0.3, blink=0.4))),
     may=[dict(t=0, vi=[0.2, 1.4, 1.5], nhin=[1.0, 1.2, -0.5], fov=40)], hk=dict(loc='saturate(0.7) brightness(0.9)'), thoai=[nghi(0.8, 'Môn quy cấm hạ độc. Nhưng bỏ chút thuốc cản hấp thu linh khí thì được. Ngươi vốn tư chất tầm thường — cả đời đừng mong vượt quá Ngưng Khí tầng ba. Thế là cả đời ngươi nằm trong tay ta.', vai='ton', nv='ton')],
     am=dict(nhac='cang', nhac_to=0.3))
S[-1]['hu'] = BAN + [dict(loai='hao-quang', nv='ton', tu=0.0, den=1.0, mau='trang', manh=0.5)]
shot('s15', dai=3.4, **SUOI('chieu'), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0.6, -0.6], cao=0.2, huong=200), dung([0.4, 0.2], 90, t0=0.8), di([0.4, 0.2], [6, -1.5], 1.8, 3.4)])), may=[dict(t=0, vi=[-1.6, 1.4, 3.6], nhin=[1.5, 1.0, -0.4], fov=44)], am=dict(nen=[['chim', 0.1]]))
shot('s16', dai=2.6, **SUOI('chieu'), nv=dict(ton={**TON_CAY(), 'nhin': [[0, [6, 1, -1.5]]], 'bieucam_co': dict(happy=0.9)}), may=[cam('ton', goc=-30, xa=1.1, fov=32)], hk=dict(tan_anh=[[1.6, 2.6]]), thoai=[noi('ton', 'ton', 0.3, 'Lộ rồi!')])
RG = dict(boicanh='rung', gio='hoang-hon')
GIAN = dict(loai='gian-ho-lo', vi=[1.5, 0, -1.2], huong=10)
shot('s17', dai=4.0, **RG, hu=[GIAN], nv=dict(vl=dict(ma=VL, hd=[di([-6, 1.0], [-3, -0.5], 0, 1.0), di([-3, -0.5], [-1, 1.2], 1.0, 1.8), di([-1, 1.2], [1.2, -0.5], 1.8, 2.6), tt([1.2, -0.5], 180, t0=2.6, handR=[-0.05, 1.6, 0.35], fingR='cam')], bieucam=[[2.4, dict(happy=0.7)]])),
     may=[dict(t=0, vi=[-1.0, 1.6, 4.2], nhin=[0.6, 1.2, -0.8], fov=46)])
shot('s18', dai=4.0, **RG, hu=[GIAN], nv=dict(ton=dict(ma=TON, hd=[tt([1.8, -0.5], 180, handR=[-0.05, 1.6, 0.35], fingR='cam', head=[-0.3, 0, 0]), tt([1.8, -0.5], 180, t0=1.8, handR=[-0.1, 1.15, 0.3], handL=[0.1, 1.15, 0.3], fingR='cam', fingL='cam')], an=[[3.6, True]], bieucam_co=dict(surprised=0.5, sad=0.3))),
     may=[cam('ton', goc=-35, xa=1.4, fov=34)], thoai=[nghi(0.3, 'Bình thường… bình thường hết… Chẳng lẽ linh khí phải ngâm nước mới ra?', vai='ton', nv='ton')])
S[-1]['nv']['ton']['cam'] = [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])], ['ho-lo', 'leftHand', dict(pos=[0, 0.02, 0.02])]]
VT_ = VUON('chang-vang')
shot('s19', dai=4.2, **VT_, nv=dict(ton=dict(ma=TON, hd=[dung([-2.0, 3.7], -76, 'sau')], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.7)), vl=dict(ma=VL, hd=[tt([-3.6, 4.1], 104, handL=[0.06, 1.15, 0.4], handR=[-0.06, 1.15, 0.4], fingL='cam', fingR='cam')], cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]], nhin=[[0, 'nv:ton']], bieucam_co=dict(happy=0.8))),
     hu=[dict(loai='den-long', vi=[4.5, 2.0, -4.9])], may=[dict(t=0, vi=[-1.4, 1.5, 6.2], nhin=[-2.8, 1.3, 3.9], fov=40)],
     thoai=[noi('vl', 'vl', 0.2, 'Sư phụ! Chiều nay may lắm — ở suối thì không vớt được, nhưng con đi một vòng trên núi thấy nhiều lắm! Sư phụ xem cái này được không? Con ngắm mãi — cái này giống cái cũ nhất!')])
shot('s20', dai=5.0, **VT_, nv=dict(ton=dict(ma=TON, hd=[tt([-2.0, 3.7], -76, handR=[-0.3, 1.3, 0.2], fingR='relax'), tt([-2.0, 3.7], -76, t0=2.6, handR=[-0.05, 1.3, 0.45], handL=[0.05, 1.3, 0.45], fingR='fist', fingL='fist', spine=[0.15, 0, 0])], nhin=[[0, 'nv:vl']], gio_toc=[[2.6, [0, 2.5, 0]]], bieucam=[[0, dict(angry=0.6)], [2.6, dict(angry=1, aa=0.6)]]),
     vl=dict(ma=VL, hd=[dung([-3.6, 4.1], 104, p=dict(spine=[0.2, 0, 0], head=[0.15, 0, 0]))], bieucam_co=dict(sad=0.6))), hu=[dict(loai='cuon-gio', tam=[-2.0, 0, 3.7], tu=2.6, den=3.8, r=1.2, cao=0.6), dict(loai='vat', ten='ho-lo', vi=[-1.2, 0.0, 3.0], rot=[0, 0, 1.5])],
     may=[dict(t=0, vi=[-1.8, 0.8, 5.0], nhin=[-2.1, 1.55, 3.7], fov=40)], hk=dict(rung=[[2.6, 0.15]]), thoai=[noi('ton', 'ton', 0.3, 'Ta cần… cái hồ lô… đầy linh khí… như cái trước! Ngươi mang cho ta cái hồ lô dại này — thì được cái rắm gì!!'), nghi(None, 'Cả ngày bị thằng ranh này dắt mũi! Lão phu còn ngu ngốc hái mấy quả về!', vai='ton', nv='ton')],
     am=dict(sfx=[['cop', 0.6, 0.3], ['gio-manh', 2.6, 0.3, 1.2]]))
# ---------- D. nghi ngờ ----------
CV = dict(boicanh='chinh-vien', gio='sang')
shot('s21', dai=3.6, **CV, nv=dict(ton=dict(ma=TON, hd=[di([-2, 6], [2, 0], 0, 3.6)], cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])], ['ho-lo', 'leftHand', dict(pos=[0, 0.02, 0.02])]], bieucam_co=dict(sad=0.4, angry=0.3)),
     s1=dict(ma='de-tu-hnp', mau=[0.5, 0.25, 0.6], hd=[dung([1.5, 3.0], -140, 'sau')], nhin=[[0, 'nv:ton']], bieucam_co=dict(happy=0.9)), s2=dict(ma='de-tu-hnp', mau=[0.45, 0.22, 0.55], hd=[dung([2.3, 3.4], -150, 'chap')], nhin=[[0, 'nv:ton']], bieucam_co=dict(happy=0.8))),
     may=[dict(t=0, vi=[3.5, 1.6, 6.5], nhin=[0.5, 1.2, 2.5], fov=44)], hk=dict(loc='sepia(0.3)'), thoai=[dan(0.2, 'Lão còn tự tay khoét ruột mấy quả hồ lô dại đổ nước suối vào… bị sư huynh trông thấy, cười cho một trận.')], am=dict(sfx=[['cuoi-xa', 1.6, 0.4, 1.4]]))
shot('s22', dai=3.6, **VT_, nv=dict(vl=dict(ma=VL, hd=[dung([-3.6, 4.1], 104)], nhin=[[0, 'nv:ton']], bieucam_co=dict(sad=0.4, surprised=0.3)), ton=dict(ma=TON, hd=[dung([-2.0, 3.7], -76, 'sau')])), may=[cam('vl', goc=-30, xa=0.85, fov=30)],
     thoai=[noi('vl', 'vl', 0.2, 'Con… con cũng không biết linh khí là gì. Sư phụ bảo tìm được hồ lô thì cho linh thạch… hay sư phụ nói cho con biết — linh khí là cái gì ạ?')])
shot('s23', dai=4.0, **VT_, nv=dict(ton=dict(ma=TON, hd=[dung([-2.0, 3.7], -76, 'sau', p=dict(spine=[-0.1, 0, 0.1]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.6, sad=0.4))), may=[cam('ton', goc=-25, xa=0.85, fov=30)],
     thoai=[nghi(0.3, 'Chưa tới Ngưng Khí tầng một — quả thật không cảm nhận được linh khí… Lẽ nào chỉ có đúng một cái hồ lô, thằng ngốc tình cờ nhặt được? Thế mà ta lại bỏ thuốc cản tu luyện vào cơm nó…', vai='ton', nv='ton')])
shot('s24', dai=3.6, **VT_, nv=dict(ton=dict(ma=TON, hd=[tt([-2.0, 3.7], -76, handR=[-0.1, 1.2, 0.4], fingR='cam'), tt([-2.0, 3.7], -76, t0=1.2, handR=[-0.3, 1.4, 0.5], fingR='palm')], cam=[['linh-thach', 'rightHand']], bieucam_co=dict(sad=0.5)),
     vl=dict(ma=VL, hd=[dung([-3.6, 4.1], 104), tt([-3.6, 4.1], 104, t0=1.5, handR=[-0.05, 1.1, 0.4], fingR='cam'), di([-3.6, 4.1], [-1.0, -3.5], 2.6, 3.6)], bieucam=[[1.6, dict(happy=0.9)]])),
     may=[dict(t=0, vi=[-1.4, 1.5, 6.2], nhin=[-2.8, 1.3, 3.9], fov=40)], thoai=[noi('ton', 'ton', 0.2, 'Linh thạch đã hứa đây. Cầm lấy mà tu luyện — mau chóng đạt Ngưng Khí tầng một.'), noi('vl', 'vl', None, 'Tạ ơn sư phụ!')])
shot('s25', dai=5.0, **VUON('dem'), nv=dict(ton=dict(ma=TON, hd=[dung([-1.0, 1.0], 160, 'sau')], bieucam_co=dict(angry=0.6, happy=0.2)), v2=dict(ma='dan-lang-1', hd=[dict(hd='nga', vi=[2.5, -1.2], huong=-90)], an=[[0, True], [2.0, False], [3.2, True]])),
     hu=[dict(loai='den-long', vi=[-0.2, 2.0, 0.4]), dict(loai='hao-quang', nv='v2', tu=2.0, den=3.2, mau='trang', manh=0.9)], may=[cam('ton', goc=-15, xa=1.0, fov=32), dict(t=1.6, vi=dict(nv='ton', bo='dau', goc=-15, xa=1.0), nhin=dict(nv='ton', bo='dau'), fov=32, den=dict(fov=30))],
     hk=dict(loc='saturate(0.6)'), thoai=[nghi(0.2, 'Tiếc con thì không bắt được sói. Chỉ còn cách cuối. Để nó đạt tầng một — thành tu sĩ rồi — dù phải tụt một tầng tu vi, ta cũng dùng sưu hồn thuật lên nó!', vai='ton', nv='ton'),
     dan(None, 'Sưu hồn — tiên thuật đơn giản mà độc ác. Bị sưu hồn, mười phần tám chín hồn phi phách tán; nhẹ nhất cũng ngây dại suốt đời. Chưa tới Kết Đan mà dùng lên phàm nhân sẽ bị phản phệ y như vậy. Với tu sĩ thì không bị hạn chế ấy — có điều cả đời chỉ dùng được tối đa ba lần, lần nào dùng tu vi cũng tụt lùi.')], am=dict(nhac='cang', nhac_to=0.35))
S[-1]['nv'].pop('v2'); S[-1]['hu'] = [dict(loai='den-long', vi=[-0.2, 2.0, 0.4])]
NH = NHO('dem', cuaSang='#2a3048')
shot('s26', dai=3.2, **NH, nv=dict(vl={**VLT([-0.9, -1.2], 0.48, 90), 'hd': [dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, p=dict(handL=[0.05, 0.3, 0.3], handR=[-0.05, 0.3, 0.3], fingL='cam', fingR='cam'))]}), hu=[dict(loai='vat', ten='linh-thach', vi=[-0.78, 0.86, -1.2]), dict(loai='loe-diem', vi=[-0.78, 0.9, -1.2], tu=0, mau='trang', co=0.3)],
     may=[cam('vl', goc=40, xa=1.0, fov=32)], thoai=[nghi(0.4, 'Cầm vào thấy đầu óc sáng rõ lạ thường…')])
shot('s27', dai=2.4, **NHO('sang-suong', cuaSang='#e8e0c8'), nv=dict(vl=VLT([-0.9, -1.2], 0.48, 90, bieucam=[[1.2, dict(sad=0.5)]])), may=[dict(t=0, vi=[1.4, 1.5, 1.0], nhin=[0.2, 1.2, -1.0], fov=46)], hk=dict(fade_vao=0.4), thoai=[nghi(1.0, 'Vẫn chẳng có gì.')])
NS = NHO('sang', cuaSang='#f0e0b0')
shot('s28', dai=3.6, **NS, nv=dict(ton=dict(ma=TON, hd=[di([0.4, 2.0], [0.4, 0.6], 0, 0.9), tt([0.4, 0.6], 180, t0=0.9, handL=[0.1, 1.1, 0.35], handR=[-0.1, 1.1, 0.35], fingL='cam', fingR='cam')], cam=[['bat-thuoc', 'rightHand', dict(pos=[0.05, 0, 0.05])]], bieucam_co=dict(angry=0.6)),
     vl=dict(ma=VL, hd=[dung([0.0, -0.6], 20), di([0.0, -0.6], [-0.2, -0.9], 1.2, 1.6)], nhin=[[0, 'nv:ton']], bieucam_co=dict(surprised=0.3, angry=0.2))), hu=[dict(loai='khoi', vi=[0.4, 1.2, 0.35], cao=0.6, n=10, co=0.08, a=0.3)],
     may=[dict(t=0, vi=[1.6, 1.4, -0.6], nhin=[0.2, 1.2, 0.0], fov=42)], thoai=[noi('vl', 'vl', 1.6, 'Sư phụ… đây là gì?')])
shot('s29', dai=3.6, **NS, nv=dict(ton=dict(ma=TON, hd=[tt([0.4, 0.6], 180, handL=[0.1, 1.1, 0.35], handR=[-0.1, 1.1, 0.35], fingL='cam', fingR='cam')], cam=[['bat-thuoc', 'rightHand', dict(pos=[0.05, 0, 0.05])]], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.9, aa=0.4))),
     may=[cam('ton', goc=-25, xa=0.9, fov=30)], hk=dict(rung=[[0.3, 0.08]]), thoai=[noi('ton', 'ton', 0.2, 'Ta hại ngươi được chắc? Bảo uống thì uống! Nếu không phải muốn ngươi mau đạt tầng một — ngươi tưởng ta thức cả đêm, tốn bao dược liệu quý mà nấu bát thuốc này?')])
shot('s30', dai=3.0, **NS, nv=dict(vl=dict(ma=VL, hd=[tt([-0.2, -0.9], 20, handR=[-0.05, 1.1, 0.35], fingR='cam'), tt([-0.2, -0.9], 20, t0=0.9, handR=[-0.02, 1.55, 0.15], fingR='cam', head=[-0.5, 0, 0])], cam=[['bat-thuoc', 'rightHand', dict(pos=[0.05, 0, 0.05])]], bieucam=[[0.9, dict(blink=1, angry=0.4)]])),
     may=[cam('vl', goc=40, xa=1.0, fov=32)], am=dict(sfx=[['nuoc', 1.2, 0.3]]))
shot('s31', dai=3.4, **NS, nv=dict(vl=dict(ma=VL, hd=[tt([-0.2, -0.9], 20, handR=[-0.1, 1.0, 0.3], fingR='cam'), dict(hd='quy', t0=1.6, vi=[-0.2, -0.9], huong=20, quy=0.3, p=dict(spine=[0.5, 0, 0], head=[0.4, 0, 0]))], cam=[['bat-thuoc', 'rightHand', dict(pos=[0.05, 0, 0.05])]], bieucam_co=dict(sad=0.8, angry=0.4), khong_chop=True)),
     hu=[dict(loai='hao-quang', nv='vl', tu=0.2, den=3.4, mau='vang', manh=0.6), dict(loai='vat', ten='bat-thuoc', vi=[0.05, 0.03, -0.6], tu=1.4)], may=[cam('vl', goc=30, xa=0.85, fov=30)], hk=dict(loc='saturate(1.2) hue-rotate(-8deg)', va=[[1.4, 0.35]], rung=[[0, 0.03], [1.0, 0.03], [2.0, 0.03]]),
     am=dict(sfx=[['go', 1.4, 0.5], ['trong-nho', 0.4, 0.2], ['trong-nho', 1.0, 0.2], ['trong-nho', 1.6, 0.2], ['trong-nho', 2.2, 0.2]]))
DA4 = [[-0.2, 0.05, -0.35], [-0.2, 0.05, -1.45], [0.35, 0.05, -0.9], [-0.75, 0.05, -0.9]]
LT4 = [dict(loai='vat', ten='linh-thach', vi=p) for p in DA4]
shot('s32', dai=3.6, **NS, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.2, -0.9], huong=20)], bieucam_co=dict(sad=0.5, blink=0.6)), ton=dict(ma=TON, hd=[dict(hd='tay-vai', vi=[0.3, -0.4], huong=-140, nv='vl', vai='phai')], bieucam_co=dict(sad=0.4, angry=0.3))),
     hu=[dict(loai='loe-diem', vi=[-0.15, 1.0, -0.75], tu=0.4, mau='lam', co=0.4)] + LT4, may=[dict(t=0, vi=[1.4, 1.3, 0.6], nhin=[-0.1, 0.8, -0.8], fov=42)],
     thoai=[noi('ton', 'ton', 0.6, 'Thổ nạp mau! Ta giúp ngươi hấp thu.'), nghi(None, 'Lần này lão phu bỏ vốn lớn rồi đấy — sau này ngươi phải trả lại hết!', vai='ton', nv='ton')])
shot('s33', dai=5.6, **NS, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.2, -0.9], huong=20)])), hu=LT4 + [dict(loai='noi-cong', nv='vl', tu=0.2, den=5.6, da=DA4)], cham=[[1.6, 4.6, 0.5]],
     may=[dict(t=0, vi=[1.3, 0.55, 0.3], nhin=[-0.2, 0.55, -0.9], fov=44)], am=dict(sfx=[['huyen-ao', 0.4, 0.3, 5.0], ['chuong-cao', 2.0, 0.15, 3.0]]))
shot('s34', dai=2.6, **NS, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.2, -0.9], huong=20)])), hu=LT4 + [dict(loai='noi-cong', nv='vl', tu=0, den=2.6, vo=0.8, da=DA4)],
     may=[cam('vl', bo='hong', goc=20, xa=0.8, cao=0.2, fov=32)], hk=dict(va=[[0.8, 0.6]]), am=dict(sfx=[['trong', 0.8, 0.7]]))
shot('s35', dai=4.0, **NS, nv=dict(ton=dict(ma=TON, hd=[dict(hd='tay-vai', vi=[0.3, -0.4], huong=-140, nv='vl', vai='phai')], bieucam_co=dict(sad=0.8, angry=0.3)), vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.2, -0.9], huong=20)])),
     hu=LT4, may=[cam('ton', goc=-25, xa=0.9, fov=30)], thoai=[nghi(0.2, 'Trọc khí ấy… là hoá linh thảo hôm qua ta bỏ vào cơm nó!', vai='ton', nv='ton'), dan(None, 'Lão thử đi thử lại… tới khi linh khí của thuốc tan hết, vẫn không tụ được một tia nào.')])
shot('s36', dai=3.6, **NS, nv=dict(ton=dict(ma=TON, hd=[dung([0.3, -0.4], -140, 'sau'), di([0.3, -0.4], [0.5, 2.2], 1.8, 3.0)], bieucam_co=dict(sad=0.7)), vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.2, -0.9], huong=20), dung([-0.2, -0.9], 20, t0=1.6)], nhin=[[1.6, 'nv:ton']], bieucam=[[1.2, dict(happy=0.7)], [3.0, dict(surprised=0.5)]])),
     may=[dict(t=0, vi=[1.4, 1.3, 0.6], nhin=[0.0, 1.0, -0.4], fov=44)], thoai=[noi('vl', 'vl', 1.8, 'Sư phụ, con thấy người nhẹ lắm, tạ…')], am=dict(sfx=[['go-duc', 3.0, 0.5]]))
shot('s37', dai=3.0, **VUON('sang'), nv=dict(vl=dict(ma=VL, hd=[dung([-3.0, 3.9], 60), di([-3.0, 3.9], [-7.6, 3.9], 1.2, 3.0)]), ton=dict(ma=TON, hd=[di([-1.0, 3.9], [-5.6, 3.9], 1.6, 3.0)], an=[[0, True], [1.6, False]])),
     hu=[dict(loai='cam-che', vi=[-5, 0, 3.8], r=1.5, tu=1.0, huong=90)], may=[dict(t=0, vi=[-1.2, 1.5, 6.8], nhin=[-4.2, 1.2, 3.4], fov=44)], hk=dict(tan_anh=[[1.6, 3.0]]), thoai=[noi('vl', 'vl', 0.2, 'Sư phụ, con ra suối xem hôm nay vận may thế nào!', to=1.2)])
# ---------- E. trục xuất ----------
shot('s38', dai=5.0, **SUOI('chieu'), nv=dict(ton=dict(ma=TON, hd=[dict(hd='ngoi-xom', vi=[3.2, -2.65], cao=2.32, huong=-120, p=dict(handR=[-0.05, 1.35, 0.25], fingR='fist', head=[0.2, 0, 0]))], bieucam=[[0, dict(aa=0.8, blink=1)], [1.6, dict(sad=0.7, blink=0.5)]]), vl=VLT()),
     may=[dict(t=0, vi=[0.2, 0.6, 1.4], nhin=[2.8, 2.2, -2.4], fov=46), dict(t=2.5, vi=[1.6, 2.6, -0.8], nhin=[3.1, 2.5, -2.6], fov=36)], chu=[dict(text='Một tháng', kieu='goc', tu=0.2, den=5.0)],
     thoai=[dan(0.2, 'Một tháng. Ngày nào cũng rình. Ngày nào cũng thất vọng. Tính khí lão mỗi ngày một tệ.')])
shot('s39', dai=4.2, **VUON('chieu'), nv=dict(ton=dict(ma=TON, hd=[tt([-1.0, 1.2], 0, handR=[-0.05, 1.15, 0.38], handL=[0.08, 1.0, 0.4], fingR='cam', fingL='cam')], cam=[['ho-lo-kho', 'rightHand', dict(rot=[2.0, 0, 0])], ['bat', 'leftHand']], nhin=[[0, 'nv:ton:tayT']], bieucam_co=dict(sad=0.7, angry=0.4))),
     may=[cam('ton', bo='tayP', goc=20, xa=0.6, cao=0.15, fov=32)], thoai=[nghi(0.3, 'Linh khí tan sạch… Nó chỉ tình cờ biến đổi. Thằng ngốc nhặt được… làm gì có cái thứ hai. Một tháng trời của ta!', vai='ton', nv='ton')])
shot('s40', dai=3.6, **VUON('chieu'), nv=dict(ton=dict(ma=TON, hd=[tt([-2.0, 3.7], -90, handR=[-0.3, 1.45, 0.4], fingR='sword'), tt([-2.0, 3.7], -90, t0=2.2, handR=[-0.5, 1.2, 0.2], fingR='palm')], bieucam_co=dict(angry=1, aa=0.5)), vl=dict(ma=VL, hd=[dung([-3.4, 4.2], 90, p=dict(spine=[0.25, 0, 0]))])),
     hu=[dict(loai='vat', ten='tay-nai', vi=[-6.4, 0.05, 3.9]), dict(loai='cuon-gio', tam=[-2.0, 0, 3.7], tu=2.2, den=3.0, r=1.0, cao=0.5)], may=[dict(t=0, vi=[-1.0, 0.9, 5.4], nhin=[-2.4, 1.5, 3.7], fov=42)], hk=dict(rung=[[2.2, 0.1]]),
     thoai=[noi('ton', 'ton', 0.3, '…Cút! Cút khỏi Chính Viện! Đừng để lão phu trông thấy mặt!', to=1.2)])
shot('s40b', dai=3.6, **VUON('chieu'), nv=dict(ton=dict(ma=TON, hd=[tt([-2.0, 3.7], -90, spine=[-0.1, 0, 0], handR=[-0.15, 1.0, 0.25], fingR='palm'), tt([-2.0, 3.7], -60, t0=2.6, handR=[-0.55, 1.3, 0.3], fingR='palm')], bieucam=[[0, dict(angry=0.8, aa=0.4)], [2.6, dict(angry=0.5)]])),
     may=[cam('ton', goc=-20, xa=1.0, fov=32)], thoai=[nghi(0.3, 'Thằng này tháng qua tuy uống thuốc luôn, nhưng không có mười năm tám năm thì đừng mong tới Ngưng Khí tầng một — trừ phi lão phu nhẫn tâm, chẳng tiếc thảo dược mà cho nó uống tiếp. Hừ — đời nào!', vai='ton', nv='ton')],
     am=dict(sfx=[['cop', 0.1, 0.4]]))
shot('s41', dai=3.4, **CV, nv=dict(vl=dict(ma=VL, hd=[tt([0, 11.0], 0, spine=[0.6, 0, 0], handR=[-0.1, 0.35, 0.4], fingR='cam'), dung([0, 11.0], 180, t0=1.0), di([0, 11.0], [0.5, 15], 1.8, 3.4)], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]], bieucam=[[1.2, dict(happy=0.5)]]),
     by=dict(ma=BY, hd=[dict(hd='toa-thien', vi=[-4.6, 2.1], cao=2.48, huong=60)], bieucam_co=dict(happy=1, aa=0.5))), may=[dict(t=0, vi=[2.0, 1.4, 14], nhin=[-0.5, 1.6, 8], fov=46)],
     thoai=[dan(0.2, 'Không lâu sau, Tôn Đại Trụ quên luôn mình từng có một đệ tử.'), nghi(None, 'Tự do rồi.')], am=dict(sfx=[['cuoi-xa', 0.2, 0.3, 1.4]]))
S[-1]['nv']['vl']['hd'][0]['t0'] = 0
# ---------- F. chín mây ----------
shot('s42', dai=5.6, boicanh='bai-khao-hach', gio='sang', may=[dict(t=0, vi=[10, 8, 30], nhin=[38, 38, -70], fov=40, den=dict(nhin=[38, 60, -70]))],
     chu=[dict(text='Ngưng Khí', kieu='nho', y=0.82, tu=0.2, den=1.2), dict(text='Trúc Cơ', kieu='nho', y=0.66, tu=1.2, den=2.2), dict(text='Kết Đan — 2 vị, hậu sơn', kieu='nho', y=0.5, tu=2.2, den=3.4), dict(text='Nguyên Anh', kieu='nho', y=0.36, tu=3.4, den=4.4), dict(text='Hoá Thần', kieu='nho', y=0.22, tu=4.4, den=5.6)],
     thoai=[dan(0.2, 'Tu tiên có năm cảnh giới: Ngưng Khí, Trúc Cơ, Kết Đan, Nguyên Anh, Hoá Thần. Cả Hằng Nhạc chỉ có hai vị Kết Đan, bế quan ở hậu sơn. Trúc Cơ chưa tới mười người. Còn lại đều ở Ngưng Khí — như Tôn Đại Trụ, mới tầng năm.')])
shot('s42b', dai=6.0, boicanh='hnp-khu', gio='chieu', nv=dict(vl=dict(ma=VL, hd=[di([4, 0.2], [11, 0.0], 0, 6.0, chuky=0.6)], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]], bieucam=[[3.0, dict(happy=0.3)]]),
     k1=dict(ma='de-tu-hnp', hd=[dung([7.5, -2.6], 150, 'khoanh')], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.6)), k2=dict(ma='nu-ky-danh', hd=[dung([8.3, -2.4], 170)], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.4))),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-40, xa=2.6, cao=0.1), nhin=dict(nv='vl', bo='nguc'), fov=40)],
     thoai=[dan(0.2, 'Tu tiên rất khó — tốn vô số thời gian. Thiên tư kém một chút, một đời mấy chục năm căn bản không đủ. Trúc Cơ trở lên càng khỏi nói: ngoài linh khí dồi dào, còn phải có cơ duyên trời cho và ngộ tính — thiếu một thứ cũng không được.'),
            nghi(None, 'Linh khí… quan trọng nhất. Nhìn cái cách Tôn Đại Trụ quý cái hồ lô — nước ngâm châu hẳn đậm linh khí lắm. Chỗ giấu còn ba hồ lô sương — chắc còn đậm hơn! Bị đuổi ra — khỏi bị lão rình. Tốt quá.')], am=dict(nen=[['dam-dong', 0.15]]))
shot('s43', dai=3.6, boicanh='hnp-khu', gio='hoang-hon', nv=dict(vl=dict(ma=VL, hd=[di([13, -1.2], [16.0, -1.5], 0, 1.6), dung([16.0, -1.5], 180, t0=1.6, p=dict(head=[0.1, 0, 0])), tt([16.0, -1.5], 180, t0=2.4, spine=[0.5, 0, 0], handL=[0.05, 0.4, 0.4], fingL='cam')], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]])),
     may=[dict(t=0, vi=[12.5, 1.6, 2.2], nhin=[16, 1.2, -3], fov=44)], chu=[dict(text='Hoả viện', kieu='goc', tu=0.3, den=3.6)], hk=dict(loc='saturate(1.1) sepia(0.15)'),
     thoai=[dan(0.3, 'Nội môn đệ tử được tự chọn chỗ ở trong năm phó viện. Cậu chọn gian hẻo lánh nhất ở Hoả viện, sát Đông Môn.')])
shot('s44', dai=3.6, **CV, nv=dict(vl=dict(ma=VL, hd=[tt([6.0, -1.0], 90, handR=[-0.05, 1.1, 0.45], fingR='palm')], cam=[['linh-thach', 'rightHand']])), hu=[dict(loai='ban', vi=[6.5, 0, -1.0], w=0.8, d=0.6, h=0.9), dict(loai='vat', ten='linh-thach', vi=[6.4, 0.95, -1.1])],
     may=[cam('vl', bo='tayP', goc=30, xa=0.6, cao=0.15, fov=32)], thoai=[dan(0.3, 'Ngày mười mỗi tháng, nội môn đệ tử lên đan phòng lĩnh một mảnh hạ phẩm linh thạch và một viên Đoạt Linh Đan. Mười mảnh đổi được một khối.')])
shot('s45', dai=3.0, **SUOI('chieu'), nv=dict(vl=VLT(), ton=dict(ma=TON, hd=[dict(hd='ngoi-xom', vi=[3.2, -2.65], cao=2.32, huong=-120)], an=[[1.5, True]])), may=[dict(t=0, vi=[-1.6, 1.4, 3.2], nhin=[1.6, 1.4, -1.4], fov=46)],
     hk=dict(fade_vao=0.2), thoai=[dan(0.2, 'Tôn Đại Trụ còn rình thêm hơn mười ngày… rồi mới chết hẳn lòng.')])
HG = dict(boicanh='hoc-giau', gio='dem')
shot('s46', dai=4.0, **HG, nv=dict(vl=dict(ma=VL, hd=[di([-4, 2], [0.4, -0.2], 0, 1.6), dict(hd='mu-nuoc', t0=1.6, vi=[0.4, -0.3], huong=180, chuky=0.9)])), hu=[dict(loai='vat', ten='ho-lo', vi=[-0.2, 0.0, -0.9]), dict(loai='vat', ten='hat-chau-9', vi=[0.4, 0.03, -0.9]), dict(loai='hut', vi=[0.4, 0.6, -0.5], tu=3.0, den=4.0)],
     may=[dict(t=0, vi=[2.2, 1.3, 1.4], nhin=[0.4, 0.5, -0.8], fov=42)], chu=[dict(text='Một tháng sau — nửa đêm', kieu='goc', tu=0.2, den=4.0)], am=dict(sfx=[['vut-nhanh', 3.2, 0.2, 0.4]], nen=[['de', 0.12]]))
HV = dict(boicanh='trong-nha', gio='dem', bc=dict(cuaSang='#2a3048'), hu=[dict(loai='ban', vi=[0.4, 0, -0.6], w=1.0, d=0.6, h=0.72)])
shot('s47', dai=3.4, **HV, nv=dict(vl=dict(ma=VL, hd=[dung([0.4, 1.9], 0, p=dict(head=[0.05, 0.4, 0])), di([0.4, 1.9], [0.4, 0.2], 1.4, 2.2), ngoi([0.4, 0.45, 0.05], 180, t0=2.2)])), may=[dict(t=0, vi=[1.6, 1.5, -1.2], nhin=[0.4, 1.1, 0.8], fov=44)],
     thoai=[dan(0.3, 'Mấy ngày liền không thấy gì lạ, cậu mới yên tâm.')])
S[-1]['hu'] = HV['hu'] + [dict(loai='vat', ten='hat-chau-9', vi=[0.3, 0.76, -0.55], tu=3.0), dict(loai='vat', ten='ho-lo', vi=[0.55, 0.74, -0.7], tu=3.0)]
shot('s48', dai=5.2, **HV, nv=dict(vl=dict(ma=VL, hd=[ngoi([0.4, 0.45, 0.05], 180, 'dui', p=dict(handR=[-0.02, 1.0, 0.35], handL=[0.05, 0.98, 0.35], fingR='cam', fingL='sword'))], cam=[['hat-chau-9', 'rightHand', dict(pos=[0, 0.03, 0.02])]], nhin=[[0, 'nv:vl:tayP']], bieucam=[[3.0, dict(surprised=0.4)]])),
     may=[cam('vl', bo='tayP', goc=-20, xa=0.42, cao=0.08, fov=28)], thoai=[nghi(0.5, 'Chín đám mây. Núi ẩm nhiều — nó hút không ít hơi nước. Chỗ trống này… chắc là đám thứ mười — có lẽ là cuối cùng.')])
shot('s49', dai=4.0, **{k: v for k, v in HV.items() if k != 'hu'}, hu=HV['hu'] + [dict(loai='vat', ten='ho-lo', vi=[0.3, 0.74, -0.55]), dict(loai='vat', ten='ho-lo', vi=[0.5, 0.74, -0.7]), dict(loai='vat', ten='ho-lo', vi=[0.7, 0.74, -0.55]), dict(loai='suong', vi=[0.5, 0.95, -0.7], tu=0.5)],
     may=[dict(t=0, vi=[0.9, 1.15, -0.2], nhin=[0.5, 0.8, -0.62], fov=32)], am=dict(sfx=[['chuong-cao', 0.6, 0.15, 1.5]]))
shot('s50', dai=4.4, **HV, nv=dict(vl=dict(ma=VL, hd=[ngoi([0.4, 0.45, 0.05], 180)], nhin=[[0, [0.3, 0.8, -0.55]], [1.2, [0.55, 0.8, -0.7]], [2.4, [0.3, 0.8, -0.55]]], bieucam=[[2.6, dict(surprised=0.5, happy=0.3)]])), may=[cam('vl', goc=-25, xa=0.75, fov=30)],
     thoai=[nghi(0.3, 'Châu cần hơi nước để thêm mây. Nếu đổ hết ba hồ lô sương này lên châu… có thúc được đám mây thứ mười ngay không? Mười mây rồi — sẽ xảy ra chuyện gì?')])
shot('s51', dai=3.0, **dict(HV, gio='chieu', bc=dict(cuaSang='#f0d090')), nv=dict(vl=dict(ma=VL, hd=[tt([0.4, 0.05], 180, handR=[-0.05, 1.2, 0.35], fingR='cam'), dung([0.4, 0.3], 0, t0=1.6)], cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]], nhin=[[0.6, [2.4, 1.5, -0.9]]])),
     may=[dict(t=0, vi=[1.6, 1.5, 1.2], nhin=[0.4, 1.1, -0.2], fov=44)], thoai=[nghi(1.0, 'Hôm nay ngày mười. Lĩnh thuốc trước đã.')])
# ---------- G. kết: đan phòng ----------
CVT = dict(boicanh='chinh-vien', gio='chang-vang')
LO = dict(loai='anh-sang', vi=[6.8, 1.0, -1.0], mau=0xff6a30, manh=4, xa=6)
NHOM = lambda **ov: {**dict(vt=dict(ma=VT, hd=[tt([4.4, 0.6], -100, handR=[-0.1, 1.2, 0.4], fingR='cam')], cam=[['hoa-vang', 'rightHand']], nhin=[[0, 'nv:chu']], bieucam_co=dict(happy=0.7)),
                         chu=dict(ma=CHU, hd=[dung([3.3, 0.9], 80, 'chap')], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.5)), tu=dict(ma=TU, hd=[dung([4.0, -0.6], -20, 'khoanh')], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.3, angry=0.2)),
                         mn=dict(ma=MN, hd=[dict(hd='toa-thien', vi=[5.2, 1.6], huong=-120)], bieucam_co=dict(blink=0.5))), **ov}
shot('s52', dai=3.6, **CVT, nv=dict(vl=dict(ma=VL, hd=[di([-3, 4], [0.5, 2.2], 0, 2.2), dung([0.5, 2.2], 100, t0=2.2)], bieucam=[[2.4, dict(angry=0.3)]])), hu=[LO], may=[dict(t=0, vi=[-2.0, 1.6, 6.5], nhin=[2.5, 1.5, 0], fov=46)],
     chu=[dict(text='Đan phòng — Chính Viện', kieu='goc', tu=0.3, den=3.6)], thoai=[noi('vt', None, 2.4, 'Chu sư tỷ…', vong=True)])
shot('s53', dai=5.6, **CVT, nv=NHOM(), hu=[LO], may=[dict(t=0, vi=[2.2, 1.5, 3.2], nhin=[4.2, 1.2, 0.4], fov=42)],
     thoai=[noi('vt', 'vt', 0.2, 'Chu sư tỷ, sư phụ bắt đệ bế quan ba tháng xung kích Ngưng Khí tầng một, nhưng lòng đệ cứ nghĩ tới tỷ… Đêm qua luyện thành, đệ liền vào núi hái đóa hoa này cho tỷ. Có một con rắn lớn canh nó — đệ giết nó, tay còn bị thương đây.')])
ten(S, 's53', 'Vương Trác — nay là nội môn đệ tử', tu=0.3)
shot('s54', dai=4.6, **CVT, nv=NHOM(tu=dict(ma=TU, hd=[dung([4.0, -0.6], -20, 'khoanh', p=dict(head=[0, 0, 0.2]))], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.6))), hu=[LO], may=[cam('tu', goc=-20, xa=1.0, fov=32)],
     thoai=[noi('nu', 'tu', 0.2, 'Vương sư huynh, nhà muội đời đời làm đông y — đây rõ ràng là hoa minh nhật hương bình thường thôi, muội lên núi là thấy cả đống. Đây là lần đầu muội nghe nói có rắn thích canh nó đấy.')])
ten(S, 's54', 'Từ sư muội (thiếu nữ đạt linh căn ngày khảo hạch)', tu=0.3)
shot('s55', dai=2.4, **CVT, nv=NHOM(chu=dict(ma=CHU, hd=[tt([3.3, 0.9], 80, handR=[-0.02, 1.45, 0.15], fingR='cam')], bieucam_co=dict(happy=0.8, blink=0.5))), hu=[LO], may=[cam('chu', goc=30, xa=0.8, fov=30)])
ten(S, 's55', 'Chu sư tỷ', tu=0.2, den=2.4)
shot('s56', dai=2.4, **CVT, nv=NHOM(vt=dict(ma=VT, hd=[tt([4.4, 0.6], -100, handR=[-0.1, 1.2, 0.4], fingR='cam')], cam=[['hoa-vang', 'rightHand']], nhin=[[0, 'nv:tu']], bieucam_co=dict(surprised=0.4, sad=0.4, aa=0.3))), hu=[LO], may=[cam('vt', goc=-25, xa=0.8, fov=30)])
shot('s57', dai=3.0, **CVT, nv=NHOM(vl=dict(ma=VL, hd=[di([0.5, 2.2], [2.0, 1.6], 0, 1.6), dung([2.0, 1.6], 100, t0=1.6)])), hu=[LO], may=[dict(t=0, vi=[6.0, 1.5, 3.4], nhin=[2.0, 1.2, 1.5], fov=44)], am=dict(sfx=[['go', 0.4, 0.15], ['go', 1.0, 0.15]]))
for k in ('vt', 'chu', 'tu'): S[-1]['nv'][k]['nhin'] = [[0, 'nv:' + ('chu' if k == 'vt' else 'vt')], [1.2, 'nv:vl']]
VL_G = dict(ma=VL, hd=[dung([2.0, 1.6], 100)], nhin=[[0, 'nv:vt']], bieucam_co=dict(neutral=1))
shot('s58', dai=3.2, **CVT, nv=NHOM(vt=dict(ma=VT, hd=[tt([4.4, 0.6], -100, handR=[-0.1, 1.2, 0.4], fingR='palm')], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=1, aa=0.6)), vl=VL_G), hu=[LO, dict(loai='vat', ten='hoa-vang', vi=[4.2, 0.02, 0.7], tu=2.0)], cham=[[0.6, 2.0, 0.4]],
     may=[cam('vt', goc=-25, xa=0.8, fov=30)], thoai=[noi('vt', 'vt', 0.4, 'Vương Lâm! Mày… sao mày lại ở đây?! Giờ này mày phải đang ở nhà làm thợ mộc với cha mày chứ!', to=1.2)])
shot('s59', dai=3.6, **CVT, nv=NHOM(tu=dict(ma=TU, hd=[tt([4.0, -0.6], -60, handR=[-0.05, 1.45, 0.15], fingR='cam'), tt([4.0, -0.6], -60, t0=1.0, handR=[-0.3, 1.35, 0.45], fingR='sword')], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.7, happy=0.3)), vl=VL_G), hu=[LO],
     may=[cam('tu', goc=-30, xa=1.0, fov=32)], thoai=[noi('nu', 'tu', 0.3, 'Vương Lâm? A — ngươi chính là Vương Lâm! Cái đứa nhờ tự sát mới thành ký danh, lại nhờ nịnh nọt mới thành đệ tử Tôn sư thúc — là ngươi đấy à!')])
shot('s60', dai=2.6, **CVT, nv=NHOM(chu=dict(ma=CHU, hd=[dung([3.3, 0.9], 80, 'chap', p=dict(head=[0, 0, 0.2]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.5, blink=0.3)), vl=VL_G), hu=[LO], may=[cam('chu', goc=25, xa=0.75, fov=28)])
shot('s61', dai=2.6, **CVT, nv=NHOM(mn=dict(ma=MN, hd=[dict(hd='toa-thien', vi=[5.2, 1.6], huong=-120, p=dict(head=[-0.2, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.4, happy=0.3, blink=0.4)), vl=VL_G), hu=[LO], may=[cam('mn', goc=-20, xa=0.9, cao=-0.1, fov=30)])
shot('s62', dai=4.6, **CVT, nv=NHOM(vl=dict(ma=VL, hd=[dung([2.0, 1.6], 100)], nhin=[[0, 'nv:mn'], [1.0, 'nv:tu'], [2.4, 'nv:vt']], bieucam_co=dict(neutral=1))), hu=[LO], may=[dict(t=0, vi=[3.2, 1.4, 4.2], nhin=[3.4, 1.2, 0.6], fov=46)],
     dong_bang=None, thoai=[nghi(1.0, 'Là nàng… thiếu nữ được chọn ngày ấy.')], chu=[dict(text='Tập sau: Đoạt Linh', kieu='giua', tu=3.6, den=4.6)], am=dict(sfx=[['trong', 3.5, 0.6]]))
S[-1].pop('dong_bang')
for k in ('vt', 'chu', 'tu', 'mn'): S[-1]['nv'][k]['nhin'] = [[0, 'nv:vl']]

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
        if l.get('nv') is None: l.pop('nv', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-10', tieu_de='Tiên Nghịch — Tập 10: Hồ lô', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
