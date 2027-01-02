# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
import re, math
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    for x in S:  # nháp tối quá: nâng sáng chung
        loc = (x.get('hk') or {}).get('loc') or ''
        if x['ma'] != 's02' and 'brightness' in loc: x['hk']['loc'] = re.sub(r'brightness\(([\d.]+)\)', lambda m: 'brightness(%.2f)' % min(1.05, max(0.92, float(m[1]) * 1.35)), loc)
    for ma in ('s14', 's20', 's21', 's23', 's24'):  # nói chuyện/nhìn nhau: mở mắt
        for k in ('lvc', 'lpn'):
            if k in s[ma]['nv']: s[ma]['nv'][k]['mo_mat'] = True
    may('s05', (0, [1.15, 0.95, 2.3], [0.45, 0.72, -0.1], 42)); s['s05']['cuu_khung'] = False
    may('s09', (0, [18.6, 25.0, 4.6], [25.4, 27.4, 0.1], 48))
    may('s14', (0, [18.2, 8.6, 0.6], [9.2, 7.5, 0], 44)); s['s14']['cuu_khung'] = False
    v, n = theo('lvc', 24, 1.35, 0, -0.08); may('s21', (0, v, n, 32))
    v, n = theo('pnt', 55, 6.5, -1.2, 1.3); may('s27', (0, v, n, 44))
    for a in s['s29']['nv']['pnt']['hd']: a['p']['handR'] = [-0.28, 1.15, 0.5]; a['p']['handL'] = [0.28, 1.15, 0.5]
    v, n = theo('pnt', -28, 2.0, 0, -0.2); may('s29', (0, v, n, 34))
    for ma, g in (('s33', -10), ('s43', -12), ('s46', 20)): v, n = theo('pnt', g, 1.0, 0, -0.06); may(ma, (0, v, n, 30))
    s['s38']['cuu_khung'] = False
    def nga(ma, k, x0, z0, t0):  # trưởng lão ngồi trên khối ngọc → giật người, ngã xuống, nằm lại
        r = math.hypot(x0, z0); ux, uz = -x0 / r, -z0 / r; px, pz = -uz, ux
        hg = math.degrees(math.atan2(ux, uz)); hd = s[ma]['nv'][k]['hd']; hd[0]['t0'] = t0
        hd.insert(0, dict(hd='toa-thien', vi=[x0, z0], cao=6.5, huong=hg)); hd.append(dict(hd='nga', vi=[x0 + ux * 0.9, z0 + uz * 0.9], huong=hg + 20, day=99, t0=t0 + 0.8))
        c = [x0 + ux * 5.0 + px * 1.6, 6.6, z0 + uz * 5.0 + pz * 1.6]; c2 = [x0 + ux * 5.0 + px * 2.2, 3.4, z0 + uz * 5.0 + pz * 2.2]
        may(ma, (0, c, [x0, 6.5, z0], 46), (t0 + 0.2, c, [x0, 6.2, z0], 46), (t0 + 1.0, c2, [x0 + ux, 0.5, z0 + uz], 44)); s[ma]['cuu_khung'] = False
    nga('s08', 'tc5', -3.85, -9.23, 0.4); nga('s31', 'tc2', -3.8, 9.25, 0.6)
    for ma in ('s44', 's51'): may(ma, (0, [1.7, 1.45, 0.3], [-1.6, 0.95, 0.05], 42)); s[ma]['cuu_khung'] = False
    v, n = theo('cm', -32, 1.5, 0, -0.25); may('s52', (0, v, n, 34))
    v, n = theo('pnt', 38, 1.7, 0, -0.3); may('s53', (0, v, n, 36))
    for h in s['s14']['hu']:
        if h['loai'] == 'nui-den': h['duong'] = [[0, 8, 340, 0, 260]]  # núi sát quá, máy lọt vào trong núi
    may('s38', (0, [-3.5, 4.2, 0], [9.2, 5.0, 0], 46))
    s['s44']['nv']['lvc']['hd'] = s['s44']['nv']['lvc']['hd'][:1]
    for h in s['s10']['hu']:
        if h['loai'] == 'nui-den': h['duong'] = [[0, 8, 200, 0, 165]]; h['lua'] = 0.3
    s['s10'].pop('cham', None); may('s10', (0, [-60, 10, 92], [0, 120, 0], 72)); s['s10']['cuu_khung'] = False
    may('s14', (0, [14.0, 8.5, 0], [9.2, 7.5, 0], 74))
    for h in s['s53']['hu']:
        if h['loai'] == 'vat-bay': h['den'] = 1.0
    # v3 (02/01/2027): núi đen nổi khối, hai trưởng lão đã quỳ sẵn, núi nham thạch trùm kín trời
    for ma in ('s44', 's51'):
        for d in s[ma]['nv'].values():
            if d['hd'][0]['hd'] == 'quy': d['hd'][0]['t0'] = -3
    for h in s['s37']['hu']:
        if h['loai'] == 'nui-den': h['duong'] = [[0, 6, 292, 0, 260], [3.6, 6, 286, 0, 260]]
    for ma in ('s01', 's04', 's09', 's10'): s[ma]['hk']['loc'] = s[ma]['hk'].get('loc', '') + ' brightness(1.25)'
