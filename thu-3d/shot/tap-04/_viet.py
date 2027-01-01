# Sinh shot Tập 4 "Thế lợi" (Chương 5–6–đầu 7) theo kich-ban/tap-04.md. Chạy: python shot/tap-04/_viet.py
# B12 'dai-trach': máy ở NAM nhìn lên BẮC. Bàn nhà VL TRÁI (-3.2, 1.6); bàn BC PHẢI (3.2, 1.6); bàn chủ trên thềm (0, -6.6, cao 0.54); bàn nữ quyến trái-sau (-4.6, -1.6); khoảng trống giữa (0, 1.6) = chỗ trường hồng đáp.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
VL, CHA, ME, CT, BC, VT, VH, TSH, TT = 'vuong-lam-15t', 'cha', 'me', 'chu-tu', 'bac-ca', 'vuong-trac', 'vuong-hao', 'truong-su-huynh', 'tam-to'
C3, C6, NT, NQ1, NQ2, NQ3 = 'tam-thuc', 'chu-sau', 'ngu-thuc', 'nu-quyen-1', 'nu-quyen-2', 'nu-quyen-3'
TIEC = dict(loai='ban-tron', vi=[[x, z] for x in (-6.5, -3.2, 3.2, 6.5) for z in (1.6, 4.6)] + [[0, 5.2]], nguoi=5)
TIEC_VANG = dict(loai='ban-tron', vi=[[x, z] for x in (-6.5, -3.2, 3.2, 6.5) for z in (1.6, 4.6)])
THEM = dict(loai='ban', vi=[0.2, 0.54, -6.45], w=3.0, d=0.9)  # bàn chủ trên thềm, các trưởng bối ngồi sau bàn NHÌN RA SÂN (về phía máy)
DLN = lambda ten: dict(loai='den-long', vi=ten)
DEN = [DLN([-4, 3.4, 0]), DLN([4, 3.4, 0]), DLN([0, 3.6, 3]), DLN([-7, 3.2, 3]), DLN([7, 3.2, 3])]
T = lambda gio='chieu': dict(boicanh='dai-trach', gio=gio)
G_CHA, G_ME, G_VL = [-3.2, 0.42, 0.8], [-4.6, 0.42, -1.0], [-2.4, 0.42, 1.6]
# ---------- A. móc câu ----------
shot('s01', dai=3.4, **T(), hu=[TIEC, THEM] + DEN, nv=dict(c6=dict(ma=C6, hd=[dict(hd='cuoi-lon', vi=[2.6, 1.0], huong=-100, tay='cam')], cam=[['chen', 'rightHand']], bieucam=[[0, dict(happy=1)]])),
     may=[dict(t=0, vi=[0.6, 1.5, 3.6], nhin=[2.6, 1.3, 1.0], fov=36)], thoai=[dict(vai='bc', nv='c6', at=0.3, text='Nhị ca! Từ nay khỏi làm thợ mộc nữa — cả nhà ai gặp chẳng gọi huynh một tiếng Nhị gia!')],
     am=dict(nen=[['dam-dong', 0.3]], sfx=[['cuoi-xa', 2.6, 0.4, 1.5]], nhac='le-hoi', nhac_to=0.45))
TSH_BAY = dict(ma=TSH, hd=[dict(hd='dung-kiem', duong=[[0, -14, 2, 0], [3.2, 14, 3, 0]], lech=80)], gio_toc=[-3, 0, 0])
shot('s02', dai=2.6, boicanh='tren-may', gio='chieu', nv=dict(tsh=TSH_BAY, vl=dict(ma=VL, theo_nv=dict(nv='tsh', lech=[0.32, 0.55, 0]), hd=[dict(hd='bi-kep', vi=[0, 0], huong=0)], khong_chop=True, bieucam_co=dict(sad=0.2), gio_toc=[-3, 0.5, 0])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-60, xa=0.9), nhin=dict(nv='vl', bo='dau'), fov=32)], thoai=[dict(vai='dan', at=0.2, text='Đi thì mang hy vọng. Về — chỉ còn tuyệt vọng.')], am=dict(sfx=[['gio-manh', 0, 0.6, 2.6]], nhac='im'))
shot('s03', dai=2.6, **T(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 4: Thế lợi', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]]))
# ---------- B. rời Hằng Nhạc ----------
B14 = dict(boicanh='bai-khao-hach', gio='chieu')
BON = dict(vl=dict(ma=VL, hd=[dung([-2.2, 0.6], 60, 'nam-tay')], bieucam_co=dict(sad=0.3)), vh=dict(ma=VH, hd=[dung([-0.9, 0.5], 80, 'khoanh')], nhin=[[0, 'nv:vt']]), vt=dict(ma=VT, hd=[dung([0.2, 0.4], 90, 'sau')], nhin=[[0, 'nv:tsh']], cam=[['ngoc-boi', 'hips']]), tsh=dict(ma=TSH, hd=[dung([1.5, 0.3], -90, 'chap')], nhin=[[0, 'nv:vt']]))
shot('s04', dai=3.6, **B14, nv=BON, may=[dict(t=0, vi=[-0.3, 1.5, 4.4], nhin=[-0.3, 1.2, 0.4], fov=40)],
     thoai=[dict(vai='tsh', nv='tsh', at=0.2, text='Vương Trác sư đệ, chúc mừng đệ thành đồ đệ Đạo Hư sư thúc — tiền đồ vô lượng.'), dict(vai='vt', nv='vt', text='Đương nhiên. Sư phụ nói lo xong việc tục ở nhà là truyền pháp thuật cho ta.')], am=dict(nhac='tram', nhac_to=0.3))
shot('s05', dai=2.8, **B14, nv=dict(vh={**BON['vh'], 'hd': [dung([-0.9, 0.5], 80, 'chong-hong')], 'bieucam': [[0, dict(angry=0.5)]]}, vt=BON['vt']),
     may=[dict(t=0, vi=dict(nv='vh', bo='dau', goc=20, xa=1.0), nhin=dict(nv='vh', bo='dau', lech=[0, -0.1, 0]), fov=32)],
     thoai=[dict(vai='vh', nv='vh', at=0.2, text='Từ bé tiểu gia đã ghét cái bộ mặt tiểu nhân đắc chí của anh. Có sư phụ thì đã sao — tiểu gia còn biết luyện đan đấy!')])
shot('s06', dai=3.2, **B14, nv=dict(vt={**BON['vt'], 'hd': [dung([0.2, 0.4], 90, 'sau'), dict(hd='di', t0=0.4, tu=[0.2, 0.4], den=[-1.2, 0.8], t1=1.2), dung([-1.2, 0.8], -100, 'khoanh', t0=1.2)], 'nhin': [[0.4, 'nv:vl']], 'bieucam': [[0.5, dict(happy=0.4, angry=0.3)]]}, vl=BON['vl']),
     may=[dict(t=0, vi=[-1.4, 1.4, 3.6], nhin=[-1.4, 1.2, 0.6], fov=38)],
     thoai=[dict(vai='vt', nv='vt', at=1.0, text='Thiết Trụ, thế nào? Tao đã bảo mày không có cái số đó — mày với cha mày đều không tin. Giờ biết rồi chứ?')])
shot('s07', dai=3.2, **B14, nv=dict(vl={**BON['vl'], 'nhin': [[0, 'nv:vt'], [0.6, 'nv:tsh']], 'bieucam_co': dict(neutral=1)}, vt=dict(ma=VT, hd=[dung([-1.2, 0.8], -100, 'khoanh')]), tsh=BON['tsh']),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=40, xa=0.85), nhin=dict(nv='vl', bo='dau'), fov=30)], thoai=[dict(vai='vl', nv='vl', at=0.8, text='Thượng tiên, cha mẹ con đang đợi. Xin ngài đưa con về sớm.')])
shot('s08', dai=2.8, **B14, nv=dict(vt=dict(ma=VT, hd=[dung([-1.2, 0.8], -100, 'khoanh')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(angry=0.6, happy=0.2)]]), vl=BON['vl']),
     may=[dict(t=0, vi=dict(nv='vt', bo='dau', goc=-25, xa=1.0), nhin=dict(nv='vt', bo='dau', lech=[0, -0.1, 0]), fov=32)], thoai=[dict(vai='vt', nv='vt', at=0.3, text='Đồ nhà quê. Cả đời ở làng làm thợ mộc như cha mày đi.')])
shot('s09', dai=2.6, **B14, nv=dict(tsh={**BON['tsh'], 'hd': [dung([1.5, 0.3], -90, 'sau'), dict(hd='tu-the', t0=1.6, vi=[1.5, 0.3], huong=-90, p=dict(handR=[-0.6, 1.2, 0.4], fingR='palm'))], 'nhin': [[0, 'nv:vl']], 'bieucam': [[0.5, dict(happy=0.2)]]}),
     may=[dict(t=0, vi=dict(nv='tsh', bo='dau', goc=-20, xa=0.9), nhin=dict(nv='tsh', bo='dau'), fov=30)], am=dict(sfx=[['vut-nhanh', 1.6, 0.4, 0.5]]))
# ---------- C. tiệc ----------
shot('s10', dai=4.6, **T(), hu=[TIEC, THEM] + DEN, may=[dict(t=0, vi=[0, 11, 16], nhin=[0, 0, 0], fov=44, den=dict(vi=[0, 9.5, 15]))],
     thoai=[dict(vai='dan', at=0.3, text='Tiệc ở đại trạch họ Vương — linh đình hơn hẳn bữa tiệc cha cậu bày ở làng. Cả họ tề tựu, kể cả những người đi mua gỗ tận nơi xa.')], am=dict(nen=[['dam-dong', 0.3]], nhac='le-hoi', nhac_to=0.45))
BAN_CHU = dict(cha=dict(ma=CHA, hd=[ngoi([-0.9, 0.96, -7.05], 0, 'chen')], cam=[['chen', 'rightHand']], bieucam=[[0, dict(happy=0.7)]]), bc=dict(ma=BC, hd=[ngoi([0.2, 0.96, -7.05], 0, 'dui')], bieucam=[[0, dict(happy=0.5)]]), c3=dict(ma=C3, hd=[ngoi([1.3, 0.96, -7.05], 0, 'chen')], cam=[['chen', 'rightHand']], bieucam=[[0, dict(happy=0.9)]]))
shot('s11', dai=3.6, **T(), hu=[TIEC, THEM] + DEN, nv=dict(**BAN_CHU, nt=dict(ma=NT, hd=[dung([-1.7, -5.7], 120, 'cam')], cam=[['chen', 'rightHand']], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(happy=0.8, blink=0.5)]])),
     may=[dict(t=0, vi=[0.1, 1.9, -2.6], nhin=[0.1, 1.5, -6.0], fov=40)], thoai=[dict(vai='gia', nv='nt', at=0.3, text='Lão nhị! Ta đã sớm nhìn ra đời chú không tầm thường — thấy chưa, ứng vào thằng Thiết Trụ rồi!')], am=dict(nen=[['dam-dong', 0.25]]))
shot('s12', dai=3.0, **T(), hu=[TIEC, THEM] + DEN, nv=dict(cha=BAN_CHU['cha'], c3=dict(ma=C3, hd=[dict(hd='tay-vai', vi=[-1.55, -7.0], cao=0.54, huong=90, nv='cha', vai='phai', tay='cam')], cam=[['chen', 'rightHand']], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(happy=1)]])),
     may=[dict(t=0, vi=[-0.6, 1.8, -3.6], nhin=[-0.7, 1.5, -5.8], fov=36)], thoai=[dict(vai='ct', nv='c3', at=0.2, text='Nhị ca, con huynh với con đệ lần này đều được chọn! Anh em mười mấy năm không gặp — hôm nay không say không về!')])
shot('s13', dai=2.4, **T(), hu=[TIEC, THEM], nv=dict(cha={**BAN_CHU['cha'], 'nhin': [[0, [0, 1.2, -3]], [0.8, [5, 14, 0]], [1.6, [0, 1.2, -3]]], 'bieucam': [[0, dict(happy=0.7)], [0.8, dict(happy=0, sad=0.3)], [1.6, dict(happy=0.5)]]}),
     may=[dict(t=0, vi=dict(nv='cha', bo='dau', goc=20, xa=0.85), nhin=dict(nv='cha', bo='dau'), fov=30)], thoai=[dict(vai='cha', at=0.5, nghi=True, text='Thiết Trụ à… nhất định phải được chọn.')])
NQ = dict(me=dict(ma=ME, hd=[ngoi(G_ME, 90, 'dui')], bieucam=[[0, dict(happy=0.4, blink=0.3)]], nhin=[[0, 'nv:nq1']]),
          nq1=dict(ma=NQ1, hd=[ngoi([-4.0, 0.42, -1.6], 0, 'dui', p=dict(handL=[0.2, 0.95, 0.35], fingL='om'))], nhin=[[0, 'nv:me']], bieucam=[[0, dict(happy=0.9)]], cam=[['quat', 'rightHand']]),
          nq2=dict(ma=NQ2, hd=[ngoi([-5.2, 0.42, -2.2], 30, 'dui')], nhin=[[0, 'nv:me']], bieucam=[[0, dict(happy=0.6)]]), nq3=dict(ma=NQ3, hd=[ngoi([-4.6, 0.42, -2.4], 0, 'dui')], nhin=[[0, 'nv:me']]))
shot('s14', dai=4.0, **T(), hu=[dict(loai='ban-tron', vi=[[-4.6, -1.6]])], nv=NQ, may=[dict(t=0, vi=[-3.2, 1.5, 0.8], nhin=[-4.6, 1.0, -1.6], fov=38)],
     thoai=[dict(vai='dl1', nv='nq2', at=0.2, text='Nhị tẩu, theo nhị ca cả đời giờ mới được hưởng phúc!'), dict(vai='dl1', nv='nq1', text='Tẩu à, nhà em có đứa con gái đến tuổi rồi, thằng Thiết Trụ từ nhỏ em đã ưng — hay hai nhà mình kết thông gia?')])
shot('s15', dai=3.2, **T(), hu=[TIEC, THEM] + DEN, nv=dict(bc={**BAN_CHU['bc'], 'nhin': [[0, [2, 1.2, -5]], [1.0, 'nv:cha'], [2.2, [2, 1.2, -5]]], 'bieucam': [[0, dict(happy=0.8)], [1.0, dict(happy=0, angry=0.3)], [2.2, dict(happy=0.7, angry=0)]]}, cha=BAN_CHU['cha']),
     may=[dict(t=0, vi=dict(nv='bc', bo='dau', goc=-25, xa=1.0), nhin=dict(nv='bc', bo='dau', lech=[0, -0.1, 0]), fov=32)], thoai=[dict(vai='bc', at=1.0, nghi=True, text='Cứ chờ đấy. Đợi tiên nhân đưa con về rồi — xem lão nhị thu xếp thế nào.')])
# ---------- D. tiên nhân về ----------
shot('s16', dai=2.2, **T(), hu=[TIEC, THEM, dict(loai='truong-hong', a=[30, 40, -30], b=[0, 0.8, 1.6], tu=0.1, den=1.2, co=0.7)] + DEN, may=[dict(t=0, vi=[-2, 1.6, 6.6], nhin=[6, 10, -8], fov=52)], hk=dict(rung=[[1.2, 0.2]], loe=[[1.2, 0.25]]), am=dict(sfx=[['vut', 0.1, 0.6, 1.2], ['trong', 1.2, 0.5]], nhac='im'))
BON_SAN = dict(tsh=dict(ma=TSH, hd=[dung([0.6, 1.2], 180, 'sau')], bieucam_co=dict(neutral=1)), vt=dict(ma=VT, hd=[dung([1.4, 1.8], 200, 'sau')]), vh=dict(ma=VH, hd=[dung([-0.2, 2.0], 170)]), vl=dict(ma=VL, hd=[dung([-0.8, 1.6], 160, 'nam-tay')], bieucam_co=dict(sad=0.4)))
shot('s17', dai=3.0, **T(), hu=[TIEC, THEM, dict(loai='kiem-quang', a=[30, 40, -30], b=[0.3, 0, 1.6], tu=-1.2, den=-0.01)] + DEN, nv=BON_SAN, may=[dict(t=0, vi=[0, 2.0, 6.8], nhin=[0, 1.2, 1.5], fov=46)], am=dict(sfx=[['tach', 1.6, 0.4]]))
shot('s18', dai=3.4, **T(), hu=[TIEC, THEM], nv=dict(tsh={**BON_SAN['tsh'], 'nhin': [[0, [-4, 1.3, 4]], [1.5, [4, 1.3, 4]], [2.4, 'nv:vl']]}, vl=BON_SAN['vl']),
     may=[dict(t=0, vi=dict(nv='tsh', bo='dau', goc=20, xa=1.0), nhin=dict(nv='tsh', bo='dau', lech=[0, -0.1, 0]), fov=32)], thoai=[dict(vai='tsh', nv='tsh', at=2.5, to=0.8, text='Đại đạo vô tình…')])
shot('s19', dai=3.2, **T(), hu=[TIEC, THEM, dict(loai='truong-hong', a=[0.6, 1, 1.2], b=[30, 40, -30], tu=0.3, den=1.0, co=0.5)] + DEN, nv=dict(tsh={**BON_SAN['tsh'], 'an': [[0, False], [0.35, True]]}, vt=BON_SAN['vt'], vh=BON_SAN['vh'], vl=BON_SAN['vl']),
     may=[dict(t=0, vi=[0, 2.0, 6.8], nhin=[3, 4, -3], fov=50)], thoai=[dict(vai='tsh', at=1.0, vong=True, text='Người tu đạo không được vướng bận trần tục. Lo xong việc nhà đi — ba ngày sau ta tới đón.')], am=dict(sfx=[['vut', 0.3, 0.5, 0.8]]))
SAN = dict(vt=dict(ma=VT, hd=[dung([1.4, 1.8], 200, 'sau')], cam=[['ngoc-boi', 'hips']]), vh=dict(ma=VH, hd=[dung([-0.2, 2.0], 170)]), vl=dict(ma=VL, hd=[dung([-0.8, 1.6], 190, 'nam-tay')], bieucam_co=dict(sad=0.4)))
shot('s20', dai=3.6, **T('chang-vang'), hu=[TIEC, THEM] + DEN, nv=dict(vt={**SAN['vt'], 'nhin': [[0, 'nv:bc']], 'bieucam': [[1.6, dict(happy=0.4)]]}, bc=dict(ma=BC, hd=[dict(hd='di', tu=[3.0, 0.2], den=[2.0, 1.4], t0=0, t1=0.6), dict(hd='tay-vai', t0=0.6, vi=[2.0, 1.4], huong=-130, nv='vt', vai='phai')], nhin=[[0, 'nv:vt']], bieucam=[[0, dict(happy=0.8, surprised=0.3)]])),
     may=[dict(t=0, vi=[2.4, 1.5, 4.4], nhin=[1.7, 1.3, 1.6], fov=36)],
     thoai=[dict(vai='bc', nv='bc', at=0.6, text='Đạo Hư thượng tiên nhận con làm đồ đệ rồi chứ?'), dict(vai='vt', nv='vt', text='Đương nhiên. Sư phụ nói mười năm nữa, con sẽ là người đứng đầu trong đệ tử Hằng Nhạc.')])
shot('s21', dai=2.8, **T('chang-vang'), hu=[TIEC, THEM] + DEN, nv=dict(bc=dict(ma=BC, hd=[dict(hd='tay-vai', vi=[2.0, 1.4], huong=-130, nv='vt', vai='phai'), dict(hd='cuoi-lon', t0=1.0, vi=[2.0, 1.4], huong=180)], bieucam=[[0, dict(happy=1)]]), vt=SAN['vt']),
     may=[dict(t=0, vi=[1.4, 1.3, 4.6], nhin=[1.8, 1.4, 1.5], fov=38)], thoai=[dict(vai='bc', nv='bc', at=0.3, text='Tốt! Vương Trác — từ nay con là tiên nhân! Vương gia chúng ta có tiên nhân rồi! Ha ha ha!')], am=dict(sfx=[['cop', 0.5, 0.2], ['cop', 0.8, 0.2]]))
shot('s22', dai=3.0, **T('chang-vang'), hu=[TIEC, THEM] + DEN, nv=dict(c3=dict(ma=C3, hd=[dung([-0.9, 2.9], 160, 'cam')], cam=[['chen', 'rightHand']], nhin=[[0, 'nv:vh']], bieucam=[[2.0, dict(happy=1, aa=0.5)]]), vh=dict(ma=VH, hd=[dict(hd='tu-the', vi=[-0.2, 2.0], huong=-20, p=dict(handR=[-0.3, 1.2, 0.3], fingR='palm'), dao=dict(handR=[0.05, 0, 0, 2]))], nhin=[[0, 'nv:c3']], bieucam=[[0, dict(aa=0.8, blink=0.8)], [0.6, dict(aa=0, blink=0)]])),
     may=[dict(t=0, vi=[-1.8, 1.4, 4.8], nhin=[-0.6, 1.3, 2.4], fov=36)], thoai=[dict(vai='vh', nv='vh', at=0.4, text='Cha, khỏi hỏi — con trai cha là đệ tử Hằng Nhạc rồi.')])
shot('s23', dai=3.2, **T('chang-vang'), hu=[TIEC, THEM] + DEN, nv=dict(vt={**SAN['vt'], 'nhin': [[0, 'nv:c3'], [1.8, 'nv:vh']], 'bieucam': [[0, dict(happy=0.3, angry=0.3)]]}, vh=dict(ma=VH, hd=[dung([-0.2, 2.0], 30, 'chong-hong')], nhin=[[0, 'nv:vt']], bieucam=[[0, dict(angry=0.6)]])),
     may=[dict(t=0, vi=[0.6, 1.4, 4.0], nhin=[0.6, 1.3, 1.9], fov=38)],
     thoai=[dict(vai='vt', nv='vt', at=0.2, text='Tam thúc, chú sinh được đứa con giỏi thật. Trước mặt bao người nịnh tiên nhân, rồi đút lễ — mới vớt được cái chân dược đồng. Mất hết mặt mũi Vương gia.'), dict(vai='vh', nv='vh', text='Tiểu gia thích thế đấy! Sau này xem phép ai lợi hại hơn thì biết ai làm mất mặt Vương gia!')])
shot('s24', dai=2.6, **T('chang-vang'), hu=[TIEC_VANG] + DEN, nv=dict(cha=dict(ma=CHA, hd=[dung([-3.0, 0.2], 150, 'cam')], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.2)]], nhin=[[0, 'nv:vl']], gat=[[1.2, -0.08]], bieucam=[[1.2, dict(sad=0.5, surprised=0.3)]]), vl=SAN['vl']),
     may=[dict(t=0, vi=dict(nv='cha', bo='dau', goc=25, xa=0.85), nhin=dict(nv='cha', bo='dau'), fov=30)])
shot('s25', dai=2.8, **T('chang-vang'), hu=[TIEC_VANG] + DEN, nv=dict(me=dict(ma=ME, hd=[dict(hd='di', tu=[-3.6, 0.0], den=[-1.6, 1.3], t0=0, t1=1.4), dung([-1.6, 1.3], 110, t0=1.4)], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.3, sad=0.3)]]), vl=dict(ma=VL, hd=[dung([-0.8, 1.6], -100, 'nam-tay')], nhin=[[0, [-1, 0, 1.8]]], bieucam_co=dict(sad=0.5))),
     may=[dict(t=0, vi=[-1.0, 1.5, 4.8], nhin=[-1.3, 1.2, 1.2], fov=38)], thoai=[dict(vai='me', nv='me', at=1.2, text='Thiết Trụ… con… con sao rồi?')])
shot('s26', dai=3.8, **T('chang-vang'), hu=[TIEC_VANG] + DEN, nv=dict(vt=dict(ma=VT, hd=[dung([1.4, 1.8], -110, 'sau'), dict(hd='tu-the', t0=1.2, vi=[1.4, 1.8], huong=-110, tay='sau', p=dict(head=[-0.2, 0.2, 0]))], nhin=[[0, [0, 1.3, 6]], [1.2, 'nv:vl']], bieucam=[[0, dict(happy=0.3, angry=0.4)]], cam=[['ngoc-boi', 'hips']])),
     may=[dict(t=0, vi=[1.0, 0.8, 4.0], nhin=dict(nv='vt', bo='dau', lech=[0, -0.2, 0]), fov=36)], am=dict(nen=[['dam-dong', 0.15]]),
     thoai=[dict(vai='vt', nv='vt', at=0.2, text='Thằng này tao nói từ lâu rồi — không có cái số. Giờ thì hay, đi cho mất mặt. Tao vòng đầu đã được nhận nên không thấy, nhưng nghe nói ba vòng trượt cả ba! Hổ Tử nhà chú Tư đi còn hơn nó.')])
shot('s27', dai=2.4, **T('chang-vang'), hu=[TIEC_VANG] + DEN, nv=dict(ct=dict(ma=CT, hd=[ngoi([-3.2, 0.42, 4.0], 90, 'ban', dung_day=0.1)], nhin=[[0, 'nv:vt']], bieucam=[[0.2, dict(angry=0.9)]])),
     may=[dict(t=0, vi=dict(nv='ct', bo='dau', goc=30, xa=1.1), nhin=dict(nv='ct', bo='dau', lech=[0, -0.1, 0]), fov=32)], thoai=[dict(vai='ct', nv='ct', at=0.6, text='Vương Trác! Có thành tiên nhân thì cũng đừng láo trước mặt ta! Hổ Tử nhà ta thế nào — liên quan gì tới mày!')])
shot('s28', dai=2.6, **T('chang-vang'), hu=[TIEC_VANG] + DEN, nv=dict(cha=dict(ma=CHA, hd=[dung([-3.0, 0.2], 150, 'cam'), ngoi([-3.2, 0.42, 0.0], 150, 'dui', t0=0.5, tu_dung=0.35, p=dict(spine=[0.45, 0, 0], head=[0.35, 0, 0]))], bieucam_co=dict(sad=0.8), cam=[['tau', 'rightHand', dict(den=0.6, rot=[1.5, 0, 0])]])),
     hu_them=True, may=[dict(t=0, vi=[-2.2, 1.3, 2.2], nhin=[-3.1, 0.9, 0.1], fov=36)], am=dict(sfx=[['cop', 0.8, 0.3], ['go', 1.0, 0.2]], nhac='im'))
S[-1]['hu'] = S[-1]['hu'] + [dict(loai='ghe', vi=[-3.2, 0, 0.0], cao=0.42, huong=150), dict(loai='vat', ten='tau', vi=[-2.9, 0.78, 0.6], rot=[1.57, 0, 0.6])]
shot('s29', dai=2.2, **T('chang-vang'), hu=DEN, nv=dict(me=dict(ma=ME, hd=[dung([-1.6, 1.3], 110)], nhin=[[0, 'nv:vl']], khong_chop=True, bieucam_co=dict(surprised=0.7, sad=0.4)), vl=SAN['vl']),
     may=[dict(t=0, vi=dict(nv='me', bo='dau', goc=30, xa=0.85), nhin=dict(nv='me', bo='dau'), fov=30)], thoai=[dict(vai='me', nv='me', at=0.3, text='Thiết Trụ… thật… thật sao con?')])
VL_QUY = dict(ma=VL, hd=[dung([-0.8, 1.6], -100, 'nam-tay'), dict(hd='quy', t0=0.8, vi=[-0.8, 1.6], huong=-100, quy=0.4, lay=0.5, giu=0.2), dict(hd='quy', t0=1.9, vi=[-0.8, 1.6], huong=-100, quy=0.01, lay=0.0, giu=0.2, cat=True), dict(hd='quy', t0=2.6, vi=[-0.8, 1.6], huong=-100, quy=0.01, lay=0.0, giu=0.2, cat=True), dict(hd='quy', t0=3.4, vi=[-0.8, 1.6], huong=-100, quy=0.01, cat=True)],
              bieucam=[[0, dict(sad=0.7)]])
shot('s30', dai=4.6, **T('chang-vang'), hu=[TIEC_VANG] + DEN, nv=dict(vl=VL_QUY), may=[dict(t=0, vi=[0.6, 1.0, 3.2], nhin=[-0.9, 0.7, 1.6], fov=38)], am=dict(sfx=[['cop', 1.35, 0.35], ['cop', 2.15, 0.35], ['cop', 2.85, 0.35]]),
     thoai=[dict(vai='vl', nv='vl', at=3.5, text='Cha, mẹ… Thiết Trụ không được tiên nhân nhận… có lỗi với cha mẹ. Con… con xin kiếp sau báo đáp ơn dưỡng dục.')])
VL_Q = dict(ma=VL, hd=[dict(hd='quy', vi=[-0.8, 1.6], huong=-100, quy=0.01, cat=True)], bieucam_co=dict(sad=0.8))
shot('s31', dai=4.2, **T('chang-vang'), hu=DEN, nv=dict(vl=VL_Q, me=dict(ma=ME, hd=[dict(hd='di', tu=[-1.9, 1.1], den=[-1.35, 1.55], t0=0, t1=0.5, chuky=0.6), dict(hd='om', t0=0.5, vi=[-1.35, 1.55], huong=80, nv='vl', quy=True, quy_=0.3)])),
     may=[dict(t=0, vi=[-1.0, 1.1, 3.4], nhin=[-1.1, 0.8, 1.6], fov=36)], am=dict(nhac='buon', nhac_to=0.4),
     thoai=[dict(vai='me', nv='me', at=0.7, text='Con ơi, không sao, không sao cả! Không được tiên nhân nhận thì thôi — sang năm lên huyện thi cũng thế! Con đừng làm chuyện dại… cha mẹ còn trông vào con lo hậu sự…')])
ME_OM = dict(ma=ME, hd=[dict(hd='om', vi=[-1.35, 1.55], huong=80, nv='vl', quy=True)])
shot('s32', dai=3.2, **T('chang-vang'), hu=DEN, nv=dict(vl=VL_Q, me=ME_OM, cha=dict(ma=CHA, hd=[dict(hd='di', tu=[-3.0, 0.4], den=[-1.2, 0.95], t0=0, t1=0.7, chuky=0.6), dict(hd='om', t0=0.7, vi=[-1.2, 0.95], huong=10, nv='vl', bo='dau')], bieucam=[[0, dict(sad=0.6)]])),
     may=[dict(t=0, vi=[-0.3, 1.3, 3.6], nhin=[-1.1, 0.9, 1.4], fov=38)], am=dict(nhac='buon', nhac_to=0.4),
     thoai=[dict(vai='cha', nv='cha', at=0.8, text='Thiết Trụ, đừng làm chuyện dại! Có cha đây! Nghe cha — về nhà đọc sách, sang năm thi cũng thế.')])
HO = lambda x0: [dict(loai='dam-nguoi', tam=[x0, 2.2], n=18, r=2.0, dx=0.8, dz=1.3, huong=-90)]
BA_NGUOI = dict(vl=VL_Q, me=ME_OM, cha=dict(ma=CHA, hd=[dict(hd='om', vi=[-1.2, 0.95], huong=10, nv='vl', bo='dau')]))
shot('s33', dai=3.6, **T('chang-vang'), hu=DEN + HO(4.0), nv=BA_NGUOI, may=[dict(t=0, vi=[1.0, 3.2, 6.8], nhin=[1.0, 0.8, 1.6], fov=48)], hk=dict(loc='saturate(0.85)'), am=dict(nen=[['dam-dong', 0.2]]))
shot('s34', dai=2.6, **T('chang-vang'), hu=DEN, nv=dict(c6=dict(ma=C6, hd=[dung([3.6, 1.2], -100, 'chong-hong')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(angry=0.3, happy=0.3)]]), vl=VL_Q),
     may=[dict(t=0, vi=dict(nv='c6', bo='dau', goc=-25, xa=1.0), nhin=dict(nv='c6', bo='dau', lech=[0, -0.1, 0]), fov=32)], hk=dict(loc='saturate(0.85)'), thoai=[dict(vai='bc', nv='c6', at=0.2, text='Thằng Thiết Trụ sao bì được Vương Trác nhà đại ca. Lần này mất mặt cả nhà.')])
shot('s35', dai=3.0, **T('chang-vang'), hu=DEN, nv=dict(nt=dict(ma=NT, hd=[dung([3.9, 0.4], -110, 'sau')], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(blink=0.6, angry=0.3)]]), cha=BA_NGUOI['cha'], vl=VL_Q),
     may=[dict(t=0, vi=dict(nv='nt', bo='dau', goc=-30, xa=1.0), nhin=dict(nv='nt', bo='dau', lech=[0, -0.1, 0]), fov=32)], hk=dict(loc='saturate(0.82)'),
     thoai=[dict(vai='gia', nv='nt', at=0.2, text='Ta nói chứ — cái chuyện "thần đồng" mười phần tám chín là lão nhị thổi phồng. Cả đời chẳng làm nên trò trống gì, đem con ra mà khoe.')])
shot('s36', dai=3.0, **T('chang-vang'), hu=DEN, nv=dict(nq1=dict(ma=NQ1, hd=[dung([3.2, -0.6], -120, 'cam')], cam=[['quat', 'rightHand']], bieucam=[[0, dict(angry=0.4, happy=0.2)]], nhin=[[0, 'nv:me']]), nq2=dict(ma=NQ2, hd=[dung([3.8, -0.2], -120, 'chap')], bieucam=[[0.8, dict(happy=0.8)]]), me=ME_OM),
     may=[dict(t=0, vi=[2.0, 1.4, 1.8], nhin=[3.4, 1.3, -0.4], fov=36)], hk=dict(loc='saturate(0.8)'),
     thoai=[dict(vai='dl1', nv='nq1', at=0.2, text='Vừa nãy tôi mù mắt, suýt đẩy con gái vào hố lửa! Chuyện thông gia thôi bỏ đi — cóc ghẻ đòi ăn thịt thiên nga à?')])
shot('s37', dai=2.8, **T('chang-vang'), hu=DEN, nv=dict(kh=dict(ma='dan-lang-1', hd=[dict(hd='di', tu=[4.5, 0.4], den=[2.6, 1.0], t0=0, t1=1.2, tay='cam'), dict(hd='tu-the', t0=1.2, vi=[2.6, 1.0], huong=-100, p=dict(handR=[-0.1, 1.0, 0.4], fingR='palm', handL=[0.2, 0.9, 0.1], fingL='cam'))], cam=[['qua', 'leftHand']], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(angry=0.4)]]), cha=BA_NGUOI['cha']),
     may=[dict(t=0, vi=[1.6, 1.4, 3.8], nhin=[2.2, 1.2, 1.0], fov=38)], hk=dict(loc='saturate(0.8)'), thoai=[dict(vai='dl2', nv='kh', at=1.2, text='Lão nhị, quà hôm trước tôi mang sang làng… trả lại đây!')])
shot('s38', dai=2.4, **T('chang-vang'), hu=DEN + HO(4.0), nv=dict(vl={**VL_Q, 'nhin': [[0, [2, 1.4, 0]], [0.6, [3, 1.4, 1.5]], [1.2, [4, 1.4, 2.5]], [1.8, [5, 1.4, 3]]], 'bieucam_co': dict(angry=0.4)}, me=ME_OM),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=0.75), nhin=dict(nv='vl', bo='dau'), fov=30)], hk=dict(loc='saturate(0.78)'), am=dict(sfx=[['cuoi-xa', 0.2, 0.5, 2.0]]))
shot('s39', dai=3.8, **T('dem'), hu=DEN + HO(4.6), nv=dict(bc=dict(ma=BC, hd=[dict(hd='di', tu=[3.6, 1.0], den=[2.0, 1.5], t0=0, t1=1.4, tay='sau'), dung([2.0, 1.5], -100, 'sau', t0=1.4)], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(happy=0.3, angry=0.2)]]), cha=BA_NGUOI['cha']),
     may=[dict(t=0, vi=[1.2, 1.4, 4.4], nhin=[2.2, 1.3, 1.3], fov=38)], hk=dict(loc='saturate(0.75)'),
     thoai=[dict(vai='bc', nv='bc', at=0.3, text='Lão nhị, ta đã nói rồi — tiên nhân thu đồ đệ phải xem duyên, trừ phi giỏi như con ta, không thì chẳng có nửa phần cơ hội. Chú lại tưởng thật… giờ làm thằng bé muốn chết — khổ chưa?')])
CHA_DUNG = dict(ma=CHA, hd=[dung([-1.2, 0.95], 80, 'buong'), dict(hd='tu-the', t0=0.5, vi=[-1.2, 0.95], huong=80, p=dict(handR=[-0.35, 1.35, 0.4], fingR='sword', elbowR=[-0.6, -0.4, 0]))], nhin=[[0, 'nv:bc']], bieucam=[[0, dict(angry=1.0)]])
shot('s40', dai=4.6, **T('dem'), hu=DEN + HO(4.6), nv=dict(cha=CHA_DUNG, bc=dict(ma=BC, hd=[dung([2.0, 1.5], -100, 'sau')])), may=[dict(t=0, vi=[-0.2, 1.3, 2.2], nhin=dict(nv='cha', bo='dau', lech=[0, -0.15, 0]), fov=34)], hk=dict(loc='saturate(0.72)'),
     thoai=[dict(vai='cha', nv='cha', at=0.4, text='Vương Thiên Sơn, câm miệng! Năm xưa cha lúc lâm chung rõ ràng để lại cho tôi một phần gia sản — anh tìm mọi cách cấu kết họ hàng cướp mất! Hôm nay còn đứng đây mỉa mai — anh tưởng Vương Thiên Thuỷ tôi không có máu sao!')], am=dict(nhac='cang', nhac_to=0.4))
shot('s41', dai=3.0, **T('dem'), hu=DEN + HO(4.6), nv=dict(cha={**CHA_DUNG, 'hd': [dict(hd='tu-the', vi=[-1.2, 0.95], huong=90, p=dict(handR=[-0.55, 1.2, 0.3], handL=[0.4, 1.1, 0.2], fingR='palm', fingL='palm'))], 'nhin': [[0, [4.6, 1.4, 2.2]]]}), may=[dict(t=0, vi=[0.6, 2.4, 9], nhin=[1.6, 1.0, 1.6], fov=42)], hk=dict(loc='saturate(0.7)'),
     thoai=[dict(vai='cha', nv='cha', at=0.2, text='Còn các người — vừa nãy nịnh nọt, giờ đá người sa cơ! Con tôi ra nông nỗi này rồi… các người không còn chút tính người nào sao!')])
shot('s42', dai=2.8, **T('dem'), hu=DEN, nv=dict(bc=dict(ma=BC, hd=[dung([2.0, 1.5], -100, 'sau')], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(surprised=0.4)], [0.5, dict(angry=0.7)]])),
     may=[dict(t=0, vi=dict(nv='bc', bo='dau', goc=-25, xa=1.0), nhin=dict(nv='bc', bo='dau', lech=[0, -0.1, 0]), fov=32)], hk=dict(loc='saturate(0.7)'),
     thoai=[dict(vai='bc', nv='bc', at=0.3, text='Chuyện cũ nhắc làm gì! Con chú vốn không phải cái số, ta có lòng khuyên, chú không cảm ơn lại còn nổi đoá — hừ! Thượng bất chính hạ tắc loạn, cha hèn thế thì con cũng chẳng ra gì!')])
shot('s43', dai=2.4, **T('dem'), hu=DEN, nv=dict(cha=dict(ma=CHA, hd=[dict(hd='vac-ghe', vi=[-1.0, 0.9], huong=80)], cam=[['ghe-bang', 'rightHand', dict(pos=[-0.5, 0.05, 0.05], rot=[0, 0, 1.57])]])),
     may=[dict(t=0, vi=[0.2, 1.2, 3.2], nhin=[-0.9, 1.4, 0.9], fov=40)], hk=dict(loc='saturate(0.7)'), thoai=[dict(vai='cha', nv='cha', at=0.5, text='Mày…! Tao liều với mày!')])
shot('s44', dai=3.2, **T('dem'), hu=DEN, nv=dict(cha=dict(ma=CHA, hd=[dict(hd='vac-ghe', vi=[-1.0, 0.9], huong=80)], cam=[['ghe-bang', 'rightHand', dict(pos=[-0.5, 0.05, 0.05], rot=[0, 0, 1.57])]]),
                                              ct=dict(ma=CT, hd=[dict(hd='di', tu=[-2.6, 2.6], den=[-0.45, 1.05], t0=0, t1=0.6, chuky=0.6), dict(hd='tu-the', t0=0.6, vi=[-0.45, 1.05], huong=-100, p=dict(handL=[0.2, 1.6, 0.3], handR=[-0.2, 1.6, 0.3], fingL='cam', fingR='cam'))], nhin=[[0, 'nv:cha']], bieucam=[[0.6, dict(angry=0.4)]])),
     may=[dict(t=0, vi=[-0.4, 1.4, 3.2], nhin=[-0.7, 1.3, 1.0], fov=38)], hk=dict(loc='saturate(0.7)'), thoai=[dict(vai='ct', nv='ct', at=0.7, to=0.85, text='Nhị ca, đừng! Nhà lão đại đông gia nhân, huynh sẽ chịu thiệt. Có em đây — để em.')])
shot('s45', dai=4.4, **T('dem'), hu=DEN, nv=dict(ct=dict(ma=CT, hd=[dung([-0.2, 1.2], 90, 'nam-tay'), dict(hd='di', t0=0.6, tu=[-0.2, 1.2], den=[0.5, 1.3], t1=1.2), dung([0.5, 1.3], 90, 'nam-tay', t0=1.2)], nhin=[[0, 'nv:bc']], bieucam=[[0, dict(angry=0.7)]]),
                                              bc=dict(ma=BC, hd=[dung([2.0, 1.5], -100, 'sau'), dict(hd='di', t0=2.6, tu=[2.0, 1.5], den=[2.3, 1.55], t1=3.0), dung([2.3, 1.55], -100, 'chap', t0=3.0)], nhin=[[0, 'nv:ct']], bieucam=[[2.6, dict(surprised=0.5, sad=0.3)]])),
     may=[dict(t=0, vi=[0.6, 1.5, 3.8], nhin=[1.0, 1.35, 1.3], fov=38)], hk=dict(loc='saturate(0.7)'),
     thoai=[dict(vai='ct', nv='ct', at=0.3, text='Đại ca, có ai nói năng như thế không? Lão Tứ tôi nghe hết nổi rồi. Anh còn dám nhục nhị ca trước mặt tôi — đừng trách tôi không nể tình anh em. Vương gia tuy lớn, nhưng mấy năm nay bằng hữu giang hồ của lão Tứ cũng chẳng ít — coi chừng một mồi lửa đốt sạch!')])
shot('s46', dai=3.6, **T('dem'), hu=DEN + HO(4.8), nv=dict(tt=dict(ma=TT, hd=[dung([3.2, 0.6], -110, 'cam'), dict(hd='tu-the', t0=0.3, vi=[3.2, 0.6], huong=-110, p=dict(handR=[-0.19, 0.95, 0.2], fingR='cam'), dao=dict(handR=[0, 0.05, 0, 1.5]))], cam=[['gay', 'rightHand']], nhin=[[0, 'nv:ct']], bieucam=[[0, dict(angry=0.5)]])),
     may=[dict(t=0, vi=dict(nv='tt', bo='dau', goc=-20, xa=1.3), nhin=dict(nv='tt', bo='dau', lech=[0, -0.2, 0]), fov=34)], hk=dict(loc='saturate(0.7)'), am=dict(sfx=[['go', 0.35, 0.4]]),
     thoai=[dict(vai='gia', nv='tt', at=0.5, text='Lão Tứ, nói thế là sai rồi. Thằng bé vốn không phải cái số — bậc trưởng bối nói vài câu cũng không được sao? Thế thì còn ra đạo lý gì!'), dict(vai='dl2', text='Phải đấy… Tứ ca nhường suất cho lão nhị, bọn em còn tiếc thay…')])
shot('s47', dai=3.6, **T('dem'), hu=DEN, nv=dict(vt=dict(ma=VT, hd=[dict(hd='cuoi-lon', vi=[2.6, 2.2], huong=-110, tay='khoanh')], nhin=[[0, 'nv:vl']], cam=[['ngoc-boi', 'hips']]), vh=dict(ma=VH, hd=[dung([3.4, 2.9], -110)], nhin=[[0, 'nv:vl'], [2.6, 'nv:c3']], bieucam=[[2.6, dict(sad=0.5)]]), c3=dict(ma=C3, hd=[dung([3.9, 2.4], -140, 'khoanh')], nhin=[[2.4, 'nv:vh']], bieucam=[[2.4, dict(angry=0.8)]])),
     may=[dict(t=0, vi=[1.6, 1.4, 5.2], nhin=[2.8, 1.3, 2.4], fov=40)], hk=dict(loc='saturate(0.68)'),
     thoai=[dict(vai='vt', nv='vt', at=0.2, text='Thiết Trụ, tao thấy chú Tư nói phải đấy — mày cứ theo chú ra giang hồ đi! Tới đó bảo người ta mày là phế vật bị tiên nhân loại ra — biết đâu người ta nhận ngay!')])
VL_DAY = dict(ma=VL, hd=[dict(hd='quy', vi=[-0.8, 1.6], huong=80, quy=0.01, cat=True), dung([-0.8, 1.6], 80, 'nam-tay', t0=1.0)], bieucam_co=dict(angry=0.3))
shot('s48', dai=3.0, **T('dem'), hu=DEN + HO(4.0), nv=dict(vl=VL_DAY, vt=dict(ma=VT, hd=[dung([2.6, 2.2], -110, 'khoanh')])), may=[dict(t=0, vi=[-2.6, 1.3, 4.6], nhin=[1.0, 1.0, 1.8], fov=40)], hk=dict(loc='saturate(0.66)'), am=dict(nhac='im'))
VL_THE = dict(ma=VL, hd=[dung([-0.8, 1.6], 80, 'nam-tay')], nhin=[[0, [3, 1.4, 3]], [1.0, [4, 1.4, 2]], [1.8, 'nv:vt']], khong_chop=True, bieucam_co=dict(angry=0.55))
shot('s49', dai=3.0, **T('dem'), hu=DEN, nv=dict(vl=VL_THE, vt=dict(ma=VT, hd=[dung([2.6, 2.2], -110, 'khoanh')])), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=10, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)], hk=dict(loc='saturate(0.66)'), am=dict(sfx=[['tim', 0, 0.5, 3.0]]))
shot('s50', dai=5.6, **T('dem'), hu=DEN, nv=dict(vl={**VL_THE, 'nhin': [[0, 'nv:vt']]}, vt=dict(ma=VT, hd=[dung([2.6, 2.2], -110, 'khoanh')])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=15, xa=1.15, cao=-0.05), nhin=dict(nv='vl', bo='dau', lech=[0, -0.12, 0]), fov=32), dict(t=1.4, vi=dict(nv='vl', bo='dau', goc=15, xa=1.15, cao=-0.05), nhin=dict(nv='vl', bo='dau', lech=[0, -0.12, 0]), fov=32, den=dict(fov=29.4))],
     hk=dict(loc='saturate(0.66)'), thoai=[dict(vai='vl', nv='vl', at=0.5, text='Vương Trác, nghe cho rõ. Đời này — Vương Lâm ta nhất định sẽ bước vào môn phái tiên nhân. Những lời cha con ngươi chế giễu nhà ta… ta sẽ ghi nhớ từng câu.')],
     am=dict(nhac='dang', nhac_to=0.45))
shot('s51', dai=2.6, **T('dem'), hu=DEN, nv=dict(vt=dict(ma=VT, hd=[dung([2.6, 2.2], -110, 'khoanh')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(surprised=0.4)], [0.6, dict(angry=0.5, happy=0.2)]])),
     may=[dict(t=0, vi=dict(nv='vt', bo='dau', goc=-25, xa=1.0), nhin=dict(nv='vt', bo='dau', lech=[0, -0.1, 0]), fov=32)], hk=dict(loc='saturate(0.66)'),
     thoai=[dict(vai='ct', at=0.6, text='Thằng ranh, mày còn lải nhải — tao phế mày ngay bây giờ, biến mày thành thằng ngốc, xem tiên nhân còn thèm nhận không!')])
shot('s52', dai=3.2, **T('dem'), hu=DEN, nv=dict(bc=dict(ma=BC, hd=[dict(hd='tu-the', vi=[2.2, 2.0], huong=-100, p=dict(handL=[0.35, 1.0, -0.25], fingL='cam', elbowL=[0.6, -0.2, -0.4]))], nhin=[[0, 'nv:ct']], bieucam=[[0, dict(surprised=0.5, angry=0.5)]]), vt=dict(ma=VT, hd=[dung([2.75, 2.35], -110, 'khoanh')]), ct=dict(ma=CT, hd=[dung([0.5, 1.3], 90, 'nam-tay')], nhin=[[0, 'nv:bc']], bieucam=[[1.6, dict(happy=0.5, angry=0.4)]])),
     may=[dict(t=0, vi=[1.4, 1.5, 4.6], nhin=[1.6, 1.3, 1.6], fov=38)], hk=dict(loc='saturate(0.66)'),
     thoai=[dict(vai='bc', nv='bc', at=0.2, text='Lão Tứ, ngươi dám!'), dict(vai='ct', nv='ct', text='Ồ? Đại ca bảo ta không dám?')])
shot('s53', dai=3.6, **T('dem'), hu=DEN, nv=dict(cha=dict(ma=CHA, hd=[dict(hd='tu-the', vi=[-0.1, 1.0], huong=90, p=dict(handL=[0.2, 1.0, 0.35], fingL='cam'))], nhin=[[0, 'nv:ct']], bieucam=[[0, dict(sad=0.5)]]), ct=dict(ma=CT, hd=[dung([0.5, 1.3], -90, 'nam-tay')], nhin=[[0, 'nv:cha'], [3.0, 'nv:bc']], gat=[[2.6, 0.2]])),
     may=[dict(t=0, vi=[0.2, 1.5, 3.0], nhin=[0.2, 1.35, 1.1], fov=36)], hk=dict(loc='saturate(0.66)'),
     thoai=[dict(vai='cha', nv='cha', at=0.2, text='Lão Tứ, nghe anh. Em còn vợ con, không đáng vì anh mà thế. Tấm lòng em — anh ghi nhớ cả đời. Anh chị đưa Thiết Trụ về nhà.')])
shot('s54', dai=4.6, **T('chang-vang'), hu=DEN + [TIEC],
     nv=dict(ct=dict(ma=CT, hd=[dict(hd='di', tu=[-0.6, 6.2], den=[-2.4, 8.6], t0=0, t1=4.6)]), vl=dict(ma=VL, hd=[dict(hd='di', tu=[0.1, 6.45], den=[-1.7, 8.8], t0=0.2, t1=4.6)]), cha=dict(ma=CHA, hd=[dict(hd='di', tu=[0.8, 6.6], den=[-1.0, 9.0], t0=0.3, t1=4.6)]), me=dict(ma=ME, hd=[dict(hd='di', tu=[1.4, 6.9], den=[-0.5, 9.2], t0=0.4, t1=4.6)])),
     may=[dict(t=0, vi=[4.5, 1.6, -1.5], nhin=[-0.8, 1.2, 7.4], fov=40)], hk=dict(loc='saturate(0.7)', fade_ra=0.5),
     thoai=[dict(vai='dl2', at=0.8, vong=True, to=0.6, text='…đồ thợ mộc…'), dict(vai='vt', at=2.2, vong=True, to=0.6, text='…phế vật…')], am=dict(sfx=[['cuoi-xa', 0.5, 0.4, 2.0]], nhac='buon', nhac_to=0.4))
shot('s55', dai=4.0, boicanh='trong-nha', gio='dem', hu=[dict(loai='ban', vi=[0.6, 0, -2.0], w=0.8, d=0.5, h=0.6), dict(loai='vat', ten='chen', vi=[0.55, 0.65, -2.0]), dict(loai='vat', ten='sach', vi=[0.75, 0.625, -1.95], rot=[0, 0.3, 0])],
     may=[dict(t=0, vi=[1.8, 1.3, 0.6], nhin=[0.3, 0.6, -1.6], fov=40)], hk=dict(fade_vao=0.4, fade_ra=0.4), chu=[dict(text='Tập sau: Hạt châu đá', kieu='nho', y=0.82, tu=1.6, den=4.0)],
     thoai=[dict(vai='dan', at=0.3, text='Đêm đó… Thiết Trụ để lại một lá thư.')], am=dict(nen=[['de', 0.12]], nhac='huyen', nhac_to=0.4))

import sys; sys.path.insert(0, D); from _sua import sua_tap; sua_tap(S)  # rà soát: dễ hiểu + hành động
from _mac import mac; mac(S)  # Mac sửa sau khi tự xem
for s in S:
    s.pop('hu_them', None)
    json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-04', tieu_de='Tiên Nghịch — Tập 4: Thế lợi', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
