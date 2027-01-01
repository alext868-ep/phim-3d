# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    for m in ('s01', 's03', 's37'):  # khe nứt nằm gọn trên mặt đài
        for h in s[m]['hu']:
            if h['loai'] == 'vet-nut': h.update(vi=[3.95, 0.605, 0.6], dai=8.3)
    for x in S:
        for h in x.get('hu') or []:
            if h['loai'] == 'mang-xa': h.update(tam=[0, 0, -6.5], r=5, cao=11)
    v, n = theo('cb', -48, 2.3, 0.05, -0.15); may('s10', (0, v, n, 40))
    s['s11']['may'] = [dict(t=0, vi=[-1.5, 1.5, 8.8], nhin=[0.3, 2.2, -3], fov=58, den=dict(nhin=[0, 6.2, -5], fov=66))]
    may('s13', (0, [-0.6, 1.7, 6.4], [0, 2.5, -1], 52))
    v, n = theo('cm', -45, 1.2, 0, -0.06); may('s19', (0, v, n, 32))
    v, n = theo('cm', -50, 1.1, 0, -0.06); may('s27', (0, v, n, 32))
    s['s30']['nv']['ad']['hd'][0]['p']['handR'] = [-0.34, 1.05, 0.4]
    s['s31']['may'] = [dict(t=0, vi=[-1, 2.0, 7.6], nhin=[-10, 16, -25], fov=54, den=dict(nhin=[0, 8, -6]))]
    may('s32', (0, [-4.0, 2.2, 7.4], [1.6, 5, -2], 60))
    s['s33']['may'] = [dict(t=0, vi=[-4.0, 2.2, 7.4], nhin=[2, 6, -2], fov=58, den=dict(nhin=[40, 20, -25]))]
    # lời vọng lại từ con rết đang bay xa, rồi mặt chưởng môn ngước nhìn (trước là khung trống 12 giây)
    s['s34']['hu'].append(dict(loai='ret', duong=[[0, 12, 11, -13], [7, 42, 26, -40], [14, 90, 50, -90]], co=1.2, dot=48))
    v, n = theo('cm', 42, 1.4, -0.08, -0.05); may('s34', (0, [-3.0, 1.2, 2.6], [13, 10, -13], 48), (5.2, v, n, 34))
    s['s34']['hu'][-1]['duong'] = [[0, 24, 17, -30], [7, 52, 32, -56], [14, 95, 55, -100]]
    s['s32']['nv']['cb']['hd'][0]['duong'] = [[2.0, 1.6, 0.6, 0], [2.8, 2.0, 6.75, -1.9], [4, 2.0, 6.75, -1.9]]  # đứng chạm đầu rết
    s['s32']['cuu_khung'] = False; s['s32']['nv']['cb']['hd'][0]['duong'] = [[2.0, 1.6, 0.6, 0], [2.8, 2.0, 7.0, -1.9], [4, 2.0, 7.0, -1.9]]
