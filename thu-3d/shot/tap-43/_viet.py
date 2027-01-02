# Sinh shot Tập 43 "Hàn đan" (cuối Chương 89 – Chương 90) theo kich-ban/tap-43.md. Chạy: python shot/tap-43/_viet.py
# Bối cảnh: 'phe-tich' — chỗ ở VL (phòng sập: vách đá hai bên + sau lưng) ở (0,·,0), VL ngồi quay +z; sâu phế tích về −z/phải; tháp thạch châu (0,·,−26).
# Nội công nhìn xuyên thân: hiệu ứng mới 'than-trong' (vẽ đè lên người: khí đoàn, xoáy, hố đen, hoà, điểm lam, tinh thể → hàn đan, xúc tu, nứt, khí hải bụp).
# Hàn khí nghìn trượng: hiệu ứng mới 'trieu-han' (màn lam xoáy dồn về một điểm, vùng chân không). Quan tài + bàn tay khô: phe-tich bc.quan_tai.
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
def nghi(at, text): return noi('vl4', 'vl', at, text, nghi=True)
VL27, QN, DHN = 'vuong-lam-27t-truc-co', 'lam-phu-quai-nhan', 'dang-hoa-nguyen'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
PHONG = [[-1.9, 0, 0], [1.9, 0.2, 0], [0, -1.9, 90]]
PT = lambda gio='sang-suong', han=0.3, **bc: dict(boicanh='phe-tich', gio=gio, bc=dict(dict(han=han, tuong=PHONG), **bc))
NGAY = dict(PT('sang-suong', 0.2), dienanh=dict(preset='may-xam'))
DEM = dict(loc='brightness(1.2) saturate(0.8) hue-rotate(-12deg)')
TRONG = dict(loc='brightness(0.75) saturate(0.7) contrast(1.15)')  # cảnh nhìn xuyên thân: tối nền cho nội công nổi
VLn = lambda *p, **k: dict(dict(ma=VL27, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(p[0]) if p else None)], cam=CHAU_CO), **k)
DAU = lambda *t: dict(bieucam=[[x, dict(angry=0.9, sad=0.6, blink=0.7)] for x in t] or [[0, dict(angry=0.9, sad=0.6, blink=0.7)]])
TT = lambda *pha, vi='hong', **k: dict({'loai': 'than-trong', 'nv': 'vl', 'vi': vi, 'pha': [list(p) for p in pha]}, **k)
CAN_BUNG = lambda goc=15, xa=0.55, fov=30: dict(t=0, vi=dict(nv='vl', bo='nguc', goc=goc, xa=0.45 + xa, cao=-0.12), nhin=dict(nv='vl', bo='nguc', lech=[0, -0.22, 0]), fov=fov)  # cận bụng: đặt theo ngực, nhìn hạ xuống bụng (ngồi xếp bằng, hông sát đất)
CAN_THAN = lambda goc=20: dict(t=0, vi=dict(nv='vl', bo='nguc', goc=goc, xa=1.35, cao=-0.15), nhin=dict(nv='vl', bo='nguc', lech=[0, -0.18, 0]), fov=36)
HAN = lambda r=6, **k: dict({'loai': 'trieu-han', 'tam': [0, 0.8, 0], 'r': r}, **k)
SUONG_BUNG = [dict(loai='hat-linh', tam=[0, 0.75, 0.2], r=0.3, cao=0.3, n=40, mau='trang'), dict(loai='suong-gia', nv='vl', tu=0.6)]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **PT('sang-suong', 0.5, tuong=[]), nv=dict(qn=dict(ma=QN, hd=[tt([0, -1.2], 20, handR=[-0.3, 1.9, 0.0], handL=[0.3, 1.9, 0.0], fingR='palm', fingL='palm')], bieucam_co=dict(angry=0.5))),
     hu=[dict(loai='vat', ten='tang-da', vi=[0, 2.6, -1.2], co=2.6)], may=[dict(t=0, vi=[1.6, 0.9, 2.6], nhin=[0, 1.8, -1.2], fov=54)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm đánh một trận với quái nhân da lam, rồi chia đôi phế tích với nó — và được tặng một pháp bảo ảo thuật chuyên để hù người.')])
shot('s02', dai=2.6, **PT(), may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 43: Hàn đan', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — TẦNG MỘT
shot('s03', dai=4.0, **NGAY, hu=[TT((0, 'doan', dict(r=0.07, mau=[0.2, 0.4, 0.95])))], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[CAN_THAN(25)], hk=TRONG, chu=[dict(text='Hai tháng', kieu='goc', tu=0.6, den=3.6)],
     thoai=[dan(0.3, 'Hai tháng trôi qua. Hai tháng thổ nạp hàn khí — trong người đã thành một khí đoàn âm hàn đặc quánh. Vương Lâm chuẩn bị — xung khiếu lần đầu.')])
# s04 minh hoạ ba khiếu: thân trong suốt ba điểm, đan điền vỡ – lập ba lần
KHIEU = [TT((0, 'doan', dict(r=0.07, mau=[0.5, 0.8, 1])), vi='dau', co=0.03), TT((0, 'doan', dict(r=0.08, mau=[0.5, 0.8, 1])), vi='nguc', co=0.03),
         TT((0, 'doan', dict(r=0.06)), (1.6, 'diem', dict(r=0.08)), (2.6, 'doan', dict(r=0.07)), (3.6, 'diem', dict(r=0.08)), (4.6, 'doan', dict(r=0.08)), (5.6, 'diem', dict(r=0.09)), (6.6, 'tinh-the', dict(r=0.1)))]
shot('s04', dai=8.0, **NGAY, hu=KHIEU, nv=dict(vl=VLn(mau=[0.35, 0.4, 0.5], bieucam_co=dict(blink=1))), may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=10, xa=1.9, cao=0.1), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.05, 0]), fov=36)], hk=dict(loc='brightness(0.55) saturate(0.4) contrast(1.2)'),
     chu=[dict(text='Đan điền · Khí hải · Tổ khiếu', kieu='goc', tu=1.0, den=7.6)],
     thoai=[dan(0.3, 'Ba huyệt khiếu: đan điền ở bụng dưới, khí hải ở ngực, tổ khiếu ở đầu. Mỗi chỗ phải vỡ — lập ba lần tuần hoàn mới thành hàn đan. Chẳng hạn đan điền: tu thành tầng một thì khai khiếu; muốn tầng hai — đan điền phải vỡ trước rồi mở lại. Hoàng Tuyền Thăng Khiếu Quyết chú trọng: không phá không lập — phá trước lập sau.')])
shot('s05', dai=3.6, **NGAY, hu=[TT((0, 'doan', dict(r=0.07, mau=[0.2, 0.4, 0.95])), (1.6, 'xoay', dict(r=0.07, toc=1.2)))], nv=dict(vl=VLn(bieucam=[[0, dict(relaxed=0.3)], [1.4, dict(blink=1)]])), may=[cam(goc=-25, xa=0.8, fov=28)])
shot('s06', dai=5.0, **NGAY, hu=[dict(loai='hat-linh', tam=[0, 1.5, 0.1], r=0.2, cao=0.4, n=16, mau='trang')], nv=dict(vl=VLn(dict(spine=[0.15, 0, 0]), **DAU(0), khong_chop=True)), cham=[[0, 5, 0.6]], may=[cam(goc=15, xa=0.6, fov=28)], hk=dict(rung=[[0.6, 4]]), am=dict(sfx=[['tim', 0.2, 0.3, 4.8]]),
     thoai=[dan(0.4, 'Cậu thuộc lòng công pháp — biết đây là phản ứng bình thường trước khi khai khiếu: càng đau, khai khiếu càng gần. Nhưng cơn đau ấy — người thường không chịu nổi: như một lưỡi dao nhọn đâm vào bụng, không ngừng vặn xoáy, cắt xé.')])
shot('s07', dai=4.0, **NGAY, hu=SUONG_BUNG + [TT((0, 'xoay', dict(r=0.08, toc=3)))], nv=dict(vl=VLn(mau=[0.7, 0.85, 1.0], **DAU(0))), cham=[[0.6, 3.2, 0.5]], may=[CAN_BUNG()], hk=TRONG)
shot('s08', dai=4.0, **NGAY, hu=[TT((0, 'xoay', dict(r=0.09, toc=4)), (1.0, 'ho-den', dict(r=0.09)))], nv=dict(vl=VLn(mau=[0.7, 0.85, 1.0], **DAU(0))), cham=[[0.6, 3.2, 0.5]], may=[CAN_BUNG(0, 0.6)], hk=dict(TRONG, va=[[1.0, 0.12]]), am=dict(sfx=[['huyen-ao', 1.0, 0.5, 2]]))
shot('s09', dai=4.0, **NGAY, hu=[TT((0, 'ho-den', dict(r=0.09, trang=True, hut=1.6)))], nv=dict(vl=VLn(mau=[0.7, 0.85, 1.0], **DAU(0))), cham=[[0.6, 3.2, 0.5]], may=[CAN_THAN(-15)], hk=TRONG)
shot('s10', dai=5.0, **NGAY, hu=[TT((0, 'hoa', dict(r=0.11, toc=4)))], nv=dict(vl=VLn(mau=[0.7, 0.85, 1.0], bieucam_co=dict(blink=1))), cham=[[0, 5, 0.6]], may=[CAN_BUNG(10, 0.45, 26)], hk=TRONG,
     thoai=[dan(2.6, 'Tầng một Hoàng Tuyền Thăng Khiếu Quyết — xong.')])
# ĐOẠN C — TẦNG HAI, MẤT KIỂM SOÁT
VAY = lambda r=0.09, tu=0: [TT((0, 'ho-den', dict(r=0.07, hut=-0.6))), dict(loai='hut-tui', nv='vl', tay='hong', tu_vi=[0, 0.9, 0.3], r=0.6, tu=tu)]
shot('s11', dai=4.0, **NGAY, hu=VAY(), nv=dict(vl=VLn(mau=[0.7, 0.85, 1.0], bieucam_co=dict(blink=1, angry=0.3))), may=[CAN_THAN(25)], hk=TRONG)
shot('s12', dai=5.0, **NGAY, hu=VAY() + [dict(loai='loe-diem', vi=[0.05 * (i % 3 - 1), 0.85, 0.15], tu=0.5 + i * 0.6, mau='lam2', co=0.08) for i in range(7)], nv=dict(vl=VLn(mau=[0.7, 0.85, 1.0], **DAU(0))), may=[CAN_BUNG(-20, 0.6)], hk=TRONG,
     thoai=[dan(0.3, 'Xung kích hết lần này tới lần khác — tuy tổn binh hao tướng, hàn khí vẫn si tâm không đổi, càng đánh càng hăng, dồn dập tấn công đan điền.')])
shot('s13', dai=4.0, **NGAY, hu=[TT((0, 'ho-den', dict(r=0.08)), (1.6, 'diem', dict(r=0.12))), dict(loai='va-cham', nv='vl', vi=[0, 0.9, 0.2], tu=1.6, co=0.4, mau='lam')], nv=dict(vl=VLn(mau=[0.7, 0.85, 1.0], **DAU(1.6))), cham=[[0.4, 2.8, 0.5]], may=[CAN_BUNG(15, 0.55)], hk=dict(TRONG, va=[[1.6, 0.2]], rung=[[1.6, 0.4]]), am=dict(sfx=[['no', 1.6, 0.5]]))
shot('s14', dai=3.6, **NGAY, hu=[dict(loai='hat-linh', tam=[0, 1.0, 0.1], r=0.35, cao=0.6, n=60, mau='lam2')], nv=dict(vl=VLn(dict(spine=[0.25, 0, 0]), **DAU(0), khong_chop=True)), may=[cam(goc=-20, xa=0.7, fov=28)], hk=dict(rung=[[0.2, 0.5]]))
shot('s15', dai=4.0, **NGAY, hu=[TT((0, 'xoay', dict(r=0.07, toc=2)))], nv=dict(vl=VLn(khong_chop=True, bieucam_co=dict(angry=0.6))), may=[cam(goc=25, xa=0.75, fov=28)])
shot('s16', dai=4.6, **NGAY, hu=[TT((0, 'xoay', dict(r=0.08, r2=0.2, toc=6, tay=4)))], nv=dict(vl=VLn(mau=[0.7, 0.85, 1.0], **DAU(0))), cham=[[0.6, 3.6, 0.5]], may=[CAN_THAN(-10)], hk=TRONG, thoai=[dan(1.6, 'Xoáy càng nhanh — xung khiếu càng cấp bách.')])
shot('s17', dai=3.6, **PT('chang-vang', 0.6), hu=[HAN(3, toc=0.4, n=200, tu=0.8)], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[3, 2.4, 5], nhin=[0, 0.6, 0], fov=50)], hk=DEM, thoai=[dan(0.3, 'Thời gian lặng lẽ trôi — màn đêm buông xuống.')])
DEMb = PT('dem', 1.0)
shot('s18', dai=5.0, **DEMb, hu=[TT((0, 'xoay', dict(r=0.2, toc=0.8, tay=5)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], bieucam_co=dict(blink=1))), may=[CAN_BUNG(0, 0.6)], hk=TRONG)
shot('s19', dai=5.0, **DEMb, hu=[HAN(6, toc=2.2, n=700), TT((0, 'xoay', dict(r=0.22, toc=1, tay=5)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], bieucam_co=dict(blink=1))), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[4, 3.2, 6], nhin=[0, 0.6, 0], fov=54)], hk=DEM, am=dict(sfx=[['gio', 0.2, 0.4, 4.6]]),
     chu=[dict(text='Mười trượng', kieu='goc', tu=0.6, den=4.6)], thoai=[dan(1.0, 'Mười trượng quanh cậu — như một cỗ máy xay thịt hàn khí, hút hàn khí gần như vô hạn.')])
shot('s20', dai=4.6, **DEMb, hu=[HAN(2, toc=3, n=300), TT((0, 'xoay', dict(r=0.22, r2=0.42, toc=1.2, tay=5)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU(0))), cham=[[0, 4.6, 0.6]], may=[CAN_THAN(15)], hk=TRONG)
shot('s21', dai=4.6, **DEMb, hu=[HAN(2, toc=3, n=200)], nv=dict(vl=VLn(khong_chop=True, bieucam=[[0.3, dict(surprised=0.8)], [2.0, dict(sad=0.7, surprised=0.4)]])), may=[cam(goc=-25, xa=0.75, fov=28)], hk=DEM,
     thoai=[nghi(1.6, 'Hiện tượng này — Hoàng Tuyền Thăng Khiếu Quyết không ghi lấy nửa chữ…')])
shot('s22', dai=6.0, **DEMb, nv=dict(vl=VLn(cam=[['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]], bieucam_co=dict(blink=1))), may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=10, xa=0.35), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0.08]), fov=30)], hk=VA(loc='brightness(0.6) saturate(0.3)'),
     thoai=[dan(0.3, 'Cậu không biết — Hoàng Tuyền Thăng Khiếu Quyết được gọi là quỷ công, chính vì biến hoá kỳ dị quá nhiều: có biến hoá lợi lớn, có biến hoá công tán người vong. Mà lúc này Tư Đồ Nam đang ngủ say — mọi thứ, chỉ có thể tự Vương Lâm giải quyết.')])
VONG = lambda t, r: dict(loai='man-sang', vi=[0, 0, 0], r=r, tu=t, khu=t + 0.8, mau=0x6aa0ff)
shot('s23', dai=6.0, **DEMb, hu=[HAN([[0, 6], [1.2, 10], [2.4, 16], [3.6, 24], [4.8, 34]], toc=2, n=900)], nv=dict(vl=VLn()), cham=[[0, 6, 0.6]], may=[dict(t=0, vi=[6, 6, 10], nhin=[0, 0.5, 0], fov=54, den=dict(vi=[9, 10, 15]))], hk=DEM,
     chu=[dict(text=x, kieu='goc', tu=0.4 + i * 1.1, den=1.4 + i * 1.1) for i, x in enumerate(['20 trượng…', '30…', '50…', '70…', '100 trượng…'])],
     thoai=[dan(0.4, 'Một vòng ác tính: xoáy càng lớn, phạm vi càng rộng; phạm vi càng rộng, xoáy hút càng nhanh.')])
shot('s24', dai=5.0, **DEMb, hu=[HAN(40, toc=1.4, n=1200, cao=6, tam=[0, 1.5, 0])], nv=dict(vl=VLn()), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[20, 18, 34], nhin=[0, 0, -4], fov=58)], hk=DEM, am=dict(sfx=[['gio', 0.2, 0.5, 4.6]]))
shot('s25', dai=4.0, **DEMb, hu=[TT((0, 'xoay', dict(r=0.42, toc=1.5, tay=5)), (1.4, 'ho-den', dict(r=0.16, hut=2)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU(1.4))), cham=[[0.4, 2.8, 0.5]], may=[CAN_THAN(0)], hk=dict(TRONG, va=[[1.4, 0.25]], rung=[[1.4, 0.6]]), am=dict(sfx=[['no', 1.4, 0.8]]))
shot('s26', dai=5.0, **DEMb, hu=[HAN(14, rong=[[0, 0], [1.2, 0], [2.0, 8]], toc=2.6, n=1000, cao=3)], nv=dict(vl=VLn()), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[10, 7, 12], nhin=[0, 0.5, 0], fov=54)], hk=DEM, am=dict(sfx=[['huyen-ao', 1.2, 0.6, 3]]))
shot('s27', dai=5.0, **DEMb, hu=[HAN([[0, 20], [4.6, 70]], rong=[[0, 8], [4.6, 40]], toc=2, n=1400, cao=6)], nv=dict(vl=VLn()), cham=[[0, 5, 0.6]], may=[dict(t=0, vi=[25, 22, 40], nhin=[0, 0, 0], fov=56, den=dict(vi=[40, 34, 62]))], hk=DEM,
     chu=[dict(text=x, kieu='goc', tu=0.3 + i * 0.65, den=0.95 + i * 0.65) for i, x in enumerate(['100…', '150…', '200…', '300…', '500…', '700…', 'hơn 1000 trượng'])])
shot('s28', dai=6.0, **DEMb, hu=[HAN(120, rong=[[0, 30]], toc=1.2, n=1600, cao=10, co=2.2)], nv={}, may=[dict(t=0, vi=[0, 75, 60], nhin=[0, 0, -4], fov=58, den=dict(vi=[0, 70, 48]))], hk=DEM, am=dict(sfx=[['gio', 0.2, 0.6, 5.8]], nhac='tram'))
# ĐOẠN D — QUÁI NHÂN (sâu phế tích, phía phải)
SAU = dict(boicanh='phe-tich', gio='dem', bc=dict(han=1.0))
QN_V = [14, -20]
HAN_XA = HAN(30, tam=[QN_V[0] - 14, 0.8, QN_V[1] + 20], toc=1.6, n=900, cao=4)
shot('s29', dai=4.0, **SAU, hu=[dict(loai='thu', ten='soi', vi=[QN_V[0] + 0.5, 0, QN_V[1] + 0.3], huong=90, lich=[[0, 'nam', {}]], dai=0.8)], nv=dict(qn=dict(ma=QN, hd=[tt(QN_V, -60, spine=[0.5, 0, 0], handR=[-0.2, 0.7, 0.45], handL=[0.2, 0.7, 0.45], fingR='om', fingL='om', head=[0.3, 0, 0])], mau=[0.4, 0.45, 0.6])),
     may=[dict(t=0, vi=[QN_V[0] - 3, 1.2, QN_V[1] + 2.4], nhin=[QN_V[0], 0.8, QN_V[1]], fov=44)], hk=dict(DEM, loc='brightness(0.9) saturate(0.6)'))
shot('s30', dai=3.0, **SAU, hu=[HAN_XA], nv=dict(qn=dict(ma=QN, hd=[tt(QN_V, -60, spine=[0.3, 0, 0]), dung(QN_V, -60, t0=0.4), dict(hd='di', tu=QN_V, den=[QN_V[0] - 6, QN_V[1] - 6], t0=1.6, t1=3.0)], nhin=[[0.3, [0, 1, 0]]], khong_chop=True, bieucam=[[0.3, dict(surprised=1, sad=0.6)]])), may=[cam('qn', goc=-50, xa=0.8, fov=30)], hk=dict(DEM, va=[[0.4, 0.15]]))
shot('s31', dai=4.0, **SAU, hu=[HAN_XA], nv=dict(qn=dict(ma=QN, hd=[dict(hd='di', tu=[QN_V[0] - 6, QN_V[1] - 6], den=[QN_V[0] - 10, QN_V[1] - 9], t0=0, t1=1.4), di([QN_V[0] - 10, QN_V[1] - 9], [QN_V[0] - 11, QN_V[1] - 10], 1.4, 2.6), dung([QN_V[0] - 11, QN_V[1] - 10], -135, t0=2.6)], nhin=[[1.4, [0, 0.4, 0]]], bieucam_co=dict(surprised=0.6))),
     may=[dict(t=0, vi=[QN_V[0] - 4, 2, QN_V[1] - 2], nhin=dict(nv='qn', bo='nguc'), fov=50)], hk=DEM)
shot('s32', dai=3.6, **SAU, hu=[HAN_XA], nv=dict(qn=dict(ma=QN, hd=[dung([QN_V[0] - 11, QN_V[1] - 10], -135)], khong_chop=True, bieucam_co=dict(surprised=0.9, sad=0.8))), may=[cam('qn', goc=-20, xa=0.8, fov=28)], hk=DEM, chu=[dict(text='3000 trượng', kieu='goc', tu=0.8, den=3.4)])
# ĐOẠN E — HÀN ĐAN
shot('s33', dai=5.0, **DEMb, hu=[HAN(3, toc=3, n=300), TT((0, 'ho-den', dict(r=0.16, trang=True, hut=1.2)), (2.4, 'xoay', dict(r=0.18, toc=1.0, tay=4)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], bieucam_co=dict(blink=1))), cham=[[0, 5, 0.6]], may=[CAN_THAN(20)], hk=TRONG)
shot('s34', dai=3.6, **DEMb, hu=[HAN(2, toc=3, n=200)], nv=dict(vl=VLn(khong_chop=True, bieucam=[[0.2, dict(angry=1, sad=0.3)]])), may=[cam(goc=-20, xa=0.7, fov=26)], hk=DEM,
     thoai=[nghi(0.2, 'Đã không dừng được — thì không dừng nữa! Dùng chính số hàn khí đang tăng này — xung khiếu lần ba!'), dan(None, 'Tiến vào tầng ba Hoàng Tuyền Thăng Khiếu Quyết!')])
shot('s35', dai=4.6, **DEMb, hu=[TT((0, 'xoay', dict(r=0.2, toc=1.5, tay=4)), (1.0, 'diem', dict(r=0.16)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU(1.0))), cham=[[0.6, 3.6, 0.5]], may=[CAN_BUNG(10, 0.5, 28)], hk=dict(TRONG, va=[[1.0, 0.15]]), am=dict(sfx=[['no', 1.0, 0.5]]))
shot('s36', dai=4.6, **DEMb, hu=[TT((0, 'tinh-the', dict(r=0.16)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], bieucam_co=dict(blink=1))), cham=[[0.6, 3.6, 0.5]], may=[dict(CAN_BUNG(0, 0.5, 26), den=dict(fov=22))], hk=TRONG, chu=[dict(text='Hàn đan', kieu='goc', tu=2.4, den=4.4)],
     thoai=[dan(1.0, 'Lần xung khiếu thứ ba — nhẹ nhàng hoàn thành. Một viên hàn đan — đã xuất hiện trong đan điền Vương Lâm.')])
shot('s37', dai=4.0, **DEMb, hu=[TT((0, 'xuc-tu', dict(r=0.16)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], bieucam_co=dict(blink=1))), cham=[[0.6, 3.0, 0.5]], may=[CAN_THAN(-20)], hk=TRONG)
# ĐOẠN F — TẦNG BỐN
shot('s38', dai=4.6, **DEMb, hu=[HAN(3, toc=2.4, n=300), TT((0, 'nut', dict(r=0.2, mau=[0.3, 0.6, 1])))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], khong_chop=True, bieucam_co=dict(surprised=0.5, sad=0.6))), may=[cam(bo='nguc', goc=15, xa=1.0, fov=32)], hk=TRONG, am=dict(sfx=[['tim', 0.2, 0.4, 4.4]]))
shot('s39', dai=3.6, **DEMb, hu=[HAN(2, toc=3, n=200)], nv=dict(vl=VLn(khong_chop=True, bieucam=[[0.2, dict(angry=1, sad=0.5)]])), may=[cam(goc=25, xa=0.7, fov=26)], hk=DEM, thoai=[dan(0.6, 'Lại đẩy hàn khí — tiến tầng bốn!')])
THANG = [dict(loai='loe-diem', vi=[-0.55, 0.5 + i * 0.16, 0.3], tu=0.4 + i * 0.15, mau='do' if i in (0, 3, 6) else 'lam2', co=0.06 if i in (0, 3, 6) else 0.035) for i in range(9)]
shot('s40', dai=7.0, **NGAY, hu=THANG + [TT((0, 'tinh-the', dict(r=0.08)))], nv=dict(vl=VLn(mau=[0.35, 0.4, 0.5], bieucam_co=dict(blink=1))), may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=-8, xa=1.9, cao=0.1), nhin=dict(nv='vl', bo='nguc', lech=[-0.2, 0.05, 0]), fov=38)], hk=dict(loc='brightness(0.55) saturate(0.4) contrast(1.2)'),
     chu=[dict(text='Tầng 1 · 4 · 7: cực khó', kieu='goc', tu=1.0, den=6.6)],
     thoai=[dan(0.3, 'Tư Đồ Nam từng nhấn mạnh: công pháp này tầng một, tầng bốn, tầng bảy cực khó — vì là lần đầu xung đan điền, khí hải, tổ khiếu. Theo yêu cầu của Hoàng Tuyền Thăng Khiếu Quyết, phải củng cố hẳn ba tầng đầu, nuôi hàn đan trong đan điền tới một mức nhất định mới được thử. Nhưng giờ — linh lực trong người đã hoà làm một với hàn khí khổng lồ: tên đã lên dây, không thể không bắn.')])
shot('s41', dai=4.6, **DEMb, hu=[TT((0, 'tinh-the', dict(r=0.14))), TT((0, 'doan', dict(r=0.05)), (2.0, 'xoay', dict(r=0.1, toc=5, tay=4)), vi='nguc', tu=1.2)], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU(0))), cham=[[0.6, 3.6, 0.5]], may=[CAN_THAN(10)], hk=TRONG,
     thoai=[dan(2.2, 'Ở ngực — đả thông huyệt khí hải!')])
shot('s42', dai=5.0, **DEMb, hu=[TT((0, 'bup', dict(r=0.12, toc=1)), vi='nguc')], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU(0))), may=[cam(bo='nguc', goc=10, xa=0.6, fov=30)], hk=dict(TRONG, va=[[0.2 + i, 0.08] for i in range(5)]), am=dict(sfx=[['trong-nho', 0.2 + i, 0.5] for i in range(5)]))
shot('s43', dai=5.0, **PT('sang-suong', 0.3), hu=[HAN([[0, 30], [4.6, 0.5]], toc=1.0, n=900, cao=4)], nv=dict(vl=VLn()), may=[dict(t=0, vi=[14, 10, 22], nhin=[0, 0.5, 0], fov=54)], hk=dict(loc='brightness(1.05) sepia(0.15)'))
shot('s44', dai=5.0, **NGAY, nv=dict(vl=VLn(mau=[0.82, 0.86, 0.9], khong_chop=True, bieucam_co=dict(sad=0.6, blink=0.5))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Giờ Vương Lâm mới thấm thía lời công pháp: tỉ lệ xung khiếu cực thấp. Cậu đã xung liền hơn một trăm lần — mỗi lần thất bại, hàn khí lại hao một phần.')])
shot('s45', dai=4.0, **NGAY, hu=[TT((0, 'tinh-the', dict(r=0.15))), dict(loai='hut-tui', nv='vl', tay='hong', tu_vi=[0, 1.2, 0.2], r=0.4, tu=0)], nv=dict(vl=VLn(mau=[0.7, 0.8, 0.95], bieucam_co=dict(blink=1))), may=[CAN_THAN(-15)], hk=TRONG)
# ĐOẠN G — SAU ĐÊM
shot('s46', dai=5.0, **NGAY, hu=[TT((0, 'xuc-tu', dict(r=0.15)))], nv=dict(vl=VLn(mau=[0.7, 0.8, 0.95], bieucam_co=dict(blink=1))), may=[CAN_THAN(20)], hk=TRONG, chu=[dict(text='Đỉnh Trúc Cơ sơ kỳ', kieu='goc', tu=2.0, den=4.8)],
     thoai=[dan(0.3, 'Đêm ấy hút quá nhiều hàn khí — linh lực của chính cậu trong lúc hoà đã đổi gần hết, thành âm hàn linh lực. Về lượng — Vương Lâm cảm rõ: gần gấp đôi, tới đỉnh Trúc Cơ sơ kỳ.')])
shot('s47', dai=5.0, **NGAY, nv=dict(vl=VLn(bieucam=[[0, dict(blink=1)], [0.8, dict(blink=0, surprised=0.3)], [2.4, dict(relaxed=0.3)]])), may=[cam(goc=15, xa=0.7, fov=28)],
     thoai=[nghi(0.8, 'Cái đêm vô tình gây ra lối tu điên cuồng ấy — lại mở cho ta một hướng đi mới. Ưu điểm — khỏi phải nói. Nhược điểm — quá nguy hiểm, sơ sẩy là bị nổ tung. Nhưng có kinh nghiệm lần này — lần sau ta sẽ làm có kế hoạch, từng bước một, hạ rủi ro xuống thấp nhất.')])
VLd = lambda *hd, **k: dict(dict(ma=VL27, hd=list(hd), cam=CHAU_CO), **k)
shot('s48', dai=5.0, **NGAY, nv=dict(vl=VLd(dung([0, 0.3], 0), dung([0, 0.3], 180, t0=1.4, tu_huong=0, xoay=0.6))), may=[cam(bo='nguc', goc=-30, xa=1.6, fov=34)],
     thoai=[vl4(0.3, 'Chỗ ở tạm này phải đổi rồi. Đêm qua hút hàn khí tuy nhiều — nhưng phẩm không cao, không đủ để tăng tỉ lệ xung khiếu.', to=0.85), dan(None, 'Theo công pháp ghi: đất cực âm phẩm càng cao, tỉ lệ xung khiếu tăng càng nhiều.')])
shot('s49', dai=4.0, **PT('sang', 0, tuong=[]), nv=dict(vl=VLd(dung([0, 0.3], 180), khong_chop=True)), may=[dict(t=0, vi=[0.6, 1.7, 1.8], nhin=[0, 5, -26], fov=50, den=dict(fov=44))],
     thoai=[dan(0.3, 'Cậu nhớ mấy tháng trước đo ở chỗ tháp — được thượng giai nhất phẩm. Trong lòng — đã có quyết định.')])
# ĐOẠN H — ĐẰNG HOÁ NGUYÊN (ngoài rừng, trên trời trên-trái)
NGOAI = dict(boicanh='man-hoang', gio='chang-vang', bc=dict(ngoai=True))
DH_V = [-6, 0]; DH_CAO = 12
DHd = lambda *hd, **k: dict(dict(ma=DHN, hd=list(hd) or [dung(DH_V, 90, 'sau', cao=DH_CAO)], bieucam_co=dict(angry=0.7)), **k)
KHI_DEN = lambda tu=0: [dict(loai='hao-quang', nv='dh', tu=tu, mau='tim'), dict(loai='hat-linh', tam=[DH_V[0], DH_CAO + 1, DH_V[1]], r=1.2, cao=2.2, n=60, mau='tim')]
shot('s50', dai=4.0, **NGOAI, hu=KHI_DEN(1.0) + [dict(loai='may-den', vi=[-6, 16, 0], r=14, tu=0)], nv=dict(dh=DHd(dict(hd='dung-kiem', duong=[[0, DH_V[0], DH_CAO + 30, DH_V[1]], [0.9, DH_V[0], DH_CAO + 30, DH_V[1]], [1.0, DH_V[0], DH_CAO, DH_V[1]], [4, DH_V[0], DH_CAO, DH_V[1]]], lech=0))), cham=[[0.6, 3.0, 0.5]],
     may=[dict(t=0, vi=[8, 2, 18], nhin=[-6, 12, 0], fov=56)], hk=dict(loc='brightness(0.75) saturate(0.6)', va=[[1.0, 0.2]]), am=dict(sfx=[['huyen-ao', 0.6, 0.6, 3]], nhac='im'))
shot('s51', dai=4.0, **NGOAI, hu=KHI_DEN(), nv=dict(dh=DHd(nhin=[[0, [0, 0, 0]]], khong_chop=True, bieucam_co=dict(angry=1, sad=0.3))), may=[cam('dh', goc=-30, xa=0.8, cao=-0.15, fov=28)], hk=dict(loc='brightness(0.8) saturate(0.6)'), chu=[dict(text='Đằng Hoá Nguyên', kieu='goc', tu=1.0, den=3.8)],
     thoai=[noi('dhn', 'dh', 0.6, 'Lệ nhi — thái gia gia tới báo thù cho con.', to=1.0)])
TO_TIM = [dict(loai='vet-sang', a=[DH_V[0], DH_CAO + 1, DH_V[1]], b=[DH_V[0] + 8, 2, DH_V[1] - 2], tu=0.6, den=2.4, mau='tim'), dict(loai='hoi-nuoc', vi=[DH_V[0] + 5, 4, DH_V[1] - 1], r=3, tu=1.4)]
shot('s52', dai=6.0, **NGOAI, hu=KHI_DEN() + TO_TIM, nv=dict(dh=DHd(tt(DH_V, 90, cao=DH_CAO, handR=[-0.1, 1.2, 0.45], fingR='chi'))), may=[dict(t=0, vi=dict(nv='dh', bo='nguc', goc=-60, xa=3.4, cao=0.4), nhin=[DH_V[0] + 4, DH_CAO - 3, DH_V[1] - 1], fov=54)], hk=dict(loc='brightness(0.8) saturate(0.6)'),
     thoai=[dan(0.3, 'Đằng Hoá Nguyên — lão tổ Đằng gia. Dọc đường, lão không ngừng cảm ứng nguyền rủa — tiếc là như có một lớp sương chắn lại, trước sau không xác định được phương hướng cụ thể; chỉ biết — đối phương nhất định ở trong khu rừng dưới chân.')])
shot('s53', dai=6.0, **NGOAI, hu=KHI_DEN(), nv=dict(dh=DHd(nhin=[[0, [4, 0, 0]]], bieucam=[[0, dict(angry=0.6)], [3.0, dict(sad=0.5, angry=0.8)]])), may=[cam('dh', goc=25, xa=0.75, fov=28)], hk=dict(loc='brightness(0.8) saturate(0.6)'),
     thoai=[dan(0.3, 'Khu rừng này — không tới bất đắc dĩ, lão thật không muốn vào. Với tu vi của lão, lão cảm nhận rõ — trong rừng có một tồn tại cực kỳ mạnh mẽ; ngay cả lão — cũng không dám trêu vào.'),
            noi('dhn', 'dh', None, 'Nhưng cái chết của Lệ nhi… Ta vào — không động một cây một cỏ, chỉ tìm kẻ thù. Tồn tại kia… chắc sẽ không truy cứu quá.', nghi=True)])
shot('s54', dai=3.6, **NGOAI, hu=KHI_DEN() + [dict(loai='vet-sang', a=[DH_V[0], DH_CAO + 1, DH_V[1]], b=[DH_V[0] + 30, 3, DH_V[1] - 8], tu=1.4, mau='tim')], nv=dict(dh=DHd(dung(DH_V, 90, 'sau', cao=DH_CAO), dict(hd='dung-kiem', t0=1.4, duong=[[1.4, DH_V[0], DH_CAO, DH_V[1]], [2.4, DH_V[0] + 30, 3, DH_V[1] - 8]], lech=0), bieucam=[[0.8, dict(angry=1)]])),
     may=[dict(t=0, vi=[-2, 8, 16], nhin=[2, 8, 0], fov=60)], hk=dict(loc='brightness(0.8) saturate(0.6)', va=[[1.4, 0.15]]), am=dict(sfx=[['vut', 1.4, 0.6]]))
# ĐOẠN I — QUAN TÀI (nơi sâu nhất phế tích)
QT = lambda **q: dict(boicanh='phe-tich', gio='dem', bc=dict(han=1.4, quan_tai=dict(dict(vi=[0, 0]), **q)))
TOI = dict(loc='brightness(1.0) saturate(0.7) hue-rotate(-15deg) contrast(1.15)')
shot('s55', dai=4.6, **QT(), hu=[dict(loai='hoi-nuoc', vi=[0, 0, 0], r=4, tu=-3)], nv={}, may=[dict(t=0, vi=[3, 1.8, 4.6], nhin=[0, 0.4, 0], fov=46, den=dict(fov=40))], hk=TOI, am=dict(nhac='im'), thoai=[dan(0.4, 'Nơi sâu nhất trong phế tích rừng già……')])
shot('s56', dai=4.0, **QT(mo=0.6), nv={}, cham=[[0, 4, 0.5]], may=[dict(t=0, vi=[1.3, 1.0, 1.8], nhin=[0.2, 0.7, 0.6], fov=40)], hk=TOI, am=dict(sfx=[['go', 0.6, 0.3, 1.6]]))
shot('s57', dai=4.6, **QT(mo=-3, tay=0.4), nv={}, cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[0.8, 1.0, 1.7], nhin=[0.32, 0.85, 1.0], fov=36)], hk=TOI)
LOI = lambda tu: [dict(loai='qua-cau', vi=[0.36, 1.1, 1.07], mau=[0.55, 0.2, 0.95], r=0.05, tu=tu), dict(loai='tia-lua', vi=[0.36, 1.1, 1.07], tu=tu, mau=[0.8, 0.5, 1], co=0.3)]
shot('s58', dai=3.6, **QT(mo=-3, tay=-3, nam=0.6), hu=LOI(0.8), nv={}, cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[0.9, 1.1, 1.6], nhin=[0.34, 0.95, 1.05], fov=34)], hk=dict(TOI, va=[[0.8, 0.15]]), am=dict(sfx=[['tach', 0.8, 0.4, 2.6]]))
shot('s59', dai=6.0, **QT(mo=-3, tay=-3, nam=-3), hu=LOI(-3), nv={}, may=[dict(t=0, vi=[2.2, 1.2, 2.8], nhin=[0.2, 0.6, 0.6], fov=44)], hk=dict(TOI, fade_ra=0.6), chu=[dict(text='Tập sau: Cực âm linh lực', kieu='giua', tu=4.8, den=6.0)],
     thoai=[noi('qt', None, 0.4, 'Kỳ hạn trăm năm lại tới rồi — chủ nhân của ta… Lần trước, ngươi vứt bỏ nhục thân mà trốn thoát. Lần này — ngươi không chạy được đâu!')], am=dict(sfx=[['tach', 0, 0.3, 5]]))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-43', tieu_de='Tiên Nghịch — Tập 43: Hàn đan', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
