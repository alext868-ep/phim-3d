# Sinh shot Tập 12 "Mười mây" (Chương 23–24) theo kich-ban/tap-12.md. Chạy: python shot/tap-12/_viet.py
# Bối cảnh: 'trong-nha' (gian Hoả viện: giường [-0.9,·,-1.2], bàn [0.5,·,-0.5]) · 'mong-canh' (B43 mới) · 'suoi-nui' (đêm) · 'rung' + giàn hồ lô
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
VL = 'vuong-lam-15t-ao-do'
PH = lambda gio='dem', **bc: dict(boicanh='trong-nha', gio=gio, bc={'cuaSang': '#2a3048', 'den': False, **bc})
BAN = dict(loai='ban', vi=[0.5, 0, -0.5], w=1.0, d=0.6, h=0.72)
DEN = dict(loai='den-dau', vi=[0.75, 0.74, -0.55])
MC = dict(boicanh='mong-canh', gio='dem')
CHAU = lambda ten='hat-chau-10': [[ten, 'rightHand', dict(pos=[0, 0.03, 0.02])]]
VLB = lambda **k: dict(ma=VL, hd=[ngoi([0.5, 0.45, 0.15], 180, **k)])
VLG = lambda **k: dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.6], 90, **k)])
RAN = lambda tu: dict(loai='ran-kinh', tu=tu)
VAO = dict(fade_vao=0.35)  # chớp nhẹ chuyển cảnh vào mộng

# ---------- A ----------
shot('s01', dai=3.0, **PH(), hu=[BAN, DEN, dict(loai='vat', ten='bat', vi=[-0.2, 0.06, -0.75], co=1.2), dict(loai='vat', ten='hat-chau-10', vi=[-0.2, 0.09, -0.75]), dict(loai='loe-diem', vi=[-0.2, 0.12, -0.75], tu=0.6, mau='trang', co=0.15)],
     may=[dict(t=0, vi=[-0.02, 0.42, -0.6], nhin=[-0.2, 0.08, -0.75], fov=30)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Uống sương bừa, Vương Lâm suýt nổ tung. Cậu tán công, tình cờ đẩy được độc dược ra khỏi người… và hạt châu có đám mây thứ mười.')])
shot('s02', dai=2.6, **PH(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 12: Mười mây', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. thử mọi cách ----------
shot('s03', dai=3.4, **PH(), hu=[BAN, DEN, dict(loai='vat', ten='bat', vi=[-0.2, 0.06, -0.75], co=1.2)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.9, -1.0], huong=180, cao=0.48, nghieng=True), ngoi([-0.9, 0.48, -0.6], 90, t0=0.8, p=dict(handL=[0.4, 1.6, 0.1], handR=[-0.4, 1.6, 0.1], fingL='fist', fingR='fist')), tt([-0.3, -0.4], -140, t0=2.2, spine=[0.7, 0, 0], handR=[-0.05, 0.3, 0.45], fingR='cam')])),
     may=[dict(t=0, vi=[0.9, 1.3, 0.8], nhin=[-0.6, 0.6, -0.9], fov=44)])
shot('s04', dai=3.6, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(VLB(p=dict(handR=[-0.02, 1.05, 0.35], handL=[0.05, 1.02, 0.35], fingR='cam', fingL='sword')), cam=CHAU(), nhin=[[0, 'nv:vl:tayP']], bieucam=[[2.2, dict(happy=1, surprised=0.4)]])),
     may=[cam(bo='tayP', goc=-20, xa=0.45, cao=0.08, fov=28)], thoai=[nghi(2.2, 'Mười!')])
shot('s05', dai=3.4, boicanh='suoi-nui', gio='dem', nv=dict(vl=dict(ma=VL, hd=[di([-6, 4.6], [-1.0, 3.4], 0, 1.6, chuky=0.6), dict(hd='mu-nuoc', t0=1.6, vi=[-1.0, 3.2], huong=180, chuky=0.8)], cam=[['bat', 'rightHand', dict(pos=[0.05, 0, 0.05])]])),
     may=[dict(t=0, vi=[2.4, 1.5, 6.5], nhin=[-1.5, 0.6, 2.8], fov=46)], am=dict(nen=[['suoi', 0.25], ['de', 0.1]]))
shot('s06', dai=3.6, **PH(), hu=[BAN, DEN, dict(loai='vat', ten='bat', vi=[0.45, 0.76, -0.45], co=1.6)], nv=dict(vl=dict(VLB(p=dict(handR=[-0.02, 1.5, 0.15], fingR='cam', head=[-0.3, 0, 0])), cam=[['bat', 'rightHand', dict(pos=[0.05, 0, 0.05])]], bieucam=[[0.8, dict(blink=1)], [2.2, dict(angry=0.3, sad=0.3)]])),
     may=[cam(goc=-25, xa=0.9, fov=32)], thoai=[noi('vl', 'vl', 2.4, 'Chẳng khác gì mọi lần…')])
shot('s07', dai=3.2, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(VLB(p=dict(handR=[-0.02, 1.42, 0.12], fingR='cam')), cam=CHAU(), bieucam=[[0.3, dict(angry=0.7, aa=0.5)], [1.6, dict(sad=0.4)]])), may=[cam(goc=-20, xa=0.6, fov=28), dict(t=1.6, vi=dict(nv='vl', bo='tayP', goc=-10, xa=0.4, cao=0.06), nhin=dict(nv='vl', bo='tayP'), fov=26)],
     am=dict(sfx=[['tach', 0.5, 0.3]]))
S[-1]['hu'] = [BAN, DEN, dict(loai='vet-mau', a=[0.45, 0], b=[0.5, 0], n=1)] if False else [BAN, DEN]
shot('s08', dai=3.4, **PH(), hu=[BAN, DEN, dict(loai='vat', ten='hat-chau-10', vi=[0.45, 0.76, -0.45])], nv=dict(vl=dict(ma=VL, hd=[tt([0.5, 0.2], 180, handL=[0.12, 1.65, 0.3], handR=[-0.12, 1.65, 0.3], fingL='cam', fingR='cam', spine=[-0.15, 0, 0])], cam=[['bat', 'rightHand', dict(pos=[0.1, 0, 0.05])]], bieucam_co=dict(angry=0.7))),
     may=[cam(goc=-30, xa=1.3, fov=34)], thoai=[nghi(0.3, 'Có mười mây rồi — bên trong có khi đã khác…')])
shot('s09', dai=2.4, **PH(), hu=[BAN, DEN, dict(loai='vat', ten='hat-chau-10', vi=[0.45, 0.76, -0.45]), dict(loai='bui-no', vi=[0.45, 0.8, -0.45], tu=0.35, co=0.3, mau=[0.85, 0.8, 0.75]), dict(loai='tia-lua', vi=[0.45, 0.8, -0.45], tu=0.35, mau='trang', n=40, co=0.35)],
     nv=dict(vl=dict(ma=VL, hd=[tt([0.5, 0.2], 180, handL=[0.12, 1.65, 0.3], handR=[-0.12, 1.65, 0.3], fingL='cam', fingR='cam'), tt([0.5, 0.2], 180, t0=0.2, handL=[0.1, 0.85, 0.5], handR=[-0.1, 0.85, 0.5], fingL='cam', fingR='cam', spine=[0.4, 0, 0])])), cham=[[0.3, 1.2, 0.35]],
     may=[dict(t=0, vi=[0.85, 0.95, -0.15], nhin=[0.45, 0.8, -0.45], fov=34)], hk=dict(va=[[0.35, 0.7]]), am=dict(sfx=[['keng', 0.35, 0.4], ['tach', 0.38, 0.8]]))
shot('s10', dai=2.6, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[tt([0.5, 0.2], 180, handR=[-0.3, 1.2, 0.3], fingR='palm', handL=[0.1, 1.0, 0.35], fingL='cam'), tt([0.5, 0.2], 180, t0=1.6, handL=[0.5, 1.3, 0.1], fingL='palm')], bieucam_co=dict(angry=0.6, sad=0.5))),
     may=[cam(goc=-25, xa=0.9, fov=32)], thoai=[noi('vl', 'vl', 0.2, 'Hai hồ lô sương… phí công!')], am=dict(sfx=[['cop', 2.0, 0.2]]))
# ---------- C. giấc mộng lạ ----------
shot('s11', dai=3.4, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(VLG(), hd=[ngoi([-0.9, 0.48, -0.6], 90), ngoi([-0.9, 0.48, -0.6], 90, t0=1.6, p=dict(handR=[-0.02, 1.02, 0.35], fingR='cam', spine=[0.25, 0, 0]))], cam=CHAU(), nhin=[[1.6, 'nv:vl:tayP']])),
     may=[dict(t=0, vi=[0.7, 1.2, 0.4], nhin=[-0.8, 0.8, -0.7], fov=42)])
shot('s12', dai=4.0, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(VLG(p=dict(handR=[-0.02, 1.02, 0.35], fingR='cam', spine=[0.25, 0, 0])), cam=CHAU(), nhin=[[0, 'nv:vl:tayP']], bieucam=[[0.6, dict(blink=0.5)], [1.6, dict(blink=0.2)], [2.6, dict(blink=0.8, relaxed=0.5)]])),
     may=[cam(goc=25, xa=0.75, fov=30)], hk=dict(loc='blur(0px)'), thoai=[nghi(0.6, 'Vừa ngủ dậy… sao lại buồn ngủ thế này?')])
shot('s13', dai=2.4, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.6], 90), dict(hd='nam-ngat', t0=0.6, vi=[-0.2, -0.5], huong=90)], cam=CHAU())), may=[dict(t=0, vi=[0.8, 1.1, 0.6], nhin=[-0.4, 0.5, -0.6], fov=44)], hk=dict(fade_ra=0.6), am=dict(sfx=[['huyen-ao', 0.6, 0.3, 1.8]]))
MCV = lambda **k: dict(ma=VL, hd=[dung([0, 0], 0, **k)])
shot('s14', dai=6.0, **MC, nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 0), dung([0, 0], 120, t0=1.2, tu_huong=0, xoay=1.6), dung([0, 0], 240, t0=3.0, tu_huong=120, xoay=1.6), dung([0, 0], 360, t0=4.6, tu_huong=240, xoay=1.2)], nhin=[[0, [0, 3, -6]]])),
     may=[dict(t=0, vi=[0.6, 1.2, 4.2], nhin=[0, 1.2, 0], fov=46, den=dict(nhin=[0, 5.5, -3], fov=52))], hk=VAO, thoai=[dan(0.8, 'Cậu tới một nơi không có bờ bến. Không mặt trời, không trăng sao — chỉ có vô số thứ phát sáng quanh mình.')], am=dict(sfx=[['huyen-ao', 0, 0.25, 6]], nhac='huyen', nhac_to=0.3))
shot('s15', dai=3.6, **MC, nv=dict(vl=dict(ma=VL, hd=[tt([0, 0], 0, handR=[-0.08, 1.45, 0.22], fingR='palm')], nhin=[[0, [1, 2, 3]], [1.6, [-1, 1.5, 3]]], bieucam_co=dict(surprised=0.4))), may=[cam(goc=10, xa=0.75, fov=30)],
     thoai=[nghi(0.3, 'Mình biết đây là mơ… nhưng đầu óc lại tỉnh thế này. Sao mình lại ở đây?')])
shot('s16', dai=4.0, **MC, nv=dict(vl=dict(ma=VL, hd=[di([-3, 0], [0, 0], 0, 1.6), dung([0, 0], 90, t0=1.6, p=dict(spine=[0, 0, 0.25])), di([0, 0], [2.6, 0], 2.4, 4.0)])), hu=[dict(loai='loe-diem', vi=[0.4, 1.55, 0.2], tu=1.2, mau='lam', co=0.25)],
     may=[dict(t=0, vi=[0, 1.5, 4.5], nhin=[0, 1.2, 0], fov=46)], thoai=[nghi(2.4, 'Tỉnh dậy bằng cách nào?')])
shot('s17', dai=3.0, **MC, nv=dict(vl=dict(ma=VL, hd=[tt([1.5, 0.5], -60, spine=[0.6, 0, 0], handL=[0.18, 0.62, 0.35], handR=[-0.18, 0.62, 0.35])], bieucam_co=dict(sad=0.7, aa=0.4))), may=[cam(goc=-20, xa=1.5, fov=36)], hk=dict(toc=[0, 0.6, 0.5, 0.5]))
shot('s18', dai=2.6, **MC, nv=dict(vl=dict(ma=VL, hd=[tt([1.5, 0.5], -60, spine=[0.7, 0, 0], handL=[0.05, 1.25, 0.2], handR=[-0.05, 1.25, 0.2], fingL='fist', fingR='fist')], bieucam_co=dict(angry=0.9, aa=0.8))), hu=[RAN(0.2)],
     may=[dict(t=0, vi=[3.5, 1.3, 2.8], nhin=[1.5, 1.0, 0.5], fov=44)], hk=dict(rung=[[0.2, 0.3]], loe=[[1.6, 1.0]]), am=dict(sfx=[['gio-manh', 0.2, 0.5, 1.5], ['no', 1.5, 0.3]]))
shot('s19', dai=2.4, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam-ngat', vi=[-0.2, -0.5], huong=90), dict(hd='ngoi-bet', t0=0.4, vi=[-0.2, -0.5], huong=90)], bieucam=[[0.4, dict(surprised=0.8, aa=0.5)]])), may=[dict(t=0, vi=[0.8, 1.0, 0.6], nhin=[-0.3, 0.5, -0.5], fov=44)],
     hk=dict(fade_vao=0.2), thoai=[nghi(1.2, 'Cuối cùng… cũng tỉnh.')])
shot('s20', dai=4.4, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-0.2, -0.5], huong=90, p=dict(handR=[-0.05, 1.0, 0.4], fingR='cam'))], cam=CHAU('hat-chau-so'), nhin=[[0, 'nv:vl:tayP']], bieucam=[[0.8, dict(surprised=0.9)]])),
     may=[cam(bo='tayP', goc=-20, xa=0.4, cao=0.08, fov=26)], am=dict(sfx=[['chuong-cao', 0.8, 0.15, 2.0]], nhac='huyen', nhac_to=0.3))
shot('s21', dai=4.6, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(VLB(p=dict(handR=[-0.02, 1.15, 0.3], fingR='cam', spine=[0.15, 0, 0])), cam=CHAU('hat-chau-so'), nhin=[[0, 'nv:vl:tayP']], bieucam=[[0, dict(angry=0.3)], [3.0, dict(surprised=0.6)]])),
     may=[cam(goc=-25, xa=0.75, fov=30)], thoai=[nghi(0.3, 'Chữ này lạ quá… Có vẻ là chữ số. Không mang nghĩa gì cả. Giấc mơ vừa rồi… chẳng lẽ là do hạt châu?')])
# ---------- D. thí nghiệm nhảy ----------
shot('s22', dai=3.4, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.9, -1.0], huong=180, cao=0.48), dict(hd='nam', t0=1.0, vi=[-0.9, -1.0], huong=180, cao=0.48, nghieng=True), dict(hd='nam', t0=2.0, vi=[-0.9, -1.0], huong=180, cao=0.48)], bieucam=[[0, dict(blink=1)], [2.2, dict(blink=0, angry=0.3)]])),
     may=[dict(t=0, vi=[0.2, 1.6, -0.2], nhin=[-0.9, 0.5, -1.0], fov=42)], thoai=[nghi(2.2, 'Giờ tỉnh táo quá, ngủ sao nổi…')])
shot('s23', dai=3.0, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(VLG(p=dict(handR=[-0.02, 1.05, 0.35], fingR='cam', spine=[0.2, 0, 0])), cam=CHAU('hat-chau-so'), nhin=[[0, 'nv:vl:tayP']], khong_chop=True, bieucam=[[1.6, dict(blink=0.6)]])),
     may=[cam(goc=25, xa=0.75, fov=30)], thoai=[nghi(0.2, 'Lúc nãy… là nhìn hạt châu rồi tự nhiên buồn ngủ.')], hk=dict(fade_ra=0.4))
shot('s24', dai=3.4, **MC, nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 20), tt([0, 0], 20, t0=1.2, handR=[-0.02, 1.45, 0.2], fingR='cam')], bieucam=[[2.2, dict(happy=0.5)]])), may=[cam(goc=20, xa=1.6, fov=36)], hk=VAO)
shot('s25', dai=5.0, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='nhay', vi=[0, 0], huong=20, cao_dan=[0.15, 0.75], so=6, chuky=0.75)])), cham=[[3.75, 4.6, 0.4]],
     may=[dict(t=0, vi=[2.2, 1.2, 3.0], nhin=[0, 1.2, 0], fov=44)], am=dict(sfx=[['cop', 0.7, 0.3], ['cop', 1.45, 0.3], ['cop', 2.2, 0.35], ['cop', 2.95, 0.35], ['cop', 3.7, 0.4], ['cop', 4.7, 0.5]]))
shot('s26', dai=2.4, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[0, 0], huong=20, quy=0.3, p=dict(spine=[0.5, 0, 0]))], bieucam_co=dict(sad=0.7, aa=0.4))), hu=[RAN(0.6)], may=[dict(t=0, vi=[2.2, 1.2, 3.0], nhin=[0, 0.8, 0], fov=44)], hk=dict(rung=[[0.6, 0.2]], loe=[[1.6, 1.0]]))
shot('s27', dai=3.4, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[dung([0.3, 0.6], 20), dict(hd='nhay', t0=0.8, vi=[0.3, 0.6], huong=20, cao=0.95, chuky=1.1), dung([0.3, 0.6], 20, t0=1.9)])), may=[dict(t=0, vi=[1.8, 1.3, 2.4], nhin=[0.3, 1.5, 0.4], fov=46)], hk=dict(va=[[1.8, 0.4]]),
     am=dict(sfx=[['cop', 1.8, 0.6]]))
shot('s28', dai=3.0, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[dung([0.3, 0.6], 20), tt([0.3, 0.6], 20, t0=1.8, handL=[0.05, 1.5, 0.15], handR=[-0.05, 1.52, 0.15], fingL='palm', fingR='palm')], bieucam=[[0, dict(surprised=1)], [1.0, dict(happy=1, aa=0.6)], [1.8, dict(happy=0.8)]])),
     may=[cam(goc=-20, xa=0.8, fov=30)])
shot('s29', dai=4.6, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[di([0.3, 0.6], [-0.6, 1.4], 0, 1.2), di([-0.6, 1.4], [0.8, 1.2], 1.4, 2.8), di([0.8, 1.2], [0.0, 0.5], 3.0, 4.6)], bieucam=[[0, dict(angry=0.3)], [1.6, dict(sad=0.5)], [3.0, dict(surprised=0.4)]])),
     may=[dict(t=0, vi=[1.5, 1.5, 2.8], nhin=[0.2, 1.1, 0.6], fov=46)], thoai=[nghi(0.2, 'Nếu chỉ để rèn thân thể trong mơ — thì vô dụng. Không đúng. Hạt châu hút bao nhiêu linh dịch mới có đám mây thứ mười — không thể chỉ có thế…')])
# ---------- E. thời gian ----------
shot('s30', dai=3.4, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[dung([0.0, 0.5], 160)], bieucam=[[0.3, dict(surprised=1)]], khong_chop=True)), may=[cam(goc=-15, xa=0.85, fov=32), dict(t=0.8, vi=dict(nv='vl', bo='dau', goc=-15, xa=0.85), nhin=dict(nv='vl', bo='dau'), fov=32, den=dict(fov=30))],
     thoai=[noi('vl', 'vl', 0.8, 'Chẳng lẽ là… thời gian?', to=0.8)])
shot('s31', dai=3.6, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[tt([0.0, 0.5], 160, handR=[-0.1, 1.0, 0.3], fingR='fist')], cam=CHAU('hat-chau-so'), nhin=[[0, 'nv:vl:tayP']], bieucam_co=dict(angry=0.5, happy=0.4))), hk=dict(rung=[[0, 0.02], [1, 0.02]]),
     may=[cam(goc=-20, xa=0.8, fov=30)], thoai=[nghi(0.3, 'Nếu thật sự liên quan tới thời gian… thì Thiết Trụ ta thiên tư có kém mấy — cũng nhất định thành tiên nhân!')], am=dict(nhac='lang', nhac_to=0.35))
shot('s32', dai=4.0, **PH(), hu=[BAN, DEN, dict(loai='vat', ten='bat', vi=[0.3, 0.76, -0.45], co=0.7)], nv=dict(vl=dict(VLB(p=dict(handR=[-0.02, 1.0, 0.35], fingR='cam')), cam=CHAU('hat-chau-so'), nhin=[[0, [0.75, 0.85, -0.55]]])),
     may=[dict(t=0, vi=[1.2, 1.1, 0.4], nhin=[0.6, 0.85, -0.5], fov=36)], thoai=[dan(0.3, 'Cậu không có đồng hồ cát. Cậu lấy ngọn đèn dầu làm đồng hồ.')])
shot('s33', dai=3.0, **PH(), hu=[BAN, dict(loai='den-dau', vi=[0.75, 0.74, -0.55])], may=[dict(t=0, vi=[1.0, 0.95, -0.3], nhin=[0.75, 0.82, -0.55], fov=30)], hk=dict(toc=[0, 2.0, 0.5, 0.5], fade_ra=0.8), thoai=[dan(0.3, 'Một đèn đầy dầu — cháy hơn hai canh giờ.')])
shot('s34', dai=3.0, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(VLB(p=dict(handR=[-0.02, 1.0, 0.35], fingR='cam')), cam=CHAU('hat-chau-so'), nhin=[[0, 'nv:vl:tayP']])), may=[cam(goc=25, xa=0.8, fov=30)], hk=dict(fade_ra=0.5))
shot('s35', dai=5.6, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), may=[cam(goc=20, xa=1.8, cao=0.3, fov=38)], hk=VAO,
     chu=[dict(text='nửa canh giờ', kieu='giua', tu=0.4, den=1.3), dict(text='một canh giờ', kieu='giua', tu=1.3, den=2.2), dict(text='năm canh giờ', kieu='giua', tu=2.2, den=3.1), dict(text='mười canh giờ', kieu='giua', tu=3.1, den=4.1), dict(text='HAI MƯƠI LĂM CANH GIỜ', kieu='giua', tu=4.1, den=5.6)],
     thoai=[dan(0.4, 'Nửa canh giờ. Một canh giờ. Năm. Mười. Hai mươi lăm canh giờ!')])
shot('s36', dai=2.4, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)])), hu=[RAN(0.3)], may=[cam(goc=20, xa=1.8, cao=0.3, fov=38)], hk=dict(rung=[[0.3, 0.2]], loe=[[1.6, 1.0]]))
shot('s37', dai=4.4, **PH(), hu=[BAN, dict(loai='den-dau', vi=[0.75, 0.74, -0.55])], nv=dict(vl=dict(VLB(), nhin=[[0.6, [0.75, 0.85, -0.55]]], bieucam=[[0.6, dict(surprised=0.8)]])), may=[dict(t=0, vi=[1.15, 1.05, -0.05], nhin=[0.7, 0.85, -0.5], fov=34)], hk=dict(fade_ra=1.2, fade_vao=0.2),
     am=dict(sfx=[['vut-nhanh', 3.0, 0.15, 0.3]]))
shot('s38', dai=5.0, **PH(), hu=[BAN], nv=dict(vl=dict(ma=VL, hd=[ngoi([0.5, 0.45, 0.15], 180), tt([0.5, 0.35], 180, t0=0.6, handR=[-0.02, 1.25, 0.2], handL=[0.05, 1.22, 0.2], fingR='cam', fingL='cam')], cam=CHAU('hat-chau-so'), bieucam_co=dict(happy=0.9, sad=0.3))),
     may=[cam(goc=-20, xa=0.9, fov=32)], thoai=[noi('vl', 'vl', 0.8, 'Mười lần! Trong mộng cảnh — thời gian gấp mười lần bên ngoài!'), dan(None, 'Lần đầu tiên, cậu thấy chắc chắn trên con đường tu tiên.')], am=dict(nhac='lang', nhac_to=0.45))
shot('s39', dai=3.6, **PH('sang', cuaSang='#f0e0b0'), hu=[BAN], nv=dict(vl=dict(ma=VL, hd=[dung([0.4, 0.4], 80), di([0.4, 0.4], [0.5, 2.2], 2.2, 3.6)], nhin=[[0, [2.4, 1.5, -0.9]]])), may=[dict(t=0, vi=[-0.6, 1.5, 1.6], nhin=[1.2, 1.3, -0.4], fov=44)],
     chu=[dict(text='Mặt trời đã lên ba sào', kieu='goc', tu=0.2, den=3.6)], thoai=[nghi(0.4, 'Ban ngày mà dùng châu trong phái — lỡ có người vô tình thấy, ta không giữ nổi nó.')])
# ---------- F. quy luật mộng cảnh ----------
shot('s40', dai=3.6, **PH(), hu=[BAN, DEN, dict(loai='vat', ten='ho-lo', vi=[0.3, 0.74, -0.45]), dict(loai='vat', ten='ho-lo', vi=[0.5, 0.74, -0.6]), dict(loai='loe-diem', vi=[0.3, 0.9, -0.45], tu=1.0, mau='lam', co=0.3)],
     nv=dict(vl=dict(VLB(p=dict(handR=[-0.05, 0.95, 0.5], fingR='cam', spine=[0.35, 0, 0])), cam=CHAU('hat-chau-so'))), may=[dict(t=0, vi=[1.0, 1.15, 0.3], nhin=[0.4, 0.85, -0.45], fov=36)], thoai=[dan(0.3, 'Nước suối ngâm châu — cậu gọi là linh tuyền.')])
shot('s41', dai=3.4, **PH(), hu=[BAN, DEN, dict(loai='day-treo', a=[0.5, 1.1, 2.4], b=[-0.75, 0.75, -0.6])], nv=dict(vl=dict(VLG(p=dict(handL=[0.1, 0.9, 0.35], fingL='fist')), nhin=[[0, [0.5, 1.1, 2.4]]])),
     may=[dict(t=0, vi=[1.4, 1.5, 0.6], nhin=[-0.2, 0.9, 0.6], fov=46)], thoai=[nghi(0.6, 'Cửa mà mở — ta biết ngay.')])
shot('s42', dai=5.6, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], bieucam_co=dict(blink=1))), hu=[dict(loai='to-linh-khi', nv='vl', tu=0.3, den=5.6, tu_vung=[-5, 5, -5, 5], mau=[0.75, 0.85, 1])], cham=[[1.0, 4.6, 0.5]],
     may=[cam(goc=30, xa=1.5, cao=0.2, fov=36)], hk=VAO, thoai=[dan(0.4, 'Có một điều cậu không hề biết…')], am=dict(sfx=[['huyen-ao', 0.6, 0.2, 4.5]]))
shot('s43', dai=3.6, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.05, 0.45, 0.25], fingR='palm'))], bieucam=[[0.4, dict(surprised=0.5)], [1.4, dict(happy=0.7)]])), may=[cam(goc=20, xa=0.9, fov=30)],
     thoai=[nghi(0.5, 'Linh khí trong nước tan hết rồi… nhưng lần này đọng lại một tia! Trước giờ chưa từng có.')])
shot('s44', dai=3.6, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.05, 1.2, 0.2], fingR='palm', spine=[0.25, 0, 0]))], bieucam=[[0.4, dict(sad=0.6, aa=0.4)], [2.0, dict(angry=0.3, surprised=0.4)]])), may=[cam(goc=-25, xa=0.9, fov=30)],
     thoai=[nghi(0.5, 'Ngoài đời thổ nạp lâu thì khoẻ khoắn… ở đây lại tức ngực. Trong mộng cảnh… không có linh khí!')], am=dict(sfx=[['cop', 0.4, 0.2]]))
shot('s45', dai=3.4, **MC, nv=dict(vl=dict(ma=VL, hd=[tt([0, 0], 0, spine=[0.3, 0, 0], head=[0.4, 0, 0], handR=[-0.05, 1.25, 0.18], fingR='palm')], nhin=[[0, 'nv:vl:nguc']], bieucam=[[1.4, dict(surprised=0.5)]])), may=[cam(bo='nguc', goc=30, xa=0.8, cao=0.2, fov=32)],
     thoai=[nghi(0.5, 'Áo vào được. Túi trữ vật thì không…')])
shot('s46', dai=3.0, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(VLG(p=dict(handR=[-0.02, 1.05, 0.35], fingR='cam')), cam=CHAU('hat-chau-so'), nhin=[[0, 'nv:vl:tayP']], bieucam=[[1.6, dict(sad=0.5, angry=0.2)]])), may=[cam(goc=25, xa=0.8, fov=30)], hk=dict(fade_vao=0.3))
shot('s47', dai=4.0, **PH('sang', cuaSang='#f0e0b0'), hu=[BAN], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, p=dict(handR=[-0.02, 1.52, 0.15], fingR='cam', head=[-0.4, 0, 0])), dict(hd='toa-thien', t0=1.4, vi=[-0.9, -1.2], cao=0.48, huong=90, p=dict(handR=[-0.02, 1.0, 0.35], fingR='cam')),
     ngoi([-0.9, 0.48, -0.6], 90, t0=2.8, p=dict(head=[0, 0.8, 0]))], bieucam=[[2.8, dict(happy=0.6)]])), may=[dict(t=0, vi=[0.6, 1.3, 0.2], nhin=[-0.8, 0.9, -1.0], fov=42)], hk=dict(toc=[0, 2.8, 0.5, 0.5]))
shot('s48', dai=4.6, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[di([0.0, 0.5], [0.8, 1.0], 0, 1.4), dung([0.8, 1.0], 170, t0=1.4, tay='khoanh'), di([0.8, 1.0], [0.0, 0.6], 3.2, 4.6)], bieucam=[[3.0, dict(happy=0.5)]])),
     may=[dict(t=0, vi=[-0.8, 1.5, 2.4], nhin=[0.4, 1.3, 0.5], fov=46)], chu=[dict(text='① liền nhau   ② sau 2 canh giờ   ③ cách 1 ngày', kieu='nho', y=0.2, tu=0.8, den=4.4)],
     thoai=[nghi(0.3, 'Hai lần đầu liền nhau. Lần ba — sau hai canh giờ canh đèn. Lần bốn — cách cả một ngày… Mỗi lần vào, phải cách nhau hơn hai canh giờ.')])
DO = [['ho-lo', 'hips', dict(pos=[0.15, 0, 0.12])], ['ho-lo', 'hips', dict(pos=[-0.15, 0, 0.12])], ['ho-lo', 'hips', dict(pos=[0, 0, -0.16])], ['khoai', 'leftHand'], ['ao-xam', 'upperChest', dict(pos=[0, 0.1, -0.12])]]
shot('s49', dai=4.6, **PH(), hu=[BAN, DEN], nv=dict(vl=dict(ma=VL, hd=[dung([0.0, 0.5], 170, p=dict(handL=[0.15, 1.0, 0.3], fingL='cam'))], cam=DO, bieucam_co=dict(happy=0.5, surprised=0.2))), may=[cam(bo='nguc', goc=-25, xa=1.5, fov=34)])
shot('s50', dai=3.6, **MC, nv=dict(vl=dict(ma=VL, hd=[tt([0, 0], 0, spine=[0.2, 0, 0], handR=[-0.15, 0.9, 0.1], handL=[0.15, 1.0, 0.3], fingL='cam')], cam=DO[3:], nhin=[[0, 'nv:vl:tayT'], [1.4, 'nv:vl:hong']], bieucam=[[1.6, dict(surprised=0.6)]])), may=[cam(bo='nguc', goc=-25, xa=1.4, fov=34)], hk=VAO)
shot('s51', dai=4.2, **MC, nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 0, 'khoanh')], bieucam=[[0, dict(sad=0.4)], [2.6, dict(surprised=0.8)]])), may=[cam(goc=20, xa=0.8, fov=30)],
     thoai=[nghi(0.3, 'Thứ mang vào được — toàn phàm vật, không dính chút linh khí nào. Nhưng linh tuyền ta uống vào bụng… vào đây đâu có mất?')])
shot('s52', dai=3.4, boicanh='rung', gio='chieu', hu=[dict(loai='gian-ho-lo', vi=[1.5, 0, -1.2], huong=10)], nv=dict(vl=dict(ma=VL, hd=[tt([1.2, -0.5], 180, handR=[-0.05, 1.6, 0.35], fingR='cam'), di([1.2, -0.5], [-5, 1.2], 1.8, 3.4, chuky=0.6)], cam=[['ho-lo', 'leftHand', dict(pos=[0, 0.02, 0.02])]])),
     may=[dict(t=0, vi=[-1.0, 1.6, 4.2], nhin=[0.6, 1.2, -0.8], fov=46)], thoai=[nghi(0.3, 'Hồ lô vừa hái — rót linh tuyền vào — có lừa được mộng cảnh không?')])
HL5 = [['ho-lo', 'hips', dict(pos=[0.16, 0, 0.1])], ['ho-lo', 'hips', dict(pos=[-0.16, 0, 0.1])], ['ho-lo', 'hips', dict(pos=[0.2, 0, -0.05])], ['ho-lo', 'hips', dict(pos=[-0.2, 0, -0.05])], ['ho-lo', 'hips', dict(pos=[0, 0, -0.17])]]
shot('s53', dai=3.6, **PH(), hu=[BAN, dict(loai='den-dau', vi=[0.75, 0.74, -0.55])], nv=dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.6], 90, p=dict(handR=[-0.02, 1.05, 0.35], fingR='cam'))], cam=HL5 + CHAU('hat-chau-so'), nhin=[[0, 'nv:vl:tayP']])),
     may=[dict(t=0, vi=[0.7, 1.2, 0.4], nhin=[-0.8, 0.8, -0.7], fov=42)], hk=dict(toc=[0, 1.6, 0.5, 0.5], fade_ra=0.5))
shot('s54', dai=4.6, **MC, nv=dict(vl=dict(ma=VL, hd=[tt([0, 0], 0, handR=[-0.18, 0.85, 0.05], fingR='cam'), tt([0, 0], 0, t0=1.6, handR=[-0.02, 1.5, 0.15], fingR='cam', head=[-0.3, 0, 0])], cam=HL5 + [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]], bieucam=[[2.6, dict(happy=1, aa=0.5)]])),
     hu=[dict(loai='suong', vi=[0.0, 1.6, 0.2], tu=1.4)], may=[cam(goc=-20, xa=1.0, fov=32)], hk=VAO, am=dict(sfx=[['cuoi-xa', 2.8, 0.3, 1.5]]))
shot('s55', dai=4.6, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, p=dict(handR=[-0.02, 1.5, 0.15], fingR='cam')), dict(hd='toa-thien', t0=1.0, vi=[0, 0], huong=0)], cam=HL5)), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=4.6, tu_vung=[-5, 5, -5, 5], mau=[0.75, 0.85, 1])],
     may=[cam(goc=40, xa=1.6, cao=0.3, fov=36)], thoai=[dan(0.3, 'Với linh căn của cậu, không có châu — phải mấy năm mới tới Ngưng Khí tầng một; thêm hoá linh thảo thì ba năm mươi năm. Nhưng giờ — linh khí không thiếu, lại có gấp mười lần thời gian…')])
shot('s56', dai=5.0, **MC, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0)], cam=HL5)), may=[dict(t=0, vi=[0.5, 1.4, 2.6], nhin=[0, 0.8, 0], fov=40, den=dict(vi=[2.5, 6, 14], nhin=[0, 2, 0], fov=50))],
     thoai=[dan(0.3, '…Ngưng Khí tầng một, đã ở ngay trước mắt.')], chu=[dict(text='Tập sau: Ngưng khí', kieu='giua', tu=3.8, den=5.0)], hk=dict(fade_ra=0.5), am=dict(nhac='lang', nhac_to=0.45))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-12', tieu_de='Tiên Nghịch — Tập 12: Mười mây', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
