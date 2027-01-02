# Sinh shot Tập 32 "Bốn năm" (Chương 71–72, đầu 73) theo kich-ban/tap-32.md. Chạy: python shot/tap-32/_viet.py
# Bối cảnh: 'trong-nha' đêm trăng (phòng VL ở tam hợp viện) · 'nha-vuong' tam_hop · 'vach-vuc' (hồi ức phong nhãn) · 'vach-reu' (MỚI B56/B57: vách đá mặt z≈−4.3, cửa hang đá chồng (0,·,−4); mua/ vo/ tron)
#   · 'hang' (trong hang tối, mạch nước) · 'tren-may'. Trục: ba người Huyền Đạo Tông tới từ PHẢI (+x), bị quạt bay về PHẢI; vách rêu ở TRÁI-sau của khung thung lũng (máy đặt lệch phải nhìn về trái).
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
def vl(at, text, **k): return noi('vl', 'vl', at, text, **k)
def vl4(at, text, nv='vl', **k): return noi('vl4', nv, at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
def lh(at, text, **k): return noi('lh', 'lh', at, text, **k)
def tp(at, text, **k): return noi('tp', 'tp', at, text, **k)
def tsd(at, text, **k): return noi('tsd', 'tsd', at, text, **k)
VL, VL4, CHA, ME, LH, TP, TSD = 'vuong-lam-20t-ao-do', 'vuong-lam-24t-toc-dai', 'cha-gia', 'me-gia', 'lich-hai', 'tu-phi', 'tieu-su-de-hd'
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VLC = CU_PHU + CHAU_CO
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
GIUONG = [-0.9, -1.2]
PHONG = dict(boicanh='trong-nha', gio='trang-dem', bc={'cuaSang': '#9ab0d8', 'den': False, 'tuongTruoc': True})
NV = lambda gio='sang', **bc: dict(boicanh='nha-vuong', gio=gio, bc=dict(tam_hop=True, **bc))
VR = lambda gio='chieu', **bc: dict(boicanh='vach-reu', gio=gio, bc=bc)
# thung lũng: máy đặt bên phải (+x), vách rêu trái-sau
THU = lambda n=10, t0=None: [dict(loai='thu', ten=['soi', 'mac-tinh', 'ho', 'soi', 'mac-tinh'][i % 5], vi=[-3.5 + (i % 5) * 1.7, 0, -0.6 + (i // 5) * 2.2], huong=180 + (i % 3 - 1) * 25, lich=[[0, 'rinh', {}]] if t0 is None else [[0, 'rinh', {}], [t0, 'rinh', {}]]) for i in range(n)]
MAY_TL = [dict(t=0, vi=[5.5, 4.2, 12.5], nhin=[-1, 1.2, -3], fov=52)]
LH_V = [6.5, 1.5]; TP_V = [7.6, 2.2]; BAY = 9
TRENKHONG = lambda: dict(lh=dict(ma=LH, hd=[dung(LH_V, -120, 'sau', cao=BAY)], bieucam_co=dict(relaxed=0.3)), tp=dict(ma=TP, hd=[dung(TP_V, -120, cao=BAY)], bieucam_co=dict(happy=0.5)), tsd=dict(ma=TSD, hd=[tt([TP_V[0] + 0.35, TP_V[1] + 0.2], -120, cao=BAY, handL=[0.12, 0.95, 0.15], handR=[-0.12, 0.95, 0.15], fingL='cam', fingR='cam')], bieucam_co=dict(sad=0.8, blink=0.6)))

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **NV('trua'), nv=dict(vl=dict(ma=VL, hd=[ngoi([0.85, 0.42, 0.6], -90)], cam=VLC, bieucam_co=dict(happy=0.7)), me=dict(ma=ME, hd=[ngoi([0, 0.42, -0.3], 0)]), cha=dict(ma=CHA, hd=[ngoi([-0.85, 0.42, 0.6], 90)])),
     hu=[dict(loai='ghe', vi=[x, 0, z], cao=0.42) for x, z in [[-0.85, 0.6], [0, -0.3], [0.85, 0.6]]], may=[dict(t=0, vi=[0.0, 1.6, 3.0], nhin=[0.0, 0.9, 0.4], fov=48)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Năm năm sau, Vương Lâm về nhà. Cha mẹ già đi — và mẹ đã bắt đầu lo chuyện vợ con.')])
shot('s02', dai=2.6, **NV('dem'), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 32: Bốn năm', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — ĐÊM Ở NHÀ
shot('s03', dai=3.6, **PHONG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.9, -0.35], huong=0, cao=0.48), dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90, t0=1.8)], cam=VLC)), may=[dict(t=0, vi=[0.8, 1.5, 0.4], nhin=[-0.9, 0.7, -1.0], fov=44)],
     thoai=[dan(0.3, 'Với tu vi bây giờ, Vương Lâm đã không còn buồn ngủ.')])
shot('s04', dai=3.6, **PHONG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90, p=dict(head=[-0.1, 0.4, 0])), dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90, t0=1.2, p=dict(handR=[-0.05, 1.3, 0.15], fingR='cam', head=[-0.35, 0, 0]))],
     cam=VLC + [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.03], tu=1.0)]], nhin=[[0, [2.4, 1.6, -0.9]]])), may=[cam(goc=40, xa=0.9, fov=30)])
shot('s05', dai=4.0, **PHONG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90)], cam=VLC, bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-25, xa=1.1, fov=30)],
     thoai=[vl(0.3, 'Muốn đột phá Ngưng Khí tới Trúc Cơ — linh khí cần quá lớn. Phải bắt tay chuẩn bị sương rồi.', to=0.85)])
shot('s06', dai=3.6, **PHONG, hu=[dict(loai='loe-diem', vi=[-0.8, 1.2, -1.2], tu=0.3, mau='lam2', co=0.1)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90)], cam=VLC)), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)],
     thoai=[tdn(0.3, 'Đúng vậy, tiểu tử. Vậy bao giờ ngươi đi tìm vật liệu thuộc tính mộc cho hạt châu?')])
shot('s07', dai=4.6, **PHONG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90)], cam=VLC, bieucam_co=dict(relaxed=0.2))), may=[cam(goc=-20, xa=0.7, fov=28)],
     thoai=[vl(0.6, 'Trước hết tìm một chỗ gần đây bế quan, gắng tu tới Trúc Cơ. Tới lúc đó — tìm cũng chưa muộn.')])
# ĐOẠN C — TỪ BIỆT
shot('s08a', dai=1.4, **NV(), nv=dict(cha=dict(ma=CHA, hd=[tt([4.2, 0.2], 200, handR=[-0.1, 1.0, 0.45], fingR='chi')]), vl=dict(ma=VL, hd=[dung([3.4, 0.4], 160)], cam=VLC)), may=[dict(t=0, vi=[5.2, 1.6, 3.0], nhin=[3.6, 1.0, -0.3], fov=44)], hk=dict(fade_vao=0.2),
     thoai=[dan(0.1, 'Mấy ngày sau đó, Vương Lâm ở bên cha mẹ.')])
shot('s08b', dai=1.3, boicanh='trong-nha', gio='trua', bc={'cuaSang': '#f0d8a8', 'den': False, 'tuongTruoc': True}, nv=dict(me=dict(ma=ME, hd=[dict(hd='quy', vi=[-0.6, 1.0], huong=90)], bieucam_co=dict(happy=0.7)), vl=dict(ma=VL, hd=[dict(hd='quy', vi=[0.1, 1.0], huong=-90)], cam=VLC)),
     may=[dict(t=0, vi=[-0.2, 1.2, -0.6], nhin=[-0.25, 0.6, 1.0], fov=46)])
shot('s08c', dai=1.5, **NV('chieu'), hu=[dict(loai='ghe', vi=[x, 0, z], cao=0.42) for x, z in [[-0.85, 0.6], [0, -0.3], [0.85, 0.6]]], nv=dict(vl=dict(ma=VL, hd=[ngoi([0.85, 0.42, 0.6], -90)], cam=VLC), me=dict(ma=ME, hd=[ngoi([0, 0.42, -0.3], 0)]), cha=dict(ma=CHA, hd=[ngoi([-0.85, 0.42, 0.6], 90)])),
     may=[dict(t=0, vi=[2.2, 1.5, 2.4], nhin=[0, 0.95, 0.3], fov=46)], thoai=[dan(0.1, 'Ở nhà được nửa tháng…')])
CONG = [9.4, 1.5]
shot('s09', dai=4.0, **NV('sang-suong'), nv=dict(vl=dict(ma=VL, hd=[tt(CONG, -90, spine=[0.45, 0, 0], tay='om-quyen'), dung(CONG, -90, t0=1.6)], cam=VLC), me=dict(ma=ME, hd=[tt([8.7, 1.6], 90, handR=[-0.05, 1.0, 0.45], fingR='cam')], bieucam_co=dict(sad=1)), cha=dict(ma=CHA, hd=[dung([8.1, 2.3], 100, 'sau')], bieucam_co=dict(sad=0.8))),
     may=[dict(t=0, vi=[9.3, 1.6, 4.6], nhin=[8.9, 1.4, 1.6], fov=42)])
shot('s10', dai=3.0, **NV('sang-suong'), nv=dict(me=dict(ma=ME, hd=[tt([8.7, 1.6], 90, handR=[-0.05, 1.0, 0.45], fingR='cam'), tt([8.7, 1.6], 90, t0=1.4, handR=[-0.05, 0.95, 0.35], fingR='relax')], khong_chop=True, bieucam_co=dict(sad=1, blink=0.3))), may=[cam('me', goc=-20, xa=0.7, fov=26)])
shot('s11', dai=3.6, **NV('sang-suong'), hu=[dict(loai='vet-sang', a=[10.5, 2, 1.5], b=[60, 40, 30], tu=1.2, mau='lam2')], nv=dict(vl=dict(ma=VL, hd=[di(CONG, [10.6, 1.5], 0, 0.9), dict(hd='dung-kiem', t0=1.0, duong=[[1.0, 10.6, 0, 1.5], [1.8, 14, 8, 4]], lech=60)], cam=VLC),
     me=dict(ma=ME, hd=[dung([8.7, 1.6], 90)], nhin=[[0, 'nv:vl'], [1.4, [20, 14, 6]]], bieucam_co=dict(sad=1)), cha=dict(ma=CHA, hd=[dung([8.1, 2.3], 100, 'sau')], nhin=[[1.4, [20, 14, 6]]], bieucam_co=dict(sad=0.8))),
     may=[dict(t=0, vi=[6.2, 1.2, 5.2], nhin=[9.4, 1.8, 1.6], fov=52, den=dict(nhin=[12, 6, 3]))])
shot('s12', dai=5.0, boicanh='tren-may', gio='sang', nv=dict(vl=dict(ma=VL, hd=[dict(hd='dung-kiem', duong=[[0, -2, 4, 0], [5, 2, 4, 0]], lech=90), tt([0, 0], 90, t0=1.0, cao=4, head=[0.2, -0.8, 0])], cam=VLC, bieucam_co=dict(sad=0.6))), may=[cam(goc=-40, xa=1.0, fov=30)],
     thoai=[dan(0.4, 'Lần đi này, lòng Vương Lâm bâng khuâng khó tả. Cậu không biết lần sau trở về — là mấy năm nữa… hay là cả một đời.')])
S[-1]['nv']['vl']['hd'] = [dict(hd='dung-kiem', duong=[[0, -2, 4, 0], [5, 2, 4, 0]], lech=90)]
S[-1]['nv']['vl']['nhin'] = [[0, [-8, 0, 3]]]
# ĐOẠN D — CHỌN HANG
shot('s13', dai=4.6, boicanh='vach-vuc', gio='chieu', nv={}, may=[dict(t=0, vi=[0, 1, 8], nhin=[0, 0.5, 0], fov=44)], hk=VA(), thoai=[nghi(0.3, 'Chỗ bế quan tốt nhất — là hang phong nhãn trên vách núi. Nhưng…')])
shot('s14', dai=5.0, boicanh='tren-may', gio='trua', nv=dict(vl=dict(ma=VL, hd=[dict(hd='dung-kiem', duong=[[0, 0, 4, 0], [5, 1, 4, 0]], lech=90)], cam=VLC, bieucam_co=dict(angry=0.2))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Ta tu luyện khác người — phải có nguồn nước; không có, phúc địa tốt mấy cũng vô dụng. Hơn nữa — chỗ đó quá gần Hằng Nhạc, quá nguy hiểm.')])
TRON = VR('trua', tron=True, mua='bit', vo=-9)
shot('s15', dai=4.0, **TRON, nv=dict(vl=dict(ma=VL, hd=[dict(hd='dung-kiem', duong=[[0, 14, 10, 8], [2.6, 3, 3, 2], [3.4, 1.2, 0, 0.6], [4.0, 1.2, 0, 0.6]], lech=-120)], cam=VLC)), may=[dict(t=0, vi=[12, 4, 14], nhin=[4, 4, 0], fov=56, den=dict(nhin=[0, 1.5, -1]))])
HANG = dict(boicanh='hang', gio='dem')
NUOC = [dict(loai='vat', ten='mat-nuoc', vi=[0.6, 0.02, -0.9], co=0.6), dict(loai='loe-diem', vi=[0.6, 0.1, -0.9], tu=0, mau='lam2', co=0.2)]
shot('s16', dai=4.0, **HANG, hu=NUOC, nv=dict(vl=dict(ma=VL, hd=[di([-1.8, 0.4], [-0.4, 0.2], 0, 1.8), tt([-0.4, 0.2], 120, t0=1.8, head=[0.5, 0, 0])], cam=VLC)), may=[dict(t=0, vi=[1.4, 1.2, 1.2], nhin=[0.0, 0.3, -0.5], fov=50)], am=dict(nen=[['suoi', 0.3]]),
     thoai=[dan(0.6, 'Có một mạch nước ngầm. Dấu phân khắp nơi — chắc dã thú thường tới đây.')])
shot('s17', dai=3.0, **HANG, hu=NUOC + [dict(loai='than-thuc', vi=[0, 1.2, -0.5], r=2.5, tu=0.4)], nv=dict(vl=dict(ma=VL, hd=[di([-0.4, 0.2], [1.2, -0.6], 0, 2.6)], cam=VLC)), may=[dict(t=0, vi=[-1.4, 1.5, 1.2], nhin=[0.6, 1.0, -0.8], fov=52)], am=dict(nen=[['suoi', 0.3]]))
shot('s18', dai=4.0, **VR('trua', tron=True, mua='bit'), hu=[dict(loai='vat-bay', ten='hon-da', duong=[[0.6 + i * 0.18, 6 - i, 1.5 + (i % 3), 4], [1.2 + i * 0.18, -1.1 + (i % 4) * 0.72, 0.35 + (i // 4) * 0.6, -4.1]], co=2.6) for i in range(8)],
     nv=dict(vl=dict(ma=VL, hd=[tt([0.3, -3.2], 20, handR=[-0.2, 1.5, 0.4], fingR='palm')], cam=VLC)), cham=[[0.6, 3.2, 0.5]], may=[dict(t=0, vi=[-0.8, 1.3, -2.2], nhin=[0.6, 1.4, 2.0], fov=58)], am=dict(sfx=[['go-duc', 1.0, 0.5], ['go-duc', 1.6, 0.5], ['go-duc', 2.2, 0.5]]))
shot('s19', dai=3.0, **HANG, hu=NUOC + [dict(loai='loe-diem', vi=[-0.15, 1.1, 0.35], tu=0.2, mau='lam2', co=0.06)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.2, 0.2], huong=60)], cam=VLC, bieucam_co=dict(blink=1))), may=[cam(goc=20, xa=1.1, fov=32)], hk=dict(loc='brightness(0.6)'),
     thoai=[dan(0.2, 'Nơi này bị bịt kín hoàn toàn. Vương Lâm bắt đầu lần bế quan thứ hai.')])
# ĐOẠN E — BỐN NĂM (cùng một khung, nhảy mùa)
MAY_HANG = [dict(t=0, vi=[3.2, 1.8, 3.2], nhin=[0, 1.2, -4], fov=48)]
for j, (mua, chu) in enumerate([('xuan', 'Năm thứ nhất…'), ('ha', 'Năm thứ hai…'), ('thu', 'Năm thứ ba…'), ('dong', 'Năm thứ tư.'), ('rau', None)]):
    shot(f's20{"abcde"[j]}', dai=1.2, **VR('sang' if mua != 'dong' else 'may-xam', tron=True, mua=mua), nv={}, may=MAY_HANG, chu=[dict(text=chu, kieu='goc', tu=0.1, den=1.2)] if chu else [],
         thoai=[dan(0.1, 'Thời gian trôi như nước. Một năm, hai năm, ba năm, bốn năm — bất giác, bốn năm đã qua.')] if j == 0 else [])
shot('s21', dai=3.6, **VR('chieu'), hu=THU(10), nv={}, may=MAY_TL, thoai=[dan(0.3, 'Bốn năm — chỗ này thành nơi dã thú trong núi tụ tập.')])
shot('s22', dai=4.0, **VR('chieu'), hu=THU(6) + [dict(loai='hat-linh', tam=[0, 0.8, -2], r=3, cao=1.0, n=60, mau='xam2')], nv={}, may=[dict(t=0, vi=[1.2, 0.8, 2.6], nhin=[-1, 0.5, -1], fov=46)])
# ĐOẠN F — BA NGƯỜI HUYỀN ĐẠO TÔNG
shot('s23', dai=3.6, **VR('chieu'), hu=THU(10) + [dict(loai='vet-sang', a=[40, 20, 10], b=[7, 9, 2], tu=0.2, mau='lam2'), dict(loai='vet-sang', a=[42, 22, 14], b=[8, 9, 2.6], tu=0.4, mau='lam2')],
     nv=dict((k, dict(v, hd=[dict(hd='dung-kiem', duong=[[0, 30, 16, 10], [2.2, v['hd'][0]['vi'][0], BAY, v['hd'][0]['vi'][1]]], lech=-120)])) for k, v in TRENKHONG().items() if k != 'tsd'), may=[dict(t=0, vi=[-2, 2.6, 10], nhin=[8, 8, 0], fov=58)], am=dict(sfx=[['vut', 0.4, 0.5]]))
S[-1]['nv']['tsd'] = TRENKHONG()['tsd']
S[-1]['nv']['tsd']['hd'] = [dict(hd='dung-kiem', duong=[[0, 30.35, 16, 10.2], [2.2, TP_V[0] + 0.35, BAY, TP_V[1] + 0.2]], lech=-120)]
shot('s24', dai=4.6, **VR('chieu'), hu=[dict(loai='loe-diem', vi=[LH_V[0], BAY + 0.05, LH_V[1]], tu=0.3, mau='lam', co=0.5)], nv=TRENKHONG(), may=[dict(t=0, vi=[LH_V[0] - 2.2, BAY + 0.4, LH_V[1] + 2.0], nhin=[LH_V[0], BAY + 1.5, LH_V[1]], fov=38)],
     chu=[dict(text='Lịch Hải — tam sư huynh Huyền Đạo Tông', kieu='goc', tu=0.4, den=4.2)])
TD3 = lambda *nv, **k: dict(tu_dong='doi-thoai', nv=list(nv), mo='hai-nguoi', **k)
shot('s25', dai=5.0, **VR('chieu'), nv=TRENKHONG(), may=[cam('tp', goc=-25, xa=1.0, fov=30)],
     thoai=[tp(0.3, 'Tam sư huynh — lần này huynh phải giúp muội chọn một con mặc tinh thú linh tính cao một chút nhé. Tháng sau là kỳ thi giành suất vào hậu sơn — có mặc tinh thú làm kiếm linh, muội nhất định thắng.')])
shot('s26', dai=5.0, **VR('chieu'), nv=TRENKHONG(), may=[cam('tp', goc=20, xa=0.6, fov=26)], chu=[dict(text='Từ Phi (Từ sư muội)', kieu='goc', tu=1.4, den=4.8)],
     thoai=[dan(0.3, 'Nếu Vương Lâm thấy cô gái này, hẳn sẽ thấy quen mắt — chính là cô gái họ Từ thầm yêu Vương Trác bốn năm trước. Thiếu nữ non nớt ngày ấy, nay đã yêu kiều hơn xưa.')])
shot('s26b', dai=1.2, boicanh='quang-truong', gio='chieu', nv=dict(tu=dict(ma='tu-su-muoi', hd=[dung([0, 0], 30)], nhin=[[0, [1.5, 1.5, 1.5]]], bieucam_co=dict(happy=0.4))), may=[cam('tu', goc=-20, xa=0.8, fov=30)], hk=VA())
shot('s27', dai=3.6, **VR('chieu'), nv=TRENKHONG(), may=[cam('lh', goc=-25, xa=0.75, fov=28)], thoai=[lh(1.2, 'Sư muội cố lên — nếu vào được hậu sơn… Lần này giúp muội bắt xong, ta cũng phải bế quan một thời gian.')])
S[-1]['nv']['lh']['nhin'] = [[0, 'nv:tp']]; S[-1]['nv']['lh']['khong_chop'] = True
shot('s28', dai=4.0, **VR('chieu'), nv=TRENKHONG(), may=[cam('tsd', goc=-30, xa=0.9, fov=30)], thoai=[tsd(0.2, 'Sư huynh, sư tỷ — bay nhanh quá, đệ không mở nổi mắt! Tới rồi thì mau xuống đi!', to=1.15)])
shot('s29', dai=3.6, **VR('chieu'), nv=TRENKHONG(), may=[cam('tp', goc=30, xa=0.9, fov=30)], thoai=[tp(0.2, 'Tiểu sư đệ — chẳng phải đệ đòi theo bằng được sao? Đã bảo tu vi chưa đủ mà không tin. Mới chút tốc độ này — đã chịu không nổi rồi.')])
S[-1]['nv']['tp']['nhin'] = [[0, 'nv:tsd']]; S[-1]['nv']['tp']['bieucam_co'] = dict(happy=0.8)
shot('s30', dai=4.0, **VR('chieu'), nv=TRENKHONG(), may=[cam('lh', goc=25, xa=1.0, fov=30)],
     thoai=[lh(0.2, 'Tiểu sư đệ — ngươi tư chất tuyệt giai, nhưng chút khổ này cũng không chịu được, thì tu tiên thế nào.'), tsd(None, 'Tam sư huynh, đệ biết lỗi rồi.')])
S[-1]['nv']['lh']['hd'] = [dung(LH_V, -120, 'sau', cao=BAY), dung(LH_V, -30, 'sau', cao=BAY, t0=0.1, tu_huong=-120, xoay=0.5)]
shot('s31', dai=3.0, **VR('chieu'), nv=TRENKHONG(), may=[cam('tp', goc=-20, xa=0.7, fov=28)], thoai=[tp(0.5, 'Chờ chút là xong — bắt được mặc tinh thú là về.')])
S[-1]['nv']['tp']['hd'] = [dung(TP_V, -120, cao=BAY), tt(TP_V, -80, t0=0.2, cao=BAY, handR=[-0.15, 1.2, 0.35], fingR='chi')]
shot('s32', dai=6.0, **VR('chieu'), nv=TRENKHONG(), may=[cam('tsd', goc=20, xa=0.8, fov=28)],
     thoai=[tsd(0.2, 'Sư tỷ là nhân vật thiên tài của Huyền Đạo Tông mình — bốn năm ngắn ngủi từ tầng bốn lên tầng bảy! Lần này bắt được mặc tinh thú làm kiếm linh, chắc chắn thành cao thủ. Sau này Lý Sơn mà còn bắt nạt đệ — sư tỷ phải giúp đệ đấy!')])
S[-1]['nv']['tsd']['bieucam_co'] = dict(happy=0.7)
shot('s33', dai=7.0, **VR('chieu'), nv=TRENKHONG(), may=[cam('tp', goc=-25, xa=0.9, fov=30)],
     thoai=[tp(0.3, 'Nói thiên tài thật — phải là Liễu Phong sư huynh: sắp bằng tu vi đại sư huynh rồi, sắp đột phá tầng mười ba. Còn Liễu Mi sư tỷ — nghe nói cũng tới tầng mười hai. Họ là đệ tử gốc Huyền Đạo Tông, nên tự nhiên có tư cách vào hậu sơn. Ta thì khác — xuất thân Hằng Nhạc, phải đi thi giành suất… mong lần này thắng.')])
S[-1]['nv']['tp']['bieucam_co'] = dict(sad=0.4, happy=0.2)
shot('s34', dai=6.0, **VR('chieu'), nv=TRENKHONG(), may=[cam('lh', goc=-20, xa=0.7, fov=28)],
     thoai=[lh(0.2, 'Thằng Liễu Phong ấy — chẳng phải nhờ vào hậu sơn mới tu nhanh thế sao? Năm xưa thuỷ tổ chính vì ưng hậu sơn Hằng Nhạc nên mới đòi lấy. Không có thuỷ tổ — nó sao nhanh được. Tư chất có tốt đến mấy, không có linh khí dồi dào thì cũng mất mấy năm mới lên một tầng.')])
S[-1]['nv']['lh']['bieucam_co'] = dict(angry=0.5)
shot('s35', dai=4.0, **VR('chieu'), hu=THU(10), nv=TRENKHONG(), may=[dict(t=0, vi=[TP_V[0] + 1.6, BAY + 1.6, TP_V[1] + 1.4], nhin=[-1, 0.5, -2], fov=52)],
     thoai=[tp(0.3, 'Tam sư huynh xem — muội nhớ bốn năm trước chỗ này đâu có thế này. Sao mới bốn năm mà bao nhiêu dị thú tụ về đây thổ nạp vậy?')])
# ĐOẠN G — THẦN THỨC
shot('s36', dai=5.6, **VR('chieu'), nv=TRENKHONG(), may=[cam('lh', goc=25, xa=1.0, fov=30)],
     thoai=[lh(0.3, 'Chỗ này khá lạ. Hai năm trước bỗng toả ra chút linh khí, hút không ít dị thú; từ đó thỉnh thoảng lại toả linh khí mỏng, nên thú cứ quanh quẩn không đi.')])
S[-1]['nv']['lh']['nhin'] = [[0, [-1, 0, -2]]]
shot('s37', dai=2.6, **VR('chieu'), nv=TRENKHONG(), may=[cam('tsd', goc=-20, xa=0.6, fov=26)], thoai=[tsd(0.2, 'Sư huynh — chỗ này không phải có bảo bối chứ?')])
S[-1]['nv']['tsd']['bieucam_co'] = dict(happy=0.6, surprised=0.5)
shot('s38', dai=4.6, **VR('chieu'), nv=TRENKHONG(), may=[cam('lh', goc=-25, xa=1.0, fov=30)],
     thoai=[lh(0.2, 'Cũng có vài trưởng lão nghĩ có bảo vật xuất thế, tới dò rồi — kết luận là linh huyệt dưới đất toả ra, chuyện thường, chẳng có gì.'), tsd(None, 'Tiếc thật — có bảo bối thì hay biết mấy.')])
shot('s39', dai=3.6, **VR('chieu'), hu=THU(10) + [dict(loai='than-thuc', vi=[LH_V[0], BAY, LH_V[1]], r=12, tu=0.3)], nv=TRENKHONG(), may=MAY_TL, thoai=[lh(1.2, 'Được rồi — bắt một con linh tính cao, rồi về.')])
shot('s40', dai=3.0, **VR('chieu'), hu=THU(10, t0=0.5), nv={}, may=[dict(t=0, vi=[3, 1.0, 5], nhin=[-1, 0.5, -1], fov=50)], am=dict(sfx=[['gam', 0.6, 0.3]]))
GAM = [dict(loai='thu', ten=['soi', 'mac-tinh', 'ho', 'soi', 'mac-tinh'][i % 5], vi=[-3.5 + (i % 5) * 1.7, 0, -0.6 + (i // 5) * 2.2], huong=180, lich=[[0, 'rinh', {}], [0.8, 'cau', dict(lap=False, toc=0.75)]]) for i in range(10)]
shot('s41', dai=4.0, **VR('chieu'), hu=GAM, nv={}, cham=[[0.6, 3.2, 0.5]], may=[dict(t=0, vi=[1.5, 1.2, 6.5], nhin=[-0.6, 1.0, -4], fov=50)], am=dict(sfx=[['gam', 0.6, 0.6], ['gam', 1.2, 0.7], ['gam', 1.8, 0.8]]))
shot('s42', dai=4.6, **VR('chieu'), hu=GAM + [dict(loai='than-thuc', vi=[0, 1.5, -4], r=22, tu=1.0)], nv=TRENKHONG(), may=MAY_TL, hk=dict(rung=[[1.0, 0.3]], va=[[1.0, 0.2]], loc='brightness(0.7)'), am=dict(sfx=[['huyen-ao', 1.0, 0.6]]))
shot('s43', dai=3.6, **VR('chieu'), nv=TRENKHONG(), may=[cam('lh', goc=-15, xa=0.6, fov=26)], hk=dict(loc='brightness(0.8)'), thoai=[noi('lh', 'lh', 0.4, 'Ta… Ngưng Khí tầng mười hai… mà…', nghi=True)])
S[-1]['nv']['lh']['khong_chop'] = True; S[-1]['nv']['lh']['bieucam_co'] = dict(surprised=1, sad=0.5)
ROI = lambda: dict(tp=dict(ma=TP, hd=[dung(TP_V, -120, cao=BAY), dict(hd='roi', tu=[TP_V[0], BAY, TP_V[1]], huong_roi=-120, t0=0.5)], bieucam=[[0.3, dict(surprised=1, aa=0.8)]]), tsd=dict(ma=TSD, hd=[dung([TP_V[0] + 0.35, TP_V[1] + 0.2], -120, cao=BAY), dict(hd='roi', tu=[TP_V[0] + 0.35, BAY, TP_V[1] + 0.2], huong_roi=-100, t0=0.55)], bieucam_co=dict(surprised=1, aa=1)))
shot('s44', dai=3.6, **VR('chieu'), hu=[dict(loai='loe-diem', vi=[TP_V[0], BAY, TP_V[1]], tu=0.3, mau='lam', co=0.4)], nv=dict(**ROI(), lh=dict(ma=LH, hd=[dung(LH_V, -120, 'sau', cao=BAY)], bieucam_co=dict(surprised=0.9))), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[2, 4, 10], nhin=[7, 5.5, 2], fov=56)])
DAT_LH = [5.2, 2.6]; DAT_TP = [5.9, 3.1]; DAT_TSD = [6.3, 2.5]
shot('s45', dai=3.6, **VR('chieu'), nv=dict(lh=dict(ma=LH, hd=[dict(hd='dung-kiem', duong=[[0, LH_V[0], BAY, LH_V[1]], [1.6, DAT_LH[0], 0, DAT_LH[1]], [3.6, DAT_LH[0], 0, DAT_LH[1]]], lech=-120)], bieucam_co=dict(angry=0.6, sad=0.6)),
     tp=dict(ma=TP, hd=[dict(hd='bi-day', vi=[DAT_TP[0], DAT_TP[1]], huong=-120, den=DAT_TP, bay=0.4, cao=0.5, t0=1.2)]), tsd=dict(ma=TSD, hd=[dict(hd='bi-day', vi=DAT_TSD, huong=-120, den=DAT_TSD, bay=0.4, cao=0.5, t0=1.3)])),
     cham=[[0.6, 2.4, 0.5]], may=[dict(t=0, vi=[8.5, 1.6, 7], nhin=[5.6, 1.6, 2.6], fov=50)])
DATn = lambda lh_k=None, tp_k=None, tsd_k=None: dict(lh=dict(dict(ma=LH, hd=[dung(DAT_LH, -130, 'sau')], bieucam_co=dict(sad=0.6, angry=0.3)), **(lh_k or {})), tp=dict(dict(ma=TP, hd=[dung(DAT_TP, -130)], bieucam_co=dict(sad=0.8, surprised=0.4)), **(tp_k or {})), tsd=dict(dict(ma=TSD, hd=[tt(DAT_TSD, -130, handL=[0.15, 0.95, 0.2], fingL='cam')], bieucam_co=dict(sad=1, surprised=0.6)), **(tsd_k or {})))
shot('s46', dai=4.0, **VR('chieu'), nv=DATn(lh_k=dict(hd=[tt(DAT_LH, -130, spine=[0.35, 0, 0], tay='om-quyen')])), may=[cam('lh', goc=-30, xa=1.0, fov=30)], thoai=[lh(0.3, 'Vãn bối Lịch Hải, đệ tử Huyền Đạo Tông — không biết tiền bối tiềm tu nơi đây. Mạo muội — xin tiền bối thứ tội.')])
shot('s47', dai=3.0, **VR('chieu'), nv=DATn(tp_k=dict(hd=[tt(DAT_TP, -130, spine=[0.4, 0, 0], tay='om-quyen')])), may=[dict(t=0, vi=[7.2, 1.5, 4.8], nhin=[6.0, 1.2, 2.9], fov=40)], thoai=[tp(0.3, 'Vãn bối Từ Phi, đệ tử Huyền Đạo Tông.')])
shot('s48', dai=2.6, **VR('chieu'), hu=[dict(loai='thu', ten=['soi', 'mac-tinh', 'ho', 'soi', 'mac-tinh'][i % 5], vi=[-3.5 + (i % 5) * 1.7, 0, -0.6 + (i // 5) * 2.2], huong=180, lich=[[0, 'rinh', dict(toc=3)]]) for i in range(10)], nv={}, may=[dict(t=0, vi=[2.5, 0.9, 4.5], nhin=[-1, 0.3, -0.5], fov=50)])
shot('s49', dai=3.6, **VR('chieu'), nv={}, may=[dict(t=0, vi=[1.5, 1.6, 4], nhin=[0, 1.4, -4], fov=46, den=dict(fov=43.7))], hk=dict(loc='brightness(0.85)'), thoai=[vl4(0.4, 'Huyền Đạo Tông……', nv=None, to=0.9)], am=dict(sfx=[['huyen-ao', 0.3, 0.3]]))
shot('s50', dai=6.0, **VR('chieu'), nv=DATn(), may=[cam('lh', goc=-20, xa=0.6, fov=26)],
     thoai=[noi('lh', 'lh', 0.2, 'Nếu chỉ một mình ta, thấy không ổn là chạy được ngay. Nhưng sư muội, sư đệ ở đây — ta bỏ chạy, sư phụ tất truy cứu… Mạng mình vẫn quan trọng nhất. Hắn mà ra tay — ta mặc kệ người khác, tự chạy trước.', nghi=True)])
S[-1]['nv']['lh']['bieucam'] = [[3.6, dict(angry=0.8)]]
shot('s51', dai=4.6, **VR('chieu'), nv=DATn(), may=[cam('tp', goc=25, xa=0.8, fov=28)], thoai=[tp(0.8, 'Tiền bối — chúng vãn bối tự thấy không làm gì mạo phạm người…', to=0.85)])
shot('s52', dai=3.6, **VR('chieu'), nv=DATn(tp_k=dict(bieucam=[[2.2, dict(surprised=0.8)]])), may=[dict(t=0, vi=[7.6, 1.6, 6.0], nhin=[2, 1.6, -3.5], fov=48)], thoai=[vl4(0.3, 'Ồ… Ngươi vừa nói — ngươi họ Từ?', nv=None, to=0.9), tp(None, 'Đệ tử… họ Từ.')])
shot('s53', dai=4.0, **VR('chieu'), nv=DATn(), may=[dict(t=0, vi=[1.5, 1.6, 4], nhin=[0, 1.4, -4], fov=44)], thoai=[vl4(1.6, 'Các ngươi đi đi!', nv=None, to=0.9)], am=dict(sfx=[['gio', 0.8, 0.3]]))
shot('s54', dai=3.6, **VR('chieu'), hu=[dict(loai='ban-tay-khi', dich='tp', troi=6, lon=2.5, tu=0.2, chop=0.6, tan=1.2)],
     nv=dict(lh=dict(ma=LH, hd=[dict(hd='bi-day', t0=0.6, vi=DAT_LH, huong=-130, den=[11, 5.2], bay=1.4, cao=1.6)]), tp=dict(ma=TP, hd=[dict(hd='bi-day', t0=0.6, vi=DAT_TP, huong=-130, den=[12, 6.2], bay=1.4, cao=1.8)]), tsd=dict(ma=TSD, hd=[dict(hd='bi-day', t0=0.65, vi=DAT_TSD, huong=-130, den=[12.4, 4.8], bay=1.4, cao=1.8)])),
     cham=[[0.4, 2.4, 0.5]], may=[dict(t=0, vi=[2.0, 2.2, 9.5], nhin=[7.5, 1.4, 3.5], fov=56)], hk=dict(va=[[0.6, 0.25]]), am=dict(sfx=[['gio-manh', 0.5, 0.6, 1.6]]))
shot('s55', dai=4.6, **VR('chieu'), hu=[dict(loai='vet-sang', a=[12, 2, 5.5], b=[70, 30, 40], tu=2.0, mau='lam2')], nv=dict(lh=dict(ma=LH, hd=[dict(hd='ngoi-bet', vi=[11, 5.2], huong=-130), dung([11, 5.2], -130, 'sau', t0=0.8), dict(hd='dung-kiem', t0=1.8, duong=[[1.8, 11, 0, 5.2], [2.6, 18, 8, 9]], lech=60)], khong_chop=True, bieucam_co=dict(surprised=0.8, sad=0.7))),
     may=[cam('lh', goc=-30, xa=1.2, fov=32)], thoai=[noi('lh', 'lh', 0.3, 'Nếu hắn thật muốn giết — đầu ta đã lìa khỏi cổ rồi…', nghi=True)])
# ĐOẠN H — BƯỚC RA
shot('s56', dai=4.0, **VR('chieu', vo=0.6), hu=THU(6), nv={}, cham=[[0.6, 3.2, 0.5]], may=[dict(t=0, vi=[1.8, 1.6, 4.2], nhin=[0, 1.4, -4], fov=48)], am=dict(sfx=[['go-duc', 0.6, 0.6], ['go-duc', 1.2, 0.4], ['go-duc', 1.8, 0.3]]))
VO = VR('chieu', vo=-9)
shot('s57', dai=5.0, **VO, hu=[dict(loai='thu', ten=['soi', 'mac-tinh', 'ho', 'soi', 'mac-tinh'][i % 5], vi=[-3.5 + (i % 5) * 1.7, 0, -0.6 + (i // 5) * 2.2], huong=180, lich=[[0, 'rinh', dict(toc=3)]]) for i in (0, 1, 3, 4, 5)],
     nv=dict(vl=dict(ma=VL4, hd=[di([0, -4.4], [0, -2.6], 0.4, 3.0), dung([0, -2.6], 0, t0=3.0)], cam=CHAU_CO, khong_chop=True, bieucam_co=dict(relaxed=0.2, angry=0.3))), may=[dict(t=0, vi=[0.9, 0.8, 0.4], nhin=[0, 1.6, -3], fov=44)],
     thoai=[dan(3.0, 'Chính là — Vương Lâm, sau bốn năm bế quan.')])
VLn = lambda *hd, **k: dict(dict(ma=VL4, hd=list(hd) or [dung([0, -2.6], 0)], cam=CHAU_CO), **k)
shot('s58', dai=4.0, **VO, nv=dict(vl=VLn(dung([0, -2.6], 0), dung([0, -2.6], 60, t0=1.6, tu_huong=0, xoay=0.6), nhin=[[0, [-2, 0.3, -0.5]], [2.0, [30, 6, 20]]], bieucam_co=dict(sad=0.4))), may=[cam(goc=-30, xa=0.75, fov=28)])
# ĐOẠN I — ĐOẠT CƠ
shot('s59', dai=7.0, **VO, nv=dict(vl=VLn(bieucam_co=dict(relaxed=0.2))), may=[cam(goc=-25, xa=1.2, fov=30)],
     thoai=[vl4(0.3, 'Ngưng Khí đã viên mãn từ lâu — nhưng muốn Trúc Cơ thì quá khó; thử vô số lần, vẫn không được. Tư Đồ — cách ông nói, thật sự giúp Trúc Cơ nhanh được sao?'),
            tdn(None, 'Không sai! Quyết rồi hả? Dùng cách của ta? Ta đã khuyên từ trước — Trúc Cơ tuy khó, dùng cách của ta đảm bảo thành công.')])
shot('s60', dai=8.0, **VO, nv=dict(vl=VLn(bieucam=[[0, dict(angry=0.5)]])), may=[cam(goc=20, xa=0.6, fov=26)], hk=dict(loe=[[0.3, 0.15]]),
     thoai=[vl4(0.3, 'Nhưng cao thủ Trúc Cơ — với tu vi bây giờ ta đánh không lại, nói gì bắt sống.'),
            tdn(None, 'Cái đó yên tâm — có ta! Vì ngươi Trúc Cơ, cùng lắm ta liều thêm một lần. Ngươi chỉ cần tạo cho ta một cơ hội, ta giúp ngươi bắt. Có điều tốt nhất tìm kẻ vừa Trúc Cơ xong mà ra tay — ta đỡ tốn nguyên anh tinh hoa.')])
shot('s60b', dai=1.4, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='phun-khi', tu_vi=[0.5, 1.3, 0], den_vi=[-0.6, 1.3, 0], tu=0, mau=[0.9, 0.9, 1.0], day=0.08)],
     nv=dict(a=dict(ma='de-tu-hnp', mau=[0.3, 0.3, 0.35], hd=[tt([0.6, 0], -90, spine=[0.3, 0, 0], head=[0.4, 0, 0])]), b=dict(ma='de-tu-hnp', mau=[0.2, 0.2, 0.25], hd=[dung([-0.8, 0], 90)])), may=[dict(t=0, vi=[0, 1.4, 3.4], nhin=[0, 1.2, 0], fov=44)], hk=VA(loc='brightness(0.7) saturate(0.4)'))
shot('s61', dai=9.0, **VO, nv=dict(vl=VLn(bieucam_co=dict(sad=0.4, happy=0.15))), may=[cam(goc=-30, xa=1.0, fov=30)], chu=[dict(text='Đoạt cơ đại pháp', kieu='goc', tu=0.6, den=3.0)],
     thoai=[vl4(0.3, 'Tư Đồ — đoạt cơ đại pháp độc ác thế này, thuần tuý hại người lợi mình. Người bị đoạt cơ — chắc chắn phải chết. Cứ… xem thêm đã.'),
            tdn(None, 'Ngươi đấy — ta khuyên bao nhiêu lần rồi! Giới tu chân cá lớn nuốt cá bé — hại người lợi mình là lẽ trời! Tâm thái thế này, bao giờ mới tới Anh biến kỳ? Hừ — không muốn dùng cách của ta cũng được: ngươi mà kiếm được vật liệu thuộc tính mộc cực phẩm, nâng cấp hạt châu một lần, rồi tu bằng linh khí mộc — cũng đủ Trúc Cơ. Hoặc có một cao thủ Nguyên Anh giúp. Bằng không — đừng mơ!')])
shot('s62', dai=8.0, **VO, nv=dict(vl=VLn()), may=[dict(t=0, vi=[5, 2.0, 5], nhin=[0, 1.2, -2.6], fov=46)],
     thoai=[vl4(0.5, 'Không biết người khác… Trúc Cơ thế nào?'), tdn(None, 'Đơn giản. Có môn phái — chỉ cần có một Nguyên Anh, là dùng tu vi bản thân giúp đệ tử Trúc Cơ. Nhục thân lão phu mà còn, cũng giúp ngươi được. Ở nước ta, địa vị Nguyên Anh tương đương Trúc Cơ ở chỗ này — không nhiều, nhưng đủ giúp đệ tử các phái.')])
# ĐOẠN K — LÊN ĐƯỜNG
shot('s63', dai=6.0, **VO, hu=[dict(loai='tho-nap', nv='vl', tu=0.2)], nv=dict(vl=VLn(tt([0, -2.6], 0, spine=[-0.1, 0, 0], head=[-0.1, 0, 0]), bieucam=[[0.2, dict(blink=1)], [2.4, dict(relaxed=0.4)]])), may=[cam(goc=25, xa=0.8, fov=28)],
     thoai=[dan(0.3, 'Bốn năm nay — ngay năm thứ hai, Vương Lâm đã tới Ngưng Khí tầng mười lăm đại viên mãn. Hai năm sau, toàn bộ dùng để xung kích Trúc Cơ — vẫn không thành.')])
shot('s63b', dai=4.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='to-linh-khi', nv='vl', tu=0), dict(loai='man-sang', vi=[0, 0, 0], r=1.4, tu=0.2, mau=0x9ab8ff, bay_sac=[[1.0, 1.3], [2.0, 2.3], [3.0, 3.3]])],
     nv=dict(vl=dict(ma=VL4, mau=[0.6, 0.75, 1.0], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)])), may=[dict(t=0, vi=[0, 1.4, 4.2], nhin=[0, 0.8, 0], fov=44)], hk=VA(loc='brightness(0.9) saturate(0.7)'),
     thoai=[dan(0.2, 'Nhưng vì xung kích nhiều lần, thân thể dần khớp lại với tu vi trong mộng — giờ nhìn bề ngoài, đã không còn là tầng ba, mà là tầng tám.')])
shot('s64', dai=3.0, **VO, nv=dict(vl=VLn(khong_chop=True, bieucam=[[1.6, dict(angry=0.5)]])), may=[cam(goc=-15, xa=0.55, fov=25)], hk=dict(loe=[[1.6, 0.15]]), thoai=[vl4(0.3, 'Trúc Cơ……', to=0.85)])
shot('s65', dai=4.0, **VO, hu=[dict(loai='vat-bay', ten='cu-phu', duong=[[0.4, 0.3, 1.0, -2.6], [1.0, 1.4, 1.4, -2.0], [1.6, 0.6, 1.6, -1.0], [2.2, -0.9, 1.4, -1.8], [2.8, 0, 1.0, -1.6], [4, 0, 1.0, -1.6]], co=1.4)],
     nv=dict(vl=VLn(tt([0, -2.6], 0, handR=[-0.2, 0.95, 0.1], fingR='palm'), nhin=[[0.6, [1, 1.4, -2]], [2.2, [0, 1.0, -1.6]]])), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[2.2, 1.6, 0.6], nhin=[0, 1.2, -2.2], fov=46)], am=dict(sfx=[['keng', 0.5, 0.4], ['keng', 1.0, 0.3], ['vut', 1.6, 0.4]]))
shot('s66', dai=3.6, **VO, hu=[dict(loai='vet-sang', a=[0, 3, -2], b=[40, 40, 30], tu=1.2, mau='vang')] + [dict(loai='thu', ten='soi', vi=[-3 + i * 1.5, 0, 0], lich=[[0, 'rinh', {}], [1.4, 'chay', dict(toc=1.3)]], duong=[[0, -3 + i * 1.5, 0, 0], [1.4, -3 + i * 1.5, 0, 0], [3.6, -8 + i * 4, 0, 8]]) for i in range(4)],
     nv=dict(vl=dict(ma=VL4, hd=[dict(hd='dung-kiem', duong=[[0.2, 0, 0, -1.6], [1.4, 4, 8, 2]], lech=40)], cam=CHAU_CO)), may=[dict(t=0, vi=[4, 1.2, 6], nhin=[0, 1.6, -1.6], fov=54, den=dict(nhin=[3, 7, 1]))], am=dict(sfx=[['vut-nhanh', 1.0, 0.6]]))
shot('s67', dai=4.6, boicanh='tren-may', gio='trua', hu=[dict(loai='vat', ten='cu-phu', vi=[0, 3.92, 0], rot=[0, 0, 1.57], co=1.4)], nv=dict(vl=dict(ma=VL4, hd=[dung([0, 0], 90, 'sau', cao=4)], cam=CHAU_CO, bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-40, xa=1.6, fov=34)], am=dict(nen=[['gio-manh', 0.5]]))
shot('s68', dai=4.6, boicanh='tren-may', gio='trua', nv=dict(vl=dict(ma=VL4, hd=[dung([0, 0], 90, 'sau', cao=4), tt([0, 0], 90, t0=1.2, cao=4, head=[0.5, -0.6, 0]), dung([0, 0], 90, 'sau', cao=4, t0=2.8)], cam=CHAU_CO, khong_chop=True, bieucam=[[1.2, dict(sad=0.6)], [2.8, dict(relaxed=0.3)]])),
     may=[cam(goc=-25, xa=0.7, fov=28)], am=dict(sfx=[['chuong', 1.2, 0.2, 1.4]]))
shot('s68b', dai=1.4, **NV('trua'), nv={}, may=[dict(t=0, vi=[10, 40, 20], nhin=[2, 0, -1], fov=40)])
shot('s69', dai=6.0, boicanh='tren-may', gio='chieu', nv={}, may=[dict(t=0, vi=[0, 30, 0.1], nhin=[0, 0, 0], fov=60)], hk=dict(loc='sepia(0.7) brightness(1.05)'), chu=[dict(text='Thiên Thuỷ thành', kieu='goc', tu=2.6, den=5.8)],
     thoai=[dan(0.3, 'Hằng Nhạc ở góc cực bắc Triệu quốc, hẻo lánh, toàn làng mạc. Đích đến của Vương Lâm — cách hơn vạn dặm: Thiên Thuỷ thành, thành lớn nhất phương bắc Triệu quốc.')])
shot('s70', dai=6.0, boicanh='tren-may', gio='chieu', nv=dict(vl=dict(ma=VL4, hd=[dung([0, 0], 90, 'sau', cao=4)], cam=CHAU_CO, bieucam_co=dict(relaxed=0.4, happy=0.2))), may=[cam(goc=-30, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Thiên Thuỷ thành — Vương Lâm chỉ nghe thầy đồ kể: rộng lớn vô cùng, đóng mấy chục vạn đại quân. Từ nhỏ đã mơ được tới xem. Trước khi bước vào giới tu chân, ước mơ lớn nhất của cậu là đỗ đạt kỳ thi huyện, lên kinh làm quan — rồi đón cha mẹ theo.')])
shot('s71', dai=4.0, boicanh='tren-may', gio='chieu', hu=[dict(loai='vet-sang', a=[-6, 4, 0], b=[40, -4, 30], tu=0.6, mau='vang')], nv=dict(vl=dict(ma=VL4, hd=[dict(hd='dung-kiem', duong=[[0, -2, 4, 0], [0.8, 0, 4, 0], [4, 30, -2, 20]], lech=60)], cam=CHAU_CO, bieucam_co=dict(happy=0.5))),
     may=[dict(t=0, vi=[-4, 5, 6], nhin=[0, 4, 0], fov=50, den=dict(nhin=[8, 2, 6]))], chu=[dict(text='Tập sau: Thiên Thuỷ thành', kieu='giua', tu=2.6, den=4.0)], hk=dict(fade_ra=0.5), am=dict(nhac='cang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-32', tieu_de='Tiên Nghịch — Tập 32: Bốn năm', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
