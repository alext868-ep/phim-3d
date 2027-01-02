# Sinh shot Tập 36 "Khoai nướng" (Chương 78 – đầu 79) theo kich-ban/tap-36.md. Chạy: python shot/tap-36/_viet.py
# Bối cảnh: 'quan-dao' trai đêm sau trận (VL (1.0,·,8.8) TRÁI, Trương Hổ (3.2,·,10.4) PHẢI; tiêu cục nền sau trái quanh (−2.5,·,7); hắc y vòng ngoài phải r≈7)
#   · 'tren-may' đêm · 'dinh-nui' rạng đông (tảng đá ngồi (0,·,0); hai người ngồi cạnh nhau VL trái, TH phải).
import json, os, sys, math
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
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def hz(at, text, **k): return noi('th28', 'hz', at, text, **k)
def vts(at, text, **k): return noi('vts', 'vts', at, text, **k)
VL4, HZ, LT, DS, LLN, VTS, TS, HYN, TH = 'vuong-lam-24t-toc-dai', 'truong-ho-28t', 'lieu-tam', 'duong-sam', 'luu-lao-ngu', 'vuong-tien-sinh', 'tieu-su', 'hac-y-nhan', 'tong-hanh'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VO_TAY = [['vo-kiem', 'leftHand', dict(pos=[0, 0, 0.05], scale=1.2)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
TRAI = dict(boicanh='quan-dao', gio='dem', bc=dict(trai=True))
TOI = dict(loc='brightness(0.78)')
A = [-2.1, 7.1]; HZ_NGA = [-2.8, 6.0]; HZ_V = [0.4, 8.6]   # tiếp vị trí cuối Tập 35
HUONG = lambda p, q: round(math.degrees(math.atan2(q[0] - p[0], q[1] - p[1])))
VLd = lambda *hd, **k: dict(dict(ma=VL4, hd=list(hd) or [dung(A, HUONG(A, HZ_V))], cam=CHAU_CO + VO_TAY), **k)
HZd = lambda *hd, **k: dict(dict(ma=HZ, hd=list(hd) or [dung(HZ_V, HUONG(HZ_V, A))], bieucam_co=dict(angry=0.2)), **k)
LUA = [dict(loai='vat', ten='lo-suoi', vi=[-1.8, 0, 10.8], co=0.6)]
TC_V = [[-2.0, 11.1], [-2.8, 11.9], [-1.6, 12.3], [-3.2, 10.7], [-2.4, 12.9], [-3.6, 12.3], [-1.2, 11.3]]
TC_MA = [LT, DS, LLN, VTS, TS, TS, TS]; TC_ID = ['lt', 'ds', 'lln', 'vts', 't0', 't1', 't2']
def TIEU(**k):
    return {i: dict(dict(ma=m, hd=[dung(v, HUONG(v, HZ_V))], bieucam_co=dict(surprised=0.9, sad=0.5)), **k) for i, m, v in zip(TC_ID, TC_MA, TC_V)}
HYN_V = [[round(math.cos(math.radians(a)) * 7.2, 2), round(9 + math.sin(math.radians(a)) * 7.2, 2)] for a in range(-80, 100, 20)]
def HYN_(**k): return {f'h{i}': dict(dict(ma=HYN, hd=[dung(p, HUONG(p, [0, 9]))], bieucam_co=dict(surprised=0.6)), **k) for i, p in enumerate(HYN_V)}
TH_V = [-4.0, 7.4]
CAU3 = lambda tu=0.0, **k: [dict({'loai': 'hoa-cau', 'nv': 'hz', 'tay': 'tayP', 'tu': tu}, **k)] + [dict(loai='hoa-cau', quanh=['hz', 0.7, 2.4, i * 2.09], tu=tu + 0.1 * i, co=1.0) for i in range(2)]
MAY_TRAI = [dict(t=0, vi=[9, 3.2, 17], nhin=[0.8, 0.9, 9], fov=54)]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **TRAI, hu=[dict(loai='ngoc-phu-9', vi=[2.0, 1.7, 9.8], tu=-3, hang=-2, long=[-1, 3.1, 1.6, 11.0])], nv=dict(vl=VLd()), may=[dict(t=0, vi=[-1.0, 1.9, 13.5], nhin=[2.6, 1.3, 10.4], fov=46)], hk=dict(loc='sepia(0.35) brightness(0.75)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Bằng ngọc phù đan bảo, Vương Lâm giết Bạch Triển — kẻ trước khi chết kịp xưng là đệ tử của Tức Mặc lão nhân.')])
shot('s02', dai=2.6, **TRAI, may=[dict(t=0, vi=[0, 1.5, 16], nhin=[0, 1.5, 9], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 36: Khoai nướng', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — TRƯƠNG HỔ TỈNH
KIEM_TAY = [A[0] + 0.1, 1.25, A[1] + 0.35]
shot('s03', dai=3.0, **TRAI, hu=LUA + [dict(loai='phi-kiem-la', duong=[[0, *KIEM_TAY]], mau=[[0, 'den'], [1.0, 'luc']], run=[[0, 1.0]], co=0.8), dict(loai='loe-diem', vi=KIEM_TAY, tu=0.9, mau='vang', co=0.25)],
     nv=dict(vl=VLd(tt(A, 60, handR=[-0.1, 1.2, 0.3], fingR='chi', handL=[0.1, 1.15, 0.38], fingL='cam'), dung(A, 220, t0=2.0, tu_huong=60, xoay=0.6)), hz=dict(ma=HZ, hd=[dict(hd='ngoi-bet', vi=HZ_NGA, huong=60)], bieucam_co=dict(sad=0.8, blink=0.8))),
     may=[cam(goc=-40, xa=1.3, fov=32)], hk=TOI, am=dict(sfx=[['go', 0.4, 0.2]]))
shot('s04', dai=3.6, **TRAI, hu=LUA, nv=dict(hz=dict(ma=HZ, hd=[dict(hd='ngoi-bet', vi=HZ_NGA, huong=60), dung(HZ_NGA, 40, t0=1.2)], nhin=[[0, 'nv:vl'], [1.6, [A[0] + 0.1, 1.2, A[1] + 0.3]]], bieucam=[[0.4, dict(surprised=0.8)], [2.4, dict(happy=0.7, surprised=0.4)]]), vl=VLd(dung(A, 220))),
     may=[cam('hz', goc=-25, xa=1.1, fov=30)], hk=TOI, thoai=[hz(2.6, 'Hắn… chết rồi?')])
HAI = lambda vl_k=None, hz_k=None: dict(vl=VLd(dung(A, 220), **(vl_k or {})), hz=dict(dict(ma=HZ, hd=[dung(HZ_NGA, 40)], bieucam_co=dict(happy=0.5)), **(hz_k or {})))
shot('s05', dai=3.6, **TRAI, hu=LUA, nv=HAI(vl_k=dict(bieucam_co=dict(happy=0.3))), may=[cam(goc=-25, xa=0.8, fov=28)], hk=TOI, thoai=[vl4(0.4, 'Ừ. Trương Hổ — lúc nãy ngươi không nhận ta, chắc là vì kiêng hắn?')])
shot('s06', dai=4.0, **TRAI, hu=LUA, nv=HAI(hz_k=dict(hd=[tt(HZ_NGA, 40, handR=[-0.05, 1.25, 0.15], fingR='palm'), tt(HZ_NGA, 40, t0=0.4, handR=[-0.05, 1.25, 0.15], fingR='palm', head=[0.2, 0, 0])], bieucam=[[0.4, dict(blink=1)], [2.4, dict(happy=1, surprised=0.4)]])),
     may=[cam('hz', goc=20, xa=0.7, fov=26)], hk=TOI, thoai=[hz(2.6, 'Hắn chết thật rồi!', to=1.15)])
shot('s07', dai=4.0, **TRAI, hu=LUA + CAU3(2.6), nv=HAI(hz_k=dict(hd=[di(HZ_NGA, HZ_V, 0, 1.6), dung(HZ_V, 220, t0=1.6), tt(HZ_V, 220, t0=2.4, handR=[-0.15, 1.35, 0.4], fingR='palm')], bieucam_co=dict(angry=0.4, happy=0.3))),
     may=[cam('hz', goc=-30, xa=1.2, fov=32)], hk=TOI, thoai=[hz(0.2, 'Vương Lâm — đây không phải chỗ nói chuyện. Đợi ta giải quyết hết bọn này — rồi chúng ta ôn chuyện.')])
# ĐOẠN C — GIẾT HẮC Y
HZ3 = lambda **k: HZd(tt(HZ_V, 60, handR=[-0.15, 1.35, 0.4], fingR='palm'), **k)
shot('s08', dai=4.6, **TRAI, hu=LUA + CAU3(-2), nv=dict(TIEU(), hz=HZ3(), vl=VLd()), may=[dict(t=0, vi=[0.6, 1.8, 7.0], nhin=[-2.4, 1.3, 11.8], fov=50)], hk=TOI, thoai=[dan(0.4, 'Những gì họ vừa thấy — cả đời nằm mơ cũng không có.')])
shot('s09', dai=2.6, **TRAI, nv=dict(HYN_(), th=dict(ma=TH, hd=[dict(hd='ngoi-bet', vi=TH_V, huong=60)], bieucam_co=dict(sad=1))), may=[dict(t=0, vi=[2.2, 1.6, 12.6], nhin=[5.4, 1.2, 12], fov=46)], hk=TOI)
shot('s10', dai=2.4, **TRAI, hu=LUA, nv=dict(vl=VLd(bieucam=[[0.8, dict(angry=0.4, aa=0.3)]])), may=[cam(goc=20, xa=0.65, fov=26)], hk=TOI)
NEM = [dict(loai='hoa-cau', vi=[HZ_V[0] + 0.2, 1.6, HZ_V[1]], tu=0, nem=[0.5 + i * 0.25, *[[6, 1.2, 6], [6.8, 1.2, 11], [4.5, 1.2, 15]][i]], co=1.3) for i in range(3)]
shot('s11', dai=3.6, **TRAI, hu=LUA + NEM, nv=dict(HYN_(), hz=HZ3(), vl=VLd()), cham=[[0.4, 2.8, 0.5]], may=MAY_TRAI, hk=dict(TOI, va=[[1.0, 0.2], [1.25, 0.2], [1.5, 0.2]]), am=dict(sfx=[['lua', 0.9, 0.6], ['lua', 1.2, 0.6], ['lua', 1.5, 0.6]]))
DOT = [dict(loai='suong-den', nv=f'h{i}', tu=0.2 + i * 0.12, an=0.5 + i * 0.12) for i in range(len(HYN_V))] + [dict(loai='suong-den', nv='th', tu=1.4, an=1.7)]
LUA_QUET = [dict(loai='loe-diem', vi=[p[0], 1.0, p[1]], tu=0.2 + i * 0.12, mau='vang', co=0.9) for i, p in enumerate(HYN_V)]
shot('s12', dai=4.0, **TRAI, hu=DOT + LUA_QUET, nv=dict(HYN_(), th=dict(ma=TH, hd=[dict(hd='ngoi-bet', vi=TH_V, huong=60)])), cham=[[0.6, 3.2, 0.5]], may=MAY_TRAI, hk=dict(TOI, loe=[[0.4, 0.3]]),
     thoai=[dan(1.6, 'Trước sức mạnh tuyệt đối — số phận phàm nhân như con kiến.')], am=dict(sfx=[['lua', 0.2, 0.8, 2.4]]))
CHAU = [dict(loai='suong-mau', diem=[], chau=[HZ_V[0] - 0.2 + i * 0.3, 2.1 + (i % 2) * 0.2, HZ_V[1] + 0.3], tu_chau=-1, nuot=[1.4 + i * 0.3, 'hz'], den=3.6) for i in range(3)]
shot('s13', dai=3.6, **TRAI, hu=CHAU, nv=dict(hz=HZd(dung(HZ_V, 60), tt(HZ_V, 60, t0=1.2, head=[-0.25, 0, 0]), bieucam=[[1.2, dict(aa=0.8)], [2.6, dict(happy=0.4)]])), may=[cam('hz', goc=-30, xa=1.2, fov=32)], hk=TOI)
shot('s14', dai=3.6, **TRAI, hu=LUA + [dict(loai='khoi', vi=[-2.4, 0.5, 11.8], cao=1.6, n=10, co=0.1, a=0.3)], nv=TIEU(khong_chop=True, bieucam_co=dict(surprised=1, sad=0.8)), may=[dict(t=0, vi=[0.2, 1.7, 8.6], nhin=[-2.4, 1.4, 11.8], fov=42)], hk=TOI)
shot('s15', dai=2.6, **TRAI, hu=LUA + CAU3(0.3), nv=dict(hz=HZd(dung(HZ_V, 60), dung(HZ_V, -100, t0=0.4, tu_huong=60, xoay=0.6), tt(HZ_V, -100, t0=1.0, handR=[-0.15, 1.35, 0.4], fingR='palm'))), may=[cam('hz', goc=30, xa=1.3, fov=32)], hk=TOI)
HZ_TC = lambda **k: HZd(tt(HZ_V, -100, handR=[-0.15, 1.35, 0.4], fingR='palm'), **k)
shot('s16', dai=2.6, **TRAI, hu=LUA + CAU3(-2), nv=dict(vl=VLd(khong_chop=True, bieucam_co=dict(angry=0.7))), may=[cam(goc=-25, xa=0.6, fov=26)], hk=TOI, thoai=[vl4(0.3, 'Trương Hổ — đừng giết nữa!', to=1.1)])
shot('s17', dai=6.0, **TRAI, hu=LUA + CAU3(-2), nv=dict(hz=HZ_TC(nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.5)), vl=VLd()), may=[cam('hz', goc=-25, xa=1.0, fov=30)], hk=TOI,
     thoai=[hz(0.3, 'Bọn này không giết — chỉ sợ về nói bậy. Người ngươi vừa giết là sư tôn ta — đệ tử thứ sáu của Tức Mặc lão nhân. Nếu truy ra — ngươi và ta khó thoát chết.')])
shot('s18', dai=4.0, **TRAI, hu=LUA, nv=dict(TIEU(), vts=dict(ma=VTS, hd=[tt(TC_V[3], HUONG(TC_V[3], HZ_V), tay='om-quyen', spine=[0.35, 0, 0])], bieucam_co=dict(sad=0.8, angry=0.2))), may=[cam('vts', goc=-25, xa=1.1, fov=30)], hk=TOI,
     thoai=[vts(0.3, 'Hai vị tiên trưởng — chúng tôi xin thề tuyệt đối không nói bậy, tôi……', to=1.05)])
shot('s19', dai=5.0, **TRAI, hu=LUA + CAU3(-2), nv=dict(hz=HZ_TC(nhin=[[0, 'nv:vts'], [1.0, 'nv:vl']], bieucam=[[0.4, dict(happy=0.4, angry=0.6)]]), vl=VLd(), vts=dict(ma=VTS, hd=[dung(TC_V[3], HUONG(TC_V[3], HZ_V))])), may=[cam('hz', goc=25, xa=0.7, fov=26)], hk=TOI,
     thoai=[hz(0.5, 'Không nói bậy? Lúc ấy không do ngươi đâu — rút hồn phách ngươi ra tế luyện, chuyện gì cũng rõ ràng cả.')])
# ĐOẠN D — HOÁ THẦN THUẬT
LO = lambda t_len=0.6: {i: dict(ma=m, hd=[dung(v, HUONG(v, A)), dict(hd='dung-kiem', t0=t_len, duong=[[t_len, v[0], 0, v[1]], [t_len + 1.6, A[0] - 2.6 + j * 0.5, 0.9, A[1] - 1.4 - (j % 2) * 0.6], [9, A[0] - 2.6 + j * 0.5, 0.9, A[1] - 1.4 - (j % 2) * 0.6]], lech=HUONG(v, A) - 0)], bieucam_co=dict(surprised=1, sad=0.7)) for j, (i, m, v) in enumerate(zip(TC_ID, TC_MA, TC_V))}
shot('s20', dai=3.6, **TRAI, hu=LUA, nv=dict(LO(), vl=VLd(dung(A, 220), tt(A, 220, t0=0.3, handR=[-0.15, 1.4, 0.5], fingR='palm'))), cham=[[0.6, 2.6, 0.5]], may=[dict(t=0, vi=[1.6, 1.8, 7.6], nhin=[-2.6, 1.6, 9.0], fov=54)], hk=TOI)
LO_XONG = {i: dict(ma=m, hd=[tt([A[0] - 2.6 + j * 0.5, A[1] - 1.4 - (j % 2) * 0.6], 40, cao=0.9, head=[0.15, 0, 0])], bieucam_co=dict(surprised=0.8)) for j, (i, m) in enumerate(zip(TC_ID, TC_MA))}
shot('s21', dai=2.4, **TRAI, hu=LUA + CAU3(-2, den=0.8), nv=dict(hz=HZ_TC(hd=[tt(HZ_V, -100, handR=[-0.15, 1.35, 0.4], fingR='palm'), dung(HZ_V, -100, t0=0.8), di(HZ_V, [HZ_V[0] + 0.8, HZ_V[1] + 0.2], 1.0, 2.0)])), may=[cam('hz', goc=-20, xa=1.2, fov=30)], hk=TOI)
shot('s22', dai=5.0, **TRAI, hu=LUA, nv=dict(vl=VLd(tt(A, 220, handR=[-0.1, 1.25, 0.35], fingR='cam'), cam=CHAU_CO + VO_TAY + [['ngoc-gian', 'rightHand', dict(pos=[0, 0.02, 0.04])]])), may=[cam(bo='tayP', goc=-30, xa=1.0, fov=32)], hk=TOI,
     thoai=[dan(0.3, 'Ngọc giản này — năm xưa ở Hằng Nhạc, cùng Vương Hạo dự giao dịch hội, cậu đổi được với Trương Cuồng: toàn bộ khẩu quyết Ngưng Khí tầng bốn tới tầng chín.')])
shot('s22b', dai=1.2, boicanh='hau-son', gio='chieu', bc=dict(sap=False), nv=dict(vl=dict(ma='vuong-lam-15t', hd=[dung([-0.5, 0], 90)]), tc=dict(ma='truong-cuong', hd=[dung([0.6, 0], -90)])), may=[dict(t=0, vi=[0, 1.5, 2.6], nhin=[0, 1.3, 0], fov=40)], hk=VA())
shot('s23', dai=4.0, **TRAI, hu=LUA + [dict(loai='loe-diem', vi=[A[0], 1.62, A[1]], tu=0.6, mau='xam2', co=0.15)], nv=dict(vl=VLd(tt(A, 220, handR=[-0.05, 1.62, 0.12], fingR='cam', head=[0.1, 0, 0]), cam=CHAU_CO + VO_TAY + [['ngoc-gian', 'rightHand', dict(pos=[0, 0.02, 0.04])]], bieucam=[[0.4, dict(blink=1)]])),
     may=[cam(goc=-20, xa=0.8, fov=28)], hk=TOI, chu=[dict(text='Hoá thần thuật', kieu='goc', tu=1.6, den=3.8)], thoai=[dan(0.4, 'Cậu nhớ mang máng trong đó có một pháp thuật tên hoá thần thuật — có thể xoá đi ký ức người khác.')])
MAT_VL = [A[0] - 0.02, 1.62, A[1] - 0.08]
shot('s24', dai=4.6, **TRAI, hu=LUA + [dict(loai='loe-diem', vi=[MAT_VL[0] - 0.03, MAT_VL[1], MAT_VL[2]], tu=1.2 + d, mau='lam', co=0.06) for d in (0, 0.6, 1.2, 1.8)] + [dict(loai='loe-diem', vi=[MAT_VL[0] + 0.03, MAT_VL[1], MAT_VL[2]], tu=1.2 + d, mau='lam', co=0.06) for d in (0, 0.6, 1.2, 1.8)],
     nv=dict(vl=VLd(khong_chop=True, bieucam_co=dict(angry=0.4))), cham=[[0.6, 3.6, 0.5]], may=[cam(goc=-5, xa=0.45, fov=24)], hk=TOI)
MAT_LAM = [dict(loai='loe-diem', vi=[A[0] - 2.6 + j * 0.5, 2.55, A[1] - 1.4 - (j % 2) * 0.6], tu=0.8 + r * 0.7, mau='lam', co=0.1) for j in range(7) for r in range(3)]
NGA = {i: dict(ma=m, hd=[tt([A[0] - 2.6 + j * 0.5, A[1] - 1.4 - (j % 2) * 0.6], 40, cao=0.9, head=[0.15, 0, 0]), dict(hd='nga', t0=3.0 + (j % 3) * 0.2, vi=[A[0] - 2.6 + j * 0.5, A[1] - 1.4 - (j % 2) * 0.6], huong=40, day=99)], bieucam=[[0.6, dict(relaxed=0.6, blink=0.3)], [3.0, dict(blink=1)]]) for j, (i, m) in enumerate(zip(TC_ID, TC_MA))}
shot('s25', dai=4.6, **TRAI, hu=LUA + MAT_LAM, nv=NGA, cham=[[0.6, 3.8, 0.5]], may=[dict(t=0, vi=[0.8, 2.2, 8.2], nhin=[-3.0, 1.8, 5.6], fov=54)], hk=TOI)
S[-1]['nv']['vts']['hd'][1]['t0'] = 3.9; S[-1]['nv']['vts']['bieucam'] = [[0.6, dict(sad=0.6)], [3.6, dict(blink=1)]]
NAM = {i: dict(ma=m, hd=[dict(hd='nga', vi=[A[0] - 2.6 + j * 0.5, A[1] - 1.4 - (j % 2) * 0.6], huong=40, day=99, t0=-9)], bieucam_co=dict(blink=1)) for j, (i, m) in enumerate(zip(TC_ID, TC_MA))}
shot('s26', dai=3.0, **TRAI, hu=LUA, nv=dict(hz=HZd(dung([HZ_V[0] + 0.8, HZ_V[1] + 0.2], 240), bieucam=[[0.4, dict(sad=0.5)], [1.4, dict(aa=0.3)], [2.2, dict(sad=0.4)]])), may=[cam('hz', goc=-20, xa=0.7, fov=26)], hk=TOI)
shot('s27', dai=3.6, **TRAI, hu=LUA + [dict(loai='vet-sang', a=[A[0], 3, A[1]], b=[-40, 40, -30], tu=0.8, mau='lam2'), dict(loai='loe-diem', vi=[HZ_V[0] + 0.8, 0.1, HZ_V[1] + 0.2], tu=1.8, mau='vang', co=0.4)],
     nv=dict(NAM, vl=VLd(dung(A, 220), dict(hd='dung-kiem', t0=0.6, duong=[[0.6, A[0], 0, A[1]], [1.6, A[0] - 6, 10, A[1] - 6]], lech=-120)), hz=HZd(dung([HZ_V[0] + 0.8, HZ_V[1] + 0.2], 240), dict(hd='dung-kiem', t0=2.2, duong=[[2.2, HZ_V[0] + 0.8, 0, HZ_V[1] + 0.2], [3.6, HZ_V[0] - 6, 9, HZ_V[1] - 7]], lech=-120))),
     may=[dict(t=0, vi=[2.6, 1.6, 11.8], nhin=[-1.5, 2.0, 7.5], fov=58, den=dict(nhin=[-5, 7, 3]))], hk=TOI, am=dict(sfx=[['vut', 0.7, 0.5], ['vut', 2.3, 0.4]]))
# ĐOẠN E — ĐỈNH NÚI, KHOAI NƯỚNG
shot('s28', dai=3.6, boicanh='tren-may', gio='trang-dem', hu=[dict(loai='vet-sang', a=[20, 6, 0], b=[-30, 7, 4], tu=0.2, mau='lam2'), dict(loai='vet-sang', a=[22, 5.6, 1], b=[-24, 6.4, 5], tu=0.7, mau='vang')], nv={}, may=[dict(t=0, vi=[0, 8, 14], nhin=[4, 6, 0], fov=58, den=dict(nhin=[-6, 6, 2]))])
DNR = dict(boicanh='dinh-nui', gio='sang-suong', bc=dict(r=4.5))
DNS = dict(boicanh='dinh-nui', gio='sang', bc=dict(r=4.5))
GHE_HZ = [dict(loai='ghe', vi=[1.0, 0, 0.2], cao=0.4)]
shot('s29', dai=3.6, **DNR, nv=dict(hz=dict(ma=HZ, hd=[dict(hd='dung-kiem', duong=[[0, -8, 8, -6], [1.6, 1.2, 0, 0.6], [3.6, 1.2, 0, 0.6]], lech=60)], bieucam_co=dict(sad=0.4, aa=0.4)), vl=dict(ma=VL4, hd=[dict(hd='dung-kiem', duong=[[0.6, -8, 9, -4], [2.2, -0.2, 0, 0.6], [3.6, -0.2, 0, 0.6]], lech=60)], cam=CHAU_CO)),
     may=[dict(t=0, vi=[2.5, 1.8, 5.2], nhin=[0.4, 1.0, 0.2], fov=50)], am=dict(sfx=[['vut', 0.2, 0.4], ['vut', 1.0, 0.4]]))
KHOAI_HZ = [['khoai', 'rightHand', dict(pos=[0, 0.02, 0.04], scale=0.7)]]
KHOI_K = lambda nv='vl': dict(loai='khoi', vi=[0, 1.0, 0.3], cao=0.3, n=6, co=0.02, a=0.2)
VLn = lambda **k: dict(dict(ma=VL4, hd=[ngoi([0, 0.45, 0], 90, 'dui')], cam=CHAU_CO), **k)
HZn = lambda **k: dict(dict(ma=HZ, hd=[ngoi([1.0, 0.4, 0.2], 90, 'an')], cam=KHOAI_HZ, bieucam_co=dict(happy=0.4)), **k)
shot('s30', dai=4.0, **DNR, hu=GHE_HZ, nv=dict(hz=dict(ma=HZ, hd=[dung([1.2, 0.6], -90), ngoi([1.0, 0.4, 0.2], -60, 'dui', t0=0.8), tt([1.0, 0.2], -60, t0=1.8, cao=0, handR=[-0.2, 1.0, 0.45], fingR='cam')], cam=KHOAI_HZ, bieucam_co=dict(happy=0.6)), vl=dict(ma=VL4, hd=[dung([-0.2, 0.6], 90)], cam=CHAU_CO)),
     may=[cam('hz', goc=-30, xa=1.2, fov=32)], thoai=[hz(2.2, 'Ta nướng đấy — ngươi xem vị thế nào.')])
S[-1]['nv']['hz']['hd'] = [dung([1.2, 0.6], -90), ngoi([1.0, 0.4, 0.2], -60, 'dui', t0=0.8, p=dict(handR=[-0.25, 0.85, 0.45], fingR='cam'))]
KHOAI_VL = [['khoai', 'rightHand', dict(pos=[0, 0.02, 0.04], scale=0.7)]]
shot('s31', dai=5.0, **DNR, hu=GHE_HZ + [dict(loai='khoi', vi=[0.35, 1.05, 0.05], cao=0.35, n=6, co=0.02, a=0.25)], nv=dict(vl=VLn(hd=[ngoi([0, 0.45, 0], 90, 'dui', p=dict(handR=[-0.05, 0.95, 0.35], fingR='cam', head=[0.3, 0, 0]))], cam=CHAU_CO + KHOAI_VL)),
     may=[dict(t=0, vi=[0.95, 1.45, -0.55], nhin=[0.35, 1.0, 0.05], fov=34)], thoai=[dan(0.4, 'Khoảnh khắc ấy — như quay về mười năm trước: hai thiếu niên quen nhau trong gian phòng của ký danh đệ tử Hằng Nhạc.')])
shot('s31b', dai=2.0, boicanh='trong-nha', gio='chieu', bc={'cuaSang': '#f0d8a8', 'den': False, 'tuongTruoc': True}, nv=dict(vl=dict(ma='vuong-lam-15t', hd=[ngoi([-0.9, 0.48, -1.0], 90)]), hz=dict(ma='truong-ho', hd=[ngoi([-0.9, 0.48, -1.9], 90)], bieucam_co=dict(happy=0.6))),
     may=[dict(t=0, vi=[0.9, 1.3, -1.4], nhin=[-0.9, 1.0, -1.4], fov=44)], hk=VA())
HAI_N = lambda vl_k=None, hz_k=None: dict(vl=VLn(**{'cam': CHAU_CO + KHOAI_VL, **(vl_k or {})}), hz=HZn(**(hz_k or {})))
MAY_HAI = [dict(t=0, vi=[3.2, 1.4, -1.4], nhin=[0.5, 1.0, 0.1], fov=40)]
shot('s32', dai=6.0, **DNR, hu=GHE_HZ, nv=HAI_N(), may=[cam('hz', goc=-25, xa=1.0, fov=30)], thoai=[hz(0.4, 'Năm ấy rời Hằng Nhạc, ta không về nhà — cứ thế lang bạt khắp nơi, định tìm môn phái tu tiên khác.')])
shot('s32b', dai=1.4, boicanh='duong-lang', gio='may-xam', hu=[dict(loai='mua', tu=0)], nv=dict(hz=dict(ma='truong-ho', mau=[0.6, 0.6, 0.6], hd=[di([-3, 0], [3, 0.4], 0, 1.4)], bieucam_co=dict(sad=0.8))), may=[dict(t=0, vi=[0, 1.4, 5], nhin=[0, 1.0, 0], fov=44)], hk=VA())
shot('s33', dai=6.0, **DNR, hu=GHE_HZ, nv=HAI_N(hz_k=dict(bieucam_co=dict(happy=0.5))), may=[cam('hz', goc=20, xa=0.9, fov=30)], thoai=[hz(0.3, 'Rồi cơ duyên xảo hợp — ăn phải một cây linh thảo, không hay biết mà tới Ngưng Khí tầng một. Cũng nhờ cuốn sổ nhỏ của Hoàng Thử Lang cả.')])
shot('s33b', dai=1.0, boicanh='hnp-khu', gio='chieu', bc=dict(nhaNam=False), nv=dict(h=dict(ma='hoang-thu-lang', hd=[tt([0, 0], 30, handR=[-0.1, 1.1, 0.35], fingR='cam')], cam=[['sach', 'rightHand', dict(pos=[0, 0.02, 0.04])]], bieucam_co=dict(happy=0.5))), may=[cam('h', goc=-20, xa=1.0, fov=32)], hk=VA())
shot('s34', dai=7.0, **DNR, hu=GHE_HZ, nv=HAI_N(hz_k=dict(bieucam_co=dict(sad=0.6, angry=0.3))), may=[cam('hz', goc=-25, xa=1.0, fov=30)],
     thoai=[hz(0.3, 'Sau đó gặp Bạch Triển — chính là sư tôn ta. Hắn thấy ta có tầng một, không giết, mà nhận làm đệ tử — để đi thu gom tinh huyết phàm nhân cho hắn. Hắn còn gieo độc vật trong người ta — sống chết do hắn.')])
shot('s34b', dai=1.2, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='gan-xanh', nv='h', tu=0.3, chi=0.8, mau=[0.1, 0.05, 0.1])], nv=dict(b=dict(ma='bach-trien', mau=[0.3, 0.3, 0.32], hd=[tt([0.5, 0], -90, handR=[-0.05, 1.3, 0.45], fingR='palm')]), h=dict(ma='truong-ho', hd=[dung([-0.3, 0], 90)], bieucam_co=dict(sad=1))),
     may=[dict(t=0, vi=[0, 1.4, 3.0], nhin=[0, 1.3, 0], fov=44)], hk=VA(loc='brightness(0.7) saturate(0.4)'))
shot('s35', dai=5.0, **DNR, hu=GHE_HZ, nv=HAI_N(hz_k=dict(bieucam=[[0, dict(sad=0.5)], [3.0, dict(happy=0.5, sad=0.3)]])), may=[cam('hz', goc=20, xa=0.7, fov=26)],
     thoai=[hz(0.3, 'Lúc nãy ta không nhận ngươi — là vì hắn ở quanh đó. May mà ngươi giết hắn. Hắn chết — độc vật cũng chết theo. Ta… rốt cuộc cũng được giải thoát.')])
shot('s36', dai=4.0, **DNR, hu=GHE_HZ, nv=HAI_N(vl_k=dict(bieucam_co=dict(sad=0.4))), may=[cam(goc=-25, xa=0.7, fov=28)], thoai=[dan(0.3, 'Trương Hổ kể sơ lược, như nhẹ tênh — nhưng thần sắc ẩn nỗi u buồn, lộ ra mười năm gian khổ.')])
# ĐOẠN F — PHI KIẾM & TỨC MẶC (nắng lên dần)
shot('s37', dai=6.0, **DNS, hu=GHE_HZ, nv=HAI_N(hz_k=dict(nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.4, surprised=0.3))), may=[cam('hz', goc=-25, xa=1.0, fov=30)],
     thoai=[hz(0.3, 'Vương Lâm — chúng ta sắp mười năm không gặp rồi nhỉ? Ngươi giết được sư tôn ta — chắc đã Trúc Cơ rồi? Phi kiếm của hắn rất lợi hại; hắn từng nói bây giờ chỉ phát huy được hai phần năm uy lực — thế mà dưới Trúc Cơ đã không ai địch nổi.')])
shot('s38', dai=3.0, **DNS, hu=GHE_HZ, nv=HAI_N(vl_k=dict(nhin=[[0, 'nv:hz']])), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[vl4(0.3, 'Chưa Trúc Cơ. Phi kiếm này lai lịch ra sao — ngươi biết không?')])
shot('s39', dai=6.0, **DNS, hu=GHE_HZ, nv=HAI_N(hz_k=dict(bieucam=[[0, dict(surprised=0.6)], [1.0, dict(relaxed=0.3)]])), may=[cam('hz', goc=25, xa=1.0, fov=30)],
     thoai=[hz(0.6, 'Hình như hắn từng nhắc một lần — nói là được trong một sơn động, nhờ cơ duyên trời lớn; hắn coi như trân bảo. À — còn cái vỏ kiếm nữa, cũng là bảo vật — sư tôn để ý vỏ kiếm gấp mấy lần phi kiếm.')])
shot('s40', dai=4.0, **DNS, hu=GHE_HZ, nv=HAI_N(), may=[cam('hz', goc=-20, xa=0.7, fov=26)], thoai=[hz(0.3, 'Hai thứ này — nghe sư tôn nói, ngoài hắn ra, trừ phi tới Kết Đan, không ai tế luyện lại được.')])
shot('s41', dai=3.6, **DNS, hu=GHE_HZ, nv=HAI_N(vl_k=dict(bieucam_co=dict(relaxed=0.2, angry=0.2))), may=MAY_HAI, thoai=[vl4(0.4, 'Kể ta nghe về Tức Mặc lão nhân — để còn phòng bị.')])
shot('s42', dai=7.0, **DNS, hu=GHE_HZ, nv=HAI_N(hz_k=dict(bieucam_co=dict(sad=0.3, angry=0.3))), may=[cam('hz', goc=-25, xa=1.0, fov=30)],
     thoai=[hz(0.3, 'Tức Mặc lão nhân là tán tu, nghe nói đã tới Kết Đan. Bênh đệ tử nhất. Lần này Bạch Triển chết — hắn nhất định truy xét. Ngươi tốt nhất về ngay Hằng Nhạc. Ta thì chẳng sao — cùng lắm tới Đằng gia thành trốn; Tức Mặc chắc cũng không dám làm càn ở đó — ta không ra ngoài là không nguy.')])
shot('s42b', dai=1.2, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='suong-den', nv='tm', tu=-5, an=99), dict(loai='loe-diem', vi=[0, 1.65, 0.1], tu=0.5, mau='do', co=0.1)], nv=dict(tm=dict(ma='tam-to', mau=[0.3, 0.3, 0.3], hd=[dung([0, 0], 0)])), may=[dict(t=0, vi=[0, 1.6, 3.2], nhin=[0, 1.5, 0], fov=40)], hk=VA(loc='brightness(0.7) saturate(0.3)'))
shot('s43', dai=2.6, **DNS, hu=GHE_HZ, nv=HAI_N(vl_k=dict(bieucam_co=dict(sad=0.4, happy=0.2))), may=[cam(goc=20, xa=0.65, fov=26)], thoai=[vl4(0.3, 'Hằng Nhạc — đã danh tồn thực vong rồi.')])
shot('s44', dai=5.0, **DNS, hu=GHE_HZ, nv=HAI_N(hz_k=dict(bieucam=[[0, dict(surprised=0.5)], [0.8, dict(happy=0.4)]])), may=[cam('hz', goc=-25, xa=1.0, fov=30)],
     thoai=[hz(0.5, 'Chuyện ấy ta có nghe — bốn năm trước Huyền Đạo Tông cướp sơn môn Hằng Nhạc. Nhưng đệ tử Hằng Nhạc chẳng phải đã di dời rồi sao? Sao — ngươi không ở trong đoàn di dời?')])
shot('s45', dai=2.6, **DNS, hu=GHE_HZ, nv=HAI_N(vl_k=dict(nhin=[[0, [-6, 1.2, 4]]], bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-20, xa=0.7, fov=28)], thoai=[vl4(0.6, 'Đằng gia thành — là chỗ nào?')])
# ĐOẠN G — ĐẰNG GIA THÀNH
shot('s46', dai=3.0, **DNS, hu=GHE_HZ, nv=HAI_N(hz_k=dict(hd=[ngoi([1.0, 0.4, 0.2], 90, 'an'), ngoi([1.0, 0.4, 0.2], 90, 'an', t0=0.8, p=dict(handR=[-0.05, 1.45, 0.15], fingR='cam', head=[-0.15, 0, 0]))], bieucam=[[0.8, dict(aa=1)], [2.0, dict(happy=0.6)]])), may=[cam('hz', goc=20, xa=0.8, fov=28)], am=dict(sfx=[['go', 1.0, 0.2]]))
shot('s47', dai=7.0, **DNS, hu=GHE_HZ, nv=HAI_N(hz_k=dict(cam=[], bieucam_co=dict(happy=0.4))), may=[cam('hz', goc=-25, xa=1.0, fov=30)], chu=[dict(text='Đằng gia thành', kieu='goc', tu=0.6, den=3.0)],
     thoai=[hz(0.3, 'Đằng gia thành — là một gia tộc tu chân khá lớn ở phương bắc, nghe nói có cao thủ Nguyên Anh. Tu sĩ muốn vào thành phải nộp một khối hạ phẩm linh thạch; ở lại thì mỗi tháng một khối trung phẩm linh thạch. Mấy năm nay ta ngầm vét được ít linh thạch — chắc đủ ở nửa năm.')])
shot('s47b', dai=1.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='vat', ten='linh-thach', vi=[-0.2, 1.3, 0], co=1.0), dict(loai='vat', ten='linh-thach', vi=[0.25, 1.3, 0], co=1.8), dict(loai='loe-diem', vi=[0.25, 1.35, 0], tu=0.1, mau='lam2', co=0.2)], nv={}, may=[dict(t=0, vi=[0, 1.4, 1.2], nhin=[0, 1.3, 0], fov=36)], hk=VA(loc='brightness(1)'))
shot('s48', dai=3.0, **DNS, hu=GHE_HZ, nv=HAI_N(vl_k=dict(hd=[ngoi([0, 0.45, 0], 90, 'dui', p=dict(handR=[-0.05, 1.42, 0.12], fingR='cam'))], cam=CHAU_CO)), may=[cam(goc=-25, xa=0.7, fov=28)], thoai=[vl4(0.4, 'Trương Hổ — trong Đằng gia thành có giao dịch hội không?')])
shot('s49', dai=4.0, **DNS, hu=GHE_HZ, nv=HAI_N(hz_k=dict(cam=[], bieucam_co=dict(happy=0.5))), may=[cam('hz', goc=20, xa=0.9, fov=30)], thoai=[hz(0.3, 'Có chứ — mỗi tháng một lần lớn, tu sĩ quanh vùng đều tới. Ngươi muốn đổi đồ?')])
shot('s50', dai=5.0, **DNS, hu=GHE_HZ, nv=HAI_N(vl_k=dict(cam=CHAU_CO, bieucam_co=dict(happy=0.7)), hz_k=dict(cam=[], bieucam=[[2.6, dict(surprised=0.5)], [3.4, dict(happy=1)]])), may=MAY_HAI,
     chu=[dict(text='Tập sau: Đằng gia thành', kieu='giua', tu=3.8, den=5.0)], hk=dict(fade_ra=0.5), thoai=[vl4(0.3, 'Sao — không hoan nghênh ta đi cùng à? Ta không có mấy linh thạch — trông cả vào ngươi đấy.')], am=dict(sfx=[['cuoi-xa', 3.4, 0.5]], nhac='lang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-36', tieu_de='Tiên Nghịch — Tập 36: Khoai nướng', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
