# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    may('s05', (0, [3.6, 1.5, 4.4], [-3.0, 1.0, 6.1], 40)); s['s05']['cuu_khung'] = False
    v, n = theo('ton', -10, 0.8, 0, -0.03); may('s11', (0, v, n, 28))  # trước cắt mất miệng
    v, n = theo('vl', -20, 0.8, 0, -0.06); may('s34', (0, v, n, 30))
    v, n = theo('ton', -10, 0.85, 0, -0.04); may('s41', (0, v, n, 30))
    may('s44', (0, [1.5, 1.9, 2.2], [-0.8, 0.6, 4.3], 46)); s['s44']['cuu_khung'] = False
    h = s['s44']['nv']['ton']['hd'][0]; h['huong'] = 60  # trước ngã chui xuống gầm bàn
    s['s44']['nv']['vl']['hd'] = [dict(hd='dung', vi=[-1.15, 3.1], huong=40, tay='buong')]; s['s44']['nv']['vl']['nhin'] = [[0, [0, 0.2, 4.9]]]
    import copy  # s46: lục túi trữ vật bên xác sư phụ (trước không có xác, người đứng lút trong bàn)
    s['s46']['nv']['ton'] = copy.deepcopy(s['s44']['nv']['ton']); H = s['s46']['nv']['vl']['hd']
    for a in H: a['vi'] = [-0.45, 3.75]; a['huong'] = 20
    may('s46', (0, [1.5, 1.9, 2.0], [-0.6, 0.6, 4.3], 46)); s['s46']['cuu_khung'] = False
    for x in S:
        if x['boicanh'] == 'mong-canh' and x.get('gio') == 'sang': x['gio'] = 'dem'  # đèn ban ngày làm áo cháy đỏ
