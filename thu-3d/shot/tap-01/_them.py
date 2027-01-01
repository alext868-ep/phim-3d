# BẢN DÀI (5–6 phút): shot bổ sung cho Tập 1 — tình tiết truyện bị lược + cảnh thở + thoại giải thích.
# _viet.py gọi them(S, ...) trước khi ghi JSON; mỗi shot chèn ngay sau shot "sau".
VL, CHA, ME, CT, BC, VT, TT = 'vuong-lam-15t', 'cha', 'me', 'chu-tu', 'bac-ca', 'vuong-trac', 'tam-to'
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
SEAT = 0.42
G_T, G_NT, G_NP, G_D = [-0.95, SEAT, 0.6], [-0.32, SEAT, -0.05], [0.32, SEAT, -0.05], [0.95, SEAT, 0.6]

def them(S):
    L = []
    def chen(sau, ma, **k): k['ma'] = ma; L.append((sau, k))
    # --- đường làng chiều: gia cảnh, người làng ---
    VL_DA = dict(ma=VL, hd=[ngoi([0, 0.42, 1.5], 25, 'sach-dui')], cam=[['sach', 'leftHand', dict(pos=[0.06, -0.02, 0.05], rot=[0, 0, 1.5])]], gio_toc=[0.6, 0, 0.3])
    chen('s02b', 's02c', dai=6.0, boicanh='duong-lang', gio='chieu', nv=dict(vl={**VL_DA, 'nhin': [[0, [0.2, 0.5, 2.0]]]}),
         may=[dict(t=0, vi=[1.6, 1.1, 3.4], nhin=[0.1, 0.8, 1.5], fov=34)],
         thoai=[dict(vai='dan', at=0.3, text='Nhà cậu làm nghề mộc, khá giả nhất nhì trong làng. Cha mẹ không bắt cậu ra đồng — chỉ mong cậu đọc sách, đỗ đạt, đổi đời cho cả nhà.')], am=dict(nen=[['gio', 0.12], ['chim', 0.06]]))
    chen('s02c', 's02d', dai=6.0, boicanh='duong-lang', gio='chieu', nv=dict(vl={**VL_DA, 'nhin': [[0, 'nv:nd']], 'bieucam': [[1.5, dict(happy=0.6)]]},
         nd=dict(ma='dan-lang-1', hd=[dict(hd='di', tu=[-4.5, 0.3], den=[-1.4, 0.6], t0=0, t1=2.4, tay='cam'), dung([-1.4, 0.6], 60, 'vay', t0=2.4)], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.6)]])),
         may=[dict(t=0, vi=[-0.6, 1.3, 4.4], nhin=[-0.8, 1.0, 1.0], fov=38)],
         thoai=[dict(vai='dl2', nv='nd', at=1.2, to=1.2, text='Thiết Trụ! Lại ngồi mơ màng đấy à? Về ăn cơm đi kẻo mẹ mày ra tận đây tìm!'), dict(vai='vl', nv='vl', text='Dạ, cháu về ngay đây chú!')], am=dict(nen=[['gio', 0.1]]))
    chen('s03b', 's03c', dai=6.0, boicanh='duong-lang', gio='chang-vang', nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[1.5, 2.5], den=[-4.5, 4.0], t0=0, t1=6.0, tay='om-sach')], cam=[['sach', 'leftHand', dict(pos=[0.02, 0.02, 0.06], rot=[1.4, 0, 0])]], nhin=[[3.5, [20, 4, -20]]])),
         may=[dict(t=0, vi=[-3.0, 1.2, 8.0], nhin=[-1.0, 1.0, 3.0], fov=40)], thoai=[dict(vai='dan', at=0.4, text='Con đường mòn dẫn vào núi ấy… cậu đã nhìn nó suốt mười lăm năm, mà chưa một lần bước qua.')], am=dict(nen=[['gio', 0.12]], nhac='lang', nhac_to=0.4))
    # --- sân nhà: đáp lời cha, mẹ gọi ăn ---
    CHA_SAU = dict(ma=CHA, hd=[dict(hd='tu-the', vi=[3.6, -1.45], huong=0, p=dict(handR=[-0.12, 1.2, 0.5], elbowR=[-0.5, -0.5, -0.2], fingR='cam'))], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.25)]], nhin=[[0, 'nv:vl']])
    VL_SAN = dict(ma=VL, hd=[dung([4.1, 0.45], 200, 'om-sach')], nhin=[[0, 'nv:cha']], cam=[['sach', 'leftHand', dict(pos=[0.02, 0.02, 0.06], rot=[1.4, 0, 0])]])
    chen('s04b', 's04c', dai=6.0, boicanh='nha-vuong', gio='chang-vang', nv=dict(vl={**VL_SAN, 'gat': [[0.6, 0.15]], 'bieucam': [[0.4, dict(happy=0.4)]]}, cha={**CHA_SAU, 'bieucam': [[3.6, dict(happy=0.4)]], 'gat': [[3.8, 0.12]]}),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-30, xa=1.0), nhin=dict(nv='vl', bo='dau', lech=[0, -0.08, 0]), fov=32)],
         thoai=[dict(vai='vl', nv='vl', at=0.3, text='Con biết rồi cha. Sách thầy đồ cho, con học gần thuộc hết rồi.')], am=dict(nen=[['gio', 0.08]]))
    chen('s04c', 's04d', dai=5.0, boicanh='nha-vuong', gio='chang-vang', nv=dict(me=dict(ma=ME, hd=[dung([-0.6, -2.3], 60, 'vay')], nhin=[[0, [3.8, 1.2, -0.5]]], bieucam=[[0, dict(happy=0.7)]]), cha=CHA_SAU, vl=VL_SAN),
         may=[dict(t=0, vi=[1.8, 1.6, 3.2], nhin=[1.6, 1.1, -1.2], fov=42)],
         thoai=[dict(vai='me', nv='me', at=0.3, to=1.2, text='Hai cha con vào ăn cơm đi! Hôm nay mẹ có làm thịt đấy.')], am=dict(nen=[['gio', 0.08]], sfx=[['bat-dua', 1.0, 0.2, 2.0]]))
    # --- bữa cơm: cha đoán chú Tư tới ---
    BAN = dict(ma=CHA, hd=[ngoi(G_T, 90, 'tau-nghi')], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.2)]])
    chen('s05b', 's05c', dai=4.5, boicanh='nha-vuong', gio='dem', nv=dict(cha={**BAN, 'hd': [ngoi(G_T, 90, 'tau-nghi', dung_day=1.2)], 'nhin': [[0, [10, 1.2, 1.5]]], 'bieucam': [[0.6, dict(happy=0.6)]]},
         me=dict(ma=ME, hd=[ngoi(G_NT, 0, 'an')], nhin=[[0, [10, 1.2, 1.5]]], cam=[['dua', 'rightHand'], ['bat', 'leftHand', dict(pos=[0.05, 0.02, 0.04])]])),
         may=[dict(t=0, vi=[-0.2, 1.3, 2.4], nhin=[-0.6, 1.0, 0.4], fov=38)], thoai=[dict(vai='cha', nv='cha', at=0.4, text='Chắc lão Tứ tới rồi. Bà nó, thêm đôi đũa!')], am=dict(nen=[['de', 0.1]], sfx=[['vo-ngua', 0, 0.25, 1.5]]))
    # --- rượu, chú Tư báo tin kỹ hơn ---
    CT_NGOI = dict(ma=CT, hd=[ngoi(G_D, -90, 'ban')])
    BAN2 = dict(ma=CHA, hd=[ngoi(G_T, 90, 'chen')], cam=[['chen', 'rightHand']])
    chen('s07b', 's07c', dai=6.5, boicanh='nha-vuong', gio='dem', hu=[dict(loai='vat', ten='chen', vi=[0.6, 0.78, 0.55])],
         nv=dict(cha={**BAN2, 'nhin': [[0, 'nv:ct']], 'bieucam': [[0, dict(happy=0.6)]]}, ct={**CT_NGOI, 'hd': [ngoi(G_D, -90, 'chen')], 'cam': [['chen', 'rightHand']], 'nhin': [[0, 'nv:cha']], 'bieucam': [[3.4, dict(happy=0.0)]]}),
         may=[dict(t=0, vi=[0.0, 1.35, 2.4], nhin=[0.0, 1.05, 0.6], fov=38)],
         thoai=[dict(vai='cha', nv='cha', at=0.3, text='Lão Tứ, đường xa vất vả. Uống chén rượu cho ấm bụng đã.'), dict(vai='ct', nv='ct', text='Nhị ca, hôm nay em tới là có chuyện lớn.')], am=dict(nen=[['de', 0.08]], sfx=[['go', 0.4, 0.15]]))
    chen('s08b', 's08c', dai=8.0, boicanh='nha-vuong', gio='dem', nv=dict(ct={**CT_NGOI, 'nhin': [[0, 'nv:cha'], [3.0, 'nv:vl']]}, vl=dict(ma=VL, hd=[ngoi(G_NP, 0, 'om-sach')], nhin=[[0, 'nv:ct']], cam=[['hai-sach', 'leftHand', dict(pos=[-0.04, 0.02, 0.07], rot=[0.2, 0, 1.5])]]), cha={**BAN2, 'nhin': [[0, 'nv:ct']]}),
         may=[dict(t=0, vi=[1.9, 1.3, 1.6], nhin=[0.6, 1.05, 0.3], fov=38)],
         thoai=[dict(vai='ct', nv='ct', at=0.3, text='Hằng Nhạc Phái là môn phái tiên nhân trên núi cao, mấy năm mới mở cửa thu đệ tử một lần. Gia tộc họ Vương ta được ba suất tiến cử — em giữ một suất.')], am=dict(nen=[['de', 0.06]], nhac='im'))
    # --- tiên nhân có thật, cha mẹ định lạy ---
    chen('s10c', 's10d', dai=7.5, boicanh='nha-vuong', gio='dem', nv=dict(me=dict(ma=ME, hd=[ngoi(G_NT, 0, 'an')], nhin=[[0, 'nv:ct']], bieucam=[[0, dict(surprised=0.6)]], cam=[['dua', 'rightHand']]), ct={**CT_NGOI, 'nhin': [[0, 'nv:me'], [2.6, [5, 8, -5]]], 'bieucam': [[2.6, dict(happy=0.3)]]}),
         may=[dict(t=0, vi=[0.6, 1.3, 2.3], nhin=[0.4, 1.1, 0.2], fov=38)],
         thoai=[dict(vai='me', nv='me', at=0.3, text='Tiên nhân… trên đời thật có tiên nhân sao chú?'), dict(vai='ct', nv='ct', text='Em từng thấy tận mắt, nhị tẩu ạ. Một người áo trắng, đạp kiếm bay vút qua đỉnh núi.')], am=dict(nen=[['de', 0.06]], sfx=[['huyen-ao', 3.0, 0.2, 2.5]]))
    chen('s10d', 's10e', dai=7.0, boicanh='nha-vuong', gio='dem',
         nv=dict(cha=dict(ma=CHA, hd=[ngoi(G_T, 90, 'dui', dung_day=0.2), dict(hd='quy', t0=1.3, vi=[-0.2, 1.35], huong=90, quy=0.5)], nhin=[[0, 'nv:ct']], bieucam=[[0, dict(sad=0.4, happy=0.3)]]),
                 me=dict(ma=ME, hd=[ngoi(G_NT, 0, 'dui', dung_day=0.3), dict(hd='quy', t0=1.5, vi=[0.2, 1.55], huong=80, quy=0.5)], nhin=[[0, 'nv:ct']]),
                 ct=dict(ma=CT, hd=[ngoi(G_D, -90, 'ban', dung_day=1.6), dict(hd='trao', t0=2.6, vi=[0.75, 1.3], huong=-90, cui=0.4)], nhin=[[0, 'nv:cha']], bieucam=[[1.8, dict(surprised=0.5)]])),
         may=[dict(t=0, vi=[0.3, 1.5, 4.2], nhin=[0.2, 0.9, 1.0], fov=42)],
         thoai=[dict(vai='ct', nv='ct', at=2.6, text='Nhị ca, nhị tẩu, đừng! Thiết Trụ cũng là cháu ruột của em mà!')], am=dict(nen=[['de', 0.06]]))
    # --- đêm: cha và chú Tư uống rượu ---
    DEM2 = dict(cha=dict(ma=CHA, hd=[ngoi(G_T, 90, 'chen')], cam=[['chen', 'rightHand']], nhin=[[0, 'nv:ct']], bieucam=[[0, dict(sad=0.3)]]), ct=dict(ma=CT, hd=[ngoi(G_D, -90, 'chen')], cam=[['chen', 'rightHand']], nhin=[[0, 'nv:cha']]))
    chen('s12', 's12b', dai=8.0, boicanh='nha-vuong', gio='dem', bc=dict(bat=False), nv=DEM2, may=[dict(t=0, vi=[0.0, 1.4, 2.6], nhin=[0.0, 1.0, 0.6], fov=38)],
         thoai=[dict(vai='ct', nv='ct', at=0.4, text='Năm đó nhị ca bị đuổi khỏi đại trạch, em còn nhỏ, chẳng giúp được gì. Lần này… coi như em trả món nợ ấy.')], am=dict(nen=[['de', 0.12]], nhac='em', nhac_to=0.3))
    chen('s12b', 's12c', dai=5.5, boicanh='nha-vuong', gio='dem', bc=dict(bat=False), nv={**DEM2, 'cha': {**DEM2['cha'], 'hd': [ngoi(G_T, 90, 'chen', p=dict(handR=[-0.2, 0.98, 0.42], fingR='cam'))], 'bieucam': [[0, dict(sad=0.5, happy=0.2)]]}},
         may=[dict(t=0, vi=dict(nv='cha', bo='dau', goc=30, xa=0.9), nhin=dict(nv='cha', bo='dau'), fov=32)],
         thoai=[dict(vai='cha', nv='cha', at=0.4, text='Lão Tứ… anh chẳng biết nói gì hơn. Cạn chén này!')], am=dict(nen=[['de', 0.12]], sfx=[['go', 3.6, 0.2]]))
    # --- mười dặm tám xã, đáp lễ, thầy đồ ---
    KHACH = [dict(loai='dam-nguoi', tam=[11.2, -2.5], n=16, r=2.6, dx=0.6, dz=1.6, huong=-90)]
    chen('s13b', 's13c', dai=6.5, boicanh='nha-vuong', gio='sang', hu=KHACH, may=[dict(t=0, vi=[16, 3.5, 6], nhin=[10, 0.8, -1], fov=44)],
         thoai=[dict(vai='dan', at=0.3, text='Chỉ vài ngày, tin lan khắp mười dặm tám xã. Người mang gà, kẻ xách rượu — ai cũng muốn được thơm lây nhà họ Vương.')], am=dict(nen=[['dam-dong', 0.25], ['chim', 0.06]], nhac='lang', nhac_to=0.4))
    chen('s13c', 's13d', dai=6.0, boicanh='nha-vuong', gio='sang', hu=KHACH,
         nv=dict(cha=dict(ma=CHA, hd=[dict(hd='trao', vi=[9.6, 1.2], huong=90, cui=0.3)], cam=[['qua', 'leftHand', dict(pos=[0.02, 0.0, 0.08])]], nhin=[[0, 'nv:k']], bieucam=[[0, dict(happy=0.7)]]),
                 k=dict(ma='dan-lang-2', hd=[dung([10.5, 1.2], -90, 'chap', cui=0.3)], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(happy=0.7)]])),
         may=[dict(t=0, vi=[10.0, 1.4, 3.6], nhin=[10.0, 1.2, 1.2], fov=38)],
         thoai=[dict(vai='cha', nv='cha', at=0.4, text='Có chút quà mọn, bà con cầm về cho con cháu. Nhà tôi đội ơn cả làng!')], am=dict(nen=[['dam-dong', 0.2]]))
    chen('s13d', 's13e', dai=7.0, boicanh='nha-vuong', gio='sang', hu=KHACH,
         nv=dict(td=dict(ma='thay-do', hd=[dict(hd='di', tu=[12.5, -1.5], den=[10.4, 0.6], t0=0, t1=2.0, tay='sau'), dung([10.4, 0.6], -100, 'sau', t0=2.0, p=dict(head=[-0.15, 0, 0]))], nhin=[[0, [5, 1.5, 1.5]]], bieucam=[[2.0, dict(happy=0.7)]]),
                 cha=dict(ma=CHA, hd=[dung([9.4, 1.2], 80, 'chap')], nhin=[[0, 'nv:td']], bieucam=[[0, dict(happy=0.4, surprised=0.2)]])),
         may=[dict(t=0, vi=[12.2, 1.5, 3.9], nhin=[9.9, 1.3, 0.9], fov=40)],
         thoai=[dict(vai='gia', nv='td', at=2.0, text='Lão phu dạy Thiết Trụ từ thuở bé, sớm biết thằng bé có tiền đồ! Tiên nhân chọn nó — cũng là phúc của lão phu!')], am=dict(nen=[['dam-dong', 0.2]], sfx=[['cuoi-xa', 5.0, 0.3, 1.5]]))
    chen('s13e', 's13f', dai=5.5, boicanh='nha-vuong', gio='sang',
         nv=dict(me=dict(ma=ME, hd=[dung([7.5, 1.9], 100, 'chap', p=dict(spine=[0.1, 0, 0.15]))], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.8)]]), vl=dict(ma=VL, hd=[dict(hd='gai-dau', vi=[7.9, 2.2], huong=-100)], nhin=[[0, 'nv:me']])),
         may=[dict(t=0, vi=[7.7, 1.45, 3.5], nhin=[7.7, 1.35, 2.0], fov=36)],
         thoai=[dict(vai='me', nv='me', at=0.3, to=0.7, text='Thầy ấy ngày trước còn chê con ngốc nhất lớp đấy, nhớ không?')], am=dict(nen=[['dam-dong', 0.15]]))
    # --- quảng trường: Tam tổ phụ, cha nâng chén ---
    chen('s14', 's14b', dai=7.0, boicanh='quang-truong', gio='chieu',
         nv=dict(tt=dict(ma=TT, hd=[dung([3.5, 3.0], -100, 'cam')], cam=[['gay', 'rightHand']], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(happy=0.3)]]),
                 cha=dict(ma=CHA, hd=[dung([2.3, 3.1], 80, 'chap', cui=0.45)], nhin=[[0, 'nv:tt']], bieucam=[[0, dict(happy=0.5)]])),
         may=[dict(t=0, vi=[2.9, 1.5, 5.6], nhin=[2.9, 1.2, 3.0], fov=38)],
         thoai=[dict(vai='gia', nv='tt', at=0.3, text='Lão nhị… nhà chú có phúc, có phúc lắm.'), dict(vai='cha', nv='cha', text='Tam tổ phụ, mời người lên ghế trên!')], am=dict(nen=[['dam-dong', 0.3]], nhac='le-hoi', nhac_to=0.45))
    chen('s19c', 's19d', dai=8.5, boicanh='quang-truong', gio='chang-vang',
         nv=dict(cha=dict(ma=CHA, hd=[dung([0, 0.6], 0, 'cam', p=dict(handR=[-0.15, 1.35, 0.35], fingR='cam', elbowR=[-0.6, -0.4, 0]))], cam=[['chen', 'rightHand']], nhin=[[0, [0, 1.5, 6]]], bieucam=[[0, dict(happy=0.6, sad=0.2)]])),
         may=[dict(t=0, vi=[0.4, 1.2, 4.2], nhin=[0, 1.5, 0.6], fov=40)],
         thoai=[dict(vai='cha', nv='cha', at=0.4, text='Bà con họ hàng! Vương Thiên Thuỷ tôi cả đời đẽo gỗ, chưa từng được ngẩng mặt. Hôm nay… xin kính mọi người một chén!')],
         am=dict(nen=[['dam-dong', 0.25]], sfx=[['cuoi-xa', 7.0, 0.5, 1.5]], nhac='le-hoi', nhac_to=0.45))
    # --- đêm cuối: mẹ soạn tay nải; sáng: lạy cha mẹ ---
    chen('s21a', 's21c', dai=6.5, boicanh='trong-nha', gio='dem', bc=dict(den=True),
         nv=dict(me=dict(ma=ME, hd=[ngoi([-0.6, 0.5, -1.2], 90, 'sach-dui')], cam=[['tay-nai', 'leftHand', dict(pos=[0.05, -0.02, 0.1])]], nhin=[[0, [-0.3, 0.6, -1.2]]], bieucam=[[0, dict(sad=0.6)], [3.5, dict(sad=0.8, blink=0.6)]])),
         may=[dict(t=0, vi=[0.8, 1.2, 0.3], nhin=[-0.6, 0.8, -1.2], fov=40)], thoai=[dict(vai='dan', at=0.5, text='Đêm cuối cùng ở nhà, mẹ cậu thức trắng. Từng chiếc áo, từng củ khoai… được gói thật chặt.')], am=dict(nen=[['de', 0.12]], nhac='buon', nhac_to=0.35))
    chen('s22c', 's22d', dai=7.5, boicanh='nha-vuong', gio='sang-suong',
         nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[7.7, 2.1], huong=-100, quy=0.5, lay=1.2, giu=1.6)], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, -0.08, 0.05])]]),
                 cha=dict(ma=CHA, hd=[dung([6.8, 2.5], 80, 'cam')], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.2)]], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(sad=0.5)]]),
                 me=dict(ma=ME, hd=[dung([6.9, 1.6], 80, 'lau-mat')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(sad=0.8)]])),
         may=[dict(t=0, vi=[7.6, 1.1, 4.4], nhin=[7.2, 0.8, 2.0], fov=40)],
         thoai=[dict(vai='vl', nv='vl', at=0.4, text='Cha, mẹ, con đi đây. Cha mẹ ở nhà giữ gìn sức khoẻ… đợi con về.')], am=dict(sfx=[['cop', 2.0, 0.25]], nhac='buon', nhac_to=0.4))
    # --- trên xe với chú Tư ---
    XE_NUI = dict(loai='xe-ngua', ten='xe', duong=[[0, -4, 20, 90], [10, 34, 20, 90]])
    VL_XE = dict(ma=VL, theo='xe', hd=[ngoi([0.25, 0.9, -0.2], -90, 'dui', p=dict(handL=[0.12, 0.9, 0.35], fingL='fist'))], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, -0.08, 0.05])]], gio_toc=[-1.2, 0, 0])
    CT_XE = dict(ma=CT, theo='xe', hd=[ngoi([0, 0.98, 1.0], 0, 'ban', p=dict(head=[0, -0.6, 0]))], nhin=[[0, 'nv:vl']])
    chen('s24b', 's24d', dai=9.0, boicanh='duong-lang', gio='sang', hu=[XE_NUI], nv=dict(ct={**CT_XE, 'bieucam': [[4.5, dict(happy=0.8)]]}, vl={**VL_XE, 'nhin': [[0, 'nv:ct']], 'bieucam': [[2.0, dict(happy=0.3, sad=0.2)]]}),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-70, xa=1.6, cao=0.1), nhin=dict(nv='vl', bo='dau', lech=[0, -0.1, 0]), fov=40)],
         thoai=[dict(vai='ct', nv='ct', at=0.3, text='Thiết Trụ, sợ không?'), dict(vai='vl', nv='vl', text='Dạ… hơi hơi ạ.'), dict(vai='ct', nv='ct', text='Đàn ông con trai, sợ gì! Tới Hằng Nhạc, nhớ đứng cho thẳng lưng.')],
         am=dict(sfx=[['vo-ngua', 0, 0.2, 9], ['banh-xe', 0, 0.2, 9]], nhac='lang', nhac_to=0.35))
    chen('s24d', 's24e', dai=6.5, boicanh='duong-lang', gio='sang', hu=[XE_NUI], nv=dict(vl={**VL_XE, 'nhin': [[0, [40, 6, -10]]], 'bieucam': [[0, dict(happy=0.3)]]}, ct=CT_XE),
         may=[dict(t=0, vi=[10, 2.4, 14], nhin=[8, 1.5, 20], fov=44)],
         thoai=[dict(vai='dan', at=0.4, text='Con đường ngày nào cậu chỉ dám nhìn từ xa… giờ cậu đang đi trên chính nó.')], am=dict(sfx=[['vo-ngua', 0, 0.2, 7]], nhac='lang', nhac_to=0.4))

    chen('s17', 's17b', dai=5.5, boicanh='dau-lang', gio='chieu', nv=dict(cha=dict(ma=CHA, hd=[dung([0.6, 4.8], 90, 'chap')], nhin=[[0, 'nv:bc'], [2.6, [0, 0.5, 6]]], bieucam=[[0, dict(sad=0.4)], [2.6, dict(sad=0.6, angry=0.2)]]), bc=dict(ma=BC, hd=[dung([2.6, 4.8], -100, 'sau')])),
         may=[dict(t=0, vi=dict(nv='cha', bo='dau', goc=35, xa=0.9), nhin=dict(nv='cha', bo='dau'), fov=30)], am=dict(nen=[['dam-dong', 0.12]], nhac='cang', nhac_to=0.3))
    chen('s20b', 's20c', dai=6.5, boicanh='quang-truong', gio='dem', bc=dict(vang=True), tat_den=[-3.0, 5.5],
         nv=dict(vl=dict(ma=VL, hd=[dung([0, -3.4], 10, 'nam-tay')], nhin=[[0, [0, 3.5, -1.5]], [3.0, [4.5, 1.3, -8.5]]], bieucam_co=dict(angry=0.35))),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=1.1), nhin=dict(nv='vl', bo='dau'), fov=32)], thoai=[dict(vai='vl', at=1.6, nghi=True, text='Số của ta… không phải do ngươi định.')], am=dict(nen=[['de', 0.1]], nhac='tram', nhac_to=0.4))

    for sau, k in L:
        i = [s['ma'] for s in S].index(sau); j = i + 1
        while j < len(S) and S[j].get('_them_sau') == sau: j += 1
        k['_them_sau'] = sau; S.insert(j, k)
    for s in S: s.pop('_them_sau', None)
