# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    for ma in ('s04', 's05', 's06', 's10'):  # tay cao che mặt: hạ xuống ngang ngực, dang ra
        for a in s[ma]['nv']['pnt']['hd']:
            a['p']['handR'] = [-0.34, 1.1, 0.5]
            if 'handL' in a['p']: a['p']['handL'] = [0.3, 1.1, 0.48]
    v, n = theo('pnt', -28, 1.9, 0, -0.25); may('s04', (0, v, n, 36))
    v, n = theo('pnt', -75, 1.15, 0.1, 0.1, 'tayP'); may('s06', (0, v, n, 36))
    v, n = theo('pnt', -25, 1.6, 0, -0.16); may('s10', (0, v, n, 32))
    may('s07', (0, [1.7, 1.45, 0.3], [-1.6, 0.95, 0.05], 42)); s['s07']['cuu_khung'] = False
    may('s09', (0, [0.6, 2.2, 7.2], [-2.4, 2.6, 0], 52)); s['s09']['cuu_khung'] = False
    may('s16', (0, [1.8, 2.2, 3.4], [-4.8, 3.0, -1.4], 58)); s['s16']['cuu_khung'] = False
    for a in s['s18']['nv']['vt']['hd']: a['p']['head'] = [0.18, 0, 0]
    v, n = theo('vt', 12, 0.95, -0.22, -0.03); may('s18', (0, v, n, 30))
    v, n = theo('dh', 12, 1.0, -0.3, -0.03); may('s20', (0, v, n, 30))
    v, n = theo('chu', 14, 1.0, -0.05, -0.05); may('s21', (0, v, n, 30))
    s['s34']['nv']['vt']['hd'][0]['den'] = [-5.1, -0.6]; s['s34']['nv']['vt']['hd'][1]['vi'] = [-5.1, -0.6]
    may('s34', (0, [-2.4, 2.0, 2.4], [-5.2, 1.1, -0.6], 48)); s['s34']['cuu_khung'] = False
    for ma in ('s33c', 's35'): s[ma]['cuu_khung'] = False
    may('s43', (0, [-5, 15, 27], [0, 1.5, -4], 52), (4, [-5, 11, 23], [0, 1.5, -4], 52))
    v, n = theo('vl', 28, 1.2, -0.05, -0.08); may('s42', (0, v, n, 32))
    # duong-nui: mặt đường ở |z| < 1.4, ngoài đó là sườn dốc nên đi chéo bị lún
    for k, a, b in (('x0', [4, 0.6], [0, 0.4]), ('x1', [6, -0.5], [2, -0.5]), ('x2', [8, 0.7], [4, 0.6])): s['s33c']['nv'][k]['hd'][0].update(tu=a, den=b)
    may('s33c', (0, [-3, 2.9, 5.2], [3, 0.9, 0], 50))
    s['s35']['nv']['vh']['hd'][0].update(tu=[-3.2, 0], den=[4.5, 0.3]); may('s35', (0, [-6.6, 2.1, 1.0], [2, 0.9, 0.1], 46))
    may('s07', (0, [1.9, 1.5, 0.3], [-1.6, 1.15, 0.05], 46))
    for h in s['s41']['hu']: h['co'] = 2.0
    for ma in ('s32', 's33a', 's41'):
        for h in s[ma]['hu']: h['mau'] = 'lam2'
    # v3 vòng 2 (02/01/2027): hàng trưởng lão mỗi người một dáng, một cỡ; cận mặt không bị tóc che; quỳ sẵn từ khung đầu
    TAYS = ['sau', 'buong', 'khoanh', 'mot-tay-sau', 'buong', 'sau', 'chap', 'mot-tay-sau', 'khoanh', 'buong']; MAS = ['cam-bao-lao', 'ao-anh-lao-gia', 'cam-bao-lao', 'lao-gia-dan-vo-phong', 'cam-bao-lao']
    for ma in ('s11', 's12'):
        for i, (k, d) in enumerate((k, d) for k, d in s[ma]['nv'].items() if k.startswith('tc')):
            d['ma'] = MAS[i % 5]; d['co'] = [1, 0.96, 1.03, 0.98, 1.05][i * 3 % 5]
            for h in d['hd']:
                if h['hd'] == 'dung': h['tay'] = TAYS[i % 10]; h['vi'] = [h['vi'][0] + [0, -0.5, 0.25, -0.3][i % 4], h['vi'][1]]
    for ma in ('s15', 's16', 's30'):
        for (k, d), y in zip(s[ma]['nv'].items(), ['sau', 'khoanh', 'buong', 'mot-tay-sau', 'buong', 'sau', 'khoanh']):
            for h in d['hd']:
                if h['hd'] == 'dung': h['tay'] = y
    for d in s['s07']['nv'].values(): d['hd'][0]['t0'] = -3
    s['s18']['nv']['vt']['nhin'] = [[0, [0, 1.2, -1.2]], [2.2, [-3, 6, -1.2]], [2.9, [0, 0.9, -1.2]]]; v, n = theo('vt', 24, 1.05, 0, -0.05); may('s18', (0, v, n, 31))
    s['s20']['nv']['dh']['nhin'] = [[0, [0, 8, -2]]]; s['s20']['nv']['dh']['hd'] = s['s20']['nv']['dh']['hd'][:1]; v, n = theo('dh', 24, 1.1, 0, -0.05); may('s20', (0, v, n, 31))
    s['s21']['nv']['chu']['nhin'] = [[0, [1, 5, 1]], [1.6, [1, 0.9, 1.4]]]; v, n = theo('chu', -24, 1.05, 0, -0.05); may('s21', (0, v, n, 31))
    s['s13']['nv']['lvc']['nhin'] = [[0, [2, 8.5, -2]]]; v, n = theo('lvc', 24, 1.05, 0, -0.05); may('s13', (0, v, n, 31))
    s['s42']['nv']['vl']['nhin'] = [[0, [-8, 3.5, 1.5]]]
    # B14: đoàn bay tản hình chữ V, lệch cao thấp và thời điểm — hết cột người/ chuỗi hạt
    for x in S:
        B = [d for d in x.get('nv', {}).values() for h in d['hd'] if h['hd'] == 'dung-kiem' and len(h.get('duong', [])) == 2]
        if len(B) < 3: continue
        H = [next(h for h in d['hd'] if h['hd'] == 'dung-kiem') for d in B]; E0 = H[0]['duong'][1]; S0 = H[0]['duong'][0]; dat = S0[2] <= 0.7  # cất cánh từ đất hay đang bay
        dx, dz = E0[1] - S0[1], E0[3] - S0[3]; L = (dx * dx + dz * dz) ** 0.5 or 1; ux, uz = dx / L, dz / L
        for i, h in enumerate(H):
            k = (i + 1) // 2; b = (1 if i % 2 else -1) * k * 1.7; lui = k * 1.5 + (i * 37 % 10) * 0.09; cao = ((i * 53 % 10) / 10 - 0.45) * 2.0
            V = lambda P: [P[0], round(P[1] - ux * lui - uz * b, 2), round(P[2] + cao, 2), round(P[3] - uz * lui + ux * b, 2)]
            a, e = h['duong']; e = [e[0] + (i * 29 % 7) * 0.05] + E0[1:]
            h['duong'] = [a if dat else V([a[0]] + S0[1:]), V(e)]
            if i % 3: h.setdefault('p', {}); h['lech'] = h.get('lech', 0) + [0, 9, -8][i % 3]
    for ma, R in (('s17', [-7, 4, -2.5, 8, 1]), ('s16', [-4, 3.5, 0])):  # cất cánh toả quạt theo chiều ngang khung hình
        H = [h for d in s[ma]['nv'].values() for h in d['hd'] if h['hd'] == 'dung-kiem']
        for i, h in enumerate(H): a, e = h['duong']; h['duong'] = [a, [a[0] + 2.3 + 0.25 * (i % 3), round(-12 + R[i] * 0.75, 2), 11.5 + [0, 1.4, -1.6, 0.6, 2.2][i], round(-5 - R[i] * 0.66, 2)]]
    [x for x in S if x['ma'] == 's28'][0]['may'] = [dict(t=0, vi=[-4.7, 1.6, 4.9], nhin=[-5.4, 1.35, 3.0], fov=38)]  # góc ngang: thấy cả hai người (trước lưng Vương Lâm che Vương Hạo)
