# Sinh shot Tập 14 "Tạp Vụ Xứ" (Chương 27–28) theo kich-ban/tap-14.md. Chạy: python shot/tap-14/_viet.py
# Bối cảnh: 'phong-luu' (đêm) · 'khe-nui' (MỚI B44: mép khe x=0, khe sương x 0..7) · 'mong-canh' · 'trong-nha' (Hoả viện B41) · 'hnp-khu' (ngoài gian Hoả viện (16.2,·,-2.5);
#           sân Tạp Vụ Xứ: hiên nhà (-6,·,-4.2) cao 0.25, mép hiên z≈-1.8, bc chum=False) · 'chinh-vien' (chính điện (0,·,-6.5), mặt tiền z=-4.25)
# Trục: VL ngồi ghế trên hiên (cao, PHẢI-sau), ký danh dưới sân (TRÁI-trước, thấp) — đảo ngược Tập 7.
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
TD = lambda *nv, mo='hai-nguoi', **k: dict(tu_dong='doi-thoai', nv=list(nv), mo=mo, **k)  # máy tự chia góc cảnh thoại
VL, TSH, TH, LUU = 'vuong-lam-15t-ao-do', 'truong-su-huynh-ao-den', 'truong-ho', 'hoang-thu-lang'
PHU = [['phu-do', 'rightHand', dict(pos=[0, 0.02, 0.03])]]
PL = lambda **bc: dict(boicanh='phong-luu', gio='dem', bc={'cuaMo': True, **bc})
PH = lambda gio='dem', **bc: dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': '#2a3048', 'den': True, 'tuongTruoc': True, **bc})
BANP = dict(loai='ban', vi=[0.5, 0, -0.5], w=1.0, d=0.6, h=0.72)
MC = lambda **bc: dict(boicanh='mong-canh', gio='dem', bc=bc)
HV = lambda gio='trua': dict(boicanh='hnp-khu', gio=gio)  # ngoài gian Hoả viện
VL_CUA = [16.2, -1.95]; TSH_VI = [16.0, 0.3]
TVX = lambda gio='trua', **k: dict(boicanh='hnp-khu', gio=gio, bc=dict(chum=False, nhaNam=False), **k)  # sân Tạp Vụ Xứ
GHE = dict(loai='ghe', vi=[-5.0, 0.25, -2.05], huong=0)
VL_GHE = lambda **k: dict(ma=VL, hd=[ngoi([-5.0, 0.7, -2.05], 0, **k)])
KD_MAU = [[0.52, 0.5, 0.46], [0.6, 0.56, 0.5], [0.45, 0.46, 0.48], [0.58, 0.52, 0.44]]
DAM = lambda n=60, hd=None, t0=None, **k: dict(loai='dam-nguoi', tam=k.pop('tam', [-6.5, 3.0]), n=n, r=k.pop('r', 3.2), dx=1.5, dz=0.9, huong=180, **({'hd': hd} if hd else {}), **({'t0': t0} if t0 is not None else {}), **k)
QC = dict(quan_chung=14, quan_chung_mau=KD_MAU)
BEP = dict(ma='truong-ho', mau=[0.62, 0.55, 0.42])  # ký danh từng làm bếp (béo, áo vàng đất)

# ---------- A. mở ----------
shot('s01', dai=3.0, **PL(bongVach=dict(tu=-0.4)), may=[dict(t=0, vi=[0.4, 1.35, -0.25], nhin=[0.4, 1.35, -2.23], fov=58)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Vương Lâm cứu Trương Hổ bằng dẫn lực thuật. Nhưng Trương Hổ đã bổ rìu giết Lưu sư huynh, rồi bỏ trốn khỏi Hằng Nhạc — để lại cho cậu một tờ phù lạ.')])
shot('s02', dai=2.6, **PL(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 14: Tạp Vụ Xứ', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. xoá dấu ----------
shot('s03', dai=3.6, **PL(), nv=dict(vl=dict(ma=VL, hd=[dung([-1.4, 0.1], -100), dung([-1.4, 0.1], -100, t0=1.8, p=dict(handR=[-0.05, 0.95, 0.32], fingR='cam', head=[0.35, 0, 0]))], cam=PHU, nhin=[[0, [-3.5, 1.5, 0.0]], [1.8, 'nv:vl:tayP']], bieucam_co=dict(sad=0.7))),
     may=[cam(goc=25, xa=0.9, fov=30)], thoai=[nghi(0.3, 'Trương Hổ… người bạn đầu tiên của ta ở Hằng Nhạc. Vậy mà lại ra nông nỗi này.')])
shot('s04', dai=4.6, **PL(), hu=[dict(loai='to-linh-khi', nv='vl', tu=0.6, den=4.6, tu_vung=[0.0, 1.0, -1.0, 0.0], mau=[1, 0.35, 0.25])], nv=dict(vl=dict(ma=VL, hd=[tt([0.2, -0.9], 180, handR=[-0.05, 1.02, 0.42], fingR='cam', spine=[0.15, 0, 0])], cam=PHU, nhin=[[0, 'nv:vl:tayP']], bieucam=[[1.6, dict(surprised=0.5)], [3.0, dict(angry=0.4, sad=0.3)]])),
     may=[cam(bo='tayP', goc=-40, xa=0.55, cao=0.1, fov=32)], am=dict(sfx=[['huyen-ao', 0.6, 0.15, 3.5]]), thoai=[nghi(1.0, 'Nhìn thì giống phù thăm nhà… nhưng linh khí gấp bội. Lại còn một luồng khí nguy hiểm…')])
shot('s05', dai=3.0, **PL(), nv=dict(vl=dict(ma=VL, hd=[tt([0.2, -0.9], 180, handR=[-0.05, 1.0, 0.4], fingR='cam'), tt([0.2, -0.9], 180, t0=1.8, handR=[-0.2, 0.9, 0.15], fingR='cam')], cam=[['phu-do', 'rightHand', dict(pos=[0, 0.02, 0.03], den=2.0)], ['tui', 'leftHand', dict(pos=[0.02, -0.02, 0.05])]], bieucam_co=dict(angry=0.3))),
     may=[cam(goc=-25, xa=0.85, fov=30)], hu=[dict(loai='loe-diem', vi=[0.35, 0.92, -0.75], tu=2.0, mau='xam', co=0.12)], thoai=[nghi(0.2, 'Lần trước uống sương bừa, suýt mất mạng. Đồ của tiên nhân — không được dùng bừa.')])
shot('s06', dai=3.6, **PL(), nv=dict(vl=dict(ma=VL, hd=[dung([-0.2, 0.6], 80, p=dict(head=[0.45, 0, 0]))], bieucam_co=dict(sad=0.5, angry=0.2))), may=[dict(t=0, vi=[-1.4, 1.6, 1.8], nhin=[0.0, 1.2, 0.3], fov=42)],
     thoai=[nghi(0.3, 'Xác này không xử lý — với sức chân Trương Hổ, chưa chắc thoát nổi truy sát của phái.')])
shot('s07', dai=3.4, **PL(), nv=dict(vl=dict(ma=VL, hd=[tt([0.9, 0.6], 80, spine=[0.35, 0, 0], handL=[0.1, 0.75, 0.45], fingL='cam')], cam=[['tui', 'leftHand', dict(pos=[0.02, -0.02, 0.05])]])),
     hu=[dict(loai='hut-tui', nv='vl', tu_vi=[1.6, 0.2, 0.5], r=0.6, tu=0.6, den=2.4)], may=[dict(t=0, vi=[2.4, 1.45, 2.0], nhin=[1.1, 0.75, 0.55], fov=42)],
     am=dict(sfx=[['vut', 0.6, 0.4, 1.0]]), thoai=[dan(1.4, 'Túi trữ vật đủ chỗ cho cả một cái xác.')])
shot('s08', dai=3.0, **PL(cuaMo=False, den=False), nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[1.3, 0.4], huong=90, quy=0.01, p=dict(spine=[0.6, 0, 0], handR=[-0.1, 0.15, 0.5], fingR='palm'), dao=dict(handR=[0.12, 0, 0.05, 1.5])), di([1.3, 0.4], [-2.2, 0.0], 1.6, 3.0)])),
     hu=[dict(loai='den-dau', vi=[0.55, 0.78, -1.55])], may=[dict(t=0, vi=[0.8, 1.6, 2.1], nhin=[0.5, 0.6, 0.0], fov=44)], hk=dict(fade_ra=0.5))
shot('s09', dai=4.6, boicanh='khe-nui', gio='trang-dem', nv=dict(vl=dict(ma=VL, hd=[dung([-0.6, 0.0], 90), tt([-0.6, 0.0], 90, t0=1.2, handL=[0.15, 0.9, 0.5], fingL='cam', spine=[0.15, 0, 0])], cam=[['tui', 'leftHand', dict(pos=[0.02, -0.02, 0.05])]])),
     hu=[dict(loai='vat-bay', ten='bong-den', duong=[[1.6, 0.0, 0.9, 0.35], [2.8, 0.4, -4.0, 0.2]], cung=0.1, hien=1.6)], may=[dict(t=0, vi=[-4.2, 1.6, 3.6], nhin=[1.5, -0.8, -0.4], fov=44)],
     am=dict(nen=[['gio', 0.4]]), hk=dict(loc='saturate(0.75)'))
shot('s10', dai=3.0, boicanh='khe-nui', gio='trang-dem', nv=dict(vl=dict(ma=VL, hd=[dung([-0.6, 0.0], 90, p=dict(head=[0.4, 0, 0])), dung([-0.6, 0.0], -90, t0=2.2, tu_huong=90, xoay=0.6)], khong_chop=True, bieucam_co=dict(relaxed=0.2))),
     may=[cam(goc=-20, xa=0.8, fov=30)], am=dict(nen=[['gio', 0.35]]))
# ---------- C. mười lần thành mười ----------
HLV = [0.0, 0.0, 1.5]
shot('s11', dai=4.0, **MC(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.08, 0.6, 0.45], fingR='sword'))], nhin=[[0, HLV]], bieucam_co=dict(angry=0.3))),
     hu=[dict(loai='dan-luc', vat='ho-lo', vi=HLV, tu=0.3, len=0.8, cao=0.35, roi=2.2)], may=[dict(t=0, vi=[2.4, 1.3, 1.6], nhin=[0, 0.5, 0.8], fov=42)], hk=dict(fade_vao=0.35),
     thoai=[dan(0.3, 'Lần này trong mộng cảnh, cậu dành thời gian luyện dẫn lực thuật.')], am=dict(sfx=[['cop', 2.5, 0.2]]))
LAN = [[i * 0.5 + 0.1, i * 0.5 + 0.45] for i, ok in enumerate('1001010010') if ok == '1']
shot('s12', dai=5.0, **MC(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.08, 0.6, 0.45], fingR='sword'))], nhin=[[0, HLV]])),
     hu=[dict(loai='dan-luc', vat='ho-lo', vi=HLV, lan=LAN, cao=0.3)], may=[dict(t=0, vi=[2.4, 1.3, 1.6], nhin=[0, 0.5, 0.8], fov=42)], chu=[dict(text='4/10', kieu='goc', tu=0.2, den=5.0)],
     thoai=[nghi(0.3, 'Dẫn lực thuật phải tuỳ tâm mà động — mười lần thành mười. Lúc sinh tử mà không dùng ra được — mạnh mấy cũng vô ích.')], am=dict(sfx=[['cop', q[1], 0.15] for q in LAN]))
# ---------- D. khẩu quyết tầng hai ----------
shot('s13', dai=4.6, **PH(), hu=[BANP], nv=dict(vl=dict(ma=VL, hd=[ngoi([0.5, 0.45, 0.15], 180, p=dict(handR=[-0.1, 0.88, 0.35], handL=[0.1, 0.88, 0.35], fingR='cam', fingL='cam', spine=[0.25, 0, 0]))], cam=[['sach', 'leftHand', dict(pos=[0.05, 0, 0.05])]], nhin=[[0, 'nv:vl:tayT']])),
     may=[cam(goc=-30, xa=1.0, fov=32)], thoai=[dan(0.3, 'Ngoài tâm pháp từng tầng, sách còn chép hai khẩu quyết — đây mới là then chốt. Ngưng Khí mười lăm tầng: trừ tầng một tự luyện thành, mười bốn tầng sau đều cần khẩu quyết riêng để khai mở.')])
VLT = lambda **k: dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, **k)])
shot('s14', dai=4.6, **PH(), hu=[BANP, dict(loai='soi-khi', nv='vl', tu=0.3, soi=1.6, den=4.6)], nv=dict(vl=dict(VLT(), bieucam=[[0, dict(blink=1)], [2.6, dict(blink=1, angry=0.6)]])), cham=[[1.6, 4.0, 0.5]],
     may=[cam(bo='nguc', goc=40, xa=1.3, cao=0.1, fov=36)], am=dict(sfx=[['tim', 1.0, 0.3, 3.0], ['huyen-ao', 1.6, 0.2, 2.5]]))
shot('s15', dai=3.6, **PH(), hu=[BANP, dict(loai='soi-khi', nv='vl', tu=0, soi=0, tat=2.6, den=3.6)], nv=dict(vl=dict(VLT(), bieucam=[[0, dict(angry=0.7, sad=0.4)], [0.9, dict(surprised=0.4, aa=0.6)], [1.8, dict(sad=0.8, blink=0.6)], [2.7, dict(angry=1, aa=0.2)]])),
     may=[cam(goc=40, xa=0.75, fov=30)], hk=dict(rung=[[0, 0.02], [1.5, 0.02]]), thoai=[dan(0.2, 'Linh khí thiếu dần, tản mát khắp người — chua, tê, ngứa, đau… như cả thân thể bị đục nghìn lỗ thủng.')])
shot('s16', dai=3.6, **PH(), hu=[BANP, dict(loai='soi-khi', nv='vl', tu=0, soi=0, tat=0.3, den=1.6)], nv=dict(vl=dict(VLT(p=dict(spine=[0.55, 0, 0], head=[0.4, 0, 0])), bieucam_co=dict(sad=0.8, blink=0.7))),
     may=[cam(bo='nguc', goc=40, xa=1.2, fov=34)], am=dict(sfx=[['tim', 0.2, 0.2, 2.5]]))
shot('s17', dai=4.0, **PH(), hu=[BANP, dict(loai='vat', ten='sach', vi=[0.5, 0.76, -0.45], rot=[0, 0.3, 0])], may=[dict(t=0, vi=[0.55, 1.15, -0.2], nhin=[0.5, 0.76, -0.45], fov=30)],
     thoai=[dan(0.3, 'Khẩu quyết mỗi tầng — không phải lần nào cũng thành. Thiên tư, linh khí, cơ duyên đều quyết định. Có người một lần là mở. Có người mười lần, trăm lần…', to=0.8)])
shot('s18', dai=3.4, **PH(), hu=[BANP], nv=dict(vl=dict(VLT(p=dict(handR=[-0.05, 1.5, 0.15], fingR='palm', head=[-0.2, 0, 0])), bieucam=[[0, dict(sad=0.4, aa=0.4)], [1.6, dict(happy=0.5)]])), may=[cam(goc=40, xa=0.9, fov=30)],
     thoai=[nghi(0.3, 'Linh khí trong người ta chưa đủ. Tầng một vừa mới thành, không vội. Có linh tuyền — cứ tu tầng một tới cực hạn rồi hẵng mở.')])
shot('s19', dai=2.4, **MC(), hu=[dict(loai='soi-khi', nv='vl', tu=0, soi=0.3, tat=1.6, den=2.4)], nv=dict(vl=THIEN if False else dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), may=[cam(goc=30, xa=1.2, fov=34)],
     chu=[dict(text='Nửa tháng bên ngoài = ba tháng trong mộng', kieu='goc', tu=0.1, den=2.4)], thoai=[dan(0.2, 'Cậu không còn nhớ đã thử bao nhiêu lần.')], hk=dict(fade_vao=0.2))
shot('s19b', dai=2.2, **PH('sang', cuaSang='#f0e0b0'), hu=[BANP, dict(loai='soi-khi', nv='vl', tu=0, soi=0.2, tat=1.4, den=2.2)], nv=dict(vl=dict(VLT(), bieucam_co=dict(blink=1, angry=0.4))), may=[cam(goc=40, xa=1.2, fov=34)],
     chu=[dict(text='Nửa tháng bên ngoài = ba tháng trong mộng', kieu='goc', tu=0, den=2.2)])
shot('s20', dai=3.4, **PH('sang', cuaSang='#f0e0b0'), hu=[BANP], nv=dict(vl=dict(VLT(p=dict(spine=[0.3, 0, 0])), hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, p=dict(spine=[0.3, 0, 0])), dict(hd='toa-thien', t0=2.0, vi=[-0.9, -1.2], cao=0.48, huong=90, p=dict(head=[0, 0.9, 0]))],
     bieucam=[[0, dict(sad=0.5, happy=0.3)], [2.0, dict(surprised=0.7)]])), may=[cam(goc=40, xa=0.9, fov=30)], thoai=[noi('vl', 'vl', 0.3, 'Lại thất bại… tầng hai khó thật!')], am=dict(sfx=[['cop', 1.9, 0.15]]))
# ---------- E. Trương sư huynh áo đen ----------
shot('s21', dai=2.6, **PH('sang', cuaSang='#f0e0b0'), hu=[BANP], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90), dung([-0.3, -0.5], 90, t0=1.0)], nhin=[[0, [2.0, 1.4, 2.3]]], bieucam_co=dict(surprised=0.5))),
     may=[dict(t=0, vi=[1.6, 1.5, 1.6], nhin=[-0.6, 1.0, -0.8], fov=46)], thoai=[noi('tsh', None, 0.2, 'Vương sư đệ — ra gặp ta!', to=1.1)])
shot('s22', dai=4.0, **HV(), nv=dict(tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')], bieucam_co=dict(angry=0.2)), vl=dict(ma=VL, hd=[di([16.2, -2.6], VL_CUA, 0.3, 1.2), dung(VL_CUA, 0, t0=1.2)])),
     may=[dict(t=0, vi=[16.6, 0.9, -1.2], nhin=[16.0, 1.75, 0.3], fov=40)], chu=[dict(text='Trương sư huynh — nay áo đen', kieu='goc', tu=1.2, den=4.0)])
shot('s23', dai=3.4, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0)], nhin=[[0, 'nv:tsh']], bieucam=[[0.3, dict(surprised=0.8)], [2.0, dict(surprised=0.4)]]), tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')])),
     may=[dict(t=0, kieu='can', nv='vl', doi='tsh')], thoai=[nghi(0.5, 'Áo đen! Là người đưa ta tới Hằng Nhạc… Hồi ấy còn mặc áo trắng… mới mấy tháng đã lên áo đen!')])
shot('s24', dai=3.0, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0, 'om-quyen', p=dict(spine=[0.35, 0, 0]))]), tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')])), may=TD('vl', 'tsh'),
     thoai=[noi('vl', 'vl', 0.2, 'Vương Lâm bái kiến Trương sư huynh. Chúc mừng sư huynh lên áo đen.'), dan(None, 'Tím, đen, trắng, đỏ — áo đen là thực lực rất cao.', to=0.7)])
shot('s25', dai=4.6, **HV(), nv=dict(tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')], bieucam_co=dict(happy=0.2)), vl=dict(ma=VL, hd=[dung(VL_CUA, 0)])), may=TD('tsh', 'vl', mo='can'),
     thoai=[noi('tsh', 'tsh', 0.2, 'Tháng trước ta lên Ngưng Khí tầng năm. Nói ra cũng có chút liên quan tới ngươi — nếu không nhờ lúc đi tìm ngươi phát hiện ra cái phong nhãn kia, ta đã không đột phá nhanh thế.')])
shot('s26', dai=3.6, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0)], bieucam_co=dict(surprised=0.6)), tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')])), may=TD('vl', 'tsh'),
     thoai=[noi('vl', 'vl', 0.2, 'Trương sư huynh, cái phong nhãn hút người trên vách ấy… còn giúp tu luyện được?'), noi('tsh', 'tsh', None, 'Khi nào ngươi tới đỉnh tầng bốn, mở khẩu quyết tầng năm — cứ tới đó, tự khắc biết.')])
shot('s27', dai=5.0, **HV(), hu=[dict(loai='than-thuc', nv='tsh', tu=0.2)], nv=dict(tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')], nhin=[[0, 'nv:vl:nguc'], [1.2, 'nv:vl']], bieucam_co=dict(angry=0.2, sad=0.2)), vl=dict(ma=VL, hd=[dung(VL_CUA, 0)])), may=TD('tsh', 'vl', mo='can'),
     thoai=[noi('tsh', 'tsh', 0.8, 'Vương sư đệ, thiên tư ngươi bình thường, đó là điều không chọn được. Nhưng đã là nội môn đệ tử thì càng phải cố. Ta thấy trong người ngươi không có chút linh khí nào — rõ ràng chưa tới tầng một. Cả nội môn — chỉ còn mình ngươi chưa tới tầng một.')])
shot('s28', dai=3.0, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0), dung(VL_CUA, 0, 'om-quyen', t0=1.8, p=dict(spine=[0.3, 0, 0]))], bieucam=[[0, dict(surprised=0.7)], [0.5, dict(happy=0.4, sad=0.3)]]), tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')])),
     may=[dict(t=0, kieu='can', nv='vl', doi='tsh')], thoai=[nghi(0.2, 'Hắn… không nhìn ra? À — vừa thử khẩu quyết, linh khí tan sạch… tạm thời. Thế cũng tốt.'), noi('vl', 'vl', None, 'Lời dạy của sư huynh, đệ ghi lòng. Đệ nhất định tu luyện gấp bội.')])
shot('s29', dai=2.6, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0)]), tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')])), may=TD('vl', 'tsh'), thoai=[noi('vl', 'vl', 0.2, 'Không biết sư huynh tới đây — có việc gì ạ?')])
shot('s30', dai=3.6, **HV(), nv=dict(tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')], bieucam_co=dict(happy=0.3)), vl=dict(ma=VL, hd=[dung(VL_CUA, 0)])), may=TD('tsh', 'vl', mo='can'),
     thoai=[noi('tsh', 'tsh', 0.2, 'Cũng không có gì lớn. Ký danh ở Tạp Vụ Xứ mất tích — có người thấy hôm ấy ngươi từng tới đó. Ta tới hỏi một câu.')], am=dict(nhac='cang', nhac_to=0.3))
shot('s31', dai=4.6, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0, 'gai-dau')], bieucam_co=dict(happy=0.5)), tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')])), may=TD('vl', 'tsh'),
     thoai=[noi('vl', 'vl', 0.2, 'Chuyện đó đệ có nhớ. Bình thường đệ chẳng mấy khi tới Tạp Vụ Xứ. Nửa tháng trước đi ngang, tên ký danh đó buông lời hỗn láo với đệ, bị đệ dạy cho một trận. Chắc là nghĩ quẩn, sợ đệ tìm tới gây sự — nên tự bỏ trốn rồi.')])
S[-1]['nv']['vl']['hd'] = [dict(hd='gai-dau', vi=VL_CUA, huong=0)]
shot('s32', dai=3.6, **HV(), nv=dict(tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')], bieucam_co=dict(happy=0.35)), vl=dict(ma=VL, hd=[dung(VL_CUA, 0)])), may=[dict(t=0, kieu='can', nv='tsh', doi='vl')],
     thoai=[noi('tsh', 'tsh', 1.2, 'Một ký danh đáng ghét — chẳng đáng gì.')])
shot('s33', dai=5.0, **HV(), nv=dict(tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')]), vl=dict(ma=VL, hd=[dung(VL_CUA, 0)], bieucam=[[2.5, dict(sad=0.6)], [4.0, dict(sad=0.9, aa=0.3)]])), may=TD('tsh', 'vl'),
     thoai=[noi('tsh', 'tsh', 0.2, 'Hôm nay ta tới còn một việc. Chưởng môn với mấy vị sư thúc bàn với nhau — Tạp Vụ Xứ không nên để ký danh nắm, phải cử một nội môn đệ tử quản. Nhưng nội môn ai cũng bận tu luyện, không ai chịu đi.')])
shot('s34', dai=2.6, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0)], bieucam_co=dict(sad=0.8, happy=0.3)), tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')])), may=[dict(t=0, kieu='can', nv='vl', doi='tsh')],
     thoai=[noi('vl', 'vl', 0.2, 'Đệ hiểu rồi… là giao cho đệ.')])
shot('s35', dai=3.0, **HV(), nv=dict(tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'sau')], bieucam_co=dict(happy=0.5)), vl=dict(ma=VL, hd=[dung(VL_CUA, 0)])), may=TD('tsh', 'vl', mo='can'),
     thoai=[noi('tsh', 'tsh', 0.2, 'Thu dọn đi, hôm nay qua luôn. Tạp Vụ Xứ giờ loạn lắm — tới đó chỉnh đốn cho tốt.')])
shot('s36', dai=4.4, **HV(), nv=dict(tsh=dict(ma=TSH, hd=[dung(TSH_VI, 180, 'om-quyen'), dict(hd='dung-kiem', t0=1.6, duong=[[1.6, 16.0, 0.0, 0.3], [2.0, 16.0, 0.35, 0.3], [4.4, 30, 14, -8]], lech=60)]), vl=dict(ma=VL, hd=[dung(VL_CUA, 0)], nhin=[[0, 'nv:tsh'], [2.0, [24, 8, -4]]])),
     hu=[dict(loai='phi-kiem', duong=[[1.0, 16.0, -0.05, 0.3], [2.0, 16.0, 0.3, 0.3], [4.4, 30, 13.95, -8]], mau='trang', nam=True, co=1.4), dict(loai='truong-hong', a=[16.0, 0.6, 0.3], b=[30, 14.5, -8], tu=2.0, den=4.4), dict(loai='loe-diem', vi=[16.0, 0.15, 0.3], tu=1.0, mau='trang', co=0.5)],
     cham=[[0.6, 1.6, 0.5]], may=[dict(t=0, vi=[13.5, 1.4, 3.6], nhin=[16.0, 1.2, 0.0], fov=46, den=dict(nhin=[24, 8, -4], fov=52))], am=dict(sfx=[['keng', 1.0, 0.5], ['vut-nhanh', 2.0, 0.5, 1.0]]))
shot('s37', dai=3.6, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0)], nhin=[[0, [24, 10, -6]]], bieucam=[[0.8, dict(sad=0.7, aa=0.3)]])), may=[cam(goc=-30, xa=0.9, cao=-0.05, fov=30)],
     thoai=[nghi(0.5, 'Tạp Vụ Xứ — người đông mắt nhiều, dễ lộ bí mật. Việc lại nhiều, mất hết giờ tu luyện… Mà không đi cũng không được.')])
# ---------- F. báo thù (hài đen) ----------
shot('s38', dai=3.0, **HV(), nv=dict(vl=dict(ma=VL, hd=[dung(VL_CUA, 0), dung(VL_CUA, 0, t0=1.2, p=dict(spine=[-0.05, 0, 0.08]))], nhin=[[0, [20, 3, 2]], [0.6, [12, 3, 2]], [1.2, 'may']], bieucam=[[0, dict(sad=0.5)], [1.2, dict(happy=0.8, angry=0.3)]])),
     may=[cam(goc=-20, xa=0.75, fov=30)], thoai=[nghi(1.2, 'Cách duy nhất — làm Tạp Vụ Xứ hỏng bét. Để cả đám ký danh kéo nhau đi xin chưởng môn đổi người!')], am=dict(sfx=[['tach', 1.2, 0.3]]))
BAY = [dict(loai='vat-bay', ten=t, duong=[[t0, -6.0, 1.1, -2.3], [t0 + 0.7, x, 0.2, z]], cung=1.0, xoay=6, hien=t0) for t, t0, x, z in
       [('ghe-vat', 0.4, -8.5, 1.2), ('thung', 0.9, -7.2, 2.0), ('bat', 1.3, -5.0, 1.5), ('tui', 1.7, -8.0, 0.6), ('sach', 2.1, -6.6, 1.0), ('chan-bong', 2.5, -7.6, 1.6), ('thung', 3.0, -5.8, 2.2), ('binh-hoa', 3.4, -6.9, 0.8)]]
shot('s39', dai=4.6, **TVX(), hu=BAY, may=[dict(t=0, vi=[0.4, 1.8, 3.6], nhin=[-6.5, 0.8, -0.5], fov=46)], am=dict(sfx=[['go-duc', b['hien'] + 0.7, 0.4] for b in BAY] + [['keng', 1.9, 0.3]]))
KD3 = dict(k1=dict(ma='truong-ho', mau=KD_MAU[0], hd=[dung([-7.2, 1.2], 160)], nhin=[[0, [-6, 0.6, 0.9]]], bieucam_co=dict(surprised=0.6, sad=0.4)), k2=dict(ma='de-tu-hnp', mau=KD_MAU[1], hd=[dung([-6.4, 1.7], 170)], nhin=[[0, [-6, 0.6, 0.9]]], bieucam_co=dict(sad=0.7)),
           k3=dict(ma='nu-ky-danh', hd=[dung([-7.9, 1.9], 150)], nhin=[[0, 'nv:k1']], bieucam_co=dict(surprised=0.5)))
shot('s40', dai=3.6, **TVX(), hu=[DAM(30, tam=[-8, 4])], nv=KD3, **QC, may=[dict(t=0, vi=[-5.0, 1.5, 3.8], nhin=[-7.2, 1.3, 1.2], fov=42)], thoai=[noi('kd', 'k1', 0.3, 'Nó… nó quản Tạp Vụ Xứ thật à?', to=0.6)], am=dict(nen=[['dam-dong', 0.2]]))
shot('s41', dai=2.6, **TVX(), hu=[GHE], nv=dict(a=dict(ma='truong-ho', mau=KD_MAU[2], hd=[di([-7.0, 0.5], [-6.3, -0.9], 0, 0.8), dung([-6.3, -0.9], 30, t0=0.8, p=dict(spine=[0.3, 0, 0])), di([-6.3, -0.9], [-7.0, 0.6], 1.6, 2.4, lui=True)], bieucam=[[0, dict(happy=0.6)], [1.2, dict(surprised=1)]]),
     b=dict(ma='de-tu-hnp', mau=KD_MAU[3], hd=[di([-7.6, 0.6], [-6.9, -0.7], 0.1, 0.9), dung([-6.9, -0.7], 20, t0=0.9), di([-6.9, -0.7], [-7.6, 0.8], 1.7, 2.5)], bieucam=[[1.2, dict(surprised=1)]]), vl=dict(VL_GHE(), nhin=[[0, 'nv:a']], bieucam=[[1.0, dict(angry=1)]])),
     may=[dict(t=0, vi=[-3.2, 1.6, 1.6], nhin=[-6.2, 0.9, -1.0], fov=44)], am=dict(sfx=[['tach', 1.1, 0.4]]))
shot('s42', dai=4.6, **TVX(), hu=[GHE, DAM(80, tam=[-7.0, 3.6], r=3.4)], nv=dict(vl=dict(ma=VL, hd=[ngoi([-5.0, 0.7, -2.05], 0, p=dict(spine=[-0.2, 0, 0], footR=[-0.02, 0.62, 0.35]))], bieucam_co=dict(angry=0.3))), **QC,
     may=[dict(t=0, vi=[-0.6, 1.2, 2.6], nhin=[-5.6, 1.0, 0.4], fov=50)], thoai=[dan(0.3, 'Hơn trăm ký danh — mà chỉ mới là một phần. Mấy ngày tới còn người về bàn giao việc.')], am=dict(nen=[['dam-dong', 0.15]]))
shot('s43', dai=3.0, **TVX(), hu=[GHE], nv=dict(vl=dict(ma=VL, hd=[ngoi([-5.0, 0.7, -2.05], 0, p=dict(handR=[-0.2, 1.3, 0.45], fingR='chi'))], nhin=[[0, 'nv:bep']], bieucam_co=dict(angry=0.6)), bep=dict(BEP, hd=[dung([-6.2, 1.6], 160)])),
     may=[dict(t=0, kieu='can', nv='vl', doi='bep')], thoai=[noi('vl', 'vl', 0.3, 'Ngươi — từ nay chặt củi. Mỗi ngày năm trăm cân!')])
shot('s44', dai=3.4, **TVX(), hu=[DAM(30, tam=[-8, 4.5])], nv=dict(bep=dict(BEP, hd=[dung([-6.2, 1.6], 160, 'chap')], nhin=[[0, [-5.0, 1.2, -2.05]]], bieucam_co=dict(sad=1, aa=0.3)), vl=dict(VL_GHE())), **QC,
     may=[dict(t=0, kieu='can', nv='bep', doi='vl')], thoai=[noi('kd', 'bep', 0.2, 'Vương sư huynh… trước đệ làm ở bếp, chỉ biết nấu ăn… không biết chặt củi ạ…')])
shot('s45', dai=2.4, **TVX(), hu=[GHE], nv=dict(vl=dict(VL_GHE(), nhin=[[0, 'nv:bep']], bieucam_co=dict(angry=1, aa=0.5)), bep=dict(BEP, hd=[dung([-6.2, 1.6], 160)])), may=[cam(goc=-15, xa=0.7, fov=28)],
     thoai=[noi('vl', 'vl', 0.3, 'Tăng — một nghìn cân!', to=1.2)], am=dict(sfx=[['trong', 1.0, 0.6]]), hk=dict(va=[[1.0, 0.2]]))
shot('s46', dai=3.6, **TVX(), hu=[GHE], nv=dict(bep=dict(BEP, hd=[dung([-6.2, 1.6], 160), dict(hd='quy', t0=0.3, vi=[-6.0, 0.9], huong=160, quy=0.01, p=dict(handL=[0.2, 0.9, 0.35], handR=[-0.2, 0.9, 0.35], fingL='palm', fingR='palm'))], nhin=[[0, [-5.0, 1.2, -2.05]]], bieucam_co=dict(sad=1, aa=0.8)), vl=dict(VL_GHE())),
     may=[dict(t=0, vi=[-4.2, 1.2, 1.9], nhin=[-6.0, 0.7, 0.9], fov=40)], am=dict(sfx=[['cop', 0.5, 0.5]]),
     thoai=[noi('kd', 'bep', 0.6, 'Vương sư huynh, xin người rủ lòng thương! Đệ biết lỗi rồi, hồi đó không nên cười người… nhưng người cũng đừng công báo tư thù chứ… một nghìn cân đệ làm sao nổi… hay… năm trăm thôi ạ?')])
shot('s47', dai=3.0, **TVX(), hu=[DAM(60, tam=[-7, 3.5])], nv=KD3, **QC, may=[dict(t=0, vi=[-4.6, 1.6, 4.6], nhin=[-7.2, 1.2, 1.6], fov=44)],
     thoai=[dan(0.2, 'Họ đoán trước Vương Lâm sẽ làm khó. Nhưng không ngờ — đây đâu phải làm khó. Rõ ràng là trả thù.')])
KD_LOAN = dict(k1=dict(ma='truong-ho', mau=KD_MAU[0], hd=[tt([-7.0, 1.6], 170, handR=[-0.15, 1.7, 0.2], fingR='fist')], bieucam_co=dict(angry=1, aa=0.6)), k2=dict(ma='de-tu-hnp', mau=KD_MAU[1], hd=[tt([-6.2, 2.2], 190, handL=[0.15, 1.6, 0.25], fingL='fist')], bieucam_co=dict(angry=0.9)),
               k3=dict(ma='truong-ho', mau=KD_MAU[3], hd=[dung([-7.8, 2.4], 160, 'khoanh')], bieucam_co=dict(angry=0.7, happy=0.3)))
shot('s48', dai=4.0, **TVX(), hu=[DAM(60, tam=[-7, 4.0])], nv=KD_LOAN, **QC, may=[dict(t=0, vi=[-5.6, 1.4, 4.4], nhin=[-7.0, 1.4, 1.8], fov=42)], am=dict(nen=[['dam-dong', 0.35]]),
     thoai=[noi('kd', 'k1', 0.2, 'Anh em đừng nghe nó! Đi tìm trưởng lão đòi công đạo!', to=1.1), noi('kd2', 'k2', None, 'Phải! Đổi nội môn khác quản! Không đổi — quỳ mãi không dậy!', to=1.1), noi('kd3', 'k3', None, 'Cái đồ nhờ tự sát mới vào phái — mất mặt thật!')])
DI_RA = {f'd{i}': dict(ma=['truong-ho', 'de-tu-hnp', 'nu-ky-danh'][i % 3], mau=KD_MAU[i % 4], hd=[di([-8.5 + (i % 4) * 0.9, 1.0 + (i // 4) * 0.9], [4 + (i % 4) * 0.8, 0.6 + (i // 4) * 0.5], 0.2 * (i % 3), 4.0, chuky=0.55)]) for i in range(8)}
shot('s49', dai=4.0, **TVX(), hu=[DAM(12, tam=[-6.5, 2.4], r=1.5)], nv=DI_RA, **QC, may=[dict(t=0, vi=[-7.5, 2.4, 6.5], nhin=[-2.0, 1.0, 0.5], fov=48)], am=dict(nen=[['dam-dong', 0.4]]))
shot('s50', dai=3.6, **TVX(), hu=[GHE], nv=dict(vl=dict(ma=VL, hd=[ngoi([-5.0, 0.7, -2.05], 0, p=dict(spine=[-0.25, 0, 0], handL=[0.12, 1.62, -0.12], handR=[-0.12, 1.62, -0.12], fingL='palm', fingR='palm')), ngoi([-5.0, 0.7, -2.05], 0, t0=2.4, p=dict(spine=[-0.25, 0, 0], handL=[0.12, 1.62, -0.12], handR=[-0.35, 1.45, 0.3], fingR='palm'), dao=dict(handR=[0.06, 0, 0, 3]))],
     bieucam_co=dict(happy=0.9, relaxed=0.5))), may=[cam(goc=-30, xa=1.3, fov=34)], thoai=[nghi(0.3, 'Đi đi, đi mau. Các ngươi thành công thì chưởng môn nổi giận, đổi người khác — ta lại yên tâm tu luyện.')])
shot('s51', dai=3.4, **TVX(), hu=[DAM(10, tam=[-6.8, 2.0], r=1.6)], nv=dict(k1=dict(ma='truong-ho', mau=KD_MAU[2], hd=[dung([-6.2, 1.0], 150)], nhin=[[0, [5, 1.5, 1]], [1.4, [-5, 1.2, -2]]], bieucam_co=dict(sad=0.6)), k2=dict(ma='nu-ky-danh', hd=[dung([-7.1, 1.4], 170, 'chap')], nhin=[[0.4, [5, 1.5, 1]], [1.8, [-5, 1.2, -2]]], bieucam_co=dict(sad=0.5))),
     **QC, may=[dict(t=0, vi=[-4.4, 1.5, 3.8], nhin=[-6.6, 1.2, 1.0], fov=42)], thoai=[dan(0.3, 'Muốn đi lắm — nhưng nhỡ chuyện không thành, bỏ đi là đắc tội Vương Lâm hẳn.')])
shot('s52', dai=4.6, boicanh='chinh-vien', gio='trua', hu=[DAM(70, tam=[0, 2.0], r=3.0, hd='quy')], nv=dict(at=dict(ma='hoang-y-de-tu', mau=[0.35, 0.14, 0.45], hd=[di([0, -4.6], [0, -3.6], 1.6, 2.4), dung([0, -3.6], 0, t0=2.4), tt([0, -3.6], 0, t0=2.8, handR=[-0.55, 1.3, 0.35], fingR='palm'), di([0, -3.6], [0, -4.6], 3.6, 4.6)], bieucam_co=dict(angry=0.5))),
     quan_chung=16, quan_chung_mau=KD_MAU, may=[dict(t=0, vi=[6.5, 2.2, 7.5], nhin=[0, 1.2, -2.0], fov=46)], hk=dict(rung=[[2.9, 0.1]]),
     hu_them=None, am=dict(nen=[['dam-dong', 0.35]], sfx=[['gio-manh', 2.9, 0.6, 1.0]]))
S[-1].pop('hu_them'); S[-1]['hu'].append(dict(loai='cuon-gio', tam=[0, 0, 1.5], tu=2.9, den=3.8, r=3.0, cao=0.6))
shot('s53', dai=3.6, **TVX(), hu=[DAM(12, tam=[-6.8, 2.2], r=1.6)], nv={f'v{i}': dict(ma=['truong-ho', 'de-tu-hnp', 'nu-ky-danh'][i % 3], mau=KD_MAU[i % 4], hd=[di([4 + (i % 3) * 0.8, 0.8 + (i // 3) * 0.6], [-6.5 + (i % 3) * 0.8, 2.4 + (i // 3) * 0.7], 0, 3.6, chuky=0.75, p=dict(spine=[0.3, 0, 0]))], bieucam_co=dict(sad=0.9)) for i in range(6)},
     **QC, may=[dict(t=0, vi=[-6.5, 1.8, 6.5], nhin=[-1.5, 1.0, 1.0], fov=46)])
shot('s54', dai=3.0, **TVX(), hu=[GHE], nv=dict(vl=dict(ma=VL, hd=[ngoi([-5.0, 0.7, -2.05], 0, p=dict(spine=[0.1, 0, 0]))], nhin=[[0, [-6, 1, 2]], [1.6, [0, 2, 3]]], bieucam=[[0, dict(sad=0.6, angry=0.4)], [1.8, dict(happy=0.4, angry=0.4)]])), may=[cam(goc=-20, xa=0.75, fov=30)],
     thoai=[nghi(0.3, 'Không thành… Xem ra phải làm lớn hơn nữa.')])
shot('s55', dai=5.6, **TVX(), hu=[GHE, DAM(80, tam=[-6.5, 3.2], r=3.6)], nv=dict(vl=dict(ma=VL, hd=[ngoi([-5.0, 0.7, -2.05], 0), dung([-5.3, -1.95], 0, 'sau', t0=0.8, cao=0.25)], bieucam_co=dict(angry=0.5, happy=0.3))), **QC,
     may=[dict(t=0, vi=[-5.6, 0.7, 0.2], nhin=[-5.3, 1.75, -1.95], fov=44)],
     thoai=[noi('vl', 'vl', 1.0, 'Những đứa từng lén mỉa ta — nghe cho rõ đây. Tiểu gia hôm nay tới đây là để báo thù. Ai không phục — đi tìm trưởng lão! Ai mà đuổi được ta khỏi Tạp Vụ Xứ — ta còn cảm ơn nó!', to=1.1)])
KD_QUY = lambda t0: {**{k: {**v, 'hd': [v['hd'][0], dict(hd='quy', t0=t0 + i * 0.25, vi=v['hd'][0]['vi'], huong=v['hd'][0]['huong'], quy=0.01, p=dict(spine=[0.7, 0, 0], head=[0.3, 0, 0], handL=[0.15, 0.2, 0.45], handR=[-0.15, 0.2, 0.45], fingL='palm', fingR='palm'))]} for i, (k, v) in enumerate(KD3.items())}}
shot('s56', dai=3.0, **TVX(), hu=[DAM(60, tam=[-7, 4.0], hd='quy', t0=0.8, lech=1.2)], nv=KD_QUY(0.2), **QC, may=[dict(t=0, vi=[-4.8, 1.5, 4.2], nhin=[-7.2, 0.9, 1.6], fov=44)],
     thoai=[noi('kd', 'k1', 0.5, 'Vương sư huynh, người đại nhân đại lượng, tha cho chúng đệ!', to=1.1)], am=dict(sfx=[['cop', 0.3, 0.4], ['cop', 0.6, 0.3], ['cop', 1.0, 0.3]]))
shot('s57', dai=3.0, **TVX(), hu=[DAM(60, tam=[-7, 4.0], hd='quy')], nv=KD_QUY(-5), **QC, may=[dict(t=0, vi=[-6.0, 0.8, 3.6], nhin=[-7.2, 0.6, 1.5], fov=40)],
     thoai=[noi('kd2', 'k2', 0.2, 'Hồi đó chúng đệ mắt chó mù, người tha cho chúng đệ đi! Đệ… đệ dập đầu cho người!'), noi('kd3', 'k3', None, 'Vương sư huynh, bọn họ nói xấu người chứ đệ chưa từng! Đệ còn bênh người nữa!')])
shot('s58', dai=4.6, **TVX(), hu=[GHE, DAM(90, tam=[-6.5, 3.2], r=3.6, hd='quy')], nv=dict(vl=dict(ma=VL, hd=[dung([-5.3, -1.95], 0, 'sau', cao=0.25)], bieucam_co=dict(happy=0.5, angry=0.3, surprised=0.2))), **QC,
     may=[dict(t=0, vi=[-10.0, 2.6, 6.0], nhin=[-5.5, 1.0, -0.5], fov=46, den=dict(vi=[-10.8, 3.0, 6.8]))], chu=[dict(text='Tập sau: Hắc Tâm Vương', kieu='giua', tu=3.2, den=4.6)], hk=dict(fade_ra=0.5),
     am=dict(nen=[['dam-dong', 0.3]], nhac='lang', nhac_to=0.4))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-14', tieu_de='Tiên Nghịch — Tập 14: Tạp Vụ Xứ', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
