# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def hd(m, nv='vl'): return s[m]['nv'][nv]['hd']
    def tay(m, nv, i, **p): hd(m, nv)[i]['p'] = dict(hd(m, nv)[i].get('p') or {}, **p)
    def dam(m, tam, r):  # đám đông không đứng lẫn vào dãy nhà đối diện (x -7..-1, z 4.2..7.8)
        for h in s[m]['hu']:
            if h['loai'] == 'dam-nguoi': h['tam'] = tam; h['r'] = r
    # đầu bị cắt
    may('s04', (0, *theo('vl', -40, 1.25, 0.05, -0.24), 36)); may('s07', (0, [2.6, 1.5, 2.0], [1.05, 1.02, 0.55], 46))
    for m in ('s14', 's16'): may(m, (0, *theo('vl', 40, 1.35, 0.05, -0.28), 38))
    s['s14']['dienanh'] = s['s16']['dienanh'] = dict(vet=0, bloom=dict(manh=0.2))
    # máy nằm trong nhà đối diện
    may('s26', (0, [13.3, 1.5, 1.3], [16.1, 1.25, -0.95], 40)); may('s33', (0, [13.3, 1.5, 1.3], [16.1, 1.25, -0.95], 40))
    for m in ('s47', 's48', 's56', 's57'): dam(m, [-8.6, 3.1], 1.5)
    may('s47', (0, [-5.4, 1.7, -0.9], [-7.3, 1.15, 1.9], 44)); may('s48', (0, [-5.6, 1.6, -0.9], [-7.1, 1.25, 1.9], 42))
    may('s56', (0, [-5.4, 1.7, -0.9], [-7.3, 0.85, 1.7], 46)); may('s57', (0, [-5.8, 1.3, -0.8], [-7.2, 0.6, 1.6], 44))
    may('s49', (0, [-8.9, 2.6, 4.4], [-1.5, 0.9, 0.9], 48)); may('s53', (0, [-9.2, 2.0, 4.2], [-2.0, 1.0, 1.3], 46))
    # ngả người, tay gối sau đầu (ngồi thì đầu thấp hơn đứng)
    for i in (0, 1): tay('s50', 'vl', i, handL=[0.2, 1.12, -0.06])
    tay('s50', 'vl', 0, handR=[-0.2, 1.12, -0.06]); tay('s50', 'vl', 1, handR=[-0.34, 0.95, 0.3])
    may('s50', (0, *theo('vl', -30, 1.45, 0, -0.16), 36))
    # s50: ghế sát vách, ngả ra là đầu chìm vào vách -> kéo ghế ra trước
    for h in s['s50']['hu']:
        if h['loai'] == 'ghe': h['vi'] = [-5.0, 0.25, -1.75]
    for i, h in enumerate(hd('s50')): h['ghe'] = [-5.0, 0.7, -1.75]; h['p']['spine'] = [-0.08, 0, 0]
    # soát nháp 02/01: dưới hiên giữa trưa mặt cháy trắng, nền đen kịt → bớt tương phản, thêm sáng bù
    for x in S:
        b = x.get('boicanh'); b = b.get('ma') or b.get('loai') if isinstance(b, dict) else b
        if b == 'hnp-khu' and x.get('gio') == 'trua': x['dienanh'] = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
    s['s09']['dienanh'] = dict(phoi=1.5, do_max=1.5)
    may('s04', (0, *theo('vl', -40, 1.5, 0.05, -0.2), 38))
    may('s08', (0, [0.4, 1.35, 2.9], [0.2, 0.75, 0.1], 46))
    may('s38', (0, *theo('vl', -20, 1.0, 0, -0.08), 32)); may('s54', (0, *theo('vl', -20, 0.95, 0, -0.08), 32))
