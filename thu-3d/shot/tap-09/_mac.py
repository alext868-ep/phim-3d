# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def sua(m, nv, tay, **p):
        for h in s[m]['nv'][nv]['hd']:
            if 'p' in h and tay in h['p']: h['p'][tay] = p['v']
    def doi(m, nv, huong):
        for h in s[m]['nv'][nv]['hd']:
            if 'huong' in h: h['huong'] = huong
    # phòng hở vách trước: cảnh nào máy nhìn ra phía trước thì dựng vách + cửa
    for m in ('s03', 's40', 's41', 's46'): s[m]['bc'] = dict(s[m]['bc'], tuongTruoc=True)
    s['s01']['nv']['th'] = dict(ma='truong-ho', hd=[dict(hd='nam', vi=[1.4, -0.35], huong=-70, cao=0.48, nghieng=True)])
    # s03: thấy mặt người nói (Vương Lâm), rồi Trương Hổ nghe
    s['s03']['may'] = [dict(t=0, kieu='ots', nv='vl', doi='th'), dict(t=4.6, vi=[1.6, 1.5, 1.6], nhin=[0.2, 1.0, -0.6], fov=44)]; sua('s03', 'th', 'handR', v=[-0.1, 0.95, 0.3])
    may('s06', (0, *theo('vl', 32, 1.5, 0.05, -0.32), 36)); may('s08', (0, [-1.5, 1.25, 1.5], [0.1, 0.45, -0.7], 44))
    # s09-s17: hai người đứng quay lưng vào nhau rồi ngoái cổ -> quay mặt vào nhau (Vương Lâm nhìn -z, Lưu nhìn +z)
    for m in ('s09', 's10', 's11', 's12', 's13', 's14', 's15', 's16', 's17'):
        if 'vl' in s[m]['nv']: doi(m, 'vl', 180)
        if 'luu' in s[m]['nv']: doi(m, 'luu', 0)
    for h in s['s14']['nv']['luu']['hd']: h.pop('tu_huong', None)
    sua('s10', 'luu', 'handR', v=[-0.12, 0.85, 0.3]); sua('s10', 'luu', 'handL', v=[0.12, 0.85, 0.3])
    h = s['s12']['nv']['luu']; h.pop('cam'); h['hd'][0]['p']['handR'] = [-0.14, 1.0, 0.28]; h['hd'][1]['p']['handR'] = [-0.3, 1.0, 0.35]
    for m in ('s11', 's13', 's15'): may(m, (0, *theo('vl', -28, 0.9), 32))
    may('s12', (0, *theo('luu', 25, 1.15), 34)); may('s14', (0, *theo('luu', 22, 1.1), 34)); may('s16', (0, *theo('luu', 20, 0.85), 30))
    # s18: nghĩ dài -> dừng lại, cận mặt
    s['s18']['nv']['vl']['hd'] = s['s18']['nv']['vl']['hd'][:3]; may('s18', (0, [3.0, 1.5, 4.4], [3.2, 1.1, 0], 46), (1.9, *theo('vl', 28, 0.95), 32))
    # s19-s21: cũng quay lưng vào nhau
    for m in ('s19', 's20'): doi(m, 'by', 0); doi(m, 'vl', 180)
    h = s['s21']['nv']['by']['hd']; h[0]['huong'] = 0; h[1].update(huong=160, tu_huong=0)
    may('s19', (0, [1.15, 1.35, 12.5], [0.0, 1.45, 9.6], 40))
    may('s28', (0, [-1.5, 1.55, 2.5], [0.95, 0.95, 0.5], 50)); may('s29', (0, [1.5, 1.5, 2.1], [-0.6, 0.95, -0.4], 46))
    # hồ lô cầm trước ngực, không che mặt
    for m in s:
        t = s[m].get('nv', {}).get('ton')
        if t and t.get('cam') and m not in ('s33', 's40', 's29'):
            for h in t['hd']:
                p = h.get('p') or {}
                if p.get('handR', [0, 0])[1] == 1.2: p['handR'] = [-0.12, 0.98, 0.33]
                if p.get('handL', [0, 0])[1] == 1.15: p['handL'] = [0.08, 0.94, 0.33]
    s['s32']['may'] = [dict(t=0, kieu='ots', nv='vl', doi='ton'), dict(t=5.0, vi=[-1.6, 1.55, 2.3], nhin=[0.9, 1.1, 0.6], fov=46)]
    may('s33', (0, *theo('ton', 38, 0.95, 0.05, 0.0), 32)); sua('s35', 'vl', 'handR', v=[-0.16, 1.5, 0.08])
    may('s37', (0, *theo('ton', 12, 0.62, 0.12, 0.09, 'tayP'), 30))
    for m, g, x in (('s31', 28, 1.05), ('s34', 25, 0.9), ('s36', 20, 0.95), ('s43', 20, 0.95), ('s45', 25, 0.9), ('s47', 28, 1.2)): may(m, (0, *theo('ton', g, x, 0.02, -0.16), 32))
    may('s49', (0, *theo('vl', -35, 0.9), 32), (4.4, *theo('vl', -12, 1.5), 40), (8.8, *theo('vl', -58, 1.0), 32)); s['s49']['phu_thoai'] = False; s['s28']['tran_tu_dong'] = False  # s49: góc phụ tự chèn chúi vào đỉnh đầu; s28: bị nhấc chứ không đánh
    may('s50', (0, [1.15, 1.3, -1.35], [0.15, 0.72, -1.9], 40))
    s['s54']['nv']['vl'].pop('cam')
    for k in ('handL', 'handR'): x = s['s57']['nv']['vl']['hd'][0]['p'][k]; x[1], x[2] = 0.8, 0.34
    may('s58', (0, *theo('vl', 40, 1.65, 0.15, -0.3), 36)); may('s62', (0, *theo('vl', 30, 1.65, 0.15, -0.3), 36))
    for m in ('s62', 's63'): s[m]['dienanh'] = dict(tia_sang=0)
    # Vương Lâm đứng lẫn vào cánh cửa -> dịch ra giữa phòng
    dich = {(2.0, 1.4): [1.6, 0.85], (1.5, 1.2): [1.35, 0.8]}
    for m in s:
        if not ('s28' <= m <= 's49') or 'vl' not in s[m].get('nv', {}): continue
        for h in s[m]['nv']['vl']['hd']:
            for k in ('vi', 'den', 'tu'):
                if k in h and tuple(h[k]) in dich: h[k] = dich[tuple(h[k])]
    for h in s['s08']['nv']['vl']['hd']: h['vi'] = [-0.15, -0.25]
    s['s10']['nv']['luu'].pop('cam')
    sua('s33', 'ton', 'handR', v=[-0.04, 1.24, 0.27])
    s['s35']['nv']['vl']['hd'] = [dict(hd='dung', vi=[1.6, 0.85], huong=-90, tay='giai-thich')]
    may('s63', (0, *theo('vl', 75, 0.9), 32)); may('s66', (0, *theo('ton', 28, 0.95), 32))
    may('s63', (0, *theo('vl', 52, 0.95), 32))
    for m, n, g, x in (('s16', 'luu', 20, 1.0), ('s34', 'ton', 25, 1.0), ('s36', 'ton', 20, 1.1), ('s43', 'ton', 20, 1.1), ('s45', 'ton', 25, 1.05), ('s66', 'ton', 28, 1.05)): may(m, (0, *theo(n, g, x, 0.02, -0.07), 32))
    may('s20', (0, [-1.3, 1.45, 14.6], [0.25, 1.5, 8.5], 42)); may('s38', (0, [1.9, 1.0, 2.4], [0.2, 1.25, 0.3], 42)); may('s31', (0, *theo('ton', 28, 1.25, -0.05, -0.1), 32))
    for h in s['s38']['nv']['ton']['hd']:
        if 'p' in h: h['p']['handR'] = [-0.2, 0.78, 0.28]
    s['s08']['may'].append(dict(t=2.8, vi=[-1.6, 1.45, 2.0], nhin=[0.0, 0.95, -0.5], fov=44))
    # s48: nói hết câu (9.5 s) rồi mới cưỡi mây đi
    x = s['s48']; x['dai'] = max(x['dai'], 11.0); t = x['nv']['ton']; t['hd'][1].update(t0=9.3, duong=[[9.3, 0.15, 0, 0.3], [10.6, 0.4, 0.6, 3.5]]); t['an'] = [[10.3, True]]
    x['hu'] = [dict(h, tu=9.3, den=10.3) if h.get('loai') == 'may-bay' else h for h in x['hu']]; x['am'] = dict(sfx=[['vut', 9.3, 0.4, 0.8]])
    h57 = s['s57b']['nv']['vl']['hd']  # tay giơ che mặt (đang ngồi: 0.98 = miệng)
    h57[0]['p'].update(handR=[-0.1, 0.78, 0.42], handL=[0.12, 0.78, 0.4]); h57[1]['p'].update(handR=[-0.14, 0.76, 0.34])
    s['s57b']['bc'] = dict(s['s57b'].get('bc') or {}, tuongTruoc=True)
