# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    may('s08', (0, [-1.5, 1.3, 0.7], [0.9, 0.8, -1.9], 44))
    may('s34', (0, [10.0, 1.5, -0.9], [11.5, 1.2, 1.9], 44))
    may('s37', (0, [9.9, 1.5, -1.1], [11.5, 1.2, 1.3], 42))
    may('s48', (0, [12.4, 1.3, 4.6], [10.0, 1.0, 1.9], 46))
    for n in ('n1', 'n2'): s['s34']['nv'][n]['che_mat'] = True  # cố ý bịt mũi
