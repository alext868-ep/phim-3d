# Sinh shot Tập 48 "Lô đỉnh" (Chương 96 – đầu 97) theo kich-ban/tap-48.md. Chạy: python shot/tap-48/_viet.py
# Bối cảnh: 'hang-thi-am' (nam-cot: hang năm cột — Dạ Tự Tại phải, VL trái; duong: đường hang; sau: hang sâu nhất — giường đá đen (0,·,−1), mặt giường y 0.55) · minh hoạ: ban-do / mong-canh / phe-tich / cho-huyen (lọc tranh cổ).
# La Sát = bóng xám mờ tách khỏi thân Dạ Tự Tại (hac-y-nhan nhuộm xám + khói), bay phải; A Ngốc đứng trái.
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
def ls(at, text, **k): return noi('ls', 'ls', at, text, **k)
def mn(at, text, **k): return noi('mn', 'mn', at, text, **k)
VLA, QN, DTT, MN, DT = 'vuong-lam-27t-ao-den', 'lam-phu-quai-nhan', 'da-tu-tai', 'moc-nhung', 'de-tu-thi-am'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
BUA = [['bua-vang', 'upperChest', dict(pos=[(i - 4) * 0.045, 0.05 - abs(i - 4) * 0.02, 0.13])] for i in range(9)]
QUAN = [['quan-tai-nho', 'spine', dict(pos=[0, 0.1, -0.55])]]
MH = dict(loc='sepia(0.55) brightness(0.9) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)
DOMAU = dict(loc='sepia(0.5) hue-rotate(-25deg) saturate(1.4) brightness(0.8) contrast(1.15)', fade_vao=0.3, fade_ra=0.3)   # minh hoạ bí mật: đỏ sẫm
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
H5 = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='nam-cot'), **bc))
HD = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='duong'), **bc))
HS = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='sau'), **bc))
CG = [2, -1]; CGC = 3.2
VLc = [CG[0] - 1.0, CG[1] + 0.2]       # VL trên cột giữa (tập 47)
DT_V = [CG[0] + 0.6, CG[1] - 0.1]     # Dạ Tự Tại đứng trên cột, phải
QN5 = [-3.0, 0.0]
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd) or [dung(VLc, 90, cao=CGC)], cam=CHAU_CO), **k)
QNd = lambda *hd, **k: dict(dict(ma=QN, hd=list(hd) or [dung(QN5, 60)], cam=BUA), **k)
DTd = lambda *hd, **k: dict(dict(ma=DTT, hd=list(hd) or [dung(DT_V, -90, 'sau', cao=CGC)]), **k)
MNd = lambda *hd, **k: dict(dict(ma=MN, hd=list(hd)), **k)
HAI = lambda **k: dict(dict(vl=VLd(nhin=[[0, 'nv:dt']]), dt=DTd(nhin=[[0, 'nv:vl']]), qn=QNd()), **k)
MANG = [dict(loai='man-sang', vi=[CG[0] + 0.2, CGC, CG[1]], r=2.2, tu=-3, mau=0x80a8c8)]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **H5(toi=-3), nv=dict(bong=dict(ma=DTT, hd=[dung([CG[0], CG[1] - 0.4], -90, 'sau', cao=CGC + 0.9)], mau=[0.2, 0.5, 0.42])), may=[dict(t=0, vi=[-5, 3.6, 5], nhin=[2, 3.6, -1], fov=58)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm nói mình là đệ tử Ngô Vũ, vào được Thi Âm Tông. Thuỷ tổ Dạ Tự Tại hiện thân.')])
shot('s02', dai=2.6, **HS(), may=[dict(t=0, vi=[0, 1.6, 4], nhin=[0, 0.8, -1], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 48: Lô đỉnh', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — DẠ TỰ TẠI
BONG = lambda **k: dict(dict(ma=DTT, hd=[dung(DT_V, -90, 'sau', cao=CGC)], mau=[0.2, 0.5, 0.42]), **k)
MNq = lambda: MNd(dict(hd='quy', vi=[CG[0] - 0.2, CG[1] + 1.4], huong=-120, cao=CGC, lay=0.4))
shot('s03', dai=4.0, **H5(toi=-3), nv=dict(dt=BONG(), vl=VLd(), mn=MNq(), qn=QNd()), may=[dict(t=0, vi=[-5, 3.6, 5], nhin=[2, 3.6, -1], fov=58)], hk=dict(va=[[0.3, 0.15]], rung=[[0.3, 0.4]]), am=dict(sfx=[['gio-manh', 0.2, 0.6, 3], ['trong', 0.4, 0.5]]))
shot('s04', dai=3.0, **H5(toi=-3), nv=dict(dt=BONG(), vl=VLd(dung(VLc, 90, 'chap', cao=CGC), tt(VLc, 90, t0=0.2, cao=CGC, spine=[0.25, 0, 0], handR=[-0.05, 1.2, 0.3], handL=[0.05, 1.2, 0.3], fingR='om', fingL='om')), mn=MNq()), may=[cam(bo='nguc', goc=-30, xa=1.4, fov=34)], thoai=[vl4(0.4, 'Bái kiến Dạ tiền bối.', to=0.9)])
shot('s05', dai=5.0, **H5(toi=-3), hu=[dict(loai='khoi', vi=[DT_V[0], CGC + 0.8, DT_V[1]], cao=2, n=14, co=0.3, a=0.5, mau=[0.1, 0.35, 0.28], den=2.6)], nv=dict(dt=DTd(), vl=VLd(), mn=MNq()), cham=[[0.6, 3.6, 0.5]], may=[dict(cam('dt', goc=-30, xa=1.0, fov=30), den=dict(fov=27))], chu=[dict(text='Dạ Tự Tại — thuỷ tổ Thi Âm Tông', kieu='goc', tu=2.0, den=4.6)])
shot('s06', dai=3.0, **H5(), nv=HAI(mn=MNd(dict(hd='quy', vi=[CG[0] - 0.2, CG[1] + 1.4], huong=-120, cao=CGC), dung([CG[0] - 0.2, CG[1] + 1.4], -120, cao=CGC, t0=1.0), bay([[1.3, CG[0] - 0.2, CGC, CG[1] + 1.4], [3.0, -6, 1.2, -7]], t0=1.3, lech=-120))),
     may=[dict(t=0, vi=[-3, 4.2, 4], nhin=[1.5, 3.6, -0.6], fov=52)], thoai=[dtt(0.2, 'Mộc Nhũng — ngươi lui ra trước.')])
shot('s07', dai=4.0, **H5(), hu=[dict(loai='man-sang', vi=[CG[0] + 0.2, CGC, CG[1]], r=2.2, tu=0.8, mau=0x80a8c8)], nv=HAI(dt=DTd(dung(DT_V, -90, 'sau', cao=CGC), tt(DT_V, -90, t0=0.5, cao=CGC, handR=[-0.5, 1.3, 0.3], fingR='palm'), dung(DT_V, -90, 'sau', cao=CGC, t0=1.8))), cham=[[0.6, 3.0, 0.5]],
     may=[dict(t=0, vi=[-4, 4.6, 4.5], nhin=[1.5, 3.8, -0.6], fov=56)])
shot('s08', dai=7.0, **H5(), hu=MANG, nv=HAI(dt=DTd(bieucam_co=dict(sad=0.3))), may=[cam('dt', goc=-30, xa=0.9, fov=30)],
     thoai=[dtt(0.3, 'Vương Lâm — ngươi không phải đệ tử Thi Âm Tông ta, không cần câu nệ. Sư đệ Ngô Vũ của ta — ắt là gặp phiền phức rồi. Vương Lâm — nơi này không có người thứ ba, ngươi cứ nói đi.')])
shot('s09', dai=5.0, **H5(), hu=MANG, nv=HAI(vl=VLd(khong_chop=True, bieucam_co=dict(angry=0.2))), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[nghi(0.3, 'Chuyện "đệ tử Ngô Vũ" — căn bản không thể qua mắt một cao thủ Nguyên Anh như Dạ Tự Tại. Chi bằng — nói thật.')])
HOI = lambda: [dict(loai='loe-diem', vi=[CG[0], CGC + 1.5, CG[1]], tu=0.2 + i * 0.8, mau=m, co=0.5) for i, m in enumerate(['lam2', 'lam', 'vang', 'tim', 'vang2', 'trang'])]
shot('s10', dai=5.0, **H5(), hu=MANG + HOI(), nv=HAI(vl=VLd(dung(VLc, 90, cao=CGC), tt(VLc, 90, t0=0.6, cao=CGC, handR=[-0.3, 1.2, 0.4], fingR='palm'), dung(VLc, 90, cao=CGC, t0=2.4), tt(VLc, 90, t0=3.4, cao=CGC, handL=[0.3, 1.2, 0.4], fingL='palm'))),
     may=[dict(t=0, vi=[CG[0] - 0.3, CGC + 1.6, CG[1] + 2.6], nhin=[CG[0] - 0.2, CGC + 1.2, CG[1]], fov=46)], thoai=[dan(0.4, 'Vương Lâm kể hết những gì thấy, nghe trong phế tích rừng già.')])
DT_NHAM = lambda **k: DTd(bieucam_co=dict(blink=1, sad=0.3), **k)
shot('s11', dai=9.0, **H5(), hu=MANG, nv=HAI(dt=DT_NHAM()), may=[cam('dt', goc=-20, xa=0.7, fov=28)],
     thoai=[noi('dtt2', 'dt', 0.3, 'Vương Lâm nói hẳn là thật. Sư đệ trước khi đi từng nói thi khôi sắp thăng cấp; lời vừa rồi cũng hợp tính sư đệ. Thi khôi phản chủ… haizz. Sư đệ à — thi khôi phản chủ đâu dễ dàng như ngươi nói? Thi khôi ấy — ngay ta cũng không có cách nào thắng. Ngươi để Vương Lâm này đưa tin — e là còn thâm ý khác……', nghi=True)])
shot('s12', dai=5.0, **H5(), hu=MANG + [dict(loai='than-thuc', vi=[VLc[0], CGC + 1.3, VLc[1]], r=2, tu=0.3)], nv=HAI(dt=DTd(nhin=[[0, 'nv:vl']], bieucam=[[1.0, dict(surprised=0.4)], [3.0, dict(happy=0.4)]])), may=[cam('dt', goc=-40, xa=0.75, fov=28)],
     thoai=[noi('dtt2', 'dt', 0.6, 'Ồ… Công pháp thằng Vương Lâm này tu — rất giống Thi Âm Tông ta; cùng là thuộc tính âm hàn…… Hiểu rồi. Sư đệ vừa cầu cứu — vừa chiêu mộ cho tông một đệ tử.', nghi=True)])
shot('s13', dai=5.0, **H5(), hu=MANG + [dict(loai='than-thuc', vi=[QN5[0], 1.2, QN5[1]], r=2, tu=0.3)], nv=HAI(dt=DTd(nhin=[[0, 'nv:qn']], bieucam_co=dict(happy=0.3))), may=[dict(t=0, vi=[DT_V[0] + 0.6, CGC + 1.8, DT_V[1] - 0.8], nhin=[QN5[0], 1.2, QN5[1]], fov=44)],
     thoai=[noi('dtt2', 'dt', 0.6, 'Thể chất của A Ngốc này — trời sinh hợp tu công pháp Thi Âm Tông.', nghi=True)])
# ĐOẠN C — NHẬP TÔNG
shot('s14', dai=3.0, **H5(), hu=MANG, nv=HAI(), may=[cam('dt', goc=-30, xa=0.9, fov=30)], thoai=[dtt(0.2, 'Vương Lâm — đây là A Ngốc đã bầu bạn với sư đệ ta mấy năm nay phải không?')])
shot('s15', dai=6.0, **H5(), hu=MANG, nv=HAI(dt=DTd(bieucam_co=dict(angry=0.2))), may=[cam('dt', bo='nguc', goc=-25, xa=1.3, fov=32)], thoai=[dtt(0.3, 'Vương Lâm — ta xem linh lực trong người ngươi thiên về hàn, với Thi Âm Tông ta có thể nói cùng nguồn. Tu ở đây — ắt làm ít được nhiều. Ngươi có muốn trở thành đệ tử Thi Âm Tông ta không?')])
shot('s16', dai=3.0, **H5(), hu=MANG, nv=HAI(vl=VLd(dung(VLc, 90, 'chap', cao=CGC), tt(VLc, 90, t0=0.3, cao=CGC, spine=[0.3, 0, 0], handR=[-0.05, 1.2, 0.3], handL=[0.05, 1.2, 0.3], fingR='om', fingL='om'))), may=[cam(goc=-30, xa=0.8, fov=28)], thoai=[vl4(0.5, 'Đệ tử nguyện ý.')])
shot('s17', dai=5.0, **H5(), hu=MANG, nv=HAI(dt=DTd(tt(DT_V, -90, cao=CGC, head=[0.25, 0, 0]), dung(DT_V, -90, 'sau', cao=CGC, t0=0.5))), may=[cam('dt', goc=-35, xa=0.9, fov=30)], chu=[dict(text='đệ tử đời thứ hai', kieu='goc', tu=2.6, den=4.6)],
     thoai=[dtt(0.6, 'Thôi được — ngươi đã có duyên gặp sư đệ Ngô Vũ, thì làm đệ tử của hắn thật đi. Từ nay về sau — ngươi là đệ tử đời thứ hai của Thi Âm Tông.')])
shot('s18', dai=5.0, **H5(), hu=MANG, nv=HAI(dt=DTd(tt(DT_V, -90, cao=CGC, handR=[-0.2, 1.3, 0.6], fingR='chi'), dung(DT_V, -90, 'sau', cao=CGC, t0=1.6), nhin=[[0, 'nv:qn'], [1.6, 'nv:vl']], bieucam=[[2.0, dict(happy=0.5)]]), vl=VLd(bieucam=[[1.4, dict(sad=0.3)]])), may=[dict(t=0, vi=[-3.5, 4.6, 3.5], nhin=[1.2, 3.8, -0.6], fov=54)],
     thoai=[dtt(0.3, 'A Ngốc — ta dẫn đi.'), dtt(None, 'A Ngốc với sư đệ ta tình cảm sâu nặng — ta sẽ không hại nó. Ta sẽ đích thân nhận nó làm đệ tử.')])
NG_LT = dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.5, DT_V[0] - 0.2, CGC + 1.3, DT_V[1]], [1.2, VLc[0] + 0.3, CGC + 1.2, VLc[1] + 0.1]], co=1.0, mau=[0.15, 0.3, 0.75], den=1.2)
shot('s19', dai=4.0, **H5(), hu=MANG + [NG_LT, dict(loai='loe-diem', vi=[QN5[0], 1.2, QN5[1]], tu=1.6, mau='lam2', co=0.6)], nv=dict(vl=VLd(tt(VLc, 90, t0=1.1, cao=CGC, handR=[-0.05, 1.2, 0.35], fingR='cam'), cam=CHAU_CO + [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03], tu=1.2)]]),
     dt=DTd(dung(DT_V, -90, 'sau', cao=CGC), tt(DT_V, -90, t0=0.3, cao=CGC, handR=[-0.3, 1.3, 0.5], fingR='palm'), bay([[1.2, DT_V[0], CGC, DT_V[1]], [1.6, QN5[0] + 0.6, 0, QN5[1]]], t0=1.2), dict(hd='dung', vi=[200, 200], huong=0, t0=1.8)),
     qn=QNd(dung(QN5, 60), dict(hd='dung', vi=[200, 200], huong=0, t0=1.8), bieucam=[[1.4, dict(surprised=1, aa=1)]])), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[-5, 4, 5], nhin=[0, 2.6, -0.5], fov=60)], hk=dict(va=[[1.6, 0.15]]),
     thoai=[noi('qn', 'qn', 1.5, 'Oa! Oa… a!', to=1.2)])
VL_NG = lambda **k: VLd(tt(VLc, 90, cao=CGC, handR=[-0.05, 1.2, 0.35], fingR='cam', head=[0.35, 0, 0]), cam=CHAU_CO + [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])]], **k)
shot('s20', dai=5.0, **H5(), nv=dict(vl=VL_NG(bieucam=[[1.6, dict(surprised=0.3, happy=0.2)]])), may=[cam(bo='tayP', goc=-30, xa=0.6, fov=30)],
     thoai=[dan(0.3, 'Trong ngọc giản chỉ có vài pháp thuật đơn giản — về công pháp tu luyện của Thi Âm Tông, nửa chữ cũng không có.'), nghi(None, 'Là người ta chưa yên tâm về ta.')])
# ĐOẠN D — SƯ TỔ
MN2 = [VLc[0] + 1.4, VLc[1] + 0.4]
shot('s21', dai=4.0, **H5(), nv=dict(vl=VL_NG(), mn=MNd(bay([[0, -6, 1.2, -7], [1.2, MN2[0], CGC, MN2[1]]], lech=-120), dung(MN2, -100, cao=CGC, t0=1.2), dict(hd='quy', vi=[MN2[0] + 0.3, MN2[1]], huong=-100, cao=CGC, t0=2.2, lay=2.6), bieucam=[[1.8, dict(surprised=0.8)]])),
     may=[dict(t=0, vi=[-3, 4.6, 3.6], nhin=[1.2, 3.8, -0.6], fov=54)], thoai=[mn(2.6, 'Đệ tử Mộc Nhũng — bái kiến sư tổ.')])
MNQ = lambda **k: MNd(dict(hd='quy', vi=[MN2[0] + 0.3, MN2[1]], huong=-100, cao=CGC), **k)
MN_DUNG = lambda *hd, **k: MNd(*(hd or [dung([MN2[0] + 0.3, MN2[1]], -100, cao=CGC)]), **k)
shot('s22', dai=3.0, **H5(), nv=dict(vl=VL_NG(bieucam_co=dict(happy=0.4)), mn=MNQ()), may=[cam(goc=-30, xa=0.75, fov=28)], thoai=[vl4(0.4, 'Mộc huynh đừng thế. Màu của ngọc giản này — có ý nghĩa gì sao?')])
NG_LN = [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])]]
shot('s23', dai=8.0, **H5(), nv=dict(vl=VLd(), mn=MN_DUNG(dung([MN2[0] + 0.3, MN2[1]], -100, cao=CGC), tt([MN2[0] + 0.3, MN2[1]], -100, t0=1.2, cao=CGC, handR=[-0.1, 1.25, 0.35], fingR='cam'), cam=NG_LN, bieucam_co=dict(happy=0.3, sad=0.3))), may=[cam('mn', goc=-30, xa=0.9, fov=30)],
     chu=[dict(text='Xanh — thuỷ tổ · Lam thẫm — sư tổ · Lam nhạt — trưởng lão · Trắng — đệ tử', kieu='goc', tu=4.0, den=7.6)],
     thoai=[mn(0.3, 'Sư tổ — lúc nãy ngài chưa có ngọc giản, ta với ngài xưng ngang vai không sao. Giờ ngài có rồi — môn quy Thi Âm Tông nghiêm ngặt, ta sao dám gọi Vương huynh nữa…… Ngài xem màu ngọc giản của ta — ngọc giản là bằng chứng thân phận duy nhất của Thi Âm Tông: thuỷ tổ màu xanh, sư tổ lam thẫm, trưởng lão lam nhạt; còn lại đệ tử — đều màu trắng.')])
NG4 = [dict(loai='qua-cau', vi=[-0.75 + i * 0.5, 1.5, 0], r=0.12, mau=m, hinh='thoi') for i, m in enumerate([[0.3, 0.9, 0.5], [0.15, 0.3, 0.8], [0.5, 0.75, 1.0], [0.95, 0.95, 0.95]])]
shot('s23b', dai=1.6, boicanh='mong-canh', gio='dem', bc={}, hu=NG4, nv={}, may=[dict(t=0, vi=[0, 1.5, 2.2], nhin=[0, 1.5, 0], fov=44)], hk=MH)
CAU_X = [CG[0] + 4.5 * math.cos(0.5), 3.7, CG[1] + 4.5 * math.sin(0.5)]
KHOI_X = [dict(loai='phun-khi', tu_vi=[CG[0] + 4.5 * math.cos(i / 4 * 6.283 + 0.5), 3.7, CG[1] + 4.5 * math.sin(i / 4 * 6.283 + 0.5)], den_vi=[CG[0] + 0.5, CGC + 2.2, CG[1] + 0.6], tu=0.5, den=2.0, mau=[0.3, 0.9, 0.6], day=0.02) for i in range(4)]
shot('s24', dai=4.0, **H5(), hu=KHOI_X + [dict(loai='hat-linh', tam=[CG[0] + 0.5, CGC + 2.2, CG[1] + 0.6], r=0.3, cao=0.3, n=30, mau='luc', tu=1.8)], nv=dict(vl=VLd(), mn=MN_DUNG()), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[-5, 3.8, 5], nhin=[2, 3.6, -1], fov=58)], hk=dict(va=[[0.4, 0.08]]))
TRAN_MN = [MN2[0] + 0.3, CGC + 1.65, MN2[1]]
shot('s25', dai=4.0, **H5(), hu=[dict(loai='phun-khi', tu_vi=[CG[0] + 0.5, CGC + 2.2, CG[1] + 0.6], den_vi=TRAN_MN, tu=0.8, den=2.0, mau=[0.3, 0.9, 0.6], day=0.025), dict(loai='hat-linh', tam=TRAN_MN, r=0.15, cao=0.15, n=20, mau='luc', tu=2.0)],
     nv=dict(mn=MN_DUNG(dung([MN2[0] + 0.3, MN2[1]], -100, cao=CGC), tt([MN2[0] + 0.3, MN2[1]], -100, t0=0.3, cao=CGC, handR=[-0.1, 1.35, 0.3], fingR='chi'))), cham=[[0.6, 3.0, 0.5]], may=[cam('mn', goc=-35, xa=0.75, fov=28)], thoai=[mn(0.5, 'Thu.', to=0.9)])
shot('s26', dai=4.0, **H5(), nv=dict(mn=MN_DUNG(bieucam=[[0, dict(blink=1)], [1.2, dict(blink=0, happy=0.6)]]), vl=VLd(bieucam=[[2.4, dict(happy=0.4)]])), may=[cam('mn', goc=-30, xa=0.9, fov=30)],
     thoai=[mn(1.3, 'Sư tổ — vừa rồi thuỷ tổ truyền tin, đã xếp cho ngài một gian tu luyện thất. Giờ ta dẫn ngài tới nhé?')])
# ĐOẠN E — CHẾ ĐỘ
shot('s27', dai=4.0, **HD(), nv=dict(mn=MNd(bay([[0, 0, 0.4, 0], [4, 12, 0.4, 0]], lech=90)), vl=VLd(bay([[0, -1.6, 0.4, 0.3], [4, 10.4, 0.4, 0.3]], lech=90))), may=[dict(t=0, vi=[-1, 1.5, 1.6], nhin=dict(nv='mn', bo='nguc'), fov=52, den=dict(vi=[9, 1.5, 1.6]))],
     thoai=[dan(0.3, 'Dọc đường, Mộc Nhũng giới thiệu sơ về Thi Âm Tông — cộng với những lời của thanh niên ở trận pháp — Vương Lâm đã hiểu được kha khá.')])
PHONG = lambda x: dict(ma=DT, hd=[dict(hd='toa-thien', vi=[x, 0], huong=180)], cam=QUAN, bieucam_co=dict(blink=1))
shot('s28', dai=6.0, **HD(), nv={f'd{i}': PHONG(i * 2.5) for i in range(5)}, may=[dict(t=0, vi=[-2, 1.2, 1.6], nhin=[5, 0.8, -0.3], fov=50)], hk=MH,
     thoai=[dan(0.3, 'Thi Âm Tông — một trong bốn tông ma đạo; đệ tử hơn nghìn người, đều sống dưới lòng đất, mỗi người có tu luyện thất riêng; trừ vài đệ tử phải ra ngoài mua sắm — phần lớn đều chuyên tâm tu luyện.')])
shot('s29a', dai=2.4, boicanh='mong-canh', gio='dem', bc={}, hu=[dict(loai='hat-linh', tam=[0, 1.5, 0], r=1.6, cao=2.4, n=120, mau='do'), dict(loai='quang-do', vi=[0, 1.2, 0], r=2.4, tu=0, mau=[1, 0.3, 0.1])],
     nv=dict(a=dict(ma='hac-y-nhan', hd=[dung([0, 0], 0, 'sau')])), may=[dict(t=0, vi=[0, 1.6, 4], nhin=[0, 1.4, 0], fov=46)], hk=MH, chu=[dict(text='Thiên Đạo Môn', kieu='goc', tu=0.2, den=2.2)],
     thoai=[dan(0.2, 'Nói Thi Âm Tông là ma đạo — kỳ thật không hẳn hợp. So với Thiên Đạo Môn ma diễm ngút trời, Hợp Hoan Tông âm tà, Vô Phong Cốc sát khí tung hoành — Thi Âm Tông tuy có thi khôi theo bên mình, nhưng phần nhiều lại là những kẻ cuồng tu luyện.')])
shot('s29b', dai=2.0, boicanh='mong-canh', gio='dem', bc={}, hu=[dict(loai='hat-linh', tam=[0, 1.2, 0], r=1.6, cao=2, n=100, mau='do2'), dict(loai='khoi', vi=[0, 0.5, 0], cao=2, n=14, co=0.6, a=0.4, mau=[0.8, 0.4, 0.5])],
     nv=dict(a=dict(ma='dan-lang', hd=[dung([0, 0], 20)], mau=[0.7, 0.3, 0.45])), may=[dict(t=0, vi=[0, 1.6, 4], nhin=[0, 1.4, 0], fov=46)], hk=MH, chu=[dict(text='Hợp Hoan Tông', kieu='goc', tu=0.2, den=1.8)])
shot('s29c', dai=2.0, boicanh='mong-canh', gio='dem', bc={}, hu=[dict(loai='kiem-khi', a=[-2, 1.6, 0], b=[2, 1.0, 0], tu=0.2, mau='trang'), dict(loai='kiem-khi', a=[2, 2.0, 0], b=[-2, 1.2, 0.2], tu=0.8, mau='do')],
     nv=dict(a=dict(ma='hac-y-nhan', hd=[dung([0, 0], 0)])), may=[dict(t=0, vi=[0, 1.6, 4], nhin=[0, 1.4, 0], fov=46)], hk=MH, chu=[dict(text='Vô Phong Cốc', kieu='goc', tu=0.2, den=1.8)])
CHE_DO = [dict(loai='loe-diem', vi=[-2.4 + i * 2.4, 2.6, -1], tu=0.6 + i * 1.2, mau='vang', co=0.4) for i in range(3)]
shot('s30', dai=8.0, boicanh='phe-tich', gio='dem', bc=dict(han=0.8, quan_tai=dict(vi=[0, -1], mo=-3)), hu=CHE_DO, nv=dict(dict(bi=dict(ma=DT, hd=[dict(hd='nam-ngat', vi=[0, 0.8], huong=90)], bieucam_co=dict(sad=1))), **{f'x{i}': dict(ma=DT, hd=[dung([-3 + i * 1.2, 3.2], 180)], cam=QUAN, bieucam_co=dict(sad=0.6, surprised=0.3)) for i in range(6)}),
     may=[dict(t=0, vi=[0.6, 5.2, 7.6], nhin=[0, 0.5, 0], fov=54)], hk=DOMAU, chu=[dict(text=x, kieu='goc', tu=0.6 + i * 1.2, den=1.7 + i * 1.2) for i, x in enumerate(['10 năm → tầng 10', '30 năm → Trúc Cơ', '100 năm → Kết Đan'])],
     thoai=[dan(0.3, 'Vì sao ai cũng tu luyện điên cuồng? Vì một loạt chế độ tàn khốc: mười năm chưa tới Ngưng Khí tầng mười; ba mươi năm chưa tới Trúc Cơ; trăm năm chưa tới Kết Đan — đều sẽ bị luyện thành thi khôi. Chế độ máu tanh ấy như một ngọn roi quất lên mọi đệ tử. Mỗi năm đều có vài người bị luyện — lúc luyện, mọi đệ tử phải tới xem lễ, lấy làm răn.')])
shot('s31', dai=5.0, boicanh='cho-huyen', gio='dem', bc={}, nv=dict(a=dict(ma=DT, hd=[di([-3, 1], [-0.6, 0.4], 0, 2.4), dung([-0.6, 0.4], 90, t0=2.4)], cam=QUAN), b=dict(ma='dan-lang', hd=[dung([0.6, 0.4], -90)], co=0.8, bieucam=[[2.6, dict(surprised=0.8)]])),
     may=[dict(t=0, vi=[0, 1.5, 4.2], nhin=[0, 1.0, 0.4], fov=48)], hk=MH, thoai=[dan(0.3, 'Cũng mỗi năm — có vài đệ tử được phái ra ngoài tìm phàm nhân căn cốt tốt; dùng mọi cách, bắt bằng được về tông — bù số đệ tử đã mất.')])
HON = [dict(loai='phun-khi', tu_vi=[0, 1.55, 0.6], den_vi=[0.6, 1.2, 0.2], tu=1.0, den=2.6, mau=[1, 1, 1], day=0.015), dict(loai='qua-cau', vi=[0.6, 1.2, 0.2], r=0.06, mau=[0.9, 0.95, 1], hinh='thoi', tu=2.4)]
shot('s32', dai=7.0, **HD(), hu=HON + [dict(loai='qua-cau', vi=[3.5 + i * 0.5, 0.6 + i * 0.35, -0.6], r=0.08, mau=m, hinh='thoi', tu=3.6) for i, m in enumerate([[0.95, 0.95, 0.95], [0.5, 0.75, 1.0], [0.15, 0.3, 0.8], [0.3, 0.9, 0.5]])],
     nv=dict(a=dict(ma=DT, hd=[dict(hd='quy', vi=[0, 0.6], huong=180)], bieucam_co=dict(sad=0.7, blink=0.6))), may=[dict(t=0, vi=[1.6, 1.4, 2.8], nhin=[1.2, 1.1, 0], fov=52)], hk=MH,
     thoai=[dan(0.3, 'Không phải không có đệ tử muốn phản kháng — nhưng mọi đệ tử trước khi nhập môn đều bị rút một tia hồn phách phong trong ngọc giản. Ngọc giản xanh của thuỷ tổ khống chế được mọi đệ tử môn hạ; ngọc giản lam thẫm của sư tổ cũng vậy; rồi tới ngọc giản lam nhạt của trưởng lão — khống chế tầng tầng lớp lớp — không ai dám phản.')])
shot('s33', dai=6.0, **HD(), nv=dict(mn=MNd(dung([2, 0], -100), nhin=[[0.6, [4, 1.6, 2]], [1.6, 'nv:vl']], bieucam_co=dict(sad=0.3, surprised=0.3)), vl=VLd(dung([0.2, 0.3], 80))), may=[cam('mn', goc=-30, xa=0.8, fov=30)],
     thoai=[dan(0.3, 'Mộc Nhũng còn ám chỉ: Thi Âm Tông là một môn phái khổng lồ — Triệu quốc chỉ là một nhánh. Lão từng thấy sứ giả Thi Âm Tông nước cấp năm tới tuần tra — nô bộc của sứ giả ấy, đều có tu vi Nguyên Anh.')])
shot('s34', dai=4.6, **HD(), nv=dict(vl=VLd(tt([0.2, 0.3], 80, handR=[0.05, 1.0, 0.15], fingR='cam'), khong_chop=True, bieucam_co=dict(angry=0.4, surprised=0.3))), may=[cam(goc=-30, xa=0.7, fov=26)],
     thoai=[nghi(0.3, 'Vậy tại sao lúc nãy Dạ Tự Tại đưa ngọc giản cho ta — lại không rút một tia hồn phách của ta phong vào?')])
# ĐOẠN F — LA SÁT (hang sâu nhất)
GIUONG = [0, -1]; GC = 0.55
QN_S = [-1.6, 0.2]
DTg = lambda *hd, **k: dict(dict(ma=DTT, hd=list(hd) or [dict(hd='toa-thien', vi=GIUONG, huong=0, cao=GC)]), **k)
QN_DO = lambda **k: dict(dict(ma=QN, hd=[dung(QN_S, 30)], cam=BUA, bieucam_co=dict(blink=0.6, relaxed=0.6)), **k)
LS_V = [1.4, 0.2]; LS_C = 0.6
LSd = lambda *hd, **k: dict(dict(ma='hac-y-nhan', hd=list(hd) or [dung(LS_V, -60, 'sau', cao=LS_C)], mau=[0.42, 0.42, 0.46], hon=[0.62, 0.62, 0.68], hon_mo=0.5), **k)  # bóng xám mờ không rõ mặt
KHOI_LS = lambda tu=0: dict(loai='khoi', vi=[LS_V[0], LS_C + 0.9, LS_V[1]], cao=1.8, n=16, co=0.35, a=0.45, mau=[0.35, 0.35, 0.4], tu=tu)
shot('s35', dai=4.0, **HS(), nv=dict(dt=DTg(dung([0, 1.2], 180), bieucam_co=dict(sad=0.3)), qn=QN_DO()), may=[dict(t=0, vi=[0, 1.8, 5], nhin=[0, 0.9, -0.5], fov=50, den=dict(vi=[0, 1.6, 4.0]))],
     thoai=[dan(0.4, 'Cùng một câu hỏi ấy — khi Dạ Tự Tại về tới hang sâu nhất dưới lòng đất — vang lên từ trong chính người lão.')])
S[-1]['nv']['dt']['hd'] = [dung([0, 1.2], 180)]
shot('s36', dai=4.0, **HS(), nv=dict(dt=DTd(dung([0, 1.2], 180), bieucam_co=dict(angry=0.3))), may=[cam('dt', goc=20, xa=0.75, fov=28)], thoai=[ls(0.4, 'Sao ngươi không rút hồn nó phong vào ngọc giản?', vong=True)])
shot('s37', dai=4.0, **HS(), hu=[dict(loai='loe-diem', vi=[QN_S[0], 1.95, QN_S[1]], tu=0.6, mau='lam2', co=0.2)], nv=dict(dt=DTd(dung([0, 1.2], 180), di([0, 1.2], [QN_S[0] + 0.6, QN_S[1] + 0.2], 0.2, 0.6), tt([QN_S[0] + 0.6, QN_S[1] + 0.2], -100, t0=0.6, handR=[-0.05, 1.9, 0.3], fingR='palm'), di([QN_S[0] + 0.6, QN_S[1] + 0.2], [0, -0.2], 1.4, 2.4), dict(hd='toa-thien', vi=GIUONG, huong=0, cao=GC, t0=2.6)),
     qn=QN_DO(bieucam=[[0.6, dict(blink=0.8, relaxed=0.8)]])), cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[0.4, 1.6, 3.6], nhin=[-0.6, 0.9, -0.2], fov=52)])
TACH = [dict(loai='khoi', vi=[0, GC + 0.9, -1], cao=1.4, n=16, co=0.3, a=0.5, mau=[0.4, 0.4, 0.45], tu=1.0), dict(loai='loe-diem', vi=[0, GC + 1.35, -0.85], tu=0.6, mau='trang', co=0.15)]
shot('s38', dai=5.0, **HS(), hu=TACH, nv=dict(dt=DTg(dict(hd='toa-thien', vi=GIUONG, huong=0, cao=GC), dict(hd='toa-thien', vi=GIUONG, huong=0, cao=GC, t0=0.4, p=dict(handR=[-0.05, 1.55, 0.2], fingR='chi')), dict(hd='toa-thien', vi=GIUONG, huong=0, cao=GC, t0=1.8), bieucam=[[0.6, dict(angry=0.6, sad=0.6)]]),
     ls=LSd(bay([[1.2, 0, GC, -1], [3.6, LS_V[0], LS_C, LS_V[1]]], t0=1.2, lech=-60), dung(LS_V, -60, 'sau', cao=LS_C, t0=3.6)), qn=QN_DO()), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[0.2, 1.6, 2.6], nhin=[0.4, 1.3, -0.6], fov=52)], hk=dict(rung=[[0.6, 1.2]]))
HS3 = lambda **k: dict(dict(dt=DTg(), ls=LSd(), qn=QN_DO()), **k)
shot('s39', dai=4.0, **HS(), hu=[KHOI_LS()], nv=HS3(ls=LSd(dung(LS_V, -60, 'sau', cao=LS_C), bay([[0.8, LS_V[0], LS_C, LS_V[1]], [2.6, QN_S[0] + 0.8, 0.4, QN_S[1] + 0.5]], t0=0.8, lech=-100), dung([QN_S[0] + 0.8, QN_S[1] + 0.5], -110, cao=0.4, t0=2.6), nhin=[[2.6, 'nv:qn']])), may=[dict(t=0, vi=[-0.2, 1.7, 3.2], nhin=[-0.6, 1.2, 0], fov=50)])
LS_Q = [QN_S[0] + 0.8, QN_S[1] + 0.5]
ANH_HOA = [dict(loai='phun-khi', nv='dt', den_vi=[QN_S[0] + 0.3, 1.9, QN_S[1] + 0.3], tu=1.0, den=2.2, mau=[0.4, 0.6, 1.0], mau2=[0.8, 0.9, 1], day=0.06, xoan=0.6), dict(loai='va-cham', vi=[QN_S[0] + 0.3, 1.9, QN_S[1] + 0.3], tu=1.4, co=0.5, mau='lam')]
shot('s40', dai=3.6, **HS(), hu=ANH_HOA + [KHOI_LS()], nv=HS3(ls=LSd(dung(LS_Q, -110, cao=0.4), tt(LS_Q, -110, t0=0.4, cao=0.4, handL=[0.3, 1.5, 0.5], fingL='palm'), dict(hd='bi-day', vi=LS_Q, huong=-110, den=[LS_Q[0] + 1.2, LS_Q[1]], bay=0.4, t0=1.4, cao=0.4), dung([LS_Q[0] + 1.2, LS_Q[1]], -110, cao=0.4, t0=2.0)),
     dt=DTg(nhin=[[0, 'nv:ls']], bieucam=[[0.6, dict(angry=0.8)]])), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[0.4, 1.6, 3.2], nhin=[-0.6, 1.5, -0.2], fov=52)], hk=dict(va=[[1.4, 0.15]]))
LS_B = [LS_Q[0] + 1.2, LS_Q[1]]
HS4 = lambda **k: dict(dict(dt=DTg(nhin=[[0, 'nv:ls']]), ls=LSd(dung(LS_B, -40, 'sau', cao=0.4), nhin=[[0, 'nv:dt']]), qn=QN_DO()), **k)
CAN_DT = lambda goc=-25: dict(t=0, vi=dict(nv='dt', bo='dau', goc=goc, xa=0.7), nhin=dict(nv='dt', bo='dau', lech=[0, -0.04, 0]), fov=28)
CAN_LS = lambda goc=25: dict(t=0, vi=dict(nv='ls', bo='nguc', goc=goc, xa=1.6), nhin=dict(nv='ls', bo='nguc'), fov=34)
shot('s41', dai=3.6, **HS(), hu=[KHOI_LS()], nv=HS4(dt=DTg(nhin=[[0, 'nv:ls']], bieucam_co=dict(angry=0.8))), may=[CAN_DT()], chu=[dict(text='La Sát — thi khôi của Dạ Tự Tại', kieu='goc', tu=1.6, den=3.4)],
     thoai=[dtt(0.2, 'La Sát — A Ngốc là truyền nhân mà sư đệ ta ngầm chỉ định. Ngươi không được hại nó!', to=1.05)])
LS_KHOANH = lambda *extra: LSd(dung(LS_B, -40, 'sau', cao=0.4), tt(LS_B, -40, t0=0.6, cao=0.6, handR=[-0.15, 1.2, 0.2], handL=[0.15, 1.15, 0.22], fingR='om', fingL='om'), *extra)
shot('s42', dai=9.0, **HS(), hu=[dict(KHOI_LS(), vi=[LS_B[0], 1.3, LS_B[1]])], nv=HS4(ls=LS_KHOANH()), may=[CAN_LS()], chu=[dict(text='Lô đỉnh', kieu='goc', tu=1.6, den=3.6)],
     thoai=[ls(0.3, 'Kiệt kiệt kiệt… Dạ Tự Tại — ngươi với sư đệ ngươi chẳng qua chỉ là lô đỉnh của bọn ta. Năm xưa sư đệ ngươi chạy nhanh — đi trước khi Tử đại nhân sinh ra thần thức. Buồn cười là hắn còn cầu cứu ngươi — đó gọi là tự chui đầu vào lưới! Dạ Tự Tại — giờ đã biết chỗ hắn ở, ngươi còn không mau đi giúp Tử đại nhân nuốt Ngô Vũ?')])
shot('s43', dai=6.0, **HS(), nv=HS4(dt=DTg(nhin=[[0, 'nv:ls']], bieucam=[[0, dict(angry=0.7)], [1.0, dict(happy=0.3, angry=0.8)]])), may=[CAN_DT(-35)],
     thoai=[dtt(0.3, 'Trước khi ngươi nuốt trọn ta — đừng hòng bắt ta nghe lệnh. Cái gì mà Tử đại nhân — ta không đi giúp Ngô Vũ, cũng không đi giúp nó. Có nuốt được sư đệ ta hay không — xem bản lĩnh của nó.')])
shot('s44', dai=8.0, **HS(), hu=[dict(KHOI_LS(), vi=[LS_B[0], 1.3, LS_B[1]])], nv=HS4(ls=LS_KHOANH()), may=[CAN_LS(-20)], chu=[dict(text='Thần thức thể', kieu='goc', tu=2.4, den=4.6)],
     thoai=[ls(0.3, 'Hắc hắc… Ngươi không muốn — ta cũng không ép. Nhưng lô thần thức thể tiếp theo bên tông quốc cấp năm đã chuẩn bị xong — lần này mười người. Ngươi phải chọn lô đỉnh cho kỹ. Nhớ lấy thân phận mình: ngươi chẳng qua chỉ là ngoại sự đệ tử của Thi Âm Tông ta mà thôi. Còn thằng A Ngốc này — ngươi định xử thế nào?')])
shot('s45', dai=7.0, **HS(), nv=HS4(dt=DTg(bieucam_co=dict(sad=0.6, blink=0.4))), may=[CAN_DT(15)],
     thoai=[dan(0.3, 'Bốn trăm năm trước, lão nhập Thi Âm Tông; nhờ thiên tư thông tuệ, dùng bốn trăm năm lên Nguyên Anh. Nhưng ngay lúc ấy — thi khôi lại sinh ra thần thức, bắt đầu nuốt lão. Quá trình ấy rất dài — và cũng chính vì thế, lão biết được một loạt bí mật của Thi Âm Tông.')])
shot('s45b', dai=2.0, boicanh='phe-tich', gio='dem', bc=dict(han=0.8, quan_tai=dict(vi=[0.8, -0.6], mo=-3)), hu=[dict(loai='khoi', vi=[0.5, 1.0, -0.2], cao=1.4, n=14, co=0.35, a=0.5, mau=[0.4, 0.4, 0.45], tu=0.4), dict(loai='loe-diem', vi=[1.0, 0.85, 0.3], tu=0.2, mau='do', co=0.08)],
     nv=dict(a=dict(ma=DTT, hd=[dict(hd='toa-thien', vi=[-0.6, 0], huong=90)], bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[-0.2, 1.4, 3], nhin=[0.2, 0.8, -0.2], fov=46)], hk=dict(loc='sepia(0.7) brightness(0.8)', fade_vao=0.3, fade_ra=0.3))
# ĐOẠN G — BÍ MẬT (minh hoạ đỏ sẫm)
THANG = [dict(loai='loe-diem', vi=[(j - i / 2) * 0.9, 3.6 - i * 0.8, -3], tu=0.4 + i * 0.5, mau='do', co=0.3) for i in range(5) for j in range(i + 1)]
shot('s46', dai=7.0, boicanh='mong-canh', gio='dem', bc={}, hu=THANG, nv={}, may=[dict(t=0, vi=[0, 2.2, 3.4], nhin=[0, 2.2, -3], fov=56, den=dict(vi=[0, 2.2, 4.2]))], hk=DOMAU, chu=[dict(text='Cấp 5 → 4 → 3 → 2 → 1', kieu='goc', tu=0.6, den=6.4)],
     thoai=[dan(0.3, 'Thi Âm Tông là một môn phái khổng lồ — theo Dạ Tự Tại biết, tầng cao nhất ở tu chân quốc cấp năm. Từ cấp năm trở xuống — như một hình thang — rải rác vô số nhánh. Nhánh nào cũng có chế độ nghiêm ngặt, ép đệ tử tu luyện điên cuồng, bất chấp tất cả — giống như nuôi gia súc. Đó là cảm giác đầu tiên dâng lên trong lòng Dạ Tự Tại, khi lão biết được sự thật.')])
LE = [dict(loai='phap-tran', vi=[0, 0.02, 0], co=2.4, mau='do', tu=0), dict(loai='phun-khi', tu_vi=[0, 12, -4], den_vi=[1.2, 1.5, -0.6], tu=2.6, den=4.6, mau=[1, 1, 1], day=0.02)]
shot('s47', dai=8.0, boicanh='phe-tich', gio='dem', bc=dict(han=0.6, quan_tai=dict(vi=[1.2, -0.6], mo=-3)), hu=LE, nv=dict(dict(a=dict(ma=DT, hd=[dict(hd='nam', vi=[-0.8, 0], huong=90, cao=0.05)], bieucam_co=dict(blink=1))), **{f'x{i}': dict(ma=DT, hd=[dung([math.cos(i * 0.6 + 2) * 4.2, math.sin(i * 0.6 + 2) * 4.2], round(math.degrees(math.atan2(-math.cos(i * 0.6 + 2), -math.sin(i * 0.6 + 2)))))]) for i in range(6)}),
     may=[dict(t=0, vi=[3.5, 3, 5], nhin=[0, 0.6, 0], fov=54)], hk=DOMAU,
     thoai=[dan(0.3, 'Gia súc lớn tới Kết Đan — là lúc tổ chức một lễ luyện thi khôi long trọng. Thần thức thể từ tông quốc cấp năm — chính lúc ấy, dưới vỏ bọc của nghi lễ, lặng lẽ chui vào thân thi khôi.')])
VUC = [dict(loai='va-cham', vi=[-2 + i, 2 + (i % 2), -2], tu=0.4 + i * 0.6, co=0.8, mau=['do', 'vang', 'tim'][i % 3]) for i in range(5)] + [dict(loai='qua-cau', duong=[[2.6 + i * 0.3, -2 + i, 2.2, -2], [6, 2.5, 0.8, 1.2]], r=0.06, mau=[1, 0.9, 0.6], tu=2.6 + i * 0.3) for i in range(4)]
shot('s48', dai=9.0, boicanh='mong-canh', gio='dem', bc={}, hu=VUC, nv={f'q{i}': dict(ma=DT, hd=[dict(hd='nam', vi=[2 + i * 0.7, 1.4], huong=90, cao=0.05)], bieucam_co=dict(blink=1)) for i in range(3)}, may=[dict(t=0, vi=[0, 2, 6], nhin=[0.5, 1.4, -0.5], fov=58)], hk=DOMAU,
     thoai=[dan(0.3, 'Nói trắng ra — Thi Âm Tông là môn phái cung cấp đoạt xá lớn nhất ở tu chân quốc cấp năm. Ở các nước cấp bốn trở lên, mỗi năm có mấy trận đại chiến — nhất là cuộc tranh đoạt vực ngoại tinh — chết chóc khó tránh. Mà tới Nguyên Anh trở lên, cẩn thận một chút thì vẫn giữ được nguyên anh chạy thoát. Thế là — Thi Âm Tông phát huy tác dụng: vô số tu sĩ mất nhục thân, hay chuẩn bị đoạt xá — mọi giao dịch dính tới nhục thân, đều diễn ra ở Thi Âm Tông.')])
BD = dict(boicanh='ban-do', gio='sang', bc=dict(diem=[['Cấp 5', 0.5, 0.2, 1.3], ['Cấp 4', 0.3, 0.42, 1.1], ['Cấp 4', 0.7, 0.42, 1.1], ['Triệu quốc — Hoàng Tuyền Đạo', 0.5, 0.72, 1.2]], tu=0.6, lau=4))
shot('s49', dai=8.0, **BD, nv={}, may=[dict(t=0, vi=[0, 1.4, 3.4], nhin=[0, 1.2, 0], fov=52)], hk=DOMAU, chu=[dict(text='Hoàng Tuyền Đạo', kieu='goc', tu=4.6, den=7.6)],
     thoai=[dan(0.3, 'Nhục thân Thi Âm Tông cung cấp — phần lớn tư chất bất phàm, lại từ nhỏ tu công pháp nâng cấp. Các phái cấp bốn, cấp năm giao thiệp với Thi Âm Tông — để đoạt xá nhanh hơn, đã ký một loạt điều ước: một điều là nộp công pháp cơ bản của phái mình; Thi Âm Tông lập riêng một nhánh tu công pháp ấy — thành bãi thịt riêng của phái đó. Thi Âm Tông Triệu quốc — tu công pháp của một tông ma đạo nước cấp năm, tên là Hoàng Tuyền Đạo.')])
shot('s50', dai=7.0, **HS(), nv=HS4(dt=DTg(bieucam_co=dict(sad=0.7, blink=0.5))), may=[CAN_DT(-10)],
     thoai=[dan(0.3, 'Dạ Tự Tại không phải chưa từng nghĩ tới phản kháng — nhưng càng biết nhiều, càng thấy mình nhỏ bé; so với nó, lão không có tư cách phản kháng. Huống chi — thi khôi một khi bắt đầu nuốt, trừ khi tu vi vượt xa thi khôi, không thể đảo ngược.')])
HAI_LOI = [dict(loai='qua-cau', duong=[[0.6, 0, 2, -2], [2.4, 0, 1.5, -1]], r=0.08, mau=[0.9, 0.95, 1]), dict(loai='loe-diem', vi=[-1.8, 2.8, -2.5], tu=3.0, mau='vang2', co=0.5), dict(loai='loe-diem', vi=[1.8, 1.2, -2.5], tu=3.4, mau='do', co=0.5)]
shot('s51', dai=9.0, boicanh='mong-canh', gio='dem', bc={}, hu=HAI_LOI, nv=dict(a=dict(ma=DT, hd=[dung([0, -1], 0)], bieucam=[[2.4, dict(surprised=0.5)]])), may=[dict(t=0, vi=[0, 1.8, 4.6], nhin=[0, 1.6, -1.5], fov=54)], hk=DOMAU,
     chu=[dict(text='Hoá Thần → trưởng lão cấp bốn, nghìn năm', kieu='goc', tu=3.0, den=6.0), dict(text='không → vực ngoại chiến trường', kieu='goc', tu=6.0, den=8.6)],
     thoai=[dan(0.3, 'Chế độ của Thi Âm Tông còn một điều: đệ tử tới Nguyên Anh — dù bị đoạt nhục thân — cũng được xếp một lần đi đoạt xá người khác. Như Dạ Tự Tại: đợi lão bị thi khôi nuốt trọn, nguyên anh khó thoát — nhưng linh hồn thần thức sẽ được rút ra, đưa vào nhánh khác — như người ta đoạt lão, lão đi đoạt người. Nhưng chỉ một lần: nếu cuối cùng không phá Nguyên Anh vào Hoá Thần — kết cục chỉ có bị đưa lên vực ngoại chiến trường làm bia đỡ đạn. Nếu tu tới Hoá Thần — được thăng lên nước cấp bốn làm trưởng lão nghìn năm; nghìn năm chưa tới Anh biến — kết cục vẫn như cũ.')])
# ĐOẠN H — LỜI THỀ, ĐƯỜNG LUI
KHI_THE = [dict(loai='hao-quang', nv='dt', tu=2.4, mau='lam'), dict(loai='man-sang', vi=[0, 0.5, -1], r=2.6, tu=2.4, khu=3.6, mau=0x6090d0)]
shot('s52', dai=6.0, **HS(), hu=KHI_THE, nv=HS4(dt=DTg(nhin=[[0, 'nv:ls']], khong_chop=True, bieucam=[[0, dict(angry=0.5, sad=0.4, surprised=0.2)], [2.4, dict(angry=0.8, surprised=0.5)]])), may=[CAN_DT(-30)], hk=dict(va=[[2.4, 0.15]], rung=[[2.4, 0.5]]),
     thoai=[dtt(0.3, 'A Ngốc chưa tới Kết Đan — liên quan gì tới ngươi. Nó là đệ tử sư đệ ta chỉ định. Ta còn một ngày — thì phải bảo nó bình an.'), dtt(None, 'Ta không cho phép bất kỳ ai hại nó! Bất kỳ ai!', to=1.15)])
shot('s53', dai=5.0, **HS(), hu=[dict(KHOI_LS(), vi=[LS_B[0], 1.3, LS_B[1]])], nv=HS4(ls=LSd(dung(LS_B, -40, 'sau', cao=0.4), nhin=[[0, 'nv:qn']])), may=[CAN_LS(15)], thoai=[ls(0.3, 'Kiệt kiệt kiệt! Dạ Tự Tại — nhục thân A Ngốc này — không tệ. Rất hợp làm đối tượng đoạt xá cho thần thức thể của ngươi đấy.')])
shot('s54', dai=4.0, **HS(), nv=HS4(dt=DTg(nhin=[[0, 'nv:qn']], bieucam_co=dict(angry=0.4))), may=[CAN_DT(20)], thoai=[dan(0.3, 'Lão quả có ý ấy — ngay lúc nhìn thấy A Ngốc, lão đã nghĩ xong: đây là nhục thân chuẩn bị cho mình.')])
shot('s55', dai=7.0, **HS(), hu=[dict(KHOI_LS(), vi=[LS_B[0], 1.3, LS_B[1]])], nv=HS4(ls=LS_KHOANH()), may=[CAN_LS(-25)],
     thoai=[ls(0.3, 'Thằng Vương Lâm kia — công pháp nó tu khá kỳ lạ, có chút khí tức chính tông Hoàng Tuyền Đạo của ta. Bất kể nó tu thế nào — đó là lô đỉnh tuyệt hảo. Dạ Tự Tại — ngươi vẫn chưa trả lời ta: sao lúc nãy không phong hồn phách nó?')])
shot('s56', dai=9.0, **HS(), nv=HS4(dt=DTg(bieucam_co=dict(blink=0.6, sad=0.3))), may=[CAN_DT(-15)],
     thoai=[dtt(0.3, 'A Ngốc không phải lựa chọn duy nhất của ta. Tính cả Vương Lâm — ta có mấy người. Ai làm túc chủ, ai làm thi khôi — chưa quyết. Chưa tới Kết Đan, ta không thu hồn chúng. Bằng không hồn một khi phong vào ngọc giản — là thành đệ tử có ghi sổ của Thi Âm Tông; nếu bị người khác cướp mất — ta chẳng phải thiệt sao.'),
            dan(None, 'Lão không ngại nói thật với La Sát — làm vậy là lão đang tìm đường lui cho mình; mặt khác — cũng coi như ngầm chấp nhận bị nuốt.')])
shot('s57', dai=4.0, **HS(), nv=HS4(dt=DTg(bieucam=[[0, dict(blink=0.6)], [0.6, dict(blink=0.2)]])), may=[CAN_DT(25)], thoai=[dtt(0.4, 'Việc dọn dẹp vực ngoại chiến trường — sắp bắt đầu rồi. Lệnh bài — ta tính mấy ngày nữa sẽ được phát xuống.')])
shot('s58', dai=8.0, **HS(), hu=[dict(KHOI_LS(), vi=[LS_B[0], 1.3, LS_B[1]])], nv=HS4(ls=LS_KHOANH()), may=[CAN_LS(20)],
     thoai=[ls(0.3, 'Lần này sứ giả tu chân liên minh mở thông đạo vực ngoại — ta chỉ cần hít ba hơi linh khí vực ngoại là lập tức hoàn tất nuốt trọn. Dạ Tự Tại — theo ước định giữa ta với Thi Âm Tông — nuốt xong ta sẽ giữ lại thần thức ngươi. Lúc ấy ngươi chỉ định người, ta nể mặt nhục thân ngươi giúp một tay — đẩy thẳng người ngươi chọn lên Kết Đan, tiện cho ngươi vào.')])
shot('s59', dai=6.0, **HS(), hu=[dict(KHOI_LS(), vi=[LS_B[0], 1.3, LS_B[1]])], nv=HS4(dt=DTg(bieucam=[[1.6, dict(blink=1, sad=0.5)]])), may=[dict(CAN_DT(-20), den=dict(fov=24))], hk=dict(fade_ra=0.5), chu=[dict(text='Tập sau: Biến lớn', kieu='giua', tu=4.6, den=6.0)],
     thoai=[dan(0.3, 'Từ khi biết bí mật Thi Âm Tông, Dạ Tự Tại đã biết sớm muộn sẽ có ngày này. Trăm năm một lần dọn dẹp vực ngoại chiến trường — chính là ngày trọng đại để đông đảo thần thức thể của Thi Âm Tông hoàn tất việc nuốt.')])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-48', tieu_de='Tiên Nghịch — Tập 48: Lô đỉnh', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
