# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    for m in ('s39', 's53'): s[m]['dienanh'] = dict(mat_max=0.55)
    s['s28']['dienanh'] = dict(phoi=1.7, do_max=2.0); s['s21']['dienanh'] = dict(phoi=1.4, do_max=1.6)
    for x in S:  # người đứng giữa vòng vẽ sau đám đông
        hu = x.get('hu') or []; le = [h for h in hu if h['loai'] == 'dam-bong' and len(h['vi']) <= 4]
        if le: x['hu'] = [h for h in hu if h not in le] + le
    # ban ngày: cùng cách chỉnh màu với tập 14–15 (đỡ gắt, mặt không cháy)
    for x in S:
        if x.get('boicanh') in ('chinh-vien', 'vuon-thuoc', 'hnp-khu') and not x.get('dienanh'): x['dienanh'] = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
    # s33: chạy đi khi lời gần xong, không để khung trống 3 giây
    h = s['s33']['nv']['vh']['hd']; h[1]['t0'] = 1.6; h[2]['t0'], h[2]['t1'] = 3.9, 4.7
    for u in s['s33']['hu']:
        if u['loai'] == 'phu-chan': u['tu'], u['den'] = 2.8, 5.0
    s['s33']['am']['sfx'] = [['vut-nhanh', 3.9, 0.5, 0.5]]
