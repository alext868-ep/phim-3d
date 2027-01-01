# Sửa của Mac sau khi tự xem bản nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def hd(m, nv): return s[m]['nv'][nv]['hd']
    # đêm trong nhà: máy nhìn ra phía trước thấy khoảng không -> dựng vách trước
    for x in S:
        if x.get('boicanh') == 'trong-nha': x['bc'] = dict(x.get('bc') or {}, tuongTruoc=True)
    may('s14', (0, *theo('tu', -5, 0.9, 0, -0.1), 34)); may('s15', (0, *theo('vt', -80, 0.95, 0, -0.1), 32)); may('s18', (0, *theo('vh', 25, 1.15, 0, -0.12), 34))
    s['s21']['hu'] = [h for h in s['s21']['hu'] if h['loai'] != 'chau-cay']; may('s21', (0, [0.5, 1.45, 4.7], [1.5, 1.2, 3.2], 38))
    for h in s['s25']['hu']:
        if h['loai'] == 'loe-diem': h['co'] = 0.07
    s['s25']['dienanh'] = dict(vet=0, bloom=dict(manh=0.2)); may('s25', (0, [2.5, 1.35, 2.2], [1.5, 1.0, 3.2], 36))
    may('s34', (0, *theo('vl', -25, 0.95, 0, -0.06), 32)); s['s34']['nv']['vl']['nhin'] = [[0, [0.4, 1.0, -0.45]], [1.2, [-1.2, 1.3, -1.6]]]
    for m in ('s39', 's44', 's55'): s[m]['dienanh'] = dict(vet=0, bloom=dict(manh=0.25))
    may('s41', (0, [-1.25, 0.95, 0.35], [-0.1, 0.5, -0.6], 44))
    may('s44', (0, *theo('vl', 20, 1.35, 0.05, 0.02, 'nguc'), 38)); may('s46', (0, *theo('vl', 50, 1.35, 0.1, 0.05, 'nguc'), 38))
    may('s52', (0, [1.7, 1.5, 1.3], [0.05, 1.05, -0.6], 44)); may('s54', (0, [0.5, 1.5, 0.6], [-0.9, 0.75, -1.1], 42))
    # nằm: huong 180 là úp mặt xuống giường -> nằm nghiêng quay mặt ra
    hd('s54', 'vl')[1].update(vi=[-0.9, -0.35], huong=70); may('s54', (0, [0.5, 1.5, 0.6], [-0.9, 0.75, -1.0], 42))
    for h in hd('s56', 'vl'):
        if h['hd'] == 'nam': h.update(vi=[-0.9, -0.35], huong=70, nghieng=True)
    may('s41', (0, [-1.35, 1.2, 0.5], [-0.05, 0.68, -0.55], 48))  # bản nét: mất nửa đầu
