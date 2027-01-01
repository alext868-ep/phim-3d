# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    for h in s['s25']['hu']:
        if h['loai'] == 'bui-no': h.update(co=0.5, mau=[0.35, 0.0, 0.0])
    s['s46']['may'][0]['vi'].update(goc=-30, xa=0.55, cao=0.12); s['s46']['may'][0]['fov'] = 42
    for h in s['s13']['hu']:
        if h['loai'] == 'man-sang': h['mau'] = 0x3a5cb0
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    may('s03', (0, [11.3, 1.5, 3.4], [10.3, 1.1, 1.1], 50))  # Lý Sơn nói mà quay lưng suốt
    s['s03']['nv']['ls']['hd'][1]['p']['handR'] = [-0.36, 1.1, 0.4]
    for h in s['s39']['hu']:
        if h['loai'] == 'bui-no': h.update(co=1.1, mau=[0.4, 0.04, 0.0])
    s['s46']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=-8, xa=0.5, cao=0.16), nhin=dict(nv='vl', bo='dau', lech=[0, -0.02, 0]), fov=46)]
    # đúng Thương Tùng phong của tập 24, không phải đỉnh núi đá chung
    s['s53'].update(boicanh='thuong-tung', bc=dict(cau=True)); may('s53', (0, [-36, 7.5, 21], [-14, 2.5, 0], 50))
    s['s54'].update(boicanh='thuong-tung', bc=dict(ngoc_sang=0.6)); may('s54', (0, [1.5, 3.2, 9.2], [0, 2.0, 0], 54))
    s['s54']['hu'] = [dict(loai='loe-diem', vi=[0, 2.2, 0], tu=1.2, mau='lam', co=1.0)]
    # mở choàng mắt: dẹp cỏ chắn trước mặt, tư thế ngồi thiền vốn ép mắt nhắm
    s['s46']['bc'] = dict(quang=[[-0.5, 1.3, -1.0, 1.4]]); hd = s['s46']['nv']['vl']['hd'][0]
    s['s46']['nv']['vl']['hd'] = [hd, dict(hd, t0=0.3, mo_mat=True)]
    s['s46']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=-25, xa=0.65, cao=0.02), nhin=dict(nv='vl', bo='dau', lech=[0, -0.03, 0]), fov=40)]
