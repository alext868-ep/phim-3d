# Sinh shot Tập 42 "Quái nhân da lam" (Chương 88 – giữa 89) theo kich-ban/tap-42.md. Chạy: python shot/tap-42/_viet.py
# Bối cảnh: 'phe-tich' (chỗ ở VL giữa trận đá quanh (0,·,0); quái nhân từ sâu phế tích (−z) tới; xác thú mồi ở (0,·,4.5) ngoài trận) · 'mong-canh' sáng (tu ban ngày).
# Quái nhân: lam-phu-quai-nhan; ký hiệu loé = gan-xanh trắng lam + hao-quang; ảo ảnh: ao-anh-lao-gia từ hạt châu nứt.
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
def qn(at, text, **k): return noi('qn', 'qn', at, text, **k)
VL27, QN, ALG = 'vuong-lam-27t-truc-co', 'lam-phu-quai-nhan', 'ao-anh-lao-gia'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
PT = lambda gio='dem', han=1.0, **bc: dict(boicanh='phe-tich', gio=gio, bc=dict(han=han, **bc))
DEM = dict(loc='brightness(1.25) saturate(0.8) hue-rotate(-12deg)')
DA = [dict(loai='vat', ten='tang-da', vi=[round(math.cos(i * 0.8) * 2.2, 2), 0.15, round(math.sin(i * 0.8) * 2.2, 2)], co=0.35) for i in range(8)]
MU = [dict(loai='hoi-nuoc', vi=[0, 0, 0], r=3, tu=-3), dict(loai='man-sang', vi=[0, 0, 0], r=3.0, tu=-5, mau=0xb0b8c0)]
VLn = lambda *p, **k: dict(dict(ma=VL27, hd=[dict(hd='toa-thien', vi=[0, 0], huong=180, p=dict(p[0]) if p else None)], cam=CHAU_CO), **k)
VLd = lambda *hd, **k: dict(dict(ma=VL27, hd=list(hd) or [dung([0, 1.2], 180)], cam=CHAU_CO), **k)
XAC = [[0.6, 4.4], [-0.5, 4.8]]
XAC_HU = lambda suong=False: [dict(loai='thu', ten='soi', vi=[x, 0, z], huong=40, lich=[[0, 'rinh', dict(toc=0)]], dai=0.8) for x, z in XAC] + ([dict(loai='hat-linh', tam=[0, 0.3, 4.6], r=0.8, cao=0.3, n=30, mau='trang')] if suong else [])
QN_V = [0, -2.6]
QNd = lambda *hd, **k: dict(dict(ma=QN, hd=list(hd) or [dung(QN_V, 0)], bieucam_co=dict(angry=0.5)), **k)
KY = lambda tu=0, **k: [dict({'loai': 'gan-xanh', 'nv': 'qn', 'tu': tu, 'mau': [0.75, 0.9, 1.0]}, **k), dict(loai='hao-quang', nv='qn', tu=tu, mau='lam', den=k.get('den', tu + 0.6))]
PK = lambda duong, **k: dict({'loai': 'phi-kiem-la', 'duong': duong, 'mau': [[0, 'luc']], 'co': 0.7}, **k)
VO = lambda vi, **k: dict({'loai': 'vat', 'ten': 'vo-kiem', 'vi': vi, 'rot': [0, 0, 0.3]}, **k)
VL_F = [0, 1.6]; QN_F = [0, -1.6]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **PT('dem', 1.0), hu=DA, nv=dict(vl=VLn(mau=[0.78, 0.84, 0.95], bieucam_co=dict(blink=1))), may=[cam(goc=10, xa=0.6, fov=26)], hk=dict(DEM, loc='sepia(0.35) brightness(1.1)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm tìm được một phế tích thành chết — đất hoàng âm — và bắt đầu tu Hoàng Tuyền Thăng Khiếu Quyết.')])
shot('s02', dai=2.6, **PT(), may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 42: Quái nhân da lam', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — VÌ SAO "HOÀNG TUYỀN"
shot('s03', dai=3.6, **PT('sang-suong', 0.2), hu=DA, nv=dict(vl=VLn(dict(handR=[-0.05, 0.75, 0.3], fingR='palm', head=[0.3, 0, 0]))), may=[cam(bo='nguc', goc=30, xa=1.0, fov=30)], thoai=[vl4(0.4, 'Hoàng Tuyền Thăng Khiếu Quyết… giờ ta mới hiểu vì sao gọi là cái tên này!', to=0.85)])
shot('s04', dai=6.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='hoi-nuoc', vi=[0, 0, -3], r=4, tu=0), dict(loai='suong-den', nv='x', tu=-5, an=99)], nv=dict(vl=dict(ma=VL27, mau=[0.55, 0.65, 0.75], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1)), x=dict(ma='tam-to', hd=[dung([0, -3], 0)])),
     may=[dict(t=0, vi=[0, 1.6, 3.6], nhin=[0, 1.0, -2], fov=50)], hk=VA(loc='brightness(0.8) saturate(0.4) hue-rotate(-20deg)'), am=dict(sfx=[['tim', 0.3, 0.3, 5]]),
     thoai=[dan(0.3, 'Gọi là hoàng tuyền — vì khi tu, thân thể phải đổi sang trạng thái gần chết: mang dáng vẻ sắp bước xuống hoàng tuyền để hút hàn khí cho hợp. Nhưng trong lúc ấy, sơ sẩy một chút — rất có thể xuống hoàng tuyền thật.')])
shot('s05', dai=6.0, **PT('sang-suong', 0.2), hu=DA, nv=dict(vl=VLn(bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-25, xa=0.75, fov=28)], chu=[dict(text='Quỷ công', kieu='goc', tu=2.6, den=5.0)],
     thoai=[dan(0.3, 'Ngay ở tu chân quốc cấp sáu, người dám tu công pháp này cũng chẳng bao nhiêu — Tư Đồ Nam là một trong số ít người tu thành. Ma đạo nước cấp sáu gọi nó là quỷ công — vì biến hoá kỳ dị quá nhiều: có biến hoá lợi ích cực lớn, có biến hoá khiến công tán người vong.')])
# ĐOẠN C — MỘT THÁNG
for j in range(3):
    shot(f's06{"abc"[j]}', dai=1.4, **PT('trang-dem', 0.8), hu=DA + MU, nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[4, 3 + j, 5], nhin=[0, 0.8, 0], fov=50)], hk=DEM, thoai=[dan(0.1, 'Vương Lâm định cư ở đây; đêm nào cũng thổ nạp hàn khí. Thoắt cái — một tháng.')] if j == 0 else [])
CHAU_TAY = [['hat-chau-la', 'rightHand', dict(pos=[0, 0.03, 0.03])]]
shot('s07', dai=5.0, **PT(), hu=DA + [dict(loai='suong', vi=[0.12, 0.98, -0.32], tu=0.6)], nv=dict(vl=VLn(dict(handR=[-0.05, 0.98, 0.32], fingR='palm', head=[0.35, 0, 0]), cam=CHAU_TAY)), may=[dict(t=0, vi=[0.3, 1.2, -0.9], nhin=[0.12, 0.98, -0.32], fov=30)], hk=DEM, chu=[dict(text='Âm hàn lộ thuỷ', kieu='goc', tu=2.4, den=4.8)],
     thoai=[dan(0.3, 'Phát hiện quan trọng khác: hạt châu thần bí ở đây vẫn ngưng được sương — nhưng sương chứa âm hàn chi khí, không phải linh khí.')])
shot('s08', dai=4.0, **PT(), hu=DA + [dict(loai='suong', vi=[0.12, 0.98, -0.32], tu=0)], nv=dict(vl=VLn(dict(handR=[-0.05, 0.98, 0.32], fingR='palm', handL=[0.1, 0.9, 0.35], fingL='cam'), cam=CHAU_TAY + [['binh-su', 'leftHand', dict(pos=[0, 0.02, 0.03])]])), may=[dict(t=0, vi=[2.4, 2.6, 2.4], nhin=[0, 0.8, 0], fov=46)], hk=DEM,
     thoai=[dan(0.3, 'Nhất là giờ Tý, hàn khí đặc tới cực điểm — sương âm hàn rất dễ ngưng. Vương Lâm bắt đầu tích sương âm hàn.')])
shot('s09', dai=6.0, **PT(), hu=DA, nv=dict(vl=VLn(dict(handR=[-0.05, 1.0, 0.15], fingR='cam', head=[-0.2, 0, 0]), cam=CHAU_CO + [['binh-su', 'rightHand', dict(pos=[0, 0.02, 0.03])]], bieucam=[[1.2, dict(angry=0.3)]])), may=[cam(goc=-30, xa=0.9, fov=30)], hk=DEM,
     thoai=[dan(0.3, 'Sương âm hàn chứa nhiều hàn khí — nhưng so với sương linh khí thì không cùng một hạng. Nếu coi hàn khí và linh khí ngang phẩm — thì sương âm hàn chỉ bằng tuyết thuỷ, kém xa sương linh khí.')])
shot('s10a', dai=3.0, boicanh='mong-canh', gio='sang', bc={}, hu=[dict(loai='quang-do', vi=[0, 4.6, -6], r=2, tu=0)], nv=dict(vl=dict(ma=VL27, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.05, 1.0, 0.15], fingR='cam'))], cam=CHAU_CO + [['binh-su', 'rightHand', dict(pos=[0, 0.02, 0.03])]])), may=[dict(t=0, vi=[1.6, 1.2, 3.0], nhin=[0, 1.0, 0], fov=46)],
     thoai=[dan(0.2, 'Vương Lâm biết — Hoàng Tuyền Thăng Khiếu Quyết, nói trắng ra, là xem hút được bao nhiêu hàn khí: hút càng nhiều, uy lực càng lớn.')])
shot('s10b', dai=3.0, **PT(), hu=DA + MU, nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[3, 2.2, 4], nhin=[0, 0.8, 0], fov=50)], hk=DEM, thoai=[dan(0.2, 'Vậy nên ban ngày cậu vào không gian mộng cảnh tu bằng sương âm hàn; ban đêm thì thổ nạp trong phòng.')])
shot('s11', dai=5.0, **PT(), hu=DA + [dict(loai='hut-tui', nv='vl', tay='nguc', tu_vi=[0, 1.0, 0.2], r=2.5, tu=0), dict(loai='hat-linh', tam=[0, 1.7, 0], r=0.25, cao=0.15, n=30, mau='trang')], nv=dict(vl=VLn(mau=[0.75, 0.82, 0.95], khong_chop=True, bieucam_co=dict(blink=1))), cham=[[0, 5, 0.6]], may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)], hk=DEM, am=dict(sfx=[['tim', 0.2, 0.3, 4.8]]),
     thoai=[dan(1.2, 'Thậm chí có mấy lần — tim gần như đã ngừng đập. Nhưng cuối cùng, cậu đều gắng qua.')])
# ĐOẠN D — DẤU KÉO
SANG = PT('sang-suong', 0.2)
shot('s12', dai=4.0, **SANG, hu=DA + MU, nv=dict(vl=VLn(bieucam=[[0.4, dict(blink=0)]])), may=[cam(goc=-25, xa=0.8, fov=28)], thoai=[vl4(1.0, 'Hàn khí trong người càng lúc càng nhiều — có thể xung khiếu lần đầu rồi.')])
shot('s13', dai=3.0, **SANG, hu=DA + MU, nv=dict(vl=VLn(nhin=[[0, [2, 0.6, 2]]], bieucam_co=dict(surprised=0.3))), may=[cam(goc=30, xa=0.7, fov=28)])
shot('s14', dai=3.6, **SANG, hu=DA + [dict(MU[0], den=0.8), dict(MU[1], khu=0.6)], nv=dict(vl=VLd(dung([0, 0.5], 0), tt([0, 0.5], 0, t0=0.3, handR=[-0.3, 1.2, 0.4], fingR='palm'), di([0, 0.5], [0, 3.6], 1.0, 3.2))), may=[dict(t=0, vi=[3, 2, 6], nhin=[0, 1, 1.6], fov=50)])
VET = [dict(loai='vet-nut', vi=[0.4 - i * 0.6, 0.02, 4.4], huong=180, dai=9, tu=-5, toc=1) for i in range(3)]
shot('s15', dai=5.0, **SANG, hu=VET, nv=dict(vl=VLd(dung([0, 3.6], 180))), may=[dict(t=0, vi=[1.5, 1.6, 6.5], nhin=[0, 0, 0], fov=50, den=dict(nhin=[-2, 0, -6]))],
     thoai=[dan(0.4, 'Hôm qua ở đây có mấy con thú chưa đợi được cột sáng đã chết vì mất máu. Giờ — xác biến mất, rõ ràng đã bị kéo vào sâu trong phế tích.')])
shot('s16', dai=4.0, **SANG, hu=VET, nv=dict(vl=VLd(dung([0, 3.6], 180), khong_chop=True, bieucam_co=dict(surprised=0.5, angry=0.3))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Chẳng lẽ trong phế tích này còn có người? Đêm qua nó kéo xác thú đi — mà ta không hề hay biết?')])
shot('s17', dai=3.6, **SANG, hu=DA, nv=dict(vl=VLd(di([0, 3.6], [2.6, 0.6], 0, 1.6), di([2.6, 0.6], [-2.4, -0.6], 1.8, 3.6))), may=[dict(t=0, vi=[4, 3, 5], nhin=[0, 0.8, 0], fov=54)])
shot('s18', dai=4.0, **SANG, hu=DA + XAC_HU(), nv=dict(vl=VLd(dict(hd='dung-kiem', duong=[[0, 0, 0.3, 3.6], [1.4, 0, 2.4, 14], [2.4, 0, 2.4, 14], [3.6, 0, 0.3, 5.2], [4, 0, 0, 5.2]], lech=0))), may=[dict(t=0, vi=[3, 1.8, 8], nhin=[0, 1.0, 5], fov=54)])
S[-1]['hu'] = DA + [dict(h, duong=[[0, h['vi'][0], 4, h['vi'][2] + 9], [3.6, h['vi'][0], 0, h['vi'][2]]]) for h in XAC_HU()]
shot('s19', dai=4.0, **SANG, hu=DA + XAC_HU() + [dict(loai='hoi-nuoc', vi=[0, 0, 0], r=3.4, tu=0.6), dict(loai='man-sang', vi=[0, 0, 0], r=3.2, tu=0.6, mau=0x9aa4b0), dict(loai='loe-diem', vi=[1.4, 1.6, 1.0], tu=1.8, mau='lam2', co=0.5)],
     nv=dict(vl=VLd(dung([0, 0.6], 0), tt([0, 0.6], 0, t0=0.3, handR=[-0.1, 1.2, 0.5], fingR='chi'))), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[5, 2.4, 6], nhin=[0, 1, 1], fov=52)], am=dict(sfx=[['no', 1.8, 0.2]]))
HU_DEM = DA + MU + XAC_HU()
shot('s20', dai=4.0, **PT('chang-vang', 0.5), hu=HU_DEM, nv=dict(vl=VLn(dict(handR=[-0.05, 1.0, 0.15], fingR='cam'), cam=CHAU_CO + [['binh-su', 'rightHand', dict(pos=[0, 0.02, 0.03])]], bieucam_co=dict(angry=0.3))), may=[cam(goc=-30, xa=0.8, fov=28)], hk=DEM)
# ĐOẠN E — ĐÊM RÌNH
shot('s21', dai=4.6, **PT(), hu=HU_DEM + [dict(loai='than-thuc', vi=[0, 1.2, 0], r=8, tu=0.4)], nv=dict(vl=VLn(nhin=[[0, [0, 0.3, 4.6]]])), may=[dict(t=0, vi=[2.2, 1.4, -2.2], nhin=[0, 0.6, 3], fov=50)], hk=DEM,
     thoai=[dan(0.4, 'Cậu muốn xem — trong phế tích rốt cuộc có sinh vật gì, ban đêm lại mò tới đây.')])
shot('s22', dai=4.0, **PT(), hu=DA + XAC_HU(True), nv={}, may=[dict(t=0, vi=[1.6, 1.0, 6.6], nhin=[0, 0.2, 4.6], fov=40)], hk=DEM)
shot('s23', dai=5.0, boicanh='man-hoang', gio='trang-dem', bc={}, nv={}, may=[dict(t=0, vi=[0, 1.6, 8], nhin=[0, 2, -4], fov=52)], hk=DEM, am=dict(nhac='im'),
     thoai=[dan(0.3, 'Đâu phải lần đầu cậu tản thần thức ban đêm — mọi đêm, khuya mấy cũng có thú, có côn trùng kêu. Im lặng thế này — lần đầu tiên!')])
shot('s24', dai=3.6, **PT(), hu=DA + MU + [dict(loai='hat-linh', tam=[0, 1, -8], r=4, cao=2, n=80, mau='lam2')], nv=dict(vl=VLn(nhin=[[0, [0, 0.8, -8]]], bieucam=[[1.6, dict(happy=0.2, angry=0.5)]])), may=[cam(goc=-25, xa=0.8, fov=28)], hk=DEM)
shot('s25', dai=3.0, **PT(), hu=DA + [dict(h, duong=[[0, h['vi'][0], 0, h['vi'][2]], [0.6, h['vi'][0], 0, h['vi'][2]], [0.61, 0, -30, 0]]) for h in XAC_HU()] + [dict(loai='vet-sang', a=[-3, 1, 8], b=[3, 1, 3], tu=0.5, mau='lam2')],
     nv=dict(qn=QNd(dict(hd='dung-kiem', duong=[[0.3, -4, 0, 8], [0.6, 0, 0, 4.6], [1.0, 4, 0, 9]], lech=0), dict(hd='dung', vi=[200, 200], huong=0, t0=1.0))), cham=[[0.2, 2.0, 0.45]], may=[dict(t=0, vi=[1.6, 1.0, 6.6], nhin=[0, 0.4, 4.6], fov=46)], hk=dict(DEM, va=[[0.6, 0.15]]))
shot('s26', dai=5.0, **PT(), hu=KY(0.2), nv=dict(qn=QNd(tt([0, 4.6], 180, spine=[0.35, 0, 0], handR=[-0.3, 0.8, 0.4], handL=[0.3, 0.8, 0.4], fingR='om', fingL='om'), khong_chop=True)), may=[cam('qn', bo='nguc', goc=-20, xa=1.6, fov=34)], hk=dict(loc='brightness(1.3) saturate(0.5) contrast(1.2)'), chu=[dict(text='Quái nhân da lam', kieu='goc', tu=1.6, den=4.6)],
     thoai=[dan(0.4, 'Khoảnh khắc nó xuất hiện — Vương Lâm đã kịp thấy dáng nó. Tạo hình kinh tâm động phách ấy khiến cậu kinh nghi bất định.')])
QN_NGOAI = [0, 4.0]
shot('s27', dai=4.0, **PT(), hu=DA + MU, nv=dict(qn=QNd(dung(QN_NGOAI, 180), di(QN_NGOAI, [0, 4.8], 0.8, 1.4), dict(hd='dung-kiem', t0=1.6, duong=[[1.6, 0, 0, 4.8], [2.2, 3.8, 0, 2], [2.8, 3.8, 0, -3], [3.4, -3.8, 0, -2], [4, 0, 0, 4.6]], lech=0), bieucam_co=dict(surprised=0.4))),
     may=[dict(t=0, vi=[5, 4, 9], nhin=[0, 0.8, 2], fov=58)], hk=DEM)
shot('s28', dai=3.0, **PT(), hu=DA + MU, nv=dict(qn=QNd(dung([0, 4.6], 180), dict(hd='dung-kiem', t0=1.6, duong=[[1.6, 0, 0, 4.6], [2.4, 0, 0, 1.8]], lech=0), bieucam=[[0.4, dict(happy=0.4, surprised=0.5)]])), may=[cam('qn', goc=-20, xa=0.9, fov=30)], hk=DEM,
     thoai=[dan(0.4, 'Vương Lâm chưa vội ra tay — cậu muốn xem quái nhân này có những thủ đoạn gì.')])
# ĐOẠN F — GIAO CHIẾN
VL_DUNG = lambda *hd, **k: VLd(*(hd or [dung(VL_F, 180)]), **k)
shot('s29', dai=3.6, **PT(), hu=DA + MU + [dict(loai='loe-diem', vi=[0, 1.2, 1.2], tu=0.6, mau='trang', co=0.3), dict(loai='hoi-nuoc', vi=[0, 0, 0], r=3.2, tu=0.8)], nv=dict(vl=VL_DUNG(dung(VL_F, 180), tt(VL_F, 180, t0=0.3, handR=[-0.1, 1.3, 0.5], fingR='chi'))), cham=[[0.4, 2.4, 0.5]], may=[cam(goc=-40, xa=1.3, fov=32)], hk=DEM)
VO_DA = [dict(loai='va-cham', vi=[math.cos(i * 0.8) * 2.2, 0.3, math.sin(i * 0.8) * 2.2], tu=0.4 + i * 0.35, co=0.4) for i in range(8)]
shot('s30', dai=4.0, **PT(), hu=MU + VO_DA, nv=dict(qn=QNd(dung([0, 0.4], 180))), may=[dict(t=0, vi=[4, 3, 5], nhin=[0, 0.6, 0], fov=54)], hk=dict(DEM, va=[[0.4 + i * 0.35, 0.08] for i in range(4)]), am=dict(sfx=[['go', 0.4 + i * 0.35, 0.4] for i in range(6)]))
shot('s31', dai=3.0, **PT(), hu=[dict(MU[0], den=1.6), PK([[0.6, 0, 1.55, 1.3], [1.2, 0, 1.3, 0.3]], tu=0.6)], nv=dict(vl=VL_DUNG(tt(VL_F, 180, handR=[-0.05, 1.5, 0.2], fingR='chi', head=[-0.1, 0, 0]), bieucam=[[0.4, dict(aa=0.6)]])), may=[cam(goc=-40, xa=1.2, fov=32)], hk=DEM)
DAY = [dict(loai='va-cham', vi=[0, 1, 0.4], tu=0.6, co=2, mau='lam')] + [dict(loai='bui-no', vi=[math.cos(i * 0.8) * 2.6, 0.4, math.sin(i * 0.8) * 2.6], tu=0.8, co=0.6) for i in range(8)]
shot('s32', dai=4.6, **PT(), hu=DAY + KY(0.6), nv=dict(qn=QNd(tt([0, 0.4], 180, spine=[-0.2, 0, 0], handR=[-0.5, 1.2, 0.2], handL=[0.5, 1.2, 0.2], fingR='palm', fingL='palm'), bieucam_co=dict(angry=1, aa=0.9))), cham=[[0.4, 3.2, 0.5]], may=[dict(t=0, vi=[5, 2.4, 7], nhin=[0, 1, 0], fov=60)], hk=dict(DEM, rung=[[0.6, 0.6]], va=[[0.6, 0.25]]), am=dict(sfx=[['gam', 0.4, 0.7], ['no', 0.6, 0.7]]))
VL_F2 = [0, 3.0]
shot('s33', dai=3.6, **PT(), nv=dict(qn=QNd(dung([0, 0.4], 0), di([0, 0.4], QN_F, 1.0, 3.6), bieucam_co=dict(angry=0.9, happy=0.5)), vl=VLd(dung(VL_F2, 180))), may=[cam('qn', goc=-25, xa=1.2, fov=32)], hk=DEM)
QN_S = [0, 1.2]
SAU_QN = [QN_S[0], 1.3, QN_S[1] - 0.7]
shot('s34', dai=3.6, **PT(), hu=[PK([[0, 0, 1.3, 2.8], [0.5, 0, 1.3, 2.8], [0.5, *SAU_QN], [1.1, QN_S[0], 1.3, QN_S[1] + 0.6], [3.6, QN_S[0], 1.3, QN_S[1] + 0.8]]), dict(loai='hat-linh', tam=[QN_S[0], 1.3, QN_S[1] + 0.5], r=0.2, cao=0.2, n=20, mau='lam2')] + KY(1.0),
     nv=dict(vl=VLd(tt(VL_F2, 180, handR=[-0.1, 1.3, 0.5], fingR='chi')), qn=QNd(di([0, 0.4], QN_S, 0, 0.9), tt(QN_S, 0, t0=1.0, spine=[0.3, 0, 0]), bieucam=[[1.0, dict(aa=1, sad=0.6)]])), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[2.6, 1.6, 2.2], nhin=[0, 1.3, 1.4], fov=44)], hk=dict(DEM, va=[[1.0, 0.2]]))
shot('s35', dai=3.0, **PT(), hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.3 + i * 0.2, QN_S[0] + (i - 1) * 0.1, 1.3, QN_S[1] + 0.6], [0.9 + i * 0.2, QN_S[0] + (i - 1) * 0.3, 0.03, QN_S[1] + 0.9]], co=0.5) for i in range(3)] + [dict(loai='hat-linh', tam=[QN_S[0], 0.05, QN_S[1] + 0.9], r=0.3, cao=0.05, n=20, mau='lam2')],
     nv={}, cham=[[0.4, 2.4, 0.5]], may=[dict(t=0, vi=[QN_S[0] + 0.8, 0.5, QN_S[1] + 1.8], nhin=[QN_S[0], 0.2, QN_S[1] + 0.9], fov=38)], hk=DEM, am=dict(sfx=[['keng', 1.0, 0.3], ['keng', 1.2, 0.3]]))
QN_L = [0, 0.4]
shot('s36', dai=3.0, **PT(), hu=[PK([[0, 0, 1.3, 2.0]])], nv=dict(qn=QNd(di(QN_S, QN_L, 0.2, 1.0), dung(QN_L, 0, t0=1.0), bieucam_co=dict(surprised=0.9, sad=0.6))), may=[cam('qn', goc=20, xa=0.8, fov=28)], hk=DEM)
VO_V = [0.3, 1.5, 2.6]
shot('s37', dai=3.0, **PT(), hu=[PK([[0, 0, 1.3, 2.0]]), dict(loai='vat-bay', ten='vo-kiem', duong=[[1.2, 0.1, 1.1, 3.0], [2.0, *VO_V]], co=1.2)], nv=dict(vl=VLd(dung(VL_F2, 180), tt(VL_F2, 180, t0=1.0, handR=[-0.1, 0.95, 0.15], fingR='palm'), khong_chop=True, bieucam_co=dict(angry=0.6))), may=[cam(goc=-25, xa=0.75, fov=28)], hk=DEM)
shot('s38', dai=4.6, **PT(), hu=[VO(VO_V), PK([[0, 0, 1.3, 2.0], [0.8, *VO_V], [2.6, *VO_V], [3.2, 0, 1.4, 1.6], [4.6, 0, 1.4, 1.2]], mau=[[0, 'luc'], [1.4, 'lam'], [2.0, 'den']], run=[[0.8, 2.6]]), dict(loai='loe-diem', vi=VO_V, tu=1.6, mau='tim', co=0.4)], nv={}, cham=[[0.6, 3.6, 0.5]],
     may=[dict(t=0, vi=[VO_V[0] + 1.2, VO_V[1] + 0.2, VO_V[2] + 0.9], nhin=VO_V, fov=40)], hk=DEM, am=dict(sfx=[['huyen-ao', 0.8, 0.5, 1.8]]))
NGUC_QN = [QN_L[0], 1.35, QN_L[1] + 0.2]
QN_VANG = [0, -3.4]
shot('s39', dai=3.6, **PT(), hu=[PK([[0, 0, 1.4, 1.6], [0.5, *NGUC_QN], [3.6, QN_VANG[0], 0.4, QN_VANG[1] + 0.3]], mau=[[0, 'den']]), dict(loai='va-cham', vi=NGUC_QN, tu=0.5, co=0.6, mau='tim'), dict(loai='va-cham', vi=NGUC_QN, tu=0.7, co=0.5, mau='tim'), dict(loai='va-cham', vi=NGUC_QN, tu=0.9, co=0.5, mau='tim')] + KY(0.5),
     nv=dict(qn=QNd(dung(QN_L, 0), dict(hd='bi-day', t0=0.5, vi=QN_L, huong=0, den=QN_VANG, bay=1.2, cao=1.4))), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[3.6, 2, 3], nhin=[0, 1.0, -1.2], fov=54)], hk=dict(DEM, va=[[0.5, 0.15], [0.7, 0.15], [0.9, 0.15]]), am=dict(sfx=[['no', 0.5, 0.5], ['no', 0.7, 0.5], ['no', 0.9, 0.5]]))
QN_QUY = lambda **k: QNd(dict(hd='quy', vi=QN_VANG, huong=0), **k)
KIEM_DINH = [PK([[0, QN_VANG[0], 0.9, QN_VANG[1] + 0.35]], mau=[[0, 'den']], run=[[0, 9]])]
shot('s40', dai=4.0, **PT(), hu=KIEM_DINH + [dict(loai='hat-linh', tam=[QN_VANG[0], 0.9, QN_VANG[1] + 0.35], r=0.15, cao=0.15, n=20, mau='lam2')], nv=dict(qn=QN_QUY(bieucam_co=dict(sad=0.8, angry=0.6))), may=[dict(t=0, vi=[QN_VANG[0] + 0.9, 1.2, QN_VANG[1] + 1.3], nhin=[QN_VANG[0], 0.9, QN_VANG[1] + 0.3], fov=36)], hk=DEM)
shot('s41', dai=3.6, **PT(), hu=KY(0.2, den=2.6), nv=dict(vl=VLd(dung(VL_F2, 180), tt(VL_F2, 180, handR=[-0.1, 1.3, 0.5], fingR='chi'), khong_chop=True, bieucam_co=dict(surprised=0.4, angry=0.7)), qn=QN_QUY()), may=[cam(goc=-25, xa=0.75, fov=28)], hk=DEM,
     thoai=[dan(0.3, 'Ngay khoảnh khắc kiếm đâm trúng — Vương Lâm nhạy bén thấy: mọi ký hiệu trên người nó cùng loé lên — rõ ràng là dùng một loại bí thuật để chống đòn.')])
BUA = [['bua-vang', 'rightHand', dict(pos=[0, 0.03, 0.04])]]
shot('s42', dai=3.0, **PT(), nv=dict(vl=VLd(tt(VL_F2, 180, handR=[-0.1, 1.2, 0.4], fingR='cam'), di(VL_F2, [0, 0.6], 1.2, 3.0), cam=CHAU_CO + BUA)), may=[cam(goc=-40, xa=1.2, fov=32)], hk=DEM)
shot('s43', dai=4.6, **PT(), hu=KIEM_DINH + KY(0.4, den=4.6) + [dict(loai='hat-linh', tam=[QN_VANG[0], 1.2, QN_VANG[1] + 0.35], r=0.3, cao=0.3, n=30, mau='lam2')], nv=dict(qn=QNd(dict(hd='bi-day', vi=[0, -2.2], huong=0, den=QN_VANG, bay=0.6, cao=0.4), dict(hd='quy', vi=QN_VANG, huong=0, t0=0.7), bieucam=[[0.7, dict(angry=1, aa=0.6)]])), cham=[[0.6, 3.6, 0.5]],
     may=[cam('qn', bo='nguc', goc=-25, xa=1.4, fov=34)], hk=DEM)
VL_G = [0, 0.6]
O_QUANG = dict(loai='phun-khi', tu_vi=[VL_G[0], 1.3, VL_G[1] - 0.3], den_vi=[QN_VANG[0], 1.0, QN_VANG[1] + 0.35], tu=1.0, den=1.8, mau=[0.15, 0.1, 0.1], mau2=[1, 0.5, 0.2], day=0.08, xoan=1)
shot('s44', dai=3.6, **PT(), hu=[O_QUANG, dict(loai='loe-diem', vi=[VL_G[0], 1.3, VL_G[1] - 0.3], tu=0.8, mau='do', co=0.3), dict(loai='phun-khi', nv='vl', den_vi=[VL_G[0], 1.3, VL_G[1] - 0.3], tu=0.3, den=0.8, mau=[0.6, 0.9, 1.0], day=0.04)],
     nv=dict(vl=VLd(tt(VL_G, 180, handR=[-0.1, 1.3, 0.5], fingR='cam'), cam=CHAU_CO + [['bua-vang', 'rightHand', dict(pos=[0, 0.03, 0.04], den=0.8)]], bieucam=[[0.3, dict(aa=0.6)]])), cham=[[0.4, 2.6, 0.5]], may=[cam(goc=-40, xa=1.6, fov=34)], hk=dict(DEM, va=[[1.8, 0.2]]))
shot('s45', dai=3.0, **PT(), hu=KIEM_DINH + [dict(loai='va-cham', vi=[QN_VANG[0], 1.0, QN_VANG[1] + 0.35], tu=0.3, co=0.8, mau='do'), dict(loai='hat-linh', tam=[QN_VANG[0], 1.0, QN_VANG[1] - 0.4], r=0.4, cao=0.4, n=40, mau='lam2')], nv=dict(qn=QN_QUY(bieucam_co=dict(aa=1, sad=1))), may=[dict(t=0, vi=[QN_VANG[0] + 2, 1.4, QN_VANG[1] + 2.4], nhin=[QN_VANG[0], 1.0, QN_VANG[1]], fov=44)], hk=dict(DEM, va=[[0.3, 0.2]]), am=dict(sfx=[['gam', 0.3, 0.7]]))
shot('s46', dai=3.0, **PT(), hu=[PK([[0, QN_VANG[0], 0.9, QN_VANG[1] + 0.35], [0.6, QN_VANG[0], 0.9, QN_VANG[1] + 0.35], [1.6, VL_G[0] + 0.3, 1.4, VL_G[1] - 0.2], [3, VL_G[0] + 0.35, 1.4, VL_G[1] - 0.15]], mau=[[0, 'den']], run=[[0, 0.6]])], nv=dict(vl=VLd(dung(VL_G, 180), khong_chop=True, bieucam_co=dict(angry=0.5, sad=0.3))), may=[cam(goc=-25, xa=0.75, fov=28)], hk=DEM,
     thoai=[nghi(0.2, 'Vẫn chưa chết!')])
KHI_XANH = dict(loai='hao-quang', nv='qn', tu=1.0, mau='lam')
shot('s47', dai=4.0, **PT(), hu=[KHI_XANH, dict(loai='hat-linh', tam=[QN_VANG[0], 1.0, QN_VANG[1]], r=0.8, cao=1.6, n=60, mau='xanh'), dict(loai='vat-bay', ten='bua-vang', duong=[[0.8, QN_VANG[0] + 0.15, 1.3, QN_VANG[1] + 0.2], [2.0, QN_VANG[0] + 0.6, 0.02, QN_VANG[1] + 0.8]], co=1.2)],
     nv=dict(qn=QNd(dict(hd='quy', vi=QN_VANG, huong=0), tt(QN_VANG, 0, t0=0.6, handR=[-0.05, 1.3, 0.2], fingR='cam'), bieucam_co=dict(angry=0.9, sad=0.5))), cham=[[0.4, 3.0, 0.5]], may=[cam('qn', goc=-20, xa=0.9, fov=30)], hk=DEM)
VO_V2 = [VL_G[0] + 0.4, 1.5, VL_G[1] - 0.4]
KD = [VL_G[0] - 0.7, 2.2, VL_G[1] + 0.3]
shot('s48', dai=4.6, **PT(), hu=[VO(VO_V2), PK([[0, VL_G[0] + 0.35, 1.4, VL_G[1] - 0.15], [0.8, *VO_V2], [3.0, *VO_V2], [4.2, *KD]], mau=[[0, 'den'], [2.2, 'do']], run=[[0.8, 3.0]]), dict(loai='loe-diem', vi=VO_V2, tu=2.2, mau='do', co=0.5)],
     nv=dict(vl=VLd(tt(VL_G, 180, handR=[-0.1, 1.3, 0.5], fingR='chi'), bieucam_co=dict(angry=0.7))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[VO_V2[0] + 1.2, 1.8, VO_V2[2] + 1.4], nhin=VO_V2, fov=42)], hk=DEM,
     thoai=[dan(1.0, 'Ba phần năm — đã là cực hạn của Vương Lâm lúc này. Theo cậu phân tích: với thực lực Trúc Cơ sơ kỳ, dùng kiếm chìm ba phần năm vỏ — dù gặp Trúc Cơ trung kỳ cũng có sức đánh một trận.')])
KIEM_DO = lambda: [PK([[0, *KD]], mau=[[0, 'do']])]
QN_D = [0, -1.4]
shot('s49', dai=4.0, **PT(), hu=[dict(loai='hat-linh', tam=[QN_D[0], 1.0, QN_D[1]], r=0.6, cao=1.4, n=40, mau='xanh', )] + KIEM_DO(), nv=dict(qn=QNd(di(QN_VANG, QN_D, 0.6, 2.4), dung(QN_D, 0, t0=2.4), bieucam_co=dict(angry=0.6))), may=[cam('qn', bo='nguc', goc=-20, xa=1.4, fov=34)], hk=DEM)
shot('s50', dai=4.0, **PT(), hu=KIEM_DO(), nv=dict(qn=QNd(dung(QN_D, 0), nhin=[[0, 'nv:vl'], [2.0, KD]], bieucam=[[0, dict(angry=0.8)], [2.0, dict(surprised=0.6, sad=0.5)]]), vl=VLd(dung(VL_G, 180))), may=[cam('qn', goc=25, xa=0.8, fov=28)], hk=DEM)
HAI = lambda vl_k=None, qn_k=None: dict(vl=VLd(dung(VL_G, 180), **(vl_k or {})), qn=QNd(dung(QN_D, 0), **(qn_k or {})))
shot('s51', dai=5.0, **PT(), hu=KIEM_DO(), nv=HAI(vl_k=dict(khong_chop=True, bieucam_co=dict(angry=0.7))), may=[cam(goc=-25, xa=0.75, fov=28)], hk=DEM,
     thoai=[vl4(0.3, 'Ngươi là ai!', to=1.1), nghi(None, 'Trên người nó có chín lá bùa vàng — xé một lá là từ hấp hối lành lặn trở lại. Trận này — không thể phân thắng bại trong chốc lát.')])
# ĐOẠN G — GIAO TIẾP (rạng sáng xám hồng)
TUONG = [2.6, -0.2]; TUONG2 = [-2.6, -1.6]
RS = PT('sang-suong', 0.5, tuong=[[*TUONG, 0]])
RS59 = PT('sang-suong', 0.5, tuong=[[*TUONG, 0], [*TUONG2, 0, 3.2]])
RS0 = PT('sang-suong', 0.5, tuong=[[*TUONG, 0], [*TUONG2, 0]])
for _r in (RS, RS59, RS0): _r['dienanh'] = dict(preset='may-xam')  # rạng sáng xám: lam thép lạnh, da ấm
shot('s52', dai=5.0, **RS0, hu=KIEM_DO(), nv=HAI(vl_k=dict(bieucam_co=dict(angry=0.5))), may=[cam(goc=-30, xa=1.0, fov=30)],
     thoai=[vl4(0.3, 'Vương mỗ mượn chỗ này tu luyện — không tới bất đắc dĩ, không muốn ra tay hại ai. Ngươi mà lui đi, sau này không quấy ta tu luyện — chuyện hôm nay coi như bỏ qua.')])
shot('s53', dai=3.6, **RS0, hu=KIEM_DO(), nv=HAI(qn_k=dict(bieucam_co=dict(surprised=0.5, sad=0.3))), may=[cam('qn', goc=-25, xa=1.0, fov=30)], thoai=[qn(0.4, 'Ka… lô… tê… nha… u…', to=1.2)])
shot('s54', dai=3.6, **RS0, hu=KIEM_DO(), nv=dict(vl=VLd(di(VL_G, [TUONG[0] - 0.6, TUONG[1]], 0.4, 2.4), dung([TUONG[0] - 0.6, TUONG[1]], 90, t0=2.4)), qn=QNd(dung(QN_D, 0), dung(QN_D, 60, t0=1.0, tu_huong=0, xoay=0.4), bieucam_co=dict(angry=0.5))), may=[dict(t=0, vi=[-2, 2.2, 4], nhin=[1.2, 1, -0.6], fov=54)])
VE = lambda t0, n=8: [dict(loai='loe-diem', vi=[TUONG[0] - 0.05, 1.3 + math.sin(i) * 0.3, TUONG[1] - 0.4 + i * 0.1], tu=t0 + i * 0.25, mau='lam2', co=0.08) for i in range(n)]
shot('s55', dai=4.0, **RS0, hu=VE(0.6), nv=dict(vl=VLd(tt([TUONG[0] - 0.6, TUONG[1]], 90, handR=[-0.1, 1.4, 0.5], fingR='chi')), qn=QNd(dung(QN_D, 60), nhin=[[0, 'nv:vl:tayP']], bieucam=[[2.0, dict(surprised=0.5)]])), may=[dict(t=0, vi=[0.6, 1.6, 1.8], nhin=[TUONG[0], 1.3, TUONG[1]], fov=46)])
shot('s56', dai=6.0, **RS0, hu=VE(-3, 12) + [dict(loai='loe-diem', vi=[TUONG[0] - 0.08, 1.3 + j * 0.05, TUONG[1] + (j - 5) * 0.08], tu=1.0 + j * 0.08, mau='lam2', co=0.07) for j in range(10)], nv=dict(vl=VLd(tt([TUONG[0] - 0.6, TUONG[1]], 90, handR=[-0.1, 1.35, 0.55], fingR='chi'), tt([TUONG[0] - 0.6, TUONG[1]], 90, t0=2.8, handR=[-0.3, 1.2, 0.3], fingR='chi'), tt([TUONG[0] - 0.6, TUONG[1]], 90, t0=3.8, handL=[0.1, 1.2, 0.2], fingL='chi'))),
     may=[dict(t=0, vi=[TUONG[0] - 1.1, 1.6, TUONG[1] + 1.5], nhin=[TUONG[0], 1.3, TUONG[1] - 0.2], fov=42)])
shot('s57', dai=5.0, **RS0, hu=VE(-3, 12) + [dict(loai='loe-diem', vi=[TUONG[0] - 0.08, 1.3, TUONG[1] + 0.5 - i * 0.12], tu=0.3 + i * 0.1, mau='do', co=0.08) for i in range(9)], nv=dict(vl=VLd(tt([TUONG[0] - 0.6, TUONG[1]], 90, handR=[-0.1, 1.35, 0.55], fingR='chi'), khong_chop=True, bieucam_co=dict(angry=0.8))), may=[cam(goc=40, xa=1.0, fov=30)],
     thoai=[vl4(1.6, 'Ngươi mà còn tới chỗ ta — Vương mỗ liều tốn linh lực, cũng diệt ngươi.')])
shot('s58', dai=5.0, **RS0, hu=KIEM_DO(), nv=dict(qn=QNd(dung(QN_D, 60), tt(QN_D, 60, t0=1.0, handR=[-0.05, 1.3, 0.2], fingR='palm'), nhin=[[2.0, KD]], bieucam=[[0, dict(surprised=0.5)], [1.0, dict(sad=0.5)]])), may=[cam('qn', goc=-20, xa=0.9, fov=30)],
     thoai=[qn(2.6, 'U… ka… mô… tê… nê… ra… ka…', to=1.2)])
shot('s59', dai=5.0, **RS59, hu=[dict(loai='va-cham', vi=[TUONG2[0], 1.2, TUONG2[1]], tu=3.2, co=1.2), dict(loai='bui-no', vi=[TUONG2[0], 0.5, TUONG2[1]], tu=3.2, co=1.4)] + KY(3.2),
     nv=dict(qn=QNd(tt(QN_D, 60, handR=[-0.3, 1.3, 0.3], handL=[0.3, 1.3, 0.3], fingR='palm', fingL='palm'), tt(QN_D, 60, t0=1.6, handR=[-0.05, 1.7, 0.15], fingR='palm'), dict(hd='dung-kiem', t0=2.4, duong=[[2.4, QN_D[0], 0, QN_D[1]], [3.0, TUONG2[0] + 0.7, 0, TUONG2[1]]], lech=-90), tt([TUONG2[0] + 0.7, TUONG2[1]], -90, t0=3.0, handR=[-0.1, 1.3, 0.7], fingR='fist'))),
     cham=[[3.0, 4.2, 0.5]], may=[dict(t=0, vi=[1, 1.8, 3], nhin=[-1.4, 1.1, -1.2], fov=54)], hk=dict(va=[[3.2, 0.2]]), am=dict(sfx=[['no', 3.2, 0.6]]))
DA_XEP = [dict(loai='vat', ten='tang-da', vi=[TUONG2[0] + 0.7 + math.cos(i * 1.26) * 0.8, 0.12, TUONG2[1] + math.sin(i * 1.26) * 0.8], co=0.25) for i in range(5)]
shot('s60', dai=4.6, **RS, hu=DA_XEP, nv=dict(qn=QNd(dict(hd='quy', vi=[TUONG2[0] + 0.7, TUONG2[1]], huong=60), dung([TUONG2[0] + 0.7, TUONG2[1]], 60, t0=3.0), bieucam=[[3.0, dict(happy=0.5, surprised=0.4)]])), may=[cam('qn', goc=-30, xa=1.4, fov=32)],
     thoai=[qn(3.2, 'A… a… nê!', to=1.2)])
DA_LEN = [dict(loai='vat-bay', ten='tang-da', duong=[[0.4, TUONG2[0] + 0.7 + math.cos(i * 1.26) * 0.8, 0.12, TUONG2[1] + math.sin(i * 1.26) * 0.8], [1.2, TUONG2[0] + 0.7 + math.cos(i * 0.9) * 1.2, 0.12, TUONG2[1] + math.sin(i * 0.9) * 1.2], [9, TUONG2[0] + 0.7 + math.cos(i * 0.9) * 1.2, 0.12, TUONG2[1] + math.sin(i * 0.9) * 1.2]], co=0.25) for i in range(5)]
MU2 = [dict(loai='hoi-nuoc', vi=[TUONG2[0] + 0.7, 0, TUONG2[1]], r=1.8, tu=2.0), dict(loai='man-sang', vi=[TUONG2[0] + 0.7, 0, TUONG2[1]], r=1.6, tu=2.0, mau=0xb0b8c0)]
shot('s61', dai=4.6, **RS, hu=DA_LEN + MU2, nv=dict(vl=VLd(dung(VL_G, -150), tt(VL_G, -150, t0=0.3, handR=[-0.2, 1.3, 0.5], fingR='cam'), tt(VL_G, -150, t0=1.6, handR=[-0.1, 1.2, 0.5], fingR='chi')), qn=QNd(dung([TUONG2[0] + 2.2, TUONG2[1] + 0.6], -100))),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[1.6, 2.4, 3.2], nhin=[-1.6, 0.6, -1.4], fov=54)], thoai=[vl4(3.0, 'Ngươi nói — là trận pháp này?')])
TRAN2 = [TUONG2[0] + 0.7, TUONG2[1]]
shot('s62', dai=4.6, **RS, nv=dict(qn=QNd(dung([TUONG2[0] + 2.2, TUONG2[1] + 0.6], -100), dict(hd='cuoi-lon', vi=[TUONG2[0] + 2.2, TUONG2[1] + 0.6], huong=-100, t0=0.6), tt([TUONG2[0] + 2.2, TUONG2[1] + 0.6], -100, t0=2.6, handR=[-0.5, 1.4, 0.2], handL=[0.5, 1.4, 0.2], fingR='palm', fingL='palm'))), hu=[dict(m, tu=-3) for m in MU2] + KY(2.6), may=[cam('qn', goc=-25, xa=1.4, fov=32)])
NUI = [dict(loai='vat-bay', ten='tang-da', duong=[[0.4, TRAN2[0], -0.2, TRAN2[1]], [2.6, TRAN2[0], 2.6, TRAN2[1]], [5, TRAN2[0], 2.6, TRAN2[1]]], co=2.6), dict(loai='hoi-nuoc', vi=[TRAN2[0], 2.2, TRAN2[1]], r=1.4, tu=1.0), dict(loai='bui-no', vi=[TRAN2[0], 0, TRAN2[1]], tu=0.4, co=2)]
shot('s63', dai=5.0, **RS, hu=NUI + KY(0.2, den=3), nv=dict(qn=QNd(tt([TRAN2[0], TRAN2[1] + 0.9], 180, handR=[-0.3, 1.9, 0.0], handL=[0.3, 1.9, 0.0], fingR='palm', fingL='palm'))), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[1.6, 0.8, 3.6], nhin=[TRAN2[0], 1.8, TRAN2[1]], fov=54, den=dict(nhin=[TRAN2[0], 2.6, TRAN2[1]]))], hk=dict(rung=[[0.4, 0.4]]), am=dict(sfx=[['go-duc', 0.4, 0.6, 2]]))
NUI_DI = lambda t0, t1, tu, den: [dict(loai='vat-bay', ten='tang-da', duong=[[t0, tu[0], 2.6, tu[1]], [t1, den[0], 2.6, den[1]]], co=2.6)]
shot('s64', dai=4.6, **RS, hu=NUI_DI(0, 4.6, [TRAN2[0], TRAN2[1]], [-3, -12]), nv=dict(qn=QNd(tt([TRAN2[0], TRAN2[1] + 0.2], 20, handR=[-0.3, 1.9, 0.0], handL=[0.3, 1.9, 0.0], fingR='palm', fingL='palm'), di([TRAN2[0], TRAN2[1] + 0.2], [-3, -8], 0.6, 3.0), tt([-3, -8], 20, t0=3.0, handR=[-0.3, 1.9, 0.0], handL=[0.5, 1.5, 0.5], fingL='chi'))),
     may=[dict(t=0, vi=[2.4, 2.2, 3.6], nhin=[-2.4, 1.6, -6], fov=54)], thoai=[qn(3.0, 'Ô… ka… nê… tê!', to=1.2)])
shot('s65', dai=5.0, **RS, nv=dict(vl=VLd(dung(VL_G, -150), bieucam_co=dict(relaxed=0.2, angry=0.2))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Không phải Vương Lâm chưa nghĩ tới chuyện giết nó — nhưng chín lá bùa vàng trên người nó quá kỳ quái; không tới bất đắc dĩ, cậu không muốn liều một trận sinh tử. Nên cậu chọn — giao tiếp.')])
shot('s66', dai=3.6, **RS, hu=[PK([[0, *KD]], mau=[[0, 'do']], run=[[0.6, 3.6]])], nv=dict(vl=VLd(dung(VL_G, -150), dung(VL_G, 180, t0=0.4, tu_huong=-150, xoay=0.4), khong_chop=True, bieucam=[[0.4, dict(angry=0.9)]])), may=[cam(goc=20, xa=0.8, fov=28)], hk=dict(va=[[0.4, 0.15]]),
     thoai=[dan(0.5, 'Quái nhân — quay lại!'), vl4(None, 'Ngươi muốn chết.', to=0.9)])
CHAU_NHO = [['hat-chau', 'rightHand', dict(pos=[0, 0.03, 0.03], scale=0.5)]]
QN_Q = [0, -1.8]
shot('s67', dai=4.6, **RS, hu=[dict(loai='vat-bay', ten='hat-chau', duong=[[3.2, QN_Q[0] + 0.2, 1.4, QN_Q[1] + 0.2], [4.2, 0.3, 0.05, -0.3]], co=0.6)], nv=dict(qn=QNd(di([0, -6], QN_Q, 0, 1.2), tt(QN_Q, 0, t0=1.2, handR=[-0.1, 1.4, 0.45], fingR='cam'), tt(QN_Q, 0, t0=3.0, handR=[-0.2, 1.6, 0.6], fingR='palm'), cam=[['hat-chau', 'rightHand', dict(pos=[0, 0.03, 0.03], scale=0.6, den=3.1)]], bieucam=[[1.2, dict(sad=0.4, happy=0.3)]])),
     may=[cam('qn', goc=-25, xa=1.2, fov=32)])
shot('s68', dai=3.6, **RS, hu=[dict(loai='vat', ten='hat-chau', vi=[0.3, 0.05, -0.3], co=0.6)], nv=dict(vl=VLd(dung(VL_G, 180), di(VL_G, [0, 1.6], 0.2, 1.0), dung([0, 1.6], 180, t0=1.0)), qn=QNd(dung(QN_Q, 0), dict(hd='cuoi-lon', vi=QN_Q, huong=0, t0=1.2), di(QN_Q, [0, -8], 2.4, 3.6))), may=[dict(t=0, vi=[3, 2, 2], nhin=[0, 0.8, -0.6], fov=52)])
shot('s69', dai=4.0, **RS, hu=[dict(loai='vat', ten='hat-chau', vi=[0.3, 0.05, -0.3], co=0.6), dict(loai='hat-linh', tam=[0.3, 0.06, -0.3], r=0.05, cao=0.02, n=6, mau='xam')], nv=dict(vl=VLd(dung([0, 1.6], 180), di([0, 1.6], [0.3, 0.4], 1.2, 2.6), tt([0.3, 0.4], 180, t0=2.6, spine=[0.6, 0, 0], head=[0.4, 0, 0]))), may=[dict(t=0, vi=[0.7, 0.5, 0.3], nhin=[0.3, 0.05, -0.3], fov=34)])
shot('s70', dai=4.0, **RS, hu=[dict(loai='vat-bay', ten='hat-chau', duong=[[0.8, 0.3, 0.05, -0.3], [1.4, 0.3, 0.05, -0.55]], co=0.6), dict(loai='loe-diem', vi=[0.3, 0.06, -0.55], tu=1.4, mau='lam2', co=0.06)], nv=dict(vl=VLd(tt([0.3, 0.4], 180, spine=[0.6, 0, 0], handR=[-0.05, 0.35, 0.5], fingR='cam'), cam=CHAU_CO + [['tang-da', 'rightHand', dict(pos=[0, 0.02, 0.03], scale=0.08)]], bieucam=[[1.6, dict(surprised=0.6)]])),
     may=[dict(t=0, vi=[1.0, 0.8, 0.4], nhin=[0.3, 0.2, -0.3], fov=40)], thoai=[vl4(2.0, 'Đây là pháp bảo?', to=0.85)])
VLc = lambda *hd, **k: VLd(*(hd or [tt([0.3, 0.4], 180, handR=[-0.05, 1.2, 0.35], fingR='cam')]), cam=CHAU_CO + CHAU_NHO, **k)
shot('s71', dai=3.6, **RS, hu=[dict(loai='vat-bay', ten='hat-chau', duong=[[0.2, 0.3, 0.05, -0.55], [1.0, 0.25, 1.3, 0.0]], co=0.6, den=1.2)], nv=dict(vl=VLd(tt([0.3, 0.4], 180, handR=[-0.1, 1.3, 0.55], fingR='palm'), tt([0.3, 0.4], 180, t0=1.2, handR=[-0.05, 1.2, 0.35], fingR='cam'), cam=CHAU_CO + [['hat-chau', 'rightHand', dict(pos=[0, 0.03, 0.03], scale=0.5, tu=1.2)]])),
     may=[cam(bo='tayP', goc=-30, xa=0.9, fov=32)])
ALG_V = [0.3, -1.4]
ALGd = lambda *hd, **k: dict(dict(ma=ALG, hd=list(hd) or [dung(ALG_V, 0, 'sau')], bieucam_co=dict(happy=0.3, angry=0.3)), **k)
KHOI_A = lambda tu=0: dict(loai='khoi', vi=[ALG_V[0], 0.5, ALG_V[1]], cao=1.6, n=14, co=0.1, a=0.4)
shot('s72', dai=5.0, **RS, hu=[KHOI_A(), dict(loai='hat-linh', tam=[ALG_V[0], 1.0, ALG_V[1]], r=0.5, cao=1.4, n=40, mau='trang')],
     nv=dict(vl=VLc(), alg=ALGd(dict(hd='dung-kiem', duong=[[0, ALG_V[0], -1.6, ALG_V[1]], [1.6, ALG_V[0], 0, ALG_V[1]], [5, ALG_V[0], 0, ALG_V[1]]], lech=0), dung(ALG_V, 0, 'sau', t0=1.7))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[1.8, 1.6, 0.6], nhin=[ALG_V[0], 1.5, ALG_V[1]], fov=44)],
     thoai=[noi('alg', 'alg', 2.2, 'Ngươi — có dám đấu với lão phu một trận không?')])
shot('s73', dai=3.6, **RS, hu=[KHOI_A()], nv=dict(vl=VLc(tt([0.3, 0.4], 180, handR=[-0.05, 1.2, 0.35], fingR='cam'), di([0.3, 0.4], [0.3, 1.4], 0.2, 1.0), tt([0.3, 1.4], 180, t0=1.0, handR=[-0.05, 1.2, 0.35], fingR='cam'), bieucam=[[0.2, dict(surprised=0.5)], [2.4, dict(happy=0.3)]]), alg=ALGd()), may=[cam(goc=-25, xa=0.8, fov=28)])
ALG_B = lambda cao=0.6: ALGd(dung(ALG_V, 0, 'sau', cao=cao))
shot('s74', dai=5.0, **RS, hu=[KHOI_A(), dict(loai='hao-quang', nv='alg', tu=0.6, mau='xam')], nv=dict(vl=VLc(tt([0.3, 1.4], 180, handR=[-0.05, 1.2, 0.35], fingR='cam')), alg=ALGd(dung(ALG_V, 0, 'sau'), dict(hd='dung-kiem', t0=0.6, duong=[[0.6, ALG_V[0], 0, ALG_V[1]], [1.6, ALG_V[0], 0.6, ALG_V[1]], [5, ALG_V[0], 0.6, ALG_V[1]]], lech=0), bieucam_co=dict(angry=0.6))),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[1.8, 1.0, 1.4], nhin=[ALG_V[0], 2.0, ALG_V[1]], fov=46, den=dict(nhin=[ALG_V[0], 2.3, ALG_V[1]]))], thoai=[noi('alg', 'alg', 2.2, 'Ngươi — có dám đấu với lão phu một trận không?', to=1.1)])
shot('s75', dai=3.0, **RS, nv=dict(vl=VLc(tt([0.3, 1.4], 180, handR=[-0.05, 1.2, 0.35], fingR='cam'), khong_chop=True, bieucam_co=dict(surprised=0.7))), may=[cam(goc=20, xa=0.7, fov=28)])
SAM = [dict(loai='hao-quang', nv='alg', tu=0.6, mau='lam')] + [dict(loai='loe-diem', vi=[ALG_V[0] + (i % 3 - 1) * 0.6, 1.6 + (i % 2) * 0.8, ALG_V[1]], tu=0.8 + i * 0.35, mau='lam2', co=0.5) for i in range(8)]
shot('s76', dai=6.0, **RS, hu=[KHOI_A()] + SAM, nv=dict(alg=ALGd(dung(ALG_V, 0, 'sau', cao=0.6), dung(ALG_V, 0, 'sau', cao=1.2, t0=1.6), bieucam=[[0, dict(angry=0.7)], [3.6, dict(relaxed=0.6, sad=0.3)]]), vl=VLc(tt([0.3, 1.4], 180, handR=[-0.05, 1.2, 0.35], fingR='cam'))),
     cham=[[0.6, 4.6, 0.5]], may=[dict(t=0, vi=[2.4, 1.3, 2.0], nhin=[ALG_V[0], 2.4, ALG_V[1]], fov=50, den=dict(vi=[3.0, 1.3, 2.8], fov=56))], hk=dict(loe=[[1.2, 0.1], [2.4, 0.1]]), am=dict(sfx=[['no', 1.2, 0.3], ['no', 2.4, 0.3]]),
     thoai=[noi('alg', 'alg', 3.8, 'Dưới Kết Đan — không đủ tư cách đấu với lão phu. Cút!', to=1.1)])
shot('s77', dai=3.6, **RS, hu=[dict(loai='hat-linh', tam=[ALG_V[0], 1.6, ALG_V[1]], r=0.6, cao=1.6, n=40, mau='trang', ), dict(loai='suong-den', nv='alg', tu=0.2, an=0.6), dict(loai='loe-diem', vi=[0.28, 1.22, 1.1], tu=1.4, mau='trang', co=0.05)],
     nv=dict(alg=ALG_B(1.2), vl=VLc(tt([0.3, 1.4], 180, handR=[-0.05, 1.2, 0.35], fingR='cam', head=[0.3, 0, 0]))), may=[dict(t=0, vi=[0.6, 1.4, 1.9], nhin=[0.25, 1.2, 1.0], fov=36)], hk=dict(va=[[1.4, 0.1]]), am=dict(sfx=[['tach', 1.4, 0.4]]))
shot('s78', dai=6.0, **RS, nv=dict(vl=VLc(tt([0.3, 1.4], 180, handR=[-0.05, 1.2, 0.35], fingR='cam', head=[0.3, 0, 0]), bieucam=[[0, dict(surprised=0.5)], [3.0, dict(happy=0.8)]])), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Lần này cậu tâm phục khẩu phục! Đây là pháp bảo ảo thuật — giống thật gần như không khác; lão giả ảo hoá ra — thần tình, khí chất, lời nói, động tác — đều đậm phong phạm cao thủ; nhất là câu cuối: "Dưới Kết Đan không đủ tư cách — cút" — khí thế lên tới đỉnh. Chính Vương Lâm gặp phải cũng khó nhận ra là giả.')])
shot('s79', dai=5.0, **RS, nv=dict(vl=VLc()), may=[dict(t=0, vi=[0.6, 1.35, 1.9], nhin=[0.25, 1.2, 1.0], fov=34)], chu=[dict(text='Pháp bảo ảo thuật', kieu='goc', tu=1.6, den=4.6)],
     thoai=[dan(0.3, 'Trong mắt đa số người — đó là cao thủ tuyệt thế thật sự. Tu vi mình càng cao, linh lực rót vào càng nhiều — lão giả ảo hoá càng mạnh. Dùng để hù người — đúng là số một!')])
shot('s80', dai=5.0, **RS, nv=dict(vl=VLc(bieucam_co=dict(happy=0.5))), may=[cam(goc=25, xa=1.0, fov=30)],
     thoai=[vl4(0.3, 'Quái nhân da lam này cũng thú vị — lấy mất tiểu mê tung trận của ta, chắc áy náy, nên mới tặng ta bảo bối này.'), nghi(None, 'Nó hẳn là không biết dùng pháp bảo. Và trong phế tích này — nhất định còn giấu bảo vật khác.')])
shot('s81', dai=5.0, **PT('sang', 0), nv=dict(vl=VLd(tt([0.3, 1.4], 180, handR=[-0.05, 1.55, 0.2], fingR='cam', head=[0.1, 0, 0]))), may=[dict(t=0, vi=[2, 2, 6], nhin=[0, 2, -16], fov=56, den=dict(vi=[3, 4, 10]))], chu=[dict(text='Tập sau: Hàn đan', kieu='giua', tu=3.8, den=5.0)], hk=dict(fade_ra=0.5),
     thoai=[dan(0.2, 'Giờ đây, phế tích chết trong mắt Vương Lâm — đã thành một kho báu thần bí.'), vl4(None, 'Ánh sáng chữa được mọi thương, pháp bảo ảo thuật, quái nhân thần bí — nơi này rốt cuộc còn bao nhiêu bí mật?')], am=dict(nhac='tram', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-42', tieu_de='Tiên Nghịch — Tập 42: Quái nhân da lam', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
