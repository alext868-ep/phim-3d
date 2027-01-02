# Sinh shot Tập 30 "Ba ngả đường" (Chương 64–70 rút gọn, phần 1) theo kich-ban/tap-30.md. Chạy: python shot/tap-30/_viet.py
# Bối cảnh: 'thuong-tung' sau trận (tám bạch ngọc vỡ hết, cầu gãy, trời xám) — PNT PHẢI (2.6, ·, 0) trên đài cao 0.6; Hằng Nhạc TRÁI; người bay theo Lưu Văn Cử bay lên TRÁI-TRÊN
#   · 'duong-nui' chiều tà (Vương Hạo xuống núi) · 'tren-may' đêm (VL bay) · 'dau-lang' mờ sáng · 'nha-vuong' tam_hop (TAM HỢP VIỆN, cổng đông (8,·,1.5) chữ Phúc) · 'duong-lang'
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
def nghi(at, text): return noi('vl', 'vl', at, text, nghi=True)
def vl(at, text, **k): return noi('vl', 'vl', at, text, **k)
def pnt(at, text, nv='pnt', **k): return noi('pnt', nv, at, text, **k)
def lpn(at, text, **k): return noi('lpn', 'lpn', at, text, **k)
VL, CM, PNT, LVC, LPN, TCTL, VH, VT, DH, MA, CHU, TU = ('vuong-lam-20t-ao-do', 'chuong-mon', 'phac-nam-tu', 'luu-van-cu', 'lao-phu-nhan-ket-dan', 'cam-bao-lao', 'vuong-hao-mat-tu-vi', 'vuong-trac-21t', 'dao-hu', 'ma-truong-lao', 'chu-su-ty', 'tu-su-muoi')
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VLC = CU_PHU + CHAU_CO
DA = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
TT = lambda gio='may-xam', **bc: dict(boicanh='thuong-tung', gio=gio, bc=dict(dict(cau=True, ngoc_vo=[[-9, i] for i in range(8)], cau_gay=-20), **bc), dienanh=DA)
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
PNT_D = [2.6, 0.0]
KIEM = [['kiem-tien', 'rightHand', dict(pos=[0, 0, 0.05])]]
PNTs = lambda *hd, **k: dict(dict(ma=PNT, co=1.35, hd=list(hd) or [dung(PNT_D, -90, 'sau', cao=0.6)], cam=KIEM, bieucam_co=dict(angry=0.3)), **k)
LVC_D = [-1.6, -0.8]; LPN_D = [-1.6, 0.9]
HN = dict(loai='dam-nguoi', tam=[-6.2, 1.2], n=36, r=2.4, dx=0.9, dz=1.8, huong=90)
QC = dict(quan_chung=10, quan_chung_mau=[[0.75, 0.18, 0.14], [0.95, 0.95, 0.97], [0.55, 0.42, 0.3], [0.8, 0.3, 0.3]])
VL_V = [-5.0, 3.0]; VH_V = [-5.7, 3.0]; VT_V = [-6.0, -1.8]; TU_V = [-6.6, -1.2]; CHU_V = [-5.6, 1.4]
TC_MAU = [[0.8, 0.8, 0.85], [0.55, 0.5, 0.45], [0.6, 0.65, 0.75], [0.7, 0.6, 0.5], [0.5, 0.55, 0.5], None]
TC_V = [[-3.4, -4.2 + i * 0.85] for i in range(10)]
def MUOI(bay=(), t0=0.6, **k):
    d = {}
    for i in range(10):
        hd = [dung(TC_V[i], 90, 'sau')]
        if i in bay: hd.append(dict(hd='dung-kiem', t0=t0, duong=[[t0, TC_V[i][0], 0, TC_V[i][1]], [t0 + 2.4, -14 - i, 14, -6]], lech=-60))
        d[f'tc{i}'] = dict(dict(ma=TCTL, mau=TC_MAU[i % 6], hd=hd, bieucam_co=dict(sad=0.5, surprised=0.3)), **k)
    return d
LAO_V = {'cm': [-4.2, -1.2], 'dh': [-4.4, -2.0], 'ma': [-4.0, -0.4], 'l1': [-4.6, 0.4], 'l2': [-4.8, -2.8]}
LAO_MA = {'cm': CM, 'dh': DH, 'ma': MA, 'l1': 'ly-truong-lao', 'l2': 'tam-to'}
def LAO(bay=(), t0=0.6):
    d = {}
    for kk, v in LAO_V.items():
        hd = [dung(v, 80, 'sau')]
        if kk in bay: hd.append(dict(hd='dung-kiem', t0=t0, duong=[[t0, v[0], 0, v[1]], [t0 + 2.0, -10, 10, -3]], lech=-60))
        d[kk] = dict(ma=LAO_MA[kk], hd=hd, bieucam_co=dict(sad=0.5))
    return d
TREN_KHONG = lambda ma, vi, cao=10, **k: dict(dict(ma=ma, hd=[dung(vi, 80, 'sau', cao=cao)]), **k)

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **TT(), hu=[dict(loai='rong-tim', tam=[4, 12, 0], r=9, tu=-6)], nv=dict(pnt=PNTs()), may=[dict(t=0, vi=[-10, 4, 14], nhin=[2, 6, 0], fov=60)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Hộ sơn đại trận Hằng Nhạc vỡ tan. Phác Nam Tử đòi mượn sơn môn mười vạn năm — và lấy đi Tử Nhạc tiên kiếm của chưởng môn.')])
shot('s02', dai=2.6, **TT(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 30: Ba ngả đường', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — THU RỒNG
shot('s03', dai=3.6, **TT(), hu=[dict(loai='rong-tim', tam=[3.6, 4.5, 0], r=5, tu=-6)], nv=dict(pnt=PNTs(bieucam_co=dict(angry=0.4, happy=0.2))), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[-6, 2.2, 9], nhin=[2.6, 3.5, 0], fov=60)], hk=dict(loc='brightness(0.8) hue-rotate(15deg)', rung=[[1.6, 0.4]]), am=dict(sfx=[['gam', 0.2, 0.8]]))
shot('s04', dai=3.6, **TT(), hu=[dict(loai='rong-tim', tam=[3.6, 4.5, 0], r=5, tu=-6), dict(loai='loe-diem', vi=[2.45, 2.0, 0.55], tu=1.0, mau='tim2', co=0.3)],
     nv=dict(pnt=PNTs(tt(PNT_D, -90, cao=0.6, handR=[-0.15, 1.35, 0.45], fingR='cam', handL=[0.05, 1.4, 0.5], fingL='chi'), bieucam_co=dict(happy=0.4, angry=0.5))), may=[cam('pnt', bo='tayP', goc=-40, xa=1.0, fov=34)], hk=dict(va=[[1.0, 0.2]], loc='brightness(0.8) hue-rotate(15deg)'),
     thoai=[pnt(1.2, 'Súc sinh — thu!', to=1.2)], am=dict(sfx=[['keng', 1.0, 0.6]]))
shot('s05', dai=3.6, **TT(), hu=[dict(loai='rong-tim', tam=[3.6, 4.5, 0], r=5, tu=-6, thu=1.2, ve=[2.45, 2.05, 0.5])], nv=dict(pnt=PNTs(tt(PNT_D, -90, cao=0.6, handR=[-0.15, 1.35, 0.45], fingR='cam'))), cham=[[0.6, 3.0, 0.5]],
     may=[dict(t=0, vi=[-6, 2.2, 9], nhin=[2.6, 3.0, 0], fov=58)], hk=dict(rung=[[0.6, 0.3]], loc='brightness(0.8) hue-rotate(10deg)'), am=dict(sfx=[['gam', 0.6, 0.4]]))
shot('s06', dai=2.6, **TT(), nv=dict(pnt=PNTs(tt(PNT_D, -90, cao=0.6, handR=[-0.15, 1.3, 0.45], fingR='cam', head=[0.35, 0, 0]))), may=[dict(t=0, vi=[2.0, 2.2, 1.1], nhin=[2.45, 2.0, 0.45], fov=30)], hk=dict(loc='brightness(0.7) saturate(0.6)'))
NGA = lambda **k: dict(lvc=dict(dict(ma=LVC, hd=[dict(hd='quy', vi=LVC_D, huong=90)], bieucam_co=dict(sad=0.9)), **k), lpn=dict(dict(ma=LPN, hd=[dict(hd='quy', vi=LPN_D, huong=80)], bieucam_co=dict(sad=0.7, angry=0.5)), **k))
shot('s07', dai=3.0, **TT(), nv=dict(lvc=dict(ma=LVC, hd=[dict(hd='quy', vi=LVC_D, huong=90), dict(hd='quy', vi=LVC_D, huong=20, t0=0.4, tu_huong=90, xoay=0.5)], nhin=[[0.4, 'nv:lpn']], bieucam_co=dict(sad=0.9)), lpn=dict(ma=LPN, hd=[dict(hd='quy', vi=LPN_D, huong=80), dict(hd='quy', vi=LPN_D, huong=170, t0=0.4, tu_huong=80, xoay=0.5)], nhin=[[0.4, 'nv:lvc']], bieucam_co=dict(sad=0.8))),
     may=[dict(t=0, vi=[0.4, 1.2, 0.2], nhin=[-1.6, 0.8, 0.05], fov=40)], am=dict(sfx=[['gio', 0.2, 0.3]]))
shot('s08', dai=5.0, **TT(), nv=dict(lpn=dict(ma=LPN, hd=[dict(hd='quy', vi=LPN_D, huong=80), dung(LPN_D, 100, 'sau', t0=0.8)], bieucam_co=dict(sad=0.6, angry=0.6)), lvc=dict(ma=LVC, hd=[dict(hd='quy', vi=LVC_D, huong=90), dung(LVC_D, 100, 'sau', t0=1.2)], bieucam_co=dict(sad=0.9))),
     may=[cam('lpn', goc=25, xa=1.0, fov=30)], thoai=[lpn(1.2, 'Thôi. Mọi đệ tử Hằng Nhạc nghe lệnh — theo chúng ta rời đi.')])
shot('s09', dai=3.6, **TT(), nv=dict(lpn=dict(ma=LPN, hd=[dung(LPN_D, 100, 'sau'), dung(LPN_D, -60, 'sau', t0=0.3, tu_huong=100, xoay=1.2), dict(hd='dung-kiem', t0=2.2, duong=[[2.2, LPN_D[0], 0.6, LPN_D[1]], [3.6, -6, 10, -2]], lech=-60)], bieucam_co=dict(sad=0.9)),
     lvc=dict(ma=LVC, hd=[dung(LVC_D, 100, 'sau'), dict(hd='dung-kiem', t0=2.6, duong=[[2.6, LVC_D[0], 0.6, LVC_D[1]], [3.6, -5, 8, -3]], lech=-60)], bieucam_co=dict(sad=0.9))),
     may=[dict(t=0, vi=[3, 3, 9], nhin=[-1.6, 2.0, 0], fov=54, den=dict(nhin=[-4, 5, -1]))])
# ĐOẠN C — AI ĐI AI Ở
KHONG = lambda: dict(lpn=TREN_KHONG(LPN, [-6, -2], 10, bieucam_co=dict(angry=0.6, sad=0.5)), lvc=TREN_KHONG(LVC, [-5, -3], 9.6, bieucam_co=dict(sad=0.8)))
shot('s10', dai=5.0, **TT(), nv=dict(pnt=PNTs(tt(PNT_D, -100, cao=0.6, handR=[-0.15, 1.2, 0.45], fingR='cam', head=[0.25, 0, 0]), bieucam_co=dict(angry=0.2, relaxed=0.3))), may=[cam('pnt', goc=-25, xa=1.1, fov=30)],
     thoai=[pnt(0.3, 'Huyền Đạo Tông ta sẽ đại chiêu môn đồ ở đây. Ai muốn gia nhập — thì ở lại.')])
shot('s11', dai=3.6, **TT(), nv=MUOI(nhin=[[0, [-3, 1.6, -1]]]), may=[dict(t=0, vi=[0.2, 1.8, -0.2], nhin=[-3.4, 1.4, -0.4], fov=54)])
shot('s12', dai=3.0, **TT(), nv=dict(**MUOI(bay=(2, 7), t0=0.4), **KHONG()), may=[dict(t=0, vi=[1.2, 2.2, 3.6], nhin=[-3.6, 3.0, -1.0], fov=58)], am=dict(sfx=[['vut', 0.5, 0.4]]))
shot('s13', dai=3.6, **TT(), nv=dict(lvc=TREN_KHONG(LVC, [-5, -3], 9.6, nhin=[[0, [-3.4, 1, -1]]], bieucam=[[0, dict(surprised=0.5, angry=0.4)], [1.2, dict(aa=0.4, sad=0.6)], [2.4, dict(sad=1)]])), may=[cam('lvc', goc=20, xa=0.8, fov=28)])
shot('s14', dai=4.0, **TT(), nv=dict(lpn=TREN_KHONG(LPN, [-6, -2], 10, khong_chop=True, bieucam_co=dict(angry=0.9))), may=[cam('lpn', goc=-20, xa=0.75, fov=28)], thoai=[lpn(0.3, 'Người có chí riêng. Không theo — không ép.')])
shot('s15', dai=3.6, **TT(), nv=LAO(), may=[dict(t=0, vi=[-1.4, 1.8, -1.0], nhin=[-4.4, 1.5, -1.2], fov=50)])
for kk in LAO_V: S[-1]['nv'][kk]['nhin'] = [[0, 'nv:' + ('dh' if kk == 'cm' else 'cm')]]
shot('s16', dai=3.6, **TT(), nv=dict(**LAO(bay=('cm', 'dh', 'ma'), t0=0.8), **KHONG()), may=[dict(t=0, vi=[-0.6, 2.4, 2.2], nhin=[-4.6, 3.6, -1.4], fov=58)], am=dict(sfx=[['vut', 0.8, 0.4]]))
BAY10 = [dict(ma=['de-tu-hnp', 'nu-de-tu'][i % 2], hd=[dung([-6.8 + (i % 3) * 0.6, -0.6 + i * 0.5], 90), dict(hd='dung-kiem', t0=0.5 + i * 0.2, duong=[[0.5 + i * 0.2, -6.8 + (i % 3) * 0.6, 0, -0.6 + i * 0.5], [2.9 + i * 0.2, -16, 12, -4]], lech=-60)]) for i in range(5)]
shot('s17', dai=3.6, **TT(), hu=[HN], **QC, nv={f'b{i}': d for i, d in enumerate(BAY10)}, may=[dict(t=0, vi=[-1.4, 1.8, 6.0], nhin=[-6.2, 2.4, 0.6], fov=56)])
shot('s18', dai=4.0, **TT(), nv=dict(vt=dict(ma=VT, hd=[tt(VT_V, 80, head=[0.35, 0, 0])], nhin=[[0, [-6, 0.2, -0.5]], [2.2, [-8, 9, -3]], [2.6, [-6, 0.2, -0.5]]], bieucam_co=dict(sad=0.6, angry=0.2))), may=[cam('vt', goc=-25, xa=0.8, fov=28)])
shot('s19', dai=3.6, **TT(), nv=dict(vt=dict(ma=VT, hd=[dung(VT_V, 80), tt(VT_V, 80, t0=0.8, footR=[-0.1, 0.25, 0.2], kneeR=[0, 0, 0.4]), dung(VT_V, 80, t0=2.0)])), may=[dict(t=0, vi=[VT_V[0] + 1.2, 0.4, VT_V[1] + 0.8], nhin=[VT_V[0], 0.2, VT_V[1]], fov=40)])
shot('s20', dai=2.6, **TT(), nv=dict(dh=TREN_KHONG(DH, [-7, -3], 9.6, nhin=[[0, [-6, 1.4, -1.8]]], khong_chop=True, bieucam_co=dict(relaxed=0.3)), ), may=[cam('dh', goc=20, xa=0.8, fov=28)])
S[-1]['nv']['dh']['hd'] = [dung([-7, -3], 100, 'sau', cao=9.6), dung([-7, -3], -60, 'sau', cao=9.6, t0=1.6, tu_huong=100, xoay=0.6)]
shot('s21', dai=3.0, **TT(), nv=dict(chu=dict(ma=CHU, hd=[dung(CHU_V, 80)], nhin=[[0, [-8, 9, -3]], [1.6, [-6, 0.4, 1]]], bieucam_co=dict(sad=0.6))), may=[cam('chu', goc=-20, xa=0.8, fov=28)])
shot('s22', dai=4.0, **TT(), nv=dict(tu=dict(ma=TU, hd=[dung(TU_V, 60), tt(TU_V, 60, t0=2.2, footL=[0.1, 0.2, 0.15], kneeL=[0, 0, 0.3]), dung(TU_V, 60, t0=3.0)], nhin=[[0, 'nv:vt']], bieucam_co=dict(sad=0.5)), vt=dict(ma=VT, hd=[dung(VT_V, 80)])),
     may=[cam('tu', goc=30, xa=1.2, fov=32)])
# ĐOẠN D — VƯƠNG HẠO
HAI = lambda vl_k=None, vh_k=None: dict(vl=dict(dict(ma=VL, hd=[dung(VL_V, -90)], cam=VLC), **(vl_k or {})), vh=dict(dict(ma=VH, hd=[dung(VH_V, 90)], bieucam_co=dict(sad=0.6)), **(vh_k or {})))
shot('s23', dai=5.6, **TT(), nv=HAI(vh_k=dict(bieucam_co=dict(sad=0.7, happy=0.2))), may=[dict(t=0, vi=[-5.35, 1.6, 4.8], nhin=[-5.35, 1.45, 3.0], fov=36)],
     thoai=[noi('vh', 'vh', 0.3, 'Anh Thiết Trụ, em chẳng đi đâu nữa — về nhà với cha em. Nhà anh — anh cứ yên tâm, có em trông.')])
shot('s24', dai=2.6, **TT(), nv=HAI(vl_k=dict(bieucam=[[1.2, dict(surprised=0.5)]])), may=[cam(goc=30, xa=0.7, fov=28)], thoai=[noi('vl', 'vl', 1.2, 'Ồ…')])
shot('s25', dai=3.0, **TT(), hu=[dict(loai='than-thuc', nv='vh', tu=0.6)], nv=HAI(vl_k=dict(hd=[tt(VL_V, -90, handR=[-0.05, 1.0, 0.45], fingR='cam')]), vh_k=dict(hd=[tt(VH_V, 90, handR=[-0.05, 1.0, 0.3], fingR='relax')])),
     may=[dict(t=0, vi=[-5.35, 1.2, 3.8], nhin=[-5.35, 1.0, 3.0], fov=30)])
shot('s26', dai=2.6, **TT(), nv=HAI(vl_k=dict(khong_chop=True, bieucam_co=dict(surprised=0.4, angry=0.3))), may=[cam(goc=-25, xa=0.7, fov=28)], thoai=[vl(0.3, 'Vương Hạo — tu vi của ngươi đâu?')])
shot('s27', dai=4.0, **TT(), nv=HAI(vh_k=dict(hd=[tt(VH_V, 90, handR=[-0.05, 1.0, 0.3], fingR='relax'), dung(VH_V, 90, t0=0.8)], bieucam_co=dict(sad=0.9, happy=0.15))), may=[cam('vh', goc=-20, xa=0.7, fov=28)],
     thoai=[noi('vh', 'vh', 0.6, 'Anh đừng hỏi… một lời khó nói hết!')])
shot('s28', dai=2.6, **TT(), nv=HAI(vl_k=dict(bieucam_co=dict(sad=0.3))), may=[dict(t=0, vi=[-3.6, 1.6, 3.6], nhin=[-5.35, 1.4, 3.0], fov=40)])
shot('s29', dai=5.0, **TT(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, -90), dung(VL_V, 80, t0=1.0, tu_huong=-90, xoay=0.8)], cam=VLC, nhin=[[1.2, 'nv:pnt']], bieucam=[[3.4, dict(angry=0.3)]]), pnt=PNTs()), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[nghi(0.4, 'Trên người ta quá nhiều bí mật. Vào Huyền Đạo Tông — nguy hiểm khó lường.')])
# ĐOẠN E — CHIA LY
BAY_HET = lambda: dict(lpn=TREN_KHONG(LPN, [-6, -2], 10, bieucam_co=dict(sad=0.7)), lvc=TREN_KHONG(LVC, [-5, -3], 9.6, bieucam_co=dict(sad=0.9)), cm=TREN_KHONG(CM, [-7, -4], 9.4), dh=TREN_KHONG(DH, [-7.6, -2.6], 9.4), ma=TREN_KHONG(MA, [-6.6, -4.8], 9.2))
shot('s30', dai=3.6, **TT(), nv=BAY_HET(), may=[dict(t=0, vi=[-2.8, 10.6, 0.6], nhin=[-6, 10.8, -2.6], fov=44)])
shot('s31', dai=2.6, **TT(), nv=dict(lpn=TREN_KHONG(LPN, [-6, -2], 10, bieucam=[[0, dict(sad=0.8, blink=0.5)]])), may=[cam('lpn', goc=25, xa=0.7, fov=28)], thoai=[lpn(0.5, 'Thôi — đi!')])
shot('s32', dai=4.6, **TT(), hu=[dict(loai='vet-sang', a=[-6 - i, 10 + i * 0.3, -2 - i * 0.5], b=[-60, 30, -30 - i * 3], tu=0.4 + i * 0.15, mau='trang') for i in range(8)],
     nv={k: dict(v, hd=[dict(hd='dung-kiem', duong=[[0.2, -6 - j, 10, -2 - j * 0.6], [3.0, -40, 24, -20]], lech=-60)]) for j, (k, v) in enumerate(BAY_HET().items())},
     may=[dict(t=0, vi=[2, 6, 12], nhin=[-8, 10, -3], fov=58, den=dict(nhin=[-24, 18, -12]))], thoai=[dan(0.4, 'Hằng Nhạc Phái — như chó nhà có tang — theo hai vị sư tổ Kết Đan rời khỏi sơn môn nghìn năm.')], am=dict(sfx=[['vut', 0.3, 0.5]]))
shot('s33a', dai=2.0, **TT(), hu=[dict(loai='vet-sang', a=[-10, 14, -5], b=[-80, 34, -40], tu=0, mau='trang')], nv={}, may=[dict(t=0, vi=[0, 4, 8], nhin=[-30, 20, -20], fov=54)], thoai=[dan(0.1, 'Đệ tử Hằng Nhạc chia thành ba ngả: theo Lưu Văn Cử ra đi;')])
shot('s33b', dai=2.0, **TT(), hu=[HN], **QC, nv=dict(pnt=PNTs()), may=[dict(t=0, vi=[-1, 3, 7], nhin=[-3, 1.2, 0.6], fov=60)], thoai=[dan(0.1, 'ở lại;')])
shot('s33c', dai=2.4, boicanh='duong-nui', gio='chieu', nv={f'x{i}': dict(ma=['de-tu-hnp', 'nu-de-tu', 'de-tu-hnp'][i], hd=[di([2 + i * 1.5, 6 + i * 2], [0 + i * 1.5, 0 + i * 2], 0, 2.4)]) for i in range(3)}, may=[dict(t=0, vi=[-3, 3, 10], nhin=[2, 1, 2], fov=50)],
     thoai=[dan(0.1, 'và rời môn phái, tự xuống núi.')])
shot('s34', dai=3.6, **TT(), hu=[HN], **QC, nv=dict(vt=dict(ma=VT, hd=[di(VT_V, [-3.2, -0.6], 0, 1.8), tt([-3.2, -0.6], 90, t0=1.8, spine=[0.5, 0, 0], head=[0.2, 0, 0], tay='om-quyen')], bieucam_co=dict(sad=0.4)), pnt=PNTs()),
     may=[dict(t=0, vi=[-1.2, 1.6, 2.6], nhin=[-2.6, 1.2, -0.4], fov=46)], thoai=[dan(0.4, 'Vương Trác ở lại — làm đệ tử Huyền Đạo Tông.')])
shot('s35', dai=5.0, boicanh='duong-nui', gio='chang-vang', nv=dict(vh=dict(ma=VH, hd=[di([0, 0], [4, 6], 0, 5.0, p=dict(spine=[0.25, 0, 0]))], bieucam_co=dict(sad=0.9))), may=[dict(t=0, vi=[-4, 2.4, -2], nhin=[2, 1.0, 3], fov=48)], hk=dict(loc='sepia(0.3) brightness(0.85)'),
     thoai=[dan(0.5, 'Vương Hạo không đi cùng Vương Lâm — một mình lặng lẽ xuống núi.')])
shot('s36', dai=6.0, **TT(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, -120)], cam=VLC, nhin=[[0, [-14, 0, 8]]], bieucam_co=dict(sad=0.5))), may=[cam(goc=20, xa=0.7, fov=28)],
     thoai=[nghi(0.3, 'Chuyện gì đã xảy ra với nó, ta không biết — nhưng chắc chắn liên quan tới công pháp kia. Nó đã không nói — thì ta tôn trọng. Có lẽ… làm phàm nhân hợp với nó hơn.')])
shot('s37', dai=3.6, **TT(), hu=[HN], **QC, nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, -120), di(VL_V, [-10, 7], 0.6, 3.6)], cam=VLC)), may=[dict(t=0, vi=[-2, 2.4, 6], nhin=[-6, 1.2, 4], fov=50)], thoai=[dan(0.3, 'Thân phận Vương Lâm ở Hằng Nhạc vốn thấp — xuống núi, chẳng ai ngăn.')])
shot('s38', dai=2.6, **TT(), nv=dict(pnt=PNTs(nhin=[[0, [-9, 1.2, 6]], [1.4, [-3, 1.4, 0]]], bieucam_co=dict(relaxed=0.4))), may=[cam('pnt', goc=-30, xa=0.7, fov=26)])
# ĐOẠN F — BAY VỀ
DN = dict(boicanh='duong-nui', gio='chang-vang')
shot('s39', dai=3.6, **DN, hu=[dict(loai='hao-quang', nv='vl', tu=1.0, mau='lam')], nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 180)], cam=VLC, bieucam=[[0.8, dict(blink=1)]])), may=[cam(goc=25, xa=1.4, fov=34)])
shot('s40', dai=3.0, **DN, hu=[dict(loai='hao-quang', nv='vl', tu=-2, mau='lam')], nv=dict(vl=dict(ma=VL, hd=[dict(hd='dung-kiem', duong=[[0.2, 0, 0, 0], [3.0, 0, 6, -1]], lech=180)], cam=VLC)), cham=[[0.4, 2.2, 0.5]],
     may=[dict(t=0, vi=[2.4, 1.2, -3.5], nhin=[0, 1.2, 0], fov=48, den=dict(nhin=[0, 5, -0.5]))], am=dict(sfx=[['vut', 0.5, 0.4]]))
shot('s41', dai=3.6, boicanh='tren-may', gio='dem', hu=[dict(loai='vet-sang', a=[14, 6, -4], b=[-40, 10, -20], tu=0.3, mau='lam2')], nv={}, may=[dict(t=0, vi=[0, 4, 14], nhin=[-6, 7, -6], fov=60)], am=dict(sfx=[['vut-nhanh', 0.3, 0.6]]))
shot('s42', dai=4.0, boicanh='tren-may', gio='dem', nv=dict(vl=dict(ma=VL, hd=[dict(hd='dung-kiem', duong=[[0, 2, 4, 0], [4, -2, 4, 0]], lech=-90)], cam=VLC, nhin=[[0, [-4, 0, 2]]], bieucam=[[1.6, dict(relaxed=0.5, sad=0.3)]])), may=[cam(goc=-30, xa=0.9, fov=30)],
     thoai=[nghi(1.4, 'Cha… mẹ…')])
shot('s42b', dai=1.0, boicanh='nha-vuong', gio='sang', nv=dict(cha=dict(ma='cha', hd=[dung([7.2, 1.0], 90)]), me=dict(ma='me', hd=[dung([7.2, 2.0], 90)])), may=[dict(t=0, vi=[10.5, 1.6, 1.5], nhin=[7.2, 1.4, 1.5], fov=40)], hk=VA())
shot('s43', dai=4.0, boicanh='dau-lang', gio='sang-suong', nv={}, may=[dict(t=0, vi=[-6, 40, 30], nhin=[0, 0, -4], fov=54, den=dict(vi=[-6, 30, 26]))])
shot('s44', dai=4.0, boicanh='nha-vuong', gio='sang-suong', bc=dict(tam_hop=True), hu=[dict(loai='khoi', vi=[-6.3, 3.0, -1.0], cao=2.0, n=10, co=0.25, a=0.35)], nv={}, may=[dict(t=0, vi=[12, 7.5, 15], nhin=[3, 1.2, 0], fov=50)],
     thoai=[dan(0.3, 'Làng vẫn như xưa — chỉ có nhà mình, từ mấy gian nhà ngói nhỏ đã thành một tam hợp viện.')])
shot('s45', dai=3.6, boicanh='duong-lang', gio='sang-suong', hu=[dict(loai='khoi', vi=[-4, 3.0, -6], cao=2.4, n=10, co=0.25, a=0.35), dict(loai='khoi', vi=[5, 3.0, -8], cao=2.4, n=10, co=0.25, a=0.35)], nv={}, may=[dict(t=0, vi=[0, 1.8, 8], nhin=[0, 1.6, -4], fov=52)],
     am=dict(sfx=[['ga-gay', 1.6, 0.5]]))
shot('s46', dai=3.0, boicanh='dau-lang', gio='sang-suong', nv=dict(vl=dict(ma=VL, hd=[dict(hd='nhay-xuong', tu=[0, 3, 2], den=[0, 0, 0], t0=0.1, t1=1.0, huong=180)], cam=VLC)), may=[dict(t=0, vi=[3, 1.6, -4], nhin=[0, 1.3, 0], fov=46)])
shot('s47', dai=5.0, boicanh='dau-lang', gio='sang-suong', nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 180)], cam=VLC, khong_chop=True, bieucam_co=dict(sad=0.4, relaxed=0.3))), may=[cam(goc=20, xa=0.7, fov=28)],
     thoai=[dan(0.3, 'Năm năm — thoáng qua như một cái chớp mắt. Chuyện xưa như mới hôm qua; ánh mắt kỳ vọng của cha mẹ — vẫn còn nguyên trong lòng.')])
shot('s48', dai=3.6, boicanh='dau-lang', gio='sang-suong', nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 180), di([0, 0], [0, -0.3], 0.6, 1.0), tt([0, -0.3], 180, t0=1.0, handR=[-0.15, 0.85, 0.1], fingR='fist')], cam=VLC, bieucam_co=dict(sad=0.5))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[dan(1.2, 'Gần quê — lòng lại càng e sợ.')])
shot('s49', dai=3.0, boicanh='dau-lang', gio='sang-suong', hu=[dict(loai='tho-nap', nv='vl', tu=0.3)], nv=dict(vl=dict(ma=VL, hd=[tt([0, -0.3], 180, spine=[-0.1, 0, 0], head=[-0.15, 0, 0])], cam=VLC, bieucam=[[0.3, dict(blink=1)], [2.2, dict(relaxed=0.6)]])), may=[cam(goc=30, xa=1.2, fov=32)])
shot('s50', dai=4.6, boicanh='nha-vuong', gio='sang-suong', bc=dict(tam_hop=True), hu=[dict(loai='khoi', vi=[-6.3, 3.0, -1.0], cao=2.0, n=10, co=0.25, a=0.35)], nv=dict(vl=dict(ma=VL, hd=[di([20, 1.6], [12, 1.5], 0, 4.6)], cam=VLC)),
     may=[dict(t=0, vi=[22, 1.8, 4.5], nhin=[10, 1.6, 1.2], fov=46)], chu=[dict(text='Tập sau: Về nhà', kieu='giua', tu=3.2, den=4.6)], hk=dict(fade_ra=0.6), am=dict(nhac='lang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-30', tieu_de='Tiên Nghịch — Tập 30: Ba ngả đường', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
