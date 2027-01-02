# Sinh shot Tập 57 "Cốc mở" (Chương 113–114) theo kich-ban/tap-57.md. Chạy: python shot/tap-57/_viet.py
# Lời DẪN/ thoại lấy thẳng từ kịch bản (LOI) để luôn khớp bản mới nhất. Ngoài cốc = man-hoang chính ngọ (gio trua, nắng gắt); thị trấn = cho-huyen.
# Trục: trận bát giác giữa nền (z −8); chính đạo trái (−x), ma đạo phải (+x, DHN phải-giữa), tán tu tiền cảnh (z +4…6, lưng quay máy). Lâm Dịch đáp giữa tiền cảnh.
# Bóp hồn: hồn kỳ (co-phuon nhỏ cạnh tay DHN) + đốm vàng → khói mỏng, một nốt "tích"; không mặt người, không kêu.
import json, os, sys, math, re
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
MD = open(os.path.join(D, '..', '..', '..', 'kich-ban', 'tap-57.md'), encoding='utf8', errors='replace').read()
def LOI(ma, ma_vai=None):  # lời trong kịch bản của shot S57-ma; ma_vai=None → DẪN
    b = re.search(rf'#### S57-{ma} .*?(?=\n####|\n## |\n---)', MD, re.S).group(0)
    k = 'DẪN' if ma_vai is None else ma_vai
    return [m.group(1).replace('**', '') for m in re.finditer(rf'- {re.escape(k)}[^:\n]*: "(.*)"', b)]
def dan(at, ma): return noi('dan', None, at, ' '.join(LOI(ma)))
def vai(v, nv, at, ma, ma_vai, i=0, **k): return noi(v, nv, at, LOI(ma, ma_vai)[i], **k)
VA = dict(fade_vao=0.25, fade_ra=0.25, loc='sepia(0.6) brightness(0.9)')
NGOAI = dict(boicanh='ngoai-coc', gio='trua', bc={'tran_vi': [0, -8], 'tran_r': 3.6})  # B86 ngoài Quyết Minh cốc (phim-kien-truc): trận đá khắc trùng TRAN, hai núi miệng cốc sau trận, thị trấn z 28+
NONG = dict(loc='saturate(1.15) brightness(1.08) contrast(1.05)')   # chính ngọ
TRAN = [0, -8]
def TRAN_SANG(tu=0, den=None, manh=1.0):
    h = [dict(loai='phap-tran', vi=[TRAN[0], 0.05, TRAN[1]], co=3.2, mau='lam2', tu=tu, xoay=0.4), dict(loai='man-sang', vi=[TRAN[0], 0, TRAN[1]], r=2.6, tu=tu + 0.3, mau=0xe0f0ff), dict(loai='loe-diem', vi=[TRAN[0], 1.2, TRAN[1]], tu=tu + 0.4, mau='lam2', co=0.35 * manh)]
    if den is not None:
        for x in h: x['den'] = den
    return h
TRAN_TAT = [dict(loai='phap-tran', vi=[TRAN[0], 0.05, TRAN[1]], co=3.2, mau='xam', tu=-1, xoay=0.05)]
# nhóm
TT_M = ['de-tu-hnp', 'hoang-y-de-tu', 'de-tu-vo-phong', 'thanh-nien-ao-hoa', 'de-tu-huyen-dao-nam', 'dan-lang-1', 'dan-lang-2']
def TANTU(n=14, z0=4.5, nhin=True, bo=(), **k):
    d = {f't{i}': dict(ma=TT_M[i % len(TT_M)], hd=[dung([round(-5 + (i % 7) * 1.6, 2), round(z0 + (i // 7) * 1.0 + (i % 2) * 0.3, 2)], 180)], nhin=[[0, [TRAN[0], 1.2, TRAN[1]]]] if nhin else []) for i in range(n) if i not in bo}
    d.update(k); return d
DHN_V = [4.2, -2.2]
NA_M = ['hac-y-nhan', 'trung-nien-mat-lanh', 'ma-truong-lao', 'lao-mat-den-vo-phong']
def MA(bo=(), **k):
    d = {f'm{i}': dict(ma=NA_M[i], hd=[dung([round(DHN_V[0] + [-1.2, 1.2, 0.6, 1.9][i], 2), round(DHN_V[1] + [0.4, 0.3, -1.0, -0.6][i], 2)], -150)], bieucam_co=dict(angry=0.3)) for i in range(4) if i not in bo}
    d['dh'] = DHNd(); d.update(k); return d
DHNd = lambda *hd, **k: dict(dict(ma='dang-hoa-nguyen', hd=list(hd) or [dung(DHN_V, -160, 'sau')], bieucam_co=dict(angry=0.5)), **k)
TH_V = [-4.4, -2.4]; TQV_V = [-3.2, -1.8]; HH_V = [-6.0, -3.2]
def CHINH(bo=(), **k):
    d = dict(th=dict(ma='tan-hai', hd=[dung(TH_V, 160, 'sau')], bieucam_co=dict(angry=0.4)), tq=dict(ma='thuong-quan-van', hd=[dung(TQV_V, 170, 'sau')], bieucam_co=dict(happy=0.3)),
             n1=dict(ma='trung-nien-huyen-dao', hd=[dung([-5.6, -1.4], 160)]), n2=dict(ma='ly-truong-lao', hd=[dung([-6.8, -2.0], 150)]),
             rh=dict(ma='tran-hoan', hd=[dung([HH_V[0] - 0.4, HH_V[1]], 150)]), rn=dict(ma='tran-nghien', hd=[dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 150)]))
    for x in bo: d.pop(x, None)
    d.update(k); return d
HK = lambda t_bop, tu=0: [dict(loai='vat', ten='the-bai', vi=[DHN_V[0] + 0.35, 1.22, DHN_V[1] - 0.38], co=2.2, mau=[0.08, 0.07, 0.1], tu=tu)] + [dict(loai='loe-diem', vi=[DHN_V[0] + 0.35 + 0.05 * (i - 2), 1.25 + 0.06 * (i % 2), DHN_V[1] - 0.36], tu=tu, den=(t_bop if i == 2 else None), mau='vang2', co=0.015) for i in range(5)] + [dict(loai='khoi', vi=[DHN_V[0] + 0.35, 1.28, DHN_V[1] - 0.36], tu=t_bop, mau='vang')]
def _don(h):
    for x in h:
        if x.get('den') is None: x.pop('den', None)
    return h
BOP = lambda t_bop: dict(hu=_don(HK(t_bop)), am=dict(sfx=[['tach', t_bop, 0.25]]))
CAN_HK = dict(t=0, vi=dict(nv='dh', bo='nguc', goc=25, xa=0.75), nhin=dict(nv='dh', bo='nguc', lech=[0.1, 0.05, 0]), fov=36)
DHN_BOP = lambda t_bop: DHNd(dung(DHN_V, -160, 'sau'), tt(DHN_V, -160, t0=0.3, handR=[0.12, 1.25, 0.35], fingR='palm'), tt(DHN_V, -160, t0=t_bop - 0.2, handR=[0.14, 1.27, 0.36], fingR='chop'), bieucam_co=dict(angry=0.7))
# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='mong-canh', gio='dem', bc={}, nv=dict(na=dict(ma='nguyen-anh-tu-do-nam', hd=[dict(hd='toa-thien', vi=[1.6, -3.5], huong=-20, cao=2.6)], co=5.0), vl=dict(ma='vuong-lam-27t-ao-den', hd=[dict(hd='toa-thien', vi=[-0.6, 1.4], huong=160, cao=0)])), may=[dict(t=0, vi=[-6, 6, 14], nhin=[0.5, 2.5, -2], fov=60)], hk=dict(VA, loc='grayscale(0.9) sepia(0.3) brightness(0.8)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, '01')])
shot('s02', dai=2.6, **NGOAI, may=[dict(t=0, vi=[0, 2, 10], nhin=[0, 2, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 57: Cốc mở', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — TRƯỚC NGÀY MỞ
shot('s03', dai=5.0, boicanh='ngoai-coc', gio='sang-suong', bc={'tran_vi': [0, -8], 'tran_r': 3.6}, hu=TRAN_TAT, nv={}, may=[dict(t=0, vi=[0, 3, 10], nhin=[0, 3, -8], fov=56)], hk=dict(fade_vao=1.0),
     thoai=[dan(0.3, '03')])
DOI = {f'g{i}': dict(ma=TT_M[i % 7], hd=[dung([round(-8 + i * 1.5, 1), round(1 + (i % 3) * 1.6, 1)], 180 + (i % 3 - 1) * 20)], nhin=[[0, [0, 1, -8]]]) for i in range(11)}
shot('s04', dai=6.0, **NGOAI, hu=TRAN_TAT, nv=DOI, may=[dict(t=0, vi=[-7, 2.6, 8], nhin=[-3, 1.2, -2], fov=56, den=dict(vi=[3, 2.6, 8], nhin=[2, 1.2, -2]))], hk=NONG,
     thoai=[dan(0.3, '04')])
A2 = [-0.8, 1.0]; B2 = [0.8, 1.0]
shot('s05', dai=4.0, **NGOAI, hu=[dict(loai='vet-sang', a=[A2[0], 1.3, A2[1]], b=[B2[0], 1.3, B2[1]], tu=1.0, den=1.4, mau='do'), dict(loai='va-cham', vi=[0, 1.3, 1.0], tu=1.4, co=0.5, mau='vang'), dict(loai='vet-sang', a=[B2[0], 1.4, B2[1]], b=[A2[0], 1.4, A2[1]], tu=2.2, den=2.6, mau='lam')],
     nv=dict({f'g{i}': dict(ma=TT_M[i % 7], hd=[dung([round(-3 + i * 1.2, 1), 3.0], 180), di([round(-3 + i * 1.2, 1), 3.0], [round(-3.5 + i * 1.4, 1), 3.8], 1.0, 2.0, lui=True)], nhin=[[0, [0, 1.3, 1]]], bieucam_co=dict(surprised=0.5)) for i in range(6)}, a=dict(ma='de-tu-vo-phong', hd=[dung(A2, 90), tt(A2, 90, t0=0.8, handR=[-0.2, 1.4, 0.55], fingR='chi')], bieucam_co=dict(angry=0.8)), b=dict(ma='thanh-nien-ao-hoa', hd=[dung(B2, -90), tt(B2, -90, t0=1.8, handR=[-0.2, 1.4, 0.55], fingR='palm')], bieucam_co=dict(angry=0.8))),
     may=[dict(t=0, vi=[0.4, 1.5, 4.6], nhin=[0, 1.2, 1], fov=48)], hk=dict(NONG, va=[[1.4, 0.08]]), am=dict(sfx=[['keng', 1.4, 0.5], ['keng', 2.6, 0.4]]),
     thoai=[dan(0.3, '05')])
PHO = {f'p{i}': dict(ma=TT_M[i % 7], hd=[di([round(-4 + (i % 4) * 2.2, 1), round(-2 + (i // 4) * 1.6, 1)], [round(-3 + (i % 4) * 2.2, 1), round(-1.2 + (i // 4) * 1.6, 1)], 0, 7)]) for i in range(10)}
shot('s06', dai=7.0, boicanh='cho-huyen', gio='trua', bc={}, hu=[dict(loai='vat', ten=t, vi=[x, 0.9, -3.2], co=1.2) for t, x in [('linh-thach', -2.6), ('binh-su', -2.2), ('hop-dan', -1.8), ('kiem-bac', 1.6), ('ngoc-phu', 2.0)]], nv=PHO, may=[dict(t=0, vi=[-4, 2.2, 5], nhin=[-1, 1.2, -1.5], fov=56, den=dict(vi=[2, 2.2, 5], nhin=[1, 1.2, -1.5]))], hk=NONG,
     thoai=[dan(0.3, '06')])
# ĐOẠN C — NGÀY MỞ
def DONG_DUC():
    d = TANTU(21, 4.0); d.update(CHINH()); d.update(MA())
    for i in range(6): d[f'x{i}'] = dict(ma=TT_M[(i + 3) % 7], hd=[dung([round(-8 + i * 3.2, 1), round(7.2 + (i % 2), 1)], 180)])
    return d
CO_PHAI = [dict(loai='co-phuon', vi=[x, 0, z], mau=m, cao=3.0, huong=180) for x, z, m in [(-7.4, -3.0, 0xe0e0e0), (-5.0, -2.2, 0xd8b040), (-3.8, -2.6, 0x3060a0), (5.6, -3.0, 0x141216), (3.0, -3.2, 0x7a1810)]]
shot('s07', dai=6.0, **NGOAI, hu=TRAN_TAT + CO_PHAI, nv=DONG_DUC(), may=[dict(t=0, vi=[0, 6, 14], nhin=[0, 0.5, -3], fov=60, den=dict(vi=[0, 14, 22]))], hk=NONG,
     thoai=[dan(0.3, '07')])
TT8 = {f't{i}': dict(ma=['de-tu-hnp', 'dan-lang-1', 'dan-lang-2', 'hoang-y-de-tu'][i % 4], hd=[dung([round(-1.2 + i * 0.6, 1), 4.6 + (i % 2) * 0.4], 180), tt([round(-1.2 + i * 0.6, 1), 4.6 + (i % 2) * 0.4], 180, t0=0.6 + i * 0.2, head=[-0.2, 0, 0])]) for i in range(5)}
shot('s08', dai=6.0, **NGOAI, hu=TRAN_TAT, nv=dict(TT8, t2=dict(ma='dan-lang-2', hd=[dung([0, 4.6], 180)], bieucam_co=dict(blink=1, relaxed=0.6))), may=[dict(t=0, vi=[0.4, 1.7, 7.0], nhin=[0, 1.4, 4.6], fov=44)], hk=NONG,
     thoai=[dan(0.3, '08')])
shot('s09', dai=4.0, **NGOAI, hu=TRAN_TAT, nv={f'p{i}': dict(ma=TT_M[i % 7], hd=[di([round(-6 + i * 1.3, 1), 10], [round(-5 + i * 1.1, 1), 5.2], 0, 4)]) for i in range(9)}, may=[dict(t=0, vi=[7, 3, 9], nhin=[0, 1.2, 6], fov=56)], hk=NONG,
     thoai=[dan(0.3, '09')])
shot('s10', dai=5.0, **NGOAI, hu=[dict(loai='hoi-nuoc', vi=[0, 0.5, 2], tu=0)], nv={}, may=[dict(t=0, vi=[0, 1.6, 6], nhin=[0, 6, -10], fov=60, den=dict(nhin=[0, 12, -10]))], hk=dict(loc='saturate(1.2) brightness(1.15) contrast(1.05)'),
     thoai=[dan(0.3, '10')])
shot('s11', dai=5.0, **NGOAI, hu=TRAN_TAT, nv={f't{i}': dict(ma=TT_M[i % 7], hd=[dung([round(-1.0 + i * 0.7, 1), 4.6], 180)], khong_chop=True, nhin=[[0, [TRAN[0], 1.2, TRAN[1]]]]) for i in range(4)}, may=[dict(t=0, vi=[0.2, 1.6, 2.6], nhin=[0, 1.6, 4.6], fov=40)], hk=NONG,
     thoai=[dan(0.3, '11')])
shot('s12', dai=6.0, **NGOAI, hu=TRAN_TAT + [dict(loai='suong', vi=[0, 2, -18], tu=-1)], nv={}, may=[dict(t=0, vi=[0, 60, -20], nhin=[0, 0, -20], fov=60, den=dict(vi=[0, 6, 4], nhin=[0, 0.5, -8]))], hk=NONG, chu=[dict(text='Quyết Minh cốc — lối ra', kieu='goc', tu=3.0, den=5.6)],
     thoai=[dan(0.3, '12')])
# ĐOẠN D — LẦN SÁNG 1: PHIÊU MIỂU
shot('s13', dai=5.0, **NGOAI, hu=TRAN_TAT, nv=MA(), may=[dict(t=0, vi=[DHN_V[0] - 1.6, 1.6, DHN_V[1] + 4.2], nhin=[DHN_V[0] + 0.4, 1.3, DHN_V[1]], fov=44)], hk=NONG,
     thoai=[dan(0.3, '13')])
shot('s14', dai=4.0, **NGOAI, hu=TRAN_SANG(0.2), nv=MA(dh=DHNd(nhin=[[0, [TRAN[0], 1.2, TRAN[1]]]], bieucam_co=dict(angry=0.6, happy=0.4))), may=[dict(cam('dh', goc=-20, xa=0.75, fov=28), den=dict(fov=26))], hk=NONG)
def RA(n, tu, mau_ma, z1=-5.2, toa=1.2):
    return {f'r{i}': dict(ma=mau_ma(i), hd=[dict(hd='dung', vi=[200, 200], huong=180), dung([round(TRAN[0] - (n - 1) * toa / 2 + i * toa, 2), TRAN[1] + 0.4], 180, t0=tu + i * 0.12), di([round(TRAN[0] - (n - 1) * toa / 2 + i * toa, 2), TRAN[1] + 0.4], [round(TRAN[0] - (n - 1) * toa / 2 + i * toa, 2), z1], tu + 0.6 + i * 0.12, tu + 3.0)]) for i in range(n)}
PM8 = lambda i: 'de-tu-phieu-mieu'
shot('s15', dai=4.6, **NGOAI, hu=TRAN_SANG(0), nv=RA(8, 1.0, PM8, toa=0.75), may=[dict(t=0, vi=[0, 1.8, -1], nhin=[0, 1.2, -7.4], fov=52)], cham=[[0.6, 3.6, 0.5]], hk=NONG, am=dict(sfx=[['huyen-ao', 0.2, 0.5]]))
shot('s16', dai=5.0, **NGOAI, **BOP(2.6), nv=MA(dh=DHN_BOP(2.6)), may=[CAN_HK], hk=dict(NONG, va=[[2.6, 0.03]]),
     thoai=[dan(3.0, '16')])
S[-1]['nv']['dh']['bieucam'] = [[0, dict(sad=0.4, angry=0.5)]]
shot('s17', dai=4.0, **NGOAI, hu=TRAN_SANG(-1, manh=0.5), nv=TANTU(14, 4.2, t3=dict(ma='dan-lang-1', hd=[dung([-0.2, 4.4], 180), dung([-0.2, 4.4], 120, t0=0.6, tu_huong=180, xoay=0.4), tt([-0.2, 4.4], 120, t0=1.0, handR=[-0.3, 1.5, 0.6], fingR='chi')])), may=[dict(t=0, vi=[1.6, 1.7, 7.4], nhin=[-0.2, 1.5, 4.4], fov=44)], hk=NONG, am=dict(sfx=[['dam-dong', 0, 0.5]]),
     thoai=[vai('tt3', 't3', 0.5, '17', 'TT3')])
TTc = lambda k, m, v, h=180: {k: dict(ma=m, hd=[dung(v, h)], bieucam_co=dict(surprised=0.4))}
shot('s18', dai=3.6, **NGOAI, nv=TANTU(14, 4.2, t4=dict(ma='hoang-y-de-tu', hd=[dung([0.9, 4.6], 160)], bieucam_co=dict(surprised=0.6))), may=[cam('t4', goc=-160, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tt4', 't4', 0.3, '18', 'TT4')])
shot('s19', dai=3.6, **NGOAI, nv=TANTU(14, 4.2, t5=dict(ma='thanh-nien-ao-hoa', hd=[dung([2.2, 4.4], 200), tt([2.2, 4.4], 200, t0=0.4, handR=[-0.3, 1.5, 0.6], fingR='chi')], bieucam_co=dict(happy=0.5))), may=[cam('t5', goc=160, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tt5', 't5', 0.3, '19', 'TT5')])
shot('s20', dai=5.0, **NGOAI, nv=TANTU(14, 4.2, t2=dict(ma='de-tu-hnp', hd=[dung([-1.6, 4.8], 140)], bieucam_co=dict(happy=0.4, angry=0.2))), may=[cam('t2', goc=-150, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tt2', 't2', 0.3, '20', 'TT2')])
shot('s21', dai=6.0, **NGOAI, nv=TANTU(14, 4.2, t1=dict(ma='dan-lang-1', hd=[dung([-0.6, 5.0], 240), tt([-0.6, 5.0], 240, t0=0.6, head=[0, 0.3, 0]), tt([-0.6, 5.0], 240, t0=1.0, head=[0, -0.3, 0]), dung([-0.6, 5.0], 240, t0=1.4)], bieucam_co=dict(relaxed=0.4))), may=[cam('t1', goc=170, xa=0.85, fov=30)], hk=NONG, thoai=[vai('tt1', 't1', 0.3, '21', 'TT1')])
shot('s22', dai=6.0, **NGOAI, hu=CO_PHAI, nv=CHINH(), may=[dict(t=0, vi=[-8, 1.7, 1.6], nhin=[-6.6, 1.4, -2.6], fov=44, den=dict(vi=[-3.6, 1.7, 1.6], nhin=[-4.2, 1.4, -2.4]))], hk=NONG, chu=[dict(text='Tân Hải — lão tổ Phiêu Miểu Tông', kieu='goc', tu=3.6, den=5.8)],
     thoai=[dan(0.3, '22')])
shot('s23', dai=4.0, **NGOAI, nv=CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, 160, 'sau')], khong_chop=True, bieucam_co=dict(angry=0.6), nhin=[[0, [TRAN[0], 1.2, TRAN[1]]]])), may=[cam('th', goc=-20, xa=0.75, fov=28)], hk=NONG)
PMg = lambda n=8, z=TH_V[1] + 1.2, **k: dict({f'p{i}': dict(ma='de-tu-phieu-mieu', hd=[dung([round(TH_V[0] - 1.4 + (i % 4) * 0.7, 2), round(z + (i // 4) * 0.7, 2)], 0)], bieucam_co=dict(sad=0.8), khong_chop=True) for i in range(n)}, **k)
shot('s24', dai=5.0, **NGOAI, nv=dict(CHINH(), **{f'p{i}': dict(ma='de-tu-phieu-mieu', hd=[di([round(-1.2 + i * 0.35, 2), -5], [round(TH_V[0] - 1.4 + (i % 4) * 0.7, 2), round(TH_V[1] + 1.2 + (i // 4) * 0.7, 2)], 0, 4.6), tt([round(TH_V[0] - 1.4 + (i % 4) * 0.7, 2), round(TH_V[1] + 1.2 + (i // 4) * 0.7, 2)], -60, t0=4.6, head=[0.4, 0, 0])], bieucam_co=dict(sad=0.8, angry=0.2), mau=[1.0, 0.92, 0.92]) for i in range(8)}),
     may=[dict(t=0, vi=[-1.6, 1.6, 2.2], nhin=[-2.4, 1.2, -3], fov=52)], hk=NONG)
shot('s25', dai=6.0, **NGOAI, nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, 160, 'sau')], bieucam_co=dict(angry=0.8, sad=0.2))), **PMg()), may=[cam('th', goc=20, xa=0.75, fov=28)], hk=NONG,
     thoai=[dan(0.3, '25')])
shot('s26', dai=7.0, **NGOAI, nv=dict(CHINH(tq=dict(ma='thuong-quan-van', hd=[dung(TQV_V, -120, 'sau')], nhin=[[0, 'nv:th']], bieucam_co=dict(happy=0.6))), **PMg()), may=[dict(t=0, vi=[-3.0, 1.6, 0.6], nhin=[-3.8, 1.45, -2.1], fov=40)], hk=NONG, chu=[dict(text='Thượng Quan Vân — lão tổ Nguyên Thiên phái', kieu='goc', tu=1.0, den=4.6)],
     thoai=[vai('tqv', 'tq', 0.4, '26', 'TQV')])
shot('s27', dai=6.0, **NGOAI, nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, 60, 'sau')], nhin=[[0, 'nv:tq']], bieucam_co=dict(angry=0.7, happy=0.2))), **PMg()), may=[cam('th', goc=-25, xa=0.75, fov=28)], hk=NONG, thoai=[vai('tanh', 'th', 0.3, '27', 'TH')])
shot('s28', dai=4.0, **NGOAI, nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, -10, 'sau')], bieucam_co=dict(angry=0.8))), **PMg()), may=[dict(cam('th', goc=-160, xa=0.9, fov=30), den=dict(fov=28))], hk=NONG, thoai=[vai('tanh', 'th', 0.6, '28', 'TH')])
P1 = [TH_V[0] - 1.4, TH_V[1] + 1.2]
shot('s29', dai=5.0, **NGOAI, nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, -10, 'sau')], bieucam_co=dict(angry=0.8))), **{f'p{i}': dict(ma='de-tu-phieu-mieu', hd=[dung([round(TH_V[0] - 1.4 + (i % 4) * 0.7, 2), round(TH_V[1] + 1.2 + (i // 4) * 0.7, 2)], 170), dict(hd='quy', vi=[round(TH_V[0] - 1.4 + (i % 4) * 0.7, 2), round(TH_V[1] + 1.2 + (i // 4) * 0.7, 2)], huong=170, t0=0.5 + (0 if i == 0 else 0.6 + i * 0.08))], bieucam_co=dict(sad=1, surprised=0.5)) for i in range(8)}),
     may=[dict(t=0, vi=[TH_V[0] - 0.6, 1.2, TH_V[1] + 3.6], nhin=[P1[0] + 0.8, 0.8, P1[1] + 0.4], fov=44)], hk=dict(NONG, va=[[0.5, 0.05]]), am=dict(sfx=[['go-duc', 0.5, 0.5]]),
     thoai=[vai('pmd1', 'p0', 1.4, '29', 'PMD1')])
QUY8 = lambda: {f'p{i}': dict(ma='de-tu-phieu-mieu', hd=[dict(hd='quy', vi=[round(TH_V[0] - 1.4 + (i % 4) * 0.7, 2), round(TH_V[1] + 1.2 + (i // 4) * 0.7, 2)], huong=170)], bieucam_co=dict(sad=1)) for i in range(8)}
shot('s30', dai=4.0, **NGOAI, nv=dict(CHINH(tq=dict(ma='thuong-quan-van', hd=[dung(TQV_V, -120, 'sau'), tt(TQV_V, -120, t0=1.0, head=[0, 0.3, 0]), tt(TQV_V, -120, t0=1.5, head=[0, -0.3, 0]), dung(TQV_V, -120, 'sau', t0=2.0)], bieucam_co=dict(sad=0.5, happy=0.3))), **QUY8()), may=[cam('tq', goc=20, xa=0.75, fov=28)], hk=NONG,
     thoai=[dan(0.3, '30')])
shot('s31', dai=4.0, **NGOAI, nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, -10, 'sau')], bieucam_co=dict(angry=0.9, happy=0.2))), **QUY8()), may=[cam('th', goc=-160, xa=0.75, fov=28)], hk=NONG, thoai=[vai('tanh', 'th', 0.3, '31', 'TH')])
VONG_M = [dict(loai='man-sang', vi=[TH_V[0] - 0.4, 0, TH_V[1] + 1.2], r=2.0, tu=1.6, mau=0xf4f0e8)]
shot('s32', dai=5.0, **NGOAI, hu=VONG_M, nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, -10, 'sau'), tt(TH_V, -10, t0=1.2, handR=[-0.5, 1.3, 0.5], fingR='palm')], bieucam_co=dict(angry=0.7))), **QUY8()), may=[dict(t=0, vi=[-1.4, 2.4, 3.6], nhin=[TH_V[0] - 0.4, 0.9, TH_V[1] + 1], fov=50)], cham=[[0.6, 3.6, 0.5]], hk=dict(NONG, va=[[1.6, 0.04]]), am=dict(sfx=[['huyen-ao', 1.6, 0.5]]))
shot('s33', dai=3.6, **NGOAI, hu=[dict(h, tu=-1) for h in VONG_M], nv=dict(CHINH(tq=dict(ma='thuong-quan-van', hd=[dung(TQV_V, -120, 'sau'), tt(TQV_V, -120, t0=0.4, head=[-0.2, 0, 0])], bieucam_co=dict(happy=0.5, angry=0.2))), **QUY8()), may=[cam('tq', goc=-25, xa=0.75, fov=28)], hk=NONG,
     thoai=[dan(0.5, '33')])
shot('s34', dai=5.0, **NGOAI, hu=[dict(h, tu=-1) for h in VONG_M], nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, -10, 'sau')], bieucam=[[0, dict(angry=0.5)], [2.6, dict(surprised=0.6, angry=0.7)]])), **QUY8()), may=[dict(t=0, vi=[TH_V[0] + 0.6, 1.5, TH_V[1] + 2.8], nhin=[TH_V[0] - 0.5, 1.2, TH_V[1] + 0.6], fov=40)], hk=dict(NONG, loc='saturate(0.9) brightness(1.15) blur(0.5px)'),
     thoai=[dan(0.3, '34')])
TH_Q = TT_M
shot('s35', dai=5.0, **NGOAI, hu=[dict(h, tu=-1, den=3.6) for h in VONG_M], nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, -10, 'sau'), tt(TH_V, -10, t0=3.2, handR=[-0.5, 1.3, 0.5], fingR='palm'), dung(TH_V, 160, 'sau', t0=3.8, tu_huong=-10, xoay=0.5)], bieucam_co=dict(angry=0.8))), **QUY8()), may=[cam('th', goc=-160, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tanh', 'th', 0.6, '35', 'TH')])
PM_SAU = lambda: {f'p{i}': dict(ma='de-tu-phieu-mieu', hd=[dung([round(TH_V[0] - 1.0 + (i % 4) * 0.6, 2), round(TH_V[1] - 1.0 - (i // 4) * 0.6, 2)], 160)], bieucam_co=dict(sad=0.6)) for i in range(8)}
shot('s36', dai=4.0, **NGOAI, nv=dict(CHINH(tq=dict(ma='thuong-quan-van', hd=[dung(TQV_V, -120, 'sau')], nhin=[[0, 'nv:th']], bieucam_co=dict(happy=0.5))), **PM_SAU()), may=[cam('tq', goc=25, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tqv', 'tq', 0.4, '36', 'TQV')])
# ĐOẠN E — LẦN SÁNG 2: HỢP HOAN
shot('s37', dai=4.0, **NGOAI, nv=dict(CHINH(th=dict(ma='tan-hai', hd=[dung(TH_V, 60, 'sau')], nhin=[[0, 'nv:tq']], bieucam_co=dict(relaxed=0.4))), **PM_SAU()), may=[cam('th', goc=-30, xa=0.75, fov=28)], hk=NONG, thoai=[vai('tanh', 'th', 0.3, '37', 'TH')])
shot('s38', dai=4.0, **NGOAI, hu=TRAN_SANG(0.6), nv=TANTU(14, 4.2), may=[dict(t=0, vi=[0, 1.9, 8.4], nhin=[0, 1.0, -6], fov=54)], hk=NONG, am=dict(sfx=[['huyen-ao', 0.6, 0.5]], nhac='im'))
shot('s39', dai=6.0, **NGOAI, hu=TRAN_SANG(-1, manh=0.6), nv=MA(dh=DHNd(dung(DHN_V, -160), tt(DHN_V, -160, t0=0.6, handR=[0.18, 1.0, 0.25], fingR='nam'), bieucam_co=dict(angry=0.8))), may=[dict(t=0, vi=[DHN_V[0] + 0.5, 1.15, DHN_V[1] + 0.8], nhin=[DHN_V[0] + 0.18, 1.0, DHN_V[1] + 0.25], fov=34, den=dict(fov=30))], hk=NONG,
     thoai=[dan(0.3, '39')])
HH13 = lambda i: 'nu-de-tu-hop-hoan' if i % 2 else 'de-tu-hnp'
shot('s40', dai=4.0, **NGOAI, hu=TRAN_SANG(-1), nv=RA(13, 0.4, HH13, toa=0.55), may=[dict(t=0, vi=[0, 1.8, -1], nhin=[0, 1.2, -7.4], fov=54)], hk=NONG)
shot('s41', dai=4.0, **NGOAI, **BOP(2.0), nv=MA(dh=DHN_BOP(2.0)), may=[CAN_HK], hk=dict(NONG, va=[[2.0, 0.03]]))
shot('s42', dai=8.0, **NGOAI, nv=MA(dh=DHNd(bieucam_co=dict(angry=0.7, happy=0.3))), may=[cam('dh', goc=25, xa=0.8, fov=30)], hk=NONG, thoai=[noi('dhn', 'dh', 0.3, LOI('42', 'NGHĨ DHN')[0], nghi=True)])
shot('s43', dai=4.0, **NGOAI, nv=TANTU(14, 4.2, t3=dict(ma='dan-lang-1', hd=[dung([-0.2, 4.4], 140)], bieucam_co=dict(surprised=0.5))), may=[cam('t3', goc=-150, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tt3', 't3', 0.3, '43', 'TT3')])
shot('s44', dai=3.6, **NGOAI, nv=TANTU(14, 4.2, t4=dict(ma='hoang-y-de-tu', hd=[dung([0.9, 4.6], 200)], bieucam_co=dict(sad=0.4, surprised=0.5))), may=[cam('t4', goc=160, xa=0.75, fov=28)], hk=NONG, thoai=[vai('tt4', 't4', 0.3, '44', 'TT4')])
shot('s45', dai=3.0, **NGOAI, nv=TANTU(14, 4.2, t6=dict(ma='de-tu-vo-phong', hd=[dung([2.8, 5.0], 160), tt([2.8, 5.0], 160, t0=0.3, handR=[-0.2, 1.5, 0.5], fingR='palm')])), may=[cam('t6', goc=-160, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tt6', 't6', 0.2, '45', 'TT6')])
shot('s46', dai=5.0, **NGOAI, nv=TANTU(14, 4.2, t5=dict(ma='thanh-nien-ao-hoa', hd=[dung([2.2, 4.4], 200)], bieucam_co=dict(happy=0.6))), may=[cam('t5', goc=160, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tt5', 't5', 0.3, '46', 'TT5')])
shot('s46a', dai=2.6, **NGOAI, nv=TANTU(14, 4.2, t3=dict(ma='dan-lang-1', hd=[dung([-0.2, 4.4], 140), tt([-0.2, 4.4], 140, t0=0.3, head=[0.3, 0, 0]), dung([-0.2, 4.4], 140, t0=0.7)], bieucam_co=dict(happy=0.4))), may=[cam('t3', goc=-150, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tt3', 't3', 0.2, '46a', 'TT3')])
def RHN(**k):
    d = CHINH(rh=dict(ma='tran-hoan', hd=[dung([HH_V[0] - 0.4, HH_V[1]], 150)], bieucam_co=dict(angry=0.5)), rn=dict(ma='tran-nghien', hd=[dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 150)], bieucam_co=dict(angry=0.4))); d.update(k); return d
shot('s47', dai=5.0, **NGOAI, nv=RHN(rh=dict(ma='tran-hoan', hd=[dung([HH_V[0] - 0.4, HH_V[1]], 150), dung([HH_V[0] - 0.4, HH_V[1]], 100, t0=1.4, tu_huong=150, xoay=0.3), dung([HH_V[0] - 0.4, HH_V[1]], 150, t0=3.4, tu_huong=100, xoay=0.3)], bieucam=[[0, dict(angry=0.6)], [1.4, dict(sad=0.5)], [3.4, dict(relaxed=0.4)]]), rn=dict(ma='tran-nghien', hd=[dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 150), dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 210, t0=1.4, tu_huong=150, xoay=0.3), dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 150, t0=3.4, tu_huong=210, xoay=0.3)], bieucam=[[0, dict(angry=0.5)], [1.4, dict(sad=0.5)], [3.4, dict(relaxed=0.4)]])),
     may=[dict(t=0, vi=[HH_V[0] + 0.2, 1.6, HH_V[1] + 2.6], nhin=[HH_V[0], 1.45, HH_V[1]], fov=38)], hk=NONG)
VD_V = [HH_V[0] + 0.1, HH_V[1] + 1.4]
HHg = lambda: {f'h{i}': dict(ma=HH13(i), hd=[dung([round(HH_V[0] - 1.6 + (i % 5) * 0.7, 2), round(HH_V[1] + 2.2 + (i // 5) * 0.6, 2)], -30)], bieucam_co=dict(sad=0.6)) for i in range(12)}
shot('s48', dai=5.0, **NGOAI, hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[1.8, VD_V[0] + 0.1, 1.2, VD_V[1] - 0.2], [2.5, HH_V[0] - 0.35, 1.2, HH_V[1] + 0.3]], co=1.0, den=2.6)], nv=dict(RHN(), **HHg(), vd=dict(ma='nu-de-tu-hop-hoan', hd=[di([VD_V[0], VD_V[1] + 1.6], VD_V, 0, 1.4), tt(VD_V, -160, t0=1.6, handR=[-0.2, 1.2, 0.5], fingR='palm'), dung(VD_V, -160, t0=2.6)], bieucam_co=dict(sad=0.5))), may=[dict(t=0, vi=[HH_V[0] + 2.4, 1.6, HH_V[1] + 2.6], nhin=[HH_V[0], 1.2, HH_V[1] + 0.8], fov=48)], hk=dict(NONG, va=[[2.5, 0.03]]))
shot('s49', dai=4.6, **NGOAI, nv=dict(RHN(rh=dict(ma='tran-hoan', hd=[dung([HH_V[0] - 0.4, HH_V[1]], 20), tt([HH_V[0] - 0.4, HH_V[1]], 20, t0=0.3, handR=[0.0, 1.62, 0.12], fingR='cam'), dung([HH_V[0] - 0.4, HH_V[1]], 20, t0=2.2)], bieucam=[[0.4, dict(angry=0.3)], [1.8, dict(surprised=0.8, angry=0.5)]], nhin=[[2.0, 'nv:vd']])), vd=dict(ma='nu-de-tu-hop-hoan', hd=[dung(VD_V, -160)])), may=[cam('rh', goc=-20, xa=0.75, fov=28)], hk=NONG, thoai=[vai('tho', 'rh', 2.4, '49', 'TRH')])
S[-1]['nv']['rh']['cam'] = [['ngoc-gian', 'rightHand', dict(scale=1.0)]]
shot('s50', dai=4.0, **NGOAI, nv=dict(RHN(), **HHg(), vd=dict(ma='nu-de-tu-hop-hoan', hd=[dung(VD_V, -160, 'chap')], bieucam_co=dict(sad=0.5))), may=[cam('vd', goc=20, xa=0.75, fov=28)], hk=NONG, thoai=[vai('hh', 'vd', 0.3, '50', 'VD2')])
for k2, v in S[-1]['nv'].items():
    if k2.startswith('h') and k2 not in ('hh',): v['hd'].append(tt(v['hd'][0]['vi'], -30, t0=2.4, head=[0.3, 0, 0])); v['hd'].append(dung(v['hd'][0]['vi'], -30, t0=2.9))
shot('s51', dai=5.0, **NGOAI, hu=[dict(loai='hat-linh', tam=[HH_V[0] + 0.3, 1.2, HH_V[1] + 0.3], r=0.08, cao=0.3, n=30, mau='xam', tu=3.6)], nv=dict(RHN(rn=dict(ma='tran-nghien', hd=[dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 150), tt([HH_V[0] + 0.5, HH_V[1] - 0.2], 150, t0=0.6, handR=[-0.05, 1.25, 0.35], fingR='cam'), tt([HH_V[0] + 0.5, HH_V[1] - 0.2], 150, t0=3.4, handR=[-0.05, 1.2, 0.35], handL=[0.05, 1.2, 0.35], fingR='palm', fingL='palm'), dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 150, t0=4.2)], bieucam=[[0, dict(relaxed=0.3)], [3.0, dict(happy=0.4, angry=0.5)]])), vd=dict(ma='nu-de-tu-hop-hoan', hd=[dung(VD_V, -160)])),
     may=[cam('rn', goc=20, xa=0.8, fov=30)], hk=dict(NONG, va=[[3.6, 0.03]]))
shot('s52', dai=5.0, **NGOAI, nv=RHN(th=dict(ma='tan-hai', hd=[dung(TH_V, -110, 'sau'), tt(TH_V, -110, t0=3.0, head=[0.25, 0, 0]), dung(TH_V, -110, 'sau', t0=3.5)], nhin=[[0, 'nv:rh']]), rh=dict(ma='tran-hoan', hd=[dung([HH_V[0] - 0.4, HH_V[1]], 150), dung([HH_V[0] - 0.4, HH_V[1]], 70, t0=1.6, tu_huong=150, xoay=0.4)]), rn=dict(ma='tran-nghien', hd=[dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 150), dung([HH_V[0] + 0.5, HH_V[1] - 0.2], 70, t0=1.8, tu_huong=150, xoay=0.4)])),
     may=[dict(t=0, vi=[HH_V[0] - 1.0, 1.7, HH_V[1] + 3.0], nhin=[(HH_V[0] + TH_V[0]) / 2, 1.4, (HH_V[1] + TH_V[1]) / 2], fov=48)], hk=NONG)
shot('s53', dai=5.0, **NGOAI, nv=RHN(), may=[dict(t=0, vi=[HH_V[0] + 0.1, 1.6, HH_V[1] + 2.4], nhin=[HH_V[0], 1.45, HH_V[1]], fov=36)], hk=NONG, thoai=[dan(0.3, '53')])
# ĐOẠN F — BẤT AN
shot('s54', dai=5.0, **NGOAI, nv=MA(dh=DHNd(nhin=[[0, [HH_V[0], 1.5, HH_V[1]]], [1.6, [TH_V[0], 1.5, TH_V[1]]], [3.2, [HH_V[0], 1.5, HH_V[1]]]], bieucam_co=dict(angry=0.4, sad=0.3))), may=[cam('dh', goc=-25, xa=0.75, fov=28)], hk=NONG, thoai=[dan(0.3, '54')])
shot('s55', dai=4.0, **NGOAI, **BOP(2.2), nv=MA(dh=DHN_BOP(2.2)), may=[CAN_HK], hk=dict(NONG, va=[[2.2, 0.03]]))
shot('s56', dai=6.0, **NGOAI, hu=[dict(loai='la-bay', vi=[0, 1, 2], tu=0)], nv=DONG_DUC(), may=[dict(t=0, vi=[-6, 2.2, 7], nhin=[-2, 1.2, -1], fov=58, den=dict(vi=[6, 2.2, 7], nhin=[2, 1.2, -1]))], hk=NONG, am=dict(sfx=[['gio', 0, 0.4]]),
     thoai=[dan(0.3, '56')])
# ĐOẠN G — LÂM DỊCH TỚI
VS = [0, 6, 1.5]
VONG_TT = lambda tu=0.4: [dict(loai='phap-tran', vi=VS, co=round(0.8 + i * 0.6, 2), tu=tu + i * 0.2, mau='trang', dung=[0, 1], xoay=0.3) for i in range(4)] + [dict(loai='loe-diem', vi=VS, tu=tu, mau='trang', co=0.2)]
shot('s57', dai=4.0, **NGOAI, hu=VONG_TT(0.4), nv={}, may=[dict(t=0, vi=[0, 1.4, 8], nhin=[0, 5, 1.5], fov=60, den=dict(nhin=[0, 6.4, 1.5]))], cham=[[0.4, 3.0, 0.5]], hk=dict(loc='brightness(0.7) saturate(0.9)'), am=dict(sfx=[['huyen-ao', 0.4, 0.6]]))
LD_V = [0, 1.8]
BON = lambda t0=0: dict(ld=dict(ma='lam-dich-su-gia', hd=[bay([[t0, 0, 5.2, 1.5], [t0 + 2.4, LD_V[0], 0, LD_V[1]]]), dung(LD_V, 180, t0=t0 + 2.4)], bieucam_co=dict(happy=0.7)), pn=dict(ma='phac-nam-tu', hd=[bay([[t0, -1.2, 5.2, 1.0], [t0 + 2.6, -1.4, 0, 1.2]]), dung([-1.4, 1.2], 180, t0=t0 + 2.6)]), hm=dict(ma='dao-nhan-toc-trang', hd=[bay([[t0, 1.2, 5.2, 1.0], [t0 + 2.6, 1.4, 0, 1.2]]), dung([1.4, 1.2], 180, t0=t0 + 2.6)]), lg=dict(ma='lao-gay-thien-dao', hd=[bay([[t0, 0.4, 5.2, 0.6], [t0 + 2.8, 0.6, 0, 0.4]]), dung([0.6, 0.4], 180, t0=t0 + 2.8)]))
shot('s58', dai=4.0, **NGOAI, hu=[dict(h, tu=-1) for h in VONG_TT()], nv={k: dict(v, hd=[dung([VS[0] + dx, VS[2] + dz], 180, cao=5.2)]) for (k, v), (dx, dz) in zip(BON().items(), [(0, 0), (-0.9, -0.4), (0.9, -0.4), (0.3, -0.8)])}, may=[dict(t=0, vi=[0, 4.6, 7.5], nhin=[0, 5.8, 1.5], fov=50)], hk=NONG)
S[-1]['nv']['ld']['bieucam_co'] = dict(happy=0.8)
NA_KHOM = lambda t0=0.6: {f'a{i}': dict(ma=m, hd=[dung(v, 180 if v[0] < 0 else -170), bay([[t0, v[0], 0, v[1]], [t0 + 1.2, v[0], 2.4, v[1] + 0.6]], t0=t0), tt([v[0], v[1] + 0.6], 180, t0=t0 + 1.4, spine=[0.35, 0, 0], handR=[0.05, 1.25, 0.3], handL=[-0.05, 1.25, 0.3], fingR='om', fingL='om', cao=2.4)]) for i, (m, v) in enumerate([('tan-hai', TH_V), ('thuong-quan-van', TQV_V), ('tran-hoan', [HH_V[0] - 0.4, HH_V[1]]), ('tran-nghien', [HH_V[0] + 0.5, HH_V[1] - 0.2]), ('dang-hoa-nguyen', DHN_V), ('hac-y-nhan', [DHN_V[0] - 1.2, DHN_V[1] + 0.4]), ('lao-mat-den-vo-phong', [DHN_V[0] + 1.9, DHN_V[1] - 0.6])])}
shot('s59', dai=5.0, **NGOAI, hu=VONG_TT(-1), nv=dict(NA_KHOM(), ld=dict(ma='lam-dich-su-gia', hd=[dung([0, 1.5], 180, cao=5.2)], bieucam_co=dict(happy=0.8))), may=[dict(t=0, vi=[0, 3, 10], nhin=[0, 3.2, -1], fov=60, den=dict(vi=[0, 3.4, 12]))], hk=NONG, thoai=[dan(1.6, '59')])
shot('s60', dai=6.0, **NGOAI, nv=dict(ld=dict(ma='lam-dich-su-gia', hd=[dung(LD_V, 180), tt(LD_V, 180, t0=1.2, handR=[-0.2, 1.3, 0.5], handL=[0.2, 1.3, 0.5], fingR='palm', fingL='palm'), dung(LD_V, 180, t0=3.6)], bieucam_co=dict(happy=0.8))), may=[cam('ld', goc=-20, xa=0.8, fov=30)], hk=NONG, thoai=[noi('lds', 'ld', 0.3, LOI('60', 'LD')[0])])
shot('s61', dai=5.0, **NGOAI, nv=dict(BON(0), **{f'a{i}': dict(ma=m, hd=[dung(v, 180 if v[0] < 0 else -170)]) for i, (m, v) in enumerate([('tan-hai', [-2.6, 1.0]), ('thuong-quan-van', [-3.4, 1.4]), ('tran-hoan', [-4.2, 1.0]), ('dang-hoa-nguyen', [2.8, 1.0]), ('hac-y-nhan', [3.6, 1.4]), ('lao-mat-den-vo-phong', [4.4, 1.0])])}), may=[dict(t=0, vi=[0, 2.2, 8], nhin=[0, 1.6, 1], fov=58)], hk=NONG)
HMV = [1.4, 1.2]; THn = [2.0, 1.5]
shot('s62', dai=5.0, **NGOAI, nv=dict(hm=dict(ma='dao-nhan-toc-trang', hd=[dung(HMV, 180), tt(HMV, 180, t0=2.6, head=[0.25, 0, 0]), dung(HMV, 180, t0=3.1)], bieucam_co=dict(relaxed=0.5)), th=dict(ma='tan-hai', hd=[di([2.8, 1.0], THn, 0, 1.2), dung(THn, -150, t0=1.2)], bieucam_co=dict(angry=0.4))), may=[dict(t=0, vi=[1.6, 1.6, 3.8], nhin=[1.7, 1.45, 1.3], fov=38)], hk=NONG, chu=[dict(text='Hư Mi chân nhân', kieu='goc', tu=2.4, den=4.8)],
     thoai=[dan(0.4, '62')])
# ĐOẠN H — LẦN SÁNG 3: THI ÂM
NK_NGOI = [[-7.6 + i * 0.6, -6.0] for i in range(5)]
shot('s63', dai=5.0, **NGOAI, hu=TRAN_SANG(0.2) + [dict(loai='suong', vi=[TRAN[0], 0.2, TRAN[1] + 1.2], tu=1.0), dict(loai='suong-den', nv='r2', tu=1.2)], nv={f'r{i}': dict(ma='nhan-khoi', hd=[dict(hd='dung', vi=[200, 200], huong=180), dung([TRAN[0] - 1.2 + i * 0.6, TRAN[1] + 0.4], 180, t0=1.0 + i * 0.1), di([TRAN[0] - 1.2 + i * 0.6, TRAN[1] + 0.4], NK_NGOI[i], 2.2, 4.4), dict(hd='toa-thien', vi=NK_NGOI[i], huong=60, cao=0, t0=4.6)], bieucam_co=dict(angry=0.6)) for i in range(5)},
     may=[dict(t=0, vi=[-2.6, 1.8, -1.2], nhin=[-3, 1.0, -7], fov=54)], hk=NONG, am=dict(sfx=[['huyen-ao', 0.2, 0.4]]))
shot('s64', dai=3.6, **NGOAI, nv=TANTU(14, 4.2, t6=dict(ma='de-tu-vo-phong', hd=[dung([2.8, 5.0], 160)], bieucam_co=dict(surprised=0.5))), may=[cam('t6', goc=-160, xa=0.8, fov=30)], hk=NONG, thoai=[vai('tt6', 't6', 0.2, '64', 'TT6'), dan(None, '64')])
HM_LD = lambda **k: dict(dict(hm=dict(ma='dao-nhan-toc-trang', hd=[dung([-0.4, 1.6], 100)], nhin=[[0, 'nv:ld']], bieucam_co=dict(happy=0.4)), ld=dict(ma='lam-dich-su-gia', hd=[dung([0.6, 1.6], -80)], bieucam_co=dict(happy=0.6))), **k)
shot('s65', dai=6.0, **NGOAI, nv=HM_LD(), may=[dict(t=0, vi=[0.1, 1.6, 4.0], nhin=[0.1, 1.5, 1.6], fov=40)], hk=NONG, thoai=[noi('hmi', 'hm', 0.3, LOI('65', 'HM')[0]), noi('lds', 'ld', None, LOI('65', 'LD')[0])])
shot('s66', dai=5.0, **NGOAI, nv=HM_LD(lg=dict(ma='lao-gay-thien-dao', hd=[dung([1.6, 0.6], -120)], bieucam_co=dict(angry=0.3, sad=0.2))), may=[cam('lg', goc=-25, xa=0.8, fov=30)], hk=NONG, thoai=[noi('lgt', 'lg', 0.3, LOI('66', 'LGTD')[0]), noi('lds', 'ld', None, LOI('66', 'LD')[0])])
shot('s67', dai=6.0, **NGOAI, nv=HM_LD(ld=dict(ma='lam-dich-su-gia', hd=[dung([0.6, 1.6], -80), dung([0.6, 1.6], -150, t0=1.2, tu_huong=-80, xoay=0.4)], nhin=[[1.2, [NK_NGOI[2][0], 1.0, NK_NGOI[2][1]]]], bieucam_co=dict(happy=0.3, relaxed=0.3))), may=[dict(cam('ld', goc=20, xa=0.75, fov=28), den=dict(fov=26))], hk=NONG, thoai=[noi('lds', 'ld', 1.0, LOI('67', 'NGHĨ LD')[0], nghi=True)])
LMD_V = [3.0, 1.6]
shot('s68', dai=6.0, **NGOAI, nv=HM_LD(ld=dict(ma='lam-dich-su-gia', hd=[dung([0.6, 1.6], 70)], bieucam_co=dict(relaxed=0.5)), lm=dict(ma='lao-mat-den-vo-phong', hd=[dung(LMD_V, -110, 'om')], bieucam_co=dict(angry=0.2))), may=[dict(t=0, vi=[1.8, 1.6, 4.2], nhin=[1.8, 1.5, 1.6], fov=40)], hk=NONG, chu=[dict(text='Vô Phong Cốc', kieu='goc', tu=1.0, den=4.0)], thoai=[noi('lds', 'ld', 0.3, LOI('68', 'LD')[0])])
shot('s69', dai=4.0, **NGOAI, nv=dict(lm=dict(ma='lao-mat-den-vo-phong', hd=[dung(LMD_V, -110, 'om')], nhin=[[0, 'nv:ld'], [1.6, 'nv:dh'], [3.0, 'nv:ld']], khong_chop=True), ld=dict(ma='lam-dich-su-gia', hd=[dung([0.6, 1.6], 70)]), dh=DHNd(dung([4.4, 1.0], -150, 'sau'))), may=[cam('lm', goc=-25, xa=0.75, fov=28)], hk=NONG)
shot('s70', dai=5.0, **NGOAI, nv=dict(dh=DHNd(dung([4.4, 1.0], -150, 'sau'), khong_chop=True, bieucam_co=dict(angry=0.4))), may=[cam('dh', goc=20, xa=0.75, fov=28)], hk=NONG, thoai=[dan(0.3, '70')])
# ĐOẠN I — LẦN SÁNG 4
shot('s71', dai=4.0, **NGOAI, hu=TRAN_SANG(0.4), nv={}, may=[dict(t=0, vi=[0, 1.6, -2], nhin=[0, 0.8, -8], fov=54)], hk=NONG, am=dict(sfx=[['huyen-ao', 0.4, 0.5]]))
shot('s72', dai=6.0, **NGOAI, hu=TRAN_SANG(-1, manh=0.5), nv=dict(dh=DHNd(dung([4.4, 1.0], -150, 'sau'), tt([4.4, 1.0], -150, t0=2.0, spine=[0.15, 0, 0]), nhin=[[0, [TRAN[0], 1.2, TRAN[1]]]], khong_chop=True, bieucam=[[0, dict(angry=0.5)], [1.4, dict(happy=0.5, angry=0.6, blink=0.5)]], mau=[1.0, 0.92, 0.9])),
     may=[dict(t=0, vi=dict(nv='dh', bo='dau', goc=-15, xa=0.5, cao=-0.03), nhin=dict(nv='dh', bo='dau', lech=[0, 0.02, 0]), fov=26, den=dict(fov=20))], hk=dict(NONG, fade_ra=0.4), chu=[dict(text='Tập sau: Thiên Huyễn Biến', kieu='giua', tu=4.6, den=6.0)], am=dict(sfx=[['tim', 0.6, 0.6], ['tim', 1.6, 0.6], ['tim', 2.6, 0.7], ['tim', 3.4, 0.8]], nhac='im'),
     thoai=[dan(0.3, '72')])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-57', tieu_de='Tiên Nghịch — Tập 57: Cốc mở', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
