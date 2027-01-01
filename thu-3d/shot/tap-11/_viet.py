# Sinh shot Tập 11 "Đoạt Linh" (Chương 21–22) theo kich-ban/tap-11.md. Chạy: python shot/tap-11/_viet.py
# Bối cảnh: 'chinh-vien' sân đan phòng (cửa (6.6,·,-1), lửa lò) · 'dai-trach' (hồi tưởng sepia) · 'trong-nha' (gian Hoả viện 1 giường [-0.9,·,-1.2], gầm giường ≈ [-0.9, 0.05, -1.2])
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
from _chung import ten
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
def di(tu, den, t0, t1, **k): return dict(hd='di', tu=tu, den=den, t0=t0, t1=t1, **k)
def tt(vi, huong, t0=None, **p):
    d = dict(hd='tu-the', vi=vi, huong=huong, p=p)
    if t0 is not None: d['t0'] = t0
    return d
def cam(nv, bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def nghi(at, text, vai='vl', nv='vl'): return noi(vai, nv, at, text, nghi=True)
VL, VT, TU, CHU, MN, VH = 'vuong-lam-15t-ao-do', 'vuong-trac-ao-do', 'tu-su-muoi', 'chu-su-ty', 'mat-ngua', 'vuong-hao-dong-tu'
CVT = dict(boicanh='chinh-vien', gio='chang-vang')
LO = dict(loai='anh-sang', vi=[6.8, 1.0, -1.0], mau=0xff6a30, manh=4, xa=6)
def nhom(**ov):
    d = dict(vt=dict(ma=VT, hd=[dung([4.4, 0.6], -100, 'sau')], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.3)), chu=dict(ma=CHU, hd=[dung([3.3, 0.9], 80, 'chap')], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.3)),
             tu=dict(ma=TU, hd=[dung([4.0, -0.6], -20, 'khoanh')], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.2, happy=0.3)), mn=dict(ma=MN, hd=[dict(hd='toa-thien', vi=[5.2, 1.6], huong=-120)], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.3, happy=0.3)),
             vl=dict(ma=VL, hd=[dung([2.0, 1.6], 100)], nhin=[[0, 'nv:vt']]))
    d.update(ov); return {k: v for k, v in d.items() if v is not None}
TOAN = dict(t=0, vi=[3.2, 1.4, 4.2], nhin=[3.4, 1.2, 0.6], fov=46)
PH = lambda gio='dem', **bc: dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': '#2a3048', 'den': True, **bc})
BAN = dict(loai='ban', vi=[0.5, 0, -0.5], w=1.0, d=0.6, h=0.72)
GAM = [-0.2, 0.06, -0.75]  # bát đá sát chân giường (giường là khối đặc, không có gầm)
VLG = lambda **k: dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, **k)])

# ---------- A ----------
shot('s01', dai=3.0, **CVT, nv=nhom(), hu=[LO], may=[TOAN], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Hạt châu đã có chín đám mây. Tới đan phòng lĩnh thuốc, Vương Lâm chạm mặt Vương Trác — kẻ tưởng cậu đã về quê làm thợ mộc.')])
shot('s02', dai=2.6, **CVT, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 11: Đoạt Linh', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. khẩu chiến ----------
shot('s03', dai=4.6, **CVT, nv=nhom(mn=dict(ma=MN, hd=[dict(hd='toa-thien', vi=[5.2, 1.6], huong=-120, p=dict(head=[-0.25, 0, 0]))], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.5, blink=0.4))), hu=[LO], may=[cam('mn', goc=-20, xa=1.1, cao=-0.1, fov=32)],
     thoai=[noi('tsh', 'mn', 0.3, 'Vương sư đệ bế quan mấy tháng không biết rồi — đây là trò cười lớn nhất Hằng Nhạc dạo này. Đúng như Từ sư muội nói: nó toàn dùng trò vô sỉ mới lọt vào nội môn.')])
ten(S, 's03', 'sư huynh mặt ngựa — nội môn', tu=0.3)
shot('s04', dai=4.0, **CVT, nv=nhom(vt=dict(ma=VT, hd=[dung([4.4, 0.6], -100, 'sau', p=dict(head=[-0.2, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.7, angry=0.3))), hu=[LO, dict(loai='vat', ten='hoa-vang', vi=[4.6, 0.02, 0.9])],
     may=[dict(t=0, vi=[3.3, 0.9, 1.7], nhin=[4.4, 1.6, 0.6], fov=38)], thoai=[noi('vt', 'vt', 0.3, 'Vừa rồi làm ta giật mình! Hoá ra mày vào được là nhờ thế. Nhưng với cái tư chất của mày, cả đời đừng mong Ngưng Khí tầng một — cần gì ở đây làm trò cười, bôi nhọ Vương gia.')])
shot('s05', dai=4.6, **CVT, nv=nhom(chu=dict(ma=CHU, hd=[dung([3.3, 0.9], 60, 'chap', p=dict(head=[0, 0, 0.15]))], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.3, blink=0.3)), vl=dict(ma=VL, hd=[dung([2.0, 1.6], 100)], nhin=[[2.4, 'nv:chu']])), hu=[LO],
     may=[cam('chu', goc=30, xa=0.9, fov=32)], thoai=[noi('nu', 'chu', 0.3, 'Vương sư đệ nói thế không đúng. Thiên tư tuy quan trọng, nhưng nghị lực cũng then chốt. Tu tiên vốn là việc nghịch thiên — không có đại nghị lực, thiên tư tốt mấy cũng vô dụng.')])
shot('s06', dai=3.6, **CVT, nv=nhom(tu=dict(ma=TU, hd=[di([4.0, -0.6], [4.2, 0.1], 0, 0.8), tt([4.2, 0.1], -60, t0=0.8, spine=[0.1, 0, 0.15], handR=[-0.2, 1.1, 0.3], fingR='palm')], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.5, angry=0.3))), hu=[LO],
     may=[dict(t=0, vi=[2.6, 1.5, 2.4], nhin=[4.2, 1.3, 0.3], fov=40)], thoai=[noi('nu', 'tu', 0.6, 'Vương sư huynh nói cũng đâu có sai! Nhìn hắn ngu ngu ngơ ngơ thế kia — chẳng giống người tu tiên chút nào.')])
TU2 = dict(ma=TU, hd=[dung([4.2, 0.1], -60, 'khoanh')], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.4))
shot('s07', dai=3.6, **CVT, nv=nhom(tu=TU2, vl=dict(ma=VL, hd=[dung([2.0, 1.6], 100)], nhin=[[0, 'nv:vt'], [0.9, 'nv:chu'], [1.8, 'nv:tu'], [2.7, 'nv:vt']], bieucam=[[0.2, dict(happy=0.6)]])), hu=[LO], may=[cam('vl', goc=-30, xa=0.85, fov=30)],
     thoai=[nghi(0.4, 'Hiểu rồi. Vương Trác thích Chu sư tỷ. Còn cô họ Từ này thích Vương Trác — nên lúc nãy mới cố phá đám.')], am=dict(sfx=[['cuoi-xa', 0.2, 0.2, 0.6]]))
shot('s08', dai=3.6, **CVT, nv=nhom(tu=TU2, vt=dict(ma=VT, hd=[dung([4.4, 0.6], -100, 'sau')], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.7))), hu=[LO], may=[cam('vt', goc=-25, xa=0.9, fov=30)],
     thoai=[noi('vt', 'vt', 0.2, 'Vương Lâm, ta khuyên mày rời Hằng Nhạc đi cho lành. Không thì cuối năm tỉ thí nội môn — với cái thân xác của mày, không chết cũng tàn phế.')])
shot('s09', dai=5.0, boicanh='bai-khao-hach', gio='trua', nv=dict(a=dict(ma='de-tu-hnp', mau=[0.78, 0.22, 0.2], hd=[tt([-1.2, 0], 90, handR=[-0.3, 1.5, 0.5], fingR='sword')]), b=dict(ma='de-tu-hnp', mau=[0.7, 0.2, 0.2], hd=[tt([1.2, 0], -90, handR=[-0.1, 1.3, 0.6], handL=[0.1, 1.3, 0.6], fingR='palm', fingL='palm')])),
     hu=[dict(loai='kiem-quang', a=[-1.0, 1.4, 0], b=[0, 1.3, 0], tu=0.6, den=1.6), dict(loai='loe-diem', vi=[0.6, 1.3, 0], tu=0.6, mau='vang', co=1.0), dict(loai='bui-no', vi=[0.1, 1.3, 0], tu=1.6, co=0.8), dict(loai='ban', vi=[0, 0, -3], w=1.0, d=0.6, h=1.0), dict(loai='vat', ten='ngoc-boi', vi=[0, 1.05, -3]), dict(loai='loe-diem', vi=[0, 1.15, -3], tu=0, mau='lam', co=0.4)],
     may=[dict(t=0, vi=[0, 1.8, 5], nhin=[0, 1.2, -1], fov=46)], hk=dict(va=[[1.6, 0.5]], loc='sepia(0.2)'), thoai=[dan(0.2, "Cuối mỗi năm, nội môn đệ tử tỉ thí. Kẻ thắng được tặng pháp bảo. Tranh hai thứ: mười người mạnh nhất toàn nội môn — và 'tân nhân vương' trong số đệ tử mới vào năm đó.")])
shot('s10', dai=3.0, **CVT, nv=nhom(vl=dict(ma=VL, hd=[dung([2.0, 1.6], 100, 'sau')], nhin=[[0, 'nv:vt']], bieucam_co=dict(neutral=1, happy=0.1))), hu=[LO], may=[cam('vl', goc=-30, xa=0.85, fov=30)],
     thoai=[noi('vl', 'vl', 0.2, 'Không dám phiền ngươi lo. Ta tàn phế hay chết — liên quan gì tới ngươi?')])
shot('s11', dai=3.6, **CVT, nv=nhom(vt=dict(ma=VT, hd=[dung([4.4, 0.6], -100, 'sau', p=dict(head=[0.1, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.9))), hu=[LO], may=[cam('vt', goc=-15, xa=0.8, fov=28)],
     thoai=[noi('vt', 'vt', 0.2, 'Ta nể tình họ hàng. Mày đã không biết điều — tới lúc tỉ thí, đừng trách ta không nương tay!')])
shot('s12', dai=5.6, boicanh='dai-trach', gio='chieu', nv=dict(bc=dict(ma='bac-ca', hd=[ngoi([0, 0.45, -1.0], 0, 'dui', p=dict(handR=[-0.5, 1.2, 0.3], fingR='sword'))], nhin=[[0, 'nv:vt']], bieucam_co=dict(angry=0.5)), vt=dict(ma='vuong-trac', hd=[ngoi([1.2, 0.35, 0.2], -120)], nhin=[[0, 'nv:bc']])),
     hu=[dict(loai='ghe', vi=[0, 0, -1.0], cao=0.45), dict(loai='ghe', vi=[1.2, 0, 0.2], cao=0.35)], may=[dict(t=0, vi=[2.6, 1.3, 2.2], nhin=[0.6, 1.0, -0.4], fov=40)], hk=dict(loc='sepia(0.75)', fade_vao=0.3, fade_ra=0.3),
     thoai=[noi('bc', 'bc', 0.2, '…thằng lão nhị dẻo miệng dỗ ông nội chia phần lớn gia sản cho nó… may mà họ hàng sáng mắt, giúp cha lấy lại…', vong=True), dan(None, 'Từ nhỏ, Vương Trác nghe cha kể: nhà Vương Lâm là nỗi nhục của Vương gia. Lớn lên, hắn mơ hồ thấy không phải thế… nhưng tính ngạo từ bé — đến cả cha mình, hắn cũng coi thường.')])
S[-1]['nv']['vt']['tam'] = None; S[-1]['nv']['vt'].pop('tam')
shot('s13', dai=2.6, **CVT, nv=nhom(tu=dict(ma=TU, hd=[tt([4.2, 0.1], -30, spine=[0.1, 0, -0.15])], nhin=[[0, 'nv:vt']], bieucam_co=dict(surprised=0.8)), chu=dict(ma=CHU, hd=[dung([3.3, 0.9], 80, 'chap')], nhin=[[0, 'nv:vt']], bieucam_co=dict(surprised=0.5)), mn=dict(ma=MN, hd=[dict(hd='toa-thien', vi=[5.2, 1.6], huong=-120)], nhin=[[0, 'nv:vt']], bieucam_co=dict(surprised=0.5))),
     hu=[LO], may=[dict(t=0, vi=[2.4, 1.5, 3.0], nhin=[4.2, 1.3, 0.5], fov=42)], thoai=[noi('nu', 'tu', 0.2, 'Hai người… là họ hàng?')])
shot('s14', dai=5.4, **CVT, nv=nhom(tu=dict(ma=TU, hd=[tt([4.2, 0.1], -20, handR=[-0.05, 1.05, 0.35], fingR='cam', spine=[0.1, 0, 0])], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.6, sad=0.3))), hu=[LO], may=[cam('tu', goc=-30, xa=1.0, fov=32)],
     thoai=[noi('nu', 'tu', 0.2, 'Vương Trác ca ca, hắn không hiểu lòng tốt của huynh, huynh đừng giận! Huynh là người tốt, thông minh hơn hắn — đợi sau này hắn chịu thiệt tự nhiên sẽ hiểu. Nhà muội cũng có họ hàng như thế đấy!')])
shot('s15', dai=2.6, **CVT, nv=nhom(vt=dict(ma=VT, hd=[dung([4.4, 0.6], -100, 'sau')], nhin=[[0, 'nv:tu']], bieucam_co=dict(angry=0.5, surprised=0.5))), hu=[LO], may=[cam('vt', goc=-25, xa=0.8, fov=30)])
shot('s16', dai=4.0, **CVT, nv=nhom(vl=dict(ma=VL, hd=[dung([2.0, 1.6], 100), dung([2.0, 1.6], 100, 'chap', t0=0.8, cui=0.2)], nhin=[[0, 'nv:vt']], bieucam_co=dict(happy=0.8)), chu=dict(ma=CHU, hd=[dung([3.3, 0.9], 80, 'chap', cui=0.25)], bieucam_co=dict(happy=0.8, blink=0.6)),
     vt=dict(ma=VT, hd=[dung([4.4, 0.6], -100, 'sau')], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=1))), hu=[LO], may=[TOAN], thoai=[noi('vl', 'vl', 0.4, 'Vương Trác, xem ra ta hiểu lầm ngươi thật rồi. Được — lòng tốt của ngươi, Vương Lâm ta khắc ghi trong lòng. Cảm ơn nhé.')])
# ---------- C. Vương Hạo ----------
VH0 = lambda **k: dict(ma=VH, hd=[dung([6.0, -0.8], -110, 'chong-hong', **k)], nhin=[[0, 'nv:vt']])
shot('s17', dai=3.6, **CVT, nv=dict(vh=dict(ma=VH, hd=[di([6.8, -1.0], [6.0, -0.8], 0.6, 1.4), dung([6.0, -0.8], -110, 'chong-hong', t0=1.4, p=dict(head=[-0.2, 0, 0]))], bieucam_co=dict(happy=0.5, angry=0.2))),
     hu=[LO, dict(loai='khoi', vi=[6.6, 1.2, -1.0], cao=2.0, n=30, co=0.4, a=0.35)], may=[dict(t=0, vi=[3.4, 1.4, 1.6], nhin=[6.2, 1.4, -0.9], fov=42)], am=dict(sfx=[['go', 0.6, 0.3]], nen=[['lua', 0.2]]))
ten(S, 's17', 'Vương Hạo — đồng tử đan phòng của Tam sư huynh', tu=1.4)
shot('s18', dai=3.6, **CVT, nv=dict(vh=VH0(), vt=dict(ma=VT, hd=[dung([4.4, 0.6], -60, 'sau')])), hu=[LO], may=[cam('vh', goc=-20, xa=1.0, fov=32)],
     thoai=[noi('vh', 'vh', 0.2, 'Hôm nay Đoạt Linh Đan chưa ra lò, các ngươi chờ đấy. Chủ nhân luyện xong, ta sẽ gọi từng người vào.')])
shot('s19', dai=3.4, **CVT, nv=dict(vt=dict(ma=VT, hd=[dung([4.4, 0.6], 80, 'sau', p=dict(head=[0.25, 0, 0]))], bieucam_co=dict(angry=0.8, sad=0.2))), hu=[LO], may=[cam('vt', goc=25, xa=0.8, fov=30)],
     thoai=[dan(0.2, 'Vương Hạo là đồng tử của Tam sư huynh, lo hết việc vặt ở đan phòng. Đắc tội nó — đãi ngộ mỗi tháng sẽ bị bớt xén không ít.')])
shot('s20', dai=2.4, **CVT, nv=dict(vh=dict(ma=VH, hd=[dung([6.0, -0.8], -110), di([6.0, -0.8], [2.6, 2.2], 0.8, 2.4, chuky=0.6)], nhin=[[0, 'nv:vl']], bieucam=[[0.4, dict(happy=1)]]), vl=dict(ma=VL, hd=[dung([2.0, 1.6], 100)])), hu=[LO], may=[TOAN])
GOC = lambda: dict(vl=dict(ma=VL, hd=[dung([1.2, 3.0], 60)], nhin=[[0, 'nv:vh']]), vh=dict(ma=VH, hd=[dung([1.8, 3.4], -120)], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.6)))
shot('s21', dai=5.0, **CVT, nv=GOC(), hu=[LO, dict(loai='chau-cay', vi=[0.6, 0, 3.8], co=1.2)], may=[dict(t=0, vi=[0.4, 1.4, 4.6], nhin=[1.5, 1.3, 3.2], fov=36)],
     thoai=[noi('vh', 'vh', 0.2, 'Anh Thiết Trụ! Chúc mừng anh vào nội môn! Em định tìm anh nói chuyện mà ở đây bị trói chân chết tiệt, chẳng đi đâu được. Lời người khác anh đừng để bụng — sau này có gì cứ tìm em!')])
shot('s22', dai=2.6, **CVT, nv=GOC(), hu=[LO], may=[cam('vl', goc=-30, xa=0.8, fov=30)], thoai=[noi('vl', 'vl', 0.3, 'Vương Hạo… cảm ơn ngươi.')])
S[-1]['nv']['vl']['bieucam_co'] = dict(happy=0.4)
shot('s23', dai=4.0, **CVT, nv=dict(GOC(), vh=dict(ma=VH, hd=[dung([1.8, 3.4], -120, p=dict(head=[0.25, 0, 0], handR=[-0.05, 1.7, 0.05], fingR='relax'))], bieucam_co=dict(sad=0.6))), hu=[LO], may=[cam('vh', goc=25, xa=0.85, fov=30)],
     thoai=[noi('vh', 'vh', 0.2, 'Hôm ở đại trạch, em định nói đỡ cho anh mấy câu… mà cha em trừng mắt, ý là không muốn em dây vào. Anh đừng trách em nhé.')])
shot('s24', dai=3.0, **CVT, nv=GOC(), hu=[LO], may=[cam('vl', goc=-30, xa=0.85, fov=30)], thoai=[noi('vl', 'vl', 0.2, 'Chuyện qua rồi, nhắc làm gì. Giờ ta chỉ muốn một lòng tu luyện, sớm đạt Ngưng Khí tầng một.')])
shot('s25', dai=3.6, **CVT, nv=dict(vl=dict(ma=VL, hd=[tt([1.2, 3.0], 60, handR=[-0.05, 1.0, 0.38], fingR='palm'), tt([1.2, 3.0], 60, t0=1.6, handR=[-0.05, 1.0, 0.38], fingR='fist')]), vh=dict(ma=VH, hd=[tt([1.8, 3.4], -120, handR=[0.2, 1.02, 0.42], fingR='cam')], nhin=[[0, [3, 1.5, 1]], [0.8, 'nv:vl']], bieucam=[[1.8, dict(blink=1, happy=0.8)]])),
     hu=[LO, dict(loai='loe-diem', vi=[1.5, 1.05, 3.2], tu=1.0, mau='trang', co=0.2)], may=[cam('vl', bo='tayP', goc=40, xa=0.55, cao=0.1, fov=30)])
shot('s26', dai=2.6, **CVT, nv=dict(GOC(), vh=dict(ma=VH, hd=[dung([1.8, 3.4], -120), di([1.8, 3.4], [6.6, -0.8], 0.9, 2.6, chuky=0.55)], bieucam_co=dict(surprised=0.5))), hu=[LO], may=[TOAN],
     thoai=[noi('tam', None, 0.2, 'Vương Hạo!', vong=True), noi('vh', 'vh', None, 'Dạ! Tới ngay!')])
shot('s27', dai=3.4, **CVT, nv=dict(vl=dict(ma=VL, hd=[tt([1.2, 3.0], 60, handR=[-0.05, 1.05, 0.35], fingR='palm')], nhin=[[0, 'nv:vl:tayP']])), hu=[LO, dict(loai='vat', ten='linh-thach', vi=[-9, -9, -9]), dict(loai='hut', vi=[1.1, 1.0, 3.25], tu=1.8, den=2.6)],
     may=[cam('vl', goc=20, xa=0.8, fov=30)], thoai=[nghi(0.8, 'Đoạt Linh Đan… ba viên.')])
S[-1]['hu'] = [LO]
shot('s28', dai=4.0, **CVT, nv=nhom(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[1.6, 2.4], huong=80)]), mn=dict(ma=MN, hd=[dict(hd='toa-thien', vi=[5.2, 1.6], huong=-120)], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.4)),
     vt=dict(ma=VT, hd=[tt([3.8, 0.9], 100, spine=[0.15, 0, 0.1], handR=[-0.1, 1.2, 0.3], fingR='palm')], nhin=[[0, 'nv:chu']], bieucam_co=dict(happy=0.7)), tu=dict(ma=TU, hd=[dung([4.0, 0.3], 60, 'khoanh')], nhin=[[0, 'nv:vt']], bieucam_co=dict(angry=0.5))), hu=[LO], may=[TOAN], am=dict(nen=[['lua', 0.15]]))
shot('s29', dai=3.0, boicanh='chinh-vien', gio='dem', may=[dict(t=0, vi=[2.0, 1.2, 4.0], nhin=[6.0, 4.5, -3], fov=46)], hu=[LO], hk=dict(fade_vao=0.3))
KHAY = [['bat', 'rightHand', dict(pos=[0.05, 0, 0.05])]]
shot('s30', dai=4.4, boicanh='chinh-vien', gio='dem', nv=dict(vh=dict(ma=VH, hd=[tt([6.0, -0.8], -110, handL=[0.12, 1.0, 0.35], handR=[-0.12, 1.0, 0.35], fingL='palm', fingR='palm')], bieucam_co=dict(sad=0.5, happy=0.3)),
     vl=dict(ma=VL, hd=[di([2.0, 1.6], [5.2, -0.3], 0.4, 2.0), tt([5.2, -0.3], 70, t0=2.0, handR=[-0.05, 1.0, 0.4], fingR='cam'), dung([5.2, -0.3], 70, 'chap', t0=3.0, cui=0.2)], bieucam=[[3.0, dict(happy=0.6)]])),
     hu=[LO, dict(loai='vat', ten='linh-thach', vi=[5.75, 1.02, -0.62]), dict(loai='vat', ten='linh-thach', vi=[5.85, 1.02, -0.78])], may=[dict(t=0, vi=[4.0, 1.5, 1.8], nhin=[5.6, 1.2, -0.5], fov=40)],
     thoai=[nghi(3.0, 'Tình nghĩa của Vương Hạo… ta nhớ.')])
# ---------- D. thí nghiệm ----------
shot('s31', dai=3.6, **PH(), hu=[BAN, dict(loai='vat', ten='hat-chau-9', vi=[0.35, 0.76, -0.45], tu=2.4), dict(loai='vat', ten='ho-lo', vi=[0.55, 0.74, -0.6], tu=2.4), dict(loai='vat', ten='ho-lo', vi=[0.7, 0.74, -0.45], tu=2.4)],
     nv=dict(vl=dict(ma=VL, hd=[dung([0.4, 1.9], 0, p=dict(head=[0.05, 0.4, 0])), di([0.4, 1.9], [0.5, 0.2], 1.2, 2.0), tt([0.5, 0.2], 180, t0=2.0, spine=[0.3, 0, 0], handR=[-0.05, 0.9, 0.4], fingR='cam')])), may=[dict(t=0, vi=[1.8, 1.5, -1.0], nhin=[0.5, 1.0, 0.6], fov=44)],
     thoai=[dan(0.3, 'Bốn viên Đoạt Linh Đan, cậu chưa uống. Cậu muốn làm một thí nghiệm với hạt châu.')])
VLB = lambda **k: dict(ma=VL, hd=[ngoi([0.5, 0.45, 0.15], 180, **k)])
shot('s32', dai=4.6, **PH(), hu=[BAN, dict(loai='vat', ten='hat-chau-9', vi=[0.35, 0.76, -0.45]), dict(loai='vat', ten='ho-lo', vi=[0.55, 0.74, -0.6]), dict(loai='vat', ten='ho-lo', vi=[0.7, 0.74, -0.45])],
     nv=dict(vl={**VLB(), 'nhin': [[0, [0.6, 0.8, -0.55]], [1.4, [0.35, 0.8, -0.45]], [2.8, [0.6, 0.8, -0.55]]], 'bieucam': [[0, dict(sad=0.4)], [2.4, dict(happy=0.3, surprised=0.3)]]}), may=[cam('vl', goc=-25, xa=0.85, fov=30)],
     thoai=[nghi(0.3, 'Sương là gốc rễ tu luyện sau này — hết sương, tu luyện sẽ chậm lắm… Nhưng nếu châu có đám mây thứ mười — biết đâu có dị biến. Sương hết thì lại tích.')])
BAT = [-0.2, 0.78, -0.4]
shot('s33', dai=5.0, **PH(), hu=[BAN, dict(loai='vat', ten='bat', vi=[0.4, 0.76, -0.45], co=1.2), dict(loai='linh-dich', vi=[0.4, 0.8, -0.45], tu=1.6, muc=0.6)], nv=dict(vl=dict(ma=VL, hd=[tt([0.5, 0.2], 180, handR=[-0.02, 1.02, 0.5], fingR='cam', spine=[0.35, 0, 0])], cam=[['ho-lo', 'rightHand', dict(rot=[2.3, 0, 0])]])),
     may=[dict(t=0, vi=[0.95, 1.2, 0.05], nhin=[0.4, 0.8, -0.45], fov=34)], am=dict(sfx=[['nuoc', 0.6, 0.2], ['chuong-cao', 1.8, 0.15, 2.0]]))
shot('s34', dai=3.0, **PH(), hu=[BAN, dict(loai='vat', ten='bat', vi=[0.4, 0.76, -0.45], co=1.2), dict(loai='linh-dich', vi=[0.4, 0.8, -0.45], tu=0, muc=0.6)], nv=dict(vl={**VLB(), 'nhin': [[0, [0.4, 1.0, -0.45]], [1.2, [0.4, 1.3, 2.5]]], 'bieucam': [[0.4, dict(relaxed=0.6)], [1.2, dict(surprised=0.7)]]}),
     may=[cam('vl', goc=-30, xa=0.85, fov=30)], thoai=[nghi(1.3, 'Hương này… mà bay ra ngoài, người trong phái sẽ để ý!')])
shot('s35', dai=3.4, **PH(), hu=[BAN, dict(loai='vat', ten='bat', vi=[0.4, 0.76, -0.45], co=1.2), dict(loai='linh-dich', vi=[0.4, 0.8, -0.45], tu=0, hut=0.6, muc=0.6), dict(loai='vat', ten='hat-chau-9', vi=[0.4, 0.79, -0.45], tu=0.5)],
     may=[dict(t=0, vi=[0.75, 1.05, -0.15], nhin=[0.4, 0.8, -0.45], fov=30)], thoai=[nghi(1.8, 'Không thúc ngay được…')], am=dict(sfx=[['vut-nhanh', 0.6, 0.15, 0.5]]))
shot('s36', dai=3.4, **PH(), hu=[BAN, dict(loai='vat', ten='bat', vi=GAM, co=1.2), dict(loai='linh-dich', vi=[GAM[0], GAM[1] + 0.03, GAM[2]], tu=0, muc=0.6), dict(loai='vat', ten='hat-chau-9', vi=[GAM[0], GAM[1] + 0.03, GAM[2]])],
     nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, p=dict(handL=[0.05, 0.3, 0.3], handR=[-0.05, 0.3, 0.3], fingL='cam', fingR='cam'))])), may=[dict(t=0, vi=[0.8, 1.2, 0.8], nhin=[-0.8, 0.7, -1.1], fov=42)],
     thoai=[dan(0.3, 'Hai tháng nay cậu vẫn chưa dẫn được linh khí vào người — nhưng kiểu thở này, giờ thành thói quen, ngay cả khi không tĩnh toạ.')])
S[-1]['nv']['vl']['cam'] = [['linh-thach', 'rightHand']]
PS = PH('sang-suong', cuaSang='#c8ccd4')
shot('s37', dai=3.0, **PS, hu=[BAN, dict(loai='vat', ten='bat', vi=GAM, co=1.2), dict(loai='linh-dich', vi=[GAM[0], GAM[1] + 0.02, GAM[2]], tu=0, muc=0.3), dict(loai='vat', ten='hat-chau-9', vi=[GAM[0], GAM[1] + 0.03, GAM[2]])],
     may=[dict(t=0, vi=[0.05, 0.5, -0.5], nhin=[-0.2, 0.08, -0.75], fov=34)], chu=[dict(text='Sáng hôm sau', kieu='goc', tu=0.2, den=3.0)])
shot('s38', dai=4.0, **PS, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, p=dict(handR=[-0.02, 1.35, 0.15], fingR='cam')), dict(hd='toa-thien', t0=1.2, vi=[-0.9, -1.2], cao=0.48, huong=90)])), hu=[BAN, dict(loai='hao-quang', nv='vl', tu=1.4, den=4.0, mau='vang', manh=0.5)],
     may=[cam('vl', goc=40, xa=1.1, fov=32)], am=dict(sfx=[['trong-nho', 1.6, 0.2], ['trong-nho', 2.3, 0.2], ['trong-nho', 3.0, 0.2]]))
shot('s39', dai=4.6, **PH(), nv=dict(vl=VLG(bieucam=[[0.4, dict(sad=0.4, happy=0.2)]])), hu=[BAN, dict(loai='suong', vi=[-0.75, 1.25, -1.2], tu=0.2)], may=[cam('vl', goc=40, xa=0.9, fov=30)],
     thoai=[noi('vl', 'vl', 0.8, 'Đoạt Linh Đan… cũng như thuốc của Tôn Đại Trụ, chỉ là thuốc có linh khí. Uống xong người khoẻ, đầu tỉnh, đến đói cũng không thấy — nhưng vẫn không tụ được một tia linh khí.')])
S[-1]['nv']['vl']['bieucam'] = [[0.4, dict(sad=0.4, happy=0.2)]]; S[-1]['nv']['vl']['hd'][0].pop('bieucam', None)
shot('s40', dai=3.6, **PH(), nv=dict(vl={**VLG(), 'bieucam_co': dict(angry=0.4, sad=0.3)}), may=[cam('vl', goc=20, xa=0.7, fov=28)], thoai=[nghi(0.3, 'Vương Trác ba tháng là xong tầng một… Thiên tư — quả là gốc của tu tiên. Nhưng ta có hạt châu. Linh khí ta không thiếu. Thời gian… rồi sẽ thành.')])
shot('s41', dai=3.4, **PH(), hu=[dict(loai='vat', ten='bat', vi=GAM, co=1.2), dict(loai='linh-dich', vi=[GAM[0], GAM[1] + 0.01, GAM[2]], tu=0, den=1.6, muc=0.1), dict(loai='linh-dich', vi=[GAM[0], GAM[1] + 0.04, GAM[2]], tu=1.6, muc=0.9), dict(loai='vat', ten='hat-chau-9', vi=[GAM[0], GAM[1] + 0.03, GAM[2]])],
     nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[0.15, -0.35], huong=-130, quy=0.01, p=dict(spine=[0.6, 0, 0], handR=[-0.05, 0.35, 0.45], fingR='cam'))], cam=[['ho-lo', 'rightHand', dict(rot=[2.3, 0, 0])]])), may=[dict(t=0, vi=[0.5, 0.8, -0.1], nhin=[-0.3, 0.3, -0.8], fov=42)], am=dict(sfx=[['nuoc', 1.6, 0.3]]))
shot('s42', dai=3.0, **PH(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[0.15, -0.35], huong=-130, quy=0.01, p=dict(handR=[-0.02, 1.55, 0.15], fingR='cam', head=[-0.55, 0, 0]))], cam=[['ho-lo', 'rightHand', dict(rot=[2.6, 0, 0])]])), may=[cam('vl', goc=30, xa=0.9, fov=30)], am=dict(nhac='im'))
# ---------- E. tán công ----------
DUNG = lambda tu, den: dict(loai='hao-quang', nv='vl', tu=tu, den=den, mau='vang', manh=0.9)
shot('s43', dai=4.0, **PH(), nv=dict(vl=VLG()), hu=[DUNG(0.6, 4.0)], may=[cam('vl', goc=40, xa=1.1, fov=32)], thoai=[dan(0.4, 'Lần này dòng nóng đậm hơn mọi lần — như có hình có khối.')], am=dict(sfx=[['trong-nho', 1.0, 0.2], ['trong-nho', 1.8, 0.2]]))
shot('s44', dai=4.4, **PH(), nv=dict(vl=VLG(p=dict(spine=[-0.1, 0, 0], chest=[-0.1, 0, 0]))), hu=[DUNG(0, 4.4), dict(loai='noi-cong', nv='vl', tu=0, den=4.4, da=[])], cham=[[1.0, 4.0, 0.5]],
     may=[cam('vl', bo='nguc', goc=20, xa=0.9, cao=0.1, fov=32)], hk=dict(rung=[[1.0, 0.03], [2.0, 0.04], [3.0, 0.05]]), am=dict(sfx=[['trong', 1.2, 0.3], ['trong', 2.0, 0.35], ['trong', 2.8, 0.4], ['trong', 3.5, 0.45]]))
shot('s45', dai=3.0, **PH(), nv=dict(vl=VLG(), ), hu=[DUNG(0, 3.0)], may=[cam('vl', goc=30, xa=0.7, fov=28)], hk=dict(rung=[[0.5, 0.05]]))
S[-1]['nv']['vl']['bieucam'] = [[0, dict(angry=0.8, sad=0.4, blink=1)], [2.2, dict(surprised=1, angry=0.6)]]
shot('s46', dai=3.6, **PH(), nv=dict(vl=VLG()), hu=[dict(loai='gan-xanh', nv='vl', tu=0, den=3.6), DUNG(0, 3.6)], may=[cam('vl', bo='nguc', goc=55, xa=0.95, cao=0.2, fov=32)], am=dict(sfx=[['trong-nho', 0.2, 0.3], ['trong-nho', 0.65, 0.3], ['trong-nho', 1.1, 0.3], ['trong-nho', 1.55, 0.3], ['trong-nho', 2.0, 0.3]]))
shot('s47', dai=5.0, **PH(), nv=dict(vl=VLG()), hu=[DUNG(0, 5.0)], may=[dict(t=0, vi=[0.9, 1.4, 0.6], nhin=[-0.8, 0.9, -1.1], fov=40)], hk=dict(loc='sepia(0.3)'),
     thoai=[dan(0.2, 'Trước đây, linh khí từ thuốc quá ít — còn không nhanh bằng lúc linh căn kém của cậu làm nó thất thoát. Nhưng sương trong hạt châu đậm linh khí tới mức không thể tin nổi. Giờ nó không kịp thoát — mà dồn lại.')])
shot('s48', dai=3.6, **PH(), nv=dict(vl={**VLG(), 'bieucam': [[0, dict(angry=0.9)], [2.0, dict(surprised=0.8)]]}), hu=[dict(loai='gan-xanh', nv='vl', tu=0, den=3.6), dict(loai='loe-dau', nv='vl', tu=2.0, mau='trang')] if False else [dict(loai='gan-xanh', nv='vl', tu=0, den=3.6)],
     may=[cam('vl', goc=20, xa=0.65, fov=28)], hk=dict(rung=[[0, 0.03], [1.0, 0.03], [2.0, 0.03], [3.0, 0.03]], loe=[[2.0, 0.3]]), thoai=[nghi(2.1, 'Hít vào là hút… vậy thở ngược — có phải là xả ra?')])
shot('s49', dai=3.4, **PH(), nv=dict(vl=VLG(p=dict(chest=[0.08, 0, 0]))), hu=[dict(loai='gan-xanh', nv='vl', tu=0, den=3.4)], may=[cam('vl', goc=40, xa=0.9, fov=30)],
     thoai=[dan(0.3, 'Kiểu thở ngược ấy — người tu chân ai cũng biết. Đó là bước đầu của tán công: xả sạch tu vi để tu lại từ đầu.')])
GM = [dict(loai='vat', ten='bat', vi=GAM, co=1.2), dict(loai='vat', ten='hat-chau-9', vi=[GAM[0], GAM[1] + 0.03, GAM[2]])]
shot('s50', dai=5.6, **PH(), nv=dict(vl=VLG()), hu=GM + [dict(loai='tan-cong', nv='vl', dich=[GAM[0], GAM[1] + 0.05, GAM[2]], tu=0.3, den=5.6)], cham=[[0.8, 4.8, 0.45]],
     may=[dict(t=0, vi=[1.0, 0.9, 0.9], nhin=[-0.55, 0.55, -1.0], fov=46)], am=dict(sfx=[['gio', 0.5, 0.3, 4.6], ['huyen-ao', 1.0, 0.2, 4.0]]))
shot('s51', dai=3.6, **PH(), nv=dict(vl={**VLG(), 'bieucam': [[2.4, dict(sad=0.6, aa=0.4)]]}), hu=GM + [dict(loai='tan-cong', nv='vl', dich=[GAM[0], GAM[1] + 0.05, GAM[2]], tu=0, den=3.6, xam=1.2)],
     may=[dict(t=0, vi=[0.9, 1.2, 0.5], nhin=[-0.85, 0.9, -1.1], fov=42)], thoai=[dan(0.3, 'Thứ cuối cùng thoát ra không còn là linh khí — là hoá linh thảo Tôn Đại Trụ từng bỏ vào cơm cậu. Hạt châu không thèm hút.')], am=dict(sfx=[['cop', 2.6, 0.2]]))
shot('s52', dai=4.6, boicanh='trong-nha', gio='sang', bc=dict(cuaSang='#f0e0b0'), nv=dict(ton=dict(ma='ton-dai-tru', hd=[dict(hd='tay-vai', vi=[0.3, -0.4], huong=-140, nv='vl', vai='phai'), dung([0.3, -0.4], 20, 'sau', t0=2.2, tu_huong=-140)], bieucam=[[2.2, dict(sad=0.6)]]), vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.2, -0.9], huong=20)])),
     may=[dict(t=0, vi=[1.4, 1.3, 0.6], nhin=[-0.1, 0.8, -0.8], fov=42)], hk=dict(loc='sepia(0.6)', fade_vao=0.3, fade_ra=0.3),
     thoai=[dan(0.2, 'Muốn khử hoá linh thảo chỉ có hai cách: dùng thật nhiều linh khí mài dần — cách Tôn Đại Trụ làm rồi bỏ dở vì tiếc thuốc. Hoặc tán công — xả sạch linh khí trong người. Giờ cậu đã có đủ linh khí để xả.')])
shot('s53', dai=3.6, **PH(), nv=dict(vl=VLG()), hu=[dict(loai='tan-cong', nv='vl', dich=[GAM[0], GAM[1] + 0.05, GAM[2]], tu=0, den=3.6, xam=0)], may=[dict(t=0, vi=[1.4, 1.5, 1.0], nhin=[0.2, 1.2, -1.0], fov=46)], hk=dict(toc=[0, 3.6, 0.5, 0.5]),
     chu=[dict(text='Một ngày một đêm', kieu='goc', tu=0.2, den=3.6)])
shot('s54', dai=3.6, **PH(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90), dict(hd='nam', t0=0.8, vi=[-0.9, -1.0], huong=180, cao=0.48, nghieng=True)], bieucam=[[1.0, dict(sad=0.6, blink=0.7)], [2.8, dict(blink=1)]])),
     may=[dict(t=0, vi=[0.4, 1.2, -0.2], nhin=[-0.9, 0.6, -1.0], fov=40)], thoai=[nghi(1.2, 'Suýt… mất mạng. Từ nay… không uống sương bừa nữa…')], am=dict(sfx=[['cop', 0.9, 0.3]]))
# ---------- F. kết ----------
PT = PH('dem', cuaSang='#3a4a6a', den=False)
shot('s55', dai=4.0, **PT, hu=[dict(loai='vat', ten='bat', vi=GAM, co=1.2), dict(loai='vat', ten='hat-chau-9', vi=[GAM[0], GAM[1] + 0.03, GAM[2]], den=1.6) if False else dict(loai='vat', ten='hat-chau-10', vi=[GAM[0], GAM[1] + 0.03, GAM[2]]),
     dict(loai='loe-diem', vi=[GAM[0], GAM[1] + 0.06, GAM[2] + 0.02], tu=0.6, mau='trang', co=0.15), dict(loai='suong', vi=[GAM[0], GAM[1] + 0.04, GAM[2]], tu=0.6)], cham=[[0.6, 3.2, 0.5]],
     may=[dict(t=0, vi=[-0.02, 0.42, -0.6], nhin=[-0.2, 0.08, -0.75], fov=30)], am=dict(sfx=[['chuong-cao', 0.8, 0.12, 2.5]]))
shot('s56', dai=4.0, **PT, nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.9, -1.0], huong=180, cao=0.48, nghieng=True)], bieucam_co=dict(blink=1))), hu=[dict(loai='vat', ten='bat', vi=GAM, co=1.2), dict(loai='vat', ten='hat-chau-10', vi=[GAM[0], GAM[1] + 0.03, GAM[2]]), dict(loai='loe-diem', vi=[GAM[0], GAM[1] + 0.06, GAM[2]], tu=0, mau='trang', co=0.1)],
     may=[dict(t=0, vi=[1.2, 1.3, 1.2], nhin=[-0.6, 0.4, -1.0], fov=44, den=dict(fov=40))], thoai=[dan(0.4, 'Trong lúc cậu ngủ… đám mây thứ mười đã xuất hiện.')], chu=[dict(text='Tập sau: Mười mây', kieu='giua', tu=3.0, den=4.0)], hk=dict(fade_ra=0.5), am=dict(nhac='huyen', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-11', tieu_de='Tiên Nghịch — Tập 11: Đoạt Linh', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
