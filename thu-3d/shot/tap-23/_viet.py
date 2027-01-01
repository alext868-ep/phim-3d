# Sinh shot Tập 23 "Thiên Nghịch" (Chương 46–47a) theo kich-ban/tap-23.md. Chạy: python shot/tap-23/_viet.py
# Bối cảnh: 'hnp-khu' đêm (khách phòng) · 'vuon-thuoc' đêm · 'trong-nha' (gian VL trong vườn Tôn) · 'rung' đêm (hốc đá) · 'mong-canh' (bc tat: vật phát sáng tắt dây chuyền; tat_het: tối hẳn)
# Tư Đồ Nam: chủ yếu là GIỌNG (vai 'tdn') + quầng đỏ thẫm trong bóng tối (hu 'quang-do'); ảo ảnh: đảo tu chân quốc, ngũ hành, bàn tay đỏ.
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
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
VL, LS = 'vuong-lam-20t-ao-do', 'ly-son'
CU_PHU = [['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]
PH = lambda **bc: dict(boicanh='trong-nha', gio='dem', bc={'cuaSang': '#2a3048', 'den': True, 'tuongTruoc': True, **bc})
BAN = dict(loai='ban', vi=[0.5, 0, -0.5], w=1.0, d=0.6, h=0.72)
BOM = [dict(loai='vat', ten='bom-den', vi=[0.3 + i * 0.2, 0.76, -0.5]) for i in range(3)]
VLB = lambda **k: dict(ma=VL, hd=[ngoi([0.5, 0.45, 0.15], 180, **k)])
MC = lambda **bc: dict(boicanh='mong-canh', gio='dem', bc=bc)
TOI = MC(tat=-10, tat_het=True)
QD = lambda **k: dict({'loai': 'quang-do', 'vi': [0, 5, -6], 'r': 3, **k})
VLM = lambda **k: dict(ma=VL, hd=[dung([0, 0], 0, **k)])
VLT = lambda **k: dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0, **k)])
MAY_TOI = [dict(t=0, vi=[1.6, 1.0, 3.2], nhin=[0, 2.5, -3], fov=52)]

shot('s01', dai=3.0, boicanh='hnp-khu', gio='dem', bc=dict(nhaNam=False), nv=dict(ls=dict(ma=LS, hd=[tt([10.0, 0.6], 0, handR=[-0.15, 1.3, 0.35], fingR='cam')], cam=[['bom-den', 'rightHand']])), may=[cam('ls', goc=-20, xa=1.2, fov=32)], hk=dict(loc='sepia(0.35)'),
     chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)], thoai=[dan(0.2, 'Lý Sơn của Huyền Đạo Tông bán bom thối cho đệ tử Hằng Nhạc — quả bom nổ hay không là do hắn. Vương Lâm nhìn ra — và mua ba quả.')])
shot('s02', dai=2.6, **PH(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 23: Thiên Nghịch', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
shot('s03', dai=3.6, boicanh='hnp-khu', gio='dem', bc=dict(nhaNam=False), nv=dict(ls=dict(ma=LS, hd=[dung([10.0, 0.6], 40), tt([10.0, 0.6], -20, t0=1.6, handR=[-0.2, 1.6, 0.3], fingR='cam')], cam=[['ngoc-phu', 'rightHand', dict(tu=1.6)]], bieucam_co=dict(happy=0.8)),
     vl=dict(ma=VL, hd=[dung([11.6, 2.6], -150, 'om-quyen'), di([11.6, 2.6], [15, 3.4], 1.0, 3.6)], cam=CU_PHU, bieucam=[[2.0, dict(happy=0.4)]])), may=[dict(t=0, kieu='hai-nguoi', nv='ls', doi='vl')],
     thoai=[noi('tsh', 'ls', 0.2, 'Sư đệ, ném không nổ đừng trách sư huynh lừa nhé!'), noi('tsh', 'ls', None, 'Các sư huynh, ta còn một bảo bối — tín vật Hợp Hoan Tông! Có nó là tới được Hợp Hoan Tông!')])
shot('s04', dai=3.0, boicanh='vuon-thuoc', gio='dem', hu=[dict(loai='than-thuc', nv='vl', tu=0.6, r=6)], nv=dict(vl=dict(ma=VL, hd=[di([-8, 4.2], [-3.6, 4.0], 0, 1.6), dung([-3.6, 4.0], 100, t0=1.6)], cam=CU_PHU)), may=[dict(t=0, vi=[-7.6, 1.6, 7.0], nhin=[-3.0, 1.2, 3.0], fov=46)])
shot('s05', dai=5.0, **PH(), hu=[BAN] + BOM + [dict(loai='loe-diem', vi=[0.5, 0.82, -0.5], tu=0.6, mau='vang', co=0.06)], nv=dict(vl=VLB(p=dict(spine=[0.3, 0, 0]))), may=[dict(t=0, vi=[0.55, 1.05, -0.2], nhin=[0.5, 0.8, -0.5], fov=30)], hk=dict(loc='saturate(0.6) brightness(0.9)'),
     thoai=[dan(0.4, 'Nói trắng ra — trong quả bom có lưu một đạo thần thức của Lý Sơn. Nhờ nó, hắn muốn nổ là nổ.')], am=dict(sfx=[['chuong-cao', 0.6, 0.15, 2.0]]))
shot('s06', dai=3.0, **PH(), hu=[BAN] + BOM, nv=dict(vl=dict(VLB(), bieucam_co=dict(surprised=0.4))), may=[cam(goc=-25, xa=0.8, fov=30)], thoai=[nghi(0.3, 'Thì ra… thần thức còn dùng được như thế. Trước giờ ta không hề biết.')])
shot('s07', dai=4.6, **PH(), hu=[BAN] + BOM + [dict(loai='to-linh-khi', nv='vl', tu=0.6, den=3.6, tu_vung=[0.4, 0.6, -0.6, -0.4], mau=[0.7, 0.8, 1]), dict(loai='loe-diem', vi=[0.5, 0.82, -0.5], tu=2.4, mau='lam', co=0.1)], nv=dict(vl=dict(VLB(p=dict(handR=[-0.05, 0.85, 0.4], fingR='sword')), bieucam_co=dict(blink=1))),
     cham=[[1.0, 3.6, 0.5]], may=[dict(t=0, vi=[0.9, 1.15, 0.0], nhin=[0.5, 0.82, -0.5], fov=34)], thoai=[nghi(0.4, 'Không cần xoá nó… bọc lại là được. Muốn xoá — lúc nào cũng được.')])
shot('s08', dai=3.6, **PH(), hu=[BAN] + BOM + [dict(loai='vat', ten='hat-chau-so', vi=[0.75, 0.76, -0.6])], nv=dict(vl=dict(VLB(), nhin=[[0, [0.5, 0.8, -0.5]], [1.4, [0.75, 0.8, -0.6]]], bieucam=[[1.6, dict(surprised=0.5, happy=0.3)]])), may=[cam(goc=-25, xa=0.8, fov=30)],
     thoai=[nghi(1.4, 'Thần thức đã dùng được như vậy… thế ngưng tụ thần thức lên hạt châu — có được không?')])
shot('s09', dai=4.0, **PH(), hu=[BAN, dict(loai='vat', ten='hat-chau-so', vi=[0.75, 0.76, -0.6]), dict(loai='to-linh-khi', nv='vl', tu=0.3, den=3.0, tu_vung=[0.7, 0.8, -0.65, -0.55], mau=[0.7, 0.8, 1])], nv=dict(vl=dict(VLB(p=dict(handR=[-0.05, 0.85, 0.4], fingR='sword')), bieucam=[[2.6, dict(angry=0.3)]])),
     may=[dict(t=0, vi=[1.1, 1.1, -0.1], nhin=[0.75, 0.8, -0.6], fov=34)], hk=dict(toc=[1.0, 3.0, 0.5, 0.5]), thoai=[nghi(2.6, 'Chẳng có gì… vẫn bình thường như mọi khi.')])
shot('s10', dai=3.0, **PH(), hu=[BAN], nv=dict(vl=dict(ma=VL, hd=[ngoi([0.5, 0.45, 0.15], 180), dung([0.5, 0.5], 180, t0=1.2, p=dict(handR=[-0.05, 1.05, 0.14], fingR='cam'))], cam=[['hat-chau-so', 'rightHand']], bieucam=[[0.6, dict(surprised=0.4)]])), may=[cam(goc=-25, xa=1.0, fov=32)],
     thoai=[nghi(0.5, 'Ở ngoài không được… còn ở trong thì sao?')])
shot('s11', dai=3.6, boicanh='rung', gio='dem', hu=[dict(loai='than-thuc', nv='vl', tu=2.2, r=6)], nv=dict(vl=dict(ma=VL, hd=[di([6, 2], [0.2, -0.4], 0, 1.4, chuky=0.35), dict(hd='toa-thien', t0=2.6, vi=[0.2, -0.4], huong=20, p=dict(handR=[-0.05, 0.6, 0.3], fingR='cam'))], cam=[['hat-chau-so', 'rightHand', dict(tu=2.6)]])),
     may=[dict(t=0, vi=[-1.6, 1.4, 2.6], nhin=[0.6, 0.6, -0.4], fov=46)], hk=dict(tan_anh=[[0, 1.4]]))
shot('s12', dai=3.0, **MC(), nv=dict(vl=dict(ma=VL, hd=[dung([0, 0], 0), dict(hd='toa-thien', t0=1.0, vi=[0, 0], huong=0)])), may=[dict(t=0, vi=[1.6, 1.5, 3.0], nhin=[0, 0.9, 0], fov=44)], hk=dict(fade_vao=0.3), thoai=[nghi(1.2, 'Thời gian không nhiều.')])
shot('s13', dai=5.0, **MC(), nv=dict(vl=dict(VLT(), bieucam_co=dict(blink=1, angry=0.3))), hu=[dict(loai='man-sang', vi=[0, 0, 0], r=12, tu=0.4), dict(loai='quang-bac', nv='vl', tu=0.2, den=5)], may=[dict(t=0, vi=[3.5, 2.6, 6.5], nhin=[0, 1.0, 0], fov=54)], hk=dict(rung=[[0, 0.02], [2.5, 0.02]]),
     am=dict(sfx=[['huyen-ao', 0.3, 0.3, 4.5]]))
shot('s14', dai=4.0, **MC(), nv=dict(vl=dict(VLT(), bieucam=[[1.6, dict(angry=0.5, sad=0.4)]])), may=[cam(goc=20, xa=0.8, fov=30)], hk=dict(toc=[0, 1.6, 0.5, 0.5]), thoai=[noi('vl', 'vl', 1.8, 'Chẳng lẽ… thật sự không lưu thần thức vào hạt châu được?', to=0.7)])
shot('s15', dai=3.0, **MC(tat=1.0), nv=dict(vl=VLT()), may=[dict(t=0, vi=[1.4, 1.2, 2.6], nhin=[0.5, 1.2, 0], fov=44)], am=dict(sfx=[['chuong-cao', 0.6, 0.2, 1.5]]))
shot('s16', dai=5.6, **MC(tat=0.6), nv=dict(vl=VLT()), cham=[[1.0, 5.0, 0.55]], may=[dict(t=0, vi=[2.0, 2.0, 4.0], nhin=[0, 1.2, 0], fov=50, den=dict(vi=[3.0, 4.0, 9.0], fov=58))], am=dict(nhac='im'))
shot('s17', dai=3.6, **TOI, hu=[dict(loai='than-thuc', nv='vl', tu=1.6, r=8)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0, 0], huong=0), tt([0, 0], 0, t0=0.6, handR=[-0.3, 1.2, 0.35], handL=[0.3, 1.2, 0.35], fingR='palm', fingL='palm', spine=[-0.1, 0, 0])], bieucam_co=dict(surprised=0.8))),
     may=[cam(goc=20, xa=1.2, fov=34)], thoai=[nghi(0.6, 'Chuyện gì thế này…?')])
NOI18 = [[0.4, 4.6]]
shot('s18', dai=4.6, **TOI, hu=[QD(tu=0.3, noi=NOI18)], nv=dict(vl=VLM(p=dict(handR=[-0.3, 1.2, 0.35], handL=[0.3, 1.2, 0.35], fingR='palm', fingL='palm'))), may=MAY_TOI,
     thoai=[tdn(0.4, 'Khỏi nhìn nữa. Với cái cảnh giới linh động kỳ giả viên mãn của ngươi — mà đòi nhìn ra chỗ khác thường của Thiên Nghịch châu… đúng là nằm mơ!')], am=dict(sfx=[['huyen-ao', 0.3, 0.3, 4.0]]))
shot('s19', dai=3.0, **TOI, hu=[QD(tu=-5)], nv=dict(vl=dict(VLM(), khong_chop=True, bieucam_co=dict(surprised=1, sad=0.3))), may=[cam(goc=-10, xa=0.65, fov=28)], am=dict(sfx=[['tim', 0.1, 0.4, 2.5]]),
     thoai=[nghi(0.6, 'Mấy chục năm tu luyện trong mộng cảnh… lần đầu tiên nghe thấy tiếng người thứ hai!')])
shot('s20', dai=3.0, **TOI, hu=[QD(tu=-5)], nv=dict(vl=VLM(tay='om-quyen', p=dict(spine=[0.3, 0, 0], head=[-0.3, 0, 0]))), may=[dict(t=0, vi=[2.4, 0.9, 2.6], nhin=[0, 2.0, -2], fov=50)], thoai=[noi('vl', 'vl', 0.4, 'Vãn bối Vương Lâm — không biết tiền bối là…?')])
shot('s21', dai=4.0, **TOI, hu=[QD(tu=-5)], nv=dict(vl=dict(VLM(), bieucam_co=dict(angry=0.3, sad=0.2))), may=[cam(goc=25, xa=0.75, fov=28)],
     thoai=[nghi(0.2, 'Người này không thể bỗng dưng xuất hiện. Rõ ràng vẫn luôn ở trong hạt châu… Gần ba mươi năm nay — e là ta luôn nằm dưới mắt hắn.')])
shot('s22', dai=5.6, **TOI, hu=[QD(tu=-5, noi=[[0.2, 5.6]])], nv=dict(vl=VLM()), may=[dict(t=0, vi=[0.6, 0.4, 2.2], nhin=[0, 3.5, -3], fov=56)], hk=dict(rung=[[4.6, 0.1]]),
     thoai=[tdn(0.2, 'Tên của lão phu — ngươi, một tiểu bối của tu chân quốc cấp ba, không đủ tư cách biết! Gần ba mươi năm — lại có lão phu âm thầm giúp, có ngày nào ngươi chịu soi kỹ hạt châu đâu? Hừ!')])
shot('s23', dai=2.6, **TOI, hu=[QD(tu=-5)], nv=dict(vl=dict(VLM(), bieucam_co=dict(angry=0.3))), may=[cam(goc=-20, xa=0.7, fov=28)], thoai=[nghi(0.3, 'Ta cũng từng soi… chỉ là chưa soi lâu như lần này.')])
shot('s24', dai=6.0, **TOI, hu=[QD(tu=-5, r=4, noi=[[0.2, 6]])], nv=dict(vl=VLM()), may=MAY_TOI, hk=dict(rung=[[0.3, 0.05]]),
     thoai=[tdn(0.2, 'Cách làm việc của ngươi — khiến ta ghét nhất! Người tu chân vốn là nghịch thiên mà đi — ai chọc ngươi, ngươi giết kẻ đó! Mấy năm nay ngươi nhịn bao nhiêu kẻ rồi?', to=1.2)])
shot('s25', dai=5.6, **TOI, hu=[QD(tu=-5, noi=[[0.2, 5.6]]), dict(loai='bui-no', vi=[1.5, 1.0, -4], tu=1.6, co=1.2, mau=[1, 0.3, 0.1]), dict(loai='quang-bac', nv='vl', tu=99)], nv=dict(vt=dict(ma='vuong-trac-21t', hd=[dung([1.5, -4], 0)], an=[[2.2, True]], bieucam_co=dict(surprised=1, sad=0.8))),
     may=[dict(t=0, vi=[0, 1.6, 0.6], nhin=[1.5, 1.2, -4], fov=44)], hk=dict(loc='saturate(0.4) sepia(0.5) hue-rotate(-30deg)', vignette=0.4), am=dict(sfx=[['no', 1.6, 0.4], ['gio-manh', 1.6, 0.3, 3.0]]),
     thoai=[tdn(0.2, 'Nhất là thằng Vương Trác kia — theo tính ta, đã rút hồn phách nó ném vào luyện ngục luân hồi, rồi tới nhà nó diệt môn sạch sẽ!')])
shot('s26', dai=4.0, **TOI, hu=[QD(tu=-5, noi=[[0.2, 4]])], nv=dict(vl=VLM()), may=MAY_TOI, thoai=[tdn(0.2, 'Haizz — cái thằng Trương Hổ trong phái các ngươi, ta thích! Đủ độc! Còn thằng nhãi họ Lưu — càng hợp khẩu vị ta!')])
shot('s27', dai=2.6, **TOI, hu=[QD(tu=-5)], nv=dict(vl=dict(VLM(), bieucam_co=dict(happy=0.3, sad=0.5))), may=[cam(goc=20, xa=0.75, fov=28)], thoai=[noi('vl', 'vl', 0.6, 'Tiền bối, vãn bối…')])
shot('s28', dai=4.6, **TOI, hu=[QD(tu=-5, noi=[[0.1, 4.6]])], nv=dict(vl=VLM()), may=MAY_TOI,
     thoai=[tdn(0.1, 'Đừng cắt lời, ta chưa nói xong! Cái môn phái nhỏ của các ngươi cũng có mấy đứa con gái xinh xắn — tiểu tử nhà ngươi đúng là không biết hưởng!', to=1.1)])
shot('s29', dai=2.6, **TOI, hu=[QD(tu=-5)], nv=dict(vl=dict(VLM(), khong_chop=True, bieucam_co=dict(surprised=1, aa=0.8))), may=[cam(goc=-15, xa=0.7, fov=28)], am=dict(sfx=[['trong-nho', 0.4, 0.3]]))
QDH = lambda **k: QD(tu=-5, ha=-5, ha_vi=[0, 1.6, -2.4], **k)
shot('s30', dai=4.0, **TOI, hu=[QD(tu=-5, ha=0.2, ha_vi=[0, 1.6, -2.4], noi=[[1.0, 4]])], nv=dict(vl=VLM()), may=[dict(t=0, vi=[1.8, 1.5, 1.6], nhin=[0, 1.5, -1.2], fov=46)],
     thoai=[tdn(1.0, 'Tiểu tử — ra sức chút đi được không? Tu cho nhanh vào! Sớm tới anh biến kỳ — lão phu mới ra được… haizz.')])
shot('s31', dai=3.4, **TOI, hu=[QDH()], nv=dict(vl=dict(VLM(), bieucam_co=dict(surprised=0.3))), may=[cam(goc=-30, xa=1.1, fov=32)], thoai=[noi('vl', 'vl', 0.2, 'Tiền bối — anh biến kỳ là gì? Còn lúc nãy tiền bối nói vãn bối là linh động kỳ giả viên mãn… nghĩa là sao?')])
shot('s32', dai=3.6, **TOI, hu=[QDH(noi=[[0.2, 3.6]])], nv=dict(vl=VLM()), may=[dict(t=0, vi=[1.8, 1.5, 1.6], nhin=[0, 1.5, -1.2], fov=46)], thoai=[tdn(0.2, 'Không tự nghĩ được à, cái gì cũng hỏi hỏi hỏi! Thôi — nghe cho kỹ đây!')])
shot('s33', dai=6.0, **TOI, hu=[QDH(), dict(loai='dao-tang', vi=[0, 0, -8], tu=0)], nv=dict(vl=VLM(p=dict(head=[-0.4, 0, 0]))), may=[dict(t=0, vi=[1.2, 0.8, 3.0], nhin=[0, 3, -6], fov=54, den=dict(nhin=[0, 7, -8], fov=60))],
     thoai=[tdn(0.2, 'Linh động kỳ — là cách tu chân quốc cấp bốn trở lên gọi chung người mới tu, tương đương Ngưng Khí của các ngươi. Rồi tới Trúc Cơ, Kết Đan, Nguyên Anh… Anh Biến — là cảnh giới trên Hoá Thần!')])
shot('s34', dai=5.6, **TOI, hu=[QDH(), dict(loai='dao-tang', vi=[0, 0, -8], tu=0, nang=[1.2, 2]), dict(loai='kiem-quang', a=[1.9, 4.0, -9.6], b=[1.9, 14, -9.6], tu=0.6, den=1.2, mau='tim')], nv=dict(vl=VLM()), may=[dict(t=0, vi=[1.2, 1.2, 3.0], nhin=[0, 5, -8], fov=56)],
     thoai=[tdn(0.2, 'Tu chân quốc cấp ba mà xuất hiện một người Hoá Thần — cả nước sẽ được nâng lên cấp bốn, được tu chân liên minh tài trợ đủ thứ.')])
shot('s35', dai=3.0, **TOI, hu=[QDH(), dict(loai='dao-tang', vi=[0, 0, -8], tu=0)], nv=dict(vl=dict(VLM(), bieucam_co=dict(surprised=0.5, sad=0.3))), may=[cam(goc=-20, xa=0.75, fov=28)], thoai=[noi('vl', 'vl', 0.5, 'Anh biến kỳ… với vãn bối — xa vời quá.', to=0.7)])
shot('s36', dai=5.0, **TOI, hu=[QD(tu=-5, r=4.5, noi=[[0.1, 5]])], nv=dict(vl=VLM()), may=MAY_TOI, hk=dict(rung=[[0.1, 0.15]]),
     thoai=[tdn(0.1, 'Nói bậy! Có lão tử đây — tuyệt thế cao thủ của tu chân quốc cấp sáu — giúp ngươi, anh biến nhỏ nhoi thì tính là cái gì!', to=1.3)])
shot('s37', dai=5.0, **MC(), nv=dict(vl=VLT()), hu=[dict(loai='to-linh-khi', nv='vl', tu=0, den=5, tu_vung=[-5, 5, -5, 5], mau=[1, 0.35, 0.2])], may=[cam(goc=30, xa=1.5, cao=0.2, fov=36)],
     thoai=[tdn(0.2, 'Không thì với cái thiên tư của ngươi — ba mươi năm cũng đừng mong tới được mức này.'), nghi(None, 'Những đốm sáng… là hắn.')])
shot('s38', dai=4.6, **TOI, hu=[QDH(noi=[[0.2, 4.6]])], nv=dict(vl=VLM()), may=[dict(t=0, vi=[1.8, 1.5, 1.6], nhin=[0, 1.5, -1.2], fov=46)],
     thoai=[tdn(0.2, 'Mà ngươi đã hấp thu nguyên anh tinh hoa của ta — trừ phi gặp cao thủ ngang cấp với ta, không thì không ai nhìn thấu được tu vi của ngươi.')])
shot('s39', dai=6.0, **TOI, hu=[dict(loai='vat', ten='hat-chau-so', vi=[0, 3, -6], co=6), dict(loai='loe-diem', vi=[0, 3, -6], tu=0, mau='tim', co=1.5)] + [dict(loai='kiem-quang', a=[(-1) ** i * 6, 1 + i, -8 - i], b=[0, 3, -6], tu=0.5 + i * 0.5, den=1.2 + i * 0.5, mau=['do', 'tim', 'vang'][i % 3]) for i in range(6)] + [dict(loai='bui-no', vi=[0, 3, -6], tu=4.0, co=3, mau=[1, 0.3, 0.1])],
     cham=[[1.0, 5.0, 0.55]], may=[dict(t=0, vi=[0, 2.5, 4], nhin=[0, 3, -6], fov=50)], hk=dict(loc='saturate(0.7) sepia(0.3)', vignette=0.4), am=dict(sfx=[['keng', 0.6, 0.4], ['keng', 1.6, 0.4], ['no', 4.0, 0.6]]),
     thoai=[tdn(0.2, 'Ngươi tưởng lão phu muốn ở đây sao? Năm xưa — chính là để cướp cái bảo vật thần bí đột nhiên xuất hiện ở tu chân liên minh này… nhục thân ta bị đánh nát, chỉ còn nguyên thần chui vào hạt châu…')])
shot('s40', dai=4.6, **TOI, hu=[QD(tu=-5, noi=[[0.2, 4.6]], r=3.5)], nv=dict(vl=VLM()), may=MAY_TOI, thoai=[tdn(0.2, '…định tìm một thân xác mà đoạt xá. Nhưng cái hạt châu chết tiệt này — không có thân xác mà vào, thì không ra được!')])
shot('s41', dai=5.0, **TOI, hu=[QD(tu=-5, noi=[[0.2, 5]]), dict(loai='ban-tay-khi', nv='vl', dich='vl', tu=99)], nv=dict(vl=dict(VLM(), bieucam=[[3.4, dict(surprised=0.6, sad=0.4)]])), may=[dict(t=0, vi=[0.4, 6.0, 1.4], nhin=[0, 0.8, 0], fov=50)],
     thoai=[tdn(0.2, 'Lão tử cũng chẳng lừa ngươi làm gì — hồi ngươi mới vào đây, ta đã định đoạt thân xác ngươi… nhưng rồi phát hiện — không thể. Thiên Nghịch châu giống như một cái lồng — nhốt ta lại.')])
S[-1]['hu'] = S[-1]['hu'][:1] + [dict(loai='quang-do', vi=[0, 4, 0], r=2.4, tu=1.2, den=2.6)]
shot('s42', dai=6.0, **TOI, hu=[dict(loai='vat', ten='hat-chau-so', vi=[0, 2.2, -3], co=5), dict(loai='ngu-hanh', vi=[0, 2.2, -3], r=1.4, tu=0.4)], nv=dict(vl=VLM()), may=[dict(t=0, vi=[0.8, 1.6, 1.6], nhin=[0, 2.0, -3], fov=44)],
     thoai=[tdn(0.2, 'Ta nghiên cứu bao năm — có chút lĩnh ngộ: hạt châu này phải nhận chủ mới hiện ra tác dụng — phải đủ ngũ hành: kim, mộc, thuỷ, hoả, thổ.')])
shot('s43', dai=5.6, **TOI, hu=[QD(tu=-5, ha=-5, ha_vi=[0, 1.6, -1.6], r=2.2, noi=[[0.2, 5.6]])], nv=dict(vl=VLM()), may=[dict(t=0, vi=[1.4, 1.5, 1.4], nhin=[0, 1.5, -0.8], fov=46)],
     thoai=[tdn(0.2, 'Haizz — tiểu tử, coi như phát thiện tâm — tu nhanh lên! Tới lúc ấy tìm giúp lão tử một thân xác tốt mà đoạt xá — đại ân đại đức ấy, Tư Đồ Nam ta tuyệt không quên!', to=0.8)])
shot('s44', dai=3.0, **TOI, hu=[QD(tu=-5, ha=-5, ha_vi=[0, 1.6, -1.6], r=2.2)], nv=dict(vl=dict(VLM(), khong_chop=True, bieucam_co=dict(relaxed=0.2, angry=0.2))), may=[cam(goc=-20, xa=0.75, fov=28)])
shot('s45', dai=2.6, **TOI, hu=[QD(tu=-5, r=3, noi=[[0.1, 1.6]]), dict(loai='ran-kinh', tu=1.2, den=2.2)], nv=dict(vl=VLM()), may=MAY_TOI, hk=dict(rung=[[1.2, 0.2]], loe=[[2.0, 0.6]]), thoai=[tdn(0.1, 'Tiểu tử, có người tới! Ta đưa ngươi ra!', to=1.2)])
shot('s46', dai=3.0, boicanh='rung', gio='dem', hu=[dict(loai='than-thuc', nv='vl', tu=0.8, r=8)], nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0.2, -0.4], huong=20)], bieucam=[[0, dict(blink=1)], [0.3, dict(surprised=0.8, aa=0.5)]])), may=[cam(goc=20, xa=0.9, fov=30)], hk=dict(loe=[[0, 0.3]]))
shot('s47', dai=3.6, boicanh='rung', gio='dem', nv=dict(a=dict(ma='de-tu-hnp', mau=[0.75, 0.18, 0.14], hd=[di([7, 3], [4.6, 2.2], 0, 1.4), dung([4.6, 2.2], -60, t0=1.4)]), b=dict(ma='nu-de-tu', hd=[di([7.5, 3.4], [5.0, 2.8], 0, 1.4), dung([5.0, 2.8], -120, t0=1.4)]),
     vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=[0.2, -0.4], huong=20), di([0.2, -0.4], [-5, -2], 2.0, 3.6)])), may=[dict(t=0, vi=[-1.6, 1.4, 2.6], nhin=[3.0, 1.0, 1.0], fov=46)],
     thoai=[dan(0.3, 'Một đôi nội môn lén tới chỗ vắng hẹn hò.', to=0.7), nghi(None, 'Cùng đi tập huấn với ta…')])
shot('s48', dai=3.6, **PH(), hu=[BAN, dict(loai='vat', ten='hat-chau-so', vi=[0.5, 0.76, -0.5]), dict(loai='den-dau', vi=[0.75, 0.74, -0.55])], nv=dict(vl=VLB(p=dict(spine=[0.25, 0, 0]))), may=[dict(t=0, vi=[1.3, 1.2, 0.6], nhin=[0.5, 0.85, -0.4], fov=40)])
shot('s49', dai=5.0, **PH(), hu=[BAN, dict(loai='vat', ten='hat-chau-so', vi=[0.5, 0.76, -0.5])], nv=dict(vl=dict(VLB(), nhin=[[0, [0.5, 0.78, -0.5]]], bieucam_co=dict(angry=0.3))), may=[cam(goc=-25, xa=0.8, fov=30)],
     thoai=[nghi(0.3, 'Tư Đồ Nam… Lời lão nói — ta không tin hết. Kẻ từng định đoạt xá ta, giờ lại bảo ta cứu lão ra… Nhưng chuyện tu chân quốc phân cấp — chắc không sai.')])
shot('s50', dai=4.0, **PH(), hu=[BAN, dict(loai='vat', ten='hat-chau-so', vi=[0.5, 0.76, -0.5]), dict(loai='loe-diem', vi=[0.5, 0.8, -0.5], tu=1.4, mau='do', co=0.05)], may=[dict(t=0, vi=[0.55, 0.95, -0.3], nhin=[0.5, 0.78, -0.5], fov=28)], thoai=[nghi(2.0, 'Thiên Nghịch châu.')])
shot('s51', dai=4.6, boicanh='duong-lang', gio='chieu', hu=[dict(loai='vat', ten='hat-chau-so', vi=[0.0, 0.05, 0.4])], may=[dict(t=0, vi=[0.4, 0.6, 1.4], nhin=[0, 0.05, 0.4], fov=34)], hk=dict(loc='sepia(0.5)', vignette=0.35, fade_vao=0.3, fade_ra=0.3),
     thoai=[dan(0.3, 'Viên đá xám nhặt được trong xác một con chim năm ấy… thì ra có tên.')])
shot('s52', dai=4.0, **PH(den=False), hu=[BAN, dict(loai='den-dau', vi=[0.75, 0.74, -0.55])], nv=dict(vl=dict(VLB(p=dict(handR=[-0.05, 1.0, 0.14], fingR='cam')), bieucam_co=dict(relaxed=0.4))), may=[cam(goc=-20, xa=0.8, fov=30)], hk=dict(fade_ra=1.0),
     thoai=[nghi(0.6, 'Anh biến kỳ… năm nguyên tố… Xa lắm. Nhưng — từng bước một.')])
shot('s53', dai=3.0, boicanh='dinh-nui', gio='trang-dem', may=[dict(t=0, vi=[0, 2.0, 4], nhin=[20, 6, -30], fov=50)], thoai=[dan(0.3, 'Ba ngày sau — giao lưu chính thức. Ở Thương Tùng phong.')])
shot('s54', dai=4.0, boicanh='dinh-nui', gio='trang-dem', hu=[dict(loai='vat', ten='tang-da', vi=[3 * __import__('math').cos(i * 0.785) + 0, 0, 3 * __import__('math').sin(i * 0.785) - 2], co=1.2) for i in range(8)] + [dict(loai='loe-diem', vi=[0, 1.5, -2], tu=0, mau='lam', co=1.0)],
     may=[dict(t=0, vi=[0, 3, 7], nhin=[0, 0.8, -2], fov=46, den=dict(fov=42.3))], chu=[dict(text='Tập sau: Thương Tùng phong', kieu='giua', tu=2.6, den=4.0)], hk=dict(fade_ra=0.5, loc='brightness(1.05) saturate(0.6)'), am=dict(sfx=[['trong', 2.4, 0.6]], nhac='cang', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-23', tieu_de='Tiên Nghịch — Tập 23: Thiên Nghịch', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
