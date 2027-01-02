# Sinh shot Tập 34 "Gặp lại cố nhân" (Chương 75 – giữa 76) theo kich-ban/tap-34.md. Chạy: python shot/tap-34/_viet.py
# Bối cảnh: 'quan-dao' trai=True đêm (tiếp Tập 33: lửa tâm (0,·,9); vòng ngồi r=1.6: LT 200°, VTS 240°, LLN 300°, DS 340°, VL 20°) · CÂY LỚN (TH28 nấp) ở phải-sau VL: (7.5,·,14)
# Hắc y bò lên khắp vòng ngoài (r≈7); Tống Hành bước ra từ TRÁI (−x); Bạch Triển giáng từ trên-phải.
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
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
def lt(at, text, **k): return noi('lt', 'lt', at, text, **k)
def ds(at, text, **k): return noi('ds', 'ds', at, text, **k)
def lln(at, text, **k): return noi('lln', 'lln', at, text, **k)
def vts(at, text, **k): return noi('vts', 'vts', at, text, **k)
def th(at, text, **k): return noi('th', 'th', at, text, **k)
def hz(at, text, nv='hz', **k): return noi('th28', nv, at, text, **k)
def bt(at, text, **k): return noi('bt', 'bt', at, text, **k)
VL4, LT, DS, LLN, VTS, TS, TH, HYN, HZ, BT = 'vuong-lam-24t-toc-dai', 'lieu-tam', 'duong-sam', 'luu-lao-ngu', 'vuong-tien-sinh', 'tieu-su', 'tong-hanh', 'hac-y-nhan', 'truong-ho-28t', 'bach-trien'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
def M(b, **kw):
    r = dict(b); r.update(kw); return r
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
TRAI = lambda gio='dem': dict(boicanh='quan-dao', gio=gio, bc=dict(trai=True))
C = [0, 9]
def S_(a, r=1.6): return [round(C[0] + math.cos(math.radians(a)) * r, 2), 0.32, round(C[1] + math.sin(math.radians(a)) * r, 2)]
def P_(a, r=1.6): return [round(C[0] + math.cos(math.radians(a)) * r, 2), round(C[1] + math.sin(math.radians(a)) * r, 2)]
def H_(a): return round(math.degrees(math.atan2(-math.cos(math.radians(a)), -math.sin(math.radians(a)))))
A_LT, A_VTS, A_LLN, A_DS, A_VL = 200, 240, 300, 340, 20
LUA = [dict(loai='vat', ten='lo-suoi', vi=[0, 0, 9], co=1.0)]
GHE = [dict(loai='ghe', vi=[S_(a)[0], 0, S_(a)[2]], cao=0.32) for a in (A_LT, A_VTS, A_LLN, A_DS, A_VL)]
# đứng dậy quanh lửa (sau s09): đứng ngay trước ghế, mặt hướng lửa
D_ = lambda a: P_(a, 2.0)
DUNG_VONG = lambda: {nm: dict(ma=ma, hd=[dung(D_(a), H_(a), 'buong')]) for nm, ma, a in [('lt', LT, A_LT), ('vts', VTS, A_VTS), ('lln', LLN, A_LLN), ('ds', DS, A_DS)]}
NGOI_VONG = lambda: {nm: dict(ma=ma, hd=[ngoi(S_(a), H_(a), 'dui')]) for nm, ma, a in [('lt', LT, A_LT), ('vts', VTS, A_VTS), ('lln', LLN, A_LLN), ('ds', DS, A_DS)]}
VLd = lambda *hd, **k: dict(dict(ma=VL4, hd=list(hd) or [dung(D_(A_VL), H_(A_VL))], cam=CHAU_CO), **k)
VLn = lambda **k: dict(dict(ma=VL4, hd=[ngoi(S_(A_VL), H_(A_VL), 'dui')], cam=CHAU_CO), **k)
TIEU = [dict(ma=TS, hd=[dung(P_(a, 3.6), H_(a), 'buong')]) for a in (110, 150, 60, 250, 280)]
def TS_(**k): return {f's{i}': dict(d, **k) for i, d in enumerate(TIEU)}
HYN_V = [P_(a, 7.2) for a in range(0, 360, 24)]
def HYN_(quy=False, t_len=None, **k):
    d = {}
    for i, p in enumerate(HYN_V):
        hd = [dict(hd='quy', vi=p, huong=H_(i * 24))] if quy else [dung(p, H_(i * 24))]
        if t_len is not None: hd = [dict(hd='quy', vi=p, huong=H_(i * 24), cao=-0.9), dict(hd='quy', vi=p, huong=H_(i * 24), cao=-0.45, t0=t_len + (i % 5) * 0.2), dung(p, H_(i * 24), t0=t_len + 0.8 + (i % 5) * 0.2)]
        d[f'h{i}'] = dict(dict(ma=HYN, hd=hd), **k)
    return d
TH_V = [-4.6, 8.6]
THd = lambda *hd, **k: dict(dict(ma=TH, hd=list(hd) or [dung(TH_V, 90)], bieucam_co=dict(happy=0.4, angry=0.4)), **k)
CAY = [7.5, 14.0]
HZ_CAY = lambda **k: dict(dict(ma=HZ, hd=[ngoi([CAY[0], 3.2, CAY[1]], -140, 'dui')], bieucam_co=dict(angry=0.4)), **k)
HZ_V = [4.2, 10.6]
BT_V = [4.6, 12.4]
MAY_LUA = [dict(t=0, vi=[0.4, 1.9, 13.4], nhin=[0, 0.7, 8.4], fov=46)]
MAY_RONG = [dict(t=0, vi=[10, 6, 22], nhin=[0, 0.8, 9], fov=54)]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **TRAI(), hu=LUA, nv=dict(**{k: v for k, v in NGOI_VONG().items() if k != 'vts'}, vts=dict(ma=VTS, hd=[tt(D_(A_VTS), 40, spine=[0.45, 0.3, 0], head=[0.3, 0, 0])], bieucam_co=dict(aa=1, sad=0.6)), vl=VLn()), may=MAY_LUA,
     hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương tiên sinh xem tướng — thấy ai trong đoàn tiêu cũng mang sắc huyết quang. Nhìn tới Vương Lâm, ông phun ra một ngụm máu.')])
shot('s02', dai=2.6, **TRAI(), may=[dict(t=0, vi=[0, 1.5, 16], nhin=[0, 1.5, 9], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 34: Gặp lại cố nhân', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — NHÌN KHÔNG THẤU
VTS_D = D_(A_VTS)
VONG_DUNG = lambda **k: M(dict(DUNG_VONG(), vl=VLd()), **k)
shot('s03', dai=4.0, **TRAI(), hu=LUA, nv=dict(VONG_DUNG(), lt=dict(ma=LT, hd=[tt(D_(A_LT), H_(A_LT), handL=[0.1, 1.05, 0.3], handR=[-0.1, 1.05, 0.3], fingL='palm', fingR='palm'), di(D_(A_LT), P_(230, 2.2), 1.4, 2.4)], nhin=[[0, 'nv:vts']], bieucam_co=dict(angry=0.3, sad=0.3))),
     may=[cam('lt', goc=-25, xa=1.0, fov=30)], thoai=[lt(0.4, 'Tiên sinh — tiểu huynh đệ làm sao? Có phải bị chúng ta liên luỵ, cũng có huyết quang?')])
shot('s04', dai=2.6, **TRAI(), hu=LUA, nv=VONG_DUNG(vl=VLd(nhin=[[0, 'nv:vts']], khong_chop=True, bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-25, xa=0.7, fov=28)])
shot('s05', dai=6.0, **TRAI(), hu=LUA + [dict(loai='loe-diem', vi=[D_(A_VL)[0], 1.2, D_(A_VL)[1]], tu=0.3, mau='do', co=0.08)], nv=VONG_DUNG(), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)],
     thoai=[tdn(0.3, 'Tiểu oa nhi này có chút ý tứ — thuật xem tướng cũng có vài thủ đoạn. Với phàm nhân là huyền diệu; với bọn tu tiên chúng ta thì múa rìu qua mắt thợ. Lão phu vừa truyền cho nó ký ức giết người diệt môn năm xưa một lượt — hắc hắc, thế là nó chịu không nổi.')])
shot('s06', dai=5.0, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='nui-den', duong=[[0, 0, 4, -30, 14], [5, 0, 4.5, -30, 14]], lua=-5), dict(loai='suong-mau', diem=[[0.2, -3, 1.2, -6], [0.8, 3, 1.4, -8], [1.5, 0, 1.0, -5]], den=5), dict(loai='vet-sang', a=[-20, 6, -20], b=[20, 12, -30], tu=0.4, mau='do'), dict(loai='vet-sang', a=[18, 4, -15], b=[-22, 14, -30], tu=1.6, mau='tim')],
     nv={f'x{i}': dict(ma=HYN, mau=[0.1, 0.05, 0.05], hd=[dict(hd='nga', vi=[-4 + i * 2, -4 - i], huong=i * 60, day=99)]) for i in range(5)}, cham=[[0, 5, 0.6]], may=[dict(t=0, vi=[0, 3, 6], nhin=[0, 2, -10], fov=60)], hk=dict(loc='sepia(0.6) saturate(1.8) hue-rotate(-20deg) brightness(0.7)', fade_vao=0.2, fade_ra=0.2))
shot('s06b', dai=2.0, **TRAI(), hu=LUA, nv=VONG_DUNG(vts=dict(ma=VTS, hd=[dung(VTS_D, H_(A_VTS))], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.8))), may=[cam('vts', goc=-15, xa=0.6, fov=26)], hk=dict(loc='brightness(0.85)'))
shot('s07', dai=6.0, **TRAI(), hu=LUA, nv=VONG_DUNG(vts=dict(ma=VTS, hd=[dung(VTS_D, 60), tt(VTS_D, 60, t0=2.6, spine=[0.5, 0, 0], tay='om-quyen'), dung(VTS_D, 60, t0=3.4), tt(VTS_D, 60, t0=4.0, spine=[0.5, 0, 0], tay='om-quyen')], nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.8, surprised=0.4))),
     may=[cam('vts', goc=25, xa=1.2, fov=32)], thoai=[vts(0.3, 'Không liên quan tiểu… huynh đệ! Tiền đồ tiểu huynh đệ không thể đo lường — tướng thuật của Vương mỗ học chưa tinh… nhìn không thấu… nhìn không thấu.', to=0.9)])
shot('s08', dai=5.0, **TRAI(), hu=LUA, nv=VONG_DUNG(vts=dict(ma=VTS, hd=[dung(VTS_D, 60)], bieucam_co=dict(sad=0.7))), may=[cam('vts', goc=-20, xa=0.75, fov=28)],
     thoai=[dan(0.3, 'Từ nhỏ học tướng thuật gia truyền, ông kiến thức rộng — biết trên đời có tiên nhân; biết nhiều chuyện một khi dính vào, e là có hoạ sát thân.')])
# ĐOẠN C — CƯỚP TỚI
shot('s09', dai=2.4, **TRAI(), hu=LUA, nv=dict(VONG_DUNG(), **TS_()), may=MAY_RONG, am=dict(sfx=[['cuoi-xa', 0, 0.2], ['gam', 1.0, 0.3]]))
DAU = [dict(loai='vat-bay', ten='hon-da', duong=[[0.4, -14, 6, 18], [1.6, 0.6, 0.15, 8.2], [2.2, 0.9, 0.12, 8.0]], co=0.5, xoay=3)]
shot('s10', dai=3.6, **TRAI(), hu=LUA + DAU, nv=dict(VONG_DUNG(), **TS_()), cham=[[0.4, 2.4, 0.5]], may=[dict(t=0, vi=[3.8, 1.4, 12.6], nhin=[0.4, 0.6, 8.4], fov=48)], hk=dict(va=[[1.6, 0.2]]), am=dict(sfx=[['go', 1.6, 0.6]]))
shot('s11', dai=2.6, **TRAI(), hu=LUA + [dict(loai='vat', ten='hon-da', vi=[0.9, 0.12, 8.0], co=0.5)], nv=VONG_DUNG(lt=dict(ma=LT, hd=[dung(D_(A_LT), H_(A_LT))], nhin=[[0, [0.9, 0.1, 8.0]]], bieucam=[[0.3, dict(surprised=0.7, angry=0.5)]])), may=[cam('lt', goc=20, xa=1.0, fov=30)])
shot('s12', dai=3.6, **TRAI(), hu=LUA, nv=dict(ds=dict(ma=DS, hd=[dict(hd='quy', vi=[1.1, 8.3], huong=-120, p=dict(handL=[0.15, 0.75, 0.35], handR=[-0.15, 0.75, 0.35], fingL='om', fingR='om', head=[0.35, 0, 0]))], khong_chop=True, bieucam_co=dict(sad=1, angry=0.8))),
     may=[cam('ds', goc=-20, xa=0.8, fov=28)], thoai=[ds(0.6, 'Nhị Cẩu — anh thề báo thù cho em!', to=1.15)])
KIEM_S = [['kiem-bac', 'rightHand', dict(pos=[0, 0, 0.05])]]
shot('s13', dai=2.6, **TRAI(), hu=LUA, nv={**{k: dict(v, cam=KIEM_S, hd=[tt(v['hd'][0]['vi'], v['hd'][0]['huong'] + 180, handR=[-0.2, 1.15, 0.35], fingR='cam')]) for k, v in TS_().items()}, **VONG_DUNG()}, may=MAY_RONG, am=dict(sfx=[['keng', 0.3, 0.4], ['keng', 0.5, 0.3]]))
shot('s14', dai=3.0, **TRAI(), hu=LUA, nv=VONG_DUNG(lln=dict(ma=LLN, hd=[dung(D_(A_LLN), 180), tt(D_(A_LLN), 180, t0=0.3, handR=[-0.2, 1.2, 0.4], fingR='fist')], bieucam_co=dict(angry=0.9))), may=[cam('lln', goc=-20, xa=1.0, fov=30)], thoai=[lln(0.3, 'Đường nào hảo hán tới đây — không hiểu quy củ quá rồi!', to=1.2)])
shot('s15', dai=4.6, **TRAI(), hu=LUA + [dict(loai='bui-no', vi=[p[0], 0, p[1]], tu=0.8 + (i % 5) * 0.2, co=0.6) for i, p in enumerate(HYN_V[::2])], nv=dict(VONG_DUNG(), **TS_(), **HYN_(t_len=0.8)), cham=[[0.8, 3.8, 0.5]], may=[dict(t=0, vi=[12, 3.5, 20], nhin=[0, 0.6, 9], fov=56)],
     am=dict(sfx=[['cuoi-xa', 0.4, 0.5], ['go', 1.0, 0.3, 3.0]]))
shot('s16', dai=5.0, **TRAI(), hu=LUA, nv=dict(VONG_DUNG(), th=THd(di([-7.6, 8.8], TH_V, 0, 2.0), dung(TH_V, 90, t0=2.0)), **HYN_()), may=[cam('th', goc=-25, xa=1.2, fov=32)],
     thoai=[th(1.6, 'Khai Sơn chưởng Liễu Tam — giao đồ ra, chúng ta đi ngay. Bằng không — nơi này không chừa một ai.')])
shot('s17', dai=3.6, **TRAI(), hu=LUA, nv=dict(VONG_DUNG(lt=dict(ma=LT, hd=[dung(D_(A_LT), -100)], bieucam_co=dict(angry=0.7))), th=THd()), may=[cam('lt', goc=20, xa=0.7, fov=26)], chu=[dict(text='Tống Hành — "Kền kền"', kieu='goc', tu=1.0, den=3.4)],
     thoai=[lt(0.3, 'Ta tưởng ai — hoá ra là ngươi, Kền kền Tống Hành.')])
shot('s18', dai=6.0, **TRAI(), hu=LUA, nv=dict(VONG_DUNG(), th=THd(bieucam_co=dict(happy=0.6, angry=0.3))), may=[cam('th', goc=20, xa=1.0, fov=30)],
     thoai=[th(0.3, 'Họ Liễu — trước mặt chân nhân không nói lời giả. Uy Vũ tiêu cục các ngươi lần này ngoài mặt giao hàng đỏ — ngấm ngầm mang về một củ nhân sâm năm trăm năm. Giao ra thì bình an — đừng vì chút vật ngoài thân mà liên luỵ tất cả vùi thây nơi này.')])
shot('s19', dai=4.6, **TRAI(), hu=LUA, nv=VONG_DUNG(lt=dict(ma=LT, hd=[dung(D_(A_LT), -100)], nhin=[[0, [-0.4, 1, 7.6]], [2.6, 'nv:vl']], bieucam=[[2.6, dict(angry=0.6, happy=0.2)]])), may=[cam('lt', goc=-20, xa=0.7, fov=26)],
     thoai=[noi('lt', 'lt', 0.3, 'Sao lão kền kền này biết ta giấu nhân sâm? Trong đoàn ắt có gian tế…', nghi=True)])
shot('s20', dai=2.6, **TRAI(), hu=LUA, nv=VONG_DUNG(lt=dict(ma=LT, hd=[dung(D_(A_LT), -100)], nhin=[[0, 'nv:lln']]), lln=dict(ma=LLN, hd=[dung(D_(A_LLN), 180)], nhin=[[0.6, 'nv:lt']], bieucam=[[1.0, dict(angry=0.4)]])), may=[dict(t=0, vi=[0.2, 1.7, 5.4], nhin=[-0.4, 1.5, 8.2], fov=44)])
shot('s21', dai=4.6, **TRAI(), hu=LUA, nv=dict(VONG_DUNG(lt=dict(ma=LT, hd=[di(D_(A_LT), [-2.8, 8.6], 0, 1.2), tt([-2.8, 8.6], -90, t0=1.2, handR=[-0.2, 1.0, 0.2], fingR='fist')], bieucam_co=dict(angry=0.6))), th=THd()), may=[cam('lt', goc=-30, xa=1.2, fov=32)],
     thoai=[lt(1.0, 'Đừng nói lão phu không có thứ nhân sâm gì đó — mà dù có, với võ công của ngươi, cướp nổi từ tay ta chăng?')])
LT_T = [-2.8, 8.6]
VONG2 = lambda **k: M(dict(DUNG_VONG(), lt=dict(ma=LT, hd=[dung(LT_T, -90)]), vl=VLd()), **k)
SAU_VL = [D_(A_VL)[0] + 0.6, D_(A_VL)[1] + 0.9]
shot('s22', dai=3.0, **TRAI(), hu=LUA, nv=VONG2(lln=dict(ma=LLN, hd=[di(D_(A_LLN), SAU_VL, 0, 2.2)], bieucam_co=dict(angry=0.3)), vl=VLd(bieucam=[[2.2, dict(angry=0.3)]])), may=[dict(t=0, vi=[3.6, 1.6, 6.0], nhin=[1.5, 1.3, 9.6], fov=44)])
shot('s23', dai=3.6, **TRAI(), hu=LUA, nv=VONG2(lln=dict(ma=LLN, hd=[dung(SAU_VL, -150)], bieucam=[[1.6, dict(surprised=0.5)]]), vts=dict(ma=VTS, hd=[di(VTS_D, [SAU_VL[0] - 0.5, SAU_VL[1] - 0.6], 0, 1.0), tt([SAU_VL[0] - 0.5, SAU_VL[1] - 0.6], 40, t0=1.0, handR=[-0.3, 1.2, 0.4], fingR='palm')], bieucam_co=dict(angry=0.7))),
     may=[cam('vts', goc=-25, xa=1.2, fov=32)], thoai=[vts(1.0, 'Ngươi làm gì? Tiểu huynh đệ không phải gian tế!', to=1.15)])
VTS_C = [SAU_VL[0] - 0.5, SAU_VL[1] - 0.6]
VONG3 = lambda **k: M(dict(VONG2(), lln=dict(ma=LLN, hd=[dung(SAU_VL, -150)]), vts=dict(ma=VTS, hd=[dung(VTS_C, 40)])), **k)
shot('s24', dai=4.6, **TRAI(), hu=LUA, nv=dict(VONG3(), th=THd(dict(hd='cuoi-lon', vi=TH_V, huong=90), dung(TH_V, 90, t0=2.0)), **HYN_()), may=[cam('th', goc=-20, xa=1.0, fov=30)],
     thoai=[th(0.4, 'Họ Liễu — ta đánh không lại ngươi thật. Nhưng hôm nay — đại đương gia của chúng ta đích thân ra tay. Ngươi chết chắc!')])
shot('s25', dai=4.0, **TRAI(), hu=LUA, nv=dict(VONG3(), th=THd(di(TH_V, [-5.6, 8.6], 0, 0.8), dict(hd='quy', vi=[-5.6, 8.6], huong=60, t0=0.9, p=dict(spine=[0.9, 0, 0], head=[0.2, 0, 0]))), **HYN_(quy=True)),
     may=[dict(t=0, vi=[-1.8, 2.6, 15], nhin=[-3, 0.6, 9], fov=56)], thoai=[noi('th', 'th', 1.2, 'Cung nghênh đại đương gia giá lâm!', to=1.2)], am=dict(nen=[['dam-dong', 0.3]]))
# ĐOẠN D — CẦU LỬA
VONG_S = lambda **k: M(dict(VONG3(), th=THd(dict(hd='quy', vi=[-5.6, 8.6], huong=60)), **HYN_(quy=True)), **k)
shot('s26', dai=3.0, **TRAI(), hu=LUA, nv=VONG_S(), may=MAY_RONG, thoai=[hz(0.3, 'Giao nhân sâm — không thì, chết!', nv=None, to=1.1)])
HV = P_(140, 3.6)
shot('s27', dai=3.6, **TRAI(), hu=LUA + [dict(loai='hoa-cau', vi=[CAY[0], 3.6, CAY[1]], tu=0.2, den=1.0, nem=[0.4, HV[0], 1.2, HV[1]], co=1.4), dict(loai='suong-den', nv='s1', tu=1.0, an=1.4), dict(loai='loe-diem', vi=[HV[0], 1.2, HV[1]], tu=0.9, mau='vang2', co=1.5)],
     nv=dict(VONG_S(), s1=dict(ma=TS, hd=[tt(HV, H_(140), handR=[-0.2, 1.15, 0.35], fingR='cam')], cam=KIEM_S)), cham=[[0.4, 2.6, 0.5]], may=[dict(t=0, vi=[0.8, 1.7, 7.8], nhin=[HV[0], 1.5, HV[1]], fov=50)], hk=dict(va=[[0.9, 0.25]], loe=[[0.9, 0.3]]), am=dict(sfx=[['lua', 0.9, 0.8]]))
THAN = [dict(loai='suong-den', nv='s1', tu=-5, an=-4)]
shot('s28', dai=3.0, **TRAI(), hu=LUA + THAN + [dict(loai='vat', ten='kiem-bac', vi=[P_(110, 3.6)[0], 0.03, P_(110, 3.6)[1]], rot=[0, 0.6, 1.57])], nv=dict(VONG_S(), s1=dict(ma=TS, hd=[dung(HV, H_(140))]), s0=dict(ma=TS, hd=[tt(P_(110, 3.6), H_(110), handR=[-0.2, 0.9, 0.2], fingR='relax')], bieucam_co=dict(surprised=1))),
     may=MAY_RONG, am=dict(sfx=[['keng', 0.6, 0.5]]))
shot('s29', dai=3.6, **TRAI(), hu=LUA + THAN + [dict(loai='khoi', vi=[HV[0], 0.4, HV[1]], cao=1.4, n=12, co=0.12, a=0.35)], nv=dict(VONG_S(ds=dict(ma=DS, hd=[dung(D_(A_DS), -120)], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.6))), s1=dict(ma=TS, hd=[dung(HV, H_(140))])),
     may=[cam('ds', goc=-25, xa=0.8, fov=28)], thoai=[ds(0.4, 'Đây… đây là ám khí gì?', to=1.1)])
shot('s30', dai=2.6, **TRAI(), hu=LUA + THAN, nv=dict(VONG_S(lt=dict(ma=LT, hd=[dung(LT_T, 130), di(LT_T, [-3.6, 8.2], 0.4, 1.4)], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.5))), s1=dict(ma=TS, hd=[dung(HV, H_(140))])), may=[cam('lt', goc=20, xa=1.0, fov=30)])
shot('s31', dai=5.0, **TRAI(), hu=LUA, nv=VONG_S(lln=dict(ma=LLN, hd=[dung(SAU_VL, 160)], khong_chop=True, bieucam_co=dict(surprised=0.9, sad=0.7))), may=[cam('lln', goc=-20, xa=0.7, fov=26)],
     thoai=[lln(0.3, 'Tiên… tiên nhân pháp thuật?', to=0.9), dan(None, 'Hồi nhỏ, Lưu Lão Ngũ từng dự khảo hạch của môn phái tu tiên; bị loại, mới bước vào giang hồ. Ký ức ấy ám ảnh y rất sâu.')])
shot('s31b', dai=1.2, boicanh='bai-khao-hach', gio='sang', nv=dict(b=dict(ma='dan-lang-3', co=0.6, mau=[0.4, 0.35, 0.3], hd=[dung([0, 0], 180)], bieucam_co=dict(sad=1))), may=[dict(t=0, vi=[0, 1.0, -2.2], nhin=[0, 0.8, 0], fov=40)], hk=VA())
shot('s32', dai=3.6, **TRAI(), hu=LUA, nv=VONG_S(th=THd(dict(hd='quy', vi=[-5.6, 8.6], huong=60), dung([-5.6, 8.6], 80, t0=0.3), bieucam_co=dict(happy=0.8))), may=[cam('th', goc=-20, xa=1.0, fov=30)],
     thoai=[th(0.5, 'Không sai! Đại đương gia của chúng ta — chính là tiên nhân! Các ngươi còn không mau dâng nhân sâm lên?')])
TH_D = [-5.6, 8.6]
VONG_T = lambda **k: M(dict(VONG3(), th=THd(dung(TH_D, 80)), **HYN_()), **k)
shot('s33', dai=4.0, **TRAI(), hu=LUA, nv=dict(VONG_T(), **TS_(nhin=[[0, 'nv:lt']], bieucam_co=dict(sad=0.8, surprised=0.3))), may=[dict(t=0, vi=[-6, 2.2, 14], nhin=[0, 1.2, 9], fov=52)],
     thoai=[dan(0.3, 'Nếu là phàm nhân, họ còn dám liều. Nhưng đối phương là tiên nhân — trong khoảnh khắc ấy, đám hán tử này mất hết ý chí.')])
BA_CAU = [dict(loai='hoa-cau', vi=[-1.5 + i * 1.5, 3.2 + (i % 2) * 0.4, 5.8], tu=0.4 + i * 0.3, co=1.3) for i in range(3)]
shot('s34', dai=3.6, **TRAI(), hu=LUA + BA_CAU, nv=VONG_T(lt=dict(ma=LT, hd=[dung(LT_T, -60)], nhin=[[0.6, [0, 3.4, 5.8]]], bieucam_co=dict(sad=0.7, surprised=0.5))), may=[dict(t=0, vi=[0.5, 1.6, 12.8], nhin=[0, 2.4, 7], fov=50)], hk=dict(loc='brightness(1.05)'))
# ĐOẠN E — CÂY LỚN
BA_CAU_L = [dict(c, tu=-5) for c in BA_CAU]
shot('s35', dai=3.6, **TRAI(), hu=LUA + BA_CAU_L, nv=VONG_T(vl=VLd(tt(D_(A_VL), H_(A_VL), handR=[-0.05, 1.42, 0.12], fingR='cam'), nhin=[[0, [0, 3.4, 5.8]]], bieucam_co=dict(happy=0.3))), may=[cam(goc=-25, xa=0.7, fov=28)],
     thoai=[noi('vl4', 'vl', 0.5, 'Xem uy lực cầu lửa này — người thi pháp không quá tầng ba.', nghi=True)])
shot('s36', dai=3.6, **TRAI(), hu=BA_CAU_L + [dict(loai='than-thuc', vi=[CAY[0], 3.2, CAY[1]], r=3, tu=0.4), dict(loai='hao-quang', nv='hz', tu=1.2, mau='xam')], nv=dict(hz=HZ_CAY()), may=[dict(t=0, vi=[4.6, 2.0, 11], nhin=[CAY[0], 3.4, CAY[1]], fov=36)])
shot('s37', dai=5.0, **TRAI(), hu=BA_CAU_L, nv=dict(hz=HZ_CAY(khong_chop=True)), may=[cam('hz', goc=-20, xa=0.6, fov=26)], 
     thoai=[noi('vl4', None, 0.6, 'Ồ? Tầng hai đỉnh, sắp lên tầng ba… sao càng nhìn càng quen.', nghi=True)])
shot('s38', dai=4.6, **TRAI(), hu=LUA + BA_CAU_L, nv=VONG_T(vts=dict(ma=VTS, hd=[dung(VTS_C, -160)], nhin=[[0, 'nv:lt']], bieucam_co=dict(sad=0.8))), may=[cam('vts', goc=25, xa=1.0, fov=30)],
     thoai=[vts(0.3, 'Lão Liễu — giao ra đi. Chủ nhà có biết cũng không trách chúng ta. Đối phương là tiên nhân — phàm nhân chúng ta sao chống nổi.')])
HOP_DAT = [-3.0, 0.05, 8.2]
shot('s39', dai=3.6, **TRAI(), hu=LUA + BA_CAU_L + [dict(loai='vat-bay', ten='hop-ngoc', duong=[[2.0, -2.75, 1.05, 8.5], [2.8, HOP_DAT[0], HOP_DAT[1], HOP_DAT[2]], [3.6, HOP_DAT[0], HOP_DAT[1], HOP_DAT[2]]], co=1.4)],
     nv=VONG_T(lt=dict(ma=LT, hd=[tt(LT_T, -100, handR=[-0.05, 1.2, 0.2], fingR='cam'), tt(LT_T, -100, t0=1.0, handR=[-0.1, 1.05, 0.35], fingR='cam'), tt(LT_T, -100, t0=2.0, spine=[0.7, 0, 0], handR=[-0.15, 0.5, 0.45], fingR='relax')], bieucam_co=dict(sad=0.8))),
     may=[cam('lt', bo='nguc', goc=-35, xa=1.4, fov=34)])
VL_TAY = [D_(A_VL)[0] - 0.1, 1.1, D_(A_VL)[1] - 0.35]
HOP_BAY = [dict(loai='vat-bay', ten='hop-ngoc', duong=[[0.4, HOP_DAT[0], HOP_DAT[1], HOP_DAT[2]], [0.9, -1.0, 1.8, 7.0], [1.8, 1.2, 1.6, 8.0], [2.6, VL_TAY[0], VL_TAY[1], VL_TAY[2]], [3.6, VL_TAY[0], VL_TAY[1], VL_TAY[2]]], co=1.4, xoay=1)]
shot('s40', dai=3.6, **TRAI(), hu=LUA + BA_CAU_L + HOP_BAY, nv=VONG_T(vl=VLd(dung(D_(A_VL), H_(A_VL)), tt(D_(A_VL), H_(A_VL), t0=2.2, handR=[-0.1, 1.05, 0.35], fingR='cam'))), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[-1.5, 2.2, 14.5], nhin=[-0.4, 1.2, 8.6], fov=50)], hk=dict(va=[[0.4, 0.15]]))
HOP_TAY = [['hop-ngoc', 'rightHand', dict(pos=[0, 0.02, 0.05], scale=1.4)]]
VONG4 = lambda **k: M(dict(VONG_T(), vl=VLd(tt(D_(A_VL), H_(A_VL), handR=[-0.1, 1.05, 0.35], fingR='cam'), cam=CHAU_CO + HOP_TAY)), **k)
# ĐOẠN F — CỐ NHÂN
shot('s41', dai=3.0, **TRAI(), hu=LUA + BA_CAU_L, nv=VONG4(lt=dict(ma=LT, hd=[dung(LT_T, -60), dung(LT_T, 50, t0=0.2, tu_huong=-60, xoay=0.3)], khong_chop=True, bieucam_co=dict(angry=1.0))), may=[cam('lt', goc=-20, xa=0.7, fov=26)], thoai=[lt(0.5, 'Ngươi quả nhiên là gian tế!', to=1.15)])
shot('s42', dai=3.6, **TRAI(), hu=LUA + BA_CAU_L, nv=VONG4(ds=dict(ma=DS, hd=[dung(D_(A_DS), -140), tt(D_(A_DS), -140, t0=0.4, handR=[-0.2, 0.95, 0.1], fingR='fist')], bieucam_co=dict(angry=0.9)), lln=dict(ma=LLN, hd=[dung(SAU_VL, -150)], khong_chop=True, bieucam_co=dict(surprised=0.9)), vts=dict(ma=VTS, hd=[dung(VTS_C, 40)], bieucam=[[2.0, dict(sad=0.6, blink=0.6)]])),
     may=[dict(t=0, vi=[4.2, 1.7, 8.2], nhin=[1.0, 1.4, 10.0], fov=46)])
TH_LAO = [[0, TH_D[0], 0, TH_D[1]], [0.5, TH_D[0] + 2.0, 2.0, TH_D[1] + 0.5], [1.2, D_(A_VL)[0] - 1.0, 1.0, D_(A_VL)[1] - 0.2]]
shot('s43', dai=3.0, **TRAI(), hu=LUA + BA_CAU_L, nv=VONG4(th=THd(dung(TH_D, 80), dict(hd='dung-kiem', t0=0.5, duong=[[0.5, TH_D[0], 0, TH_D[1]], [1.6, 0.0, 1.2, 9.8], [3.0, 0.5, 0.6, 10.0]], lech=0, p=dict(handR=[-0.1, 1.5, 0.5], fingR='om')), bieucam_co=dict(angry=1.0))), cham=[[0.6, 2.4, 0.5]],
     may=[cam('th', goc=-40, xa=1.6, fov=40)], hk=dict(va=[[0.5, 0.2]]), thoai=[th(0.1, 'To gan!', to=1.2)])
shot('s44', dai=3.0, **TRAI(), hu=LUA + BA_CAU_L, nv=VONG4(lt=dict(ma=LT, hd=[dung(LT_T, 50)], bieucam_co=dict(sad=0.4, angry=0.5)), ds=dict(ma=DS, hd=[dung(D_(A_DS), -140), di(D_(A_DS), P_(A_DS, 3.2), 0.4, 1.4)]), lln=dict(ma=LLN, hd=[dung(SAU_VL, -150), di(SAU_VL, [SAU_VL[0] + 1, SAU_VL[1] + 1.2], 0.4, 1.4)]), vts=dict(ma=VTS, hd=[dung(VTS_C, 40), di(VTS_C, [VTS_C[0] - 1.0, VTS_C[1] - 0.6], 0.5, 1.5)])),
     may=[dict(t=0, vi=[3.8, 3.0, 14.0], nhin=[1.2, 0.8, 9.6], fov=50)])
shot('s45', dai=4.0, **TRAI(), hu=LUA, nv=dict(vl=VLd(tt(D_(A_VL), H_(A_VL), handR=[-0.1, 1.05, 0.35], fingR='cam', handL=[0.1, 1.08, 0.35], fingL='cam', head=[0.4, 0, 0]), cam=CHAU_CO + HOP_TAY + [['khoai', 'leftHand', dict(pos=[0, 0.02, 0.04], scale=0.5)], ['bua-vang', 'leftHand', dict(pos=[0, 0.04, 0.05], scale=0.5)]])),
     may=[dict(t=0, vi=[D_(A_VL)[0] - 0.25, 1.45, D_(A_VL)[1] - 0.75], nhin=[D_(A_VL)[0] - 0.05, 1.05, D_(A_VL)[1] - 0.35], fov=30)], chu=[dict(text='Nhân sâm năm trăm năm', kieu='goc', tu=0.6, den=3.8)])
TH_GAN = [D_(A_VL)[0] - 0.7, D_(A_VL)[1] - 0.3]
shot('s46', dai=3.6, **TRAI(), hu=LUA + [dict(loai='ban-tay-khi', nv='vl', dich='th', tu=0.3, chop=0.5, tan=1.6)], nv=VONG4(th=THd(tt(TH_GAN, 60, handR=[-0.1, 1.5, 0.5], fingR='om'), dict(hd='bi-day', t0=0.6, vi=TH_GAN, huong=60, den=[-4.0, 7.4], bay=1.2, cao=1.6), bieucam=[[0, dict(happy=0.5, angry=0.6)], [0.5, dict(surprised=1)]])),
     cham=[[0.4, 2.4, 0.5]], may=[dict(t=0, vi=[1.4, 1.8, 13.4], nhin=[-1.2, 1.0, 8.6], fov=54)], hk=dict(va=[[0.6, 0.2]]), am=dict(sfx=[['vut', 0.5, 0.5], ['go-duc', 1.8, 0.5]]))
VONG5 = lambda **k: M(dict(VONG4(), th=THd(dict(hd='ngoi-bet', vi=[-4.0, 7.4], huong=60), bieucam_co=dict(sad=1, blink=0.6))), **k)
shot('s47', dai=2.6, **TRAI(), hu=LUA, nv=dict(VONG5(), **TS_(bieucam_co=dict(surprised=1))), may=MAY_RONG)
shot('s48', dai=4.0, **TRAI(), hu=LUA, nv=VONG5(vl=VLd(tt(D_(A_VL), H_(A_VL), handR=[-0.1, 1.05, 0.35], fingR='cam', head=[0.2, 0, 0]), cam=CHAU_CO + HOP_TAY, nhin=[[1.0, [CAY[0], 3.4, CAY[1]]]], bieucam_co=dict(sad=0.3, relaxed=0.3))), may=[cam(goc=-25, xa=0.65, fov=26)],
     thoai=[vl4(1.2, 'Gặp bạn cũ — mà không ra gặp một lần sao?', to=0.9)])
HZ_DI = [di([CAY[0], CAY[1] - 0.4], HZ_V, 0.2, 3.8)]
BA_QUANH = [dict(loai='hoa-cau', quanh=['hz', 1.0, 2.2, i * 2.09], tu=0.6 + i * 0.2, co=1.0) for i in range(3)]
shot('s49', dai=4.6, **TRAI(), hu=LUA + BA_QUANH, nv=dict(VONG5(), hz=dict(ma=HZ, hd=HZ_DI, bieucam_co=dict(angry=0.3))), may=[dict(t=0, vi=[-0.6, 1.8, 8.0], nhin=[5.0, 1.8, 12], fov=48)], am=dict(sfx=[['lua', 0.6, 0.4, 3.8]]))
HZd = lambda **k: dict(dict(ma=HZ, hd=[dung(HZ_V, -130)], bieucam_co=dict(angry=0.3)), **k)
BA_Q = [dict(c, tu=-5) for c in BA_QUANH]
shot('s50', dai=2.4, **TRAI(), hu=LUA + BA_Q, nv=dict(VONG5(), hz=HZd(), **HYN_(quy=True)), may=[dict(t=0, vi=[9, 2.6, 17], nhin=[3, 0.8, 11], fov=54)], thoai=[noi('th', 'h0', 0.2, 'Tham kiến đại đương gia!', to=1.15)])
shot('s51', dai=5.0, **TRAI(), hu=LUA + BA_Q, nv=dict(VONG5(), hz=HZd(nhin=[[0, 'nv:vl']])), may=[cam('hz', goc=-25, xa=1.0, fov=30)], chu=[dict(text='Trương Hổ', kieu='goc', tu=0.6, den=3.0)],
     thoai=[hz(0.4, 'Người ta quen — không thể mười năm mà dung mạo không đổi chút nào. Ngươi rốt cuộc là ai?')])
shot('s51b', dai=1.2, boicanh='hnp-khu', gio='chieu', bc=dict(nhaNam=False), nv=dict(hz=dict(ma='truong-ho', hd=[dung([0.6, 0], -90)]), vl=dict(ma='vuong-lam-15t-ao-xam', hd=[dung([-0.6, 0], 90)])), may=[dict(t=0, vi=[0, 1.5, 2.6], nhin=[0, 1.3, 0], fov=40)], hk=VA())
shot('s52', dai=3.0, **TRAI(), hu=LUA + BA_Q, nv=dict(VONG5(vl=VLd(tt(D_(A_VL), H_(A_VL), handR=[-0.1, 1.45, 0.4], fingR='cam'), cam=CHAU_CO + [['bua-vang', 'rightHand', dict(pos=[0, 0.04, 0.03])]])), hz=HZd()), may=[cam(bo='tayP', goc=-30, xa=0.9, fov=32)])
shot('s53', dai=5.0, **TRAI(), hu=LUA + BA_Q, nv=dict(VONG5(), hz=HZd(khong_chop=True, bieucam=[[0, dict(surprised=0.5)], [1.4, dict(sad=0.4)], [2.6, dict(angry=0.4)]])), may=[cam('hz', goc=20, xa=0.7, fov=26)],
     thoai=[hz(2.4, 'Đây là gì — ta không biết. Bằng hữu — đưa nhân sâm cho ta. Thứ này có ích lớn với ta.')])
shot('s54', dai=3.6, **TRAI(), hu=LUA + BA_Q + [dict(loai='than-thuc', vi=[3.5, 6, 11], r=4, tu=1.2)], nv=dict(VONG5(vl=VLd(nhin=[[0, 'nv:hz'], [1.6, [4, 8, 12]]], khong_chop=True, bieucam_co=dict(surprised=0.3, angry=0.2))), hz=HZd()), may=[cam(goc=-25, xa=0.7, fov=28)])
SAM_BAY = [dict(loai='vat-bay', ten='khoai', duong=[[0.9, VL_TAY[0], VL_TAY[1], VL_TAY[2]], [1.8, HZ_V[0] - 0.3, 1.2, HZ_V[1] - 0.3]], co=0.7, xoay=2)]
shot('s55', dai=4.0, **TRAI(), hu=LUA + BA_Q + SAM_BAY, nv=dict(VONG5(vl=VLd(tt(D_(A_VL), H_(A_VL), handR=[-0.1, 1.05, 0.35], fingR='cam'), tt(D_(A_VL), H_(A_VL) + 20, t0=0.8, handR=[-0.25, 1.35, 0.55], fingR='palm'), bieucam_co=dict(angry=0.2, happy=0.2))), hz=HZd(hd=[dung(HZ_V, -130), tt(HZ_V, -130, t0=1.6, handR=[-0.05, 1.2, 0.4], fingR='cam')])),
     may=[dict(t=0, vi=[0.4, 1.7, 12.6], nhin=[2.6, 1.3, 10.4], fov=44)], thoai=[vl4(2.0, 'Thôi — Vương mỗ nhận lầm người.')])
shot('s56', dai=3.0, **TRAI(), hu=LUA + BA_Q, nv=dict(hz=HZd(hd=[tt(HZ_V, -130, handR=[-0.05, 1.2, 0.4], fingR='cam'), dung(HZ_V, 60, t0=2.2, tu_huong=-130, xoay=0.6)], cam=[['khoai', 'rightHand', dict(pos=[0, 0.02, 0.04], scale=0.7)]], bieucam=[[0.4, dict(sad=0.5)], [1.4, dict(angry=0.3)]])),
     may=[cam('hz', goc=-20, xa=0.65, fov=26)], thoai=[hz(1.0, 'Đa tạ. Cáo từ!')])
# ĐOẠN G — BẠCH TRIỂN
GIO = dict(loc='brightness(0.65) saturate(0.8)')
shot('s57', dai=3.6, **TRAI(), hu=LUA + [dict(loai='khi-den', a=[20, 30, 30], b=[4, 14, 12], tu=0.2)], nv=dict(VONG5(), **TS_()), may=MAY_RONG, hk=dict(GIO, rung=[[1.0, 0.3]]), am=dict(sfx=[['gio-manh', 0.4, 0.6, 3.2]]))
shot('s58', dai=4.0, **TRAI(), hu=[dict(loai='khi-den', a=[20, 30, 30], b=[BT_V[0], 3, BT_V[1]], tu=-1)], nv=dict(bt=dict(ma=BT, hd=[dict(hd='dung-kiem', duong=[[0, 14, 14, 20], [2.8, BT_V[0], 0.05, BT_V[1]], [4, BT_V[0], 0, BT_V[1]]], lech=-140)], bieucam_co=dict(happy=0.3))), cham=[[0.6, 3.2, 0.5]],
     may=[dict(t=0, vi=[0.5, 1.2, 8.5], nhin=[8, 8, 16], fov=54, den=dict(nhin=[BT_V[0], 1.6, BT_V[1]]))], hk=GIO, chu=[dict(text='Bạch Triển', kieu='goc', tu=2.6, den=3.9)])
NO = [P_(150, 3.6), P_(110, 3.6), P_(60, 3.6)]
SUONG = dict(loai='suong-mau', diem=[[0.4 + i * 0.7, NO[i][0], 1.1, NO[i][1]] for i in range(3)], chau=[BT_V[0] - 0.4, 2.0, BT_V[1] - 0.6], tu_chau=2.4, den=9)
shot('s59', dai=4.0, **TRAI(), hu=LUA + [SUONG], nv=dict(VONG5(), bt=dict(ma=BT, hd=[dung(BT_V, -140)], bieucam_co=dict(happy=0.5))),
     cham=[[0.4, 3.0, 0.5]], may=MAY_RONG, hk=dict(GIO, va=[[0.4, 0.15], [1.1, 0.15], [1.8, 0.15]]), am=dict(sfx=[['cop', 0.4, 0.6], ['cop', 1.1, 0.6], ['cop', 1.8, 0.6]]))
SUONG2 = dict(SUONG, diem=[[-5, *SUONG['diem'][i][1:]] for i in range(3)], tu_chau=-3, nuot=[1.8, 'bt'])
shot('s60', dai=4.0, **TRAI(), hu=[SUONG2], nv=dict(bt=dict(ma=BT, hd=[dung(BT_V, -140), tt(BT_V, -140, t0=1.6, head=[-0.2, 0, 0]), tt(BT_V, -140, t0=2.6, handR=[-0.05, 1.5, 0.2], fingR='relax')], bieucam=[[1.6, dict(aa=0.8)], [2.4, dict(happy=0.6)]])), cham=[[0.6, 3.2, 0.5]],
     may=[cam('bt', goc=-25, xa=1.1, fov=32)], hk=dict(GIO, loe=[[2.3, 0.15]]))
BTd = lambda **k: dict(dict(ma=BT, hd=[dung(BT_V, -140)], bieucam_co=dict(happy=0.4)), **k)
HZ2 = [BT_V[0] - 0.9, BT_V[1] - 1.0]
shot('s61', dai=3.6, **TRAI(), hu=LUA, nv=dict(bt=BTd(nhin=[[0, 'nv:hz']]), hz=HZd(hd=[dung(HZ2, 40)], bieucam=[[1.6, dict(surprised=0.5)]])), may=[cam('bt', goc=20, xa=0.8, fov=28)],
     thoai=[bt(0.3, 'Trương Hổ — đã gặp người quen, sao không dám nhận?'), hz(None, 'Sư tôn — đệ tử không quen người này.')])
shot('s62', dai=4.6, **TRAI(), hu=LUA + [dict(loai='than-thuc', nv='vl', tu=0.3)], nv=dict(VONG5(vl=VLd(nhin=[[0, 'nv:bt']], khong_chop=True, bieucam=[[0.8, dict(surprised=0.3)]])), bt=BTd()), may=[cam(goc=-25, xa=0.7, fov=28)],
     thoai=[noi('vl4', 'vl', 0.5, 'Ngưng Khí tầng mười lăm — đại viên mãn.', nghi=True), bt(None, 'Vị đạo hữu này — ngươi quen đồ nhi của ta?'), vl4(None, 'Quen thì sao. Không quen thì sao.')])
shot('s63', dai=5.0, **TRAI(), hu=LUA, nv=dict(bt=BTd(bieucam=[[0.6, dict(happy=0.8, angry=0.5)]]), hz=dict(ma=HZ, hd=[dung(HZ2, 40), di(HZ2, [BT_V[0] - 0.6, BT_V[1] - 0.6], 2.4, 3.0), tt([BT_V[0] - 0.6, BT_V[1] - 0.6], 40, t0=3.0, tay='om-quyen', spine=[0.3, 0, 0])], bieucam_co=dict(sad=0.6, surprised=0.5))),
     may=[dict(t=0, vi=[BT_V[0] - 3.2, 1.6, BT_V[1] - 1.6], nhin=[BT_V[0] - 0.4, 1.5, BT_V[1] - 0.4], fov=40)],
     thoai=[bt(0.6, 'Chẳng khác gì. Chỉ là tầng tám — uống máu ngươi, ta tăng được không ít tu vi.'), hz(None, 'Sư tôn — người này là bạn thuở nhỏ của đệ tử… xin… xin tha cho hắn.')])
HZ3 = [BT_V[0] - 0.6, BT_V[1] - 0.6]
shot('s64', dai=6.0, **TRAI(), hu=LUA + [dict(loai='gan-xanh', nv='hz', tu=3.0, mau=[0.6, 0.1, 0.1]), dict(loai='loe-diem', vi=[HZ3[0], 1.62, HZ3[1]], tu=3.6, mau='do', co=0.05)],
     nv=dict(bt=BTd(bieucam=[[0, dict(angry=0.8)], [2.4, dict(happy=0.6, angry=0.5)]]), hz=dict(ma=HZ, hd=[tt(HZ3, 40, tay='om-quyen', spine=[0.3, 0, 0]), tt(HZ3, 40, t0=3.0, spine=[0.4, 0, 0], handL=[0.15, 1.5, 0.15], handR=[-0.15, 1.5, 0.15], fingL='fist', fingR='fist')], khong_chop=True, bieucam=[[2.8, dict(sad=1, aa=0.6, blink=0.5)]]),
         vl=VLd(bieucam=[[4.6, dict(angry=0.3, surprised=0.2)]])),
     may=[cam('hz', goc=-25, xa=1.0, fov=30)], chu=[dict(text='Tập sau: Tức Mặc lão nhân', kieu='giua', tu=5.0, den=6.0)], hk=dict(GIO, fade_ra=0.4),
     thoai=[bt(0.3, 'Cút! Đi thu hết huyết tinh phàm nhân dưới kia cho ta. Chỗ này không có việc của ngươi.', to=1.1), bt(None, 'Khảm — lệ — ma…', to=0.8)], am=dict(nhac='cang', nhac_to=0.4))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-34', tieu_de='Tiên Nghịch — Tập 34: Gặp lại cố nhân', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
