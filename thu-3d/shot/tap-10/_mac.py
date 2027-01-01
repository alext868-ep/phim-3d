# Sửa của Mac sau khi tự xem bản nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def hd(m, nv): return s[m]['nv'][nv]['hd']
    def tay(m, nv, i, **p): hd(m, nv)[i]['p'] = dict(hd(m, nv)[i].get('p') or {}, **p)
    sang = dict(phoi=1.3, den=0.0)
    # lão rình trên cây: tán lá che đầu (đã nâng tán trong engine), ngược sáng quá tối
    for m in ('s08', 's11', 's38'): s[m]['dienanh'] = dict(s[m].get('dienanh') or {}, **sang)
    may('s08', (0, [0.3, 0.9, 0.9], [2.5, 2.1, -2.2], 46))
    may('s16', (0, *theo('ton', -20, 1.5, -0.15, -0.15), 34))
    may('s38', (0, [0.3, 0.9, 0.9], [2.5, 2.1, -2.2], 46), (2.5, [1.5, 2.9, -0.9], [3.2, 2.85, -2.65], 40))
    # s13: cửa che nửa khung
    may('s13', (0, [-1.3, 1.5, 1.3], [0.45, 0.85, -0.3], 46))
    may('s14', (0, [-0.5, 1.4, 1.0], [1.05, 1.15, -0.5], 42))
    # s18: lá giàn che hồ lô -> nhìn nghiêng, tay hạ
    tay('s18', 'ton', 0, handR=[-0.12, 1.25, 0.32]); tay('s18', 'ton', 1, handR=[-0.14, 1.0, 0.3], handL=[0.14, 1.0, 0.3])
    may('s18', (0, *theo('ton', -95, 1.5, 0.05, -0.2), 38)); s['s18']['nv']['ton'].pop('an', None); s['s18']['dienanh'] = dict(**sang)
    tay('s20', 'ton', 0, handR=[-0.25, 1.05, 0.3]); tay('s20', 'ton', 1, handR=[-0.3, 1.0, 0.3], handL=[0.3, 1.0, 0.3]); may('s20', (0, *theo('ton', 25, 1.5, -0.1, -0.2), 38))
    # s21: máy ở sau lưng hai đệ tử, vại che -> quay lại nhìn mặt, lão đi ngang phía trước
    hd('s21', 'ton')[0].update(tu=[3.4, 1.3], den=[-0.4, 0.9], t1=5.6); may('s21', (0, [-1.5, 1.55, -1.7], [1.6, 1.15, 2.6], 46))
    # s24: cảm ơn xong mới đi
    hd('s24', 'vl')[2].update(t0=5.9, t1=6.9); tay('s24', 'ton', 1, handR=[-0.2, 1.05, 0.45])
    for m in ('s28', 's29', 's35'): s[m]['bc'] = dict(s[m]['bc'], tuongTruoc=True)
    tay('s30', 'vl', 1, handR=[0.0, 1.27, 0.17]); may('s30', (0, *theo('vl', 50, 1.25, 0, -0.1), 32))
    may('s32', (0, [-1.7, 1.35, 1.0], [0.05, 0.85, -0.65], 42)); may('s36', (0, [-1.7, 1.35, 1.2], [0.1, 0.95, -0.55], 44))
    may('s34', (0, [0.45, 0.75, 0.55], [-0.2, 0.6, -0.9], 38))
    may('s39', (0, *theo('ton', 22, 1.3, 0.05, -0.28), 36)); tay('s39', 'ton', 0, handR=[-0.12, 1.02, 0.38], handL=[0.14, 0.95, 0.36])
    # s44: người đứng lọt trong nhà, khung đen
    hd('s44', 'vl')[0].update(vi=[3.9, 0.9], huong=90); tay('s44', 'vl', 0, handR=[-0.08, 1.0, 0.42])
    for h in s['s44']['hu']:
        if h['loai'] == 'ban': h['vi'] = [4.55, 0, 0.9]
        if h.get('ten') == 'linh-thach': h['vi'] = [4.5, 0.95, 0.75]
    may('s44', (0, [5.3, 1.5, 2.5], [4.15, 1.1, 0.9], 40))
    may('s46', (0, [2.5, 1.5, 2.4], [0.3, 0.75, -0.6], 48))
    tay('s48', 'vl', 0, handR=[-0.06, 0.9, 0.36], handL=[0.08, 0.88, 0.36]); may('s48', (0, *theo('vl', -25, 1.0, 0.05, -0.2), 34))
    # Chính Viện: hoa giơ che mặt, tay che miệng thành giơ trời
    for m in ('s53', 's55', 's56', 's57', 's58', 's59', 's60', 's61', 's62'):
        for h in s[m]['nv'].get('vt', {}).get('hd', []):
            if 'handR' in (h.get('p') or {}): h['p']['handR'] = [-0.16, 1.02, 0.36]
    hd('s55', 'chu')[0] = dict(hd='dung', vi=[3.3, 0.9], huong=80, tay='chap', p=dict(head=[0.1, 0, 0.12])); may('s55', (0, *theo('chu', 25, 0.95, 0, -0.1), 32))
    may('s58', (0, *theo('vt', 22, 1.15, 0, -0.16), 34)); may('s56', (0, *theo('vt', -40, 1.2, 0, -0.16), 34))
    tay('s59', 'tu', 0, handR=[-0.12, 1.05, 0.3]); tay('s59', 'tu', 1, handR=[-0.42, 1.12, 0.42]); may('s59', (0, *theo('tu', 28, 1.1, 0, -0.14), 34))
    hd('s60', 'chu')[0]['huong'] = -25; may('s60', (0, *theo('chu', 15, 0.95, 0, -0.1), 30))
    for m in ('s13', 's14'):
        for h in hd(m, 'vl'):
            if h['hd'] == 'nam': h.update(vi=[-0.9, -0.35], huong=0)
    for x in S:  # đêm trong nhà nhìn ra trước là khoảng không -> dựng vách
        if x.get('boicanh') == 'trong-nha': x['bc'] = dict(x.get('bc') or {}, tuongTruoc=True)
    hd('s01', 'ton')[0].update(vi=[-3.0, 3.6]); tay('s01', 'ton', 0, handR=[-0.3, 1.1, 0.3]); may('s01', (0, [-1.0, 1.6, 6.4], [-3.9, 1.2, 3.6], 44))
    tay('s14', 'ton', 0, handR=[-0.16, 1.02, 0.34]); tay('s38', 'ton', 0, handR=[-0.1, 0.72, 0.32], head=[0.05, 0, 0])
