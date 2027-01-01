# Sinh shot Tập 2 "Tiên nhân" (Chương 2–3) theo kich-ban/tap-02.md. Chạy: python shot/tap-02/_viet.py
# B14 bãi khảo hạch: Tam sư huynh (TAM) đứng (0,-1); thí sinh được gọi đứng (-0.55,-0.35); hàng TRƯỢT bên trái x -9..-4; bên PHẢI (đạt) x 4..7; đám chờ hậu cảnh (-1,-8); núi + bậc đá phải-sau.
# B12 sân đại trạch: nhà VL bên TRÁI (x âm), phe Bác Cả bên PHẢI (x dương); máy ở phía nam nhìn lên bắc.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
VL, CT, BC, VT, VH, TSH, TAM, TN = 'vuong-lam-15t', 'chu-tu', 'bac-ca', 'vuong-trac', 'vuong-hao', 'truong-su-huynh', 'tam-su-huynh', 'thieu-nu-linh-can'
B14 = dict(boicanh='bai-khao-hach', gio='sang')
HANG_TRAI = dict(loai='nguoi', vi=[[-9 + i * 0.55, -1.6 + (i % 2) * 0.5, 10] for i in range(10)])
DAM_CHO = dict(loai='dam-nguoi', tam=[-0.5, -8.5], n=26, r=3.2, dx=1.4, dz=0.7, huong=180)
TAM0 = dict(ma=TAM, hd=[dung([0, -1], 15, 'sau')], bieucam_co=dict(neutral=1))
def thu(ts_ma, t_dat=0.3, mau='xam', ts_vi=(-0.55, -0.35)):  # TAM đặt tay lên đầu thí sinh
    return dict(ma=TAM, hd=[dung([0, -1], -35, 'sau'), dict(hd='tu-the', t0=0.05, vi=[0, -1], huong=-35, tay='sau', dat_tay='ts', nang=0.2)], nhin=[[0, 'nv:ts']])
KHONG = lambda at: dict(vai='tam', nv='tam', at=at, text='Không hợp lệ.')

# ---------- A. móc câu: "Không hợp lệ" ×3 ----------
for i, (ma_ts, dai) in enumerate([('thi-sinh-1', 1.6), ('thi-sinh-2', 1.0), ('thi-sinh-4', 0.9)]):
    shot(f's01{"abc"[i]}', dai=dai, du=0.2, **B14, nv=dict(tam=thu(ma_ts), ts=dict(ma=ma_ts, hd=[dung([-0.38, -0.48], 150, 'nam-tay')], nhin=[[0, [0, 1.2, -1]]], bieucam=[[0, dict(sad=0.4)]])),
         hu=[dict(loai='loe-dau', nv='ts', tu=0.4, dai=0.45, mau='xam')],
         may=[dict(t=0, vi=[-0.05, 1.75, 0.55], nhin=[-0.36, 1.3, -0.48], fov=30)], thoai=[KHONG(0.45)],
         am=dict(nen=[['gio', 0.12]], sfx=[['huyen-ao', 0.4, 0.15, 0.8]], nhac='im'))
shot('s04', dai=3.6, **B14, nv=dict(tam=dict(**TAM0), ts=dict(ma='thi-sinh-3', hd=[dict(hd='di', tu=[-0.5, -0.4], den=[-5.2, -1.4], t0=0, t1=3.6, chuky=1.3)], bieucam=[[0, dict(sad=0.7)]]),
                             vl=dict(ma=VL, hd=[dung([-0.3, -7.2], 170, 'nam-tay')], nhin=[[0, [0, 1.2, -1]]])),
     hu=[HANG_TRAI, DAM_CHO], may=[dict(t=0, vi=[0.8, 2.2, 10.5], nhin=[0.5, 1.2, -3], fov=40)],
     thoai=[dict(vai='dan', at=0.4, text='Bốn mươi tám người. Chỉ vài người được chọn.')], am=dict(nen=[['gio', 0.12], ['chim', 0.05]], nhac='cang', nhac_to=0.35))
shot('s05', dai=2.2, **B14, nv=dict(vl=dict(ma=VL, hd=[dung([-0.3, -7.2], 170, 'nam-tay')], nhin=[[0, [0.2, 1.4, -1]]], bieucam=[[0, dict(sad=0.3, surprised=0.2)]]), tam=dict(**TAM0)),
     hu=[DAM_CHO], may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-25, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)], am=dict(sfx=[['tim', 0.2, 0.5, 2.0]]))
shot('s06', dai=2.8, **B14, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'),
     chu=[dict(text='TIÊN NGHỊCH', phu='Tập 2: Tiên nhân', kieu='tieu-de', tu=0.2, den=2.6)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5], ['vo-ngua', 2.2, 0.3, 0.6]], nhac='im'))
# ---------- B. lên đường ----------
XE_DEM = dict(loai='xe-ngua', ten='xe', duong=[[0, -12, 0, 90], [3.4, 12, 0, 90]])
shot('s07', dai=3.2, boicanh='duong-lang', gio='dem', hu=[XE_DEM],
     nv=dict(ct=dict(ma=CT, theo='xe', hd=[dict(hd='ngoi', ghe=[0, 0.98, 1.0], huong=0, tay='ban')]), vl=dict(ma=VL, theo='xe', hd=[dict(hd='ngoi', ghe=[0.2, 0.9, -0.5], huong=0, tay='om-sach', p=dict(head=[0.4, 0, 0.15]))], cam=[['tay-nai', 'leftHand', dict(pos=[-0.05, 0.02, 0.08])]], bieucam_co=dict(blink=1))),
     may=[dict(t=0, vi=[0, 1.2, 14], nhin=[0, 1.0, 0], fov=44)], am=dict(nen=[['de', 0.1]], sfx=[['vo-ngua', 0, 0.35, 3.2], ['banh-xe', 0, 0.3, 3.2]], nhac='em', nhac_to=0.3))
XE_DUNG = dict(loai='xe-ngua', ten='xe', duong=[[0, 10.6, 0.8, 0], [10, 10.6, 0.8, 0]])
shot('s08', dai=4.2, boicanh='nha-vuong', gio='dem', bc=dict(denLong=True), hu=[XE_DUNG],
     nv=dict(ct=dict(ma=CT, theo='xe', hd=[dict(hd='ngoi', ghe=[0, 0.98, 1.0], huong=180, tay='dui'), dict(hd='ngoi', t0=0.35, ghe=[0, 0.98, 1.0], huong=180, tay='dui', p=dict(handR=[-0.1, 1.5, 0.55], fingR='palm'))], nhin=[[0, 'nv:vl']], bieucam=[[1.2, dict(happy=0.6, blink=0.4)]]),
             vl=dict(ma=VL, theo='xe', hd=[dict(hd='ngoi', ghe=[0.15, 0.9, -0.3], huong=0, tay='om-sach'), dict(hd='gai-dau', t0=3.0, vi=[0.15, -0.3], cao=0.5, huong=0)], nhin=[[0, [10, 1.2, 4]], [0.8, 'nv:ct']], cam=[['tay-nai', 'leftHand', dict(pos=[-0.05, 0.02, 0.08])]], bieucam=[[0, dict(blink=1)], [0.8, dict(blink=0, sad=0.2)], [3.0, dict(happy=0.5, sad=0)]])),
     may=[dict(t=0, vi=[12.0, 1.7, 0.4], nhin=[10.6, 1.45, 0.6], fov=36, lac=0.3)],
     thoai=[dict(vai='ct', nv='ct', at=1.0, text='Thiết Trụ, lần đầu xa nhà, thấy thế nào?'), dict(vai='vl', nv='vl', at=2.2, text='Chẳng thấy gì ạ… chỉ hơi sợ, không biết tiên nhân có nhận không.')],
     am=dict(nen=[['de', 0.1]], nhac='em', nhac_to=0.3))
shot('s09', dai=2.4, boicanh='nha-vuong', gio='dem', bc=dict(denLong=True), hu=[XE_DUNG],
     nv=dict(ct=dict(ma=CT, theo='xe', hd=[dict(hd='cuoi-lon', vi=[0, 1.0], cao=0.56, huong=180), dict(hd='tu-the', t0=1.2, vi=[0, 1.0], cao=0.56, huong=180, p=dict(handR=[-0.5, 1.3, 0.3], fingR='sword', elbowR=[-0.6, -0.4, 0]))], nhin=[[0, 'nv:vl'], [1.2, [8, 1.5, 1.5]]])),
     may=[dict(t=0, vi=[12.6, 1.6, 2.4], nhin=dict(nv='ct', bo='nguc'), fov=34)],
     thoai=[dict(vai='ct', nv='ct', at=0.3, text='Thôi, nghĩ nhiều làm gì! Tới nhà chú rồi, ngủ đi, sáng mai chú đưa vào đại trạch.')], am=dict(sfx=[['ngua-hi', 0.2, 0.15]]))
shot('s10', dai=4.0, boicanh='trong-nha', gio='dem',
     nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi', ghe=[-0.9, 0.5, -0.9], huong=90, tay='om-sach'), dict(hd='ngoi', t0=1.2, ghe=[-0.9, 0.5, -0.9], huong=90, tay='sach-dui'), dict(hd='ngoi', t0=2.4, ghe=[-0.9, 0.5, -0.9], huong=90, tay='om-sach')], cam=[['tay-nai', 'leftHand', dict(pos=[-0.05, 0.02, 0.08])]], nhin=[[0, [2.4, 1.5, -0.9]], [1.2, [-0.5, 0.5, -0.9]], [2.4, [2.4, 1.5, -0.9]]])),
     may=[dict(t=0, vi=[0.9, 1.1, 1.3], nhin=[-0.8, 0.9, -0.9], fov=38)],
     thoai=[dict(vai='me', at=0.2, nghi=True, to=0.6, text='…con nhớ ăn.'), dict(vai='vt', at=1.4, nghi=True, to=0.6, text='…không có cái số đó đâu.'), dict(vai='vl', at=2.6, nghi=True, text='Mình… nhất định phải được chọn.')],
     am=dict(nen=[['de', 0.12]], sfx=[['ga-gay', 3.6, 0.25]], nhac='em', nhac_to=0.3))
# ---------- C. đại trạch ----------
DT = dict(boicanh='dai-trach', gio='sang')
shot('s11', dai=3.0, **DT, nv=dict(ct=dict(ma=CT, hd=[dict(hd='di', tu=[-4, 12.5], den=[-0.4, 10.4], t0=0, t1=1.6)]), vl=dict(ma=VL, hd=[dict(hd='di', tu=[-3.2, 13.0], den=[0.4, 10.6], t0=0, t1=1.5, tay='cam'), dung([0.4, 10.6], 160, p=dict())], cam=[['tay-nai', 'leftHand', dict(pos=[-0.02, -0.08, 0.05])]], nhin=[[0, [0, 1.3, 7]], [1.5, [0, 5, 7.5]]])),
     may=[dict(t=0, vi=[0.5, 1.2, 17], nhin=[0, 1.6, 7.5], fov=40), dict(t=1.5, vi=[0.5, 1.2, 17], nhin=[0, 1.6, 7.5], fov=40, den=dict(nhin=[0, 4.2, 7.5]))], am=dict(nen=[['chim', 0.1]], nhac='lang', nhac_to=0.35))
shot('s12', dai=3.8, **DT, nv=dict(ct=dict(ma=CT, hd=[dict(hd='di', tu=[-9.2, -6], den=[-9.2, 0.8], t0=0, t1=3.0), dung([-9.2, 0.8], 0)], nhin=[[0, 'nv:vl']]), vl=dict(ma=VL, hd=[dict(hd='di', tu=[-8.5, -6.2], den=[-8.5, 0.6], t0=0, t1=3.0, tay='cam'), dung([-8.5, 0.6], 0, 'cam')], gat=[[3.2, 0.3]], cam=[['tay-nai', 'leftHand', dict(pos=[-0.02, -0.08, 0.05])]], bieucam=[[2.0, dict(sad=0.3, angry=0.2)]])),
     may=[dict(t=0, vi=[-8.8, 1.45, 3.6], nhin=[-8.85, 1.3, -1], fov=38)],
     thoai=[dict(vai='ct', nv='ct', at=0.5, text='Thiết Trụ, lần này nhất định phải giành lấy thể diện cho cha cháu, đừng để họ hàng cười.')], am=dict(nen=[['chim', 0.06]]))
BC_SAN = dict(ma=BC, hd=[dung([1.6, 1.0], -70, 'sau')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(angry=0.2)]])
VT_SAN = dict(ma=VT, hd=[dung([4.2, -1.2], -100, 'khoanh')], nhin=[[0, [10, 1.5, -3]]], cam=[['ngoc-boi', 'hips']])
VH_SAN = dict(ma=VH, hd=[dict(hd='tu-the', vi=[5.4, 0.6], huong=-90, tay='buong', p=dict(), dao=dict(handL=[0, 0.02, 0, 2]))], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.5)]])
VL_SAN = dict(ma=VL, hd=[dung([-2.4, 1.4], 80, 'cam')], cam=[['tay-nai', 'leftHand', dict(pos=[-0.02, -0.08, 0.05])]], nhin=[[0, 'nv:bc']])
shot('s13', dai=3.0, **DT, nv=dict(bc=BC_SAN, vt=VT_SAN, vh=VH_SAN, ct=dict(ma=CT, hd=[dict(hd='di', tu=[-8, 2.5], den=[-3.3, 2.0], t0=0, t1=2.2), dung([-3.3, 2.0], 80)]), vl=dict(ma=VL, hd=[dict(hd='di', tu=[-7.4, 1.8], den=[-2.4, 1.4], t0=0, t1=2.2, tay='cam'), dung([-2.4, 1.4], 80, 'cam')], cam=[['tay-nai', 'leftHand', dict(pos=[-0.02, -0.08, 0.05])]])),
     may=[dict(t=0, vi=[0.5, 2.0, 6.8], nhin=[0.8, 1.2, -0.5], fov=46)], am=dict(nen=[['chim', 0.08]]))
shot('s14', dai=3.6, **DT, nv=dict(bc={**BC_SAN, 'hd': [dung([1.6, 1.0], -70, 'sau'), dict(hd='tu-the', t0=1.2, vi=[1.6, 1.0], huong=-70, tay='sau', p=dict(handR=[-0.45, 1.25, 0.25], fingR='sword', elbowR=[-0.6, -0.4, 0], head=[-0.12, 0, 0]))], 'bieucam': [[2.4, dict(angry=0.6)]], 'nhin': [[0, 'nv:vl'], [1.2, 'nv:vt'], [2.2, 'nv:vl']]}, vl=VL_SAN, vt=VT_SAN),
     may=[dict(t=0, vi=[-0.2, 1.1, 3.4], nhin=dict(nv='bc', bo='dau', lech=[0, -0.15, 0]), fov=34)],
     thoai=[dict(vai='bc', nv='bc', at=0.3, text='Thiết Trụ, lát nữa tiên nhân tới, đừng có làm trò lạ. Anh Vương Trác làm gì, mày làm nấy — nghe rõ chưa!')], am=dict(nen=[['chim', 0.05]]))
shot('s15', dai=1.6, **DT, nv=dict(vl={**VL_SAN, 'nhin': [[0, 'nv:bc'], [0.7, 'nv:vh']], 'bieucam': [[0, dict(angry=0.2)]]}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=25, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)])
shot('s16', dai=3.6, **DT, nv=dict(vh=dict(ma=VH, hd=[dict(hd='tu-the', vi=[5.4, 0.6], huong=-90, p=dict(handL=[0.1, 1.42, 0.15], handR=[-0.1, 1.42, 0.15], fingL='palm', fingR='palm')), dict(hd='di', t0=0.6, tu=[5.4, 0.6], den=[-1.5, 1.5], t1=1.8, chuky=0.55), dict(hd='tu-the', t0=1.8, vi=[-1.5, 1.5], huong=-100, p=dict(handR=[-0.02, 1.08, 0.18], fingR='fist', handL=[0.08, 0.95, 0.14], fingL='om'))], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.8, blink=0.5)], [0.6, dict(blink=0)]]), vl=VL_SAN),
     may=[dict(t=0, vi=[0.6, 1.3, 5.2], nhin=[1.2, 1.1, 1.0], fov=38)],
     thoai=[dict(vai='vh', nv='vh', at=1.9, text='Anh là anh Thiết Trụ nhà chú Hai phải không? Em là Vương Hạo!')], am=dict(sfx=[['trong-nho', 0.7, 0.15], ['trong-nho', 0.95, 0.15], ['trong-nho', 1.2, 0.15]]))
shot('s17', dai=2.2, **DT, nv=dict(vl={**VL_SAN, 'nhin': [[0, 'nv:vh']], 'gat': [[0.4, 0.2]], 'bieucam': [[0, dict(happy=0.6)]]}, vh=dict(ma=VH, hd=[dung([-1.5, 1.5], -100, 'om-sach')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.9)]]), bc={**BC_SAN, 'bieucam': [[0.8, dict(angry=0.7, aa=0.3)]]}),
     may=[dict(t=0, vi=[-1.9, 1.4, 3.8], nhin=[-1.9, 1.25, 1.4], fov=36)], hu=[dict(loai='la-bay', n=40, tam=[0, 1, 0], r=6, toc=4)], am=dict(sfx=[['gio-manh', 1.6, 0.4, 0.8]]))
# kiếm quang giáng
KQ = dict(loai='kiem-quang', a=[30, 45, -40], b=[0.6, 0.0, 0.2], tu=0.2, den=1.2, co=0.9)
shot('s18', dai=2.4, **DT, hu=[KQ], may=[dict(t=0, vi=[-2, 1.6, 6.8], nhin=[8, 14, -20], fov=52)], hk=dict(rung=[[1.2, 0.2]], loe=[[1.2, 0.2]]), am=dict(sfx=[['vut', 0.2, 0.7, 1.2], ['trong', 1.2, 0.5]], nhac='huyen', nhac_to=0.4))
TSH0 = dict(ma=TSH, hd=[dung([0.6, 0.2], 180, 'sau')], bieucam_co=dict(neutral=1))
shot('s19', dai=3.4, **DT, hu=[dict(loai='kiem-quang', a=[30, 45, -40], b=[0.6, 0.0, 0.2], tu=-1.2, den=-0.01, co=0.9), dict(loai='la-bay', n=30, tam=[0.6, 0.5, 0.2], r=4, toc=3)],
     nv=dict(tsh={**TSH0, 'hd': [dung([0.6, 0.2], 180, 'sau')], 'nhin': [[0, [0.6, 0.6, 4]], [1.2, 'nv:vt'], [1.8, 'nv:vl'], [2.4, 'nv:vh:hong']], 'gio_toc': [[0, [0, 2.5, 0]], [0.8, [0, 0, 0]]]}, vl=VL_SAN, vt=VT_SAN, vh={**VH_SAN, 'hd': [dung([-1.5, 1.5], -100, 'om-sach')]}),
     may=[dict(t=0, vi=[0.6, 0.6, 4.6], nhin=[0.6, 1.2, 0.2], fov=40)],
     thoai=[dict(vai='tsh', nv='tsh', at=1.3, text='Ba suất của Vương gia — là bọn này?')], am=dict(nen=[['gio', 0.1]], nhac='huyen', nhac_to=0.35))
shot('s20', dai=2.0, **DT, nv=dict(vl={**VL_SAN, 'nhin': [[0, 'nv:tsh']], 'khong_chop': True, 'bieucam_co': dict(surprised=0.7)}, tsh=TSH0),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=0.7), nhin=dict(nv='vl', bo='dau'), fov=28)], hk=dict(loc='saturate(0.75)'),
     thoai=[dict(vai='vl', at=0.3, nghi=True, text='Đây là… tiên nhân?')], am=dict(sfx=[['tim', 0, 0.6, 2.0]]))
BA = dict(vl={**VL_SAN, 'hd': [dung([-0.9, 2.2], 180, 'cam')], 'nhin': [[0, 'nv:tsh']]}, vh=dict(ma=VH, hd=[dung([0.0, 2.5], 180, 'buong', p=dict())], nhin=[[0, 'nv:tsh']], bieucam_co=dict(happy=0.5, surprised=0.4)),
          vt=dict(ma=VT, hd=[dung([1.2, 2.9], 200, 'khoanh')], nhin=[[0, [1, 1.5, 8]], [0.9, 'nv:tsh'], [1.3, [3, 1.5, 6]]], gat=[[1.4, -0.25]], cam=[['ngoc-boi', 'hips']], bieucam=[[0, dict(angry=0.3, happy=0.2)]]))
shot('s21', dai=2.6, **DT, nv=dict(BA, tsh=dict(TSH0, hd=[dung([0.6, 0.2], 0, 'sau')])), may=[dict(t=0, vi=[0.6, 1.3, 0.6], nhin=[0.1, 1.2, 2.6], fov=40)], am=dict(sfx=[['tach', 1.4, 0.2]]))
shot('s22', dai=4.0, **DT, nv=dict(tsh=dict(TSH0, hd=[dung([0.6, 0.2], 0, 'sau')], nhin=[[0, [3, 2, 4]], [1.6, 'nv:bc']]), bc=dict(ma=BC, hd=[dict(hd='di', tu=[-1.6, -0.6], den=[-0.2, -0.2], t0=0, t1=0.8), dict(hd='kum-num', t0=0.8, vi=[-0.2, -0.2], huong=80), dict(hd='tu-the', t0=3.0, vi=[-0.2, -0.2], huong=80, p=dict(handL=[0.3, 0.95, 0.3], spine=[0.3, 0, 0], fingL='cam'))], nhin=[[0, 'nv:tsh']])),
     may=[dict(t=0, vi=[0.2, 1.4, -3.3], nhin=[0.2, 1.25, 0], fov=38)],
     thoai=[dict(vai='bc', nv='bc', at=0.3, text='Thượng tiên, ba đứa này đúng là người Vương gia tiến cử ạ.'), dict(vai='tsh', nv='tsh', at=2.2, text='Ai là Vương Trác?'), dict(vai='bc', nv='bc', at=3.0, text='Thượng tiên, đây là con trai hèn mọn của tiểu nhân — Vương Trác.')])
shot('s23', dai=3.4, **DT, nv=dict(tsh=dict(TSH0, hd=[dung([0.6, 0.2], 0, 'sau')], nhin=[[0, 'nv:vt']], gat=[[1.0, 0.12]], bieucam=[[0.4, dict(happy=0.2)]]), vt=BA['vt']),
     may=[dict(t=0, vi=dict(nv='tsh', bo='dau', goc=25, xa=1.0), nhin=dict(nv='tsh', bo='dau', lech=[0, -0.08, 0]), fov=30)],
     thoai=[dict(vai='tsh', nv='tsh', at=0.5, text='Vương sư đệ quả nhiên nhất biểu nhân tài, thảo nào Đạo Hư sư thúc để mắt.')])
shot('s24', dai=3.6, **DT, nv=dict(vt=dict(ma=VT, hd=[dung([1.2, 2.9], 200, 'khoanh'), dict(hd='tu-the', t0=1.0, vi=[1.2, 2.9], huong=200, p=dict(handR=[-0.05, 0.85, 0.12], fingR='cam', head=[-0.12, 0, 0]))], nhin=[[0, 'nv:vl'], [1.0, 'nv:tsh']], cam=[['ngoc-boi', 'hips']], bieucam=[[0, dict(happy=0.4, angry=0.3)]]), tsh=dict(TSH0, hd=[dung([0.6, 0.2], 0, 'sau')]), vl=BA['vl']),
     may=[dict(t=0, vi=[1.5, 0.75, 4.4], nhin=dict(nv='vt', bo='dau', lech=[0, -0.2, 0]), fov=34)],
     thoai=[dict(vai='vt', nv='vt', at=0.9, text='Đương nhiên. Linh căn của bổn thiếu gia, Đạo Hư tiên nhân khen không ngớt lời.')])
shot('s25', dai=2.6, **DT, nv=dict(tsh=dict(TSH0, hd=[dung([0.6, 0.2], 0, 'sau'), dict(hd='tu-the', t0=1.6, vi=[0.6, 0.2], huong=0, p=dict(handR=[-0.6, 1.2, 0.4], fingR='palm', elbowR=[-0.6, -0.3, 0]))], nhin=[[0, 'nv:vt']], bieucam=[[0, dict(angry=0.4)], [0.8, dict(angry=0, happy=0.25)]])),
     may=[dict(t=0, vi=dict(nv='tsh', bo='dau', goc=-20, xa=0.85), nhin=dict(nv='tsh', bo='dau'), fov=30)], am=dict(sfx=[['vut-nhanh', 1.6, 0.4, 0.5]]))
AN06 = [[0, False], [0.6, True]]
shot('s26', dai=2.0, **DT, nv=dict(tsh={**TSH0, 'an': AN06}, vl={**BA['vl'], 'an': AN06}, vh={**BA['vh'], 'an': AN06}, vt={**BA['vt'], 'an': AN06}, bc=dict(ma=BC, hd=[dung([-1.2, -0.4], 60, 'buong')], nhin=[[0, [0.6, 1.5, 1.5]], [0.7, [30, 40, -40]]]), ct=dict(ma=CT, hd=[dung([-3.2, 1.4], 70)], nhin=[[0, [0.6, 1.5, 1.5]], [0.7, [30, 40, -40]]])),
     hu=[dict(loai='cuon-gio', tam=[0.3, 0, 2.2], tu=0.0, den=0.7, r=1.6), dict(loai='truong-hong', a=[0.3, 1.2, 2.2], b=[30, 40, -40], tu=0.55, den=1.4, co=0.7), dict(loai='la-bay', n=40, tam=[0, 1, 1], r=5, toc=2)],
     may=[dict(t=0, vi=[-0.8, 1.9, 6.2], nhin=[1.2, 2.4, 0], fov=46)], hk=dict(rung=[[0.55, 0.15]]), am=dict(sfx=[['vut', 0.5, 0.7, 1.2]]))
shot('s27', dai=3.0, **DT, nv=dict(ct=dict(ma=CT, hd=[dung([-3.2, 1.4], 70, 'nam-tay')], nhin=[[0, [30, 40, -40]]], bieucam=[[0, dict(sad=0.2, angry=0.2)]])),
     hu=[dict(loai='vet-sang', a=[12, 22, -20], b=[40, 45, -60], tu=0, den=2.4, co=1.5)],
     may=[dict(t=0, vi=[-4.0, 1.3, 3.2], nhin=dict(nv='ct', bo='dau', lech=[0.3, 0.1, 0]), fov=36)],
     thoai=[dict(vai='ct', nv='ct', at=0.6, text='Thiết Trụ… nhất định phải được chọn đấy!')], am=dict(nhac='dang', nhac_to=0.35))
# ---------- D. bay + sơn môn ----------
def bay(t0, t1, a, b): return dict(hd='dung-kiem', duong=[[t0] + a, [t1] + b], lech=80)
TSH_BAY = dict(ma=TSH, hd=[bay(0, 3.2, [-14, 2, 0], [14, 3, 0])], gio_toc=[-3, 0, 0])
KEP = lambda lech: dict(ma=VL, theo_nv=dict(nv='tsh', lech=lech), hd=[dict(hd='bi-kep', vi=[0, 0], huong=0)], bieucam_co=dict(sad=0.5, blink=0.6), gio_toc=[-3, 0.5, 0])
shot('s28', dai=3.0, boicanh='tren-may', gio='sang', nv=dict(tsh=TSH_BAY, vl=KEP([0.32, 0.55, 0.0]), vh={**KEP([-0.35, 0.55, 0.0]), 'ma': VH}),
     may=[dict(t=0, vi=dict(nv='tsh', bo='hong', goc=-10, xa=3.2, cao=0.3), nhin=dict(nv='tsh', bo='hong'), fov=38)], hk=dict(toc=[0, 3.0, 0.5, 0.5]),
     am=dict(sfx=[['gio-manh', 0, 0.7, 3.0]], nhac='huyen', nhac_to=0.3))
S[-1]['nv']['vh']['ma'] = VH
shot('s29', dai=1.8, boicanh='duong-lang', gio='sang', may=[dict(t=0, vi=[0, 60, 20], nhin=[0, 0, 10], fov=50, den=dict(vi=[-30, 60, 20], nhin=[-30, 0, 10]), tuyen=True)], am=dict(sfx=[['gio-manh', 0, 0.6, 1.8]]))
shot('s30', dai=2.2, boicanh='tren-may', gio='sang', nv=dict(tsh=TSH_BAY, vl={**KEP([0.32, 0.55, 0.0]), 'bieucam': [[0, dict(sad=0.5)], [0.8, dict(blink=1, happy=0.3)]], 'bieucam_co': None}),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-60, xa=0.9), nhin=dict(nv='vl', bo='dau'), fov=32)],
     thoai=[dict(vai='tsh', at=0.2, text='Không muốn mù thì nhắm mắt lại.')], am=dict(sfx=[['gio-manh', 0, 0.6, 2.2]]))
S[-1]['nv']['vl'].pop('bieucam_co')
BA14 = dict(vl=dict(ma=VL, hd=[dict(hd='nga', vi=[-1.0, 0.5], huong=180, day=1.4)], nhin=[[1.8, [38, 60, -70]]]), vh=dict(ma=VH, hd=[dict(hd='nga', vi=[0, 0.8], huong=170, day=1.5)]), vt=dict(ma=VT, hd=[dict(hd='nga', vi=[1.1, 0.4], huong=190, day=1.2)]))
shot('s31', dai=2.6, **B14, nv=dict(tsh=dict(ma=TSH, hd=[dung([0, -0.6], 180, 'sau')], an=[[0, True], [0.2, False]]), **BA14),
     hu=[dict(loai='truong-hong', a=[30, 30, -30], b=[0, 1, 0], tu=-0.6, den=0.2, co=0.6)], may=[dict(t=0, vi=[0, 2.6, 5.2], nhin=[0, 0.3, 0], fov=42)], hk=dict(rung=[[0.25, 0.15]]),
     am=dict(sfx=[['cop', 0.3, 0.35], ['cop', 0.42, 0.3], ['cop', 0.55, 0.3]]))
BA_SAU = dict(vl=dict(ma=VL, hd=[dung([-1.0, 0.5], 200)], nhin=[[0, [38, 30, -70]], [2.5, [38, 75, -70]]], bieucam_co=dict(surprised=0.5)), vh=dict(ma=VH, hd=[dung([0, 0.8], 190)], nhin=[[0, [38, 60, -70]]]), vt=dict(ma=VT, hd=[dung([1.1, 0.4], 200)], nhin=[[0, [38, 60, -70]]]))
shot('s32', dai=5.4, **B14, nv=BA_SAU, hu=[dict(loai='bay-mau', vi=[38, 75, -70], r=4, co=14)],
     may=[dict(t=0, vi=[-2.4, 1.3, 4.4], nhin=[20, 3, -40], fov=46, den=dict(nhin=[30, 45, -60]))],
     thoai=[dict(vai='dan', at=0.4, text='Hằng Nhạc Phái — một trong số ít tông môn tu chân của Triệu quốc. Năm trăm năm trước từng thống lĩnh cả giới tu chân… nay đã suy tàn. Nhưng với phàm nhân, vẫn là nơi cao không với tới.')],
     am=dict(nen=[['chim', 0.08], ['gio', 0.08]], sfx=[['chuong', 1.0, 0.2, 3]], nhac='huyen', nhac_to=0.55))
shot('s33', dai=2.0, **B14, nv=dict(vl={**BA_SAU['vl'], 'hd': [dung([-1.0, 0.5], 60)], 'nhin': [[0, [38, 75, -70]]], 'bieucam_co': dict(surprised=0.8, aa=0.4)}, vt={**BA_SAU['vt'], 'hd': [dung([-0.2, 0.0], 60)], 'bieucam_co': dict(surprised=0.5)}),
     hu=[dict(loai='bay-mau', vi=[38, 75, -70], r=4, co=14)], may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=10, xa=0.9), nhin=dict(nv='vl', bo='dau', lech=[0.2, 0, 0]), fov=32)])
TAM_DEN = dict(ma=TAM, hd=[dict(hd='dung-kiem', duong=[[0, 14, 2.5, -14], [1.0, 1.6, 0.0, -0.4]], lech=-90), dung([1.6, -0.4], -80, 'sau', t0=1.0)], nhin=[[0, 'nv:tsh'], [2.0, 'nv:vt']], bieucam=[[2.4, dict(happy=0.3)]])
TSH14 = dict(ma=TSH, hd=[dung([0, -0.6], 90, 'sau'), dung([0, -0.6], 90, 'chap', t0=1.3)], nhin=[[0, 'nv:tam']])
shot('s34', dai=3.6, **B14, nv=dict(tam=TAM_DEN, tsh=TSH14, vl=dict(ma=VL, hd=[dung([-1.0, 0.5], 60)]), vt=dict(ma=VT, hd=[dung([-0.2, 0.2], 60)]), vh=dict(ma=VH, hd=[dung([-1.6, 0.9], 60)])),
     may=[dict(t=0, vi=[0.2, 1.4, 4.6], nhin=[0.6, 1.2, -0.4], fov=40)],
     thoai=[dict(vai='tam', nv='tam', at=1.2, text='Trương sư đệ, ba đứa này là người Vương gia tiến cử?'), dict(vai='tsh', nv='tsh', at=3.0, text='Tam sư huynh, đúng là chúng.')])
shot('s35', dai=3.0, **B14, nv=dict(tam=dict(ma=TAM, hd=[dung([1.6, -0.4], -80, 'sau')], nhin=[[0, 'nv:tsh']]), tsh=dict(ma=TSH, hd=[dung([0, -0.6], 90, 'chap'), dung([0, -0.6], 60, 'sau', t0=2.2)], an=[[0, False], [2.5, True]], nhin=[[0, 'nv:tam']])),
     hu=[dict(loai='truong-hong', a=[0, 1, -0.6], b=[14, 6, -14], tu=2.45, den=2.9, co=0.5)], hk=dict(tan_anh=[[2.3, 2.9]]),
     may=[dict(t=0, vi=[0.8, 1.4, 2.8], nhin=[0.9, 1.3, -0.5], fov=36)],
     thoai=[dict(vai='tam', nv='tam', at=0.2, text='Chưởng môn biết đệ đang tu tới chỗ then chốt, giao ta chủ trì khảo hạch lần này. Đệ đi tu luyện đi.')], am=dict(sfx=[['vut', 2.45, 0.5, 0.8]]))
shot('s36', dai=3.6, **B14, nv=dict(vl=dict(ma=VL, hd=[dung([-1.0, 0.5], 60)], nhin=[[0, [1.6, 1.4, -0.4]], [0.8, 'nv:vh']]), vh=dict(ma=VH, hd=[dict(hd='tu-the', vi=[-1.35, 0.85], huong=60, p=dict(handL=[0.25, 1.05, 0.25], fingL='cam', handR=[-0.05, 0.98, 0.15], fingR='om', spine=[0.1, 0, -0.1]), dao=dict(handR=[0.02, 0, 0, 2]))], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.7, surprised=0.3)]])),
     may=[dict(t=0, vi=[-0.2, 1.35, 1.9], nhin=[-1.15, 1.3, 0.65], fov=34)],
     thoai=[dict(vai='vh', nv='vh', at=0.3, to=0.85, text='Đây là chỗ tiên nhân ở đấy… Vương Hạo này nói gì cũng phải được chọn!')])
# ---------- E. khảo hạch ----------
shot('s37', dai=3.2, **B14, hu=[DAM_CHO] + [dict(loai='kiem-quang', a=[30 + i * 4, 40, -40], b=[-3 + i * 1.5, 0, -6 - (i % 2)], tu=0.2 + i * 0.5, den=0.9 + i * 0.5, co=0.6) for i in range(5)],
     may=[dict(t=0, vi=[0, 2.0, 9], nhin=[2, 6, -10], fov=48)], am=dict(sfx=[['vut', 0.2 + i * 0.5, 0.35, 0.8] for i in range(5)]))
shot('s38', dai=3.8, **B14, nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], 180, 'sau')], bieucam_co=dict(neutral=1)), vl=dict(ma=VL, hd=[dung([-0.3, -7.2], 0, 'nam-tay')], nhin=[[0, 'nv:tam']])),
     hu=[DAM_CHO], may=[dict(t=0, vi=[0.6, 0.9, 1.6], nhin=[-0.3, 1.5, -7], fov=40)],
     thoai=[dict(vai='tam', nv='tam', at=0.2, text='Trong các ngươi, chỉ rất ít kẻ được chọn làm đệ tử Hằng Nhạc. Tu tiên, trước hết xem thiên tư. Ta gọi ai, kẻ đó lên.')], am=dict(nhac='cang', nhac_to=0.3))
shot('s39', dai=3.6, **B14, nv=dict(tam=thu('thi-sinh-2'), ts=dict(ma='thi-sinh-2', hd=[dung([-0.38, -0.48], 150, 'nam-tay'), dict(hd='di', t0=1.2, tu=[-0.38, -0.48], den=[-4.5, -1.2], t1=3.6, chuky=1.3)], bieucam=[[0.9, dict(sad=0.8)]])),
     hu=[dict(loai='loe-dau', nv='ts', tu=0.35, dai=0.45, mau='xam'), HANG_TRAI], may=[dict(t=0, vi=[0.4, 1.5, 4.0], nhin=[-0.8, 1.2, -0.6], fov=38)],
     thoai=[dict(vai='tam', nv='tam', at=0.5, text='Không hợp lệ, sang trái.'), dict(vai='tam', nv='tam', at=2.2, text='Không hợp lệ.'), dict(vai='tam', nv='tam', at=3.0, text='Không hợp lệ.')])
shot('s40', dai=3.6, **B14, nv=dict(tam={**thu(VT), 'bieucam': [[0.8, dict(happy=0.5)]]}, ts=dict(ma=VT, hd=[dung([-0.38, -0.48], 150, 'chap')], nhin=[[0, 'nv:tam']], bieucam=[[0, dict(sad=0.3, surprised=0.3)], [1.0, dict(happy=0.4)]])),
     hu=[dict(loai='loe-dau', nv='ts', tu=0.35, dai=0.9, mau='vang')], may=[dict(t=0, vi=[0.9, 1.5, 3.0], nhin=[-0.25, 1.35, -0.6], fov=36)],
     thoai=[dict(vai='tam', nv='tam', at=1.0, text='Ngươi tên gì?'), dict(vai='vt', nv='ts', at=1.8, text='Bẩm thượng tiên, tiểu tử Vương Trác.'), dict(vai='tam', nv='tam', at=3.2, text='À, ngươi là Vương Trác mà Đạo Hư sư thúc nhắc tới. Sang phải.')],
     am=dict(sfx=[['chuong-cao', 0.35, 0.35, 2]]))
shot('s41', dai=2.4, **B14, nv=dict(tam=dict(**TAM0), vt=dict(ma=VT, hd=[dict(hd='di', tu=[-0.4, -0.3], den=[5.2, -0.8], t0=0, t1=1.8), dung([5.2, -0.8], 180, 'khoanh', t0=1.8)], nhin=[[1.8, [0, 1.3, -6]]], bieucam=[[1.8, dict(happy=0.3, angry=0.3)]])),
     hu=[DAM_CHO, HANG_TRAI], may=[dict(t=0, vi=[0.8, 2.2, 10.5], nhin=[1.5, 1.2, -3], fov=40)])
shot('s42', dai=2.6, **B14, nv=dict(vh=dict(ma=VH, hd=[dung([0.2, -7.2], -60, 'om-sach')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(angry=0.5)]]), vl=dict(ma=VL, hd=[dung([-0.3, -7.2], 170, 'nam-tay')], nhin=[[0, [5, 1.3, -0.8]]], bieucam=[[0.6, dict(angry=0.4)]])),
     hu=[DAM_CHO], may=[dict(t=0, vi=[0.1, 1.4, -5.6], nhin=[-0.05, 1.3, -7.2], fov=34)],
     thoai=[dict(vai='vh', nv='vh', at=0.2, to=0.75, text='Mẹ nó, thằng đó chó ngáp phải ruồi.')])
shot('s43', dai=2.0, **B14, nv=dict(tam={**thu(TN), 'bieucam': [[0.8, dict(surprised=0.3)]]}, ts=dict(ma=TN, hd=[dung([-0.38, -0.48], 150, 'chap'), dict(hd='di', t0=1.3, tu=[-0.38, -0.48], den=[2.0, -0.6], t1=2.0, chuky=0.6)], nhin=[[0, 'nv:tam']], bieucam=[[1.0, dict(surprised=0.6)]])),
     hu=[dict(loai='loe-dau', nv='ts', tu=0.3, dai=0.6, mau='vang')], may=[dict(t=0, vi=[0.9, 1.5, 3.0], nhin=[-0.25, 1.3, -0.6], fov=36)],
     thoai=[dict(vai='tam', nv='tam', at=0.9, text='Không tệ. Sang phải.')], am=dict(sfx=[['chuong-cao', 0.3, 0.3, 2]]))
shot('s44', dai=3.4, **B14, nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], -20, 'sau')], nhin=[[0, 'nv:vh']], bieucam=[[2.6, dict(happy=0.9, aa=0.4)]]),
                                     vh=dict(ma=VH, hd=[dict(hd='di', tu=[-1.6, -4.5], den=[-0.5, -0.3], t0=0, t1=0.7, chuky=0.5), dict(hd='quy', t0=0.7, vi=[-0.5, -0.3], huong=160, quy=0.3, lay=0.4, giu=0.15), dict(hd='quy', t0=1.55, vi=[-0.5, -0.3], huong=160, quy=0.01, lay=0.0, giu=0.15, cat=True), dict(hd='quy', t0=2.25, vi=[-0.5, -0.3], huong=160, quy=0.01, cat=True)], nhin=[[0, 'nv:tam']], bieucam=[[0, dict(happy=0.9)]])),
     may=[dict(t=0, vi=[1.6, 1.0, 2.6], nhin=[-0.3, 0.8, -0.6], fov=40)],
     thoai=[dict(vai='vh', nv='vh', at=0.8, text='Thượng tiên tiên phúc vĩnh hưởng, thọ tỷ thiên tề! Tiểu tử Vương Hạo… ngài thử bao nhiêu người mệt lắm rồi, hay ngài nghỉ chút đã? Tiểu tử không vội đâu!')],
     am=dict(sfx=[['cop', 1.1, 0.3], ['cop', 1.85, 0.3], ['cop', 2.55, 0.3]]))
VH_QUY = dict(ma=VH, hd=[dict(hd='quy', vi=[-0.5, -0.3], huong=160, quy=0.01, cat=True)], nhin=[[0, 'nv:tam']], bieucam=[[0, dict(happy=0.6)]])
shot('s45', dai=2.0, **B14, nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], -35, 'sau'), dict(hd='tu-the', t0=0.05, vi=[0, -1], huong=-35, tay='sau', dat_tay='vh', nang=0.2)], gat=[[1.0, 0.15]]), vh=VH_QUY),
     hu=[dict(loai='loe-dau', nv='vh', tu=0.35, dai=0.45, mau='xam')], may=[dict(t=0, vi=[0.1, 1.5, 0.6], nhin=[-0.45, 0.95, -0.3], fov=32)],
     thoai=[dict(vai='tam', nv='tam', at=0.8, text='Tư chất kém một chút, không…')])
shot('s46', dai=3.6, **B14, nv=dict(vh=dict(ma=VH, hd=[dict(hd='dang', vi=[-0.5, -0.3], huong=160, quy=True)], cam=[['hop-ngoc', 'rightHand', dict(pos=[-0.08, 0.02, 0.06])]], nhin=[[0, 'nv:tam']], bieucam=[[0, dict(happy=0.8)]]), tam=dict(ma=TAM, hd=[dung([0, -1], -20, 'sau')], nhin=[[0, 'nv:vh']])),
     may=[dict(t=0, vi=[-0.6, 0.9, 1.6], nhin=[-0.5, 1.0, -0.3], fov=38)],
     thoai=[dict(vai='vh', nv='vh', at=0.4, text='Thượng tiên! Đây là cha tiểu tử tình cờ nhặt được trong núi, mở mãi không ra, tiểu tử đặc biệt mang tới dâng ngài!')])
shot('s47', dai=3.2, **B14, nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], -20, 'sau'), dict(hd='tu-the', t0=0.6, vi=[0, -1], huong=-20, p=dict(handR=[-0.05, 1.18, 0.32], handL=[0.08, 1.15, 0.3], fingR='cam', fingL='cam'))], cam=[['hop-ngoc', 'rightHand', dict(tu=0.6, pos=[-0.06, 0.02, 0.05])]], nhin=[[0, 'nv:vh'], [0.6, [0, 1.2, -0.6]]], bieucam=[[0.6, dict(surprised=0.8)]])),
     hu=[dict(loai='loe-diem', vi=[-0.05, 1.32, -0.62], tu=1.4, co=0.3)], may=[dict(t=0, vi=dict(nv='tam', bo='dau', goc=-25, xa=0.85), nhin=dict(nv='tam', bo='dau', lech=[0, -0.15, 0]), fov=32)],
     thoai=[dict(vai='tam', nv='tam', at=0.9, text='Ồ… linh chi ba trăm năm! Hộp này bị tu sĩ phong ấn — thảo nào cha ngươi không mở được.')], am=dict(sfx=[['chuong-cao', 1.4, 0.25, 1.2]]))
shot('s48', dai=3.6, **B14, nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], -20, 'cam')], cam=[['hop-ngoc', 'rightHand', dict(pos=[-0.06, 0.02, 0.05])]], nhin=[[0, 'nv:vh']], bieucam=[[0, dict(happy=0.4)]]),
                                     vh=dict(ma=VH, hd=[dict(hd='quy', vi=[-0.5, -0.3], huong=160, quy=0.01, cat=True), dict(hd='di', t0=3.0, tu=[-0.5, -0.3], den=[3.5, -0.6], t1=3.6, chuky=0.5)], nhin=[[0, 'nv:tam']], bieucam=[[0, dict(happy=1.0)]])),
     may=[dict(t=0, vi=[1.8, 1.3, 2.2], nhin=[-0.2, 1.0, -0.6], fov=40)],
     thoai=[dict(vai='tam', nv='tam', at=0.2, text='Bên ta đang thiếu một đồng tử luyện đan. Thấy ngươi lanh lợi — có muốn làm dược đồng của ta?'), dict(vai='vh', nv='vh', text='Muốn! Thượng tiên, con muốn!'), dict(vai='tam', nv='tam', text='Làm dược đồng cũng được tu tiên thuật như đệ tử khác. Sang phải.')])
shot('s49', dai=3.2, **B14, nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], -40, 'sau')], bieucam=[[0, dict(angry=0.5)]]), d1=dict(ma='de-tu-hnp', hd=[dung([-6.0, 0.2], -60, 'sau')], an=[[0, False], [1.8, True]]), d2=dict(ma='de-tu-hnp', hd=[dung([-7.5, 0.0], -60, 'sau')], an=[[0, False], [1.8, True]])),
     hu=[HANG_TRAI, dict(loai='truong-hong', a=[-6.8, 1, -1], b=[-40, 30, -20], tu=1.85, den=2.5, co=0.5)], may=[dict(t=0, vi=[-3.5, 1.7, 6.5], nhin=[-5.5, 1.1, -1], fov=40)],
     thoai=[dict(vai='tam', nv='tam', at=0.3, text='Kẻ nào khóc — đưa đi ngay!')], am=dict(sfx=[['vut', 1.85, 0.5, 0.8]]))
# VL bị gọi lên, trượt
shot('s50', dai=4.6, **B14, gio_toi=True, nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], -20, 'sau'), dict(hd='tu-the', t0=0.2, vi=[0, -1], huong=-20, p=dict(handR=[-0.3, 1.25, 0.4], fingR='sword', elbowR=[-0.6, -0.4, 0])), dung([0, -1], -35, 'sau', t0=1.2)]),
                                     vl=dict(ma=VL, hd=[dung([-1.4, -5.6], 160, 'nam-tay'), dict(hd='di', t0=1.2, tu=[-1.4, -5.6], den=[-0.38, -0.48], t1=4.2, chuky=1.2), dung([-0.38, -0.48], 150, 'nam-tay', t0=4.2)], nhin=[[0, 'nv:tam']], bieucam=[[0, dict(surprised=0.4)], [1.0, dict(angry=0.3)]])),
     hu=[DAM_CHO], may=[dict(t=0, vi=[1.5, 1.5, 3.2], nhin=[-0.9, 1.2, -3], fov=38)],
     thoai=[dict(vai='vl', at=2.2, nghi=True, text='Ta nhất định được chọn!')], am=dict(nen=[['gio', 0.15]], nhac='im'))
shot('s51', dai=3.4, **B14, nv=dict(tam=dict(**thu(VL)), ts=dict(ma=VL, hd=[dung([-0.38, -0.48], 150, 'nam-tay')], nhin=[[0, 'nv:tam']], khong_chop=True, bieucam=[[0.9, dict(surprised=0.9)]])),
     hu=[dict(loai='loe-dau', nv='ts', tu=0.5, dai=0.45, mau='xam')], may=[dict(t=0, vi=[-0.1, 1.95, 0.2], nhin=[-0.38, 1.2, -0.48], fov=36)], hk=dict(loc='saturate(0.55)'),
     thoai=[dict(vai='tam', nv='tam', at=1.0, text='Không hợp lệ!')], am=dict(sfx=[['huyen-ao', 0.5, 0.2, 0.6], ['chuong-cao', 1.6, 0.25, 2.0]], nhac='im'))
S[-1]['thoai'][0]['vong'] = True
shot('s52', dai=4.0, **B14, nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[-0.6, -0.4], den=[-4.2, -1.0], t0=0, t1=3.0, chuky=1.5), dung([-4.2, -1.0], 0, t0=3.0)], bieucam_co=dict(sad=0.5)),
                                     vt=dict(ma=VT, hd=[dung([5.2, -0.8], -110, 'khoanh')], nhin=[[0, 'nv:vl']], bieucam=[[1.0, dict(happy=0.4, angry=0.3)]]), vh=dict(ma=VH, hd=[dung([3.6, -0.6], -100)], nhin=[[0, 'nv:vl']]), tn=dict(ma=TN, hd=[dung([2.0, -0.7], -90, 'chap')])),
     hu=[HANG_TRAI], may=[dict(t=0, vi=[0.5, 1.6, 7.5], nhin=[0, 1.0, -1], fov=42)], hk=dict(tint=['rgba(60,70,110,0.18)', 'multiply']), am=dict(nen=[['gio', 0.15]], nhac='buon', nhac_to=0.35))
shot('s53', dai=5.0, **B14, nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], 160, 'sau'), dict(hd='tu-the', t0=3.0, vi=[0, -1], huong=160, p=dict(handR=[-0.45, 1.3, 0.3], fingR='sword', elbowR=[-0.6, -0.4, 0]))], bieucam_co=dict(neutral=1))),
     hu=[HANG_TRAI], may=[dict(t=0, vi=[-1.2, 1.4, 1.5], nhin=dict(nv='tam', bo='nguc', lech=[0, 0.1, 0]), fov=36)],
     thoai=[dict(vai='tam', nv='tam', at=0.2, text='Tu tiên, tư chất tuy quan trọng, nhưng nghị lực mới là then chốt. Các ngươi tư chất tầm thường — nếu có nghị lực, vẫn có thể làm ký danh đệ tử. Khảo hạch thứ hai: leo bậc đá này lên tới đỉnh. Hết ngày thứ ba chưa tới — là thất bại. Ai không chịu nổi, hô to “bỏ cuộc”, sẽ có người mang đi.')])
shot('s54', dai=3.0, **B14, nv=dict(tam=dict(ma=TAM, hd=[dict(hd='dung-kiem', duong=[[0, 0, 0, -1], [0.8, 0, 0, -1], [3.0, 20, 25, -40]], lech=-80)]), vt=dict(ma=VT, hd=[dict(hd='dung-kiem', duong=[[0, 5.2, 0, -0.8], [0.9, 5.2, 0, -0.8], [3.0, 22, 24, -42]], lech=-80)]), tn=dict(ma=TN, hd=[dict(hd='dung-kiem', duong=[[0, 2.0, 0, -0.7], [1.0, 2.0, 0, -0.7], [3.0, 21, 23, -44]], lech=-80)]),
                                     vh=dict(ma=VH, hd=[dict(hd='di', tu=[3.6, -0.6], den=[9, 3], t0=0.5, t1=3.0, tay='vay')], nhin=[[0, [-4.2, 1.2, -1]]])),
     hu=[HANG_TRAI], may=[dict(t=0, vi=[-1, 2.2, 10], nhin=[4, 3.5, -6], fov=46)],
     thoai=[dict(vai='tam', at=0.1, text='Ba đứa theo ta gặp chưởng môn. Vương Hạo — ngươi tới đan phòng.')], am=dict(sfx=[['vut', 0.8, 0.4, 1.0]]))
shot('s55', dai=3.2, **B14, nv=dict(vl=dict(ma=VL, hd=[dung([-4.2, -1.0], 60, 'nam-tay')], nhin=[[0, [-4, 1.1, -3]], [0.8, [38, 40, -70]]], bieucam=[[0, dict(sad=0.5)], [1.6, dict(sad=0, angry=0.45)]])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-10, xa=0.85), nhin=dict(nv='vl', bo='dau'), fov=30)], am=dict(nhac='dang', nhac_to=0.35))
TS_BAC = [dict(ma=m, hd=[dung([14 + dx, -13.0 + dz], -140), dict(hd='leo', t0=t, tu=[14 + dx, -13 + dz, 0], den=[bx, bz, 1.2], t1=t + 3.2)]) for m, dx, dz, t, bx, bz in
          [('thi-sinh-1', -1.0, 1.2, 1.5, 17.2, -16.4), ('thi-sinh-2', 0.8, 1.5, 2.0, 17.8, -15.8), ('thi-sinh-3', -0.2, 2.2, 2.4, 16.6, -16.9)]]
shot('s56', dai=4.4, **B14, nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[12.4, -11.4], den=[14.2, -13.4], t0=0, t1=1.0), dict(hd='leo', t0=1.0, tu=[14.2, -13.4, 0], den=[18.2, -17.2, 1.6], t1=4.4)]), t1=TS_BAC[0], t2=TS_BAC[1], t3=TS_BAC[2]),
     hu=[dict(loai='dam-nguoi', tam=[11.5, -10.5], n=14, r=2.2, huong=-140)], may=[dict(t=0, vi=[7.5, 1.6, -5.5], nhin=[16, 2.5, -16], fov=40)],
     thoai=[dict(vai='dan', at=0.5, text='Ba mươi chín người bước lên bậc đá — mỗi người một con đường khác nhau.')], am=dict(sfx=[['trong-nho', 1.0 + i * 0.5, 0.2] for i in range(7)], nhac='dang', nhac_to=0.4))
shot('s57', dai=3.0, **B14, may=[dict(t=0, vi=[12.5, 0.8, -9], nhin=[30, 30, -60], fov=44, den=dict(vi=[13.8, 1.6, -11.2]))], hk=dict(fade_ra=0.5),
     chu=[dict(text='Tập sau: Vô tình', kieu='nho', y=0.82, tu=0.8, den=3.0)], thoai=[dict(vai='dan', at=0.3, text='Ba ngày… một bậc thang không có điểm cuối.')],
     am=dict(sfx=[['chuong', 0.2, 0.3, 3]], nhac='huyen', nhac_to=0.45))

import sys; sys.path.insert(0, D); from _them import them; them(S)  # bản dài 5–6 phút
from _sua import sua_tap; sua_tap(S); from _loi import sua_loi; sua_loi(S)  # lỗi Mac báo sau render  # rà soát: dễ hiểu + hành động
from _mac import mac; mac(S)  # Mac sửa sau khi tự xem
for s in S:
    json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-02', tieu_de='Tiên Nghịch — Tập 2: Tiên nhân', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
