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
