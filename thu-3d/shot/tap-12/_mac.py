# Sửa của Mac sau khi tự xem bản nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
# Nhớ: người NGỒI thì hông thấp hơn ~0.35 m — tay y 0.85 = ngực, 0.98 = miệng; đứng: 1.0 = ngực, 1.27 = miệng.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def hd(m): return s[m]['nv']['vl']['hd']
    def tay(m, i, **p): hd(m)[i]['p'] = dict(hd(m)[i].get('p') or {}, **p)
    for x in S:
        if x.get('boicanh') == 'trong-nha': x['bc'] = dict(x.get('bc') or {}, tuongTruoc=True)
    for m in ('s03', 's22'):
        for h in hd(m):
            if h['hd'] == 'nam': h.update(vi=[-0.9, -0.35], huong=-70 if h.get('nghieng') else 0)
    tay('s04', 0, handR=[-0.06, 0.9, 0.36], handL=[0.08, 0.88, 0.36]); may('s04', (0, *theo('vl', -25, 1.0, 0.05, -0.2), 34))
    may('s05', (0, [1.3, 1.2, 5.9], [-1.3, 0.6, 3.3], 46))
    tay('s06', 0, handR=[0.0, 0.98, 0.17]); tay('s07', 0, handR=[-0.05, 1.08, 0.14])
    may('s07', (0, *theo('vl', -20, 0.7, 0, -0.04), 30), (1.6, *theo('vl', -35, 0.55, 0.02, 0.0), 30))
    tay('s08', 0, handL=[0.12, 1.1, 0.32], handR=[-0.12, 1.1, 0.32], spine=[0.05, 0, 0]); may('s08', (0, *theo('vl', -22, 1.2, 0.05, -0.16), 34))
    for m, i in (('s11', 1), ('s53', 0)): tay(m, i, handR=[-0.06, 0.82, 0.34])
    for h in hd('s13'):
        if h['hd'] == 'nam-ngat': h.update(vi=[-0.2, 0.5], huong=0)
    may('s13', (0, [1.1, 1.5, 1.5], [-0.5, 0.45, -0.2], 44))
    hd('s19')[:] = [dict(hd='ngoi-bet', vi=[-0.2, 0.3], huong=60)]; may('s19', (0, [1.0, 1.0, 1.3], [-0.25, 0.55, 0.2], 42))
    hd('s20')[0].update(vi=[-0.2, 0.3], huong=60); tay('s20', 0, handR=[-0.06, 0.62, 0.36]); may('s20', (0, *theo('vl', -25, 0.95, 0.1, -0.2), 32))
    tay('s21', 0, handR=[-0.08, 0.86, 0.34]); may('s21', (0, *theo('vl', -25, 0.95, 0.02, -0.14), 32))
    tay('s15', 0, handR=[-0.14, 1.15, 0.26]); tay('s28', 1, handL=[0.1, 1.15, 0.24], handR=[-0.1, 1.15, 0.24])
    tay('s32', 0, handR=[-0.1, 0.8, 0.36])
    for m in ('s32', 's33', 's37', 's40'): s[m]['dienanh'] = dict(vet=0, bloom=dict(manh=0.22), phoi=0.85)
    s['s33']['dienanh']['phoi'] = 0.6
    may('s35', (0, *theo('vl', 20, 1.8, 0.25, -0.42), 38))  # chữ giữa khung đè mặt
    tay('s38', 1, handR=[-0.06, 1.0, 0.3], handL=[0.08, 0.98, 0.3]); hd('s39')[1].update(t0=4.0, t1=5.4)
    tay('s40', 0, handR=[-0.08, 0.88, 0.48]); may('s40', (0, [1.15, 1.3, -1.25], [0.4, 0.9, -0.2], 40))
    may('s41', (0, [1.5, 1.5, 0.3], [-0.5, 0.85, 0.25], 50))
    tay('s45', 0, handR=[-0.05, 1.05, 0.2], head=[0.15, 0, 0]); may('s45', (0, *theo('vl', 30, 1.3, 0.05, -0.28), 36))
    for m in ('s49', 's50'): may(m, (0, *theo('vl', -25, 1.7, 0, -0.36), 36))
    tay('s54', 1, handR=[0.0, 1.25, 0.17])
    may('s05', (0, [-4.2, 1.5, 6.6], [-1.4, 0.7, 2.6], 46))
    may('s06', (0, *theo('vl', 50, 1.2, 0, -0.1), 32)); may('s54', (0, *theo('vl', 45, 1.3, 0, -0.12), 34))
    tay('s20', 0, handR=[-0.1, 0.72, 0.34]); may('s20', (0, *theo('vl', 15, 1.25, 0.1, -0.24), 34))
    for h in hd('s03') + hd('s22'):
        if h.get('nghieng'): h['huong'] = 70
    # s20: váy che mất hạt châu -> ngồi vào bàn như s21, máy sát hạt châu để đọc được chữ
    hd('s20')[:] = [dict(hd='ngoi', ghe=[0.5, 0.45, 0.15], huong=180, tay='dui', p=dict(handR=[-0.06, 0.86, 0.34], fingR='cam', spine=[0.15, 0, 0]))]
    may('s20', (0, *theo('vl', -25, 0.85, 0.02, -0.2), 28))
    for m in ('s27', 's29'): s[m]['bc'].pop('tuongTruoc', None)  # máy đứng ngoài vách trước
