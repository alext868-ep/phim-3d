# Sinh shot Tập 29 "Cường thế" (Chương 63) theo kich-ban/tap-29.md. Chạy: python shot/tap-29/_viet.py
# Bối cảnh: 'thuong-tung' (như Tập 28: thạch đài (0,·,0) cao 0.6; tám bạch ngọc cao 6.5 bán kính 10; cầu đá x −44…−8; vòm màn sáng r=30)
#   Núi đen (đã phình ×10, co 260): đáy = y − 0.9·co → chạm vòm (đỉnh 30) ở y≈264. Phác Nam Tử PHẢI CAO (+x), Hằng Nhạc TRÁI THẤP.
#   · 'dau-lang' đêm (dân làng dưới chân núi) · 'trong-nha' tối (gia đình nép gầm bàn).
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
def pnt(at, text, nv='pnt', **k): return noi('pnt', nv, at, text, **k)
def lvc(at, text, **k): return noi('lvc', 'lvc', at, text, **k)
def lpn(at, text, **k): return noi('lpn', 'lpn', at, text, **k)
VL, CM, PNT, LVC, LPN, TCTL, VH, VT = 'vuong-lam-20t-ao-do', 'chuong-mon', 'phac-nam-tu', 'luu-van-cu', 'lao-phu-nhan-ket-dan', 'cam-bao-lao', 'vuong-hao-mat-tu-vi', 'vuong-trac-21t'
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VLC = CU_PHU + CHAU_CO
DA = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
TT = lambda gio='dem', **bc: dict(boicanh='thuong-tung', gio=gio, bc=dict(dict(cau=True, ngoc_sang=-5), **bc), dienanh=DA)
PNT_V = [26, 0]; PNT_CAO = 24
PNTd = lambda *hd, **k: dict(dict(ma=PNT, co=1.35, hd=list(hd) or [dung(PNT_V, -90, 'sau', cao=PNT_CAO)], bieucam_co=dict(angry=0.6)), **k)
NGOC = [[round(math.cos(i / 8 * 6.283 + 0.39) * 10, 2), round(math.sin(i / 8 * 6.283 + 0.39) * 10, 2)] for i in range(8)]
HUONG_NGOAI = lambda q: round(math.degrees(math.atan2(q[0], q[1])), 1)
NGOI_NGOC = lambda i, **k: dict(hd='toa-thien', vi=NGOC[i], cao=6.5, huong=90 if i in (0, 7) else HUONG_NGOAI(NGOC[i]), **k)
TC_MAU = [[0.8, 0.8, 0.85], [0.55, 0.5, 0.45], [0.6, 0.65, 0.75], [0.7, 0.6, 0.5], [0.5, 0.55, 0.5], None]
# Tập 28 vỡ khối 3; Tập 29: khối 5 (s07), 1 & 6 (s13), 2 (s31), 4 (s32) → còn 0 (LVC), 7 (LPN); s38 hai khối cuối nổ
VO28 = [[-9, 3]]
def VO(*ds): return VO28 + [list(d) for d in ds]
def TC_NGOC(con, **k):
    return {f'tc{i}': dict(dict(ma=TCTL, mau=TC_MAU[i % 6], hd=[NGOI_NGOC(i)], bieucam_co=dict(sad=0.7, angry=0.4)), **k) for i in con}
HAI_TO = lambda **k: dict(lvc=dict(dict(ma=LVC, hd=[NGOI_NGOC(0)], bieucam_co=dict(angry=0.6, sad=0.4)), **k), lpn=dict(dict(ma=LPN, hd=[NGOI_NGOC(7)], bieucam_co=dict(angry=0.7)), **k))
COT = lambda con: [dict(loai='cot-sang', a=[NGOC[i][0], 6.6, NGOC[i][1]], b=[NGOC[i][0] * 0.25, 29, NGOC[i][1] * 0.25], r0=0.35, r1=0.7) for i in con]
VOM = lambda **k: dict({'loai': 'man-sang', 'vi': [0, 0, 0], 'r': 30, 'tu': -5}, **k)
NUI = lambda duong=None, **k: dict({'loai': 'nui-den', 'duong': duong or [[0, 8, 300, 0, 260]]}, **k)
DO = dict(loc='brightness(0.7) sepia(0.35) saturate(1.5) hue-rotate(-15deg)')   # vòm hắt đỏ sẫm (núi lửa)
MAY_RONG = [dict(t=0, vi=[-50, 8, 56], nhin=[0, 26, 0], fov=64)]
MAY_VOM = [dict(t=0, vi=[-62, 3, 44], nhin=[0, 20, 0], fov=62)]   # thấp, thấy vòm sáng + đáy núi
MAY_DAI = [dict(t=0, vi=[-18, 12, 16], nhin=[2, 6, 0], fov=54)]
HN = dict(loai='dam-nguoi', tam=[-6.0, 1.0], n=40, r=2.4, dx=0.9, dz=1.8, huong=90)
QC = dict(quan_chung=10, quan_chung_mau=[[0.75, 0.18, 0.14], [0.95, 0.95, 0.97], [0.55, 0.42, 0.3], [0.8, 0.3, 0.3]])
VL_V = [-5.0, 3.0]; VH_V = [-5.7, 3.7]; CM_V = [-4.2, -1.2]
LVC_D = [-1.6, -0.8]; LPN_D = [-1.6, 0.9]; PNT_D = [2.6, 0.0]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **TT(), hu=[NUI([[0, 4, 264, 0, 260], [3.2, 6, 280, 0, 260]]), VOM(bay_sac=[[0.2, 1.0]])] + COT([0, 1, 2, 4, 5, 6, 7]), nv={}, may=MAY_RONG, hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Thuỷ tổ Nguyên Anh Phác Nam Tử của Huyền Đạo Tông giáng xuống, dùng núi đen nện hộ sơn đại trận Hằng Nhạc — khối bạch ngọc đầu tiên đã vỡ.')])
shot('s02', dai=2.6, **TT(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 29: Cường thế', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — PHÁ! PHÁ! PHÁ!
shot('s03', dai=3.0, **TT(), nv=dict(pnt=PNTd(bieucam_co=dict(angry=1.0, aa=0.6))), may=[cam('pnt', goc=-15, xa=0.8, fov=28)], hk=dict(loc='brightness(0.75)'), thoai=[pnt(0.2, 'Phá! Phá! Phá!', to=1.3)], am=dict(nhac='cang', nhac_to=0.4))
shot('s04', dai=4.6, **TT(), hu=[NUI([[0, 6, 300, 0, 260], [0.6, 4, 264, 0, 260], [1.1, 6, 290, 0, 260], [1.7, 4, 264, 0, 260], [2.2, 6, 290, 0, 260], [2.8, 4, 264, 0, 260], [4.6, 6, 285, 0, 260]]), VOM(bay_sac=[[0.6, 1.0], [1.7, 2.1], [2.8, 3.3]])] + COT([0, 1, 2, 4, 5, 6, 7]),
     nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, handR=[-0.3, 1.6, 0.4], fingR='palm'), tt(PNT_V, -90, t0=0.5, cao=PNT_CAO, handR=[-0.3, 0.9, 0.5], fingR='palm'), tt(PNT_V, -90, t0=1.0, cao=PNT_CAO, handL=[0.3, 1.6, 0.4], fingL='palm'), tt(PNT_V, -90, t0=1.6, cao=PNT_CAO, handL=[0.3, 0.9, 0.5], fingL='palm'), tt(PNT_V, -90, t0=2.1, cao=PNT_CAO, handR=[-0.3, 1.6, 0.4], fingR='palm'), tt(PNT_V, -90, t0=2.7, cao=PNT_CAO, handR=[-0.3, 0.9, 0.5], fingR='palm'))),
     may=MAY_VOM, hk=dict(rung=[[0.6, 0.4], [1.7, 0.4], [2.8, 0.5]], va=[[0.6, 0.15], [1.7, 0.15], [2.8, 0.2]], loc='brightness(0.75)'), am=dict(sfx=[['no', 0.6, 0.8], ['no', 1.7, 0.8], ['no', 2.8, 0.9]]))
shot('s05', dai=3.6, boicanh='trong-nha', gio='dem', bc={'cuaSang': '#3a2020', 'den': False, 'tuongTruoc': True}, hu=[dict(loai='ban', vi=[0.4, 0, -0.2], w=1.2, d=0.7, h=0.72)],
     nv=dict(b=dict(ma='dan-lang-1', hd=[dict(hd='quy', vi=[0.2, -0.2], huong=20)], bieucam_co=dict(surprised=0.7, sad=0.5)), m=dict(ma='dan-lang-2', hd=[dict(hd='quy', vi=[0.75, -0.1], huong=-20)], bieucam_co=dict(sad=0.8)), c=dict(ma='dan-lang-4', co=0.6, hd=[tt([0.5, 0.2], 0, drop=0.45, handL=[0.1, 0.95, 0.0], handR=[-0.1, 0.95, 0.0], fingL='palm', fingR='palm')], bieucam_co=dict(sad=1, blink=1))),
     may=[dict(t=0, vi=[0.9, 0.6, 1.6], nhin=[0.45, 0.45, -0.1], fov=44)], hk=dict(rung=[[0.6, 0.3], [2.2, 0.3]]), thoai=[dan(0.3, 'Dân các làng, trấn, huyện quanh đó — ai nấy sợ hãi nấp trong nhà.')], am=dict(sfx=[['no', 0.6, 0.3], ['no', 2.2, 0.3]]))
shot('s06', dai=3.6, boicanh='dau-lang', gio='dem', hu=[NUI([[0, 60, 330, -420, 260], [1.4, 58, 300, -420, 260], [3.6, 60, 320, -420, 260]], lua=-5)],
     nv=dict(g=dict(ma='dan-lang-3', hd=[dung([0, 0], 180), dung([0, 0], 160, t0=2.6, tu_huong=180, xoay=0.4)], nhin=[[0, [60, 60, -420]]], khong_chop=True, bieucam=[[0, dict(surprised=0.6)], [1.4, dict(surprised=1, sad=0.6)]])),
     may=[dict(t=0, vi=[0.9, 1.5, -1.6], nhin=[20, 30, -140], fov=58)], hk=dict(rung=[[1.4, 0.3]]), am=dict(sfx=[['no', 1.4, 0.4], ['go-duc', 2.8, 0.5]]))
shot('s07', dai=2.6, **TT(ngoc_vo=VO([0.4, 5])), hu=COT([0, 1, 2, 4, 6, 7]) + [dict(loai='va-cham', vi=[NGOC[5][0], 4, NGOC[5][1]], tu=0.4, co=2)], nv={}, may=[dict(t=0, vi=[NGOC[5][0] * 0.4, 4.5, NGOC[5][1] * 0.4], nhin=[NGOC[5][0], 4.2, NGOC[5][1]], fov=50)],
     hk=dict(va=[[0.4, 0.25]], rung=[[0.4, 0.3]]), am=dict(sfx=[['no', 0.4, 0.7], ['keng', 0.5, 0.5]]))
shot('s08', dai=2.4, **TT(ngoc_vo=VO([-5, 5])), hu=[dict(loai='loe-diem', vi=[NGOC[5][0], 6.4, NGOC[5][1]], tu=0.2, mau='do', co=0.12)], nv=dict(tc5=dict(ma=TCTL, mau=TC_MAU[5 % 6], hd=[dict(hd='roi', tu=[NGOC[5][0], 6.5, NGOC[5][1]], huong_roi=HUONG_NGOAI(NGOC[5]) + 180, t0=0.3)], bieucam=[[0, dict(aa=0.8, surprised=0.6)], [0.4, dict(blink=1)]])),
     may=[dict(t=0, vi=[NGOC[5][0] * 0.55, 5.5, NGOC[5][1] * 0.55 + 2], nhin=[NGOC[5][0], 5, NGOC[5][1]], fov=46)])
HL = [PNT_V[0] - 14, 300 - 234 + 16, 0]   # hồ lô trên đầu núi (gần đáy núi, phía PNT nhìn thấy)
shot('s09', dai=3.6, **TT(), hu=[NUI(), dict(loai='vat', ten='ho-lo-tia', vi=[PNT_V[0] - 1.2, PNT_CAO + 2.4, 0.3], co=6)], nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, handR=[-0.3, 1.5, 0.5], fingR='palm'), tt(PNT_V, -90, t0=1.4, cao=PNT_CAO, handR=[-0.05, 1.35, 0.3], fingR='chi', handL=[0.05, 1.35, 0.3], fingL='chi'), bieucam_co=dict(angry=0.6, aa=0.3))),
     may=[dict(t=0, vi=[PNT_V[0] - 4, PNT_CAO + 2.2, 2.2], nhin=[PNT_V[0] - 1, PNT_CAO + 2.2, 0.2], fov=40)], chu=[dict(text='Hồ lô đỏ tía', kieu='goc', tu=0.6, den=3.2)], hk=dict(loc='brightness(0.75)'))
shot('s10', dai=4.0, **TT(), hu=[NUI(lua=0.8), dict(loai='vat', ten='ho-lo-tia', vi=[HL[0], HL[1] + 60, 0], co=60), dict(loai='phun-khi', tu_vi=[HL[0], HL[1] + 66, 0], den_vi=[8, HL[1] + 20, 0], tu=0.4, den=3.0, mau=[0.6, 0.05, 0.05], mau2=[0.9, 0.25, 0.05], day=3, xoan=0.5)] + COT([0, 1, 2, 4, 6, 7]),
     nv={}, cham=[[0.6, 3.4, 0.5]], may=[dict(t=0, vi=[-40, 10, 60], nhin=[8, 60, 0], fov=66)], hk=dict(loc='brightness(0.75) sepia(0.2) saturate(1.3)'), am=dict(sfx=[['lua', 0.8, 0.7, 3.0]]))
shot('s11', dai=2.4, **TT(), nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, handR=[-0.2, 1.7, 0.5], fingR='palm'), bieucam_co=dict(angry=1.0, aa=0.7))), may=[cam('pnt', goc=-20, xa=0.8, fov=28)], hk=DO, thoai=[pnt(0.2, 'Phá!', to=1.3)])
shot('s12', dai=4.0, **TT(), hu=[NUI([[0, 8, 300, 0, 260], [0.4, 8, 305, 0, 260], [2.0, 4, 264, 0, 260], [4, 6, 272, 0, 260]], lua=-5), VOM(bay_sac=[[2.0, 2.6]], nut=2.0)] + COT([0, 1, 2, 4, 6, 7]),
     nv={}, cham=[[0.4, 2.6, 0.5]], may=MAY_VOM, hk=dict(DO, rung=[[2.0, 0.8]], va=[[2.0, 0.3]], loe=[[2.0, 0.2]]), am=dict(sfx=[['no', 2.0, 1.0], ['keng', 2.2, 0.5, 1.6]]))
shot('s13', dai=3.0, **TT(ngoc_vo=VO([-9, 5], [0.5, 1], [1.2, 6])), hu=[NUI(lua=-5), VOM(nut=-5)] + COT([0, 2, 4, 7]),
     nv=dict(**HAI_TO(), **TC_NGOC([2, 4]), tc1=dict(ma=TCTL, mau=TC_MAU[1], hd=[dict(hd='roi', tu=[NGOC[1][0], 6.5, NGOC[1][1]], huong_roi=HUONG_NGOAI(NGOC[1]) + 180, t0=0.6)]), tc6=dict(ma=TCTL, mau=TC_MAU[0], hd=[dict(hd='roi', tu=[NGOC[6][0], 6.5, NGOC[6][1]], huong_roi=HUONG_NGOAI(NGOC[6]) + 180, t0=1.3)])),
     may=MAY_DAI, hk=dict(DO, va=[[0.5, 0.2], [1.2, 0.2]], rung=[[0.5, 0.3], [1.2, 0.3]]), am=dict(sfx=[['no', 0.5, 0.7], ['no', 1.2, 0.7]]))
V13 = VO([-9, 5], [-9, 1], [-9, 6])
RUN = lambda: dict(handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.3], fingR='chi', fingL='chi')
DAO = dict(handR=[0.012, 0.01, 0, 11], handL=[-0.012, 0.01, 0, 11])
shot('s14', dai=4.6, **TT(ngoc_vo=V13), hu=[NUI(lua=-5), VOM(nut=-5)] + COT([0, 2, 4, 7]),
     nv=dict(lvc=dict(ma=LVC, hd=[dict(NGOI_NGOC(0), p=RUN(), dao=DAO)], bieucam_co=dict(angry=0.8, sad=0.6)), lpn=dict(ma=LPN, hd=[dict(NGOI_NGOC(7), p=RUN(), dao=DAO)], bieucam_co=dict(angry=0.9, sad=0.5)),
         tc2=dict(ma=TCTL, mau=TC_MAU[2], hd=[dict(NGOI_NGOC(2), p=RUN(), dao=DAO)], bieucam_co=dict(sad=1, angry=0.5)), tc4=dict(ma=TCTL, mau=TC_MAU[4], hd=[dict(NGOI_NGOC(4), p=RUN(), dao=DAO)], bieucam_co=dict(sad=1, angry=0.5))),
     may=[dict(t=0, vi=[13.5, 8.2, 0], nhin=[9.2, 7.4, 0], fov=54)], hk=DO, thoai=[dan(0.6, 'Còn bốn khối bạch ngọc — và họ đã sắp tới cực hạn.')])
# ĐOẠN C — NỘI MÔN TỚI
shot('s15', dai=3.6, **TT(), hu=[NUI(lua=-5), VOM(nut=-5)], nv=dict(cm=dict(ma=CM, hd=[dict(hd='dung-kiem', duong=[[0, -38, 3.0, 0], [3.6, -20, 3.4, 0]], lech=90)], bieucam_co=dict(angry=0.6)),
     **{f'd{i}': dict(ma=['de-tu-hnp', 'nu-de-tu', VT, 'de-tu-hnp'][i % 4], hd=[dict(hd='dung-kiem', duong=[[0, -42 - (i % 4) * 1.5, 2.6 + (i // 4) * 0.4, (i // 4) * 0.9 - 1.0], [3.6, -24 - (i % 4) * 1.5, 3.0 + (i // 4) * 0.4, (i // 4) * 0.9 - 1.0]], lech=90)], nhin=[[0, [20, 40, 0]]], bieucam_co=dict(surprised=0.8, sad=0.4)) for i in range(12)}),
     may=[dict(t=0, vi=[-30, 6, 14], nhin=[-38, 4, 0], fov=54, den=dict(nhin=[-22, 5, 0]))], hk=DO)
shot('s16', dai=3.0, **TT(), hu=[HN], **QC, nv=dict(vl=dict(ma=VL, hd=[tt(VL_V, 70, handR=[-0.2, 0.95, 0.1], fingR='fist', head=[-0.45, 0, 0])], cam=VLC, nhin=[[0, [PNT_V[0], PNT_CAO + 2, 0]]], khong_chop=True, bieucam_co=dict(surprised=0.7, sad=0.3))),
     may=[cam(goc=-25, xa=0.8, fov=28)], hk=DO, thoai=[nghi(0.4, 'Đây… là Nguyên Anh…')])
shot('s17', dai=4.0, **TT(), hu=[HN], **QC, nv=dict(vh=dict(ma=VH, hd=[di([-6.4, 4.4], VH_V, 0.8, 2.6), dung(VH_V, 60, t0=2.6)], nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.9, blink=0.3)), vl=dict(ma=VL, hd=[dung(VL_V, 70)], cam=VLC)),
     may=[dict(t=0, vi=[-3.6, 1.6, 5.2], nhin=[-5.5, 1.4, 3.6], fov=40)], hk=DO)
shot('s18', dai=2.4, **TT(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 70)], cam=VLC, nhin=[[0, 'nv:vh'], [1.2, [PNT_V[0], PNT_CAO + 2, 0]]], bieucam_co=dict(angry=0.3)), vh=dict(ma=VH, hd=[dung(VH_V, 60)])), may=[cam(goc=-30, xa=0.75, fov=28)], hk=DO)
shot('s19', dai=5.6, **TT(), nv=dict(pnt=PNTd(bieucam_co=dict(angry=0.4, sad=0.2))), may=[cam('pnt', goc=20, xa=0.8, fov=28)], hk=DO,
     thoai=[pnt(0.3, 'Đại trận này ngoan cường ngoài dự liệu. Nếu có Nguyên Anh trấn giữ — nó không chỉ thủ, mà còn công kích đáng sợ.', nghi=True)])
shot('s19b', dai=1.0, **TT('may-xam'), hu=[VOM(tu=-5, bay_sac=[[0, 1]])],
     nv={}, may=MAY_RONG, hk=dict(fade_vao=0.2, fade_ra=0.2, loc='sepia(0.5) brightness(1.1)'))
# ĐOẠN D — LỜI QUA LẠI
BON = lambda **k: dict(lvc=dict(dict(ma=LVC, hd=[dict(NGOI_NGOC(0), p=RUN(), dao=DAO)], bieucam_co=dict(angry=0.6, sad=0.6)), **k), lpn=dict(ma=LPN, hd=[dict(NGOI_NGOC(7), p=RUN(), dao=DAO)], bieucam_co=dict(angry=0.9)))
shot('s20', dai=3.0, **TT(ngoc_vo=V13), hu=COT([0, 7]), nv=dict(BON(bieucam_co=dict(sad=1, angry=0.5))), may=[cam('lvc', goc=-20, xa=0.7, fov=28)], hk=DO)
shot('s21', dai=5.6, **TT(ngoc_vo=V13), hu=COT([0, 7]), nv=dict(BON(nhin=[[0, [PNT_V[0], PNT_CAO + 2, 0]]])), may=[dict(t=0, vi=[NGOC[0][0] - 1.6, 7.4, NGOC[0][1] + 1.4], nhin=[NGOC[0][0], 7.4, NGOC[0][1]], fov=34)], hk=DO,
     thoai=[lvc(0.3, 'Phác Nam Tử tiền bối! Huyền Đạo Tông và Hằng Nhạc xưa nay giao hảo — tiền bối thật muốn đuổi cùng giết tận sao?', to=1.15)])
shot('s22', dai=7.6, **TT(), nv=dict(pnt=PNTd(bieucam_co=dict(relaxed=0.4, happy=0.2))), may=[cam('pnt', goc=-25, xa=1.1, fov=30)], hk=DO,
     thoai=[pnt(0.3, 'Lưu Văn Cử — năm trăm năm không gặp. Tiểu bối năm xưa, nay đã thành trụ cột của Hằng Nhạc, tới được Kết Đan. Ngươi cũng là hậu nhân cố nhân — trận hộ sơn mà huỷ thì tiếc. Ngươi tự mở trận ra — mọi chuyện đều dễ nói.')])
shot('s23', dai=2.6, **TT(ngoc_vo=V13), hu=COT([0, 7]), nv=dict(lvc=dict(ma=LVC, hd=[dict(NGOI_NGOC(0), p=dict(handR=[-0.1, 1.0, 0.3], handL=[0.1, 1.0, 0.3], fingR='relax', fingL='relax'))], bieucam_co=dict(sad=0.7), khong_chop=True)), may=[cam('lvc', goc=25, xa=0.6, fov=26)], hk=DO)
shot('s24', dai=3.6, **TT(ngoc_vo=V13), hu=COT([0, 7]), nv=dict(lpn=dict(ma=LPN, hd=[dict(NGOI_NGOC(7), p=RUN(), dao=DAO)], khong_chop=True, bieucam_co=dict(angry=1.0))), may=[cam('lpn', goc=-20, xa=0.6, fov=26)], hk=DO,
     thoai=[lpn(0.3, 'Phác Nam Tử tiền bối — thứ khó tuân lệnh!', to=1.2)])
shot('s25', dai=4.0, boicanh='thuong-tung', gio='dem', bc=dict(cau=True, ngoc_sang=-5), dienanh=DA, nv=dict(pnt=dict(ma=PNT, co=1.35, hd=[dict(hd='cuoi-lon', vi=PNT_V, huong=-90, cao=PNT_CAO), dung(PNT_V, -90, 'sau', cao=PNT_CAO, t0=1.8)], bieucam=[[1.8, dict(angry=1.0)]])), may=[cam('pnt', goc=20, xa=1.0, fov=30)], hk=DO,
     thoai=[pnt(1.9, 'Thôi! Trận hộ sơn — phá cho ta!', to=1.2)], am=dict(sfx=[['cuoi-xa', 0.2, 0.5]]))
# ĐOẠN E — ÉP NÚI
shot('s26', dai=3.6, **TT(ngoc_vo=V13), hu=[NUI([[0, 8, 300, 0, 260], [2.4, 8, 360, 0, 260], [3.6, 8, 362, 0, 260]], lua=-5), VOM(nut=-5)] + COT([0, 2, 4, 7]),
     nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, handR=[-0.25, 1.9, 0.3], fingR='palm', handL=[0.25, 1.9, 0.3], fingL='palm'), tt(PNT_V, -90, t0=2.4, cao=PNT_CAO, spine=[-0.2, 0, 0], head=[-0.15, 0, 0]), bieucam=[[2.4, dict(angry=0.6, blink=0.5)]])),
     may=[dict(t=0, vi=[PNT_V[0] - 8, PNT_CAO - 2, 12], nhin=[PNT_V[0], PNT_CAO + 3, 0], fov=54, den=dict(nhin=[PNT_V[0] - 2, PNT_CAO + 8, 0]))], hk=DO)
shot('s27', dai=3.6, **TT(), hu=[NUI([[0, 8, 362, 0, 260]], lua=-5), dict(loai='phun-khi', nv='pnt', den_vi=[10, 140, 0], tu=0.4, den=3.6, mau=[0.7, 0.45, 1.0], mau2=[1, 0.95, 1], day=2.4, xoan=2)],
     nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, spine=[-0.2, 0, 0], head=[-0.3, 0, 0]), bieucam_co=dict(aa=1, angry=0.7))), cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[PNT_V[0] - 1.5, PNT_CAO + 1.0, 6], nhin=[PNT_V[0] - 3, PNT_CAO + 5, 0], fov=54)], hk=DO, am=dict(sfx=[['gam', 0.4, 0.8]]))
shot('s28', dai=4.0, **TT(ngoc_vo=V13), hu=[NUI([[0, 8, 362, 0, 260], [4, 8, 1100, 0, 260]], phinh=[0.6, 3.2, 3.5], lua=-5), VOM(nut=-5)] + COT([0, 2, 4, 7]), nv={}, cham=[[0.6, 3.2, 0.5]],
     may=[dict(t=0, vi=[-60, 8, 70], nhin=[0, 80, 0], fov=66, den=dict(vi=[-80, 8, 94], nhin=[0, 120, 0], fov=72))], hk=dict(loc='brightness(0.55) sepia(0.35) saturate(1.5) hue-rotate(-15deg)'), am=dict(sfx=[['gam', 0.6, 0.6], ['lua', 0.6, 0.6, 3.4]]))
TO = [[0, 8, 1100, 0, 910]]   # núi đã phình thêm (co 910): đáy = y − 819 → chạm vòm ở y ≈ 849
TOI = dict(loc='brightness(0.5) sepia(0.35) saturate(1.5) hue-rotate(-15deg)')
shot('s29', dai=4.0, **TT(), hu=[NUI(TO, lua=-5)], nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, handR=[-0.1, 1.75, 0.5], fingR='chi', handL=[0.1, 1.75, 0.5], fingL='chi'), bieucam_co=dict(angry=0.9))), may=[cam('pnt', goc=-30, xa=1.2, fov=32)], hk=TOI,
     chu=[dict(text='Lạc — rơi xuống', kieu='goc', tu=1.0, den=3.8)], thoai=[pnt(0.4, 'Lạc!', to=1.3)])
shot('s30', dai=4.6, **TT(ngoc_vo=V13), hu=[NUI([[0, 8, 849, 0, 910], [4.6, 8, 846, 0, 910]], lua=-5), VOM(nut=-5, bay_sac=[[3.8, 4.4]])] + COT([0, 2, 4, 7]), nv={}, cham=[[0, 4.6, 0.6]], may=MAY_VOM, hk=dict(TOI, rung=[[3.8, 0.3]]), am=dict(sfx=[['gam', 0.2, 0.5, 4.0], ['keng', 3.8, 0.6]]))
shot('s31', dai=2.6, **TT(ngoc_vo=VO([-9, 5], [-9, 1], [-9, 6], [0.4, 2])), hu=COT([0, 4, 7]) + [dict(loai='va-cham', vi=[NGOC[2][0], 4, NGOC[2][1]], tu=0.4, co=2)],
     nv=dict(tc2=dict(ma=TCTL, mau=TC_MAU[2], hd=[dict(hd='roi', tu=[NGOC[2][0], 6.5, NGOC[2][1]], huong_roi=HUONG_NGOAI(NGOC[2]) + 180, t0=0.5)])), may=[dict(t=0, vi=[NGOC[2][0] * 0.4, 4.5, NGOC[2][1] * 0.4 - 1], nhin=[NGOC[2][0], 4.6, NGOC[2][1]], fov=52)], hk=dict(TOI, va=[[0.4, 0.25]]), am=dict(sfx=[['no', 0.4, 0.7], ['keng', 0.5, 0.5]]))
V31 = VO([-9, 5], [-9, 1], [-9, 6], [-9, 2])
shot('s32', dai=3.6, **TT(ngoc_vo=VO([-9, 5], [-9, 1], [-9, 6], [-9, 2], [1.2, 4])), hu=[NUI([[0, 8, 846, 0, 910], [3.6, 8, 843, 0, 910]], lua=-5), VOM(nut=-5)] + COT([0, 7]),
     nv=dict(**HAI_TO(bieucam_co=dict(angry=1.0, sad=0.7)), tc4=dict(ma=TCTL, mau=TC_MAU[4], hd=[dict(NGOI_NGOC(4), p=RUN()), dict(hd='roi', tu=[NGOC[4][0], 6.5, NGOC[4][1]], huong_roi=HUONG_NGOAI(NGOC[4]) + 180, t0=1.3)])),
     cham=[[0, 3.6, 0.6]], may=MAY_DAI, hk=dict(TOI, rung=[[1.2, 0.4]]), am=dict(sfx=[['gam', 0.2, 0.5, 3.4], ['no', 1.2, 0.6]]))
V32 = VO([-9, 5], [-9, 1], [-9, 6], [-9, 2], [-9, 4])
shot('s33', dai=2.6, **TT(), hu=[NUI(TO, lua=-5)], nv=dict(pnt=PNTd(tt(PNT_V, -90, cao=PNT_CAO, handR=[-0.1, 1.2, 0.6], fingR='chi', handL=[0.1, 1.2, 0.6], fingL='chi', spine=[0.15, 0, 0]), bieucam_co=dict(angry=1.0, aa=0.8))), may=[cam('pnt', goc=-10, xa=0.7, fov=26)], hk=dict(TOI, va=[[0.3, 0.2]]),
     thoai=[pnt(0.2, 'PHÁ!', to=1.4)])
shot('s34', dai=3.6, **TT(ngoc_vo=V32), hu=[NUI([[0, 8, 843, 0, 910], [2.8, 8, 834, 0, 910]], lua=-5), VOM(nut=-5, bay_sac=[[0.4, 2.8]]), dict(loai='bui-no', vi=[-4, 0, 3], tu=0.6, co=3), dict(loai='bui-no', vi=[3, 0, -5], tu=0.8, co=3)] + COT([0, 7]),
     nv={}, cham=[[0.4, 2.8, 0.5]], may=[dict(t=0, vi=[-24, 6, 20], nhin=[0, 4, 0], fov=60, den=dict(vi=[-24, 9, 20]))], hk=dict(TOI, rung=[[0.4, 1.2]]), am=dict(sfx=[['no', 0.4, 0.9], ['go-duc', 0.8, 0.6, 2.8]]))
shot('s35', dai=4.6, **TT(ngoc_vo=V32), hu=[NUI([[0, 8, 834, 0, 910], [4.6, 8, 826, 0, 910]], lua=-5), VOM(nut=-5), dict(loai='bui-no', vi=[-8, 0, 8], tu=0.6, co=4), dict(loai='bui-no', vi=[8, 0, -8], tu=1.0, co=4), dict(loai='bui-no', vi=[0, 0, 12], tu=1.4, co=4)] + COT([0, 7]),
     nv={}, cham=[[0.6, 3.8, 0.5]], may=[dict(t=0, vi=[-46, -4, 50], nhin=[0, 0, 0], fov=60, den=dict(vi=[-46, 8, 50], nhin=[0, -6, 0]))], hk=dict(TOI, rung=[[0.6, 2.0]]), thoai=[dan(1.2, 'Cả ngọn núi bị ép lún xuống mấy chục trượng.')], am=dict(sfx=[['no', 0.6, 0.8], ['go-duc', 1.0, 0.6, 3.4]]))
shot('s36', dai=4.0, **TT(ngoc_vo=V32, cau_gay=0.6), hu=[NUI([[0, 8, 826, 0, 910]], lua=-5), VOM(nut=-5)], nv={}, cham=[[0.6, 3.2, 0.5]], may=[dict(t=0, vi=[-26, 8, 26], nhin=[-26, 0, 0], fov=54)], hk=dict(TOI, rung=[[0.6, 0.4]]), am=dict(sfx=[['no', 0.6, 0.7], ['go-duc', 1.0, 0.5, 3.0]]))
shot('s37', dai=3.6, **TT('may-xam', ngoc_vo=V32, cau_gay=-9), hu=[NUI([[0, 8, 826, 0, 910], [3.6, 8, 822, 0, 910]], lua=-5), VOM(nut=-5, vo=0.4)] + COT([0, 7]), nv={}, cham=[[0.4, 3.0, 0.5]], may=MAY_VOM,
     hk=dict(va=[[0.4, 0.3]], loc='brightness(0.7)'), am=dict(sfx=[['keng', 0.4, 0.8, 3.0], ['no', 0.45, 0.6]]))
VHET = VO([-9, 5], [-9, 1], [-9, 6], [-9, 2], [-9, 4], [0.4, 0], [0.5, 7])
shot('s38', dai=2.6, **TT('may-xam', ngoc_vo=VHET, cau_gay=-9), hu=[dict(loai='va-cham', vi=[NGOC[0][0], 4, NGOC[0][1]], tu=0.4, co=2.5), dict(loai='va-cham', vi=[NGOC[7][0], 4, NGOC[7][1]], tu=0.5, co=2.5)],
     nv=dict(lvc=dict(ma=LVC, hd=[NGOI_NGOC(0), dict(hd='bi-day', t0=0.4, vi=NGOC[0], huong=90, den=[LVC_D[0] + 4, LVC_D[1]], bay=1.6, cao=1.5, nen=6.5)]), lpn=dict(ma=LPN, hd=[NGOI_NGOC(7), dict(hd='bi-day', t0=0.5, vi=NGOC[7], huong=90, den=[LPN_D[0] + 4, LPN_D[1]], bay=1.6, cao=1.5, nen=6.5)])),
     may=[dict(t=0, vi=[2, 5, 0], nhin=[9.2, 5.5, 0], fov=60)], hk=dict(va=[[0.4, 0.25]], rung=[[0.4, 0.4]], loc='brightness(0.75)'), am=dict(sfx=[['no', 0.4, 0.8], ['no', 0.5, 0.8]]))
NGA = lambda: dict(lvc=dict(ma=LVC, hd=[dict(hd='ngoi-bet', vi=LVC_D, huong=90)], bieucam_co=dict(sad=0.9, angry=0.3)), lpn=dict(ma=LPN, hd=[dict(hd='ngoi-bet', vi=LPN_D, huong=80)], bieucam_co=dict(sad=0.7, angry=0.7)))
TTS = lambda **bc: TT('may-xam', ngoc_vo=VHET, cau_gay=-9, **bc)
shot('s39', dai=3.6, **TTS(), hu=[dict(loai='loe-diem', vi=[LVC_D[0] + 0.1, 1.15, LVC_D[1]], tu=0.2, mau='do', co=0.04)], nv=NGA(), may=[dict(t=0, vi=[0.6, 1.2, 0.2], nhin=[-1.6, 0.9, 0.0], fov=44)], hk=dict(loc='brightness(0.75)'))
# ĐOẠN F — CƯỜNG THẾ
UY = dict(loai='dam-nguoi', tam=[-6.0, 1.0], n=40, r=2.4, dx=0.9, dz=1.8, huong=90, hd='quy')
shot('s40', dai=3.6, **TTS(), hu=[NUI([[0, 8, 860, 0, 910]]), UY], **QC, nv=dict(pnt=dict(ma=PNT, co=1.35, hd=[dict(hd='dung-kiem', duong=[[0, PNT_V[0], PNT_CAO, 0], [2.4, PNT_D[0], 0.6, PNT_D[1]], [3.6, PNT_D[0], 0.6, PNT_D[1]]], lech=-90)]), **NGA()),
     may=[dict(t=0, vi=[-10, 4, 14], nhin=[2, 4, 0], fov=60)], hk=dict(loc='brightness(0.7)'), am=dict(sfx=[['gam', 0.4, 0.3, 3.0]]))
PNTs = lambda *hd, **k: dict(dict(ma=PNT, co=1.35, hd=list(hd) or [dung(PNT_D, -90, 'sau', cao=0.6)], bieucam_co=dict(angry=0.5)), **k)
shot('s41', dai=7.0, **TTS(), hu=[NUI([[0, 8, 860, 0, 910]])], nv=dict(pnt=PNTs()), may=[cam('pnt', goc=-25, xa=1.1, fov=30)], hk=dict(loc='brightness(0.7)'),
     thoai=[pnt(0.3, 'Mấy thuỷ tổ Nguyên Anh của Hằng Nhạc các ngươi — đã chết hết trong cuộc tranh đoạt tu chân tinh vực ngoại. Sơn môn này — các ngươi giữ không nổi. Thay vì để kẻ khác cướp — chi bằng cho Huyền Đạo Tông ta.')])
shot('s42', dai=3.0, **TTS(), nv=dict(lvc=dict(ma=LVC, hd=[dict(hd='ngoi-bet', vi=LVC_D, huong=90), dict(hd='quy', vi=LVC_D, huong=90, t0=0.8)], bieucam_co=dict(sad=0.9))), may=[cam('lvc', goc=25, xa=1.1, fov=32)], hk=dict(loc='brightness(0.72)'),
     thoai=[lvc(0.6, 'Tiền bối — xin nể tình hai phái…')])
shot('s43', dai=4.0, **TTS(), hu=[NUI([[0, 8, 860, 0, 910]])], nv=dict(pnt=PNTs(bieucam_co=dict(angry=1.0))), may=[cam('pnt', goc=-10, xa=0.7, fov=26)], hk=dict(loc='brightness(0.7)', va=[[0.3, 0.2]]),
     thoai=[pnt(0.3, 'Cút! Không được mang theo thứ gì! Lảm nhảm thêm nữa — lão phu không ngại diệt môn Hằng Nhạc!', to=1.25)], am=dict(sfx=[['gam', 0.6, 0.5]]))
shot('s44', dai=2.4, **TTS(), nv=dict(lpn=dict(ma=LPN, hd=[dict(hd='quy', vi=LPN_D, huong=80)], bieucam=[[0, dict(angry=1.0, aa=0.4)], [1.2, dict(angry=0.8)]]), lvc=dict(ma=LVC, hd=[dict(hd='quy', vi=LVC_D, huong=90), tt(LVC_D, 20, t0=0.8, drop=0.5, handL=[0.35, 1.0, 0.35], fingL='cam')], bieucam_co=dict(sad=0.8))),
     may=[dict(t=0, vi=[0.4, 1.2, 0.2], nhin=[-1.6, 0.9, 0.05], fov=40)], hk=dict(loc='brightness(0.72)'))
shot('s45', dai=7.0, **TTS(), nv=dict(lvc=dict(ma=LVC, hd=[dict(hd='quy', vi=LVC_D, huong=90, tay='om-quyen')], bieucam_co=dict(sad=0.9))), may=[cam('lvc', goc=-25, xa=1.0, fov=30)], hk=dict(loc='brightness(0.72)'),
     thoai=[lvc(0.3, 'Vãn bối tuân lệnh. Nhưng Hằng Nhạc phong là sơn môn nghìn năm — vãn bối không có quyền tặng; chỉ có thể ước hẹn cho mượn. Ngày sau nếu…')])
shot('s46', dai=4.0, **TTS(), nv=dict(pnt=PNTs(bieucam_co=dict(happy=0.5, angry=0.3))), may=[cam('pnt', goc=20, xa=0.7, fov=26)], hk=dict(loc='brightness(0.72)'),
     thoai=[pnt(0.3, 'Mượn? Được — vậy cho Huyền Đạo Tông ta mượn mười vạn năm đi.')], am=dict(sfx=[['cuoi-xa', 0.2, 0.3]]))
shot('s47', dai=3.6, **TTS(), hu=[HN], **QC, nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 70)], cam=VLC, bieucam_co=dict(angry=0.3)), vh=dict(ma=VH, hd=[dung(VH_V, 60)], bieucam_co=dict(sad=0.8)), vt=dict(ma=VT, hd=[tt([-6.2, -1.6], 80, head=[0.5, 0, 0])], bieucam_co=dict(sad=0.7, angry=0.5))),
     may=[dict(t=0, vi=[-2.6, 1.7, 1.2], nhin=[-6.0, 1.3, 1.2], fov=48)], hk=dict(loc='brightness(0.72)'))
shot('s48', dai=3.0, **TTS(), nv=dict(a=dict(ma='de-tu-hnp', hd=[dung([-5.6, -0.2], 80)], nhin=[[0, 'nv:pnt'], [1.0, 'nv:b'], [2.0, 'nv:pnt']], bieucam_co=dict(happy=0.2)), b=dict(ma='nu-de-tu', hd=[dung([-5.8, 0.6], 100)], nhin=[[0, 'nv:a'], [1.4, 'nv:pnt']]), pnt=PNTs()),
     may=[dict(t=0, vi=[-4.2, 1.6, 0.0], nhin=[-5.7, 1.5, 0.2], fov=40)], hk=dict(loc='brightness(0.72)'))
shot('s49', dai=5.0, **TTS(), nv=dict(pnt=PNTs(tt(PNT_D, -100, cao=0.6, handR=[-0.2, 1.3, 0.55], fingR='chi')), cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')])), may=[cam('pnt', goc=-30, xa=1.3, fov=32)], hk=dict(loc='brightness(0.72)'),
     thoai=[pnt(0.3, 'Ngươi — để Tử Nhạc tiên kiếm lại. Thanh kiếm ấy — Âu Dương sư điệt của ta ưng rồi.')])
KIEM_TIM = [['kiem-tien', 'leftHand', dict(pos=[0, 0, 0.05])]]
shot('s50', dai=3.6, **TTS(), nv=dict(cm=dict(ma=CM, hd=[tt(CM_V, 80, handR=[-0.2, 0.95, 0.1], fingR='fist'), tt(CM_V, 120, t0=1.6, handR=[-0.2, 0.95, 0.1], fingR='fist')], cam=KIEM_TIM, nhin=[[1.6, [-1.6, 0.8, 0]]], khong_chop=True, bieucam_co=dict(angry=0.8, sad=0.6))), may=[cam('cm', goc=-20, xa=0.7, fov=28)], hk=dict(loc='brightness(0.72)'))
shot('s51', dai=2.6, **TTS(), nv=dict(lvc=dict(ma=LVC, hd=[dict(hd='quy', vi=LVC_D, huong=90, p=dict(head=[0.4, 0, 0]))], bieucam_co=dict(sad=1)), lpn=dict(ma=LPN, hd=[dict(hd='quy', vi=LPN_D, huong=80, p=dict(head=[0.35, 0, 0]))], bieucam_co=dict(sad=0.7, angry=0.6))),
     may=[dict(t=0, vi=[0.4, 1.2, 0.2], nhin=[-1.6, 0.8, 0.05], fov=40)], hk=dict(loc='brightness(0.72)'))
shot('s52', dai=3.6, **TTS(),
     nv=dict(cm=dict(ma=CM, hd=[tt(CM_V, 80, handL=[0.2, 0.9, 0.2], fingL='cam'), tt(CM_V, 80, t0=1.2, handL=[0.15, 1.2, 0.55], fingL='cam'), tt(CM_V, 80, t0=2.2, handL=[0.2, 0.95, 0.5], fingL='palm')], cam=KIEM_TIM, bieucam=[[0, dict(sad=0.8, blink=0.6)], [1.2, dict(angry=0.6, sad=0.6)]])),
     may=[cam('cm', bo='nguc', goc=30, xa=1.5, fov=34)], hk=dict(loc='brightness(0.72)'), am=dict(sfx=[['keng', 2.6, 0.4]]))
shot('s53', dai=2.6, **TTS(), hu=[dict(loai='vat-bay', ten='kiem-tien', duong=[[0.3, -3.0, 0.65, -0.9], [1.0, 2.3, 2.3, 0.2]], xoay=6)],
     nv=dict(pnt=PNTs(tt(PNT_D, -100, cao=0.6, handR=[-0.2, 1.3, 0.5], fingR='palm'), tt(PNT_D, -100, t0=1.0, cao=0.6, handR=[-0.15, 1.2, 0.45], fingR='cam'), cam=[['kiem-tien', 'rightHand', dict(pos=[0, 0, 0.05])]])),
     may=[cam('pnt', bo='tayP', goc=-40, xa=1.2, fov=36)], am=dict(sfx=[['vut', 0.3, 0.4]]))
shot('s54', dai=4.0, **TTS(), hu=[dict(loai='rong-tim', tam=[4, 12, 0], r=9, tu=0.6, gam=3.0)], nv=dict(pnt=PNTs(tt(PNT_D, -100, cao=0.6, handR=[-0.15, 1.5, 0.45], fingR='cam'), cam=[['kiem-tien', 'rightHand', dict(pos=[0, 0, 0.05])]])), cham=[[0.6, 3.4, 0.5]],
     may=[dict(t=0, vi=[-6, 2.0, 10], nhin=[2.6, 3, 0], fov=58, den=dict(nhin=[3, 10, 0]))], hk=dict(loc='brightness(0.8) hue-rotate(15deg)'), am=dict(sfx=[['gam', 0.8, 0.7, 3.0]]))
shot('s55', dai=3.0, **TTS(), hu=[dict(loai='rong-tim', tam=[4, 12, 0], r=9, tu=-6)], nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 70)], cam=VLC, nhin=[[0, [4, 12, 0]], [1.6, 'nv:pnt']], khong_chop=True, bieucam_co=dict(angry=0.3, relaxed=0.2))), may=[cam(goc=-20, xa=0.7, fov=28)], hk=dict(loc='brightness(0.8) hue-rotate(15deg)'))
S[-1]['nv']['pnt'] = PNTs()
shot('s56', dai=3.6, **TTS(), hu=[dict(loai='rong-tim', tam=[4, 12, 0], r=9, tu=-6, gam=0.6)], nv=dict(pnt=PNTs(cam=[['kiem-tien', 'rightHand', dict(pos=[0, 0, 0.05])]], bieucam=[[0.8, dict(surprised=0.4, angry=0.6)]])), may=[dict(t=0, vi=[-8, 3, 12], nhin=[3, 7, 0], fov=60)],
     chu=[dict(text='Tập sau: Ba ngả đường', kieu='giua', tu=2.2, den=3.6)], hk=dict(fade_ra=0.5, loc='brightness(0.8) hue-rotate(15deg)'), am=dict(sfx=[['gam', 0.6, 0.8]], nhac='cang', nhac_to=0.45))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-29', tieu_de='Tiên Nghịch — Tập 29: Cường thế', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
