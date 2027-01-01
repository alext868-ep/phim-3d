# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    # Tôn Đại Trụ thấp: vuốt râu thành đưa tay lên trán, tay áo che kín mặt
    s['s48']['nv']['ton']['hd'][0]['tay'] = 'sau'; s['s51']['nv']['ton']['hd'][0]['tay'] = 'sau'
    h = s['s56']['nv']['ton']['hd'][0]; h['hd'] = 'tu-the'; h.pop('tay'); h['p'] = dict(handR=[-0.07, 1.12, 0.24], fingR='cam')
    s['s54']['nv']['ton']['hd'] = [dict(hd='tu-the', vi=[-2.2, 3.7], huong=-80, p=dict(handR=[-0.3, 0.95, 0.38], fingR='palm'))]
    # s22: lùi sát vách quá, đầu chui vào đá
    s['s22']['nv']['vl']['hd'][1]['vi'] = [-1.05, -0.3]; may('s22', (0, [1.1, 1.35, 1.0], [-1.1, 1.0, -0.25], 42))
    # s21: Vương Lâm đi khuất ngay sau lưng Trương Cuồng
    s['s21']['nv']['vl']['hd'][1].update(den=[3.0, 3.2]); may('s21', (0, [-6.3, 1.7, 5.2], [-1.6, 1.1, 2.0], 46))
    for m in ('s10', 's32'): s[m]['may'][0]['nhin']['lech'] = [0, 0.02, 0]
    s['s06']['may'][0]['vi'].update(goc=40, xa=0.95)
    s['s29'].update(gio='sang'); s['s29']['may'] = [dict(t=0, vi=[-5.5, 1.8, 6.5], nhin=[3, 4.6, -3], fov=52)]
