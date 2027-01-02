# Sinh shot Tập 50 "Thạch châu" (Chương 99–100) theo kich-ban/tap-50.md. Chạy: python shot/tap-50/_viet.py
# Bối cảnh: 'hang-thi-am' (bang: tu luyện thất — VL ngồi giữa (0,·,0) quay +x, lỗ vách trái, cửa phải (+x); mo t: vách tan chảy mở lối · duong: đường hang / ống đá thần thức · sau: hang tối — hang quan tài + hang xác khổng lồ).
# Thần thức = sợi chỉ sáng (vet-sang/phun-khi) luồn trong ống; "cửa" hàn khí = màng trắng đặc (khoi + loe-diem). Xác khổng lồ: dan-lang nhuộm xám, co 14, nằm lơ lửng; cây tím xanh = gan-xanh tím + hạt.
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
def nghi(at, text): return noi('vl4', 'vl', at, text, nghi=True)
VLA, MN, DT = 'vuong-lam-27t-ao-den', 'moc-nhung', 'de-tu-thi-am'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
QUAN = [['quan-tai-nho', 'spine', dict(pos=[0, 0.1, -0.55])]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
MH = dict(loc='sepia(0.55) brightness(0.9) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)
TT_HK = dict(loc='brightness(0.7) saturate(0.6) contrast(1.2) hue-rotate(-10deg)')   # cảnh thần thức dưới đất
HB = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='bang', dong=-3), **bc))
HD = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='duong'), **bc))
HS = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='sau'), **bc))
TOA = lambda p=None, **k: dict(dict(ma=VLA, hd=[dict(hd='toa-thien', vi=[0, 0], huong=90, **({'p': p} if p else {}))], cam=CHAU_CO), **k)
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd), cam=CHAU_CO), **k)
CAM_NHIN = lambda **k: cam(goc=-30, xa=0.75, fov=28, **k)
TAY_CHAU = dict(handR=[-0.05, 1.05, 0.35], fingR='cam', head=[0.35, 0, 0])
CHAU_TAY = [['hat-chau-la', 'rightHand', dict(pos=[0, 0.03, 0.03], scale=1.6)]]
CHAU_V = [0.36, 1.08, 0.05]
GIOT = lambda tu=0, n=14, **k: dict(dict(loai='hat-linh', tam=CHAU_V, r=0.03, cao=0.03, n=n, mau='lam2', tu=tu), **k)
LA = lambda n, tu=0: [dict(loai='loe-diem', vi=[CHAU_V[0] + 0.02, CHAU_V[1] + 0.012 * (i - (n - 1) / 2), CHAU_V[2] + 0.01 * (i % 2)], tu=tu + i * 0.3, mau='luc', co=0.012) for i in range(n)]
CAN_CHAU = dict(t=0, vi=dict(nv='vl', bo='tayP', goc=-35, xa=0.75, cao=0.1), nhin=dict(nv='vl', bo='tayP'), fov=30)
HO_LO = lambda **k: [['ho-lo', 'leftHand', dict(dict(pos=[0, 0.03, 0.04]), **k)]]
KHI = lambda tu=0, **bc: HB(khi=tu, **bc)

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='thong-thien', gio='sang', bc=dict(may7=True, dau=[-9, 99], ho=-9, cot=-9, hinh_chau=[-9, 99]), nv={}, may=[dict(t=0, vi=[0, 60, 60], nhin=[0, 105, 0], fov=56)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Trời Triệu quốc phủ mây bảy sắc. Sứ giả liên minh phát lệnh bài cho các phái — và truy tìm một hạt châu đá khắc mây: chính là hạt châu trên ngực Vương Lâm.')])
shot('s02', dai=2.6, **HB(), may=[dict(t=0, vi=[1.6, 1.4, 1.6], nhin=[0, 0.9, 0], fov=50)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 50: Thạch châu', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — SAU UY ÁP
shot('s03', dai=5.0, **HB(), nv=dict(vl=TOA(khong_chop=True, bieucam=[[0.4, dict(angry=0.4)], [2.6, dict(sad=0.3, angry=0.5)]])), may=[CAM_NHIN()], thoai=[nghi(0.3, 'Uy áp vừa hiện — Dạ Tự Tại đã truyền lệnh rời đi. Trong này nhất định có vấn đề!')])
shot('s04', dai=4.0, **HB(), nv=dict(vl=TOA(bieucam_co=dict(angry=0.3, blink=0.3))), may=[cam(goc=25, xa=0.7, fov=26)], thoai=[nghi(0.3, 'Dù lão đi rồi — trong tông ắt càng canh nghiêm. Muốn trốn — không phải lúc.')])
GON = [dict(loai='than-thuc', vi=[0, 1.2, 0], r=2.9, tu=0.6), dict(loai='loe-diem', vi=[-2.6, 1.3, 0.6], tu=1.6, mau='trang', co=0.05), dict(loai='loe-diem', vi=[-2.5, 0.8, -0.8], tu=1.9, mau='trang', co=0.05)]
shot('s05', dai=4.6, **HB(), hu=GON, nv=dict(vl=TOA(bieucam_co=dict(blink=1))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[1.8, 1.5, 1.6], nhin=[-1.6, 1.1, 0], fov=58)])
SOI = lambda tu=0, den=None, x1=30, **k: dict({'loai': 'vet-sang', 'a': [-2, 1.0, 0], 'b': [x1, 0.6, 0], 'tu': tu, 'mau': 'trang', **({'den': den} if den is not None else {})}, **k)
KHI_ONG = lambda n=6, tu=0: [dict(loai='khoi', vi=[4 + i * 3, 0.5, 0], cao=1.6, n=10, co=0.6, a=0.35, mau=[0.85, 0.9, 0.95], tu=tu) for i in range(n)]
shot('s06', dai=5.0, **HD(ra=200), hu=[SOI(0.2)] + KHI_ONG(), nv={}, may=[dict(t=0, vi=[-1, 1.0, 0.6], nhin=[12, 0.7, 0], fov=60, den=dict(vi=[8, 0.9, 0.4]))], hk=TT_HK,
     thoai=[dan(0.4, 'Nhưng trong lỗ hàn khí bức người, sâu không lường; thần thức dò vào gần trăm trượng — vẫn không thấy gì lạ; chỉ thấy hàn khí càng nặng, thần thức ẩn hiện dấu hiệu tan rã.')])
XOAY = [dict(loai='hao-quang', nv='vl', tu=0.6, mau='lam'), dict(loai='trieu-han', tam=[0, 0.9, 0], r=2.6, toc=2.6, n=400, cao=1.6, co=0.08, tu=1.2, mau=[0.85, 0.9, 1.0])]
shot('s07', dai=5.0, **KHI(1.0), hu=XOAY, nv=dict(vl=TOA(dict(handR=[-0.1, 1.2, 0.35], handL=[0.1, 1.2, 0.35], fingR='chi', fingL='chi'), mau=[0.75, 0.85, 1.0], bieucam_co=dict(blink=1))), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[1.9, 1.5, 1.5], nhin=[0, 1.0, 0], fov=56)], am=dict(sfx=[['gio', 0.8, 0.5, 4]]))
PHONG = lambda x, **k: dict(dict(ma=DT, hd=[dict(hd='toa-thien', vi=[x, 0], huong=180)], cam=QUAN, bieucam=[[1.0 + x * 0.1, dict(blink=0, surprised=0.6)]], nhin=[[1.4, [x + 0.4, 1.0, -1.9]]]), **k)
shot('s08', dai=5.0, **HD(), hu=[dict(loai='khoi', vi=[i * 2.5 + 0.4, 1.0, -1.6], cao=0.6, n=6, co=0.3, a=0.2, mau=[0.85, 0.9, 0.95], den=1.2) for i in range(4)], nv={f'd{i}': PHONG(i * 2.5) for i in range(4)}, may=[dict(t=0, vi=[-2, 1.2, 1.6], nhin=[4, 0.8, -0.3], fov=50)],
     thoai=[dan(0.3, 'Các đệ tử bế quan đều rõ thấy: hàn khí đang giảm đi rất nhiều. Nhưng hàn khí đến từ một nơi thần bí sâu dưới lòng đất — không ai quan sát được — ai cũng lấy làm lạ.')])
shot('s09', dai=3.6, **KHI(-3), hu=[dict(XOAY[1], tu=-3, den=0.8)], nv=dict(vl=TOA(bieucam=[[0.6, dict(angry=0.3)], [1.2, dict(blink=1)]])), may=[CAM_NHIN()])
# ĐOẠN C — CHÂU ĐỌNG DỊCH
shot('s10', dai=3.6, **HB(), hu=[dict(loai='loe-diem', vi=[0.1, 1.2, 0], tu=0.3, mau='lam2', co=0.05)], nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90), dict(hd='toa-thien', vi=[0, 0], huong=90, t0=1.2, p=TAY_CHAU), bieucam=[[0.4, dict(surprised=0.5)]], cam=[['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6, den=1.2)], ['hat-chau-la', 'rightHand', dict(pos=[0, 0.03, 0.03], tu=1.2)]])),
     may=[cam(bo='nguc', goc=-25, xa=0.7, fov=30)])
VL_CHAU = lambda *extra, **k: VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=TAY_CHAU), *extra, cam=CHAU_TAY, **k)
shot('s11', dai=4.0, **HB(), hu=[GIOT()] + LA(1, -3), nv=dict(vl=VL_CHAU()), may=[dict(CAN_CHAU, den=dict(fov=24))])
MC = dict(boicanh='mong-canh', gio='sang', bc={})
shot('s12', dai=8.0, **MC, hu=[dict(loai='hat-linh', tam=[0.8, 0.6, 0], r=0.1, cao=0.3, n=10, mau='trang', tu=2.0)], nv=dict(vl=dict(ma='vuong-lam-24t-toc-dai', hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.05, 1.3, 0.3], fingR='cam'))], cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.03, 0.04])]], bieucam=[[3.0, dict(sad=0.3)]])),
     may=[dict(t=0, vi=[1.4, 1.2, 2.4], nhin=[0.2, 0.9, 0], fov=46)], hk=MH,
     thoai=[dan(0.3, 'Vương Lâm mừng rỡ. Nhược điểm duy nhất của Thiên Nghịch châu: không gian bên trong không có chút linh lực — chỉ có thể dùng linh dịch mà tu. Nhưng linh dịch uống lâu thì hiệu quả càng kém; chỉ có sương mới giữ được hiệu quả. Mà sương thu quá chậm — nên từ khi tu Hoàng Tuyền Thăng Khiếu Quyết, Vương Lâm ít vào mộng cảnh; sương thì vẫn thu, để dành sau này.')])
HOLO_L = dict(handL=[0.05, 1.0, 0.38], fingL='cam')
shot('s13', dai=5.0, **HB(), hu=[GIOT(den=2.6), dict(loai='phun-khi', tu_vi=CHAU_V, den_vi=[CHAU_V[0] + 0.02, CHAU_V[1] - 0.06, CHAU_V[2] + 0.1], tu=2.6, den=4.6, mau=[0.5, 0.8, 1.0], day=0.006)] + LA(1, -3),
     nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=TAY_CHAU), dict(hd='toa-thien', vi=[0, 0], huong=90, t0=2.4, p=dict(TAY_CHAU, **HOLO_L)), cam=CHAU_TAY + HO_LO(tu=2.4))), may=[dict(CAN_CHAU, fov=36)],
     thoai=[dan(0.3, 'Giờ đây, không biết vì sao, hạt châu lại đọng nhiều dịch đến thế. Vương Lâm cảm rõ — dịch này thuộc tính âm hàn, mà dao động linh khí chẳng khác gì sương.')])
shot('s14', dai=5.0, **KHI(0.4), hu=[dict(loai='phun-khi', tu_vi=[-2.4, 1.2, 0.5], den_vi=CHAU_V, tu=0.6, den=4.6, mau=[0.9, 0.95, 1.0], day=0.01), GIOT(2.6, 8)] + LA(1, -3), nv=dict(vl=VL_CHAU()), cham=[[0, 5, 0.6]], may=[dict(CAN_CHAU, fov=40)])
HL_LAM = [['ho-lo', 'rightHand', dict(pos=[0, 0.03, 0.04])]]
shot('s15', dai=5.0, **HB(), hu=[dict(loai='loe-diem', vi=[0.36, 1.06, 0.05], tu=0.2, mau='lam', co=0.15), dict(loai='suong', vi=[0.36, 1.06, 0.05], tu=0.6)],
     nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=TAY_CHAU), cam=HL_LAM, bieucam=[[1.0, dict(surprised=0.3)]])), may=[dict(CAN_CHAU, fov=34)], thoai=[dan(1.4, 'Nếu là người khác — e chạm một cái thôi, hàn khí thấu xương, máu thịt đông cứng.')])
shot('s16', dai=4.6, **HB(), hu=LA(1, -3) + [dict(loai='loe-diem', vi=[CHAU_V[0] + 0.02, CHAU_V[1] + 0.012, CHAU_V[2] + 0.01], tu=1.4, mau='luc', co=0.02), dict(loai='loe-diem', vi=CHAU_V, tu=1.4, mau='lam2', co=0.05)], nv=dict(vl=VL_CHAU(bieucam=[[1.6, dict(surprised=0.5)]])), cham=[[0.6, 3.0, 0.5]],
     may=[dict(CAN_CHAU, den=dict(fov=22))])
NGU = [dict(loai='qua-cau', vi=[-2 + i, 2.2, -2], r=0.3, mau=m, tu=0.4 + i * 0.3) for i, m in enumerate([[0.95, 0.85, 0.4], [0.35, 0.9, 0.45], [0.35, 0.6, 1.0], [1.0, 0.35, 0.25], [0.7, 0.55, 0.35]])] + [dict(loai='loe-diem', vi=[-1 + j * 0.2 - 0.9, 1.5, -2], tu=3 + j * 0.2, mau='luc' if j < 2 else 'xam', co=0.06) for j in range(10)]
shot('s17', dai=9.0, **MC, hu=NGU, nv={}, may=[dict(t=0, vi=[0, 2.0, 2.8], nhin=[0, 1.9, -2], fov=54)], hk=MH, chu=[dict(text='Kim · Mộc · Thuỷ · Hoả · Thổ', kieu='goc', tu=0.6, den=8.6)],
     thoai=[dan(0.3, 'Theo phỏng đoán của Tư Đồ Nam: hạt châu phải hút kim, mộc, thuỷ, hoả, thổ — năm loại linh khí — tới viên mãn, mới thật sự mở được, để nhận chủ. Linh khí thuỷ đã viên mãn từ lâu — nên hình mây trên châu mất, đổi thành lá cây: nghĩa là cần linh khí thuộc tính mộc. Nhưng vật liệu mộc cực khó tìm — ở giao dịch hội Đằng gia thành cậu từng thấy vài món, giá trên trời; cậu cũng không biết có được thì làm sao cho châu hút; thậm chí không chắc chúng có giúp châu tiến hoá được không — nên ý ấy đành gác lại.')])
shot('s18', dai=4.6, **HB(), hu=LA(2, -3), nv=dict(vl=VL_CHAU(khong_chop=True, bieucam=[[0, dict(surprised=0.3)], [2.6, dict(angry=0.3)]])), may=[CAM_NHIN()],
     thoai=[nghi(0.3, 'Giờ châu lại tự thêm một lá… chuyện này đáng ngẫm. Không vội đi nữa. Ít nhất — phải đợi châu tiến hoá xong, hoặc hiểu được bí ẩn trong đó, rồi hãy đi.')])
# ĐOẠN D — THỬ LỐI
shot('s19', dai=4.0, **HB(mo=1.0), hu=[dict(loai='phun-khi', tu_vi=[0.4, 1.25, 0.1], den_vi=[2.9, 0.9, 0], tu=0.6, den=1.2, mau=[0.4, 0.7, 1.0], day=0.03), dict(loai='suong', vi=[2.8, 0.9, 0], tu=1.0)],
     nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90), dict(hd='toa-thien', vi=[0, 0], huong=90, t0=0.4, p=dict(handR=[-0.1, 1.3, 0.5], fingR='chi')), bieucam=[[0.4, dict(angry=0.5)]])), cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[-1.6, 1.5, 1.6], nhin=[2.2, 1.0, 0], fov=54)], hk=dict(va=[[1.0, 0.1]]))
shot('s20', dai=3.6, **HD(), nv=dict(vl=VLd(di([-2, 0], [10, 0], 0, 3.6))), may=[dict(t=0, vi=[-3, 1.6, 1.5], nhin=dict(nv='vl', bo='nguc'), fov=50, den=dict(vi=[7, 1.6, 1.5]))])
CG = [2, -1]; CGC = 3.2
H5 = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='nam-cot'), **bc))
MN_NGOI = dict(ma=MN, hd=[dict(hd='toa-thien', vi=[-1.2, 0.2], huong=-90)], bieucam_co=dict(angry=0.2), nhin=[[0, 'nv:vl']])
shot('s21', dai=5.0, **H5(), nv=dict(mn=MN_NGOI, vl=VLd(di([-6, 0.4], [-3.4, 0.4], 0, 1.0), dung([-3.4, 0.4], 90, t0=1.0), bieucam=[[1.0, dict(surprised=0.4)]])), may=[cam('mn', goc=-35, xa=1.2, fov=32)],
     thoai=[noi('mn', 'mn', 0.8, 'Sư tổ xin trở về. Thuỷ tổ trước khi đi dặn kỹ: bất kỳ ai cũng không được tự ý rời hang của mình. Sư tổ đừng làm khó tôi.')])
shot('s22', dai=5.0, **H5(), nv=dict(mn=MN_NGOI, vl=VLd(dung([-3.4, 0.4], 90), tt([-3.4, 0.4], 90, t0=0.4, head=[0.2, 0, 0]), dung([-3.4, 0.4], 90, t0=0.8), di([-3.4, 0.4], [-5.6, 0.4], 1.4, 2.6), dung([-5.6, 0.4], -90, t0=2.6), khong_chop=True, bieucam_co=dict(angry=0.4))), may=[cam(goc=-30, xa=0.8, fov=28)],
     thoai=[nghi(0.3, 'Chuyện có biến! Canh gác nghiêm — là trong dự liệu. Nhưng nghiêm đến mấy, cũng đâu cần đặt một cao thủ Trúc Cơ trung kỳ ngay ngoài hang ta? Lúc tới — ta nhớ rõ chỗ ấy chỉ có một đệ tử tầng mười ba.')])
QX = [['quan-tai-nho', 'spine', dict(pos=[0, 0.1, -0.55])]]
CANH = lambda v=[3, 0], h=-90, **k: dict(dict(ma=DT, hd=[dict(hd='toa-thien', vi=v, huong=h)], cam=QX, nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.3)), **k)
shot('s23', dai=4.6, **HD(), hu=[dict(loai='hao-quang', nv='a', tu=0, mau='luc')], nv=dict(a=CANH(), vl=VLd(di([-3, 0.3], [1.2, 0.3], 0, 2.0), dung([1.2, 0.3], 90, t0=2.0), bieucam=[[2.0, dict(surprised=0.4)]])), may=[dict(t=0, vi=[-0.4, 1.4, 1.8], nhin=[3, 0.8, 0], fov=48)])
S[-1]['nv']['a']['mau'] = [0.35, 0.35, 0.4]
shot('s24', dai=3.6, **HD(), nv=dict(a=CANH(), vl=VLd(dung([1.2, 0.3], 90), di([1.2, 0.3], [-3, 0.3], 1.2, 3.6), khong_chop=True, bieucam_co=dict(angry=0.3, surprised=0.3))), may=[cam(goc=-30, xa=0.8, fov=28)], thoai=[nghi(0.3, 'Lại là Trúc Cơ trung kỳ……')])
LOI = [dict(t=0, vi=[-1, 1.5, 1.4], nhin=[3.0, 0.9, 0], fov=48)]
shot('s25', dai=6.0, **HD(), nv=dict(a=CANH([3, 0], -90), b=CANH([3, 0.9], -90, bieucam_co=dict(angry=0.5)), vl=VLd(dung([0, 0.3], 90))), may=LOI, hk=dict(va=[[1.5, 0.08], [3.0, 0.08], [4.5, 0.08]]), chu=[dict(text='11 lối', kieu='goc', tu=0.4, den=5.6)],
     thoai=[dan(0.3, 'Cứ thế — Vương Lâm đi mười một lối: năm lối bị đối phương phong kín, không cho vào; sáu lối còn lại — đều có Trúc Cơ canh giữ; thậm chí một hang — ngồi cả một cao thủ Trúc Cơ hậu kỳ.')])
S[-1]['nv']['b']['ma'] = 'ma-truong-lao'
shot('s26', dai=6.0, **HB(mo=-3, dong=4.0), nv=dict(vl=VLd(di([2.8, 0], [0, 0], 0, 1.6), dict(hd='toa-thien', vi=[0, 0], huong=90, t0=1.8), bieucam_co=dict(angry=0.3, sad=0.3))), may=[cam(bo='nguc', goc=-30, xa=1.3, fov=32)],
     thoai=[nghi(0.6, 'Mọi thứ tuyệt đối không phải trùng hợp. Kết hợp với phỏng đoán về Dạ Tự Tại — không khó nghĩ ra: đây là lão cố ý sắp đặt — để ta có cánh cũng khó bay.')])
MANG = [dict(loai='loe-diem', vi=[0, -0.2 + i * 0.12, -2], tu=0.3 + i * 0.04, mau='do', co=0.05) for i in range(32)] + [dict(loai='loe-diem', vi=[0, -0.35, -2], tu=0.2, mau='lam2', co=0.08)]
shot('s27', dai=8.0, **HB(), nv=dict(vl=TOA(bieucam_co=dict(angry=0.4, blink=0.2))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Sáu người ấy — trừ tên Trúc Cơ hậu kỳ — năm người kia, dù có thi khôi, ta tự tin thắng được. Nhưng đó mới là tầng hang thứ nhất. Đường Mộc Nhũng dẫn ta tới — qua hơn ba mươi hang. Một khi động thủ — e chưa đi tới hang cuối đã bị Trúc Cơ hậu kỳ hoặc Kết Đan của Thi Âm Tông chặn lại.')])
shot('s27b', dai=1.8, **MC, hu=MANG, nv={}, may=[dict(t=0, vi=[0, 1.6, 3], nhin=[0, 1.6, -2], fov=50)], hk=MH)
shot('s28', dai=5.0, **HB(), nv=dict(vl=TOA(dict(handR=[0.02, 1.2, 0.15], fingR='palm'), bieucam=[[0, dict(happy=0.2, sad=0.5)], [3.0, dict(sad=0.4, blink=0.5)]])), may=[cam(bo='nguc', goc=-20, xa=0.9, fov=30)],
     thoai=[nghi(0.3, 'Có thuấn di của Tư Đồ — rời khỏi đây dễ hơn nhiều.'), dan(None, 'Vương Lâm cũng biết — muốn rời khỏi đây, không thể một sớm một chiều. Chuyến đi vừa rồi — chẳng qua là thử dò mà thôi.')])
# ĐOẠN E — DÒ ĐẤT
shot('s29', dai=5.0, **KHI(0.8), hu=[dict(loai='hao-quang', nv='vl', tu=0.4, mau='lam'), dict(loai='phun-khi', tu_vi=[0.1, 1.5, 0], den_vi=[-2.8, 1.2, 0.4], tu=2.0, den=4.6, mau=[1, 1, 1], day=0.005)], nv=dict(vl=TOA(dict(handR=[-0.1, 1.2, 0.35], handL=[0.1, 1.2, 0.35], fingR='chi', fingL='chi'), bieucam_co=dict(blink=1))), cham=[[0.6, 3.6, 0.5]],
     may=[dict(t=0, vi=[1.6, 1.5, 1.8], nhin=[-1.4, 1.1, 0], fov=56)])
shot('s30', dai=5.0, **HB(), hu=[dict(loai='phun-khi', tu_vi=[-2.4, 1.2, 0.4], den_vi=[-2.95, 1.2, 0.45], tu=0.4, den=5, mau=[1, 1, 1], day=0.004), dict(loai='loe-diem', vi=[-2.9, 1.2, 0.45], tu=0.4, mau='trang', co=0.03)], nv={}, may=[dict(t=0, vi=[-2.0, 1.3, 0.75], nhin=[-2.95, 1.2, 0.45], fov=40)], hk=TT_HK,
     thoai=[dan(0.3, 'Vốn với thần thức hiện giờ, nghìn trượng quanh không thành vấn đề — nhưng vách đá cản quá mạnh, bị nhốt hẳn trong hang.')])
SOI_DAU = lambda tu, x0, x1, t1: dict(loai='qua-cau', duong=[[tu, x0, 0.6, 0], [t1, x1, 0.6, 0]], r=0.05, mau=[1, 1, 1])
shot('s31', dai=5.0, **HD(ra=300), hu=[SOI(0), SOI_DAU(0, 0, 30, 5)] + KHI_ONG(8), nv={}, may=[dict(t=0, vi=[-1.2, 0.8, 0.5], nhin=[3, 0.6, 0], fov=56, den=dict(vi=[24, 0.8, 0.4], nhin=[32, 0.6, 0]))], hk=TT_HK)
shot('s32', dai=5.0, **HD(ra=300), hu=[SOI(-3, x1=12), SOI_DAU(-3, 12, 12, 9)] + [dict(loai='khoi', vi=[14 + i * 1.5, 0.6, 0], cao=1.6, n=14, co=0.7, a=0.5, mau=[0.9, 0.92, 0.95]) for i in range(6)], nv={}, may=[dict(t=0, vi=[8, 1.0, 0.6], nhin=[13, 0.6, 0], fov=54)], hk=dict(TT_HK, rung=[[0, 5]]),
     chu=[dict(text='100 trượng', kieu='goc', tu=0.4, den=4.6)], thoai=[dan(0.5, 'Nếu không tu Hoàng Tuyền Thăng Khiếu Quyết — có sức kháng hàn khí rất mạnh — e chỉ một đợt thôi, thần thức đã tan rã.')])
CUA = lambda x, tu=0: [dict(loai='khoi', vi=[x, 0.6, 0], cao=2, n=26, co=0.9, a=0.8, mau=[0.95, 0.96, 0.98], tu=tu), dict(loai='man-sang', vi=[x, 0, 0], r=1.9, tu=tu, mau=0xe8ecf0)]
shot('s33', dai=5.0, **HD(ra=300), hu=[SOI(-3, x1=20), SOI_DAU(0, 14, 19.4, 5)] + CUA(20.2, 1.4), nv={}, cham=[[0, 5, 0.6]], may=[dict(t=0, vi=[14, 0.9, 0.5], nhin=[20, 0.6, 0], fov=54)], hk=TT_HK, chu=[dict(text='300 trượng', kieu='goc', tu=0.4, den=4.6)])
shot('s34', dai=3.6, **HB(khi=-3), hu=[dict(loai='hao-quang', nv='vl', tu=0, mau='lam')], nv=dict(vl=TOA(khong_chop=True, bieucam=[[0, dict(angry=0.8, blink=1)], [1.6, dict(blink=0, surprised=0.9)]])), cham=[[0.4, 2.4, 0.5]], may=[CAM_NHIN()], hk=dict(va=[[1.0, 0.15]]))
# hang quan tài (thần thức): hang sau tối, quan tài lớn nằm giữa
QT_HANG = lambda: [dict(loai='vat', ten='quan-tai-nho', vi=[0, 0.3, -1], rot=[-1.5708, 0, 0], co=1.8)] + [dict(loai='khoi', vi=[0, 0.8, -1], cao=1.8, n=14, co=0.5, a=0.45, mau=[0.9, 0.92, 0.95])] + [dict(loai='phun-khi', tu_vi=[0, 1.0, -1], den_vi=[math.cos(i) * 6.5, 1.5 + (i % 3) * 0.6, math.sin(i) * 6.5 - 0.5], tu=0.2 * i, mau=[0.9, 0.92, 0.95], day=0.02) for i in range(6)]
shot('s35', dai=5.0, **HS(), hu=QT_HANG(), nv={}, may=[dict(t=0, vi=[-4.5, 2.2, 3.4], nhin=[0, 0.6, -1], fov=52, den=dict(vi=[-5.4, 2.6, 4.2]))], hk=TT_HK)
shot('s36', dai=5.0, **HS(), hu=QT_HANG() + [dict(loai='loe-diem', vi=[0, 0.5, -1], tu=1.0, mau='trang', co=0.2)], nv={}, may=[dict(t=0, vi=[0.6, 2.4, 0.4], nhin=[0, 0.4, -1], fov=42, den=dict(fov=36))], hk=TT_HK)
HO_UONG = lambda t0: [dict(hd='toa-thien', vi=[0, 0], huong=90), dict(hd='toa-thien', vi=[0, 0], huong=90, t0=t0, p=dict(handR=[-0.02, 1.52, 0.2], fingR='cam', head=[-0.3, 0, 0]))]
shot('s37', dai=4.6, **HB(khi=-3), nv=dict(vl=VLd(*HO_UONG(1.6), cam=CHAU_CO + [['ho-lo', 'rightHand', dict(pos=[0, 0.03, 0.04], tu=1.2)]], bieucam=[[0.6, dict(angry=0.7)]])), cham=[[0.6, 3.6, 0.5]], may=[cam(goc=-40, xa=0.9, fov=30)])
shot('s38', dai=4.0, **HB(khi=-3), hu=[dict(loai='suong-gia', nv='vl', tu=0.4)], nv=dict(vl=TOA(mau=[0.75, 0.85, 1.0], bieucam_co=dict(sad=0.6, angry=0.6, blink=0.6))), may=[CAM_NHIN()], hk=dict(rung=[[0.2, 1.0]]))
shot('s39', dai=5.0, **HS(), hu=QT_HANG() + [dict(loai='qua-cau', duong=[[0, 0, 1.6, -1], [5, 0, -2, -1]], r=0.05, mau=[1, 1, 1]), dict(loai='vet-sang', a=[0, 3, -1], b=[0, -2, -1], tu=0, mau='trang')], nv={}, cham=[[0, 5, 0.6]], may=[dict(t=0, vi=[0.5, 2.6, -0.4], nhin=[0, 0.2, -1], fov=38)], hk=dict(TT_HK, rung=[[0, 5]]))
shot('s40', dai=4.6, **HD(ra=300), hu=[SOI(-3, x1=20), SOI_DAU(0, 16, 20.4, 1.4)] + [dict(c, den=1.8) for c in CUA(20.6, -3)] + [dict(loai='va-cham', vi=[20.6, 0.6, 0], tu=1.8, co=1.2, mau='trang')], nv={}, cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[16, 0.9, 0.5], nhin=[20.5, 0.6, 0], fov=52)], hk=dict(TT_HK, va=[[1.8, 0.2]]), chu=[dict(text='400 trượng', kieu='goc', tu=0.3, den=4.2)])
# hang xác khổng lồ
XAC = lambda **k: dict(dict(ma='dan-lang-2', hd=[dict(hd='nam', vi=[-6, -2], huong=90, cao=0.2)], co=14, mau=[0.5, 0.5, 0.52], bieucam_co=dict(blink=1)), **k)
CAY = [dict(loai='gan-xanh', nv='x', tu=0, mau=[0.5, 0.3, 0.9])] + [dict(loai='hat-linh', tam=[-6 + i * 3.5, 1.6, -2 + (i % 2)], r=2.2, cao=1.0, n=60, mau='tim2') for i in range(4)] + [dict(loai='khoi', vi=[-2 + i * 3, 2.2, -2], cao=2, n=10, co=0.8, a=0.3, mau=[0.85, 0.9, 0.95]) for i in range(3)]
TIEU_VL = [dict(loai='loe-diem', vi=[6, 1.2, 4], tu=0, mau='lam2', co=0.08)]
shot('s41', dai=6.0, **HS(), hu=CAY + TIEU_VL, nv=dict(x=XAC()), cham=[[0.6, 5.0, 0.5]], may=[dict(t=0, vi=[6, 5.5, 11], nhin=[1, 1.2, -2], fov=60, den=dict(vi=[9, 7, 15], fov=64))], hk=dict(TT_HK, loc='brightness(1.3) saturate(0.7) hue-rotate(20deg) contrast(1.1)'))
shot('s42', dai=6.0, **HS(), hu=CAY, nv=dict(x=XAC()), cham=[[0, 6, 0.6]], may=[dict(t=0, vi=[1.5, 4.0, 2.5], nhin=[0.5, 1.4, -2], fov=44, den=dict(fov=38))], hk=dict(TT_HK, loc='brightness(1.3) saturate(0.7) hue-rotate(20deg) contrast(1.1)'))
shot('s43', dai=6.0, **HB(khi=-3), nv=dict(vl=TOA(khong_chop=True, bieucam_co=dict(surprised=0.5, angry=0.3))), may=[CAM_NHIN()],
     thoai=[nghi(0.3, 'Cái xác khổng lồ này — rõ ràng bị cố ý ném vào đây — để làm chất dinh dưỡng cho thứ cây tím xanh kia. Thi Âm Tông có được hàn khí phẩm địa âm — đáp án là thứ cây này. Cả việc châu tiến hoá — ắt cũng liên quan mật thiết tới nó.')])
# ĐOẠN F — TIẾNG LẨM BẨM
shot('s44', dai=4.0, **HS(), hu=CAY, nv=dict(x=XAC()), may=[dict(t=0, vi=[12, 2.5, 10], nhin=[0, 3.5, -2], fov=56)], hk=dict(TT_HK, loc='brightness(0.8) saturate(0.6) hue-rotate(20deg) contrast(1.2)'))
shot('s45', dai=4.0, **HS(), hu=CAY + [dict(loai='khoi', vi=[0, 2, -8], cao=3, n=18, co=1.0, a=0.5, mau=[0.3, 0.3, 0.35], tu=0.8)], nv=dict(x=XAC()), may=[dict(t=0, vi=[8, 2.4, 8], nhin=[-2, 3, -6], fov=60)], hk=dict(TT_HK, loc='brightness(0.75) saturate(0.6) contrast(1.2)'),
     am=dict(sfx=[['huyen-ao', 0.6, 0.6, 3.2]]), thoai=[noi('tm', None, 0.8, '…ô… na… ma… ka… u… ra…', vong=True, to=0.6)])
shot('s46', dai=4.6, **HD(ra=300), hu=[SOI(-3, x1=20), SOI_DAU(0, 20, 18, 4.6)] + [dict(loai='khoi', vi=[16 + i * 0.8, 0.6, 0], cao=2, n=20, co=0.9, a=0.75, mau=[0.9, 0.92, 0.95], tu=0.5) for i in range(5)], nv={}, cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[14, 0.9, 0.5], nhin=[18, 0.6, 0], fov=54)], hk=dict(TT_HK, va=[[0.6, 0.15]]))
shot('s46a', dai=3.0, **HD(ra=300), hu=[SOI(-3, x1=18), dict(loai='qua-cau', vi=[18, 0.6, 0], r=0.05, mau=[1, 1, 1])] + [dict(loai='khoi', vi=[16 + i * 0.8, 0.6, 0], cao=2, n=20, co=0.9, a=0.75, mau=[0.9, 0.92, 0.95]) for i in range(5)] + [dict(loai='trieu-han', tam=[18, 0.6, 0], r=1.6, toc=2.4, n=200, cao=1.2, co=0.08, mau=[0.9, 0.92, 0.95])], nv={},
     may=[dict(t=0, vi=[16.4, 0.8, 0.5], nhin=[18, 0.6, 0], fov=50)], hk=dict(TT_HK, rung=[[0.4, 2.6]]), am=dict(sfx=[['huyen-ao', 0.3, 0.5, 2.6]]), thoai=[noi('tlb', None, 0.5, 'Cứu ta……', vong=True, to=0.8)])
shot('s47', dai=4.0, **HB(khi=-3), nv=dict(vl=VLd(*HO_UONG(0.8), cam=CHAU_CO + [['ho-lo', 'rightHand', dict(pos=[0, 0.03, 0.04])]], khong_chop=True, bieucam=[[0.4, dict(angry=1)]])), cham=[[0.4, 3.0, 0.5]], may=[cam(goc=-35, xa=0.8, fov=28)])
MAU_BANG = [dict(loai='vat-bay', ten='ngoc-gian', duong=[[1.0 + i * 0.1, 0.18, 1.5, 0.02 * i], [1.6 + i * 0.1, 0.55 + 0.05 * i, 0.02, 0.1 * (i - 2)]], co=0.35, mau=[0.6, 0.85, 1.0]) for i in range(5)] + [dict(loai='suong', vi=[0.2, 1.5, 0], tu=1.0)]
shot('s48', dai=4.6, **HB(khi=-3), hu=MAU_BANG, nv=dict(vl=TOA(dict(spine=[0.35, 0, 0]), mau=[0.82, 0.86, 0.95], khong_chop=True, bieucam=[[0.6, dict(sad=0.9, aa=0.6)]])), cham=[[0.4, 3.0, 0.5]], may=[cam(goc=-50, xa=1.0, fov=30)], hk=dict(va=[[1.0, 0.15]]), am=dict(sfx=[['tach', 1.6, 0.4], ['tach', 1.8, 0.3]]))
shot('s49', dai=4.0, **HD(ra=300), hu=[SOI(-3, x1=20), SOI_DAU(0, 20, -2, 1.6)], nv={}, may=[dict(t=0, vi=[20, 0.9, 0.5], nhin=[0, 0.6, 0], fov=54, den=dict(vi=[2, 0.9, 0.5]))], hk=dict(TT_HK, va=[[0.2, 0.1]]))
shot('s50', dai=4.0, **HB(khi=-3), hu=[dict(m, duong=[[m['duong'][0][0] - 0.4, *m['duong'][0][1:]], [m['duong'][1][0] - 0.4, *m['duong'][1][1:]]]) for m in MAU_BANG[:3]], nv=dict(vl=TOA(dict(spine=[0.3, 0, 0]), mau=[0.8, 0.84, 0.92], khong_chop=True, bieucam_co=dict(surprised=0.6, sad=0.6))), may=[CAM_NHIN()])
shot('s51', dai=5.0, **HB(khi=-3), nv=dict(vl=TOA(bieucam=[[0, dict(blink=1)], [3.4, dict(blink=0, sad=0.4)]], nhin=[[3.6, [-2.9, 1.2, 0.4]]])), may=[dict(t=0, vi=[1.7, 1.4, 1.6], nhin=[-0.8, 1.0, 0], fov=54)])
# ĐOẠN G — BỐN NGÀY
shot('s52', dai=5.0, **KHI(-3), hu=[GIOT()], nv=dict(vl=VL_CHAU()), may=[dict(t=0, vi=[1.8, 1.5, 1.6], nhin=[0, 1.0, 0], fov=54)], hk=dict(va=[[1.2, 0.06], [2.4, 0.06], [3.6, 0.06]]), chu=[dict(text=f'ngày {i + 1}', kieu='goc', tu=0.2 + i * 1.2, den=1.3 + i * 1.2) for i in range(4)],
     thoai=[dan(0.3, 'Thoắt cái, Vương Lâm đã ở Thi Âm Tông bốn ngày. Ngoài lần dò xuống đất ba hôm trước, cậu không làm gì thêm; ngày ngày chỉ thu dịch trên hạt châu.')])
shot('s53', dai=4.0, **HB(), hu=LA(3, -3), nv=dict(vl=VL_CHAU()), may=[dict(CAN_CHAU, den=dict(fov=24))], thoai=[dan(0.6, 'Hạt châu cũng từ hai lá — thành ba lá.')])
shot('s54', dai=7.0, **HB(), nv=dict(vl=VL_CHAU(bieucam_co=dict(sad=0.2))), may=[CAM_NHIN()],
     thoai=[nghi(0.3, 'Số lá — chắc cũng như mây trước kia — mười cái. Theo kinh nghiệm lúc thêm mây: càng về sau, thêm lá càng chậm. Nếu chỉ nhờ hàn khí nơi này thấm — e phải mấy năm mới đủ linh khí mộc viên mãn.')])
shot('s55', dai=6.0, **HB(), nv=dict(vl=TOA(bieucam=[[0, dict(sad=0.3)], [2.0, dict(angry=0.3, happy=0.2)]])), may=[cam(goc=25, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Nhưng Thi Âm Tông không phải chỗ ở lâu… Hay là — dò lần nữa, tìm đường cho thân thể vào được, tự xuống bắt mấy cây tím xanh — ắt khiến hạt châu tiến hoá điên cuồng……')])
shot('s56', dai=6.0, **HB(), nv=dict(vl=TOA(bieucam=[[0, dict(sad=0.4, angry=0.3)], [4.0, dict(blink=0.5)]])), may=[CAM_NHIN()],
     thoai=[nghi(0.3, 'Nhưng — quá nguy hiểm. Với tu vi hiện tại, cẩn thận đến mấy, cơ hội lấy được cây cũng không lớn — lại rất có thể mất mạng vì nó.')])
# ĐOẠN H — VỎ KIẾM (lơ lửng trước người, ở (0.75, 1.2, 0))
VKV = [0.75, 1.2, 0]
VK = lambda **k: dict({'loai': 'vat', 'ten': 'vo-kiem', 'vi': VKV, 'rot': [0, 0, 1.5708], 'co': 1.1}, **k)
CAN_VK = dict(t=0, vi=[VKV[0] + 0.9, VKV[1] + 0.3, VKV[2] + 1.1], nhin=VKV, fov=36)
shot('s57', dai=4.0, **HB(), hu=[dict(loai='vat-bay', ten='vo-kiem', duong=[[0.4, 0.2, 1.0, 0.1], [1.2, *VKV]], co=1.1, den=1.2, cung=0.15), VK(tu=1.2)], nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90), dict(hd='toa-thien', vi=[0, 0], huong=90, t0=0.2, p=dict(handR=[0.05, 1.0, 0.15], fingR='palm')))),
     may=[dict(t=0, vi=[1.5, 1.5, 1.4], nhin=[0.4, 1.1, 0], fov=50)])
shot('s58', dai=7.0, **HB(), hu=[VK()], nv=dict(vl=TOA()), may=[dict(CAN_VK, den=dict(fov=30))],
     thoai=[dan(0.3, 'Từ khi có được vỏ kiếm, Vương Lâm chỉ tế luyện nó một lần — trong lần bế quan sau khi đoạt cơ Đằng Lệ. Tuy chưa thành, cậu đã nắm được chút cách dùng; hiệu quả chưa tốt nhất — tới giờ, tối đa chỉ cho kiếm chìm ba phần năm. Cậu nghiên cứu nó rất lâu — ngay Tư Đồ Nam cũng nói: vỏ kiếm này rất lạ, giá trị vượt xa thanh tiểu kiếm đã huyết luyện.')])
shot('s59', dai=8.0, **HB(), hu=[VK()], nv=dict(vl=TOA(bieucam_co=dict(blink=0.3))), may=[cam(goc=-20, xa=0.8, fov=28)],
     thoai=[nghi(0.3, 'Trương Hổ từng nói — kiếm và vỏ là sư phụ y tìm được trong một cổ động; ngoài sư phụ y ra — chưa tới Kết Đan thì không luyện hoá được. Lời ấy thật giả lẫn lộn: không phải không luyện được — mà dưới Kết Đan thì tốn quá lâu, hao linh lực quá lớn; nếu Kết Đan thành — nhờ đan hoả, có thể rút ngắn rất nhiều. Tiếc là huyết luyện chỉ dùng được cho một vật — không thì làm luôn cho vỏ kiếm, mọi chuyện đơn giản hơn nhiều.')])
shot('s60', dai=8.0, **HB(), hu=[VK()], nv=dict(vl=TOA(bieucam_co=dict(angry=0.3))), may=[cam(goc=25, xa=0.8, fov=28)],
     thoai=[nghi(0.3, 'Muốn tăng uy lực phi kiếm — vỏ kiếm nhất định phải tế luyện lại. Ta không có kim đan — nhưng có hàn đan tu được từ Hoàng Tuyền Thăng Khiếu Quyết. Linh lực âm hàn trong người giờ đều lấy hàn đan làm chủ. Tư Đồ từng dặn: hàn đan kém kim đan rất xa — không tới bất đắc dĩ, đừng để nó rời thân; lâu một chút là tan mất. Nhưng giờ tu vi đã tới đỉnh Trúc Cơ sơ kỳ — luyện hẳn dễ hơn lần trước.')])
SUONG_VK = [dict(loai='phun-khi', nv='vl', den_vi=VKV, tu=0.6, den=1.6, mau=[0.4, 0.7, 1.0], day=0.04), dict(loai='suong', vi=VKV, tu=1.4), dict(loai='hat-linh', tam=VKV, r=0.35, cao=0.12, n=30, mau='lam2', tu=1.4)]
shot('s61', dai=5.0, **HB(), hu=[VK()] + SUONG_VK, nv=dict(vl=TOA(bieucam=[[0.5, dict(aa=0.6)]])), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[1.5, 1.6, 1.2], nhin=[0.5, 1.2, 0], fov=48)])
XOAY_VK = [dict(loai='vat-bay', ten='vo-kiem', duong=[[0, *VKV], [5, *VKV]], co=1.1, cung=0), dict(loai='kim-giao', tam=VKV, r=0.5, toc=0.5, mau=[0.45, 0.75, 1.0]), dict(loai='hat-linh', tam=VKV, r=0.5, cao=0.15, n=40, mau='lam2')]
shot('s62', dai=5.0, **HB(), hu=XOAY_VK, nv=dict(vl=TOA(dict(handR=[-0.1, 1.25, 0.45], fingR='chi'))), may=[dict(CAN_VK, vi=[VKV[0] + 0.8, VKV[1] + 0.35, VKV[2] + 1.0], fov=40)])
TIA = lambda t0, n, gap: [dict(loai='vet-sang', a=[0.25, 1.2, 0.05 * ((i % 3) - 1)], b=VKV, tu=t0 + i * gap, den=t0 + i * gap + 0.15, mau='lam2') for i in range(n)]
shot('s63', dai=5.0, **HB(), hu=XOAY_VK + TIA(0.3, 18, 0.25), nv=dict(vl=TOA(dict(handR=[-0.1, 1.2, 0.5], handL=[0.1, 1.2, 0.5], fingR='chi', fingL='chi'), bieucam_co=dict(angry=0.5))), cham=[[0, 5, 0.6]], may=[cam(bo='tayP', goc=-40, xa=0.9, fov=32)], hk=dict(rung=[[1.0, 4]]))
shot('s64', dai=4.0, **HB(), hu=XOAY_VK + [dict(loai='hat-linh', tam=[0.15, 1.6, 0], r=0.1, cao=0.3, n=12, mau='trang')], nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=dict(handR=[-0.1, 1.2, 0.5], fingR='chi')), *HO_UONG(2.4)[1:], cam=CHAU_CO + [['ho-lo', 'rightHand', dict(pos=[0, 0.03, 0.04], tu=2.2)]], bieucam_co=dict(angry=0.6, sad=0.4))), may=[cam(goc=-25, xa=0.6, fov=26)], am=dict(sfx=[['tach', 0.6, 0.2], ['tach', 1.2, 0.2]]))
NAM_CANH = [dict(loai='phap-tran', vi=VKV, co=0.32, mau='lam', tu=1.0, dung=[1, 0], xoay=0.3, sang=0.35)]
shot('s65', dai=5.0, **HB(), hu=XOAY_VK + NAM_CANH, nv=dict(vl=TOA()), cham=[[0.6, 4.0, 0.5]], may=[dict(CAN_VK, den=dict(fov=28))], chu=[dict(text='trận pháp năm cánh', kieu='goc', tu=2.0, den=4.6)])
VK_YEN = [VK(), dict(NAM_CANH[0], tu=-3)]
shot('s66', dai=7.0, **HB(), hu=VK_YEN, nv=dict(vl=TOA(bieucam=[[0, dict(relaxed=0.4)]])), may=[cam(goc=-30, xa=0.75, fov=28)], chu=[dict(text='5000 đạo → 1000 đạo', kieu='goc', tu=2.0, den=6.4)],
     thoai=[nghi(0.3, 'Tu vi mạnh hơn trước gần năm lần. Lần trước dùng cách Tư Đồ Nam dạy — dùng linh khí bức trận pháp trong vỏ ra — đánh hơn năm nghìn đạo, cuối cùng kiệt sức. Giờ mới đánh một nghìn đạo — trận pháp đã hiện. Tu vi tuy tăng nhiều — so với Kết Đan vẫn kém quá xa. Tư Đồ từng nói — Kết Đan chỉ cần vài đạo là bức được trận ra.')])
TT = lambda *pha, vi='hong', **k: dict({'loai': 'than-trong', 'nv': 'vl', 'vi': vi, 'pha': [list(p) for p in pha]}, **k)
shot('s67', dai=5.0, **HB(), hu=VK_YEN + [TT((0, 'tinh-the', dict(r=0.15))), TT((2.0, 'xuc-tu', dict(r=0.12)), vi='nguc', tu=2.0)], nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=dict(handR=[0.02, 0.9, 0.2], fingR='chi')), dict(hd='toa-thien', vi=[0, 0], huong=90, t0=1.6, p=dict(handR=[0.02, 1.25, 0.2], fingR='chi')), mau=[0.75, 0.85, 1.0], bieucam=[[0.6, dict(sad=0.9, angry=0.6)]])),
     cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=15, xa=1.2, cao=-0.1), nhin=dict(nv='vl', bo='nguc', lech=[0, -0.1, 0]), fov=34)], hk=dict(loc='brightness(0.75) saturate(0.7) contrast(1.15)'))
HD_V = [0.35, 1.5, 0]
shot('s68', dai=4.0, **HB(), hu=VK_YEN + [dict(loai='qua-cau', duong=[[0.6, 0.12, 1.5, 0], [1.6, *HD_V]], r=0.05, mau=[0.3, 0.75, 1.0], tu=0.6), dict(loai='loe-diem', vi=[0.13, 1.5, 0], tu=0.6, mau='lam2', co=0.15)], nv=dict(vl=TOA(mau=[0.88, 0.9, 0.95], bieucam=[[0.5, dict(aa=0.9)]])), cham=[[0.6, 3.0, 0.5]],
     may=[dict(t=0, vi=[0.9, 1.6, 0.6], nhin=[0.25, 1.5, 0], fov=36)])
shot('s69', dai=4.6, **HB(), hu=VK_YEN + [dict(loai='qua-cau', vi=HD_V, r=0.05, mau=[0.3, 0.75, 1.0], den=2.0, co=[[1.0, 0.6]]), dict(loai='hat-linh', tam=HD_V, r=0.06, cao=0.05, n=20, mau='lam', tu=1.8)], nv=dict(vl=TOA(dict(handR=[-0.05, 1.45, 0.3], fingR='chi'), mau=[0.82, 0.84, 0.88], bieucam_co=dict(sad=0.7, angry=0.5))),
     may=[cam(goc=-30, xa=0.75, fov=28)])
shot('s70', dai=5.0, **HB(), hu=VK_YEN + [dict(loai='phun-khi', tu_vi=HD_V, den_vi=VKV, tu=0.2, den=4.6, mau=[0.3, 0.7, 1.0], day=0.01), dict(loai='quang-do', vi=VKV, r=0.4, tu=1.6, mau=[0.3, 0.6, 1.0])], nv=dict(vl=TOA(dict(handR=[-0.05, 1.35, 0.45], fingR='chi'), mau=[0.82, 0.84, 0.88])), cham=[[0, 5, 0.6]],
     may=[dict(CAN_VK, den=dict(fov=28))], hk=dict(fade_ra=0.5), chu=[dict(text='Tập sau: Ngọc giản hồn phách', kieu='giua', tu=3.6, den=5.0)])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-50', tieu_de='Tiên Nghịch — Tập 50: Thạch châu', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
