# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    v, n = theo('ad', 42, 1.5, 0.02, -0.1); may('s09', (0, v, n, 36))
    s['s09']['nv']['ad']['hd'][0]['p']['handR'] = [-0.3, 1.02, 0.38]
    # bom nổ trong tay: mặt đen nhẻm nhưng vẫn phải thấy mắt, miệng
    s['s17']['nv']['th2']['mau'] = [0.2, 0.19, 0.19]; s['s17']['hu'] = [h for h in s['s17']['hu'] if h['loai'] != 'suong-den']
    v, n = theo('ltu', 24, 1.3, 0.02, -0.08); may('s31', (0, v, n, 34))
    may('s44', (0, [-1.5, 5.2, 9.6], [0.3, 1.0, -1.5], 56))
    for h in s['s53']['hu']:
        if h['loai'] == 'bui-no': h.update(co=1.0, mau=[0.75, 0.55, 0.25])
    v, n = theo('tc', -24, 1.6, 0.05, -0.1); may('s62', (0, v, n, 36))
    may('s64', (0, [2.2, 1.35, -1.4], [5.4, 1.3, 1.5], 46))
    s['s66']['may'] = [dict(t=0, vi=[1.5, 4.2, 8.6], nhin=[0.4, 1, 0], fov=54, den=dict(vi=[-1.0, 6.2, 9.4], fov=58))]
    s['s17']['nv']['th2']['toi'] = 0.025; s['s17']['nv']['th2'].pop('mau')
    for h in s['s17']['hu']:
        if h['loai'] == 'khoi': h['vi'] = [-2.3, 1.2, 0.3]  # khói ở sau lưng, không phủ lên mặt
    for x in S:
        for d in (x.get('nv') or {}).values():
            if d.get('ma') == 'tu-y-hnp': d['co'] = 1.15  # người lớn, trước đứng cạnh Trương Cuồng trông như trẻ con
    for m, td in (('s18', 0.06), ('s21', 0.06)): s[m]['nv']['th2']['toi'] = td; s[m]['nv']['th2'].pop('mau', None)
    v, n = theo('cm', 34, 1.5, 0.0, -0.22); s['s26']['may'] = [dict(t=0, vi=v, nhin=n, fov=38)]; s['s26']['nv']['cm']['hd'][0]['p']['handR'] = [-0.28, 1.1, 0.4]
    for m in ('s65', 's66'):  # khe nứt chạy ngang mặt đài, rộng đủ thấy từ trên cao
        for h in s[m]['hu']:
            if h['loai'] == 'vet-nut': h.update(vi=[3.95, 0.605, 0.6], dai=8.3)
            if h['loai'] == 'bui-no': h['co'] = 0.7

    # Máy động cho trận Lữ Tung – Hứa Mộc (trước toàn cú xa đứng yên): thấp, gần, qua vai, trượt nhẹ. Hai người ở (−1,·,−0.4) và (1.6,·,0), mặt đài y 0.6
    def mv(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    mv('s10', (0, [-3.3, 1.5, 2.2], [0.9, 1.5, 0.0], 46), (3, [-3.0, 1.5, 2.4], [0.6, 1.5, 0.0], 44))
    mv('s16', (0, [-0.2, 1.2, 3.6], [-1.45, 1.85, 0], 44))
    mv('s33', (0, [1.9, 1.6, 2.9], [-1.2, 1.6, -0.5], 50))
    mv('s50', (0, [-2.3, 1.95, 1.0], [1.3, 1.6, -0.1], 48), (4.6, [-1.7, 1.3, 2.6], [0.6, 1.65, -0.2], 48))
    mv('s52', (0, [0.9, 0.95, 3.9], [0.3, 1.65, -0.2], 50), (3.6, [-0.3, 0.95, 3.7], [0.3, 1.65, -0.2], 50))
    mv('s53', (0, [0.3, 1.1, 4.4], [0.3, 1.65, -0.2], 50))
    mv('s56', (0, [2.9, 1.7, 2.6], [0.1, 1.75, -0.2], 52), (3.6, [2.5, 1.5, 3.0], [0.1, 1.75, -0.2], 52))
    for m in ('s53', 's56'):
        for h in s[m]['hu']:
            if h['loai'] == 'va-cham': h.update(co=1.1, vi=[0.35, 1.9, -0.2])
            if h['loai'] == 'loe-diem': h['co'] = 1.2
    s['s53']['nv']['ltu']['hd'] = [dict(hd='tu-the', vi=[-1.0, -0.4], huong=90, p=dict(cao=0.6, handR=[-0.2, 1.2, 0.5], fingR='palm'))]; s['s53']['nv']['hm']['hd'] = [dict(hd='tu-the', vi=[1.6, 0.0], huong=-90, p=dict(cao=0.6, handR=[-0.1, 1.15, 0.4], handL=[0.1, 1.1, 0.38], fingR='chi', fingL='chi'))]
    mv('s58', (0, [-3.2, 0.95, 1.6], [0.6, 2.5, -0.1], 56))
    for h in s['s53']['hu']:
        if h['loai'] == 'bui-no': h.update(co=0.45, mau=[0.55, 0.5, 0.42])
