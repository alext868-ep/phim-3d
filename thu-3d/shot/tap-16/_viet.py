# Sinh shot Tập 16 "Tuyết thuỷ" (Chương 31–32) theo kich-ban/tap-16.md. Chạy: python shot/tap-16/_viet.py
# Bối cảnh: 'phong-luu' (phòng VL ở Tạp Vụ Xứ, chiều đông) · 'hnp-khu' sân Tạp Vụ Xứ tuyết (bc tuyet, chum=False; hiên nhà (-6,·,-4.2), cửa (-6,·,-2.2)) · 'trong-nha' (gian kho)
#           'duong-nui' tuyết (đường hẹp dọc x, đi trái → phải) · 'bai-hoi' (MỚI B46: bãi tuyết, vách vòng cung phía sau, tâm (0,0); bóng đen vòng cung bán kính ~4, VL + VH mép TRÁI)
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
VL, VH = 'vuong-lam-15t-ao-do', 'vuong-hao-ao-da'
PV = lambda gio='chieu', **bc: dict(boicanh='phong-luu', gio=gio, bc={'cuaMo': False, **bc})
BAT = [dict(loai='vat', ten='bat', vi=[0.15, 0.79, -1.4]), dict(loai='vat', ten='bat', vi=[0.55, 0.79, -1.35]), dict(loai='vat', ten='lo-suoi', vi=[1.6, 0, -1.6], co=0.5), dict(loai='suong', vi=[0.15, 0.82, -1.4], tu=0)]
VLB = lambda **k: dict(ma=VL, hd=[ngoi([0.2, 0.45, -0.75], 180, **k)], nhin=[[0, 'nv:vh']])
VHB = lambda **k: dict(ma=VH, hd=[ngoi([0.65, 0.45, -0.75], 180, **k)], nhin=[[0, 'nv:vl']])
TVX = lambda gio='chang-vang', **bc: dict(boicanh='hnp-khu', gio=gio, bc=dict(chum=False, nhaNam=False, tuyet=True, **bc))
TUYET = lambda **k: dict(loai='tuyet', **k)
DA = dict(loai='vat', ten='tang-da', vi=[-3.0, 0, 1.2])
CHUM = dict(loai='chum', vi=[-4.6, 0.25, -2.5], co=1.6)
KHO = lambda **bc: dict(boicanh='trong-nha', gio='dem', bc={'cuaSang': '#1a2030', 'den': True, 'tuongTruoc': True, **bc})
HLS = lambda n=24: [dict(loai='vat', ten='ho-lo', vi=[-7.6 + (i % 12) * 0.28, 0.25, -1.95 - (i // 12) * 0.3]) for i in range(n)]
BH = lambda: dict(boicanh='bai-hoi', gio='dem')
VONG = [[round(4.2 * __import__('math').cos(a), 2), round(-4.2 * __import__('math').sin(a) + 0.8, 2)] for a in [0.25 + i * 0.12 for i in range(22)]]
MA_TROI = dict(loai='ma-troi', vi=[[-3, 2.4, -2], [2.5, 2.8, -3], [0.5, 3.2, -5], [-5, 2.2, 1], [4.5, 2.5, 0.5]])
VL_BD = [-4.0, 1.8]; VH_BD = [-4.7, 1.3]  # hai khối sương VL + VH đứng mép trái vòng cung
BDV = lambda **k: dict(ma=VL, hd=[dung(VL_BD, 60, **k)])
BDH = lambda **k: dict(ma=VH, hd=[dung(VH_BD, 60, **k)])
SD = lambda nv, tu=-5: dict(loai='suong-den', nv=nv, tu=tu, an=tu + 0.9)

# ---------- A. mở ----------
shot('s01', dai=3.0, **TVX('may-xam'), hu=[TUYET(manh=1.2, dat='vl', r=1.3)], nv=dict(vl=dict(ma=VL, hd=[dung([-4.5, 1.6], 30, p=dict(head=[-0.45, 0, 0]))], bieucam_co=dict(relaxed=0.6))),
     may=[dict(t=0, vi=[-0.6, 1.15, 4.0], nhin=[-4.5, 1.3, 1.6], fov=42)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm lên Ngưng Khí tầng hai, thu gần năm trăm tờ tiên phù hối lộ ở Tạp Vụ Xứ. Vương Hạo tìm tới — hỏi mượn tiên phù.')])
shot('s02', dai=2.6, **PV(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 16: Tuyết thuỷ', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. giao dịch hội ----------
shot('s03', dai=3.0, **PV(), hu=BAT, nv=dict(vl=dict(VLB(p=dict(handR=[-0.05, 0.85, 0.35], fingR='cam')), bieucam_co=dict(relaxed=0.3)), vh=VHB()), may=TD('vl', 'vh'), thoai=[noi('vl', 'vl', 0.3, 'Cần bao nhiêu?')])
shot('s04', dai=3.0, **PV(), hu=BAT, nv=dict(vh=dict(VHB(p=dict(handR=[-0.05, 0.85, 0.35], fingR='cam')), bieucam_co=dict(sad=0.4, happy=0.3)), vl=dict(VLB(), bieucam=[[1.2, dict(surprised=0.4)]])), may=TD('vh', 'vl', mo='can'),
     thoai=[noi('vh', 'vh', 0.2, 'Ít nhất… hai trăm tờ!'), nghi(None, 'Hai trăm thì ta có. Mấy tháng nay tiền hối lộ… gần năm trăm tờ.')])
shot('s05', dai=5.0, **PV(), hu=BAT, nv=dict(vh=dict(VHB(p=dict(handR=[-0.05, 0.82, 0.38], fingR='fist')), bieucam_co=dict(sad=0.6, angry=0.4)), vl=VLB()), may=TD('vh', 'vl', mo='can'),
     thoai=[noi('vh', 'vh', 0.2, 'Anh Thiết Trụ, còn hai tháng nữa là tỉ thí nội môn cuối năm. Em cũng được dự, nhưng chẳng đủ sức giành hạng… mà em không cam lòng! Cái thằng Vương Trác ấy — giờ đã Ngưng Khí tầng một đỉnh rồi, nghe nói đang thử mở tầng hai.')])
shot('s06', dai=2.6, **PV(), hu=BAT, nv=dict(vl=dict(VLB(), bieucam_co=dict(surprised=0.6)), vh=VHB()), may=[dict(t=0, kieu='can', nv='vl', doi='vh')], thoai=[noi('vl', 'vl', 0.2, 'Hắn tu nhanh thế?'), nghi(None, 'Thiên tư… quả nhiên quan trọng.')])
shot('s07', dai=4.6, **PV(), hu=BAT, nv=dict(vh=dict(VHB(p=dict(handR=[-0.08, 0.8, 0.42], fingR='fist')), bieucam_co=dict(angry=0.7)), vl=VLB()), may=TD('vh', 'vl', mo='can'), am=dict(sfx=[['cop', 0.4, 0.3]]),
     thoai=[noi('vh', 'vh', 0.3, 'Còn không phải nhờ có sư phụ tốt! Sư phụ hắn chịu bỏ vốn lớn, xin chủ nhân em một lò Tạo Hoá Đan — thứ thuốc quý nhất phái đấy, uống vào tu tiến vùn vụt.')])
shot('s08', dai=2.4, **PV(), hu=BAT, nv=dict(vl=VLB(), vh=VHB()), may=TD('vl', 'vh'), thoai=[noi('vl', 'vl', 0.2, 'Chuyện đó thì liên quan gì tới việc ngươi mượn tiên phù?')])
shot('s09', dai=5.6, **PV(), hu=BAT, nv=dict(vh=dict(ma=VH, hd=[ngoi([0.55, 0.45, -0.75], 200, p=dict(spine=[0.15, 0, 0.12]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.5, surprised=0.2)), vl=VLB()), may=[dict(t=0, kieu='can', nv='vh', doi='vl')],
     thoai=[noi('vh', 'vh', 0.2, 'Liên quan chứ! Anh ít giao du nên không biết — mỗi năm, một tháng trước tỉ thí, nội môn lén tổ chức một giao dịch hội nhỏ. Ai có bảo bối thì mang ra đổi. Nghe mấy người cũ nói — ở đó thứ gì cũng có: phi kiếm, pháp bảo, đan dược…', to=0.8)])
shot('s10', dai=3.6, **PV(), hu=BAT, nv=dict(vl=dict(VLB(p=dict(handR=[-0.05, 0.8, 0.4], fingR='chi')), bieucam=[[0.2, dict(surprised=0.5)], [1.0, dict(relaxed=0.4)]])), may=[cam(goc=-25, xa=0.75, fov=30)],
     thoai=[nghi(0.3, 'Phi kiếm, pháp bảo… ta không màng. Nhưng khẩu quyết các tầng Ngưng Khí sau này — biết đâu đổi được ở đó!'), noi('vl', 'vl', None, 'Nội môn chỉ có ngần ấy người — giao dịch với nhau thật lòng được sao?')], am=dict(sfx=[['go', 1.0, 0.15], ['go', 1.3, 0.15]]))
shot('s11', dai=5.6, **PV(), hu=BAT, nv=dict(vh=dict(VHB(p=dict(handR=[-0.1, 1.0, 0.35], fingR='chi')), bieucam_co=dict(happy=0.6)), vl=VLB()), may=TD('vh', 'vl', mo='can'),
     thoai=[noi('vh', 'vh', 0.2, 'Anh hỏi trúng chỗ rồi! Nên hội có một quy định — nói trắng ra là vé vào cửa: mỗi người phải có một viên hoá hình hoá thanh đan. Uống vào rồi, trừ phi là Trúc Cơ, không ai nhìn ra mình là ai.')])
shot('s12', dai=3.6, **PV(), hu=BAT, nv=dict(vl=VLB(), vh=dict(VHB(), bieucam_co=dict(happy=0.8))), may=TD('vl', 'vh'),
     thoai=[noi('vl', 'vl', 0.2, 'Ngươi mượn phù — là để mua thứ đan này?'), noi('vh', 'vh', None, 'Anh Thiết Trụ thông minh thật! Đan đó chủ nhân em giữ — năm nào cũng lén bán, hai trăm tiên phù một viên, giá cố định!')])
shot('s13', dai=3.6, **PV(), hu=BAT, nv=dict(vl=dict(VLB(), bieucam_co=dict(happy=0.5)), vh=dict(VHB(), bieucam_co=dict(happy=0.9))), may=TD('vl', 'vh'),
     thoai=[noi('vl', 'vl', 0.2, 'Hội này thú vị đấy. Ta cũng muốn đi xem.'), noi('vh', 'vh', None, 'Được chứ! Có đan là vào được. Lần này em muốn đổi một viên Tạo Hoá Đan — nghe nói có người mang ra bán!')])
shot('s14', dai=3.6, **PV(), hu=BAT + [dict(loai='vat', ten='bua-vang', vi=[0.25 + i * 0.09, 0.79 + (i % 2) * 0.01, -1.15], rot=[-1.5708, 0, 0.3 * i], co=1.6, tu=1.0 + i * 0.15) for i in range(4)] + [dict(loai='loe-diem', vi=[0.4, 0.82, -1.15], tu=1.0, mau='xam', co=0.2)],
     nv=dict(vl=dict(VLB(p=dict(handR=[-0.05, 0.82, 0.45], fingR='palm')))), may=[dict(t=0, vi=[0.9, 1.25, -0.6], nhin=[0.35, 0.8, -1.15], fov=38)], am=dict(sfx=[['cop', 1.0, 0.3], ['cop', 1.3, 0.2]]))
shot('s15', dai=3.4, **PV(), hu=BAT, nv=dict(vh=dict(VHB(p=dict(handR=[-0.05, 0.85, 0.4], handL=[0.05, 0.85, 0.4], fingR='cam', fingL='cam')), bieucam_co=dict(happy=1, aa=0.4)), vl=VLB()), may=TD('vh', 'vl', mo='can'),
     thoai=[noi('vh', 'vh', 0.4, 'Anh Thiết Trụ! Còn khoảng nửa tháng — tới lúc em tới đón, mình cùng đi!', to=1.1)])
shot('s16', dai=3.6, **PV('chang-vang'), hu=BAT, nv=dict(vl=dict(ma=VL, hd=[ngoi([0.2, 0.45, -0.75], 180)], nhin=[[0, [1.6, 0.3, -1.6]]], bieucam=[[2.2, dict(happy=0.5)]])), may=[cam(goc=-35, xa=0.9, fov=30)],
     thoai=[nghi(0.3, 'Nếu thật có khẩu quyết — ta nhất định phải có. Nhưng ta không còn gì đáng giá để đổi… Linh tuyền. Thứ này chắc hấp dẫn người ta lắm. Có đan che — chẳng ai biết ta là ai.')])
# ---------- C. tuyết thuỷ ----------
shot('s17', dai=4.0, **TVX(), hu=[TUYET(manh=0.6), dict(loai='dan-luc', vat='tang-da', vi=[-3.0, 0, 1.2], tu=0.2, len=0.5, cao=0.5, roi=2.0), dict(loai='vat-bay', ten='bat', duong=[[2.6, -5.6, 0.3, -1.8], [3.0, -4.6, 1.15, 0.35]], cung=0.2, xoay=0)],
     nv=dict(vl=dict(ma=VL, hd=[tt([-4.8, 0.6], 80, handR=[-0.1, 1.2, 0.5], fingR='sword'), tt([-4.8, 0.6], 80, t0=2.5, handL=[0.2, 1.05, 0.45], fingL='cam')], nhin=[[0, [-3.0, 0.8, 1.2]], [2.5, [-5.6, 0.4, -1.8]]])),
     may=[dict(t=0, vi=[-6.5, 1.6, 4.2], nhin=[-3.8, 0.9, 0.9], fov=44)], thoai=[dan(0.3, 'Trong mộng cảnh, cậu đã luyện dẫn lực thuật không dưới vạn lần. Hồ lô — mười lần thành mười. Vật nhỏ — vẫy tay là bay tới.')])
shot('s18', dai=3.6, **TVX(), hu=[TUYET(manh=0.8)], nv=dict(vl=dict(ma=VL, hd=[dung([-6.0, -1.9], 0, 'sau', cao=0.25)], nhin=[[0, [-6, 4, 6]]], bieucam_co=dict(angry=0.3, sad=0.3))), may=[cam(goc=-25, xa=1.0, fov=32)],
     thoai=[nghi(0.3, 'Từ khi lên tầng hai… linh tuyền yếu đi. Không nhiều, uống nhiều thì bù được — nhưng nếu càng lên cao… một ngày nào đó nó mất hẳn tác dụng?')])
shot('s19', dai=3.6, **TVX(), hu=[TUYET(manh=0.8)], nv=dict(vl=dict(ma=VL, hd=[dung([-6.0, -1.9], 0, 'sau', cao=0.25)], nhin=[[0, [-6, 2, 4]], [2.4, [-5.5, 0, 1.0]]], bieucam=[[2.4, dict(surprised=0.4)]])), may=[cam(goc=25, xa=0.75, fov=30)],
     thoai=[nghi(0.3, 'Sương tốt nhất — nhưng gom quá chậm, mùa đông lại không có. Chỉ nước suối là dễ… Phải chuẩn bị thứ thay thế từ sớm.')])
shot('s20', dai=6.0, **TVX(), hu=[TUYET(manh=0.7), CHUM, dict(loai='rong-tuyet', tu=0.8, den=5.6, tu_vung=[-7.5, -2.5, 0.2, 3.6], vao=[-4.6, 1.6, -2.5], cao=3.0)],
     nv=dict(vl=dict(ma=VL, hd=[dung([-3.8, -1.4], -30), tt([-3.8, -1.4], -30, t0=0.6, handL=[0.35, 1.2, 0.4], handR=[-0.35, 1.2, 0.4], fingL='palm', fingR='palm'), tt([-3.8, -1.4], -60, t0=3.6, handL=[0.2, 1.3, 0.5], handR=[-0.45, 1.2, 0.3], fingL='palm', fingR='palm')],
     nhin=[[0, [-5, 0.5, 1.8]], [2.5, [-5, 3.0, 1.0]], [4.6, [-4.6, 1.6, -2.5]]], bieucam_co=dict(angry=0.3))), cham=[[1.2, 5.0, 0.5]],
     may=[dict(t=0, vi=[-0.8, 1.8, 5.6], nhin=[-4.8, 1.8, 0.2], fov=52)], am=dict(sfx=[['gio-manh', 0.8, 0.3, 4.5], ['chuong-cao', 1.2, 0.1, 3.5]], nhac='huyen', nhac_to=0.35))
shot('s21', dai=3.0, **TVX(), hu=[TUYET(manh=0.5), CHUM, dict(loai='vat', ten='bao-tai', vi=[-4.6, 1.55, -2.5], co=1.6)], may=[dict(t=0, vi=[-4.0, 2.4, -1.7], nhin=[-4.6, 1.4, -2.5], fov=40)])
shot('s22', dai=4.4, **TVX(), hu=[TUYET(manh=0.5), CHUM, dict(loai='hoa-cau', nv='vl', tay='tayP', tu=3.0, den=4.4), dict(loai='lua-ngon', nv='vl', tu=1.2, den=1.4), dict(loai='lua-ngon', nv='vl', tu=2.0, den=2.15)],
     nv=dict(vl=dict(ma=VL, hd=[tt([-4.0, -1.6], -60, handR=[-0.15, 1.05, 0.4], fingR='palm', handL=[0.1, 1.1, 0.3], fingL='sword')], nhin=[[0, 'nv:vl:tayP']], bieucam=[[0, dict(angry=0.4)], [2.4, dict(sad=0.4, angry=0.5)], [3.2, dict(surprised=0.6, happy=0.5)]])), cham=[[3.0, 3.4, 0.4]],
     may=[cam(bo='tayP', goc=-40, xa=0.75, cao=0.15, fov=34)], hk=dict(toc=[0, 2.8, 0.5, 0.5]), am=dict(sfx=[['tach', 1.2, 0.2], ['tach', 2.0, 0.2], ['no', 3.0, 0.2]]))
shot('s23', dai=3.6, **TVX(), hu=[TUYET(manh=0.5), CHUM, dict(loai='hoa-cau', nv='vl', tay='tayP', tu=0, den=3.6, nem=[0.5, -4.6, 1.75, -2.5]), dict(loai='hoi-nuoc', vi=[-4.6, 1.7, -2.5], tu=1.0, r=0.8)],
     nv=dict(vl=dict(ma=VL, hd=[tt([-4.0, -1.6], -60, handR=[-0.15, 1.05, 0.4], fingR='palm'), tt([-4.0, -1.6], -60, t0=0.5, handR=[-0.3, 1.3, 0.5], fingR='palm')], bieucam=[[1.2, dict(happy=0.5)]])), may=[dict(t=0, vi=[-2.8, 2.3, -0.4], nhin=[-4.5, 1.3, -2.4], fov=44)], am=dict(sfx=[['tach', 1.0, 0.5], ['nuoc', 1.0, 0.3, 2.5]]))
shot('s24', dai=2.6, **TVX(), hu=[TUYET(manh=0.5), CHUM, dict(loai='hoi-nuoc', vi=[-4.6, 1.7, -2.5], tu=-2, r=0.8)], nv=dict(vl=dict(ma=VL, hd=[tt([-4.0, -1.6], -60, handR=[-0.05, 1.55, 0.15], fingR='palm', spine=[0.2, 0, 0])], bieucam_co=dict(sad=0.5, aa=0.5))), may=[cam(goc=-25, xa=0.8, fov=30)],
     thoai=[nghi(0.5, 'Dùng liền hai phép… mệt thật.')])
shot('s25', dai=4.0, **TVX(), hu=[TUYET(manh=0.4), CHUM, dict(loai='loe-diem', vi=[-4.6, 1.7, -2.5], tu=0.6, mau='lam', co=0.6), dict(loai='khoi', vi=[-4.0, 0.25, -2.2], tu=0)], nv=dict(vl=dict(ma=VL, hd=[tt([-4.0, -1.9], -60, handR=[-0.3, 1.45, 0.45], fingR='cam', spine=[0.2, 0, 0])], cam=[['hat-chau-so', 'rightHand', dict(den=0.6)]])),
     may=[dict(t=0, vi=[-3.6, 2.3, -1.2], nhin=[-4.5, 1.4, -2.5], fov=40)], hk=dict(toc=[1.2, 3.6, 0.5, 0.5]), thoai=[dan(0.3, 'Ngâm nước suối — nửa nén nhang là cực hạn. Cậu đã thử: ngâm lâu hơn bao nhiêu, hiệu quả cũng vậy.')])
shot('s26', dai=4.0, **TVX(), hu=[TUYET(manh=0.4), CHUM, dict(loai='to-linh-khi', nv='vl', tu=1.2, den=3.0, tu_vung=[-4.4, -3.6, -2.2, -1.6])], nv=dict(vl=dict(ma=VL, hd=[tt([-4.0, -1.9], -60, handR=[-0.02, 1.25, 0.17], fingR='cam'), tt([-4.0, -1.9], -60, t0=1.6)], cam=[['bat', 'rightHand', dict(den=1.6)]], bieucam=[[1.6, dict(blink=1)], [2.8, dict(happy=0.7)]])),
     may=[cam(goc=45, xa=1.0, fov=32)], thoai=[noi('vl', 'vl', 2.8, 'Hơn nước suối nhiều… nhưng vẫn kém sương. Dùng được!')])
shot('s27', dai=4.6, **TVX('dem'), hu=[TUYET(manh=0.3), CHUM, dict(loai='rong-tuyet', tu=0.3, den=2.4, tu_vung=[-8, -3, 1, 4], vao=[-4.6, 1.6, -2.5], cao=2.2), dict(loai='rong-tuyet', tu=2.4, den=4.6, tu_vung=[-8, -3, 1, 4], vao=[-4.6, 1.6, -2.5], cao=2.6), dict(loai='den-long', vi=[-5.2, 2.2, -2.15])] + HLS(24),
     nv=dict(vl=dict(ma=VL, hd=[tt([-3.6, -1.2], -40, handL=[0.35, 1.2, 0.4], handR=[-0.35, 1.2, 0.4], fingL='palm', fingR='palm')])), may=[dict(t=0, vi=[-0.4, 2.2, 3.8], nhin=[-5.2, 1.0, -0.5], fov=48)], hk=dict(toc=[0, 4.6, 0.5, 0.5]),
     thoai=[dan(0.3, 'Cả đêm. Đến khi tuyết trong sân sạch trơn…')])
shot('s28', dai=3.6, boicanh='hnp-khu', gio='sang-suong', bc=dict(chum=False, nhaNam=False), hu=HLS(48) + [dict(loai='vat', ten='ho-lo', vi=[-5.0 + (i % 8) * 0.28, 0.0, -1.2 - (i // 8) * 0.3]) for i in range(24)],
     nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-4.6, -1.55], huong=10, cao=0.25)], bieucam_co=dict(happy=0.4, sad=0.3))), may=[dict(t=0, vi=[-1.5, 2.4, 4.0], nhin=[-5.5, 0.5, -1.6], fov=46)],
     thoai=[dan(0.3, '…mấy ngày sau, cậu có vài trăm hồ lô tuyết thuỷ. Sợ linh khí lan ra, cậu không dám dùng chum lớn.')])
S[-1]['hk'] = dict(loc='saturate(0.9)')
shot('s29', dai=4.0, **KHO(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0.2, -0.3], huong=90, p=dict(handR=[-0.02, 0.98, 0.17], fingR='cam', head=[-0.35, 0, 0])), dict(hd='toa-thien', t0=1.6, vi=[0.2, -0.3], huong=90)], cam=[['ho-lo', 'rightHand', dict(den=1.6)]], bieucam=[[1.6, dict(blink=1)]])),
     hu=[dict(loai='to-linh-khi', nv='vl', tu=1.6, den=4.0, tu_vung=[-0.6, 1.0, -1.0, 0.4], mau=[0.75, 0.9, 1])] + [dict(loai='vat', ten='ho-lo', vi=[0.8 + (i % 4) * 0.2, 0, -0.9 + (i // 4) * 0.2]) for i in range(8)], may=[cam(goc=45, xa=1.2, fov=34)],
     thoai=[dan(0.3, 'Tầng hai cần linh khí gấp mấy lần tầng một. Chín tháng trong mộng cảnh… linh khí nhiều thêm — nhưng chưa đủ.')])
# ---------- D. đêm tuyết tới hội ----------
shot('s30', dai=3.4, **TVX('dem'), hu=[TUYET(manh=1.0), dict(loai='than-thuc', nv='vl', tu=1.6), dict(loai='den-long', vi=[-5.2, 2.2, -2.15])], nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-5.6, -1.6], huong=10, cao=0.25), dict(hd='ngoi-bet', t0=1.6, vi=[-5.6, -1.6], huong=10, cao=0.25, p=dict(head=[-0.2, 0.3, 0]))])),
     may=[dict(t=0, vi=[-3.0, 1.5, 2.6], nhin=[-5.6, 0.8, -1.5], fov=44)], chu=[dict(text='Ngày hẹn — nửa đêm', kieu='goc', tu=0.2, den=3.4)])
shot('s31', dai=3.0, **TVX('dem'), hu=[TUYET(manh=1.0)], nv=dict(vh=dict(ma=VH, hd=[dung([-1.5, 1.2], -100, p=dict(spine=[0.2, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.4, aa=0.5)), vl=dict(ma=VL, hd=[dung([-4.8, -0.6], 70)])), may=[dict(t=0, kieu='can', nv='vh', doi='vl')],
     thoai=[noi('vh', 'vh', 0.2, 'Chủ nhân luyện đan chậm, em khó khăn lắm mới trốn ra được. Đi mau — hội sắp bắt đầu!', to=1.1)])
DN = lambda: dict(boicanh='duong-nui', gio='dem', bc=dict(tuyet=True))
shot('s32', dai=4.0, **DN(), hu=[TUYET(manh=1.0)], nv=dict(vh=dict(ma=VH, hd=[di([-4, 0.2], [0.8, 0.2], 0, 2.0, chuky=0.75), tt([0.9, 0.3], 90, t0=2.0, spine=[0, 0, 0.3], handL=[0.45, 1.3, 0.2], handR=[-0.45, 1.3, 0.2], fingL='palm', fingR='palm'), di([0.9, 0.2], [3.5, 0.2], 2.8, 4.0, chuky=0.75)], bieucam_co=dict(sad=0.6, aa=0.4)),
     vl=dict(ma=VL, hd=[di([-5.6, 0.2], [1.8, 0.2], 0, 4.0, chuky=0.6)], bieucam_co=dict(relaxed=0.4))), may=[dict(t=0, vi=[-0.5, 1.6, 4.6], nhin=[-0.5, 1.0, 0.0], fov=48)],
     thoai=[noi('vh', 'vh', 0.2, 'Cái thời tiết chết tiệt… tuyết rơi lắm thế. Tiểu gia mà ngã xuống khe thì làm ma cũng đi đòi công đạo!')])
shot('s33', dai=2.6, **DN(), hu=[TUYET(manh=1.0)], nv=dict(vl=dict(ma=VL, hd=[dung([1.8, 0.2], 90, p=dict(head=[-0.3, 0, 0]))], bieucam_co=dict(happy=0.5))), may=[cam(goc=-30, xa=0.8, fov=30)], thoai=[nghi(0.3, 'Thời tiết thế này lại tốt. Xong hội — lại gom được khối tuyết thuỷ.')])
DAN = [['dan-xanh', 'rightHand', dict(pos=[-0.04, 0.02, 0.03])]]
shot('s34', dai=4.0, **DN(), hu=[TUYET(manh=0.8)], nv=dict(vh=dict(ma=VH, hd=[tt([3.0, 0.2], -90, handR=[-0.05, 1.0, 0.45], fingR='cam', spine=[0.1, 0, 0])], cam=DAN, nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.4)), vl=dict(ma=VL, hd=[dung([2.0, 0.2], 90)])), may=TD('vh', 'vl', mo='can'),
     thoai=[noi('vh', 'vh', 0.3, 'Sắp tới rồi — hôm trước em có tới một lần, rẽ mấy khúc nữa là tới. Mình uống đan trước — đừng để ai nhận ra.', to=0.7)])
shot('s35', dai=4.6, **DN(), hu=[TUYET(manh=0.8), dict(loai='suong-den', nv='vh', tu=0.8)], nv=dict(vh=dict(ma=VH, hd=[tt([3.0, 0.2], -90, handR=[-0.02, 1.25, 0.17], fingR='cam', head=[-0.3, 0, 0]), dung([3.0, 0.2], -90, t0=0.7)], cam=[['dan-xanh', 'rightHand', dict(den=0.6)]])), cham=[[0.6, 2.6, 0.5]],
     may=[dict(t=0, vi=[1.4, 1.5, 1.6], nhin=[3.0, 1.1, 0.2], fov=40)], am=dict(sfx=[['no', 0.8, 0.3], ['huyen-ao', 0.8, 0.2, 2.0]]), thoai=[noi('bdvh', None, 3.0, 'Thế nào — nhận ra ta là ai không?', to=0.9)])
shot('s36', dai=3.0, **DN(), hu=[TUYET(manh=0.8), SD('vh'), dict(loai='than-thuc', nv='vl', tu=0.2), dict(loai='suong-den', nv='vl', tu=2.3)], nv=dict(vl=dict(ma=VL, hd=[dung([2.0, 0.2], 90), tt([2.0, 0.2], 90, t0=1.8, handR=[-0.02, 1.25, 0.17], fingR='cam', head=[-0.3, 0, 0])], cam=[['dan-xanh', 'rightHand', dict(tu=1.6, den=2.2)]], bieucam=[[1.0, dict(happy=0.7)]]), vh=dict(ma=VH, hd=[dung([3.0, 0.2], -90)])),
     may=[cam(goc=-30, xa=1.0, fov=32)], thoai=[noi('vl', 'vl', 0.9, 'Thứ đan này thần thật!')])
shot('s37', dai=2.6, **DN(), hu=[TUYET(manh=0.8), SD('vh'), SD('vl')], nv=dict(vl=dict(ma=VL, hd=[di([2.0, 0.2], [6.0, 0.2], 0, 2.6)]), vh=dict(ma=VH, hd=[di([3.0, 0.2], [7.0, 0.2], 0, 2.6)])), may=[dict(t=0, vi=[0.0, 1.6, 3.6], nhin=[5.0, 1.0, 0.0], fov=46)], hk=dict(fade_ra=0.5))
BONG = lambda **k: dict(loai='dam-bong', vi=VONG, **k)
shot('s38', dai=5.0, **BH(), hu=[TUYET(manh=0.6), MA_TROI, BONG(), SD('vl'), SD('vh')], nv=dict(vl=dict(ma=VL, hd=[di([-7.5, 3.0], VL_BD, 0, 3.0)]), vh=dict(ma=VH, hd=[di([-8.2, 2.6], VH_BD, 0, 3.0)])),
     may=[dict(t=0, vi=[0.5, 1.4, 5.0], nhin=[0, 0.9, -0.5], fov=52, den=dict(nhin=[0, 1.8, -2], fov=56))], am=dict(nen=[['gio', 0.35]], nhac='im'))
# ---------- E. hội bắt đầu ----------
BD_CT = dict(ma='de-tu-hnp', hd=[di([2.8, -2.6], [0.4, 0.2], 0, 1.4), dung([0.4, 0.2], 180, t0=1.4)])
shot('s39', dai=4.0, **BH(), hu=[TUYET(manh=0.5), MA_TROI, BONG(), dict(loai='suong-den', nv='ct', tu=-5)], nv=dict(ct=BD_CT), may=[dict(t=0, vi=[-2.0, 1.5, 3.6], nhin=[0.4, 1.2, 0.2], fov=42)],
     thoai=[noi('bd', None, 1.4, 'Giờ đã tới. Lần này vẫn do ta chủ trì — quy củ như cũ. Ta mở màn trước.')], am=dict(sfx=[['cop', 1.2, 0.15]]))
shot('s40', dai=4.6, **BH(), hu=[TUYET(manh=0.4), BONG(), dict(loai='suong-den', nv='ct', tu=-5), dict(loai='vat', ten='kiem-bac', vi=[0.55, 1.25, 0.6], rot=[0, 0, 1.5708]), dict(loai='loe-diem', vi=[0.55, 1.25, 0.6], tu=0.3, mau='trang', co=0.35)],
     nv=dict(ct=dict(ma='de-tu-hnp', hd=[dung([0.4, 0.2], 180)])), may=[dict(t=0, vi=[1.1, 1.35, 1.6], nhin=[0.55, 1.25, 0.6], fov=36)], am=dict(sfx=[['keng', 0.3, 0.4]]),
     thoai=[noi('bd', None, 0.6, 'Thanh phi kiếm này không phải của Kiếm Linh Các — tại hạ tình cờ có được, uy lực cũng tạm. Ta chỉ đổi linh phù — năm trăm tờ!')])
shot('s41', dai=3.6, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(chom=[2.0, 3.6]), dict(loai='suong-den', nv='ct', tu=-5)], nv=dict(ct=dict(ma='de-tu-hnp', hd=[dung([0.4, 0.2], 180)])), may=[dict(t=0, vi=[0, 2.6, 6.5], nhin=[0, 1.0, -0.5], fov=50)], am=dict(nen=[['gio', 0.3]]))
shot('s42', dai=4.0, **BH(), hu=[TUYET(manh=0.4), BONG(), dict(loai='vat', ten='ngoc-phu', vi=[1.2, 1.35, 0.0]), dict(loai='loe-diem', vi=[1.2, 1.35, 0.0], tu=0.4, mau='lam', co=0.6)], may=[dict(t=0, vi=[2.2, 1.4, 1.6], nhin=[1.2, 1.3, 0.0], fov=38)],
     thoai=[noi('bd2', None, 0.6, 'Ngọc phù hạ giai — dùng được ba lần, phép giống địa liệt. Chỉ đổi mười viên Đoạt Linh Đan.')], am=dict(sfx=[['chuong-cao', 0.4, 0.2]]))
shot('s43', dai=3.0, **BH(), hu=[TUYET(manh=0.4), dict(loai='dam-bong', vi=[[-3.2, 2.2], [-2.6, 2.6]], chom=[0.2, 0.9]), BONG(), SD('vl'), SD('vh')], nv=dict(vl=BDV(), vh=BDH()), may=[dict(t=0, vi=[-1.2, 1.4, 4.2], nhin=[-3.0, 1.2, 2.2], fov=42)],
     thoai=[noi('bd3', None, 0.1, 'Ta đổi!'), noi('bd2', None, None, 'Ta trả mười hai viên!'), dan(None, 'Tranh nhau một món — giá cao thì được.', to=0.7)])
shot('s44', dai=3.6, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(chom=[0.6, 3.0]), dict(loai='vat', ten='ho-lo', vi=[0.6, 1.3, 0.2]), dict(loai='loe-diem', vi=[-0.6, 1.5, 0.6], tu=1.2, mau='vang', co=0.4)], may=[dict(t=0, vi=[0.4, 1.8, 5.0], nhin=[0, 1.1, 0], fov=46)],
     hk=dict(toc=[0, 3.6, 0.6, 0.6]), am=dict(nen=[['dam-dong', 0.25]]))
shot('s45', dai=5.0, **BH(), hu=[TUYET(manh=0.4), dict(loai='dam-bong', vi=[[0.6, 0.6, 1.55]]), BONG()], may=[dict(t=0, vi=[1.8, 1.4, 2.6], nhin=[0.6, 1.1, 0.6], fov=40)],
     thoai=[noi('bd', None, 0.3, 'Ta… có một pháp thuật, tầng hai là tu được… giấu tu vi trong thời gian ngắn, dưới Trúc Cơ không phát hiện ra… Ta biết nó… vô dụng… ta chỉ đổi mười… à… năm viên Đoạt Linh Đan thôi.', to=0.7)])
shot('s46', dai=3.6, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(rung=[0.2, 2.6]), dict(loai='dam-bong', vi=[[0.6, 0.6, 1.55]])], may=[dict(t=0, vi=[0, 2.4, 6.2], nhin=[0, 1.0, -0.5], fov=50)], am=dict(sfx=[['cuoi-xa', 0.2, 0.4, 2.4]]),
     thoai=[dan(0.6, 'Nội môn sống nhờ tu vi — tu vi càng cao đãi ngộ càng tốt. Ai rảnh mà đi giấu tu vi? Lại còn chỉ giấu được một lúc — mà đòi tới năm viên đan.')])
shot('s47', dai=2.6, **BH(), hu=[TUYET(manh=0.4), dict(loai='dam-bong', vi=[[0.6, 0.6, 1.5]]), BONG()], may=[dict(t=0, vi=[1.6, 1.3, 2.2], nhin=[0.6, 1.0, 0.6], fov=38)])
shot('s48', dai=2.6, **BH(), hu=[TUYET(manh=0.4), BONG(), SD('vl'), SD('vh'), dict(loai='dam-bong', vi=[[0.6, 0.6, 1.55]])], nv=dict(vl=dict(ma=VL, hd=[di(VL_BD, [-3.3, 1.5], 0.2, 0.9)]), vh=BDH()),
     may=[dict(t=0, vi=[-1.0, 1.4, 3.6], nhin=[-3.0, 1.2, 1.4], fov=42)], thoai=[noi('bdvl', None, 1.0, 'Năm viên Đoạt Linh Đan — ta đổi.', to=1.0)])
shot('s49', dai=4.0, **BH(), hu=[TUYET(manh=0.3), SD('vl'), dict(loai='vat', ten='ngoc-gian', vi=[-3.1, 1.3, 1.65], rot=[0.3, 0.6, 0]), dict(loai='ngoc-gian', nv='vl', tu=0.8, den=3.0)], nv=dict(vl=dict(ma=VL, hd=[dung([-3.3, 1.5], 60)])), cham=[[0.8, 2.6, 0.5]],
     may=[dict(t=0, vi=[-2.3, 1.75, 2.4], nhin=[-3.2, 1.45, 1.5], fov=38)], am=dict(sfx=[['chuong-cao', 0.8, 0.15, 2.5], ['huyen-ao', 0.8, 0.2, 2.0]]), thoai=[nghi(2.8, 'Với người khác — vô dụng. Với ta… rất có ích.')])
# ---------- F. kết ----------
BD_KIEU = dict(loai='dam-bong', vi=[[0.5, 0.5, 1.75]])
shot('s50', dai=4.0, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(), dict(loai='vat', ten='hop-dan', vi=[0.75, 1.3, 0.85]), dict(loai='loe-diem', vi=[0.75, 1.36, 0.85], tu=1.4, mau='vang', co=0.5), dict(loai='dam-bong', vi=[[0.5, 0.5, 1.75]])],
     may=[dict(t=0, vi=[1.6, 1.2, 3.0], nhin=[0.6, 1.3, 0.6], fov=42)], thoai=[noi('bd3', None, 0.6, 'Tạo Hoá Đan — một viên. Ai muốn — tự ra giá!', to=1.1)], am=dict(sfx=[['chuong', 1.4, 0.2, 2.0]]))
shot('s51', dai=2.6, **BH(), hu=[TUYET(manh=0.4), SD('vh'), SD('vl'), BONG()], nv=dict(vh=dict(ma=VH, hd=[dung(VH_BD, 60), di(VH_BD, [-3.9, 0.9], 0.2, 0.7)]), vl=BDV()), may=[dict(t=0, vi=[-2.4, 1.3, 3.2], nhin=[-4.2, 1.2, 1.1], fov=42)],
     thoai=[noi('bdvh', None, 0.4, 'Hai mươi viên Đoạt Linh Đan!', to=1.3)])
shot('s52', dai=3.6, **BH(), hu=[TUYET(manh=0.4), MA_TROI, BONG(chom=[0.2, 3.6], rung=[0.2, 3.6])], may=[dict(t=0, vi=[0, 2.2, 6.0], nhin=[0, 1.2, -0.5], fov=50)], am=dict(nen=[['dam-dong', 0.4]]),
     thoai=[noi('bd3', None, 0.2, 'Một nghìn tiên phù — thêm một phi kiếm!', to=1.2), noi('bd2', None, None, 'Ba mươi đan, thêm năm trăm phù!', to=1.2), noi('bd', None, None, 'Ngọc phù, phi kiếm, mười đan, năm trăm phù!', to=1.2)])
shot('s53', dai=5.0, boicanh='mong-canh', gio='dem', hu=[dict(loai='to-linh-khi', nv='at', tu=0, den=5, tu_vung=[-6, 6, -6, 6], mau=[1, 0.9, 0.5])], nv=dict(at=dict(ma='de-tu-hnp', hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))),
     may=[cam('at', goc=30, xa=2.0, cao=0.2, fov=38)], hk=dict(loc='sepia(0.3)', fade_vao=0.3, fade_ra=0.3),
     thoai=[dan(0.2, 'Tạo Hoá Đan lưu trong người hai tháng — suốt hai tháng ấy, tốc độ hấp thu linh khí tăng gấp mấy lần. Cả đời, một đệ tử thường chỉ có hai dịp nhận nó: lên áo đen — một viên; lên áo tím — hai viên.')])
shot('s54', dai=2.6, **BH(), hu=[TUYET(manh=0.4), SD('vl'), BONG(chom=[0, 2.6])], nv=dict(vl=BDV()), may=[dict(t=0, vi=[-2.8, 1.6, 3.2], nhin=[-4.0, 1.2, 1.8], fov=40)],
     thoai=[nghi(0.3, 'Tạo Hoá Đan… ta không cần. Giá đã cao thế này — Vương Hạo e là không có phần.')])
shot('s55', dai=3.0, **BH(), hu=[TUYET(manh=0.4), SD('vh'), dict(loai='dam-bong', vi=[[-3.9, 0.9, 1.7]], rung=[0, 3.0])], may=[dict(t=0, vi=[-2.6, 1.4, 2.6], nhin=[-3.9, 1.2, 0.9], fov=40)], am=dict(sfx=[['tim', 0.2, 0.3, 2.5]]))
shot('s56', dai=4.6, **BH(), hu=[TUYET(manh=0.6), MA_TROI, BONG(), dict(loai='vat', ten='hop-dan', vi=[0.75, 1.3, 0.85]), dict(loai='loe-diem', vi=[0.75, 1.36, 0.85], tu=0, mau='vang', co=0.4), BD_KIEU],
     may=[dict(t=0, vi=[3.0, 1.6, 5.0], nhin=[0.5, 1.3, 0.5], fov=46, den=dict(fov=42.3))], thoai=[noi('bdvh', None, 0.8, 'Hai trăm ba mươi viên——!!', to=1.4)],
     chu=[dict(text='Tập sau: Khẩu quyết', kieu='giua', tu=3.4, den=4.6)], hk=dict(fade_ra=0.5), am=dict(sfx=[['trong', 3.2, 0.6]], nhac='cang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-16', tieu_de='Tiên Nghịch — Tập 16: Tuyết thuỷ', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
