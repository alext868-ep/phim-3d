# Sinh shot Tập 37 "Huyết luyện" (phần còn lại Chương 79 – 80) theo kich-ban/tap-37.md. Chạy: python shot/tap-37/_viet.py
# Bối cảnh: 'cho-huyen' cong=True (Đằng gia thành: phố dọc x, tường + cổng ở x=20, ngoài cổng x>20; máy phía z<0 nhìn +z → cổng bên PHẢI, hàng người đi trái→phải)
#   · 'trong-nha' (phòng khách điếm: VL ngồi giữa (0.3,·,0.3); cửa (0.8,·,2.5) PHẢI khung, cửa sổ tường x=2.42 TRÁI khung khi máy đặt sau lưng nhìn +z) · hành lang ngoài cửa (z>2.5).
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
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
def hz(at, text, nv='hz', **k): return noi('th28', nv, at, text, **k)
VL4, HZ, DDG, TCD, HYN, TS = 'vuong-lam-24t-toc-dai', 'truong-ho-28t', 'de-tu-dang-gia', 'tu-si-truc-co-dang', 'hac-y-nhan', 'tieu-su'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
THANH = lambda gio='sang': dict(boicanh='cho-huyen', gio=gio, bc=dict(cong=True))
PHONG = lambda gio='dem', cua='#2a3048', den=True: dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': cua, 'den': den, 'tuongTruoc': True})
VL_C = [0.3, 0.3]
VLc = lambda **k: dict(dict(ma=VL4, hd=[dict(hd='toa-thien', vi=VL_C, huong=0)], cam=CHAU_CO), **k)
VLq = lambda *p, **k: dict(dict(ma=VL4, hd=[dict(hd='toa-thien', vi=VL_C, huong=0, p=dict(p[0]) if p else None)], cam=CHAU_CO), **k)
QUYET = dict(handR=[-0.1, 1.05, 0.38], handL=[0.1, 1.05, 0.38], fingR='chi', fingL='chi')
MAY_PHONG = [dict(t=0, vi=[0.1, 1.6, -1.9], nhin=[0.5, 1.0, 1.4], fov=58)]
CUA = [0.8, 1.2, 2.25]; SO = [2.2, 1.5, -0.9]; GIUA = [0.35, 1.25, 1.1]
NP = [0.3, 1.9, 0.6]
def PK(duong, **k): return dict({'loai': 'phi-kiem-la', 'duong': duong, 'co': 0.9}, **k)
KG = lambda **k: dict({'loai': 'kim-giao', 'nv': 'vl', 'r': 0.7, 'toc': 0.7}, **k)
NPd = lambda **k: dict({'loai': 'vat', 'ten': 'ngoc-phu', 'vi': NP, 'co': 1.2}, **k)
HANG = [[24 + i * 1.3, (i % 2) * 0.6 - 0.3] for i in range(12)]
def NGUOI_HANG(gio_t=None, **k):
    d = {}
    for i, v in enumerate(HANG):
        hd = [dung(v, -90)]
        if gio_t is not None and i < 10: hd.append(dict(hd='bi-day', t0=gio_t + i * 0.03, vi=v, huong=-90, den=[v[0] + (1 if i % 2 else -0.5), v[1] + (3 if i % 2 else -3)], bay=0.9, cao=0.6))
        d[f'q{i}'] = dict(dict(ma=[TS, HYN, TS][i % 3], mau=[None, [0.5, 0.45, 0.4], [0.35, 0.4, 0.55]][i % 3], hd=hd), **k)
    return d
VL_H = [40.0, -0.3]; HZ_H = [40.0, 0.5]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='dinh-nui', gio='sang', bc=dict(r=4.5), hu=[dict(loai='ghe', vi=[1.0, 0, 0.2], cao=0.4)], nv=dict(vl=dict(ma=VL4, hd=[dict(hd='ngoi', ghe=[0, 0.45, 0], huong=90, tay='dui')], cam=CHAU_CO), hz=dict(ma=HZ, hd=[dict(hd='ngoi', ghe=[1.0, 0.4, 0.2], huong=90, tay='an')], bieucam_co=dict(happy=0.8))),
     may=[dict(t=0, vi=[3.2, 1.4, -1.4], nhin=[0.5, 1.0, 0.1], fov=40)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm xoá ký ức người tiêu cục, cùng Trương Hổ ôn chuyện mười năm bên củ khoai nướng — rồi xin theo Trương Hổ tới Đằng gia thành.')])
shot('s02', dai=2.6, **THANH(), may=[dict(t=0, vi=[30, 1.5, -8], nhin=[20, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 37: Huyết luyện', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — ĐẰNG GIA THÀNH
shot('s03', dai=5.0, **THANH(), nv={}, may=[dict(t=0, vi=[46, 22, -24], nhin=[10, 0, 0], fov=50, den=dict(vi=[42, 12, -20]))], chu=[dict(text='Đằng gia thành', kieu='goc', tu=0.6, den=4.6)], thoai=[dan(0.4, 'Đằng gia thành — một gia tộc tu chân danh tiếng ở phương bắc Triệu quốc.')])
shot('s04', dai=7.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='suong-den', nv='dhs', tu=-5, an=99), dict(loai='vet-sang', a=[-20, 14, -30], b=[20, 18, -30], tu=1.0, mau='vang'), dict(loai='vet-sang', a=[18, 12, -32], b=[-22, 16, -30], tu=2.2, mau='tim')],
     nv=dict(dhs=dict(ma='dang-hoa-nguyen', co=1.2, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, cao=1.2)])), may=[dict(t=0, vi=[0, 2.2, 6], nhin=[0, 4, -10], fov=58)], hk=VA(loc='sepia(0.5) brightness(0.9)'), chu=[dict(text='Đằng Hình Sâm — thuỷ tổ Nguyên Anh', kieu='goc', tu=0.6, den=4.0)],
     thoai=[dan(0.3, 'Thuỷ tổ gia tộc — Đằng Hình Sâm — kết anh thành công trong vòng năm trăm năm gần đây, nên không tham gia trận chiến vực ngoại của các tu chân quốc cấp bốn trở lên. Ông còn là khách khanh của Vô Phong cốc — địa vị tôn quý, thân phận siêu nhiên.')])
shot('s05', dai=5.0, **THANH(), nv={f'c{i}': dict(ma=[TS, HYN, 'dan-lang-1', 'dan-lang-2'][i % 4], mau=[None, [0.5, 0.45, 0.4], None, None][i % 4], hd=[di([-6 + i * 1.6, (i % 3 - 1) * 1.1], [-4 + i * 1.6, (i % 3 - 1) * 1.1], 0, 5.0)]) for i in range(8)}, may=[dict(t=0, vi=[-2, 2.6, 9], nhin=[2, 1.2, 0], fov=52)],
     thoai=[dan(0.3, 'Có một thuỷ tổ như thế, Đằng gia tuy không phải đại môn đại phái — cũng không ai muốn trêu vào. Giao dịch hội của Đằng gia thành thành nơi giao lưu của vô số tu sĩ; mấy ngày đầu mỗi tháng, thành náo nhiệt vô cùng.')])
shot('s06', dai=6.0, **THANH(), hu=[dict(loai='loe-diem', vi=[-0.5, 1.4, 0], tu=1.0, mau='do', co=0.4), dict(loai='suong-den', nv='ong', tu=-5, an=99)], nv=dict(a=dict(ma=HYN, hd=[tt([-1.2, 0], 90, handR=[-0.1, 1.3, 0.5], fingR='chi')]), b=dict(ma=TS, hd=[tt([1.2, 0], -90, handR=[-0.1, 1.3, 0.5], fingR='palm')]), ong=dict(ma='dang-hoa-nguyen', hd=[dung([0, -2], 0, 'sau', cao=4)])),
     may=[dict(t=0, vi=[0, 2.0, 6], nhin=[0, 2.4, 0], fov=54)], hk=VA(loc='sepia(0.5)'), thoai=[dan(0.3, 'Người đông ắt sinh xích mích; kẻ có thù gặp nhau động thủ là khó tránh. Vì thế thuỷ tổ Đằng gia ra lệnh cấm đấu: phàm ở trong thành — nghiêm cấm tranh đấu.')])
shot('s06b', dai=1.4, **THANH(), nv={}, may=[dict(t=0, vi=[25, 1.3, -4.6], nhin=[22.5, 1.0, -3.4], fov=40)], hk=VA(loc='sepia(0.3)'))
shot('s07', dai=4.6, boicanh='tren-may', gio='may-xam', hu=[dict(loai='vet-sang', a=[-30, 10, -10], b=[0, 12, 0], tu=0, mau='lam2'), dict(loai='vet-sang', a=[30, 11, -12], b=[2, 12, 0], tu=0.2, mau='tim'), dict(loai='ban-tay-khi', dich='x', troi=14, lon=6, tu=1.2, chop=2.2, tan=3.4)],
     nv=dict(x=dict(ma=HYN, hd=[dung([0, 0], 0, cao=11)], bieucam_co=dict(surprised=1))), may=[dict(t=0, vi=[0, 10, 22], nhin=[0, 13, 0], fov=54)], hk=VA(loc='sepia(0.5)'),
     thoai=[dan(0.3, 'Lệnh vừa ban, cả thành nghiêm hẳn. Thêm mấy lần Đằng Hình Sâm ra tay diệt hai cao thủ Kết Đan — ai tới Đằng gia thành cũng tuân thủ nghiêm ngặt.')])
# ĐOẠN C — CỔNG THÀNH
shot('s08', dai=3.6, **THANH(), hu=[dict(loai='vet-sang', a=[90, 30, -20], b=[42, 2, 0], tu=0, mau='lam2'), dict(loai='vet-sang', a=[92, 28, -18], b=[42, 2, 1], tu=0.4, mau='vang')], nv=dict(NGUOI_HANG(), vl=dict(ma=VL4, hd=[dict(hd='dung-kiem', duong=[[0.6, 56, 10, -6], [2.2, VL_H[0], 0, VL_H[1]], [3.6, VL_H[0], 0, VL_H[1]]], lech=-60)], cam=CHAU_CO), hz=dict(ma=HZ, hd=[dict(hd='dung-kiem', duong=[[1.0, 56, 10, -5], [2.8, HZ_H[0], 0, HZ_H[1]], [3.6, HZ_H[0], 0, HZ_H[1]]], lech=-60)])),
     may=[dict(t=0, vi=[34, 2.0, -9], nhin=[40, 2.6, 0], fov=56)], am=dict(sfx=[['vut', 0.8, 0.4], ['vut', 1.6, 0.4]]))
HAI = lambda **k: dict(vl=dict(ma=VL4, hd=[dung(VL_H, -90)], cam=CHAU_CO), hz=dict(ma=HZ, hd=[dung(HZ_H, -90)], bieucam_co=dict(happy=0.4)), **k)
shot('s09', dai=4.0, **THANH(), nv=HAI(), may=[cam('hz', goc=-30, xa=1.1, fov=30)], thoai=[hz(0.3, 'Vương Lâm — trong Đằng gia thành cấm bay, cấm đấu. Nên ở đây, chúng ta yên tâm mà ở.')])
shot('s10', dai=4.0, **THANH(), nv=dict(NGUOI_HANG(), **HAI()), may=[dict(t=0, vi=[41.5, 1.7, -1.6], nhin=[20, 3, 0], fov=44)], thoai=[dan(0.6, 'Nói là thành — thật ra cũng chỉ như một thị trấn.')])
DDG_V = [[21.6, -1.6], [21.6, 1.6]]
DDGd = lambda **k: {f'dd{i}': dict(dict(ma=DDG, hd=[tt(v, 90, handR=[-0.1, 1.05, 0.35], fingR='cam')], cam=[['the-bai', 'rightHand', dict(pos=[0, 0.02, 0.04])]], bieucam_co=dict(happy=0.8)), **k) for i, v in enumerate(DDG_V)}
shot('s11', dai=4.0, **THANH(), hu=[dict(loai='than-thuc', vi=[21.6, 1.2, 0], r=2.4, tu=1.6)], nv=dict(**DDGd(), q0=dict(ma=TS, hd=[dung([23, 0.2], -90)])), may=[dict(t=0, vi=[24.6, 1.6, -1.2], nhin=[21.6, 1.4, 0], fov=44)])
shot('s12', dai=4.0, **THANH(), hu=[dict(loai='than-thuc', vi=[34, 1.2, 0], r=10, tu=1.6)], nv=dict(**NGUOI_HANG(), **DDGd(), vl=dict(ma=VL4, hd=[di(VL_H, [39.4, -0.3], 0, 1.4)], cam=CHAU_CO), hz=dict(ma=HZ, hd=[di(HZ_H, [39.4, 0.5], 0, 1.4)])),
     may=[dict(t=0, vi=[42, 2.4, -7], nhin=[36, 1.3, 0], fov=54, den=dict(nhin=[30, 1.3, 0]))])
VL_Q = [26.5, -0.3]; HZ_Q = [26.5, 0.5]
HANG2 = lambda **k: dict(NGUOI_HANG(**k), **DDGd())
HANG2_ = lambda gio_t=None: {**{k: v for k, v in NGUOI_HANG(gio_t).items() if int(k[1:]) < 2}, **DDGd()}
BAY_TCD = [[0, -40, 16, -20], [2.6, 20, 2, -1], [3.6, 23, 0, 0]]
shot('s13', dai=3.6, **THANH(), hu=[dict(loai='vet-sang', a=[-60, 30, -30], b=[15, 4, -2], tu=0.4, mau='lam2')], nv=dict(HANG2_(), vl=dict(ma=VL4, hd=[dung(VL_Q, -90), dung(VL_Q, -150, t0=1.0, tu_huong=-90, xoay=0.5)], nhin=[[1.2, [-30, 20, -20]]], cam=CHAU_CO), hz=dict(ma=HZ, hd=[dung(HZ_Q, -90)])),
     may=[dict(t=0, vi=[30, 1.5, 3], nhin=[5, 8, -8], fov=56)])
TCD_V = [23.2, 0.0]
shot('s14', dai=4.0, **THANH(), hu=[dict(loai='than-thuc', vi=[23.2, 1.3, 0], r=2, tu=0.4)], nv=dict(tcd=dict(ma=TCD, hd=[dict(hd='dung-kiem', duong=[[0, 21, 3, -0.6], [1.0, TCD_V[0], 0, TCD_V[1]], [4, TCD_V[0], 0, TCD_V[1]]], lech=-90)], bieucam_co=dict(angry=0.6))), may=[cam('tcd', goc=-25, xa=0.75, fov=28)])
GIO = [dict(loai='bui-no', vi=[24.5 + i * 1.5, 0, (i % 2) * 0.8 - 0.4], tu=0.5 + i * 0.05, co=1.2) for i in range(6)]
shot('s15', dai=4.0, **THANH(), hu=GIO, nv=dict({k: v for k, v in NGUOI_HANG(0.5).items() if int(k[1:]) < 8}, tcd=dict(ma=TCD, hd=[tt(TCD_V, 90, t0=0.2, handR=[-0.5, 1.2, 0.3], fingR='palm', spine=[0, -0.4, 0])], bieucam_co=dict(angry=0.7))), cham=[[0.4, 3.0, 0.5]],
     may=[dict(t=0, vi=[28, 3.0, -8], nhin=[25, 0.8, 0], fov=56)], hk=dict(va=[[0.5, 0.2]]), am=dict(sfx=[['gio-manh', 0.4, 0.7, 2.0]]))
shot('s16', dai=3.0, **THANH(), hu=[dict(loai='bui-no', vi=[26.5, 0, 0], tu=0, co=0.8)], nv=dict(vl=dict(ma=VL4, hd=[tt(VL_Q, -90, handL=[0.35, 1.2, 0.35], fingL='fist'), di(VL_Q, [27.4, -0.3], 0.3, 1.0), dung([27.4, -0.3], -90, t0=1.0)], cam=CHAU_CO, khong_chop=True, bieucam_co=dict(angry=0.4)),
     hz=dict(ma=HZ, hd=[dict(hd='bi-day', vi=HZ_Q, huong=-90, den=[27.6, 0.8], bay=0.6, cao=0.3)], bieucam_co=dict(surprised=0.8))), may=[dict(t=0, vi=[27.4, 1.6, -3.2], nhin=[27.0, 1.3, 0.2], fov=44)])
shot('s17', dai=4.0, **THANH(), nv=dict(**DDGd(), tcd=dict(ma=TCD, hd=[dung(TCD_V, -90), tt(TCD_V, -90, t0=0.6, handR=[-0.1, 1.2, 0.5], fingR='palm'), di(TCD_V, [16, 0], 2.0, 4.0)], bieucam_co=dict(angry=0.5))),
     hu=[dict(loai='vat-bay', ten='lenh-bai', duong=[[0.7, TCD_V[0] - 0.4, 1.3, 0], [1.2, 21.7, 1.1, -1.5]], co=1.2)], may=[dict(t=0, vi=[25, 1.6, -3], nhin=[22, 1.3, 0], fov=44)])
S[-1]['nv']['dd0']['hd'] = [tt(DDG_V[0], 90, handR=[-0.1, 1.05, 0.35], fingR='cam'), tt(DDG_V[0], 90, t0=1.2, spine=[0.5, 0, 0], tay='om-quyen'), di(DDG_V[0], [16, -0.8], 2.0, 4.0)]
HAI_Q = lambda: dict(vl=dict(ma=VL4, hd=[dung([27.4, -0.3], -90)], cam=CHAU_CO), hz=dict(ma=HZ, hd=[dung([27.6, 0.8], -100)], bieucam_co=dict(surprised=0.5, happy=0.4)))
shot('s18', dai=4.0, **THANH(), nv=HAI_Q(), may=[cam('hz', goc=-25, xa=1.0, fov=30)], thoai=[hz(0.3, 'Người này tu vi gì vậy? Sao phất tay áo một cái mà uy lực lớn thế?'), vl4(None, 'Trúc Cơ.')])
# ĐOẠN D — KHÁCH ĐIẾM
shot('s19', dai=3.6, **THANH(), nv=dict(**DDGd(), vl=dict(ma=VL4, hd=[di([23.4, -0.3], [19, -0.3], 1.4, 3.6)], cam=CHAU_CO), hz=dict(ma=HZ, hd=[tt([22.6, 0.4], 90, handR=[-0.1, 1.05, 0.4], fingR='cam'), di([22.6, 0.4], [19, 0.5], 1.4, 3.6)], cam=[['linh-thach', 'rightHand', dict(pos=[0, 0.02, 0.04])]])),
     may=[dict(t=0, vi=[25, 1.6, 3], nhin=[21.5, 1.3, 0], fov=46)])
shot('s20', dai=4.0, **THANH('trua'), nv=dict(vl=dict(ma=VL4, hd=[di([12, -0.3], [2, -0.6], 0, 4.0)], cam=CHAU_CO), hz=dict(ma=HZ, hd=[di([12.6, 0.5], [2.6, 0.2], 0, 4.0)]), **{f'c{i}': dict(ma=[TS, HYN][i % 2], hd=[di([-4 + i * 3, 1.5 * (1 if i % 2 else -1)], [-2 + i * 3, 1.5 * (1 if i % 2 else -1)], 0, 4)]) for i in range(4)}),
     may=[dict(t=0, vi=[10, 2.2, -5], nhin=[8, 1.2, 0], fov=50, den=dict(nhin=[3, 1.2, 0]))])
shot('s21', dai=4.6, **PHONG('chieu', '#f0d8a8', False), nv=dict(hz=dict(ma=HZ, hd=[dung([0.8, 1.8], 180)], bieucam_co=dict(happy=0.5)), vl=dict(ma=VL4, hd=[dung([0.3, 0.6], 0)], cam=CHAU_CO)), may=[cam('hz', goc=-25, xa=1.0, fov=30)],
     thoai=[hz(0.3, 'Linh thạch không còn nhiều rồi — mong lần này củ nhân sâm năm trăm năm bán được giá. Lúc ấy mỗi người một nửa.')])
# ĐOẠN E — TẾ LUYỆN
VO_K = [['vo-kiem', 'leftHand', dict(pos=[0, 0, 0.05], scale=1.2)]]
shot('s22', dai=4.0, **PHONG('chieu', '#f0d8a8', False), hu=[PK([[0, 0.25, 1.05, 0.7]], mau=[[0, 'den']])], nv=dict(vl=VLq(dict(handR=[-0.1, 1.05, 0.38], fingR='cam', handL=[0.1, 1.05, 0.38], fingL='cam', head=[0.3, 0, 0]), cam=CHAU_CO + VO_K)), may=[cam(goc=-25, xa=1.0, fov=30)])
shot('s23', dai=3.6, **PHONG(), hu=[PK([[0, 0.3, 1.1, 0.7], [0.6, *GIUA], [1.6, *GIUA], [3.6, 0.5, 1.6, 2.0]], mau=[[0, 'den']], run=[[1.0, 1.6]]), dict(loai='loe-diem', vi=GIUA, tu=0.8, mau='vang', co=0.4)], nv=dict(vl=VLq(dict(handR=[-0.05, 1.2, 0.35], fingR='chi'))), cham=[[0.4, 2.6, 0.5]], may=MAY_PHONG, am=dict(sfx=[['huyen-ao', 1.6, 0.5]]))
TUONG = [dict(loai='khien-sang', vi=v, huong=h, r=0.5, tu=t0, den=t0 + 0.35) for v, h, t0 in [([0.6, 1.5, 2.2], 0, 0.6), ([-1.6, 1.3, 1.0], 90, 1.6), ([1.9, 1.6, 0.2], 90, 2.6)]]
shot('s24', dai=4.0, **PHONG(), hu=TUONG + [PK([[0, 0.5, 1.6, 2.0], [0.6, 0.6, 1.5, 2.1], [1.0, -0.6, 1.4, 1.2], [1.6, -1.5, 1.3, 1.0], [2.0, 0.6, 1.5, 0.6], [2.6, 1.8, 1.6, 0.2], [3.2, 0.8, 1.4, 1.2], [4, 0.5, 1.4, 1.4]], mau=[[0, 'den']])],
     nv=dict(vl=VLq(QUYET)), may=MAY_PHONG, hk=dict(va=[[0.6, 0.1], [1.6, 0.1], [2.6, 0.1]]), am=dict(sfx=[['keng', 0.6, 0.3], ['keng', 1.6, 0.3], ['keng', 2.6, 0.3]]))
shot('s25', dai=3.0, **PHONG(), hu=[PK([[0, 0.5, 1.4, 1.4], [0.8, 0.5, 1.4, 1.5], [1.6, 0.35, 1.35, 0.6], [3, 0.35, 1.35, 0.6]], mau=[[0, 'den']], run=[[0, 0.8]])], nv=dict(vl=VLq(QUYET)), cham=[[0.4, 2.2, 0.5]], may=[dict(t=0, vi=[1.2, 1.5, 2.0], nhin=[0.4, 1.3, 0.9], fov=40)], am=dict(sfx=[['huyen-ao', 0.2, 0.5]]))
shot('s26', dai=4.0, **PHONG(), hu=[NPd(), PK([[0, 0.35, 1.35, 0.6], [1.6, 0.35, 1.35, 0.6], [2.4, 0.6, 1.5, 1.8], [4, 0.6, 1.5, 1.8]], mau=[[0, 'den']]), KG(tu=1.4, doi=[[1.4, 0.35, 1.45, 0.9]], r=0.6)],
     nv=dict(vl=VLq(dict(handR=[-0.15, 1.0, 0.1], fingR='palm'), cam=CHAU_CO)), cham=[[0.6, 3.2, 0.5]], may=MAY_PHONG, am=dict(sfx=[['chuong-cao', 1.4, 0.3]]))
S[-1]['nv']['vl']['hd'] = [dict(hd='toa-thien', vi=VL_C, huong=0, p=dict(handR=[-0.15, 1.0, 0.1], fingR='palm')), dict(hd='toa-thien', vi=VL_C, huong=0, t0=1.0, p=QUYET)]
LOAN = [[0, 0.6, 1.5, 1.8], [0.5, -1.2, 1.6, 1.4], [1.0, 1.6, 1.3, 1.6], [1.5, -0.8, 1.2, -0.6], [2.0, 1.2, 1.8, 0.8], [2.5, -1.5, 1.4, 1.9], [3.0, 1.9, 1.6, -0.4], [3.6, 0.4, 1.5, 1.9]]
shot('s27', dai=3.6, **PHONG(), hu=[NPd(), PK(LOAN, mau=[[0, 'den']]), KG(tu=0, r=0.6)], nv=dict(vl=VLq(QUYET)), may=MAY_PHONG)
shot('s28', dai=3.6, **PHONG(), hu=[NPd(), PK([[0, 0.4, 1.5, 1.9], [3.6, 0.45, 1.45, 1.6]], mau=[[0, 'den']], run=[[1.2, 3.6]]), KG(tu=0, r=0.6), dict(loai='phun-khi', nv='vl', den_vi=[0.45, 1.45, 1.7], tu=0.6, den=2.6, mau=[0.6, 0.9, 1.0], day=0.06)],
     nv=dict(vl=VLq(QUYET, bieucam=[[0.5, dict(aa=0.8)]])), may=[cam(goc=-40, xa=1.6, fov=36)])
shot('s29', dai=3.6, **PHONG(), hu=[NPd(), PK([[0, 0.45, 1.45, 1.6], [0.8, 0.45, 1.45, 1.6], [0.8, *CUA], [3.6, CUA[0], CUA[1], CUA[2] + 0.1]], mau=[[0, 'den'], [1.0, 'lam']]), KG(tu=0, r=0.6)], nv=dict(vl=VLq(QUYET)), cham=[[0.4, 2.6, 0.5]],
     may=[dict(t=0, vi=[-0.4, 1.6, 0.4], nhin=[0.8, 1.3, 2.2], fov=50)])
shot('s30', dai=3.0, **PHONG(), hu=[NPd(), PK([[0, *CUA], [3, CUA[0], CUA[1], CUA[2] - 0.3]], mau=[[0, 'lam']], run=[[0.6, 3]]), KG(tu=0, r=0.6, doi=[[0.5, *CUA]])], nv=dict(vl=VLq(dict(handR=[-0.1, 1.3, 0.55], fingR='chi'))), may=[dict(t=0, vi=[-0.4, 1.6, 0.4], nhin=[0.8, 1.3, 2.2], fov=50)])
shot('s31', dai=3.6, **PHONG(), hu=[NPd(), PK([[0, CUA[0], CUA[1], CUA[2] - 0.3], [1.0, 0.7, 1.3, 1.6], [1.0, *SO], [3.6, *SO]], mau=[[0, 'lam'], [1.2, 'luc']]), KG(tu=0, r=0.6, doi=[[-1, *CUA], [1.4, SO[0] - 0.5, SO[1], SO[2] + 0.3]])], nv=dict(vl=VLq(QUYET)), cham=[[0.4, 2.6, 0.5]],
     may=[dict(t=0, vi=[0.2, 1.6, 1.8], nhin=[1.8, 1.4, -0.6], fov=54)])
shot('s32', dai=4.6, **PHONG(), hu=[NPd()], nv=dict(vl=VLq(QUYET, khong_chop=True, bieucam=[[0.6, dict(surprised=0.4)], [2.0, dict(relaxed=0.3)]])), may=[cam(goc=-20, xa=0.6, fov=26)], hk=dict(loe=[[0.6, 0.12]]),
     thoai=[noi('vl4', 'vl', 0.4, 'Thuấn di — rõ ràng gắn với màu sắc. Không có chủ cấp linh lực điều khiển — mỗi lần thuấn di đều tiêu hao rất nhiều.', nghi=True)])
shot('s32b', dai=1.2, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[PK([[0, -0.6, 1.4, 0]], mau=[[0, 'den']]), PK([[0, 0, 1.4, 0]], mau=[[0, 'lam']]), PK([[0, 0.6, 1.4, 0]], mau=[[0, 'luc']])], nv={}, may=[dict(t=0, vi=[0, 1.5, 2.0], nhin=[0, 1.4, 0], fov=40)], hk=VA(loc='brightness(1)'))
shot('s33', dai=4.0, **PHONG(), hu=[NPd(), dict(loai='loe-diem', vi=[0.3, 1.2, 0.35], tu=0.2, mau='do', co=0.08)], nv=dict(vl=VLq(QUYET)), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)],
     thoai=[tdn(0.2, 'Pháp bảo càng có linh tính — càng khó tế luyện. Dù giết được chủ nó, cũng phải tốn rất nhiều sức mới luyện thành đồ của mình.')])
shot('s34', dai=3.6, **PHONG(), hu=[NPd()], nv=dict(vl=VLq(QUYET, bieucam=[[0.4, dict(angry=0.3)], [2.2, dict(happy=0.3, angry=0.4)]])), may=[cam(goc=25, xa=0.65, fov=26)],
     thoai=[noi('vl4', 'vl', 0.3, 'Có linh tính — lại có năng lực như thuấn di… Càng như vậy — ta càng phải luyện được nó.', nghi=True)])
HAI_KG = lambda tu=-3, **k: [KG(tu=tu, r=0.5, toc=0.9, doi=[[tu, 0.55, 1.45, 0.9]]), KG(tu=tu + 0.2, r=0.5, toc=0.9, pha=3.1, doi=[[tu + 0.2, 0.55, 1.45, 0.9]])]
shot('s35', dai=4.0, **PHONG(), hu=[NPd(), PK([[0, *SO], [1.6, *SO], [2.4, 0.9, 1.5, 0.5], [2.4, 0.6, 1.5, 1.2], [4, 0.55, 1.45, 0.9]], mau=[[0, 'luc']]), KG(tu=0, r=0.6, doi=[[0, SO[0] - 0.5, SO[1], SO[2] + 0.3], [2.6, 0.55, 1.45, 0.9]]), KG(tu=1.2, r=0.5, pha=3.1, doi=[[1.2, 0.9, 1.5, 0.5], [2.6, 0.55, 1.45, 0.9]])],
     nv=dict(vl=VLq(dict(handR=[-0.05, 1.6, 0.2], fingR='chi'))), cham=[[0.6, 3.2, 0.5]], may=[dict(t=0, vi=[0.2, 1.6, 1.8], nhin=[1.4, 1.4, -0.2], fov=58)])
# ĐOẠN F — MỘT ĐÊM, HAI ĐÊM
KIEM_O = [0.55, 1.45, 0.9]
shot('s36', dai=4.0, **PHONG(), hu=[PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7)] + HAI_KG(), nv={}, may=[dict(t=0, vi=[1.3, 1.6, 1.6], nhin=KIEM_O, fov=38)], hk=dict(loc='brightness(0.85) saturate(0.7)'))
BOC = [dict(loai='hat-linh', tam=KIEM_O, r=0.25, cao=0.2, n=40, mau='lam2')]
shot('s37', dai=4.6, **PHONG(), hu=[NPd(), PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7, run=[[0, 4.6]]), dict(loai='phun-khi', nv='vl', den_vi=KIEM_O, tu=0.6, den=2.4, mau=[0.6, 0.9, 1.0], day=0.06)] + HAI_KG() + BOC, nv=dict(vl=VLq(QUYET)), cham=[[0.6, 3.6, 0.5]], may=MAY_PHONG)
shot('s38', dai=4.0, **PHONG(), hu=[NPd(), PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7, run=[[0, 4]]), dict(loai='phun-khi', nv='vl', den_vi=KIEM_O, tu=2.0, den=3.6, mau=[0.6, 0.9, 1.0], day=0.06)] + HAI_KG() + BOC, nv=dict(vl=VLq(QUYET, bieucam=[[0.6, dict(angry=0.7)], [2.0, dict(aa=0.7)]])), may=[cam(goc=-30, xa=0.8, fov=28)])
SANG = lambda: PHONG('sang-suong', '#cfe0f0', False)
shot('s39', dai=5.0, **SANG(), hu=[NPd(), PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7)] + HAI_KG() + BOC, nv=dict(vl=VLq(QUYET, bieucam_co=dict(sad=0.5, blink=0.3))), may=[cam(goc=25, xa=1.0, fov=30)], hk=dict(loc='brightness(0.95) saturate(0.6)'),
     thoai=[dan(0.3, 'Một đêm trôi qua. Vương Lâm đã phun ra mấy chục ngụm linh khí. Dù với tu vi Ngưng Khí tầng mười lăm, lại có linh dịch trợ giúp — cũng thấy thân tâm mỏi mệt, gắng gượng chống đỡ.')])
shot('s40', dai=4.0, **SANG(), hu=[PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7), dict(loai='gan-xanh', nv='vl', tu=0.3, mau=[0.8, 0.85, 1.0]), dict(loai='phun-khi', tu_vi=[0.3, 1.3, 0.4], den_vi=KIEM_O, tu=0.2, mau=[0.85, 0.9, 1.0], day=0.02, xoan=1)] + HAI_KG(), nv={}, may=[dict(t=0, vi=[1.2, 1.55, 1.5], nhin=KIEM_O, fov=36)])
S[-1]['nv']['vl'] = VLq(QUYET)
shot('s41', dai=4.0, **SANG(), nv=dict(hz=dict(ma=HZ, hd=[dung([0.8, 3.2], 180), tt([0.8, 3.2], 180, t0=0.6, handR=[-0.05, 1.5, 0.35], fingR='fist'), dung([0.8, 3.2], 180, t0=1.4)], bieucam_co=dict(happy=0.4))), may=[dict(t=0, vi=[2.6, 1.5, 5.6], nhin=[0.8, 1.4, 2.8], fov=44)], am=dict(sfx=[['go', 0.7, 0.4], ['go', 1.0, 0.4]]),
     thoai=[hz(1.4, 'Vương Lâm — có muốn cùng ta đi tiệm khí cụ của Đằng gia thành không?')])
shot('s42', dai=3.0, **SANG(), hu=[NPd(), PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7)] + HAI_KG(), nv=dict(vl=VLq(QUYET, bieucam_co=dict(sad=0.4))), may=[cam(goc=-20, xa=0.7, fov=28)], thoai=[vl4(0.3, 'Trương Hổ — ta luyện công đang tới lúc then chốt, ngươi đi một mình đi.', to=1.1)])
shot('s43', dai=4.0, **SANG(), nv=dict(hz=dict(ma=HZ, hd=[dung([0.8, 3.2], 180), dict(hd='toa-thien', vi=[0.8, 3.0], huong=0, t0=2.0)], bieucam=[[0.4, dict(surprised=0.4)], [1.2, dict(relaxed=0.4)]])), may=[dict(t=0, vi=[2.6, 1.5, 5.6], nhin=[0.8, 1.0, 2.8], fov=44)])
HOLO = [dict(loai='vat', ten='ho-lo', vi=[x, 0.05, z], rot=[0, r, 1.57]) for x, z, r in [[-0.3, 0.9, 0.2], [0.9, 0.6, 1.3], [-0.5, -0.1, 2.5]]]
shot('s44', dai=4.6, **PHONG('dem', '#1a2030', True), hu=HOLO + [NPd(), PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7, run=[[0, 4.6]])] + HAI_KG(), nv=dict(vl=VLq(QUYET, bieucam_co=dict(sad=0.5))), may=[dict(t=0, vi=[-1.2, 1.3, 2.0], nhin=[0.3, 0.6, 0.4], fov=48)],
     thoai=[dan(0.3, 'Màn đêm lại buông. Vương Lâm đã uống ba hồ lô linh dịch — mà phi kiếm vẫn chưa tế luyện xong.')])
# ĐOẠN G — TƯ ĐỒ NAM
DEM = lambda: PHONG('dem', '#1a2030', True)
TDN_HU = [dict(loai='loe-diem', vi=[0.3, 1.2, 0.35], tu=0.2, mau='do', co=0.08)]
shot('s45', dai=3.0, **DEM(), hu=HOLO + [NPd(), PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7)] + HAI_KG(), nv=dict(vl=VLq(QUYET, bieucam_co=dict(sad=0.5, blink=0.4))), may=[cam(goc=-25, xa=0.7, fov=28)], thoai=[dan(0.3, 'Không còn cách nào — Vương Lâm đành thỉnh giáo Tư Đồ Nam.')])
shot('s46', dai=6.0, **DEM(), hu=HOLO + TDN_HU, nv=dict(vl=VLq(QUYET)), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)],
     thoai=[tdn(0.2, 'Tiểu tử — biết tìm ta rồi hả? Hừ, ta đợi mãi đấy. Thanh kiếm này — ngươi mà chịu bế quan mười năm, lại dùng thật nhiều linh dịch, có lẽ luyện được. Ta nói là ngoài đời thật — không phải trong không gian Thiên Nghịch.'), vl4(None, 'Lâu vậy?')])
shot('s47', dai=9.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='quang-do', vi=[0, 4.6, -6], r=3, tu=0, noi=[[0.2, 9]]), dict(loai='hao-quang', nv='ke', tu=0.2, mau='vang'), PK([[0, 0.05, 1.3, -1.6]], mau=[[0, 'luc'], [3, 'lam'], [6, 'den']])],
     nv=dict(ke=dict(ma='tam-to', mau=[0.35, 0.3, 0.3], hd=[tt([0, -2], 0, handR=[-0.1, 1.3, 0.4], handL=[0.1, 1.3, 0.4], fingR='cam', fingL='cam')], bieucam_co=dict(angry=1, aa=0.6))), may=[dict(t=0, vi=[0.6, 1.5, 1.6], nhin=[0, 2.0, -3], fov=54)], hk=dict(fade_vao=0.3, fade_ra=0.3),
     thoai=[tdn(0.2, 'Đương nhiên! Đây là một đan bảo — lại còn siêu thượng phẩm. Chắc là một tên điên Kết Đan hậu kỳ — đúng lúc kết anh, bất chấp an nguy, liều cả kết anh thất bại, dùng khoảnh khắc hoà làm một với trời đất mà tốn sức chế ra. Điên thật! Năm xưa lão phu cũng muốn làm thế — nghĩ mãi vẫn không dám. Kết anh thất bại thì không sao — nhưng lúc ấy nguy hiểm nhất, một sai sót là thần thức sụp đổ, chết không chỗ chôn.')])
shot('s48', dai=7.0, **DEM(), hu=HOLO + TDN_HU, nv=dict(vl=VLq(QUYET)), may=[cam(bo='nguc', goc=-15, xa=0.7, fov=30)],
     thoai=[tdn(0.2, 'Bạch Triển kia chắc cũng là lúc ấy được chính người chế kiếm giúp, mới luyện thành của mình. Nhục thân lão phu mà còn — tất nhiên luyện dễ như trở bàn tay. Giờ thì… ta cũng hết cách… có điều……')])
shot('s49', dai=3.6, **DEM(), hu=HOLO, nv=dict(vl=VLq(QUYET, khong_chop=True, bieucam_co=dict(relaxed=0.4))), may=[cam(goc=20, xa=0.7, fov=28)], thoai=[dan(0.3, 'Vương Lâm giờ đã hiểu tính lão già — rất thích câu giờ. Cậu không sốt ruột, cứ lặng chờ.')])
shot('s50', dai=7.0, **DEM(), hu=HOLO + TDN_HU, nv=dict(vl=VLq(QUYET)), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)], chu=[dict(text='Huyết luyện chi thuật', kieu='goc', tu=2.4, den=5.6)],
     thoai=[tdn(0.2, 'Thôi — nói cho ngươi vậy. Kiếm này dùng cách luyện thường thì quá tốn thời gian. Ta dạy ngươi một cách — gọi là huyết luyện chi thuật. Cái lợi: thu ngay kiếm làm của mình. Cái hại: kiếm bị tổn hại thì ngươi cũng bị liên luỵ — nặng hơn cách luyện khác gấp mấy lần.')])
shot('s51', dai=2.6, **DEM(), hu=HOLO, nv=dict(vl=VLq(QUYET)), may=[cam(goc=-25, xa=0.65, fov=26)], thoai=[vl4(0.6, 'Nói đi — huyết luyện chi pháp thi triển thế nào.')])
shot('s52', dai=5.0, **DEM(), hu=HOLO + [dict(loai='loe-diem', vi=[0.3, 1.2, 0.35], tu=t, mau='do', co=0.08) for t in (0.2, 0.8, 1.4)], nv=dict(vl=VLq(QUYET, khong_chop=True, bieucam_co=dict(relaxed=0.2))), may=[cam(goc=20, xa=0.8, fov=28)],
     thoai=[tdn(0.6, 'Có điều — lão tử bao nhiêu năm không đụng tới đàn bà rồi. Ngươi nói gì cũng phải cho ta sướng một phen — nhìn thôi cũng được!')])
# ĐOẠN H — HUYẾT LUYỆN
SUONG_M = lambda t0: dict(loai='phun-khi', nv='vl', den_vi=[0.4, 1.35, 0.9], tu=t0, den=t0 + 1.2, mau=[0.75, 0.05, 0.08], mau2=[1, 0.3, 0.3], day=0.1, xoan=1)
PHU_M = lambda t0, t1: [dict(loai='loe-diem', vi=[0.45, 1.4, 0.95], tu=t0 + i * 0.25, mau='do', co=0.35) for i in range(int((t1 - t0) / 0.25))]
shot('s53', dai=4.0, **DEM(), hu=HOLO + [SUONG_M(1.4), PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7)], nv=dict(vl=VLq(dict(handR=[0.05, 1.15, 0.35], handL=[-0.05, 1.15, 0.35], fingR='chi', fingL='chi'), bieucam=[[1.0, dict(angry=0.6, aa=0.6)]])), cham=[[0.6, 3.2, 0.5]], may=[cam(goc=-30, xa=0.9, fov=30)])
shot('s54', dai=4.6, **DEM(), hu=HOLO + PHU_M(0.8, 2.8) + [PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7), dict(loai='loe-diem', vi=KIEM_O, tu=3.4, mau='do', co=0.5)],
     nv=dict(vl=VLq(dict(handR=[-0.05, 1.4, 0.55], fingR='chi'))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[1.3, 1.6, 1.6], nhin=[0.45, 1.35, 0.9], fov=40)], am=dict(sfx=[['huyen-ao', 0.8, 0.4, 2.6]]))
shot('s55', dai=3.0, **DEM(), hu=[PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7, run=[[0, 3]]), dict(loai='khoi', vi=KIEM_O, cao=0.6, n=10, co=0.04, a=0.35)], nv={}, may=[dict(t=0, vi=[1.1, 1.55, 1.5], nhin=KIEM_O, fov=34)], am=dict(sfx=[['lua', 0.2, 0.3, 2.6]]))
shot('s56', dai=5.0, **DEM(), hu=HOLO + [SUONG_M(0.4)] + PHU_M(2.0, 3.6) + [PK([[0, *KIEM_O]], mau=[[0, 'luc']], co=0.7)], nv=dict(vl=VLq(QUYET, bieucam_co=dict(sad=0.5, angry=0.5))), may=[cam(goc=25, xa=1.1, fov=30)], thoai=[dan(3.4, 'Cứ thế — mấy canh giờ liền…')])
shot('s57', dai=4.0, **PHONG('sang', '#f0d8a8', False), nv=dict(hz=dict(ma=HZ, hd=[dict(hd='toa-thien', vi=[0.8, 3.0], huong=0), dung([0.8, 3.0], 180, t0=1.4)], bieucam=[[1.0, dict(surprised=0.8)]])), may=[dict(t=0, vi=[2.6, 1.5, 5.6], nhin=[0.8, 1.0, 2.8], fov=44)], hk=dict(va=[[1.0, 0.15]]), am=dict(sfx=[['keng', 1.0, 0.6, 1.0]]))
# ĐOẠN I — KIẾM TRONG MIỆNG
NGOAI = PHONG('sang', '#f0d8a8', False)
HAI_C = lambda vl_k=None, hz_k=None: dict(vl=dict(dict(ma=VL4, hd=[dung([0.8, 2.2], 0)], cam=CHAU_CO, bieucam_co=dict(happy=0.6)), **(vl_k or {})), hz=dict(dict(ma=HZ, hd=[dung([0.8, 3.4], 180)], bieucam_co=dict(surprised=0.5)), **(hz_k or {})))
shot('s58', dai=4.0, **NGOAI, nv=HAI_C(), may=[dict(t=0, vi=[2.4, 1.6, 4.6], nhin=[0.8, 1.5, 2.6], fov=42)], thoai=[vl4(0.4, 'Trương Hổ — đa tạ.'), hz(None, 'Ngươi tu công pháp gì vậy? Sao lúc nãy ta nghe thấy kiếm minh?')])
MIENG = [0.8, 1.6, 2.35]
shot('s59', dai=4.6, **NGOAI, hu=[PK([[0, *MIENG], [0.8, *MIENG], [1.6, 0.8, 1.7, 2.9], [4.6, 0.8, 1.7, 2.9]], mau=[[0, 'luc']], co=0.6, tu=0.8), dict(loai='hat-linh', tam=[0.8, 1.7, 2.9], r=0.3, cao=0.3, n=30, mau='do')],
     nv=HAI_C(vl_k=dict(bieucam=[[0.6, dict(aa=1)], [1.4, dict(happy=0.5)]])), cham=[[0.6, 3.2, 0.5]], may=[dict(t=0, vi=[1.9, 1.7, 3.2], nhin=[0.8, 1.65, 2.6], fov=36)])
shot('s60', dai=5.0, **NGOAI, hu=[PK([[0, 0.8, 1.7, 2.9], [3.0, 0.8, 1.7, 2.9], [3.6, *MIENG]], mau=[[0, 'luc']], co=0.6, den=3.6)], nv=HAI_C(hz_k=dict(khong_chop=True, bieucam_co=dict(surprised=1))), may=[cam('hz', goc=-25, xa=0.8, fov=28)],
     thoai=[hz(0.3, 'Đây… đây là phi kiếm của sư phụ ta? Ngươi luyện thành rồi? Ơ — sao lại có mùi máu tanh nặng thế này?', to=1.1)])
shot('s61', dai=5.0, **NGOAI, nv=HAI_C(vl_k=dict(bieucam_co=dict(angry=0.3, relaxed=0.2))), may=[cam(goc=-25, xa=0.7, fov=28)],
     thoai=[dan(0.3, 'Chuyện mùi máu tanh — Vương Lâm cũng khá bực: Tư Đồ Nam đợi huyết luyện xong mới chậm rãi nói — phàm pháp bảo huyết luyện đều toả mùi máu tanh nồng; và sau này giết người càng nhiều, mùi ấy càng nặng.')])
shot('s62', dai=7.0, **NGOAI, nv=HAI_C(hz_k=dict(bieucam_co=dict(happy=0.5, surprised=0.3))), may=[cam('hz', goc=20, xa=1.0, fov=30)],
     thoai=[hz(0.4, 'Vương Lâm — ta phục ngươi rồi. Có thanh kiếm này, kẻ tầm thường khó mà làm hại ngươi. Trọng điểm của nó là thuấn di — tuỳ linh lực chủ nhân nhiều ít mà xa gần khác nhau; nhưng ra đòn bất ngờ thì tuyệt đối là lợi khí giết người.')])
shot('s63', dai=3.6, **NGOAI, nv=HAI_C(hz_k=dict(hd=[dung([0.8, 3.4], 180), di([0.8, 3.4], [3.4, 5.4], 0.8, 2.6), dung([3.4, 5.4], -140, t0=2.6, tu_huong=40, xoay=0.5)])), may=[dict(t=0, vi=[-0.6, 1.6, 5.4], nhin=[1.6, 1.4, 3.6], fov=48)],
     thoai=[hz(2.6, 'Ba ngày nữa là giao dịch hội đầu tháng — ngươi chuẩn bị đi.')])
# ĐOẠN K — VỎ KIẾM
VO_T = [0.3, 1.05, 0.68]
shot('s64', dai=4.6, **PHONG('sang', '#f0d8a8', False), nv=dict(vl=VLq(dict(handL=[0.1, 1.05, 0.38], fingL='cam', head=[0.35, 0, 0]), cam=CHAU_CO + VO_K)), may=[dict(t=0, vi=[0.9, 1.35, 1.1], nhin=VO_T, fov=32)],
     thoai=[dan(0.3, 'Vỏ kiếm này — ngay Tư Đồ Nam cũng tấm tắc lấy làm lạ, không biết là pháp bảo phẩm chất gì. Vương Lâm vốn tưởng vỏ và kiếm là một bộ — luyện xong kiếm nhìn kỹ mới thấy, hai thứ khác nhau.')])
shot('s65', dai=4.0, **PHONG('chieu', '#d8c0a0', False), hu=[dict(loai='hat-linh', tam=VO_T, r=0.18, cao=0.15, n=12, mau='xam')], nv=dict(vl=VLq(dict(handL=[0.1, 1.05, 0.38], fingL='cam', head=[0.35, 0, 0]), cam=CHAU_CO + VO_K)), may=[dict(t=0, vi=[0.75, 1.3, 1.0], nhin=VO_T, fov=30, den=dict(fov=28.2))], hk=dict(loc='saturate(0.6) brightness(0.85)'))
shot('s66', dai=5.0, boicanh='mong-canh', gio='sang', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='vat', ten='vo-kiem', vi=[0, 1.5, -1.5], rot=[0, 0, 1.57], co=3)], nv={}, may=[dict(t=0, vi=[0, 1.5, 1.2], nhin=[0, 1.5, -1.5], fov=40)],
     chu=[dict(text='Tập sau: Đoạt cơ', kieu='giua', tu=3.8, den=5.0)], hk=dict(loc='brightness(1.6) saturate(0.1)', fade_vao=0.8, fade_ra=0.5), am=dict(sfx=[['gio', 0.3, 0.3, 3.0]], nhac='im'))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-37', tieu_de='Tiên Nghịch — Tập 37: Huyết luyện', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
