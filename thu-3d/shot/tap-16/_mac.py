# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    # phòng Lưu: phía trước hở vách, trời ngoài cháy trắng cả khung
    for x in S:
        if x.get('boicanh') == 'phong-luu':
            x['bc'] = dict(x.get('bc') or {}, tuongTruoc=True); x['dienanh'] = dict(tia=0, bloom=dict(manh=0.2))
    may('s22', (0, *theo('vl', -40, 1.5, 0.1, -0.3), 42))
    may('s21', (0, [-3.3, 2.5, -0.5], [-4.6, 1.2, -2.5], 42))
    for h in s['s14']['hu']:
        if h.get('ten') == 'bua-vang': h['rot'] = [0, h['rot'][2], 0]
    # người đứng giữa vòng phải vẽ sau đám đông (không thì chìm ra sau lưng họ)
    for x in S:
        hu = x.get('hu') or []; le = [h for h in hu if h['loai'] == 'dam-bong' and len(h['vi']) <= 4]
        if le: x['hu'] = [h for h in hu if h not in le] + le
    may('s43', (0, [-1.6, 1.45, 4.4], [-2.6, 1.15, 1.6], 46)); may('s51', (0, [-2.9, 1.4, 3.6], [-3.9, 1.15, 0.9], 44))
    # trùng bóng người: phi kiếm và hộp đan phải nổi rõ
    s['s40']['hu'].append(dict(loai='loe-diem', vi=[0.55, 1.25, 0.6], tu=2.4, mau='trang', co=0.25))
    s['s42']['hu'].append(dict(loai='dam-bong', vi=[[1.35, -0.4, 1.7]]))  # người rao ngọc phù
    # chum bị người che: VL đứng bên phải chum, máy nhìn thẳng từ sân
    for m in ('s21', 's22', 's23', 's24', 's25', 's26'):
        for v in (s[m].get('nv') or {}).values():
            for h in v['hd']: h['vi'] = [-3.75, -1.55]; h['huong'] = -110; h['cao'] = 0.25
    may('s21', (0, [-4.1, 2.1, -0.4], [-4.5, 1.15, -2.5], 44)); may('s23', (0, [-4.5, 1.9, 0.5], [-4.25, 1.3, -2.4], 44)); may('s25', (0, [-4.6, 2.0, -0.1], [-4.3, 1.35, -2.4], 42))
    may('s22', (0, [-4.9, 1.6, -0.2], [-3.95, 1.3, -2.2], 40)); may('s24', (0, [-4.75, 1.65, -0.9], [-3.8, 1.55, -2.2], 36)); may('s26', (0, [-4.8, 1.6, -0.7], [-3.85, 1.5, -2.2], 36))
    may('s24', (0, [-4.85, 1.65, -0.6], [-3.85, 1.55, -1.6], 36)); may('s26', (0, [-4.9, 1.6, -0.5], [-3.95, 1.5, -1.6], 36))
    s['s11']['nv']['vh']['hd'][0]['p']['handR'] = [-0.12, 0.84, 0.36]  # tay giơ che mặt Vương Lâm
    for ma in ('s04', 's12', 's13'):  # hai người ngồi sát: ống 60 cắt đầu
        if isinstance(s[ma]['may'], dict): s[ma]['may']['ong'] = 42
