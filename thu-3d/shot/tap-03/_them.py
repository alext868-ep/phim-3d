# BẢN DÀI (5–6 phút): shot bổ sung Tập 3 — ngày đêm trên bậc đá, người bỏ cuộc, tỉnh lại trên đỉnh, nữ đệ tử giải thích Kiếm Linh Các.
VL, VLR, TAM, MV, NDT, KLC = 'vuong-lam-15t', 'vuong-lam-15t-rach', 'tam-su-huynh', 'trung-nien-mat-vang', 'nu-de-tu', 'thanh-nien-kiem-linh-cac'
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
y = lambda x: round(round(x / 0.5) * 0.2 + 0.21, 3)
def leo(x0, x1, t0, t1, z=0.0, met=0, **k): return dict(hd='leo', tu=[x0, z, y(x0)], den=[x1, z, y(x1)], t0=t0, t1=t1, bac=0.2, met=met, **k)
def bo(x0, x1, t0, t1, z=0.0, **k): return dict(hd='bo', tu=[x0, z, y(x0)], den=[x1, z, y(x1)], t0=t0, t1=t1, met=True, **k)
BD = lambda gio='trua': dict(boicanh='bac-da', gio=gio)
KL = dict(boicanh='kiem-linh-cac', gio='may-xam')
HANG = lambda bo=(): dict(loai='nguoi', vi=[[-9 + i * 0.6, -1.2 + (i % 2) * 0.35, 90] for i in range(10) if i not in bo])

def them(S):
    L = []
    def chen(sau, ma, **k): k['ma'] = ma; L.append((sau, k))
    chen('s01', 's01b', dai=6.5, **BD(), nv={f'k{i}': dict(ma=f'thi-sinh-{1 + i % 4}', hd=[leo(3 + i * 3.0, 4.5 + i * 3.0, 0, 6.5, z=(i % 2) * 0.5 - 0.25, met=1)]) for i in range(6)},
         may=[dict(t=0, vi=[10, 12, 18], nhin=[14, 6, 0], fov=46)], thoai=[dict(vai='dan', at=0.4, text='Bậc đá Hằng Nhạc — hẹp, dốc, một bên vách núi, một bên vực mây không đáy. Mỗi bước trượt chân… là bỏ cuộc.')], am=dict(nen=[['gio', 0.18]], nhac='cang', nhac_to=0.3))
    chen('s04', 's04b', dai=6.0, **BD(), nv=dict(vl=dict(ma=VL, hd=[leo(10.8, 11.6, 0, 6.0, met=1)], bieucam=[[0, dict(sad=0.3, angry=0.3)]])),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-40, xa=0.9), nhin=dict(nv='vl', bo='dau'), fov=32)],
         thoai=[dict(vai='vl', at=0.5, nghi=True, text='Cha bảo không được thì cứ về… nhưng mình đã hứa với cha rồi.')], am=dict(nen=[['gio', 0.12]]))
    chen('s06', 's06b', dai=6.0, **BD(), nv=dict(vl=dict(ma=VL, hd=[leo(2.4, 3.2, 0, 6.0, met=1)], nhin=[[1.5, 'nv:k']]), k=dict(ma='thi-sinh-4', hd=[leo(1.0, 4.6, 0, 3.0, z=0.5), leo(4.6, 6.4, 3.0, 6.0, z=0.5)], nhin=[[1.0, 'nv:vl']], bieucam=[[1.0, dict(happy=0.5)]])),
         may=[dict(t=0, vi=[3.5, 3.0, 4.5], nhin=[3.0, 1.8, 0], fov=40)], thoai=[dict(vai='vh', nv='k', at=1.2, to=1.2, text='Tránh ra! Chậm như rùa thế thì về quê cày ruộng đi!')])
    chen('s07', 's07b', dai=6.0, **BD(), nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[15.5, 0.2], cao=y(15.5), huong=-160)], nhin=[[0, [0, 0, 2]], [2.5, [40, 17, 0]]], bieucam_co=dict(sad=0.4))),
         may=[dict(t=0, vi=[13.5, 7.5, 3.5], nhin=[15.5, 6.5, 0], fov=40)], thoai=[dict(vai='dan', at=0.4, text='Nửa ngày trôi qua. Ngoái lại — mới leo chưa tới một phần mười. Ngước lên — đỉnh núi vẫn mờ trong mây.')], am=dict(nen=[['gio', 0.12]]))
    chen('s07b', 's07c', dai=5.0, **BD('chieu'), nv=dict(vl=dict(ma=VL, hd=[leo(18, 19.5, 0, 5.0, met=1, chuky=1.6)])), may=[dict(t=0, vi=[12, 14, 16], nhin=[20, 8, 0], fov=44)],
         thoai=[dict(vai='dan', at=0.3, text='Mặt trời lên cao… rồi ngả dần về tây.')], am=dict(nen=[['gio', 0.12]], nhac='huyen', nhac_to=0.3))
    chen('s09', 's09b', dai=7.0, **BD('dem'), nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi', ghe=[21.0, y(21.0) + 0.05, 0.3], huong=-160, tay='om-sach', p=dict(spine=[0.5, 0, 0], head=[0.35, 0, 0]))], bieucam=[[0, dict(sad=0.5, blink=0.5)], [3.5, dict(blink=1)]])),
         may=[dict(t=0, vi=[19.0, 9.6, 3.0], nhin=[21.0, 8.6, 0.2], fov=40)], thoai=[dict(vai='vl', at=0.6, nghi=True, text='Lạnh quá… chợp mắt một chút thôi… một chút thôi.')], am=dict(nen=[['gio', 0.15], ['de', 0.06]], nhac='buon', nhac_to=0.3))
    chen('s09b', 's09c', dai=6.0, **BD('sang-suong'), nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi', ghe=[21.0, y(21.0) + 0.05, 0.3], huong=-160, tay='dui', dung_day=1.6), leo(21.0, 21.8, 3.2, 6.0, met=1.5, chuky=1.8)], bieucam=[[0, dict(blink=0.6)], [1.0, dict(blink=0, sad=0.4)]])),
         may=[dict(t=0, vi=[19.5, 9.8, 3.2], nhin=[21.2, 8.8, 0], fov=40)], thoai=[dict(vai='dan', at=0.3, text='Sáng ngày thứ hai. Đôi chân cứng đờ như gỗ — nhưng cậu vẫn đứng dậy.')], am=dict(nen=[['chim', 0.06], ['gio', 0.1]]))
    chen('s11', 's11b', dai=7.0, **BD('hoang-hon'), nv=dict(k=dict(ma='thi-sinh-3', hd=[dict(hd='ngoi-bet', vi=[27.5, 0.4], cao=y(27.5), huong=200)], an=[[0, False], [4.2, True]], bieucam_co=dict(sad=0.9, aa=0.4))),
         hu=[dict(loai='kiem-quang', a=[40, 25, -6], b=[27.6, y(27.6), 0.6], tu=2.2, den=3.0, co=0.5), dict(loai='truong-hong', a=[27.6, y(27.6) + 1, 0.6], b=[-10, 0, 10], tu=4.2, den=5.0, co=0.4)],
         may=[dict(t=0, vi=[25.0, 12.5, 4.0], nhin=[27.5, 11.2, 0.3], fov=40)], thoai=[dict(vai='dl1', nv='k', at=0.3, to=1.2, text='Tôi bỏ cuộc! Tôi không leo nổi nữa đâu!'), dict(vai='dan', at=5.0, text='Hai mươi lăm người bỏ cuộc — từng người một.')],
         am=dict(sfx=[['vut', 2.2, 0.3, 0.8], ['vut', 4.2, 0.3, 0.8]]))
    chen('s17', 's17b', dai=6.0, **BD('hoang-hon'), nv=dict(vl=dict(ma=VLR, hd=[bo(27.0, 27.4, 0, 6.0)], bieucam_co=dict(angry=0.5, sad=0.4))), hu=[dict(loai='vet-mau', a=[25, 0], b=[27.1, 0], n=8)],
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-50, xa=1.0, cao=0.1), nhin=dict(nv='vl', bo='dau'), fov=32)],
         thoai=[dict(vai='vt', at=0.4, vong=True, to=0.7, text='…mày không có cái số đó đâu.'), dict(vai='vl', at=3.2, nghi=True, text='Ta… không tin.')], am=dict(sfx=[['tim', 0, 0.4, 6]]))
    chen('s22', 's22b', dai=5.0, **BD('sang-suong'), nv=dict(vl=dict(ma=VLR, hd=[bo(39.8, 39.8, 0, 5.0)], khong_chop=True, bieucam_co=dict(surprised=0.6, sad=0.6))),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-20, xa=0.75), nhin=dict(nv='vl', bo='dau'), fov=28)], hk=dict(loc='saturate(0.6)'), am=dict(sfx=[['tim', 0, 0.5, 5]], nhac='im'))
    chen('s25', 's25b', dai=6.0, **BD('sang-suong'), nv=dict(d1=dict(ma='de-tu-hnp', hd=[dict(hd='tu-the', vi=[40.5, 0.5], cao=y(40.5), huong=-100, p=dict(spine=[0.7, 0, 0], handR=[-0.05, 0.55, 0.4], fingR='cam', drop=0.2))], cam=[['bat-thuoc', 'rightHand']]), vl=dict(ma=VLR, hd=[dict(hd='nam-ngat', t0=-2, vi=[39.8, 0], cao=y(39.8), huong=90)])),
         may=[dict(t=0, vi=[39.0, 17.0, 1.8], nhin=[40.0, 16.2, 0.2], fov=36)], thoai=[dict(vai='dan', at=0.4, text='Những người cố tới cuối được đưa lên đỉnh, đổ cho một bát thuốc tiên. Vết thương thịt da — lành nhanh lạ thường.')])
    # tỉnh lại trên đỉnh: nữ đệ tử
    VL_NAM = dict(ma=VLR, hd=[dict(hd='nam', vi=[47.5, 2.6], huong=90, cao=17.6)], nhin=[[0, 'nv:ndt']])
    NDT_DI = dict(ma=NDT, hd=[dict(hd='di', tu=[51, 4.5], den=[48.6, 3.2], t0=0, t1=1.6, cao=17.6), dung([48.6, 3.2], -120, 'sau', cao=17.6, t0=1.6)], nhin=[[0, 'nv:vl']], bieucam_co=dict(neutral=1))
    chen('s27', 's27b', dai=7.0, **BD('sang'), nv=dict(vl={**VL_NAM, 'bieucam': [[0, dict(blink=1)], [1.2, dict(blink=0, surprised=0.3)]]}, ndt=NDT_DI),
         hu=[dict(loai='nguoi', vi=[[46 + i * 0.7, -4.5, 180] for i in range(10)])], may=[dict(t=0, vi=[46.0, 19.2, 5.0], nhin=[48.0, 18.0, 2.6], fov=40)],
         thoai=[dict(vai='nu', nv='ndt', at=2.0, text='Tỉnh rồi à? Nằm yên đấy. Thuốc chưa ngấm hết đâu.')], am=dict(nen=[['gio', 0.1]], nhac='tram', nhac_to=0.3))
    VL_NGOI = dict(ma=VLR, hd=[dict(hd='ngoi-bet', vi=[47.6, 2.6], huong=60, cao=17.6)], nhin=[[0, 'nv:ndt']])
    NDT0 = dict(ma=NDT, hd=[dung([48.6, 3.2], -120, 'sau', cao=17.6)], nhin=[[0, 'nv:vl']], bieucam_co=dict(neutral=1))
    chen('s27b', 's27c', dai=9.0, **BD('sang'), nv=dict(vl={**VL_NGOI, 'bieucam': [[0, dict(sad=0.3)]]}, ndt=NDT0), may=[dict(t=0, vi=[46.2, 18.7, 4.6], nhin=[48.1, 18.3, 2.9], fov=38)],
         thoai=[dict(vai='vl', nv='vl', at=0.3, text='Sư tỷ… con có được ở lại không ạ?'), dict(vai='nu', nv='ndt', text='Ba ngày nữa tới Kiếm Linh Các. Trong đó có kiếm linh — kiếm linh chịu ai, người đó ở lại. Không chịu… thì về.')])
    chen('s27c', 's27d', dai=7.0, **BD('sang'), nv=dict(ndt={**NDT0, 'hd': [dung([48.6, 3.2], 90, 'sau', cao=17.6)], 'nhin': [[0, [60, 20, 3]]], 'bieucam_co': dict(sad=0.3)}),
         may=[dict(t=0, vi=dict(nv='ndt', bo='dau', goc=30, xa=1.0), nhin=dict(nv='ndt', bo='dau'), fov=32)],
         thoai=[dict(vai='dan', at=0.4, text='Cô từng qua chính kỳ thi này nhờ có gốc võ… gần mười năm rồi, vẫn chỉ là ký danh đệ tử.')], am=dict(nhac='buon', nhac_to=0.3))
    # Kiếm Linh Các
    KLC0 = dict(ma=KLC, hd=[dung([1.4, -1.8], -60, 'sau')], bieucam_co=dict(neutral=1))
    chen('s29', 's29b', dai=7.0, **KL, nv=dict(klc={**KLC0, 'hd': [dung([1.4, -1.8], -60, 'sau'), dict(hd='tu-the', t0=2.0, vi=[1.4, -1.8], huong=-60, p=dict(handR=[-0.4, 1.2, 0.35], fingR='sword', elbowR=[-0.6, -0.4, 0]))], 'nhin': [[0, [-6, 1.2, -1]], [2.0, [6, 1.2, 0]]]}),
         may=[dict(t=0, vi=[-0.8, 1.4, 1.6], nhin=[2.5, 1.2, -1.0], fov=40)],
         thoai=[dict(vai='tsh', nv='klc', at=0.3, text='Trong nhà có kiếm linh. Kẻ có duyên, kiếm linh cho bước vào. Không có duyên — một bước cũng đừng hòng.')])
    chen('s31', 's31b', dai=7.0, **KL, nv=dict(klc=KLC0, g=dict(ma='thi-sinh-3', hd=[dict(hd='di', tu=[-1.2, 0.4], den=[3.0, 0.4], t0=0, t1=2.6, chuky=1.3), dict(hd='tu-the', t0=2.6, vi=[3.0, 0.4], huong=90, p=dict(spine=[0.5, 0, 0], handL=[0.1, 1.3, 0.3], handR=[-0.1, 1.3, 0.3], drop=0.12)), dict(hd='bi-day', t0=4.4, vi=[3.0, 0.4], den=[-2.2, 0.6], huong=90, bay=0.7, cao=0.5)], bieucam=[[2.6, dict(sad=0.5, angry=0.4)]])),
         hu=[HANG((0, 1, 2, 3, 4, 5)), dict(loai='song-khi', vi=[5.9, 0, 0], tu=4.35)], may=[dict(t=0, vi=[0, 1.6, 8], nhin=[1.5, 1.0, 0], fov=42)],
         thoai=[dict(vai='tsh', nv='klc', at=2.8, text='Hai trượng. Cũng khá đấy.')], am=dict(sfx=[['vut', 4.35, 0.4, 0.7], ['cop', 5.1, 0.3]]))
    chen('s40', 's40b', dai=7.0, **KL, nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-bet', vi=[-4.6, -0.3], huong=90, dung_day=0.6), dict(hd='di', t0=1.6, tu=[-4.6, -0.3], den=[-9.0, 2.5], t1=7.0, chuky=1.4)], bieucam_co=dict(sad=0.6))),
         hu=[HANG()], may=[dict(t=0, vi=[-1.5, 1.6, 6], nhin=[-6, 1.0, 0.8], fov=42)], thoai=[dict(vai='dan', at=1.6, text='Ba lần thử — linh căn, nghị lực, kiếm linh. Cả ba lần, cánh cửa tiên đều đóng sập trước mặt cậu.')], am=dict(nhac='buon', nhac_to=0.35))
    chen('s41', 's41b', dai=7.0, **BD('hoang-hon'), nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi', ghe=[50.0, 17.6 + 0.42, 6.8], huong=0, tay='om-sach', p=dict(spine=[0.35, 0, 0]))], nhin=[[0, [50, 10, 40]]], bieucam_co=dict(sad=0.6))),
         may=[dict(t=0, vi=[49.0, 18.7, 4.5], nhin=[50.6, 18.2, 7.5], fov=38)], thoai=[dict(vai='vl', at=0.6, nghi=True, text='Về nhà… biết nhìn mặt cha mẹ thế nào đây? Cả họ… sẽ cười vào mặt cha.')], am=dict(nen=[['gio', 0.15]], nhac='buon', nhac_to=0.35))

    chen('s33', 's33b', dai=6.0, **KL, nv=dict(vl=dict(ma=VL, hd=[dung([2.5, 0], 90)], nhin=[[0, [2.5, 0, 0.6]], [2.0, [5.9, 1.2, 0]]], khong_chop=True, bieucam=[[0, dict(surprised=0.7)], [2.6, dict(happy=0.4, surprised=0.3)]])),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=10, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)], thoai=[dict(vai='vl', at=0.5, nghi=True, text='Mình… bước qua được? Năm trượng… mình qua được rồi!')], am=dict(sfx=[['tim', 0, 0.4, 6]]))
    chen('s37', 's37b', dai=5.0, **KL, nv=dict(a=dict(ma='thi-sinh-2', hd=[dung([-6.2, -0.8], 90, 'khoanh')], nhin=[[0, [3.6, 1.2, 0]]], bieucam_co=dict(surprised=0.6)), b=dict(ma='thi-sinh-4', hd=[dung([-6.8, -0.5], 80)], nhin=[[0, [3.6, 1.2, 0]]], bieucam_co=dict(surprised=0.5)), c=dict(ma='thi-sinh-1', hd=[dung([-5.6, 0.3], 100, 'nam-tay')], nhin=[[0, [3.6, 1.2, 0]]], bieucam_co=dict(surprised=0.4))),
         hu=[HANG((0, 1, 2, 3, 4, 5))], may=[dict(t=0, vi=[-4.2, 1.5, 2.6], nhin=[-6.2, 1.3, -0.4], fov=38)], am=dict(sfx=[['tim', 0, 0.5, 5]], nhac='im'))
    chen('s39', 's39b', dai=6.0, **KL, nv=dict(a=dict(ma='thi-sinh-2', hd=[dung([-5.8, -1.2], 60, 'khoanh')], nhin=[[0, [-4.6, 0.4, -0.3]]], bieucam_co=dict(happy=0.5, angry=0.3)), b=dict(ma='thi-sinh-4', hd=[dict(hd='tu-the', vi=[-6.3, -0.9], huong=70, tay='sau', p=dict(spine=[0.12, 0.2, 0.1]))], nhin=[[0, 'nv:a']], bieucam_co=dict(happy=0.4))),
         may=[dict(t=0, vi=[-4.6, 1.5, 1.2], nhin=[-6.0, 1.3, -1.0], fov=36)], thoai=[dict(vai='dl2', nv='b', at=0.3, to=1.3, text='Tưởng thế nào… rốt cuộc cũng chỉ đến thế.'), dict(vai='vh', nv='a', to=0.9, text='Đồ nhà quê mà đòi kiếm linh chọn.')])

    for sau, k in L:
        i = [s['ma'] for s in S].index(sau); j = i + 1
        while j < len(S) and S[j].get('_them_sau') == sau: j += 1
        k['_them_sau'] = sau; S.insert(j, k)
    for s in S: s.pop('_them_sau', None)
