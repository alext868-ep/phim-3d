# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    for x in S:
        if x['boicanh'] == 'mong-canh' and x.get('gio') == 'sang': x['gio'] = 'dem'  # đèn ban ngày làm sàn mộng cảnh xanh gắt, áo cháy đỏ
    nv = s['s09']['nv']['vl']; nv['mo_mat'] = True; nv['khong_chop'] = True  # ngẩng lên, mắt sáng
    v, n = theo('vl', 18, 0.95, -0.08, -0.03); may('s09', (0, v, n, 30))
    s['s06']['nv']['vl']['mo_mat'] = True
    s['s11b']['hk']['loc'] = 'brightness(0.95) saturate(0.8)'
    s['s19']['nv']['vl']['hd'][0]['p'] = dict(head=[-0.45, 0, 0])
    v, n = theo('lvc', 28, 1.9, -0.35, -0.1); may('s26', (0, v, n, 34))
    v, n = theo('pnt', 32, 2.6, 0.1, -0.35); may('s30', (0, v, n, 34))
    v, n = theo('pnt', 22, 2.1, -0.2, -0.3); may('s33', (0, v, n, 34))
    v, n = theo('pnt', 50, 4.2, -0.9, 0.75); may('s46', (0, v, n, 46))
    s['s48']['cuu_khung'] = False; s['s48']['nv']['vl']['hd'][1]['lui'] = True
    for h in s['s30']['hu']:
        if h['loai'] == 'nui-den': h['tay'] = 'pnt'; h['duong'] = [[0.5, 0, 0, 0, 0.001], [1.0, 0, 0, 0, 0.2], [3, 0, 0, 0, 0.22]]
    p = s['s33']['nv']['pnt']['hd'][0]['p']; p['handR'] = [-0.06, 1.1, 0.36]; p['handL'] = [0.06, 1.1, 0.36]
    v, n = theo('pnt', 24, 2.5, 0, -0.35); may('s30', (0, v, n, 36))
    s['s10b'].update(boicanh='rung', bc={}, hu=[dict(loai='hoi-nuoc', vi=[0, 0, 0], r=5, tu=0), dict(loai='hoi-nuoc', vi=[2, 0, -4], r=6, tu=0)])  # đất cực âm: rừng chết trong đêm, hàn khí là mặt đất
    s['s10b']['hk']['loc'] = 'brightness(0.75) saturate(0.35)'; may('s10b', (0, [0, 1.1, 7], [0, 0.9, 0], 48))
    hd = s['s51']['nv']['tc3']['hd']; hd[0]['t0'] = 0.7
    hd.insert(0, dict(hd='toa-thien', vi=[-9.23, 3.85], cao=6.5, huong=74)); s['s51']['cuu_khung'] = False  # trước: người ngồi ngoài khung, chỉ thấy lưng rơi
    may('s51', (0, [-4.6, 6.6, 5.6], [-9.2, 6.6, 3.85], 46), (0.9, [-4.6, 6.6, 5.6], [-9.2, 6.3, 3.85], 46), (1.7, [-5.0, 3.6, 6.4], [-8.7, 0.5, 4.4], 44))
    hd.append(dict(hd='nga', vi=[-8.9, 4.2], huong=60, day=99, t0=1.5))
    # v3 vòng 2 (02/01/2027): trưởng lão mỗi người một mặt, một dáng; Phác Nam Tử ngửa mặt phun khí, không cắt ngang trán
    MAS = ['cam-bao-lao', 'ao-anh-lao-gia', 'cam-bao-lao', 'lao-gia-dan-vo-phong']; TAYS = ['sau', 'buong', 'khoanh', 'mot-tay-sau', 'chap']
    for ma in ('s22', 's25'):
        for i, d in enumerate(d for d in s[ma]['nv'].values() if d['ma'] == 'cam-bao-lao'):
            d['ma'] = MAS[i % 4]; d['co'] = [1, 0.96, 1.04][i % 3]
            for h in d['hd']:
                if h['hd'] == 'dung': h['tay'] = TAYS[i % 5]
    p = s['s33']['nv']['pnt']['hd'][0]['p']; p['head'] = [-0.55, 0, 0]; v, n = theo('pnt', 62, 2.5, -0.1, -0.1); may('s33', (0, v, n, 36))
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
    # v3 (soát nháp 02/01/2027): bốn câu của Tư Đồ Nam chỉ có khối đỏ → xen Vương Lâm nghe; s20 tán cây che khung; s41 tay áo che mặt
    import copy
    def C(n, goc, xa=1.15, fov=34, cao=0.03, lech=-0.1): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def W(v, n, fov=42): return dict(vi=v, nhin=n, fov=fov)
    def cat(m, *L): s[m]['may'] = [dict(d, t=t) for t, d in L]; s[m]['cuu_khung'] = False; s[m]['phu_thoai'] = False
    for m in ('s04', 's07', 's10', 's12'): s[m]['nv'] = dict(vl=copy.deepcopy(s['s11']['nv']['vl'])); s[m]['nv']['vl']['hd'][0]['mo_mat'] = True; s[m]['hu'][0]['noi'] = [[0.2, 12]]
    KHOI = W([0.6, 2.0, 0.5], [0, 4.6, -6], 44); LUNG = W([0.9, 1.5, 2.6], [0, 3.1, -6], 46); NGANG = W([-2.6, 1.3, 1.6], [0.5, 2.0, -3.5], 50)
    cat('s04', (0, LUNG), (3.5, C('vl', 24, 1.1)))
    cat('s07', (0, C('vl', -22, 1.1)), (3.3, KHOI), (6.6, NGANG))
    cat('s10', (0, KHOI), (4.1, C('vl', 18, 1.05)), (6.7, LUNG))
    cat('s12', (0, NGANG), (3.6, C('vl', -18, 1.15, 38, 0, -0.22)), (7.4, KHOI))
    s['s12']['nv']['vl']['hd'][0]['p'] = dict(handR=[-0.05, 0.98, 0.24], fingR='palm', head=[0.06, 0, 0])
    cat('s20', (0, dict(W([-34, 7, 24], [-2, 15, -6], 52), den=W([-30, 7.5, 22], [-1, 16, -6], 50))), (4.6, W([-24, 6, 14], [4, 24, -10], 58)))
    cat('s41', (0, C('tc2', 30, 1.1, 32, 0.08, -0.14)))
