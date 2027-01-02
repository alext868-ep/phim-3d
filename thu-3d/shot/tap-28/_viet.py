# Sinh shot Tập 28 "Kiếp tới" (Chương 62) theo kich-ban/tap-28.md. Chạy: python shot/tap-28/_viet.py
# Núi đen: đáy = y − 0.9·co; vòm màn sáng r=30 (đỉnh y=30) → co 26 chạm vòm ở y≈54, phình ×10 chạm ở y≈264.
# Bối cảnh: 'mong-canh' sáng (Tư Đồ Nam giảng) · 'trong-nha' rạng sáng · 'hnp-khu' (hiên gian nội môn cũ (16.2,·,-1.9)) · 'dai-dien' (ghế chủ vị (0.1, 0.4, -3.8))
#   · 'thuong-tung' (thạch đài (0,·,0); tám bạch ngọc cao 6.5 ở bán kính 10, góc i/8·2π+0.39; cầu đá x −40…−8) — trời rộng: Phác Nam Tử PHẢI CAO (+x), người Hằng Nhạc TRÁI THẤP.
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
def nghi(at, text): return noi('vl', 'vl', at, text, nghi=True)
def vl(at, text, **k): return noi('vl', 'vl', at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
def pnt(at, text, nv='pnt', **k): return noi('pnt', nv, at, text, **k)
VL, CM, PNT, LVC, LPN, TCTL = 'vuong-lam-20t-ao-do', 'chuong-mon', 'phac-nam-tu', 'luu-van-cu', 'lao-phu-nhan-ket-dan', 'cam-bao-lao'
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
MC = dict(boicanh='mong-canh', gio='sang')
QD = lambda **k: dict({'loai': 'quang-do', 'vi': [0, 5, -6], 'r': 3}, **k)
MAY_MC = [dict(t=0, vi=[1.8, 0.9, 3.0], nhin=[0, 1.5, -3], fov=52)]
MAY_QD = [dict(t=0, vi=[0.6, 2.0, 0.5], nhin=[0, 4.6, -6], fov=44)]
VLm = lambda *hd, **k: dict(dict(ma=VL, hd=list(hd) or [dict(hd='toa-thien', vi=[0, 0], huong=0)]), **k)
GIUONG = [-0.9, -1.2]
CU = lambda gio='sang-suong': dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': '#cfe0f0', 'den': False, 'tuongTruoc': True})
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
HIEN = [16.2, -1.6]
HK = lambda gio='sang': dict(boicanh='hnp-khu', gio=gio, bc=dict(nhaNam=False))
DA = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
TT = lambda gio='sang', **bc: dict(boicanh='thuong-tung', gio=gio, bc=dict(cau=True, **bc), dienanh=DA)
TTX = lambda **bc: TT('may-xam', **bc)
PNT_V = [26, 0]; PNT_CAO = 24
PNTd = lambda *hd, **k: dict(dict(ma=PNT, co=1.35, hd=list(hd) or [dung(PNT_V, -90, 'sau', cao=PNT_CAO)], bieucam_co=dict(angry=0.3)), **k)
# tám bạch ngọc: đỉnh cao 6.5; LVC (i=0) & LPN (i=7) phía phải (+x, hướng PNT)
NGOC = [[round(math.cos(i / 8 * 6.283 + 0.39) * 10, 2), round(math.sin(i / 8 * 6.283 + 0.39) * 10, 2)] for i in range(8)]
HUONG_NGOAI = lambda q: round(math.degrees(math.atan2(q[0], q[1])), 1)
NGOI_NGOC = lambda i, **k: dict(hd='toa-thien', vi=NGOC[i], cao=6.5, huong=90 if i in (0, 7) else HUONG_NGOAI(NGOC[i]), **k)
TC_MAU = [None, [0.8, 0.8, 0.85], [0.55, 0.5, 0.45], [0.6, 0.65, 0.75], [0.7, 0.6, 0.5], [0.5, 0.55, 0.5]]
def TC_NGOC(bo=()):
    d = {}
    for j, i in enumerate(range(1, 7)):
        if i in bo: continue
        d[f'tc{i}'] = dict(ma=TCTL, mau=TC_MAU[j % 6], hd=[NGOI_NGOC(i)], bieucam_co=dict(sad=0.6, angry=0.3))
    return d
VOM = lambda **k: dict({'loai': 'man-sang', 'vi': [0, 0, 0], 'r': 30, 'tu': -5, 'mau': None}, **k)
NUI_TREO = lambda **k: dict({'loai': 'nui-den', 'duong': [[0, 14, 75, 0, 26]]}, **k)
COT = [dict(loai='cot-sang', a=[q[0], 6.6, q[1]], b=[q[0] * 0.25, 29, q[1] * 0.25], r0=0.35, r1=0.7) for q in NGOC]
MAY_TROI = [dict(t=0, vi=[-24, 4, 34], nhin=[6, 20, 0], fov=60)]
LB = [dict(t=0, vi=[-30, 4, 44], nhin=[6, 36, 0], fov=62)]

# ĐOẠN A — MỞ
shot('s01', dai=3.4, **MC, hu=[QD(tu=0, r=3)], nv=dict(vl=VLm(dung([0, 0], 0))), may=MAY_MC, hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.2)],
     thoai=[dan(0.2, 'Vương Lâm lật ngược chén trà của sư phụ, tra ra hết âm mưu — rồi một chưởng giết Tôn Đại Trụ. Tư Đồ Nam dặn: muốn Trúc Cơ, phải chuẩn bị thật nhiều sương.')])
shot('s02', dai=2.6, **TT(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 28: Kiếp tới', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — TƯ ĐỒ NAM GIẢNG
shot('s03', dai=6.0, **MC, hu=[QD(tu=0, noi=[[0.2, 6]]), dict(loai='to-linh-khi', nv='vl', tu=3.0)], nv=dict(vl=VLm()), may=MAY_MC,
     thoai=[tdn(0.2, 'Linh động kỳ — tức là Ngưng Khí của các ngươi. Dùng linh khí trời đất cải biến thể chất — tất cả là để chuẩn bị cho Trúc Cơ.')])
shot('s04', dai=5.0, **MC, hu=[QD(tu=-5, noi=[[0.2, 5]])], nv={}, may=MAY_QD, thoai=[tdn(0.2, 'Giờ ngươi đã có thể xung kích Trúc Cơ. Nhưng ta khuyên — tốt nhất tới tầng mười lăm rồi hãy Trúc Cơ.')])
shot('s05', dai=7.0, **MC, hu=[QD(tu=-5, r=2.4, noi=[[1.2, 7]])], nv=dict(vl=VLm()), may=MAY_MC,
     thoai=[tdn(0.4, 'Tư chất ngươi vốn kém. Mấy chục năm nay ta tốn nguyên anh tinh hoa cải tạo cho ngươi — chuyện nghịch thiên thế này, nếu nhục thân ta còn thì miễn cưỡng làm được; giờ thì chỉ khiến tư chất ngươi khá hơn một chút — không viên mãn được.')])
shot('s05b', dai=1.2, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[QD(tu=-5, vi=[0, 1.2, 0], r=1.6)], nv=dict(vl=VLm()), may=[cam(goc=30, xa=2.0, fov=40)], hk=VA())
shot('s06', dai=2.4, **MC, hu=[QD(tu=-5)], nv=dict(vl=VLm(dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(head=[0.35, 0, 0])))), may=[cam(goc=-20, xa=0.8, fov=30)])
shot('s07', dai=5.6, **MC, hu=[QD(tu=-5, noi=[[0.2, 5.6]])], nv={}, may=MAY_QD, thoai=[tdn(0.2, 'Còn nữa — thủ đoạn công kích của ngươi quá đơn điệu. Ngoài dẫn lực thuật, chẳng có gì. Công pháp của ta thì phải Trúc Cơ mới tu được.')])
shot('s08', dai=3.6, **MC, hu=[QD(tu=-5, noi=[[0.2, 3.6]])], nv=dict(vl=VLm()), may=MAY_MC, chu=[dict(text='Hoàng Tuyền Thăng Khiếu Quyết', kieu='goc', tu=1.2, den=3.4)],
     thoai=[tdn(0.2, 'Mau mau Trúc Cơ đi — ta truyền cho ngươi Hoàng Tuyền Thăng Khiếu Quyết.')])
shot('s09', dai=2.2, **MC, hu=[QD(tu=-5)], nv=dict(vl=VLm(dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(head=[-0.25, 0, 0])), bieucam_co=dict(surprised=0.5, happy=0.2))), may=[cam(goc=20, xa=0.7, fov=28)],
     thoai=[vl(0.2, 'Hoàng Tuyền… Thăng Khiếu Quyết?')])
shot('s10', dai=6.0, **MC, hu=[QD(tu=-5, r=4.2, noi=[[0.1, 6]])], nv={}, may=MAY_QD, thoai=[tdn(0.2, 'Hắc hắc — ngay ở tu chân quốc cấp sáu, nó cũng thuộc hàng tuyệt đỉnh! Tiếc là lúc tu phải tìm đất cực âm — không thì tiến rất chậm.', to=1.15)])
shot('s10b', dai=1.4, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='hoi-nuoc', vi=[0, 0, 0], r=5, tu=0), dict(loai='hoi-nuoc', vi=[1.5, 0, -2], r=4, tu=0)], nv={},
     may=[dict(t=0, vi=[0, 1.2, 6], nhin=[0, 0.3, 0], fov=50)], hk=VA(loc='brightness(0.8) saturate(0.6)'))
shot('s11', dai=6.0, **MC, hu=[QD(tu=-5, noi=[[0.2, 6]])], nv=dict(vl=VLm()), may=MAY_MC,
     thoai=[tdn(0.2, 'Nhưng linh lực âm hàn tu ra — uy lực vô cùng. Quan trọng nhất: tu pháp này, tỉ lệ kết đan thành công là cao nhất. Quyết vậy đi!')])
shot('s11b', dai=1.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='hat-linh', tam=[0.1, 1.0, 0.45], r=0.25, cao=0.4, n=60, mau='lam')], nv=dict(vl=VLm(tt([0, 0], 0, handR=[-0.1, 1.2, 0.4], fingR='palm'))),
     may=[cam(bo='tayP', goc=30, xa=0.8, fov=34)], hk=VA(loc='brightness(0.85) hue-rotate(180deg) saturate(0.5)'))
shot('s12', dai=6.0, **MC, hu=[QD(tu=-5, noi=[[0.2, 6]])], nv={}, may=MAY_QD,
     thoai=[tdn(0.2, 'Còn nữa — hạt châu đừng để trong túi trữ vật. Đeo sát ngực. Như thế — ngươi không vào mộng ta cũng nói chuyện được với ngươi; ngươi cũng có thể thông qua ta mà vào mộng.')])
# ĐOẠN C — RẠNG SÁNG
shot('s13', dai=3.0, **MC, hu=[QD(tu=-5)], nv=dict(vl=VLm()), may=[dict(t=0, vi=[0, 2.2, 6], nhin=[0, 2.5, -3], fov=58)], hk=dict(fade_ra=0.4), thoai=[dan(0.2, 'Hai ngày trong mộng trôi qua — Tư Đồ Nam giảng giải không ngớt.')])
shot('s14', dai=3.6, **CU(), hu=[dict(loai='loe-diem', vi=[-0.9, 1.15, -1.0], tu=2.4, mau='lam2', co=0.08)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90, p=dict(handR=[-0.05, 1.1, 0.2], fingR='cam', head=[0.35, 0, 0]))], cam=CHAU_CO)),
     may=[cam(bo='nguc', goc=20, xa=0.7, fov=30)], hk=dict(fade_vao=0.3))
shot('s15', dai=3.6, **CU(), hu=[dict(loai='tho-nap', nv='vl', tu=0.8)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90, p=dict(handR=[-0.05, 1.3, 0.2], fingR='cam', head=[-0.2, 0, 0])), dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90, t0=0.8)],
     cam=CHAU_CO + [['binh-su', 'rightHand', dict(pos=[0, 0.02, 0.03])]], bieucam=[[0.8, dict(blink=1)]])), may=[cam(goc=25, xa=1.3, fov=34)])
shot('s16', dai=3.6, **HK(), nv=dict(vl=dict(ma=VL, hd=[di([16.2, -2.6], HIEN, 0, 1.2), tt(HIEN, 0, t0=1.4, head=[-0.4, 0, 0])], cam=CHAU_CO)), may=[dict(t=0, vi=[16.8, 1.2, 1.8], nhin=[16.2, 1.8, -1.6], fov=48)])
shot('s17', dai=4.0, **HK(), nv=dict(vl=dict(ma=VL, hd=[tt(HIEN, 0, head=[-0.3, 0, 0])], cam=CHAU_CO, bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-25, xa=0.7, fov=28)],
     thoai=[nghi(0.3, 'Hằng Nhạc gặp đại nạn… mà ta thì mang quá nhiều bí mật. Có lẽ — đây chính là dịp để rời đi.')])
# ĐOẠN D — KIẾP TỚI
shot('s18', dai=2.6, **HK('may-xam'), hu=[dict(loai='la-bay', vi=[14, 4, -6], n=20, tu=0.3)], nv={}, may=[dict(t=0, vi=[10, 6, 10], nhin=[16, 2, -4], fov=56)], hk=dict(rung=[[0.2, 1.0]], va=[[0.2, 0.2]]), am=dict(sfx=[['no', 0.2, 0.5, 2.0], ['chim', 0.4, 0.4]]))
shot('s19', dai=2.0, **HK('may-xam'), nv=dict(vl=dict(ma=VL, hd=[tt(HIEN, 0, handL=[0.35, 1.3, 0.1], fingL='cam', head=[-0.5, 0, 0])], cam=CHAU_CO, bieucam_co=dict(surprised=0.7))), may=[cam(goc=-30, xa=1.0, fov=32)], hk=dict(rung=[[0, 0.6]]))
shot('s20', dai=6.0, **TTX(), hu=[dict(loai='loe-diem', vi=[20, 30, 0], tu=0.4, mau='trang', co=4), dict(loai='loe-diem', vi=[10, 34, -8], tu=1.8, mau='trang', co=4), dict(loai='loe-diem', vi=[24, 28, 6], tu=3.4, mau='trang', co=5)], nv={}, may=[dict(t=0, vi=[-10, 2, 14], nhin=[10, 22, -4], fov=62)],
     hk=dict(loe=[[0.4, 0.2], [1.8, 0.2], [3.4, 0.25]], loc='brightness(0.75)'), am=dict(sfx=[['no', 0.4, 0.6], ['no', 1.8, 0.6], ['no', 3.4, 0.7]], nhac='cang', nhac_to=0.35),
     thoai=[pnt(0.3, 'Lão phu — Phác Nam Tử của Huyền Đạo Tông! Tiểu bối Hằng Nhạc — đã thua. Mau rời khỏi nơi này!', nv=None, to=1.3)])
shot('s21', dai=2.6, boicanh='dai-dien', gio='sang', nv=dict(cm=dict(ma=CM, hd=[ngoi([0.1, 0.85, -3.8], 0, 'dui'), dung([0.1, -3.2], 0, t0=1.0, cao=0.4)], bieucam=[[0.5, dict(surprised=0.8, angry=0.3)]])), may=[cam('cm', goc=-15, xa=1.6, fov=34)], hk=dict(rung=[[0, 0.3]]))
shot('s22', dai=3.6, **TTX(), nv={f'b{i}': dict(ma=[LVC, LPN][i] if i < 2 else TCTL, hd=[dict(hd='dung-kiem', duong=[[0.0 + 0.12 * i, -40 - i * 1.2, 2 + i * 0.3, -14 + i * 1.4], [3.6, -14 - i * 1.0, 12 + i * 0.3, -6 + i * 1.0]], lech=70)]) for i in range(12)},
     may=[dict(t=0, vi=[-24, 6, 14], nhin=[-34, 6, -8], fov=56, den=dict(nhin=[-22, 10, -4]))], am=dict(sfx=[['vut', 0.3, 0.4], ['vut-nhanh', 0.8, 0.4]]))
LVC_V = [-8, 0]; LPN_V = [-8, 2.0]; BAY = 10
KHONG = lambda ma, vi, huong=70, **k: dict(dict(ma=ma, hd=[dung(vi, huong, 'sau', cao=BAY)]), **k)
DOAN = lambda: {**{f't{i}': dict(ma=TCTL, mau=TC_MAU[i % 6], hd=[dung([-10.5 - (i % 5) * 0.9, -2 + (i // 5) * 4.4], 70, 'sau', cao=BAY - 0.4)], bieucam_co=dict(sad=0.7)) for i in range(10)}}
shot('s23', dai=4.0, **TTX(), nv=dict(lvc=KHONG(LVC, LVC_V, bieucam_co=dict(angry=0.3)), lpn=KHONG(LPN, LPN_V, bieucam_co=dict(angry=0.5))), may=[cam('lvc', goc=-25, xa=1.1, fov=30)], chu=[dict(text='Lưu Văn Cử — sư tổ Kết Đan của Hằng Nhạc', kieu='goc', tu=0.4, den=3.8)])
shot('s24', dai=3.6, **TTX(), nv=dict(lpn=KHONG(LPN, LPN_V, bieucam_co=dict(angry=0.5, sad=0.3)), lvc=KHONG(LVC, LVC_V)), may=[cam('lpn', goc=20, xa=1.0, fov=30)], chu=[dict(text='Sư tổ Kết Đan của Hằng Nhạc', kieu='goc', tu=0.4, den=3.4)])
shot('s25', dai=3.0, **TTX(), nv=dict(lvc=KHONG(LVC, LVC_V), lpn=KHONG(LPN, LPN_V), **DOAN()), may=[dict(t=0, vi=[-2, BAY + 1.5, 7], nhin=[-10, BAY + 0.8, 0.5], fov=48)])
shot('s26', dai=5.0, **TTX(), nv=dict(lvc=KHONG(LVC, LVC_V, tay='om-quyen', bieucam_co=dict(angry=0.2))), may=[dict(t=0, vi=[-9.2, BAY + 1.2, -1.2], nhin=[-8, BAY + 1.7, 0], fov=34)],
     thoai=[noi('lvc', 'lvc', 0.3, 'Phác Nam Tử tiền bối — tới Hằng Nhạc có việc gì, xin tiền bối nói rõ.', to=1.15)])
shot('s27', dai=4.6, **TTX(), hu=[dict(loai='loe-diem', vi=[PNT_V[0], PNT_CAO + 2, 0], tu=1.4, mau='trang', co=3)], nv=dict(pnt=PNTd(dict(hd='dung', vi=PNT_V, huong=-90, tay='sau', cao=PNT_CAO + 6), dung(PNT_V, -90, 'sau', cao=PNT_CAO, t0=1.4))),
     cham=[[0.6, 3.4, 0.5]], may=[dict(t=0, vi=[13, 15, 11], nhin=[PNT_V[0], PNT_CAO - 3, 0], fov=40, den=dict(nhin=[PNT_V[0], PNT_CAO + 1.5, 0]))], hk=dict(loe=[[1.4, 0.2]], loc='brightness(0.8)'), am=dict(sfx=[['gio-manh', 0.2, 0.4, 3.0], ['no', 1.4, 0.5]]))
shot('s28', dai=3.6, **TTX(), nv=dict(pnt=PNTd(bieucam_co=dict(angry=0.35, relaxed=0.2))), may=[dict(t=0, vi=[PNT_V[0] - 3.6, PNT_CAO + 1.2, 1.2], nhin=[PNT_V[0], PNT_CAO + 2.0, 0], fov=36)], chu=[dict(text='Phác Nam Tử — thuỷ tổ Nguyên Anh Huyền Đạo Tông', kieu='goc', tu=0.4, den=3.4)])
shot('s29', dai=7.0, **TTX(), nv=dict(pnt=PNTd(bieucam_co=dict(happy=0.3, angry=0.4))), may=[cam('pnt', goc=-20, xa=1.0, fov=30)],
     thoai=[pnt(0.3, 'Biết rồi còn hỏi! Hộ sơn đại trận của Hằng Nhạc các ngươi — nếu là năm trăm năm trước, lão phu còn kiêng dè mấy phần; giờ nhìn lại — chẳng qua thế này! Đợi lão phu phá xong rồi hãy nói chuyện với đám tiểu bối các ngươi!')])
# ĐOẠN E — PHÁ TRẬN
TAY_P = lambda: [PNT_V[0] - 0.6, PNT_CAO + 1.4 * 1.35 * 0.78, 0.35]
shot('s30', dai=3.0, **TTX(), hu=[dict(loai='nui-den', duong=[[0.5, PNT_V[0] - 0.75, PNT_CAO + 1.5, 0.2, 0.001], [1.0, PNT_V[0] - 0.75, PNT_CAO + 1.55, 0.2, 0.12], [3, PNT_V[0] - 0.75, PNT_CAO + 1.6, 0.2, 0.13]])],
     nv=dict(pnt=PNTd(dung(PNT_V, -90, 'sau', cao=PNT_CAO), tt(PNT_V, -90, t0=0.4, cao=PNT_CAO, handR=[-0.15, 1.1, 0.5], fingR='palm'))), may=[dict(t=0, vi=[PNT_V[0] - 3.2, PNT_CAO + 1.8, 1.6], nhin=[PNT_V[0] - 0.6, PNT_CAO + 1.6, 0.2], fov=36)], am=dict(sfx=[['vut', 0.4, 0.4]]))
shot('s31', dai=5.0, **TTX(), hu=[dict(loai='nui-den', duong=[[0, PNT_V[0] - 1, PNT_CAO + 2, 0, 0.13], [0.8, PNT_V[0] - 3, PNT_CAO + 6, 0, 2], [2.4, 18, 50, 0, 10], [4.2, 14, 75, 0, 26]])],
     nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, handR=[-0.15, 1.5, 0.5], fingR='palm'))), cham=[[0.8, 4.2, 0.5]], may=[dict(t=0, vi=[-6, 6, 30], nhin=[16, 34, 0], fov=60, den=dict(vi=[-14, 5, 48], nhin=[12, 46, 0], fov=68))], hk=dict(loc='brightness(0.75)'), am=dict(sfx=[['gio-manh', 0.6, 0.5, 4.0], ['no', 3.6, 0.4]]))
shot('s32', dai=2.6, **HK('may-xam'), nv=dict(vl=dict(ma=VL, hd=[tt(HIEN, 0, head=[-0.5, 0, 0])], cam=CHAU_CO, khong_chop=True, bieucam_co=dict(surprised=0.9))), may=[cam(goc=-20, xa=0.7, fov=28)], hk=dict(loc='brightness(0.55)'))
shot('s33', dai=3.0, **TTX(), hu=[NUI_TREO(), dict(loai='phun-khi', nv='pnt', den_vi=[14, 56, 0], tu=0.6, den=3.0, mau=[1, 0.3, 0.2], mau2=[1, 0.6, 0.4], day=0.05, xoan=1)], nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, handR=[-0.05, 1.35, 0.3], fingR='chi', handL=[0.05, 1.35, 0.3], fingL='chi'), bieucam_co=dict(angry=0.6, aa=0.3))),
     may=[cam('pnt', bo='nguc', goc=-15, xa=0.9, fov=30)], hk=dict(loc='brightness(0.7)'), am=dict(sfx=[['huyen-ao', 0.4, 0.4]]))
shot('s34', dai=3.0, **TTX(), hu=[dict(loai='nui-den', duong=[[0, 14, 75, 0, 26], [0.4, 14, 78, 0, 26], [2.8, 4, 54, 0, 26]])], nv={}, cham=[[0.4, 2.6, 0.5]], may=LB, hk=dict(loc='brightness(0.6)'), am=dict(sfx=[['gio-manh', 0.2, 0.6, 2.8]]))
shot('s35', dai=4.6, **TTX(), hu=[dict(loai='nui-den', duong=[[0, 4, 54, 0, 26], [4.6, 4, 55, 0, 26]]), VOM(tu=0.1, bay_sac=[[0.1, 0.9]]), dict(loai='va-cham', vi=[0, 29, 0], tu=0.1, co=6)], nv={},
     may=[dict(t=0, vi=[-50, 8, 52], nhin=[0, 30, 0], fov=66)], hk=dict(rung=[[0.1, 0.6]], va=[[0.1, 0.25]], loe=[[0.1, 0.3]], loc='brightness(0.7)'), am=dict(sfx=[['no', 0.1, 0.9], ['chuong-cao', 0.2, 0.5, 2.5]]))
shot('s36', dai=6.0, **TTX(), hu=[NUI_TREO(duong=[[0, 4, 56, 0, 26], [6, 10, 72, 0, 26]])], nv=dict(pnt=PNTd(bieucam_co=dict(angry=0.3, relaxed=0.3))), may=[cam('pnt', goc=20, xa=1.0, fov=30)], chu=[dict(text='Vô Hình Hoá Hư Đại Trận — hộ sơn đại trận Hằng Nhạc', kieu='goc', tu=0.6, den=5.6)],
     thoai=[pnt(0.3, 'Không hổ là đại phái năm trăm năm trước — Vô Hình Hoá Hư Đại Trận quả có môn đạo, phân tán được mọi đòn tấn công. Nhưng để xem — trận không có Nguyên Anh trấn giữ — chịu được mấy đòn của lão phu!')])
shot('s37', dai=3.6, **TTX(), hu=[dict(loai='nui-den', duong=[[0, 12, 72, 0, 26], [1.6, 12, 85, 0, 26], [3.4, 4, 54, 0, 26]], xoay=[[0.2, 3.4, 1.4]]), VOM(bay_sac=[[3.3, 3.6]])], nv={}, cham=[[0.6, 2.8, 0.5]], may=LB, hk=dict(loc='brightness(0.6)'), am=dict(sfx=[['gio-manh', 0.2, 0.7, 3.2]]))
shot('s38', dai=3.0, **TTX(), nv=dict(lvc=dict(KHONG(LVC, LVC_V), hd=[dung(LVC_V, 70, 'sau', cao=BAY), dict(hd='dung-kiem', t0=1.6, duong=[[1.6, LVC_V[0], BAY, LVC_V[1]], [3.0, 0, 12, 0]], lech=90)], nhin=[[0.6, 'nv:lpn'], [1.4, [20, 30, 0]]], bieucam_co=dict(surprised=0.5, angry=0.4)),
     lpn=dict(KHONG(LPN, LPN_V), hd=[dung(LPN_V, 70, 'sau', cao=BAY), dict(hd='dung-kiem', t0=1.6, duong=[[1.6, LPN_V[0], BAY, LPN_V[1]], [3.0, 0, 12, 2]], lech=90)], nhin=[[0.6, 'nv:lvc']], bieucam_co=dict(surprised=0.4, angry=0.6))),
     may=[dict(t=0, vi=[-6.2, BAY + 1.6, 4.2], nhin=[-8, BAY + 1.5, 1.0], fov=40)], am=dict(sfx=[['vut', 1.6, 0.5]]))
SAU = dict(lvc=dict(ma=LVC, hd=[NGOI_NGOC(0)], bieucam_co=dict(angry=0.5)), lpn=dict(ma=LPN, hd=[NGOI_NGOC(7)], bieucam_co=dict(angry=0.6)))
shot('s39', dai=4.6, **TT('may-xam', ngoc_sang=1.6), hu=[NUI_TREO(duong=[[0, 10, 75, 0, 26]])] + COT, nv=dict(**SAU, **TC_NGOC()), may=[dict(t=0, vi=[-18, 12, 16], nhin=[2, 6, 0], fov=54)], hk=dict(loc='brightness(0.75)'), am=dict(sfx=[['huyen-ao', 1.6, 0.4]]))
shot('s40', dai=4.0, **TT('may-xam', ngoc_sang=-5), hu=[dict(loai='nui-den', duong=[[0, 10, 80, 0, 26], [0.8, 4, 54, 0, 26], [4, 5, 58, 0, 26]]), VOM(bay_sac=[[0.8, 2.6]])] + COT, nv=dict(**SAU, **TC_NGOC()),
     may=[dict(t=0, vi=[-50, 8, 52], nhin=[0, 30, 0], fov=66)], hk=dict(rung=[[0.8, 0.5]], va=[[0.8, 0.25]], loc='brightness(0.7)'), am=dict(sfx=[['no', 0.8, 0.9], ['chuong-cao', 0.9, 0.5, 2.0]]))
shot('s41', dai=2.6, **TT('may-xam', ngoc_sang=-5), hu=COT[2:3], nv=dict(tc2=dict(ma=TCTL, mau=TC_MAU[1], hd=[dict(NGOI_NGOC(2), p=dict(handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='chi', fingL='chi'), dao=dict(handR=[0.01, 0.01, 0, 9], handL=[-0.01, 0.01, 0, 9]))], khong_chop=True, bieucam_co=dict(angry=0.9, sad=0.5))),
     may=[cam('tc2', goc=-20, xa=0.7, fov=28)], hk=dict(loc='brightness(0.75)'))
shot('s42', dai=5.6, **TT('may-xam', ngoc_sang=-5), hu=COT[7:8], nv=dict(lpn=dict(ma=LPN, hd=[dict(hd='toa-thien', vi=NGOC[7], cao=6.5, huong=-60)], bieucam_co=dict(angry=1.0))), may=[cam('lpn', goc=-25, xa=0.8, fov=28)], hk=dict(loc='brightness(0.75)'),
     thoai=[noi('lpn', 'lpn', 0.3, 'Hoàng Long — mau gọi toàn bộ nội môn đệ tử tới đây! Đại kiếp năm trăm năm của Hằng Nhạc — chính là hôm nay!', to=1.25)])
shot('s43', dai=3.0, **TT('may-xam', ngoc_sang=-5), hu=COT[7:8] + [dict(loai='phun-khi', nv='lpn', den_vi=[NGOC[7][0], 6.5, NGOC[7][1]], tu=0.4, den=2.4, mau=[1, 0.82, 0.3], day=0.12), dict(loai='loe-diem', vi=[NGOC[7][0], 6.4, NGOC[7][1]], tu=1.4, mau='vang', co=1.2)],
     nv=dict(lpn=dict(ma=LPN, hd=[NGOI_NGOC(7, p=dict(spine=[0.35, 0, 0], head=[0.2, 0, 0]))], bieucam_co=dict(aa=0.8, angry=0.6))), cham=[[0.4, 2.4, 0.5]], may=[cam('lpn', bo='nguc', goc=60, xa=1.4, fov=34)], hk=dict(loc='brightness(0.8)'))
shot('s44', dai=3.0, **TTX(), nv=dict(cm=dict(ma=CM, hd=[dict(hd='dung-kiem', duong=[[0, -10, 3.2, 0], [3.0, -34, 3.2, 0]], lech=-90)], bieucam_co=dict(angry=0.6, sad=0.4))), may=[dict(t=0, vi=[-18, 5, 10], nhin=[-14, 3, 0], fov=50, den=dict(nhin=[-28, 3.5, 0]))], am=dict(sfx=[['vut-nhanh', 0.3, 0.5]]))
shot('s45', dai=4.6, **TTX(), hu=[NUI_TREO(duong=[[0, 6, 62, 0, 26], [4.6, 10, 75, 0, 26]])], nv=dict(pnt=PNTd(bieucam_co=dict(angry=0.8))), may=[cam('pnt', goc=-20, xa=0.9, fov=30)],
     thoai=[pnt(0.3, 'Hừ — chịu được hai lần. Lần thứ ba — phá cho ta!', to=1.15)])
shot('s46', dai=3.6, **TTX(), hu=[NUI_TREO(duong=[[0, 10, 75, 0, 26]]), dict(loai='phun-khi', nv='pnt', den_vi=[12, 52, 0], tu=0.6, den=3.6, mau=[0.7, 0.45, 1.0], mau2=[1, 0.95, 1], day=0.9, xoan=2)],
     nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, spine=[-0.15, 0, 0], head=[-0.25, 0, 0]), bieucam_co=dict(aa=1, angry=0.7))), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[PNT_V[0] - 1.5, PNT_CAO + 1.2, 5], nhin=[PNT_V[0] - 3, PNT_CAO + 4, 0], fov=50)], hk=dict(loc='brightness(0.65)'), am=dict(sfx=[['gam', 0.6, 0.7]]))
shot('s47', dai=5.0, **TTX(), hu=[dict(loai='nui-den', duong=[[0, 10, 75, 0, 26], [5, 10, 300, 0, 26]], phinh=[0.8, 4.2, 10])], nv={}, cham=[[0.8, 4.2, 0.5]], may=[dict(t=0, vi=[-30, 4, 50], nhin=[6, 40, 0], fov=62, den=dict(vi=[-44, 4, 74], nhin=[6, 60, 0], fov=72))],
     hk=dict(loc='brightness(0.6)'), thoai=[dan(0.8, 'Ngọn núi như che khuất cả trời trăng.')], am=dict(sfx=[['gam', 0.4, 0.6], ['gio-manh', 0.8, 0.5, 4.0]]))
shot('s48', dai=2.0, **HK('dem'), nv=dict(vl=dict(ma=VL, hd=[tt(HIEN, 0, head=[-0.5, 0, 0]), di(HIEN, [16.2, -2.1], 0.4, 0.9), tt([16.2, -2.1], 0, t0=0.9, head=[-0.6, 0, 0])], cam=CHAU_CO, khong_chop=True, bieucam_co=dict(surprised=1, sad=0.4))), may=[cam(goc=-25, xa=0.9, fov=30)])
shot('s49', dai=4.0, **TT('dem', ngoc_sang=-5), hu=[dict(loai='nui-den', duong=[[0, 10, 320, 0, 26], [0.4, 10, 325, 0, 26], [2.6, 4, 264, 0, 26]], phinh=[-9, -8, 10]), VOM(bay_sac=[[2.4, 4.0]]), dict(loai='va-cham', vi=[0, 30, 0], tu=2.4, co=10)] + COT,
     nv=dict(**SAU, **TC_NGOC()), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[-50, 8, 56], nhin=[0, 24, 0], fov=64)], hk=dict(rung=[[2.4, 1.0]], va=[[2.4, 0.3]], loe=[[2.4, 0.3]]), am=dict(sfx=[['no', 2.4, 1.0], ['no', 2.6, 0.8]]))
shot('s50', dai=3.0, **TT('dem', ngoc_sang=-5, ngoc_vo=[0.6, 3]), hu=[c for j, c in enumerate(COT) if j != 3] + [dict(loai='va-cham', vi=[NGOC[3][0], 4, NGOC[3][1]], tu=0.6, co=2)], nv={},
     may=[dict(t=0, vi=[NGOC[3][0] * 0.4, 4.5, NGOC[3][1] * 0.4], nhin=[NGOC[3][0], 4.2, NGOC[3][1]], fov=50)], hk=dict(va=[[0.6, 0.3]], rung=[[0.6, 0.4]]), am=dict(sfx=[['no', 0.6, 0.7], ['keng', 0.7, 0.5]]))
shot('s51', dai=3.6, **TT('dem', ngoc_sang=-5, ngoc_vo=[-5, 3]), hu=[c for j, c in enumerate(COT) if j != 3] + [dict(loai='loe-diem', vi=[NGOC[3][0], 1.6, NGOC[3][1]], tu=0.2, mau='do', co=0.05)],
     nv=dict(tc3=dict(ma=TCTL, mau=TC_MAU[2], hd=[dict(hd='roi', tu=[NGOC[3][0], 6.5, NGOC[3][1]], huong_roi=HUONG_NGOAI(NGOC[3]) + 180, t0=0.6)], khong_chop=True, bieucam=[[0, dict(surprised=0.8)], [0.5, dict(blink=1, sad=0.6)]])),
     may=[dict(t=0, vi=[NGOC[3][0] * 0.55, 5.5, NGOC[3][1] * 0.55 + 2], nhin=[NGOC[3][0], 5, NGOC[3][1]], fov=46)], am=dict(sfx=[['go-duc', 2.2, 0.5]]))
shot('s52', dai=4.0, **TT('dem', ngoc_sang=-5, ngoc_vo=[-5, 3]), hu=[dict(loai='nui-den', duong=[[0, 4, 264, 0, 26], [4, 8, 300, 0, 26]], phinh=[-9, -8, 10]), VOM()] + [c for j, c in enumerate(COT) if j != 3], nv=dict(pnt=PNTd(bieucam_co=dict(angry=1.0))),
     may=[dict(t=0, vi=[-44, 8, 50], nhin=[6, 24, 0], fov=64)], chu=[dict(text='Tập sau: Cường thế', kieu='giua', tu=2.6, den=4.0)], hk=dict(fade_ra=0.5), am=dict(nhac='cang', nhac_to=0.45, sfx=[['trong', 0.2, 0.6], ['trong', 1.0, 0.6], ['trong', 1.6, 0.7]]))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-28', tieu_de='Tiên Nghịch — Tập 28: Kiếp tới', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
