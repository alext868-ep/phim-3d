# BẢN DÀI (5–6 phút): shot bổ sung Tập 5 — lá thư, đêm trong rừng, những ngày mắc kẹt trong hang, thử sương hạt châu.
VL, VLR, CHA, ME, CT = 'vuong-lam-15t', 'vuong-lam-15t-rach', 'cha', 'me', 'chu-tu'
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
XE = dict(boicanh='trong-xe', gio='dem')
HANG = lambda gio='sang', **bc: dict(boicanh='hang', gio=gio, bc=bc)
HAT = dict(loai='vat', ten='hat-chau', vi=[-1.05, 0.05, 1.15])
TAY = lambda v: [[0, v]]

def them(S):
    L = []
    def chen(sau, ma, **k): k['ma'] = ma; L.append((sau, k))
    CHA_XE = dict(ma=CHA, hd=[ngoi([-0.45, 0.92, -0.85], 0, 'tau-nghi')], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.0, lua=0.0)]])
    chen('s10', 's10b', dai=6.5, **XE, nv=dict(cha={**CHA_XE, 'nhin': [[0, 'nv:vl']], 'bieucam_co': dict(sad=0.3)}, vl=dict(ma=VL, hd=[ngoi([0, 0.92, -0.85], 0, 'om-sach')], nhin=[[0, [0, 0.9, 1.5]]], bieucam_co=dict(sad=0.4))),
         may=[dict(t=0, vi=[0.05, 1.45, 0.9], nhin=[-0.2, 1.25, -0.8], fov=40, lac=0.2)],
         thoai=[dict(vai='cha', nv='cha', at=0.3, text='Không thì… theo chú Tư ra ngoài một thời gian cho khuây khoả. Chú Tư thương con lắm.')], am=dict(sfx=[['vo-ngua', 0, 0.2, 7]]))
    chen('s17', 's17b', dai=8.5, boicanh='trong-nha', gio='dem', hu=[dict(loai='ban', vi=[0.6, 0, -2.0], w=0.8, d=0.5, h=0.6), dict(loai='vat', ten='chen', vi=[0.55, 0.65, -2.0]), dict(loai='vat', ten='thu', vi=[0.62, 0.625, -1.95], rot=[0, 0.3, 0])],
         may=[dict(t=0, vi=[0.66, 0.95, -1.75], nhin=[0.62, 0.62, -1.96], fov=26)], hk=dict(fade_vao=0.3),
         thoai=[dict(vai='vl', at=0.5, nghi=True, text='Cha, mẹ… con đi tìm đường tu tiên. Cha mẹ đừng lo, cũng đừng đi tìm con. Con nhất định sẽ về. — Con bất hiếu, Thiết Trụ.')], am=dict(nen=[['de', 0.1]], nhac='buon', nhac_to=0.35))
    chen('s19', 's19b', dai=6.5, boicanh='nha-vuong', gio='dem', bc=dict(cuaCong=False), nv=dict(vl=dict(ma=VL, hd=[dung([10.6, -4.0], 150, 'tay-nai')], cam=[['tay-nai', 'leftHand', dict(pos=[0.03, -0.12, -0.05])]], nhin=[[0, [0, 1.5, -4]]], bieucam_co=dict(sad=0.5))),
         may=[dict(t=0, vi=[11.4, 1.5, -6.2], nhin=[6, 1.5, -2], fov=40)], thoai=[dict(vai='vl', at=0.5, nghi=True, text='Cha… mẹ… đợi con.')], am=dict(nen=[['de', 0.1]], nhac='buon', nhac_to=0.3))
    chen('s21', 's21b', dai=7.0, boicanh='rung', gio='dem', nv=dict(vl=dict(ma=VL, hd=[ngoi([0.8, 0.12, -3.6], 160, 'om-sach', p=dict(spine=[0.4, 0, 0]))], cam=[['tay-nai', 'leftHand', dict(pos=[-0.05, 0.02, 0.08])]], nhin=[[0, [5, 1.5, 0]], [3.5, [-5, 1.5, 0]]], bieucam_co=dict(sad=0.4, surprised=0.3))),
         hu=[dict(loai='dom-sang', tam=[0, 0, -2], r=8, n=30)], may=[dict(t=0, vi=[1.6, 1.0, -1.6], nhin=[0.8, 0.5, -3.6], fov=40)],
         thoai=[dict(vai='dan', at=0.5, text='Đêm trong rừng, tiếng thú gầm vọng xa. Cậu ôm tay nải ngồi dựa gốc cây, mắt mở tới sáng.')], am=dict(nen=[['de', 0.12], ['gio', 0.08]], sfx=[['ngua-hi', 3.5, 0.08]], nhac='tram', nhac_to=0.3))
    chen('s21b', 's21c', dai=6.0, boicanh='rung', gio='sang', nv=dict(vl=dict(ma=VL, hd=[ngoi([0.8, 0.12, -3.6], 160, 'an')], cam=[['khoai', 'rightHand'], ['tay-nai', 'leftHand', dict(pos=[0.05, 0.02, 0.04])]], nhin=[[0, 'nv:vl:tayT']], bieucam_co=dict(sad=0.2))),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-30, xa=0.9, cao=-0.05), nhin=dict(nv='vl', bo='dau', lech=[0, -0.1, 0]), fov=32)],
         thoai=[dict(vai='vl', at=0.5, nghi=True, text='Lương khô… còn chừng ba ngày nữa. Phải tới được đó trước khi hết.')], am=dict(nen=[['chim', 0.08]]))
    chen('s22', 's22b', dai=6.0, boicanh='rung', gio='may-xam', nv=dict(vl=dict(ma=VL, hd=[dict(hd='leo', tu=[-3, 0.5, 0], den=[0.5, 0.2, 1.2], t0=0, t1=2.6, bac=0.2, met=1), dict(hd='quy', t0=2.6, vi=[0.5, 0.2], cao=1.2, huong=90, quy=0.3), dict(hd='leo', t0=4.0, tu=[0.5, 0.2, 1.2], den=[2.5, 0.0, 2.0], t1=6.0, bac=0.2, met=1)], cam=[['tay-nai', 'leftHand', dict(pos=[0.03, -0.12, -0.05])]])),
         may=[dict(t=0, vi=[0, 1.6, 5], nhin=[0, 1.2, 0], fov=42)], thoai=[dict(vai='dan', at=0.3, text='Cỏ dại cứa rách chân, đá trơn trượt ngã — cậu vẫn đi mãi về phía đông.')], am=dict(nen=[['gio', 0.1]], sfx=[['cop', 2.7, 0.3]]))
    chen('s23', 's23b', dai=6.0, boicanh='dinh-nui', gio='sang', bc=dict(r=4.5), nv=dict(vl=dict(ma=VL, hd=[ngoi([0, 0.42, 0], 80, 'dui')], nhin=[[0, [80, 30, -40]]], bieucam_co=dict(angry=0.35))),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-20, xa=0.9), nhin=dict(nv='vl', bo='dau'), fov=30)],
         thoai=[dict(vai='vl', at=0.4, nghi=True, text='Lần này… ta không đợi ai tiến cử nữa. Tự ta sẽ đi tới cửa.')], am=dict(nen=[['gio', 0.12]], nhac='dang', nhac_to=0.3))
    VL_GOC = dict(ma=VLR, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.95], huong=-30)], tay_sung=TAY(1.6))
    chen('s32', 's32b', dai=5.0, **HANG(), nv=dict(vl={**VL_GOC, 'nhin': [[0, [2.75, 1.15, -1.35]]], 'bieucam': [[0.6, dict(surprised=0.9)]]}), hu=[dict(loai='vat', ten='chim-chet', vi=[2.6, 0.06, -1.1]), dict(loai='hut', tu=0, den=1.0)],
         may=[dict(t=0, vi=[-0.3, 1.2, 1.9], nhin=[1.4, 0.7, -0.6], fov=44)], hk=dict(rung=[[0.6, 0.1]]),
         thoai=[dict(vai='dan', at=1.6, text='Một con chim bay ngang miệng hang — bị hút thẳng vào vách đá.')], am=dict(sfx=[['cop', 0.6, 0.5]]))
    chen('s35', 's35b', dai=7.0, **HANG('hoang-hon'), nv=dict(vl={**VL_GOC, 'nhin': [[0, [-3, 1.2, 0.3]]], 'bieucam_co': dict(sad=0.8, blink=0.3)}),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=10, xa=0.85), nhin=dict(nv='vl', bo='dau'), fov=30)],
         thoai=[dict(vai='vl', at=0.5, nghi=True, text='Nếu mình chết ở đây… cha mẹ có biết không? Mẹ sẽ đứng ở cổng đợi… đợi mãi.')], am=dict(nhac='buon', nhac_to=0.35))
    chen('s41', 's41b', dai=6.5, **HANG('dem', dem=True), nv=dict(vl={**VL_GOC, 'hd': [ngoi([-1.35, 0.12, 0.95], -30, 'om-sach', p=dict(spine=[0.45, 0, 0]))], 'bieucam_co': dict(sad=0.6, blink=1)}), hu=[HAT],
         may=[dict(t=0, vi=[0.3, 1.1, 1.8], nhin=[-1.1, 0.5, 0.9], fov=40)],
         thoai=[dict(vai='me', at=0.6, nghi=True, to=0.6, text='…áo mới, khoai nướng… con nhớ ăn.')], am=dict(nen=[['gio', 0.12]], nhac='buon', nhac_to=0.3))
    chen('s44', 's44b', dai=6.0, **HANG('sang', nang=-1.05), nv=dict(vl=dict(ma=VLR, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20, p=dict(handL=[0.0, 1.32, 0.22], fingL='cam'))], tay_sung=TAY(1.6), bieucam_co=dict(surprised=0.5, happy=0.4))),
         hu=[HAT], may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=0, xa=1.1), nhin=dict(nv='vl', bo='nguc'), fov=34)],
         thoai=[dict(vai='dan', at=0.4, text='Một luồng ấm nóng lan từ cổ họng xuống khắp người — như vừa uống bát canh gừng giữa mùa đông.')], am=dict(sfx=[['huyen-ao', 0, 0.2, 6]]))
    chen('s47', 's47b', dai=6.5, **HANG('sang', nang=-1.05), nv=dict(vl=dict(ma=VLR, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20, p=dict(handL=[0.05, 1.0, 0.35], fingL='cam', handR=[-0.2, 0.9, 0.3]))], cam=[['hat-chau', 'leftHand', dict(pos=[0.04, 0.02, 0.05])]], nhin=[[0, 'nv:vl:tayT']], bieucam_co=dict(surprised=0.4))),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=25, xa=0.9), nhin=dict(nv='vl', bo='nguc'), fov=32)],
         thoai=[dict(vai='vl', at=0.5, nghi=True, text='Sơn Hải Kinh chép toàn chuyện thần tiên… chẳng lẽ đều là thật?')])

    chen('s27', 's27b', dai=6.0, boicanh='vach-vuc', gio='sang', may=[dict(t=0, vi=[3, 1.5, 9], nhin=[0, 0, 0], fov=36, den=dict(vi=[1.5, 0.6, 5]))],
         thoai=[dict(vai='dan', at=0.3, text='Lưng chừng vách đá có một khe hang nhỏ — và một sức hút không ai ngờ tới.')], am=dict(nen=[['gio', 0.15]]))
    chen('s43', 's43b', dai=6.0, **HANG('sang', nang=-1.05), hu=[HAT], may=[dict(t=0, vi=[-2.0, 1.3, 1.8], nhin=[-1.05, 0.1, 1.15], fov=38)],
         thoai=[dict(vai='dan', at=0.3, text='Tia nắng đầu tiên chạm vào hạt châu đá… và điều kỳ lạ bắt đầu.')], am=dict(sfx=[['chuong-cao', 0.3, 0.15, 2]]))
    chen('s45', 's45b', dai=6.0, **HANG('sang', nang=-1.05), nv=dict(vl=dict(ma=VLR, hd=[dict(hd='ngoi-bet', vi=[-1.35, 0.6], huong=20, p=dict(handR=[-0.3, 1.0, 0.35], fingR='palm')), dict(hd='ngoi-bet', t0=2.0, vi=[-1.35, 0.6], huong=20, p=dict(handR=[-0.3, 1.0, 0.35], fingR='fist'))], tay_sung=[[0, 1.45], [2.5, 1.35]], nhin=[[0, 'nv:vl:tayP']], bieucam_co=dict(surprised=0.6))),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=30, xa=0.85), nhin=dict(nv='vl', bo='nguc'), fov=32)], thoai=[dict(vai='vl', at=0.6, nghi=True, text='Không… không đau nữa. Ngón tay cử động được rồi!')])

    for sau, k in L:
        i = [s['ma'] for s in S].index(sau); j = i + 1
        while j < len(S) and S[j].get('_them_sau') == sau: j += 1
        k['_them_sau'] = sau; S.insert(j, k)
    for s in S: s.pop('_them_sau', None)
