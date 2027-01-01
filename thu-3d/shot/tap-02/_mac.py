# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng (sau _sua) nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    # s08: Vương Lâm đứng bật dậy trên xe, mất đầu khỏi khung -> ngồi yên nói chuyện
    s['s08']['nv']['vl']['hd'] = s['s08']['nv']['vl']['hd'][:1]
    # s16: Vương Hạo nói mà khung trống -> máy theo lúc chạy tới, rồi cận mặt lúc nói
    s['s16']['may'] = [dict(t=0, vi=[0.6, 1.4, 5.6], nhin=dict(nv='vh', bo='nguc'), fov=38), dict(t=1.75, vi=dict(nv='vh', bo='dau', goc=32, xa=1.5, cao=0.05), nhin=dict(nv='vh', bo='dau', lech=[0, -0.12, 0]), fov=34)]
    # s24: Vương Trác nói mà quay lưng -> quay ra trước mặt
    s['s24']['may'] = [dict(t=0, vi=dict(nv='vt', bo='dau', goc=30, xa=1.3, cao=-0.12), nhin=dict(nv='vt', bo='dau', lech=[0, -0.1, 0]), fov=34)]
    # s29: nhìn thẳng xuống bãi cỏ trống -> bay lướt qua làng, thấy nhà, ruộng, núi
    s['s29']['may'] = [dict(t=0, vi=[14, 17, 14], nhin=[2, 0, -18], fov=50, tuyen=True, den=dict(vi=[-8, 20, 2], nhin=[-20, 0, -32]))]
