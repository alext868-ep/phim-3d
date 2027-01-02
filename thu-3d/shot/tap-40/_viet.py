# Sinh shot Tập 40 "Lời nguyền" (cuối Chương 84 – 85 – đầu 86) theo kich-ban/tap-40.md. Chạy: python shot/tap-40/_viet.py
# Bối cảnh: 'man-hoang' (ngoài cổ thụ) · 'hang-da' tô nâu gỗ = hốc cây B65 (VL ngồi (0,·,0.4), Đằng Lệ lơ lửng trước mặt (0,·,−0.6)) · 'dinh-nui' trời tím (Đằng Hoá Nguyên) · 'man-hoang' song (tắm sông)
# Dàn dựng nghi thức đoạt cơ bằng ÁNH SÁNG + QUẢ CẦU ('qua-cau': huyết đỏ sẫm, nhục hồng tím, cốt trắng xám, hồn tím); thân Đằng Lệ chỉ thấy bóng, không cận.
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
def vl4(at, text, nv='vl', **k): return noi('vl4', nv, at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
def hon(at, text, **k): return noi('dl', None, at, text, **k)
def dhn(at, text, nv=None, **k): return noi('dhn', nv, at, text, **k)
VL4, VL27, VL27D, DLT, DHN = 'vuong-lam-24t-toc-dai', 'vuong-lam-27t-truc-co', 'vuong-lam-27t-truc-co-den', 'dang-le-tham-hai', 'dang-hoa-nguyen'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
HOLO = [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.03])]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
HOC = dict(boicanh='hang-da', gio='dem', bc={})
GO = dict(loc='sepia(0.45) brightness(0.75) saturate(1.2)')
VLc = lambda *p, **k: dict(dict(ma=VL4, hd=[dict(hd='toa-thien', vi=[0, 0.5], huong=180, p=dict(p[0]) if p else None)], cam=CHAU_CO), **k)
QUYET = dict(handR=[-0.1, 1.05, 0.38], handL=[0.1, 1.05, 0.38], fingR='chi', fingL='chi')
DL_V = [0, -0.55]
DLb = lambda *hd, **k: dict(dict(ma=DLT, mau=[0.35, 0.35, 0.4], hd=list(hd) or [tt(DL_V, 0, cao=0.35, spine=[-0.1, 0, 0], head=[0.2, 0, 0])], khong_chop=True, bieucam_co=dict(blink=1, sad=0.6)), **k)
BANG = [0.62, 0.82, 1.0]
VU = lambda **k: dict({'loai': 'hat-linh', 'tam': [0, 1.2, -0.05], 'r': 0.3, 'cao': 0.3, 'n': 50, 'mau': 'lam2'}, **k)
CAU = dict(huyet=[0.75, 0.05, 0.08], nhuc=[0.85, 0.35, 0.6], cot=[0.82, 0.8, 0.76], hon=[0.6, 0.3, 1.0])
VT = dict(huyet=[-0.35, 1.75, -0.2], nhuc=[0.35, 1.75, -0.2], cot=[0, 1.45, -0.25], hon=[0, 2.05, -0.2])
def Q(ten, tu=-5, **k): return dict({'loai': 'qua-cau', 'vi': VT[ten], 'mau': CAU[ten], 'r': 0.045, 'tu': tu}, **k)
MAY_HOC = [dict(t=0, vi=[1.0, 1.3, 1.4], nhin=[0, 1.1, -0.2], fov=52)]
MAY_BEN = [dict(t=0, vi=[-1.2, 1.2, 0.2], nhin=[0.2, 1.2, -0.4], fov=48)]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='man-hoang', gio='trang-dem', bc={}, nv=dict(dlt=dict(ma=DLT, mau=BANG, hd=[dict(hd='ngoi-bet', vi=[0.6, -0.4], huong=-90)], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.8))), may=[cam('dlt', goc=10, xa=0.8, fov=28)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm liều mạng đánh cược — giết được Đằng Lệ, đóng băng y. Tư Đồ Nam nói: dùng y làm lô đỉnh cho đoạt cơ đại pháp — đáng.')])
shot('s02', dai=2.6, **HOC, may=[dict(t=0, vi=[0, 1.2, 1.5], nhin=[0, 1.1, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 40: Lời nguyền', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — HỐC CÂY
MH = dict(boicanh='man-hoang', gio='chieu', bc={})
shot('s03', dai=4.6, **MH, hu=[dict(loai='loe-diem', vi=[0, 1.2, 0.35], tu=t, mau='do', co=0.07) for t in (0.4, 1.4, 2.4, 3.4)], nv=dict(vl=dict(ma=VL4, hd=[dict(hd='toa-thien', vi=[0, 0.5], huong=180)], cam=CHAU_CO, bieucam_co=dict(blink=1)), dlt=dict(ma=DLT, mau=BANG, hd=[dict(hd='ngoi-bet', vi=[0, -0.4], huong=0)], khong_chop=True)),
     may=[dict(t=0, vi=[1.6, 1.3, 1.6], nhin=[0, 0.9, 0], fov=44)], thoai=[dan(0.4, 'Tư Đồ Nam truyền khẩu quyết đoạt cơ đại pháp và từng điều cần chú ý — tới khi màn đêm buông mới giảng xong.')])
CAY = [2.2, -2.4]
shot('s04', dai=3.6, boicanh='man-hoang', gio='trang-dem', bc={}, hu=[dict(loai='phi-kiem-la', duong=[[0.3, 0.2, 1.3, 0.3], [0.9, CAY[0] - 0.6, 1.2, CAY[1] + 0.4], [1.6, CAY[0] - 0.4, 1.0, CAY[1] + 0.2], [3.6, CAY[0] - 0.5, 1.2, CAY[1] + 0.5]], mau=[[0, 'luc']], co=0.7, tu=0.3), dict(loai='bui-no', vi=[CAY[0] - 0.5, 1.0, CAY[1] + 0.4], tu=0.9, co=0.6)],
     nv=dict(vl=dict(ma=VL4, hd=[dung([0, 0.5], 135), tt([0, 0.5], 135, t0=0.3, handR=[-0.1, 1.3, 0.5], fingR='chi')], cam=CHAU_CO)), may=[dict(t=0, vi=[-1.5, 1.6, 2.8], nhin=[1.4, 1.4, -1.4], fov=52)], hk=dict(va=[[0.9, 0.1]]))
shot('s05', dai=3.0, boicanh='man-hoang', gio='trang-dem', bc={}, hu=[dict(loai='kim-giao', tam=[CAY[0] - 0.6, 1.4, CAY[1] + 0.6], r=1.0, toc=0.5)], nv=dict(vl=dict(ma=VL4, hd=[dict(hd='dung-kiem', duong=[[0.4, 0, 0, 0.5], [1.4, CAY[0] - 0.5, 0.6, CAY[1] + 0.4], [1.6, CAY[0] - 0.4, 0.6, CAY[1] + 0.2]], lech=0), dict(hd='dung', vi=[300, 300], huong=0, t0=1.7)], cam=CHAU_CO)),
     may=[dict(t=0, vi=[-1.5, 1.6, 2.8], nhin=[1.4, 1.2, -1.4], fov=52)])
shot('s06', dai=4.0, **HOC, nv=dict(vl=VLc(dict(handR=[-0.05, 1.55, 0.2], fingR='palm', head=[-0.1, 0, 0]), cam=CHAU_CO + HOLO), dlt=dict(ma=DLT, mau=BANG, hd=[dict(hd='ngoi-bet', vi=DL_V, huong=0)], khong_chop=True)), may=[cam(goc=30, xa=0.9, fov=32)], hk=GO)
S[-1]['nv']['vl']['hd'].append(dict(hd='toa-thien', vi=[0, 0.5], huong=180, t0=2.0))
S[-1]['nv']['vl']['bieucam'] = [[2.0, dict(blink=1)]]
# ĐOẠN C — HUYẾT
shot('s07', dai=3.6, **HOC, hu=[VU(tu=0.6), dict(loai='phun-khi', nv='vl', den_vi=[0, 1.2, -0.05], tu=0.4, den=1.0, mau=[0.5, 0.8, 1.0], day=0.05), dict(loai='loe-diem', vi=[0, 1.2, -0.05], tu=1.6, mau='lam2', co=0.2)], nv=dict(vl=VLc(bieucam=[[0.3, dict(aa=0.6)]]), dlt=dict(ma=DLT, mau=BANG, hd=[dict(hd='ngoi-bet', vi=DL_V, huong=0)])),
     cham=[[0.6, 2.8, 0.5]], may=[cam(goc=-40, xa=1.3, fov=34)], hk=GO)
S[-1]['nv']['vl']['hd'].append(dict(hd='toa-thien', vi=[0, 0.5], huong=180, t0=1.4, p=QUYET))
VU_SOI = lambda **k: VU(n=90, r=0.35, **k)
shot('s08', dai=4.0, **HOC, hu=[VU_SOI(tu=0)] + [dict(loai='loe-diem', vi=[0, 1.2, -0.05], tu=t, mau='lam2', co=0.15) for t in (0.4, 1.2, 2.0, 2.8)], nv={}, may=[dict(t=0, vi=[0.5, 1.3, 0.6], nhin=[0, 1.2, -0.05], fov=40)], hk=GO)
shot('s09', dai=3.6, **HOC, hu=[VU_SOI(tu=0), dict(loai='loe-diem', vi=[0, 1.2, 0.35], tu=1.2, mau='lam2', co=0.15)], nv=dict(vl=VLc(QUYET), dlt=dict(ma=DLT, mau=BANG, hd=[dict(hd='ngoi-bet', vi=DL_V, huong=0), tt(DL_V, 0, t0=0.6, cao=0.35, spine=[-0.1, 0, 0])], khong_chop=True)), may=MAY_BEN, hk=GO)
S[-1]['nv']['dlt']['mau'] = [0.35, 0.35, 0.4]
shot('s10', dai=4.0, **HOC, hu=[dict(loai='phun-khi', tu_vi=[0, 1.2, -0.05], den_vi=[0, 1.55, -0.45], tu=0.2, den=3.2, mau=[0.5, 0.8, 1.0], day=0.05, xoan=1)], nv=dict(dlt=DLb(bieucam_co=dict(blink=1, sad=1))), may=MAY_BEN, hk=dict(GO, rung=[[1.0, 0.2]]))
shot('s11', dai=4.0, **HOC, hu=[dict(loai='loe-diem', vi=[0.05, 1.3, 0.2], tu=0.8, mau='do', co=0.25), dict(loai='loe-diem', vi=[0, 1.25, -0.45], tu=2.4, mau='do', co=0.3)], nv=dict(vl=VLc(dict(handR=[-0.05, 1.25, 0.45], fingR='chi')), dlt=DLb()), cham=[[0.6, 3.0, 0.5]], may=[cam(bo='tayP', goc=-40, xa=1.0, fov=34)], hk=GO)
HUYET_LEN = dict(loai='hat-linh', tam=[0, 1.6, -0.5], r=0.35, cao=0.6, n=60, mau='do')
shot('s12', dai=4.6, **HOC, hu=[HUYET_LEN, Q('huyet', tu=1.0, r=0.05)], nv=dict(dlt=DLb(mau=[0.55, 0.25, 0.25])), may=MAY_BEN, hk=dict(GO, rung=[[0.4, 0.3]]))
shot('s13', dai=3.6, **HOC, hu=[Q('huyet', r=0.07), dict(loai='loe-diem', vi=[0, 1.25, -0.45], tu=1.6, mau='do', co=0.3)], nv=dict(vl=VLc(dict(handR=[-0.05, 1.25, 0.45], fingR='chi'), khong_chop=True, bieucam_co=dict(angry=0.6))), may=[cam(goc=-25, xa=0.75, fov=28)], hk=GO)
shot('s14', dai=4.6, **HOC, hu=[dict(HUYET_LEN, n=140, r=0.5), Q('huyet', tu=0.4, r=0.3)], nv=dict(dlt=DLb(mau=[0.85, 0.85, 0.85])), cham=[[0.6, 3.6, 0.5]], may=MAY_HOC, hk=GO)
shot('s15', dai=4.6, **HOC, hu=[Q('huyet', r=0.3, co=[[0.6, 0.8], [1.4, 0.6], [2.2, 0.45], [3.0, 0.3]])], nv=dict(vl=VLc(QUYET, bieucam_co=dict(angry=0.5, sad=0.3))), cham=[[0.6, 3.6, 0.5]], may=[cam(goc=-40, xa=1.3, fov=34)], hk=GO)
HUYET = Q('huyet', r=0.07)
shot('s16', dai=3.6, **HOC, hu=[HUYET, VU(tu=0.6), dict(loai='phun-khi', tu_vi=[0, 1.2, -0.05], den_vi=[0, 1.55, -0.45], tu=2.0, den=3.6, mau=[0.5, 0.8, 1.0], day=0.05)], nv=dict(vl=VLc(QUYET, bieucam_co=dict(sad=0.5)), dlt=DLb(mau=[0.85, 0.85, 0.85])), may=MAY_HOC, hk=GO)
# ĐOẠN D — NHỤC, CỐT
shot('s17', dai=3.0, **HOC, hu=[HUYET], nv=dict(dlt=DLb(mau=[0.85, 0.85, 0.85], khong_chop=True, bieucam_co=dict(surprised=0.8, angry=0.6))), may=[cam('dlt', goc=0, xa=0.6, fov=30)], hk=dict(GO, loc='sepia(0.45) brightness(0.55) saturate(1.2)'))
shot('s18', dai=4.0, **HOC, hu=[HUYET, dict(loai='loe-diem', vi=[0, 1.25, 0.3], tu=1.4, mau='do', co=0.2), dict(loai='loe-diem', vi=[0, 1.9, -0.5], tu=2.2, mau='do', co=0.2)], nv=dict(vl=VLc(dict(handR=[-0.05, 1.4, 0.45], fingR='chi'))), cham=[[0.6, 3.0, 0.5]], may=[cam(bo='tayP', goc=-40, xa=1.0, fov=34)], hk=GO)
shot('s19', dai=4.6, **HOC, hu=[HUYET, dict(loai='hat-linh', tam=[0, 1.5, -0.5], r=0.3, cao=0.3, n=60, mau='tim2')], nv=dict(dlt=DLb(mau=[0.3, 0.3, 0.32], co=0.92)), may=MAY_BEN, hk=dict(GO, loc='sepia(0.45) brightness(0.5) saturate(1.2)'))
shot('s20', dai=3.6, **HOC, hu=[HUYET, Q('nhuc', tu=0.6), dict(loai='va-cham', vi=[0, 1.5, -0.5], tu=0.6, co=0.3, mau='tim2')], nv=dict(vl=VLc(QUYET), dlt=DLb(mau=[0.2, 0.2, 0.22], co=0.85)), may=MAY_HOC, hk=dict(GO, va=[[0.6, 0.15]]), am=dict(sfx=[['cop', 0.6, 0.4]]))
shot('s21', dai=3.6, **HOC, hu=[HUYET, Q('nhuc', r=0.14, co=[[0.8, 0.7], [1.6, 0.5]]), dict(loai='phun-khi', nv='vl', den_vi=VT['nhuc'], tu=0.4, den=1.6, mau=[0.5, 0.8, 1.0], day=0.04)], nv={}, may=[dict(t=0, vi=[0.9, 1.75, 0.6], nhin=VT['nhuc'], fov=38)], hk=GO)
HN = [HUYET, Q('nhuc')]
shot('s22', dai=4.0, **HOC, hu=HN, nv=dict(vl=VLc(dict(handR=[-0.05, 1.55, 0.2], fingR='cam', head=[-0.3, 0, 0]), cam=CHAU_CO + HOLO, bieucam=[[1.2, dict(blink=1, sad=0.4)], [3.0, dict(angry=0.5)]])), may=[cam(goc=30, xa=0.9, fov=30)], hk=GO)
S[-1]['nv']['vl']['hd'] += [dict(hd='toa-thien', vi=[0, 0.5], huong=180, t0=1.2), dict(hd='toa-thien', vi=[0, 0.5], huong=180, t0=3.0, p=dict(handR=[-0.05, 1.3, 0.55], fingR='chi'))]
shot('s23', dai=4.0, **HOC, hu=HN + [dict(loai='hat-linh', tam=[0, 1.4, -0.5], r=0.3, cao=0.4, n=60, mau='xam2'), Q('cot', tu=2.4)], nv=dict(dlt=DLb(mau=[0.2, 0.2, 0.22], co=0.85)), cham=[[0.6, 3.2, 0.5]], may=MAY_BEN, hk=dict(GO, va=[[0.6, 0.08], [1.0, 0.08], [1.4, 0.08]]), am=dict(sfx=[['tach', 0.6, 0.3], ['tach', 1.0, 0.3], ['tach', 1.4, 0.3]]))
BA = [HUYET, Q('nhuc'), Q('cot')]
shot('s24', dai=4.0, **HOC, hu=BA, nv={}, may=[dict(t=0, vi=[0, 1.65, 0.6], nhin=[0, 1.65, -0.2], fov=40, den=dict(fov=37.6))], hk=GO)
shot('s25', dai=5.0, **HOC, hu=BA, nv=dict(vl=VLc(bieucam_co=dict(sad=0.5))), may=[cam(goc=-25, xa=0.8, fov=28)], hk=GO,
     thoai=[vl4(0.4, 'Đoạt cơ đại pháp — phải rút huyết, nhục, cốt, hồn, căn của lô đỉnh. Mà lúc rút huyết, nhục, cốt — không được để lô đỉnh chết. Thật là… quá tàn nhẫn.', to=0.85)])
shot('s26', dai=6.0, **HOC, hu=BA + [dict(loai='loe-diem', vi=[0, 1.2, 0.35], tu=0.2, mau='do', co=0.06)], nv=dict(vl=VLc()), may=[cam(bo='nguc', goc=15, xa=0.8, fov=30)], hk=GO, chu=[dict(text='Đoạt đan đại pháp', kieu='goc', tu=1.4, den=4.0)],
     thoai=[tdn(0.2, 'Thế này đã là gì. Ma đạo nước lão phu còn có đoạt đan đại pháp — cái ấy mới gọi là tàn nhẫn: không chỉ lô đỉnh đau đớn, mà người thi pháp cũng phải chịu thống khổ khó tưởng, lấy giảm thọ làm cái giá — tỉ lệ thành công chưa tới một phần trăm.')])
# ĐOẠN E — HỒN
KHOI = dict(loai='khoi', vi=[0, 1.2, -0.5], cao=0.8, n=14, co=0.06, a=0.35)
HON_V = [0.0, 0.0]
HONd = lambda *hd, **k: dict(dict(ma=DLT, co=0.35, mau=[0.9, 0.92, 1.0], hd=list(hd) or [dung([0, -0.35], 180, cao=1.3)], bieucam_co=dict(angry=0.7)), **k)
shot('s27', dai=4.6, **HOC, hu=BA + [KHOI], nv=dict(vl=VLc(QUYET), dlt=DLb(mau=[0.2, 0.2, 0.22], co=0.85)), cham=[[0.6, 3.6, 0.5]], may=MAY_HOC, hk=GO)
HON_KHI = dict(loai='hao-quang', nv='hon', tu=0, mau='xam')
shot('s28', dai=4.6, **HOC, hu=BA + [KHOI, HON_KHI], nv=dict(hon=HONd(bieucam_co=dict(relaxed=0.6, blink=0.5))), may=[dict(t=0, vi=[0.35, 1.5, 0.3], nhin=[0, 1.55, -0.35], fov=34)], hk=GO)
shot('s29', dai=3.6, **HOC, hu=BA + [HON_KHI], nv=dict(hon=HONd(nhin=[[0, 'nv:vl']], khong_chop=True, bieucam_co=dict(angry=1, aa=0.8))), may=[dict(t=0, vi=[0.3, 1.5, 0.35], nhin=[0, 1.55, -0.35], fov=30)], hk=GO)
HONG = dict(loai='hao-quang', nv='hon', tu=0.4, mau='do')
shot('s30', dai=4.0, **HOC, hu=BA + [HON_KHI, dict(loai='loe-diem', vi=[0.05, 1.3, 0.2], tu=0.4, mau='do', co=0.3), dict(loai='khien-sang', vi=[0, 1.4, -0.35], huong=0, r=0.9, tu=1.2, den=3.8)],
     nv=dict(vl=VLc(dict(handR=[-0.05, 1.3, 0.55], fingR='palm')), hon=HONd(dict(hd='dung-kiem', duong=[[0, 0, 1.3, -0.35], [0.8, -0.3, 1.4, -0.6], [1.4, 0.3, 1.3, -0.7], [2.0, -0.35, 1.5, -0.2], [2.8, 0.3, 1.4, -0.3], [4, 0, 1.4, -0.5]], lech=0), bieucam_co=dict(surprised=0.8))), cham=[[0.4, 3.0, 0.5]], may=MAY_HOC, hk=GO)
DAY = lambda t0, den=None, day=0.03: dict(loai='phun-khi', tu_vi=[0.05, 1.3, 0.25], den_vi=[0, 1.45, -0.4], tu=t0, den=den, mau=[1, 0.3, 0.25], day=day, xoan=3)
shot('s31', dai=3.6, **HOC, hu=BA + [DAY(1.0)], nv=dict(vl=VLc(dict(handR=[-0.05, 1.3, 0.55], fingR='palm')), hon=HONd(dict(hd='dung-kiem', duong=[[0, 0, 1.3, -0.5], [1.0, 0, 1.35, 0.0], [1.4, 0, 1.3, -0.4], [3.6, 0, 1.3, -0.35]], lech=0), bieucam_co=dict(angry=1))), cham=[[0.4, 2.8, 0.5]], may=MAY_BEN, hk=dict(GO, va=[[1.0, 0.1]]))
HONt = lambda **k: HONd(dung([0, -0.1], 180, cao=1.3), **k)
shot('s32', dai=5.0, **HOC, hu=BA + [DAY(-3)], nv=dict(vl=VLc(dict(handR=[-0.05, 1.3, 0.55], fingR='fist'), khong_chop=True, bieucam_co=dict(angry=0.6))), may=[cam(goc=-25, xa=0.75, fov=28)], hk=GO,
     thoai=[dan(0.3, 'Vương Lâm biết — bước rút hồn tuyệt đối không được cẩu thả: phải kéo hồn phách nguyên vẹn ra khỏi ba thước khu khốn chi địa, mới làm được bước sau là rút linh căn. Bằng không — đoạt cơ vẫn thành, nhưng không mượn được linh căn đối phương để đổi thể chất mình.')])
shot('s33', dai=3.6, **HOC, hu=BA + [DAY(-3)], nv=dict(hon=HONd(dict(hd='dung-kiem', duong=[[0, 0, 1.3, -0.35], [3.6, 0, 1.3, 0.05]], lech=0), bieucam_co=dict(sad=1, aa=0.6))), may=[dict(t=0, vi=[0.6, 1.4, 0.2], nhin=[0, 1.35, -0.2], fov=36)], hk=GO)
VANG = dict(loai='hao-quang', nv='hon', tu=0.4, mau='vang')
shot('s34', dai=3.6, **HOC, hu=BA + [DAY(-3, den=0.5), VANG], nv=dict(hon=HONd(dict(hd='dung-kiem', duong=[[0, 0, 1.3, 0.05], [0.5, 0, 1.3, 0.05], [1.2, 0, 1.3, -0.35], [3.6, 0, 1.3, -0.35]], lech=0), mau=[1, 0.95, 0.8], bieucam_co=dict(angry=0.7))), cham=[[0.4, 2.8, 0.5]], may=MAY_BEN, hk=dict(GO, va=[[0.5, 0.2]]))
HONv = lambda *hd, **k: HONd(*(hd or [dung([0, -0.35], 180, cao=1.3)]), mau=[1, 0.95, 0.8], **k)
shot('s35', dai=4.0, **HOC, hu=BA + [VANG], nv=dict(hon=HONv(khong_chop=True, bieucam_co=dict(surprised=0.6, angry=0.9))), may=[dict(t=0, vi=[0.3, 1.5, 0.35], nhin=[0, 1.55, -0.35], fov=30)], hk=GO,
     thoai=[hon(0.3, 'Ngươi giết ta — thái gia gia ta không tha cho ngươi! Lão nhân gia là cao thủ Nguyên Anh — giết ta, ngươi cũng chết chắc!', to=1.15)])
SOI = lambda t0, day=0.012: dict(loai='phun-khi', nv='vl', den_vi=[0, 1.45, -0.35], tu=t0, mau=[0.6, 0.9, 1.0], day=day, xoan=2)
shot('s36', dai=4.0, **HOC, hu=BA + [VANG, SOI(0.6)], nv=dict(vl=VLc(QUYET, khong_chop=True, bieucam=[[0.4, dict(aa=0.6, angry=0.8)]])), cham=[[0.6, 3.0, 0.5]], may=[cam(goc=-40, xa=1.3, fov=34)], hk=dict(GO, loe=[[0.3, 0.1]]))
shot('s37', dai=3.0, **HOC, hu=BA + [VANG], nv=dict(hon=HONv(khong_chop=True, bieucam_co=dict(surprised=1, sad=0.6))), may=[dict(t=0, vi=[0.3, 1.5, 0.35], nhin=[0, 1.55, -0.35], fov=30)], hk=GO, thoai=[hon(0.3, 'Thái gia gia ta đã biết ta gặp nạn — ông ấy sắp tới rồi, ngươi……', to=1.2)])
shot('s38', dai=3.6, **HOC, hu=BA + [VANG, SOI(0.2)], nv=dict(vl=VLc(dict(handL=[0.2, 1.2, 0.55], fingL='fist')), hon=HONv(dict(hd='dung-kiem', duong=[[0, 0, 1.3, -0.35], [1.0, 0, 1.3, -0.35], [2.0, 0, 1.3, 0.0], [3.6, 0, 1.3, -0.1]], lech=0))), cham=[[0.4, 2.6, 0.5]], may=MAY_BEN, hk=dict(GO, va=[[1.0, 0.15]]))
shot('s39', dai=3.0, **HOC, hu=BA + [dict(VANG, tu=0), dict(loai='loe-diem', vi=[0, 1.45, -0.1], tu=0.4, mau='vang', co=0.4), dict(loai='loe-diem', vi=[0, 1.45, -0.1], tu=1.0, mau='vang', co=0.4)], nv=dict(hon=HONv(dung([0, -0.1], 180, cao=1.3), bieucam_co=dict(aa=1, sad=1))), may=[dict(t=0, vi=[0.3, 1.5, 0.5], nhin=[0, 1.5, -0.1], fov=30)], hk=GO,
     thoai=[hon(0.2, 'Thái gia gia — cứu ta!', to=1.3)])
shot('s40', dai=3.6, **HOC, hu=BA + [dict(loai='vat-bay', ten='ho-lo', duong=[[0.4, 0.15, 1.2, 0.3], [0.8, 0.05, 1.5, 0.1]], co=1.2), SOI(1.0, day=0.04), dict(loai='hat-linh', tam=[0.05, 1.45, 0.1], r=0.2, cao=0.2, n=30, mau='lam2')], nv=dict(vl=VLc(dict(handL=[0.2, 1.2, 0.55], fingL='fist'))), cham=[[0.4, 2.6, 0.5]], may=[cam(goc=-45, xa=1.3, fov=34)], hk=GO)
shot('s41', dai=3.0, **HOC, hu=BA + [SOI(-2, day=0.04)], nv=dict(hon=HONv(dict(hd='dung-kiem', duong=[[0, 0, 1.3, -0.1], [0.6, 0, 1.3, 0.2], [3, 0, 1.3, 0.3]], lech=0))), may=MAY_BEN, hk=dict(GO, va=[[0.5, 0.2]]))
SUONG_V = [dict(loai='hat-linh', tam=[0, 1.6, 0.0], r=0.6, cao=0.8, n=120, mau='vang'), dict(loai='suong-den', nv='hu', tu=-5, an=99)]
shot('s42', dai=4.6, **HOC, hu=BA + SUONG_V, nv=dict(hon=HONd(dung([0, 0.3], 180, cao=1.3), bieucam_co=dict(sad=0.6)), hu=dict(ma=DHN, hd=[dung([0, -0.3], 180)])), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[0.9, 1.5, 1.6], nhin=[0, 1.5, 0], fov=42)], hk=GO,
     thoai=[dhn(1.6, 'Đạo hữu dừng tay! Có gì từ từ nói!', to=1.15)])
shot('s43', dai=6.0, **HOC, hu=BA + SUONG_V + [dict(loai='loe-diem', vi=[0, 1.2, 0.35], tu=0.2, mau='do', co=0.06)], nv=dict(vl=VLc(bieucam=[[0, dict(surprised=0.5)]]), hu=dict(ma=DHN, hd=[dung([0, -0.3], 180)])), may=[cam(bo='nguc', goc=15, xa=0.8, fov=30)], hk=GO, chu=[dict(text='Hư ngoại hoá thân', kieu='goc', tu=0.8, den=3.6)],
     thoai=[tdn(0.2, 'Đừng lo — đây là hư ngoại hoá thân của Nguyên Anh. Khác với thân ngoại hoá thân — hư thân không có sức công, nó không thấy ngươi, không biết ngươi ở đâu, chỉ cho ngươi nghe tiếng thôi. Hư thân còn có giới hạn cự ly — mờ thế này, lão ở rất xa. Lão xuất hiện — ắt là vì rất thương thằng Đằng Lệ này, nên luôn để một tia thần thức trong hồn nó.')])
shot('s44', dai=3.6, **HOC, hu=BA + [SOI(-2, day=0.04), Q('hon', tu=1.6), dict(loai='suong-den', nv='hon', tu=1.0, an=1.5)], nv=dict(hon=HONd(dung([0, 0.3], 180, cao=1.3), bieucam_co=dict(sad=1))), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[0.6, 1.5, 0.9], nhin=[0, 1.6, 0.1], fov=36)], hk=GO)
BON = BA + [Q('hon')]
shot('s45', dai=5.6, **HOC, hu=BON + [dict(SUONG_V[0], den=4.6), SUONG_V[1]], nv=dict(hu=dict(ma=DHN, hd=[dung([0, -0.3], 180)])), may=[dict(t=0, vi=[0.9, 1.5, 1.6], nhin=[0, 1.6, -0.2], fov=44)], hk=GO, chu=[dict(text='Đằng Hoá Nguyên — lão tổ Nguyên Anh Đằng gia', kieu='goc', tu=2.4, den=5.4)],
     thoai=[dhn(0.4, 'Giết người Đằng gia ta — tất chịu nguyền rủa! Ngươi chết chắc! Đằng Hoá Nguyên ta — sớm muộn có ngày tìm ra ngươi……', to=1.1)])
# ĐOẠN F — NGUYỀN RỦA (đỉnh núi trời tím)
DN = dict(boicanh='dinh-nui', gio='hoang-hon', bc=dict(r=4.5))
TIM = dict(loc='hue-rotate(40deg) saturate(1.3) brightness(0.75)')
DHNd = lambda *hd, **k: dict(dict(ma=DHN, hd=list(hd) or [dung([0, 0], -90, 'sau')], bieucam_co=dict(angry=0.8, sad=0.4)), **k)
shot('s46', dai=4.6, **DN, nv=dict(dhn=DHNd(tt([0, 0], -90, handR=[-0.2, 0.95, 0.1], fingR='fist'))), may=[dict(t=0, vi=[-6, 3, 8], nhin=[0, 1.6, 0], fov=50)], hk=TIM, chu=[dict(text='mấy vạn dặm ngoài', kieu='goc', tu=0.6, den=4.0)])
shot('s47', dai=4.0, **DN, nv=dict(dhn=DHNd(khong_chop=True)), may=[cam('dhn', goc=-20, xa=0.7, fov=28)], hk=TIM, thoai=[dhn(0.3, 'Lệ nhi — thái gia gia thề: lên tận trời xanh, xuống tận hoàng tuyền — nhất định báo thù cho con!', nv='dhn')])
KY = [dict(loai='hat-linh', tam=[0, 4, 0], r=6, cao=5, n=140, mau='do')]
shot('s48', dai=4.6, **DN, hu=[dict(loai='phun-khi', nv='dhn', den_vi=[-0.6, 1.6, 0], tu=0.5, den=1.2, mau=[0.15, 0.05, 0.08], day=0.08), dict(loai='man-sang', vi=[-0.6, 1.0, 0], r=6, tu=1.6, mau=0x801020, khu=3.4)] + [dict(k_, tu=2.0) for k_ in KY],
     nv=dict(dhn=DHNd(tt([0, 0], -90, t0=0.3, handR=[-0.05, 1.3, 0.2], fingR='palm'), tt([0, 0], -90, t0=1.4, handR=[-0.3, 1.5, 0.5], fingR='chi'))), cham=[[0.6, 3.6, 0.5]], may=[cam('dhn', goc=-40, xa=1.6, fov=36)], hk=TIM)
NA = lambda *hd, **k: dict(dict(ma=DHN, co=0.3, mau=[0.75, 0.45, 1.0], hd=list(hd) or [dict(hd='toa-thien', vi=[0, 0], huong=-90, cao=2.8)], bieucam_co=dict(angry=0.7)), **k)
NA_HQ = dict(loai='hao-quang', nv='na', tu=0, mau='tim')
shot('s49', dai=4.0, **DN, hu=KY + [dict(NA_HQ, tu=0.6)], nv=dict(dhn=DHNd(), na=NA(dict(hd='dung-kiem', duong=[[0.4, 0, 1.6, 0], [1.2, 0, 2.8, 0]], lech=-90), dict(hd='toa-thien', vi=[0, 0], huong=-90, cao=2.8, t0=1.6))), cham=[[0.6, 3.0, 0.5]],
     may=[dict(t=0, vi=[-3.6, 1.4, 2.6], nhin=[0, 2.4, 0], fov=48, den=dict(nhin=[0, 3.2, 0]))], hk=TIM, chu=[dict(text='nguyên anh', kieu='goc', tu=1.6, den=3.6)])
shot('s50', dai=3.6, **DN, hu=KY + [NA_HQ] + [dict(loai='phun-khi', nv='na', den_vi=[(i - 2) * 2.5, 5 + (i % 2), -2], tu=1.0 + i * 0.1, mau=[0.8, 0.5, 1.0], day=0.01, xoan=0.5) for i in range(5)], nv=dict(na=NA(dict(hd='toa-thien', vi=[0, 0], huong=-90, cao=2.8, p=QUYET))), may=[cam('na', goc=-25, xa=0.5, fov=30)], hk=TIM,
     thoai=[noi('na', 'na', 0.3, 'Chú — khởi!', to=1.3)])
TRAN = lambda **k: dict({'loai': 'phap-tran', 'vi': [0, 22, 0], 'co': 24, 'mau': 'do', 'xoay': 0.4}, **k)
shot('s51', dai=5.0, **DN, hu=[TRAN(tu=1.0), NA_HQ] + KY, nv=dict(na=NA(co=0.3, hd=[dict(hd='toa-thien', vi=[0, 0], huong=-90, cao=2.8, p=QUYET)]), dhn=DHNd()), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-8, 2, 10], nhin=[0, 12, 0], fov=64, den=dict(vi=[-12, 2, 14], fov=70))],
     hk=dict(TIM, loe=[[2.4, 0.15], [3.6, 0.15]]), thoai=[noi('na', 'na', 0.3, 'Chú — thừa!', to=1.3)], am=dict(sfx=[['no', 2.4, 0.5], ['no', 3.6, 0.5]]))
S[-1]['nv']['na']['co'] = 0.24
THOI = lambda **k: dict({'loai': 'qua-cau', 'vi': [0, 18, 0], 'hinh': 'thoi', 'r': 2.6, 'mau': [0.9, 0.15, 0.2]}, **k)
shot('s52', dai=4.6, **DN, hu=[TRAN(tu=-3, xoay=1.0), THOI(tu=1.6)] + [dict(loai='vet-sang', a=[(i - 2) * 6, 22, -4], b=[0, 18, 0], tu=0.6 + i * 0.3, mau='do') for i in range(5)], nv=dict(na=NA(co=0.24, hd=[dict(hd='toa-thien', vi=[0, 0], huong=-90, cao=2.8, p=QUYET)])), cham=[[0.6, 3.6, 0.5]],
     may=[dict(t=0, vi=[-8, 2, 12], nhin=[0, 14, 0], fov=66)], hk=TIM, thoai=[noi('na', 'na', 0.3, 'Chú — chuyển!', to=1.3)])
shot('s53', dai=5.0, **DN, hu=[TRAN(tu=-3, xoay=2.0, den=2.6), THOI(tu=-3, co=[[2.6, 0.7], [3.2, 0.4], [3.8, 0.2]]), dict(loai='phun-khi', nv='na', den_vi=[0, 18, 0], tu=0.6, den=2.0, mau=[0.8, 0.5, 1.0], day=0.2)] + [dict(loai='vet-sang', a=[(i - 3) * 8, 24, -6], b=[0, 18, 0], tu=1.0 + i * 0.2, mau='do') for i in range(7)],
     nv=dict(na=NA(co=0.22, hd=[dict(hd='toa-thien', vi=[0, 0], huong=-90, cao=2.8, p=QUYET)])), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-8, 2, 12], nhin=[0, 14, 0], fov=66)], hk=dict(TIM, rung=[[2.6, 0.4]], loe=[[1.2, 0.1], [2.0, 0.1], [2.6, 0.2]]),
     thoai=[noi('na', 'na', 0.3, 'Chú — hợp!', to=1.4)], am=dict(sfx=[['no', 2.6, 0.8], ['gam', 0.4, 0.6]]))
shot('s54', dai=4.6, **DN, hu=[dict(loai='qua-cau', duong=[[0, 0, 6, 0], [1.6, 0, 3.15, 0.02], [9, 0, 3.15, 0.02]], hinh='thoi', r=0.06, mau=[0.9, 0.15, 0.2])], nv=dict(na=NA(co=0.22, hd=[dict(hd='toa-thien', vi=[0, 0], huong=-90, cao=2.8)], bieucam=[[1.8, dict(happy=0.5, angry=0.8)]])), may=[cam('na', goc=-10, xa=0.5, fov=30)], hk=TIM,
     thoai=[noi('na', 'na', 2.0, 'Giết người Đằng gia — tất chịu Đằng Hoá Nguyên ta nguyền rủa!', to=1.1)])
S[-1]['may'] = [dict(t=0, vi=[-0.9, 3.0, 0.5], nhin=[0, 3.1, 0], fov=30)]
# ĐOẠN G — CĂN — HÌNH THOI
shot('s55', dai=4.6, **HOC, hu=BON + [dict(loai='hat-linh', tam=[0, 1.3, -0.5], r=0.4, cao=0.5, n=50, mau='trang')], nv=dict(vl=VLc(QUYET), dlt=DLb(mau=[0.2, 0.2, 0.22], co=0.85)), cham=[[0.6, 3.6, 0.5]], may=MAY_HOC, hk=GO)
shot('s56', dai=5.0, **HOC, hu=BON + [dict(loai='hat-linh', tam=[0, 1.3, -0.3], r=0.6, cao=0.6, n=90, mau='trang'), VU(tu=1.2), dict(loai='phun-khi', nv='vl', den_vi=[0, 1.3, -0.2], tu=1.0, den=2.2, mau=[0.5, 0.8, 1.0], day=0.05)], nv=dict(vl=VLc(QUYET, bieucam=[[1.2, dict(aa=0.6)]])), cham=[[0.6, 4.0, 0.5]],
     may=[dict(t=0, vi=[0.8, 1.4, 1.0], nhin=[0, 1.3, -0.2], fov=44)], hk=GO, thoai=[dan(1.2, 'Những điểm sáng ấy — chính là linh căn.')])
TRAN_VL = [0, 1.1, 0.4]
THOI_VL = lambda tu=-3: dict(loai='qua-cau', vi=TRAN_VL, hinh='thoi', r=0.025, mau=[0.8, 0.3, 1.0], tu=tu)
shot('s57', dai=3.6, **HOC, hu=BON + [VU(), THOI_VL(0.8)], nv=dict(vl=VLc(QUYET, khong_chop=True, bieucam=[[0.8, dict(surprised=0.5)]])), may=[cam(goc=10, xa=0.9, fov=30)], hk=dict(GO, va=[[0.8, 0.15]]))
shot('s58', dai=2.6, **HOC, hu=BON + [VU(), THOI_VL()], nv=dict(vl=VLc(dict(handR=[-0.02, 1.62, 0.2], fingR='palm'), bieucam_co=dict(surprised=0.5))), may=[cam(goc=30, xa=0.8, fov=30)], hk=GO)
VL_D = [0, 0.5]
VLs = lambda **k: dict(dict(ma=VL4, hd=[dung(VL_D, 180)], cam=CHAU_CO, bieucam_co=dict(angry=0.5)), **k)
shot('s59', dai=6.0, **HOC, hu=BON + [VU(), THOI_VL(), dict(loai='loe-diem', vi=[0, 1.2, 0.35], tu=0.2, mau='do', co=0.06)], nv=dict(vl=VLc()), may=[cam(bo='nguc', goc=15, xa=0.8, fov=30)], hk=GO,
     thoai=[tdn(0.2, 'Thủ bút lớn thật — Vương Lâm, ngươi bị một cao thủ Nguyên Anh liều tốn thọ nguyên mà nguyền rủa rồi! Chỉ cần ngươi vào phạm vi nhất định của lão — lão có thể thuấn tức xuất hiện ngay bên ngươi. Kẻ này còn biết cả trận pháp nguyền rủa cao minh thế này!', to=1.1)])
shot('s60', dai=2.6, **HOC, hu=BON + [VU(), dict(THOI_VL(), vi=[0, 1.66 + 0.5, 0.38])], nv=dict(vl=VLc(bieucam_co=dict(angry=0.6))), may=[cam(goc=-20, xa=0.7, fov=28)], hk=GO, thoai=[vl4(0.4, 'Có cách nào phá giải?')])
S[-1]['hu'][-1]['vi'] = TRAN_VL
shot('s61', dai=8.0, **HOC, hu=BON + [VU(), THOI_VL(), dict(loai='loe-diem', vi=[0, 1.2, 0.35], tu=0.2, mau='do', co=0.06)], nv=dict(vl=VLc()), may=[cam(bo='nguc', goc=-15, xa=0.8, fov=30)], hk=GO,
     thoai=[tdn(0.2, 'Thật ra ngươi cũng không cần lo quá. Theo ta phân tích — nguyền rủa này không có sức công, chỉ có tác dụng định vị — thuấn tức. Nguyền rủa của lão tuy cao minh — nhưng lão tử năm xưa chuyên nghiên cứu loại nguyền rủa dùng trận pháp dẫn động linh lực trời đất này. Nhục thân mất rồi, không thi triển được — nhưng phá bớt hiệu lực thì vẫn làm được. Chỉ cần ngươi không quá gần lão — có ta giúp che giấu, lão tuyệt đối không phát hiện ra ngươi. Yên tâm.')])
shot('s62', dai=7.0, **HOC, hu=BON + [VU(), THOI_VL()], nv=dict(vl=VLc(bieucam_co=dict(relaxed=0.3))), may=[cam(goc=25, xa=1.0, fov=30)], hk=GO,
     thoai=[tdn(0.2, 'Vương Lâm — đây thật ra còn là một cơ duyên. Năm xưa ta tình cờ có được một thượng cổ bí thuật: lấy nguyền rủa làm cầu nối mà phản phệ — yêu cầu người thi pháp phải có tu vi Kết Đan, thêm vài linh vật phụ trợ; một khi thành công — lấy được một nửa tu vi của đối phương. Chậc chậc — tiểu tử ngươi số tốt thật.')])
# ĐOẠN H — VÒNG SÁNG
VONG = dict(loai='kim-giao', tam=[0, 1.3, -0.2], r=0.3, toc=1.2)
shot('s63', dai=4.6, **HOC, hu=[VU(n=90, r=0.45, tu=0), dict(HUYET, vao=[0.6, 0, 1.3, -0.1]), dict(Q('nhuc'), vao=[1.8, 0, 1.3, -0.1]), dict(Q('cot'), vao=[3.0, 0, 1.3, -0.1]), Q('hon')], nv=dict(vl=VLc(QUYET)), cham=[[0.6, 3.6, 0.5]], may=MAY_HOC, hk=GO)
shot('s64', dai=4.6, **HOC, hu=[VONG, dict(Q('hon'), vao=[1.2, 0, 1.3, -0.2]), THOI_VL()], nv=dict(vl=VLc(QUYET, bieucam_co=dict(angry=0.4))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[0.7, 1.5, 0.9], nhin=[0, 1.3, -0.2], fov=42)], hk=GO)
shot('s65', dai=4.0, **HOC, hu=[VONG, dict(loai='loe-diem', vi=[0, 1.3, -0.2], tu=0.8, mau='vang2', co=0.6), dict(loai='phun-khi', nv='vl', den_vi=[0, 1.3, -0.2], tu=1.4, den=2.0, mau=[0.8, 0.1, 0.1], day=0.04), THOI_VL()], nv=dict(vl=VLc(QUYET, bieucam=[[1.2, dict(aa=0.8)]])), cham=[[0.4, 2.8, 0.5]], may=[cam(goc=-40, xa=1.3, fov=34)], hk=dict(GO, loe=[[0.8, 0.2]]), am=dict(sfx=[['lua', 1.6, 0.4]]))
shot('s66', dai=4.6, boicanh='man-hoang', gio='trang-dem', bc={}, hu=[dict(loai='man-sang', vi=[CAY[0] - 0.5, 0, CAY[1] + 0.4], r=20, tu=0.6, mau=0xfff0c0, khu=2.6), dict(loai='thu', ten='ho', vi=[-16, 0, 10], huong=110, lich=[[0, 'chay', {}]], duong=[[0, -16, 0, 10], [4.6, -6, 0, 4]]), dict(loai='thu', ten='soi', vi=[14, 0, -12], lich=[[0, 'chay', {}]], duong=[[0, 14, 0, -12], [4.6, 6, 0, -5]])],
     nv={}, cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[-6, 6, 14], nhin=[CAY[0], 2, CAY[1]], fov=60, den=dict(vi=[-10, 8, 20]))], hk=dict(loe=[[0.6, 0.3]]))
shot('s67', dai=4.0, **HOC, hu=[dict(VONG, doi=[[0.6, 0, 1.3, 0.35]], den=1.2), dict(loai='hao-quang', nv='vl', tu=1.2, mau='vang')], nv=dict(vl=VLc(dict(handR=[-0.05, 1.3, 0.55], fingR='palm'), bieucam=[[1.4, dict(happy=0.3, surprised=0.3)]])), cham=[[0.6, 3.0, 0.5]], may=[cam(bo='nguc', goc=20, xa=1.0, fov=32)], hk=GO)
shot('s68', dai=3.0, boicanh='man-hoang', gio='trang-dem', bc={}, hu=[dict(loai='vet-sang', a=[CAY[0] - 0.5, 1.2, CAY[1] + 0.4], b=[30, 2, -10], tu=0.4, mau='vang')], nv=dict(vl=dict(ma=VL4, hd=[dict(hd='dung-kiem', duong=[[0.3, CAY[0] - 0.5, 0.2, CAY[1] + 0.4], [1.2, 12, 1.0, -4]], lech=0)], cam=CHAU_CO)), may=[dict(t=0, vi=[-1.5, 1.6, 2.8], nhin=[2, 1.2, -2], fov=54)], am=dict(sfx=[['vut-nhanh', 0.4, 0.5]]))
shot('s69', dai=4.6, boicanh='man-hoang', gio='trang-dem', bc={}, hu=[dict(loai='thu', ten='ho', vi=[CAY[0] - 3, 0, CAY[1] + 2], huong=90, lich=[[0, 'di', {}], [1.6, 'rinh', {}]], duong=[[0, CAY[0] - 6, 0, CAY[1] + 3], [1.6, CAY[0] - 1.6, 0, CAY[1] + 1.0], [3.4, CAY[0] - 1.6, 0, CAY[1] + 1.0], [4.6, CAY[0] - 5, 0, CAY[1] + 4]]),
     dict(loai='thu', ten='soi', vi=[CAY[0] + 4, 0, CAY[1] + 3], lich=[[0, 'chay', {}]], duong=[[1.4, CAY[0] + 8, 0, CAY[1] + 4], [2.6, CAY[0] + 0.2, 0, CAY[1] + 1.0], [4.6, CAY[0] + 6, 0, CAY[1] + 6]])], nv={}, may=[dict(t=0, vi=[-2, 2.2, 5], nhin=[CAY[0] - 0.5, 1.0, CAY[1] + 0.4], fov=54)])
DEN_RI = dict(loai='hat-linh', tam=[0, 1.1, 0], r=0.35, cao=1.4, n=40, mau='xam')
shot('s70', dai=4.6, boicanh='man-hoang', gio='sang-suong', bc={}, hu=[dict(DEN_RI, tam=[0, 1.0, 0])], nv=dict(vl=dict(ma=VL4, mau=[0.6, 0.55, 0.5], hd=[di([-8, 0], [0, 0], 0, 4.0)], cam=CHAU_CO, bieucam_co=dict(angry=0.5, sad=0.5))), may=[dict(t=0, vi=[-6, 1.6, 3.6], nhin=[-4, 1.2, 0], fov=46, den=dict(vi=[0, 1.6, 3.6], nhin=[1, 1.2, 0]))])
S[-1]['hu'] = [dict(loai='hao-quang', nv='vl', tu=0, mau='xam')]
HO = [dict(loai='bui-no', vi=[0, 0, 0], tu=0.8, co=2.4), dict(loai='vet-nut', vi=[0, 0.02, 0], huong=0, dai=3, tu=0.8, toc=0.2)]
shot('s71', dai=4.6, boicanh='man-hoang', gio='sang-suong', bc={}, hu=HO, nv=dict(vl=dict(ma=VL4, mau=[0.6, 0.55, 0.5], hd=[dung([0, 0], 0), tt([0, 0], 0, t0=0.6, handR=[-0.3, 0.8, 0.5], handL=[0.3, 0.8, 0.5], fingR='palm', fingL='palm'), dict(hd='roi', tu=[0, 0, 0], huong_roi=0, t0=2.4), dict(hd='dung', vi=[300, 300], huong=0, t0=3.2)], cam=CHAU_CO)),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[3, 2.4, 4], nhin=[0, 0.6, 0], fov=50)], hk=dict(rung=[[0.8, 0.4]]))
shot('s72', dai=4.0, boicanh='hang-da', gio='dem', bc={}, hu=[dict(loai='tho-nap', nv='vl', tu=0.3), dict(loai='hao-quang', nv='vl', tu=0.6, mau='lam')], nv=dict(vl=dict(ma=VL4, mau=[0.55, 0.5, 0.45], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], cam=CHAU_CO, bieucam_co=dict(blink=1))), may=[cam(goc=25, xa=1.2, fov=34)], hk=dict(loc='brightness(0.35)'),
     thoai=[dan(0.4, 'Nơi sâu dưới đất tĩnh lặng không ai quấy — Vương Lâm bắt đầu lần bế quan thứ ba.')])
for j, (mua, g) in enumerate([('sang', 'Mùa xuân'), ('trua', 'Mùa hạ'), ('chieu', 'Mùa thu')]):
    shot(f's73{"abc"[j]}', dai=1.7, boicanh='man-hoang', gio=mua, bc={}, hu=[dict(loai='la-bay', n=30, tu=0)], nv={}, may=[dict(t=0, vi=[1.6, 1.0, 2.2], nhin=[0, 0.1, 0], fov=44)], hk=dict(loc=['saturate(1.1)', 'saturate(1.3)', 'sepia(0.4) saturate(1.2)'][j]),
         thoai=[dan(0.1, 'Thời gian vội vã, năm tháng như ca — thoắt cái, ba năm trôi qua.')] if j == 0 else [])
shot('s74', dai=4.6, boicanh='man-hoang', gio='may-xam', bc={}, hu=[dict(loai='bui-no', vi=[0, 0, 0], tu=0.6, co=2.6), dict(loai='vet-nut', vi=[0, 0.02, 0], huong=45, dai=4, tu=0.4, toc=0.2)], nv=dict(vl=dict(ma=VL27D, hd=[dict(hd='dung-kiem', duong=[[0.8, 0, -1.6, 0], [2.0, 0, 0, 0], [4.6, 0, 0, 0]], lech=0)], cam=CHAU_CO)),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[3, 1.8, 4.5], nhin=[0, 0.9, 0], fov=48)], hk=dict(rung=[[0.6, 0.6]], va=[[0.6, 0.15]]), am=dict(sfx=[['go-duc', 0.6, 0.6]]))
shot('s75', dai=4.6, boicanh='man-hoang', gio='may-xam', bc={}, hu=[dict(loai='hao-quang', nv='vl', tu=0.3, mau='lam')], nv=dict(vl=dict(ma=VL27D, hd=[dung([0, 0], 0)], cam=CHAU_CO, khong_chop=True, bieucam_co=dict(angry=0.3, happy=0.3))), may=[cam(goc=-15, xa=0.7, fov=28)], chu=[dict(text='Trúc Cơ', kieu='goc', tu=1.6, den=4.2)],
     thoai=[vl4(0.6, 'Đoạt cơ đại pháp — quả nhiên thần kỳ. Cuối cùng… đã tới Trúc Cơ kỳ.')])
shot('s76', dai=4.6, boicanh='man-hoang', gio='may-xam', bc={}, hu=[dict(loai='phi-kiem-la', duong=[[0.4, 0.1, 1.55, 0.2], [1.0, 0.1, 1.4, 0.6]], mau=[[0, 'luc']], co=0.7, tu=0.4), dict(loai='vat-bay', ten='vo-kiem', duong=[[1.6, 0.2, 1.0, 0.2], [2.6, -0.2, 1.4, 0.6]], co=1.2)],
     nv=dict(vl=dict(ma=VL27D, hd=[dung([0, 0], 0), tt([0, 0], 0, t0=1.4, handR=[-0.1, 1.3, 0.5], fingR='chi')], cam=CHAU_CO)), may=[dict(t=0, vi=[0.9, 1.6, 2.0], nhin=[0, 1.35, 0.5], fov=38)], thoai=[vl4(2.8, 'Vỏ kiếm này ba năm nay — đã tế luyện gần xong. Phối với phi kiếm — hiệu quả ắt phi thường.')])
shot('s77', dai=6.0, boicanh='man-hoang', gio='may-xam', bc={}, nv=dict(vl=dict(ma=VL27D, hd=[tt([0, 0], 0, handR=[-0.02, 1.25, 0.18], fingR='palm', head=[0.35, 0, 0])], cam=CHAU_CO, bieucam_co=dict(sad=0.4))), may=[cam(bo='nguc', goc=20, xa=0.8, fov=30)],
     thoai=[noi('vl4', 'vl', 0.3, 'Tư Đồ… ba năm trước tốn quá nhiều nguyên anh tinh hoa; nhất là lúc ta bế quan lại thi pháp che giấu nguyền rủa — càng suy yếu. Đã ngủ say hơn hai năm, không biết bao giờ tỉnh. May mà tâm pháp Hoàng Tuyền Thăng Khiếu Quyết ta đã nhớ hết. Việc quan trọng nhất bây giờ — là tìm đất cực âm, tu luyện Hoàng Tuyền Thăng Khiếu Quyết.', nghi=True)])
SG = dict(boicanh='man-hoang', gio='trua', bc=dict(song=True))
shot('s78', dai=4.6, **SG, hu=[dict(loai='hoi-nuoc', vi=[5, 0, 0], r=1.4, tu=0), dict(loai='hat-linh', tam=[5, 0.6, 0], r=0.8, cao=1.2, n=40, mau='trang')], nv=dict(vl=dict(ma=VL27, hd=[tt([5, 0], 0, cao=-0.5, spine=[0.3, 0, 0], handR=[-0.2, 1.3, 0.3], handL=[0.2, 1.3, 0.3], fingR='palm', fingL='palm')], cam=CHAU_CO, bieucam_co=dict(relaxed=0.6))),
     may=[dict(t=0, vi=[2.2, 1.6, 3.6], nhin=[5, 0.8, 0], fov=44)], am=dict(nen=[['suoi', 0.5]]))
shot('s79', dai=5.0, **SG, nv=dict(vl=dict(ma=VL27, hd=[dict(hd='ngoi', ghe=[3.3, 0.5, 0.5], huong=90, tay='dui')], cam=CHAU_CO, bieucam_co=dict(sad=0.4))), hu=[dict(loai='ghe', vi=[3.3, 0, 0.5], cao=0.5)], may=[cam(goc=30, xa=1.4, fov=32)], am=dict(nen=[['suoi', 0.4]]),
     thoai=[noi('vl4', 'vl', 0.4, 'Trương Hổ… không biết giờ còn sống hay đã chết.', nghi=True)])
shot('s79b', dai=1.0, boicanh='dinh-nui', gio='sang', bc=dict(r=4.5), hu=[dict(loai='ghe', vi=[1.0, 0, 0.2], cao=0.4)], nv=dict(hz=dict(ma='truong-ho-28t', hd=[dict(hd='ngoi', ghe=[1.0, 0.4, 0.2], huong=-60, tay='dui', p=dict(handR=[-0.25, 0.85, 0.45], fingR='cam'))], cam=[['khoai', 'rightHand', dict(pos=[0, 0.02, 0.04], scale=0.7)]], bieucam_co=dict(happy=0.6))), may=[cam('hz', goc=-25, xa=1.0, fov=30)], hk=VA())
BQ = lambda mau_: dict(loai='vet-sang', a=[3.6, 1.6, 0.5], b=[-40, 3, -10], tu=0.8, mau=mau_)
shot('s80', dai=4.0, **SG, hu=[dict(loai='loe-diem', vi=[3.5, 1.35, 0.7], tu=0.6, mau='trang', co=0.3), dict(loai='qua-cau', duong=[[0.7, 3.5, 1.4, 0.7], [4, -20, 3, -5]], r=0.06, mau=[0.6, 0.6, 0.6], tu=0.7)],
     nv=dict(vl=dict(ma=VL27, hd=[dict(hd='ngoi', ghe=[3.3, 0.5, 0.5], huong=90, tay='dui', p=dict(handR=[-0.05, 1.2, 0.45], fingR='chi'))], cam=CHAU_CO)), hu_=None, may=[cam(bo='tayP', goc=-40, xa=1.2, fov=34)],
     thoai=[dan(1.6, 'Pháp thuật Tư Đồ Nam truyền riêng để tìm đất cực âm: màu càng đậm — càng gần; đen hẳn — là đã tìm thấy.')])
S[-1].pop('hu_'); S[-1]['hu'].append(dict(loai='ghe', vi=[3.3, 0, 0.5], cao=0.5))
shot('s81', dai=4.6, boicanh='man-hoang', gio='chieu', bc={}, hu=[dict(loai='qua-cau', duong=[[0, 2, 1.6, 0], [3.2, 18, 1.6, 0]], r=0.07, mau=[0.15, 0.15, 0.15], den=3.2), dict(loai='loe-diem', vi=[18, 1.6, 0], tu=3.2, mau='xam', co=0.4)],
     nv=dict(vl=dict(ma=VL27, hd=[dict(hd='dung-kiem', duong=[[0, -2, 0.3, 0], [3.4, 15, 0.3, 0]], lech=0), dung([15, 0], 90, t0=3.5)], cam=CHAU_CO, bieucam=[[3.5, dict(surprised=0.8)]])),
     may=[dict(t=0, vi=[0, 1.6, 4], nhin=[2, 1.2, 0], fov=50, den=dict(vi=[13, 1.6, 4], nhin=[15, 1.5, 0]))], chu=[dict(text='Tập sau: Phế tích', kieu='giua', tu=3.6, den=4.6)], hk=dict(fade_ra=0.5), am=dict(nhac='tram', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-40', tieu_de='Tiên Nghịch — Tập 40: Lời nguyền', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
