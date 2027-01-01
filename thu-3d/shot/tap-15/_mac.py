# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    # giữa trưa dưới hiên: mặt cháy trắng, nền đen kịt (giống tập 14)
    for x in S:
        if x.get('boicanh') == 'hnp-khu' and x.get('gio') == 'trua': x['dienanh'] = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
    # máy nằm trong nhà
    may('s08', (0, [7.2, 1.7, 2.9], [4.1, 1.1, 1.0], 44))
    may('s23', (0, [-7.4, 1.5, 0.9], [-5.1, 0.95, -1.6], 40))
    may('s24', (0, [-7.0, 1.45, 0.7], [-5.15, 0.95, -1.6], 36))
    may('s41', (0, [4.6, 2.6, 6.0], [-0.5, 1.2, -2.0], 48))
    # cắt đầu, khuất việc đang làm
    may('s33', (0, *theo('vl', 35, 1.5, 0.05, -0.28), 38)); may('s35', (0, *theo('vl', 40, 1.4, 0.05, -0.28), 38))
    may('s37', (0, [0.5, 0.95, 1.3], [-1.0, 0.6, 2.9], 42))
    may('s47', (0, [1.1, 0.75, 1.0], [-0.8, 0.35, -0.4], 40))
    # nắng cửa cháy trắng nửa khung
    may('s56', (0, [-1.5, 1.3, -0.1], [0.45, 0.8, -0.9], 42)); s['s56']['dienanh'] = dict(tia=0, vet=0, bloom=dict(manh=0.15))
    for m in ('s31', 's36'): s[m]['dienanh'] = dict(mat_max=0.6)
    # thân quay lưng về phía Vương Lâm (hướng ngược) → quay mặt lại hiên
    for m, nv, h in (('s05', 'tn3', 150), ('s06', 'g', 150), ('s07', 'n1', 150), ('s09', 'n2', 150), ('s10', 'tn2', 165), ('s10', 'tn3', 155), ('s23', 'a', 168), ('s24', 'a', 168), ('s30b', 'a', 175)):
        for x in s[m]['nv'][nv]['hd']:
            if 'huong' in x: x['huong'] = h
    may('s30b', (0, [-3.0, 1.4, 0.5], [-5.35, 1.15, -1.45], 42))
    may('s56', (0, [2.3, 1.3, -0.35], [0.35, 0.8, -0.95], 40)); may('s47', (0, [0.75, 0.75, -0.45], [-0.85, 0.5, -0.35], 46))
    may('s56', (0, [0.0, 1.5, 1.2], [0.42, 0.9, -1.0], 40)); s['s09']['dienanh']['mat_max'] = 0.6
    # soát nháp: máy tự chọn góc rơi vào vách ở cuối cảnh; người bỏ đi khi lời chưa hết
    may('s21', (0, [-7.0, 1.5, 1.7], [-5.25, 1.05, -1.0], 42), (4.2, *theo('tl', 25, 1.15, 0, -0.1), 34), (9.0, [-3.2, 1.3, 1.5], [-5.35, 0.85, -0.9], 42))
    s['s21']['nv']['tl']['hd'][1]['t0'] = 11.2
    may('s54', (0, [-1.3, 1.5, 4.6], [-4.0, 1.1, 0.9], 44)); h = s['s54']['nv']['vh']['hd'][1]; h['t0'], h['t1'] = 5.0, 6.8; h['den'] = [-5.6, 0.2]
    s['s57']['may'] = [dict(t=0, kieu='can', nv='vh', doi='vl'), dict(t=3.3, vi=[0.0, 1.5, 1.2], nhin=[0.42, 0.9, -1.0], fov=40)]
    h = s['s26']['nv']['vl']['hd'][3]; h['t0'], h['t1'] = 8.3, 9.1
