# Sửa của Mac sau khi tự xem bản nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def hd(m, nv='vl'): return s[m]['nv'][nv]['hd']
    def tay(m, nv, i, **p): hd(m, nv)[i]['p'] = dict(hd(m, nv)[i].get('p') or {}, **p)
    diu = dict(vet=0, bloom=dict(manh=0.15))
    # uống linh tuyền: hồ lô ở miệng, máy phía tay không cầm
    tay('s01', 'vl', 0, handR=[0.0, 1.25, 0.17]); may('s01', (0, *theo('vl', 45, 1.3, 0, -0.12), 34))
    tay('s08b', 'vl', 0, handR=[0.0, 0.98, 0.17], head=[-0.2, 0, 0]); may('s08b', (0, *theo('vl', 50, 1.2, 0, -0.1), 34))
    may('s06', (0, [4.0, 1.7, 5.2], [5.0, 1.1, -1.0], 50))
    tay('s07', 'vl', 0, handR=[-0.08, 0.84, 0.34]); tay('s07', 'vl', 1, handR=[-0.05, 0.84, 0.2]); may('s07', (0, *theo('vl', 30, 1.15, 0, -0.24), 34))
    # đột phá: hạt sáng cháy trắng, người cụt đầu
    for m in ('s09', 's10', 's11', 's12', 's41', 's42', 's43'): s[m]['dienanh'] = dict(**diu)
    s['s09']['dienanh']['phoi'] = 0.8
    may('s10', (0, *theo('vl', 35, 1.35, 0.05, -0.26), 38)); may('s11', (0, *theo('vl', -30, 1.35, 0.05, -0.26), 38))
    # hoả cầu đầu ngón: xếp bằng thì tay dính gối -> quỳ, giơ ngón tay trước ngực
    for i, h in enumerate(hd('s25')): h.update(hd='quy', quy=0.01); tay('s25', 'vl', i, handR=[-0.1, 0.86 + 0.03 * (i == 1), 0.4])
    may('s25', (0, *theo('vl', -28, 1.1, 0.05, -0.22), 34))
    may('s27', (0, [2.2, 1.5, 1.5], [0.75, 0.62, -0.5], 40))
    # phòng Lưu: dựng vách trước, tay hạ khỏi mặt, bàn tay khí bớt trắng (vô hình)
    for x in S:
        if x.get('boicanh') == 'phong-luu' and not any(isinstance(m['vi'], list) and m['vi'][2] > 1.9 for m in x['may']): x['bc'] = dict(x.get('bc') or {}, tuongTruoc=True)
    tay('s34', 'th', 0, handR=[-0.25, 1.05, 0.48]); may('s34', (0, *theo('th', -25, 1.25, 0, -0.14), 34))
    may('s37', (0, [0.95, 1.5, 0.95], [2.15, 1.2, -0.35], 42)); may('s39', (0, [-1.7, 1.75, 1.5], [1.7, 1.05, -0.3], 42))
    for m in ('s40', 's44', 's45', 's48'):
        for i, h in enumerate(hd(m)):
            if 'handR' in (h.get('p') or {}): tay(m, 'vl', i, handR=[-0.24, 1.1 - 0.05 * (i == 1), 0.5])
    may('s45', (0, *theo('vl', 25, 1.0, 0, -0.1), 32))
    for m in ('s41', 's42', 's43'): s[m]['dienanh']['phoi'] = 0.75
    tay('s42', 'luu', 0, handR=[-0.3, 1.0, 0.5]); may('s42', (0, *theo('luu', -12, 1.1, 0, -0.1), 34))
    may('s47', (0, *theo('luu', -45, 0.95, 0, -0.06), 32))
    may('s52', (0, [-1.9, 1.55, 1.5], [1.6, 1.0, 0.1], 42))
    may('s42', (0, *theo('luu', -48, 1.0, 0, -0.1), 34)); may('s06', (0, [4.0, 1.7, 5.2], [3.2, 1.1, -1.0], 50))
    tay('s42', 'th', 0, handR=[-0.25, 0.95, 0.1], handL=[0.25, 0.95, 0.1])
    may('s43', (0, [0.1, 1.55, 2.0], [1.95, 0.95, 0.0], 50))  # bản nét: Lưu mất đầu
    hd('s20')[0].update(tu=[-3.4, 1.2], den=[3.9, 1.2], t1=3.6)  # chạy vụt qua, khung trống gần hết cảnh
