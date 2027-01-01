# Sinh shot Tập 9 "Sư phụ" (Chương 15–17) theo kich-ban/tap-09.md. Chạy: python shot/tap-09/_viet.py
# Bối cảnh như tập 7: 'trong-nha' (phòng ký danh 2 giường; phòng nhỏ sau vườn = 1 giường), 'hnp-khu' (Tạp Vụ Xứ), 'hoc-giau', 'chinh-vien', 'vuon-thuoc', 'tren-may'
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
def dan(at, text, **k): return dict(vai='dan', at=at, text=text, **k)
def noi(vai, nv, at, text, **k): return dict(vai=vai, nv=nv, at=at, text=text, **k)
def nghi(at, text, vai='vl', nv='vl'): return dict(vai=vai, nv=nv, at=at, text=text, nghi=True)
VL, VLD, TH, LUU, TON, BY = 'vuong-lam-15t-ao-xam', 'vuong-lam-15t-ao-do', 'truong-ho', 'hoang-thu-lang', 'ton-dai-tru', 'bach-y-de-tu'
PHONG = lambda gio='sang-suong', **bc: dict(boicanh='trong-nha', gio=gio, bc={'hai_giuong': True, 'cuaSang': '#c8ccd4', **bc})
HK = lambda gio='may-xam': dict(boicanh='hnp-khu', gio=gio)
CV = dict(boicanh='chinh-vien', gio='sang')
VUON = lambda gio='sang': dict(boicanh='vuon-thuoc', gio=gio)
NHO = dict(boicanh='trong-nha', gio='dem', bc=dict(cuaSang='#2a3048'))
MUA = dict(loai='mua', manh=0.8)
HL = [['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]]
TVI = dict(loai='than-thuc')

# ---------- A ----------
shot('s01', dai=3.2, **PHONG('dem', cuaSang='#2a3048'), nv=dict(vl=dict(ma=VL, hd=[tt([0.4, 1.4], -20, handR=[-0.1, 1.5, 0.4], fingR='cam')])), hu=[dict(loai='hut-nuoc', vi=[0.35, 1.45, 1.75], tu=0, den=3.2)],
     may=[dict(t=0, vi=[-1.9, 1.7, 2.4], nhin=[0.4, 1.1, 0.2], fov=52)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.2)],
     thoai=[dan(0.2, 'Đêm giông, hạt châu hút cạn nước cả căn phòng — suýt làm Trương Hổ chết cóng. Còn ở Chính Viện, một trưởng lão đang tìm Vương Lâm.')])
shot('s02', dai=2.6, **PHONG(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 9: Sư phụ', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. giấu châu trong mưa ----------
shot('s03', dai=3.6, **PHONG(), nv=dict(th=dict(ma=TH, hd=[tt([0.5, -1.5], 30, handR=[-0.05, 1.1, 0.35], fingR='cam')], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.5)), vl=dict(ma=VL, hd=[dung([-0.2, 1.8], 160)], nhin=[[0, 'nv:th']])),
     hu=[dict(loai='vat', ten='bat', vi=[0.3, 0.66, -2.0])], may=[dict(t=0, vi=[1.6, 1.5, 1.6], nhin=[0.2, 1.0, -0.2], fov=44)], am=dict(nen=[['gio', 0.12]]),
     thoai=[noi('vl', 'vl', 0.2, 'Tôi cũng không biết. Về tới đã thế rồi. Huynh muốn thì đi hỏi các sư huynh — nhưng lọt tới tai trưởng lão, huynh lại phải giải thích, có khi bị tra hỏi một trận.')])
shot('s04', dai=2.6, **PHONG(), nv=dict(th=dict(ma=TH, hd=[dung([0.5, -1.5], 30)], gat=[[0.3, -0.12], [0.6, 0.12], [0.9, -0.12], [1.2, 0.12]], bieucam_co=dict(sad=0.4, surprised=0.4))), may=[cam('th', goc=-20, xa=0.9, fov=32)],
     thoai=[noi('th', 'th', 0.3, 'Thôi thôi, tôi không nói đâu! Trả lời sai một câu là ăn mắng.')])
shot('s05', dai=3.4, **HK(), nv=dict(vl=dict(ma=VL, hd=[di([12, 2.2], [9, 2.2], 0, 1.1), di([9, 2.2], [8, -0.6], 1.1, 2.2), di([8, -0.6], [5, -0.8], 2.2, 3.4)], nhin=[[0.9, [6, 1.4, 6]], [2.0, [4, 1.4, -4]]])), hu=[MUA],
     may=[dict(t=0, vi=[4.0, 1.7, 4.6], nhin=[8, 1.0, 0.4], fov=46)], hk=dict(loc='brightness(0.85) saturate(0.7)'), thoai=[dan(0.2, 'Sợ hạt châu lại gây dị tượng trong mưa, cậu chọn toàn lối nhỏ, vòng vèo ra Đông Môn.')], am=dict(nen=[['suoi', 0.15]]))
shot('s06', dai=4.4, **HK(), nv=dict(vl=dict(ma=VL, hd=[di([2, 0.2], [-1, 0.2], 0, 4.4, chuky=1.3)])), hu=[MUA, dict(loai='mua-hut', nv='vl', tu=0.5, den=4.4)], cham=[[1.0, 3.4, 0.45]],
     may=[cam('vl', bo='nguc', goc=35, xa=0.75, fov=32)], hk=dict(loc='brightness(0.85) saturate(0.7)'), am=dict(sfx=[['chuong-cao', 1.2, 0.08, 0.3], ['chuong-cao', 2.0, 0.08, 0.3], ['chuong-cao', 2.8, 0.08, 0.3]], nen=[['suoi', 0.15]]))
shot('s07', dai=2.2, **HK(), nv=dict(vl=dict(ma=VL, hd=[di([-1, 0.2], [-3, 0.2], 0, 2.2, chuky=0.9, p=dict(handL=[0.08, 1.25, 0.2], fingL='cam'))], nhin=[[0, 'nv:vl:nguc'], [1.0, [-6, 1.3, 0]]], bieucam_co=dict(angry=0.4, sad=0.3))), hu=[MUA],
     may=[cam('vl', goc=-30, xa=0.85, fov=30)], thoai=[nghi(0.3, 'Có ai thấy thì xong đời.')])
shot('s08', dai=4.0, boicanh='hoc-giau', gio='may-xam', nv=dict(vl=dict(ma=VL, hd=[dict(hd='mu-nuoc', vi=[0.4, -0.3], huong=180, chuky=1.0), dung([0.4, -0.2], 160, t0=2.8)], nhin=[[2.8, [-3, 1.4, 2]]])), hu=[MUA, dict(loai='vat', ten='ho-lo', vi=[-0.2, 0.0, -0.9])],
     may=[dict(t=0, vi=[2.2, 1.3, 1.4], nhin=[0.4, 0.5, -0.8], fov=42)], thoai=[nghi(0.4, 'Giấu trong phòng không yên. Chờ mưa tạnh rồi lấy.')])
# ---------- C. Lưu quay ngoắt ----------
LUU0 = lambda **k: dict(ma=LUU, hd=[dung([-5.9, -1.0], 180, **k)], nhin=[[0, 'nv:vl']])
VL_TVX = lambda **k: dict(ma=VL, hd=[dung([-5.7, 0.2], 0, **k)], nhin=[[0, 'nv:luu']])
shot('s09', dai=3.4, **HK(), nv=dict(vl=dict(ma=VL, hd=[tt([-5.7, 0.2], 0, spine=[0.5, 0, 0], handR=[-0.15, 0.55, 0.35], fingR='cam'), dung([-5.7, 0.2], 0, t0=1.2)], nhin=[[1.2, 'nv:luu']]),
     luu=dict(ma=LUU, hd=[di([-6.0, -2.4], [-5.9, -1.0], 0.8, 1.6), dung([-5.9, -1.0], 180, t0=1.6)], nhin=[[1.6, 'nv:vl']], bieucam=[[1.6, dict(surprised=0.6)], [2.3, dict(happy=1)]])), hu=[MUA],
     may=[dict(t=0, vi=[-4.2, 1.4, 1.8], nhin=[-5.8, 1.1, -0.5], fov=40)], am=dict(sfx=[['go', 0.8, 0.3]]))
shot('s10', dai=4.2, **HK(), nv=dict(luu=dict(ma=LUU, hd=[di([-5.9, -1.0], [-5.8, -0.4], 0, 0.5, chuky=0.5), tt([-5.8, -0.4], 180, handR=[-0.1, 1.0, 0.35], handL=[0.1, 1.0, 0.35], fingL='cam', fingR='cam')], cam=[['thung', 'rightHand']], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=1)),
     vl=VL_TVX()), may=[dict(t=0, vi=[-4.0, 1.5, 0.6], nhin=[-5.8, 1.2, -0.2], fov=38)], thoai=[noi('luu', 'luu', 0.6, 'Ôi, chẳng phải Vương sư đệ đây sao! Cha mẹ ở nhà khoẻ cả chứ? Mấy hôm đệ đi, sư huynh nhớ đệ lắm đấy!')])
shot('s11', dai=3.4, **HK(), nv=dict(vl={**VL_TVX(), 'bieucam_co': dict(angry=0.2)}), may=[cam('vl', goc=30, xa=0.8, fov=30)],
     thoai=[nghi(0.2, 'Bộ mặt này quen lắm… giống hệt họ hàng nhà ta.'), noi('vl', 'vl', 2.0, 'Cha mẹ đệ vẫn khoẻ, không dám phiền sư huynh.')])
shot('s12', dai=5.2, **HK(), nv=dict(luu=dict(ma=LUU, hd=[tt([-5.8, -0.4], 180, handR=[-0.05, 1.3, 0.2], fingR='fist'), tt([-5.8, -0.4], 180, handR=[-0.3, 1.2, 0.4], fingR='palm')], cam=[['thung', 'leftHand']], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.9))),
     may=[cam('luu', goc=-25, xa=1.1, fov=32)], thoai=[noi('luu', 'luu', 0.2, 'Sư đệ à, sau này không cần ngày nào cũng dậy sớm thế đâu! Mười chum nước hôm trước là sư huynh đùa thôi! Từ nay mỗi ngày một chum, đầy hay không kệ nó, tới bữa cứ đi ăn. Ai làm khó đệ — cứ xưng tên sư huynh!')])
S[-1]['nv']['luu']['hd'][1]['t0'] = 2.4
shot('s13', dai=2.6, **HK(), nv=dict(vl=VL_TVX()), may=[cam('vl', goc=30, xa=0.9, fov=32)], thoai=[noi('vl', 'vl', 0.3, 'Sư huynh… có việc gì cần đệ làm à?')])
shot('s14', dai=4.8, **HK(), nv=dict(luu=dict(ma=LUU, hd=[dung([-5.8, -0.4], 200, 'khoanh'), dung([-5.8, -0.4], 180, 'buong', t0=2.6, tu_huong=200)], nhin=[[0, [-3, 1.5, 2]], [2.4, 'nv:vl']], bieucam=[[0, dict(angry=0.3)], [2.4, dict(happy=0.5, blink=0.3)]])),
     may=[cam('luu', goc=-25, xa=1.1, fov=32)], thoai=[noi('luu', 'luu', 0.2, 'Sư đệ nói thế là khách sáo rồi! Sư huynh là loại người thế à? Hôm nay mưa — nghỉ đi. À phải rồi… mấy hôm trước Tôn trưởng lão tìm đệ đấy. Đệ về rồi thì nên tới chỗ trưởng lão báo một tiếng.')])
shot('s15', dai=3.4, **HK(), nv=dict(vl=dict(ma=VL, hd=[dung([-5.7, 0.2], 0, 'sau', p=dict(head=[-0.15, 0, 0]))], bieucam=[[0.4, dict(surprised=0.4)], [1.2, dict(happy=0.3, blink=0.55)]])), may=[cam('vl', goc=30, xa=0.8, fov=30)],
     thoai=[noi('vl', 'vl', 1.8, 'Ừm.')])
shot('s16', dai=3.6, **HK(), nv=dict(luu=dict(ma=LUU, hd=[dung([-5.8, -0.4], 180)], nhin=[[0, 'nv:vl']], bieucam_co=dict(surprised=0.7, sad=0.5))), may=[cam('luu', goc=-20, xa=0.8, fov=30)],
     thoai=[nghi(0.2, 'Nó kiêu thật rồi! Đúng là có chống lưng! Mười ba năm làm ký danh, chưa từng thấy trưởng lão nào đích thân đi tìm một ký danh… Không sợ vạn lần, chỉ sợ một lần!', vai='luu', nv='luu')])
shot('s17', dai=4.2, **HK(), nv=dict(luu=dict(ma=LUU, hd=[tt([-5.8, -0.4], 180, handR=[-0.08, 1.2, 0.2], fingR='cam'), tt([-5.8, -0.4], 180, handR=[0.05, 1.1, 0.5], fingR='cam')], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.6, sad=0.3)),
     vl=dict(ma=VL, hd=[dung([-5.7, 0.2], 0), tt([-5.7, 0.2], 0, handR=[-0.05, 1.1, 0.45], fingR='cam')], nhin=[[0, 'nv:luu']])), may=[dict(t=0, vi=[-4.0, 1.5, 0.6], nhin=[-5.8, 1.2, -0.2], fov=38)],
     thoai=[noi('luu', 'luu', 0.2, 'Sư đệ, vừa gặp đệ là ta thấy như quen từ lâu — chút quà mọn, đệ nhất định phải nhận…'), noi('vl', 'vl', None, 'Sư huynh có lòng, đệ xin nhận. Trưởng lão đang đợi — mai đệ lại tới hàn huyên.')])
S[-1]['nv']['luu']['hd'][1]['t0'] = 0.8; S[-1]['nv']['vl']['hd'][1]['t0'] = 1.2; S[-1]['thoai'][1].pop('at'); S[-1]['nv']['vl']['cam'] = [['bua-vang', 'rightHand', dict(rot=[1.4, 0, 0])]]
shot('s18', dai=3.6, **HK('sang'), nv=dict(vl=dict(ma=VL, hd=[di([0, 0.3], [4, 0.3], 0, 1.4), dung([4, 0.3], 90, t0=1.4), dung([4, 0.3], -90, t0=1.8, tu_huong=90), dung([4, 0.3], 90, t0=3.0, tu_huong=-90), di([4, 0.3], [7, 0.3], 3.2, 3.6, chuky=0.8)], bieucam_co=dict(angry=0.2))),
     may=[dict(t=0, vi=[3.0, 1.5, 4.0], nhin=[4, 1.1, 0], fov=42)], thoai=[nghi(1.4, 'Trưởng lão đích thân tìm ta… chẳng lẽ lão biết ta có hạt châu? Không đi — càng bị nghi. Châu không ở trên người. Cứ giả ngốc.')])
# ---------- D. bị tra ----------
shot('s19', dai=3.4, **CV, nv=dict(by=dict(ma=BY, hd=[dung([0, 9.6], 180, 'sau')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(surprised=0.5)], [1.0, dict(happy=0.4)]]), vl=dict(ma=VL, hd=[dung([0, 11.2], 0)], nhin=[[0, 'nv:by']])),
     may=[dict(t=0, vi=[0.9, 0.9, 12.6], nhin=[0, 1.7, 9.6], fov=40)], thoai=[noi('by', 'by', 0.8, 'Sao — lại về thăm nhà à?')])
shot('s20', dai=2.6, **CV, nv=dict(by=dict(ma=BY, hd=[dung([0, 9.6], 180, 'sau')]), vl=dict(ma=VL, hd=[dung([0, 11.2], 0)])), hu=[dict(loai='la-bay', n=40, tam=[-5.5, 4, 2], r=3, toc=3)],
     may=[dict(t=0, vi=[3.0, 1.4, 14.5], nhin=[0, 2.4, 6], fov=48)], hk=dict(rung=[[0.3, 0.12]]), thoai=[dict(vai='ton', at=0.3, to=1.3, vong=True, text='Mau đưa nó tới đây! Không được chậm trễ!')])
shot('s21', dai=2.4, **CV, nv=dict(by=dict(ma=BY, hd=[dung([0, 9.6], 180, 'sau'), dung([0, 9.6], 0, 'sau', t0=1.4, tu_huong=180)], nhin=[[0, 'nv:vl']], bieucam_co=dict(blink=0.4, angry=0.2))), may=[cam('by', goc=20, xa=0.9, fov=30)])
VR = VUON('sang')
TON0 = lambda **k: dict(ma=TON, hd=[dung([-2.0, 3.7], -76, 'sau', **k)], nhin=[[0, 'nv:vl']])
VLV = lambda **k: dict(ma=VL, hd=[dung([-3.6, 4.1], 104, **k)], nhin=[[0, 'nv:ton']])
shot('s22', dai=3.6, **VR, nv=dict(by=dict(ma=BY, hd=[dung([-6.0, 3.0], 90, 'sau'), di([-6.0, 3.0], [-9, 2], 1.8, 3.6)]), vl=dict(ma=VL, hd=[di([-6.2, 4.2], [-3.6, 4.1], 0.6, 2.4), dung([-3.6, 4.1], 104, t0=2.4)]),
     ton=dict(ma=TON, hd=[di([5.2, 3.9], [-2.0, 3.7], 0.6, 3.6, tay='sau')])), hu=[dict(loai='bui-nang')], may=[dict(t=0, vi=[-8.0, 1.6, 7.4], nhin=[-2.5, 1.0, 1.0], fov=46)])
shot('s23', dai=3.6, **VR, nv=dict(ton=TON0(), vl=VLV()), hu=[dict(loai='than-thuc', vi=[-3.6, 0, 4.1], tu=0.7, r=1.6)], cham=[[0.6, 2.0, 0.45]],
     may=[dict(t=0, vi=[-3.5, 1.1, 4.7], nhin=[-2.0, 1.55, 3.7], fov=34)], am=dict(sfx=[['huyen-ao', 0.6, 0.3, 1.6]]))
shot('s24', dai=2.4, **VR, nv=dict(vl={**VLV(), 'bieucam_co': dict(surprised=0.5, sad=0.3), 'khong_chop': True}), may=[cam('vl', goc=-30, xa=0.75, fov=30)], thoai=[nghi(0.3, 'Như bị nhìn thấu… cả trong lẫn ngoài.')])
shot('s25', dai=3.4, **VR, nv=dict(ton=TON0(), vl=VLV()), may=[dict(t=0, vi=[-1.4, 1.5, 6.2], nhin=[-2.8, 1.3, 3.9], fov=40)],
     thoai=[noi('ton', 'ton', 0.2, 'Vương Lâm. Về lúc nào?'), noi('vl', 'vl', None, 'Đệ tử về đêm qua. Sáng nay nghe Lưu sư huynh ở Tạp Vụ Xứ nói lão nhân gia tìm, đệ tử tới ngay.')])
S[-1]['thoai'][1].pop('at')
shot('s26', dai=2.6, **VR, nv=dict(ton=dict(ma=TON, hd=[dung([-2.0, 3.7], -76, 'sau'), dict(hd='dung-kiem', t0=0.8, duong=[[0.8, -2.0, 0, 3.7], [2.6, 4, 9, -6]], lech=0)]),
     vl=dict(ma=VL, hd=[dung([-3.6, 4.1], 104), dict(hd='bi-kep', t0=0.5, vi=[0, 0], huong=0)], theo_nv=None, bieucam=[[0.5, dict(surprised=1, aa=0.6)]])), hu=[dict(loai='may-bay', nv='ton', tu=0.8, den=2.6, co=1.2)],
     may=[dict(t=0, vi=[-6.5, 1.3, 7.5], nhin=[-2.6, 1.4, 3.8], fov=44, den=dict(nhin=[0, 5, -2]))], hk=dict(rung=[[0.8, 0.15]]), am=dict(sfx=[['vut', 0.8, 0.6, 1.4]]))
S[-1]['nv']['vl'].pop('theo_nv'); S[-1]['nv']['vl']['hd'] = [dung([-3.6, 4.1], 104)]; S[-1]['nv']['vl']['an'] = [[0.8, True]]  # bị xách đi cùng mây (cảnh sau thấy rõ)
shot('s27', dai=2.2, boicanh='tren-may', gio='sang', nv=dict(ton=dict(ma=TON, hd=[dict(hd='dung-kiem', duong=[[0, 0, 0, 0], [2.2, 0.01, 0, 0]], lech=0)], bieucam_co=dict(angry=0.4)),
     vl=dict(ma=VL, theo_nv=dict(nv='ton', lech=[0.35, 0.45, 0.1]), hd=[dict(hd='bi-kep', vi=[0, 0], huong=0)], bieucam_co=dict(sad=0.8, surprised=0.6))), hu=[dict(loai='may-bay', nv='ton', tu=0, den=2.2, co=1.2)],
     may=[cam('ton', goc=40, xa=2.6, cao=0.2, fov=40)], hk=dict(toc=[0, 2.2, 0.5, 0.5]), am=dict(sfx=[['gio-manh', 0, 0.5, 2.2]]))
P2 = PHONG('sang', cuaSang='#f0e0b0')
shot('s28', dai=3.4, **P2, nv=dict(ton=dict(ma=TON, hd=[dung([0.2, 1.2], 0, 'sau')], bieucam_co=dict(blink=0.8)), vl=dict(ma=VL, hd=[dict(hd='bi-day', vi=[0.6, 1.3], den=[2.0, 1.4], huong=-90, bay=0.4, cao=0.2), dung([2.0, 1.4], -90, t0=1.0)])),
     hu=[dict(loai='than-thuc', vi=[0.2, 0, 1.2], tu=1.2, r=4), dict(loai='bui-nang')], may=[dict(t=0, vi=[-0.8, 1.5, 2.6], nhin=[0.6, 1.0, 0.0], fov=46)], hk=dict(va=[[0.45, 0.35]]), am=dict(sfx=[['cop', 0.45, 0.5], ['huyen-ao', 1.2, 0.3, 1.8]]))
shot('s29', dai=3.0, **P2, nv=dict(ton=dict(ma=TON, hd=[di([0.2, 1.2], [-0.5, -0.1], 0.4, 1.2), tt([-0.5, -0.1], 180, spine=[0.6, 0, 0], handR=[-0.1, 0.4, 0.5], fingR='cam'), tt([-0.5, -0.1], 180, t0=2.2, handR=[-0.05, 1.2, 0.35], fingR='cam')], cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]])),
     hu=[dict(loai='bui-nang')], may=[dict(t=0, vi=[0.8, 1.3, 1.2], nhin=[-0.6, 0.7, -0.5], fov=42)], thoai=[noi('ton', 'ton', 0.3, 'Ồ?')])
S[-1]['nv']['ton']['hd'][2]['t0'] = 2.2; S[-1]['nv']['ton']['hd'][1]['t0'] = 1.2
shot('s30', dai=2.8, **P2, nv=dict(vl=dict(ma=VL, hd=[dung([2.0, 1.4], -90)], nhin=[[0, 'nv:ton']], bieucam_co=dict(neutral=1), gat=[[1.0, 0.08]]), ton=dict(ma=TON, hd=[dung([-0.5, -0.1], 60)])), may=[cam('vl', goc=-30, xa=0.75, fov=30)],
     thoai=[nghi(0.5, 'Hồ lô!… Nghĩ mau, nghĩ mau!')])
TON_HL = lambda **k: dict(ma=TON, hd=[tt([-0.5, -0.1], 60, handR=[-0.05, 1.2, 0.35], handL=[0.05, 1.15, 0.33], fingR='cam', fingL='cam', **k)], cam=HL, nhin=[[0, 'nv:ton:tayP']])
VL_P = lambda **k: dict(ma=VL, hd=[dung([2.0, 1.4], -90, **k)], nhin=[[0, 'nv:ton']])
shot('s31', dai=3.6, **P2, nv=dict(ton=TON_HL(), vl=VL_P()), may=[cam('ton', goc=-30, xa=1.0, fov=32)], thoai=[noi('ton', 'ton', 0.6, 'Vương Lâm. Trong hồ lô này — đựng gì?')])
shot('s32', dai=5.6, **P2, nv=dict(vl=dict(ma=VL, hd=[tt([2.0, 1.4], -90, handR=[-0.25, 1.15, 0.35], handL=[0.25, 1.1, 0.35], fingR='palm', fingL='palm'), tt([2.0, 1.4], -90, t0=2.0, handR=[-0.3, 1.3, 0.3], fingR='sword')], nhin=[[0, 'nv:ton']], bieucam_co=dict(happy=0.5, surprised=0.3)), ton=TON_HL()),
     may=[dict(t=0, vi=[0.9, 1.5, 2.8], nhin=[0.8, 1.2, 0.6], fov=42)], thoai=[noi('vl', 'vl', 0.2, 'Trưởng lão, trong đó là nước suối trên núi ạ! Nước suối thần lắm — mỗi lần mệt uống vào là khoẻ ngay. Trưởng lão muốn thì Tạp Vụ Xứ còn cả mười chum!')])
shot('s33', dai=3.0, **P2, nv=dict(ton=dict(ma=TON, hd=[tt([-0.5, -0.1], 60, handR=[-0.02, 1.52, 0.18], fingR='cam')], cam=HL, bieucam=[[1.2, dict(surprised=1)]])), hu=[dict(loai='suong', vi=[-0.45, 1.6, 0.0], tu=0.6)],
     may=[cam('ton', goc=-20, xa=0.7, fov=30)], am=dict(sfx=[['vut-nhanh', 0.6, 0.15, 0.4]]))
shot('s34', dai=3.0, **P2, nv=dict(ton=dict(ma=TON, hd=[tt([-0.5, -0.1], 60, handR=[-0.05, 1.2, 0.35], fingR='cam', spine=[0.1, 0, 0])], cam=HL, nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.8))), may=[cam('ton', goc=-25, xa=0.75, fov=30)],
     thoai=[noi('ton', 'ton', 0.2, 'Ai hỏi ngươi nước suối! Nói — hồ lô này lấy ở đâu? Nói mau!')])
shot('s35', dai=3.2, **P2, nv=dict(vl=dict(ma=VL, hd=[tt([2.0, 1.4], -90, handR=[-0.05, 1.7, 0.05], fingR='relax')], nhin=[[0, 'nv:ton']], bieucam_co=dict(surprised=0.4))), may=[cam('vl', goc=-25, xa=0.85, fov=30)],
     thoai=[noi('vl', 'vl', 0.2, 'Trưởng lão, hồ lô này có gì không ổn ạ? Lúc gánh nước con thấy nó trôi từ thượng nguồn xuống, thấy đẹp nên vớt lên.')])
shot('s36', dai=5.2, **P2, nv=dict(ton={**TON_HL(), 'nhin': [[0, 'nv:vl']], 'bieucam_co': dict(blink=0.5, happy=0.2)}), may=[cam('ton', goc=-15, xa=0.85, fov=30)],
     thoai=[nghi(0.2, 'Linh khí trong hồ lô này dồi dào vô cùng. Phàm nhân uống không hấp thu được, chỉ thấy khoẻ — điểm này nó không nói dối. Đem luyện đan… chắc chắn tốt. Cỏ héo — chắc cũng vì thứ này.', vai='ton', nv='ton')])
shot('s37', dai=3.0, **P2, nv=dict(ton=TON_HL()), may=[cam('ton', bo='tayP', goc=10, xa=0.32, cao=0.05, fov=28)])
shot('s38', dai=4.0, **P2, nv=dict(ton=dict(ma=TON, hd=[tt([-0.5, -0.1], 60, handR=[-0.05, 1.2, 0.35], fingR='cam'), dict(hd='di', t0=0.6, tu=[-0.5, -0.1], den=[0.4, 0.5], t1=1.2)], cam=HL, nhin=[[0, 'nv:vl']], bieucam_co=dict(angry=0.9)), vl=VL_P()),
     may=[dict(t=0, vi=[1.6, 0.8, 2.2], nhin=[0.2, 1.5, 0.3], fov=40)], thoai=[noi('ton', 'ton', 1.0, 'Vương Lâm, ngươi to gan thật — dám lừa cả trưởng lão! Xem ra ngươi ở Hằng Nhạc chán rồi!')])
S[-1]['nv']['ton']['hd'].append(tt([0.4, 0.5], 60, t0=1.2, handR=[-0.05, 1.2, 0.35], fingR='cam'))
TON_GAN = lambda **k: dict(ma=TON, hd=[tt([0.4, 0.5], 60, handR=[-0.05, 1.2, 0.35], fingR='cam', **k)], cam=HL, nhin=[[0, 'nv:vl']])
shot('s39', dai=2.6, **P2, nv=dict(vl={**VL_P(), 'bieucam_co': dict(surprised=0.5, sad=0.4)}, ton=TON_GAN()), may=[cam('vl', goc=-25, xa=0.85, fov=30)], thoai=[noi('vl', 'vl', 0.2, 'Trưởng lão, con không lừa ạ! Tạp Vụ Xứ thật sự có mười chum nước suối…')])
shot('s40', dai=4.6, **P2, nv=dict(ton={**TON_GAN(), 'hd': [tt([0.4, 0.5], 60, handR=[0.1, 1.45, 0.55], fingR='cam')], 'bieucam_co': dict(angry=0.8, happy=0.3)}, vl=VL_P()), may=[dict(t=0, vi=[1.4, 1.5, -0.6], nhin=[1.0, 1.3, 0.9], fov=38)],
     thoai=[noi('ton', 'ton', 0.2, 'Còn giả ngốc! Ta hỏi cái hồ lô! Cuống nó rõ ràng mới bị bẻ — ngươi bảo vớt ở suối? Ta cho ngươi cơ hội cuối cùng: nói ra lấy nó ở đâu. Bằng không — hôm nay ta đuổi ngươi khỏi Hằng Nhạc!')])
VL_LIEU = lambda **k: dict(ma=VL, hd=[di([2.0, 1.4], [1.5, 1.2], 0.3, 0.9), tt([1.5, 1.2], -100, spine=[-0.15, 0, 0], handR=[-0.2, 0.9, 0.15], handL=[0.2, 0.9, 0.15], fingR='fist', fingL='fist')], nhin=[[0, 'nv:ton']], bieucam_co=dict(angry=0.9, sad=0.3))
S_ = VL_LIEU(); S_['hd'][1]['t0'] = 0.9
shot('s41', dai=6.0, **P2, nv=dict(vl=S_, ton=TON_GAN()), may=[cam('vl', goc=-35, xa=1.2, fov=34), dict(t=2.6, vi=dict(nv='vl', bo='dau', goc=-35, xa=1.2), nhin=dict(nv='vl', bo='dau'), fov=34, den=dict(fov=32))],
     thoai=[noi('vl', 'vl', 0.5, 'Đuổi thì đuổi! Ở Hằng Nhạc ngoài gánh nước ra chẳng có gì hết! Mười chum nước, cả tuần con không được một bữa cơm — không có khoai mẹ cho thì con chết đói lâu rồi! Đây là tu tiên à — đi chịu tội thì có!')])
S2 = VL_LIEU(); S2['hd'] = [S2['hd'][1]]; S2['hd'][0].pop('t0', None)
shot('s42', dai=4.4, **P2, nv=dict(vl=S2, ton=dict(ma=TON, hd=[tt([0.4, 0.5], 60, handR=[-0.05, 1.2, 0.35], fingR='cam'), di([0.4, 0.5], [0.15, 0.3], 2.4, 2.9)], cam=HL, nhin=[[0, 'nv:vl']], bieucam=[[2.4, dict(surprised=0.6)]])),
     may=[dict(t=0, vi=[1.0, 1.5, 2.9], nhin=[0.9, 1.2, 0.7], fov=42)], thoai=[noi('vl', 'vl', 0.2, 'Con vớt được cái hồ lô khó khăn lắm — lão muốn thì cứ cầm lấy! Cuống có hay không thì liên quan gì tới con? Biết đâu ai bẻ rồi vứt xuống suối — lão hỏi con, con biết hỏi ai!')])
TON_L = lambda **k: dict(ma=TON, hd=[tt([0.15, 0.3], 60, handR=[-0.05, 1.2, 0.35], fingR='cam', **k)], cam=HL, nhin=[[0, 'nv:vl']])
shot('s43', dai=5.0, **P2, nv=dict(ton={**TON_L(), 'nhin': [[0, [-0.9, 0.3, -0.9]], [1.6, 'nv:ton:tayP'], [3.0, 'nv:vl']], 'bieucam_co': dict(blink=0.5, angry=0.3)}), hu=[dict(loai='vat', ten='khoai', vi=[-0.9, 0.5, -0.8])],
     may=[cam('ton', goc=-15, xa=0.85, fov=30)], thoai=[nghi(0.2, 'Hồ lô này ta lấy chắc rồi. Nhưng cướp bảo vật của một ký danh còn đuổi nó đi — truyền ra ngoài, lão phu mất hết danh dự. Sư huynh đệ mà biết, thế nào cũng tới chia phần. Mà thằng ranh này — chắc còn nhiều hồ lô nữa.', vai='ton', nv='ton')])
shot('s44', dai=4.6, **P2, nv=dict(ton=dict(ma=TON, hd=[tt([0.15, 0.3], 60, handR=[-0.05, 1.2, 0.35], fingR='cam'), dict(hd='tay-vai', t0=1.0, vi=[0.75, 0.75], huong=60, nv='vl', vai='trai')], cam=HL, nhin=[[0, 'nv:vl']], bieucam=[[0.2, dict(happy=0.7, sad=0.3)]]), vl=dict(S2, bieucam_co=dict(angry=0.4))),
     may=[dict(t=0, vi=[1.0, 1.5, 2.9], nhin=[0.9, 1.2, 0.7], fov=42)], thoai=[noi('ton', 'ton', 0.4, 'Đứa nhỏ này cũng khổ thật. Cả tuần không được ăn… chuyện này trước giờ ta không biết. Hôm nay biết rồi, nhất định ta sẽ xử lý. Ký danh cũng là đệ tử Hằng Nhạc mà!')])
shot('s45', dai=3.6, **P2, nv=dict(ton={**TON_L(), 'bieucam_co': dict(happy=0.6)}), may=[cam('ton', goc=-25, xa=0.8, fov=30)], thoai=[noi('ton', 'ton', 0.2, 'Vương Lâm, hồ lô này ta lấy. Nhưng ta không bạc đãi ngươi — làm đồng tử của ta, có chịu không?')])
shot('s46', dai=3.0, **P2, nv=dict(vl=dict(ma=VL, hd=[dung([1.5, 1.2], 160, 'khoanh')], nhin=[[0, [3, 1.3, 2]]], bieucam_co=dict(angry=0.5, sad=0.3))), may=[cam('vl', goc=-20, xa=0.85, fov=30)],
     thoai=[noi('vl', 'vl', 0.2, 'Không chịu. Đồng tử là đầy tớ. Cha con mà biết con đi làm nô tài cho người ta — cha đánh chết con.')])
shot('s47', dai=3.0, **P2, nv=dict(ton=dict(ma=TON, hd=[tt([0.15, 0.3], 60, handR=[-0.05, 1.2, 0.35], fingR='cam'), tt([0.15, 0.3], 60, handR=[-0.05, 1.2, 0.35], handL=[0.25, 1.45, 0.35], fingL='palm', fingR='cam'), tt([0.15, 0.3], 60, handR=[-0.05, 1.2, 0.35], fingR='cam')], cam=HL, gio_toc=[[0.6, [0, 2, 0]], [1.8, [0, 0, 0]]], bieucam_co=dict(angry=1))),
     hu=[dict(loai='loe-diem', vi=[0.55, 1.45, 0.55], tu=0.6, mau='trang', co=0.6), dict(loai='cuon-gio', tam=[0.15, 0, 0.3], tu=0.6, den=1.8, r=1.2, cao=0.6)], may=[cam('ton', goc=-25, xa=1.1, fov=32)], hk=dict(rung=[[0.6, 0.1]]),
     thoai=[dan(1.9, 'Ký danh nào mà chẳng tranh nhau làm đồng tử của trưởng lão…')], am=dict(sfx=[['gio-manh', 0.6, 0.3, 1.2]]))
S[-1]['nv']['ton']['hd'][1]['t0'] = 0.6; S[-1]['nv']['ton']['hd'][2]['t0'] = 1.8
shot('s48', dai=3.4, **P2, nv=dict(ton=dict(ma=TON, hd=[tt([0.15, 0.3], 60, handR=[-0.05, 1.2, 0.35], fingR='cam'), dict(hd='dung-kiem', t0=2.2, duong=[[2.2, 0.15, 0, 0.3], [3.4, 0.4, 0.6, 3.5]], lech=0)], cam=HL, an=[[3.0, True]], bieucam_co=dict(angry=0.8)), vl=dict(S2)),
     hu=[dict(loai='may-bay', nv='ton', tu=2.2, den=3.0)], may=[dict(t=0, vi=[1.0, 1.5, 2.9], nhin=[0.9, 1.2, 0.7], fov=42)], thoai=[noi('ton', 'ton', 0.2, 'Thôi được. Ta nhận ngươi làm đệ tử. Ta đi bẩm chưởng môn. Ngươi thu dọn hành lý, tới vườn ta mà chờ.')], am=dict(sfx=[['vut', 2.2, 0.4, 0.8]]))
# ---------- E. nhập môn Tôn ----------
shot('s49', dai=3.6, **P2, nv=dict(vl=dict(ma=VL, hd=[dung([1.5, 1.2], 0)], nhin=[[0, [0.4, 1.4, 3]]], bieucam=[[0, dict(angry=0.5)], [2.0, dict(happy=0.5)]])), may=[cam('vl', goc=20, xa=0.8, fov=30)],
     thoai=[nghi(0.3, 'Lão già này lòng dạ bất chính. Nói là nhận đệ tử, thực ra muốn moi thêm hồ lô. Hồ lô à… trong núi thiếu gì. Quan trọng là — ta được làm nội môn đệ tử. Ta được tu luyện.')], am=dict(nhac='lang', nhac_to=0.35))
shot('s50', dai=3.0, **P2, hu=[dict(loai='vat', ten='khoai', vi=[0.35, 0.66, -1.9]), dict(loai='vat', ten='khoai', vi=[0.15, 0.66, -2.05], rot=[0, 1, 0]), dict(loai='vat', ten='khoai', vi=[0.28, 0.7, -2.0], rot=[0, 2, 0])],
     nv=dict(vl=dict(ma=VL, hd=[tt([0.25, -1.4], 180, spine=[0.35, 0, 0], handR=[-0.05, 0.75, 0.35], fingR='cam')])), may=[dict(t=0, vi=[0.9, 1.3, -0.9], nhin=[0.25, 0.7, -2.0], fov=36)])
shot('s51', dai=3.8, **CV, nv=dict(vl=dict(ma=VL, hd=[di([0, 9.4], [-2.6, 4.2], 0, 3.8)], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]]), by=dict(ma=BY, hd=[dict(hd='toa-thien', vi=[-4.6, 2.1], cao=2.48, huong=60)], nhin=[[0, 'nv:vl']], bieucam_co=dict(blink=0.5, happy=0.3))),
     may=[dict(t=0, vi=[1.5, 1.7, 8], nhin=[-3, 1.8, 2.5], fov=48)], thoai=[noi('by', 'by', 0.6, 'Sư phụ rác nhận đệ tử rác — đúng là xứng đôi.', to=0.7), dan(2.4, 'Chưởng môn đã ban tin: Tôn sư thúc nhận Vương Lâm làm đệ tử.')])
VC = VUON('chieu')
shot('s52', dai=3.4, **VC, nv=dict(ton=dict(ma=TON, hd=[di([-6.2, 3.9], [-3.4, 3.2], 0, 1.6, tay='sau', chuky=0.8), dung([-3.4, 3.2], 80, 'sau', t0=1.6)], bieucam_co=dict(angry=0.9))), hu=[dict(loai='may-bay', nv='ton', tu=0, den=0.6)],
     may=[dict(t=0, vi=[-1.0, 1.5, 6.0], nhin=[-4.0, 1.2, 3.4], fov=42)], thoai=[nghi(0.5, 'Vừa nói chuyện này trước mặt chưởng môn đã bị sư huynh đệ mỉa cho một trận! Đợi lấy hết hồ lô, luyện đan uống, tu vi tăng vọt — xem các ngươi còn cười nổi không!', vai='ton', nv='ton')],
     am=dict(sfx=[['go-duc', 0.2, 0.4]]))
TON_V = lambda **k: dict(ma=TON, hd=[dung([-3.4, 3.2], 80, 'sau', **k)], nhin=[[0, 'nv:vl']])
VL_V = lambda ma=VL, **k: dict(ma=ma, hd=[dung([-1.6, 3.0], -100, **k)], nhin=[[0, 'nv:ton']])
shot('s53', dai=4.6, **VC, nv=dict(ton={**TON_V(), 'hd': [dung([-3.4, 3.2], 80, 'sau'), tt([-3.4, 3.2], 80, t0=0.6, handR=[-0.2, 1.2, 0.5], fingR='palm')], 'bieucam_co': dict(angry=0.7)}, vl={**VL_V(), 'hd': [dung([-1.6, 3.0], -100), tt([-1.6, 3.0], -100, t0=1.0, handL=[0.05, 1.05, 0.35], handR=[-0.05, 1.05, 0.35], fingL='cam', fingR='cam')], 'cam': [['tui', 'rightHand']]}),
     may=[dict(t=0, vi=[-2.4, 1.5, 5.4], nhin=[-2.5, 1.2, 3.1], fov=40)], thoai=[noi('ton', 'ton', 0.3, 'Vương Lâm! Từ hôm nay ngươi là đệ tử của Tôn Đại Trụ ta! Tu tiên cho tử tế, đừng làm mất danh hiệu của sư phụ! Đây là túi trữ vật — thẻ thân phận nội môn. Áo, công pháp đều ở trong.')])
ten(S, 's53', 'Tôn Đại Trụ — sư phụ của Vương Lâm', tu=0.3)
shot('s54', dai=3.4, **VC, nv=dict(vl={**VL_V(), 'hd': [tt([-1.6, 3.0], -100, handL=[0.05, 1.05, 0.35], handR=[-0.05, 1.05, 0.35], fingL='cam', fingR='cam'), dung([-1.6, 3.0], -100, 'chap', t0=1.6, cui=0.55)], 'cam': [['tui', 'rightHand']], 'bieucam_co': dict(sad=0.5, happy=0.3)}),
     may=[cam('vl', goc=-25, xa=0.85, fov=30)], thoai=[noi('vl', 'vl', 1.8, 'Sư phụ.')], am=dict(nhac='lang', nhac_to=0.3))
shot('s55', dai=4.6, **VC, nv=dict(ton=dict(ma=TON, hd=[tt([-3.4, 3.2], 80, handR=[-0.1, 1.0, 0.35], fingR='cam'), tt([-3.4, 3.2], 100, t0=1.4, handR=[-0.3, 1.5, 0.2], fingR='relax')], cam=[['hon-da', 'rightHand']], nhin=[[0, 'nv:vl'], [1.2, [-5, 1.2, 3.8]]]), vl=VL_V()),
     hu=[dict(loai='cam-che', vi=[-5, 0, 3.8], r=1.5, tu=2.0, huong=90), dict(loai='vet-sang', a=[-3.6, 1.5, 3.3], b=[-4.9, 1.3, 3.7], tu=1.5, den=2.0)], cham=[[1.8, 3.0, 0.4]],
     may=[dict(t=0, vi=[-1.2, 1.5, 6.8], nhin=[-4.2, 1.2, 3.4], fov=44)], hk=dict(va=[[2.0, 0.5]]), thoai=[noi('ton', 'ton', 0.1, 'Từ nay ngươi ở gian phía sau. Không có lệnh ta — không được ra khỏi cửa.')], am=dict(sfx=[['keng', 2.0, 0.3], ['tach', 2.05, 0.6]]))
shot('s56', dai=2.2, **VC, nv=dict(vl={**VL_V(), 'nhin': [[0, [-5, 1.2, 3.8]]], 'bieucam_co': dict(surprised=0.7), 'khong_chop': True, 'cam': [['tui', 'rightHand']]}), may=[cam('vl', goc=-25, xa=0.75, fov=30)])
# ---------- F. tu luyện lần đầu ----------
shot('s57', dai=4.4, **NHO, nv=dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.6], 90, 'dui', p=dict(handL=[0.08, 1.0, 0.32], handR=[-0.08, 1.0, 0.32], fingL='cam', fingR='cam', spine=[0.25, 0, 0]))], nhin=[[0, 'nv:vl:tayP']], bieucam_co=dict(happy=0.5, surprised=0.3))),
     hu=[dict(loai='vat', ten='ao-do', vi=[-0.9, 0.52, -1.3]), dict(loai='vat', ten='tui', vi=[-0.9, 0.5, -1.7])], may=[dict(t=0, vi=[0.6, 1.2, -0.1], nhin=[-0.9, 0.8, -0.8], fov=40)],
     thoai=[dan(0.3, 'Ngưng Khí tam thiên — công pháp cơ bản nhất. Ngưng Khí kỳ có mười lăm tầng; luyện tới tầng ba mới được đọc phần sau.')])
S[-1]['nv']['vl']['cam'] = [['sach', 'rightHand']]
shot('s57b', dai=6.0, **NHO, hu=[dict(loai='ban', vi=[0.4, 0, -0.6], w=1.0, d=0.6, h=0.72), dict(loai='den-dau', vi=[0.6, 0.74, -0.7]), dict(loai='den-dau', vi=[0.2, 0.74, -0.75])],
     nv=dict(vl=dict(ma=VL, hd=[ngoi([0.4, 0.45, 0.05], 180, p=dict(handR=[-0.05, 0.85, 0.45], handL=[0.08, 0.85, 0.42], fingR='chi', fingL='cam', spine=[0.35, 0, 0])), ngoi([0.4, 0.45, 0.05], 180, t0=3.6, p=dict(handR=[-0.05, 0.95, 0.3], fingR='cam', head=[-0.2, 0, 0]))],
     cam=[['sach', 'leftHand']], nhin=[[0, [0.4, 0.76, -0.45]]], bieucam=[[0, dict(happy=0.4)], [3.6, dict(blink=1)]])), may=[cam('vl', goc=-30, xa=1.1, fov=34)],
     thoai=[dan(0.3, 'Ngưng khí — là thổ nạp linh khí trời đất, tích vào trong người, cải biến thể chất phàm nhân. Đây cũng là chỗ thử thách thiên tư nhất: linh căn đầy đủ thì hút linh khí nhanh; thiên tư bình thường — rất có thể cả đời không lên nổi quá tầng ba… có người đến tầng một cũng không tới được.'), nghi(None, 'Như nhặt được báu vật…')])
VLT = lambda **k: dict(ma=VLD, hd=[dict(hd='toa-thien', vi=[-0.9, -1.2], cao=0.48, huong=90, **k)])
shot('s58', dai=4.6, **NHO, nv=dict(vl=VLT()), may=[cam('vl', bo='nguc', goc=40, xa=1.4, cao=0.2, fov=36)], thoai=[dan(0.3, "Hít vào dài — thở ra chỉ bằng một phần ba. 'Nhất trường đoản tam' — kiểu thở trái lẽ thường, để hút linh khí nhanh nhất. Lần đầu linh khí vào người, sẽ thấy như kiến bò — đừng căng thẳng, thả lỏng thân tâm, tưởng tượng mình hoá thành hư không, hoà vào trời đất.")])
shot('s59', dai=3.2, **NHO, nv=dict(vl={**VLT(), 'bieucam': [[1.0, dict(sad=0.6, aa=0.4)], [2.2, dict(angry=0.3)]]}), may=[cam('vl', goc=40, xa=0.8, fov=30)], hk=dict(fade_ra=0.3),
     thoai=[nghi(1.0, 'Chẳng thấy gì cả… Nội môn toàn người linh căn đầy đủ — sách này viết cho họ. Không sao. Thử tiếp.')], am=dict(sfx=[['tach', 0.8, 0.2]]))
shot('s60', dai=2.6, boicanh='trong-nha', gio='chang-vang', bc=dict(cuaSang='#f0d8a8'), nv=dict(vl=VLT()), may=[dict(t=0, vi=[1.4, 1.5, 1.0], nhin=[0.2, 1.2, -1.0], fov=46)], chu=[dict(text='Sáng hôm sau', kieu='goc', tu=0.2, den=2.6)], hk=dict(fade_vao=0.4))
VS = VUON('sang-suong')
shot('s61', dai=4.0, **VS, nv=dict(vl=dict(ma=VLD, hd=[di([4.2, -4.2], [1.0, -0.6], 0, 2.4), dung([1.0, -0.6], 200, t0=2.4, p=dict(head=[-0.2, 0, 0]))], bieucam=[[2.4, dict(relaxed=0.6, blink=0.7)]])),
     may=[dict(t=0, vi=[-2.2, 1.5, 3.4], nhin=[2.0, 1.0, -2.0], fov=44)])
shot('s61b', dai=5.0, **VS, nv=dict(vl=dict(ma=VLD, hd=[dung([1.0, -0.6], 200, p=dict(handR=[-0.05, 1.55, 0.12], fingR='palm', head=[-0.2, 0, 0])), dung([1.0, -0.6], 200, t0=1.2, p=dict(head=[0, -0.6, 0])), dung([1.0, -0.6], 200, t0=3.0)],
     bieucam=[[0, dict(aa=1, blink=1)], [1.2, dict(sad=0.4)], [3.0, dict(angry=0.3)]])), may=[cam('vl', goc=-25, xa=1.1, fov=34)],
     thoai=[nghi(1.2, 'Giá lúc này được uống mấy ngụm nước suối trong hồ lô… đâu đến nỗi mệt thế này. Chưa được khinh suất. Chỗ giấu châu với mấy hồ lô sương — ta lục gần nửa ngọn núi mới tìm ra. Có người tình cờ đi ngang… cũng tuyệt đối không phát hiện được.')])
shot('s62', dai=4.4, **VS, nv=dict(vl=dict(ma=VLD, hd=[dict(hd='toa-thien', vi=[1.0, -0.6], huong=200)])), hu=[dict(loai='to-linh-khi', nv='vl', tu=0.3, den=4.4, tu_vung=[-3, 4, -4, 2])], cham=[[0.8, 3.6, 0.6]],
     may=[cam('vl', bo='nguc', goc=30, xa=1.2, cao=0.15, fov=34)], am=dict(sfx=[['huyen-ao', 0.6, 0.2, 3.4]]))
shot('s63', dai=2.4, **VS, nv=dict(vl=dict(ma=VLD, hd=[dict(hd='toa-thien', vi=[1.0, -0.6], huong=200)], bieucam=[[0.6, dict(happy=0.8, blink=1)]])), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=2.4, tu_vung=[-3, 4, -4, 2])],
     may=[cam('vl', goc=15, xa=0.75, fov=30)], thoai=[nghi(0.8, 'Kiến bò… là đây!')])
shot('s64', dai=2.6, **VS, nv=dict(vl=dict(ma=VLD, hd=[dict(hd='toa-thien', vi=[1.0, -0.6], huong=200), dung([1.2, -0.2], 200, t0=1.4)], bieucam=[[0.3, dict(surprised=0.6)]]), ton=dict(ma=TON, hd=[dung([5.3, -4.2], -40, 'sau')], bieucam_co=dict(angry=0.9, aa=0.5))),
     hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=0.3, tu_vung=[-3, 4, -4, 2])], may=[dict(t=0, vi=[-1.2, 1.5, 2.6], nhin=[2.4, 1.1, -2.4], fov=46)], hk=dict(rung=[[0.3, 0.1]]),
     thoai=[noi('ton', 'ton', 0.2, 'Vương Lâm! Làm gì đấy? Ra ngay!', to=1.2)])
TON_H = lambda **k: dict(ma=TON, hd=[dung([5.3, -4.2], -7, 'sau', **k)], nhin=[[0, 'nv:vl']])
VL_H = lambda **k: dict(ma=VLD, hd=[dung([5.0, -1.8], 173, **k)], nhin=[[0, 'nv:ton']])
shot('s65', dai=4.6, **VS, nv=dict(ton={**TON_H(), 'bieucam_co': dict(angry=0.7)}, vl={**VL_H(), 'hd': [dung([5.0, -1.8], 173, 'chap', cui=0.3)]}), may=[dict(t=0, vi=[7.4, 1.5, -2.4], nhin=[5.1, 1.2, -3.0], fov=40)],
     thoai=[noi('ton', 'ton', 0.2, 'Ngươi khéo chọn chỗ thật — vườn này linh khí đậm nhất! Ngươi hút hết linh khí, thuốc quý chết thì cái mạng nhỏ của ngươi đền cũng không đủ! Sau này cấm thổ nạp trong vườn thuốc!'), noi('vl', 'vl', None, 'Đệ tử không biết. Sau này không dám nữa.')])
S[-1]['thoai'][1].pop('at')
shot('s66', dai=5.2, **VS, nv=dict(ton={**TON_H(), 'nhin': [[0, [5, 1.6, -5]], [1.0, 'nv:vl']], 'bieucam_co': dict(happy=0.5, blink=0.3)}), may=[cam('ton', goc=-25, xa=0.85, fov=30)],
     thoai=[noi('ton', 'ton', 0.6, 'Nhưng mà… nếu ngươi kiếm thêm được cho ta một cái hồ lô nữa — ta tuy không cho ngươi tu trong vườn, nhưng sẽ cho ngươi một khối hạ phẩm linh thạch. Có thứ đó, ngưng khí dễ hơn nhiều.')])
shot('s67', dai=3.4, **VS, nv=dict(vl={**VL_H(), 'hd': [dung([5.0, -1.8], 173, p=dict(head=[0.3, 0, 0])), dung([5.0, -1.8], 173, t0=1.0)], 'bieucam': [[0.2, dict(happy=0.4, angry=0.3)], [1.0, dict(surprised=0.3, happy=0.3)]]}, ton=TON_H()),
     may=[cam('vl', goc=-25, xa=0.85, fov=30)], thoai=[noi('vl', 'vl', 1.0, 'Sư phụ nói thật chứ? Con mang hồ lô về — sư phụ cho con một khối linh thạch?'), noi('ton', 'ton', None, 'Đúng! Chỉ cần ta thấy hồ lô — nhất định cho ngươi!')])
S[-1]['thoai'][1].pop('at')
shot('s68', dai=4.6, **VUON('sang'), nv=dict(ton=dict(ma=TON, hd=[tt([-2.6, 2.6], -80, handR=[-0.05, 1.3, 0.3], fingR='sword'), tt([-2.6, 2.6], -80, t0=1.0, handR=[-0.4, 1.2, 0.4], fingR='palm')], bieucam_co=dict(happy=0.5)),
     vl=dict(ma=VLD, hd=[dung([-4.2, 3.9], -90, 'chap', cui=0.2), di([-4.2, 3.9], [-7.6, 3.9], 1.8, 3.6), dung([-7.6, 3.9], 90, t0=3.6, tu_huong=-90)], bieucam=[[3.8, dict(happy=0.4, angry=0.3)]])),
     hu=[dict(loai='cam-che', vi=[-5, 0, 3.8], r=1.5, tu=1.0, huong=90), dict(loai='loe-diem', vi=[-2.7, 1.3, 2.9], tu=0.6, mau='tim', co=0.5)], may=[dict(t=0, vi=[-9.4, 1.5, 6.2], nhin=[-4.5, 1.2, 3.4], fov=44)],
     thoai=[noi('ton', 'ton', 1.4, 'Đi đi. Đi nhanh về nhanh.')], chu=[dict(text='Tập sau: Hồ lô', kieu='giua', tu=3.6, den=4.6)], hk=dict(fade_ra=0.5), am=dict(sfx=[['go', 1.2, 0.3]]))
S[-1]['nv']['ton']['hd'][1]['t0'] = 1.0

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-09', tieu_de='Tiên Nghịch — Tập 9: Sư phụ', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
