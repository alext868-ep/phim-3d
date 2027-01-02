# Sinh shot Tập 56 "Tế kiếm" (Chương 111–112, đầu 113) theo kich-ban/tap-56.md. Chạy: python shot/tap-56/_viet.py
# Tập tĩnh: một mình VL trong thạch phủ (hang-da) → nhịp bằng các bước tế kiếm, mỗi bước đổi màu dịch bọc kiếm: lam trắng → hồng nhạt → đỏ sẫm → tím → khói trắng → kiếm mới (nhỏ nửa, chuôi 1:15).
# Mộng cảnh = mong-canh lọc xám + vật sáng thanh dài (ngoc-gian phóng to, trôi). Shot dẫn dài: nhiều mốc máy (cắt khung ≤ 7 s).
# Trục: thạch phủ — VL ngồi giữa hơi trái, kiếm/ châu phải khung; mộng cảnh — VL đi trái → phải, "cửa" phải, nguyên anh TDN phải cao.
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
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, t=0, **k): return dict(t=t, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def nghi(at, text): return noi('vl4', 'vl', at, text, nghi=True)
VLA = 'vuong-lam-27t-ao-den'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd), cam=CHAU_CO, bieucam_co=dict(blink=0.15, relaxed=0.3)), **k)
VA = dict(fade_vao=0.25, fade_ra=0.25, loc='sepia(0.6) brightness(0.9)')
MO = dict(fade_vao=0.3, fade_ra=0.3, loc='sepia(0.55) saturate(1.2) brightness(1.05) blur(0.6px)')
CO = dict(fade_vao=0.3, fade_ra=0.3, loc='sepia(0.5) hue-rotate(-60deg) saturate(1.3) brightness(0.75) contrast(1.15)')   # minh hoạ tranh cổ tím đen
CO_V = dict(fade_vao=0.3, fade_ra=0.3, loc='sepia(0.35) brightness(0.8) contrast(1.15)')   # minh hoạ có bóng vàng kim (không xoay màu)
XAM = dict(loc='grayscale(0.85) brightness(0.95) contrast(1.1)')                                                           # mộng cảnh xám
PHU = dict(boicanh='thach-phu', gio='dem', bc={'lon': True, 'dom': 3})  # B83 thạch phủ mới (phim-kien-truc): lớn hơn, ba đốm xanh lơ lửng như đèn
MC = dict(boicanh='mong-canh', gio='dem', bc={})
BANG = [0.62, 0.8, 1.0]; XANH = [0.35, 1.0, 0.55]
NGOI = [-0.25, 0.3]
def TT(t0=None, **p):
    d = dict(hd='toa-thien', vi=NGOI, huong=0, cao=0, mo_mat=True, p=p)
    if t0 is not None: d['t0'] = t0
    return d
VLn = lambda *hd, **k: VLd(TT(), *hd, **k)
ANH = lambda tu=0: [dict(loai='hao-quang', nv='vl', tu=tu, mau='lam')]
KV = [0.2, 0.7, 0.6]                                     # kiếm lơ lửng phải khung
def KIEM(mau=BANG, vi=KV, co=0.8, tu=None, den=None, **k):
    h = dict(dict(loai='vat', ten='kiem-bac', vi=vi, co=co, mau=mau, rot=[0, 0, 1.5708]), **k)
    if tu is not None: h['tu'] = tu
    if den is not None: h['den'] = den
    return h
BOC = lambda mau, r=0.2: [dict(loai='hat-linh', tam=KV, r=r, cao=0.08, n=50, mau=mau)]
CAN_K = dict(t=0, vi=[KV[0] + 0.05, KV[1] + 0.06, KV[2] + 0.55], nhin=KV, fov=30)
HONG = [1.0, 0.72, 0.78]; DO = [0.62, 0.1, 0.14]; TIM = [0.5, 0.2, 0.52]
# ĐOẠN A — MỞ
shot('s01', dai=4.5, **PHU, hu=[dict(loai='vat', ten='lenh-bai', vi=[NGOI[0] - 0.12 + 0.12 * i, 0.03, 1.0], rot=[-1.5708, 0, 0], co=1.0) for i in range(5)], nv=dict(vl=VLn()), may=[dict(t=0, vi=[0.35, 0.55, 1.9], nhin=[NGOI[0], 0.3, 0.9], fov=40)], hk=VA, chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=4.2)],
     thoai=[dan(0.2, 'Vương Lâm gom lệnh bài trong cốc, bóp nát bốn, giữ một — rồi bế quan.')])
shot('s02', dai=2.6, **PHU, may=[dict(t=0, vi=[0, 1, 2], nhin=[0, 0.6, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 56: Tế kiếm', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — LỆNH BÀI
O7 = [[KV[0] + 0.12 * i - 0.2, 1.15, 0.4] for i in range(7)]
BAY_O = [dict(loai='vat', ten='lenh-bai', vi=O7[i], co=0.7, tu=0.8 + i * 1.0, mau=([0.9, 0.8, 0.5] if i < 5 else [0.15, 0.12, 0.15])) for i in range(6)] + [dict(loai='loe-diem', vi=O7[6], tu=7.0, mau='trang', co=0.03)]
shot('s03', dai=11.0, **PHU, hu=ANH() + BAY_O, nv=dict(vl=VLn(bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-25, xa=0.9, fov=34, cao=0.05)], chu=[dict(text='?', kieu='goc', tu=7.0, den=10.6)],
     thoai=[dan(0.3, 'Lệnh bài — tổng cộng bảy khối. Đã qua tay Vương Lâm: hai khối từ tay Lý Sơn, rồi Huyền Đạo Tông, Phiêu Miểu Tông, Hợp Hoan Tông mỗi phái một — cộng lại năm. Trừ khối Thi Âm Tông mang đi — còn lại một khối cuối.')])
shot('s04', dai=11.0, **PHU, hu=ANH(), nv=dict(vl=VLn(TT(0.4, handR=[0.18, 0.55, 0.35], fingR='chi'), bieucam_co=dict(relaxed=0.3, angry=0.2))), may=[cam(goc=20, xa=0.85, fov=32), cam(goc=-35, xa=1.4, fov=40, t=5.5)],
     thoai=[dan(0.3, 'Các phái trong cốc cậu đã tìm hết — không thấy khối cuối. Cũng có thể bị giấu nơi khác. Nhưng cậu không định tìm nhiều: bảy khối, chiếm năm là đủ — cơ bản đã bảo đảm mình vào được vực ngoại.')])
# ĐOẠN C — HẠT GẠO + TÚI
HV = [[KV[0] - 0.12 + 0.12 * i, 0.62, 0.55] for i in range(3)]
HAT3 = [x for i, v in enumerate(HV) for x in (dict(loai='qua-cau', vi=v, r=0.012, mau=(XANH if i == 0 else [0.15, 0.7, 0.38])), dict(loai='loe-diem', vi=v, mau='luc', co=0.05))]
shot('s05', dai=11.0, **PHU, hu=HAT3, nv=dict(vl=VLn(TT(0.3, handR=[0.2, 0.95, 0.5], fingR='palm'))), may=[dict(t=0, vi=[KV[0], 0.7, 1.15], nhin=[KV[0], 0.62, 0.55], fov=30), cam(goc=-20, xa=0.8, fov=30, t=6.0)], chu=[dict(text='1 đơn · 2 hai-trong-một', kieu='goc', tu=1.0, den=5.6)],
     thoai=[dan(0.3, 'Cậu nghĩ ngay tới việc chuẩn bị cho trận lớn hai tháng sau. Trước hết là hạt gạo xanh: bù lại hạt đã dùng — có ba hạt. Chỉ một hạt là đơn; hai hạt kia đều là pháp bảo hai-trong-một siêu mạnh.')])
DONG = [dict(loai='vat', ten=t, vi=[x, 0.04, z], co=1.0, rot=[0, x * 3, 0]) for t, x, z in [('binh-su', 0.1, 0.9), ('ngoc-gian', 0.25, 1.0), ('kiem-bac', -0.1, 1.05), ('linh-thach', 0.35, 0.85), ('ngoc-phu', 0.0, 1.15), ('the-bai', 0.2, 1.2), ('dao-gam', -0.3, 0.95)]]
shot('s06', dai=5.0, **PHU, hu=HAT3 + [dict(h, tu=2.0) for h in DONG] + [dict(loai='vat', ten='tui', nv='vl', xuong='rightHand', co=1.0)], nv=dict(vl=VLn(TT(1.2, handR=[0.15, 0.7, 0.55], fingR='cam'))), may=[dict(t=0, vi=[0.9, 1.1, 2.0], nhin=[0, 0.4, 0.7], fov=46)],
     thoai=[dan(0.3, 'Dạo này cậu giết không ít người — túi trữ vật ít nhiều gom được khá nhiều thứ.')])
CH_T = [0.02, 0.62, 0.6]
shot('s07', dai=5.0, **PHU, hu=DONG + [dict(loai='vat', ten='hat-chau-so', nv='vl', xuong='rightHand', co=0.35)], nv=dict(vl=VLn(TT(0, handR=[0.08, 0.98, 0.45], fingR='cam'))), may=[dict(t=0, vi=[0.35, 0.78, 1.25], nhin=[0.0, 0.6, 0.6], fov=32, den=dict(fov=28))])
shot('s08', dai=6.5, **PHU, hu=DONG + [dict(loai='vat', ten='hat-chau-so', nv='vl', xuong='rightHand', co=0.35)], nv=dict(vl=VLn(TT(0, handR=[0.08, 0.98, 0.45], fingR='cam'), bieucam_co=dict(sad=0.4, relaxed=0.3))), may=[cam(goc=-20, xa=0.8, fov=30)],
     thoai=[dan(2.2, 'Cầm viên châu — cậu bất giác nhớ tới quái nhân A Ngốc. Đây là món pháp bảo đầu tiên A Ngốc tặng cậu.')])
S.insert(len(S) - 1, dict(ma='s07m', dai=2.0, boicanh='hang', gio='sang', bc={}, nv=dict(a=dict(ma='ao-anh-lao-gia', hd=[dung([0.3, -1.4], 0)], hon=[1, 1, 1], hon_mo=0.7, bieucam_co=dict(angry=0.6)), q=dict(ma='lam-phu-quai-nhan', hd=[dung([-1.0, 0.2], 60), di([-1.0, 0.2], [-3, 2], 0.8, 2.0)])), may=[dict(t=0, vi=[0, 1.5, 3.2], nhin=[-0.2, 1.2, -0.4], fov=46)], hk=MO))
shot('s09', dai=6.0, **PHU, hu=[dict(loai='vat', ten='hat-chau-so', nv='vl', xuong='rightHand', co=0.35)], nv=dict(vl=VLn(TT(0, handR=[0.08, 0.98, 0.45], fingR='cam'), bieucam=[[0, dict(relaxed=0.3)], [2.0, dict(surprised=0.2)], [3.6, dict(happy=0.45)]])), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-15, xa=0.45, cao=-0.03), nhin=dict(nv='vl', bo='dau', lech=[0, 0.0, 0]), fov=26, den=dict(fov=22))])
shot('s10', dai=3.0, **PHU, hu=[dict(loai='vat', ten='tui', nv='vl', xuong='leftHand', co=1.0)], nv=dict(vl=VLn(TT(0, handR=[0.05, 0.95, 0.3], handL=[-0.05, 0.9, 0.3], fingR='cam', fingL='cam'))), may=[dict(t=0, vi=[0.3, 0.7, 1.0], nhin=[NGOI[0], 0.42, 0.5], fov=32)])
# ĐOẠN D — TẾ KIẾM
shot('s11', dai=4.0, **PHU, hu=[dict(loai='vat-bay', ten='kiem-bac', duong=[[0.6, NGOI[0], 0.82, 0.45], [1.4, *KV]], co=0.8, mau=BANG, den=1.45), KIEM(tu=1.45), dict(loai='loe-diem', vi=KV, tu=1.4, mau='luc', co=0.05)], nv=dict(vl=VLn(bieucam=[[0.3, dict(aa=0.5)], [1.2, dict(relaxed=0.3)]])), may=[dict(t=0, vi=[0.9, 0.9, 1.9], nhin=[0, 0.6, 0.4], fov=42)])
shot('s12', dai=12.0, **PHU, hu=[dict(loai='vat-bay', ten='kiem-bac', duong=[[0, *KV], [1.6, KV[0], KV[1], KV[2]], [2.2, KV[0] + 0.02, KV[1] + 0.03, KV[2]], [3.0, KV[0] + 0.02, KV[1] + 0.03, KV[2]], [5.0, KV[0] - 0.15, KV[1] + 0.05, KV[2] + 0.1], [8.0, KV[0] + 0.1, KV[1], KV[2]], [12, *KV]], co=0.8, mau=BANG)],
     nv=dict(vl=VLn(TT(1.4, handR=[0.2, 1.05, 0.5], fingR='chi'), bieucam=[[2.2, dict(angry=0.4)]])), may=[CAN_K, cam(goc=20, xa=0.9, fov=32, t=6.0)], hk=dict(va=[[2.2, 0.02]]),
     thoai=[dan(0.3, 'Từ khi linh lực biến dị — khiển kiếm luôn có cảm giác vướng, không còn tuỳ ý như trước. Tuy uy lực kiếm đã mạnh hơn vô số lần — nhưng một thanh kiếm khiển vướng, với Vương Lâm, là tuyệt đối không cho phép.')])
shot('s13', dai=3.6, **PHU, hu=[KIEM()], nv=dict(vl=VLn(bieucam_co=dict(angry=0.4))), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[nghi(0.4, 'Nhân lúc này — tế luyện lại nó.')])
QUYET = lambda t0=0.3: TT(t0, handR=[0.06, 1.0, 0.4], handL=[-0.06, 1.0, 0.4], fingR='chi', fingL='chi')
shot('s14', dai=4.0, **PHU, hu=[KIEM()] + [dict(loai='vet-sang', a=[NGOI[0] + 0.1, 0.62, 0.55], b=KV, tu=0.8 + i * 0.4, den=1.2 + i * 0.4, mau='lam') for i in range(3)] + [dict(loai='hat-linh', tam=KV, r=0.22, cao=0.08, n=50, mau='lam', tu=2.0)], nv=dict(vl=VLn(QUYET())), may=[dict(t=0, vi=[0.9, 0.9, 1.9], nhin=[0, 0.6, 0.45], fov=42)])
HLO = dict(loai='vat', ten='ho-lo-tia', nv='vl', xuong='rightHand', co=1.0)
shot('s15', dai=5.0, **PHU, hu=[KIEM(), HLO, dict(loai='suong', vi=[0.15, 0.75, 0.55], tu=2.4)], nv=dict(vl=VLn(TT(0.3, handR=[0.12, 0.98, 0.45], fingR='cam'), TT(2.2, handR=[0.2, 0.9, 0.55], fingR='cam', head=[0.2, 0, 0]), bieucam=[[1.6, dict(angry=0.6)]])), may=[cam(goc=-30, xa=0.9, fov=32)],
     thoai=[dan(0.3, 'Huyết luyện pháp bảo — giờ Vương Lâm đã có chút kinh nghiệm.')])
GIOT = [KV[0] - 0.1, KV[1] + 0.25, KV[2]]
shot('s16', dai=5.0, **PHU, hu=[KIEM(), dict(loai='qua-cau', vi=GIOT, r=0.06, mau=[0.72, 0.88, 1.0], tu=0.8), dict(loai='hat-linh', tam=GIOT, r=0.15, cao=0.3, n=40, mau='lam2', tu=1.0), dict(loai='suong', vi=GIOT, tu=1.2)], nv=dict(vl=VLn(TT(0.4, handR=[0.2, 1.0, 0.55], fingR='palm'))), may=[dict(t=0, vi=[GIOT[0] + 0.1, GIOT[1] + 0.05, GIOT[2] + 0.6], nhin=GIOT, fov=30)], cham=[[0.6, 4.0, 0.5]])
shot('s17', dai=4.0, **PHU, hu=[KIEM(), dict(loai='qua-cau', vi=GIOT, r=0.06, mau=[0.72, 0.88, 1.0])] + [dict(loai='suong', vi=[round(math.cos(a) * 1.9, 2), 1.0 + (i % 2) * 0.5, round(0.3 + math.sin(a) * 1.9, 2)], tu=0.4 + i * 0.12) for i, a in enumerate([j * 0.78 for j in range(8)])], nv=dict(vl=VLn()), may=[dict(t=0, vi=[0.6, 1.3, 1.6], nhin=[-0.4, 1.0, -0.6], fov=60)], hk=dict(loc='brightness(1.15) saturate(0.7)'), am=dict(sfx=[['tach', 0.4, 0.4], ['gio', 0.5, 0.3]]))
shot('s18', dai=5.0, **PHU, hu=[dict(loai='qua-cau', duong=[[0, *GIOT], [1.2, KV[0] + 0.18, KV[1] + 0.02, KV[2]], [3.6, KV[0] - 0.18, KV[1] + 0.02, KV[2]]], r=0.04, mau=[0.72, 0.88, 1.0], den=3.6), KIEM(mau=[0.8, 0.92, 1.0])] + BOC('lam2'), nv=dict(vl=VLn(TT(0.2, handR=[0.2, 1.05, 0.5], fingR='chi'))), may=[CAN_K], cham=[[0, 5, 0.5]])
shot('s19', dai=4.0, **PHU, hu=[KIEM(mau=[0.8, 0.92, 1.0]), dict(loai='suong-mau', vi=[NGOI[0] + 0.1, 0.82, 0.5], tu=1.0), dict(loai='suong-mau', vi=[NGOI[0] + 0.25, 0.75, 0.55], tu=1.8)], nv=dict(vl=VLn(TT(1.6, handR=[0.2, 0.95, 0.5], fingR='palm', wristR=[0, 1.2, 0]), bieucam=[[0.4, dict(angry=0.6)], [0.9, dict(aa=0.6)]])), may=[cam(goc=-25, xa=0.8, fov=30)], hk=dict(va=[[1.0, 0.05]]))
shot('s20', dai=5.0, **PHU, hu=[KIEM(mau=HONG), dict(loai='suong-mau', vi=KV, tu=-1)] + BOC('do2'), nv=dict(vl=VLn()), may=[CAN_K])
PHU_MAU = lambda n, t0=0.6, dt=1.0: [dict(loai='loe-diem', vi=[KV[0] - 0.2 + 0.08 * i, KV[1], KV[2] + 0.01], tu=t0 + i * dt, mau='do', co=0.02) for i in range(n)]
shot('s21', dai=6.0, **PHU, hu=[KIEM(mau=HONG)] + PHU_MAU(4, 1.2, 1.1) + [dict(loai='suong-mau', vi=[NGOI[0] + 0.1, 0.82, 0.5], tu=0.4)], nv=dict(vl=VLn(TT(0.8, handR=[KV[0] - 0.1, 1.28, KV[2]], fingR='chi'), TT(2.0, handR=[KV[0] + 0.05, 1.28, KV[2]], fingR='chi'), TT(3.2, handR=[KV[0] + 0.15, 1.28, KV[2]], fingR='chi'))),
     may=[dict(t=0, vi=[KV[0] + 0.3, KV[1] + 0.25, KV[2] + 0.5], nhin=KV, fov=34)], hk=dict(va=[[1.2 + i * 1.1, 0.02] for i in range(4)]), am=dict(sfx=[['tach', 1.2 + i * 1.1, 0.3] for i in range(4)]))
shot('s22', dai=4.0, **PHU, hu=[KIEM(mau=[1.0, 0.6, 0.65])] + PHU_MAU(6, -1, 0), nv=dict(vl=VLn()), may=[CAN_K])
shot('s23', dai=5.0, **PHU, hu=[KIEM(mau=[1.0, 0.6, 0.65]), dict(loai='suong-mau', vi=[NGOI[0] + 0.1, 0.8, 0.5], tu=2.2), dict(loai='hao-quang', nv='vl', tu=1.0, mau='do')], nv=dict(vl=VLn(TT(0.8, handR=[0.02, 0.98, 0.15], fingR='palm'), TT(2.0, spine=[0.35, 0, 0], head=[0.2, 0, 0]), bieucam=[[0.6, dict(angry=0.8)], [2.0, dict(aa=0.7, sad=0.6)]])), may=[cam(goc=-20, xa=0.85, fov=30)], hk=dict(va=[[1.0, 0.08], [2.2, 0.05]]), am=dict(sfx=[['go-duc', 1.0, 0.5]]))
shot('s24', dai=4.0, **PHU, hu=[KIEM(mau=[0.9, 0.35, 0.4])] + PHU_MAU(3, 1.2, 0.8), nv=dict(vl=VLn(TT(1.0, handR=[KV[0], 1.28, KV[2]], fingR='chi'), mau=[0.94, 0.93, 0.93], bieucam_co=dict(sad=0.5, angry=0.5))), may=[cam(goc=25, xa=0.75, fov=28)])
shot('s25', dai=5.0, **PHU, hu=[KIEM(mau=DO, den=3.0), KIEM(mau=TIM, tu=3.0)] + BOC('do') + PHU_MAU(8, -1, 0), nv=dict(vl=VLn()), may=[dict(CAN_K, den=dict(vi=[KV[0] + 0.04, KV[1] + 0.05, KV[2] + 0.42]))], cham=[[0.6, 4.0, 0.5]], hk=dict(loc='saturate(1.2)'))
shot('s26', dai=4.0, **PHU, hu=[KIEM(mau=TIM), dict(loai='loe-diem', vi=[KV[0] + 0.15, KV[1], KV[2] + 0.01], tu=1.2, mau='do', co=0.04)], nv=dict(vl=VLn()), may=[dict(t=0, vi=[KV[0] + 0.15, KV[1] + 0.05, KV[2] + 0.35], nhin=[KV[0] + 0.12, KV[1], KV[2]], fov=30)])
shot('s27', dai=3.6, **PHU, hu=[KIEM(mau=TIM)], nv=dict(vl=VLn(QUYET(0.4), bieucam=[[0, dict(blink=1)], [1.2, dict(blink=0, angry=0.7)]])), may=[cam(goc=-20, xa=0.7, fov=28)], thoai=[vl4(1.4, 'Hợp!', to=0.9)])
RUNG_K = lambda t0, t1, n=14, a=0.01: [[t0 + (t1 - t0) * i / n, KV[0] + (a if i % 2 else -a) * (1 + i / n), KV[1], KV[2]] for i in range(n + 1)]
shot('s28', dai=5.0, **PHU, hu=[dict(loai='vat-bay', ten='kiem-bac', duong=[[0, *KV]] + RUNG_K(0.3, 5.0, 30), co=0.8, mau=TIM), dict(loai='hao-quang', vi=KV, tu=0.3, mau='tim')], nv=dict(vl=VLn()), may=[CAN_K], cham=[[0.4, 2.0, 0.5]], hk=dict(va=[[0.3, 0.06]]), am=dict(sfx=[['kiem-rung', 0.3, 0.6]]))
S[-1]['hu'][1] = dict(loai='loe-diem', vi=KV, tu=0.3, mau='tim', co=0.04)
shot('s29', dai=4.0, **PHU, hu=[KIEM(mau=TIM)], nv=dict(vl=VLn(QUYET(0), TT(0.8, handR=[0.1, 1.08, 0.42], handL=[-0.02, 0.95, 0.42], fingR='chi', fingL='palm'), TT(1.6, handR=[0.02, 0.95, 0.42], handL=[-0.1, 1.08, 0.42], fingR='palm', fingL='chi'), TT(2.4, handR=[0.06, 1.0, 0.4], handL=[-0.06, 1.0, 0.4], fingR='chi', fingL='chi'), khong_chop=True, bieucam_co=dict(angry=0.7))),
     may=[dict(t=0, vi=[0.15, 0.7, 1.05], nhin=[NGOI[0], 0.5, 0.4], fov=34)])
KHOI = lambda t0, n=6: [dict(loai='khoi', vi=[KV[0] - 0.2 + 0.08 * i, KV[1] + 0.05, KV[2]], tu=t0 + i * 0.35, mau='trang') for i in range(n)]
shot('s30', dai=5.0, **PHU, hu=[KIEM(mau=TIM, den=2.5), KIEM(mau=[0.7, 0.5, 0.75], tu=2.5)] + KHOI(0.6, 8), nv=dict(vl=VLn()), may=[CAN_K], am=dict(sfx=[['lua', 0.6, 0.4]]))
shot('s31', dai=4.0, **PHU, hu=KHOI(-1.2, 6) + [KIEM(mau=XANH, co=0.5, tu=2.6)], nv=dict(vl=VLn()), may=[dict(t=0, vi=[0.9, 0.9, 1.9], nhin=[0, 0.6, 0.45], fov=42)])
VET = [dict(loai='vat', ten='day', vi=[KV[0] - 0.05 + 0.05 * i, KV[1] + 0.005, KV[2] + 0.01], co=0.15, mau=[0.6, 0.05, 0.08], rot=[0, 0, 1.2]) for i in range(3)]
shot('s32', dai=6.5, **PHU, hu=[KIEM(mau=XANH, co=0.5)] + VET, nv=dict(vl=VLn()), may=[dict(CAN_K, den=dict(vi=[KV[0] + 0.04, KV[1] + 0.05, KV[2] + 0.38], fov=28))],
     thoai=[dan(0.4, 'Kiếm vẫn màu xanh — nhưng trên thân có thêm mấy vệt máu. Cỡ kiếm cũng thu lại nhiều — chỉ còn một nửa.')])
SOSANH = [KIEM(mau=[0.6, 0.6, 0.65], vi=[KV[0], KV[1] + 0.12, KV[2]], co=0.9), KIEM(mau=XANH, vi=[KV[0], KV[1] - 0.06, KV[2]], co=0.5)]
shot('s33', dai=10.0, **MC, hu=SOSANH + [dict(loai='loe-diem', vi=[KV[0] + 0.22, KV[1] - 0.06, KV[2]], tu=3.0, mau='lam2', co=0.02)], nv={}, may=[dict(t=0, vi=[KV[0], KV[1] + 0.03, KV[2] + 0.7], nhin=[KV[0], KV[1] + 0.03, KV[2]], fov=36)], hk=dict(loc='brightness(0.9)'), chu=[dict(text='1:5 → 1:15', kieu='goc', tu=2.0, den=9.6)],
     thoai=[dan(0.3, 'Khiến Vương Lâm kinh ngạc hơn — là chuôi kiếm gần như biến mất. Kiếm cũ, chuôi với thân là một phần năm; giờ — gần một phần mười lăm. Chuôi kiếm — coi như bỏ qua được.')])
# ĐOẠN E — LỘT XÁC "CỰC"
KIEM_M = lambda **k: KIEM(mau=XANH, co=0.5, **k)
shot('s34', dai=13.5, **PHU, hu=[KIEM_M(), dict(loai='hat-linh', tam=KV, r=0.15, cao=0.05, n=25, mau='lam2')], nv=dict(vl=VLn()), may=[CAN_K, dict(t=5.0, vi=[KV[0] - 0.4, KV[1] + 0.1, KV[2] + 0.4], nhin=KV, fov=34), cam(goc=-20, xa=0.9, fov=32, t=9.5)],
     thoai=[dan(0.3, 'Vương Lâm không biết: thanh kiếm huyết luyện này — theo cực cảnh của cậu củng cố — đang từ từ lột xác về "cực". Khi cuối cùng đạt tới cực cảnh — thuộc tính của kiếm, ở một phương diện nào đó, sẽ tới điểm tận cùng: vô sở bất dụng kỳ cực.')])
BUI3 = [dict(loai='bui-no', vi=v, tu=2.2 + i * 0.15) for i, v in enumerate([[-1.6, 1.2, -0.8], [1.5, 0.8, -1.0], [0.2, 1.9, -1.6]])]
shot('s35', dai=10.5, **PHU, hu=[KIEM_M(den=2.0), KIEM_M(tu=3.6)] + BUI3, nv=dict(vl=VLn(TT(1.6, handR=[0.2, 1.1, 0.55], fingR='chi'), TT(3.6))), may=[dict(t=0, vi=[1.2, 1.3, 2.2], nhin=[-0.2, 0.9, -0.3], fov=62), cam(goc=-25, xa=0.9, fov=32, t=5.5)], cham=[[2.0, 4.0, 0.5]], hk=dict(va=[[2.2, 0.05]]), am=dict(sfx=[['vut-nhanh', 2.0, 0.6], ['da-vo', 2.2, 0.3]]),
     thoai=[dan(0.3, 'Như bây giờ — thử một chút: tốc độ nhanh hơn trước. Dốc toàn lực — với nhãn lực hiện giờ, Vương Lâm không thấy được vệt bay của kiếm. Thêm thuấn di của kiếm — đáng sợ phi thường.')])
KD = [-1.2, -1]; NA = [1.4, -1]
shot('s36', dai=12.5, **MC, hu=[dict(loai='vet-sang', a=[-4, 1.2, -1], b=[KD[0] + 1.5, 1.2, KD[1]], tu=1.0, den=1.6, mau='luc'), dict(loai='suong-gia', nv='k', tu=1.5), dict(loai='vet-sang', a=[NA[0] - 3, 1.3, NA[1]], b=[NA[0] - 0.5, 1.3, NA[1]], tu=6.0, den=6.6, mau='luc'), dict(loai='khien-sang', nv='n', tu=5.5, mau='vang'), dict(loai='va-cham', vi=[NA[0] - 0.5, 1.3, NA[1]], tu=6.6, co=0.5, mau='vang')],
     nv=dict(k=dict(ma='ly-truong-lao', hd=[dung(KD, 90), dict(hd='nga', vi=KD, huong=90, t0=2.6)], hon=[0.9, 0.85, 0.8], hon_mo=0.85), n=dict(ma='ao-anh-lao-gia', hd=[dung(NA, -90)], hon=[1, 0.9, 0.6], hon_mo=0.85, co=1.1)), may=[dict(t=0, vi=[KD[0], 1.5, 3.0], nhin=[KD[0], 1.1, KD[1]], fov=44), dict(t=5.0, vi=[NA[0], 1.5, 3.0], nhin=[NA[0], 1.2, NA[1]], fov=44), dict(t=9.0, vi=[0, 1.8, 4.6], nhin=[0, 1.1, -1], fov=52)], hk=CO,
     thoai=[dan(0.3, 'Ít nhất — tu sĩ Kết Đan mà không mở pháp bảo phòng ngự, hoặc không có giáp — ăn một kiếm, sống chết khó lường. Đó là uy lực của cực cảnh trên pháp bảo: phá giới hạn của chính pháp bảo, đẩy một thuộc tính tới cực.')])
shot('s37', dai=13.0, **PHU, hu=[KIEM_M()] + ANH(), nv=dict(vl=VLn(bieucam_co=dict(relaxed=0.2, angry=0.3))), may=[cam(goc=-25, xa=0.8, fov=30), cam(goc=35, xa=1.3, fov=36, t=6.5)],
     thoai=[dan(0.3, 'Nhưng đối với Nguyên Anh — vẫn thiếu nhiều. Tu vi của Vương Lâm hiện giờ — chỉ mới Trúc Cơ; dù có cực cảnh, vẫn quá yếu. Cực cảnh — chỉ tới Nguyên Anh mới phát huy tối đa. Sự đáng sợ của nó — từ đó mới mở ra.')])
shot('s38', dai=5.0, **PHU, hu=[KIEM_M()] + [dict(loai='loe-diem', vi=[KV[0] - 0.1 + 0.1 * (i % 3), KV[1], KV[2] + 0.01], tu=0.6 + i * 0.8, den=1.0 + i * 0.8, mau='lam2', co=0.02) for i in range(5)], nv=dict(vl=VLn()), may=[dict(CAN_K, den=dict(vi=[KV[0] + 0.04, KV[1] + 0.05, KV[2] + 0.42]))])
# ĐOẠN F — KẾ HOẠCH
shot('s39', dai=4.0, **PHU, hu=[dict(loai='vat-bay', ten='kiem-bac', duong=[[0.6, *KV], [1.3, NGOI[0], 0.82, 0.45]], co=0.5, mau=XANH, den=1.35), dict(loai='loe-diem', vi=[NGOI[0], 0.82, 0.45], tu=1.3, mau='luc', co=0.03)], nv=dict(vl=VLn(bieucam=[[0.9, dict(aa=0.6)], [1.5, dict(angry=0.4, surprised=0.2)]])), may=[cam(goc=-25, xa=0.85, fov=30)], hk=dict(va=[[1.3, 0.04]]),
     thoai=[dan(1.8, 'Cậu nuốt kiếm vào trong người.')])
shot('s40', dai=10.0, **PHU, nv=dict(vl=VLn(TT(0.3, handR=[0.08, 0.95, 0.4], fingR='chi'))), may=[dict(t=0, vi=[0.25, 0.72, 1.05], nhin=[NGOI[0] + 0.15, 0.45, 0.45], fov=32), cam(goc=-20, xa=0.8, fov=30, t=5.0)],
     thoai=[dan(0.3, 'Lần bế quan chỉnh lý này — tốn một tháng. Tháng còn lại, cậu định tu luyện trong Thiên Nghịch châu — tin rằng ngày xuất quan, tu vi sẽ phá Trúc Cơ sơ kỳ, lên trung kỳ.')])
shot('s41', dai=9.0, **PHU, nv=dict(vl=VLn()), may=[cam(goc=20, xa=0.85, fov=32)],
     thoai=[dan(0.3, 'Tới trung kỳ — sẽ dùng được mấy pháp thuật uy lực lớn. Nhất là trong ngọc giản Thi Âm Tông có giới thiệu hồn quỷ thuật — gọi lệ hồn ra chiến đấu.')])
S.append(dict(ma='s41m', dai=2.0, boicanh='mong-canh', gio='dem', bc={}, hu=[dict(loai='vat', ten='ngoc-gian', vi=[0, 1.2, 0], co=3.0), dict(loai='suong-den', nv='h', tu=0.3)], nv=dict(h=dict(ma='hac-y-nhan', hd=[dict(hd='dung', vi=[0, -0.6], huong=0, cao=0.6)], hon=[0.5, 0.6, 0.9], hon_mo=0.6, bieucam_co=dict(angry=1, aa=0.8))), may=[dict(t=0, vi=[0, 1.6, 2.6], nhin=[0, 1.4, -0.4], fov=44)], hk=MO))
shot('s42', dai=6.5, **PHU, nv=dict(vl=VLn(bieucam_co=dict(angry=0.6))), may=[dict(cam(goc=-20, xa=0.75, fov=28), den=dict(fov=26))],
     thoai=[dan(0.3, 'Để khi đối đầu Đằng Hoá Nguyên đoạt được hồn kỳ — Vương Lâm vắt óc, dốc mọi thủ đoạn có thể dùng.')])
S.insert(len(S) - 1, dict(ma='s42m', dai=1.4, boicanh='man-hoang', gio='chang-vang', bc={}, hu=[dict(loai='co-phuon', vi=[0.4, 0, -0.2], mau=0x141216, cao=2.4, huong=90)], nv=dict(d=dict(ma='dang-hoa-nguyen', hd=[dung([0, 0], 20, 'sau')], bieucam_co=dict(angry=0.6))), may=[cam('d', goc=20, xa=1.2, fov=34)], hk=MO))
shot('s43', dai=4.0, **PHU, hu=[dict(loai='vat', ten='ho-lo', nv='vl', xuong='leftHand', co=1.0), dict(loai='loe-diem', vi=[NGOI[0], 0.72, 0.4], tu=1.6, mau='tim', co=0.03)], nv=dict(vl=VLn(TT(0.4, handR=[0.02, 0.72, 0.15], handL=[-0.2, 0.55, 0.35], fingR='palm', fingL='cam'), TT(2.2, handL=[-0.2, 0.55, 0.35], fingL='cam'), bieucam=[[2.0, dict(blink=1, relaxed=0.5)]])), may=[dict(t=0, vi=[0.9, 0.9, 1.9], nhin=[0, 0.5, 0.4], fov=42)])
# ĐOẠN G — MỘNG CẢNH (xám, vật sáng thanh dài)
def VATSANG(n=24, seed=0, t1=12, r=5, tam=[0, 1.6, 0], tu=-1):
    h = []
    for i in range(n):
        a = (i * 2.399 + seed); rr = 1.4 + (i * 0.37 % 1) * r
        p0 = [round(tam[0] + math.cos(a) * rr, 2), round(tam[1] + (i % 5) * 0.5 - 0.8, 2), round(tam[2] + math.sin(a) * rr - 2, 2)]
        p1 = [round(p0[0] + math.cos(a * 3) * 0.6, 2), round(p0[1] + 0.2 * math.sin(a), 2), round(p0[2] + math.sin(a * 3) * 0.6, 2)]
        h.append(dict(loai='vat-bay', ten='ngoc-gian', duong=[[0, *p0], [t1, *p1]], co=4.0, mau=[0.85, 0.92, 1.0], rot=[0, a, 1.5708]))
    return h + [dict(loai='hat-linh', tam=tam, r=r, cao=3, n=120, mau='trang', tu=tu)]
TANG = [dict(loai='man-sang', vi=[0, 7, 0], r=40, tu=-1, mau=0x1c1c22)]
MCX = dict(MC, dienanh=dict(preset='may-xam'))
VLm = lambda *hd, **k: VLd(*hd, **k)
shot('s44', dai=10.5, **MCX, hu=TANG + VATSANG(18, 0, 10.5), nv=dict(vl=VLm(dung([0, 0], 0), tt([0, 0], 0, t0=1.0, head=[-0.45, 0, 0]))), may=[dict(t=0, vi=[0, 1.6, 4], nhin=[0, 1.6, 0], fov=50, den=dict(vi=[0, 2.6, 7.5])), dict(t=6.0, vi=dict(nv='vl', bo='dau', goc=-20, xa=0.9, cao=-0.3), nhin=[0, 4, -2], fov=40)], hk=XAM, am=dict(nhac='tram'),
     thoai=[dan(0.3, 'Có một thời gian Vương Lâm không tu trong mộng cảnh. Bốn bề xám mờ, vô biên vô tận; trên đầu trôi một tầng chất xám, đen kịt — ngẩng nhìn, một cảm giác áp bức mãnh liệt dâng lên.')])
shot('s45', dai=9.5, **MCX, hu=TANG + VATSANG(30, 1, 9.5), nv=dict(vl=VLm(dung([0, 0], 0), dung([0, 0], 60, t0=3.0, tu_huong=0, xoay=1.0))), may=[dict(t=0, vi=[-3, 1.8, 3], nhin=[0, 1.6, -1], fov=56, den=dict(vi=[3, 1.8, 3]))], hk=XAM,
     thoai=[dan(0.3, 'Xung quanh đầy vật sáng hình thanh dài, toả đốm sáng mờ. Trước kia chúng bất động. Từ khi thuỷ thuộc tính viên mãn — như được rót sinh khí — chúng bắt đầu trôi lung tung.')])
VS1 = [0.45, 1.3, 0.35]
shot('s46', dai=4.0, **MCX, hu=TANG + [dict(loai='vat-bay', ten='ngoc-gian', duong=[[0, VS1[0] - 0.1, VS1[1], VS1[2]], [4, VS1[0] + 0.1, VS1[1], VS1[2]]], co=4.0, mau=[0.85, 0.92, 1.0], rot=[0, 0, 1.5708])], nv=dict(vl=VLm(dung([0, 0], 30), tt([0, 0], 30, t0=0.6, handR=[0.05, 1.3, 0.5], fingR='palm'), tt([0, 0], 30, t0=1.6, handR=[0.15, 1.3, 0.55], fingR='palm'), tt([0, 0], 30, t0=2.6, handR=[0.05, 1.3, 0.5], fingR='cam'))), may=[dict(t=0, vi=[0.9, 1.4, 1.2], nhin=VS1, fov=36)], hk=XAM,
     thoai=[dan(1.0, 'Như không cùng một không gian — sờ thế nào cũng không chạm được.')])
SEN = [[round(math.cos(i * 0.785) * 0.8, 2), 1.6 + round(math.sin(i * 0.785) * 0.8, 2), -1.5] for i in range(8)]
XEP = [dict(loai='vat-bay', ten='ngoc-gian', duong=[[0, round(math.cos(i) * 3, 2), 1 + (i % 3), round(math.sin(i) * 3 - 2, 2)], [1.6, *SEN[i]], [2.6, *SEN[i]], [3.4, round(math.cos(i) * 4, 2), 2 + (i % 2), round(math.sin(i) * 4 - 2, 2)], [4.2, round(math.cos(i) * 4, 2), 2 + (i % 2), round(math.sin(i) * 4 - 2, 2)], [5.4, 0.2 * (i % 3), 1.6 + 0.15 * (i // 3), -1.5]], co=4.0, mau=[0.85, 0.92, 1.0], rot=[0, 0, i * 0.785]) for i in range(8)]
shot('s47', dai=6.0, **MCX, hu=TANG + XEP, nv=dict(vl=VLm(dung([0, 1.0], 180), tt([0, 1.0], 180, t0=0.6, handR=[-0.2, 1.4, 0.5], fingR='chi'))), may=[dict(t=0, vi=[1.6, 1.8, 2.6], nhin=[0, 1.6, -1.2], fov=52)], cham=[[1.0, 5.0, 0.5]], hk=XAM,
     thoai=[dan(0.3, 'Nhưng cậu điều khiển được: xếp hình, tản ra, tụ lại — cậu nghĩ gì, chúng đáp nấy.')])
# ĐOẠN H — LỊCH SỬ CHÂU
shot('s48', dai=12.5, **MCX, hu=TANG + VATSANG(18, 2, 12.5), nv=dict(vl=VLm(dung([0, 0], 20), bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-20, xa=0.8, fov=30), dict(t=6.0, vi=[-2, 1.6, 2.8], nhin=[0, 1.5, -0.5], fov=50)], hk=XAM,
     thoai=[dan(0.3, 'Về những vật sáng này — cậu từng hỏi Tư Đồ Nam. Tư Đồ Nam cũng không rõ. Theo lời lão: Thiên Nghịch châu cực kỳ quỷ dị — mộng cảnh chỉ là một công dụng; còn chuyện thời gian đổi khác trong châu — lão cũng không tìm hiểu được.')])
TDN_V = [0, -1]
TDNd = lambda *hd, **k: dict(dict(ma='tu-do-nam', hd=list(hd) or [dung(TDN_V, 0, 'sau', cao=1.6)], bieucam_co=dict(angry=0.2)), **k)
CHAU_TAY = dict(loai='qua-cau', vi=[TDN_V[0] + 0.35, 3.0, TDN_V[1] + 0.2], r=0.12, mau=[0.2, 0.15, 0.25])
QUY8 = {f'q{i}': dict(ma=['de-tu-hnp', 'ly-truong-lao', 'trung-nien-huyen-dao', 'hac-y-nhan'][i % 4], hd=[dict(hd='quy', vi=[round(-3 + i * 0.85, 2), 2.2 + (i % 2) * 0.6], huong=180, lay=0.9)], mau=[0.45, 0.42, 0.45]) for i in range(8)}
shot('s49', dai=8.5, **MC, hu=[CHAU_TAY, dict(loai='loe-diem', vi=CHAU_TAY['vi'], mau='tim', co=0.2)], nv=dict(QUY8, t=TDNd(dung(TDN_V, 0, 'sau', cao=1.6), tt(TDN_V, 0, t0=0.3, handR=[0.3, 1.5, 0.4], fingR='cam', cao=1.6))), may=[dict(t=0, vi=[0, 1.4, 7], nhin=[0, 2.2, 0], fov=54)], hk=CO,
     thoai=[dan(0.3, 'Lão chỉ biết: với thân phận đệ nhất cường giả nước tu chân cấp sáu — lúc lão cướp được hạt châu, vốn dĩ trên thế giới tu chân không ai dám chọc lão.')])
CG4 = {f'c{i}': dict(ma='hac-y-nhan', hd=[dict(hd='dung', vi=[200, 200], huong=0), dung([round(-3 + i * 2, 1), -3.0], 0, t0=0.8 + i * 0.3, cao=3.0)], hon=[0.35, 0.3, 0.45], hon_mo=0.9, co=1.3) for i in range(4)}
shot('s50', dai=11.5, **MC, hu=[dict(loai='vet-sang', a=[-3 + i * 2, 3.8, -3], b=[TDN_V[0], 2.4, TDN_V[1]], tu=2.4 + i * 0.4, den=3.0 + i * 0.4, mau='tim') for i in range(4)] + [dict(loai='hat-linh', tam=[TDN_V[0], 2.4, TDN_V[1]], r=0.8, cao=2, n=120, mau='vang2', tu=6.0), dict(loai='qua-cau', duong=[[6.2, TDN_V[0], 2.6, TDN_V[1]], [7.6, TDN_V[0] + 0.35, 3.0, TDN_V[1] + 0.2]], r=0.05, mau=[1, 0.95, 0.7], den=7.7)],
     nv=dict(CG4, t=TDNd(dung(TDN_V, 0, 'sau', cao=1.6), tt(TDN_V, 0, t0=2.6, handR=[-0.2, 2.9, 0.5], handL=[0.2, 2.9, 0.5], fingR='palm', fingL='palm', cao=1.6), dict(hd='dung', vi=[200, 200], huong=0, t0=6.2))), may=[dict(t=0, vi=[0, 2.2, 7.5], nhin=[0, 2.6, -1.5], fov=58), dict(t=6.0, vi=[1.6, 2.6, 3.0], nhin=[TDN_V[0], 2.6, TDN_V[1]], fov=44)], hk=dict(CO, va=[[2.6 + i * 0.4, 0.05] for i in range(4)]),
     thoai=[dan(0.3, 'Nhưng sự thật không như vậy. Không biết từ đâu bỗng xuất hiện mấy cường giả — tu vi mạnh tới khó tin — điên cuồng truy sát, ép lão phải bỏ nhục thân, trốn vào Thiên Nghịch châu — mới may mắn thoát.')])
HANG_QUEN = {f'k{i}': dict(ma=['trung-nien-huyen-dao', 'ly-truong-lao', 'phac-nam-tu', 'ao-anh-lao-gia'][i], hd=[dung([round(-4 + i * 1.1, 1), 0.6], 30)], hon=[1, 0.9, 0.7], hon_mo=0.8) for i in range(4)}
shot('s51', dai=11.0, **MC, nv=dict(HANG_QUEN, t=TDNd(dung([0.8, 0.8], -30)), **{f'c{i}': dict(ma='hac-y-nhan', hd=[dung([round(2.2 + i * 0.9, 1), -1.6], -60)], hon=[0.35, 0.3, 0.45], hon_mo=0.9, co=1.2) for i in range(4)}), may=[dict(t=0, vi=[-1, 1.8, 6.5], nhin=[0, 1.2, -0.3], fov=56), dict(t=6.0, vi=[0.8, 1.6, 3.4], nhin=[2.6, 1.5, -1.6], fov=42)], hk=CO,
     thoai=[dan(0.3, 'Tư Đồ Nam từng phân tích: những kẻ truy sát tuyệt không phải người tinh cầu này. Tới cảnh giới của lão — cường giả bản tinh, lão gần như quen hết. Mấy kẻ ấy — tu vi phần lớn ngang lão.')])
md = open(os.path.join(D, '..', '..', '..', 'kich-ban', 'tap-56.md'), encoding='utf8', errors='replace').read()
import re
def DAN_KB(ma):
    b = re.search(rf'#### S56-{ma} .*?(?=\n####|\n## )', md, re.S).group(0)
    return [m.group(1).replace('**', '') for m in re.finditer(r'- DẪN: "(.*)"', b)]
def LOI_KB(ma, vai):
    b = re.search(rf'#### S56-{ma} .*?(?=\n####|\n## )', md, re.S).group(0)
    return [m.group(1).replace('**', '') for m in re.finditer(rf'- {vai}[^:]*: "(.*)"', b)]
CG7 = dict(ma='ao-anh-lao-gia', hd=[dung([0.8, -3], -10, 'sau', cao=1.0)], hon=[1.0, 0.82, 0.3], hon_mo=0.95, co=3.2)
shot('s52', dai=18.5, **MC, hu=[dict(loai='hao-quang', nv='g', tu=0, mau='vang'), dict(loai='hat-linh', tam=[0.8, 4, -3], r=2.5, cao=5, n=150, mau='vang2')], nv=dict(g=CG7, t=TDNd(dung([-1.2, 1.2], 160), co=0.55), **{f'c{i}': dict(ma='hac-y-nhan', hd=[dung([round(-2.6 + i * 1.3, 1) if i < 2 else round(2.8 + (i - 2) * 1.0, 1), -2.0], 0)], hon=[0.35, 0.3, 0.45], hon_mo=0.9, co=1.2) for i in range(4)}),
     may=[dict(t=0, vi=[-1.4, 0.6, 4.2], nhin=[0.6, 3.2, -3], fov=60, den=dict(nhin=[0.6, 5.0, -3])), dict(t=6.5, vi=[-2.6, 1.6, 2.6], nhin=[-1.2, 0.9, 1.2], fov=40), dict(t=12.5, vi=[0, 3, 9], nhin=[0.4, 3, -2], fov=60)], hk=CO_V,
     thoai=[dan(0.3, ' '.join(DAN_KB('52')))])
VONG7 = [dict(loai='qua-cau', vi=[6, 4, -14], r=1.2, mau=[0.6, 0.5, 0.9])] + [dict(loai='man-sang', vi=[6, 4, -14], r=1.6 + i * 0.45, tu=1.0 + i * 0.3, mau=0xd0c0ff) for i in range(7)]
shot('s53', dai=12.5, **MC, hu=VONG7 + [dict(loai='vet-sang', a=[0.8, 4, -3], b=[6, 4, -14], tu=0.4, den=2.0, mau='vang')], nv=dict(g=dict(CG7, hd=[dung([0.8, -3], -10, 'sau', cao=1.0), dict(hd='dung', vi=[200, 200], huong=0, t0=0.6)])), may=[dict(t=0, vi=[-3, 3, 6], nhin=[3, 4, -9], fov=58, den=dict(vi=[-4, 3.4, 8])), dict(t=6.5, vi=[3, 4.2, -8], nhin=[6, 4, -14], fov=44)], hk=CO_V, chu=[dict(text='Nước tu chân cấp bảy', kieu='goc', tu=2.0, den=6.0)],
     thoai=[dan(0.3, ' '.join(DAN_KB('53')))])
shot('s54', dai=14.0, **PHU, hu=[dict(loai='loe-diem', vi=[NGOI[0], 0.72, 0.4], tu=0.2, mau='tim', co=0.03)], nv=dict(vl=VLn(bieucam_co=dict(blink=1, relaxed=0.4))), may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=10, xa=0.42), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0.08]), fov=30), cam(goc=-25, xa=0.9, fov=32, t=7.0)], hk=dict(loc='sepia(0.3) brightness(0.9)'),
     thoai=[noi('tdn', None, 0.3, ' '.join(LOI_KB('54', 'TDN')), vong=True)])
# ĐOẠN I — THỰC LỰC
shot('s55', dai=8.0, **MCX, hu=TANG + VATSANG(14, 3, 8), nv=dict(vl=VLm(dung([0, 0], 20), tt([0, 0], 20, t0=3.0, head=[0.25, 0, 0]), dung([0, 0], 20, t0=3.6))), may=[cam(goc=-20, xa=0.8, fov=30)], hk=XAM,
     thoai=[dan(0.3, ' '.join(DAN_KB('55')))])
CAT = [dict(loai='hat-linh', tam=[0, 1.6, -1.5], r=0.2, cao=1.2, n=60, mau='vang2'), dict(loai='vat', ten='bong-den', vi=[1.4, 0.8, -1.2], co=1.0)] + [dict(loai='loe-diem', vi=[1.4, 1.1 + 0.15 * i, -1.2], tu=1.0 + i * 1.5, mau='vang', co=0.05) for i in range(4)]
shot('s56', dai=7.5, **MC, hu=CAT, nv=dict(r=dict(ma='de-tu-hnp', hd=[di([-3, -0.5], [0, -0.5], 0, 7.5, chay=True)], co=0.8)), may=[dict(t=0, vi=[0, 1.6, 4.6], nhin=[0, 1.2, -1], fov=52)], hk=CO,
     thoai=[dan(0.3, ' '.join(DAN_KB('56')))])
BAC = [('de-tu-hnp', 0), ('ly-truong-lao', 1), ('trung-nien-huyen-dao', 2), ('ao-anh-lao-gia', 3)]
BACd = {f'b{i}': dict(ma=m, hd=[dung([-3 + i * 2, -1], -60, 'sau', cao=i * 1.0)], bieucam_co=dict(angry=0.3, happy=0.2), nhin=[[0, [-3 + (i - 1) * 2, i * 1.0, 0]]]) for m, i in BAC}
shot('s57', dai=19.5, **MC, hu=[dict(loai='suong-gia', nv=f'n{j}', tu=14.0 + j * 0.2) for j in range(4)], nv=dict(BACd, **{f'n{j}': dict(ma='de-tu-hnp', hd=[dung([0.2 + j * 0.5, 1.2], 120), dict(hd='nga', vi=[0.2 + j * 0.5, 1.2], huong=120, t0=14.6 + j * 0.2)], co=0.8) for j in range(4)}),
     may=[dict(t=0, vi=[-4.6, 1.2, 3.2], nhin=[-2.5, 0.8, -1], fov=48), dict(t=6.5, vi=[-0.5, 2.0, 4.0], nhin=[0, 1.8, -1], fov=50), dict(t=13.0, vi=[2.4, 3.6, 5.5], nhin=[2, 2.6, -1], fov=56, den=dict(nhin=[2, 3.6, -1]))], hk=dict(CO, va=[[14.0, 0.05]]),
     thoai=[dan(0.3, ' '.join(DAN_KB('57')))])
shot('s58', dai=12.5, **MCX, hu=TANG, nv=dict(vl=VLm(dung([0, 0], 20), khong_chop=True, bieucam_co=dict(angry=0.5, relaxed=0.3))), may=[dict(cam(goc=-20, xa=0.8, fov=30), den=dict(fov=28)), cam(goc=30, xa=1.3, fov=36, t=6.5)], hk=XAM,
     thoai=[dan(0.3, ' '.join(DAN_KB('58')))])
MO_CHUOI = [dict(ma='s59a', dai=1.6, boicanh='cho-huyen', gio='sang', bc={'cong': True}, nv=dict(d=dict(ma='dang-le', hd=[dung([0, 0], 20)], bieucam_co=dict(happy=0.4, angry=0.4))), may=[cam('d', goc=20, xa=0.8, fov=30)], hk=MO),
            dict(ma='s59b', dai=1.6, boicanh='man-hoang', gio='chang-vang', bc={}, hu=[dict(loai='co-phuon', vi=[x, 0, -6], mau=0x5a1810, cao=3.0, huong=90) for x in (-4, 0, 4)], nv={}, may=[dict(t=0, vi=[0, 1.6, 6], nhin=[0, 2.6, -6], fov=54)], hk=MO),
            dict(ma='s59c', dai=1.6, boicanh='nha-vuong', gio='chang-vang', bc={}, nv=dict(c=dict(ma='cha-gia', hd=[dung([-0.35, 0], 10)], bieucam_co=dict(happy=0.6)), m=dict(ma='me-gia', hd=[dung([0.35, 0], -10)], bieucam_co=dict(happy=0.7))), may=[dict(t=0, vi=[0, 1.5, 2.6], nhin=[0, 1.45, 0], fov=36)], hk=MO, am=dict(nhac='tram'))]
shot('s59', dai=15.5, **MCX, hu=TANG, nv=dict(vl=VLm(dung([0, 0], 20), tt([0, 0], 20, t0=9.0, handR=[0.05, 1.3, 0.18], fingR='om'), bieucam=[[0, dict(angry=0.4)], [9.0, dict(sad=0.9, angry=0.5)]])), may=[cam(goc=-20, xa=0.75, fov=28), cam(goc=25, xa=0.9, fov=30, t=8.0)], hk=XAM,
     thoai=[nghi(0.3, ' '.join(LOI_KB('59', 'NGHĨ VL27A')))])
for x in MO_CHUOI: S.insert(len(S) - 1, x)
# ĐOẠN K — NGUYÊN ANH TƯ ĐỒ NAM
GON = [dict(loai='man-sang', vi=[0, 0.05, 0], r=0.6 + i * 0.8, tu=0.6 + i * 0.5, mau=0xe0e8ff) for i in range(5)]
shot('s60', dai=4.0, **MCX, hu=TANG + GON, nv=dict(vl=VLm(dung([0, 0], 20), bieucam=[[0.4, dict(blink=1, relaxed=0.5)]])), may=[dict(t=0, vi=[1.6, 1.6, 3.0], nhin=[0, 1.2, 0], fov=48)], hk=XAM)
CUA = [2.2, -1.0]
CUA_VS = [[CUA[0] + (-0.55 if i < 5 else 0.55) if i < 10 else CUA[0] - 0.55 + (i - 10) * 0.22, 0.2 + (i % 5) * 0.45 if i < 10 else 2.4, CUA[1]] for i in range(16)]
TU_CUA = [dict(loai='vat-bay', ten='ngoc-gian', duong=[[0, round(math.cos(i) * 3, 2), 1 + (i % 3) * 0.6, round(math.sin(i) * 3 - 1, 2)], [1.0 + i * 0.12, *CUA_VS[i]], [9, *CUA_VS[i]]], co=4.0, mau=[0.85, 0.92, 1.0], rot=[0, 0, 0 if i < 10 else 1.5708]) for i in range(16)]
shot('s61', dai=5.0, **MCX, hu=TANG + TU_CUA + [dict(loai='loe-diem', vi=[CUA[0], 1.2, CUA[1]], tu=3.6, mau='trang', co=0.08)], nv=dict(vl=VLm(dung([0, 0], 60), tt([0, 0], 60, t0=0.4, handR=[0.06, 1.1, 0.35], handL=[-0.06, 1.1, 0.35], fingR='chi', fingL='chi'), tt([0, 0], 60, t0=1.4, handR=[-0.1, 1.35, 0.6], fingR='chop'))), may=[dict(t=0, vi=[-1.6, 1.6, 3.6], nhin=[1.2, 1.2, -0.6], fov=54)], cham=[[0.6, 4.0, 0.5]], hk=XAM)
CUAh = TANG + [dict(loai='vat', ten='ngoc-gian', vi=v, co=4.0, mau=[0.85, 0.92, 1.0], rot=[0, 0, 0 if i < 10 else 1.5708]) for i, v in enumerate(CUA_VS)] + [dict(loai='loe-diem', vi=[CUA[0], 1.2, CUA[1]], tu=-1, mau='trang', co=0.08)]
shot('s62', dai=10.0, **MCX, hu=CUAh, nv=dict(vl=VLm(dung([0, 0], 60))), may=[dict(t=0, vi=[CUA[0] - 0.6, 1.3, CUA[1] + 2.6], nhin=[CUA[0], 1.2, CUA[1]], fov=44)], hk=XAM,
     thoai=[dan(0.3, ' '.join(DAN_KB('62')))])
shot('s63', dai=4.0, **MCX, hu=CUAh + [dict(loai='loe-diem', vi=[CUA[0], 1.2, CUA[1]], tu=2.6, mau='trang', co=0.15)], nv=dict(vl=VLm(di([0, 0], [CUA[0], CUA[1] + 0.1], 0.3, 2.6), dict(hd='dung', vi=[200, 200], huong=0, t0=2.8))), may=[dict(t=0, vi=[-1.4, 1.5, 2.6], nhin=[CUA[0] - 0.4, 1.2, CUA[1]], fov=50)], hk=XAM)
NA_V = [1.6, -3.5]
NATDN = lambda **k: dict(dict(ma='nguyen-anh-tu-do-nam', hd=[dict(hd='toa-thien', vi=NA_V, huong=-20, cao=2.6, mo_mat=False)], co=5.0, bieucam_co=dict(blink=1, angry=0.2)), **k)
TIA = [dict(loai='vet-sang', a=[NA_V[0], 5.5, NA_V[1]], b=[NA_V[0] + math.cos(i * 0.52) * 9, 5.5 + math.sin(i * 0.52) * 7, NA_V[1] - 1], tu=-1, mau='trang') for i in range(12)]
MC2 = dict(MCX)
shot('s64', dai=4.0, **MC2, hu=TANG + VATSANG(36, 4, 4, r=4) + [dict(loai='loe-diem', vi=[-1.5, 1.2, 1.5], tu=0.3, mau='trang', co=0.15)], nv=dict(vl=VLm(dict(hd='dung', vi=[200, 200], huong=0), dung([-1.5, 1.5], 150, t0=0.5))), may=[dict(t=0, vi=[-3.6, 1.6, 4.4], nhin=[-1, 1.4, 0], fov=54)], hk=dict(loc='grayscale(0.9) brightness(0.8) contrast(1.2)'))
shot('s65', dai=7.0, **MC2, hu=TANG + TIA + [dict(loai='hao-quang', nv='na', tu=0, mau='trang')], nv=dict(na=NATDN(), vl=VLm(dung([-1.5, 1.5], 150), tt([-1.5, 1.5], 150, t0=0.6, head=[-0.4, 0, 0]))), may=[dict(t=0, vi=[-2.4, 0.5, 3.4], nhin=[NA_V[0], 4.0, NA_V[1]], fov=62, den=dict(nhin=[NA_V[0], 6.0, NA_V[1]]))], cham=[[0, 7, 0.5]], hk=dict(loc='grayscale(0.9) brightness(0.8) contrast(1.2)'), am=dict(sfx=[['trong', 0.6, 0.4, 5.0]], nhac='tram'))
shot('s66', dai=6.0, **MC2, hu=TANG + TIA, nv=dict(na=NATDN()), may=[dict(cam('na', goc=0, xa=1.0, fov=34, cao=0.1), den=dict(fov=30))], hk=dict(loc='grayscale(0.8) brightness(0.8) contrast(1.2)'))
shot('s67', dai=6.0, **MC2, hu=TANG + TIA + [dict(loai='hat-linh', tam=[NA_V[0], 5.4, NA_V[1]], r=0.8, cao=1.4, n=80, mau='lam2')], nv=dict(na=NATDN()), may=[cam('na', bo='nguc', goc=15, xa=1.4, fov=36)], hk=dict(loc='grayscale(0.7) brightness(0.85) contrast(1.2)'))
shot('s68', dai=4.0, **MC2, hu=TANG + TIA + [dict(loai='hao-quang', nv='na', tu=0, mau='trang', xung=40)], nv=dict(na=NATDN(), vl=VLm(dung([-1.5, 1.5], 150))), may=[dict(t=0, vi=[-4, 2, 6], nhin=[0, 3.5, -2], fov=62)], hk=dict(loc='grayscale(0.9) brightness(0.8) contrast(1.2)'))
shot('s69', dai=11.5, **MC2, hu=TANG, nv=dict(na=NATDN(), vl=VLm(dung([-1.5, 1.5], 150), tt([-1.5, 1.5], 150, head=[-0.4, 0, 0]), bieucam_co=dict(surprised=0.8, sad=0.3), khong_chop=True)), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-20, xa=0.8, cao=-0.35), nhin=dict(nv='vl', bo='dau', lech=[0, 0.05, 0]), fov=32), dict(t=6.0, vi=[-2.2, 1.0, 3.6], nhin=[NA_V[0], 4.2, NA_V[1]], fov=58)], hk=dict(loc='grayscale(0.9) brightness(0.8) contrast(1.2)'), chu=[dict(text='Nguyên anh Tư Đồ Nam', kieu='goc', tu=1.0, den=5.0)],
     thoai=[dan(0.3, ' '.join(DAN_KB('69')))])
shot('s70', dai=11.0, **MC, hu=[dict(loai='hao-quang', nv='a', tu=1.0, mau='vang')], nv=dict(t=dict(ma='tu-do-nam', hd=[dung([0, -0.6], 0)], hon=[0.9, 0.85, 0.8], hon_mo=0.55), a=dict(ma='nguyen-anh-tu-do-nam', hd=[dict(hd='toa-thien', vi=[0, -0.6], huong=0, cao=0.9), dict(hd='toa-thien', vi=[0, -0.6], huong=0, cao=0.9, t0=6.0)], co=0.15)), may=[dict(t=0, vi=[0, 1.3, 3.0], nhin=[0, 1.0, -0.6], fov=44), dict(t=6.0, vi=[0, 2.0, 5.5], nhin=[0, 1.8, -0.6], fov=54)], hk=CO,
     thoai=[dan(0.3, ' '.join(DAN_KB('70')))])
S.append(dict(ma='s70b', dai=3.0, boicanh='mong-canh', gio='dem', bc={}, hu=[dict(loai='hao-quang', nv='a', tu=0, mau='vang')], nv=dict(t=dict(ma='tu-do-nam', hd=[dung([-0.8, 0], 20)], hon=[0.9, 0.85, 0.8], hon_mo=0.55), a=dict(ma='nguyen-anh-tu-do-nam', hd=[dict(hd='toa-thien', vi=[1.0, -0.4], huong=-20, cao=0.6)], co=1.6)), may=[dict(t=0, vi=[0, 2.0, 6], nhin=[0.2, 1.8, -0.4], fov=56)], hk=CO))
# ĐOẠN L — THỔ NẠP
VLt = [-0.6, 1.4]
TTm = lambda t0=None, **p: dict(dict(hd='toa-thien', vi=VLt, huong=160, cao=0, mo_mat=True, p=p), **({'t0': t0} if t0 is not None else {}))
shot('s71', dai=5.0, **MC2, hu=TANG + [dict(loai='vat', ten='ho-lo', nv='vl', xuong='rightHand', co=1.0)], nv=dict(na=NATDN(), vl=VLm(TTm(), TTm(0.8, handR=[0.02, 1.48, 0.2], fingR='cam', head=[-0.3, 0, 0]), TTm(3.2, handR=[0.2, 0.9, 0.4], fingR='cam'))), may=[cam(goc=20, xa=1.0, fov=34)], hk=dict(loc='grayscale(0.9) brightness(0.8) contrast(1.2)'))
shot('s72', dai=9.0, **MC2, hu=TANG + [dict(loai='cuon-gio', tam=[VLt[0], 0.6, VLt[1]], r=0.6, cao=1.2, tu=1.0), dict(loai='hat-linh', tam=[VLt[0], 0.6, VLt[1]], r=0.7, cao=1.2, n=60, mau='lam')] + VATSANG(20, 5, 9, r=4, tam=[NA_V[0], 3, NA_V[1] + 2]), nv=dict(na=NATDN(), vl=VLm(TTm(bieucam_co=dict(blink=1)))), may=[dict(t=0, vi=[-3.5, 1.4, 4], nhin=[0, 2.4, -1.4], fov=60)], hk=dict(loc='grayscale(0.9) brightness(0.8) contrast(1.2)'),
     thoai=[dan(0.3, ' '.join(DAN_KB('72')))])
S[-1]['nv']['vl']['hd'][0]['mo_mat'] = False
shot('s73', dai=4.0, **MC2, hu=TANG + [dict(loai='hat-linh', tam=[NA_V[0], 5.4, NA_V[1]], r=0.8, cao=1.4, n=120, mau='lam2'), dict(loai='loe-diem', vi=[NA_V[0], 5.4, NA_V[1] + 0.4], tu=1.6, mau='lam2', co=0.2)], nv=dict(na=NATDN()), may=[cam('na', bo='nguc', goc=15, xa=1.4, fov=36)], hk=dict(loc='grayscale(0.7) brightness(0.85) contrast(1.2)'))
shot('s74', dai=5.0, **MC2, hu=TANG + VATSANG(30, 6, 5, r=9, tam=[0, 3, 0]), nv=dict(na=NATDN(), vl=VLm(TTm())), may=[dict(t=0, vi=[-6, 6, 14], nhin=[0.5, 2.5, -2], fov=60, den=dict(vi=[-9, 12, 24]))], hk=dict(loc='grayscale(0.9) brightness(0.8) contrast(1.2)'))
shot('s75', dai=4.0, **PHU, hu=[dict(loai='loe-diem', vi=[NGOI[0], 0.72, 0.4], tu=-1, mau='tim', co=0.02)] + [dict(loai='suong', vi=[round(math.cos(a) * 1.9, 2), 1.2, round(0.3 + math.sin(a) * 1.9, 2)], tu=-1) for a in (0.5, 2.0, 3.6, 5.0)], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[0.9, 1.1, 2.0], nhin=[0, 0.5, 0.3], fov=46)], hk=dict(loc='brightness(1.05) saturate(0.8)'))
S[-1]['nv']['vl']['hd'][0]['mo_mat'] = False
shot('s76', dai=4.0, **PHU, hu=[dict(loai='loe-diem', vi=[NGOI[0] + 0.03 * (i - 1), 0.74, 0.42], tu=0.5 + i * 1.0, den=1.3 + i * 1.0, mau='tim', co=0.02) for i in range(3)], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[NGUC := dict(t=0, vi=dict(nv='vl', bo='nguc', goc=10, xa=0.42), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0.08]), fov=30)])
shot('s77', dai=4.0, **PHU, hu=[dict(loai='vet-sang', a=[-1.6 + i * 0.8, 0.02, -1.0], b=[-1.2 + i * 0.8, 0.02, -1.4], tu=1.2, den=1.8, mau='lam2') for i in range(4)] + [dict(loai='suong', vi=[0, 1.2, -1.8], tu=-1)], nv={}, may=[dict(t=0, vi=[0.4, 1.0, 1.4], nhin=[-0.2, 0.6, -1.4], fov=52)])
shot('s78', dai=5.0, **PHU, hu=ANH(), nv=dict(vl=VLn(bieucam_co=dict(blink=1, angry=0.25))), may=[dict(cam(goc=-20, xa=0.75, fov=28), den=dict(fov=26))], hk=dict(fade_ra=0.8), chu=[dict(text='Tập sau: Cốc mở', kieu='giua', tu=3.6, den=5.0)], am=dict(sfx=[['gio', 3.4, 0.4]]))
S[-1]['nv']['vl']['hd'][0]['mo_mat'] = False

for s in S:  # đạo cụ cầm tay → cam của nhân vật
    con = []
    for h in s.get('hu', []):
        if h.get('loai') == 'vat' and h.get('nv'):
            v = s['nv'].get(h['nv'])
            if v is not None: v['cam'] = list(v.get('cam', [])) + [[h['ten'], h.get('xuong', 'rightHand'), dict(scale=h.get('co', 1.0))]]
        else: con.append(h)
    if 'hu' in s: s['hu'] = con
for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-56', tieu_de='Tiên Nghịch — Tập 56: Tế kiếm', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
