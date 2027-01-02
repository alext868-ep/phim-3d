# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    may('s08', (0, [-1.5, 1.3, 0.7], [0.9, 0.8, -1.9], 44))
    may('s34', (0, [10.0, 1.5, -0.9], [11.5, 1.2, 1.9], 44))
    may('s37', (0, [9.9, 1.5, -1.1], [11.5, 1.2, 1.3], 42))
    may('s48', (0, [12.4, 1.3, 4.6], [10.0, 1.0, 1.9], 46))
    for n in ('n1', 'n2'): s['s34']['nv'][n]['che_mat'] = True  # cố ý bịt mũi
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    # soát nháp: khung đầu tối om, người nói quay lưng, hàng bom nằm sau gót chân
    may('s24', (0, [6.6, 1.9, 6.6], [9.6, 1.15, 0.9], 48)); s['s24']['cuu_khung'] = False
    may('s28', (0, [11.9, 1.45, 2.5], [9.85, 1.15, 0.9], 38))
    may('s52', (0, [11.5, 1.45, 2.9], [9.85, 1.15, 1.0], 38))
    s['s46']['nv']['ls']['hd'][0]['vi'] = [10.0, -0.5]; may('s46', (0, [10.9, 0.85, 1.9], [10.0, 0.5, -0.1], 46))
    v, n = theo('ls', 18, 1.3, 0.03, -0.08); may('s58', (0, [9.8, 1.5, 4.0], [11.35, 1.15, 2.25], 42), (5.4, v, n, 36))
    may('s24', (0, [11.9, 1.9, 4.0], [8.4, 1.0, 1.9], 54)); may('s46', (0, [10.55, 1.25, 1.75], [10.0, 0.42, 0.0], 52))
    # bản nét: bom thối nổ ban đêm phải thấy rõ — chớp, khói xanh xám sáng màu, máy gần hơn
    x = s['s33']; may('s33', (0, [11.0, 1.55, 1.3], [12.6, 1.15, -2.3], 50)); x['cuu_khung'] = False
    x['hu'] = [h for h in x['hu'] if h['loai'] != 'khoi']
    for h in x['hu']:
        if h['loai'] == 'bui-no': h.update(mau=[0.3, 0.32, 0.28], co=1.5, vi=[12.8, 0.8, -1.9])
    x['hu'] += [dict(loai='tia-lua', vi=[12.8, 1.05, -2.0], tu=0.55, mau='vang', co=1.6, n=90),
                dict(loai='khoi', vi=[12.6, 0.5, -1.9], tu=0.6, den=2.2, toc=0.9, n=70, cao=2.0, co=0.42, a=0.26, gio=0.1, mau=[0.5, 0.62, 0.42])]
