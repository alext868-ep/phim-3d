# Sinh shot Tập 44 "Cực âm linh lực" (Chương 91) theo kich-ban/tap-44.md. Chạy: python shot/tap-44/_viet.py
# Bối cảnh: 'man-hoang' (rừng; ngoai = trời ngoài rừng; trong = khoảng trống) · 'phe-tich' (đi sâu, đại lộ, hố nước, đầm bùn) · 'ho-to-ong' (mới — B69 hố 300 trượng, đáy hang tổ ong; đáy ở y = −SAU) · 'mong-canh' (minh hoạ thượng cổ).
# Trục: Đằng Hoá Nguyên chạy phải → trái (−x); VL đi sâu trái → phải (+x); quái nhân tới từ phải.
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
def nghi(at, text): return noi('vl4', 'vl', at, text, nghi=True)
VL27, DHN, TK, TM, QN = 'vuong-lam-27t-truc-co', 'dang-hoa-nguyen', 'thi-khoi-a-moc', 'thi-mi', 'lam-phu-quai-nhan'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
RUNG = dict(boicanh='man-hoang', gio='sang-suong', bc={})
NGOAI = dict(boicanh='man-hoang', gio='sang-suong', bc=dict(ngoai=True), dienanh=dict(preset='may-xam'))
KHOANG = dict(boicanh='man-hoang', gio='sang-suong', bc=dict(trong=True))
PT = lambda gio='dem', han=1.0, **bc: dict(boicanh='phe-tich', gio=gio, bc=dict(han=han, **bc))
PTN = lambda han=0.3: dict(PT('sang-suong', han), dienanh=dict(preset='may-xam'))  # ban ngày phế tích: trời xám, không cháy trắng
SAU = 6
HO = lambda gio='dem', han=1.0, **bc: dict(boicanh='ho-to-ong', gio=gio, bc=dict(dict(r=22, sau=SAU, han=han), **bc))
DEM = dict(loc='brightness(1.2) saturate(0.8) hue-rotate(-12deg)')
TRONG = dict(loc='brightness(0.75) saturate(0.7) contrast(1.15)')
MINH = dict(loc='sepia(0.55) brightness(0.95) contrast(1.1)', fade_vao=0.3, fade_ra=0.3)  # tranh cổ ánh vàng cũ
DHd = lambda *hd, **k: dict(dict(ma=DHN, hd=list(hd), bieucam_co=dict(angry=0.4)), **k)
TKd = lambda *hd, **k: dict(dict(ma=TK, hd=list(hd)), **k)
TMd = lambda *hd, **k: dict(dict(ma=TM, hd=list(hd)), **k)
VLd = lambda *hd, **k: dict(dict(ma=VL27, hd=list(hd), cam=CHAU_CO), **k)
CAU = lambda vi, **k: dict({'loai': 'qua-cau', 'r': 0.07, 'mau': [1, 0.25, 0.2], 'vi': vi}, **k)
CAU_N = lambda n, tam, tu=0, den=None: [CAU([tam[0] + (i - (n - 1) / 2) * 0.22, tam[1] + 0.03 * math.sin(i * 2), tam[2]], tu=tu, **({'den': den} if den is not None else {})) for i in range(n)]
DEN_SUONG = lambda vi, r=2.5, tu=0: [dict(loai='khoi', vi=vi, cao=2.4, n=18, co=0.5, a=0.7, mau=[0.05, 0.04, 0.07], tu=tu), dict(loai='hat-linh', tam=[vi[0], vi[1] + 1, vi[2]], r=r * 0.6, cao=1.6, n=40, mau='tim')]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **PT(), hu=[dict(loai='trieu-han', tam=[0, 0.8, 0], r=40, rong=[[0, 10]], toc=1.2, n=900, cao=5)], nv={}, may=[dict(t=0, vi=[0, 50, 40], nhin=[0, 0, 0], fov=56)], hk=VA(), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm ngưng được viên hàn đan đầu tiên. Lão tổ Đằng gia xông vào rừng tìm thù. Và ở nơi sâu nhất phế tích — một cỗ quan tài đã mở.')])
shot('s02', dai=2.6, **RUNG, may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 44: Cực âm linh lực', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — ĐẰNG HOÁ NGUYÊN BỊ ĐUỔI
DH0 = [0, 0.5]
shot('s03', dai=4.0, **RUNG, hu=[dict(loai='than-thuc', vi=[DH0[0], 1.3, DH0[1]], r=12, tu=0.8)], nv=dict(dh=DHd(di([-3, 0.5], DH0, 0, 3.4, tay='sau'), dung(DH0, 90, 'sau', t0=3.4))), may=[dict(t=0, vi=[-2.5, 1.5, 4], nhin=dict(nv='dh', bo='nguc'), fov=44)])
shot('s04', dai=3.0, **RUNG, nv=dict(dh=DHd(dung(DH0, 90, 'sau'), bieucam=[[0.5, dict(happy=0.6, angry=0.2)]], nhin=[[0.4, [6, 1.2, -2]]])), may=[cam('dh', goc=-30, xa=0.8, fov=28)])
LA = [dict(loai='la-bay', vi=[2, 1.5, 0], r=3, tu=0.2, n=40)]
shot('s05', dai=3.6, **RUNG, hu=LA + [dict(loai='cuon-gio', tam=[2, 0.5, 0], r=2.5, tu=0.2, den=3.4)], nv=dict(dh=DHd(dung(DH0, 90, 'sau'))), may=[dict(t=0, vi=[-3, 2.2, 6], nhin=[1, 1.2, 0], fov=54)], hk=dict(va=[[0.3, 0.1]]), am=dict(sfx=[['gio-manh', 0.2, 0.6, 3.2], ['huyen-ao', 1.0, 0.4, 2.4]]), thoai=[noi('tk', None, 1.2, 'Cút ra ngoài.', vong=True)])
DH1 = [-1.5, 0.8]
shot('s06', dai=3.0, **RUNG, hu=LA, nv=dict(dh=DHd(dung(DH0, 90, 'sau'), di(DH0, DH1, 0.4, 1.2, huong_co=90), dung(DH1, 90, t0=1.2), bieucam=[[0.3, dict(surprised=0.8, angry=0.3)]])), may=[dict(t=0, vi=dict(nv='dh', bo='nguc', goc=-50, xa=2.2), nhin=dict(nv='dh', bo='nguc'), fov=40)])
SUONG_V = [5, 0, -0.5]
TAY_KHO = lambda tu: dict(loai='ban-tay-khi', nv='tk', dich='dh', tu=tu, chop=tu + 1.6, lon=1.0)
shot('s07', dai=4.6, **RUNG, hu=DEN_SUONG(SUONG_V), nv=dict(dh=DHd(dung(DH1, 90), bieucam_co=dict(surprised=0.6)), tk=TKd(bay([[0, SUONG_V[0] + 2, 0.6, SUONG_V[2]], [3, SUONG_V[0], 0.6, SUONG_V[2]]], lech=-90), mau=[0.2, 0.15, 0.25])), cham=[[0.6, 3.6, 0.5]],
     may=[dict(t=0, vi=[-4, 1.8, 4.5], nhin=[3, 1.2, 0], fov=52)], am=dict(sfx=[['gio', 0.2, 0.5, 4.2]]))
S[-1]['hu'].append(dict(loai='ban-tay-khi', nv='tk', dich='dh', tu=1.4, lon=0.6))
shot('s08', dai=3.0, **RUNG, hu=[dict(loai='than-thuc', vi=[DH1[0], 1.3, DH1[1]], r=8, tu=0.2)], nv=dict(dh=DHd(dung(DH1, 90), di(DH1, [-2.6, 1.0], 1.6, 2.6, huong_co=90), khong_chop=True, bieucam=[[0.4, dict(surprised=1, sad=0.6)]])), may=[cam('dh', goc=-25, xa=0.75, fov=28)],
     thoai=[noi('dhn', 'dh', 0.6, 'Nguyên Anh trung kỳ!?', nghi=True)])
DH2 = [-2.6, 1.0]
shot('s09', dai=3.6, **RUNG, hu=DEN_SUONG(SUONG_V) + [dict(loai='ban-tay-khi', nv='tk', dich='dh', tu=0.4, chop=1.6, lon=3)], nv=dict(dh=DHd(dung(DH2, 90), bieucam_co=dict(surprised=0.9))), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[-6, 2, 5], nhin=[1, 2, 0], fov=58)], hk=dict(va=[[1.6, 0.2]]), am=dict(sfx=[['vut', 0.4, 0.6]]))
S[-1]['nv']['tk'] = TKd(bay([[0, SUONG_V[0], 0.6, SUONG_V[2]]], lech=-90), mau=[0.2, 0.15, 0.25])
shot('s10', dai=4.0, **RUNG, nv=dict(dh=DHd(dung(DH2, 90), dung(DH2, -90, t0=1.8, tu_huong=90, xoay=0.4), bieucam=[[0.4, dict(happy=0.3, sad=0.7)]])), may=[cam('dh', goc=20, xa=0.8, fov=28)],
     thoai=[dan(0.5, 'Nguyên Anh trung kỳ — không phải lão chống nổi. Tuy đã biết rừng này có cường giả, không ngờ đối phương lại là Nguyên Anh trung kỳ.')])
shot('s11', dai=3.0, **RUNG, hu=DEN_SUONG(SUONG_V) + [dict(loai='loe-diem', vi=[DH2[0], 1.2, DH2[1]], tu=0.5, mau='vang', co=0.6), dict(loai='ban-tay-khi', nv='tk', dich='dh', tu=-2, chop=-1, tan=1.6, lon=3)],
     nv=dict(dh=DHd(dung(DH2, -90), dict(hd='dung', vi=[200, 200], huong=0, t0=0.5)), tk=TKd(bay([[0, SUONG_V[0], 0.6, SUONG_V[2]]], lech=-90), mau=[0.2, 0.15, 0.25])), may=[dict(t=0, vi=[-6, 2, 5], nhin=[0, 1.6, 0], fov=58)], hk=dict(va=[[0.5, 0.12]]), am=dict(sfx=[['vut-nhanh', 0.5, 0.6]]))
# ngoài rừng, trên không (lão chạy −x)
DH3 = [-4, 0]; CAO = 14
shot('s12', dai=4.0, **NGOAI, hu=[dict(loai='loe-diem', vi=[DH3[0], CAO + 1.2, DH3[1]], tu=0, mau='vang', co=0.6), dict(loai='ban-tay-khi', dich='dh', troi=5, tu=0.8, chop=2.2, lon=3)],
     nv=dict(dh=DHd(dung(DH3, -90, cao=CAO), khong_chop=True, bieucam=[[1.0, dict(surprised=1, sad=0.5)]])), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[DH3[0] - 4, CAO + 0.5, DH3[1] + 4.5], nhin=[DH3[0] + 1, CAO + 1.6, DH3[1]], fov=52)], hk=dict(va=[[0.8, 0.15]]))
DA_THU = lambda tu: [dict(loai='hao-quang', nv='dh', tu=tu, mau='vang'), dict(loai='quang-do', vi=[DH3[0], CAO + 1.1, DH3[1]], r=1.2, tu=tu, den=tu + 0.8), dict(loai='vat-bay', ten='ao-xam', duong=[[tu - 0.6, DH3[0] + 0.3, CAO + 1.2, DH3[1] + 0.3], [tu, DH3[0], CAO + 1.1, DH3[1]]], co=1.6, den=tu + 0.3, mau=[0.9, 0.68, 0.3])]
shot('s13', dai=4.0, **NGOAI, hu=DA_THU(1.4) + [dict(loai='vet-sang', a=[DH3[0], CAO + 1, DH3[1]], b=[DH3[0] - 30, CAO + 3, DH3[1] - 4], tu=1.8, mau='vang')],
     nv=dict(dh=DHd(tt(DH3, -90, cao=CAO, handR=[-0.1, 1.2, 0.45], fingR='chi'), bay([[1.8, DH3[0], CAO, DH3[1]], [2.6, DH3[0] - 30, CAO + 2, DH3[1] - 4]], t0=1.8, lech=-90), bieucam_co=dict(angry=0.8, sad=0.5))), cham=[[0.4, 3.0, 0.5]],
     may=[cam('dh', bo='nguc', goc=-40, xa=1.6, fov=36)], hk=dict(va=[[1.4, 0.12]]), am=dict(sfx=[['vut-nhanh', 1.8, 0.7]]))
DH4 = [-12, -1]
shot('s14', dai=3.6, **NGOAI, hu=[dict(loai='hao-quang', nv='dh', tu=0, mau='vang'), dict(loai='suong-mau', nv='dh', tu=0.8), dict(loai='va-cham', nv='dh', vi=[DH4[0] + 0.6, CAO + 1.3, DH4[1]], tu=0.5, co=0.5)],
     nv=dict(dh=DHd(bay([[0, DH4[0] + 3, CAO, DH4[1]], [3.6, DH4[0] - 6, CAO + 1, DH4[1] - 1]], lech=-90), khong_chop=True, bieucam=[[0.6, dict(sad=1, aa=0.7)]], mau=[0.9, 0.88, 0.86])), may=[cam('dh', goc=-30, xa=1.0, fov=30)], hk=dict(va=[[0.5, 0.15]]), am=dict(sfx=[['no', 0.5, 0.4]]))
# ĐOẠN C — THI KHÔI VÀ THI MỊ
TK_V = [0, -12, CAO - 1]
shot('s15', dai=5.0, **NGOAI, hu=[dict(loai='khoi', vi=[0, CAO - 1, -12], cao=2.4, n=18, co=0.5, a=0.8, mau=[0.05, 0.04, 0.07], den=2.0), dict(loai='suong-den', nv='tk', tu=-3, an=-3, tan=1.4)],
     nv=dict(tk=TKd(dung([0, -12], 60, cao=CAO - 1), nhin=[[1.2, [-20, CAO, -14]]], bieucam_co=dict(angry=0.2))), cham=[[0.6, 3.6, 0.5]], may=[cam('tk', bo='nguc', goc=-20, xa=1.8, fov=36)], chu=[dict(text='Thi khôi', kieu='goc', tu=2.0, den=4.6)])
TK1 = [0.5, -0.5]
shot('s16', dai=4.0, **KHOANG, nv=dict(tk=TKd(bay([[0, -8, 1.6, 4], [2.6, TK1[0], 0.4, TK1[1]], [2.8, TK1[0], 0, TK1[1]]], lech=0), dung(TK1, 0, t0=2.8), tt(TK1, 0, t0=3.2, head=[0.45, 0, 0]))), may=[dict(t=0, vi=[-5, 2.4, 6], nhin=dict(nv='tk', bo='nguc'), fov=50)])
NUT = [dict(loai='vet-nut', vi=[TK1[0], 0.02, TK1[1] + 0.5], huong=0, dai=8, tu=0.6, toc=3, rong=0.5), dict(loai='bui-no', vi=[TK1[0], 0.3, TK1[1] + 2], tu=0.7, co=2)]
shot('s17', dai=4.0, **KHOANG, hu=NUT, nv=dict(tk=TKd(tt(TK1, 0, handR=[-0.4, 1.5, 0.3], handL=[0.4, 1.5, 0.3], fingR='fist', fingL='fist'), tt(TK1, 0, t0=0.5, handR=[-0.6, 0.9, 0.5], handL=[0.6, 0.9, 0.5], fingR='palm', fingL='palm'))), cham=[[0.4, 3.0, 0.5]],
     may=[dict(t=0, vi=[3.5, 1.4, 5], nhin=[TK1[0], 0.6, TK1[1] + 2], fov=54)], hk=dict(va=[[0.6, 0.25]], rung=[[0.6, 0.6]]), am=dict(sfx=[['go-duc', 0.6, 0.8, 1.6]]))
TM0 = [TK1[0] + 0.2, TK1[1] + 3.2]
NUT_S = [dict(h, tu=-5) for h in NUT[:1]]
shot('s18', dai=3.6, **KHOANG, hu=NUT_S + [dict(loai='bui-no', vi=[TM0[0], 0.3, TM0[1]], tu=0.4, co=1)], nv=dict(tk=TKd(dung(TK1, 0)), tm=TMd(bay([[0.4, TM0[0], -1.6, TM0[1]], [1.0, TM0[0], 0, TM0[1]]], lech=180), di(TM0, [TM0[0] + 3, TM0[1] + 3], 1.2, 2.4), bieucam_co=dict(surprised=0.6))),
     may=[dict(t=0, vi=[-3, 1.6, 7], nhin=[TM0[0], 0.9, TM0[1]], fov=50)], hk=dict(va=[[0.4, 0.15]]), am=dict(sfx=[['tach', 0.4, 0.5]]))
LONG = lambda tu=0, khu=None: dict({'loai': 'man-sang', 'vi': [TK1[0], 0, TK1[1]], 'r': 6, 'tu': tu, 'mau': 0x8050c0}, **({'khu': khu} if khu is not None else {}))
TM_L = [TK1[0] + 2.6, TK1[1] + 3.4]
shot('s19', dai=4.0, **KHOANG, hu=NUT_S + [LONG(0.4), dict(loai='va-cham', vi=[TM_L[0] + 1.1, 1, TM_L[1] + 1.3], tu=1.4, co=0.5, mau='tim')], nv=dict(tk=TKd(dung(TK1, 30)), tm=TMd(di([TM0[0] + 1.5, TM0[1] + 1.5], [TM_L[0] + 1, TM_L[1] + 1.2], 0, 1.4), dict(hd='bi-day', vi=[TM_L[0] + 1, TM_L[1] + 1.2], huong=40, den=TM_L, bay=0.6, t0=1.4))),
     cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[-6, 4.5, 10], nhin=[TK1[0] + 1, 0.8, TK1[1] + 2], fov=56)], hk=dict(va=[[1.4, 0.15]]), am=dict(sfx=[['huyen-ao', 0.4, 0.5, 2], ['go', 1.4, 0.5]]))
HU_L = NUT_S + [LONG(-3)]
TM_Q = lambda **k: TMd(dict(hd='quy', vi=TM_L, huong=-145, lay=0.4), **k)
shot('s20', dai=3.0, **KHOANG, hu=HU_L, nv=dict(tm=TM_Q(bieucam_co=dict(sad=0.8, surprised=0.5))), may=[cam('tm', goc=-30, xa=1.2, fov=32)])
TK_NOI = dict(hd='dung', vi=TK1, huong=35, tay='sau')
shot('s21', dai=7.0, **KHOANG, hu=HU_L, nv=dict(tk=TKd(TK_NOI, nhin=[[0, 'nv:tm']]), tm=TM_Q()), may=[cam('tk', goc=-25, xa=0.9, fov=30)],
     thoai=[noi('tk', 'tk', 0.3, 'Trăm năm không gặp — không ngờ nhục thân của chủ nhân lại tu thành thi mị. Ngươi đã sinh thần trí — cũng coi như đồng loại với ta. Ta có thể không giết ngươi — nhưng ngươi phải dựa vào cảm ứng vi diệu giữa ngươi và chủ nhân, giúp ta tìm ra nguyên anh của hắn.')])
shot('s22', dai=2.6, **KHOANG, hu=HU_L, nv=dict(tm=TMd(dict(hd='quy', vi=TM_L, huong=-145), bieucam_co=dict(surprised=0.8, sad=0.6), nhin=[[0, 'nv:tk']])), may=[cam('tm', goc=30, xa=0.8, fov=28)])
shot('s23', dai=5.0, **KHOANG, hu=NUT_S + [LONG(-3, khu=0.6)], nv=dict(tk=TKd(tt(TK1, 35, handR=[-0.4, 1.3, 0.4], fingR='palm'), dict(TK_NOI, t0=0.8), nhin=[[0, 'nv:tm']]), tm=TMd(dict(hd='quy', vi=TM_L, huong=-145))), may=[cam('tk', goc=30, xa=0.8, fov=30)],
     thoai=[noi('tk', 'tk', 0.8, 'Đi — dẫn ta đi tìm. Nếu tìm được nguyên anh của chủ nhân — ta nuốt nguyên anh xong là được tự do… có thể xét chuyện giúp ngươi tiến hoá thành thi ma.')])
shot('s24', dai=3.6, **KHOANG, hu=NUT_S, nv=dict(tm=TMd(dict(hd='quy', vi=TM_L, huong=-145), dung(TM_L, -145, t0=0.8), di(TM_L, [TM_L[0] + 6, TM_L[1] - 6], 1.4, 3.6), bieucam=[[0.4, dict(happy=0.7)]]), tk=TKd(dung(TK1, 35), di(TK1, [TK1[0] + 4, TK1[1] - 5], 2.0, 3.6))),
     may=[dict(t=0, vi=[-4, 2, 6], nhin=[TK1[0] + 2, 0.8, TK1[1]], fov=54)])
# ĐOẠN D — QUÁI NHÂN DO DỰ
shot('s25', dai=4.0, **PTN(), nv=dict(qn=dict(ma=QN, hd=[dung([6, -8], -60)], nhin=[[0, [-10, 1, 4]]], bieucam_co=dict(sad=0.5, surprised=0.3), mau=[0.55, 0.6, 0.7])), may=[cam('qn', goc=-30, xa=1.4, fov=32)], hk=dict(loc='brightness(0.85) saturate(0.7)'))
# ĐOẠN E — ĐI SÂU (VL trái → phải, +x)
shot('s26', dai=6.0, **PTN(), nv=dict(vl=VLd(dung([0, 0], 90), khong_chop=True, bieucam=[[2.6, dict(angry=0.4)]], nhin=[[0, [20, 1.2, 0]]])), may=[cam(goc=-40, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Còn Vương Lâm — đêm qua nuốt hàn khí tuy nhiều, nhưng về phẩm chỉ phổ thông sáu bảy phẩm. Phẩm như thế — lượng nhiều mấy, hoà với linh lực biến dị xong cũng chẳng tăng bao nhiêu, lại không còn hợp để xung khiếu.'),
            nghi(None, 'Đi sâu vào — xem giới hạn phẩm hàn khí của phế tích này rốt cuộc ở đâu! Phẩm càng cao — tỉ lệ xung khiếu càng lớn!')])
CAU_TREN = lambda vx, vz: [vx + 0.6, 1.9, vz]
shot('s27', dai=3.6, **PT(), hu=[CAU(CAU_TREN(1.6, 0), den=1.6)] + CAU_N(2, CAU_TREN(1.6, 0), tu=1.6) + [dict(loai='loe-diem', vi=CAU_TREN(1.6, 0), tu=1.6, mau='do', co=0.4)],
     nv=dict(vl=VLd(tt([0, 0], 90, handR=[-0.1, 1.3, 0.5], fingR='chi'), di([0, 0], [1.6, 0], 0.5, 1.4), dung([1.6, 0], 90, t0=1.4))), cham=[[0.6, 2.8, 0.5]], may=[dict(t=0, vi=[1.2, 1.5, 3.2], nhin=[1.8, 1.5, 0], fov=44)], hk=DEM, am=dict(sfx=[['tach', 1.6, 0.4]]),
     thoai=[dan(1.8, 'Hai cầu đỏ — phẩm đã vượt phổ thông, lên thượng giai.')])
shot('s28', dai=4.0, **PT(), hu=[dict(loai='qua-cau', duong=[[0, 0.6 + (i - 0.5) * 0.22, 1.9, 0], [4, 8.6 + (i - 0.5) * 0.22, 1.9, 0]], r=0.07, mau=[1, 0.25, 0.2]) for i in range(2)],
     nv=dict(vl=VLd(di([0, 0], [8, 0], 0, 4))), may=[dict(t=0, vi=[-1, 1.8, 4], nhin=dict(nv='vl', bo='nguc'), fov=46, den=dict(vi=[6, 1.8, 4]))], hk=DEM,
     chu=[dict(text=x, kieu='goc', tu=0.3 + i * 1.2, den=1.5 + i * 1.2) for i, x in enumerate(['Thượng giai nhị phẩm…', 'tam phẩm…', 'ngũ phẩm'])])
DLO = [dict(loai='vat', ten='tang-da', vi=[x, 0.3, z], co=1 + (i % 3) * 0.4) for i, (x, z) in enumerate([(3, 3), (7, -3.2), (11, 3.4), (15, -3), (19, 3.2), (5, -3.6), (13, 3.8)])]
shot('s29', dai=5.0, **PTN(), hu=DLO, nv=dict(vl=VLd(dung([0, 0], 90))), may=[dict(t=0, vi=[-2.2, 1.7, 0.8], nhin=[14, 1.2, 0], fov=54)],
     thoai=[dan(1.0, 'Trước mặt — một con đường rộng; vô số năm trước, đây từng là chốn phồn hoa của thành.')])
S[-1]['hk'] = dict(loc='sepia(0.2)')
shot('s30', dai=3.6, **PTN(), hu=DLO, nv=dict(vl=VLd(dung([0, 0], 90), di([0, 0], [1.5, 0], 2.2, 3.6), bieucam_co=dict(angry=0.3))), may=[cam(goc=-30, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Chưa tới một phần nghìn diện tích thành…')])
shot('s31', dai=4.0, **PT(), hu=CAU_N(2, CAU_TREN(0, 0)) + [dict(loai='than-thuc', vi=[0, 1.3, 0], r=9, tu=0.4)], nv=dict(vl=VLd(dung([0, 0], 90), bieucam_co=dict(angry=0.4))), may=[dict(t=0, vi=[-1.6, 1.4, 3.2], nhin=[0.4, 1.6, 0], fov=44)], hk=DEM,
     chu=[dict(text=x, kieu='goc', tu=0.3 + i * 1.2, den=1.5 + i * 1.2) for i, x in enumerate(['Thượng giai lục…', 'thất…', 'bát phẩm'])])
shot('s32', dai=4.0, **PT('sang', 0.2), nv=dict(vl=VLd(di([-8, 0], [8, 0], 0, 4))), may=[dict(t=0, vi=[0, 3, 12], nhin=[0, 1, 0], fov=60)], hk=dict(loc='brightness(1.0)', va=[[1.0, 0.1], [2.0, 0.1], [3.0, 0.1]]),
     thoai=[dan(0.2, 'Ngày lên ngày xuống. Ngày thứ tư — Vương Lâm đã đi rất sâu vào thành chết thần bí. Cậu đoán — dù chưa tới trung tâm, cũng không còn xa; dù sao cậu đi đường thẳng.')])
HO_N = [2.2, 0.8]
NUOC = [dict(loai='vat', ten='mat-nuoc', vi=[HO_N[0], 0.03, HO_N[1]], co=1.4, mau=[0.22, 0.26, 0.2]), dict(loai='vat', ten='mat-nuoc', vi=[-2.5, 0.03, -2], co=1.1, mau=[0.22, 0.26, 0.2])]
shot('s33', dai=4.0, **PTN(0.4), hu=NUOC + [dict(loai='ran-nuoc', vi=[HO_N[0], 0, HO_N[1]], den=[0.3, 1.5, 0.1], tu=0.6, bay=0.8, dai=1.8), dict(loai='bui-no', vi=[HO_N[0], 0.1, HO_N[1]], tu=0.6, co=0.8, mau=[0.6, 0.7, 0.75]), dict(loai='bui-no', vi=[HO_N[0], 0.1, HO_N[1]], tu=1.9, co=0.6, mau=[0.6, 0.7, 0.75])],
     nv=dict(vl=VLd(di([-1.5, 0], [0, 0], 0, 0.8), dung([0, 0], 90, t0=0.8), dict(hd='bi-day', vi=[0, 0], huong=60, den=[-0.6, -0.3], bay=0.5, t0=1.1), dung([-0.6, -0.3], 60, t0=1.8))), cham=[[0.5, 2.4, 0.5]],
     may=[dict(t=0, vi=[-2, 1.3, 3.6], nhin=[0.8, 1.0, 0.3], fov=50)], hk=dict(loc='saturate(0.7)', va=[[1.2, 0.12]]), am=dict(sfx=[['nuoc', 0.6, 0.6, 0.8], ['vut', 1.1, 0.5], ['nuoc', 1.9, 0.5, 0.8]]))
DO_NAT = [dict(loai='vat', ten='tang-da', vi=[math.cos(i * 0.9) * (4 + i % 3), 0.3, math.sin(i * 0.9) * (4 + i % 3)], co=1.2 + (i % 4) * 0.3) for i in range(9)]
shot('s34', dai=3.6, **PTN(0.4), hu=DO_NAT, nv=dict(vl=VLd(dung([0, 0], 90), nhin=[[0.6, [-4, 0.8, 4]], [2.0, [4, 0.8, -4]]])), may=[dict(t=0, vi=[-3, 2.6, 5], nhin=[1, 0.8, 0], fov=58)])
BUN = [dict(loai='vat', ten='mat-nuoc', vi=[1.2, 0.025, 0], co=2.6, mau=[0.2, 0.17, 0.12]), dict(loai='ran-nuoc', vi=[1.6, 0, 0.3], den=[0.4, 0.9, 0], tu=0.5, bay=0.6, dai=1.2, mau=[0.12, 0.1, 0.08], chan=True), dict(loai='bui-no', vi=[1.6, 0.1, 0.3], tu=0.5, co=0.8, mau=[0.35, 0.3, 0.22])]
shot('s35', dai=4.0, **PTN(), hu=BUN, nv=dict(vl=VLd(di([-0.5, 0], [0.4, 0], 0, 0.5), dict(hd='bi-day', vi=[0.4, 0], huong=90, den=[-0.6, 0], bay=0.5, t0=0.6), dung([-0.6, 0], 90, t0=1.2), bieucam=[[1.2, dict(angry=0.6)]])), cham=[[0.4, 2.6, 0.5]],
     may=[dict(t=0, vi=[-1, 1.0, 3], nhin=[0.6, 0.6, 0], fov=50)], hk=dict(loc='saturate(0.6) sepia(0.3) hue-rotate(40deg)', va=[[0.6, 0.12]]), am=dict(sfx=[['nuoc', 0.5, 0.5, 0.8], ['vut', 0.6, 0.5]]),
     thoai=[dan(1.6, 'Trong bùn cũng có sinh vật lạ — Vương Lâm từng bị đánh lén một lần. Từ đó, cậu càng dè chừng nơi này.')])
shot('s36', dai=4.0, **PT(), hu=CAU_N(2, [0.6, 1.9, 0]), nv=dict(vl=VLd(dung([0, 0], 90))), may=[dict(t=0, vi=[0.4, 1.9, 1.0], nhin=[0.6, 1.9, 0], fov=36)], hk=DEM,
     thoai=[dan(0.3, 'Dù đã đi rất xa — phẩm hàn khí tăng chẳng bao nhiêu; tới giờ vẫn chưa vượt thượng giai, chưa tới trầm âm.')])
# ĐOẠN F — HỐ TỔ ONG (mép hố ở x ≈ −22; VL tới từ −x)
MEP = [-23.5, 0]
shot('s37', dai=4.6, **HO(), nv=dict(vl=VLd(di([-34, 0], [-28, 0], 0, 3.0), dung([-28, 0], 90, t0=3.0))), may=[dict(t=0, vi=[-31, 2.2, 3], nhin=[-10, 3, 0], fov=54, den=dict(vi=[-33, 2.6, 5]))], hk=DEM)
shot('s38', dai=5.0, **HO(), nv=dict(vl=VLd(dung(MEP, 90))), may=[dict(t=0, vi=[-26, 4, 2], nhin=[0, -4, 0], fov=60, den=dict(vi=[-28, 9, 4]))], hk=DEM, chu=[dict(text='đường kính 300 trượng · sâu 30 trượng', kieu='goc', tu=1.0, den=4.6)])
shot('s39', dai=4.0, **HO(), nv=dict(vl=VLd(dung(MEP, 90), khong_chop=True, bieucam_co=dict(surprised=0.4, angry=0.3), nhin=[[0, [-10, -SAU, 0]]])), may=[cam(goc=-40, xa=0.75, fov=28)], hk=DEM,
     thoai=[nghi(0.3, 'Lạ — theo lẽ, hố này phải đầy nước mưa mới đúng… vậy mà không có chút nước nào.')])
shot('s40', dai=4.0, **HO(khi=[[0, 9, 0.5]]), nv=dict(vl=VLd(dung(MEP, 90))), may=[dict(t=0, vi=[-22, 1.6, 0.6], nhin=[-8, -SAU, 0], fov=50, den=dict(fov=44))], hk=DEM)
CAU_M = [MEP[0] + 0.6, 1.9, MEP[1]]
shot('s41', dai=4.0, **HO(), hu=CAU_N(2, CAU_M, den=1.4) + CAU_N(3, CAU_M, tu=1.4) + [dict(loai='loe-diem', vi=CAU_M, tu=1.2, mau='do', co=0.8), dict(loai='quang-do', vi=CAU_M, r=1.2, tu=1.2, den=2.0)], nv=dict(vl=VLd(dung(MEP, 90))),
     cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[MEP[0] + 0.3, 1.9, MEP[1] + 1.1], nhin=CAU_M, fov=38)], hk=dict(DEM, va=[[1.4, 0.15]]), am=dict(sfx=[['tach', 1.4, 0.5]]), chu=[dict(text='Trầm âm', kieu='goc', tu=1.6, den=3.8)],
     thoai=[dan(1.6, 'Ba cầu đỏ — hàn khí nơi này đã tới phẩm trầm âm!')])
VONG = [[round(math.cos(math.pi - a) * 23.5, 2), round(math.sin(math.pi - a) * 23.5, 2)] for a in [0, 0.6, 1.2, 1.8, 2.4, 3.0]]
shot('s42', dai=5.0, **HO(), hu=[dict(loai='qua-cau', duong=[[i * 1.0, VONG[i][0], 1.9, VONG[i][1]] for i in range(6)], r=0.07, mau=[1, 0.25, 0.2], den=4.2)] + [dict(loai='qua-cau', duong=[[4.2, VONG[5][0] + (j - 0.5) * 0.22, 1.9, VONG[5][1]]], r=0.07, mau=[1, 0.25, 0.2], tu=4.2) for j in range(2)],
     nv=dict(vl=VLd(*[di(VONG[i], VONG[i + 1], i * 1.0, (i + 1) * 1.0) for i in range(5)])), may=[dict(t=0, vi=[0, 12, 30], nhin=[0, 0, 0], fov=60)], hk=DEM,
     thoai=[nghi(3.6, 'Hiểu rồi — thứ khiến phẩm cực âm tăng lên, mấu chốt là cái hố này!')])
shot('s43', dai=3.0, **HO(), nv=dict(vl=dict(ma=VL27, hd=[dict(hd='toa-thien', vi=MEP, huong=90)], cam=CHAU_CO, bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[MEP[0] - 2, 1.4, 2.2], nhin=[MEP[0], 0.8, 0], fov=44)], hk=DEM)
DAY_V = [-14, 0]
PK = lambda vi, **k: dict({'loai': 'phi-kiem-la', 'duong': [[0, *vi]], 'mau': [[0, 'luc']], 'co': 0.7}, **k)
shot('s44', dai=4.0, **dict(HO('sang-suong', 0.1), dienanh=dict(preset='may-xam')), nv=dict(vl=VLd(dung(MEP, 90), bay([[0.6, MEP[0], 0, MEP[1]], [1.2, MEP[0] + 3, 1.2 - SAU, 0], [2.0, DAY_V[0], -SAU, DAY_V[1]]], t0=0.6, lech=90), dung(DAY_V, 90, cao=-SAU, t0=2.0))),
     hu=[PK([DAY_V[0] + 0.6, 1.5 - SAU, DAY_V[1] + 0.3], tu=2.2)], may=[dict(t=0, vi=[-8, 1 - SAU, 6], nhin=[DAY_V[0], 1 - SAU, 0], fov=54)], hk=dict(va=[[2.0, 0.12]]))
shot('s45', dai=5.0, **dict(HO('sang-suong', 0.1), dienanh=dict(preset='may-xam')), nv=dict(vl=VLd(dung(DAY_V, 90, cao=-SAU), tt(DAY_V, 90, t0=0.1, head=[-0.5, 0, 0], cao=-SAU), dict(hd='ngoi-xom', vi=DAY_V, huong=90, cao=-SAU, t0=2.0), khong_chop=True)), may=[cam(bo='nguc', goc=-30, xa=1.6, fov=34)],
     thoai=[nghi(2.4, 'Nước mưa — chảy hết vào mấy cái hang này.'), dan(None, 'Không biết hang sâu bao nhiêu — nhưng rõ ràng nước mưa đã chảy hết vào đó. Cậu càng chắc phán đoán của mình.')])
VLn = lambda **k: dict(dict(ma=VL27, hd=[dict(hd='toa-thien', vi=DAY_V, huong=90, cao=-SAU)], cam=CHAU_CO), **k)
shot('s46', dai=3.6, **dict(HO('sang-suong', 0.1), dienanh=dict(preset='may-xam')), nv=dict(vl=VLn(bieucam=[[2.0, dict(blink=1)]], nhin=[[0, [-10, 1 - SAU, 4]], [1.0, [-10, 1 - SAU, -4]]])), may=[dict(t=0, vi=[-10, 1.8 - SAU, 3.5], nhin=[DAY_V[0], 0.8 - SAU, 0], fov=48)])
# ĐOẠN G — TRẦM ÂM
CHIM = [dict(loai='thu', ten='chim', vi=[-10 + i * 3, 4, -8 + i], huong=-90, duong=[[0.6 + i * 0.2, -10 + i * 3, 4, -8 + i], [4.6, -40 + i * 3, 10, -8 + i]]) for i in range(5)]
shot('s47', dai=4.6, **HO('chang-vang', 0.6), hu=CHIM, nv=dict(vl=VLn()), may=[dict(t=0, vi=[10, 8, 24], nhin=[-6, -2, 0], fov=58)], hk=dict(va=[[1.5, 0.08], [3.0, 0.1]]), am=dict(sfx=[['chim', 0.6, 0.6, 2.4]]))
CAU_D = [DAY_V[0] + 0.7, 1.9 - SAU, DAY_V[1]]
shot('s48', dai=6.0, **HO(khi=[[0, 9, 0.4]]), hu=CAU_N(1, CAU_D, den=1.8) + CAU_N(2, CAU_D, tu=1.8, den=3.6) + CAU_N(3, CAU_D, tu=3.6) + [dict(loai='loe-diem', vi=CAU_D, tu=x, mau='do', co=0.5) for x in (1.8, 3.6)], nv=dict(vl=VLn()),
     cham=[[0, 6, 0.6]], may=[dict(t=0, vi=[CAU_D[0] - 0.2, CAU_D[1], 1.0], nhin=CAU_D, fov=36)], hk=DEM, chu=[dict(text=x, kieu='goc', tu=0.3 + i * 0.6, den=0.9 + i * 0.6) for i, x in enumerate(['Phổ thông 4', '6', '8', '10', 'Thượng giai 1', '3', '6', '10', 'Trầm âm!'])])
shot('s49', dai=3.6, **HO(khi=[[0, 9, 0.4]]), hu=CAU_N(3, CAU_D), nv=dict(vl=VLn(bieucam=[[1.0, dict(happy=0.6)]])), may=[cam(goc=-30, xa=0.75, fov=28)], hk=DEM, thoai=[dan(0.3, 'Giờ Tý còn chưa tới — phẩm hàn khí đã lên trầm âm nhất phẩm!')])
shot('s50', dai=4.6, **HO(khi=[[0, 9, 1.2]]), hu=CAU_N(3, CAU_D) + [dict(loai='than-thuc', vi=[DAY_V[0], 1.2 - SAU, DAY_V[1]], r=10, tu=0.4)], nv=dict(vl=VLn()), may=[dict(t=0, vi=[-6, 2.5 - SAU, 7], nhin=[-10, -SAU + 0.5, 0], fov=56)], hk=DEM,
     thoai=[dan(0.6, 'Phẩm hàn khí nơi này tăng — liên quan mật thiết tới những hang tổ ong.')])
shot('s51', dai=4.0, **HO(khi=[[0, 9, 1.2]]), hu=CAU_N(3, CAU_D) + [dict(loai='loe-diem', vi=CAU_D, tu=x, mau='do', co=0.6) for x in (1.0, 2.6)], nv=dict(vl=VLn()), may=[dict(t=0, vi=[CAU_D[0] - 0.3, CAU_D[1] + 0.2, 1.1], nhin=CAU_D, fov=38)], hk=DEM,
     chu=[dict(text='Trầm âm nhị phẩm…', kieu='goc', tu=0.6, den=2.2), dict(text='ngũ phẩm', kieu='goc', tu=2.4, den=3.8)])
# ĐOẠN H — KHÍ HẢI
TT = lambda *pha, vi='nguc', **k: dict({'loai': 'than-trong', 'nv': 'vl', 'vi': vi, 'pha': [list(p) for p in pha]}, **k)
HAN_HO = lambda r=8, **k: dict({'loai': 'trieu-han', 'tam': [DAY_V[0], 0.8 - SAU, DAY_V[1]], 'r': r}, **k)
CAN_NGUC = lambda goc=15: dict(t=0, vi=dict(nv='vl', bo='nguc', goc=goc, xa=0.95, cao=-0.05), nhin=dict(nv='vl', bo='nguc', lech=[0, -0.05, 0]), fov=30)
DAU = lambda t=0: dict(bieucam=[[t, dict(angry=0.9, sad=0.6, blink=0.7)]])
shot('s52', dai=4.0, **HO(khi=[[0, 9, 1.2]]), hu=[dict(loai='hut-tui', nv='vl', tay='nguc', tu_vi=[DAY_V[0] + 0.5, 1.2 - SAU, 0.6], r=2.5, tu=0.4)], nv=dict(vl=VLn(bieucam_co=dict(blink=1))), may=[dict(t=0, vi=[DAY_V[0] + 3, 1.6 - SAU, 2.6], nhin=[DAY_V[0], 0.9 - SAU, 0], fov=44)], hk=DEM)
shot('s53', dai=5.0, **HO(khi=[[0, 9, 1.2]]), hu=[TT((0, 'doan', dict(r=0.06, r2=0.1, mau=[0.2, 0.35, 0.95]))), TT((0, 'tinh-the', dict(r=0.15)), vi='hong')], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], bieucam_co=dict(blink=1))), may=[CAN_NGUC(20)], hk=TRONG,
     thoai=[dan(0.4, 'Chất đổi — kéo theo lượng đổi. Hàn khí trước kia phải mất mấy chục lần thời gian mới hút đủ — giờ chỉ cần một lần.')])
shot('s54', dai=4.0, **HO(khi=[[0, 9, 1.2]]), hu=[TT((0, 'xoay', dict(r=0.1, r2=0.18, toc=3, tay=4)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU())), cham=[[0.6, 3.0, 0.5]], may=[CAN_NGUC(-15)], hk=TRONG)
shot('s55', dai=5.0, **HO(khi=[[0, 9, 1.2]]), hu=[HAN_HO([[0, 8], [1.2, 14], [2.4, 18], [3.6, 21], [4.6, 22]], toc=2, n=1100, cao=5)], nv=dict(vl=VLn()), cham=[[0, 5, 0.6]], may=[dict(t=0, vi=[DAY_V[0] + 8, 5 - SAU, 14], nhin=[DAY_V[0], -SAU, 0], fov=56, den=dict(vi=[DAY_V[0] + 14, 10 - SAU, 24]))], hk=DEM,
     chu=[dict(text=x, kieu='goc', tu=0.4 + i * 1.1, den=1.5 + i * 1.1) for i, x in enumerate(['1000…', '1200…', '1400…', '1500 trượng!'])])
shot('s56', dai=5.0, **HO(khi=[[0, 9, 1.2]]), hu=[dict(loai='trieu-han', tam=[DAY_V[0], 0, 0], r=140, rong=[[0, 18]], toc=1.2, n=1700, cao=12, co=2.6)], nv={}, may=[dict(t=0, vi=[0, 90, 80], nhin=[DAY_V[0], 0, 0], fov=60)], hk=DEM, chu=[dict(text='mười dặm', kieu='goc', tu=1.0, den=4.6)], am=dict(sfx=[['gio-manh', 0.2, 0.6, 4.8]], nhac='tram'))
shot('s57', dai=4.0, **HO(khi=[[0, 9, 1.2]]), hu=[HAN_HO(3, toc=3, n=300)], nv=dict(vl=VLn(khong_chop=True, bieucam=[[0.3, dict(surprised=0.5, sad=0.5)], [2.0, dict(angry=1)]])), may=[cam(goc=-25, xa=0.7, fov=26)], hk=DEM,
     thoai=[noi('vl4', 'vl', 2.2, 'Xung khiếu!', to=1.1)])
VET_TUONG = [dict(loai='loe-diem', vi=[0.12 * math.cos(i * 1.9), 0.02 * i, 0], tu=0.4 + i * 0.75, mau='lam2', co=0.05) for i in range(6)]
shot('s58', dai=5.0, **HO(khi=[[0, 9, 1.2]]), hu=[TT((0, 'bup', dict(r=0.13, toc=1.3, mau=[0.3, 0.6, 1])))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU())), cham=[[0, 5, 0.6]], may=[CAN_NGUC(10)], hk=dict(TRONG, va=[[0.3 + i * 0.75, 0.06 + i * 0.02] for i in range(6)]), am=dict(sfx=[['go', 0.3 + i * 0.75, 0.3 + i * 0.08] for i in range(6)]))
shot('s59', dai=4.0, **HO(khi=[[0, 9, 1.2]]), hu=[TT((0, 'nut', dict(r=0.14)), (1.4, 'diem', dict(r=0.2)))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU(1.4))), cham=[[0.4, 2.8, 0.5]], may=[CAN_NGUC(-10)], hk=dict(TRONG, va=[[1.4, 0.3]], rung=[[1.4, 0.8]]), am=dict(sfx=[['no', 1.4, 0.9]]), chu=[dict(text='một canh giờ', kieu='goc', tu=0.2, den=1.6)])
NUI_LUA = [dict(loai='phun-khi', tu_vi=[DAY_V[0], 0.95 - SAU, DAY_V[1]], den_vi=[DAY_V[0], 2.4 - SAU, DAY_V[1]], tu=0.4, den=3.2, mau=[1, 0.95, 0.85], day=0.1)]
shot('s60', dai=5.0, **HO(khi=[[0, 9, 1.2]]), hu=NUI_LUA + [TT((0, 'hoa', dict(r=0.15, toc=4, mau=[0.3, 0.6, 1])))], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], **DAU())), cham=[[0.6, 4.0, 0.5]], may=[dict(CAN_NGUC(15), fov=36)], hk=TRONG)
shot('s61', dai=5.0, **HO(khi=[[0, 9, 1.2]]), hu=[TT((0, 'ho-den', dict(r=0.12, hut=1.8, trang=True))), TT((0, 'xoay', dict(r=0.14, toc=2, tay=3, mau=[0.9, 0.95, 1])), vi='hong')], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], bieucam_co=dict(blink=1))), cham=[[0, 5, 0.6]],
     may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=20, xa=1.4, cao=-0.1), nhin=dict(nv='vl', bo='nguc', lech=[0, -0.12, 0]), fov=36)], hk=TRONG)
shot('s62', dai=4.6, **HO(khi=[[0, 9, 0.6]]), hu=[TT((0, 'xoay', dict(r=0.16, toc=0.6, tay=5, mau=[0.25, 0.75, 1]))), dict(loai='hao-quang', nv='vl', tu=0.8, mau='lam')], nv=dict(vl=VLn(mau=[0.6, 0.75, 1.0], bieucam_co=dict(blink=1))), may=[dict(CAN_NGUC(0), den=dict(fov=26))], hk=TRONG)
# ĐOẠN I — BĂNG THẠCH (rạng sáng đáy hố)
DA_V = [DAY_V[0] + 0.7, -SAU + 0.2, DAY_V[1] + 0.55]
SANG = dict(HO('sang-suong', 0.1), dienanh=dict(preset='may-xam'))
shot('s63', dai=4.0, **SANG, hu=[dict(loai='vat', ten='tang-da', vi=DA_V, co=0.35, den=0.6), dict(loai='vat', ten='tang-da', vi=DA_V, co=0.36, tu=0.6, mau=[0.6, 0.85, 1.0]), dict(loai='loe-diem', vi=DA_V, tu=0.5, mau='lam2', co=0.3), dict(loai='suong', vi=[DA_V[0], DA_V[1] + 0.2, DA_V[2]], tu=0.8)],
     nv=dict(vl=VLd(dung(DAY_V, 90, cao=-SAU), tt(DAY_V, 90, t0=0.2, cao=-SAU, spine=[0.35, 0, 0], handR=[0.1, 0.55, 0.6], fingR='chi'))), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[DA_V[0] + 0.9, DA_V[1] + 0.9, DA_V[2] + 1.0], nhin=[DA_V[0] - 0.2, DA_V[1] + 0.3, DA_V[2]], fov=44)], hk=dict(va=[[0.5, 0.12]]), am=dict(sfx=[['tach', 0.5, 0.4]]))
MANH = [dict(loai='vat-bay', ten='tang-da', duong=[[0.9, *DA_V], [1.5, DA_V[0] + math.cos(i * 1.3) * 0.9, -SAU + 0.03, DA_V[2] + math.sin(i * 1.3) * 0.9]], co=0.09, mau=[0.6, 0.85, 1.0]) for i in range(7)]
shot('s64', dai=3.0, **SANG, hu=[dict(loai='vat', ten='tang-da', vi=DA_V, co=0.36, mau=[0.6, 0.85, 1.0], den=0.9), dict(loai='va-cham', vi=DA_V, tu=0.9, co=0.5, mau='lam2')] + MANH, nv=dict(vl=VLd(dung([DAY_V[0], DAY_V[1]], 90, cao=-SAU), dict(hd='tu-the', vi=DAY_V, huong=90, cao=-SAU, t0=0.6, p=dict(footR=[-0.1, 0.35, 0.5])))),
     may=[dict(t=0, vi=[DAY_V[0] - 0.5, 1.4 - SAU, 2.4], nhin=[DA_V[0], 0.6 - SAU, DA_V[2]], fov=46)], hk=dict(va=[[0.9, 0.15]]), am=dict(sfx=[['keng', 0.9, 0.5], ['tach', 1.0, 0.5]]))
S[-1]['nv']['vl']['hd'][1]['p'] = dict(handR=[-0.3, 1.0, 0.1], handL=[0.3, 1.0, 0.1])
M_V = [DA_V[0] + 0.5, -SAU + 0.03, DA_V[2] + 0.4]
shot('s65', dai=5.0, **SANG, hu=[dict(loai='vat', ten='tang-da', vi=[M_V[0] + 0.1 * (i - 1), M_V[1], M_V[2] + 0.08 * i], co=0.09, mau=[0.6, 0.85, 1.0]) for i in range(3)] + [dict(loai='loe-diem', vi=[M_V[0] + 0.1 * (i - 1), M_V[1] + 0.05, M_V[2] + 0.08 * i], tu=0.8 + i * 0.5, mau='trang', co=0.03) for i in range(3)],
     nv={}, may=[dict(t=0, vi=[M_V[0] + 0.35, M_V[1] + 0.35, M_V[2] + 0.4], nhin=M_V, fov=36, den=dict(fov=32))], chu=[dict(text='Băng thạch', kieu='goc', tu=2.4, den=4.6)],
     thoai=[dan(0.3, 'Nói cách khác — một cú điểm, linh lực trong người cậu không chỉ đóng băng hòn đá, mà còn đổi cả cấu trúc bên trong — biến hẳn một hòn đá thành băng thạch!')])
# ĐOẠN K — CỰC, ĐẠO, THUỶ
shot('s66', dai=5.0, **SANG, nv=dict(vl=VLd(dung(DAY_V, 90, cao=-SAU), bieucam_co=dict(surprised=0.3))), may=[cam(goc=-25, xa=0.8, fov=28)],
     thoai=[dan(0.3, 'Vương Lâm không biết: qua chuỗi nuốt và hoà ấy, linh lực của cậu đã có một biến hoá quỷ dị — biến hoá mà dù Tư Đồ Nam tỉnh dậy, cũng sẽ mù mờ không rõ đầu đuôi.')])
MC = dict(boicanh='mong-canh', gio='sang', bc={})
BA = lambda tu=0.6: [dict(loai='qua-cau', vi=[-2.2, 3.2, -4], r=0.5, mau=[0.4, 0.75, 1.0], tu=tu), dict(loai='qua-cau', vi=[0, 3.6, -4], r=0.55, mau=[1.0, 0.82, 0.35], tu=tu + 0.5), dict(loai='qua-cau', vi=[2.2, 3.2, -4], r=0.5, mau=[0.4, 1.0, 0.5], tu=tu + 1.0)]
TU_SI = lambda vi, h=0, **k: dict(dict(ma='ao-anh-lao-gia', hd=[dung(vi, h, 'sau')], mau=[0.55, 0.5, 0.42]), **k)
shot('s67', dai=7.0, **MC, hu=BA(), nv=dict(a=TU_SI([-1.5, -1], 20, hd=[dung([-1.5, -1], 20, 'sau', cao=0.6)]), b=TU_SI([1.6, -1.5], -20, hd=[dung([1.6, -1.5], -20, 'sau', cao=1.0)])), may=[dict(t=0, vi=[0, 2.2, 6], nhin=[0, 2.6, -3], fov=56, den=dict(vi=[0, 2.4, 7.4]))], hk=MINH, chu=[dict(text='Cực · Đạo · Thuỷ', kieu='goc', tu=2.0, den=6.6)],
     thoai=[dan(0.3, 'Thời thượng cổ thần thoại, ngoài cảnh giới tu vi, còn có cảnh giới của linh lực — chia ba cảnh thần bí: cực, đạo, thuỷ. Ba cảnh không nối tiếp nhau — một khi hình thành, cả đời không đổi, trừ khi tán công tu lại. Vào được — nói khó không khó, nói dễ không dễ — phần lớn là cơ duyên vô tình.')])
QUY = [dict(ma='ao-anh-lao-gia', hd=[dict(hd='quy', vi=[math.cos(a) * 2.2, math.sin(a) * 2.2 - 1], huong=round(math.degrees(math.atan2(-math.cos(a), -math.sin(a))), 0), lay=0.6)], mau=[0.4, 0.38, 0.34]) for a in (0.4, 1.2, 1.9, 2.7)]
shot('s68', dai=9.0, **MC, hu=[dict(loai='hao-quang', nv='a', tu=0.2, mau='lam'), dict(loai='hat-linh', tam=[0, 1.2, -1], r=1.2, cao=2, n=60, mau='lam2'), dict(loai='qua-cau', vi=[0, 4.6, -3], r=0.9, mau=[0.9, 0.85, 0.6], tu=1.0)] + [dict(loai='va-cham', vi=[math.cos(i) * 1.1, 1.2, math.sin(i) * 1.1 - 1], tu=1.6 + i * 0.6, co=0.4, mau=m) for i, m in enumerate(['do', 'luc', 'vang'])],
     nv=dict(dict(a=TU_SI([0, -1], 0, hd=[tt([0, -1], 0, handR=[-0.2, 1.4, 0.4], fingR='chi')])), **{f'q{i}': q for i, q in enumerate(QUY)}), may=[dict(t=0, vi=[0, 2.4, 5.5], nhin=[0, 2.0, -1.5], fov=56)], hk=MINH, chu=[dict(text='Cực cảnh', kieu='goc', tu=1.0, den=8.6)],
     thoai=[dan(0.3, 'Thời ấy, ai có chút kinh nghiệm đều không chọn cực cảnh: công kích cao, nhưng nhược điểm nhiều — chết người nhất là "vạn vật chi chung cực": thuộc tính linh lực từ đó chỉ đi đường cực đoan, không dung hợp với bất kỳ thuộc tính nào — mà đó lại là mấu chốt để từ Nguyên Anh bước vào Hoá Thần: Hoá Thần cần hoà với trời đất, thành tuần hoàn, chứ không đi cực đoan. Nhưng cùng cấp — không ai chống nổi; Nguyên Anh hậu kỳ cực cảnh là chí tôn dưới Hoá Thần, không cần pháp bảo.')])
shot('s69', dai=7.0, **MC, hu=[dict(loai='hao-quang', nv='a', tu=0.3, mau='vang'), dict(loai='hat-linh', tam=[-1.6, 1.4, -1], r=1.2, cao=2.2, n=60, mau='vang'), dict(loai='hao-quang', nv='b', tu=3.2, mau='luc'), dict(loai='hat-linh', tam=[1.8, 3.2, -3], r=1.0, cao=1.6, n=50, mau='luc')],
     nv=dict(a=TU_SI([-1.6, -1], 20, hd=[dung([-1.6, -1], 20, 'sau'), bay([[1.2, -1.6, 0, -1], [3.0, -1.6, 2.2, -2]], t0=1.2)]), b=TU_SI([1.8, -3], -10, hd=[dung([1.8, -3], -10, 'sau', cao=2.4)])), may=[dict(t=0, vi=[0, 2.0, 6], nhin=[0, 1.8, -2], fov=56)], hk=MINH,
     thoai=[dan(0.3, 'Đạo cảnh — cảnh giới mọi người tu đều mơ: truyền rằng linh lực bước vào đạo cảnh thì Hoá Thần chỉ là chuyện sớm muộn. Còn thuỷ cảnh — nếu ví cực cảnh là chết, thì thuỷ cảnh là sống! Không phải kẻ dưới Hoá Thần tham ngộ được — ngay với Hoá Thần, cũng là có thể trông mà không thể tới.')])
shot('s70', dai=6.0, **MC, hu=[dict(c, den=2.0) for c in BA(-3)] + [dict(loai='hat-linh', tam=[0, 3.4, -4], r=2.6, cao=1.5, n=80, mau='vang2', tu=1.8)], nv=dict(a=TU_SI([0, -1], 0)), may=[dict(t=0, vi=[0, 2.2, 6], nhin=[0, 2.6, -3], fov=56)], hk=dict(MINH, loc='sepia(0.8) brightness(0.85) saturate(0.5)'),
     thoai=[dan(0.3, 'Ba cảnh giới ấy đều hư vô mờ mịt; nhất là sau khi thời thượng cổ thần thoại tan vỡ — lời đồn về chúng cũng theo thời gian dần tan biến. Tu tiên giả ngày nay — không ai để ý tới linh lực của mình; họ chỉ để ý cảnh giới tu vi.')])
shot('s71', dai=7.0, **SANG, hu=[dict(loai='hat-linh', tam=[DAY_V[0] + 0.3, 1.25 - SAU, DAY_V[1] + 0.4], r=0.06, cao=0.08, n=16, mau='lam2')], nv=dict(vl=VLd(tt(DAY_V, 90, cao=-SAU, handR=[-0.05, 1.25, 0.4], fingR='chi', head=[0.3, 0, 0]))), may=[dict(cam(bo='tayP', goc=-20, xa=0.5, fov=30), den=dict(fov=26))],
     thoai=[dan(0.3, 'Vương Lâm không biết: linh lực của cậu lúc này — qua nhiều lần dị biến cực âm và nuốt hoà — đã đang hướng về cực cảnh! Căn nguyên chính là Hoàng Tuyền Thăng Khiếu Quyết — thật ra là một trong số ít công pháp có thể tu ra linh lực cực cảnh. Chỉ là bản Tư Đồ Nam truyền khác xa bản thượng cổ — nhiều chỗ theo năm tháng đã tàn khuyết, phần lớn do người sau chỉnh lý lại, tựa mà không phải. Còn nguyên nhân then chốt để linh lực của cậu chạm tới ngưỡng cực cảnh — thật ra, nằm ở hạt châu Thiên Nghịch……')])
# ĐOẠN L — KẾT
shot('s72', dai=3.0, **SANG, nv=dict(vl=VLd(tt(DAY_V, 90, cao=-SAU, handR=[-0.05, 1.25, 0.4], fingR='chi'), dung(DAY_V, 90, cao=-SAU, t0=1.2), khong_chop=True, bieucam=[[1.2, dict(surprised=0.6, angry=0.3)]], nhin=[[1.2, [0, 6, 0]]])), may=[cam(goc=-25, xa=0.75, fov=28)])
shot('s73', dai=4.0, **SANG, hu=[dict(loai='vet-sang', a=[24, 2, 6], b=[-18, 1.6, 0.5], tu=1.6, mau='lam')], nv=dict(vl=VLd(dung(DAY_V, 90, cao=-SAU), bay([[0.4, DAY_V[0], -SAU, DAY_V[1]], [1.4, MEP[0] + 2, 0.4, 0]], t0=0.4, lech=-90), dung([MEP[0] + 2, 0], 90, t0=1.4)), qn=dict(ma=QN, hd=[bay([[1.6, 24, 0.4, 6], [3.6, -18, 0.2, 0.5]], lech=-90)])),
     may=[dict(t=0, vi=[-27, 2.4, 5], nhin=[-19, 1.0, 0.5], fov=58, den=dict(nhin=[-14, 0.8, 1.5]))], chu=[dict(text='Tập sau: Kình', kieu='giua', tu=3.0, den=4.0)], hk=dict(fade_ra=0.5), am=dict(sfx=[['gio-manh', 1.6, 0.6, 2], ['gam', 3.0, 0.5]]))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-44', tieu_de='Tiên Nghịch — Tập 44: Cực âm linh lực', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
