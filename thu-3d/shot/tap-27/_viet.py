# Sinh shot Tập 27 "Chén trà" (Chương 52–61 rút gọn) theo kich-ban/tap-27.md. Chạy: python shot/tap-27/_viet.py
# Bối cảnh: 'trong-nha' (gian nội môn cũ: giường (-0.9,·,-1.2) mặt 0.48, cửa (0.8,·,2.5)) · 'chinh-vien' (đường) · 'vuon-thuoc' (cổng tây (-5,·,3.8); lối đá z=4; BÀN ĐÁ (-2,·,4.2))
#   · 'khe-nui' (mép x=0, khe x 0..7) · 'mong-canh' sáng + quầng đỏ Tư Đồ Nam.
# Trục vườn: máy đặt phía BẮC nhìn về nam → Tôn (x=-1.1) bên TRÁI khung, VL (x=-2.9, phía cổng) bên PHẢI khung.
import json, os, sys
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
def ton(at, text, **k): return noi('ton', 'ton', at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
VL, TON = 'vuong-lam-20t-ao-do', 'ton-dai-tru'
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
CHEN_TAY = [['chen', 'leftHand', dict(pos=[0, -0.02, 0.05])]]
TUI_TON = [['tui', 'hips', dict(pos=[0.16, -0.05, 0.08])]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
CU = lambda gio='chieu', cua='#f0d8a8', den=False: dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': cua, 'den': den, 'tuongTruoc': True})
GIUONG = [-0.9, -1.2]
VG = lambda gio='chieu': dict(boicanh='vuon-thuoc', gio=gio)
BAN = [-2.0, 4.2]; TON_G = [-1.1, 4.2]; VL_G = [-2.9, 4.2]
BAN_DA = [dict(loai='ban-tron', vi=[[BAN[0], BAN[1]]], da=True, bat=0), dict(loai='ghe', vi=[-2.0, 0, 5.1], cao=0.42)]
CHEN_BAN = [dict(loai='vat', ten='chen', vi=[-2.0, 0.81, 4.15]), dict(loai='khoi', vi=[-2.0, 0.84, 4.15], cao=0.3, n=6, co=0.025, a=0.2)]
MAY_VUON = [dict(t=0, vi=[-2.0, 2.6, 1.2], nhin=[-2.0, 0.9, 4.4], fov=46)]
TONg = lambda *hd, **k: dict(dict(ma=TON, hd=list(hd) or [dung(TON_G, -90, 'sau')]), **k)
VLg = lambda *hd, **k: dict(dict(ma=VL, hd=list(hd) or [dung(VL_G, 90)], cam=CU_PHU), **k)
TAY = lambda **k: dict({'loai': 'ban-tay-khi', 'dich': 'ton', 'troi': 9, 'lon': 2.2}, **k)
HT = dict(loai='ban-tay-khi', dich='ton', troi=9, lon=2.2, tu=-5, chop=-4.5, chap=-1)
def TON_GIU(t0=None, **p):
    q = dict(handL=[0.2, 1.0, 0.0], handR=[-0.2, 1.0, 0.0], fingL='fist', fingR='fist', spine=[-0.05, 0, 0]); q.update(p)
    return tt(TON_G, -90, t0, **q)
HOANG = lambda a: dict(loc=f'sepia({a:.2f}) saturate(1.2) brightness({1 - a * 0.25:.2f})')
KN = dict(boicanh='khe-nui', gio='chang-vang')
MC = dict(boicanh='mong-canh', gio='sang')
QD = lambda **k: dict({'loai': 'quang-do', 'vi': [0, 5, -6], 'r': 3}, **k)

# ĐOẠN A — MỞ
shot('s01', dai=3.4, boicanh='trong-nha', gio='chieu', bc={'cuaSang': '#f0d8a8', 'den': False, 'tuongTruoc': True}, nv=dict(ton=dict(ma=TON, hd=[dung([0.8, 2.3], 180, 'sau')])),
     may=[dict(t=0, vi=[-1.4, 1.5, -1.6], nhin=[0.7, 1.4, 2.2], fov=46)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.2)],
     thoai=[dan(0.2, 'Huyền Đạo Tông thắng, báo rằng ngày mai thuỷ tổ Phác Nam Tử sẽ tới. Tư Đồ Nam nói Vương Lâm đã là Ngưng Khí tầng mười bốn — thì sư phụ Tôn Đại Trụ đẩy cửa bước vào.')])
shot('s02', dai=2.6, **VG(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 27: Chén trà', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — CHÉN TRÀ
shot('s03', dai=3.0, **CU(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90)], nhin=[[0, 'nv:ton']], bieucam_co=dict(angry=0.2)), ton=dict(ma=TON, hd=[dung([0.8, 2.3], 200, 'sau')])),
     may=[dict(t=0, vi=[0.6, 1.3, 1.2], nhin=[-0.9, 1.1, -1.2], fov=42)], thoai=[nghi(0.3, 'Lão muốn gì?')])
shot('s04', dai=3.0, **CU(), hu=[QD(vi=[-0.9, 2.2, -2.2], r=0.6, tu=0, den=0.8)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90), dung([-0.2, -1.0], 90, t0=1.6)], bieucam=[[0.9, dict(relaxed=0.5)]])),
     may=[cam(goc=20, xa=0.9, fov=32)], thoai=[nghi(0.2, 'Tiền bối nói ta đã tầng mười bốn… vậy thì chẳng có gì phải sợ.')])
shot('s05', dai=3.0, boicanh='chinh-vien', gio='hoang-hon', nv=dict(ton=dict(ma=TON, hd=[di([-6, 6], [2, 6], 0, 3.0)]), vl=dict(ma=VL, hd=[di([-8.4, 6], [-0.4, 6], 0, 3.0)], cam=CU_PHU)),
     may=[dict(t=0, vi=[-1, 1.4, 11], nhin=[-2, 1.0, 6], fov=44)], am=dict(nen=[['gio', 0.3]]))
shot('s06', dai=3.0, **VG(), hu=[*BAN_DA, *CHEN_BAN, dict(loai='cam-che', vi=[-5, 0, 3.8], r=1.5, tu=0.3, huong=90)], nv=dict(ton=TONg(di([-6.2, 3.8], TON_G, 0, 1.8), dung(TON_G, -90, 'sau', t0=1.8)), vl=VLg(di([-7.0, 3.8], VL_G, 0.6, 2.6), dung(VL_G, 90, t0=2.6))),
     may=[dict(t=0, vi=[-2.0, 2.2, 1.0], nhin=[-3.2, 1.0, 4.2], fov=52)])
shot('s07', dai=5.4, **VG(), hu=[*BAN_DA, *CHEN_BAN], nv=dict(ton=TONg(tt(TON_G, -90, handR=[-0.15, 1.0, 0.45], fingR='chi', head=[0.2, 0, 0]), bieucam_co=dict(happy=0.4)), vl=VLg()),
     may=[cam('ton', goc=35, xa=1.3, fov=34)], thoai=[ton(0.3, 'Đồ nhi, uống đi. Đây là linh dược vi sư chuẩn bị cho ngươi. Uống xong thì về thu dọn hành lý — theo ta rời Hằng Nhạc.')])
shot('s08', dai=4.6, **VG(), hu=[*BAN_DA, *CHEN_BAN], nv=dict(ton=TONg(dung(TON_G, -150, 'sau'), bieucam_co=dict(sad=0.5))), may=[cam('ton', goc=20, xa=1.0, fov=32)],
     thoai=[ton(0.3, 'Ở đây hết chỗ sống rồi. Thuỷ tổ Huyền Đạo Tông tới — ai nấy đều phải chạy lấy mạng.')])
shot('s09', dai=3.2, **VG(), hu=[*BAN_DA, *CHEN_BAN, dict(loai='than-thuc', vi=[-2.0, 0.82, 4.15], r=0.6, tu=0.2), dict(loai='hat-linh', tam=[-2.0, 0.83, 4.15], r=0.04, cao=0.12, n=16)], nv={},
     may=[dict(t=0, vi=[-2.0, 1.05, 3.75], nhin=[-2.0, 0.8, 4.15], fov=36)], thoai=[nghi(0.6, 'Có linh khí thật…')])
shot('s10', dai=2.4, **VG(), hu=[*BAN_DA, *CHEN_BAN], nv=dict(vl=VLg(khong_chop=True, bieucam_co=dict(relaxed=0.4))), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[vl(0.3, 'Đệ tử không khát.')])
shot('s11', dai=2.2, **VG(), nv=dict(ton=TONg(khong_chop=True, bieucam=[[0.5, dict(angry=0.8)]])), may=[cam('ton', goc=-10, xa=0.45, fov=24)], hk=dict(va=[[0.5, 0.2]], loe=[[0.5, 0.2]]))
shot('s12', dai=3.0, **VG(), hu=[*BAN_DA, *CHEN_BAN], nv=dict(ton=TONg(dung(TON_G, -90, 'sau'), di(TON_G, [-1.4, 4.2], 0.2, 0.6), dung([-1.4, 4.2], -90, 'sau', t0=0.6), bieucam_co=dict(angry=0.9))),
     may=[cam('ton', goc=-25, xa=1.0, fov=30, den=dict(fov=28.5))], thoai=[ton(0.5, 'Uống! Đừng ép vi sư động thủ!', to=1.2)], am=dict(nhac='im', nen=[['gio', 0.4]]))
# ĐOẠN C — ĐỔ TRÀ
shot('s13', dai=3.0, **VG(), hu=BAN_DA, nv=dict(vl=VLg(tt(VL_G, 90, head=[0.3, 0, 0]), tt(VL_G, 90, t0=1.0, head=[0.3, 0, 0], handL=[0.12, 1.0, 0.4], fingL='cam'), cam=CU_PHU + CHEN_TAY, bieucam_co=dict(relaxed=0.3))),
     may=[cam(goc=30, xa=1.3, fov=34)])
shot('s14', dai=2.6, **VG(), nv=dict(vl=VLg(tt(VL_G, 90, handL=[0.12, 1.0, 0.4], fingL='cam', handR=[-0.15, 0.95, 0.2], fingR='chi'), cam=CU_PHU + CHEN_TAY)), hu=[dict(loai='loe-diem', vi=[-2.75, 0.95, 4.05], tu=0.5, mau='trang', co=0.05)],
     cham=[[0.4, 2.0, 0.45]], may=[dict(t=0, vi=[-2.4, 1.05, 3.5], nhin=[-2.8, 0.95, 4.1], fov=34)], am=dict(sfx=[['huyen-ao', 0.5, 0.2]]))
shot('s15', dai=4.0, **VG(), hu=[*BAN_DA, TAY(tu=0.4, chop=3.4)], nv=dict(ton=TONg(bieucam_co=dict(angry=0.6)), vl=VLg(cam=CU_PHU + CHEN_TAY)), cham=[[0.6, 3.4, 0.5]],
     may=[dict(t=0, vi=[-2.6, 0.6, 1.0], nhin=[-1.3, 2.2, 4.2], fov=62, den=dict(nhin=[-1.2, 3.2, 4.2]))], hk=dict(loc='brightness(0.8)'), am=dict(sfx=[['gio-manh', 0.3, 0.4, 3.6], ['vut', 3.0, 0.6]]))
shot('s16', dai=3.0, **VG(), hu=[*BAN_DA, HT, dict(loai='bui-no', vi=[-1.1, 0, 4.2], tu=0, co=1.2)], nv=dict(ton=TONg(TON_GIU(), bieucam_co=dict(surprised=0.8))), may=MAY_VUON, hk=dict(rung=[[0, 0.2]], loc='brightness(0.8)'))
shot('s17', dai=3.6, **VG(), hu=[HT, dict(loai='hao-quang', nv='ton', tu=0.8, den=3.0, mau='vang')], nv=dict(ton=TONg(TON_GIU(), TON_GIU(1.0, spine=[-0.05, 0.25, 0]), TON_GIU(1.6, spine=[-0.05, -0.25, 0]), TON_GIU(2.2, spine=[-0.05, 0.2, 0]), bieucam=[[0, dict(surprised=0.6)], [0.9, dict(angry=1.0)]])),
     may=[cam('ton', bo='nguc', goc=-20, xa=1.6, fov=34)], hk=dict(loc='brightness(0.82)'))
shot('s18', dai=3.0, **VG(), hu=[HT], nv=dict(ton=TONg(TON_GIU(), khong_chop=True, bieucam_co=dict(surprised=1, sad=0.5))), may=[cam('ton', goc=-15, xa=0.7, fov=28)], hk=dict(loc='brightness(0.82)'),
     thoai=[ton(0.3, 'Đây… đây là phép gì?!')])
shot('s19', dai=3.2, **VG(), hu=[*BAN_DA, HT], nv=dict(ton=TONg(TON_GIU(), TON_GIU(1.8, head=[-0.2, 0, 0]), bieucam=[[1.8, dict(surprised=1, aa=1)]]), vl=VLg(di(VL_G, [-1.7, 4.2], 0, 1.2), tt([-1.7, 4.2], 90, t0=1.2, handL=[0.12, 1.0, 0.4], fingL='cam', handR=[-0.05, 1.3, 0.5], fingR='palm'), cam=CU_PHU + CHEN_TAY)),
     may=[dict(t=0, vi=[-1.6, 1.6, 2.6], nhin=[-1.5, 1.35, 4.2], fov=40)], am=dict(sfx=[['cop', 1.6, 0.3]]))
shot('s20', dai=3.0, **VG(), hu=[HT], nv=dict(ton=TONg(TON_GIU(head=[-0.35, 0, 0]), bieucam_co=dict(aa=1, surprised=0.6)), vl=VLg(tt([-1.7, 4.2], 90, handL=[0.03, 1.4, 0.5], fingL='cam', wristL=[0, 0, 1.4]), cam=CU_PHU + CHEN_TAY)),
     cham=[[0.5, 2.4, 0.5]], may=[dict(t=0, vi=[-1.35, 1.5, 3.3], nhin=[-1.3, 1.42, 4.2], fov=30)], am=dict(sfx=[['nuoc', 2.0, 0.5]]))
shot('s21', dai=5.6, **VG(), hu=[HT, dict(loai='gan-xanh', nv='ton', tu=0, mau=[0.55, 0.3, 0.3])], nv=dict(ton=TONg(TON_GIU(), bieucam_co=dict(angry=1.0))), may=[cam('ton', goc=-25, xa=0.9, fov=30)], hk=dict(loc='brightness(0.85)'),
     thoai=[ton(0.3, 'Vương Lâm! Ngươi làm gì?! Ngươi muốn giết thầy diệt tổ sao? Giết ta — Hằng Nhạc không tha cho ngươi!', to=1.1)])
shot('s22', dai=4.6, **VG(), hu=[HT], nv=dict(ton=TONg(TON_GIU(), bieucam_co=dict(angry=0.6, surprised=0.5))), may=[cam('ton', goc=15, xa=0.7, fov=28)], hk=dict(loc='brightness(0.85)'),
     thoai=[ton(0.3, 'Chưởng môn sư huynh vừa bảo lát nữa ta phải tới chỗ người — ta không tới, người sẽ cho người tới gọi!')])
shot('s23', dai=2.4, **VG(), nv=dict(vl=VLg(dung([-1.7, 4.2], 90), khong_chop=True, bieucam_co=dict(angry=0.3))), may=[cam(goc=-20, xa=0.7, fov=28)], hk=dict(loc='brightness(0.85)'))
shot('s24', dai=4.6, **VG(), hu=[HT, dict(loai='gan-xanh', nv='ton', tu=0.8, chi=3.0, mau=[0.85, 0.9, 1.0])], nv=dict(ton=TONg(TON_GIU(), bieucam=[[0, dict(angry=0.7)], [2.5, dict(angry=0.3, blink=0.3)]])),
     cham=[[0.8, 3.8, 0.5]], may=[cam('ton', goc=40, xa=0.65, fov=28)], hk=dict(loc='brightness(0.8) saturate(0.8)'), am=dict(sfx=[['de', 0.8, 0.2, 3.0]]))
shot('s25', dai=3.0, **VG(), hu=[HT], nv=dict(ton=TONg(TON_GIU(head=[0.15, 0, 0]), khong_chop=True, bieucam=[[0, dict(angry=0.3)], [1.2, dict(relaxed=0.6, blink=0.35)]])), may=[cam('ton', goc=-10, xa=0.6, fov=26)], hk=HOANG(0.15))
# ĐOẠN D — TRA HỎI (hoàng hôn dần)
VLh = lambda **k: VLg(dung([-1.9, 4.2], 90), **k)
TONd = lambda **k: TONg(TON_GIU(head=[0.15, 0, 0]), **dict(dict(khong_chop=True, bieucam_co=dict(relaxed=0.6, blink=0.35)), **k))
VH = lambda: VG('hoang-hon')
shot('s26', dai=5.0, **VH(), hu=[HT], nv=dict(vl=VLh(bieucam_co=dict(sad=0.3, angry=0.2)), ton=TONd()), may=[cam(goc=-30, xa=1.2, fov=32)], hk=HOANG(0.2),
     thoai=[vl(0.3, 'Sư phụ — đệ tử không muốn giết thầy. Là người động ác ý trước. Chén trà này nếu ta uống thật — e là đã bị người hại rồi.')])
shot('s27', dai=2.6, **VH(), hu=[HT], nv=dict(ton=TONd(), vl=VLh()), may=[dict(t=0, vi=[-1.5, 1.6, 2.4], nhin=[-1.5, 1.4, 4.2], fov=40)], hk=HOANG(0.2),
     thoai=[ton(0.2, 'Trà… không được uống.'), vl(None, 'Vì sao?')])
shot('s28', dai=3.0, **VH(), hu=[HT], nv=dict(ton=TONd()), may=[cam('ton', goc=-15, xa=0.7, fov=28)], hk=HOANG(0.22), chu=[dict(text='Tam thi tuyến trùng thảo', kieu='goc', tu=0.6, den=2.8)],
     thoai=[ton(0.2, 'Trong trà có tam thi tuyến trùng thảo.')])
shot('s29', dai=3.4, **VH(), hu=[HT], nv=dict(ton=TONd(), vl=VLh()), may=[dict(t=0, vi=[-1.5, 1.6, 2.4], nhin=[-1.5, 1.4, 4.2], fov=40)], hk=HOANG(0.24),
     thoai=[vl(0.2, 'Tác dụng?'), ton(None, 'Khống chế mọi hành vi của người khác trong thời gian ngắn. Là vật cần thiết để luyện khôi lỗi.')])
shot('s29b', dai=1.6, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), nv=dict(kl=dict(ma='de-tu-hnp', mau=[0.6, 0.6, 0.62], hd=[tt([0, 0], 20, handL=[0.35, 1.3, 0.1], handR=[-0.35, 1.1, 0.1], head=[0.3, 0.1, 0]), tt([0, 0], 20, t0=0.8, handL=[0.35, 1.05, 0.1], handR=[-0.35, 1.35, 0.1], head=[0.3, -0.1, 0])], khong_chop=True, bieucam_co=dict(relaxed=0.7, blink=0.4))),
     hu=[dict(loai='gan-xanh', nv='kl', tu=0, mau=[0.85, 0.9, 1.0])], may=[dict(t=0, vi=[0.6, 1.3, 2.6], nhin=[0, 1.1, 0], fov=40)], hk=VA())
shot('s30', dai=2.2, **VH(), nv=dict(vl=VLh(khong_chop=True, bieucam_co=dict(angry=0.6))), may=[cam(goc=-15, xa=0.6, fov=26)], hk=HOANG(0.25), thoai=[vl(0.3, 'Vì sao cho ta uống?')])
shot('s31', dai=6.0, **VH(), hu=[HT], nv=dict(ton=TONd()), may=[cam('ton', goc=-25, xa=1.0, fov=30)], hk=HOANG(0.27),
     thoai=[ton(0.2, 'Từ khi phát hiện ngươi có hồ lô linh khí, ta đã nghi. Nên nhận ngươi làm đệ tử — định chờ ngươi tới tầng một thì sưu hồn.')])
shot('s31b', dai=1.4, **VG(), hu=[dict(loai='vat', ten='ho-lo', vi=[-1.6, 0.8, 4.2])], nv=dict(ton=dict(ma=TON, hd=[tt([-1.1, 4.2], -90, handR=[-0.1, 0.95, 0.35], fingR='cam', head=[0.35, 0, 0])], nhin=[[0, [-1.6, 0.8, 4.2]]], bieucam_co=dict(happy=0.5))),
     may=[cam('ton', goc=-40, xa=1.0, fov=32)], hk=VA())
shot('s32', dai=6.0, **VH(), hu=[HT], nv=dict(ton=TONd()), may=[cam('ton', goc=20, xa=0.9, fov=30)], hk=HOANG(0.3),
     thoai=[ton(0.2, 'Nhưng ta đã cho ngươi uống hoá linh thảo — tưởng mười năm ngươi cũng không lên nổi tầng một, nên thôi. Không ngờ giờ ngươi đã tầng ba… mà Hằng Nhạc lại đại nạn lâm đầu, tu vi ta quá thấp…')])
shot('s32b', dai=1.2, **CU(), hu=[dict(loai='vat', ten='bat', vi=[0.2, 0.0, 0.2], co=1.4), dict(loai='khoi', vi=[0.2, 0.08, 0.2], cao=0.5, n=8, co=0.06, a=0.25)], nv={}, may=[dict(t=0, vi=[0.5, 0.5, 0.6], nhin=[0.2, 0.05, 0.2], fov=36)], hk=VA())
shot('s33', dai=3.6, **VH(), hu=[HT], nv=dict(ton=TONd()), may=[cam('ton', goc=-10, xa=0.65, fov=27)], hk=HOANG(0.32),
     thoai=[ton(0.2, 'Trước khi đi — muốn xem ngươi rốt cuộc có bí mật gì không. Nên chuẩn bị chén trà này.')])
shot('s34', dai=5.0, **VH(), nv=dict(vl=VLh(khong_chop=True, bieucam_co=dict(angry=0.7))), may=[cam(goc=-20, xa=0.55, fov=26)], hk=HOANG(0.34),
     thoai=[vl(0.2, 'Hoá linh thảo là gì? Chuyện của ta — ông đã nói với ai chưa? Tam thi tuyến trùng thảo — sao trước kia không dùng?')])
shot('s35', dai=4.6, **VH(), hu=[HT], nv=dict(ton=TONd()), may=[cam('ton', goc=-25, xa=1.0, fov=30)], hk=HOANG(0.36),
     thoai=[ton(0.2, 'Hoá linh thảo là thứ cần khi tán công — làm tiêu tan linh khí trong người.')])
shot('s35b', dai=1.2, **CU('dem', '#2a3048', True), hu=[dict(loai='tan-cong', nv='vl', dich=[-0.6, 1.0, -0.4], tu=0, xam=0)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=GIUONG, cao=0.48, huong=90)], bieucam_co=dict(sad=0.5, blink=0.6))), may=[cam(goc=25, xa=1.4, fov=36)], hk=VA())
shot('s36', dai=5.4, **VH(), hu=[HT], nv=dict(ton=TONd()), may=[cam('ton', goc=20, xa=0.9, fov=30)], hk=HOANG(0.38),
     thoai=[ton(0.2, 'Chuyện của ngươi — ta chưa nói với ai. Trước là sợ kẻ khác tranh hồ lô; sau là vì quá đột ngột — nói ra chẳng có lợi gì, chi bằng tự mình làm.')])
shot('s37', dai=7.0, **VH(), hu=[HT], nv=dict(ton=TONd(), vl=VLh()), may=[dict(t=0, vi=[-1.5, 1.6, 2.2], nhin=[-1.5, 1.4, 4.2], fov=42)], hk=HOANG(0.4),
     thoai=[ton(0.2, 'Tam thi tuyến trùng thảo trước kia ta không có. Năm ngoái xuống núi, ta lấy điển tịch trộm của phái đổi với một đạo hữu. Người đó nói — dưới Trúc Cơ thì thành công mười phần, không màu không mùi. Ta vốn định dùng lên Tam sư điệt ở đan phòng… để moi Tạo Hoá Đan.')])
shot('s37b', dai=1.2, boicanh='chinh-vien', gio='chieu', nv=dict(tsh=dict(ma='truong-su-huynh-ao-den', hd=[dung([4, -2], 0, 'sau')])), may=[cam('tsh', goc=-20, xa=1.4, fov=34)], hk=VA())
shot('s38', dai=2.4, **VH(), nv=dict(vl=VLg(tt([-1.9, 4.2], 90, handR=[-0.2, 0.95, 0.1], fingR='fist'), khong_chop=True, bieucam_co=dict(angry=1.0))), may=[cam(goc=-20, xa=0.6, fov=26)], hk=HOANG(0.42),
     thoai=[vl(0.3, 'Không sợ bị ta phát hiện?')])
shot('s39', dai=4.6, **VH(), hu=[HT], nv=dict(ton=TONd(bieucam_co=dict(relaxed=0.5, sad=0.4, blink=0.35))), may=[cam('ton', goc=-10, xa=0.6, fov=26)], hk=HOANG(0.45),
     thoai=[ton(0.2, 'Để có được bí mật của ngươi… ta chẳng màng được nhiều. Ta già rồi — không tiến thêm nữa, thì đời này Trúc Cơ vô vọng.')])
shot('s40', dai=4.0, **VH(), nv=dict(vl=VLh(khong_chop=True, bieucam_co=dict(angry=0.5))), may=[cam(goc=-45, xa=0.6, fov=26)], hk=HOANG(0.5), thoai=[vl(0.3, 'Lúc nãy ông nói — chưởng môn gọi ông. Có thật không?')])
shot('s41', dai=2.0, **VH(), hu=[HT], nv=dict(ton=TONd()), may=[cam('ton', goc=-10, xa=0.55, fov=25)], hk=HOANG(0.5), thoai=[ton(0.3, 'Giả.')])
# ĐOẠN E — MỘT CHƯỞNG
shot('s42', dai=2.4, **VH(), hu=[HT, dict(loai='va-cham', vi=[-1.1, 1.75, 4.2], tu=1.0, co=0.5)], nv=dict(ton=TONd(), vl=VLg(dung([-1.9, 4.2], 90), tt([-1.9, 4.2], 90, t0=0.6, handR=[-0.05, 1.85, 0.75], fingR='palm'), bieucam_co=dict(angry=0.9))),
     cham=[[0.6, 1.8, 0.45]], may=[dict(t=0, vi=[-1.5, 1.7, 2.6], nhin=[-1.5, 1.5, 4.2], fov=38)], hk=dict(HOANG(0.5), va=[[1.0, 0.25]], loe=[[1.0, 0.15]]), am=dict(sfx=[['cop', 1.0, 0.7]], nhac='im'))
shot('s43', dai=3.0, **VH(), hu=[dict(HT, tan=0.6), dict(loai='loe-diem', vi=[-1.15, 1.68, 4.2], tu=0.4, mau='do', co=0.05)], nv=dict(ton=TONg(TON_GIU(head=[0.15, 0, 0]), TON_GIU(0.3, head=[-0.2, 0, 0]), khong_chop=True, bieucam=[[0, dict(relaxed=0.6)], [0.3, dict(surprised=0.5, blink=1)]])),
     may=[cam('ton', goc=-10, xa=0.6, fov=26)], hk=dict(loc='sepia(0.5) saturate(1.2) brightness(0.7)'), am=dict(sfx=[['gio-manh', 0.6, 0.3, 1.5]]))
shot('s44', dai=3.0, **VH(), hu=BAN_DA + [dict(loai='vat', ten='chen', vi=[-1.85, 0.81, 4.0], rot=[0, 0, 1.57])], nv=dict(ton=TONg(dict(hd='nga', vi=TON_G, huong=-60, day=99), khong_chop=True, bieucam_co=dict(blink=1)), vl=VLg(dung([-1.9, 4.2], 90))),
     may=MAY_VUON, hk=dict(loc='sepia(0.5) saturate(1.1) brightness(0.65)'), am=dict(sfx=[['go-duc', 0.6, 0.5]]))
# ĐOẠN F — SAU
shot('s45', dai=5.0, boicanh='vuon-thuoc', gio='chang-vang', nv=dict(vl=VLg(tt([-1.9, 4.2], 70, head=[0.45, 0, 0], handR=[-0.2, 0.85, 0.05], fingR='relax'), nhin=[[0, [-0.6, 0.2, 4.2]]], khong_chop=True, bieucam_co=dict(sad=0.7, surprised=0.2))), may=[cam(goc=-30, xa=1.1, fov=30)],
     thoai=[dan(0.4, 'Cảm giác ấy không sao nói thành lời. Lần đầu tiên giết người — mà người bị giết lại là chính sư phụ mình.')])
shot('s46', dai=3.0, boicanh='vuon-thuoc', gio='chang-vang', hu=BAN_DA, nv=dict(vl=VLg(dung([-1.9, 4.2], 70), tt([-1.9, 4.2], 90, t0=1.2, spine=[0.6, 0, 0], handL=[0.15, 0.6, 0.45], fingL='cam'), cam=CU_PHU + [['tui', 'leftHand', dict(pos=[0, -0.03, 0.05])]])),
     may=MAY_VUON, hk=dict(loc='brightness(0.75)'), am=dict(nen=[['gio', 0.4]]))
shot('s47', dai=3.0, boicanh='vuon-thuoc', gio='chang-vang', nv=dict(vl=VLg(di([-1.9, 4.2], [-6.8, 3.8], 0.2, 3.0), cam=CU_PHU + TUI_TON, bieucam_co=dict(sad=0.6))), may=MAY_VUON, hk=dict(loc='brightness(0.72)'))
shot('s48', dai=4.0, **KN, nv=dict(vl=dict(ma=VL, hd=[dung([-0.6, 0.0], 90)], cam=CU_PHU + TUI_TON, bieucam_co=dict(sad=0.6)), x=dict(ma=TON, hd=[dict(hd='roi', tu=[0.5, 0.0, 0.0], huong_roi=90, t0=0.6)], khong_chop=True, bieucam_co=dict(blink=1))),
     may=[dict(t=0, vi=[2.4, 1.8, -4.6], nhin=[1.2, 0.2, 0], fov=50)], am=dict(nen=[['gio', 0.5]], nhac='im'))
shot('s49', dai=3.0, **KN, nv=dict(vl=dict(ma=VL, hd=[tt([-0.6, 0.0], 90, handL=[0.12, 1.0, 0.4], fingL='cam', head=[0.4, 0, 0])], cam=CU_PHU + [['tui', 'leftHand', dict(pos=[0, -0.03, 0.05])]], nhin=[[0, 'nv:vl:tayT']])),
     hu=[dict(loai='loe-diem', vi=[-0.2, 1.05, 0.12], tu=0.8, mau='vang', co=0.06)], may=[dict(t=0, vi=[0.2, 1.4, 0.8], nhin=[-0.25, 1.0, 0.1], fov=36)])
shot('s50', dai=3.6, **CU('dem', '#2a3048', True), hu=[dict(loai='than-thuc', vi=[0, 1.4, 0], r=3, tu=0.6)],
     nv=dict(vl=dict(ma=VL, hd=[dung([0.8, 1.8], 180), dung([0.2, 0.4], 0, t0=1.0)], cam=CU_PHU + TUI_TON)), may=[dict(t=0, vi=[1.6, 1.6, -1.8], nhin=[0.4, 1.2, 1.2], fov=52)], am=dict(sfx=[['huyen-ao', 1.2, 0.2]]))
shot('s51', dai=5.0, **CU('dem', '#2a3048', True), hu=[dict(loai='loe-diem', vi=[0.27, 1.02, 0.78], tu=0.3, mau='xanh', co=0.08)], nv=dict(vl=dict(ma=VL, hd=[tt([0.2, 0.4], 0, handR=[-0.05, 1.0, 0.38], fingR='cam', head=[0.45, 0, 0])], cam=CU_PHU + TUI_TON + [['hat-chau-la', 'rightHand', dict(pos=[0, 0.03, 0.02])]], nhin=[[0, 'nv:vl:tayP']])),
     may=[dict(t=0, vi=[0.3, 1.25, 1.25], nhin=[0.2, 1.02, 0.78], fov=28)], thoai=[dan(0.3, 'Từ ba ngày trước, mọi ký tự trên hạt châu đã biến mất — thay vào đó là một hình lá cây.')])
shot('s52', dai=5.0, **CU('dem', '#2a3048', True), hu=[dict(loai='ngu-hanh', vi=[0.2, 1.6, 0.95], r=0.35, tu=0.6, sang=[0.35, 0.35, 1.3, 0.35, 0.35], cho=1)], nv=dict(vl=dict(ma=VL, hd=[tt([0.2, 0.4], 0, handR=[-0.05, 1.0, 0.38], fingR='cam', head=[0.2, 0, 0])], cam=CU_PHU + TUI_TON + [['hat-chau-la', 'rightHand', dict(pos=[0, 0.03, 0.02])]])),
     may=[dict(t=0, vi=[1.0, 1.5, 2.3], nhin=[0.2, 1.4, 0.6], fov=44)], thoai=[dan(0.3, 'Tư Đồ Nam nói — trong ngũ hành, thuỷ nguyên tố đã viên mãn; giờ cần mộc nguyên tố. Lão đã nhiều lần giục Vương Lâm rời Hằng Nhạc, đi tìm vật liệu thuộc tính mộc.')])
shot('s53', dai=3.0, **CU('dem', '#2a3048', True), nv=dict(vl=dict(ma=VL, hd=[dung([0.2, 0.4], 0)], cam=CU_PHU + TUI_TON, khong_chop=True, bieucam_co=dict(relaxed=0.4))), may=[cam(goc=20, xa=0.6, fov=26)], thoai=[nghi(0.3, 'Giờ thì ta hiểu rồi — tu vi của ta… là Ngưng Khí tầng mười bốn.')])
# ĐOẠN G — MỘNG
shot('s54', dai=2.6, **CU('dem', '#2a3048', True), hu=[dict(loai='hut-tui', nv='vl', tay='tayP', tu_vi=[-0.5, 0.9, -0.7], r=0.1, tu=0.3, den=1.4)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.9, -0.35], huong=0, cao=0.48)], cam=CU_PHU, bieucam=[[0, dict(blink=0.5)], [1.6, dict(blink=1)]])), may=[dict(t=0, vi=[0.6, 1.5, 0.2], nhin=[-0.9, 0.6, -1.0], fov=42)], hk=dict(fade_ra=0.6))
shot('s55', dai=6.0, **MC, hu=[QD(tu=0, r=4, noi=[[0.2, 6]])], nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 0)])), may=[dict(t=0, vi=[1.6, 1.0, 3.2], nhin=[0, 2.5, -3], fov=52)], hk=dict(fade_vao=0.5),
     thoai=[tdn(0.2, 'Khá lắm — có phong thái lão phu năm xưa! Vương Lâm, nhớ kỹ: giới tu chân tàn khốc — cá lớn nuốt cá bé. Ngươi còn giữ cái tâm tính chất phác như trước — e là sống không lâu.')])
shot('s56', dai=7.0, **MC, hu=[QD(tu=-5, noi=[[3.0, 9]])], nv=dict(vl=dict(ma=VL, hd=[tt([0, 0], 0, head=[0.3, 0, 0]), tt([0, 0], 0, t0=1.0, head=[-0.2, 0, 0])], bieucam_co=dict(relaxed=0.3))), may=[cam(goc=-25, xa=1.2, fov=32)],
     chu=[dict(text='Tập sau: Kiếp tới', kieu='giua', tu=5.6, den=7.0)], hk=dict(fade_ra=0.6),
     thoai=[vl(0.6, 'Tiền bối — tu luyện tiếp theo, có phải nên chuẩn bị Trúc Cơ? Khẩu quyết Trúc Cơ, vãn bối không biết chút nào.'),
            tdn(None, 'Lão phu biết là được. Trúc Cơ mới thật sự bước vào hàng tu tiên — rất khó. Tốt nhất tìm chỗ u tĩnh bế quan. Linh tuyền, tuyết thuỷ — không dùng được nữa; lúc Trúc Cơ cần linh khí khổng lồ — phải chuẩn bị rất nhiều sương.'),
            vl(None, 'Sương thì dễ — chỉ tốn thời gian.')], am=dict(nhac='tram', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-27', tieu_de='Tiên Nghịch — Tập 27: Chén trà', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
