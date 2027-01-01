# Sinh shot Tập 13 "Ngưng khí" (Chương 25–26) theo kich-ban/tap-13.md. Chạy: python shot/tap-13/_viet.py
# Bối cảnh: 'mong-canh' (B43; bc rung/dong) · 'trong-nha' (gian Hoả viện B41) · 'suoi-nui' hạ lưu · 'dong-mon' · 'hnp-khu' đêm (Tạp Vụ Xứ, cửa sổ bóng người)
#           'phong-luu' (MỚI: cửa TRÁI x=-2.6, TH vách PHẢI x=2.6, bàn + đèn (0.3,·,-1.5), ghế Lưu (0.2,·,-0.55) quay phải, giường + ngăn bí mật sau-trái)
# Lưu ý nội dung: cảnh bổ rìu không quay trực diện — chỉ bóng trên vách (bc bongVach) + mặt VL + tiếng; xác nằm ngoài khung.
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
VL, LUU, TH, LQ, AT = 'vuong-lam-15t-ao-do', 'hoang-thu-lang', 'truong-ho', 'ly-truong-lao', 'hoang-y-de-tu'
BAN = [0.12, 0.1, 0.09]  # áo đỏ thấm tạp chất đen kịt
PH = lambda gio='dem', **bc: dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': '#2a3048', 'den': True, 'tuongTruoc': True, **bc})
BANP = dict(loai='ban', vi=[0.5, 0, -0.5], w=1.0, d=0.6, h=0.72)
MC = lambda **bc: dict(boicanh='mong-canh', gio='dem', bc=bc)
HL5 = [['ho-lo', 'hips', dict(pos=[0.16, 0, 0.1])], ['ho-lo', 'hips', dict(pos=[-0.16, 0, 0.1])], ['ho-lo', 'hips', dict(pos=[0.2, 0, -0.05])], ['ho-lo', 'hips', dict(pos=[-0.2, 0, -0.05])], ['ho-lo', 'hips', dict(pos=[0, 0, -0.17])]]
THIEN = lambda **k: dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, **k)])
VAO = dict(fade_vao=0.35)
SUOI = lambda gio='chieu': dict(boicanh='suoi-nui', gio=gio)
HK = dict(boicanh='hnp-khu', gio='trang-dem')
PL = lambda **bc: dict(boicanh='phong-luu', gio='dem', bc=bc)
RIU = dict(loai='vat', ten='riu', vi=[2.42, 0, 1.15], rot=[0, 0, 0.22])
# vị trí trong phòng Lưu
LUU_NGOI = lambda **k: dict(ma=LUU, hd=[ngoi([0.2, 0.45, -0.55], 90, **k)])
TH_DUNG = [1.6, -0.35]
def tx(vi, huong, goc, t0=None, dao=None, **k):  # tư thế gốc + đè tham số; dao = dao động tay
    d = tt(vi, huong, t0, **{**goc, **k})
    if dao: d['dao'] = dao
    return d
DAM = lambda vi=[1.55, -0.35], **k: tx(vi, 90, dict(spine=[0.25, 0, 0], handR=[-0.05, 1.15, 0.6], fingR='fist', handL=[0.2, 1.0, 0.0], fingL='fist'), **k)  # Lưu đâm dao tới
TH_VACH = lambda **k: tx([2.32, -0.35], -90, dict(spine=[-0.12, 0, 0], handL=[0.25, 1.25, 0.15], handR=[-0.25, 1.2, 0.15], fingL='palm', fingR='palm', head=[-0.15, 0, 0]), **k)
DAO = [['dao-gam', 'rightHand', dict(rot=[1.5708, 0, 0])]]
VL_CUA = [-2.2, 0.1]
VL_NIEM = lambda **k: tx(VL_CUA, 90, dict(handR=[-0.12, 1.42, 0.55], fingR='sword', handL=[0.2, 0.95, 0.1], fingL='fist', spine=[0.1, 0, 0]), **k)

# ---------- A. mở ----------
shot('s01', dai=3.0, **MC(), nv=dict(vl=dict(ma=VL, hd=[tt([0, 0], 0, handR=[-0.02, 1.5, 0.15], fingR='cam', head=[-0.3, 0, 0])], cam=HL5 + [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]], bieucam_co=dict(happy=1, aa=0.4))),
     may=[cam(goc=-20, xa=1.0, fov=32)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Hạt châu chứa một mộng cảnh — một ngày trong đó bằng mười ngày ngoài đời. Vương Lâm tìm được cách mang linh tuyền vào.')])
shot('s02', dai=2.6, **PH(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 13: Ngưng khí', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. một năm trong hai tháng ----------
shot('s03', dai=4.4, **MC(), nv=dict(vl=dict(THIEN(), cam=HL5, bieucam_co=dict(blink=1))), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=4.4, tu_vung=[-5, 5, -5, 5], mau=[0.75, 0.85, 1])],
     may=[dict(t=0, vi=[1.6, 1.6, 3.2], nhin=[0, 0.7, 0], fov=44)], hk=VAO, chu=[dict(text='Mỗi ngày 3 lần · mỗi lần hơn 20 canh giờ ≈ 6 ngày', kieu='nho', y=0.18, tu=0.6, den=4.2)],
     thoai=[dan(0.4, 'Mỗi ngày cậu vào mộng cảnh ba lần. Hai tháng bên ngoài — trong đó là một năm tu luyện.')])
shot('s04', dai=2.6, **MC(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.02, 1.5, 0.15], fingR='cam', head=[-0.35, 0, 0])), dict(hd='toa-thien', t0=1.2, vi=[0, 0], huong=0)],
     cam=HL5[:4] + [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]])), hu=[dict(loai='tho-nap', nv='vl', tu=1.3, den=2.6)], may=[cam(goc=30, xa=1.3, cao=0.1, fov=34)],
     thoai=[dan(0.2, 'Có linh tuyền, cơm cũng chẳng cần ăn. Ngày ngày chỉ có tĩnh toạ, thổ nạp.')])
shot('s04b', dai=2.6, **PH(den=False), hu_=None, hu=[BANP, dict(loai='vat', ten='ho-lo', vi=[0.35, 0.74, -0.45]), dict(loai='vat', ten='hat-chau-so', vi=[0.6, 0.76, -0.5])], nv=dict(vl=dict(ma=VL, hd=[ngoi([0.5, 0.45, 0.15], 180, p=dict(handR=[-0.05, 0.9, 0.45], fingR='cam', spine=[0.3, 0, 0]))],
     nhin=[[0, [0.6, 0.78, -0.5]]], bieucam=[[0, dict(blink=1)], [0.5, dict(blink=0)]])), may=[dict(t=0, vi=[1.3, 1.2, 0.5], nhin=[0.5, 0.9, -0.3], fov=40)])
S[-1].pop('hu_'); S[-1]['hu'].append(dict(loai='den-dau', vi=[0.9, 0.74, -0.7])); S[-1]['sang_toi_da'] = 2.2
shot('s05', dai=3.6, **MC(), nv=dict(vl=dict(THIEN(), bieucam=[[0, dict(blink=1, angry=0.5)], [1.6, dict(blink=1, sad=0.5)], [2.4, dict(blink=1, angry=0.8)]])), may=[cam(goc=15, xa=0.75, fov=30)],
     thoai=[nghi(0.8, 'Vương Trác ba tháng là tầng một… ta không cam lòng.')])
shot('s06', dai=4.0, boicanh='hnp-khu', gio='sang', nv=dict(d1=dict(ma='de-tu-hnp', hd=[di([-2, 0.4], [9, 0.2], 0, 4.0)]), d2=dict(ma='nu-de-tu', hd=[di([12, -0.4], [2, -0.3], 0, 4.0)]), d3=dict(ma='de-tu-hnp', mau=[0.55, 0.15, 0.12], hd=[di([4, 0.5], [13, 0.6], 0.5, 4.0)])),
     may=[dict(t=0, vi=[3, 2.2, 7], nhin=[10, 1.0, -3], fov=46)],
     thoai=[dan(0.3, 'Vương Lâm chỉ là trò cười của cả phái — ghen tị thì nhiều, để ý thì ít. Tôn Đại Trụ đã quên hẳn. Thoáng nhớ tới — lão lập tức nổi giận, rồi gạt đi.')])
shot('s07', dai=3.6, **PH(), hu=[BANP], nv=dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.6], 90, p=dict(handR=[-0.02, 1.02, 0.35], fingR='cam')), ngoi([-0.9, 0.48, -0.6], 90, t0=1.4, p=dict(handR=[-0.05, 1.02, 0.14], fingR='cam', spine=[0.1, 0, 0]))],
     cam=[['hat-chau-so', 'rightHand', dict(pos=[0, 0.03, 0.02])]], bieucam=[[1.2, dict(blink=0.7)], [2.2, dict(blink=1)]])), may=[cam(bo='nguc', goc=30, xa=0.8, fov=32)],
     thoai=[dan(0.3, 'Lần nào sắp vào mộng, cậu cũng cất châu vào ngực trước. Hai tháng — không một ai phát hiện.')])
shot('s08', dai=5.0, boicanh='hang', gio='dem', nv=dict(lq=dict(ma=LQ, hd=[dict(hd='toa-thien', vi=[0.6, -0.4], huong=-90)], bieucam_co=dict(blink=1))),
     hu=[dict(loai='to-linh-khi', nv='lq', tu=0, den=5, tu_vung=[-1.5, 2.2, -1.6, 1.2], mau=[0.7, 1, 0.85]), dict(loai='cam-che', vi=[-2.0, 1.0, 0], r=1.3, tu=3.0)],
     may=[dict(t=0, vi=[-1.4, 1.2, 1.1], nhin=[0.6, 0.8, -0.4], fov=42)], hk=dict(loc='sepia(0.3) saturate(0.8)', vignette=0.25), sang_toi_da=2.5,
     thoai=[dan(0.3, 'Cả giới tu chân Triệu quốc, hiếm ai xa xỉ tới mức lấy nước đậm linh khí làm cơm hằng ngày — chỉ mấy lão quái chiếm hang linh khí đậm nhất núi mới có đặc quyền ấy. Tôn Đại Trụ mà biết — chắc đau lòng tới mức một chưởng đập chết đệ tử.'),
            dan(None, 'Triệu quốc vốn chẳng phải đất linh khí thịnh. Thứ nước này mà đem luyện đan — tỉ lệ thành đan chắc tăng hẳn.')])
shot('s08b', dai=2.2, **PH(), hu=[BANP], nv=dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.6], 90, p=dict(handR=[-0.02, 1.52, 0.15], fingR='cam', head=[-0.45, 0, 0]))], cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]])),
     may=[cam(goc=40, xa=1.0, fov=34)], am=dict(sfx=[['nuoc', 0.2, 0.3, 1.6]]))
# ---------- C. đột phá Ngưng Khí tầng một ----------
shot('s09', dai=4.0, **MC(), nv=dict(vl=dict(THIEN(), bieucam_co=dict(blink=1))), hu=[dict(loai='tho-nap', nv='vl', tu=0, den=4, manh=0.95), dict(loai='to-linh-khi', nv='vl', tu=0, den=4, tu_vung=[-4, 4, -4, 4], mau=[0.6, 1, 0.8])],
     may=[cam(goc=35, xa=1.2, cao=0.1, fov=34)], hk=VAO, am=dict(sfx=[['gio-manh', 0.3, 0.15, 3.5], ['huyen-ao', 0.5, 0.2, 3.4]], nhac='huyen', nhac_to=0.35))
shot('s10', dai=4.4, **MC(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.12, 0.62, 0.3], fingR='palm'))], bieucam_co=dict(blink=1))),
     hu=[dict(loai='kien-bo', nv='vl', tu=0, den=4.4, day=3.6)], cham=[[0.8, 3.6, 0.5]], may=[cam(bo='nguc', goc=40, xa=0.95, cao=0.05, fov=34)], am=dict(sfx=[['huyen-ao', 0.2, 0.2, 4.0]]))
shot('s11', dai=3.6, **MC(), nv=dict(vl=dict(ma=VL, mau=[0.45, 0.12, 0.1], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), hu=[dict(loai='tap-chat', nv='vl', tu=0, den=3.6), dict(loai='kien-bo', nv='vl', tu=0, den=3.6, day=0.1)],
     may=[cam(bo='nguc', goc=-30, xa=0.9, fov=34)], thoai=[dan(0.3, 'Những giọt đen hôi thối thấm ra khỏi người — cậu hoàn toàn không hay.')])
shot('s12', dai=5.6, **MC(rung=[1.2, 4.4]), nv=dict(vl=dict(ma=VL, mau=[0.3, 0.1, 0.08], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), hu=[dict(loai='quang-bac', nv='vl', tu=1.2, den=5.6)],
     cham=[[1.2, 4.4, 0.5]], may=[dict(t=0, vi=[1.7, 1.5, 3.2], nhin=[0, 0.8, 0], fov=46, den=dict(fov=52))], hk=dict(rung=[[1.2, 0.4]], loe=[[1.2, 0.6]]), am=dict(sfx=[['chuong-cao', 1.2, 0.5, 4.0], ['no', 1.2, 0.2]], nhac='huyen', nhac_to=0.45))
shot('s13', dai=3.6, **MC(), nv=dict(vl=dict(ma=VL, mau=[0.3, 0.1, 0.08], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], khong_chop=True, bieucam=[[0, dict(blink=1)], [1.0, dict(blink=0, relaxed=0.3)]])),
     hu=[dict(loai='loe-dau', nv='vl', tu=1.2, dai=0.5)], may=[cam(goc=10, xa=0.6, fov=28, den=dict(fov=26.3))], am=dict(sfx=[['chuong-cao', 1.2, 0.2, 1.5]]))
shot('s14', dai=3.2, **MC(), nv=dict(vl=dict(ma=VL, mau=[0.3, 0.1, 0.08], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(relaxed=0.4))), may=[cam(goc=-10, xa=0.65, fov=28)], hk=dict(loc='brightness(0.85)'),
     thoai=[dan(0.3, 'Tuổi thơ lần lượt lướt qua… cậu nhìn chúng bình thản, như nhìn chuyện của người khác.')])
shot('s14b', dai=3.0, boicanh='nha-vuong', gio='chieu', nv=dict(cha=dict(ma='cha', hd=[dung([8.6, 1.2], -90, 'sau')], bieucam_co=dict(happy=0.5, sad=0.3)), me=dict(ma='me', hd=[dung([8.6, 2.0], -90, 'chap')], bieucam_co=dict(happy=0.4, sad=0.4))),
     may=[dict(t=0, vi=[12.5, 1.5, 1.9], nhin=[8.6, 1.3, 1.6], fov=40)], hk=dict(loc='sepia(0.6) blur(0.6px) brightness(1.05)', vignette=0.35, fade_vao=0.3, fade_ra=0.3))
shot('s15', dai=5.0, **MC(), nv=dict(vl=dict(ma=VL, mau=[0.3, 0.1, 0.08], hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam=[[0, dict(relaxed=0.3)], [1.8, dict(sad=0.6, blink=0.5)]])), may=[cam(goc=20, xa=0.8, fov=30)],
     thoai=[dan(0.2, 'Sách chép: Ngưng Khí tầng một như một cánh cửa — đẩy được là bước vào hàng tu tiên, từ đó dứt bỏ trần duyên, hoá giải chấp niệm.'), nghi(None, 'Ta chặt được mọi thứ tục trần… nhưng không chặt được tình cha mẹ.')])
shot('s16', dai=4.0, **MC(dong=0), nv=dict(vl=dict(ma=VL, mau=[0.3, 0.1, 0.08], hd=[dung([0, 0], 30), tt([0, 0], 30, t0=1.6, handR=[-0.15, 1.35, 0.5], fingR='palm')], nhin=[[0, [2, 2, 4]], [1.6, [0.5, 1.4, 1.6]]], bieucam=[[0.4, dict(surprised=0.8)]])),
     may=[dict(t=0, vi=[-1.2, 1.5, 2.6], nhin=[0.5, 1.3, 0.6], fov=46)], thoai=[nghi(0.6, 'Như người mù được sáng mắt.')])
shot('s17', dai=2.4, **MC(dong=0), nv=dict(vl=dict(ma=VL, mau=[0.3, 0.1, 0.08], hd=[dung([0, 0], 30)], bieucam=[[0.3, dict(angry=0.3)]])), hu=[dict(loai='ran-kinh', tu=0.3, den=1.0)], may=[dict(t=0, vi=[2.2, 1.4, 3.0], nhin=[0, 1.1, 0], fov=44)],
     hk=dict(rung=[[0.3, 0.15]], loe=[[1.6, 0.8]]), am=dict(sfx=[['gio-manh', 0.3, 0.3, 1.0]]))
shot('s18', dai=4.0, **PH(), hu=[BANP, dict(loai='suong', vi=[-0.55, 0.98, -0.5], tu=0.8)], nv=dict(vl=dict(ma=VL, mau=BAN, hd=[ngoi([-0.9, 0.48, -0.6], 90, p=dict(handR=[-0.1, 0.85, 0.42], fingR='cam', spine=[0.15, 0, 0]))], cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]],
     nhin=[[0, 'nv:vl:tayP']], bieucam=[[1.8, dict(happy=0.7)]])), may=[cam(goc=35, xa=1.1, cao=-0.1, fov=34)], sang_toi_da=2.5, thoai=[nghi(1.6, 'Giờ ta cảm được linh khí trời đất rồi.')])
shot('s19', dai=3.0, **PH(), hu=[BANP], nv=dict(vl=dict(ma=VL, mau=BAN, hd=[dung([0.0, 0.5], 160), tt([0.0, 0.5], 160, t0=1.0, spine=[0.35, 0, 0], head=[0.4, 0, 0], handL=[0.2, 1.0, 0.2], handR=[-0.2, 1.0, 0.2], fingL='palm', fingR='palm')],
     bieucam=[[0.3, dict(angry=0.6, sad=0.3)], [1.8, dict(happy=0.8, aa=0.3)]])), may=[cam(goc=-20, xa=1.5, fov=34)],
     thoai=[dan(1.0, 'Ai qua tầng một cũng thải ra tạp chất — bước bắt buộc của việc cải tạo thân thể.')])
# ---------- D. tắm suối, ba pháp thuật ----------
shot('s20', dai=3.6, boicanh='dong-mon', gio='chieu', nv=dict(vl=dict(ma=VL, mau=BAN, hd=[di([-6, 1.2], [6, 1.2], 0, 3.0, chuky=0.42)])), may=[dict(t=0, vi=[0.5, 1.5, 7.5], nhin=[0, 1.6, 0], fov=46)], am=dict(nen=[['gio', 0.2]], sfx=[['vut', 0.8, 0.15]]))
shot('s21', dai=4.6, **SUOI(), nv=dict(vl=dict(ma=VL, mau=[0.55, 0.22, 0.2], hd=[dict(hd='mu-nuoc', vi=[-1.0, 3.2], huong=180, chuky=0.9)])), hu=[dict(loai='nuoc-den', vi=[-1.0, 0.04, 2.55], huong=[1, -0.15], tu=0, den=4.6, dai=3.5)],
     may=[dict(t=0, vi=[1.6, 1.1, 3.6], nhin=[-0.9, 0.3, 2.6], fov=42)], am=dict(nen=[['suoi', 0.3]], sfx=[['nuoc', 0.6, 0.35, 3.5]]))
shot('s22', dai=4.6, **SUOI(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[0.6, -0.6], huong=90, cao=0.22)], bieucam_co=dict(relaxed=0.6))), hu=[dict(loai='vat', ten='ao-do', vi=[1.5, 0.08, 0.3], rot=[0, 0.5, 0])],
     may=[dict(t=0, vi=[2.4, 2.0, 2.2], nhin=[0.6, 0.3, -0.6], fov=44)], am=dict(nen=[['suoi', 0.25], ['chim', 0.15]]),
     thoai=[dan(0.3, 'Sách Ngưng Khí tam thiên còn chép ba pháp thuật — ai tới tầng một cũng dùng được: dẫn lực thuật, hoả cầu thuật, địa liệt thuật.')])
shot('s23', dai=5.6, boicanh='bien-may', gio='chieu', nv=dict(at=dict(ma=AT, mau=[0.4, 0.16, 0.5], hd=[dict(hd='dung-kiem', duong=[[0, -5, 2.25, -5], [5.6, 6, 4.55, -9]], lech=60)])),
     hu=[dict(loai='phi-kiem', duong=[[0, -5, 2.2, -5], [5.6, 6, 4.5, -9]], mau='tim', nam=True, co=1.5)], may=[dict(t=0, vi=[0, 2.4, 2.5], nhin=[-4, 2.6, -5], fov=44, den=dict(nhin=[5, 4.2, -9]))],
     hk=dict(fade_vao=0.4, fade_ra=0.4, loc='sepia(0.2)', vignette=0.2), chu=[dict(text='Tàng Kinh Các — kiếm tu', kieu='goc', tu=0.3, den=5.4)],
     thoai=[dan(0.2, 'Hằng Nhạc năm trăm năm trước thống nhất Triệu quốc — giờ tuy suy, Tàng Kinh Các vẫn giữ rất nhiều pháp môn. Trưởng bối thường khuyên chọn kiếm tu: dồn toàn bộ tu vi vào một thanh phi kiếm — về sau khó tiến, nhưng giai đoạn đầu uy lực lớn. Dẫn lực thuật chính là nền tảng để điều khiển phi kiếm.')])
NGOI_DA = lambda **p: tt([0.6, -0.6], 90, **({'drop': 0.6, 'footL': [0.15, 0.1, 0.45], 'footR': [-0.15, 0.1, 0.45]} | p))
VLD = lambda *hd, **k: dict(ma=VL, hd=list(hd), **k)
shot('s24', dai=3.6, **SUOI(), nv=dict(vl=VLD(dict(hd='nam', vi=[0.6, -0.6], huong=90, cao=0.22), dict(hd='toa-thien', t0=0.5, vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(handR=[-0.05, 1.15, 0.3], fingR='sword')),
     dict(hd='toa-thien', t0=2.4, vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(handR=[-0.05, 0.95, 0.55], fingR='sword')), bieucam=[[0.5, dict(surprised=0.4, happy=0.3)]])),
     may=[cam(goc=-35, xa=1.4, fov=36)], am=dict(nen=[['suoi', 0.25]]))
shot('s25', dai=4.4, **SUOI(), nv=dict(vl=VLD(dict(hd='toa-thien', vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(handR=[-0.05, 0.95, 0.55], fingR='sword')), dict(hd='toa-thien', t0=1.0, vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(handR=[-0.05, 1.0, 0.5], fingR='sword')),
     dict(hd='toa-thien', t0=1.8, vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(handR=[-0.05, 0.95, 0.55], fingR='sword')))), hu=[dict(loai='lua-ngon', nv='vl', tu=3.0, den=3.45)], cham=[[3.0, 3.5, 0.5]],
     may=[cam(bo='tayP', goc=-60, xa=0.5, cao=0.05, fov=30)], am=dict(sfx=[['tach', 3.0, 0.3], ['tach', 3.5, 0.15]]))
shot('s26', dai=2.6, **SUOI(), nv=dict(vl=VLD(dict(hd='toa-thien', vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(head=[0, 0.3, 0])), dict(hd='toa-thien', t0=1.2, vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(head=[0, -0.3, 0])), bieucam_co=dict(happy=0.5, sad=0.6))),
     may=[cam(goc=-25, xa=0.8, fov=30)], thoai=[noi('vl', 'vl', 0.3, 'Thiên tư… lại là thiên tư!')])
shot('s27', dai=4.0, **SUOI(), nv=dict(vl=VLD(dict(hd='toa-thien', vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(handL=[0.42, 0.25, 0.25], fingL='palm', handR=[-0.05, 0.9, 0.35], fingR='sword', spine=[0.25, 0, 0.2])), nhin=[[0, [1.0, 0.2, -0.3]]])),
     hu=[dict(loai='vet-nut', vi=[1.02, 0.26, -0.32], huong=20, dai=0.3, tu=1.6), dict(loai='bui-no', vi=[1.02, 0.26, -0.32], tu=1.6, co=0.15)], may=[dict(t=0, vi=[1.9, 1.3, 0.9], nhin=[0.8, 0.45, -0.5], fov=40)],
     hk=dict(va=[[1.6, 0.15]]), am=dict(sfx=[['tach', 1.6, 0.5], ['go-duc', 1.6, 0.2]]))
shot('s28', dai=3.0, **SUOI(), nv=dict(vl=VLD(dict(hd='toa-thien', vi=[0.6, -0.6], huong=90, cao=0.22), bieucam_co=dict(angry=0.3, sad=0.4))), may=[cam(goc=-30, xa=0.75, fov=30)],
     thoai=[nghi(0.3, 'Cái này… xuống núi lừa phàm nhân thì được. Đem ra đánh nhau — vô dụng.')])
shot('s29', dai=4.4, **SUOI(), nv=dict(vl=VLD(dict(hd='toa-thien', vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(handR=[-0.08, 0.85, 0.55], fingR='sword', handL=[0.2, 0.5, 0.2])), nhin=[[0, [1.85, 0.1, -0.4]]], bieucam_co=dict(angry=0.4))),
     hu=[dict(loai='dan-luc', vi=[1.85, 0.0, -0.4], tu=0.4, len=1.2, cao=0.2, roi=3.6)], cham=[[1.0, 3.0, 0.6]], may=[dict(t=0, vi=[2.4, 0.8, 1.2], nhin=[1.3, 0.45, -0.5], fov=42)], am=dict(sfx=[['chuong-cao', 1.0, 0.12, 2.5], ['cop', 3.8, 0.2]]))
shot('s30', dai=4.4, **SUOI(), nv=dict(vl=VLD(dict(hd='toa-thien', vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(handR=[-0.08, 0.85, 0.55], fingR='sword')), dict(hd='toa-thien', t0=3.0, vi=[0.6, -0.6], huong=90, cao=0.22, p=dict(head=[0.2, 0, 0])), bieucam=[[3.0, dict(angry=0.5)]])),
     hu=[dict(loai='dan-luc', vi=[1.85, 0.0, -0.4], tu=0.0, len=0.8, cao=0.15, roi=2.2)], may=[cam(goc=-40, xa=1.1, fov=34)],
     thoai=[nghi(0.3, 'Dẫn lực thuật — thành công nhiều nhất. Nói trắng ra: khống chế vật cách không. Luyện thuần rồi, tới tầng hai thì luyện được ngự vật thuật; qua tầng ba, vào tầng bốn — là tới Kiếm Linh Các chọn phi kiếm. Dồn hết vào nó.')])
# ---------- E. án mạng ở Tạp Vụ Xứ ----------
CUA_SO = dict(loai='bong-nguoi', vi=[-4.0, 1.6, -2.1], w=1.1, h=0.8, kieu='cai')
shot('s31', dai=3.6, **HK, hu=[CUA_SO], nv=dict(vl=dict(ma=VL, hd=[di([-11, 0.4], [-5.2, 0.3], 0, 2.4), dung([-5.2, 0.3], 90, t0=2.4, p=dict(head=[0, 0, 0.25]))], nhin=[[2.4, [-4.0, 1.6, -2.1]]])),
     may=[dict(t=0, vi=[0.0, 1.7, 3.3], nhin=[-6.0, 1.2, -1.2], fov=46)], am=dict(nen=[['de', 0.2], ['gio', 0.15]]), thoai=[dan(2.4, 'Giờ đã tới tầng một, mắt sáng tai thính.')])
shot('s32', dai=5.0, **HK, hu=[CUA_SO], nv=dict(vl=dict(ma=VL, hd=[dung([-3.15, -1.9], -90, p=dict(head=[0, 0, -0.2], spine=[0, 0, -0.1]))], bieucam_co=dict(angry=0.3))),
     may=[dict(t=0, vi=[-2.2, 1.55, 0.2], nhin=[-3.7, 1.45, -2.1], fov=40)],
     thoai=[noi('th', None, 0.3, 'Lưu sư huynh! Lúc đầu huynh giao tôi chặt củi, nói đủ một trăm cân là xong — sao giờ tăng lên một nghìn cân? Mấy năm nay tôi có thiếu hiếu kính huynh lần nào? Huynh ép tôi tới vậy — muốn đuổi tôi xuống núi mới vừa lòng à?')])
shot('s33', dai=4.6, **PL(), hu=[RIU], nv=dict(luu=dict(LUU_NGOI(), nhin=[[0, 'nv:th']], bieucam_co=dict(angry=0.3)), th=dict(ma=TH, hd=[dung(TH_DUNG, -90, p=dict(fingL='fist', fingR='fist'))], nhin=[[0, 'nv:luu']], bieucam_co=dict(angry=0.7))),
     may=[dict(t=0, vi=[0.6, 1.5, 2.1], nhin=[0.9, 1.0, -0.5], fov=44)],
     thoai=[noi('luu', 'luu', 0.3, 'Trương Hổ, đừng bảo ta làm khó ngươi. Sắp cuối năm, ta cũng khổ lắm. Thế mà ngươi không lo làm, lại đâm bị thóc chọc bị gạo! Củi ngươi chặt ta đưa lên đan phòng — bị mắng cho một trận. Một trăm cân củi, ít nhất ba mươi cân là nước!')])
shot('s34', dai=4.6, **PL(), hu=[RIU], nv=dict(th=dict(ma=TH, hd=[tt(TH_DUNG, -90, handR=[-0.1, 1.3, 0.55], fingR='chi', fingL='fist')], nhin=[[0, 'nv:luu']], bieucam_co=dict(angry=1, aa=0.5)), luu=LUU_NGOI()),
     may=[cam('th', goc=-25, xa=1.1, fov=32)],
     thoai=[noi('th', 'th', 0.2, 'Ngậm máu phun người! Chẳng qua hôm trước Triệu Phú Quý đút cho huynh một tờ tiên phù để đổi việc nhẹ — bị tôi trông thấy! Chuyện to tát gì! Huynh khốn nạn quá! Lão tử không làm nữa — ta đi tìm trưởng lão!', to=1.1)])
shot('s35', dai=3.6, **PL(), hu=[RIU], nv=dict(luu=dict(ma=LUU, hd=[ngoi([0.2, 0.45, -0.55], 90), dung([0.55, -0.45], 90, t0=1.0, p=dict(handR=[-0.05, 1.0, 0.25], handL=[0.05, 1.0, 0.25], fingR='cam', fingL='cam'))], nhin=[[0, 'nv:th']], bieucam_co=dict(angry=0.9, blink=0.4)),
     th=dict(ma=TH, hd=[dung(TH_DUNG, -90)])), may=[cam('luu', goc=30, xa=0.8, cao=-0.05, fov=30)],
     thoai=[noi('luu', 'luu', 0.3, 'Trương Hổ, là ngươi ép ta. Trách thì trách số ngươi xui — thấy thứ không nên thấy. Hôm nay — ngươi ở lại đây đi! Trưởng lão mà biết chuyện — cả nhà ngươi, lão tử cũng tìm người diệt sạch!')], am=dict(nhac='im'))
shot('s36', dai=1.6, **PL(), nv=dict(luu=dict(ma=LUU, hd=[dung([0.55, -0.45], 90, p=dict(handR=[-0.05, 1.0, 0.25], fingR='fist')), tt([0.55, -0.45], 90, t0=0.3, handR=[-0.25, 1.15, 0.35], fingR='fist')], cam=[['dao-gam', 'rightHand', dict(rot=[1.5708, 0, 0], tu=0.3)]])),
     may=[cam('luu', bo='tayP', goc=-40, xa=0.5, cao=0.05, fov=30)], hk=dict(loe=[[0.4, 0.2]]), am=dict(sfx=[['keng', 0.35, 0.4]]))
shot('s37', dai=1.4, **PL(), hu=[RIU], nv=dict(th=dict(ma=TH, hd=[di([1.7, -0.35], [2.32, -0.35], 0, 0.4, lui=True), TH_VACH(t0=0.4)], nhin=[[0, 'nv:luu']], bieucam_co=dict(surprised=1, aa=1)), luu=dict(ma=LUU, hd=[tt([0.9, -0.4], 90, handR=[-0.1, 1.15, 0.4], fingR='fist')], cam=DAO)),
     may=[cam('th', goc=-35, xa=1.4, fov=38)], hk=dict(va=[[0.4, 0.3]]), thoai=[noi('th', 'th', 0.5, 'A——!', to=1.3)], am=dict(sfx=[['cop', 0.4, 0.6]]))
shot('s38', dai=1.6, **PL(dap=0.35), nv=dict(vl=dict(ma=VL, hd=[di([-4.2, 0.1], [-3.2, 0.1], 0, 0.25, chuky=0.35), tt([-3.2, 0.1], 90, t0=0.25, footR=[-0.1, 0.55, 0.55], spine=[-0.2, 0, 0], handL=[0.35, 1.2, -0.1], handR=[-0.35, 1.2, -0.1]), dung([-2.9, 0.1], 90, t0=0.7)], bieucam_co=dict(angry=1))),
     cham=[[0.3, 0.9, 0.35]], may=[dict(t=0, vi=[0.2, 1.3, 1.5], nhin=[-2.6, 1.1, -0.1], fov=44)], hk=dict(va=[[0.35, 0.6]], rung=[[0.35, 0.3]]), am=dict(sfx=[['no', 0.35, 0.8], ['go-duc', 0.36, 0.7]]))
shot('s39', dai=2.2, **PL(cuaMo=True), hu=[RIU], nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 90)]), luu=dict(ma=LUU, hd=[di([0.9, -0.4], [1.5, -0.35], 0, 1.6, chuky=0.5), DAM(t0=1.6)], cam=DAO), th=dict(ma=TH, hd=[TH_VACH()], bieucam_co=dict(surprised=1, aa=0.8))),
     may=[dict(t=0, vi=[-2.6, 1.65, 0.38], nhin=[1.6, 1.2, -0.3], fov=44)], thoai=[nghi(0.2, 'Không kịp…!')])
LUU_GIU = dict(ma=LUU, hd=[DAM([1.62, -0.35], spine=[0.3, 0, 0.05], head=[0.15, 0, 0])], cam=DAO, bieucam_co=dict(angry=0.8, surprised=0.6, aa=0.5))
TAY = lambda **k: dict(loai='ban-tay-khi', nv='vl', dich='luu', **k)
shot('s40', dai=3.4, **PL(cuaMo=True), hu=[TAY(tu=0.9, chop=2.6)], nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 90), VL_NIEM(t0=0.4)], nhin=[[0, 'nv:luu']], bieucam=[[0, dict(surprised=0.6)], [0.6, dict(angry=1, aa=0.6)]]), luu=dict(ma=LUU, hd=[DAM([1.6, -0.35])], cam=DAO), th=dict(ma=TH, hd=[TH_VACH()])),
     hu_them=None, cham=[[0.4, 2.6, 0.4]], may=[cam(goc=-30, xa=1.5, cao=0.05, fov=36)], am=dict(sfx=[['gio-manh', 0.9, 0.5, 1.5], ['no', 2.6, 0.3]]), thoai=[noi('vl', 'vl', 0.6, 'Dừng tay!', to=1.2)])
S[-1].pop('hu_them')
S[-1]['hu'].append(dict(loai='gan-xanh', nv='vl', tu=0.6, den=3.4))
shot('s41', dai=3.0, **PL(cuaMo=True), hu=[TAY(tu=-1, chop=-0.2)], nv=dict(vl=dict(ma=VL, hd=[VL_NIEM()]), luu=LUU_GIU, th=dict(ma=TH, hd=[TH_VACH(handR=[-0.1, 1.25, 0.2], fingR='palm')], bieucam_co=dict(sad=0.8, aa=0.6))),
     may=[dict(t=0, vi=[1.9, 1.5, 1.6], nhin=[1.8, 1.2, -0.35], fov=40)], hk=dict(va=[[0, 0.4]], rung=[[0, 0.03], [1.5, 0.03]]), am=dict(sfx=[['tach', 0.4, 0.3], ['tach', 0.9, 0.25], ['tach', 1.6, 0.3]]))
shot('s42', dai=2.4, **PL(cuaMo=True), hu=[TAY(tu=-1, chop=-0.2)], nv=dict(vl=dict(ma=VL, hd=[VL_NIEM()]), luu={**LUU_GIU, 'bieucam_co': dict(angry=1, surprised=1, aa=0.8)}, th=dict(ma=TH, hd=[TH_VACH()])),
     may=[cam('luu', goc=-10, xa=0.75, fov=30)], hk=dict(rung=[[0, 0.02], [1.2, 0.02]]), thoai=[noi('luu', 'luu', 0.4, 'Sức gì… thế này…?!', nghi=True)])
shot('s43', dai=2.6, **PL(cuaMo=True), hu=[TAY(tu=-1, chop=-0.2)], nv=dict(vl=dict(ma=VL, hd=[VL_NIEM()]), luu=LUU_GIU, th=dict(ma=TH, hd=[TH_VACH(), dict(hd='bo', t0=0.6, t1=2.6, tu=[2.2, -0.3, 0], den=[1.9, 0.9, 0])], nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.7, surprised=0.4))),
     may=[dict(t=0, vi=[0.4, 1.3, 2.0], nhin=[2.0, 0.7, 0.2], fov=42)])
shot('s44', dai=3.0, **PL(cuaMo=True), hu=[TAY(tu=-1, chop=-0.2, chap=0), dict(loai='gan-xanh', nv='vl', tu=0, den=3)], nv=dict(vl=dict(ma=VL, hd=[VL_NIEM(dao=dict(handR=[0.01, 0.01, 0, 9]))], bieucam_co=dict(angry=0.8, sad=0.5, aa=0.4)), luu=dict(ma=LUU, hd=[DAM([1.62, -0.35], dao=dict(handR=[0.04, 0.03, 0, 5]))], cam=DAO)),
     may=[cam(goc=-35, xa=1.3, fov=34)], hk=dict(rung=[[0, 0.02], [1.0, 0.02], [2.0, 0.02]]), thoai=[nghi(0.5, 'Lần đầu… trói một người sống… không giữ nổi…')])
shot('s45', dai=2.4, **PL(cuaMo=True), hu=[TAY(tu=-1, chop=-0.2, chap=0)], nv=dict(vl=dict(ma=VL, hd=[VL_NIEM(), VL_NIEM(t0=1.2, handR=[-0.12, 1.3, 0.5])], nhin=[[0, [1.9, 0.6, 0.9]], [1.2, 'nv:luu']], bieucam=[[0, dict(angry=0.6)], [1.0, dict(relaxed=0.6)]])),
     may=[cam(goc=-25, xa=0.8, fov=30)])
shot('s46', dai=3.0, **PL(cuaMo=True), hu=[RIU], nv=dict(th=dict(ma=TH, hd=[dict(hd='ngoi-bet', vi=[1.9, 0.9], huong=-90), tt([2.05, 0.95], 60, t0=1.2, spine=[0.35, 0, 0], handR=[-0.05, 0.7, 0.45], fingR='cam')], nhin=[[0, 'nv:luu'], [1.0, [2.42, 0.5, 1.15]]], bieucam=[[0, dict(sad=0.5)], [0.8, dict(angry=1)]])),
     may=[dict(t=0, vi=[0.5, 1.5, 2.3], nhin=[2.0, 1.0, 0.9], fov=46)], thoai=[noi('th', 'th', 0.6, 'Vô độc bất trượng phu… Lưu sư huynh, là ngươi ép ta. Ngươi còn đòi diệt cả nhà ta?', to=0.6)])
shot('s47', dai=1.6, **PL(cuaMo=True), hu=[TAY(tu=-1, chop=-0.2, chap=0)], nv=dict(luu={**LUU_GIU, 'nhin': [[0, [2.2, 1.2, 1.0]]], 'bieucam_co': dict(surprised=1, sad=0.6, aa=1)}), may=[cam('luu', goc=40, xa=0.7, fov=30)], hk=dict(rung=[[0, 0.03]]))
shot('s48', dai=1.6, **PL(cuaMo=True), hu=[TAY(tu=-1, chop=-0.2, chap=0, tan=0.6)], nv=dict(vl=dict(ma=VL, hd=[VL_NIEM(), dung(VL_CUA, 110, t0=0.5)], nhin=[[0.3, [2.1, 1.5, 0.95]]], bieucam=[[0.3, dict(surprised=1, aa=0.5)]]), luu=dict(ma=LUU, hd=[DAM([1.62, -0.35])], cam=DAO)),
     may=[cam(goc=-25, xa=1.2, fov=34)], thoai=[noi('vl', 'vl', 0.3, 'Trương Hổ, ngươi định làm gì?!', to=1.2)], am=dict(sfx=[['vo-ngua', 0.6, 0.2]]))
shot('s49', dai=2.2, **PL(cuaMo=True, bongVach=dict(tu=0.2)), may=[dict(t=0, vi=[0.4, 1.35, -0.25], nhin=[0.4, 1.35, -2.23], fov=58)], cham=[[0.8, 1.6, 0.5]], hk=dict(va=[[1.6, 0.3]]),
     am=dict(sfx=[['cop', 1.6, 0.8], ['go-duc', 1.62, 0.5]], nhac='im'))
shot('s50', dai=2.4, **PL(cuaMo=True), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 100)], nhin=[[0, [1.5, 0.2, 0.2]]], khong_chop=True, bieucam_co=dict(surprised=1, sad=0.4))), may=[cam(goc=-15, xa=0.6, fov=28)],
     am=dict(sfx=[['tim', 0.2, 0.5, 2.0], ['cop', 0.5, 0.15], ['cop', 0.9, 0.1]]))
shot('s51', dai=2.6, **PL(cuaMo=True), hu=[dict(loai='vat', ten='riu', vi=[1.55, 0.03, 0.55], rot=[1.5708, 0.4, 0], tu=0.6)], nv=dict(th=dict(ma=TH, hd=[dung([1.9, 0.5], -100, p=dict(handR=[-0.2, 0.9, 0.2], fingR='cam')), dung([1.9, 0.5], -100, t0=0.5, p=dict(fingR='relax'))], cam=[['riu', 'rightHand', dict(rot=[1.5708, 0, 0], den=0.6)]])),
     may=[dict(t=0, vi=[1.0, 0.35, 1.6], nhin=[1.7, 0.2, 0.5], fov=40)], am=dict(sfx=[['keng', 0.62, 0.5], ['go', 0.65, 0.4]]))
shot('s52', dai=3.0, **PL(cuaMo=True), nv=dict(th=dict(ma=TH, hd=[dung([1.9, 0.5], -100, p=dict(head=[0.45, 0, 0], spine=[0.1, 0, 0]))], bieucam_co=dict(sad=0.6, angry=0.3, surprised=0.3)), vl=dict(ma=VL, hd=[dung(VL_CUA, 100)], nhin=[[0, 'nv:th']])),
     may=[dict(t=0, vi=[0.0, 1.5, 2.0], nhin=[0.4, 1.35, -0.2], fov=44)], thoai=[dan(0.3, 'Đó là lần đầu tiên Vương Lâm thấy một xác người đầm đìa máu.', to=0.6)])
# ---------- F. kết ----------
shot('s53', dai=2.6, **PL(cuaMo=True), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 100)], nhin=[[0, 'nv:th']], bieucam_co=dict(sad=0.7)), th=dict(ma=TH, hd=[dung([1.9, 0.5], -100)])), may=[cam(goc=-25, xa=0.9, fov=30)],
     thoai=[noi('vl', 'vl', 0.5, 'Trương Hổ… ngươi…', to=0.7)])
shot('s54', dai=5.0, **PL(cuaMo=True), nv=dict(th=dict(ma=TH, hd=[dung([1.9, 0.5], -100), tt([1.9, 0.5], -100, t0=1.5, handR=[-0.1, 1.1, 0.3], fingR='fist', spine=[0.1, 0, 0])], nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.9, sad=0.6, aa=0.4)), vl=dict(ma=VL, hd=[dung(VL_CUA, 100)])),
     may=[cam('th', goc=-20, xa=0.8, fov=30)], thoai=[noi('th', 'th', 0.2, 'Vương Lâm, ngươi thấy rồi đấy — không phải ta muốn giết hắn! Hôm nay không có ngươi, Trương Hổ ta đã bị hắn giết rồi! Tất cả là hắn ép ta… là hắn ép ta!', to=1.1)])
shot('s55', dai=4.4, **PL(cuaMo=True), nv=dict(th=dict(ma=TH, hd=[dict(hd='ngoi-xom', vi=[1.5, 0.1], huong=-120), dict(hd='ngoi-xom', t0=1.8, vi=[1.5, 0.1], huong=-120, p=dict(handR=[-0.1, 0.75, 0.35], fingR='cam', handL=[0.1, 0.72, 0.35], fingL='cam'))],
     cam=[['boc-phu', 'rightHand', dict(pos=[0, 0.02, 0.05])]], nhin=[[0, [1.2, 0.0, -0.2]], [1.8, 'nv:th:tayP']], bieucam_co=dict(angry=0.5))), may=[dict(t=0, vi=[0.3, 1.05, 0.9], nhin=[1.5, 0.65, 0.1], fov=40)])
shot('s56', dai=3.6, **PL(cuaMo=True, ngan=1.2), hu=[dict(loai='vat', ten='phu-do', vi=[-1.2, 0.22, -1.2], rot=[-1.5708, 0, 0.2], tu=1.2), dict(loai='loe-diem', vi=[-1.2, 0.25, -1.15], tu=1.6, mau='do', co=0.15)],
     nv=dict(th=dict(ma=TH, hd=[dict(hd='ngoi-xom', vi=[-0.35, -1.0], huong=-120, p=dict(handR=[-0.1, 0.35, 0.35], fingR='fist'))], nhin=[[0, [-1.2, 0.2, -1.2]]])), may=[dict(t=0, vi=[-0.2, 1.0, 0.1], nhin=[-1.2, 0.2, -1.15], fov=40)],
     am=dict(sfx=[['go', 0.3, 0.3], ['go', 0.6, 0.3], ['tach', 1.2, 0.4], ['chuong', 1.6, 0.15, 2.0]]))
PHU = [['phu-do', 'rightHand', dict(pos=[0, 0.02, 0.03])]]
shot('s57', dai=5.0, **PL(cuaMo=True), nv=dict(th=dict(ma=TH, hd=[tt([0.2, 0.2], -95, handR=[-0.05, 1.15, 0.5], fingR='cam')], cam=PHU + [['boc-phu', 'leftHand', dict(pos=[0, 0.02, 0.05])]], nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.3, angry=0.3)), vl=dict(ma=VL, hd=[dung([-1.4, 0.1], 85)], nhin=[[0, 'nv:th']])),
     may=[cam('th', goc=40, xa=1.1, fov=32)], thoai=[noi('th', 'th', 0.2, 'Vương Lâm, ơn hôm nay Trương Hổ ta khắc ghi. Hằng Nhạc ta không ở được nữa — phái phát hiện họ Lưu chết, tra ra là tới ta. Mấy thứ này ta mang đi. Còn tờ phù gây hoạ này… chắc chắn là bảo bối — không thì họ Lưu đâu nổi sát tâm. Ngươi cầm lấy!')])
shot('s58', dai=4.0, **PL(cuaMo=True), nv=dict(th=dict(ma=TH, hd=[tt([-0.6, 0.15], -95, handR=[-0.05, 1.15, 0.5], fingR='cam')], cam=PHU, nhin=[[0, 'nv:vl']], bieucam=[[2.0, dict(angry=0.7)]]), vl=dict(ma=VL, hd=[dung([-1.4, 0.1], 85), tt([-1.4, 0.1], 85, t0=3.0, handR=[-0.05, 1.1, 0.4], fingR='cam')], nhin=[[0, 'nv:th']], bieucam_co=dict(sad=0.7))),
     may=[dict(t=0, vi=[-1.0, 1.55, 1.8], nhin=[-1.0, 1.3, 0.1], fov=40)],
     thoai=[noi('vl', 'vl', 0.2, 'Ngươi… việc gì phải thế. Lúc nãy nếu ngươi không giết hắn…'), noi('th', 'th', None, 'Đừng nhắc nữa! Mấy năm nay ta chịu đủ rồi! Còn coi ta là bạn — thì cầm lấy!', to=1.1)])
shot('s59', dai=5.0, **PL(cuaMo=True), nv=dict(th=dict(ma=TH, hd=[dung([-0.6, 0.15], -95), tt([-1.0, 0.6], -60, t0=2.6, head=[-0.25, 0, 0])], cam=[['boc-phu', 'leftHand', dict(pos=[0, 0.02, 0.05])]], nhin=[[0, 'nv:vl']], bieucam=[[2.6, dict(angry=0.6, happy=0.2)]]),
     vl=dict(ma=VL, hd=[dung([-1.4, 0.1], 85)], cam=PHU, nhin=[[0, 'nv:th']], bieucam_co=dict(sad=0.6))), may=[cam('th', goc=25, xa=1.2, fov=32)],
     thoai=[noi('th', 'th', 0.2, 'Chuyện này không liên quan tới ngươi. Phái có tra cũng chỉ ra ta — lúc đó ta đã rời Hằng Nhạc rồi. Hừ — Triệu quốc rộng lớn thế — ta không tin cả đời Trương Hổ này chỉ là một ký danh!')])
shot('s60', dai=5.6, **HK, hu=[dict(loai='bong-nguoi', vi=[-4.0, 1.6, -2.1], w=1.1, h=0.8, kieu='riu', tu=-9), dict(loai='loe-diem', vi=[-5.45, 1.05, -0.95], tu=0, mau='do', co=0.08)],
     nv=dict(vl=dict(ma=VL, hd=[dung([-5.6, -1.2], 60, p=dict(handR=[-0.05, 1.0, 0.3], fingR='cam'))], cam=PHU, nhin=[[0, 'nv:th']]), th=dict(ma=TH, hd=[di([-4.5, 0.3], [12, 0.3], 0, 5.6, chuky=0.6)], cam=[['boc-phu', 'leftHand', dict(pos=[0, 0.02, 0.05])]])),
     may=[dict(t=0, vi=[0.6, 2.0, 3.4], nhin=[-3.0, 1.1, -1.0], fov=44, den=dict(vi=[1.4, 2.6, 3.9], fov=50))], hk=dict(fade_ra=0.6),
     chu=[dict(text='Tập sau: Tạp Vụ Xứ', kieu='giua', tu=4.2, den=5.6)], thoai=[nghi(0.8, 'Người bạn đầu tiên của ta ở Hằng Nhạc…')], am=dict(nen=[['gio', 0.25]], sfx=[['trong', 5.0, 0.5]], nhac='lang', nhac_to=0.4))
S[-1]['hu'] = [h for h in S[-1]['hu'] if h['loai'] != 'bong-nguoi']

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-13', tieu_de='Tiên Nghịch — Tập 13: Ngưng khí', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
