# Sinh shot Tập 55 "Liễu Mi" (Chương 109–110) theo kich-ban/tap-55.md. Chạy: python shot/tap-55/_viet.py
# Lưu ý dàn dựng: người chết = tượng băng (mau lam tĩnh từ shot sau khi đông + suong-gia lúc đông), không máu; vết thương Mã sư huynh = vòng băng lam trên ngực.
# Cô gái Hợp Hoan "ướt quần": chỉ DẪN + mặt đỏ, hai tay che vạt váy, VL đẩy ra — không cận.
# Trục: thung — VL + LS trái (−x), lão + Vô Phong Cốc phải (+x), Hợp Hoan phải xa (nền, −z). Chỗ HĐT: cột sáng giữa-phải, VL + LS trái.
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
XA = [200, 200]
VLA = 'vuong-lam-27t-ao-den'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd), cam=CHAU_CO, bieucam_co=dict(blink=0.15, relaxed=0.3)), **k)
VA = dict(fade_vao=0.25, fade_ra=0.25, loc='sepia(0.6) brightness(0.9)')
MO = dict(fade_vao=0.3, fade_ra=0.3, loc='sepia(0.55) saturate(1.2) brightness(1.05) blur(0.6px)')   # hình mờ hồi tưởng, ấm vàng
BANG = [0.62, 0.8, 1.0]
XANH = [0.35, 1.0, 0.55]
BANG_LOC = 'grayscale(0.6) sepia(0.5) hue-rotate(170deg) saturate(1.8) brightness(1.2)'
QM = dict(boicanh='man-hoang', gio='sang-suong', bc={}, dienanh=dict(preset='may-xam'))
HDT = dict(boicanh='man-hoang', gio='sang-suong', bc={}, dienanh=dict(preset='may-xam'))   # bãi đá trống giữa cốc (rung cỏ cao che mặt)
PHU = dict(boicanh='hang-da', gio='dem', bc={})
# vị trí
VL0 = [-3.0, 0.4]; LS0 = [-3.6, 1.0]
LG = [3.2, 0.2]                                             # lão giả đan
VPQ = [(round(LG[0] + 1.0 + (i % 6) * 0.9, 2), round(-1.6 + (i // 6) * 1.5, 2)) for i in range(17)]
HH0 = [4.6, -7.0]; HHQ = [(round(HH0[0] + (i % 4) * 0.7 - 1.0, 2), round(HH0[1] - 0.8 - (i // 4) * 0.8, 2)) for i in range(12)]
PM0 = [0.4, 2.6]
VLo = lambda **k: VLd(dung(VL0, 90), **k)
LSd = lambda *hd, **k: dict(dict(ma='ly-son', hd=list(hd) or [dung(LS0, 90, 'om')], bieucam_co=dict(surprised=0.6, sad=0.5)), **k)
LGd = lambda *hd, **k: dict(dict(ma='lao-gia-dan-vo-phong', hd=list(hd) or [dung(LG, -90, 'sau')], bieucam_co=dict(angry=0.3, happy=0.3)), **k)
HHd = lambda *hd, **k: dict(dict(ma='nu-de-tu-hop-hoan', hd=list(hd) or [dung(HH0, -120)], bieucam_co=dict(sad=0.4, surprised=0.3)), **k)
def VPQd(bo=(), dong=False, **k):
    d = {f'v{i}': dict(ma='de-tu-vo-phong', hd=[dung(list(v), -90)], bieucam_co=dict(angry=0.3)) for i, v in enumerate(VPQ) if i not in bo}
    if dong:
        for x in d.values(): x['mau'] = BANG; x['khong_chop'] = True
    d.update(k); return d
def HHQd(**k):
    d = {f'h{i}': dict(ma='nu-de-tu-hop-hoan' if i % 2 else 'de-tu-hnp', hd=[dung(list(v), -120)], bieucam_co=dict(sad=0.4, surprised=0.5), co=0.97) for i, v in enumerate(HHQ)}
    d.update(k); return d
def HAT(vi, tu=0, den=None, quang=0.08):
    h = [dict(loai='qua-cau', vi=vi, r=0.012, mau=XANH, tu=tu), dict(loai='loe-diem', vi=vi, tu=tu, mau='luc', co=quang)]
    if den is not None:
        for x in h: x['den'] = den
    return h
# ĐOẠN A — MỞ
shot('s01', dai=3.2, **QM, nv=dict(vl=VLo(), ls=LSd(dict(hd='quy', vi=[-2.2, 0.4], huong=-90))), may=[dict(t=0, vi=[-1, 1.5, 4], nhin=[-2.6, 1.1, 0.4], fov=44)], hk=VA, chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm đoạt ba lệnh bài từ tay Lý Sơn. Có người hỏi cậu tu vi gì — cậu đáp: Trúc Cơ.')])
shot('s02', dai=2.6, **QM, may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 55: Liễu Mi', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — CÁC PHÁI RÚT
PMd = lambda *hd, **k: dict(dict(ma='dao-nhan-phieu-mieu-truc-co', hd=list(hd) or [dung(PM0, -120)], bieucam_co=dict(sad=0.3)), **k)
shot('s03', dai=4.0, **QM, nv=dict(p=PMd(dung(PM0, -120), tt(PM0, -120, t0=1.6, head=[0, 0.25, 0]), tt(PM0, -120, t0=2.2, head=[0, -0.25, 0]), dung(PM0, -120, t0=2.8), bieucam=[[0, dict(surprised=0.6)], [1.4, dict(happy=0.4, sad=0.5)]]), vl=VLo()), may=[cam('p', goc=20, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Người ấy ngẩn ra — rõ ràng cho rằng Vương Lâm không muốn nói thật.')])
shot('s04', dai=4.0, **QM, hu=[dict(loai='vat-bay', ten='lenh-bai', duong=[[1.2, PM0[0] - 0.3, 1.3, PM0[1] - 0.2], [2.2, VL0[0] + 0.35, 1.25, VL0[1] + 0.1]], co=1.2, den=2.3)],
     nv=dict(p=PMd(dung(PM0, -120), tt(PM0, -120, t0=0.4, handR=[0.15, 1.0, 0.1], fingR='cam'), tt(PM0, -120, t0=1.0, handR=[-0.2, 1.4, 0.5], fingR='palm'), dung(PM0, -120, t0=2.0)), vl=VLd(dung(VL0, 60), tt(VL0, 60, t0=2.0, handR=[-0.05, 1.3, 0.5], fingR='chop'))),
     may=[dict(t=0, vi=[-1.4, 1.6, 4.6], nhin=[-1.2, 1.2, 1.4], fov=52)], hk=dict(va=[[2.2, 0.05]]))
shot('s05', dai=5.0, **QM, nv=dict(p=PMd(dung(PM0, -120), dung(PM0, 60, t0=0.6, tu_huong=-120, xoay=0.5), bieucam_co=dict(angry=0.2)), **{f'd{i}': dict(ma='de-tu-phieu-mieu', hd=[dung([PM0[0] + 1.2 + (i % 3) * 0.8, PM0[1] + 1.4 + (i // 3) * 0.9], -140)]) for i in range(6)}), may=[cam('p', goc=-150, xa=1.3, fov=34)],
     thoai=[noi('tat', 'p', 0.8, 'Phiêu Miểu Tông từ bỏ tư cách vực ngoại — ngày mở cốc, chúng ta rời đi.', to=1.05)])
shot('s06', dai=4.0, **QM, nv=dict(p=PMd(bay([[0, PM0[0], 0, PM0[1]], [4.0, PM0[0] + 18, 7, PM0[1] + 22]], lech=-45)), **{f'd{i}': dict(ma='de-tu-phieu-mieu', hd=[bay([[0.2 + i * 0.15, PM0[0] + 1.2 + (i % 3) * 0.8, 0, PM0[1] + 1.4 + (i // 3) * 0.9], [4.0, PM0[0] + 19 + (i % 3), 7 + (i % 2), PM0[1] + 23 + (i // 3)]], lech=-45)]) for i in range(6)}),
     hu=[dict(loai='vet-sang', a=[PM0[0] + 2, 1.2, PM0[1] + 2], b=[PM0[0] + 18, 7, PM0[1] + 22], tu=0.6, den=3.6, mau='trang')], may=[dict(t=0, vi=[-4, 1.8, -2], nhin=[6, 3, 10], fov=58)])
PHAI = [('de-tu-huyen-dao-nam', [-1.0, -3.6]), ('hoang-y-de-tu', [1.0, -3.8]), ('hac-y-nhan', [-2.6, -3.2])]
shot('s07', dai=6.0, **QM, hu=[dict(loai='vat', ten='tui', vi=[v[0] + 0.2 * j - 0.2, 0.9, v[1] - 0.8], co=1.2, rot=[3.1416, 0, 0], tu=1.6 + j * 0.3) for (m, v) in PHAI for j in range(2)],
     nv=dict({f'a{i}': dict(ma=m, hd=[dung(v, 180, 'om'), di(v, [v[0] - 8, v[1] - 8], 4.4, 6.0)]) for i, (m, v) in enumerate(PHAI)}, **{f'b{i}{j}': dict(ma=m, hd=[dung([v[0] + 0.5 * j - 0.25, v[1] - 0.9], 180), tt([v[0] + 0.5 * j - 0.25, v[1] - 0.9], 180, t0=1.4 + j * 0.3, handR=[0.05, 1.1, 0.4], handL=[-0.05, 1.1, 0.4], fingR='cam', fingL='palm'), di([v[0] + 0.5 * j - 0.25, v[1] - 0.9], [v[0] - 8, v[1] - 9], 4.6, 6.0)]) for i, (m, v) in enumerate(PHAI) for j in range(2)}, vl=VLo()),
     may=[dict(t=0, vi=[-4.4, 1.7, 1.6], nhin=[-0.6, 1.1, -3.4], fov=54)],
     thoai=[dan(0.3, 'Có người dẫn đầu — mấy phái mất lệnh bài cũng bước lên giải thích rõ, mở túi mọi đệ tử chứng tỏ không còn lệnh bài thừa — rồi rời đi.')])
HHg = [-0.4, -3.0]
shot('s08', dai=5.0, **QM, hu=[dict(loai='vat', ten='lenh-bai', nv='hh', xuong='rightHand', co=1.2)], nv=dict(HHQd(), hh=HHd(dung(HHg, -150), tt(HHg, -150, handR=[0.05, 1.05, 0.3], fingR='cam'), nhin=[[0, 'nv:vl'], [2.4, [5, 1.5, 0]]], bieucam_co=dict(sad=0.5, surprised=0.3))), may=[cam('hh', goc=25, xa=0.9, fov=30)],
     thoai=[dan(0.3, 'Hợp Hoan Tông — là phái cuối cùng còn giữ lệnh bài. Nữ đệ tử dẫn đầu do dự — không giao, mà nhìn sang một phái cũng còn ở lại: Vô Phong Cốc.')])
for s in S[-1:]:
    s['nv'].update({k: dict(v, hd=[dung([v['hd'][0]['vi'][0] - 4.6, v['hd'][0]['vi'][1] + 4.2], -150)]) for k, v in s['nv'].items() if k.startswith('h') and k != 'hh'})
# ĐOẠN C — LÃO GIẢ ĐAN
shot('s09', dai=5.0, **QM, nv=dict(VPQd(), lg=LGd()), may=[dict(cam('lg', goc=20, xa=0.8, fov=30), den=dict(fov=28))], chu=[dict(text='Vô Phong Cốc — giả đan', kieu='goc', tu=0.8, den=4.6)],
     thoai=[dan(0.3, 'Người dẫn Vô Phong Cốc là một lão già gần bảy mươi — đã giả đan; bế quan vài năm — có thể Kết Đan.')])
shot('s10', dai=5.0, **QM, nv=dict(VPQd(), lg=LGd(nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.5, angry=0.5)), vl=VLo()), may=[cam('lg', goc=-25, xa=0.7, fov=28)],
     thoai=[noi('lgd', 'lg', 0.3, 'Tiểu oa nhi — lão phu cảm ơn ngươi đã gom đủ lệnh bài giúp. Để lệnh bài lại — ngươi cút được rồi.')])
shot('s11', dai=4.6, **QM, nv=dict(HHQd(**{f'h{i}': dict(ma='nu-de-tu-hop-hoan' if i % 2 else 'de-tu-hnp', hd=[dung(list(v), -120), di(list(v), [v[0], v[1] - 2.4], 1.4 + (i % 4) * 0.2, 4.4)], co=0.97) for i, v in enumerate(HHQ)}), hh=HHd(dung(HH0, -120), tt(HH0, -60, t0=0.6, head=[0.1, 0.5, 0]), di(HH0, [HH0[0], HH0[1] - 2.0], 2.0, 4.4), bieucam=[[0, dict(sad=0.5)], [0.4, dict(relaxed=0.5, happy=0.2)]])),
     may=[dict(t=0, vi=[HH0[0] - 3.0, 1.6, HH0[1] + 3.2], nhin=[HH0[0], 1.2, HH0[1] - 0.8], fov=48)])
shot('s12', dai=4.0, **QM, nv=dict(vl=VLo(nhin=[[0, [HH0[0], 1.4, HH0[1]]], [1.8, 'nv:lg']], khong_chop=True, bieucam_co=dict(angry=0.4)), lg=LGd()), may=[cam(goc=-30, xa=0.75, fov=28)])
TAY = [VL0[0] + 0.3, 1.05, VL0[1] + 0.2]
shot('s13', dai=4.0, **QM, hu=HAT([TAY[0], TAY[1] + 0.08, TAY[2]], tu=1.0, quang=0.08) + [dict(loai='vat', ten='tui', nv='vl', xuong='leftHand', co=1.0, den=1.0)], nv=dict(vl=VLd(dung(VL0, 90), tt(VL0, 90, t0=0.3, handL=[0.1, 0.95, 0.15], fingL='palm'), tt(VL0, 90, t0=0.9, handR=[0.0, 1.05, 0.3], fingR='palm'))),
     may=[dict(t=0, vi=[TAY[0] + 0.5, TAY[1] + 0.2, TAY[2] + 0.6], nhin=TAY, fov=34)], am=dict(sfx=[['tach', 1.0, 0.3]]))
shot('s14', dai=7.0, **QM, nv=dict(VPQd(), lg=LGd(nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.4, angry=0.3))), may=[cam('lg', goc=25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Lão cho rằng — Vương Lâm vừa giết gọn mấy người, lão cũng làm được. Trong mắt lão, Vương Lâm ắt giấu thực lực — cao nhất cũng chỉ đỉnh Trúc Cơ hậu kỳ, ngang lão. Huống hồ, tay lão còn có một trọng bảo của Vô Phong Cốc — Thiên Lôi Phong Hoả Tán.')])
shot('s15', dai=4.0, **QM, nv=dict(VPQd(), lg=LGd(dung(LG, -90, 'sau'), dung(LG, 90, t0=1.4, tu_huong=-90, xoay=0.4), tt(LG, 90, t0=1.8, handR=[-0.2, 1.4, 0.5], fingR='palm'), bieucam_co=dict(happy=0.5, angry=0.6))), may=[cam('lg', goc=-40, xa=1.3, fov=34)],
     thoai=[noi('lgd', 'lg', 1.6, 'Các ngươi lui lại — xem lão phu diệt thằng ngông này.')])
O = [LG[0] - 0.35, 1.2, LG[1] + 0.1]
shot('s16', dai=5.0, **QM, hu=[dict(loai='vat', ten='o-lua', vi=[O[0], O[1] - 0.1, O[2]], co=0.35, tu=0.6), dict(loai='loe-diem', co=0.08, vi=O, tu=0.8, mau='vang')], nv=dict(lg=LGd(dung(LG, -90, 'sau'), tt(LG, -90, t0=0.3, handR=[0.05, 1.05, 0.35], fingR='palm'))), may=[dict(t=0, vi=[O[0] - 0.9, O[1] + 0.2, O[2] + 0.7], nhin=O, fov=34, den=dict(fov=30))], chu=[dict(text='Thiên Lôi Phong Hoả Tán', kieu='goc', tu=1.4, den=4.6)], am=dict(sfx=[['tu-luc', 0.6, 0.4]]))
shot('s17', dai=5.0, **QM, nv=dict(VPQd(**{f'v{i}': dict(ma='de-tu-vo-phong', hd=[dung(list(v), -90), di(list(v), [v[0] + 2 + (i % 4), v[1]], 0.8 + (i % 5) * 0.2, 3.6, lui=True)], bieucam=[[0.6, dict(surprised=0.8, sad=0.5)]]) for i, v in enumerate(VPQ)}), lg=LGd()), may=[dict(t=0, vi=[3.6, 1.6, 6], nhin=[6, 1.1, -0.6], fov=56)])
# ĐOẠN D — NỔ
HAT_BAY = lambda t0=0.8: [dict(loai='qua-cau', duong=[[t0, VL0[0] + 0.5, 1.2, VL0[1]], [t0 + 2.6, O[0] - 1.2, 1.2, O[2]]], r=0.012, mau=XANH), dict(loai='vet-sang', a=[VL0[0] + 0.5, 1.2, VL0[1]], b=[O[0] - 1.2, 1.2, O[2]], tu=t0, den=t0 + 2.6, mau='luc')]
shot('s18', dai=4.0, **QM, hu=HAT_BAY(1.0), nv=dict(vl=VLd(dung(VL0, 90), di(VL0, [VL0[0] - 2.5, VL0[1]], 0.6, 4.0, lui=True), tt([VL0[0] - 1.0, VL0[1]], 90, t0=1.0, handR=[-0.1, 1.3, 0.55], fingR='chi')), ls=LSd(dung(LS0, 90, 'om'), di(LS0, [LS0[0] - 2.5, LS0[1]], 0.6, 4.0, lui=True), bieucam_co=dict(surprised=1, aa=0.7))),
     may=[dict(t=0, vi=[-3.6, 1.5, 4.6], nhin=[-3.6, 1.1, 0.6], fov=50)], hk=dict(va=[[1.0, 0.06]]))
shot('s19', dai=4.0, **QM, hu=[dict(loai='vat', ten='o-lua', vi=[O[0], O[1] - 0.1, O[2]], co=0.35), dict(loai='loe-diem', co=0.08, vi=O, tu=0, mau='vang'), dict(loai='vet-sang', a=O, b=[O[0] - 4, O[1], O[2]], tu=1.4, den=2.2, mau='vang'), dict(loai='loe-diem', vi=O, tu=1.2, mau='vang', co=0.12)],
     nv=dict(lg=LGd(dung(LG, -90, 'sau'), tt(LG, -90, handR=[0.05, 1.05, 0.35], fingR='palm'), tt(LG, -90, t0=1.0, handR=[0.05, 1.05, 0.35], handL=[0.1, 1.2, 0.35], fingR='palm', fingL='palm'), bieucam_co=dict(happy=0.5, angry=0.5))), may=[cam('lg', goc=-30, xa=0.9, fov=30)], hk=dict(va=[[1.2, 0.08]]), am=dict(sfx=[['whoosh', 1.1, 0.5]]))
LUA = [dict(loai='tia-lua', vi=[O[0] + math.cos(i) * 0.4, O[1] + 0.2 * math.sin(i * 2), O[2] + math.sin(i) * 0.4], tu=0.8 + i * 0.2, mau='vang') for i in range(8)]
shot('s20', dai=5.0, **QM, hu=[dict(loai='vat', ten='o-lua', vi=[O[0], O[1] - 0.1, O[2]], co=0.35), dict(loai='cuon-gio', tam=O, r=1.2, cao=1.6, tu=0.4, den=5), dict(loai='loe-diem', co=0.08, vi=O, tu=0, mau='vang'), dict(loai='quang-do', vi=O, r=2.0, tu=0.6, mau=[1.0, 0.6, 0.15])] + LUA,
     nv=dict(lg=LGd(dung(LG, -90, 'sau'), tt(LG, -90, handR=[0.05, 1.05, 0.35], fingR='palm'))), may=[dict(t=0, vi=[O[0] - 2.6, 1.5, O[2] + 2.6], nhin=O, fov=46, den=dict(vi=[O[0] - 3.0, 1.6, O[2] + 3.0]))], cham=[[0.6, 4.0, 0.5]], hk=dict(loc='sepia(0.3) saturate(1.4) hue-rotate(-10deg)'), am=dict(sfx=[['gio-manh', 0.4, 0.6], ['lua', 0.8, 0.6]]))
HG = [O[0] - 1.2, 1.2, O[2]]
shot('s21', dai=4.0, **QM, hu=[dict(loai='qua-cau', duong=[[0, HG[0] - 0.4, HG[1], HG[2]], [1.6, *HG]], r=0.012, mau=XANH), dict(loai='cuon-gio', tam=O, r=1.2, cao=1.6, tu=-2), dict(loai='quang-do', vi=HG, r=0.5, tu=1.6, mau=[1.0, 0.6, 0.15])] + [dict(loai='tia-lua', vi=[HG[0] + 0.1 * math.cos(i), HG[1] + 0.1 * math.sin(i), HG[2]], tu=1.6 + i * 0.1, mau='vang') for i in range(6)],
     nv={}, may=[dict(t=0, vi=[HG[0] - 0.4, HG[1] + 0.1, HG[2] + 0.9], nhin=HG, fov=34)], cham=[[0, 4, 0.5]], hk=dict(loc='sepia(0.3) saturate(1.4) hue-rotate(-10deg)'))
shot('s22', dai=4.0, **QM, nv=dict(vl=VLd(di([VL0[0] - 2.5, VL0[1]], [VL0[0] - 3.5, VL0[1]], 0, 4.0, lui=True), khong_chop=True, bieucam_co=dict(angry=0.3, relaxed=0.5))), may=[cam(goc=-30, xa=0.8, fov=28)], thoai=[nghi(1.4, 'Nổ!')])
shot('s23', dai=4.0, **QM, hu=[dict(loai='quang-do', vi=HG, r=0.6, tu=-1, den=1.0, mau=[1.0, 0.6, 0.15]), dict(loai='loe-diem', vi=HG, tu=0.6, mau='luc', co=0.1), dict(loai='loe-diem', vi=HG, tu=2.2, mau='lam2', co=0.35), dict(loai='man-sang', vi=[HG[0], 0, HG[2]], r=0.6, tu=3.0, mau=0x5080d0)],
     nv={}, may=[dict(t=0, vi=[HG[0] - 1.6, 1.3, HG[2] + 2.0], nhin=HG, fov=40)], cham=[[0, 4, 0.5]], hk=dict(loe=[[2.2, 0.7]], va=[[3.0, 0.2]]), am=dict(sfx=[['va-no', 3.0, 0.8]], nhac='im'))
SONG = lambda c, rmax, t0=0.3, n=6, dt=0.4: [dict(loai='man-sang', vi=[c[0], 0, c[1]], r=round(rmax * (i + 1) / n, 2), tu=t0 + i * dt, mau=0x5080d0) for i in range(n)]
shot('s24', dai=6.0, **QM, hu=SONG([HG[0], HG[2]], 45, 0.2, 7, 0.45) + [dict(loai='hat-linh', tam=[HG[0], 1.5, HG[2]], r=14, cao=3, n=200, mau='lam2')], nv=VPQd(lg=LGd()), may=[dict(t=0, vi=[-6, 10, 18], nhin=[2, 0, 0], fov=62, den=dict(vi=[-8, 34, 44]))], cham=[[0.6, 5.0, 0.5]], hk=dict(loc=BANG_LOC, va=[[0.2, 0.15]]), am=dict(sfx=[['song-xung', 0.2, 0.8], ['vo-ngua-gap', 0.6, 0.5], ['gio-manh', 1.2, 0.6]], nhac='tram'))
shot('s25', dai=5.0, **QM, hu=[dict(loai='hat-linh', tam=[0, 4, 0], r=6, cao=8, n=240, mau='lam2'), dict(loai='la-bay', vi=[0, 6, 0], tu=0, mau=BANG)], nv={}, may=[dict(t=0, vi=[0, 1.6, 6], nhin=[0, 4, 0], fov=60, den=dict(nhin=[0, 6, 0]))], hk=dict(loc=BANG_LOC),
     thoai=[dan(0.3, 'Gió — vốn vô hình — dưới uy lực cực cảnh, hoá thành từng mảnh tinh thể lam, rơi từ trời xuống.')])
KHOI_BANG = [dict(loai='vat', ten='ngoc-gian', vi=[O[0] - 0.4, 1.2, O[2]], co=8, mau=[0.7, 0.88, 1.0], rot=[0.2, 0.5, 0.1])]
shot('s26', dai=6.0, **QM, hu=KHOI_BANG + [dict(loai='quang-do', vi=[O[0] - 0.4, 1.2, O[2] + 0.1], r=0.35, tu=0, mau=[1.0, 0.6, 0.15])] + [dict(loai='tia-lua', vi=[O[0] - 0.4 + 0.08 * math.cos(i), 1.2 + 0.08 * math.sin(i), O[2] + 0.06], tu=-1, mau='vang') for i in range(5)],
     nv={}, may=[dict(t=0, vi=[O[0] - 1.6, 1.3, O[2] + 1.6], nhin=[O[0] - 0.4, 1.2, O[2]], fov=36, den=dict(vi=[O[0] - 1.3, 1.26, O[2] + 1.3]))], hk=dict(loc=BANG_LOC), am=dict(sfx=[['lua', 0, 0.2]]))
shot('s27', dai=4.0, **QM, hu=[dict(loai='vat', ten='o-lua', vi=[O[0], O[1] - 0.1, O[2]], co=0.35, mau=BANG, rot=[0.3, 0, 0.2]), dict(loai='hat-linh', tam=O, r=0.4, cao=0.5, n=20, mau='lam2')], nv={}, may=[dict(t=0, vi=[O[0] - 0.9, O[1] + 0.2, O[2] + 0.8], nhin=O, fov=34)], hk=dict(loc=BANG_LOC))
LGB = lambda **k: LGd(tt(LG, -90, handR=[0.05, 1.05, 0.35], handL=[0.1, 1.2, 0.35], fingR='palm', fingL='palm'), mau=BANG, khong_chop=True, bieucam_co=dict(happy=0.5, angry=0.5), **k)
shot('s28', dai=5.0, **QM, hu=[dict(loai='suong', vi=[LG[0], 1.2, LG[1]], tu=0), dict(loai='hat-linh', tam=[LG[0], 1.2, LG[1]], r=0.6, cao=1.6, n=40, mau='lam2')], nv=dict(lg=LGB()), may=[cam('lg', goc=-20, xa=0.75, fov=28)], hk=dict(loc=BANG_LOC))
VPQ_DANG = {f'v{i}': dict(ma='de-tu-vo-phong', hd=[tt([v[0] + 2 + (i % 4), v[1]], [90, -90, 60, -60][i % 4], spine=[0.2 * (i % 2), 0, 0], handR=[-0.2, 1.5, 0.4] if i % 3 == 0 else [0.2, 0.8, 0.1], handL=[0.1, 1.6, 0.2] if i % 2 else [-0.2, 0.8, 0.1])], mau=BANG, khong_chop=True, bieucam_co=dict(surprised=0.9, sad=0.6)) for i, v in enumerate(VPQ)}
shot('s29', dai=6.0, **QM, nv=dict(VPQ_DANG, lg=LGB()), may=[dict(t=0, vi=[2, 1.6, 4], nhin=[5, 1.1, 0], fov=52, den=dict(vi=[8, 1.6, 4], nhin=[10, 1.1, -0.6]))], hk=dict(loc=BANG_LOC),
     thoai=[dan(0.3, 'Sau lão — mười bảy đệ tử Vô Phong Cốc — ngay kẻ chạy xa nhất — cũng không thoát.')])
shot('s30', dai=5.0, **QM, hu=[dict(loai='man-sang', vi=[HG[0], 0, HG[2]], r=45, tu=-1, mau=0x80b0f0)], nv=dict(VPQ_DANG, lg=LGB()), may=[dict(t=0, vi=[-10, 26, 30], nhin=[3, 0, 0], fov=60)], hk=dict(loc=BANG_LOC), am=dict(nhac='im'),
     thoai=[dan(0.6, 'Ba trăm trượng quanh đó — không một người sống. Mọi sinh mệnh tịch diệt — thành vùng cấm của sự sống.')])
# ĐOẠN E — SAU NỔ
VL1 = [VL0[0] - 3.5, VL0[1]]; LS1 = [VL1[0] - 0.6, VL1[1] + 0.6]
shot('s31', dai=5.0, **QM, nv=dict(ls=LSd(dung(LS1, 90, 'om'), nhin=[[0, [4, 1.2, 0]], [3.0, 'nv:vl']], bieucam=[[0, dict(surprised=1, aa=0.8)], [3.0, dict(surprised=0.4, relaxed=0.3, aa=0)]]), vl=VLd(dung(VL1, 90))), may=[cam('ls', goc=25, xa=0.75, fov=28)])
HH5 = [HH0[0], HH0[1] - 14]
shot('s32', dai=5.0, **QM, nv=HHQd(**{f'h{i}': dict(ma='nu-de-tu-hop-hoan' if i % 2 else 'de-tu-hnp', hd=[dung([v[0], v[1] - 14], -120)], khong_chop=True, bieucam_co=dict(surprised=0.9, sad=0.6), co=0.97) for i, v in enumerate(HHQ)}, hh=HHd(dung(HH5, -120), khong_chop=True, bieucam_co=dict(surprised=0.9, sad=0.7))), may=[dict(t=0, vi=[HH5[0] + 4, 1.8, HH5[1] + 6], nhin=[HH5[0], 1.2, HH5[1] - 1], fov=40)], hk=dict(loc='saturate(0.7)'))
shot('s33', dai=3.6, **QM, nv=dict(vl=VLd(dung(VL1, 60), khong_chop=True, bieucam_co=dict(angry=0.5, relaxed=0.4))), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-15, xa=0.4, cao=-0.03), nhin=dict(nv='vl', bo='dau', lech=[0, 0.02, 0]), fov=24)], hk=dict(loc='saturate(0.5) contrast(1.2)'),
     thoai=[dan(0.3, 'Vì — ánh mắt lạnh của Vương Lâm — đã nhìn sang.')])
# ĐOẠN F — BẢY LỆNH BÀI (HH đã bị gọi lại gần)
HH2 = [VL1[0] + 1.6, VL1[1] - 0.4]
HHn = lambda *hd, **k: HHd(*(hd or [dung(HH2, -100)]), **k)
LB_DAT = dict(loai='vat', ten='lenh-bai', vi=[HH2[0] - 0.5, 0.02, HH2[1] + 0.1], rot=[-1.5708, 0, 0], co=1.2)
shot('s34', dai=5.0, **QM, hu=[dict(LB_DAT, tu=3.4)], nv=dict(VPQ_DANG, hh=HHd(di([HH2[0] + 1.4, HH2[1] - 0.6], HH2, 0, 2.0), tt(HH2, -100, t0=2.4, spine=[0.5, 0, 0], handR=[-0.05, 0.5, 0.45], fingR='cam'), dung(HH2, -100, t0=3.6), bieucam_co=dict(sad=0.8, surprised=0.6), mau=[0.92, 0.9, 0.9])), may=[dict(t=0, vi=[HH2[0] - 2.4, 1.6, HH2[1] + 2.6], nhin=[HH2[0] + 2, 1.1, HH2[1]], fov=52)], hk=dict(loc=BANG_LOC),
     thoai=[dan(0.3, 'Đệ tử Vô Phong Cốc quỷ dị hoá băng ngay trước mắt — mười mấy tượng băng dáng khác nhau, đầy sức chấn động.')])
BAI = lambda **k: dict(dict(vl=VLd(dung(VL1, 80)), ls=LSd(dung(LS1, 80, 'om')), hh=HHn()), **k)
shot('s35', dai=4.0, **QM, hu=[LB_DAT], nv=BAI(), may=[dict(t=0, vi=[VL1[0] + 2.6, 1.5, VL1[1] + 2.2], nhin=[VL1[0] + 0.6, 1.3, VL1[1]], fov=44)], thoai=[vl4(0.4, 'Lệnh bài này — có tất cả mấy cái?', to=0.85)])
shot('s36', dai=3.6, **QM, hu=[LB_DAT], nv=BAI(hh=HHn(bieucam_co=dict(sad=0.9, surprised=0.5))), may=[cam('hh', goc=20, xa=0.7, fov=28)], thoai=[noi('hh', 'hh', 0.5, 'Tất cả… bảy cái.')])
LB4 = [dict(loai='vat', ten='lenh-bai', vi=[VL1[0] + 0.25 + 0.08 * i, 1.45 + 0.02 * i, VL1[1] + 0.35], co=0.9, tu=0.6 + i * 0.25, den=4.0) for i in range(4)]
shot('s37', dai=12.0, **QM, hu=LB4, nv=BAI(vl=VLd(dung(VL1, 80), bieucam_co=dict(relaxed=0.3, angry=0.3))), may=[cam(goc=-20, xa=0.8, fov=30)], chu=[dict(text='4 / 7', kieu='goc', tu=1.0, den=4.0)],
     thoai=[dan(0.3, 'Tính cả của Hợp Hoan Tông — trong tay cậu đã có bốn. Thiếu ba nữa là đủ.'), dan(None, 'Trước khi tới cốc, Dạ Tự Tại từng nói: tranh ở đây là cướp lệnh bài của nhau. Lại thêm lúc Tư Đồ Nam tỉnh, đã giới thiệu sơ cách vào vực ngoại — Vương Lâm mơ hồ có đáp án.')])
S.append(dict(ma='s37a', dai=1.4, boicanh='hang-thi-am', gio='dem', bc={'kieu': 'sau'}, nv=dict(d=dict(ma='da-tu-tai', hd=[dung([0, 0], 20)], bieucam_co=dict(happy=0.3))), may=[cam('d', goc=20, xa=0.8, fov=30)], hk=MO))
shot('s38', dai=3.6, **QM, hu=[LB_DAT], nv=BAI(), may=[cam(goc=30, xa=1.1, fov=30)], thoai=[vl4(0.4, 'Tư cách vào vực ngoại — có mấy?', to=0.85)])
shot('s39', dai=5.0, **QM, hu=[LB_DAT], nv=BAI(hh=HHn(bieucam=[[0, dict(surprised=0.5)], [1.4, dict(sad=1, surprised=0.8)]])), may=[cam('hh', goc=20, xa=0.7, fov=28)], hk=dict(va=[[1.4, 0.04]]),
     thoai=[noi('hh', 'hh', 2.0, 'Ba — chỉ có ba suất.')])
shot('s40', dai=6.0, **QM, hu=[LB_DAT], nv=BAI(hh=HHn(bieucam_co=dict(sad=0.9, surprised=0.5))), may=[cam('hh', goc=-20, xa=0.75, fov=28)], chu=[dict(text='7 lệnh bài — 3 suất', kieu='goc', tu=1.4, den=5.6)],
     thoai=[noi('hh', 'hh', 0.3, 'Tổng cộng bảy lệnh bài. Lúc thông đạo vực ngoại mở — nếu còn quá ba cái chưa huỷ, thì huỷ tư cách của Triệu quốc.')])
shot('s41', dai=5.0, **QM, hu=[LB_DAT], nv=BAI(hh=HHn(tt(HH2, -100, t0=0.6, handR=[-0.05, 1.2, 0.3], handL=[0.05, 1.2, 0.3], fingR='om', fingL='om'), bieucam_co=dict(sad=1, surprised=0.7))), may=[dict(cam('hh', goc=15, xa=0.75, fov=28), den=dict(fov=26))],
     thoai=[noi('hh', 'hh', 0.4, 'Đạo hữu — ba lệnh bài còn lại, ta biết chỗ một cái! Ngươi tha ta — ta nói hết.')])
# ĐOẠN G — CHỖ LỆNH BÀI
shot('s42', dai=2.6, **QM, hu=[LB_DAT], nv=BAI(vl=VLd(dung(VL1, 80), khong_chop=True, bieucam_co=dict(angry=0.4))), may=[cam(goc=-25, xa=0.7, fov=28)], thoai=[vl4(0.4, 'Nói.', to=0.8)])
shot('s43', dai=6.0, **QM, hu=[LB_DAT], nv=BAI(hh=HHn(tt(HH2, -100, t0=2.0, handR=[-0.3, 1.3, 0.6], fingR='chi'), dung(HH2, -100, t0=4.0), bieucam_co=dict(sad=0.7, angry=0.2))), may=[cam('hh', goc=25, xa=0.8, fov=30)],
     thoai=[noi('hh', 'hh', 0.3, 'Ở chỗ tập hợp của Huyền Đạo Tông — giờ chắc còn vài người vây đánh. Lúc nãy chúng tôi vội bắt Lý Sơn, không để ý chỗ ấy — nhưng tôi chắc họ có lệnh bài.')])
shot('s44', dai=4.0, **QM, hu=[LB_DAT], nv=BAI(ls=LSd(dung(LS1, 80, 'om'), nhin=[[0, 'nv:hh'], [1.8, 'nv:vl']], bieucam=[[0, dict(surprised=0.9, sad=0.5)], [1.8, dict(happy=0.4, sad=0.6)]])), may=[cam('ls', goc=20, xa=0.7, fov=28)])
shot('s45', dai=6.0, **QM, hu=[LB_DAT], nv=BAI(ls=LSd(dung(LS1, 80, 'om'), tt(LS1, 80, t0=1.0, spine=[0.15, 0, 0]), nhin=[[0, 'nv:vl']], bieucam=[[0, dict(sad=0.7)], [0.9, dict(surprised=1, sad=0.8)]])), may=[cam('ls', goc=-25, xa=0.75, fov=28)], hk=dict(va=[[0.9, 0.04]]),
     thoai=[noi('lson', 'ls', 1.2, 'Ở trong tay… Liễu Mi trưởng lão……'), dan(None, 'Lý Sơn định nói dối. Nhưng không hiểu sao — nhìn vào mắt Vương Lâm là lạnh từ đáy lòng. Ngay khi gặp lão tổ Phác Nam Tử — y cũng chưa từng như thế.')])
shot('s46', dai=5.0, **QM, hu=[LB_DAT], nv=BAI(vl=VLd(dung(VL1, 80), bieucam_co=dict(relaxed=0.2, sad=0.3))), may=[cam(goc=-20, xa=0.75, fov=28)], thoai=[vl4(0.4, 'Liễu Mi trưởng lão?', to=0.8)])
S.append(dict(ma='s46a', dai=1.4, boicanh='chinh-vien', gio='sang', bc={}, nv=dict(m=dict(ma='lieu-mi', hd=[dung([0, 0], 20)], bieucam_co=dict(happy=0.5))), may=[cam('m', goc=15, xa=0.6, fov=26)], hk=MO))
shot('s47', dai=3.6, **QM, hu=[LB_DAT], nv=BAI(vl=VLd(dung(VL1, 80), nhin=[[0, 'nv:ls']])), may=[dict(t=0, vi=[VL1[0] - 1.6, 1.5, VL1[1] + 2.6], nhin=[VL1[0] - 0.3, 1.3, VL1[1] + 0.3], fov=44)], thoai=[vl4(0.4, 'Nàng — đã Trúc Cơ rồi?', to=0.8)])
shot('s48', dai=4.6, **QM, hu=[LB_DAT], nv=BAI(ls=LSd(dung(LS1, 80, 'om'), tt(LS1, 80, t0=0.4, head=[0.3, 0, 0]), dung(LS1, 80, 'om', t0=1.0), bieucam_co=dict(happy=0.4, relaxed=0.4))), may=[cam('ls', goc=25, xa=0.7, fov=28)],
     thoai=[noi('lson', 'ls', 0.8, 'Nàng được Phác Nam Tử lão tổ đích thân thi pháp, giúp Trúc Cơ.')])
shot('s49', dai=3.0, **QM, hu=[LB_DAT], nv=BAI(vl=VLd(dung(VL1, 80), bieucam_co=dict(sad=0.6))), may=[dict(cam(goc=-20, xa=0.7, fov=28), den=dict(fov=26))], am=dict(nhac='tram'))
S.append(dict(ma='s49a', dai=2.0, boicanh='chinh-vien', gio='sang', bc={}, nv=dict(v=dict(ma='vuong-lam-20t-ao-do', hd=[dung([0, 0], 20)]), **{f'd{i}': dict(ma='de-tu-huyen-dao-nam', hd=[dung([2 + i * 0.8, -1], -30)]) for i in range(3)}), may=[dict(t=0, vi=[1.5, 1.6, 4], nhin=[0.8, 1.2, 0], fov=48)], hk=MO))
S.append(dict(ma='s49b', dai=2.0, boicanh='nha-vuong', gio='sang', bc={}, nv=dict(c=dict(ma='cha-gia', hd=[dung([-0.35, 0], 10)], bieucam_co=dict(happy=0.6)), m=dict(ma='me-gia', hd=[dung([0.35, 0], -10)], bieucam_co=dict(happy=0.7))), may=[dict(t=0, vi=[0, 1.5, 2.6], nhin=[0, 1.45, 0], fov=36)], hk=MO, am=dict(nhac='tram')))
shot('s49c', dai=2.0, **QM, hu=[LB_DAT], nv=BAI(vl=VLd(dung(VL1, 80), tt(VL1, 80, t0=0.3, handR=[0.05, 1.3, 0.18], fingR='om'), bieucam_co=dict(sad=1))), may=[cam(goc=-20, xa=0.7, fov=28)])
# ĐOẠN H — BAY TỚI (trái → phải)
shot('s50', dai=4.0, **QM, hu=[dict(loai='ban-tay-khi', nv='vl', dich='hh', tu=0.4, chop=0.9, tan=2.0, lon=1.2), dict(loai='ban-tay-khi', nv='vl', dich='ls', tu=0.5, chop=1.0, tan=2.0, lon=1.2)],
     nv=dict(vl=VLd(dung(VL1, 80), bay([[1.6, VL1[0], 0, VL1[1]], [4.0, VL1[0] + 3, 6, VL1[1]]], t0=1.6)), ls=LSd(dung(LS1, 80, 'om'), bay([[1.6, LS1[0], 0, LS1[1]], [4.0, LS1[0] + 3, 5.6, LS1[1]]], t0=1.6), bieucam_co=dict(surprised=1, aa=0.6)), hh=HHn(dung(HH2, -100), bay([[1.6, HH2[0], 0, HH2[1]], [4.0, HH2[0] + 2, 5.6, HH2[1]]], t0=1.6), bieucam_co=dict(surprised=1, sad=0.8))),
     may=[dict(t=0, vi=[VL1[0] + 1, 1.6, VL1[1] + 6], nhin=[VL1[0] + 1, 2.4, VL1[1]], fov=58)], hk=dict(va=[[1.6, 0.06]]), am=dict(sfx=[['whoosh', 1.6, 0.5]]))
BAYd = lambda x0, x1, t1, **k: dict(vl=VLd(bay([[0, x0, 6, 0], [t1, x1, 6, 0]], lech=90), **k.get('vl', {})), hh=HHd(bay([[0, x0 + 0.5, 5.7, 1.4], [t1, x1 + 0.5, 5.7, 1.4]], lech=90), **k.get('hh', {})), ls=LSd(bay([[0, x0 + 0.4, 5.7, -1.0], [t1, x1 + 0.4, 5.7, -1.0]], lech=90), **k.get('ls', {})))
shot('s51', dai=4.0, boicanh='tren-may', gio='sang', bc={}, nv=BAYd(0, 8, 4.0, vl=dict(bieucam_co=dict(angry=0.4)), hh=dict(bieucam_co=dict(sad=0.9, surprised=0.6), mau=[1.0, 0.82, 0.82])),
     may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=60, xa=3.2), nhin=dict(nv='vl', bo='nguc', lech=[0, 0, 0.4]), fov=44)],
     thoai=[dan(0.2, 'Cô gái hoảng quá — quần ướt một mảng, mặt đỏ bừng.'), vl4(None, 'Chỉ chỗ Huyền Đạo Tông.', to=0.8)])
S[-1]['nv']['hh']['hd'] = [bay([[0, 0.5, 5.7, 1.0], [1.4, 0.7, 5.7, 1.0], [2.2, 1.0, 5.7, 1.8], [4.0, 8.9, 5.7, 1.8]], lech=90), tt([0.5, 1.0], 90, t0=0, handR=[0.05, 0.85, 0.22], handL=[-0.05, 0.85, 0.22], fingR='palm', fingL='palm')]
S[-1]['nv']['hh']['hd'] = S[-1]['nv']['hh']['hd'][:1]
shot('s52', dai=4.0, boicanh='tren-may', gio='sang', bc={}, nv=BAYd(8, 16, 4.0, hh=dict(bieucam_co=dict(sad=0.8)), ls=dict(bieucam_co=dict(relaxed=0.3, sad=0.4))), may=[dict(t=0, vi=dict(nv='ls', bo='nguc', goc=50, xa=2.6), nhin=dict(nv='ls', bo='nguc'), fov=46)])
S[-1]['nv']['ls']['hd'].append(tt([8.4, -1.0], 90, t0=1.0, handR=[-0.3, 1.4, 0.7], fingR='chi'))
HD0 = [0, 0]                                   # chỗ tập hợp HĐT
DAT_LOAN = [dict(loai='vet-nut', vi=[x, 0.01, z], huong=a, dai=2.5, tu=-3, rong=0.2) for x, z, a in [(-1, 1, 20), (1.5, -1, 80), (3, 1.5, 140), (-2.5, -1.5, 60)]] + [dict(loai='khoi', vi=[x, 0.3, z], tu=-3) for x, z in [(1, 1), (3, -1), (-2, -2)]] + [dict(loai='vat', ten='tang-da', vi=[x, 0.05, z], co=1.2, rot=[0, x, 0]) for x, z in [(0.8, 2), (3.6, -0.4), (-1.6, -2.4)]]
shot('s53', dai=5.0, **HDT, hu=DAT_LOAN, nv=dict(vl=VLd(bay([[0, -6, 4, 0.6], [2.2, -3, 0, 0.6]], lech=90), dung([-3, 0.6], 90, t0=2.2)), ls=LSd(bay([[0, -6.4, 3.8, 1.6], [2.2, -3.4, 0.2, 1.6]], lech=90), dict(hd='nga', vi=[-3.4, 1.6], huong=90, t0=2.8)), hh=HHd(bay([[0, -5.6, 3.8, -0.6], [2.2, -2.6, 0.2, -0.6]], lech=90), dict(hd='nga', vi=[-2.6, -0.6], huong=90, t0=2.8))),
     may=[dict(t=0, vi=[2, 3.4, 7], nhin=[-1, 0.8, 0], fov=60, den=dict(vi=[2, 2.6, 7]))], am=dict(sfx=[['va-nhe', 2.9, 0.5]]),
     thoai=[dan(0.4, 'Chẳng mấy chốc — tới chỗ tập hợp Huyền Đạo Tông: đất bừa bộn, rõ ràng vừa trải một trận ác đấu.')])
VL2 = [-3, 0.6]; LS2 = [-3.6, 1.4]; HH3 = [-2.6, -0.6]
shot('s54', dai=3.0, **HDT, hu=DAT_LOAN, nv=dict(vl=VLd(dung(VL2, 90), khong_chop=True, bieucam_co=dict(relaxed=0.4))), may=[cam(goc=-30, xa=0.75, fov=28)], thoai=[vl4(0.4, 'Ngươi đi được rồi.', to=0.8)])
shot('s55', dai=5.0, **HDT, hu=DAT_LOAN, nv=dict(vl=VLd(dung(VL2, 90)), hh=HHd(dung(HH3, 160), di(HH3, [HH3[0] + 1, HH3[1] - 4], 0.2, 3.0, lui=True), bay([[3.0, HH3[0] + 1, 0, HH3[1] - 4], [5.0, HH3[0] + 14, 6, HH3[1] - 24]], t0=3.0), nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.8, surprised=0.5))), may=[dict(t=0, vi=[-5, 1.6, 3], nhin=[-1.6, 1.1, -3], fov=54)])
# ĐOẠN I — GỌI NGƯỜI
shot('s56', dai=5.0, **HDT, hu=DAT_LOAN, nv=dict(vl=VLd(dung(VL2, 150)), ls=LSd(dung(LS2, -30, 'om'))), may=[dict(t=0, vi=[-1.6, 1.5, 3.0], nhin=[-3.3, 1.3, 1.0], fov=44)],
     thoai=[vl4(0.3, 'Lý Sơn — gọi người Huyền Đạo Tông ra. Ta chỉ cần lệnh bài — không muốn giết người.', to=0.85)])
shot('s57', dai=5.0, **HDT, hu=[dict(loai='vat', ten='ngoc-gian', nv='ls', xuong='rightHand', co=1.0, den=2.6), dict(loai='vet-sang', a=[LS2[0] + 0.3, 1.6, LS2[1]], b=[5, 3, -6], tu=2.6, den=3.2, mau='trang')],
     nv=dict(ls=LSd(dung(LS2, 90, 'om'), tt(LS2, 90, t0=0.4, handR=[0.0, 1.62, 0.12], fingR='cam'), tt(LS2, 90, t0=2.4, handR=[-0.3, 1.5, 0.6], fingR='palm'), dung(LS2, 90, t0=3.4), bieucam_co=dict(sad=0.6, happy=0.3), khong_chop=True)), may=[cam('ls', goc=-30, xa=0.8, fov=30)], hk=dict(va=[[2.6, 0.04]]), am=dict(sfx=[['vut-nhanh', 2.6, 0.5]]))
C0 = [2.6, -1.2]                                # tâm cột sáng (giữa-phải)
COT = lambda tu=0: [dict(loai='man-sang', vi=[C0[0], 0, C0[1]], r=2.2, tu=tu, mau=0xffffff)] + [dict(loai='vet-sang', a=[C0[0] + math.cos(i * 0.785) * 2.0, 0, C0[1] + math.sin(i * 0.785) * 2.0], b=[C0[0] + math.cos(i * 0.785) * 2.0, 40, C0[1] + math.sin(i * 0.785) * 2.0], tu=tu + 0.3 + i * 0.08, mau='trang') for i in range(8)]
VONG = [(round(C0[0] + math.cos(a) * 1.3, 2), round(C0[1] + math.sin(a) * 1.3, 2), round(math.degrees(math.atan2(-math.cos(a), -math.sin(a))))) for a in [i * 0.698 + 0.35 for i in range(9)]]
def HDTd(bo=(), **k):
    m = ['lieu-phong-30t', 'ma-su-huynh'] + ['de-tu-huyen-dao-nam', 'de-tu-huyen-dao-nu'] * 4
    d = {f'h{i}': dict(ma=m[i], hd=[dict(hd='toa-thien', vi=[x, z], huong=h, cao=0, p=dict(handR=[-0.05, 1.0, 0.3], handL=[0.05, 1.0, 0.3], fingR='chi', fingL='chi'))]) for i, (x, z, h) in enumerate(VONG) if i not in bo}
    d.update(k); return d
LMd = lambda *hd, **k: dict(dict(ma='lieu-mi-truc-co', hd=list(hd) or [dict(hd='toa-thien', vi=C0, huong=-100, cao=0, p=dict(handR=[-0.1, 1.05, 0.3], handL=[0.1, 1.05, 0.3], fingR='palm', fingL='palm'))], bieucam_co=dict(blink=1, relaxed=0.4)), **k)
PT_TREN = dict(loai='vat', ten='phat-tran', vi=[C0[0], 1.3, C0[1]], co=1.2)
GON = [dict(loai='man-sang', vi=[C0[0], 1.5, C0[1]], r=0.5 + i * 0.5, tu=0.6 + i * 0.7, mau=0xe8f0ff) for i in range(4)]
shot('s58', dai=5.0, **HDT, hu=DAT_LOAN + [dict(loai='man-sang', vi=[C0[0], 0, C0[1]], r=1.2, tu=0.4, mau=0xffffff)] + COT(1.6), nv=dict(vl=VLd(dung(VL2, 90)), ls=LSd(dung(LS2, 90, 'om'))), may=[dict(t=0, vi=[-5.4, 1.4, 4], nhin=[C0[0], 3, C0[1]], fov=60)], cham=[[0.6, 4.0, 0.5]], am=dict(sfx=[['huyen-ao', 0.4, 0.5], ['song-xung', 1.6, 0.4]]))
shot('s59', dai=5.0, **HDT, hu=COT(-2) + [PT_TREN], nv=HDTd(lm=LMd()), may=[dict(t=0, vi=[C0[0] - 3.4, 1.8, C0[1] + 2.6], nhin=[C0[0], 0.6, C0[1]], fov=50, den=dict(vi=[C0[0] - 2.8, 1.6, C0[1] + 2.2]))])
shot('s60', dai=7.0, **HDT, hu=COT(-2) + [PT_TREN] + GON, nv=HDTd(lm=LMd()), may=[dict(cam('lm', goc=0, xa=1.0, fov=36, cao=0.15), den=dict(fov=32))], chu=[dict(text='Liễu Mi — trưởng lão Huyền Đạo Tông', kieu='goc', tu=1.0, den=5.6)], am=dict(sfx=[['chuong-cao', 0.6, 0.3]]))
shot('s61', dai=4.0, **HDT, hu=COT(-2), nv=dict(vl=VLd(dung(VL2, 90), nhin=[[0, [C0[0], 1.0, C0[1] + 1]], [1.4, [C0[0], 1.0, C0[1]]], [2.8, [C0[0], 1.0, C0[1] - 1]]], bieucam_co=dict(angry=0.3))), may=[cam(goc=-25, xa=0.75, fov=28)])
# ĐOẠN K — GẶP LẠI
LMm = lambda *hd, **k: LMd(dict(hd='toa-thien', vi=C0, huong=-100, cao=0, mo_mat=True, p=dict(handR=[-0.1, 1.05, 0.3], handL=[0.1, 1.05, 0.3], fingR='palm', fingL='palm')), *hd, **k)
shot('s62', dai=4.0, **HDT, hu=COT(-2) + [PT_TREN], nv=HDTd(lm=LMd(dict(hd='toa-thien', vi=C0, huong=-100, cao=0, p=dict(handR=[-0.1, 1.05, 0.3], handL=[0.1, 1.05, 0.3], fingR='palm', fingL='palm')), bieucam=[[0, dict(blink=1)], [0.6, dict(blink=0, relaxed=0.3)], [2.2, dict(surprised=0.3)]], nhin=[[0.6, 'nv:ls'], [2.0, 'nv:vl']]), ls=LSd(dung(LS2, 90, 'om')), vl=VLd(dung(VL2, 90))), may=[cam('lm', goc=-20, xa=0.7, fov=28)])
S[-1]['nv']['lm'].pop('bieucam_co')
shot('s63', dai=5.0, **HDT, hu=COT(-2) + [PT_TREN], nv=HDTd(lm=LMm(nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.4, sad=0.3))), may=[dict(cam('lm', goc=20, xa=0.7, fov=28), den=dict(fov=26))])
shot('s64', dai=4.0, **HDT, hu=[dict(l, den=2.6) for l in COT(-2)] + [dict(loai='vat-bay', ten='phat-tran', duong=[[0.4, C0[0], 1.55, C0[1]], [1.2, C0[0] - 0.2, 0.75, C0[1] + 0.3]], co=1.2, den=1.3), dict(loai='vat', ten='phat-tran', nv='lm', xuong='rightHand', co=1.2, tu=1.3)],
     nv=HDTd(lm=LMm(dict(hd='toa-thien', vi=C0, huong=-100, cao=0, mo_mat=True, t0=0.2, p=dict(handR=[-0.2, 1.3, 0.4], fingR='cam')), nhin=[[0, 'nv:vl']])), may=[dict(t=0, vi=[C0[0] - 3, 1.5, C0[1] + 2.6], nhin=[C0[0], 0.8, C0[1]], fov=48)], am=dict(sfx=[['huyen-ao', 0.4, 0.4]]))
LP = [VONG[0][0], VONG[0][1]]
HDTs = lambda bo=(), **k: HDTd(bo=bo, **k)        # cột sáng đã tan
shot('s65', dai=5.0, **HDT, nv=HDTs(bo=(0,), h0=dict(ma='lieu-phong-30t', hd=[dict(hd='toa-thien', vi=LP, huong=VONG[0][2], cao=0), dung(LP, -120, t0=1.0), dung(LP, -120, 'om', t0=1.8)], bieucam_co=dict(sad=0.5, surprised=0.3), nhin=[[0, 'nv:vl']]), lm=LMm()), may=[cam('h0', goc=20, xa=0.8, fov=30)], chu=[dict(text='Liễu Phong — anh trai Liễu Mi', kieu='goc', tu=2.0, den=4.8)],
     thoai=[noi('lp', 'h0', 2.0, 'Vương… sư huynh — lâu không gặp……')])
LPd = lambda *hd, **k: dict(dict(ma='lieu-phong-30t', hd=list(hd) or [dung(LP, -120)], bieucam_co=dict(sad=0.5, surprised=0.3)), **k)
shot('s66', dai=4.0, **HDT, hu=[dict(loai='than-thuc', nv='vl', dich='h0', tu=0.4)], nv=HDTs(bo=(0,), h0=LPd(), lm=LMm(), vl=VLd(dung(VL2, 90))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Thần thức quét qua — Liễu Phong đã Trúc Cơ sơ kỳ, nhưng linh cơ chưa vững — rõ ràng vừa thăng cấp không lâu.')])
# ĐOẠN L — MÃ SƯ HUYNH (đứng phải Liễu Mi)
MS = [VONG[1][0], VONG[1][1]]
MSd = lambda *hd, **k: dict(dict(ma='ma-su-huynh', hd=list(hd) or [dung(MS, -110, 'sau')], bieucam_co=dict(angry=0.6)), **k)
def DU(**k):
    d = HDTs(bo=(0, 1), h0=LPd(), h1=MSd(), lm=LMm()); d.update(k); return d
shot('s67', dai=5.0, **HDT, nv=DU(vl=VLd(dung(VL2, 90), tt(VL2, 90, t0=0.8, spine=[0.05, 0, 0]), dung(VL2, 90, t0=1.6), bieucam_co=dict(sad=0.3, relaxed=0.4))), may=[dict(t=0, vi=[VL2[0] - 1.6, 1.6, VL2[1] + 2.4], nhin=[VL2[0] + 1.6, 1.3, VL2[1] - 0.6], fov=44)],
     thoai=[vl4(0.8, 'Huyền Đạo Tông…… thôi. Đưa lệnh bài cho ta — ta không làm khó các ngươi.', to=0.85)])
shot('s68', dai=5.0, **HDT, nv=DU(h1=MSd(dict(hd='toa-thien', vi=MS, huong=VONG[1][2], cao=0), dung(MS, -110, 'sau', t0=0.8), nhin=[[0, 'nv:vl'], [3.6, 'nv:h0']], bieucam_co=dict(angry=0.7, happy=0.2))), may=[cam('h1', goc=-20, xa=0.8, fov=30)],
     thoai=[noi('msh', 'h1', 1.2, 'Tiểu bối ở đâu ra — miệng lớn thật, mở miệng đòi lệnh bài Huyền Đạo Tông ta! Liễu Phong — ngươi quen hắn?')])
shot('s69', dai=5.0, **HDT, nv=DU(h0=LPd(nhin=[[0, 'nv:h1']], bieucam_co=dict(happy=0.3, sad=0.6))), may=[cam('h0', goc=25, xa=0.75, fov=28)], thoai=[noi('lp', 'h0', 0.4, 'Mã sư huynh — hắn… hắn hẳn là Vương Lâm, trước kia ở Hằng Nhạc……')])
shot('s70', dai=5.0, **HDT, nv=DU(h1=MSd(nhin=[[0, 'nv:h0'], [1.2, 'nv:vl']], bieucam=[[0, dict(surprised=0.6)], [1.2, dict(angry=0.8, happy=0.3)]])), may=[cam('h1', goc=20, xa=0.75, fov=28)],
     thoai=[noi('msh', 'h1', 1.2, 'Dư nghiệt Hằng Nhạc — dù đã Trúc Cơ, cũng không đủ tư cách tới trước mặt lão phu mà nói ngông. Cút!')])
BAO = lambda t0: [dict(loai='cuon-gio', tam=[MS[0] - 2.2, 1.0, MS[1] + 0.6], r=1.2, cao=2.6, tu=t0, den=t0 + 2.2), dict(loai='la-bay', vi=[MS[0] - 2.2, 1, MS[1] + 0.6], tu=t0)]
shot('s71', dai=4.0, **HDT, hu=BAO(0.8), nv=DU(h1=MSd(dung(MS, -110, 'sau'), tt(MS, -110, t0=0.5, handR=[-0.5, 1.2, 0.5], fingR='palm'), bieucam_co=dict(angry=0.8)), vl=VLd(dung(VL2, 90))), may=[dict(t=0, vi=[-1, 2.2, 5], nhin=[0, 1.1, 0], fov=60)], hk=dict(va=[[0.8, 0.06]]), am=dict(sfx=[['gio-manh', 0.6, 0.7]]))
shot('s72', dai=4.0, **HDT, hu=[dict(loai='cuon-gio', tam=[VL2[0] + 2.4, 1.0, VL2[1]], r=1.0, cao=2.4, tu=-1, den=1.2), dict(loai='hat-linh', tam=[VL2[0] + 2.4, 1.2, VL2[1]], r=1.2, cao=2.4, n=120, mau='lam2', tu=1.0), dict(loai='suong', vi=[VL2[0] + 2.4, 0.6, VL2[1]], tu=1.0)],
     nv=dict(vl=VLd(dung(VL2, 90), khong_chop=True, bieucam_co=dict(relaxed=0.5, angry=0.3))), may=[dict(t=0, vi=[VL2[0] - 0.8, 1.4, VL2[1] + 3.0], nhin=[VL2[0] + 1.4, 1.2, VL2[1]], fov=50)], cham=[[0, 4, 0.5]], am=dict(sfx=[['tach', 1.0, 0.6]]))
VBAT = [dict(loai='vat', ten='bat', nv='h1', xuong='chest', co=0.5, mau=BANG, tu=1.0), dict(loai='suong-gia', nv='h1', tu=1.0), dict(loai='phi-kiem-la', duong=[[0.4, VL2[0] + 0.5, 1.4, VL2[1]], [1.0, MS[0], 1.3, MS[1]], [1.3, MS[0] + 1.2, 1.4, MS[1]]], mau=[[0, 'luc']], co=0.7)]
shot('s73', dai=4.6, **HDT, hu=VBAT, nv=dict(h1=MSd(dung(MS, -110, 'sau'), tt(MS, -110, t0=1.0, spine=[-0.1, 0, 0], head=[-0.2, 0, 0]), bieucam=[[1.0, dict(surprised=1, aa=0.6)]], khong_chop=True)), may=[cam('h1', goc=-20, xa=0.85, fov=30)], hk=dict(va=[[1.0, 0.12]]), am=dict(sfx=[['keng', 1.0, 0.4], ['tach', 1.1, 0.5]]))
MS_BANG = lambda: MSd(tt(MS, -110, spine=[-0.1, 0, 0], head=[-0.2, 0, 0]), mau=BANG, khong_chop=True, bieucam_co=dict(surprised=1, aa=0.6))
VBAT_T = [dict(loai='vat', ten='bat', nv='h1', xuong='chest', co=0.5, mau=BANG)]
# ĐOẠN M — SÁT Ý
shot('s74', dai=6.0, **HDT, hu=VBAT_T, nv=dict(vl=VLd(dung(VL2, 90), khong_chop=True, bieucam_co=dict(angry=0.7, relaxed=0.3))), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-15, xa=0.45, cao=-0.03), nhin=dict(nv='vl', bo='dau', lech=[0, 0.02, 0]), fov=26, den=dict(fov=22))], hk=dict(loc='saturate(0.5) contrast(1.2) brightness(0.85)'),
     thoai=[dan(0.3, 'Vương Lâm có một cảm giác mãnh liệt: từ khi linh lực biến dị — trong lòng như luôn có một luồng sát ý; nhiều lần suýt không giữ nổi. Lần này — cậu dứt khoát không giữ nữa.')])
LUON = [dict(loai='vat-bay', ten='kiem-bac', duong=[[i * 0.5, VL2[0] + round(math.cos(i * 1.1) * 0.7, 2), 1.4, VL2[1] + round(math.sin(i * 1.1) * 0.7, 2)] for i in range(11)], co=0.7, mau=BANG), dict(loai='hao-quang', nv='vl', tu=0, mau='luc')]
shot('s75', dai=5.0, **HDT, hu=VBAT_T + LUON, nv=DU(h1=MS_BANG(), vl=VLd(dung(VL2, 90), bieucam_co=dict(angry=0.6))), may=[dict(t=0, vi=[VL2[0] - 2, 1.8, VL2[1] + 4], nhin=[0, 1.1, -0.4], fov=58)])
KIEM_K = [VL2[0] + 0.6, 1.45, VL2[1] + 0.3]
shot('s76', dai=4.0, **HDT, hu=[dict(loai='vat-bay', ten='kiem-bac', duong=[[0, *KIEM_K], [0.8, KIEM_K[0] + 0.3, KIEM_K[1], KIEM_K[2]], [1.0, KIEM_K[0] + 0.32, KIEM_K[1] + 0.05, KIEM_K[2]], [1.6, KIEM_K[0] + 0.32, KIEM_K[1] - 0.02, KIEM_K[2]], [2.6, KIEM_K[0] + 0.6, KIEM_K[1], KIEM_K[2]], [2.8, KIEM_K[0] + 0.62, KIEM_K[1] + 0.05, KIEM_K[2]], [4.0, KIEM_K[0] + 0.62, KIEM_K[1], KIEM_K[2]]], co=0.7, mau=BANG)],
     nv=dict(vl=VLd(dung(VL2, 90), tt(VL2, 90, t0=0.9, handR=[-0.05, 1.3, 0.5], fingR='chi'), tt(VL2, 90, t0=1.2, handR=[-0.05, 1.22, 0.5], fingR='chi'), tt(VL2, 90, t0=2.7, handR=[-0.05, 1.22, 0.5], fingR='chi'))), may=[dict(t=0, vi=[KIEM_K[0] + 0.4, 1.55, KIEM_K[2] + 1.0], nhin=[KIEM_K[0] + 0.3, 1.4, KIEM_K[2]], fov=36)], hk=dict(va=[[1.0, 0.03], [2.8, 0.03]]))
shot('s77', dai=4.0, **HDT, hu=VBAT_T, nv=DU(**dict(h1=MS_BANG(), **{f'h{i}': dict(ma=['de-tu-huyen-dao-nam', 'de-tu-huyen-dao-nu'][i % 2], hd=[dung([VONG[i][0], VONG[i][1]], -110), di([VONG[i][0], VONG[i][1]], [VONG[i][0] + 0.8, VONG[i][1] - 0.6], 0.6, 2.6, lui=True)], bieucam_co=dict(surprised=0.9, sad=0.7)) for i in range(2, 9)})), may=[dict(t=0, vi=[C0[0] - 3.6, 1.6, C0[1] + 3.2], nhin=[C0[0] + 0.4, 1.1, C0[1]], fov=54)])
def DU2(**k):
    d = DU(h1=MS_BANG(), **{f'h{i}': dict(ma=['de-tu-huyen-dao-nam', 'de-tu-huyen-dao-nu'][i % 2], hd=[dung([VONG[i][0] + 0.8, VONG[i][1] - 0.6], -110)], bieucam_co=dict(surprised=0.7, sad=0.6)) for i in range(2, 9)}); d.update(k); return d
shot('s78', dai=6.0, **HDT, hu=VBAT_T, nv=DU2(h0=LPd(nhin=[[0, 'nv:vl'], [2.6, 'nv:h1'], [4.2, 'nv:vl']], bieucam_co=dict(surprised=0.8, sad=0.8)), lm=LMm()), may=[cam('h0', goc=-20, xa=0.75, fov=28)],
     thoai=[noi('lp', 'h0', 0.3, 'Vương Lâm này quá lợi hại… Chẳng lẽ năm xưa hắn giấu thực lực? Tu vi quỷ dị khó lường — ngay Mã sư huynh Trúc Cơ trung kỳ cũng chết dưới một kiếm… Rốt cuộc hắn tu vi gì……', nghi=True), dan(None, 'Càng nghĩ — càng kinh.')])
# ĐOẠN N — LIỄU MI
LM1 = [C0[0] - 0.4, C0[1] + 0.3]
LMs = lambda *hd, **k: dict(dict(ma='lieu-mi-truc-co', hd=list(hd) or [dung(LM1, -110)], bieucam_co=dict(relaxed=0.4, sad=0.2), nhin=[[0, 'nv:vl']]), **k)
PT_TAY = dict(loai='vat', ten='phat-tran', nv='lm', xuong='rightHand', co=1.2)
shot('s79', dai=5.0, **HDT, hu=VBAT_T + [PT_TAY], nv=DU2(lm=LMs()), may=[cam('lm', goc=20, xa=0.7, fov=28)])
shot('s80', dai=4.0, **HDT, hu=VBAT_T + [PT_TAY, dict(loai='vat-bay', ten='lenh-bai', duong=[[1.0, LM1[0] - 0.3, 1.25, LM1[1] + 0.1], [2.0, VL2[0] + 0.35, 1.25, VL2[1] + 0.1]], co=1.2, den=2.1)],
     nv=DU2(lm=LMs(dung(LM1, -110), tt(LM1, -110, t0=0.4, handL=[0.1, 1.05, 0.1], fingL='cam'), tt(LM1, -110, t0=0.9, handL=[-0.2, 1.35, 0.5], fingL='palm'), dung(LM1, -110, t0=1.8)), vl=VLd(dung(VL2, 90), tt(VL2, 90, t0=1.9, handR=[-0.05, 1.3, 0.5], fingR='chop'))),
     may=[dict(t=0, vi=[-0.4, 1.6, 3.6], nhin=[-0.4, 1.2, 0], fov=54)], hk=dict(va=[[2.0, 0.04]]),
     thoai=[dan(0.3, 'Trước sau — nàng không nói một câu. Nhưng ánh mắt — luôn nhìn Vương Lâm.')])
shot('s81', dai=4.0, **HDT, hu=VBAT_T + [PT_TAY], nv=DU2(lm=LMs(), vl=VLd(dung(VL2, 90), nhin=[[0, 'nv:lm']], khong_chop=True, bieucam_co=dict(angry=0.3, relaxed=0.5)), **{}), may=[dict(t=0, vi=[VL2[0] - 1.4, 1.5, VL2[1] + 2.6], nhin=dict(nv='vl', bo='nguc'), fov=48)], hk=dict(va=[[2.2, 0.05]]), am=dict(sfx=[['whoosh', 2.2, 0.5]]))
S[-1]['nv']['vl']['hd'].append(bay([[2.2, VL2[0], 0, VL2[1]], [4.0, VL2[0] - 8, 14, VL2[1] - 10]], t0=2.2))
shot('s82', dai=6.0, **HDT, hu=VBAT_T + [PT_TAY], nv=DU2(lm=LMs(nhin=[[0, [-12, 14, -10]], [4.0, [0, 1.2, 2]]], bieucam=[[0, dict(relaxed=0.4, sad=0.3)], [3.8, dict(sad=0.6, blink=0.4)]])), may=[cam('lm', goc=-20, xa=0.7, fov=28)], am=dict(nhac='tram'),
     thoai=[dan(0.6, 'Phong tư tuyệt đại của nàng — trước Vương Lâm — như chẳng có chút tác dụng nào.')])
# ĐOẠN O — BÓP LỆNH BÀI
NGOI = [0, 0.3]
TT = lambda t0=None, **p: dict(dict(hd='toa-thien', vi=NGOI, huong=0, cao=0, mo_mat=True, p=p), **({'t0': t0} if t0 is not None else {}))
LB5 = [[-0.24 + 0.12 * i, 0.03, 1.0] for i in range(5)]
BOP = [dict(loai='vat', ten='lenh-bai', vi=v, rot=[-1.5708, 0, 0], co=1.0, den=(1.2 + i * 1.2 if i < 4 else None)) for i, v in enumerate(LB5)] + [x for i in range(4) for x in (dict(loai='hat-linh', tam=LB5[i], r=0.05, cao=0.15, n=20, mau='vang2', tu=1.2 + i * 1.2), dict(loai='loe-diem', vi=LB5[i], tu=1.2 + i * 1.2, mau='vang2', co=0.05))]
for b in BOP:
    if b.get('den') is None: b.pop('den', None)
shot('s83', dai=7.0, **PHU, hu=BOP, nv=dict(vl=VLd(TT(), TT(0.8, handR=[0.0, 0.95, 0.5], fingR='cam'), bieucam_co=dict(relaxed=0.3, angry=0.3))), may=[dict(t=0, vi=[0.35, 0.55, 1.9], nhin=[0, 0.2, 0.95], fov=36)], hk=dict(va=[[1.2 + i * 1.2, 0.03] for i in range(4)]), am=dict(sfx=[['da-vo', 1.2 + i * 1.2, 0.4] for i in range(4)]))
DA_BIT = [dict(loai='vat-bay', ten='tang-da', duong=[[0.4 + i * 0.4, -2 + i * 0.6, 0.2, 1.8], [1.6 + i * 0.4, -0.4 + i * 0.2, 0.3 + (i % 2) * 0.5, -1.8]], co=1.6) for i in range(5)] + [dict(loai='vet-sang', a=[-1.6 + i * 0.8, 0.02, -1.0], b=[-1.2 + i * 0.8, 0.02, -1.4], tu=3.6 + i * 0.3, den=5.0, mau='lam2') for i in range(4)]
shot('s84', dai=7.0, **PHU, hu=DA_BIT, nv=dict(vl=VLd(TT(), TT(0.3, handR=[-0.2, 1.3, 0.6], fingR='chi'), TT(3.4, handR=[0.0, 1.0, 0.4], fingR='chi'), dict(hd='toa-thien', vi=NGOI, huong=0, cao=0, t0=5.0), bieucam_co=dict(relaxed=0.4))), may=[dict(t=0, vi=[0.6, 1.0, 2.0], nhin=[0, 0.5, 0], fov=50, den=dict(vi=[0.8, 1.2, 2.4]))], hk=dict(fade_ra=1.2), chu=[dict(text='Tập sau: Tế kiếm', kieu='giua', tu=5.6, den=7.0)], am=dict(sfx=[['da-vo', 1.6, 0.4], ['da-vo', 2.4, 0.4]]),
     thoai=[dan(0.4, 'Vương Lâm bế quan — chuẩn bị đầy đủ cho trận lớn hai tháng sau.')])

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
try:
    from _danh import danh; danh(S)  # cảnh đánh: sóng băng khối Nổ (phim-canh-danh)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-55', tieu_de='Tiên Nghịch — Tập 55: Liễu Mi', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
