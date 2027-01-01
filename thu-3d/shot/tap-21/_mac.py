# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    for h in s['s01']['hu']:
        if h['loai'] == 'ret': h['duong'] = [[0, -6, 27, -44], [10, -13, 26, -39]]
    may('s01', (0, [1, 1.4, 8], [4, 24, -28], 62))
    may('s04', (0, [0.5, 1.55, -1.9], [2.85, 1.35, -2.55], 42))
    s['s08']['nv']['dh']['hd'][0]['huong'] = -10
    # s10: rết nay cuộn khoanh ở góc phải sân → người đứng trước mặt, không đứng trong thân rết
    for h in s['s10']['hu']:
        if h.get('tam') == [2.6, 2.6]: h['tam'] = [-0.6, -1.6]
    for i, (n, v, a) in enumerate((('lp', [0.9, 3.2], -110), ('n1', [0.0, 3.0], 75), ('n2', [0.1, 3.9], 110))): s['s10']['nv'][n]['hd'] = [dict(hd='dung', vi=v, huong=a, tay='buong')]
    may('s10', (0, [-4.6, 1.9, 6.6], [1.6, 1.7, 1.8], 52))
    # hai người ngồi cạnh nhau: máy tự động ra sau lưng → đặt máy trước mặt
    for m in ('s12',): may(m, (0, [-2.7, 1.35, 5.9], [-4.2, 0.95, 3.5], 42))
    for m in ('s14', 's22', 's35'): may(m, (0, [-3.3, 1.15, 5.15], [-4.15, 0.98, 3.5], 40))
    may('s40', (0, [-1.6, 1.3, 7.4], [4.6, 1.7, 4.4], 50), (1.9, [0.6, 0.55, 4.6], [3.4, 0.9, 4.2], 50), (3.8, [-1.2, 1.6, -2.6], [2.6, 0.9, 1.6], 34))
    # soát nháp: máy tự động quay ra sau lưng / lọt vào tường / nấp sau chân rết
    may('s03', (0, [0.2, 1.5, 2.9], [-3.2, 1.25, 0.6], 46))
    may('s07', (0, [0.9, 1.5, 0.3], [1.1, 1.1, -3.3], 44))
    for m, g, x in (('s13', 8, 1.25), ('s17', 2, 1.1), ('s19', 12, 1.0)):
        v, n = theo('vl', g, x, 0.03, -0.06); may(m, (0, v, n, 38))
    v, n = theo('lp', 24, 1.4, 0.02, -0.06); may('s26', (0, v, n, 36))
    v, n = theo('vt', -12, 2.0, 0.05, -0.12); may('s27', (0, v, n, 38))
    v, n = theo('th2', -22, 1.5, 0.02, -0.06); may('s48', (0, v, n, 38))
    s['s40']['may'][1] = dict(t=1.9, vi=[-1.5, 0.4, 5.8], nhin=[3.4, 1.7, 3.2], fov=50)
    may('s10', (0, [-2.4, 1.9, 6.8], [1.9, 1.7, 1.6], 54))
    may('s07', (0, [3.4, 1.5, 0.5], [0.9, 1.15, -3.3], 44))
    s['s07']['nv']['ad']['hd'][1].update(den=[1.5, -3.9], t0=4.2, t1=6.2)  # trước đi xuyên tường vào nhà
    v, n = theo('vt', 46, 1.9, 0.05, -0.1); may('s27', (0, v, n, 38))
