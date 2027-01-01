# Sinh shot Tập 5 "Hạt châu đá" (Chương 7 cuối – 8) theo kich-ban/tap-05.md. Chạy: python shot/tap-05/_viet.py
# B20 'dinh-nui': tảng đá ngồi (0,0), bụi cây trái-sau (-2.6..-0.8, -2.5), mép vực bán kính 4.5 (nhảy ra phía +x), núi Hằng Nhạc xa bên PHẢI.
# B22 'hang': miệng hang TRÁI (x -3.1), phong nhãn vách PHẢI-sau (3.05, 1.2, -1.5), góc an toàn trái-trước (-1.3, 0.9).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
VL, CHA, ME, CT = 'vuong-lam-15t', 'cha', 'me', 'chu-tu'
DN = dict(boicanh='dinh-nui', gio='sang', bc=dict(r=4.5))
VL_DA = dict(ma=VL, hd=[ngoi([0, 0.42, 0], 80, 'an')], nhin=[[0, [80, 30, -40]]], cam=[['tay-nai', 'leftHand', dict(pos=[0.05, 0.02, 0.05])]])
HO_RINH = dict(loai='bach-ho', vi=[-1.8, 0, -2.9], huong=40, rinh=[0, 3.0], buoc=0.6, dai=True)
# ---------- A. móc câu (nhảy trước) ----------
shot('s01', dai=3.6, **DN, nv=dict(vl=VL_DA), may=[dict(t=0, vi=[-1.2, 1.2, 5.5], nhin=[4, 1.5, -3], fov=44)], am=dict(nen=[['gio', 0.15], ['chim', 0.06]], nhac='tram', nhac_to=0.3))
shot('s02', dai=2.2, **DN, hu=[dict(loai='bach-ho', vi=[-1.9, 0, -3.4], huong=40, rinh=[-1, -1]), dict(loai='la-bay', n=10, tam=[-1.6, 0.6, -2.4], r=1)], may=[dict(t=0, vi=[-0.6, 0.9, -0.6], nhin=[-1.7, 0.8, -2.8], fov=34)], hk=dict(loc='brightness(0.8)'), am=dict(sfx=[['gio-manh', 0.2, 0.2, 0.8]], nhac='cang', nhac_to=0.35))
shot('s03', dai=1.8, **DN, nv=dict(vl={**VL_DA, 'hd': [ngoi([0, 0.42, 0], 80, 'dui')], 'nhin': [[0, [80, 30, -40]], [0.8, [-2, 1, -3]]], 'bieucam': [[0.3, dict(surprised=0.7)]]}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-10, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)])
shot('s04', dai=3.0, **DN, hu=[HO_RINH], may=[dict(t=0, vi=[1.2, 0.9, 0.8], nhin=[-1.2, 1.0, -2.2], fov=36)], am=dict(sfx=[['tim', 0, 0.5, 3.0]]))
shot('s05', dai=1.4, **DN, nv=dict(vl={**VL_DA, 'hd': [dung([0.2, 0.2], -140, 'buong')], 'nhin': [[0, [-1.2, 1.0, -2.0]]], 'bieucam_co': dict(surprised=0.8)}), hu=[dict(loai='bach-ho', vi=[-1.2, 0, -2.2], huong=40, gam=0.1, vo=[0.9, 1.4, [-1.2, 0, -2.2], [-0.3, 0, -1.0]])],
     may=[dict(t=0, vi=[2.5, 1.2, 3.2], nhin=[-0.5, 0.9, -1.2], fov=42)], hk=dict(rung=[[0.2, 0.2]]), am=dict(sfx=[['trong', 0.1, 0.6], ['ngua-hi', 0.15, 0.3]]))
shot('s06', dai=2.2, **DN, nv=dict(vl=dict(ma=VL, hd=[dung([0.2, 0.2], -140), dict(hd='di', t0=0.4, tu=[0.2, 0.2], den=[3.8, 0.6], t1=1.5, chuky=0.5), dict(hd='roi', t0=1.5, tu=[3.9, 0.4, 0.6], huong=90, huong_roi=90, toc=2.5)], bieucam=[[0, dict(sad=0.5, happy=0.3)]])),
     hu=[dict(loai='bach-ho', vi=[-0.3, 0, -1.0], huong=40, vo=[0.3, 1.0, [-0.3, 0, -1.0], [0.3, 0, 0.2]])], may=[dict(t=0, vi=[-1.5, 1.6, 5.0], nhin=[1.8, 0.9, 0], fov=42)])
shot('s07', dai=1.6, **DN, nv=dict(vl=dict(ma=VL, hd=[dict(hd='roi', t0=-0.35, tu=[3.9, 0.4, 0.6], huong=90, huong_roi=90, toc=2.5)])), may=[dict(t=0, vi=[7.5, 0.5, 4], nhin=[5.0, 0.6, 0.6], fov=44)], hk=dict(loc='saturate(0.3)'), am=dict(sfx=[['gio-manh', 0, 0.4, 1.6]]))
S[-1]['dong_bang'] = 0.0  # khung đứng yên: cả shot dùng t cố định (xem shot.html)
shot('s08', dai=2.6, **DN, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 5: Hạt châu đá', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. xe đêm về làng ----------
XE = dict(boicanh='trong-xe', gio='dem')
BA_XE = dict(cha=dict(ma=CHA, hd=[ngoi([-0.45, 0.92, -0.85], 0, 'tau-nghi')], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.0, lua=0.0)]], nhin=[[0, 'nv:vl'], [1.4, [-0.3, 0.9, 0]]]),
             vl=dict(ma=VL, hd=[ngoi([0, 0.92, -0.85], 0, 'om-sach')], nhin=[[0, [0, 0.9, 1.5]]], bieucam_co=dict(sad=0.4)), me=dict(ma=ME, hd=[ngoi([0.45, 0.92, -0.85], 0, 'dui')], nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.5)))
shot('s09', dai=3.6, **XE, nv=BA_XE, may=[dict(t=0, vi=[0.05, 1.45, 0.9], nhin=[0, 1.25, -0.8], fov=42, lac=0.2)], am=dict(sfx=[['vo-ngua', 0, 0.25, 3.6], ['banh-xe', 0, 0.2, 3.6]], nhac='buon', nhac_to=0.3))
shot('s10', dai=4.6, **XE, nv=dict(cha={**BA_XE['cha'], 'nhin': [[0, [-0.2, 0.9, 0.6]]], 'bieucam_co': dict(sad=0.3)}, vl=BA_XE['vl']), may=[dict(t=0, vi=dict(nv='cha', bo='dau', goc=20, xa=0.8), nhin=dict(nv='cha', bo='dau', lech=[0, -0.1, 0]), fov=32, lac=0.2)],
     thoai=[dict(vai='cha', nv='cha', at=0.3, text='Thiết Trụ… có gì đâu. Ngày cha bị đuổi khỏi nhà, cha còn buồn hơn con bây giờ — rồi cũng qua đấy thôi. Nghe cha, về nhà đọc sách cho tốt, sang năm thi huyện.')], am=dict(sfx=[['vo-ngua', 0, 0.2, 5], ['banh-xe', 0, 0.2, 5]]))
shot('s11', dai=3.8, **XE, nv=dict(me={**BA_XE['me'], 'hd': [ngoi([0.45, 0.92, -0.85], -30, 'dui')], 'bieucam_co': dict(sad=0.8)}, vl=BA_XE['vl']), may=[dict(t=0, vi=dict(nv='me', bo='dau', goc=-20, xa=0.8), nhin=dict(nv='me', bo='dau', lech=[0, -0.1, 0]), fov=32, lac=0.2)],
     thoai=[dict(vai='me', nv='me', at=0.3, text='Thiết Trụ, đừng làm chuyện dại. Mẹ chỉ có mình con — con mà có mệnh hệ gì, mẹ cũng không muốn sống nữa. Con… phải cứng cỏi lên.')], am=dict(sfx=[['vo-ngua', 0, 0.2, 5]]))
shot('s12', dai=3.4, **XE, nv=dict(vl={**BA_XE['vl'], 'nhin': [[0, 'nv:cha'], [0.8, 'nv:me'], [1.6, [0, 0.9, 1.5]]], 'gat': [[1.5, 0.2]], 'bieucam_co': dict(neutral=1)}, cha=BA_XE['cha'], me=BA_XE['me']),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=0, xa=0.85), nhin=dict(nv='vl', bo='dau'), fov=30, lac=0.2)],
     thoai=[dict(vai='vl', nv='vl', at=0.6, text='Cha, mẹ yên tâm. Con không làm chuyện dại đâu. Con có dự định rồi. Cha mẹ đừng lo.')], am=dict(sfx=[['vo-ngua', 0, 0.2, 5]]))
shot('s13', dai=3.6, **XE, nv=dict(vl={**BA_XE['vl'], 'hd': [ngoi([0, 0.92, -0.85], 20, 'om-sach', p=dict(head=[0.15, 0, -0.35], neck=[0, 0, -0.2]))], 'bieucam': [[0, dict(blink=0.5)], [2.0, dict(blink=1)]]}, me=dict(ma=ME, hd=[dict(hd='om', vi=[0.42, -0.85], huong=-40, nv='vl', bo='dau', cao=0)]), cha=BA_XE['cha']),
     may=[dict(t=0, vi=[0.1, 1.4, 0.7], nhin=[0.2, 1.2, -0.8], fov=38, lac=0.2)], thoai=[dict(vai='me', nv='me', at=0.4, to=0.7, text='Thiết Trụ à… qua hết rồi… mình không nghĩ tới nữa.')], am=dict(sfx=[['vo-ngua', 0, 0.2, 5]]))
S[-1]['nv']['me']['hd'] = [ngoi([0.45, 0.92, -0.85], -40, 'dui', p=dict(handR=[-0.3, 1.05, 0.15], fingR='om', spine=[0.1, -0.2, -0.1]))]
shot('s14', dai=4.2, boicanh='bien-may', gio='chieu', nv=dict(vl=dict(ma=VL, tam=None, hd=[dict(hd='dung-kiem', duong=[[0, -8, 2, -10], [4.2, 8, 4, -14]], lech=60)], toi=1.5, bieucam_co=dict(happy=0.8)),
                                                          cha=dict(ma=CHA, theo_nv=dict(nv='vl', lech=[0.3, 0.05, -0.6]), hd=[ngoi([0, 0.42, 0], 0, 'dui')], bieucam_co=dict(happy=0.9)), me=dict(ma=ME, theo_nv=dict(nv='vl', lech=[-0.35, 0.05, -0.6]), hd=[ngoi([0, 0.42, 0], 0, 'dui')], bieucam_co=dict(happy=1.0))),
     hu=[dict(loai='phi-kiem', duong=[[0, -8, 1.95, -10], [4.2, 8, 3.95, -14]], mau='vang', nam=True, co=2.4)], may=[dict(t=0, vi=dict(nv='vl', bo='hong', goc=-20, xa=4.5, cao=0.3), nhin=dict(nv='vl', bo='nguc'), fov=40)],
     hk=dict(loc='sepia(0.25) brightness(1.1)', vignette=0.2, fade_vao=0.5, fade_ra=0.5), am=dict(sfx=[['huyen-ao', 0, 0.3, 4.2]], nhac='huyen', nhac_to=0.5))
S[-1]['nv']['vl'].pop('tam')
# ---------- C. nửa đêm để thư ----------
shot('s15', dai=3.4, boicanh='trong-nha', gio='dem', nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.95, -0.3], huong=0, cao=0.48), dict(hd='ngoi', t0=2.4, ghe=[-0.6, 0.5, -1.2], huong=90, tay='dui', tu_dung=0.01)], nhin=[[0, [-0.9, 2.8, -1.2]]], bieucam=[[0, dict(blink=0.3)], [0.6, dict(blink=0)], [1.8, dict(angry=0.3)]])),
     may=[dict(t=0, vi=[0.6, 1.2, -1.0], nhin=[-0.9, 0.7, -1.4], fov=40)], am=dict(nen=[['de', 0.12]], nhac='em', nhac_to=0.3))
shot('s16', dai=3.4, boicanh='nha-vuong', gio='dem', bc=dict(denBan=False), nv=dict(vl=dict(ma=VL, hd=[dung([1.6, -2.2], -100), dung([1.6, -2.2], -100, cui=0.8, t0=2.2)], nhin=[[0, [0, 1.3, -2.6]]], khong_chop=True, bieucam=[[0, dict(sad=0.6)]])),
     may=[dict(t=0, vi=[3.6, 1.4, 0.4], nhin=[0.8, 1.3, -2.5], fov=40)], am=dict(nen=[['de', 0.12]], nhac='buon', nhac_to=0.3))
shot('s17', dai=3.0, boicanh='trong-nha', gio='dem', hu=[dict(loai='ban', vi=[0.6, 0, -2.0], w=0.8, d=0.5, h=0.6), dict(loai='vat', ten='chen', vi=[0.55, 0.65, -2.0]), dict(loai='vat', ten='thu', vi=[0.62, 0.625, -1.95], rot=[0, 0.3, 0])],
     nv=dict(vl=dict(ma=VL, hd=[ngoi([0.6, 0.42, -1.45], 180, 'ban', p=dict(handR=[-0.05, 0.72, 0.35], fingR='cam'))], cam=[['but', 'rightHand']])),
     may=[dict(t=0, vi=[0.9, 1.05, -1.65], nhin=[0.6, 0.62, -2.0], fov=32)], am=dict(nen=[['de', 0.1]]))
shot('s18', dai=2.4, boicanh='trong-nha', gio='dem', nv=dict(vl=dict(ma=VL, hd=[dung([0.2, -0.9], 90, 'tay-nai')], cam=[['tay-nai', 'leftHand', dict(pos=[0.03, -0.12, -0.05])]], bieucam=[[0, dict(angry=0.3)]])),
     may=[dict(t=0, vi=[1.6, 1.3, 0.4], nhin=[0.2, 1.1, -0.9], fov=38)], am=dict(nen=[['de', 0.1]]))
shot('s19', dai=4.6, boicanh='nha-vuong', gio='dem', bc=dict(cuaCong=False), nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[8.4, 1.5], den=[10.6, 1.0], t0=0, t1=1.4, tay='tay-nai'), dict(hd='di', t0=1.4, tu=[10.6, 1.0], den=[10.6, -5.5], t1=4.6, tay='tay-nai')], cam=[['tay-nai', 'leftHand', dict(pos=[0.03, -0.12, -0.05])]])),
     may=[dict(t=0, vi=[15.5, 1.5, 2.5], nhin=[9.5, 1.0, -0.6], fov=42)], thoai=[dict(vai='vl', at=0.5, nghi=True, text='Đường cầu tiên, ta không bỏ. Hằng Nhạc Phái — ta nhất định phải thử lại! Dù vẫn không nhận, cũng phải dò ra môn phái tiên nhân khác ở đâu.')], am=dict(nen=[['de', 0.1]], nhac='dang', nhac_to=0.3))
shot('s20', dai=3.2, boicanh='duong-lang', gio='dem', nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[2, -2], den=[8, -9], t0=0, t1=3.2, tay='tay-nai')], cam=[['tay-nai', 'leftHand', dict(pos=[0.03, -0.12, -0.05])]])),
     may=[dict(t=0, vi=[0, 1.6, 4], nhin=[14, 2, -18], fov=42)], thoai=[dict(vai='dan', at=0.3, text='Ánh trăng trải đường, sao trời chỉ lối… kéo bóng cậu dài thật dài.')], am=dict(nen=[['de', 0.1]], nhac='dang', nhac_to=0.3))
# ---------- D. đường tìm lại ----------
shot('s21', dai=3.2, boicanh='rung', gio='sang', nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[-4, 0.5], den=[1.2, 0.2], t0=0, t1=2.2, tay='tay-nai'), dict(hd='dung', t0=2.2, vi=[1.2, 0.2], huong=90, tay='tay-nai')], nhin=[[2.2, [30, 20, -10]]], cam=[['tay-nai', 'leftHand', dict(pos=[0.03, -0.12, -0.05])]])),
     chu=[dict(text='Ba ngày sau', kieu='goc', tu=0.3, den=3.2)], may=[dict(t=0, vi=[-1, 1.2, 4.2], nhin=[-1, 0.9, 0], fov=40)], thoai=[dict(vai='vl', at=0.4, nghi=True, text='Hôm ấy bị kẹp bay qua… ta nhớ láng máng — cứ đi mãi về phía đông.')], am=dict(nen=[['chim', 0.1], ['gio', 0.08]], nhac='lang', nhac_to=0.3))
shot('s22', dai=3.0, boicanh='rung', gio='may-xam', bc=dict(suoi=True), nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[-3, 0.6], den=[2, 0.2], t0=0, t1=3.0, chuky=1.3, p=dict())], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]])),
     chu=[dict(text='Một tuần sau', kieu='goc', tu=0.3, den=3.0)], may=[dict(t=0, vi=[0, 1.5, 6], nhin=[0, 0.8, 0], fov=42)], am=dict(nen=[['gio', 0.1]]))
S[-1]['nv']['vl']['hd'][0]['tay'] = 'dang'
shot('s23', dai=4.4, **DN, nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[-3.8, 1.8], den=[-0.6, 0.6], t0=0, t1=2.0, chuky=1.2, tay='tay-nai'), dung([-0.6, 0.6], 75, 'tay-nai', t0=2.0), ngoi([0, 0.42, 0], 80, 'dui', t0=3.4, tu_dung=0.6)], nhin=[[0, [0, 0.5, 0]], [2.0, [80, 30, -40]]], bieucam=[[2.0, dict(happy=0.5, surprised=0.3)]], cam=[['tay-nai', 'leftHand', dict(pos=[0.03, -0.12, -0.05])]])),
     may=[dict(t=0, vi=[-4.5, 1.4, 4.5], nhin=[2, 1.5, -2], fov=44)], thoai=[dict(vai='dan', at=1.8, text='Cuối cùng… cậu đã thấy lại ngọn núi ấy.')], am=dict(nen=[['gio', 0.12]], nhac='dang', nhac_to=0.35))
# ---------- E. rơi xuống vực, hang phong nhãn ----------
VV = dict(boicanh='vach-vuc', gio='sang')
shot('s24', dai=3.0, **VV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='roi', tu=[0.5, 30, 1.5], huong=0, huong_roi=0, toc=0.0)], bieucam_co=dict(blink=1, sad=0.6), gio_toc=[0, 3, 0])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=0, xa=1.6, cao=-0.6), nhin=dict(nv='vl', bo='dau'), fov=36)], thoai=[dict(vai='vl', nv='vl', at=0.6, to=0.7, text='Cha… mẹ… Thiết Trụ bất hiếu. Vĩnh biệt.')], am=dict(sfx=[['gio-manh', 0, 0.6, 3.0]], nhac='buon', nhac_to=0.35))
shot('s25', dai=2.2, **VV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='roi', tu=[0.7, 14, 1.6], huong=0, huong_roi=0, toc=0.0)])), hu=[dict(loai='la-bay', n=30, tam=[0.7, 5, 1.5], r=2, toc=0.5, cao=8)],
     may=[dict(t=0, vi=[4, 8, 12], nhin=[0.5, 7, 0], fov=44)], am=dict(sfx=[['tach', 0.35, 0.6], ['tach', 0.8, 0.6], ['tach', 1.3, 0.6]]))
shot('s26', dai=2.6, **VV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='roi', tu=[0.6, 2.8, 1.6], huong=0, huong_roi=180, toc=1.6)], an=[[0, False], [0.9, True]])), hu=[dict(loai='hut', vi=[0, 0, -0.3], tu=0.0, den=2.6), dict(loai='la-bay', n=20, tam=[0, 0, 1], r=2, toc=-1, cao=2)],
     may=[dict(t=0, vi=[2.5, 1.0, 6], nhin=[0.2, 0.4, 0], fov=40)], hk=dict(rung=[[0.6, 0.2]]), am=dict(sfx=[['gio-manh', 0, 0.6, 2.6], ['cop', 0.9, 0.5]]))
HANG = dict(boicanh='hang', gio='sang')
shot('s27', dai=3.0, **HANG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='tu-the', vi=[1.55, -0.95], huong=130, p=dict(handL=[0.55, 1.5, 0.05], handR=[-0.55, 1.5, 0.05], fingL='palm', fingR='palm', spine=[-0.05, 0, 0])), dict(hd='ngoi-bet', t0=2.2, vi=[1.3, -0.7], huong=-60)], bieucam_co=dict(sad=0.6, blink=0.6), gio_toc=[[0, [2, 0, -1.5]], [2.2, [0, 0, 0]]])),
     may=[dict(t=0, vi=[-0.8, 1.3, 1.2], nhin=[1.4, 1.1, -0.9], fov=42)], hk=dict(rung=[[0, 0.05]]), am=dict(sfx=[['gio-manh', 0, 0.5, 2.2], ['cop', 2.3, 0.4]]))
VL_HANG = dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-1.3, 0.9], huong=30)], tay_sung=[[0, 1.6]], bieucam_co=dict(sad=0.6))
shot('s28', dai=3.6, **HANG, nv=dict(vl={**VL_HANG, 'hd': [dict(hd='ngoi-bet', vi=[1.3, -0.7], huong=-60)], 'nhin': [[0, [1.0, 0.5, -0.5]]]}), may=[dict(t=0, vi=[0.2, 1.0, 0.6], nhin=[1.2, 0.6, -0.6], fov=38)],
     thoai=[dict(vai='vl', at=0.4, nghi=True, text='Mình… chưa chết?'), dict(vai='vl', nghi=True, text='…không biết gãy xương chưa.')])
shot('s29', dai=3.6, **HANG, nv=dict(vl={**VL_HANG, 'hd': [dict(hd='ngoi-bet', vi=[-0.9, 0.6], huong=30)], 'nhin': [[0, [-2, 1, 0.3]], [1.2, [0, 0.2, 0]], [2.2, [3.05, 1.2, -1.5]]]}), may=[dict(t=0, vi=[-1.8, 1.8, 1.6], nhin=[0.6, 0.6, -0.4], fov=46)],
     thoai=[dict(vai='vl', at=2.0, nghi=True, text='Lực hút lúc nãy… là từ cái lỗ này. Xương ở đây — là chim thú bị hút vào đập chết.')])
shot('s30', dai=2.4, **HANG, hu=[dict(loai='hut', tu=0.6, den=2.4, xuong=True)], may=[dict(t=0, vi=[0.3, 0.5, 0.9], nhin=[0.8, 0.1, -0.4], fov=40)], am=dict(sfx=[['gio-manh', 0.5, 0.3, 1.9]]))
shot('s31', dai=2.0, **HANG, nv=dict(vl={**VL_HANG, 'hd': [dict(hd='ngoi-bet', vi=[-0.9, 0.6], huong=30), dict(hd='ngoi-bet', t0=0.8, vi=[-1.35, 0.95], huong=-30)], 'bieucam_co': dict(surprised=0.6)}), hu=[dict(loai='hut', tu=0.0, den=2.0, xuong=True)],
     may=[dict(t=0, vi=[0.2, 1.2, 1.6], nhin=[-1.1, 0.5, 0.7], fov=40)])
shot('s32', dai=3.6, **HANG, nv=dict(vl={**VL_HANG, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.95], huong=-30)], 'gio_toc': [3, 0, -2], 'bieucam_co': dict(surprised=0.5, sad=0.4)}), hu=[dict(loai='hut', tu=0.0, den=3.6, xuong=True), dict(loai='vat', ten='chim-chet', vi=[2.75, 1.15, -1.35])],
     may=[dict(t=0, vi=[-1.8, 1.5, 1.7], nhin=[0.6, 0.8, -0.5], fov=46)], hk=dict(rung=[[0, 0.03], [1.2, 0.03], [2.4, 0.03]]), am=dict(sfx=[['gio-manh', 0, 0.5, 3.6]]))
VL_GOC = dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.95], huong=-30)], tay_sung=[[0, 1.6]])
shot('s33', dai=3.6, **HANG, nv=dict(vl={**VL_GOC, 'bieucam': [[0, dict(surprised=0.5)], [1.0, dict(blink=1)]], 'nhin': [[0, [2.75, 1.1, -1.35]]]}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=10, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)],
     thoai=[dict(vai='dan', at=0.8, text='Cậu ngồi yên, nhẩm tính thời gian. Lực hút kéo dài một canh giờ… ngưng nửa canh giờ… rồi lại tới.')])
shot('s34', dai=3.8, **HANG, nv=dict(vl={**VL_GOC, 'hd': [dict(hd='bo', tu=[-1.2, 0.5, 0], den=[-1.9, 0.35, 0], t0=0, t1=1.4), dict(hd='quy', t0=1.4, vi=[-1.9, 0.35], huong=-90, quy=0.01, cat=True)], 'nhin': [[1.4, [-6, -10, 0.3]]], 'bieucam': [[2.0, dict(sad=0.5, happy=0.2)]]}),
     may=[dict(t=0, vi=[-0.4, 1.1, 1.3], nhin=[-2.2, 0.7, 0.3], fov=40)], thoai=[dict(vai='vl', at=1.6, nghi=True, text='Tay thế này… không leo nổi. Nhảy xuống — chắc chắn chết.'), dict(vai='vl', nghi=True, text='Lương khô… bỏ lại trên đỉnh núi rồi.')])
shot('s35', dai=3.4, boicanh='hang', gio='hoang-hon', nv=dict(vl={**VL_GOC, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.95], huong=-30, p=dict())], 'bieucam_co': dict(sad=0.7, blink=0.4)}), chu=[dict(text='Một ngày sau', kieu='goc', tu=0.3, den=3.4)],
     may=[dict(t=0, vi=[0.0, 1.0, 1.9], nhin=[-1.3, 0.6, 0.9], fov=38)], thoai=[dict(vai='vl', nv='vl', at=0.8, to=0.7, text='Kẹt ở đây là chết… mà nhảy xuống càng không có đường sống. Haizz…')], am=dict(nhac='buon', nhac_to=0.3))
shot('s36', dai=4.2, boicanh='hang', gio='hoang-hon', nv=dict(vl={**VL_GOC, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.95], huong=-30), dict(hd='bo', t0=1.0, tu=[-1.2, 0.8, 0], den=[-0.6, 0.6, 0], t1=1.8), dict(hd='quy', t0=1.8, vi=[-0.6, 0.6], huong=60, quy=0.2, p=dict())], 'bieucam': [[2.2, dict(sad=0.6, blink=1)]]}),
     hu=[dict(loai='vat', ten='chim-chet', vi=[-0.3, 0.02, 0.75])], may=[dict(t=0, vi=[0.6, 1.1, 1.8], nhin=[-0.7, 0.5, 0.7], fov=40)])
shot('s37', dai=3.4, boicanh='hang', gio='hoang-hon', nv=dict(vl={**VL_GOC, 'nhin': [[0, [0, 1.5, 0]], [2.6, [-0.3, 0, 0.75]]], 'khong_chop': True, 'bieucam_co': dict(sad=0.4)}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=0, xa=0.85), nhin=dict(nv='vl', bo='dau'), fov=30)])
shot('s38', dai=2.6, boicanh='hang', gio='hoang-hon', hu=[dict(loai='vat', ten='chim-chet', vi=[-0.3, 0.02, 0.75]), dict(loai='vat', ten='hat-chau-do', vi=[-0.26, 0.06, 0.8])], may=[dict(t=0, vi=[-0.1, 0.4, 1.05], nhin=[-0.28, 0.06, 0.78], fov=28)])
shot('s39', dai=4.4, boicanh='hang', gio='hoang-hon', nv=dict(vl={**VL_GOC, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.95], huong=-30, p=dict(handL=[0.0, 1.25, 0.3], fingL='cam', elbowL=[0.5, -0.5, 0]))], 'nhin': [[0, 'nv:vl:tayT']], 'bieucam_co': dict(surprised=0.6)}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=0.8, cao=-0.05), nhin=dict(nv='vl', bo='dau', lech=[0, -0.08, 0]), fov=32)],
     thoai=[dict(vai='vl', at=0.3, nghi=True, text='Trong bụng chim… sao lại có hạt châu? Sơn Hải Kinh ở chỗ thầy đồ có chép: thú sống lâu năm trong người sẽ kết nội đan — người ăn vào sức mạnh vô cùng, sống lâu, cụt tay cụt chân cũng mọc lại…')])
S[-1]['nv']['vl']['cam'] = [['hat-chau-do', 'leftHand', dict(pos=[0.04, 0.02, 0.05])]]
shot('s40', dai=3.6, boicanh='hang', gio='hoang-hon', nv=dict(vl={**VL_GOC, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.95], huong=-30, p=dict(handL=[0.0, 1.0, 0.35], fingL='cam', elbowL=[0.5, -0.5, 0]))], 'cam': [['hat-chau-do', 'leftHand', dict(den=1.6, pos=[0.04, 0.02, 0.05])], ['hat-chau', 'leftHand', dict(tu=1.6, pos=[0.04, 0.02, 0.05])]]}),
     may=[dict(t=0, vi=dict(nv='vl', bo='tayT', goc=0, xa=0.35, cao=0.08), nhin=dict(nv='vl', bo='tayT'), fov=30)])
shot('s41', dai=3.6, boicanh='hang', gio='hoang-hon', nv=dict(vl={**VL_GOC, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.95], huong=-30, p=dict(handL=[0.0, 1.35, 0.15], fingL='cam')), dict(hd='ngoi-bet', t0=1.6, vi=[-1.35, 0.95], huong=-30)], 'cam': [['hat-chau', 'leftHand', dict(den=2.2, pos=[0.04, 0.02, 0.05])]], 'bieucam': [[0.3, dict(angry=0.5)], [1.0, dict(happy=0.4, sad=0.4)]]}),
     hu=[dict(loai='vat', ten='hat-chau', vi=[-1.05, 0.05, 1.15])], may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=15, xa=0.9), nhin=dict(nv='vl', bo='dau', lech=[0, -0.1, 0]), fov=32)],
     thoai=[dict(vai='vl', nv='vl', at=1.2, text='Thiết Trụ à, mày mơ hão quá rồi. Trên đời làm gì có chuyện trùng hợp thế — con chim rơi chết trước mặt lại có nội đan.')])
HAT = dict(loai='vat', ten='hat-chau', vi=[-1.05, 0.05, 1.15])
shot('s42', dai=3.6, boicanh='hang', gio='dem', bc=dict(dem=True), nv=dict(vl={**VL_GOC, 'hd': [dict(hd='ngoi', ghe=[-1.35, 0.12, 0.95], huong=-30, tay='om-sach', p=dict(spine=[0.45, 0, 0]))], 'bieucam_co': dict(sad=0.7, blink=0.7)}), hu=[HAT], may=[dict(t=0, vi=[0.6, 1.3, 1.8], nhin=[-1.0, 0.4, 0.9], fov=42)],
     thoai=[dict(vai='dan', at=0.5, text='Đã vào thu. Núi đêm lạnh buốt.')], am=dict(nen=[['gio', 0.12]]))
shot('s43', dai=4.6, boicanh='hang', gio='sang', bc=dict(nang=-1.05), hu=[HAT, dict(loai='suong', vi=[-1.05, 0.06, 1.15], tu=1.2, lan=True), dict(loai='vat', ten='chim-chet', vi=[-0.3, 0.02, 0.75])],
     may=[dict(t=0, vi=[-0.75, 0.22, 1.45], nhin=[-1.05, 0.06, 1.15], fov=26)], hk=dict(fade_vao=0.6), am=dict(sfx=[['chuong-cao', 1.2, 0.2, 2.5]], nhac='huyen', nhac_to=0.35))
VL_SANG = dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20)], tay_sung=[[0, 1.7]])
shot('s44', dai=4.2, boicanh='hang', gio='sang', bc=dict(nang=-1.05), nv=dict(vl={**VL_SANG, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20), dict(hd='tu-the', t0=1.4, vi=[-1.35, 0.6], huong=20, tay=None, p=dict(handL=[0.02, 1.38, 0.2], fingL='cam', drop=0.62))], 'bieucam': [[0, dict(sad=0.5)], [2.4, dict(surprised=0.7, happy=0.3)]]}), hu=[HAT, dict(loai='suong', vi=[-1.05, 0.06, 1.15], tu=0)],
     may=[dict(t=0, vi=[0.2, 1.0, 1.9], nhin=[-1.2, 0.5, 0.8], fov=40)], thoai=[dict(vai='vl', at=2.5, nghi=True, text='Ngọt thế… sao người ấm thế này?')])
S[-1]['nv']['vl']['hd'][1] = dict(hd='ngoi-bet', t0=1.4, vi=[-1.35, 0.6], huong=20, p=dict(handL=[0.0, 1.32, 0.22], fingL='cam'))
shot('s45', dai=3.2, boicanh='hang', gio='sang', bc=dict(nang=-1.05), nv=dict(vl={**VL_SANG, 'tay_sung': [[0, 1.7], [1.2, 1.6], [2.2, 1.5]], 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20, p=dict(handR=[-0.15, 0.6, 0.3], fingR='relax'))]}),
     may=[dict(t=0, vi=dict(nv='vl', bo='tayP', goc=30, xa=0.45, cao=0.1), nhin=dict(nv='vl', bo='tayP'), fov=30)])
shot('s46', dai=4.4, boicanh='hang', gio='sang', bc=dict(nang=-1.05), nv=dict(vl={**VL_SANG, 'tay_sung': [[0, 1.45]], 'hd': [dict(hd='quy', vi=[-0.9, 0.7], huong=90, quy=0.01, cat=True), dict(hd='quy', t0=2.2, vi=[-1.25, 1.0], huong=180, quy=0.01, cat=True)], 'nhin': [[0, [0, 0, 0.4]], [2.2, [-1.05, 0.06, 1.15]]], 'bieucam': [[2.4, dict(surprised=0.8)]]}), hu=[HAT, dict(loai='suong', vi=[-1.05, 0.06, 1.15], tu=0)],
     may=[dict(t=0, vi=[0.4, 1.1, 1.6], nhin=[-1.0, 0.4, 0.9], fov=40)], thoai=[dict(vai='vl', at=2.6, nghi=True, text='Là… từ hạt châu này?')])
shot('s47', dai=3.6, boicanh='hang', gio='sang', bc=dict(nang=-1.05), nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20, p=dict(handR=[-0.2, 0.7, 0.35], fingR='relax')), dict(hd='ngoi-bet', t0=2.8, vi=[-1.35, 0.6], huong=20, p=dict(handR=[-0.35, 1.1, 0.35], fingR='fist'))], tay_sung=[[0, 1.4], [0.5, 1.3], [1.0, 1.2], [1.5, 1.1], [2.0, 1.0]], nhin=[[0, 'nv:vl:tayP']], khong_chop=True, bieucam=[[2.8, dict(surprised=0.5, happy=0.5)]])),
     may=[dict(t=0, vi=[-0.5, 1.1, 1.6], nhin=[-1.3, 0.75, 0.7], fov=38)])
shot('s48', dai=4.6, boicanh='hang', gio='sang', bc=dict(nang=-1.05), nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20, p=dict(handL=[0.02, 1.3, 0.3], fingL='cam', elbowL=[0.5, -0.5, 0]))], cam=[['hat-chau', 'leftHand', dict(pos=[0.04, 0.02, 0.05])]], nhin=[[0, 'nv:vl:tayT']], bieucam_co=dict(happy=0.9))),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=15, xa=0.85), nhin=dict(nv='vl', bo='dau', lech=[0, -0.06, 0]), fov=32), dict(t=1.6, vi=dict(nv='vl', bo='dau', goc=15, xa=0.85), nhin=dict(nv='vl', bo='dau', lech=[0, -0.06, 0]), fov=32, den=dict(fov=29.4))],
     thoai=[dict(vai='vl', nv='vl', at=1.6, text='Hạt châu này… nhất định là bảo bối!')], hk=dict(fade_ra=0.6), am=dict(nhac='ket', nhac_to=0.5))
shot('s49', dai=3.0, boicanh='hang', gio='sang', may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='Tập sau: Nhập môn', kieu='giua', tu=0.3, den=3.0)], am=dict(sfx=[['chuong', 0.2, 0.3, 2.5]], nhac='im'))

# Vương Lâm theo đoạn: áo rách (máu) / áo ký danh xám — bản biến thể của Mac
BIEN = {'vuong-lam-15t-rach': ['s24', 's25', 's26', 's27', 's28', 's29', 's30', 's31', 's32', 's33', 's34', 's35', 's36', 's37', 's38', 's39', 's40', 's41', 's42', 's43', 's44', 's45', 's46', 's47', 's48', 's06', 's07']}
for s in S:
    for bien, ds in BIEN.items():
        if s['ma'] in ds:
            for d in (s.get('nv') or {}).values():
                if d.get('ma') == VL: d['ma'] = bien
import sys; sys.path.insert(0, D); from _them import them; them(S)  # bản dài 5–6 phút
from _sua import sua_tap; sua_tap(S); from _loi import sua_loi; sua_loi(S)  # lỗi Mac báo sau render  # rà soát: dễ hiểu + hành động
from _mac import mac; mac(S)  # Mac sửa sau khi tự xem
for s in S:
    json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-05', tieu_de='Tiên Nghịch — Tập 5: Hạt châu đá', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
