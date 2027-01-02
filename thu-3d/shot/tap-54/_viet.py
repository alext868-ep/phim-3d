# Sinh shot Tập 54 "Hạt gạo xanh" (Chương 107–108) theo kich-ban/tap-54.md. Chạy: python shot/tap-54/_viet.py
# Lưu ý dàn dựng: người bị giết = hoá tượng băng (mau lam + suong-gia), không máu. Hạt gạo xanh = hạt sáng xanh rất nhỏ + quầng xanh to gấp mấy lần (qua-cau + loe-diem + hao-quang), cận rất sát.
# Sóng băng = nhiều vòng man-sang lam nở dần; vùng đã đông = lọc màu lam trắng (hk loc) + hạt băng lấp lánh.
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
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, t=0, **k): return dict(t=t, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def nghi(at, text): return noi('vl4', 'vl', at, text, nghi=True)
VLA = 'vuong-lam-27t-ao-den'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd), cam=CHAU_CO, bieucam_co=dict(blink=0.15, relaxed=0.3)), **k)
VA = dict(fade_vao=0.25, fade_ra=0.25, loc='sepia(0.6) brightness(0.9)')
HOI = dict(loc='sepia(0.45) saturate(1.2) brightness(1.05)', fade_vao=0.3, fade_ra=0.3)   # hồi tưởng Lý Sơn: ấm, hơi hài
NT = dict(loc='hue-rotate(10deg) saturate(1.3) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)           # nội thị
BANG_LOC = dict(loc='grayscale(0.6) sepia(0.5) hue-rotate(170deg) saturate(1.8) brightness(1.2)')               # thế giới lam
TUYET_LOC = dict(loc='saturate(0.1) brightness(1.7) contrast(0.9)')                                     # thế giới băng tuyết trắng
BANG = [0.62, 0.8, 1.0]
XANH = [0.35, 1.0, 0.55]
QM = dict(boicanh='man-hoang', gio='sang-suong', bc={}, dienanh=dict(preset='may-xam'))
RUNG = dict(boicanh='rung', gio='sang-suong', bc={}, dienanh=dict(preset='may-xam'))
HANG = dict(boicanh='hang-da', gio='dem', bc={})
VACH = dict(boicanh='vach-reu', gio='sang-suong', bc={})
MC = dict(boicanh='mong-canh', gio='dem', bc={})
NGOI = [0, 0.3]                                  # VL ngồi giữa hang
HAT_V = [0.25, 0.62, 0.55]                        # hạt gạo lơ lửng trước mặt, phải khung
def HAT(vi=HAT_V, tu=0, den=None, mau=XANH, r=0.012, quang=0.08):
    h = [dict(loai='qua-cau', vi=vi, r=r, mau=mau, tu=tu), dict(loai='loe-diem', vi=vi, tu=tu, mau='luc', co=quang)]
    if den is not None:
        for x in h: x['den'] = den
    return h
def TT(t0=None, **p):  # ngồi xếp bằng (toa-thien) + đè tay/ đầu; tay > 0,88 = số đo người đứng
    d = dict(hd='toa-thien', vi=NGOI, huong=0, cao=0, mo_mat=True, p=p)
    if t0 is not None: d['t0'] = t0
    return d
VLn = lambda *hd, **k: VLd(TT(), *hd, **k)   # ngồi xếp bằng quay +z (về máy)
ANH_LAM = lambda tu=0: [dict(loai='hao-quang', nv='vl', tu=tu, mau='lam')]
# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='vach-reu', gio='chang-vang', bc={}, nv=dict(vl=VLd(dict(hd='quy', vi=[0, 1.2], huong=180))), may=[dict(t=0, vi=[1.6, 1.0, 3.6], nhin=[0, 0.8, 1.2], fov=48)], hk=dict(VA, loc='hue-rotate(-20deg) sepia(0.5) brightness(0.85)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Tư Đồ Nam tỉnh lại một lúc, nói: hồn cha mẹ còn phục sinh được — và chỉ còn ba lần thuấn di.')])
shot('s02', dai=2.6, **QM, may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 54: Hạt gạo xanh', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — BA THÁNG TRONG CỐC (chính trái −x, ma phải +x; VL đi giữa theo z)
CH = [('de-tu-huyen-dao-nam', [-2.2, -1.6]), ('hoang-y-de-tu', [-2.6, 0.2]), ('de-tu-phieu-mieu', [-2.0, 1.8])]
MA = [('hac-y-nhan', [2.2, -1.4]), ('de-tu-vo-phong', [2.6, 0.4]), ('trung-nien-mat-lanh', [2.0, 2.0])]
def HAI_TOAN(danh=True, nhuong=False, **k):
    d = {}
    for i, (m, v) in enumerate(CH + MA):
        h = 90 if i < 3 else -90; v2 = [v[0] - (0.9 if i < 3 else -0.9), v[1]] if nhuong else v
        hd = [dung(v2, h)]
        if danh: hd.append(tt(v2, h, t0=0.3 + (i % 3) * 0.25, handR=[-0.2, 1.4, 0.5], fingR='chi'))
        x = dict(ma=m, hd=hd, bieucam_co=dict(angry=0.6) if danh else dict(sad=0.3, surprised=0.4))
        if nhuong: x['nhin'] = [[0, [0, 0.2, 0]]]; x['hd'] = [tt(v2, h, head=[0.35, 0, 0])]
        d[f'n{i}'] = x
    d.update(k); return d
PHAP = lambda t0=0.4: [dict(loai='vet-sang', a=[CH[i][1][0], 1.3, CH[i][1][1]], b=[MA[(i + 1) % 3][1][0], 1.3, MA[(i + 1) % 3][1][1]], tu=t0 + i * 0.5, den=t0 + 0.4 + i * 0.5, mau=['lam', 'do', 'vang'][i]) for i in range(3)]
shot('s03', dai=5.0, **RUNG, hu=PHAP(0.3), nv=HAI_TOAN(), may=[dict(t=0, vi=[0, 2.4, 8], nhin=[0, 1.1, 0], fov=58)], chu=[dict(text='Quyết Minh cốc — ba tháng', kieu='goc', tu=0.4, den=4.6)], am=dict(sfx=[['keng', 0.4 + i * 0.5, 0.3] for i in range(3)]),
     thoai=[dan(0.3, 'Ba tháng trong Quyết Minh cốc — chính ma hai đạo đánh nhau không ít trận.')])
shot('s04', dai=5.0, **RUNG, nv=HAI_TOAN(danh=False, nhuong=True, vl=VLd(di([0, -6], [0, 3], 0, 5.0)) | dict()), may=[dict(t=0, vi=[1.4, 1.5, 4.2], nhin=dict(nv='vl', bo='nguc'), fov=48, den=dict(vi=[1.4, 1.5, 6.0]))])
S[-1]['nv']['vl']['hd'][0].update(dict(huong=0))
shot('s05', dai=3.6, **RUNG, hu=PHAP(1.0), nv=HAI_TOAN(vl=VLd(di([0, 3], [0, 8], 0, 3.6))), may=[dict(t=0, vi=[0, 2.4, -8], nhin=[0, 1.1, 0], fov=58)],
     thoai=[dan(0.3, 'Hễ thấy Vương Lâm — họ dừng tay nhường đường. Đợi cậu đi qua — mới đánh tiếp.')])
KHOET = lambda t0=0.6, vi=[0, 1.2, -1.6]: [dict(loai='vat-bay', ten='kiem-bac', duong=[[t0, 0.6, 1.3, 0.6], [t0 + 0.5, vi[0], vi[1], vi[2]], [t0 + 1.6, vi[0] + 0.2, vi[1] - 0.2, vi[2]]], co=1.0, mau=BANG), dict(loai='bui-no', vi=vi, tu=t0 + 0.5), dict(loai='khoi', vi=vi, tu=t0 + 0.8)]
shot('s06', dai=5.0, **VACH, hu=KHOET(), nv=dict(vl=VLd(dung([0, 1.0], 180), tt([0, 1.0], 180, t0=0.4, handR=[-0.1, 1.4, 0.6], fingR='chi'), di([0, 1.0], [0, -1.4], 3.0, 5.0))), may=[dict(t=0, vi=[2.6, 1.6, 4.4], nhin=[0, 1.2, -1], fov=52)], am=dict(sfx=[['no', 1.1, 0.4], ['da-vo', 1.4, 0.4]]),
     thoai=[dan(0.3, 'Từ khi tế bái cha mẹ, thần trí Vương Lâm không còn hỗn độn. Cậu tìm một vách núi, khoét một hang, ngồi xuống — suy nghĩ.')])
# ĐOẠN C — SUY NGHĨ VỀ LINH LỰC (hang tối, ánh lam từ VL)
TAY_NHIN = dict(handR=[-0.1, 1.0, 0.35], handL=[0.1, 1.0, 0.35], fingR='palm', fingL='palm', head=[0.35, 0, 0])
shot('s07', dai=5.0, **HANG, hu=ANH_LAM(), nv=dict(vl=VLn(TT(0.3, **TAY_NHIN), bieucam_co=dict(angry=0.3, relaxed=0.2))), may=[dict(t=0, vi=[0.9, 1.0, 1.9], nhin=[0, 0.7, 0.3], fov=46)],
     thoai=[nghi(0.5, 'Trước đây linh lực của ta cũng đóng băng được — nhưng so với mấy ngày nay… kém xa.')])
NGUC = dict(t=0, vi=dict(nv='vl', bo='nguc', goc=10, xa=0.42), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0.08]), fov=30)
shot('s08', dai=5.0, **HANG, nv=dict(vl=VLn()), may=[NGUC],
     thoai=[dan(0.3, 'Chuyện này Vương Lâm rất khó hiểu. Tư Đồ Nam cũng không có đáp án — có thể thấy: cực, đạo, thuỷ — ngay ở tu chân quốc cấp sáu cũng đã mất tích từ lâu.')])
shot('s09', dai=4.0, **HANG, hu=ANH_LAM(1.2), nv=dict(vl=VLn(TT(0.6, handR=[-0.05, 1.0, 0.3], fingR='nam'), bieucam=[[0, dict(relaxed=0.3)], [1.2, dict(happy=0.2, angry=0.3)]])), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[dan(0.6, 'Linh lực mạnh lên đột ngột — khiến cậu thêm tự tin.')])
shot('s10', dai=5.0, **HANG, hu=ANH_LAM(), nv=dict(vl=VLn(bieucam_co=dict(blink=1, relaxed=0.5), khong_chop=True)), may=[cam(goc=15, xa=0.8, fov=30, den=dict(fov=28))],
     thoai=[nghi(0.4, 'Như linh lực… có thêm thứ gì. Một thứ vật chất thần kỳ — vì nó mà uy lực tăng vọt. Trước đây không thấy — vì nó rất ít. Giờ thì… nhiều hẳn.')])
KINH = [[0, 0.3, 0.05], [0, 0.7, 0.05], [0.16, 0.75, 0.05], [0.3, 0.5, 0.12], [0.2, 0.25, 0.3], [-0.16, 0.75, 0.05], [-0.3, 0.5, 0.12], [-0.2, 0.25, 0.3], [0, 0.3, 0.05]]
DONG = [dict(loai='hat-linh', tam=[(KINH[i][0] + KINH[i + 1][0]) / 2, (KINH[i][1] + KINH[i + 1][1]) / 2, KINH[i][2] + 0.05], r=0.08, cao=0.15, n=14, mau='lam', tu=0.6 + i * 0.5) for i in range(len(KINH) - 1)] + [dict(loai='hao-quang', nv='vl', tu=0.3, mau='lam')] + [dict(loai='loe-diem', vi=[0, 0.3, 0.08], tu=0.2, mau='lam', co=0.03), dict(loai='hat-linh', tam=[0, 0.5, 0.1], r=0.4, cao=0.6, n=60, mau='lam')]
shot('s11', dai=6.0, **MC, hu=DONG, nv=dict(vl=VLd(dict(hd='toa-thien', vi=[0, 0], huong=0, cao=0), hon=[0.3, 0.45, 0.9], hon_mo=0.6, khong_chop=True, bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[-1.2, 0.7, 2.0], nhin=[0, 0.5, 0], fov=46, den=dict(vi=[1.2, 0.7, 2.0]))], hk=NT,
     thoai=[dan(0.3, 'Nội thị — linh lực từ đan điền chảy khắp kinh mạch, rồi trở về đan điền. Màu lam thẫm.')])
TO = [dict(loai='vet-sang', a=[-1.2, 0.9 + 0.08 * math.sin(i), -0.3 + 0.06 * i], b=[1.2, 1.0 + 0.08 * math.cos(i * 1.7), -0.3 + 0.05 * i], tu=0.2 + i * 0.15, mau='lam' if i % 3 else 'lam2') for i in range(14)] + [dict(loai='hat-linh', tam=[0, 1.0, 0], r=1.0, cao=0.4, n=120, mau='lam')]
shot('s12', dai=6.0, **MC, hu=TO, nv={}, may=[dict(t=0, vi=[0, 1.0, 2.4], nhin=[0, 0.98, 0], fov=44, den=dict(vi=[0, 1.0, 1.2], fov=36))], hk=NT,
     thoai=[dan(0.3, 'Nhưng đó không phải màu gốc — mà do vô số sợi tơ lam thẫm tạo thành. Những sợi tơ ấy — chính là nguyên nhân biến dị.')])
# ĐOẠN D — LUYỆN HẠT GẠO
def CAU(r, tu=0, den=None, vi=HAT_V, tan=False):
    h = [dict(loai='qua-cau', vi=vi, r=r, mau=BANG, tu=tu), dict(loai='hat-linh', tam=vi, r=r * 0.9, cao=r * 1.6, n=40, mau='lam', tu=tu)]
    if tan: h.append(dict(loai='hat-linh', tam=vi, r=r * 2, cao=r * 3, n=40, mau='lam2', tu=tan))
    if den is not None:
        for x in h[:2]: x['den'] = den
    return h
CHOP = lambda t0=0.3: TT(t0=t0, handR=[0.2, 1.0, 0.55], fingR='chop')
shot('s13', dai=4.6, **HANG, hu=[dict(loai='suong', vi=HAT_V, tu=0.4)] + CAU(0.06, tu=0.8) + ANH_LAM(0.8), nv=dict(vl=VLn(TT(0.4, handR=[0.25, 1.0, 0.6], fingR='palm'))), may=[dict(t=0, vi=[-0.6, 0.8, 1.8], nhin=[0.1, 0.6, 0.3], fov=44)], am=dict(sfx=[['tach', 0.8, 0.4]]))
shot('s14', dai=4.0, **HANG, hu=CAU(0.06) + ANH_LAM(), nv=dict(vl=VLn(CHOP(), bieucam_co=dict(angry=0.5))), may=[dict(t=0, vi=[0.9, 0.7, 1.3], nhin=[0.2, 0.6, 0.5], fov=36)])
shot('s15', dai=5.0, **HANG, hu=CAU(0.05, den=2.5) + CAU(0.04, tu=2.5) + ANH_LAM() + [dict(loai='hoi-nuoc', nv='vl', tu=1.0)], nv=dict(vl=VLn(CHOP(0), bieucam_co=dict(angry=0.7, sad=0.3))), may=[cam(goc=-20, xa=0.6, fov=28)], am=dict(sfx=[['tach', 1.0, 0.2], ['tach', 2.6, 0.2], ['tach', 4.0, 0.2]]))
shot('s16', dai=4.6, **HANG, hu=CAU(0.035, den=1.2, tan=1.2) + CAU(0.025, tu=1.2) + [dict(loai='loe-diem', vi=HAT_V, tu=1.2, mau='lam2', co=0.1)], nv=dict(vl=VLn(CHOP(0))), may=[dict(t=0, vi=[HAT_V[0] + 0.13, HAT_V[1] + 0.03, HAT_V[2] + 0.3], nhin=HAT_V, fov=30)], hk=dict(va=[[1.2, 0.1]]),
     thoai=[nghi(1.6, 'Tan rồi…')])
shot('s17', dai=5.0, **HANG, hu=CAU(0.03) + ANH_LAM() + [dict(loai='vet-sang', a=[0.05, 0.62, 0.3], b=HAT_V, tu=0.6 + i * 1.4, den=1.2 + i * 1.4, mau='lam') for i in range(3)], nv=dict(vl=VLn(CHOP(0), TT(0.6, handR=[0.2, 1.0, 0.55], handL=[0.05, 1.05, 0.4], fingR='chop', fingL='chi'))), may=[dict(t=0, vi=[-0.9, 1.0, 1.9], nhin=[0.1, 0.85, 0.5], fov=44)],
     thoai=[dan(0.3, 'Cậu đánh thêm linh lực bù vào, luyện tiếp. Mỗi lần — tan quá nửa, chỉ giữ được một ít.')])
shot('s18', dai=5.0, **HANG, hu=CAU(0.025, den=1.6) + CAU(0.018, tu=1.6, den=3.3) + CAU(0.013, tu=3.3) + [dict(loai='hoi-nuoc', nv='vl', tu=0)], nv=dict(vl=VLn(CHOP(0), bieucam_co=dict(angry=0.6, sad=0.4))), may=[dict(t=0, vi=[1.2, 1.5, 1.9], nhin=[0, 0.8, 0.3], fov=50)],
     hk=dict(va=[[1.6, 0.08], [3.3, 0.08]], loc='brightness(0.75) hue-rotate(-20deg)', loe=[[3.3, 0.5]]), chu=[dict(text='mấy canh giờ', kieu='goc', tu=0.6, den=4.6)],
     thoai=[dan(0.3, 'Cứ thế liên tục — dần dần, tơ tan không kịp tốc độ bù của cậu.')])
shot('s19', dai=5.0, **HANG, hu=HAT(quang=0.14) + [dict(loai='hat-linh', tam=HAT_V, r=0.05, cao=0.05, n=20, mau='luc')], nv=dict(vl=VLn(CHOP(0))), may=[dict(t=0, vi=[HAT_V[0] + 0.04, HAT_V[1] + 0.02, HAT_V[2] + 0.23], nhin=HAT_V, fov=26, den=dict(vi=[HAT_V[0] + 0.02, HAT_V[1] + 0.01, HAT_V[2] + 0.15], fov=22))], cham=[[0.6, 4.0, 0.5]], am=dict(nhac='tram'))
shot('s20', dai=3.6, **HANG, hu=HAT(quang=0.1), nv=dict(vl=VLn(bieucam_co=dict(sad=0.5, angry=0.5), khong_chop=True)), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-10, xa=0.4, cao=-0.03), nhin=dict(nv='vl', bo='dau', lech=[0, 0.02, 0]), fov=24)], hk=dict(loc='hue-rotate(30deg) saturate(1.1)'))
# ĐOẠN E — THỬ HẠT GẠO (rừng: VL trái −x, cây lớn phải +x; sóng lan phải → trái)
VLR = [-3, 0.5]; CAY = [3, -0.5]
shot('s21', dai=4.0, **RUNG, nv=dict(vl=VLd(bay([[0, -8, 4, -6], [2.4, VLR[0], 0, VLR[1]]], lech=60), dung(VLR, 90, t0=2.4))), may=[dict(t=0, vi=[2, 2, 7], nhin=[-4, 1.6, -1], fov=58)])
shot('s22', dai=4.0, **RUNG, hu=[dict(loai='qua-cau', duong=[[1.0, VLR[0] + 0.5, 1.3, VLR[1]], [1.8, CAY[0] - 0.3, 1.3, CAY[1]]], r=0.02, mau=XANH, den=1.8), dict(loai='vet-sang', a=[VLR[0] + 0.5, 1.3, VLR[1]], b=[CAY[0] - 0.3, 1.3, CAY[1]], tu=1.0, den=1.9, mau='luc')],
     nv=dict(vl=VLd(dung(VLR, 90), tt(VLR, 90, t0=0.6, handR=[-0.3, 1.3, 0.6], fingR='palm'))), may=[dict(t=0, vi=[-5, 1.5, 3.5], nhin=[0, 1.2, 0], fov=56)], hk=dict(va=[[1.8, 0.1]]))
shot('s23', dai=3.6, **RUNG, hu=[dict(loai='loe-diem', vi=[CAY[0] - 0.3, 1.3, CAY[1]], tu=0.3, mau='luc', co=0.14), dict(loai='man-sang', vi=[CAY[0], 0, CAY[1]], r=1.2, tu=0.5, mau=0x80b0f0), dict(loai='suong', vi=[CAY[0], 1.4, CAY[1]], tu=0.6)],
     nv={}, may=[dict(t=0, vi=[CAY[0] - 1.8, 1.4, CAY[1] + 1.6], nhin=[CAY[0], 1.6, CAY[1]], fov=48)], cham=[[0, 3.6, 0.5]], hk=dict(loc='hue-rotate(175deg) saturate(0.6) brightness(1.2)', loe=[[0.6, 0.5]]), am=dict(sfx=[['tach', 0.4, 0.6]]))
SONG = lambda c, rmax, t0=0.3, n=5, dt=0.35: [dict(loai='man-sang', vi=[c[0], 0, c[1]], r=round(rmax * (i + 1) / n, 2), tu=t0 + i * dt, mau=0x5080d0) for i in range(n)]
shot('s24', dai=4.0, **RUNG, hu=SONG(CAY, 6.5, 0.3), nv=dict(vl=VLd(dung(VLR, 90), di(VLR, [VLR[0] - 2.5, VLR[1]], 1.2, 2.4, lui=True), bieucam=[[0.8, dict(surprised=0.8)]])), may=[dict(t=0, vi=[0, 3, 8], nhin=[0, 0.8, 0], fov=60)], hk=dict(va=[[0.3, 0.08]]))
BANG_HAT = lambda c, r: [dict(loai='hat-linh', tam=[c[0], 1.2, c[1]], r=r, cao=2.5, n=150, mau='lam2')]
shot('s25', dai=6.0, **RUNG, hu=SONG([0, 0], 40, 0.2, 6, 0.5) + BANG_HAT([0, 0], 10), nv={}, may=[dict(t=0, vi=[0, 8, 14], nhin=[0, 0, -4], fov=62, den=dict(vi=[0, 30, 36]))], cham=[[0.6, 5.0, 0.5]], hk=dict(loc='grayscale(0.6) sepia(0.5) hue-rotate(170deg) saturate(1.8) brightness(1.2)', loe=[[1.2, 0.5]]), am=dict(sfx=[['tach', 0.3, 0.6], ['gio', 1.0, 0.5]], nhac='tram'))
shot('s26', dai=5.0, **RUNG, hu=[dict(loai='vat', ten='hoa-vang', vi=[0.6, 1.3, 0.2], co=1.6, mau=BANG), dict(loai='vat', ten='qua', vi=[-0.3, 1.0, 0.1], co=1.2, mau=BANG), dict(loai='hat-linh', tam=[0, 1.1, 0], r=0.5, cao=0.6, n=40, mau='lam2')], nv={}, may=[dict(t=0, vi=[0.2, 1.2, 1.4], nhin=[0.1, 1.15, 0], fov=36, den=dict(vi=[-0.2, 1.1, 1.3]))], hk=BANG_LOC,
     thoai=[dan(0.3, 'Cây cối, hoa cỏ, côn trùng — cả sâu nhỏ dưới đất — mọi thứ có sự sống trong vòng ấy, chết sạch.')])
VLR2 = [VLR[0] - 2.5, VLR[1]]
shot('s27', dai=5.0, **RUNG, hu=[dict(loai='man-sang', vi=[VLR2[0], 0, VLR2[1]], r=0.6, tu=0.3, mau=0x80b0f0), dict(loai='suong', vi=[VLR2[0], 0.3, VLR2[1]], tu=0.3)], nv=dict(vl=VLd(dung(VLR2, 90), khong_chop=True, mau_tu=None, bieucam=[[0.4, dict(surprised=0.9, sad=0.4)]])), may=[dict(t=0, vi=[VLR2[0] + 1.6, 1.2, VLR2[1] + 2.2], nhin=[VLR2[0], 0.9, VLR2[1]], fov=44)], hk=BANG_LOC,
     thoai=[dan(0.6, 'Ngay Vương Lâm cũng bị vòng lam quét qua — người cứng đờ, một luồng lạnh từ chân dâng lên.')])
S[-1]['nv']['vl'].pop('mau_tu')
shot('s28', dai=4.0, **RUNG, hu=[dict(loai='man-sang', vi=[VLR2[0], 0, VLR2[1]], r=0.5, tu=-1, den=2.6, mau=0x80b0f0), dict(loai='hat-linh', tam=[VLR2[0], 0.3, VLR2[1]], r=0.3, cao=0.6, n=30, mau='lam2', tu=1.0)], nv=dict(vl=VLd(dung(VLR2, 90), tt(VLR2, 90, t0=2.8, spine=[0.05, 0.1, 0]))), may=[dict(t=0, vi=[VLR2[0] + 1.0, 0.5, VLR2[1] + 1.2], nhin=[VLR2[0], 0.35, VLR2[1]], fov=40)], hk=BANG_LOC,
     thoai=[dan(0.3, 'May thay — linh lực cùng một nguồn, hoà dần vào người; một lúc sau mới cử động được.')])
shot('s29', dai=5.0, **RUNG, nv=dict(vl=VLd(dung(VLR2, 90), bieucam_co=dict(angry=0.4, sad=0.4))), may=[cam(goc=-25, xa=0.75, fov=28)], hk=BANG_LOC,
     thoai=[nghi(0.4, 'Nếu bị hạt gạo này đánh thẳng — ở ngay tâm vòng sóng… ta có yên được không?')])
shot('s30', dai=5.0, **RUNG, nv=dict(vl=VLd(dung(VLR2, 90), tt(VLR2, 90, t0=3.0, handR=[-0.05, 1.15, 0.35], fingR='nam'), bieucam=[[3.0, dict(relaxed=0.2, angry=0.4)]])), may=[dict(cam(goc=30, xa=1.2, fov=32), den=dict(fov=30))], hk=BANG_LOC,
     thoai=[dan(0.3, 'Hạt gạo là linh lực nén lại, tinh luyện lấy tơ — so với linh lực thường, về chất không cùng một hạng.'), vl4(None, 'Hạt gạo xanh này — là pháp bảo tốt nhất.', to=0.8)])
# ĐOẠN F — BA HẠT
HUNHUOC = dict(spine=[0.3, 0, 0], head=[0.2, 0, 0], handR=[0.15, 0.6, 0.3], handL=[-0.15, 0.6, 0.3])
shot('s31', dai=5.0, **HANG, hu=HAT(den=2.4) + [dict(loai='hat-linh', tam=HAT_V, r=0.05, cao=0.1, n=12, mau='luc', tu=2.4)], nv=dict(vl=VLn(CHOP(0), TT(2.6, **HUNHUOC), bieucam=[[2.6, dict(sad=0.7, aa=0.3)]])), may=[dict(t=0, vi=[1.0, 1.1, 2.0], nhin=[0, 0.75, 0.3], fov=46)],
     thoai=[dan(0.3, 'Luyện một hạt đã khó — hai hạt, linh lực rõ ràng không đủ. Uy lực lớn, nhưng quá tốn linh lực.')])
shot('s32', dai=5.0, **HANG, hu=[dict(loai='vat', ten='binh-su', nv='vl', xuong='rightHand', co=1.0, tu=0.6), dict(loai='khoi', vi=[0.1, 0.82, 0.3], tu=1.2, mau='trang')], nv=dict(vl=VLn(TT(0.6, handR=[0.05, 1.45, 0.25], fingR='cam'), bieucam=[[0, dict(happy=0.3, sad=0.5)]])), may=[cam(goc=-20, xa=0.8, fov=30)],
     hk=dict(loc='hue-rotate(-25deg) brightness(0.8)', loe=[[3.0, 0.5]]), chu=[dict(text='tối', kieu='goc', tu=3.0, den=4.8)],
     thoai=[dan(0.3, 'Tới tối — linh lực hồi bảy tám phần, cậu lại luyện.')])
BA = [[HAT_V[0] - 0.2 + 0.2 * i, HAT_V[1], HAT_V[2]] for i in range(3)]
BA_HAT = lambda tu=0, mau=None: [x for i, v in enumerate(BA) for x in HAT(v, tu=tu, mau=(mau[i] if mau else XANH), quang=0.06)]
shot('s33', dai=5.0, **HANG, hu=BA_HAT(0.6), nv=dict(vl=VLn(bieucam_co=dict(relaxed=0.2, angry=0.3))), may=[dict(t=0, vi=[0.15, 0.75, 1.7], nhin=[0.1, 0.6, 0.4], fov=40)], chu=[dict(text='ba ngày', kieu='goc', tu=0.4, den=4.6)])
shot('s34', dai=5.0, **HANG, hu=[x for i, v in enumerate(BA) for x in HAT(v, quang=0.06, den=(1.6 if i == 0 else None))] + HAT([BA[2][0] + 0.2, BA[2][1], BA[2][2]], tu=1.4, quang=0.06) + [dict(loai='hat-linh', tam=BA[0], r=0.06, cao=0.12, n=20, mau='luc', tu=1.6)],
     nv=dict(vl=VLn(CHOP(0), bieucam=[[1.8, dict(angry=0.5, sad=0.3)]])), may=[dict(t=0, vi=[0.2, 0.7, 1.3], nhin=[0.2, 0.6, 0.5], fov=34)], hk=dict(va=[[1.6, 0.08]]),
     thoai=[dan(0.3, 'Ba hạt — là cực hạn. Hạt thứ tư vừa luyện xong, một trong ba hạt trước lập tức tan. Thử mấy lần — đều thế. Cậu bỏ.')])
shot('s35', dai=6.0, **HANG, hu=BA_HAT(), nv=dict(vl=VLn(TT(0.3, handR=[0.0, 1.38, 0.1], fingR='cam', head=[0.15, 0, 0]))), may=[dict(t=0, vi=[-0.9, 1.0, 1.8], nhin=[0.1, 0.9, 0.5], fov=44)],
     thoai=[nghi(0.3, 'Uy lực lớn thật — nhưng với Nguyên Anh… vẫn chưa đủ. Nếu ném mấy chục hạt cùng lúc — chắc thắng. Tiếc là… không làm nổi hạt thứ tư.')])
shot('s36', dai=5.0, **HANG, hu=BA_HAT(), nv=dict(vl=VLn(bieucam=[[0, dict(relaxed=0.3)], [2.2, dict(surprised=0.4, happy=0.2)]])), may=[dict(cam(goc=-20, xa=0.75, fov=28), den=dict(fov=26))],
     thoai=[nghi(0.3, 'Nếu gộp mấy hạt làm một — uy lực ắt nhân lên. Quan trọng hơn: gộp ba thành một… thì lại làm thêm được.')])
# ĐOẠN G — GỘP HẠT
DA_TRAN = [dict(loai='vat', ten='tang-da', vi=[round(math.cos(i * 0.785) * 0.9, 2), 0.05, round(0.3 + math.sin(i * 0.785) * 0.9, 2)], co=0.6) for i in range(8)]
PHU = [dict(loai='vat', ten='ngoc-phu', vi=[round(math.cos(i * 1.57 + 0.4) * 0.7, 2), 1.0, round(0.3 + math.sin(i * 1.57 + 0.4) * 0.7, 2)], co=1.0, tu=1.6 + i * 0.3) for i in range(4)] + [dict(loai='khien-sang', nv='vl', tu=2.8, mau='vang')]
shot('s37', dai=5.0, **HANG, hu=DA_TRAN + PHU + BA_HAT(), nv=dict(vl=VLn(TT(1.2, handR=[-0.2, 1.3, 0.5], fingR='chi'))), may=[dict(t=0, vi=[1.4, 1.8, 2.4], nhin=[0, 0.6, 0.3], fov=54)],
     thoai=[dan(0.3, 'Do dự một lúc — cậu bày một trận phòng ngự đơn giản bằng đá, tế mấy ngọc phù phòng ngự — lấy từ túi của người khác.')])
GOP = DA_TRAN + [dict(loai='khien-sang', nv='vl', tu=-2, mau='vang')]
shot('s38', dai=4.0, **HANG, hu=GOP + BA_HAT(), nv=dict(vl=VLn(TT(0.8, handR=[0.05, 1.15, 0.45], fingR='chi'), bieucam_co=dict(angry=0.8))), may=[cam(goc=20, xa=0.6, fov=28)])
H1, H2 = BA[0], BA[1]; GIUA = [(H1[0] + H2[0]) / 2, H1[1], H1[2]]
shot('s39', dai=5.0, **HANG, hu=GOP + [dict(loai='qua-cau', duong=[[0, *H1], [4.6, *GIUA]], r=0.012, mau=XANH), dict(loai='qua-cau', duong=[[0, *H2], [4.6, *GIUA]], r=0.012, mau=XANH), dict(loai='loe-diem', vi=GIUA, tu=0, mau='luc', co=0.1)] + HAT(BA[2], quang=0.06),
     nv=dict(vl=VLn(TT(None, handR=[0.05, 1.15, 0.45], fingR='chi'))), may=[dict(t=0, vi=[GIUA[0], GIUA[1] + 0.03, GIUA[2] + 0.45], nhin=GIUA, fov=32, den=dict(vi=[GIUA[0], GIUA[1] + 0.02, GIUA[2] + 0.25], fov=28))], am=dict(sfx=[['tim', 0.4, 0.6], ['tim', 1.6, 0.6], ['tim', 2.8, 0.6], ['tim', 4.0, 0.6]]),
     thoai=[dan(0.3, 'Tim cậu như nhảy lên tới cổ — sẵn sàng, hễ thấy không ổn là chạy.')])
shot('s40', dai=4.6, **HANG, hu=GOP + HAT(GIUA, quang=0.12, mau=[0.2, 0.85, 0.45]) + [dict(loai='hat-linh', tam=GIUA, r=0.4, cao=0.5, n=40, mau='trang', dung=1)], nv=dict(vl=VLn(TT(None, handR=[0.05, 1.15, 0.45], fingR='chi'))), may=[dict(t=0, vi=[GIUA[0] + 0.05, GIUA[1] + 0.03, GIUA[2] + 0.25], nhin=GIUA, fov=28)], cham=[[0, 4.6, 0.5]], am=dict(nhac='im'))
shot('s41', dai=4.0, **HANG, hu=GOP + HAT(GIUA, quang=0.08, mau=[0.15, 0.7, 0.38]) + HAT(BA[2], quang=0.06), nv=dict(vl=VLn()), may=[dict(t=0, vi=[GIUA[0], GIUA[1] + 0.02, GIUA[2] + 0.25], nhin=GIUA, fov=28)],
     thoai=[dan(0.3, 'Ngoài màu hơi đậm hơn — không có gì thay đổi.')])
shot('s42', dai=4.0, **HANG, hu=GOP + HAT(GIUA, quang=0.06, mau=[0.15, 0.7, 0.38]) + [dict(loai='qua-cau', duong=[[1.8, *BA[2]], [4.0, BA[2][0] - 0.05, BA[2][1], BA[2][2]]], r=0.012, mau=XANH)], nv=dict(vl=VLn(TT(1.6, handR=[0.05, 1.15, 0.45], fingR='chi'), bieucam=[[0, dict(surprised=0.4)], [1.4, dict(angry=0.4)]])), may=[cam(goc=-25, xa=0.7, fov=28)])
shot('s43', dai=3.6, **HANG, hu=GOP + HAT(GIUA, quang=0.06, mau=[0.15, 0.7, 0.38], den=1.0) + [dict(loai='qua-cau', duong=[[0, BA[2][0] - 0.05, BA[2][1], BA[2][2]], [1.0, *GIUA]], r=0.012, mau=XANH, den=1.0), dict(loai='loe-diem', vi=GIUA, tu=1.0, mau='luc', co=0.17)], nv=dict(vl=VLn()), may=[dict(t=0, vi=[GIUA[0], GIUA[1] + 0.03, GIUA[2] + 0.35], nhin=GIUA, fov=30)], hk=dict(va=[[1.0, 0.2]]), am=dict(sfx=[['tach', 1.0, 0.6]]))
shot('s44', dai=3.0, **HANG, hu=[dict(loai='loe-diem', vi=GIUA, tu=-1, mau='luc', co=0.21), dict(loai='hao-quang', nv='vl', tu=0.6, mau='lam2'), dict(loai='loe-diem', vi=[0, 0.6, 0.3], tu=1.0, mau='lam2', co=0.28)], nv=dict(vl=VLn(dict(hd='dung', vi=[200, 200], huong=0, t0=1.1), bieucam=[[0, dict(surprised=1)]])), may=[cam(goc=-15, xa=0.8, fov=30)], hk=dict(va=[[1.0, 0.2]]),
     thoai=[dan(1.2, 'Vương Lâm biến sắc — dùng một lần thuấn di.')])
shot('s45', dai=6.0, **RUNG, hu=SONG([0, 0], 90, 0.2, 7, 0.45) + BANG_HAT([0, 0], 25), nv={}, may=[dict(t=0, vi=[0, 30, 40], nhin=[0, 0, -6], fov=64, den=dict(vi=[0, 80, 90]))], cham=[[0.6, 5.0, 0.5]], hk=dict(loc='saturate(0.1) brightness(1.7) contrast(0.9)', loe=[[1.0, 0.5]]), am=dict(sfx=[['no', 0.2, 0.7], ['gio', 1.0, 0.6]]))
VLT = [-6, 3]
shot('s46', dai=5.0, **RUNG, hu=[dict(loai='loe-diem', vi=[VLT[0], 1.0, VLT[1]], tu=0.4, mau='lam2', co=0.28), dict(loai='man-sang', vi=[0, 0, -4], r=5.5, tu=-1, mau=0xeef4ff), dict(loai='suong', vi=[VLT[0] + 0.6, 0.2, VLT[1]], tu=1.6)],
     nv=dict(vl=VLd(dung([200, 200], 60), dung(VLT, 60, t0=0.5))), may=[dict(t=0, vi=[VLT[0] - 3, 2.2, VLT[1] + 4], nhin=[-2, 0.8, -1], fov=58)],
     thoai=[dan(0.9, 'Nghìn trượng bên ngoài — Vương Lâm hiện ra. Dù đã ở ngoài vòng, vẫn thấy lạnh từ chân chui vào.')])
shot('s47', dai=5.0, **RUNG, nv=dict(vl=VLd(dung(VLT, 60), bieucam_co=dict(surprised=0.3, angry=0.3), khong_chop=True)), may=[cam(goc=-25, xa=0.75, fov=28)], hk=dict(loc='saturate(0.7) brightness(1.1)'),
     thoai=[nghi(0.3, 'Phí một lần thuấn di… nhưng đáng. Hai hạt gộp là cực hạn — ba hạt… thì tự nổ.')])
# ĐOẠN H — THẠCH PHỦ MỚI
shot('s48', dai=5.0, **VACH, hu=KHOET(2.0), nv=dict(vl=VLd(dung([0, 1.0], 90), dung([0, 1.0], 180, t0=1.4, tu_huong=90, xoay=0.5), tt([0, 1.0], 180, t0=2.0, handR=[-0.1, 1.4, 0.6], fingR='chi'), di([0, 1.0], [0, -1.4], 3.6, 5.0), bieucam=[[0, dict(happy=0.3, sad=0.5)]])), may=[dict(t=0, vi=[2.6, 1.6, 4.4], nhin=[0, 1.2, -1], fov=52)], am=dict(sfx=[['no', 2.6, 0.4], ['da-vo', 2.9, 0.4]]),
     thoai=[dan(0.3, 'Hang cũ — không về được nữa.')])
PHU2 = dict(boicanh='hang-da', gio='dem', bc={})
shot('s49', dai=6.0, **PHU2, hu=BA_HAT(0.4, [[0.15, 0.7, 0.38], XANH, XANH]), nv=dict(vl=VLn(CHOP(0))), may=[dict(t=0, vi=[1.2, 1.3, 2.2], nhin=[0, 0.8, 0.3], fov=50)], chu=[dict(text='mấy ngày', kieu='goc', tu=0.4, den=5.6)],
     thoai=[dan(0.3, 'Mấy ngày — bù đủ ba hạt, gộp đã thạo. Gộp ra một hạt — rồi luyện hạt thứ tư: thành công. Ba là cực hạn — nhưng hai hạt gộp lại, chỉ tính là một.')])
shot('s50', dai=5.0, **PHU2, hu=BA_HAT(0, [[0.15, 0.7, 0.38], [0.15, 0.7, 0.38], XANH]), nv=dict(vl=VLn()), may=[dict(t=0, vi=[0.15, 0.7, 1.3], nhin=[0.15, 0.6, 0.5], fov=32)], chu=[dict(text='3 hạt — 2 hạt đã gộp', kieu='goc', tu=0.6, den=4.6)])
shot('s51', dai=4.0, **PHU2, nv=dict(vl=VLn(bieucam_co=dict(blink=1, relaxed=0.4))), may=[dict(t=0, vi=[1.0, 1.1, 2.0], nhin=[0, 0.75, 0.3], fov=46)], chu=[dict(text='hơn một tháng', kieu='goc', tu=0.4, den=3.6)],
     thoai=[dan(0.3, 'Làm xong — đã hơn một tháng. Thời hạn mở phong ấn Quyết Minh cốc — sắp tới.')])
# ĐOẠN I — TIỂU KIẾM
KIEM = [0.05, 0.8, 0.55]
shot('s52', dai=5.0, **PHU2, hu=[dict(loai='vat-bay', ten='kiem-bac', duong=[[0.8, 0, 0.84, 0.15], [1.6, *KIEM], [5.0, KIEM[0] + 0.03, KIEM[1] + 0.03, KIEM[2]]], co=0.7, mau=BANG), dict(loai='loe-diem', co=0.08, vi=KIEM, tu=1.2, mau='lam')], nv=dict(vl=VLn(bieucam=[[0.6, dict(aa=0.5)], [1.4, dict(relaxed=0.2)]])), may=[dict(t=0, vi=[0.5, 0.85, 1.3], nhin=[0.05, 0.8, 0.4], fov=36)], am=dict(sfx=[['kiem-rung', 1.2, 0.4]]))
shot('s53', dai=5.0, **PHU2, hu=[dict(loai='vat', ten='kiem-bac', nv='vl', xuong='rightHand', co=0.7, mau=BANG), dict(loai='khoi', vi=[0.15, 0.5, 0.4], tu=1.0, mau='trang')], nv=dict(vl=VLn(TT(None, handR=[0.15, 1.0, 0.45], fingR='palm'))), may=[dict(t=0, vi=[0.4, 0.7, 1.0], nhin=[0.15, 0.5, 0.35], fov=34)],
     thoai=[dan(0.3, 'Kiếm là vật huyết luyện — linh lực biến dị cũng khiến nó mang thuộc tính "cực".')])
shot('s54', dai=4.0, **PHU2, nv=dict(vl=VLn(TT(1.6, head=[0, 0.6, 0]), bieucam=[[1.6, dict(surprised=0.4, angry=0.3)]])), may=[cam(goc=-20, xa=0.8, fov=30)])
KQ5 = ['do', 'vang', 'trang', 'luc', 'tim']
KQ = lambda tu=0.2, n=25: [dict(loai='vet-sang', a=[round(math.cos(i * 0.9) * 40, 1), 18 + (i % 5) * 2, round(math.sin(i * 0.9) * 40 - 10, 1)], b=[round(math.cos(i * 0.9) * 8, 1), 6, round(math.sin(i * 0.9) * 8, 1)], tu=tu + (i % 7) * 0.2, den=tu + 1.6 + (i % 7) * 0.2, mau=KQ5[i % 5]) for i in range(n)]
shot('s55', dai=4.0, **QM, hu=KQ(), nv={}, may=[dict(t=0, vi=[0, 4, 24], nhin=[0, 10, 0], fov=64)], hk=dict(loc='saturate(0.6) hue-rotate(15deg) brightness(0.9)', fade_vao=0.3, fade_ra=0.3))
shot('s56', dai=3.0, **PHU2, nv=dict(vl=VLn(TT(None, head=[0, 0.6, 0]), bieucam_co=dict(angry=0.5), khong_chop=True)), may=[dict(cam(goc=-40, xa=0.7, fov=28), den=dict(fov=26))], thoai=[vl4(0.6, 'Là hắn?', to=0.8)])
# ĐOẠN K — LÝ SƠN BỊ VÂY (thung: LS giữa, năm nhóm vòng quanh; cửa hang trái trên)
LS_V = [0, 0]
NHOM = ['de-tu-huyen-dao-nam', 'de-tu-vo-phong', 'de-tu-phieu-mieu', 'hoang-y-de-tu', 'hac-y-nhan']
def VONG(r=4.0, n=20, nhin='ls', bo=(), **k):
    d = {}
    for i in range(n):
        if i in bo: continue
        a = i / n * 2 * math.pi; v = [round(math.cos(a) * r, 2), round(math.sin(a) * r, 2)]
        d[f'q{i}'] = dict(ma=NHOM[i * 5 // n], hd=[dung(v, round(math.degrees(math.atan2(-v[0], -v[1]))))], nhin=[[0, 'nv:' + nhin]] if nhin else [], bieucam_co=dict(angry=0.4))
    d.update(k); return d
LSd = lambda *hd, **k: dict(dict(ma='ly-son', hd=list(hd) or [dung(LS_V, 0, 'om')], bieucam_co=dict(surprised=0.6, sad=0.5)), **k)
CUA = [-9, -7]
TNVP_V = [round(math.cos(0.3) * 3.2, 2), round(math.sin(0.3) * 3.2, 2)]; TVP_V = [round(math.cos(1.6) * 3.6, 2), round(math.sin(1.6) * 3.6, 2)]
shot('s57', dai=5.0, **QM, nv=VONG(ls=LSd(), vl=VLd(dung([CUA[0], CUA[1]], 50, cao=6))), may=[dict(t=0, vi=[CUA[0] - 3.0, 9.6, CUA[1] - 3.4], nhin=[0, 0.5, 0], fov=52)])
shot('s58', dai=6.0, **QM, nv=VONG(bo=(1,), ls=LSd(), tn=dict(ma='trung-nien-mat-lanh', hd=[dung(TNVP_V, -105, 'om')], bieucam_co=dict(happy=0.3, angry=0.3))), may=[cam('tn', goc=25, xa=0.8, fov=30)],
     thoai=[noi('tnvp', 'tn', 0.4, 'Lý Sơn sư đệ — lệnh bài tư cách, Huyền Đạo Tông các ngươi chỉ cần một là đủ; ngươi lấy nhiều thế làm gì? Ngươi cứ đưa ra đây — chúng ta cũng sẽ không làm khó ngươi.')])
shot('s59', dai=3.6, **QM, nv=VONG(bo=(6,), ls=LSd(), tv=dict(ma='de-tu-vo-phong', hd=[dung(TVP_V, 180)], bieucam_co=dict(angry=0.8))), may=[cam('tv', goc=-25, xa=0.75, fov=28)], thoai=[noi('tvp', 'tv', 0.3, 'Lý Sơn — giao lệnh bài, không thì chết chắc.')])
shot('s60', dai=4.0, **QM, nv=VONG(ls=LSd(nhin=[[0, [3, 1.5, 1]], [1.2, [-3, 1.5, 1]], [2.4, [0, 1.5, -3]]], bieucam_co=dict(surprised=0.5, sad=0.7))), may=[cam('ls', goc=15, xa=0.7, fov=28)], chu=[dict(text='Lý Sơn — Huyền Đạo Tông', kieu='goc', tu=0.6, den=3.6)])
# ĐOẠN L — CHUYỆN LÝ SƠN (hồi tưởng ấm, hơi hài)
shot('s61', dai=5.0, boicanh='cho-huyen', gio='sang', bc={}, nv=dict(ls=LSd(dung([0, 0], 20, 'om'), bieucam_co=dict(happy=0.6)), vl=dict(ma='vuong-lam-20t-ao-do', hd=[dung([1.2, 1.2], -140)])), may=[dict(t=0, vi=[1.8, 1.5, 3.4], nhin=[0.5, 1.2, 0.5], fov=48)], hk=HOI,
     thoai=[dan(0.3, 'Lý Sơn — từng có dính dáng với Vương Lâm ở Hằng Nhạc. Lần này y đại diện Huyền Đạo Tông; trong đội — chỉ y là Ngưng Khí.')])
DOAN = {f'h{i}': dict(ma='de-tu-huyen-dao-nam', hd=[di([-1.2 + (i % 3) * 1.2, -4 - (i // 3) * 1.4], [-1.2 + (i % 3) * 1.2, 2 - (i // 3) * 1.4], 0, 5)], co=1.08) for i in range(6)}
shot('s62', dai=5.0, **QM, nv=dict(DOAN, ls=LSd(di([0, -3.3], [0, 2.7], 0, 5), co=0.9, bieucam_co=dict(happy=0.4))), may=[dict(t=0, vi=[3, 1.6, 6], nhin=dict(nv='ls', bo='nguc'), fov=50)], hk=HOI,
     thoai=[dan(0.3, 'Quyết Minh cốc chỉ giới hạn tu vi trên — Ngưng Khí cũng vào được. Nhưng hầu như không phái nào cử Ngưng Khí vào.')])
shot('s63', dai=6.0, boicanh='dai-dien', gio='sang', bc={}, hu=[dict(loai='vat', ten='ngoc-boi', vi=[0.0, 1.1, 0.35], co=1.2, tu=0.6, den=2.4), dict(loai='vat', ten='ngoc-boi', nv='ls', xuong='rightHand', co=1.2, tu=2.4)],
     nv=dict(p=dict(ma='phac-nam-tu', hd=[dung([0, 0.9], 180, 'sau'), tt([0, 0.9], 180, t0=0.4, handR=[0.0, 1.1, 0.5], fingR='palm')]), ls=LSd(dung([0, -0.2], 0, 'om'), tt([0, -0.2], 0, t0=2.2, spine=[0.35, 0, 0], handR=[0, 1.1, 0.4], fingR='cam'), bieucam_co=dict(happy=0.8))), may=[dict(t=0, vi=[1.6, 1.4, 2.2], nhin=[0, 1.2, 0.3], fov=44)], hk=HOI,
     thoai=[dan(0.3, 'Y được theo — vì ngoài làm pháp bảo, đan dược giả, còn có ngón trộm tuyệt diệu. Phác Nam Tử phá lệ cho y vào, còn cho một pháp bảo giúp y không bị phát hiện — chỉ là, dùng nhiều sẽ mất hiệu lực.')])
HON = [('de-tu-vo-phong', [-1.6, 0.4], 90), ('hac-y-nhan', [1.6, 0.2], -90), ('de-tu-phieu-mieu', [-1.2, -1.2], 60), ('hoang-y-de-tu', [1.4, -1.0], -60)]
HONd = lambda **k: dict({f'x{i}': dict(ma=m, hd=[dung(v, h), tt(v, h, t0=0.2 + i * 0.2, handR=[-0.2, 1.4, 0.5], fingR='chi')], bieucam_co=dict(angry=0.6)) for i, (m, v, h) in enumerate(HON)}, **k)
LB = lambda t0, vi: dict(loai='vat-bay', ten='lenh-bai', duong=[[t0, vi[0], 1.0, vi[1]], [t0 + 0.5, 0, 1.1, 0.4]], co=1.2, den=t0 + 0.6)
shot('s64', dai=6.0, **QM, hu=PHAP(0.2) + [LB(1.4 + i * 1.3, HON[i][1]) for i in range(3)], nv=HONd(ls=LSd(di([-1.0, 0], [1.0, 0], 0.6, 5.6), hon=[1, 0.95, 0.85], hon_mo=0.45, bieucam_co=dict(happy=0.7))), may=[dict(t=0, vi=[0, 2.2, 5], nhin=[0, 1, 0], fov=54)], hk=HOI, chu=[dict(text='4 lệnh bài', kieu='goc', tu=4.8, den=5.8)],
     thoai=[dan(0.3, 'Lý Sơn có chút bản lĩnh thật: nhờ đồng môn yểm hộ, nhân lúc đánh nhau mò được nhiều thứ — trong đó có ba lệnh bài. Cộng lệnh bài của Huyền Đạo Tông — họ nắm bốn cái.')])
shot('s65', dai=5.0, **QM, hu=PHAP(0.2) + PHAP(1.4) + PHAP(2.6), nv=HAI_TOAN(), may=[dict(t=0, vi=[-6, 2.4, 6], nhin=[0, 1.1, 0], fov=58)], hk=HOI, am=dict(sfx=[['keng', 0.4 + i * 0.4, 0.3] for i in range(8)]),
     thoai=[dan(0.3, 'Phái nào mất lệnh bài — đương nhiên đánh điên cuồng các phái khác, mong giành lại. Vì thế — trước đó mới có vô số trận đánh.')])
LS5 = [0.9, -0.7]
shot('s66', dai=6.0, **QM, hu=[LB(1.0, HON[3][1])], nv=HONd(**{f'x{i}': dict(ma=m, hd=[dung(v, h), dung(v, round(math.degrees(math.atan2(LS5[0] - v[0], LS5[1] - v[1]))), t0=2.6 + i * 0.15, tu_huong=h, xoay=0.3)], bieucam=[[2.6, dict(surprised=0.8, angry=0.4)]]) for i, (m, v, h) in enumerate(HON)},
     ls=LSd(dung(LS5, 90), tt(LS5, 90, t0=0.6, handR=[0.2, 1.0, 0.5], fingR='cam'), tt(LS5, 90, t0=2.0, handR=[0.1, 1.6, 0.3], fingR='cam'), hon_tu=[[0, 0.45], [2.2, 1.0]], bieucam=[[2.4, dict(surprised=1, aa=0.5)]], khong_chop=True)),
     may=[dict(t=0, vi=[3.2, 1.6, 3.2], nhin=[LS5[0], 1.2, LS5[1]], fov=44)], hk=dict(HOI, va=[[2.2, 0.1]]), am=dict(sfx=[['tach', 2.2, 0.4]]),
     thoai=[dan(0.3, 'Nhưng Lý Sơn quá tham — vào cốc, hễ thấy người là không nhịn được, dùng pháp bảo che dấu vết để trộm. Dùng nhiều — hiệu lực giảm dần. Tới lệnh bài thứ năm — pháp bảo mất hẳn hiệu lực. Y bị phát hiện.')])
S[-1]['nv']['ls']['hon'] = [1, 0.95, 0.85]; S[-1]['nv']['ls']['hon_mo'] = 0.45
S[-1]['nv']['ls'].pop('hon_tu'); S[-1]['nv']['ls']['hd'].append(dung([200, 200], 90, t0=2.2))
S[-1]['nv']['ls2'] = LSd(dung([200, 200], 90), tt(LS5, 90, t0=2.2, handR=[0.1, 1.6, 0.3], fingR='cam'), bieucam=[[2.2, dict(surprised=1, aa=0.5)]], khong_chop=True)
shot('s67', dai=5.0, **QM, nv=dict(ls=LSd(dung([0, 0], 90), di([0, 0], [6, 0.5], 0.8, 3.2)), a=dict(ma='de-tu-huyen-dao-nam', hd=[di([-1.5, 0.6], [0, 0.2], 0, 0.8), di([0, 0.2], [6, 0.9], 0.8, 3.2)]), b=dict(ma='de-tu-huyen-dao-nam', hd=[di([-1.6, -0.6], [0, -0.3], 0, 0.8), di([0, -0.3], [6, 0], 0.8, 3.2)])), may=[dict(t=0, vi=[2, 2.2, 6], nhin=[2, 1, 0], fov=58)], hk=HOI,
     thoai=[dan(0.3, 'May Huyền Đạo Tông kịp cứu — giữ được mạng. Nhưng chuyện lan ra — ai mất lệnh bài cũng hiểu cả. Họ thôi đánh nhau, cùng kéo tới chỗ tập hợp của Huyền Đạo Tông.')])
shot('s68', dai=5.0, **QM, hu=[dict(loai='bui-no', vi=[1.6, 0.1, 1.8], tu=2.0), dict(loai='khoi', vi=[1.6, 0.2, 1.8], tu=2.2)], nv=dict(VONG(r=4.5, n=12, nhin=None), **{f'h{i}': dict(ma='de-tu-huyen-dao-nam', hd=[dung([-0.8 + i * 0.5, -0.4], 0)], bieucam_co=dict(sad=0.4, surprised=0.5)) for i in range(4)}, ls=LSd(di([0, 0.6], [1.6, 1.6], 0.4, 2.0), dict(hd='ngoi-bet', vi=[1.6, 1.8], huong=0, t0=3.4), dung([200, 200], 0, t0=4.4))),
     may=[dict(t=0, vi=[3.6, 1.8, 4.4], nhin=[1.0, 0.8, 0.8], fov=50)], hk=HOI,
     thoai=[dan(0.3, 'Đệ tử Huyền Đạo Tông bị vây. Lý Sơn thấy không ổn — lẻn ra qua địa đạo đào sẵn.')])
shot('s69', dai=5.0, **QM, nv=dict(ls=LSd(dung([0, 0], 90), di([0, 0], [8, 0.4], 1.4, 5.0, chay=True), bieucam=[[1.0, dict(surprised=1, aa=0.6)]]), a=dict(ma='de-tu-vo-phong', hd=[dung([-2.6, -1.8], 60), tt([-2.6, -1.8], 60, t0=0.8, handR=[-0.3, 1.5, 0.7], fingR='chi')], bieucam_co=dict(angry=0.7))), may=[dict(t=0, vi=[0, 1.6, 5], nhin=dict(nv='ls', bo='nguc'), fov=52, den=dict(vi=[4, 1.6, 5]))], hk=HOI)
DUOI = [dict(loai='vet-sang', a=[-20 - (i % 5) * 3, 6 + (i % 4), -6 + (i % 7) * 2], b=[-4 - (i % 5), 3 + (i % 3), -3 + (i % 7)], tu=0.2 + (i % 6) * 0.2, den=4.8, mau=KQ5[i % 5]) for i in range(30)]
shot('s70', dai=5.0, **QM, hu=DUOI, nv=dict(ls=LSd(di([2, 0], [4, 0], 0, 1.6, chay=True), dung([4, 0], -90, t0=1.6, tu_huong=90, xoay=0.4), tt([4, 0], -90, t0=2.2, spine=[0.3, 0, 0], head=[-0.3, 0, 0]), bieucam=[[1.8, dict(surprised=1, sad=0.8, aa=0.6)]])), may=[dict(t=0, vi=[7, 1.4, 2.4], nhin=[0, 3, 0], fov=62)],
     thoai=[dan(0.3, 'Chạy mấy bước ngoái lại — suýt ngã quỵ: sau lưng hơn trăm người ngự kiếm đuổi — rõ ràng đều là Trúc Cơ. Thế là — có cảnh vừa rồi.')])
# ĐOẠN M — QUỲ
LB3 = [dict(loai='vat', ten='lenh-bai', vi=[-0.2 + 0.2 * i, 0.02, 0.5], rot=[-1.5708, 0, 0], co=1.2, tu=1.6 + i * 0.3) for i in range(3)]
shot('s71', dai=4.0, **QM, hu=LB3, nv=VONG(ls=LSd(dung(LS_V, 0, 'om'), dict(hd='quy', vi=LS_V, huong=0, t0=0.5), tt(LS_V, 0, t0=1.4, spine=[0.4, 0, 0], handR=[0.1, 0.3, 0.5], fingR='palm'), dict(hd='quy', vi=LS_V, huong=0, t0=2.8), bieucam_co=dict(sad=0.7, surprised=0.3))), may=[cam('ls', bo='nguc', goc=20, xa=1.4, fov=36)], hk=dict(va=[[0.5, 0.06]]), am=dict(sfx=[['go-duc', 0.5, 0.6]]))
QUY_LS = lambda **k: LSd(dict(hd='quy', vi=LS_V, huong=0), **k)
LB3c = [dict(h, tu=-1) for h in LB3]
XONG = {i: 0.8 for i in (0, 1, 4, 5, 8, 9)}
def VONG_XONG():
    d = VONG(ls=QUY_LS())
    for i in (0, 4, 8):
        k = f'q{i}'; v = d[k]['hd'][0]['vi']; d[k]['hd'].append(di(v, [v[0] * 0.5, v[1] * 0.5], 0.6, 1.8)); d[k]['bieucam_co'] = dict(angry=0.8)
    for i in (2, 6, 10):
        k = f'q{i}'; v = d[k]['hd'][0]['vi']; d[k]['hd'].append(di(v, [v[0] * 0.6, v[1] * 0.6], 1.0, 2.0)); d[k]['hd'].append(tt([v[0] * 0.6, v[1] * 0.6], d[k]['hd'][0]['huong'], t0=2.0, handR=[-0.3, 1.4, 0.5], handL=[0.3, 1.4, 0.5], fingR='palm', fingL='palm'))
    return d
shot('s72', dai=5.0, **QM, hu=LB3c, nv=VONG_XONG(), may=[dict(t=0, vi=[0, 6, 8], nhin=[0, 0.6, 0], fov=58)],
     thoai=[dan(0.6, 'Ba phái mất lệnh bài — mỗi phái xông ra mấy người định nhặt. Phái khác sao để họ được — cùng nhau ngăn lại.')])
# ĐOẠN N — VL TỚI (từ trái trên lao xuống phải)
VLG = [-4.6, -0.2]
shot('s73', dai=4.0, **QM, hu=LB3c + [dict(loai='vet-sang', a=[CUA[0], 7.2, CUA[1]], b=[VLG[0], 1.0, VLG[1]], tu=1.2, den=2.2, mau='lam')], nv=VONG(ls=QUY_LS(), vl=VLd(dung(CUA, 50, cao=6), bay([[1.2, CUA[0], 6, CUA[1]], [2.2, VLG[0], 0, VLG[1]]], t0=1.2), dung(VLG, 90, t0=2.2))), may=[dict(t=0, vi=[-2, 3.5, 9], nhin=[-4, 2.6, -2], fov=62)], hk=dict(va=[[1.2, 0.1]]))
S[-1]['nv']['vl']['bieucam_co'] = dict(angry=0.5)
NEM = lambda k, v, t0: dict(ma=NHOM[int(k[1:]) * 5 // 20], hd=[dung(v, -90), di(v, [v[0] - 6, v[1] + 2], t0, t0 + 0.6), dict(hd='nga', vi=[v[0] - 6, v[1] + 2], huong=-90, t0=t0 + 0.6)], bieucam=[[t0, dict(surprised=1, aa=0.6)]])
shot('s74', dai=4.6, **QM, hu=LB3c + [dict(loai='ban-tay-khi', nv='vl', dich='q10', tu=0.8, chop=1.2, tan=1.8, lon=1.4), dict(loai='ban-tay-khi', nv='vl', dich='q11', tu=2.4, chop=2.8, tan=3.4, lon=1.4)],
     nv=dict(VONG(ls=QUY_LS(), bo=(10, 11)), q10=NEM('q10', [-3.4, 0.2], 1.2), q11=NEM('q11', [-2.8, -0.6], 2.8), vl=VLd(di(VLG, [-3.0, 0], 0, 4.6), tt([-3.6, 0], 90, t0=0.8, handR=[-0.3, 1.4, 0.6], fingR='chop'), bieucam_co=dict(angry=0.5))), may=[dict(t=0, vi=[-4, 1.6, 4], nhin=dict(nv='vl', bo='nguc'), fov=52, den=dict(vi=[-2.4, 1.6, 4]))], hk=dict(va=[[1.2, 0.08], [2.8, 0.08]]))
S[-1]['nv']['vl']['hd'] = [di(VLG, [-3.0, 0], 0, 4.6)]
shot('s75', dai=5.0, **QM, nv=VONG(r=4.6, ls=QUY_LS(), nhin='vl', vl=VLd(dung([-3.0, 0], 90))), may=[dict(t=0, vi=[4, 1.8, 3], nhin=[-1, 1.3, 0], fov=56)],
     thoai=[noi('ngu', None, 0.3, 'Là hắn… ác ma đó!', to=0.9), dan(None, 'Không ít người từng thấy Vương Lâm trong cốc — kinh hãi kêu khổ, dừng chân không dám tiến.')])
S[-1]['nv'].update({k: dict(v, bieucam_co=dict(surprised=0.8, sad=0.6)) for k, v in S[-1]['nv'].items() if k.startswith('q')})
VLK = [-2.6, 0]
XONG3 = [('de-tu-vo-phong', [-1.6, 0.8]), ('hac-y-nhan', [-1.4, -0.9]), ('de-tu-phieu-mieu', [-1.0, 0.1])]
KIEM_LOE = [dict(loai='vat-bay', ten='kiem-bac', duong=[[0.6, VLK[0] + 0.4, 1.4, VLK[1]], [1.4, VLK[0] + 0.6, 1.4, VLK[1]]] + [[1.8 + i * 0.7, v[0], 1.3, v[1]] for i, (m, v) in enumerate(XONG3)] + [[4.2, VLK[0] + 0.4, 1.4, VLK[1]]], co=0.7, mau=BANG)] + [dict(loai='loe-diem', vi=[v[0], 1.3, v[1]], tu=1.8 + i * 0.7, mau='lam2', co=0.08) for i, (m, v) in enumerate(XONG3)] + [dict(loai='suong-gia', nv=f'x{i}', tu=1.8 + i * 0.7) for i in range(3)]
shot('s76', dai=5.0, **QM, hu=LB3c + KIEM_LOE, nv=dict(VONG(r=4.8, ls=QUY_LS(), nhin='vl'), **{f'x{i}': dict(ma=m, hd=[di([v[0] + 1.2, v[1]], v, 0, 1.0), dict(hd='nga', vi=v, huong=-90, t0=3.0 + i * 0.3)], bieucam_co=dict(angry=0.7)) for i, (m, v) in enumerate(XONG3)}, vl=VLd(dung(VLK, 90), bieucam_co=dict(angry=0.5))),
     cham=[[1.0, 4.0, 0.5]], may=[dict(t=0, vi=[-3.4, 1.5, 3.6], nhin=[-1.6, 1.2, 0], fov=54)], hk=dict(va=[[1.8, 0.08], [2.5, 0.08], [3.2, 0.08]]), am=dict(sfx=[['tach', 1.8 + i * 0.7, 0.5] for i in range(3)]))
shot('s77', dai=5.0, **QM, hu=[dict(loai='vat-bay', ten='kiem-bac', duong=[[0, VLK[0] + 0.5, 1.5, VLK[1] + 0.3], [5, VLK[0] + 0.5, 1.52, VLK[1] + 0.3]], co=0.7, mau=BANG)], nv=dict(vl=VLd(dung(VLK, 90), nhin=[[0, [VLK[0] + 0.5, 1.5, VLK[1] + 0.3]]], bieucam_co=dict(angry=0.5, sad=0.2))), may=[cam(goc=-30, xa=0.8, fov=28)],
     thoai=[nghi(0.3, 'Mấy hôm trước đã thấy — kiếm có vấn đề. Từ khi linh lực biến dị, điều khiển không còn thuận tay như trước… May — cảm giác không nặng; tăng sức khống chế là bỏ qua được.')])
CV = [-1.0, 0.6]
shot('s78', dai=5.0, **QM, hu=[dict(loai='vat-bay', ten='bat', duong=[[0.4, CV[0], 2.2, CV[1]], [1.2, VLK[0] + 0.8, 2.0, VLK[1]], [1.6, VLK[0] + 0.9, 0.1, VLK[1]]], co=2.0), dict(loai='suong', vi=[VLK[0] + 0.9, 1.4, VLK[1]], tu=1.0), dict(loai='suong-gia', nv='c', tu=1.2)],
     nv=dict(vl=VLd(dung(VLK, 90)), c=dict(ma='thanh-nien-ao-hoa', hd=[dung(CV, -90), tt(CV, -90, t0=0.2, handR=[-0.1, 1.8, 0.4], fingR='cam'), dict(hd='nga', vi=CV, huong=-90, t0=3.0)], bieucam_co=dict(angry=0.7))), may=[dict(t=0, vi=[-1.8, 1.2, 3.6], nhin=[-1.6, 1.4, 0.2], fov=52)], hk=dict(va=[[1.0, 0.1]]), am=dict(sfx=[['tach', 1.0, 0.5], ['keng', 1.6, 0.5]]),
     thoai=[dan(0.3, 'Dưới linh lực cực cảnh — không Trúc Cơ nào cản nổi. Kẻ cầm pháp bảo trưởng bối tặng — pháp bảo cũng thành cục băng. Với tu sĩ cực cảnh — pháp bảo tốt nhất trên người, chính là linh lực.')])
BUOC = [[VLK[0] + 0.5 * i, 0] for i in range(6)]
shot('s79', dai=6.0, **QM, hu=[dict(loai='suong-gia', nv=f'b{i}', tu=0.9 + i * 1.0) for i in range(5)] + [dict(loai='loe-diem', vi=[BUOC[i][0] + 0.6, 1.3, 0.6 * (-1) ** i], tu=0.9 + i * 1.0, mau='lam2', co=0.08) for i in range(5)],
     nv=dict(VONG(r=6.0, ls=QUY_LS(), nhin='vl'), **{f'b{i}': dict(ma=NHOM[i], hd=[dung([BUOC[i][0] + 0.6, 0.6 * (-1) ** i], 90 if i % 2 else -90), dict(hd='nga', vi=[BUOC[i][0] + 0.6, 0.6 * (-1) ** i], huong=-90, t0=1.5 + i * 1.0)]) for i in range(5)}, vl=VLd(di(BUOC[0], BUOC[5], 0.4, 5.4), khong_chop=True, bieucam_co=dict(angry=0.5))),
     may=[dict(t=0, vi=[-1.6, 1.4, 4.2], nhin=dict(nv='vl', bo='nguc'), fov=54, den=dict(vi=[0.6, 1.4, 4.2]))], chu=[dict(text=str(i + 1), kieu='goc', tu=0.9 + i * 1.0, den=1.8 + i * 1.0) for i in range(5)], am=dict(sfx=[['tach', 0.9 + i * 1.0, 0.4] for i in range(5)]),
     thoai=[dan(0.3, 'Năm bước — mỗi bước, mấy người chết dưới kiếm.')])
# ĐOẠN O — CỐ NHÂN
VLL = [-0.6, 0.6]
LB_BAY = [dict(loai='vat-bay', ten='lenh-bai', duong=[[1.2, -0.2 + 0.2 * i, 0.02, 0.5], [1.8, VLL[0] + 0.15, 1.1, VLL[1] + 0.2]], co=1.2, den=2.6) for i in range(3)]
shot('s80', dai=6.0, **QM, hu=LB_BAY, nv=dict(VONG(r=7, n=16, ls=LSd(dict(hd='quy', vi=LS_V, huong=0), tt(LS_V, 0, spine=[0.5, 0, 0], head=[0.4, 0, 0]), bieucam_co=dict(sad=0.9))), vl=VLd(dung(VLL, 135), tt(VLL, 135, t0=1.0, handR=[0.3, 1.0, 0.5], fingR='chop'), dung(VLL, 135, t0=2.6), bieucam_co=dict(angry=0.4, relaxed=0.4))),
     may=[dict(t=0, vi=[1.8, 1.6, 2.2], nhin=[-0.3, 0.9, 0.3], fov=46)],
     thoai=[vl4(3.0, 'Đem hết lệnh bài ngươi có ra đây — không thì, chết!')])
LSQ = lambda **k: LSd(dict(hd='quy', vi=LS_V, huong=0), **k)
shot('s81', dai=6.0, **QM, nv=dict(ls=LSQ(nhin=[[0, 'nv:vl']], bieucam=[[0, dict(sad=0.8)], [0.6, dict(surprised=1, aa=0.7)], [4.2, dict(surprised=0.8, sad=0.9, aa=0)]]), vl=VLd(dung(VLL, 135))), may=[dict(cam('ls', goc=-20, xa=0.7, fov=28, cao=0.05), den=dict(fov=25))], hk=dict(va=[[0.6, 0.08]]),
     thoai=[noi('lson', 'ls', 0.8, 'Ngươi… Vương Lâm!!', to=1.1), dan(None, 'Trong lòng y — sóng to gió lớn.')])
shot('s81a', dai=4.0, **QM, nv=dict(ls=LSQ(nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.6, sad=0.9), mau=[0.92, 0.9, 0.9]), vl=VLd(dung(VLL, 135))), may=[cam('ls', goc=25, xa=0.65, fov=26)],
     thoai=[dan(0.2, 'Giờ y mới ngẩn ra nhận thấy: khoảng cách giữa y và Vương Lâm — trời với đất. Mới mấy năm — đối phương đã nhẹ nhàng chém liền Trúc Cơ — tiến bộ quá kinh người.')])
TAT_V = [3.2, 2.4]
shot('s82', dai=8.0, **QM, nv=dict(VONG(r=7, n=16, nhin='vl', bo=(1,)), ls=LSQ(), vl=VLd(dung(VLL, 135), dung(VLL, 60, t0=4.6, tu_huong=135, xoay=0.4), khong_chop=True, bieucam_co=dict(relaxed=0.5, angry=0.3)), t=dict(ma='dao-nhan-phieu-mieu-truc-co', hd=[dung(TAT_V, -120)], bieucam_co=dict(sad=0.4, surprised=0.3))),
     may=[dict(t=0, vi=[-3, 2.2, 6], nhin=[0.6, 1.1, 0.8], fov=56, den=dict(vi=[-1.6, 1.8, 4.4])), cam('t', goc=20, xa=0.8, fov=28, t=3.0), cam('vl', goc=-25, xa=0.7, fov=26, t=5.8)], hk=dict(fade_ra=0.5), chu=[dict(text='Tập sau: Liễu Mi', kieu='giua', tu=6.8, den=8.0)], am=dict(sfx=[['gio', 6.6, 0.5]]),
     thoai=[dan(0.3, 'Nghe cậu nói — nhớ cảnh cậu chém Trúc Cơ tuỳ ý, lại nhớ lời đồn trong cốc — ai nấy lạnh lòng.'), noi('tat', 't', 3.2, 'Đạo hữu — có thể cho ta biết… ngươi tu vi gì?'), vl4(6.0, 'Trúc Cơ.', to=0.8)])

for s in S:  # đạo cụ cầm tay: hu vat nv/xuong → cam của nhân vật (engine chỉ gắn xương qua cam)
    con = []
    for h in s.get('hu', []):
        if h.get('loai') == 'vat' and h.get('nv'):
            v = s['nv'].get(h['nv'])
            if v is not None: v.setdefault('cam', list(v.get('cam', []))); v['cam'] = v['cam'] + [[h['ten'], h.get('xuong', 'rightHand'), dict(scale=h.get('co', 1.0))]]
        else: con.append(h)
    if 'hu' in s: s['hu'] = con
for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-54', tieu_de='Tiên Nghịch — Tập 54: Hạt gạo xanh', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
