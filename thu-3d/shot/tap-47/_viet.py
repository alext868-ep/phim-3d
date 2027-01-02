# Sinh shot Tập 47 "Thi Âm Tông" (cuối Chương 94 – Chương 95) theo kich-ban/tap-47.md. Chạy: python shot/tap-47/_viet.py
# Bối cảnh: 'ban-do' / 'cho-huyen' / 'phe-tich' / 'hoang-mac' (minh hoạ DẪN) · 'hang-thi-am' (mới — kieu chinh: 8 cây gỗ tím r=9 + 49 vòng sáng; duong: đường hang dọc +x; nam-cot: năm cột cầu lửa lam).
# Trục: hang chính — VL hiện giữa trận nhìn +x (lối vào đường hang); đường hang bay trái → phải; hang năm cột — Mộc Nhũng trên cột giữa (2,·,−1), VL bay vào từ trái.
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
def qn(at, text, **k): return noi('qn', 'qn', at, text, **k)
VLA, QN, DT, MN, DTT = 'vuong-lam-27t-ao-den', 'lam-phu-quai-nhan', 'de-tu-thi-am', 'moc-nhung', 'da-tu-tai'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
BUA = [['bua-vang', 'upperChest', dict(pos=[(i - 4) * 0.045, 0.05 - abs(i - 4) * 0.02, 0.13])] for i in range(9)]
QUAN = [['quan-tai-nho', 'spine', dict(pos=[0, 0.1, -0.55])]]
MH = dict(loc='sepia(0.55) brightness(0.9) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)   # tranh minh hoạ cổ
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
HC = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='chinh'), **bc))
HD = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='duong'), **bc))
H5 = lambda **bc: dict(boicanh='hang-thi-am', gio='dem', bc=dict(dict(kieu='nam-cot'), **bc))
BE = [[round(math.cos(i / 8 * 2 * math.pi + math.pi / 8) * 9, 2), 4.8, round(math.sin(i / 8 * 2 * math.pi + math.pi / 8) * 9, 2)] for i in range(8)]
HBE = [round(math.degrees(math.atan2(-b[0], -b[2]))) for b in BE]
TG = lambda i, hd=None, **k: dict(dict(ma=DT, hd=hd or [dict(hd='toa-thien', vi=[BE[i][0], BE[i][2]], huong=HBE[i], cao=BE[i][1])], bieucam_co=dict(blink=1)), **k)
TG_MO = lambda i, t=0, **k: TG(i, hd=[dict(hd='toa-thien', vi=[BE[i][0], BE[i][2]], huong=HBE[i], cao=BE[i][1])], bieucam=[[t, dict(blink=0)]], **k)
TG8 = lambda mo=(), **k: {f'g{i}': (TG_MO(i, 0) if i in mo else TG(i)) for i in range(8)}
TG_QUY = lambda t0=0, hai=False: {f'g{i}': dict(ma=DT, hd=[dict(hd='toa-thien', vi=[BE[i][0], BE[i][2]], huong=HBE[i], cao=BE[i][1]), dict(hd='quy', vi=[BE[i][0], BE[i][2]], huong=HBE[i], cao=BE[i][1], t0=t0, **({'lay': t0 + 0.6} if hai else {}))], bieucam_co=dict(surprised=0.5, happy=0.3 if hai else 0)) for i in range(8)}
VL0 = [0, 0]
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd) or [dung(VL0, 90)], cam=CHAU_CO), **k)
QNd = lambda *hd, **k: dict(dict(ma=QN, hd=list(hd) or [dung([-1.0, -0.4], 90)], cam=BUA), **k)
TOAN_HANG = dict(t=0, vi=[14.5, 6.5, 0], nhin=[0, 2.4, 0], fov=60)

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='ong-sao', gio='dem', bc={}, nv=dict(vl=dict(ma='vuong-lam-27t-truc-co', hd=[bay([[0, 0, -0.9, 0], [9, 0, -0.9, 0]], lech=90)], cam=CHAU_CO)), may=[dict(t=0, vi=[-3, 0.2, 2.2], nhin=[1, -0.2, 0], fov=60)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Nguyên anh Ngô Vũ — lão tổ Thi Âm Tông — mở truyền tống trận, nhờ Vương Lâm tới tông cầu cứu sư huynh Dạ Tự Tại. Vương Lâm cùng A Ngốc bị hút vào ống sao.')])
shot('s02', dai=2.6, **HC(), may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 47: Thi Âm Tông', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — THI ÂM TÔNG (DẪN lớn, minh hoạ tranh cổ)
BD = dict(boicanh='ban-do', gio='sang', bc=dict(diem=[['Thiên Đạo Môn', 0.55, 0.42, 1.2], ['Huyền Đạo Tông', 0.35, 0.55, 1], ['Hằng Nhạc', 0.62, 0.62, 1], ['?', 0.14, 0.4, 1.4]], tu=0.8, lau=3))
shot('s03', dai=6.0, **BD, nv={}, may=[dict(t=0, vi=[0, 1.4, 3.4], nhin=[0, 1.2, 0], fov=52, den=dict(vi=[0, 1.4, 4.0]))], hk=MH, chu=[dict(text='Thi Âm Tông', kieu='goc', tu=1.0, den=5.6)],
     thoai=[dan(0.3, 'Thi Âm Tông — tông phái ma đạo trong Triệu quốc. Thực lực tuy không bằng Thiên Đạo Môn — đệ nhất ma đạo — nhưng hơn ở chỗ thần bí khó lường: không quá lời mà nói, Thi Âm Tông là tông phái bí ẩn nhất Triệu quốc.')])
DAN = [dict(ma=m, hd=[dung(v, h, t)], mau=c) for m, v, h, t, c in [('dan-lang', [-1, 0.6], 60, 'buong', None), ('dan-lang', [0.2, 1.2], 170, 'sau', [0.5, 0.45, 0.4]), ('dan-lang', [1.1, 0.4], -70, 'buong', [0.4, 0.42, 0.5])]]
shot('s04', dai=6.0, boicanh='cho-huyen', gio='chieu', bc={}, nv={f'd{i}': dict(d, hd=[d['hd'][0], tt(d['hd'][0]['vi'], d['hd'][0]['huong'], t0=1.5 + i * 0.6, head=[0, 0.4 * (1 if i % 2 else -1), 0]), dict(d['hd'][0], t0=2.1 + i * 0.6)]) for i, d in enumerate(DAN)},
     may=[dict(t=0, vi=[0, 1.7, 3.6], nhin=[0, 1.2, 0.7], fov=44)], hk=MH, thoai=[dan(0.3, 'Trong tông rốt cuộc bao nhiêu đệ tử, sơn môn ở đâu, có mấy cao thủ Nguyên Anh — bên ngoài hoàn toàn không biết. Thậm chí có lời đồn: Thi Âm Tông đã bị diệt môn từ nhiều năm trước, không một người sống.')])
shot('s05', dai=6.0, boicanh='phe-tich', gio='dem', bc=dict(han=0.6, quan_tai=dict(vi=[0, 0], mo=-3)), hu=[dict(loai='loe-diem', vi=[0.15, 0.85, 0.9], tu=2.0, mau='tim', co=0.12)], nv=dict(a=dict(ma=DT, hd=[dung([-1.1, 0.6], 90, 'chap')])),
     may=[dict(t=0, vi=[-0.4, 1.6, 3.4], nhin=[-0.2, 0.8, 0.4], fov=46)], hk=MH, chu=[dict(text='một đời — một thi', kieu='goc', tu=1.6, den=5.4)],
     thoai=[dan(0.3, 'Tông phái thấp điệu ấy — nhưng không thể bị quên, vì điều duy nhất thế nhân biết về nó: công pháp. Đệ tử Thi Âm Tông — cả đời chỉ một lần cơ hội tế luyện một cỗ thi thể; tế luyện thành công thì suốt đời không đổi.')])
shot('s06', dai=7.0, boicanh='man-hoang', gio='chang-vang', bc=dict(ngoai=True), hu=[dict(loai='hao-quang', nv='k', tu=0.6, mau='tim'), dict(loai='suong-den', nv='a', tu=4.6, an=5.6)],
     nv=dict(a=dict(ma=DT, hd=[dung([0, 0], 0, 'sau')]), k=dict(ma='thi-khoi-a-moc', hd=[dung([0.9, -0.6], 0)], co=1.35), **{f'x{i}': dict(ma='dan-lang', hd=[dung([-3 + i * 1.5, 4.5], 180)], bieucam_co=dict(surprised=0.8)) for i in range(5)}),
     may=[dict(t=0, vi=[0, 1.4, 7.5], nhin=[0, 1.6, 0], fov=50)], hk=MH,
     thoai=[dan(0.3, 'Một công pháp đầy sắc màu kỳ tích: đệ tử Thi Âm Tông ngoài tu vi bản thân, tu vi của thi khôi cũng là trọng điểm. Năm trăm năm trước, một đệ tử Trúc Cơ hậu kỳ — bên cạnh lại có một thi khôi Nguyên Anh! Người ấy cuối cùng mất tích khó hiểu — nhưng sự xuất hiện của hắn khiến cả giới tu chân Triệu quốc chấn động; nhất là kẻ tu vi thấp — ai cũng mơ được nhập Thi Âm Tông. Nhưng mặc người ta tìm thế nào — sơn môn ấy như làn khói mây, không ai tìm thấy.')])
BN = dict(boicanh='hoang-mac', gio='sang-suong', bc={}, dienanh=dict(preset='may-xam'))
KHI_DAT = [dict(loai='khoi', vi=[(i - 3) * 6, 0.3, -6 - (i % 3) * 5], cao=1.2, n=10, co=0.8, a=0.35, mau=[0.2, 0.12, 0.24]) for i in range(7)]
shot('s07', dai=6.0, **BN, hu=KHI_DAT, nv={}, may=[dict(t=0, vi=[0, 4, 12], nhin=[0, 1, -10], fov=58, den=dict(vi=[0, 6, 18]))], hk=dict(loc='saturate(0.35) brightness(0.9) hue-rotate(-10deg)'), chu=[dict(text='Cửu địa chi khí', kieu='goc', tu=2.4, den=5.6)],
     thoai=[dan(0.3, 'Cực tây Triệu quốc có một bình nguyên rộng lớn, quanh năm hàn khí bao phủ — người tu tiên cũng ít ai tới. Vì ngoài hàn khí, nơi đây còn có cửu địa chi khí — thứ ngay Nguyên Anh cũng không muốn chạm; dưới Nguyên Anh — chạm là bị thương.')])
CAM = dict(loai='man-sang', vi=[0, 0, -6], r=7, tu=0, vo=1.6, mau=0xb0a0c0)
shot('s08', dai=7.0, **BN, hu=KHI_DAT + [CAM], nv={f'm{i}': dict(ma=['hac-y-nhan', 'dan-lang', 'hac-y-nhan'][i % 3], hd=[dung([-3 + i * 1.2, 4], 180), di([-3 + i * 1.2, 4], [-4 + i * 1.6, -3 - (i % 2)], 2.0, 4.0), tt([-4 + i * 1.6, -3 - (i % 2)], 180, t0=4.6, spine=[0.45, 0, 0], head=[0.3, 0, 0])]) for i in range(6)},
     may=[dict(t=0, vi=[2, 3, 9], nhin=[0, 1, -2], fov=58)], hk=dict(MH, va=[[1.6, 0.15]]),
     thoai=[dan(0.3, 'Cấm chế lợi hại thế — ắt có trọng bảo. Nghĩ vậy không ít — mấy cự kiêu ma đạo dẫn đầu, vô số cao thủ ùa tới, loay hoay mãi mới phá được cấm chế, vào tìm. Nhưng điều khiến tất cả sửng sốt — bình nguyên chẳng có gì. Có kẻ tức tối đào cả dưới đất — cuối cùng vẫn không thu được gì. Lần tìm báu ấy thành một trò cười, bị chính đạo liên minh chê cười. Dần dần — nơi có cấm chế lợi hại mà không có bảo vật ấy, bị mọi người lãng quên.')])
shot('s09', dai=5.0, **dict(BN, gio='chang-vang'), hu=[dict(loai='vat', ten='mat-nuoc', vi=[0, 0.03, 0], co=14, mau=[0.18, 0.2, 0.16]), dict(loai='hoi-nuoc', vi=[0, 0, 0], r=14, tu=-3)], nv={},
     may=[dict(t=0, vi=[0, 14, 14], nhin=[0, 0, 0], fov=56, den=dict(vi=[0, 0.6, 2], nhin=[0, -2, -1]))], hk=dict(loc='saturate(0.5) brightness(0.85)', fade_ra=0.6), thoai=[dan(0.3, 'Ngay trung tâm bình nguyên có một vùng sương mù bao phủ. Trong sương — là một đầm lầy rộng mênh mông.')])
shot('s10', dai=6.0, **HD(ra=80), nv={}, may=[dict(t=0, vi=[-8, 1.2, 0], nhin=[20, 1.0, 0], fov=60, den=dict(vi=[-9.5, 1.3, 0]))], hk=dict(fade_vao=0.5),
     thoai=[dan(0.3, 'Dưới đầm là một hang động khổng lồ, thông bốn phương tám hướng, vô số nhánh; mỗi nhánh nối một hang nhỏ hơn, hang nhỏ lại toả vô số nhánh — cứ thế lặp lại, gần như cả lòng đất bình nguyên đều bị hang lớn hang nhỏ chiếm kín. Nơi này — chính là sơn môn Thi Âm Tông, tông ma đạo thần bí nhất Triệu quốc.')])
shot('s11', dai=6.0, **HC(), nv=TG8(), may=[dict(TOAN_HANG, den=dict(nhin=[0, 4.2, 0]))])
shot('s12', dai=5.0, **HC(vong=[[0, 49]]), nv=TG8(), may=[dict(t=0, vi=[BE[5][0] * 0.82, 2.4, BE[5][2] * 0.82], nhin=[BE[5][0], 2.2, BE[5][2]], fov=38, den=dict(vi=[0, 12, 0.5], nhin=[0, 0, 0], fov=54))], chu=[dict(text='49 vòng sáng', kieu='goc', tu=2.4, den=4.6)],
     thoai=[dan(2.6, 'Đếm kỹ — tất cả bốn mươi chín vòng.')])
shot('s13', dai=5.0, **HC(), nv=TG8(), may=[dict(t=0, vi=[-6, 6.5, 2], nhin=[BE[3][0], 5.4, BE[3][2]], fov=48, den=dict(vi=[-2, 6.5, 6], nhin=[BE[2][0], 5.4, BE[2][2]]))])
# ĐOẠN C — TRẬN SÁNG
LDX = [0.4, 0.2]
shot('s14', dai=4.0, **HC(vong=[[0.6, 5]]), hu=[dict(loai='loe-diem', vi=[0, 1.0, 0], tu=0.6, mau='trang', co=0.7)], nv=dict(TG8(), l=dict(ma=DT, mau=[0.3, 0.42, 0.75], hd=[dict(hd='dung', vi=[200, 200], huong=0), dung(LDX, 60, t0=0.8)])), cham=[[0.4, 2.8, 0.5]],
     may=[dict(t=0, vi=[-6, 3.2, 5], nhin=[0, 0.8, 0], fov=52)], hk=dict(va=[[0.6, 0.12]]), chu=[dict(text='5', kieu='goc', tu=0.8, den=3.8)])
VONG5 = HC(vong=[[-3, 5]])
shot('s15', dai=4.0, **VONG5, nv=dict(TG8(mo=(0,)), l=dict(ma=DT, mau=[0.3, 0.42, 0.75], hd=[dung(LDX, 60)])), may=[cam('g0', goc=-30, xa=0.9, fov=30)], thoai=[noi('tg', 'g0', 0.6, 'Từ đâu tới?')])
shot('s16', dai=5.0, **VONG5, nv=dict(TG8(mo=(0,)), l=dict(ma=DT, mau=[0.3, 0.42, 0.75], hd=[dung(LDX, 60, 'chap'), tt(LDX, 60, t0=0.2, spine=[0.35, 0, 0], handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='om', fingL='om')], bieucam_co=dict(sad=0.3))),
     may=[cam('l', goc=-30, xa=0.9, fov=30)], thoai=[noi('ldx', 'l', 0.3, 'Nhánh Thi Âm Tông Lỗ quốc — tu chân quốc cấp hai — Lâm Dịch, tới dự kiểm tra thăng cấp.'), noi('tg', 'g0', None, 'Động mười tám bên phải, đi đi.')])
shot('s17', dai=3.6, **VONG5, nv=dict(TG8(), l=dict(ma=DT, mau=[0.3, 0.42, 0.75], hd=[dung(LDX, 60), di(LDX, [12, 10], 1.0, 3.6)])), may=[dict(TOAN_HANG)])
shot('s18', dai=4.0, **HC(vong=[[0.3, 3], [1.4, 0], [1.8, 8], [2.8, 0], [3.0, 13]]), nv=TG8(mo=(0, 4)), may=[dict(TOAN_HANG)], hk=dict(va=[[0.3, 0.06], [1.8, 0.06], [3.0, 0.08]]), chu=[dict(text='13', kieu='goc', tu=3.0, den=3.9)])
shot('s19', dai=3.6, **HC(vong=[[0.5, 6]]), nv=TG8(mo=(0,)), may=[dict(t=0, vi=[-5, 6, 4], nhin=[0, 0.3, 0], fov=56)], hk=dict(va=[[0.5, 0.08]]), chu=[dict(text='6', kieu='goc', tu=0.6, den=3.4)])
shot('s20', dai=3.0, **HC(vong=[[-3, 6], [0.4, 13]]), nv=TG8(mo=(0, 1)), may=[cam('g1', goc=-30, xa=0.9, fov=30)], hk=dict(va=[[0.4, 0.1]]), chu=[dict(text='13', kieu='goc', tu=0.5, den=2.8)], thoai=[noi('tg', 'g1', 1.0, 'Ồ?')])
shot('s21', dai=3.6, **HC(vong=[[-3, 13], [0.4, 28]]), nv=TG8(mo=(0, 1, 2, 3)), may=[dict(t=0, vi=[-4, 7.5, -6], nhin=[0, 0.3, 0], fov=60)], hk=dict(va=[[0.4, 0.15]]), chu=[dict(text='28', kieu='goc', tu=0.5, den=3.4)], thoai=[noi('tg', 'g2', 1.2, 'Xem ra — có tiền bối tới.')])
shot('s22', dai=4.6, **HC(vong=[[-3, 28], [0.8, 30], [1.6, 34], [2.4, 38], [3.2, 40]]), hu=[dict(loai='hut-tui', vao=[0, 1.2, 0], tu_vi=[0, 4, 0], r=12, tu=0.4)], nv=TG8(mo=(0, 1, 2, 3)), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[-9, 3, 7], nhin=[0, 0.6, 0], fov=60)],
     hk=dict(rung=[[0.6, 0.6]], va=[[0.8, 0.06], [1.6, 0.06], [2.4, 0.08], [3.2, 0.12]]), am=dict(sfx=[['go-duc', 0.5, 0.6, 3.6]]), chu=[dict(text=x, kieu='goc', tu=0.8 + i * 0.8, den=1.6 + i * 0.8) for i, x in enumerate(['30…', '34…', '38…', '40'])])
shot('s23', dai=4.0, **HC(vong=[[-3, 40]]), nv=TG_QUY(0.6), may=[dict(t=0, vi=[-5, 7, 5], nhin=[0, 4.5, 0], fov=60)], thoai=[noi('tg', 'g0', 1.4, 'Cung nghênh tiền bối……', to=1.1)])
shot('s24', dai=4.0, **HC(vong=[[-3, 40], [0.3, 43]]), nv=TG_QUY(-3), may=[dict(t=0, vi=[0, 9, 4], nhin=[0, 0, 0], fov=56)], hk=dict(va=[[0.3, 0.2]]), chu=[dict(text='43', kieu='goc', tu=0.4, den=3.8)])
HC43 = HC(vong=[[-3, 43]])
shot('s25', dai=6.0, **HC43, nv=TG_QUY(0.4, True), may=[dict(t=0, vi=[BE[1][0] * 0.6, 5.8, BE[1][2] * 0.6 + 1.6], nhin=[BE[1][0], 5.0, BE[1][2]], fov=44)],
     thoai=[dan(0.6, 'Trận này mà sáng bốn mươi vòng — nghĩa là người tới có địa vị cao trong Thi Âm Tông. Quá bốn mươi vòng — ngoài địa vị cao, còn nghĩa là người tới là lão tổ Nguyên Anh.')])
# ĐOẠN D — TỚI
HAN = lambda tu=0.8: [dict(loai='hat-linh', tam=[-0.4, 1.0, -0.2], r=1.4, cao=1.4, n=60, mau='lam2', tu=tu), dict(loai='suong', vi=[0, 0.5, 0], tu=tu)]
TG_S = lambda: TG_QUY(-3, True)
shot('s26', dai=5.0, **HC43, hu=[dict(loai='loe-diem', vi=[0, 1.2, 0], tu=0.6, mau='trang', co=0.9)] + HAN(), nv=dict(vl=VLd(dict(hd='dung', vi=[200, 200], huong=0), dung(VL0, 90, t0=1.0), bieucam_co=dict(angry=0.2)), qn=QNd(dict(hd='dung', vi=[200, 200], huong=0), dung([-1.0, -0.4], 90, t0=1.2))),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[2.6, 1.5, 1.8], nhin=[-0.4, 1.3, -0.2], fov=46)])
TG_DUNG = lambda **k: {f'g{i}': dict(ma=DT, hd=[dung([BE[i][0], BE[i][2]], HBE[i], cao=BE[i][1])], bieucam_co=dict(surprised=0.3, angry=0.2)) for i in range(8)}
shot('s27', dai=3.0, **HC43, nv=dict(TG_S(), vl=VLd(), qn=QNd()), may=[cam('g2', goc=-30, xa=0.9, fov=30)], thoai=[noi('tg', 'g2', 0.4, 'Ồ…')])
PK = lambda duong, **k: dict({'loai': 'phi-kiem-la', 'duong': duong, 'mau': [[0, 'luc']], 'co': 0.7}, **k)
PK_QUANH = PK([[0.6, 0.2, 1.45, 0], [1.2, 1.2, 1.6, 0.6], [1.8, 0.4, 1.7, -1.2], [2.4, -1.1, 1.6, 0.4], [3.6, 0.9, 1.7, 0.2]])
PK_DUNG = PK([[0, 0.9, 1.7, 0.2], [9, 0.9, 1.7, 0.2]])
shot('s28', dai=3.6, **HC43, hu=[PK_QUANH] + HAN(-2), nv=dict(TG_DUNG(), vl=VLd(dung(VL0, 90), bieucam=[[0.5, dict(aa=0.6)]]), qn=QNd()), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[-3.5, 2.2, 3.5], nhin=[0, 1.4, 0], fov=54)], hk=dict(va=[[0.6, 0.1]]))
shot('s29', dai=4.0, **HC43, hu=[PK_DUNG, dict(loai='than-thuc', vi=[0, 1.3, 0], r=10, tu=0.4)], nv=dict(TG_DUNG(), vl=VLd(dung(VL0, 90), khong_chop=True, bieucam_co=dict(angry=0.3)), qn=QNd()), may=[cam(goc=-30, xa=0.75, fov=28)],
     thoai=[dan(0.4, 'Tám người trên gỗ — đều là Ngưng Khí tầng mười lăm. Nếu Vương Lâm có sát tâm — trong chớp mắt có thể chém cả tám.')])
shot('s30', dai=4.0, **HC43, hu=[PK_DUNG], nv=dict(TG_DUNG(), vl=VLd(), qn=QNd(nhin=[[0, [BE[4][0], 3, BE[4][2]]]], bieucam_co=dict(relaxed=0.2, sad=0.3))), may=[cam('qn', goc=-40, xa=0.9, fov=30)])
shot('s31', dai=3.6, **HC43, hu=[PK_DUNG], nv=dict(TG_DUNG(), vl=VLd(), qn=QNd()), may=[cam('g0', goc=-30, xa=0.9, fov=30)], thoai=[noi('tg', 'g0', 0.4, 'Tiền bối — ngài là……?')])
S[-1]['nv']['g0']['hd'] = [dung([BE[0][0], BE[0][2]], HBE[0], 'chap', cao=BE[0][1])]
shot('s32', dai=5.0, **HC43, hu=[PK_DUNG], nv=dict(TG_DUNG(), vl=VLd(dung(VL0, 60), khong_chop=True, bieucam_co=dict(angry=0.2), nhin=[[0, [BE[0][0], 6.2, BE[0][2]]]]), qn=QNd()), may=[cam(goc=-20, xa=0.8, fov=28)],
     thoai=[vl4(0.4, 'Tại hạ Vương Lâm. Phiền thông báo một tiếng với Dạ Tự Tại sư thúc — Vương mỗ có việc quan trọng cần báo.', to=0.85)])
shot('s33', dai=4.0, **HC43, hu=[PK_DUNG], nv=dict(TG_DUNG(), vl=VLd(dung(VL0, 60), di(VL0, [2, 1], 2.6, 4.0)), qn=QNd(dung([-1.0, -0.4], 60), di([-1.0, -0.4], [1, 0.4], 2.8, 4.0))), may=[cam('g0', goc=-25, xa=1.0, fov=30)],
     thoai=[noi('tg', 'g0', 0.3, 'Tiền bối — việc này chúng tôi không quyết được. Hay là ngài theo tôi tới gặp chấp sự trưởng lão?')])
shot('s34', dai=3.6, **HC43, nv=dict(TG_DUNG(), tdd=dict(ma=DT, cam=QUAN, hd=[bay([[0, BE[0][0], BE[0][1], BE[0][2]], [1.0, 6, 0, 2.2], [1.6, 6, 0, 2.2], [3.6, 14, 1.2, 6]], lech=90)]), vl=VLd(dung([2, 1], 60), di([2, 1], [12, 6], 2.0, 3.6)), qn=QNd(dung([1, 0.4], 60), di([1, 0.4], [11, 5.4], 2.2, 3.6))),
     may=[dict(t=0, vi=[-3, 3, 5], nhin=[6, 2, 2], fov=58)], thoai=[noi('tdd', 'tdd', 1.2, 'Tiền bối — mời.')])
S[-1]['nv'].pop('g0')
# ĐOẠN E — ĐƯỜNG HANG (bay dọc +x)
TDDd = lambda *hd, **k: dict(dict(ma=DT, hd=list(hd), cam=QUAN), **k)
DUONG = lambda t0=0, t1=4.6: dict(tdd=TDDd(bay([[t0, 0, 0.4, 0], [t1, 12, 0.4, 0]], lech=90)), vl=VLd(bay([[t0, -1.6, 0.4, 0.3], [t1, 10.4, 0.4, 0.3]], lech=90)), qn=QNd(bay([[t0, -3.0, 0.4, -0.3], [t1, 9, 0.4, -0.3]], lech=90)))
shot('s35', dai=4.6, **HD(), nv=DUONG(), may=[dict(t=0, vi=[-1, 1.5, 1.6], nhin=dict(nv='tdd', bo='nguc'), fov=52, den=dict(vi=[9, 1.5, 1.6]))],
     thoai=[dan(0.4, 'Giới tu chân lấy thực lực nói chuyện — tu vi Trúc Cơ của Vương Lâm tự nhiên đổi được sự kính trọng của thanh niên.')])
Q_V = [2, 1.2, 0]
QUAN_MO = [dict(loai='loe-diem', vi=[Q_V[0] - 0.26, Q_V[1] + 0.5, Q_V[2] + 0.05], tu=2.6, mau='do', co=0.03), dict(loai='loe-diem', vi=[Q_V[0] - 0.26, Q_V[1] + 0.5, Q_V[2] - 0.05], tu=2.6, mau='do', co=0.03)]
shot('s36', dai=5.0, **HD(), hu=QUAN_MO + [dict(loai='hat-linh', tam=Q_V, r=0.4, cao=0.8, n=20, mau='lam2')], nv=dict(tdd=TDDd(dung([2.6, 0], 90))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[0.9, 1.6, 0.9], nhin=[Q_V[0] - 0.3, 1.6, 0], fov=40)])
HANG2 = lambda **k: dict(dict(tdd=TDDd(dung([2.6, 0], -100)), vl=VLd(dung([0.6, 0.35], 80)), qn=QNd(dung([-0.6, -0.2], 80))), **k)
shot('s37', dai=5.0, **HD(), nv=HANG2(tdd=TDDd(dung([2.6, 0], -100), tt([2.6, 0], -100, t0=0.4, handL=[0.4, 1.2, -0.3], fingL='palm'), dung([2.6, 0], -100, t0=1.0), bieucam_co=dict(happy=0.5))), may=[cam('tdd', goc=-30, xa=0.9, fov=30)],
     thoai=[noi('tdd', 'tdd', 0.6, 'Tiền bối — thi khôi này là sư phụ tôi tặng, nghe nói thu được khi dọn dẹp vực ngoại chiến trường. Ngũ cảm thần thức cực nhạy thì không nói — mà sát khí quá nặng; tôi tốn bao tâm lực mới tế luyện thành.')])
shot('s38', dai=3.0, **HD(), nv=HANG2(vl=VLd(dung([0.6, 0.35], 80), khong_chop=True, bieucam_co=dict(relaxed=0.2))), may=[cam(goc=-30, xa=0.75, fov=28)], thoai=[vl4(0.3, 'Thi khôi của ngươi có tu vi Trúc Cơ sơ kỳ — không tệ.')])
shot('s39', dai=5.0, **HD(), nv=HANG2(tdd=TDDd(dung([2.6, 0], -100), bieucam=[[0.3, dict(surprised=0.7)], [3.0, dict(happy=0.3)]])), may=[cam('tdd', goc=-25, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Quan tài đựng thi khôi vốn chặn được thần thức — vậy mà đối phương nhìn một cái đã ra tu vi. Rõ ràng không phải Trúc Cơ thường — có khi đã Trúc Cơ hậu kỳ.'), noi('tdd', 'tdd', None, 'Tiền bối — kẻ sau lưng ngài…… là thi khôi của ngài?')])
shot('s40', dai=5.0, **HD(), nv=HANG2(tdd=TDDd(dung([2.6, 0], -100), nhin=[[0, 'nv:qn']], bieucam_co=dict(surprised=0.5, happy=0.4))), may=[dict(t=0, vi=[3.6, 1.7, 1.1], nhin=[0, 1.4, 0], fov=46)], chu=[dict(text='Phi thiên la sát', kieu='goc', tu=2.6, den=4.6)],
     thoai=[noi('tdd', 'tdd', 0.3, 'Tiền bối — thi khôi này linh tính dồi dào thế — ngài tế luyện thế nào vậy? Thi khôi có linh tính thế này — chỉ có phi thiên la sát của Dạ lão tổ mới có.')])
shot('s41', dai=3.6, **HD(), nv=HANG2(qn=QNd(dung([-0.6, -0.2], 80), bieucam=[[0.4, dict(angry=1, aa=0.8)]], nhin=[[0, 'nv:tdd']])), may=[cam('qn', goc=-20, xa=0.75, fov=28)], thoai=[qn(0.5, 'Oa! Oa… ka!', to=1.2)])
shot('s42', dai=3.0, **HD(), nv=HANG2(tdd=TDDd(dict(hd='bi-day', vi=[2.6, 0], huong=-100, den=[2.9, 0], bay=0.3), dung([2.9, 0], -100, t0=0.5), bieucam_co=dict(surprised=1))), may=[cam('tdd', goc=-30, xa=0.8, fov=28)],
     thoai=[noi('tdd', 'tdd', 0.4, 'Tiền bối — thi khôi của ngài đã tiến hoá tới mức nói được rồi ư?', to=1.1)])
shot('s43', dai=6.0, **HD(), nv=DUONG(0, 6), may=[dict(t=0, vi=[-1, 1.6, 1.8], nhin=dict(nv='tdd', bo='dau'), fov=46, den=dict(vi=[9, 1.6, 1.8]))],
     thoai=[noi('tdd', 'tdd', 0.2, 'Nói tới Thi Âm Tông Triệu quốc mình — ghê lắm đấy! Trên từ tu chân quốc cấp bốn, cấp năm, dưới tới cấp một, cấp hai — hầu như đều lấy chỗ mình làm trạm trung chuyển; như lần này kiểm tra thăng cấp của Thi Âm Tông cấp một cấp hai — cũng tổ chức ở đây đấy……', to=0.9), dan(None, 'Chưa tới một khắc đường — dù bực, Vương Lâm cũng nghe ra đại khái về Thi Âm Tông.')])
S[-1]['nv']['vl']['bieucam_co'] = dict(angry=0.4)
shot('s44', dai=3.0, **HD(ra=18), nv=dict(tdd=TDDd(bay([[0, 12, 0.4, 0], [3, 15, 0.4, 0]], lech=90)), vl=VLd(bay([[0, 10.4, 0.4, 0.3], [0.8, 11, 0.4, 0.3], [1.8, 19, 0.8, 0.2]], lech=90)), qn=QNd(bay([[0, 9, 0.4, -0.3], [0.9, 9.5, 0.4, -0.3], [2.0, 19, 0.8, -0.2]], lech=90))),
     may=[dict(t=0, vi=[8.5, 1.5, 1.6], nhin=[14, 1.0, 0], fov=54)], hk=dict(va=[[1.0, 0.1]]), am=dict(sfx=[['vut-nhanh', 1.0, 0.6]]))
# ĐOẠN F — MỘC NHŨNG (cột giữa (2,·,−1) cao 3.2)
CG = [2, -1]; CGC = 3.2
MNd = lambda *hd, **k: dict(dict(ma=MN, hd=list(hd) or [dict(hd='toa-thien', vi=CG, huong=-90, cao=CGC)]), **k)
VL5, QN5, TDD5 = [-2.2, 0.6], [-3.0, 0.0], [-1.4, 1.5]
KHI_X = [dict(loai='phun-khi', tu_vi=[CG[0] + math.cos(i / 4 * 6.283 + 0.5) * 4.5, 3.7, CG[1] + math.sin(i / 4 * 6.283 + 0.5) * 4.5], den_vi=[CG[0], CGC + 1.4, CG[1]], tu=0.4 + i * 0.2, mau=[0.3, 0.9, 0.7], day=0.02) for i in range(4)]
shot('s45', dai=5.0, **H5(), nv=dict(mn=MNd(bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[-6, 2.6, 6], nhin=[2, 2.8, -1], fov=58, den=dict(vi=[-7.2, 3.0, 7.2]))])
shot('s46', dai=6.0, **H5(), hu=KHI_X, nv=dict(mn=MNd(bieucam_co=dict(blink=1))), cham=[[0.6, 4.0, 0.5]], may=[cam('mn', bo='nguc', goc=-30, xa=1.8, fov=36)])
shot('s47', dai=3.6, **H5(), hu=[dict(loai='than-thuc', vi=[VL5[0], 1.3, VL5[1]], r=6, tu=1.0)], nv=dict(mn=MNd(bieucam=[[0, dict(blink=1)], [0.4, dict(blink=0, angry=0.5)]], nhin=[[0.4, 'nv:vl']]), vl=VLd(bay([[0, -8, 1, 3], [1.0, VL5[0], 0, VL5[1]]], lech=90), dung(VL5, 60, t0=1.0))),
     may=[cam('mn', goc=-40, xa=0.75, fov=28)], hk=dict(va=[[0.4, 0.08]]))
HAI5 = lambda **k: dict(dict(mn=MNd(nhin=[[0, 'nv:vl']]), vl=VLd(dung(VL5, 60)), qn=QNd(dung(QN5, 60))), **k)
shot('s48', dai=4.0, **H5(), nv=HAI5(tdd=TDDd(dung(TDD5, 60, 'chap'), tt(TDD5, 60, t0=0.2, spine=[0.3, 0, 0], handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='om', fingL='om'))), may=[cam('tdd', goc=-40, xa=1.0, fov=30)],
     thoai=[noi('tdd', 'tdd', 0.3, 'Trưởng lão — vị tiền bối này vừa ra từ truyền tống trận, mở bốn mươi ba vòng sáng — muốn gặp Dạ lão tổ.')])
shot('s49', dai=4.0, **H5(), nv=HAI5(mn=MNd(nhin=[[0, 'nv:vl']], bieucam=[[0.3, dict(surprised=0.4, angry=0.4)]]), tdd=TDDd(dung(TDD5, 60))), may=[cam('mn', goc=-35, xa=0.75, fov=28)],
     thoai=[noi('mn', 'mn', 0.3, 'Vị đạo hữu này — ai mở trận pháp Thi Âm Tông ta cho ngươi?'), vl4(None, 'Ngô Vũ!', to=1.0)])
MN_DUNG = dung(CG, -90, cao=CGC)
shot('s50', dai=4.6, **H5(), nv=HAI5(mn=MNd(dict(hd='toa-thien', vi=CG, huong=-90, cao=CGC), dict(MN_DUNG, t0=0.4), khong_chop=True, bieucam_co=dict(surprised=0.9)), tdd=TDDd(dung(TDD5, 60))), may=[cam('mn', bo='nguc', goc=-35, xa=1.4, fov=32)],
     thoai=[noi('mn', 'mn', 0.6, 'Ngô Vũ lão tổ — người đã mất tích mấy trăm năm? Ngài ấy…… ngươi là gì của ngài?', to=1.05), vl4(None, 'Đệ tử.')])
MNs = lambda **k: MNd(MN_DUNG, **k)
shot('s51', dai=5.0, **H5(), nv=HAI5(mn=MNs(bieucam=[[0, dict(surprised=0.6)], [2.6, dict(happy=0.8)]]), tdd=TDDd(dung(TDD5, 60))), may=[cam('mn', goc=-30, xa=0.75, fov=28)], chu=[dict(text='Mộc Nhũng — chấp sự trưởng lão', kieu='goc', tu=3.0, den=4.8)],
     thoai=[dan(0.3, 'Ngô Vũ — vai vế trong Thi Âm Tông Triệu quốc cực cao. Nếu lời đối phương là thật — lão tuyệt đối không được đắc tội.'), noi('mn', 'mn', None, 'Hoá ra là sư thúc về tông! Vãn bối Mộc Nhũng — không biết sư thúc cao danh quý tánh?')])
shot('s52', dai=3.6, **H5(), nv=HAI5(mn=MNs(), vl=VLd(dung(VL5, 60), bieucam_co=dict(happy=0.3))), may=[cam(bo='nguc', goc=-35, xa=1.4, fov=32)], thoai=[vl4(0.3, 'Tại hạ Vương Lâm. Cái xưng hô sư thúc gì đó — không dám nhận.')])
shot('s53', dai=4.0, **H5(), nv=HAI5(mn=MNs(bieucam=[[0, dict(happy=0.7)], [1.0, dict(angry=0.6)]], nhin=[[0.8, 'nv:tdd']]), tdd=TDDd(dung(TDD5, 60), dung(TDD5, -120, t0=2.2, tu_huong=60, xoay=0.4), di(TDD5, [-9, 4], 2.6, 4.0), bieucam=[[2.2, dict(sad=0.5, angry=0.3)]])),
     may=[dict(t=0, vi=[-4.5, 2.8, 4.5], nhin=[0, 2.2, 0], fov=58)], thoai=[noi('mn', 'mn', 0.6, 'Không có việc của ngươi nữa — về đi! Vương sư thúc để ta đưa tới chỗ Dạ lão tổ.'), noi('tdd', 'tdd', None, 'Vâng… vâng… (lẩm bẩm) người ta mới nói được có mấy câu……', to=0.6)])
VLc = [CG[0] - 1.0, CG[1] + 0.2]
HAI_COT = lambda **k: dict(dict(mn=MNs(nhin=[[0, 'nv:vl']]), vl=VLd(dung(VLc, 80, cao=CGC)), qn=QNd(dung(QN5, 60))), **k)
shot('s54', dai=5.0, **H5(), nv=dict(mn=MNs(nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.6)), vl=VLd(dung(VL5, 60), bay([[0.6, VL5[0], 0, VL5[1]], [1.6, VLc[0], CGC, VLc[1]]], t0=0.6, lech=90), dung(VLc, 80, cao=CGC, t0=1.6)), qn=QNd(dung(QN5, 60))),
     may=[dict(t=0, vi=[CG[0] - 2.6, CGC + 1.8, CG[1] + 2.4], nhin=[CG[0] - 0.5, CGC + 1.1, CG[1]], fov=48)], thoai=[noi('mn', 'mn', 2.0, 'Vương huynh — không biết sao lần này lão tổ không cùng về?')])
shot('s55', dai=4.0, **H5(), nv=HAI_COT(vl=VLd(dung(VLc, 80, cao=CGC), khong_chop=True, bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-30, xa=0.75, fov=28)], thoai=[vl4(0.3, 'Lão nhân gia — thi khôi có chút vấn đề, đang gấp xử lý.')])
shot('s56', dai=5.0, **H5(), nv=HAI_COT(mn=MNs(nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.4))), may=[cam('mn', goc=-35, xa=0.8, fov=28)],
     thoai=[noi('mn', 'mn', 0.3, 'Thi khôi của Ngô Vũ lão tổ — là loại chỉ kém phi thiên la sát của Dạ lão tổ. Thi khôi cấp càng cao, càng dễ có vấn đề. Nhưng với tu vi của lão tổ — chắc xử lý dễ như trở bàn tay.')])
NG = [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03], den=2.6)]]
shot('s57', dai=4.6, **H5(), hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[2.6, CG[0] - 0.2, CGC + 1.4, CG[1] + 0.3], [3.4, CG[0] + 3, CGC + 2, CG[1] - 6]], co=1.0), dict(loai='loe-diem', vi=[CG[0] - 0.2, CGC + 1.4, CG[1] + 0.3], tu=2.2, mau='lam2', co=0.08)],
     nv=HAI_COT(mn=dict(MNs(), hd=[MN_DUNG, tt(CG, -90, t0=0.8, cao=CGC, handR=[-0.1, 1.35, 0.35], fingR='cam'), tt(CG, -90, t0=2.6, cao=CGC, handR=[-0.3, 1.6, 0.5], fingR='palm')], cam=NG)), cham=[[0.4, 3.0, 0.5]], may=[cam('mn', bo='tayP', goc=-35, xa=0.9, fov=32)],
     thoai=[noi('mn', 'mn', 0.2, 'Vương huynh chờ chút — ta liên lạc Dạ lão tổ ngay.')])
shot('s58', dai=4.6, **H5(), nv=HAI_COT(vl=VLd(dung(VLc, 80, cao=CGC), nhin=[[0.2, [CG[0] + 4.5 * math.cos(0.5), 3.7, CG[1] + 4.5 * math.sin(0.5)]]], bieucam_co=dict(surprised=0.3))), may=[cam(goc=-50, xa=0.8, fov=30)],
     thoai=[vl4(0.6, 'Mộc huynh — khí tức cầu lửa lam này toả ra âm mà có dương — không phải vật thường.')])
shot('s59', dai=6.0, **H5(), nv=HAI_COT(mn=MNs(nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.7))), may=[cam('mn', bo='nguc', goc=-30, xa=1.3, fov=32)], chu=[dict(text='Lam viêm ma hoả', kieu='goc', tu=1.0, den=4.6)],
     thoai=[noi('mn', 'mn', 0.3, 'Vương huynh — lam viêm ma hoả này do kim đan của mấy cao thủ Kết Đan chính đạo liên minh mấy trăm năm trước hoá thành; sau được Dạ Tự Tại lão tổ tế luyện — thành một bảo vật nữa của Thi Âm Tông ta. Với việc tu luyện của bọn ta — lợi ích rất nhiều; nhất là thi khôi, càng có lợi lớn.')])
TAY = [VLc[0] + 0.3, CGC + 1.2, VLc[1] + 0.2]
CAU4 = [CG[0] + 4.5 * math.cos(0.5), 3.7, CG[1] + 4.5 * math.sin(0.5)]
shot('s60', dai=5.0, **H5(), hu=[dict(loai='phun-khi', tu_vi=CAU4, den_vi=TAY, tu=0.4, den=1.8, mau=[0.4, 0.65, 1.0], day=0.03), dict(loai='hat-linh', tam=TAY, r=0.12, cao=0.15, n=30, mau='lam', tu=1.4, den=2.6), dict(loai='qua-cau', vi=TAY, mau=[0.55, 0.8, 1.0], r=0.04, tu=2.8), dict(loai='suong', vi=TAY, tu=2.6)],
     nv=HAI_COT(vl=VLd(tt(VLc, 80, cao=CGC, handR=[-0.05, 1.2, 0.45], fingR='palm'))), cham=[[0.6, 4.0, 0.5]], may=[cam(bo='tayP', goc=-30, xa=0.6, fov=30)], am=dict(sfx=[['tach', 2.4, 0.4]]))
shot('s61', dai=5.0, **H5(), hu=[dict(loai='qua-cau', vi=TAY, mau=[0.55, 0.8, 1.0], r=0.04)], nv=HAI_COT(mn=MNs(nhin=[[0, TAY], [1.2, 'nv:vl']], bieucam=[[0, dict(surprised=0.5)], [1.4, dict(happy=0.6)]])), may=[cam('mn', goc=-30, xa=0.75, fov=28)],
     thoai=[noi('mn', 'mn', 0.3, 'Vương huynh — chiêu ngưng khói thành thực này, không có âm hàn chi khí thâm hậu thì khó mà làm được. Xem ra — Ngô Vũ sư thúc rất thương ngươi.'), dan(None, 'Chút nghi ngờ cuối cùng trong lòng Mộc Nhũng — cũng tan sạch khi đối phương lộ tay âm hàn linh lực ấy. Lão không biết: âm hàn chi khí Thi Âm Tông tu ra và âm hàn linh lực trong người Vương Lâm — trông tựa nhau, mà thật ra khác nhau một trời một vực.')])
# ĐOẠN G — DẠ TỰ TẠI (khói xanh tụ thành bóng người ở (2, 4.6, −1))
BONG = lambda **k: dict(dict(ma=DTT, hd=[dung([CG[0], CG[1] - 0.4], -90, 'sau', cao=CGC + 0.9)], mau=[0.2, 0.5, 0.42]), **k)
UY = [dict(loai='man-sang', vi=[CG[0], CGC, CG[1]], r=5, tu=2.2, khu=3.4, mau=0x40a080)]
shot('s62', dai=4.6, **H5(toi=0.5), hu=UY, nv=HAI_COT(mn=MNs(bieucam_co=dict(surprised=0.6))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[-5, 3.6, 5], nhin=[2, 3.6, -1], fov=58)], hk=dict(va=[[2.2, 0.2]], rung=[[2.2, 0.6]]), am=dict(sfx=[['huyen-ao', 0.5, 0.6, 3.6]]))
S[-1]['nv']['dtt'] = dict(BONG(), tu=2.0)
H5T = H5(toi=-3)
shot('s63', dai=3.6, **H5T, nv=HAI_COT(mn=MNd(dict(hd='quy', vi=CG, huong=-90, cao=CGC, lay=0.6)), vl=VLd(dung(VLc, 80, cao=CGC), khong_chop=True, bieucam_co=dict(surprised=0.7, angry=0.3)), dtt=BONG()), may=[dict(t=0, vi=[VLc[0] - 1.4, CGC + 1.5, VLc[1] + 1.4], nhin=[VLc[0] + 0.6, CGC + 1.1, VLc[1]], fov=44)], hk=dict(rung=[[0, 3.6]]))
shot('s64', dai=4.6, **H5T, nv=HAI_COT(mn=MNd(dict(hd='quy', vi=CG, huong=-90, cao=CGC)), dtt=BONG(bieucam_co=dict(angry=0.4))), may=[dict(cam('dtt', goc=-30, xa=1.2, fov=30), den=dict(fov=26))], hk=dict(fade_ra=0.5), chu=[dict(text='Tập sau: Lô đỉnh', kieu='giua', tu=3.6, den=4.6)],
     thoai=[noi('dtt', 'dtt', 0.6, 'Ngươi — chính là đệ tử của sư đệ Ngô Vũ?')])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-47', tieu_de='Tiên Nghịch — Tập 47: Thi Âm Tông', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
