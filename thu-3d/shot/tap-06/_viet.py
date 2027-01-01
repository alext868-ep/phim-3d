# Sinh shot Tập 6 "Nhập môn" (Chương 9–10) theo kich-ban/tap-06.md. Chạy: python shot/tap-06/_viet.py
# 'vach-vuc': miệng hang (0,0,-0.3); dây buộc từ miệng hang thả xuống; cành chìa ngang ở (1.2,-9,·). 'day-vuc': khoảng trống giữa (0,0.5).
# 'hnp-khu': Tạp Vụ Xứ (-6,-4.2) cửa hướng nam; dãy chum x -8.2..-1.5 z -1.7; lối đá dọc x (bắc = PHẢI); dãy nhà ký danh x 6..20 z -4.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
VL, CHA, ME, CT, TSH = 'vuong-lam-15t', 'cha', 'me', 'chu-tu', 'truong-su-huynh'
MA, ML, CB, LY, HTL, HYD, TH, KD = 'ma-truong-lao', 'trung-nien-mat-lanh', 'cam-bao-lao', 'ly-truong-lao', 'hoang-thu-lang', 'hoang-y-de-tu', 'truong-ho', 'ky-danh-de-tu'
VV = dict(boicanh='vach-vuc', gio='chieu', bc=dict(canh=[[1.2, -9, 2.2], [-1.4, -17, 2.0], [0.8, -21, 2.4], [-0.6, -24, 2.0]]))
DAY1 = dict(loai='day-treo', a=[0.1, 0.0, 0.35], b=[0.2, -8.2, 0.55])
# ---------- móc câu ----------
shot('s01', dai=3.0, **VV, hu=[DAY1], nv=dict(vl=dict(ma=VL, hd=[dict(hd='tut-day', tu=[0.2, -2.6, 0.75], den=[0.2, -4.2, 0.75], t0=0, t1=2.2, huong=180), dict(hd='roi', t0=2.2, tu=[0.2, -4.2, 0.75], huong=180, huong_roi=0, toc=0.2)], bieucam_co=dict(angry=0.4))),
     may=[dict(t=0, vi=[3.5, -1.5, 7], nhin=[0.2, -2.5, 0], fov=44)], am=dict(nen=[['gio', 0.15]], nhac='cang', nhac_to=0.35))
shot('s02', dai=1.8, **VV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='roi', tu=[0.5, -6.6, 1.2], huong=180, huong_roi=20, toc=0.6), dict(hd='treo', t0=0.9, vi=[1.2, -9.0, 1.9], huong=180)])), hk=dict(rung=[[0.9, 0.15]]),
     may=[dict(t=0, vi=[3, -7.5, 6], nhin=[1.0, -8.6, 1.2], fov=40)], am=dict(sfx=[['vut', 0.0, 0.4, 0.8], ['cop', 0.9, 0.3]]))
VL_TREO = dict(ma=VL, hd=[dict(hd='treo', vi=[1.2, -9.0, 1.9], huong=180)], bieucam_co=dict(sad=0.4, angry=0.4))
shot('s03', dai=2.6, **VV, nv=dict(vl={**VL_TREO, 'nhin': [[0, [1, -9.5, 1.9]], [1.0, [1, -40, 6]]]}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=30, xa=0.9), nhin=dict(nv='vl', bo='dau'), fov=32)], thoai=[dict(vai='dan', at=0.6, text='Còn khoảng hai mươi trượng.')])
shot('s04', dai=2.6, **VV, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 6: Nhập môn', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- hồi tưởng trong hang ----------
HANG = dict(boicanh='hang', gio='sang')
VL_H = dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20)])
shot('s05', dai=3.6, **HANG, nv=dict(vl={**VL_H, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20, p=dict(handR=[-0.3, 1.2, 0.35], fingR='fist')), dict(hd='ngoi-bet', t0=1.6, vi=[-1.35, 0.6], huong=20, p=dict(handR=[-0.45, 1.05, 0.2], fingR='palm'))], 'bieucam_co': dict(happy=0.3)}),
     hu=[dict(loai='vat', ten='chim-chet', vi=[-0.5, 0.02, 0.9]), dict(loai='vat', ten='chim-chet', vi=[-0.3, 0.02, 0.5], rot=[0, 1, 0])], chu=[dict(text='Mấy ngày trước', kieu='goc', tu=0.3, den=3.6)],
     may=[dict(t=0, vi=[0.2, 1.1, 1.9], nhin=[-1.2, 0.6, 0.6], fov=40)], thoai=[dict(vai='dan', at=0.3, text='Mấy ngày liền, cậu ăn chim bị hút chết, lấy sương trên hạt châu xoa tay. Tay lành hẳn.')], am=dict(nhac='huyen', nhac_to=0.3))
shot('s06', dai=2.6, **HANG, hu=[dict(loai='vat', ten='hat-chau', vi=[-1.0, 0.1, 1.0]), dict(loai='suong', vi=[-1.0, 0.1, 1.0], tu=0), dict(loai='vat', ten='bat', vi=[-0.9, 0.03, 1.05], co=0.6)], may=[dict(t=0, vi=[-0.75, 0.3, 1.3], nhin=[-0.95, 0.06, 1.02], fov=28)])
shot('s07', dai=3.2, **HANG, nv=dict(vl={**VL_H, 'hd': [dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20, p=dict(handL=[0.05, 1.2, 0.25], handR=[-0.05, 1.2, 0.25], fingL='cam', fingR='cam'))], 'nhin': [[0, 'nv:vl:tayT']]}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=0.95), nhin=dict(nv='vl', bo='nguc'), fov=32)])
shot('s08', dai=3.6, **HANG, nv=dict(vl={**VL_H, 'hd': [dict(hd='quy', vi=[-1.6, 0.4], huong=-90, quy=0.01, cat=True, p=dict())], 'bieucam_co': dict(angry=0.5)}), may=[dict(t=0, vi=[-0.4, 1.1, 1.6], nhin=[-1.8, 0.6, 0.3], fov=40)], am=dict(sfx=[['vut-nhanh', 0.6, 0.3, 0.4], ['vut-nhanh', 1.3, 0.3, 0.4], ['vut-nhanh', 2.0, 0.3, 0.4]]))
shot('s09', dai=2.6, **HANG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[-1.9, 0.35], huong=-90, quy=0.01, cat=True), dung([-2.0, 0.35], 90, 'cam', t0=1.4)], nhin=[[0, [-6, -8, 0.3]]])), may=[dict(t=0, vi=[0.4, 1.2, 1.2], nhin=[-2.0, 0.8, 0.3], fov=40)])
# ---------- tụt tiếp, tiếp đất ----------
shot('s10', dai=3.6, **VV, nv=dict(vl={**VL_TREO, 'hd': [dict(hd='treo', vi=[1.2, -9.0, 1.9], huong=180, tay_kia=True)]}), may=[dict(t=0, vi=[2.6, -9.3, 4.2], nhin=[1.2, -9.6, 1.8], fov=36)], am=dict(sfx=[['vut-nhanh', 1.0, 0.2, 0.4]]))
DAY2 = dict(loai='day-treo', a=[1.2, -9.0, 1.9], b=[0.6, -26, 1.2])
shot('s11', dai=3.0, **VV, hu=[DAY2], nv=dict(vl=dict(ma=VL, hd=[dict(hd='tut-day', tu=[1.0, -11.5, 1.6], den=[0.7, -19, 1.25], t0=0, t1=3.0, huong=180)])), may=[dict(t=0, vi=[5, -12, 10], nhin=[0.8, -14, 0.5], fov=44)])
shot('s12', dai=2.4, **VV, hu=[DAY2], nv=dict(vl=dict(ma=VL, hd=[dict(hd='tut-day', tu=[0.65, -26.5, 1.2], den=[0.65, -27.9, 1.2], t0=0, t1=1.4, huong=180), dict(hd='roi', t0=1.6, tu=[0.65, -27.9, 1.2], huong=180, huong_roi=0, toc=0.3)], nhin=[[0, [0.5, -40, 3]]], bieucam=[[1.2, dict(angry=0.6)]])),
     may=[dict(t=0, vi=[2.8, -27.5, 4], nhin=[0.7, -28.5, 1.2], fov=38)])
shot('s13', dai=2.2, **VV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='roi', tu=[0.6, -31, 1.4], huong=180, huong_roi=0, toc=0.1)])), hu=[dict(loai='la-bay', n=30, tam=[0.6, -36, 1.5], r=2, toc=0.6, cao=6)], may=[dict(t=0, vi=[5, -35, 10], nhin=[0.5, -34, 0], fov=44)], am=dict(sfx=[['tach', 0.4, 0.6], ['tach', 0.9, 0.6], ['tach', 1.5, 0.6]]))
DV = dict(boicanh='day-vuc', gio='chieu')
shot('s14', dai=2.4, **DV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='roi', tu=[0, 2.5, 0.0], huong=0, huong_roi=0, toc=0.3), dict(hd='lan', t0=0.55, vi=[0, 0.1], huong=0, lan=0.9)])), hk=dict(rung=[[0.55, 0.25]]),
     may=[dict(t=0, vi=[2.6, 0.5, 3.0], nhin=[0, 0.5, 0.8], fov=42)], am=dict(sfx=[['cop', 0.55, 0.5], ['cop', 0.9, 0.3]]))
VL_DV = dict(ma=VL, hd=[dict(hd='nam', vi=[0, 1.7], huong=0, cao=0, nghieng=True)], bieucam_co=dict(sad=0.7, blink=0.5))
shot('s15', dai=2.6, **DV, nv=dict(vl=VL_DV), hu=[dict(loai='vet-mau', a=[0, 0], b=[0.3, 0], n=3, z=1.6)], may=[dict(t=0, vi=[1.4, 0.7, 2.6], nhin=[0, 0.2, 1.4], fov=38)])
shot('s16', dai=3.0, **DV, nv=dict(vl={**VL_DV, 'hd': [dict(hd='nam', vi=[0, 1.7], huong=0, cao=0, nghieng=True, p=dict())], 'bieucam': [[0.8, dict(blink=0.8, aa=0.3)]]}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=60, xa=0.7), nhin=dict(nv='vl', bo='dau'), fov=30)])
shot('s17', dai=3.2, **DV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[0.2, 1.5], huong=0, p=dict(handL=[0.1, 0.5, 0.35], handR=[-0.05, 0.5, 0.38], fingL='fist', fingR='fist'))], bieucam_co=dict(sad=0.6))), hu=[dict(loai='suong', vi=[0.18, 0.35, 1.85], tu=0.8, lan=True)],
     may=[dict(t=0, vi=[0.8, 0.9, 2.6], nhin=[0.15, 0.35, 1.8], fov=32)])
shot('s18', dai=3.4, **DV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[0.2, 1.8], huong=0, cao=0)], nhin=[[0, [0, 20, 1]]], bieucam_co=dict(sad=0.5))), may=[dict(t=0, vi=[3.5, 2.5, 6], nhin=[0.2, 0.3, 1.2], fov=40)],
     thoai=[dict(vai='vl', at=0.5, nghi=True, text='Trời ơi… đừng có thú dữ nào tới… trước khi mình khoẻ lại.')], am=dict(nen=[['gio', 0.12]], nhac='buon', nhac_to=0.3))
shot('s19', dai=3.0, **DV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[0.2, 1.8], huong=0, cao=0, p=dict(head=[-0.2, 0, 0.1]))], bieucam=[[0.8, dict(surprised=0.8)]])), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-30, xa=0.9, cao=0.2), nhin=dict(nv='vl', bo='dau'), fov=32)],
     thoai=[dict(vai='cha', at=0.2, vong=True, text='Thiết Trụ — con ở đâu?!')])
shot('s20', dai=2.6, **DV, nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[0.2, 1.5], huong=0)], nhin=[[0, [5, 20, -3]]], bieucam_co=dict(angry=0.3))), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-20, xa=0.9), nhin=dict(nv='vl', bo='dau'), fov=32)],
     thoai=[dict(vai='vl', nv='vl', at=0.3, text='Cha! Con ở đây——!')], am=dict(nhac='dang', nhac_to=0.35))
shot('s21', dai=3.0, **DV, hu=[dict(loai='truong-hong', a=[60, 40, -20], b=[0.8, 0.5, 0.6], tu=0.2, den=2.9, co=0.7)], may=[dict(t=0, vi=[-2, 1.2, 8], nhin=[10, 14, -5], fov=50)], am=dict(sfx=[['vut', 0.2, 0.6, 2.6]]))
TSH_DV = dict(ma=TSH, hd=[dung([1.4, 0.2], -120, 'sau')], bieucam=[[0.6, dict(angry=0.3)]])
shot('s22', dai=3.0, **DV, hu=[dict(loai='kiem-quang', a=[20, 30, -10], b=[1.1, 0, 0.3], tu=-1, den=-0.01)], nv=dict(tsh={**TSH_DV, 'nhin': [[0, 'nv:vl']]}, cha=dict(ma=CHA, hd=[dung([0.7, 0.3], -140, 'buong', p=dict(spine=[0.3, 0, 0.1])), dung([0.7, 0.3], -160, t0=1.2)], nhin=[[0, 'nv:vl']]), vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[0.2, 1.5], huong=-10)])),
     may=[dict(t=0, vi=[-1.6, 1.2, 4.6], nhin=[0.6, 0.9, 0.9], fov=42)], hk=dict(rung=[[0, 0.15]]))
VL_CHA = dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[0.2, 1.5], huong=-10)], bieucam_co=dict(sad=0.4))
CHA_OM = dict(ma=CHA, hd=[dict(hd='di', tu=[0.7, 0.3], den=[0.25, 1.05], t0=0, t1=0.6, chuky=0.6), dict(hd='om', t0=0.6, vi=[0.25, 1.05], huong=10, nv='vl', quy=True)], bieucam_co=dict(sad=1.0, aa=0.3))
shot('s23', dai=4.4, **DV, nv=dict(vl=VL_CHA, cha=CHA_OM, tsh=TSH_DV), may=[dict(t=0, vi=[1.4, 1.0, 3.2], nhin=[0.2, 0.6, 1.3], fov=38)], am=dict(nhac='buon', nhac_to=0.4),
     thoai=[dict(vai='cha', nv='cha', at=0.7, text='Thiết Trụ ơi… con làm cái gì thế này! Sao con nghĩ quẩn thế hả con! Con có nghĩ… con mà chết, cha mẹ sống làm sao!')])
CHA_OM2 = dict(ma=CHA, hd=[dict(hd='om', vi=[0.25, 1.05], huong=10, nv='vl', quy=True)], bieucam_co=dict(sad=0.9))
shot('s24', dai=3.0, **DV, nv=dict(vl={**VL_CHA, 'bieucam': [[0, dict(surprised=0.5)], [1.4, dict(sad=0.4, happy=0.3)]]}, cha=CHA_OM2), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-10, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)])
shot('s25', dai=3.6, boicanh='vach-vuc', gio='chieu', hu=[dict(loai='truong-hong', a=[0.5, -40, 3], b=[0.2, 0, 0.6], tu=0.3, den=1.4, co=0.5), dict(loai='truong-hong', a=[0.2, 0, 0.6], b=[0.5, -40, 3], tu=2.2, den=3.2, co=0.5), dict(loai='hut', vi=[0, 0, -0.3], tu=1.4, den=2.2)],
     may=[dict(t=0, vi=[4, -8, 14], nhin=[0.3, -10, 0], fov=48)], hk=dict(tan_anh=[[0.3, 1.4]]), am=dict(sfx=[['vut', 0.3, 0.4, 1.0], ['vut', 2.2, 0.4, 1.0]]))
shot('s26', dai=4.4, **DV, nv=dict(tsh=dict(ma=TSH, hd=[dung([1.0, 2.2], -140, 'sau')], nhin=[[0, 'nv:cha']]), cha={**CHA_OM2, 'nhin': [[0, 'nv:tsh']], 'gat': [[3.0, 0.2], [3.5, 0.2]]}, vl={**VL_CHA, 'hd': [dict(hd='ngoi-bet', vi=[0.2, 1.5], huong=-10, p=dict(handR=[-0.05, 1.18, 0.12], fingR='om'))], 'nhin': [[0, 'nv:tsh'], [2.5, [0.2, 0, 2]]]}),
     may=[dict(t=0, vi=[2.4, 1.3, 3.8], nhin=[0.6, 0.9, 1.5], fov=40)], thoai=[dict(vai='tsh', nv='tsh', at=0.3, text='Con ông định tự sát, bị phong nhãn tự nhiên trên vách hút vào nên mới không chết. Giờ đã tìm thấy người — về môn phái, việc này do trưởng lão định đoạt.')])
AN = [[0, False], [0.6, True]]
shot('s27', dai=2.2, **DV, nv=dict(tsh={**TSH_DV, 'an': AN}, cha={**CHA_OM2, 'an': AN}, vl={**VL_CHA, 'an': AN}), hu=[dict(loai='cuon-gio', tam=[0.5, 0, 1.2], tu=0, den=0.7), dict(loai='truong-hong', a=[0.5, 1, 1.2], b=[40, 40, -30], tu=0.55, den=1.5, co=0.6)],
     may=[dict(t=0, vi=[-2, 1.5, 6], nhin=[2, 3, 0], fov=46)], hk=dict(rung=[[0.55, 0.15]]), am=dict(sfx=[['vut', 0.5, 0.6, 1.0]]))
shot('s28', dai=3.6, boicanh='bac-da', gio='chieu', hu=[dict(loai='truong-hong', a=[-2, 1.2, 0], b=[46, 19, 0], tu=0.2, den=3.0, co=0.5)], may=[dict(t=0, vi=[-3, 0.8, 3.5], nhin=[20, 9, 0], fov=44)],
     thoai=[dict(vai='dan', at=0.4, text='Bậc đá cậu bò suốt ba ngày… người tu tiên lên chỉ trong chớp mắt.')], am=dict(sfx=[['vut', 0.2, 0.4, 2.8]], nhac='huyen', nhac_to=0.35))
DINH = dict(boicanh='bac-da', gio='chieu')
shot('s29', dai=3.4, **DINH, nv=dict(dt=dict(ma='de-tu-hnp', hd=[dung([51, 1.0], -90, 'sau', cao=17.6)], nhin=[[0, 'nv:tsh']], bieucam_co=dict(angry=0.4)), tsh=dict(ma=TSH, hd=[dung([50.2, 0.9], 80, 'sau', cao=17.6)], nhin=[[0, 'nv:dt']]), cha=dict(ma=CHA, hd=[dung([48.4, 1.6], 80, cao=17.6)]), vl=dict(ma=VL, hd=[dung([47.8, 1.2], 80, cao=17.6)], nhin=[[0, 'nv:dt'], [1.8, [40, 16, 0]]])),
     may=[dict(t=0, vi=[48.5, 19.0, 5.5], nhin=[49.6, 18.8, 1.0], fov=40)], thoai=[dict(vai='tam', nv='dt', at=1.2, text='Đã tìm về thì đưa tới khách phòng gặp mẹ nó.')])
KP = dict(boicanh='trong-nha', gio='chieu', bc=dict(cuaSang='#f0d890', den=False), hu=[dict(loai='ban', vi=[1.2, 0, -1.6], w=0.8, d=0.6, h=0.6), dict(loai='anh-sang', vi=[1.8, 2.0, -0.8], mau=0xffd080, manh=4)])
shot('s30', dai=3.4, **KP, nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[0.4, 2.2], den=[0.2, 0.6], t0=0, t1=1.2), dung([0.2, 0.6], 180, t0=1.2)], bieucam_co=dict(sad=0.3)), cha=dict(ma=CHA, hd=[dict(hd='di', tu=[0.9, 2.4], den=[0.8, 1.0], t0=0, t1=1.2), dung([0.8, 1.0], 180, t0=1.2)]),
                                 me=dict(ma=ME, hd=[ngoi([1.2, 0.42, -1.0], 180, 'dui', dung_day=0.2), dict(hd='om', t0=1.3, vi=[0.22, 0.05], huong=0, nv='vl')], bieucam_co=dict(sad=0.9))),
     may=[dict(t=0, vi=[-1.6, 1.4, -1.2], nhin=[0.5, 1.1, 0.5], fov=40)], thoai=[dict(vai='me', nv='me', at=1.5, text='Cái thằng này… con làm mẹ sợ chết đi được… sao con dại thế…')], am=dict(nhac='em', nhac_to=0.3))
BA_KP = dict(vl=dict(ma=VL, hd=[ngoi([-0.55, 0.48, -0.6], 90, 'dui')], nhin=[[0, 'nv:cha']]), me=dict(ma=ME, hd=[ngoi([-0.55, 0.48, -1.3], 90, 'dui')], nhin=[[0, 'nv:vl']]), cha=dict(ma=CHA, hd=[ngoi([0.6, 0.42, -0.9], -90, 'dui')], nhin=[[0, 'nv:vl']]))
shot('s31', dai=5.0, **KP, nv=BA_KP, may=[dict(t=0, vi=[0.2, 1.3, 1.4], nhin=[0.0, 0.9, -0.9], fov=42)],
     thoai=[dict(vai='cha', nv='cha', at=0.3, text='Con bỏ nhà đi, cha mẹ quay lại đại trạch tìm chú Tư. Ba người tới gặp bác Cả. Chú Tư cứng rắn quá, bác Cả đành phải gọi cả họ cùng ký đơn lên Hằng Nhạc Phái xin giúp tìm con.')])
shot('s32', dai=4.0, **KP, nv=dict(vl={**BA_KP['vl'], 'bieucam': [[1.6, dict(angry=0.3)]]}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=0.9), nhin=dict(nv='vl', bo='dau'), fov=30)],
     thoai=[dict(vai='dan', at=0.3, text='Hằng Nhạc vốn không thèm để ý. Nhưng nếu đứa trẻ chết gần sơn môn vì bị loại — tin đồn lan ra, sau này còn cha mẹ nào dám gửi con tới thi?')])
shot('s33', dai=3.6, **{k: v for k, v in KP.items() if k != 'hu'}, nv=dict(vl=BA_KP['vl'], me=dict(ma=ME, hd=[ngoi([-0.55, 0.48, -1.3], 90, 'dui', p=dict(handR=[-0.1, 1.2, 0.35], fingR='cam'))], cam=[['bat-thuoc', 'leftHand']], nhin=[[0, 'nv:vl']])),
     hu=KP['hu'] + [dict(loai='khoi', vi=[-0.42, 1.2, -1.0], cao=0.5, n=10, co=0.08, a=0.3)], may=[dict(t=0, vi=[0.9, 1.2, -0.4], nhin=[-0.5, 1.0, -0.9], fov=38)], thoai=[dict(vai='vl', at=1.8, nghi=True, text='Có nói… cha mẹ cũng chưa chắc tin.')])
# ---------- đại điện: trưởng lão nghị sự ----------
DD = dict(boicanh='dai-dien', gio='dem')
TL = dict(ma=dict(ma=MA, hd=[ngoi([-3.2, 0.5, -1.2], 35, 'ban')], bieucam_co=dict(angry=0.5)), ml=dict(ma=ML, hd=[ngoi([-1.2, 0.5, -2.2], 15, 'dui')], bieucam_co=dict(neutral=1)), cb=dict(ma=CB, hd=[ngoi([1.4, 0.5, -2.2], -15, 'chen')], cam=[['chen', 'rightHand']]), ly=dict(ma=LY, hd=[ngoi([0.1, 0.9, -3.8], 0, 'dui')], bieucam_co=dict(blink=1)))
shot('s34', dai=3.6, **DD, nv=dict(**TL, tsh=dict(ma=TSH, hd=[dung([0.1, 1.6], 180, 'chap'), dict(hd='di', t0=1.6, tu=[0.1, 1.6], den=[0.4, 4.0], t1=3.6)])), may=[dict(t=0, vi=[0.1, 2.2, 6.5], nhin=[0, 1.0, -2.0], fov=44)], am=dict(sfx=[['go', 0.6, 0.15], ['go', 2.2, 0.15]], nhac='tram', nhac_to=0.35))
shot('s35', dai=3.6, **DD, nv=dict(ma={**TL['ma'], 'hd': [ngoi([-3.2, 0.5, -1.2], 35, 'ban', p=dict(handR=[-0.15, 0.95, 0.42], fingR='fist')), ngoi([-3.2, 0.5, -1.2], 35, 'ban', t0=0.25)], 'bieucam_co': dict(angry=1.0)}), may=[dict(t=0, vi=dict(nv='ma', bo='dau', goc=0, xa=1.3), nhin=dict(nv='ma', bo='dau', lech=[0, -0.2, 0]), fov=34)],
     hk=dict(rung=[[0.3, 0.1]]), thoai=[dict(vai='bc', nv='ma', at=0.5, text='Sống chết của phàm nhân thì can hệ gì tới người tu đạo chúng ta! Cả Triệu quốc, có phái nào không ra thể thống như ta — vì một đứa không được chọn mà đòi chết, còn phái người đi tìm! Thật mất mặt!')], am=dict(sfx=[['cop', 0.3, 0.5]]))
shot('s36', dai=4.0, **DD, nv=dict(ml={**TL['ml'], 'nhin': [[0, 'nv:ma']]}), may=[dict(t=0, vi=dict(nv='ml', bo='dau', goc=-10, xa=1.0), nhin=dict(nv='ml', bo='dau', lech=[0, -0.1, 0]), fov=32)],
     thoai=[dict(vai='tsh', nv='ml', at=0.3, text='Mã trưởng lão nói rất đúng — nhìn khắp Triệu quốc, Hằng Nhạc ta là chẳng ra gì nhất. Nhưng đứa bé ấy nếu thật sự chết gần đây… sau này cha mẹ nào còn dám đưa con tới?')])
shot('s37', dai=3.6, **DD, nv=dict(cb={**TL['cb'], 'nhin': [[0, [0, 1, 0]], [1.0, 'nv:ml']], 'bieucam': [[1.0, dict(happy=0.5)]]}), may=[dict(t=0, vi=dict(nv='cb', bo='dau', goc=10, xa=1.0), nhin=dict(nv='cb', bo='dau', lech=[0, -0.1, 0]), fov=32)],
     thoai=[dict(vai='bc', nv='cb', at=0.6, text='Nói trắng ra — chẳng phải vì Hằng Nhạc ta suy tàn, cần chọn thật nhiều đệ tử trong phàm nhân đó sao? Hắc hắc… nếu là năm trăm năm trước, ai thèm quan tâm chúng sống chết.')])
shot('s38', dai=4.2, **DD, nv=dict(ly={**TL['ly'], 'bieucam': [[3.4, dict(blink=0.4)], [3.8, dict(blink=1)]], 'nhin': [[3.4, 'nv:ml']]}), may=[dict(t=0, vi=[0.1, 1.9, -1.9], nhin=dict(nv='ly', bo='dau', lech=[0, -0.15, 0]), fov=36)],
     thoai=[dict(vai='gia', nv='ly', at=0.3, text='Đứa nhỏ này tự sát được một lần… thì có thể lần hai. Thôi — cho đỡ phiền về sau, phá lệ nhận nó làm ký danh đệ tử.')])
shot('s39', dai=3.6, **DD, nv=dict(ma={**TL['ma'], 'nhin': [[0, 'nv:ly']]}, ly={**TL['ly'], 'bieucam_co': None, 'bieucam': [[1.6, dict(angry=0.4)]], 'nhin': [[1.6, 'nv:ma']]}), may=[dict(t=0, vi=[-1.6, 1.7, 0.8], nhin=[-1.4, 1.2, -2.6], fov=40)],
     thoai=[dict(vai='bc', nv='ma', at=0.2, text='Lý trưởng lão! Hằng Nhạc ta hèn tới mức ấy sao — vì sống chết một phàm nhân mà phá lệ?'), dict(vai='gia', nv='ly', text='Mã trưởng lão, chưởng môn giao việc này cho chúng ta toàn quyền. Xử không xong, thằng phế vật ấy tự sát lần nữa, cha mẹ nó rêu rao Hằng Nhạc bức chết con họ — thế không hèn à? Ông chịu trách nhiệm? Ông chịu thì ta không quản nữa.')])
S[-1]['nv']['ly'].pop('bieucam_co')
shot('s40', dai=4.4, **DD, nv=dict(ml={**TL['ml'], 'hd': [ngoi([-1.2, 0.5, -2.2], 15, 'dui', p=dict(handR=[-0.2, 1.1, 0.35], fingR='palm'))], 'bieucam_co': dict(happy=0.3)}, ma=TL['ma'], cb=TL['cb']), may=[dict(t=0, vi=[0.2, 1.6, 1.6], nhin=[-1.0, 1.1, -1.8], fov=42)],
     thoai=[dict(vai='tsh', nv='ml', at=0.3, text='Thôi, thôi, đừng vì chuyện nhỏ mà cãi nhau. Cứ nhận làm ký danh trước — mười năm tám năm tu không thành thì đưa về, khỏi phiền.'), dict(vai='bc', nv='cb', text='Nếu đứa khác bắt chước thì sao?'), dict(vai='tsh', nv='ml', text='Dễ thôi. Từ nay đứa nào trượt, dùng Hoá Thần thuật điểm qua một lượt, gieo vào đầu ý nghĩ không được tìm cái chết — là xong.')])
shot('s41', dai=4.0, **DD, nv=dict(ml={**TL['ml'], 'nhin': [[0, [-1, 0.6, -0.5]]], 'bieucam_co': dict(happy=0.4, blink=0.4)}), may=[dict(t=0, vi=dict(nv='ml', bo='dau', goc=-25, xa=0.85), nhin=dict(nv='ml', bo='dau'), fov=30), dict(t=1.8, vi=dict(nv='ml', bo='dau', goc=-25, xa=0.85), nhin=dict(nv='ml', bo='dau'), fov=30, den=dict(fov=28.2))],
     thoai=[dict(vai='tsh', at=0.3, nghi=True, text='Vương Lâm à Vương Lâm… giúp được gì ta đã giúp cả rồi. Khối tinh thiết chú Tư ngươi đưa ta — ta xin nhận vậy. Lạ thật… một phàm nhân, sao có được thứ này?')])
shot('s42', dai=4.2, boicanh='lo-ren', gio='chieu', nv=dict(ct=dict(ma=CT, hd=[dung([0.4, 0.4], -60, 'cam')], cam=[['tinh-thiet', 'rightHand']], nhin=[[0, 'nv:ct:tayP']], gat=[[1.6, 0.15]]), tho=dict(ma='dan-lang-3', hd=[dung([-0.6, 0.2], 90)], nhin=[[0, 'nv:ct']])),
     may=[dict(t=0, vi=[0.4, 1.4, 2.6], nhin=[0, 1.1, 0.2], fov=38)], hk=dict(loc='sepia(0.6)', fade_vao=0.4, fade_ra=0.4),
     thoai=[dict(vai='dan', at=0.3, text='Khối tinh thiết ấy, chú Tư tình cờ mua từ một thợ rèn. Ông nhìn ra nó không tầm thường — đem ra thử vận may cho cháu, mà chẳng biết nó dùng để làm gì.')], am=dict(sfx=[['go', 0.4, 0.3], ['go', 1.0, 0.3]]))
shot('s43', dai=3.0, **DD, nv=dict(ml=dict(ma=ML, hd=[ngoi([-1.2, 0.5, -2.2], 15, 'dui', p=dict(handL=[0.05, 0.95, 0.3], fingL='cam'))], cam=[['tinh-thiet', 'leftHand']])), may=[dict(t=0, vi=dict(nv='ml', bo='tayT', goc=0, xa=0.35, cao=0.1), nhin=dict(nv='ml', bo='tayT'), fov=30)],
     thoai=[dict(vai='dan', at=0.3, text='Một khối tinh thiết — đã đổi vận mệnh của Vương Lâm.')], am=dict(sfx=[['chuong-cao', 0.3, 0.25, 2]], nhac='huyen', nhac_to=0.4))
# ---------- nhập môn ----------
shot('s44', dai=4.4, boicanh='bac-da', gio='sang', nv=dict(vl=dict(ma=VL, hd=[dung([2.0, 0], -100, 'vay', cao=0.21 + 0.8), dung([2.0, 0], 60, t0=3.2, cao=1.01, tu_huong=-100)], nhin=[[0, 'nv:cha'], [3.2, [40, 18, 0]]], bieucam=[[0, dict(happy=0.6)]]),
                                                         cha=dict(ma=CHA, hd=[dict(hd='di', tu=[-1.0, 0.2], den=[-5.0, 0.6], t0=0, t1=4.4)], nhin=[[0, 'nv:vl']]), me=dict(ma=ME, hd=[dict(hd='di', tu=[-1.3, 0.8], den=[-5.4, 1.2], t0=0.2, t1=4.4, tay='lau-mat')])),
     chu=[dict(text='Hai ngày sau', kieu='goc', tu=0.3, den=4.4)], may=[dict(t=0, vi=[-1.5, 2.0, 7], nhin=[0, 1.0, 0], fov=44)], thoai=[dict(vai='vl', at=3.2, nghi=True, text='Ở đây… mình sẽ tu tiên cho thật tốt.')], am=dict(nen=[['chim', 0.08]], nhac='lang', nhac_to=0.35))
S[-1]['nv']['vl']['hd'][0]['cao'] = 1.01
TVX = dict(boicanh='trong-nha', gio='trua', bc=dict(cuaSang='#e0e0d8'), hu=[dict(loai='ban', vi=[0.6, 0, -1.2], w=1.2, d=0.6, h=0.72), dict(loai='vat', ten='ao-xam', vi=[0.3, 0.79, -1.2]), dict(loai='vat', ten='the-bai', vi=[0.85, 0.78, -1.1], rot=[1.5, 0, 0])])
HTL0 = dict(ma=HTL, hd=[ngoi([0.6, 0.45, -1.9], 0, 'dui', p=dict(spine=[-0.25, 0, 0], head=[0.1, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.2, angry=0.3, blink=0.45))
VL_TVX = dict(ma=VL, hd=[dung([0.3, 0.1], 170)], nhin=[[0, 'nv:htl']], bieucam_co=dict(neutral=1))
shot('s45', dai=3.6, **TVX, nv=dict(htl=HTL0, vl=VL_TVX), may=[dict(t=0, vi=[1.9, 1.35, 0.6], nhin=[0.4, 1.1, -1.0], fov=40)], thoai=[dict(vai='vh', nv='htl', at=0.8, text='Mày là cái thằng Vương Lâm nhờ tự tử mới được làm ký danh đấy à?')])
shot('s46', dai=5.6, **TVX, nv=dict(htl={**HTL0, 'hd': [ngoi([0.6, 0.45, -1.9], 0, 'dui', p=dict(spine=[-0.1, 0, 0], handR=[-0.15, 0.82, 0.45], fingR='sword'))], 'bieucam': [[5.0, dict(blink=1)]]}, vl=VL_TVX), may=[dict(t=0, vi=dict(nv='htl', bo='dau', goc=20, xa=1.1), nhin=dict(nv='htl', bo='dau', lech=[0, -0.1, 0]), fov=34)],
     thoai=[dict(vai='vh', nv='htl', at=0.2, text='Nhóc, từ mai mặt trời vừa lên là có mặt ở đây. Việc của mày là gánh nước — chưa đủ mười chum thì khỏi ăn cơm. Bảy ngày liền không xong, ta bẩm trưởng lão đuổi mày khỏi Hằng Nhạc. Áo đây — nhớ cho kỹ: ký danh đệ tử chỉ được mặc áo xám, thành đệ tử chân chính mới được phát màu khác.')])
shot('s47', dai=2.8, **TVX, nv=dict(vl={**VL_TVX, 'hd': [dict(hd='tu-the', vi=[0.3, 0.1], huong=170, p=dict(handR=[-0.1, 0.85, 0.35], handL=[0.1, 0.95, 0.2], fingR='cam', fingL='om'))], 'cam': [['the-bai', 'rightHand'], ['ao-xam', 'leftHand', dict(pos=[0.05, 0.02, 0.1])]]}, htl={**HTL0, 'bieucam_co': dict(blink=1)}),
     may=[dict(t=0, vi=[-0.8, 1.4, 0.8], nhin=[0.4, 1.1, -0.9], fov=40)], thoai=[dict(vai='vl', nv='vl', at=0.4, text='Tôi ở đâu?'), dict(vai='vh', nv='htl', text='Đi về phía bắc, thấy một dãy nhà thấp, đưa thẻ cho người ở đó.')])
HK = dict(boicanh='hnp-khu', gio='trua', bc=dict(don_ganh=True))
shot('s48', dai=2.8, **HK, nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[-6, -1.2], den=[-1.5, -0.2], t0=0, t1=2.8, tay='om-sach')], cam=[['ao-xam', 'leftHand', dict(pos=[0.05, 0.02, 0.1])]])), may=[dict(t=0, vi=[-3.5, 1.5, 5], nhin=[-5, 0.8, -1.8], fov=44)],
     thoai=[dict(vai='vh', at=0.8, to=0.6, text='Nhờ tự tử mà vào… đồ phế vật.')])
KD_DI = {f'k{i}': dict(ma=KD, hd=[dict(hd='di', tu=[x0, z0], den=[x1, z1], t0=0, t1=4.2, tay=tay)]) for i, (x0, z0, x1, z1, tay) in enumerate([(10, 0.6, -2, 0.7, 'cam'), (-4, -0.6, 8, -0.5, 'buong'), (14, 0.2, 4, 0.2, 'om-sach')])}
shot('s49', dai=4.2, boicanh='hnp-khu', gio='chieu', nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[-1, 0], den=[4, 0], t0=0, t1=4.2, tay='om-sach')], cam=[['ao-xam', 'leftHand', dict(pos=[0.05, 0.02, 0.1])]]), **KD_DI),
     may=[dict(t=0, vi=[1.5, 1.6, 6], nhin=[2, 1.0, 0], fov=44)], thoai=[dict(vai='dan', at=0.3, text='Phần lớn đệ tử ở đây mặc áo xám. Ai cũng vội vã, mặt lạnh tanh.')])
shot('s50', dai=3.4, boicanh='hnp-khu', gio='chang-vang', nv=dict(hyd=dict(ma=HYD, hd=[ngoi([6.2, 0.42, -2.0], 0, 'dui')], nhin=[[0, 'nv:vl']], bieucam_co=dict(blink=0.5, angry=0.2)), vl=dict(ma=VL, hd=[dung([6.4, -0.9], 180, 'trao'), dict(hd='di', t0=1.8, tu=[6.4, -0.9], den=[9.2, -1.6], t1=3.4)])),
     hu=[dict(loai='ghe', vi=[6.2, 0, -2.0], cao=0.42)], may=[dict(t=0, vi=[5.0, 1.5, 3.0], nhin=[7.0, 1.1, -1.6], fov=42)])
PHONG = dict(boicanh='trong-nha', gio='chang-vang', bc=dict(hai_giuong=True, den=False, cuaSang='#e8c890'))
shot('s51', dai=4.0, **PHONG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[0.2, 1.8], den=[-0.5, -0.4], t0=0, t1=1.6), dict(hd='nam', t0=2.2, vi=[-0.9, -0.3], huong=0, cao=0.48)], nhin=[[0, [1.4, 0.6, -1.2]], [2.2, [-0.9, 2.8, -1.2]]])),
     may=[dict(t=0, vi=[1.6, 1.5, 1.6], nhin=[-0.5, 0.7, -1.0], fov=42)], thoai=[dict(vai='vl', at=2.3, nghi=True, text='Cuối cùng cũng vào được… nhưng không phải tu tiên — mà là gánh nước.')], am=dict(nhac='tram', nhac_to=0.3))
shot('s52', dai=3.8, **PHONG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.9, -0.3], huong=0, cao=0.48, p=dict())], nhin=[[0, [-0.9, 2.8, -1.2]]], bieucam_co=dict(angry=0.3))),
     may=[dict(t=0, vi=[-0.3, 1.2, -1.3], nhin=[-0.9, 0.62, -1.45], fov=32)], thoai=[dict(vai='vl', at=0.4, nghi=True, text='Thất phu vô tội, hoài bích kỳ tội. Thứ này… tuyệt đối không được để ai biết.')])
PHONG_TOI = dict(boicanh='trong-nha', gio='dem', bc=dict(hai_giuong=True, cuaSang='#2a3048'))
shot('s53', dai=3.4, **PHONG_TOI, nv=dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.8], 90, 'dui')], nhin=[[0, 'nv:th']]), th=dict(ma=TH, hd=[dict(hd='di', tu=[0.6, 1.8], den=[1.2, 0.0], t0=0, t1=1.6, chuky=1.3), dict(hd='nam', t0=2.2, vi=[1.4, -0.3], huong=0, cao=0.48)], nhin=[[0, 'nv:vl'], [1.6, [1.4, 0.5, -1.2]]], bieucam_co=dict(sad=0.5, blink=0.5))),
     may=[dict(t=0, vi=[0.3, 1.5, 2.0], nhin=[0.3, 0.8, -0.8], fov=44)])
HAI = dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.8], 90, 'an')], cam=[['khoai', 'rightHand']], nhin=[[0, 'nv:th']]), th=dict(ma=TH, hd=[ngoi([1.4, 0.48, -0.8], -90, 'dui')], nhin=[[0, 'nv:vl']]))
shot('s54', dai=4.4, **PHONG_TOI, nv=dict(vl={**HAI['vl'], 'bieucam': [[2.0, dict(happy=0.6)]]}, th={**HAI['th'], 'hd': [dict(hd='nam', vi=[1.4, -0.3], huong=0, cao=0.48), ngoi([1.4, 0.48, -0.8], -90, 'dui', t0=0.8), ngoi([1.4, 0.48, -0.8], -90, 'an', t0=3.0)], 'cam': [['khoai', 'rightHand', dict(tu=3.0)]]}),
     may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)], thoai=[dict(vai='vh', nv='th', at=1.2, text='Cho… cho tôi một củ được không?'), dict(vai='vl', nv='vl', text='Tôi còn nhiều lắm. Thích thì ăn thêm.')])
shot('s55', dai=4.4, **PHONG_TOI, nv=dict(th={**HAI['th'], 'hd': [ngoi([1.4, 0.48, -0.8], -90, 'an')], 'cam': [['khoai', 'rightHand']], 'bieucam': [[0, dict(happy=0.8)]]}, vl={**HAI['vl'], 'bieucam': [[3.0, dict(sad=0.3, happy=0.3)]]}),
     may=[dict(t=0, vi=dict(nv='th', bo='dau', goc=-30, xa=1.1), nhin=dict(nv='th', bo='dau', lech=[0, -0.1, 0]), fov=34)],
     thoai=[dict(vai='vh', nv='th', at=0.2, text='Mẹ nó, tiểu gia hai ngày nay chưa có gì vào bụng! Cảm ơn huynh đệ nhé. Huynh tên gì?'), dict(vai='vl', nv='vl', text='Vương Lâm.'), dict(vai='vh', nv='th', text='Huynh là Vương Lâm? Cái thằng nhờ tự tử mới vào được Hằng Nhạc — thằng phế… Tôi là Trương Hổ. Nói thật, trong phái giờ chẳng ai không biết huynh. Đừng trách nhé — tôi phục huynh thật đấy, nghĩ ra được cách ấy mà vào!')])
shot('s56', dai=4.6, **PHONG_TOI, nv=dict(th={**HAI['th'], 'hd': [ngoi([1.4, 0.48, -0.8], -90, 'trao', p=dict(spine=[0.25, 0, 0]))], 'nhin': [[0, 'nv:vl'], [0.8, [1.0, 1.2, 2]], [1.6, 'nv:vl']]}, vl={**HAI['vl'], 'nhin': [[0, 'nv:th'], [3.2, [2.4, 1.5, -0.9]]]}),
     may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)],
     thoai=[dict(vai='vh', nv='th', at=0.2, text='Huynh giữ lấy mà ăn. Huynh mới tới, chưa biết đâu — cái thằng "Hoàng Thử Lang" ở Tạp Vụ Xứ một bụng nước bẩn. Mai làm việc là huynh biết. Mẹ nó, hắn chẳng coi bọn ký danh chúng ta là người!')])
shot('s57', dai=5.0, boicanh='hnp-khu', gio='sang-suong', bc=dict(don_ganh=True), may=[dict(t=0, vi=[-1.5, 1.2, 3.5], nhin=[-5, 0.5, -1.7], fov=42)], hk=dict(fade_vao=0.6, fade_ra=0.6),
     chu=[dict(text='TIÊN NGHỊCH', phu='Hết phần 1 (Chương 1–10)', kieu='tieu-de', tu=2.0, den=5.0)], thoai=[dict(vai='dan', at=0.3, text='Mười chum nước mỗi ngày… và một hạt châu không ai được biết.')],
     am=dict(sfx=[['ga-gay', 0.2, 0.3]], nhac='ket', nhac_to=0.5))

import sys; sys.path.insert(0, D); from _sua import sua_tap; sua_tap(S); from _loi import sua_loi; sua_loi(S)  # lỗi Mac báo sau render  # rà soát: dễ hiểu + hành động

# Vương Lâm theo đoạn: áo rách (máu) / áo ký danh xám — bản biến thể của Mac
BIEN = {'vuong-lam-15t-rach': ['s01', 's02', 's03', 's04', 's05', 's06', 's07', 's08', 's09', 's10', 's11', 's12', 's13', 's14', 's15', 's16', 's17', 's18', 's19', 's20', 's21', 's22', 's23', 's24', 's25', 's26', 's27', 's28', 's29', 's30', 's31', 's32', 's33'], 'vuong-lam-15t-ao-xam': ['s52', 's53', 's54', 's55', 's56']}
for s in S:
    for bien, ds in BIEN.items():
        if s['ma'] in ds:
            for d in (s.get('nv') or {}).values():
                if d.get('ma') == VL: d['ma'] = bien
from _mac import mac; mac(S)  # Mac sửa sau khi tự xem
for s in S:
    json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-06', tieu_de='Tiên Nghịch — Tập 6: Nhập môn', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
