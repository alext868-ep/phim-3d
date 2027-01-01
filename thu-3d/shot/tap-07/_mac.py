# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    RONG = ([0.25, 1.35, 1.6], [0.25, 0.9, -0.8], 44)
    # nằm giường: đầu quay vào trong, không thò ra ngoài giường
    for m, nv, i in (('s09', 'th', 1), ('s26', 'vl', 1), ('s53', 'th', 0)):
        h = s[m]['nv'][nv]['hd'][i]; h['huong'] = 0; h['vi'] = [h['vi'][0], -0.35]
    # s09: nằm xuống thì máy bám đầu chui vào tường
    may('s09', (0, *theo('th', -30, 1.3, 0.05), 36), (2.8, *RONG), (6.2, *theo('vl', 40, 1.0), 34))
    # s11, s40: máy nằm trong nhà phía nam
    may('s11', (0, [-1.6, 1.5, 2.6], [-7.0, 1.1, -0.6], 46))
    s['s40']['nv']['luu']['hd'][0]['huong'] = 60
    may('s40', (0, [-1.9, 1.25, 2.3], [-5.0, 0.95, 1.0], 42), (2.8, *theo('vl', 25, 1.1), 34))
    # s13: thấy mặt người thổ nạp + hai luồng khí, mặt trời phía sau máy chếch; Vương Lâm nhìn ở nền
    may('s13', (0, [-0.9, 1.0, 2.5], [-4.0, 0.9, 1.1], 38))
    s['s13']['nv']['vl']['hd'][0]['vi'] = [-6.2, 0.5]
    # s15: thấy cả dãy chum, người nhỏ xíu
    for h in s['s15']['nv']['vl']['hd']: h['vi'] = [-3.2, -0.95]
    may('s15', (0, [1.9, 0.75, -0.75], [-3.4, 1.45, -1.3], 50))
    # s18: đứng dậy thì mất đầu
    may('s18', (0, [0.9, 1.0, 4.8], [-1.0, 0.6, 3.0], 40), (1.55, [0.9, 1.25, 5.2], [-1.35, 1.0, 3.5], 50))
    # s19, s21: máy trong tảng đá -> máy đứng trên lối đi
    may('s19', (0, [-5.2, 1.0, 1.0], [2.5, 1.15, 0], 42)); may('s21', (0, [-2.6, 1.2, 1.1], [1.6, 0.95, 0], 42))
    # s20: đứng bục đổ nước vào miệng chum
    s['s20']['bc'] = dict(buc=[-3.5, -1.0]); h = s['s20']['nv']['vl']['hd'][0]; h['vi'] = [-3.5, -1.0]; h['cao'] = 0.9
    h['p'] = dict(handL=[0.16, 1.4, 0.52], handR=[-0.16, 1.4, 0.52], fingL='cam', fingR='cam', spine=[0.15, 0, 0])
    may('s20', (0, [-1.3, 2.75, 0.3], [-3.5, 2.05, -1.9], 42))
    # s23, s35: thùng/bát chìm dưới đất dốc -> đặt sát lối đi, chỗ đất phẳng
    def doi(h, y=0): h['vi'] = [h['vi'][0] - 0.3, h['vi'][1] + y, h['vi'][2] + 0.95]
    for h in s['s23']['hu']: doi(h)
    s['s23']['hu'][1]['vi'][1] = 0.3
    s['s23']['hu'].insert(1, dict(loai='vat', ten='mat-nuoc', vi=[-3.0, 0.27, -0.85], co=0.155))
    may('s23', (0, [-2.55, 0.95, -0.35], [-3.0, 0.22, -0.85], 30))
    for h in s['s35']['hu']: doi(h)
    for c in s['s35']['may']:
        for q in ('vi', 'nhin'): c[q] = [c[q][0] - 0.3, c[q][1], c[q][2] + 0.95]
    # s27: thấy người gánh nước giữa khung (một tháng vẫn ngày ngày đi)
    s['s27']['nv'] = dict(vl=dict(ma='vuong-lam-15t-ao-xam', hd=[dict(hd='di', tu=[5.4, 0.4], den=[1.2, 0.4], t0=0, t1=2.6, tay='ganh')], cam=[['don-ganh', 'rightShoulder', dict(pos=[0, 0.06, 0])]]))
    may('s27', (0, [-1.8, 1.5, 2.4], [4.0, 1.5, -0.6], 46))
    # s29: mái nhà che nửa khung -> ba hình theo lời kể: người gánh, người tu luyện, đồng tử hầu
    n = s['s29']['nv']; n['dt']['hd'][0]['huong'] = 20
    may('s29', (0, [1.2, 1.5, 2.7], [-6.0, 0.95, 1.2], 42), (5.4, [4.3, 1.05, 1.7], [2.4, 0.85, -0.9], 38), (9.2, [4.3, 1.35, 1.9], [5.9, 1.1, -0.7], 38))
    # s31: đi qua giữa khung, bốn chặng ngày
    may('s31', (0, [-1.2, 1.3, 7.2], [-1.4, 0.95, 3.4], 44)); s['s31']['nv']['vl']['hd'][0].update(tu=[-3.8, 3.9], den=[0.3, 3.3])
    # s34: tay giữ đòn che mặt
    may('s34', (0, *theo('vl', -28, 1.15, 0.04), 32))
    # s36, s38: hồ lô che hạt châu
    for m in ('s36', 's38'):
        for h in s[m]['hu']:
            if h.get('ten') == 'ho-lo': h['vi'] = [0.2, 0.02, -0.82]; h['rot'] = [0, 0, 1.2]
    s['s35']['hu'][0]['co'] = 1.9; s['s35']['hu'][1]['vi'][1] = 0.13
    # s37: đứng dậy thì mất đầu
    may('s37', (0, [2.2, 1.3, 1.4], [0.4, 0.5, -0.8], 42), (2.9, [2.3, 1.45, 2.1], [0.35, 0.95, -0.4], 44))
    s['s37']['nv']['vl']['hd'][1]['huong'] = 60
    # s47, s49: cửa sổ có ánh đèn, xen mặt Vương Lâm khi nghe mắng
    may('s47', (0, [4.9, 1.45, -2.3], [5.15, 1.5, -5.1], 40))
    may('s49', (0, [4.9, 1.45, -2.3], [5.15, 1.5, -5.1], 36), (4.2, *theo('vl', -30, 1.0, -0.1), 32), (8.0, [1.5, 1.6, 5.6], [1.5, 1.0, -0.8], 46))
    # s53: tay nải che người -> xách dưới tay
    v = s['s53']['nv']['vl']; v['hd'][0]['tay'] = 'buong'; v['cam'] = [['tay-nai', 'leftHand', dict(pos=[0.0, -0.14, 0.02])]]
    # s56: cận mấy cây lam tuyến thảo héo gục
    may('s56', (0, [-4.3, 1.1, 4.5], [-2.95, 0.55, 1.9], 40))
    # s51: lá bùa bay quá nhỏ, không thấy người -> qua vai Vương Lâm, bùa bay về phía máy
    may('s51', (0, [-2.3, 1.75, 5.0], [1.6, 1.0, -1.6], 48), (4.4, *theo('vl', -20, 1.9, 0.1, -0.35), 40))
    s['s51']['hu'] = [dict(loai='phu-bay', tu=1.0, den=3.6, a=[4.6, 1.5, -4.9], b=[-0.55, 1.15, 2.5])]
    # 02/01/2027, engine mới: s42 hai người quay lưng vào nhau; ngược nắng trắng mặt; đêm quá tối
    s['s42']['nv']['by']['hd'][1]['huong'] = 0; s['s42']['nv']['vl']['hd'][0]['huong'] = 180; may('s42', (0, [1.15, 1.35, 12.5], [0.0, 1.4, 9.8], 42))
    for m in ('s48', 's50'): s[m]['dienanh'] = dict(s[m].get('dienanh') or {}, tia_sang=0.1)
    s['s54']['dienanh'] = dict(s['s54'].get('dienanh') or {}, phoi=1.45, den=0.01)
    may('s54', (0, [-8.2, 1.5, 4.6], [-1.6, 1.75, -0.2], 48)); s['s54']['nv']['vl']['hd'][0]['den'] = [-5.5, 0.6]
    # nháp lượt 3: châu cháy trắng, nắng phủ mặt, hai tay dính nhau quanh lá bùa, Trương Hổ co quắp lúc ngồi dậy, đom đóm loé thành đèn
    s['s02']['dienanh'] = dict(phoi=0.6, vet=0, bloom=dict(manh=0.25))
    for m in ('s48', 's49', 's50'): s[m]['dienanh'] = dict(tia_sang=0, vet=0, bloom=dict(manh=0.15), phoi=0.9, den=0.05)
    s['s54']['dienanh']['vet'] = 0
    t = s['s53']['nv']['th']; t['hd'] = [dict(t['hd'][1], t0=0)]; t['nhin'] = [[0, 'nv:vl']]
    s['s52']['nv']['vl']['hd'][0]['p'] = dict(handR=[-0.14, 1.16, 0.3], fingR='cam'); s['s52']['nv']['vl']['nhin'] = [[0, [-0.95, 1.1, 2.3]]]
    may('s52', (0, *theo('vl', 22, 1.15, 0.02, -0.2), 32))
    s['s52']['nv']['vl']['cam'][0][2]['rot'] = [1.4, 0, 1.5]
