# Sinh shot Tập 51 "Ngọc giản hồn phách" (Chương 101–102) theo kich-ban/tap-51.md. Chạy: python shot/tap-51/_viet.py
# Bối cảnh: 'hang-thi-am' (bang: tu luyện thất · sau: chỗ bế quan Dạ Tự Tại · duong · nam-cot: hang Mộc Nhũng · dong36 — mới: 16 cột cầu lửa lam r=10) · 'thong-thien' không mây (bình nguyên) · 'man-hoang' song (Quyết Minh cốc) · 'cho-huyen' (trấn biên thuỳ phía bắc).
# Luật an toàn: thi khôi nuốt chủ = khí trắng rút khỏi người + bóng + tiếng; không máu thịt, không cận vết thương.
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
def dtt(at, text, **k): return noi('dtt2', 'dt', at, text, **k)
VLA, MN, DTT, DT, DTR, TKL, TNAH, DHN, KM, QN = 'vuong-lam-27t-ao-den', 'moc-nhung', 'da-tu-tai', 'de-tu-thi-am', 'do-tran', 'thi-khoi-long-den', 'thanh-nien-ao-hoa', 'dang-hoa-nguyen', 'khai-minh', 'lam-phu-quai-nhan'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
QUAN = [['quan-tai-nho', 'spine', dict(pos=[0, 0.1, -0.55])]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
MH = dict(loc='sepia(0.55) brightness(0.9) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)
H = lambda kieu, **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu=kieu), **bc))
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd), cam=CHAU_CO), **k)
TOA = lambda p=None, **k: VLd(dict(hd='toa-thien', vi=[0, 0], huong=90, **({'p': p} if p else {})), **k)
VKV = [0.75, 1.2, 0]
VK = lambda **k: dict({'loai': 'vat', 'ten': 'vo-kiem', 'vi': VKV, 'rot': [0, 0, 1.5708], 'co': 1.1}, **k)
NAM_CANH = dict(loai='phap-tran', vi=VKV, co=0.32, mau='lam', tu=-3, dung=[1, 0], xoay=0.3, sang=0.35)
LUA_LAM = lambda tu=0.6: [dict(loai='quang-do', vi=VKV, r=0.35, tu=tu, mau=[0.3, 0.55, 1.0]), dict(loai='hat-linh', tam=VKV, r=0.3, cao=0.5, n=50, mau='lam', tu=tu), dict(loai='khoi', vi=[VKV[0], 0.2, 0], cao=0.6, n=10, co=0.4, a=0.35, mau=[0.9, 0.95, 1.0], tu=tu)]
CAN_VK = dict(t=0, vi=[VKV[0] + 0.9, VKV[1] + 0.3, VKV[2] + 1.1], nhin=VKV, fov=36)

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **H('bang', dong=-3), hu=[VK(), NAM_CANH, dict(loai='phun-khi', tu_vi=[0.35, 1.5, 0], den_vi=VKV, tu=0, mau=[0.3, 0.7, 1.0], day=0.01)], nv=dict(vl=TOA(mau=[0.82, 0.84, 0.88])), may=[dict(CAN_VK)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Bị giam trong Thi Âm Tông, Vương Lâm nhả hàn đan để tế luyện lại chiếc vỏ kiếm.')])
shot('s02', dai=2.6, **H('dong36'), may=[dict(t=0, vi=[0, 3, 12], nhin=[0, 3, 0], fov=50)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 51: Ngọc giản hồn phách', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — HÀN HOẢ
BG = H('bang', dong=-3)
shot('s03', dai=4.0, **BG, hu=[VK(), NAM_CANH, dict(loai='phun-khi', nv='vl', den_vi=VKV, tu=0.4, den=1.2, mau=[0.4, 0.7, 1.0], day=0.03)] + LUA_LAM(1.2), nv=dict(vl=TOA(bieucam_co=dict(angry=0.4))), cham=[[0.6, 3.0, 0.5]], may=[dict(CAN_VK)])
shot('s04', dai=5.0, **BG, hu=[VK(), NAM_CANH] + LUA_LAM(-3) + [dict(loai='suong-gia', nv='vl', tu=0.6)], nv=dict(vl=TOA(dict(handR=[-0.1, 1.25, 0.45], fingR='chi'), mau=[0.78, 0.86, 1.0])), may=[dict(t=0, vi=[1.8, 1.4, 1.5], nhin=[0.4, 1.1, 0], fov=50)],
     thoai=[dan(0.3, 'Gọi là lửa thì không hẳn đúng: ngoài hình dáng ngọn lửa, nó không có chút nhiệt nào; trái lại, lửa lam vừa hiện, xung quanh lạnh hẳn đi, từng đợt hàn lưu tràn tới.')])
shot('s05', dai=6.0, **BG, hu=[VK(), NAM_CANH] + LUA_LAM(-3), nv=dict(vl=TOA(dict(handR=[-0.1, 1.25, 0.45], fingR='chi'), khong_chop=True, mau=[0.78, 0.86, 1.0], bieucam_co=dict(angry=0.4))), may=[cam(goc=-30, xa=0.75, fov=28)], chu=[dict(text='Hàn hoả', kieu='goc', tu=1.0, den=4.6)],
     thoai=[dan(0.3, 'Hàn hoả — là Vương Lâm mô phỏng đan hoả của tu sĩ Kết Đan mà tự thử. Không có ai để bàn bạc, nên cậu cực kỳ cẩn thận. Cậu đã suy tính rất lâu — cho rằng về lý, hàn hoả của mình hẳn tế luyện được vũ khí.')])
# ĐOẠN C — DẠ TỰ TẠI VỀ
shot('s06', dai=4.0, boicanh='thong-thien', gio='chieu', bc={}, hu=[dict(loai='vet-sang', a=[-80, 60, -60], b=[0, 0.5, 20], tu=0.2, den=1.4, mau='lam'), dict(loai='bui-no', vi=[0, 0.2, 20], tu=1.4, co=1.4)], nv=dict(dt=dict(ma=DTT, hd=[bay([[0.2, -80, 60, -60], [1.4, 0, 0, 20]]), dung([0, 20], 0, t0=1.4), dict(hd='dung', vi=[200, 200], huong=0, t0=2.4)])),
     cham=[[0.6, 2.4, 0.5]], may=[dict(t=0, vi=[10, 3, 34], nhin=[0, 2, 20], fov=56)], hk=dict(va=[[1.4, 0.15], [2.4, 0.1]]), chu=[dict(text='ba ngày sau', kieu='goc', tu=0.2, den=3.6)])
SAU = H('sau')
QN_GOC = dict(ma=QN, hd=[dung([-1.8, -0.2], 40)], cam=[['bua-vang', 'upperChest', dict(pos=[(i - 4) * 0.045, 0.05 - abs(i - 4) * 0.02, 0.13])] for i in range(9)], bieucam_co=dict(blink=0.6, relaxed=0.8))
DTg = lambda *hd, **k: dict(dict(ma=DTT, hd=list(hd) or [dict(hd='toa-thien', vi=[0, -1], huong=0, cao=0.55)]), **k)
shot('s07', dai=6.0, **SAU, hu=[dict(loai='loe-diem', vi=[0, 1.2, -0.6], tu=0.2, mau='lam2', co=0.5)], nv=dict(dt=DTg(dict(hd='dung', vi=[200, 200], huong=0), dung([0, 0.4], 180, t0=0.3), bieucam_co=dict(angry=0.3, sad=0.3)), qn=QN_GOC), may=[cam('dt', goc=-25, xa=0.8, fov=28)],
     thoai=[dan(0.6, 'Dọc đường, lão lặng tính được mất của lần liên thủ với ba phái ma đạo kia. Trăm năm trước — lần tranh tư cách vực ngoại — ma đạo thắng. Nhưng lần này, chính đạo vì có Phác Nam Tử mà thêm một Huyền Đạo Tông — thêm không ít biến số; cuối cùng ai thắng ai thua — chưa biết được.')])
DT_D = lambda *extra, **k: DTg(dung([0, 0.4], 180), *extra, **k)
shot('s08', dai=3.6, **SAU, nv=dict(dt=DT_D(tt([0, 0.4], 180, t0=0.3, handR=[-0.05, 1.68, 0.12], fingR='chi'), bieucam_co=dict(angry=0.5, sad=0.3)), qn=QN_GOC), may=[cam('dt', goc=20, xa=0.75, fov=28)], thoai=[dtt(0.6, 'Phác Nam Tử kia — ngươi có chắc giết được không?')])
shot('s09', dai=7.0, **SAU, nv=dict(dt=DT_D(bieucam_co=dict(blink=0.5, sad=0.3)), qn=QN_GOC), may=[cam('dt', goc=-20, xa=0.7, fov=26)],
     thoai=[noi('ls', 'dt', 0.3, 'Tiểu bối ấy tuy chỉ Nguyên Anh trung kỳ — nhưng đã tới đỉnh; may mắn thì trăm năm ắt vào hậu kỳ, thành cao thủ tột cùng nước cấp ba. Nếu lão phu đã nuốt xong — đương nhiên chẳng để hắn vào mắt. Còn bây giờ thì…… khó nói — lão phu cũng không muốn chuốc thêm phiền toái.', vong=True)])
NGX = [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])]]
shot('s10', dai=5.0, **SAU, hu=[dict(loai='loe-diem', vi=[0.15, 1.3, 0.85], tu=0.8 + i * 0.3, mau='do', co=0.03) for i in range(8)], nv=dict(dt=dict(DT_D(tt([0, 0.4], 180, t0=0.4, handR=[-0.05, 1.3, 0.35], fingR='cam')), cam=NGX), qn=QN_GOC), may=[cam('dt', bo='tayP', goc=-30, xa=0.6, fov=30)],
     thoai=[dtt(1.6, 'Đệ tử Trúc Cơ từ động bảy mươi bảy tới động chín mươi chín — mau tới động ba mươi sáu tập hợp.', vong=True)])
shot('s11', dai=4.6, **SAU, hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[3.0, 0.2, 1.4, 0.8], [4.0, 6, 2.5, 6]], co=1.0)], nv=dict(dt=dict(DT_D(tt([0, 0.4], 180, t0=0.2, head=[0, 0.5, 0]), tt([0, 0.4], 180, t0=1.8, handR=[-0.05, 1.65, 0.15], fingR='cam'), tt([0, 0.4], 180, t0=2.8, handR=[-0.2, 1.5, 0.6], fingR='palm')), cam=NGX, nhin=[[0.2, 'nv:qn']]), qn=QN_GOC),
     may=[dict(t=0, vi=[1.5, 1.6, 2.6], nhin=[-0.8, 1.2, 0], fov=50)])
# ĐOẠN D — MỘC NHŨNG DẪN
H5 = H('nam-cot')
MNd = lambda *hd, **k: dict(dict(ma=MN, hd=list(hd)), **k)
MN_NGOI = dict(hd='toa-thien', vi=[2, -1], huong=-90, cao=3.2)
shot('s12', dai=4.0, **H5, hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.6, 2.1, 3.9, -0.8], [1.4, 1.6, 4.6, -1]], co=1.0, den=1.6)], nv=dict(mn=MNd(dict(MN_NGOI), dict(MN_NGOI, t0=1.4, p=dict(handR=[-0.05, 1.2, 0.35], fingR='cam')), bieucam=[[0.4, dict(blink=0, surprised=0.5)]], cam=[['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03], tu=1.5)]])),
     cham=[[0.4, 2.6, 0.5]], may=[cam('mn', goc=-30, xa=0.9, fov=30)], hk=dict(va=[[0.4, 0.08]]))
shot('s13', dai=5.0, **H5, nv=dict(mn=MNd(MN_NGOI, bieucam_co=dict(sad=0.4, happy=0.2))), may=[cam('mn', goc=20, xa=0.8, fov=28)], thoai=[noi('mn', 'mn', 0.4, 'May mà ba năm trước ta đột phá Trúc Cơ sơ kỳ — từ động tám mươi bảy nhảy lên động bảy mươi hai. Không thì lần này…… e là mất mạng.')])
KHOI_NG = [dict(loai='khoi', vi=[1.4, 4.4, -1], cao=0.6, n=10, co=0.2, a=0.5, mau=[0.3, 0.9, 0.6], den=1.4), dict(loai='vat-bay', ten='ngoc-gian', duong=[[1.4, 1.4, 4.4, -1], [1.9, 1.8, 4.3, -0.9]], co=1.0, den=2.0)]
shot('s14', dai=4.0, **H5, hu=KHOI_NG, nv=dict(mn=MNd(MN_NGOI, dict(MN_NGOI, t0=2.0, p=dict(handR=[-0.05, 1.2, 0.35], fingR='cam')), dung([2, -1], -90, cao=3.2, t0=3.0), bay([[3.2, 2, 3.2, -1], [4.0, -6, 1.2, -7]], t0=3.2), bieucam=[[2.4, dict(happy=0.4, angry=0.4)]], cam=[['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03], tu=2.0)]])),
     cham=[[0.6, 3.0, 0.5]], may=[cam('mn', goc=-35, xa=1.0, fov=30)])
BGN = H('bang', dong=-3, mo=3.4)
shot('s15', dai=5.0, **H('duong'), nv=dict(mn=MNd(dung([1.8, 0], 90), tt([1.8, 0], 90, t0=0.4, handR=[-0.05, 1.2, 0.5], fingR='palm'), dung([1.8, 0], 90, t0=1.6), bieucam_co=dict(happy=0.3))), may=[cam('mn', goc=-40, xa=1.0, fov=30)], hk=dict(va=[[0.6, 0.05], [0.9, 0.05]]),
     thoai=[noi('mn', 'mn', 1.8, 'Sư tổ — lão tổ triệu tập đệ tử Trúc Cơ tới động ba mươi sáu. Tôi tới dẫn đường cho ngài.', to=1.05)])
shot('s16', dai=6.0, **H('duong'), nv=dict(mn=MNd(dung([1.8, 0], 90), bieucam=[[0.4, dict(angry=0.3)], [3.0, dict(happy=0.3, angry=0.4)]])), may=[cam('mn', goc=25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Qua truyền âm lão tổ vừa gửi, Mộc Nhũng biết Vương Lâm không được ưa. Lại thêm trước đó lão tổ rời đi còn dặn riêng mấy đệ tử Trúc Cơ — cả lão — canh giữ các lối quanh đây; đủ thấy Vương Lâm thật ra chẳng khác gì tù nhân. Nhưng Mộc Nhũng tâm cơ thâm trầm — tất nhiên không để lộ ra lời.')])
shot('s17', dai=4.0, **BGN, nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=90), dung([0.6, 0], 90, t0=0.6), di([0.6, 0], [2.8, 0], 1.2, 3.4), mau=[0.88, 0.9, 0.94], bieucam_co=dict(sad=0.5, blink=0.4))), may=[dict(t=0, vi=[-1.6, 1.5, 1.5], nhin=[2.4, 1.2, 0], fov=54)], hk=dict(va=[[0.3, 0.08]]), am=dict(sfx=[['go-duc', 0.2, 0.5, 1.2]]),
     thoai=[noi('mn', None, 3.0, 'Sư tổ — ngài sao thế này?', to=0.9)])
HAI_D = lambda **k: dict(dict(mn=MNd(dung([2.4, 0], -90), bieucam_co=dict(happy=0.3)), vl=VLd(dung([0.6, 0.2], 90), mau=[0.88, 0.9, 0.94])), **k)
NG_LT = [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])]]
shot('s18', dai=4.0, **H('duong'), nv=HAI_D(vl=VLd(dung([0.6, 0.2], 90), tt([0.6, 0.2], 90, t0=0.4, handR=[-0.05, 1.25, 0.45], fingR='cam'), cam=CHAU_CO + NG_LT, mau=[0.88, 0.9, 0.94], bieucam_co=dict(sad=0.3))), may=[cam(goc=-30, xa=0.8, fov=28)],
     thoai=[vl4(0.6, 'Động ba mươi sáu ở đâu? Còn nhờ Mộc huynh dẫn đường một chút.')])
shot('s19', dai=5.0, **H('duong'), nv=HAI_D(mn=MNd(dung([2.4, 0], -90), dung([2.4, 0], 90, t0=0.6, tu_huong=-90, xoay=0.4), di([2.4, 0], [8, 0], 1.2, 5.0)), vl=VLd(dung([0.6, 0.2], 90), di([0.6, 0.2], [5, 0.2], 2.4, 5.0), khong_chop=True, bieucam=[[0.8, dict(angry=0.6, happy=0.2)]])), may=[cam(goc=-35, xa=0.75, fov=28)],
     thoai=[dan(1.4, 'Mấy ngày tế luyện — vỏ kiếm tuy chưa luyện hoá hẳn, nhưng đã từ ba phần năm sâu thêm tới bốn phần năm; uy lực phi kiếm tăng lên không ít.')])
shot('s19b', dai=1.6, **BG, hu=[VK(), NAM_CANH, dict(loai='loe-diem', vi=[VKV[0] - 0.2, VKV[1], 0], tu=0.3, mau='lam2', co=0.08), dict(loai='loe-diem', vi=[VKV[0] + 0.05, VKV[1], 0], tu=0.9, mau='lam2', co=0.1)], nv={}, may=[dict(CAN_VK)], hk=MH, chu=[dict(text='3/5 → 4/5', kieu='goc', tu=0.3, den=1.5)])
# ĐOẠN E — ĐỘNG 36 (hàng người dọc trục x ở z = 2, VL phải hàng)
D36 = lambda **bc: H('dong36', **bc)
HANG = [[-4.5 + i * 0.75, 2.0 + (i % 2) * 0.9] for i in range(14)]
HK = {'h1': [1.9, 2.0], 'h2': [3.1, 2.9], 'dtr': [-4.2, 2.9]}
VL36 = [4.4, 2.6]
NNd = lambda i: dict(ma=DT, hd=[dung(HANG[i], 180)], cam=QUAN, bieucam_co=dict(blink=0.4, relaxed=0.9))
DOAN = lambda **k: dict(dict({f'n{i}': NNd(i) for i in range(14)}, h1=dict(ma='ma-truong-lao', hd=[dung(HK['h1'], 180)], cam=QUAN), h2=dict(ma='trung-nien-mat-lanh', hd=[dung(HK['h2'], 180)], cam=QUAN), dtr=dict(ma=DTR, hd=[dung(HK['dtr'], 180)], cam=QUAN), vl=VLd(dung(VL36, 180))), **k)
shot('s20', dai=5.0, **D36(), nv=dict(vl=VLd(di([14, 6], [VL36[0], VL36[1]], 0, 3.0), dung(VL36, 180, t0=3.0)), mn=MNd(di([13, 5], [6, 4], 0, 3.0), dung([6, 4], 180, t0=3.0))), may=[dict(t=0, vi=[9, 5, 12], nhin=[0, 3, 0], fov=62, den=dict(vi=[10.5, 6, 14]))])
shot('s21', dai=5.0, **D36(), nv=DOAN(), may=[dict(t=0, vi=[-6, 2.2, -2.5], nhin=[-2, 1.4, 2], fov=52, den=dict(vi=[5, 2.2, -2.5], nhin=[2, 1.4, 2]))])
shot('s22', dai=3.6, **D36(), nv=dict(DOAN(), mn=MNd(dung([6, 4], 180), dung([6, 4], 60, t0=1.6, tu_huong=180, xoay=0.4), di([6, 4], [13, 7], 2.0, 3.6), nhin=[[0, [0, 1.4, 2]]], bieucam_co=dict(sad=0.4))), may=[cam('mn', goc=-30, xa=0.8, fov=28)])
shot('s23', dai=6.0, **D36(), nv=DOAN(vl=VLd(dung(VL36, 180), nhin=[[0.6, [0, 1.5, 2]], [2.6, [-3, 1.5, 2.2]]], khong_chop=True, bieucam_co=dict(angry=0.3, surprised=0.3))), may=[cam(goc=-40, xa=0.8, fov=28)],
     thoai=[dan(0.4, 'Phần lớn ở đây rõ ràng vừa vào Trúc Cơ. Và kỳ lạ là — đa số thần thái đờ đẫn, không chút linh tính.')])
shot('s24', dai=5.0, **D36(), nv=DOAN(), may=[dict(t=0, vi=[2.4, 1.7, -0.9], nhin=[2.3, 1.5, 2.4], fov=50)],
     thoai=[dan(0.3, 'Tu sĩ Trúc Cơ trung kỳ — không có một ai. Nhưng Trúc Cơ hậu kỳ — có ba người. Ba người này khác hẳn những kẻ khác — như người sống đứng giữa người chết.')])
DTK = lambda *hd, **k: dict(dict(ma=DTT, hd=list(hd) or [dung([0, -2], 0, 'sau', cao=3.6)]), **k)
shot('s25', dai=4.0, **D36(toi=0.6), nv=dict(DOAN(), dt=dict(DTK(), hon=[0.5, 0.8, 0.7], hon_mo=0.7)), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[0, 2.4, -5.5], nhin=[0, 2.6, 2], fov=62)], hk=dict(va=[[0.6, 0.12]]))
S[-1]['nv'].update({f'n{i}': dict(NNd(i), bieucam=[[1.0, dict(happy=0.5, surprised=0.4)]]) for i in range(0, 14, 2)})
D36T = D36(toi=-3)
shot('s26', dai=8.0, **D36T, nv=dict(DOAN(), dt=DTK(nhin=[[0, [0, 1.5, 2]], [5.0, 'nv:vl'], [6.0, 'nv:dtr']])), may=[cam('dt', bo='nguc', goc=-20, xa=1.6, cao=-0.4, fov=34)],
     thoai=[dtt(0.3, 'Vực ngoại chiến trường trăm năm một lần sắp mở. Để giành tư cách vào — phải tranh với chính đạo. Lần tranh này theo lệ cũ — Kết Đan, Nguyên Anh không được tham gia. Lát nữa các ngươi sẽ được đưa tới chỗ tập hợp của bốn tông ma đạo. Tới đó — mọi hành động của Thi Âm Tông ta, lấy Đỗ Trần làm đầu. Đỗ Trần — ra đây.')])
DTR_RA = [-3.0, 0.6]
shot('s27', dai=4.6, **D36T, nv=dict(DOAN(dtr=dict(ma=DTR, hd=[dung(HK['dtr'], 180), di(HK['dtr'], DTR_RA, 0.4, 2.0), dung(DTR_RA, 160, t0=2.0)], cam=QUAN)), dt=DTK()), may=[cam('dtr', goc=-30, xa=1.2, fov=32)], chu=[dict(text='Đỗ Trần — Trúc Cơ hậu kỳ (giả đan)', kieu='goc', tu=2.0, den=4.4)])
DOAN2 = lambda **k: DOAN(**dict(dict(dtr=dict(ma=DTR, hd=[dung(DTR_RA, 160)], cam=QUAN)), **k))
LB = dict(loai='vat-bay', ten='lenh-bai', duong=[[0.6, 0, 3.6, -1.6], [1.4, DTR_RA[0] + 0.2, 1.3, DTR_RA[1] + 0.3]], co=1.0)
shot('s28', dai=7.0, **D36T, hu=[LB], nv=dict(DOAN2(dtr=dict(ma=DTR, hd=[dung(DTR_RA, 160), tt(DTR_RA, 160, t0=1.3, handR=[-0.05, 1.25, 0.35], fingR='cam')], cam=QUAN + [['lenh-bai', 'rightHand', dict(pos=[0, 0.03, 0.03], tu=1.4)]])), dt=DTK(tt([0, -2], 0, t0=0.3, cao=3.6, handR=[-0.3, 1.3, 0.5], fingR='palm'), dung([0, -2], 0, 'sau', cao=3.6, t0=1.2))),
     may=[dict(t=0, vi=[3, 2.6, -4.5], nhin=[-1, 2.6, 0], fov=56)],
     thoai=[dtt(1.6, 'Đây là lệnh bài vào vực ngoại chiến trường — ngươi giữ cho kỹ. Nhớ lấy: lần tranh đoạt này — mục đích căn bản là cướp lệnh bài của đối phương. Ngoài ra cũng phải cẩn thận ba phái ma đạo kia. Kẻ nào giết được năm địch — được tự do linh hồn.')])
NG3 = [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])], ['ngoc-gian', 'rightHand', dict(pos=[0.03, 0.03, 0.03])], ['ngoc-gian', 'rightHand', dict(pos=[-0.03, 0.03, 0.03])]]
DT_NG = lambda **k: dict(DTK(tt([0, -2], 0, cao=3.6, handR=[-0.1, 1.3, 0.4], fingR='cam'), **k), cam=NG3)
shot('s29', dai=5.0, **D36T, nv=dict(DOAN2(), dt=DT_NG(nhin=[[1.2, 'nv:vl']], bieucam_co=dict(angry=0.3))), may=[cam('dt', goc=-40, xa=0.8, fov=28)], thoai=[dtt(1.4, 'Một tia linh hồn của mọi người ở đây — đều nằm trong những ngọc giản này. Chỉ thiếu một — là ngươi.')])
shot('s30', dai=3.0, **D36T, nv=dict(DOAN2(vl=VLd(dung(VL36, 180), khong_chop=True, nhin=[[0, [0, 5, -2]]], bieucam_co=dict(angry=0.2))), dt=DT_NG()), may=[cam(goc=-30, xa=0.75, fov=28)])
HUYET = [dict(loai='loe-diem', vi=[VL36[0], 1.75, VL36[1] - 0.3], tu=1.0, mau='vang', co=0.15), dict(loai='qua-cau', vi=[VL36[0], 1.75, VL36[1] - 0.35], r=0.025, mau=[1, 0.7, 0.2], tu=2.0, den=9)]
shot('s31', dai=5.0, **D36T, hu=HUYET, nv=dict(DOAN2(vl=VLd(dung(VL36, 180), tt(VL36, 180, t0=1.0, handR=[-0.05, 1.7, 0.1], fingR='palm'), dung(VL36, 180, t0=2.4), bieucam=[[0.6, dict(aa=0.5, angry=0.5)]])), dt=DT_NG()), cham=[[0.6, 4.0, 0.5]], may=[cam(goc=-30, xa=0.8, fov=28)],
     thoai=[dan(2.6, 'Bí pháp rút một tia hồn phách — ngọc giản lam thẫm Dạ Tự Tại đưa cho cậu trước đó ghi rất rõ.')])
shot('s32', dai=3.6, **D36T, hu=[dict(loai='vet-sang', a=[VL36[0], 1.75, VL36[1] - 0.35], b=[0.2, 4.9, -1.6], tu=0.4, den=1.2, mau='vang'), dict(loai='loe-diem', vi=[0.2, 4.9, -1.6], tu=1.0, mau='vang', co=0.3)], nv=dict(DOAN2(vl=VLd(dung(VL36, 180), tt(VL36, 180, t0=0.2, handR=[-0.1, 1.5, 0.6], fingR='chi'))), dt=DT_NG()), cham=[[0.4, 2.0, 0.5]], may=[dict(t=0, vi=[7, 2.4, -3], nhin=[2, 3, 0], fov=58)], hk=dict(va=[[1.0, 0.1]]))
shot('s33', dai=7.0, **D36T, nv=dict(DOAN2(), dt=DT_NG(nhin=[[0, 'nv:vl']], bieucam=[[0, dict(surprised=0.4)], [3.0, dict(angry=0.2)]])), may=[cam('dt', goc=-25, xa=0.7, fov=26)],
     thoai=[dan(0.3, 'Lão không ngờ đối phương dứt khoát thế. Vốn lão đã chuẩn bị — nếu đối phương chống lại, thì giết luôn. Lão đã quyết từ trước: không dùng Vương Lâm làm lô đỉnh hay thi khôi nữa — trong mắt lão, Vương Lâm ngoài công pháp tinh thuần, tư chất không xuất sắc; lô đỉnh, thi khôi lão chuẩn bị — tuỳ tiện lấy một người cũng hơn xa. Cân nhắc xong — lão chọn A Ngốc.')])
CUA_V = [-6, 0.02, -4]
CUA = lambda tu=0, den=None: [dict(loai='phap-tran', vi=[CUA_V[0], 2.2, CUA_V[2]], co=2.2, mau='tim', tu=tu, dung=[1, 0.6], xoay=0.8, **({'den': den} if den else {})), dict(loai='trieu-han', tam=[CUA_V[0], 2.2, CUA_V[2]], r=1.8, toc=2.6, n=200, cao=0.3, co=0.08, mau=[0.1, 0.05, 0.15], tu=tu, **({'den': den} if den else {}))]
shot('s34', dai=4.0, **D36T, hu=CUA(0.8), nv=dict(DOAN2(), dt=DTK(tt([0, -2], 0, t0=0.4, cao=3.6, handR=[-0.5, 1.4, 0.2], fingR='palm'), dung([0, -2], 0, 'sau', cao=3.6, t0=1.6))), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[7, 3, -7], nhin=[-3, 2.2, -1], fov=62)], hk=dict(rung=[[0.6, 0.4]]))
NG_BAY = [dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.4 + i * 0.5, 0, 4.9, -1.6], [1.2 + i * 0.5, *d]], co=1.0) for i, d in enumerate([[DTR_RA[0] + 0.2, 1.3, DTR_RA[1] + 0.3], [HK['h1'][0], 1.3, HK['h1'][1] + 0.3], [HK['h2'][0], 1.3, HK['h2'][1] + 0.3]])]
shot('s35', dai=5.0, **D36T, hu=CUA(-3) + NG_BAY, nv=dict(DOAN2(), dt=DTK()), may=[dict(t=0, vi=[2.6, 2.4, -3.0], nhin=[0.5, 1.6, 2], fov=60)])
shot('s36', dai=4.0, **D36T, hu=CUA(-3), nv=dict(DOAN2(vl=VLd(dung(VL36, 180), nhin=[[0, 'nv:h1']], khong_chop=True, bieucam_co=dict(angry=0.4)))), may=[cam(goc=-50, xa=0.9, fov=30)])
VAO = lambda i, v, t: [dung(v, 180), di(v, [CUA_V[0] + 0.5, CUA_V[2] + 0.5], t, t + 1.6), dict(hd='dung', vi=[200, 200], huong=0, t0=t + 1.6)]
shot('s37', dai=4.0, **D36T, hu=CUA(-3), nv=dict(DOAN2(dtr=dict(ma=DTR, hd=VAO(0, DTR_RA, 0.8), cam=QUAN)), dt=DTK()), may=[dict(t=0, vi=[3, 2.4, -1.5], nhin=[-4, 2, -3], fov=58)], thoai=[dtt(0.2, 'Vào đi. Ta chờ tin tốt của các ngươi.')])
# ĐOẠN F — NHÂN KHÔI
shot('s38', dai=7.0, **D36T, nv=dict(dt=DTK()), may=[dict(t=0, vi=[0, 3, 10], nhin=[0, 4, -2], fov=58)], chu=[dict(text='Nhân khôi', kieu='goc', tu=3.0, den=6.0)],
     thoai=[noi('ls', 'dt', 0.3, 'Dạ Tự Tại — có hơn hai mươi cỗ nhân khôi này, lại thêm máu thịt thằng nhóc kia làm dẫn — nhân khôi hút xong ắt cuồng tính bùng phát, tu vi trong chớp mắt vọt lên giả đan. Tư cách vực ngoại lần này — Thi Âm Tông coi như nắm chắc.', vong=True)])
shot('s39', dai=9.0, **D36T, nv=dict(dt=DTK(bieucam_co=dict(blink=0.4))), may=[cam('dt', goc=-20, xa=0.7, fov=26)],
     thoai=[dtt(0.3, 'Âm hàn chi khí trong người Vương Lâm cực tinh thuần — trên người nó ắt có bí mật. Nếu gặp nó sớm vài năm, có khi ta còn hứng điều tra. Nhưng giờ — ta sống không quá ba tháng; ngày vực ngoại mở là ngày ta bị nuốt trọn — những thứ ấy không còn quan trọng. Đã quyết không chọn nó làm lô đỉnh — thì dứt khoát lấy nó làm dẫn cho nhân khôi, tăng thêm mấy phần tu vi cho nhân khôi.')])
shot('s40', dai=8.0, **D36T, nv=dict(dt=DTK(bieucam_co=dict(angry=0.3))), may=[cam('dt', goc=25, xa=0.75, fov=28)],
     thoai=[dtt(0.3, 'La Sát — ta yêu cầu ngươi đẩy A Ngốc lên Kết Đan. Nó sẽ là lô đỉnh của ta. Còn thi khôi — ta mong sau khi vực ngoại mở, ngươi vào đó chọn giúp ta một cỗ. Đổi lại — ta sẽ đi Khô Mang tùng lâm một chuyến, giúp Tử đại nhân nuốt sư đệ Ngô Vũ.'), noi('ls', 'dt', None, 'Kiệt kiệt kiệt kiệt!', vong=True, to=1.1)])
# ĐOẠN G — QUYẾT MINH CỐC (bãi trống phía bắc; cửa tròn trái)
QM = dict(boicanh='man-hoang', gio='sang-suong', bc=dict(trong=True), dienanh=dict(preset='may-xam'))
CUA2 = [-5, 1.8, -1]
CUA_QM = lambda tu=0, den=None: [dict(loai='phap-tran', vi=CUA2, co=2.0, mau='tim', tu=tu, dung=[1, 0], xoay=0.8, **({'den': den} if den else {}))]
HANG_QM = [[-3 + i * 0.7, 1.2 + (i % 3) * 0.7] for i in range(12)]
GIU = [1.2, 0.2]; VLq = [3.2, 0.9]
DOAN_QM = lambda **k: dict(dict({f'n{i}': NNd(i) for i in range(12)}, h1=dict(ma='ma-truong-lao', hd=[dung(GIU, 180)], cam=QUAN), h2=dict(ma='trung-nien-mat-lanh', hd=[dung([2.0, -0.6], 180)], cam=QUAN), dtr=dict(ma=DTR, hd=[dung([0.4, -0.5], 180)], cam=QUAN), vl=VLd(dung(VLq, -120))), **k)
shot('s41', dai=6.0, **QM, nv={}, may=[dict(t=0, vi=[0, 8, 16], nhin=[0, 1, -6], fov=62, den=dict(vi=[0, 12, 24]))], chu=[dict(text='Quyết Minh cốc', kieu='goc', tu=1.0, den=5.6)],
     thoai=[dan(0.3, 'Quyết Minh cốc — nằm ở phía nam Triệu quốc; trong cốc rất rộng, có cả mấy khu rừng, suối chảy. Là nơi diễn ra trận tranh tư cách vực ngoại trăm năm một lần — quanh năm sương mù bao phủ.')])
shot('s42', dai=4.0, **QM, hu=CUA_QM(0.4), nv={f'n{i}': dict(ma=DT, hd=[dict(hd='dung', vi=[200, 200], huong=0), di([CUA2[0] + 0.4, CUA2[2] + 0.3], HANG_QM[i], 1.0 + i * 0.2, 2.6 + i * 0.2)], cam=QUAN) for i in range(8)}, cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[3, 2.4, 7], nhin=[-3, 1.6, -0.5], fov=60)])
shot('s43', dai=3.0, **QM, hu=CUA_QM(-3, den=1.6) + [dict(loai='hat-linh', tam=CUA2, r=1.8, cao=0.5, n=60, mau='tim2', tu=1.4, den=3.0)], nv=DOAN_QM(), may=[dict(t=0, vi=[4, 2.4, 7], nhin=[-2, 1.6, -0.5], fov=60)])
BOP = lambda v, h: dict(ma='ma-truong-lao', hd=[dung(v, h), tt(v, h, t0=1.0, handR=[-0.1, 1.2, 0.4], fingR='fist')], cam=QUAN + [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])]])
QMC = dict(QM, bc=dict(trong=True))
shot('s44', dai=4.0, **QMC, hu=CUA_QM(-3, den=-2), nv=DOAN_QM(h1=BOP(GIU, 180), h2=dict(BOP([2.0, -0.6], 180), ma='trung-nien-mat-lanh'), dtr=dict(BOP([0.4, -0.5], 180), ma=DTR)), may=[dict(t=0, vi=[1.2, 1.6, -3], nhin=[1.2, 1.3, 0], fov=50)])
# ĐOẠN H — CƯỚP HỒN
PK = lambda duong, **k: dict({'loai': 'phi-kiem-la', 'duong': duong, 'mau': [[0, 'luc']], 'co': 0.7}, **k)
shot('s45', dai=3.0, **QMC, hu=[PK([[0.6, VLq[0] - 0.1, 1.45, VLq[1] - 0.1], [1.4, GIU[0] + 0.6, 1.4, GIU[1] + 0.3]]), dict(loai='loe-diem', vi=[VLq[0] - 0.1, 1.45, VLq[1] - 0.1], tu=0.6, mau='luc', co=0.2)], nv=DOAN_QM(vl=VLd(dung(VLq, -120), nhin=[[0, 'nv:h1']], bieucam=[[0.4, dict(aa=0.6, angry=0.6)]])), cham=[[0.2, 2.0, 0.5]], may=[cam(goc=-30, xa=0.8, fov=28)])
BANG = [dict(loai='suong', vi=[VLq[0] - 1 - i * 0.6, 0.3, VLq[1] - 0.5 - i * 0.3], tu=0.6 + i * 0.2) for i in range(5)] + [dict(loai='suong-gia', nv=f'n{j}', tu=1.2) for j in (10, 11)] + [PK([[0, GIU[0] + 0.6, 1.4, GIU[1] + 0.3], [4, GIU[0] + 0.6, 1.4, GIU[1] + 0.3]])]
shot('s46', dai=5.0, **QMC, hu=BANG, nv=DOAN_QM(), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[5, 1.3, -2.6], nhin=[1, 0.8, 0.6], fov=58)],
     thoai=[dan(0.4, 'Phi kiếm huyết luyện tính mạng tương tu với Vương Lâm — sau khi linh lực cậu biến dị nhờ Hoàng Tuyền Thăng Khiếu Quyết, nó cũng đổi theo: một chút ý nghĩa "cực" — bất giác hiện trên thân kiếm.')])
GIU2 = [GIU[0] - 0.8, GIU[1] - 0.4]
shot('s47', dai=3.6, **QMC, hu=[PK([[0, GIU[0] + 0.6, 1.4, GIU[1] + 0.3]])], nv=DOAN_QM(h1=dict(ma='ma-truong-lao', hd=[dung(GIU, 180), dict(hd='bi-day', vi=GIU, huong=60, den=GIU2, bay=0.6, t0=0.6), dung(GIU2, 60, t0=1.4)], cam=QUAN + [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])]], bieucam=[[0.4, dict(surprised=1)]])), may=[cam('h1', goc=-30, xa=0.9, fov=30)])
shot('s48', dai=4.0, **QMC, hu=[PK([[0, GIU[0] + 0.6, 1.4, GIU[1] + 0.3], [0.8, GIU[0] + 0.6, 1.4, GIU[1] + 0.3], [0.81, GIU2[0] + 0.5, 1.45, GIU2[1] + 0.3], [1.0, GIU2[0] - 0.6, 1.45, GIU2[1] - 0.2]], run=[[0.6, 0.8]]), dict(loai='loe-diem', vi=[GIU2[0] + 0.5, 1.45, GIU2[1] + 0.3], tu=0.8, mau='luc', co=0.3)],
     nv=DOAN_QM(h1=dict(ma='ma-truong-lao', hd=[dung(GIU2, 60), tt(GIU2, 60, t0=0.3, handR=[-0.3, 1.3, 0.4], fingR='palm'), dict(hd='nga', vi=GIU2, huong=60, t0=1.4)], cam=QUAN + [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])]], bieucam=[[1.0, dict(surprised=1, aa=0.8)]])), cham=[[0.4, 3.0, 0.5]],
     may=[dict(t=0, vi=[GIU2[0] + 2.4, 1.6, GIU2[1] + 2.6], nhin=[GIU2[0], 1.2, GIU2[1]], fov=44)], hk=dict(va=[[0.8, 0.15]]))
NGA = dict(ma='ma-truong-lao', hd=[dict(hd='nga', vi=GIU2, huong=60, day=99)], cam=QUAN)
shot('s49', dai=3.0, **QMC, hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.6, GIU2[0] + 0.3, 0.2, GIU2[1]], [1.2, VLq[0] - 0.3, 1.5, VLq[1] - 0.2]], co=1.0, den=1.3), dict(loai='ban-tay-khi', nv='vl', dich='h1', tu=0.3, chop=0.6, tan=1.2, lon=0.6)],
     nv=DOAN_QM(h1=NGA, vl=VLd(dung(VLq, -120), tt(VLq, -120, t0=0.3, handR=[-0.3, 1.3, 0.6], fingR='palm'), tt(VLq, -120, t0=1.2, handR=[0.05, 1.1, 0.2], fingR='cam'))), cham=[[0.4, 2.0, 0.5]], may=[dict(t=0, vi=[VLq[0] + 1.2, 1.6, VLq[1] + 2], nhin=[VLq[0] - 0.8, 1.1, VLq[1] - 0.4], fov=52)],
     thoai=[dan(1.4, 'Tất cả diễn ra quá nhanh — nói là chớp lửa đá cũng không quá.')])
KHOI_HONG = [dict(loai='man-sang', vi=[1.2, 0, -0.6], r=9, tu=0.8, mau=0xf0a0c0), dict(loai='hat-linh', tam=[1.2, 1, -0.6], r=5, cao=1.6, n=120, mau='do2', tu=0.8)]
shot('s50', dai=4.6, **QMC, hu=KHOI_HONG + [dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.6, 2.0, 1.3, -0.4], [0.7, 2.0, 1.3, -0.4]], co=1.0, den=0.7), dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.6, 0.4, 1.3, -0.3], [0.7, 0.4, 1.3, -0.3]], co=1.0, den=0.7)],
     nv=DOAN_QM(h1=NGA, h2=dict(BOP([2.0, -0.6], 180), ma='trung-nien-mat-lanh'), dtr=dict(BOP([0.4, -0.5], 180), ma=DTR)), cham=[[0.4, 3.6, 0.5]], may=[dict(t=0, vi=[6, 3, -4], nhin=[0.5, 1, 0.4], fov=62)], hk=dict(va=[[0.7, 0.12], [0.9, 0.12]]))
shot('s51', dai=4.0, **QMC, hu=CUA_QM(-3, den=2.2) + [dict(loai='hat-linh', tam=CUA2, r=1.8, cao=0.5, n=60, mau='tim2', tu=1.8, den=3.4)], nv=DOAN_QM(h1=NGA, h2=dict(ma='trung-nien-mat-lanh', hd=[bay([[0, 2.0, 0, -0.6], [1.6, CUA2[0] + 0.3, 1, CUA2[2]]]), dict(hd='dung', vi=[200, 200], huong=0, t0=1.7)], cam=QUAN), dtr=dict(ma=DTR, hd=[bay([[0.1, 0.4, 0, -0.5], [1.7, CUA2[0] + 0.3, 1, CUA2[2]]]), dict(hd='dung', vi=[200, 200], huong=0, t0=1.8)], cam=QUAN),
     vl=VLd(dung(VLq, -120), di(VLq, [7, 3.5], 2.2, 4.0))), may=[dict(t=0, vi=[5, 2.2, 7], nhin=[-2, 1.4, -0.6], fov=60)])
# ĐOẠN I — THI KHÔI NUỐT CHỦ (xa, không cận vết thương)
VL_XA = [7, 3.5]
DINH = lambda **k: dict(dict({f'n{i}': dict(NNd(i), bieucam_co=dict(blink=0.2, relaxed=1)) for i in range(12)}, h1=NGA, vl=VLd(dung(VL_XA, -120))), **k)
CAO = [dict(loai='hat-linh', tam=[HANG_QM[i][0], 1.2, HANG_QM[i][1] - 0.55], r=0.25, cao=0.6, n=10, mau='xam', tu=0.4 + i * 0.1) for i in range(12)]
shot('s52', dai=5.0, **QMC, hu=CAO, nv=DINH(), may=[dict(t=0, vi=[-1, 1.6, -2.4], nhin=[-0.6, 1.3, 1.6], fov=56)], am=dict(sfx=[['go', 0.4 + i * 0.35, 0.25] for i in range(12)]))
shot('s53', dai=3.0, **QMC, nv=DINH(), may=[dict(t=0, vi=[-1.6, 1.7, -0.6], nhin=[-1.2, 1.5, 1.6], fov=46)])
TKd = lambda i, *hd, **k: dict(dict(ma=TKL, hd=list(hd)), **k)
N0 = HANG_QM[0]
shot('s54', dai=4.0, **QMC, hu=[dict(loai='bui-no', vi=[N0[0], 1.2, N0[1] - 0.6], tu=1.0, co=0.6), dict(loai='va-cham', vi=[N0[0], 1.2, N0[1] - 0.6], tu=1.0, co=0.4)], nv=DINH(k0=TKd(0, dict(hd='dung', vi=[200, 200], huong=0), tt([N0[0] - 0.2, N0[1] - 0.8], 0, t0=1.0, handR=[-0.2, 1.4, 0.4], handL=[0.2, 1.4, 0.4], fingR='fist', fingL='fist'), bieucam_co=dict(angry=1))),
     cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[N0[0] + 1.4, 1.5, N0[1] - 2.2], nhin=[N0[0], 1.3, N0[1] - 0.6], fov=44)], hk=dict(va=[[1.0, 0.15]]), am=dict(sfx=[['no', 1.0, 0.4], ['gam', 1.6, 0.4]]))
TK0 = [N0[0] - 0.2, N0[1] - 0.8]
shot('s55', dai=5.0, **QMC, nv=DINH(k0=TKd(0, dung(TK0, 0), tt(TK0, 0, t0=1.0, head=[0, 0.5, 0]), tt(TK0, 0, t0=2.2, head=[0, -0.3, 0]), dung(TK0, 20, t0=3.0), nhin=[[3.0, 'nv:n0']], bieucam_co=dict(angry=0.8), mau=[0.5, 0.55, 0.5])), cham=[[0.6, 3.6, 0.5]], may=[cam('k0', goc=-25, xa=1.1, fov=32)], am=dict(sfx=[['gam', 0.4, 0.3]]))
S[-1]['hu'] = [dict(loai='loe-diem', vi=[TK0[0] + 0.05, 1.65, TK0[1] + 0.1], tu=0.6, mau='luc', co=0.05)]
HUT = lambda a, b, tu=0.6: [dict(loai='phun-khi', tu_vi=[a[0], 1.3, a[1]], den_vi=[b[0], 1.5, b[1]], tu=tu, den=tu + 3.2, mau=[0.95, 0.95, 0.95], day=0.03, xoan=0.5)]
shot('s56', dai=5.0, **QMC, hu=HUT(N0, TK0), nv=DINH(k0=TKd(0, dung(TK0, 20), di(TK0, [N0[0], N0[1] - 0.45], 0.2, 0.6), tt([N0[0], N0[1] - 0.45], 0, t0=0.6, handR=[-0.2, 1.4, 0.35], handL=[0.2, 1.4, 0.35], fingR='palm', fingL='palm', spine=[0.2, 0, 0]), mau=[0.55, 0.6, 0.55]), n0=dict(NNd(0), mau=[0.75, 0.75, 0.75], bieucam_co=dict(aa=0.6, sad=1))),
     cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[N0[0] - 2.2, 1.6, N0[1] - 2.6], nhin=[N0[0], 1.3, N0[1] - 0.4], fov=46)])
shot('s57', dai=4.0, **QMC, hu=[dict(loai='qua-cau', duong=[[1.6, N0[0], 1.0, N0[1]], [2.4, N0[0], 1.6, N0[1] - 0.4]], r=0.05, mau=[1, 0.85, 0.3], den=2.5)], nv=DINH(k0=TKd(0, tt([N0[0], N0[1] - 0.45], 0, handR=[-0.2, 1.4, 0.35], handL=[0.2, 1.4, 0.35], fingR='palm', fingL='palm'), tt([N0[0], N0[1] - 0.45], 0, t0=2.2, handR=[-0.05, 1.6, 0.15], fingR='cam'), mau=[0.7, 0.72, 0.7]), n0=dict(NNd(0), hd=[dict(hd='nga', vi=N0, huong=180, t0=1.4)], mau=[0.6, 0.6, 0.6])),
     cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[N0[0] - 2.8, 1.5, N0[1] - 3.0], nhin=[N0[0], 1.0, N0[1] - 0.3], fov=48)])
shot('s58', dai=4.0, **QMC, hu=[dict(loai='khoi', vi=[N0[0], 1.0, N0[1] - 0.45], cao=2, n=14, co=0.35, a=0.45, mau=[0.3, 0.3, 0.3], tu=0.4, den=2.4)], nv=DINH(k0=TKd(0, dung([N0[0], N0[1] - 0.45], 0), dict(hd='dung', vi=[200, 200], huong=0, t0=1.6)), n0=dict(NNd(0), hd=[dict(hd='dung', vi=[200, 200], huong=0), dung([N0[0], N0[1] - 0.45], 0, t0=1.6)], bieucam_co=dict(angry=0.6, happy=0.3))), cham=[[0.6, 3.0, 0.5]],
     may=[cam('k0', goc=-30, xa=1.2, fov=32)])
S[-1]['may'] = [dict(t=0, vi=[N0[0] + 1.2, 1.6, N0[1] - 2.4], nhin=[N0[0], 1.3, N0[1] - 0.45], fov=40)]
VO = [dict(loai='bui-no', vi=[HANG_QM[i][0], 1.2, HANG_QM[i][1] - 0.6], tu=0.3 + i * 0.35, co=0.5) for i in range(1, 11)]
TK_RA = {f'k{i}': TKd(i, dict(hd='dung', vi=[200, 200], huong=0), bay([[0.3 + i * 0.35, HANG_QM[i][0], 0, HANG_QM[i][1] - 0.7], [0.8 + i * 0.35, HANG_QM[i][0], 0.6, HANG_QM[i][1] - 0.3], [1.0 + i * 0.35, HANG_QM[i][0], 0, HANG_QM[i][1] - 0.4]], t0=0.3 + i * 0.35), mau=[0.5, 0.55, 0.5]) for i in range(1, 8)}
shot('s59', dai=4.0, **QMC, hu=VO, nv=dict(DINH(), **TK_RA), may=[dict(t=0, vi=[0, 3, -3.5], nhin=[-0.6, 1, 1.2], fov=62)], hk=dict(va=[[0.3 + i * 0.35, 0.06] for i in range(1, 11)]), am=dict(sfx=[['no', 0.3 + i * 0.35, 0.3] for i in range(1, 11)]))
NGO = {f'k{i}': TKd(i, dung([HANG_QM[i][0] + 0.4, HANG_QM[i][1] - 0.9], (i * 50) % 360), nhin=[[0, [i - 5, 1.5, -3]], [1.6, [5 - i, 1.5, 4]]], mau=[0.5, 0.55, 0.5]) for i in (8, 9, 10)}
shot('s60', dai=3.6, **QMC, nv=dict(DINH(), **NGO), may=[dict(t=0, vi=[HANG_QM[9][0] + 2, 1.6, HANG_QM[9][1] + 2.4], nhin=[HANG_QM[9][0], 1.3, HANG_QM[9][1] - 0.6], fov=50)])
shot('s61', dai=5.0, **QMC, nv=dict(vl=VLd(dung(VL_XA, -120), di(VL_XA, [8.2, 4.4], 2.6, 5.0), khong_chop=True, bieucam_co=dict(surprised=0.6, angry=0.3))), may=[cam(goc=-30, xa=0.8, fov=28)],
     thoai=[dan(0.3, 'Thi khôi nào đã nuốt xong chủ — đều có tu vi gần Trúc Cơ hậu kỳ. Nhìn hơn mười con quái trước mặt — Vương Lâm tê dại da đầu, cẩn thận lùi dần.')])
MU_DO = [dict(loai='man-sang', vi=[-0.6, 0, 1.5], r=4, tu=1.2, mau=0xc07070), dict(loai='khoi', vi=[-0.6, 0.8, 1.5], cao=2, n=20, co=1.0, a=0.35, mau=[0.6, 0.3, 0.3], tu=1.2)]
shot('s62', dai=4.0, **QMC, hu=MU_DO, nv=dict(vl=VLd(dung([8.2, 4.4], -120), dung([8.2, 4.4], 60, t0=2.0, tu_huong=-120, xoay=0.4), di([8.2, 4.4], [14, 8], 2.4, 4.0))), may=[dict(t=0, vi=[12, 3, 10], nhin=[0, 1, 1], fov=58)], am=dict(sfx=[['gam', 0.6, 0.4], ['gio', 1.2, 0.4, 2.6]]))
# ĐOẠN K — NGOÀI RỪNG (VL trái, rừng phải)
RUNG = dict(boicanh='man-hoang', gio='sang', bc={})
VLr = [-2, 2]
shot('s63', dai=6.0, **RUNG, nv=dict(vl=VLd(dung(VLr, 90), khong_chop=True, bieucam_co=dict(angry=0.5))), may=[cam(goc=-30, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Độc ác của Thi Âm Tông — ta coi như được thấy. Nếu lúc nãy ta không chặn trước khi người kia bóp ngọc giản — giờ ta đã thành mồi của lũ quái ấy rồi.')])
shot('s64', dai=8.0, **RUNG, nv=dict(vl=VLd(dung(VLr, 90), bieucam=[[0.3, dict(happy=0.3, angry=0.4)]])), may=[cam(bo='nguc', goc=25, xa=1.3, fov=32)],
     thoai=[nghi(0.3, 'Quyết Minh cốc này nguy cơ tứ phía — chính ma hai đạo Triệu quốc gần như tụ cả ở đây. Chuyện vực ngoại — ta không định tham dự. Tìm lối ra, rời khỏi đây — giờ việc ta muốn làm là tìm đất âm hàn, bế quan, nâng tu vi. Càng tiếp xúc giới tu chân — càng thấy quanh mình đâu cũng nguy hiểm. Muốn đi tiếp an toàn, chỉ có cách khiến mình mạnh lên. Còn vật liệu thuộc tính mộc cho hạt châu — cũng là trọng điểm ta phải nhớ.')])
# ĐOẠN L — THIÊN ĐẠO MÔN
TN_V = [1.6, 1.4]; VLr2 = [-3.2, 2.2]
TNd = lambda *hd, **k: dict(dict(ma=TNAH, hd=list(hd) or [dung(TN_V, -100)], bieucam_co=dict(happy=0.5, angry=0.3)), **k)
shot('s65', dai=3.0, **RUNG, hu=[dict(loai='vet-sang', a=[6, 1.2, 1.5], b=[-6, 1.2, 2.2], tu=0.5, den=1.2, mau='tim')], nv=dict(vl=VLd(dung(VLr, 90), dict(hd='bi-day', vi=VLr, huong=90, den=VLr2, bay=0.4, t0=0.3), dung(VLr2, 90, t0=0.8))), cham=[[0.2, 2.0, 0.5]], may=[dict(t=0, vi=[-2.6, 1.4, 5], nhin=[0, 1.2, 2], fov=54)], hk=dict(va=[[0.6, 0.1]]),
     thoai=[noi('tnah', None, 1.6, 'Kiệt kiệt……', to=0.8)])
HAI_T = lambda **k: dict(dict(vl=VLd(dung(VLr2, 90), nhin=[[0, 'nv:tn']]), tn=TNd(nhin=[[0, 'nv:vl']])), **k)
shot('s66', dai=5.0, **RUNG, nv=HAI_T(tn=TNd(di([6, 0.8], TN_V, 0, 2.0), dung(TN_V, -100, t0=2.0), nhin=[[2.0, 'nv:vl']])), may=[cam('tn', goc=-30, xa=1.0, fov=30)], thoai=[noi('tnah', 'tn', 2.2, 'Tiểu tử — né cũng nhanh đấy. Ngươi là người phái nào?'), vl4(None, 'Thi Âm Tông.')])
shot('s67', dai=4.0, **RUNG, nv=HAI_T(tn=TNd(bieucam=[[0.2, dict(surprised=0.4)], [0.8, dict(happy=0.7)]])), may=[cam('tn', goc=20, xa=0.8, fov=28)], thoai=[noi('tnah', 'tn', 0.6, 'Thi Âm Tông? Nghe đồn đệ tử Thi Âm Tông lúc nào cũng mang theo một cỗ quan tài — quan tài của ngươi đâu?')])
shot('s68', dai=4.0, **RUNG, hu=[dict(loai='loe-diem', vi=[TN_V[0] - 0.35, 1.45, TN_V[1] + 0.05], tu=0.8, mau='tim', co=0.06)], nv=HAI_T(tn=TNd(dung(TN_V, -100), tt(TN_V, -100, t0=0.6, handR=[-0.1, 1.45, 0.5], fingR='chi'), bieucam_co=dict(angry=0.6))), may=[cam('tn', goc=-25, xa=0.75, fov=28)],
     thoai=[noi('tnah', 'tn', 0.8, 'Bất kể ngươi có phải Thi Âm Tông hay không — để lại túi trữ vật.')])
shot('s69', dai=3.6, **RUNG, hu=[dict(loai='than-thuc', vi=[VLr2[0], 1.3, VLr2[1]], r=10, tu=0.4)], nv=HAI_T(vl=VLd(dung(VLr2, 90), di(VLr2, [-4.2, 2.4], 2.0, 3.6), khong_chop=True, bieucam_co=dict(angry=0.5))), may=[cam(goc=-30, xa=0.75, fov=28)])
VLr3 = [-4.2, 2.4]
shot('s70', dai=4.0, **RUNG, hu=[dict(loai='vet-sang', a=[TN_V[0] - 0.35, 1.45, TN_V[1]], b=[VLr3[0] + 0.6, 1.4, VLr3[1]], tu=0.4, den=0.9, mau='tim'), dict(loai='ban-tay-khi', nv='vl', dich='tn', tu=0.3, chop=0.6, tan=1.6, lon=0.4), dict(loai='va-cham', vi=[VLr3[0] + 0.6, 1.4, VLr3[1]], tu=0.9, co=0.4, mau='tim')],
     nv=HAI_T(vl=VLd(dung(VLr3, 90), tt(VLr3, 90, t0=0.2, handR=[-0.4, 1.3, 0.5], fingR='palm')), tn=TNd(tt(TN_V, -100, handR=[-0.1, 1.45, 0.5], fingR='chi'))), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[-1.4, 1.6, 5.2], nhin=[-1.4, 1.3, 2], fov=56)], hk=dict(va=[[0.9, 0.12]]))
shot('s71', dai=5.0, **RUNG, nv=HAI_T(vl=VLd(dung(VLr3, 90), di(VLr3, [-6.5, 3], 1.6, 5.0), bieucam_co=dict(angry=0.3))), may=[cam(goc=-40, xa=0.9, fov=30)])
shot('s72', dai=7.0, **RUNG, nv=dict(tn=TNd(dung(TN_V, -100), bieucam_co=dict(angry=0.8))), may=[cam('tn', goc=-25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Đối phương cũng Trúc Cơ sơ kỳ như y — nhưng sau lưng y có ba sư huynh, một người Trúc Cơ trung kỳ. Bốn người không đi cùng những người khác của Thiên Đạo Môn, mà riêng hành động — định nhân dịp này giết người đoạt bảo. Lần tranh này, các môn phái phát rất nhiều pháp bảo cho đệ tử Trúc Cơ để tăng thực lực. Thấy đối phương một mình — y nổi lòng giết.')])
THUOC = [TN_V[0] - 0.5, 1.6, TN_V[1] + 0.2]
THUOCv = lambda **k: dict({'loai': 'vat', 'ten': 'ngoc-gian', 'vi': THUOC, 'rot': [0, 0, 1.5708], 'co': 3.2, 'mau': [0.3, 0.85, 0.55]}, **k)
shot('s73', dai=5.0, **RUNG, hu=[THUOCv(tu=0.6), dict(loai='hat-linh', tam=THUOC, r=0.4, cao=0.4, n=30, mau='luc', tu=0.8), dict(loai='vat', ten='tang-da', vi=[THUOC[0] - 0.1, THUOC[1] + 0.35, THUOC[2]], co=0.12, mau=[0.12, 0.1, 0.12], tu=2.6)],
     nv=dict(tn=TNd(dung(TN_V, -100), tt(TN_V, -100, t0=1.8, handR=[-0.1, 1.5, 0.55], fingR='chi'))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[THUOC[0] - 1.2, 1.8, THUOC[1] + 0.6], nhin=THUOC, fov=40)])
S[-1]['may'] = [dict(t=0, vi=[THUOC[0] - 1.2, 1.8, THUOC[2] + 0.9], nhin=THUOC, fov=40)]
ONG = lambda duong, **k: dict({'loai': 'qua-cau', 'duong': duong, 'r': 0.03, 'mau': [1, 0.15, 0.12]}, **k)
LC = [THUOC[0] - 0.1, THUOC[1] + 0.35, THUOC[2]]
shot('s74', dai=4.6, **RUNG, hu=[THUOCv(), dict(loai='vat', ten='tang-da', vi=LC, co=0.12, mau=[0.12, 0.1, 0.12], den=1.6), ONG([[0.6, TN_V[0] - 0.3, 1.4, TN_V[1]], [1.4, *LC], [2.6, *LC]]), dict(loai='qua-cau', vi=LC, r=0.07, mau=[1, 0.15, 0.12], tu=2.6, den=3.2), ONG([[3.2, *LC], [4.6, VLr3[0] + 2, 1.5, VLr3[1]]], r=0.07)],
     nv=dict(tn=TNd(dung(TN_V, -100), tt(TN_V, -100, t0=0.4, handR=[-0.3, 1.4, 0.5], fingR='palm'))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[THUOC[0] - 1.8, 1.9, THUOC[2] + 1.6], nhin=LC, fov=44)], am=dict(sfx=[['vut', 0.6, 0.3], ['vut-nhanh', 3.2, 0.5]]))
PK_VL = lambda duong, **k: PK(duong, **k)
shot('s75', dai=3.6, **RUNG, hu=[ONG([[0, VLr3[0] + 2, 1.5, VLr3[1]], [0.6, VLr3[0] + 1.4, 1.5, VLr3[1]], [1.0, VLr3[0] + 1.6, 2.0, VLr3[1] + 0.6]], r=0.07), PK([[0.2, VLr3[0] + 0.5, 1.45, VLr3[1]], [0.7, VLr3[0] + 1.4, 1.5, VLr3[1]], [1.5, VLr3[0] + 2.4, 1.5, VLr3[1] - 0.2]])],
     nv=dict(vl=VLd(dung(VLr3, 90), tt(VLr3, 90, t0=0.1, handR=[-0.1, 1.3, 0.5], fingR='chi'), bieucam=[[0.2, dict(aa=0.5)]])), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[VLr3[0] + 1, 1.8, VLr3[1] + 2.6], nhin=[VLr3[0] + 1.2, 1.5, VLr3[1]], fov=48)])
shot('s76', dai=3.6, **RUNG, hu=[PK([[0, TN_V[0] - 0.9, 1.4, TN_V[1]], [0.6, TN_V[0] - 0.9, 1.4, TN_V[1]], [0.61, TN_V[0] - 0.35, 1.4, TN_V[1]], [0.8, TN_V[0] + 0.5, 1.4, TN_V[1]]], run=[[0.4, 0.6]]), dict(loai='loe-diem', vi=[TN_V[0] - 0.35, 1.4, TN_V[1]], tu=0.6, mau='luc', co=0.3)],
     nv=dict(tn=TNd(dung(TN_V, -100), dict(hd='nga', vi=TN_V, huong=-100, t0=1.0), bieucam=[[0.6, dict(surprised=1, aa=0.8)]])), cham=[[0.4, 2.4, 0.5]], may=[cam('tn', bo='nguc', goc=-30, xa=1.5, fov=34)], hk=dict(va=[[0.6, 0.15]]), thoai=[dan(1.6, 'Tất cả chỉ trong một cái chớp mắt.')])
shot('s77', dai=4.0, **RUNG, hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.2, *THUOC], [0.8, THUOC[0], 0.05, THUOC[2]], [1.6, THUOC[0], 0.05, THUOC[2]], [2.2, VLr3[0] + 0.3, 1.3, VLr3[1]]], co=3.2, mau=[0.2, 0.5, 0.35], den=2.3), dict(loai='ban-tay-khi', nv='vl', dich='tn', tu=1.4, chop=1.8, tan=2.4, lon=0.6), ONG([[0, VLr3[0] + 2, 2.0, VLr3[1]], [1.5, VLr3[0] + 1.2, 2.4, VLr3[1] + 1.2], [4, -9, 2, 4]], r=0.07)],
     nv=dict(tn=dict(ma=TNAH, hd=[dict(hd='nga', vi=TN_V, huong=-100, day=99)]), vl=VLd(dung(VLr3, 90), tt(VLr3, 90, t0=1.4, handR=[-0.4, 1.3, 0.5], fingR='palm'), di(VLr3, [-9, 4], 2.6, 4.0))), may=[dict(t=0, vi=[-1, 2.2, 5.6], nhin=[-1.4, 1.0, 2], fov=58)])
TDM = [('su-huynh-thien-dao', [5, 0.6]), ('su-ty-thien-dao', [5.6, 1.6]), ('trung-nien-mat-vang', [4.6, 2.4])]
shot('s78', dai=4.0, **RUNG, nv=dict(dict(tn=dict(ma=TNAH, hd=[dict(hd='nga', vi=TN_V, huong=-100, day=99)])), **{f't{i}': dict(ma=m, hd=[di([v[0] + 4, v[1]], v, 0, 1.2), dung(v, -100, t0=1.2)], bieucam_co=dict(angry=0.7)) for i, (m, v) in enumerate(TDM)}),
     may=[cam('t0', goc=-30, xa=1.2, fov=32)], thoai=[noi('tdm1', 't0', 2.0, 'Đuổi!', to=1.1)])
# ĐOẠN M — ĐẰNG HOÁ NGUYÊN (trấn biên thuỳ phía bắc, nắng khô)
TRAN = dict(boicanh='cho-huyen', gio='sang', bc={})
KHO = dict(loc='sepia(0.35) saturate(0.8) brightness(1.05)')
DH_V, KM_V = [-0.7, 1.6], [0.6, 1.6]
GUONG = [['ngoc-phu', 'leftHand', dict(pos=[0, 0.03, 0.04], scale=2.2)]]
KMd = lambda *hd, **k: dict(dict(ma=KM, hd=list(hd) or [tt(KM_V, 180, handL=[0.1, 1.25, 0.4], fingL='cam', handR=[-0.15, 1.2, 0.3], fingR='chi')], cam=GUONG), **k)
DHd = lambda *hd, **k: dict(dict(ma=DHN, hd=list(hd) or [dung(DH_V, 120, 'sau')], bieucam_co=dict(angry=0.5)), **k)
shot('s79', dai=5.0, **TRAN, nv=dict(dh=DHd(di([-0.7, 5], DH_V, 0, 2.6), dung(DH_V, 180, 'sau', t0=2.6)), km=KMd(di([0.6, 5], KM_V, 0, 2.6), dung(KM_V, 180, t0=2.6))), may=[dict(t=0, vi=[0, 1.6, -4], nhin=[0, 1.3, 2], fov=52)], hk=KHO)
shot('s80', dai=4.0, **TRAN, hu=[dict(loai='loe-diem', vi=[KM_V[0] + 0.12, 1.3, KM_V[1] - 0.35], tu=1.2, mau='trang', co=0.06)], nv=dict(km=KMd(bieucam_co=dict(blink=0.3)), dh=DHd()), may=[cam('km', bo='nguc', goc=-25, xa=1.1, fov=30)], hk=KHO)
shot('s81', dai=3.6, **TRAN, nv=dict(km=KMd(), dh=DHd(dung(DH_V, 90, 'sau'), nhin=[[0, 'nv:km']], bieucam_co=dict(angry=0.7))), may=[cam('dh', goc=-30, xa=0.75, fov=28)], hk=KHO, chu=[dict(text='Khải Minh', kieu='goc', tu=1.6, den=3.4)], thoai=[noi('dhn', 'dh', 0.3, 'Khải Minh đạo hữu — tính ra chưa?')])
shot('s82', dai=5.0, **TRAN, nv=dict(km=KMd(bieucam_co=dict(sad=0.4, angry=0.2), nhin=[[0.6, 'nv:dh']]), dh=DHd(dung(DH_V, 90, 'sau'))), may=[cam('km', goc=25, xa=0.8, fov=28)], hk=KHO,
     thoai=[noi('km', 'km', 0.4, 'Đằng Hoá Nguyên — ngươi không biết tên kẻ ấy, không biết mặt, chỉ dựa vào một tia lực nguyền rủa — bảo ta tìm thế nào?')])
shot('s83', dai=8.0, **TRAN, nv=dict(km=KMd(), dh=DHd(dung(DH_V, 90, 'sau'), nhin=[[0, 'nv:km']], khong_chop=True, bieucam_co=dict(angry=0.9))), may=[cam('dh', goc=-25, xa=0.7, fov=26)], hk=KHO, chu=[dict(text='Thiên toán chi thuật', kieu='goc', tu=3.0, den=6.0)],
     thoai=[noi('dhn', 'dh', 0.3, 'Khải Minh đạo hữu — lão phu không tiếc đắc tội Vô Phong Cốc, lấy được lệnh bài tư cách vực ngoại chiến trường — chính là vì thiên toán chi thuật của ngươi. Ngươi mà giúp ta tìm ra chí thân của kẻ ấy — mọi yêu cầu, chỉ cần Đằng Hoá Nguyên ta làm được — tuyệt không nhíu mày một cái.')])
shot('s84', dai=6.0, **TRAN, nv=dict(km=KMd(bieucam=[[0.4, dict(sad=0.5, blink=0.5)]], nhin=[[0.6, 'nv:dh']]), dh=DHd(dung(DH_V, 90, 'sau'), bieucam_co=dict(angry=0.6))), may=[dict(cam('km', goc=-20, xa=0.9, fov=30), den=dict(fov=27))], hk=dict(KHO, fade_ra=0.5), chu=[dict(text='Tập sau: Điệu kiếp', kieu='giua', tu=4.6, den=6.0)],
     thoai=[noi('km', 'km', 0.6, 'Thôi được — ta cố hết sức. Có điều, Đằng đạo hữu — oan có đầu, nợ có chủ; mong ngươi bớt sát nghiệt……')])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-51', tieu_de='Tiên Nghịch — Tập 51: Ngọc giản hồn phách', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
