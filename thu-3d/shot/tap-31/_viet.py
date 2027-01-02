# Sinh shot Tập 31 "Về nhà" (Chương 64–70 rút gọn, phần 2) theo kich-ban/tap-31.md. Chạy: python shot/tap-31/_viet.py
# Bối cảnh: 'nha-vuong' tam_hop (TAM HỢP VIỆN: nhà chính bắc cửa (0,·,−2.6); bếp tây; dãy đông (6,·,−1.4); bàn bào (3.6,·,−0.9); bàn ăn giữa sân (0,·,0.6); cổng đông (8,·,1.5) chữ Phúc)
#   VL vào từ cổng (PHẢI khung khi máy đặt phía nam nhìn bắc). Bàn ăn: CHA trái, ME giữa, VL phải.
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
def vl(at, text, **k): return noi('vl', 'vl', at, text, **k)
def cha(at, text, **k): return noi('cha', 'cha', at, text, **k)
def me(at, text, **k): return noi('me', 'me', at, text, **k)
TD = lambda *nv, mo='hai-nguoi', **k: dict(tu_dong='doi-thoai', nv=list(nv), mo=mo, **k)
VL, CHA, ME, TL = 'vuong-lam-20t-ao-do', 'cha-gia', 'me-gia', 'tieu-luc'
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VLC = CU_PHU + CHAU_CO
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
NV = lambda gio='sang', **bc: dict(boicanh='nha-vuong', gio=gio, bc=dict(tam_hop=True, **bc))
CONG_N = [9.2, 1.5]; CONG_T = [7.4, 1.5]
CHA_B = [3.9, -0.3]; TL_B = [2.8, -0.1]
VUN = dict(loai='hat-linh', tam=[3.6, 0.6, -0.6], r=1.0, cao=1.4, n=30, mau='vang2')
TUONG = [['the-go', 'rightHand', dict(pos=[0, 0.04, 0.03])]]
CHAb = lambda *hd, **k: dict(dict(ma=CHA, hd=list(hd) or [dung(CHA_B, 180, 'sau')]), **k)
TLb = lambda **k: dict(dict(ma=TL, hd=[ngoi([TL_B[0], 0.42, TL_B[1]], 150)], bieucam_co=dict(happy=0.4)), **k)
GHE_TL = dict(loai='ghe', vi=[TL_B[0], 0, TL_B[1]], cao=0.42)
SAN = [dict(t=0, vi=[5.2, 1.6, 6.2], nhin=[2.4, 1.0, -0.6], fov=50)]
GIUA = [1.8, 0.9]
BAN = [dict(loai='ghe', vi=[-0.85, 0, 0.6], cao=0.42), dict(loai='ghe', vi=[0, 0, -0.3], cao=0.42), dict(loai='ghe', vi=[0.85, 0, 0.6], cao=0.42)]
MON = [dict(loai='vat', ten='bat', vi=[x, 0.8, z], co=1.3) for x, z in [[-0.25, 0.5], [0.2, 0.45], [0.0, 0.75], [-0.3, 0.8], [0.3, 0.8], [0.0, 0.3]]] + [dict(loai='khoi', vi=[0.0, 0.84, 0.6], cao=0.5, n=10, co=0.05, a=0.22)]
SCHA = [-0.85, 0.42, 0.6]; SME = [0, 0.42, -0.3]; SVL = [0.85, 0.42, 0.6]
NGOI3 = lambda cha_k=None, me_k=None, vl_k=None: dict(cha=dict(dict(ma=CHA, hd=[ngoi(SCHA, 90)]), **(cha_k or {})), me=dict(dict(ma=ME, hd=[ngoi(SME, 0)]), **(me_k or {})), vl=dict(dict(ma=VL, hd=[ngoi(SVL, -90)], cam=VLC), **(vl_k or {})))
MAY_BAN = [dict(t=0, vi=[0.0, 1.6, 3.0], nhin=[0.0, 0.9, 0.4], fov=48)]

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='dau-lang', gio='sang-suong', nv=dict(vl=dict(ma=VL, hd=[dung([0, -0.3], 180)], cam=VLC)), may=[cam(goc=20, xa=1.6, fov=34)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Hằng Nhạc Phái tan rã. Vương Lâm tự mình bay về quê — đứng ở đầu làng, gần nhà mà lòng lại e sợ.')])
shot('s02', dai=2.6, **NV('sang-suong'), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 31: Về nhà', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — NGOÀI CỔNG
shot('s03', dai=3.0, **NV(), nv=dict(vl=dict(ma=VL, hd=[dung(CONG_N, -90), tt(CONG_N, -90, t0=0.8, handR=[-0.15, 1.3, 0.45], fingR='palm'), tt(CONG_N, -90, t0=1.8, handR=[-0.15, 1.15, 0.35], fingR='relax')], cam=VLC, bieucam=[[1.8, dict(surprised=0.3)]])),
     may=[dict(t=0, vi=[10.6, 1.6, -0.2], nhin=[8.6, 1.9, 1.5], fov=44)])
shot('s04', dai=5.0, **NV(), hu=[GHE_TL, VUN], nv=dict(cha=CHAb(tt(CHA_B, 180, handR=[-0.1, 1.45, 0.3], fingR='cam', head=[-0.2, 0, 0]), cam=TUONG, bieucam_co=dict(angry=0.5)), tl=dict(ma=TL, hd=[ngoi([TL_B[0], 0.42, TL_B[1]], 150)], bieucam_co=dict(happy=0.4, sad=0.2))),
     may=[dict(t=0, vi=[9.0, 1.7, 3.4], nhin=[3.4, 1.1, -0.4], fov=34)], thoai=[cha(0.3, 'Thằng ranh — làm mộc đâu có kiểu như mày! Xem cái thứ mày làm… còn chưa bằng một nửa con trai tao!')])
shot('s05', dai=4.6, **NV(), hu=[GHE_TL], nv=dict(tl=dict(ma=TL, hd=[ngoi([TL_B[0], 0.42, TL_B[1]], 150)], nhin=[[0, 'nv:cha']], bieucam_co=dict(happy=0.8)), cha=CHAb()), may=[cam('tl', goc=-25, xa=1.0, fov=30)],
     thoai=[noi('tl', 'tl', 0.3, 'Sư phụ — anh Thiết Trụ là tiên nhân, con sao so được. Bằng một nửa thôi là con mãn nguyện rồi.')])
shot('s06', dai=4.0, **NV(), nv=dict(vl=dict(ma=VL, hd=[dung(CONG_N, -90)], cam=VLC, bieucam=[[0.6, dict(happy=0.5)]])), may=[cam(goc=-25, xa=0.75, fov=28)], chu=[dict(text='Tiểu Lục — bạn chơi hồi nhỏ của Vương Lâm', kieu='goc', tu=0.6, den=3.8)],
     thoai=[nghi(0.3, 'Tiểu Lục…'), dan(None, 'Bạn chơi hồi nhỏ — từ bé đã hay đòi cha Vương Lâm dạy nghề mộc.')])
shot('s06b', dai=1.2, boicanh='duong-lang', gio='chieu', nv=dict(a=dict(ma='vuong-lam-15t', co=0.62, hd=[di([-3, 0], [3, 0.4], 0, 1.2)]), b=dict(ma=TL, co=0.55, hd=[di([-4, 0.3], [2, 0.6], 0, 1.2)])), may=[dict(t=0, vi=[0, 1.2, 5], nhin=[0, 0.6, 0], fov=44)], hk=VA())
# ĐOẠN C — CHA
shot('s07', dai=2.6, **NV(), nv=dict(vl=dict(ma=VL, hd=[dung(CONG_N, -90), di(CONG_N, CONG_T, 0.6, 2.2)], cam=VLC)), may=[dict(t=0, vi=[5.6, 1.6, 4.2], nhin=[8.0, 1.5, 1.5], fov=44)], am=dict(sfx=[['go', 0.5, 0.4]]))
shot('s08', dai=3.6, **NV(), hu=[GHE_TL], nv=dict(cha=CHAb(tt(CHA_B, 180, spine=[0.25, 0, 0], handR=[-0.1, 1.1, 0.35], fingR='cam')), vl=dict(ma=VL, hd=[dung(CONG_T, -120)], cam=VLC, bieucam_co=dict(sad=0.4))),
     may=[dict(t=0, vi=[7.9, 1.55, 2.0], nhin=[3.9, 1.2, -0.3], fov=36)], thoai=[vl(0.5, 'Cha. Thiết Trụ về rồi.', to=0.85)])
shot('s09', dai=3.0, **NV(), hu=[dict(loai='vat-bay', ten='dao-gam', duong=[[0.6, 3.85, 1.1, 0.05], [1.2, 3.8, 0.03, 0.2], [2.2, 3.5, 0.03, 0.4]], xoay=4)], nv=dict(cha=CHAb(tt(CHA_B, 180, spine=[0.25, 0, 0], handR=[-0.1, 1.1, 0.35], fingR='cam'), tt(CHA_B, 180, t0=0.5, spine=[0.25, 0, 0], handR=[-0.1, 1.05, 0.3], fingR='relax'), dao=dict(handR=[0.01, 0.01, 0, 8]))),
     cham=[[0.4, 2.2, 0.5]], may=[dict(t=0, vi=[4.6, 1.1, 0.8], nhin=[3.9, 0.7, -0.1], fov=38)], am=dict(sfx=[['tach', 1.2, 0.5], ['tach', 1.5, 0.3]]))
shot('s10', dai=4.0, **NV(), nv=dict(cha=CHAb(dung(CHA_B, 180, 'buong'), dung(CHA_B, 60, 'buong', t0=0.4, tu_huong=180, xoay=1.6), khong_chop=True, bieucam=[[1.8, dict(surprised=0.8, sad=0.4)]])), may=[cam('cha', goc=-20, xa=0.8, fov=28)],
     thoai=[cha(2.2, 'Thiết… Trụ?', to=0.85)])
S[-1]['nv']['vl'] = dict(ma=VL, hd=[dung(CONG_T, -120)], cam=VLC)
shot('s11', dai=3.0, **NV(), nv=dict(cha=CHAb(dung(CHA_B, 60), tt(CHA_B, 60, t0=0.6, handR=[-0.05, 1.5, 0.15], fingR='fist'), dung(CHA_B, 60, t0=1.8), bieucam_co=dict(sad=1, surprised=0.3))), may=[cam('cha', goc=20, xa=0.7, fov=26)])
OM = lambda: dict(cha=dict(ma=CHA, hd=[tt([4.6, 0.1], 60, handL=[0.25, 1.15, 0.3], handR=[-0.25, 1.15, 0.3], fingL='palm', fingR='palm')], bieucam_co=dict(sad=1, happy=0.3, blink=0.5)),
                  vl=dict(ma=VL, hd=[tt([5.0, 0.35], -120, handL=[0.2, 1.25, 0.32], handR=[-0.1, 1.45, 0.28], fingL='palm', fingR='palm')], cam=VLC, bieucam_co=dict(sad=0.6)))
shot('s12', dai=3.6, **NV(), nv=dict(cha=CHAb(dung(CHA_B, 60)), vl=dict(ma=VL, hd=[di(CONG_T, [5.0, 0.35], 0, 1.4), tt([5.0, 0.35], -120, t0=1.4, handL=[0.2, 1.25, 0.32], handR=[-0.1, 1.45, 0.28], fingL='palm', fingR='palm')], cam=VLC)),
     may=[dict(t=0, vi=[6.2, 1.5, 3.4], nhin=[4.6, 1.3, 0.1], fov=42)])
S[-1]['nv']['cha']['hd'] = [dung(CHA_B, 60), di(CHA_B, [4.6, 0.1], 0.6, 1.4), tt([4.6, 0.1], 60, t0=1.4, handL=[0.25, 1.15, 0.3], handR=[-0.25, 1.15, 0.3], fingL='palm', fingR='palm')]
shot('s13', dai=3.0, **NV(), nv=OM(), may=[dict(t=0, vi=[5.35, 1.55, 0.75], nhin=[4.6, 1.5, 0.1], fov=30)])
S[-1]['nv']['vl']['bieucam_co'] = dict(sad=0.8)
QUY_VL = [5.4, 0.6]
shot('s14', dai=4.0, **NV(), nv=dict(cha=dict(ma=CHA, hd=[dung([4.6, 0.1], 60)], bieucam_co=dict(sad=0.9, surprised=0.4)), vl=dict(ma=VL, hd=[di([5.0, 0.35], QUY_VL, 0, 0.8), dict(hd='quy', vi=QUY_VL, huong=-120, t0=0.9)], cam=VLC, bieucam_co=dict(sad=0.8))),
     may=[dict(t=0, vi=[4.2, 1.4, 2.6], nhin=[5.0, 1.0, 0.35], fov=42)], thoai=[vl(1.4, 'Cha — Thiết Trụ bất hiếu. Năm năm không về.')])
shot('s15', dai=4.6, **NV(), nv=dict(cha=dict(ma=CHA, hd=[di([4.6, 0.1], [5.0, 0.35], 0, 0.6), tt([5.0, 0.35], 60, t0=0.6, spine=[0.4, 0, 0], handL=[0.2, 0.95, 0.35], handR=[-0.2, 0.95, 0.35], fingL='cam', fingR='cam'), dung([5.0, 0.35], -60, t0=2.0, tu_huong=60, xoay=0.6)], bieucam_co=dict(happy=0.6, sad=0.6)),
     vl=dict(ma=VL, hd=[dict(hd='quy', vi=QUY_VL, huong=-120), dung(QUY_VL, -120, t0=1.2)], cam=VLC)), may=[dict(t=0, vi=[6.6, 1.5, 2.2], nhin=[5.1, 1.3, 0.4], fov=42)],
     thoai=[cha(2.0, 'Đúng là Thiết Trụ! Mẹ nó ơi — con về rồi!', to=1.2)])
HAI = lambda cha_k=None, vl_k=None: dict(cha=dict(dict(ma=CHA, hd=[tt([5.0, 0.35], 60, handL=[0.25, 1.3, 0.35], handR=[-0.25, 1.3, 0.35], fingL='cam', fingR='cam')], bieucam_co=dict(happy=0.9, sad=0.3)), **(cha_k or {})), vl=dict(dict(ma=VL, hd=[dung(QUY_VL, -120)], cam=VLC, bieucam_co=dict(happy=0.4, sad=0.3)), **(vl_k or {})))
shot('s16', dai=5.0, **NV(), nv=HAI(), may=[cam('cha', goc=-45, xa=1.5, fov=32)], thoai=[cha(0.3, 'Cao rồi — sắp bằng cha rồi! Lại rắn rỏi — thế mới là con trai ta!')])
S[-1]['nv']['cha']['hd'] = [tt([5.0, 0.35], 60, handL=[0.25, 1.3, 0.35], handR=[-0.25, 1.3, 0.35], fingL='cam', fingR='cam', head=[0.2, 0, 0])]
# ĐOẠN D — MẸ
CUA = [0.0, -2.3]
shot('s17', dai=3.6, **NV(), nv=dict(me=dict(ma=ME, hd=[di([0.0, -3.4], CUA, 0, 0.9), tt(CUA, 110, t0=1.0, handR=[-0.1, 1.0, 0.25], fingR='cam')], nhin=[[1.0, 'nv:vl']], khong_chop=True, bieucam=[[1.2, dict(surprised=0.7, sad=0.5)]]),
     vl=dict(ma=VL, hd=[dung(QUY_VL, -120)], cam=VLC), cha=dict(ma=CHA, hd=[dung([5.0, 0.35], -60)])), may=[dict(t=0, vi=[3.2, 1.6, 3.6], nhin=[0.0, 1.3, -2.4], fov=44)])
shot('s18', dai=2.6, **NV(), nv=dict(me=dict(ma=ME, hd=[tt(CUA, 110, handR=[-0.1, 1.0, 0.25], fingR='cam')], khong_chop=True, bieucam_co=dict(sad=1, surprised=0.3, blink=0.3))), may=[cam('me', goc=-20, xa=0.7, fov=26)])
QUY_ME = [0.8, -2.05]
shot('s19', dai=3.6, **NV(), nv=dict(me=dict(ma=ME, hd=[dung(CUA, 110)], bieucam_co=dict(sad=1)), vl=dict(ma=VL, hd=[di(QUY_VL, QUY_ME, 0, 1.6), dict(hd='quy', vi=QUY_ME, huong=-70, t0=1.7)], cam=VLC, bieucam_co=dict(sad=0.7))),
     may=[dict(t=0, vi=[1.8, 1.4, 0.6], nhin=[0.4, 1.0, -2.2], fov=42)], thoai=[vl(2.2, 'Mẹ — Thiết Trụ về thăm mẹ.')])
shot('s20', dai=7.0, **NV(), nv=dict(me=dict(ma=ME, hd=[tt(CUA, 110, spine=[0.35, 0, 0], handL=[0.25, 1.0, 0.4], handR=[-0.1, 1.05, 0.45], fingL='palm', fingR='palm')], bieucam_co=dict(sad=1, blink=0.5)), vl=dict(ma=VL, hd=[dict(hd='quy', vi=QUY_ME, huong=-70, p=dict(head=[0.3, 0, 0]))], cam=VLC, bieucam_co=dict(sad=0.9))),
     may=[cam('me', goc=-35, xa=1.2, fov=32)], thoai=[me(0.3, 'Con… sao con nhẫn tâm thế — năm năm không về lấy một lần… Trong lòng con còn cha mẹ không? Năm năm nay… ngày nào cha mẹ cũng nhớ con…')])
shot('s21', dai=5.0, **NV(), nv=dict(cha=dict(ma=CHA, hd=[tt([4.0, 0.0], -110, tay='sau', head=[0.1, 0, 0])], bieucam_co=dict(angry=0.6, sad=0.4))), may=[cam('cha', goc=-20, xa=0.9, fov=30)],
     thoai=[cha(0.3, 'Đàn bà! Con là tiên nhân — tất phải lấy việc lớn làm trọng. Khóc lóc thế này — ra thể thống gì!')])
shot('s22', dai=4.0, **NV(), hu=[GHE_TL], nv=dict(cha=dict(ma=CHA, hd=[dung([4.0, 0.0], -110, 'sau'), dung([4.0, 0.0], -80, 'sau', t0=0.4, tu_huong=-110, xoay=0.5)], nhin=[[0.4, 'nv:tl']], bieucam_co=dict(angry=0.3)), tl=TLb()), may=[cam('cha', goc=25, xa=1.0, fov=30)],
     thoai=[cha(0.5, 'Tiểu Lục — về đi. Mấy hôm nay khỏi tới; anh Thiết Trụ đi rồi ta gọi.')])
shot('s23', dai=3.6, **NV(), hu=[GHE_TL], nv=dict(tl=dict(ma=TL, hd=[ngoi([TL_B[0], 0.42, TL_B[1]], 150), dung([TL_B[0], TL_B[1] + 0.4], 160, t0=0.6), tt([TL_B[0], TL_B[1] + 0.4], -160, t0=1.4, spine=[0.4, 0, 0], tay='om-quyen'), di([TL_B[0], TL_B[1] + 0.4], [9.6, 1.5], 2.4, 3.6)], nhin=[[0.6, [0.8, 0.8, -2.05]]], bieucam_co=dict(happy=1))),
     may=[dict(t=0, vi=[4.4, 1.5, 3.2], nhin=[3.0, 1.2, 0.3], fov=44)])
# ĐOẠN E — BỮA CƠM
shot('s24', dai=3.6, boicanh='trong-nha', gio='trua', bc={'cuaSang': '#f0d8a8', 'den': False, 'tuongTruoc': True}, hu=[dict(loai='vat', ten='lo-suoi', vi=[-1.6, 0, 1.2]), dict(loai='khoi', vi=[-1.6, 0.9, 1.2], cao=1.0, n=14, co=0.08, a=0.3), dict(loai='ban', vi=[0.6, 0, 1.4], w=1.2, d=0.6, h=0.8)] + [dict(loai='vat', ten='bat', vi=[0.4 + i * 0.2, 0.82, 1.4]) for i in range(4)],
     nv=dict(me=dict(ma=ME, hd=[tt([-0.9, 1.2], -90, handR=[-0.1, 0.95, 0.35], fingR='cam', handL=[0.1, 0.95, 0.3], fingL='cam'), tt([-0.3, 1.2], 90, t0=1.8, handR=[-0.1, 0.95, 0.35], fingR='cam')], bieucam_co=dict(happy=0.7))),
     may=[dict(t=0, vi=[1.4, 1.6, -1.0], nhin=[-0.8, 1.0, 1.2], fov=50)], am=dict(sfx=[['lua', 0.2, 0.4, 3.4], ['go', 1.0, 0.2], ['go', 1.3, 0.2]]))
shot('s25', dai=4.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(), may=MAY_BAN)
shot('s26', dai=4.6, **NV('trua'), hu=BAN + MON, nv=NGOI3(vl_k=dict(hd=[ngoi(SVL, -90, p=dict(handR=[-0.05, 1.2, 0.3], fingR='cam'))], cam=VLC + [['dua', 'rightHand', dict(pos=[0, 0, 0.03])]], bieucam=[[1.4, dict(surprised=0.4, happy=0.4)]])), may=[cam(goc=-30, xa=0.75, fov=28)],
     thoai=[dan(0.4, 'Mấy năm nay Vương Lâm đã không ăn khói lửa nhân gian — vậy mà cơm mẹ nấu, lại thơm lạ thường.')])
shot('s27', dai=4.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(cha_k=dict(hd=[ngoi(SCHA, 90, p=dict(handR=[-0.3, 1.2, 0.35], fingR='palm')), ngoi(SCHA, 90, t0=1.2, p=dict(handR=[-0.1, 1.0, 0.45], fingR='palm'))], bieucam_co=dict(happy=0.8)), me_k=dict(hd=[ngoi(SME, 0, p=dict(handR=[-0.3, 0.95, 0.5], fingR='cam'))], bieucam_co=dict(happy=0.7))),
     may=[dict(t=0, vi=[2.2, 1.5, 2.4], nhin=[0, 0.95, 0.3], fov=46)], am=dict(nen=[['cuoi-xa', 0.2]]))
shot('s28', dai=5.6, **NV('trua'), hu=BAN + MON, nv=NGOI3(cha_k=dict(bieucam_co=dict(sad=0.2, angry=0.2))), may=[cam('cha', goc=-25, xa=1.0, fov=30)],
     thoai=[cha(0.3, 'Thiết Trụ — một tháng trước, trên núi Hằng Nhạc bỗng hiện ra một ngọn núi khổng lồ… cả vùng sợ chết khiếp. Là chuyện gì vậy?')])
shot('s28b', dai=1.0, boicanh='dau-lang', gio='dem', hu=[dict(loai='nui-den', duong=[[0, 60, 320, -420, 260], [1, 60, 318, -420, 260]], lua=-5)], nv=dict(g=dict(ma='dan-lang-3', hd=[dung([0, 0], 180)], bieucam_co=dict(surprised=1))), may=[dict(t=0, vi=[0.9, 1.5, -1.6], nhin=[20, 30, -140], fov=58)], hk=VA())
shot('s29', dai=2.6, **NV('trua'), hu=BAN + MON, nv=NGOI3(vl_k=dict(hd=[ngoi(SVL, -90, p=dict(handR=[-0.05, 1.1, 0.35], fingR='cam'))], cam=VLC + [['dua', 'rightHand', dict(pos=[0, 0, 0.03])]], khong_chop=True, bieucam_co=dict(sad=0.2))), may=[cam(goc=-20, xa=0.6, fov=26)])
shot('s30', dai=4.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(vl_k=dict(bieucam_co=dict(happy=0.4))), may=[cam(goc=-30, xa=0.9, fov=28)], thoai=[vl(0.3, 'Hằng Nhạc… dọn nhà thôi ạ. Sau này — con không về thường được.')])
shot('s31', dai=3.6, **NV('trua'), hu=BAN + MON, nv=NGOI3(cha_k=dict(nhin=[[0, 'nv:me'], [1.2, 'nv:vl']]), me_k=dict(nhin=[[0, 'nv:cha'], [1.2, 'nv:vl']], bieucam_co=dict(sad=0.4, happy=0.3))), may=[dict(t=0, vi=[0.6, 1.4, 2.2], nhin=[-0.45, 1.0, 0.1], fov=40)],
     thoai=[me(1.4, 'Ừ — con ở đâu cũng phải giữ sức khoẻ.')])
shot('s32a', dai=1.8, **NV(), nv={f'h{i}': dict(ma=['dan-lang-1', 'dan-lang-2', 'dan-lang-4'][i], hd=[di([12 - i, 1.5 + i * 0.5], [8.6, 1.5 + i * 0.4], 0, 1.8)], cam=[['bao-tai', 'rightHand', dict(pos=[0, -0.1, 0.05])]]) for i in range(3)}, may=[dict(t=0, vi=[10.6, 1.6, 5.2], nhin=[8.6, 1.4, 1.5], fov=44)], hk=VA(loc='sepia(0.25) brightness(0.95)'),
     thoai=[dan(0.1, 'Năm năm, nhà đã đổi khác nhiều. Họ hàng hay lui tới;')])
shot('s32b', dai=1.8, **NV(), hu=BAN, nv=dict(cha=dict(ma=CHA, hd=[ngoi(SCHA, 90, p=dict(handR=[-0.1, 0.85, 0.45], fingR='cam'))]), ct=dict(ma='chu-tu', hd=[ngoi(SVL, -90)])), may=[dict(t=0, vi=[0, 1.6, 2.6], nhin=[0, 0.9, 0.6], fov=44)], hk=VA(loc='sepia(0.25) brightness(0.95)'),
     thoai=[dan(0.1, 'nhờ Chú Tư giúp, cha lấy lại được phần gia sản của mình, cuộc sống sung túc.')])
shot('s32c', dai=2.0, **NV(), hu=[VUN], nv=dict(cha=dict(ma=CHA, hd=[tt([4.2, 0.2], 200, handR=[-0.1, 1.0, 0.45], fingR='chi')]), tl=dict(ma=TL, hd=[tt([3.4, -0.35], 180, spine=[0.3, 0, 0], handR=[-0.1, 0.9, 0.3], fingR='cam')]), h=dict(ma='dan-lang-3', co=0.9, hd=[dung([2.8, 0.3], 150)])),
     may=[dict(t=0, vi=[5.2, 1.6, 3.0], nhin=[3.6, 1.0, -0.3], fov=44)], hk=VA(loc='sepia(0.25) brightness(0.95)'), thoai=[dan(0.1, 'Cha giờ ít khắc gỗ, nhận mấy học trò truyền nghề — giỏi nhất là Tiểu Lục, học được năm sáu phần.')])
# ĐOẠN F — CHUYỆN VỢ
shot('s33', dai=3.6, **NV('trua'), hu=BAN + MON, nv=NGOI3(vl_k=dict(bieucam_co=dict(happy=0.4))), may=[cam(goc=-30, xa=0.9, fov=28)], thoai=[vl(0.3, 'Cha — con xem tượng Tiểu Lục làm rồi, khá mà, đâu tệ như cha nói.')])
shot('s34', dai=5.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(cha_k=dict(hd=[ngoi(SCHA, 90, p=dict(handR=[-0.3, 1.1, 0.3], fingR='palm'))], bieucam_co=dict(happy=0.8))), may=[cam('cha', goc=-25, xa=1.0, fov=30)],
     thoai=[cha(0.3, 'Còn kém xa! Đứa nào cũng không bằng con. Hồi con tám tuổi cha dạy khắc gỗ — làm đã hơn chúng nó rồi!')])
shot('s34b', dai=1.0, boicanh='nha-vuong', gio='chieu', nv=dict(c=dict(ma='vuong-lam-15t', co=0.62, hd=[ngoi([0.25, 0.42, 1.5], 25, p=dict(handR=[-0.05, 0.75, 0.3], fingR='cam'))]), b=dict(ma='cha', hd=[dung([0.9, 1.9], -120)])), may=[dict(t=0, vi=[0.6, 1.2, 3.0], nhin=[0.4, 0.8, 1.6], fov=40)], hk=VA())
shot('s35', dai=7.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(me_k=dict(bieucam_co=dict(happy=0.6))), may=[cam('me', goc=-20, xa=1.0, fov=30)],
     thoai=[me(0.3, 'Đúng đấy — Thiết Trụ nhà ta từ bé đã thông minh hơn chúng. Thiết Trụ à, con không còn nhỏ nữa. Mấy năm nay bao nhà nhờ bà mai tới hỏi — mẹ nghe nói tiên nhân cũng lấy vợ được. Con về rồi thì khoan đi — theo mẹ đi xem mặt, ưng thì cưới một cô về.')])
shot('s36', dai=2.6, **NV('trua'), hu=BAN + MON, nv=NGOI3(vl_k=dict(hd=[ngoi(SVL, -90, p=dict(head=[0.2, 0, 0]))], bieucam=[[0, dict(surprised=0.6, aa=0.4)], [0.8, dict(happy=0.3)]])), may=[cam(goc=-20, xa=0.6, fov=26)], thoai=[vl(0.8, 'Mẹ — con mới bao lớn, mẹ đừng lo chuyện ấy.')])
shot('s37', dai=3.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(me_k=dict(bieucam_co=dict(angry=0.4, happy=0.4))), may=[cam('me', goc=20, xa=0.6, fov=26)], thoai=[me(0.3, 'Thằng ranh — trong làng bằng tuổi con, con cái đã chạy đầy đất rồi!')])
shot('s38', dai=4.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(vl_k=dict(bieucam_co=dict(happy=0.4))), may=[cam(goc=-30, xa=0.9, fov=28)], thoai=[vl(0.3, 'Mẹ — thành gia là việc lớn. Vài năm nữa con dẫn một cô về cho mẹ — không vội, được không?')])
shot('s39', dai=6.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(cha_k=dict(hd=[ngoi(SCHA, 90, p=dict(handR=[-0.05, 1.3, 0.15], fingR='fist')), ngoi(SCHA, 90, t0=0.8, p=dict(spine=[-0.15, 0, 0]))], bieucam_co=dict(happy=0.5, angry=0.2))), may=[cam('cha', goc=-25, xa=1.0, fov=30)],
     thoai=[cha(0.6, 'Mẹ nó — bà cứ lo bò trắng răng! Con nhà ta là tiên nhân — tiên nhân bà hiểu không? Tìm vợ há lại là phàm nhân? Ý Thiết Trụ là tìm cho bà một cô con dâu tiên nhân!')])
shot('s40', dai=5.6, **NV('trua'), hu=BAN + MON, nv=NGOI3(me_k=dict(hd=[ngoi(SME, 20)], bieucam_co=dict(sad=0.4, angry=0.3))), may=[cam('me', goc=-25, xa=0.6, fov=26)],
     thoai=[me(0.3, 'Tiên nhân thì hay gì… làm tiên nhân năm năm không về nhà. Có con dâu tiên nhân — có khi mười mấy năm hai đứa không về một lần.', to=0.85)])
shot('s41', dai=5.0, **NV('trua'), hu=BAN + MON, nv=NGOI3(me_k=dict(hd=[ngoi(SME, 0), ngoi(SME, 40, t0=0.4)], nhin=[[0.4, 'nv:vl']], bieucam=[[0.4, dict(angry=0.5)], [2.2, dict(happy=0.7)]])), may=[cam('me', goc=30, xa=0.9, fov=30)],
     thoai=[me(0.6, 'Được — nghe cha con. Chắc là mắt con cao, không ưng gái làng. Mẹ chờ xem con dẫn về cô thế nào.')])
shot('s42', dai=3.6, **NV('trua'), hu=BAN + MON, nv=NGOI3(vl_k=dict(bieucam_co=dict(happy=0.8))), may=[cam(goc=-25, xa=0.6, fov=26)], thoai=[vl(0.3, 'Mẹ yên tâm — con nhất định dẫn về cho mẹ một cô con dâu tốt.')])
# ĐOẠN G — KHUYA
DEN = [dict(loai='den-dau', vi=[0, 0.8, 0.6])]
shot('s43', dai=3.6, **NV('dem'), hu=BAN + DEN, nv=NGOI3(cha_k=dict(bieucam_co=dict(happy=0.6)), me_k=dict(bieucam_co=dict(happy=0.5)), vl_k=dict(bieucam_co=dict(happy=0.4))), may=[dict(t=0, vi=[0.0, 1.5, 2.8], nhin=[0.0, 0.95, 0.4], fov=46)])
shot('s44', dai=3.0, **NV('dem'), hu=BAN + DEN, nv=NGOI3(me_k=dict(hd=[ngoi(SME, 40, p=dict(handR=[-0.35, 0.95, 0.55], fingR='palm'))], bieucam_co=dict(happy=0.5, sad=0.2)), vl_k=dict(hd=[ngoi(SVL, -90), ngoi(SVL, -90, t0=1.0, p=dict(head=[0.15, 0, 0])), ngoi(SVL, -90, t0=1.5)])), may=[cam('me', goc=-30, xa=0.8, fov=28)])
shot('s45', dai=3.0, **NV('trang-dem'), nv={}, may=[dict(t=0, vi=[10, 3.5, 9], nhin=[1, 1.4, -2], fov=52)], thoai=[dan(0.3, 'Cha mẹ hỏi han tới tận khuya — mới chịu đi ngủ.')], am=dict(nen=[['de', 0.3]]))
shot('s46', dai=4.0, **NV('trang-dem'), nv={}, may=[dict(t=0, vi=[13, 2.2, 3.0], nhin=[8.2, 2.2, 1.5], fov=44, den=dict(vi=[16, 3.0, 4.2]))], chu=[dict(text='Hết phần Hằng Nhạc', kieu='giua', tu=1.2, den=2.6), dict(text='Tập sau: Bốn năm', kieu='giua', tu=2.8, den=4.0)],
     hk=dict(fade_ra=0.6), am=dict(nen=[['de', 0.4]], nhac='lang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-31', tieu_de='Tiên Nghịch — Tập 31: Về nhà', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
