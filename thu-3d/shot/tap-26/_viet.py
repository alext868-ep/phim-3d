# Sinh shot Tập 26 "Ngưng Khí mười bốn tầng" (Chương 51) theo kich-ban/tap-26.md. Chạy: python shot/tap-26/_viet.py
# Bối cảnh: 'thuong-tung' (thạch đài (0,·,0) cao 0.6; Hằng Nhạc TRÁI x −7…−5, Huyền Đạo Tông PHẢI x 5…7) · 'hnp-khu' (dãy nhà nội môn cũ) · 'trong-nha' (gian nhà cũ, bụi) · 'mong-canh' tối (Tư Đồ Nam)
import json, os, sys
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
def nghi(at, text): return noi('vl', 'vl', at, text, nghi=True)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
TD = lambda *nv, mo='hai-nguoi', **k: dict(tu_dong='doi-thoai', nv=list(nv), mo=mo, **k)
VL, TON, CM, AD, CB, TC, TYH, VT, TH2, CHU = ('vuong-lam-20t-ao-do', 'ton-dai-tru', 'chuong-mon', 'au-duong', 'trung-nien-huyen-dao', 'truong-cuong', 'tu-y-hnp', 'vuong-trac-21t', 'ton-hao', 'chu-su-ty')
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
DA = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
TT = lambda gio='may-xam', **bc: dict(boicanh='thuong-tung', gio=gio, bc=bc, dienanh=DA)
VN = dict(loai='vet-nut', vi=[4.6, 0.61, 0.6], huong=180, dai=16, tu=-5, toc=0.1)
HN = dict(loai='dam-nguoi', tam=[-6.2, 1.0], n=36, r=2.2, dx=0.8, dz=1.6, huong=90)
HD = dict(loai='dam-nguoi', tam=[6.2, 1.0], n=30, r=2.2, dx=0.8, dz=1.6, huong=-90)
QC = dict(quan_chung=10, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14], [0.5, 0.2, 0.62]])
VL_V = [-5.2, 3.2]; TON_V = [-5.0, 2.4]; CM_V = [-5.2, -1.6]; AD_V = [5.2, -1.6]
CB_D = [1.6, 0.0]; TC_D = [-1.6, 0.0]
CB0 = lambda **k: dict(ma=CB, hd=[dung(CB_D, -90, 'sau', cao=0.6, **k)], bieucam_co=dict(happy=0.3, angry=0.3))
MX = lambda **k: dict(loai='mang-xa', nv='cb', tam=[0, 0, -3], r=6, cao=12, **k)
MAY_DAI = [dict(t=0, vi=[0, 2.6, 8.5], nhin=[0, 1.6, 0], fov=46)]
RET_BAY = lambda t0=0: dict(loai='ret', duong=[[t0, -30, 30, -40], [t0 + 3, 0, 10, -6], [t0 + 4, 2, 6, -2]], co=1.2, dot=48)

shot('s01', dai=3.0, **TT(), hu=[VN, dict(loai='bui-no', vi=[0, 0.6, 0.4], tu=0.2, co=1.0)], nv=dict(cb=dict(ma=CB, hd=[dung([4.6, 0.6], -90, 'sau')])), may=[dict(t=0, vi=[0, 6, 9], nhin=[0, 0.6, 0.4], fov=52)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Người trung niên vô danh của Huyền Đạo Tông bẻ gãy phi kiếm của ngũ sư huynh Lữ Tung, rồi giậm chân một cái — nói rằng Hằng Nhạc chẳng qua cũng chỉ thế.')])
shot('s02', dai=2.6, **TT(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 26: Ngưng Khí mười bốn tầng', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
shot('s03', dai=3.0, **TT(), hu=[VN, dict(loai='bui-no', vi=[1.6, 0.6, 0], tu=0.5, co=0.6)], nv=dict(cb=dict(ma=CB, hd=[dict(hd='dung-kiem', duong=[[0, 4.6, 0, 0.6], [0.5, 1.6, 0.6, 0.0], [3, 1.6, 0.6, 0.0]], lech=-90)])), may=MAY_DAI, hk=dict(tan_anh=[[0, 0.5]], va=[[0.5, 0.2]]), am=dict(sfx=[['vut-nhanh', 0.1, 0.5, 0.4]]))
shot('s04', dai=4.0, **TT(), hu=[VN], nv=dict(cb=CB0()), may=[dict(t=0, vi=[0.4, 0.9, 1.0], nhin=[1.6, 1.9, 0.0], fov=40)], chu=[dict(text='Chu Bằng — đại đệ tử Huyền Đạo Tông', kieu='goc', tu=0.3, den=3.6)],
     thoai=[noi('cbg', 'cb', 0.4, 'Nội môn đệ tử các ngươi — cùng lên một lượt đi. Chu Bằng ta một người là đủ!', to=1.1)])
shot('s05', dai=3.0, **TT(), hu=[HN], **QC, nv=dict(vt=dict(ma=VT, hd=[dung([-6.2, -1.8], 80)], bieucam_co=dict(angry=0.8)), th2=dict(ma=TH2, hd=[dung([-6.6, -1.2], 80)], bieucam_co=dict(angry=0.7))), may=[dict(t=0, vi=[-3.0, 1.6, 2.0], nhin=[-6.2, 1.4, 0.4], fov=46)], am=dict(nen=[['dam-dong', 0.4]]))
shot('s06', dai=3.0, **TT(), hu=[HD], **QC, nv=dict(d1=dict(ma='de-tu-huyen-dao-nam', hd=[dung([5.6, 1.4], -100, 'om-quyen')], bieucam_co=dict(relaxed=0.4)), d2=dict(ma='lieu-mi', hd=[dung([6.0, 2.2], -110)], bieucam_co=dict(relaxed=0.4))),
     may=[dict(t=0, vi=[3.2, 1.6, 4.4], nhin=[6.0, 1.3, 1.6], fov=46)], thoai=[dan(0.3, 'Rõ ràng người này, ở Huyền Đạo Tông — thân phận không tầm thường.')])
shot('s07', dai=4.6, **TT(), nv=dict(ad=dict(ma=AD, hd=[dung(AD_V, -90, 'sau')], bieucam_co=dict(happy=0.5))), may=[cam('ad', goc=-20, xa=1.0, fov=30)],
     thoai=[noi('bc', 'ad', 0.3, 'Hoàng Long đạo hữu — Chu Bằng là đại đệ tử Huyền Đạo Tông ta! Lần này cứ một người định thắng thua: trong các ngươi, ai trụ được mười hơi thở mà không bại — coi như Hằng Nhạc thắng!')])
shot('s08', dai=3.0, **TT(), nv=dict(tc=dict(ma=TC, hd=[dict(hd='dung-kiem', duong=[[0, -4.6, 0, -1.2], [0.6, TC_D[0], 0.6, TC_D[1]], [3, TC_D[0], 0.6, TC_D[1]]], lech=90)], bieucam_co=dict(angry=0.7)), cb=CB0()), may=MAY_DAI, thoai=[noi('kd2', 'tc', 1.0, 'Tiểu tử ngông cuồng — ta tới hội ngươi!', to=1.1)])
shot('s09', dai=4.0, **TT(), nv=dict(cb=dict(CB0(), bieucam_co=dict(happy=0.8)), tc=dict(ma=TC, hd=[dung(TC_D, 90, 'sau', cao=0.6)], bieucam=[[2.6, dict(surprised=0.6)]])), may=[cam('cb', goc=-25, xa=1.2, fov=32)], thoai=[noi('cbg', 'cb', 0.3, 'Ngươi? Trông thì tầng sáu — giấu thực lực tầng tám. Chừng ấy tu vi — không đủ!')])
shot('s10', dai=3.6, **TT(), hu=[MX(tu=1.0, lon=99)], nv=dict(cb=dict(ma=CB, hd=[dung(CB_D, -90, 'sau', cao=0.6), tt(CB_D, -90, t0=0.8, cao=0.6, handR=[-0.5, 1.2, 0.4], fingR='palm')], bieucam_co=dict(angry=0.5))), cham=[[0.6, 2.6, 0.5]], may=[cam('cb', goc=-35, xa=1.8, fov=36)], am=dict(sfx=[['vut', 1.0, 0.4]]))
shot('s11', dai=5.0, **TT(), hu=[MX(tu=-0.6, lon=3.0)], nv=dict(cb=CB0(), tc=dict(ma=TC, hd=[dung(TC_D, 90, 'sau', cao=0.6)])), cham=[[0.8, 4.2, 0.55]], may=[dict(t=0, vi=[-9, 2.6, 17], nhin=[0, 3, -2], fov=58, den=dict(nhin=[0, 8, -3], fov=64))], hk=dict(loc='brightness(0.85)'),
     am=dict(sfx=[['gio-manh', 0.3, 0.4, 4.0], ['no', 3.0, 0.5]], nhac='cang', nhac_to=0.4))
shot('s12', dai=2.6, **TT(), hu=[MX(tu=-9, lon=0.1, dich='tc')], nv=dict(tc=dict(ma=TC, hd=[dung(TC_D, 90, 'sau', cao=0.6)], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.4))), may=[cam('tc', goc=-20, xa=0.8, fov=30)])
shot('s13', dai=4.0, **TT(), hu=[MX(tu=-9, lon=0.1, dich='tc', hut=[0.6, 4])], nv=dict(tc=dict(ma=TC, hd=[dung(TC_D, 90, cao=0.6), dict(hd='bi-day', t0=0.8, vi=TC_D, huong=-90, den=[0.9, 0.0], bay=1.2, cao=1.2, nen=0.6)], bieucam_co=dict(surprised=1, aa=0.6)), cb=CB0()), cham=[[0.6, 3.0, 0.5]], may=MAY_DAI, hk=dict(rung=[[0.6, 0.3]]), am=dict(sfx=[['gio-manh', 0.6, 0.6, 2.5]]))
shot('s14', dai=3.0, **TT(), hu=[MX(tu=-9, lon=0.1, dich='tc')], nv=dict(cb=dict(ma=CB, hd=[tt(CB_D, -90, cao=0.6, handR=[-0.1, 1.75, 0.55], fingR='fist')], bieucam_co=dict(happy=0.5, angry=0.5)), tc=dict(ma=TC, hd=[dict(hd='treo', vi=[1.05, 2.72, 0.0], huong=90)], bieucam_co=dict(sad=1, aa=0.8))),
     may=[dict(t=0, vi=[1.4, 1.9, 2.4], nhin=[1.3, 2.0, 0], fov=40)], hk=dict(va=[[0, 0.3]]), thoai=[noi('cbg', 'cb', 0.4, 'Về tu thêm vài chục năm nữa — rồi hãy tới tìm ta!')])
shot('s15', dai=2.6, **TT(), nv=dict(cb=dict(ma=CB, hd=[tt(CB_D, -90, cao=0.6, handR=[-0.6, 1.5, -0.2], fingR='palm')]), tc=dict(ma=TC, hd=[dict(hd='bi-day', vi=[0.9, 0.0], huong=90, den=[-3.0, -0.2], bay=1.6, cao=1.6, nen=1.0)])), may=MAY_DAI, hk=dict(va=[[0.2, 0.3]]), am=dict(sfx=[['vut-nhanh', 0.2, 0.5]]))
shot('s16', dai=3.6, **TT(), nv=dict(tc=dict(ma=TC, hd=[dict(hd='bi-day', vi=[-3.0, -0.2], huong=90, den=[-6.2, -0.6], bay=1.6, cao=0.6)]), tyh=dict(ma=TYH, hd=[di([-6.4, 1.0], [-4.0, -0.2], 0, 0.5), dict(hd='bi-day', t0=0.6, vi=[-4.0, -0.2], huong=90, den=[-6.6, -0.5], bay=1.4, cao=0.2)], bieucam_co=dict(angry=0.6, surprised=0.5))),
     hu=[dict(loai='bui-no', vi=[-5.6, 0, -0.4], tu=1.2, co=1.0)], cham=[[0.4, 2.0, 0.5]], may=[dict(t=0, vi=[-3.6, 1.4, 3.6], nhin=[-5.0, 0.8, -0.4], fov=46)], am=dict(sfx=[['cop', 1.2, 0.5]]))
shot('s17', dai=3.6, **TT(), nv=dict(tc=dict(ma=TC, hd=[dict(hd='ngoi-bet', vi=[-6.2, -0.6], huong=90)], khong_chop=True, bieucam_co=dict(sad=1, blink=1)), tyh=dict(ma=TYH, hd=[dict(hd='ngoi-xom', vi=[-6.8, -0.4], huong=80)], nhin=[[0, 'nv:tc']], bieucam_co=dict(surprised=0.8, sad=0.5))),
     hu=[dict(loai='loe-diem', vi=[-6.1, 1.0, -0.55], tu=0, mau='xam', co=0.05)], may=[cam('tc', goc=25, xa=0.8, fov=30)])
shot('s18', dai=4.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], nhin=[[0, 'nv:cb']], bieucam_co=dict(sad=0.5, angry=0.3)), cb=CB0()), may=[cam('cm', goc=-20, xa=0.9, fov=30)],
     thoai=[noi('gia', 'cm', 0.3, 'Đại đệ tử của họ… mạnh quá. Thực lực hắn lộ ra đã là Ngưng Khí tầng mười — chắc trên người còn dán bùa giấu tu vi, không nhìn thấu thực sự.', nghi=True)])
shot('s19', dai=5.0, **TT(), hu=[HN], **QC, nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 60, 'sau')], nhin=[[0, [-6, 1.5, 1]]], bieucam_co=dict(sad=0.6))), may=[cam('cm', goc=30, xa=1.1, fov=30)],
     thoai=[noi('gia', 'cm', 0.3, 'Không một ai chắc thắng… Ngay đại đệ tử của Hằng Nhạc đang tu ở chỗ các sư tổ Kết Đan — cũng chỉ tầng mười. Có thể đánh một trận… nhưng nếu lại thua — Hằng Nhạc lần này thua hẳn.', nghi=True)])
shot('s20', dai=4.0, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], bieucam_co=dict(sad=0.8, happy=0.1))), may=[cam('cm', goc=-15, xa=0.75, fov=28)],
     thoai=[noi('gia', 'cm', 0.3, 'Thôi. Lần này Hằng Nhạc — vô vọng rồi. Lời lão Âu Dương… phải sớm báo hai vị sư tổ định đoạt. Nếu tất cả là thật… haizz — Hằng Nhạc phong, không giữ được nữa.', nghi=True)])
shot('s21', dai=3.0, **TT(), nv=dict(cb=CB0()), may=[dict(t=0, vi=[0.4, 0.9, 1.0], nhin=[1.6, 1.9, 0.0], fov=40)], thoai=[noi('cbg', 'cb', 0.4, 'Người tiếp theo — là ai?', to=1.1)])
KD_CUI = dict(loai='dam-nguoi', tam=[-6.2, 1.0], n=36, r=2.2, dx=0.8, dz=1.6, huong=90)
shot('s22', dai=3.6, **TT(), hu=[KD_CUI], **QC, nv=dict(d1=dict(ma='de-tu-hnp', hd=[dung([-6.0, 0.4], 80), tt([-6.0, 0.4], 80, t0=0.6, head=[0.55, 0, 0], spine=[0.2, 0, 0])]), d2=dict(ma='nu-de-tu', hd=[dung([-6.4, -0.4], 80), tt([-6.4, -0.4], 80, t0=1.0, head=[0.55, 0, 0])]),
     vt=dict(ma=VT, hd=[dung([-6.2, -1.8], 80), tt([-6.2, -1.8], 80, t0=1.4, head=[0.5, 0, 0])])), may=[dict(t=0, vi=[-2.8, 1.8, 1.6], nhin=[-6.2, 1.3, 0.2], fov=48)], thoai=[dan(1.6, 'Tất cả đều đứng chết trân.')])
shot('s23', dai=2.6, **TT(), nv=dict(cb=dict(CB0(), nhin=[[0, [-5, 1.5, 0]], [1.2, [-5.2, 1.6, 3.2]]], bieucam=[[1.2, dict(surprised=0.3)]])), may=[cam('cb', goc=-20, xa=0.8, fov=28)],
     thoai=[noi('cbg', 'cb', 1.2, 'Hửm? Một đứa Ngưng Khí tầng ba… mà không sợ ánh mắt ta?', nghi=True)])
shot('s24', dai=3.6, **TT(), hu=[KD_CUI], **QC, nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 80)], cam=CU_PHU, nhin=[[0, 'nv:cb']], khong_chop=True, bieucam_co=dict(relaxed=0.4)), cb=CB0(), d1=dict(ma='de-tu-hnp', hd=[tt([-5.6, 2.4], 80, head=[0.55, 0, 0])])),
     may=[dict(t=0, vi=[-3.2, 1.6, 4.6], nhin=[-5.2, 1.5, 3.2], fov=40)])
shot('s25', dai=2.6, **TT(), nv=dict(cb=dict(CB0(), nhin=[[0, 'nv:vl']])), may=[cam('cb', goc=25, xa=1.0, fov=30)], thoai=[noi('cbg', 'cb', 0.3, 'Sao? Ngươi muốn lên?')])
shot('s26', dai=3.6, **TT(), hu=[HN], **QC, nv=dict(vt=dict(ma=VT, hd=[dung([-6.2, -1.8], 80), dung([-6.2, -1.8], 0, t0=0.4, tu_huong=80, xoay=0.5)], bieucam=[[0.9, dict(surprised=0.4, angry=0.3)]]), th2=dict(ma=TH2, hd=[dung([-6.6, -1.2], 80), dung([-6.6, -1.2], 10, t0=0.7, tu_huong=80, xoay=0.5)], bieucam=[[1.2, dict(happy=0.4, angry=0.3)]]),
     chu=dict(ma=CHU, hd=[dung([-5.8, 1.6], 80), dung([-5.8, 1.6], 20, t0=1.0, tu_huong=80, xoay=0.5)], bieucam=[[1.4, dict(sad=0.6)]])), may=[dict(t=0, vi=[-3.0, 1.6, -0.2], nhin=[-6.2, 1.4, 0.2], fov=46)])
shot('s27', dai=4.0, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau')], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.2, sad=0.3)), vl=dict(ma=VL, hd=[dung(VL_V, 80)], cam=CU_PHU)), may=[cam('cm', goc=25, xa=0.9, fov=30)],
     thoai=[noi('gia', 'cm', 0.3, 'Vương Lâm… tầng ba cỏn con. Trước đây ta chẳng hề để ý tới nó. Nhưng giờ so với đám đệ tử kia — đứa nhỏ này tuy tu vi rất thấp, dũng khí lại hơn người.', nghi=True)])
shot('s28', dai=2.6, **TT(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_V, 80)], cam=CU_PHU, nhin=[[0, 'nv:cb']], khong_chop=True, bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-20, xa=0.75, fov=28)])
shot('s29', dai=3.6, **TT(), nv=dict(cb=dict(ma=CB, hd=[dung(CB_D, -90, 'sau', cao=0.6), dung(CB_D, 90, 'sau', cao=0.6, t0=1.0, tu_huong=-90, xoay=0.5)], bieucam_co=dict(happy=0.5))), may=[cam('cb', goc=-25, xa=1.3, fov=32)],
     thoai=[noi('cbg', 'cb', 0.3, 'Thôi — đã không ai dám đấu, lần giao lưu này — Huyền Đạo Tông ta thắng!', to=1.1)])
shot('s30', dai=3.0, **TT(), nv=dict(ad=dict(ma=AD, hd=[tt(AD_V, -90, handR=[-0.05, 1.3, 0.15], fingR='chi', head=[-0.3, 0, 0])], bieucam_co=dict(happy=0.7))), may=[cam('ad', goc=20, xa=1.0, fov=30)], am=dict(sfx=[['chuong-cao', 0.4, 0.3, 1.6]]))
shot('s31', dai=3.6, **TT(), hu=[RET_BAY(-0.4)], may=[dict(t=0, vi=[-2, 2.0, 10], nhin=[-10, 16, -25], fov=54, den=dict(nhin=[0, 8, -6]))], am=dict(sfx=[['no', 1.0, 0.3], ['go-duc', 0.4, 0.3, 3.0]]))
shot('s32', dai=4.0, **TT(), hu=[dict(loai='ret', duong=[[0, 2, 6, -2], [4, 2.5, 6, -2.2]], co=1.2, dot=48), HD], **QC, nv=dict(ad=dict(ma=AD, hd=[dict(hd='dung-kiem', duong=[[0.2, 5.2, 0, -1.6], [0.8, 4, 6.8, -3]], lech=-90)]), cb=dict(ma=CB, hd=[dict(hd='dung-kiem', duong=[[2.0, 1.6, 0.6, 0], [2.8, 2.0, 7.4, -1.8], [4, 2.0, 7.4, -1.8]], lech=-90)])),
     may=[dict(t=0, vi=[-6, 2.6, 9], nhin=[2, 5, -2], fov=54)], am=dict(sfx=[['vut', 0.2, 0.4], ['vut', 2.0, 0.4]]))
shot('s33', dai=2.6, **TT(), hu=[dict(loai='ret', duong=[[0, 2, 6, -2], [2.6, 60, 30, -30]], co=1.2, dot=48)], may=[dict(t=0, vi=[-6, 2.6, 9], nhin=[2, 6, -2], fov=54, den=dict(nhin=[40, 20, -25]))], am=dict(sfx=[['go-duc', 0.2, 0.4, 2.2]]))
shot('s34', dai=5.6, **TT(), hu=[HN], **QC, nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 40, 'sau')], nhin=[[0, [40, 20, -20]]], bieucam_co=dict(angry=0.5, sad=0.5))), may=[dict(t=0, vi=[-3.0, 1.2, 2.6], nhin=[10, 8, -8], fov=50)],
     thoai=[noi('bc', None, 0.3, 'Chư vị đạo hữu Hằng Nhạc — lời tại hạ vừa nói câu nào cũng thật: toàn bộ thuỷ tổ Nguyên Anh của Hằng Nhạc — đã tử trận! Ngày mai, thuỷ tổ Phác Nam Tử của tệ tông sẽ giáng lâm. Các vị — mau rời đi thôi!')])
shot('s35', dai=3.6, **TT(), nv=dict(cm=dict(ma=CM, hd=[dung(CM_V, 80, 'sau'), dict(hd='dung-kiem', t0=2.2, duong=[[2.2, CM_V[0], 0, CM_V[1]], [3.6, -20, 12, -30]], lech=-120)], bieucam_co=dict(sad=0.6, angry=0.3)), ma=dict(ma='ma-truong-lao', hd=[dung([-5.4, -0.8], 80, 'sau')], bieucam_co=dict(angry=0.5, sad=0.4))),
     may=[dict(t=0, vi=[-2.6, 1.6, -0.4], nhin=[-5.2, 1.5, -1.3], fov=46)])
shot('s36', dai=3.6, **TT(), hu=[HN], **QC, nv=dict(ton=dict(ma=TON, hd=[dung(TON_V, 80, 'sau'), di(TON_V, [-10, 4], 1.2, 3.6)], bieucam_co=dict(sad=0.8))), may=[dict(t=0, vi=[-3.0, 1.6, 5.6], nhin=[-6.0, 1.3, 2.6], fov=46)], am=dict(nen=[['dam-dong', 0.25]]))
shot('s37', dai=4.0, **TT(), hu=[VN], nv=dict(vl=dict(ma=VL, hd=[dung([-3.6, 2.2], 100)], cam=CU_PHU, nhin=[[0, [40, 20, -20]]])), may=[dict(t=0, vi=[-9, 3, 9], nhin=[-2, 0.8, 1], fov=48)], hk=dict(loc='saturate(0.8)'))
shot('s38', dai=4.0, **TT(), nv=dict(vl=dict(ma=VL, hd=[dung([-3.6, 2.2], 100)], cam=CU_PHU, nhin=[[0, [40, 20, -20]]], bieucam_co=dict(sad=0.5))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Tới giờ Vương Hạo vẫn chưa mang thuốc tới… Giương mắt nhìn con rết bay mất — không còn cơ hội lấy độc cho cha nữa.')])
HK = dict(boicanh='hnp-khu', gio='chieu', bc=dict(nhaNam=False))
shot('s39', dai=4.0, **HK, nv=dict(vl=dict(ma=VL, hd=[di([10, 0.3], [16.2, -1.9], 0, 3.2), dung([16.2, -1.9], 180, t0=3.2)], cam=CU_PHU)), may=[dict(t=0, vi=[13.0, 1.6, 3.2], nhin=[16, 1.2, -2.6], fov=46)],
     thoai=[dan(0.3, 'Nội môn đệ tử ai cũng được cấp một gian nhà — chỉ cần còn tên trong sổ môn phái, sẽ không giao cho người khác. Gian nhà từ trước khi cậu tới Tạp Vụ Xứ — vẫn là của cậu.')])
CU = dict(boicanh='trong-nha', gio='chieu', bc={'cuaSang': '#f0d8a8', 'den': False, 'tuongTruoc': True})
shot('s40', dai=3.6, **CU, hu=[dict(loai='khoi', vi=[0.5, 1.4, 0.0], tu=0, mau=[0.9, 0.85, 0.7])], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, p=dict(handR=[-0.05, 0.85, 0.3], fingR='cam'))], cam=[['hat-chau-so', 'rightHand', dict(pos=[0, 0.03, 0.02])]], nhin=[[0, 'nv:vl:tayP']], bieucam=[[2.2, dict(angry=0.4)]])),
     may=[dict(t=0, vi=[0.8, 1.4, 0.8], nhin=[-0.8, 0.8, -1.0], fov=46)])
TOI = dict(boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True))
QD = lambda **k: dict({'loai': 'quang-do', 'vi': [0, 5, -6], 'r': 3, **k})
MAY_TOI = [dict(t=0, vi=[1.6, 1.0, 3.2], nhin=[0, 2.5, -3], fov=52)]
VLM = lambda **k: dict(ma=VL, hd=[dung([0, 0], 0, **k)])
shot('s41', dai=4.0, **TOI, hu=[QD(tu=0, r=4, noi=[[0.2, 4]])], nv=dict(vl=VLM()), may=MAY_TOI, hk=dict(rung=[[0.2, 0.15]]),
     thoai=[tdn(0.2, 'Trận vừa rồi — sao không lên? Với tu vi hiện giờ của ngươi, lên đó, tên đại đệ tử Huyền Đạo Tông kia — một chưởng là đập chết hắn!', to=1.2)])
shot('s42', dai=3.0, **TOI, hu=[QD(tu=-5)], nv=dict(vl=VLM(tay='om-quyen')), may=[cam(goc=-25, xa=1.0, fov=32)], thoai=[noi('vl', 'vl', 0.2, 'Tiền bối — vãn bối chỉ là Ngưng Khí tầng ba, làm sao đánh lại người ta.')])
shot('s43', dai=6.0, **TOI, hu=[QD(tu=-5, r=4, noi=[[0.2, 6]])], nv=dict(vl=VLM()), may=MAY_TOI,
     thoai=[tdn(0.2, 'Tầng ba cái gì! Lần trước đã nói với ngươi — ngươi đã là linh động kỳ giả viên mãn, tương đương cái mà chỗ các ngươi gọi là tầng mười bốn! Nếu ngươi còn là tầng ba, làm sao nhìn thấu tu vi của mọi đệ tử được?')])
shot('s44', dai=3.0, **TOI, hu=[QD(tu=-5)], nv=dict(vl=dict(VLM(), khong_chop=True, bieucam_co=dict(surprised=0.8))), may=[cam(goc=20, xa=0.7, fov=28)], am=dict(sfx=[['tim', 0.2, 0.4, 2.5]]), thoai=[noi('vl', 'vl', 0.6, 'Vãn bối… thật sự đã tới Ngưng Khí tầng mười bốn?')])
shot('s45', dai=5.0, **TOI, hu=[QD(tu=-5, noi=[[0.2, 5]])], nv=dict(vl=VLM()), may=MAY_TOI,
     thoai=[tdn(0.2, 'Đúng! Lão nhân gia ta còn lừa ngươi chắc! Tu vi của ngươi — vì tu trong mộng cảnh, nên không khớp với thực tế. Chỉ cần qua một thời gian, nó sẽ tự điều chỉnh rồi lộ ra.')])
shot('s46', dai=2.6, **TOI, hu=[QD(tu=-5)], nv=dict(vl=dict(VLM(), bieucam=[[0.6, dict(happy=0.4, surprised=0.3)]])), may=[cam(goc=-20, xa=0.75, fov=28)])
shot('s47', dai=2.6, **TOI, hu=[QD(tu=-5, noi=[[0.1, 1.6]]), dict(loai='ran-kinh', tu=1.2, den=2.2)], nv=dict(vl=VLM()), may=MAY_TOI, hk=dict(rung=[[1.2, 0.2]], loe=[[2.0, 0.6]]), thoai=[tdn(0.1, 'Sư phụ ngươi tới tìm — mau ra!', to=1.2)])
shot('s48', dai=2.0, **CU, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90)], bieucam=[[0, dict(blink=1)], [0.3, dict(surprised=0.5)]])), may=[cam(goc=30, xa=0.9, fov=30)], hk=dict(loe=[[0, 0.3]]))
shot('s49', dai=2.4, **CU, nv=dict(ton=dict(ma=TON, hd=[dung([0.8, 2.3], 180, 'sau')], bieucam_co=dict(angry=0.3)), vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90)], nhin=[[0, 'nv:ton']])),
     may=[dict(t=0, vi=[-1.4, 1.5, -1.6], nhin=[0.7, 1.4, 2.2], fov=46)], hk=dict(va=[[0.2, 0.2]]), am=dict(sfx=[['go-duc', 0.2, 0.4]]))
shot('s50', dai=4.6, **CU, nv=dict(ton=dict(ma=TON, hd=[dung([0.8, 2.3], 200, 'sau')], nhin=[[0, 'nv:vl']], khong_chop=True, bieucam_co=dict(angry=0.2, surprised=0.2))), may=[cam('ton', goc=-15, xa=0.9, fov=28, den=dict(fov=26.3))],
     chu=[dict(text='Tập sau: Chén trà', kieu='giua', tu=3.2, den=4.6)], hk=dict(fade_ra=0.5), thoai=[noi('ton', 'ton', 0.8, 'Theo ta!', to=1.1)], am=dict(sfx=[['trong', 3.0, 0.6]], nhac='cang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-26', tieu_de='Tiên Nghịch — Tập 26: Ngưng Khí mười bốn tầng', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
