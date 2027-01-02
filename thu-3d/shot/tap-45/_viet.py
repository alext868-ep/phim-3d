# Sinh shot Tập 45 "Kình" (Chương 92) theo kich-ban/tap-45.md. Chạy: python shot/tap-45/_viet.py
# Bối cảnh: 'phe-tich' (đấu tay, đặt tên, hành trình, tháp thạch châu o.cot) · 'ho-to-ong' (mở đầu) · 'trung-tam' (mới — B70: tượng trăm trượng ở (0,·,−12) mặt về −x, đầu rồng ≈ DAU_R; len/mat/cot8/vong_do/quan_troi).
# Trục: VL trái (−x), quái nhân phải (+x); tia thạch châu chỉ về trung tâm (phải xa); quan tài giáng từ trên-phải.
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
def qn(at, text, **k): return noi('qn', 'qn', at, text, **k)
VL27, QN, TK = 'vuong-lam-27t-truc-co', 'lam-phu-quai-nhan', 'thi-khoi-a-moc'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
BUA = [['bua-vang', 'upperChest', dict(pos=[(i - 4) * 0.045, 0.05 - abs(i - 4) * 0.02, 0.13])] for i in range(9)]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
XAM = dict(dienanh=dict(preset='may-xam'))
PT = lambda gio='sang-suong', han=0.3, **bc: dict(dict(boicanh='phe-tich', gio=gio, bc=dict(han=han, **bc)), **(XAM if gio in ('sang-suong', 'sang') else {}))
TTm = lambda gio='chang-vang', **bc: dict(boicanh='trung-tam', gio=gio, bc=bc)
DEM = dict(loc='brightness(1.2) saturate(0.8) hue-rotate(-12deg)')
VLd = lambda *hd, **k: dict(dict(ma=VL27, hd=list(hd), cam=CHAU_CO), **k)
QNd = lambda *hd, **k: dict(dict(ma=QN, hd=list(hd), cam=BUA, bieucam_co=dict(angry=0.3)), **k)
XE_BUA = lambda tu, nv='qn', mau='xanh': [dict(loai='vat-bay', ten='bua-vang', duong=[[tu, 0, 0, 0], [tu + 0.01, 0, 0, 0]], co=1.0, den=tu), dict(loai='hao-quang', nv=nv, tu=tu, mau='luc' if mau == 'xanh' else 'trang', den=tu + 2.4), dict(loai='hat-linh', tam=[0, 1.2, 0], r=0.6, cao=1.4, n=50, mau=mau, tu=tu)]
CAU = lambda vi, **k: dict({'loai': 'qua-cau', 'r': 0.07, 'mau': [1, 0.25, 0.2], 'vi': vi}, **k)
VL0, QN0 = [-1.6, 0], [1.6, 0]   # khoảng giao đấu

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='ho-to-ong', gio='sang-suong', bc=dict(r=22, sau=6, han=0.1), dienanh=dict(preset='may-xam'), hu=[dict(loai='vat', ten='tang-da', vi=[-13.3, -5.8, 0.55], co=0.36, mau=[0.6, 0.85, 1.0])], nv=dict(vl=VLd(dung([-14, 0], 90, cao=-6))),
     may=[dict(t=0, vi=[-12.2, -4.8, 1.8], nhin=[-13.6, -5.2, 0.2], fov=44)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Ở hố tổ ong, Vương Lâm phá được khí hải — linh lực của cậu đổi thành thứ có thể biến đá thành băng thạch. Thì quái nhân da lam lao tới.')])
shot('s02', dai=2.6, **PT(), may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 45: Kình', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — ĐẤU TAY
shot('s03', dai=4.0, **PT(), nv=dict(vl=VLd(dung([-5, 0], 90), bieucam=[[0.6, dict(happy=0.5)]], nhin=[[0, [6, 1.3, 0]]])), may=[cam(goc=-35, xa=0.8, fov=28)])
shot('s04', dai=3.0, **PT(), hu=[dict(loai='bui-no', vi=[-5, 0.1, 0], tu=0.4, co=0.8)], nv=dict(vl=VLd(dung([-5, 0], 90), di([-5, 0], VL0, 0.4, 1.4), dung(VL0, 90, t0=1.4)), qn=QNd(di([8, 0], [3.5, 0], 0, 1.4), di([3.5, 0], QN0, 1.4, 1.8), dung(QN0, -90, t0=1.8))),
     cham=[[0.4, 2.2, 0.5]], may=[dict(t=0, vi=[-1, 0.5, 6.5], nhin=[0, 0.9, 0], fov=56)], hk=dict(va=[[0.4, 0.1]]), am=dict(sfx=[['vut-nhanh', 0.4, 0.6]]))
shot('s05', dai=4.0, **PT(), nv=dict(qn=QNd(dung(QN0, -90), bieucam=[[0.4, dict(happy=0.7, angry=0.4)]], nhin=[[0, 'nv:vl']]), vl=VLd(dung(VL0, 90))), may=[cam('qn', bo='nguc', goc=-30, xa=1.6, fov=34)], thoai=[qn(0.6, 'Ke… ke…', to=1.1)])
XB = [dict(loai='hao-quang', nv='qn', tu=0.6, mau='luc', den=3.4), dict(loai='phun-khi', nv='qn', den_vi=[QN0[0], 1.5, QN0[1]], tu=1.2, den=2.4, mau=[0.4, 1, 0.55], day=0.05), dict(loai='hat-linh', tam=[QN0[0], 1.2, QN0[1]], r=0.6, cao=1.4, n=50, mau='luc', tu=0.5)]
shot('s06', dai=4.0, **PT(), hu=XB + [dict(loai='vat-bay', ten='bua-vang', duong=[[0.5, QN0[0] - 0.1, 1.35, 0.15], [1.2, QN0[0] + 0.3, 0.02, 0.5]], co=1.0)], nv=dict(qn=QNd(tt(QN0, -90, handR=[-0.05, 1.35, 0.2], fingR='cam'), tt(QN0, -90, t0=0.6, handR=[-0.3, 1.2, 0.35], fingR='palm'), bieucam=[[1.2, dict(aa=0.9)], [2.6, dict(angry=1)]])),
     cham=[[0.4, 3.0, 0.5]], may=[cam('qn', goc=-25, xa=0.9, fov=30)], hk=dict(va=[[2.4, 0.15]]), am=dict(sfx=[['huyen-ao', 0.6, 0.4, 2]]))
S[-1]['nv']['qn']['cam'] = BUA[1:]
BUA8 = BUA[1:]; BUA7 = BUA[2:]
QNd8 = lambda *hd, **k: dict(QNd(*hd, **k), cam=BUA8)
shot('s07', dai=3.0, **PT(), hu=[dict(loai='hao-quang', nv='qn', tu=-2, mau='luc')], nv=dict(qn=QNd8(dung(QN0, -90), bieucam_co=dict(angry=0.4, surprised=0.3))), may=[cam('qn', goc=25, xa=0.75, fov=28)], thoai=[qn(0.4, 'U… ka… nê… tê… ra…', to=1.1)])
shot('s08', dai=5.0, **PT(), nv=dict(vl=VLd(dung(VL0, 90), bieucam_co=dict(angry=0.3), nhin=[[0, 'nv:qn']])), may=[cam(goc=-30, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Chín lá bùa vàng trên người nó — quá kỳ quái. Lần trước bị trọng thương, xé một lá là lành ngay. Giờ lại xé thêm một lá — thực lực tăng gấp đôi.'), dan(None, 'Từ lần ấy, Vương Lâm đã rất tò mò về chín lá bùa.')])
LAM = lambda tu=0, **k: [dict({'loai': 'hao-quang', 'nv': 'vl', 'tu': tu, 'mau': 'lam'}, **k), dict(loai='kim-giao', nv='vl', tu=tu, mau=[0.45, 0.75, 1.0], r=0.7, toc=0.4), dict(loai='hat-linh', tam=[VL0[0], 1.1, VL0[1]], r=0.7, cao=1.6, n=60, mau='lam2', tu=tu)]
shot('s09', dai=4.6, **PT(), hu=LAM(0.8), nv=dict(vl=VLd(tt(VL0, 90, handR=[-0.5, 1.3, 0.2], handL=[0.5, 1.3, 0.2], fingR='palm', fingL='palm'), tt(VL0, 90, t0=1.2, handR=[-0.35, 0.9, 0.3], handL=[0.35, 0.9, 0.3], fingR='fist', fingL='fist'), bieucam=[[1.2, dict(angry=0.6)]])),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=-25, xa=2.6, cao=-0.4), nhin=dict(nv='vl', bo='nguc'), fov=40)], am=dict(sfx=[['gio', 0.8, 0.4, 3.4]]))
shot('s10', dai=3.6, **PT(), hu=LAM(-2)[:1], nv=dict(qn=QNd8(dung(QN0, -90), khong_chop=True, bieucam=[[0.4, dict(surprised=0.5, angry=0.6)]])), may=[cam('qn', goc=-20, xa=0.7, fov=26)], chu=[dict(text='Kình', kieu='goc', tu=1.4, den=3.4)], thoai=[qn(1.0, 'Kình!', to=1.2)])
KY = lambda tu=0, **k: [dict({'loai': 'gan-xanh', 'nv': 'qn', 'tu': tu, 'mau': [0.75, 0.9, 1.0]}, **k), dict(loai='hao-quang', nv='qn', tu=tu, mau='lam', den=tu + 0.8)]
QN_DAM = [0.6, 0]
shot('s11', dai=4.0, **PT(), hu=KY(0.4), nv=dict(qn=QNd8(tt(QN0, -90, handR=[-0.2, 1.0, 0.1], fingR='fist'), di(QN0, QN_DAM, 1.4, 2.0), tt(QN_DAM, -90, t0=2.0, handR=[-0.05, 1.35, 0.75], fingR='fist', spine=[0.2, 0, 0]), bieucam_co=dict(angry=1, aa=0.5)), vl=VLd(dung(VL0, 90))),
     cham=[[0.6, 3.0, 0.5]], may=[cam('qn', bo='nguc', goc=-45, xa=1.6, fov=34)], hk=dict(va=[[2.0, 0.15]]), am=dict(sfx=[['vut', 1.6, 0.6]]))
GIUA = [(VL0[0] + QN_DAM[0]) / 2, 1.35, 0]
shot('s12', dai=4.0, **PT(), hu=LAM(-2)[:1] + KY(-1) + [dict(loai='ban-tay-khi', nv='vl', dich='qn', tu=0.6, chop=1.4, lon=1.6, tan=2.6), dict(loai='va-cham', vi=GIUA, tu=1.4, co=1.2, mau='lam'), dict(loai='man-sang', vi=[GIUA[0], 0, 0], r=2.5, tu=1.4, khu=2.6, mau=0x90c0ff)],
     nv=dict(vl=VLd(tt(VL0, 90, handR=[-0.05, 1.35, 0.7], fingR='fist', spine=[0.2, 0, 0])), qn=QNd8(tt(QN_DAM, -90, handR=[-0.05, 1.35, 0.75], fingR='fist', spine=[0.2, 0, 0]))), cham=[[0.4, 3.0, 0.5]],
     may=[dict(t=0, vi=[GIUA[0], 0.5, 4.2], nhin=[GIUA[0], 1.2, 0], fov=54)], hk=dict(va=[[1.4, 0.3]], rung=[[1.4, 0.5]]), am=dict(sfx=[['no', 1.4, 0.8]]))
DA_BAY = [dict(loai='vat-bay', ten='tang-da', duong=[[0.6 + i * 0.05, GIUA[0] + math.cos(i * 1.1) * 1.2, 0.1, math.sin(i * 1.1) * 1.2], [2.2 + i * 0.05, GIUA[0] + math.cos(i * 1.1) * 7, 1.5, math.sin(i * 1.1) * 7]], co=0.12) for i in range(10)]
shot('s13', dai=5.0, **PT(), hu=DA_BAY + [dict(loai='cuon-gio', tam=[GIUA[0], 0.2, 0], r=3.2, cao=3, tu=0.6, den=4.6), dict(loai='la-bay', vi=[GIUA[0], 0.8, 0], r=4, tu=0.6, n=40), dict(loai='bui-no', vi=[GIUA[0], 0.1, 0], tu=0.6, co=1.0)],
     nv=dict(qn=QNd8(tt(QN_DAM, -90, footR=[-0.15, 0.45, 0.2], spine=[0, 0, 0.25], handR=[-0.05, 1.35, 0.75], fingR='fist', handL=[0.5, 1.2, -0.2], fingL='palm')), vl=VLd(tt(VL0, 90, handR=[-0.05, 1.35, 0.7], fingR='fist', spine=[0.2, 0, 0]))), cham=[[0.6, 4.0, 0.5]],
     may=[dict(t=0, vi=[GIUA[0] + 1.5, 1.6, 6.5], nhin=[GIUA[0], 1.0, 0], fov=58)], hk=dict(rung=[[0.6, 0.6]]), am=dict(sfx=[['gio-manh', 0.6, 0.7, 4]]))
VL1 = [VL0[0] - 3, 0]
shot('s14', dai=3.0, **PT(), nv=dict(vl=VLd(dict(hd='bi-day', vi=VL0, huong=90, den=VL1, bay=0.5), dung(VL1, 90, t0=0.8), mau=[1.0, 0.85, 0.85], bieucam=[[0.2, dict(aa=0.5, angry=0.5)], [1.4, dict(angry=0.8)]])), may=[cam(goc=-30, xa=0.9, fov=30)], hk=dict(va=[[0.2, 0.15]]))
TAY_QN = dict(loai='gan-xanh', nv='qn', tu=0, mau=[0.4, 0.7, 1.0])
shot('s15', dai=5.0, **PT(), hu=[TAY_QN, dict(loai='suong-gia', nv='qn', tu=0.6), dict(loai='hao-quang', nv='qn', tu=0.3, mau='lam'), dict(loai='loe-diem', vi=[QN_DAM[0], 1.3, 0.2], tu=1.0, mau='trang', co=0.3), dict(loai='loe-diem', vi=[QN_DAM[0], 1.5, 0.1], tu=2.0, mau='trang', co=0.3), dict(loai='loe-diem', vi=[QN_DAM[0], 1.1, 0.2], tu=3.0, mau='trang', co=0.3)],
     nv=dict(qn=QNd8(tt(QN_DAM, -90, handR=[-0.25, 1.05, 0.35], fingR='palm'), khong_chop=True, bieucam_co=dict(surprised=0.8, sad=0.7))), cham=[[0, 5, 0.6]], may=[cam('qn', bo='tayP', goc=-40, xa=0.9, fov=32)], hk=dict(loc='brightness(0.85) saturate(0.7)'),
     thoai=[dan(1.8, 'Nếu không có những ký hiệu ấy — giờ toàn thân nó đã bị đóng cứng.')])
TINH = [['ngoc-gian', 'rightLowerArm', dict(pos=[0, -0.06, 0], scale=5.0)], ['ngoc-gian', 'rightLowerArm', dict(pos=[0, -0.16, 0], scale=4.5)], ['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0], scale=4.0)]]
shot('s16', dai=4.0, **PT(), hu=[dict(loai='hao-quang', nv='qn', tu=0, mau='lam'), dict(loai='suong', vi=[QN_DAM[0] - 0.2, 1.1, 0.35], tu=0.4)], nv=dict(qn=dict(QNd8(tt(QN_DAM, -90, handR=[-0.2, 1.15, 0.42], fingR='palm', head=[0.35, 0, 0])), cam=BUA8 + TINH, bieucam_co=dict(surprised=0.9, sad=0.6))),
     may=[dict(cam('qn', bo='tayP', goc=-30, xa=0.55, fov=30), den=dict(fov=26))])
shot('s17', dai=4.0, **PT(), nv=dict(qn=dict(QNd8(dung(QN_DAM, -90), nhin=[[1.4, 'nv:vl']], bieucam=[[0, dict(sad=1, surprised=0.4)], [1.4, dict(sad=0.6, angry=0.3)]], mau=[0.75, 0.78, 0.82]), cam=BUA8 + TINH), vl=VLd(dung(VL1, 90))), may=[cam('qn', goc=-25, xa=0.75, fov=28)],
     chu=[dict(text='Cực', kieu='goc', tu=2.2, den=3.8)], thoai=[qn(2.0, 'Cực?', to=1.0)])
shot('s18', dai=2.6, **PT(), nv=dict(vl=VLd(dung(VL1, 90), tt(VL1, 90, t0=0.8, head=[0, 0.35, 0]), tt(VL1, 90, t0=1.3, head=[0, -0.35, 0]), dung(VL1, 90, t0=1.8), nhin=[[0, 'nv:qn']])), may=[cam(goc=-30, xa=0.75, fov=28)])
XANH_TRANG = [dict(loai='vat-bay', ten='bua-vang', duong=[[0.4, QN_DAM[0] + 0.1, 1.35, 0.15], [1.0, QN_DAM[0] - 0.2, 0.02, 0.5]], co=1.0), dict(loai='hao-quang', nv='qn', tu=0.6, mau='trang', den=3.2), dict(loai='hat-linh', tam=[QN_DAM[0], 1.1, 0], r=0.6, cao=1.4, n=40, mau='luc', tu=0.5), dict(loai='hat-linh', tam=[QN_DAM[0], 1.1, 0], r=0.6, cao=1.4, n=40, mau='trang', tu=0.5)]
shot('s19', dai=4.0, **PT(), hu=XANH_TRANG, nv=dict(qn=dict(QNd8(tt(QN_DAM, -90, handL=[0.05, 1.35, 0.2], fingL='cam'), tt(QN_DAM, -90, t0=1.6, handR=[-0.2, 1.1, 0.4], fingR='palm'), bieucam_co=dict(angry=0.5)), cam=BUA7 + [[c[0], c[1], dict(c[2], den=2.4)] for c in TINH])),
     cham=[[0.4, 3.0, 0.5]], may=[cam('qn', bo='nguc', goc=-35, xa=1.2, fov=32)], hk=dict(va=[[0.6, 0.12]]), am=dict(sfx=[['huyen-ao', 0.6, 0.4, 2]]))
S[-1]['hu'].append(dict(loai='gan-xanh', nv='qn', tu=2.6, mau=[0.9, 0.95, 1.0], den=4.0))
QNd7 = lambda *hd, **k: dict(QNd(*hd, **k), cam=BUA7)
shot('s20', dai=3.6, **PT(), nv=dict(qn=QNd7(dung(QN_DAM, -90), dung(QN_DAM, 90, t0=1.6, tu_huong=-90, xoay=0.4), di(QN_DAM, [9, 0.5], 2.0, 3.6), bieucam=[[0.2, dict(angry=0.9, aa=0.8)]], nhin=[[0, 'nv:vl']]), vl=VLd(dung(VL1, 90))), may=[dict(t=0, vi=[-1.5, 1.6, 5.5], nhin=[1, 1.1, 0], fov=54)],
     thoai=[qn(0.2, 'Hừ! Oa… oa… u… ra… ka…', to=1.1)])
# ĐOẠN C — ĐẶT TÊN
VLn = lambda *p, **k: dict(dict(ma=VL27, hd=[dict(hd='toa-thien', vi=VL1, huong=90, p=dict(p[0]) if p else None)], cam=CHAU_CO), **k)
shot('s21', dai=4.0, **PT('chieu', 0.2), nv=dict(vl=VLd(dung(VL1, 90), dict(hd='toa-thien', vi=VL1, huong=90, t0=1.0), bieucam=[[1.8, dict(blink=1)]])), may=[dict(t=0, vi=[VL1[0] + 2.2, 1.2, 2.2], nhin=[VL1[0], 0.8, 0], fov=44)])
shot('s22', dai=5.0, **PT('chieu', 0.2), nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[cam(goc=-30, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Sức mạnh trong nắm đấm của nó rất lạ… dường như không phải linh lực, mà là một loại năng lượng đặc thù khác. Kình?'), dan(None, 'Chữ mà dã nhân nói ra trước khi tung quyền.')])
shot('s23', dai=6.0, **PT('chieu', 0.2), hu=[dict(loai='hat-linh', tam=[VL1[0] + 0.4, 1.2, 0.05], r=0.06, cao=0.08, n=16, mau='lam2')], nv=dict(vl=VLn(dict(handR=[-0.05, 1.2, 0.38], fingR='chi', head=[0.3, 0, 0]))), may=[cam(bo='tayP', goc=-25, xa=0.55, fov=30)], chu=[dict(text='Cực âm linh lực', kieu='goc', tu=3.0, den=5.6)],
     thoai=[nghi(0.3, 'Bỏ qua sức mạnh kỳ lạ của nó — lần đầu dùng linh lực biến dị trong thực chiến, uy lực — ta rất hài lòng. Thứ linh lực đổi được cấu trúc vật chất này… …gọi là cực âm linh lực!')])
shot('s24', dai=5.0, **PT('chieu', 0.2), nv=dict(vl=VLn(bieucam=[[0.6, dict(angry=0.3)]])), may=[cam(bo='nguc', goc=25, xa=1.4, fov=34)],
     thoai=[vl4(0.3, 'Đã tới lúc rời đi rồi. Giờ chỉ chờ tu xong tầng năm Hoàng Tuyền Thăng Khiếu Quyết — là rời khỏi đây!', to=0.85)])
shot('s25', dai=3.6, **PT('chieu', 0.2), nv=dict(vl=VLn(khong_chop=True, bieucam_co=dict(angry=0.7))), may=[cam(goc=-20, xa=0.65, fov=26)], thoai=[vl4(0.3, 'Đất địa âm — ta nhất định phải tìm ra!', to=1.0)])
COT = lambda x, n, c: [dict(loai='loe-diem', vi=[x, 0.6 + i * 0.35, -3], tu=0.4 + i * 0.1, mau=c, co=0.12) for i in range(n)]
shot('s26', dai=9.0, boicanh='mong-canh', gio='sang', bc={}, hu=COT(-2.0, 10, 'lam2') + COT(0, 10, 'lam2') + COT(2.0, 10, 'vang') + [dict(loai='loe-diem', vi=[x, 3.75, -3], tu=4.0, mau='do', co=0.22) for x in (-2.0, 0, 2.0)] + [dict(loai='loe-diem', vi=[2.0, 0.6, -3], tu=6.0, mau='do', co=0.28)],
     nv={}, may=[dict(t=0, vi=[0, 2.2, 4.6], nhin=[0, 2.2, -3], fov=52)], hk=dict(loc='sepia(0.3) brightness(0.9)'), chu=[dict(text='Hoàng · Huyền | Địa | Thiên', kieu='goc', tu=0.6, den=8.6)],
     thoai=[dan(0.3, 'Vương Lâm hiểu: mỗi tầng Hoàng Tuyền Thăng Khiếu Quyết, xung khiếu khó hơn tầng trước; chỉ dựa sức mình mà xung — tỉ lệ quá thấp. Phải tìm đất cực âm phẩm cao. Phế tích này hàn khí tuy đặc — cậu đoán cao nhất cũng chỉ là hoàng âm trầm âm thập phẩm; có sai, cùng lắm vượt lên tuyệt âm nhất nhị phẩm. Mà trong bốn loại thiên địa huyền hoàng — huyền với hoàng chênh nhau không nhiều; thiên với địa thì khác hẳn: địa âm thượng giai nhất phẩm đã bằng tuyệt âm nhất phẩm của huyền, hoàng! Còn thiên âm có thể gặp mà không thể cầu — dù chỉ phổ thông nhất phẩm, cũng có công hiệu tuyệt âm!')])
# ĐOẠN D — THEO QUÁI NHÂN
QN_K = [VL1[0] + 1.3, 0.2]
shot('s27', dai=3.6, **PT('chieu', 0.2), nv=dict(vl=VLn(nhin=[[1.0, [8, 1.2, 0]]], bieucam=[[1.0, dict(surprised=0.4)]])), may=[cam(goc=-30, xa=0.8, fov=28)])
S[-1]['nv']['qn'] = QNd7(di([8, 0.5], QN_K, 0.6, 3.6))
KHOA = [tt(QN_K, -90, t0=0, handR=[-0.5, 1.2, 0.4], handL=[0.5, 1.2, 0.4], fingR='palm', fingL='palm'), tt(QN_K, -90, t0=1.0, spine=[-0.15, 0, 0], handR=[-0.2, 1.4, 0.2], handL=[0.2, 1.4, 0.2]), tt(QN_K, -90, t0=1.8, head=[0, 0.45, 0]), tt(QN_K, -90, t0=2.2, head=[0, -0.45, 0]),
        tt(QN_K, -90, t0=3.0, handR=[-0.1, 1.3, 0.7], fingR='chi'), tt(QN_K, -90, t0=3.8, handR=[-0.05, 1.25, 0.2], fingR='chi'), tt(QN_K, -90, t0=4.6, handR=[-0.3, 1.2, 0.5], handL=[0.3, 1.1, 0.4], fingR='palm', fingL='palm')]
shot('s28', dai=6.0, **PT('chieu', 0.2), nv=dict(qn=QNd7(*KHOA, bieucam_co=dict(happy=0.3)), vl=VLn(bieucam=[[5.0, dict(happy=0.2)]])), may=[dict(t=0, vi=[VL1[0] + 0.65, 1.0, 2.8], nhin=[VL1[0] + 0.8, 1.0, 0], fov=46)])
HANH = [di([-8, 0], [8, 0], 0, 4.0)]
shot('s29', dai=4.0, **PT('sang', 0.2), hu=[dict(loai='vat', ten='mat-nuoc', vi=[0.5, 0.03, 2.2], co=1.8, mau=[0.22, 0.26, 0.2]), dict(loai='vat', ten='mat-nuoc', vi=[4.5, 0.03, -2.0], co=1.5, mau=[0.2, 0.17, 0.12])],
     nv=dict(qn=QNd7(di([-6, 0], [1.5, 0.4], 0, 1.6), di([1.5, 0.4], [3.5, -0.2], 1.6, 2.4), di([3.5, -0.2], [10, 0], 2.4, 4.0)), vl=VLd(di([-9, 0], [-1.5, 0.4], 0, 2.2), di([-1.5, 0.4], [6, 0], 2.2, 4.0))), may=[dict(t=0, vi=[-4, 2.2, 7], nhin=dict(nv='qn', bo='nguc'), fov=54)])
XUONG = [dict(loai='vat', ten='gay', vi=[math.cos(i * 0.7) * (1 + i * 0.35), 0.04, math.sin(i * 0.7) * (1 + i * 0.35) - 4], rot=[1.57, i * 0.8, 0.3], co=0.9 + (i % 3) * 0.3, mau=[0.9, 0.88, 0.8]) for i in range(22)] + [dict(loai='vat', ten='mat-nuoc', vi=[0, 0.02, -4], co=7, mau=[0.2, 0.19, 0.14])]
shot('s30', dai=4.6, **PT('sang', 0.2), hu=XUONG + [dict(loai='vet-nut', vi=[5, 0.02, 2], huong=90, dai=6, tu=-5, rong=0.8)], nv=dict(vl=VLd(di([2.5, 2], [5.5, 2], 0, 1.4), dung([5.5, 2], 90, t0=1.4), dung([5.5, 2], -100, t0=2.2, tu_huong=90, xoay=0.5), bieucam=[[2.6, dict(surprised=0.6)]]), qn=QNd7(di([4, 2], [8, 2], 0, 1.2), dung([8, 2], 90, t0=1.2))),
     may=[dict(t=0, vi=[8, 2.6, 5], nhin=[0, 0, -3], fov=58)])
# góc hẻo lánh: tháp + thạch châu (phe-tich: châu ở (−11.5, 9.6, −11.8)); quái nhân đứng cạnh châu
CHAU = [-11.5, 9.6, -11.8]; QN_T = [-8.2, -11.8]; QN_TC = 8.6
TAM = [80, -60]
shot('s31', dai=4.0, **PT('sang', 0.2), nv=dict(vl=VLd(dung([-2, 2], -130)), qn=QNd7(dung([-3.2, 1.4], -130))), may=[dict(t=0, vi=[2, 1.6, 6], nhin=[-10, 7, -12], fov=56)], chu=[dict(text='hai ngày', kieu='goc', tu=0.4, den=3.6)])
shot('s32', dai=3.0, **PT('sang', 0.2), nv=dict(vl=VLd(dung([-2, 2], -130), khong_chop=True, bieucam_co=dict(surprised=0.4), nhin=[[0, CHAU]])), may=[cam(goc=-20, xa=0.75, fov=28)], thoai=[nghi(0.3, 'Thạch châu này… giống hệt viên ở rìa phế tích.')])
shot('s33', dai=5.0, **PT('sang', 0.2, cot=[[2.6, 9]], cot_vi=TAM), nv=dict(qn=QNd7(bay([[0, -3.2, 0, 1.4], [0.8, -6, 4, -6], [1.4, QN_T[0], QN_TC, QN_T[1]]], lech=0), tt(QN_T, -90, t0=1.4, cao=QN_TC, handR=[-0.15, 1.35, 0.5], handL=[0.15, 1.35, 0.5], fingR='palm', fingL='palm'))), cham=[[0.6, 4.0, 0.5]],
     may=[dict(t=0, vi=[2, 1.4, 6], nhin=[-9, 7, -12], fov=56, den=dict(nhin=[-6, 11, -14]))], am=dict(sfx=[['huyen-ao', 2.6, 0.5, 2.4]]))
shot('s34', dai=3.0, **PT('sang', 0.2, cot=[[-5, 9]], cot_vi=TAM), nv=dict(qn=QNd7(bay([[0, QN_T[0], QN_TC, QN_T[1]], [0.8, -3.5, 0, 1.0]], lech=0), tt([-3.5, 1.0], 60, t0=0.8, handR=[-0.4, 1.7, 0.2], fingR='palm')), vl=VLd(dung([-2, 2], -130))), may=[dict(t=0, vi=[1, 1.5, 5], nhin=[-3, 1.2, 0.5], fov=52)])
shot('s35', dai=6.0, **PT('sang', 0.2, cot=[[0.6, 1.9], [2.6, 3.9], [4.6, 6]], cot_vi=TAM), nv=dict(qn=QNd7(tt(QN_T, -90, cao=QN_TC, handR=[-0.15, 1.35, 0.5], handL=[0.15, 1.35, 0.5], fingR='palm', fingL='palm'))), may=[dict(t=0, vi=[4, 6, 8], nhin=[-9, 8, -12], fov=60)], hk=dict(va=[[2.0, 0.12], [4.0, 0.12]]),
     thoai=[dan(0.3, 'Thời gian vội vã — Vương Lâm theo quái nhân đi hết chỗ đặt thạch châu này tới chỗ khác. Phần lớn đã sập — nhưng thạch châu đều nguyên vẹn. Từng viên được mở, tia sáng tất cả chỉ về trung tâm thành.')])
shot('s36', dai=5.0, **PT('sang', 0.2, cot=[[0.6, 9]], cot_vi=TAM), hu=[dict(loai='vet-sang', a=[-60 + i * 18, 30, -80 + (i % 3) * 30], b=[TAM[0], 10, TAM[1]], tu=1.2 + i * 0.1, mau='vang2') for i in range(7)], nv=dict(vl=VLd(dung([-2, 2], -130)), qn=QNd7(dung([-3.2, 1.4], -130))),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[0, 30, 40], nhin=[20, 5, -30], fov=60)], hk=dict(va=[[1.2, 0.1]]), chu=[dict(text='8 thạch châu', kieu='goc', tu=2.0, den=4.6)],
     thoai=[dan(1.0, 'Dọc đường, Vương Lâm lặng lẽ đếm — thạch châu, tất cả có tám viên.')])
# ĐOẠN E — TƯỢNG (trung-tam; VL & quái nhân đứng phía −x nhìn tượng)
VLc, QNc = [-22, -9], [-20.5, -10.5]
shot('s37', dai=4.0, **PT('chieu', 0.3), nv=dict(qn=QNd7(di([-6, 0], [4, 0], 0, 4.0), nhin=[[1.4, [0, 20, 0]]], bieucam_co=dict(sad=0.4, angry=0.4)), vl=VLd(di([-8, 0.6], [2, 0.6], 0, 4.0))), may=[cam('qn', bo='nguc', goc=-50, xa=1.8, fov=36)], chu=[dict(text='ngày thứ tư — hoàng hôn', kieu='goc', tu=0.4, den=3.6)])
shot('s38', dai=4.6, **TTm(len=[90, 99], cot8=0), nv=dict(vl=VLd(dung(VLc, 110)), qn=QNd7(dung(QNc, 110))), may=[dict(t=0, vi=[-30, 4, -4], nhin=[0, 8, -12], fov=60, den=dict(vi=[-34, 6, -2]))])
shot('s39', dai=5.0, **TTm(len=[90, 99], cot8=-3), nv=dict(qn=QNd7(dict(hd='quy', vi=QNc, huong=110, lay=0.6)), vl=VLd(dung(VLc, 110))), may=[cam('qn', bo='nguc', goc=-60, xa=1.8, fov=36)], am=dict(sfx=[['huyen-ao', 0.6, 0.6, 4.2]]),
     thoai=[qn(1.0, 'A… a… nê… ô… ka… ra… a…', to=1.0)])
shot('s40', dai=6.0, **TTm(len=[0.6, 5.0], cot8=-3), nv=dict(qn=QNd7(dict(hd='quy', vi=QNc, huong=110)), vl=VLd(dung(VLc, 110), bieucam=[[1.2, dict(surprised=0.7)]])), cham=[[0.6, 5.0, 0.5]],
     may=[dict(t=0, vi=[-28, 1.2, -6], nhin=[0, 6, -12], fov=60, den=dict(nhin=[0, 22, -12]))], hk=dict(rung=[[0.6, 4.4]]), am=dict(sfx=[['go-duc', 0.6, 0.8, 4.4]]))
shot('s41', dai=6.0, **TTm(cot8=-3), nv={}, may=[dict(t=0, vi=[-20, 12, -14], nhin=[0, 20, -12], fov=50, den=dict(nhin=[0, 26, -12]))], chu=[dict(text='Tượng trăm trượng', kieu='goc', tu=1.0, den=5.6)])
shot('s42', dai=5.0, **TTm(cot8=-3, mat=0.8), nv={}, cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-14, 25.6, -12], nhin=[0, 25.6, -12], fov=36, den=dict(fov=30))], am=dict(sfx=[['chuong-cao', 0.8, 0.4, 3]]))
DAU_R = [-5.5, 17.5, -13.5]
shot('s43', dai=3.6, **TTm(cot8=-3, mat=-3), nv=dict(qn=QNd7(dung(QNc, 110), tt(QNc, 110, t0=0.6, handR=[-0.1, 1.7, 0.6], fingR='chi', head=[-0.35, 0, 0]), bieucam=[[0.8, dict(happy=0.3, angry=0.5)]]), vl=VLd(dung(VLc, 110))), may=[cam('qn', goc=-30, xa=1.4, fov=34)])
# ĐOẠN F — TUYỆT ÂM THẬP PHẨM (trên đầu rồng)
DV = [DAU_R[0], DAU_R[2]]; DC = DAU_R[1]
shot('s44', dai=3.6, **TTm(cot8=-3, mat=-3), nv=dict(vl=VLd(dung(VLc, 110), bay([[0.4, VLc[0], 0, VLc[1]], [1.4, -14, 8, -12], [2.4, DV[0], DC, DV[1]]], t0=0.4, lech=90), dung(DV, 90, cao=DC, t0=2.4))), may=[dict(t=0, vi=[-26, 3, -4], nhin=dict(nv='vl', bo='nguc'), fov=56)])
shot('s45', dai=3.6, **TTm(cot8=-3, mat=-3), hu=[dict(loai='hat-linh', tam=[DV[0], DC + 0.15, DV[1]], r=0.5, cao=0.3, n=60, mau='lam')], nv=dict(vl=VLd(dung(DV, 90, cao=DC))), may=[dict(t=0, vi=[DV[0] + 1.2, DC + 0.5, DV[1] + 0.9], nhin=[DV[0], DC + 0.2, DV[1]], fov=40)])
VLr = lambda **k: dict(dict(ma=VL27, hd=[dict(hd='toa-thien', vi=DV, huong=90, cao=DC)], cam=CHAU_CO), **k)
CAU_R = [DV[0] + 0.7, DC + 1.0, DV[1]]
shot('s46', dai=5.0, **TTm('dem', cot8=-3), hu=[CAU(CAU_R, den=0.8)] + [CAU([CAU_R[0], CAU_R[1], CAU_R[2] + (i - 1.5) * 0.22], tu=0.8, den=2.8) for i in range(4)] + [dict(loai='loe-diem', vi=CAU_R, tu=0.8, mau='do', co=0.9), dict(loai='loe-diem', vi=CAU_R, tu=2.8, mau='do', co=1.3), dict(loai='quang-do', vi=CAU_R, r=2, tu=2.0, den=3.0)],
     nv=dict(vl=VLr()), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[CAU_R[0] + 0.2, CAU_R[1] + 0.1, CAU_R[2] + 1.6], nhin=CAU_R, fov=40)], hk=dict(DEM, va=[[2.8, 0.2]]), am=dict(sfx=[['tach', 2.8, 0.6]]), chu=[dict(text='Tuyệt âm thập phẩm', kieu='goc', tu=3.0, den=4.8)],
     thoai=[dan(2.9, 'Lòng Vương Lâm chấn động: đây là — phẩm cực âm nơi này đã tới giới hạn của hoàng âm: tuyệt âm thập phẩm!')])
shot('s47', dai=4.6, **TTm('dem', cot8=-3, vong_do=[0.8, 9]), hu=[dict(loai='trieu-han', tam=[DV[0], DC + 0.6, DV[1]], r=4.5, toc=3, n=500, cao=1.6, co=0.18)], nv=dict(vl=VLr(bieucam_co=dict(blink=1))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[-22, 20, -4], nhin=[DV[0], DC, DV[1]], fov=44)], hk=DEM)
shot('s48', dai=4.0, **TTm('dem', cot8=-3, vong_do=[-3, 9]), nv=dict(vl=VLr(bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[-24, 14, 2], nhin=[DV[0], DC, DV[1]], fov=50)], hk=dict(DEM, va=[[0.8, 0.1], [1.6, 0.1], [2.4, 0.1], [3.2, 0.1]]),
     chu=[dict(text=f'ngày {i + 1}', kieu='goc', tu=0.1 + i * 0.78, den=0.85 + i * 0.78) for i in range(5)], thoai=[dan(0.3, 'Lần ngồi này — năm ngày!')])
shot('s49', dai=5.0, **TTm('sang-suong', cot8=-3, vong_do=[-3, 9]), hu=[dict(loai='vat-bay', ten='bua-vang', duong=[[0, QNc[0] + math.cos(i * 0.9) * 0.4, 1.2 + (i % 3) * 0.15, QNc[1] + math.sin(i * 0.9) * 0.4], [5, QNc[0] + math.cos(i * 0.9 + 1) * 0.45, 1.3 + (i % 3) * 0.15, QNc[1] + math.sin(i * 0.9 + 1) * 0.45]], co=1.0, cung=0.15) for i in range(7)],
     nv=dict(qn=dict(QNd7(dung(QNc, 110), nhin=[[0.6, [0, 60, 0]], [2.6, [DV[0], DC, DV[1]]], [3.8, [0, 60, 10]]], bieucam_co=dict(sad=0.5, angry=0.5)), cam=[])), may=[cam('qn', bo='nguc', goc=-30, xa=1.6, fov=34)])
TT = lambda *pha, vi='nguc', **k: dict({'loai': 'than-trong', 'nv': 'vl', 'vi': vi, 'pha': [list(p) for p in pha]}, **k)
shot('s50', dai=4.0, **TTm('dem', cot8=-3, vong_do=[-3, 9]), hu=[TT((0, 'bup', dict(r=0.12, toc=1.5)), (1.4, 'diem', dict(r=0.16)), (2.6, 'xoay', dict(r=0.14, toc=1.4, tay=5)))], nv=dict(vl=VLr(mau=[0.6, 0.75, 1.0], bieucam=[[1.4, dict(angry=0.9, sad=0.5)]])), cham=[[0.6, 3.0, 0.5]],
     may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=15, xa=0.95, cao=-0.05), nhin=dict(nv='vl', bo='nguc', lech=[0, -0.05, 0]), fov=30)], hk=dict(loc='brightness(0.75) saturate(0.7) contrast(1.15)', va=[[1.4, 0.2]]), chu=[dict(text='ngày thứ ba', kieu='goc', tu=0.2, den=2.0)])
RANG = TTm('sang-suong', cot8=-3)
shot('s51', dai=5.0, **RANG, hu=[dict(loai='suong', vi=[DV[0] + 0.25, DC + 0.95, DV[1]], tu=0.8)], nv=dict(vl=VLr(bieucam=[[0, dict(blink=1)], [1.6, dict(blink=0, relaxed=0.4)]])), may=[cam(goc=-30, xa=0.75, fov=28)], hk=dict(loc='hue-rotate(-10deg) saturate(1.1)'), chu=[dict(text='Hoàng Tuyền Thăng Khiếu Quyết — tầng 5', kieu='goc', tu=1.6, den=4.6)],
     thoai=[dan(1.0, 'Rạng sáng ngày thứ năm — tầng năm Hoàng Tuyền Thăng Khiếu Quyết, đại thành.')])
shot('s52', dai=5.0, **RANG, nv=dict(vl=VLr(bieucam_co=dict(relaxed=0.3))), may=[cam(bo='nguc', goc=25, xa=1.3, fov=32)],
     thoai=[dan(0.3, 'Tiến thêm một bước nữa — là ngưng được viên hàn đan thứ hai. Tới lúc ấy, dù gặp Trúc Cơ hậu kỳ, Vương Lâm cũng dám đấu một trận. Ngay lúc này — Trúc Cơ trung kỳ thường, cậu đã không để vào mắt.')])
DONG = [dict(loai='kim-giao', tam=[DV[0] + 0.35, DC + 1.0, DV[1]], r=0.18, toc=0.6, mau=[0.4, 0.7, 1.0], tu=0, den=2.4), dict(loai='kim-giao', tam=[DV[0] + 0.35, DC + 1.0, DV[1]], r=0.18, toc=0.6, mau=[0.12, 0.3, 0.85], tu=2.4)]
shot('s53', dai=5.0, **RANG, hu=DONG, nv=dict(vl=dict(VLr(), hd=[dict(hd='toa-thien', vi=DV, huong=90, cao=DC, p=dict(handR=[-0.05, 1.0, 0.35], fingR='palm', handL=[0.05, 1.0, 0.35], fingL='palm'))])), cham=[[0, 5, 0.6]], may=[cam(bo='tayP', goc=-25, xa=0.7, fov=32)],
     thoai=[dan(1.2, 'Cậu không biết — linh lực lúc này, cách cực cảnh — lại gần thêm!')])
# ĐOẠN G — QUAN TÀI GIÁNG
shot('s54', dai=4.0, **TTm('dem', cot8=-3, quan_troi=-0.2), hu=[dict(loai='may-den', vi=[10, 40, -16], r=40, tu=0)], nv=dict(vl=VLr()), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[-30, 6, 4], nhin=[10, 30, -16], fov=62)], hk=dict(loc='brightness(0.7) saturate(0.6)', va=[[0.6, 0.1]]), am=dict(sfx=[['gio-manh', 0.2, 0.6, 3.6], ['trong', 1.6, 0.5]]))
shot('s55', dai=5.0, **TTm('dem', cot8=-3, quan_troi=-0.6), hu=[dict(loai='may-den', vi=[10, 40, -16], r=40, tu=-3)], nv={}, cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-24, 8, 6], nhin=[20, 36, -22], fov=58, den=dict(nhin=[20, 40, -22]))], hk=dict(loc='brightness(0.7) saturate(0.6)'))
Q_TREN = [20, -22]; Q_C = 34 + 1.8
shot('s56', dai=4.0, **TTm('dem', cot8=-3, quan_troi=-9), hu=[dict(loai='suong-den', nv='tk', tu=-3, an=-3, tan=0.6)], nv=dict(tk=dict(ma=TK, hd=[dung(Q_TREN, -120, 'sau', cao=Q_C)], mau=[0.6, 0.55, 0.65])), cham=[[0, 4, 0.5]], may=[cam('tk', bo='nguc', goc=-30, xa=2.4, cao=-0.6, fov=38)], hk=dict(loc='brightness(0.75) saturate(0.6)'))
shot('s57', dai=4.0, **TTm('dem', cot8=-3, quan_troi=-9), nv=dict(tk=dict(ma=TK, hd=[dung(Q_TREN, -120, 'sau', cao=Q_C)]), qn=QNd7(dung(QNc, 110))), may=[dict(t=0, vi=[-26, 1.4, -8], nhin=[16, 30, -20], fov=62)], hk=dict(loc='brightness(0.75) saturate(0.6)'),
     thoai=[noi('tk', 'tk', 0.4, 'Ngươi nói — nguyên anh của chủ nhân, trốn trong pho tượng này?')])
shot('s58', dai=3.0, **TTm('dem', cot8=-3, quan_troi=-9), nv=dict(qn=QNd7(dung(QNc, 110), khong_chop=True, bieucam=[[0.3, dict(surprised=1, angry=0.6)]], nhin=[[0, [16, 30, -20]]])), may=[cam('qn', goc=-30, xa=0.75, fov=26)], hk=dict(loc='brightness(0.75) saturate(0.6)', va=[[0.3, 0.15]], fade_ra=0.5),
     chu=[dict(text='Tập sau: Ngô Vũ', kieu='giua', tu=1.6, den=3.0)])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-45', tieu_de='Tiên Nghịch — Tập 45: Kình', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
