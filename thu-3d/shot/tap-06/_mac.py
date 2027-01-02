# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng (sau _sua) nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    # s07: mất nửa đầu
    s['s07']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=1.25), nhin=dict(nv='vl', bo='dau', lech=[0, -0.2, 0]), fov=36)]
    # s13: rơi quá nhanh, cuối shot chui xuống đất -> bắt đầu cao hơn, máy bám theo
    s['s13']['nv']['vl']['hd'][0]['tu'] = [0.6, -23, 1.4]
    s['s13']['may'] = [dict(t=0, vi=[5, -28, 10], nhin=dict(nv='vl', bo='nguc'), fov=34)]
    # s15, s16, s19: tay áo che mặt / mất nửa người
    s['s15']['may'] = [dict(t=0, vi=[1.9, 0.9, 3.2], nhin=[0, 0.25, 1.3], fov=44)]
    s['s16']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=100, xa=0.8, cao=0.3), nhin=dict(nv='vl', bo='dau'), fov=32)]
    s['s19']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=140, xa=0.9, cao=0.45), nhin=dict(nv='vl', bo='dau'), fov=36)]
    # s25: Trương sư huynh mất đầu
    s['s25']['may'][1] = dict(t=1.35, vi=[2.4, 0.1, 5.0], nhin=[0.4, 0.25, 0.9], fov=44)
    # s26: người nói quay lưng -> cận mặt, rồi cả nhóm nhìn từ bên kia
    s['s26']['may'] = [dict(t=0, vi=dict(nv='tsh', bo='dau', goc=-30, xa=1.4, cao=-0.05), nhin=dict(nv='tsh', bo='dau', lech=[0, -0.15, 0]), fov=36), dict(t=4.2, vi=[-1.8, 1.3, 3.6], nhin=[0.5, 0.95, 1.6], fov=44)]
    # s39: 20 giây một góc, không thấy Mã trưởng lão -> mỗi người nói một cận, xen góc qua vai
    s['s39']['may'] = [dict(t=0, vi=dict(nv='ma', bo='dau', goc=15, xa=1.4), nhin=dict(nv='ma', bo='dau', lech=[0, -0.15, 0]), fov=36),
                       dict(t=5.5, vi=dict(nv='ly', bo='dau', goc=-15, xa=1.5), nhin=dict(nv='ly', bo='dau', lech=[0, -0.15, 0]), fov=36),
                       dict(t=11, vi=[-4.3, 1.9, 1.0], nhin=[-1.2, 1.2, -3.0], fov=44),
                       dict(t=15.5, vi=dict(nv='ly', bo='dau', goc=10, xa=1.1), nhin=dict(nv='ly', bo='dau', lech=[0, -0.08, 0]), fov=32)]
    # --- vòng 2 (xem nháp 480p) ---
    s['s13']['nv']['vl']['hd'][0]['tu'] = [0.6, -14, 1.4]; s['s13']['may'][0]['vi'] = [5, -21, 10]
    # s17: mất đầu -> lùi máy, thấy cả người đang xoa sương lên chân
    s['s17']['may'] = [dict(t=0, vi=[1.3, 1.1, 3.6], nhin=[0.2, 0.55, 1.6], fov=36)]
    # s19: thấy mặt nghiêng, mắt mở khi nghe tiếng cha
    s['s19']['may'] = [dict(t=0, vi=[-0.5, 0.45, 0.5], nhin=dict(nv='vl', bo='dau'), fov=36)]
    # s25: giữ người đứng trước miệng hang tới hết shot (trước quay lại góc trống)
    s['s25']['may'] = s['s25']['may'][:2]; s['s25']['nv']['tsh']['an'] = [[0, True], [1.35, False]]
    # s40: lão giả áo gấm nói mà ra khỏi khung
    s['s40']['may'] = [dict(t=0, vi=[0.6, 1.7, 2.8], nhin=[-0.75, 1.0, -1.8], fov=48)]
    # s48: Vương Lâm đi khỏi khung -> máy nhìn theo
    s['s48']['may'][0]['nhin'] = dict(nv='vl', bo='nguc', lech=[0.3, 0, 0])
    # s51: đi xuyên giường -> dừng cạnh giường, cắt sang cảnh nằm
    s['s51']['nv']['vl']['hd'] = [dict(hd='di', tu=[0.5, 1.9], den=[0.05, -0.5], t0=0, t1=1.8), dict(hd='dung', t0=1.8, vi=[0.05, -0.5], huong=-90, tay='buong'), dict(hd='nam', t0=2.3, vi=[-0.9, -0.3], huong=0, cao=0.48, cat=True)]
    s['s51']['may'] = [dict(t=0, vi=[1.6, 1.5, 1.6], nhin=[-0.3, 0.8, -0.8], fov=46), dict(t=2.3, vi=[0.7, 1.35, -0.3], nhin=[-0.9, 0.6, -1.2], fov=46)]
    # s31: mẹ trông như ngồi trong lòng con (hai người thẳng hàng máy) -> nhìn từ phía cha, rồi cận mặt cha đang kể
    s['s31']['may'] = [dict(t=0, vi=[1.7, 1.45, 0.3], nhin=[-0.4, 0.95, -0.95], fov=40), dict(t=4.2, vi=dict(nv='cha', bo='dau', goc=28, xa=1.3, cao=0.05), nhin=dict(nv='cha', bo='dau', lech=[0, -0.12, 0]), fov=36), dict(t=7.8, vi=[1.7, 1.45, 0.3], nhin=[-0.4, 0.95, -0.95], fov=36)]
    # s43: ngón tay đâm xuyên khối tinh thiết -> ngửa lòng bàn tay, khối đặt phía trên
    s['s43']['nv']['ml']['hd'][0]['p'].update(fingL='palm')
    s['s43']['nv']['ml']['cam'] = [['tinh-thiet', 'leftHand', dict(pos=[0.1, 0.07, 0.0])]]
    s['s43']['may'] = [dict(t=0, vi=dict(nv='ml', bo='tayT', goc=0, xa=0.6, cao=0.3), nhin=dict(nv='ml', bo='tayT', lech=[0, 0.05, 0]), fov=32)]
    # s43: hạ tay xuống, máy chếch lên -> khối tinh thiết rõ, không che mặt; s30: có tường + cửa ra vào sau lưng
    s['s43']['nv']['ml']['hd'][0]['p'].update(handL=[0.06, 0.8, 0.36])
    s['s43']['may'] = [dict(t=0, vi=dict(nv='ml', bo='tayT', goc=28, xa=0.62, cao=0.2), nhin=dict(nv='ml', bo='tayT', lech=[0, 0.12, 0]), fov=36, den=dict(fov=32))]
    s['s30']['bc'] = dict(s['s30'].get('bc') or {}, tuongTruoc=True)
    s['s43']['nv']['ml']['cam'] = [['tinh-thiet', 'leftHand', dict(pos=[0.1, 0.045, 0.0])]]
    # 02/01/2027 engine lượt 3: s06 cháy trắng hạt châu + bát; s33 mẹ giơ tay che mặt (ngồi: 0.85 = ngực)
    s['s06']['dienanh'] = dict(phoi=0.6, vet=0, bloom=dict(manh=0.2)); s['s06']['may'] = [dict(t=0, vi=[-0.68, 0.34, 1.42], nhin=[-0.96, 0.1, 1.02], fov=32)]
    s['s33']['nv']['me']['hd'][0]['p'].update(handR=[-0.1, 0.78, 0.34])
    # v3 (soát nháp 02/01/2027): trưởng lão duỗi thẳng hai tay giữa không (kiểu 'ban'/'chen' mà không có bàn), góc tự chèn bị che
    def C(n, goc, xa=1.15, fov=34, cao=0.03, lech=-0.1): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def W(v, n, fov=42): return dict(vi=v, nhin=n, fov=fov)
    def cat(m, *L): s[m]['may'] = [dict(d, t=t) for t, d in L]; s[m]['cuu_khung'] = False; s[m]['phu_thoai'] = False
    GHE = dict(ma=([-3.2, 0.5, -1.2], 35), cb=([1.4, 0.5, -2.2], -15), ml=([-1.2, 0.5, -2.2], 15), ly=([0.1, 0.9, -3.8], 0))
    NOI = dict(handR=[-0.2, 0.8, 0.24], fingR='palm', spine=[0.06, 0, 0]); CHI = dict(handR=[-0.12, 0.84, 0.3], fingR='sword', spine=[0.1, 0, 0]); NGA = dict(spine=[-0.06, 0, 0], head=[-0.04, 0.12, 0]); NAM = dict(handR=[-0.14, 0.78, 0.24], fingR='fist', spine=[0.08, 0, 0], head=[0.05, 0, 0])
    def ngoi(k, *L): g, h = GHE[k]; return [dict(hd='ngoi', ghe=g, huong=h, tay='dui', p=p, **({'t0': t} if t else {})) for t, p in L]
    s['s35']['nv']['ma']['hd'] = ngoi('ma', (0, NAM), (4.2, NOI), (8.0, CHI))
    cat('s35', (0, C('ma', 8, 1.25)), (4.2, W([-1.9, 1.5, 1.5], [-3.1, 1.15, -1.1], 38)), (8.0, C('ma', -26, 1.15)))
    s['s37']['nv']['cb']['hd'] = ngoi('cb', (0, NOI), (4.6, NGA), (7.2, NOI)); cat('s37', (0, C('cb', 14, 1.15)), (4.6, W([2.5, 1.5, 0.3], [1.3, 1.1, -2.1], 38)), (7.2, C('cb', -24, 1.1)))
    s['s39']['nv']['ma']['hd'] = ngoi('ma', (0, CHI), (5.5, NGA))
    s['s40']['nv']['ma']['hd'] = ngoi('ma', (0, {}), (7.2, NOI), (9.0, NGA)); s['s40']['nv']['cb']['hd'] = ngoi('cb', (0, NGA)); s['s40']['nv']['ml']['hd'] = ngoi('ml', (0, NOI), (4.0, {}), (9.0, CHI), (13.0, NOI))
    cat('s40', (0, s['s40']['may'][0]), (4.0, C('ml', -16, 1.15)), (7.3, C('ma', 12, 1.2)), (9.0, C('ml', 24, 1.15)), (13.0, W([0.9, 1.5, 0.4], [-1.3, 1.1, -2.1], 40)))
    s['s43']['nv']['ml']['hd'][0]['p'] = dict(handL=[0.1, 0.72, 0.28], fingL='palm', head=[0.1, 0, 0]); cat('s43', (0, W([-0.5, 1.45, -0.9], [-1.12, 1.05, -1.95], 40)))
    s['s43']['may'][0]['den'] = W([-0.65, 1.35, -1.15], [-1.1, 1.0, -1.95], 38)
    cat('s23', (0, W([1.4, 1.0, 3.2], [0.2, 0.6, 1.3], 38)), (3.6, W([-1.5, 0.95, 2.1], [0.25, 0.75, 1.2], 36)))
    cat('s03', (0, dict(vi=dict(nv='vl', bo='dau', goc=150, xa=1.5, cao=0.35), nhin=dict(nv='vl', bo='dau', lech=[0, 0, 0]), fov=36)))
    s['s46']['nv']['htl']['hd'][0]['p'] = dict(spine=[-0.06, 0, 0], handR=[-0.18, 0.8, 0.28], fingR='sword')
