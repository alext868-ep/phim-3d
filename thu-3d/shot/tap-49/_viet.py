# Sinh shot Tập 49 "Biến lớn" (cuối Chương 97 – Chương 98) theo kich-ban/tap-49.md. Chạy: python shot/tap-49/_viet.py
# Bối cảnh: 'hang-thi-am' (duong; bang — mới: tu luyện thất băng, cửa +x) · 'thong-thien' (mới — tháp bát giác (0,·,−20) cửa (0,·,−15.6), cao 70; may7/mau7/cot/ho/dau/tay/hinh_chau/tat) · 'hau-son' / 'cho-huyen' / 'hang-da' / 'mong-canh' + hu 'troi-7' (mây bảy sắc phủ trời).
# Trục tháp: chính đạo trái (−x), ma đạo phải (+x); Phác Nam Tử trái gần tháp; sứ giả ở cửa tháp; hố đen trên đỉnh.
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
def bay(duong, t0=None, lech=0):
    d = dict(hd='dung-kiem', duong=duong, lech=lech)
    if t0 is not None: d['t0'] = t0
    return d
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def nghi(at, text): return noi('vl4', 'vl', at, text, nghi=True)
VLA, MN, PNT, DTT, DHN = 'vuong-lam-27t-ao-den', 'moc-nhung', 'phac-nam-tu-ao-xam', 'da-tu-tai', 'dang-hoa-nguyen'
LDS, THO, TNG, DNTT, LGT = 'lam-dich-su-gia', 'tran-hoan', 'tran-nghien', 'dao-nhan-toc-trang', 'lao-gay-thien-dao'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
MH = dict(loc='sepia(0.55) brightness(0.9) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)
HOI = dict(loc='sepia(0.4) hue-rotate(-30deg) saturate(1.5) brightness(0.75) contrast(1.2)', fade_vao=0.3, fade_ra=0.3, rung=[[0, 9]])   # hồi ức vực ngoại: đỏ đen, rung
T7 = dict(loai='troi-7', tu=-9)
HB = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='bang'), **bc))
HD = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='duong'), **bc))
TH = lambda **bc: dict(boicanh='thong-thien', gio='sang', bc=dict(dict(may7=True), **bc))
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd) or [dict(hd='toa-thien', vi=[0, 0], huong=90)], cam=CHAU_CO), **k)
MNd = lambda *hd, **k: dict(dict(ma=MN, hd=list(hd)), **k)

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='hang-thi-am', gio='dem', bc=dict(kieu='sau'), nv=dict(dt=dict(ma=DTT, hd=[dict(hd='toa-thien', vi=[0, -1], huong=0, cao=0.55)]), ls=dict(ma='hac-y-nhan', hd=[dung([1.4, 0.2], -60, 'sau', cao=0.6)], mau=[0.42, 0.42, 0.46], hon=[0.62, 0.62, 0.68], hon_mo=0.5)),
     may=[dict(t=0, vi=[0.2, 1.6, 3], nhin=[0.5, 1.2, -0.5], fov=50)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm thành đệ tử Thi Âm Tông. Cậu không biết: thuỷ tổ Dạ Tự Tại đang bị chính thi khôi của mình nuốt dần — và cả cậu lẫn A Ngốc đều là "lô đỉnh" trong mắt chúng.')])
shot('s02', dai=2.6, **TH(), may=[dict(t=0, vi=[0, 6, 30], nhin=[0, 30, -20], fov=50)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 49: Biến lớn', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — TU LUYỆN THẤT
shot('s03', dai=4.0, **HD(), hu=[dict(loai='khoi', vi=[4 + i * 2, 0.2, 0], cao=1.2, n=8, co=0.4, a=0.25, mau=[0.85, 0.9, 0.95]) for i in range(4)], nv=dict(mn=MNd(bay([[0, 0, 0.4, 0], [4, 10, 0.2, 0]], lech=90)), vl=VLd(bay([[0, -1.6, 0.4, 0.3], [4, 8.4, 0.2, 0.3]], lech=90))),
     may=[dict(t=0, vi=[-1, 1.5, 1.6], nhin=dict(nv='mn', bo='nguc'), fov=52, den=dict(vi=[8, 1.3, 1.6]))])
CUA = [3.6, 0]
shot('s04', dai=4.0, **HD(), nv=dict(mn=MNd(dung([CUA[0] + 0.6, -0.5], 150, 'chap'), tt([CUA[0] + 0.6, -0.5], 150, t0=0.3, spine=[0.25, 0, 0], handR=[-0.3, 1.1, 0.35], fingR='palm'), bieucam_co=dict(happy=0.4, sad=0.2)), vl=VLd(dung([CUA[0] - 0.8, 0.3], 60))), may=[cam('mn', goc=-30, xa=0.9, fov=30)],
     thoai=[noi('mn', 'mn', 0.3, 'Sư tổ — đây là tu luyện thất thuỷ tổ xếp cho ngài — là một trong những hang hợp tu luyện nhất của Thi Âm Tông ta.')])
shot('s05', dai=5.0, **HB(), nv=dict(vl=VLd(di([3.6, 0], [0.6, 0], 0, 2.6), dung([0.6, 0], -90, t0=2.6), nhin=[[2.6, [-2.5, 1.4, 1]], [3.8, [-2.5, 1.2, -1]]])), may=[dict(t=0, vi=[1.8, 1.7, 1.9], nhin=[-0.5, 0.9, -0.3], fov=62, den=dict(vi=[2.3, 1.9, 2.1]))])
shot('s06', dai=4.0, **HB(), hu=[dict(loai='suong', vi=[0.15, 0.3, 0.35], tu=1.2)], nv=dict(vl=VLd(dung([0.6, 0], -90), dict(hd='ngoi-xom', vi=[0.6, 0], huong=-90, t0=0.3), tt([0.6, 0], -90, t0=0.9, spine=[0.7, 0, 0], handR=[-0.1, 0.1, 0.45], fingR='palm'))), cham=[[0.6, 3.0, 0.5]],
     may=[dict(t=0, vi=[0.9, 0.7, 1.0], nhin=[0.2, 0.2, 0.2], fov=40)], am=dict(sfx=[['tach', 1.4, 0.3]]), thoai=[dan(1.6, 'Vương Lâm mặt thản nhiên — âm hàn linh lực trong người cậu vượt xa hàn khí mặt đất.')])
TOA = lambda **k: VLd(dict(hd='toa-thien', vi=[0, 0], huong=90), **k)
shot('s07', dai=4.0, **HB(dong=0.8), nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=dict(handR=[-0.1, 1.15, 0.35], handL=[0.1, 1.15, 0.35], fingR='chi', fingL='chi')))), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[-1.8, 1.4, 1.4], nhin=[2.0, 1.0, 0], fov=52)],
     am=dict(sfx=[['go-duc', 0.8, 0.5, 1.6]]), thoai=[dan(2.4, 'Cả hang — giờ thành một không gian kín hoàn toàn.')])
KIN = HB(dong=-3)
shot('s08', dai=6.0, **KIN, nv=dict(vl=TOA(bieucam_co=dict(blink=0.5))), may=[cam(goc=-30, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Nhập Thi Âm Tông — là bất đắc dĩ. Hôm ấy ở phế tích, nếu không vào truyền tống trận — ắt bị cuốn vào chuyện giữa thi khôi và Ngô Vũ. Giờ xem ra — Ngô Vũ không nói dối: nơi này quả hợp tu Hoàng Tuyền Thăng Khiếu Quyết.')])
shot('s09', dai=7.0, **KIN, nv=dict(vl=TOA(khong_chop=True, bieucam_co=dict(angry=0.4, sad=0.2))), may=[cam(goc=25, xa=0.7, fov=26)],
     thoai=[nghi(0.3, 'Nhưng ở đây — ta luôn có một cảm giác nguy hiểm. Nhất là lúc nãy đối diện Dạ Tự Tại: thần thái lão trông không có gì khác thường — mà lòng ta cứ như bị một con rắn độc nhìn chằm chằm. Cảm giác ấy — khi lão chú ý tới A Ngốc — mới chuyển từ ta sang A Ngốc. Dù vậy — không được lơi cảnh giác. Dạ Tự Tại này — nhất định không có ý tốt.')])
shot('s09b', dai=1.6, boicanh='hang-thi-am', gio='dem', bc=dict(kieu='nam-cot'), nv=dict(dt=dict(ma=DTT, hd=[dung([2.6, -1.1], -90, 'sau', cao=3.2)])), may=[cam('dt', goc=-25, xa=0.75, fov=28)], hk=dict(VA(), loc='sepia(0.3) hue-rotate(60deg) saturate(0.6) brightness(0.8)'))
shot('s10', dai=5.0, **KIN, nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=dict(handR=[0.02, 1.2, 0.15], fingR='palm')), bieucam_co=dict(sad=0.3, angry=0.2))), may=[cam(bo='nguc', goc=-20, xa=0.9, fov=30)],
     thoai=[vl4(0.3, 'Tiếc là Tư Đồ vẫn ngủ say — không thì với kiến thức của lão, ắt đoán ra đối phương đang nghĩ gì. Giờ chỉ có thể tìm dịp trốn khỏi đây. Nhưng đã tới rồi — thì cứ mượn chỗ này tu luyện một phen.', to=0.8)])
shot('s11', dai=5.0, **HB(dong=-3, khi=0.8), nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=dict(handR=[-0.2, 1.3, 0.4], fingR='chi')), bieucam=[[0.6, dict(angry=0.4)]])), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-1.8, 1.5, 1.5], nhin=[0.3, 1.0, 0], fov=58)], am=dict(sfx=[['gio', 0.8, 0.5, 4]]))
shot('s12', dai=4.0, **HB(dong=-3, khi=-3, hut=[0.4, 4]), nv=dict(vl=TOA(bieucam=[[0.4, dict(aa=0.6)], [2.6, dict(blink=1)]])), cham=[[0.6, 3.0, 0.5]], may=[cam(goc=-40, xa=0.85, fov=30)])
CAU = [0.55, 1.35, 0]
shot('s13', dai=4.6, **HB(dong=-3, khi=-3), hu=[dict(loai='qua-cau', vi=CAU, r=0.07, mau=[0.55, 0.75, 1.0], tu=0.8), dict(loai='loe-diem', vi=CAU, tu=1.8, mau='lam2', co=0.35)], nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, p=dict(handR=[-0.1, 1.2, 0.4], handL=[0.1, 1.2, 0.4], fingR='chi', fingL='chi')), bieucam=[[2.0, dict(surprised=0.6)]])),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[CAU[0] - 0.2, CAU[1] + 0.05, 0.9], nhin=CAU, fov=38)], chu=[dict(text='Địa âm · phổ thông nhất phẩm', kieu='goc', tu=2.4, den=4.4)],
     thoai=[vl4(2.2, 'Địa âm — phổ thông nhất phẩm……', to=0.7)])
# ĐOẠN C — THẤT THẢI THIÊN UY
shot('s14', dai=5.0, boicanh='hau-son', gio='sang', bc={}, hu=[dict(loai='troi-7', tu=0.6)], nv={}, cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[0, 3, 10], nhin=[0, 40, -20], fov=62, den=dict(vi=[0, 4, 16], fov=70))], am=dict(sfx=[['huyen-ao', 0.6, 0.6, 4.2]]))
DT_V = lambda i: [(i - 2) * 1.6, 0]
shot('s15', dai=5.0, boicanh='thuong-tung', gio='sang', bc={}, hu=[T7, dict(loai='vat-bay', ten='kiem-bac', duong=[[0.8, -1.2, 1.2, 0.3], [1.4, -1.0, 0.05, 0.5]], co=1.0)], nv=dict(a=dict(ma='hac-y-nhan', hd=[dung([-1.4, 0], 90), tt([-1.4, 0], 90, t0=0.6, spine=[0.25, 0, 0], handR=[-0.2, 1.3, 0.4], fingR='palm')], mau=[0.8, 0.68, 0.3], bieucam=[[0.6, dict(surprised=0.9)]]),
     b=dict(ma='ly-truong-lao', hd=[dung([1.4, -0.4], -90), tt([1.4, -0.4], -90, t0=1.4, head=[-0.4, 0, 0])], bieucam=[[1.4, dict(surprised=0.8)]])),
     may=[dict(t=0, vi=[0, 1.6, 4.2], nhin=[0, 1.2, 0], fov=54)], hk=dict(rung=[[0.6, 0.4]]))
TRAN_DE = lambda i, v, m, **k: dict(dict(ma=m, hd=[dict(hd='toa-thien', vi=v, huong=0)], bieucam_co=dict(blink=1)), **k)
shot('s16', dai=6.0, boicanh='mong-canh', gio='dem', bc={}, hu=[T7],
     nv=dict(a=dict(ma='de-tu-hnp', hd=[dung([-2.4, 0], 0), tt([-2.4, 0], 0, t0=0.6, spine=[0.3, 0, 0], handR=[-0.2, 1.0, 0.3], handL=[0.2, 1.0, 0.3], fingR='palm', fingL='palm')], bieucam=[[0.6, dict(surprised=0.9, sad=0.6)]]),
             b=TRAN_DE(1, [0, 0], 'trung-nien-huyen-dao'), c=dict(ma='ly-truong-lao', hd=[dung([2.4, 0], 0, 'sau')], bieucam_co=dict(angry=0.5, surprised=0.3))), may=[dict(t=0, vi=[0, 1.5, 5.2], nhin=[0, 1.1, 0], fov=54)], hk=MH,
     chu=[dict(text='Ngưng Khí · Trúc Cơ–Kết Đan · Nguyên Anh', kieu='goc', tu=0.4, den=5.6)],
     thoai=[dan(0.3, 'Dưới uy áp khổng lồ ấy — mọi đệ tử Ngưng Khí tim đập chân run, linh lực trong người như muốn thoát khỏi thân. Trúc Cơ, Kết Đan đều lập tức nhắm mắt ngồi điều tức. Chỉ có Nguyên Anh — mới chống được uy áp; nhưng ai nấy mặt cũng biến sắc.')])
PNT_V = [-6, -14]
shot('s17', dai=5.0, boicanh='hau-son', gio='sang', bc={}, hu=[T7, dict(loai='loe-diem', vi=[0, 1.2, 0], tu=3.0, mau='trang', co=0.6)], nv=dict(p=dict(ma=PNT, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0), dung([0, 0], 0, 'sau', t0=1.6), dict(hd='dung', vi=[200, 200], huong=0, t0=3.0)], bieucam=[[0.6, dict(blink=0, surprised=0.6)], [1.8, dict(happy=0.9)]])),
     cham=[[0.6, 3.6, 0.5]], may=[cam('p', goc=-25, xa=1.3, fov=32)], hk=dict(va=[[3.0, 0.12]]))
S[-1]['nv']['p']['bieucam_co'] = dict(blink=1)
HONG = lambda tu, a, m: dict(loai='vet-sang', a=a, b=[0, 30, -200], tu=tu, mau=m)
shot('s18', dai=4.6, boicanh='hau-son', gio='sang', bc={}, hu=[T7] + [HONG(0.4 + i * 0.35, [-200 + i * 70, 20 + (i % 2) * 10, 100 - i * 30], ['vang', 'do', 'lam', 'tim', 'trang', 'luc'][i]) for i in range(6)], nv={}, cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[0, 40, 80], nhin=[0, 20, -100], fov=70)])
shot('s19', dai=5.0, boicanh='cho-huyen', gio='sang', bc={}, hu=[T7], nv={f'd{i}': dict(ma=['dan-lang-1', 'dan-lang-2'][i % 2], hd=[dict(hd='quy', vi=[-2 + i * 1.0, 0.5 + (i % 2) * 0.6], huong=180, lay=0.6 + i * 0.2)]) for i in range(5)},
     may=[dict(t=0, vi=[0, 1.2, -3.5], nhin=[0, 1.2, 1.5], fov=56)], chu=[dict(text='Thất thải thiên uy', kieu='goc', tu=2.4, den=4.6)],
     thoai=[dan(0.3, 'Tu tiên còn thế — huống chi phàm nhân. Phàm nhân Triệu quốc phần lớn đều quỳ lạy. Lời đồn xưa trong dân gian: cứ trăm năm một lần, trời giáng thất thải thiên uy — hôm nay, đã tới.')])
# ĐOẠN D — TỀ TỰU
shot('s20', dai=5.0, boicanh='hang-thi-am', gio='dem', bc=dict(kieu='sau'), hu=[dict(loai='loe-diem', vi=[0, 1.2, -1], tu=1.0, mau='lam2', co=0.6)], nv=dict(dt=dict(ma=DTT, hd=[dict(hd='toa-thien', vi=[0, -1], huong=0, cao=0.55), dict(hd='dung', vi=[200, 200], huong=0, t0=1.0)], bieucam=[[0.2, dict(blink=0, angry=0.5)]])),
     cham=[[0.4, 2.0, 0.5]], may=[dict(t=0, vi=[0, 1.6, 2.6], nhin=[0, 1.1, -1], fov=44)], hk=dict(va=[[1.0, 0.12]]), thoai=[noi('dtt2', None, 1.2, 'Lão phu rời đi mấy ngày. Đại trận phong bế. Kẻ nào dám xông trận — giết không tha!', vong=True)])
shot('s21', dai=4.0, boicanh='hang-da', gio='dem', bc={}, hu=[dict(loai='vat', ten='ngoc-gian', vi=[0.3, 0.6, 0.2], co=1.0, tu=2.4), dict(loai='loe-diem', vi=[0, 1.2, 0], tu=3.0, mau='trang', co=0.5)],
     nv=dict(d=dict(ma=DHN, hd=[dict(hd='toa-thien', vi=[0, 0], huong=180), dung([0, 0], 180, t0=1.6), dict(hd='dung', vi=[200, 200], huong=0, t0=3.0)], bieucam=[[0.4, dict(surprised=0.8, angry=0.4)]], nhin=[[0.6, [0, 6, 0]]])), cham=[[0.4, 3.0, 0.5]], may=[cam('d', goc=-25, xa=1.0, fov=30)])
BAY6 = [dict(loai='vet-sang', a=[-5 + i * 2, 0.6, -2], b=[-5 + i * 2 + 1, 14, -8], tu=0.6 + i * 0.5, mau=m) for i, m in enumerate(['do', 'do2', 'trang', 'trang', 'luc', 'xam'])]
shot('s22', dai=5.0, boicanh='mong-canh', gio='dem', bc={}, hu=[T7] + BAY6, nv={f'n{i}': dict(ma=m, hd=[dung([-5 + i * 2, -2], 0), bay([[0.6 + i * 0.5, -5 + i * 2, 0, -2], [1.6 + i * 0.5, -4 + i * 2, 14, -8]], t0=0.6 + i * 0.5)]) for i, m in enumerate([LGT, TNG, 'de-tu-vo-phong', DNTT, 'trung-nien-huyen-dao', 'tam-to'])},
     may=[dict(t=0, vi=[0, 2, 9], nhin=[0, 3, -2], fov=62)], hk=MH, thoai=[dan(0.3, 'Cùng một cảnh ấy — diễn ra ở ma đạo Thiên Đạo Môn, Hợp Hoan Tông, Vô Phong Cốc; ở chính đạo Phiêu Miểu Tông, Nguyên Thiên phái, Tịch Diệt Tông.')])
shot('s23', dai=7.0, **TH(), nv={}, may=[dict(t=0, vi=[0, 2, 30], nhin=[0, 20, -20], fov=58, den=dict(nhin=[0, 60, -20]))], chu=[dict(text='Thông Thiên tháp', kieu='goc', tu=1.0, den=6.6)],
     thoai=[dan(0.3, 'Thông Thiên tháp — là kiến trúc biểu tượng của việc gia nhập Tu Chân Liên Minh. Mỗi nước thành viên sau khi gia nhập, đều do liên minh đứng ra xây dựng. Trong tháp quanh năm có một sứ giả của liên minh trú đóng; sứ giả không can thiệp mọi tranh chấp của nước sở tại — chỉ khi có đại sự mới ra mặt giải quyết.')])
# ĐOẠN E — PHÁC NAM TỬ (dưới chân tháp, trái)
PN = [-3, -10]; SG = [0, -14.8]
PNd = lambda *hd, **k: dict(dict(ma=PNT, hd=list(hd) or [dung(PN, 150, 'sau')]), **k)
SGd = lambda *hd, **k: dict(dict(ma=LDS, hd=list(hd) or [dung(SG, -20)], bieucam_co=dict(happy=0.4)), **k)
shot('s24', dai=6.0, **TH(), hu=[dict(loai='loe-diem', vi=[PN[0], 1.2, PN[1]], tu=0.4, mau='trang', co=0.5)], nv=dict(p=PNd(dict(hd='dung', vi=[200, 200], huong=0), dung(PN, 150, 'sau', t0=0.5))), may=[dict(t=0, vi=[-8, 1.6, -4], nhin=[PN[0], 1.4, PN[1]], fov=46)],
     thoai=[dan(0.8, 'Lão dù sao cũng là người kết anh năm trăm năm trước duy nhất còn sống ở Triệu quốc; tu vi đã tới đỉnh Nguyên Anh trung kỳ, lúc nào cũng có thể vào hậu kỳ. Thêm năm trăm năm rèn ở vực ngoại chiến trường — hiện tại, lão ngồi vững ngôi đệ nhất nhân giới tu chân Triệu quốc.')])
shot('s25', dai=4.0, **TH(), nv=dict(p=PNd(nhin=[[0, [0, 40, -20]]], bieucam_co=dict(sad=0.5, surprised=0.3))), may=[cam('p', goc=-40, xa=0.75, cao=-0.1, fov=28)])
VUC = lambda: dict(boicanh='mong-canh', gio='dem', bc={}, hk=HOI)
shot('s26', dai=8.0, **VUC(), hu=[dict(loai='va-cham', vi=[-2 + i, 2 + (i % 2), -3], tu=2.0 + i * 0.8, co=1.0, mau=['do', 'vang', 'tim'][i % 3]) for i in range(6)] + [dict(loai='quang-do', vi=[0, 2, -4], r=3, tu=0, mau=[0, 0, 0])],
     nv={f'n{i}': dict(ma=['phac-nam-tu', 'ly-truong-lao', 'trung-nien-huyen-dao', 'tam-to', 'hac-y-nhan'][i % 5], hd=[dung([-3 + i * 1.5, 0], 0), di([-3 + i * 1.5, 0], [-1 + i * 0.5, -4], 0.8 + i * 0.2, 2.4 + i * 0.2), dict(hd='dung', vi=[200, 200], huong=0, t0=2.4 + i * 0.2)], bieucam_co=dict(sad=0.6)) for i in range(5)},
     may=[dict(t=0, vi=[0, 1.6, 5], nhin=[0, 1.6, -3], fov=58)],
     thoai=[dan(0.3, 'Đây là lần thứ hai lão tới đây. Lần đầu — năm trăm năm trước: toàn bộ Nguyên Anh Triệu quốc — hai mươi ba người — chịu áp lực của nước cấp bốn, cứng đầu bước vào vực ngoại chiến trường. Năm trăm năm sau — trở về chỉ mình lão.')])
shot('s27', dai=7.0, **VUC(), hu=[dict(loai='suong-den', nv='a', tu=3.0, an=3.8)], nv=dict(a=dict(ma='ly-truong-lao', hd=[dung([0.6, -0.4], -90)], mau=[0.8, 0.75, 0.6]), b=dict(ma='hac-y-nhan', hd=[dung([-0.6, -0.4], 90), tt([-0.6, -0.4], 90, t0=2.4, head=[-0.3, 0, 0], handR=[-0.3, 1.5, 0.5], fingR='palm')]),
     p=dict(ma='phac-nam-tu', hd=[dung([-3.5, 2.5], 120)], bieucam_co=dict(surprised=0.9, sad=0.8))), may=[dict(t=0, vi=[-4.6, 1.6, 4.4], nhin=[0, 1.2, -0.4], fov=50)],
     thoai=[dan(0.3, 'Năm trăm năm ấy, lão không biết mình sống sót thế nào: mỗi ngày mấy trận đại chiến, sống chết chỉ trong một khoảnh. Lão thấy vô số tu sĩ mạnh mẽ — có kẻ chỉ động ngón tay là giết được lão. Những Nguyên Anh khác của Triệu quốc — như một vị thuỷ tổ của Hằng Nhạc Phái — lão tận mắt thấy bị một tu sĩ trông rất bình thường nuốt cả da lẫn xương.')])
shot('s28', dai=6.0, **TH(), nv=dict(p=PNd(dung(PN, 150, 'sau'), dung(PN, 150, 'chap', t0=3.6), tt(PN, 150, t0=3.8, spine=[0.35, 0, 0], handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='om', fingL='om'), bieucam_co=dict(sad=0.4, angry=0.3))), may=[cam('p', goc=-20, xa=0.8, fov=28)],
     thoai=[dan(0.3, 'Càng thấy nhiều — lão càng sợ. Càng sợ — lão càng không cam: không cam cả đời mắc kẹt ở Nguyên Anh. Năm trăm năm vực ngoại cho lão biết — trên Nguyên Anh, ngoài Hoá Thần, còn có Anh biến.'), noi('pnt', 'p', None, 'Huyền Đạo Tông Phác Nam Tử — bái kiến sứ giả đại nhân.')])
HAI_T = lambda **k: dict(dict(p=PNd(dung(PN, 150, 'sau'), nhin=[[0, 'nv:sg']]), sg=SGd(nhin=[[0, 'nv:p']])), **k)
shot('s29', dai=5.0, **TH(), nv=dict(p=PNd(), sg=SGd(di([SG[0], SG[1] - 1.2], SG, 1.2, 2.6), dung(SG, -20, t0=2.6))), may=[dict(t=0, vi=[-4.5, 1.8, -6], nhin=[-0.8, 1.2, -13.5], fov=50)], chu=[dict(text='Lâm Dịch — giám sát sứ', kieu='goc', tu=2.6, den=4.8)],
     thoai=[noi('lds', 'sg', 0.2, 'Phác Nam Tử — ta với ngươi cũng coi như người quen cũ rồi, không cần câu nệ.', vong=True)])
TUI = [['tui', 'rightHand', dict(pos=[0, 0.03, 0.04])]]
shot('s30', dai=5.0, **TH(), nv=HAI_T(p=PNd(dung(PN, 150, 'sau'), tt(PN, 150, t0=0.4, handR=[-0.1, 1.2, 0.45], handL=[0.1, 1.2, 0.45], fingR='palm', fingL='palm', spine=[0.2, 0, 0]), cam=TUI, nhin=[[0, 'nv:sg']])), may=[cam('p', bo='nguc', goc=-40, xa=1.4, fov=32)],
     thoai=[noi('pnt', 'p', 0.3, 'Sứ giả đại nhân — đây là vật liệu tôi thu thập sau khi trở về; trong đó có mấy món ngài từng chỉ định.')])
shot('s31', dai=8.0, **TH(), nv=HAI_T(sg=SGd(dung(SG, -20), tt(SG, -20, t0=0.3, handR=[-0.1, 1.1, 0.2], fingR='cam'), dung(SG, -20, t0=1.2), bieucam_co=dict(happy=0.8), nhin=[[0, 'nv:p']]), p=PNd(dung(PN, 150, 'sau'), bieucam=[[6.0, dict(happy=0.9, surprised=0.4)]], nhin=[[0, 'nv:sg']])), may=[cam('sg', goc=20, xa=0.9, fov=30)],
     thoai=[noi('lds', 'sg', 0.5, 'Ha ha… Phác Nam Tử — ngươi là Nguyên Anh đầu tiên từ vực ngoại chiến trường đi về được — kể từ khi ta làm sứ giả ở Triệu quốc. Mọi tin tức về ngươi, ta đã báo lên tông phái ta. Trên truyền xuống một câu: ngươi mà trong trăm năm vào được Nguyên Anh hậu kỳ — thì phá lệ nhận ngươi làm ký danh đệ tử.')])
# ĐOẠN F — CÁC NGUYÊN ANH (chính đạo trái, ma đạo phải)
HO_V, NG_V = [3.2, -9.5], [4.2, -9.0]
NA = [('lao-gay-thien-dao', [6, -7], -140), ('de-tu-vo-phong', [5.4, -5.6], -140), ('trung-nien-mat-lanh', [7.0, -5.0], -140), (DNTT, [-5.4, -7.2], 140), ('trung-nien-huyen-dao', [-6.2, -5.8], 140), ('tam-to', [-4.4, -5.2], 140), (DHN, [8.4, -3.4], -120), ('ma-truong-lao', [-7.6, -4.2], 130)]
DAM = lambda **k: dict(dict(ho=dict(ma=THO, hd=[dung(HO_V, -150)]), ng=dict(ma=TNG, hd=[dung(NG_V, -150)]), **{f'a{i}': dict(ma=m, hd=[dung(v, h)]) for i, (m, v, h) in enumerate(NA)}), **k)
shot('s32', dai=5.0, **TH(), hu=[dict(loai='vet-sang', a=[40, 30, 20], b=[HO_V[0], 1, HO_V[1]], tu=0, den=0.8, mau='do2'), dict(loai='vet-sang', a=[44, 30, 24], b=[NG_V[0], 1, NG_V[1]], tu=0.1, den=0.9, mau='do2')],
     nv=HAI_T(ho=dict(ma=THO, hd=[dict(hd='dung', vi=[200, 200], huong=0), dung(HO_V, -150, t0=0.8), tt(HO_V, -150, t0=1.0, spine=[0.3, 0, 0], handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='om', fingL='om')], bieucam_co=dict(happy=0.3, angry=0.3)),
              ng=dict(ma=TNG, hd=[dict(hd='dung', vi=[200, 200], huong=0), dung(NG_V, -150, t0=0.9), tt(NG_V, -150, t0=2.8, spine=[0.25, 0, 0])], bieucam_co=dict(happy=0.5))), may=[dict(t=0, vi=[1.5, 1.7, -5.5], nhin=[3.6, 1.4, -9.2], fov=44)],
     thoai=[noi('tho', 'ho', 1.0, 'Hợp Hoan Tông Trần Hoan — bái kiến sứ giả đại nhân.'), noi('tng', 'ng', None, 'Hợp Hoan Tông Trần Nghiên — bái kiến sứ giả đại nhân.')])
shot('s33', dai=4.0, **TH(), nv=HAI_T(**DAM()), may=[cam('sg', goc=-30, xa=1.2, fov=32)], thoai=[dan(0.3, 'Trong mắt sứ giả — cả Triệu quốc, cũng chỉ có Phác Nam Tử là miễn cưỡng đủ tư cách để ông nói vài câu.')])
shot('s34', dai=4.6, **TH(), nv=HAI_T(**DAM()), may=[dict(t=0, vi=[-10, 3, 2], nhin=[0, 1.2, -8], fov=60, den=dict(vi=[10, 3, 2]))])
DT_T = [-1.4, -9.0]
shot('s35', dai=4.6, **TH(), nv=HAI_T(sg=SGd(dung(SG, -20), nhin=[[0.6, [-40, 10, 60]]], bieucam=[[0.6, dict(surprised=0.4)], [2.0, dict(happy=0.6)]]), **DAM()), may=[cam('sg', goc=-25, xa=0.75, fov=28)])
TAT = lambda **k: DAM(dt=dict(ma=DTT, hd=[dung(DT_T, 170, 'sau')]), **k)
# ĐOẠN G — MỞ THÔNG ĐẠO
M7, COT, HO, DAU, TAY, HC, TT_ = 0.6, 4.4, 5.0, 8.0, 14.0, 12.0, 20.0
shot('s36', dai=4.0, **TH(), nv=HAI_T(sg=SGd(dung(SG, -20), tt(SG, -20, t0=0.4, handR=[-0.2, 1.8, 0.3], handL=[0.2, 1.6, 0.3], fingR='chi', fingL='chi'), bieucam_co=dict(angry=0.4)), **TAT()), cham=[[0.6, 3.0, 0.5]], may=[cam('sg', bo='nguc', goc=-30, xa=1.6, cao=-0.3, fov=34)])
shot('s37', dai=7.0, **TH(mau7=0.4), nv=HAI_T(**TAT()), cham=[[0, 7, 0.55]], may=[dict(t=0, vi=[0, 4, 24], nhin=[0, 50, -20], fov=64)], am=dict(sfx=[['chuong-cao', 0.4 + i * 0.6, 0.3] for i in range(7)]))
shot('s38', dai=5.0, **TH(mau7=-9, cot=0.6, ho=2.4), nv=HAI_T(**TAT()), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[0, 6, 40], nhin=[0, 70, -20], fov=64, den=dict(nhin=[0, 120, -20]))], hk=dict(rung=[[0.6, 0.6]]), am=dict(sfx=[['go-duc', 0.6, 0.8, 4]]))
CAN = lambda **bc: TH(**dict(dict(cot=-9, ho=-9), **bc))
shot('s39', dai=5.0, **CAN(), nv={}, cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[0, 30, 60], nhin=[0, 150, -20], fov=70)], hk=dict(loc='saturate(0.85)'))
GIO = [dict(loai='cuon-gio', tam=[0, 0.5, -12], r=14, cao=3, tu=0.6, den=5), dict(loai='la-bay', vi=[0, 1, -9], r=10, tu=0.6, n=60)]
LUI = lambda i, m, v, h: dict(ma=m, hd=[dung(v, h), dict(hd='bi-day', vi=v, huong=h, den=[v[0] * 1.15, v[1] + 1.4], bay=0.8, t0=0.8 + i * 0.1), dung([v[0] * 1.15, v[1] + 1.4], h, t0=1.8 + i * 0.1)])
shot('s40', dai=5.0, **CAN(), hu=GIO, nv=dict(HAI_T(dt=dict(ma=DTT, hd=[dung(DT_T, 170, 'sau')])), **{f'a{i}': LUI(i, m, v, h) for i, (m, v, h) in enumerate(NA) if m not in (DNTT, 'lao-gay-thien-dao')}, d0=dict(ma=DNTT, hd=[dung([-5.4, -7.2], 140)]), d1=dict(ma='lao-gay-thien-dao', hd=[dung([6, -7], -140)])),
     cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[0, 2.4, 6], nhin=[0, 1.4, -8], fov=62)], hk=dict(rung=[[0.6, 0.6]]), am=dict(sfx=[['gio-manh', 0.4, 0.7, 4.4]]))
BON = dict(p=PNd(dung(PN, 150, 'sau')), dt=dict(ma=DTT, hd=[dung(DT_T, 170, 'sau')]), d0=dict(ma=DNTT, hd=[dung([-5.4, -7.2], 140)]), d1=dict(ma='lao-gay-thien-dao', hd=[dung([6, -7], -140)]))
shot('s41', dai=5.0, **CAN(), hu=GIO, nv=dict(BON), may=[dict(t=0, vi=[-8, 1.6, -2], nhin=[-3, 1.4, -8], fov=50, den=dict(vi=[8, 1.6, -2], nhin=[3, 1.4, -8]))],
     chu=[dict(text='Phác Nam Tử · Dạ Tự Tại · đạo nhân tóc trắng (Phiêu Miểu Tông) · lão gầy (Thiên Đạo Môn)', kieu='goc', tu=0.6, den=4.6)])
shot('s42', dai=4.6, **CAN(), nv=dict(BON, sg=SGd(bay([[0, SG[0], 0, SG[1]], [1.6, SG[0], 6, SG[1] + 2]], lech=-20), tt([SG[0], SG[1] + 2], -20, t0=1.6, cao=6, spine=[0.2, 0, 0], head=[-0.4, 0, 0], handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='om', fingL='om'), bieucam_co=dict(sad=0.2, angry=0.2))),
     may=[dict(t=0, vi=[-4, 2, -4], nhin=dict(nv='sg', bo='nguc'), fov=48)], thoai=[noi('lds', 'sg', 1.8, 'Giám sát sứ tu chân quốc cấp ba — Lâm Dịch — cung nghênh sứ giả liên minh giá lâm!', to=1.1)])
SG_TREN = lambda: SGd(tt([SG[0], SG[1] + 2], -20, cao=6, spine=[0.2, 0, 0], head=[-0.4, 0, 0]))
shot('s43', dai=5.0, **CAN(dau=[0.4, 99]), nv=dict(BON, sg=SG_TREN()), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[0, 4, 30], nhin=[0, 140, -20], fov=68)], hk=dict(rung=[[0.6, 0.8]], va=[[1.4, 0.15]]), am=dict(sfx=[['gio-manh', 0.4, 0.7, 4.4], ['gam', 1.4, 0.8]]))
NGUC = lambda v: dict(loai='loe-diem', vi=[v[0], 1.3, v[1]], tu=0.4, mau='trang', co=0.15)
shot('s44', dai=5.0, **CAN(dau=[-9, 99]), hu=[NGUC(PN), NGUC(DT_T), NGUC([-5.4, -7.2]), NGUC([6, -7])], nv={k: dict(v, bieucam_co=dict(sad=0.8, surprised=0.8), nhin=[[0, [0, 140, -8]]]) for k, v in BON.items()}, may=[dict(t=0, vi=[0, 1.0, 0], nhin=[0, 2.4, -10], fov=64)], hk=dict(rung=[[0, 5]]),
     thoai=[dan(0.4, 'Không ai nghi ngờ: chỉ cần đối phương nhìn thêm một lát — nguyên anh trong người họ sẽ không chịu nổi uy áp mà tự nổ.')])
shot('s45', dai=6.0, **CAN(dau=[-9, 99]), nv=dict(p=PNd(dung(PN, 150, 'sau'), khong_chop=True, mau=[0.85, 0.85, 0.85], bieucam_co=dict(surprised=0.6, sad=0.7), nhin=[[0, [0, 140, -8]]])), may=[cam('p', goc=-30, xa=0.75, fov=28)], chu=[dict(text='Cự Ma tộc', kieu='goc', tu=3.0, den=5.6)],
     thoai=[noi('pnt', 'p', 0.3, 'Hình dạng này ta quá quen… là cao thủ Cự Ma tộc ở vực ngoại chiến trường — tộc này chỉ dựa vào nuốt người khác mà tăng tu vi. Vị thuỷ tổ Hằng Nhạc năm ấy — chính là bị một cao thủ Cự Ma tộc chưa lộ bản thể… nuốt mất.', nghi=True)])
# ĐOẠN H — LỆNH BÀI, HẠT CHÂU
DAUc = CAN(dau=[-9, 99])
shot('s46', dai=8.0, **DAUc, nv=dict(BON, sg=SG_TREN()), may=[dict(t=0, vi=[0, 40, 30], nhin=[0, 140, -12], fov=58)], hk=dict(rung=[[0.4, 7]]),
     thoai=[noi('cmt', None, 0.4, 'Cái chỗ rách nát này linh khí nhạt thếch! Nếu không vì cái minh ước chó má kia hạn chế — lão tử một hơi là hút cạn linh khí cái nước nhỏ này……', to=1.2)])
shot('s47', dai=9.0, **DAUc, nv=dict(BON, sg=SG_TREN()), may=[dict(t=0, vi=[-3, 2, 4], nhin=[0, 80, -14], fov=66)], chu=[dict(text='năm tháng · mười vạn dặm · 58 độ bắc giao · 7 lệnh bài — vỡ ít nhất 4 — tối đa 3 phái', kieu='goc', tu=4.0, den=8.6)],
     thoai=[noi('cmt', None, 0.3, 'Các ngươi nghe cho rõ: năm tháng nữa mở thông đạo tới vực ngoại chiến trường. Triệu quốc các ngươi phụ trách dọn dẹp mười vạn dặm chiến trường ở vị trí năm mươi tám độ bắc giao. Đây có bảy lệnh bài — quy củ như cũ: bảy lệnh bài phải vỡ ít nhất bốn; năm tháng sau chỉ được tối đa ba môn phái vào vực ngoại chiến trường. Nếu lúc ấy lệnh bài quá ba — huỷ tư cách dọn dẹp của Triệu quốc!', to=1.15)])
LB = [dict(loai='vet-sang', a=[0, 130, -10], b=[(i - 3) * 1.6, 0.2, -11], tu=0.5 + i * 0.25, mau='trang') for i in range(7)] + [dict(loai='vat', ten='lenh-bai', vi=[(i - 3) * 1.6, 0.05, -11], co=2.0, tu=0.6 + i * 0.25) for i in range(7)]
shot('s48', dai=4.0, **DAUc, hu=LB, nv=dict(BON), cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[0, 3.5, -4], nhin=[0, 0.4, -11], fov=54)], hk=dict(va=[[0.5 + i * 0.25, 0.06] for i in range(7)]), am=dict(sfx=[['tach', 0.5 + i * 0.25, 0.4] for i in range(7)]))
LB_DAT = [dict(loai='vat', ten='lenh-bai', vi=[(i - 3) * 1.6, 0.05, -11], co=2.0) for i in range(7)]
shot('s49', dai=3.0, **CAN(dau=[-9, 0.6]), hu=LB_DAT, nv=dict(BON), may=[dict(t=0, vi=[0, 4, 30], nhin=[0, 140, -20], fov=68)])
S[-1]['bc']['dau'] = [-9, 0.8]
S.append(dict(S[-1], ma='s49b', dai=1.0)); S[-1]['bc'] = dict(S[-2]['bc'], dau=[-0.6, 99])
shot('s50', dai=9.0, **DAUc, hu=LB_DAT, nv=dict(BON, sg=SG_TREN()), may=[dict(t=0, vi=[0, 40, 30], nhin=[0, 140, -12], fov=58)], hk=dict(rung=[[0.4, 8]]),
     thoai=[noi('cmt', None, 0.3, 'Trong vực ngoại chiến trường mà phát hiện một hạt châu thế này — lập tức nộp lên! Người nộp được tặng một pháp bảo cấp Anh biến; môn phái được tặng mười cỗ thi luyện tu vi ngang Hoá Thần; tu chân quốc sở tại được thăng một cấp. Nhưng kẻ nào dám giữ làm của riêng — cả nước ấy bị giết sạch! Lâm Dịch — đây là tin cao tầng liên minh các nước cùng phát, mấy hôm nữa ngươi sẽ nhận được.', to=1.15)])
shot('s51', dai=5.0, **CAN(dau=[-9, 99], hinh_chau=[0.6, 99]), nv={}, cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[0, 60, 60], nhin=[0, 105, 0], fov=56, den=dict(fov=46))], am=dict(sfx=[['huyen-ao', 0.6, 0.5, 3.6]]))
shot('s52', dai=4.0, **HB(dong=-3, khi=-3), nv=dict(vl=TOA(bieucam_co=dict(blink=1))), may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=10, xa=0.35), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0.08]), fov=30)], hk=VA(loc='sepia(0.3) brightness(0.9)'),
     thoai=[dan(0.3, 'Nếu Vương Lâm ở đây — ắt nhận ra ngay: hạt châu ấy — đang nằm trước ngực cậu.')])
shot('s53', dai=5.0, **CAN(dau=[-9, 99], tay=0.6), nv=dict(BON), cham=[[0.4, 3.6, 0.5]], may=[dict(t=0, vi=[0, 20, 60], nhin=[0, 110, -20], fov=64)], hk=dict(rung=[[0.6, 1.2]], va=[[1.8, 0.2]]), am=dict(sfx=[['gam', 0.6, 0.8], ['go-duc', 1.8, 0.8, 2]]),
     thoai=[noi('cmt', None, 0.8, 'Lâm Dịch — pháp khí bảy sắc này, lão tử lấy! Lão tử không thể đi không một chuyến!', to=1.2)])
shot('s54', dai=5.0, **CAN(dau=[-9, 99], tay=-3, tat=1.4), nv=dict(BON), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[0, 8, 40], nhin=[0, 80, -20], fov=66)], hk=dict(rung=[[0.4, 1.0]], va=[[1.4, 0.2]]), am=dict(sfx=[['no', 1.4, 0.8]]))
# ĐOẠN I — TAN (trời trở lại)
SAU = lambda **bc: dict(boicanh='thong-thien', gio='sang', bc=bc)
shot('s55', dai=6.0, **SAU(), hu=LB_DAT, nv=dict(BON, sg=SGd(bay([[0, SG[0], 6, SG[1] + 2], [1.4, SG[0], 0, SG[1] - 1.2]], lech=180), dict(hd='dung', vi=[200, 200], huong=0, t0=1.6), bieucam_co=dict(angry=0.5))), may=[dict(t=0, vi=[0, 2, -2], nhin=[0, 3, -15], fov=54)],
     thoai=[noi('lds', None, 1.6, 'Quy củ cũ — Kết Đan, Nguyên Anh không được ra tay. Các tông môn phái Trúc Cơ ra — bọn chúng mới là chủ lực tranh đoạt lệnh bài. Về cả đi — ba ngày sau, đại chiến bắt đầu.', vong=True)])
NHAT = lambda i, m, v: dict(ma=m, hd=[dung(v, 0), di(v, [(i - 3) * 1.6, -10.3], 0.4, 1.6), tt([(i - 3) * 1.6, -10.3], 180, t0=1.6, spine=[0.6, 0, 0], handR=[-0.05, 0.3, 0.4], fingR='cam'), dung([(i - 3) * 1.6, -10.3], 180, t0=2.4)])
BAY7 = [('lao-gay-thien-dao', [6, -7]), (TNG, [4.2, -9.0]), ('de-tu-vo-phong', [5.4, -5.6]), (DNTT, [-5.4, -7.2]), ('trung-nien-huyen-dao', [-6.2, -5.8]), ('tam-to', [-4.4, -5.2]), (PNT, PN)]
shot('s56', dai=5.0, **SAU(), hu=[dict(l, den=1.6 + 0.0) for l in LB_DAT], nv={f'a{i}': NHAT(i, m, v) for i, (m, v) in enumerate(BAY7)}, may=[dict(t=0, vi=[0, 4, -2], nhin=[0, 0.6, -10], fov=60)])
shot('s57', dai=4.6, **SAU(), hu=[dict(loai='vet-sang', a=[-3 + i, 2, -10], b=[-120 + i * 4, 40, 60], tu=0.4 + i * 0.15, mau='trang') for i in range(3)], nv={}, may=[dict(t=0, vi=[0, 8, 10], nhin=[-40, 20, 30], fov=62)])
shot('s58', dai=5.0, **SAU(), nv=dict(g=dict(ma='lao-gay-thien-dao', hd=[dung([6, -7], 160)], bieucam_co=dict(angry=0.5, happy=0.2)), a=dict(ma=TNG, hd=[dung([4.2, -5.6], -20)]), b=dict(ma=THO, hd=[dung([7.6, -5.4], -40)]), c=dict(ma='de-tu-vo-phong', hd=[dung([5.2, -4.4], -10)])),
     may=[dict(cam('g', goc=-25, xa=0.8, fov=28), den=dict(fov=25))], hk=dict(fade_ra=0.5), chu=[dict(text='Tập sau: Thạch châu', kieu='giua', tu=3.8, den=5.0)],
     thoai=[noi('lgt', 'g', 0.4, 'Chư vị đạo hữu — tới chỗ lão phu ngồi một lát — thế nào?')])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-49', tieu_de='Tiên Nghịch — Tập 49: Biến lớn', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
