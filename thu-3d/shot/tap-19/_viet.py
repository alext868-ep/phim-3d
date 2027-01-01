# Sinh shot Tập 19 "Bốn năm" (Chương 37–38) theo kich-ban/tap-19.md. Chạy: python shot/tap-19/_viet.py
# Bối cảnh: 'hau-son' (bãi quanh (0,0), vách tổ ong x = 8; bc song: sông nhỏ x ≈ -6; bc sap/nang: phiến đá cửa hang sập/nâng) · 'hang-da' · 'mong-canh' · 'dai-dien' · 'vuon-thuoc' (cổng x=-5, z=3.8)
# Từ s27: VL 20 tuổi (vuong-lam-20t-ao-do, tạm), Vương Trác 21 tuổi (vuong-trac-21t, tạm). Bên sông: VL nhìn sông (PHẢI → thực tế -x), Trương Cuồng hiện sau lưng.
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
TD = lambda *nv, mo='hai-nguoi', **k: dict(tu_dong='doi-thoai', nv=list(nv), mo=mo, **k)
VL17, VL20, TSH, VT, VT21, TC, CM, TON = 'vuong-lam-15t-ao-do', 'vuong-lam-20t-ao-do', 'truong-su-huynh-ao-den', 'vuong-trac-ao-do', 'vuong-trac-21t', 'truong-cuong', 'chuong-mon', 'ton-dai-tru'
HS = lambda gio='trua', **bc: dict(boicanh='hau-son', gio=gio, bc=dict(song=True, **bc))
HD = lambda **bc: dict(boicanh='hang-da', gio='dem', bc=bc)
MC = dict(boicanh='mong-canh', gio='dem')
V1 = lambda **k: dict(ma=VL17, co=1.03, **k)
TSH0 = lambda **k: dict(ma=TSH, hd=[dung([0.3, -1.6], 30, 'sau', **k)])
VLA = lambda **k: V1(hd=[dung([2.0, -1.0], -140, **k)])
DE = dict(loai='dam-nguoi', tam=[1.0, -2.8], n=14, r=1.6, huong=-10)
QC = dict(quan_chung=6)
SONG_VL = [-4.6, 2.0]
HL_BO = [dict(loai='vat', ten='ho-lo', vi=[-4.9 + (i % 6) * 0.2, 0.0, 2.4 + (i // 6) * 0.25]) for i in range(18)]
VLT = lambda ma=VL17, co=1.03, **k: dict(ma=ma, co=co, hd=[dict(hd='toa-thien', vi=[0, -1.2], cao=0.45, huong=0, **k)])
DD = dict(boicanh='dai-dien', gio='sang')
DA_NGAY = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))  # Mac: ban ngày vườn thuốc hay cháy mặt
VG = lambda gio='chieu': dict(boicanh='vuon-thuoc', gio=gio, dienanh=DA_NGAY)
TON_V = lambda **k: dict(ma=TON, hd=[dung([-2.2, 3.7], -80, 'sau', **k)], nhin=[[0, 'nv:vl']])
VL_V = lambda **k: dict(ma=VL20, co=1.0, hd=[dung([-3.6, 4.0], 100, **k)], nhin=[[0, 'nv:ton']])

# ---------- A. mở ----------
shot('s01', dai=3.0, **MC, nv=dict(vl=V1(hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1, angry=0.6))), hu=[dict(loai='man-chan', nv='vl', tu=0, den=3)], may=[cam(bo='nguc', goc=35, xa=1.2, fov=34)], hk=dict(loc='sepia(0.35)'),
     chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)], thoai=[dan(0.2, 'Hai năm ở hậu sơn — mười ba năm trong mộng cảnh. Vương Lâm lên tầng ba rồi bị chặn lại, không sao mở được tầng bốn. Ngoài mặt, cậu giả vờ mới tới tầng một.')])
shot('s02', dai=2.6, **HS(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 19: Bốn năm', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. bình cảnh ----------
shot('s03', dai=4.0, **HS(), nv=dict(tsh=dict(TSH0(), nhin=[[0, 'nv:vt'], [0.8, 'nv:vl']]), vl=VLA(), vt=dict(ma=VT, hd=[ngoi([-0.8, 0.5, -2.6], 30)], bieucam_co=dict(angry=0.4))), hu=[dict(loai='vat', ten='tang-da', vi=[-0.8, -0.15, -2.6], co=0.8)],
     may=TD('tsh', 'vl', mo='can'), thoai=[noi('tsh', 'tsh', 0.8, 'Đột phá — thật ra liên quan rất lớn tới thiên tư. Có người một lần là thành, có người cần trăm lần, nghìn lần… cả đời không qua được — cũng có.')])
shot('s04', dai=3.0, **HS(), nv=dict(vl=dict(VLA(), bieucam_co=dict(sad=0.5)), tsh=TSH0()), may=TD('vl', 'tsh'), thoai=[noi('vl', 'vl', 0.2, 'Trương sư huynh — có phải tầng nào đột phá cũng khó thế? Hai lên ba, ba lên bốn… đều vậy?')])
shot('s05', dai=3.0, **HS(), hu=[DE], **QC, nv=dict(tsh=TSH0(), vl=VLA()), may=TD('tsh', 'vl', mo='can'), thoai=[noi('tsh', 'tsh', 0.2, 'Đúng. Càng về sau càng khó. Nhất là ba lên bốn — và năm lên sáu.')])
shot('s06', dai=3.4, **HS(), hu=[DE], **QC, nv=dict(chu=dict(ma='chu-su-ty', hd=[di([1.2, -3.2], [0.9, -2.4], 0, 0.8), dung([0.9, -2.4], -30, t0=0.8, p=dict(head=[0, 0, 0.15]))], nhin=[[0, 'nv:tsh']]), tsh=TSH0(), vl=VLA()), may=[cam('chu', goc=-20, xa=1.0, fov=30)],
     thoai=[noi('nkd', 'chu', 0.6, 'Sư huynh — ba lên bốn rốt cuộc khó ở đâu? Muội bây giờ đang tầng ba.'), nghi(None, 'Chu sư tỷ — người mà Vương Trác theo đuổi.')])
shot('s07', dai=4.6, **HS(), hu=[DE], **QC, nv=dict(tsh=TSH0(), vl=VLA(), chu=dict(ma='chu-su-ty', hd=[dung([0.9, -2.4], -30)])), may=[dict(t=0, vi=[-1.6, 1.6, 1.2], nhin=[0.6, 1.3, -2.0], fov=46)],
     thoai=[noi('tsh', 'tsh', 0.2, 'Thôi — hôm nay nhân dịp, ta nói kỹ cho các ngươi về bình cảnh Ngưng Khí. Dưới tầng sáu có hai bình cảnh. Thứ nhất — ba lên bốn. Có người qua rất dễ… nhưng với người khác, có thể cả đời không qua. Khó không phải ở linh khí…')])
shot('s08', dai=5.6, **HS(), nv=dict(tsh=dict(TSH0(), nhin=[[0, [1, 1.5, -2.6]], [3.6, 'nv:vl']])), may=[cam('tsh', goc=-15, xa=1.0, fov=30, den=dict(fov=28.2))],
     thoai=[noi('tsh', 'tsh', 0.2, 'Mà ở chỗ — có lĩnh ngộ được câu đại đạo vô tình hay không. Người tu tiên phải chặt đứt trần duyên. Chặt được — ba lên bốn chẳng khó. Không chặt được — thì khó lắm.', to=0.9)], am=dict(sfx=[['chuong', 1.6, 0.15, 2.5]]))
shot('s09', dai=4.6, **MC, nv=dict(m=dict(ma='de-tu-hnp', hd=[dung([0, 0], 0)], bieucam_co=dict(blink=1))), hu=[dict(loai='quang-bac', nv='m', tu=2.2, den=4.6), dict(loai='kien-bo', nv='m', tu=0, den=4.6, day=2.2, mau=[0.6, 0.8, 1])], may=[cam('m', bo='nguc', goc=10, xa=2.0, fov=36)], hk=dict(loc='sepia(0.2)'),
     thoai=[noi('tsh', None, 0.2, 'Còn năm lên sáu — đó là biến đổi về chất của Ngưng Khí. Thân thể được linh khí cải tạo tới tiểu thành, sẽ biến đổi sâu hơn nữa — tốn linh khí khổng lồ. Vì thế thành bình cảnh.')])
shot('s10', dai=3.6, **HS(), nv=dict(vl=dict(VLA(p=dict(head=[0.25, 0, 0])), khong_chop=True, bieucam=[[0.3, dict(surprised=0.7)], [1.4, dict(sad=0.7)]])), may=[cam(goc=-20, xa=0.7, fov=28)], thoai=[nghi(1.0, 'Chặt đứt trần duyên…')])
shot('s11', dai=3.0, **HS('chang-vang'), hu=[DE], **QC, nv=dict(tsh=TSH0(), vl=VLA()), may=[dict(t=0, vi=[-5, 2.2, 5], nhin=[1, 1.0, -1.5], fov=48)], hk=dict(toc=[0, 3.0, 0.5, 0.5], fade_ra=0.4))
# ---------- C. bên sông ----------
shot('s12', dai=3.6, **HS('chang-vang'), nv=dict(vl=V1(hd=[di([0.5, 2.5], SONG_VL, 0, 2.6), dung(SONG_VL, -90, t0=2.6)])), may=[dict(t=0, vi=[-1.5, 1.6, 6.0], nhin=[-4, 0.6, 1.5], fov=48)], am=dict(nen=[['suoi', 0.35]]))
shot('s13', dai=3.4, **HS('chang-vang'), nv=dict(vl=V1(hd=[dict(hd='mu-nuoc', vi=SONG_VL, huong=-90, chuky=1.2)])), hu=[dict(loai='to-linh-khi', nv='vl', tu=1.4, den=3.4, tu_vung=[-5.5, -5.0, 1.6, 2.4], mau=[0.7, 1, 0.9])],
     may=[dict(t=0, vi=[-5.6, 0.9, 3.6], nhin=[-4.8, 0.6, 2.0], fov=40)], thoai=[nghi(1.6, 'Không bằng linh tuyền… nhưng ít nhiều vẫn thêm linh khí.')], am=dict(nen=[['suoi', 0.35]]))
shot('s14', dai=4.0, **HS('chang-vang'), nv=dict(vl=V1(hd=[dict(hd='mu-nuoc', vi=SONG_VL, huong=-90, chuky=0.9)], cam=[['ho-lo', 'rightHand']])), hu=HL_BO + [dict(loai='than-thuc', nv='vl', tu=1.2), dict(loai='than-thuc', nv='vl', tu=3.0)],
     may=[dict(t=0, vi=[-2.6, 1.3, 4.4], nhin=[-4.8, 0.5, 2.2], fov=42)], hk=dict(toc=[0, 4.0, 0.6, 0.6]), am=dict(nen=[['suoi', 0.35]]))
shot('s15', dai=2.0, **HS('chang-vang'), nv=dict(vl=V1(hd=[dict(hd='mu-nuoc', vi=SONG_VL, huong=-90, chuky=0.9), dung(SONG_VL, 90, t0=0.8, tu_huong=-90, xoay=0.7)], cam=[['ho-lo', 'rightHand']])), hu=HL_BO, may=[cam(goc=40, xa=1.2, fov=34)], am=dict(nen=[['suoi', 0.35]]))
TC_SAU = [-3.2, 2.1]
shot('s16', dai=2.4, **HS('may-xam'), nv=dict(vl=V1(hd=[dung(SONG_VL, 90)], cam=[['ho-lo', 'rightHand']]), tc=dict(ma=TC, hd=[dung(TC_SAU, -90, 'sau')], bieucam_co=dict(relaxed=0.4))), hu=HL_BO,
     may=[dict(t=0, vi=[-5.4, 1.5, 3.4], nhin=[-3.6, 1.4, 2.0], fov=44)], am=dict(nhac='im', sfx=[['chuong-cao', 0.2, 0.3, 1.5]]))
shot('s17', dai=2.6, **HS('may-xam'), nv=dict(vl=dict(V1(hd=[dung(SONG_VL, 90, p=dict(spine=[-0.08, 0, 0]))]), khong_chop=True, bieucam_co=dict(surprised=0.9, sad=0.3))), may=[cam(goc=10, xa=0.65, fov=28)], am=dict(sfx=[['tim', 0.1, 0.4, 2.0]]),
     thoai=[nghi(0.6, 'Thần thức ta quét suốt… mà không hề phát hiện ra hắn!')])
shot('s18', dai=5.0, **HS('may-xam'), nv=dict(tc=dict(ma=TC, hd=[dung(TC_SAU, -90, 'sau')], nhin=[[0, [-4.6, 0.2, 2.5]], [1.6, 'nv:vl']], bieucam_co=dict(happy=0.3)), vl=V1(hd=[dung(SONG_VL, 90)])), hu=HL_BO, may=TD('tc', 'vl', mo='can'),
     thoai=[noi('tc', 'tc', 0.2, 'Vương sư đệ — nước sông này có linh khí, uống nhiều tốt cho tu luyện. Nhưng… ta thấy ngươi chuẩn bị nhiều hồ lô quá. Chẳng lẽ trước khi vào thung lũng, ngươi đã biết ở đây sẽ dùng tới?')])
shot('s19', dai=3.4, **HS('may-xam'), nv=dict(vl=V1(hd=[dung(SONG_VL, 90, 'om-quyen', p=dict(spine=[0.25, 0, 0]))], bieucam_co=dict(relaxed=0.3)), tc=dict(ma=TC, hd=[dung(TC_SAU, -90, 'sau')])), may=TD('vl', 'tc'),
     thoai=[noi('vl', 'vl', 0.3, 'Gia sư có dặn từ trước — nước sông ở đây giúp ích tu luyện, nên đệ chuẩn bị không ít.')])
shot('s20', dai=4.6, **HS('may-xam'), nv=dict(tc=dict(ma=TC, hd=[dung(TC_SAU, -90, 'sau')], nhin=[[0, 'nv:vl']], khong_chop=True, bieucam=[[2.2, dict(happy=0.4)]]), vl=V1(hd=[dung(SONG_VL, 90)])), may=[cam('tc', goc=-15, xa=0.75, fov=28)],
     thoai=[noi('tc', 'tc', 2.0, 'Tôn sư thúc biết chuyện này — cũng phải. Về tu luyện đi. Hai năm đã lên tầng một — xem ra sư đệ quyết tâm lắm. Tốt. Ta mong lần sau gặp — ngươi đã tầng hai.')])
shot('s21', dai=3.0, **HS('may-xam'), nv=dict(vl=V1(hd=[dung(SONG_VL, 90, 'om-quyen'), di(SONG_VL, [3.0, 0.5], 0.8, 3.0)]), tc=dict(ma=TC, hd=[dung(TC_SAU, 90, 'sau')], nhin=[[0, 'nv:vl']])), may=[dict(t=0, vi=[-6.5, 1.6, 5.0], nhin=[-1.5, 1.2, 1.4], fov=46)])
shot('s22', dai=4.0, **HD(ha=[0, 0.5]), nv=dict(vl=V1(hd=[tt([-1.5, 0.1], -90, handR=[-0.1, 1.05, 0.35], fingR='fist'), tt([-1.6, -0.4], 60, t0=0.8, spine=[-0.15, 0, 0], head=[-0.2, 0, 0])], bieucam=[[1.0, dict(sad=0.6, blink=0.6)]])), may=[dict(t=0, vi=[0.6, 1.3, 0.8], nhin=[-1.4, 1.1, -0.3], fov=44)],
     hk=dict(va=[[0.5, 0.3]]), am=dict(sfx=[['no', 0.5, 0.5]]), thoai=[nghi(1.2, 'May mà ta đã quen lúc nào cũng ẩn tu vi. Để hắn thấy ta đã tầng ba — thế nào cũng nghi. Với sức ta bây giờ… hắn giết ta, ta không có chút sức chống.')])
shot('s23', dai=3.6, **HD(cua=1), nv=dict(vl=V1(hd=[tt([-1.6, -0.4], 60, handR=[-0.05, 1.2, 0.15], fingR='palm')], bieucam_co=dict(angry=0.4))), may=[cam(goc=-20, xa=0.75, fov=30)],
     thoai=[nghi(0.2, 'Người tu tiên cũng như phàm nhân — đầy dục vọng. Có khi còn thực tế, tàn khốc hơn gấp mấy lần. Tuyệt đối không để ai biết ta có hạt châu.')])
# ---------- D. ngẫm đạo ----------
shot('s24', dai=5.6, **HD(cua=1), nv=dict(vl=dict(VLT(), bieucam_co=dict(relaxed=0.2, sad=0.3))), may=[cam(goc=30, xa=1.0, fov=32)],
     thoai=[nghi(0.3, 'Nói rằng người tu tiên chặt trần duyên là để hết dục vọng, khỏi vướng tu luyện. Nhưng từ khi vào Hằng Nhạc, những tu sĩ ta thấy — có ai thật sự không dục vọng? Họ còn tham hơn phàm nhân gấp mấy lần.')])
shot('s25', dai=4.0, **HD(cua=1), nv=dict(vl=dict(VLT(), bieucam=[[2.0, dict(blink=1, sad=0.5)]])), may=[cam(goc=-20, xa=0.7, fov=28)],
     thoai=[nghi(0.2, 'Vậy chặt đứt trần duyên… chỉ là một khái niệm mơ hồ. Mà ba lên bốn lại bắt buộc phải chặt — tự mâu thuẫn. Ta biết mình không chặt nổi tình thân.')])
shot('s26', dai=3.6, **HD(cua=1), nv=dict(vl=dict(VLT(p=dict(handR=[-0.05, 0.85, 0.3], fingR='cam')), cam=[['hat-chau-so', 'rightHand', dict(pos=[0, 0.03, 0.02])]], nhin=[[0, 'nv:vl:tayP']], bieucam_co=dict(relaxed=0.5))), may=[cam(goc=30, xa=0.9, fov=30)],
     thoai=[nghi(0.3, 'Tầng ba của ta không lên được — nhưng linh khí vẫn tăng. Không vội. Củng cố tầng ba trước đã.')])
# ---------- E. bốn năm ----------
for i, (co, nhan) in enumerate([(1.03, '1 năm'), (1.045, '2 năm'), (1.06, '3 năm'), (1.0, '4 năm')]):
    ma = VL20 if i == 3 else VL17
    shot(f's27{"abcd"[i]}', dai=1.5, **(HD(cua=1) if i % 2 == 0 else MC), nv=dict(vl=dict(ma=ma, co=co, hd=[dict(hd='toa-thien', vi=[0, -1.2] if i % 2 == 0 else [0, 0], cao=0.45 if i % 2 == 0 else 0, huong=0)], bieucam_co=dict(blink=1))),
         may=[dict(t=0, kieu='trung', nv='vl', goc=90)] if False else [cam(goc=80, xa=1.6, cao=0.05, fov=34)], chu=[dict(text=nhan, kieu='goc', tu=0, den=1.5)], hk=dict(fade_vao=0.15))
S[-4]['thoai'] = [dan(0.1, 'Một năm. Hai năm. Thoắt cái — hai năm nữa trôi qua. Cậu đã bế quan ở hậu sơn bốn năm — chỉ ra ngoài một lần để lấy nước sông.')]
shot('s28', dai=4.6, **MC, nv=dict(vl=dict(ma=VL20, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=4.6, tu_vung=[-5, 5, -5, 5], mau=[0.75, 0.85, 1])], may=[cam(goc=20, xa=2.0, cao=0.3, fov=38)],
     chu=[dict(text='4 năm ngoài · 25 năm trong mộng · ~28 năm tu luyện', kieu='goc', tu=0.3, den=4.4)],
     thoai=[dan(0.2, 'Bốn năm bên ngoài — hai mươi lăm năm trong mộng cảnh. Cộng cả trước đó, cậu thực ra đã tu luyện hai mươi bảy, hai mươi tám năm. Vẫn dừng ở tầng ba — nhưng linh khí trong người chưa từng ngừng tăng.')])
# ---------- F. xuất quan ----------
DE20 = dict(loai='dam-nguoi', tam=[-1.5, 0.5], n=40, r=2.8, dx=1.2, huong=90)
shot('s29', dai=3.6, **HS('sang-suong', nang=0.6), hu=[DE20], quan_chung=8, may=[dict(t=0, vi=[-6, 2.0, 5], nhin=[6, 8, -2], fov=54)], hk=dict(rung=[[0.6, 0.2]]), chu=[dict(text='Bốn năm sau', kieu='goc', tu=0.2, den=3.4)],
     thoai=[noi('tc', None, 0.3, 'Các sư đệ — bốn năm đã hết! Mau ra — chưởng môn sư bá làm phép ở đại điện đưa các ngươi về!', to=1.2)], am=dict(sfx=[['go-duc', 0.6, 0.4, 2.5]]))
VT5 = dict(ma=VT21, hd=[dung([-1.0, -0.6], 60)], bieucam_co=dict(happy=0.3))
shot('s30', dai=3.4, **HS('sang-suong'), hu=[DE20], quan_chung=8, nv=dict(vt=VT5, vl=dict(ma=VL20, hd=[dict(hd='dung-kiem', duong=[[0, 7.4, 6.0, -2.9], [2.4, 2.4, 0, 2.2], [3.4, 2.4, 0, 2.2]], lech=-90)])), may=[dict(t=0, vi=[-3.0, 1.6, 5.0], nhin=[3.0, 2.0, 0.5], fov=50)])
shot('s31', dai=5.6, **HS('sang-suong'), hu=[DE20, dict(loai='than-thuc', nv='vl', tu=0.3)], quan_chung=8, nv=dict(vt=VT5, tsh=dict(ma=TSH, hd=[dung([-2.4, 1.2], 80, 'sau')]), chu=dict(ma='chu-su-ty', hd=[dung([-0.6, 1.4], 70)]), vl=dict(ma=VL20, hd=[dung([2.4, 2.2], -120)])),
     may=[dict(t=0, vi=[3.6, 1.8, 3.4], nhin=[-1.4, 1.3, 0.4], fov=48)], chu=[dict(text='Vương Trác: tầng năm — đỉnh  ·  Trương sư huynh: tầng sáu  ·  Chu sư tỷ: tầng ba', kieu='nho', y=0.22, tu=1.0, den=5.4)],
     thoai=[dan(0.6, 'Vương Trác đã tầng năm đỉnh, sắp bước vào tầng sáu. Trương sư huynh — tầng sáu. Bốn năm, ai cũng tiến bộ.')])
shot('s32', dai=4.0, **HS('sang-suong'), nv=dict(vl=dict(ma=VL20, hd=[dung([2.4, 2.2], -120)], nhin=[[0, 'nv:chu']], khong_chop=True, bieucam=[[2.0, dict(surprised=0.5)], [3.2, dict(relaxed=0.4)]]), chu=dict(ma='chu-su-ty', hd=[dung([-0.6, 1.4], 70)])), may=[cam(goc=-20, xa=0.75, fov=28)],
     thoai=[nghi(0.3, 'Thần thức ta quét qua — không ai nhận ra. Chu sư tỷ hai năm trước đã tầng ba… giờ vẫn tầng ba, linh khí không tăng chút nào. Người khác — tầng ba có giới hạn. Chỉ mình ta là không…')])
shot('s33', dai=5.0, **MC, nv=dict(vl=dict(ma=VL20, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam=[[0.6, dict(surprised=0.3)]])), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=5, tu_vung=[-4, 4, -4, 4], mau=[1, 0.9, 0.6])], may=[cam(goc=30, xa=1.4, cao=0.1, fov=36)],
     thoai=[nghi(0.5, 'Có lẽ là do mộng cảnh. Mỗi lần thổ nạp trong đó, ta cảm được — những đốm sáng kỳ lạ từ các vật phát sáng chui vào người. Nghiên cứu mãi… vẫn không biết chúng dùng để làm gì.')])
shot('s34', dai=3.6, **HS('sang-suong'), nv=dict(vl=dict(ma=VL20, hd=[dung([2.4, 2.2], -120)], bieucam=[[0, dict(blink=1)], [0.8, dict(happy=0.35)]])), hu=[dict(loai='hao-quang', nv='vl', tu=0.6, den=2.0, mau='lam', manh=0.4)], may=[cam(goc=25, xa=0.8, fov=30)],
     thoai=[nghi(0.6, 'Không cần giấu nữa. Bốn năm ở hậu sơn linh khí dồi dào mà lên được tầng ba — giải thích được. Không ai biết — gần hai mươi năm trong mộng cảnh trước, ta đã tầng ba rồi.')])
shot('s35', dai=3.6, **MC, nv=dict(vl=dict(ma=VL20, hd=[tt([0, 0], 0, handR=[-0.4, 1.4, 0.3], handL=[0.4, 1.4, 0.3], fingR='palm', fingL='palm')])),
     hu=[dict(loai='vat-bay', ten='ho-lo', duong=[[q * 0.18, 2.2 * __import__('math').cos(q * 0.35 + j * 1.05), 1.0 + 0.5 * j + 0.2 * __import__('math').sin(q), 2.2 * __import__('math').sin(q * 0.35 + j * 1.05)] for q in range(21)], cung=0, xoay=2) for j in range(6)],
     may=[dict(t=0, vi=[3.6, 2.0, 3.6], nhin=[0, 1.3, 0], fov=46)], thoai=[dan(0.2, 'Còn dẫn lực thuật — hơn hai mươi năm, ngày nào cũng luyện. Tới một cảnh giới đáng sợ. Cả giới tu chân Triệu quốc, không ai như cậu — bỏ hơn hai mươi năm luyện một phép cơ bản nhất.')])
# ---------- G. rời hậu sơn ----------
MS = lambda **k: dict(loai='man-sang', vi=[0, 0, 0.5], r=6, xoay=True, **k)
shot('s36', dai=4.0, **HS(), hu=[DE20, MS(tu=0.4)], quan_chung=8, nv=dict(vl=dict(ma=VL20, hd=[dung([2.4, 2.2], -120)], nhin=[[0, [0, 5, 0]]])), cham=[[0.4, 2.4, 0.6]], may=[dict(t=0, vi=[-6, 1.4, 7], nhin=[0, 3, 0], fov=54)], am=dict(sfx=[['huyen-ao', 0.4, 0.3, 3.5]]))
shot('s37', dai=3.0, **HS(), hu=[MS(tu=-2)], nv=dict(vl=dict(ma=VL20, hd=[dung([2.4, 2.2], -120, p=dict(handR=[-0.2, 0.9, 0.2], fingR='sword'))], nhin=[[0, [0, 4.5, 0]]], bieucam=[[1.2, dict(happy=0.3, angry=0.3)]])), may=[cam(goc=-20, xa=0.75, fov=30)],
     thoai=[nghi(1.2, 'Bốn năm… để lại chút kỷ niệm.')])
shot('s38', dai=4.6, **HS(sap=0.8), hu=[dict(loai='song-khi', vi=[2.4, 0, 2.2], huong=[1, 0, 0], tu=0.6, co=2)], may=[dict(t=0, vi=[-4.0, 4.0, 14.0], nhin=[7.5, 9, -2], fov=58)], cham=[[0.8, 3.6, 0.5]], hk=dict(rung=[[0.8, 0.6]], va=[[1.0, 0.3], [1.6, 0.3]]),
     am=dict(sfx=[['no', 0.9, 0.5], ['go-duc', 1.0, 0.8, 2.5], ['no', 1.8, 0.6]]))
shot('s39', dai=2.6, **HS(), nv=dict(tc=dict(ma=TC, hd=[dung([-2.0, 4.0], 0, 'sau'), dung([-2.0, 4.0], 80, t0=0.4, tu_huong=0, xoay=0.4)], bieucam=[[0.6, dict(surprised=1, aa=0.5)]])), may=[cam('tc', goc=-10, xa=0.75, fov=28)])
shot('s40', dai=2.6, **HS(), hu=[MS(tu=-2, khu=1.6)], nv=dict(vl=dict(ma=VL20, hd=[dung([2.4, 2.2], -120)], an=[[1.8, True]], bieucam_co=dict(happy=0.5))), may=[cam(goc=20, xa=0.8, fov=30)], hk=dict(loe=[[1.6, 0.5]]), am=dict(sfx=[['vut-nhanh', 1.6, 0.4, 0.6]]))
# ---------- H. về phái ----------
TL = dict(cm=dict(ma=CM, hd=[ngoi([0.1, 0.9, -3.8], 0)], bieucam_co=dict(happy=0.3)), ma=dict(ma='ma-truong-lao', hd=[ngoi([1.4, 0.5, -2.2], -15)]), tlg=dict(ma='cam-bao-lao', hd=[ngoi([-3.2, 0.5, -1.2], 35)]))
DT = dict(loai='dam-nguoi', tam=[0, 2.6], n=40, r=2.4, dx=2.2, dz=0.7, huong=180)
shot('s41', dai=4.0, **DD, nv=dict(**TL, vl=dict(ma=VL20, hd=[dung([0.4, 3.6], 180)])), hu=[DT, dict(loai='than-thuc', nv='cm', tu=0.6), dict(loai='than-thuc', nv='ma', tu=1.0)], quan_chung=10, may=[dict(t=0, vi=[0.2, 3.0, 7.5], nhin=[0, 1.0, -1.0], fov=50)], hk=dict(loe=[[0, 0.4]]))
shot('s42', dai=5.6, **DD, nv=dict(**TL), may=[cam('cm', goc=-10, xa=1.3, cao=-0.15, fov=30)],
     thoai=[noi('gia', 'cm', 0.2, 'Bốn năm thoáng chốc. Ta rất vui — các ngươi đều tiến bộ nhiều. Đệ tử tầng năm trở lên ở lại; còn lại về gặp sư phụ mình báo cáo. Ba ngày nữa — Huyền Đạo Tông tới. Lần này Hằng Nhạc tất thắng!')])
shot('s43', dai=4.0, **VG(), nv=dict(vl=dict(ma=VL20, hd=[dung([-6.4, 3.8], 90)])), hu=[dict(loai='cam-che', vi=[-5.0, 1.0, 3.8], r=1.6, tu=0.6), dict(loai='than-thuc', nv='vl', tu=0.3)], may=[dict(t=0, vi=[-8.0, 1.6, 6.0], nhin=[-5.0, 1.4, 3.8], fov=44)])
shot('s44', dai=4.0, **VG(), nv=dict(ton=dict(ma=TON, hd=[dict(hd='toa-thien', vi=[-1.5, 2.5], huong=-90)], bieucam_co=dict(blink=1)), vl=dict(ma=VL20, hd=[dung([-6.4, 3.8], 90)])), may=[dict(t=0, vi=[-4.4, 1.3, 4.6], nhin=[-1.5, 0.8, 2.5], fov=40)], hk=dict(loc='saturate(0.7) hue-rotate(20deg)'),
     thoai=[nghi(0.3, 'Cấm chế năm xưa khiến ta sợ hãi… giờ nhìn lại — sơ hở trăm chỗ. Muốn phá — chắc chẳng khó.')])
shot('s45', dai=3.0, **VG(), nv=dict(vl=dict(ma=VL20, hd=[dung([-6.4, 3.8], 90, 'om-quyen')]), ton=dict(ma=TON, hd=[dict(hd='toa-thien', vi=[-1.5, 2.5], huong=-90)], bieucam=[[0.6, dict(surprised=0.6)], [1.4, dict(angry=0.3)]])), may=[cam('ton', goc=25, xa=1.2, fov=32)],
     thoai=[noi('vl', 'vl', 0.1, 'Đệ tử Vương Lâm — bái kiến sư phụ!', to=1.1), noi('ton', 'ton', None, 'Vương Lâm?… À — thằng đệ tử bốn năm trước đi tập huấn… không biết thằng phế vật ấy có tiến bộ gì không.', nghi=True)])
shot('s46', dai=3.6, **VG(), nv=dict(ton=dict(ma=TON, hd=[dung([-2.2, 3.7], -80, 'sau'), tt([-2.2, 3.7], -80, t0=0.2, handR=[-0.5, 1.2, 0.3], fingR='palm'), dung([-2.2, 3.7], -80, 'sau', t0=0.9)], nhin=[[0, 'nv:vl']], bieucam=[[2.6, dict(surprised=0.9)]]),
     vl=dict(ma=VL20, hd=[dung([-6.4, 3.8], 90), di([-6.4, 3.8], [-3.6, 4.0], 1.0, 2.4)])), may=[dict(t=0, vi=[-5.0, 1.5, 6.8], nhin=[-3.0, 1.4, 3.8], fov=44)], thoai=[noi('ton', 'ton', 0.3, 'Vào đi.')])
shot('s47', dai=3.0, **VG(), nv=dict(ton=dict(TON_V(), bieucam_co=dict(surprised=1, aa=0.4)), vl=VL_V()), may=TD('ton', 'vl', mo='can'), thoai=[noi('ton', 'ton', 0.2, 'Ngươi… tới tầng ba rồi?'), noi('vl', 'vl', None, 'Đệ tử khổ tu bốn năm trong thung lũng — may mà vào được tầng ba.')])
shot('s48', dai=4.6, **VG(), nv=dict(ton=dict(ma=TON, hd=[dung([-2.2, 3.7], -80, 'vuot-rau')], nhin=[[0, [0, 2, 4]], [2.6, 'nv:vl']], bieucam=[[0, dict(angry=0.3)], [3.0, dict(relaxed=0.4)]]), vl=VL_V()), may=[cam('ton', goc=-25, xa=0.85, fov=30)],
     thoai=[noi('ton', 'ton', 0.4, 'Năm xưa định chờ nó tới tầng một là sưu hồn… Chuyện cũ bao năm — liều tụt một tầng tu vi, giờ nghĩ lại chẳng đáng.', nghi=True)])
shot('s49', dai=5.0, **VG(), nv=dict(ton=dict(TON_V(), bieucam_co=dict(happy=0.4)), vl=VL_V()), may=TD('ton', 'vl', mo='can'),
     thoai=[noi('ton', 'ton', 0.2, 'Thôi. Đã tới tầng ba — thì là đệ tử thật sự của Tôn Đại Trụ ta. Cả đời ta chỉ nhận mỗi mình ngươi. Từ hôm nay về đây ở. Mấy hôm nữa giao lưu với Huyền Đạo Tông — ngươi theo ta đi mở mắt. À — tầng ba rồi, luyện dẫn lực thuật chưa?')])
shot('s50', dai=2.6, **VG(), nv=dict(vl=dict(VL_V(), bieucam_co=dict(relaxed=0.6))), may=[cam(goc=20, xa=0.75, fov=30)], thoai=[noi('vl', 'vl', 0.2, 'Dẫn lực thuật đệ tử có luyện… nhưng thấy còn ngượng tay lắm ạ.')])
shot('s51', dai=4.6, **VG(), nv=dict(ton=dict(ma=TON, hd=[dung([-2.2, 3.7], -80, 'vuot-rau', p=dict(spine=[-0.15, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.8)), vl=VL_V()), may=TD('ton', 'vl', mo='can'),
     thoai=[noi('ton', 'ton', 0.2, 'Đương nhiên! Phép cơ bản — nói trắng ra là xem độ thuần thục. Năm xưa sư phụ ngươi luyện gần một năm trời — lâu nhất cả phái đấy! Xem đây.')])
shot('s52', dai=4.6, **VG(), nv=dict(ton=dict(ma=TON, hd=[tt([-2.2, 3.7], -80, handR=[-0.45, 1.3, 0.35], fingR='palm'), tt([-2.2, 3.7], -80, t0=3.4, handR=[-0.1, 1.0, 0.4], fingR='palm')], bieucam_co=dict(happy=0.7)), vl=dict(VL_V(), bieucam=[[3.6, dict(happy=0.4)]])),
     hu=[dict(loai='phi-kiem', duong=[[0.6, -2.0, 1.4, 3.2], [1.4, 1.5, 1.6, 5.5], [2.2, 2.5, 1.5, 1.0], [3.0, -0.5, 1.3, 1.5], [3.5, -2.55, 1.05, 3.9]], mau='vang', co=0.7), dict(loai='la-bay', tu=1.0, n=24)], cham=[[1.0, 2.6, 0.5]],
     may=[dict(t=0, vi=[-6.4, 2.2, 7.2], nhin=[-1.0, 1.2, 3.0], fov=50)], am=dict(sfx=[['vut', 0.8, 0.4, 2.0], ['keng', 3.5, 0.4]]), thoai=[nghi(3.8, 'Gần một năm…')])
shot('s53', dai=5.6, **VG(), nv=dict(ton=dict(TON_V(), bieucam_co=dict(happy=0.4)), vl=VL_V()), may=TD('ton', 'vl', mo='can'),
     thoai=[noi('ton', 'ton', 0.2, 'Dẫn lực thuần thục rồi, tới tầng hai là luyện được ngự vật thuật — phi kiếm dựa vào ngự vật mà điều khiển; nhưng muốn tới đó phải có tu vi tầng bốn. Giờ giao lưu sắp tới, không được để người ta cười.')])
shot('s54', dai=4.6, **VG(), nv=dict(ton=dict(ma=TON, hd=[tt([-2.2, 3.7], -80, handR=[-0.4, 1.2, 0.4], fingR='palm')], nhin=[[0, 'nv:vl']]), vl=dict(ma=VL20, hd=[dung([-3.6, 4.0], 100), tt([-3.6, 4.0], 100, t0=0.6, handR=[-0.05, 1.1, 0.4], fingR='cam')], cam=[['lenh-bai', 'rightHand', dict(tu=0.6)]])),
     hu=[dict(loai='vat-bay', ten='lenh-bai', duong=[[0.1, -2.5, 1.3, 3.75], [0.55, -3.4, 1.15, 3.95]], cung=0.2, xoay=6, hien=0.1)], may=TD('ton', 'vl', mo='can'),
     thoai=[noi('ton', 'ton', 0.6, 'Phi kiếm thì dùng dẫn lực cũng điều khiển được đôi chút. Ta cho ngươi lệnh bài này — cầm tới Kiếm Linh Các, chọn đại một thanh phi kiếm trông cho oai. Tới lúc đó đeo lên người — cho có bề thế!')])
S[-1]['hu'][0]['duong'][-1] = [0.55, -3.45, 1.15, 3.95]; S[-1]['hu'].append({'loai': 'noop'}) if False else None
shot('s55', dai=3.0, **VG(), nv=dict(vl=dict(VL_V(), khong_chop=True, bieucam=[[0.2, dict(surprised=0.8, aa=0.4)], [1.2, dict(blink=1)], [1.5, dict(surprised=0.7, aa=0.3)]])), may=[cam(goc=20, xa=0.7, fov=28)], am=dict(sfx=[['trong-nho', 1.0, 0.3]]))
shot('s56', dai=5.0, **VG('hoang-hon'), nv=dict(ton=dict(TON_V(), hd=[dung([-2.2, 3.7], -80, 'vuot-rau')], bieucam_co=dict(happy=0.9)), vl=dict(VL_V(), bieucam_co=dict(happy=0.3, sad=0.3))), may=[dict(t=0, vi=[-2.9, 1.5, 6.4], nhin=[-2.9, 1.4, 3.8], fov=44, den=dict(fov=41.4))],
     chu=[dict(text='Tập sau: Cự Phú', kieu='giua', tu=3.6, den=5.0)], hk=dict(fade_ra=0.5), am=dict(sfx=[['trong', 3.4, 0.6]], nhac='lang', nhac_to=0.4))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-19', tieu_de='Tiên Nghịch — Tập 19: Bốn năm', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
