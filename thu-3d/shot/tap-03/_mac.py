# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng (sau _sua) nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    # s09b, s09c: thân chìm trong bậc, đứng dậy thì biến mất -> ngồi bệt trên bậc, chống gối, đứng lên, leo tiếp
    s['s09b']['nv']['vl']['hd'] = [dict(hd='ngoi-bet', vi=[21.0, 0.2], cao=8.61, huong=-20, p=dict(spine=[0.35, 0, 0], head=[0.35, 0, 0]))]
    s['s09c']['nv']['vl']['hd'] = [dict(hd='ngoi-bet', vi=[21.0, 0.2], cao=8.61, huong=-20), dict(hd='quy', t0=1.6, vi=[21.0, 0.1], cao=8.61, huong=60, quy=0.4), dict(hd='dung', t0=2.5, vi=[21.0, 0.0], cao=8.61, huong=90, tay='buong'), dict(hd='leo', tu=[21.0, 0.0, 8.61], den=[21.8, 0.0, 9.01], t0=3.4, t1=6.0, bac=0.2, met=1.5, chuky=1.8)]
    s['s09c']['may'] = [dict(t=0, vi=[19.6, 10.0, 4.0], nhin=[21.2, 9.4, 0], fov=42)]
    # s10: chân ra khỏi khung -> máy bám bàn chân
    s['s10']['may'] = [dict(t=0, vi=[23.6, 10.15, 2.1], nhin=[23.5, 9.72, 0], fov=32)]
    # s11: mất đầu khỏi khung
    s['s11']['may'] = [dict(t=0, vi=[24.9, 11.2, 3.7], nhin=[24.5, 10.7, 0], fov=42)]
    # s19, s21, s22b: chỉ thấy đỉnh đầu (s19 tay che máy) -> máy thấp, chếch trước, thấy mặt
    for m, g, x in (('s21', -32, 0.95), ('s22b', -28, 0.9)):
        s[m]['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=g, xa=x, cao=-0.22), nhin=dict(nv='vl', bo='dau', lech=[0, -0.03, 0]), fov=32)]
    s['s19']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=-35, xa=1.5, cao=0.12), nhin=dict(nv='vl', bo='dau', lech=[0, -0.08, 0]), fov=32)]
    # s27: máy gắn theo hướng người nên khi quay người máy chui vào tường -> ba góc cố định, người quay ra sân
    s['s27']['nv']['tam']['hd'][1]['huong'] = 15
    s['s27']['nv']['tam']['nhin'] = [[0, 'nv:ndt'], [4.0, [49.6, 18.9, 6.0]]]
    s['s27']['may'] = [dict(t=0, vi=[49.95, 19.15, 1.0], nhin=dict(nv='tam', bo='dau', lech=[0, -0.1, 0]), fov=34), dict(t=4.0, vi=[49.6, 19.0, 5.2], nhin=[50.1, 18.7, 1.0], fov=40), dict(t=8.8, vi=[50.35, 19.15, 2.7], nhin=dict(nv='tam', bo='dau', lech=[0, -0.1, 0]), fov=32)]
    # s34: tóc che hết mặt người đang nói
    s['s34']['may'] = [dict(t=0, vi=dict(nv='klc', bo='dau', goc=42, xa=1.15), nhin=dict(nv='klc', bo='dau', lech=[0, -0.1, 0]), fov=32)]
    # s37c: góc hai chỉ thấy một cột xám -> thấy cả giá kiếm trong nhà
    s['s37c']['may'][1] = dict(t=1.0, vi=[8.0, 1.5, 1.0], nhin=[6.6, 1.2, 0], fov=46)
    # s41: cây che nhân vật
    s['s41']['may'] = [dict(t=0, vi=[-6.2, 2.6, 8.2], nhin=[-1.2, 0.9, -0.4], fov=42)]
    # --- vòng 2 (xem nháp 480p): đầu người bị cắt khỏi khung ---
    s['s04']['may'] = [dict(t=0, vi=[12.6, 6.6, 4.8], nhin=[10.5, 5.1, 0], fov=40)]
    s['s06b']['may'] = [dict(t=0, vi=[3.9, 3.4, 5.4], nhin=[3.7, 2.4, 0], fov=42)]
    s['s07']['may'] = [dict(t=0, vi=[15.2, 7.8, 4.2], nhin=[14.9, 6.95, 0], fov=38)]
    s['s14']['may'] = [dict(t=0, vi=[25.4, 12.4, 3.9], nhin=[26.5, 11.65, -0.2], fov=40)]
    s['s24']['may'] = [dict(t=0, vi=[47.4, 19.9, 2.9], nhin=[42.0, 17.7, 0.2], fov=42)]
    s['s27b']['may'] = [dict(t=0, vi=[45.6, 19.6, 5.9], nhin=[48.0, 18.35, 2.8], fov=40)]
    s['s27c']['may'] = [dict(t=0, vi=[45.9, 18.9, 5.1], nhin=[48.1, 18.45, 2.9], fov=40)]
    s['s38b']['may'] = [dict(t=0, vi=[-2.6, 1.1, 3.4], nhin=[-3.0, 1.35, 0], fov=46)]
    # s11b: "từng người một" -> thêm một người ngồi cao hơn, tới cuối mới bị đưa đi (không để bậc đá trống)
    s['s11b']['nv']['k2'] = dict(ma='thi-sinh-1', hd=[dict(hd='ngoi-bet', vi=[29.1, 0.3], cao=12.01, huong=200)], an=[[0, False], [7.0, True]], bieucam_co=dict(sad=0.9))
    s['s11b']['hu'].append(dict(loai='truong-hong', a=[29.2, 13.0, 0.5], b=[-10, 2, 10], tu=7.0, den=7.7, co=0.4))
    s['s11b']['may'] = [dict(t=0, vi=[25.6, 13.0, 4.6], nhin=[28.2, 11.8, 0.3], fov=40)]
    for m in ('s26', 's27b'):  # hàng người đứng dưới chân núi (y=0) nên không ai thấy -> đưa lên sân đỉnh
        for h in s[m]['hu']:
            if h['loai'] == 'nguoi': h['cao'] = 17.6
    s['s25b']['may'] = [dict(t=0, vi=[42.0, 18.2, 3.0], nhin=[40.3, 16.95, 0.3], fov=42)]  # góc từ bàn chân, mất đầu người cho thuốc
    # s23: ngất xong chỉ thấy đế giày, người hơi lơ lửng -> hạ sát bậc, cắt góc ngang thấy cả người
    s['s23']['nv']['vl']['hd'][1].update(vi=[40.0, 0.45], cao=16.08)
    s['s23']['may'].append(dict(t=1.75, vi=[38.3, 17.45, 1.3], nhin=[40.0, 16.3, -0.2], fov=42))
    s['s15']['may'] = [dict(t=0, vi={'nv': 'mv', 'bo': 'dau', 'goc': 48, 'xa': 0.95, 'cao': -0.22}, nhin={'nv': 'mv', 'bo': 'dau'}, fov=32)]  # trước chỉ thấy gáy người trung niên
    # --- v3 (soát nháp 02/01) --- bò kiệt sức nhưng phải thấy MẶT: ngước nhìn đỉnh núi, máy thấp trước mặt
    def C(n, goc, xa=1.15, fov=34, cao=0.03, lech=-0.1): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def cat(m, *L): s[m]['may'] = [dict(d, t=t) for t, d in L]; s[m]['cuu_khung'] = False; s[m]['phu_thoai'] = False
    for m, x, y in (('s17b', 27.2, 11.1), ('s21', 39.7, 16.1), ('s22b', 39.8, 16.2)):
        s[m]['nv']['vl']['hd'][0]['ngang'] = 1
    cat('s17b', (0, C('vl', -66, 0.95, 34, 0.02, -0.03)))
    cat('s21', (0, C('vl', -62, 0.95, 32, 0.0, -0.03)))
    cat('s22b', (0, C('vl', -70, 0.85, 30, 0.02, -0.02)))
    cat('s16', (0, dict(vi=[28.6, 12.3, 2.5], nhin=[26.65, 11.75, -0.2], fov=42)), (1.1, C('mv', 34, 1.05, 34, -0.15)), (4.6, s['s16']['may'][0]))  # người nói mất đầu
    cat('s27c', (0, s['s27c']['may'][0]), (2.1, C('ndt', 56, 1.25)), (6.3, C('vl', -30, 1.2)))  # mặt trời cháy trắng khung
    s['s19']['nv']['vl']['hd'][0]['ngang'] = 0.8; cat('s19', (0, C('vl', -58, 1.25, 34, 0.04, -0.06)))
