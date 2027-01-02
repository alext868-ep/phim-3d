# Sinh shot Tập 38 "Đoạt cơ" (Chương 81–82) theo kich-ban/tap-38.md. Chạy: python shot/tap-38/_viet.py
# Bối cảnh: 'trong-nha' (phòng khách điếm) · 'cho-huyen' cong (phố hội; khách điếm = nhà (4,·,9) mặt về −z; cổng x=20; máy đặt phía +z nhìn −z → +x là PHẢI: VL chạy trái→phải)
#   · 'quan-dao' hoàng hôn (ngoài thành, cự kiếm) · 'tren-may' · 'hoang-mac' (MỚI) · 'man-hoang' (MỚI; ngoai=True: bìa rừng nhìn từ cát)
# Hiệu ứng mới: 'cu-kiem' (cự kiếm Nguyên Anh + lôi cầu tím + biển điện), 'day-lam' (lam tuyến đằng). Tinh thể lam thuấn di = gan-xanh màu lam toàn thân.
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
def bay(duong, lech=90, **k): return dict(hd='dung-kiem', duong=duong, lech=lech, **k)
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
def dl(at, text, nv='dl', **k): return noi('dl', nv, at, text, **k)
VL4, HZ, DL, DGA, CSS, DDG, TS, HYN = 'vuong-lam-24t-toc-dai', 'truong-ho-28t', 'dang-le', 'dang-giap-at', 'chu-sap-sach', 'de-tu-dang-gia', 'tieu-su', 'hac-y-nhan'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
THANH = lambda gio='sang': dict(boicanh='cho-huyen', gio=gio, bc=dict(cong=True))
VLv = lambda *hd, **k: dict(dict(ma=VL4, hd=list(hd), cam=CHAU_CO), **k)
HOLO = [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.03])]]
GIAP = [1.0, 0.86, 0.45]   # nội giáp vàng (tô màu cả người sau khi áo hoá tro)
DLd = lambda *hd, **k: dict(dict(ma=DL, hd=list(hd), bieucam_co=dict(angry=0.3, happy=0.3)), **k)
TOI_TIM = dict(loc='brightness(0.6) saturate(1.3) hue-rotate(25deg)')

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='trong-nha', gio='sang', bc={'cuaSang': '#f0d8a8', 'den': False, 'tuongTruoc': True}, nv=dict(vl=dict(ma=VL4, hd=[dict(hd='toa-thien', vi=[0.3, 0.3], huong=0, p=dict(handL=[0.1, 1.05, 0.38], fingL='cam', head=[0.35, 0, 0]))], cam=CHAU_CO + [['vo-kiem', 'leftHand', dict(pos=[0, 0, 0.05], scale=1.2)]])),
     may=[dict(t=0, vi=[0.9, 1.35, 1.1], nhin=[0.3, 1.05, 0.68], fov=32)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm huyết luyện thành công phi kiếm của Bạch Triển. Còn chiếc vỏ kiếm — càng nhìn, sát ý càng nặng.')])
shot('s02', dai=2.6, **THANH(), may=[dict(t=0, vi=[0, 1.5, 10], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 38: Đoạt cơ', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — VỎ KIẾM, GIAO DỊCH HỘI
shot('s03', dai=5.0, boicanh='mong-canh', gio='sang', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='vat', ten='kiem-tien', vi=[0, 1.6, -2], rot=[0, 0, 1.57], co=4), dict(loai='hat-linh', tam=[0, 1.6, -2], r=1.6, cao=0.8, n=60, mau='tim')], nv={}, cham=[[0, 5, 0.6]],
     may=[dict(t=0, vi=[0, 1.6, 1.0], nhin=[0, 1.6, -2], fov=42, den=dict(vi=[0, 1.6, 0.4]))], hk=dict(loc='brightness(1.5) saturate(0.3)', fade_ra=0.6))
PHO = [dict(ma=[TS, HYN, 'dan-lang-1', 'dan-lang-2', 'dan-lang-4'][i % 5], mau=[None, [0.5, 0.45, 0.4], None, None, None][i % 5], hd=[di([-14 + i * 2.1, (i % 3 - 1) * 1.2], [-11 + i * 2.1, (i % 3 - 1) * 1.2], 0, 5)]) for i in range(12)]
shot('s04', dai=4.0, **THANH(), nv={f'p{i}': d for i, d in enumerate(PHO)}, may=[dict(t=0, vi=[-10, 2.6, 8], nhin=[-6, 1.2, 0], fov=52, den=dict(nhin=[0, 1.2, 0]))], thoai=[dan(0.3, 'Ba ngày sau — Đằng gia thành náo nhiệt phi thường.')])
shot('s05', dai=3.6, **THANH(), nv=dict(vl=VLv(dung([-6, 1.0], 90)), hz=dict(ma=HZ, hd=[tt([-5, 1.0], -90, handR=[-0.1, 0.9, 0.2], fingR='palm'), di([-5, 1.0], [2, 1.6], 1.6, 3.6)], bieucam_co=dict(happy=0.6))), may=[dict(t=0, vi=[-5.5, 1.6, 4.0], nhin=[-5.5, 1.4, 1.0], fov=42)],
     thoai=[dan(0.3, 'Trương Hổ đi bán củ nhân sâm; bàn với Vương Lâm xong, một mình rời đi.')])
shot('s06', dai=3.6, **THANH(), nv=dict(vl=VLv(tt([-11, -1.8], 180, handR=[-0.1, 1.0, 0.35], fingR='cam'), tt([-11, -1.8], 180, t0=1.8), di([-11, -1.8], [-7, -1.8], 2.2, 3.6))), may=[dict(t=0, vi=[-9.5, 1.6, 0.8], nhin=[-11, 1.1, -2.4], fov=42)],
     thoai=[dan(0.3, 'Vài món khiến cậu động lòng — nhưng giá quá cao. Túi tiền eo hẹp, chỉ đành đi qua.')])
SAP = [-6, -3.2]; CSS_V = [-6.2, -3.9]
SACH = [dict(loai='vat', ten='sach', vi=[-5.7, 0.9, -3.0], co=1.2), dict(loai='vat', ten='ngoc-phu', vi=[-6.4, 0.9, -3.1]), dict(loai='vat', ten='kiem-bac', vi=[-6.1, 0.9, -3.3], rot=[0, 0.3, 1.57])]
CSSd = lambda **k: dict(dict(ma=CSS, hd=[dict(hd='ngoi-bet', vi=CSS_V, huong=0)], bieucam_co=dict(relaxed=0.5)), **k)
shot('s07', dai=4.0, **THANH(), hu=SACH, nv=dict(vl=VLv(dung([-5.9, -2.2], 180)), css=CSSd()), may=[dict(t=0, vi=[-5.6, 1.5, -1.6], nhin=[-5.8, 0.9, -3.0], fov=36)], chu=[dict(text='Cơ sở trận pháp nghiên cứu tâm đắc', kieu='goc', tu=1.0, den=3.8)])
shot('s08', dai=3.6, **THANH(), nv=dict(vl=VLv(tt([-5.9, -2.2], 180, handR=[-0.1, 1.1, 0.35], handL=[0.1, 1.1, 0.35], fingR='cam', fingL='cam', head=[0.35, 0, 0]), cam=CHAU_CO + [['sach', 'rightHand', dict(pos=[0, 0.02, 0.04])]]), css=CSSd()), may=[cam(bo='tayP', goc=-30, xa=0.9, fov=32)],
     thoai=[vl4(0.3, 'Trận pháp?', to=0.85)])
shot('s09', dai=3.0, **THANH(), hu=SACH[1:], nv=dict(css=CSSd(bieucam=[[0.4, dict(relaxed=0.3, angry=0.2)]])), may=[cam('css', goc=-20, xa=0.9, fov=30)], thoai=[noi('css', 'css', 0.4, 'Mười khối trung phẩm linh thạch. Không mua thì đừng động lung tung.')])
shot('s10', dai=4.0, **THANH(), hu=SACH[1:] + [dict(loai='vat', ten='linh-thach', vi=[-5.9 + i * 0.08, 0.03, -2.6], co=1.2) for i in range(5)], nv=dict(vl=VLv(tt([-5.9, -2.2], 180, spine=[0.5, 0, 0], handR=[-0.1, 0.5, 0.4], fingR='palm'), dung([-5.9, -2.2], 90, t0=2.4, tu_huong=180, xoay=0.5), cam=CHAU_CO + [['sach', 'leftHand', dict(pos=[0, 0.02, 0.04])]]), css=CSSd()),
     may=[dict(t=0, vi=[-4.4, 1.5, -1.2], nhin=[-5.9, 0.8, -2.6], fov=42)], thoai=[dan(0.4, 'Mười khối trung phẩm linh thạch — là toàn bộ gia tài của cậu lúc này.')])
THIET = [dict(loai='vat', ten='tang-da', vi=[4, 0.9, 3.2], co=0.4), dict(loai='vat', ten='day', vi=[3.6, 0.92, 3.0])]
shot('s11', dai=4.6, **THANH(), hu=THIET, nv=dict(vl=VLv(di([0, 1.6], [3.6, 2.0], 0, 2.4), dung([3.6, 2.0], 0, t0=2.4)), b=dict(ma=TS, hd=[tt([4.2, 3.9], 180, handR=[-0.1, 1.5, 0.4], fingR='chi')], bieucam_co=dict(happy=0.6)), c=dict(ma=HYN, hd=[dung([2.6, 2.4], 40)], bieucam_co=dict(surprised=0.6))),
     may=[dict(t=0, vi=[2.0, 2.0, -1.0], nhin=[4, 1.0, 3.0], fov=46, den=dict(vi=[3.0, 1.8, -0.6]))], thoai=[dan(0.5, 'Có một khối thiết mộc — giá đã đẩy lên tới trời.')])
# ĐOẠN C — KHÁCH ĐIẾM IM (nhà (4,·,9), cửa mặt về −z ở (4,·,7.4))
KD = [4, 9]; CUA_KD = [4, 7.3]
shot('s12', dai=3.6, **THANH('chang-vang'), nv=dict(vl=VLv(di([2, 2], [4, 5.4], 0, 2.2), dung([4, 5.4], 0, t0=2.2), bieucam=[[2.4, dict(surprised=0.3)]])), may=[dict(t=0, vi=[7, 1.6, 3], nhin=[4, 1.5, 6], fov=44)])
shot('s13', dai=4.0, **THANH('chang-vang'), nv=dict(vl=VLv(dung([4, 5.4], 0))), may=[dict(t=0, vi=[1.6, 2.0, 3.6], nhin=[4, 2.0, 9], fov=46)], am=dict(nen=[['gio', 0.3]]))
SUONG = [dict(loai='hoi-nuoc', vi=[4, 0, 9], r=5, tu=0), dict(loai='man-sang', vi=[4, 0, 9], r=5.5, tu=-5, mau=0x9aa0b0)]
shot('s14', dai=4.0, **THANH('chang-vang'), hu=SUONG + [dict(loai='than-thuc', vi=[4, 1.4, 5.4], r=4, tu=0.5)], nv=dict(vl=VLv(dung([4, 5.4], 0), bieucam=[[1.6, dict(surprised=0.5, angry=0.3)]])), may=[dict(t=0, vi=[0.5, 3.0, 2.0], nhin=[4, 2.2, 8.5], fov=50)])
shot('s15', dai=3.0, **THANH('chang-vang'), hu=SUONG + [dict(loai='hao-quang', nv='vl', tu=0.3, mau='xam')], nv=dict(vl=VLv(dung([4, 5.4], 0), bay([[0.4, 4, 0, 5.4], [1.4, 16, 2.5, 3], [3, 17, 2.5, 3]], lech=60))), cham=[[0.4, 2.2, 0.5]], may=[dict(t=0, vi=[6, 2.0, -4], nhin=[8, 1.8, 4], fov=58)], hk=dict(va=[[0.4, 0.15]]), am=dict(sfx=[['vut-nhanh', 0.4, 0.6]]))
shot('s16', dai=3.0, **THANH('chang-vang'), hu=SUONG, nv={}, may=[dict(t=0, vi=[4, 1.6, 4.4], nhin=[4, 1.5, 7.4], fov=40)], thoai=[dl(0.4, 'Ồ? Phản ứng cũng nhanh đấy.', nv=None)])
shot('s17', dai=5.0, **THANH('chang-vang'), hu=SUONG, nv=dict(dl=DLd(di([4, 8.2], [4, 6.6], 0, 1.6), dung([4, 6.6], 160, t0=1.6))), may=[dict(t=0, vi=[3.4, 1.4, 4.2], nhin=[4, 1.5, 7.0], fov=40)], chu=[dict(text='Đằng Lệ — thiếu chủ Đằng gia', kieu='goc', tu=1.6, den=4.6)])
DL_C = [4, 6.6]
shot('s18', dai=5.0, **THANH('chang-vang'), hu=SUONG, nv=dict(dl=DLd(dung(DL_C, 110), nhin=[[0, [16, 2.5, 3]]], bieucam_co=dict(happy=0.5, angry=0.4))), may=[cam('dl', goc=-25, xa=0.9, fov=28)],
     thoai=[dl(0.3, 'Đằng Giáp, Đằng Ất — hai ngươi ở đây chờ Trương Hổ về. Phế tu vi hắn, đưa vào đại lao. Ta đi bắt thằng nhóc lanh lợi kia về.')])
HAI_LAO = lambda t0=None: {f'g{i}': dict(ma=DGA, hd=[dung([DL_C[0] - 0.8 + i * 1.6, DL_C[1] - 1.0], 0)], bieucam_co=dict(sad=0.3)) for i in range(2)}
shot('s19', dai=4.0, **THANH('chang-vang'), hu=SUONG + [dict(loai='hat-linh', tam=[DL_C[0] - 0.8 + i * 1.6, 1.0, DL_C[1] - 1.0], r=0.5, cao=1.6, n=40, mau='xam2') for i in range(2)],
     nv=dict(dl=DLd(dung(DL_C, 180)), **HAI_LAO()), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[4, 1.6, 2.6], nhin=[4, 1.4, 5.8], fov=44)], hk=dict(fade_vao=0.3))
shot('s20', dai=5.0, **THANH('chang-vang'), hu=SUONG, nv=dict(dl=DLd(dung(DL_C, 180)), **HAI_LAO()), may=[cam('g0', goc=-25, xa=1.0, fov=30)],
     thoai=[noi('dga', 'g0', 0.3, 'Thiếu chủ — hai người này dù sao đang ở trong thành Đằng gia. Làm thế vốn đã phá quy củ lão thái gia lập ra. Nếu lão thái gia hỏi tới……')])
shot('s21', dai=5.6, **THANH('chang-vang'), hu=SUONG, nv=dict(dl=DLd(dung(DL_C, 110), nhin=[[0, [16, 2.5, 3]]], bieucam_co=dict(angry=0.6))), may=[cam('dl', goc=20, xa=0.8, fov=28)],
     thoai=[dl(0.3, 'Nếu thái gia gia ta hỏi — cứ nói thật: Trương Hổ cấu kết người ngoài giết hại ân sư, làm chuyện đại nghịch bất đạo thế này — ta há tha cho hai đứa chúng?')])
shot('s22', dai=3.0, **THANH('chang-vang'), hu=SUONG, nv=dict(dl=DLd(dung(DL_C, 110), bay([[0.4, DL_C[0], 0, DL_C[1]], [2.0, 14, 8, 4]], lech=60)), **HAI_LAO()), may=[dict(t=0, vi=[4, 1.6, 2.6], nhin=[4, 2.4, 6.5], fov=50, den=dict(nhin=[8, 5, 5]))], am=dict(sfx=[['vut', 0.5, 0.5]]))
# ĐOẠN D — PHÁ CỔNG (hoàng hôn)
HH = THANH('hoang-hon')
shot('s23', dai=3.6, **HH, nv=dict(vl=VLv(bay([[0, 8, 4, 2], [3.6, 17, 3.6, 0.4]], lech=60)), **{f'c{i}': dict(ma=DDG, hd=[bay([[0.8, 20, 3.4, -4 + i * 2.6], [2.2, 20.5, 4.0, -3 + i * 2]], lech=-90)]) for i in range(4)}), may=[dict(t=0, vi=[10, 3.0, 10], nhin=[14, 3.5, 1], fov=52, den=dict(nhin=[18, 3.6, 0.5]))],
     thoai=[noi('ddg', 'c1', 1.6, 'Trong Đằng gia thành cấm bay — đạo hữu dừng bước!', to=1.2)])
VL_UONG = lambda vi, t0=0.3: [tt(vi, 90, cao=3.6, t0=0, handR=[-0.1, 1.0, 0.2], fingR='cam'), tt(vi, 90, cao=3.6, t0=t0 + 0.3, handR=[-0.05, 1.5, 0.15], fingR='cam', head=[-0.3, 0, 0])]
shot('s24', dai=4.0, **HH, nv=dict(vl=VLv(*VL_UONG([17, 0.4]), cam=CHAU_CO + HOLO, bieucam=[[1.2, dict(aa=0.6)], [2.6, dict(angry=0.6)]])), cham=[[0.6, 2.8, 0.5]], may=[cam(goc=-30, xa=0.9, fov=30)])
VUOT = [[0, 17, 3.6, 0.4], [0.6, 19.5, 3.8, 0.3], [1.4, 30, 4.4, 0], [3, 40, 5, 0]]
shot('s25', dai=3.0, **HH, hu=[dict(loai='vet-sang', a=[17, 4.6, 0.4], b=[45, 6, 0], tu=0.2, mau='lam2')], nv=dict(vl=VLv(bay(VUOT, lech=90)), **{f'c{i}': dict(ma=DDG, hd=[dung([20.5, -3 + i * 2], -90, cao=3.6)]) for i in range(4)}), cham=[[0.4, 2.0, 0.5]], may=[dict(t=0, vi=[16, 4.4, 9], nhin=[22, 4, 0], fov=54)], hk=dict(va=[[0.4, 0.15]]), am=dict(sfx=[['vut-nhanh', 0.3, 0.6]]))
shot('s26', dai=3.6, **HH, nv=dict(vl=VLv(bay([[0, 19, 3.8, 0.3], [3.6, 23, 4, 0]], lech=90), tt([21, 0.2], 90, t0=0.6, cao=3.8, handR=[-0.5, 1.5, 0.4], fingR='palm')), **{f'c{i}': dict(ma=DDG, hd=[dung([20.5, -3 + i * 2], -90, cao=3.6), dict(hd='bi-day', t0=0.8 + i * 0.1, vi=[20.5, -3 + i * 2], huong=-90, den=[18 - i, -6 + i * 4], bay=1.2, cao=1.2, nen=3.6)]) for i in range(4)}),
     cham=[[0.6, 2.8, 0.5]], may=[dict(t=0, vi=[20, 4.5, 9], nhin=[20.5, 3.8, 0], fov=54)], am=dict(sfx=[['vut', 0.8, 0.5]]))
S[-1]['nv']['vl']['hd'] = [bay([[0, 19, 3.8, 0.3], [0.6, 20.8, 3.9, 0.2], [2.4, 20.8, 3.9, 0.2], [3.6, 26, 4, 0]], lech=90, p=dict(handR=[-0.5, 1.5, 0.4], fingR='palm'))]
DDG_BAY = lambda t0=0, x0=14, x1=40, n=14, dai=4.6: {f'd{i}': dict(ma=DDG, hd=[bay([[t0, x0 - (i % 5) * 1.6, 4 + (i % 4) * 0.8, (i // 5) * 1.6 - 2], [t0 + dai, x1 - (i % 5) * 1.6, 5 + (i % 4) * 0.8, (i // 5) * 1.6 - 2]], lech=90)]) for i in range(n)}
DOM = [dict(loai='vet-sang', a=[10 - i * 2, 6 + (i % 4), -6 + i], b=[50, 7 + (i % 3), -4 + i], tu=0.2 + i * 0.15, mau=['vang', 'lam2', 'trang'][i % 3]) for i in range(10)]
shot('s27', dai=4.6, **HH, hu=DOM, nv=dict(DDG_BAY(), vl=VLv(bay([[0, 30, 4.4, 0], [4.6, 60, 5, 0]], lech=90))), may=[dict(t=0, vi=[22, 3, 14], nhin=[34, 5, 0], fov=60, den=dict(nhin=[44, 5, 0]))])
shot('s28', dai=5.0, boicanh='tren-may', gio='hoang-hon', nv=dict(vl=VLv(bay([[0, -2, 4, 0], [5, 2, 4, 0]], lech=90), bieucam_co=dict(angry=0.3, sad=0.3))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[noi('vl4', 'vl', 0.3, 'Đến giờ ta vẫn không hiểu trong khách điếm đã xảy ra chuyện gì… Rõ ràng có người chờ sẵn ta về. Nếu không quyết đoán chạy ngay — e là lành ít dữ nhiều. Trương Hổ… giờ ta tự thân khó giữ — mong ngươi tự cầu phúc vậy.', nghi=True)])
# ĐOẠN E — CỰ KIẾM NGUYÊN ANH (ngoài thành: quan-dao hoàng hôn; VL chạy về +x)
QD = dict(boicanh='quan-dao', gio='hoang-hon', bc={})
shot('s29', dai=3.6, **QD, hu=[dict(loai='vet-sang', a=[-60, 20, 0], b=[-5, 8, 0], tu=0.6, mau='trang')] + DOM[:5], nv=dict(DDG_BAY(0, -20, -4, 8, 3.6), vl=VLv(bay([[0, 0, 5, 0], [3.6, 14, 5, 0]], lech=90))), may=[dict(t=0, vi=[-6, 3, 20], nhin=[-6, 6, 0], fov=60)])
shot('s30', dai=2.6, boicanh='tren-may', gio='hoang-hon', nv=dict(dl=DLd(bay([[0, -2, 4, 0], [2.6, 0, 4, 0]], lech=90, p=dict(handR=[-0.3, 1.7, 0.4], fingR='cam')), cam=[['kiem-tien', 'rightHand', dict(pos=[0, 0, 0.05])]], bieucam_co=dict(angry=0.8))), may=[cam('dl', goc=-30, xa=1.2, fov=32)], am=dict(sfx=[['vut', 0.8, 0.6]]))
CK = lambda **k: dict({'loai': 'cu-kiem', 'vi': [14, 44, -10], 'dai': 60, 'tu': 0, 'dich': [20, 0], 'bien': 30}, **k)
shot('s31', dai=5.0, **QD, hu=[CK(tu=0.6)], nv=dict(vl=VLv(bay([[0, 18, 5, 0], [5, 24, 5, 0]], lech=90))), cham=[[0.6, 4.2, 0.5]], may=[dict(t=0, vi=[-6, 5, 26], nhin=[14, 34, -8], fov=66, den=dict(vi=[-12, 5, 34], fov=72))], hk=dict(TOI_TIM), am=dict(sfx=[['no', 1.0, 0.5], ['no', 2.4, 0.5], ['gio-manh', 0.6, 0.5, 4]]))
shot('s32', dai=3.0, **QD, hu=[CK(tu=-5)], nv=dict(vl=VLv(bay([[0, 24, 5, 0], [3, 26, 5, 0]], lech=90), khong_chop=True, bieucam_co=dict(surprised=0.8, angry=0.5))), may=[cam(goc=-20, xa=0.7, fov=28)], hk=dict(TOI_TIM, rung=[[0, 0.3]]),
     thoai=[tdn(0.2, 'Mẹ kiếp — đây là pháp bảo cấp Nguyên Anh! Vương Lâm, thu chặt tâm thần — lão tử đưa ngươi thuấn di! Liều!', to=1.2)])
TINH = lambda tu=0.2: dict(loai='gan-xanh', nv='vl', tu=tu, mau=[0.4, 0.7, 1.0])
shot('s33', dai=3.0, **QD, hu=[CK(tu=-5), TINH(0.3), dict(loai='hao-quang', nv='vl', tu=0.4, mau='lam')], nv=dict(vl=VLv(bay([[0, 26, 5, 0], [3, 27, 5, 0]], lech=90))), cham=[[0.4, 2.4, 0.5]], may=[cam(bo='nguc', goc=20, xa=1.0, fov=32)], hk=TOI_TIM)
shot('s34', dai=4.0, **QD, hu=[CK(tu=-5, vi=[20, 40, -10], dich=[27, 0], chem=0.4), TINH(-3), dict(loai='vet-nut', vi=[27, 0.02, 0], huong=90, dai=30, tu=0.8, toc=0.08), dict(loai='bui-no', vi=[27, 0, 0], tu=0.8, co=4)],
     nv=dict(vl=VLv(dung([27, 0], 90, cao=5), dict(hd='dung', vi=[300, 300], huong=0, t0=0.75))), cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[10, 6, 34], nhin=[26, 8, 0], fov=64)], hk=dict(TOI_TIM, rung=[[0.8, 1.0]], va=[[0.8, 0.25]], loe=[[0.8, 0.3]]), am=dict(sfx=[['no', 0.8, 1.0], ['no', 1.2, 0.7]]))
VL_XA = [60, 0]
shot('s35', dai=2.6, boicanh='quan-dao', gio='hoang-hon', hu=[TINH(-3), dict(loai='loe-diem', vi=[VL_XA[0], 5, VL_XA[1]], tu=0.1, mau='lam2', co=1.2)], nv=dict(vl=VLv(bay([[0, VL_XA[0], 5, 0], [2.6, VL_XA[0] + 10, 5, 0]], lech=90))), may=[dict(t=0, vi=[VL_XA[0] - 12, 4, 10], nhin=[VL_XA[0], 5, 0], fov=50)], chu=[dict(text='300 trượng', kieu='goc', tu=0.4, den=2.4)])
shot('s36', dai=6.0, boicanh='tren-may', gio='hoang-hon', hu=[dict(loai='loe-diem', vi=[0, 5.2, 0.1], tu=0.2, mau='do', co=0.06)], nv=dict(vl=VLv(bay([[0, -2, 4, 0], [6, 2, 4, 0]], lech=90))), may=[cam(bo='nguc', goc=-20, xa=0.8, fov=30)],
     thoai=[tdn(0.2, 'Thằng ranh con trẻ măng — mà Trúc Cơ hậu kỳ! Ngươi mà tới Trúc Cơ, lão tử còn mượn thân ngươi thi triển vài đại pháp thuật. Giờ với thực lực Ngưng Khí của ngươi — lão tử giúp cách mấy cũng chỉ giết được Trúc Cơ trung kỳ.', to=0.9)])
DLk = lambda *hd, **k: DLd(*(hd or [bay([[0, -2, 4, 0], [6, 2, 4, 0]], lech=90)]), cam=[['kiem-tien', 'rightHand', dict(pos=[0, 0, 0.05])]], **k)
shot('s37', dai=6.0, boicanh='tren-may', gio='hoang-hon', nv=dict(dl=DLk(bieucam=[[0.3, dict(angry=0.6)], [1.6, dict(happy=0.7)]])), may=[cam('dl', goc=-25, xa=1.0, fov=30)],
     thoai=[dl(0.8, 'Dưới Kết Đan — tránh được kiếm của Đằng Lệ ta mà không sứt mẻ chút nào — ngươi là người đầu tiên. Không ngờ ngươi còn có một bảo vật thuấn di. Bảo vật này — là của ta!')])
shot('s38', dai=3.0, boicanh='tren-may', gio='hoang-hon', hu=[dict(loai='vet-sang', a=[0, 4.5, 0], b=[40, 5, 0], tu=2.2, mau='lam2')], nv=dict(vl=VLv(bay([[0, -2, 4, 0], [3, 2, 4, 0]], lech=90, p=dict(handR=[-0.05, 1.5, 0.15], fingR='cam', head=[-0.3, 0, 0])), cam=CHAU_CO + HOLO)), may=[cam(goc=-40, xa=1.3, fov=32)])
shot('s39', dai=3.6, boicanh='tren-may', gio='hoang-hon', hu=[CK(vi=[-8, 30, -20], dai=30, tu=1.6)], nv=dict(dl=DLk(bay([[0, -2, 4, 0], [3.6, 0, 4, 0]], lech=90, p=dict(handR=[-0.1, 1.6, 0.5], fingR='chi')), bieucam_co=dict(angry=0.8))), may=[cam('dl', goc=20, xa=0.8, fov=28)], hk=dict(loe=[[1.6, 0.15]]),
     thoai=[dl(0.3, 'Để xem ngươi thuấn di được mấy lần.')])
# ĐOẠN F — ĐUỔI
shot('s40', dai=3.6, **QD, hu=[CK(vi=[60, 40, -10], dich=[70, 0], chem=1.0, tu=-3), TINH(0.6), dict(loai='bui-no', vi=[70, 0, 0], tu=1.4, co=4)], nv=dict(vl=VLv(bay([[0, 66, 5, 0], [1.3, 70, 5, 0]], lech=90), dict(hd='dung', vi=[500, 500], huong=0, t0=1.3))),
     cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[50, 6, 36], nhin=[68, 9, 0], fov=64)], hk=dict(TOI_TIM, rung=[[1.4, 0.8]]), am=dict(sfx=[['no', 1.4, 0.9]]))
shot('s41', dai=2.6, boicanh='hoang-mac', gio='hoang-hon', hu=[dict(loai='loe-diem', vi=[0, 5, 0], tu=0.1, mau='lam2', co=1.2)], nv=dict(vl=VLv(bay([[0, 0, 5, 0], [2.6, 10, 5, 0]], lech=90))), may=[dict(t=0, vi=[-14, 4, 12], nhin=[0, 5, 0], fov=50)], chu=[dict(text='1000 trượng', kieu='goc', tu=0.4, den=2.4)])
shot('s42', dai=3.6, boicanh='tren-may', gio='hoang-hon', hu=[dict(loai='vet-sang', a=[-20, 5, 0], b=[30, 5.5, 0], tu=0.2, mau='lam2'), dict(loai='vet-sang', a=[-36, 5, 1], b=[20, 5.2, 1], tu=0.8, mau='tim')],
     nv=dict(vl=VLv(bay([[0, 0, 5, 0], [3.6, 30, 5, 0]], lech=90)), dl=DLd(bay([[0, -14, 5, 1], [3.6, 16, 5, 1]], lech=90))), may=[dict(t=0, vi=[-4, 7, 14], nhin=[4, 5, 0], fov=58, den=dict(nhin=[18, 5, 0]))])
shot('s43', dai=3.0, boicanh='tren-may', gio='hoang-hon', nv={f'd{i}': dict(ma=DDG, hd=[bay([[0, -i * 1.5, 4 + (i % 3) * 0.6, (i % 4) - 2], [1.6, 3 - i * 1.5, 4 + (i % 3) * 0.6, (i % 4) - 2], [3, 3.2 - i * 1.5, 4 + (i % 3) * 0.6, (i % 4) - 2]], lech=90)], bieucam_co=dict(sad=0.5)) for i in range(8)}, may=[dict(t=0, vi=[6, 6, 10], nhin=[-3, 4.6, 0], fov=54)])
shot('s44', dai=6.0, boicanh='tren-may', gio='hoang-hon', nv=dict(dl=DLk(bieucam=[[0, dict(angry=0.5)], [4.0, dict(happy=0.5, angry=0.6)]])), may=[cam('dl', goc=25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Đằng Lệ càng đuổi càng kinh. Trúc Cơ hậu kỳ như y — tốc độ đã cực nhanh; vậy mà tên kia, lần nào sắp bị bắt kịp cũng thuấn di thoát đi.'), dl(None, 'Thuấn di — là pháp thuật chỉ Nguyên Anh mới có. Tên kia chưa tới Trúc Cơ mà biết thuấn di… nhất định có một pháp bảo.', nghi=True)])
shot('s45', dai=7.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='vet-sang', a=[-6, 2, -4], b=[2, 1.6, 0], tu=0.6, mau='lam2'), dict(loai='suong-den', nv='tm', tu=-5, an=99)],
     nv=dict(tt=dict(ma='trung-nien-huyen-dao', mau=[0.35, 0.35, 0.4], hd=[tt([-2, -1], 60, handR=[-0.1, 1.4, 0.5], fingR='chi')]), dl=DLd(tt([2, 0], -90, handR=[-0.1, 1.2, 0.35], fingR='cam')), tm=dict(ma='tam-to', hd=[dict(hd='toa-thien', vi=[0, -4], huong=0)])),
     may=[dict(t=0, vi=[0, 1.8, 5], nhin=[0, 1.3, -1], fov=52)], hk=VA(loc='sepia(0.5) brightness(0.9)'), chu=[dict(text='Trần Trung — đại đệ tử Tức Mặc lão nhân', kieu='goc', tu=1.0, den=4.6)],
     thoai=[dan(0.3, 'Đằng Lệ là bạn chí thân của Trần Trung — đại đệ tử Tức Mặc lão nhân. Mấy hôm trước, y nhận phi kiếm truyền âm nhờ chặn giết hai người — một là Trương Hổ, đệ tử của ngũ sư đệ Trần Trung.')])
shot('s46', dai=8.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='gan-xanh', nv='hz', tu=0.2, mau=[0.15, 0.05, 0.15]), dict(loai='phun-khi', tu_vi=[0, 1.4, 0], den_vi=[0, 9, -6], tu=1.0, mau=[0.6, 0.6, 0.65], day=0.02, xoan=0.5), dict(loai='suong-den', nv='tm', tu=-5, an=99), dict(loai='loe-diem', vi=[2, 3, -5], tu=4.2, mau='trang', co=0.8)],
     nv=dict(hz=dict(ma=HZ, mau=[0.6, 0.7, 0.9], hd=[dung([0, 0], 0)], bieucam_co=dict(relaxed=0.4)), tm=dict(ma='tam-to', hd=[tt([2, -5], -20, cao=2, handR=[-0.1, 1.2, 0.35], fingR='chi')])), may=[dict(t=0, vi=[0, 2.0, 5], nhin=[0.6, 2.4, -2], fov=58)], hk=VA(loc='sepia(0.5) brightness(0.9)'),
     thoai=[dan(0.2, 'Trương Hổ không biết: trong người y ngoài độc dược, còn có bí thuật khống chế đệ tử của Tức Mặc lão nhân. Ngũ đệ tử vừa chết, Tức Mặc lập tức biết — qua bí thuật, nắm rõ mọi chuyện hôm ấy; giận dữ dùng bí thuật tính ra hai người đang ở Đằng gia thành — sai Trần Trung xuất sơn bắt. Trần Trung ở quá xa — nên mới nhờ Đằng Lệ.')])
shot('s47', dai=4.0, boicanh='tren-may', gio='hoang-hon', nv=dict(dl=DLk(bay([[0, -2, 4, 0], [4, 6, 4, 0]], lech=90), bieucam_co=dict(angry=0.8))), may=[cam('dl', goc=-25, xa=0.8, fov=28)],
     thoai=[dan(0.3, 'Vốn chỉ là tiện tay giúp bạn. Nhưng giờ — Đằng Lệ đã quyết: bằng mọi giá giết Vương Lâm, đoạt bảo vật thuấn di.')])
# ĐOẠN G — ĐÁNH LÉN (trên mây: VL trước (x lớn), DL sau)
VLb = lambda **k: VLv(bay([[0, 6, 4, 0], [4, 14, 4, 0]], lech=90), **k)
DLb = lambda **k: DLd(bay([[0, -2, 4, 0], [4, 6, 4, 0]], lech=90), **k)
shot('s48', dai=3.6, boicanh='tren-may', gio='hoang-hon', hu=[dict(loai='phi-kiem-la', duong=[[0.8, 6.4, 5.5, 0], [1.6, 4, 5.4, 0], [3.6, -2, 5.2, 0]], mau=[[0, 'luc']], tu=0.8), dict(loai='hat-linh', tam=[6, 5, 0], r=0.6, cao=0.6, n=20, mau='do')],
     nv=dict(vl=VLv(bay([[0, 6, 4, 0], [3.6, 12, 4, 0]], lech=90, p=dict(handR=[-0.05, 1.5, 0.15], fingR='cam', head=[-0.3, 0, 0])), cam=CHAU_CO + HOLO, bieucam=[[0.8, dict(angry=0.7, aa=0.6)]])), may=[cam(goc=-40, xa=1.4, fov=32)])
shot('s49', dai=3.0, boicanh='tren-may', gio='hoang-hon', hu=[dict(loai='phi-kiem-la', duong=[[0, 4, 5.4, 0], [1.0, 1.6, 5.4, 0]], mau=[[0, 'luc']], den=1.0), dict(loai='phun-khi', nv='dl', den_vi=[1.6, 5.4, 0], tu=0.5, den=1.0, mau=[0.7, 0.4, 1.0], day=0.05), dict(loai='va-cham', vi=[1.6, 5.4, 0], tu=1.0, co=0.8, mau='tim')],
     nv=dict(dl=DLd(bay([[0, -2, 4, 0], [3, 0, 4, 0]], lech=90, p=dict(handR=[-0.1, 1.5, 0.5], fingR='chi')), bieucam_co=dict(happy=0.5))), may=[dict(t=0, vi=[2, 6.2, 4], nhin=[0, 5.4, 0], fov=48)], hk=dict(va=[[1.0, 0.2]]), am=dict(sfx=[['no', 1.0, 0.5]]))
shot('s50', dai=2.4, boicanh='tren-may', gio='hoang-hon', nv=dict(dl=DLd(bay([[0, 0, 4, 0], [2.4, 1.6, 4, 0]], lech=90), bieucam_co=dict(happy=0.5, angry=0.3))), may=[cam('dl', goc=20, xa=0.7, fov=26)])
shot('s51', dai=3.6, boicanh='tren-may', gio='hoang-hon', hu=[dict(loai='phi-kiem-la', duong=[[0, 30, 5, 0], [0.5, 30, 5, 0], [0.5, 4.6, 5.4, 0], [0.8, 2.4, 5.4, 0]], mau=[[0, 'luc']], den=0.85), dict(loai='suong-den', nv='ao', tu=0.75, an=0.9), dict(loai='hao-quang', nv='dl', tu=0.8, mau='vang'), dict(loai='va-cham', vi=[2.3, 5.4, 0], tu=0.8, co=0.6, mau='vang')],
     nv=dict(dl=DLd(bay([[0, 1.6, 4, 0], [3.6, 2.6, 4, 0]], lech=90), bieucam=[[0.8, dict(surprised=1, aa=0.6)]]), ao=dict(ma=DL, hd=[bay([[0, 1.6, 4, 0], [3.6, 2.6, 4, 0]], lech=90)], co=1.03)), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[3.8, 5.6, 2.6], nhin=[1.8, 5.2, 0], fov=44)], hk=dict(va=[[0.8, 0.25]]), am=dict(sfx=[['cop', 0.8, 0.6]]))
S[-1]['nv']['dl']['mau'] = GIAP
DLg = lambda *hd, **k: DLd(*hd, mau=GIAP, **k)
shot('s52', dai=2.6, boicanh='tren-may', gio='hoang-hon', hu=[dict(loai='phi-kiem-la', duong=[[0, 2.4, 5.4, 0], [0.6, 3.0, 5.6, 0.2], [0.6, 30, 5, 0]], mau=[[0, 'luc']], den=0.6)], nv=dict(dl=DLg(bay([[0, 2.6, 4, 0], [2.6, 4, 4, 0]], lech=90))), may=[dict(t=0, vi=[5, 6, 4], nhin=[2.8, 5.2, 0], fov=46)])
shot('s53', dai=3.0, boicanh='tren-may', gio='hoang-hon', hu=[dict(loai='phi-kiem-la', duong=[[0.4, 0.1, 5.2, 0.3]], mau=[[0, 'luc']], tu=0.4, co=0.6)], nv=dict(vl=VLv(bay([[0, -1, 4, 0], [3, 1, 4, 0]], lech=90, p=dict(handR=[-0.05, 1.2, 0.3], fingR='chi')))), may=[cam(bo='tayP', goc=-30, xa=0.9, fov=32)])
shot('s54', dai=5.0, boicanh='tren-may', gio='hoang-hon', nv=dict(dl=DLg(bay([[0, -2, 4, 0], [5, 2, 4, 0]], lech=90, p=dict(handR=[-0.05, 1.25, 0.2], fingR='palm')), bieucam_co=dict(surprised=0.5, sad=0.4))), may=[cam('dl', goc=-20, xa=0.8, fov=28)],
     thoai=[dl(0.3, 'Nguy quá… Dù là Trúc Cơ hậu kỳ, bị kiếm ấy đâm trúng chắc cũng trọng thương — xem hàn mang thì không phải vật thường, có khi mất mạng tại chỗ. May có nội giáp thái gia gia cho…', nghi=True)])
shot('s55', dai=4.0, boicanh='tren-may', gio='hoang-hon', nv=dict(dl=DLg(bay([[0, -2, 4, 0], [4, 2, 4, 0]], lech=90), bieucam_co=dict(angry=0.9, happy=0.3))), may=[cam('dl', goc=20, xa=0.65, fov=26)], hk=dict(loe=[[0.3, 0.1]]),
     thoai=[dl(0.5, 'Ngoài bảo vật thuấn di — còn thanh phi kiếm kỳ diệu này. Tiểu tử — mọi thứ trên người ngươi, đều là của Đằng Lệ ta.')])
# ĐOẠN H — HOANG MẠC, RỪNG MAN HOANG
HM = dict(boicanh='hoang-mac', gio='trua', bc=dict(rung_xa=True))
shot('s56', dai=4.6, **HM, hu=[dict(loai='vat', ten='ho-lo', vi=[0.6, 0.04, 0.4], rot=[0, 1, 1.57], tu=3.6)], nv=dict(vl=VLv(tt([0, 0], -90, handR=[-0.05, 1.5, 0.15], fingR='cam', head=[-0.35, 0, 0]), tt([0, 0], -90, t0=2.0, handR=[-0.2, 0.9, 0.3], fingR='relax'), cam=CHAU_CO + [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.03], den=3.5)]], mau=[0.92, 0.85, 0.72], bieucam=[[2.0, dict(sad=0.5, angry=0.3)]])),
     may=[cam(goc=-30, xa=1.2, fov=32)], thoai=[dan(0.3, 'Ba ngày sau, trên một vùng hoang mạc.'), vl4(None, 'Linh dịch không đủ nữa rồi. Cứ thế này — sắp dùng hết. Phải mau bổ sung.')])
shot('s57', dai=3.6, **HM, hu=[dict(loai='loe-diem', vi=[0, 1.18, 0.1], tu=0.3, mau='do', co=0.04)], nv=dict(vl=VLv(dung([0, 0], -90), mau=[0.92, 0.85, 0.72])), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)], thoai=[tdn(0.3, 'Tiểu tử — lão phu sắp không xong rồi. Ba ngày nay thuấn di quá nhiều… nguyên anh tinh hoa hao tổn nặng.', to=0.8)])
shot('s58', dai=4.0, **HM, hu=[dict(loai='phi-kiem-la', duong=[[0, 0.1, 1.3, 0.4]], mau=[[0, 'luc']], co=0.6)], nv=dict(vl=VLv(dung([0, 0], 90), tt([0, 0], 90, t0=1.2, handR=[-0.05, 1.25, 0.35], fingR='chi'), nhin=[[0, [40, 6, 0]], [1.4, [0.1, 1.3, 0.4]]], mau=[0.92, 0.85, 0.72], bieucam_co=dict(angry=0.6))), may=[cam(goc=-25, xa=0.8, fov=28)],
     thoai=[vl4(0.3, 'Hắn lại đuổi tới rồi.'), dan(None, 'Ba ngày — Vương Lâm mấy lần ném kiếm ra. Nhưng Đằng Lệ đã cảnh giác, đánh lén càng khó; nhất là bộ nội giáp — mũi kiếm không vào nổi nửa phân.')])
shot('s59', dai=4.6, **HM, hu=[dict(loai='than-thuc', vi=[0, 1.4, 0], r=20, tu=0.4)], nv=dict(vl=VLv(dung([0, 0], -90), mau=[0.92, 0.85, 0.72])), may=[dict(t=0, vi=[6, 3, 4], nhin=[-60, 10, 0], fov=54)])
MHN = dict(boicanh='man-hoang', gio='chieu', bc=dict(ngoai=True))
shot('s60', dai=5.0, **MHN, nv=dict(vl=VLv(bay([[0, 30, 6, 0], [2.6, 6, 2, 0], [3.2, 4, 0, 0], [5, -2, 0, 0]], lech=-90))), may=[dict(t=0, vi=[18, 3, 14], nhin=[4, 3, 0], fov=56)],
     thoai=[noi('vl4', 'vl', 0.3, 'Linh dịch sắp hết, thuấn di của Tư Đồ cũng cạn. Bay tiếp trên trời, sớm muộn bị đuổi kịp. Chi bằng bỏ bay — đi bộ trong rừng. Sương kia — thần thức vào như người lội bùn, chỉ còn vài chục trượng…', nghi=True)])
shot('s61', dai=5.0, **MHN, nv=dict(dl=DLg(bay([[0, 30, 14, 0], [2.0, 8, 0, 0], [5, 8, 0, 0]], lech=-90), bieucam_co=dict(sad=0.4, angry=0.5))), may=[dict(t=0, vi=[14, 2.2, 6], nhin=[8, 1.8, 0], fov=46)],
     thoai=[dan(2.0, 'Ba ngày bay đuổi liên tục — linh lực hao quá lớn. Nếu không có đan dược bổ sung trong túi, y đã quay về từ lâu.')])
DL_BIA = [8, 0]
shot('s62', dai=7.0, **MHN, nv=dict(dl=DLg(dung(DL_BIA, -90), bieucam_co=dict(angry=0.6))), may=[cam('dl', goc=25, xa=0.9, fov=30)],
     thoai=[dan(0.3, 'Ban đầu y nghĩ: đối phương chưa Trúc Cơ, bay lâu tất cạn linh lực — cứ từ từ mài chết là được. Tới ngày thứ hai, y bỏ hẳn ý ấy: đối phương không chậm đi — mà càng lúc càng nhanh. Rồi y thấy — kẻ kia thường lấy một hồ lô ra uống; mỗi lần uống xong, tốc độ lại tăng rõ.')])
shot('s63', dai=5.0, **MHN, nv=dict(dl=DLg(dung(DL_BIA, -90), di(DL_BIA, [-2, 0], 3.6, 5.0), bieucam=[[0, dict(sad=0.3, angry=0.3)], [3.0, dict(angry=0.9)]])), may=[cam('dl', goc=-25, xa=0.8, fov=28)], chu=[dict(text='Man Hoang tùng lâm', kieu='goc', tu=0.6, den=3.4)],
     thoai=[dl(0.3, 'Man Hoang tùng lâm này rất thần bí, quanh năm sương mù bao phủ… Ngay thái gia gia cũng từng dặn: đừng tuỳ tiện vào. Giờ — đuổi hay không đuổi……', nghi=True)])
# ĐOẠN I — LAM TUYẾN ĐẰNG (trong rừng: VL đi dọc z=0 từ −x sang +x)
MH = dict(boicanh='man-hoang', gio='chieu', bc={})
shot('s64', dai=6.0, **MH, hu=[dict(loai='thu', ten='soi', vi=[12, 0, -8], huong=-90, lich=[[0, 'chay', {}]], duong=[[0, 12, 0, -8], [6, -6, 0, -12]]), dict(loai='thu', ten='ho', vi=[-10, 0, 10], huong=90, lich=[[0, 'di', {}]], duong=[[0, -10, 0, 10], [6, -2, 0, 12]])], nv={}, may=[dict(t=0, vi=[-6, 1.6, 6], nhin=[0, 4, -4], fov=60, den=dict(nhin=[6, 4, -4]))],
     thoai=[dan(0.3, 'Lá mục và xác sinh vật toả mùi hôi thối, tích năm này tháng khác thành chướng khí giết người vô hình. Sâu trong rừng còn vô số hung thú ngang Nguyên Anh — bước nào cũng nguy.')])
DAYL = [[0.6, 0.05, 0.6], [1.0, 0.6, 0.4], [1.15, 1.6, 0.45], [1.1, 2.6, 0.5]]
DAY_DAT = [[0.6, 0.05, 0.6], [1.4, 0.05, 0.2], [2.4, 0.05, 0.4], [3.4, 0.05, 0.1]]
shot('s65', dai=3.0, **MH, nv=dict(vl=VLv(di([-6, 0], [-0.6, 0], 0, 2.2), dung([-0.6, 0], 90, t0=2.2), bieucam=[[2.0, dict(surprised=0.4)]])), may=[dict(t=0, vi=[-4, 1.6, 3.6], nhin=[-1.5, 1.2, 0], fov=48, den=dict(nhin=[0, 1.2, 0]))], thoai=[tdn(1.6, 'Dừng! Dừng mau!', to=1.2)])
shot('s66', dai=6.0, **MH, hu=[dict(loai='day-lam', diem=DAYL)], nv=dict(vl=VLv(dung([-0.6, 0], 90))), may=[cam(bo='nguc', goc=20, xa=0.8, fov=30)], chu=[dict(text='Lam tuyến đằng', kieu='goc', tu=3.6, den=5.8)],
     thoai=[tdn(0.2, 'Đây rốt cuộc là chỗ quỷ gì — sao lại có lam tuyến đằng! Thứ này là tiểu phá diệt thực vật — từng có mấy tu chân quốc cấp hai bị nó diệt quốc!'), vl4(None, 'Lam tuyến đằng?')])
shot('s67', dai=9.0, **MH, hu=[dict(loai='day-lam', diem=DAYL)], nv={}, may=[dict(t=0, vi=[1.9, 1.3, 1.8], nhin=[1.1, 1.2, 0.5], fov=40, den=dict(fov=37.6))],
     thoai=[tdn(0.2, 'Phía trước có một dây leo, trên có chỉ lam… ồ? Không đúng — không phải lam tuyến đằng… lạ thật… Vương Lâm, đây hẳn là chồi non ban đầu của nó — uy lực có lẽ không như truyền thuyết, nhưng tốt nhất đi vòng. Lam tuyến đằng trưởng thành là ác mộng của tu sĩ dưới Kết Đan — cực nhạy với máu; mỗi lần nuốt một tu sĩ là tiến hoá; tiến hoá tới cùng — Anh biến cũng không chống nổi. Nó cũng nhạy với dao động pháp thuật, linh lực — tuyệt đối không được dùng pháp thuật đánh nó.')])
shot('s68', dai=4.0, **MH, hu=[dict(loai='day-lam', diem=DAY_DAT, keo=[1.6, 4.0, 3.0, 0])], nv=dict(vl=VLv(di([-0.6, 0], [0.3, 0.5], 0, 1.2), tt([0.3, 0.5], 90, t0=1.2, spine=[0.5, 0, 0], handR=[-0.05, 0.4, 0.45], fingR='cam'), di([0.3, 0.5], [2.6, 0.4], 2.0, 4.0), khong_chop=True, bieucam_co=dict(angry=0.4))),
     cham=[[0, 4, 0.6]], may=[dict(t=0, vi=[0.9, 1.2, 2.4], nhin=[0.8, 0.3, 0.4], fov=44)])
S[-1]['nv']['vl']['hd'][2] = tt([0.3, 0.5], 90, t0=2.0, spine=[0.5, 0, 0], handR=[-0.05, 0.4, 0.45], fingR='cam')
DAY_KEO = [[0.6, 0.05, 0.6], [1.4, 0.05, 0.2], [2.4, 0.05, 0.4], [6.4, 0.05, 0.1]]
shot('s69', dai=3.6, **MH, hu=[dict(loai='day-lam', diem=DAY_KEO), dict(loai='loe-diem', vi=[6.3, 0.15, 0.1], tu=2.4, mau='do', co=0.05)], nv=dict(vl=VLv(di([6.0, 0.4], [-4, 0.4], 0.2, 1.8), tt([-4, 0.4], 90, t0=1.8, handR=[-0.1, 1.2, 0.45], fingR='chi'))), may=[dict(t=0, vi=[2, 2.4, 6], nhin=[1, 0.6, 0], fov=56)])
shot('s70', dai=4.0, **MH, hu=[dict(loai='day-lam', diem=DAY_KEO, quat=0.3)], nv={}, cham=[[0.4, 3.2, 0.5]], may=[dict(t=0, vi=[2.5, 1.4, 4], nhin=[2.2, 0.6, 0.3], fov=50)], hk=dict(va=[[0.4, 0.15]]), am=dict(sfx=[['vut', 0.4, 0.3], ['vut', 0.9, 0.3]]))
shot('s71', dai=2.6, **MH, nv=dict(vl=VLv(dung([-4, 0.4], 90), khong_chop=True, bieucam=[[0.8, dict(happy=0.5, angry=0.3)]])), may=[cam(goc=-20, xa=0.6, fov=26)])
S[-1]['nv']['vl']['hd'].append(di([-4, 0.4], [-10, 1.0], 1.6, 2.6))
DAY_NAM = [[0.6, 0.05, 0.6], [1.4, 0.05, 0.2], [2.4, 0.05, 0.4], [6.4, 0.05, 0.1]]
shot('s72', dai=5.0, **MH, hu=[dict(loai='day-lam', diem=DAY_NAM), dict(loai='hao-quang', nv='dl', tu=0, mau='vang')], nv=dict(dl=DLg(bay([[0, 14, 0.3, 0.2], [5, 7.6, 0.3, 0.2]], lech=-90))), may=[dict(t=0, vi=[10, 1.4, 4], nhin=[10, 0.8, 0], fov=50, den=dict(vi=[6, 1.4, 4], nhin=[6, 0.8, 0]))],
     thoai=[dl(1.0, 'Thần thức trong rừng bị ép trong trăm trượng — nhưng ta cảm thấy rõ: đã rất gần hắn rồi.', nghi=True)])
shot('s73', dai=3.6, **MH, hu=[dict(loai='day-lam', diem=DAY_NAM, sang=1.2)], nv=dict(dl=DLg(bay([[0, 7.6, 0.3, 0.2], [1.4, 5.6, 0.3, 0.2], [3.6, 5.4, 0.3, 0.2]], lech=-90), bieucam=[[1.2, dict(surprised=0.6)]])), may=[dict(t=0, vi=[6.6, 0.6, 1.8], nhin=[5.8, 0.2, 0.2], fov=44)],
     chu=[dict(text='Tập sau: Thi mị', kieu='giua', tu=2.4, den=3.6)], hk=dict(fade_ra=0.4, loe=[[1.2, 0.2]]), thoai=[dan(1.4, '— thì dị biến đột sinh.')], am=dict(nhac='cang', nhac_to=0.45))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-38', tieu_de='Tiên Nghịch — Tập 38: Đoạt cơ', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
