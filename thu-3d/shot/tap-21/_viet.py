# Sinh shot Tập 21 "Ngô công" (Chương 41–42) theo kich-ban/tap-21.md. Chạy: python shot/tap-21/_viet.py
# Bối cảnh: 'chinh-vien' (quảng trường; rết nằm im phía PHẢI, đầu ở (6, 0.6, -1), thân kéo về +x) · 'hnp-khu' (lối đá chiều) · 'rung' (bắt thú)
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
VL, CM, DH, AD, TCL, LP, LM, TNB, ADSM, VT, CHU, TH2 = ('vuong-lam-20t-ao-do', 'chuong-mon', 'dao-hu', 'au-duong', 'tan-co-loi', 'nam-thuy-linh-can', 'lieu-mi', 'trung-nien-huyen-dao', 'au-duong-su-muoi', 'vuong-trac-21t', 'chu-su-ty', 'ton-hao')
DA_NGAY = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
QT = dict(boicanh='chinh-vien', gio='trua', dienanh=DA_NGAY)
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
RET = dict(loai='ret', duong=[[0, 2.6, 0.6, 1.6], [1, 2.6, 0.6, 1.6]], than=[0.15, 0, 1], co=1.2, dot=48, nam=0)  # rết nằm giữa sân, đầu ở (2.6, ·, 1.6) quay về chính điện, thân kéo ra cổng
HN = dict(loai='dam-nguoi', tam=[-3.5, 0.5], n=30, r=2.6, dx=1.0, dz=1.3, huong=60)
HDT = dict(loai='dam-nguoi', tam=[2.6, 2.6], n=24, r=2.2, dx=1.0, dz=1.0, huong=-100)
QCH = dict(quan_chung=8, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14]])
QCT = dict(quan_chung=8, quan_chung_mau=[[0.5, 0.2, 0.62], [0.45, 0.18, 0.55]])
KHACH = dict(lp=dict(ma=LP, hd=[dung([2.0, 1.6], -110)]), lm=dict(ma=LM, hd=[dung([2.6, 1.2], -110)]), tnb=dict(ma=TNB, hd=[dung([4.0, 2.8], -110)]))
THEM = [-4.6, 3.4]  # bậc thềm góc sân (trái-trước): VL ngồi
VL_NGOI = lambda **k: dict(ma=VL, hd=[ngoi([THEM[0], 0.35, THEM[1]], 30, **k)])
CHU_NGOI = lambda **k: dict(ma=CHU, hd=[ngoi([THEM[0] + 0.7, 0.35, THEM[1] + 0.2], 40, **k)])
BAC = [dict(loai='ghe', vi=[THEM[0], 0, THEM[1]], cao=0.35, huong=30), dict(loai='ghe', vi=[THEM[0] + 0.7, 0, THEM[1] + 0.2], cao=0.35, huong=40), dict(loai='vat', ten='cu-phu', vi=[THEM[0] - 0.5, 0, THEM[1] + 0.2], rot=[0, 0.6, 0.15])]
VT_HANH = [1.0, 0.6]
RET_DAU = [2.6, 0.9, 1.6]

shot('s01', dai=3.0, **QT, hu=[dict(loai='ret', duong=[[0, 22, 28, -42], [3, 20, 28, -40]], co=1.6, dot=48), dict(loai='rong-tim', tam=[0, 30, -25], r=28, tu=-6)], may=[dict(t=0, vi=[-6, 1.4, 8], nhin=[0, 24, -25], fov=62)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Huyền Đạo Tông tới Hằng Nhạc bằng một con rết nghìn chân dài trăm trượng. Trong đoàn khách — một đôi đơn thuỷ linh căn, và một người trung niên áo xám mà ai cũng kính sợ.')])
shot('s02', dai=2.6, **QT, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 21: Ngô công', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. hai bên dò xét ----------
shot('s03', dai=4.0, **QT, hu=[RET, HN, HDT], **QCT, nv=dict(**KHACH, vt=dict(ma=VT, hd=[dung([-2.4, -0.2], 60, 'sau')]), vl=dict(ma=VL, hd=[dung([-3.4, 1.4], 60)], cam=CU_PHU)), may=[dict(t=0, vi=[3.6, 1.7, 4.4], nhin=[-2.6, 1.3, 0.4], fov=46)],
     thoai=[dan(0.3, 'Đệ tử Huyền Đạo Tông ngấm ngầm so đo — chú ý mấy áo đen tầng sáu, và Vương Trác tầng năm. Còn Vương Lâm tầng ba — bị bỏ qua. Trừ Liễu Mi, không ai nhìn cậu lần thứ hai.')])
shot('s04', dai=4.6, **QT, nv=dict(ad=dict(ma=AD, hd=[dung([2.6, -2.8], -100, 'sau', p=dict(head=[0, 0, 0.15]))], bieucam_co=dict(happy=0.6)), tcl=dict(ma=TCL, hd=[dung([3.1, -2.3], -120, 'sau')], bieucam_co=dict(happy=0.4))), may=TD('ad', 'tcl'),
     thoai=[noi('bc', 'ad', 0.2, 'Nếu Hằng Nhạc chỉ có chừng này đệ tử — trận này chắc thắng. Nhưng đám cáo già ấy xảo quyệt lắm, át chủ bài toàn giấu tới phút chót.', nghi=True)])
shot('s05', dai=5.0, **QT, nv=dict(cm=dict(ma=CM, hd=[dung([-0.4, -3.6], 60, 'sau')], nhin=[[0, 'nv:lp']], bieucam_co=dict(sad=0.4, angry=0.2)), lp=dict(ma=LP, hd=[dung([2.0, 1.6], -110)])), may=[cam('cm', goc=-20, xa=0.9, fov=30)],
     thoai=[noi('gia', 'cm', 0.3, 'Năm trăm năm — Hằng Nhạc sa sút tới mức này, kém cả Huyền Đạo Tông vốn vô danh năm xưa, thua liền mấy trận. Tưởng lần này chắc thắng… ai ngờ họ lại có hai đệ tử đơn thuỷ linh căn.', nghi=True)])
shot('s06', dai=3.6, **QT, nv=dict(cm=dict(ma=CM, hd=[dung([-0.4, -3.6], 80, 'sau')], nhin=[[0, 'nv:tnb']], khong_chop=True, bieucam=[[0.4, dict(surprised=0.6)], [1.6, dict(angry=0.4)]]), tnb=dict(ma=TNB, hd=[dung([4.0, 2.8], -110)])), may=[cam('cm', goc=20, xa=0.75, fov=28)],
     thoai=[noi('gia', 'cm', 0.8, 'Chẳng lẽ phải để hạch tâm đệ tử áo tím xuất trận? Họ đang toạ tử quan… Thôi. Đối phương có đệ tử như thế — phải để hạch tâm đệ tử ra.', nghi=True)])
shot('s07', dai=3.4, **QT, nv=dict(cm=dict(ma=CM, hd=[tt([-0.4, -3.6], 80, handR=[-0.5, 1.1, 0.4], fingR='palm')], bieucam_co=dict(happy=0.5)), ad=dict(ma=AD, hd=[dung([2.6, -2.8], -100, 'sau'), di([2.6, -2.8], [0.6, -5.5], 2.4, 3.4)])), may=TD('cm', 'ad'),
     thoai=[noi('gia', 'cm', 0.2, 'Âu Dương đạo hữu — các đệ tử đi đường vất vả, cho chúng xuống nghỉ. Mấy lão già chúng ta vào điện tụ họp — mời!')])
shot('s08', dai=4.6, **QT, nv=dict(dh=dict(ma=DH, hd=[dung([-1.2, -3.2], 150, 'sau')], nhin=[[0, 'nv:vt']]), vt=dict(ma=VT, hd=[dung([-1.6, -1.0], -30, 'om-quyen')], bieucam_co=dict(happy=0.4))), may=TD('dh', 'vt', mo='can'),
     thoai=[noi('gia', 'dh', 0.2, 'Vương Trác — đệ tử Huyền Đạo Tông giao cho ngươi tiếp đãi. Có sai sót — vi sư không tha!'), noi('vt', 'vt', None, 'Sư phụ yên tâm — các sư huynh sư tỷ Huyền Đạo Tông, đệ tử nhất định tiếp đãi chu đáo.')])
shot('s09', dai=3.6, **QT, nv=dict(dh=dict(ma=DH, hd=[dung([-1.2, -3.2], 110, 'sau'), di([-1.2, -3.2], [0, -5.6], 2.6, 3.6)], bieucam_co=dict(happy=0.5))), hu=[HDT], **QCT, may=[cam('dh', goc=-20, xa=1.2, fov=32)],
     thoai=[noi('gia', 'dh', 0.2, 'Các sư điệt Huyền Đạo Tông cần gì cứ nói với Vương Trác. Lão phu già rồi, không chen vào chỗ người trẻ nữa — các ngươi giao lưu nhiều vào.')])
shot('s10', dai=4.0, **QT, hu=[RET, HN, HDT], **QCH, nv=dict(lp=dict(ma=LP, hd=[dung([2.0, 1.6], -110)], bieucam_co=dict(happy=0.5)), n1=dict(ma='nu-de-tu', hd=[dung([1.2, 1.3], 70)], nhin=[[0, 'nv:lp']], bieucam_co=dict(happy=0.8)), n2=dict(ma='tu-su-muoi', hd=[dung([1.4, 2.2], 100)], nhin=[[0, 'nv:lp']], bieucam_co=dict(happy=0.7))),
     may=[dict(t=0, vi=[-0.6, 1.6, 4.8], nhin=[1.6, 1.3, 1.6], fov=44)], am=dict(nen=[['dam-dong', 0.3]]))
# ---------- C. bậc thềm ----------
shot('s11', dai=4.0, **QT, hu=BAC + [RET], nv=dict(vl=dict(ma=VL, hd=[di([-3.0, 1.6], THEM, 0, 1.6), ngoi([THEM[0], 0.35, THEM[1]], 30, t0=1.6, p=dict(head=[-0.4, 0, 0]))])), may=[dict(t=0, vi=[-6.6, 1.2, 5.6], nhin=[-4.2, 0.8, 3.0], fov=44)],
     thoai=[dan(1.8, 'Cậu không thích náo nhiệt.')])
shot('s12', dai=3.4, **QT, hu=BAC, nv=dict(vl=VL_NGOI(), chu=dict(ma=CHU, hd=[di([-3.0, 2.2], [THEM[0] + 0.7, THEM[1] + 0.2], 0, 1.4), ngoi([THEM[0] + 0.7, 0.35, THEM[1] + 0.2], 40, t0=1.4)], nhin=[[1.4, 'nv:vl']], bieucam_co=dict(happy=0.5))), may=TD('chu', 'vl', ong=42),
     thoai=[noi('nkd', 'chu', 1.5, 'Vương sư đệ — muội vẫn muốn tìm dịp chúc mừng đệ lên tầng ba. Trong nội môn, ít ai khổ tu như đệ.')])
shot('s13', dai=2.6, **QT, hu=BAC, nv=dict(vl=dict(VL_NGOI(), nhin=[[0, 'nv:chu']], bieucam_co=dict(happy=0.4)), chu=CHU_NGOI()), may=TD('vl', 'chu', ong=42), thoai=[noi('vl', 'vl', 0.2, 'Sư tỷ quá lời. Ta thấy đa số đều chuyên tâm tu luyện cả.')])
shot('s14', dai=5.0, **QT, hu=BAC, nv=dict(chu=dict(CHU_NGOI(p=dict(head=[-0.3, 0, 0])), bieucam_co=dict(sad=0.4)), vl=VL_NGOI()), may=TD('chu', 'vl', mo='can', ong=42),
     thoai=[noi('nkd', 'chu', 0.3, 'Vương sư đệ đừng tự hạ mình. Bốn năm bế quan ở hậu sơn, gần như ai cũng hay ra ngoài — riêng đệ muội hiếm khi thấy. Tu luyện khô khan lắm… nói thật lòng — muội phục đệ.')])
shot('s15', dai=2.6, **QT, hu=BAC, nv=dict(vl=dict(VL_NGOI(p=dict(handR=[-0.02, 1.0, 0.2], fingR='chi')), nhin=[[0, 'nv:chu']], bieucam_co=dict(happy=0.5)), chu=CHU_NGOI()), may=TD('vl', 'chu', ong=42), thoai=[noi('vl', 'vl', 0.2, 'Chu sư tỷ — tỷ cũng tầng ba đấy thôi.')])
shot('s16', dai=4.0, **QT, hu=BAC, nv=dict(chu=dict(CHU_NGOI(), bieucam_co=dict(sad=0.8))), may=[cam('chu', goc=25, xa=0.75, fov=28)],
     thoai=[noi('nkd', 'chu', 0.3, 'Ba năm trước muội đã tầng ba rồi. Vậy mà tới giờ, những người vốn không bằng muội… đều vượt cả. Có lẽ… muội thật sự không chặt được trần duyên.')])
shot('s17', dai=3.0, **QT, hu=BAC, nv=dict(vl=dict(VL_NGOI(), nhin=[[1.0, 'nv:chu']]), chu=CHU_NGOI()), may=TD('vl', 'chu', ong=42), thoai=[noi('vl', 'vl', 1.0, 'Đại đạo vô tình. Sư tỷ muốn tiến — trần duyên, phải chặt.')])
shot('s18', dai=4.0, **QT, hu=BAC, nv=dict(chu=dict(CHU_NGOI(p=dict(head=[0, -0.5, 0])), nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.9))), may=[cam('chu', goc=-25, xa=0.7, fov=28)],
     thoai=[noi('nkd', 'chu', 0.6, 'Vương sư đệ — muội thấy tầng ba của đệ cũng tới đỉnh rồi, lúc nào cũng có thể đột phá. Chắc chẳng bao lâu nữa… đệ sẽ vượt muội.')])
shot('s19', dai=3.4, **QT, hu=BAC, nv=dict(vl=dict(VL_NGOI(), nhin=[[0, 'nv:chu'], [1.2, [0, 6, 10]]], bieucam=[[0.6, dict(happy=0.3, sad=0.4)]]), chu=CHU_NGOI()), may=TD('vl', 'chu', mo='can', ong=42),
     thoai=[noi('vl', 'vl', 0.6, 'Ngắn hạn ta không đột phá nổi đâu. Trần duyên — đâu phải nói chặt là chặt. Ta không làm được.')])
shot('s20', dai=3.0, **QT, hu=BAC, nv=dict(chu=dict(CHU_NGOI(), nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.3))), may=[cam('chu', goc=25, xa=0.8, fov=28)], thoai=[noi('nkd', 'chu', 0.3, 'Vương sư đệ… muội hỏi đường đột — trần duyên mà đệ không chặt được… là gì?')])
shot('s21', dai=5.0, **QT, hu=BAC, nv=dict(vl=dict(VL_NGOI(), nhin=[[0, [-30, 3, 8]]], khong_chop=True, bieucam_co=dict(sad=0.6))), may=[cam(goc=-25, xa=0.7, fov=28)], hk=dict(loc='saturate(0.85)'),
     thoai=[nghi(0.6, 'Bách thiện hiếu vi tiên. Ơn cha mẹ — sao nói chặt là chặt. Ta không làm được.')])
shot('s21b', dai=2.0, boicanh='nha-vuong', gio='chieu', nv=dict(cha=dict(ma='cha', hd=[dung([8.6, 1.2], -90, 'sau', p=dict(spine=[0.2, 0, 0]))], bieucam_co=dict(sad=0.4)), me=dict(ma='me', hd=[dung([8.6, 2.0], -90, 'chap')], bieucam_co=dict(sad=0.5))),
     may=[dict(t=0, vi=[11.5, 1.5, 1.9], nhin=[8.6, 1.3, 1.6], fov=36)], hk=dict(loc='sepia(0.6) blur(0.6px) brightness(0.9)', vignette=0.35, fade_vao=0.3, fade_ra=0.3))
shot('s22', dai=4.0, **QT, hu=BAC, nv=dict(chu=dict(CHU_NGOI(p=dict(head=[-0.3, 0, 0])), bieucam_co=dict(sad=0.7)), vl=VL_NGOI()), may=TD('chu', 'vl', mo='can', ong=42),
     thoai=[noi('nkd', 'chu', 0.3, 'Cái muội không chặt được — là tình thân. Tu tiên… tàn khốc quá. Có lẽ muội vốn không hợp.')])
shot('s23', dai=2.6, **QT, hu=BAC, nv=dict(vl=dict(VL_NGOI(), nhin=[[0, 'nv:chu'], [1.2, [1.0, 1.5, 0.6]]], bieucam=[[1.2, dict(surprised=0.3)]]), chu=CHU_NGOI()), may=[cam(goc=-30, xa=0.8, fov=30)])
VT0 = lambda **k: dict(ma=VT, hd=[dung(VT_HANH, -100, **k)])
shot('s24', dai=3.0, **QT, nv=dict(vt=dict(VT0(), nhin=[[0, [THEM[0], 1.0, THEM[1]]]], khong_chop=True, bieucam_co=dict(angry=0.9))), may=[cam('vt', goc=-15, xa=0.75, fov=28)], hk=dict(loc='contrast(1.1)'))
shot('s25', dai=5.0, **QT, hu=[HDT], **QCT, nv=dict(vt=dict(VT0(), hd=[dung(VT_HANH, 40, 'sau')], nhin=[[0, 'nv:lp']], bieucam_co=dict(happy=0.6)), lp=dict(ma=LP, hd=[dung([2.0, 1.6], -110)])), may=TD('vt', 'lp', mo='can'),
     thoai=[noi('vt', 'vt', 0.3, 'Các vị sư huynh sư tỷ Huyền Đạo Tông vừa nói con rết nghìn chân thích ăn thú sống — mấy ngày các vị ở Hằng Nhạc, việc cho nó ăn cứ giao cho chúng tôi. Tôi có một sư đệ rất hợp với việc này.', to=1.1)])
shot('s26', dai=4.0, **QT, nv=dict(lp=dict(ma=LP, hd=[dung([2.0, 1.6], -110)], nhin=[[0, 'nv:vt']], bieucam_co=dict(sad=0.3)), vt=VT0()), may=TD('lp', 'vt', mo='can'), chu=[dict(text='Liễu Phong — Huyền Đạo Tông, đơn thuỷ linh căn', kieu='goc', tu=0.3, den=3.6)],
     thoai=[noi('tsh', 'lp', 0.3, 'Vương Trác sư huynh — việc này e không ổn. Rết nghìn chân dã tính chưa thuần, người lạ cho ăn — sẽ có nguy hiểm.')])
shot('s27', dai=3.6, **QT, nv=dict(vt=dict(VT0(), bieucam_co=dict(happy=0.6)), lp=dict(ma=LP, hd=[dung([2.0, 1.6], -110)])), may=TD('vt', 'lp'),
     thoai=[noi('vt', 'vt', 0.2, 'Không sao đâu, Liễu sư huynh. Người tu tiên há vì nguy hiểm mà chùn bước? Các vị là khách quý — việc tạp dịch, tự nhiên chúng tôi phải lo.')])
shot('s28', dai=2.6, **QT, nv=dict(lp=dict(ma=LP, hd=[dung([2.0, 1.6], -110)], bieucam_co=dict(sad=0.3, aa=0.3))), may=[cam('lp', goc=25, xa=0.8, fov=28)])
shot('s29', dai=2.4, **QT, nv=dict(tnb=dict(ma=TNB, hd=[dung([4.0, 2.8], -110, p=dict(handR=[-0.05, 1.2, 0.2], fingR='fist'))], nhin=[[0, [0, 1, 5]]])), may=[cam('tnb', goc=-15, xa=0.75, fov=28)], am=dict(sfx=[['cop', 0.6, 0.1]]))
shot('s30', dai=2.6, **QT, nv=dict(lp=dict(ma=LP, hd=[dung([2.0, 1.6], -110)], bieucam=[[0.3, dict(surprised=0.4)]])), may=[cam('lp', goc=25, xa=0.8, fov=28)], thoai=[noi('tsh', 'lp', 0.8, 'Đã vậy… phiền các sư huynh Hằng Nhạc.')])
shot('s31', dai=3.6, **QT, hu=BAC, nv=dict(vt=dict(ma=VT, hd=[tt(VT_HANH, -120, handR=[-0.3, 1.4, 0.5], fingR='chi')], bieucam_co=dict(happy=0.7, angry=0.3)), vl=VL_NGOI()), may=[dict(t=0, vi=[2.2, 1.6, 2.6], nhin=[-2.6, 1.2, 1.6], fov=44)],
     thoai=[noi('vt', 'vt', 0.3, 'Vương Lâm sư đệ — việc cho rết nghìn chân ăn, giao cho ngươi đấy! Ngươi nhớ cẩn thận nhé!', to=1.3)])
shot('s32', dai=3.0, **QT, hu=[HDT] + BAC, **QCT, nv=dict(**KHACH, vl=VL_NGOI()), may=[dict(t=0, vi=[-3.0, 1.4, 5.4], nhin=[2.4, 1.4, 1.8], fov=46)], thoai=[dan(0.4, 'Họ hiểu ra ngay: tên Vương Lâm này — đắc tội Vương Trác rồi.')])
shot('s33', dai=4.6, **QT, hu=[HN], **QCH, nv=dict(d1=dict(ma='de-tu-hnp', hd=[dung([-2.4, -0.2], 160)], bieucam_co=dict(happy=0.8)), d2=dict(ma='tu-y-hnp', hd=[dung([-1.8, 0.4], 200)], bieucam_co=dict(happy=0.6))), may=TD('d1', 'd2'),
     thoai=[noi('kd', 'd1', 0.2, 'Ta còn đang nghĩ Vương Trác nói ai — quả nhiên là Vương Lâm!'), noi('kd2', 'd2', None, 'Việc này hợp với hắn thật — với thiên tư ấy, tu luyện đúng là phí thời gian!')])
shot('s34', dai=3.0, **QT, hu=[HDT], **QCT, nv=dict(**KHACH), may=[dict(t=0, vi=[0.4, 1.6, 4.2], nhin=[2.6, 1.3, 2.0], fov=44)], thoai=[dan(0.3, 'Chuyện này — môn phái nào cũng có. Chẳng đáng gì.')])
shot('s35', dai=3.6, **QT, hu=BAC, nv=dict(chu=dict(CHU_NGOI(), nhin=[[0, [1, 1.5, 0.6]], [1.2, 'nv:vl']], bieucam_co=dict(angry=0.5, sad=0.4)), vl=VL_NGOI()), may=TD('chu', 'vl', mo='can', ong=42),
     thoai=[noi('nkd', 'chu', 0.4, 'Vương sư đệ… nếu muội không tới ngồi đây, hắn đã không nhắm vào đệ. Muội…')])
shot('s36', dai=4.6, **QT, hu=BAC, nv=dict(vl=dict(VL_NGOI(), khong_chop=True, bieucam_co=dict(relaxed=0.4))), may=[cam(goc=-25, xa=0.75, fov=28)],
     thoai=[nghi(0.2, 'Vương Trác nhắm vào ta đâu phải mới một hai ngày. Từ lần đầu gặp đã mỉa mai. Cả nội môn khinh ta — vì lời đồn tự sát mới vào phái.')])
shot('s37', dai=3.6, **QT, hu=BAC, nv=dict(lp=dict(ma=LP, hd=[di([-1.2, 1.6], [-3.6, 2.6], 0, 1.2), dung([-3.6, 2.6], -140, t0=1.2)], nhin=[[1.2, 'nv:vl']], bieucam_co=dict(relaxed=0.4)), vl=VL_NGOI()), may=TD('lp', 'vl', mo='can'),
     thoai=[noi('tsh', 'lp', 1.2, 'Đây là Vương Lâm sư đệ phải không? Rết nghìn chân của tệ tông dã tính chưa thuần — lúc cho ăn, cẩn thận, đừng tới gần quá, kẻo bị nó làm hại.')])
shot('s38', dai=3.0, **QT, hu=BAC + [RET], nv=dict(vl=VL_NGOI(), chu=dict(ma=CHU, hd=[ngoi([THEM[0] + 0.7, 0.35, THEM[1] + 0.2], 40), di([THEM[0] + 0.7, THEM[1] + 0.2], [-1, 6], 1.2, 3.0)])), may=[dict(t=0, vi=[-8, 3.5, 9], nhin=[1, 0.5, 0], fov=52)])
# ---------- D. con rết ----------
shot('s39', dai=4.0, **QT, hu=[RET], nv=dict(vl=dict(ma=VL, hd=[di(THEM, [-2.5, 0.4], 0, 3.2), dung([-2.5, 0.4], 80, t0=3.2)], cam=CU_PHU)), may=[dict(t=0, vi=[-6.5, 1.6, 6.0], nhin=[3.5, 2.0, -0.6], fov=54)])
shot('s40', dai=5.6, **QT, hu=[RET], may=[dict(t=0, vi=[6.5, 2.8, 3.5], nhin=[2.8, 0.8, 4.5], fov=42), dict(t=1.9, vi=[6.0, 0.9, 8.0], nhin=[2.9, 0.4, 9.5], fov=42), dict(t=3.8, vi=[-1.2, 1.6, -2.6], nhin=RET_DAU, fov=34)], hk=dict(loc='contrast(1.1)'), am=dict(sfx=[['go-duc', 0.3, 0.15, 5.0]]))
shot('s41', dai=3.0, **QT, hu=[RET, dict(loai='suong', vi=RET_DAU, tu=0.4), dict(loai='song-khi', vi=[2.6, 0, 1.0], huong=[-1, 0, -0.3], tu=0.6)], cham=[[0.4, 1.6, 0.5]], may=[dict(t=0, vi=[-1.2, 1.7, -2.6], nhin=RET_DAU, fov=30)], hk=dict(rung=[[0.6, 0.15]]), am=dict(sfx=[['gio-manh', 0.5, 0.4, 1.2]]))
shot('s42', dai=3.0, **QT, hu=[dict(loai='suong-gia', nv='vl', tu=0, den=1.4), dict(loai='soi-khi', nv='vl', tu=1.2, soi=99, den=2.4), dict(loai='suong', vi=[-2.5, 1.4, 0.4], tu=1.6)], nv=dict(vl=dict(ma=VL, hd=[dung([-2.5, 0.4], 80)], cam=CU_PHU, bieucam=[[0.2, dict(sad=0.4)], [1.8, dict(relaxed=0.5)]])), may=[cam(goc=-30, xa=1.0, fov=32)])
shot('s43', dai=3.0, **QT, hu=[RET, dict(loai='loe-diem', vi=[RET_DAU[0] + 0.5, RET_DAU[1] + 0.2, RET_DAU[2] + 0.6], tu=0.3, mau='do', co=0.25)], may=[dict(t=0, vi=[-1.0, 1.6, -2.4], nhin=RET_DAU, fov=26)])
shot('s44', dai=2.6, **QT, nv=dict(vl=dict(ma=VL, hd=[dung([-2.5, 0.4], 80)], cam=CU_PHU, bieucam_co=dict(happy=0.4, surprised=0.2))), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[nghi(0.3, 'Không hổ là linh thú — còn có biểu cảm như người.')])
shot('s45', dai=4.0, boicanh='rung', gio='chieu', hu=[dict(loai='than-thuc', nv='vl', tu=0.3, r=5), dict(loai='thu', ten='ga', vi=[1.6, 0, -1.0], huong=-120), dict(loai='dan-luc', vat='bao-tai', vi=[1.6, 0, -1.0], tu=1.4, len=0.8, cao=1.0)],
     nv=dict(vl=dict(ma=VL, hd=[dung([-0.6, 0.4], 60), tt([-0.6, 0.4], 60, t0=1.2, handR=[-0.2, 1.2, 0.5], fingR='palm')], cam=CU_PHU)), may=[dict(t=0, vi=[-2.0, 1.5, 3.0], nhin=[0.6, 0.8, -0.4], fov=46)])
S[-1]['hu'] = [h for h in S[-1]['hu'] if h['loai'] != 'dan-luc']
HK = dict(boicanh='hnp-khu', gio='chieu', dienanh=DA_NGAY, bc=dict(nhaNam=False))
KDAO = dict(adsm=dict(ma=ADSM, hd=[dung([8.0, 0.6], -100)], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.7)), th2=dict(ma=TH2, hd=[dung([8.6, 0.0], -110)], nhin=[[0, 'nv:vl']]), d=dict(ma='de-tu-huyen-dao-nam', hd=[dung([8.8, 1.0], -100)]))
VLX = lambda **k: dict(ma=VL, hd=[dung([6.4, 0.3], 80, **k)], cam=CU_PHU + [['bao-tai', 'leftHand', dict(scale=0.5)]])
shot('s46', dai=4.0, **HK, nv=dict(**KDAO, vl=dict(ma=VL, hd=[di([3.5, 0.3], [6.4, 0.3], 0, 2.4), dung([6.4, 0.3], 80, t0=2.4)], cam=CU_PHU + [['bao-tai', 'leftHand', dict(scale=0.5)]])), may=[dict(t=0, vi=[7.2, 1.6, 4.2], nhin=[7.0, 1.2, 0.3], fov=46)], am=dict(sfx=[['cuoi-xa', 2.6, 0.3, 1.2]]))
shot('s47', dai=3.6, **HK, nv=dict(adsm=dict(KDAO['adsm'], hd=[tt([8.0, 0.6], -100, handR=[-0.05, 1.22, 0.2], fingR='palm')]), vl=VLX()), may=[cam('adsm', goc=-25, xa=1.0, fov=30)], chu=[dict(text='Âu Dương sư muội — Huyền Đạo Tông', kieu='goc', tu=0.3, den=3.4)],
     thoai=[noi('nkd', 'adsm', 0.3, 'Sư đệ này — bắt mấy con thú nhỏ thế, rết nghìn chân ăn không no đâu. Đệ kiếm một con rắn to ấy — đó mới là món nó thích nhất.')])
shot('s48', dai=4.6, **HK, nv=dict(th2=dict(KDAO['th2'], bieucam_co=dict(happy=0.6, angry=0.3)), adsm=KDAO['adsm'], vl=VLX()), may=TD('th2', 'adsm', mo='can'),
     thoai=[noi('kd3', 'th2', 0.2, 'Âu Dương sư muội, thằng ngốc này ngày thường như câm ấy, sư muội đừng để ý. Các vị không biết đâu — hồi đó nó vốn không có tư cách tu tiên, trượt hết các vòng khảo hạch, chỉ là một ký danh.')])
shot('s49', dai=3.0, **HK, nv=dict(d=dict(KDAO['d'], nhin=[[0, 'nv:th2']]), th2=KDAO['th2']), may=[cam('d', goc=25, xa=0.9, fov=30)], thoai=[noi('tsh', 'd', 0.3, 'Ký danh? Nhưng ta thấy hắn mặc áo đỏ — là nội môn đệ tử của Hằng Nhạc mà?')])
shot('s50', dai=4.0, **HK, nv=dict(th2=dict(KDAO['th2'], bieucam_co=dict(happy=1, aa=0.4)), d=KDAO['d']), may=[cam('th2', goc=-25, xa=0.9, fov=30)],
     thoai=[noi('kd3', 'th2', 0.2, 'Ta chưa nói hết! Thằng phế vật này không biết dùng cách hạ tiện gì lấy lòng được một sư thúc, chẳng bao lâu được nhận làm đệ tử thật. Nhưng dù vậy — vẫn là phế vật!')])
shot('s51', dai=2.6, **HK, nv=dict(vl=dict(ma=VL, hd=[dung([6.4, 0.3], 80), di([6.4, 0.3], [12, 0.6], 1.0, 2.6)], cam=CU_PHU + [['bao-tai', 'leftHand', dict(scale=0.5)]], nhin=[[0, 'nv:th2']], bieucam_co=dict(relaxed=0.2)), th2=KDAO['th2']), may=[cam(goc=-20, xa=0.8, fov=28)])
shot('s52', dai=3.4, **QT, hu=[RET, dict(loai='vat-bay', ten='bao-tai', duong=[[0.6, -2.0, 1.0, 0.4], [1.3, 1.6, 0.1, 0.2]], cung=0.6, xoay=4, co=0.5)], nv=dict(vl=dict(ma=VL, hd=[tt([-2.5, 0.4], 80, handL=[0.35, 1.2, 0.4], fingL='palm')], cam=CU_PHU)), may=[dict(t=0, vi=[-1.6, 1.4, 3.6], nhin=[2.2, 0.8, -0.2], fov=46)])
shot('s53', dai=2.6, **QT, hu=[RET, dict(loai='loe-diem', vi=[RET_DAU[0] + 0.5, RET_DAU[1] + 0.2, RET_DAU[2] + 0.6], tu=0.3, mau='do', co=0.25)], may=[dict(t=0, vi=[-1.3, 1.5, -2.2], nhin=RET_DAU, fov=30)])
shot('s54', dai=5.0, **QT, hu=[RET, dict(loai='khi-den', a=[RET_DAU[0], RET_DAU[1] - 0.2, RET_DAU[2] - 0.6], b=[1.6, 0.1, 0.2], tu=0.6, den=5, hut=2.6)], cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[-1.4, 1.5, -1.4], nhin=[1.8, 0.6, 0.6], fov=46)],
     am=dict(sfx=[['tach', 0.9, 0.3, 2.0], ['hut' if False else 'gio-manh', 2.6, 0.2, 1.5]]))
shot('s55', dai=3.0, **QT, hu=[RET], nv=dict(vl=dict(ma=VL, hd=[dung([-2.5, 0.4], 80), di([-2.5, 0.4], [-3.6, 0.7], 0.2, 1.0, lui=True)], cam=CU_PHU, nhin=[[0, RET_DAU]], bieucam_co=dict(angry=0.3))), may=[cam(goc=-30, xa=0.9, fov=30)],
     thoai=[nghi(1.0, 'Rết nào cũng có độc — độc là vũ khí mạnh nhất của chúng. Hồi nhỏ ta đọc trong sách: độc rết liên quan tới thân hình — con càng to, độc càng mạnh.')])
shot('s56', dai=4.6, **QT, hu=[RET], nv=dict(vl=dict(ma=VL, hd=[dung([-3.6, 0.7], 80)], cam=CU_PHU, nhin=[[0, RET_DAU]], khong_chop=True, bieucam=[[1.2, dict(sad=0.5, relaxed=0.3)]])), may=[cam(goc=-20, xa=0.8, fov=28, den=dict(fov=26.3))],
     chu=[dict(text='Tập sau: Độc rết', kieu='giua', tu=3.2, den=4.6)], hk=dict(fade_ra=0.5), thoai=[nghi(1.0, 'Độc rết…')], am=dict(sfx=[['trong', 3.0, 0.6]], nhac='lang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-21', tieu_de='Tiên Nghịch — Tập 21: Ngô công', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
