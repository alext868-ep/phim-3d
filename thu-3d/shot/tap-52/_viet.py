# Sinh shot Tập 52 "Điệu kiếp" (Chương 103–104) theo kich-ban/tap-52.md. Chạy: python shot/tap-52/_viet.py
# ⚠ LUẬT DÀN DỰNG (kịch bản): không một khung máu me — mỗi cái chết cắt trước khoảnh khắc: tiếng động khô + ánh tím loé, rồi sang mặt người chứng kiến; chỉ thấy khói vàng (hồn) bay vào hồn kỳ;
#   không xác/ đầu/ máu; cha mẹ Vương Lâm tuyệt đối không lộ (cổng khép, khung đen); thị kiến của VL = trắng loá; nhạc trầm tang tóc.
# Bối cảnh: 'cho-huyen' (trấn phía bắc + trấn Vương gia) · 'dai-trach' (đại trạch Vương gia: cổng son z=7.5, sân, nhà chính z≈−9.6) · 'man-hoang' (Quyết Minh cốc) · 'nha-vuong' (làng VL, cổng chữ Phúc).
# Trục trạch: DHN tiến trái → phải vào trong; VT, VH đứng trái (ngoài cổng, rồi giữa sân trái); KM phải sau; tộc nhân tụ phải sân.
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
def bay(duong, t0=None, lech=0):
    d = dict(hd='dung-kiem', duong=duong, lech=lech)
    if t0 is not None: d['t0'] = t0
    return d
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
VLA, DHN, KM, VD, EVD, VT, VH = 'vuong-lam-27t-ao-den', 'dang-hoa-nguyen', 'khai-minh', 'vuong-dao', 'vuong-dao-muoi', 'vuong-trac-24t', 'vuong-hao-truong-thanh'
TTH, TTM, TTT, TTU, CVT = 'tam-thuc', 'tam-tham', 'tam-thuc-to', 'tu-thuc', 'cha-vuong-trac'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
TANG = dict(nhac='tram', nhac_to=0.4)
TRAN = dict(boicanh='cho-huyen', gio='sang', bc={})
KHO = dict(loc='sepia(0.35) saturate(0.8) brightness(1.05)')
NONG = dict(loc='sepia(0.25) saturate(1.15) brightness(1.08) contrast(1.05)')      # trưa như lò lửa
TOI = dict(loc='brightness(0.7) saturate(0.55) hue-rotate(-15deg) contrast(1.15)')   # trời tối sầm khi gương giáng
DT = lambda gio='chieu', **bc: dict(boicanh='dai-trach', gio=gio, bc=bc)
DH_V, KM_V = [-0.7, 1.6], [0.6, 1.6]
GUONG = [['ngoc-phu', 'leftHand', dict(pos=[0, 0.03, 0.04], scale=2.2)]]
KMd = lambda *hd, **k: dict(dict(ma=KM, hd=list(hd) or [dung(KM_V, 180, 'sau')]), **k)
DHd = lambda *hd, **k: dict(dict(ma=DHN, hd=list(hd) or [dung(DH_V, 120, 'sau')], bieucam_co=dict(angry=0.5)), **k)
KINH = lambda vi, co=1.0, tu=0, **k: [dict({'loai': 'phap-tran', 'vi': vi, 'co': co, 'mau': 'trang', 'tu': tu, 'dung': [1, 0], 'xoay': 0.3, 'sang': 0.6}, **k), dict({'loai': 'man-sang', 'vi': [vi[0], vi[1] - co, vi[2]], 'r': co * 0.9, 'tu': tu, 'mau': 0xd8e0e8}, **k)]
HON = lambda a, b, tu=0, **k: dict({'loai': 'phun-khi', 'tu_vi': a, 'den_vi': b, 'tu': tu, 'den': tu + 1.6, 'mau': [1, 0.85, 0.35], 'day': 0.03, 'xoan': 0.5}, **k)
CO = lambda vi, tu=-9: dict(loai='co-phuon', vi=vi, mau=0x141216, cao=2.4, huong=90)
# ĐOẠN A — MỞ
shot('s01', dai=3.2, **TRAN, nv=dict(dh=DHd(dung(DH_V, 90, 'sau'), bieucam_co=dict(angry=0.9)), km=KMd()), may=[cam('dh', goc=-25, xa=0.7, fov=26)], hk=dict(VA(), **KHO), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm thoát khỏi bẫy nhân khôi của Thi Âm Tông ở Quyết Minh cốc. Còn Đằng Hoá Nguyên — nhờ tu sĩ Khải Minh đi tìm chí thân của kẻ đã giết cháu mình.')])
shot('s02', dai=2.6, **DT(), may=[dict(t=0, vi=[0, 2, 14], nhin=[0, 2, 0], fov=44)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 52: Điệu kiếp', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — GƯƠNG CỔ (trấn phía bắc)
shot('s03', dai=5.0, **TRAN, nv=dict(dh=DHd(dung(DH_V, 90, 'sau'), khong_chop=True, bieucam=[[0, dict(angry=0.8, happy=0.3)], [2.0, dict(sad=0.6, angry=0.7)]]), km=KMd()), may=[cam('dh', goc=-30, xa=0.75, fov=28)], hk=KHO, am=TANG,
     thoai=[noi('dhn', 'dh', 0.3, 'Lệ nhi — thái gia gia tới báo thù cho con.', nghi=True), dan(None, 'Nghĩ tới Đằng Lệ, lão không kìm được bi thương: hậu bối đời thứ tư nổi bật nhất Đằng gia, thiên tư tuyệt giai — cứ thế đột ngột bị người giết. Sau khi Đằng Lệ chết, lão đã điều tra kỹ, hiểu rõ đầu đuôi — ngoài Vương Lâm ra, lão ghi hận tất cả những kẻ liên quan tới cái chết ấy.')])
shot('s04', dai=7.0, **TRAN, nv=dict(dh=DHd(dung(DH_V, 90, 'sau'), nhin=[[0, 'nv:km']]), km=KMd(dung(KM_V, -90, 'sau'), nhin=[[0, 'nv:dh']], bieucam_co=dict(sad=0.4))), may=[cam('km', goc=25, xa=0.8, fov=28)], hk=KHO,
     thoai=[noi('km', 'km', 0.3, 'Đằng đạo hữu — người ấy ta đã tính ra cho ngươi rồi — đang ở Quyết Minh cốc. Sao ngươi còn muốn tìm chí thân của hắn? Thôi đi, Đằng đạo hữu — oan có đầu nợ có chủ. Giận lây sang phàm nhân — chuyện này truyền ra, khó nghe lắm.')])
GV = [0.1, 2.6, 0.6]
shot('s05', dai=5.0, **TRAN, hu=[dict(loai='vat-bay', ten='ngoc-phu', duong=[[0.6, KM_V[0] + 0.1, 1.3, KM_V[1]], [1.6, *GV], [2.6, GV[0] + 0.8, GV[1], GV[2] - 0.4], [3.6, GV[0] - 0.8, GV[1], GV[2] + 0.2], [5, *GV]], co=2.2, cung=0.1)],
     nv=dict(dh=DHd(dung(DH_V, 90, 'sau')), km=KMd(dung(KM_V, -90, 'sau'), tt(KM_V, -90, t0=0.4, handL=[0.1, 1.25, 0.4], fingL='palm'), tt(KM_V, -90, t0=1.2, handR=[-0.2, 1.5, 0.4], fingR='chi'), cam=[['ngoc-phu', 'leftHand', dict(pos=[0, 0.03, 0.04], scale=2.2, den=0.6)]])), cham=[[0.6, 3.6, 0.5]],
     may=[dict(t=0, vi=[-1.2, 1.6, 5.2], nhin=[0, 1.9, 1], fov=52)], hk=KHO, thoai=[dan(3.6, 'Tu sĩ biết — manh mối quá ít.')])
shot('s06', dai=5.0, **TRAN, hu=KINH(GV, 0.9, 2.4), nv=dict(km=KMd(dung(KM_V, -90, 'sau'), tt(KM_V, -90, t0=0.4, handR=[-0.05, 1.6, 0.2], fingR='chi'), tt(KM_V, -90, t0=1.4, handL=[0.1, 1.25, 0.4], fingL='cam', handR=[-0.1, 1.3, 0.45], fingR='chi'), tt(KM_V, -90, t0=2.2, handL=[0.2, 1.6, 0.6], fingL='palm'), cam=[['ngoc-phu', 'leftHand', dict(pos=[0, 0.03, 0.04], scale=2.2, tu=0.6, den=2.3)]])),
     cham=[[0.6, 3.6, 0.5]], may=[cam('km', bo='nguc', goc=-35, xa=1.4, fov=34)], hk=KHO)
KHI_DEN = lambda tu=0.6: dict(loai='phun-khi', nv='dh', den_vi=GV, tu=tu, den=tu + 3.4, mau=[0.1, 0.08, 0.12], day=0.02, xoan=0.4)
shot('s07', dai=5.0, **TRAN, hu=KINH(GV, 0.9, -3) + [KHI_DEN()], nv=dict(dh=DHd(dung(DH_V, 90, 'sau'), bieucam_co=dict(angry=0.6)), km=KMd(dung(KM_V, -90, 'sau'), tt(KM_V, -90, t0=0.2, handR=[-0.3, 1.5, 0.5], fingR='palm'))), cham=[[0.6, 4.0, 0.5]],
     may=[dict(t=0, vi=[-3, 1.8, 4.4], nhin=[-0.3, 1.8, 1], fov=52)], hk=KHO, thoai=[noi('km', 'km', 0.2, 'Đằng đạo hữu đừng kinh — gương cổ của lão phu cần hút khí nguyền rủa giữa ngươi và người ấy.')])
TRACH_KINH = [dict(loai='loe-diem', vi=[GV[0] + (i - 2) * 0.2, GV[1] - 0.25 + (i % 2) * 0.15, GV[2] + 0.05], tu=1.0 + i * 0.3, mau='vang2', co=0.05) for i in range(5)]
shot('s08', dai=5.0, **TRAN, hu=KINH(GV, 0.9, -3) + TRACH_KINH, nv={}, may=[dict(t=0, vi=[GV[0] + 0.3, GV[1], GV[2] + 2.2], nhin=GV, fov=40, den=dict(fov=34))], hk=KHO)
shot('s09', dai=3.6, **TRAN, nv=dict(dh=DHd(dung(DH_V, 90, 'sau'), dung(DH_V, 180, 'sau', t0=1.4, tu_huong=90, xoay=0.4), khong_chop=True, bieucam_co=dict(angry=0.9), nhin=[[1.6, 'nv:km']]), km=KMd()), may=[cam('dh', goc=-25, xa=0.75, fov=28)], hk=KHO)
KL = [GV[0], 1.8, GV[2] - 0.6]
shot('s10', dai=5.0, **TRAN, hu=KINH(KL, 1.9, 0.8, den=4.4), nv=dict(km=KMd(dung(KM_V, -90, 'sau'), di(KM_V, [KL[0], KL[2]], 1.8, 2.8), dict(hd='dung', vi=[200, 200], huong=0, t0=2.8)), dh=DHd(dung(DH_V, 90, 'sau'), di(DH_V, [KL[0], KL[2]], 2.6, 3.6), dict(hd='dung', vi=[200, 200], huong=0, t0=3.6))),
     cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-2.8, 1.7, 5.6], nhin=[0, 1.6, 0.6], fov=54)], hk=KHO)
# ĐOẠN C — VƯƠNG GIA (trưa nóng như lò lửa)
shot('s11', dai=6.0, boicanh='cho-huyen', gio='sang', bc={}, nv={}, may=[dict(t=0, vi=[0, 14, 22], nhin=[0, 1, 0], fov=58, den=dict(vi=[0, 9, 16]))], hk=NONG,
     thoai=[dan(0.3, 'Cách đó trăm dặm có một trấn nhỏ. Vương gia — trong mười dặm tám làng là vọng tộc nhất nhì. Nghe đồn trong tộc có mấy người đã bái vào môn phái tiên nhân — ở trấn hẻo lánh này, ai ai cũng biết.')])
shot('s12', dai=5.0, boicanh='cho-huyen', gio='sang', bc={}, hu=[dict(loai='vat', ten='bao-tai', vi=[1.2, 0.2, 0.5], co=1.0), dict(loai='vat', ten='tuong-go', vi=[0.6, 0.8, 0.3], co=3)], nv=dict(a=dict(ma='dan-lang-1', hd=[tt([0.8, 0.2], 180, spine=[0.4, 0, 0], handR=[-0.1, 0.9, 0.4], handL=[0.1, 0.9, 0.4], fingR='cam', fingL='cam')])),
     may=[dict(t=0, vi=[-2, 1.6, 4.5], nhin=[0.5, 1, 0], fov=52, den=dict(vi=[2, 1.6, 4.5]))], hk=NONG,
     thoai=[dan(0.3, 'Vương gia xuất thân thợ mộc; trong trấn có mấy xưởng, mấy cửa tiệm lớn nhỏ. Trong mắt người ngoài — Vương gia gần như là tộc lớn nhất trong vòng mấy chục dặm. Cả trấn — xa hoa nhất, là đại trạch tổ của Vương gia.')])
CONG = [0.6, 8.6]; EM = [1.4, 8.2]
VDd = lambda *hd, **k: dict(dict(ma=VD, hd=list(hd) or [dung(CONG, 180)], cam=[['quat', 'rightHand', dict(pos=[0, 0.03, 0.04])]]), **k)
EVDd = lambda *hd, **k: dict(dict(ma=EVD, hd=list(hd) or [dung(EM, -110)]), **k)
DTN = DT('sang')
shot('s13', dai=5.0, **DTN, hu=[dict(loai='khoi', vi=[0, 0.1, 9], cao=0.6, n=8, co=1.2, a=0.12, mau=[1, 0.95, 0.85])], nv=dict(vd=VDd(tt(CONG, 180, handR=[-0.38, 1.05, 0.3], fingR='cam'), tt(CONG, 180, t0=0.6, handR=[-0.3, 1.15, 0.38], fingR='cam'), tt(CONG, 180, t0=1.2, handR=[-0.38, 1.05, 0.3], fingR='cam'), bieucam_co=dict(sad=0.4, angry=0.3))),
     may=[cam('vd', goc=-25, xa=1.1, fov=30)], hk=NONG, thoai=[noi('vd', 'vd', 0.6, 'Cái trời chết tiệt — nóng không cho người ta sống.')])
shot('s14', dai=5.0, **DTN, nv=dict(em=EVDd(di([-3, 2], [EM[0], EM[1]], 0, 3.6), dung(EM, -110, t0=3.6), cam=[['bat', 'rightHand', dict(pos=[0, 0.03, 0.04])]], bieucam=[[3.6, dict(happy=0.7)]]), vd=VDd()), may=[dict(t=0, vi=[3, 2.2, 12], nhin=[0, 1.2, 5], fov=54)], hk=NONG,
     thoai=[noi('evd', 'em', 3.8, 'Anh — uống bát nước mơ chua giải nhiệt đi.')])
HAI = lambda **k: dict(dict(vd=VDd(dung(CONG, 110), nhin=[[0, 'nv:em']]), em=EVDd(nhin=[[0, 'nv:vd']])), **k)
shot('s15', dai=5.0, **DTN, nv=HAI(vd=VDd(dung(CONG, 110), tt(CONG, 110, t0=0.3, handR=[-0.05, 1.5, 0.2], fingR='cam', head=[-0.3, 0, 0]), dung(CONG, 110, t0=1.6), cam=[['bat', 'rightHand', dict(pos=[0, 0.03, 0.04])]], bieucam=[[1.6, dict(happy=0.8)]])), may=[cam('vd', goc=-30, xa=0.9, fov=30)], hk=NONG,
     thoai=[noi('vd', 'vd', 1.8, 'Các ông chủ biết hưởng thật — nước mơ chua ướp lạnh ngon quá! Em — lúc ra, không để Hạo thiếu gia thấy chứ?')])
shot('s16', dai=5.0, **DTN, nv=HAI(em=EVDd(dung(EM, -110), tt(EM, -110, t0=0.3, handR=[-0.38, 1.1, 0.32], fingR='cam'), cam=[['quat', 'rightHand', dict(pos=[0, 0.03, 0.04])]], bieucam_co=dict(happy=0.6))), may=[cam('em', goc=25, xa=0.85, fov=30)], hk=NONG,
     thoai=[noi('evd', 'em', 0.4, 'Anh yên tâm — thiếu gia không thấy em đâu, em nhân lúc thiếu gia không để ý mới chạy ra. Mà Hạo thiếu gia tốt lắm — có thấy cũng chẳng sao.')])
shot('s17', dai=6.0, **DTN, nv=HAI(vd=VDd(dung(CONG, 110), bieucam_co=dict(happy=0.6))), may=[cam('vd', goc=-25, xa=0.85, fov=30)], hk=NONG,
     thoai=[noi('vd', 'vd', 0.3, 'Đúng đấy — Hạo thiếu gia là tiên nhân mà, sao chấp nhặt bọn mình. Em à — phải thể hiện nhiều vào; mà được Hạo thiếu gia ưng nạp làm thiếp — thì anh mày coi như ngóc đầu lên được; cho anh làm cái chấp sự là anh mãn nguyện rồi.')])
shot('s18', dai=6.0, **DTN, nv=HAI(em=EVDd(bieucam=[[0, dict(happy=0.5, surprised=0.3)], [1.0, dict(angry=0.3, happy=0.4)]])), may=[cam('em', goc=-25, xa=0.8, fov=28)], hk=NONG,
     thoai=[noi('evd', 'em', 0.6, 'Anh — anh ở Vương gia lâu hơn em. Nghe nói có ba vị thiếu gia được chọn làm tiên nhân — mà em tới đây ba năm rồi, ngoài Hạo thiếu gia ra, chỉ thấy Trác thiếu gia về một lần — sao không thấy người thứ ba?')])
shot('s19', dai=5.0, **DTN, nv=HAI(vd=VDd(dung(CONG, 110), nhin=[[0, 'nv:em'], [3.6, [4, 30, 30]]], bieucam=[[0, dict(happy=0.6)], [3.6, dict(surprised=0.9)]])), may=[cam('vd', goc=20, xa=0.75, fov=28)], hk=NONG,
     thoai=[noi('vd', 'vd', 0.3, 'Chuyện này anh biết thật. Vị thiếu gia thứ ba tên là Vương Lâm — không sánh được với Hạo thiếu gia họ đâu, nghe nói là……')])
# ĐOẠN D — VƯƠNG TRÁC VỀ (đáp trước cổng; VT, VH đứng trái)
VT_V = [-1.6, 10.4]; VH_V = [-2.6, 8.8]
VTd = lambda *hd, **k: dict(dict(ma=VT, hd=list(hd) or [dung(VT_V, 120)], bieucam_co=dict(sad=0.3)), **k)
VHd = lambda *hd, **k: dict(dict(ma=VH, hd=list(hd) or [dung(VH_V, 60)]), **k)
shot('s20', dai=4.0, **DTN, hu=[dict(loai='vet-sang', a=[-40, 40, 40], b=[VT_V[0], 0.6, VT_V[1]], tu=0.4, den=1.6, mau='trang')], nv=dict(HAI(), vt=VTd(bay([[0.4, -40, 40, 40], [1.6, VT_V[0], 0, VT_V[1]]], lech=120), dung(VT_V, 120, t0=1.6))), may=[dict(t=0, vi=[4, 1.6, 14], nhin=[-1, 3, 9], fov=60)], hk=dict(NONG, va=[[1.6, 0.1]]))
shot('s21', dai=6.0, **DTN, nv=dict(vt=VTd(bieucam_co=dict(sad=0.5, blink=0.2))), may=[cam('vt', goc=-30, xa=1.0, fov=30)], hk=NONG, chu=[dict(text='Vương Trác', kieu='goc', tu=2.0, den=5.0)])
S[-1]['nv']['vt']['cam'] = [['kiem-bac', 'spine', dict(pos=[0.05, 0.2, -0.15], rot=[0, 0, 0.5])]]
VD_CUI = lambda: VDd(dung(CONG, 180, 'chap'), tt(CONG, 180, t0=0.2, spine=[0.45, 0, 0], handR=[-0.05, 1.0, 0.3], handL=[0.05, 1.0, 0.3], fingR='om', fingL='om'), bieucam_co=dict(surprised=0.8), cam=[])
EM_NAP = lambda: EVDd(di(EM, [CONG[0] + 0.4, CONG[1] - 0.6], 0.2, 0.8), dung([CONG[0] + 0.4, CONG[1] - 0.6], 180, t0=0.8), bieucam_co=dict(surprised=0.8, sad=0.4))
shot('s22', dai=3.0, **DTN, nv=dict(vd=VD_CUI(), em=EM_NAP(), vt=VTd()), may=[cam('vd', bo='nguc', goc=-40, xa=1.5, fov=34)], hk=NONG, thoai=[noi('vd', 'vd', 0.2, 'Trác… Trác thiếu gia!')])
BA = lambda **k: dict(dict(vd=VDd(dung(CONG, 180), cam=[]), em=EVDd(dung([CONG[0] + 0.4, CONG[1] - 0.6], 180)), vt=VTd(nhin=[[0, 'nv:vd']])), **k)
shot('s23', dai=4.0, **DTN, nv=BA(vd=VDd(dung(CONG, 180), bieucam=[[1.6, dict(happy=0.8, surprised=0.4)]], cam=[])), may=[cam('vt', goc=-30, xa=0.9, fov=30)], hk=NONG, thoai=[noi('vt24', 'vt', 0.3, 'Ngươi tên là Vương Đào phải không?'), noi('vd', 'vd', None, 'Trác thiếu gia — tiểu nhân chính là Vương Đào!')])
shot('s24', dai=4.0, **DTN, nv=BA(), may=[cam('vt', goc=-25, xa=0.75, fov=28)], hk=NONG, thoai=[noi('vt24', 'vt', 0.6, 'Vương Đào — chuyện về Vương Lâm, ai nói với ngươi? Nói thế nào?')])
shot('s25', dai=5.0, **DTN, nv=BA(vd=VDd(dung(CONG, 180), bieucam_co=dict(surprised=0.5, sad=0.3), cam=[])), may=[cam('vd', goc=25, xa=0.8, fov=28)], hk=NONG,
     thoai=[noi('vd', 'vd', 0.3, 'Là… là quản gia họ nói ạ — nói Lâm thiếu gia chắc là không còn mặt mũi về; còn nói năm xưa cậu ta là đồ phế vật, dám tranh tư cách tu tiên với ngài.')])
shot('s26', dai=7.6, **DTN, nv=BA(vt=VTd(nhin=[[0, [-6, 2, 16]]], khong_chop=True, bieucam_co=dict(sad=0.8, blink=0.3))), may=[cam('vt', goc=-20, xa=0.7, fov=26)], hk=NONG, am=TANG,
     thoai=[noi('vt24', 'vt', 0.8, 'Phế vật…… e rằng so với y — ta mới là phế vật.', to=0.8), noi('vt24', 'vt', None, 'Y có dũng khí rời khỏi môn phái… điểm này — ta không có……', to=0.8)])
VH_RA = [-2.0, 6.4]
shot('s27', dai=5.0, **DTN, nv=dict(BA(), vh=VHd(di([-2, 3], VH_RA, 0, 2.4), dung(VH_RA, 10, t0=2.4), nhin=[[2.4, 'nv:vt']], bieucam_co=dict(sad=0.4))), may=[dict(t=0, vi=[0.5, 1.6, 12.5], nhin=[-1.8, 1.4, 7.5], fov=48)], hk=NONG, chu=[dict(text='Vương Hạo', kieu='goc', tu=2.6, den=4.6)],
     thoai=[noi('vhtt', 'vh', 2.6, 'Vương Trác — lâu không gặp.')])
VH2 = [-2.2, 8.4]
HAIVT = lambda **k: dict(dict(BA(vt=VTd(dung(VT_V, -150), nhin=[[0, 'nv:vh']])), vh=VHd(dung(VH2, 30), nhin=[[0, 'nv:vt']], bieucam_co=dict(sad=0.4))), **k)
shot('s28', dai=4.0, **DTN, nv=HAIVT(), may=[dict(t=0, vi=[-4.4, 1.6, 10.4], nhin=[-1.9, 1.4, 9.4], fov=44)], hk=NONG, thoai=[noi('vt24', 'vt', 0.3, 'Vương Hạo — chúng ta ba năm không gặp rồi nhỉ. Ngươi thay đổi nhiều quá.')])
shot('s29', dai=3.6, **DTN, nv=HAIVT(), may=[cam('vh', goc=-30, xa=0.8, fov=28)], hk=NONG, thoai=[noi('vhtt', 'vh', 0.3, 'Có tin tức gì của Vương Lâm không?'), noi('vt24', 'vt', None, 'Từ khi y rời Hằng Nhạc Phái — không có tin gì nữa.')])
shot('s30', dai=5.0, **DTN, nv=HAIVT(), may=[cam('vt', goc=25, xa=0.85, fov=30)], hk=NONG,
     thoai=[noi('vhtt', 'vh', 0.3, 'Giờ ngươi tu vi gì? Ở Huyền Đạo Tông — với tư chất của ngươi, chắc được không ít trưởng bối để mắt?'), noi('vt24', 'vt', None, 'Một lời khó nói hết. Giờ ta Ngưng Khí tầng mười một — mà đó còn là năm ngoái may thắng tỉ thí, được vào hậu sơn mới đột phá được.')])
shot('s30a', dai=6.0, **DTN, nv=HAIVT(vh=VHd(dung(VH2, 30), nhin=[[0, 'nv:vt']], bieucam=[[2.6, dict(happy=0.3, sad=0.6)]])), may=[dict(t=0, vi=[-4.6, 1.6, 9.6], nhin=[-1.9, 1.4, 9.4], fov=46)], hk=NONG,
     thoai=[noi('vt24', 'vt', 0.3, 'Không biết giờ y mạnh tới đâu…… chắc cũng phải tới tầng mười lăm rồi.'), noi('vhtt', 'vh', None, 'Ta giờ mới tầng bảy. Không ngờ mới vài năm — đã cách xa nhau đến thế.')])
shot('s30b', dai=4.0, **DTN, nv=HAIVT(vd=VDd(dung(CONG, 180), nhin=[[0, 'nv:vt'], [1.6, 'nv:vh']], bieucam_co=dict(surprised=0.6), cam=[])), may=[cam('vd', goc=-25, xa=0.75, fov=28)], hk=NONG, thoai=[noi('vd', 'vd', 0.6, 'Lâm thiếu gia…… hoá ra chẳng giống lời quản gia chút nào.', nghi=True)])
# ĐOẠN E — GƯƠNG GIÁNG
GT = [4, 6, 12]
DH_T, KM_T = [2.2, 10.8], [3.4, 11.6]
shot('s31', dai=5.0, **DTN, hu=KINH(GT, 2.2, 0.4), nv=dict(HAIVT(), dh=DHd(dict(hd='dung', vi=[200, 200], huong=0), bay([[1.6, GT[0], GT[1] - 2, GT[2]], [3.2, DH_T[0], 0, DH_T[1]]], t0=1.6), dung(DH_T, -100, 'sau', t0=3.2)), km=KMd(dict(hd='dung', vi=[200, 200], huong=0), bay([[1.8, GT[0] + 0.5, GT[1] - 2, GT[2]], [3.4, KM_T[0], 0, KM_T[1]]], t0=1.8), dung(KM_T, -100, 'sau', t0=3.4))),
     cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-5, 1.4, 14], nhin=[2.5, 4, 10], fov=60)], hk=dict(TOI, rung=[[0.4, 0.4]]), am=dict(sfx=[['huyen-ao', 0.4, 0.5, 4]], nhac='im'))
TG = lambda **k: dict(dict(HAIVT(), dh=DHd(dung(DH_T, -100, 'sau')), km=KMd(dung(KM_T, -100, 'sau'))), **k)
shot('s32', dai=4.0, **DTN, nv=TG(vt=VTd(dung(VT_V, 60, 'chap'), tt(VT_V, 60, t0=0.3, spine=[0.3, 0, 0], handR=[-0.05, 1.2, 0.3], handL=[0.05, 1.2, 0.3], fingR='om', fingL='om'), bieucam_co=dict(surprised=0.5, sad=0.4)), vh=VHd(dung(VH2, 60), bieucam_co=dict(surprised=0.6))), may=[cam('vt', bo='nguc', goc=-40, xa=1.5, fov=34)], hk=TOI,
     thoai=[noi('vt24', 'vt', 0.6, 'Vãn bối Vương Trác của Huyền Đạo Tông — bái kiến hai vị tiền bối.')])
NGc = [['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03])]]
shot('s33', dai=5.0, **DTN, hu=[dict(loai='vat-bay', ten='ngoc-gian', duong=[[1.6, VT_V[0] + 0.3, 1.3, VT_V[1]], [2.2, KM_T[0] - 0.3, 1.3, KM_T[1]]], co=1.0, den=2.3)], nv=TG(km=KMd(dung(KM_T, -100, 'sau'), tt(KM_T, -100, t0=2.2, handR=[-0.05, 1.3, 0.35], fingR='cam'), nhin=[[0, 'nv:vt'], [4.0, 'nv:vh']], cam=[['ngoc-gian', 'rightHand', dict(pos=[0, 0.03, 0.03], tu=2.2)]])),
     may=[cam('km', goc=-30, xa=0.9, fov=30)], hk=TOI, thoai=[noi('km', 'km', 0.3, 'Huyền Đạo Tông? Ngươi có bằng chứng?'), noi('km', 'km', 3.8, 'Ngươi cũng vậy?')])
shot('s34', dai=3.0, **DTN, nv=TG(vh=VHd(dung(VH2, 60), tt(VH2, 60, t0=0.6, head=[0.3, 0, 0]), dung(VH2, 60, t0=1.0), khong_chop=True, bieucam_co=dict(surprised=0.5, sad=0.4))), may=[cam('vh', goc=-25, xa=0.75, fov=28)], hk=TOI)
TIM = lambda tu: [dict(loai='loe-diem', vi=[CONG[0] + 0.2, 1.2, CONG[1] - 0.2], tu=tu, mau='tim', co=0.6)]
shot('s35', dai=4.0, **DTN, hu=TIM(1.4), nv=TG(dh=DHd(dung(DH_T, -100, 'sau'), tt(DH_T, -100, t0=1.0, handR=[-0.6, 1.3, 0.2], fingR='palm'), bieucam_co=dict(angry=0.7))), cham=[[0.6, 2.6, 0.5]], may=[cam('dh', goc=-25, xa=0.75, fov=28)], hk=dict(TOI, va=[[1.4, 0.15]]), am=dict(sfx=[['no', 1.4, 0.5]]))
VANG = dict(vd=dict(ma=VD, hd=[dict(hd='dung', vi=[200, 200], huong=0)]), em=dict(ma=EVD, hd=[dict(hd='dung', vi=[200, 200], huong=0)]))
shot('s36', dai=3.0, **DTN, hu=[dict(loai='loe-diem', vi=[VT_V[0] + 0.2, 1.7, VT_V[1] - 0.3], tu=0.3, mau='do', co=0.2)], nv=TG(vt=VTd(dung(VT_V, 60), khong_chop=True, mau=[0.85, 0.82, 0.82], bieucam_co=dict(surprised=1, sad=0.7)), **VANG), may=[cam('vt', goc=-20, xa=0.65, fov=26)], hk=TOI)
CO_V = [DH_T[0] + 0.4, DH_T[1] - 0.5]
CO_DH = lambda: CO([CO_V[0], 0, CO_V[1]])
BAT = dict(loai='vat', ten='bat', vi=[CONG[0] + 0.3, 0.05, CONG[1] - 0.2], rot=[1.4, 0, 0.5], co=1.0)
shot('s37', dai=5.0, **DTN, hu=[BAT, HON([CONG[0], 1.0, CONG[1]], [CO_V[0], 2.2, CO_V[1]], 0.4), HON([CONG[0] + 0.4, 1.0, CONG[1] - 0.6], [CO_V[0], 2.2, CO_V[1]], 0.6), dict(loai='vat-bay', ten='ngoc-phu', duong=[[0, 0, 0, 0]], co=0.01, den=0), CO_DH()],
     nv=TG(dh=DHd(dung(DH_T, -100, 'sau'), tt(DH_T, -100, t0=0.6, handR=[-0.3, 1.6, 0.4], fingR='cam')), **VANG), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[DH_T[0] - 2.2, 2.0, DH_T[1] + 2.0], nhin=[CO_V[0], 1.8, CO_V[1]], fov=44)], hk=TOI, chu=[dict(text='Hồn kỳ', kieu='goc', tu=2.2, den=4.6)])
S[-1]['hu'] = [h for h in S[-1]['hu'] if h.get('ten') != 'ngoc-phu']
shot('s38', dai=4.0, **DTN, hu=[BAT, CO_DH()], nv=TG(dh=DHd(dung(DH_T, -100, 'sau'), di(DH_T, [0.2, 6.4], 1.4, 4.0), khong_chop=True, bieucam_co=dict(angry=1)), **VANG), may=[cam('dh', goc=-30, xa=0.75, fov=26)], hk=TOI, am=TANG, thoai=[noi('dhn', 'dh', 0.3, 'Hôm nay nơi này — gà chó không tha!', to=1.15)])
# ĐOẠN F — VL ĐAU (Quyết Minh cốc, chạy trái → phải)
QM = dict(boicanh='man-hoang', gio='sang-suong', bc={}, dienanh=dict(preset='may-xam'))
VLd = lambda *hd, **k: dict(dict(ma=VLA, hd=list(hd), cam=CHAU_CO), **k)
TD3 = lambda t0=0: {f't{i}': dict(ma=m, hd=[bay([[t0, -14 - i * 1.2, 1.2, i * 0.8], [t0 + 4, 4 - i * 1.2, 1.2, i * 0.8]], lech=90)], bieucam_co=dict(angry=0.7)) for i, m in enumerate(['trung-nien-mat-vang', 'su-huynh-thien-dao', 'su-ty-thien-dao'])}
shot('s39', dai=4.0, **QM, nv=dict(dict(vl=VLd(bay([[0, -6, 1.2, 0], [4, 10, 1.2, 0]], lech=90))), **TD3()), may=[dict(t=0, vi=[-6, 2, 6], nhin=dict(nv='vl', bo='nguc'), fov=56, den=dict(vi=[8, 2, 6]))], am=TANG)
shot('s40', dai=5.0, **QM, hu=[dict(loai='loe-diem', vi=[0, 1.45, 0.15], tu=0.6, mau='do', co=0.08)], nv=dict(vl=VLd(bay([[0, 0, 1.2, 0], [5, 0, 1.2, 0]], lech=90), tt([0, 0], 90, t0=0.6, cao=1.2, handR=[0.02, 1.35, 0.2], fingR='palm', spine=[0.25, 0, 0]), khong_chop=True, bieucam=[[0.6, dict(aa=0.6, sad=0.8, surprised=0.5)]])),
     cham=[[0.4, 3.6, 0.5]], may=[cam(bo='nguc', goc=-30, xa=1.1, fov=30)], hk=dict(va=[[0.6, 0.12]]), am=TANG,
     thoai=[dan(1.6, 'Cơn đau ấy không phải vết thương thân thể — mà là cơn đau của linh hồn, đến từ nơi hư vô mờ mịt.')])
# ĐOẠN G — TÀN SÁT (dựng tiết chế)
shot('s41', dai=5.0, **QM, hu=[dict(loai='phi-kiem-la', duong=[[0, 0, 1.1, 0], [5, 0, 1.1, 0]], mau=[[0, 'luc']], co=0.9)], nv=dict(dict(vl=VLd(bay([[0, -4, 1.2, 0], [5, 8, 1.6, -2]], lech=90), khong_chop=True, mau=[0.9, 0.86, 0.86], bieucam_co=dict(sad=0.8, angry=0.7))), **TD3(0.4)), may=[cam(goc=-40, xa=0.9, fov=30)], am=TANG)
shot('s42', dai=5.0, **DTN, hu=[BAT, CO_DH()], nv=dict(TG(dh=dict(ma=DHN, hd=[dict(hd='dung', vi=[200, 200], huong=0)]), vt=VTd(dung(VT_V, 60), khong_chop=True, bieucam_co=dict(surprised=0.8, sad=0.9)), vh=VHd(dung(VH2, 60), khong_chop=True, bieucam_co=dict(surprised=0.8, sad=0.9))), **VANG), may=[dict(t=0, vi=[CONG[0] + 0.8, 0.5, CONG[1] - 0.8], nhin=[CONG[0] + 0.3, 0.1, CONG[1] - 0.2], fov=44, den=dict(vi=[-0.6, 1.5, 7.6], nhin=[-1.8, 1.5, 9.2]))], hk=TOI, am=TANG,
     thoai=[dan(1.8, 'Sợ hãi — bất lực — là ý nghĩ duy nhất còn lại trong lòng hai người.')])
shot('s43', dai=3.0, **DTN, nv=dict(km=KMd(dung(KM_T, -100, 'sau'), dung(KM_T, 60, 'sau', t0=1.0, tu_huong=-100, xoay=0.5), bieucam_co=dict(sad=0.6))), may=[cam('km', goc=-25, xa=0.75, fov=28)], hk=TOI, am=TANG)
VONG_TIM = lambda tu=0: dict(loai='man-sang', vi=[0, 0, -1], r=14, tu=tu, mau=0x9060c0)
DH_S = [0.2, 4.2]
DHs = lambda *hd, **k: DHd(*(hd or [dung(DH_S, -60, 'sau')]), **k)
shot('s44', dai=4.6, **DTN, hu=[VONG_TIM(1.2), dict(loai='va-cham', vi=[DH_S[0], 1.3, DH_S[1]], tu=1.2, co=1.0, mau='tim')], nv=dict(dh=DHs(di([0.2, 6.4], DH_S, 0, 1.0), tt(DH_S, -60, t0=1.0, handR=[-0.1, 1.3, 0.4], handL=[0.1, 1.3, 0.4], fingR='palm', fingL='palm'), tt(DH_S, -60, t0=1.4, handR=[-0.6, 1.3, 0.2], handL=[0.6, 1.3, 0.2], fingR='palm', fingL='palm'))),
     cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[10, 8, 22], nhin=[0, 2, -2], fov=58, den=dict(vi=[13, 10, 28]))], hk=TOI, am=TANG, thoai=[dan(2.6, 'Người bên trong — có cánh cũng khó bay.')])
VT_S, VH_S = [-3.4, 4.2], [-4.2, 3.4]
SAN = lambda **k: dict(dict(vt=VTd(dung(VT_S, 90), nhin=[[0, 'nv:dh']], khong_chop=True, bieucam_co=dict(sad=0.9, surprised=0.6)), vh=VHd(dung(VH_S, 90), nhin=[[0, 'nv:dh']], khong_chop=True, bieucam_co=dict(sad=0.9, surprised=0.6)), km=KMd(dung([4.4, 6.4], 60, 'sau'))), **k)
GIAN = [-7.2, -1.0]
shot('s45', dai=5.0, **DT('chieu'), hu=[VONG_TIM(-3), dict(loai='man-sang', vi=[GIAN[0], 0, GIAN[1]], r=1.6, tu=-3, mau=0x9060c0)] + [HON([GIAN[0] + 0.6, 1.6, GIAN[1]], [DH_S[0] + 0.3, 2.2, DH_S[1] - 0.6], 1.4 + i * 0.4) for i in range(5)] + [CO([DH_S[0] + 0.3, 0, DH_S[1] - 0.6])],
     nv=dict(dh=DHs(di(DH_S, [GIAN[0] + 1.2, GIAN[1]], 0, 1.0), dict(hd='dung', vi=[200, 200], huong=0, t0=1.0))), may=[dict(t=0, vi=[-3.6, 1.8, 2.8], nhin=[GIAN[0] + 0.6, 1.4, GIAN[1]], fov=50)], hk=TOI, am=dict(TANG, sfx=[['no', 1.4, 0.3], ['no', 2.0, 0.3], ['gam', 2.6, 0.2]]))
S[-1]['hu'][-1]['vi'] = [GIAN[0] + 2.2, 0, GIAN[1] + 0.8]
shot('s46', dai=4.0, **DT('chieu'), hu=[VONG_TIM(-3)], nv=SAN(dh=dict(ma=DHN, hd=[dict(hd='dung', vi=[200, 200], huong=0)]), vh=VHd(dung(VH_S, 90), tt(VH_S, 90, t0=0.6, spine=[0.2, 0, 0], handR=[-0.2, 1.1, 0.3], fingR='fist'), khong_chop=True, bieucam_co=dict(sad=1, angry=0.6))), may=[cam('vh', goc=-30, xa=0.75, fov=28)], hk=TOI, am=dict(TANG, sfx=[['gam', 0.6, 0.2], ['gam', 1.6, 0.2]]))
TROG = [(TTH, [6.0, -1.2]), (TTM, [6.6, -0.6])]
shot('s47', dai=5.0, **DT('chieu'), hu=[dict(loai='man-sang', vi=[6.3, 0, -1], r=2.0, tu=-3, mau=0x9060c0)], nv=dict(a=dict(ma='me-gia', hd=[dict(hd='quy', vi=[6.9, -1.6], huong=-90)], bieucam_co=dict(sad=1, surprised=0.5)), b=dict(ma='cha-gia', hd=[dung([5.6, -1.9], -60)], bieucam_co=dict(surprised=0.8, sad=0.8)), c=dict(ma='dan-lang-2', hd=[dung([6.4, -2.4], -30)], bieucam_co=dict(surprised=0.8))),
     may=[dict(t=0, vi=[4.2, 1.6, 0.6], nhin=[6.3, 1.2, -1.8], fov=52)], hk=dict(TOI, loc='brightness(0.6) saturate(0.5) hue-rotate(-30deg)'), am=dict(TANG, sfx=[['gam', 1.0, 0.2], ['gam', 3.0, 0.2]]),
     thoai=[dan(0.4, 'Nỗi sợ chưa biết — khiến mọi người Vương gia hoảng hốt không yên.')])
GIAN2 = [6.3, -1.0]
shot('s48', dai=4.0, **DT('chieu'), hu=[VONG_TIM(-3)], nv=dict(dh=DHs(dung(DH_S, 120, 'sau'), di(DH_S, [GIAN2[0] - 1.6, GIAN2[1] + 1.0], 1.6, 4.0), khong_chop=True, bieucam_co=dict(angry=0.8, sad=0.4))), may=[cam('dh', goc=-25, xa=0.75, fov=28)], hk=TOI, am=TANG, thoai=[noi('dhn', 'dh', 0.3, 'Lệ nhi — kẻ ấy giết con, ta giết cả tộc nó báo thù cho con.')])
shot('s49', dai=4.0, **DT('chieu'), hu=[VONG_TIM(-3)], nv=SAN(dh=DHs(dung([GIAN2[0] - 1.6, GIAN2[1] + 1.0], 120, 'sau')), vh=VHd(dung(VH_S, 90), di(VH_S, [-2.0, 3.6], 0.6, 1.4), tt([-2.0, 3.6], 90, t0=1.4, spine=[-0.1, 0, 0], handR=[-0.3, 1.4, 0.5], fingR='palm'), khong_chop=True, bieucam=[[0.6, dict(angry=1, aa=0.9)]])), may=[cam('vh', goc=-35, xa=0.9, fov=30)], hk=dict(TOI, va=[[1.2, 0.12]]), am=TANG,
     thoai=[noi('vhtt', 'vh', 1.2, 'Không——!', to=1.3)])
HAI_TAM = lambda **k: dict(dict({f'p{i}': dict(ma=m, hd=[dung(v, -60)], bieucam_co=dict(surprised=1, sad=0.8)) for i, (m, v) in enumerate(TROG)}), **k)
shot('s50', dai=4.0, **DT('chieu'), hu=[VONG_TIM(-3), dict(loai='man-sang', vi=[6.3, 0, -1], r=2.0, tu=-3, den=1.2, mau=0x9060c0), dict(loai='bui-no', vi=[6.3, 1.0, -1], tu=1.2, co=1.6, mau=[0.6, 0.55, 0.5])],
     nv=dict(HAI_TAM(), dh=DHs(dung([GIAN2[0] - 1.6, GIAN2[1] + 1.0], 120, 'sau'), dung([GIAN2[0] - 1.6, GIAN2[1] + 1.0], -120, 'sau', t0=0.4, tu_huong=120, xoay=0.3), tt([GIAN2[0] - 1.6, GIAN2[1] + 1.0], 90, t0=1.0, handR=[-0.4, 1.3, 0.5], fingR='palm'))),
     cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[2.8, 1.7, 2.8], nhin=[5.6, 1.2, -1], fov=52)], hk=dict(TOI, va=[[1.2, 0.12]]), am=TANG, thoai=[dan(2.0, 'Hai người ấy — chính là Tam thúc, Tam thẩm của Vương Lâm — cha mẹ của Vương Hạo.')])
shot('s51', dai=4.0, **DT('chieu'), hu=[VONG_TIM(-3)], nv=dict(p0=dict(ma=TTH, hd=[dung(TROG[0][1], -60), bay([[0.4, TROG[0][1][0], 0, TROG[0][1][1]], [1.4, TROG[0][1][0] - 0.6, 1.0, TROG[0][1][1] + 0.6]], t0=0.4), tt([TROG[0][1][0] - 0.6, TROG[0][1][1] + 0.6], -60, t0=1.4, cao=1.0, handR=[-0.08, 1.45, 0.12], handL=[0.08, 1.45, 0.12], fingR='om', fingL='om')], bieucam=[[0.6, dict(aa=0.9, sad=1)]])),
     may=[cam('p0', bo='nguc', goc=-30, xa=1.6, fov=34)], hk=TOI, am=TANG)
shot('s52', dai=5.0, **DT('chieu'), hu=[VONG_TIM(-3)], nv=SAN(vh=VHd(dung([-2.0, 3.6], 90), dict(hd='bi-day', vi=[-2.0, 3.6], huong=90, den=[-2.6, 3.9], bay=0.4, t0=0.8), dict(hd='quy', vi=[-2.6, 3.9], huong=90, t0=1.2), khong_chop=True, bieucam_co=dict(angry=1, sad=1)), vt=VTd(di(VT_S, [-2.9, 4.2], 0.2, 0.8), tt([-2.9, 4.2], 90, t0=0.8, spine=[0.5, 0, 0], handR=[-0.1, 0.8, 0.4], handL=[0.1, 0.8, 0.4], fingR='fist', fingL='fist'), bieucam_co=dict(sad=1, angry=0.5))),
     may=[dict(t=0, vi=[-1.0, 1.2, 5.2], nhin=[-2.7, 0.9, 4.0], fov=46)], hk=TOI, am=TANG, thoai=[noi('vt24', 'vt', 1.4, 'Vương Hạo — đừng xúc động! Đối phương là lão quái Nguyên Anh!', to=0.9)])
shot('s53', dai=3.0, **DT('chieu'), hu=[VONG_TIM(-3), dict(loai='loe-diem', vi=[GIAN2[0] - 1.2, 1.5, GIAN2[1] + 1.0], tu=1.2, mau='tim', co=0.3)], nv=dict(dh=DHs(tt([GIAN2[0] - 1.6, GIAN2[1] + 1.0], 60, handR=[-0.2, 1.4, 0.5], fingR='palm'), tt([GIAN2[0] - 1.6, GIAN2[1] + 1.0], 60, t0=1.0, handR=[-0.2, 1.4, 0.5], fingR='fist'), bieucam_co=dict(angry=0.9, happy=0.2))),
     may=[cam('dh', bo='tayP', goc=-30, xa=0.7, fov=30)], hk=dict(TOI, va=[[1.2, 0.15]]), am=dict(TANG, sfx=[['no', 1.2, 0.4]]))
QUY_VH = lambda **k: VHd(dict(hd='quy', vi=[-2.6, 3.9], huong=90), khong_chop=True, **k)
shot('s54', dai=5.0, **DT('chieu'), hu=[VONG_TIM(-3), HON([5.6, 1.6, -0.5], [DH_S[0] + 0.3, 2.2, DH_S[1] - 0.6], 0.2), dict(loai='loe-diem', vi=[-2.35, 1.2, 3.95], tu=1.8, mau='do', co=0.05)], nv=SAN(vh=QUY_VH(bieucam=[[0.8, dict(aa=1, sad=1)], [2.4, dict(sad=1, blink=0.3)]])), may=[cam('vh', goc=-30, xa=0.75, fov=28)], hk=TOI, am=TANG,
     thoai=[noi('vhtt', 'vh', 0.8, 'Không!!', to=1.3), noi('vhtt', 'vh', None, 'Vì sao……vì sao……', to=0.7)])
shot('s55', dai=3.6, **DT('chieu'), hu=[VONG_TIM(-3), dict(loai='loe-diem', vi=[GIAN2[0] - 1.2, 1.5, GIAN2[1] + 1.0], tu=1.6, mau='tim', co=0.3)], nv=dict(dh=DHs(tt([GIAN2[0] - 1.6, GIAN2[1] + 1.0], 60, handR=[-0.2, 1.4, 0.5], fingR='palm'), tt([GIAN2[0] - 1.6, GIAN2[1] + 1.0], 60, t0=1.4, handR=[-0.2, 1.4, 0.5], fingR='fist'), tt([GIAN2[0] - 1.6, GIAN2[1] + 1.0], 60, t0=2.4, handR=[-0.5, 1.2, -0.3], fingR='palm'))),
     cham=[[0.4, 3.0, 0.5]], may=[cam('dh', goc=-30, xa=0.9, fov=30)], hk=dict(TOI, va=[[1.6, 0.15]]), am=dict(TANG, sfx=[['no', 1.6, 0.4]]))
AO = [['ao-xam', 'leftHand', dict(pos=[0, 0.03, 0.08], scale=1.0)]]
shot('s56', dai=6.0, **DT('chieu'), hu=[VONG_TIM(-3)], nv=SAN(vh=VHd(dict(hd='quy', vi=[-2.6, 3.9], huong=90, p=dict(spine=[0.6, 0, 0], handL=[0.1, 0.8, 0.35], handR=[-0.1, 0.8, 0.35], fingL='om', fingR='om')), tt([-2.6, 3.9], 90, t0=3.6, spine=[-0.1, 0, 0], head=[-0.3, 0, 0]), cam=AO, khong_chop=True, bieucam=[[0, dict(sad=1, blink=0.6)], [3.6, dict(angry=1, aa=1, sad=1)]])),
     may=[dict(t=0, vi=[-1.6, 1.0, 4.9], nhin=[-2.6, 0.8, 3.9], fov=40, den=dict(fov=34))], hk=TOI, am=TANG, thoai=[noi('vhtt', 'vh', 3.8, 'Vì saoooo!!!!', to=1.35)])
TOC = [(m, [3 + (i % 5) * 0.9, 0.6 + (i // 5) * 0.9], ) for i, m in enumerate(['dan-lang-1', 'dan-lang-2', 'cha-gia', 'me-gia', 'tam-thuc-to', 'cha-vuong-trac', 'tu-thuc', 'dan-lang-1', 'dan-lang-2', 'me-gia'])]
TOCd = lambda **k: dict({f'x{i}': dict(ma=m, hd=[dung(v, -110)], bieucam_co=dict(sad=0.9, surprised=0.6)) for i, (m, v) in enumerate(TOC)}, **k)
TRO = [dict(loai='bui-no', vi=[x, 1.5, z], tu=1.0 + i * 0.1, co=3) for i, (x, z) in enumerate([(0, -9), (-7, -2), (7, -2), (-7, 3), (7, 3)])] + [dict(loai='khoi', vi=[0, 0.2, 0], cao=0.8, n=20, co=2.2, a=0.45, mau=[0.55, 0.52, 0.5], tu=1.8)]
shot('s57', dai=5.0, **DT('chieu'), hu=[VONG_TIM(-3)] + TRO, nv=dict(TOCd(), dh=DHs(tt(DH_S, -60, t0=0.6, handR=[-0.7, 1.4, 0.0], fingR='palm'))), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-8, 6, 16], nhin=[2, 1, 0], fov=60, den=dict(vi=[-10, 8, 20]))], hk=dict(TOI, rung=[[1.0, 0.6]]), am=dict(TANG, sfx=[['go-duc', 1.0, 0.6, 2]]),
     thoai=[dan(2.6, 'Ngoài người sống — những gì nằm trên đất, đều đã không còn sự sống.')])
TRO_S = [dict(loai='khoi', vi=[0, 0.2, 0], cao=0.6, n=18, co=2.2, a=0.4, mau=[0.55, 0.52, 0.5])] + [dict(loai='khoi', vi=[x, 0.1, z], cao=0.4, n=8, co=1.6, a=0.3, mau=[0.45, 0.43, 0.42]) for x, z in [(-6, -4), (6, -5), (-5, 5), (5, 5)]]
DTR = lambda **bc: dict(boicanh='phe-tich', gio='chieu', bc=dict(dict(han=0), **bc), dienanh=dict(preset='may-xam'))  # sau s57: đại trạch đã hoá tro — nền tro bụi, không còn nhà
SAN2 = lambda **k: dict(dict(SAN(vh=QUY_VH(bieucam_co=dict(sad=1, blink=0.4)), dh=DHs()), **TOCd()), **k)
shot('s58', dai=4.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S + [HON([3 + 4 * 0.9, 1.6, 0.6], [DH_S[0] + 0.3, 2.2, DH_S[1] - 0.6], 0.8)], nv=SAN2(x4=dict(ma=TTT, hd=[dung(TOC[4][1], -110), bay([[0.2, TOC[4][1][0], 0, TOC[4][1][1]], [0.8, TOC[4][1][0] - 0.3, 0.6, TOC[4][1][1]]], t0=0.2), dict(hd='dung', vi=[200, 200], huong=0, t0=1.6)], bieucam=[[0.2, dict(aa=0.9, sad=1)]])),
     cham=[[0.4, 3.0, 0.5]], may=[dict(t=0, vi=[1.2, 1.6, 4.4], nhin=[5.2, 1.3, 0.6], fov=50)], hk=TOI, am=dict(TANG, sfx=[['gam', 0.4, 0.3], ['gam', 0.8, 0.3]]))
shot('s59', dai=5.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S + [dict(loai='loe-diem', vi=[-2.75, 0.85, 4.05], tu=1.4, mau='do', co=0.03)], nv=SAN2(vt=VTd(tt([-2.9, 4.2], 90, spine=[0.5, 0, 0], handR=[-0.1, 0.8, 0.4], handL=[0.1, 0.8, 0.4], fingR='fist', fingL='fist'), tt([-2.9, 4.2], 90, t0=2.0, spine=[0.55, 0, 0], head=[0.4, 0, 0]), khong_chop=True, bieucam_co=dict(sad=1, angry=0.6, blink=0.3))),
     may=[cam('vt', goc=-35, xa=0.75, fov=28)], hk=TOI, am=TANG)
# ĐOẠN H — TỨ THÚC
TU = TOC[6][1]
shot('s60', dai=8.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S, nv=SAN2(x6=dict(ma=TTU, hd=[dung(TU, -110), di(TU, [TU[0] - 0.6, TU[1] + 0.3], 2.0, 2.8), dung([TU[0] - 0.6, TU[1] + 0.3], -110, t0=2.8)], bieucam=[[0, dict(sad=0.8, happy=0.4)], [2.8, dict(angry=0.9)]], nhin=[[2.8, 'nv:dh']])), may=[cam('x6', goc=-30, xa=0.85, fov=30)], hk=TOI, am=TANG,
     thoai=[dan(0.3, 'Ông một thân một mình — vợ bệnh mất một năm trước, con trai nhiều năm trước gửi tới môn phái giang hồ rèn luyện. Giờ — ông liều rồi.'), noi('ttu', 'x6', None, 'Thượng tiên — Vương gia ta rốt cuộc đắc tội ngài ở đâu? Phàm nhân chúng ta trong mắt các ngài như sâu kiến — nhưng dù là sâu kiến — ngài cũng phải cho chúng ta hiểu rõ: tất cả chuyện này rốt cuộc là vì sao!', to=1.1)])
TU2 = [TU[0] - 0.6, TU[1] + 0.3]
TUd = lambda **k: dict(dict(ma=TTU, hd=[dung(TU2, -110)], nhin=[[0, 'nv:dh']], bieucam_co=dict(angry=0.7, sad=0.5)), **k)
shot('s61', dai=3.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S, nv=SAN2(x6=TUd(), km=KMd(dung([4.4, 6.4], -140, 'sau'), nhin=[[0, 'nv:x6']], bieucam=[[0.4, dict(surprised=0.4)]])), may=[cam('km', goc=-25, xa=0.75, fov=28)], hk=TOI, am=TANG)
SONG3 = [dict(loai='bui-no', vi=[3 + (i % 5) * 0.9, 0.6, 1.5 + (i // 5) * 0.9], tu=1.6 + i * 0.15, co=1.2) for i in range(5)] + [HON([4.5, 1.4, 2.0], [DH_S[0] + 0.3, 2.2, DH_S[1] - 0.6], 1.8)]
shot('s62', dai=6.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S + SONG3, nv=SAN2(x6=TUd(), dh=DHs(dung(DH_S, -60, 'sau'), tt(DH_S, -60, t0=1.0, handR=[-0.2, 1.4, 0.5], fingR='chi'), tt(DH_S, -60, t0=1.4, handR=[-0.3, 1.4, 0.5], fingR='chi'), tt(DH_S, -60, t0=4.0, handR=[-0.4, 1.0, 0.4], fingR='palm'), nhin=[[0, 'nv:x6']], khong_chop=True, bieucam_co=dict(angry=1))),
     cham=[[0.4, 3.0, 0.5]], may=[cam('dh', goc=-30, xa=0.8, fov=28)], hk=dict(TOI, va=[[1.6, 0.08], [1.9, 0.08], [2.2, 0.08], [4.2, 0.15]], rung=[[4.2, 0.6]]), am=TANG,
     thoai=[noi('dhn', 'dh', 0.2, 'Vì sao?'), noi('dhn', 'dh', None, 'Vương gia các ngươi sinh ra một nhân vật đấy — dám giết huyền tôn của ta — ta diệt cả tộc nó!', to=1.15)])
shot('s63', dai=5.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S, nv=SAN2(vh=VHd(dict(hd='quy', vi=[-2.6, 3.9], huong=90), dung([-2.6, 3.9], 90, t0=0.4), di([-2.6, 3.9], [-1.6, 3.6], 0.6, 1.0), dict(hd='bi-day', vi=[-1.6, 3.6], huong=90, den=[-2.2, 3.9], bay=0.4, t0=1.2), dict(hd='quy', vi=[-2.2, 3.9], huong=90, t0=1.6), khong_chop=True, bieucam_co=dict(angry=1, sad=1)),
     vt=VTd(di([-2.9, 4.2], [-2.0, 3.9], 0.8, 1.2), tt([-2.0, 3.9], 90, t0=1.2, spine=[0.5, 0, 0], handR=[-0.1, 0.8, 0.4], handL=[0.1, 0.8, 0.4], fingR='fist', fingL='fist'), khong_chop=True, bieucam_co=dict(sad=1))), may=[dict(t=0, vi=[-0.8, 1.3, 5.6], nhin=[-2.2, 0.9, 3.9], fov=46)], hk=TOI, am=TANG,
     thoai=[noi('vt24', 'vt', 1.6, 'Vương Hạo — bất kể trước kia thế nào — giờ chúng ta phải sống! Chỉ có sống — mới báo thù được!', to=0.9)])
shot('s64', dai=5.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S, nv=SAN2(x6=TUd(bieucam=[[0, dict(sad=0.8, happy=0.4)], [3.4, dict(surprised=0.8)]])), may=[cam('x6', goc=25, xa=0.8, fov=28)], hk=TOI, am=TANG,
     thoai=[noi('ttu', 'x6', 0.3, 'Thượng tiên — Vương gia ta sao có người giết được huyền tôn ngài? Mấy trăm năm nay — Vương gia chỉ có ba người tu tiên……')])
CV = TOC[5][1]
shot('s65', dai=5.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S, nv=SAN2(x5=dict(ma=CVT, hd=[dung(CV, -110), dict(hd='quy', vi=[CV[0] - 0.4, CV[1]], huong=-110, t0=0.6)], bieucam_co=dict(sad=0.8, surprised=0.6), nhin=[[0.6, 'nv:dh']])), may=[cam('x5', goc=-30, xa=1.0, fov=30)], hk=TOI, am=TANG,
     thoai=[noi('cvt', 'x5', 1.2, 'Thượng tiên — kẻ giết cháu ngài — có phải tên là Vương Lâm?', to=0.9)])
CVq = [CV[0] - 0.4, CV[1]]
DH_C = [CVq[0] - 1.0, CVq[1] + 0.4]
shot('s66', dai=4.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S, nv=SAN2(x5=dict(ma=CVT, hd=[dict(hd='quy', vi=CVq, huong=-110), bay([[2.0, CVq[0], 0, CVq[1]], [2.6, DH_C[0] + 0.7, 0.2, DH_C[1]]], t0=2.0), tt([DH_C[0] + 0.7, DH_C[1]], -90, t0=2.6, cao=0.2)], bieucam_co=dict(surprised=1, sad=0.8)), dh=DHs(dung(DH_S, -60, 'sau'), di(DH_S, DH_C, 0.6, 1.8), dung(DH_C, 90, 'sau', t0=1.8), khong_chop=True, bieucam_co=dict(angry=0.9, happy=0.3))),
     may=[cam('dh', goc=-30, xa=0.75, fov=28)], hk=TOI, am=TANG, thoai=[noi('dhn', 'dh', 0.3, 'Vương Lâm… hoá ra hắn tên Vương Lâm!', nghi=True), noi('dhn', 'dh', None, 'Kể ta nghe — chuyện về tên Vương Lâm này.')])
SAN3 = lambda **k: SAN2(x5=dict(ma=CVT, hd=[dung([DH_C[0] + 0.7, DH_C[1]], -90, cao=0.2)], bieucam_co=dict(sad=0.6, angry=0.5)), dh=DHs(dung(DH_C, 90, 'sau')), **k)
shot('s67', dai=6.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S, nv=SAN3(), may=[cam('x5', goc=30, xa=0.8, fov=28)], hk=dict(TOI, loc='brightness(0.6) saturate(0.4) contrast(1.2)'), am=dict(nhac='tram', nhac_to=0.6),
     thoai=[noi('cvt', 'x5', 3.4, 'Chết đi — chết hết đi. Dù không phải mày giết — Vương gia mất hết rồi — cha mẹ mày cũng chôn theo đi.', nghi=True, to=0.6)])
LOI = [dict(loai='qua-cau', vi=[DH_C[0] + 0.3, 1.3, DH_C[1]], r=0.12, mau=[0.75, 0.45, 1.0], tu=1.2, den=2.4), dict(loai='man-sang', vi=[DH_C[0], 0, DH_C[1]], r=9, tu=2.4, khu=3.6, mau=0xc0a0e0)] + [dict(loai='bui-no', vi=[3 + (i % 5) * 0.9, 0.9, 0.6 + (i // 5) * 0.9], tu=2.6 + i * 0.08, co=0.8, mau=[0.5, 0.48, 0.46]) for i in range(10) if i != 6] + [HON([4.5, 1.2, 1.2], [DH_C[0] + 0.3, 2.2, DH_C[1] - 0.6], 2.8)]
BIEN = {f'x{i}': dict(ma=m, hd=[dung(v, -110), dict(hd='dung', vi=[200, 200], huong=0, t0=2.6 + i * 0.08)], bieucam_co=dict(sad=0.9)) for i, (m, v) in enumerate(TOC) if i != 6}
shot('s68', dai=5.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S + LOI, nv=dict(SAN3(), **dict(BIEN, x5=dict(ma=CVT, hd=[dung([DH_C[0] + 0.7, DH_C[1]], -90, cao=0.2), dict(hd='dung', vi=[200, 200], huong=0, t0=2.5)]), x6=TUd(), dh=DHs(dung(DH_C, 90, 'sau'), tt(DH_C, 90, t0=0.6, handR=[-0.15, 1.3, 0.4], handL=[0.15, 1.3, 0.4], fingR='palm', fingL='palm'), tt(DH_C, 90, t0=2.2, handR=[-0.1, 1.3, 0.7], fingR='palm')))),
     cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[-6, 4, 12], nhin=[3, 1, 1], fov=58)], hk=dict(TOI, rung=[[2.4, 0.6]], va=[[2.4, 0.2]]), am=dict(TANG, sfx=[['no', 2.4, 0.6]]))
DONG = dict(SAN3(), x6=TUd(bieucam_co=dict(blink=1, sad=0.6)), x5=dict(ma=CVT, hd=[dict(hd='dung', vi=[200, 200], huong=0)]))
for i, (m, v) in enumerate(TOC):
    if i not in (6,): DONG[f'x{i}'] = dict(ma=m, hd=[dict(hd='dung', vi=[200, 200], huong=0)])
shot('s69', dai=4.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S + [dict(loai='man-sang', vi=[DH_C[0], 0, DH_C[1]], r=9, tu=-3, khu=0.8, mau=0xc0a0e0), dict(loai='hao-quang', nv='x6', tu=0.4, mau='trang'), dict(loai='man-sang', vi=[TU2[0], 0, TU2[1]], r=0.9, tu=0.4, mau=0xf0f0f0)], nv=DONG, may=[cam('x6', bo='nguc', goc=-30, xa=1.4, fov=32)], hk=dict(TOI, va=[[0.4, 0.1]]), am=TANG)
shot('s70', dai=5.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S + [dict(loai='man-sang', vi=[TU2[0], 0, TU2[1]], r=0.9, tu=-3, mau=0xf0f0f0)], nv=dict(DONG, dh=DHs(dung(DH_C, 90, 'sau'), dung(DH_C, 30, 'sau', t0=0.6, tu_huong=90, xoay=0.4), nhin=[[0.8, 'nv:km']], bieucam_co=dict(angry=0.8)), km=KMd(dung([4.4, 6.4], -140, 'sau'), nhin=[[0, 'nv:dh']], bieucam_co=dict(sad=0.4))), may=[dict(t=0, vi=[0.6, 1.7, 8.6], nhin=[2.2, 1.4, 4.6], fov=48)], hk=TOI, am=TANG,
     thoai=[noi('km', 'km', 1.2, 'Đằng đạo hữu — người này để lại đi. Ta có việc dùng.')])
shot('s71', dai=6.0, **DTR(), hu=[VONG_TIM(-3)] + TRO_S, nv=dict(DONG, dh=DHs(dung(DH_C, 30, 'sau'), tt(DH_C, 30, t0=0.4, handR=[-0.3, 1.4, 0.6], fingR='chi'), dung(DH_C, 30, 'sau', t0=1.4), nhin=[[0.2, 'nv:vt'], [1.6, 'nv:km']]), km=KMd(dung([4.4, 6.4], -140, 'sau'), nhin=[[0, 'nv:dh']], bieucam=[[2.0, dict(happy=0.3, sad=0.3)]])), may=[cam('km', goc=25, xa=0.85, fov=30)], hk=TOI, am=TANG,
     thoai=[noi('dhn', 'dh', 0.3, 'Hai đứa này — ngươi không nhúng tay chứ?'), noi('km', 'km', None, 'Đằng đạo hữu — cần gì biết rồi còn hỏi. Ngươi mà giết chúng trước mặt ta — lúc ấy ta sẽ không quản. Nhưng Phác Nam Tử tiền bối của Huyền Đạo Tông mà hỏi tới — ta tất nhiên nói thật.')])
PHE = [dict(loai='bui-no', vi=[x, 0.5, z], tu=0.8 + i * 0.1, co=3, mau=[0.5, 0.48, 0.45]) for i, (x, z) in enumerate([(-6, -6), (6, -6), (0, -9), (-7, 4), (7, 4), (0, 7.5)])]
shot('s72', dai=5.0, **DTR(), hu=[VONG_TIM(-3, )] + TRO_S + PHE, nv=dict(DONG, dh=DHs(dung(DH_C, 30, 'sau'), tt(DH_C, 30, t0=0.6, footR=[-0.1, 0.35, 0.2]), bay([[1.6, DH_C[0], 0, DH_C[1]], [3.6, -30, 40, -40]], t0=1.6, lech=-130))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[-9, 5, 16], nhin=[0, 2, 0], fov=62)], hk=dict(TOI, rung=[[0.8, 1.0]], va=[[0.8, 0.2]]), am=dict(TANG, sfx=[['go-duc', 0.8, 0.8, 2.4]]))
# ĐOẠN I — SAU (phế tích)
PTICH = dict(boicanh='phe-tich', gio='chang-vang', bc=dict(han=0.2))
VTs = [0, 2]
shot('s73', dai=6.0, **PTICH, hu=[dict(loai='khoi', vi=[0, 0.2, 0], cao=0.8, n=16, co=2, a=0.3, mau=[0.5, 0.48, 0.45])], nv=dict(vt=VTd(dung(VTs, 180), dict(hd='quy', vi=VTs, huong=180, t0=1.6, lay=2.2), khong_chop=True, bieucam_co=dict(sad=1, angry=0.8))), may=[cam('vt', goc=-30, xa=1.2, fov=32)], am=TANG)
S[-1]['hu'].append(dict(loai='loe-diem', vi=[0, 0.4, 1.55], tu=3.0, mau='do', co=0.03))
shot('s74', dai=3.6, **PTICH, nv=dict(vh=VHd(dict(hd='quy', vi=[1.2, 2.2], huong=180), dict(hd='nga', vi=[1.2, 2.2], huong=180, t0=1.8), bieucam=[[0.6, dict(happy=0.3, sad=1)], [1.8, dict(blink=1)]])), may=[cam('vh', goc=25, xa=0.9, fov=30)], am=TANG)
shot('s75', dai=5.0, **PTICH, nv=dict(vt=VTd(dung([0.6, 2.2], 90), bay([[1.6, 0.6, 0, 2.2], [5, 20, 14, 30]], t0=1.6), bieucam_co=dict(sad=0.8, angry=0.5)), vh=VHd(dict(hd='nga', vi=[1.2, 2.2], huong=180, day=99), bay([[1.6, 1.2, 0.2, 2.2], [5, 20.4, 14.2, 30]], t0=1.6))), may=[dict(t=0, vi=[-3, 1.6, 6], nhin=[1, 2, 2], fov=56, den=dict(nhin=[6, 6, 10]))], am=TANG,
     thoai=[dan(1.8, 'Những va vấp, hiềm khích ngày xưa — theo sự diệt vong của Vương gia — quét sạch.')])
shot('s76', dai=6.0, **PTICH, hu=[dict(loai='loe-diem', vi=[2.6, 1.2, 0.6], tu=4.8, mau='trang', co=0.6)], nv=dict(km=KMd(dung([2.2, 0.6], 200, 'sau'), dict(hd='dung', vi=[200, 200], huong=0, t0=4.8), bieucam_co=dict(sad=0.6, blink=0.4)), x6=dict(ma=TTU, hd=[dung([3.0, 0.6], 200), dict(hd='dung', vi=[200, 200], huong=0, t0=4.8)], bieucam_co=dict(sad=0.9))),
     may=[cam('km', goc=-25, xa=0.75, fov=28)], am=TANG, thoai=[noi('km', 'km', 0.3, 'Tạo nghiệt thật… Chuyện này ta làm — không biết là đúng hay sai… Nhưng hán tử trung niên này gan dạ bất phàm — cứu được một người, thì cứu một người.', nghi=True)])
# ĐOẠN K — LÀNG (chạng vạng đỏ tím, gió âm; không lộ cha mẹ VL)
LANG = dict(boicanh='nha-vuong', gio='chang-vang', bc={})
AM = dict(loc='hue-rotate(-25deg) saturate(0.8) brightness(0.8) contrast(1.1)')
CO_TROI = lambda vi: [dict(loai='co-phuon', vi=vi, mau=0x141216, cao=3.2, huong=90), dict(loai='hat-linh', tam=[vi[0], vi[1] + 2.6, vi[2]], r=1.2, cao=1.6, n=60, mau='vang'), dict(loai='khoi', vi=[vi[0], vi[1] + 2.4, vi[2]], cao=1.4, n=12, co=0.5, a=0.35, mau=[0.2, 0.18, 0.22])]
shot('s77', dai=6.0, **LANG, hu=CO_TROI([-4, 16, -6]), nv=dict(dh=DHd(bay([[0, -30, 20, -30], [6, -4, 16, -6]], lech=45))), may=[dict(t=0, vi=[6, 2, 12], nhin=[-4, 14, -6], fov=58)], hk=AM, am=dict(TANG, sfx=[['gio-manh', 0.2, 0.5, 5.6], ['gam', 2.0, 0.2]]),
     thoai=[dan(0.4, 'Sau lưng lão, lá cờ đen bay phần phật — trên đó hơn trăm hồn người Vương gia bị phong; gương mặt nào cũng đau đớn; tiếng rên thảm từ cờ vọng ra — gió âm từng hồi.')])
shot('s78', dai=3.6, **LANG, hu=CO_TROI([-4.4, 16, -6]), nv=dict(dh=DHd(dung([-4, -6], 90, 'sau', cao=16), khong_chop=True, bieucam_co=dict(angry=0.9, happy=0.4))), may=[cam('dh', goc=-30, xa=0.75, fov=28)], hk=AM, am=TANG)
shot('s79', dai=3.0, **LANG, nv={}, may=[dict(t=0, vi=[0, 1.8, 14], nhin=[0, 1.6, 4], fov=42)], hk=AM, am=dict(TANG, sfx=[['go', 1.8, 0.5]]))
shot('s80', dai=2.0, **LANG, nv={}, may=[dict(t=0, vi=[0, 1.8, 14], nhin=[0, 1.6, 4], fov=42)], hk=dict(loc='brightness(0)'), chu=[dict(text='một khắc sau', kieu='goc', tu=0.3, den=1.9)], am=dict(nhac='im'))
DH_L = [0, 7.2]
shot('s81', dai=5.0, **LANG, hu=CO_TROI([DH_L[0] + 0.8, 0, DH_L[1] - 0.2]) + [dict(loai='phun-khi', nv='dh', den_vi=[DH_L[0] + 0.8, 2.6, DH_L[1] - 0.2], tu=2.4, den=3.2, mau=[0.8, 0.1, 0.1], day=0.03)], nv=dict(dh=DHd(di([0, 5.6], DH_L, 0, 1.4), dung(DH_L, 160, 'sau', t0=1.4), tt(DH_L, 160, t0=1.8, handR=[-0.5, 1.4, 0.1], fingR='palm'), bieucam_co=dict(angry=0.8))), cham=[[0.6, 3.6, 0.5]],
     may=[dict(t=0, vi=[2.2, 1.6, 11], nhin=[0.3, 1.6, 7], fov=50)], hk=AM, am=dict(TANG, sfx=[['gam', 3.0, 0.5, 2], ['gio-manh', 3.0, 0.5, 2]]))
HINH = [dict(loai='loe-diem', vi=[DH_L[0] + 0.8, 2.6, DH_L[1] + 0.1], tu=1.4, mau='luc', co=0.15)]
shot('s82', dai=5.0, **LANG, hu=CO_TROI([DH_L[0] + 0.8, 0, DH_L[1] - 0.2]) + HINH, nv=dict(dh=DHd(dung(DH_L, 160, 'sau'), tt(DH_L, 160, t0=2.6, handR=[-0.3, 1.9, 0.5], fingR='chi'), bieucam_co=dict(angry=0.9, happy=0.5))), may=[dict(t=0, vi=[DH_L[0] + 0.9, 2.6, DH_L[1] + 2.2], nhin=[DH_L[0] + 0.8, 2.6, DH_L[1] - 0.2], fov=40, den=dict(fov=34))], hk=AM, am=TANG)
S.append(dict(ma='s82b', dai=2.0, **QM, nv=dict(vl=dict(ma=VLA, hd=[bay([[0, -6, 1.2, 0], [2, 0, 1.2, 0]], lech=90)], cam=CHAU_CO)), may=[dict(t=0, vi=[-4, 2, 5], nhin=dict(nv='vl', bo='nguc'), fov=50)], hk=dict(loc='sepia(0.3) hue-rotate(60deg) saturate(0.6) brightness(0.85)', fade_vao=0.2, fade_ra=0.2)))
# ĐOẠN L — HUYẾT LỆ
VLq = [4, -1]
shot('s83', dai=4.0, **QM, hu=[dict(loai='loe-diem', vi=[VLq[0] + 0.3, 1.3, VLq[1]], tu=1.4, mau='do', co=0.1)], nv=dict(vl=VLd(bay([[0, 0, 1.2, -1], [1.2, VLq[0], 0, VLq[1]]], lech=90), dict(hd='quy', vi=VLq, huong=90, t0=1.2), khong_chop=True, bieucam=[[1.0, dict(aa=0.9, sad=1)]])), cham=[[0.4, 3.0, 0.5]], may=[cam(bo='nguc', goc=-40, xa=1.4, fov=34)], hk=dict(va=[[1.2, 0.2]], rung=[[1.2, 0.5]]), am=dict(TANG, sfx=[['no', 1.2, 0.4]]))
QUY = lambda **k: VLd(dict(hd='quy', vi=VLq, huong=90), khong_chop=True, **k)
shot('s84', dai=5.0, **QM, nv=dict(vl=QUY(bieucam_co=dict(sad=1, aa=0.6, angry=0.5))), cham=[[0, 5, 0.6]], may=[cam(goc=-30, xa=0.75, fov=28)], am=TANG,
     thoai=[dan(0.3, 'Đau! Đau không thể tưởng! Đau không thể tả! Cơn đau như thuỷ triều nhấn chìm Vương Lâm. Người tu tiên — ở một số mặt, cảm giác cực kỳ nhạy bén. Khoảnh khắc ấy, lòng cậu trào lên một nỗi hoảng loạn chưa từng có.')])
shot('s85', dai=5.0, boicanh='nha-vuong', gio='chieu', bc={}, nv=dict(cha=dict(ma='cha', hd=[dung([-0.6, 1.2], 30)], bieucam_co=dict(happy=0.8)), me=dict(ma='me', hd=[dung([0.6, 1.2], -30)], bieucam_co=dict(happy=0.8))), may=[dict(t=0, vi=[0, 1.5, 4.2], nhin=[0, 1.4, 1.2], fov=40)], hk=dict(loc='sepia(0.75) brightness(1.05) blur(0.6px)', fade_vao=0.4, fade_ra=0.4), am=TANG,
     thoai=[dan(0.4, 'Trong đầu cậu — bất giác hiện lên gương mặt hiền từ của cha mẹ.')])
shot('s86', dai=4.0, **QM, nv=dict(vl=QUY(bieucam_co=dict(surprised=1, sad=1))), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-10, xa=0.4), nhin=dict(nv='vl', bo='dau', lech=[0, 0.03, 0]), fov=26)], hk=dict(loc='brightness(2.6) contrast(0.6) saturate(0.2)', fade_vao=0.6), am=dict(TANG, sfx=[['huyen-ao', 0.2, 0.6, 3.6]]),
     thoai=[dan(0.4, 'Rồi Vương Lâm nhìn thấy — một cảnh tượng cậu sẽ ghi nhớ suốt đời.')])
LE = [dict(loai='vat', ten='ngoc-gian', vi=[VLq[0] + 0.12, 1.55, VLq[1] + sx * 0.035], rot=[0, 0, 1.5708], co=0.25, mau=[0.6, 0.05, 0.05]) for sx in (-1, 1)]
shot('s87', dai=4.0, **QM, hu=LE, nv=dict(vl=QUY(bieucam=[[0.2, dict(aa=1, sad=1, angry=0.8)]])), may=[cam(goc=-15, xa=0.6, fov=26)], hk=dict(rung=[[0.2, 0.6]]), am=TANG, thoai=[noi('vl4', 'vl', 0.2, 'Không——!!!', to=1.4)])
BANG = [dict(loai='man-sang', vi=[VLq[0], 0, VLq[1]], r=10, tu=0.6, mau=0x70a8e8), dict(loai='suong-gia', nv='vl', tu=0.4)] + [dict(loai='suong', vi=[VLq[0] + math.cos(i) * (2 + i * 0.6), 0.3, VLq[1] + math.sin(i) * (2 + i * 0.6)], tu=0.6 + i * 0.3) for i in range(8)]
shot('s88', dai=5.0, **QM, hu=BANG, nv=dict(vl=QUY(mau=[0.82, 0.88, 1.0], bieucam_co=dict(sad=1, angry=0.6))), cham=[[0.6, 4.0, 0.5]], may=[dict(t=0, vi=[VLq[0] + 4, 2.6, VLq[1] + 6], nhin=[VLq[0], 0.8, VLq[1]], fov=54, den=dict(vi=[VLq[0] + 7, 4.5, VLq[1] + 11]))], hk=dict(loc='saturate(0.8) hue-rotate(-10deg)'), am=dict(TANG, sfx=[['gio', 0.6, 0.5, 4]]))
shot('s89', dai=5.0, **QM, hu=BANG[:2] + LE, nv=dict(vl=QUY(mau=[0.82, 0.88, 1.0], bieucam_co=dict(sad=0.8, relaxed=0.2, blink=0.1))), may=[dict(cam(goc=-20, xa=0.7, fov=28), den=dict(fov=24))], hk=dict(fade_ra=0.6), am=TANG, chu=[dict(text='Tập sau: Cực cảnh giáng thế', kieu='giua', tu=4.0, den=5.0)],
     thoai=[dan(0.3, 'Khoảnh khắc ấy — cảnh giới "cực" trong linh lực Vương Lâm leo thang không ngừng. Cực cảnh — vô sở bất dụng kỳ cực.')])

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-52', tieu_de='Tiên Nghịch — Tập 52: Điệu kiếp', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
