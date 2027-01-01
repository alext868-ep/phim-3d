# Sinh shot Tập 18 "Hậu sơn" (Chương 35–36) theo kich-ban/tap-18.md. Chạy: python shot/tap-18/_viet.py
# Bối cảnh: 'dai-dien' (ghế: (-3.2,·,-1.2) (-1.2,·,-2.2) (1.4,·,-2.2), chưởng môn giữa-cao (0.1, 0.4, -3.8); đệ tử hai hàng z 1..4; VL + Tôn vào từ cửa dưới +z)
#           'hau-son' (MỚI B48: bãi đất quanh (0,0), vách tổ ong bên PHẢI x = 8, hang ở (7.9, y, z)) · 'hang-da' (MỚI B49: giường đá (0,·,-1.2), tay nắm vách trái, cửa +z, bc ha/nang)
# Ghi chú tuổi: ĐOẠN E–F (sau 2 năm) VL co=1.03.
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
TD = lambda *nv, mo='hai-nguoi', **k: dict(tu_dong='doi-thoai', nv=list(nv), mo=mo, **k)
VL, TON, CM, MA, TLG, TC, VT, TSH, TH2 = 'vuong-lam-15t-ao-do', 'ton-dai-tru', 'chuong-mon', 'ma-truong-lao', 'cam-bao-lao', 'truong-cuong', 'vuong-trac-ao-do', 'truong-su-huynh-ao-den', 'ton-hao'
DD = dict(boicanh='dai-dien', gio='sang')
TL = dict(cm=dict(ma=CM, hd=[ngoi([0.1, 0.9, -3.8], 0)], bieucam_co=dict(relaxed=0.2)), ma=dict(ma=MA, hd=[ngoi([1.4, 0.5, -2.2], -15)]), tlg=dict(ma=TLG, hd=[ngoi([-3.2, 0.5, -1.2], 35)]))
DT = dict(loai='dam-nguoi', tam=[0, 2.6], n=44, r=2.4, dx=2.2, dz=0.7, huong=180)
QC = dict(quan_chung=12, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14]])
VL_DD = [0.3, 4.4]; TON_DD = [-0.6, 4.2]
HS = dict(boicanh='hau-son', gio='trua')
HD = lambda **bc: dict(boicanh='hang-da', gio='dem', bc=bc)
VL2 = lambda **k: dict(ma=VL, co=1.03, **k)
VLT = lambda **k: VL2(hd=[dict(hd='toa-thien', vi=[0, -1.2], cao=0.45, huong=0, **k)])
MC = dict(boicanh='mong-canh', gio='dem')
DAT = dict(loai='dam-nguoi', tam=[-2.5, 0.5], n=40, r=3, dx=1.2, huong=90)

# ---------- A. mở ----------
shot('s01', dai=3.0, **DD, nv=dict(**TL, vl=dict(ma=VL, hd=[dung(VL_DD, 180)])), hu=[DT], **QC, may=[dict(t=0, vi=[0.5, 1.7, 7.0], nhin=[0, 1.3, 1.5], fov=46)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm đổi được khẩu quyết tới tầng chín. Tôn Đại Trụ không cho cậu xuống núi — mà bắt đi tập huấn bốn năm, chuẩn bị giao lưu với Huyền Đạo Tông.')])
shot('s02', dai=2.6, **DD, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 18: Hậu sơn', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. đại điện ----------
DTN = dict(vt=dict(ma=VT, hd=[dung([-1.6, 2.2], 180)], bieucam_co=dict(happy=0.3)), tsh=dict(ma=TSH, hd=[dung([1.8, 2.0], 180, 'sau')]))
shot('s03', dai=5.0, **DD, nv=dict(**TL, **DTN, vl=dict(ma=VL, hd=[dung(VL_DD, 180)]), ton=dict(ma=TON, hd=[dung(TON_DD, 180)])), hu=[DT], **QC, may=[dict(t=0, vi=[0.2, 3.2, 7.5], nhin=[0, 1.0, -1.5], fov=50)],
     thoai=[dan(0.3, 'Hơn bốn mươi nội môn đệ tử — đen, trắng, đỏ đủ cả. Duy chỉ không có áo tím.')])
shot('s04', dai=3.6, **DD, nv=dict(**TL), may=[cam('cm', goc=-10, xa=1.2, cao=-0.15, fov=30)], chu=[dict(text='Chưởng môn Hằng Nhạc — Hoàng Long chân nhân', kieu='goc', tu=0.3, den=3.4)], thoai=[noi('gia', 'cm', 0.5, 'Tôn sư đệ — đây là đệ tử của ngươi?')])
S[-1]['nv']['cm']['nhin'] = [[0, [0, 1.3, 4.2]]]
shot('s05', dai=3.6, **DD, nv=dict(ton=dict(ma=TON, hd=[dung(TON_DD, 180, 'om-quyen', p=dict(spine=[0.35, 0, 0]))], bieucam_co=dict(happy=0.6, sad=0.3)), vl=dict(ma=VL, hd=[dung(VL_DD, 180)])), hu=[DT], **QC, may=[cam('ton', goc=20, xa=1.1, fov=32)],
     thoai=[noi('ton', 'ton', 0.2, 'Chưởng môn sư huynh, thằng nhóc này chính là đồ đệ Vương Lâm của đệ. Nó vào môn muộn, không biết năm tiếng chuông nghĩa là gì.')])
shot('s06', dai=4.0, **DD, nv=dict(ma=dict(ma=MA, hd=[ngoi([1.4, 0.5, -2.2], -15, p=dict(handR=[-0.05, 1.05, 0.2], fingR='cam'))], nhin=[[0, [-0.6, 1.5, 4.2]]], bieucam_co=dict(happy=0.5, angry=0.3))), may=[cam('ma', goc=20, xa=1.1, fov=30)],
     chu=[dict(text='Mã trưởng lão', kieu='goc', tu=0.3, den=3.6)], thoai=[noi('bc', 'ma', 0.3, 'Đúng là thầy nào trò nấy! Tôn sư đệ, đồ đệ ngươi ngốc nghếch thế này — giống y ngươi năm xưa!')])
shot('s07', dai=3.0, **DD, nv=dict(tlg=dict(ma=TLG, hd=[ngoi([-3.2, 0.5, -1.2], 35)], bieucam_co=dict(happy=1, aa=0.5))), may=[cam('tlg', goc=-20, xa=1.1, fov=30)],
     thoai=[noi('gia', 'tlg', 0.2, 'Sư huynh nói sai rồi — Tôn sư đệ năm xưa dù sao cũng thiên tư đạt chuẩn, hơn đồ đệ hắn nhiều!')], am=dict(sfx=[['cuoi-xa', 1.6, 0.3, 1.2]]))
shot('s08', dai=3.0, **DD, nv=dict(ton=dict(ma=TON, hd=[dung(TON_DD, 0), di(TON_DD, [-1.2, -1.6], 1.6, 3.0)], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(angry=0.9)], [1.0, dict(angry=1, aa=0.3)]]), vl=dict(ma=VL, hd=[dung(VL_DD, 180)])), may=[cam('ton', goc=-25, xa=0.9, fov=30)])
shot('s09', dai=2.6, **DD, nv=dict(vl=dict(ma=VL, hd=[dung(VL_DD, 180, p=dict(head=[0.2, 0, 0]))], nhin=[[0, 'nv:vt']], khong_chop=True), vt=dict(ma=VT, hd=[dung([-1.6, 2.2], 30)], bieucam_co=dict(happy=0.6, angry=0.2))), may=[cam(goc=15, xa=0.75, fov=30)])
shot('s10', dai=6.0, **DD, nv=dict(**TL, vl=dict(ma=VL, hd=[dung([0.3, 3.4], 180)])), hu=[DT], **QC, may=[dict(t=0, vi=[0.1, 1.3, -1.0], nhin=[0.1, 1.9, -3.8], fov=42)],
     thoai=[noi('gia', 'cm', 0.2, 'Như ta vừa nói — lần tập huấn này phải có thành quả. Bốn năm sau giao lưu với Huyền Đạo Tông — tuyệt đối không được thua! Từ hôm nay, các ngươi vào hậu sơn, mỗi người một nơi bế quan. Lần này phái xuất một vạn viên Đoạt Linh Đan. Không được rời hậu sơn. Nhớ chưa?'),
            noi('kd', None, None, 'Đệ tử xin nhớ!', to=1.2)])
shot('s11', dai=4.6, **DD, nv=dict(**TL, **DTN), hu=[DT], **QC, may=[dict(t=0, vi=[-0.8, 1.6, 0.6], nhin=[0.0, 1.4, 3.0], fov=46)],
     thoai=[noi('gia', 'cm', 0.2, 'Ta mong bốn năm sau, trong các ngươi sẽ có người khoác áo tím. Áo tím — là hạch tâm đệ tử của Hằng Nhạc, xa hơn nội môn nhiều. Lợi hại thế nào — các ngươi tự ngẫm.')])
S[-1]['nv']['vt']['bieucam_co'] = dict(happy=0.8, surprised=0.3)
shot('s12', dai=4.4, **DD, nv=dict(**TL), hu=[DT, dict(loai='kiem-quang', a=[0.1, 1.6, -3.5], b=[-6, 5, 2], tu=0.6, den=1.6, mau='trang'), dict(loai='kiem-quang', a=[-6, 5, 2], b=[6, 5, 3], tu=1.6, den=2.6, mau='trang'), dict(loai='kiem-quang', a=[6, 5, 3], b=[0, 6, 2.5], tu=2.6, den=3.6, mau='trang')],
     **QC, cham=[[1.0, 3.6, 0.5]], may=[dict(t=0, vi=[0, 2.6, 8.0], nhin=[0, 3.0, 0], fov=54)], am=dict(sfx=[['gio-manh', 0.6, 0.4, 3.0]]))
S[-1]['nv']['cm']['hd'] = [ngoi([0.1, 0.9, -3.8], 0), ngoi([0.1, 0.9, -3.8], 0, t0=0.4, p=dict(handR=[-0.6, 1.5, 0.4], fingR='palm'))]
shot('s13', dai=3.6, **DD, nv=dict(**TL), hu=[DT, dict(loai='man-sang', vi=[0, 0, 2.6], r=5.5, tu=0.6)], **QC, cham=[[0.4, 2.0, 0.5]], may=[dict(t=0, vi=[0.1, 1.0, -2.2], nhin=[0.1, 2.2, -3.8], fov=40)], hk=dict(rung=[[0.6, 0.15]]),
     thoai=[noi('gia', 'cm', 0.3, 'Khai!', to=1.3)], am=dict(sfx=[['no', 0.6, 0.4]]))
shot('s14', dai=3.0, **DD, nv=dict(**TL), hu=[dict(loai='dam-nguoi', tam=[0, 2.6], n=44, r=2.4, dx=2.2, dz=0.7, huong=180, t_an=1.2), dict(loai='man-sang', vi=[0, 0, 2.6], r=5.5, tu=-2, khu=0.8)], **QC, may=[dict(t=0, vi=[0.2, 3.0, 8.0], nhin=[0, 1.0, -1.0], fov=50)],
     thoai=[noi('gia', 'cm', 0.2, 'Khứ!', to=1.3)], am=dict(sfx=[['vut-nhanh', 0.8, 0.5, 0.6]]))
S[-1]['hu'][0] = dict(loai='man-sang', vi=[0, 0, 2.6], r=5.5, tu=-2, khu=0.8); S[-1]['hu'] = S[-1]['hu'][:1]  # đệ tử biến mất cùng màn sáng (không dựng quần chúng)
shot('s15', dai=2.6, **DD, nv=dict(vl=dict(ma=VL, hd=[dung([0.3, 3.4], 180)], bieucam=[[0.6, dict(blink=0.7, relaxed=0.5)]])), hu=[dict(loai='man-sang', vi=[0, 0, 2.6], r=5.5, tu=-2)], may=[cam(goc=20, xa=0.7, fov=30)], hk=dict(loc='brightness(1.35)', fade_ra=0.4))
# ---------- C. hậu sơn ----------
DTHS = dict(vt=dict(ma=VT, hd=[dung([-2.2, 1.4], 60)]), tsh=dict(ma=TSH, hd=[dung([-3.0, -1.0], 80, 'sau')]))
shot('s16', dai=5.6, **HS, nv=dict(vl=dict(ma=VL, hd=[dung([-1.2, 0.2], 90)], nhin=[[0, [8, 10, 0]]]), **DTHS), hu=[DAT], **QC, may=[dict(t=0, vi=[-8, 1.6, 3.5], nhin=[0, 2.0, 0], fov=54, den=dict(nhin=[6, 12, -2]))], hk=dict(fade_vao=0.6),
     chu=[dict(text='Hậu sơn Hằng Nhạc', kieu='goc', tu=0.4, den=5.4)], thoai=[dan(0.6, 'Một thung lũng linh khí đậm hơn bên ngoài rất nhiều. Không một ngọn cỏ — chỉ có một vách đá khổng lồ, chi chít hang như tổ ong.')], am=dict(nen=[['suoi', 0.15], ['gio', 0.15]]))
shot('s17', dai=2.6, **HS, nv=dict(vl=dict(ma=VL, hd=[dung([-1.2, 0.2], 90), dung([-1.2, 0.2], 180, t0=1.0, tu_huong=90, xoay=0.5)], nhin=[[1.0, 'nv:vt']]), vt=dict(ma=VT, hd=[dung([-2.2, 1.4], 20)], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.5, angry=0.4))), may=TD('vl', 'vt'))
S[-1]['may'] = [dict(t=0, kieu='hai-nguoi', nv='vl', doi='vt')]
shot('s18', dai=4.0, **HS, nv=dict(tc=dict(ma=TC, hd=[dict(hd='dung-kiem', duong=[[0, 7.6, 14.0, 2.0], [2.0, 1.0, 6.0, -3.0], [3.2, 2.0, 0.0, 0.6], [4.0, 2.0, 0.0, 0.6]], lech=-90)])), hu=[DAT, dict(loai='hao-quang', nv='tc', tu=0, den=3.2, mau='tim', manh=0.6)], **QC,
     may=[dict(t=0, vi=[-5.0, 1.4, 4.0], nhin=[7.0, 13, 2], fov=50, den=dict(nhin=[2.0, 1.2, 0.6]))], am=dict(sfx=[['vut-nhanh', 0.2, 0.4, 2.0]]))
TC0 = lambda **k: dict(ma=TC, hd=[dung([2.0, 0.6], -100, 'sau', **k)], bieucam_co=dict(relaxed=0.3))
shot('s19', dai=6.0, **HS, nv=dict(tc=TC0()), hu=[DAT], **QC, may=[cam('tc', goc=-25, xa=1.2, fov=32)],
     thoai=[noi('tc', 'tc', 0.2, 'Các sư đệ — đây là hậu sơn của Hằng Nhạc. Không thật nằm sau núi Hằng Nhạc — mà là nơi mấy vị thuỷ tổ Nguyên Anh năm trăm năm trước hợp sức bày ra, dành riêng cho nội môn tu luyện. Kẻ nào lơ là, đừng trách sư huynh ném ra khỏi hậu sơn!')])
shot('s20', dai=3.6, **HS, nv=dict(vl=dict(ma=VL, hd=[dung([-1.2, 0.2], 80, p=dict(head=[0.2, 0, 0]))], nhin=[[0, 'nv:tc']], khong_chop=True, bieucam_co=dict(angry=0.3)), tc=TC0()), may=[cam(goc=-20, xa=0.75, fov=30)],
     thoai=[nghi(0.3, 'Trương Cuồng — kẻ đã đổi linh tuyền của ta… nghe nói Ngưng Khí tầng sáu, sâu không lường được. Ba câu hai lời là đã đẩy ta vào chỗ nguy.')])
shot('s21', dai=4.6, **HS, nv=dict(tc=dict(ma=TC, hd=[dung([2.0, 0.6], -100, 'sau'), tt([2.0, 0.6], -100, t0=2.6, handR=[-0.5, 1.5, 0.3], fingR='chi')])), hu=[DAT], **QC, may=[cam('tc', goc=25, xa=1.3, fov=34)],
     thoai=[noi('tc', 'tc', 0.2, 'Khẩu quyết dưới tầng bảy — chỗ ta đều có. Các ngươi tới tầng nào mà thiếu khẩu quyết thì tới tìm ta. Chỗ tu luyện: vách này — hang nào chưa bị đá bịt thì tuỳ ý chọn.')])
BINH = [dict(loai='vat', ten='binh-su', vi=[0.6 + (i % 10) * 0.18, 0, -0.4 + (i // 10) * 0.2], co=1.4, tu=0.6 + i * 0.03) for i in range(50)]
shot('s22', dai=3.4, **HS, nv=dict(tc=dict(ma=TC, hd=[tt([2.0, 0.6], -100, handR=[-0.5, 1.1, 0.4], fingR='palm')])), hu=BINH, may=[dict(t=0, vi=[0.2, 1.2, 2.4], nhin=[1.4, 0.2, 0.0], fov=44)],
     thoai=[noi('tc', 'tc', 0.8, 'Đây là Đoạt Linh Đan — mỗi bình năm mươi viên, mỗi năm phát một lần.')], am=dict(sfx=[['tach', 0.6 + i * 0.15, 0.1] for i in range(12)]))
shot('s23', dai=3.4, **HS, nv={f'd{i}': dict(ma=['de-tu-hnp', 'nu-de-tu', 'tu-y-hnp'][i % 3], hd=[dict(hd='dung-kiem', duong=[[0.3 + i * 0.5, 0.5 + i * 0.3, 0, -1 + i], [1.6 + i * 0.5, 7.2, 4 + i * 2.5, -6 + i * 3]], lech=-90)]) for i in range(4)}, hu=BINH[:30],
     may=[dict(t=0, vi=[-6, 1.5, 4], nhin=[5, 6, -1], fov=52)], am=dict(sfx=[['vut', 0.4 + i * 0.5, 0.3] for i in range(4)]))
shot('s24', dai=3.4, **HS, nv=dict(vl=dict(ma=VL, hd=[di([-1.2, 0.2], [0.5, 0.0], 0, 1.2), tt([0.5, 0.0], 90, t0=1.2, spine=[0.7, 0, 0], handR=[-0.05, 0.35, 0.4], fingR='cam')]), tc=dict(ma=TC, hd=[dung([2.0, 0.6], -120, 'sau')], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.3, angry=0.2))), hu=BINH[:20],
     may=[dict(t=0, vi=[0.0, 1.5, 2.6], nhin=[1.2, 0.9, 0.2], fov=44)], thoai=[nghi(1.6, 'Hôm đó ta uống đan — hắn không thể nhận ra.')])
shot('s25', dai=3.6, **HS, nv=dict(tc=TC0(), vl=dict(ma=VL, hd=[dung([0.5, 0.0], 80)])), may=TD('tc', 'vl', mo='can'), thoai=[noi('tc', 'tc', 0.2, 'Ngươi tên gì? Sao đến tầng một cũng chưa tới? Sư phụ ngươi là ai?')])
shot('s26', dai=3.4, **HS, nv=dict(vl=dict(ma=VL, hd=[dung([0.5, 0.0], 80, 'om-quyen', p=dict(spine=[0.3, 0, 0]))]), tc=TC0()), may=TD('vl', 'tc'), thoai=[noi('vl', 'vl', 0.2, 'Sư huynh, tại hạ Vương Lâm, gia sư là Tôn Đại Trụ. Chắc tại thiên tư kém — tới giờ vẫn chưa tới tầng một.')])
shot('s27', dai=4.0, **HS, nv=dict(tc=dict(TC0(), bieucam=[[0, dict(surprised=0.4)], [0.8, dict(happy=0.6)]]), vl=dict(ma=VL, hd=[dung([0.5, 0.0], 80)])), may=TD('tc', 'vl', mo='can'),
     thoai=[noi('tc', 'tc', 0.6, 'Ngươi là Vương Lâm? Ta có nghe. Thiên tư quan trọng, nhưng nghị lực cũng là then chốt của tu tiên. Đã kém thiên tư thì càng phải cố!')])
shot('s28', dai=4.0, **HS, nv=dict(tc=dict(ma=TC, hd=[dung([2.0, 0.6], -100, 'sau'), tt([2.0, 0.6], -100, t0=1.6, handR=[-0.5, 1.2, 0.3], fingR='palm')]), vl=dict(ma=VL, hd=[dung([0.5, 0.0], 80), dict(hd='dung-kiem', t0=1.8, duong=[[1.8, 0.5, 0, 0.0], [3.6, 7.3, 6.0, -2.9], [4.0, 7.3, 6.0, -2.9]], lech=90)])),
     hu=[dict(loai='song-khi', vi=[0.5, 0, 0.0], huong=[1, 0, 0], tu=1.8)], may=[dict(t=0, vi=[-4.5, 1.6, 5.0], nhin=[3.0, 3.0, -1.0], fov=52)], thoai=[noi('tc', 'tc', 0.2, 'Thôi — vách cao thế này, ngươi chưa tới tầng một, chắc không lên nổi. Ta đưa ngươi một đoạn!')], am=dict(sfx=[['gio-manh', 1.8, 0.4]]))
shot('s29', dai=2.6, **HS, nv=dict(vl=dict(ma=VL, hd=[dung([7.3, -2.9], -90, 'om-quyen', cao=6.0, p=dict(spine=[0.3, 0, 0])), dung([7.6, -2.9], 90, t0=1.6, cao=6.0)], bieucam_co=dict(happy=0.4))), may=[dict(t=0, vi=[4.0, 5.0, -1.0], nhin=[7.3, 6.9, -2.9], fov=40)])
shot('s30', dai=3.0, **HD(cua=0), nv=dict(vl=dict(ma=VL, hd=[di([0, 1.5], [0, 0.6], 0, 1.0), dung([0, 0.6], 180, t0=1.0)], khong_chop=True, bieucam=[[1.0, dict(angry=0.6)]])), may=[dict(t=0, vi=[0.3, 1.5, -0.8], nhin=[0, 1.45, 0.6], fov=38)],
     thoai=[nghi(1.0, 'Nếu không có chuyện hôm đó — ta đã tưởng nhị sư huynh là người hiền hoà. Đáng tiếc… bộ mặt thật của hắn, ta đã thấy rồi. Chút ơn nhỏ này — không đáng để tâm.')])
# ---------- D. hang đá ----------
shot('s31', dai=3.4, **HD(cua=0), nv=dict(vl=dict(ma=VL, hd=[dung([0, 0.4], 200)], nhin=[[0, [0, 0.4, -1.2]], [1.6, [-1.9, 1.05, 0]]])), may=[dict(t=0, vi=[1.2, 1.5, 0.9], nhin=[-0.8, 0.9, -0.5], fov=48)])
shot('s32', dai=4.6, **HD(ha=[0.6, 3.6]), nv=dict(vl=dict(ma=VL, hd=[tt([-1.5, 0.1], -90, handR=[-0.1, 1.05, 0.35], fingR='fist'), dung([-1.2, 0.3], 60, t0=1.2)])), may=[dict(t=0, vi=[0.6, 1.2, -1.4], nhin=[0, 1.2, 1.6], fov=52)], hk=dict(rung=[[0.6, 0.03], [2.0, 0.03], [3.6, 0.3]], va=[[3.6, 0.4]]),
     am=dict(sfx=[['go-duc', 0.6, 0.3, 3.0], ['no', 3.6, 0.7]]))
shot('s33', dai=3.6, **HD(cua=1), nv=dict(vl=dict(ma=VL, hd=[tt([1.2, -0.4], 90, handR=[-0.1, 1.3, 0.5], fingR='palm'), tt([-1.1, -0.6], -100, t0=1.8, handR=[-0.1, 1.2, 0.5], fingR='fist')], bieucam=[[2.8, dict(happy=0.5)]])), hu=[dict(loai='than-thuc', nv='vl', tu=2.6)],
     may=[dict(t=0, vi=[0.3, 1.6, 1.3], nhin=[0, 1.0, -0.6], fov=52)], am=dict(sfx=[['go', 2.0, 0.3], ['go', 2.3, 0.3]]), thoai=[nghi(0.5, 'Ta tìm sư phụ vốn là muốn kiếm cớ rời phái tìm chỗ tu. Bị từ chối… mà giờ xem ra — cũng chẳng khác gì.')])
shot('s34', dai=3.4, **HD(cua=1), nv=dict(vl=dict(ma=VL, hd=[ngoi([0, 0.45, -1.2], 0, p=dict(handR=[-0.05, 0.85, 0.32], fingR='cam'))], cam=[['hat-chau-so', 'rightHand', dict(pos=[0, 0.03, 0.02])]], nhin=[[1.6, 'nv:vl:tayP']])), may=[cam(goc=30, xa=0.9, fov=32)],
     thoai=[nghi(0.2, 'Chỉ thiếu mỗi nước. Tuyết thuỷ trong túi còn khá nhiều. Lúc nãy nghe trong thung có tiếng nước chảy — cẩn thận một chút, không khó.')])
# ---------- E. hai năm = mười ba năm ----------
shot('s35', dai=4.0, **MC, nv=dict(vl=VL2(hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=4, tu_vung=[-5, 5, -5, 5], mau=[0.75, 0.85, 1])], may=[cam(goc=30, xa=1.6, cao=0.2, fov=38)], hk=dict(fade_vao=0.3),
     chu=[dict(text='Hai năm bên ngoài · gần mười ba năm trong mộng cảnh', kieu='goc', tu=0.3, den=3.8)], thoai=[dan(0.3, 'Trong núi không biết ngày tháng. Thoắt cái — hai năm. Tính cả mộng cảnh, cậu đã bế quan gần mười ba năm.')])
shot('s36', dai=4.4, **HD(cua=1), nv=dict(vl=dict(VLT(), bieucam_co=dict(blink=1))), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=4.4, tu_vung=[-2, 2, -2, 0.5], mau=[0.6, 1, 0.8]), dict(loai='vat-bay', ten='hon-da', duong=[[i * 0.2, 0.6 * __import__('math').cos(i * 0.5), 1.5 + 0.1 * __import__('math').sin(i), -1.2 + 0.6 * __import__('math').sin(i * 0.5)] for i in range(23)], cung=0, xoay=1)],
     may=[cam(goc=40, xa=1.6, cao=0.1, fov=38)], thoai=[dan(0.3, 'Linh khí nơi đây tuy vẫn kém linh tuyền — nhưng mỗi lần thổ nạp ngoài đời, đậm hơn bên ngoài gấp mấy lần.')])
shot('s37', dai=4.6, **HD(cua=1), nv=dict(vl=dict(VLT(), bieucam_co=dict(blink=1, angry=0.4))), hu=[dict(loai='soi-khi', nv='vl', tu=0, soi=0.5, pha=2.4, den=4.6)], cham=[[1.6, 3.4, 0.5]], may=[cam(bo='nguc', goc=40, xa=1.3, fov=34)], hk=dict(loe=[[2.4, 0.4]]),
     thoai=[dan(0.2, 'Từ tầng hai trở đi, tu luyện chậm hẳn. Sáu năm trong mộng trước, cậu tới cực hạn tầng hai — thử mấy lần là vào tầng ba.')], am=dict(sfx=[['keng', 2.4, 0.3]]))
shot('s38', dai=5.6, **MC, nv=dict(vl=VL2(hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1, angry=0.7))), hu=[dict(loai='soi-khi', nv='vl', tu=0, soi=0.5, tat=3.8, den=5.6), dict(loai='man-chan', nv='vl', tu=2.0, den=4.4)], cham=[[1.2, 4.6, 0.5]],
     may=[cam(bo='nguc', goc=35, xa=1.2, fov=34)], hk=dict(rung=[[3.0, 0.2]]), am=dict(sfx=[['no', 3.0, 0.3], ['chuong-cao', 3.0, 0.2, 1.0]]),
     thoai=[dan(0.2, 'Nhưng bảy năm sau đó, dù tới đỉnh tầng ba — thế nào cũng không mở được tầng bốn. Không phải thiếu linh khí… mà như có một sức mạnh kỳ lạ luôn chặn cậu ở phút chót.')])
shot('s39', dai=4.6, **HD(cua=1), nv=dict(vl=dict(VLT(), bieucam=[[0, dict(blink=1)], [0.6, dict(blink=0, angry=0.4, surprised=0.2)]])), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=4.6, tu_vung=[-1, 1, -2, -0.5], mau=[0.6, 0.8, 1])], may=[cam(goc=25, xa=0.85, fov=30)],
     thoai=[nghi(0.6, 'Lạ… Tầng một, tầng hai — tới cực hạn là không tăng nữa. Tầng ba này như không có giới hạn: tới đỉnh rồi, thổ nạp vẫn tăng. Nếu không phải vẫn cảm thấy mình ở tầng ba — ta đã tưởng mình qua tầng bốn rồi.')])
shot('s40', dai=4.0, **HD(cua=1), nv=dict(vl=VL2(hd=[ngoi([0, 0.45, -1.2], 0, p=dict(handR=[-0.1, 0.9, 0.35], fingR='cam'))], cam=[['ho-lo-kho', 'rightHand', dict(pos=[0, 0.02, 0.02])]], nhin=[[0, 'nv:vl:tayP']], bieucam_co=dict(angry=0.3))),
     hu=[dict(loai='suong', vi=[0, 0.95, -0.85], tu=0.8)], may=[cam(bo='tayP', goc=-30, xa=0.6, cao=0.15, fov=32)], thoai=[nghi(0.5, 'Hồ lô sương cuối cùng… bao năm rồi — linh khí trong này chắc đã tới mức đáng sợ. Lần trước uống một ngụm suýt chết. Đợi tu vi cao hơn rồi hãy dùng.')])
# ---------- F. ra ngoài ----------
shot('s41', dai=4.0, **HD(nang=[0.6, 2.6]), nv=dict(vl=VL2(hd=[tt([-1.5, 0.1], -90, handR=[-0.1, 1.05, 0.35], fingR='fist'), tt([-0.6, 0.4], 160, t0=2.4, handR=[-0.05, 1.55, 0.18], fingR='palm')], bieucam=[[2.6, dict(blink=0.7)]])), may=[dict(t=0, vi=[0.6, 1.2, -1.4], nhin=[0, 1.2, 1.6], fov=52)],
     hk=dict(loe=[[2.6, 0.6]]), am=dict(sfx=[['go-duc', 0.6, 0.3, 2.0]]))
shot('s42', dai=3.6, **HS, nv=dict(vl=VL2(hd=[dung([7.6, -2.9], -90, cao=6.0)])), hu=[dict(loai='dam-nguoi', tam=[-2, 1], n=14, r=3, huong=90, hd='quy')], quan_chung=8, may=[dict(t=0, vi=[7.9, 7.6, -2.5], nhin=[0, 0.5, 1.0], fov=50)])
shot('s43', dai=3.0, **HS, nv=dict(vl=VL2(hd=[dung([7.6, -2.9], -90, cao=6.0)], bieucam=[[0.4, dict(blink=1)], [1.6, dict(blink=0, relaxed=0.4)]])), hu=[dict(loai='soi-khi', nv='vl', tu=0, soi=99, tat=0.5, den=2.0)], may=[cam(goc=-20, xa=0.8, fov=30)])
shot('s44', dai=5.0, **HS, nv=dict(vl=VL2(hd=[dung([7.6, -2.9], -90, cao=6.0), dict(hd='dung-kiem', t0=0.8, duong=[[0.8, 7.6, 6.0, -2.9], [1.6, 7.0, 6.3, -2.9], [4.6, 2.0, 0.0, -1.5], [5.0, 2.0, 0.0, -1.5]], lech=-90)])),
     hu=[dict(loai='song-khi', vi=[7.6, 6.0, -2.9], huong=[-1, 0, 0], tu=0.8, co=0.3)], cham=[[1.0, 4.0, 0.55]], may=[dict(t=0, vi=[-3.0, 2.2, 3.0], nhin=[6.5, 5.5, -2.9], fov=48, den=dict(nhin=[2.5, 1.0, -1.5]))],
     thoai=[dan(0.8, 'Dẫn lực thuật — mười ba năm trong mộng cảnh, đã tới mức lô hoả thuần thanh. Dùng nó nâng chính mình bay lên — ai luyện đủ cũng làm được, nhưng chậm, tăng tốc là mất kiểm soát. Có ai rảnh bỏ mười mấy năm luyện một phép cơ bản?')])
VT2 = dict(vt=dict(ma=VT, hd=[ngoi([-0.8, 0.5, -2.6], 30)], bieucam_co=dict(happy=0.6, angry=0.3)), th2=dict(ma=TH2, hd=[ngoi([-1.8, 0.5, -2.0], 45)], bieucam_co=dict(happy=0.3, angry=0.4)))
VLX = lambda **k: VL2(hd=[dung([2.0, -1.5], -120, **k)])
DA_NGOI = [dict(loai='vat', ten='tang-da', vi=[-0.8, -0.15, -2.6], co=0.8), dict(loai='vat', ten='tang-da', vi=[-1.8, -0.15, -2.0], co=0.8)]
shot('s45', dai=3.6, **HS, hu=DA_NGOI, nv=dict(**VT2, vl=VLX()), may=[dict(t=0, kieu='ots', nv='vl', doi='vt')], thoai=[noi('vt', 'vt', 0.2, 'Đúng là mặt trời mọc đằng tây! Phế vật Vương Lâm cũng luyện được tầng một rồi — lần này tự xuống được vách, không cần người đưa nữa.', to=1.1)])
shot('s46', dai=4.0, **HS, hu=DA_NGOI, nv=dict(th2=dict(VT2['th2'], hd=[ngoi([-1.8, 0.5, -2.0], 45, 'khoanh')]), vl=VLX()), may=[cam('th2', goc=20, xa=1.0, fov=30)], chu=[dict(text='Tôn Hạo — nội môn áo trắng', kieu='goc', tu=0.3, den=3.6)],
     thoai=[noi('tsh', 'th2', 0.3, 'Vương Lâm, ngươi vốn không nên tới đây. Ở Tạp Vụ Xứ lẫn với đám ký danh, còn thấy mình cao sang. Ở đây — ngươi là kẻ kém nhất.')])
S[-1]['thoai'][0]['vai'] = 'kd3'
shot('s47', dai=4.6, **HS, hu=DA_NGOI + [dict(loai='than-thuc', nv='vl', tu=0.3)], nv=dict(**VT2, vl=VLX()), may=[dict(t=0, vi=[0.4, 1.6, 1.0], nhin=[-1.3, 1.1, -2.3], fov=42)],
     chu=[dict(text='tầng ba', kieu='nho', x=0.36, y=0.3, tu=1.0, den=4.4), dict(text='tầng bốn — đỉnh', kieu='nho', x=0.62, y=0.3, tu=1.2, den=4.4)],
     thoai=[nghi(1.4, 'Ta tầng ba — sao lại nhìn thấu dễ dàng người cao hơn mình? Mà linh lực của gã áo trắng này… hình như còn yếu hơn ta. Chuyện này… có điều kỳ lạ.')])
shot('s48', dai=4.0, **HS, hu=DA_NGOI, nv=dict(vt=dict(VT2['vt'], bieucam_co=dict(angry=0.6, happy=0.4)), vl=VLX()), may=[cam('vt', goc=-25, xa=1.0, fov=30)],
     thoai=[noi('vt', 'vt', 0.2, 'Vương Lâm, hai năm trước ngươi khôn đấy — biết không địch nổi ta nên bỏ thi. Nhưng phế vật mãi mãi là phế vật. Cả đời ngươi không so được với Vương Trác ta — ta là tân nhân vương!')])
shot('s49', dai=3.0, **HS, hu=DA_NGOI + [dict(loai='vat-bay', ten='binh-su', duong=[[0.3, -1.6, 1.2, -1.8], [1.2, 1.8, 0.03, -1.2]], cung=0.3, xoay=8)], nv=dict(th2=dict(ma=TH2, hd=[ngoi([-1.8, 0.5, -2.0], 45, p=dict(handR=[-0.4, 1.1, 0.4], fingR='palm'))]), vl=VLX()),
     may=[dict(t=0, vi=[2.8, 0.6, 0.2], nhin=[1.6, 0.3, -1.3], fov=44)], thoai=[noi('kd3', 'th2', 0.2, 'Tiểu sư đệ — ra sông lấy nước cho ta! Sư huynh vui thì chỉ điểm ngươi đôi câu.')])
shot('s50', dai=2.6, **HS, nv=dict(vl=dict(VLX(), khong_chop=True, nhin=[[0, 'nv:th2']], bieucam_co=dict(relaxed=0.3, angry=0.2)), th2=dict(ma=TH2, hd=[ngoi([-1.8, 0.5, -2.0], 45)])), hu=DA_NGOI, may=[cam(goc=-20, xa=0.75, fov=30)])
shot('s51', dai=3.6, **HS, hu=DA_NGOI + [dict(loai='hao-quang', nv='th2', tu=0.6, den=3.6, mau='trang', manh=0.5)], nv=dict(th2=dict(ma=TH2, hd=[ngoi([-1.8, 0.5, -2.0], 45), tt([-1.5, -1.9], 60, t0=0.5, handR=[-0.15, 1.1, 0.35], fingR='fist')], bieucam_co=dict(angry=0.9)), vl=VLX()),
     may=TD('th2', 'vl', mo='can'), thoai=[noi('kd3', 'th2', 0.6, 'Gì? Muốn đánh à? Nhị sư huynh nói rồi — ở hậu sơn, nội môn được đánh nhau. Không biết điều thì đừng trách sư huynh dạy cho một bài!', to=1.1)])
shot('s52', dai=2.6, **HS, hu=DA_NGOI + [dict(loai='bui-no', vi=[0.3, 0, -1.6], tu=0.6, co=0.6)], nv=dict(tsh=dict(ma=TSH, hd=[dict(hd='dung-kiem', duong=[[0, 7, 8, -4], [0.6, 0.3, 0, -1.6], [2.6, 0.3, 0, -1.6]], lech=0)]), th2=dict(ma=TH2, hd=[dung([-1.5, -1.9], 60)]), vl=VLX()),
     may=[dict(t=0, vi=[0.2, 1.4, 3.0], nhin=[0.2, 1.2, -1.6], fov=48)], hk=dict(rung=[[0.6, 0.15]], va=[[0.6, 0.3]]), thoai=[noi('tsh', 'tsh', 0.8, 'Đủ rồi! Im hết cho ta!', to=1.3)])
TSH0 = lambda: dict(ma=TSH, hd=[dung([0.3, -1.6], -60, 'sau')], bieucam_co=dict(angry=0.4))
shot('s53', dai=4.0, **HS, hu=DA_NGOI, nv=dict(tsh=TSH0(), vt=dict(ma=VT, hd=[ngoi([-0.8, 0.5, -2.6], 30)], bieucam_co=dict(angry=0.7)), th2=dict(ma=TH2, hd=[dung([-1.5, -1.9], 60), ngoi([-1.8, 0.5, -2.0], 45, t0=3.0)], bieucam_co=dict(angry=0.6, sad=0.3))),
     may=[cam('tsh', goc=20, xa=1.2, fov=32)], thoai=[noi('tsh', 'tsh', 0.2, 'Vương Trác, Tôn Hạo — không lo tu luyện, lại ở đây bắt nạt một sư đệ mới lên tầng một — hay lắm à?')])
shot('s54', dai=4.0, **HS, nv=dict(tsh=dict(ma=TSH, hd=[dung([0.3, -1.6], 30, 'sau')]), vl=VL2(hd=[dung([2.0, -1.0], -140)])), may=TD('tsh', 'vl', mo='can'),
     thoai=[noi('tsh', 'tsh', 0.2, 'Vương Lâm — ngươi đúng là không nên tới đây. Nhưng đã tới thì an tâm tu luyện. Ở giới tu chân — thực lực quyết định tất cả.')])
shot('s55', dai=4.0, **HS, nv=dict(vl=VL2(hd=[dung([2.0, -1.0], -140, 'om-quyen')]), tsh=dict(ma=TSH, hd=[dung([0.3, -1.6], 30, 'sau')])), may=TD('vl', 'tsh'),
     thoai=[noi('vl', 'vl', 0.2, 'Trương sư huynh, đệ có một chuyện muốn thỉnh giáo. Ngưng Khí tầng một tới đỉnh rồi, sao đệ thử đột phá thế nào cũng không thành?'), nghi(None, 'Hỏi lệch một tầng… nhưng chỗ vướng là như nhau.')])
shot('s56', dai=4.6, **HS, hu=DA_NGOI, nv=dict(tsh=dict(ma=TSH, hd=[dung([0.3, -1.6], 30, 'sau')], bieucam_co=dict(relaxed=0.3)), vl=VL2(hd=[dung([2.0, -1.0], -140)]), vt=dict(ma=VT, hd=[ngoi([-0.8, 0.5, -2.6], 60)], bieucam_co=dict(angry=0.5, happy=0.4)),
     c=dict(ma='chu-su-ty', hd=[dung([0.8, -3.2], 0)], nhin=[[0, 'nv:tsh']]), d=dict(ma='tu-su-muoi', hd=[dung([1.6, -3.0], -20)], nhin=[[0, 'nv:tsh']])),
     may=[dict(t=0, vi=[1.8, 1.6, 2.0], nhin=[0.6, 1.3, -1.6], fov=44, den=dict(fov=41.4))], chu=[dict(text='Tập sau: Bốn năm', kieu='giua', tu=3.4, den=4.6)], hk=dict(fade_ra=0.5),
     thoai=[noi('vt', 'vt', 0.4, 'Thiên tư như ngươi — cả đời đừng mong tầng hai!', to=1.1)], am=dict(sfx=[['trong', 3.2, 0.6]]))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-18', tieu_de='Tiên Nghịch — Tập 18: Hậu sơn', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
