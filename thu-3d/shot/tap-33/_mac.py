# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L):
        s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def theo(nv, goc, xa, cao=0, lech=-0.05, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def nhin(ma, nv, *d): s[ma]['nv'][nv]['nhin'] = [list(d[i:i + 2]) for i in range(0, len(d), 2)]
    def tay(ma, nv, p):
        for h in s[ma]['nv'][nv]['hd']:
            if h.get('p'): h['p'].update(p)
    s['s01']['nv']['vl']['hd'][0]['duong'] = [[0, -1.6, 4, 0], [5.5, 2.2, 3.7, 1.2]]; may('s01', (0, [-3.2, 4.9, 6.2], [0.2, 4.3, 0.4], 50))
    may('s03', (0, [2.6, 1.7, 3.9], [0, 0.95, 0], 44))
    # cướp rút lui: đi dọc đường thay vì chui vào sườn núi
    for i in range(10):
        v = s['s10b']['nv'].get(f'l{i}')
        if v:
            x, z = -2.6 + (i % 5) * 1.25, -0.5 + (i // 5) * 1.1
            v['hd'] = [dict(hd='dung', vi=[x, z], huong=-90, tay='buong'), dict(hd='di', tu=[x, z], den=[x + 3, z], t0=0.45, t1=1.4)]
    may('s10b', (0, [-6.2, 1.9, 0.6], [0, 1.0, 0], 46))
    xa = [-80, 2.2, 0]  # người cưỡi ngựa nhìn đường phía trước → thấy mặt
    nhin('s11', 'lt', 0, xa); nhin('s12', 'ds', 0, xa, 2.6, 'nv:lt'); nhin('s14', 'lt', 0, xa); nhin('s18', 'lt', 0, xa); nhin('s13', 'lln', 0, xa)
    for ma, g in (('s11', 20), ('s14', -20), ('s18', -20)):
        v, n = theo('lt', g, 0.95); may(ma, (0, v, n, 28))
    tay('s16', 'lln', dict(handR=[-0.35, 1.3, 0.5])); tay('s25', 'ds', dict(handL=[0.08, 1.2, 0.36], handR=[-0.05, 1.22, 0.32]))
    for ma in ('s34', 's35', 's37', 's38'): tay(ma, 'lt', dict(handR=[-0.3, 1.12, 0.4], fingR='palm'))
    tay('s44', 'lt', dict(handR=[-0.55, 1.55, 0.1]))
    v, n = theo('lt', 22, 1.5, 0.02, -0.12); may('s44', (0, v, n, 36))
    v, n = theo('ds', -28, 1.3); may('s25', (0, v, n, 32))
    may('s20', (0, [13.2, 1.7, 2.1], [18, 1.35, -0.6], 46), (1.8, [13.2, 1.7, 2.1], [11.5, 1.35, -0.5], 46), (3.6, [13.2, 1.7, 2.1], [6, 1.35, -0.4], 46))
    may('s28', (0, [-3.4, 2.0, 2.3], [5, 1.3, 0], 50))
    may('s38', (0, [3.9, 2.1, 3.9], [6.6, 1.15, 0], 58))
    # hai kẻ nấp trong rừng: máy vào gần, sáng hơn, hai người đứng so le sau gốc cây
    s['s42']['hk']['loc'] = 'brightness(1.1)'; s['s42']['nv']['a']['hd'][0].update(vi=[9.6, -6.2], huong=-10); s['s42']['nv']['b']['hd'][0].update(vi=[10.6, -6.6], huong=-15)
    for h in s['s42']['hu']:
        if h['loai'] == 'than-thuc': h['vi'] = [10, 1.2, -6.2]
    may('s42', (0, [9.5, 1.55, -3.0], [10.1, 1.0, -6.3], 46))
    may('s43', (0, [11.4, 2.1, 3.6], [14, 1.5, 0], 52), (3.6, [11.4, 2.1, 3.6], [12.4, 1.4, -1], 52))
    lua = [0.1, 1.05, 9.6]
    for ma, nv, g, kc in (('s48', 'lt', -25, 1.1), ('s50', 'lt', 20, 1.05), ('s54', 'lt', -20, 1.0), ('s49', 'vts', 20, 1.0), ('s52', 'vts', -22, 1.0), ('s55', 'vts', 25, 1.0), ('s57', 'vts', 25, 1.0), ('s53', 'lln', -25, 1.0)):
        v, n = theo(nv, g, kc); may(ma, (0, v, n, 30)); nhin(ma, nv, 0, lua)
    nhin('s58', 'vts', 0, [1.0, 1.05, 9.3], 2.4, [-0.8, 1.05, 9.6]); v, n = theo('vts', 5, 0.95); may('s58', (0, v, n, 28))
    tay('s57', 'vts', dict(handR=[-0.24, 0.62, 0.25])); tay('s60', 'vts', dict(handR=[-0.25, 1.1, 0.35]))
    nhin('s60', 'vts', 0, [0.3, 1.5, 11]); v, n = theo('vts', -20, 1.1); may('s60', (0, v, n, 30))
    k = dict(handL=[0.2, 0.5, 0.25], handR=[-0.2, 0.5, 0.25])
    for ma in ('s42', 's43'):
        h = s[ma]['nv']['a']['hd'][0]; h['p'] = dict(h.get('p', {}), **k)
    s['s42']['nv']['b']['hd'][0].update(vi=[8.7, -6.9], huong=20)
    v, n = theo('vts', -24, 1.05); may('s57', (0, v, n, 30))
    # lượt 02/01 tối: cúi vừa phải ở câu cuối, mặt không chìm tối
    v, n = theo('vts', -12, 1.15, -0.12); may('s60', (0, v, n, 32))
