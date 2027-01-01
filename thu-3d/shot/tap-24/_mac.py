# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    for h in s['s04']['hu']:
        if h['loai'] == 'bui-no': h.update(co=0.6, mau=[0.45, 0.05, 0.0])
    may('s08', (0, [-1.5, 5.2, 9.6], [0.3, 1.0, -1.5], 56))
    # Triệu Long văng khỏi đài, rơi hẳn xuống sân (trước nằm chìm trong bậc đá)
    hd = s['s43']['nv']['tl']['hd']; hd[0].update(den=[-6.0, 0.3], nen=0.6); hd[1] = dict(hd='nam', t0=1.5, vi=[-6.0, 0.3], huong=90, cao=0)
    for h in s['s43']['hu']:
        if h['loai'] == 'bui-no': h['vi'] = [-6.0, 0, 0.3]
    may('s43', (0, [-3.4, 1.9, 5.4], [-4.6, 0.9, 0.1], 50))
    s['s45']['nv']['ma']['hd'] = [dict(hd='dung-kiem', duong=[[0, -7.4, 0, -1.2], [0.8, -6.4, 0, 1.1]], lech=90), dict(hd='quy', t0=0.9, vi=[-6.4, 1.1], huong=150, quy=0.4)]
    s['s45']['nv']['tl'] = dict(ma='trieu-long', hd=[dict(hd='nam', vi=[-6.0, 0.2], huong=90, cao=0)], bieucam_co=dict(blink=1))
    may('s45', (0, [-3.6, 1.7, 3.6], [-6.2, 0.6, 0.5], 46))
    s['s46']['nv']['ma']['hd'][0].update(vi=[-6.4, 1.1], huong=150); s['s46']['nv']['tl']['hd'][0]['vi'] = [-6.0, 0.2]
    for h in s['s46']['hu']: h['vi'] = [-6.0, 0.3, 0.2]
    may('s46', (0, [-4.7, 1.25, -1.5], [-6.3, 0.65, 0.75], 44))
    s['s47']['may'] = [dict(t=0, vi=dict(nv='d1', bo='dau', goc=-12, xa=1.5, cao=0.05), nhin=dict(nv='d1', bo='dau', lech=[0.25, -0.12, 0]), fov=36)]
    s['s47']['hu'] = [dict(h, tam=[7.4, 1.6]) if h['loai'] == 'dam-nguoi' else h for h in s['s47']['hu']]
    s['s20']['nv']['tl']['hd'] = [dict(hd='di', tu=[-3.8, 0.0], den=[-1.6, 0.0], t0=0, t1=3.0, cao=0.6), dict(hd='dung', vi=[-1.6, 0.0], huong=90, tay='buong', cao=0.6, t0=3.0)]  # trước đi xuyên trong lòng đài
