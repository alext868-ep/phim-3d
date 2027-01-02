# Sinh shot Tập 53 "Cực cảnh giáng thế" (Chương 105–106) theo kich-ban/tap-53.md. Chạy: python shot/tap-53/_viet.py
# Lưu ý dàn dựng: người bị giết = hoá tượng băng lam rồi đổ (mau lam + suong-gia, không máu; máu phun đông băng lấp lánh).
# Mắt VL: tử tịch — máy đặt thấp, lệch 1/3; VL đi chậm đều trái → phải (về bắc = +x), không dừng. DẪN dài → chia shot minh hoạ (mong-canh / ban-do, lọc tranh cổ).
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
VLA = 'vuong-lam-27t-ao-den'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
MH = dict(loc='sepia(0.55) brightness(0.9) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)
CO = dict(loc='sepia(0.5) hue-rotate(-25deg) saturate(1.4) brightness(0.8) contrast(1.15)', fade_vao=0.3, fade_ra=0.3)   # tranh cổ đỏ đen
SAO = dict(loc='saturate(1.1) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)                                                 # minh hoạ bầu trời sao
MC = dict(boicanh='mong-canh', gio='dem', bc={})
QM = dict(boicanh='man-hoang', gio='sang-suong', bc={}, dienanh=dict(preset='may-xam'))
BANG = [0.62, 0.8, 1.0]
TAM = lambda: dict(loai='hat-linh', tam=[0, 0.3, 0], r=0.1, cao=0.1, n=1, mau='lam2')
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd), cam=CHAU_CO, bieucam_co=dict(blink=0.15, relaxed=0.3)), **k)
DI_VL = lambda tu, den, t0, t1: di(tu, den, t0, t1)
CAM_THAP = lambda nv='vl', goc=-35, xa=1.4: dict(t=0, vi=dict(nv=nv, bo='nguc', goc=goc, xa=xa, cao=-0.55), nhin=dict(nv=nv, bo='dau', lech=[0, -0.05, 0]), fov=36)   # máy thấp, lệch
def DONG(i, m, v, h, t0, nga=True, **k):  # tượng băng: đông cứng lúc t0, đổ nếu nga
    hd = [dung(v, h), tt(v, h, t0=max(0, t0 - 0.4), handR=[-0.3, 1.4, 0.5], fingR='chi')]
    if nga: hd.append(dict(hd='nga', vi=v, huong=h, t0=t0 + 1.6))
    return dict(dict(ma=m, hd=hd, mau_tu=[[t0, BANG]], bieucam_co=dict(angry=0.5)), **k)
def MAU_NV(d, t0): d['mau'] = BANG; d['khong_chop'] = True; return d
BANG_HU = lambda nv, t0: [dict(loai='suong-gia', nv=nv, tu=t0), dict(loai='loe-diem', nv=None, vi=[0, 0, 0], tu=t0, mau='lam2', co=0.01)]
# ĐOẠN A — MỞ
shot('s01', dai=3.2, **QM, hu=[dict(loai='man-sang', vi=[0, 0, 0], r=8, tu=-3, mau=0x70a8e8)], nv=dict(vl=VLd(dict(hd='quy', vi=[0, 0], huong=90), mau=[0.85, 0.9, 1.0])), may=[dict(t=0, vi=[4, 2.6, 6], nhin=[0, 0.8, 0], fov=54)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Đằng Hoá Nguyên giết cả tộc Vương gia, rồi tới nhà Vương Lâm. Ở Quyết Minh cốc, Vương Lâm chảy huyết lệ — linh lực trong người mất kiểm soát.')])
shot('s02', dai=2.6, **QM, may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 53: Cực cảnh giáng thế', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — TRUYỀN THUYẾT CỰC CẢNH (minh hoạ)
BA = lambda tu=0.6: [dict(loai='qua-cau', vi=[-2.2, 3.2, -4], r=0.5, mau=[0.4, 0.75, 1.0], tu=tu), dict(loai='qua-cau', vi=[0, 3.6, -4], r=0.55, mau=[1.0, 0.82, 0.35], tu=tu + 0.3), dict(loai='qua-cau', vi=[2.2, 3.2, -4], r=0.5, mau=[0.4, 1.0, 0.5], tu=tu + 0.6), dict(loai='loe-diem', vi=[-2.2, 3.2, -4], tu=2.4, mau='lam2', co=1.2)]
CUC = lambda vi=[0, -1], h=0, **k: dict(dict(ma='hac-y-nhan', hd=[dung(vi, h, 'sau')], hon=[0.5, 0.75, 1.0], hon_mo=0.85, bieucam_co=dict(angry=0.4)), **k)
BANG_QUANH = lambda c=[0, 0, -1]: [dict(loai='hat-linh', tam=[c[0], 1.0, c[2]], r=1.2, cao=1.8, n=80, mau='lam2'), dict(loai='man-sang', vi=c, r=1.6, tu=0, mau=0x80b0f0)]
shot('s03', dai=6.0, **MC, hu=BA(), nv={}, may=[dict(t=0, vi=[0, 2.2, 5.5], nhin=[0, 2.8, -3], fov=54, den=dict(vi=[0, 2.4, 6.6]))], hk=MH, am=dict(nhac='tram'),
     thoai=[dan(0.3, 'Thời thượng cổ, ba cảnh giới linh lực cực, đạo, thuỷ đều cực khó nắm bắt. Cực cảnh — về thần bí không bằng đạo, về quỷ dị không bằng thuỷ. Nhưng thời thượng cổ — hễ xuất hiện một tu sĩ cực cảnh, thì đó là một trường hạo kiếp.')])
QUY = lambda i, a, r=2.4: dict(ma=['trung-nien-huyen-dao', 'ly-truong-lao', 'hac-y-nhan', 'tam-to'][i % 4], hd=[dict(hd='quy', vi=[round(math.cos(a) * r, 2), round(math.sin(a) * r - 1, 2)], huong=round(math.degrees(math.atan2(-math.cos(a), -math.sin(a)))), lay=0.8 + i * 0.2)], mau=[0.45, 0.42, 0.4])
shot('s04', dai=6.0, **MC, hu=BANG_QUANH(), nv=dict(dict(c=CUC()), **{f'q{i}': QUY(i, 0.6 + i * 0.7) for i in range(4)}), may=[dict(t=0, vi=[0, 2.0, 5], nhin=[0, 1.4, -1], fov=52)], hk=MH, chu=[dict(text='Vô sở bất dụng kỳ cực', kieu='goc', tu=1.0, den=5.6)],
     thoai=[dan(0.3, 'Nếu bàn về đáng sợ — đạo và thuỷ kém xa cực. Cực cảnh — vô sở bất dụng kỳ cực. Người có cảnh giới ấy — lạnh lùng, vô tình hơn người mấy lần; thuộc tính linh lực từ đó hoàn toàn nghiêng về cực đoan. Sát thương ấy — ngoài hai chữ đáng sợ, không từ nào tả được: cùng cảnh giới — cực cảnh vô địch.')])
BAC = [dict(loai='loe-diem', vi=[-3 + i * 1.2, 0.4 + i * 0.7, -3], tu=0.3 + i * 0.2, mau='vang2', co=0.15) for i in range(5)] + [dict(loai='phap-tran', vi=[2.4, 3.8, -3], co=0.8, mau='vang', tu=0.8, dung=[1, 0], sang=0.5)]
shot('s05', dai=5.0, **MC, hu=BAC, nv=dict(c=CUC([1.2, -2], 0, hd=[dung([1.2, -2], 0, 'sau', cao=2.8)]), h=dict(ma='ly-truong-lao', hd=[dung([3, -1], -60), di([3, -1], [4, 0], 1.6, 3.0)], hon=[1, 0.9, 0.6], hon_mo=0.8)), may=[dict(t=0, vi=[0, 2.4, 6], nhin=[0.8, 2.2, -2], fov=56)], hk=MH,
     thoai=[dan(0.3, 'Nhược điểm cũng rõ: không thể lên Hoá Thần — Nguyên Anh hậu kỳ là điểm cuối. Nhưng một tu sĩ cực cảnh Nguyên Anh hậu kỳ — ngay Hoá Thần thường cũng không muốn trêu vào.')])
KIEP = [dict(loai='va-cham', vi=[0, 4 + (i % 2), -3], tu=0.6 + i * 0.9, co=1.2, mau='trang') for i in range(6)] + BANG_QUANH([0, 0, -3])
shot('s06', dai=7.0, **MC, hu=KIEP, nv=dict(dict(c=CUC([0, -3], 0, co=2.4)), **{f'x{i}': dict(ma='de-tu-hnp', hd=[dung([-3 + i * 1.5, 2.5], 180)], bieucam_co=dict(surprised=0.9), nhin=[[0, [0, 4, -3]]]) for i in range(5)}), may=[dict(t=0, vi=[0, 1.4, 7], nhin=[0, 3.2, -3], fov=60)], hk=dict(CO, va=[[0.6 + i * 0.9, 0.1] for i in range(6)]),
     thoai=[dan(0.3, 'Nếu chỉ thế — chưa đủ gọi là đáng sợ. Đáng sợ thật sự là: thời thượng cổ, một cường giả vượt qua Anh biến — tới lúc độ kiếp mới bị phát hiện: hắn mang linh lực cực cảnh. Tin ấy khiến cả tu chân giới thượng cổ chấn động và kinh hoàng.')])
NUI = [dict(loai='loe-diem', vi=[-4 + i * 1.6, 0.8, -6], tu=0, den=1.2 + i * 0.9, mau='vang', co=0.12) for i in range(6)]
shot('s07', dai=7.0, **MC, hu=NUI, nv=dict(c=CUC([0, -2], 0, hd=[dict(hd='ngoi-bet', vi=[0, -2], huong=0, cao=2.6)], co=1.6)), may=[dict(t=0, vi=[-3, 2.2, 5], nhin=[0, 2, -3], fov=58, den=dict(vi=[3, 2.2, 5]))], hk=CO, chu=[dict(text='3000 năm', kieu='goc', tu=1.0, den=6.6)],
     thoai=[dan(0.3, 'Cường giả ấy gần như hoành hành tu chân giới hơn ba nghìn năm. Suốt ba nghìn năm, hắn là vua không ngai, không ai dám chọc; hơi bất hoà là diệt cả môn đối phương. Ba nghìn năm ấy — nhắc tên hắn thôi đã khiến người kinh hồn; người chết dưới tay hắn không thể đếm.')])
shot('s08', dai=6.0, boicanh='thong-thien', gio='chang-vang', bc=dict(ho=0.4), nv={}, may=[dict(t=0, vi=[0, 10, 40], nhin=[0, 40, -20], fov=62)], hk=CO,
     thoai=[dan(0.3, 'Đời sau thậm chí suy đoán: sự diệt vong của tu chân giới thượng cổ có liên quan rất lớn tới người ấy. Nếu không có ba nghìn năm vô số môn phái bị tàn sát — tu chân giới thượng cổ đã không tan rã mà không chút kháng cự trước trường hạo kiếp bất ngờ.')])
VAY = [dict(loai='vet-sang', a=[math.cos(i) * 12, 4 + (i % 3), math.sin(i) * 12 - 2], b=[0, 1.2, -2], tu=0.6 + i * 0.12, mau='trang') for i in range(12)] + BANG_QUANH([0, 0, -2])
shot('s09', dai=6.0, **MC, hu=VAY, nv=dict(c=CUC([0, -2])), may=[dict(t=0, vi=[0, 6, 7], nhin=[0, 1, -2], fov=60)], hk=MH,
     thoai=[dan(0.3, 'Cực cảnh vốn đã nghịch thiên — cùng cấp vô địch, thuộc tính cực đoan đẩy mọi pháp thuật tới cực hạn. Nếu không có giới hạn Hoá Thần — chỉ cần một tu sĩ cực cảnh trên Hoá Thần là hạo kiếp triệt để. Vì thế thời thượng cổ, hễ xuất hiện tu sĩ cực cảnh — mọi tu sĩ dốc sức diệt trừ. Cực cảnh — bị ví là chân chính nghịch thiên.')])
MA = [dict(loai='hat-linh', tam=[-3, 1, -1], r=1.5, cao=1.6, n=60, mau='do'), dict(loai='quang-do', vi=[-3, 1, -1], r=1.6, tu=0, mau=[1, 0.2, 0.1])]
shot('s10', dai=5.0, **MC, hu=MA + BANG_QUANH([2.4, 0, -1]), nv=dict(dict(c=CUC([2.4, -1], -60, co=1.9)), **{f'm{i}': dict(ma='hac-y-nhan', hd=[dung([-3.6 + i * 0.6, -0.6 - (i % 2) * 0.6], 60)], co=0.8) for i in range(4)}), may=[dict(t=0, vi=[0, 2, 6], nhin=[0, 1.4, -1], fov=58)], hk=MH,
     thoai=[dan(0.3, 'Nếu ví ma đạo là hồng thuỷ mãnh thú — thì thời thượng cổ, so với tu sĩ cực cảnh, ma đạo ngoan ngoãn vô cùng — căn bản không cùng một tầng.')])
shot('s11', dai=6.0, boicanh='hang-thi-am', gio='dem', bc=dict(kieu='bang', dong=-3), hu=[dict(loai='vat', ten='sach', vi=[0.4 + (i % 3) * 0.2, 0.05 + (i // 3) * 0.06, 0.2], co=1.2) for i in range(9)], nv=dict(a=dict(ma='ly-truong-lao', hd=[dict(hd='ngoi-bet', vi=[0, 0], huong=90), tt([0, 0], 90, t0=2.0, head=[0, 0.4, 0]), tt([0, 0], 90, t0=2.6, head=[0, -0.4, 0])], bieucam_co=dict(sad=0.6))),
     may=[dict(t=0, vi=[1.8, 1.3, 1.4], nhin=[0.2, 0.7, 0], fov=50)], hk=MH,
     thoai=[dan(0.3, 'Thời thượng cổ vẫn không ngừng nghiên cứu cực cảnh — nhưng về nguồn gốc, cuối cùng vẫn chỉ mò mẫm. May thay — giới hạn Hoá Thần dường như chỉ phá lệ một lần ở người trong truyền thuyết; mấy đời truyền nhân cực cảnh sau đó — đều kẹt ở Nguyên Anh hậu kỳ.')])
shot('s12', dai=5.0, boicanh='tang-kinh', gio='dem', bc={'an': True}, hu=[dict(loai='vat', ten='sach', vi=[0.2 * i - 0.2, 1.2, -1], co=1.4) for i in range(3)] + [dict(loai='loe-diem', vi=[0, 1.3, -0.95], tu=1.6, mau='vang2', co=0.08)], nv={}, may=[dict(t=0, vi=[1.5, 1.6, 1.9], nhin=[0, 1.2, -1], fov=40, den=dict(fov=32))], hk=MH,
     thoai=[dan(0.3, 'Đến nay — ghi chép về cực cảnh phần lớn đã tan biến trong dòng sông lịch sử; không ai biết cực cảnh có được thế nào. Chỉ trong kho kinh của vài siêu đại phái ở tu chân quốc cấp cao — còn lưu vài cuốn mô tả.')])
S[-1]['chu'] = [dict(text='Cực', kieu='goc', tu=1.8, den=4.6)]
DO = [dict(loai='quang-do', vi=[0, 4, -6], r=8, tu=0.4, mau=[0.9, 0.1, 0.1]), dict(loai='hat-linh', tam=[0, 2, -3], r=4, cao=3, n=90, mau='do')]
shot('s13', dai=8.0, **MC, hu=DO + BANG_QUANH([0, 0, -2]), nv=dict(dict(c=CUC([0, -2], 0, hd=[dung([0, -2], 0, 'sau', cao=1.6)])), **{f'x{i}': dict(ma=['de-tu-hnp', 'hoang-y-de-tu', 'de-tu-huyen-dao-nam'][i % 3], hd=[dung([-4 + i * 1.3, 1], 180), dict(hd='nga', vi=[-4 + i * 1.3, 1], huong=180, t0=1.6 + i * 0.5)], mau=[0.45, 0.42, 0.42]) for i in range(7)}, a=dict(ma='ao-anh-lao-gia', hd=[dict(hd='dung', vi=[200, 200], huong=0), bay([[6.0, 0, 12, -6], [7.4, 0, 3.6, -4]], t0=6.0)], hon=[1, 0.9, 0.7], hon_mo=0.9)),
     may=[dict(t=0, vi=[0, 2, 8], nhin=[0, 2.4, -2], fov=62)], hk=CO,
     thoai=[dan(0.3, 'Thượng cổ có năm nọ — Linh Hoạt Tông nước Cổ Niết có một thiên tài, mười năm vào Kết Đan. Sau đó Linh Hoạt Tông bị môn phái khác diệt môn. Năm năm sau — một tu sĩ thần bí xuất thế: một tháng giết gần vạn tu sĩ, máu nhuộm trời. Với tu vi Nguyên Anh sơ kỳ mà giết liên tiếp cùng cấp — ngay Hoá Thần cũng không chống nổi. Cuối cùng chính ma hai đạo phải mời Anh biến ra tay, mới giết được người ấy.')])
BIEN = [dict(loai='vat', ten='mat-nuoc', vi=[0, 0.05, -4], co=20, mau=[0.55, 0.08, 0.06]), dict(loai='trieu-han', tam=[0, 0.5, -4], r=10, toc=1.4, n=500, cao=3, co=0.5, mau=[0.8, 0.15, 0.12])]
shot('s14', dai=8.0, boicanh='mong-canh', gio='chang-vang', bc={}, hu=BIEN + BANG_QUANH([0, 0, -1]), nv=dict(c=CUC([0, -1], 0, hd=[dung([0, -1], 0, 'sau', cao=1.2), bay([[6.0, 0, 1.2, -1], [7.6, 0, 20, -20]], t0=6.0)])), may=[dict(t=0, vi=[0, 3, 9], nhin=[0, 1.6, -2], fov=62)], hk=CO,
     thoai=[dan(0.3, 'Lại một năm — nước Thanh Thuỷ bị diệt; trữ quân bái vào một môn phái tu chân. Ba mươi năm sau xuất thế — giết mọi tu sĩ, nam nữ già trẻ, kẻ nào trêu vào đều diệt; chỉ bảy ngày, cả Thanh Thuỷ không còn một tu sĩ — ngay môn phái của hắn cũng không thoát. Khi nước cấp trên phái cao thủ tới bắt, biển máu khắp Thanh Thuỷ sôi trào, lấy máu giết địch, để lại danh lớn — rồi mất tích bí ẩn. Có người đoán — hắn đã độ kiếp……')])
HANG = {f'c{i}': CUC([-3 + i * 1.5, -1], 0) for i in range(5)}
shot('s15', dai=6.0, **MC, hu=[dict(loai='qua-cau', duong=[[0.6 + i * 1.0, -3 + i * 1.5, 1.4, -0.6], [1.6 + i * 1.0, -1.5 + i * 1.5, 1.4, -0.6]], r=0.05, mau=[0.75, 0.75, 0.72]) for i in range(4)], nv=HANG, may=[dict(t=0, vi=[0, 1.6, 5], nhin=[0, 1.3, -1], fov=54)], hk=MH,
     thoai=[dan(0.3, 'Những chuyện ấy có một điểm chung: họ đều mang cực cảnh. Cực cảnh có được thế nào — không ai biết. Có người đoán là do gặp biến lớn; có người đoán — họ cùng có một bảo vật; bảo vật ấy truyền từ đời này sang đời khác, khiến người giữ nó có được cực cảnh. Nhưng theo sự biến mất của tu chân giới thượng cổ — mọi thứ nhạt dần.')])
TUYET = [dict(loai='man-sang', vi=[0, 0, 0], r=7, tu=-3, mau=0x70a8e8), dict(loai='suong-gia', nv='vl', tu=-3)] + [dict(loai='suong', vi=[math.cos(i) * (2 + i * 0.5), 0.3, math.sin(i) * (2 + i * 0.5)], tu=-3) for i in range(8)]
VLq = lambda **k: VLd(dict(hd='quy', vi=[0, 0], huong=90), mau=[0.85, 0.9, 1.0], khong_chop=True, **k)
shot('s16', dai=7.0, **QM, hu=TUYET, nv=dict(vl=VLq()), may=[dict(t=0, vi=[0, 160, 30], nhin=[0, 0, 0], fov=60, den=dict(vi=[3, 4, 7], fov=52))], am=dict(nhac='tram'),
     thoai=[dan(0.3, 'Không ai biết — lúc này, ở Triệu quốc chẳng đáng chú ý của tu chân quốc cấp ba, ở một chốn nhỏ tên Quyết Minh cốc — một thanh niên tên Vương Lâm đang lột xác, từng bước tiến vào cực cảnh thật sự. Nếu Đằng Hoá Nguyên biết — lão tuyệt không làm chất xúc tác cho truyền nhân cực cảnh……')])
# ĐOẠN C — LỜI NHẮN
shot('s17', dai=5.0, **QM, hu=TUYET, nv=dict(vl=VLq(bieucam_co=dict(sad=1, blink=0.3))), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[6, 3, 8], nhin=[0, 0.6, 0], fov=56)])
CHAU_TREN = [0.05, 2.2, 0.05]
HAC = [dict(loai='qua-cau', duong=[[0.6, 0.15, 1.2, 0.1], [2.2, *CHAU_TREN], [9, *CHAU_TREN]], r=0.04, mau=[0.1, 0.08, 0.12]), dict(loai='hao-quang', nv='vl', tu=1.0, mau='tim'), dict(loai='loe-diem', vi=CHAU_TREN, tu=2.2, mau='tim', co=0.1)]
shot('s18', dai=5.0, **QM, hu=TUYET + HAC, nv=dict(vl=VLq(cam=[['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6, den=0.6)]])), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[1.4, 1.0, 1.6], nhin=[0.05, 1.8, 0.05], fov=44, den=dict(nhin=[0.05, 2.2, 0.05]))])
HAC2 = [dict(loai='qua-cau', vi=CHAU_TREN, r=0.04, mau=[0.1, 0.08, 0.12]), dict(loai='loe-diem', vi=CHAU_TREN, tu=-3, mau='tim', co=0.08)]
DHN_BONG = dict(ma='dang-hoa-nguyen', hd=[dung([-1.4, -1.6], 60, 'sau')], hon=[0.9, 0.3, 0.3], hon_mo=0.6, bieucam_co=dict(angry=0.8))
shot('s19', dai=6.0, **QM, hu=TUYET + HAC2 + [dict(loai='quang-do', vi=[-1.4, 2.4, -1.6], r=1.2, tu=0.4, mau=[0.8, 0.1, 0.1])], nv=dict(vl=VLq(bieucam_co=dict(sad=1)), dh=DHN_BONG), may=[cam(goc=-30, xa=0.9, fov=30)],
     thoai=[noi('dhn', 'dh', 0.4, 'Ta chờ ngươi ngoài Quyết Minh cốc…… Ngày mở cốc mà ngươi không xuất hiện — ta huỷ hồn kỳ, cho người thân ngươi hồn bay phách lạc.', vong=True), dan(None, 'Qua sợi dây huyết mạch của người chí thân — Đằng Hoá Nguyên để lại trong đầu Vương Lâm một câu.')])
# ĐOẠN D — BA NGƯỜI THIÊN ĐẠO MÔN (đứng phải, +x)
TD = [('trung-nien-mat-vang', [7, -0.6], -90), ('su-huynh-thien-dao', [7.4, 0.6], -100), ('su-ty-thien-dao', [6.6, 1.4], -110)]
TD3 = lambda **k: dict({f't{i}': dict(ma=m, hd=[dung(v, h)], bieucam_co=dict(angry=0.3, surprised=0.3)) for i, (m, v, h) in enumerate(TD)}, **k)
shot('s20', dai=4.6, **QM, hu=TUYET + HAC2, nv=dict(TD3(**{f't{i}': dict(ma=m, hd=[bay([[0, v[0] + 6, 1.2, v[1]], [1.6, v[0], 0, v[1]]], lech=-90), dung(v, h, t0=1.6)], bieucam=[[2.0, dict(surprised=0.6, sad=0.4)]]) for i, (m, v, h) in enumerate(TD)}), vl=VLq()), may=[dict(t=0, vi=[3, 1.4, 5], nhin=[6.5, 1.2, 0], fov=52)])
TDc = lambda i, **k: dict(dict(ma=TD[i][0], hd=[dung(TD[i][1], TD[i][2])]), **k)
shot('s21', dai=4.0, **QM, hu=TUYET + HAC2, nv=dict(TD3(t0=TDc(0, khong_chop=True, bieucam_co=dict(surprised=0.6, sad=0.5))), vl=VLq()), may=[cam('t0', goc=-25, xa=0.75, fov=28)], thoai=[noi('tdtk', 't0', 2.6, 'Lui!', to=1.1)])
shot('s22', dai=4.0, **QM, hu=TUYET + HAC2, nv=dict(TD3(t2=TDc(2, nhin=[[0, CHAU_TREN]], bieucam_co=dict(surprised=0.4))), vl=VLq()), may=[cam('t2', goc=25, xa=0.75, fov=28)], thoai=[noi('tdnu', 't2', 0.5, 'Sư huynh — hạt châu kia trông rất quen……')])
shot('s23', dai=5.0, **QM, hu=TUYET + HAC2, nv=dict(TD3(t1=TDc(1, nhin=[[0, CHAU_TREN]], bieucam_co=dict(surprised=0.8))), vl=VLq()), may=[cam('t1', goc=-25, xa=0.75, fov=28)], thoai=[noi('tdna', 't1', 0.3, 'Đây… đây… đây là hạt châu lão tổ nói! Không đúng — ngọc giản lão tổ đưa rõ ràng khắc mây, mà cái này lại là lá cây.')])
shot('s24', dai=6.0, **QM, hu=TUYET + HAC2, nv=dict(TD3(t0=TDc(0, nhin=[[0, CHAU_TREN]], bieucam=[[0, dict(surprised=0.4)], [3.0, dict(happy=0.5, angry=0.4)]])), vl=VLq()), may=[cam('t0', goc=20, xa=0.7, fov=26)], thoai=[noi('tdtk', 't0', 3.6, 'Bất kể có phải hay không — lấy được trước đã.')])
S.append(dict(ma='s24b', dai=1.6, boicanh='thong-thien', gio='sang', bc=dict(may7=True, hinh_chau=[-9, 99], ho=-9, dau=[-9, -8]), nv={}, may=[dict(t=0, vi=[0, 60, 60], nhin=[0, 105, 0], fov=56)], hk=VA()))
shot('s24a', dai=5.0, **QM, hu=TUYET + HAC2 + [dict(loai='loe-diem', vi=[TD[0][1][0] + 0.3, 2.1, TD[0][1][1]], tu=0.6 + i * 0.5, mau='vang', co=0.06) for i in range(4)], nv=dict(TD3(**{f't{i}': TDc(i, bieucam_co=dict(happy=0.6, surprised=0.3)) for i in range(3)}), vl=VLq()), may=[dict(t=0, vi=[9.4, 1.5, 3.0], nhin=[7, 1.35, 0.5], fov=40)],
     thoai=[noi('tdna', 't1', 0.3, 'Nộp lên trên — được thưởng một bộ pháp bảo Anh biến; môn phái được mười bộ ngang Hoá Thần; nước nào có nó — lên một cấp……', to=0.8)])
PB = [dict(loai='vat-bay', ten=t, duong=[[5.2, v[0] - 0.4, 1.4, v[1]], [5.9, v[0] - 1.6, 1.6, v[1]]], co=1.4) for t, (m, v, h) in zip(['kiem-bac', 'ngoc-phu', 'bat'], TD)]
shot('s25', dai=7.0, **QM, hu=TUYET + HAC2 + PB, nv=dict(TD3(t2=TDc(2, hd=[dung(TD[2][1], TD[2][2]), tt(TD[2][1], TD[2][2], t0=0.4, handR=[-0.05, 1.3, 0.35], fingR='cam'), dung(TD[2][1], TD[2][2], t0=3.6)], bieucam_co=dict(surprised=0.4)), t0=TDc(0, hd=[dung(TD[0][1], TD[0][2]), tt(TD[0][1], TD[0][2], t0=0.8, handL=[0.3, 1.2, 0.5], fingL='palm')], bieucam_co=dict(angry=0.5))), vl=VLq()),
     may=[dict(t=0, vi=[9.6, 1.6, 2.6], nhin=[7, 1.3, 0.4], fov=46)], thoai=[noi('tdtk', 't0', 0.8, 'Kẻ này tuy quỷ dị — ba ta liều mạng ắt giết được. Ngươi mà báo cho người khác — nếu đúng là vật bên trên cần, công lớn tày trời ấy tuyệt không tới lượt ta. Còn nếu ta đoán sai — huy động người rầm rộ, ắt bị mắng. Ngươi ngốc à?')])
MAT = dict(t=0, vi=dict(nv='vl', bo='dau', goc=-15, xa=0.4, cao=-0.03), nhin=dict(nv='vl', bo='dau', lech=[0, 0.02, 0]), fov=26)
shot('s26', dai=5.0, **QM, hu=TUYET + HAC2, nv=dict(vl=VLq(bieucam=[[0, dict(blink=1)], [0.8, dict(blink=0, angry=0.6, relaxed=0.4)]])), may=[dict(MAT, den=dict(fov=22))], hk=dict(loc='saturate(0.55) contrast(1.15)'),
     thoai=[dan(1.6, 'Công hiệu thứ nhất của cực cảnh — từ đây mở ra: cùng cảnh giới — tu sĩ cực cảnh vô địch.')])
def TUONG(nv, t0, m, v, h, p=None):
    d = dict(ma=m, hd=[dung(v, h), tt(v, h, t0=0.2, **(p or dict(handR=[-0.3, 1.4, 0.5], fingR='chi')))], mau=BANG, khong_chop=True, bieucam_co=dict(angry=0.7))
    return d
BAY_BANG = lambda tu: [dict(loai='vet-sang', a=[0, 0.2, 0], b=[v[0], 1.2, v[1]], tu=tu, den=tu + 0.4, mau='lam2') for m, v, h in TD] + [dict(loai='suong', vi=[v[0], 1.0, v[1]], tu=tu + 0.4) for m, v, h in TD]
shot('s27', dai=4.6, **QM, hu=TUYET + HAC2 + BAY_BANG(1.0), nv=dict(TD3(**{f't{i}': dict(ma=m, hd=[dung(v, h), tt(v, h, t0=0.3, handR=[-0.3, 1.4, 0.5], fingR='chi')], mau_tu=[[1.4, BANG]], bieucam_co=dict(angry=0.7)) for i, (m, v, h) in enumerate(TD)}), vl=VLd(dict(hd='quy', vi=[0, 0], huong=90), tt([0, 0], 90, t0=0.6, handR=[-0.5, 1.0, 0.4], fingR='palm'), mau=[0.85, 0.9, 1.0])),
     cham=[[0.4, 3.6, 0.5]], may=[dict(t=0, vi=[3, 1.2, 5.5], nhin=[5, 1.2, 0.4], fov=58)], hk=dict(va=[[1.0, 0.15]]), am=dict(sfx=[['tach', 1.2, 0.5], ['tach', 1.4, 0.4]]))
for s in S[-1:]:
    for k2 in ('t0', 't1', 't2'): s['nv'][k2].pop('mau_tu', None); s['hu'] += [dict(loai='suong-gia', nv=k2, tu=1.4)]
TUONG3 = {f't{i}': TUONG(f't{i}', 0, m, v, h) for i, (m, v, h) in enumerate(TD)}
for k2 in TUONG3: TUONG3[k2]['hd'] = [tt(TD[int(k2[1])][1], TD[int(k2[1])][2], handR=[-0.3, 1.4, 0.5], fingR='chi')]
PB_DONG = [dict(loai='vat', ten=t, vi=[v[0] - 1.6, 1.6, v[1]], co=1.4, mau=BANG) for t, (m, v, h) in zip(['kiem-bac', 'ngoc-phu', 'bat'], TD)]
shot('s28', dai=4.0, **QM, hu=TUYET + PB_DONG + [dict(loai='suong-gia', nv=k2, tu=-3) for k2 in TUONG3], nv=dict(TUONG3), may=[dict(t=0, vi=[5.2, 1.5, 2.4], nhin=[7, 1.3, 0.4], fov=46, den=dict(vi=[5.6, 1.5, 2.8]))])
VL1 = [0, 0]
shot('s29', dai=4.0, **QM, hu=TUYET + PB_DONG + [dict(loai='suong-gia', nv=k2, tu=-3) for k2 in TUONG3] + [dict(loai='qua-cau', duong=[[0.6, *CHAU_TREN], [1.4, 0.1, 1.3, 0.1]], r=0.04, mau=[0.1, 0.08, 0.12], den=1.5)],
     nv=dict(TUONG3, vl=VLd(dict(hd='quy', vi=VL1, huong=90), dung(VL1, 90, t0=0.4), tt(VL1, 90, t0=0.8, handR=[-0.05, 1.5, 0.45], fingR='cam'), tt(VL1, 90, t0=1.4, handR=[0.02, 1.25, 0.15], fingR='cam'), mau=[0.85, 0.9, 1.0])), may=[CAM_THAP(goc=-30, xa=1.6)])
NGA3 = {k2: dict(v, hd=[tt(TD[int(k2[1])][1], TD[int(k2[1])][2], handR=[-0.3, 1.4, 0.5], fingR='chi'), dict(hd='nga', vi=TD[int(k2[1])][1], huong=TD[int(k2[1])][2], t0=2.0 + int(k2[1]) * 0.3)]) for k2, v in TUONG3.items()}
shot('s30', dai=4.6, **QM, hu=TUYET + PB_DONG + [dict(loai='suong-gia', nv=k2, tu=-3) for k2 in NGA3] + [dict(loai='va-cham', vi=[v[0], 1.0, v[1]], tu=2.0 + i * 0.3, co=0.4, mau='lam2') for i, (m, v, h) in enumerate(TD)],
     nv=dict(NGA3, vl=VLd(dung(VL1, 90), di(VL1, [10, 0.2], 0.4, 4.6))), may=[dict(t=0, vi=[4, 1.0, 4], nhin=[7, 1.0, 0.4], fov=56)], hk=dict(va=[[2.0, 0.06], [2.3, 0.06], [2.6, 0.06]]), am=dict(sfx=[['keng', 2.0 + i * 0.3, 0.4] for i in range(3)]))
# ĐOẠN E — KIẾM QUANG
TNK = 'thanh-nien-kiem-linh-cac'
TN_V = [4, 0.3]
PK = lambda duong, **k: dict({'loai': 'phi-kiem-la', 'duong': duong, 'mau': [[0, 'luc']], 'co': 0.7}, **k)
shot('s31', dai=4.0, **QM, hu=[dict(loai='vet-sang', a=[20, 10, -6], b=[TN_V[0], 0.6, TN_V[1]], tu=0.2, den=1.2, mau='trang'), dict(loai='vat-bay', ten='kiem-bac', duong=[[2.2, TN_V[0] - 0.5, 1.3, TN_V[1]], [4.0, 0.9, 1.3, 0.2]], co=1.2)],
     nv=dict(vl=VLd(di([-4, 0.2], [0, 0.2], 0, 4.0)), tn=dict(ma=TNK, hd=[bay([[0.2, 20, 10, -6], [1.2, TN_V[0], 0, TN_V[1]]], lech=-90), dung(TN_V, -90, t0=1.2), tt(TN_V, -90, t0=1.8, handR=[-0.1, 1.4, 0.6], fingR='chi')], bieucam_co=dict(angry=0.5))), may=[dict(t=0, vi=[-3, 1.6, 4], nhin=[1, 1.3, 0.2], fov=56, den=dict(vi=[-1, 1.6, 4]))])
shot('s32', dai=4.0, **QM, hu=[dict(loai='vat-bay', ten='kiem-bac', duong=[[0, 1.2, 1.3, 0.2], [0.6, 0.9, 1.3, 0.2], [1.4, 0.9, 0.05, 0.3]], co=1.2, mau=BANG), dict(loai='suong', vi=[0.9, 1.3, 0.2], tu=0.5), dict(loai='loe-diem', vi=[0.9, 1.3, 0.2], tu=0.5, mau='lam2', co=0.08)], nv=dict(vl=VLd(di([0, 0.2], [1.2, 0.2], 0, 4.0))),
     cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[0.2, 1.4, 1.6], nhin=[0.9, 1.2, 0.2], fov=42)], am=dict(sfx=[['tach', 0.6, 0.4], ['keng', 1.4, 0.3]]))
shot('s33', dai=5.0, **QM, nv=dict(tn=dict(ma=TNK, hd=[dung(TN_V, -90), di(TN_V, [TN_V[0] + 1, TN_V[1]], 0.4, 1.2), dung([TN_V[0] + 1, TN_V[1]], -90, t0=1.2)], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.6))), may=[cam('tn', goc=-30, xa=0.8, fov=28)],
     thoai=[dan(0.3, 'Y vốn từ xa thấy Vương Lâm đi một mình, tu vi chỉ Trúc Cơ sơ kỳ — định tới giết người đoạt bảo. Không ngờ đối phương không nhấc tay — phi kiếm của y đã bị huỷ.'), noi('tnk', 'tn', None, 'Chạy!', nghi=True)])
TN2 = [TN_V[0] + 1, TN_V[1]]
shot('s34', dai=3.6, **QM, hu=[PK([[0.4, 1.4, 1.45, 0.2], [0.9, TN2[0] - 0.2, 1.4, TN2[1]], [1.2, TN2[0] + 1.2, 1.4, TN2[1]]]), dict(loai='suong-gia', nv='tn', tu=1.0), dict(loai='loe-diem', vi=[TN2[0], 1.4, TN2[1]], tu=0.9, mau='luc', co=0.08)],
     nv=dict(vl=VLd(di([1.2, 0.2], [3.2, 0.2], 0, 3.6)), tn=dict(ma=TNK, hd=[dung(TN2, 90), di(TN2, [TN2[0] + 0.8, TN2[1]], 0, 0.9), dict(hd='nga', vi=[TN2[0] + 0.8, TN2[1]], huong=90, t0=1.6)], mau_tu=None, bieucam=[[0.9, dict(aa=0.8, surprised=1)]])),
     cham=[[0.6, 2.4, 0.5]], may=[dict(t=0, vi=[2.4, 1.3, 3.8], nhin=[3.6, 1.1, 0.2], fov=52)], hk=dict(va=[[0.9, 0.12]]))
S[-1]['nv']['tn'].pop('mau_tu')
# ĐOẠN F — BÃI ĐẤU (chính đạo trên z<0, ma đạo dưới z>0)
CHINH = [('de-tu-huyen-dao-nam', [-2, -3]), ('hoang-y-de-tu', [0, -3.4]), ('chu-quyen', [2, -3.0]), ('de-tu-hnp', [4, -3.4])]
MA = [('hac-y-nhan', [-2, 3]), ('trung-nien-mat-lanh', [0.2, 3.2]), ('de-tu-vo-phong', [2.2, 3.0]), ('thanh-nien-ao-hoa', [4, 3.4])]
DANH = [(['de-tu-huyen-dao-nam', 'de-tu-hnp', 'hac-y-nhan', 'de-tu-vo-phong'][i % 4], [-1 + (i % 4) * 1.2, -0.8 + (i // 4) * 1.6]) for i in range(8)]
def BAI(**k):
    d = {f'c{i}': dict(ma=m, hd=[dung(v, 180)]) for i, (m, v) in enumerate(CHINH)}
    d.update({f'm{i}': dict(ma=m, hd=[dung(v, 0)]) for i, (m, v) in enumerate(MA)}); d.update(k); return d
DANHd = lambda **k: dict({f'd{i}': dict(ma=m, hd=[dung(v, 90 if i % 2 else -90), tt(v, 90 if i % 2 else -90, t0=0.4 + (i % 3) * 0.3, handR=[-0.2, 1.4, 0.5], fingR='chi')], bieucam_co=dict(angry=0.6)) for i, (m, v) in enumerate(DANH)}, **k)
PHAP = [dict(loai='vet-sang', a=[DANH[i][1][0], 1.3, DANH[i][1][1]], b=[DANH[i + 1][1][0], 1.3, DANH[i + 1][1][1]], tu=0.5 + i * 0.4, den=0.9 + i * 0.4, mau=['lam', 'do', 'vang', 'tim'][i % 4]) for i in range(0, 7)]
shot('s35', dai=5.0, **QM, hu=PHAP, nv=dict(BAI(), **DANHd()), may=[dict(t=0, vi=[-9, 3, 7], nhin=[0.6, 1.2, 0], fov=58)], chu=[dict(text='một ngày sau', kieu='goc', tu=0.2, den=3.4)], am=dict(sfx=[['keng', 0.5 + i * 0.4, 0.3] for i in range(7)]))
VLb = lambda t0=0, **k: VLd(di([-8, 0.2], [-3, 0.2], t0, t0 + 4), **k)
shot('s36', dai=4.0, **QM, hu=PHAP, nv=dict(BAI(), **DANHd(), vl=VLb()), may=[CAM_THAP(goc=-40, xa=1.6)])
TNM_V = MA[1][1]
shot('s37', dai=4.0, **QM, hu=[dict(loai='vat-bay', ten='bua-vang', duong=[[0.6, TNM_V[0], 1.3, TNM_V[1]], [1.2, -3.0, 2.4, 0.2]], co=1.2, den=1.3)], nv=dict(BAI(m1=dict(ma='trung-nien-mat-lanh', hd=[dung(TNM_V, 0), tt(TNM_V, -60, t0=0.4, handR=[-0.3, 1.5, 0.6], fingR='palm')], bieucam_co=dict(angry=0.6))), vl=VLd(di([-4.4, 0.2], [-3, 0.2], 0, 1.4), dung([-3, 0.2], 90, t0=1.4))),
     may=[cam('m1', goc=-30, xa=1.2, fov=32)], hk=dict(va=[[1.4, 0.1]]))
SET_BANG = [dict(loai='man-sang', vi=[-3, 0, 0.2], r=0.9, tu=0.6, mau=0xa0c8ff), dict(loai='vat', ten='ngoc-gian', vi=[-3, 7, 0.2], rot=[0, 0, 0], co=9.0, mau=[0.75, 0.9, 1.0], tu=0.8)] + [dict(loai='loe-diem', vi=[-3, 1 + i * 1.6, 0.2], tu=0.6 + i * 0.12, mau='lam2', co=0.12) for i in range(8)]
shot('s38', dai=5.0, **QM, hu=[dict(loai='va-cham', vi=[-3, 2, 0.2], tu=0.4, co=1.0, mau='trang')] + SET_BANG, nv=dict(vl=VLd(dung([-3, 0.2], 90))), cham=[[0, 5, 0.55]], may=[dict(t=0, vi=[-6.5, 1.0, 6.5], nhin=[-3, 2.6, 0.2], fov=64)], hk=dict(va=[[0.4, 0.2]]), am=dict(sfx=[['no', 0.4, 0.6], ['tach', 1.0, 0.5]]))
HU_BANG = SET_BANG[1:2]
shot('s39', dai=3.6, **QM, hu=[dict(h, tu=-3) for h in HU_BANG], nv=dict(BAI(**{f'd{i}': dict(ma=m, hd=[dung(v, -120 if i % 2 else 120)], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.8)) for i, (m, v) in enumerate(DANH)}), vl=VLd(di([-3, 0.2], [-1.6, 0.2], 0, 3.6))), may=[dict(t=0, vi=[3, 1.8, 6], nhin=[-1.6, 1.2, 0.2], fov=58)])
DUNG = {f'd{i}': dict(ma=m, hd=[dung(v, -120 if i % 2 else 120)], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.8)) for i, (m, v) in enumerate(DANH)}
shot('s40', dai=3.6, **QM, hu=[dict(h, tu=-3) for h in HU_BANG] + [PK([[0.3, -1.6, 1.4, 0.2], [0.8, TNM_V[0], 1.4, TNM_V[1]], [1.1, TNM_V[0], 1.4, TNM_V[1] + 1]]), dict(loai='suong-gia', nv='m1', tu=0.9)],
     nv=dict(BAI(m1=dict(ma='trung-nien-mat-lanh', hd=[dung(TNM_V, -100), dict(hd='nga', vi=TNM_V, huong=-100, t0=2.0)], bieucam=[[0.8, dict(aa=0.8, surprised=1)]])), **DUNG, vl=VLd(di([-1.6, 0.2], [-1.0, 0.2], 0, 3.6))), cham=[[0.4, 2.6, 0.5]], may=[cam('m1', goc=-20, xa=1.3, fov=32)], hk=dict(va=[[0.8, 0.12]]))
CHAN = [DANH[0][1], DANH[1][1], DANH[4][1], DANH[5][1]]
shot('s41', dai=4.0, **QM, hu=[dict(h, tu=-3) for h in HU_BANG] + [dict(loai='suong-gia', nv=f'd{j}', tu=1.0) for j in (0, 1, 4, 5)] + [dict(loai='va-cham', vi=[v[0], 1.0, v[1]], tu=1.0, co=0.3, mau='lam2') for v in CHAN],
     nv=dict(BAI(), **dict(DUNG, **{f'd{j}': dict(ma=DANH[j][0], hd=[dung(DANH[j][1], -90), tt(DANH[j][1], -90, t0=0.5, handR=[-0.3, 1.3, 0.5], fingR='palm'), dict(hd='nga', vi=DANH[j][1], huong=-90, t0=2.4)], bieucam_co=dict(angry=0.5)) for j in (0, 1, 4, 5)}), vl=VLd(di([-1.0, 0.2], [-0.2, 0.2], 0, 4.0))),
     cham=[[0.6, 3.0, 0.5]], may=[dict(t=0, vi=[-4, 1.4, 4], nhin=[0.2, 1.2, 0.2], fov=58)], hk=dict(va=[[1.0, 0.15]]), am=dict(sfx=[['tach', 1.0, 0.5], ['keng', 2.4, 0.3]]))
def TAN():
    d = BAI(**dict({f'c{i}': dict(ma=m, hd=[dung([v[0], v[1] - 1.4], 180)], bieucam_co=dict(surprised=0.6, sad=0.4), nhin=[[0, 'nv:vl']]) for i, (m, v) in enumerate(CHINH)}, **{f'm{i}': dict(ma=m, hd=[dung([v[0], v[1] + 1.4], 0)], bieucam_co=dict(surprised=0.6, sad=0.4), nhin=[[0, 'nv:vl']]) for i, (m, v) in enumerate(MA) if i != 1})); d.pop('m1'); return d
shot('s42', dai=4.0, **QM, nv=dict(TAN(), vl=VLd(di([-0.2, 0.2], [2, 0.2], 0, 4.0))), may=[dict(t=0, vi=[-6, 4, 0.2], nhin=[2, 1, 0.2], fov=60)])
CQ = [CHINH[2][1][0], CHINH[2][1][1] - 1.4]
shot('s43', dai=5.0, **QM, nv=dict(TAN(), c2=dict(ma='chu-quyen', hd=[dung(CQ, 160, 'chap')]), vl=VLd(di([2, 0.2], [3, 0.2], 0, 5.0))), may=[cam('c2', goc=-30, xa=0.9, fov=30)], chu=[dict(text='Chu Quyền — Nguyên Thiên phái', kieu='goc', tu=2.0, den=4.6)],
     thoai=[noi('cq', 'c2', 0.6, 'Đạo hữu thuộc môn phái nào? Tại hạ Chu Quyền, đệ tử Nguyên Thiên phái.')])
shot('s44', dai=5.0, **QM, nv=dict(TAN(), vl=VLd(di([3, 0.2], [10, 0.2], 0, 5.0))), may=[dict(t=0, vi=[0, 1.8, 5], nhin=dict(nv='vl', bo='nguc'), fov=52, den=dict(vi=[6, 1.8, 5]))])
DTM = [MA[2][1][0] - 2, MA[2][1][1] + 1.4]
shot('s45', dai=4.0, **QM, nv=dict(TAN(), m2=dict(ma='de-tu-vo-phong', hd=[dung(DTM, 90)], nhin=[[0, [14, 1.4, 0.2]]], bieucam_co=dict(angry=0.7, happy=0.3))), may=[cam('m2', goc=-25, xa=0.75, fov=28)], thoai=[noi('dtmt', 'm2', 0.4, 'Giết sư huynh ta — ta nhớ mặt ngươi rồi.', nghi=True)])
VL2 = [14, 0.2]
shot('s46', dai=4.0, **QM, nv=dict(vl=VLd(di([12, 0.2], VL2, 0, 1.0), dung(VL2, 90, t0=1.0), dung(VL2, -100, t0=1.6, tu_huong=90, xoay=0.5), khong_chop=True, bieucam_co=dict(angry=0.4))), may=[CAM_THAP(goc=-60, xa=1.5)], hk=dict(va=[[1.6, 0.1]]))
shot('s47', dai=5.0, **QM, nv=dict(vl=VLd(dung(VL2, -100), khong_chop=True, bieucam_co=dict(angry=0.5, relaxed=0.5))), may=[dict(MAT, den=dict(fov=21))], hk=dict(loc='saturate(0.5) contrast(1.2)'),
     thoai=[dan(0.4, 'Tu sĩ nào nhìn thấy đôi mắt ấy — đều hít một hơi lạnh: trong mắt đầy tử tịch, chứa sát cơ khó tưởng; từng đợt hàn ý cuộn trào trong lòng người.')])
shot('s48', dai=4.0, **QM, hu=[dict(loai='suong-gia', nv='m2', tu=0.6)], nv=dict(TAN(), m2=dict(ma='de-tu-vo-phong', hd=[dung(DTM, 90), tt(DTM, 90, t0=1.0, head=[0.5, 0, 0], spine=[0.1, 0, 0])], khong_chop=True, bieucam=[[0.2, dict(surprised=1, sad=0.8)]])), may=[cam('m2', goc=20, xa=0.75, fov=28)])
MAU_BANG = [dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.9 + i * 0.1, DTM[0] + 0.2, 1.5, DTM[1]], [1.5 + i * 0.1, DTM[0] + 0.5 + 0.05 * i, 0.02, DTM[1] + 0.1 * (i - 2)]], co=0.3, mau=[0.75, 0.2, 0.25]) for i in range(5)]
shot('s49', dai=4.6, **QM, hu=MAU_BANG + [PK([[0.4, DTM[0] + 1.2, 1.4, DTM[1]], [0.9, DTM[0], 1.4, DTM[1]], [1.2, DTM[0] - 1.2, 1.4, DTM[1]]]), dict(loai='suong-gia', nv='m2', tu=1.0)],
     nv=dict(TAN(), m2=dict(ma='de-tu-vo-phong', hd=[tt(DTM, 90, head=[0.5, 0, 0]), dict(hd='nga', vi=DTM, huong=90, t0=2.2)], bieucam=[[0.9, dict(aa=0.8)]])), cham=[[0.4, 3.6, 0.5]], may=[dict(t=0, vi=[DTM[0] + 1.6, 1.3, DTM[1] + 2.2], nhin=[DTM[0], 1.0, DTM[1]], fov=46)], hk=dict(va=[[0.9, 0.12]]), am=dict(sfx=[['keng', 1.5, 0.3], ['keng', 1.7, 0.3]]))
shot('s50', dai=4.0, **QM, nv=dict({k: dict(v, hd=[v['hd'][0], di(v['hd'][0]['vi'], [v['hd'][0]['vi'][0] - 10, v['hd'][0]['vi'][1] * 2], 1.6, 4.0)]) for k, v in TAN().items()}), may=[dict(t=0, vi=[-2, 3, 8], nhin=[0, 1, 0], fov=60)])
# ĐOẠN G — BA NGÀY
BA_NGAY = [dict(loai='suong-gia', nv='a', tu=0.9), dict(loai='suong-gia', nv='c', tu=4.0), dict(loai='vat', ten='bat', vi=[5.2, 1.6, 0.2], co=3, mau=BANG, tu=4.0)]
shot('s51', dai=6.0, **QM, hu=BA_NGAY, nv=dict(vl=VLd(di([-6, 0.2], [8, 0.2], 0, 6)), a=dict(ma='hac-y-nhan', hd=[dung([-2, 0.2], -90), dict(hd='nga', vi=[-2, 0.2], huong=-90, t0=1.6)], bieucam_co=dict(angry=0.6)), b=dict(ma='de-tu-huyen-dao-nam', hd=[bay([[1.8, 8, 3, -4], [2.6, 6, 3, -4], [3.6, 14, 4, -8]])]), c=dict(ma='ma-truong-lao', hd=[dung([5.6, 0.4], -90), tt([5.6, 0.4], -90, t0=3.2, handR=[-0.3, 1.5, 0.6], fingR='palm'), dict(hd='nga', vi=[5.6, 0.4], huong=-90, t0=5.0)])),
     may=[dict(t=0, vi=[0, 2.4, 8], nhin=dict(nv='vl', bo='nguc'), fov=60)], chu=[dict(text='ba ngày', kieu='goc', tu=0.3, den=5.6)], hk=dict(va=[[0.9, 0.1], [4.0, 0.12]]),
     thoai=[dan(0.3, 'Cứ thế — dọc đường, kẻ nào mạo phạm — đều trong một lần phất tay của Vương Lâm, thành tinh thể băng. Ngay Trúc Cơ hậu kỳ cũng không chống nổi. Chết mấy người — ai nấy đều tránh xa, không dám trêu vào. Ba ngày — tu sĩ chết dưới tay Vương Lâm không đếm xuể.')])
# ĐOẠN H — CẤP BẬC (minh hoạ bầu trời sao)
THANG = [dict(loai='loe-diem', vi=[-3 + i * 1.5, 0.6 + i * 0.9, -3], tu=0.4 + i * 0.6, mau=['trang', 'vang2', 'vang', 'lam2', 'tim'][i], co=0.12) for i in range(5)]
shot('s52', dai=7.0, **MC, hu=THANG, nv={f'n{i}': dict(ma=['de-tu-hnp', 'ly-truong-lao', 'trung-nien-huyen-dao', 'phac-nam-tu', 'ao-anh-lao-gia'][i], hd=[dung([-3 + i * 1.5, -3], 0, 'sau', cao=0.6 + i * 0.9)], co=0.7) for i in range(1, 5)}, may=[dict(t=0, vi=[0, 2.6, 5.4], nhin=[0, 2.2, -3], fov=58)], hk=SAO,
     chu=[dict(text='Kết Đan → 2 · Nguyên Anh → 3 · Hoá Thần → 4 · Anh biến → 5', kieu='goc', tu=0.6, den=6.6)],
     thoai=[dan(0.3, 'Nâng cấp tu chân quốc — trừ vài sự kiện đặc biệt — dưới cấp năm chỉ có một cách: tu sĩ bản địa tự tu tới Kết Đan, Nguyên Anh, Hoá Thần, Anh biến. Tu chân quốc cấp một có người Kết Đan thì tự động lên cấp hai; có Nguyên Anh lên cấp ba; có Hoá Thần lên cấp bốn; có Anh biến lên cấp năm.')])
shot('s53', dai=6.0, **MC, hu=[dict(loai='hat-linh', tam=[0, 1.6, -2], r=0.3, cao=1.2, n=60, mau='vang2')], nv=dict(dict(a=dict(ma='phac-nam-tu', hd=[dung([0, -2], 0, 'sau', cao=1.0)], hon=[1, 0.9, 0.6], hon_mo=0.9)), **{f'q{i}': QUY(i, 1.0 + i * 0.35, 3.0) for i in range(6)}), may=[dict(t=0, vi=[0, 2.2, 5], nhin=[0, 1.6, -2], fov=56)], hk=SAO, chu=[dict(text='nghìn năm · vạn năm', kieu='goc', tu=0.6, den=5.6)],
     thoai=[dan(0.3, 'Lên cấp như thế — ngoài thời gian còn cần cơ duyên lớn; càng lên càng khó — thường nghìn năm không có một lần; ba lên bốn, bốn lên năm — vạn năm chưa chắc thành. Nhưng đó là cách duy nhất. Theo thời gian — rồi cũng có người, hoặc cơ duyên, hoặc thiên tư, hoặc có người giúp — đủ điều kiện giúp nước mình lên cấp. Những người ấy — không ngoại lệ, trở thành lãnh tụ nước mình.')])
BD = lambda diem, tu=0.6, lau=4: dict(boicanh='ban-do', gio='sang', bc=dict(diem=diem, tu=tu, lau=lau))
shot('s54', dai=7.0, **MC, hu=[dict(loai='loe-diem', vi=[2.4, 2.4, -3], tu=4.0, mau='tim', co=1.0)], nv=dict(a=dict(ma='trung-nien-huyen-dao', hd=[dung([-1.2, -2], 60)], co=0.8), b=dict(ma='ao-anh-lao-gia', hd=[dung([1.6, -2.4], -60, 'sau')], co=1.8, hon=[0.8, 0.7, 1.0], hon_mo=0.9)), may=[dict(t=0, vi=[0, 2, 5], nhin=[0, 1.8, -2], fov=58)], hk=SAO,
     thoai=[dan(0.3, 'Tu chân quốc tới cấp bốn mới có tư cách dự vực ngoại chiến trường. Nhưng luận thực lực — cấp bốn không thể sánh cấp năm. Chênh cảnh giới không bù được bằng số lượng: cao thủ tột đỉnh cấp bốn — Hoá Thần hậu kỳ — đặt ở cấp năm lập tức chỉ là hạng hai; trước Anh biến, yếu như trẻ con. Không quá lời mà nói — nếu không có gì bất ngờ, một Anh biến có thể diệt một nước cấp bốn; chuyện ấy trong lịch sử đã xảy ra không chỉ một lần.')])
shot('s55', dai=5.0, **BD([['cấp 4', 0.3, 0.5, 1.0], ['cấp 4', 0.5, 0.55, 1.0], ['cấp 4', 0.7, 0.5, 1.0], ['cấp 5', 0.2, 0.2, 1.3], ['cấp 5', 0.8, 0.2, 1.3]]), nv={}, may=[dict(t=0, vi=[0, 1.4, 3.4], nhin=[0, 1.2, 0], fov=52)], hk=MH,
     thoai=[dan(0.3, 'Nên vực ngoại chiến của cấp bốn, nói trắng ra — chỉ là quân cờ đối kháng của các nước cấp năm chống lưng. Vực ngoại chiến quyết định thật sự — là giữa các nước cấp năm.')])
shot('s56', dai=6.0, **BD([['cấp 5', 0.5, 0.5, 1.6], ['linh mạch cạn', 0.3, 0.7, 0.9], ['→ cấp 6', 0.5, 0.15, 1.2]]), nv={}, may=[dict(t=0, vi=[0, 1.4, 3.4], nhin=[0, 1.2, 0], fov=52)], hk=MH,
     thoai=[dan(0.3, 'Một tu chân quốc tới cấp năm — vấn đề nghiêm trọng nhất phải đối mặt là tài nguyên và vật liệu: quốc lực khổng lồ, tu sĩ vô số — không giải quyết kịp, chờ họ là nước mất người tan. Dù cướp nước cấp thấp cũng không bù nổi. Cách giải quyết duy nhất — lên cấp sáu.')])
KHE = [dict(loai='vet-nut', vi=[x, 2 + (i % 3), -4], huong=40 * i, dai=6, tu=-3, rong=0.4) for i, x in enumerate([-4, -1, 2, 5])] + [dict(loai='cuon-gio', tam=[-1, 1.2, -1], r=2.5, cao=3, tu=0.6, den=7), dict(loai='suong-den', nv='a', tu=2.0, an=2.6), dict(loai='trieu-han', tam=[3, 2, -2], r=1.6, toc=3, n=200, cao=1, co=0.1, mau=[0.3, 0.1, 0.4], tu=3.6), dict(loai='man-sang', vi=[3, 0, -2], r=1.2, tu=3.6, khu=5, mau=0x603080)]
shot('s57', dai=7.0, boicanh='mong-canh', gio='dem', bc={}, hu=KHE, nv=dict(a=dict(ma='trung-nien-huyen-dao', hd=[dung([-1, -1], 30)], hon=[0.9, 0.8, 0.7], hon_mo=0.9), b=dict(ma='ao-anh-lao-gia', hd=[dung([3, -2], -30), dict(hd='dung', vi=[200, 200], huong=0, t0=4.6)]), c=dict(ma='da-tu-tai', hd=[di([-4, 2], [4, 2], 0, 7)], hon=[0.7, 0.85, 1], hon_mo=0.9)),
     may=[dict(t=0, vi=[0, 2.4, 7], nhin=[0, 1.6, -2], fov=60, den=dict(vi=[0, 2.6, 8.4]))], hk=dict(SAO, loc='hue-rotate(30deg) saturate(1.2) contrast(1.15)'), chu=[dict(text='Vực ngoại chiến trường', kieu='goc', tu=1.0, den=6.6)],
     thoai=[dan(0.3, 'Năm lên sáu — liên minh tu chân cao cấp chỉ quy định một cách: vực ngoại chiến trường — một không gian đầy khe nứt, vô biên vô tận, đầy cương phong dễ dàng diệt cao thủ Hoá Thần. Bị cương phong thổi trúng — trừ khi đã Anh biến, lập tức bị nung thành tro. Quỷ dị nhất là khe không gian không biết lúc nào xuất hiện — bị cuốn vào, ngay Anh biến lão quái cũng khó thoát. Chỉ cường giả nước cấp sáu mới đi lại tự do trong đó.')])
TINH = [dict(loai='qua-cau', vi=[0, 2.4, -3], r=0.9, mau=[0.45, 0.35, 0.9], tu=3.0), dict(loai='hat-linh', tam=[0, 2.4, -3], r=1.3, cao=1.2, n=60, mau='tim2', tu=3.0)]
shot('s58', dai=7.0, **MC, hu=TINH + [dict(loai='hao-quang', nv='a', tu=4.6, mau='vang')], nv=dict(a=dict(ma='trung-nien-huyen-dao', hd=[dung([0, -0.6], 0, 'sau')], co=0.8)), may=[dict(t=0, vi=[0, 2, 5], nhin=[0, 2, -2], fov=56)], hk=SAO, chu=[dict(text=x, kieu='goc', tu=0.4 + i * 0.6, den=1.0 + i * 0.6) for i, x in enumerate(['1', '2', '…', '1000 thắng liên tiếp'])],
     thoai=[dan(0.3, 'Mấy trăm năm một trận đại chiến vực ngoại, các bên đều từ cấp bốn trở lên — do cả liên minh cho phép và thúc đẩy. Nước nào thắng liên tiếp quá nghìn trận — được lên cấp sáu, được nhiều vật liệu, công pháp; còn được cử một đại diện nhận liên minh truyền công, lên thẳng trên Anh biến. Phần thưởng khiến các nước cấp năm phát cuồng — là được liên minh tặng một tinh cầu làm căn cứ — vì với người tu, linh khí và thiên tài địa bảo là gốc.')])
VONG5 = [dict(loai='qua-cau', vi=[0, 2.4, -3], r=0.7, mau=[0.9, 0.85, 0.5])] + [dict(loai='qua-cau', vi=[round(math.cos(i * 1.2566) * 2.2, 2), round(2.4 + math.sin(i * 1.2566) * 1.2, 2), -3], r=0.25, mau=[0.5, 0.7, 1.0], tu=0.6 + i * 0.5) for i in range(5)]
shot('s59', dai=6.0, **MC, hu=VONG5, nv={}, may=[dict(t=0, vi=[0, 2.4, 4], nhin=[0, 2.4, -3], fov=56)], hk=SAO, chu=[dict(text='cấp 1 → 5 tuần hoàn quanh cấp 6', kieu='goc', tu=1.0, den=5.6)],
     thoai=[dan(0.3, 'Có một tinh cầu — là biểu tượng của cấp sáu. Nhưng khảo hạch của liên minh cực nghiêm: bước một — thắng nghìn trận liên tiếp, được tặng tinh cầu; bước hai — trong thời hạn quy định, tinh cầu ấy phải có đủ các nước cấp một tới cấp năm hoàn chỉnh, thành một vòng tuần hoàn.')])
shot('s60', dai=6.0, **MC, hu=VONG5 + [dict(loai='ban-tay-khi', dich='x', troi=4, tu=3.0, chop=4.0, lon=2)], nv=dict(x=dict(ma='hac-y-nhan', hd=[dung([2.2, -3], 0, cao=1.8)], co=0.6)), may=[dict(t=0, vi=[0, 2.4, 4.5], nhin=[0, 2.4, -3], fov=58)], hk=SAO,
     thoai=[dan(0.3, 'Vực ngoại chiến là cách duy nhất để cấp năm lên sáu — gần như tinh cầu tu chân nào cũng diễn ra. Thường thì nước cấp sáu trên tinh cầu không can thiệp; nhưng cũng có ngoại lệ: nếu cấp sáu chèn ép, tinh cầu ấy không thể có nước cấp sáu thứ hai — chỉ là rất hiếm. Đa số nước cấp năm đoán: sáu lên bảy — e liên quan tới việc tinh cầu ấy từng có mấy nước cấp sáu.')])
DON = [dict(loai='vat', ten=t, vi=[x, 0.6 + (i % 3) * 0.5, -1 - (i % 2)], rot=[i * 0.6, i, 0], co=1.6, mau=[0.6, 0.6, 0.65]) for i, (t, x) in enumerate([('kiem-bac', -2), ('ngoc-phu', -0.6), ('bat', 0.8), ('tang-da', 2), ('lenh-bai', 3)])]
shot('s61', dai=6.0, boicanh='mong-canh', gio='dem', bc={}, hu=DON, nv={f'd{i}': dict(ma='de-tu-thi-am', hd=[bay([[0, -4 + i * 2, 0.6, 1.5], [6, -3 + i * 2, 0.8, 0]])], co=0.9) for i in range(4)}, may=[dict(t=0, vi=[0, 2.0, 5], nhin=[0, 1, -1], fov=58)], hk=SAO, chu=[dict(text='≤ cấp 3 · tu vi ≤ Kết Đan', kieu='goc', tu=1.0, den=5.6)],
     thoai=[dan(0.3, 'Vực ngoại đánh nhau nhiều — để lại rất nhiều xác và vật liệu bỏ đi — cần có người dọn định kỳ. Nước cấp sáu quy định nghiêm: chỉ nước cấp ba trở xuống được làm. Trong đó có những vật liệu — với nước cấp thấp, không kém thiên tài địa bảo. Theo phe cấp năm đứng sau các nước cấp bốn, chiến trường lại chia thành nhiều khu — cứ thế mà xuống.')])
S[-1]['nv'] = {f'd{i}': dict(ma='de-tu-thi-am', hd=[bay([[0, -4 + i * 2, 0.6, 1.5], [6, -3 + i * 2, 0.8, 0]])]) for i in range(4)}
shot('s62', dai=7.0, **QM, hu=[dict(loai='man-sang', vi=[0, 0, 0], r=60, tu=-3, mau=0xb0a0d0), dict(loai='va-cham', vi=[40, 8, 0], tu=3.6, co=2, mau='tim')], nv=dict(a=dict(ma='trung-nien-huyen-dao', hd=[bay([[2.6, 60, 10, 0], [3.6, 41, 8, 0], [4.6, 55, 12, 0]])])), may=[dict(t=0, vi=[0, 90, 90], nhin=[0, 0, 0], fov=62, den=dict(vi=[0, 110, 110]))], hk=MH,
     thoai=[dan(0.3, 'Tranh giành không kể cấp bậc — Triệu quốc cấp ba cũng vậy: để giành việc dọn dẹp vực ngoại — mới có Quyết Minh cốc. Ngoài cốc có một đại trận phong ấn — do một Hoá Thần của nước cấp bốn phụng mệnh bày từ mấy nghìn năm trước: tu sĩ từ Kết Đan trở lên, dưới Hoá Thần — đều không vào được. Cũng vì thế — Đằng Hoá Nguyên dù nhờ thuật thiên toán của một tu sĩ tiên phong đạo cốt mà biết Vương Lâm ở trong cốc, cũng không vào giết được.')])
COT_SANG = [dict(loai='vet-sang', a=[0, 0, 0], b=[0, 60, 0], tu=0.8, mau='trang'), dict(loai='man-sang', vi=[0, 0, 0], r=1.2, tu=0.8, mau=0xffffff)]
shot('s63', dai=7.0, **QM, hu=COT_SANG + [dict(loai='co-phuon', vi=[6, 0, -8], mau=0x141216, cao=2.4, huong=90)], nv=dict(a=dict(ma='de-tu-thi-am', hd=[dung([0, 0], 0), bay([[1.2, 0, 0, 0], [3.0, 0, 30, 0]], t0=1.2)]), dh=dict(ma='dang-hoa-nguyen', hd=[dung([5.4, -8], 120, 'sau')], bieucam_co=dict(angry=0.6))), may=[dict(t=0, vi=[2.4, 2, 6], nhin=[2, 3, -3], fov=62)], hk=MH, chu=[dict(text='50 năm', kieu='goc', tu=3.0, den=6.6)],
     thoai=[dan(0.3, 'Quyết Minh cốc không chỉ là chỗ tranh việc dọn — còn là lối vào vực ngoại duy nhất đặt ở Triệu quốc. Ngoài giới hạn cấp ba, liên minh còn quy định: người vào dọn tu vi không quá Kết Đan. Thường khi tư cách đã định, Trúc Cơ ở lại trong cốc được truyền thẳng vào vực ngoại, không cần ra cốc — tới khi mãn hạn năm mươi năm mới được truyền về. Đằng Hoá Nguyên biết rõ điều ấy — nên mới giết cả tộc, thu hồn phách, ép Vương Lâm ra khỏi cốc. Không thì — muốn giết Vương Lâm, phải chờ năm mươi năm.')])
# ĐOẠN I — ÁC MA TRONG CỐC (đêm, đống lửa)
LUA = [dict(loai='vat', ten='lo-suoi', vi=[0, 0, 0], co=1.0)]
shot('s64', dai=5.0, boicanh='man-hoang', gio='dem', bc=dict(trong=True), hu=LUA, nv={f'n{i}': dict(ma=['de-tu-huyen-dao-nam', 'hoang-y-de-tu', 'de-tu-vo-phong', 'de-tu-hnp'][i], hd=[dict(hd='ngoi-bet', vi=[round(math.cos(i * 1.57) * 1.3, 2), round(math.sin(i * 1.57) * 1.3, 2)], huong=round(math.degrees(math.atan2(-math.cos(i * 1.57), -math.sin(i * 1.57)))))], nhin=[[1.6 + i * 0.4, [4, 1, 4]]], bieucam_co=dict(sad=0.4, surprised=0.4)) for i in range(4)},
     may=[dict(t=0, vi=[2.6, 1.3, 2.4], nhin=[0, 0.7, 0], fov=52)], thoai=[dan(0.3, 'Lúc này — gần như cả Quyết Minh cốc đều biết: có một ác ma giết người, tu vi cao không lường; có người phân tích hắn đã Kết Đan — không biết bằng cách nào mà vào được cốc.')])
shot('s65', dai=5.0, **QM, nv=dict(vl=VLd(di([-3, 0.2], [3, 0.2], 0, 5), khong_chop=True, bieucam_co=dict(angry=0.4, relaxed=0.5))), may=[CAM_THAP(goc=-50, xa=1.6)],
     thoai=[dan(0.3, 'Đầu óc cậu trống rỗng — căn bản không biết những ngày qua đã giết bao nhiêu người; càng không biết người còn sống trong cốc đã nghe tên biến sắc.')])
# ĐOẠN K — TẾ CHA MẸ (vách bắc, chạng vạng tím)
VB = dict(boicanh='vach-reu', gio='chang-vang', bc={})
TIM = dict(loc='hue-rotate(-20deg) saturate(0.85) brightness(0.9)')
shot('s66', dai=5.0, **VB, nv=dict(vl=VLd(di([-3, 2], [0, 1.2], 0, 3.0), dung([0, 1.2], 180, t0=3.0), nhin=[[3.0, [0, 20, -4]]])), may=[dict(t=0, vi=[2, 0.6, 5], nhin=[0, 6, -2], fov=60)], hk=TIM,
     thoai=[dan(0.3, 'Trèo lên là ra khỏi Quyết Minh cốc. Nhưng dưới đại trận phong ấn — ai định rời đi, vừa chạm trận là bị truyền ngược vào trong cốc.')])
shot('s67', dai=6.0, **VB, hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[1.0 + i * 0.1, 0.1, 1.5, 1.0], [1.6 + i * 0.1, 0.1 + 0.08 * i, 0.02, 0.6]], co=0.3, mau=[0.75, 0.2, 0.25]) for i in range(3)], nv=dict(vl=VLd(dung([0, 1.2], 180), tt([0, 1.2], 180, t0=0.6, spine=[0.35, 0, 0], handR=[0.02, 1.3, 0.15], fingR='palm'), khong_chop=True, mau=[0.9, 0.86, 0.86], bieucam=[[0.6, dict(aa=0.6, sad=1)]])),
     may=[cam(goc=-30, xa=0.9, fov=30)], hk=TIM, am=dict(nhac='tram'),
     thoai=[dan(1.4, 'Những ngày ấy — hễ nghĩ tới cha mẹ là tim quặn thắt, đau tới mức muốn rạch toang ngực mình; lần nào cũng phun mấy ngụm tâm huyết. Mấy lần như vậy — thân thể càng yếu; nhưng linh lực trong người — lại càng tiến về cực cảnh.')])
LE = [dict(loai='vat', ten='ngoc-gian', vi=[0.0 + sx * 0.035, 1.5, 1.08], rot=[0, 0, 1.5708], co=0.25, mau=[0.6, 0.05, 0.05], tu=2.6) for sx in (-1, 1)]
shot('s68', dai=6.0, **VB, hu=LE, nv=dict(vl=VLd(dung([0, 1.2], 180), dict(hd='quy', vi=[0, 1.2], huong=180, t0=0.6, lay=1.0), dict(hd='quy', vi=[0, 1.2], huong=180, t0=4.0), bieucam_co=dict(sad=1, aa=0.3))), may=[dict(t=0, vi=[1.6, 1.0, 3.6], nhin=[0, 0.8, 1.2], fov=48)], hk=TIM, am=dict(nhac='tram'),
     thoai=[nghi(2.6, 'Cha… mẹ… Thiết Trụ bất hiếu……')])
QUYv = lambda **k: VLd(dict(hd='quy', vi=[0, 1.2], huong=180), khong_chop=True, **k)
shot('s69', dai=3.6, **VB, hu=[dict(loai='loe-diem', vi=[0, 1.35, 1.05], tu=0.6, mau='do2', co=0.05)], nv=dict(vl=QUYv(bieucam_co=dict(sad=0.8))), may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=10, xa=0.4), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0.08]), fov=30)], hk=TIM, thoai=[noi('tdn', None, 1.2, 'Haizz……', vong=True, to=0.7)])
shot('s70', dai=4.0, **VB, nv=dict(vl=VLd(dict(hd='quy', vi=[0, 1.2], huong=180), dung([0, 1.2], 180, t0=1.6), bieucam_co=dict(angry=0.4, sad=0.5))), may=[cam(goc=-30, xa=0.8, fov=28)], hk=TIM, thoai=[vl4(2.2, 'Ngươi tỉnh từ bao giờ?', to=0.8)])
NGUC = dict(t=0, vi=dict(nv='vl', bo='nguc', goc=15, xa=0.5), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.02, 0.08]), fov=32)
shot('s71', dai=8.0, **VB, hu=[dict(loai='loe-diem', vi=[0, 1.35, 1.05], tu=0.2, mau='do2', co=0.05)], nv=dict(vl=VLd(dung([0, 1.2], 180), tt([0, 1.2], 180, t0=6.6, head=[0.3, 0, 0]), dung([0, 1.2], 180, t0=7.2), bieucam_co=dict(sad=0.5))), may=[NGUC], hk=TIM,
     thoai=[noi('tdn', None, 0.3, 'Năm ngày trước. Vương Lâm — lời nhắn của Đằng Hoá Nguyên, ta nghe rồi. Hồn kỳ là pháp bảo mà chỉ Nguyên Anh mới luyện được — nó phong được hồn phách. Chỉ cần hồn phách không tan — đợi ta khôi phục tu vi, ta tự có cách phục sinh họ.', vong=True)])
shot('s72', dai=9.0, **VB, hu=[dict(loai='loe-diem', vi=[0, 1.35, 1.05], tu=0.2, den=7.6, mau='do2', co=0.04)], nv=dict(vl=VLd(dung([0, 1.2], 180), bieucam_co=dict(sad=0.4, angry=0.3))), may=[cam(goc=25, xa=0.85, fov=30)], hk=TIM, chu=[dict(text='3 lần thuấn di', kieu='goc', tu=3.0, den=7.0)],
     thoai=[noi('tdn', None, 0.3, 'Đằng Hoá Nguyên giết người thân ngươi — là vì sợ ngươi chạy; đó là đang ép ngươi hiện thân. Vương Lâm — tinh hoa Nguyên Anh của ta còn lại không nhiều, chỉ đủ giúp ngươi ba lần thuấn di — ngươi phải dùng cẩn thận. Ta phải ngủ tiếp rồi. Nhưng ta khuyên ngươi — vào vực ngoại chiến trường. Ở đó — ta sẽ rút ngắn được thời gian hồi phục……', vong=True, to=0.85)])
shot('s73', dai=5.0, **VB, nv=dict(vl=VLd(dung([0, 1.2], 180), bieucam=[[0, dict(angry=0.3)], [1.4, dict(relaxed=0.2, angry=0.5)]])), may=[dict(cam(goc=-25, xa=0.75, fov=28), den=dict(fov=24))], hk=dict(TIM, fade_ra=0.5), chu=[dict(text='Tập sau: Hạt gạo xanh', kieu='giua', tu=3.8, den=5.0)],
     thoai=[dan(0.3, 'Đầu óc Vương Lâm — chưa bao giờ tỉnh táo đến thế.'), vl4(None, 'Ba lần……', to=0.7)])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
    for v in s.get('nv', {}).values():
        if isinstance(v, dict): v.pop('mau_tu', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-53', tieu_de='Tiên Nghịch — Tập 53: Cực cảnh giáng thế', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
