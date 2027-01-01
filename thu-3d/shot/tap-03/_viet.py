# Sinh shot Tập 3 "Vô tình" (Chương 4) theo kich-ban/tap-03.md. Chạy: python shot/tap-03/_viet.py
# B15 'bac-da': bậc i có mặt trên y = 0.2*i + 0.21 tại x = 0.5*i (leo từ trái-dưới lên phải-trên, rộng z -1..1, vực mây phía z dương). Sân đỉnh B16 từ x=44, y=17.6.
# B17 'kiem-linh-cac': cửa nhà x=5.9 (PHẢI); vạch 10/5/3 trượng ở x=-3.1 / 1.4 / 3.2; hàng thí sinh bên TRÁI x -9..-5.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
y = lambda x: round(round(x / 0.5) * 0.2 + 0.21, 3)
def leo(x0, x1, t0, t1, z=0.0, met=0, **k): return dict(hd='leo', tu=[x0, z, y(x0)], den=[x1, z, y(x1)], t0=t0, t1=t1, bac=0.2, met=met, **k)
def bo(x0, x1, t0, t1, z=0.0, **k): return dict(hd='bo', tu=[x0, z, y(x0)], den=[x1, z, y(x1)], t0=t0, t1=t1, met=True, **k)
VL, TAM, MV, NDT, KLC = 'vuong-lam-15t', 'tam-su-huynh', 'trung-nien-mat-vang', 'nu-de-tu', 'thanh-nien-kiem-linh-cac'
BD = lambda gio='trua': dict(boicanh='bac-da', gio=gio)
# ---------- móc câu: trượt chân rơi, ô quang chộp ----------
TS5 = {f't{i}': dict(ma=f'thi-sinh-{1 + i % 4}', hd=[leo(6 + i * 1.6, 8 + i * 1.6, 0, 3.0, z=(i % 2) * 0.5 - 0.25, met=1)]) for i in range(4)}
shot('s01', dai=3.0, **BD(), nv=dict(vl=dict(ma=VL, hd=[leo(9.2, 10.6, 0, 3.0, met=1)]), **TS5, gay=dict(ma='thi-sinh-2', hd=[leo(7.6, 8.4, 0, 2.0, z=0.6, met=1), dict(hd='tu-the', t0=2.0, vi=[8.4, 0.75], cao=y(8.4), huong=90, p=dict(spine=[-0.4, 0, 0.3], handL=[0.5, 1.4, 0], handR=[-0.5, 1.4, 0], footR=[-0.1, 0.2, 0.2]))])),
     may=[dict(t=0, vi=[9, 5.5, 9], nhin=[10, 4, 0], fov=42)], am=dict(nen=[['gio', 0.15]], nhac='cang', nhac_to=0.3))
shot('s02', dai=1.6, du=0.2, **BD(), nv=dict(gay=dict(ma='thi-sinh-2', hd=[dict(hd='roi', tu=[8.4, y(8.4), 0.9], huong=90, huong_roi=10, toc=2.0)])),
     may=[dict(t=0, vi=[7.5, 5.5, 4.5], nhin=[8.5, 2.5, 1.2], fov=44)], thoai=[dict(vai='dl2', nv='gay', at=0.1, text='Tôi bỏ cuộc! Cứu với——!')], am=dict(sfx=[['vut', 0.2, 0.4, 1.2]]))
shot('s03', dai=2.2, **BD(), nv=dict(gay=dict(ma='thi-sinh-2', hd=[dict(hd='roi', tu=[8.4, y(8.4) - 3, 3.5], huong=90, huong_roi=10, toc=1.0)], an=[[0, False], [0.75, True]])),
     hu=[dict(loai='kiem-quang', a=[2, 8, -1], b=[8.6, -2.0, 4.6], tu=0.2, den=0.75, mau='tim', co=0.7), dict(loai='truong-hong', a=[8.6, -2, 4.6], b=[-6, -12, 14], tu=0.9, den=2.0, co=0.4)],
     may=[dict(t=0, vi=[12, 8, 14], nhin=[8, 0, 3], fov=46)], hk=dict(rung=[[0.75, 0.1]]), am=dict(sfx=[['vut', 0.2, 0.5, 0.8]]))
shot('s04', dai=3.2, **BD(), nv=dict(vl=dict(ma=VL, hd=[dung([10.2, 0], 90, cao=y(10.2)), leo(10.2, 10.8, 1.6, 3.2, met=1)], nhin=[[0, [9, -4, 5]], [1.6, [15, 6, 0]]], bieucam=[[0, dict(sad=0.4, surprised=0.5)]]), **{k: dict(v, hd=[dung([6 + i * 1.6 + 1.4, (i % 2) * 0.5 - 0.25], 90, cao=y(7.4 + i * 1.6))], nhin=[[0.1 * i, [9, -4, 5]]]) for i, (k, v) in enumerate(TS5.items())}),
     may=[dict(t=0, vi=[13.5, 6.0, 3.5], nhin=[10.5, 4.6, 0], fov=36)], am=dict(nen=[['gio', 0.15]]))
shot('s05', dai=2.8, **BD(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 3: Vô tình', kieu='tieu-de', tu=0.2, den=2.6)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
shot('s06', dai=3.4, **BD(), nv=dict(vl=dict(ma=VL, hd=[leo(1.0, 2.4, 0, 3.4)]), **{f'k{i}': dict(ma=f'thi-sinh-{1 + i % 4}', hd=[leo(5 + i * 2.2, 6.4 + i * 2.2, 0, 3.4, z=(i % 2) * 0.6 - 0.3)]) for i in range(5)}),
     may=[dict(t=0, vi=[-3, 0.8, 3.5], nhin=[20, 9, 0], fov=44)], thoai=[dict(vai='dan', at=0.3, text='Nhìn từ dưới chân núi, tưởng chỉ một đoạn ngắn. Bước lên rồi mới biết — nó như không có điểm cuối.')], am=dict(nen=[['gio', 0.12]], nhac='huyen', nhac_to=0.35))
shot('s07', dai=3.0, **BD(), nv=dict(vl=dict(ma=VL, hd=[leo(14.0, 15.0, 0, 1.8, met=1, chuky=1.6), dict(hd='tu-the', t0=1.8, vi=[15.0, 0], cao=y(15.0), huong=90, p=dict(spine=[0.55, 0, 0], handL=[0.12, 0.6, 0.25], handR=[-0.12, 0.6, 0.25], drop=0.08)), leo(15.0, 15.5, 2.5, 3.0, met=1, chuky=1.6)], bieucam=[[0, dict(sad=0.4, angry=0.3)]])),
     may=[dict(t=0, vi=[15.2, 7.5, 3.6], nhin=[15, 6.6, 0], fov=36)], am=dict(nen=[['gio', 0.12]]))
shot('s08', dai=2.4, **BD(), nv=dict(vl=dict(ma=VL, hd=[dung([15.2, 0], 90, cao=y(15.2))], nhin=[[0, [20, 9, 0]]], bieucam=[[0, dict(blink=1)], [1.2, dict(blink=0, angry=0.6)]])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-20, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)], thoai=[dict(vai='vl', at=0.9, nghi=True, text='Đây là cơ hội cuối cùng.')])
shot('s09', dai=3.6, **BD('hoang-hon'), nv=dict(vl=dict(ma=VL, hd=[leo(22, 23, 0, 3.6, met=1.5, chuky=1.8)])), chu=[dict(text='Ngày thứ hai', kieu='goc', tu=0.3, den=3.6)],
     may=[dict(t=0, vi=[18, 8, 12], nhin=[24, 9, 0], fov=44)], thoai=[dict(vai='dan', at=0.3, text='Hai ngày sau, những người đi trước đã khuất bóng. Không biết bao nhiêu người đã bỏ cuộc.')], am=dict(nen=[['gio', 0.15]], nhac='buon', nhac_to=0.35))
shot('s10', dai=2.0, **BD('hoang-hon'), nv=dict(vl=dict(ma=VL, hd=[leo(23.2, 23.7, 0, 2.0, met=2, chuky=2.2)])), hu=[dict(loai='vet-mau', a=[22.6, 0], b=[23.8, 0], n=4)],
     may=[dict(t=0, vi=[23.9, 9.9, 0.8], nhin=[23.5, 9.5, 0], fov=30)])
shot('s11', dai=3.2, **BD('hoang-hon'), nv=dict(vl=dict(ma=VL, hd=[leo(24.0, 24.4, 0, 0.8, met=2), dict(hd='quy', t0=0.8, vi=[24.4, 0], cao=y(24.4), huong=90, quy=0.4), bo(24.4, 24.9, 1.6, 3.2)], bieucam=[[0, dict(sad=0.6)]])),
     may=[dict(t=0, vi=[24.8, 10.9, 2.8], nhin=[24.5, 10.1, 0], fov=36)], thoai=[dict(vai='vl', at=1.2, nghi=True, text='Không được bỏ… tuyệt đối không được bỏ.')])
shot('s12', dai=2.6, **BD('hoang-hon'), nv=dict(vl=dict(ma=VL, hd=[bo(25.0, 25.4, 0, 2.6)])), hu=[dict(loai='vet-mau', a=[24.2, 0], b=[25.4, 0], n=5)],
     may=[dict(t=0, vi=[25.8, 11.0, 0.9], nhin=[25.55, 10.5, 0], fov=30)])
MV_XUONG = dict(ma=MV, hd=[dict(hd='di', tu=[31, -0.4], den=[27.2, -0.5], t0=0, t1=3.6, chuky=1.3, em=0.6)], bieucam_co=dict(sad=0.3))
shot('s13', dai=4.0, **BD('hoang-hon'), nv=dict(mv=MV_XUONG, vl=dict(ma=VL, hd=[bo(25.5, 26.0, 0, 4.0)]), ts=dict(ma='thi-sinh-3', hd=[dict(hd='ngoi-bet', vi=[28.6, 0.5], cao=y(28.6), huong=200)], bieucam_co=dict(sad=0.8))),
     may=[dict(t=0, vi=[24, 12.5, 7.5], nhin=[28, 11, 0], fov=40)], thoai=[dict(vai='gia', nv='mv', at=0.6, vong=True, text='Con trẻ lòng bền… tiếc thay đại đạo vô tình. Uổng công… uổng công thôi…')], am=dict(nen=[['gio', 0.12]]))
S[-1]['nv']['mv']['hd'][0]['cao'] = 0  # y theo bậc xử lý bằng 'leo' dưới đây
S[-1]['nv']['mv']['hd'] = [dict(hd='leo', tu=[31, -0.4, y(31)], den=[27.2, -0.5, y(27.2)], t0=0, t1=3.6, bac=0.2, chuky=1.4)]
MV_DUNG = dict(ma=MV, hd=[dung([26.9, -0.45], -90, 'sau', cao=y(26.9))], nhin=[[0, 'nv:vl']], bieucam_co=dict(sad=0.4))
shot('s14', dai=3.6, **BD('hoang-hon'), nv=dict(mv=MV_DUNG, vl=dict(ma=VL, hd=[bo(26.1, 26.45, 0, 3.6)])), hu=[dict(loai='vet-mau', a=[24.2, 0], b=[26.2, 0], n=8)],
     may=[dict(t=0, vi=[25.6, 11.9, 3.2], nhin=[26.5, 11.0, -0.2], fov=36)], thoai=[dict(vai='gia', nv='mv', at=0.5, text='Con… tên là gì?')])
shot('s15', dai=2.4, **BD('hoang-hon'), nv=dict(mv={**MV_DUNG, 'gat': [[1.4, 0.15]], 'bieucam_co': dict(sad=0.7)}, vl=dict(ma=VL, hd=[bo(26.45, 26.5, 0, 2.4)])),
     may=[dict(t=0, vi=dict(nv='mv', bo='dau', goc=-30, xa=0.9), nhin=dict(nv='mv', bo='dau'), fov=30)])
shot('s16', dai=3.6, **BD('hoang-hon'), nv=dict(mv=dict(ma=MV, hd=[dict(hd='tu-the', vi=[26.9, -0.45], cao=y(26.9), huong=-90, tay='sau', dat_tay='vl', nang=0.15, p=dict(spine=[0.35, 0, 0]))], gat=[[2.0, 0.0]], bieucam_co=dict(sad=0.6)), vl=dict(ma=VL, hd=[bo(26.5, 26.6, 0, 3.6)])),
     hu=[dict(loai='loe-dau', nv='vl', tu=0.6, dai=0.4, mau='xam')], may=[dict(t=0, vi=[26.2, 12.9, 1.0], nhin=[26.6, 10.9, 0], fov=36)],
     thoai=[dict(vai='gia', nv='mv', at=1.2, text='Nghị lực tuyệt hảo… đáng tiếc tư chất quá tầm thường. Vô duyên… vô duyên thôi.')])
shot('s17', dai=2.8, **BD('hoang-hon'), nv=dict(mv=dict(ma=MV, hd=[dict(hd='leo', tu=[26.9, -0.45, y(26.9)], den=[22.5, -0.5, y(22.5)], t0=0.5, t1=2.8, bac=0.2, chuky=1.4)], nhin=[[0, 'nv:vl'], [0.6, [18, 6, 0]]]), vl=dict(ma=VL, hd=[bo(26.6, 26.9, 0, 2.8)])),
     may=[dict(t=0, vi=[22, 13, 11], nhin=[25, 10, 0], fov=42)], am=dict(nhac='buon', nhac_to=0.35))
shot('s18', dai=3.8, **BD('dem'), nv=dict(vl=dict(ma=VL, hd=[bo(32.0, 32.5, 0, 3.8)])), hu=[dict(loai='vet-mau', a=[24, 0], b=[32.1, 0], n=26)],
     may=[dict(t=0, vi=[26, 15, 9], nhin=[30, 12, 0], fov=44)], thoai=[dict(vai='dan', at=0.3, text='Những bậc đá cậu bò qua để lại một vệt máu dài. Cậu không còn biết nữa — chỉ còn một ý niệm đẩy thân mình đi.')], am=dict(nen=[['de', 0.08], ['gio', 0.1]], nhac='buon', nhac_to=0.35))
shot('s19', dai=2.6, **BD('dem'), nv=dict(vl=dict(ma=VL, hd=[bo(32.5, 32.6, 0, 2.6, nhip=0.6)], bieucam_co=dict(sad=0.6, blink=0.55))),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-40, xa=0.6, cao=-0.05), nhin=dict(nv='vl', bo='dau'), fov=30)], thoai=[dict(vai='vl', nv='vl', at=0.7, to=0.5, text='…leo… lên…')])
shot('s20', dai=3.0, **BD('sang-suong'), may=[dict(t=0, vi=[39.5, 16.3, 0], nhin=[46, 18.6, 0], fov=44)], hk=dict(loc='blur(3px) brightness(1.15)', fade_vao=0.5), am=dict(nen=[['chim', 0.06]]))
shot('s21', dai=1.6, **BD('sang-suong'), nv=dict(vl=dict(ma=VL, hd=[dict(hd='tu-the', vi=[39.8, 0], cao=y(39.8), huong=90, tay=None, p=dict())], bieucam=[[0, dict(happy=0.3, sad=0.3)]])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-30, xa=0.7), nhin=dict(nv='vl', bo='dau'), fov=30)])
S[-1]['nv']['vl']['hd'] = [bo(39.6, 39.8, 0, 1.6)]
shot('s22', dai=3.2, **BD('sang-suong'), may=[dict(t=0, vi=[40, 17, 8], nhin=[50, 24, 0], fov=46)], hk=dict(rung=[[0.3, 0.15]]),
     thoai=[dict(vai='tam', at=0.2, vong=True, to=1.2, text='Hết giờ. Chỉ ba người hợp lệ. Còn lại… thất bại!')], am=dict(sfx=[['trong', 0.2, 0.6]], nhac='im'))
shot('s23', dai=3.0, **BD('sang-suong'), nv=dict(vl=dict(ma=VL, hd=[bo(39.8, 39.8, 0, 1.4), dict(hd='nam-ngat', t0=1.4, vi=[39.8, 0], cao=y(39.8), huong=90)], bieucam=[[0.6, dict(sad=0.8, happy=0.3)], [1.6, dict(blink=1)]])),
     may=[dict(t=0, vi=[40.6, 17.2, 2.2], nhin=[39.9, 16.4, 0], fov=36)], am=dict(sfx=[['cop', 1.55, 0.3]], nhac='buon', nhac_to=0.4))
shot('s24', dai=3.4, **BD('sang-suong'), nv=dict(tam=dict(ma=TAM, hd=[dung([45.2, 0.9], -100, 'sau', cao=17.6)], bieucam_co=dict(neutral=1)), vl=dict(ma=VL, hd=[dict(hd='nam-ngat', t0=-2, vi=[39.8, 0], cao=y(39.8), huong=90)])),
     may=[dict(t=0, vi=[46.6, 19.4, 2.2], nhin=[40, 16.2, 0], fov=40)], thoai=[dict(vai='dan', at=0.6, text='Chưa tới mười trượng.')])
DT2 = dict(d1=dict(ma='de-tu-hnp', hd=[dict(hd='leo', tu=[44, 0.4, 17.6], den=[40.6, 0.5, y(40.6)], t0=0, t1=1.6, bac=0.2), dict(hd='tu-the', t0=1.6, vi=[40.6, 0.5], cao=y(40.6), huong=-90, p=dict(spine=[0.7, 0, 0], handL=[0.15, 0.5, 0.35], handR=[-0.15, 0.5, 0.35], drop=0.2))]),
           vl=dict(ma=VL, hd=[dict(hd='nam-ngat', t0=-2, vi=[39.8, 0], cao=y(39.8), huong=90)]))
shot('s25', dai=3.0, **BD('sang-suong'), nv=DT2, may=[dict(t=0, vi=[38, 18.5, 6], nhin=[41.5, 16.8, 0], fov=40)])
HANG_TS = dict(loai='nguoi', vi=[[46 + i * 0.7, -4.5, 0] for i in range(11)])
NDT0 = dict(ma=NDT, hd=[dung([49, 1.0], 80, 'chap', cao=17.6)], nhin=[[0, 'nv:tam'], [2.6, [50, 18, -4.5]], [3.3, 'nv:tam']])
TAM16 = dict(ma=TAM, hd=[dung([51, 1.0], -80, 'sau', cao=17.6)], nhin=[[0, 'nv:ndt'], [1.5, [50, 18, -4.5]]])
shot('s26', dai=4.6, **BD('sang-suong'), nv=dict(ndt=NDT0, tam=TAM16), hu=[dict(loai='nguoi', vi=[[46 + i * 0.7, -4.5, 180] for i in range(11)])],
     may=[dict(t=0, vi=[50, 19.1, 5], nhin=[50, 18.8, 0.8], fov=38)], thoai=[dict(vai='nu', nv='ndt', at=0.3, text='Sư huynh, ba mươi chín người thi, bỏ cuộc hai mươi lăm; ngoài ba người hợp lệ, còn mười một người kiên trì tới cuối.')])
shot('s27', dai=4.6, **BD('sang-suong'), nv=dict(tam={**TAM16, 'hd': [dung([51, 1.0], -80, 'sau', cao=17.6), dung([51, 1.0], 100, 'sau', cao=17.6, t0=9, tu_huong=-80)]}, ndt=NDT0),
     may=[dict(t=0, vi=dict(nv='tam', bo='dau', goc=-20, xa=1.1), nhin=dict(nv='tam', bo='dau', lech=[0, -0.1, 0]), fov=32)],
     thoai=[dict(vai='tam', nv='tam', at=0.2, text='Ba người hợp lệ — đưa tới Tạp Vụ Xứ. Hai mươi lăm kẻ bỏ cuộc — trả về gia tộc. Mười một đứa này, tỉnh lại thì đưa tới Kiếm Linh Các, xem có đứa nào hữu duyên với kiếm linh. Không có — cũng trả về.')])
S[-1]['nv']['tam']['hd'][1]['t0'] = 4.0
# ---------- Kiếm Linh Các ----------
KL = dict(boicanh='kiem-linh-cac', gio='may-xam')
HANG = lambda bo=(): dict(loai='nguoi', vi=[[-9 + i * 0.6, -1.2 + (i % 2) * 0.35, 90] for i in range(10) if i not in bo])
KLC0 = dict(ma=KLC, hd=[dung([1.4, -1.8], -60, 'sau')], bieucam_co=dict(neutral=1))
VL_HANG = dict(ma=VL, hd=[dung([-5.4, -0.9], 90, 'nam-tay')], nhin=[[0, [5.9, 1.2, 0]]], bieucam_co=dict(sad=0.3))
shot('s28', dai=3.6, **KL, nv=dict(klc=KLC0, vl=VL_HANG), hu=[HANG()], chu=[dict(text='Ba ngày sau', kieu='goc', tu=0.3, den=3.6)],
     may=[dict(t=0, vi=[-1, 2.2, 10], nhin=[1.5, 1.2, 0], fov=44)], thoai=[dict(vai='dan', at=0.3, text='Vết thương trên người đã lành. Vết thương trong lòng — toác rộng hơn.')], am=dict(nen=[['gio', 0.12]], nhac='tram', nhac_to=0.35))
shot('s29', dai=2.6, **KL, nv=dict(klc={**KLC0, 'nhin': [[0, [-6, 1.2, -1]]], 'bieucam': [[1.6, dict(aa=0.6, blink=0.8)]]}), may=[dict(t=0, vi=dict(nv='klc', bo='dau', goc=-10, xa=1.1), nhin=dict(nv='klc', bo='dau', lech=[0, -0.1, 0]), fov=32)],
     thoai=[dict(vai='tsh', nv='klc', at=0.2, text='Khảo hạch cuối. Vào được căn nhà này — hợp lệ.')])
def bi_day(ma, t0, vi0=(-3.6, 0.2), vach=1.1, den=(-2.2, 0.4)):
    return dict(ma=ma, hd=[dict(hd='di', tu=list(vi0), den=[vach, vi0[1]], t0=t0, t1=t0 + 1.0), dict(hd='tu-the', t0=t0 + 1.0, vi=[vach, vi0[1]], huong=90, p=dict(spine=[0.5, 0, 0], head=[0.3, 0, 0], handL=[0.1, 1.3, 0.3], handR=[-0.1, 1.3, 0.3], drop=0.12)), dict(hd='bi-day', t0=t0 + 1.4, vi=[vach, vi0[1]], den=list(den), huong=90, bay=0.6, cao=0.4)])
shot('s30', dai=3.4, **KL, nv=dict(klc=KLC0, ts=bi_day('thi-sinh-1', 0.0)), hu=[HANG(), dict(loai='song-khi', vi=[5.9, 0, 0], huong=[-1, 0, 0], tu=1.35)],
     may=[dict(t=0, vi=[0, 1.6, 8], nhin=[1, 1.0, 0], fov=42)], thoai=[dict(vai='tsh', nv='klc', at=2.4, text='Không hợp lệ. Kế tiếp!')], am=dict(sfx=[['vut', 1.35, 0.4, 0.7], ['cop', 2.0, 0.3]]))
shot('s31', dai=3.0, **KL, nv=dict(klc=KLC0, **{f't{i}': bi_day(f'thi-sinh-{2 + i % 3}', -1.2 + i * 0.6, vi0=(-1.0 + i * 0.1, -0.9 + i * 0.6), den=(-2.8 - i * 0.3, -0.9 + i * 0.6)) for i in range(4)}), hu=[HANG((0, 1, 2)), dict(loai='song-khi', vi=[5.9, 0, 0], tu=0.2), dict(loai='song-khi', vi=[5.9, 0, 0], tu=0.8), dict(loai='song-khi', vi=[5.9, 0, 0], tu=1.4)],
     may=[dict(t=0, vi=[0, 1.6, 8], nhin=[1, 1.0, 0], fov=42)], thoai=[dict(vai='tsh', nv='klc', at=0.6, text='Kế tiếp.'), dict(vai='tsh', nv='klc', at=1.5, text='Kế tiếp.'), dict(vai='tsh', nv='klc', at=2.3, text='Kế tiếp.')])
shot('s32', dai=2.2, **KL, nv=dict(vl={**VL_HANG, 'bieucam': [[0, dict(sad=0.5, happy=0.2)]]}), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)],
     thoai=[dict(vai='vl', at=0.5, nghi=True, text='Còn chút hy vọng cuối cùng…')])
VL_DI = lambda x0, x1, t0, t1: dict(hd='di', tu=[x0, 0], den=[x1, 0], t0=t0, t1=t1)
shot('s33', dai=3.6, **KL, nv=dict(vl=dict(ma=VL, hd=[VL_DI(0.2, 1.7, 0, 0.8), dung([1.7, 0], 90, t0=0.8), VL_DI(1.7, 2.5, 2.4, 3.2), dung([2.5, 0], 90, t0=3.2)], nhin=[[0, [5.9, 1.2, 0]], [0.9, [1.7, 0, 0.3]], [2.2, [5.9, 1.2, 0]]], bieucam=[[0.9, dict(surprised=0.6)], [1.8, dict(happy=0.3, surprised=0.3)]])),
     may=[dict(t=0, vi=[1.5, 1.0, 4.2], nhin=[1.6, 0.8, 0], fov=40)])
shot('s34', dai=3.0, **KL, nv=dict(klc=dict(ma=KLC, hd=[dung([1.4, -1.8], -20, 'sau'), dict(hd='tu-the', t0=0.6, vi=[1.4, -1.8], huong=-20, tay='sau', p=dict(spine=[0.25, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam=[[0.3, dict(surprised=0.5)], [1.0, dict(happy=0.3)]]), vl=dict(ma=VL, hd=[dung([2.5, 0], 90)])),
     may=[dict(t=0, vi=dict(nv='klc', bo='dau', goc=-40, xa=1.0), nhin=dict(nv='klc', bo='dau', lech=[0, -0.1, 0]), fov=32)],
     thoai=[dict(vai='tsh', nv='klc', at=0.3, text='Ồ? Đừng do dự — cứ đi vào! Vào được nhà, được kiếm linh công nhận, thì dù hai vòng trước trượt cả — cũng được nhận làm đệ tử chân chính!')])
shot('s35', dai=2.0, **KL, nv=dict(a=dict(ma='thi-sinh-2', hd=[dung([-6.2, -0.8], 90, 'khoanh')], nhin=[[0, [2.5, 1.2, 0]]], bieucam_co=dict(angry=0.6)), b=dict(ma='thi-sinh-4', hd=[dung([-6.8, -0.5], 70)], nhin=[[0, 'nv:a']], bieucam_co=dict(angry=0.4))), hu=[HANG((0, 1, 2, 3, 4))],
     may=[dict(t=0, vi=[-4.5, 1.5, 2.4], nhin=[-6.5, 1.3, -0.6], fov=36)])
shot('s36', dai=2.6, **KL, nv=dict(vl=dict(ma=VL, hd=[dung([2.5, 0], 90)], nhin=[[0, [5.9, 1.2, 0]]], gat=[[1.6, 0.15]], bieucam=[[0, dict(sad=0.2)], [1.4, dict(angry=0.3)]])), may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=15, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)], am=dict(sfx=[['tim', 0, 0.4, 2.6]]))
shot('s37', dai=3.0, **KL, nv=dict(vl=dict(ma=VL, hd=[VL_DI(2.5, 3.2, 0, 0.9), dung([3.2, 0], 90, t0=0.9), VL_DI(3.2, 3.6, 1.5, 2.2), dung([3.6, 0], 90, t0=2.2)]), klc=KLC0), hu=[HANG()],
     may=[dict(t=0, vi=[0, 1.6, 7], nhin=[3, 1.0, 0], fov=40)])
shot('s38', dai=2.4, **KL, nv=dict(vl=dict(ma=VL, hd=[dict(hd='bi-day', vi=[3.6, 0], den=[-4.6, -0.3], huong=90, bay=1.1, cao=1.0)])), hu=[dict(loai='song-khi', vi=[5.9, 0, 0], tu=0.05)],
     may=[dict(t=0, vi=[0, 1.6, 8.5], nhin=[0, 1.0, 0], fov=46)], hk=dict(rung=[[0.1, 0.3]], loe=[[0.08, 0.35]], tan_anh=[[0.1, 1.0]]), am=dict(sfx=[['vut', 0.05, 0.7, 1.2], ['trong', 0.05, 0.5], ['cop', 1.2, 0.4]]))
shot('s39', dai=2.6, **KL, nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-4.6, -0.3], huong=90)]), a=dict(ma='thi-sinh-2', hd=[dung([-5.8, -1.2], 60, 'khoanh')], nhin=[[0, 'nv:vl']], bieucam=[[0.8, dict(happy=0.6)]]), b=dict(ma='thi-sinh-1', hd=[dung([-6.2, 0.2], 80)], nhin=[[0, 'nv:vl']], bieucam=[[0.5, dict(happy=0.4)]])),
     may=[dict(t=0, vi=[-3.6, 1.7, 2.5], nhin=[-5.2, 0.8, -0.3], fov=38)])
shot('s40', dai=3.4, **KL, nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-4.6, -0.3], huong=90)], nhin=[[0, [5, 0.5, 0]]], bieucam_co=dict(sad=0.8, happy=0.2))),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=0, xa=0.9, cao=0.05), nhin=dict(nv='vl', bo='dau'), fov=30)], thoai=[dict(vai='tsh', at=1.0, text='Không hợp lệ. Kế tiếp.')], hk=dict(loc='saturate(0.6)'))
shot('s41', dai=3.4, **KL, nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-4.6, -0.3], huong=-90)]), klc=KLC0, ts=bi_day('thi-sinh-3', 0.4, vi0=(-1.6, 0.4))), hu=[HANG((0, 1, 2, 3, 4, 5))],
     may=[dict(t=0, vi=[-14, 3, 8], nhin=[1, 1, 0], fov=40)], thoai=[dict(vai='dan', at=0.4, text='Mười một người — không một ai hợp lệ.')], am=dict(nhac='buon', nhac_to=0.4))
S[-1]['hu'].append(dict(loai='song-khi', vi=[5.9, 0, 0], tu=1.75))
shot('s42', dai=4.0, boicanh='dai-trach', gio='chieu', hu=[dict(loai='nguoi', vi=[[x, z, (0 if z < 0 else 180)] for x in range(-6, 7, 2) for z in (-1.2, 1.2)]), dict(loai='ban', vi=[-3, 0, 0], w=1.6, d=0.9), dict(loai='ban', vi=[3, 0, 0], w=1.6, d=0.9), dict(loai='den-long', vi=[-2, 3.2, 1.5]), dict(loai='den-long', vi=[2, 3.2, 1.5])],
     may=[dict(t=0, vi=[0, 3.2, 6.8], nhin=[0, 1.0, -1], fov=48)], hk=dict(fade_ra=0.5), chu=[dict(text='Tập sau: Thế lợi', kieu='nho', y=0.82, tu=1.5, den=4.0)],
     thoai=[dict(vai='dan', at=0.3, text='Trong khi đó, ở đại trạch họ Vương… tiệc mừng đã bày sẵn.')], am=dict(nen=[['dam-dong', 0.2]], nhac='le-hoi', nhac_to=0.4))

# Vương Lâm theo đoạn: áo rách (máu) / áo ký danh xám — bản biến thể của Mac
BIEN = {'vuong-lam-15t-rach': ['s10', 's11', 's12', 's13', 's14', 's15', 's16', 's17', 's18', 's19', 's20', 's21', 's22', 's23', 's24', 's25']}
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
json.dump(dict(ma='tap-03', tieu_de='Tiên Nghịch — Tập 3: Vô tình', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
