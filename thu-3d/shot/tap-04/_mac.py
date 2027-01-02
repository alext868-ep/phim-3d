# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng (sau _sua) nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    # s10: mái cổng che hết sân tiệc -> máy trong sân, nhìn chéo các bàn
    s['s10']['may'] = [dict(t=0, vi=[-9, 5.2, -1.5], nhin=[1.5, 0.4, 3.6], fov=50, den=dict(vi=[-7.6, 4.4, -1.2]))]
    # s22: Vương Hạo nói mà quay lưng -> thấy cả hai cha con
    s['s22']['may'] = [dict(t=0, vi=[1.0, 1.5, 4.4], nhin=[-0.6, 1.25, 2.4], fov=38)]
    # s41: máy nằm trong tường -> cận cha, rồi qua vai cha thấy đám họ hàng
    s['s41']['may'] = [dict(t=0, vi=dict(nv='cha', bo='dau', goc=25, xa=1.5), nhin=dict(nv='cha', bo='dau', lech=[0, -0.15, 0]), fov=36), dict(t=3.7, vi=[-2.6, 1.7, -0.6], nhin=[3.5, 1.1, 2.0], fov=42)]
    # --- vòng 2 (xem nháp 480p): đầu chạm/khuất mép khung ---
    s['s12']['may'] = [dict(t=0, vi=[-0.6, 1.95, -3.1], nhin=[-0.8, 1.6, -5.8], fov=40)]
    s['s28']['may'] = [dict(t=0, vi=[-1.5, 1.5, 3.0], nhin=[-3.1, 1.0, 0.1], fov=38)]
    s['s30']['may'] = [dict(t=0, vi=[-3.2, 1.3, 3.9], nhin=[-0.9, 0.85, 1.6], fov=36)]  # thấy mặt, không quay lưng
    s['s34']['may'] = [dict(t=0, vi=dict(nv='c6', bo='dau', goc=-25, xa=1.25), nhin=dict(nv='c6', bo='dau', lech=[0, -0.04, 0]), fov=34)]
    s['s55']['hu'][2].update(ten='thu', vi=[0.62, 0.665, -1.95])  # lá thư nhỏ xíu -> đúng tờ thư, máy tiến lại gần
    s['s55']['may'] = [dict(t=0, vi=[1.5, 1.35, -0.3], nhin=[0.6, 0.62, -1.95], fov=40, den=dict(vi=[1.0, 1.25, -1.1]))]
    s['s10']['quan_chung'] = 16  # 'cả họ tề tựu' mà chỉ có 4 khách
    # v3 (soát nháp 02/01/2027): người nói quay lưng / người đứng trước che nửa hình
    s = {x['ma']: x for x in S}
    def C(n, goc, xa=1.15, fov=34, cao=0.03, lech=-0.1): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def cat(m, *L): s[m]['may'] = [dict(d, t=t) for t, d in L]; s[m]['cuu_khung'] = False; s[m]['phu_thoai'] = False
    cat('s04', (0, dict(vi=[-0.3, 1.5, 4.4], nhin=[-0.3, 1.2, 0.4], fov=40)), (4.0, C('vt', -38, 1.2, 34)), (6.3, C('vl', -30, 1.15, 34)))
    cat('s05', (0, C('vh', -46, 1.1, 33)), (3.1, dict(vi=[1.7, 1.45, 2.0], nhin=[-0.35, 1.25, 0.45], fov=40)))
    cat('s20', (0, dict(vi=[2.4, 1.5, 4.4], nhin=[1.7, 1.3, 1.6], fov=36)), (2.9, C('vt', -14, 1.15, 34)), (5.6, C('bc', -30, 1.2, 34)))
    s['s20']['nv']['bc']['hd'].append(dict(hd='dung', vi=[2.0, 1.4], huong=-100, t0=2.8, tay='sau'))
    cat('s47', (0, dict(vi=[1.6, 1.4, 5.2], nhin=[2.8, 1.3, 2.4], fov=40)), (4.0, C('vt', 26, 1.25, 34)))
    for n, x, z in (('ct', -0.4, 5.7), ('vl', 0.35, 5.2), ('cha', -0.45, 4.5), ('me', 0.4, 4.0)): s['s54']['nv'][n]['hd'] = [dict(hd='di', tu=[x, z], den=[x, round(z + 4.0, 2)], t0=0, t1=4.6)]  # đi qua giữa cổng
    cat('s54', (0, dict(vi=[2.9, 1.9, -0.6], nhin=[-0.1, 1.2, 7.0], fov=40)), (2.3, dict(vi=[1.7, 1.45, 12.0], nhin=[-0.15, 1.15, 8.0], fov=40)))
