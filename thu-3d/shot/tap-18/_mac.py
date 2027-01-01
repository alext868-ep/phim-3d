# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    for m in ('s05', 's09', 's11', 's15'): s[m].setdefault('bc', {})['tuongTruoc'] = True  # nhìn ra cửa: hở trời trắng
    s['s15']['hk']['loc'] = 'brightness(1.1)'
    may('s09', (0, *theo('vl', 15, 1.0, 0, -0.1), 32))
    # s40: hồ lô che kín mặt → nhìn từ bên, hồ lô ở dưới mặt
    may('s40', (0, *theo('vl', 38, 1.15, 0.02, -0.2), 36)); s['s40']['nv']['vl']['hd'][0]['p']['handR'] = [-0.12, 0.72, 0.34]
    may('s32', (0, [1.0, 1.5, -1.5], [-0.5, 1.05, 1.0], 56)); may('s41', (0, [1.0, 1.5, -1.5], [-0.6, 1.1, 0.9], 56))
    may('s43', (0, *theo('vl', 15, 1.5, 0.05, -0.22), 34))
    s['s43']['nv']['vl']['hd'][0]['vi'] = [6.85, -2.9]  # lún trong vách, chỉ lòi đầu
    s['s08'].setdefault('bc', {})['tuongTruoc'] = True
    s['s06']['nv']['ma']['hd'][0]['p']['handR'] = [-0.3, 0.72, 0.36]
    s['s17']['nv']['vt']['hd'][0]['huong'] = 125
    s['s17']['nv']['vl']['hd'][1]['huong'] = -30
